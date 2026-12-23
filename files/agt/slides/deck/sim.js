/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Sunumun içindeki simülatör slaytı:
     <section class="ds-deck__slide ds-deck__slide--sim" ...>
       <div class="ds-sim"> <style>…</style> <div class="… algo-stage--stage">…</div> <dialog>…</dialog> </div>
       <script type="text/plain" class="ds-sim__js">…</script>
     </section>
   800×600 sahne slayta sığacak kadar ölçeklenir. Simülatörün betiği slayt ilk
   açıldığında çalışır; ? düğmesi açıklama penceresini açar. */
(function () {
  var slides = Array.prototype.slice.call(document.querySelectorAll(".ds-deck__slide--sim"));
  if (!slides.length) return;
  var deck = document.getElementById("ds-deck");
  var W = 800, H = 600;
  var STAGE = ".algo-stage--stage, .agt-oyun--stage";

  var css = document.createElement("style");
  css.textContent =
    ".ds-deck .ds-deck__slide.ds-deck__slide--sim { padding: 0; align-items: center; justify-content: center; }" +
    ".ds-deck .ds-sim { position: relative; flex: none; overflow: hidden; }" +
    ".ds-deck .ds-sim > .algo-stage--stage, .ds-deck .ds-sim > .agt-oyun--stage { position: absolute; top: 0; left: 0; margin: 0; transform-origin: 0 0; }" +
    ".ds-deck.is-fluid .ds-deck__slide.ds-deck__slide--sim { padding: 10px 0; flex-direction: column; }" +
    /* dar ekranda slayt alanının en küçük yüksekliği küçülen sahnenin altında boşluk bırakmasın */
    ".ds-deck.is-fluid .ds-deck__viewport:has(> .ds-deck__slide--sim.is-active) { min-height: 0; }";
  document.head.appendChild(css);

  function fit(slide) {
    var box = slide.querySelector(".ds-sim");
    var stage = box && box.querySelector(STAGE);
    if (!stage) return;
    var s;
    if (deck && deck.classList.contains("is-fluid")) {
      s = Math.min(1, slide.clientWidth / W);
    } else {
      s = Math.min(slide.clientWidth / W, slide.clientHeight / H);
    }
    box.style.width = Math.floor(W * s) + "px";
    box.style.height = Math.floor(H * s) + "px";
    stage.style.transform = "scale(" + s + ")";
    slide.classList.toggle("is-kucuk", !!deck && deck.classList.contains("is-fluid") && s < 0.75);
  }

  function help(slide) {
    slide.querySelectorAll(".algo-stage__help, .agt-oyun__help").forEach(function (btn) {
      var dlg = document.getElementById(btn.getAttribute("aria-controls"));
      if (!dlg) return;
      var en = String(deck && deck.getAttribute("lang") || "tr").indexOf("en") === 0;
      btn.setAttribute("aria-haspopup", "dialog");
      if (!btn.getAttribute("aria-label")) btn.setAttribute("aria-label", en ? "Description and rules" : "Açıklama ve kurallar");
      /* pencere ölçeklenen sahnenin dışında, belgenin kökünde dursun */
      document.body.appendChild(dlg);
      btn.addEventListener("click", function () {
        if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
      });
      /* sekmeler: tıklama ve ok tuşları; tuşlar sunuma geçip slayt değiştirmesin */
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
      dlg.addEventListener("keydown", function (e) { e.stopPropagation(); });
      /* telefonda sahne küçülünce ? düğmesi de küçülür: altına tam boy bir düğme konur */
      var box = btn.closest(".ds-sim");
      if (box && btn.classList.contains("agt-oyun__help")) {
        var wide = document.createElement("button");
        wide.type = "button";
        wide.className = "agt-oyun__yardim";
        wide.textContent = en ? "? Rules and activities" : "? Kurallar ve etkinlikler";
        wide.setAttribute("aria-haspopup", "dialog");
        wide.addEventListener("click", function () { btn.click(); });
        box.parentNode.insertBefore(wide, box.nextSibling);
      }
      dlg.addEventListener("click", function (e) {
        var r = dlg.getBoundingClientRect();
        var outside = e.target === dlg && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom);
        if (outside || e.target.closest(".algo-stage__close, .agt-oyun__close")) { if (dlg.close) dlg.close(); else dlg.removeAttribute("open"); }
      });
    });
  }

  function start(slide) {
    fit(slide);
    if (slide.getAttribute("data-sim-ready")) return;
    slide.setAttribute("data-sim-ready", "1");
    help(slide);
    var code = slide.querySelector("script.ds-sim__js");
    if (code) {
      var run = document.createElement("script");
      run.textContent = code.textContent;
      code.parentNode.replaceChild(run, code);
    }
    fit(slide);
  }

  slides.forEach(function (slide) {
    var check = function () { if (slide.classList.contains("is-active")) start(slide); };
    new MutationObserver(check).observe(slide, { attributes: true, attributeFilter: ["class"] });
    check();
  });

  var refit = function () { slides.forEach(fit); };
  window.addEventListener("resize", refit);
  document.addEventListener("fullscreenchange", refit);
  if (deck) new MutationObserver(refit).observe(deck, { attributes: true, attributeFilter: ["class"] });
})();
