/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* İleri Algoritmalar simülatörleri: 800×600 sahneyi ölçekler, ? düğmesiyle açıklama penceresini açar. */
(function () {
  var stages = Array.prototype.slice.call(document.querySelectorAll(".algo-stage--stage"));
  var W = 800, H = 600;
  /* iki dilli: lang="en" olan sunum ya da sayfada arayüz metni İngilizce */
  var deckEl = document.getElementById("ds-deck");
  var EN = String((deckEl && deckEl.getAttribute("lang")) || document.documentElement.getAttribute("lang") || "tr").toLowerCase().indexOf("en") === 0;
  var tx = function (tr, en) { return EN ? en : tr; };
  /* kaydırma çubuğunun yeri sabit: çubuk açılıp kapanınca genişlik ve ölçek salınmasın */
  if (stages.length) document.documentElement.style.scrollbarGutter = "stable";

  /* telefon: stage-dar.css bağlı sayfalarda sahne küçülmez, bölümler alt alta akar */
  var narrow = document.querySelector('link[href*="stage-dar.css"]') && window.matchMedia ? window.matchMedia("(max-width: 640px), (max-width: 960px) and (max-height: 480px)") : null;

  stages.forEach(function (stage) {
    var frame = document.createElement("div");
    frame.className = "algo-stage-frame";
    stage.parentNode.insertBefore(frame, stage);
    frame.appendChild(stage);
    function isFull() { return document.fullscreenElement === frame; }
    function fit() {
      var flow = !!(narrow && narrow.matches) && !isFull();
      /* yan tutulan telefon: iki sütun, çizim solda, denetimler sağda */
      frame.classList.toggle("is-yan", flow && window.matchMedia("(min-width: 560px) and (max-width: 960px) and (max-height: 480px)").matches);
      frame.classList.toggle("is-flow", flow);
      if (flow) { stage.style.transform = ""; frame.style.height = ""; return; }
      if (isFull()) {
        /* tam ekran: sahne pencereye sığacak kadar büyür ve ortalanır */
        var s = Math.min(window.innerWidth / W, window.innerHeight / H);
        var x = (window.innerWidth - W * s) / 2, y = (window.innerHeight - H * s) / 2;
        stage.style.transform = "translate(" + x + "px," + y + "px) scale(" + s + ")";
        frame.style.height = "";
        return;
      }
      var scale = Math.min(1, frame.clientWidth / W);
      stage.style.transform = scale < 1 ? "scale(" + scale + ")" : "";
      frame.style.height = (H * scale) + "px";
    }
    if (window.ResizeObserver) new ResizeObserver(fit).observe(frame);
    window.addEventListener("resize", fit);

    /* ⛶ düğmesi: sahneyi tam ekrana alır (Esc ya da düğmeyle çıkılır) */
    var head = stage.querySelector(".algo-stage__head");
    if (head && frame.requestFullscreen) {
      var full = document.createElement("button");
      full.type = "button";
      full.className = "algo-stage__full";
      full.textContent = "⛶";
      var help = head.querySelector(".algo-stage__help");
      head.insertBefore(full, help || null);
      var label = function () {
        var t = isFull() ? tx("Tam ekrandan çık", "Exit full screen") : tx("Tam ekran", "Full screen");
        full.setAttribute("aria-label", t);
        full.title = t;
        full.setAttribute("aria-pressed", String(isFull()));
      };
      full.addEventListener("click", function () {
        if (isFull()) document.exitFullscreen();
        else frame.requestFullscreen().catch(function () {});
      });
      document.addEventListener("fullscreenchange", function () { label(); fit(); });
      label();
    }
    fit();
  });

  /* Enter: sayı ya da metin kutusundan sonra gelen ilk düğmeye basar */
  stages.forEach(function (stage) {
    stage.addEventListener("keydown", function (e) {
      var el = e.target;
      if (e.key !== "Enter" || e.isComposing || !el.matches('input[type="number"], input[type="text"], input:not([type])')) return;
      var btn = Array.prototype.find.call(stage.querySelectorAll("button"), function (b) {
        return el.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING;
      });
      if (btn && !btn.disabled) { e.preventDefault(); btn.click(); }
    });
  });

  /* <button class="algo-stage__help" aria-controls="dialog-id">?</button> */
  document.querySelectorAll(".algo-stage__help").forEach(function (btn) {
    var dlg = document.getElementById(btn.getAttribute("aria-controls"));
    if (!dlg) return;
    btn.setAttribute("aria-haspopup", "dialog");
    if (!btn.getAttribute("aria-label")) btn.setAttribute("aria-label", tx("Açıklama ve kurallar", "Description and rules"));
    /* dialog sahnenin dışında, belgenin kökünde dursun: ölçeklenmesin */
    document.body.appendChild(dlg);
    btn.addEventListener("click", function () {
      if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
    });
    dlg.addEventListener("click", function (e) {
      var r = dlg.getBoundingClientRect();
      var outside = e.target === dlg && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom);
      if (outside || e.target.closest(".algo-stage__close")) { if (dlg.close) dlg.close(); else dlg.removeAttribute("open"); }
    });
  });
})();
