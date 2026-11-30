# -*- coding: utf-8 -*-
"""Programming with C: small "Try it" tools embedded in the weekly notes.

Each tool is inserted at the end of one section of a week's note, between the markers
<!-- c-try:NAME begin --> and <!-- c-try:NAME end -->, so running this script again replaces it.
Styles live in files/c/week.css (.c-wk-try). The book (tools/book/course_c.py) drops these
blocks, because they need a browser.

Rules for the inline scripts (the live site compresses HTML): no // comments, no {{ or {%,
no :word: sequences.

    python tools/c_try.py
"""
import io
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(REPO, 'files', 'c')

BITS = r'''<div class="c-wk-try" id="try-bits">
  <p class="c-wk-try-h">Try it: the bits behind a value</p>
  <div class="c-wk-try-row">
    <label>Integer <input id="tb-int" value="-5" spellcheck="false" aria-label="Integer value"></label>
    <label>Width <select id="tb-w" aria-label="Width in bits"><option>8</option><option>16</option><option selected>32</option></select></label>
  </div>
  <div class="c-wk-try-out" id="tb-int-out" aria-live="polite"></div>
  <div class="c-wk-try-row">
    <label>float <input id="tb-f" value="0.1" spellcheck="false" aria-label="Floating-point value"></label>
  </div>
  <div class="c-wk-try-out" id="tb-f-out" aria-live="polite"></div>
  <p class="c-wk-try-n">Integers may be written in decimal or with 0x. A value that does not fit is reduced modulo 2<sup>w</sup>, which is what converting it to an unsigned type of that width does.</p>
</div>
<script>
(function () {
  var I = document.getElementById("tb-int"), W = document.getElementById("tb-w"), IO = document.getElementById("tb-int-out");
  var F = document.getElementById("tb-f"), FO = document.getElementById("tb-f-out");
  function grp(s, k) { var o = []; for (var i = 0; i < s.length; i += k) o.push(s.slice(i, i + k)); return o.join(" "); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  function ints() {
    var w = +W.value, t = I.value.trim().toLowerCase(), neg = false, v;
    if (t.charAt(0) === "-") { neg = true; t = t.slice(1); }
    if (/^0x[0-9a-f]+$/.test(t)) v = parseInt(t.slice(2), 16);
    else if (/^[0-9]+$/.test(t)) v = parseInt(t, 10);
    else { IO.innerHTML = "<b>Not an integer.</b>"; return; }
    if (neg) v = -v;
    var m = Math.pow(2, w), u = ((v % m) + m) % m, s = u >= m / 2 ? u - m : u;
    var fits = v >= -m / 2 && v < m;
    var b = u.toString(2); while (b.length < w) b = "0" + b;
    var h = u.toString(16).toUpperCase(); while (h.length < w / 4) h = "0" + h;
    IO.innerHTML = "<table><tr><th>binary</th><td><code>" + grp(b, 4) + "</code></td></tr>" +
      "<tr><th>hex</th><td><code>0x" + h + "</code></td></tr>" +
      "<tr><th>octal</th><td><code>0" + u.toString(8) + "</code></td></tr>" +
      "<tr><th>as unsigned</th><td>" + u + "</td></tr>" +
      "<tr><th>as signed (two's complement)</th><td>" + s + "</td></tr></table>" +
      (fits ? "" : "<p><b>" + esc(I.value) + " does not fit in " + w + " bits;</b> the bits shown are the value modulo 2<sup>" + w + "</sup>.</p>") +
      (b.charAt(0) === "1" ? "<p>The top bit is 1: read as signed it carries the weight &minus;2<sup>" + (w - 1) + "</sup>.</p>" : "");
  }
  function flt() {
    var t = F.value.trim().toLowerCase(), x;
    if (t === "inf" || t === "infinity") x = Infinity; else if (t === "-inf" || t === "-infinity") x = -Infinity;
    else if (t === "nan") x = NaN; else x = Number(t);
    if (t === "" || (isNaN(x) && t !== "nan")) { FO.innerHTML = "<b>Not a number.</b>"; return; }
    var dv = new DataView(new ArrayBuffer(4)); dv.setFloat32(0, x);
    var u = dv.getUint32(0), b = u.toString(2); while (b.length < 32) b = "0" + b;
    var sg = b.charAt(0), ex = b.slice(1, 9), fr = b.slice(9), e = parseInt(ex, 2), stored = dv.getFloat32(0), kind;
    if (e === 255) kind = parseInt(fr, 2) ? "NaN (exponent all ones, fraction not zero)" : "infinity (exponent all ones, fraction zero)";
    else if (e === 0) kind = parseInt(fr, 2) ? "subnormal: value = 0." + "fraction &times; 2<sup>&minus;126</sup>" : "zero";
    else kind = "normal: value = (&minus;1)<sup>" + sg + "</sup> &times; 1.fraction &times; 2<sup>" + e + " &minus; 127 = " + (e - 127) + "</sup>";
    var st = isFinite(stored) ? stored.toPrecision(9).replace(/\.?0+$/, "").replace(/\.?0+e/, "e") : String(stored);
    FO.innerHTML = "<p class=\"c-wk-try-bits\"><span class=\"s\">" + sg + "</span> <span class=\"e\">" + ex + "</span> <span class=\"m\">" + grp(fr, 4) + "</span></p>" +
      "<table><tr><th>sign &middot; exponent &middot; fraction</th><td>" + sg + " &middot; " + e + " &middot; 0x" + parseInt(fr, 2).toString(16).toUpperCase() + "</td></tr>" +
      "<tr><th>hex of the 4 bytes</th><td><code>0x" + ("0000000" + u.toString(16).toUpperCase()).slice(-8) + "</code></td></tr>" +
      "<tr><th>reading</th><td>" + kind + "</td></tr>" +
      "<tr><th>value actually stored</th><td><code>" + esc(st) + "</code>" + (isFinite(x) && stored !== x ? " (not exactly " + esc(F.value.trim()) + ")" : "") + "</td></tr></table>";
  }
  I.addEventListener("input", ints); W.addEventListener("change", ints); F.addEventListener("input", flt);
  ints(); flt();
})();
</script>'''

