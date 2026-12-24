/* The five car scenes on /art/ (renault-kadjar, dacia-sandero, opel-astra, ford-focus,
   toyota-corolla-cross). tools/art_cars.py draws each car and writes it into the page as
   `var CAR = {...}`; this file unpacks it, puts the car into the state asked for (front door,
   mirrors, wheels, lamps, how far it has rolled) and answers where the car, its shadow, its
   reflection and the light of its lamps fall in the W x H buffer. */
(function () {
  "use strict";
  var CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";

  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function palette(s) {
    var p = [];
    for (var i = 0; i < s.length; i += 2) p.push(parseInt(s.substr(i, 2), 16));
    return p;
  }
  /* one patch: 0 leave the pixel as it is, 1 clear it, 2.. a colour of the part's palette; ~nx repeats x n times */
  function unpack(s, n) {
    var out = new Uint8Array(n), o = 0;
    for (var i = 0; i < s.length; i++) {
      var c = s.charAt(i), k = 1;
      if (c === "~") { k = CH.indexOf(s.charAt(i + 1)); c = s.charAt(i + 2); i += 2; }
      for (var v = CH.indexOf(c); k > 0; k--) out[o++] = v;
    }
    return out;
  }

  window.ArtCar = function (car, W, H) {
    var w = car.w, h = car.h, X = car.x, Y = car.y, G = car.ground;
    var E = car.ext || [0, 0, 0, 0], bw = w + E[0] + E[2], bh = h + E[1] + E[3];
    var on = new Uint8Array(W * H), rgb = new Float32Array(W * H * 3);
    /* the drawing of the moment, in a box that also holds the open door */
    var base = new Float32Array(bw * bh * 3), has = new Uint8Array(bw * bh);
    var now = new Float32Array(bw * bh * 3), solidNow = new Uint8Array(bw * bh);
    var pal = palette(car.pal), i, k;
    for (i = 0; i < w * h; i++) {
      var c = CH.indexOf(car.px.charAt(i)) - 1;
      if (c < 0) continue;
      var b = (Math.floor(i / w) + E[1]) * bw + i % w + E[0];
      has[b] = 1;
      for (k = 0; k < 3; k++) base[b * 3 + k] = pal[c * 3 + k];
    }
    var parts = car.parts || {};
    Object.keys(parts).forEach(function (n) {
      var q = parts[n];
      q.rgb = palette(q.pal);
      q.cells = q.f.map(function (s) { return unpack(s, q.w * q.h); });
    });
    /* pixels of the tyres: they stay on the ground while the body moves on its springs */
    var tyre = new Uint8Array(bw * bh);
    (car.hubs || []).forEach(function (q) {
      for (var y = 0; y < bh; y++) for (var x = 0; x < bw; x++) {
        var dx = (x + 0.5 - E[0] - q[0]) / q[2], dy = (y + 0.5 - E[1] - q[1]) / q[3];
        if (dx * dx + dy * dy < 1.02 || (dy > 0 && Math.abs(dx) < 1 && y - E[1] > ground(x - E[0]) - 4)) tyre[y * bw + x] = 1;
      }
    });

    /* the line where the tyres stand, per column of the car */
    function ground(u) {
      var n = G.length;
      if (u <= G[0][0]) return G[0][1];
      for (var g = 1; g < n; g++) if (u <= G[g][0]) return G[g - 1][1] + (G[g][1] - G[g - 1][1]) * (u - G[g - 1][0]) / (G[g][0] - G[g - 1][0]);
      return G[n - 1][1];
    }
    function cellAt(u, v) {
      u = Math.round(u) + E[0]; v = Math.round(v) + E[1];
      return u >= 0 && v >= 0 && u < bw && v < bh && solidNow[v * bw + u] ? v * bw + u : -1;
    }

    /* the indicator in the mirror housing cannot be seen while the mirror is folded */
    var folded = false;
    function inFolded(u, v) {
      var m = parts.mirror;
      return folded && u >= m.x - E[0] - 2 && u < m.x - E[0] + m.w + 2 && v >= m.y - E[1] - 2 && v < m.y - E[1] + m.h + 2;
    }

    function lay(name, frame, a) {
      var q = parts[name];
      if (!q || frame < 0 || a <= 0.02) return;
      var cells = q.cells[Math.min(frame, q.cells.length - 1)], cl = q.rgb;
      for (var j = 0; j < cells.length; j++) {
        var v = cells[j];
        if (!v || (name === "turn" && inFolded(q.x + j % q.w - E[0], q.y + ((j / q.w) | 0) - E[1]))) continue;
        var o = (q.y + ((j / q.w) | 0)) * bw + q.x + j % q.w, p = o * 3, s = (v - 2) * 3;
        if (v === 1) { if (a > 0.5) solidNow[o] = 0; continue; }
        if (a >= 1 || !solidNow[o]) { if (a > 0.5) { solidNow[o] = 1; now[p] = cl[s]; now[p + 1] = cl[s + 1]; now[p + 2] = cl[s + 2]; } continue; }
        now[p] += (cl[s] - now[p]) * a; now[p + 1] += (cl[s + 1] - now[p + 1]) * a; now[p + 2] += (cl[s + 2] - now[p + 2]) * a;
      }
    }

    /* the body one pixel lower (or higher) on its springs: nose, tail or both */
    var hold = new Float32Array(bw * bh * 3), holdOn = new Uint8Array(bw * bh);
    function lean(nose, tail) {
      if (!nose && !tail) return;
      hold.set(now); holdOn.set(solidNow);
      var left = car.hubs[0][0] < car.hubs[1][0], mid = (car.split || (car.hubs[0][0] + car.hubs[1][0]) / 2) + E[0];
      for (var x = 0; x < bw; x++) {
        var d = (x < mid) === left ? nose : tail;
        if (!d) continue;
        for (var y = 0; y < bh; y++) {
          var o = y * bw + x, v = y - d, s = v * bw + x;
          if (tyre[o]) continue;
          if (v < 0 || v >= bh) { solidNow[o] = 0; continue; }
          if (tyre[s]) continue;
          solidNow[o] = holdOn[s];
          now[o * 3] = hold[s * 3]; now[o * 3 + 1] = hold[s * 3 + 1]; now[o * 3 + 2] = hold[s * 3 + 2];
        }
      }
    }

    var V = car.view, IG = null, door = null, key = "";
    if (V) {
      /* the ground plane seen by the car's own camera, inverted: buffer pixel -> metres ahead and to the side */
      var a0 = V[0], a1 = V[1], a2 = V[3], a3 = V[4], a4 = V[5], a5 = V[7], a6 = V[8], a7 = V[9], a8 = V[11];
      IG = [a4 * a8 - a5 * a7, a2 * a7 - a1 * a8, a1 * a5 - a2 * a4,
        a5 * a6 - a3 * a8, a0 * a8 - a2 * a6, a2 * a3 - a0 * a5,
        a3 * a7 - a4 * a6, a1 * a6 - a0 * a7, a0 * a4 - a1 * a3];
    }

    var self = {
      on: on, rgb: rgb, dx: 0, dy: 0,
      /* s: { door 0..1, mirror 0 open..1 folded, steer degrees, roll metres, nose, tail (pixels down), cabin, head, turn, ... 0..1 } */
      set: function (s) {
        var nd = parts.door ? parts.door.cells.length : 0, nr = parts.front ? parts.front.cells.length : 0;
        var fd = Math.round((s.door || 0) * nd) - 1, fm = parts.mirror ? Math.round((s.mirror || 0) * parts.mirror.cells.length) - 1 : -1;
        var fr = car.roll ? Math.round((s.roll || 0) / car.roll * nr) : 0;
        var st = -1, best = 2.5;
        if (car.angles) for (var a = 0; a < car.angles.length; a++) { var e = Math.abs(car.angles[a] - (s.steer || 0)); if (e < Math.min(best, Math.abs(s.steer || 0))) { best = e; st = a; } }
        var lit = Object.keys(parts).filter(function (n) { return !/^(front|rear|steer|mirror|door)$/.test(n); });
        var kk = [fd, fm, fr, st, s.nose | 0, s.tail | 0].concat(lit.map(function (n) { return Math.round((s[n] || 0) * 50); })).join();
        if (kk === key) return false;
        key = kk;
        folded = fm >= 0;
        now.set(base); solidNow.set(has);
        if (fr > 0) { lay("front", fr - 1, 1); lay("rear", fr - 1, 1); }
        if (st >= 0) lay("steer", st, 1);
        lay("mirror", fm, 1);
        if (s.cabin > 0) lay("cabin", 0, s.cabin);
        lit.forEach(function (n) { if (n !== "cabin" && s[n] > 0) lay(n, 0, s[n]); });
        lay("door", fd, 1);
        lean(s.nose | 0, s.tail | 0);
        door = fd >= 0 ? car.doors[fd] : null;
        /* rolling: whole pixels, sideways first, the drop following the slope of the ground line */
        var m = fr > 0 ? fr / nr * car.roll : 0;
        self.dx = Math.round(car.step ? car.step[0] * m : 0); self.dy = Math.round(car.step ? car.step[1] * m : 0);
        X = car.x + self.dx; Y = car.y + self.dy;
        on.fill(0);
        for (var y = 0; y < bh; y++) {
          var py = Y - E[1] + y;
          if (py < 0 || py >= H) continue;
          for (var x = 0; x < bw; x++) {
            var px = X - E[0] + x, o = y * bw + x;
            if (!solidNow[o] || px < 0 || px >= W) continue;
            var q = py * W + px;
            on[q] = 1; q *= 3; o *= 3;
            rgb[q] = now[o]; rgb[q + 1] = now[o + 1]; rgb[q + 2] = now[o + 2];
          }
        }
        return true;
      },
      /* how much light is left on the ground at a pixel: dark under the sills, soft beside them */
      shade: function (x, y, soft) {
        var u = x - X, d = y - Y - ground(u), end = Math.min(1, (u - w * 0.02) / 8, (w * 0.98 - u) / 8);
        var s = end <= 0 ? 1 : 1 - end * (d < 0 ? 0.8 * Math.exp(Math.min(0, d + 9) / 3) : 0.74 * Math.exp(-d / (soft || 2.6)));
        if (door && u > Math.min(door[0], door[2]) - 3 && u < Math.max(door[0], door[2]) + 3) {
          var q = clamp((u - door[0]) / (door[2] - door[0]), 0, 1), e = Math.abs(y - Y - door[1] - (door[3] - door[1]) * q);
          s *= 1 - 0.5 * Math.exp(-e * e / 14) * clamp((Math.max(door[0], door[2]) + 3 - u) / 9, 0, 1) * clamp((u - Math.min(door[0], door[2]) + 3) / 9, 0, 1);
        }
        return s;
      },
      /* the car's colour mirrored in the ground at a pixel, or null */
      mirror: function (x, y) {
        var u = x - X, g = ground(u), v = 2 * g - (y - Y), q = -1;
        if (door && (u - door[0]) * (u - door[2]) < 0) {
          var gd = door[1] + (door[3] - door[1]) * (u - door[0]) / (door[2] - door[0]);
          if (gd > g) { if (y - Y < gd) return null; v = 2 * gd - (y - Y); }
        }
        if (y - Y < g || (q = cellAt(u, v)) < 0) return null;
        q *= 3;
        return [now[q], now[q + 1], now[q + 2]];
      },
      /* a long shadow: is the pixel inside the outline laid on the ground, leaning by lean and stretched by len */
      cast: function (x, y, lean, len) {
        var u = x - X, d = y - Y - ground(u);
        if (d < 0) return false;
        var uu = u - d * lean;
        return cellAt(uu, ground(uu) - (y - Y - ground(uu)) / len) >= 0;
      },
      /* metres ahead of the front axle and to the side, for a pixel of the ground (null above the horizon) */
      metres: function (x, y) {
        var u = x + 0.5 - X, v = y + 0.5 - Y, z = IG[6] * u + IG[7] * v + IG[8], gx = (IG[0] * u + IG[1] * v + IG[2]) / z, gy = (IG[3] * u + IG[4] * v + IG[5]) / z;
        return a6 * gx + a7 * gy + a8 > 0 ? [gx, gy] : null;
      },
      /* a point of the car (metres ahead, to the side, up) -> buffer pixel */
      point: function (x, y, z) {
        var q = V[8] * x + V[9] * y + V[10] * z + V[11];
        return [X + (V[0] * x + V[1] * y + V[2] * z + V[3]) / q, Y + (V[4] * x + V[5] * y + V[6] * z + V[7]) / q];
      },
      /* light of the two dipped headlamps on the ground at a pixel, 0..1 */
      beam: function (x, y) {
        var g = self.metres(x, y), s = 0;
        if (!g) return 0;
        for (var k = -1; k <= 1; k += 2) {
          var dx = g[0] - 0.8, dy = g[1] - k * 0.62;
          if (dx < 0.05) continue;
          var r = Math.sqrt(dx * dx + dy * dy), a = dy / dx;
          s += 1 / (1 + a * a * a * a * 1.6) * clamp((dx - 0.05) / 1.1, 0, 1) / (1 + r * r * 0.05);
        }
        return s * 0.6;
      },
      /* the paler light that the lamps scatter on the ground round the nose, 0..1 */
      wash: function (x, y) {
        var g = self.metres(x, y);
        if (!g) return 0;
        var a = clamp((g[0] + 1.6) / 2.8, 0, 1), dx = g[0] - 0.8, r = dx * dx + g[1] * g[1];
        return a * a * (3 - 2 * a) / (1 + r * 0.12);
      },
      /* a soft additive glow round every lamp of one kind; buf holds n numbers a pixel, white is `full` */
      glow: function (buf, n, full, kind, col, a, size) {
        if (!car.lamps || !car.lamps[kind] || a <= 0.01) return;
        car.lamps[kind].forEach(function (q) {
          if (kind === "turn" && inFolded(q[0], q[1])) return;
          var cx = X + q[0], cy = Y + q[1], r = q[2] * (size || 1), e = a * full / 255;
          for (var y = Math.max(0, Math.floor(cy - r)); y <= Math.min(H - 1, cy + r); y++) for (var x = Math.max(0, Math.floor(cx - r)); x <= Math.min(W - 1, cx + r); x++) {
            var dx = (x + 0.5 - cx) / r, dy = (y + 0.5 - cy) / r, f = 1 - dx * dx - dy * dy;
            if (f <= 0) continue;
            f = f * f * f * e;
            var o = (y * W + x) * n;
            buf[o] += col[0] * f; buf[o + 1] += col[1] * f; buf[o + 2] += col[2] * f;
          }
        });
      }
    };
    self.set({});
    return self;
  };

  /* A story: every track is [second, value, second, value, ...]; between two seconds the value eases over.
     blink: seconds at which the indicators light up (0.38 s each). */
  ArtCar.track = function (a, t) {
    if (!a) return 0;
    if (t <= a[0]) return a[1];
    for (var i = 2; i < a.length; i += 2) if (t < a[i]) {
      var k = (t - a[i - 2]) / (a[i] - a[i - 2]);
      return a[i - 1] + (a[i + 1] - a[i - 1]) * k * k * (3 - 2 * k);
    }
    return a[a.length - 1];
  };
  ArtCar.state = function (story, t) {
    var s = {};
    Object.keys(story).forEach(function (n) { if (n !== "blink" && n !== "cues") s[n] = ArtCar.track(story[n], t); });
    s.nose = Math.round(s.nose || 0); s.tail = Math.round(s.tail || 0);
    s.turn = 0;
    (story.blink || []).forEach(function (b) { var d = t - b; if (d >= 0 && d < 0.5) s.turn = d < 0.06 ? 0.5 : (d < 0.38 ? 1 : 1 - (d - 0.38) / 0.12); });
    return s;
  };

  /* Sounds of the car, tied to the second on the scene's clock: call the returned function with every frame's t. */
  ArtCar.sounds = function (ctx, out, story) {
    var len = ctx.sampleRate, buf = ctx.createBuffer(1, len, len), ch = buf.getChannelData(0), last = -1, engine = null;
    for (var i = 0; i < len; i++) ch[i] = Math.random() * 2 - 1;
    function noise(at, dur, type, f, q, v) {
      var s = ctx.createBufferSource(), b = ctx.createBiquadFilter(), g = ctx.createGain();
      s.buffer = buf; b.type = type; b.frequency.value = f; b.Q.value = q;
      g.gain.setValueAtTime(0.0001, at); g.gain.exponentialRampToValueAtTime(v, at + 0.008); g.gain.exponentialRampToValueAtTime(0.0001, at + dur);
      s.connect(b); b.connect(g); g.connect(out); s.start(at); s.stop(at + dur + 0.02);
    }
    function tone(at, dur, type, f0, f1, v) {
      var o = ctx.createOscillator(), g = ctx.createGain();
      o.type = type; o.frequency.setValueAtTime(f0, at); o.frequency.exponentialRampToValueAtTime(f1, at + dur);
      g.gain.setValueAtTime(0.0001, at); g.gain.exponentialRampToValueAtTime(v, at + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, at + dur);
      o.connect(g); g.connect(out); o.start(at); o.stop(at + dur + 0.02);
    }
    var play = {
      lock: function (n) { noise(n, 0.05, "bandpass", 1500, 1.2, 0.16); tone(n, 0.07, "triangle", 190, 90, 0.12); },
      mirror: function (n) { tone(n, 1, "sawtooth", 150, 138, 0.014); noise(n + 1, 0.03, "bandpass", 1900, 2, 0.05); },
      open: function (n) { noise(n, 0.05, "bandpass", 900, 1, 0.16); tone(n + 0.03, 0.09, "triangle", 130, 80, 0.08); },
      shut: function (n) { tone(n, 0.2, "sine", 92, 44, 0.4); noise(n, 0.11, "lowpass", 480, 0.7, 0.32); noise(n + 0.02, 0.04, "bandpass", 1700, 1.4, 0.07); },
      tick: function (n) { noise(n, 0.015, "bandpass", 2400, 3, 0.05); noise(n + 0.38, 0.012, "bandpass", 1800, 3, 0.035); },
      wiper: function (n) { noise(n, 0.7, "bandpass", 620, 1.5, 0.025); },
      start: function (n) {
        for (var k = 0; k < 6; k++) noise(n + k * 0.11, 0.09, "bandpass", 420, 1.4, 0.08);
        if (engine) return;
        var o = ctx.createOscillator(), o2 = ctx.createOscillator(), f = ctx.createBiquadFilter(), g = ctx.createGain();
        o.type = "sawtooth"; o2.type = "triangle"; o.frequency.setValueAtTime(42, n + 0.6); o2.frequency.value = 27;
        o.frequency.linearRampToValueAtTime(29, n + 1.6);
        f.type = "lowpass"; f.frequency.value = 170; g.gain.setValueAtTime(0.0001, n); g.gain.setTargetAtTime(0.09, n + 0.6, 0.1);
        o.connect(f); o2.connect(f); f.connect(g); g.connect(out); o.start(n + 0.5); o2.start(n + 0.5);
        engine = { o: [o, o2], g: g };
      },
      stop: function (n) {
        if (!engine) return;
        engine.g.gain.cancelScheduledValues(n); engine.g.gain.setTargetAtTime(0.0001, n, 0.12);
        engine.o.forEach(function (o) { o.stop(n + 0.9); }); engine = null;
      }
    };
    var cues = [];
    (story.cues || []).forEach(function (q) { cues.push([q[0], q[1]]); });
    (story.blink || []).forEach(function (b) { cues.push([b, "tick"]); });
    return function (t) {
      var d = t - last;
      if (last >= 0 && d > 0 && d < 0.4) cues.forEach(function (q) { if (q[0] > last && q[0] <= t) play[q[1]](ctx.currentTime + 0.01); });
      else if (engine && d !== 0) play.stop(ctx.currentTime);
      last = t;
    };
  };
})();
