/* Lokaler Speicher für die Vollbild-Version.
   Bildet die kleine Datenbank-Schnittstelle nach, die die Seite in Claude nutzt
   (collection().onSnapshot, doc().set/update/delete), und speichert alles im Browser. */
(function () {
  window.KB_LOCAL = true;
  var KEY = 'kochbuch.local.db.v1';
  var D = null;
  try { D = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  D = D || { items: null, ratings: {}, saved: {}, cooked: {}, recipes: {} };
  ['ratings', 'saved', 'cooked', 'recipes'].forEach(function (k) { D[k] = D[k] || {}; });
  var subs = {};
  function persist() { try { localStorage.setItem(KEY, JSON.stringify(D)); } catch (e) {} }
  function emit(n) { (subs[n] || []).forEach(function (f) { setTimeout(f, 0); }); }
  function clone(v) { return JSON.parse(JSON.stringify(v)); }

  async function load() {
    var seed = null;
    try { var r = await fetch('data.json', { cache: 'no-cache' }); if (r.ok) seed = await r.json(); } catch (e) {}
    if (seed) {
      D.recipes = seed.recipes || {};
      if (!D.items) D.items = clone(seed.items || {});
      else Object.keys(seed.items || {}).forEach(function (id) {
        var o = D.items[id], v = seed.items[id];
        D.items[id] = o ? Object.assign({}, v, { have: !!o.have, list: !!o.list }) : clone(v);
      });
    }
    D.items = D.items || {};
    persist();
  }
  var ready = load();

  function collection(n) {
    var ord = null, lim = null;
    var q = {
      orderBy: function (f, dir) { ord = [f, dir]; return q; },
      limit: function (k) { lim = k; return q; },
      onSnapshot: function (cb) {
        function run() {
          var docs = Object.keys(D[n] || {}).map(function (id) { var d = D[n][id]; return { id: id, data: function () { return clone(d); } }; });
          if (ord) docs.sort(function (a, b) { var x = a.data()[ord[0]], y = b.data()[ord[0]]; return (x > y ? 1 : x < y ? -1 : 0) * (ord[1] === 'desc' ? -1 : 1); });
          if (lim) docs = docs.slice(0, lim);
          cb({ docs: docs, metadata: { fromCache: false } });
        }
        (subs[n] = subs[n] || []).push(run);
        setTimeout(run, 0);
        return function () { subs[n] = (subs[n] || []).filter(function (f) { return f !== run; }); };
      }
    };
    return q;
  }
  function doc(path) {
    var p = String(path).split('/'), n = p[0], id = p[1];
    return {
      set: async function (d) { (D[n] = D[n] || {})[id] = clone(d); persist(); emit(n); },
      update: async function (d) { D[n] = D[n] || {}; D[n][id] = Object.assign({}, D[n][id] || {}, d); persist(); emit(n); },
      delete: async function () { if (D[n]) delete D[n][id]; persist(); emit(n); }
    };
  }
  var db = { collection: collection, doc: doc };
  window.claude = { use: async function () { await ready; return db; } };

  /* Sicherung: als Datei speichern und wieder laden */
  window.KB_export = function () {
    var data = { app: 'kochbuch', v: 1, at: new Date().toISOString(), items: D.items, ratings: D.ratings, saved: D.saved, cooked: D.cooked };
    var b = new Blob([JSON.stringify(data, null, 1)], { type: 'application/json' });
    var a = document.createElement('a'), d = new Date();
    a.href = URL.createObjectURL(b);
    a.download = 'kochbuch-sicherung-' + d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0') + '.json';
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
  };
  window.KB_import = async function (file) {
    var x = JSON.parse(await file.text());
    if (!x || x.app !== 'kochbuch' || typeof x.items !== 'object') throw new Error('keine Kochbuch-Sicherung');
    ['items', 'ratings', 'saved', 'cooked'].forEach(function (k) { if (x[k] && typeof x[k] === 'object') D[k] = x[k]; });
    persist();
    ['items', 'ratings', 'saved', 'cooked'].forEach(emit);
  };

  if ('serviceWorker' in navigator) addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
})();
