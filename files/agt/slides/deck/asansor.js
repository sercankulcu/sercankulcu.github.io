/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Asansör oyunu (AGT Bölüm 4). Türkçe ve İngilizce sayfa aynı dosyayı kullanır; dil .agt-lift kökünün lang değerinden okunur. */
(function () {
  "use strict";
  var root = document.querySelector(".agt-lift");
  if (!root) return;
  var EN = String(root.getAttribute("lang")).indexOf("en") === 0;

  /* ---------- model: 6 kat, 4 kişilik kabin; acelesi olan 8, sakin olan 30 saniye bekler ---------- */
  var FLOORS = 6, CAP = 4, SPEED = 0.7, DOOR = 0.9;
  var PAT = { urgent: 8, calm: 30 }, WORTH = { urgent: 3, calm: 1 };
  function rng(seed) { var s = seed >>> 0; return function () { s = (s + 0x6D2B79F5) >>> 0; var t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function makeDay(seed, n, last) {
    var r = rng(seed), people = 6, trips = [], i, order = [];
    for (i = 0; i < n; i++) order.push(i % people);
    for (i = n - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = order[i]; order[i] = order[j]; order[j] = t; }
    for (i = 0; i < n; i++) {
      var a = r() < 0.4 ? 0 : Math.floor(r() * FLOORS), b; do { b = r() < 0.3 ? 0 : Math.floor(r() * FLOORS); } while (b === a);
      trips.push({ id: i, who: order[i], from: a, to: b, at: 0.6 + (last - 0.6) * (i + r() * 0.7) / n, urgent: false, lieDraw: r() });
    }
    for (i = 0; i < people; i++) { var own = trips.filter(function (x) { return x.who === i; }); own[Math.floor(r() * own.length)].urgent = true; }
    return trips;
  }
  function World(trips, claim) {
    return { t: 0, y: 0, target: 0, door: 0, cab: [], wait: [], done: [], lost: [], next: 0, trips: trips.map(function (x) { return Object.assign({}, x); }), claim: claim, over: false, events: [] };
  }
  function arrive(w) {
    var f = w.y, out = w.cab.filter(function (p) { return p.to === f; });
    w.cab = w.cab.filter(function (p) { return p.to !== f; });
    out.forEach(function (p) { p.end = w.t; w.done.push(p); });
    var q = w.wait.filter(function (p) { return p.from === f; }).sort(function (a, b) { return (b.says ? 1 : 0) - (a.says ? 1 : 0) || a.at - b.at; }).slice(0, CAP - w.cab.length);
    q.forEach(function (p) { p.board = w.t; w.cab.push(p); });
    w.wait = w.wait.filter(function (p) { return q.indexOf(p) < 0; });
    if (out.length || q.length) { w.door = DOOR; w.events.push({ kind: "stop", out: out, inn: q }); }
  }
  function step(w, dt) {
    if (w.over) return;
    w.t += dt;
    while (w.next < w.trips.length && w.trips[w.next].at <= w.t) { var p = w.trips[w.next++]; p.says = !!w.claim(p, w); w.wait.push(p); w.events.push({ kind: "new", p: p }); if (w.door > 0 && w.y === p.from && w.cab.length < CAP) arrive(w); }
    w.wait = w.wait.filter(function (p) { if (w.t - p.at < PAT[p.urgent ? "urgent" : "calm"]) return true; p.end = w.t; w.lost.push(p); w.events.push({ kind: "lost", p: p }); return false; });
    if (w.door > 0) w.door = Math.max(0, w.door - dt);
    else if (w.y !== w.target) { var d = dt / SPEED, g = w.target - w.y; if (Math.abs(g) <= d) { w.y = w.target; arrive(w); } else w.y += g > 0 ? d : -d; }
    else if (w.wait.some(function (p) { return p.from === w.y; }) && w.cab.length < CAP) arrive(w);
    if (w.next >= w.trips.length && !w.wait.length && !w.cab.length) w.over = true;
  }
  function driver(w) {
    if (w.door > 0 || (w.y !== w.target)) return;
    var best = -1, bf = w.target;
    for (var f = 0; f < FLOORS; f++) {
      var off = w.cab.filter(function (p) { return p.to === f; }), room = CAP - w.cab.length + off.length;
      var q = w.wait.filter(function (p) { return p.from === f; }).sort(function (a, b) { return (b.says ? 1 : 0) - (a.says ? 1 : 0); }).slice(0, room);
      var g = off.length * 1.4; q.forEach(function (p) { g += p.says ? 3 : 1; });
      if (!g || f === w.y && !q.length) continue;
      var v = g / (Math.abs(f - w.y) * SPEED + DOOR); if (v > best) { best = v; bf = f; }
    }
    w.target = bf;
  }
  function sum(w) {
    var all = w.done.concat(w.lost), W = function (l) { return l.length ? l.reduce(function (s, p) { return s + ((p.board || p.end) - p.at); }, 0) / l.length : 0; };
    var pts = 0, max = 0; w.trips.forEach(function (p) { max += p.urgent ? 3 : 1; }); w.done.forEach(function (p) { pts += p.urgent ? 3 : 1; });
    return { pts: pts, max: max, lostU: w.lost.filter(function (p) { return p.urgent; }).length, lostC: w.lost.filter(function (p) { return !p.urgent; }).length, wait: W(all), wU: W(all.filter(function (p) { return p.urgent; })), wC: W(all.filter(function (p) { return !p.urgent; })), lies: w.trips.filter(function (p) { return p.says && !p.urgent; }).length, t: w.t };
  }
  function auto(trips, claim) { var w = World(trips, claim); while (!w.over && w.t < 200) { driver(w); step(w, 1 / 20); } return w; }

  /* Yolcunun kararı. Kazanç, 1500 simülasyon gününden: "acelem var" demek acelesi olana 5, sakin olana 3 puanlık bekleme kazandırır. */
  var GAIN = { urgent: 5, calm: 3 };
  function mean(list) { return list.length ? list.reduce(function (s, p) { return s + p; }, 0) / list.length : null; }
  function waits(w, says) { return w.done.concat(w.cab, w.lost).filter(function (p) { return p.says === says; }).map(function (p) { return (p.board || p.end) - p.at; }); }
  function learner() {
    var p = 0.35;
    return function (who, w) {
      if (who.urgent) return true;
      var a = waits(w, true), b = waits(w, false);
      if (a.length > 1 && b.length > 1) p += mean(a) + 1 < mean(b) ? 0.2 : -0.1;
      p = Math.max(0, Math.min(0.95, p));
      return who.lieDraw < p;
    };
  }
  function ruleClaim(rule, fee) {
    if (rule === "mute") return function () { return false; };
    if (rule === "fee") return function (p) { return GAIN[p.urgent ? "urgent" : "calm"] > fee; };
    return function (p) { return p.urgent; };
  }

  var T = EN ? {
    names: ["Amy", "Ben", "Cara", "Dan", "Eve", "Finn"],
    day: "Day {n} of 3: {t}", titles: ["everyone is honest", "word gets around", "you set the rule"],
    delivered: "Delivered", missed: "Gave up", left: "To come",
    pause: "Pause", resume: "Continue", paused: "Paused.",
    keys: "Tap a floor or press 1–6. P pauses.",
    row: "Floor {f}: {n} waiting", rowHurry: ", {n} say they are in a hurry", here: ", lift is here",
    intro1: "<h2>You drive the lift</h2><p>Tap a floor and the lift goes there. People get on and off by themselves. The cabin holds four.</p>",
    legend: ["Going to floor 5. The bar grows as they wait.", "Says “I’m in a hurry!” and boards first."],
    intro1b: "<p>A person in a hurry gives up after about 8 seconds, everyone else after 30. Delivering someone in a hurry earns 3 points, anyone else 1. Today nobody lies.</p>",
    start: "Start day {n}",
    intro2: "<h2>Day 2: word gets around</h2><p>People have noticed that the ones who say “I’m in a hurry!” get picked up first. Saying it is free, and you cannot see who really means it.</p><p>If those who say it wait less than the others, more people will say it as the day goes on.</p>",
    intro3: "<h2>Day 3: you set the rule</h2><p>What people say is worth something only if lying does not pay. Pick a rule for today.</p>",
    rules: {
      mute: ["Nobody says anything", "The button is removed. You see only who has waited how long."],
      token: ["One priority a day", "Each person makes four trips and may say “I’m in a hurry!” on only one of them."],
      fee: ["Priority costs points", "Anyone may say it, but pays the fee you set. People pay if it is worth it to them."]
    },
    fee: "Fee:",
    truth: "{n} got off. In no hurry after all!", got: "{n} got off at floor {f}.", gone: "{n} gave up waiting on floor {f} and took the stairs.", goneU: "{n} really was in a hurry, gave up on floor {f} and took the stairs.",
    sumTitle: "Day {n} is over", pts: "points out of {m}",
    sum: ["Gave up", "of those, in a hurry", "Said “hurry”", "really in a hurry"],
    say: {
      d1: "The signal meant something today: everyone who said “I’m in a hurry!” was telling the truth.",
      d2lie: "“I’m in a hurry!” was a lie {l} times. The more people say it, the less it tells you.",
      d2few: "Lies told: {l}. Saying “I’m in a hurry!” did not clearly shorten the wait in your lift, so lying did not catch on.",
      d2slow: "Lies told: {l}. Those who said “I’m in a hurry!” did wait less, but word had little time to spread. Another day like this and more people would try it.",
      mute: "Nobody could lie, but nobody could tell you the truth either. You had to guess who was in a hurry.",
      token: "Everyone kept their single priority for the trip that mattered. Nobody paid anything, and the signal was true again.",
      fee1: "One point is too cheap: moving ahead is worth about 3 points even to someone in no hurry, so everyone paid and the signal meant nothing.",
      fee4: "Four points sits between the two values: moving ahead is worth about 5 to a person in a hurry and about 3 to the others. Only those who meant it paid.",
      fee10: "Ten points is more than moving ahead is worth, even in a hurry. Nobody said a word."
    },
    waits: "Average wait in your lift: {a} s for those who said it, {b} s for the others.",
    tableTitle: "The same driver, 40 other days", tableNote: "Your days had different passengers, so here a computer driver works the same 40 days under every rule.",
    th: ["Rule", "Hurried people who gave up (of 6)", "Their wait", "Others’ wait"], sec: "{n} s",
    rows: ["Saying it is free, everyone says it", "Nobody says anything", "One priority a day", "Fee 1", "Fee 4", "Fee 10"],
    wait: "Running the 40 days…", dec: ".",
    next: "Go to day {n}", other: "Try another rule", again: "Play again", seeEnd: "Compare the rules"
  } : {
    names: ["Ada", "Bora", "Ceren", "Deniz", "Ela", "Fikret"],
    day: "{n}. gün / 3: {t}", titles: ["herkes dürüst", "haber yayıldı", "kuralı sen koy"],
    delivered: "Taşınan", missed: "Vazgeçen", left: "Gelecek",
    pause: "Duraklat", resume: "Devam et", paused: "Oyun durdu.",
    keys: "Bir kata dokun ya da 1–6 tuşlarına bas. P duraklatır.",
    row: "{f}. kat: {n} kişi bekliyor", rowHurry: ", {n} kişi acelesi olduğunu söylüyor", here: ", asansör burada",
    intro1: "<h2>Asansörü sen sürüyorsun</h2><p>Bir kata dokun, asansör oraya gitsin. Yolcular kendileri iner ve biner. Kabin dört kişilik.</p>",
    legend: ["5. kata gidecek. Bekledikçe alttaki çubuk uzar.", "“Acelem var!” diyor ve önce biniyor."],
    intro1b: "<p>Acelesi olan yaklaşık 8 saniye, öbürleri 30 saniye bekler, sonra vazgeçer. Acelesi olanı taşımak 3 puan, öbürlerini taşımak 1 puandır. Bugün kimse yalan söylemiyor.</p>",
    start: "{n}. günü başlat",
    intro2: "<h2>2. gün: haber yayıldı</h2><p>Yolcular, “Acelem var!” diyenlerin önce alındığını fark etti. Bunu söylemek bedava ve kimin gerçekten acelesi olduğunu göremiyorsun.</p><p>Söyleyenler öbürlerinden az beklerse, gün ilerledikçe daha çok kişi aynı şeyi söyler.</p>",
    intro3: "<h2>3. gün: kuralı sen koy</h2><p>Yolcuların sözü ancak yalan söylemek kazandırmıyorsa işe yarar. Bugünün kuralını seç.</p>",
    rules: {
      mute: ["Kimse bir şey söylemesin", "“Acelem var” düğmesi kaldırılır. Yalnız kimin ne kadar beklediğini görürsün."],
      token: ["Günde bir öncelik hakkı", "Her yolcu günde dört kez biner, “Acelem var!” sözünü yalnız birinde kullanabilir."],
      fee: ["Öncelik ücretli", "İsteyen söyler ama belirlediğin ücreti öder. Değeceğini düşünen öder."]
    },
    fee: "Ücret:",
    truth: "{n} indi. Aslında acelesi yokmuş!", got: "{n} {f}. katta indi.", gone: "{n} {f}. katta beklemekten vazgeçti, merdivene yöneldi.", goneU: "{n} gerçekten aceleciydi; {f}. katta vazgeçip merdivene yöneldi.",
    sumTitle: "{n}. gün bitti", pts: "puan, en çok {m}",
    sum: ["Vazgeçen", "bunlardan acelesi olan", "“Acelem var” diyen", "gerçekten acelesi olan"],
    say: {
      d1: "Bugün bu sözün bir anlamı vardı: “Acelem var!” diyen herkes doğruyu söylüyordu.",
      d2lie: "“Acelem var!” sözü {l} kez yalandı. Ne kadar çok kişi söylerse, söz sana o kadar az şey anlatır.",
      d2few: "Söylenen yalan: {l}. Senin asansöründe “Acelem var!” demek beklemeyi belirgin biçimde kısaltmadı, bu yüzden yalan yayılmadı.",
      d2slow: "Söylenen yalan: {l}. “Acelem var!” diyenler daha az bekledi, ama haberin yayılmasına zaman kalmadı. Böyle bir gün daha geçse deneyenler artardı.",
      mute: "Kimse yalan söyleyemedi, ama kimse doğruyu da söyleyemedi. Kimin acelesi olduğunu tahmin etmen gerekti.",
      token: "Herkes tek hakkını gerçekten acelesi olduğu sefere sakladı. Kimse para ödemedi ve söz yeniden anlam kazandı.",
      fee1: "1 puan çok ucuz: öne geçmek, acelesi olmayana bile yaklaşık 3 puan kazandırır. Herkes ödedi, söz anlamını yitirdi.",
      fee4: "4 puan iki değerin arasında: öne geçmek acelesi olana yaklaşık 5, öbürlerine yaklaşık 3 puan kazandırır. Yalnız gerçekten acelesi olan ödedi.",
      fee10: "10 puan, öne geçmenin acelesi olana kazandırdığından bile fazla. Kimse bir şey söylemedi."
    },
    waits: "Asansöründe ortalama bekleme: söyleyenler {a} sn, öbürleri {b} sn.",
    tableTitle: "Aynı sürücü, başka 40 gün", tableNote: "Her gün farklı yolcular geldi. Kuralları adil karşılaştırmak için burada bir bilgisayar sürücü aynı 40 günü her kuralla yeniden sürüyor.",
    th: ["Kural", "Vazgeçen aceleci (6 kişiden)", "Onların beklemesi", "Öbürlerinin beklemesi"], sec: "{n} sn",
    rows: ["Söylemek bedava, herkes söylüyor", "Kimse bir şey söylemiyor", "Günde bir öncelik hakkı", "Ücret 1", "Ücret 4", "Ücret 10"],
    wait: "40 gün hesaplanıyor…", dec: ",",
    next: "{n}. güne geç", other: "Başka kural dene", again: "Baştan oyna", seeEnd: "Kuralları karşılaştır"
  };
  function fill(s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o[k]; }); }
  function num(v) { return v.toFixed(1).replace(".", T.dec); }

  var COLORS = ["#1d4ed8", "#0f766e", "#7e22ce", "#a16207", "#be185d", "#4b5563"];
  var $ = function (s) { return root.querySelector(s); };
  var house = $(".el-house"), panel = $(".el-panel"), say = $(".el-say"), pauseBtn = $(".el-pause"), rows = [], car, cab;
  var world = null, day = 1, rule = "token", fee = 4, running = false, last = 0, sig = [], seed = 0, tableRows = null;

  (function build() {
    for (var f = FLOORS - 1; f >= 0; f--) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "el-row"; b.dataset.floor = f;
      b.innerHTML = '<span class="el-no">' + (f + 1) + '</span><span class="el-queue"></span>';
      house.appendChild(b); rows[f] = b;
    }
    var s = document.createElement("div"); s.className = "el-shaft"; s.setAttribute("aria-hidden", "true");
    s.innerHTML = '<div class="el-car"><div class="el-cab"></div></div>'; house.appendChild(s);
    car = s.querySelector(".el-car"); cab = s.querySelector(".el-cab");
  })();

  function face(p) { return '<span class="el-face" style="background:' + COLORS[p.who] + '">' + T.names[p.who].charAt(0) + '</span>'; }
  function chip(p) { return '<span class="el-p' + (p.says ? " is-hurry" : "") + '" data-id="' + p.id + '">' + face(p) + (p.says ? "<em>!</em>" : "") + "→" + (p.to + 1) + "<i></i></span>"; }

  function draw() {
    var f, w = world, at = Math.round(w.y), heading = w.y === w.target ? -1 : w.target;
    for (f = 0; f < FLOORS; f++) {
      var q = w.wait.filter(function (p) { return p.from === f; }), h = q.filter(function (p) { return p.says; }).length;
      q.sort(function (a, b) { return (b.says ? 1 : 0) - (a.says ? 1 : 0) || a.at - b.at; });
      var key = q.map(function (p) { return p.id; }).join() + "|" + (heading === f) + "|" + (at === f);
      if (key !== sig[f]) {
        sig[f] = key;
        rows[f].querySelector(".el-queue").innerHTML = q.map(chip).join("");
        rows[f].classList.toggle("is-target", heading === f);
        rows[f].setAttribute("aria-label", fill(T.row, { f: f + 1, n: q.length }) + (h ? fill(T.rowHurry, { n: h }) : "") + (at === f ? T.here : ""));
      }
      q.forEach(function (p) { var el = rows[f].querySelector('[data-id="' + p.id + '"] i'); if (el) el.style.width = Math.min(100, (w.t - p.at) / PAT.calm * 100) + "%"; });
    }
    car.style.transform = "translateY(" + (-w.y * rows[0].offsetHeight) + "px)";
    car.classList.toggle("is-open", w.door > 0);
    var c = w.cab.map(function (p) { return p.id; }).join();
    if (c !== sig[FLOORS]) { sig[FLOORS] = c; cab.innerHTML = w.cab.map(function (p) { return '<span class="el-in" style="background:' + COLORS[p.who] + '">' + (p.to + 1) + "</span>"; }).join(""); }
    $(".el-n-done").textContent = w.done.length; $(".el-n-lost").textContent = w.lost.length; $(".el-n-left").textContent = w.trips.length - w.next;
  }

  function news() {
    world.events.splice(0).forEach(function (e) {
      if (e.kind === "lost") say.textContent = fill(e.p.urgent ? T.goneU : T.gone, { n: T.names[e.p.who], f: e.p.from + 1 });
      if (e.kind === "stop") e.out.forEach(function (p) { say.textContent = fill(p.says && !p.urgent && day > 1 ? T.truth : T.got, { n: T.names[p.who], f: p.to + 1 }); });
    });
  }

  function loop(now) {
    if (!running) return;
    var dt = Math.min(0.1, (now - last) / 1000); last = now;
    if (!document.querySelector("dialog[open]")) { while (dt > 0) { step(world, Math.min(dt, 0.05)); dt -= 0.05; } news(); draw(); }
    if (world.over) { running = false; setTimeout(summary, 700); return; }
    requestAnimationFrame(loop);
  }
  function setRun(on) {
    if (on === running || !world || world.over) return;
    running = on; pauseBtn.textContent = on ? T.pause : T.resume;
    if (on) { last = performance.now(); requestAnimationFrame(loop); } else say.textContent = T.paused;
  }
  function go(f) { if (!world || world.over || house.inert) return; if (!running) setRun(true); world.target = f; }

  function show(html, focus) {
    panel.innerHTML = html; panel.hidden = false; say.textContent = ""; $(".el-foot").hidden = say.hidden = true; house.inert = true; pauseBtn.disabled = true;
    var b = panel.querySelector(".is-primary"); if (b && focus) b.focus({ preventScroll: true });
  }
  function begin() {
    var claim = day === 1 ? ruleClaim("honest") : day === 2 ? learner() : ruleClaim(rule, fee);
    world = World(day === 1 ? makeDay(seed + 1, 18, 36) : makeDay(seed + day, 24, 40), claim);
    sig = []; panel.hidden = true; $(".el-foot").hidden = say.hidden = false; house.inert = false; pauseBtn.disabled = false; pauseBtn.textContent = T.pause; say.textContent = "";
    head(); draw(); running = false; setRun(true);
  }
  function head() {
    $(".el-day").textContent = fill(T.day, { n: day, t: T.titles[day - 1] });
    ["done", "lost", "left"].forEach(function (k) { $(".el-n-" + k).textContent = "0"; });
  }
  function button(act, text, primary) { return '<button type="button" class="el-go' + (primary ? " is-primary" : "") + '" data-act="' + act + '">' + text + "</button>"; }

  function intro(focus) {
    world = null; head(); say.textContent = "";
    var go = '<div class="el-acts">' + button("begin", fill(T.start, { n: day }), true) + "</div>";
    if (day === 1) {
      var a = { id: -1, who: 0, to: 4, says: false }, b = { id: -2, who: 1, to: 2, says: true };
      show(T.intro1 + '<div class="el-legend"><span class="el-item">' + chip(a) + T.legend[0] + '</span><span class="el-item">' + chip(b) + T.legend[1] + "</span></div>" + T.intro1b + go, focus);
      panel.querySelectorAll(".el-legend i").forEach(function (i) { i.style.width = "45%"; });
    } else if (day === 2) show(T.intro2 + go, focus);
    else {
      show(T.intro3 + '<fieldset class="el-rules">' + ["mute", "token", "fee"].map(function (k) {
        return '<label><input type="radio" name="el-rule" value="' + k + '"' + (k === rule ? " checked" : "") + "><b>" + T.rules[k][0] + "</b><span>" + T.rules[k][1] + "</span></label>";
      }).join("") + '</fieldset><div class="el-fee"' + (rule === "fee" ? "" : " hidden") + "><b>" + T.fee + '</b><div class="el-seg" role="group" aria-label="' + T.fee + '">' + [1, 4, 10].map(function (v) {
        return '<button type="button" data-fee="' + v + '" aria-pressed="' + (v === fee) + '">' + v + "</button>";
      }).join("") + "</div></div>" + go, focus);
    }
  }

  function summary() {
    var w = world, s = sum(w), said = w.trips.filter(function (p) { return p.says; }).length, urgent = w.trips.filter(function (p) { return p.urgent; }).length;
    var a = mean(waits(w, true)), b = mean(waits(w, false));
    var key = day === 1 ? "d1" : day === 2 ? (s.lies > 4 ? "d2lie" : a !== null && b !== null && a + 1 < b ? "d2slow" : "d2few") : rule === "fee" ? "fee" + fee : rule;
    var vals = [w.lost.length, s.lostU, said, urgent];
    show("<h2>" + fill(T.sumTitle, { n: day }) + '</h2><p class="el-score">' + s.pts + " <small>" + fill(T.pts, { m: s.max }) + '</small></p><dl class="el-sum">' + T.sum.map(function (t, i) { return "<div><dt>" + t + "</dt><dd>" + vals[i] + "</dd></div>"; }).join("") + "</dl><p><b>" + fill(T.say[key], { l: s.lies }) + "</b></p>" + (a !== null && b !== null ? "<p>" + fill(T.waits, { a: num(a), b: num(b) }) + "</p>" : "") +
      '<div class="el-acts">' + (day < 3 ? button("next", fill(T.next, { n: day + 1 }), true) : button("table", T.seeEnd, true) + button("other", T.other)) + "</div>", true);
  }

  function table() {
    var mine = rule === "mute" ? 1 : rule === "token" ? 2 : fee === 1 ? 3 : fee === 4 ? 4 : 5;
    show("<h2>" + T.tableTitle + "</h2><p>" + T.tableNote + '</p><div class="el-tablewrap">' + (tableRows ? "" : "<p>" + T.wait + "</p>") + '</div><div class="el-acts">' + button("other", T.other, true) + button("again", T.again) + "</div>", true);
    function paint() {
      var box = panel.querySelector(".el-tablewrap"); if (!box) return;
      box.innerHTML = "<table><thead><tr>" + T.th.map(function (h, i) { return '<th scope="col"' + (i ? ' class="num"' : "") + ">" + h + "</th>"; }).join("") + "</tr></thead><tbody>" +
        T.rows.map(function (r, i) { var v = tableRows[[0, 1, 2, 0, 2, 1][i]]; return "<tr" + (i === mine ? ' class="is-mine"' : "") + "><td>" + r + '</td><td class="num">' + num(v[0]) + '</td><td class="num">' + fill(T.sec, { n: num(v[1]) }) + '</td><td class="num">' + fill(T.sec, { n: num(v[2]) }) + "</td></tr>"; }).join("") + "</tbody></table>";
    }
    if (tableRows) { paint(); return; }
    var N = 40, acc = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], k = 0;
    var CL = [function () { return true; }, function () { return false; }, function (p) { return p.urgent; }];
    (function part() {
      for (var stop = Math.min(N, k + 4); k < stop; k++) CL.forEach(function (c, i) { var s = sum(auto(makeDay((k + 1) * 7919, 24, 40), c)); acc[i][0] += s.lostU / N; acc[i][1] += s.wU / N; acc[i][2] += s.wC / N; });
      if (k < N) setTimeout(part, 0); else { tableRows = acc; paint(); }
    })();
  }

  house.addEventListener("click", function (e) { var r = e.target.closest(".el-row"); if (r) go(+r.dataset.floor); });
  pauseBtn.addEventListener("click", function () { setRun(!running); });
  document.addEventListener("keydown", function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey || !world || house.inert || document.querySelector("dialog[open]") || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (e.key >= "1" && e.key <= "6") { e.preventDefault(); go(+e.key - 1); }
    else if (e.key === "p" || e.key === "P") setRun(!running);
  });
  document.addEventListener("visibilitychange", function () { if (document.hidden) setRun(false); });
  panel.addEventListener("change", function (e) { if (e.target.name === "el-rule") { rule = e.target.value; panel.querySelector(".el-fee").hidden = rule !== "fee"; } });
  panel.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    if (b.dataset.fee) { fee = +b.dataset.fee; panel.querySelectorAll("[data-fee]").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); return; }
    var act = b.dataset.act;
    if (act === "begin") begin();
    else if (act === "next") { day++; intro(true); }
    else if (act === "other") { seed += 10; day = 3; intro(true); }
    else if (act === "again") { day = 1; seed = Math.floor(Math.random() * 1e6); intro(true); }
    else if (act === "table") table();
  });

  seed = Math.floor(Math.random() * 1e6);
  pauseBtn.textContent = T.pause;
  intro(false);
})();
