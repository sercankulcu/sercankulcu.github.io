/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Önbellek Yarışı: aynı matrisi satır satır ve sütun sütun gezen iki döngü, tek düzeyli önbellek modeli (LRU). */
(function () {
  "use strict";

  var HIT = 4, MISS = 200;

  /* cfg: rows, cols (gezilen), width (bellekteki satır genişliği), lines, ways, size (satır başına int) */
  function run(cfg, byColumn) {
    var sets = cfg.lines / cfg.ways, slots = [], used = [], out = [], a, b, k = 0, cycles = 0;
    for (a = 0; a < cfg.lines; a++) { slots.push(-1); used.push(-1); }
    var outer = byColumn ? cfg.cols : cfg.rows, inner = byColumn ? cfg.rows : cfg.cols;
    for (a = 0; a < outer; a++) for (b = 0; b < inner; b++) {
      var r = byColumn ? b : a, c = byColumn ? a : b;
      var line = Math.floor((r * cfg.width + c) / cfg.size), first = (line % sets) * cfg.ways, at = -1, old = first, w;
      for (w = first; w < first + cfg.ways; w++) {
        if (slots[w] === line) at = w;
        if (used[w] < used[old]) old = w;
      }
      var hit = at >= 0, gone = -1;
      if (!hit) { at = old; gone = slots[at]; slots[at] = line; }
      used[at] = k;
      out.push({ r: r, c: c, line: line, slot: at, hit: hit, gone: gone, start: cycles, head: b === 0 });
      cycles += hit ? HIT : MISS;
      k++;
    }
    return { steps: out, cycles: cycles };
  }
  /* ilk k erişimden sonra önbellekteki satırlar */
  function contents(cfg, res, k) {
    var s = [], i;
    for (i = 0; i < cfg.lines; i++) s.push(-1);
    for (i = 0; i < k; i++) s[res.steps[i].slot] = res.steps[i].line;
    return s;
  }
  if (typeof module !== "undefined" && module.exports) { module.exports = { run: run, contents: contents }; return; }

  var root = document.getElementById("ob-sim");
  if (!root) return;
  var $ = function (id) { return document.getElementById("ob-" + id); };
  var EN = root.closest("[lang]").lang === "en", LOC = EN ? "en-US" : "tr-TR";
  var T = EN ? {
    names: ["Row by row", "Column by column"],
    play: "Start the race (Space)", pause: "Pause (Space)",
    ready: "The same matrix, the same additions, two loop orders. Press play to race them, or take one access at a time.",
    racing: "Racing. On a miss the loop stands still until the line arrives from memory.",
    onefirst: function (n, left) { return "<b>" + n + "</b> is done. The other loop still has " + left + " accesses to go."; },
    hit: function (n, m) { return "<b>" + n + ":</b> " + m + " is in the cache, " + HIT + " cycles."; },
    miss: function (n, m, l, g) { return "<b>" + n + ":</b> " + m + " is a miss. " + l + " comes in from memory" + (g ? " and pushes out " + g : "") + ", " + MISS + " cycles."; },
    done: function (n) { return "<b>" + n + ":</b> finished."; },
    tie: function (n, c) { return "Both loops made " + n + " accesses and took " + c + " cycles. Here the order makes no difference."; },
    win: function (n, w, a, b, x) { return "Both loops made " + n + " accesses. <b>" + w + "</b> took " + a + " cycles, the other " + b + ": " + x + " times as many."; },
    map: function (n, k, t) { return n + ": the matrix in memory, " + k + " of " + t + " elements read"; },
    set: "set", own: "Your own settings", pad: " + 4 padding", empty: "empty"
  } : {
    names: ["Satır satır", "Sütun sütun"],
    play: "Yarışı başlat (Boşluk)", pause: "Duraklat (Boşluk)",
    ready: "Matris aynı, toplama aynı, yalnız döngülerin sırası farklı. Yarışı başlat ya da erişimleri birer birer izle.",
    racing: "Yarış sürüyor. Iskalayan döngü, satır bellekten gelene kadar bekler.",
    onefirst: function (n, left) { return "<b>" + n + "</b> gezen döngü bitti. Ötekinin önünde " + left + " erişim daha var."; },
    hit: function (n, m) { return "<b>" + n + ":</b> " + m + " önbellekte, " + HIT + " çevrim."; },
    miss: function (n, m, l, g) { return "<b>" + n + ":</b> " + m + " önbellekte yok. Bellekten " + l + " getirilir" + (g ? ", " + g + " atılır" : "") + "; " + MISS + " çevrim."; },
    done: function (n) { return "<b>" + n + ":</b> bitti."; },
    tie: function (n, c) { return "İki döngü de " + n + " erişim yaptı ve " + c + " çevrim harcadı. Burada sıranın önemi yok."; },
    win: function (n, w, a, b, x) { return "İki döngü de " + n + " erişim yaptı. <b>" + w + "</b> gezen " + a + ", öteki " + b + " çevrim harcadı: " + x + " katı."; },
    map: function (n, k, t) { return n + ": bellekteki matris, " + t + " elemandan " + k + " tanesi okundu"; },
    set: "küme", own: "Kendi ayarın", pad: " + 4 dolgu", empty: "boş"
  };
  /* boyutlar: satır, gezilen sütun, bellekteki genişlik */
  var SIZES = [[8, 8, 8], [16, 16, 16], [8, 32, 32], [8, 32, 36], [32, 32, 32]];
  /* senaryolar: boyut, önbellek satırı, yol (0 = tam ilişkili), satır başına int */
  var SCENES = [[1, 8, 0, 4], [0, 16, 0, 4], [2, 8, 1, 4], [3, 8, 1, 4], [4, 16, 0, 8]];
  var SPEEDS = [0.25, 0.5, 1, 2, 4], RACE = 14000;
  var CALM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  var cfg, lanes = [], playing = false, last = 0, frame = 0;
  var num = function (x, d) { return x.toLocaleString(LOC, { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); };
  var pct = function (x) { return x.toLocaleString(LOC, { style: "percent", maximumFractionDigits: 1 }); };

  function element(s) { return "m[" + s.r + "][" + s.c + "]"; }
  function lineParts(line) {
    var i = line * cfg.size, r = Math.floor(i / cfg.width), c = i % cfg.width, e = c + cfg.size - 1;
    return ["m[" + r + "]", e < cfg.width ? "[" + c + "–" + e + "]" : "[" + c + "…]"];
  }

  function makeLane(i) {
    var el = $("lane" + i), q = function (c) { return el.querySelector(".ob-" + c); };
    return { i: i, el: el, code: q("code"), canvas: el.querySelector("canvas"), cache: q("cache"), bar: el.querySelector(".ob-prog i"),
      pos: q("pos"), nums: el.querySelectorAll("dd"), k: 0, t: 0 };
  }

  function build() {
    var z = SIZES[+$("size").value], lines = +$("lines").value, ways = +$("ways").value || lines;
    cfg = { rows: z[0], cols: z[1], width: z[2], lines: lines, ways: ways, size: +$("ints").value };
    lanes.forEach(function (L) {
      L.res = run(cfg, L.i === 1);
      var R = "for (int r = 0; r < " + cfg.rows + "; r++)", C = "for (int c = 0; c < " + cfg.cols + "; c++)";
      L.code.textContent = "";
      ["int m[" + cfg.rows + "][" + cfg.width + "];", L.i ? C : R, "    " + (L.i ? R : C), "        sum += m[r][c];"].forEach(function (s) {
        var li = document.createElement("li"); li.textContent = s; L.code.appendChild(li);
      });
      var sets = cfg.lines / cfg.ways, perRow = Math.min(8, sets === 1 ? cfg.lines : sets);
      L.cache.style.gridTemplateColumns = "repeat(" + perRow + ", minmax(0, 1fr))";
      L.cache.textContent = ""; L.slots = [];
      /* 2 yollu önbellekte bir kümenin yolları alt alta durur */
      for (var n = 0; n < cfg.lines; n++) {
        var way = sets === 1 ? 0 : Math.floor(n / sets), set = sets === 1 ? 0 : n % sets, d = document.createElement("div");
        L.cache.appendChild(d);
        if (sets > 1) d.title = T.set + " " + set;
        L.slots[sets === 1 ? n : set * cfg.ways + way] = d;
      }
    });
    stop();
    lanes.forEach(function (L) { L.k = 0; L.t = 0; L.over = false; });
    draw(); say(T.ready);
  }

  function drawMap(L, now) {
    var cv = L.canvas, box = cv.parentNode, W = box.clientWidth, H = box.clientHeight;
    if (!W || !H) return;
    var q = Math.min(3, Math.max(2, window.devicePixelRatio || 1)), cs = getComputedStyle(root), v = function (n) { return cs.getPropertyValue(n); };
    if (cv.width !== Math.round(W * q) || cv.height !== Math.round(H * q)) { cv.width = Math.round(W * q); cv.height = Math.round(H * q); }
    var g = cv.getContext("2d"); g.setTransform(q, 0, 0, q, 0, 0); g.clearRect(0, 0, W, H);
    /* color-mix değerleri tuvalde de geçerli olsun diye tarayıcıya hesaplattırılır */
    var col = palette(v), chunks = Math.ceil(cfg.width / cfg.size), gap = cfg.width > 20 ? 3 : 5, rowGap = cfg.rows > 20 ? 0.8 : 2;
    var w = Math.min((W - gap * (chunks - 1) - 2) / cfg.width, 26), h = Math.min((H - 2) / cfg.rows - rowGap, 26);
    var x0 = (W - w * cfg.width - gap * (chunks - 1)) / 2, y0 = Math.max(1, (H - (h + rowGap) * cfg.rows) / 2);
    var X = function (r, c) { return x0 + c * w + Math.floor(c / cfg.size) * gap; }, Y = function (r) { return y0 + r * (h + rowGap); };
    var inside = {}; now.forEach(function (n) { if (n >= 0) inside[n] = 1; });
    var r, c, i;
    for (r = 0; r < cfg.rows; r++) for (c = 0; c < cfg.width; c++) {
      var line = Math.floor((r * cfg.width + c) / cfg.size);
      g.fillStyle = inside[line] ? col.in : col.cell;
      g.fillRect(X(r, c), Y(r), w - 0.6, h);
      if (c >= cfg.cols) {
        g.strokeStyle = col.line; g.lineWidth = 1; g.beginPath();
        g.moveTo(X(r, c) + 1, Y(r) + h - 1); g.lineTo(X(r, c) + w - 2, Y(r) + 1); g.stroke();
      }
    }
    for (i = 0; i < L.k; i++) {
      var s = L.res.steps[i], x = X(s.r, s.c), y = Y(s.r);
      if (s.hit) { g.fillStyle = col.hit; g.fillRect(x + w * 0.33, y + h * 0.3, w * 0.3, h * 0.4); }
      else { g.fillStyle = col.miss; g.fillRect(x + w * 0.12, y + h * 0.12, w * 0.72, h * 0.76); }
    }
    if (L.k && L.k <= L.res.steps.length && !finished(L)) {
      s = L.res.steps[L.k - 1];
      g.strokeStyle = col.fg; g.lineWidth = 2.4; g.strokeRect(X(s.r, s.c) - 1, Y(s.r) - 1, w + 1.4, h + 2);
    }
  }
  var pal = null, probe = null;
  function palette(v) {
    if (pal) return pal;
    probe = probe || root.appendChild(document.createElement("i"));
    pal = {};
    [["in", "--o-in"], ["cell", "--o-cell"], ["hit", "--o-hit"], ["miss", "--o-miss"], ["line", "--o-line"], ["fg", "--o-fg"]].forEach(function (p) {
      probe.style.color = "var(" + p[1] + ")"; pal[p[0]] = getComputedStyle(probe).color;
    });
    probe.style.color = "";
    return pal;
  }

  function finished(L) { return L.over; }
  function drawLane(L) {
    var N = L.res.steps.length, s = L.k ? L.res.steps[L.k - 1] : null, now = contents(cfg, L.res, L.k), hits = 0, i;
    for (i = 0; i < L.k; i++) if (L.res.steps[i].hit) hits++;
    var live = s && !finished(L);
    Array.prototype.forEach.call(L.code.children, function (li, n) {
      li.className = live && (n === 3 || (n === 1 && s.head)) ? "on" + (s.hit || n !== 3 ? "" : " miss") : "";
    });
    L.pos.textContent = live ? "r = " + s.r + ", c = " + s.c : "";
    L.slots.forEach(function (d, n) {
      var e = now[n] < 0, p = e ? null : lineParts(now[n]);
      d.className = "ob-slot" + (e ? " is-empty" : "") + (live && s.slot === n ? (s.hit ? " is-hit" : " is-miss") : "");
      d.innerHTML = e ? T.empty : "<b>" + p[0] + "</b><span>" + p[1].slice(1, -1) + "</span>";
    });
    L.nums[0].textContent = num(hits);
    L.nums[1].textContent = num(L.k - hits);
    L.nums[2].textContent = L.k ? pct((L.k - hits) / L.k) : "–";
    L.nums[3].textContent = num(hits * HIT + (L.k - hits) * MISS);
    L.bar.style.width = L.k / N * 100 + "%";
    L.canvas.setAttribute("aria-label", T.map(T.names[L.i], L.k, N));
    drawMap(L, now);
  }
  function draw() {
    lanes.forEach(drawLane);
    var a = lanes[0], b = lanes[1], all = a.over && b.over;
    lanes.forEach(function (L, i) { var o = lanes[1 - i]; L.el.classList.toggle("is-first", !!L.over && (all ? L.res.cycles < o.res.cycles : true)); });
    $("first").disabled = $("prev").disabled = !a.k && !b.k;
    $("next").disabled = $("last").disabled = !!all;
  }
  var said = "";
  function say(html) { if (html !== said) { said = html; $("foot").innerHTML = html; } }

  function result() {
    var a = lanes[0], b = lanes[1], n = num(a.res.steps.length);
    if (a.res.cycles === b.res.cycles) return T.tie(n, num(a.res.cycles));
    var w = a.res.cycles < b.res.cycles ? a : b, l = w === a ? b : a;
    return T.win(n, T.names[w.i], num(w.res.cycles), num(l.res.cycles), num(l.res.cycles / w.res.cycles, 1));
  }
  function describe() {
    if (lanes[0].over && lanes[1].over) return result();
    if (!lanes[0].k && !lanes[1].k) return T.ready;
    return lanes.map(function (L) {
      if (L.over) return T.done(T.names[L.i]);
      if (!L.k) return "";
      var s = L.res.steps[L.k - 1];
      return s.hit ? T.hit(T.names[L.i], element(s)) : T.miss(T.names[L.i], element(s), lineParts(s.line).join(""), s.gone >= 0 ? lineParts(s.gone).join("") : "");
    }).join("<br>");
  }

  /* adım: iki döngü de bir erişim ilerler ya da geriler; bitiş ayrı bir adımdır */
  function step(d) {
    stop();
    lanes.forEach(function (L) {
      var N = L.res.steps.length;
      if (d > 0) { if (L.k === N) L.over = true; else L.k++; }
      else if (L.over) L.over = false;
      else if (L.k) L.k--;
      settle(L);
    });
    draw(); say(describe());
  }
  function settle(L) { L.t = L.over ? L.res.cycles : L.k ? L.res.steps[L.k - 1].start : 0; }
  function jump(end) {
    stop();
    lanes.forEach(function (L) { L.k = end ? L.res.steps.length : 0; L.over = end; settle(L); });
    draw(); say(describe());
  }

  /* yarış: iki döngünün saati aynı hızla akar, her erişim kendi çevrimi kadar sürer */
  function tick(now) {
    if (!playing) return;
    var dt = now - last;
    if (CALM && dt < 500) { frame = requestAnimationFrame(tick); return; }
    last = now;
    var most = Math.max(lanes[0].res.cycles, lanes[1].res.cycles), add = Math.min(dt, CALM ? 600 : 100) * most / RACE * SPEEDS[+$("speed").value];
    lanes.forEach(function (L) {
      if (L.over) return;
      L.t += add;
      var S = L.res.steps;
      while (L.k < S.length && S[L.k].start <= L.t) L.k++;
      if (L.t >= L.res.cycles) L.over = true;
    });
    if (lanes[0].over && lanes[1].over) { stop(); draw(); say(result()); return; }
    draw();
    var o = lanes[0].over ? 0 : lanes[1].over ? 1 : -1;
    if (o >= 0) { if (!lanes[o].told) { lanes[o].told = true; say(T.onefirst(T.names[o], num(lanes[1 - o].res.steps.length - lanes[1 - o].k))); } }
    else say(T.racing);
    frame = requestAnimationFrame(tick);
  }
  function icon() {
    $("play").setAttribute("aria-label", playing ? T.pause : T.play); $("play").title = playing ? T.pause : T.play;
    $("playicon").setAttribute("d", playing ? "M7 5h4v14H7zM14 5h4v14h-4z" : "M8 5l11 7-11 7z");
  }
  function stop() { playing = false; cancelAnimationFrame(frame); icon(); }
  function play() {
    if (playing) { stop(); say(describe()); return; }
    if (lanes[0].over && lanes[1].over) lanes.forEach(function (L) { L.k = 0; L.over = false; settle(L); });
    lanes.forEach(function (L) { L.told = false; });
    playing = true; last = performance.now(); icon(); frame = requestAnimationFrame(tick);
  }
  var ACT = { first: function () { jump(false); }, prev: function () { step(-1); }, play: play, next: function () { step(1); }, last: function () { jump(true); } };

  function scene(n) {
    var s = SCENES[n];
    $("size").value = s[0]; $("lines").value = s[1]; $("ways").value = s[2]; $("ints").value = s[3];
    build();
  }
  function showSpeed() { var t = num(SPEEDS[+$("speed").value], 2).replace(/[.,]?0+$/, "") + "×"; $("speedv").textContent = t; $("speed").setAttribute("aria-valuetext", t); }

  lanes = [makeLane(0), makeLane(1)];
  SIZES.forEach(function (z, i) { $("size").add(new Option(z[0] + "×" + z[1] + (z[2] > z[1] ? T.pad : ""), i)); });
  Object.keys(ACT).forEach(function (a) { $(a).addEventListener("click", ACT[a]); });
  $("scene").addEventListener("change", function () { if (this.value !== "own") scene(+this.value); });
  ["size", "lines", "ways", "ints"].forEach(function (id) {
    $(id).addEventListener("change", function () {
      var now = [+$("size").value, +$("lines").value, +$("ways").value, +$("ints").value].join(), m = SCENES.map(String).indexOf(now), sel = $("scene");
      var own = sel.querySelector('[value="own"]');
      if (m < 0 && !own) sel.add(new Option(T.own, "own"));
      sel.value = m < 0 ? "own" : m;
      build();
    });
  });
  $("speed").addEventListener("input", showSpeed);
  document.addEventListener("keydown", function (e) {
    if (e.ctrlKey || e.altKey || e.metaKey || document.querySelector("dialog[open]") || e.target.matches("input, select, textarea")) return;
    var a = { ArrowLeft: "prev", ArrowRight: "next", Home: "first", End: "last" }[e.key];
    if (e.key === " " && !e.target.closest("button, a, summary, [tabindex]")) a = "play";
    if (!a) return;
    e.preventDefault();
    ACT[a]();
  });
  new MutationObserver(function () { pal = null; draw(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  showSpeed();
  scene(0);
  if (window.ResizeObserver) { var ro = new ResizeObserver(function () { draw(); }); lanes.forEach(function (L) { ro.observe(L.canvas.parentNode); }); }
})();