PRINTF = r'''<div class="c-wk-try" id="try-printf">
  <p class="c-wk-try-h">Try it: one conversion specification</p>
  <div class="c-wk-try-row">
    <label>Format <input id="tp-fmt" value="[%-8.3f]" spellcheck="false" aria-label="Format string"></label>
    <label>Argument type <select id="tp-type" aria-label="Argument type"><option value="int">int</option><option value="double" selected>double</option><option value="char">char</option><option value="str">string</option></select></label>
    <label>Value <input id="tp-val" value="3.14159" spellcheck="false" aria-label="Argument value"></label>
  </div>
  <div class="c-wk-try-row c-wk-try-ex"><span>Examples:</span>
    <button type="button" data-f="[%5d]" data-t="int" data-v="42">%5d</button>
    <button type="button" data-f="[%-5d]" data-t="int" data-v="42">%-5d</button>
    <button type="button" data-f="[%05d]" data-t="int" data-v="-42">%05d</button>
    <button type="button" data-f="[%+d]" data-t="int" data-v="42">%+d</button>
    <button type="button" data-f="[%#x]" data-t="int" data-v="255">%#x</button>
    <button type="button" data-f="[%.2e]" data-t="double" data-v="12345.678">%.2e</button>
    <button type="button" data-f="[%g]" data-t="double" data-v="0.0001234">%g</button>
    <button type="button" data-f="[%10.3s]" data-t="str" data-v="pointer">%10.3s</button>
  </div>
  <div class="c-wk-try-out" id="tp-out" aria-live="polite"></div>
  <p class="c-wk-try-n">One conversion per format, plus literal text. Spaces in the output are shown as &middot;. The flags, width and precision follow the C standard; length modifiers l, ll and z are accepted and do not change the result here.</p>
</div>
<script>
(function () {
  var FM = document.getElementById("tp-fmt"), TY = document.getElementById("tp-type"), VA = document.getElementById("tp-val"), O = document.getElementById("tp-out");
  var RX = /%([-+ #0]*)(\d+)?(?:\.(\d*))?(hh|h|ll|l|z)?([diuxXoceEfFgGs%])/;
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function pad(body, sign, f, w, zeroOk) {
    var len = sign.length + body.length;
    if (w <= len) return sign + body;
    if (f.indexOf("-") >= 0) return sign + body + new Array(w - len + 1).join(" ");
    if (f.indexOf("0") >= 0 && zeroOk) return sign + new Array(w - len + 1).join("0") + body;
    return new Array(w - len + 1).join(" ") + sign + body;
  }
  /* the exact decimal digits of a double, so ties round to even as C's printf does */
  function exact(x) {
    var dv = new DataView(new ArrayBuffer(8)); dv.setFloat64(0, x);
    var hi = dv.getUint32(0), lo = dv.getUint32(4), e = (hi >>> 20) & 2047;
    var m = BigInt(hi & 1048575) * BigInt(4294967296) + BigInt(lo), s, pt;
    if (e === 0) e = 1; else m += BigInt(2) ** BigInt(52);
    e -= 1075;
    if (e >= 0) { s = (m * BigInt(2) ** BigInt(e)).toString(); pt = s.length; }
    else { s = (m * BigInt(5) ** BigInt(-e)).toString(); pt = s.length + e; }
    if (pt < 1) { s = new Array(2 - pt).join("0") + s; pt = 1; }
    return { d: s, p: pt };
  }
  function roundTo(d, n) {
    if (n >= d.length) return { d: d + new Array(n - d.length + 1).join("0"), c: 0 };
    var keep = d.slice(0, n), nx = d.charAt(n), rest = d.slice(n + 1), up = false;
    if (nx > "5") up = true;
    else if (nx === "5") up = /[1-9]/.test(rest) || (keep.length ? +keep.charAt(keep.length - 1) % 2 === 1 : true);
    if (!up) return { d: keep, c: 0 };
    var a = keep.split(""), i = a.length - 1;
    while (i >= 0 && a[i] === "9") { a[i] = "0"; i--; }
    if (i >= 0) { a[i] = String(+a[i] + 1); return { d: a.join(""), c: 0 }; }
    return { d: "1" + a.join(""), c: 1 };
  }
  function fixed(x, p) {
    var E = exact(x), r = roundTo(E.d, E.p + p), ip = E.p + r.c, s = r.d;
    var a = s.slice(0, ip).replace(/^0+(?=\d)/, ""), b = s.slice(ip);
    return p > 0 ? a + "." + b : a;
  }
  function expo(x, p, up) {
    var X = 0, mant;
    if (x === 0) mant = "0" + new Array(p + 1).join("0");
    else {
      var E = exact(x), lead = E.d.match(/^0*/)[0].length, dg = E.d.slice(lead);
      X = E.p - lead - 1;
      var r = roundTo(dg, p + 1); X += r.c; mant = r.d.slice(0, p + 1);
    }
    var e = String(Math.abs(X)); if (e.length < 2) e = "0" + e;
    return { s: mant.charAt(0) + (p > 0 ? "." + mant.slice(1) : "") + (up ? "E" : "e") + (X < 0 ? "-" : "+") + e, x: X };
  }
  function fmtDouble(x, c, f, p) {
    var up = c === "E" || c === "G" || c === "F";
    if (!isFinite(x)) return isNaN(x) ? (up ? "NAN" : "nan") : (up ? "INF" : "inf");
    if (p === null) p = 6;
    if (c === "f" || c === "F") return fixed(x, p) + (p === 0 && f.indexOf("#") >= 0 ? "." : "");
    if (c === "e" || c === "E") { var q = expo(x, p, up).s; return p === 0 && f.indexOf("#") >= 0 ? q.replace(/(?=[eE])/, ".") : q; }
    var P = p === 0 ? 1 : p, X = expo(x, P - 1, up).x, r;
    r = (P > X && X >= -4) ? fixed(x, P - 1 - X) : expo(x, P - 1, up).s;
    if (f.indexOf("#") >= 0 && r.indexOf(".") < 0) r = r.replace(/(?=[eE]|$)/, ".");
    if (f.indexOf("#") < 0) r = r.replace(/(\.\d*?)0+(?=$|[eE])/, "$1").replace(/\.(?=$|[eE])/, "");
    return r;
  }
  function run() {
    var fmt = FM.value, m = RX.exec(fmt), t = TY.value, raw = VA.value, notes = [];
    if (!m) { O.innerHTML = "<b>No conversion specification found.</b> Write one, such as %d or %8.2f."; return; }
    var f = m[1] || "", w = m[2] ? +m[2] : 0, p = m[3] === undefined ? null : (m[3] === "" ? 0 : +m[3]), c = m[5], out, sign = "";
    var isInt = "diuxXoc".indexOf(c) >= 0, isDbl = "eEfFgG".indexOf(c) >= 0;
    if (c === "%") out = "%";
    else if ((isInt && t !== "int" && !(c === "c" && t === "char")) || (isDbl && t !== "double") || (c === "s" && t !== "str")) {
      O.innerHTML = "<p><b>Type mismatch:</b> %" + esc(c) + " expects " + (c === "s" ? "a char *" : isDbl ? "a double" : "an int") +
        " but the argument is " + (t === "str" ? "a string" : t === "char" ? "a char (promoted to int)" : "a" + (t === "int" ? "n int" : " double")) +
        ". That is undefined behavior; <code>-Wall</code> warns about it.</p>"; return;
    } else if (c === "s") { out = p === null ? raw : raw.slice(0, p); }
    else if (c === "c") { out = t === "char" ? raw.charAt(0) || "?" : String.fromCharCode((parseInt(raw, 10) || 0) & 255); }
    else if (isInt) {
      var v = parseInt(raw, 10);
      if (isNaN(v)) { O.innerHTML = "<b>The value is not an integer.</b>"; return; }
      if (v > 2147483647 || v < -2147483648) { O.innerHTML = "<b>The value does not fit in a 32-bit int.</b>"; return; }
      if (c === "d" || c === "i") {
        sign = v < 0 ? "-" : (f.indexOf("+") >= 0 ? "+" : (f.indexOf(" ") >= 0 ? " " : ""));
        out = String(Math.abs(v));
      } else {
        var u = v < 0 ? v + 4294967296 : v;
        if (v < 0) notes.push("A negative int printed with %" + c + " is shown as the unsigned value with the same bits, " + u + ".");
        out = u.toString(c === "o" ? 8 : c === "u" ? 10 : 16); if (c === "X") out = out.toUpperCase();
        if (f.indexOf("#") >= 0 && u !== 0 && c !== "u") { if (c === "o") out = "0" + out; else sign = c === "X" ? "0X" : "0x"; }
      }
      if (p !== null) { while (out.length < p) out = "0" + out; if (p === 0 && v === 0) out = ""; }
    } else {
      var x = Number(raw);
      if (raw.trim() === "" || isNaN(x)) { O.innerHTML = "<b>The value is not a number.</b>"; return; }
      out = fmtDouble(Math.abs(x), c, f, p);
      sign = (x < 0 || (x === 0 && 1 / x < 0)) ? "-" : (f.indexOf("+") >= 0 ? "+" : (f.indexOf(" ") >= 0 ? " " : ""));
    }
    var zeroOk = c !== "s" && c !== "c" && c !== "%" && !(isInt && p !== null);
    if (c !== "s" && c !== "c") out = pad(out, sign, f, w, zeroOk); else out = pad(out, "", f, w, false);
    var res = fmt.slice(0, m.index) + out + fmt.slice(m.index + m[0].length);
    var parts = [];
    if (f) parts.push("flags <code>" + esc(f) + "</code>");
    if (w) parts.push("width " + w);
    if (p !== null) parts.push("precision " + p);
    if (m[4]) parts.push("length <code>" + m[4] + "</code>");
    parts.push("conversion <code>" + esc(c) + "</code>");
    O.innerHTML = "<p class=\"c-wk-try-res\">" + esc(res).replace(/ /g, "<span class=\"sp\">&middot;</span>") + "</p>" +
      "<p>" + parts.join(", ") + "; " + res.length + " characters printed.</p>" +
      (notes.length ? "<p>" + notes.join(" ") + "</p>" : "");
  }
  [FM, VA].forEach(function (e) { e.addEventListener("input", run); }); TY.addEventListener("change", run);
  Array.prototype.forEach.call(document.querySelectorAll("#try-printf button"), function (b) {
    b.addEventListener("click", function () { FM.value = b.getAttribute("data-f"); TY.value = b.getAttribute("data-t"); VA.value = b.getAttribute("data-v"); run(); });
  });
  run();
})();
</script>'''

