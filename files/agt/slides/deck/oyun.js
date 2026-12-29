/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Algoritmik Oyun Kuramı oyunları: 800×600 sahneyi ölçekler, ? düğmesiyle açıklama penceresini açar. */
(function () {
  var stages = Array.prototype.slice.call(document.querySelectorAll(".agt-oyun--stage"));
  var W = 800, H = 600;
  /* English edition: a lab whose stage (or an ancestor) has lang="en" gets English interface text */
  var isEn = function (el) { var l = el && el.closest ? el.closest("[lang]") : null; return !!l && String(l.getAttribute("lang")).toLowerCase().indexOf("en") === 0 && l !== document.documentElement; };
  /* kaydırma çubuğunun yeri sabit: çubuk açılıp kapanınca genişlik ve ölçek salınmasın */
  if (stages.length) document.documentElement.style.scrollbarGutter = "stable";

  /* telefon düzeninde ekran enine sığdırılan sabit ölçülü tahtalar (oyun-dar.css) */
  var TAHTA = ".game-container,.game-board,.board,.drops,.board-wrapper,.hex-board";
  function boards(stage) {
    /* yan tutulan telefonda tahta boya da sığar (başlık 50 px) */
    var boy = stage.parentNode.classList.contains("is-yan") ? window.innerHeight - 50 : 0;
    stage.querySelectorAll(TAHTA).forEach(function (b) {
      if (b.parentNode.closest(TAHTA)) return;
      b.style.zoom = "";
      var p = b.parentNode, cs = getComputedStyle(p);
      var room = p.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      var need = Math.max(b.offsetWidth, b.scrollWidth);
      var oran = room > 0 && need > room + 1 ? room / need : 1;
      if (boy > 0 && b.offsetHeight * oran > boy + 1) oran = boy / b.offsetHeight;
      if (oran < 1) b.style.zoom = String(Math.floor(oran * 1000) / 1000);
    });
  }

  /* ⛶ düğmesi: çerçeveyi tam ekrana alır (Esc ya da düğmeyle çıkılır) */
  function fullButton(game, frame, fit) {
    var head = game.querySelector(".agt-oyun__head");
    if (!head || !frame.requestFullscreen) return;
    var full = document.createElement("button"), en = isEn(game);
    full.type = "button";
    full.className = "agt-oyun__full";
    full.textContent = "⛶";
    head.insertBefore(full, head.querySelector(".agt-oyun__help") || null);
    function label() {
      var on = document.fullscreenElement === frame;
      var t = on ? (en ? "Exit full screen" : "Tam ekrandan çık") : (en ? "Full screen" : "Tam ekran");
      full.setAttribute("aria-label", t);
      full.title = t;
      full.setAttribute("aria-pressed", String(on));
    }
    full.addEventListener("click", function () {
      if (document.fullscreenElement === frame) document.exitFullscreen();
      else frame.requestFullscreen().catch(function () {});
    });
    document.addEventListener("fullscreenchange", function () { label(); fit(); });
    label();
  }

  /* 800×600 sahnesi olmayan oyunlar (Asansör, Kestirme Yol): sayfada boyu içeriğe göre uzar,
     tam ekranda bütünü pencereye sığacak kadar büyür ve ortalanır */
  document.querySelectorAll(".agt-lift.agt-oyun").forEach(function (game) {
    var frame = document.createElement("div");
    frame.className = "agt-oyun-serbest";
    game.parentNode.insertBefore(frame, game);
    frame.appendChild(game);
    function fit() {
      if (document.fullscreenElement !== frame) { game.style.transform = ""; return; }
      var w = window.innerWidth, h = window.innerHeight, gw = game.offsetWidth, gh = game.offsetHeight;
      var s = Math.max(.58, Math.min(w / gw, h / gh));
      game.style.transform = "translate(" + Math.max(0, (w - gw * s) / 2) + "px," + Math.max(0, (h - gh * s) / 2) + "px) scale(" + s + ")";
    }
    if (window.ResizeObserver) new ResizeObserver(fit).observe(game);
    window.addEventListener("resize", fit);
    fullButton(game, frame, fit);
  });

  stages.forEach(function (stage) {
    var frame = document.createElement("div");
    frame.className = "agt-oyun-frame";
    stage.parentNode.insertBefore(frame, stage);
    frame.appendChild(stage);
    function isFull() { return document.fullscreenElement === frame; }
    /* telefonda küçülen sahnenin ? düğmesi basılamayacak kadar ufalır: altına tam boy bir düğme konur */
    var soru = stage.querySelector(".agt-oyun__help"), wide = null;
    if (soru && soru.getAttribute("aria-controls") && !stage.classList.contains("agt-oyun--pencere")) {
      wide = document.createElement("button");
      wide.type = "button";
      wide.className = "agt-oyun__yardim";
      wide.hidden = true;
      wide.textContent = isEn(stage) ? "? Rules and activities" : "? Kurallar ve etkinlikler";
      wide.setAttribute("aria-haspopup", "dialog");
      wide.addEventListener("click", function () { soru.click(); });
      frame.parentNode.insertBefore(wide, frame.nextSibling);
    }
    /* .agt-oyun--pencere: sahne tam ekran olmadan da bütün pencereyi kaplar (projeksiyon);
       yükseklik 600'e göre ölçeklenir, geniş pencerede sahne yana doğru genişler */
    var pencere = stage.classList.contains("agt-oyun--pencere");
    if (pencere) frame.classList.add("agt-oyun-frame--pencere");
    /* oyun-dar.css bağlı sayfalar telefonda küçülmez, alt alta akar */
    var narrow = !pencere && document.querySelector('link[href$="oyun-dar.css"]') && window.matchMedia ? window.matchMedia("(max-width: 640px), (max-width: 960px) and (max-height: 480px)") : null;
    /* telefonda başlık tek satırdır: içindeki seçimler oyunun altına iner, geniş ekranda yerine döner */
    var bas = stage.querySelector(".agt-oyun__head"), ayar = null;
    var ekler = narrow && bas ? Array.prototype.filter.call(bas.children, function (e) { return !e.matches(".agt-oyun__titles, .agt-oyun__help, .agt-oyun__back, .agt-oyun__full"); }) : [];
    /* ayar kutusu yan düzende sağ sütunun sonuna, dik düzende oyunun altına girer;
       gövdesini kendi betiği kuran oyunda (Poker, Monopoly) gövde dolana kadar bekler */
    function yerles(yan) {
      var govde = stage.querySelector(".agt-oyun__body"), kap = stage;
      if (yan && govde) {
        var ic = Array.prototype.filter.call(govde.children, function (e) { return e !== ayar; });
        if (ic.length) kap = ic.length === 1 || ic[0].matches(".pk-room, .mp-layout") ? ic[0] : govde;
      }
      if (ayar.parentNode !== kap) kap.appendChild(ayar);
    }
    function tasi(flow, yan) {
      if (!ekler.length) return;
      if (!ayar) { ayar = document.createElement("div"); ayar.className = "agt-oyun__ayar"; }
      if (flow) {
        ekler.forEach(function (e) { ayar.appendChild(e); });
        yerles(yan);
      } else if (ayar.parentNode) {
        var once = bas.querySelector(".agt-oyun__titles").nextSibling;
        ekler.forEach(function (e) { bas.insertBefore(e, once); });
        ayar.parentNode.removeChild(ayar);
      }
    }
    var wait = 0;
    if (narrow && window.MutationObserver) new MutationObserver(function () {
      if (wait || !frame.classList.contains("is-flow")) return;
      wait = requestAnimationFrame(function () { wait = 0; if (ayar && ayar.parentNode && frame.classList.contains("is-yan")) yerles(true); boards(stage); });
    }).observe(stage, { childList: true, subtree: true });
    /* telefon: durum yazısı tahtanın üstündedir; satır sayısı değişince tahta kaymasın diye
       kutu, gördüğü en büyük boyda kalır (ekran eni değişince sıfırlanır) */
    var DURUM = ".status, .ck-status, .game-status, .commentary, .status-box, .ok-status, .turn, .msg";
    var durumEn = 0;
    if (window.ResizeObserver) {
      var durumRo = new ResizeObserver(function (list) {
        var flow = frame.classList.contains("is-flow"), yeni = window.innerWidth !== durumEn;
        durumEn = window.innerWidth;
        if (!flow || yeni) stage.querySelectorAll(DURUM).forEach(function (e) { e.style.minHeight = ""; });
        if (!flow) return;
        list.forEach(function (k) {
          var e = k.target, h = Math.ceil(e.getBoundingClientRect().height);
          if (h && h > (parseFloat(e.style.minHeight) || 0)) { e.style.boxSizing = "border-box"; e.style.minHeight = h + "px"; }
        });
      });
      stage.querySelectorAll(DURUM).forEach(function (e) { if (!e.closest("dialog")) durumRo.observe(e); });
    }
    function fit() {
      if (pencere) {
        var vw = window.innerWidth, vh = window.innerHeight;
        var ps = Math.min(vh / H, vw / W);
        var genislik = Math.max(W, Math.floor(vw / ps));
        stage.style.width = genislik + "px";
        stage.style.transform = "translate(" + Math.max(0, (vw - genislik * ps) / 2) + "px," + Math.max(0, (vh - H * ps) / 2) + "px) scale(" + ps + ")";
        frame.style.height = "";
        return;
      }
      if (isFull()) {
        /* tam ekran: sahne pencereye sığacak kadar büyür ve ortalanır */
        var s = Math.min(window.innerWidth / W, window.innerHeight / H);
        var x = (window.innerWidth - W * s) / 2, y = (window.innerHeight - H * s) / 2;
        stage.style.transform = "translate(" + x + "px," + y + "px) scale(" + s + ")";
        frame.style.height = "";
        return;
      }
      var flow = !!(narrow && narrow.matches);
      /* yan tutulan telefon: iki sütun, çizim solda, denetimler sağda */
      var yan = flow && window.matchMedia("(min-width: 560px) and (max-width: 960px) and (max-height: 480px)").matches;
      if (flow !== frame.classList.contains("is-flow") || yan !== frame.classList.contains("is-yan")) {
        frame.classList.toggle("is-yan", yan);
        frame.classList.toggle("is-flow", flow);
        tasi(flow, yan);
        if (!flow) stage.querySelectorAll(TAHTA).forEach(function (b) { b.style.zoom = ""; });
      }
      if (flow) { stage.style.transform = ""; frame.style.height = ""; if (wide) wide.hidden = true; boards(stage); return; }
      var scale = Math.min(1, frame.clientWidth / W);
      stage.style.transform = scale < 1 ? "scale(" + scale + ")" : "";
      frame.style.height = (H * scale) + "px";
      if (wide) wide.hidden = scale >= 0.75;
    }
    if (window.ResizeObserver) new ResizeObserver(fit).observe(frame);
    window.addEventListener("resize", fit);

    fullButton(stage, frame, fit);
    fit();
  });

  /* <button class="agt-oyun__help" aria-controls="dialog-id">?</button> */
  document.querySelectorAll(".agt-oyun__help").forEach(function (btn) {
    var dlg = document.getElementById(btn.getAttribute("aria-controls"));
    if (!dlg) return;
    btn.setAttribute("aria-haspopup", "dialog");
    if (!btn.getAttribute("aria-label")) btn.setAttribute("aria-label", isEn(btn) ? "About this simulator" : "Açıklama ve kurallar");
    /* dialog sahnenin dışında, belgenin kökünde dursun: ölçeklenmesin */
    document.body.appendChild(dlg);
    /* sekmeli açıklama: .agt-oyun__tabs içindeki role="tab" düğmeleri; tıklama ve ok tuşları */
    var tabs = Array.prototype.slice.call(dlg.querySelectorAll('.agt-oyun__tabs [role="tab"]'));
    var pick = function (tab) {
      tabs.forEach(function (o) {
        var on = o === tab;
        o.setAttribute("aria-selected", on ? "true" : "false");
        o.tabIndex = on ? 0 : -1;
        document.getElementById(o.getAttribute("aria-controls")).hidden = !on;
      });
      dlg.scrollTop = 0;
    };
    tabs.forEach(function (tab, i) {
      tab.addEventListener("click", function () { pick(tab); });
      tab.addEventListener("keydown", function (e) {
        var step = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (!step) return;
        e.preventDefault();
        var next = tabs[(i + step + tabs.length) % tabs.length];
        pick(next);
        next.focus();
      });
    });
    btn.addEventListener("click", function () {
      if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
    });
    dlg.addEventListener("click", function (e) {
      var r = dlg.getBoundingClientRect();
      var outside = e.target === dlg && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom);
      if (outside || e.target.closest(".agt-oyun__close")) { if (dlg.close) dlg.close(); else dlg.removeAttribute("open"); }
    });
  });
})();
