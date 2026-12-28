/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Bölüm 1: en yakın nokta çifti simülatörü (Türkçe ve İngilizce sayfaların ortak betiği). */
(function () {
"use strict";

/* ---- hesap ---- */
var GX = 100, GY = 88;
/* bir çiftin uzaklığı; sayaç yalnız burada artar */
function dist(p, q, c) {
  c.dist++;
  return Math.sqrt((p.x - q.x) * (p.x - q.x) + (p.y - q.y) * (p.y - q.y));
}
function brute(pts, c, see) {
  var best = Infinity, pair = null, i, j, r;
  for (i = 0; i < pts.length; i++) for (j = i + 1; j < pts.length; j++) {
    r = dist(pts[i], pts[j], c);
    if (r < best) { best = r; pair = [pts[i], pts[j]]; }
    if (see) see(pts[i], pts[j], r, best, pair);
  }
  return { d: best, pair: pair };
}
/* Ders notundaki enYakin(X, Y). ev verilirse her adım kaydedilir; c.follow bir noktanın şeritte
   karşılaştırıldığı en çok takipçi sayısı, c.visit listelerde gezilen nokta sayısıdır. */
function solve(X, Y, c, ev, lo, depth) {
  var n = X.length, mid = Math.floor(n / 2), node = null, out, i, j, r, k;
  if (ev) {
    node = { lo: lo, hi: lo + n, depth: depth, id: c.nodes++ };
    ev({ t: "call", node: node, line: 1 });
  }
  if (n <= 3) {
    out = brute(X, c, ev && function (a, b, r, best, pair) { ev({ t: "base", node: node, line: 2, a: a, b: b, r: r, d: best, pair: pair }); });
    if (ev) ev({ t: "ret", node: node, line: 2, base: true, d: out.d, pair: out.pair });
    return out;
  }
  var m = X[mid], left = new Set(X.slice(0, mid)), YL = [], YR = [];
  for (i = 0; i < n; i++) { c.visit++; (left.has(Y[i]) ? YL : YR).push(Y[i]); }
  if (ev) ev({ t: "split", node: node, line: 3, m: m });
  var A = solve(X.slice(0, mid), YL, c, ev, lo, depth + 1);
  if (ev) ev({ t: "back", node: node, line: 4, m: m, dl: A.d, d: A.d, pair: A.pair });
  var B = solve(X.slice(mid), YR, c, ev, lo + mid, depth + 1);
  if (ev) ev({ t: "back", node: node, line: 5, m: m, dl: A.d, dr: B.d, d: B.d, pair: B.pair });
  var d = Math.min(A.d, B.d), pair = A.d <= B.d ? A.pair : B.pair;
  if (ev) ev({ t: "min", node: node, line: 6, m: m, dl: A.d, dr: B.d, d: d, pair: pair });
  var s = [];
  for (i = 0; i < n; i++) { c.visit++; if (Math.abs(Y[i].x - m.x) < d) s.push(Y[i]); }
  if (ev) ev({ t: "strip", node: node, line: 9, m: m, w: d, d: d, pair: pair, s: s });
  var w = d;
  for (i = 0; i < s.length; i++) {
    if (ev) ev({ t: "pick", node: node, line: 11, m: m, w: w, d: d, pair: pair, s: s, i: i });
    for (j = i + 1, k = 0; j < s.length && s[j].y - s[i].y < d; j++) {
      r = dist(s[i], s[j], c); k++;
      var better = r < d;
      if (better) { d = r; pair = [s[i], s[j]]; }
      if (k > c.follow) c.follow = k;
      if (ev) ev({ t: "cmp", node: node, line: 14, m: m, w: w, d: d, pair: pair, s: s, i: i, j: j, r: r, better: better, k: k });
    }
    if (ev) ev({ t: "stop", node: node, line: 13, m: m, w: w, d: d, pair: pair, s: s, i: i, j: j, k: k, end: j >= s.length });
  }
  if (ev) ev({ t: "ret", node: node, line: 16, m: m, d: d, pair: pair });
  return { d: d, pair: pair };
}
function counter() { return { dist: 0, visit: 0, follow: 0, nodes: 0 }; }
function order(pts) {
  return { X: pts.slice().sort(function (a, b) { return a.x - b.x; }), Y: pts.slice().sort(function (a, b) { return a.y - b.y; }) };
}
function run(pts, ev) {
  var c = counter(), o = order(pts), r;
  var tell = ev && function (e) { e.count = c.dist; e.follow = c.follow; ev(e); };
  if (ev) tell({ t: "sort", line: 0 });
  r = solve(o.X, o.Y, c, tell, 0, 0);
  if (ev) tell({ t: "end", line: 16, d: r.d, pair: r.pair });
  return { d: r.d, pair: r.pair, dist: c.dist, visit: c.visit, follow: c.follow, X: o.X, Y: o.Y };
}
/* tohumlu rastgele sayı: aynı tohum aynı noktaları verir */
function seeded(a) {
  return function () {
    a = (a + 0x6D2B79F5) | 0;
    var t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
/* şerit için zor girdi: yarım satır kaydırılmış iki dikey sütun. Sütun içinde x'ler neredeyse eşittir ve
   y ile ilgisizdir; bu yüzden her düzeyde noktaların çoğu şeride düşer. */
function columns(n, R, s, w, slack, whole) {
  var p = [], i, j, t, x0 = (GX - w - slack) / 2, y0 = Math.max(1, (GY - s * (n - 1)) / 2);
  for (i = 0; i < n; i++) {
    p.push({ x: x0 + (i % 2) * w + R() * slack, y: y0 + i * s });
    if (whole) { p[i].x = Math.round(p[i].x); p[i].y = Math.round(p[i].y); }
  }
  for (i = n - 1; i > 0; i--) { j = Math.floor(R() * (i + 1)); t = p[i]; p[i] = p[j]; p[j] = t; }
  return p;
}
/* tam sayı ızgarasında yuvarlama düzeni bozar: denenen dizilişlerden en çok uzaklık hesaplatanı alınır */
function hardest(n, R) {
  var top = Math.min(12, (GY - 3) / (n - 1)), best = null, most = -1, i, s, p, k;
  for (i = 0; i < 400; i++) {
    s = top * (.7 + .3 * R());
    p = columns(n, R, s, s * (1 + R()), R() * Math.min(5, s), true);
    k = run(p).dist;
    if (k > most) { most = k; best = p; }
  }
  return best;
}
/* whole: tam sayı ızgarası (çizim için, noktalar çakışmaz); değilse gerçek sayılar (büyük n için) */
function make(kind, n, R, whole) {
  var p = [], seen = {}, cs = [], i, x, y, c, key;
  if (kind === "strip") return whole ? hardest(n, R) : columns(n, R, 10, 18, .1);
  for (i = 0; i < 3; i++) cs.push({ x: 18 + 32 * i + (R() - .5) * 14, y: 20 + R() * (GY - 40) });
  while (p.length < n) {
    if (kind === "cluster") {
      c = cs[p.length % 3];
      x = c.x + (R() + R() + R() - 1.5) * 11; y = c.y + (R() + R() + R() - 1.5) * 11;
    } else { x = 3 + R() * (GX - 6); y = 3 + R() * (GY - 6); }
    if (whole) {
      x = Math.max(1, Math.min(GX - 1, Math.round(x))); y = Math.max(1, Math.min(GY - 1, Math.round(y)));
      key = x + "," + y;
      if (seen[key]) continue;
      seen[key] = 1;
    }
    p.push({ x: x, y: y });
  }
  return p;
}
/* n noktada ortalama sayımlar */
function average(kind, n, seed) {
  var R = seeded(seed * 7919 + n), k = n <= 64 ? 40 : n <= 256 ? 10 : 3, i, r, a = 0, v = 0, f = 0;
  for (i = 0; i < k; i++) { r = run(make(kind, n, R, false)); a += r.dist; v += r.visit; f = Math.max(f, r.follow); }
  return { n: n, brute: n * (n - 1) / 2, dist: a / k, all: (a + v) / k, follow: f };
}
if (typeof document === "undefined") {
  module.exports = { run: run, brute: brute, counter: counter, make: make, average: average, seeded: seeded, order: order };
  return;
}

var root = document.querySelector(".algo-yk");
if (!root) return;
var EN = root.lang === "en";
function q(id) { return document.getElementById("yk-" + id); }
function fix(v, d) { var s = v.toFixed(d); return EN ? s : s.replace(".", ","); }
function n2(v) { return v === Infinity ? "∞" : fix(v, 2); }
function big(v) { return Math.round(v).toLocaleString(EN ? "en-US" : "tr-TR"); }
function pt(p) { return "(" + p.x + ", " + p.y + ")"; }
function lab(d) { return "X[" + d.lo + ".." + (d.hi - 1) + "]"; }

var CODE = EN ? [
  "double closest(List<Point> X, List<Point> Y) {",
  "  int n = X.size(), mid = n / 2;",
  "  if (n <= 3) return bruteForce(X);",
  "  Point m = X.get(mid); // YL/YR: halves of Y",
  "  double dL = closest(X.subList(0, mid), YL);",
  "  double dR = closest(X.subList(mid, n), YR);",
  "  double d = Math.min(dL, dR);",
  "  List<Point> s = new ArrayList<>();  // strip",
  "  for (Point p : Y)                   // y order",
  "    if (Math.abs(p.x - m.x) < d) s.add(p);",
  "  for (int i = 0; i < s.size(); i++) {",
  "    Point p = s.get(i);",
  "    for (int j = i + 1; j < s.size()",
  "         && s.get(j).y - p.y < d; j++)",
  "      d = Math.min(d, dist(p, s.get(j)));",
  "  }",
  "  return d;",
  "}"
] : [
  "double enYakin(List<Nokta> X, List<Nokta> Y) {",
  "  int n = X.size(), orta = n / 2;",
  "  if (n <= 3) return kabaKuvvet(X);",
  "  Nokta m = X.get(orta); // Ysol/Ysag: Y'nin yarıları",
  "  double dSol = enYakin(X.subList(0, orta), Ysol);",
  "  double dSag = enYakin(X.subList(orta, n), Ysag);",
  "  double d = Math.min(dSol, dSag);",
  "  List<Nokta> s = new ArrayList<>();  // şerit",
  "  for (Nokta p : Y)                   // y sırası",
  "    if (Math.abs(p.x - m.x) < d) s.add(p);",
  "  for (int i = 0; i < s.size(); i++) {",
  "    Nokta p = s.get(i);",
  "    for (int j = i + 1; j < s.size()",
  "         && s.get(j).y - p.y < d; j++)",
  "      d = Math.min(d, mesafe(p, s.get(j)));",
  "  }",
  "  return d;",
  "}"
];
var MAX = 32;

/* adımın sözle anlatımı */
function sayEN(e, n) {
  var N = e.node, k = N && N.hi - N.lo;
  switch (e.t) {
    case "sort": return "The points have been sorted once by x and once by y." + (n <= 16 ? " The numbers show the x order." : "");
    case "call": return lab(N) + (k <= 3 ? ": only " + k + " points, so this is the base case. Brute force takes over." : ": " + k + " points, more than 3, so the list will be split.");
    case "split": return "m = " + pt(e.m) + ", so L is the line x = " + e.m.x + ". The left half gets " + Math.floor(k / 2) + " points and the right half " + (k - Math.floor(k / 2)) + ".";
    case "base": return "Brute force: " + pt(e.a) + " and " + pt(e.b) + " are " + n2(e.r) + " apart.";
    case "back": return e.line === 4 ? "The left half returns dL = " + n2(e.dl) + ". The right half is next." : "The right half returns dR = " + n2(e.dr) + ".";
    case "min": return "d = min(" + n2(e.dl) + ", " + n2(e.dr) + ") = " + n2(e.d) + ". Only a pair crossing L could still be closer.";
    case "strip": return "The strip keeps the points with |x − " + e.m.x + "| < " + n2(e.w) + ": " + (e.s.length ? e.s.length + " of " + k + ", in y order." : "none at all.");
    case "pick": return "p = " + pt(e.s[e.i]) + ". It is compared only with the points that follow it in y order.";
    case "cmp": return "Follower " + e.k + ", " + pt(e.s[e.j]) + ", is " + n2(e.r) + " away. " + (e.better ? "That is closer: d = " + n2(e.d) + "." : "d stays at " + n2(e.d) + ".");
    case "stop": return e.end ? "There is no later point in the strip. Followers checked for " + pt(e.s[e.i]) + ": " + e.k + "."
      : "The next point, " + pt(e.s[e.j]) + ", is " + (e.s[e.j].y - e.s[e.i].y) + " higher, not less than d = " + n2(e.d) + ". The inner loop stops after " + e.k + (e.k === 1 ? " follower." : " followers.");
    case "ret": return lab(N) + " returns " + n2(e.d) + ".";
  }
  return "Done: " + pt(e.pair[0]) + " and " + pt(e.pair[1]) + " are " + n2(e.d) + " apart. Distances computed: " + e.count + " by the algorithm, " + n * (n - 1) / 2 + " by brute force." +
    (n <= 8 ? " With so few points, brute force is just as good." : "");
}
function sayTR(e, n) {
  var N = e.node, k = N && N.hi - N.lo;
  switch (e.t) {
    case "sort": return "Noktalar bir kez x'e, bir kez y'ye göre sıralandı." + (n <= 16 ? " Sayılar x sırasını gösteriyor." : "");
    case "call": return lab(N) + (k <= 3 ? ": yalnız " + k + " nokta var, taban durum. Kaba kuvvet çalışacak." : ": " + k + " nokta var, 3'ten çok. Liste ikiye bölünecek.");
    case "split": return "m = " + pt(e.m) + ", L doğrusu x = " + e.m.x + ". Sol yarıya " + Math.floor(k / 2) + ", sağ yarıya " + (k - Math.floor(k / 2)) + " nokta düşer.";
    case "base": return "Kaba kuvvet: " + pt(e.a) + " ile " + pt(e.b) + " arası " + n2(e.r) + ".";
    case "back": return e.line === 4 ? "Sol yarının sonucu: dSol = " + n2(e.dl) + ". Sıra sağ yarıda." : "Sağ yarının sonucu: dSag = " + n2(e.dr) + ".";
    case "min": return "d = min(" + n2(e.dl) + "; " + n2(e.dr) + ") = " + n2(e.d) + ". Daha yakın bir çift varsa L'nin iki yanında olmalı.";
    case "strip": return "Şerit: |x − " + e.m.x + "| < " + n2(e.w) + " koşulunu " + (e.s.length ? k + " noktanın " + e.s.length + " tanesi sağlıyor. Şerit y sırasında." : "hiçbir nokta sağlamıyor.");
    case "pick": return "p = " + pt(e.s[e.i]) + ". Yalnız y sırasında kendisinden sonra gelenlerle karşılaştırılır.";
    case "cmp": return e.k + ". takipçi " + pt(e.s[e.j]) + ": uzaklık " + n2(e.r) + ". " + (e.better ? "Daha yakın bir çift: d = " + n2(e.d) + "." : "d değişmez: " + n2(e.d) + ".");
    case "stop": return e.end ? "Şeritte sonraki nokta kalmadı. " + pt(e.s[e.i]) + " için bakılan takipçi: " + e.k + "."
      : "Sıradaki nokta " + pt(e.s[e.j]) + ": y farkı " + (e.s[e.j].y - e.s[e.i].y) + ", d = " + n2(e.d) + " değerinden küçük değil. İç döngü durur. Bakılan takipçi: " + e.k + ".";
    case "ret": return lab(N) + " çağrısının sonucu: " + n2(e.d) + ".";
  }
  return "Bitti: " + pt(e.pair[0]) + " ile " + pt(e.pair[1]) + " arası " + n2(e.d) + ". Hesaplanan uzaklık: algoritma " + e.count + ", kaba kuvvet " + n * (n - 1) / 2 + "." +
    (n <= 8 ? " Bu kadar az noktada kaba kuvvet de aynı işi görür." : "");
}
var say = EN ? sayEN : sayTR;

/* ---- durum ---- */
var pts = [], frames = [], at = 0, chosen = null, cur = { x: 50, y: 44 }, timer = null, result = null;
var seed = Math.floor(Math.random() * 1e9);
var plane = q("plane"), code = q("code"), status = q("status"), tree = q("tree"), scrub = q("at");
CODE.forEach(function (line) {
  var el = document.createElement("span");
  el.textContent = line;
  code.appendChild(el);
});

function px(x) { return 4 + x * 4; }
function py(y) { return 356 - y * 4; }
function build() {
  stop();
  frames = []; at = 0; result = null;
  if (pts.length > 1) result = run(pts, function (e) { frames.push(e); });
  scrub.max = Math.max(0, frames.length - 1);
  draw();
}
function edited(msg) { build(); if (msg) status.textContent = msg; }

/* ---- çizim ---- */
function circle(p, r, cls) { return '<circle class="' + cls + '" cx="' + px(p.x) + '" cy="' + py(p.y) + '" r="' + r + '"/>'; }
function line(a, b, cls) { return '<line class="' + cls + '" x1="' + px(a.x) + '" y1="' + py(a.y) + '" x2="' + px(b.x) + '" y2="' + py(b.y) + '"/>'; }
function rect(x0, y0, x1, y1, cls) {
  x0 = Math.max(0, x0); y0 = Math.max(0, y0); x1 = Math.min(408, x1); y1 = Math.min(360, y1);
  return x1 > x0 && y1 > y0 ? '<rect class="' + cls + '" x="' + x0 + '" y="' + y0 + '" width="' + (x1 - x0) + '" height="' + (y1 - y0) + '"/>' : "";
}
function drawPlane(e) {
  var h = "", i, n = pts.length, r = n > 20 ? 4 : 5, N = e && e.node, X = result && result.X, inside = null, mid = 0, tag = null;
  for (i = 0; i <= 10; i++) h += '<path class="grid" d="M' + px(i * 10) + ' 0V360"/>';
  for (i = 0; i <= 8; i++) h += '<path class="grid" d="M0 ' + py(i * 10) + 'H408"/>';
  if (N) {
    inside = new Set(X.slice(N.lo, N.hi)); mid = Math.floor((N.hi - N.lo) / 2);
    h += rect(px(X[N.lo].x) - 10, 0, px(X[N.hi - 1].x) + 10, 360, "zone");
  }
  if (e && e.w !== undefined) h += rect(px(e.m.x - e.w), 0, px(e.m.x + e.w), 360, "strip");
  if (e && e.i !== undefined && e.d > 0) {
    var p = e.s[e.i];
    h += rect(px(e.m.x - e.d), py(p.y + e.d), px(e.m.x + e.d), py(p.y), "box");
  }
  if (e && e.m) h += '<path class="cut" d="M' + px(e.m.x) + ' 0V360"/><text class="cut-t" x="' + (px(e.m.x) + (e.m.x > 92 ? -14 : 5)) + '" y="354">L</text>';
  if (e && e.pair) h += line(e.pair[0], e.pair[1], e.t === "end" ? "best is-end" : "best");
  if (e && e.t === "base") h += line(e.a, e.b, "probe");
  if (e && e.t === "cmp") h += line(e.s[e.i], e.s[e.j], "probe");
  if (e && n <= 16) {
    tag = new Map();
    if (e.s) e.s.forEach(function (p, k) { tag.set(p, k + 1); });
    else if (e.t !== "end") X.forEach(function (p, k) { if (!inside || inside.has(p)) tag.set(p, k); });
  }
  var side = new Map();
  if (N && e.m) for (i = N.lo; i < N.hi; i++) side.set(X[i], i - N.lo < mid ? " is-l" : " is-r");
  pts.forEach(function (p) {
    var cls = "dot" + (inside && !inside.has(p) ? " is-out" : "") + (side.get(p) || "");
    if (e && e.s && inside.has(p) && e.s.indexOf(p) < 0) cls += " is-off";
    if (e && e.pair && (e.pair[0] === p || e.pair[1] === p)) cls += " is-best";
    if (e && e.s && e.s[e.i] === p) cls += " is-p";
    if (e && e.t === "cmp" && e.s[e.j] === p) cls += " is-q";
    if (e && e.t === "base" && (e.a === p || e.b === p)) cls += " is-q";
    h += circle(p, r, cls);
    if (p === chosen) h += circle(p, r + 4.5, "ring");
    if (tag && tag.has(p)) h += '<text class="tag" x="' + (px(p.x) + (p.x > 95 ? -16 : 7)) + '" y="' + (py(p.y) - (p.y > 85 ? -13 : 6)) + '">' + tag.get(p) + "</text>";
  });
  h += '<path class="cursor" d="M' + (px(cur.x) - 11) + " " + py(cur.y) + "h22M" + px(cur.x) + " " + (py(cur.y) - 11) + 'v22"/>';
  plane.innerHTML = h;
}
/* özyineleme ağacı: her çağrı, X'teki aralığı kadar geniş bir kutu */
function drawTree(e) {
  var n = pts.length, nodes = [], done = {}, i, f, h = "", D = 0;
  if (!e) { tree.innerHTML = ""; return; }
  frames.forEach(function (f, k) {
    if (f.t === "call") { nodes.push({ n: f.node, at: k }); D = Math.max(D, f.node.depth); }
    if (f.t === "ret" && k <= at) done[f.node.id] = f.d;
  });
  var u = 350 / n, rh = Math.min(20, 86 / (D + 1));
  nodes.forEach(function (o) {
    var N = o.n, w = (N.hi - N.lo) * u - 2, x = N.lo * u + 1, y = N.depth * rh, fin = done[N.id] !== undefined;
    var on = e.node && e.node.id === N.id, t = fin ? n2(done[N.id]) : String(N.hi - N.lo);
    if (fin && w < 27) t = w < 20 ? "" : fix(done[N.id], 1);
    h += '<rect class="' + (on ? "is-on" : fin ? "is-done" : o.at <= at ? "is-open" : "is-wait") + '" x="' + x + '" y="' + (y + 1) + '" width="' + w + '" height="' + (rh - 2.5) + '" rx="4"/>';
    if (t) h += '<text class="' + (on ? "is-on" : "") + '" x="' + (x + w / 2) + '" y="' + (y + rh / 2 + 3.6) + '">' + t + "</text>";
  });
  tree.setAttribute("viewBox", "0 0 350 " + ((D + 1) * rh + 1));
  tree.style.height = "";
  tree.innerHTML = h;
}
function draw() {
  var e = frames[at], n = pts.length, all = n * (n - 1) / 2, used = e ? e.count : 0, i;
  drawPlane(e); drawTree(e);
  for (i = 0; i < code.children.length; i++) code.children[i].classList.toggle("is-on", !!e && i === e.line);
  q("brute").textContent = all; q("used").textContent = used;
  /* küçük n'de algoritma kaba kuvveti aşabilir: aynı yarıdaki bir çift şeritte yeniden ölçülür */
  i = Math.max(all, result ? result.dist : 0) || 1;
  q("brute-bar").style.width = 100 * all / i + "%";
  q("used-bar").style.width = 100 * used / i + "%";
  q("follow").textContent = e ? e.follow : 0;
  scrub.value = at;
  scrub.disabled = !e;
  scrub.setAttribute("aria-valuetext", e ? at + 1 + " / " + frames.length : "0");
  q("no").textContent = e ? at + 1 + "/" + frames.length : "–";
  q("prev").disabled = !e || at === 0;
  q("next").disabled = q("play").disabled = !e;
  if (e && at === frames.length - 1) q("next").disabled = true;
  q("del").disabled = !chosen;
  q("clear").disabled = !n;
  status.textContent = e ? say(e, n) : (EN ? "Tap the plane to place points. You need at least two." : "Nokta koymak için düzleme dokun. En az iki nokta gerekir.");
}

/* ---- oynatma ---- */
function go(k) { at = Math.max(0, Math.min(frames.length - 1, k)); draw(); }
function stop() { clearInterval(timer); timer = null; label(); }
function label() { q("play").textContent = timer ? (EN ? "Pause" : "Duraklat") : (EN ? "Play" : "Oynat"); }
function tick() { if (at >= frames.length - 1) stop(); else { go(at + 1); if (at >= frames.length - 1) stop(); } }
function start() { clearInterval(timer); timer = setInterval(tick, +q("speed").value); label(); }
q("play").addEventListener("click", function () {
  if (timer) { stop(); return; }
  if (at >= frames.length - 1) go(0);
  start();
});
q("speed").addEventListener("change", function () { if (timer) start(); });
q("prev").addEventListener("click", function () { stop(); go(at - 1); });
q("next").addEventListener("click", function () { stop(); go(at + 1); });
scrub.addEventListener("input", function () { stop(); go(+scrub.value); });
document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); });

/* ---- noktalar ---- */
var NOTE = [[2, 3], [12, 30], [40, 50], [5, 1], [12, 10], [3, 4], [7, 7], [17, 17], [27, 27], [28, 27]];
function load() {
  var kind = q("kind").value, n = +q("n").value;
  q("n").disabled = kind === "note";
  chosen = null;
  if (kind === "note") pts = NOTE.map(function (a) { return { x: a[0], y: a[1] }; });
  else pts = make(kind, n, seeded(seed++), true);
  build();
}
q("kind").addEventListener("change", load);
q("n").addEventListener("change", load);
q("new").addEventListener("click", load);
q("clear").addEventListener("click", function () { pts = []; chosen = null; build(); });
function add(x, y) {
  if (pts.length >= MAX) { status.textContent = EN ? "The plane holds at most " + MAX + " points." : "Düzleme en çok " + MAX + " nokta konur."; return; }
  chosen = { x: x, y: y };
  pts.push(chosen);
  edited(pt(chosen) + (EN ? " added. Points: " : " eklendi. Nokta sayısı: ") + pts.length + (pts.length < 2 ? (EN ? ". Add at least one more." : ". En az bir nokta daha koy.") : "."));
}
function remove() {
  var i = pts.indexOf(chosen);
  if (i < 0) return;
  pts.splice(i, 1);
  var gone = pt(chosen);
  chosen = null;
  edited(pts.length > 1 ? gone + (EN ? " deleted. Points: " : " silindi. Nokta sayısı: ") + pts.length + "." : "");
}
q("del").addEventListener("click", remove);

function spot(ev) {
  var b = plane.getBoundingClientRect(), s = Math.min(b.width / 408, b.height / 360);
  var x = (ev.clientX - b.left - (b.width - 408 * s) / 2) / s, y = (ev.clientY - b.top - (b.height - 360 * s) / 2) / s;
  return { x: Math.max(0, Math.min(GX, Math.round((x - 4) / 4))), y: Math.max(0, Math.min(GY, Math.round((356 - y) / 4))), u: (x - 4) / 4, v: (356 - y) / 4, s: s };
}
function near(o, touch) {
  var best = null, lim = (touch ? 20 : 10) / (4 * o.s), i, r;
  for (i = pts.length - 1; i >= 0; i--) {
    r = Math.sqrt((pts[i].x - o.u) * (pts[i].x - o.u) + (pts[i].y - o.v) * (pts[i].y - o.v));
    if (r < lim) { lim = r; best = pts[i]; }
  }
  return best;
}
var grip = null;
/* bir noktanın üstünde başlayan dokunuş sayfayı kaydırmaz, boş yerde başlayan kaydırır */
plane.addEventListener("touchstart", function (ev) {
  if (ev.touches.length === 1 && near(spot(ev.touches[0]), true)) ev.preventDefault();
}, { passive: false });
plane.addEventListener("touchmove", function (ev) { if (grip && grip.p && ev.cancelable) ev.preventDefault(); }, { passive: false });
plane.addEventListener("pointerdown", function (ev) {
  if (ev.button || (grip && grip.id !== ev.pointerId)) return;
  var o = spot(ev), p = near(o, ev.pointerType === "touch");
  grip = { id: ev.pointerId, p: p, x: ev.clientX, y: ev.clientY, o: o, moved: false };
  cur = { x: o.x, y: o.y };
  if (p) {
    cur = { x: p.x, y: p.y };
    try { plane.setPointerCapture(ev.pointerId); } catch (err) { grip.free = true; }
    if (chosen !== p) { chosen = p; draw(); }
  }
});
plane.addEventListener("pointermove", function (ev) {
  if (!grip || grip.id !== ev.pointerId) return;
  if (!grip.moved && Math.abs(ev.clientX - grip.x) + Math.abs(ev.clientY - grip.y) < 6) return;
  grip.moved = true;
  if (!grip.p) return;
  var o = spot(ev);
  if (o.x === grip.p.x && o.y === grip.p.y) return;
  grip.p.x = cur.x = o.x; grip.p.y = cur.y = o.y;
  edited(pt(grip.p));
});
plane.addEventListener("pointerup", function (ev) {
  if (!grip || grip.id !== ev.pointerId) return;
  var g = grip;
  grip = null;
  if (!g.p && !g.moved) add(g.o.x, g.o.y);
  else if (g.p && g.moved) draw();
});
plane.addEventListener("pointercancel", function () { grip = null; });
/* klavye: oklar imleci (nokta tutuluysa noktayı) taşır */
var held = null;
plane.addEventListener("keydown", function (ev) {
  if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
  var k = ev.key, st = ev.shiftKey ? 5 : 1, dx = k === "ArrowLeft" ? -st : k === "ArrowRight" ? st : 0, dy = k === "ArrowUp" ? st : k === "ArrowDown" ? -st : 0, here;
  if (dx || dy) {
    ev.preventDefault();
    cur = { x: Math.max(0, Math.min(GX, cur.x + dx)), y: Math.max(0, Math.min(GY, cur.y + dy)) };
    if (held && pts.indexOf(held) >= 0) { held.x = cur.x; held.y = cur.y; edited(pt(held)); return; }
    drawPlane(frames[at]);
    here = pts.filter(function (p) { return p.x === cur.x && p.y === cur.y; }).length;
    status.textContent = (EN ? "Cursor " : "İmleç ") + pt(cur) + (here ? (EN ? ": there is a point here." : ": burada bir nokta var.") : "");
  } else if (k === "Enter" || k === " ") {
    ev.preventDefault();
    if (held) { held = null; draw(); return; }
    here = pts.filter(function (p) { return p.x === cur.x && p.y === cur.y; })[0];
    if (here) {
      held = chosen = here; draw();
      status.textContent = EN ? "Holding " + pt(here) + ". Move it with the arrow keys and press Enter to put it down." : pt(here) + " elinde. Oklarla taşı, bırakmak için Enter'a bas.";
    } else add(cur.x, cur.y);
  } else if (k === "Delete" || k === "Backspace") {
    ev.preventDefault();
    here = pts.filter(function (p) { return p.x === cur.x && p.y === cur.y; })[0];
    if (here) chosen = here;
    held = null; remove();
  } else if (k === "Escape" && held) { held = null; draw(); }
});
plane.addEventListener("blur", function () { held = null; });

/* ---- büyüyen n ---- */
var SIZES = [2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128, 160, 192, 256, 384, 512, 768, 1024, 2048];
var labSeed = 1, table = {};
function data(kind) {
  var key = kind + labSeed;
  return table[key] || (table[key] = SIZES.map(function (n) { return average(kind, n, labSeed); }));
}
function nice(v) {
  var p = Math.pow(10, Math.floor(Math.log10(v))), m = v / p;
  return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 2.5 ? 2.5 : m <= 5 ? 5 : 10) * p;
}
function chart() {
  var k = +q("size").value, rows = data(q("shape").value).slice(0, k + 1), last = rows[k], n = last.n, h = "";
  var W = 480, H = 330, L = 62, B = 34, step = nice(Math.max(last.brute, last.all) / 4), top = Math.max(last.brute, last.all) * 1.06, i;
  function X(v) { return L + (W - L - 14) * (v - 2) / (n - 2); }
  function Y(v) { return H - B - (H - B - 12) * v / top; }
  for (i = 0; i * step <= top; i++) h += '<path class="grid" d="M' + L + " " + Y(i * step) + "H" + (W - 14) + '"/><text class="ax" text-anchor="end" x="' + (L - 6) + '" y="' + (Y(i * step) + 4) + '">' + (step < 1 ? fix(i * step, 1) : big(i * step)) + "</text>";
  var xs = Math.max(1, nice((n - 2) / 5));
  if (xs % 1) xs = Math.ceil(xs);
  for (i = xs; i <= n; i += xs) if (i >= 2) h += '<text class="ax" text-anchor="middle" x="' + X(i) + '" y="' + (H - B + 17) + '">' + big(i) + "</text>";
  h += '<text class="ax" text-anchor="end" x="' + (W - 14) + '" y="' + (H - 3) + '">' + (EN ? "number of points n" : "nokta sayısı n") + "</text>";
  [["brute", "c-brute"], ["all", "c-all"], ["dist", "c-dist"]].forEach(function (c) {
    h += '<polyline class="' + c[1] + '" points="' + rows.map(function (r) { return X(r.n).toFixed(1) + "," + Y(r[c[0]]).toFixed(1); }).join(" ") + '"/>';
    if (rows.length < 14) rows.forEach(function (r) { h += '<circle class="' + c[1] + '" cx="' + X(r.n).toFixed(1) + '" cy="' + Y(r[c[0]]).toFixed(1) + '" r="3"/>'; });
  });
  q("chart").innerHTML = h;
  q("chart").setAttribute("aria-label", (EN ? "Work up to n = " : "Büyüyen n için iş, en çok n = ") + n);
  q("size-v").textContent = big(n);
  function val(v) { return v < 100 && v % 1 ? fix(v, 1) : big(v); }
  q("l-brute").textContent = val(last.brute); q("l-dist").textContent = val(last.dist); q("l-all").textContent = val(last.all); q("l-follow").textContent = last.follow;
  var cross = rows.filter(function (r) { return r.all < r.brute; })[0];
  q("lab-status").textContent = last.brute <= last.all ? (EN
    ? "For so few points the algorithm saves few or no distances, and walking through the lists costs extra. Brute force does less work here."
    : "Bu kadar az noktada algoritmanın kazancı çok küçük, liste gezintisi de ek iş getiriyor. Burada kaba kuvvet daha az iş yapar.")
    : (EN ? "At n = " + big(n) + " brute force computes " + fix(last.brute / last.dist, 1) + " times as many distances. In this experiment the algorithm's total work is smaller from n = " + cross.n + " on."
      : "n = " + big(n) + " için kaba kuvvet " + fix(last.brute / last.dist, 1) + " kat uzaklık hesaplar. Bu denemede algoritmanın toplam işi n = " + cross.n + " ve üzerinde daha az.");
}
q("size").max = SIZES.length - 1;
q("size").value = SIZES.indexOf(64);
q("size").addEventListener("input", chart);
q("shape").addEventListener("change", chart);
q("again").addEventListener("click", function () { labSeed++; table = {}; chart(); });

/* ---- sekmeler ---- */
var tabs = [q("tab-run"), q("tab-lab")], panes = [q("run"), q("lab")];
function show(k) {
  tabs.forEach(function (t, i) {
    t.setAttribute("aria-selected", String(i === k)); t.tabIndex = i === k ? 0 : -1;
    t.classList.toggle("is-primary", i === k); panes[i].hidden = i !== k;
  });
  if (k) { stop(); chart(); }
}
tabs.forEach(function (t, i) {
  t.addEventListener("click", function () { show(i); });
  t.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowLeft" || ev.key === "ArrowRight") { ev.preventDefault(); show(1 - i); tabs[1 - i].focus(); }
  });
});
show(0);
load();
})();
