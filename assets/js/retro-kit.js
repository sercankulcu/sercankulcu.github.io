/*
 * Shared pieces of the old-computer /art/ scenes (Disk Check, Defragmenting, Copying):
 * a room layer with materials, a beige CRT, a 3x5 screen font, window chrome,
 * the tube itself (scanlines, glass, switch-off), light spilling from the screen,
 * and the room tone with drive seeks. Each scene keeps its own room and story.
 */
(function () {
  "use strict";

  var A = window.ArtKit;
  var hex = A.hex, hash = A.hash;
  var R = {};

  R.M = { NONE: 0, WALL: 1, DESK: 2, PLASTIC: 3, WINDOW: 4, DARK: 5, BEZEL: 6, GLASS: 7 };

  function mix(a, b, k) { return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; }
  function scale(c, k) { return [c[0] * k, c[1] * k, c[2] * k]; }
  R.mix = mix; R.scale = scale;

  /* ---------- the room: drawn once into a base layer with a material per pixel ---------- */
  R.room = function (W, H) {
    var base = new Float32Array(W * H * 3), mat = new Uint8Array(W * H);
    var o = { W: W, H: H, base: base, mat: mat };
    o.put = function (x, y, c, m) {
      x |= 0; y |= 0;
      if (x < 0 || y < 0 || x >= W || y >= H) return;
      var i = y * W + x;
      base[i * 3] = c[0]; base[i * 3 + 1] = c[1]; base[i * 3 + 2] = c[2];
      if (m !== undefined) mat[i] = m;
    };
    o.add = function (x, y, c, k) {
      x |= 0; y |= 0;
      if (x < 0 || y < 0 || x >= W || y >= H) return;
      var i = (y * W + x) * 3;
      base[i] += c[0] * k; base[i + 1] += c[1] * k; base[i + 2] += c[2] * k;
    };
    o.mul = function (x, y, k) {
      x |= 0; y |= 0;
      if (x < 0 || y < 0 || x >= W || y >= H) return;
      var i = (y * W + x) * 3;
      base[i] *= k; base[i + 1] *= k; base[i + 2] *= k;
    };
    o.rect = function (x0, y0, x1, y1, c, m) { for (var y = y0; y < y1; y++) for (var x = x0; x < x1; x++) o.put(x, y, c, m); };
    o.vgrad = function (x0, y0, x1, y1, a, b, m) {
      for (var y = y0; y < y1; y++) { var c = mix(a, b, (y - y0) / Math.max(1, y1 - y0 - 1)); for (var x = x0; x < x1; x++) o.put(x, y, c, m); }
    };
    o.roundBox = function (x0, y0, x1, y1, r, fn) {
      for (var y = y0; y < y1; y++) for (var x = x0; x < x1; x++) {
        var dx = Math.max(x0 + r - x - 0.5, 0, x - (x1 - r) + 0.5), dy = Math.max(y0 + r - y - 0.5, 0, y - (y1 - r) + 0.5);
        if (dx * dx + dy * dy > r * r) continue;
        fn(x, y);
      }
    };
    o.ellipse = function (cx, cy, rx, ry, fn) {
      for (var y = Math.floor(cy - ry); y <= Math.ceil(cy + ry); y++) for (var x = Math.floor(cx - rx); x <= Math.ceil(cx + rx); x++) {
        var ex = (x + 0.5 - cx) / rx, ey = (y + 0.5 - cy) / ry;
        if (ex * ex + ey * ey <= 1) fn(x, y, ex, ey);
      }
    };
    o.grain = function (x0, y0, x1, y1, amp, seed) {
      for (var y = y0; y < y1; y++) for (var x = x0; x < x1; x++) {
        var n = (hash(x * 7.13 + y * 91.7 + (seed || 0)) - 0.5) * amp;
        o.add(x, y, [1, 1, 1], n);
      }
    };
    return o;
  };

  R.BEIGE = { hi: hex("#d6cbb0"), mid: hex("#b9ae95"), lo: hex("#857b66"), dk: hex("#5e5647"), key: hex("#cbc1a8"), keyHi: hex("#ddd3ba"), keyLo: hex("#a39a82") };

  /*
   * A beige CRT seen from the front, built around its screen rectangle.
   * o: { side: pixels of right side face (0 for none), stand: true/false, tone: 0..1 darker }
   * Returns the screen rect and where its power LED sits.
   */
  R.monitor = function (room, sx, sy, sw, sh, o) {
    o = o || {};
    var B = R.BEIGE, M = R.M, put = room.put, x, y;
    var tone = o.tone || 0;
    function T(c) { return scale(c, 1 - tone); }
    var x0 = sx - 12, x1 = sx + sw + 12, y0 = sy - 11, y1 = sy + sh + 13;
    var side = o.side === undefined ? 6 : o.side;
    for (y = y0 + 4; y < y1 - 4; y++) for (x = x1; x < x1 + side; x++) {
      if (y < y0 + 4 + (x - x1) * 0.6 || y > y1 - 4 - (x - x1) * 0.6) continue;
      put(x, y, T(mix(B.lo, B.dk, (x - x1) / Math.max(1, side))), M.PLASTIC);
    }
    room.roundBox(x0, y0, x1 + 1, y1, 6, function (px, py) {
      var c = mix(B.hi, B.mid, Math.min(1, (py - y0) / 30));
      if (py > y1 - 20) c = mix(B.mid, B.lo, (py - (y1 - 20)) / 20);
      if (px < x0 + 3) c = mix(c, B.hi, 0.4);
      if (px > x1 - 3) c = mix(c, B.lo, 0.5);
      put(px, py, T(c), M.BEZEL);
    });
    for (y = sy - 4; y < sy + sh + 4; y++) for (x = sx - 4; x < sx + sw + 4; x++) {
      var e = Math.min(x - (sx - 4), sx + sw + 3 - x, y - (sy - 4), sy + sh + 3 - y);
      if (e > 3) continue;
      var lit = (x - sx) + (y - sy) < (sx + sw - x) + (sy + sh - y) ? 0.72 : 1.05;
      put(x, y, T(scale(mix(B.lo, B.mid, e / 3), lit)), M.BEZEL);
    }
    room.rect(sx - 1, sy - 1, sx + sw + 1, sy + sh + 1, hex("#08090c"), M.NONE);
    var cy = sy + sh + 5;
    room.rect(sx + 8, cy, sx + 38, cy + 5, T(hex("#a2977f")), M.BEZEL);
    room.rect(sx + 9, cy + 1, sx + 37, cy + 4, T(hex("#958a73")), M.BEZEL);
    room.rect(sx + sw - 15, cy - 1, sx + sw - 4, cy + 6, T(B.lo), M.BEZEL);
    room.rect(sx + sw - 14, cy, sx + sw - 5, cy + 5, T(hex("#a89d85")), M.BEZEL);
    for (var k = 0; k < 7; k++) room.rect(sx + sw / 2 - 22 + k * 7, y0 + 2, sx + sw / 2 - 18 + k * 7, y0 + 3, T(hex("#9c927b")), M.BEZEL);
    var cx = sx + sw / 2;
    if (o.stand !== false) {
      room.rect(Math.round(cx - 18), y1, Math.round(cx + 19), y1 + 5, T(hex("#9d937c")), M.PLASTIC);
      room.rect(Math.round(cx - 18), y1, Math.round(cx + 19), y1 + 1, T(hex("#7b725f")), M.PLASTIC);
      room.ellipse(cx, y1 + 8, 41, 4.2, function (px, py, ex, ey) { put(px, py, T(mix(B.hi, B.lo, (ey + 1) / 2)), M.PLASTIC); });
      for (x = Math.round(cx - 40); x < cx + 42; x++) room.mul(x, y1 + 12, 0.5);
    }
    return { x: sx, y: sy, w: sw, h: sh, led: [sx + sw - 20, cy + 2], body: [x0, y0, x1 + side, y1] };
  };

  /* a keyboard as a trapezoid with four rows of keys and a space bar */
  R.keyboard = function (room, x0, x1, y0, k) {
    var B = R.BEIGE, M = R.M, t = k || 1, y, x, r;
    function T(c) { return scale(c, t); }
    for (y = y0; y < y0 + 20; y++) {
      var l = Math.round(x0 - (y - y0) * 0.35), rr = Math.round(x1 + (y - y0) * 0.35);
      for (x = l; x < rr; x++) room.put(x, y, T(y < y0 + 2 ? B.hi : (y > y0 + 17 ? B.lo : hex("#a89e86"))), M.PLASTIC);
    }
    for (r = 0; r < 4; r++) {
      var ky = y0 + 3 + r * 4, kl = Math.round(x0 + 3 - (ky - y0) * 0.35) + (r % 2) * 2, kr = Math.round(x1 - 3 + (ky - y0) * 0.35);
      var mid = (x0 + x1) / 2;
      for (x = kl; x + 5 <= kr; x += 7) {
        if (r === 3 && x > mid - 32 && x < mid + 28) continue;
        room.rect(x, ky, x + 6, ky + 3, T(B.key), M.PLASTIC);
        room.rect(x, ky, x + 6, ky + 1, T(B.keyHi), M.PLASTIC);
        room.rect(x, ky + 2, x + 6, ky + 3, T(B.keyLo), M.PLASTIC);
      }
    }
    var m2 = Math.round((x0 + x1) / 2);
    room.rect(m2 - 31, y0 + 15, m2 + 28, y0 + 18, T(B.key), M.PLASTIC);
    room.rect(m2 - 31, y0 + 15, m2 + 28, y0 + 16, T(B.keyHi), M.PLASTIC);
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

  R.C = {
    black: [0, 0, 0], white: [255, 255, 255], grey: [170, 170, 170], silver: [192, 192, 192], dark: [128, 128, 128],
    light: [223, 223, 223], dos: [0, 0, 168], cyan: [85, 255, 255], yellow: [255, 255, 85], red: [235, 40, 40],
    green: [70, 220, 70], teal: [0, 128, 128], navy: [0, 0, 128], title: [16, 70, 170], titleHi: [40, 130, 220],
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
   * Put the screen buffer on the tube. level: how lit the tube is (0..1).
   * off: -1 normally, otherwise 0..1 through the switch-off (squash to a line, then a dot).
   * Returns the average colour, which lights the room.
   */
  R.blit = function (px, W, scr, SCR, level, off) {
    var SW = scr.w, SH = scr.h, S = scr.S, sum0 = 0, sum1 = 0, sum2 = 0;
    for (var y = 0; y < SH; y++) for (var x = 0; x < SW; x++) {
      var sy = y, k = level, vis = true, flat = false;
      if (off >= 0) {
        if (off < 0.45) {
          var sq = 1 - off / 0.45 * 0.985, cyc = SH / 2;
          sy = Math.round(cyc + (y - cyc) / sq);
          if (sy < 0 || sy >= SH) vis = false;
          k = 1 + off * 2.2;
        } else {
          var q = (off - 0.45) / 0.55, half = (1 - q) * SW / 2;
          vis = Math.abs(y - SH / 2) < 1 && Math.abs(x - SW / 2) < Math.max(1, half);
          k = vis ? 2.2 * (1 - q * 0.6) : 0;
          flat = true;
        }
      }
      var o = ((SCR.y + y) * W + SCR.x + x) * 4, r = 0, g = 0, b = 0;
      if (vis && k > 0) {
        if (flat) { r = g = b = 230; } else { var si = (sy * SW + x) * 3; r = S[si]; g = S[si + 1]; b = S[si + 2]; }
        var scan = (y & 1) ? 0.8 : 1;
        var ex = (x - SW / 2) / (SW / 2), ey = (y - SH / 2) / (SH / 2);
        var m = k * scan * (1 - (ex * ex * ex * ex + ey * ey * ey * ey) * 0.35) * 0.92;
        var hot = (r * 0.3 + g * 0.55 + b * 0.15) * m;
        if (hot > 165) m *= (165 + (hot - 165) * 0.45) / hot;
        r *= m; g *= m; b *= m;
      }
      var gl = Math.max(0, 1 - Math.abs((x - y * 0.9) - 20) / 26) * 9;
      var cr = Math.min(1, Math.min(x, SW - 1 - x, y, SH - 1 - y) / 3);
      px[o] = (r + gl * 0.8 + 6) * cr + 4; px[o + 1] = (g + gl * 0.9 + 7) * cr + 4; px[o + 2] = (b + gl + 10) * cr + 6; px[o + 3] = 255;
      sum0 += r; sum1 += g; sum2 += b;
    }
    var n = SW * SH;
    return [sum0 / n, sum1 / n, sum2 / n];
  };

  /*
   * Room pixels: the base layer dimmed by ambient light per material, plus light from the screen.
   * o: { amb: [per material], k: [per material], spread: [rx, ryDown, ryUp], gain }
   */
  R.light = function (px, room, SCR, avg, o) {
    var W = room.W, H = room.H, base = room.base, mat = room.mat;
    var cx = SCR.x + SCR.w / 2, cy = SCR.y + SCR.h / 2, sp = o.spread || [82, 64, 110], gain = o.gain || 1.25;
    var ar = avg[0] * gain, ag = avg[1] * gain, ab = avg[2] * gain;
    for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
      if (y >= SCR.y && y < SCR.y + SCR.h && x >= SCR.x && x < SCR.x + SCR.w) continue;
      var i = y * W + x, m = mat[i], b3 = i * 3, q = i * 4;
      var am = o.amb[m], r = base[b3] * am, g = base[b3 + 1] * am, b = base[b3 + 2] * am;
      if (m) {
        var dx = (x - cx) / sp[0], dy = (y - cy) / (y > cy ? sp[1] : sp[2]);
        var f = o.k[m] / (1 + (dx * dx + dy * dy) * 2.2);
        if (m === R.M.BEZEL) {
          var e = Math.min(Math.abs(x - SCR.x), Math.abs(x - SCR.x - SCR.w), Math.abs(y - SCR.y), Math.abs(y - SCR.y - SCR.h));
          f = 0.07 + Math.max(0, 1 - e / 6) * 0.42;
        }
        r += ar * f; g += ag * f; b += ab * f;
      }
      px[q] = r; px[q + 1] = g; px[q + 2] = b; px[q + 3] = 255;
    }
  };

  R.dot = function (px, W, x, y, c, s) { var o = (y * W + x) * 4; px[o] = c[0] * s; px[o + 1] = c[1] * s; px[o + 2] = c[2] * s; };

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
    var a = {
      ctx: ctx, out: out, whine: whine,
      seek: function (when, k) { burst(when, 2200 + k * 1400, 2.2, 0.09 * k, 0.022); tone(when, 160, 70, "sine", 0.05 * k, 0.003, 0.05); },
      floppy: function (when, k) { tone(when, 70 + k * 30, 60 + k * 20, "sawtooth", 0.05, 0.004, 0.09, 600); burst(when, 900, 3, 0.04, 0.03); },
      thunk: function (when) { tone(when, 60, 50, "sine", 0.16, 0.01, 0.7); tone(when, 50, 49, "sawtooth", 0.05, 0.05, 0.9, 300); },
      zap: function (when) { tone(when, 6000, 400, "sine", 0.03, 0.01, 0.4); },
      chirp: function (when, f) { tone(when, f, f * 1.35, "sine", 0.025, 0.01, 0.09); tone(when + 0.11, f * 1.1, f * 0.9, "sine", 0.02, 0.01, 0.08); },
      tone: tone, burst: burst
    };
    return a;
  };

  window.RetroKit = R;
})();
