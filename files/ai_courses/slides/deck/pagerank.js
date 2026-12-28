/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* PageRank simülatörü (Yapay Zekâ ve Veri Dersleri Rehberi, Bölüm 28): Türkçe ve İngilizce sayfa bu dosyayı ortak kullanır.
   PR(p) = (1 - d)/N + d * ( bağlantı veren q'ların toplamı PR(q)/L(q) + çıkmaz sayfaların toplamı / N )
   Çıkmaz sayfa: hiç bağlantısı olmayan sayfa. Gezgin oradan, d ne olursa olsun, rastgele bir sayfaya gider.
   Bu tanımla değerlerin toplamı hep 1'dir ve gezginle hesap aynı zinciri anlatır. */
(function (global) {
  "use strict";
  var TOL = 1e-6, CAP = 5000, SWING = 60, LETTERS = "ABCDEFGHI";

  /* ---------- hesap ---------- */
  /* out[i]: i sayfasının bağlantı verdiği sayfaların sıra numaraları */
  function once(out, d, v) {
    var n = out.length, r = [], hang = 0, i, j;
    for (i = 0; i < n; i++) { r.push(0); if (!out[i].length) hang += v[i]; }
    for (i = 0; i < n; i++) for (j = 0; j < out[i].length; j++) r[out[i][j]] += v[i] / out[i].length;
    for (i = 0; i < n; i++) r[i] = (1 - d) / n + d * (r[i] + hang / n);
    return r;
  }
  /* eşit paydan başlar, toplam değişim TOL'ün altına inince durur; inmezse ilk SWING tur kalır */
  function iterate(out, d) {
    var n = out.length, v = out.map(function () { return 1 / n; }), rows = [v], k, w, s, i;
    for (k = 0; k < CAP; k++) {
      w = once(out, d, v); s = 0;
      for (i = 0; i < n; i++) s += Math.abs(w[i] - v[i]);
      rows.push(w); v = w;
      if (s < TOL) return { rows: rows, settled: true };
    }
    return { rows: rows.slice(0, SWING + 1), settled: false };
  }
  /* d = 1 iken çıkışı olmayan sayfa grupları (çıkmaz sayfa her yere gittiği için tuzak değildir) */
  function traps(out) {
    var n = out.length, reach = out.map(function (o, i) {
      var seen = {}, st = [i], x, y, j; seen[i] = 1;
      while (st.length) { x = st.pop(); y = out[x].length ? out[x] : out.map(function (_, q) { return q; }); for (j = 0; j < y.length; j++) if (!seen[y[j]]) { seen[y[j]] = 1; st.push(y[j]); } }
      return seen;
    }), list = [], done = {}, i, c;
    for (i = 0; i < n; i++) {
      if (done[i]) continue;
      c = Object.keys(reach[i]).map(Number);
      if (c.every(function (j) { return reach[j][i]; })) { c.forEach(function (j) { done[j] = 1; }); list.push(c); }
    }
    return list;
  }
  function rng(seed) { var a = seed >>> 0; return function () { a = a + 0x6D2B79F5 >>> 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  /* gezginin bir adımı: [yeni sayfa, "link" | "jump" | "stuck"] */
  function hop(out, d, at, rnd) {
    var o = out[at];
    if (!o.length) return [Math.floor(rnd() * out.length), "stuck"];
    if (rnd() < d) return [o[Math.floor(rnd() * o.length)], "link"];
    return [Math.floor(rnd() * out.length), "jump"];
  }

  /* ---------- hazır ağlar: konum (0-1) ve bağlantılar ---------- */
  var WEBS = {
    site: { at: { A: [.5, .47], B: [.16, .2], C: [.84, .2], D: [.86, .8], E: [.14, .8], F: [.5, .9] }, links: "AB AC AD BA BE CA DA DC EB EF FA" },
    dead: { at: { A: [.16, .24], B: [.5, .14], C: [.33, .8], D: [.86, .24], E: [.76, .78] }, links: "AB AC BC BE CA DB DE CE" },
    trap: { at: { A: [.12, .22], B: [.12, .8], C: [.38, .2], D: [.64, .18], E: [.88, .34], F: [.72, .84] }, links: "AB AC BC CA CD DB DE EF FE" },
    farm: { at: { A: [.1, .2], B: [.1, .8], C: [.32, .5], D: [.42, .14], E: [.68, .5], F: [.62, .92], G: [.92, .84], H: [.93, .22], I: [.68, .1] }, links: "AB AC BA BC CA CD DA DE EF EG EH EI FE GE HE IE" }
  };
  function outOf(ids, links) { return ids.map(function (p) { return ids.map(function (_, j) { return j; }).filter(function (j) { return links[p + ids[j]]; }); }); }
  function parse(id) { var w = WEBS[id], ids = Object.keys(w.at), links = {}; w.links.split(" ").forEach(function (e) { links[e] = true; }); return { ids: ids, links: links, at: w.at }; }

  if (typeof module !== "undefined" && module.exports) { module.exports = { once: once, iterate: iterate, traps: traps, hop: hop, rng: rng, parse: parse, outOf: outOf, WEBS: WEBS }; return; }

  /* ---------- sayfa ---------- */
  var root = document.getElementById("yz-rank"); if (!root) return;
  var host = root.closest("[lang]"), EN = !!host && host.getAttribute("lang") === "en";
  var T = EN ? {
    start: "Start", pause: "Pause", ready: "The surfer starts on page {p}. Press Start, or take one step at a time.",
    link: "{a} → {b}: the surfer clicked a link.", jump: "{a} ⇢ {b}: the surfer got bored and jumped to a random page.", same: "{a}: the surfer jumped, and chance picked the same page again.",
    stuck: "{a} has no links, so the surfer went to a random page: {b}.", many: "{n} steps so far. The largest gap is {d} points.",
    moved: "{p} is selected: {i} in, {o} out. Drag it, or move it with the arrow keys.", arm: "Link from {p} to which page? Click or tap it.", armFirst: "Link mode: choose a page, then the page it should link to. Doing it again removes the link.",
    linkOn: "Added the link {a} → {b}. The surfer starts counting again.", linkOff: "Removed the link {a} → {b}. The surfer starts counting again.", drag: "Move mode: drag the pages wherever you like. The ranks do not depend on their positions.",
    added: "Added page {p}. Nothing links to it yet, and it has no links of its own.", removed: "Removed page {p} and its links.",
    fine: "d = {d}. The calculation settled after {k} rounds.", zero: "d = 0. The surfer ignores the links, so every page gets the same share.",
    swing: "d = 1. The calculation never settles: the values keep swinging. The visit shares still level out.", swingMany: "d = 1. There are {m} traps, and the values keep swinging. The surfer ends up in only one of the traps.",
    swingOne: "d = 1. The surfer never leaves the trap {g}, and the calculation keeps swinging instead of settling.", allDead: "d = 1. The surfer now follows every link and goes to a random page only from a page with no links.",
    one: "d = 1. The surfer never jumps out of the trap {g}. Every page outside it ends up at zero.", several: "d = 1. There are {m} traps. The surfer falls into one of them and stays there, so the two columns will not agree.", all: "d = 1. Every page can still be reached from every other page, so this web has a ranking even without jumps.",
    web: "A web of {n} pages. {l}. Press a letter to select a page, Shift and a letter to add or remove a link to it, the arrow keys to move it, Delete to remove it.", to: "{a} links to {b}", none: "{a} has no links", chart: "Calculated values from round 0 to round {k}. In round {r}: {v}", num: "{v}%", pts: "{v}", round: "{r} of {k}"
  } : {
    start: "Başlat", pause: "Durdur", ready: "Gezgin {p} sayfasından başlıyor. Başlat'a bas ya da adım adım ilerle.",
    link: "{a} → {b}: gezgin bir bağlantıya tıkladı.", jump: "{a} ⇢ {b}: gezgin sıkıldı, rastgele bir sayfaya sıçradı.", same: "{a}: gezgin sıçradı ama şansına yine aynı sayfa çıktı.",
    stuck: "{a} sayfasında bağlantı yok. Gezgin rastgele bir sayfaya gitti: {b}.", many: "Şu ana kadar {n} adım. En büyük fark {d} puan.",
    moved: "{p} seçili: gelen {i}, giden {o} bağlantı. Sürükleyerek ya da ok tuşlarıyla taşı.", arm: "{p} hangi sayfaya bağlansın? O sayfaya dokun.", armFirst: "Bağlama açık: önce bir sayfaya, sonra bağlanacağı sayfaya dokun. Aynısını yinelersen bağlantı silinir.",
    linkOn: "{a} → {b} bağlantısı eklendi. Gezgin saymaya baştan başlıyor.", linkOff: "{a} → {b} bağlantısı silindi. Gezgin saymaya baştan başlıyor.", drag: "Taşıma açık: sayfaları istediğin yere sürükle. Yerleri puanı değiştirmez.",
    added: "{p} sayfası eklendi. Henüz ne gelen ne giden bağlantısı var.", removed: "{p} sayfası bağlantılarıyla birlikte silindi.",
    fine: "d = {d}. Hesap {k} turda yerine oturdu.", zero: "d = 0. Gezgin bağlantılara hiç bakmaz, bütün sayfaların payı eşittir.",
    swing: "d = 1. Hesap yerine oturmuyor, değerler sürekli gidip geliyor. Ziyaret payları yine de durulur.", swingMany: "d = 1. {m} tuzak var ve değerler sürekli gidip geliyor. Gezgin tuzakların yalnız birinde kalır.",
    swingOne: "d = 1. Gezgin {g} tuzağından çıkamaz. Hesap da yerine oturmaz, değerler gidip gelir.", allDead: "d = 1. Gezgin artık hep bağlantılara tıklar. Yalnız bağlantısı olmayan sayfadan rastgele bir yere gider.",
    one: "d = 1. Gezgin {g} tuzağından hiç çıkamaz. Dışarıda kalan her sayfanın payı sıfıra iner.", several: "d = 1. {m} tuzak var. Gezgin birine düşer ve orada kalır, bu yüzden iki sütun birbirini tutmaz.", all: "d = 1. Her sayfadan ötekilerin hepsine gidilebiliyor, bu ağ sıçrama olmadan da sıralanır.",
    web: "{n} sayfalık ağ. {l}. Harfe basınca sayfa seçilir, Shift ile harf o sayfaya bağlantı ekler ya da siler, ok tuşları taşır, Delete siler.", to: "{a} şunlara bağlı: {b}", none: "{a} sayfasında bağlantı yok", chart: "0. turdan {k}. tura kadar hesaplanan değerler. {r}. turda: {v}", num: "%{v}", pts: "{v}", round: "{r} / {k}"
  };
  function $(id) { return document.getElementById("yz-rank-" + id); }
  function say(k, o) { return T[k].replace(/\{(\w)\}/g, function (_, x) { return o[x]; }); }
  function num(v, n) { return v.toFixed(n).replace(".", EN ? "." : ","); }
  function pct(v) { return say("num", { v: num(v * 100, 1) }); }
  function big(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, EN ? "," : "."); }
  function status(t) { $("status").textContent = t; }

  var cv = $("web"), chart = $("chart"), range = $("round"), damp = $("d");
  var calm = global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)");
  var HUES = [205, 28, 140, 330, 265, 50, 0, 175, 95], INK = {};
  var webId = "site", ids, links, pos, out, calc, k = 0, d = .85, rnd = rng((Date.now() & 0xffffff) + 1);
  var at = 0, count, steps, jumps, picked = null, mode = "move", armed = null, grab = null, running = false, speed = 1, ride = null, last = "";
  var RATE = { 1: 1.4, 10: 14, 100: 140 };

  function ink() {
    var probe = document.createElement("i"); root.appendChild(probe);
    ["text", "bg", "link", "accent", "muted", "border"].forEach(function (n) { probe.style.cssText = "transition:none !important;color:var(--ds-" + n + ") !important"; INK[n] = getComputedStyle(probe).color; });
    probe.remove(); INK.dark = document.documentElement.getAttribute("data-theme") === "dark";
  }
  function fill(p) { return "hsl(" + HUES[LETTERS.indexOf(p)] + "," + (INK.dark ? "55%,68%)" : "72%,76%)"); }
  function line(p) { return "hsl(" + HUES[LETTERS.indexOf(p)] + "," + (INK.dark ? "60%,68%)" : "65%,40%)"); }
  function fit(c) {
    var r = Math.min(3, (global.devicePixelRatio || 1) * 1.25), w = c.clientWidth, h = c.clientHeight, g = c.getContext("2d");
    if (c.width !== Math.round(w * r) || c.height !== Math.round(h * r)) { c.width = Math.round(w * r); c.height = Math.round(h * r); }
    g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h); return { g: g, w: w, h: h };
  }

  /* ---------- çizim ---------- */
  function scale() { return Math.max(.62, Math.min(1, cv.clientWidth / 480)); }
  function xy(p) { var s = 30 * scale(); return [s + pos[p][0] * (cv.clientWidth - 2 * s), s + pos[p][1] * (cv.clientHeight - 2 * s - 14)]; }
  function radius(i) { return Math.max(13, 60 * Math.sqrt(calc.rows[k][i]) * scale()); }
  function curve(a, b) {
    var p = xy(a), q = xy(b), bend = links[a + b] && links[b + a] ? .17 : 0;
    return [p, [(p[0] + q[0]) / 2 - (q[1] - p[1]) * bend, (p[1] + q[1]) / 2 + (q[0] - p[0]) * bend], q];
  }
  function along(c, t) { var u = 1 - t; return [u * u * c[0][0] + 2 * u * t * c[1][0] + t * t * c[2][0], u * u * c[0][1] + 2 * u * t * c[1][1] + t * t * c[2][1]]; }
  function paintLink(g, a, b, on) {
    var c = curve(a, b), ra = radius(ids.indexOf(a)) + 2, rb = radius(ids.indexOf(b)) + 4, pts = [], i, p, e, f, w;
    for (i = 0; i <= 60; i++) { p = along(c, i / 60); if (Math.hypot(p[0] - c[0][0], p[1] - c[0][1]) > ra && Math.hypot(p[0] - c[2][0], p[1] - c[2][1]) > rb) pts.push(p); }
    if (pts.length < 2) return;
    g.strokeStyle = g.fillStyle = on ? INK.accent : INK.muted; g.lineWidth = on ? 2.8 : 1.6; g.globalAlpha = on ? 1 : .85;
    e = pts[pts.length - 1]; f = pts[Math.max(0, pts.length - 4)]; w = Math.atan2(e[1] - f[1], e[0] - f[0]);
    g.beginPath(); pts.forEach(function (q, j) { if (j) g.lineTo(q[0], q[1]); else g.moveTo(q[0], q[1]); }); g.stroke();
    g.beginPath(); g.moveTo(e[0] + Math.cos(w) * 3, e[1] + Math.sin(w) * 3); g.lineTo(e[0] - Math.cos(w - .45) * 9, e[1] - Math.sin(w - .45) * 9); g.lineTo(e[0] - Math.cos(w + .45) * 9, e[1] - Math.sin(w + .45) * 9); g.fill(); g.globalAlpha = 1;
  }
  function paintSurfer(g, x, y) {
    g.save(); g.translate(x, y); g.lineJoin = "round";
    [[INK.bg, 5], [INK.accent, 0]].forEach(function (s) {
      g.fillStyle = g.strokeStyle = s[0]; g.lineWidth = s[1]; g.beginPath(); g.arc(0, -8, 4.6, 0, 7); g.moveTo(-6.5, 8); g.quadraticCurveTo(-6.5, -2, 0, -2); g.quadraticCurveTo(6.5, -2, 6.5, 8); g.closePath(); if (s[1]) g.stroke(); g.fill();
    });
    g.restore();
  }
  function perch(i) { var p = xy(ids[i]), r = radius(i); return [p[0] + r * .72, p[1] - r * .72]; }
  function drawWeb() {
    var f = fit(cv), g = f.g, t = ride ? Math.min(1, ride.t) : 1, p, q, c;
    g.lineCap = "round";
    if (ride && ride.kind !== "link") { p = xy(ids[ride.a]); q = xy(ids[ride.b]); g.strokeStyle = INK.accent; g.lineWidth = 2; g.setLineDash([3, 6]); g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); g.setLineDash([]); }
    Object.keys(links).forEach(function (e) { paintLink(g, e[0], e[1], !!ride && ride.kind === "link" && ids[ride.a] === e[0] && ids[ride.b] === e[1]); });
    if (armed && grab && grab.x !== undefined) { p = xy(armed); g.strokeStyle = INK.link; g.lineWidth = 2.5; g.setLineDash([6, 5]); g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(grab.x, grab.y); g.stroke(); g.setLineDash([]); }
    ids.forEach(function (id, i) {
      var c0 = xy(id), r = radius(i), sel = id === armed || id === picked;
      g.beginPath(); g.arc(c0[0], c0[1], r, 0, 7); g.fillStyle = fill(id); g.fill();
      g.lineWidth = sel ? 3.5 : 1.6; g.strokeStyle = sel ? INK.link : INK.text; if (!out[i].length) g.setLineDash([5, 4]); g.stroke(); g.setLineDash([]);
      g.fillStyle = "#14171c"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = "800 " + (r > 19 ? 17 : 14) + "px system-ui, sans-serif"; g.fillText(id, c0[0], c0[1] + (r > 24 ? -6 : 1));
      if (r > 24) { g.font = "600 12px system-ui, sans-serif"; g.fillText(pct(calc.rows[k][i]), c0[0], c0[1] + 10); }
    });
    if (ride && t < 1) { t = t * t * (3 - 2 * t); c = ride.kind === "link" ? curve(ids[ride.a], ids[ride.b]) : [xy(ids[ride.a]), null, xy(ids[ride.b])]; if (!c[1]) c[1] = [(c[0][0] + c[2][0]) / 2, (c[0][1] + c[2][1]) / 2]; p = along(c, t); } else p = perch(at);
    paintSurfer(g, p[0], p[1]);
    if (last) { g.font = "600 12.5px system-ui, sans-serif"; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.lineJoin = "round"; g.lineWidth = 4; g.strokeStyle = INK.bg; g.strokeText(last, 10, f.h - 8); g.fillStyle = INK.text; g.fillText(last, 10, f.h - 8); }
  }
  function drawChart() {
    var f = fit(chart), g = f.g, n = calc.rows.length - 1, top = 0, x0 = 30, x1 = f.w - 20, y0 = f.h - 16, y1 = 7, tags;
    calc.rows.forEach(function (r) { r.forEach(function (v) { if (v > top) top = v; }); }); top = Math.max(.2, Math.ceil(top * 10 - 1e-9) / 10);
    function X(i) { return x0 + (x1 - x0) * i / Math.max(1, n); } function Y(v) { return y0 - (y0 - y1) * v / top; }
    g.font = "600 11px system-ui, sans-serif"; g.textBaseline = "middle"; g.textAlign = "right"; g.lineWidth = 1; g.strokeStyle = INK.border;
    [0, top / 2, top].forEach(function (v) { g.beginPath(); g.moveTo(x0, Y(v)); g.lineTo(x1, Y(v)); g.stroke(); g.fillStyle = INK.text; g.fillText(say("num", { v: Math.round(v * 100) }), x0 - 4, Y(v)); });
    g.strokeStyle = INK.text; g.setLineDash([3, 3]); g.beginPath(); g.moveTo(X(k), y1); g.lineTo(X(k), y0); g.stroke(); g.setLineDash([]);
    g.lineJoin = "round"; ids.forEach(function (id, i) {
      g.strokeStyle = g.fillStyle = line(id); g.lineWidth = id === picked ? 3.2 : 1.8; g.beginPath(); calc.rows.forEach(function (r, j) { if (j) g.lineTo(X(j), Y(r[i])); else g.moveTo(X(j), Y(r[i])); }); g.stroke();
      g.beginPath(); g.arc(X(k), Y(calc.rows[k][i]), 3, 0, 7); g.fill();
    });
    tags = ids.map(function (id, i) { return [id, Y(calc.rows[n][i])]; }).sort(function (a, b) { return a[1] - b[1]; });
    tags.forEach(function (t, i) { if (i && t[1] < tags[i - 1][1] + 10.5) t[1] = tags[i - 1][1] + 10.5; });
    for (var i = tags.length - 1, lim = f.h - 6; i >= 0; i--) { if (tags[i][1] > lim) tags[i][1] = lim; lim = tags[i][1] - 10.5; }
    g.textAlign = "left"; g.font = "800 11px system-ui, sans-serif"; tags.forEach(function (t) { g.fillStyle = line(t[0]); g.fillText(t[0], x1 + 7, t[1]); });
    g.textBaseline = "alphabetic"; g.font = "600 11px system-ui, sans-serif"; g.fillStyle = INK.text; g.fillText("0", x0 - 3, f.h - 3); g.textAlign = "right"; g.fillText(n, x1 + 2, f.h - 3);
    chart.setAttribute("aria-label", say("chart", { k: n, r: k, v: ids.map(function (id, j) { return id + " " + pct(calc.rows[k][j]); }).join(", ") }));
  }

  /* ---------- liste ---------- */
  var rows = [];
  function list() {
    var v = calc.rows[k], order = ids.map(function (_, i) { return i; }).sort(function (a, b) { return Math.abs(v[b] - v[a]) > 1e-9 ? v[b] - v[a] : a - b; }), top = .01, box = $("list"), gap = 0, end = calc.rows[calc.rows.length - 1];
    ids.forEach(function (_, i) { var s = steps ? count[i] / steps : 0; top = Math.max(top, v[i], s); gap = Math.max(gap, Math.abs(s - end[i])); });
    while (rows.length < ids.length) { var r = document.createElement("div"); r.className = "yz-rank__row"; r.setAttribute("role", "row"); r.innerHTML = '<b role="cell"></b><span class="yz-rank__bar" role="presentation"><i></i><u></u></span><span role="cell"></span><span role="cell"></span>'; box.appendChild(r); rows.push(r); }
    while (rows.length > ids.length) rows.pop().remove();
    order.forEach(function (i, n) {
      var c = rows[n].children, s = steps ? count[i] / steps : 0;
      c[0].textContent = ids[i]; c[0].style.background = fill(ids[i]); c[1].children[0].style.width = v[i] / top * 100 + "%"; c[1].children[0].style.background = line(ids[i]);
      c[1].children[1].style.left = s / top * 100 + "%"; c[1].children[1].hidden = !steps; c[2].textContent = pct(v[i]); c[3].textContent = steps ? pct(s) : "–";
      rows[n].classList.toggle("is-on", ids[i] === picked);
    });
    $("steps").textContent = big(steps); $("jumps").textContent = steps ? pct(jumps / steps) : "–"; $("gap").textContent = steps ? num(gap * 100, 1) : "–";
    return gap;
  }
  function draw() { drawWeb(); drawChart(); list(); }
  function buttons() {
    $("go").textContent = running ? T.pause : T.start;
    [["data-web", webId], ["data-speed", String(speed)], ["data-mode", mode]].forEach(function (s) { root.querySelectorAll("[" + s[0] + "]").forEach(function (b) { var on = b.getAttribute(s[0]) === s[1]; b.classList.toggle("is-primary", on); b.setAttribute("aria-pressed", on); }); });
    $("add").disabled = ids.length >= LETTERS.length; $("cut").disabled = !picked || ids.length <= 2; cv.classList.toggle("is-link", mode === "link");
  }
  function label() {
    cv.setAttribute("aria-label", say("web", { n: ids.length, l: ids.map(function (p, i) { return out[i].length ? say("to", { a: p, b: out[i].map(function (j) { return ids[j]; }).join(", ") }) : say("none", { a: p }); }).join("; ") }));
    var n = calc.rows.length - 1; range.max = n; range.value = k; $("round-out").textContent = say("round", { r: k, k: n }); $("d-out").textContent = num(d, 2); damp.setAttribute("aria-valuetext", num(d, 2)); range.setAttribute("aria-valuetext", $("round-out").textContent);
  }

  /* ---------- değişiklikler ---------- */
  function recount() { count = ids.map(function () { return 0; }); steps = jumps = 0; at = Math.floor(rnd() * ids.length); ride = null; last = ""; }
  function solve() { out = outOf(ids, links); calc = iterate(out, d); k = calc.rows.length - 1; recount(); label(); buttons(); draw(); }
  function verdict() {
    if (d === 0) return T.zero;
    if (d < 1) return say("fine", { d: num(d, 2), k: calc.rows.length - 1 });
    var t = traps(out), whole = t[0].length === ids.length, g = t[0].map(function (i) { return ids[i]; });
    g = g.length > 1 ? g.slice(0, -1).join(", ") + (EN ? " and " : " ve ") + g[g.length - 1] : g[0];
    if (!calc.settled) return say(t.length > 1 ? "swingMany" : whole ? "swing" : "swingOne", { m: t.length, g: g });
    if (t.length > 1) return say("several", { m: t.length });
    if (whole) return out.every(function (o) { return o.length; }) ? T.all : T.allDead;
    return say("one", { g: g });
  }
  function load(id) { var w = parse(id); webId = id; ids = w.ids; links = w.links; pos = {}; ids.forEach(function (p) { pos[p] = w.at[p].slice(); }); picked = armed = null; stop(); solve(); status(say("ready", { p: ids[at] })); }
  function toggle(a, b) { var on = !links[a + b]; if (on) links[a + b] = true; else delete links[a + b]; webId = ""; solve(); status(say(on ? "linkOn" : "linkOff", { a: a, b: b })); }
  function pick(p) { var i = ids.indexOf(p), n = 0; picked = p; out.forEach(function (o) { if (o.indexOf(i) >= 0) n++; }); buttons(); draw(); status(say("moved", { p: p, i: n, o: out[i].length })); }
  function add() {
    var p = LETTERS.split("").filter(function (c) { return ids.indexOf(c) < 0; })[0], best = null, far = -1, x, y, m; if (!p) return;
    for (x = 0; x <= 10; x++) for (y = 0; y <= 8; y++) { m = Math.min.apply(null, ids.map(function (q) { return Math.hypot((pos[q][0] - x / 10) * 1.6, pos[q][1] - y / 8); })); if (m > far + 1e-9) { far = m; best = [x / 10, y / 8]; } }
    ids.push(p); ids.sort(); pos[p] = best; webId = ""; picked = p; armed = null; solve(); status(say("added", { p: p }));
  }
  function cut() {
    var p = picked; if (!p || ids.length <= 2) return;
    ids = ids.filter(function (q) { return q !== p; }); Object.keys(links).forEach(function (e) { if (e.indexOf(p) >= 0) delete links[e]; }); delete pos[p]; picked = armed = null; webId = ""; solve(); status(say("removed", { p: p })); if (document.activeElement === document.body) cv.focus({ preventScroll: true });
  }

  /* ---------- gezgin ---------- */
  function step() { var a = at, r = hop(out, d, at, rnd); at = r[0]; steps++; count[at]++; if (r[1] !== "link") jumps++; return { a: a, b: at, kind: r[1], t: 1 }; }
  function tell(m) { return say(m.kind === "link" ? "link" : m.kind === "stuck" ? "stuck" : m.a === m.b ? "same" : "jump", { a: ids[m.a], b: ids[m.b] }); }
  function begin(m) { ride = m; ride.t = calm && calm.matches ? 1 : 0; last = ids[m.a] + (m.kind === "link" ? " → " : " ⇢ ") + ids[m.b]; }
  function stop() { running = false; }
  function run() { if (!frame.on) { frame.on = true; frame.was = 0; requestAnimationFrame(frame); } }
  function frame(now) {
    var gap = frame.was ? Math.min(.1, (now - frame.was) / 1000) : 0, n; frame.was = now;
    if (ride) ride.t += gap / .42;
    if (running) {
      frame.bank = (frame.bank || 0) + gap * RATE[speed]; n = Math.floor(frame.bank); frame.bank -= n;
      if (n) { if (speed === 1) begin(step()); else { ride = null; while (n--) step(); last = ""; } }
      if (n || now - (frame.seen || 0) > 120) { frame.seen = now; list(); }
    }
    if (ride && ride.t >= 1 && !running) ride = null;
    drawWeb();
    if (running || ride) requestAnimationFrame(frame); else frame.on = false;
  }

  /* ---------- fare, parmak, klavye ---------- */
  function where(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * cv.clientWidth, (e.clientY - r.top) / r.height * cv.clientHeight]; }
  function hit(p) { var best = null, m = 1e9; ids.forEach(function (id, i) { var c = xy(id), q = Math.hypot(c[0] - p[0], c[1] - p[1]); if (q < Math.max(radius(i) + 4, 22) && q < m) { m = q; best = id; } }); return best; }
  /* sayfaya dokunan parmak ekranı kaydırmaz; boş yere dokunan kaydırır */
  cv.addEventListener("touchstart", function (e) { if (hit(where(e.touches[0]))) e.preventDefault(); }, { passive: false });
  cv.addEventListener("pointerdown", function (e) {
    if (e.button) return; var p = where(e), h = hit(p); if (!h) { if (armed || picked) { armed = picked = null; buttons(); draw(); if (mode === "link") status(T.armFirst); } return; }
    cv.setPointerCapture(e.pointerId); grab = { id: h, from: p, dx: xy(h)[0] - p[0], dy: xy(h)[1] - p[1], held: armed };
    if (mode === "link") { if (!armed) { armed = h; picked = h; buttons(); draw(); status(say("arm", { p: h })); } } else pick(h);
  });
  cv.addEventListener("pointermove", function (e) {
    var p = where(e); if (!grab) { cv.style.cursor = hit(p) ? mode === "link" ? "crosshair" : "grab" : ""; return; }
    if (!grab.far && Math.hypot(p[0] - grab.from[0], p[1] - grab.from[1]) < 5) return; grab.far = true;
    if (mode === "link") { if (grab.held) return; grab.x = p[0]; grab.y = p[1]; } else { var s = 30 * scale(); pos[grab.id] = [clamp((p[0] + grab.dx - s) / (cv.clientWidth - 2 * s)), clamp((p[1] + grab.dy - s) / (cv.clientHeight - 2 * s - 14))]; }
    drawWeb();
  });
  function clamp(v) { return Math.max(0, Math.min(1, v)); }
  cv.addEventListener("pointerup", function (e) {
    if (!grab) return; var h = hit(where(e)), q = grab, a = armed; grab = null;
    if (mode === "link") {
      if (q.far && !q.held) { armed = null; if (h && h !== q.id) toggle(q.id, h); else { drawWeb(); status(T.armFirst); } }
      else if (q.held) { armed = null; if (q.id !== a) toggle(a, q.id); else { drawWeb(); status(T.armFirst); } }
    }
    drawWeb();
  });
  cv.addEventListener("pointercancel", function () { grab = null; armed = null; drawWeb(); });
  cv.addEventListener("keydown", function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var c = /^[ıiİI]$/.test(e.key) ? "I" : e.key.length === 1 ? e.key.toUpperCase() : "", m = { ArrowLeft: [-.02, 0], ArrowRight: [.02, 0], ArrowUp: [0, -.03], ArrowDown: [0, .03] }[e.key];
    if (c && ids.indexOf(c) >= 0) { if (e.shiftKey && picked && picked !== c) toggle(picked, c); else pick(c); }
    else if (m && picked) { pos[picked] = [clamp(pos[picked][0] + m[0]), clamp(pos[picked][1] + m[1])]; drawWeb(); }
    else if ((e.key === "Delete" || e.key === "Backspace") && picked) cut();
    else if (e.key === "Escape" && (picked || armed)) { picked = armed = null; buttons(); draw(); }
    else return;
    e.preventDefault();
  });

  root.querySelectorAll("[data-web]").forEach(function (b) { b.addEventListener("click", function () { load(b.getAttribute("data-web")); }); });
  root.querySelectorAll("[data-speed]").forEach(function (b) { b.addEventListener("click", function () { speed = Number(b.getAttribute("data-speed")); buttons(); }); });
  root.querySelectorAll("[data-mode]").forEach(function (b) { b.addEventListener("click", function () { mode = b.getAttribute("data-mode"); armed = null; buttons(); drawWeb(); status(mode === "link" ? T.armFirst : T.drag); }); });
  function sofar() { return say("many", { n: big(steps), d: num(list() * 100, 1) }); }
  $("go").addEventListener("click", function () { running = !running; frame.bank = 0; buttons(); if (running) { status(""); run(); } else if (steps) status(sofar()); });
  $("step").addEventListener("click", function () { stop(); buttons(); begin(step()); status(tell(ride)); list(); drawWeb(); run(); });
  $("many").addEventListener("click", function () { for (var i = 0; i < 10000; i++) step(); ride = null; last = ""; status(sofar()); drawWeb(); });
  $("reset").addEventListener("click", function () { stop(); recount(); buttons(); draw(); status(say("ready", { p: ids[at] })); });
  $("add").addEventListener("click", add); $("cut").addEventListener("click", cut);
  damp.addEventListener("input", function () { d = Number(damp.value) / 100; solve(); status(verdict()); });
  range.addEventListener("input", function () { k = Number(range.value); label(); draw(); });
  function redraw() { ink(); draw(); }
  ink(); load("site");
  if (global.ResizeObserver) { var ro = new ResizeObserver(redraw); ro.observe(cv); ro.observe(chart); }
  new MutationObserver(redraw).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
})(typeof window !== "undefined" ? window : globalThis);
