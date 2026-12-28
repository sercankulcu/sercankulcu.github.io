/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Bölüm 8: kayak kiralama simülatörü (Türkçe ve İngilizce sayfaların ortak betiği).
   Kira günlüğü 1, satın alma B. k. gün satın alan strateji k − 1 gün kiralar; sezon d gün sürer. */
(function () {
"use strict";

/* ---- hesap ---- */
function opt(B, d) { return Math.min(d, B); }
function cost(B, k, d) { return d < k ? d : k - 1 + B; }
/* deterministik stratejinin en kötü oranı: sezon satın alma gününde biter (d = k) */
function worst(B, k) { return k === Infinity ? Infinity : (k - 1 + B) / Math.min(k, B); }
/* en iyi rastgele strateji: i. gün satın alma olasılığı ((B − 1)/B)^(B − i) ile orantılı */
function probs(B) {
  var p = [], s = 0, i;
  for (i = 1; i <= B; i++) { p[i] = Math.pow((B - 1) / B, B - i); s += p[i]; }
  for (i = 1; i <= B; i++) p[i] /= s;
  return p;
}
function expected(B, p, d) {
  var e = 0, i;
  for (i = 1; i <= B; i++) e += p[i] * cost(B, i, d);
  return e;
}
function randomRatio(B) { return 1 / (1 - Math.pow(1 - 1 / B, B)); }
function draw(B, p) {
  var u = Math.random(), i;
  for (i = 1; i < B; i++) { u -= p[i]; if (u < 0) return i; }
  return B;
}
if (typeof document === "undefined") {
  module.exports = { opt: opt, cost: cost, worst: worst, probs: probs, expected: expected, randomRatio: randomRatio, draw: draw };
  return;
}

var root = document.querySelector(".algo-ks");
if (!root) return;
var EN = root.lang === "en";
function q(id) { return document.getElementById("ks-" + id); }
function num(v) {
  var s = String(Math.round(v * 1000) / 1000);
  return EN ? s : s.replace(".", ",");
}
function days(n) { return EN ? n + (n === 1 ? " day" : " days") : n + " gün"; }
var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");

var T = EN ? {
  first: "Day 1, clear skies. You need skis today: rent them or buy them?",
  next: function (d) { return "Day " + d + " and it is still clear. Rent again or buy?"; },
  own: function (r) { return "The skis are yours. " + (r ? "The season goes on." : ""); },
  end: function (d) { return "The weather has turned: the season lasted " + days(d) + "."; },
  perfect: function (c) { return "You paid " + c + " TL, exactly what someone who knew the future would have paid."; },
  worse: function (c, o, r) { return "You paid " + c + " TL. Knowing the future would have cost " + o + " TL, so your ratio is " + r + "."; },
  same: "It ended the very day you bought.",
  who: { even: "This season's length came from a dice roll.", foe: "The adversary ended this one.", short: "It was a short season.", long: "It was a long season." },
  optRow: function (d, B) { return d < B ? "Knowing the future: rent every day" : d > B ? "Knowing the future: buy on day 1" : "Knowing the future: both cost the same"; },
  you: "You", unknown: "The best choice shows up when the season ends.",
  scene: function (d, over) { return over ? "The season is over after " + days(d) + "; it is snowing hard on the slope." : "Day " + d + " on the slope, clear skies."; },
  strip: function (d, c) { return "What you paid each day, " + days(d) + " so far, " + c + " TL in total."; },
  day: function (d) { return "Day " + d; }, over: "Season over",
  hist: function (g) { return "B = " + g.B + ", " + days(g.d) + ": " + g.c + " / " + g.o; },
  none: "No seasons finished yet.",
  ratioTitle: "Ratio to the best cost", costTitle: "Cost of the strategy and of the best choice",
  strat: "strategy", stratE: "strategy (expected)", best: "min(d, B)",
  byK: "Worst ratio for each buying day k", byP: "Chance of buying on each day",
  k: function (k, B) { return "day " + k + (k === B ? " (= B)" : ""); },
  worstAt: function (d) { return "worst: d = " + d; },
  limit: "2 − 1/B", inf: "unbounded",
  sEven: function (B) { return "Break-even rents for " + days(B - 1) + " and buys on day " + B + ". The worst it can do is (2B − 1)/B = 2 − 1/B = " + num(2 - 1 / B) + "."; },
  sLow: function (k, B, w) { return "Buying on day " + k + " is early. If the season ends that same day you have paid " + (k - 1 + B) + " TL against a best of " + k + ", a ratio of " + num(w) + "."; },
  sHigh: function (k, B, w) { return "Buying on day " + k + " is late. By then the rent alone has reached " + (k - 1) + " TL, and the worst ratio is " + num(w) + "."; },
  sNever: function (B) { return "Renting forever is fine for a short season. After day " + B + " the best cost stops growing and yours does not, so the ratio has no limit."; },
  sRand: function (B, r) { return "The buying day is drawn at random, later days being more likely. The expected ratio is " + num(r) + " however long the season lasts. As B grows it approaches e/(e − 1) ≈ 1.582."; },
  tried: function (v) { return "average of 1000: " + num(v) + " TL"; },
  chartC: function (a) { return "Line chart, B = " + a.B + ". For a season of " + days(a.d) + " the strategy pays " + num(a.c) + " TL and the best cost is " + a.o + " TL."; },
  chartR: function (a) { return "Ratio for each season length. The worst ratio is " + (a.w === Infinity ? "unbounded" : num(a.w)) + "."; },
  chartK: function (B) { return "Worst ratio against the buying day. It is lowest at k = " + B + "."; },
  chartP: function (p, B) { return "Probability of buying on each day, from " + num(p[1]) + " on day 1 up to " + num(p[B]) + " on day " + B + "."; }
} : {
  first: "1. gün, hava açık. Bugün kayak takımı gerekiyor: kiralayacak mısın, satın mı alacaksın?",
  next: function (d) { return d + ". gün, hava hâlâ açık. Yine kira mı, yoksa satın alma mı?"; },
  own: function (r) { return "Takım artık senin. " + (r ? "Sezon sürüyor." : ""); },
  end: function (d) { return "Hava bozdu, sezon " + d + " gün sürdü."; },
  perfect: function (c) { return c + " TL ödedin. Geleceği bilen de tam bu kadar öderdi."; },
  worse: function (c, o, r) { return "Sen " + c + " TL ödedin, geleceği bilen " + o + " TL öderdi. Oranın " + r + "."; },
  same: "Sezon tam satın aldığın gün bitti.",
  who: { even: "Bu sezonun uzunluğunu şans belirledi.", foe: "Bu sezonu düşman bitirdi.", short: "Bu, kısa bir sezondu.", long: "Bu, uzun bir sezondu." },
  optRow: function (d, B) { return d < B ? "Geleceği bilen: her gün kiralar" : d > B ? "Geleceği bilen: ilk gün satın alır" : "Geleceği bilen: iki yol da aynı tutar"; },
  you: "Sen", unknown: "En iyi seçim sezon bitince görünür.",
  scene: function (d, over) { return over ? "Sezon " + d + " günde bitti; pistte tipi var." : "Pistte " + d + ". gün, hava açık."; },
  strip: function (d, c) { return "Gün gün ödediklerin: şimdiye kadar " + d + " gün, toplam " + c + " TL."; },
  day: function (d) { return d + ". gün"; }, over: "Sezon bitti",
  hist: function (g) { return "B = " + g.B + ", " + g.d + " gün: sen " + g.c + ", en iyi " + g.o; },
  none: "Henüz biten sezon yok.",
  ratioTitle: "En iyi maliyete oranı", costTitle: "Stratejinin maliyeti ve en iyi maliyet",
  strat: "strateji", stratE: "strateji (beklenen)", best: "min(d, B)",
  byK: "Her satın alma günü k için en kötü oran", byP: "Günlere göre satın alma olasılığı",
  k: function (k, B) { return k + ". gün" + (k === B ? " (= B)" : ""); },
  worstAt: function (d) { return "en kötü: d = " + d; },
  limit: "2 − 1/B", inf: "sınırsız",
  sEven: function (B) { return "Başa baş stratejisi " + (B - 1) + " gün kiralar, " + B + ". gün satın alır. En kötü durumda oranı (2B − 1)/B = 2 − 1/B = " + num(2 - 1 / B) + " olur."; },
  sLow: function (k, B, w) { return k + ". gün satın almak için erken. Sezon o gün biterse sen " + (k - 1 + B) + " TL ödemiş olursun, en iyi maliyet ise " + k + " TL'dir. Oran " + num(w) + " çıkar."; },
  sHigh: function (k, B, w) { return k + ". gün satın almak için geç. O güne kadar yalnız kiraya " + (k - 1) + " TL gider, en kötü oran " + num(w) + " olur."; },
  sNever: function (B) { return "Hep kiralamak kısa sezonda iyidir. " + B + ". günden sonra en iyi maliyet artmaz, seninki artmayı sürdürür. Bu yüzden oranın sınırı yoktur."; },
  sRand: function (B, r) { return "Satın alma günü kurayla seçilir, geç günlerin şansı daha yüksektir. Sezon ne kadar sürerse sürsün beklenen oran " + num(r) + " çıkar. B büyüdükçe bu değer e/(e − 1) ≈ 1,582 sayısına yaklaşır."; },
  tried: function (v) { return "1000 deneme ortalaması: " + num(v) + " TL"; },
  chartC: function (a) { return "Çizgi grafiği, B = " + a.B + ". Sezon " + a.d + " gün sürerse strateji " + num(a.c) + " TL öder, en iyi maliyet " + a.o + " TL'dir."; },
  chartR: function (a) { return "Her sezon uzunluğu için oran. En kötü oran: " + (a.w === Infinity ? "sınırsız" : num(a.w)) + "."; },
  chartK: function (B) { return "Satın alma gününe göre en kötü oran. En küçük değer k = " + B + " iken görülür."; },
  chartP: function (p, B) { return "Günlere göre satın alma olasılığı: 1. gün " + num(p[1]) + ", " + B + ". gün " + num(p[B]) + "."; }
};

/* ---- çizim yardımcıları ---- */
function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
function text(cls, x, y, s, anchor) { return '<text class="' + cls + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + esc(s) + "</text>"; }
function line(cls, x1, y1, x2, y2) { return '<line class="' + cls + '" x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '"/>'; }
function rect(cls, x, y, w, h, r) { return '<rect class="' + cls + '" x="' + x + '" y="' + y + '" width="' + Math.max(0, w) + '" height="' + Math.max(0, h) + '" rx="' + (r || 0) + '"/>'; }
function put(id, W, H, o, label) {
  var s = q(id);
  s.setAttribute("viewBox", "0 0 " + W + " " + H);
  s.innerHTML = o.join("");
  s.setAttribute("aria-label", label);
}
function size(id, w, h) { var b = q(id).parentNode; return [b.clientWidth || w, b.clientHeight || h]; }

/* ================= oyun ================= */
var G = null, tally = [], timer = 0;

function pick(lo, hi) { return lo + Math.floor(Math.random() * (hi - lo + 1)); }
/* düşman sezonu satın alınan gün bitirir; hiç satın alınmazsa 3B. günde */
function newSeason() {
  if (timer) { clearInterval(timer); timer = 0; }
  var B = Number(q("b").value), src = q("source").value, who = src;
  if (src === "mix") who = ["even", "foe", "short", "long"][pick(0, 3)];
  G = { B: B, who: who, mix: src === "mix", day: 1, k: 0, cost: 0, over: false,
        d: who === "even" ? pick(1, 3 * B) : who === "short" ? pick(1, Math.max(1, B - 1)) : who === "long" ? pick(2 * B, 3 * B) : 3 * B };
  say(T.first);
  drawGame();
}
function rent() {
  if (!G || G.over || G.k) return;
  G.cost += 1;
  if (G.day >= G.d) { finish(); return; }
  G.day++;
  say(T.next(G.day));
  drawGame();
}
function buy() {
  if (!G || G.over || G.k) return;
  G.k = G.day;
  G.cost += G.B;
  if (G.who === "foe") G.d = G.day;
  var left = G.d - G.day;
  if (!left || (still && still.matches)) { G.day = G.d; finish(); return; }
  say(T.own(left));
  drawGame();
  timer = setInterval(function () {
    if (G.day < G.d) { G.day++; drawGame(); }
    else finish();
  }, Math.max(35, Math.min(160, 1500 / left)));
}
function finish() {
  if (timer) { clearInterval(timer); timer = 0; }
  var had = q("rent") === document.activeElement || q("buy") === document.activeElement;
  G.over = true;
  var o = opt(G.B, G.d);
  tally.push({ B: G.B, d: G.d, k: G.k, c: G.cost, o: o, e: cost(G.B, G.B, G.d) });
  var s = [T.end(G.d)];
  if (G.k && G.k === G.d) s.push(T.same);
  s.push(G.cost === o ? T.perfect(o) : T.worse(G.cost, o, num(G.cost / o)));
  if (G.mix) s.push(T.who[G.who]);
  say(s.join(" "));
  drawGame();
  drawTally();
  if (had) q("new").focus({ preventScroll: true });
}
/* sayı ile birimi, formül ile parçaları satır sonunda ayrılmasın */
function glue(s) { return s.replace(/(\d) (TL|gün|days?)/g, "$1\u00a0$2").replace(/ ([−\/=≈]) /g, "\u00a0$1\u00a0"); }
function say(s) { q("status").textContent = glue(s); }

function drawGame() {
  var lock = G.over || !!G.k;
  q("rent").disabled = q("buy").disabled = lock;
  q("buy-b").textContent = G.B;
  q("new").classList.toggle("is-primary", G.over);
  q("rent").classList.toggle("is-primary", !G.over);
  q("buy").classList.toggle("is-primary", !G.over);
  q("paid").textContent = G.cost;
  q("day").textContent = G.over ? T.over : T.day(G.day);
  drawScene();
  drawStrip();
}
function drawScene() {
  var s = q("scene"), t = (G.day - 1) % 10 / 9, x = 70 + t * 330, y = 62 + t * 62;
  s.classList.toggle("is-over", G.over);
  s.classList.toggle("is-own", !!G.k);
  s.setAttribute("aria-label", T.scene(G.day, G.over));
  q("skier").style.transform = "translate(" + x + "px," + y + "px)";
}
function drawStrip() {
  var z = size("strip", 480, 96), W = z[0], H = z[1], n = Math.max(12, G.over ? G.d : G.day + 2), L = 4, cw = (W - 2 * L) / n, o = [], i, v, cls, h = 24, y1 = 18, y2 = H - h - 4;
  function cell(y, i, cls, s) {
    o.push(rect("c " + cls, L + (i - 1) * cw + (cw > 8 ? 1 : .3), y, cw - (cw > 8 ? 2 : .6), h, cw > 12 ? 4 : 1));
    if (cw >= 17) o.push(text("ct " + cls, L + (i - .5) * cw, y + 17, s));
  }
  o.push(text("cl", L, y1 - 5, T.you, "start"));
  var done = G.over || G.k ? G.day : G.day - 1;
  for (i = 1; i <= n; i++) {
    if (i > done) { cell(y1, i, i === G.day && !G.over ? "is-now" : "is-empty", i === G.day && !G.over ? "?" : ""); continue; }
    cls = !G.k || i < G.k ? "is-rent" : i === G.k ? "is-buy" : "is-free";
    v = cls === "is-rent" ? 1 : cls === "is-buy" ? G.B : 0;
    cell(y1, i, cls, v);
  }
  o.push(text("cl", L, y2 - 5, G.over ? T.optRow(G.d, G.B) : T.unknown, "start"));
  if (G.over) for (i = 1; i <= G.d; i++) {
    cls = G.d < G.B ? "is-rent" : i === 1 ? "is-buy" : "is-free";
    cell(y2, i, cls, cls === "is-rent" ? 1 : cls === "is-buy" ? G.B : 0);
  } else for (i = 1; i <= n; i++) cell(y2, i, "is-empty", "");
  put("strip", W, H, o, T.strip(G.over || G.k ? G.day : G.day - 1, G.cost));
}
function drawTally() {
  var a = { c: 0, o: 0, e: 0, wc: 0, we: 0 };
  tally.forEach(function (g) {
    a.c += g.c; a.o += g.o; a.e += g.e;
    a.wc = Math.max(a.wc, g.c / g.o); a.we = Math.max(a.we, g.e / g.o);
  });
  var any = tally.length > 0;
  function set(id, v) { q(id).textContent = any ? num(v) : "–"; }
  q("t-n").textContent = tally.length;
  set("t-c", a.c); set("t-e", a.e); set("t-o", a.o);
  set("t-rc", a.c / a.o); set("t-re", a.e / a.o);
  set("t-wc", a.wc); set("t-we", a.we);
  q("clear").disabled = !any;
  var box = q("hist");
  box.textContent = "";
  (any ? tally.slice(-5).reverse() : [null]).forEach(function (g) {
    var li = document.createElement("li"), b;
    li.textContent = g ? T.hist(g) : T.none;
    if (g) { b = document.createElement("b"); b.textContent = num(g.c / g.o); if (g.c === g.o) b.className = "is-good"; li.appendChild(b); }
    box.appendChild(li);
  });
}

/* ================= strateji laboratuvarı ================= */
var mode = "even", k = 10, d = 10, B = 10, P = probs(10), tried = "";
function span() { return Math.max(8, Math.ceil(B * 2.5)); }
function val(x) { return mode === "rand" ? expected(B, P, x) : cost(B, mode === "never" ? Infinity : k, x); }
function readLab(from) {
  var nb = Number(q("lb").value);
  if (nb !== B) {
    /* seçilen günler B ile orantılı kalır */
    if (mode === "even") k = nb; else k = Math.max(1, Math.min(2 * nb, Math.round(k * nb / B)));
    d = Math.max(1, Math.round(d * nb / B));
    B = nb; P = probs(B);
  }
  if (from === "k") { k = Number(q("k").value); mode = k === B ? "even" : "day"; }
  if (from === "mode") { mode = q("mode").value; if (mode === "even") k = B; }
  if (from === "d") d = Number(q("d").value);
  d = Math.min(d, span());
  if (mode === "even") k = B;
  tried = "";
  drawLab();
}
function drawLab() {
  var D = span(), w = mode === "rand" ? randomRatio(B) : worst(B, mode === "never" ? Infinity : k), c = val(d), o = opt(B, d);
  q("lb").value = B; q("lb-v").textContent = B;
  q("mode").value = mode;
  q("k").max = 2 * B; q("k").value = k; q("k").disabled = mode === "never" || mode === "rand";
  q("k-v").textContent = mode === "never" ? "∞" : mode === "rand" ? "?" : T.k(k, B);
  q("k").setAttribute("aria-valuetext", T.k(k, B));
  q("d").max = D; q("d").value = d; q("d-v").textContent = days(d);
  q("r-c").textContent = num(c) + " TL"; q("r-o").textContent = o + " TL"; q("r-r").textContent = num(c / o);
  q("r-w").textContent = w === Infinity ? T.inf : num(w);
  q("r-w").classList.toggle("is-long", w === Infinity);
  q("r-det").textContent = num(2 - 1 / B); q("r-rnd").textContent = num(randomRatio(B));
  q("try").hidden = mode !== "rand";
  q("tried").textContent = mode === "rand" ? tried : "";
  var s = mode === "rand" ? T.sRand(B, w) : mode === "never" ? T.sNever(B) : k === B ? T.sEven(B) : k < B ? T.sLow(k, B, w) : T.sHigh(k, B, w);
  q("lab-status").textContent = glue(s);
  drawCost(D, c, o); drawRatio(D, w); drawSide();
}
function nice(m) { var s = Math.pow(10, Math.floor(Math.log(m / 3) / Math.LN10)), r = m / 3 / s; return Math.max(.1, s * (r > 5 ? 10 : r > 2 ? 5 : r > 1 ? 2 : 1)); }
var plot = null;
function axes(W, H, L, top, bot, D, y0, y1, title, o) {
  var X = function (v) { return L + (v - .5) * (W - L - 10) / D; }, Y = function (v) { return H - bot - (v - y0) * (H - top - bot) / (y1 - y0); };
  var st = nice(y1 - y0), v;
  for (v = Math.ceil(y0 / st) * st; v <= y1 + 1e-9; v += st) { o.push(line("grid", L, Y(v), W - 10, Y(v)), text("ax", L - 5, Y(v) + 4, num(v), "end")); }
  o.push(text("ti", L, 13, title, "start"));
  return { X: X, Y: Y };
}
function ticks(o, X, D, y) {
  var st = Math.max(1, nice(D * 0.8)), v;
  o.push(text("ax", X(1), y, 1));
  for (v = st; v <= D; v += st) if (v > 1 && X(v) - X(1) > 16) o.push(text("ax", X(v), y, v));
}
function path(cls, X, Y, D, f, hi) {
  var s = "", x;
  for (x = 1; x <= D; x++) s += (x > 1 ? "L" : "M") + X(x).toFixed(1) + " " + Y(Math.min(hi, f(x))).toFixed(1);
  return '<path class="' + cls + '" d="' + s + '"/>';
}
function drawCost(D, c, op) {
  var z = size("cost", 490, 210), W = z[0], H = z[1], o = [], x, top = 3 * B;
  var a = axes(W, H, 34, 36, 20, D, 0, top, T.costTitle, o), X = a.X, Y = a.Y;
  ticks(o, X, D, H - 5);
  o.push(line("ln-s", 36, 25, 58, 25), text("ax", 63, 29, mode === "rand" ? T.stratE : T.strat, "start"));
  var lx = mode === "rand" ? 210 : 130;
  o.push(line("ln-o", lx, 25, lx + 22, 25), text("ax", lx + 27, 29, T.best, "start"));
  o.push(line("cur", X(d), 36, X(d), H - 20));
  o.push(path("ln-s", X, Y, D, val, top), path("ln-o", X, Y, D, function (v) { return opt(B, v); }, top));
  if (D <= 60) for (x = 1; x <= D; x++) o.push('<circle class="ds" cx="' + X(x) + '" cy="' + Y(Math.min(top, val(x))) + '" r="2.4"/>');
  o.push('<circle class="do big" cx="' + X(d) + '" cy="' + Y(op) + '" r="5"/>', '<circle class="ds big" cx="' + X(d) + '" cy="' + Y(Math.min(top, c)) + '" r="5"/>');
  plot = { L: 34, W: W, D: D };
  put("cost", W, H, o, T.chartC({ B: B, d: d, c: c, o: op }));
}
function drawRatio(D, w) {
  var z = size("ratio", 490, 130), W = z[0], H = z[1], o = [], top = Math.max(2.3, (w === Infinity ? 2.6 : w) * 1.12), lim = 2 - 1 / B;
  var a = axes(W, H, 34, 20, 20, D, 1, top, T.ratioTitle, o), X = a.X, Y = a.Y, r = function (v) { return val(v) / opt(B, v); };
  ticks(o, X, D, H - 5);
  o.push(line("lim", 34, Y(lim), W - 10, Y(lim)), text("ax lim-t", W - 12, Y(lim) - 4, T.limit, "end"));
  o.push(line("cur", X(d), 20, X(d), H - 20), path("ln-s", X, Y, D, r, top));
  if (mode === "day" || mode === "even") {
    var left = k > D * .6;
    o.push('<circle class="worst" cx="' + X(k) + '" cy="' + Y(w) + '" r="6"/>');
    o.push(text("wt", X(k) + (left ? -10 : 10), Y(w) + (Math.abs(Y(w) - Y(lim)) < 14 ? 16 : 5), T.worstAt(k) + " → " + num(w), left ? "end" : "start"));
  }
  put("ratio", W, H, o, T.chartR({ w: w }));
}
/* sağdaki küçük grafik: her k için en kötü oran ya da rastgele stratejinin olasılıkları */
function drawSide() {
  var z = size("side", 226, 120), W = z[0], H = z[1], o = [], i, rnd = mode === "rand", n = rnd ? B : 2 * B, top = rnd ? P[B] * 1.1 : 4, M = rnd ? 42 : 28, cw = (W - M - 6) / n, base = H - 16;
  function Y(v) { return base - v * (base - 6) / top; }
  for (i = 1; i <= n; i++) {
    var v = rnd ? P[i] : worst(B, i), cls = rnd ? "is-p" : i === B ? "is-best" : i === k && mode !== "never" ? "is-on" : "";
    o.push(rect("bar " + cls, M + (i - 1) * cw + cw * .1, Y(Math.min(v, top)), cw * .8, base - Y(Math.min(v, top))));
  }
  if (rnd) o.push(text("ax", M - 4, Y(P[B]) + 5, num(P[B]), "end"), text("ax", M + cw / 2, H - 3, 1), B > 1 ? text("ax", M + (B - .5) * cw, H - 3, B) : "");
  else o.push(text("ax", M - 4, Y(2) + 4, 2, "end"), text("ax", M - 4, Y(4) + 8, "≥4", "end"), text("ax", M - 4, base + 1, 0, "end"), text("ax", M + cw / 2, H - 3, 1), text("ax", M + (B - .5) * cw, H - 3, "B"), text("ax", M + (n - .5) * cw, H - 3, "2B", "end"));
  q("side-t").textContent = rnd ? T.byP : T.byK;
  put("side", W, H, o, rnd ? T.chartP(P, B) : T.chartK(B));
}

/* ---- olaylar ---- */
function show(lab) {
  if (lab && timer) { clearInterval(timer); timer = 0; G.day = G.d; finish(); }
  q("game").hidden = lab; q("lab").hidden = !lab;
  [["tab-game", !lab], ["tab-lab", lab]].forEach(function (t) {
    var b = q(t[0]);
    b.setAttribute("aria-selected", String(t[1]));
    b.tabIndex = t[1] ? 0 : -1;
    b.classList.toggle("is-primary", t[1]);
  });
  if (lab) drawLab(); else drawGame();
}
q("tab-game").addEventListener("click", function () { show(false); });
q("tab-lab").addEventListener("click", function () { show(true); });
q("tabs").addEventListener("keydown", function (e) {
  if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
  e.preventDefault();
  var lab = q("lab").hidden;
  show(lab);
  q(lab ? "tab-lab" : "tab-game").focus();
});
q("rent").addEventListener("click", rent);
q("buy").addEventListener("click", buy);
q("new").addEventListener("click", function () {
  newSeason();
  if (document.activeElement === q("new")) q("rent").focus({ preventScroll: true });
});
q("b").addEventListener("change", newSeason);
q("source").addEventListener("change", newSeason);
q("clear").addEventListener("click", function () { tally = []; drawTally(); q("new").focus({ preventScroll: true }); });
q("lb").addEventListener("input", function () { readLab("b"); });
q("k").addEventListener("input", function () { readLab("k"); });
q("d").addEventListener("input", function () { readLab("d"); });
q("mode").addEventListener("change", function () { readLab("mode"); });
q("try").addEventListener("click", function () {
  var s = 0, i;
  for (i = 0; i < 1000; i++) s += cost(B, draw(B, P), d);
  tried = T.tried(s / 1000);
  drawLab();
});
q("cost").addEventListener("click", function (e) {
  var r = q("cost").getBoundingClientRect(), x = (e.clientX - r.left) * plot.W / r.width;
  d = Math.max(1, Math.min(plot.D, Math.round((x - plot.L) * plot.D / (plot.W - plot.L - 10) + .5)));
  tried = "";
  drawLab();
});
root.addEventListener("keydown", function (e) {
  if (e.altKey || e.ctrlKey || e.metaKey || q("game").hidden || e.target.matches("input, select")) return;
  var key = e.key.toLowerCase();
  if (key === (EN ? "r" : "k")) rent();
  else if (key === (EN ? "b" : "s")) buy();
  else if (key === (EN ? "n" : "y")) newSeason();
  else return;
  e.preventDefault();
});

newSeason();
drawTally();
q("tabs").hidden = false;
show(false);
root.setAttribute("data-ready", "");
if (window.ResizeObserver) new ResizeObserver(function () {
  if (q("lab").hidden) drawStrip(); else drawLab();
}).observe(root.querySelector(".algo-stage__body"));
})();
