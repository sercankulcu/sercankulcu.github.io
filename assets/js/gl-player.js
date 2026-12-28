/*
 * Player shell for the WebGL studies under /art/webgl/: the same controls, keys and
 * fullscreen as the pixel scenes, but the scene draws itself at full resolution with
 * three.js. Time is continuous and wraps every `duration` seconds.
 *
 * mount({ prefix, app, duration, t0, renderer, render(t), resize(w, h), startAudio, gain, shadowEvery })
 * shadowEvery (seconds, optional): redraw the shadows only this often instead of every frame.
 * Elements are found by id: <prefix>-screen, -play, -sound, -full, -scrub, -clock
 * and their -ico-* paths. The renderer's canvas is placed inside <prefix>-screen.
 * That element shows a still of the scene as its background until the first frame is ready.
 */

import { WebGLRenderTarget } from "three";

var PLAY_D = "M4 2l9 6-9 6z", PAUSE_D = "M4 2h3v12H4zM9 2h3v12H9z";
var SND_ON = "M3 6h2.5L9 3v10L5.5 10H3zM11.2 5.1l1-1c2.4 2 2.4 5.8 0 7.8l-1-1c1.7-1.5 1.7-4.3 0-5.8z";
var SND_OFF = "M3 6h2.5L9 3v10L5.5 10H3zM11 6.4l1.1 1.1 1.1-1.1.9.9-1.1 1.1 1.1 1.1-.9.9-1.1-1.1-1.1 1.1-.9-.9L11.1 8.4 10 7.3z";
var FULL_IN = "M2 2h5v2H4v3H2zM9 2h5v5h-2V4H9zM2 9h2v3h3v2H2zM12 9h2v5H9v-2h3z";
var FULL_OUT = "M5 2h2v5H2V5h3zM9 2h2v3h3v2H9zM2 9h5v5H5v-3H2zM9 9h5v2h-3v3H9z";
var SCRUB_STEPS = 30;

function two(n) { return String(n).padStart(2, "0"); }
function mmss(s) { return two(Math.floor(s / 60)) + ":" + two(s % 60); }

/* "Previous" and "Next" from another scene start this one at its first second; from the Art page or a shared
   link it opens at the moment on its picture. */
function fromScene() {
  try {
    var u = new URL(document.referrer);
    return u.origin === location.origin && /^\/art\/(webgl\/)?(?!webgl\/)[^\/]+\/?$/.test(u.pathname) && u.pathname !== location.pathname;
  } catch (e) { return false; }
}
/* The choice of sound goes along from scene to scene, for as long as the tab is open. */
function soundWanted() {
  try { return sessionStorage.getItem("art-sound") === "on"; } catch (e) { return false; }
}
function keepSound(on) {
  try { sessionStorage.setItem("art-sound", on ? "on" : "off"); } catch (e) {}
}
/* Carry the sound over: at once where the browser allows it, otherwise at the first click or key. */
function carrySound(isOn, toggle, btnSound) {
  var AC = window.AudioContext || window.webkitAudioContext, probe = null;
  function done() {
    document.removeEventListener("pointerup", gesture, true);
    document.removeEventListener("keydown", gesture, true);
    if (probe) { probe.onstatechange = null; probe.close(); probe = null; }
  }
  function start() {
    done();
    if (soundWanted() && !isOn()) toggle();
  }
  function gesture(e) {
    if (e.type === "keydown" && (e.ctrlKey || e.metaKey || e.altKey || /^(m|Escape|Tab|Shift)$/i.test(e.key))) return;
    if (e.target.closest && e.target.closest("a")) return;
    if (btnSound.contains(e.target)) { done(); return; }
    start();
  }
  window.addEventListener("pageshow", function (e) {
    if (e.persisted && isOn() !== soundWanted()) toggle();
  });
  if (!AC || !soundWanted()) return;
  document.addEventListener("pointerup", gesture, true);
  document.addEventListener("keydown", gesture, true);
  probe = new AC();
  if (probe.state === "running") { start(); return; }
  probe.onstatechange = function () { if (probe && probe.state === "running") start(); };
}

