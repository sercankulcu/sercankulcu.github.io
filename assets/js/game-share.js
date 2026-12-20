/* Share a game result.
   - Touch devices with a share sheet (phones, tablets): the system sheet opens.
   - Elsewhere (computers): a small menu opens under the button with X, WhatsApp, Facebook,
     LinkedIn, Telegram, Gmail, the e-mail app and copy. Each site opens in a new tab with the text and link
     filled in; copy writes a short note under the button.

   GameShare.share(text, noteElement, { copied: "...", failed: "..." })
     returns a promise of "shared", "cancelled", "menu", "copied" or "failed".
   GameShare.link()  the page address without query or hash, for the end of the text. */
(function () {
  "use strict";

  var LABELS = {
    en: { title: "Share", copy: "Copy text", email: "E-mail app", close: "Close",
          paste: "Text copied. Paste it into your post." },
    tr: { title: "Paylaş", copy: "Metni kopyala", email: "E-posta uygulaması", close: "Kapat",
          paste: "Metin kopyalandı. Gönderine yapıştırabilirsin." }
  };

  function lang() {
    var l = "";
    try { if (window.ToolI18n && ToolI18n.current) l = ToolI18n.current(); } catch (error) { l = ""; }
    if (!l) l = (document.documentElement.getAttribute("lang") || "en").slice(0, 2);
    return LABELS[l] ? l : "en";
  }

  function link() {
    return location.origin + location.pathname;
  }

  function copyFallback(text) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.top = "0";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (error) { ok = false; }
    area.remove();
    return ok;
  }

  async function copy(text, note, msgs) {
    var ok = false;
    try {
      await navigator.clipboard.writeText(text);
      ok = true;
    } catch (error) {
      ok = copyFallback(text);
    }
    if (note && msgs) note.textContent = ok ? msgs.copied : msgs.failed;
    return ok ? "copied" : "failed";
  }

  /* ---------- the menu ---------- */

  var STYLE = [
    ".gs-menu{position:fixed;z-index:10000;width:236px;max-width:calc(100vw - 16px);padding:6px;",
    "border:1px solid var(--global-border-color,#d1d5db);border-radius:14px;",
    "background:var(--global-bg-color,#fff);color:var(--global-text-color,#1f2937);",
    "box-shadow:0 14px 40px rgba(0,0,0,.22);font:15px/1.3 system-ui,-apple-system,'Segoe UI',sans-serif;text-align:left}",
    ".gs-menu-head{display:flex;align-items:center;justify-content:space-between;padding:4px 6px 6px 10px;font-weight:800}",
    ".gs-menu-close{width:32px;height:32px;border:0;border-radius:50%;background:transparent;color:inherit;font-size:1.25rem;line-height:1;cursor:pointer}",
    ".gs-menu-item{display:flex;align-items:center;gap:10px;width:100%;min-height:40px;padding:8px 10px;border:0;border-radius:9px;",
    "background:transparent;color:inherit;font:inherit;text-align:left;text-decoration:none;cursor:pointer}",
    ".gs-menu-item:hover,.gs-menu-item:focus-visible,.gs-menu-close:hover,.gs-menu-close:focus-visible{",
    "background:color-mix(in srgb,var(--global-text-color,#1f2937) 9%,transparent);outline:none}",
    ".gs-menu-ico{display:grid;place-items:center;width:26px;height:26px;flex:0 0 26px;border-radius:7px;color:#fff;font-weight:800;font-size:13px}",
    ".gs-menu-sep{height:1px;margin:4px 6px;background:var(--global-border-color,#d1d5db)}"
  ].join("");

  var open = null;

  function ensureStyle() {
    if (document.getElementById("gs-menu-style")) return;
    var s = document.createElement("style");
    s.id = "gs-menu-style";
    s.textContent = STYLE;
    document.head.appendChild(s);
  }

  function close(returnFocus) {
    if (!open) return;
    var o = open;
    open = null;
    document.removeEventListener("keydown", o.onKey, true);
    document.removeEventListener("pointerdown", o.onDown, true);
    window.removeEventListener("resize", o.onResize);
    window.removeEventListener("scroll", o.onResize, true);
    o.menu.remove();
    if (returnFocus && o.anchor && o.anchor.focus) o.anchor.focus({ preventScroll: true });
  }

  function place(menu, anchor) {
    var r = anchor && anchor.getBoundingClientRect ? anchor.getBoundingClientRect()
      : { left: innerWidth / 2 - 118, right: innerWidth / 2 + 118, top: innerHeight / 2, bottom: innerHeight / 2, width: 236 };
    var w = menu.offsetWidth, h = menu.offsetHeight;
    var left = Math.min(Math.max(8, r.left + r.width / 2 - w / 2), innerWidth - w - 8);
    var top = r.bottom + 8;
    if (top + h > innerHeight - 8 && r.top - h - 8 >= 8) top = r.top - h - 8;
    top = Math.min(Math.max(8, top), Math.max(8, innerHeight - h - 8));
    menu.style.left = Math.round(left) + "px";
    menu.style.top = Math.round(top) + "px";
  }

  function showMenu(text, note, msgs, anchor) {
    close(false);
    ensureStyle();
    var L = LABELS[lang()];
    var url = link();
    var bare = text.split(url).join("").replace(/\s+$/, "");
    var enc = encodeURIComponent;
    var targets = [
      /* X web intent (docs.x.com): text and url as separate parameters; the card comes from url */
      { name: "X", color: "#000", ico: "X", href: "https://x.com/intent/tweet?text=" + enc(bare) + "&url=" + enc(url) },
      /* api.whatsapp.com, not wa.me: the wa.me redirect turns newer emoji (🪙, 🧩…) into "�" */
      { name: "WhatsApp", color: "#25d366", ico: "W", href: "https://api.whatsapp.com/send?text=" + enc(text) },
      /* Facebook and LinkedIn take only the link and build the card from the page's og: tags;
         they do not allow prefilled text, so the text is copied for the user to paste */
      { name: "Facebook", color: "#1877f2", ico: "f", paste: true, href: "https://www.facebook.com/sharer/sharer.php?u=" + enc(url) },
      { name: "LinkedIn", color: "#0a66c2", ico: "in", paste: true, href: "https://www.linkedin.com/sharing/share-offsite/?url=" + enc(url) },
      { name: "Telegram", color: "#229ed9", ico: "T", href: "https://t.me/share/url?url=" + enc(url) + "&text=" + enc(bare) },
      /* Gmail in the browser works without a mail program; mailto needs one set up in the
         system (on many Windows PCs nothing opens), so it comes second */
      { name: "Gmail", color: "#ea4335", ico: "M", href: "https://mail.google.com/mail/?view=cm&fs=1&su=" + enc(document.title) + "&body=" + enc(text) },
      { name: L.email, color: "#6b7280", ico: "@", href: "mailto:?subject=" + enc(document.title) + "&body=" + enc(text) }
    ];

    var menu = document.createElement("div");
    menu.className = "gs-menu";
    menu.setAttribute("role", "dialog");
    menu.setAttribute("aria-label", L.title);

    var head = document.createElement("div");
    head.className = "gs-menu-head";
    var title = document.createElement("span");
    title.textContent = L.title;
    var x = document.createElement("button");
    x.type = "button";
    x.className = "gs-menu-close";
    x.setAttribute("aria-label", L.close);
    x.textContent = "×";
    x.addEventListener("click", function () { close(true); });
    head.appendChild(title);
    head.appendChild(x);
    menu.appendChild(head);

    targets.forEach(function (t) {
      var a = document.createElement("a");
      a.className = "gs-menu-item";
      a.href = t.href;
      if (t.href.indexOf("mailto:") !== 0) {
        a.target = "_blank";
        a.rel = "noopener";
      }
      var i = document.createElement("span");
      i.className = "gs-menu-ico";
      i.style.background = t.color;
      i.setAttribute("aria-hidden", "true");
      i.textContent = t.ico;
      a.appendChild(i);
      a.appendChild(document.createTextNode(t.name));
      a.addEventListener("click", function () {
        if (t.paste) copy(bare, note, { copied: L.paste, failed: msgs ? msgs.failed : "" });
        setTimeout(function () { close(false); }, 0);
      });
      menu.appendChild(a);
    });

    var sep = document.createElement("div");
    sep.className = "gs-menu-sep";
    menu.appendChild(sep);

    var c = document.createElement("button");
    c.type = "button";
    c.className = "gs-menu-item";
    var ci = document.createElement("span");
    ci.className = "gs-menu-ico";
    ci.style.background = "#374151";
    ci.setAttribute("aria-hidden", "true");
    ci.textContent = "⧉";
    c.appendChild(ci);
    c.appendChild(document.createTextNode(L.copy));
    c.addEventListener("click", function () {
      close(true);
      copy(text, note, msgs);
    });
    menu.appendChild(c);

    document.body.appendChild(menu);
    place(menu, anchor);

    var items = Array.prototype.slice.call(menu.querySelectorAll("a, button"));
    var o = {
      menu: menu,
      anchor: anchor,
      onKey: function (e) {
        if (e.key === "Escape") { e.preventDefault(); close(true); return; }
        if (e.key === "Tab") {
          var i = items.indexOf(document.activeElement);
          if (e.shiftKey && i <= 0) { e.preventDefault(); items[items.length - 1].focus(); }
          else if (!e.shiftKey && i === items.length - 1) { e.preventDefault(); items[0].focus(); }
          return;
        }
        if (e.key === "ArrowDown" || e.key === "ArrowUp") {
          e.preventDefault();
          var k = items.indexOf(document.activeElement);
          k = e.key === "ArrowDown" ? (k + 1) % items.length : (k - 1 + items.length) % items.length;
          items[k].focus();
        }
      },
      onDown: function (e) {
        if (!menu.contains(e.target) && e.target !== anchor) close(false);
      },
      onResize: function () { place(menu, anchor); }
    };
    open = o;
    document.addEventListener("keydown", o.onKey, true);
    document.addEventListener("pointerdown", o.onDown, true);
    window.addEventListener("resize", o.onResize);
    window.addEventListener("scroll", o.onResize, true);
    items[1].focus({ preventScroll: true });
  }

  async function share(text, note, msgs) {
    if (note) note.textContent = "";
    var anchor = document.activeElement && document.activeElement !== document.body ? document.activeElement : null;
    var coarse = false;
    try { coarse = window.matchMedia("(pointer: coarse)").matches; } catch (error) { coarse = false; }
    if (navigator.share && coarse) {
      try {
        await navigator.share({ text: text });
        return "shared";
      } catch (error) {
        if (error && error.name === "AbortError") return "cancelled";
        return copy(text, note, msgs);
      }
    }
    if (open && open.anchor === anchor) { close(true); return "cancelled"; }
    showMenu(text, note, msgs, anchor);
    return "menu";
  }

  window.GameShare = { share: share, link: link };
})();
