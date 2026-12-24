/*
 * Shared pieces of the seven old-computer /art/ scenes (Disk Check, Blue Screen,
 * Installing, Printing, Copying, Dialling, Defragmenting):
 *  - R.stage: a small room built from solid shapes and ray-traced once, when the page
 *    opens, into one light layer per lamp, window or quarter of the screen; every frame
 *    only adds the layers up, so the light can follow what the screen shows;
 *  - the furniture of those rooms (CRT, keyboard, mouse, tower, floppy, paper);
 *  - a 3x5 screen font, window chrome and the tube itself;
 *  - the room tone with drive seeks.
 * Each scene keeps its own room, light and story.
 */
(function () {
  "use strict";

  var A = window.ArtKit;
  var hex = A.hex, hash = A.hash;
  var R = {};

  function mix(a, b, k) { return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; }
  function scale(c, k) { return [c[0] * k, c[1] * k, c[2] * k]; }
  function clamp01(v) { return v < 0 ? 0 : (v > 1 ? 1 : v); }
  function smooth(v) { v = clamp01(v); return v * v * (3 - 2 * v); }
  R.mix = mix; R.scale = scale; R.clamp01 = clamp01; R.smooth = smooth;
  /* 0 outside [a, b], rising over f seconds at each end */
  R.fade = function (t, a, b, f, g) { return smooth((t - a) / f) * smooth((b - t) / (g || f)); };

  /* display colour (0..255) to linear light and back */
  var LIN = new Float32Array(256);
  for (var li = 0; li < 256; li++) LIN[li] = Math.pow(li / 255, 2.2);
  function lin(c) { return [Math.pow(c[0] / 255, 2.2), Math.pow(c[1] / 255, 2.2), Math.pow(c[2] / 255, 2.2)]; }
  R.lin = lin;
  R.L = function (h) { return lin(hex(h)); };
  var TONE = new Uint8ClampedArray(4097);
  for (var ti = 0; ti <= 4096; ti++) {
    var tv = ti / 1024;
    if (tv > 0.55) tv = 0.55 + 0.45 * (1 - Math.exp(-(tv - 0.55) / 0.6));
    TONE[ti] = 255 * Math.pow(tv, 1 / 2.2);
  }

  /* ---------- the room: solids, traced once ----------
   * World units are pixels at the plane of the screen glass (z = 0): x to the right, y down,
   * z away from the viewer. (cx, cy) is the vanishing point in pixels, F the eye's distance.
   */
  R.stage = function (o) {
    var W = o.W, H = o.H, cx = o.cx, cy = o.cy, F = o.F || 400;
    var groups = [], G = null, lights = [];
    var st = { W: W, H: H, cx: cx, cy: cy, F: F, px: function (x, z) { return cx + (x - cx) * F / (F + z); }, py: function (y, z) { return cy + (y - cy) * F / (F + z); } };

    st.group = function () { G = { p: [], b: [1e9, 1e9, 1e9, -1e9, -1e9, -1e9] }; groups.push(G); return st; };
    function push(p, b, q) {
      q = q || {};
      if (!G) st.group();
      p.col = q.col ? (typeof q.col === "string" ? R.L(q.col) : q.col) : [0.5, 0.5, 0.5];
      p.tex = q.tex || null; p.bev = q.bev || 0; p.gloss = q.gloss || 0; p.shin = q.shin || 24;
      p.tag = q.tag || 0; p.out = !!q.out; p.nosh = !!q.nosh; p.hole = !!q.hole; p.glow = q.glow || 0; p.b = new Float64Array(b); p.id = 0;
      for (var i = 0; i < 3; i++) { if (b[i] < G.b[i]) G.b[i] = b[i]; if (b[i + 3] > G.b[i + 3]) G.b[i + 3] = b[i + 3]; }
      G.p.push(p);
      return p;
    }
    function turn(planes, rot, x0, z0) {
      var c = Math.cos(rot), s = Math.sin(rot);
      for (var i = 0; i < planes.length; i += 4) {
        var nx = planes[i], nz = planes[i + 2], d = planes[i + 3] - nx * x0 - nz * z0;
        var mx = nx * c + nz * s, mz = -nx * s + nz * c;
        planes[i] = mx; planes[i + 2] = mz; planes[i + 3] = d + mx * x0 + mz * z0;
      }
    }
    /* any convex solid: planes [nx, ny, nz, d] with n.p <= d */
    st.solid = function (planes, b, q) {
      q = q || {};
      var pl = [];
      planes.forEach(function (a) { var l = Math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2]); pl.push(a[0] / l, a[1] / l, a[2] / l, a[3] / l); });
      var p = { t: 0, pl: null, n: planes.length, rot: q.rot || 0, ox: 0, oz: 0 };
      if (q.rot) {
        p.ox = q.ox === undefined ? (b[0] + b[3]) / 2 : q.ox; p.oz = q.oz === undefined ? (b[2] + b[5]) / 2 : q.oz;
        turn(pl, q.rot, p.ox, p.oz);
        var r = 0;
        [[0, 2], [3, 2], [0, 5], [3, 5]].forEach(function (k) { r = Math.max(r, A.hyp2(b[k[0]] - p.ox, b[k[1]] - p.oz)); });
        b = [p.ox - r, b[1], p.oz - r, p.ox + r, b[4], p.oz + r];
      }
      p.pl = new Float64Array(pl);
      return push(p, b, q);
    };
    st.box = function (x0, y0, z0, x1, y1, z1, q) {
      return st.solid([[-1, 0, 0, -x0], [1, 0, 0, x1], [0, -1, 0, -y0], [0, 1, 0, y1], [0, 0, -1, -z0], [0, 0, 1, z1]], [x0, y0, z0, x1, y1, z1], q);
    };
    /* a box whose corners in the picture plane are cut round (radius r) */
    st.slab = function (x0, y0, z0, x1, y1, z1, r, q) {
      var a = [[-1, 0, 0, -x0], [1, 0, 0, x1], [0, -1, 0, -y0], [0, 1, 0, y1], [0, 0, -1, -z0], [0, 0, 1, z1]];
      [[x0 + r, y0 + r, -1, -1], [x1 - r, y0 + r, 1, -1], [x0 + r, y1 - r, -1, 1], [x1 - r, y1 - r, 1, 1]].forEach(function (c) {
        [0.3, 0.785, 1.27].forEach(function (g) {
          var nx = Math.cos(g) * c[2], ny = Math.sin(g) * c[3];
          a.push([nx, ny, 0, nx * c[0] + ny * c[1] + r]);
        });
      });
      return st.solid(a, [x0, y0, z0, x1, y1, z1], q);
    };
    /* a frustum between a rectangle at z0 and a rectangle at z1 */
    st.taper = function (a, z0, b, z1, q) {
      var d = z1 - z0;
      function pl(nx, ny, nz, x, y, z) { return [nx, ny, nz, nx * x + ny * y + nz * z]; }
      return st.solid([
        pl(-d, 0, b[0] - a[0], a[0], 0, z0), pl(d, 0, -(b[2] - a[2]), a[2], 0, z0),
        pl(0, -d, b[1] - a[1], 0, a[1], z0), pl(0, d, -(b[3] - a[3]), 0, a[3], z0),
        [0, 0, -1, -z0], [0, 0, 1, z1]
      ], [Math.min(a[0], b[0]), Math.min(a[1], b[1]), z0, Math.max(a[2], b[2]), Math.max(a[3], b[3]), z1], q);
    };
    /* a block whose top slopes: height y at the front edge, yb at the back edge */
    st.wedge = function (x0, x1, z0, z1, yf, yb, y1, q) {
      var nz = (yb - yf) / (z1 - z0);
      return st.solid([[-1, 0, 0, -x0], [1, 0, 0, x1], [0, -1, nz, -yf + nz * z0], [0, 1, 0, y1], [0, 0, -1, -z0], [0, 0, 1, z1]],
        [x0, Math.min(yf, yb), z0, x1, y1, z1], q);
    };
    st.ball = function (x, y, z, rx, ry, rz, q) { return push({ t: 1, x: x, y: y, z: z, rx: rx, ry: ry, rz: rz }, [x - rx, y - ry, z - rz, x + rx, y + ry, z + rz], q); };
    /* an upright cone or cylinder: radius r0 at y0 (top), r1 at y1 (bottom) */
    st.cone = function (x, z, y0, y1, r0, r1, q) { var r = Math.max(r0, r1); return push({ t: 2, x: x, z: z, y0: y0, y1: y1, r0: r0, k: (r1 - r0) / (y1 - y0) }, [x - r, y0, z - r, x + r, y1, z + r], q); };
    st.rod = function (x0, y0, z0, x1, y1, z1, r, q) {
      return push({ t: 3, x: x0, y: y0, z: z0, dx: x1 - x0, dy: y1 - y0, dz: z1 - z0, r: r },
        [Math.min(x0, x1) - r, Math.min(y0, y1) - r, Math.min(z0, z1) - r, Math.max(x0, x1) + r, Math.max(y0, y1) + r, Math.max(z0, z1) + r], q);
    };
    /* a cable through the given points */
    st.cable = function (pts, r, q) { for (var i = 0; i + 1 < pts.length; i++) st.rod(pts[i][0], pts[i][1], pts[i][2], pts[i + 1][0], pts[i + 1][1], pts[i + 1][2], r, q); };

    /* lights: { t: "amb" | "rect" | "dir" | "point" | "screen" | "fn", c: colour (static) or null, ... } */
    st.light = function (name, q) { q.name = name; lights.push(q); return st; };

    /* ---------- intersection ---------- */
    var hF = 0;
    function hit(p, ox, oy, oz, dx, dy, dz, tm) {
      var t, a, b, c, d;
      if (p.t === 0) {
        var pl = p.pl, tn = -1e9, tx = 1e9, f = -1;
        for (var i = 0, m = p.n * 4; i < m; i += 4) {
          var dn = pl[i] * dx + pl[i + 1] * dy + pl[i + 2] * dz, ds = pl[i + 3] - pl[i] * ox - pl[i + 1] * oy - pl[i + 2] * oz;
          if (dn < -1e-9) { t = ds / dn; if (t > tn) { tn = t; f = i >> 2; } }
          else if (dn > 1e-9) { t = ds / dn; if (t < tx) tx = t; }
          else if (ds < 0) return -1;
          if (tn > tx || tx < 0) return -1;
        }
        if (tn > 0 && tn < tm) { hF = f; return tn; }
        return -1;
      }
      if (p.t === 1) {
        var ex = (ox - p.x) / p.rx, ey = (oy - p.y) / p.ry, ez = (oz - p.z) / p.rz, gx = dx / p.rx, gy = dy / p.ry, gz = dz / p.rz;
        a = gx * gx + gy * gy + gz * gz; b = ex * gx + ey * gy + ez * gz; c = ex * ex + ey * ey + ez * ez - 1; d = b * b - a * c;
        if (d < 0) return -1;
        t = (-b - Math.sqrt(d)) / a;
        return t > 1e-4 && t < tm ? t : -1;
      }
      if (p.t === 2) {
        var qx = ox - p.x, qz = oz - p.z, rr = p.r0 + p.k * (oy - p.y0), rd = p.k * dy, best = -1, yy;
        a = dx * dx + dz * dz - rd * rd; b = qx * dx + qz * dz - rr * rd; c = qx * qx + qz * qz - rr * rr; d = b * b - a * c;
        if (d >= 0 && Math.abs(a) > 1e-9) {
          var sq = Math.sqrt(d);
          t = (-b - sq) / a; if (a < 0) t = (-b + sq) / a;
          yy = oy + dy * t;
          if (t > 1e-4 && t < tm && yy >= p.y0 && yy <= p.y1 && rr + rd * t > 0) { best = t; hF = 0; }
        }
        if (Math.abs(dy) > 1e-9) {
          var cap = dy > 0 ? p.y0 : p.y1, cr = dy > 0 ? p.r0 : p.r0 + p.k * (p.y1 - p.y0);
          t = (cap - oy) / dy;
          if (t > 1e-4 && t < tm && (best < 0 || t < best)) { var ux = qx + dx * t, uz = qz + dz * t; if (ux * ux + uz * uz <= cr * cr) { best = t; hF = dy > 0 ? 1 : 2; } }
        }
        return best;
      }
      var bx = p.dx, by = p.dy, bz = p.dz, wx = ox - p.x, wy = oy - p.y, wz = oz - p.z;
      var bb = bx * bx + by * by + bz * bz, bd = bx * dx + by * dy + bz * dz, bo = bx * wx + by * wy + bz * wz, dd = dx * dx + dy * dy + dz * dz;
      a = bb * dd - bd * bd; b = bb * (wx * dx + wy * dy + wz * dz) - bo * bd; c = bb * (wx * wx + wy * wy + wz * wz) - bo * bo - p.r * p.r * bb; d = b * b - a * c;
      if (d < 0) return -1;
      if (a > 1e-9) { t = (-b - Math.sqrt(d)) / a; var s = (bo + t * bd) / bb; if (s >= 0 && s <= 1) return t > 1e-4 && t < tm ? t : -1; } else { s = bo > 0 ? 1 : 0; }
      var vx = wx - (s > 0.5 ? bx : 0), vy = wy - (s > 0.5 ? by : 0), vz = wz - (s > 0.5 ? bz : 0);
      b = vx * dx + vy * dy + vz * dz; c = vx * vx + vy * vy + vz * vz - p.r * p.r; d = b * b - dd * c;
      if (d < 0) return -1;
      t = (-b - Math.sqrt(d)) / dd;
      return t > 1e-4 && t < tm ? t : -1;
    }
    var GB = null, GP = [], GN = 0, hB = null;
    function inGroup(g, ox, oy, oz, ix, iy, iz, tm) {
      g *= 6;
      var a = (GB[g] - ox) * ix, c = (GB[g + 3] - ox) * ix, lo, hi, s;
      if (a < c) { lo = a; hi = c; } else { lo = c; hi = a; }
      a = (GB[g + 1] - oy) * iy; c = (GB[g + 4] - oy) * iy;
      if (a > c) { s = a; a = c; c = s; }
      if (a > lo) lo = a; if (c < hi) hi = c;
      if (hi < lo) return false;
      a = (GB[g + 2] - oz) * iz; c = (GB[g + 5] - oz) * iz;
      if (a > c) { s = a; a = c; c = s; }
      if (a > lo) lo = a; if (c < hi) hi = c;
      return hi >= lo && hi > 0 && lo < tm;
    }
    function inBox(b, ox, oy, oz, ix, iy, iz, tm) {
      var a = (b[0] - ox) * ix, c = (b[3] - ox) * ix, lo = a < c ? a : c, hi = a < c ? c : a;
      a = (b[1] - oy) * iy; c = (b[4] - oy) * iy;
      if (a > c) { var s = a; a = c; c = s; }
      if (a > lo) lo = a; if (c < hi) hi = c;
      a = (b[2] - oz) * iz; c = (b[5] - oz) * iz;
      if (a > c) { s = a; a = c; c = s; }
      if (a > lo) lo = a; if (c < hi) hi = c;
      return hi >= lo && hi > 0 && lo < tm;
    }
    var hP = null, hFace = 0, S = { c: [0, 0, 0], n: [0, 0, 0], glow: 0, gloss: 0, u: 0, v: 0, w: 0, face: 0 };
    function inv(d) { return 1 / (Math.abs(d) < 1e-9 ? 1e-9 : d); }
    function local(p, x, y, z) {
      if (p.rot) { var c = Math.cos(p.rot), s = Math.sin(p.rot), a = x - p.ox, b = z - p.oz; S.u = a * c - b * s + p.ox; S.w = a * s + b * c + p.oz; }
      else { S.u = x; S.w = z; }
      S.v = y;
    }
    function holed(p, x, y, z, f) { local(p, x, y, z); S.face = f; return p.tex(S, x, y, z) === false; }
    function trace(ox, oy, oz, dx, dy, dz) {
      var tm = 1e9, ix = inv(dx), iy = inv(dy), iz = inv(dz); hP = null;
      for (var g = 0; g < GN; g++) {
        if (!inGroup(g, ox, oy, oz, ix, iy, iz, tm)) continue;
        for (var gr = GP[g], k = 0; k < gr.length; k++) {
          var p = gr[k];
          if (gr.length > 4 && !inBox(p.b, ox, oy, oz, ix, iy, iz, tm)) continue;
          var t = hit(p, ox, oy, oz, dx, dy, dz, tm);
          if (t > 0) {
            var f = hF;
            if (p.hole && holed(p, ox + dx * t, oy + dy * t, oz + dz * t, f)) continue;
            tm = t; hP = p; hFace = f;
          }
        }
      }
      return tm;
    }
    function blocked(ox, oy, oz, dx, dy, dz, tm) {
      var ix = inv(dx), iy = inv(dy), iz = inv(dz);
      for (var g = 0; g < GN; g++) {
        if (!inGroup(g, ox, oy, oz, ix, iy, iz, tm)) continue;
        for (var gr = GP[g], k = 0; k < gr.length; k++) {
          var p = gr[k];
          if (p.nosh || p.out) continue;
          if (gr.length > 4 && !inBox(p.b, ox, oy, oz, ix, iy, iz, tm)) continue;
          var t = hit(p, ox, oy, oz, dx, dy, dz, tm);
          if (t > 0) { if (p.hole && holed(p, ox + dx * t, oy + dy * t, oz + dz * t, hF)) continue; hB = p; return true; }
        }
      }
      return false;
    }
    st.blocked = blocked;

    function normal(p, f, x, y, z) {
      var n = S.n, l;
      if (p.t === 0) {
        var pl = p.pl, i = f * 4;
        n[0] = pl[i]; n[1] = pl[i + 1]; n[2] = pl[i + 2];
        if (p.bev > 0) for (var j = 0; j < p.n * 4; j += 4) {
          if (j === i) continue;
          var e = pl[j + 3] - pl[j] * x - pl[j + 1] * y - pl[j + 2] * z;
          if (e < p.bev) { var w = (1 - e / p.bev) * 0.8; n[0] += pl[j] * w; n[1] += pl[j + 1] * w; n[2] += pl[j + 2] * w; }
        }
      } else if (p.t === 1) { n[0] = (x - p.x) / (p.rx * p.rx); n[1] = (y - p.y) / (p.ry * p.ry); n[2] = (z - p.z) / (p.rz * p.rz); }
      else if (p.t === 2) {
        if (f) { n[0] = 0; n[1] = f === 1 ? -1 : 1; n[2] = 0; if (p.bev) { l = A.hyp2(x - p.x, z - p.z); var rm = f === 1 ? p.r0 : p.r0 + p.k * (p.y1 - p.y0); if (rm - l < p.bev) { n[0] = (x - p.x) / l * 0.8; n[2] = (z - p.z) / l * 0.8; } } }
        else { l = A.hyp2(x - p.x, z - p.z) || 1; n[0] = (x - p.x) / l; n[2] = (z - p.z) / l; n[1] = -p.k; }
      } else {
        var s = clamp01(((x - p.x) * p.dx + (y - p.y) * p.dy + (z - p.z) * p.dz) / (p.dx * p.dx + p.dy * p.dy + p.dz * p.dz));
        n[0] = x - p.x - p.dx * s; n[1] = y - p.y - p.dy * s; n[2] = z - p.z - p.dz * s;
      }
      l = Math.sqrt(n[0] * n[0] + n[1] * n[1] + n[2] * n[2]) || 1;
      n[0] /= l; n[1] /= l; n[2] /= l;
    }

    /*
     * Trace the room. skip: the rectangle of the lit screen. Each light becomes st.lay[name], a colour
     * per pixel for light of strength 1; lights with a fixed colour c are summed into st.base.
     * st.outA[i] is how much of pixel i looks outdoors (0..1); st.tag, st.pos, st.nor, st.alb describe
     * what the pixel shows. Four looks per pixel; the light is worked out once for each piece they meet.
     */
    st.build = function (skip) {
      var N = W * H, NL = lights.length, wt = 0.25, k, g;
      st.base = new Float32Array(N * 3); st.lay = {}; st.outA = new Float32Array(N); st.tag = new Uint8Array(N);
      st.pos = new Float32Array(N * 3); st.nor = new Float32Array(N * 3); st.alb = new Float32Array(N * 3); st.dep = new Float32Array(N);
      GB = new Float64Array(groups.length * 6); GP = [];
      for (g = 0; g < groups.length; g++) { for (k = 0; k < 6; k++) GB[g * 6 + k] = groups[g].b[k]; GP.push(groups[g].p); }
      GN = groups.length;
      var KIND = { amb: 0, fn: 1, dir: 2, point: 3, rect: 4 }, LK = new Uint8Array(NL), LN = new Uint8Array(NL), LS = new Uint8Array(NL), LQ = new Float64Array(NL * 16), LL = [], LC = new Float64Array(NL * 3);
      lights.forEach(function (q, i) {
        LL.push(q.c ? st.base : (st.lay[q.name] = new Float32Array(N * 3)));
        for (var j = 0; j < 3; j++) LC[i * 3 + j] = q.c ? q.c[j] : 1;
        LK[i] = KIND[q.t]; LN[i] = q.n || 1; LS[i] = q.scr ? 1 : 0;
        var v = [];
        if (q.t === "amb") v = [q.up === undefined ? 0 : q.up, q.min || 0];
        if (q.t === "dir") v = [q.d[0], q.d[1], q.d[2], q.soft, q.far || 900];
        if (q.t === "point") v = [q.p[0], q.p[1], q.p[2], q.r, q.r2];
        if (q.t === "rect") v = [q.a[0], q.a[1], q.a[2], q.e[0], q.e[1], q.e[2], q.f[0], q.f[1], q.f[2], q.nn[0], q.nn[1], q.nn[2], q.area, q.lim || 1.2];
        LQ.set(v, i * 16);
      });
      var B = A.BLUE, T = new Float64Array(12);
      /* T: the spot being lit (0-2), its normal (3-5), the look towards it (6-8), gloss, shine, and the highlight found */
      var LV = new Float64Array(NL * 2), LAST = new Array(NL + 2);
      /* cosine towards a point, 0 if something stands in the way */
      function toward(tx, ty, tz, far, slot) {
        var X = T[0], Y = T[1], Z = T[2], l = Math.sqrt(tx * tx + ty * ty + tz * tz); tx /= l; ty /= l; tz /= l;
        var c = tx * T[3] + ty * T[4] + tz * T[5];
        T[11] = 0;
        if (c <= 0) return 0;
        var p = LAST[slot];
        if (p && hit(p, X, Y, Z, tx, ty, tz, far || l) > 0) return 0;
        if (blocked(X, Y, Z, tx, ty, tz, far || l)) { LAST[slot] = hB.hole ? null : hB; return 0; }
        LAST[slot] = null;
        if (T[9] > 0) {
          var vn = T[6] * T[3] + T[7] * T[4] + T[8] * T[5], rl = (T[6] - 2 * vn * T[3]) * tx + (T[7] - 2 * vn * T[4]) * ty + (T[8] - 2 * vn * T[5]) * tz;
          if (rl > 0) T[11] = T[9] * Math.pow(rl, T[10]) * (0.35 + 0.65 * (1 + vn) * (1 + vn)) * (T[10] + 2) * 0.12;
        }
        return c;
      }
      var OX = [0.25, 0.75, 0.75, 0.25], OY = [0.25, 0.75, 0.25, 0.75];
      var HP = [null, null, null, null], HF = [0, 0, 0, 0], HT = [0, 0, 0, 0], AL = new Float64Array(12), KEY = new Int32Array(N).fill(-1), VAL = new Float32Array(N * NL * 2), id = 0;
      groups.forEach(function (gr) { gr.p.forEach(function (p) { p.id = ++id; }); });
      for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
        if (skip && x >= skip.x && x < skip.x + skip.w && y >= skip.y && y < skip.y + skip.h) continue;
        var n0, n1, n2, X, Y, Z, V0, V1, V2, i = y * W + x, i3 = i * 3, b0 = B[((y & 63) << 6) | (x & 63)] / 256, b1 = B[(((y + 23) & 63) << 6) | ((x + 41) & 63)] / 256, s;
        for (s = 0; s < 4; s++) { HT[s] = trace(cx, cy, -F, x + OX[s] - cx, y + OY[s] - cy, F); HP[s] = hP && !hP.out ? hP : null; HF[s] = hFace; if (!HP[s]) { st.outA[i] += wt; if (s === 0) { st.tag[i] = hP ? hP.tag : 0; st.dep[i] = 1e6; } } }
        var pure = HP[0] && HP[1] === HP[0] && HP[2] === HP[0] && HP[3] === HP[0] && HF[1] === HF[0] && HF[2] === HF[0] && HF[3] === HF[0];
        for (s = 0; s < 4; s++) {
          var p = HP[s], face = HF[s], w1 = 0;
          if (!p) continue;
          for (var s2 = s; s2 < 4; s2++) {
            if (HP[s2] !== p || HF[s2] !== face) continue;
            V0 = x + OX[s2] - cx; V1 = y + OY[s2] - cy; V2 = F;
            X = cx + V0 * HT[s2]; Y = cy + V1 * HT[s2]; Z = -F + F * HT[s2];
            normal(p, face, X, Y, Z);
            S.c[0] = p.col[0]; S.c[1] = p.col[1]; S.c[2] = p.col[2]; S.glow = p.glow; S.gloss = p.gloss; S.face = face;
            if (p.tex) { local(p, X, Y, Z); p.tex(S, X, Y, Z); }
            if (s2 === s) { AL[0] = AL[1] = AL[2] = 0; AL[3] = X; AL[4] = Y; AL[5] = Z; AL[6] = S.n[0]; AL[7] = S.n[1]; AL[8] = S.n[2]; AL[9] = S.glow; AL[10] = S.gloss; }
            AL[0] += S.c[0] * wt; AL[1] += S.c[1] * wt; AL[2] += S.c[2] * wt; w1 += wt;
            if (s2 > s) HP[s2] = null;
          }
          X = AL[3]; Y = AL[4]; Z = AL[5]; n0 = AL[6]; n1 = AL[7]; n2 = AL[8];
          var glow = AL[9];
          V0 = x + OX[s] - cx; V1 = y + OY[s] - cy; V2 = F;
          if (s === 0) {
            st.tag[i] = p.tag; st.dep[i] = Z; st.pos[i3] = X; st.pos[i3 + 1] = Y; st.pos[i3 + 2] = Z;
            st.nor[i3] = n0; st.nor[i3 + 1] = n1; st.nor[i3 + 2] = n2;
          }
          st.alb[i3] += AL[0]; st.alb[i3 + 1] += AL[1]; st.alb[i3 + 2] += AL[2];
          var l = Math.sqrt(V0 * V0 + V1 * V1 + V2 * V2); V0 /= l; V1 /= l; V2 /= l;
          X += n0 * 0.08; Y += n1 * 0.08; Z += n2 * 0.08;
          T[0] = X; T[1] = Y; T[2] = Z; T[3] = n0; T[4] = n1; T[5] = n2; T[6] = V0; T[7] = V1; T[8] = V2; T[9] = AL[10]; T[10] = p.shin;
          /* how open the spot is: short rays into the half space */
          var open = 0, ux, uy, uz, wx, wy, wz, AO = 3;
          if (n0 > 0.8 || n0 < -0.8) { ux = -n2; uy = 0; uz = n0; } else { ux = 0; uy = n2; uz = -n1; }
          l = Math.sqrt(ux * ux + uy * uy + uz * uz) || 1; ux /= l; uy /= l; uz /= l;
          wx = n1 * uz - n2 * uy; wy = n2 * ux - n0 * uz; wz = n0 * uy - n1 * ux;
          for (k = 0; k < AO; k++) {
            var r1 = ((s * AO + k) * 0.618034 + b0) % 1, r2 = (k + b1) / AO, ph = r1 * 6.28318, rr = Math.sqrt(r2), hz = Math.sqrt(1 - r2);
            var ca = Math.cos(ph) * rr, sa = Math.sin(ph) * rr;
            if (!blocked(X, Y, Z, ux * ca + wx * sa + n0 * hz, uy * ca + wy * sa + n1 * hz, uz * ca + wz * sa + n2 * hz, o.reach || 90)) open++;
          }
          open /= AO;
          for (k = 0; k < NL; k++) {
            var kd = LK[k], v = 0, sp = 0, m, nn = LN[k], j0, j1, dx, dy, dz, d2, q = k * 16, gg, fr = LS[k];
            if (kd === 0) v = open * (1 - LQ[q] * n1) + LQ[q + 1];
            else if (kd === 1) v = lights[k].fn(X, Y, Z, n0, n1, n2, open);
            else for (m = 0; m < nn; m++) {
              j0 = (b0 + (s * nn + m) * 0.7548777 + (fr ? 0 : k * 0.31)) % 1; j1 = (b1 + (s * nn + m) * 0.5698403 + (fr ? 0 : k * 0.17)) % 1;
              if (kd === 2) {
                gg = lights[k].gobo ? lights[k].gobo(X, Y, Z, j0, j1) : 1;
                if (gg > 0) { v += gg * toward(LQ[q] + (j0 - 0.5) * LQ[q + 3], LQ[q + 1] + (j1 - 0.5) * LQ[q + 3], LQ[q + 2] + (j0 + j1 - 1) * LQ[q + 3] * 0.5, LQ[q + 4], k); sp += T[11] * gg; }
              } else if (kd === 3) {
                dx = LQ[q] + (j0 - 0.5) * LQ[q + 3] - X; dy = LQ[q + 1] + (j1 - 0.5) * LQ[q + 3] - Y; dz = LQ[q + 2] + (j0 + j1 - 1) * LQ[q + 3] - Z; d2 = dx * dx + dy * dy + dz * dz;
                gg = lights[k].cone ? lights[k].cone(X, Y, Z) : 1;
                if (gg > 0) { gg *= LQ[q + 4] / (d2 + LQ[q + 4] * 0.05); v += gg * toward(dx, dy, dz, 0, k); sp += T[11] * gg; }
              } else {
                dx = LQ[q] + LQ[q + 3] * j0 + LQ[q + 6] * j1 - X; dy = LQ[q + 1] + LQ[q + 4] * j0 + LQ[q + 7] * j1 - Y; dz = LQ[q + 2] + LQ[q + 5] * j0 + LQ[q + 8] * j1 - Z;
                gg = -(dx * LQ[q + 9] + dy * LQ[q + 10] + dz * LQ[q + 11]);
                if (gg > 0) {
                  d2 = dx * dx + dy * dy + dz * dz;
                  gg = Math.min(LQ[q + 13], LQ[q + 12] * gg / Math.sqrt(d2) / (Math.PI * d2));
                  if (gg > 0.002) { v += gg * toward(dx, dy, dz, Math.sqrt(d2) - 0.5, k); sp += T[11] * gg; }
                }
              }
            }
            if (kd > 1 && nn > 1) { v /= nn; sp /= nn; }
            if (fr) {
              var hx = (X - lights[k].mid[0]) / 90, hy = (Y - lights[k].mid[1]) / 90;
              v += open * lights[k].halo / (1 + hx * hx + hy * hy);
              if (glow > 0) { hx = (X - lights[k].own[0]) / 60; hy = (Y - lights[k].own[1]) / 45; v += glow * Math.exp(-(hx * hx + hy * hy)); }
            }
            LV[k * 2] = v; LV[k * 2 + 1] = sp;
          }
          if (pure) {
            /* one flat piece: its light is evened out with its neighbours' below */
            KEY[i] = p.id * 64 + face;
            for (k = 0; k < NL * 2; k++) VAL[i * NL * 2 + k] = LV[k];
            break;
          }
          for (k = 0; k < NL; k++) {
            var lv = LV[k * 2], ls = LV[k * 2 + 1] * w1;
            if (lv <= 0 && ls <= 0) continue;
            var La = LL[k];
            La[i3] += (AL[0] * lv + ls) * LC[k * 3]; La[i3 + 1] += (AL[1] * lv + ls) * LC[k * 3 + 1]; La[i3 + 2] += (AL[2] * lv + ls) * LC[k * 3 + 2];
          }
        }
      }
      for (i = 0; i < N; i++) {
        if (KEY[i] < 0) continue;
        var xx = i % W, num = 0, u0 = st.nor[i * 3], u1 = st.nor[i * 3 + 1], u2 = st.nor[i * 3 + 2], key = KEY[i];
        for (k = 0; k < NL * 2; k++) LV[k] = 0;
        for (var oy = -1; oy <= 1; oy++) for (var ox = -1; ox <= 1; ox++) {
          var j = i + oy * W + ox;
          if (j < 0 || j >= N || xx + ox < 0 || xx + ox >= W || KEY[j] !== key || (j !== i && u0 * st.nor[j * 3] + u1 * st.nor[j * 3 + 1] + u2 * st.nor[j * 3 + 2] < 0.95)) continue;
          var ww = ox && oy ? 1 : (ox || oy ? 1.4 : 2); num += ww;
          for (k = 0; k < NL * 2; k++) LV[k] += VAL[j * NL * 2 + k] * ww;
        }
        for (k = 0; k < NL; k++) {
          lv = LV[k * 2] / num; ls = LV[k * 2 + 1] / num; La = LL[k]; i3 = i * 3;
          La[i3] += (st.alb[i3] * lv + ls) * LC[k * 3]; La[i3 + 1] += (st.alb[i3 + 1] * lv + ls) * LC[k * 3 + 1]; La[i3 + 2] += (st.alb[i3 + 2] * lv + ls) * LC[k * 3 + 2];
        }
      }
      st.outs = [];
      for (i = 0; i < N; i++) if (st.outA[i] > 0) st.outs.push(i);
      st.skip = skip;
      return st;
    };
    /* the lit screen as four glowing quarters, so its light follows the picture */
    st.screenLights = function (s, halo) {
      for (var k = 0; k < 4; k++) {
        var x0 = s.x + (k & 1) * s.w / 2, y0 = s.y + (k >> 1) * s.h / 2;
        st.light("scr" + k, { t: "rect", scr: true, a: [x0, y0, -0.4], e: [s.w / 2, 0, 0], f: [0, s.h / 2, 0], nn: [0, 0, -1], area: s.w * s.h / 4, lim: 0.5, halo: halo || 0.012, mid: [s.x + s.w / 2, s.y + s.h / 2], own: [x0 + s.w / 4, y0 + s.h / 4] });
      }
      return st;
    };

    var NAMES = [], KD = null, IDX = null, LI = [], LV = [], ACC = new Float32Array(W * H * 3);
    /* per layer, only the pixels it reaches; the screen itself is left out */
    function pack() {
      var idx = [], sk = st.skip, i, j, k, B = st.base;
      NAMES = Object.keys(st.lay);
      for (i = 0; i < W * H; i++) {
        var x = i % W, y = (i - x) / W;
        if (sk && x >= sk.x && x < sk.x + sk.w && y >= sk.y && y < sk.y + sk.h) continue;
        idx.push(i);
      }
      IDX = new Int32Array(idx); KD = new Float64Array(NAMES.length * 3);
      NAMES.forEach(function (name) {
        var L = st.lay[name], at = [], val = [];
        for (k = 0; k < idx.length; k++) {
          j = idx[k] * 3;
          if (L[j] + L[j + 1] + L[j + 2] < Math.max(0.0003, 0.02 * (B[j] + B[j + 1] + B[j + 2]))) continue;
          at.push(j); val.push(L[j], L[j + 1], L[j + 2]);
        }
        LI.push(new Int32Array(at)); LV.push(new Float32Array(val));
      });
    }
    /* start a frame, then say how strong each layer is and in which colour */
    st.begin = function () { if (!IDX) pack(); KD.fill(0); ACC.set(st.base); };
    st.add = function (name, r, g, b) { var j = NAMES.indexOf(name) * 3; KD[j] += r; KD[j + 1] += g; KD[j + 2] += b; };
    /* the screen's light: q from R.blit, four quarter averages */
    st.addScreen = function (q, gain) {
      for (var k = 0; k < 4; k++) st.add("scr" + k, Math.pow(Math.max(0, q[k * 3]) / 255, 2.2) * gain, Math.pow(Math.max(0, q[k * 3 + 1]) / 255, 2.2) * gain, Math.pow(Math.max(0, q[k * 3 + 2]) / 255, 2.2) * gain);
    };
    /* light worked out per frame: fn(x, y, z, nx, ny, nz, i) gives a strength; only pixels in list */
    st.addFn = function (list, fn, r, g, b) {
      var P = st.pos, Q = st.nor, D = st.alb;
      for (var k = 0; k < list.length; k++) {
        var i = list[k], j = i * 3, v = fn(P[j], P[j + 1], P[j + 2], Q[j], Q[j + 1], Q[j + 2], i);
        if (v > 0) { ACC[j] += D[j] * v * r; ACC[j + 1] += D[j + 1] * v * g; ACC[j + 2] += D[j + 2] * v * b; }
      }
    };
    /* a layer whose strength differs from place to place and moment to moment: fn(x, y, z, i) */
    st.addMod = function (name, fn, r, g, b) {
      var n = NAMES.indexOf(name), at = LI[n], val = LV[n], P = st.pos;
      for (var k = 0, p = 0; k < at.length; k++, p += 3) {
        var j = at[k], v = fn(P[j], P[j + 1], P[j + 2], j / 3);
        if (v > 0) { ACC[j] += val[p] * r * v; ACC[j + 1] += val[p + 1] * g * v; ACC[j + 2] += val[p + 2] * b * v; }
      }
    };
    function layer(at, val, r, g, b) {
      for (var k = 0, p = 0, n = at.length; k < n; k++, p += 3) { var j = at[k]; ACC[j] += val[p] * r; ACC[j + 1] += val[p + 1] * g; ACC[j + 2] += val[p + 2] * b; }
    }
    function show(px) {
      for (var k = 0, n = IDX.length; k < n; k++) {
        var i = IDX[k], j = i * 3, q = i * 4, r = ACC[j] * 1024 | 0, g = ACC[j + 1] * 1024 | 0, b = ACC[j + 2] * 1024 | 0;
        px[q] = TONE[r > 4096 ? 4096 : r]; px[q + 1] = TONE[g > 4096 ? 4096 : g]; px[q + 2] = TONE[b > 4096 ? 4096 : b]; px[q + 3] = 255;
      }
    }
    st.end = function (px) {
      for (var k = 0; k < LI.length; k++) if (KD[k * 3] + KD[k * 3 + 1] + KD[k * 3 + 2] > 0.004) layer(LI[k], LV[k], KD[k * 3], KD[k * 3 + 1], KD[k * 3 + 2]);
      show(px);
    };
    /* what is seen outdoors: fn(x, y, out) fills out[0..2] with a display colour */
    var oc = [0, 0, 0];
    st.outdoors = function (px, fn) {
      for (var k = 0; k < st.outs.length; k++) {
        var i = st.outs[k], q = i * 4, a = st.outA[i], x = i % W, y = (i - x) / W;
        fn(x, y, oc);
        px[q] = px[q] * (1 - a * 0.35) + oc[0] * a; px[q + 1] = px[q + 1] * (1 - a * 0.35) + oc[1] * a; px[q + 2] = px[q + 2] * (1 - a * 0.35) + oc[2] * a;
      }
    };
    /* pixels for which test(tag, x, y, z) holds */
    st.list = function (test) {
      var out = [];
      for (var i = 0; i < W * H; i++) {
        var x = i % W, y = (i - x) / W, s = st.skip;
        if (s && x >= s.x && x < s.x + s.w && y >= s.y && y < s.y + s.h) continue;
        if (st.dep[i] < 1e5 && test(st.tag[i], st.pos[i * 3], st.pos[i * 3 + 1], st.pos[i * 3 + 2], i)) out.push(i);
      }
      return out;
    };
    return st;
  };

  /* ---------- furniture ---------- */
  R.BEIGE = { hi: "#ded4ba", mid: "#cfc4a8", key: "#e2d9c2", mod: "#b3a88f", dark: "#4a4438" };

  function dim(S, k) { S.c[0] *= k; S.c[1] *= k; S.c[2] *= k; }
  function paint(S, c) { S.c[0] = c[0]; S.c[1] = c[1]; S.c[2] = c[2]; }
  R.dim = dim; R.paint = paint;

  /*
   * A CRT seen square on, built around its glass s = { x, y, w, h } (z = 0).
   * o: { desk: height it stands on, col, plate: tint of the badge, deep: depth, note: fn(S, x, y) for things stuck
   * on the front, off: true for a dark one whose glass the scene draws itself }
   * Returns the place of the power light.
   */
  R.crt = function (st, s, o) {
    var x0 = s.x - 12, x1 = s.x + s.w + 12, y0 = s.y - 11, y1 = s.y + s.h + 15, xc = (x0 + x1) / 2, col = R.L(o.col || R.BEIGE.hi), deep = o.deep || 185;
    var dark = R.L("#0a0a0c"), plate = R.L(o.plate || "#6e675a"), ly = s.y + s.h + 9;
    st.group();
    st.slab(x0, y0, 0, x1, y1, 32, 7, { col: col, bev: 3, gloss: 0.05, shin: 12, tag: 2, tex: function (S, x, y, z) {
      if (S.face !== 4) return;
      var dx = Math.max(s.x - x, x - s.x - s.w), dy = Math.max(s.y - y, y - s.y - s.h), e = Math.max(dx, dy);
      if (o.off && e < 0) { paint(S, [0.012, 0.014, 0.016]); S.gloss = 0.02; return; }
      if (e < 1) { paint(S, dark); S.gloss = 0.1; return; }
      if (e < 5.6) {
        var q = 0.8;
        if (dx > dy) { S.n[0] = x < s.x ? q : -q; S.n[1] = 0; } else { S.n[0] = 0; S.n[1] = y < s.y ? q : -q; }
        S.n[2] = -0.6; dim(S, 0.72 + e * 0.05); S.glow = o.off ? 0 : 0.85 * (1 - e / 6.4);
        if (Math.abs(dx - dy) < 0.8) dim(S, 0.86);
        return;
      }
      if (e < 6.6) { if (dx > dy ? x > xc : y > s.y + 20) { S.n[0] = dx > dy ? 0.5 : 0; S.n[1] = dx > dy ? 0 : -0.5; S.n[2] = -0.86; } else dim(S, 0.7); return; }
      if (y > ly - 1.5 && y < ly + 4) {
        if (x > s.x + 6 && x < s.x + 34) { if (y < ly - 0.5 || x < s.x + 7) dim(S, 0.6); else if (y > ly && y < ly + 3 && x > s.x + 8 && x < s.x + 32) { paint(S, plate); S.gloss = 0.3; if (y > ly + 1 && y < ly + 2 && Math.floor(x) % 3 && x < s.x + 25) paint(S, col); } return; }
        if (x > s.x + s.w - 15 && x < s.x + s.w - 4) { if (y > ly + 3 || x > s.x + s.w - 5) dim(S, 0.35); else if (y < ly - 0.5 || x < s.x + s.w - 14) dim(S, 1.25); else dim(S, 0.86); return; }
        for (var k = 0; k < 4; k++) { var bx = s.x + 62 + k * 8; if (x > bx && x < bx + 5) { if (y > ly + 1.6) dim(S, 0.4); else if (y > ly - 0.4) dim(S, 0.86); return; } }
      }
      if (y > y1 - 2.4 && y < y1 - 1.4) dim(S, 0.55);
      if (o.note) o.note(S, x, y);
    } });
    st.slab(x0 + 3, y0 + 3, 32, x1 - 3, y1 - 3, 44, 6, { col: scale(col, 0.72), bev: 2, tag: 2 });
    function vents(S, x, y, z) {
      if (S.face >= 4) return;
      var c = S.face >= 2 ? x - xc : y - (y0 + y1) / 2, m = S.face >= 2 ? 56 : 34;
      if (z > 62 && z < 114 && Math.abs(c) < m && Math.abs(c) > 3 && (z - 62) % 8 < 4) dim(S, 0.12);
    }
    st.taper([x0 + 5, y0 + 4, x1 - 5, y1 - 6], 44, [x0 + 10, y0 + 6, x1 - 10, y1 - 8], 122, { col: scale(col, 0.92), bev: 4, tag: 2, tex: vents });
    st.taper([x0 + 11, y0 + 7, x1 - 11, y1 - 9], 122, [xc - 40, y0 + 34, xc + 40, y1 - 30], deep, { col: scale(col, 0.88), bev: 4, tag: 2 });
    if (o.desk) {
      st.group();
      st.cone(xc, 66, y1 - 5, o.desk - 4, 24, 30, { col: scale(col, 0.7), tag: 3 });
      st.cone(xc, 66, o.desk - 4.5, o.desk, 47, 51, { col: scale(col, 0.94), bev: 2.5, tag: 3, gloss: 0.04 });
    }
    return { led: [s.x + s.w - 21, ly + 1], body: [x0, y0, x1, y1] };
  };

  /* a full keyboard; xc is its middle, zf its front edge, u the key pitch */
  R.keyboard = function (st, xc, zf, desk, o) {
    o = o || {};
    var u = o.u || 7, wd = 22.6 * u + 9, dp = 6.7 * u + 9, x0 = xc - wd / 2, col = R.L(o.col || R.BEIGE.hi), key = R.L(o.key || R.BEIGE.key), mod = R.L(o.mod || R.BEIGE.mod);
    var yf = desk - 5, yb = desk - 12, m = (yb - yf) / dp, ink = R.L("#4c4636");
    function top(z) { return yf + m * (z - zf); }
    st.group();
    st.wedge(x0, x0 + wd, zf, zf + dp, yf, yb, desk - 1, { col: col, bev: 1.6, gloss: 0.05, shin: 14, tag: 5, tex: function (S, x, y, z) {
      if (S.face !== 2) { dim(S, 0.8); return; }
      var a = S.u - x0 - 4, b = S.w - zf - 4;
      if (a > -0.6 && a < 15 * u + 0.4 && b > -0.6 && b < 5 * u + 0.4) dim(S, 0.22);
      else if (a > 15.25 * u - 0.6 && a < 18.25 * u + 0.4 && b > -0.6 && b < 5 * u) dim(S, 0.22);
      else if (a > 18.5 * u - 0.6 && b > -0.6 && a < 22.5 * u + 0.4 && b < 5 * u + 0.4) dim(S, 0.22);
    } });
    var x9 = x0 + 4, z9 = zf + 4, count = 0;
    function k(a, row, w, c, dep, leg) {
      var g = 1.1, z0 = z9 + row * u, z1 = z0 + (dep || 1) * u, xa = x9 + a * u, h = hash(++count * 3.7 + xc) * 0.12 + 0.94;
      if (row > 5) { z0 += 3; z1 += 3; }
      var yt = top((z0 + z1) / 2) - 3.4;
      st.wedge(xa + g / 2, xa + w * u - g / 2, z0 + g / 2, z1 - g / 2, yt + 0.35, yt - 0.35, yt + 4, { col: scale(c, h), bev: 1.1, gloss: 0.04, shin: 10, tag: 5, tex: leg ? function (S, x, y, z) {
        if (S.face === 2 && z > z0 + u * 0.45 && z < z1 - 1.4 && x > xa + 1.8 && x < xa + 4) { S.c[0] = S.c[0] * 0.35 + ink[0]; S.c[1] = S.c[1] * 0.35 + ink[1]; S.c[2] = S.c[2] * 0.35 + ink[2]; }
      } : null });
    }
    var i;
    st.group();
    k(0, 6, 1, mod); for (i = 0; i < 12; i++) k(2 + i + Math.floor(i / 4) * 0.5, 6, 1, i > 3 && i < 8 ? mod : key, 1, true);
    for (i = 0; i < 3; i++) k(15.25 + i, 6, 1, mod);
    st.group();
    for (i = 0; i < 13; i++) k(i, 4, 1, key, 1, true); k(13, 4, 2, mod);
    for (i = 0; i < 3; i++) k(15.25 + i, 4, 1, mod); for (i = 0; i < 4; i++) k(18.5 + i, 4, 1, i ? mod : key);
    st.group();
    k(0, 3, 1.5, mod); for (i = 0; i < 12; i++) k(1.5 + i, 3, 1, key, 1, true); k(13.5, 3, 1.5, mod);
    for (i = 0; i < 3; i++) { k(15.25 + i, 3, 1, mod); k(18.5 + i, 3, 1, key, 1, true); } k(21.5, 2, 1, mod, 2);
    st.group();
    k(0, 2, 1.75, mod); for (i = 0; i < 11; i++) k(1.75 + i, 2, 1, key, 1, true); k(12.75, 2, 2.25, mod);
    for (i = 0; i < 3; i++) k(18.5 + i, 2, 1, key, 1, true);
    st.group();
    k(0, 1, 2.25, mod); for (i = 0; i < 10; i++) k(2.25 + i, 1, 1, key, 1, true); k(12.25, 1, 2.75, mod); k(16.25, 1, 1, mod);
    for (i = 0; i < 3; i++) k(18.5 + i, 1, 1, key, 1, true); k(21.5, 0, 1, mod, 2);
    st.group();
    for (i = 0; i < 3; i++) k(i * 1.25, 0, 1.25, mod); k(3.75, 0, 6.25, key); for (i = 0; i < 4; i++) k(10 + i * 1.25, 0, 1.25, mod);
    for (i = 0; i < 3; i++) k(15.25 + i, 0, 1, mod); k(18.5, 0, 2, key); k(20.5, 0, 1, key);
    if (o.cable) { st.group(); st.cable(o.cable, 1.5, { col: "#8d8570", tag: 5 }); }
    var ly = top(zf + dp - 6);
    return { lights: [0, 1, 2].map(function (i) { return [Math.round(st.px(x0 + 4 + (18.9 + i * 1.3) * u, zf + dp - 5)), Math.round(st.py(ly, zf + dp - 5))]; }) };
  };

  R.mouse = function (st, x, z, desk, o) {
    o = o || {};
    var col = R.L(o.col || R.BEIGE.hi);
    st.group();
    if (o.pad) st.box(x - 34, desk - 1.4, z - 28, x + 34, desk, z + 34, { col: o.pad, bev: 0.8, tag: 4, rot: o.rot || 0, tex: o.padTex || null });
    st.ball(x, desk - 1, z, 11, 11, 18, { col: col, gloss: 0.12, shin: 14, tag: 4, tex: function (S, x9, y9, z9) {
      if (z9 > z + 3 && (Math.abs(x9 - x) < 0.6 || z9 < z + 4.6)) dim(S, 0.35);
    } });
    if (o.cable) st.cable(o.cable, 1.1, { col: "#8d8570", tag: 4 });
  };

  /* a tower case: front face at z, x0..x1, top y0. o.disk puts a floppy in the drive; o.bays 1 makes a low one */
  R.tower = function (st, x0, x1, y0, z, desk, o) {
    o = o || {};
    var col = R.L(o.col || R.BEIGE.hi), dk = scale(col, 0.8), out = {}, bays = o.bays || 2, by = desk - (bays > 1 ? 38 : 24), va = bays > 1 ? 27 : 17;
    st.group();
    st.box(x0, y0, z + 4, x1, desk - 2, z + (o.deep || 150), { col: scale(col, 0.9), bev: 2, tag: 6, tex: function (S, x, y, zz) {
      if (S.face === 2 && zz > z + 6 && zz < z + 8) dim(S, 0.4);
    } });
    st.slab(x0 - 0.5, y0 - 0.5, z, x1 + 0.5, desk - 2, z + 6, 3, { col: col, bev: 2, gloss: 0.05, shin: 12, tag: 6, tex: function (S, x, y) {
      if (S.face !== 4) return;
      var yy = desk - y;
      if (yy < va && yy > 5 && x > x0 + 6 && x < x1 - 6 && Math.floor(yy) % 4 < 2) dim(S, 0.2);
      if (o.led7 && x > x1 - 17 && x < x1 - 4 && y > y0 + 44 && y < y0 + 55) paint(S, R.L("#0c0606"));
      if (o.badge && x > x0 + 6 && x < x0 + 13 && y > y0 + 46 && y < y0 + 52) { paint(S, R.L("#9aa2b0")); S.gloss = 0.4; }
    } });
    /* two wide bays, the floppy drive, the power button */
    (bays > 1 ? [0, 1] : [1]).forEach(function (b, i) {
      var y = y0 + 5 + i * 13;
      st.box(x0 + 4, y, z - 1.4, x1 - 4, y + 11.4, z + 2, { col: b && o.cd !== false ? col : dk, bev: 1.2, tag: 6, tex: function (S, x, yy) {
        if (S.face !== 4) return;
        if (b && o.cd !== false) { if (yy > y + 6 && yy < y + 7.4 && x > x0 + 7 && x < x1 - 7) dim(S, 0.12); if (yy > y + 8.2 && yy < y + 10 && x > x1 - 12 && x < x1 - 7) dim(S, 0.4); }
      } });
    });
    var fy = y0 + 7 + bays * 13;
    st.box(x0 + 8, fy, z - 1.2, x1 - 4, fy + 9, z + 2, { col: dk, bev: 1, tag: 6, tex: function (S, x, y) {
      if (S.face !== 4) return;
      if (y > fy + 3 && y < fy + 5.6 && x > x0 + 11 && x < x1 - 11) dim(S, 0.06);
      if (y > fy + 6 && y < fy + 8.4 && x > x1 - 13 && x < x1 - 8) dim(S, 1.3);
      if (y > fy + 8.4 && x > x1 - 13 && x < x1 - 8) dim(S, 0.4);
    } });
    if (o.disk) st.box(x0 + 13, fy + 3.2, z - 6, x1 - 13, fy + 5.2, z + 2, { col: o.disk, bev: 0.7, tag: 6 });
    st.box(x1 - 14, by - 3.5, z - 1.6, x1 - 6, by + 3.5, z + 1, { col: scale(col, 0.95), bev: 1.6, tag: 6 });
    out.power = [Math.round(st.px(x0 + 9, z)), Math.round(st.py(by, z))];
    out.drive = [Math.round(st.px(x0 + 14, z)), Math.round(st.py(by, z))];
    out.floppy = [Math.round(st.px(x0 + 12, z - 1)), Math.round(st.py(fy + 7, z - 1))];
    out.seven = [Math.round(st.px(x1 - 15, z)), Math.round(st.py(y0 + 46, z))];
    return out;
  };

  /* a 3.5 inch disk lying flat, label side up */
  R.floppy = function (st, x, z, y, rot, o) {
    o = o || {};
    var s = o.s || 26, h = s / 2, col = R.L(o.col || "#23273a"), lab = R.L("#ece6d6"), bar = R.L(o.bar || "#c83a2a"), ink = R.L("#2a2a34");
    st.group();
    st.box(x - h, y - 1.5, z - h, x + h, y, z + h, { col: col, bev: 0.8, gloss: 0.1, tag: 8, rot: rot, tex: function (S) {
      if (S.face !== 2) return;
      var a = (S.u - x) / h, b = (S.w - z) / h;
      if (b > 0.32) { if (a > -0.45 && a < 0.5) { paint(S, R.L("#b4bac6")); S.gloss = 0.4; if (a > 0.1 && a < 0.36 && b > 0.44 && b < 0.9) paint(S, col); } }
      else if (a > -0.78 && a < 0.78 && b < 0.16) {
        paint(S, lab);
        if (b > -0.06) paint(S, bar);
        else if (o.n && Math.abs(b + 0.5) < 0.3) { for (var k = 0; k < o.n; k++) if (Math.abs(a + 0.4 - k * 0.3) < 0.09) paint(S, ink); }
        else if (!o.n && ((b * 10 + 20) % 2.6) < 0.9 && a < 0.5) paint(S, ink);
      }
    } });
  };

  /* a sheet or a pile of paper, printed lines on the top one */
  R.paper = function (st, x, z, y, w, d, rot, n, o) {
    o = o || {};
    var c = R.L(o.col || "#efeadd"), ink = R.L(o.ink || "#6a685f");
    st.group();
    for (var k = 0; k < n; k++) (function (k) {
      var r = rot + (n > 1 ? (hash(k * 3.1 + x) - 0.5) * 0.16 : 0), th = o.th || 1, yy = y - k * th, last = k === n - 1, xx = x + (n > 1 ? (hash(k * 5.3 + z) - 0.5) * 4 : 0);
      st.box(xx - w / 2, yy - th, z - d / 2, xx + w / 2, yy, z + d / 2, { col: last ? c : scale(c, 0.72 + hash(k) * 0.2), rot: r, tag: 8, tex: last ? (o.tex || function (S) {
        if (S.face !== 2) return;
        var a = (S.u - xx) / w + 0.5, b = 0.5 - (S.w - z) / d;
        if (a > 0.12 && a < 0.5 + hash(Math.floor(b * 9) + x) * 0.38 && b > 0.1 && b < 0.92 && (b * 9) % 1 < 0.36) { paint(S, ink); }
      }) : null });
    })(k);
  };

  /* long-grained wood for a desk top: a and b are its two colours */
  R.wood = function (a, b, k) {
    var ca = R.L(a), cb = R.L(b);
    return function (S, x, y, z) {
      if (S.face !== 2) { dim(S, 0.7); return; }
      var w = z * 0.9 + Math.sin(x * 0.013 + z * 0.03) * 9 + Math.sin(x * 0.05 + z * 0.11) * 2, g = 0.5 + 0.5 * Math.sin(w * 0.42 + Math.sin(w * 0.13) * 2);
      g = g * 0.7 + 0.3 * hash(Math.floor(w * 1.1) * 3.3);
      S.c[0] = ca[0] + (cb[0] - ca[0]) * g; S.c[1] = ca[1] + (cb[1] - ca[1]) * g; S.c[2] = ca[2] + (cb[2] - ca[2]) * g;
      if (k && (z + 400) % k < 0.9) dim(S, 0.45);
    };
  };

  /* a wall square to the view at depth z, with an optional opening [x0, y0, x1, y1] */
  R.wallZ = function (st, z, x0, y0, x1, y1, win, q) {
    var th = q.th || 14;
    st.group();
    if (!win) { st.box(x0, y0, z, x1, y1, z + th, q); return; }
    st.box(x0, y0, z, win[0], y1, z + th, q); st.box(win[2], y0, z, x1, y1, z + th, q);
    st.box(win[0], y0, z, win[2], win[1], z + th, q); st.box(win[0], win[3], z, win[2], y1, z + th, q);
  };
  /* a side wall at x (side -1 left, 1 right), with an optional opening [z0, y0, z1, y1] */
  R.wallX = function (st, x, side, z0, y0, z1, y1, win, q) {
    var th = q.th || 14, a = side < 0 ? x - th : x, b = side < 0 ? x : x + th;
    st.group();
    if (!win) { st.box(a, y0, z0, b, y1, z1, q); return; }
    st.box(a, y0, z0, b, y1, win[0], q); st.box(a, y0, win[2], b, y1, z1, q);
    st.box(a, y0, win[0], b, win[1], win[2], q); st.box(a, win[3], win[0], b, y1, win[2], q);
  };
  /* does the way from p to l pass through the box b? used for shadows of moving lights */
  R.crosses = function (px, py, pz, lx, ly, lz, b) {
    var lo = 0.01, hi = 1, k, a, c, d;
    d = lx - px; if (d > -1e-6 && d < 1e-6) d = 1e-6; a = (b[0] - px) / d; c = (b[3] - px) / d; if (a > c) { k = a; a = c; c = k; } if (a > lo) lo = a; if (c < hi) hi = c;
    if (lo > hi) return false;
    d = ly - py; if (d > -1e-6 && d < 1e-6) d = 1e-6; a = (b[1] - py) / d; c = (b[4] - py) / d; if (a > c) { k = a; a = c; c = k; } if (a > lo) lo = a; if (c < hi) hi = c;
    if (lo > hi) return false;
    d = lz - pz; if (d > -1e-6 && d < 1e-6) d = 1e-6; a = (b[2] - pz) / d; c = (b[5] - pz) / d; if (a > c) { k = a; a = c; c = k; } if (a > lo) lo = a; if (c < hi) hi = c;
    return lo <= hi;
  };

  /* ---------- the screen: a small buffer with a 3x5 font and window chrome ---------- */
  var GLYPH = {
    A: "25755", B: "65656", C: "34443", D: "65556", E: "74647", F: "74644", G: "34553", H: "55755", I: "72227",
    J: "11152", K: "55655", L: "44447", M: "57755", N: "65555", O: "25552", P: "65644", Q: "25563", R: "65655",
    S: "34216", T: "72222", U: "55557", V: "55552", W: "55775", X: "55255", Y: "55222", Z: "71247",
    "0": "75557", "1": "26227", "2": "61247", "3": "61216", "4": "55711", "5": "74616", "6": "34757", "7": "71122",
    "8": "75757", "9": "75716", ".": "00002", ",": "00024", ":": "02020", "%": "51245", "-": "00700", "/": "11244",
    "(": "12221", ")": "42224", "'": "22000", "?": "61202", "!": "22202", ">": "42124", "<": "12421", "_": "00007",
    "+": "02720", "=": "07070", "[": "32223", "]": "62226", " ": "00000"
  };

  var PERCENT = "1100111010001000101110011";

  R.C = {
    black: [0, 0, 0], white: [255, 255, 255], grey: [170, 170, 170], silver: [192, 192, 192], dark: [128, 128, 128],
    light: [223, 223, 223], dos: [0, 0, 168], cyan: [85, 255, 255], yellow: [255, 255, 85], red: [235, 40, 40],
    green: [70, 220, 70], teal: [0, 128, 128], navy: [0, 0, 128], title: [16, 70, 170], titleHi: [30, 100, 196],
    opt: [30, 60, 200], frag: [60, 200, 200], unmov: [20, 20, 20], folder: [235, 200, 80], folderDk: [170, 130, 30]
  };

  R.screen = function (SW, SH) {
    var S = new Float32Array(SW * SH * 3), C = R.C;
    var s = { w: SW, h: SH, S: S };
    s.put = function (x, y, c) {
      x |= 0; y |= 0;
      if (x < 0 || y < 0 || x >= SW || y >= SH) return;
      var i = (y * SW + x) * 3;
      S[i] = c[0]; S[i + 1] = c[1]; S[i + 2] = c[2];
    };
    s.rect = function (x0, y0, x1, y1, c) { for (var y = y0; y < y1; y++) for (var x = x0; x < x1; x++) s.put(x, y, c); };
    s.text = function (x, y, str, c) {
      str = String(str).toUpperCase();
      for (var i = 0; i < str.length; i++) {
        /* the per cent sign needs five columns to read */
        if (str[i] === "%") { for (var q = 0; q < 25; q++) if (PERCENT[q] === "1") s.put(x + i * 4 + q % 5, y + Math.floor(q / 5), c); x += 2; continue; }
        var g = GLYPH[str[i]] || GLYPH["?"];
        for (var r = 0; r < 5; r++) {
          var bits = g.charCodeAt(r) - 48;
          for (var b = 0; b < 3; b++) if (bits & (4 >> b)) s.put(x + i * 4 + b, y + r, c);
        }
      }
    };
    s.textC = function (cx, y, str, c) { s.text(Math.round(cx - (String(str).length * 4 - 1) / 2), y, str, c); };
    /* the same font at k times the size, for titles */
    s.textK = function (x, y, str, c, k) {
      str = String(str).toUpperCase();
      for (var i = 0; i < str.length; i++) {
        var g = GLYPH[str[i]] || GLYPH["?"];
        for (var r = 0; r < 5; r++) {
          var bits = g.charCodeAt(r) - 48;
          for (var b = 0; b < 3; b++) if (bits & (4 >> b)) s.rect(x + (i * 4 + b) * k, y + r * k, x + (i * 4 + b + 1) * k, y + (r + 1) * k, c);
        }
      }
    };
    s.bevel = function (x0, y0, x1, y1, inset) {
      s.rect(x0, y0, x1, y1, C.silver);
      var a = inset ? C.dark : C.white, b = inset ? C.white : C.dark;
      s.rect(x0, y0, x1, y0 + 1, a); s.rect(x0, y0, x0 + 1, y1, a);
      s.rect(x0, y1 - 1, x1, y1, b); s.rect(x1 - 1, y0, x1, y1, b);
    };
    s.button = function (x0, y0, w, label) { s.bevel(x0, y0, x0 + w, y0 + 9, false); s.textC(x0 + w / 2, y0 + 2, label, C.black); };
    s.window = function (x0, y0, x1, y1, title) {
      s.bevel(x0, y0, x1, y1, false);
      for (var x = x0 + 2; x < x1 - 2; x++) {
        var k = (x - x0) / (x1 - x0);
        var c = [C.title[0] + (C.titleHi[0] - C.title[0]) * k, C.title[1] + (C.titleHi[1] - C.title[1]) * k, C.title[2] + (C.titleHi[2] - C.title[2]) * k];
        for (var y = y0 + 2; y < y0 + 10; y++) s.put(x, y, c);
      }
      s.text(x0 + 4, y0 + 4, title, C.white);
      s.bevel(x1 - 10, y0 + 3, x1 - 3, y0 + 9, false);
      s.text(x1 - 9, y0 + 4, "X", C.black);
    };
    s.desktop = function (clock) {
      s.rect(0, 0, SW, SH, C.teal);
      s.rect(0, SH - 12, SW, SH, C.silver);
      s.rect(0, SH - 12, SW, SH - 11, C.white);
      s.bevel(SW - 28, SH - 11, SW - 3, SH - 2, true);
      s.text(SW - 25, SH - 9, clock, C.black);
    };
    s.folder = function (x, y) {
      s.rect(x, y + 2, x + 13, y + 11, C.folderDk);
      s.rect(x, y, x + 6, y + 2, C.folderDk);
      s.rect(x + 1, y + 4, x + 14, y + 11, C.folder);
    };
    s.sheet = function (x, y) {
      x = Math.round(x); y = Math.round(y);
      s.rect(x, y, x + 5, y + 6, C.white);
      s.put(x + 4, y, C.dark);
      s.rect(x + 1, y + 2, x + 4, y + 3, C.dark);
    };
    s.bar = function (x0, y0, x1, p, segW) {
      s.bevel(x0, y0, x1, y0 + 7, true);
      var segs = Math.floor(p * Math.floor((x1 - x0 - 3) / (segW || 4)));
      for (var k = 0; k < segs; k++) s.rect(x0 + 2 + k * (segW || 4), y0 + 2, x0 + 5 + k * (segW || 4), y0 + 5, C.navy);
    };
    return s;
  };

  /*
   * Put the screen buffer on the tube.
   * level: how lit the tube is (0..1). off: -1 normally, otherwise 0..1 through the switch-off
   * (squash to a line, then a dot). refl: what the glass mirrors, from R.mirror, times rk.
   * Returns the average colour of the four quarters, which lights the room.
   */
  var QA = new Float64Array(12), QN = new Float64Array(4), MASK = null, MW = 0, MH = 0;
  function mask(SW, SH) {
    MASK = new Float32Array(SW * SH); MW = SW; MH = SH;
    for (var y = 0; y < SH; y++) for (var x = 0; x < SW; x++) {
      var ex = Math.abs((x + 0.5) / SW * 2 - 1), ey = Math.abs((y + 0.5) / SH * 2 - 1);
      /* the picture bulges a little: its corners are drawn in and rounded */
      var bx = SW / 2 * (1 - ex) - 1.9 * ey * ey, by = SH / 2 * (1 - ey) - 1.7 * ex * ex;
      var c = Math.min(bx, by), r = 5;
      if (bx < r && by < r) c = r - Math.sqrt((r - bx) * (r - bx) + (r - by) * (r - by));
      MASK[y * SW + x] = clamp01(c + 0.6) * (1 - (ex * ex * ex * ex + ey * ey * ey * ey) * 0.26);
    }
  }
  R.blit = function (px, W, scr, SCR, level, off, refl, rk) {
    var SW = scr.w, SH = scr.h, S = scr.S, k, q;
    if (!MASK || MW !== SW || MH !== SH) mask(SW, SH);
    for (k = 0; k < 12; k++) QA[k] = 0;
    for (var y = 0; y < SH; y++) for (var x = 0; x < SW; x++) {
      var sy = y, vis = true, flat = false; k = level;
      if (off >= 0) {
        if (off < 0.45) {
          var sq = 1 - off / 0.45 * 0.985, cyc = SH / 2;
          sy = Math.round(cyc + (y - cyc) / sq);
          if (sy < 0 || sy >= SH) vis = false;
          k = 1 + off * 2.2;
        } else {
          var qq = (off - 0.45) / 0.55, half = (1 - qq) * SW / 2;
          vis = Math.abs(y - SH / 2) < 1 && Math.abs(x - SW / 2) < Math.max(1, half);
          k = vis ? 2.2 * (1 - qq * 0.6) : 0;
          flat = true;
        }
      }
      var i = y * SW + x, o = ((SCR.y + y) * W + SCR.x + x) * 4, r = 0, g = 0, b = 0, ma = MASK[i];
      if (vis && k > 0 && ma > 0) {
        if (flat) { r = g = b = 230; } else { var si = (sy * SW + x) * 3; r = S[si]; g = S[si + 1]; b = S[si + 2]; }
        var m = k * ((y & 1) ? 0.82 : 1) * ma * 0.94, hot = (r * 0.3 + g * 0.55 + b * 0.15) * m;
        if (hot > 172) m *= (172 + (hot - 172) * 0.45) / hot;
        r *= m; g *= m; b *= m;
      }
      q = (x * 2 < SW ? 0 : 1) + (y * 2 < SH ? 0 : 2);
      QA[q * 3] += r; QA[q * 3 + 1] += g; QA[q * 3 + 2] += b;
      if (refl) { var j = i * 3, dk = 1 - (r * 0.3 + g * 0.55 + b * 0.15) / 190; if (dk > 0) { dk *= dk * rk; r += refl[j] * dk; g += refl[j + 1] * dk; b += refl[j + 2] * dk; } }
      px[o] = r + 7; px[o + 1] = g + 8; px[o + 2] = b + 11; px[o + 3] = 255;
    }
    for (k = 0; k < 12; k++) QA[k] /= SW * SH / 4;
    return QA;
  };

  /*
   * What a bulging glass mirrors of the side of the room the viewer sits on: fn(u, v, out), with
   * u, v from -1 to 1 across the glass and already bent by its curve, fills out with a display colour.
   */
  R.mirror = function (SW, SH, fn) {
    var a = new Float32Array(SW * SH * 3), c = [0, 0, 0];
    for (var y = 0; y < SH; y++) for (var x = 0; x < SW; x++) {
      var u = (x + 0.5) / SW * 2 - 1, v = (y + 0.5) / SH * 2 - 1, d = u * u + v * v, i = (y * SW + x) * 3;
      c[0] = c[1] = c[2] = 0;
      fn(u * (1 + d * 0.28), v * (1 + d * 0.28), c);
      var e = clamp01(Math.min(x, y, SW - 1 - x, SH - 1 - y) / 2);
      a[i] = c[0] * e; a[i + 1] = c[1] * e; a[i + 2] = c[2] * e;
    }
    return a;
  };

  R.dot = function (px, W, x, y, c, s) { var o = (y * W + x) * 4; px[o] = c[0] * s; px[o + 1] = c[1] * s; px[o + 2] = c[2] * s; };

  /* a small lamp two pixels wide */
  R.lamp = function (px, W, p, c, s) { R.dot(px, W, p[0], p[1], c, s); R.dot(px, W, p[0] + 1, p[1], c, s); };

  /* a two-digit seven-segment display, 3x7 per digit */
  var SEG7 = { "0": "1110111", "1": "0010010", "2": "1011101", "3": "1011011", "4": "0111010", "5": "1101011", "6": "1101111", "7": "1010010", "8": "1111111", "9": "1111011" };
  R.seg7 = function (px, W, x0, y0, str, c) {
    for (var d = 0; d < str.length; d++) {
      var s = SEG7[str[d]], x = x0 + d * 5, a;
      if (!s) continue;
      if (s[0] === "1") for (a = 0; a < 3; a++) R.dot(px, W, x + a, y0, c, 0.9);
      if (s[1] === "1") { R.dot(px, W, x, y0 + 1, c, 0.9); R.dot(px, W, x, y0 + 2, c, 0.9); }
      if (s[2] === "1") { R.dot(px, W, x + 2, y0 + 1, c, 0.9); R.dot(px, W, x + 2, y0 + 2, c, 0.9); }
      if (s[3] === "1") for (a = 0; a < 3; a++) R.dot(px, W, x + a, y0 + 3, c, 0.9);
      if (s[4] === "1") { R.dot(px, W, x, y0 + 4, c, 0.9); R.dot(px, W, x, y0 + 5, c, 0.9); }
      if (s[5] === "1") { R.dot(px, W, x + 2, y0 + 4, c, 0.9); R.dot(px, W, x + 2, y0 + 5, c, 0.9); }
      if (s[6] === "1") for (a = 0; a < 3; a++) R.dot(px, W, x + a, y0 + 6, c, 0.9);
    }
  };

  /* is there an event in [t - win, t]? list sorted ascending */
  R.near = function (list, t, win) {
    var lo = 0, hi = list.length - 1;
    if (hi < 0) return false;
    while (lo < hi) { var mid = (lo + hi) >> 1; if (list[mid] < t - win) lo = mid + 1; else hi = mid; }
    return list[lo] <= t && list[lo] >= t - win;
  };

  /*
   * Room tone (fan, mains hum), the tube's whine, and the drive.
   * o: { fan, hum, rain, wind } gains; returns the kit's audio object plus seek(), floppy(), thunk(), zap().
   */
  R.audio = function (o) {
    var AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return null;
    var ctx = new AC();
    var out = ctx.createGain(); out.gain.value = 0.0001; out.connect(ctx.destination);
    var soft = ctx.createBiquadFilter(); soft.type = "lowpass"; soft.frequency.value = 9000; soft.connect(out);
    var len = 4 * ctx.sampleRate;
    var brown = ctx.createBuffer(1, len, ctx.sampleRate), bc = brown.getChannelData(0), last = 0;
    for (var i = 0; i < len; i++) { var wn = Math.random() * 2 - 1; last = (last + 0.03 * wn) / 1.03; bc[i] = last * 3.2; }
    var white = ctx.createBuffer(1, len, ctx.sampleRate), wc = white.getChannelData(0);
    for (var j = 0; j < len; j++) wc[j] = Math.random() * 2 - 1;
    function loop(b) { var s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.start(); return s; }
    function chain(src, nodes, gain) {
      var g = ctx.createGain(); g.gain.value = gain;
      var cur = src;
      nodes.forEach(function (n) { cur.connect(n); cur = n; });
      cur.connect(g); g.connect(soft);
      return g;
    }
    function filt(type, f, q) { var b = ctx.createBiquadFilter(); b.type = type; b.frequency.value = f; if (q) b.Q.value = q; return b; }

    chain(loop(brown), [filt("lowpass", 260)], o.fan === undefined ? 0.11 : o.fan);
    var hum = ctx.createOscillator(); hum.type = "sine"; hum.frequency.value = o.humHz || 118;
    chain(hum, [], o.hum === undefined ? 0.012 : o.hum); hum.start();
    var spin = ctx.createOscillator(); spin.type = "triangle"; spin.frequency.value = 90;
    chain(spin, [], 0.006); spin.start();
    if (o.rain) chain(loop(white), [filt("highpass", 1400), filt("lowpass", 4800)], o.rain);
    if (o.wind) chain(loop(brown), [filt("bandpass", 380, 0.6)], o.wind);

    var whineOsc = ctx.createOscillator(); whineOsc.type = "sine"; whineOsc.frequency.value = 15625;
    var whine = ctx.createGain(); whine.gain.value = 0.0001; whineOsc.connect(whine); whine.connect(out); whineOsc.start();

    function env(g, when, peak, a, d) {
      g.gain.setValueAtTime(0.0001, when);
      g.gain.exponentialRampToValueAtTime(peak, when + a);
      g.gain.exponentialRampToValueAtTime(0.0001, when + d);
    }
    function burst(when, f, q, peak, d) {
      var s = ctx.createBufferSource(); s.buffer = white;
      var bp = filt("bandpass", f, q), g = ctx.createGain();
      env(g, when, peak, 0.002, d);
      s.connect(bp); bp.connect(g); g.connect(soft);
      s.start(when, Math.random() * 3); s.stop(when + d + 0.01);
    }
    function tone(when, f0, f1, type, peak, a, d, lp) {
      var osc = ctx.createOscillator(); osc.type = type;
      osc.frequency.setValueAtTime(f0, when); osc.frequency.exponentialRampToValueAtTime(f1, when + d);
      var g = ctx.createGain(); env(g, when, peak, a, d);
      if (lp) { var l = filt("lowpass", lp); osc.connect(l); l.connect(g); } else osc.connect(g);
      g.connect(soft); osc.start(when); osc.stop(when + d + 0.02);
    }
    /* something going by: noise under a lowpass that opens and closes over d seconds */
    function pass(when, d, peak, f) {
      var s = ctx.createBufferSource(); s.buffer = brown; s.loop = true;
      var l = filt("lowpass", f * 0.4), g = ctx.createGain();
      l.frequency.setValueAtTime(f * 0.4, when); l.frequency.linearRampToValueAtTime(f, when + d * 0.5); l.frequency.linearRampToValueAtTime(f * 0.4, when + d);
      g.gain.setValueAtTime(0.0001, when); g.gain.linearRampToValueAtTime(peak, when + d * 0.5); g.gain.linearRampToValueAtTime(0.0001, when + d);
      s.connect(l); l.connect(g); g.connect(soft); s.start(when); s.stop(when + d + 0.05);
    }
    var a = {
      pass: pass, ctx: ctx, out: out, whine: whine,
      seek: function (when, k) { burst(when, 2200 + k * 1400, 2.2, 0.09 * k, 0.022); tone(when, 160, 70, "sine", 0.05 * k, 0.003, 0.05); },
      floppy: function (when, k) { tone(when, 70 + k * 30, 60 + k * 20, "sawtooth", 0.05, 0.004, 0.09, 600); burst(when, 900, 3, 0.04, 0.03); },
      thunk: function (when) { tone(when, 60, 50, "sine", 0.16, 0.01, 0.7); tone(when, 50, 49, "sawtooth", 0.05, 0.05, 0.9, 300); },
      zap: function (when) { tone(when, 6000, 400, "sine", 0.03, 0.01, 0.4); },
      chirp: function (when, f) { tone(when, f, f * 1.35, "sine", 0.025, 0.01, 0.09); tone(when + 0.11, f * 1.1, f * 0.9, "sine", 0.02, 0.01, 0.08); },
      tone: tone, burst: burst
    };
    return a;
  };

  /* Working out a room takes a moment on a phone, so the page is painted first, with the
     scene's picture in the frame; a page opened in a hidden tab does not wait for paint. */
  R.start = function (fn) {
    var done = false;
    function go() { if (!done) { done = true; fn(); } }
    requestAnimationFrame(function () { setTimeout(go, 30); });
    setTimeout(go, 600);
  };

  window.RetroKit = R;
})();
