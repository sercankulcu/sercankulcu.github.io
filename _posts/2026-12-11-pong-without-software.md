---
title: "Pong Without Software: A Game Made of Wires"
excerpt: "The 1972 arcade Pong had no processor, no program and no framebuffer. Every rule was a piece of wiring around counters and flip-flops. How that works, with a simulator you can play, slow down and cut wires in."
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
.pg-sim .pg-scopebox { margin-top: 12px; font-size: .85em; opacity: .9; }
.pg-sim .pg-scopebox canvas { aspect-ratio: auto; height: 80px; background: transparent; border: 1px solid var(--pg-line); cursor: default; margin-top: 4px; }
</style>

A colour-coded circuit diagram has been going around this week with a short caption: the original Pong, from 1972, had no software, no microprocessor and no memory. The first two are true. The third needs care. Pong had no RAM, no stored program and no framebuffer, but its game state was held in counters and flip-flops, which are memory of the simplest kind. Every rule of the game was wiring around them.

It sounds impossible to anyone who learned programming first. Where is the ball's position kept, if there is no variable for it? Where is the line that says "if the ball touches the paddle, send it back"? The answer is that each of these things is a small circuit, and the rules happen in the timing of electrical signals. The simulator below models those circuits, clock by clock, following Stephen Edwards' detailed description of the board: the beam counters, the ball's own position counters, the 555 paddle timers, the hit and bounce flip-flops, the hit counter and the score counters. You can play it, slow it down to single clock pulses, and cut wires. Under the screen is the circuit diagram of the simulator: each wire lights up while its signal is on, and the scissors on a wire cut it.

<div class="pg-sim" id="pg-sim">
<div class="pg-top">
<canvas id="pg-screen" width="640" height="480" tabindex="0" aria-label="Pong screen drawn by the simulated circuit. Use W and S, or the arrow keys, or drag on the screen to move the paddles."></canvas>
<div class="pg-panel" id="pg-panel" aria-label="Signals inside the circuit"></div>
</div>
<div class="pg-scopebox"><span>Video out, <span id="pgn-scope"></span> (bottom to top: sync, black, grey, white)</span><canvas id="pg-scope" width="910" height="80"></canvas></div>
<div class="pg-schem" id="pg-schem"></div>
<div class="pg-controls">
<button type="button" id="pg-coin">Insert coin</button>
<button type="button" id="pg-pause">Pause</button>
<button type="button" id="pg-step1">+1 clock</button>
<button type="button" id="pg-stepl">+1 line</button>
<label>Beam <select id="pg-speed"><option value="full">full speed (60 fields a second)</option><option value="slow">slow (about 1 field a second)</option><option value="crawl">very slow (about 3 lines a second)</option></select></label>
<label>Game ends at <select id="pg-win"><option value="11">11</option><option value="15">15</option></select> (switch SW1)</label>
<label><input type="checkbox" id="pg-cpu" checked> right paddle plays by itself</label>
<label><input type="checkbox" id="pg-sound"> sound</label>
</div>
<fieldset>
<legend>Wires (untick to cut one)</legend>
<label><input type="checkbox" data-wire="hit" checked> HIT1/HIT2 → direction flip-flop H3B</label>
<label><input type="checkbox" data-wire="wall" checked> EDGE → bounce flip-flop A2A</label>
<label><input type="checkbox" data-wire="angle" checked> paddle line → hit-zone flip-flops</label>
<label><input type="checkbox" data-wire="speed" checked> hit counter F1 → MOVE</label>
<label><input type="checkbox" data-wire="net" checked> net → video</label>
<label><input type="checkbox" id="pg-bug" checked> gate A6a wired as on the real board</label>
</fieldset>
<p class="pg-note">Left paddle: W and S, or drag on the left half of the screen (click the screen first for the keys). Right paddle: untick "plays by itself", then use ↑ and ↓ or the right half. The left paddle plays by itself until you touch it. When a player reaches the final score, the game falls into attract mode, as the arcade machine did: the paddles disappear and the ball bounces off all four sides. Press <b>Insert coin</b> to play again.</p>
</div>

## A picture that is never stored

A television in 1972 drew its picture with an electron beam that swept the screen from left to right, line after line, about 60 times a second. A modern game keeps the whole picture in memory and sends it to the screen. Pong had no memory big enough for a picture. Instead, at every moment the circuit answered one question: should the beam be bright right here, right now?

To know where the beam is, the circuit uses two counters driven by a 7.16 MHz clock. The horizontal counter counts from 0 to 454 and starts again, 455 counts for each line. The vertical counter counts the lines from 0 to 261 and starts again, 262 lines for each picture, or field, which gives 60.05 fields a second. These are timing figures, not a resolution. The first 80 counts of every line and the first 16 lines of every field are blanking, the time the beam needs to fly back, and the sync pulses that tell the television when a new line and a new field begin are placed inside them. What is left is about 375 by 246 visible positions, and that is what the simulator shows.

Everything on the screen is a comparison against these counters. The net is bright in column 256, and only on lines where one bit of the line count is set, which gives four lines on and four off. The paddles, the ball and the score are similar tests. Their outputs are combined into one video signal, and a small resistor network mixes it with the sync pulses to make the composite signal for the television. The score goes through a larger resistor, so it is a little dimmer than the ball, the paddles and the net. The trace under the screen shows this signal for one line: the sync pulse at the bottom, then black, grey for the score and white.

In the simulator, choose **very slow** or press **+1 clock** to watch this happen. The counter lights in the panel step through their binary values, and the wires into the BALL gate light up only while the beam passes over the ball. The browser needs an image buffer to show the result on your screen, but nothing in the circuit model reads it back. The picture is only what the beam has drawn.

## Counters instead of variables

