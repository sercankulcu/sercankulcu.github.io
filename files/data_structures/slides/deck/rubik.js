/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Rubik küpü simülatörü (Veri Yapıları, Bölüm 14): Türkçe ve İngilizce sayfa bu dosyayı ortak kullanır.
   Her durum bir düğüm, her yüz çevirme bir kenardır.
   2×2×2: bir köşe sabit tutulur, U R F yeter; 3.674.160 durumun hepsi BFS ile gezilir.
   3×3×3: iki uçtan BFS (4 + 4 düzey) sekiz hamleye kadar kesin uzaklığı bulur. */
(function (global) {
  "use strict";

  /* ---------- küp: konumlar ve hamleler ---------- */
  var FACES = { U: [1, 1], D: [1, -1], R: [0, 1], L: [0, -1], F: [2, 1], B: [2, -1] };

  /* v vektörünü ax ekseni çevresinde q çeyrek tur (+: saat yönünün tersi) döndürür */
  function rot(v, ax, q) {
    var b = (ax + 1) % 3, c = (ax + 2) % 3, r = v.slice(), t;
    for (q = ((q % 4) + 4) % 4; q > 0; q--) { t = r[b]; r[b] = -r[c]; r[c] = t; }
    return r;
  }

  function makeCube(n) {
    var L = n === 3 ? [-1, 0, 1] : [-1, 1], pos = [], at = {}, moves = [];
    [1, 0, 2].forEach(function (ax) {
      [1, -1].forEach(function (s) {
        L.forEach(function (i) {
          L.forEach(function (j) {
            var p = [0, 0, 0], m = [0, 0, 0];
            p[ax] = s; p[(ax + 1) % 3] = i; p[(ax + 2) % 3] = j; m[ax] = s;
            at[p + "|" + m] = pos.length;
            pos.push({ p: p, n: m, face: "URF".charAt([1, 0, 2].indexOf(ax)), side: s, colour: [1, 0, 2].indexOf(ax) * 2 + (s < 0 ? 1 : 0) });
          });
        });
      });
    });
    (n === 3 ? "URFDLB" : "URF").split("").forEach(function (f) {
      var ax = FACES[f][0], s = FACES[f][1];
      [["", 1], ["2", 2], ["'", 3]].forEach(function (k) {
        /* from[i]: hamleden sonra i yerinde duran etiketin eski yeri */
        var from = pos.map(function (_, i) { return i; }), q = -s * k[1];
        pos.forEach(function (o, i) { if (o.p[ax] === s) from[at[rot(o.p, ax, q) + "|" + rot(o.n, ax, q)]] = i; });
        moves.push({ name: f + k[0], face: f, ax: ax, side: s, turns: k[1] === 3 ? -1 : k[1], from: from });
      });
    });
    return { n: n, pos: pos, moves: moves, solved: pos.map(function (_, i) { return i; }) };
  }
  function apply(st, m) { return m.from.map(function (i) { return st[i]; }); }
  function byName(cube, name) { return cube.moves.filter(function (m) { return m.name === name; })[0]; }
  function inverse(cube, m) { return byName(cube, m.face + (m.turns === 1 ? "'" : m.turns === 2 ? "2" : "")); }

  /* ---------- 2×2×2: bütün durum uzayında BFS ---------- */
  function makePocket() {
    var cube = makeCube(2), slots = [], where = {}, N = 5040 * 729;
    cube.pos.forEach(function (o, i) {
      if (o.p.join() === "-1,-1,-1") return;
      var k = o.p.join();
      if (!where[k]) { where[k] = { p: o.p, s: [] }; slots.push(where[k]); }
      where[k].s.push(i);
    });
    /* her köşenin üç etiketi aynı dönüş yönünde: U/D etiketi önce */
    slots.forEach(function (c) {
      var ord = c.p[0] * c.p[1] * c.p[2] > 0 ? [1, 2, 0] : [1, 0, 2];
      c.s = ord.map(function (ax) { return c.s.filter(function (i) { return cube.pos[i].n[ax]; })[0]; });
    });
    var piece = [], twist = [];
    slots.forEach(function (c, k) { c.s.forEach(function (i, j) { piece[i] = k; twist[i] = j; }); });
    var fact = [1, 1, 2, 6, 24, 120, 720];
    function rank(p, o) {
      var r = 0, t = 0, i, j, c;
      for (i = 0; i < 7; i++) { c = 0; for (j = i + 1; j < 7; j++) if (p[j] < p[i]) c++; r += c * fact[6 - i]; }
      for (i = 0; i < 6; i++) t = t * 3 + o[i];
      return [r, t];
    }
    function indexOf(st) {
      var a = slots.map(function (c) { return st[c.s[0]]; });
      var r = rank(a.map(function (i) { return piece[i]; }), a.map(function (i) { return twist[i]; }));
      return r[0] * 729 + r[1];
    }
    var pm = [], om = [];
    cube.moves.forEach(function (m) {
      var src = slots.map(function (c) { return piece[m.from[c.s[0]]]; }), add = slots.map(function (c) { return twist[m.from[c.s[0]]]; });
      var P = new Int32Array(5040), O = new Int32Array(729), r, i, k, x, list, p, o, sum;
      for (r = 0; r < 5040; r++) {
        list = [0, 1, 2, 3, 4, 5, 6]; p = []; x = r;
        for (i = 0; i < 7; i++) { k = Math.floor(x / fact[6 - i]); x %= fact[6 - i]; p.push(list.splice(k, 1)[0]); }
        P[r] = rank(src.map(function (s) { return p[s]; }), [0, 0, 0, 0, 0, 0, 0])[0] * 729;
      }
      for (r = 0; r < 729; r++) {
        o = []; x = r; sum = 0;
        for (i = 5; i >= 0; i--) { o[i] = x % 3; sum += o[i]; x = (x - o[i]) / 3; }
        o[6] = (3 - sum % 3) % 3;
        O[r] = rank([0, 1, 2, 3, 4, 5, 6], src.map(function (s, j) { return (o[s] + add[j]) % 3; }))[1];
      }
      pm.push(P); om.push(O);
    });
    function next(i, m) { return pm[m][i / 729 | 0] + om[m][i % 729]; }
    var dist = new Uint8Array(N).fill(255), queue = new Int32Array(N), head = 0, tail = 1, levels = [1];
    dist[queue[0] = indexOf(cube.solved)] = 0;
    return {
      cube: cube, dist: dist, queue: queue, levels: levels, indexOf: indexOf, next: next,
      /* kuyruktaki bir düzeyi boşaltır, bulunan yeni durum sayısını verir */
      step: function () {
        var end = tail, d = levels.length, i, m, j;
        for (; head < end; head++) for (i = queue[head], m = 0; m < 9; m++) if (dist[j = next(i, m)] === 255) { dist[j] = d; queue[tail++] = j; }
        if (tail > end) levels.push(tail - end);
        return tail - end;
      },
      /* i durumundan çözüme en kısa yol: her adımda uzaklığı bir azalan komşu */
      path: function (i) {
        var out = [], m;
        while (dist[i]) { for (m = 0; dist[next(i, m)] !== dist[i] - 1; m++) { /* sonraki komşu */ } out.push(cube.moves[m]); i = next(i, m); }
        return out;
      }
    };
  }

  /* ---------- 3×3×3: iki uçtan BFS ---------- */
  function makeSearch(cube) {
    var near = null, DEEP = 4;
    function key(st) { return String.fromCharCode.apply(null, st); }
    function grow(front, seen, d) {
      var out = [];
      front.forEach(function (st) { cube.moves.forEach(function (m, k) { var t = apply(st, m), s = key(t); if (!seen.has(s)) { seen.set(s, d * 32 + k); out.push(t); } }); });
      return out;
    }
    function build() {
      if (near) return near;
      var f = [cube.solved], d;
      near = { map: new Map([[key(cube.solved), 0]]), levels: [1] };
      for (d = 1; d <= DEEP; d++) { f = grow(f, near.map, d); near.levels.push(f.length); }
      return near;
    }
    function home(st) {
      var out = [], v, m;
      while ((v = near.map.get(key(st))) >= 32) { m = inverse(cube, cube.moves[v % 32]); out.push(m); st = apply(st, m); }
      return out;
    }
    return {
      build: build,
      /* en çok sekiz hamlelik en kısa yol; daha uzaktaysa null */
      find: function (st) {
        build();
        var seen = new Map([[key(st), 0]]), f = [st], d, i, best;
        for (d = 0; d <= DEEP; d++) {
          best = null;
          for (i = 0; i < f.length; i++) { var v = near.map.get(key(f[i])); if (v !== undefined && (!best || v >> 5 < best.d)) best = { d: v >> 5, st: f[i] }; }
          if (best) {
            var back = [], s = best.st, w;
            while ((w = seen.get(key(s))) >= 32) { back.unshift(cube.moves[w % 32]); s = apply(s, inverse(cube, cube.moves[w % 32])); }
            return back.concat(home(best.st));
          }
          if (d < DEEP) f = grow(f, seen, d + 1);
        }
        return null;
      }
    };
  }

  /* Süper çevirme: köşeler çözülü, on iki kenar yerinde ters. En kısa çözümü 20 hamledir (M. Reid, 1995). */
  var SUPERFLIP = "R L U2 F U' D F2 R2 B2 L U2 F' B' U R2 D F2 U R2 U".split(" ");
  /* cube20.org: 0–15 kesin sayılar, 16–20 tahmin */
  var COUNTS3 = [1, 18, 243, 3240, 43239, 574908, 7618438, 100803036, 1332343288, 17596479795, 232248063316, 3063288809012, 40374425656248, 531653418284628, 6989320578825358, 91365146187124313, 1.1e18, 1.2e19, 2.9e19, 1.5e18, 4.9e8];

  /* ---------- dokuz (ya da altı) daire üzerindeki yerler ---------- */
  /* x, y, z eksenlerinin merkezleri: R sağ altta, U üstte, F sol altta */
  var CENTRE = [-30, 90, 210].map(function (a) { a = a * Math.PI / 180; return [Math.cos(a) / Math.sqrt(3), Math.sin(a) / Math.sqrt(3)]; });
  function makeFlat(cube) {
    function radius(c) { return cube.n === 3 ? 1 - .23 * c : 1 - .15 * c; }
    var xy = cube.pos.map(function (o) {
      var ax = o.n[0] ? 0 : o.n[1] ? 1 : 2, a = (ax + 1) % 3, b = (ax + 2) % 3, A = CENTRE[a], B = CENTRE[b], r = radius(o.p[a]), s = radius(o.p[b]);
      var x = (1 + r * r - s * s) / 2, h = Math.sqrt(r * r - x * x), ux = B[0] - A[0], uy = B[1] - A[1], q = [A[0] + ux * x - uy * h, A[1] + uy * x + ux * h], w = [A[0] + ux * x + uy * h, A[1] + uy * x - ux * h], C = CENTRE[ax];
      /* iki kesişimden C'ye yakın olanı artı yüz, uzak olanı eksi yüz */
      var qn = Math.hypot(q[0] - C[0], q[1] - C[1]) < Math.hypot(w[0] - C[0], w[1] - C[1]);
      return (o.side > 0) === qn ? q : w;
    });
    var mid = {};
    cube.pos.forEach(function (o, i) { var k = o.n.join(); mid[k] = mid[k] || [0, 0]; mid[k][0] += xy[i][0] / (cube.n * cube.n); mid[k][1] += xy[i][1] / (cube.n * cube.n); });
    /* 3×3×3: yüz, ortadaki etiketin çevresinde döner */
    if (cube.n === 3) cube.pos.forEach(function (o, i) { if (o.p.join() === o.n.join()) mid[o.n.join()] = xy[i]; });
    function wrap(a) { return Math.atan2(Math.sin(a), Math.cos(a)); }
    return {
      xy: xy, radius: radius, mid: mid,
      /* çeyrek tur sırasında from yerinden to yerine giden etiket (dir +: saat yönünün tersi) */
      between: function (i, j, ax, side, dir, t) {
        var o = cube.pos[i], ring = !o.n[ax], n = [0, 0, 0], C, a, b, d, r;
        n[ax] = side; C = ring ? CENTRE[ax] : mid[n.join()];
        a = Math.atan2(xy[i][1] - C[1], xy[i][0] - C[0]); b = Math.atan2(xy[j][1] - C[1], xy[j][0] - C[0]);
        d = wrap(b - a);
        if (ring && d * dir < 0) d += dir * 2 * Math.PI;
        r = Math.hypot(xy[i][0] - C[0], xy[i][1] - C[1]) * (1 - t) + Math.hypot(xy[j][0] - C[0], xy[j][1] - C[1]) * t;
        return [C[0] + Math.cos(a + d * t) * r, C[1] + Math.sin(a + d * t) * r];
      }
    };
  }

  var CORE = { makeCube: makeCube, apply: apply, byName: byName, inverse: inverse, makePocket: makePocket, makeSearch: makeSearch, makeFlat: makeFlat, SUPERFLIP: SUPERFLIP, COUNTS3: COUNTS3, CENTRE: CENTRE, rot: rot };
  if (typeof module !== "undefined" && module.exports) { module.exports = CORE; return; }

  /* ---------- sayfa ---------- */
  var root = document.querySelector(".ds-rubik");
  if (!root) return;
  var EN = (document.getElementById("ds-sim").getAttribute("lang") || "").indexOf("en") === 0;
  var T = EN ? {
    solved: "Solved. This is the source vertex, at distance 0.", moved: "{m} followed one edge. Distance is now {d}.", movedAtMost: "{m} followed one edge. The solved cube is {a} to {b} moves away.",
    level: "BFS level {k}: {n} new states, {s} visited so far.", done: "BFS finished: {s} states visited. No state is more than 11 moves away.",
    stop3: "Level 4 done: {s} states. The whole graph has about 43 quintillion; at a million states a second it would take over a million years.",
    path: "Shortest path: {p}", undo: "More than 8 moves away, so BFS stops here. Going back the way we came: {p}", shuffled: "Shuffled. Which neighbor is one step closer?",
    far2: "One of the {n} states at distance 11, the greatest there is.", far3: "The superflip: corners solved, all 12 edges flipped. It is exactly 20 moves away.",
    unit: "moves from solved", unit1: "move from solved", at: "Distance {k}: {n} states", about: "Distance {k}: about {n} states", hint: "{t} neighbors: {a} closer, {b} at the same distance, {c} farther.", hintNo: "The distances of the neighbors are not known this far out.",
    cube: "Cube, drag to turn it", quint: " quintillion", loc: "en"
  } : {
    solved: "Çözülmüş küp. Aramanın kaynak düğümü budur, uzaklığı 0.", moved: "{m} ile bir kenar boyunca ilerlendi. Uzaklık şimdi {d}.", movedAtMost: "{m} ile bir kenar boyunca ilerlendi. Çözüm {a} ile {b} hamle arasında uzakta.",
    level: "BFS, {k}. düzey: {n} yeni durum bulundu, toplam {s} durum gezildi.", done: "BFS bitti: {s} durum gezildi. Hiçbir durum çözüme 11 hamleden uzak değil.",
    stop3: "4. düzey bitti: {s} durum. Çizgenin tamamında yaklaşık 43 kentilyon durum var; saniyede bir milyon durumla bile bir milyon yıldan uzun sürerdi.",
    path: "En kısa yol: {p}", undo: "Çözüm 8 hamleden uzak, BFS burada duruyor. Geldiğimiz yoldan dönüyoruz: {p}", shuffled: "Karıştırıldı. Hangi komşu çözüme bir adım daha yakın?",
    far2: "En büyük uzaklık olan 11'deki {n} durumdan biri.", far3: "Süper çevirme: köşeler çözülü, 12 kenarın hepsi yerinde ters. Çözüme tam 20 hamle uzakta.",
    unit: "hamle uzakta", unit1: "hamle uzakta", at: "Uzaklık {k}: {n} durum", about: "Uzaklık {k}: yaklaşık {n} durum", hint: "{t} komşudan {a} tanesi daha yakın, {b} tanesi aynı uzaklıkta, {c} tanesi daha uzak.", hintNo: "Bu kadar uzakta komşuların uzaklığı bilinmiyor.",
    cube: "Küp, sürükleyerek çevrilir", quint: " kentilyon", loc: "tr"
  };
  function say(k, v) { return T[k].replace(/\{(\w)\}/g, function (_, x) { return v[x]; }); }
  function num(n) { return n > 1e18 ? (n / 1e18).toLocaleString(T.loc) + T.quint : n.toLocaleString(T.loc); }
  function show(m) { return m.name.replace("'", "′"); }
  function $(id) { return document.getElementById("ds-rubik-" + id); }

  var calm = global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)");
  var COLOURS = ["#ffffff", "#ffd400", "#d3222f", "#ff7a14", "#17984b", "#1f5fd0"];
  var pocket = null, big = makeCube(3), search = makeSearch(big), flats = { 2: null, 3: makeFlat(big) };
  /* süper çevirmenin yolundaki 21 durum ve uzaklıkları; iki yönde de geçerli */
  var trail = {};
  (function () { var st = big.solved; trail[st.join()] = 0; SUPERFLIP.forEach(function (m, i) { st = apply(st, byName(big, m)); trail[st.join()] = i + 1; }); })();

  var n = 2, cube, flat, state, hist = [], anim = null, token = 0, busy = false, plan = [], dist = 0, upper = 0, view = { a: -.62, b: .52 }, shown = 99, asked = 0;

  function measure(found) {
    if (n === 2) { dist = upper = pocket.dist[pocket.indexOf(state)]; plan = pocket.path(pocket.indexOf(state)); return; }
    var p = found === undefined ? search.find(state) : found, k = trail[state.join()];
    if (p) { plan = p; dist = upper = p.length; hist = p.slice().reverse().map(function (m) { return inverse(big, m); }); return; }
    plan = hist.slice().reverse().map(function (m) { return inverse(big, m); });
    upper = Math.min(20, hist.length); dist = k !== undefined ? k : upper === 9 ? 9 : -1;
    if (dist > 0) upper = dist;
  }
  function remember(m) {
    var last = hist[hist.length - 1], t;
    if (!last || last.face !== m.face) { hist.push(m); return; }
    hist.pop(); t = ((last.turns + m.turns) % 4 + 4) % 4;
    if (t) hist.push(byName(cube, m.face + ["", "", "2", "'"][t]));
  }

  /* ---------- çizim ---------- */
  function fitCanvas(c) {
    var w = c.clientWidth, h = c.clientHeight, k = Math.min(3, (global.devicePixelRatio || 1) * Math.max(1, c.getBoundingClientRect().width / (w || 1)));
    if (c.width !== Math.round(w * k) || c.height !== Math.round(h * k)) { c.width = Math.round(w * k); c.height = Math.round(h * k); }
    var g = c.getContext("2d"); g.setTransform(k, 0, 0, k, 0, 0); g.clearRect(0, 0, w, h);
    return { g: g, w: w, h: h };
  }
  function css(name) { return getComputedStyle(root).getPropertyValue(name).trim(); }
  function drawCube() {
    var c = fitCanvas($("cube")), g = c.g, ca = Math.cos(view.a), sa = Math.sin(view.a), cb = Math.cos(view.b), sb = Math.sin(view.b), S = Math.min(c.w, c.h) * (n === 3 ? .178 : .27), far = 9;
    function cam(v) { var x = v[0] * ca + v[2] * sa, z = -v[0] * sa + v[2] * ca; return [x, v[1] * cb - z * sb, v[1] * sb + z * cb]; }
    function scr(v) { var q = cam(v), k = far / (far - q[2]); return [c.w / 2 + q[0] * S * k, c.h / 2 - q[1] * S * k]; }
    var u = n === 3 ? 1 : .5, L = n === 3 ? [-1, 0, 1] : [-1, 1], cubies = [];
    L.forEach(function (x) { L.forEach(function (y) { L.forEach(function (z) { cubies.push([x, y, z]); }); }); });
    function turn(v, ax, an) { var b = (ax + 1) % 3, e = (ax + 2) % 3, r = v.slice(); r[b] = v[b] * Math.cos(an) - v[e] * Math.sin(an); r[e] = v[b] * Math.sin(an) + v[e] * Math.cos(an); return r; }
    var slices = [cubies], eye = [-sa * cb, sb, ca * cb].map(function (v) { return v * far; });
    if (anim) {
      /* dönen dilim ile kalanı: göze uzak olan önce çizilir */
      var on = cubies.filter(function (p) { return p[anim.ax] === anim.side; }), off = cubies.filter(function (p) { return p[anim.ax] !== anim.side; });
      var cut = (n === 3 ? .5 : 0) * anim.side;
      slices = (eye[anim.ax] - cut) * anim.side > 0 ? [off, on] : [on, off];
    }
    var idx = {};
    cube.pos.forEach(function (o, i) { idx[o.p + "|" + o.n] = i; });
    slices.forEach(function (list) {
      list.map(function (p) {
        var an = anim && p[anim.ax] === anim.side ? anim.angle : 0, mid = p.map(function (v) { return v * u; });
        if (an) mid = turn(mid, anim.ax, an);
        return { p: p, an: an, z: cam(mid)[2], far: Math.hypot(mid[0] - eye[0], mid[1] - eye[1], mid[2] - eye[2]) };
      }).sort(function (a, b) { return b.far - a.far; }).forEach(function (q) {
        for (var ax = 0; ax < 3; ax++) for (var s = -1; s <= 1; s += 2) {
          var nn = [0, 0, 0], b = (ax + 1) % 3, e = (ax + 2) % 3; nn[ax] = s;
          var face = function (w) {
            return [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(function (d) { var v = q.p.map(function (t) { return t * u; }); v[ax] += s * .5; v[b] += d[0] * w; v[e] += d[1] * w; return q.an ? turn(v, anim.ax, q.an) : v; });
          };
          var corner = face(.5), out = q.an ? turn(nn, anim.ax, q.an) : nn;
          if (out[0] * (eye[0] - corner[0][0]) + out[1] * (eye[1] - corner[0][1]) + out[2] * (eye[2] - corner[0][2]) <= 0) continue;
          poly(g, corner.map(scr), "#15181f", "#15181f", 1);
          var i = idx[q.p + "|" + nn];
          if (i !== undefined) poly(g, face(.42).map(scr), shade(COLOURS[cube.pos[state[i]].colour], .86 + .16 * Math.max(0, cam(out)[2] * .6 + cam(out)[1] * .5)), null, 0);
        }
      });
    });
  }
  function poly(g, p, fill, line, w) {
    g.beginPath(); p.forEach(function (q, i) { if (i) g.lineTo(q[0], q[1]); else g.moveTo(q[0], q[1]); }); g.closePath();
    g.fillStyle = fill; g.fill(); if (line) { g.strokeStyle = line; g.lineWidth = w; g.lineJoin = "round"; g.stroke(); }
  }
  function shade(hex, k) { return "rgb(" + [1, 3, 5].map(function (i) { return Math.round(parseInt(hex.substr(i, 2), 16) * Math.min(1, k)); }).join() + ")"; }
  function drawFlat() {
    var c = fitCanvas($("flat")), g = c.g, reach = flat.radius(-1), k = Math.min(c.w / (1 + 2 * reach), c.h / (.866 + 2 * reach)) * .955;
    var line = css("--ds-border"), hot = css("--ds-accent"), text = css("--ds-text") || "#1f2937", L = n === 3 ? [-1, 0, 1] : [-1, 1], r = k * (n === 3 ? .086 : .105);
    function at(p) { return [c.w / 2 + p[0] * k, c.h / 2 + (.144 - p[1]) * k]; }
    CENTRE.forEach(function (C, ax) {
      L.forEach(function (l) {
        var p = at(C), on = anim && anim.ax === ax && anim.side === l;
        g.beginPath(); g.arc(p[0], p[1], flat.radius(l) * k, 0, 7); g.strokeStyle = on ? hot : line; g.lineWidth = on ? 3 : 1.4; g.stroke();
      });
    });
    var label = [];
    cube.pos.forEach(function (o, i) {
      var p = flat.xy[i];
      if (anim && o.p[anim.ax] === anim.side) p = flat.between(i, anim.to[i], anim.ax, anim.side, anim.dir, anim.t);
      p = at(p);
      g.beginPath(); g.arc(p[0], p[1], r, 0, 7); g.fillStyle = COLOURS[cube.pos[state[i]].colour]; g.fill(); g.strokeStyle = "#15181f"; g.lineWidth = 1.3; g.stroke();
    });
    Object.keys(FACES).forEach(function (f) { var m = [0, 0, 0]; m[FACES[f][0]] = FACES[f][1]; label.push([f, at(flat.mid[m.join()])]); });
    g.font = "800 " + Math.round(n === 3 ? r * 1.35 : r * 1.5) + "px system-ui, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
    label.forEach(function (q) { g.fillStyle = n === 3 ? (/[RFB]/.test(q[0]) ? "#fff" : "#15181f") : text; g.fillText(q[0], q[1][0], q[1][1] + 1); });
  }
  function draw() { drawCube(); drawFlat(); }

  /* bir hamle: çeyrek turlar art arda çizilir, sonra durum değişir */
  function play(m, ms) {
    return new Promise(function (ok) {
      if (!ms || (calm && calm.matches)) { state = apply(state, m); draw(); ok(); return; }
      var dir = -m.side * (m.turns < 0 ? -1 : 1), parts = Math.abs(m.turns), quarter = byName(cube, m.face + (m.turns < 0 ? "'" : "")), to = [], my = token, start = null;
      quarter.from.forEach(function (i, j) { to[i] = j; });
      function frame(now) {
        if (my !== token) { anim = null; draw(); ok(); return; }
        if (start === null) start = now;
        var t = Math.min(1, (now - start) / ms), e = t * t * (3 - 2 * t);
        if (t < 1) { anim = { ax: m.ax, side: m.side, dir: dir, to: to, t: e, angle: dir * e * Math.PI / 2 }; draw(); global.requestAnimationFrame(frame); return; }
        state = apply(state, quarter); anim = null;
        if (--parts) { start = now; global.requestAnimationFrame(frame); return; }
        draw(); ok();
      }
      global.requestAnimationFrame(frame);
    });
  }

  /* ---------- yazılar ve düğmeler ---------- */
  function setStatus(t, ok) { var s = $("status"); s.textContent = t; s.classList.toggle("is-ok", !!ok); }
  function counts() { return n === 2 ? pocket.levels : COUNTS3; }
  function info() {
    $("dist").textContent = dist >= 0 ? dist : "9–" + upper;
    $("unit").textContent = dist === 1 ? T.unit1 : T.unit;
    bars();
    var h = $("hint-text"), on = $("hint").checked, near = [0, 0, 0];
    root.querySelectorAll(".ds-rubik__move").forEach(function (b) { b.classList.remove("is-near"); });
    h.hidden = !on;
    if (!on) { asked++; return; }
    if (dist < 0 || dist > 11) { h.textContent = T.hintNo; return; }
    /* 3×3×3'te her komşu ayrı bir aramadır: sayfa donmasın diye sırayla yapılır */
    var list = cube.moves.slice(), my = ++asked, here = state;
    h.textContent = "";
    (function ask() {
      if (my !== asked || here !== state) return;
      do {
        var m = list.shift(), d;
        if (n === 2) d = pocket.dist[pocket.next(pocket.indexOf(here), cube.moves.indexOf(m))]; else { d = search.find(apply(here, m)); d = d ? d.length : 9; }
        near[d < dist ? 0 : d === dist ? 1 : 2]++;
        if (d < dist) root.querySelector('[data-move="' + m.name + '"]').classList.add("is-near");
      } while (n === 2 && list.length);
      if (list.length) { setTimeout(ask, 0); return; }
      h.textContent = say("hint", { t: cube.moves.length, a: near[0], b: near[1], c: near[2] });
    })();
  }
  function bars() {
    var c = counts(), box = $("bars"), top = Math.log10(Math.max.apply(null, c)) + .4;
    if (box.children.length !== c.length || box.dataset.n !== String(n)) {
      box.dataset.n = n; box.innerHTML = "";
      c.forEach(function (v, k) { var b = document.createElement("div"), i = document.createElement("i"), s = document.createElement("span"); i.style.height = Math.round((Math.log10(v) + .4) / top * 68) + "px"; s.textContent = k; b.appendChild(i); b.appendChild(s); b.title = say(n === 3 && k > 15 ? "about" : "at", { k: k, n: num(v) }); box.appendChild(b); });
    }
    Array.prototype.forEach.call(box.children, function (b, k) { b.className = (k > shown ? "is-off" : "") + (k === dist && shown > 90 ? " is-here" : ""); });
    var k = shown < 90 ? shown : dist;
    $("count").textContent = k < 0 ? "" : say(n === 3 && k > 15 ? "about" : "at", { k: k, n: num(c[k]) });
  }
  function lock(on) {
    busy = on;
    root.querySelectorAll(".ds-rubik__move, #ds-rubik-shuffle, #ds-rubik-far, #ds-rubik-bfs").forEach(function (b) { b.disabled = on; });
    $("step").disabled = on || !plan.length; $("solve").disabled = !on && !plan.length;
    $("solve").textContent = on ? $("solve").dataset.stop : $("solve").dataset.go;
  }
  function settle(text, ok) { info(); lock(false); if (text) setStatus(text, ok); }
  function wait(ms) { return new Promise(function (ok) { setTimeout(ok, ms); }); }

  function turnBy(m, ms) {
    lock(true);
    return play(m, ms).then(function () { if (n === 3) remember(m); });
  }
  function moveClick(m) {
    if (busy) return;
    turnBy(m, 260).then(function () {
      measure();
      settle(!plan.length ? T.solved : dist >= 0 ? say("moved", { m: show(m), d: dist }) : say("movedAtMost", { m: show(m), a: 9, b: upper }), !plan.length);
    });
  }
  function names(p) { return p.map(show).join(" "); }
  function solve(all) {
    if (busy || !plan.length) return;
    var my = ++token, rest = plan.slice(), exact = dist >= 0, text = say(exact ? "path" : "undo", { p: names(rest) });
    setStatus(text);
    (function go() {
      turnBy(rest.shift(), 300).then(function () {
        if (exact) { dist = upper = rest.length; plan = rest.slice(); if (n === 3) hist = plan.slice().reverse().map(function (m) { return inverse(big, m); }); }
        else measure();
        if (!rest.length) { measure(); settle(T.solved, true); return; }
        if (!all || my !== token) { settle(text); return; }
        info(); setTimeout(go, calm && calm.matches ? 350 : 110);
      });
    })();
  }
  function jump(list, text) { token++; anim = null; state = cube.solved; hist = []; list.forEach(function (m) { state = apply(state, m); if (n === 3) remember(m); }); measure(); draw(); settle(text); }
  function shuffle() {
    if (busy) return;
    var list = [], m, k = n === 2 ? 25 : 8;
    while (list.length < k) { m = cube.moves[Math.random() * cube.moves.length | 0]; if (!list.length || list[list.length - 1].ax !== m.ax) list.push(m); }
    jump(list, T.shuffled);
  }
  function farthest() {
    if (busy) return;
    if (n === 3) { jump(SUPERFLIP.map(function (m) { return byName(big, m); }), T.far3); return; }
    var c = pocket.levels[11], i = pocket.queue[pocket.queue.length - 1 - (Math.random() * c | 0)];
    jump(pocket.path(i).reverse().map(function (m) { return inverse(cube, m); }), say("far2", { n: num(c) }));
  }
  /* aramayı düzey düzey gösterir */
  function replay() {
    if (busy) return;
    var c = n === 2 ? pocket.levels : search.build().levels, k = 0, sum = 0, my = ++token;
    lock(true); shown = 0;
    (function go() {
      if (my !== token || k === c.length) { shown = 99; settle(my !== token ? null : say(n === 2 ? "done" : "stop3", { s: num(sum) }), true); return; }
      sum += c[k]; shown = k; bars(); setStatus(say("level", { k: k, n: num(c[k]), s: num(sum) })); k++;
      wait(n === 2 ? 420 : 700).then(go);
    })();
  }
  function pick(k) {
    token++; anim = null; n = k; shown = 99;
    if (n === 2 && !pocket) { pocket = makePocket(); while (pocket.step()) { /* sonraki düzey */ } flats[2] = makeFlat(pocket.cube); }
    cube = n === 2 ? pocket.cube : big; flat = flats[n];
    root.querySelectorAll("[data-n]").forEach(function (b) { var on = b.dataset.n === String(n); b.classList.toggle("is-primary", on); b.setAttribute("aria-pressed", on); });
    var box = $("moves"); box.innerHTML = ""; box.classList.toggle("is-big", n === 3);
    cube.moves.forEach(function (m) { var b = document.createElement("button"); b.type = "button"; b.className = "ds-rubik__move"; b.dataset.move = m.name; b.textContent = show(m); b.addEventListener("click", function () { moveClick(m); }); box.appendChild(b); });
    jump([], T.solved);
  }

  root.querySelectorAll("[data-n]").forEach(function (b) { b.addEventListener("click", function () { if (b.dataset.n !== String(n)) pick(Number(b.dataset.n)); }); });
  $("shuffle").addEventListener("click", shuffle);
  $("far").addEventListener("click", farthest);
  $("bfs").addEventListener("click", replay);
  $("step").addEventListener("click", function () { solve(false); });
  $("solve").addEventListener("click", function () { if (busy) token++; else solve(true); });
  $("hint").addEventListener("change", info);

  /* küpü sürükleyerek çevirme */
  var drag = null, cv = $("cube");
  cv.setAttribute("aria-label", T.cube);
  cv.addEventListener("pointerdown", function (e) { drag = [e.clientX, e.clientY, view.a, view.b]; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener("pointermove", function (e) { if (!drag) return; view.a = drag[2] + (e.clientX - drag[0]) * .01; view.b = Math.max(-1.3, Math.min(1.3, drag[3] + (e.clientY - drag[1]) * .01)); if (!anim) drawCube(); });
  ["pointerup", "pointercancel"].forEach(function (k) { cv.addEventListener(k, function () { drag = null; }); });
  cv.addEventListener("keydown", function (e) {
    var d = { ArrowLeft: [-.2, 0], ArrowRight: [.2, 0], ArrowUp: [0, -.2], ArrowDown: [0, .2] }[e.key];
    if (!d) return;
    e.preventDefault(); view.a += d[0]; view.b = Math.max(-1.3, Math.min(1.3, view.b + d[1])); if (!anim) drawCube();
  });
  if (global.ResizeObserver) { var ro = new ResizeObserver(function () { if (!anim) draw(); }); ro.observe(cv); ro.observe($("flat")); }
  global.addEventListener("resize", function () { if (!anim) draw(); });
  new MutationObserver(function () { if (!anim) draw(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  pick(2);
  shuffle();
  root.setAttribute("data-ready", "1");
})(typeof window === "undefined" ? globalThis : window);
