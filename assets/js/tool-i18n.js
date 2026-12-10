/*
  Shared Turkish / English interface for the app pages.

  The language is fixed by the page address: an English page is English only, its Turkish copy
  (/apps/tr/..., /game/tr/...) Turkish only. There is no switch on the page and no remembered
  choice; window.PZ_PAGE_LANG (set on copies) or the page's <html lang> decides.

  Markup:
    data-i18n="key"                       textContent from the table
    data-i18n-html="key"                  innerHTML (static strings from the page's own table only)
    data-i18n-attr="aria-label:key; placeholder:key2; title:key3"
    data-i18n-vars="n=0; best=0"          fills {n} / {best} in the element's strings (the start
                                          state; the page's callback writes the live values)
    <button data-lang-toggle></button>    no longer used: removed from the page if still present

  Script:
    const i18n = ToolI18n.setup({ en: {...}, tr: {...} }, lang => { re-render dynamic text });
    i18n.t("key", { name: "x.pdf" })      "{name}" placeholders are filled in
    i18n.lang                             current language ("en" or "tr")
    ToolI18n.current()                    the page language without a table
  setup() applies the language at once and calls the callback once at start.
*/
(function () {
  var KEY = 'pz:lang';

  /* The address decides: a language copy sets window.PZ_PAGE_LANG in the head; an original page
     says its language in <html lang> (front matter lang, English by default). Read once at load,
     before setup() writes <html lang> itself. */
  var PAGE_LANG = (function () {
    var p = window.PZ_PAGE_LANG;
    if (p === 'tr' || p === 'en') return p;
    return /^tr\b/i.test(document.documentElement.lang || '') ? 'tr' : 'en';
  })();
  function current() { return PAGE_LANG; }

  var RELATED = {
    tr: { 'More tools': 'Diğer araçlar', 'All tools': 'Tüm araçlar', 'More games': 'Diğer oyunlar', 'All games': 'Tüm oyunlar' },
    en: { 'Diğer araçlar': 'More tools', 'Tüm araçlar': 'All tools', 'Diğer oyunlar': 'More games', 'Tüm oyunlar': 'All games' }
  };

  function relabelRelated(lang) {
    var t = document.querySelector('.tool-related__title'), a = document.querySelector('.tool-related__all');
    var map = RELATED[lang];
    if (t && map[t.textContent.trim()]) t.textContent = map[t.textContent.trim()];
    if (a) {
      var txt = a.textContent.replace(/\s*→\s*$/, '').trim();
      if (map[txt]) a.textContent = map[txt] + ' →';
    }
    [].forEach.call(document.querySelectorAll('.tool-related__name[data-' + lang + ']'), function (n) {
      n.textContent = n.getAttribute('data-' + lang);
    });
  }

  function setup(table, onChange) {
    var api = { lang: current(), t: null, set: null };

    /* A generated copy (tools/make_tr_pages.py) has the other language written into its HTML, so a
       table filled from the HTML at start got those strings: the copy keeps the originals here. */
    var orig = window.PZ_I18N_ORIG;
    if (orig && orig.strings && table[orig.lang]) {
      for (var ok in orig.strings) { if (Object.prototype.hasOwnProperty.call(orig.strings, ok)) table[orig.lang][ok] = orig.strings[ok]; }
    }

    api.t = function (key, vars) {
      var s = (table[api.lang] && table[api.lang][key]);
      if (s == null) s = (table.en && table.en[key]);
      if (s == null) s = key;
      if (vars) s = String(s).replace(/\{(\w+)\}/g, function (m, k) { return vars[k] != null ? vars[k] : m; });
      return s;
    };

    function varsOf(el) {
      var spec = el.getAttribute('data-i18n-vars'), out = null;
      if (!spec) return null;
      spec.split(';').forEach(function (part) {
        var i = part.indexOf('=');
        if (i > 0) { out = out || {}; out[part.slice(0, i).trim()] = part.slice(i + 1).trim(); }
      });
      return out;
    }

    function apply() {
      var lang = api.lang;
      document.documentElement.lang = lang;
      [].forEach.call(document.querySelectorAll('[data-i18n]'), function (el) { el.textContent = api.t(el.getAttribute('data-i18n'), varsOf(el)); });
      [].forEach.call(document.querySelectorAll('[data-i18n-html]'), function (el) { el.innerHTML = api.t(el.getAttribute('data-i18n-html'), varsOf(el)); });
      [].forEach.call(document.querySelectorAll('[data-i18n-attr]'), function (el) {
        el.getAttribute('data-i18n-attr').split(';').forEach(function (pair) {
          var p = pair.split(':');
          if (p.length === 2 && p[0].trim()) el.setAttribute(p[0].trim(), api.t(p[1].trim(), varsOf(el)));
        });
      });
      relabelRelated(lang);
      if (onChange) onChange(lang);
    }

    /* kept for pages that call it; the language does not change after load */
    api.set = function () { apply(); };

    [].forEach.call(document.querySelectorAll('[data-lang-toggle]'), function (b) { b.remove(); });

    apply();
    /* the site prints the "More tools" strip after the page's own script: relabel it once it exists */
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', function () { relabelRelated(api.lang); });
    }
    return api;
  }

  /* Pages that do not call setup() still get the "More tools" strip in their <html lang>. */
  function followHtmlLang() {
    var l = (document.documentElement.lang || '').toLowerCase();
    if (/^tr\b/.test(l)) relabelRelated('tr');
    else if (/^en\b/.test(l)) relabelRelated('en');
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', followHtmlLang);
  else followHtmlLang();
  if (window.MutationObserver) {
    new MutationObserver(followHtmlLang).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  }

  /* English table from the page itself: every data-i18n / data-i18n-html / data-i18n-attr key the
     script's own table does not define takes the text written in the HTML.
       const I18N = { en: ToolI18n.harvest({ extra: "..." }), tr: {...} }; */
  function harvest(en) {
    en = en || {};
    [].forEach.call(document.querySelectorAll('[data-i18n]'), function (el) {
      var k = el.getAttribute('data-i18n'); if (!(k in en)) en[k] = el.textContent.trim().replace(/\s+/g, ' ');
    });
    [].forEach.call(document.querySelectorAll('[data-i18n-html]'), function (el) {
      var k = el.getAttribute('data-i18n-html'); if (!(k in en)) en[k] = el.innerHTML;
    });
    [].forEach.call(document.querySelectorAll('[data-i18n-attr]'), function (el) {
      el.getAttribute('data-i18n-attr').split(';').forEach(function (p) {
        var q = p.split(':'); if (q.length !== 2) return;
        var a = q[0].trim(), k = q[1].trim();
        if (a && !(k in en) && el.hasAttribute(a)) en[k] = el.getAttribute(a);
      });
    });
    return en;
  }

  /* Copies text; resolves true only when the copy really happened (clipboard API, then the
     execCommand fallback), so a page never says "Copied" after a failure.
       ToolI18n.copy(text).then(ok => toast(ok ? "copied" : "copyFail")); */
  function copy(text) {
    function fallback() {
      var area = document.createElement('textarea'), ok = false;
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      area.remove();
      return ok;
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).then(function () { return true; }, fallback);
    }
    return Promise.resolve(fallback());
  }

  /* Old helpers of pages that had their own language menu: the page language, and nothing to remember. */
  function pick() { return PAGE_LANG; }
  function remember() { }

  window.ToolI18n = { setup: setup, current: current, KEY: KEY, relabel: relabelRelated, harvest: harvest, copy: copy, pick: pick, remember: remember };
})();
