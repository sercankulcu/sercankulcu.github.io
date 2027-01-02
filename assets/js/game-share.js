/* Share a game result.
   - Touch devices with a share sheet (phones, tablets): the system sheet opens.
   - Elsewhere (computers): a small menu opens under the button with X, WhatsApp, Facebook,
     LinkedIn, Telegram, Gmail, the e-mail app and copy. Each site opens in a new tab with the text and link
     filled in; copy writes a short note under the button.

   GameShare.share(text, noteElement, { copied: "...", failed: "...", url: "..." })   url: when the text ends with another address than link()
     returns a promise of "shared", "cancelled", "menu", "copied" or "failed".
   GameShare.link()  the page address without query or hash, for the end of the text. */
(function () {
  "use strict";

  var LABELS = {
    en: { title: "Share", copy: "Copy text", email: "E-mail app", close: "Close",
          paste: "Text copied. Paste it into your post.",
          copied: "Copied. Paste it anywhere to share.", failed: "The text could not be copied." },
    tr: { title: "Paylaş", copy: "Metni kopyala", email: "E-posta uygulaması", close: "Kapat",
          paste: "Metin kopyalandı. Gönderine yapıştırabilirsin.",
          copied: "Kopyalandı. Yapıştırıp paylaşabilirsin.", failed: "Metin kopyalanamadı." }
  };

  /* Brand marks from Simple Icons (simpleicons.org, CC0), drawn white on the brand colour */
  var ICONS = {
    x: "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z",
    whatsapp: "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z",
    facebook: "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z",
    linkedin: "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
    telegram: "M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z",
    gmail: "M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145C21.69 2.28 24 3.434 24 5.457z"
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
    ".gs-menu-ico svg{display:block}",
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
    tell("gs-close");
    if (returnFocus && o.anchor && o.anchor.focus) o.anchor.focus({ preventScroll: true });
  }

  function place(menu, anchor) {
    var r = anchor && anchor.getBoundingClientRect ? anchor.getBoundingClientRect()
      : { left: innerWidth / 2 - 118, right: innerWidth / 2 + 118, top: innerHeight / 2, bottom: innerHeight / 2, width: 236 };
    var w = menu.offsetWidth, h = menu.offsetHeight;
    var left = Math.min(Math.max(8, r.left + r.width / 2 - w / 2), innerWidth - w - 8);
    var top = r.bottom + 8;
    if (top + h > innerHeight - 8) {
      if (r.top - h - 8 >= 8) top = r.top - h - 8;
      else if (anchor) {
        /* no room below or above: beside the button, so that it stays in sight */
        var side = r.right + 8 + w <= innerWidth - 8 ? r.right + 8 : r.left - 8 - w;
        if (side >= 8) { left = side; top = r.top + r.height / 2 - h / 2; }
      }
    }
    top = Math.min(Math.max(8, top), Math.max(8, innerHeight - h - 8));
    menu.style.left = Math.round(left) + "px";
    menu.style.top = Math.round(top) + "px";
  }

  function showMenu(text, note, msgs, anchor) {
    close(false);
    ensureStyle();
    var L = LABELS[lang()];
    var url = msgs && msgs.url || link();
    var bare = text.split(url).join("").replace(/\s+$/, "");
    /* X counts 280 characters with the link (23): long texts (a tarot reading) are cut
       at a line break so the post still fits */
    var forX = bare;
    if (forX.length > 240) {
      var cut = "", lines = forX.split("\n");
      for (var li = 0; li < lines.length; li++) {
        var next = cut ? cut + "\n" + lines[li] : lines[li];
        if (next.length > 236) break;
        cut = next;
      }
      forX = (cut || forX.slice(0, 236)).replace(/\s+$/, "") + " …";
    }
    var enc = encodeURIComponent;
    var targets = [
      /* X web intent (docs.x.com): text and url as separate parameters; the card comes from url */
      { name: "X", color: "#000000", icon: "x", href: "https://x.com/intent/tweet?text=" + enc(forX) + "&url=" + enc(url) },
      /* api.whatsapp.com, not wa.me: the wa.me redirect turns newer emoji (🪙, 🧩…) into "�" */
      { name: "WhatsApp", color: "#25D366", icon: "whatsapp", href: "https://api.whatsapp.com/send?text=" + enc(text) },
      /* Facebook and LinkedIn take only the link and build the card from the page's og: tags;
         they do not allow prefilled text, so the text is copied for the user to paste */
      { name: "Facebook", color: "#0866FF", icon: "facebook", paste: true, href: "https://www.facebook.com/sharer/sharer.php?u=" + enc(url) },
      { name: "LinkedIn", color: "#0A66C2", icon: "linkedin", paste: true, href: "https://www.linkedin.com/sharing/share-offsite/?url=" + enc(url) },
      { name: "Telegram", color: "#26A5E4", icon: "telegram", href: "https://t.me/share/url?url=" + enc(url) + "&text=" + enc(bare) },
      /* Gmail in the browser works without a mail program; mailto needs one set up in the
         system (on many Windows PCs nothing opens), so it comes second */
      { name: "Gmail", color: "#EA4335", icon: "gmail", href: "https://mail.google.com/mail/?view=cm&fs=1&su=" + enc(document.title) + "&body=" + enc(text) },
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
      if (t.icon) {
        var svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
        svg.setAttribute("viewBox", "0 0 24 24");
        svg.setAttribute("width", "15");
        svg.setAttribute("height", "15");
        svg.setAttribute("focusable", "false");
        var path = document.createElementNS("http://www.w3.org/2000/svg", "path");
        path.setAttribute("d", ICONS[t.icon]);
        path.setAttribute("fill", "#fff");
        svg.appendChild(path);
        i.appendChild(svg);
      } else {
        i.textContent = t.ico;
      }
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

    /* Inside an open <dialog> the rest of the page cannot be clicked, so the menu goes in there;
       in full screen only the full screen element is drawn. */
    /* Keys pressed in the menu are not moves in the game behind it. */
    menu.addEventListener("keydown", function (e) { e.stopPropagation(); });
    ((anchor && anchor.closest && anchor.closest("dialog[open]")) || document.fullscreenElement || document.body).appendChild(menu);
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
        if (!menu.contains(e.target) && !(anchor && anchor.contains(e.target))) close(false);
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

  /* Safari does not focus a button that is clicked, so the button is remembered from the click itself */
  var pressed = null, pressedAt = 0;
  document.addEventListener("click", function (e) {
    if (open && open.menu.contains(e.target)) return;
    pressed = e.target.closest ? e.target.closest("button, a, [role='button'], summary") : null;
    pressedAt = Date.now();
  }, true);

  function pressedButton() {
    if (pressed && Date.now() - pressedAt < 1500 && pressed.getClientRects().length) return pressed;
    var a = document.activeElement;
    return a && a !== document.body ? a : null;
  }

  async function share(text, note, msgs) {
    if (note) note.textContent = "";
    var anchor = pressedButton();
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

  /* A share button for pages without one of their own (Art scenes, tools): a copy of an
     existing icon button's look, placed next to it, with a note line for "copied".
     GameShare.button(neighbour, getText, { before: true|false, noteAfter: element }) */
  /* Material Icons "share" (Apache-2.0) */
  var SHARE_ICON = "M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11c.54.5 1.25.81 2.04.81 1.66 0 3-1.34 3-3s-1.34-3-3-3-3 1.34-3 3c0 .24.04.47.09.7L8.04 9.81C7.5 9.31 6.79 9 6 9c-1.66 0-3 1.34-3 3s1.34 3 3 3c.79 0 1.5-.31 2.04-.81l7.12 4.16c-.05.21-.08.43-.08.65 0 1.61 1.31 2.92 2.92 2.92s2.92-1.31 2.92-2.92-1.31-2.92-2.92-2.92z";
  function button(neighbour, getText, opts) {
    if (!neighbour || !neighbour.parentNode) return null;
    opts = opts || {};
    var L = LABELS[lang()];
    var b = document.createElement("button");
    b.type = "button";
    b.className = neighbour.className;
    b.setAttribute("aria-label", L.title);
    b.title = L.title;
    var svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("focusable", "false");
    if (opts.size) { svg.setAttribute("width", opts.size); svg.setAttribute("height", opts.size); }
    var path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    path.setAttribute("d", SHARE_ICON);
    path.setAttribute("fill", "currentColor");
    svg.appendChild(path);
    b.appendChild(svg);
    if (opts.before) neighbour.parentNode.insertBefore(b, neighbour);
    else neighbour.parentNode.insertBefore(b, neighbour.nextSibling);
    var note = document.createElement("p");
    note.className = "gs-note";
    note.setAttribute("role", "status");
    note.setAttribute("aria-live", "polite");
    note.style.cssText = "margin:6px 0 0;font-size:.82rem;text-align:center;min-height:0";
    var host = opts.noteAfter || neighbour.parentNode;
    host.parentNode.insertBefore(note, host.nextSibling);
    b.addEventListener("click", function () {
      var M = LABELS[lang()];
      share(getText(), note, { copied: M.copied, failed: M.failed });
    });
    return b;
  }

  /* A game's help button marked with data-share-page gets a share button on its left. It is there
     during the whole game and shares the game itself: name, description, link. "gs-open" and
     "gs-close" on the document let a game with a clock wait while the menu is open. */
  function tell(name) { document.dispatchEvent(new CustomEvent(name)); }

  function pageText() {
    var h = document.querySelector("h1"), d = document.querySelector('meta[name="description"]');
    return [h ? h.textContent.trim() : document.title, d ? d.content.trim() : "", link()].filter(Boolean).join("\n");
  }

  /* On a narrow phone one more button can push the title onto a second line or past the edge.
     Then the gaps, the title and at last the buttons shrink a little, until the head is as tall as before. */
  function fitHead(help, b) {
    var row = help.parentNode, h = document.querySelector("h1");
    if (!h) return;
    var all = Array.prototype.slice.call(row.querySelectorAll("button"));
    function set(gap, font, size) {
      row.style.gap = gap;
      h.style.fontSize = font;
      all.forEach(function (x) { if (x.className === help.className) x.style.width = x.style.flexBasis = size; });
    }
    h.style.transition = row.style.transition = "none"; /* the site fades sizes too, and they are measured here at once */
    all.forEach(function (x) { x.style.transition = "none"; });
    set("", "", "");
    if (innerWidth > 480 || getComputedStyle(row).display === "contents") return;
    var full = parseFloat(getComputedStyle(h).fontSize), root = document.documentElement;
    function size() { return [h.offsetHeight, Math.max(h.parentNode.offsetHeight, row.parentNode.offsetHeight), root.scrollWidth]; }
    b.style.display = "none";
    var was = size();
    b.style.display = "";
    var steps = [["", "", ""], ["5px", "", ""], ["5px", .92, ""], ["4px", .92, "38px"], ["3px", .84, "36px"], ["2px", .78, "36px"], ["2px", .72, "36px"]];
    for (var i = 0; i < steps.length; i++) {
      set(steps[i][0], steps[i][1] ? full * steps[i][1] + "px" : "", steps[i][2]);
      var now = size();
      if (now[0] <= was[0] && now[1] <= was[1] && now[2] <= Math.max(was[2], innerWidth)) return;
    }
  }

  function pageButton(help) {
    var L = LABELS[lang()], b = document.createElement("button");
    b.type = "button";
    b.className = help.className;
    b.setAttribute("data-share-button", "");
    b.setAttribute("aria-label", L.title);
    b.title = L.title;
    b.innerHTML = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path style="fill:currentColor;stroke:none" d="' + SHARE_ICON + '"/></svg>';
    help.parentNode.insertBefore(b, help);
    fitHead(help, b);
    window.addEventListener("load", function () { fitHead(help, b); });
    window.addEventListener("resize", function () { fitHead(help, b); });
    /* The short "copied" line floats, so the game does not move. */
    var note = document.createElement("p"), timer = 0;
    note.setAttribute("role", "status");
    note.style.cssText = "position:fixed;left:50%;bottom:24px;z-index:10001;transform:translateX(-50%);max-width:calc(100vw - 32px);margin:0;padding:10px 16px;border-radius:10px;background:#1f2937;color:#fff;font-size:.9rem;opacity:0;pointer-events:none";
    document.body.appendChild(note);
    new MutationObserver(function () {
      clearTimeout(timer);
      note.style.opacity = note.textContent ? "1" : "0";
      if (note.textContent) timer = setTimeout(function () { note.textContent = ""; }, 3000);
    }).observe(note, { childList: true });
    b.addEventListener("click", function () {
      var M = LABELS[lang()];
      tell("gs-open");
      share(pageText(), note, { copied: M.copied, failed: M.failed }).then(function (r) { if (r !== "menu") tell("gs-close"); });
    });
  }

  function pageButtons() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-share-page]"), pageButton);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", pageButtons);
  else pageButtons();

  window.GameShare = { share: share, link: link, button: button };
})();
