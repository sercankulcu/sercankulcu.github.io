/* Full screen for a game: puts a button next to the "?" of the page.

   <script src="/assets/js/game-full.js" data-app=".pong-app" data-before="#pong-help" data-focus="#pong-wrap"></script>

   data-app     what goes full screen. With several selectors ("a, b") the elements are first
                put together in one box, so the title row comes along with the game.
   data-before  the button is placed before this one and borrows its look.
   data-focus   gets the focus after a click, so Space and Enter go to the game, not to the button.
   data-wide    (no value) the game is played sideways in full screen on a phone. The screen is
                locked to landscape; where the browser refuses that (iPhone), the game is turned
                by 90 degrees with CSS and <html> gets the class "game-turned". The game must then
                read a touch as x = clientY - rect.top, y = rect.right - clientX.

   Goes after the game's HTML and before its own script. Sizes in full screen are in
   assets/css/games.css ("Full screen"). Browsers that cannot do it (iPhone) get no button,
   except with data-wide: there the box simply covers the page. */
(function () {
  "use strict";
  var me = document.currentScript, set = me && me.dataset;
  if (!set) return;
  var wide = "wide" in set, touch = window.matchMedia("(pointer: coarse)").matches;
  var real = !!document.fullscreenEnabled, pinned = false, locked = false, locking = false;
  if (!real && !(wide && touch)) return;
  var parts = document.querySelectorAll(set.app), before = document.querySelector(set.before);
  if (!parts.length || !before) return;

  var box = parts[0];
  if (parts.length > 1 || wide) {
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

  function isFull() { return pinned || document.fullscreenElement === box; }
  /* phone: the game alone on the screen, turned by us when the browser did not turn it */
  function turn() {
    var on = wide && touch && isFull(), root = document.documentElement.classList;
    root.toggle("game-wide", on);
    root.toggle("game-turned", on && !locked && !locking && window.innerHeight > window.innerWidth);
  }
  function lock() {
    var o = window.screen && screen.orientation;
    if (!wide || !touch || !o || !o.lock) return;
    locking = true;
    var end = function (ok) { locking = false; locked = ok && isFull(); turn(); window.dispatchEvent(new Event("resize")); };
    try { o.lock("landscape").then(function () { end(true); }, function () { end(false); }); } catch (error) { end(false); }
  }
  function draw() {
    var label = isFull() ? (tr ? "Tam ekrandan çık" : "Exit full screen") : (tr ? "Tam ekran" : "Full screen");
    button.title = label;
    button.setAttribute("aria-label", label);
    button.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' +
      (isFull() ? "M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5" : "M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5") + '"/></svg>';
  }

  button.addEventListener("click", function () {
    if (!real) { pinned = !pinned; box.classList.toggle("is-pinned", pinned); changed(); }
    else if (isFull()) document.exitFullscreen().catch(function () {});
    else {
      var done = box.requestFullscreen({ navigationUI: "hide" });
      if (done && done.then) done.then(lock, function () {});
    }
    var target = set.focus && document.querySelector(set.focus);
    if (target) {
      if (!target.hasAttribute("tabindex")) target.tabIndex = -1;
      target.focus({ preventScroll: true });
    } else button.blur();
  });
  function changed() {
    if (!isFull()) locked = false;
    turn();
    draw();
    /* the games measure themselves on resize; that event can come before the new layout */
    window.dispatchEvent(new Event("resize"));
    if (!isFull()) box.scrollIntoView({ block: "nearest" });
  }
  document.addEventListener("fullscreenchange", changed);
  /* first in line, so the game measures itself after the turn */
  if (wide) window.addEventListener("resize", turn);
  draw();
})();
