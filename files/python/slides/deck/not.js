/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Ders notları: yazdırırken cevaplar açılır; kayan kutular klavyeyle kaydırılabilir */
(function () {
  if (["sercankulcu.github.io", "localhost", "127.0.0.1", "[::1]"].indexOf(location.hostname) < 0) return;
  var kapali = [];
  window.addEventListener("beforeprint", function () {
    kapali = Array.prototype.filter.call(document.querySelectorAll(".ds-notes details"), function (d) { return !d.open; });
    kapali.forEach(function (d) { d.open = true; });
  });
  window.addEventListener("afterprint", function () { kapali.forEach(function (d) { d.open = false; }); kapali = []; });
  function isaretle() {
    Array.prototype.forEach.call(document.querySelectorAll(".ds-notes .nt-tablewrap, .ds-notes pre"), function (e) {
      if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1) { e.tabIndex = 0; }
      else if (e.getAttribute("tabindex") === "0") { e.removeAttribute("tabindex"); }
    });
  }
  window.addEventListener("load", isaretle);
  window.addEventListener("resize", isaretle);
})();