export function mount(o) {
  function $(id) { return document.getElementById(o.prefix + "-" + id); }
  var appEl = document.getElementById(o.app);
  var screenEl = $("screen"), scrub = $("scrub"), clock = $("clock");
  var btnPlay = $("play"), btnSound = $("sound"), btnFull = $("full");
  var icoPlay = $("ico-play"), icoSound = $("ico-sound"), icoFull = $("ico-full");
  var D = o.duration, total = " / " + mmss(Math.round(D));
  var renderer = o.renderer, canvas = renderer.domElement;
  canvas.style.opacity = "0";
  screenEl.appendChild(canvas);
  var ready = false;

    /* Share button after the fullscreen button (loads /assets/js/game-share.js) */
    (function () {
      if (!btnFull) return;
      function add() {
        if (!window.GameShare || !GameShare.button) return;
        GameShare.button(btnFull, function () {
          var h = appEl && appEl.querySelector("h1");
          var name = h ? h.textContent.trim() : document.title;
          return "🎨 " + name + ": a WebGL scene that loops in the browser.\n" + GameShare.link();
        });
        /* on narrow screens the extra button can push the bar wider than the scene:
           then the time readout is hidden (the scrubber still shows the position) */
        var bar = btnFull.parentNode;
        function fit() {
          if (!clock) return;
          clock.style.display = "";
          if (bar.scrollWidth > bar.clientWidth + 1) clock.style.display = "none";
        }
        fit();
        window.addEventListener("resize", fit);
      }
      if (window.GameShare) { add(); return; }
      var s = document.createElement("script");
      s.src = "/assets/js/game-share.js";
      s.onload = add;
      document.head.appendChild(s);
    })();

  var calm = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var playing = !calm, onScreen = true, soundOn = false, audio = null;
  var t = fromScene() ? 0 : o.t0 || 0, last = 0;
  /* ?t=12 opens the loop paused at that second, for stills and links to a moment. */
  var q = window.URLSearchParams ? new URLSearchParams(window.location.search) : null;
  if (q && q.has("t")) { t = (((parseFloat(q.get("t")) || 0) % D) + D) % D; playing = false; }

  /* On a slow graphics card the picture is drawn at a lower resolution, step by step, until the
     motion is smooth (30 frames a second). It only goes down, so the scene never flickers between
     two sizes. When two steps bring nothing, the pixels are not what is slow: full size comes back. */
  var quality = 1, slowSum = 0, slowN = -30, settled = false, full = 0, vain = 0;
  function adapt(ms) {
    if (settled || ms > 1000) return;
    if (++slowN <= 0) return;
    slowSum += ms;
    if (slowN < 24) return;
    var avg = slowSum / slowN;
    slowSum = 0; slowN = 0;
    if (avg < 35) return;
    if (!full) full = avg;
    else if (avg > full * 0.92) {
      if (++vain >= 2) { quality = 1; settled = true; resize(); return; }
    } else vain = 0;
    /* A scene that already runs at 24 frames a second or more keeps most of its sharpness. */
    var low = avg < 42 ? 0.7 : 0.5;
    if (quality <= low) return;
    quality = Math.max(low, quality * (avg > 90 ? 0.65 : 0.8));
    slowN = -6;
    resize();
  }

  /* The shader programs are built by the graphics driver in the background while the still is on
     screen. Asking for the first frame straight away would freeze the page until all are ready. */
  function warmUp(done) {
    var real = renderer.render, before = renderer.getRenderTarget(), spare = null;
    /* A trial frame that draws nothing: each picture the scene would draw is only compiled. */
    renderer.render = function (s, c) {
      renderer.compile(s, c);
      if (renderer.getRenderTarget()) return;
      /* Glass draws the scene once more into a texture, which needs its own programs. */
      var glass = false;
      s.traverse(function (m) {
        [].concat(m.material || []).forEach(function (x) { if (x.transmission > 0) glass = true; });
      });
      if (!glass) return;
      spare = new WebGLRenderTarget(4, 4);
      renderer.setRenderTarget(spare);
      renderer.compile(s, c);
      renderer.setRenderTarget(null);
    };
    try { o.render(t); } finally { renderer.render = real; }
    renderer.setRenderTarget(before);
    if (spare) spare.dispose();
    var left = renderer.info.programs.slice(), until = performance.now() + 20000;
    /* Finished programs are taken over one at a time, so the page can answer in between. */
    (function next() {
      var late = performance.now() > until, i = left.findIndex(function (p) { return late || p.isReady(); });
      if (!left.length || late) { done(); return; }
      if (i >= 0) left.splice(i, 1)[0].getUniforms();
      setTimeout(next, i >= 0 ? 0 : 40);
    })();
  }

  /* WebKit (Safari, and every browser on an iPhone) can stop showing a WebGL canvas whose size changes
     after it has been on the page: it stays blank, whatever is drawn into it. From the first such change
     on, the scene is drawn out of sight and each frame is copied to a plain canvas in its place. */
  var webkit = /AppleWebKit/.test(navigator.userAgent) && !/Chrome|Chromium|Android/.test(navigator.userAgent);
  var firstSize = "", pane = null, paneCtx = null;
  function present() {
    if (!webkit) return;
    if (!pane) {
      if (canvas.width + "x" + canvas.height === firstSize) return;
      pane = document.createElement("canvas");
      paneCtx = pane.getContext("2d");
      pane.style.cssText = canvas.style.cssText;
      screenEl.replaceChild(pane, canvas);
    }
    if (pane.width !== canvas.width || pane.height !== canvas.height) { pane.width = canvas.width; pane.height = canvas.height; }
    if (pane.style.width !== canvas.style.width) pane.style.width = canvas.style.width;
    if (pane.style.height !== canvas.style.height) pane.style.height = canvas.style.height;
    paneCtx.globalCompositeOperation = "copy";
    paneCtx.drawImage(canvas, 0, 0);
  }

  function reveal() {
    var seen = pane || canvas;
    if (!calm) seen.style.transition = "opacity .5s";
    seen.style.opacity = "1";
    setTimeout(function () { screenEl.style.backgroundImage = "none"; }, 700);
  }

  var shadowAt = -1;
  function shadows() {
    if (!o.shadowEvery) return;
    var map = renderer.shadowMap;
    map.autoUpdate = false;
    if (shadowAt < 0 || Math.abs(t - shadowAt) >= o.shadowEvery) { shadowAt = t; map.needsUpdate = true; }
  }

  function resize() {
    var w = Math.max(64, screenEl.clientWidth), h = Math.max(36, screenEl.clientHeight);
    var fit = Math.min(w / 16, h / 9);
    var cw = Math.floor(fit * 16), ch = Math.floor(fit * 9);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2) * quality);
    renderer.setSize(cw, ch, true);
    if (o.resize) o.resize(cw, ch);
  }

  function show() {
    if (ready) { shadows(); o.render(t); present(); }
    var s = Math.floor(t);
    clock.textContent = mmss(s) + total;
    var v = String(Math.floor(t * SCRUB_STEPS));
    if (scrub.value !== v) scrub.value = v;
  }

  function setPlaying(v) {
    playing = v;
    icoPlay.setAttribute("d", v ? PAUSE_D : PLAY_D);
    btnPlay.setAttribute("aria-label", v ? "Pause" : "Play");
    btnPlay.title = btnPlay.getAttribute("aria-label") + " (Space)";
    if (audio) audio.ctx[v && onScreen ? "resume" : "suspend"]();
  }

  function setSoundLabel() {
    icoSound.setAttribute("d", soundOn ? SND_ON : SND_OFF);
    btnSound.setAttribute("aria-label", soundOn ? "Sound off" : "Sound on");
    btnSound.title = btnSound.getAttribute("aria-label") + " (M)";
  }

  function toggleSound() {
    if (!audio) audio = o.startAudio ? o.startAudio() : null;
    if (!audio) return;
    soundOn = !soundOn;
    keepSound(soundOn);
    if (playing && onScreen) audio.ctx.resume();
    audio.out.gain.cancelScheduledValues(audio.ctx.currentTime);
    audio.out.gain.setTargetAtTime(soundOn ? o.gain : 0.0001, audio.ctx.currentTime, 0.6);
    setSoundLabel();
  }

  var canFull = !!(screenEl.requestFullscreen || screenEl.webkitRequestFullscreen);
  function fullEl() { return document.fullscreenElement || document.webkitFullscreenElement; }
  function toggleFull() {
    if (fullEl()) (document.exitFullscreen || document.webkitExitFullscreen).call(document);
    else if (screenEl.requestFullscreen) screenEl.requestFullscreen().catch(function () {});
    else if (screenEl.webkitRequestFullscreen) screenEl.webkitRequestFullscreen();
  }
  function onFullChange() {
    var on = fullEl() === screenEl;
    icoFull.setAttribute("d", on ? FULL_OUT : FULL_IN);
    btnFull.setAttribute("aria-label", on ? "Exit fullscreen" : "Fullscreen");
    btnFull.title = btnFull.getAttribute("aria-label") + " (F)";
    resize(); show();
  }

  function seek(sec) { t = ((t + sec) % D + D) % D; show(); }

  btnPlay.addEventListener("click", function () { setPlaying(!playing); });
  btnSound.addEventListener("click", toggleSound);
  scrub.addEventListener("input", function () { t = (Number(scrub.value) | 0) / SCRUB_STEPS; show(); });
  if (canFull) {
    btnFull.addEventListener("click", toggleFull);
    document.addEventListener("fullscreenchange", onFullChange);
    document.addEventListener("webkitfullscreenchange", onFullChange);
  } else {
    btnFull.hidden = true;
  }
  screenEl.addEventListener("click", function () { setPlaying(!playing); screenEl.focus(); });
  screenEl.addEventListener("dblclick", function () { if (canFull) toggleFull(); });
  appEl.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    var tag = e.target.tagName, k = e.key;
    if (k === " " || k === "Enter") {
      if (tag === "BUTTON") return;
      e.preventDefault(); setPlaying(!playing);
    } else if ((k === "ArrowLeft" || k === "ArrowRight") && tag !== "INPUT") {
      e.preventDefault(); seek(k === "ArrowLeft" ? -1 : 1);
    } else if ((k === "f" || k === "F") && canFull) {
      e.preventDefault(); toggleFull();
    } else if (k === "m" || k === "M") {
      e.preventDefault(); toggleSound();
    }
  });
  /* The times in the text under the scene ("0:31") jump to that second. */
  appEl.addEventListener("click", function (e) {
    var at = e.target.closest && e.target.closest(".art-at");
    if (!at) return;
    t = Number(at.getAttribute("data-t")) % D; show();
    setPlaying(true);
    /* the site menu stays on top of the page, 80 px leaves room for it */
    screenEl.style.scrollMarginTop = "80px";
    if (screenEl.getBoundingClientRect().top < 60) screenEl.scrollIntoView({ block: "start", behavior: "smooth" });
  });
  /* P and N go to the scene before and after, also while nothing on the page has the focus. */
  document.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey || e.repeat || !/^[pn]$/i.test(e.key)) return;
    if (e.target.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) && e.target !== scrub) return;
    var link = appEl.querySelector(e.key.toLowerCase() === "p" ? ".art-prev" : ".art-next");
    if (link) { e.preventDefault(); link.click(); }
  });
  window.addEventListener("resize", function () { resize(); show(); });

  if (window.IntersectionObserver) {
    new IntersectionObserver(function (es) {
      onScreen = es[0].isIntersecting;
      if (audio) { if (onScreen && playing) audio.ctx.resume(); else audio.ctx.suspend(); }
    }, { threshold: 0.04 }).observe(appEl);
  }

  function loop(now) {
    if (!last) last = now;
    var gap = now - last, dt = Math.min(0.1, gap / 1000);
    last = now;
    if (ready && playing && onScreen) {
      t = (t + dt) % D;
      if (!document.hidden) adapt(gap);
      show();
    }
    requestAnimationFrame(loop);
  }

  setSoundLabel();
  scrub.max = String(Math.floor(D * SCRUB_STEPS) - 1);
  resize();
  firstSize = canvas.width + "x" + canvas.height;
  setPlaying(playing);
  show();
  warmUp(function () {
    ready = true;
    show();
    reveal();
    requestAnimationFrame(loop);
    carrySound(function () { return soundOn; }, toggleSound, btnSound);
  });
  return { show: show, resize: resize };
}
