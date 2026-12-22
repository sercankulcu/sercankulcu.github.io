/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Kestirme Yol (AGT Bölüm 8, Braess paradoksu). Türkçe ve İngilizce sayfa aynı dosyayı kullanır; dil .agt-road kökünün lang değerinden okunur. */
(function () {
  "use strict";

  /* ---------- model: 20 sürücü; dar yol araç başına 2 dk, geniş yol 45 dk, kestirme 0 dk ---------- */
  var N = 20, SLOPE = 2, WIDE = 45, UP = 0, DOWN = 1, CUT = 2;
  function count(r) { var c = [0, 0, 0]; r.forEach(function (x) { c[x]++; }); return c; }
  function times(c) { var a = SLOPE * (c[UP] + c[CUT]), b = SLOPE * (c[DOWN] + c[CUT]); return [a + WIDE, WIDE + b, a + b]; }
  function average(c) { var t = times(c); return (c[0] * t[0] + c[1] * t[1] + c[2] * t[2]) / N; }
  /* c dağılımındayken "from" yolundaki sürücü "to" yoluna geçse kaç dakika sürerdi? Kestirmede ücret dakikaya eklenir. */
  function costOf(c, from, to, toll) { var d = c.slice(); d[from]--; d[to]++; return times(d)[to] + (to === CUT ? toll : 0); }
  function better(c, from, open, toll, rnd) {
    var best = from, v = from === CUT && !open ? Infinity : costOf(c, from, from, toll), first = rnd() < 0.5 ? UP : DOWN;
    [first, 1 - first].concat(open ? [CUT] : []).forEach(function (to) { var k = costOf(c, from, to, toll); if (k < v - 1e-9) { v = k; best = to; } });
    return best;
  }
  /* Sürücüler sırayla düşünür; kimse yolunu değiştirmek istemeyene kadar sürer. */
  function settle(r, open, toll, rnd) {
    for (var moved = true, k = 0; moved && k < 400; k++) {
      moved = false;
      for (var i = 0; i < r.length; i++) { var to = better(count(r), r[i], open, toll, rnd); if (to !== r[i]) { r[i] = to; moved = true; } }
    }
    return r;
  }
  function optimum() {
    for (var best = Infinity, x = 0; x <= N; x++) for (var u = 0; u + x <= N; u++) best = Math.min(best, average([u, N - u - x, x]));
    return best;
  }
  if (typeof module !== "undefined" && module.exports) { module.exports = { settle: settle, count: count, average: average, times: times, optimum: optimum }; return; }

  var root = document.querySelector(".agt-road");
  if (!root) return;
  var EN = String(root.getAttribute("lang")).indexOf("en") === 0;
  var T = EN ? {
    week: "Week {n} of 3: {t}", titles: ["two roads", "the shortcut opens", "you are the mayor"],
    days: ["Mon", "Tue", "Wed", "Thu", "Fri"],
    home: "Home", work: "Work", cutname: "shortcut", min: "{n} min", dec: ".",
    routes: ["Upper road", "Lower road", "Shortcut"], first: "not tried yet", last: "last time {c} cars, {t} min", lastNow: "{c} cars, {t} min",
    ask: "{d}: which way will you go?", run: "{d}: everyone is on the road…",
    res: "{d}: you took {a} minutes, the city average was {b}.", res3: "{d}: the city average is {b} minutes.",
    intro1: "<h2>You drive to work</h2><p>Twenty drivers leave home every morning, and you are the yellow one. There are two ways to work, and each has one wide and one narrow part.</p><ul><li><b>Wide road:</b> always 45 minutes, however many cars there are.</li><li><b>Narrow road:</b> 2 minutes for every car on it. With 10 cars it takes 20 minutes.</li></ul><p>Pick a way each morning from Monday to Friday. Try to be faster than the city average.</p>",
    intro2: "<h2>Week 2: the shortcut opens</h2><p>The council has built a road joining the two narrow parts. Crossing it takes no time at all, so on the shortcut you skip both 45-minute roads.</p><p>The other drivers have heard about it too, and each of them picks whatever is fastest for them.</p>",
    intro3: "<h2>Week 3: you are the mayor</h2><p>You no longer drive; you decide what happens to the shortcut. Drivers still pick what is best for them. Get Friday’s average as low as you can.</p>",
    start: "Start week {n}",
    rules: { open: ["Leave it open", "Free, as it was last week."], close: ["Close it", "Everyone is back to two roads."], toll: ["Charge a toll", "Drivers add the toll to their travel time and compare."] },
    toll: "Toll, as heavy as", tollOut: "{n} min",
    end: "Week {n} is over", you: "your average; the city’s was {b}", youBest: "you beat the city average", fri: "average on Friday",
    chart: "City average each morning, in minutes",
    s1: "The roads balance themselves. When one is crowded, some drivers leave it, and both ways stay at around 65 minutes.",
    s2: "A free road made the city slower: {a} minutes on Monday, {b} on Friday, against 65 with no shortcut. Yet no single driver gains by leaving it: with everyone on the shortcut, going back to an old way takes 85 minutes. This is Braess’s paradox.",
    s3: {
      open: "Nothing pushes drivers off the shortcut, so all of them stay and lose 80 minutes each.",
      close: "You removed a choice and everyone got faster. The city is back to 65 minutes.",
      low: "The toll is too small to change anyone’s mind. All 20 drivers still use the shortcut.",
      mid: "{x} drivers still use the shortcut. Better than 80 minutes, but the narrow roads are still too full.",
      near: "{x} drivers use the shortcut. You are very close to the best possible, {o} minutes.",
      best: "Only {x} drivers use the shortcut, and no arrangement of 20 cars does better than {o} minutes.",
      none: "The toll is so high that nobody uses the shortcut. The result is the same as closing it."
    },
    tableTitle: "Decisions compared", th: ["Decision", "On the shortcut", "Average (min)", "Ratio to best"],
    rows: { open: "Open and free", close: "Closed", toll: "Toll {n}", opt: "Best possible arrangement" },
    tableNote: "The last column is the average divided by the best possible one. For the free shortcut, that is the price of anarchy in this city: {p}. A toll of 22 reaches the best arrangement, yet it beats simply closing the road by only {g} minutes.",
    next: "Go to week {n}", other: "Try another decision", again: "Play again", see: "Compare decisions"
  } : {
    week: "{n}. hafta / 3: {t}", titles: ["iki yol", "kestirme açıldı", "belediye başkanı sensin"],
    days: ["Pzt", "Sal", "Çar", "Per", "Cum"],
    home: "Ev", work: "İş", cutname: "kestirme", min: "{n} dk", dec: ",",
    routes: ["Üst yol", "Alt yol", "Kestirme"], first: "henüz denenmedi", last: "son sabah {c} araç, {t} dk", lastNow: "{c} araç, {t} dk",
    ask: "{d}: hangi yoldan gideceksin?", run: "{d}: herkes yolda…",
    res: "{d}: sen {a} dakikada vardın, şehir ortalaması {b}.", res3: "{d}: şehir ortalaması {b} dakika.",
    intro1: "<h2>İşe arabayla gidiyorsun</h2><p>Her sabah 20 sürücü evden işe gidiyor, sarı olan sensin. İki yol var ve her birinin bir bölümü geniş, bir bölümü dar.</p><ul><li><b>Geniş yol:</b> kaç araç olursa olsun 45 dakika sürer.</li><li><b>Dar yol:</b> üstündeki her araç için 2 dakika sürer. 10 araç varsa 20 dakikadır.</li></ul><p>Pazartesiden cumaya her sabah bir yol seç. Şehir ortalamasından hızlı olmaya çalış.</p>",
    intro2: "<h2>2. hafta: kestirme açıldı</h2><p>Belediye iki dar yolu birleştiren bir yol yaptı. Bu yolu geçmek hiç zaman almıyor; kestirmeden giden, 45 dakikalık iki geniş yola da girmiyor.</p><p>Öbür sürücüler de haberi duydu ve her biri kendisi için en hızlı yolu seçiyor.</p>",
    intro3: "<h2>3. hafta: belediye başkanı sensin</h2><p>Artık araba kullanmıyorsun, kestirmeye ne olacağına karar veriyorsun. Sürücüler yine kendileri için en iyi yolu seçiyor. Cuma günkü ortalamayı olabildiğince düşür.</p>",
    start: "{n}. haftayı başlat",
    rules: { open: ["Açık bırak", "Geçen haftaki gibi ücretsiz."], close: ["Kapat", "Herkes yine iki yoldan birini seçer."], toll: ["Ücret koy", "Sürücü ücreti yol süresine ekler ve öyle karşılaştırır."] },
    toll: "Ücretin karşılığı", tollOut: "{n} dk",
    end: "{n}. hafta bitti", you: "senin ortalaman; şehrinki {b}", youBest: "şehir ortalamasını geçtin", fri: "cuma günkü ortalama",
    chart: "Her sabah şehir ortalaması (dakika)",
    s1: "Yollar kendiliğinden dengelendi. Biri kalabalıklaşınca bazı sürücüler öbürüne geçti ve iki yol da 65 dakika dolayında kaldı.",
    s2: "Ücretsiz bir yol şehri yavaşlattı: ortalama pazartesi {a}, cuma {b} dakika; kestirme yokken 65’ti. Yine de tek başına vazgeçen kazanmıyor: herkes kestirmedeyken eski yollardan birine dönmek 85 dakika sürer. Buna Braess paradoksu denir.",
    s3: {
      open: "Sürücüleri kestirmeden uzaklaştıran bir şey yok. Hepsi orada kaldı ve her biri 80 dakika harcadı.",
      close: "Bir seçeneği kaldırdın ve herkes hızlandı. Şehir yeniden 65 dakikada.",
      low: "Ücret kimsenin kararını değiştirmeyecek kadar düşük. 20 sürücünün hepsi yine kestirmede.",
      mid: "Kestirmeyi {x} sürücü kullanıyor. 80 dakikadan iyi, ama dar yollar hâlâ fazla dolu.",
      near: "Kestirmeyi {x} sürücü kullanıyor. Olabilecek en iyi ortalamaya, {o} dakikaya çok yakınsın.",
      best: "Kestirmeyi yalnız {x} sürücü kullanıyor. 20 araç nasıl dağıtılırsa dağıtılsın ortalama {o} dakikanın altına inmez.",
      none: "Ücret o kadar yüksek ki kestirmeyi kimse kullanmıyor. Sonuç, yolu kapatmakla aynı."
    },
    tableTitle: "Kararların karşılaştırması", th: ["Karar", "Kestirmedeki araç", "Ortalama (dk)", "En iyiye oranı"],
    rows: { open: "Açık ve ücretsiz", close: "Kapalı", toll: "Ücret {n}", opt: "Olabilecek en iyi dağılım" },
    tableNote: "Son sütun, ortalamanın olabilecek en iyi ortalamaya bölümüdür. Ücretsiz kestirmede bu sayı şehrin anarşi bedelidir: {p}. 22 dakikalık ücret en iyi dağılımı sağlar, ama yolu kapatmaya göre yalnız {g} dakika kazandırır.",
    next: "{n}. haftaya geç", other: "Başka karar dene", again: "Baştan oyna", see: "Kararları karşılaştır"
  };
  function fill(s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o[k]; }); }
  function num(v, d) { return v.toFixed(d === undefined ? 1 : d).replace(".", T.dec); }

  var $ = function (s) { return root.querySelector(s); };
  var play = $(".rd-play"), panel = $(".el-panel"), say = $(".el-say"), pick = $(".rd-pick");
  var week = 1, morning = 0, r = [], busy = false, open = false, rule = "toll", toll = 10, mine = [], city = [], run = 0;
  var OPT = optimum(), calm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- harita ---------- */
  var P = { H: [58, 150], A: [320, 48], B: [320, 252], W: [582, 150] };
  var EDGE = { HA: ["H", "A"], AW: ["A", "W"], HB: ["H", "B"], BW: ["B", "W"], AB: ["A", "B"] };
  var WAY = [["HA", "AW"], ["HB", "BW"], ["HA", "AB", "BW"]];
  function line(e, cls) { var a = P[EDGE[e][0]], b = P[EDGE[e][1]]; return '<path class="' + cls + '" data-e="' + e + '" d="M' + a + "L" + b + '"/>'; }
  var svg = $(".rd-map"), cars = [], html = line("AW", "rd-wide") + line("HB", "rd-wide") + line("HA", "rd-narrow") + line("BW", "rd-narrow") + line("AB", "rd-cut");
  for (var k = N - 1; k >= 0; k--) html += '<circle class="rd-car' + (k ? "" : " is-you") + '" r="' + (k ? 7 : 10) + '"/>';
  ["H", "A", "B", "W"].forEach(function (n) { html += '<circle class="rd-node" cx="' + P[n][0] + '" cy="' + P[n][1] + '" r="9"/>'; });
  html += '<text x="58" y="192">' + T.home + '</text><text x="582" y="192">' + T.work + '</text><text data-t="HA" x="160" y="76"></text><text x="480" y="76">' + fill(T.min, { n: WIDE }) + '</text><text x="160" y="246">' + fill(T.min, { n: WIDE }) + '</text><text data-t="BW" x="480" y="246"></text><text class="rd-cutname" x="320" y="156">' + T.cutname + "</text>";
  svg.innerHTML = html;
  cars = [].slice.call(svg.querySelectorAll(".rd-car")).reverse();
  T.routes.forEach(function (n, i) { var b = document.createElement("button"); b.type = "button"; b.dataset.way = i; b.innerHTML = n + "<small></small>"; pick.appendChild(b); });
  var btns = [].slice.call(pick.children);

  function hide(el, yes) { if (yes) el.setAttribute("hidden", ""); else el.removeAttribute("hidden"); }
  function roads(c) {
    [["HA", c[UP] + c[CUT]], ["BW", c[DOWN] + c[CUT]]].forEach(function (x) {
      var p = svg.querySelector('[data-e="' + x[0] + '"]');
      p.classList.toggle("is-mid", x[1] > 11 && x[1] < 16); p.classList.toggle("is-jam", x[1] >= 16);
      svg.querySelector('[data-t="' + x[0] + '"]').textContent = fill(T.min, { n: x[1] * SLOPE });
    });
    hide(svg.querySelector(".rd-cut"), !open); hide(svg.querySelector(".rd-cutname"), !open); hide(btns[CUT], !open);
  }
  function park() { cars.forEach(function (el, i) { el.style.display = ""; el.setAttribute("cx", 22 + (i % 4) * 14 - (i ? 0 : 6)); el.setAttribute("cy", 96 + Math.floor(i / 4) * 10 - (i ? 0 : 14)); }); }
  function labels(c, chosen) {
    var t = times(c);
    btns.forEach(function (b, i) {
      b.classList.toggle("is-on", i === chosen);
      b.lastChild.textContent = i === CUT && !c[CUT] && week === 2 && !morning ? T.first : fill(week === 3 ? T.lastNow : T.last, { c: c[i], t: t[i] });
    });
  }
  function head() {
    $(".el-day").textContent = fill(T.week, { n: week, t: T.titles[week - 1] });
    $(".rd-n-day").textContent = morning + "/5"; $(".rd-n-you").textContent = week < 3 && mine.length ? mine[mine.length - 1] : "–";
    $(".rd-n-city").textContent = city.length ? num(city[city.length - 1]) : "–"; hide($(".rd-n-you").parentNode, week === 3);
  }

  function drive(done) {
    var c = count(r), t = times(c), a = SLOPE * (c[UP] + c[CUT]), b = SLOPE * (c[DOWN] + c[CUT]), id = ++run;
    var need = { HA: a, AW: WIDE, HB: WIDE, BW: b, AB: 1.5 }, first = null, wall = calm ? 250 : week === 3 ? 1500 : 2300;
    var perWay = [0, 0, 0], lag = r.map(function (w) { return perWay[w]++ * 0.7; }), end = Math.max.apply(null, t.filter(function (x, i) { return c[i]; })) + N * 0.7;
    roads(c);
    function frame(now) {
      if (id !== run) return;
      if (first === null) first = now;
      var m = Math.min(1, (now - first) / wall) * end;
      cars.forEach(function (el, i) {
        var left = Math.max(0, m - lag[i]), way = WAY[r[i]], s = 0;
        while (s < way.length - 1 && left > need[way[s]]) { left -= need[way[s]]; s++; }
        var p = P[EDGE[way[s]][0]], q = P[EDGE[way[s]][1]], f = Math.min(1, left / Math.max(1, need[way[s]])), off = i ? ((i * 7) % 5 - 2) * 2.2 : 0;
        el.setAttribute("cx", p[0] + (q[0] - p[0]) * f); el.setAttribute("cy", p[1] + (q[1] - p[1]) * f + off);
      });
      if (now - first < wall) requestAnimationFrame(frame); else done(c, t);
    }
    requestAnimationFrame(frame);
  }

  function ask() {
    busy = false; say.textContent = (say.textContent && morning ? say.textContent + " " : "") + fill(T.ask, { d: T.days[morning] });
    btns.forEach(function (b) { b.disabled = false; b.classList.remove("is-on"); });
  }
  function choose(w) {
    if (busy || play.inert || week === 3 || (w === CUT && !open)) return;
    busy = true;
    var c = count(r), next = r.map(function (x, i) { return i && Math.random() < (week === 1 ? 0.15 : 0.45) ? better(c, x, open, 0, Math.random) : i && Math.random() < 0.04 && week === 1 ? 1 - x : x; });
    next[0] = w; r = next;
    btns.forEach(function (b, i) { b.disabled = true; b.classList.toggle("is-on", i === w); });
    say.textContent = fill(T.run, { d: T.days[morning] });
    drive(function (n, t) {
      mine.push(t[w]); city.push(average(n)); morning++; head(); labels(n, w);
      say.textContent = fill(T.res, { d: T.days[morning - 1], a: t[w], b: num(average(n)) });
      if (morning < 5) ask(); else setTimeout(summary, 1100);
    });
  }
  function mayor() {
    say.textContent = fill(T.run, { d: T.days[morning] });
    var fee = rule === "toll" ? toll : 0, i;
    if (!open) for (i = 0; i < N; i++) if (r[i] === CUT) r[i] = better(count(r), CUT, false, 0, Math.random);
    if (morning === 4) settle(r, open, fee, Math.random);
    else for (i = 0; i < N; i++) if (Math.random() < 0.4) r[i] = better(count(r), r[i], open, fee, Math.random);
    drive(function (n) {
      city.push(average(n)); morning++; head(); labels(n, -1);
      say.textContent = fill(T.res3, { d: T.days[morning - 1], b: num(average(n)) });
      setTimeout(morning < 5 ? mayor : summary, morning < 5 ? 450 : 1100);
    });
  }

  function show(h, focus) {
    panel.innerHTML = h; panel.hidden = false; play.inert = true; say.textContent = ""; say.hidden = true; $(".el-foot").hidden = true;
    var b = panel.querySelector(".is-primary"); if (b && focus) b.focus({ preventScroll: true });
  }
  function button(act, text, primary) { return '<button type="button" class="el-go' + (primary ? " is-primary" : "") + '" data-act="' + act + '">' + text + "</button>"; }
  function intro(focus) {
    morning = 0; mine = []; city = []; run++; open = week > 1; head();
    var go = '<div class="el-acts">' + button("begin", fill(T.start, { n: week }), true) + "</div>";
    if (week < 3) { show(T["intro" + week] + go, focus); return; }
    show(T.intro3 + '<fieldset class="el-rules">' + ["open", "close", "toll"].map(function (k) {
      return '<label><input type="radio" name="rd-rule" value="' + k + '"' + (k === rule ? " checked" : "") + "><b>" + T.rules[k][0] + "</b><span>" + T.rules[k][1] + "</span></label>";
    }).join("") + '</fieldset><label class="rd-toll"' + (rule === "toll" ? "" : " hidden") + "><b>" + T.toll + '</b><input type="range" min="1" max="45" step="1" value="' + toll + '"><output>' + fill(T.tollOut, { n: toll }) + "</output></label>" + go, focus);
  }
  function begin() {
    var i;
    if (week === 1) { r = []; for (i = 0; i < N; i++) r.push(i < 13 ? UP : DOWN); }
    else if (week === 2) { for (i = 0; i < N; i++) r[i] = i % 2; }
    else { r = r.map(function () { return CUT; }); open = rule !== "close"; }
    panel.hidden = true; play.inert = false; say.hidden = false; $(".el-foot").hidden = week === 3; pick.hidden = false;
    park(); roads(count(r)); labels(count(r), -1); head();
    if (week === 3) { btns.forEach(function (b) { b.disabled = true; }); setTimeout(mayor, 500); } else ask();
  }

  function chart() {
    var X = 46, top = 22, h = 74, y = function (v) { return top + h * (1 - Math.max(0, v - 40) / 45); };
    return '<p style="margin:8px 0 0"><b>' + T.chart + '</b></p><svg class="rd-chart" viewBox="0 0 330 120" role="img" aria-label="' + T.chart + ": " + city.map(function (v, i) { return T.days[i] + " " + num(v, 0); }).join(", ") + '">' + city.map(function (v, i) {
      return '<rect x="' + (20 + i * 62) + '" y="' + y(v) + '" width="' + X + '" height="' + (top + h - y(v)) + '" rx="4"/><text x="' + (43 + i * 62) + '" y="' + (y(v) - 5) + '">' + num(v, 0) + '</text><text x="' + (43 + i * 62) + '" y="114">' + T.days[i] + "</text>";
    }).join("") + "</svg>";
  }
  function mean(a) { return a.reduce(function (s, v) { return s + v; }, 0) / a.length; }
  function verdict(c) {
    if (rule !== "toll") return rule;
    var v = average(c);
    return c[CUT] === N ? "low" : !c[CUT] ? "none" : v < OPT + 0.01 ? "best" : v < OPT + 0.4 ? "near" : "mid";
  }
  function summary() {
    var h = "<h2>" + fill(T.end, { n: week }) + "</h2>", c = count(r);
    if (week < 3) {
      var a = mean(mine), b = mean(city);
      h += '<p class="el-score">' + num(a) + " <small>" + fill(T.you, { b: num(b) }) + (a < b - 0.05 ? "; " + T.youBest : "") + "</small></p>" + chart() + "<p>" + fill(T["s" + week], { a: num(city[0], 0), b: num(city[4], 0) }) + '</p><div class="el-acts">' + button("next", fill(T.next, { n: week + 1 }), true) + "</div>";
    } else h += '<p class="el-score">' + num(city[4]) + " <small>" + T.fri + "</small></p>" + chart() + "<p><b>" + fill(T.s3[verdict(c)], { x: c[CUT], o: num(OPT) }) + '</b></p><div class="el-acts">' + button("other", T.other, true) + button("table", T.see) + "</div>";
    show(h, true);
  }
  function result(kind, fee) {
    var q = []; for (var i = 0; i < N; i++) q.push(kind === "close" ? i % 2 : CUT);
    var c = count(settle(q, kind !== "close", fee || 0, function () { return 0.3; })); return { x: c[CUT], v: average(c) };
  }
  function table() {
    var list = [["open", 0], ["toll", 10], ["toll", 22], ["close", 0]];
    if (rule === "toll" && toll !== 10 && toll !== 22) { list.push(["toll", toll]); }
    list = list.map(function (x) { var o = result(x[0], x[1]); o.name = fill(T.rows[x[0]], { n: x[1] }); o.me = x[0] === rule && (rule !== "toll" || x[1] === toll); if (o.me) { o.x = count(r)[CUT]; o.v = city[4]; } return o; });
    list.sort(function (a, b) { return b.v - a.v; }); list.push({ name: T.rows.opt, x: 2, v: OPT });
    show("<h2>" + T.tableTitle + '</h2><div class="el-tablewrap"><table><thead><tr>' + T.th.map(function (t, i) { return '<th scope="col"' + (i ? ' class="num"' : "") + ">" + t + "</th>"; }).join("") + "</tr></thead><tbody>" + list.map(function (o) {
      return "<tr" + (o.me ? ' class="is-mine"' : "") + "><td>" + o.name + '</td><td class="num">' + o.x + '</td><td class="num">' + num(o.v) + '</td><td class="num">' + num(o.v / OPT, 3) + "</td></tr>";
    }).join("") + "</tbody></table></div><p>" + fill(T.tableNote, { p: num(result("open").v / OPT, 2), g: num(result("close").v - OPT) }) + '</p><div class="el-acts">' + button("other", T.other, true) + button("again", T.again) + "</div>", true);
  }

  pick.addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) choose(+b.dataset.way); });
  document.addEventListener("keydown", function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey || document.querySelector("dialog[open]") || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (e.key >= "1" && e.key <= "3" && !play.inert) { e.preventDefault(); choose(+e.key - 1); }
  });
  panel.addEventListener("change", function (e) { if (e.target.name === "rd-rule") { rule = e.target.value; panel.querySelector(".rd-toll").hidden = rule !== "toll"; } });
  panel.addEventListener("input", function (e) { if (e.target.type === "range") { toll = +e.target.value; panel.querySelector("output").textContent = fill(T.tollOut, { n: toll }); } });
  panel.addEventListener("click", function (e) {
    var b = e.target.closest("[data-act]"), act = b && b.dataset.act;
    if (act === "begin") begin();
    else if (act === "next") { week++; intro(true); }
    else if (act === "other") { week = 3; intro(true); }
    else if (act === "again") { week = 1; intro(true); }
    else if (act === "table") table();
  });

  for (k = 0; k < N; k++) r.push(k % 2);
  roads(count(r)); labels(count(r), -1); park();
  intro(false);
})();
