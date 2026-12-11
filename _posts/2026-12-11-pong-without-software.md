---
title: "Pong Without Software: A Game Made of Wires"
excerpt: "The 1972 arcade Pong had no processor, no program and no memory. Every rule was a piece of wiring. How that works, with a simulator you can play, slow down and cut wires in."
date: 2026-12-11
permalink: /posts/2026/12/pong-without-software/
tags:
  - computing-history
  - hardware
  - education
---

<style>
.pg-sim { --pg-line: rgba(127, 127, 127, .35); --pg-on: #ffb02e; --pg-hot: #ff5a4a; margin: 1.6em 0; padding: 14px; border: 1px solid var(--pg-line); border-radius: 12px; }
.pg-sim .pg-top { display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: 14px; align-items: start; }
.pg-sim canvas { display: block; width: 100%; aspect-ratio: 4 / 3; background: #000; border-radius: 6px; image-rendering: pixelated; touch-action: none; cursor: ns-resize; }
.pg-sim canvas:focus-visible { outline: 3px solid var(--global-link-color, #2563eb); outline-offset: 2px; }
.pg-sim .pg-panel { font: 12px/1.35 ui-monospace, "Cascadia Code", Consolas, monospace; }
.pg-sim .pg-grp { margin: 0 0 8px; padding: 6px 8px; border: 1px solid var(--pg-line); border-radius: 8px; }
.pg-sim .pg-grp b { display: block; margin-bottom: 3px; font-size: 11px; letter-spacing: .06em; text-transform: uppercase; opacity: .75; }
.pg-sim .pg-row { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; margin: 2px 0; }
.pg-sim .pg-lab { min-width: 6.2em; }
.pg-sim .pg-lamp { display: inline-block; width: 11px; height: 11px; border-radius: 50%; border: 1px solid var(--pg-line); background: transparent; vertical-align: middle; }
.pg-sim .pg-lamp.on { background: var(--pg-on); border-color: var(--pg-on); box-shadow: 0 0 6px var(--pg-on); }
.pg-sim .pg-lamp.hot.on { background: var(--pg-hot); border-color: var(--pg-hot); box-shadow: 0 0 6px var(--pg-hot); }
.pg-sim .pg-bits .pg-lamp { width: 9px; height: 9px; border-radius: 2px; }
.pg-sim .pg-fast .pg-lamp { opacity: .5; }
.pg-sim .pg-bar { flex: 1 1 60px; height: 8px; border: 1px solid var(--pg-line); border-radius: 4px; overflow: hidden; }
.pg-sim .pg-bar i { display: block; height: 100%; background: var(--pg-on); }
.pg-sim .pg-num { opacity: .8; }
.pg-sim .pg-controls { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; margin-top: 12px; font-size: .9em; }
.pg-sim button, .pg-sim select { font: inherit; padding: .3em .8em; border: 1px solid var(--pg-line); border-radius: 6px; background: transparent; color: inherit; cursor: pointer; }
.pg-sim fieldset { margin: 12px 0 0; padding: 6px 10px 8px; border: 1px solid var(--pg-line); border-radius: 8px; font-size: .9em; }
.pg-sim legend { padding: 0 4px; font-weight: 600; }
.pg-sim fieldset label { display: inline-flex; align-items: center; gap: 5px; margin: 3px 14px 3px 0; }
.pg-sim .pg-note { margin: 10px 0 0; font-size: .85em; opacity: .85; }
.pg-sim .pg-schem { margin-top: 12px; padding: 6px; border: 1px solid var(--pg-line); border-radius: 8px; overflow-x: auto; }
.pg-sim .pg-schem svg { display: block; width: 100%; min-width: 640px; height: auto; font: 11px ui-monospace, "Cascadia Code", Consolas, monospace; }
.pg-sim .pg-schem .w { fill: none; stroke: currentColor; stroke-opacity: .35; stroke-width: 2; }
.pg-sim .pg-schem .w.on { stroke: var(--pg-on); stroke-opacity: 1; stroke-width: 3; filter: drop-shadow(0 0 3px var(--pg-on)); }
.pg-sim .pg-schem .w.mid { stroke: var(--pg-on); stroke-opacity: .5; stroke-width: 2.5; }
.pg-sim .pg-schem .w.fb { stroke-dasharray: 5 4; }
.pg-sim .pg-schem .w.cut { stroke: var(--pg-hot); stroke-opacity: .7; stroke-dasharray: 2 6; filter: none; }
.pg-sim .pg-schem .blk { fill: none; stroke: currentColor; stroke-opacity: .6; stroke-width: 1.5; }
.pg-sim .pg-schem .gate { fill: none; stroke: currentColor; stroke-width: 1.8; }
.pg-sim .pg-schem .gate.on { stroke: var(--pg-on); fill: rgba(255, 176, 46, .18); }
.pg-sim .pg-schem text { fill: currentColor; }
.pg-sim .pg-schem .t2 { opacity: .7; }
.pg-sim .pg-schem .scis { cursor: pointer; }
.pg-sim .pg-schem .scis circle { fill: var(--global-bg-color, #fff); stroke: var(--pg-hot); stroke-width: 1.5; }
.pg-sim .pg-schem .scis text { fill: var(--pg-hot); font-size: 12px; }
.pg-sim .pg-schem .scis:focus-visible circle { stroke-width: 3; }
@media (max-width: 700px) { .pg-sim .pg-top { grid-template-columns: 1fr; } }
</style>

A colour-coded circuit diagram has been going around this week with a short caption: the original Pong, from 1972, was made without software, without a microprocessor and without any computer memory. Every rule of the game was wired.

It sounds impossible to anyone who learned programming first. Where is the ball's position kept, if there is no memory? Where is the line that says "if the ball touches the paddle, send it back"? The answer is that each of these things is a small circuit, and the rules happen in the timing of electrical signals. Below is a simulator that works the same way. You can play it, slow the electron beam down until you can follow it line by line, and cut the wires that carry the rules. Under the screen is the circuit diagram of the simulator: each wire lights up while its signal is on, and the scissors on a wire cut it.

<div class="pg-sim" id="pg-sim">
<div class="pg-top">
<canvas id="pg-screen" width="640" height="480" tabindex="0" aria-label="Pong screen drawn by the simulated circuit. Use W and S, or the arrow keys, or drag on the screen to move the paddles."></canvas>
<div class="pg-panel" id="pg-panel" aria-label="Signals inside the circuit"></div>
</div>
<div class="pg-schem" id="pg-schem"></div>
<div class="pg-controls">
<button type="button" id="pg-serve">New game</button>
<button type="button" id="pg-pause">Pause</button>
<label>Beam <select id="pg-speed"><option value="full">full speed (60 frames a second)</option><option value="slow">slow (about 1 frame a second)</option><option value="crawl">very slow (watch every line)</option></select></label>
<label><input type="checkbox" id="pg-cpu" checked> right paddle plays by itself</label>
<label><input type="checkbox" id="pg-sound"> sound</label>
</div>
<fieldset>
<legend>Wires (untick to cut one)</legend>
<label><input type="checkbox" data-wire="hit" checked> ball AND paddle → bounce back</label>
<label><input type="checkbox" data-wire="wall" checked> ball AND top or bottom edge → bounce</label>
<label><input type="checkbox" data-wire="angle" checked> paddle segment → angle</label>
<label><input type="checkbox" data-wire="speed" checked> hit counter → speed up</label>
<label><input type="checkbox" data-wire="net" checked> net → video</label>
</fieldset>
<p class="pg-note">Left paddle: W and S, or drag on the left half of the screen (click the screen first for the keys). Right paddle: untick "plays by itself", then use ↑ and ↓ or the right half. The left paddle plays by itself until you touch it.</p>
</div>

## A picture that is never stored

A television in 1972 drew its picture with an electron beam that swept the screen from left to right, line after line, about 60 times a second. A modern game keeps the whole picture in memory and sends it to the screen. Pong had no memory to keep a picture in. Instead, at every moment the circuit answered one question: should the beam be bright right here, right now?

To know where the beam is, the circuit uses two counters. A horizontal counter counts clock pulses along a line and starts again at the end of each line. A vertical counter counts the lines and starts again at the end of each picture. Pong's picture was 455 counts wide and 262 lines tall. The two counters are the only "coordinates" the machine has, and they are not stored anywhere. They are simply chips counting, very fast.

Everything on the screen is a comparison against these counters. The net is a test on the horizontal counter: bright when it is in the middle, and only on every other group of lines, which gives the dashed look. The ball is bright when the beam is inside a small square. The output of all these tests is joined with OR gates into a single video signal, and that signal goes straight to the television.

In the simulator, choose **very slow** to watch this happen. The beam moves pixel by pixel, the counter lights in the panel step through their binary values, and in the circuit diagram the wires into the BALL gate light up only at the moment the beam passes over the ball. The picture exists only as the beam draws it.

## Counters instead of variables

The ball's position is not a number in memory either. The ball has its own pair of counters, which run alongside the beam's counters. The ball appears where its counters reach their end in the same moment as the beam passes. If the ball's horizontal counter runs exactly in step with the line, the ball stays in the same place every picture. If its count is made a little longer or a little shorter, it falls behind or gets ahead by a fixed amount each picture, and the ball drifts across the screen. Speed is the size of that slip. Direction is a flip-flop that decides whether the ball counter is lengthened or shortened.

Cut the **top or bottom edge** wire in the simulator to see the counter nature of the ball. Without the bounce, the vertical ball counter simply keeps wrapping around: the ball leaves the bottom of the screen, passes through the part of the picture the television never shows, and comes back in at the top.

## A paddle is a timer

Each paddle is made with a 555 timer, a cheap chip that produces one pulse of adjustable length when it is triggered. The player's knob is a potentiometer that sets that length. At the start of each picture the timer is triggered, and the paddle appears on the line where its pulse ends. Turn the knob, the pulse gets longer, and the paddle moves down. The "555 delay" bars in the panel show this pulse.

The paddle is also divided into segments. In the original, a hit on the upper part sends the ball upward, a hit on the lower part sends it downward, and the middle sends it straight back, with steeper angles towards the ends: three speeds up, three down and a flat one. In the circuit this is the vertical counter's value at the moment of the hit, decoded by a few gates. Cut the **paddle segment** wire and every bounce keeps the angle the ball came in with.

## A collision is an AND gate

This is the part that surprises programmers most. There is no code that compares the ball's coordinates with the paddle's. The circuit only asks whether the ball signal and the paddle signal are bright at the same moment. If they are, the beam is drawing both at the same spot, so they overlap. That is a single AND gate. Its output flips the direction flip-flop, and the ball goes back. The top and bottom bounces work the same way: the ball signal together with the edge of the picture. In the diagram you can see it happen: the BALL wire and a PADDLE wire both light up, the HIT gate glows for a moment, and the pulse runs on to the direction flip-flop. Cut that wire with the scissors, or untick **ball AND paddle**, and the ball passes straight through your paddle; nothing else in the machine knows that it should have stopped.

The other rules are wired too. A counter keeps track of hits in a rally. After four hits the ball speeds up, and after twelve it speeds up again. The score is kept in decade counters, and the digits on the screen are drawn by a seven-segment decoder, the same chip that drives the digits on a calculator, compared against the beam counters like everything else. The first player to 11 wins. The sounds are tones that already existed in the counters, switched to the speaker for a moment.

Even the famous quirk is in the hardware. The paddles cannot reach the very top or bottom of the screen, so a ball travelling along the edge can slip past. Allan Alcorn, who designed the game, later called it a happy accident. The simulator copies the gap.

## The board and the bar

Alcorn built Pong at Atari in 1972 as a training exercise. The finished board has 66 integrated circuits, two 555 timers and a few transistors, and no processor of any kind. The prototype was put in a cabinet at Andy Capp's Tavern in Sunnyvale, California. Within days the bar called to say the machine had stopped working. When Alcorn opened it, the coin box was so full of quarters that it could take no more.

## Why the microprocessor won

Wiring the rules has a clear cost: to change a rule you change the board. A faster ball, a new angle or a different score limit means new chips and new tracks. A few years later, games moved to microprocessors, and the rules became a program that could be changed without touching the hardware. This is the same step the [Microprocessors](/teaching/microprocessors/) course starts from: a processor is a general circuit whose behaviour comes from a program in memory.

Pong is still a good teacher for the opposite direction. Every line of a program eventually becomes something like the circuits above: counters, comparisons, and gates that ask whether two signals are true at the same time.

**About the simulator.** It is a simplified model of the ideas, not a gate-level copy of the Atari board. Its picture is 160 by 120 instead of 455 by 262 (the blanking areas are scanned too, but not shown), the ball moves in fractions of a pixel to keep the motion smooth, the speeds and angles are rounded, and the right paddle can play by itself, which the original could not: it needed two people. The rules are evaluated the way the hardware does it, pixel by pixel as the beam passes, with no stored picture.

**Sources:** [IEEE Spectrum, "November Marks the 50th Anniversary of Pong. Why Should We Care?"](https://spectrum.ieee.org/pong-video-game), [Computer History Museum, "50 Years of Fun With Pong"](https://computerhistory.org/blog/50-years-of-fun-with-pong/), [Dan Boris, "Pong" (schematic and technical notes)](https://atarihq.com/danb/pong.shtml), [Hugo Holden, "Recreating Arcade Pong", Silicon Chip, June 2021](https://www.siliconchip.com.au/Issue/SC/2021/June/Recreating+Arcade+Pong), [Mark Tomasovic on X, the circuit diagram post](https://x.com/MarkTomasovic/status/2131048919484576072)

<script>
(function () {
  var root = document.getElementById("pg-sim");
  if (!root) return;
  var W = 160, H = 120, HT = 192, VT = 132, PH = 16, GAP = 5, BS = 3, LX = 6, RX = 152, NETX = 79;
  var ANG = [-1.5, -1, -0.5, 0, 0.5, 1, 1.5];
  var SEG = [0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F];
  var cv = document.getElementById("pg-screen"), ctx = cv.getContext("2d");
  var off = document.createElement("canvas"); off.width = W; off.height = H;
  var octx = off.getContext("2d"), img = octx.createImageData(W, H), buf = new Float32Array(W * H);
  var wires = { hit: true, wall: true, angle: true, speed: true, net: true };
  var mode = "full", paused = false, visible = true, cpuR = true, autoL = true, soundOn = false, actx = null;
  var keys = {};
  var st, ev, last, cur;
  function newEv() { return { ballH: 0, ballV: 0, ball: 0, padL: 0, padR: 0, hitL: -1, hitR: -1, wallT: 0, wallB: 0, video: 0, net: 0, score: 0, blank: 0 }; }
  function reset() {
    st = { bx: W / 2, by: 40, vx: -1.1, vy: 0.5, hits: 0, sL: 0, sR: 0, serve: 60, over: false, potL: 0.5, potR: 0.5, ph: 0, pv: 0, frame: 0, pLt: 0, pRt: 0 };
    ev = newEv(); last = newEv(); cur = newEv(); latchPaddles();
  }
  function padTop(pot) { return Math.round(GAP + pot * (H - PH - 2 * GAP)); }
  function latchPaddles() { st.pLt = padTop(st.potL); st.pRt = padTop(st.potR); }
  function speedFor(h) { if (!wires.speed) return 1.1; return h >= 12 ? 2.2 : (h >= 4 ? 1.6 : 1.1); }
  function segMask(x, y) {
    var m = 0;
    if (y < 2) m |= 1;
    if (x >= 10 && y < 8) m |= 2;
    if (x >= 10 && y >= 8) m |= 4;
    if (y >= 14) m |= 8;
    if (x < 2 && y >= 8) m |= 16;
    if (x < 2 && y < 8) m |= 32;
    if (y >= 7 && y < 9) m |= 64;
    return m;
  }
  function digitsFor(n, unitsX, tensX) { var d = [[unitsX, n % 10]]; if (n >= 10) d.push([tensX, Math.floor(n / 10)]); return d; }
  var DIG = [];
  function prepScore() { DIG = digitsFor(st.sL, 56, 42).concat(digitsFor(st.sR, 106, 92)); }
  function scoreAt(h, v) {
    if (v < 4 || v >= 20) return 0;
    for (var i = 0; i < DIG.length; i++) {
      var x = h - DIG[i][0];
      if (x >= 0 && x < 12 && (segMask(x, v - 4) & SEG[DIG[i][1]])) return 1;
    }
    return 0;
  }
  function pixel(h, v) {
    var c = cur;
    c.blank = (h >= W || v >= H) ? 1 : 0;
    var bxI = Math.floor(st.bx), byI = Math.floor(st.by), show = st.serve === 0 && !st.over;
    c.ballH = (h >= bxI && h < bxI + BS) ? 1 : 0;
    c.ballV = (v >= byI && v < byI + BS) ? 1 : 0;
    c.ball = (c.ballH && c.ballV && show && !c.blank) ? 1 : 0;
    c.padL = (h >= LX && h < LX + 2 && v >= st.pLt && v < st.pLt + PH) ? 1 : 0;
    c.padR = (h >= RX && h < RX + 2 && v >= st.pRt && v < st.pRt + PH) ? 1 : 0;
    c.net = (wires.net && h === NETX && ((v >> 2) & 1) === 0 && !c.blank) ? 1 : 0;
    c.score = c.blank ? 0 : scoreAt(h, v);
    c.video = (c.ball || c.padL || c.padR || c.net || c.score) ? 1 : 0;
    if (c.ballH) ev.ballH = 1;
    if (c.ballV) ev.ballV = 1;
    if (c.ball) ev.ball = 1;
    if (c.padL) ev.padL = 1;
    if (c.padR) ev.padR = 1;
    if (c.ball && c.padL && ev.hitL < 0) ev.hitL = v;
    if (c.ball && c.padR && ev.hitR < 0) ev.hitR = v;
    if (c.ball && v === 0) ev.wallT = 1;
    if (c.ball && v === H - 1) ev.wallB = 1;
    if (c.video) ev.video = 1;
    if (c.net) ev.net = 1;
    if (c.score) ev.score = 1;
    if (!c.blank) buf[v * W + h] = c.video ? 1 : (mode === "full" ? 0 : buf[v * W + h]);
  }
  function beep(f, d) {
    if (!soundOn) return;
    try {
      if (!actx) actx = new (window.AudioContext || window.webkitAudioContext)();
      var o = actx.createOscillator(), g = actx.createGain(), t = actx.currentTime;
      o.type = "square"; o.frequency.value = f; g.gain.setValueAtTime(0.05, t); g.gain.setValueAtTime(0, t + d);
      o.connect(g); g.connect(actx.destination); o.start(t); o.stop(t + d + 0.02);
    } catch (e) { soundOn = false; }
  }
  function bounce(dir, line, top) {
    if (wires.angle) {
      var seg = Math.max(0, Math.min(6, Math.floor((line + BS / 2 - top) / PH * 7)));
      st.vy = ANG[seg];
    }
    st.hits = Math.min(15, st.hits + 1);
    st.vx = dir * speedFor(st.hits);
    beep(15734 / 32, 0.04);
  }
  function point(who) {
    if (who === "L") st.sL++; else st.sR++;
    beep(15734 / 64, 0.25);
    st.hits = 0; st.serve = 60;
    if (st.sL >= 11 || st.sR >= 11) st.over = true;
    st.bx = W / 2; st.by = 20 + (st.frame * 37) % 80;
    st.vx = who === "L" ? 1.1 : -1.1; st.vy = ANG[st.frame % 7] * 0.5;
  }
  function steer(side) {
    var top = side === "L" ? st.pLt : st.pRt, toward = side === "L" ? st.vx < 0 : st.vx > 0;
    var target = toward ? st.by + BS / 2 - PH / 2 : (H - PH) / 2;
    var step = Math.max(-1.3, Math.min(1.3, target - top));
    var pot = (top + step - GAP) / (H - PH - 2 * GAP);
    pot = Math.max(0, Math.min(1, pot));
    if (side === "L") st.potL = pot; else st.potR = pot;
  }
  function endFrame() {
    if (!st.over && st.serve === 0) {
      if (ev.hitL >= 0 && st.vx < 0 && wires.hit) bounce(1, ev.hitL, st.pLt);
      if (ev.hitR >= 0 && st.vx > 0 && wires.hit) bounce(-1, ev.hitR, st.pRt);
      if (wires.wall && ev.wallT && st.vy < 0) { st.vy = -st.vy; beep(15734 / 64, 0.03); }
      if (wires.wall && ev.wallB && st.vy > 0) { st.vy = -st.vy; beep(15734 / 64, 0.03); }
      st.bx += st.vx; st.by += st.vy;
      st.by = ((st.by % VT) + VT) % VT;
      if (st.bx < -BS - 2) point("R"); else if (st.bx > W + 2) point("L");
    } else if (st.serve > 0 && !st.over) { st.serve--; }
    if (keys.w) { st.potL = Math.max(0, st.potL - 0.03); autoL = false; }
    if (keys.s) { st.potL = Math.min(1, st.potL + 0.03); autoL = false; }
    if (!cpuR && keys.up) st.potR = Math.max(0, st.potR - 0.03);
    if (!cpuR && keys.down) st.potR = Math.min(1, st.potR + 0.03);
    if (autoL) steer("L");
    if (cpuR) steer("R");
    latchPaddles(); prepScore();
    last = ev; ev = newEv(); st.frame++;
  }
  function scan(n) {
    for (var i = 0; i < n; i++) {
      pixel(st.ph, st.pv);
      st.ph++;
      if (st.ph >= HT) { st.ph = 0; st.pv++; if (st.pv >= VT) { st.pv = 0; endFrame(); } }
    }
  }
  function draw() {
    var d = img.data, decay = mode === "full" ? 1 : 0.992;
    for (var i = 0; i < W * H; i++) {
      if (decay < 1 && buf[i] > 0 && buf[i] < 1.001) buf[i] *= decay;
      var b = buf[i], k = b > 0.5 ? 235 * b + 20 : b * 200;
      d[i * 4] = k; d[i * 4 + 1] = k; d[i * 4 + 2] = k * 0.96; d[i * 4 + 3] = 255;
    }
    octx.putImageData(img, 0, 0);
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(off, 0, 0, cv.width, cv.height);
    if (mode !== "full" && st.ph < W && st.pv < H) {
      var sx = cv.width / W, sy = cv.height / H;
      ctx.fillStyle = "#ff5a4a";
      ctx.fillRect(st.ph * sx - 1, st.pv * sy - 1, sx + 2, sy + 2);
    }
    if (st.over) {
      ctx.fillStyle = "rgba(255,255,255,.85)"; ctx.font = "bold 28px sans-serif"; ctx.textAlign = "center";
      ctx.fillText((st.sL > st.sR ? "Left" : "Right") + " player wins", cv.width / 2, cv.height / 2);
    }
  }
  var panel = document.getElementById("pg-panel"), L = {};
  function lamp(id, hot) { return '<span class="pg-lamp' + (hot ? " hot" : "") + '" id="pgl-' + id + '"></span>'; }
  function bits(id, n) { var s = '<span class="pg-bits" id="pgb-' + id + '">'; for (var i = n - 1; i >= 0; i--) s += '<span class="pg-lamp" data-b="' + i + '"></span>'; return s + "</span>"; }
  function row(lab, inner) { return '<div class="pg-row"><span class="pg-lab">' + lab + "</span>" + inner + "</div>"; }
  panel.innerHTML =
    '<div class="pg-grp" id="pgg-count"><b>Beam counters</b>' + row("horizontal", bits("h", 8) + ' <span class="pg-num" id="pgn-h"></span>') + row("vertical", bits("v", 8) + ' <span class="pg-num" id="pgn-v"></span>') + row("BLANK", lamp("blank")) + "</div>" +
    '<div class="pg-grp"><b>Ball</b>' + row("ball across", lamp("ballH")) + row("ball down", lamp("ballV")) + row("BALL = AND", lamp("ball")) + "</div>" +
    '<div class="pg-grp"><b>Paddles (555 timers)</b>' + row("555 delay L", '<span class="pg-bar"><i id="pgr-l"></i></span>') + row("555 delay R", '<span class="pg-bar"><i id="pgr-r"></i></span>') + row("PADDLE L / R", lamp("padL") + lamp("padR")) + "</div>" +
    '<div class="pg-grp"><b>Gates that are the rules</b>' + row("HIT L / R", lamp("hitL", 1) + lamp("hitR", 1)) + row("WALL", lamp("wall", 1)) + row("hits", bits("hits", 4) + ' <span class="pg-num" id="pgn-hits"></span>') + row("speed up", lamp("sp4") + " ≥4 " + lamp("sp12") + " ≥12") + "</div>" +
    '<div class="pg-grp"><b>Score counters</b>' + row("left", bits("sl", 4)) + row("right", bits("sr", 4)) + row("VIDEO out", lamp("video")) + "</div>";
  ["blank", "ballH", "ballV", "ball", "padL", "padR", "hitL", "hitR", "wall", "sp4", "sp12", "video"].forEach(function (k) { L[k] = document.getElementById("pgl-" + k); });
  function setLamp(k, on) { if (L[k]) L[k].classList.toggle("on", !!on); }
  function setBits(id, val) { var el = document.getElementById("pgb-" + id); if (!el) return; var c = el.children; for (var i = 0; i < c.length; i++) c[i].classList.toggle("on", ((val >> (+c[i].getAttribute("data-b"))) & 1) === 1); }
  function updatePanel() {
    var live = mode !== "full", s = live ? cur : last;
    document.getElementById("pgg-count").classList.toggle("pg-fast", !live);
    setBits("h", live ? st.ph : (st.frame * 37) & 255); setBits("v", live ? st.pv : (st.frame * 13) & 255);
    document.getElementById("pgn-h").textContent = live ? st.ph + " / " + HT : "counting too fast to see";
    document.getElementById("pgn-v").textContent = live ? st.pv + " / " + VT : "";
    setLamp("blank", live ? s.blank : 0);
    setLamp("ballH", s.ballH); setLamp("ballV", s.ballV); setLamp("ball", s.ball);
    setLamp("padL", s.padL); setLamp("padR", s.padR); setLamp("video", s.video);
    setLamp("hitL", live ? (cur.ball && cur.padL) : last.hitL >= 0);
    setLamp("hitR", live ? (cur.ball && cur.padR) : last.hitR >= 0);
    setLamp("wall", live ? (cur.ball && (st.pv === 0 || st.pv === H - 1)) : (last.wallT || last.wallB));
    setBits("hits", st.hits); document.getElementById("pgn-hits").textContent = st.hits;
    setLamp("sp4", wires.speed && st.hits >= 4); setLamp("sp12", wires.speed && st.hits >= 12);
    setBits("sl", st.sL); setBits("sr", st.sR);
    document.getElementById("pgr-l").style.width = (100 * st.pLt / H) + "%";
    document.getElementById("pgr-r").style.width = (100 * st.pRt / H) + "%";
  }
  var NS = "http://www.w3.org/2000/svg", SV = null, WEL = {}, TXT = {}, GEL = {}, SCT = {}, glow = { hitL: 0, hitR: 0, wall: 0 };
  var BOXES = [
    ["clk", 20, 30, 90, 40, "CLOCK", "pulses"],
    ["hcnt", 20, 100, 110, 46, "HORIZONTAL", "COUNTER"],
    ["vcnt", 20, 180, 110, 46, "VERTICAL", "COUNTER"],
    ["t555l", 20, 297, 110, 46, "555 TIMER L", "knob"],
    ["t555r", 20, 377, 110, 46, "555 TIMER R", "knob"],
    ["cbh", 200, 30, 130, 34, "= ball across?", ""],
    ["cbv", 200, 80, 130, 34, "= ball down?", ""],
    ["cnet", 200, 140, 130, 34, "= middle column?", ""],
    ["cedge", 200, 195, 130, 34, "= top/bottom line?", ""],
    ["vff", 600, 180, 120, 40, "UP/DOWN", "flip-flop"],
    ["seg", 600, 250, 120, 40, "SEGMENT", "decoder"],
    ["dff", 600, 320, 120, 40, "DIRECTION", "flip-flop"],
    ["hitc", 600, 390, 120, 40, "HIT COUNTER", "0"],
    ["scc", 820, 30, 130, 40, "SCORE COUNTERS", " "],
    ["dec", 820, 95, 130, 40, "7-SEGMENT", "decoder"],
    ["tv", 910, 230, 60, 40, "TV", "video"]
  ];
  var GATES = [["gball", "and", 390, 50, "BALL"], ["gwall", "and", 480, 190, "WALL"], ["ghitl", "and", 480, 290, "HIT L"], ["ghitr", "and", 480, 370, "HIT R"], ["gvid", "or", 836, 222, "VIDEO"]];
  var WIRES = [
    ["clk", "clk", [[65, 70], [65, 100]]],
    ["hcar", "hcnt", [[65, 146], [65, 180]]],
    ["hbus", "hcnt", [[130, 123], [160, 123], [160, 47], [200, 47]]],
    ["hnet", "hcnt", [[160, 123], [160, 157], [200, 157]]],
    ["vbus", "vcnt", [[130, 203], [175, 203], [175, 97], [200, 97]]],
    ["vedge", "vcnt", [[175, 203], [175, 212], [200, 212]]],
    ["vseg", "vcnt", [[130, 215], [150, 215], [150, 458], [590, 458], [590, 280], [600, 280]]],
    ["trigl", "vcnt", [[150, 285], [75, 285], [75, 297]]],
    ["trigr", "vcnt", [[150, 362], [75, 362], [75, 377]]],
    ["bh", "ballH", [[330, 47], [360, 47], [360, 60], [390, 60]]],
    ["bv", "ballV", [[330, 97], [360, 97], [360, 80], [390, 80]]],
    ["ball", "ball", [[432, 70], [450, 70], [450, 380], [480, 380]]],
    ["ballw", "ball", [[450, 200], [480, 200]]],
    ["balll", "ball", [[450, 300], [480, 300]]],
    ["ballo", "ball", [[450, 70], [790, 70], [790, 232], [836, 232]]],
    ["edge", "edge", [[330, 212], [460, 212], [460, 220], [480, 220]]],
    ["padl", "padL", [[130, 320], [480, 320]]],
    ["padr", "padR", [[130, 400], [480, 400]]],
    ["padlo", "padL", [[470, 320], [470, 440], [802, 440], [802, 252], [836, 252]]],
    ["padro", "padR", [[465, 400], [465, 448], [808, 448], [808, 262], [836, 262]]],
    ["net", "net", [[330, 157], [796, 157], [796, 242], [836, 242]], "net", 600, 157],
    ["wallo", "wall", [[522, 210], [600, 210]], "wall", 562, 210],
    ["hitl", "hitL", [[522, 310], [560, 310]]],
    ["hitr", "hitR", [[522, 390], [560, 390]]],
    ["hitb", "hit", [[560, 270], [560, 410]]],
    ["hseg", "hit", [[560, 270], [600, 270]]],
    ["hdir", "hit", [[560, 340], [600, 340]], "hit", 574, 340],
    ["hcnt2", "hit", [[560, 410], [600, 410]]],
    ["segv", "hit", [[660, 250], [660, 220]], "angle", 660, 236],
    ["spd", "speed", [[720, 410], [760, 410]], "speed", 740, 410],
    ["dirb", "motion", [[720, 340], [760, 340]]],
    ["vertb", "motion", [[720, 200], [760, 200]]],
    ["mot", "motion", [[760, 410], [760, 14], [265, 14], [265, 30]], null, 0, 0, "fb"],
    ["mot2", "motion", [[265, 14], [190, 14], [190, 97], [200, 97]], null, 0, 0, "fb"],
    ["scd", "score", [[885, 70], [885, 95]]],
    ["sco", "score", [[885, 135], [885, 180], [814, 180], [814, 272], [836, 272]]],
    ["vid", "video", [[882, 250], [910, 250]]]
  ];
  var LABELS = [[70, 172, "end of line"], [80, 272, "start of picture"], [268, 10, "ball motion: how far the ball counters slip each picture (direction, angle, speed)"], [372, 452, "line of the hit"], [200, 330, "paddle L"], [200, 410, "paddle R"], [624, 151, "net"], [784, 24, "point when ball leaves court"]];
  function el(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function buildSchem() {
    var host = document.getElementById("pg-schem");
    if (!host) return;
    SV = el("svg", { viewBox: "0 0 980 470", role: "img", "aria-label": "Circuit diagram of the simulated Pong. Wires light up when their signal is on; the scissors cut a wire." }, host);
    WIRES.forEach(function (w) {
      var pts = w[2].map(function (p) { return p[0] + "," + p[1]; }).join(" ");
      WEL[w[0]] = el("polyline", { points: pts, "class": "w" + (w[6] ? " " + w[6] : "") }, SV);
    });
    BOXES.forEach(function (b) {
      el("rect", { x: b[1], y: b[2], width: b[3], height: b[4], rx: 5, "class": "blk" }, SV);
      var t1 = el("text", { x: b[1] + b[3] / 2, y: b[2] + (b[6] ? b[4] / 2 - 3 : b[4] / 2 + 4), "text-anchor": "middle" }, SV); t1.textContent = b[5];
      if (b[6] !== "") { var t2 = el("text", { x: b[1] + b[3] / 2, y: b[2] + b[4] / 2 + 11, "text-anchor": "middle", "class": "t2" }, SV); t2.textContent = b[6]; TXT[b[0]] = t2; }
    });
    GATES.forEach(function (g) {
      var x = g[2], y = g[3], d;
      if (g[1] === "and") d = "M" + x + " " + y + " h22 a20 20 0 0 1 0 40 h-22 z";
      else d = "M" + x + " " + y + " q14 28 0 56 q32 0 46 -28 q-14 -28 -46 -28 z";
      GEL[g[0]] = el("path", { d: d, "class": "gate" }, SV);
      var t = el("text", { x: x + 18, y: y - 4, "text-anchor": "middle" }, SV); t.textContent = g[4] + (g[1] === "and" ? " (AND)" : " (OR)");
    });
    LABELS.forEach(function (l) { var t = el("text", { x: l[0], y: l[1], "class": "t2" }, SV); t.textContent = l[2]; });
    WIRES.forEach(function (w) {
      if (!w[3]) return;
      var g = el("g", { "class": "scis", tabindex: "0", role: "button", transform: "translate(" + w[4] + "," + w[5] + ")" }, SV);
      el("circle", { r: 8 }, g);
      var t = el("text", { y: 4, "text-anchor": "middle" }, g); t.textContent = "✂";
      var title = el("title", {}, g); title.textContent = "Cut or reconnect this wire";
      g.setAttribute("aria-label", "Cut or reconnect the " + w[3] + " wire");
      function toggle() { var cb = root.querySelector('input[data-wire="' + w[3] + '"]'); if (cb) { cb.checked = !cb.checked; cb.dispatchEvent(new Event("change")); } }
      g.addEventListener("click", toggle);
      g.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } });
      SCT[w[0]] = t;
    });
  }
  function updateSchem() {
    if (!SV) return;
    var live = mode !== "full", s = live ? cur : last;
    if (live) { glow.hitL = cur.ball && cur.padL ? 1 : 0; glow.hitR = cur.ball && cur.padR ? 1 : 0; glow.wall = cur.ball && (st.pv === 0 || st.pv === H - 1) ? 1 : 0; }
    else {
      glow.hitL = last.hitL >= 0 ? 12 : Math.max(0, glow.hitL - 1);
      glow.hitR = last.hitR >= 0 ? 12 : Math.max(0, glow.hitR - 1);
      glow.wall = (last.wallT || last.wallB) ? 12 : Math.max(0, glow.wall - 1);
    }
    var sig = {
      clk: 1, hcnt: 1, vcnt: live ? (st.ph < 4 ? 1 : 0) : 1,
      ballH: s.ballH, ballV: s.ballV, ball: s.ball, net: live ? cur.net : (wires.net ? 1 : 0),
      edge: live ? (st.pv === 0 || st.pv === H - 1 ? 1 : 0) : 1, padL: s.padL, padR: s.padR,
      hitL: glow.hitL > 0, hitR: glow.hitR > 0, hit: glow.hitL > 0 || glow.hitR > 0, wall: glow.wall > 0,
      speed: wires.speed && st.hits >= 4, motion: 1, score: live ? cur.score : 1, video: s.video
    };
    var EVENT = { hitL: 1, hitR: 1, hit: 1, wall: 1 };
    WIRES.forEach(function (w) {
      var cut = w[3] && !wires[w[3]], e = WEL[w[0]], act = !cut && !!sig[w[1]], bright = act && (live || EVENT[w[1]]);
      e.classList.toggle("cut", !!cut);
      e.classList.toggle("on", bright);
      e.classList.toggle("mid", act && !bright);
      if (SCT[w[0]]) SCT[w[0]].textContent = cut ? "✕" : "✂";
    });
    GEL.gball.classList.toggle("on", live && !!s.ball);
    GEL.gwall.classList.toggle("on", glow.wall > 0);
    GEL.ghitl.classList.toggle("on", glow.hitL > 0);
    GEL.ghitr.classList.toggle("on", glow.hitR > 0);
    GEL.gvid.classList.toggle("on", live && !!s.video);
    TXT.dff.textContent = st.vx > 0 ? "→ right" : "← left";
    TXT.vff.textContent = st.vy < 0 ? "↑ up" : (st.vy > 0 ? "↓ down" : "straight");
    TXT.hitc.textContent = st.hits + (wires.speed ? (st.hits >= 12 ? " (fastest)" : (st.hits >= 4 ? " (faster)" : "")) : "");
    TXT.scc.textContent = "L " + st.sL + "  ·  R " + st.sR;
    TXT.hcnt.textContent = live ? "count " + st.ph : "counting";
    TXT.vcnt.textContent = live ? "line " + st.pv : "counting";
    TXT.t555l.textContent = "delay " + st.pLt + " lines";
    TXT.t555r.textContent = "delay " + st.pRt + " lines";
  }
  buildSchem();
  var RATE = { full: HT * VT, slow: 520, crawl: 24 };
  function loop() {
    if (!paused && visible) { scan(RATE[mode]); draw(); updatePanel(); updateSchem(); }
    requestAnimationFrame(loop);
  }
  function potFromEvent(e) {
    var r = cv.getBoundingClientRect(), y = (e.clientY - r.top) / r.height * H;
    var pot = Math.max(0, Math.min(1, (y - PH / 2 - GAP) / (H - PH - 2 * GAP)));
    if ((e.clientX - r.left) < r.width / 2) { st.potL = pot; autoL = false; } else if (!cpuR) { st.potR = pot; }
  }
  cv.addEventListener("pointermove", function (e) { if (e.pointerType === "mouse" || e.buttons) potFromEvent(e); });
  cv.addEventListener("pointerdown", function (e) { potFromEvent(e); cv.focus(); });
  cv.addEventListener("keydown", function (e) {
    var k = e.key;
    if (k === "w" || k === "W") keys.w = true; else if (k === "s" || k === "S") keys.s = true;
    else if (k === "ArrowUp") keys.up = true; else if (k === "ArrowDown") keys.down = true; else return;
    e.preventDefault();
  });
  cv.addEventListener("keyup", function (e) {
    var k = e.key;
    if (k === "w" || k === "W") keys.w = false; else if (k === "s" || k === "S") keys.s = false;
    else if (k === "ArrowUp") keys.up = false; else if (k === "ArrowDown") keys.down = false;
  });
  cv.addEventListener("blur", function () { keys = {}; });
  document.getElementById("pg-serve").addEventListener("click", function () { reset(); prepScore(); buf.fill(0); });
  var pb = document.getElementById("pg-pause");
  pb.addEventListener("click", function () { paused = !paused; pb.textContent = paused ? "Resume" : "Pause"; });
  document.getElementById("pg-speed").addEventListener("change", function (e) { mode = e.target.value; if (mode === "full") buf.fill(0); });
  document.getElementById("pg-cpu").addEventListener("change", function (e) { cpuR = e.target.checked; });
  document.getElementById("pg-sound").addEventListener("change", function (e) { soundOn = e.target.checked; if (soundOn) beep(15734 / 32, 0.04); });
  root.querySelectorAll("input[data-wire]").forEach(function (cb) { cb.addEventListener("change", function () { wires[cb.getAttribute("data-wire")] = cb.checked; }); });
  if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(root);
  reset(); prepScore(); loop();
})();
</script>
