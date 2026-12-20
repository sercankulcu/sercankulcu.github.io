/* Share a game result. On touch devices with a share sheet it opens the sheet; elsewhere
   (or if the sheet fails) it copies the text and writes a short note under the button.

   GameShare.share(text, noteElement, { copied: "...", failed: "..." })
     returns a promise of "shared", "cancelled", "copied" or "failed".
   GameShare.link()  the page address without query or hash, for the end of the text. */
(function () {
  "use strict";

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

  async function share(text, note, msgs) {
    if (note) note.textContent = "";
    var coarse = false;
    try { coarse = window.matchMedia("(pointer: coarse)").matches; } catch (error) { coarse = false; }
    if (navigator.share && coarse) {
      try {
        await navigator.share({ text: text });
        return "shared";
      } catch (error) {
        if (error && error.name === "AbortError") return "cancelled";
      }
    }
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

  function link() {
    return location.origin + location.pathname;
  }

  window.GameShare = { share: share, link: link };
})();
