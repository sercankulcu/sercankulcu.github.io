/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Age of Çotanak (AGT Bölüm 14). Türkçe ve İngilizce sayfa aynı dosyayı kullanır; dil .agt-age-cotanak kökünün lang değerinden okunur.
   directions … chooseAiMove arasındaki kurallar ve arama, yardımdaki Kod sekmesinde anlatılır: biri değişirse öteki de güncellenmeli. */
(function () {
"use strict";
var root = document.querySelector(".agt-age-cotanak");
if (!root) return;
var EN = root.lang === "en";
function t(tr, en) { return EN ? en : tr; }
var mode = document.getElementById("ct-mode"), difficulty = document.getElementById("ct-level");
var whyToggle = document.getElementById("ct-why-toggle"), levelBox = document.getElementById("ct-level-box");
var NAMES = ["", t("Kırmızı", "Red"), t("Mavi", "Blue")];

/* ---------- kurallar ---------- */
var directions = [[1, 0], [-1, 0], [0, 1], [0, -1]];
var board = [], turn = 1, over = false, last = -1, conv = -1, history = [], version = 0, aiPending = false;
var evalCount = 0, whyInfo = null;

function neighbors(index) {
  var row = Math.floor(index / 6), col = index % 6, out = [];
  directions.forEach(function (d) {
    var r = row + d[0], c = col + d[1];
    if (r >= 0 && c >= 0 && r < 6 && c < 6) out.push(r * 6 + c);
  });
  return out;
}
function adjacentOn(b, index, player) { return neighbors(index).filter(function (n) { return b[n] === player; }).length; }
function adjacent(index, player) { return adjacentOn(board, index, player); }
function legalOn(b, player) {
  var moves = [];
  for (var i = 0; i < 36; i++) if (!b[i] && adjacentOn(b, i, player)) moves.push(i);
  return moves;
}
function legal(player) { return legalOn(board, player); }
/* hamleyi b üzerinde uygular; ele geçirilen hücreyi ya da -1 döndürür */
function applyOn(b, index, player) {
  b[index] = player;
  var enemy = 3 - player;
  if (adjacentOn(b, index, player) >= 2) {
    var near = neighbors(index);
    for (var k = 0; k < near.length; k++) {
      if (b[near[k]] === enemy && adjacentOn(b, near[k], enemy) <= 1) { b[near[k]] = player; return near[k]; }
    }
  }
  return -1;
}
function counts(b) {
  var r = 0, u = 0;
  b.forEach(function (x) { if (x === 1) r++; else if (x === 2) u++; });
  return [r, u];
}

/* ---------- bilgisayar oyuncusu ---------- */
function evaluate(b) {
  evalCount++;
  var c = counts(b);
  return 10 * (c[1] - c[0]) + 2 * (legalOn(b, 2).length - legalOn(b, 1).length);
}
function minimax(b, player, depth, alpha, beta) {
  var moves = legalOn(b, player), k, nb, v;
  var empty = b.some(function (x) { return !x; });
  if (depth === 0 || !empty) return evaluate(b);
  if (!moves.length) {
    if (!legalOn(b, 3 - player).length) return evaluate(b);
    return minimax(b, 3 - player, depth - 1, alpha, beta);
  }
  if (player === 2) {
    v = -Infinity;
    for (k = 0; k < moves.length; k++) {
      nb = b.slice(); applyOn(nb, moves[k], 2);
      v = Math.max(v, minimax(nb, 1, depth - 1, alpha, beta));
      alpha = Math.max(alpha, v);
      if (alpha >= beta) break;
    }
    return v;
  }
  v = Infinity;
  for (k = 0; k < moves.length; k++) {
    nb = b.slice(); applyOn(nb, moves[k], 1);
    v = Math.min(v, minimax(nb, 2, depth - 1, alpha, beta));
    beta = Math.min(beta, v);
    if (alpha >= beta) break;
  }
  return v;
}
function chooseAiMove() {
  var moves = legal(2);
  if (!moves.length) return -1;
  var diff = difficulty.value;
  whyInfo = { diff: diff, rows: [], evals: 0, chosen: -1 };
  if (diff === "Easy") {
    whyInfo.rows = moves.map(function (m) { return { m: m }; });
    return moves[Math.floor(Math.random() * moves.length)];
  }
  if (diff === "Medium") {
    var scored = moves.map(function (m) { return [m, adjacent(m, 2) * 3 - adjacent(m, 1) + Math.random() * .5]; }).sort(function (a, b) { return b[1] - a[1]; });
    whyInfo.rows = scored.map(function (s) { return { m: s[0], f: adjacent(s[0], 2), e: adjacent(s[0], 1) }; });
    return scored[0][0];
  }
  var best = -1, bv = -Infinity;
  evalCount = 0;
  moves.forEach(function (m) {
    var nb = board.slice(), cap = applyOn(nb, m, 2);
    var base = minimax(nb, 1, 2, -Infinity, Infinity), v = base + Math.random() * .5, c = counts(nb);
    whyInfo.rows.push({ m: m, v: v, base: base, cap: cap >= 0, land: 10 * (c[1] - c[0]), mob: 2 * (legalOn(nb, 2).length - legalOn(nb, 1).length) });
    if (v > bv) { bv = v; best = m; }
  });
  whyInfo.evals = evalCount;
  whyInfo.rows.sort(function (a, b) { return b.v - a.v; });
  return best;
}

/* ---------- çizimler ---------- */
var X0 = 44, Y0 = 36, VW = 670, VH = 672;
var INK = ["", "#5c1510", "#122f66"], ROOF = ["", "#c9281f", "#2459c4"], ROOF2 = ["", "#96170f", "#173f94"], SOIL = ["", "#ee9583", "#8db4f4"], WALL = ["", "#a81a12", "#1b4aa8"];

function bush(x, y, s) {
  return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><ellipse cy="13" rx="20" ry="5" fill="#2d4a1c" opacity=".35"/><circle cx="-9" cy="3" r="10" fill="#3d7a34"/><circle cx="9" cy="3" r="10" fill="#2f6a2b"/><circle cy="-6" r="12" fill="#4a8d3d"/><g fill="#e2ac62" stroke="#7a4a17" stroke-width="1"><circle cx="-8" cy="2" r="3.2"/><circle cx="2" cy="-6" r="3.2"/><circle cx="9" cy="5" r="3.2"/></g></g>';
}
function tree(x, y, s) {
  return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><ellipse cy="17" rx="13" ry="4" fill="#2d4a1c" opacity=".35"/><rect x="-2.5" y="9" width="5" height="8" fill="#6b4423"/><path d="M0-24 11-5H6L14 11H-14L-6-5H-11Z" fill="#2c6340"/><path d="M0-24 11-5H6L14 11H0Z" fill="#235234"/></g>';
}
function rock(x, y, s) {
  return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><path d="M-14 9-9-5 2-9 13 1 15 9Z" fill="#a9ada6"/><path d="M2-9 13 1 15 9H4Z" fill="#868b84"/></g>';
}
/* Kırmızı: sivri çatı ve üçgen bayrak. Mavi: kubbe ve dikdörtgen bayrak. Renk ayrımı güç olsa da biçim yeter. */
function flag(p, x, y) {
  return '<path d="M' + x + ' ' + y + 'v-24" stroke="' + INK[p] + '" stroke-width="2.4" stroke-linecap="round"/>' +
    (p === 1 ? '<path d="M' + x + ' ' + (y - 24) + 'l19 6.5-19 6.5Z" fill="#c9281f" stroke="#5c1510" stroke-width="1.2"/>' : '<path d="M' + x + ' ' + (y - 24) + 'h18v13h-18Z" fill="#2459c4" stroke="#122f66" stroke-width="1.2"/><path d="M' + (x + 5) + ' ' + (y - 17.5) + 'h8" stroke="#fff" stroke-width="2.4"/>');
}
function house(p, x, y, s) {
  return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')" stroke="' + INK[p] + '" stroke-width="2" stroke-linejoin="round"><path d="M-14-9H14V13H-14Z" fill="#fff4e0"/><path d="M4-9H14V13H4Z" fill="#e9d6b8" stroke="none"/><path d="M-14-9H14V13H-14Z" fill="none"/>' +
    (p === 1 ? '<path d="M-19-8 0-30 19-8Z" fill="' + ROOF[p] + '"/><path d="M0-30 19-8H6Z" fill="' + ROOF2[p] + '" stroke="none"/>' : '<path d="M-17-8A17 18 0 0 1 17-8Z" fill="' + ROOF[p] + '"/><path d="M0-26A17 18 0 0 1 17-8H7Q8-20 0-26Z" fill="' + ROOF2[p] + '" stroke="none"/><path d="M0-26v-6"/>') +
    '<path d="M-5 13V4a5 5 0 0 1 10 0V13Z" fill="' + INK[p] + '" stroke="none"/></g>';
}
function castle(p) {
  var tower = function (x) {
    return '<path d="M' + (x - 10) + '-14h20v42h-20Z" fill="#f4e6cd"/><path d="M' + (x + 3) + '-13h6v40h-6Z" fill="#dcc7a2" stroke="none"/>' +
      (p === 1 ? '<path d="M' + (x - 14) + '-13 ' + x + '-40 ' + (x + 14) + '-13Z" fill="' + ROOF[p] + '"/>' : '<path d="M' + (x - 13) + '-13v-11h6v5h4v-5h6v5h4v-5h6v11Z" fill="' + ROOF[p] + '"/>') +
      '<path d="M' + x + ' 0v7" stroke-width="4"/>';
  };
  return flag(p, 0, -13) + '<g stroke="' + INK[p] + '" stroke-width="2.2" stroke-linejoin="round"><path d="M-22 28V-2h6v-7h8v7h4v-7h8v7h4v-7h8v7h6V28Z" fill="#fff4e0"/>' + tower(-27) + tower(27) + '<path d="M-8 28V15a8 8 0 0 1 16 0V28Z" fill="' + INK[p] + '"/></g>';
}
function town(p, i) {
  if (i === 0 || i === 35) return castle(p);
  switch ((i * 7 + Math.floor(i / 6)) % 4) {
    case 0: return house(p, -15, -2, 1.05) + house(p, 20, 16, .85);
    case 1: return bush(22, 14, .85) + house(p, -10, 6, 1.3);
    case 2: return flag(p, 24, 8) + house(p, -7, 6, 1.3);
    default: return house(p, 17, -4, 1) + house(p, -19, 14, .95);
  }
}
var WILD = [
  function () { return bush(-17, -12, 1) + bush(19, 14, 1.1); },
  function () { return tree(-20, 4, 1) + tree(-2, -8, 1.05) + bush(22, 16, .85); },
  function () { return bush(0, 0, 1.45); },
  function () { return bush(-20, 12, .95) + bush(4, -15, .9) + bush(25, 14, .8); },
  function () { return rock(18, -10, 1) + bush(-14, 8, 1.15); }
];
var SWORDS = '<circle r="19" fill="#fff" stroke="#1d232b" stroke-width="2"/><g stroke-linecap="round"><path d="M-9 9 9-10M9 9-9-10" stroke="#1d232b" stroke-width="4.5"/><path d="M-11 3l8 8M11 3l-8 8" stroke="#b9791a" stroke-width="3.5"/></g>';
function at(i, inner, cls, attr) {
  return '<g transform="translate(' + (X0 + i % 6 * 100 + 50) + ' ' + (Y0 + Math.floor(i / 6) * 100 + 50) + ')"><g' + (cls ? ' class="' + cls + '"' : '') + (attr || '') + '>' + inner + '</g></g>';
}
/* aynı renkten bitişik hücreler tek bir ülke gibi birleşir: yalnız dış kenarlar içeri çekilir ve surla çevrilir */
function landShape(b, i) {
  var p = b[i], r = Math.floor(i / 6), c = i % 6, x = X0 + c * 100, y = Y0 + r * 100, g = 5;
  var up = r > 0 && b[i - 6] === p, dn = r < 5 && b[i + 6] === p, lf = c > 0 && b[i - 1] === p, rt = c < 5 && b[i + 1] === p;
  var L = x + (lf ? 0 : g), R = x + 100 - (rt ? 0 : g), T = y + (up ? 0 : g), B = y + 100 - (dn ? 0 : g), q = 16;
  var a = up || lf ? 0 : q, e = up || rt ? 0 : q, d = dn || rt ? 0 : q, f = dn || lf ? 0 : q;
  var fill = 'M' + (L + a) + ' ' + T + 'H' + (R - e) + 'q' + e + ' 0 ' + e + ' ' + e + 'V' + (B - d) + 'q0 ' + d + ' ' + -d + ' ' + d + 'H' + (L + f) + 'q' + -f + ' 0 ' + -f + ' ' + -f + 'V' + (T + a) + 'q0 ' + -a + ' ' + a + ' ' + -a + 'Z';
  var wall = '';
  if (!up) wall += 'M' + (L + a) + ' ' + T + 'H' + (R - e) + (e ? 'q' + e + ' 0 ' + e + ' ' + e : '');
  if (!rt) wall += 'M' + R + ' ' + (T + e) + 'V' + (B - d) + (d ? 'q0 ' + d + ' ' + -d + ' ' + d : '');
  if (!dn) wall += 'M' + (R - d) + ' ' + B + 'H' + (L + f) + (f ? 'q' + -f + ' 0 ' + -f + ' ' + -f : '');
  if (!lf) wall += 'M' + L + ' ' + (B - f) + 'V' + (T + a) + (a ? 'q0 ' + -a + ' ' + a + ' ' + -a : '');
  /* iç köşe: iki komşu dolu, çapraz boşsa surlar arasında kalan küçük aralık kapanır */
  [[-1, -1, up, lf], [-1, 1, up, rt], [1, -1, dn, lf], [1, 1, dn, rt]].forEach(function (k) {
    if (!k[2] || !k[3] || b[i + k[0] * 6 + k[1]] === p) return;
    var cx = x + (k[1] > 0 ? 100 : 0), cy = y + (k[0] > 0 ? 100 : 0);
    wall += 'M' + cx + ' ' + (cy - k[0] * g) + 'L' + (cx - k[1] * g) + ' ' + cy;
  });
  return { fill: fill, wall: wall };
}

/* ---------- sayfa ---------- */
var body = root.querySelector(".agt-oyun__body");
var emblem = function (p) { return '<svg viewBox="-34 -36 68 68" width="34" height="34" aria-hidden="true">' + house(p, 0, 12, 1.35) + '</svg>'; };
var sea = '';
[[16, 138], [655, 230], [16, 440], [655, 520], [170, 662], [470, 661], [345, 15], [545, 17]].forEach(function (w) { sea += 'M' + (w[0] - 11) + ' ' + w[1] + 'q5.5-6 11 0t11 0'; });
var nums = '';
for (var n = 0; n < 6; n++) nums += '<text x="' + (X0 + n * 100 + 50) + '" y="21">' + (n + 1) + '</text><text x="17" y="' + (Y0 + n * 100 + 57) + '">' + (n + 1) + '</text>';
var grid = '';
for (n = 1; n < 6; n++) grid += 'M' + (X0 + n * 100) + ' ' + (Y0 + 5) + 'v590M' + (X0 + 5) + ' ' + (Y0 + n * 100) + 'h590';
var CLUSTER = '<svg class="ct-nuts" viewBox="0 0 96 74" width="96" height="74" aria-hidden="true"><path d="M48 4c5 6 5 12 1 18" fill="none" stroke="#6b4423" stroke-width="5" stroke-linecap="round"/><g fill="#5c9a3c" stroke="#2f5a1f" stroke-width="2" stroke-linejoin="round"><path d="M48 16 58 24 70 20 72 32 88 36 80 48 84 60 62 62H34L12 60 16 48 8 36 24 32 26 20 38 24Z"/></g><g stroke="#6f4012" stroke-width="2"><circle cx="29" cy="46" r="14" fill="#d9964a"/><circle cx="67" cy="46" r="14" fill="#d9964a"/><circle cx="48" cy="54" r="16" fill="#e6ab60"/></g><g fill="#f6dcae"><ellipse cx="29" cy="38" rx="6" ry="3"/><ellipse cx="67" cy="38" rx="6" ry="3"/><ellipse cx="48" cy="45" rx="7" ry="3.5"/></g></svg>';

body.innerHTML = '<div class="ct-room"><div class="ct-map"><svg class="ct-svg" viewBox="0 0 ' + VW + ' ' + VH + '" aria-hidden="true">' +
  '<defs><linearGradient id="ct-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12607a"/><stop offset="1" stop-color="#0c4560"/></linearGradient><linearGradient id="ct-land" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a5cc6b"/><stop offset="1" stop-color="#7fb354"/></linearGradient></defs>' +
  '<rect width="' + VW + '" height="' + VH + '" rx="24" fill="url(#ct-sea)"/><path d="' + sea + '" fill="none" stroke="#7fc3d4" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>' +
  '<rect x="' + (X0 - 8) + '" y="' + (Y0 - 6) + '" width="616" height="624" rx="30" fill="#c79f62"/><rect x="' + (X0 - 8) + '" y="' + (Y0 - 7) + '" width="616" height="614" rx="30" fill="#ecd29a"/><rect x="' + X0 + '" y="' + Y0 + '" width="600" height="600" rx="22" fill="url(#ct-land)"/>' +
  '<path d="' + grid + '" stroke="#4f7d33" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round" opacity=".75"/><g class="ct-nums">' + nums + '</g>' +
  '<g data-l="wild"></g><g data-l="land"></g><g data-l="town"></g><g data-l="marks"></g><g data-l="ghost"></g><g data-l="peek"></g></svg>' +
  '<div class="ct-cells" role="group" aria-label="' + t("6×6 toprak haritası", "6×6 territory map") + '"></div>' +
  '<div class="ct-end" role="dialog" aria-labelledby="ct-end-h" hidden><div class="ct-card">' + CLUSTER + '<h3 id="ct-end-h"></h3><p class="ct-end-n"></p><p class="ct-end-t"></p><div class="ct-end-b"><button type="button" class="is-primary" data-a="again">' + t("Yeniden oyna", "Play again") + '</button><button type="button" data-a="look">' + t("Haritaya bak", "Look at the map") + '</button></div></div></div></div>' +
  '<div class="ct-side"><div class="ct-score"><div class="ct-row" data-p="1">' + emblem(1) + '<b></b><strong></strong></div><div class="ct-bar" aria-hidden="true"><i></i><i></i></div><div class="ct-row" data-p="2">' + emblem(2) + '<b></b><strong></strong></div></div>' +
  '<div class="ct-say" aria-live="polite"></div>' +
  '<ul class="ct-key"><li><i class="k-legal"></i>' + t("Buraya kurabilirsin", "You can build here") + '</li><li><i class="k-sword"><svg viewBox="-21 -21 42 42" width="24" height="24" aria-hidden="true">' + SWORDS + '</svg></i>' + t("Bu hamle düşman toprağı alır", "This move takes an enemy cell") + '</li><li><i class="k-last"></i>' + t("Son hamle", "Last move") + '</li></ul>' +
  '<div class="ct-why" aria-live="polite" hidden></div>' +
  '<div class="ct-acts"><button type="button" data-a="undo">' + t("Geri al", "Undo") + '</button><button type="button" class="is-primary" data-a="new">' + t("Yeni savaş", "New battle") + '</button></div></div></div>';

function $(s) { return body.querySelector(s); }
function layer(k, html) { $('[data-l="' + k + '"]').innerHTML = html; }
var cellBox = $(".ct-cells"), endBox = $(".ct-end"), whyBox = $(".ct-why"), sayBox = $(".ct-say"), cells = [], undoBtn = $('[data-a="undo"]'), newBtn = $('[data-a="new"]');
for (n = 0; n < 36; n++) {
  var cb = document.createElement("button");
  cb.type = "button"; cb.dataset.i = n; cellBox.appendChild(cb); cells.push(cb);
}
function vsAi() { return mode.value === "ai"; }
function myTurn() { return !over && !aiPending && !(vsAi() && turn === 2); }
function cellName(m) { return "(" + (Math.floor(m / 6) + 1) + "," + (m % 6 + 1) + ")"; }
function captureOf(i, p) { return applyOn(board.slice(), i, p); }

function render(fresh) {
  var wild = "", low = "", land = "", wall = ["", "", ""], towns = "", marks = "", can = myTurn() ? legal(turn) : [], i, p, s;
  for (i = 0; i < 36; i++) {
    p = board[i];
    if (!p) { wild += at(i, WILD[(i * 11 + Math.floor(i / 6) * 3) % 5]()); continue; }
    s = landShape(board, i);
    low += '<path d="' + s.fill + '"/>';
    land += '<path d="' + s.fill + '" fill="' + SOIL[p] + '"' + (fresh && (i === last || i === conv) ? ' class="ct-soak"' : '') + '/>';
    wall[p] += s.wall;
    towns += at(i, town(p, i), fresh && (i === last || i === conv) ? "ct-pop" : "");
  }
  can.forEach(function (m) {
    marks += at(m, '<rect x="-41" y="-41" width="82" height="82" rx="14"/>', "ct-legal p" + turn);
    if (captureOf(m, turn) >= 0) marks += at(m, SWORDS, "ct-hint");
  });
  if (last >= 0) marks += at(last, '<rect x="-46" y="-46" width="92" height="92" rx="17" fill="none" stroke="#3b2a00" stroke-width="8"/><rect x="-46" y="-46" width="92" height="92" rx="17" fill="none" stroke="#ffd234" stroke-width="5"/>');
  if (conv >= 0) marks += '<g transform="translate(30 -30)">' + at(conv, SWORDS, fresh ? "ct-clash" : "") + '</g>';
  layer("wild", wild);
  layer("land", '<g transform="translate(0 7)" fill="#33521f" opacity=".55">' + low + '</g>' + land + [1, 2].map(function (k) { return '<path d="' + wall[k] + '" fill="none" stroke="' + WALL[k] + '" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'; }).join(""));
  layer("town", towns); layer("marks", marks); layer("ghost", ""); layer("peek", "");
  cells.forEach(function (b, k) {
    var ok = can.indexOf(k) >= 0, cap = ok ? captureOf(k, turn) : -1;
    b.tabIndex = ok ? 0 : -1;
    b.classList.toggle("is-legal", ok);
    if (ok) b.removeAttribute("aria-disabled"); else b.setAttribute("aria-disabled", "true");
    b.setAttribute("aria-label", t("Satır ", "Row ") + (Math.floor(k / 6) + 1) + t(", sütun ", ", column ") + (k % 6 + 1) + ": " + (board[k] ? NAMES[board[k]] : ok ? t("geçerli genişleme", "valid expansion") + (cap >= 0 ? t(", ele geçirir: ", ", captures ") + cellName(cap) : "") : t("boş", "empty")) + (k === last ? t(", son hamle", ", last move") : ""));
  });
  var c = counts(board);
  body.querySelectorAll(".ct-row").forEach(function (r) {
    var q = Number(r.dataset.p), on = !over && turn === q;
    r.classList.toggle("is-turn", on);
    r.querySelector("b").textContent = NAMES[q] + (vsAi() ? (q === 1 ? t(" (sen)", " (you)") : t(" (YZ)", " (AI)")) : "");
    r.querySelector("strong").textContent = c[q - 1];
  });
  var bars = body.querySelectorAll(".ct-bar i");
  bars[0].style.width = c[0] / .36 + "%"; bars[1].style.width = c[1] / .36 + "%";
  undoBtn.disabled = !history.some(function (h) { return !vsAi() || h.turn === 1; });
  newBtn.classList.toggle("is-primary", endBox.hidden);
}
function ghost(i) {
  if (i < 0 || !cells[i].classList.contains("is-legal")) { layer("ghost", ""); return; }
  var cap = captureOf(i, turn);
  layer("ghost", at(i, '<rect x="-45" y="-45" width="90" height="90" rx="16" fill="' + SOIL[turn] + '" stroke="' + WALL[turn] + '" stroke-width="6"/>' + town(turn, i), "ct-ghost") + (cap >= 0 ? at(cap, '<rect x="-46" y="-46" width="92" height="92" rx="17" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="13 9"/>' + SWORDS) : ""));
}
function say(head, text) { sayBox.innerHTML = "<b>" + head + "</b>" + (text ? "<span>" + text + "</span>" : ""); }
function turnHead() { return vsAi() ? (turn === 1 ? t("Sıra sende", "Your turn") : t("Mavi düşünüyor…", "Blue is thinking…")) : t("Sıra: ", "To move: ") + NAMES[turn]; }

/* ---------- hamle gerekçesi ---------- */
function fmt(v) { v = Math.round(v); return (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v); }
function td(v, cls) { return '<td class="' + (v > 0 ? "pos" : v < 0 ? "neg" : "") + (cls ? " " + cls : "") + '">' + fmt(v) + "</td>"; }
function showWhy() {
  var on = whyToggle.checked && vsAi();
  root.classList.toggle("ct-why-on", on);
  whyBox.hidden = !on;
  if (!on) return;
  if (!whyInfo || whyInfo.chosen < 0) {
    whyBox.innerHTML = '<p class="ct-why-h">' + t("Hamle gerekçesi", "Move reasoning") + "</p><p>" + t("Sen oynadıktan sonra Mavi’nin değerlendirdiği hamleler ve puanları burada görünür.", "After you move, the moves Blue evaluated and their scores appear here.") + "</p>";
    return;
  }
  var w = whyInfo, hard = w.diff === "Hard", h;
  h = '<p class="ct-why-h">' + (hard ? t("Zor", "Hard") : w.diff === "Medium" ? t("Orta", "Medium") : t("Kolay", "Easy")) + " · " + w.rows.length + t(" aday · seçilen ", w.rows.length === 1 ? " candidate · chosen " : " candidates · chosen ") + cellName(w.chosen) + "</p>";
  if (w.diff === "Easy") h += "<p>" + t("Rastgele seçim yapar, hamleleri puanlamaz. Adaylar (satır,sütun): ", "Picks at random and scores nothing. Candidates (row,column): ") + w.rows.map(function (r) { return cellName(r.m); }).join(" ") + "</p>";
  else {
    h += '<table><thead><tr><th>' + t("Hamle", "Move") + "</th>" + (hard ? "<th>" + t("Arazi", "Land") + "</th><th>" + t("Hareket", "Mobility") + "</th><th>" + t("Hemen", "Now") + "</th><th>" + t("Arama", "Search") + "</th>" : "<th>" + t("Mavi komşu", "Blue near") + "</th><th>" + t("Kırmızı komşu", "Red near") + "</th><th>" + t("Puan", "Score") + "</th>") + "</tr></thead><tbody>";
    w.rows.forEach(function (r) {
      h += '<tr data-m="' + r.m + '"' + (r.m === w.chosen ? ' class="is-chosen"' : "") + "><th scope=\"row\">" + (r.m === w.chosen ? "▶ " : "") + cellName(r.m) + (r.cap ? " ⚔" : "") + "</th>" + (hard ? td(r.land) + td(r.mob) + td(r.land + r.mob) + td(r.base, "tot") : '<td class="pos">' + r.f + " × 3</td><td" + (r.e ? ' class="neg"' : "") + ">" + r.e + " × −1</td>" + td(3 * r.f - r.e, "tot")) + "</tr>";
    });
    h += "</tbody></table><p>" + (hard ? w.evals + t(" konum değerlendirildi. <b>Hemen</b>: hamleden sonraki konumun puanı (arazi = 10 × hücre farkı, hareket = 2 × genişleme sayısı farkı). <b>Arama</b>: 3 yarım hamle ileriye bakınca çıkan kesin değer. ⚔ bir Kırmızı hücreyi ele geçirir.", " positions evaluated. <b>Now</b>: score of the position right after the move (land = 10 × cell difference, mobility = 2 × difference in valid expansions). <b>Search</b>: exact value after looking 3 plies ahead. ⚔ captures a Red cell.") : t("Puan = 3 × Mavi komşu − Kırmızı komşu. İleriye bakmaz.", "Score = 3 × Blue neighbors − Red neighbors. It does not look ahead.")) + " " + t("Eşit puanları küçük bir rastgele sayı ayırır.", "A small random number breaks ties.") + "</p>";
  }
  whyBox.innerHTML = h;
  whyBox.scrollTop = 0;
}

/* ---------- oyunun akışı ---------- */
function play(index, fromAi) {
  if (over || board[index] || !adjacent(index, turn) || (!fromAi && !myTurn())) return;
  var mover = turn, text;
  history.push({ board: board.slice(), turn: turn, last: last, conv: conv, why: whyInfo });
  conv = applyOn(board, index, mover);
  last = index;
  text = (vsAi() && mover === 1 ? t("Genişledin: ", "You expanded: ") : NAMES[mover] + t(" genişledi: ", " expanded: ")) + t("satır ", "row ") + (Math.floor(index / 6) + 1) + t(", sütun ", ", column ") + (index % 6 + 1) + ".";
  if (conv >= 0) text += " " + cellName(conv) + t(" hücresi <strong>ele geçirildi</strong>!", " was <strong>captured</strong>!");
  turn = 3 - mover;
  if (!legal(1).length && !legal(2).length) { finish(text); return; }
  if (!legal(turn).length) {
    text += " " + (vsAi() && turn === 1 ? t("Genişleyecek yerin yok, pas geçtin.", "You have nowhere to expand, so you pass.") : NAMES[turn] + t(" genişleyemiyor, pas geçti.", " cannot expand and passes."));
    turn = mover;
  }
  aiPending = vsAi() && turn === 2;
  render(true);
  say(turnHead(), text);
  /* sen sıkıştıysan Mavi kalan yerleri beklemeden doldurur */
  if (aiPending) later(aiMove, mover === 2 ? 260 : 750);
}
function later(fn, ms) { var v = version; setTimeout(function () { if (v === version) fn(); }, ms); }
function aiMove() {
  var m = chooseAiMove();
  aiPending = false;
  if (m < 0) return;
  whyInfo.chosen = m;
  play(m, true);
  showWhy();
}
function finish(text) {
  over = true; aiPending = false;
  render(true);
  var c = counts(board), w = c[0] > c[1] ? 1 : c[1] > c[0] ? 2 : 0, gap = Math.abs(c[0] - c[1]);
  var head = !w ? t("Berabere", "Draw") : vsAi() ? (w === 1 ? t("Kazandın!", "You win!") : t("Mavi kazandı", "Blue wins")) : NAMES[w] + t(" kazandı!", " wins!");
  say(head, text);
  $("#ct-end-h").textContent = head;
  $(".ct-end-n").innerHTML = '<b class="p1">' + c[0] + "</b> – <b class=\"p2\">" + c[1] + "</b>";
  $(".ct-end-t").textContent = !w ? t("Harita ikiye eşit bölündü.", "The map is split evenly.") : t("Aradaki fark " + gap + " hücre.", gap === 1 ? "One cell made the difference." : "A lead of " + gap + " cells.");
  later(function () { endBox.hidden = false; newBtn.classList.remove("is-primary"); $('[data-a="again"]').focus({ preventScroll: true }); }, 900);
}
function reset() {
  version++;
  board = Array(36).fill(0);
  board[0] = board[6] = 1; board[35] = board[29] = 2;
  turn = 1; over = false; last = conv = -1; history = []; aiPending = false; whyInfo = null; endBox.hidden = true;
  levelBox.hidden = !vsAi(); whyToggle.parentNode.hidden = !vsAi();
  render(false); showWhy();
  say(turnHead(), t("Sınırına bitişik, kesik çizgili bir yere kur.", "Build on a dashed cell next to your border."));
}
function undo() {
  var h = null;
  while (history.length) { h = history.pop(); if (!vsAi() || h.turn === 1) break; }
  if (!h) return;
  version++;
  board = h.board; turn = h.turn; last = h.last; conv = h.conv; whyInfo = h.why;
  over = false; aiPending = false; endBox.hidden = true;
  render(false); showWhy();
  say(turnHead(), t("Son hamle geri alındı.", "The last move was undone."));
}

cellBox.addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) play(Number(b.dataset.i)); });
cellBox.addEventListener("pointerover", function (e) { var b = e.target.closest("button"); if (b && e.pointerType === "mouse") ghost(Number(b.dataset.i)); });
cellBox.addEventListener("pointerleave", function () { ghost(-1); });
cellBox.addEventListener("focusin", function (e) { if (e.target.matches(":focus-visible")) ghost(Number(e.target.dataset.i)); });
cellBox.addEventListener("focusout", function () { ghost(-1); });
cellBox.addEventListener("keydown", function (e) {
  var i = Number(e.target.dataset.i), d = { ArrowUp: -6, ArrowDown: 6, ArrowLeft: i % 6 ? -1 : 0, ArrowRight: i % 6 < 5 ? 1 : 0 }[e.key];
  if (d === undefined) return;
  e.preventDefault();
  if (d && cells[i + d]) cells[i + d].focus();
});
whyBox.addEventListener("pointerover", function (e) {
  var r = e.target.closest("tr[data-m]");
  layer("peek", r ? at(Number(r.dataset.m), '<rect x="-46" y="-46" width="92" height="92" rx="17" fill="none" stroke="#fff" stroke-width="10"/><rect x="-46" y="-46" width="92" height="92" rx="17" fill="none" stroke="#7a1fa2" stroke-width="6"/>') : "");
});
whyBox.addEventListener("pointerleave", function () { layer("peek", ""); });
endBox.addEventListener("keydown", function (e) { if (e.key === "Escape") $('[data-a="look"]').click(); });
$(".ct-room").addEventListener("click", function (e) {
  var a = e.target.closest("[data-a]"); a = a && a.dataset.a;
  if (a === "again" || a === "new") reset();
  else if (a === "undo") undo();
  else if (a === "look") { endBox.hidden = true; newBtn.classList.add("is-primary"); newBtn.focus({ preventScroll: true }); }
});
whyToggle.addEventListener("change", showWhy);
mode.addEventListener("change", reset);
reset();
})();
