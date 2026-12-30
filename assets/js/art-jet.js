/* The ten aircraft scenes on /art/ (f-4-phantom, f-5-freedom-fighter, f-14-tomcat, f-15-eagle,
   f-16-fighting-falcon, f-18-hornet, f-22-raptor, f-35-lightning, f-104-starfighter, f-117-nighthawk).
   tools/art_jets.py builds each aircraft as a small 3D model and writes it into the page as `var JET = {...}`.
   This file turns, lights and flies it (rolls, control surfaces, missiles, smoke): the page paints a square map (heights, colours, water) whose edges meet, and the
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
          land: function (map), sea, glint, cloud: { h, map, light, shade }, burn, smoke, tips, lamps, rain, bloom, sound,
          story: function (t, P, K) sets the pose P at the time t (see ZERO below), air: smoke drift in m/s,
          shots, flares, bombs, vapour, cone, veil, cues: [[time, sound], ...] } */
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

    function add(x, y, c, k) {
      x = Math.round(x); y = Math.round(y);
      if (x < 0 || y < 0 || x >= W || y >= H) return;
      var q = (y * W + x) * 3; F[q] += c[0] * k; F[q + 1] += c[1] * k; F[q + 2] += c[2] * k;
    }

    /* ---------- the aircraft: a small 3D model from tools/art_jets.py ----------
       x runs from the nose back, y to the right wing tip, z up, in metres. Every movable part is a group that
       turns about its hinge; the story of the page (o.story) says where everything is at the time t. */
    var SS = 3, SB = 16, SW = W + SB * 2, SH = H + SB * 2, BW = SW * SS, BH = SH * SS, FARC = 46;
    var R = JET.cam[0], U = JET.cam[1], V = JET.cam[2], MID = JET.mid, KK = JET.k * FARC, PIV = o.pivot || [MID[0], 0, 1.1];
    var mdl = (function () {
      function num(s, i) { return CH.indexOf(s.charAt(i)) * 64 + CH.indexOf(s.charAt(i + 1)); }
      var pal = [], i, j, k, size = 0, off = [];
      for (i = 0; i < JET.pal.length; i += 2) pal.push(parseInt(JET.pal.substr(i, 2), 16));
      JET.tex.forEach(function (t) { off.push(size); size += t[0] * t[1]; });
      var texel = new Uint8Array(size);
      JET.tex.forEach(function (t, n) {
        var q = off[n], s = t[2], w = t[0];
        for (var p = 0; p < s.length; p += 2) {
          var c = s.charAt(p), run = CH.indexOf(s.charAt(p + 1)) + 1;
          if (c === ".") while (run--) { texel.copyWithin(q, q - w, q); q += w; }
          else { c = CH.indexOf(c); while (run--) texel[q++] = c; }
        }
      });
      var P = [], NN = [], UV = [], T = [], TX = [], FL = [], parts = [];
      JET.mesh.forEach(function (m) {
        var v0 = P.length / 3, t0 = T.length / 3, a, b, s = m[m.length - 1], at = 0;
        function next() { var v = num(s, at); at += 2; return v; }
        if (m[0] === 1) {
          var ns = m[4], c = m[5], y0 = m[6], e = 2 / m[7], w = JET.tex[m[2]][0], X = [], Q = [[], [], []], D = [[], [], []], vs = [];
          for (i = 0; i < ns; i++) X.push(next() / 170 - 2);
          for (j = 0; j < 3; j++) for (i = 0; i < ns; i++) Q[j].push(next() / 170 - 12);
          for (j = 0; j < 3; j++) for (i = 0; i < ns; i++) D[j].push((next() - 2048) / 400);
          for (i = 0; i <= c; i++) vs.push(next() / 8);
          var cy = [], cz = [], pw = function (v) { return Math.abs(v) < 1e-9 ? 0 : (v < 0 ? -1 : 1) * Math.pow(Math.abs(v), e); };
          for (j = 0; j <= c; j++) { a = (j % c) / c * TAU; cy.push(pw(Math.cos(a))); cz.push(pw(Math.sin(a))); }
          for (i = 0; i < ns; i++) for (j = 0; j <= c; j++) {
            var hw = Q[0][i], r = (Q[2][i] - Q[1][i]) / 2, jn = (j + 1) % c, jp = (j + c - 1) % c;
            P.push(X[i], y0 + hw * cy[j], (Q[1][i] + Q[2][i]) / 2 + r * cz[j]);
            var ay = hw * (cy[jn] - cy[jp]), az = r * (cz[jn] - cz[jp]), by = D[0][i] * cy[j], bz = (D[1][i] + D[2][i]) / 2 + (D[2][i] - D[1][i]) / 2 * cz[j];
            var nx = ay * bz - az * by, l = Math.sqrt(nx * nx + az * az + ay * ay) || 1;
            NN.push(nx / l, az / l, -ay / l); UV.push((X[i] - X[0]) / (X[ns - 1] - X[0]) * w, vs[j]);
          }
          for (i = 0; i < ns - 1; i++) for (j = 0; j < c; j++) {
            a = v0 + i * (c + 1) + j; b = a + c + 1;
            T.push(a, b + 1, b, a, a + 1, b + 1); TX.push(m[2], m[2]); FL.push(m[3], m[3]);
          }
        } else {
          var nv = m[4], nt = m[5];
          for (i = 0; i < nv; i++) { P.push(next() / 170 - 2, next() / 170 - 12, next() / 170 - 12); NN.push(0, 0, 0); }
          for (i = 0; i < nv; i++) UV.push(next() / 8, next() / 8);
          for (i = 0; i < nt; i++) {
            var q0 = v0 + next(), q1 = v0 + next(), q2 = v0 + next(), g = q0 * 3, h = q1 * 3, f = q2 * 3;
            T.push(q0, q1, q2); TX.push(m[2]); FL.push(m[3]);
            var e1 = [P[h] - P[g], P[h + 1] - P[g + 1], P[h + 2] - P[g + 2]], e2 = [P[f] - P[g], P[f + 1] - P[g + 1], P[f + 2] - P[g + 2]];
            var n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]], ln = Math.sqrt(n[0] * n[0] + n[1] * n[1] + n[2] * n[2]) || 1;
            [g, h, f].forEach(function (z) { NN[z] = n[0] / ln; NN[z + 1] = n[1] / ln; NN[z + 2] = n[2] / ln; });
          }
        }
        parts.push([v0, P.length / 3, t0, T.length / 3, m[1]]);
      });
      return { p: new Float32Array(P), n: new Float32Array(NN), uv: new Float32Array(UV), t: new Uint16Array(T), tx: TX, fl: new Uint8Array(FL), parts: parts, pal: pal, texel: texel, off: off, grp: JET.grp };
    })();
    var NV = mdl.p.length / 3, NT = mdl.t.length / 3, ZB = new Float32Array(BW * BH), ID = new Int16Array(BW * BH), ATT = new Float32Array(NV * 9), SX = new Float32Array(NV), SY = new Float32Array(NV), SD = new Float32Array(NV);
    var PLANE = new Float32Array(NT * 27), STAMP = new Int32Array(NT), TLIVE = new Uint8Array(NT), stamp = 0;
    var SPR = new Float32Array(SW * SH * 3), SZP = new Float32Array(SW * SH), sprBox = [0, 0, -1, -1];
    var SMN = 400, SMK = 15.5, SMAP = new Float32Array(SMN * SMN), SUN = JET.sun, SR, SU, HALF;
    var P14 = new Float32Array(257), P26 = new Float32Array(257), i0;
    for (i0 = 0; i0 < 257; i0++) { P14[i0] = Math.pow(i0 / 256, 14); P26[i0] = Math.pow(i0 / 256, 26); }
    (function () {
      var l = Math.sqrt(SUN[0] * SUN[0] + SUN[1] * SUN[1]);
      SR = [-SUN[1] / l, SUN[0] / l, 0];
      SU = [SUN[1] * SR[2] - SUN[2] * SR[1], SUN[2] * SR[0] - SUN[0] * SR[2], SUN[0] * SR[1] - SUN[1] * SR[0]];
      HALF = [SUN[0] - V[0], SUN[1] - V[1], SUN[2] - V[2]]; l = Math.sqrt(HALF[0] * HALF[0] + HALF[1] * HALF[1] + HALF[2] * HALF[2]);
      HALF = [HALF[0] / l, HALF[1] / l, HALF[2] / l];
    })();
    var BOUNCE = o.bounce || [0.2, 0.2, 0.2], DEG = Math.PI / 180;

    /* 3x4 matrices as 12 numbers, rows first */
    function mul(a, b) {
      var c = new Array(12);
      for (var r = 0; r < 12; r += 4) {
        for (var k = 0; k < 4; k++) c[r + k] = a[r] * b[k] + a[r + 1] * b[k + 4] + a[r + 2] * b[k + 8];
        c[r + 3] += a[r + 3];
      }
      return c;
    }
    function apply(m, p) { return [m[0] * p[0] + m[1] * p[1] + m[2] * p[2] + m[3], m[4] * p[0] + m[5] * p[1] + m[6] * p[2] + m[7], m[8] * p[0] + m[9] * p[1] + m[10] * p[2] + m[11]]; }
    function hinge(p, a, deg, s) {
      var t = deg * DEG, c = Math.cos(t), n = Math.sin(t), k = 1 - c, x = a[0], y = a[1], z = a[2], q = Math.abs(deg);
      var m = [c + x * x * k, x * y * k - z * n, x * z * k + y * n, 0, y * x * k + z * n, c + y * y * k, y * z * k - x * n, 0, z * x * k - y * n, z * y * k + x * n, c + z * z * k, 0];
      for (var i = 0; i < 3; i++) m[i * 4 + 3] = p[i] + s[i] * q - (m[i * 4] * p[0] + m[i * 4 + 1] * p[1] + m[i * 4 + 2] * p[2]);
      return m;
    }

    /* ---------- the story: roll to the right, nose up and nose right are positive, in degrees ---------- */
    var ZERO = { roll: 0, pitch: 0, yaw: 0, ox: 0, oy: 0, push: 0, sx: 0, sy: 0, ail: 0, stab: 0, rud: 0, flap: 0, lef: 0, brake: 0, sweep: 0, tv: 0, bayl: 0, bayr: 0, toe: 0, burn: 0.5, smoke: 1, tip: 1, vap: 0, cone: 0 };
    var KIT = {
      sstep: sstep, clamp: clamp, hash: hash,
      /* 0 before a, 1 from b to c, 0 after d */
      hold: function (t, a, b, c, d) { return sstep(a, b, t) * (1 - sstep(c, d, t)); },
      /* 1 for a seconds on both sides of the point where the loop closes, 0 from b on */
      seam: function (t, a, b) { return 1 - sstep(a, b, Math.min(t, DURATION - t)); },
      turn: function (n, ph) { return Math.sin((this.t * n / DURATION + (ph || 0)) * TAU); }
    };
    function story(t) {
      var P = {}; for (var k in ZERO) P[k] = ZERO[k];
      KIT.t = t;
      /* it rides the air a pixel or two, never quite still */
      P.ox = 1.6 * Math.sin(t * TAU * 3 / DURATION) + 0.8 * Math.sin(t * TAU * 7 / DURATION + 1);
      P.oy = 2.2 * Math.sin(t * TAU * 4 / DURATION + 0.6) + 0.9 * Math.sin(t * TAU * 11 / DURATION);
      if (o.story) o.story(t, P, KIT);
      return P;
    }
    var COL = ["roll", "pitch", "yaw", "ox", "oy", "smoke", "tip", "burn"], NC = COL.length, PATH = new Float32Array(FRAMES * NC);
    for (var pf = 0; pf < FRAMES; pf++) { var pp = story(pf / FPS); for (var pc = 0; pc < NC; pc++) PATH[pf * NC + pc] = pp[COL[pc]]; }
    function path(t, c) {
      var f = ((t * FPS) % FRAMES + FRAMES) % FRAMES, i = Math.floor(f), u = f - i, a = PATH[i * NC + c], b = PATH[(i + 1) % FRAMES * NC + c] - a;
      if (c === 0) b -= Math.round(b / 360) * 360;
      return a + b * u;
    }
    function rate(t, c) { var d = path(t + 0.07, c) - path(t - 0.07, c); if (c === 0) d -= Math.round(d / 360) * 360; return d / 0.14; }
    /* the aircraft in the air at the time t */
    function attitude(t, roll, pitch, yaw) {
      var m = hinge(PIV, [1, 0, 0], -(roll == null ? path(t, 0) : roll), [0, 0, 0]);
      m = mul(hinge(PIV, [0, 1, 0], pitch == null ? path(t, 1) : pitch, [0, 0, 0]), m);
      m = mul(hinge(PIV, [0, 0, 1], -(yaw == null ? path(t, 2) : yaw), [0, 0, 0]), m);
      return m;
    }
    function shiftBy(m, ox, oy) { ox /= JET.k; oy /= -JET.k; for (var i = 0; i < 3; i++) m[i * 4 + 3] += R[i] * ox + U[i] * oy; return m; }
    function placeAt(t) { return shiftBy(attitude(t), path(t, 3), path(t, 4)); }

    /* ---------- the camera ---------- */
    var CAM = { push: 0, sx: 0, sy: 0 };
    function project(p) {
      var x = p[0] - MID[0], y = p[1] - MID[1], z = p[2] - MID[2], d = x * V[0] + y * V[1] + z * V[2] + FARC + CAM.push, s = KK / Math.max(3, d);
      return [JET.x + CAM.sx + (x * R[0] + y * R[1] + z * R[2]) * s, JET.y + CAM.sy - (x * U[0] + y * U[1] + z * U[2]) * s, d, s];
    }
    /* the point of the air that is seen at the pixel x, y at the distance d */
    function unproject(x, y, d) {
      var a = (x - JET.x - CAM.sx) * d / KK, b = -(y - JET.y - CAM.sy) * d / KK, e = d - FARC - CAM.push;
      return [MID[0] + R[0] * a + U[0] * b + V[0] * e, MID[1] + R[1] * a + U[1] * b + V[1] * e, MID[2] + R[2] * a + U[2] * b + V[2] * e];
    }

    function tri(buf, id, w, h, ax, ay, az, bx, by, bz, cx, cy, cz, n) {
      var det = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay);
      if (det > -1e-6) return;
      var y0 = Math.max(0, Math.ceil(Math.min(ay, by, cy) - 0.5)), y1 = Math.min(h - 1, Math.floor(Math.max(ay, by, cy) - 0.5));
      if (y1 < y0) return;
      var lo = Math.max(0, Math.ceil(Math.min(ax, bx, cx) - 0.5)), hi = Math.min(w - 1, Math.floor(Math.max(ax, bx, cx) - 0.5));
      if (hi < lo) return;
      var zx = ((bz - az) * (cy - ay) - (cz - az) * (by - ay)) / det, zy = ((bx - ax) * (cz - az) - (cx - ax) * (bz - az)) / det, z0 = az - ax * zx - ay * zy;
      for (var y = y0; y <= y1; y++) {
        var q = y + 0.5, l = lo, r = hi, e, x;
        /* the three edges cut the row */
        e = by - ay; if (e !== 0) { x = ax + (q - ay) * (bx - ax) / e; if (e < 0) { x = Math.floor(x - 0.5 + 1e-7); if (x < r) r = x; } else { x = Math.ceil(x - 0.5 - 1e-7); if (x > l) l = x; } }
        e = cy - by; if (e !== 0) { x = bx + (q - by) * (cx - bx) / e; if (e < 0) { x = Math.floor(x - 0.5 + 1e-7); if (x < r) r = x; } else { x = Math.ceil(x - 0.5 - 1e-7); if (x > l) l = x; } }
        e = ay - cy; if (e !== 0) { x = cx + (q - cy) * (ax - cx) / e; if (e < 0) { x = Math.floor(x - 0.5 + 1e-7); if (x < r) r = x; } else { x = Math.ceil(x - 0.5 - 1e-7); if (x > l) l = x; } }
        var z = z0 + zx * (l + 0.5) + zy * q, i = y * w + l;
        if (id) { for (; l <= r; l++, i++, z += zx) if (z < buf[i]) { buf[i] = z; id[i] = n; } }
        else for (; l <= r; l++, i++, z += zx) if (z < buf[i]) buf[i] = z;
      }
    }

    /* draws the aircraft and its loose stores into SPR; flash: a light near it, [x, y, z, strength, r, g, b] */
    function model(P, mats, flash) {
      var i, j, k, p = mdl.p, n = mdl.n, uv = mdl.uv, T = mdl.t, x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      TLIVE.fill(0);
      mdl.parts.forEach(function (m) {
        var M = mats[m[4]]; if (!M) return;
        TLIVE.fill(1, m[2], m[3]);
        for (var v = m[0]; v < m[1]; v++) {
          var a = v * 3, q = v * 9, px = p[a], py = p[a + 1], pz = p[a + 2], nx = n[a], ny = n[a + 1], nz = n[a + 2];
          var x = M[0] * px + M[1] * py + M[2] * pz + M[3] - MID[0], y = M[4] * px + M[5] * py + M[6] * pz + M[7] - MID[1], z = M[8] * px + M[9] * py + M[10] * pz + M[11] - MID[2];
          var ax = M[0] * nx + M[1] * ny + M[2] * nz, ay = M[4] * nx + M[5] * ny + M[6] * nz, az = M[8] * nx + M[9] * ny + M[10] * nz;
          var d = x * V[0] + y * V[1] + z * V[2] + FARC + CAM.push, s = KK / Math.max(3, d);
          SX[v] = (JET.x + CAM.sx + SB + (x * R[0] + y * R[1] + z * R[2]) * s) * SS; SY[v] = (JET.y + CAM.sy + SB - (x * U[0] + y * U[1] + z * U[2]) * s) * SS; SD[v] = d;
          ATT[q] = uv[v * 2]; ATT[q + 1] = uv[v * 2 + 1]; ATT[q + 2] = az;
          ATT[q + 3] = ax * SUN[0] + ay * SUN[1] + az * SUN[2]; ATT[q + 4] = ax * HALF[0] + ay * HALF[1] + az * HALF[2];
          ATT[q + 5] = (x * SR[0] + y * SR[1]) * SMK + SMN / 2; ATT[q + 6] = (x * SU[0] + y * SU[1] + z * SU[2]) * SMK + SMN / 2; ATT[q + 7] = -(x * SUN[0] + y * SUN[1] + z * SUN[2]);
          ATT[q + 8] = 0;
          if (flash) { var fx = flash[0] - MID[0] - x, fy = flash[1] - MID[1] - y, fz = flash[2] - MID[2] - z, f2 = fx * fx + fy * fy + fz * fz; ATT[q + 8] = flash[3] * (0.25 + 0.75 * Math.max(0, (ax * fx + ay * fy + az * fz) / Math.sqrt(f2 + 0.01))) / (0.5 + f2 * 0.35); }
          if (d > 4) { if (SX[v] < x0) x0 = SX[v]; if (SX[v] > x1) x1 = SX[v]; if (SY[v] < y0) y0 = SY[v]; if (SY[v] > y1) y1 = SY[v]; }
        }
      });
      /* clear the last picture */
      for (j = sprBox[1]; j <= sprBox[3]; j++) SZP.fill(1e9, j * SW + sprBox[0], j * SW + sprBox[2] + 1);
      var bx0 = clamp(Math.floor(x0 / SS), 0, SW - 1), by0 = clamp(Math.floor(y0 / SS), 0, SH - 1), bx1 = clamp(Math.ceil(x1 / SS), 0, SW - 1), by1 = clamp(Math.ceil(y1 / SS), 0, SH - 1);
      sprBox = [bx0, by0, bx1, by1];
      for (j = by0 * SS; j < (by1 + 1) * SS; j++) { ZB.fill(1e9, j * BW + bx0 * SS, j * BW + (bx1 + 1) * SS); ID.fill(-1, j * BW + bx0 * SS, j * BW + (bx1 + 1) * SS); }
      SMAP.fill(1e9);
      for (i = 0, k = 0; i < NT; i++, k += 3) {
        if (!TLIVE[i]) continue;
        var a = T[k], b = T[k + 1], c = T[k + 2];
        if (SD[a] < 4 || SD[b] < 4 || SD[c] < 4) continue;
        tri(ZB, ID, BW, BH, SX[a], SY[a], SD[a], SX[b], SY[b], SD[b], SX[c], SY[c], SD[c], i);
        a *= 9; b *= 9; c *= 9;
        tri(SMAP, null, SMN, SMN, ATT[a + 5], ATT[a + 6], ATT[a + 7], ATT[c + 5], ATT[c + 6], ATT[c + 7], ATT[b + 5], ATT[b + 6], ATT[b + 7], 0);
      }
      shade(P, flash, bx0, by0, bx1, by1);
    }

    function shade(P, flash, bx0, by0, bx1, by1) {
      var sr = JET.sunc[0], sg = JET.sunc[1], sb = JET.sunc[2], kr = JET.sky[0], kg = JET.sky[1], kb = JET.sky[2], pal = mdl.pal, texel = mdl.texel, T = mdl.t, gloss = JET.gloss;
      var fr = flash ? flash[4] : 0, fg = flash ? flash[5] : 0, fb = flash ? flash[6] : 0, hot = P.burn;
      stamp++;
      for (var y = by0; y <= by1; y++) for (var x = bx0; x <= bx1; x++) {
        var cnt = 0, cr = 0, cg = 0, cb = 0, zm = 1e9;
        for (var v = 0; v < SS; v++) {
          var row = (y * SS + v) * BW, fy = y * SS + v + 0.5;
          for (var u = 0; u < SS; u++) {
            var i = row + x * SS + u, id = ID[i]; if (id < 0) continue;
            var h = id * 27, a, b, c;
            if (STAMP[id] !== stamp) {
              STAMP[id] = stamp; a = T[id * 3]; b = T[id * 3 + 1]; c = T[id * 3 + 2];
              var ax = SX[a], ay = SY[a], e1x = SX[b] - ax, e1y = SY[b] - ay, e2x = SX[c] - ax, e2y = SY[c] - ay, det = 1 / (e1x * e2y - e2x * e1y);
              a *= 9; b *= 9; c *= 9;
              for (var q = 0; q < 9; q++) {
                var v0 = ATT[a + q], d1 = ATT[b + q] - v0, d2 = ATT[c + q] - v0, gx = (d1 * e2y - d2 * e1y) * det, gy = (e1x * d2 - e2x * d1) * det;
                PLANE[h + q * 3] = gx; PLANE[h + q * 3 + 1] = gy; PLANE[h + q * 3 + 2] = v0 - ax * gx - ay * gy;
              }
            }
            var fx = x * SS + u + 0.5, tx = mdl.tx[id], tw = JET.tex[tx][0], th = JET.tex[tx][1];
            var tu = (PLANE[h] * fx + PLANE[h + 1] * fy + PLANE[h + 2]) | 0, tv = (PLANE[h + 3] * fx + PLANE[h + 4] * fy + PLANE[h + 5]) | 0;
            if (tu < 0) tu = 0; else if (tu >= tw) tu = tw - 1;
            if (tv < 0) tv = 0; else if (tv >= th) tv = th - 1;
            var col = texel[mdl.off[tx] + tv * tw + tu] * 3, nz = PLANE[h + 6] * fx + PLANE[h + 7] * fy + PLANE[h + 8], dif = PLANE[h + 9] * fx + PLANE[h + 10] * fy + PLANE[h + 11];
            var shin = 0, lit = 0;
            if (dif > 0) {
              var mx = (PLANE[h + 15] * fx + PLANE[h + 16] * fy + PLANE[h + 17]) | 0, my = (PLANE[h + 18] * fx + PLANE[h + 19] * fy + PLANE[h + 20]) | 0;
              if (mx < 0 || my < 0 || mx >= SMN || my >= SMN || PLANE[h + 21] * fx + PLANE[h + 22] * fy + PLANE[h + 23] < SMAP[my * SMN + mx] + 0.14) lit = 1;
            }
            dif = dif > 0 ? (dif > 1 ? 1 : dif) * lit * 0.86 : 0;
            var sk = 0.825 + 0.375 * nz, bn = nz < 0 ? -nz : 0, fl = mdl.fl[id], hh = PLANE[h + 12] * fx + PLANE[h + 13] * fy + PLANE[h + 14];
            hh = hh <= 0 ? 0 : (hh >= 1 ? 256 : (hh * 256) | 0);
            var r = pal[col] * (sr * dif + kr * sk + BOUNCE[0] * bn), g = pal[col + 1] * (sg * dif + kg * sk + BOUNCE[1] * bn), bl = pal[col + 2] * (sb * dif + kb * sk + BOUNCE[2] * bn);
            if (lit) shin = fl === 1 ? P26[hh] * 210 : P14[hh] * gloss;
            r += shin * sr; g += shin * sg; bl += shin * sb;
            if (flash) { var fk = PLANE[h + 24] * fx + PLANE[h + 25] * fy + PLANE[h + 26]; if (fk > 0) { r += (pal[col] * 0.8 + 30) * fr * fk; g += (pal[col + 1] * 0.8 + 30) * fg * fk; bl += (pal[col + 2] * 0.8 + 30) * fb * fk; } }
            if (fl === 1 && nz > 0) { r += nz * nz * kr * 70; g += nz * nz * kg * 70; bl += nz * nz * kb * 70; }
            else if (fl === 2) { r += 250 * hot; g += 150 * hot; bl += 80 * hot; }
            /* a thin dark line where the depth jumps */
            var z = ZB[i], zr = ZB[i + 1], zd = ZB[i + BW];
            if (z - zr > 0.3 || zr - z > 0.3 || z - zd > 0.3 || zd - z > 0.3) { r *= 0.79; g *= 0.79; bl *= 0.79; }
            cr += r > 255 ? 255 : r; cg += g > 255 ? 255 : g; cb += bl > 255 ? 255 : bl; cnt++; if (z < zm) zm = z;
          }
        }
        if (cnt < 4) continue;
        var s = (y * SW + x), s3 = s * 3; SZP[s] = zm;
        SPR[s3] = (cr / cnt - 118) * 1.08 + 118; SPR[s3 + 1] = (cg / cnt - 118) * 1.08 + 118; SPR[s3 + 2] = (cb / cnt - 118) * 1.08 + 118;
      }
    }
    SZP.fill(1e9);

    /* ---------- loose things: missiles, bombs and flares leave the aircraft and fly on their own ----------
       A shot is { store, at, wait, eject: [x, y, z], acc, to: [x, y], bend, life, smoke }.
       Its way is worked out once, sixty steps a second, in the frame that flies along with the aircraft. */
    var AIR = o.air || 34;                    /* how fast the smoke falls behind, metres a second */
    var SHOTS = (o.shots || []).map(function (s) {
      var g = null; mdl.grp.forEach(function (q, i) { if (s.store && q.store === s.store) g = i; });
      var m = placeAt(s.at), p = apply(m, g == null ? s.from : mdl.grp[g].p), way = [], dir = [-m[0], -m[4], -m[8]], up = [m[2], m[6], m[10]];
      var e = s.eject || [0, 0, 0], v = [m[0] * e[0] + m[1] * e[1] + m[2] * e[2], m[4] * e[0] + m[5] * e[1] + m[6] * e[2], m[8] * e[0] + m[9] * e[1] + m[10] * e[2]];
      var life = s.life || 4, wait = s.wait || 0, want = dir, st = 1 / 60, sp = 0, far = story(s.at + 1.5);
      /* s.to: the point of the picture where it disappears in the distance */
      if (s.to) want = V.map(function (c, i) { return c + R[i] * (s.to[0] - JET.x - far.sx) / KK - U[i] * (s.to[1] - JET.y - far.sy) / KK; });
      var wl = Math.sqrt(want[0] * want[0] + want[1] * want[1] + want[2] * want[2]); want = [want[0] / wl, want[1] / wl, want[2] / wl];
      for (var u = 0; u <= life + 0.02; u += st) {
        way.push([p[0], p[1], p[2], dir[0], dir[1], dir[2]]);
        if (u >= wait && s.acc) {
          sp += s.acc * st;
          var b = sstep(wait + (s.hold || 0.25), wait + (s.hold || 0.25) + (s.bend || 1.6), u) * (s.rate || 2.2) * st;
          for (var i = 0; i < 3; i++) dir[i] += (want[i] - dir[i]) * b;
          var l = Math.sqrt(dir[0] * dir[0] + dir[1] * dir[1] + dir[2] * dir[2]); dir = [dir[0] / l, dir[1] / l, dir[2] / l];
          v = [v[0] * 0.95, v[1] * 0.95, v[2] * 0.95];
        } else v[2] -= (s.fall || 0) * st;
        for (var j = 0; j < 3; j++) p[j] += (v[j] + dir[j] * sp) * st;
      }
      return { s: s, g: g, way: way, up: up, life: life, wait: wait };
    });
    function shotAt(q, u) { var f = clamp(u * 60, 0, q.way.length - 1.001), i = Math.floor(f), k = f - i, a = q.way[i], b = q.way[i + 1], c = []; for (var j = 0; j < 6; j++) c.push(a[j] + (b[j] - a[j]) * k); return c; }
    function free(q, w) {
      var g = mdl.grp[q.g].p, f = [w[3], w[4], w[5]], u = q.up, d = u[0] * f[0] + u[1] * f[1] + u[2] * f[2], z = [u[0] - f[0] * d, u[1] - f[1] * d, u[2] - f[2] * d], l = Math.sqrt(z[0] * z[0] + z[1] * z[1] + z[2] * z[2]) || 1;
      z = [z[0] / l, z[1] / l, z[2] / l];
      var x = [-f[0], -f[1], -f[2]], y = [z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0]], m = [];
      for (var i = 0; i < 3; i++) m.push(x[i], y[i], z[i], w[i] - (x[i] * g[0] + y[i] * g[1] + z[i] * g[2]));
      return m;
    }

    /* ---------- soft things in the air, hidden by the aircraft where it is nearer ---------- */
    var ofx = 0, ofy = 0;
    function puff(p, r, c, a, glow) {
      var q = project(p), rr = Math.max(0.75, r * q[3]), cx = q[0], cy = q[1], d = q[2];
      if (d < 5 || a < 0.004 || cx + rr < 0 || cy + rr < 0 || cx - rr > W || cy - rr > H) return;
      var xa = Math.max(0, Math.floor(cx - rr)), xb = Math.min(W - 1, Math.ceil(cx + rr)), ya = Math.max(0, Math.floor(cy - rr)), yb = Math.min(H - 1, Math.ceil(cy + rr)), i2 = 1 / (rr * rr);
      for (var y = ya; y <= yb; y++) for (var x = xa; x <= xb; x++) {
        var dx = x + 0.5 - cx, dy = y + 0.5 - cy, k = (dx * dx + dy * dy) * i2; if (k >= 1) continue;
        var zz = SZP[(y + SB - ofy) * SW + x + SB - ofx]; if (zz < d - 0.15) continue;
        var i = (y * W + x) * 3; k = a * (1 - k);
        if (glow) { F[i] += c[0] * k; F[i + 1] += c[1] * k; F[i + 2] += c[2] * k; }
        else { var lt = 0.95 - 0.13 * dy / rr; F[i] += (c[0] * lt - F[i]) * k; F[i + 1] += (c[1] * lt - F[i + 1]) * k; F[i + 2] += (c[2] * lt - F[i + 2]) * k; }
      }
    }
    function jitter(n, s) { return hash(n, s, 41) * 2 - 1; }
    /* smoke from a point of the aircraft: every puff stays where it was let go and falls behind */
    function trail(pt, t, T, ch, seed) {
      var gap = T.gap || 0.32, per = AIR / gap, last = Math.floor(t * per), all = Math.round(per * DURATION), nmax = Math.floor((T.reach || 130) / gap);
      for (var n = last - nmax; n <= last; n++) {
        var m = (t - n / per) * AIR, wide = (T.r + m * T.grow) / gap, step = wide < 2.2 ? 1 : (wide < 4.4 ? 2 : (wide < 8.8 ? 4 : 8)), id = ((n % all) + all) % all;
        if (id % step) continue;
        var on = path(n / per, ch); if (on < 0.02) continue;
        var k = T.k * Math.exp(-m / T.fade) * sstep(0.4, 4, m) * (0.7 + 0.6 * hash(id, seed, 5)) * Math.min(1, on);
        k = 1 - Math.pow(1 - clamp(k, 0, 0.95), Math.max(0.6, gap * step / (0.045 * Math.max(m, 0.6))));
        var p = apply(placeAt(n / per), pt), r = T.r + m * T.grow, w = Math.min(1, m / 12) * r * 0.45;
        p[0] += m; p[1] += jitter(id, 1 + seed) * w; p[2] += jitter(id, 2 + seed) * w;
        puff(p, r, T.c, k);
      }
    }
    function flame(pt, t, m0, kk) {
      if (kk < 0.03) return;
      var B = o.burn, len = B.len * (0.3 + 0.7 * kk) * (0.88 + 0.12 * Math.sin(t * TAU * 9)) * (0.92 + 0.16 * hash(Math.floor(t * 15) % 720, 1, 9));
      for (var m = 0.05; m < len; m += 0.18) {
        var u = m / len, beat = 0.75 + 0.35 * Math.cos(m * 4.4), c = mix(B.hot, B.cold, sstep(0, 0.7, u));
        var at = apply(m0, [pt[0] + m, pt[1], pt[2]]), fr = B.r * (1 - u * 0.7), fk = Math.sqrt(1 - u) * (1 - u * 0.4) * beat * (0.35 + 0.65 * kk);
        puff(at, fr, c, Math.min(0.6, (B.body || 0.26) * kk * fk)); puff(at, fr, c, (B.glow || 0.17) * fk, true);
      }
    }
    /* a missile's motor: fire at the tail and a line of smoke that hangs where the missile passed */
    function motor(q, t) {
      var u = t - q.s.at - q.wait, S = q.s.smoke || { r: 0.24, grow: 0.6, k: 0.8, fade: 3.4, c: [250, 250, 251] }, burn = q.s.burn || 2.4, len = q.s.len || 1.5, hang = q.s.hang || 5.5;
      if (u < 0 || t - q.s.at > q.life + hang) return;
      var top = Math.min(u, burn, q.life - q.wait), n = 0, gap = 0.3;
      /* puffs a fixed way apart, so the line has no holes when the missile is fast */
      if (!q.puffs) {
        q.puffs = [];
        for (var c = 0, run = gap; c <= Math.min(burn, q.life - q.wait); c += 1 / 240) {
          var e = shotAt(q, q.wait + c), e0 = shotAt(q, q.wait + c + 1 / 240), dx = e0[0] - e[0] - AIR / 240, dy = e0[1] - e[1], dz = e0[2] - e[2];
          run += Math.sqrt(dx * dx + dy * dy + dz * dz);
          if (run >= gap) { run -= gap; q.puffs.push([c, e]); gap = Math.min(1.4, 0.24 + c * 0.35); }
        }
      }
      for (n = 0; n < q.puffs.length && q.puffs[n][0] <= top; n++) {
        var a = u - q.puffs[n][0]; if (a > hang) continue;
        var w = q.puffs[n][1], r = S.r + S.grow * Math.sqrt(a), j = r * 0.4;
        var k = S.k * Math.exp(-a / S.fade) * (1 - sstep(hang * 0.6, hang, a)) * (0.9 + 0.2 * hash(n, 4, 6)) * sstep(0, 0.05, a + 0.02);
        puff([w[0] - w[3] * len + a * AIR + jitter(n, 7) * j, w[1] - w[4] * len + jitter(n, 8) * j, w[2] - w[5] * len + jitter(n, 9) * j], r, S.c, k);
      }
      if (u < burn && u < q.life - q.wait) {
        var h = shotAt(q, q.wait + u);
        for (var g = 0; g < 9; g++) { var b = len + g * 0.24; puff([h[0] - h[3] * b, h[1] - h[4] * b, h[2] - h[5] * b], 0.34 - g * 0.02, [255, 178 - g * 8, 84 - g * 4], 0.5 - g * 0.03); puff([h[0] - h[3] * b, h[1] - h[4] * b, h[2] - h[5] * b], 0.3 - g * 0.022, mix([255, 236, 190], [255, 130, 50], g / 8), (0.7 - g * 0.06) * (o.burn.glow ? 0.3 : 1), true); }
        var far = project([h[0], h[1], h[2]]);
        if (far[3] < 9) { add(far[0], far[1], [255, 220, 160], 1.2); add(far[0] + 1, far[1], [255, 190, 120], 0.6); }
      }
    }
    /* decoy flares: white fire, a smoke line each, falling behind */
    var FLARES = [];
    (o.flares || []).forEach(function (f) {
      for (var i = 0; i < f.n; i++) f.from.forEach(function (p, side) {
        var at = f.at + i * f.gap, m = placeAt(at), s = p[1] < 0 ? -1 : 1, e = [2, s * (7 + 2.5 * hash(i, side, 81)), 1.5 + 2.5 * hash(i, side, 82)];
        FLARES.push({ at: at, p: apply(m, p), v: [m[0] * e[0] + m[1] * e[1] + m[2] * e[2], m[4] * e[0] + m[5] * e[1] + m[6] * e[2], m[8] * e[0] + m[9] * e[1] + m[10] * e[2]], id: FLARES.length });
      });
    });
    function flareAt(f, u) {
      var d = 0.8, w = 1 - Math.exp(-u / d);
      return [f.p[0] + f.v[0] * d * w + AIR * 0.62 * (u - d * w), f.p[1] + f.v[1] * d * w * 1.5, f.p[2] + f.v[2] * d * w - 2.3 * u * u];
    }
    function flares(t) {
      FLARES.forEach(function (f) {
        var u = t - f.at; if (u < 0 || u > 6.5) return;
        var burn = 3.6, top = Math.min(u, burn);
        for (var n = Math.max(0, Math.floor((u - 3.4) * 26)); n <= top * 26; n++) {
          var a = u - n / 26, p = flareAt(f, n / 26), r = 0.14 + 0.36 * Math.sqrt(a);
          p[0] += a * AIR * 0.38; p[1] += jitter(n + f.id * 50, 3) * r * 0.6; p[2] += jitter(n + f.id * 50, 4) * r * 0.6 + a * 0.3;
          puff(p, r, mix([255, 196, 150], [150, 118, 132], sstep(0, 1.1, a)), 0.34 * Math.exp(-a / 1.5) * (1 - sstep(2.4, 3.4, a)));
        }
        if (u < burn) {
          var h = flareAt(f, u), b = sstep(0, 0.08, u) * (1 - sstep(burn - 0.7, burn, u)) * (0.85 + 0.3 * hash(Math.floor(t * 30), f.id, 9));
          puff(h, 1.5, [255, 150, 90], 0.26 * b, true); puff(h, 0.62, [255, 214, 160], 0.75 * b, true); puff(h, 0.26, [255, 255, 240], 1.6 * b, true);
        }
      });
    }

    /* vapour squeezed out of damp air over the wings in a hard pull, and the cone near the speed of sound */
    function vapour(P, t, m0) {
      if (P.vap > 0.02 && o.vapour) o.vapour.forEach(function (v, i) {
        for (var s = -1; s <= 1; s += 2) for (var n = 0; n < 44; n++) {
          var run = t * 4 + hash(i, n, s + 3), ph = run % 1, id = Math.floor(run) % 192, a = Math.sin(ph * Math.PI) * P.vap * (0.55 + 0.6 * hash(i * 31 + n, id, 71));
          var w = ((n * 0.618) % 1) * 1.9 - 0.95, side = v[1] + w * v[5] + ph * 0.15;
          puff(apply(m0, [v[0] + w * v[5] * (v[6] || 0) + ph * v[3], s * side, v[2] + 0.12 + ph * 0.3 + 0.2 * hash(n, i, 73)]), v[4] * (0.55 + 0.6 * ph), o.vapc || [244, 247, 250], 0.25 * a * (1 - w * w * 0.5));
        }
      });
      if (P.cone > 0.02 && o.cone) {
        var C = o.cone;
        for (var j = 0; j < 7; j++) for (var i2 = 0; i2 < 30; i2++) {
          var u = j / 6, an = (i2 + (j % 2) * 0.5) / 30 * TAU, rr = C.r0 + (C.r1 - C.r0) * Math.sqrt(u), fl = 0.65 + 0.5 * hash(i2 + j * 40, Math.floor(t * 12) % 576, 72);
          puff(apply(m0, [C.x + u * C.len, Math.cos(an) * rr, C.z + Math.sin(an) * rr]), 0.55 + 0.35 * u, o.vapc || [244, 247, 250], P.cone * fl * (u < 0.15 ? 0.16 : 0.3 * (1 - u * 0.55)));
        }
      }
    }

    var key = "", MATS = [];
    function quant(v, q) { return Math.round(v / q) * q; }
    function jet(t) {
      var P = story(t), rr = rate(t, 0), pr = rate(t, 1), yr = rate(t, 2), i;
      P.ail += clamp(rr * 0.3, -20, 20); P.stab += clamp(pr * 0.9, -14, 14); P.rud += clamp(rr * 0.07 + yr * 0.8, -14, 14); P.tv += clamp(pr * 1.2, -18, 18);
      CAM.push = quant(P.push, 0.2); CAM.sx = quant(P.sx, 1 / 3); CAM.sy = quant(P.sy, 1 / 3);
      ofx = Math.round(P.ox * FARC / (FARC + CAM.push)); ofy = Math.round(P.oy * FARC / (FARC + CAM.push));
      var body = attitude(t, quant(P.roll, 0.5), quant(P.pitch, 0.25), quant(P.yaw, 0.25)), k2 = [quant(P.roll, 0.5), quant(P.pitch, 0.25), quant(P.yaw, 0.25), CAM.push, CAM.sx, CAM.sy, quant(P.burn, 0.1)].join();
      MATS = [body];
      for (i = 1; i < mdl.grp.length; i++) {
        var g = mdl.grp[i], ang = 0;
        if (g.store) { MATS.push(o.bays && quant(P[o.bays[g.store]], 1) < 3 ? null : body); continue; }
        for (var w = 0; w < g.w.length; w++) ang += P[g.w[w][0]] * g.w[w][1];
        ang = quant(ang, 1); k2 += "," + ang;
        MATS.push(ang ? mul(MATS[g.up] || body, hinge(g.p, g.a, ang, g.s)) : MATS[g.up]);
      }
      /* a loose store is drawn in the air it flies through, so take the ride of the aircraft out of it */
      var flash = null;
      SHOTS.forEach(function (q) {
        var u = t - q.s.at; if (u < 0) return;
        k2 += "," + q.s.at;
        if (q.g != null) {
          MATS[q.g] = null;
          if (u < q.life) { MATS[q.g] = shiftBy(q.s.fallTo ? bomb(q, u, t) : free(q, shotAt(q, u)), -ofx * (1 + CAM.push / FARC), -ofy * (1 + CAM.push / FARC)); k2 += "/" + u.toFixed(3); }
        }
        var f = u - q.wait;
        if (q.s.acc && f >= 0 && f < 1.4) { var h = shotAt(q, u), fk = sstep(0, 0.05, f) * (1 - sstep(0.5, 1.4, f)); flash = [h[0] - h[3] * 1.8, h[1] - h[4] * 1.8, h[2] - h[5] * 1.8, fk * 3, 1, 0.72, 0.4]; }
      });
      FLARES.forEach(function (f) { var u = t - f.at; if (u >= 0 && u < 0.8) { var h = flareAt(f, u); if (!flash || flash[3] < 3 * (1 - u)) flash = [h[0], h[1], h[2], 3 * (1 - u), 1, 0.66, 0.42]; } });
      if (flash) k2 += "f" + flash[3].toFixed(2) + flash[0].toFixed(1);
      if (k2 !== key) { key = k2; model(P, MATS, flash); }
      for (var y = sprBox[1]; y <= sprBox[3]; y++) for (var x = sprBox[0]; x <= sprBox[2]; x++) {
        var s = y * SW + x; if (SZP[s] > 1e8) continue;
        var X = x - SB + ofx, Y = y - SB + ofy; if (X < 0 || Y < 0 || X >= W || Y >= H) continue;
        var q = (Y * W + X) * 3; s *= 3; F[q] = SPR[s]; F[q + 1] = SPR[s + 1]; F[q + 2] = SPR[s + 2];
      }
      var m0 = shiftBy(body.slice(), P.ox, P.oy);
      if (o.smoke) JET.wake.forEach(function (w, n) { trail(w, t, o.smoke, 5, n * 10); });
      if (o.tips) JET.tips.forEach(function (w, n) { trail(w, t, o.tips.length ? o.tips[n] : o.tips, 6, 40 + n * 10); });
      if (o.burn) JET.wake.forEach(function (w) { flame(w, t, m0, P.burn); });
      vapour(P, t, m0);
      SHOTS.forEach(function (q) { if (q.s.acc) motor(q, t); });
      if (FLARES.length) flares(t);
      if (o.dust) dust(t);
      if (o.lamps) JET.tips.forEach(function (w, i) {
        /* on a swing wing the lamp travels with the wing tip */
        if (o.swing) { var pa = P.sweep * Math.PI / 180, px = w[0] - o.swing[0], py = Math.abs(w[1]) - o.swing[1]; w = [o.swing[0] + px * Math.cos(pa) + py * Math.sin(pa), (w[1] < 0 ? -1 : 1) * (o.swing[1] - px * Math.sin(pa) + py * Math.cos(pa)), w[2]]; }
        var c = i ? [30, 255, 120] : [255, 50, 40], q = project(apply(m0, w)), sz = SZP[clamp(Math.round(q[1]) + SB - ofy, 0, SH - 1) * SW + clamp(Math.round(q[0]) + SB - ofx, 0, SW - 1)];
        if (sz < q[2] - 0.6) return;
        for (var dy = -1; dy <= 1; dy++) for (var dx = -1; dx <= 1; dx++) add(q[0] + dx, q[1] + dy, c, dx || dy ? 0.28 : 1);
      });
      return P;
    }

    /* ---------- bombs: they fall from the rack to a point of the map and raise a little dust there ---------- */
    function mapSpot(g, t) {
      var n = N, z = (((g[1] + o.move[1] * n * t / DURATION) % n) + n) % n, x = (((g[0] - o.move[0] * n * t / DURATION) % n) + n * 1.5) % n - n / 2;
      var i = (Math.floor(g[1]) & MASK) * n + (Math.floor(g[0]) & MASK);
      return [160 + x * FOC / z, HZ + (ALT - map.h[i]) * FOC / z, z];
    }
    function bomb(q, u, t) {
      /* from the rack to the ground on a straight line of the picture, slowly at first, shrinking with the distance */
      var k = u / q.life, a = shotAt(q, u), pa = project([a[0], a[1], a[2]]), g = mapSpot(q.s.fallTo, t), e = sstep(0.18, 1, k), far = Math.exp(Math.log(pa[2]) * (1 - e) + Math.log(q.s.far || 900) * e);
      var c = unproject(pa[0] + (g[0] - pa[0]) * e, pa[1] + (g[1] - pa[1]) * e, far), dive = Math.min(0.9, u * 0.42), b = [-Math.cos(dive), 0, -Math.sin(dive)];
      return free(q, [c[0], c[1], c[2], b[0], b[1], b[2]]);
    }
    function dust(t) {
      SHOTS.forEach(function (q, n) {
        if (!q.s.fallTo) return;
        var u = t - q.s.at - q.life; if (u < 0 || u > 9) return;
        var g = mapSpot(q.s.fallTo, t), s = FOC / g[2], c = o.dust || [236, 228, 214];
        if (u < 0.16) add(g[0], g[1], [255, 220, 160], 0.8);
        for (var i = 0; i < 14; i++) {
          var h = hash(n, i, 91), r = (1.6 + 5.5 * Math.sqrt(u) * (0.6 + 0.6 * hash(n, i, 92))) * s, x = g[0] + (hash(n, i, 93) - 0.5) * r * 2.2 + u * 1.6 * s, y = g[1] - (h * (3 + 9 * Math.sqrt(u))) * s;
          soft(x, y, Math.max(0.8, r), [c[0] * (0.82 + 0.2 * h), c[1] * (0.82 + 0.2 * h), c[2] * (0.82 + 0.2 * h)], 0.5 * sstep(0, 0.2, u) * Math.exp(-u / 3.2) * (1 - sstep(6, 9, u)));
        }
      });
    }
    function soft(cx, cy, r, c, a) {
      for (var y = Math.max(0, Math.floor(cy - r)); y <= Math.min(H - 1, cy + r); y++) for (var x = Math.max(0, Math.floor(cx - r)); x <= Math.min(W - 1, cx + r); x++) {
        var k = ((x + 0.5 - cx) * (x + 0.5 - cx) + (y + 0.5 - cy) * (y + 0.5 - cy)) / (r * r); if (k >= 1) continue;
        k = a * (1 - k); var i = (y * W + x) * 3; F[i] += (c[0] - F[i]) * k; F[i + 1] += (c[1] - F[i + 1]) * k; F[i + 2] += (c[2] - F[i + 2]) * k;
      }
    }

    /* a cloud that swallows everything for a moment */
    function veil(t) {
      o.veil.forEach(function (v) {
        var d = ((t - v.at + DURATION * 1.5) % DURATION) - DURATION / 2, w = sstep(-v.w, -v.w * 0.25, d) * (1 - sstep(v.w * 0.25, v.w, d)); if (w <= 0) return;
        var sx = Math.round(d * -v.go * 60) * 1, s2 = Math.round(d * -v.go * 95), c = v.c;
        for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
          var n = streak[(((y * 0.7) & 255) << 8) | ((x * 0.6 + sx) & 255)] * 0.6 + streak[(((y * 1.6 + 90) & 255) << 8) | ((x * 1.3 + s2) & 255)] * 0.4;
          n = clamp((n - 0.3) * 2.5, 0, 1);
          var a = w * 2 - n; if (a <= 0) continue; if (a > 1) a = 1;
          var i = (y * W + x) * 3, l = (n - 0.5) * -26 + (90 - y) * 0.08; F[i] += (c[0] + l - F[i]) * a; F[i + 1] += (c[1] + l - F[i + 1]) * a; F[i + 2] += (c[2] + l - F[i + 2]) * a;
        }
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
      var P = jet(t);
      if (o.veil) veil(t);
      if (o.rain) rain(t);
      sounds(fr, P);
      for (var i = 0, q = 0; i < W * H; i++, q += 4) { px[q] = F[i * 3]; px[q + 1] = F[i * 3 + 1]; px[q + 2] = F[i * 3 + 2]; px[q + 3] = 255; }
      if (o.bloom) A.bloom(px, W, H, o.bloom);
      if (LUT) A.print(px, W, H, LUT, fr, PRINT);
      FILM.ctx.putImageData(FILM.frame, 0, 0);
    }

    /* ---------- sound: the engines from a distance, the air, and what happens in the story ---------- */
    var AU = null, lastFr = -1;
    function sounds(fr, P) {
      var step = fr - lastFr; lastFr = fr;
      if (!AU || AU.ctx.state !== "running") return;
      if (fr % 4 === 0) { AU.low.gain.setTargetAtTime(0.75 + 0.6 * P.burn, AU.ctx.currentTime, 0.25); AU.air.gain.setTargetAtTime(0.42 + 0.3 * P.vap + 0.35 * P.cone + 0.25 * Math.min(1, P.brake / 40), AU.ctx.currentTime, 0.25); }
      if (o.cues && step > 0 && step < 9) o.cues.forEach(function (c) { var f = Math.round(c[0] * FPS); if (f > fr - step && f <= fr) AU.play(c[1]); });
    }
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
        return { g: g, f: f, s: s };
      }
      var low = noise("lowpass", snd.low || 210, 0.7, 0.95, 1);
      var air = noise("bandpass", snd.air || 900, 0.6, 0.5, 1.6);
      var lfo = ctx.createOscillator(), lg = ctx.createGain();
      lfo.frequency.value = 0.11; lg.gain.value = 0.18; lfo.connect(lg); lg.connect(air.g.gain); lfo.start();
      if (snd.whine) [1, 1.503].forEach(function (m) {
        var w = ctx.createOscillator(), g = ctx.createGain();
        w.type = "sine"; w.frequency.value = snd.whine * m; g.gain.value = 0.012; w.connect(g); g.connect(out); w.start();
      });
      /* one-off sounds: [filter, from Hz, to Hz, loudness, attack s, length s, rate] */
      var KINDS = {
        launch: [["bandpass", 700, 2600, 2.4, 0.03, 1.9, 2.2], ["lowpass", 900, 240, 1.7, 0.02, 1.5, 1.6]],
        roll: [["bandpass", 420, 1500, 1.5, 0.9, 2.2, 1.7], ["bandpass", 1500, 420, 1.3, 1.9, 4.0, 1.5]],
        whoosh: [["bandpass", 500, 1700, 1.4, 0.6, 1.8, 1.7]],
        pop: [["bandpass", 1100, 500, 1.5, 0.005, 0.16, 2]],
        thud: [["lowpass", 150, 70, 2.2, 0.01, 0.7, 0.8]],
        door: [["bandpass", 260, 420, 1.6, 0.15, 0.8, 1]],
        boom: [["lowpass", 170, 60, 2.6, 0.02, 2.4, 0.7]],
        cone: [["lowpass", 260, 70, 3, 0.05, 2.6, 0.9], ["bandpass", 900, 2400, 1.2, 0.5, 2, 1.8]]
      };
      function play(kind) {
        (KINDS[kind] || []).forEach(function (p) {
          var n = ctx.currentTime, h = noise(p[0], p[1], 0.7, 0.0001, p[6]);
          h.g.gain.setValueAtTime(0.0001, n); h.g.gain.exponentialRampToValueAtTime(p[3], n + p[4]); h.g.gain.exponentialRampToValueAtTime(0.0001, n + p[4] + p[5]);
          h.f.frequency.setValueAtTime(p[1], n); h.f.frequency.exponentialRampToValueAtTime(p[2], n + p[4] + p[5] * 0.8);
          h.s.stop(n + p[4] + p[5] + 0.1);
        });
      }
      AU = { ctx: ctx, out: out, low: low.g, air: air.g, play: play };
      return AU;
    }

    return A.mount({
      prefix: o.prefix, app: o.app, W: W, H: H, fps: FPS, frames: FRAMES, frame0: 0, begin: o.begin || 0,
      film: FILM.canvas, frameColor: o.frameColor || "#07070c", gain: 0.5, render: render, startAudio: startAudio
    });
  };
})();
