/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Öğrenen arabalar simülatörü (Yapay Zekâ ve Veri Dersleri Rehberi, Bölüm 10): Türkçe ve İngilizce sayfa bu dosyayı ortak kullanır.
   Her arabayı küçük bir sinir ağı sürer; ağırlıkları türev değil, genetik algoritma ayarlar.
   Fizik sabit adımla ve tohumlu rastgele sayılarla yürür: sonuç ekranın kare hızına bağlı değildir. */
(function (global) {
  "use strict";

  /* ---------- pist ---------- */
  var W = 500, H = 350, CELL = 2, GX = W / CELL + 1, GY = H / CELL + 1, STEP = 6;
  var TRACKS = {
    oval: { hw: 25, pts: [[250, 62], [350, 62], [425, 100], [450, 175], [425, 250], [350, 288], [250, 288], [150, 288], [75, 250], [50, 175], [75, 100], [150, 62]] },
    bean: { hw: 24, pts: [[130, 60], [215, 50], [310, 50], [400, 62], [452, 120], [440, 190], [380, 218], [308, 206], [240, 200], [196, 238], [168, 290], [108, 302], [58, 262], [46, 190], [58, 112]] },
    twist: { hw: 22, pts: [[70, 40], [160, 36], [250, 36], [345, 38], [430, 42], [466, 80], [440, 118], [360, 122], [290, 130], [276, 168], [320, 194], [400, 196], [460, 222], [464, 284], [410, 314], [330, 306], [262, 262], [200, 250], [160, 292], [90, 312], [40, 282], [44, 226], [110, 196], [168, 164], [150, 118], [80, 112], [36, 80]] }
  };

  function spline(p) {
    var out = [], n = p.length, i, k, t, a, b, c, d;
    for (i = 0; i < n; i++) {
      a = p[(i + n - 1) % n]; b = p[i]; c = p[(i + 1) % n]; d = p[(i + 2) % n];
      for (k = 0; k < 24; k++) { t = k / 24; out.push([0, 1].map(function (j) { return .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t); })); }
    }
    return out;
  }
  function closedLength(p) { var s = 0, i, q; for (i = 0; i < p.length; i++) { q = p[(i + 1) % p.length]; s += Math.hypot(q[0] - p[i][0], q[1] - p[i][1]); } return s; }
  /* kapalı eğriyi eşit aralıklı n noktaya böler */
  function resample(p, n) {
    var L = closedLength(p), gap = L / n, out = [p[0].slice()], i = 0, a = p[0], b, d, left = gap;
    while (out.length < n && i < p.length * 2) {
      b = p[(i + 1) % p.length]; d = Math.hypot(b[0] - a[0], b[1] - a[1]);
      if (d < left || d === 0) { left -= d; a = b; i++; continue; }
      a = [a[0] + (b[0] - a[0]) * left / d, a[1] + (b[1] - a[1]) * left / d]; out.push(a); left = gap;
    }
    return out;
  }
  function makeTrack(id, raw, hw) {
    var L = closedLength(raw), n = Math.round(L / STEP), c = resample(raw, n), f = new Float32Array(GX * GY), i, x, y, a, b, vx, vy, vv, t, dx, dy, d, best;
    n = c.length;
    for (y = 0; y < GY; y++) for (x = 0; x < GX; x++) {
      best = 1e9;
      for (i = 0; i < n; i++) {
        a = c[i]; dx = x * CELL - a[0]; dy = y * CELL - a[1]; d = dx * dx + dy * dy;
        if (d > best * 4 + 200) continue;
        b = c[(i + 1) % n]; vx = b[0] - a[0]; vy = b[1] - a[1]; vv = vx * vx + vy * vy || 1;
        t = Math.max(0, Math.min(1, (dx * vx + dy * vy) / vv)); dx -= vx * t; dy -= vy * t; d = dx * dx + dy * dy;
        if (d < best) best = d;
      }
      f[y * GX + x] = hw - Math.sqrt(best);
    }
    return { id: id, c: c, n: n, hw: hw, len: closedLength(c), gap: closedLength(c) / n, field: f };
  }
  /* duvara kalan açıklık (eksi: yolun dışında) */
  function room(tr, x, y) {
    x /= CELL; y /= CELL;
    if (!(x > 0 && y > 0 && x < GX - 1 && y < GY - 1)) return -1;
    var i = x | 0, j = y | 0, k = j * GX + i, f = tr.field; x -= i; y -= j;
    return (f[k] * (1 - x) + f[k + 1] * x) * (1 - y) + (f[k + GX] * (1 - x) + f[k + GX + 1] * x) * y;
  }
  /* açıklık kadar ilerlemek hiçbir zaman duvarı atlamaz */
  function ray(tr, x, y, a, far) {
    var cx = Math.cos(a), cy = Math.sin(a), s = 0, r, i;
    for (i = 0; i < 40 && s < far; i++) { r = room(tr, x + cx * s, y + cy * s); if (r < .6) break; s += r; }
    return Math.min(s, far);
  }
  function ready(id) { return makeTrack(id, spline(TRACKS[id].pts), TRACKS[id].hw); }

  /* elle çizilen pist: yumuşatır, kendine yaklaşıyorsa yolu daraltır, olmuyorsa nedenini söyler */
  function fromDrawing(p) {
    var n, c, i, j, k, q, L, x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, hw, near, arc, best, s;
    if (p.length < 4 || (L = closedLength(p)) < 420) return { error: "short" };
    n = Math.round(L / STEP); c = resample(p, n); n = c.length;
    for (k = 0; k < 14; k++) { q = c; c = q.map(function (v, m) { var a = q[(m + n - 1) % n], b = q[(m + 1) % n]; return [(a[0] + 2 * v[0] + b[0]) / 4, (a[1] + 2 * v[1] + b[1]) / 4]; }); }
    c.forEach(function (v) { x0 = Math.min(x0, v[0]); x1 = Math.max(x1, v[0]); y0 = Math.min(y0, v[1]); y1 = Math.max(y1, v[1]); });
    if (closedLength(c) < 420) return { error: "short" };
    for (hw = 24; hw >= 15; hw -= 3) {
      if (x1 - x0 > W - 2 * hw - 8 || y1 - y0 > H - 2 * hw - 8) {
        s = Math.min((W - 2 * hw - 8) / (x1 - x0), (H - 2 * hw - 8) / (y1 - y0));
      } else s = 1;
      q = c.map(function (v) {
        var x = (v[0] - (x0 + x1) / 2) * s + (x0 + x1) / 2, y = (v[1] - (y0 + y1) / 2) * s + (y0 + y1) / 2, hx = (x1 - x0) / 2 * s + hw + 4, hy = (y1 - y0) / 2 * s + hw + 4, mx = (x0 + x1) / 2, my = (y0 + y1) / 2;
        return [x + Math.max(hx, Math.min(W - hx, mx)) - mx, y + Math.max(hy, Math.min(H - hy, my)) - my];
      });
      near = false; arc = Math.ceil(hw * 5 / (STEP * s));
      for (i = 0; i < n && !near; i += 1) for (j = i + arc; j < n && j - i <= n - arc; j++) if (Math.hypot(q[i][0] - q[j][0], q[i][1] - q[j][1]) < 2 * hw + 3) { near = true; break; }
      if (!near) break;
    }
    if (near) return { error: "near" };
    /* başlangıç çizgisi en düz yere konur */
    best = 1e9; k = 0;
    for (i = 0; i < n; i++) { s = 0; for (j = -3; j < 9; j++) { var a = q[(i + j + n) % n], b = q[(i + j + 1 + n) % n], d = q[(i + j + 2 + n) % n]; s += Math.abs((b[0] - a[0]) * (d[1] - b[1]) - (b[1] - a[1]) * (d[0] - b[0])); } if (s < best) { best = s; k = i; } }
    return { track: makeTrack("own", q.slice(k).concat(q.slice(0, k)), hw) };
  }

  /* ---------- sinir ağı: 6 girdi, 6 gizli, 2 çıktı; her nörona bir yanlılık ---------- */
  var NI = 6, NH = 6, NO = 2, GENES = (NI + 1) * NH + (NH + 1) * NO;
  var ANGLES = [-70, -35, 0, 35, 70].map(function (d) { return d * Math.PI / 180; }), FAR = 130;
  function think(g, inp, hid, out) {
    var i, j, s, k = 0;
    for (j = 0; j < NH; j++) { s = g[k++]; for (i = 0; i < NI; i++) s += g[k++] * inp[i]; hid[j] = Math.tanh(s); }
    for (j = 0; j < NO; j++) { s = g[k++]; for (i = 0; i < NH; i++) s += g[k++] * hid[i]; out[j] = Math.tanh(s); }
  }

  /* ---------- araba ---------- */
  var DT = 1 / 60, VMAX = 130, GAS = 80, BRAKE = 170, RMIN = 15, GRIP = 300, BODY = 4.2, LIMIT = 45, LAPS = 2;
  function makeCar(genes, tr) {
    var a = tr.c[0], b = tr.c[1];
    return { g: genes, x: a[0], y: a[1], a: Math.atan2(b[1] - a[1], b[0] - a[0]), v: 0, i: 0, turns: 0, run: 0, top: 0, topT: 0, t: 0, lapT: 0, on: true, end: "", inp: new Float64Array(NI), hid: new Float64Array(NH), out: new Float64Array(NO), eye: new Float64Array(5) };
  }
  function drive(car, tr) {
    var k, j, d, best, bi, w, n = tr.n, p, q, u;
    for (k = 0; k < 5; k++) { car.eye[k] = ray(tr, car.x, car.y, car.a + ANGLES[k], FAR); car.inp[k] = car.eye[k] / FAR; }
    car.inp[5] = car.v / VMAX;
    think(car.g, car.inp, car.hid, car.out);
    car.v = Math.max(0, Math.min(VMAX, car.v + (car.out[1] >= 0 ? GAS : BRAKE) * car.out[1] * DT));
    w = car.out[0] * Math.min(car.v / RMIN, GRIP / (car.v + 1));
    car.a += w * DT; car.x += Math.cos(car.a) * car.v * DT; car.y += Math.sin(car.a) * car.v * DT; car.t += DT;
    best = 1e9; bi = car.i;
    for (k = -4; k <= 4; k++) { j = (car.i + k + n) % n; p = tr.c[j]; d = (car.x - p[0]) * (car.x - p[0]) + (car.y - p[1]) * (car.y - p[1]); if (d < best) { best = d; bi = j; } }
    if (bi !== car.i) { d = bi - car.i; if (d > n / 2) car.turns--; else if (d < -n / 2) car.turns++; car.i = bi; }
    p = tr.c[bi]; q = tr.c[(bi + 1) % n]; u = ((car.x - p[0]) * (q[0] - p[0]) + (car.y - p[1]) * (q[1] - p[1])) / (tr.gap * tr.gap);
    car.run = (car.turns * n + bi + Math.max(-1, Math.min(1, u))) / n;
    if (car.run > car.top + .004) { car.top = car.run; car.topT = car.t; }
    if (!car.lapT && car.run >= 1) car.lapT = car.t;
    if (room(tr, car.x, car.y) < BODY) stop(car, "wall");
    else if (car.run >= LAPS) stop(car, "done");
    else if (car.t - car.topT > 2.5) stop(car, "slow");
    else if (car.t >= LIMIT) stop(car, "time");
  }
  function stop(car, why) { car.on = false; car.end = why; }
  /* uygunluk: gidilen tur sayısı; iki turu bitirene kalan süre kadar ek puan */
  function fitness(car) { return Math.max(0, car.end === "done" ? LAPS + (LIMIT - car.t) / LIMIT : car.top); }

  /* ---------- genetik algoritma ---------- */
  function makeRng(s) { s >>>= 0; return function () { s = (s + 0x6D2B79F5) >>> 0; var t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function gauss(r) { return Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r()); }
  function makeWorld(tr, seed, size, rate) {
    var r = makeRng(seed), w = { track: tr, gen: 1, size: size, rate: rate, best: [], mean: [], champion: null, top: -1, firstLap: 0, seed: seed }, k, i, g, list = [];
    for (k = 0; k < size; k++) { g = new Float64Array(GENES); for (i = 0; i < GENES; i++) g[i] = gauss(r) * .8; list.push(g); }
    w.cars = list.map(function (v) { return makeCar(v, tr); });
    w.step = function () { var on = false, i; for (i = 0; i < w.cars.length; i++) if (w.cars[i].on) { drive(w.cars[i], tr); if (w.cars[i].on) on = true; } return on; };
    w.breed = function () {
      var s = w.cars.map(function (c) { return { g: c.g, f: fitness(c), lap: c.lapT }; }).sort(function (a, b) { return b.f - a.f; }), next = [], keep = 2, a, b, i, g;
      w.best.push(s[0].f); w.mean.push(s.reduce(function (t, c) { return t + c.f; }, 0) / s.length);
      if (s[0].f > w.top) { w.top = s[0].f; w.champion = s[0].g.slice(); }
      if (!w.firstLap && s[0].f >= 1) w.firstLap = w.gen;
      function pick() { var m = s.length, k = r() * m | 0, j; for (j = 0; j < 2; j++) k = Math.min(k, r() * m | 0); return s[k].g; }
      while (next.length < w.size) {
        if (next.length < keep) { next.push(s[next.length].g.slice()); continue; }
        a = pick(); b = pick(); g = new Float64Array(GENES);
        for (i = 0; i < GENES; i++) { g[i] = r() < .5 ? a[i] : b[i]; if (r() < w.rate) g[i] += gauss(r) * .5; }
        next.push(g);
      }
      w.gen++; w.cars = next.map(function (v) { return makeCar(v, tr); });
    };
    w.finish = function () { while (w.step()) { /* nesil bitene kadar */ } w.breed(); };
    return w;
  }

  var core = { ready: ready, fromDrawing: fromDrawing, makeWorld: makeWorld, makeCar: makeCar, drive: drive, fitness: fitness, room: room, LIMIT: LIMIT, DT: DT, GENES: GENES };
  if (typeof module !== "undefined" && module.exports) module.exports = core;
  if (typeof document === "undefined") return;
  /* ---------- arayüz ---------- */
  var root = document.getElementById("yz-cars");
  if (!root) return;
  var EN = (root.closest("[lang]").getAttribute("lang") || "tr").indexOf("en") === 0;
  var T = EN ? {
    names: { oval: "Oval", bean: "Bean", twist: "Twisty", own: "Your own track" }, places: { oval: "the oval track", bean: "the bean track", twist: "the twisty track", own: "your own track" },
    eyes: ["left", "front left", "front", "front right", "right", "speed"], outs: ["steering", "gas / brake"],
    start: "Start", pause: "Pause", draw: "Draw a track", cancel: "Cancel", test: "Try another track", back: "Back to training",
    hello: "20 cars with random networks are at the line. Press Start.",
    going: "Generation {g}: the cars are on the road.",
    gen: "Generation {g} is over. Best score {b}, average {m}.",
    lap: "First full lap, in generation {g}! From here on the cars learn to go faster.",
    reset: "A new population with random weights. Press Start.",
    drawing: "Draw a closed loop with your finger or mouse. On the keyboard, move with the arrow keys, drop a point with Space and finish with Enter.",
    short: "That loop is too short. Draw a larger one.", near: "The road runs too close to itself. Leave more space between the bends.",
    drawn: "Your track is ready, with a new population of random cars. Press Start.",
    noChamp: "Train for at least one generation first.",
    testing: "The best car so far is on {t}. It learns nothing here, it only drives.",
    pass: "It never trained on {t}, yet it drove a full lap in {s} seconds.",
    fail: "It never trained on {t} and got only {p}% of the way round.",
    pop: "{n}", rate: "{n}%", laps: "laps", best: "best", mean: "average", none: "–", net: "Neural network of the leading car", road: "Track seen from above. {t}."
  } : {
    names: { oval: "Oval", bean: "Fasulye", twist: "Dolambaç", own: "Kendi pistin" }, places: { oval: "Oval", bean: "Fasulye", twist: "Dolambaç", own: "Kendi" },
    eyes: ["sol", "sol ön", "ön", "sağ ön", "sağ", "hız"], outs: ["direksiyon", "gaz / fren"],
    start: "Başlat", pause: "Duraklat", draw: "Pist çiz", cancel: "Vazgeç", test: "Başka pistte dene", back: "Eğitime dön",
    hello: "Ağları rastgele kurulmuş 20 araba çizgide. Başlat'a bas.",
    going: "{g}. nesil yolda.",
    gen: "{g}. nesil bitti. En iyi puan {b}, ortalama {m}.",
    lap: "İlk tam tur {g}. nesilde geldi! Arabalar bundan sonra hızlanmayı öğrenir.",
    reset: "Ağırlıkları rastgele yeni bir popülasyon hazır. Başlat'a bas.",
    drawing: "Parmağınla ya da fareyle kapalı bir yol çiz. Klavyede ok tuşlarıyla gez, boşlukla nokta koy, Enter ile bitir.",
    short: "Yol çok kısa oldu. Daha büyük bir halka çiz.", near: "Yol kendine çok yaklaşıyor. Virajların arasını aç.",
    drawn: "Pistin hazır, rastgele ağlı yeni arabalar da. Başlat'a bas.",
    noChamp: "Önce en az bir nesil eğit.",
    testing: "En iyi araba şimdi {t} pistinde. Burada öğrenmez, yalnız sürer.",
    pass: "{t} pistinde hiç eğitilmemişti, yine de bir turu {s} saniyede tamamladı.",
    fail: "{t} pistinde hiç eğitilmemişti. Turun ancak %{p} kadarını gidebildi.",
    pop: "{n}", rate: "%{n}", laps: "tur", best: "en iyi", mean: "ortalama", none: "–", net: "Öndeki arabanın sinir ağı", road: "Pistin kuş bakışı görünümü. {t}."
  };
  function $(id) { return document.getElementById("yz-cars-" + id); }
  function say(k, o) { return T[k].replace(/\{(\w)\}/g, function (_, x) { return o[x]; }); }
  function num(v, d) { return v.toFixed(d).replace(".", EN ? "." : ","); }
  function setStatus(t, ok) { var s = $("status"); s.textContent = t; s.classList.toggle("is-ok", !!ok); }

  var cv = $("road"), net = $("net"), chart = $("chart"), calm = global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)");
  var tracks = {}, trackId = "bean", world, running = false, speed = 1, test = null, tested = [], drawing = null, leader = null, ground = null, over = 0, INK = {}, seed = (Date.now() & 0xffffff) + 1;
  function track(id) { return tracks[id] || (tracks[id] = ready(id)); }

  function ink() {
    var dark = document.documentElement.getAttribute("data-theme") === "dark", probe = document.createElement("i");
    root.appendChild(probe);
    ["text", "bg", "link", "accent", "muted", "border"].forEach(function (n) { probe.style.cssText = "transition:none !important;color:var(--ds-" + n + ") !important"; INK[n] = getComputedStyle(probe).color; });
    probe.remove();
    INK.grass = dark ? "#24402b" : "#cfe5c0"; INK.grass2 = dark ? "#284731" : "#c5deb5"; INK.road = dark ? "#565c66" : "#6d737d"; INK.edge = dark ? "#c9ced6" : "#ffffff"; INK.kerb = dark ? "#b54a45" : "#cf4a42"; INK.dark = dark;
  }
  function fit(c) {
    var r = Math.min(3, (global.devicePixelRatio || 1) * 1.25), w = c.clientWidth, h = c.clientHeight, g = c.getContext("2d");
    if (c.width !== Math.round(w * r) || c.height !== Math.round(h * r)) { c.width = Math.round(w * r); c.height = Math.round(h * r); if (c === cv) ground = null; }
    g.setTransform(r, 0, 0, r, 0, 0); return { g: g, w: w, h: h, r: r };
  }
  function pathOf(g, p, open) { g.beginPath(); p.forEach(function (v, i) { if (i) g.lineTo(v[0], v[1]); else g.moveTo(v[0], v[1]); }); if (!open) g.closePath(); }
  function paintGround(tr, scale) {
    var c = document.createElement("canvas"), g, x, a, b, i, s, px, py, k;
    c.width = cv.width; c.height = cv.height; g = c.getContext("2d"); g.scale(scale, scale);
    g.fillStyle = INK.grass; g.fillRect(0, 0, W, H); g.fillStyle = INK.grass2;
    for (x = 0; x < W; x += 50) g.fillRect(x, 0, 25, H);
    if (tr) {
      g.lineJoin = g.lineCap = "round";
      pathOf(g, tr.c); g.lineWidth = tr.hw * 2 + 5; g.strokeStyle = INK.edge; g.stroke();
      g.lineCap = "butt"; g.setLineDash([9, 9]); g.strokeStyle = INK.kerb; g.stroke(); g.setLineDash([]);
      g.lineWidth = tr.hw * 2; g.strokeStyle = INK.road; g.stroke();
      g.lineWidth = 1.2; g.setLineDash([7, 9]); g.globalAlpha = .45; g.strokeStyle = INK.edge; g.stroke(); g.setLineDash([]); g.globalAlpha = 1;
      a = tr.c[0]; b = tr.c[1]; s = tr.hw / 4; g.save(); g.translate(a[0], a[1]); g.rotate(Math.atan2(b[1] - a[1], b[0] - a[0]));
      for (i = 0; i < 2; i++) for (k = 0; k < 8; k++) { px = 7 + i * 4; py = -tr.hw + k * s; g.fillStyle = (i + k) % 2 ? "#ffffff" : "#1c1f24"; g.fillRect(px, py, 4, s); }
      g.restore();
    }
    return c;
  }
  function paintCar(g, c, hue, lead) {
    g.save(); g.translate(c.x, c.y); g.rotate(c.a); g.globalAlpha = c.on || c.end === "done" ? 1 : .3;
    g.fillStyle = "#17191d"; g.fillRect(-5, -4.6, 3.4, 9.2); g.fillRect(2, -4.6, 3.4, 9.2);
    g.fillStyle = lead ? "#ffd23f" : "hsl(" + hue + "," + (INK.dark ? "70%,64%" : "68%,56%") + ")";
    g.beginPath(); if (g.roundRect) g.roundRect(-7.5, -3.7, 15, 7.4, 2.6); else g.rect(-7.5, -3.7, 15, 7.4); g.fill();
    g.lineWidth = lead ? 1.4 : .7; g.strokeStyle = "#17191d"; g.stroke();
    g.fillStyle = "#24313f"; g.fillRect(.6, -2.6, 3, 5.2); g.fillRect(-5, -2.4, 1.8, 4.8);
    g.restore();
  }
  function drawRoad() {
    var f = fit(cv), g = f.g, scale = f.w / W * f.r, tr = drawing ? null : test ? test.track : world.track, cars = test ? [test.car] : world.cars, i, c, a;
    if (!ground || ground.tr !== tr) { ground = paintGround(tr, scale); ground.tr = tr; }
    g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(ground, 0, 0); g.setTransform(scale, 0, 0, scale, 0, 0);
    if (drawing) {
      g.lineJoin = g.lineCap = "round"; g.lineWidth = 40; g.strokeStyle = INK.road; g.globalAlpha = .75;
      if (drawing.p.length > 1) { pathOf(g, drawing.p, true); g.stroke(); }
      g.globalAlpha = 1; g.fillStyle = INK.accent; if (drawing.p.length) { g.beginPath(); g.arc(drawing.p[0][0], drawing.p[0][1], 6, 0, 7); g.fill(); }
      if (drawing.keys) { g.strokeStyle = INK.text; g.lineWidth = 2; g.beginPath(); g.moveTo(drawing.x - 9, drawing.y); g.lineTo(drawing.x + 9, drawing.y); g.moveTo(drawing.x, drawing.y - 9); g.lineTo(drawing.x, drawing.y + 9); g.stroke(); drawing.p.forEach(function (v) { g.beginPath(); g.arc(v[0], v[1], 3.5, 0, 7); g.fill(); }); }
      return;
    }
    c = leader;
    if (c && c.on) {
      g.lineWidth = 1.3; g.strokeStyle = "#ffd23f"; g.fillStyle = "#ffd23f"; g.globalAlpha = .85;
      for (i = 0; i < 5; i++) { a = c.a + ANGLES[i]; g.beginPath(); g.moveTo(c.x, c.y); g.lineTo(c.x + Math.cos(a) * c.eye[i], c.y + Math.sin(a) * c.eye[i]); g.stroke(); g.beginPath(); g.arc(c.x + Math.cos(a) * c.eye[i], c.y + Math.sin(a) * c.eye[i], 2.2, 0, 7); g.fill(); }
      g.globalAlpha = 1;
    }
    for (i = 0; i < cars.length; i++) if (!cars[i].on && cars[i] !== leader) paintCar(g, cars[i], i * 47 % 360, false);
    for (i = 0; i < cars.length; i++) if (cars[i].on && cars[i] !== leader) paintCar(g, cars[i], i * 47 % 360, false);
    if (leader) paintCar(g, leader, 0, true);
  }
  function drawNet() {
    var f = fit(net), g = f.g, c = leader, top = 9, h = f.h - 18, xs = [Math.min(76, f.w * .33), f.w * .57, f.w - 44], ys = function (n, i, k) { return top + h * (i + .5) / n; }, i, j, k = 0, w;
    g.clearRect(0, 0, f.w, f.h); if (!c) return;
    function ys2(i) { return top + h * (i ? .74 : .26); }
    function line(x0, y0, x1, y1, w) { if (Math.abs(w) < .05) return; g.strokeStyle = w > 0 ? INK.link : INK.accent; g.lineWidth = Math.min(4, Math.abs(w) * 1.3); g.globalAlpha = Math.min(.9, .18 + Math.abs(w) * .3); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); }
    for (j = 0; j < NH; j++) { k++; for (i = 0; i < NI; i++) line(xs[0], ys(NI, i), xs[1], ys(NH, j), c.g[k++]); }
    for (j = 0; j < NO; j++) { k++; for (i = 0; i < NH; i++) line(xs[1], ys(NH, i), xs[2], ys2(j), c.g[k++]); }
    g.globalAlpha = 1; g.font = "600 11.5px system-ui, sans-serif"; g.textBaseline = "middle";
    function node(x, y, v) { g.beginPath(); g.arc(x, y, 7.5, 0, 7); g.fillStyle = INK.bg; g.fill(); g.globalAlpha = Math.min(1, Math.abs(v)); g.fillStyle = v >= 0 ? INK.link : INK.accent; g.fill(); g.globalAlpha = 1; g.lineWidth = 1.3; g.strokeStyle = INK.text; g.stroke(); }
    g.textAlign = "right"; for (i = 0; i < NI; i++) { node(xs[0], ys(NI, i), c.inp[i]); g.fillStyle = INK.text; g.fillText(T.eyes[i], xs[0] - 12, ys(NI, i)); }
    for (i = 0; i < NH; i++) node(xs[1], ys(NH, i), c.hid[i]);
    g.textAlign = "center"; for (i = 0; i < NO; i++) { node(xs[2], ys2(i), c.out[i]); g.lineWidth = 4; g.lineJoin = "round"; g.strokeStyle = INK.bg; g.strokeText(T.outs[i], xs[2], ys2(i) + (i ? 19 : -19)); g.fillStyle = INK.text; g.fillText(T.outs[i], xs[2], ys2(i) + (i ? 19 : -19)); }
  }
  function drawChart() {
    var f = fit(chart), g = f.g, x0 = 22, x1 = f.w - 8, y0 = f.h - 17, y1 = 9, n = world.best.length, from = Math.max(0, n - 60), m = Math.max(10, n - from), i, X = function (i) { return x0 + (x1 - x0) * (i - from + .5) / m; }, Y = function (v) { return y0 - (y0 - y1) * v / 3; };
    g.clearRect(0, 0, f.w, f.h); g.font = "600 11px system-ui, sans-serif"; g.textBaseline = "middle"; g.textAlign = "right";
    for (i = 0; i <= 3; i++) { g.strokeStyle = INK.border; g.globalAlpha = i ? .45 : 1; g.lineWidth = 1; g.beginPath(); g.moveTo(x0, Y(i)); g.lineTo(x1, Y(i)); g.stroke(); g.globalAlpha = 1; g.fillStyle = INK.text; if (i < 3) g.fillText(i, x0 - 5, Y(i)); }
    [[world.mean, INK.link, [4, 3]], [world.best, INK.accent, []]].forEach(function (s) {
      g.strokeStyle = g.fillStyle = s[1]; g.lineWidth = 2; g.setLineDash(s[2]); g.beginPath();
      for (i = from; i < n; i++) if (i > from) g.lineTo(X(i), Y(s[0][i])); else g.moveTo(X(i), Y(s[0][i]));
      g.stroke(); g.setLineDash([]); if (n) { g.beginPath(); g.arc(X(n - 1), Y(s[0][n - 1]), 2.8, 0, 7); g.fill(); }
    });
    g.fillStyle = INK.text; g.textBaseline = "alphabetic"; g.textAlign = "center";
    for (i = from; i < from + m; i++) if (i === from || (i + 1) % (m > 30 ? 20 : m > 12 ? 10 : 5) === 0) g.fillText(i + 1, X(i), f.h - 4);
    chart.setAttribute("aria-label", world.best.length ? say("gen", { g: n, b: num(world.best[n - 1], 2), m: num(world.mean[n - 1], 2) }) : T.none);
  }
  function lead() {
    var b = null; if (test) { leader = test.car; return; }
    world.cars.forEach(function (c) { if (!b || (c.on && !b.on) || (c.on === b.on && c.run > b.run)) b = c; });
    if (!(leader && leader.on && world.cars.indexOf(leader) >= 0 && b.run < leader.run + .015)) leader = b;
  }
  function numbers() {
    var on = 0, top = 0; world.cars.forEach(function (c) { if (c.on) on++; if (c.top > top) top = c.top; });
    $("gen").textContent = world.gen; $("on").textContent = on + " / " + world.cars.length; $("top").textContent = num(top, 2) + " " + T.laps; $("first").textContent = world.firstLap || T.none;
  }
  function draw() { lead(); drawRoad(); drawNet(); numbers(); }
  function buttons() {
    var go = $("go"), t = $("test"), d = $("draw");
    go.textContent = running ? T.pause : T.start; go.disabled = !!drawing; $("skip").disabled = $("new").disabled = !!drawing; $("skip").hidden = $("new").hidden = !!test; t.textContent = T.test; t.disabled = !!drawing; $("back").hidden = !test;
    d.textContent = drawing ? T.cancel : T.draw; d.classList.toggle("is-primary", !drawing && trackId === "own"); cv.classList.toggle("is-draw", !!drawing);
    root.querySelectorAll("[data-track]").forEach(function (b) { var on = !drawing && b.dataset.track === trackId; b.classList.toggle("is-primary", on); b.setAttribute("aria-pressed", on); });
    root.querySelectorAll("[data-speed]").forEach(function (b) { var on = Number(b.dataset.speed) === speed; b.classList.toggle("is-primary", on); b.setAttribute("aria-pressed", on); });
    cv.setAttribute("aria-label", say("road", { t: drawing ? T.draw : T.names[test ? test.track.id : trackId] }));
  }
  function run(on) { running = on; buttons(); if (on && !frame.on) { frame.on = true; frame.last = 0; requestAnimationFrame(frame); } }
  function reset(text) { test = null; tested = []; world = makeWorld(track(trackId), ++seed, Number($("pop").value), Number($("rate").value) / 100); leader = null; over = 0; buttons(); drawChart(); draw(); setStatus(text); }
  function bred() {
    var n = world.best.length, first = world.firstLap === n;
    drawChart(); setStatus(first ? say("lap", { g: n }) : say("gen", { g: n, b: num(world.best[n - 1], 2), m: num(world.mean[n - 1], 2) }), first);
  }
  function tick() {
    if (test) {
      drive(test.car, test.track);
      if (test.car.lapT || !test.car.on) { finishTest(); return false; }
      return true;
    }
    if (over > 0) { if (--over === 0) { world.breed(); leader = null; bred(); } return true; }
    if (!world.step()) over = Math.min(45, 10 + speed * 10);
    return true;
  }
  function frame(now) {
    if (!running) { frame.on = false; return; }
    var gap = frame.last ? Math.min(.1, (now - frame.last) / 1000) : DT, t0 = performance.now();
    frame.last = now; frame.bank = Math.min((frame.bank || 0) + gap * speed, speed * .1);
    while (frame.bank >= DT) { frame.bank -= DT; if (!tick() || performance.now() - t0 > 24) { frame.bank = 0; break; } }
    draw(); requestAnimationFrame(frame);
  }
  function startTest() {
    if (!world.champion) { setStatus(T.noChamp); return; }
    var list = ["oval", "bean", "twist"].concat(tracks.own ? ["own"] : []).filter(function (k) { return k !== trackId; }), k = list.filter(function (x) { return tested.indexOf(x) < 0; })[0];
    if (!k) { tested = []; k = list[0]; }
    tested.push(k); test = { track: track(k), car: makeCar(world.champion, track(k)), was: test ? test.was : running };
    frame.bank = 0; setStatus(say("testing", { t: T.places[k] })); run(true); draw();
  }
  function finishTest() {
    var c = test.car, name = T.places[test.track.id];
    if (c.lapT) setStatus(say("pass", { t: name, s: num(c.lapT, 1) }), true); else setStatus(say("fail", { t: name, p: Math.floor(c.top * 100) }));
    run(false);
  }
  function backToTraining() { var was = test && test.was; test = null; leader = null; setStatus(say("going", { g: world.gen })); run(!!was); buttons(); draw(); }

  /* pist çizme: parmak, fare ya da klavye */
  function point(e) { var r = cv.getBoundingClientRect(); return [Math.max(4, Math.min(W - 4, (e.clientX - r.left) / r.width * W)), Math.max(4, Math.min(H - 4, (e.clientY - r.top) / r.height * H))]; }
  function startDrawing() { run(false); drawing = { p: [], x: W / 2, y: H / 2 }; buttons(); setStatus(T.drawing); drawRoad(); cv.focus({ preventScroll: true }); }
  function endDrawing() {
    var p = drawing.keys && drawing.p.length > 2 ? spline(drawing.p) : drawing.p, r = fromDrawing(p);
    if (r.error) { drawing = { p: [], x: drawing.x, y: drawing.y, keys: drawing.keys }; setStatus(T[r.error]); drawRoad(); return; }
    drawing = null; tracks.own = r.track; trackId = "own"; reset(T.drawn);
  }
  cv.addEventListener("pointerdown", function (e) { if (!drawing) return; e.preventDefault(); drawing.p = [point(e)]; drawing.keys = false; drawing.down = true; cv.setPointerCapture(e.pointerId); drawRoad(); });
  cv.addEventListener("pointermove", function (e) { if (!drawing || !drawing.down) return; var p = point(e), q = drawing.p[drawing.p.length - 1]; if (Math.hypot(p[0] - q[0], p[1] - q[1]) > 3) { drawing.p.push(p); drawRoad(); } });
  cv.addEventListener("pointerup", function () { if (drawing && drawing.down) { drawing.down = false; endDrawing(); } });
  cv.addEventListener("pointercancel", function () { if (drawing) { drawing.down = false; drawing.p = []; drawRoad(); } });
  cv.addEventListener("keydown", function (e) {
    if (!drawing) return;
    var d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key], k = e.shiftKey ? 4 : 12;
    if (d) { drawing.x = Math.max(10, Math.min(W - 10, drawing.x + d[0] * k)); drawing.y = Math.max(10, Math.min(H - 10, drawing.y + d[1] * k)); }
    else if (e.key === " ") { if (!drawing.keys) drawing.p = []; drawing.p.push([drawing.x, drawing.y]); }
    else if (e.key === "Enter") { e.preventDefault(); endDrawing(); return; }
    else if (e.key === "Escape") { cancelDrawing(); return; }
    else return;
    drawing.keys = true; e.preventDefault(); drawRoad();
  });
  function cancelDrawing() { drawing = null; buttons(); setStatus(say("going", { g: world.gen })); draw(); $("draw").focus({ preventScroll: true }); }

  root.querySelectorAll("[data-track]").forEach(function (b) { b.addEventListener("click", function () { drawing = null; run(false); trackId = b.dataset.track; reset(T.reset); }); });
  root.querySelectorAll("[data-speed]").forEach(function (b) { b.addEventListener("click", function () { speed = Number(b.dataset.speed); buttons(); }); });
  $("go").addEventListener("click", function () {
    if (test && (test.car.lapT || !test.car.on)) { test.car = makeCar(world.champion, test.track); setStatus(say("testing", { t: T.places[test.track.id] })); }
    else if (!running && !test) setStatus(say("going", { g: world.gen }));
    run(!running);
  });
  $("skip").addEventListener("click", function () { over = 0; world.finish(); leader = null; bred(); draw(); });
  $("new").addEventListener("click", function () { run(false); reset(T.reset); });
  $("test").addEventListener("click", startTest);
  $("back").addEventListener("click", backToTraining);
  $("draw").addEventListener("click", function () { if (drawing) cancelDrawing(); else startDrawing(); });
  function sliders() { $("rate-out").textContent = say("rate", { n: $("rate").value }); $("pop-out").textContent = say("pop", { n: $("pop").value }); $("rate").setAttribute("aria-valuetext", $("rate-out").textContent); $("pop").setAttribute("aria-valuetext", $("pop-out").textContent); }
  $("rate").addEventListener("input", function () { world.rate = Number($("rate").value) / 100; sliders(); });
  $("pop").addEventListener("input", function () { world.size = Number($("pop").value); sliders(); });
  function redraw() { ground = null; ink(); draw(); drawChart(); }
  if (global.ResizeObserver) { var ro = new ResizeObserver(redraw); ro.observe(cv); ro.observe(net); }
  new MutationObserver(redraw).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  ink(); sliders(); reset(T.hello);
  root.__cars = { world: function () { return world; }, tracks: tracks };
  root.setAttribute("data-ready", "1");
})(typeof window === "undefined" ? globalThis : window);
