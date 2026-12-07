"""Swing Trade Cockpit data job.

1. Reads the Notion Watchlist (levels, symbols) when NOTION_TOKEN is set.
2. Fetches daily OHLCV (delayed) from Yahoo Finance for every symbol.
3. Writes Last Close, Price Updated, Price Source, Zone Tested and Volume vs Avg back to Notion.
4. Writes site/data/quotes.json for the cockpit page.

The signal rules are identical to the Notion "Signal" formula. No price is ever invented:
if a source fails, the row is marked with an error and keeps its last real value.
"""
import json, os, sys, time, datetime as dt, urllib.request, urllib.error

NOTION_DB = os.environ.get("NOTION_DB", "42ee79aa877e8176b1cdcf04c2d69444")
TOKEN = os.environ.get("NOTION_TOKEN", "").strip()
OUT = os.path.join(os.path.dirname(__file__), "..", "site", "data", "quotes.json")
FALLBACK = [  # used only when no Notion token is configured: symbols, no levels
    {"ticker": "BTC", "symbol": "BTC-USD", "asset": "Crypto"},
    {"ticker": "ETH", "symbol": "ETH-USD", "asset": "Crypto"},
    {"ticker": "NVDA", "symbol": "NVDA", "asset": "Stock"},
    {"ticker": "S&P 500", "symbol": "^GSPC", "asset": "Index"},
    {"ticker": "Gold", "symbol": "GC=F", "asset": "Metal"},
    {"ticker": "Silver", "symbol": "SI=F", "asset": "Metal"},
]
# Ticker -> Yahoo symbol when the Symbol column is left empty
ALIAS = {"GOLD": "GC=F", "SILVER": "SI=F", "SILBER": "SI=F", "S&P 500": "^GSPC", "SP500": "^GSPC", "SPX": "^GSPC",
         "NASDAQ": "^IXIC", "NASDAQ 100": "^NDX", "DAX": "^GDAXI", "DOW": "^DJI"}


def auto_symbol(ticker, asset):
    """Derive the Yahoo symbol from Ticker + Asset, so a new row only needs Ticker and Asset."""
    t = (ticker or "").strip().upper()
    if not t:
        return None
    if t in ALIAS:
        return ALIAS[t]
    if asset == "Crypto":
        return t if t.endswith("-USD") else t + "-USD"
    return t


UA = {"User-Agent": "Mozilla/5.0 (swing-cockpit data job)"}


def http(url, data=None, headers=None, method=None):
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})}, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def notion(path, body=None, method="POST"):
    return http("https://api.notion.com/v1/" + path,
                data=json.dumps(body).encode() if body is not None else None,
                headers={"Authorization": "Bearer " + TOKEN, "Notion-Version": "2022-06-28",
                         "Content-Type": "application/json"}, method=method)


def prop(p, name):
    v = p["properties"].get(name)
    if not v:
        return None
    t = v["type"]
    if t == "number":
        return v["number"]
    if t == "checkbox":
        return v["checkbox"]
    if t in ("title", "rich_text"):
        return "".join(x["plain_text"] for x in v[t]).strip() or None
    if t == "select":
        return v["select"]["name"] if v["select"] else None
    return None


def read_watchlist():
    rows, cursor = [], None
    while True:
        body = {"page_size": 100}
        if cursor:
            body["start_cursor"] = cursor
        r = notion(f"databases/{NOTION_DB}/query", body)
        for p in r["results"]:
            rows.append({
                "id": p["id"], "ticker": prop(p, "Ticker"), "symbol": prop(p, "Symbol"), "asset": prop(p, "Asset"),
                "zl": prop(p, "Buy Zone Low"), "zh": prop(p, "Buy Zone High"), "trg": prop(p, "Confirmation (Close über)"),
                "inv": prop(p, "Invalidation"), "t1": prop(p, "Target 1"), "t2": prop(p, "Target 2"),
                "weekly": prop(p, "Weekly Filter OK"), "tested": prop(p, "Zone Tested"), "notes": prop(p, "Notes"),
                "setup": prop(p, "Setup"),
            })
        if not r.get("has_more"):
            return rows
        cursor = r["next_cursor"]


def yahoo(symbol):
    q = urllib.request.quote(symbol)
    r = http(f"https://query1.finance.yahoo.com/v8/finance/chart/{q}?range=6mo&interval=1d")
    res = r["chart"]["result"][0]
    meta, ts = res["meta"], res["timestamp"]
    qt = res["indicators"]["quote"][0]
    bars = [{"t": t, "o": o, "h": h, "l": l, "c": c, "v": v or 0}
            for t, o, h, l, c, v in zip(ts, qt["open"], qt["high"], qt["low"], qt["close"], qt["volume"]) if c is not None]
    # drop the running (incomplete) daily bar: status uses completed daily closes only
    end = meta.get("currentTradingPeriod", {}).get("regular", {}).get("end")
    now = time.time()
    if os.environ.get("DEBUG"):
        print(symbol, "end", end, "now", int(now), [(b["t"], b["c"]) for b in bars[-3:]])
    complete = [b for b in bars if not (end and b["t"] >= end - 86400 and now < end)]
    return meta, bars, complete


