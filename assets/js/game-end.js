/* The window that opens when a game ends: result, record, play again and share.
   One look and one wording for all the games.

   GameEnd.open({
     label:  small line above the title ("Time's up"),
     title:  "Game over" when left out,
     score:  the big number or text,
     lines:  ["Best: 80", ...],            record: true adds the "New record" badge,
     again:  function,                     againLabel: other text for the button,
     share:  function that returns the text to share,
     closeLabel: other text for the third button ("Look at the board"),
     onClose: function to run when that button is pressed,
     missed: [{ q, a, you, img }],         questions answered wrongly,
     words:  { title, list },              a plain list of words,
     delay:  ms to wait first, so the last move can be seen
   })
   GameEnd.close()          closes the window and drops one that is still waiting.
   GameEnd.missed(items)    the same list of wrong answers as an element, for pages with
                            a result card of their own (null when nothing was missed). */
(function () {
  "use strict";

  var LABELS = {
    en: { over: "Game over", again: "Play again", share: "Share result", look: "Close",
          record: "🏆 New record!", missed: "Missed questions", you: "Your answer: {a}", none: "No answer",
          copied: "Result copied. Paste it anywhere to share.", failed: "The result could not be copied." },
    tr: { over: "Oyun bitti", again: "Yeniden oyna", share: "Sonucu paylaş", look: "Kapat",
          record: "🏆 Yeni rekor!", missed: "Yanlış cevaplar", you: "Verilen cevap: {a}", none: "Cevap verilmedi",
          copied: "Sonuç kopyalandı, istenen yere yapıştırılabilir.", failed: "Sonuç kopyalanamadı." }
  };

  function labels() {
    var l = "";
    try { if (window.ToolI18n && ToolI18n.current) l = ToolI18n.current(); } catch (error) { l = ""; }
    if (!l) l = (document.documentElement.getAttribute("lang") || "en").slice(0, 2);
    return LABELS[l] || LABELS.en;
  }

  var STYLE = [
    ".ge-dialog{width:min(420px,calc(100vw - 24px));max-height:min(86vh,720px);padding:22px 20px 18px;overflow:auto;",
    "border:1px solid var(--global-border-color,#d1d5db);border-radius:20px;box-sizing:border-box;",
    "background:var(--global-bg-color,#fff);color:var(--global-text-color,#1f2937);",
    "box-shadow:0 24px 70px rgba(0,0,0,.32);text-align:center}",
    ".ge-dialog::backdrop{background:rgba(0,0,0,.5)}",
    ".ge-dialog p,.ge-dialog h2,.ge-dialog h3{margin:0}",
    ".ge-label{font-size:.8rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#b0501a}",
    ":root[data-theme=dark] .ge-label{color:#f0a36b}",
    ".ge-dialog h2.ge-title{margin-top:4px;border:0;padding:0;font-size:1.45rem;line-height:1.2}",
    ".ge-score{margin:8px 0 2px;font-size:2.7rem;font-weight:900;line-height:1.1;overflow-wrap:anywhere}",
    ".ge-line{margin-top:6px!important;font-size:.95rem;line-height:1.4}",
    ".ge-record{display:inline-block;margin-top:8px!important;padding:4px 12px;border-radius:999px;background:#ffe9a8;color:#5c4300;font-size:.9rem;font-weight:800}",
    ".ge-actions{display:grid;gap:8px;margin-top:16px}",
    ".ge-btn{min-height:46px;padding:10px 16px;border:1px solid var(--global-border-color,#d1d5db);border-radius:999px;",
    "background:transparent;color:inherit;font:inherit;font-weight:800;cursor:pointer}",
    ".ge-btn:hover{background:color-mix(in srgb,var(--global-text-color,#1f2937) 8%,transparent)}",
    ".ge-btn.is-primary{border-color:var(--tool-primary,#164b5b);background:var(--tool-primary,#164b5b);color:#fff}",
    ".ge-btn.is-primary:hover{background:var(--tool-primary-hover,#12404d)}",
    ".ge-btn:focus-visible{outline:3px solid var(--global-link-color,#2a7ae2);outline-offset:2px}",
    ".ge-note{font-size:.85rem}.ge-note:empty{display:none}",
    ".ge-list{margin-top:18px;text-align:left}",
    ".ge-list h3{margin:0 0 6px;border:0;padding:0;font-size:1rem}",
    ".ge-list ol{margin:0;padding:0;list-style:none}",
    ".ge-list li{display:flex;align-items:center;gap:10px;margin:0;padding:8px 0;border-top:1px solid var(--global-border-color,#d1d5db);font-size:.9rem;line-height:1.35}",
    ".ge-list img{flex:0 0 48px;width:48px;height:auto;margin:0;border:1px solid var(--global-border-color,#d1d5db);border-radius:4px}",
    ".ge-list span{display:block}",
    ".ge-you{opacity:.8;font-size:.84rem}",
    ".ge-words{font-size:.92rem;line-height:1.7;overflow-wrap:anywhere}",
    "@media(prefers-reduced-motion:no-preference){.ge-dialog[open]{animation:ge-in .18s ease-out}@keyframes ge-in{from{opacity:0}to{opacity:1}}}"
  ].join("");

  var dialog = null;
  var waiting = 0;

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = text;
    return e;
  }

  function ensureStyle() {
    if (document.getElementById("ge-style")) return;
    var s = document.createElement("style");
    s.id = "ge-style";
    s.textContent = STYLE;
    document.head.appendChild(s);
  }

  function missed(items) {
    if (!items || !items.length) return null;
    ensureStyle();
    var L = labels();
    var box = el("div", "ge-list");
    box.appendChild(el("h3", "", L.missed + " (" + items.length + ")"));
    var list = el("ol");
    items.forEach(function (m) {
      var li = el("li");
      if (m.img) {
        var img = el("img");
        img.src = m.img;
        img.alt = "";
        li.appendChild(img);
      }
      var body = el("div");
      if (m.q) body.appendChild(el("span", "", m.q));
      body.appendChild(el("b", "", "✓ " + m.a));
      body.appendChild(el("span", "ge-you", m.you ? L.you.replace("{a}", function () { return m.you; }) : L.none));
      li.appendChild(body);
      list.appendChild(li);
    });
    box.appendChild(list);
    return box;
  }

  function close() {
    clearTimeout(waiting);
    waiting = 0;
    if (!dialog) return;
    var d = dialog;
    dialog = null;
    if (d.open) d.close();
    d.remove();
  }

  function button(text, cls, fn) {
    var b = el("button", "ge-btn" + (cls ? " " + cls : ""), text);
    b.type = "button";
    b.addEventListener("click", fn);
    return b;
  }

  function show(o) {
    close();
    ensureStyle();
    var L = labels();
    var d = el("dialog", "ge-dialog");
    d.setAttribute("aria-labelledby", "ge-title");
    if (o.label) d.appendChild(el("p", "ge-label", o.label));
    var title = el("h2", "ge-title", o.title || L.over);
    title.id = "ge-title";
    d.appendChild(title);
    if (o.score !== undefined && o.score !== null && o.score !== "") d.appendChild(el("div", "ge-score", String(o.score)));
    if (o.record) d.appendChild(el("p", "ge-record", L.record));
    (o.lines || []).forEach(function (line) { if (line) d.appendChild(el("p", "ge-line", line)); });

    var actions = el("div", "ge-actions");
    var first = null;
    if (o.again) {
      first = button(o.againLabel || L.again, "is-primary", function () { close(); o.again(); });
      actions.appendChild(first);
    }
    var note = el("p", "ge-note");
    note.setAttribute("role", "status");
    note.setAttribute("aria-live", "polite");
    if (o.share && window.GameShare) {
      actions.appendChild(button(L.share, "", function () {
        GameShare.share(o.share(), note, { copied: L.copied, failed: L.failed });
      }));
      actions.appendChild(note);
    }
    actions.appendChild(button(o.closeLabel || L.look, "", function () { close(); if (o.onClose) o.onClose(); }));
    d.appendChild(actions);

    var list = missed(o.missed);
    if (list) d.appendChild(list);
    if (o.words && o.words.list.length) {
      var box = el("div", "ge-list");
      box.appendChild(el("h3", "", o.words.title));
      box.appendChild(el("p", "ge-words", o.words.list.join(" · ")));
      d.appendChild(box);
    }

    /* Keys pressed in here must not reach the game underneath. */
    d.addEventListener("keydown", function (event) { event.stopPropagation(); });
    d.addEventListener("close", function () { if (dialog === d) close(); });
    document.body.appendChild(d);
    dialog = d;
    d.showModal();
    (first || actions.lastChild).focus({ preventScroll: true });
    d.scrollTop = 0;
  }

  function open(o) {
    close();
    if (o.delay) waiting = setTimeout(function () { show(o); }, o.delay);
    else show(o);
  }

  window.GameEnd = { open: open, close: close, missed: missed };
})();