The ball's position is not a number anywhere either. The ball has its own pair of counters, which run at almost the same rate as the beam counters, an idea from a 1974 patent by Nolan Bushnell. The horizontal ball counter counts from 138 up to 511 on every visible clock, 374 counts, which is exactly one line. The ball is drawn while it shows 508 to 511, so it is four pixels wide. Because the period matches the line, the ball stays in the same column. On a few lines of each field, a signal called MOVE makes the counter restart at 139 or 137 instead of 138. Each such line makes the count one shorter or one longer, so the ball moves one pixel left or right for every line with MOVE. The direction is a flip-flop, H3B, which chooses between 139 and 137.

The vertical ball counter works in the same way. It counts once per visible line, 246 times a field, and restarts at a value N between 7 and 13. With N = 10 its period is exactly 246 and the ball stays at the same height. With N = 7 the ball moves three lines down each field, and with N = 13 three lines up. The panel shows both ball counters. At full speed it shows their values at the start of each field, which is the ball's position in the only form the machine has.

Cut the **EDGE → A2A** wire to see the counter nature of the ball. The top and bottom bounce is another flip-flop, A2A, which inverts the vertical motion when the ball is visible at the moment vertical blanking ends, that is, when the ball counter wraps across the edge of the picture. Without it, the counter simply keeps wrapping: the ball leaves the bottom, passes through the lines the television never shows, and comes back in at the top.

## A paddle is a timer

Each paddle is made with a 555 timer, a cheap chip that produces one pulse of adjustable length when it is triggered. The player's knob is a potentiometer on the timer's control input, and it sets that length. Both timers are triggered near the bottom of the screen, on line 256, and each paddle starts on the line where its pulse ends, after the vertical counter has wrapped round. Turn the knob, the pulse gets longer, and the paddle moves down. A small counter then counts 15 lines and switches the paddle off, so the timer only sets the top of the paddle. The bars in the panel show the timer delays, and the lamps show the timer outputs.

The paddle is also divided into zones. When the ball hits it, the top three bits of the paddle's line counter are copied, inverted, into three flip-flops, and an adder turns them into the restart value N of the vertical ball counter. The top of the paddle sends the ball up steeply, the bottom sends it down steeply, and a wide zone in the middle sends it straight back: three speeds up, three down and a flat one. Cut the **paddle line → hit-zone** wire and the flip-flops read 1s, because a TTL input that is not connected behaves like a 1. Every hit then sends the ball steeply up.

Edwards also found a wiring error in this part. One of the three bits comes from the wrong player's paddle counter, on the original schematic and on the board, so on some hits the angle depends on where the other paddle is. The simulator is wired the same way. Untick **gate A6a wired as on the real board** to correct it.

## A collision is an AND gate

This is the part that surprises programmers most. There is no code that compares the ball's coordinates with the paddle's. The circuit only asks whether the ball signal and a paddle signal are on at the same moment. If they are, the beam is drawing both at the same spot, so they overlap. That is an AND gate: HIT1 for the left paddle and HIT2 for the right one. HIT1 sets the direction flip-flop to "right" and HIT2 sets it to "left". It does not toggle it, and Edwards points out why that matters: a ball that is still inside the paddle on the next line cannot be turned round a second time. The same hit also resets A2A and loads the zone flip-flops. In the diagram you can see it happen: the BALL wire and a paddle wire light up, the HIT gate glows, and the pulse runs on to H3B. Cut those wires, or untick **HIT1/HIT2 → H3B**, and the ball passes straight through your paddle. Nothing else in the machine knows that it should have stopped.

The other rules are wired too. A four-bit counter, F1, counts the hits in a rally and stops at 12. A small state machine reads it and turns on MOVE for one line per field at first, for two lines after four hits and for three lines after twelve. Only the horizontal speed changes; the vertical speed comes from the paddle zone. Each score is a decade counter with a flip-flop for the tens, and a 7448 decoder, a chip made for seven-segment displays, draws the digits. A switch on the board, SW1, ends the game at 11 or 15 points. When the ball reaches the blanking area at either side, the MISS gate adds a point and starts the serve timer, a third 555, which gives a pause of about 1.7 seconds. A fourth 555 sets the length of the score sound. The sounds themselves are square waves taken from bits of the counters: about 490 Hz for a hit and about 980 Hz for a wall or a point.

Even the famous quirk is in the hardware. The paddles do not reach the top of the screen, because the timer's delay cannot be made short enough. Allan Alcorn, who designed the game, said later that he could have fixed it but left it, because the gap lets a long rally end. He called it a happy accident. The simulator has the same gap.

## The board and the bar

Alcorn built Pong at Atari in 1972 as a training exercise. The finished board is made of ordinary TTL logic chips, four 555 timers and a few transistors, with no processor of any kind. The prototype was put in a cabinet at Andy Capp's Tavern in Sunnyvale, California. Within days the bar called to say the machine had stopped working. When Alcorn opened it, the coin box was so full of quarters that it could take no more.

## Why the microprocessor won

Wiring the rules has a clear cost: most changes to a rule mean changing the board. The designers could only offer choices they had wired in advance, like the 11 or 15 switch. A different angle table or another speed step meant new chips and new tracks. A few years later, games moved to microprocessors, and the rules became a program that could be changed without touching the hardware. This is the same step the [Microprocessors](/teaching/microprocessors/) course starts from: a processor is a general circuit whose behaviour comes from a program in memory.

Pong is still a good teacher for the other direction. A processor does not turn each line of a program into a circuit of its own. It reuses one set of circuits, step after step, under the control of the program. But those circuits are built from the same parts as Pong: counters, flip-flops, comparisons, and gates that ask whether two signals are true at the same time.

