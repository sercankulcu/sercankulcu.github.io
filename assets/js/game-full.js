/* Full screen for a game: puts a button next to the "?" of the page.

   <script src="/assets/js/game-full.js" data-app=".pong-app" data-before="#pong-help" data-focus="#pong-wrap"></script>

   data-app     what goes full screen. With several selectors ("a, b") the elements are first
                put together in one box, so the title row comes along with the game.
   data-before  the button is placed before this one and borrows its look.
   data-focus   gets the focus after a click, so Space and Enter go to the game, not to the button.

   Goes after the game's HTML and before its own script. Sizes in full screen are in
   assets/css/games.css ("Full screen"). Browsers that cannot do it (iPhone) get no button. */
(function () {
  "use strict";
  var me = document.currentScript, set = me && me.dataset;
  if (!set || !document.fullscreenEnabled) return;
  var parts = document.querySelectorAll(set.app), before = document.querySelector(set.before);
  if (!parts.length || !before) return;

  var box = parts[0];
  if (parts.length > 1) {
    box = document.createElement("div");
    parts[0].parentNode.insertBefore(box, parts[0]);
    parts.forEach(function (part) { box.appendChild(part); });
  }
  box.classList.add("game-full");

  var tr = (window.PZ_PAGE_LANG || document.documentElement.lang || "en").slice(0, 2) === "tr";
  var button = document.createElement("button");
  button.type = "button";
  button.className = before.className + " game-full-btn";
  before.parentNode.insertBefore(button, before);

  function isFull() { return document.fullscreenElement === box; }
  function draw() {
    var label = isFull() ? (tr ? "Tam ekrandan çık" : "Exit full screen") : (tr ? "Tam ekran" : "Full screen");
    button.title = label;
    button.setAttribute("aria-label", label);
    button.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' +
      (isFull() ? "M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5" : "M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5") + '"/></svg>';
  }

  button.addEventListener("click", function () {
    var done = isFull() ? document.exitFullscreen() : box.requestFullscreen();
    if (done && done.catch) done.catch(function () {});
    var target = set.focus && document.querySelector(set.focus);
    if (target) {
      if (!target.hasAttribute("tabindex")) target.tabIndex = -1;
      target.focus({ preventScroll: true });
    } else button.blur();
  });
  document.addEventListener("fullscreenchange", function () {
    draw();
    /* the games measure themselves on resize; that event can come before the new layout */
    window.dispatchEvent(new Event("resize"));
    if (!isFull()) box.scrollIntoView({ block: "nearest" });
  });
  draw();
})();