MEMMAP = r'''<div class="c-wk-try" id="try-mem">
  <p class="c-wk-try-h">Try it: where every object lives</p>
  <div class="c-wk-try-mem">
    <pre class="c-wk-try-src" id="tm-src"></pre>
    <div class="c-wk-try-regions" id="tm-reg"></div>
  </div>
  <div class="c-wk-try-row">
    <button type="button" id="tm-prev">&larr; Back</button>
    <button type="button" id="tm-next">Next &rarr;</button>
    <span id="tm-pos" aria-live="polite"></span>
  </div>
  <p class="c-wk-try-n" id="tm-note"></p>
</div>
<script>
(function () {
  var SRC = ["int counter = 3;", "int total;", "const char *msg = \"hi\";", "", "int square(int x)", "{", "    int r = x * x;", "    return r;", "}", "",
    "int main(void)", "{", "    static int calls;", "    int a = 4;", "    int *p = malloc(sizeof *p);", "    *p = square(a);", "    calls++;", "    free(p);", "    return 0;", "}"];
  var G = { text: ["square()", "main()"], rodata: ["\"hi\""], data: ["counter = 3", "msg &rarr; \"hi\""], bss: ["total = 0", "calls = 0"] };
  var S = [
    { l: [0, 1, 2, 12], heap: [], stack: [], n: "Before main runs, the loader has already set up the static regions: initialized globals in .data, zeroed ones (and the static local calls) in .bss, the string literal in .rodata, the code in .text. Nothing is on the heap and the stack holds no frame of ours." },
    { l: [10], heap: [], stack: [["main", []]], n: "main is called: its frame is pushed on the stack. Its locals a and p get space in that frame." },
    { l: [13], heap: [], stack: [["main", ["a = 4", "p = ?"]]], n: "a is an automatic variable in main's frame. p is declared but not yet assigned." },
    { l: [14], heap: ["block: 4 bytes, value ?"], stack: [["main", ["a = 4", "p &rarr; heap block"]]], n: "malloc reserves a block on the heap. The block has no name; the only way to it is the address stored in p, which itself lives on the stack." },
    { l: [4, 6], heap: ["block: 4 bytes, value ?"], stack: [["main", ["a = 4", "p &rarr; heap block"]], ["square", ["x = 4", "r = 16"]]], n: "square is called: a new frame is pushed above main's. Its parameter x is a copy of a; r lives in square's frame." },
    { l: [15], heap: ["block: 4 bytes, value 16"], stack: [["main", ["a = 4", "p &rarr; heap block"]]], n: "square returns: its frame is popped and r no longer exists. The returned value 16 is stored into the heap block through p." },
    { l: [16], heap: ["block: 4 bytes, value 16"], stack: [["main", ["a = 4", "p &rarr; heap block"]]], n: "calls lives in .bss, not in the frame, so it keeps its value between calls of main's code; here it becomes 1.", bss: ["total = 0", "calls = 1"] },
    { l: [17], heap: [], stack: [["main", ["a = 4", "p &rarr; freed (dangling)"]]], n: "free returns the block to the allocator. p still holds the old address: it is now dangling and must not be used.", bss: ["total = 0", "calls = 1"] },
    { l: [18], heap: [], stack: [], n: "main returns: its frame is popped. The static regions live until the program ends.", bss: ["total = 0", "calls = 1"] }
  ];
  var k = 0, src = document.getElementById("tm-src"), reg = document.getElementById("tm-reg");
  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  function box(name, items, cls) {
    return "<div class=\"r " + cls + "\"><b>" + name + "</b>" + (items.length ? items.map(function (x) { return "<span>" + x + "</span>"; }).join("") : "<i>empty</i>") + "</div>";
  }
  function draw() {
    var s = S[k];
    src.innerHTML = SRC.map(function (t, i) { return "<span" + (s.l.indexOf(i) >= 0 ? " class=\"on\"" : "") + ">" + (esc(t) || " ") + "</span>"; }).join("\n");
    var st = s.stack.slice().reverse().map(function (f) { return "<span class=\"fr\"><em>" + f[0] + "()</em> " + (f[1].join(", ") || "&nbsp;") + "</span>"; });
    reg.innerHTML = "<div class=\"r stack\"><b>stack &darr; grows down</b>" + (st.join("") || "<i>no frames</i>") + "</div>" +
      "<div class=\"gap\">&#8942;</div>" + box("heap &uarr;", s.heap, "heap") + box(".bss", s.bss || G.bss, "bss") +
      box(".data", G.data, "data") + box(".rodata", G.rodata, "rodata") + box(".text", G.text, "text");
    document.getElementById("tm-pos").textContent = "Step " + (k + 1) + " of " + S.length;
    document.getElementById("tm-note").textContent = "";
    document.getElementById("tm-note").innerHTML = s.n;
    document.getElementById("tm-prev").disabled = k === 0; document.getElementById("tm-next").disabled = k === S.length - 1;
  }
  document.getElementById("tm-prev").addEventListener("click", function () { if (k > 0) { k--; draw(); } });
  document.getElementById("tm-next").addEventListener("click", function () { if (k < S.length - 1) { k++; draw(); } });
  draw();
})();
</script>'''