**About the simulator.** It follows the circuit as Edwards describes it, clock by clock: the horizontal and vertical counters with their blanking and sync timing, the two ball counters with the restart values above, the flip-flops H3B and A2A, the zone flip-flops and their table, the hit counter F1 and MOVE, the paddle timers with their 15-line counters, the score counters, the MISS logic, the serve timer, and the attract mode the game falls into when it ends. It is still a model, not a gate-level copy. The 555 delays change linearly with the knob, which the real timer does not do. The score digits come from the right counters, but I drew the segments in positions of my own, because I did not copy the exact segment gates. The ball is four lines tall, which I assumed from its width, and it is hidden while the serve timer runs, because Edwards does not describe exactly how the serve signal affects it. The length of the hit sound is approximate, and the timing effects of the ripple counters that Edwards describes are not modelled. The simulator runs at the real rate of 60.05 fields a second, measured with your computer's clock, so a fast screen does not make the game faster. The right paddle can play by itself, which the original could not do: it needed two people.

**Corrections, 12 December 2026.** The first version of this post had several errors, which a reader's review pointed out. It said that Pong had no memory at all, that the board had two 555 timers instead of four, that the paddle timers were triggered at the start of the picture, that a hit toggled the direction flip-flop and that the game always ended at 11, and it described 455 by 262 as the size of the picture. Its simulator moved the ball with variables instead of counters, and its speed depended on the refresh rate of the screen. The text and the simulator were rewritten against Edwards' description of the circuit.

