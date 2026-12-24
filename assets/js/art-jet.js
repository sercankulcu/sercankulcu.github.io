/* The ten aircraft scenes on /art/ (f-4-phantom, f-5-freedom-fighter, f-14-tomcat, f-15-eagle,
   f-16-fighting-falcon, f-18-hornet, f-22-raptor, f-35-lightning, f-104-starfighter, f-117-nighthawk).
   tools/art_jets.py draws each aircraft and writes it into the page as `var JET = {...}`.
   This file flies it: the page paints a square map (heights, colours, water) whose edges meet, and the
   camera crosses a whole number of maps in 48 seconds, so the flight closes on itself. */
(function () {
  "use strict";
  var A = window.ArtKit;
  var CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
  var W = 320, H = 180, FPS = 30, DURATION = 48, FRAMES = FPS * DURATION, TAU = Math.PI * 2;
  var N = 1024, MASK = N - 1;

  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function sstep(a, b, v) { var x = clamp((v - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }
  function mix(a, b, k) { return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; }
  function hash(a, b, s) {
    var h = Math.imul(a | 0, 374761393) ^ Math.imul(b | 0, 668265263) ^ Math.imul((s | 0) + 11, 1274126177);
    h = Math.imul(h ^ (h >>> 13), 1103515245); h ^= h >>> 16;
    return (h >>> 0) / 4294967296;
  }

  /* smooth noise on a size x size square with g cells a side; the edges meet */
  function layer(size, g, seed, out, gain, ridge) {
    var x, y, k = size / g, U = new Float32Array(size), I = new Int32Array(size), J = new Int32Array(size);
    for (x = 0; x < size; x++) { var f = x / k, i = Math.floor(f), u = f - i; I[x] = i % g; J[x] = (i + 1) % g; U[x] = u * u * u * (u * (u * 6 - 15) + 10); }
    var T = new Float32Array(g * g);
    for (y = 0; y < g; y++) for (x = 0; x < g; x++) T[y * g + x] = hash(x, y, seed);
    for (y = 0; y < size; y++) {
      var a = I[y] * g, b = J[y] * g, v = U[y];
      for (x = 0; x < size; x++) {
        var p = T[a + I[x]], q = T[a + J[x]], r = T[b + I[x]], s = T[b + J[x]];
        p += (q - p) * U[x]; r += (s - r) * U[x];
        var n = p + (r - p) * v;
        if (ridge === 2) n = Math.abs(n * 2 - 1);
        else if (ridge) { n = 1 - Math.abs(n * 2 - 1); n *= n; }
        out[y * size + x] += n * gain;
      }
    }
  }
  /* layers of noise from g cells a side upwards, 0 to 1; ridge: true for mountain crests, 2 for billows */
  function fbm(seed, g, octaves, fall, ridge, size) {
    size = size || N;
    var out = new Float32Array(size * size), gain = 1, sum = 0;
    for (var o = 0; o < octaves; o++) { layer(size, g, seed + o * 17, out, gain, ridge); sum += gain; gain *= fall || 0.5; g *= 2; }
    for (var i = 0; i < out.length; i++) out[i] /= sum;
    return out;
  }

  /* o: { prefix, app, jet, pal, sky: { top, low, glow, sun: [x, y], disc, stars, moon, bands }, horizon, alt, foc,
          haze: [r, g, b], far, light: [x, y, z], sun: [r, g, b], ambient: [r, g, b], move: [across, back],
          land: function (map), sea, glint, cloud: { h, map, light, shade }, burn, smoke, tips, lamps, rain, bloom, sound } */
  window.ArtJet = function (o) {
    var JET = o.jet, HZ = o.horizon, FOC = o.foc || 260, ALT = o.alt, FAR = o.far;
    var PALETTE = o.pal ? o.pal.map(A.hex) : null, LUT = PALETTE ? A.lut(PALETTE) : null;
    var FILM = A.film(W, H), px = FILM.px, F = new Float32Array(W * H * 3);

    /* ---------- the map, then the same map at half, quarter and eighth size for the distance ---------- */
    var map = { n: N, h: new Float32Array(N * N), r: new Float32Array(N * N), g: new Float32Array(N * N), b: new Float32Array(N * N), water: new Uint8Array(N * N), lamp: new Float32Array(N * N) };
    o.land(map, { fbm: fbm, hash: hash, mix: mix, sstep: sstep, clamp: clamp });
    (function light() {
      var L = o.light, l = Math.sqrt(L[0] * L[0] + L[1] * L[1] + L[2] * L[2]), lx = L[0] / l, ly = L[1] / l, lz = L[2] / l;
      var sh = new Float32Array(N * N).fill(1), h = map.h, flat = Math.sqrt(lx * lx + lz * lz), sx = lx / flat, sz = lz / flat, up = ly / flat;
      if (o.relief !== 0) for (var y = 0; y < N; y += 2) for (var x = 0; x < N; x += 2) {
        var i = y * N + x, h0 = h[i] + 0.6, m = 1;
        for (var d = 3; d < 60; d *= 1.32) {
          var q = h[((y + Math.round(sz * d)) & MASK) * N + ((x + Math.round(sx * d)) & MASK)] - h0 - d * up;
          if (q > 0) { m = Math.min(m, 1 - Math.min(1, q / (d * 0.12 + 0.4))); if (m <= 0) break; }
        }
        sh[i] = sh[i + 1] = sh[i + N] = sh[i + N + 1] = m;
      }
      for (var yy = 0; yy < N; yy++) for (var xx = 0; xx < N; xx++) {
        var k = yy * N + xx;
        if (map.water[k]) continue;
        var gx = h[yy * N + ((xx - 1) & MASK)] - h[yy * N + ((xx + 1) & MASK)], gz = h[((yy - 1) & MASK) * N + xx] - h[((yy + 1) & MASK) * N + xx];
        var nl = Math.sqrt(gx * gx + 4 + gz * gz), dif = Math.max(0, (gx * lx + 2 * ly + gz * lz) / nl) * sh[k], open = 0.7 + 0.6 / nl;
        map.r[k] *= o.ambient[0] * open + o.sun[0] * dif; map.g[k] *= o.ambient[1] * open + o.sun[1] * dif; map.b[k] *= o.ambient[2] * open + o.sun[2] * dif;
      }
    })();
    var MIP = [map];
    for (var lev = 1; lev < 4; lev++) {
      var P = MIP[lev - 1], n2 = P.n >> 1, Q = { n: n2, h: new Float32Array(n2 * n2), r: new Float32Array(n2 * n2), g: new Float32Array(n2 * n2), b: new Float32Array(n2 * n2), water: new Uint8Array(n2 * n2), lamp: new Float32Array(n2 * n2) };
      for (var my = 0; my < n2; my++) for (var mx = 0; mx < n2; mx++) {
        var p0 = my * 2 * P.n + mx * 2, p1 = p0 + 1, p2 = p0 + P.n, p3 = p2 + 1, c = my * n2 + mx;
        Q.h[c] = (P.h[p0] + P.h[p1] + P.h[p2] + P.h[p3]) / 4; Q.r[c] = (P.r[p0] + P.r[p1] + P.r[p2] + P.r[p3]) / 4;
        Q.g[c] = (P.g[p0] + P.g[p1] + P.g[p2] + P.g[p3]) / 4; Q.b[c] = (P.b[p0] + P.b[p1] + P.b[p2] + P.b[p3]) / 4;
        Q.water[c] = P.water[p0]; Q.lamp[c] = Math.max(P.lamp[p0], P.lamp[p1], P.lamp[p2], P.lamp[p3]) * 0.75;
      }
      MIP.push(Q);
    }

    /* ---------- sky ---------- */
    var S = o.sky, SKY = new Float32Array(W * H * 3), SUNX = S.sun ? S.sun[0] : -999, SUNY = S.sun ? S.sun[1] : -999;
    var streak = fbm(o.seed || 5, 4, 5, 0.55, false, 256);
    function skyAt(x, up) {
      var k = Math.pow(clamp(up / (HZ + 4), 0, 1), 0.75), c = mix(S.low, S.top, k);
      if (S.glow) { var d = Math.sqrt((x - SUNX) * (x - SUNX) + (up - (HZ - SUNY)) * (up - (HZ - SUNY)) * 3); c = mix(c, S.glow, Math.exp(-d / (S.wide || 90)) * 0.95); }
      if (S.bands) { var b = sstep(0.5, 0.72, streak[((Math.floor(up * 6) & 255) << 8) | (Math.floor(x * 0.55) & 255)]) * S.bands[3] * clamp(up / 8, 0, 1); c = mix(c, S.bands, b); }
      return c;
    }
    for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
      var up = Math.max(0, HZ - y - 0.5), sc = skyAt(x + 0.5, up), so = (y * W + x) * 3;
      if (S.disc) { var rr = Math.sqrt((x + 0.5 - SUNX) * (x + 0.5 - SUNX) + (y + 0.5 - SUNY) * (y + 0.5 - SUNY)); sc = mix(sc, S.disc, clamp(S.r + 0.5 - rr, 0, 1)); }
      if (S.stars && y < HZ - 3 && hash(x, y, 77) > 0.985) sc = mix(sc, [220, 226, 244], hash(x, y, 78) * 0.9);
      SKY[so] = sc[0]; SKY[so + 1] = sc[1]; SKY[so + 2] = sc[2];
    }
    var HAZE = [];
    for (var hx = 0; hx < W; hx++) HAZE.push(o.haze ? mix(o.haze, skyAt(hx + 0.5, 0.5), 0.5) : skyAt(hx + 0.5, 0.5));

    /* ripples on the water: two sheets that slide a whole number of turns */
    var RIP = o.sea ? fbm(91, 32, 3, 0.7, false, 256) : null;
    var CLOUD = null;
    if (o.cloud) {
      var cm = fbm(o.cloud.seed || 33, o.cloud.cells || 6, 6, 0.52, false, 512);
      CLOUD = new Float32Array(512 * 512);
      for (var ci = 0; ci < CLOUD.length; ci++) CLOUD[ci] = sstep(o.cloud.from, o.cloud.to, cm[ci]);
    }

    /* ---------- the ground: columns of the map drawn from near to far ---------- */
    var STEPS = [], tallest = 0;
    for (var ti = 0; ti < N * N; ti++) if (map.h[ti] > tallest) tallest = map.h[ti];
    for (var z = Math.max(12, (ALT - tallest) * FOC / (H - HZ) * 0.98); z < FAR; z *= 1.0066) STEPS.push(z);
    var FOG = STEPS.map(function (z0) { return 1 - Math.exp(-Math.pow(z0 / (FAR * (o.clear || 0.5)), 2)); });
    function ground(t) {
      var camX = o.move[0] * N * t / DURATION, camZ = -o.move[1] * N * t / DURATION;
      var r1 = Math.floor(t * 256 / DURATION * 3), r2 = Math.floor(t * 256 / DURATION * 2);
      for (var x = 0; x < W; x++) {
        var top = H, a = (x + 0.5 - 160) / FOC, hz = HAZE[x];
        for (var s = 0; s < STEPS.length && top > 0; s++) {
          var z = STEPS[s], wx = camX + a * z, wz = camZ + z;
          var lv = z < 340 ? 0 : (z < 700 ? 1 : (z < 1400 ? 2 : 3)), M = MIP[lv], n = M.n, m = n - 1;
          var i = ((Math.floor(wz) >> lv) & m) * n + ((Math.floor(wx) >> lv) & m);
          var y = HZ + (ALT - M.h[i]) * FOC / z;
          if (y >= top) continue;
          var y0 = Math.max(0, Math.ceil(y - 0.5));
          if (y0 >= top) continue;
          var r = M.r[i], g = M.g[i], b = M.b[i], f = FOG[s];
          if (M.water[i]) {
            /* a mirror for the sky, more so at a shallow angle, broken by ripples (quarter steps, so they close with the map) */
            var w1 = RIP[(((Math.floor(wz * 0.5) + r1) & 255) << 8) | (Math.floor(wx * 0.75) & 255)], w2 = RIP[((Math.floor(wz * 0.75) & 255) << 8) | ((Math.floor(wx * 0.5) - r2) & 255)];
            var w = w1 + w2 - 1, gr = z / (z + ALT * 2.6), kk = clamp(gr * 0.72 + w * 0.5, 0.04, 0.9), sk = skyAt(x + 0.5, HZ * (0.3 + 0.6 * (1 - gr)));
            r += (sk[0] - r) * kk; g += (sk[1] - g) * kk; b += (sk[2] - b) * kk;
            if (o.glint) {
              var dx = Math.abs(x + 0.5 - SUNX) / (o.glint.wide * (0.35 + (y0 - HZ) / 90)), gl = Math.exp(-dx * dx) * sstep(o.glint.at || 0.06, 0.34, w + 0.08);
              r += o.glint.c[0] * gl; g += o.glint.c[1] * gl; b += o.glint.c[2] * gl;
            }
          }
          r += (hz[0] - r) * f; g += (hz[1] - g) * f; b += (hz[2] - b) * f;
          if (M.lamp[i] > 0) { var lk = M.lamp[i] * (1 - f * 0.7); r += o.lampc[0] * lk; g += o.lampc[1] * lk; b += o.lampc[2] * lk; }
          for (var yy = y0; yy < top; yy++) { var q = (yy * W + x) * 3; F[q] = r; F[q + 1] = g; F[q + 2] = b; }
          top = y0;
        }
        for (var u = 0; u < top; u++) { var v = (u * W + x) * 3; F[v] = SKY[v]; F[v + 1] = SKY[v + 1]; F[v + 2] = SKY[v + 2]; }
      }
    }

    /* fair-weather clouds between the ground and the aircraft, on their own sheet */
    function clouds(t) {
      var C = o.cloud, dh = ALT - C.h, sc = C.scale || 0.5, turn = 512 / sc;
      var camX = o.move[0] * C.turns * turn * t / DURATION, camZ = -o.move[1] * C.turns * turn * t / DURATION;
      for (var y = Math.ceil(HZ + dh * FOC / FAR); y < H; y++) {
        var z = dh * FOC / (y + 0.5 - HZ), f = 1 - Math.exp(-Math.pow(z / (FAR * 0.55), 2));
        for (var x = 0; x < W; x++) {
          var wx = (camX + (x + 0.5 - 160) / FOC * z) * sc, wz = (camZ + z) * sc;
          var ix = Math.floor(wx), iz = Math.floor(wz), a = CLOUD[((iz & 511) << 9) | (ix & 511)];
          if (a < 0.02) continue;
          var lit = clamp(0.62 + (a - CLOUD[(((iz + C.toward[1]) & 511) << 9) | ((ix + C.toward[0]) & 511)]) * 1.5, 0, 1);
          var hz = HAZE[x], q = (y * W + x) * 3, k = a * C.alpha * (1 - f * 0.5);
          for (var j = 0; j < 3; j++) { var c = C.shade[j] + (C.light[j] - C.shade[j]) * lit; c += (hz[j] - c) * f; F[q + j] += (c - F[q + j]) * k; }
        }
      }
    }

    /* ---------- the aircraft ---------- */
    var jw = JET.w, jh = JET.h, cell = new Int16Array(jw * jh), jpal = [];
    for (var jp = 0; jp < JET.pal.length; jp += 2) jpal.push(parseInt(JET.pal.substr(jp, 2), 16));
    for (var ji = 0; ji < jw * jh; ji++) cell[ji] = CH.indexOf(JET.px.charAt(ji)) - 1;
    function add(x, y, c, k) {
      x = Math.round(x); y = Math.round(y);
      if (x < 0 || y < 0 || x >= W || y >= H) return;
      var q = (y * W + x) * 3; F[q] += c[0] * k; F[q + 1] += c[1] * k; F[q + 2] += c[2] * k;
    }
    /* a point m metres behind the start of a trail; the trail is stored at these distances */
    var DIST = [0, 2, 5, 10, 20, 40, 80, 160];
    function back(tr, m) {
      var i = 0; while (i < 6 && DIST[i + 1] < m) i++;
      var k = (m - DIST[i]) / (DIST[i + 1] - DIST[i]), a = tr[i], b = tr[i + 1];
      return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
    }
    function puffs(tr, t, T, ox, oy) {
      /* smoke: soft puffs that leave the nozzle and fall back, thinning as they go */
      for (var m = 158; m > 0.6; m *= 0.955) {
        var p = back(tr, m), r = p[2] * (T.r + m * T.grow), cx = p[0] + ox, cy = p[1] + oy;
        var turn = Math.floor(Math.log(m) * 21.7), wob = Math.sin(t * TAU * 6 / DURATION * 4 + m * 0.35) * r * 0.25;
        var k = T.k * Math.exp(-m / T.fade) * sstep(0.4, 4, m) * (0.7 + 0.6 * hash(turn + Math.floor(t * 12) % 288, 3, 5));
        for (var y = Math.floor(cy - r); y <= cy + r + 1; y++) for (var x = Math.floor(cx - r); x <= cx + r + 1; x++) {
          if (x < 0 || y < 0 || x >= W || y >= H) continue;
          var d = Math.sqrt((x + 0.5 - cx) * (x + 0.5 - cx) + (y + 0.5 - cy - wob) * (y + 0.5 - cy - wob)) / Math.max(0.8, r);
          if (d >= 1) continue;
          var a = k * (1 - d * d), q = (y * W + x) * 3, lt = y + 0.5 < cy ? 1 : 0.88;
          F[q] += (T.c[0] * lt - F[q]) * a; F[q + 1] += (T.c[1] * lt - F[q + 1]) * a; F[q + 2] += (T.c[2] * lt - F[q + 2]) * a;
        }
      }
    }
    function flame(tr, t, ox, oy) {
      var B = o.burn, len = B.len * (0.88 + 0.12 * Math.sin(t * TAU * 9)) * (0.92 + 0.16 * hash(Math.floor(t * 15) % 720, 1, 9));
      for (var m = 0; m < len; m += 0.18) {
        var p = back(tr, m), u = m / len, r = Math.max(0.6, p[2] * B.r * (1 - u * 0.75));
        var beat = 0.75 + 0.35 * Math.cos(m * 4.4), c = mix(B.hot, B.cold, sstep(0, 0.7, u)), k = (1 - u) * 0.2 * beat;
        for (var y = Math.floor(p[1] - r); y <= p[1] + r; y++) for (var x = Math.floor(p[0] - r); x <= p[0] + r; x++) {
          var d = ((x + 0.5 - p[0]) * (x + 0.5 - p[0]) + (y + 0.5 - p[1]) * (y + 0.5 - p[1])) / (r * r);
          if (d < 1) add(x + ox, y + oy, c, k * (1 - d * 0.8));
        }
      }
    }
    function jet(t) {
      /* it rides the air a pixel or two, never quite still */
      var ox = JET.x + Math.round(1.6 * Math.sin(t * TAU * 3 / DURATION) + 0.8 * Math.sin(t * TAU * 7 / DURATION + 1));
      var oy = JET.y + Math.round(2.2 * Math.sin(t * TAU * 4 / DURATION + 0.6) + 0.9 * Math.sin(t * TAU * 11 / DURATION));
      if (o.smoke) JET.wake.forEach(function (w) { puffs(w, t, o.smoke, ox, oy); });
      if (o.tips) JET.tips.forEach(function (w) { puffs(w, t, o.tips, ox, oy); });
      if (o.burn) JET.wake.forEach(function (w) { flame(w, t, ox, oy); });
      for (var v = 0; v < jh; v++) for (var u = 0; u < jw; u++) {
        var c = cell[v * jw + u]; if (c < 0) continue;
        var x = u + ox, y = v + oy; if (x < 0 || y < 0 || x >= W || y >= H) continue;
        var q = (y * W + x) * 3; F[q] = jpal[c * 3]; F[q + 1] = jpal[c * 3 + 1]; F[q + 2] = jpal[c * 3 + 2];
      }
      if (o.lamps) JET.tips.forEach(function (w, i) {
        var c = i ? [30, 255, 120] : [255, 50, 40];
        for (var dy = -1; dy <= 1; dy++) for (var dx = -1; dx <= 1; dx++) add(w[0][0] + ox + dx, w[0][1] + oy + dy, c, dx || dy ? 0.28 : 1);
      });
    }

    /* rain: slanted streaks that restart a whole number of times */
    function rain(t) {
      for (var i = 0; i < o.rain; i++) {
        var turns = 34 + Math.floor(hash(i, 1, 60) * 20), u = (t * turns / DURATION + hash(i, 2, 60)) % 1;
        var x = hash(i, 3 + Math.floor(t * turns / DURATION + hash(i, 2, 60)) % turns, 60) * (W + 60) - u * 60, y = u * (H + 30) - 15;
        for (var k = 0; k < 7; k++) add(x - k * 0.35, y + k, [150, 160, 170], 0.13);
      }
    }

    var PRINT = { vig: o.vig == null ? 0.2 : o.vig, grain: 0.04, grainOff: 0.3, dither: 0.42 };
    function render(fr) {
      var t = fr / FPS;
      ground(t);
      if (CLOUD) clouds(t);
      jet(t);
      if (o.rain) rain(t);
      for (var i = 0, q = 0; i < W * H; i++, q += 4) { px[q] = F[i * 3]; px[q + 1] = F[i * 3 + 1]; px[q + 2] = F[i * 3 + 2]; px[q + 3] = 255; }
      if (o.bloom) A.bloom(px, W, H, o.bloom);
      if (LUT) A.print(px, W, H, LUT, fr, PRINT);
      FILM.ctx.putImageData(FILM.frame, 0, 0);
    }

    /* ---------- sound: the engines from a distance, and the air ---------- */
    function startAudio() {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      var ctx = new AC(), out = ctx.createGain(), snd = o.sound || {};
      out.gain.value = 0.0001; out.connect(ctx.destination);
      var len = ctx.sampleRate * 4, buf = ctx.createBuffer(1, len, ctx.sampleRate), d = buf.getChannelData(0), last = 0;
      for (var i = 0; i < len; i++) { last = (last + 0.03 * (Math.random() * 2 - 1)) / 1.03; d[i] = last * 6; }
      for (var j = 0; j < 4000; j++) { var k = j / 4000; d[j] = d[j] * k + d[len - 4000 + j] * (1 - k); }
      function noise(type, freq, q, gain, rate) {
        var s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
        s.buffer = buf; s.loop = true; s.loopEnd = (len - 4000) / ctx.sampleRate; s.playbackRate.value = rate;
        f.type = type; f.frequency.value = freq; f.Q.value = q; g.gain.value = gain;
        s.connect(f); f.connect(g); g.connect(out); s.start(0, Math.random() * 3);
        return g;
      }
      noise("lowpass", snd.low || 210, 0.7, 0.95, 1);
      var air = noise("bandpass", snd.air || 900, 0.6, 0.5, 1.6);
      var lfo = ctx.createOscillator(), lg = ctx.createGain();
      lfo.frequency.value = 0.11; lg.gain.value = 0.18; lfo.connect(lg); lg.connect(air.gain); lfo.start();
      if (snd.whine) [1, 1.503].forEach(function (m) {
        var w = ctx.createOscillator(), g = ctx.createGain();
        w.type = "sine"; w.frequency.value = snd.whine * m; g.gain.value = 0.012; w.connect(g); g.connect(out); w.start();
      });
      return { ctx: ctx, out: out };
    }

    return A.mount({
      prefix: o.prefix, app: o.app, W: W, H: H, fps: FPS, frames: FRAMES, frame0: o.frame0 || 0,
      film: FILM.canvas, frameColor: o.frameColor || "#07070c", gain: 0.5, render: render, startAudio: startAudio
    });
  };
})();