GROW = r'''<div class="c-wk-try" id="try-grow">
  <p class="c-wk-try-h">Try it: a growable array</p>
  <div class="c-wk-try-row">
    <button type="button" id="tg-push">push(x)</button>
    <button type="button" id="tg-push10">push 10 more</button>
    <button type="button" id="tg-reset">reset</button>
    <label>Growth <select id="tg-mode" aria-label="Growth rule"><option value="2" selected>capacity &times; 2</option><option value="1">capacity + 1</option></select></label>
  </div>
  <div class="c-wk-try-arr" id="tg-arr" aria-live="polite"></div>
  <div class="c-wk-try-out" id="tg-out"></div>
  <p class="c-wk-try-n">When the array is full, push calls realloc with a larger capacity; the allocator may move the block, copying every element. The block addresses are made up for the picture.</p>
</div>
<script>
(function () {
  var n, cap, copies, reallocs, addr, log;
  var A = document.getElementById("tg-arr"), O = document.getElementById("tg-out"), M = document.getElementById("tg-mode");
  function reset() { n = 0; cap = 0; copies = 0; reallocs = 0; addr = 0; log = []; draw(); }
  function push() {
    if (n === cap) {
      var nc = cap === 0 ? 1 : (M.value === "2" ? cap * 2 : cap + 1);
      reallocs++; copies += n; addr = 4096 + reallocs * 256;
      log.unshift("realloc to capacity " + nc + ": " + (n ? n + " element" + (n > 1 ? "s" : "") + " copied to a new block" : "first block allocated"));
      cap = nc;
    }
    n++;
  }
  function draw() {
    var h = "";
    for (var i = 0; i < cap; i++) h += "<span class=\"" + (i < n ? "u" : "f") + "\">" + (i < n ? i + 1 : "") + "</span>";
    A.innerHTML = cap ? "<em>data &rarr; 0x" + addr.toString(16) + "</em>" + h : "<em>data = NULL</em>";
    O.innerHTML = "<table><tr><th>size</th><td>" + n + "</td><th>capacity</th><td>" + cap + "</td></tr>" +
      "<tr><th>realloc calls</th><td>" + reallocs + "</td><th>elements copied</th><td>" + copies + (n ? " (" + (copies / n).toFixed(2) + " per push)" : "") + "</td></tr></table>" +
      (log.length ? "<p>" + log.slice(0, 3).join("<br>") + "</p>" : "");
  }
  document.getElementById("tg-push").addEventListener("click", function () { push(); draw(); });
  document.getElementById("tg-push10").addEventListener("click", function () { for (var i = 0; i < 10; i++) push(); draw(); });
  document.getElementById("tg-reset").addEventListener("click", reset);
  M.addEventListener("change", reset);
  reset();
})();
</script>'''

