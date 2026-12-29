/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Algoritmik Oyun Kuramı oyunları: 800×600 sahneyi ölçekler, ? düğmesiyle açıklama penceresini açar. */
(function () {
  var stages = Array.prototype.slice.call(document.querySelectorAll(".agt-oyun--stage"));
  var W = 800, H = 600;
  /* English edition: a lab whose stage (or an ancestor) has lang="en" gets English interface text */
  var isEn = function (el) { var l = el && el.closest ? el.closest("[lang]") : null; return !!l && String(l.getAttribute("lang")).toLowerCase().indexOf("en") === 0 && l !== document.documentElement; };
  /* kaydırma çubuğunun yeri sabit: çubuk açılıp kapanınca genişlik ve ölçek salınmasın */
  if (stages.length) document.documentElement.style.scrollbarGutter = "stable";

  stages.forEach(function (stage) {
    var frame = document.createElement("div");
    frame.className = "agt-oyun-frame";
    stage.parentNode.insertBefore(frame, stage);
    frame.appendChild(stage);
    /* simülatörler telefonda küçülmez, alt alta akar (oyun-dar.css) */
    var flows = !!(stage.matches(".osim") || stage.querySelector(".osim")) && !!document.querySelector('link[href$="oyun-dar.css"]');
    var narrow = flows && window.matchMedia ? window.matchMedia("(max-width: 640px), (max-width: 960px) and (max-height: 480px)") : null;
    /* çizim alanını saran kutu: telefonda yana kayar, geniş ekranda düzeni etkilemez */
    var areas = flows ? Array.prototype.map.call(stage.querySelectorAll(".osim-viz"), function (v) {
      var w = document.createElement("div");
      w.className = "osim-scroll";
      v.parentNode.insertBefore(w, v);
      w.appendChild(v);
      return w;
    }) : [];
    function isFull() { return document.fullscreenElement === frame; }
    function fit() {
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
      frame.classList.toggle("is-yan", flow && window.matchMedia("(min-width: 560px) and (max-width: 960px) and (max-height: 480px)").matches);
      if (flow !== frame.classList.contains("is-flow")) {
        frame.classList.toggle("is-flow", flow);
        areas.forEach(function (w) {
          if (flow) { w.tabIndex = 0; w.setAttribute("role", "group"); w.setAttribute("aria-label", isEn(stage) ? "Drawing area, scrolls sideways" : "Çizim alanı, yana kayar"); }
          else { w.removeAttribute("tabindex"); w.removeAttribute("role"); w.removeAttribute("aria-label"); }
        });
      }
      if (flow) { stage.style.transform = ""; frame.style.height = ""; return; }
      var scale = Math.min(1, frame.clientWidth / W);
      stage.style.transform = scale < 1 ? "scale(" + scale + ")" : "";
      frame.style.height = (H * scale) + "px";
    }
    if (window.ResizeObserver) new ResizeObserver(fit).observe(frame);
    window.addEventListener("resize", fit);

    /* ⛶ düğmesi: sahneyi tam ekrana alır (Esc ya da düğmeyle çıkılır) */
    var head = stage.querySelector(".agt-oyun__head");
    if (head && frame.requestFullscreen) {
      var full = document.createElement("button");
      full.type = "button";
      full.className = "agt-oyun__full";
      full.textContent = "⛶";
      var help = head.querySelector(".agt-oyun__help");
      head.insertBefore(full, help || null);
      var label = function () {
        var en = isEn(stage);
        var t = isFull() ? (en ? "Exit full screen" : "Tam ekrandan çık") : (en ? "Full screen" : "Tam ekran");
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

  /* <button class="agt-oyun__help" aria-controls="dialog-id">?</button> */
  document.querySelectorAll(".agt-oyun__help").forEach(function (btn) {
    var dlg = document.getElementById(btn.getAttribute("aria-controls"));
    if (!dlg) return;
    btn.setAttribute("aria-haspopup", "dialog");
    if (!btn.getAttribute("aria-label")) btn.setAttribute("aria-label", isEn(btn) ? "About this simulator" : "Açıklama ve kurallar");
    /* dialog sahnenin dışında, belgenin kökünde dursun: ölçeklenmesin */
    document.body.appendChild(dlg);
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
