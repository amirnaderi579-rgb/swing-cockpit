# Swing Trade Cockpit

Live-Watchlist für das Notion-System *Investments / Technical Analysis*.

- `site/` – Cockpit-Seite (GitHub Pages), wird in Notion eingebettet.
- `scripts/update.py` – holt alle 15 Minuten verzögerte Daily-Kurse (Yahoo Finance), liest die Levels aus der Notion-Watchlist und schreibt Last Close, Zone Tested und Volume vs Avg zurück.
- Krypto-Kurse kommen im Browser live über den öffentlichen Binance-Stream.

Signal-Regeln (identisch zur Notion-Formel `Signal`):

| Status | Bedingung |
|---|---|
| INVALIDATED | Daily Close < Invalidation |
| ENTRY TRIGGERED | Zone Tested + Weekly Filter OK + Daily Close > Confirmation (Close über) + Close ≥ Buy Zone Low |
| SETUP FORMING | Close in der Buy Zone |
| APPROACHING BUY ZONE | Close 0–5 % über der Buy Zone |
| WATCHLIST | sonst |
| DATA MISSING / STALE | Levels oder Kurs fehlen bzw. älter als 3 Tage |

Keine simulierten Kurse: schlägt eine Quelle fehl, zeigt die Karte das an.
Secret `NOTION_TOKEN` = Notion-Integration mit Zugriff auf die Seite *Trading Cockpit*.