BITOPS = r'''<div class="c-wk-try" id="try-bitops">
  <p class="c-wk-try-h">Try it: operators and idioms on 8 bits</p>
  <div class="c-wk-try-bitrow"><b>a</b><span id="tx-a"></span><code id="tx-av"></code></div>
  <div class="c-wk-try-bitrow"><b>b</b><span id="tx-b"></span><code id="tx-bv"></code></div>
  <div class="c-wk-try-row">
    <label>shift n <input type="number" id="tx-n" value="2" min="0" max="7" aria-label="Shift count"></label>
    <label>bit k <input type="number" id="tx-k" value="3" min="0" max="7" aria-label="Bit index"></label>
  </div>
  <div class="c-wk-try-out" id="tx-out" aria-live="polite"></div>
  <p class="c-wk-try-n">Click a bit to flip it. a and b are unsigned char values (0&ndash;255); results are shown after conversion back to 8 bits, as storing them in an unsigned char would do. Bit 7 is on the left.</p>
</div>
<script>
(function () {
  var a = 0xB4, b = 0x3C, N = document.getElementById("tx-n"), K = document.getElementById("tx-k"), O = document.getElementById("tx-out");
  function bin(v) { var s = (v & 255).toString(2); while (s.length < 8) s = "0" + s; return s.slice(0, 4) + " " + s.slice(4); }
  function hx(v) { return "0x" + ("0" + (v & 255).toString(16).toUpperCase()).slice(-2); }
  function bits(id, v, set) {
    var el = document.getElementById(id), h = "";
    for (var i = 7; i >= 0; i--) h += "<button type=\"button\" data-i=\"" + i + "\" class=\"" + ((v >> i) & 1 ? "on" : "") + "\" aria-label=\"bit " + i + "\">" + ((v >> i) & 1) + "</button>";
    el.innerHTML = h;
    Array.prototype.forEach.call(el.querySelectorAll("button"), function (bt) {
      bt.addEventListener("click", function () { set(v ^ (1 << +bt.getAttribute("data-i"))); });
    });
  }
  function row(label, v, note) { return "<tr><th><code>" + label + "</code></th><td><code>" + bin(v) + "</code></td><td><code>" + hx(v) + "</code></td><td>" + (v & 255) + "</td><td>" + (note || "") + "</td></tr>"; }
  function draw() {
    var n = Math.max(0, Math.min(7, +N.value || 0)), k = Math.max(0, Math.min(7, +K.value || 0)), pc = 0, t = a;
    while (t) { t &= t - 1; pc++; }
    bits("tx-a", a, function (v) { a = v; draw(); }); bits("tx-b", b, function (v) { b = v; draw(); });
    document.getElementById("tx-av").textContent = hx(a) + " = " + a; document.getElementById("tx-bv").textContent = hx(b) + " = " + b;
    O.innerHTML = "<table><tr><th>expression</th><th>binary</th><th>hex</th><th>dec</th><th></th></tr>" +
      row("a &amp; b", a & b, "1 where both are 1") + row("a | b", a | b, "1 where either is 1") + row("a ^ b", a ^ b, "1 where they differ") +
      row("~a", ~a, "every bit flipped") + row("a &lt;&lt; " + n, a << n, (a << n) > 255 ? "bits shifted out of the top are lost" : "") +
      row("a &gt;&gt; " + n, a >> n, "zeros enter from the left (unsigned)") +
      row("a | (1u &lt;&lt; " + k + ")", a | (1 << k), "set bit " + k) + row("a &amp; ~(1u &lt;&lt; " + k + ")", a & ~(1 << k), "clear bit " + k) +
      row("a ^ (1u &lt;&lt; " + k + ")", a ^ (1 << k), "toggle bit " + k) +
      "<tr><th><code>(a &gt;&gt; " + k + ") &amp; 1u</code></th><td colspan=\"4\">" + ((a >> k) & 1) + " &mdash; bit " + k + " of a is " + ((a >> k) & 1 ? "set" : "clear") + "</td></tr>" +
      "<tr><th>popcount(a)</th><td colspan=\"4\">" + pc + " bits set (Kernighan's loop runs " + pc + " times)</td></tr></table>";
  }
  N.addEventListener("input", draw); K.addEventListener("input", draw);
  draw();
})();
</script>'''

