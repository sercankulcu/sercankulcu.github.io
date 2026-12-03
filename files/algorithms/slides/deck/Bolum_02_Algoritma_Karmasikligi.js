/* Bölüm 2: f1-f6 adım sayacı (Algoritma Karmaşıklığı) */
(function () {
  var deckEl = document.getElementById("ds-deck");
  var EN = !!deckEl && String(deckEl.getAttribute("lang")).toLowerCase().indexOf("en") === 0;
  var tx = function (tr, en) { return EN ? en : tr; };
  var SEP = tx(".", ",");
  var DEC = tx(",", ".");
  document.querySelectorAll('.ds-deck [data-demo="a012-say"]').forEach(function (demo) {
    var range = demo.querySelector(".a012-lab__n");
    var out = demo.querySelector(".a012-lab__val");
    var body = demo.querySelector(".a012-lab__tbl tbody");
    var status = demo.querySelector(".a012-lab__status");
    var MIN = 1, MAX = 40;

    /* adım sayıları kodun mantığıyla: f1, f2, f6 için x++; f3, f4 için çağrı; f5 için dönüş değeri (f1 döngü adımları + taban durumların 1'i) */
    function f2(n) { var s = 0; for (var i = 0; i < n; i++) s += i * i; return s; }
    function f3(n) { return n <= 1 ? 1n : (1n << BigInt(n)) - 1n; }
    function f4(n) { return n <= 1 ? 1 : 1 + 2 * f4(Math.floor(n / 2)); }
    function f5(n) { return n <= 1 ? 1 : n + 2 * f5(Math.floor(n / 2)); }
    function f6(n) { var x = 0; for (var i = 0; i < n; i = Math.pow(2, i)) x++; return x; }

    var rows = [
      ["f1", "Θ(n)", function (n) { return BigInt(n); }],
      ["f2", "Θ(n³)", function (n) { return BigInt(f2(n)); }],
      ["f3", "Θ(2ⁿ)", f3],
      ["f4", "Θ(n)", function (n) { return BigInt(f4(n)); }],
      ["f5", "Θ(n log n)", function (n) { return BigInt(f5(n)); }],
      ["f6", "Θ(log* n)", function (n) { return BigInt(f6(n)); }]
    ];
    var prev = null;

    function fmt(b) { return b.toString().replace(/\B(?=(\d{3})+(?!\d))/g, SEP); }
    function lg(b) { var s = b.toString(); return (s.length - 1) + Math.log10(Number(s.slice(0, 15)) / Math.pow(10, Math.min(15, s.length) - 1)); }

    function draw() {
      var n = parseInt(range.value, 10);
      out.textContent = n;
      var vals = rows.map(function (r) { return r[2](n); });
      var top = Math.log10(Math.pow(2, MAX)) + 0.5;
      var html = "";
      rows.forEach(function (r, k) {
        var v = vals[k];
        var w = Math.max(1, Math.round(100 * (lg(v) + 0.3) / top));
        html += "<tr><td><code>" + r[0] + "</code> " + r[1] + "</td><td class=\"num\">" + fmt(v) +
          "</td><td><span class=\"a012-lab__bar" + (w > 60 ? " is-big" : "") + "\" style=\"width:" + w + "%\"></span></td></tr>";
      });
      body.innerHTML = html;
      if (prev && prev.n * 2 === n) {
        var r1 = Number(vals[0]) / Number(prev.v[0]);
        var r2 = Number(vals[1]) / Math.max(1, Number(prev.v[1]));
        status.innerHTML = tx("n iki katına çıktı", "n doubled") + ": f1 × <b>" + r1.toFixed(1).replace(".", DEC) + "</b>, f2 × <b>" + r2.toFixed(1).replace(".", DEC) + "</b>, f3 × <b>" + fmt(vals[2] / (prev.v[2] || 1n)) + "</b>.";
      } else {
        status.innerHTML = "n = <b>" + n + "</b>: " + tx("f3 tek başına <b>" + fmt(vals[2]) + "</b> çağrı yapar.", "f3 alone makes <b>" + fmt(vals[2]) + "</b> calls.");
      }
      prev = { n: n, v: vals };
    }

    range.addEventListener("input", draw);
    demo.querySelectorAll("[data-op]").forEach(function (b) {
      b.addEventListener("click", function () {
        var n = parseInt(range.value, 10);
        n = b.dataset.op === "dbl" ? Math.min(MAX, n * 2) : Math.max(MIN, Math.floor(n / 2));
        range.value = n;
        draw();
      });
    });
    draw();
  });
})();