**Sources:** [Stephen A. Edwards, "Reconstructing Pong on an FPGA", Columbia University, 2012](https://www.cs.columbia.edu/~sedwards/papers/edwards2012reconstructing.pdf), [Dan Boris, "Pong" (schematic and technical notes)](https://atarihq.com/danb/pong.shtml), [IEEE Spectrum, "November Marks the 50th Anniversary of Pong. Why Should We Care?"](https://spectrum.ieee.org/pong-video-game), [Computer History Museum, "50 Years of Fun With Pong"](https://computerhistory.org/blog/50-years-of-fun-with-pong/), [Hugo Holden, "Recreating Arcade Pong", Silicon Chip, June 2021](https://www.siliconchip.com.au/Issue/SC/2021/June/Recreating+Arcade+Pong), [Mark Tomasovic on X, the circuit diagram post](https://x.com/MarkTomasovic/status/2131048919484576072)

<script>
(function () {
  var root = document.getElementById("pg-sim");
  if (!root) return;
  var HT = 455, VT = 262, X0 = 80, Y0 = 16, W = HT - X0, H = VT - Y0;
  var DMIN = 38, DMAX = 252;
  var TAB = [[7, 8, 9, 10, 10, 11, 12, 13], [13, 12, 11, 10, 10, 9, 8, 7]];
  var SEG = [0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F];
  var DIG = [160, 192, 288, 320], SY0 = 32;

  var hc = 0, vc = 0, hb = 138, vb = 130, dirR = 0, a2a = 0, zone = 0, hits = 0;
  var outL = 0, remL = 0, cntL = 15, outR = 0, remR = 0, cntR = 15;
  var sL = 0, sR = 0, serveT = 0, serveWait = 0, attract = 0, missNow = 0, missLast = 0;
  var hitSnd = 0, wallSnd = 0, scoreSnd = 0;
  var potL = 0.5, potR = 0.5, winAt = 11, bug = true;
  var wires = { hit: true, wall: true, angle: true, speed: true, net: true };
  var hvid = 0, vvid = 0, ball = 0, padL = 0, padR = 0, net = 0, score = 0, vidLevel = 0, moveLines = 1;
  var latch = { hb: 138, vb: 130 }, ev = { hit1: 0, hit2: 0, wall: 0, miss: 0 };
  var seenY = -1, seenX = -1, seenYp = -1, seenXp = -1, fieldSeenY = -1, fieldSeenX = -1;
  var mode = "full", paused = false, visible = true, cpuR = true, autoL = true, soundOn = false, keys = {};

  var cv = document.getElementById("pg-screen"), ctx = cv.getContext("2d");
  var off = document.createElement("canvas"); off.width = W; off.height = H;
  var octx = off.getContext("2d"), img = octx.createImageData(W, H), px = new Uint32Array(img.data.buffer);
  var lum = new Float32Array(W * H);
  var scope = document.getElementById("pg-scope"), sctx = scope ? scope.getContext("2d") : null;
  var scopeLine = 140, scopeBuf = new Uint8Array(HT), scopeShown = 140;

  function delayFor(p) { return Math.round(DMIN + p * (DMAX - DMIN)); }
  function speedLines() { if (!wires.speed) return 1; return hits >= 12 ? 3 : (hits >= 4 ? 2 : 1); }
  function vReload() { return TAB[a2a][attract ? 0 : zone]; }
  function serving() { return serveT > 0 || serveWait; }

  function scoreDigit(i) {
    var v = i < 2 ? sL : sR;
    if (i === 0 || i === 2) return v >= 10 ? 1 : -1;
    return v % 10;
  }
  function scorePixel(h, v) {
    if (v < SY0 || v >= SY0 + 32) return 0;
    for (var i = 0; i < 4; i++) {
      var x = h - DIG[i] - 16;
      if (x < 0 || x >= 16) continue;
      var d = scoreDigit(i);
      if (d < 0) return 0;
      var m = SEG[d], y = v - SY0;
      var top = y < 4, mid = y >= 14 && y < 18, bot = y >= 28, up = y < 16, lo = y >= 16;
      var lf = x < 4, rt = x >= 12;
      if (top && (m & 1)) return 1;
      if (mid && (m & 64)) return 1;
      if (bot && (m & 8)) return 1;
      if (rt && up && (m & 2)) return 1;
      if (rt && lo && (m & 4)) return 1;
      if (lf && lo && (m & 16)) return 1;
      if (lf && up && (m & 32)) return 1;
      return 0;
    }
    return 0;
  }

  function point(toLeft) {
    if (toLeft) sL++; else sR++;
    hits = 0;
    scoreSnd = 14;
    serveT = 102; serveWait = 0;
    if (sL >= winAt || sR >= winAt) attract = 1;
  }
  function insertCoin() {
    sL = 0; sR = 0; hits = 0; attract = 0; serveT = 102; serveWait = 0; scoreSnd = 0;
  }

  function fieldStart() {
    latch.hb = hb; latch.vb = vb; missLast = missNow; missNow = 0;
    if (serveT > 0) { serveT--; if (serveT === 0) serveWait = 1; }
    if (hitSnd > 0) hitSnd--;
    if (wallSnd > 0) wallSnd--;
    if (scoreSnd > 0) scoreSnd--;
    seenYp = seenY; seenXp = seenX; seenY = fieldSeenY; seenX = fieldSeenX; fieldSeenY = -1; fieldSeenX = -1;
    for (var k in ev) if (ev[k] > 0) ev[k]--;
    if (keys.w) { potL = Math.max(0, potL - 0.02); autoL = false; }
    if (keys.s) { potL = Math.min(1, potL + 0.02); autoL = false; }
    if (!cpuR && keys.up) potR = Math.max(0, potR - 0.02);
    if (!cpuR && keys.down) potR = Math.min(1, potR + 0.02);
    if (autoL) steer(0);
    if (cpuR) steer(1);
    moveLines = attract ? 1 : speedLines();
    if (mode === "full") scopeLine = seenY >= 0 ? seenY + 1 : 140;
    scopeShown = scopeLine;
    sound();
  }
  function steer(side) {
    var pot = side ? potR : potL, top = delayFor(pot) - 6, target;
    var toward = seenY >= 0 && (side ? dirR === 1 : dirR === 0);
    if (toward) {
      var vy = seenYp >= 0 ? seenY - seenYp : 0;
      if (Math.abs(vy) > 4) vy = 0;
      var dx = side ? 384 - seenX : seenX - 132;
      var lead = Math.max(0, Math.min(60, dx / Math.max(1, moveLines))) * vy;
      target = seenY + 2 + lead * 0.6 - 7;
    } else target = 130;
    target = Math.max(DMIN - 6, Math.min(DMAX - 6, target));
    var step = Math.max(-3, Math.min(3, target - top));
    var np = (top + step + 6 - DMIN) / (DMAX - DMIN);
    np = Math.max(0, Math.min(1, np));
    if (side) potR = np; else potL = np;
  }

  function clock() {
    if (hc === 0) {
      if (vc === 0) fieldStart();
      if (vc === 256) { outL = 1; remL = delayFor(potL); outR = 1; remR = delayFor(potR); }
      else {
        if (outL) { if (--remL <= 0) { outL = 0; cntL = 0; if (serveWait) serveWait = 0; } } else if (cntL < 15) cntL++;
        if (outR) { if (--remR <= 0) { outR = 0; cntR = 0; } } else if (cntR < 15) cntR++;
      }
      if (vc === 16 && vvid) {
        if (wires.wall) a2a ^= 1;
        if (!attract) wallSnd = 1;
        ev.wall = 10;
      }
    }
    if (hc >= 81) {
      if (hb === 511) hb = vc < moveLines ? (dirR ? 137 : 139) : 138;
      else hb++;
    }
    if (hc === 64 && vc >= 16) vb = vb === 255 ? vReload() : vb + 1;
    hvid = hb >= 508 ? 1 : 0;
    vvid = vb >= 252 ? 1 : 0;
    var hblank = hc < X0, vblank = vc < Y0;
    ball = hvid && vvid && !serving() ? 1 : 0;
    padL = !attract && !outL && cntL < 15 && hc >= 128 && hc < 132 ? 1 : 0;
    padR = !attract && !outR && cntR < 15 && hc >= 384 && hc < 388 ? 1 : 0;
    if (ball && (padL || padR)) {
      var own = padL ? cntL : cntR, other = padL ? cntR : cntL;
      var bits = own >> 1;
      if (bug) bits = (bits & 6) | ((other >> 1) & 1);
      if (wires.hit) dirR = padL ? 1 : 0;
      a2a = 0;
      zone = wires.angle ? (~bits) & 7 : 7;
      if (hitSnd === 0 && hits < 12) hits++;
      hitSnd = 4;
      if (padL) ev.hit1 = 10; else ev.hit2 = 10;
    }
    var miss = hvid && hblank ? 1 : 0;
    if (miss && !missNow) {
      missNow = 1;
      if (!missLast) {
        if (attract) dirR ^= 1;
        else if (!serving()) { point(dirR === 1); ev.miss = 10; }
      }
    }
    net = wires.net && hc === 256 && (vc & 4) ? 1 : 0;
    score = !hblank && !vblank && vc < 64 ? scorePixel(hc, vc) : 0;
    var white = ball || padL || padR || net;
    var sync = (hc >= 32 && hc < 64) || (vc >= 4 && vc < 8);
    vidLevel = sync ? 0 : ((hblank || vblank) ? 1 : (white ? 3 : (score ? 2 : 1)));
    if (mode !== "full" || vc === scopeLine) scopeBuf[hc] = vidLevel;
    if (!hblank && !vblank) {
      lum[(vc - Y0) * W + (hc - X0)] = white ? 1 : (score ? 0.55 : 0);
      if (ball && fieldSeenY < 0) { fieldSeenY = vc; fieldSeenX = hc; }
    }
    hc++;
    if (hc === HT) { hc = 0; vc++; if (vc === VT) vc = 0; }
  }

  var AC = null, osc = null, gain = null;
  function sound() {
    if (!soundOn || attract) { if (gain) gain.gain.value = 0; return; }
    var f = 0;
    if (hitSnd > 0) f = 15734 / 32;
    else if (wallSnd > 0 || scoreSnd > 0) f = 15734 / 16;
    if (!AC) return;
    if (f) { osc.frequency.value = f; gain.gain.value = 0.05; } else gain.gain.value = 0;
  }
  function startAudio() {
    var A = window.AudioContext || window.webkitAudioContext;
    if (!A || AC) return;
    AC = new A(); osc = AC.createOscillator(); gain = AC.createGain();
    osc.type = "square"; gain.gain.value = 0; osc.connect(gain); gain.connect(AC.destination); osc.start();
  }

  function draw() {
    var full = mode === "full";
    for (var i = 0; i < lum.length; i++) {
      var l = lum[i];
      var g = l >= 0.99 ? 255 : (l > 0.5 ? 170 : Math.round(l * 200));
      px[i] = 0xff000000 | (g << 16) | (g << 8) | g;
      if (!full && l > 0) lum[i] = l * 0.985;
    }
    octx.putImageData(img, 0, 0);
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(off, 0, 0, cv.width, cv.height);
    if (!full) {
      var sx = cv.width / W, sy = cv.height / H;
      var bx = (hc - X0) * sx, by = (vc - Y0) * sy;
      ctx.strokeStyle = "#ff5a4a"; ctx.lineWidth = 2;
      if (hc >= X0 && vc >= Y0) { ctx.beginPath(); ctx.arc(bx, by, 6, 0, 7); ctx.stroke(); }
      else {
        ctx.fillStyle = "rgba(255,90,74,.9)"; ctx.font = "16px ui-monospace, monospace";
        ctx.fillText(vc < Y0 ? "beam in vertical blanking (line " + vc + ")" : "beam in horizontal blanking", 10, cv.height - 12);
      }
    }
    drawScope();
  }
  function drawScope() {
    if (!sctx) return;
    var w = scope.width, h = scope.height, lv = [h - 6, h * 0.66, h * 0.36, 8];
    sctx.clearRect(0, 0, w, h);
    sctx.strokeStyle = "rgba(127,127,127,.35)"; sctx.lineWidth = 1;
    for (var k = 0; k < 4; k++) { sctx.beginPath(); sctx.moveTo(0, lv[k]); sctx.lineTo(w, lv[k]); sctx.stroke(); }
    sctx.strokeStyle = "#ffb02e"; sctx.lineWidth = 1.5; sctx.beginPath();
    var upto = mode !== "full" ? hc : HT;
    for (var x = 0; x < upto; x++) {
      var X = x / HT * w, Y = lv[scopeBuf[x]];
      if (x === 0) sctx.moveTo(X, Y); else sctx.lineTo(X, Y);
    }
    sctx.stroke();
    var lab = document.getElementById("pgn-scope");
    if (lab) lab.textContent = mode !== "full" ? "line " + vc + ", drawn so far" : "line " + scopeShown + ", through the ball";
  }

  var L = {};
  function bits(id, n) { var s = '<span class="pg-bits" id="pgb-' + id + '">'; for (var i = n - 1; i >= 0; i--) s += '<i class="pg-lamp" data-b="' + i + '"></i>'; return s + "</span>"; }
  function lamp(id, hot) { return '<i class="pg-lamp' + (hot ? " hot" : "") + '" id="pgl-' + id + '"></i>'; }
  function row(lab, inner) { return '<div class="pg-row"><span class="pg-lab">' + lab + "</span>" + inner + "</div>"; }
  function num(id) { return ' <span class="pg-num" id="pgn-' + id + '"></span>'; }
  document.getElementById("pg-panel").innerHTML =
    '<div class="pg-grp" id="pgg-beam"><b>Beam counters</b>' +
      row("H (0–454)", bits("h", 9) + num("h")) + row("V (0–261)", bits("v", 9) + num("v")) +
      row("blank / sync", lamp("hbl") + lamp("hsy") + " H " + lamp("vbl") + lamp("vsy") + " V") + "</div>" +
    '<div class="pg-grp"><b>Ball counters</b>' +
      row("ball H", bits("bh", 9) + num("bh")) + row("ball V", bits("bv", 8) + num("bv")) +
      row("HVID VVID", lamp("hvid") + lamp("vvid") + " ball " + lamp("ball")) +
      row("reloads", '<span class="pg-num" id="pgn-rel"></span>') + "</div>" +
    '<div class="pg-grp"><b>Flip-flops and counters</b>' +
      row("direction", '<span class="pg-num" id="pgn-dir"></span>') +
      row("A2A bounce", lamp("a2a")) + row("hit zone", bits("zone", 3)) +
      row("hits (F1)", bits("hits", 4) + num("hits")) + "</div>" +
    '<div class="pg-grp"><b>555 timers and paddle counters</b>' +
      row("B9 left", lamp("oL") + '<span class="pg-bar"><i id="pgr-l"></i></span>' + bits("cL", 4)) +
      row("A9 right", lamp("oR") + '<span class="pg-bar"><i id="pgr-r"></i></span>' + bits("cR", 4)) + "</div>" +
    '<div class="pg-grp"><b>Score counters and game control</b>' +
      row("left", lamp("tL") + bits("sL", 4) + num("sL")) + row("right", lamp("tR") + bits("sR", 4) + num("sR")) +
      row("serve / attract", lamp("serve") + " " + lamp("attract", 1)) + "</div>";
  root.querySelectorAll("#pg-panel .pg-lamp[id]").forEach(function (e) { L[e.id.slice(4)] = e; });
  function setLamp(k, on) { if (L[k]) L[k].classList.toggle("on", !!on); }
  function setBits(id, val) { var el = document.getElementById("pgb-" + id); if (!el) return; var c = el.children; for (var i = 0; i < c.length; i++) c[i].classList.toggle("on", val >= 0 && ((val >> (+c[i].getAttribute("data-b"))) & 1) === 1); }
  function setNum(id, t) { var e = document.getElementById("pgn-" + id); if (e) e.textContent = t; }
  function updatePanel() {
    var live = mode !== "full";
    document.getElementById("pgg-beam").classList.toggle("pg-fast", !live);
    setBits("h", live ? hc : -1); setBits("v", live ? vc : -1);
    setNum("h", live ? String(hc) : "7.16 million counts a second");
    setNum("v", live ? String(vc) : "60 fields a second");
    setLamp("hbl", live && hc < X0); setLamp("hsy", live && hc >= 32 && hc < 64);
    setLamp("vbl", live && vc < Y0); setLamp("vsy", live && vc >= 4 && vc < 8);
    var bh = live ? hb : latch.hb, bv = live ? vb : latch.vb;
    setBits("bh", bh); setBits("bv", bv);
    setNum("bh", bh + (live ? "" : " at start of field"));
    setNum("bv", bv + (live ? "" : " at start of field"));
    setLamp("hvid", live && hvid); setLamp("vvid", live && vvid); setLamp("ball", live && ball);
    var hr = dirR ? 137 : 139;
    setNum("rel", "H 138, or " + hr + " on " + moveLines + (moveLines > 1 ? " lines" : " line") + " · V " + vReload());
    setNum("dir", dirR ? "→ right (H3B)" : "← left (H3B)");
    setLamp("a2a", a2a); setBits("zone", attract ? 0 : zone);
    setBits("hits", hits); setNum("hits", hits + (hits >= 12 ? " (fastest)" : (hits >= 4 ? " (faster)" : "")));
    setLamp("oL", outL); setLamp("oR", outR);
    document.getElementById("pgr-l").style.width = (100 * (delayFor(potL) - DMIN) / (DMAX - DMIN)) + "%";
    document.getElementById("pgr-r").style.width = (100 * (delayFor(potR) - DMIN) / (DMAX - DMIN)) + "%";
    setBits("cL", cntL); setBits("cR", cntR);
    setLamp("tL", sL >= 10); setBits("sL", sL % 10); setNum("sL", String(sL));
    setLamp("tR", sR >= 10); setBits("sR", sR % 10); setNum("sR", String(sR));
    setLamp("serve", serving()); setLamp("attract", attract);
  }

  var NS = "http://www.w3.org/2000/svg", SV = null, WEL = {}, TXT = {}, GEL = {}, SCT = {};
  var BOXES = [
    ["clk", 20, 20, 110, 40, "CLOCK", "7.16 MHz"],
    ["hcnt", 20, 90, 110, 46, "H COUNTER", "0–454"],
    ["vcnt", 20, 170, 110, 46, "V COUNTER", "0–261"],
    ["t555l", 20, 300, 110, 40, "555 B9", "left knob"],
    ["t555r", 20, 380, 110, 40, "555 A9", "right knob"],
    ["sync", 190, 20, 140, 40, "SYNC, BLANK", "latches"],
    ["hball", 190, 90, 140, 46, "BALL H COUNTER", "reload 138"],
    ["vball", 190, 170, 140, 46, "BALL V COUNTER", "reload 10"],
    ["netb", 190, 240, 140, 34, "NET", "column 256"],
    ["pcl", 190, 300, 140, 40, "PADDLE COUNTER L", "15 lines"],
    ["pcr", 190, 380, 140, 40, "PADDLE COUNTER R", "15 lines"],
    ["move", 600, 110, 130, 40, "MOVE", "1 line"],
    ["a2a", 600, 180, 130, 40, "A2A", "top/bottom"],
    ["zone", 600, 240, 130, 40, "HIT ZONE", "+ adder B4"],
    ["dir", 600, 300, 130, 40, "H3B", "direction"],
    ["f1", 600, 380, 130, 40, "F1 HITS", "0"],
    ["scc", 780, 20, 150, 40, "SCORE COUNTERS", ""],
    ["dec", 780, 80, 150, 34, "7448 DECODER", ""],
    ["serve", 780, 380, 150, 40, "555 F4 SERVE", "1.7 s"],
    ["tv", 900, 212, 64, 40, "TV", "video"]
  ];
  var GATES = [["gmiss", "and", 400, 20, "MISS"], ["gball", "and", 400, 100, "BALL"], ["gedge", "and", 400, 180, "EDGE"],
    ["ghit1", "and", 470, 300, "HIT1"], ["ghit2", "and", 470, 380, "HIT2"], ["gvid", "or", 820, 200, "VIDEO"]];
  var WIRES = [
    ["w1", "clk", [[75, 60], [75, 90]]],
    ["w2", "hres", [[75, 136], [75, 170]]],
    ["w3", "hcnt", [[130, 105], [160, 105], [160, 40], [190, 40]]],
    ["w4", "hcnt", [[160, 105], [190, 105]]],
    ["w5", "hcnt", [[160, 105], [160, 257], [190, 257]]],
    ["w6", "vcnt", [[130, 180], [170, 180], [170, 52], [190, 52]]],
    ["w7", "vcnt", [[170, 180], [170, 195], [190, 195]]],
    ["w8", "trig", [[130, 205], [150, 205], [150, 290], [75, 290], [75, 300]]],
    ["w9", "trig", [[150, 290], [150, 370], [75, 370], [75, 380]]],
    ["w10", "runL", [[130, 320], [190, 320]]],
    ["w11", "runR", [[130, 400], [190, 400]]],
    ["w12", "hvid", [[330, 110], [400, 110]]],
    ["w13", "hvid", [[345, 110], [345, 30], [400, 30]]],
    ["w14", "hblank", [[330, 50], [400, 50]]],
    ["w15", "vblank", [[330, 56], [380, 56], [380, 210], [400, 210]]],
    ["w16", "vvid", [[330, 193], [360, 193], [360, 130], [400, 130]]],
    ["w17", "vvid", [[360, 190], [400, 190]]],
    ["w18", "ball", [[442, 120], [455, 120], [455, 390], [470, 390]]],
    ["w19", "ball", [[455, 310], [470, 310]]],
    ["w20", "padL", [[330, 330], [470, 330]]],
    ["w21", "padR", [[330, 410], [470, 410]]],
    ["w22", "hit1", [[512, 320], [600, 320]], "hit", 556, 320],
    ["w23", "hit2", [[512, 400], [545, 400], [545, 332], [600, 332]], "hit", 572, 332],
    ["w24", "hit", [[545, 400], [600, 400]]],
    ["w25", "hit", [[530, 320], [530, 262], [600, 262]]],
    ["w26", "pads", [[330, 305], [350, 305], [350, 282], [585, 282], [585, 250], [600, 250]], "angle", 565, 282],
    ["w27", "pads", [[330, 385], [350, 385], [350, 305]]],
    ["w28", "a2a", [[665, 220], [665, 240]]],
    ["w29", "zone", [[600, 270], [565, 270], [565, 228], [262, 228], [262, 216]], null, 0, 0, "fb"],
    ["w30", "wall", [[442, 200], [600, 200]], "wall", 520, 200],
    ["w31", "move", [[600, 130], [560, 130], [560, 80], [262, 80], [262, 90]], null, 0, 0, "fb"],
    ["w32", "dirw", [[730, 320], [765, 320], [765, 70], [300, 70], [300, 90]], null, 0, 0, "fb"],
    ["w33", "speed", [[730, 400], [750, 400], [750, 140], [730, 140]], "speed", 750, 270],
    ["w34", "miss", [[442, 40], [780, 40]]],
    ["w35", "miss", [[775, 40], [775, 395], [780, 395]]],
    ["w36", "scc", [[855, 60], [855, 80]]],
    ["w37", "score", [[855, 114], [855, 170], [812, 170], [812, 244], [822, 244]]],
    ["w38", "ball", [[455, 120], [455, 92], [795, 92], [795, 208], [822, 208]]],
    ["w39", "net", [[330, 257], [372, 257], [372, 430], [785, 430], [785, 220], [822, 220]], "net", 600, 430],
    ["w40", "pads", [[340, 330], [340, 445], [800, 445], [800, 232], [822, 232]]],
    ["w41", "sync", [[330, 30], [345, 30], [345, 8], [972, 8], [972, 275], [810, 275], [810, 256], [822, 256]]],
    ["w42", "video", [[874, 232], [900, 232]]]
  ];
  var LABELS = [[80, 157, "hreset"], [80, 286, "256V"], [334, 104, "HVID"], [334, 187, "VVID"], [334, 46, "HBLANK"],
    [384, 74, "VBLANK"], [395, 274, "paddle line (top 3 bits)"], [612, 96, "lines with MOVE"],
    [816, 166, "1.2K, dimmer"], [690, 66, "direction"], [420, 224, "reload N"], [600, 366, "hit"], [878, 286, "sync"]];
  function el(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function buildSchem() {
    var host = document.getElementById("pg-schem");
    if (!host) return;
    SV = el("svg", { viewBox: "0 0 980 460", role: "img", "aria-label": "Circuit diagram of the simulated Pong. Wires light up when their signal is on; the scissors cut a wire." }, host);
    WIRES.forEach(function (w) {
      var pts = w[2].map(function (p) { return p[0] + "," + p[1]; }).join(" ");
      WEL[w[0]] = el("polyline", { points: pts, "class": "w" + (w[6] ? " " + w[6] : "") }, SV);
    });
    BOXES.forEach(function (b) {
      el("rect", { x: b[1], y: b[2], width: b[3], height: b[4], rx: 5, "class": "blk" }, SV);
      var t1 = el("text", { x: b[1] + b[3] / 2, y: b[2] + (b[6] !== "" ? b[4] / 2 - 3 : b[4] / 2 + 4), "text-anchor": "middle" }, SV); t1.textContent = b[5];
      if (b[6] !== "") { var t2 = el("text", { x: b[1] + b[3] / 2, y: b[2] + b[4] / 2 + 11, "text-anchor": "middle", "class": "t2" }, SV); t2.textContent = b[6]; TXT[b[0]] = t2; }
      else TXT[b[0]] = t1;
    });
    GATES.forEach(function (g) {
      var x = g[2], y = g[3], d;
      if (g[1] === "and") d = "M" + x + " " + y + " h22 a20 20 0 0 1 0 40 h-22 z";
      else d = "M" + x + " " + y + " q16 32 0 64 q40 0 54 -32 q-14 -32 -54 -32 z";
      GEL[g[0]] = el("path", { d: d, "class": "gate" }, SV);
      var t = el("text", { x: x + 20, y: y - 4, "text-anchor": "middle" }, SV); t.textContent = g[4] + (g[1] === "and" ? " (AND)" : " (OR)");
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
    var live = mode !== "full";
    var sig = live ? {
      clk: 1, hres: hc === 0, hcnt: 1, vcnt: hc === 0, trig: vc === 256, runL: !outL, runR: !outR,
      hvid: hvid, vvid: vvid, hblank: hc < X0, vblank: vc < Y0, ball: ball, padL: padL, padR: padR,
      hit1: ball && padL, hit2: ball && padR, hit: ball && (padL || padR), pads: padL || padR,
      a2a: a2a, zone: 1, wall: vc === 16 && vvid, move: vc < moveLines, dirw: 1, speed: moveLines > 1,
      miss: hvid && hc < X0, scc: 1, score: score, net: net, sync: (hc >= 32 && hc < 64) || (vc >= 4 && vc < 8), video: vidLevel === 3
    } : {
      clk: 1, hres: 1, hcnt: 1, vcnt: 1, trig: 1, runL: 1, runR: 1, hvid: 1, vvid: 1, hblank: 1, vblank: 1,
      ball: !serving(), padL: !attract, padR: !attract, pads: !attract, hit1: ev.hit1 > 0, hit2: ev.hit2 > 0,
      hit: ev.hit1 > 0 || ev.hit2 > 0, a2a: a2a, zone: 1, wall: ev.wall > 0, move: 1, dirw: 1, speed: moveLines > 1,
      miss: ev.miss > 0, scc: 1, score: 1, net: wires.net, sync: 1, video: 1
    };
    var EVENT = { hit1: 1, hit2: 1, hit: 1, wall: 1, miss: 1 };
    WIRES.forEach(function (w) {
      var cut = w[3] && !wires[w[3]], e = WEL[w[0]], act = !cut && !!sig[w[1]], bright = act && (live || EVENT[w[1]]);
      e.classList.toggle("cut", !!cut);
      e.classList.toggle("on", !!bright);
      e.classList.toggle("mid", act && !bright);
      if (SCT[w[0]]) SCT[w[0]].textContent = cut ? "✕" : "✂";
    });
    GEL.gball.classList.toggle("on", live && !!ball);
    GEL.gmiss.classList.toggle("on", !!sig.miss && (live || ev.miss > 0));
    GEL.gedge.classList.toggle("on", live ? !!sig.wall : ev.wall > 0);
    GEL.ghit1.classList.toggle("on", live ? !!sig.hit1 : ev.hit1 > 0);
    GEL.ghit2.classList.toggle("on", live ? !!sig.hit2 : ev.hit2 > 0);
    GEL.gvid.classList.toggle("on", live && vidLevel >= 2);
    TXT.hcnt.textContent = live ? "count " + hc : "0–454";
    TXT.vcnt.textContent = live ? "line " + vc : "0–261";
    TXT.hball.textContent = (live ? hb : latch.hb) + ", reload " + (vc < moveLines ? (dirR ? 137 : 139) : 138);
    TXT.vball.textContent = (live ? vb : latch.vb) + ", reload " + vReload();
    TXT.move.textContent = moveLines + (moveLines > 1 ? " lines" : " line") + " a field";
    TXT.a2a.textContent = a2a ? "Q = 1 (inverts)" : "Q = 0";
    TXT.zone.textContent = "zone " + (attract ? 0 : zone) + " → N = " + vReload();
    TXT.dir.textContent = dirR ? "→ right" : "← left";
    TXT.f1.textContent = String(hits);
    TXT.scc.textContent = "L " + sL + "  ·  R " + sR;
    TXT.serve.textContent = serving() ? "serving" : (attract ? "attract mode" : "1.7 s");
    TXT.t555l.textContent = outL ? "timing" : "done";
    TXT.t555r.textContent = outR ? "timing" : "done";
  }

  var RATE = { full: 7159.09, slow: 119.3, crawl: 1.5 }, last = 0, acc = 0;
  function frame(t) {
    var dt = last ? Math.min(100, t - last) : 16; last = t;
    if (!paused && visible) {
      acc += dt * RATE[mode];
      var n = Math.floor(acc); acc -= n;
      if (n > 2 * HT * VT) n = 2 * HT * VT;
      for (var i = 0; i < n; i++) clock();
      render();
    }
    requestAnimationFrame(frame);
  }
  function render() { draw(); updatePanel(); updateSchem(); }
  function stepN(n) { paused = true; pb.textContent = "Resume"; for (var i = 0; i < n; i++) clock(); render(); }

  function potFromEvent(e) {
    var r = cv.getBoundingClientRect(), y = (e.clientY - r.top) / r.height * H + Y0;
    var pot = Math.max(0, Math.min(1, (y - 7 + 6 - DMIN) / (DMAX - DMIN)));
    if ((e.clientX - r.left) < r.width / 2) { potL = pot; autoL = false; } else if (!cpuR) { potR = pot; }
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
  document.getElementById("pg-coin").addEventListener("click", function () { insertCoin(); });
  var pb = document.getElementById("pg-pause");
  pb.addEventListener("click", function () { paused = !paused; pb.textContent = paused ? "Resume" : "Pause"; });
  document.getElementById("pg-step1").addEventListener("click", function () { stepN(1); });
  document.getElementById("pg-stepl").addEventListener("click", function () { stepN(HT); });
  document.getElementById("pg-speed").addEventListener("change", function (e) { mode = e.target.value; if (mode === "full") lum.fill(0); });
  document.getElementById("pg-win").addEventListener("change", function (e) { winAt = +e.target.value; });
  document.getElementById("pg-bug").addEventListener("change", function (e) { bug = e.target.checked; });
  document.getElementById("pg-cpu").addEventListener("change", function (e) { cpuR = e.target.checked; });
  document.getElementById("pg-sound").addEventListener("change", function (e) { soundOn = e.target.checked; if (soundOn) startAudio(); sound(); });
  root.querySelectorAll("input[data-wire]").forEach(function (cb) { cb.addEventListener("change", function () { wires[cb.getAttribute("data-wire")] = cb.checked; }); });
  if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(root);
  buildSchem();
  insertCoin();
  requestAnimationFrame(frame);
})();
</script>