# (dosya, bolum numarasi, ad, html): arac o bolumun sonuna, </section>'dan once konur
TOOLS = [
    ('Week_04_Data_Representation.html', 5, 'bits', BITS),
    ('Week_08_Input_and_Output.html', 1, 'printf', PRINTF),
    ('Week_17_Scope_and_Program_Memory_Layout.html', 4, 'memmap', MEMMAP),
    ('Week_19_Dynamic_Memory_Allocation.html', 6, 'grow', GROW),
    ('Week_25_Bit_Level_Operations.html', 2, 'bitops', BITOPS),
]


def check(name, s):
    for sc in re.findall(r'<script>(.*?)</script>', s, re.S):
        for line in sc.splitlines():
            code = re.sub(r'"(?:\\.|[^"\\])*"', '""', line)
            assert '//' not in code, (name, line)
    assert '{{' not in s and '{%' not in s, name
    assert not re.search(r'(?<![\w/]):[a-z]+:', s), name


def main():
    for fname, sec, name, block in TOOLS:
        check(name, block)
        p = os.path.join(C, fname)
        s = io.open(p, encoding='utf-8').read()
        b, e = '<!-- c-try:%s begin -->' % name, '<!-- c-try:%s end -->' % name
        s = re.sub(r'\n?%s.*?%s\n?' % (re.escape(b), re.escape(e)), '\n', s, flags=re.S)
        starts = [m.start() for m in re.finditer(r'<section>', s)]
        end = s.index('</section>', starts[sec - 1])
        s = s[:end].rstrip('\n') + '\n' + b + '\n' + block + '\n' + e + '\n' + s[end:]
        io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
        print(fname, name)


if __name__ == '__main__':
    main()