/* Bölüm 2: büyüme hesaplayıcı (işlem sayısı ve tahmini süre) */
(function () {
  var deckEl = document.getElementById("ds-deck");
  var EN = !!deckEl && String(deckEl.getAttribute("lang")).toLowerCase().indexOf("en") === 0;
  var tx = function (tr, en) { return EN ? en : tr; };
  var LOC = tx("tr-TR", "en-US");
  document.querySelectorAll('.ds-deck [data-demo="a012-growth"]').forEach(function (demo) {
    var input = demo.querySelector(".a012-gl__n");
    var tbody = demo.querySelector(".a012-gl__table tbody");
    var status = demo.querySelector(".a012-gl__status");
    var SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹";
    var LN10 = Math.log(10);
    /* her fonksiyon işlem sayısının log10 değerini döndürür */
    function lgFact(n) {
      if (n < 2) return 0;
      if (n < 171) { var s = 0; for (var k = 2; k <= n; k++) s += Math.log10(k); return s; }
      return (n * Math.log(n) - n + 0.5 * Math.log(2 * Math.PI * n)) / LN10;
    }
    var FUNCS = [
      ["1", function () { return 0; }],
      ["log₂ n", function (n) { return n > 1 ? Math.log10(Math.log2(n)) : -Infinity; }],
      ["√n", function (n) { return 0.5 * Math.log10(n); }],
      ["n", function (n) { return Math.log10(n); }],
      ["n log₂ n", function (n) { return n > 1 ? Math.log10(n) + Math.log10(Math.log2(n)) : -Infinity; }],
      ["n²", function (n) { return 2 * Math.log10(n); }],
      ["n³", function (n) { return 3 * Math.log10(n); }],
      ["2ⁿ", function (n) { return n * Math.log10(2); }],
      ["n!", function (n) { return lgFact(n); }]
    ];
    function sup(e) { return String(e).split("").map(function (c) { return c === "-" ? "⁻" : SUP.charAt(+c); }).join(""); }
    function fmtCount(lg) {
      if (lg === -Infinity) return "0";
      if (lg < 7) {
        var v = Math.pow(10, lg);
        if (Math.abs(v - Math.round(v)) < 1e-6) return Math.round(v).toLocaleString(LOC);
        return v.toLocaleString(LOC, { maximumFractionDigits: 1 });
      }
      var e = Math.floor(lg), m = Math.pow(10, lg - e);
      return m.toLocaleString(LOC, { maximumFractionDigits: 1 }) + " · 10" + sup(e);
    }
    function fmtTime(lg) {
      if (lg === -Infinity) return "0";
      var sec = lg - 9;
      if (sec > 12) return "≈ 10" + sup(Math.floor(sec - Math.log10(31536000))) + tx(" yıl", " years");
      var s = Math.pow(10, sec);
      var units = [[31536000, tx("yıl", "yr")], [86400, tx("gün", "days")], [3600, tx("sa", "h")], [60, tx("dk", "min")], [1, "s"], [1e-3, "ms"], [1e-6, "µs"], [1e-9, "ns"]];
      for (var i = 0; i < units.length; i++) {
        if (s >= units[i][0] || i === units.length - 1) {
          return (s / units[i][0]).toLocaleString(LOC, { maximumFractionDigits: 1 }) + " " + units[i][1];
        }
      }
      return "";
    }
    function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
    function render() {
      var n = Math.floor(Number(input.value));
      if (!isFinite(n) || n < 1) { status.innerHTML = tx("n en az 1 olmalıdır.", "n must be at least 1."); return; }
      if (n > 1e9) { n = 1e9; input.value = n; }
      var rows = [];
      FUNCS.forEach(function (f) {
        var lg = f[1](n);
        var w = lg === -Infinity ? 0 : Math.max(2, Math.min(120, (lg + 1) * 8));
        var over = lg - 9 > Math.log10(3600);
        rows.push("<tr><td><strong>" + f[0] + "</strong></td><td class=\"num\">" + fmtCount(lg) + "</td><td class=\"num\">" + fmtTime(lg) +
          "</td><td><span class=\"a012-gl__bar" + (over ? " is-over" : "") + "\" style=\"width:" + w + "px\"></span></td></tr>");
      });
      tbody.innerHTML = rows.join("");
      status.innerHTML = "n = <b>" + esc(n.toLocaleString(LOC)) + "</b> · " + tx("çubuk: işlem sayısının basamak sayısı (log ölçek) · kırmızı: 1 saatten uzun", "bar: digits in the operation count (log scale) · red: over 1 hour");
    }
    input.addEventListener("input", render);
    demo.querySelectorAll("[data-n]").forEach(function (b) {
      b.addEventListener("click", function () { input.value = b.getAttribute("data-n"); render(); });
    });
    demo.querySelectorAll("[data-x]").forEach(function (b) {
      b.addEventListener("click", function () { input.value = Math.min(1e9, Math.floor(Number(input.value) || 1) * 2); render(); });
    });
    input.addEventListener("keydown", function (e) { e.stopPropagation(); });
    render();
  });
})();