def signal(row, close, updated_ok=True):
    zl, zh, inv, trg = row.get("zl"), row.get("zh"), row.get("inv"), row.get("trg")
    if close is None or None in (zl, zh, inv):
        return "DATA MISSING"
    if not updated_ok:
        return "STALE DATA"
    if close < inv:
        return "INVALIDATED"
    if row.get("tested") and row.get("weekly") and trg is not None and close > trg and close >= zl:
        return "ENTRY TRIGGERED"
    if zl <= close <= zh:
        return "SETUP FORMING"
    if close > zh and (close - zh) / zh <= 0.05:
        return "APPROACHING BUY ZONE"
    return "WATCHLIST"


def main():
    notion_state = "off"
    rows = [dict(r) for r in FALLBACK]
    if TOKEN:
        try:
            rows = read_watchlist(); notion_state = "on"
        except urllib.error.HTTPError as e:
            # 404 = integration not connected to the Watchlist page, 401 = token wrong
            notion_state = f"error {e.code}"
            print(f"NOTION READ FAILED: HTTP {e.code}. 404 = Integration nicht mit der Seite verbunden, 401 = Token falsch. "
                  "Fallback auf Symbol-Liste ohne Levels.", file=sys.stderr)
    write_back = notion_state == "on"
    stamp = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    items = []
    for row in rows:
        if not row.get("ticker"):
            continue  # empty Notion row (e.g. just created), ignore
        new_symbol = False
        if not row.get("symbol"):
            row["symbol"] = auto_symbol(row["ticker"], row.get("asset")); new_symbol = bool(row["symbol"])
        item = {k: row.get(k) for k in ("ticker", "symbol", "asset", "zl", "zh", "trg", "inv", "t1", "t2", "weekly", "notes", "setup")}
        if not row.get("symbol"):
            item.update(error="no symbol", status="DATA MISSING"); items.append(item); continue
        try:
            meta, bars, done = yahoo(row["symbol"])
        except Exception as e:  # keep honest: no value instead of a guessed one
            item.update(error=f"quote source failed: {type(e).__name__}", status="DATA MISSING"); items.append(item); continue
        last = done[-1] if done else None
        prior = done[-21:-1]
        vol_ratio = round(last["v"] / (sum(b["v"] for b in prior) / len(prior)), 2) if last and prior and sum(b["v"] for b in prior) else None
        if row["symbol"].endswith("=F"):
            # futures volume jumps at contract rolls (e.g. Silver 27x) -> not comparable, leave empty
            vol_ratio = None
        tested = bool(row.get("tested"))
        if last and None not in (row.get("zh"), row.get("inv")) and row["inv"] <= last["l"] <= row["zh"]:
            tested = True
        row["tested"] = tested
        item.update(
            price=meta.get("regularMarketPrice"), prevClose=meta.get("chartPreviousClose"),
            lastClose=last["c"] if last else None, lastCloseDate=dt.datetime.utcfromtimestamp(last["t"]).date().isoformat() if last else None,
            volRatio=vol_ratio, tested=tested, currency=meta.get("currency"), exchange=meta.get("exchangeName"),
            spark=[round(b["c"], 6) for b in bars[-90:]], status=signal(row, last["c"] if last else None),
            source="Yahoo Finance · delayed",
        )
        items.append(item)
        if write_back and row.get("id") and last:
            props = {"Last Close": {"number": round(last["c"], 6)},
                     "Price Updated": {"date": {"start": stamp.isoformat()}},
                     "Price Source": {"select": {"name": "Auto delayed"}},
                     "Zone Tested": {"checkbox": tested}}
            props["Volume vs Avg"] = {"number": vol_ratio}
            if new_symbol:
                props["Symbol"] = {"rich_text": [{"text": {"content": row["symbol"]}}]}
            try:
                notion(f"pages/{row['id']}", {"properties": props}, method="PATCH")
            except urllib.error.HTTPError as e:
                print("notion write failed", row["ticker"], e.code, file=sys.stderr)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump({"updatedAt": stamp.isoformat(), "notion": notion_state, "items": items}, open(OUT, "w"), indent=1)
    for it in items:
        print(f"{it.get('ticker')!s:10} {it.get('status')!s:22} close={it.get('lastClose')} date={it.get('lastCloseDate')} vol={it.get('volRatio')} {it.get('error') or ''}")
    print(f"{len(items)} items, notion={notion_state}")


if __name__ == "__main__":
    main()
