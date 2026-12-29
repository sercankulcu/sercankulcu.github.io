/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Python ile Veri Yapıları laboratuvarı: sunuma gömülü, Python kodunu satır satır izleyen çalışma alanı (deck.js'ten sonra yüklenir).
   Java dersindeki dsy-lab.js dosyasının Python sürümüdür; biçimi ve sınıf adları aynıdır, modelleri Python koduna göre yazılmıştır.
   <div class="ds-deck__demo lab-demo" data-demo="dsy-lab">
     <script type="text/x-python" data-algo="secimli">…sunumdaki Python kodu…</script>   (bir ya da daha çok algoritma)
     <template class="lab-ornekler">
       <option data-algo="secimli" data-girdi="64, 25, 12, 22, 11">Seçimli sıralama: 64, 25, 12, 22, 11</option>
     </template>
   </div>
   Her algoritmanın modeli (MODELLER) girdiyi çözümler, gerekirse koddaki örnek değerleri girdiyle değiştirir ve işlemi
   gerçekten yürütür: her adımda çalışan satır, değişkenler, yapının çizimi, çıktı ve açıklama üretilir.
   Adımların satır sırası Python'un izleme işlevinin (sys.settrace) verdiği sırayla aynıdır: for satırı her turda ve değerler
   tükendiğinde bir kez daha çalışır; değişkenler döngüden sonra son değerlerini korur.
   Geri düğmesi bir önceki adımın kaydını gösterir; adımlar girdi değişince yeniden hesaplanır.
   İki dilli: laboratuvarın en yakın lang özniteliği (html dışında) "en" ile başlıyorsa arayüz, açıklamalar ve hata
   iletileri İngilizcedir; İngilizce sunumdaki kod İngilizce adlar kullanır, modeller satırları her modelin
   en tablosundaki adlarla bulur (tablo: Türkçe koddaki ad → İngilizce koddaki ad).
   Modeller DOM kullanmaz; node altında require edilerek test edilir (module.exports). */
(function () {
  "use strict";

  /* ---------- ortak yardımcılar ---------- */
  var EN = false;
  function tx(tr, en) { return EN ? en : tr; }
  function pl(n, w, ws) { return n + " " + (n === 1 ? w : (ws || w + "s")); }
  function DD() { return tx("Dönüş değeri", "Return value"); }
  function BOS() { return tx("boş", "empty"); }
  function LabHata(msg) { this.msg = msg; }
  function hata(msg) { throw new LabHata(msg); }
  function kopya(x) { return x == null ? x : JSON.parse(JSON.stringify(x)); }
  /* Python yazımı: liste, kesirli sayı, dizgi, True/False */
  function liste(d) { return "[" + d.join(", ") + "]"; }
  function pyFloat(v) {
    if (Object.is(v, -0)) return "-0.0";
    if (Number.isInteger(v)) return v.toFixed(1);
    return String(v);
  }
  function pyStr(c) { return "'" + c + "'"; }
  function pyBool(b) { return b ? "True" : "False"; }
  function trEksi(x) { return String(x).replace("-", "−"); }
  /* hücrede kısa kesirli sayı: en çok iki basamak, tam değerler 4.0 biçiminde */
  function kisaF(v) {
    if (Number.isInteger(v)) return v.toFixed(1);
    var t = (Math.round(v * 100) / 100).toFixed(2).replace(/0$/, "");
    return t.length > 5 ? (Math.round(v * 10) / 10).toFixed(1) : t;
  }
  function sayilar(t, en, enCok, alt, ust) {
    var p = String(t).split(/[,;\s]+/).filter(function (x) { return x !== ""; });
    if (p.length < en || p.length > enCok) hata(tx("Girdi " + (en === enCok ? en : "en az " + en + ", en çok " + enCok) + " tam sayı içermeli.",
      "The input must contain " + (en === enCok ? (en === 1 ? "exactly one integer" : "exactly " + en + " integers") : "between " + en + " and " + enCok + " integers") + "."));
    return p.map(function (x) {
      if (!/^[-+]?\d+$/.test(x)) hata(tx("“" + x + "” bir tam sayı değil; sayılar virgülle ayrılmalı.", "“" + x + "” is not an integer; separate the numbers with commas."));
      var v = parseInt(x, 10) || 0;
      if (v < alt || v > ust) hata(tx("Sayılar " + trEksi(alt) + " ile " + ust + " arasında olmalı (" + trEksi(v) + " uygun değil).",
        "Numbers must be between " + trEksi(alt) + " and " + ust + " (" + trEksi(v) + " is out of range)."));
      return v;
    });
  }
  function ikiParca(t, ad) {
    var p = String(t).split("|");
    if (p.length !== 2) hata(tx("Girdi “" + ad + "” biçiminde, iki parçanın arasında | işaretiyle yazılmalı.", "Write the input as “" + ad + "”, with a | between the two parts."));
    return p;
  }
  /* satırdaki ilk […] listesini yeni öğelerle değiştirir */
  function koseli(satir, d) { return satir.replace(/\[[^\]]*\]/, liste(d)); }
  function yerlestir(satirlar, anahtar, f) {
    return satirlar.map(function (s) { return s.indexOf(anahtar) >= 0 ? f(s) : s; });
  }

  /* izleyici: anahtar metin → satır numarası; her adım bir kayıt. İngilizce kipte anahtardaki adlar modelin en tablosuyla çevrilir. */
  function Izci(satirlar, ke) { this.s = satirlar; this.ke = ke || {}; this.adimlar = []; this.cikti = ""; this.ciktiAd = tx("Çıktı", "Output"); }
  Izci.prototype.satir = function (anahtar, kacinci) {
    var k = kacinci || 1, ke = this.ke;
    var a = EN ? anahtar.replace(/[A-Za-z_]\w*/g, function (w) { return Object.prototype.hasOwnProperty.call(ke, w) ? ke[w] : w; }) : anahtar;
    for (var i = 0; i < this.s.length; i++) if (this.s[i].indexOf(a) >= 0 && --k === 0) return i + 1;
    throw new Error("Kodda satır bulunamadı: " + a);
  };
  Izci.prototype.kaydet = function (anahtar, msg, vars, g, ek) {
    var a = { satir: Array.isArray(anahtar) ? this.satir(anahtar[0], anahtar[1]) : this.satir(anahtar),
      msg: msg, vars: kopya(vars), g: kopya(g), cikti: this.cikti, ciktiAd: this.ciktiAd };
    if (ek) for (var k in ek) a[k] = ek[k];
    this.adimlar.push(a);
  };

  /* dizi satırı: ad, değerler, işaretçiler {ad: indis}, sınıflar {indis: sınıf} */
  function sira(ad, d, isaret, sinif, ekle) {
    var r = { ad: ad, d: d.map(function (v) { return v == null ? "" : String(v); }), c: [], p: [] };
    for (var i = 0; i < d.length; i++) { r.c.push(""); r.p.push(""); }
    if (sinif) for (var k in sinif) if (k >= 0 && k < d.length && sinif[k]) r.c[k] = (r.c[k] ? r.c[k] + " " : "") + sinif[k];
    if (isaret) for (var a in isaret) {
      var x = isaret[a];
      if (x == null) continue;
      if (x >= 0 && x < d.length) r.p[x] = r.p[x] ? r.p[x] + "," + a : a;
      else if (x === d.length) r.son = (r.son ? r.son + "," : "") + a;
    }
    if (ekle) for (var e in ekle) r[e] = ekle[e];
    return r;
  }
  function vlist(o) {
    var r = [];
    for (var k in o) if (o[k] != null) r.push([k, String(o[k])]);
    return r;
  }
  function sin(i, c) { var o = {}; o[i] = c; return o; }
  /* range(bas, son) değerleri: 0, 1, 2 ya da 0, 1, …, 9 */
  function degerler(bas, son) {
    var r = [];
    if (son - bas > 4) return bas + ", " + (bas + 1) + ", …, " + (son - 1);
    for (var i = bas; i < son; i++) r.push(i);
    return r.join(", ");
  }
  function rangeAd(bas, son) { return "range(" + (bas ? bas + ", " : "") + son + ")"; }
  /* for satırının açıklaması: ilk tur, sonraki tur, değerler bitti */
  function forMsg(ad, v, bas, son) {
    var R = rangeAd(bas, son), tek = son - bas === 1;
    if (v >= son) return tx(R + " bitti, sırada değer yok: döngü biter.", R + " is used up, there is no next value: the loop ends.");
    if (v === bas) return tek ? tx(R + " yalnız " + bas + " değerini verir: " + ad + " = " + v + ".", R + " gives just the value " + bas + ": " + ad + " = " + v + ".") :
      tx(R + " sırayla " + degerler(bas, son) + " değerlerini verir; ilki " + ad + " = " + v + ".", R + " gives " + degerler(bas, son) + " in turn; the first is " + ad + " = " + v + ".");
    return tx(ad + ", " + R + " içindeki sıradaki değeri alır: " + ad + " = " + v + ".", ad + " takes the next value of " + R + ": " + ad + " = " + v + ".");
  }

  var MODELLER = {};
  var ETK_SAYI = ["Girdi (virgülle ayrılmış sayılar)", "Input (comma-separated numbers)"];

  /* ---------- Bölüm 2: ikili arama, önek ortalamaları ---------- */
  function aramaGirdisi(t) {
    var p = ikiParca(t, tx("sıralı sayılar | aranan", "sorted numbers | target"));
    var d = sayilar(p[0], 1, 10, -99, 999), h = sayilar(p[1], 1, 1, -99, 999)[0];
    var s = d.slice().sort(function (x, y) { return x - y; });
    return { a: s, hedef: h, siralandi: s.join() !== d.join() };
  }
  MODELLER.ikiliArama = {
    etiket: ["Girdi (sıralı sayılar | aranan)", "Input (sorted numbers | target)"],
    en: { ikili_arama: "binary_search", hedef: "target" },
    coz: aramaGirdisi,
    calis: function (g, Z) {
      var a = g.a, n = a.length, lo = null, hi = null, mid = null, bak = false, tur = 0;
      Z.ciktiAd = DD();
      function A(k, msg, sinif) {
        var c = {};
        for (var i = 0; i < n; i++) if (hi != null && (i < lo || i > hi)) c[i] = "is-off";
        if (sinif) for (var x in sinif) c[x] = sinif[x];
        Z.kaydet(k, msg, vlist({ [tx("hedef", "target")]: g.hedef, lo: lo, hi: hi, mid: mid, "a[mid]": bak ? a[mid] : null, [tx("tur", "round")]: tur }),
          { satir: [sira("a", a, { lo: lo, hi: hi, mid: bak ? mid : null }, c)] });
      }
      A("def ikili_arama", tx("ikili_arama, " + n + " öğeli sıralı a listesi ve hedef = " + g.hedef + " ile çağrılır." +
        (g.siralandi ? " Girdi sıralı olmadığından liste küçükten büyüğe sıralanarak kullanılır." : ""),
        "binary_search is called with a sorted list a of " + pl(n, "item") + " and target = " + g.hedef + "." +
        (g.siralandi ? " The input was not sorted, so it is sorted in ascending order first." : "")));
      lo = 0;
      A("lo = 0", tx("lo = 0: arama aralığının sol ucu ilk öğedir.", "lo = 0: the left end of the search range is the first item."));
      hi = n - 1;
      A("hi = len(a) - 1", tx("hi = len(a) − 1 = " + n + " − 1 = " + hi + "; arama aralığı lo = 0 ile hi = " + hi + " arası, iki uç da dahil.",
        "hi = len(a) − 1 = " + n + " − 1 = " + hi + "; the search range runs from lo = 0 to hi = " + hi + ", both ends included."));
      for (;;) {
        bak = false;
        if (lo > hi) {
          A("while lo <= hi", tx("lo = " + lo + " > hi = " + trEksi(hi) + ": aralık boşaldı, döngü biter.", "lo = " + lo + " > hi = " + trEksi(hi) + ": the range is empty, so the loop ends."));
          Z.cikti = "-1";
          A("return -1", tx("Hedef " + g.hedef + " listede yok; " + tur + " turdan sonra −1 döndürülür.", "The target " + g.hedef + " is not in the list; −1 is returned after " + pl(tur, "round") + "."));
          return;
        }
        tur++;
        A("while lo <= hi", tx("lo = " + lo + " ≤ hi = " + hi + ": aralıkta " + (hi - lo + 1) + " öğe var; " + tur + ". tur başlar.",
          "lo = " + lo + " ≤ hi = " + hi + ": " + pl(hi - lo + 1, "item") + " left in the range; round " + tur + " begins."));
        mid = Math.floor((lo + hi) / 2); bak = true;
        A("mid = (lo + hi) // 2", tx("mid = (" + lo + " + " + hi + ") // 2 = " + mid + " (// tam sayı bölmesidir); a[" + mid + "] = " + a[mid] + ".",
          "mid = (" + lo + " + " + hi + ") // 2 = " + mid + " (// is floor division); a[" + mid + "] = " + a[mid] + "."), sin(mid, "is-cmp"));
        if (a[mid] === g.hedef) {
          A("if a[mid] == hedef", tx("a[" + mid + "] = " + a[mid] + " hedefe eşit: koşul doğru.", "a[" + mid + "] = " + a[mid] + " equals the target: the condition is true."), sin(mid, "is-cmp"));
          Z.cikti = String(mid);
          A("return mid", tx("Bulundu: " + mid + " döndürülür (" + tur + " tur).", "Found: " + mid + " is returned (" + pl(tur, "round") + ")."), sin(mid, "is-done"));
          return;
        }
        A("if a[mid] == hedef", tx("a[" + mid + "] = " + a[mid] + " ≠ " + g.hedef + "; aranan değer bu konumda değil.",
          "a[" + mid + "] = " + a[mid] + " ≠ " + g.hedef + "; the target is not at this position."), sin(mid, "is-cmp"));
        if (a[mid] < g.hedef) {
          A("if a[mid] < hedef", tx("a[" + mid + "] = " + a[mid] + " < " + g.hedef + " doğru: hedef listede varsa sağ yarıdadır.",
            "a[" + mid + "] = " + a[mid] + " < " + g.hedef + " is true: if the target is present, it is in the right half."), sin(mid, "is-cmp"));
          lo = mid + 1;
          A("lo = mid + 1", tx("lo = mid + 1 = " + lo + "; mid ve solundaki öğeler elenir.", "lo = mid + 1 = " + lo + "; mid and everything to its left are ruled out."));
        } else {
          A("if a[mid] < hedef", tx("a[" + mid + "] = " + a[mid] + " < " + g.hedef + " yanlış: hedef listede varsa sol yarıdadır; else dalına geçilir.",
            "a[" + mid + "] = " + a[mid] + " < " + g.hedef + " is false: if the target is present, it is in the left half; we take the else branch."), sin(mid, "is-cmp"));
          hi = mid - 1;
          A("hi = mid - 1", tx("hi = mid − 1 = " + trEksi(hi) + "; mid ve sağındaki öğeler elenir.", "hi = mid − 1 = " + trEksi(hi) + "; mid and everything to its right are ruled out."));
        }
      }
    }
  };

  function onekGirdisi(t) { return { x: sayilar(t, 1, 7, -99, 99) }; }
  function kacToplama(n) { return tx(n + " toplama", pl(n, "addition")); }
  MODELLER.onekOrt1 = {
    etiket: ETK_SAYI,
    en: { onek_ort1: "prefix_average1", top: "total" },
    coz: onekGirdisi,
    calis: function (g, Z) {
      var x = g.x, n = null, a = null, j = null, i = null, ic = false, dis = false, top = null, say = 0;
      Z.ciktiAd = DD();
      function A(k, msg, cx, ca) {
        var rows = [sira("x", x, { i: ic ? i : null, j: dis && !ic ? j : null }, cx)];
        if (a) rows.push(sira("a", a.map(kisaF), { j: dis ? j : null }, ca));
        Z.kaydet(k, msg, vlist({ n: n, j: j, i: i, [tx("top", "total")]: top == null ? null : pyFloat(top), [tx("toplama", "additions")]: say }), { satir: rows });
      }
      A("def onek_ort1", tx("onek_ort1, x = " + liste(x) + " listesiyle çağrılır; a[j], x listesinin ilk j + 1 öğesinin ortalaması olacak.",
        "prefix_average1 is called with x = " + liste(x) + "; a[j] will be the average of the first j + 1 items of x."));
      n = x.length;
      A("n = len(x)", "n = len(x) = " + n + ".");
      a = x.map(function () { return 0; });
      A("a = [0.0] * n", tx("[0.0] * " + n + ": " + n + " öğeli a listesi oluşturulur; öğelerin hepsi 0.0.", "[0.0] * " + n + ": the list a is created with " + pl(n, "item") + (n === 1 ? ", 0.0." : ", all 0.0.")));
      for (var q = 0; q < n; q++) {
        j = q; dis = true;
        A("for j in range(n)", forMsg("j", j, 0, n));
        top = 0;
        A("top = 0.0", tx("top = 0.0; x listesinin " + (j ? "ilk " + (j + 1) + " öğesi baştan toplanacak." : "yalnız ilk öğesi toplanacak."), "total = 0.0; " + (j ? "the first " + (j + 1) + " items of x are summed from scratch." : "only the first item of x will be added.")));
        ic = true;
        for (var r = 0; r <= j; r++) {
          i = r;
          var c = {};
          for (var w = 0; w <= i; w++) c[w] = "is-cmp";
          A("for i in range(j + 1)", forMsg("i", i, 0, j + 1), c);
          c[i] = "is-set";
          top += x[i]; say++;
          A("top += x[i]", tx("top += x[" + i + "]: " + x[i] + " eklenir, top = " + pyFloat(top) + "; şimdiye kadar " + say + " toplama yapıldı.",
            "total += x[" + i + "]: " + x[i] + " is added, total = " + pyFloat(top) + "; " + pl(say, "addition") + " so far."), c);
        }
        ic = false;
        A("for i in range(j + 1)", tx(rangeAd(0, j + 1) + " bitti: iç döngü j = " + j + " için " + (j + 1) + " toplama yaptı.",
          rangeAd(0, j + 1) + " is used up: the inner loop made " + pl(j + 1, "addition") + " for j = " + j + "."));
        a[j] = top / (j + 1);
        A("a[j] = top / (j + 1)", tx("a[" + j + "] = " + pyFloat(top) + " / " + (j + 1) + " = " + pyFloat(a[j]) + "; / her zaman kesirli sayı (float) verir.",
          "a[" + j + "] = " + pyFloat(top) + " / " + (j + 1) + " = " + pyFloat(a[j]) + "; / always gives a float."), null, sin(j, "is-set"));
      }
      dis = false;
      A("for j in range(n)", forMsg("j", n, 0, n));
      Z.cikti = liste(a.map(pyFloat));
      A("return a", tx("a döndürülür. Toplam " + say + " toplama: 1 + 2 + … + n = n(n + 1)/2 = " + (n * (n + 1) / 2) + ", yani O(n²).",
        "a is returned. " + pl(say, "addition") + " in all: 1 + 2 + … + n = n(n + 1)/2 = " + (n * (n + 1) / 2) + ", so O(n²)."));
    }
  };
  MODELLER.onekOrt2 = {
    etiket: ETK_SAYI,
    en: { onek_ort2: "prefix_average2", top: "total" },
    coz: onekGirdisi,
    calis: function (g, Z) {
      var x = g.x, n = null, a = null, j = null, dis = false, top = null, say = 0;
      Z.ciktiAd = DD();
      function A(k, msg, cx, ca) {
        var rows = [sira("x", x, { j: dis ? j : null }, cx)];
        if (a) rows.push(sira("a", a.map(kisaF), { j: dis ? j : null }, ca));
        Z.kaydet(k, msg, vlist({ n: n, j: j, [tx("top", "total")]: top == null ? null : pyFloat(top), [tx("toplama", "additions")]: say }), { satir: rows });
      }
      A("def onek_ort2", tx("onek_ort2, x = " + liste(x) + " listesiyle çağrılır; toplam bir önceki turdan sürdürülecek.",
        "prefix_average2 is called with x = " + liste(x) + "; the running total carries over from one round to the next."));
      n = x.length;
      A("n = len(x)", "n = len(x) = " + n + ".");
      a = x.map(function () { return 0; });
      A("a = [0.0] * n", tx("[0.0] * " + n + ": " + n + " öğeli a listesi oluşturulur; öğelerin hepsi 0.0.", "[0.0] * " + n + ": the list a is created with " + pl(n, "item") + (n === 1 ? ", 0.0." : ", all 0.0.")));
      top = 0;
      A("top = 0.0", tx("top = 0.0; döngüden önce yalnız bir kez sıfırlanır.", "total = 0.0; it is set to zero only once, before the loop."));
      for (var q = 0; q < n; q++) {
        j = q; dis = true;
        A("for j in range(n)", forMsg("j", j, 0, n));
        top += x[j]; say++;
        var c = {};
        for (var w = 0; w < j; w++) c[w] = "is-cmp";
        c[j] = "is-set";
        A("top += x[j]", tx("top += x[" + j + "]: " + x[j] + " eklenir, top = " + pyFloat(top) + "; " + (j ? "bu tek toplama ilk " + (j + 1) + " öğenin toplamını verir" : "top artık ilk öğeye eşit") + " (şimdiye kadar " + kacToplama(say) + ").",
          "total += x[" + j + "]: " + x[j] + " is added, total = " + pyFloat(top) + "; " + (j ? "this single addition gives the sum of the first " + (j + 1) + " items" : "total now equals the first item") + " (" + kacToplama(say) + " so far)."), c);
        a[j] = top / (j + 1);
        A("a[j] = top / (j + 1)", "a[" + j + "] = " + pyFloat(top) + " / " + (j + 1) + " = " + pyFloat(a[j]) + ".", null, sin(j, "is-set"));
      }
      dis = false;
      A("for j in range(n)", forMsg("j", n, 0, n));
      Z.cikti = liste(a.map(pyFloat));
      A("return a", tx("a döndürülür. Toplam " + say + " toplama: her j için bir tane, yani O(n).", "a is returned. " + pl(say, "addition") + " in all, one per j, so O(n)."));
    }
  };

  /* ---------- Bölüm 3: seçimli ve eklemeli sıralama ---------- */
  function siralamaGirdisi(t) { return { d: sayilar(t, 2, 10, -99, 999) }; }
  MODELLER.secimli = {
    etiket: ETK_SAYI,
    en: { dizi: "arr", min_indis: "min_index" },
    coz: siralamaGirdisi,
    kod: function (s, g) { return yerlestir(s, tx("dizi = [", "arr = ["), function (x) { return koseli(x, g.d); }); },
    calis: function (g, Z) {
      var d = g.d.slice(), n = null, i = null, j = null, mi = null, dis = false, ic = false, k = 0, yerinde = 0, D = tx("dizi", "arr"), M = tx("min_indis", "min_index");
      function A(key, msg, sinif) {
        var c = {};
        for (var q = 0; q < yerinde; q++) c[q] = "is-done";
        if (sinif) for (var x in sinif) c[x] = (c[x] ? c[x] + " " : "") + sinif[x];
        Z.kaydet(key, msg, vlist({ n: n, i: i, j: j, [M]: mi, [tx("karşılaştırma", "comparisons")]: k }),
          { satir: [sira(D, d, { i: dis ? i : null, j: ic ? j : null, min: dis && mi != null && mi >= i ? mi : null }, c)] });
      }
      A("dizi = [", tx("dizi, " + d.length + " öğeli bir liste olarak oluşturulur: " + liste(d) + ".", "arr is created as a list of " + pl(d.length, "item") + ": " + liste(d) + "."));
      n = d.length;
      A("n = len(dizi)", tx("n = len(dizi) = " + n + "; dış döngü n − 1 = " + (n - 1) + " tur dönecek.", "n = len(arr) = " + n + "; the outer loop will make n − 1 = " + pl(n - 1, "pass", "passes") + "."));
      for (var q = 0; q < n - 1; q++) {
        i = q; dis = true;
        A("for i in range(n - 1)", forMsg("i", i, 0, n - 1) + tx(" Bu turda " + D + "[" + i + "] yerine gelecek öğe aranır: kalan " + (n - i) + " öğenin en küçüğü.",
          " This pass looks for the item that belongs in arr[" + i + "]: the smallest of the remaining " + (n - i) + "."));
        mi = i;
        A("min_indis = i", tx("min_indis = i = " + i + "; şimdilik en küçük aday dizi[" + i + "] = " + d[i] + ".", "min_index = i = " + i + "; the smallest candidate so far is arr[" + i + "] = " + d[i] + "."), sin(i, "is-cmp"));
        ic = true;
        for (var r = i + 1; r < n; r++) {
          j = r;
          A("for j in range(i + 1, n)", forMsg("j", j, i + 1, n), sin(mi, "is-cmp"));
          k++;
          var dogru = d[j] < d[mi], c = {};
          c[j] = "is-cmp"; c[mi] = "is-cmp";
          A("if dizi[j] < dizi[min_indis]", tx("dizi[" + j + "] = " + d[j] + " < dizi[" + mi + "] = " + d[mi] + " karşılaştırması " + (dogru ? "doğru." : "yanlış; min_indis değişmez."),
            "arr[" + j + "] = " + d[j] + " < arr[" + mi + "] = " + d[mi] + " is " + (dogru ? "true." : "false; min_index stays the same.")), c);
          if (dogru) {
            mi = j;
            A("min_indis = j", tx("min_indis = " + j + "; yeni en küçük aday " + d[j] + ".", "min_index = " + j + "; the new smallest candidate is " + d[j] + "."), sin(j, "is-cmp"));
          }
        }
        ic = false;
        A("for j in range(i + 1, n)", tx(rangeAd(i + 1, n) + " bitti: en küçük öğe dizi[" + mi + "] = " + d[mi] + ".", rangeAd(i + 1, n) + " is used up: the smallest item is arr[" + mi + "] = " + d[mi] + "."), sin(mi, "is-cmp"));
        var once = d[i];
        d[i] = d[mi]; d[mi] = once; yerinde = i + 1;
        var cs = {};
        cs[i] = "is-set"; cs[mi] = "is-set";
        A("dizi[i], dizi[min_indis] =", mi === i ? tx("i = min_indis = " + i + ": en küçük öğe zaten yerinde, takas bir şey değiştirmez.", "i = min_index = " + i + ": the smallest item is already in place, so the swap changes nothing.") :
          tx("Takas: dizi[" + i + "] ile dizi[" + mi + "] tek atamayla yer değiştirir; dizi[" + i + "] = " + d[i] + ", dizi[" + mi + "] = " + d[mi] + ".",
            "Swap: arr[" + i + "] and arr[" + mi + "] trade places in one assignment; arr[" + i + "] = " + d[i] + ", arr[" + mi + "] = " + d[mi] + "."), cs);
      }
      dis = false; yerinde = n;
      A("for i in range(n - 1)", forMsg("i", n - 1, 0, n - 1) + tx(" Liste sıralandı: " + liste(d) + " (" + k + " karşılaştırma).", " The list is sorted: " + liste(d) + " (" + pl(k, "comparison") + ")."));
    }
  };
  MODELLER.eklemeli = {
    etiket: ETK_SAYI,
    en: { eklemeli_sirala: "insertion_sort", anahtar: "key" },
    coz: siralamaGirdisi,
    calis: function (g, Z) {
      var a = g.d.slice(), n = a.length, k = null, anahtar = null, j = null, dis = false, ic = false, kars = 0, sirali = 1;
      function A(key, msg, sinif) {
        var c = {};
        for (var q = 0; q < sirali; q++) c[q] = "is-done";
        if (sinif) for (var x in sinif) c[x] = sinif[x];
        Z.kaydet(key, msg, vlist({ k: k, [tx("anahtar", "key")]: anahtar, j: j, [tx("karşılaştırma", "comparisons")]: kars }), { satir: [sira("a", a, { k: dis ? k : null, j: ic ? j : null }, c)] });
      }
      A("def eklemeli_sirala", tx("eklemeli_sirala, a = " + liste(a) + " listesiyle çağrılır; tek başına a[0] sıralı sayılır.", "insertion_sort is called with a = " + liste(a) + "; a[0] on its own counts as sorted."));
      for (var q = 1; q < n; q++) {
        k = q; dis = true;
        A("for k in range(1, len(a))", forMsg("k", k, 1, n));
        anahtar = a[k];
        A("anahtar = a[k]", tx("anahtar = a[" + k + "] = " + anahtar + "; solundaki sıralı kısma yerleştirilecek.", "key = a[" + k + "] = " + anahtar + "; it will be inserted into the sorted part on its left."), sin(k, "is-cmp"));
        j = k; ic = true;
        A("j = k", tx("j = k = " + k + "; anahtarın yeri bu konumdan sola doğru aranır.", "j = k = " + k + "; we look for key's place, moving left from here."), sin(j, "is-cmp"));
        while (j > 0) {
          kars++;
          var buyuk = a[j - 1] > anahtar;
          A("while j > 0", tx("j = " + j + " > 0 ve a[" + (j - 1) + "] = " + a[j - 1] + " > anahtar = " + anahtar + " karşılaştırması " + (buyuk ? "doğru: " + a[j - 1] + " bir sağa kayacak." : "yanlış: anahtarın yeri bulundu, döngü biter."),
            "j = " + j + " > 0, and a[" + (j - 1) + "] = " + a[j - 1] + " > key = " + anahtar + " is " + (buyuk ? "true: " + a[j - 1] + " moves one place right." : "false: key's place is found, so the loop ends.")), sin(j - 1, "is-cmp"));
          if (!buyuk) break;
          a[j] = a[j - 1];
          A("a[j] = a[j - 1]", tx("a[" + j + "] = a[" + (j - 1) + "] = " + a[j] + " (sağa kaydırma).", "a[" + j + "] = a[" + (j - 1) + "] = " + a[j] + " (shift right)."), sin(j, "is-set"));
          j--;
          A("j -= 1", tx("j bir azalır: j = " + j + ".", "j drops by one: j = " + j + "."));
        }
        if (j === 0) A("while j > 0", tx("j = 0: listenin başına gelindi. j > 0 yanlış olduğundan and'in sağı hiç hesaplanmaz; döngü biter.", "j = 0: we reached the start of the list. j > 0 is false, so the right side of and is never evaluated; the loop ends."));
        a[j] = anahtar; sirali = k + 1;
        A("a[j] = anahtar", tx("a[" + j + "] = anahtar = " + anahtar + "; baştan ilk " + (k + 1) + " öğe artık sıralı.", "a[" + j + "] = key = " + anahtar + "; the first " + (k + 1) + " items are now sorted."), sin(j, "is-set"));
        ic = false;
      }
      dis = false;
      A("for k in range(1, len(a))", forMsg("k", n, 1, n) + tx(" Liste sıralandı: " + liste(a) + " (" + kars + " karşılaştırma).", " The list is sorted: " + liste(a) + " (" + pl(kars, "comparison") + ")."));
    }
  };

  /* ---------- Bölüm 4: çağrı yığını ---------- */
  /* çerçeve: ad (çağrı), y (yerel değişkenler), d (durum) */
  function bekl(x) { return tx("bekliyor: ", "waiting: ") + x; }
  function donus(v) { return tx("dönüş ", "returns ") + v; }
  function cagriSay(n) { return tx(n + " çağrı yapıldı", n === 1 ? "1 call was made" : n + " calls were made"); }
  function CagriIzi(Z) { this.Z = Z; this.fr = [{ ad: "main", y: "", d: "" }]; this.cagri = 0; }
  CagriIzi.prototype.ust = function () { return this.fr[this.fr.length - 1]; };
  CagriIzi.prototype.A = function (k, msg, ek) {
    var fr = this.fr.map(function (f, i, all) { return { ad: f.ad, y: f.y, d: f.d, c: i === all.length - 1 ? "is-top" : "" }; });
    var u = this.ust(), v = { [tx("derinlik", "depth")]: this.fr.length - 1, [tx("çağrı sayısı", "calls")]: this.cagri };
    var g = { cerceve: fr };
    if (ek) g.satir = ek;
    this.Z.kaydet(k, msg, (u.v || []).concat(vlist(v)), g);
  };
  CagriIzi.prototype.gir = function (ad, y, v) { this.cagri++; this.fr.push({ ad: ad, y: y, d: tx("çalışıyor", "running"), v: v }); };
  CagriIzi.prototype.cik = function () { this.fr.pop(); };
  function cagriDegistir(s, ad, desen, yeni) {
    return yerlestir(s, "print(" + ad + "(", function (x) { return x.replace(new RegExp(ad + desen), yeni); });
  }
  function POP() { return tx(" ve çerçeve yığından çıkar.", " and the frame is popped off the stack."); }

  MODELLER.faktoriyel = {
    etiket: ["Girdi (n, 0–10)", "Input (n, 0–10)"],
    en: { faktoriyel: "factorial" },
    coz: function (t) { return { n: sayilar(t, 1, 1, 0, 10)[0] }; },
    kod: function (s, g) { var F = tx("faktoriyel", "factorial"); return cagriDegistir(s, F, "\\(\\d+\\)", F + "(" + g.n + ")"); },
    calis: function (g, Z) {
      var C = new CagriIzi(Z), F = tx("faktoriyel", "factorial");
      C.ust().d = bekl(F + "(" + g.n + ")");
      C.A("print(faktoriyel(", tx("Ana program faktoriyel(" + g.n + ") çağrısını yapar; çağrı yığınına yeni bir çerçeve eklenecek.",
        "The main program calls factorial(" + g.n + "); a new frame will be pushed onto the call stack."));
      function f(n) {
        C.gir(F + "(" + n + ")", "n = " + n, [["n", String(n)]]);
        var taban = n <= 1;
        C.A("if n <= 1", tx("Yeni çerçeve: n = " + n + ". n <= 1 koşulu " + (taban ? "doğru: taban durum." : "yanlış: özyinelemeli adım."),
          "New frame: n = " + n + ". n <= 1 is " + (taban ? "true: base case." : "false: recursive step.")));
        if (taban) {
          C.ust().d = donus(1);
          C.A("return 1", tx("faktoriyel(" + n + ") 1 döndürür", "factorial(" + n + ") returns 1") + POP());
          C.cik();
          return 1;
        }
        C.ust().d = bekl(F + "(" + (n - 1) + ")");
        C.A("return n * faktoriyel(n - 1)", tx("Çarpım için önce faktoriyel(" + (n - 1) + ") çağrılır; n = " + n + " olan çerçeve dönüşü bekler.",
          "Before multiplying, factorial(" + (n - 1) + ") is called; the frame with n = " + n + " waits for it to return."));
        var r = f(n - 1), v = n * r;
        C.ust().d = donus(v);
        C.ust().v = [["n", String(n)], [F + "(n - 1)", String(r)]];
        C.A("return n * faktoriyel(n - 1)", tx("faktoriyel(" + (n - 1) + ") = " + r + " döndü; " + n + " * " + r + " = " + v + " döndürülür", "factorial(" + (n - 1) + ") returned " + r + "; " + n + " * " + r + " = " + v + " is returned") + POP());
        C.cik();
        return v;
      }
      var r = f(g.n);
      C.ust().d = "";
      Z.cikti = r + "\n";
      C.A("print(faktoriyel(", tx("print, sonucu yazar: " + r + ". Çağrı yığınında yalnız ana program kaldı. En çok " + C.cagri + " faktoriyel çerçevesi üst üste birikti.",
        "print writes the result: " + r + ". Only the main program is left on the call stack. At most " + pl(C.cagri, "factorial frame") + (C.cagri === 1 ? " was" : " were") + " on the stack at once."));
    }
  };
  MODELLER.toplam = {
    etiket: ETK_SAYI,
    en: { toplam: "total" },
    coz: function (t) { return { a: sayilar(t, 1, 8, -99, 999) }; },
    kod: function (s, g) {
      var F = tx("toplam", "total");
      s = yerlestir(s, "a = [", function (x) { return koseli(x, g.a); });
      return cagriDegistir(s, F, "\\(a, \\d+\\)", F + "(a, " + g.a.length + ")");
    },
    calis: function (g, Z) {
      var a = g.a, C = new CagriIzi(Z), hl = null, F = tx("toplam", "total");
      function dz() { var c = {}; if (hl != null) c[hl[0]] = hl[1]; return [sira("a", a, null, c)]; }
      C.A("a = [", tx("a listesi oluşturulur: " + liste(a) + ".", "The list a is created: " + liste(a) + "."), dz());
      C.ust().d = bekl(F + "(a, " + a.length + ")");
      C.A("print(toplam(", tx("Ana program toplam(a, " + a.length + ") çağrısını yapar: " + (a.length === 1 ? "tek öğenin" : "ilk " + a.length + " öğenin") + " toplamı istenir.",
        "The main program calls total(a, " + a.length + "): it asks for the sum of the first " + (a.length === 1 ? "item." : a.length + " items.")), dz());
      function f(n) {
        C.gir(F + "(a, " + n + ")", "n = " + n, [["n", String(n)]]);
        var taban = n === 0;
        hl = null;
        C.A("if n == 0", tx("Yeni çerçeve: n = " + n + ". n == 0 koşulu " + (taban ? "doğru: taban durum." : "yanlış: özyinelemeli adım."),
          "New frame: n = " + n + ". n == 0 is " + (taban ? "true: base case." : "false: recursive step.")), dz());
        if (taban) {
          C.ust().d = donus(0);
          C.A("return 0", tx("Sıfır öğenin toplamı 0: toplam(a, 0) 0 döndürür", "The sum of no items is 0: total(a, 0) returns 0") + POP(), dz());
          C.cik();
          return 0;
        }
        C.ust().d = bekl(F + "(a, " + (n - 1) + ")");
        C.A("return toplam(a, n - 1) + a[n - 1]", tx("Önce toplam(a, " + (n - 1) + ") çağrılır; a[" + (n - 1) + "] sonra eklenecek.",
          "total(a, " + (n - 1) + ") is called first; a[" + (n - 1) + "] will be added afterward."), dz());
        var r = f(n - 1), v = r + a[n - 1];
        hl = [n - 1, "is-set"];
        C.ust().d = donus(v);
        C.ust().v = [["n", String(n)], [F + "(a, n - 1)", String(r)], ["a[n - 1]", String(a[n - 1])]];
        C.A("return toplam(a, n - 1) + a[n - 1]", tx("toplam(a, " + (n - 1) + ") = " + r + " döndü; " + r + " + a[" + (n - 1) + "] = " + r + " + " + a[n - 1] + " = " + v + " döndürülür.",
          "total(a, " + (n - 1) + ") returned " + r + "; " + r + " + a[" + (n - 1) + "] = " + r + " + " + a[n - 1] + " = " + v + " is returned."), dz());
        C.cik();
        return v;
      }
      var r = f(a.length);
      hl = null;
      C.ust().d = "";
      Z.cikti = r + "\n";
      C.A("print(toplam(", tx("print, sonucu yazar: " + r + ". " + (a.length + 1) + " çağrı yapıldı, her biri O(1) iş: O(n).",
        "print writes the result: " + r + ". " + (a.length + 1) + " calls were made, each doing O(1) work: O(n)."), dz());
    }
  };
  MODELLER.fib = {
    etiket: ["Girdi (n, 0–7)", "Input (n, 0–7)"],
    coz: function (t) { return { n: sayilar(t, 1, 1, 0, 7)[0] }; },
    kod: function (s, g) { return cagriDegistir(s, "fib", "\\(\\d+\\)", "fib(" + g.n + ")"); },
    calis: function (g, Z) {
      var C = new CagriIzi(Z), bilinen = {};
      C.ust().d = bekl("fib(" + g.n + ")");
      C.A("print(fib(", tx("Ana program fib(" + g.n + ") çağrısını yapar.", "The main program calls fib(" + g.n + ")."));
      function f(n) {
        C.gir("fib(" + n + ")", "n = " + n, [["n", String(n)]]);
        var tekrar = bilinen[n] ? tx(" fib(" + n + ") daha önce de hesaplanmıştı; aynı iş yeniden yapılıyor.", " fib(" + n + ") was computed before; the same work is being repeated.") : "";
        if (n <= 1) {
          C.A("if n <= 1", tx("Yeni çerçeve: n = " + n + ". n <= 1 koşulu doğru: taban durum.", "New frame: n = " + n + ". n <= 1 is true: base case.") + tekrar);
          C.ust().d = donus(n);
          C.A("return n", tx("fib(" + n + ") " + n + " döndürür", "fib(" + n + ") returns " + n) + POP());
          bilinen[n] = true;
          C.cik();
          return n;
        }
        C.A("if n <= 1", tx("Yeni çerçeve: n = " + n + ". n <= 1 koşulu yanlış: özyinelemeli adım.", "New frame: n = " + n + ". n <= 1 is false: recursive step.") + tekrar);
        C.ust().d = bekl("fib(" + (n - 1) + ")");
        C.A("return fib(n - 1) + fib(n - 2)", tx("Önce fib(" + (n - 1) + ") çağrılır; fib(" + (n - 2) + ") ondan sonra hesaplanacak.",
          "fib(" + (n - 1) + ") is called first; fib(" + (n - 2) + ") will be computed after it."));
        var x = f(n - 1);
        C.ust().d = bekl("fib(" + (n - 2) + ")");
        C.ust().v = [["n", String(n)], ["fib(n - 1)", String(x)]];
        C.A("return fib(n - 1) + fib(n - 2)", tx("fib(" + (n - 1) + ") = " + x + " döndü; şimdi fib(" + (n - 2) + ") çağrılır.",
          "fib(" + (n - 1) + ") returned " + x + "; now fib(" + (n - 2) + ") is called."));
        var y = f(n - 2), v = x + y;
        C.ust().d = donus(v);
        C.ust().v = [["n", String(n)], ["fib(n - 1)", String(x)], ["fib(n - 2)", String(y)]];
        C.A("return fib(n - 1) + fib(n - 2)", tx("fib(" + (n - 2) + ") = " + y + " döndü; " + x + " + " + y + " = " + v + " döndürülür.",
          "fib(" + (n - 2) + ") returned " + y + "; " + x + " + " + y + " = " + v + " is returned."));
        bilinen[n] = true;
        C.cik();
        return v;
      }
      var r = f(g.n);
      C.ust().d = "";
      Z.cikti = r + "\n";
      C.A("print(fib(", tx("print, sonucu yazar: " + r + ". Toplam " + cagriSay(C.cagri) + "." + (g.n >= 3 ? " Aynı değerler tekrar tekrar hesaplandığı için çağrı sayısı üstel büyür." : ""),
        "print writes the result: " + r + ". " + cagriSay(C.cagri) + " in all." + (g.n >= 3 ? " Because the same values are computed again and again, the number of calls grows exponentially." : "")));
    }
  };
  MODELLER.hizliUs = {
    etiket: ["Girdi (x, n)", "Input (x, n)"],
    en: { hizli_us: "fast_power" },
    coz: function (t) {
      var p = sayilar(t, 2, 2, -99, 999);
      if (p[1] < 0 || p[1] > 99) hata(tx("Üs n 0 ile 99 arasında olmalı.", "The exponent n must be between 0 and 99."));
      if (String(BigInt(Math.abs(p[0])) ** BigInt(p[1])).length > 30) hata(tx("Sonuç ekrana sığmayacak kadar uzun; x ya da n küçültülmeli (sonuç en çok 30 basamaklı olabilir).",
        "The result is too long to show; use a smaller x or n (the result may have at most 30 digits)."));
      return { x: p[0], n: p[1] };
    },
    kod: function (s, g) { var F = tx("hizli_us", "fast_power"); return cagriDegistir(s, F, "\\([^)]*\\)", F + "(" + g.x + ", " + g.n + ")"); },
    calis: function (g, Z) {
      var C = new CagriIzi(Z), X = BigInt(g.x), F = tx("hizli_us", "fast_power");
      C.ust().d = bekl(F + "(" + g.x + ", " + g.n + ")");
      C.A("print(hizli_us(", tx("Ana program hizli_us(" + g.x + ", " + g.n + ") çağrısını yapar.", "The main program calls fast_power(" + g.x + ", " + g.n + ")."));
      function f(n) {
        var yari = Math.floor(n / 2), temel = [["x", String(g.x)], ["n", String(n)]];
        C.gir(F + "(" + g.x + ", " + n + ")", "x = " + g.x + ", n = " + n, temel);
        if (n === 0) {
          C.A("if n == 0", tx("Yeni çerçeve: n = 0. n == 0 koşulu doğru: taban durum.", "New frame: n = 0. n == 0 is true: base case."));
          C.ust().d = donus(1);
          C.A("return 1", tx("x⁰ = 1 döndürülür", "x⁰ = 1 is returned") + POP());
          C.cik();
          return 1n;
        }
        C.A("if n == 0", tx("Yeni çerçeve: n = " + n + ". n == 0 koşulu yanlış: özyinelemeli adım.", "New frame: n = " + n + ". n == 0 is false: recursive step."));
        C.ust().d = bekl(F + "(" + g.x + ", " + yari + ")");
        C.A("y = hizli_us(x, n // 2)", tx("n // 2 = " + n + " // 2 = " + yari + ": y için hizli_us(" + g.x + ", " + yari + ") çağrılır; üs her çağrıda yarıya iner.",
          "n // 2 = " + n + " // 2 = " + yari + ": to get y, fast_power(" + g.x + ", " + yari + ") is called; the exponent halves with every call."));
        var y = f(yari), v;
        C.ust().v = temel.concat([["y", String(y)]]);
        C.ust().d = "y = " + y;
        C.A("y = hizli_us(x, n // 2)", tx("hizli_us(" + g.x + ", " + yari + ") döndü: y = " + y + ".", "fast_power(" + g.x + ", " + yari + ") returned: y = " + y + "."));
        if (n % 2 === 0) {
          C.A("if n % 2 == 0", tx("n % 2 = 0: n = " + n + " çift, koşul doğru.", "n % 2 = 0: n = " + n + " is even, so the condition is true."));
          v = y * y;
          C.ust().d = donus(v);
          C.A("return y * y", "y * y = " + y + " * " + y + " = " + v + tx(" döndürülür.", " is returned."));
        } else {
          C.A("if n % 2 == 0", tx("n % 2 = 1: n = " + n + " tek, koşul yanlış.", "n % 2 = 1: n = " + n + " is odd, so the condition is false."));
          v = X * y * y;
          C.ust().d = donus(v);
          C.A("return x * y * y", "x * y * y = " + g.x + " * " + y + " * " + y + " = " + v + tx(" döndürülür.", " is returned."));
        }
        C.cik();
        return v;
      }
      var r = f(g.n), buyuk = BigInt.asIntN(64, r) !== r;
      C.ust().d = "";
      Z.cikti = r + "\n";
      C.A("print(hizli_us(", tx("print, sonucu yazar: " + r + ". " + cagriSay(C.cagri) + ": O(log n)." +
        (buyuk ? " Bu sayı 64 bite sığmaz; Python'da int taşmaz, gerektiği kadar büyür." : ""),
        "print writes the result: " + r + ". " + cagriSay(C.cagri) + ": O(log n)." +
        (buyuk ? " This number does not fit in 64 bits; a Python int never overflows, it grows as needed." : "")));
    }
  };
  MODELLER.ikiliAra = {
    etiket: ["Girdi (sıralı sayılar | aranan)", "Input (sorted numbers | target)"],
    en: { ikili_ara: "binary_search" },
    coz: aramaGirdisi,
    kod: function (s, g) {
      var F = tx("ikili_ara", "binary_search");
      s = yerlestir(s, "a = [", function (x) { return koseli(x, g.a); });
      return cagriDegistir(s, F, "\\(a, [^)]*\\)", F + "(a, " + g.hedef + ", 0, " + (g.a.length - 1) + ")");
    },
    calis: function (g, Z) {
      var a = g.a, x = g.hedef, C = new CagriIzi(Z), lo = null, hi = null, mid = null, son = null, F = tx("ikili_ara", "binary_search");
      function dz() {
        var c = {};
        for (var i = 0; i < a.length; i++) if (lo != null && (i < lo || i > hi)) c[i] = "is-off";
        if (mid != null) c[mid] = son || "is-cmp";
        return [sira("a", a, { lo: lo, hi: hi, mid: mid }, c)];
      }
      C.A("a = [", tx("a listesi oluşturulur: " + liste(a) + "." + (g.siralandi ? " Girdi sıralı olmadığından liste sıralanarak kullanılır." : ""),
        "The list a is created: " + liste(a) + "." + (g.siralandi ? " The input was not sorted, so it is sorted first." : "")), dz());
      C.ust().d = bekl(F + "(a, " + x + ", 0, " + (a.length - 1) + ")");
      C.A("print(ikili_ara(", tx("Ana program " + x + " değerini arar: ikili_ara(a, " + x + ", 0, " + (a.length - 1) + ") çağrılır.",
        "The main program searches for " + x + ": binary_search(a, " + x + ", 0, " + (a.length - 1) + ") is called."), dz());
      function f(l, h) {
        lo = l; hi = h; mid = null; son = null;
        var temel = [["x", String(x)], ["lo", String(l)], ["hi", String(h)]];
        C.gir(F + "(lo = " + l + ", hi = " + h + ")", "lo = " + l + ", hi = " + h, temel);
        if (l > h) {
          C.A("if lo > hi", tx("Yeni çerçeve: lo = " + l + " > hi = " + h + ": aralık boş, taban durum.", "New frame: lo = " + l + " > hi = " + h + ": the range is empty, base case."), dz());
          C.ust().d = donus(-1);
          C.A("return -1", tx(x + " listede yok: −1 döndürülür", x + " is not in the list: −1 is returned") + POP(), dz());
          C.cik();
          return -1;
        }
        C.A("if lo > hi", tx("Yeni çerçeve: lo = " + l + " ≤ hi = " + h + "; koşul yanlış, aralıkta " + (h - l + 1) + " öğe var.",
          "New frame: lo = " + l + " ≤ hi = " + h + "; the condition is false, " + pl(h - l + 1, "item") + " in the range."), dz());
        var m = Math.floor((l + h) / 2);
        mid = m;
        C.ust().v = temel.concat([["mid", String(m)]]);
        C.A("mid = (lo + hi) // 2", "mid = (" + l + " + " + h + ") // 2 = " + m + "; a[" + m + "] = " + a[m] + ".", dz());
        if (a[m] === x) {
          C.A("if a[mid] == x", tx("a[" + m + "] = " + a[m] + " = x: koşul doğru, taban durum.", "a[" + m + "] = " + a[m] + " = x: the condition is true, base case."), dz());
          son = "is-done";
          C.ust().d = donus(m);
          C.A("return mid", tx("Bulundu: " + m + " döndürülür", "Found: " + m + " is returned") + POP(), dz());
          C.cik();
          return m;
        }
        C.A("if a[mid] == x", tx("a[" + m + "] = " + a[m] + " ≠ " + x + ": koşul yanlış.", "a[" + m + "] = " + a[m] + " ≠ " + x + ": the condition is false."), dz());
        var sol = x < a[m], l2 = sol ? l : m + 1, h2 = sol ? m - 1 : h;
        C.A("if x < a[mid]", sol ? tx(x + " < a[" + m + "] = " + a[m] + ": koşul doğru, sol yarıda aranacak.", x + " < a[" + m + "] = " + a[m] + ": the condition is true, so we search the left half.") :
          tx(x + " > a[" + m + "] = " + a[m] + ": koşul yanlış, sağ yarıda aranacak.", x + " > a[" + m + "] = " + a[m] + ": the condition is false, so we search the right half."), dz());
        var key = sol ? "return ikili_ara(a, x, lo, mid - 1)" : "return ikili_ara(a, x, mid + 1, hi)", cag = F + "(a, " + x + ", " + l2 + ", " + h2 + ")";
        C.ust().d = bekl(cag);
        C.A(key, cag + tx(" çağrılır; bu çerçeve dönüşü bekler.", " is called; this frame waits for it to return."), dz());
        var r = f(l2, h2);
        lo = l; hi = h; mid = m; son = null;
        C.ust().d = donus(r);
        C.A(key, tx("Alt çağrı " + trEksi(r) + " döndürdü; bu çerçeve de aynı değeri döndürür.", "The recursive call returned " + trEksi(r) + "; this frame returns the same value."), dz());
        C.cik();
        return r;
      }
      var r = f(0, a.length - 1);
      lo = hi = mid = null;
      C.ust().d = "";
      Z.cikti = r + "\n";
      C.A("print(ikili_ara(", r >= 0 ? tx("print, sonucu yazar: " + r + ". " + x + " değeri a[" + r + "] konumunda.", "print writes the result: " + r + ". " + x + " is at a[" + r + "].") :
        tx("print, sonucu yazar: −1. " + x + " listede yok.", "print writes the result: −1. " + x + " is not in the list."), dz());
    }
  };

  /* ---------- Bölüm 7: parantez kontrolü ve postfix değerlendirme ---------- */
  function yiginSatiri(y, yc) { return sira(tx("yigin", "stack"), y, y.length ? { [tx("tepe", "top")]: y.length - 1 } : null, yc, { bos: BOS(), yigin: true }); }
  function yiginBoy() { return tx("len(yigin)", "len(stack)"); }
  MODELLER.parantez = {
    etiket: ["Girdi (yalnız ( ) [ ] { } karakterleri)", "Input (only the characters ( ) [ ] { })"],
    en: { gecerli_mi: "is_balanced", yigin: "stack", acik: "opener", eslesir: "matches", a: "o" },
    coz: function (t) {
      var s = String(t).replace(/\s+/g, "");
      if (!s.length || s.length > 12) hata(tx("Girdi 1 ile 12 arasında parantez karakteri içermeli.", "The input must contain 1 to 12 bracket characters."));
      if (!/^[()[\]{}]+$/.test(s)) hata(tx("Girdide yalnız ( ) [ ] { } karakterleri olmalı.", "The input may contain only the characters ( ) [ ] { }."));
      return { s: s };
    },
    calis: function (g, Z) {
      var s = g.s.split(""), y = null, c = null, acik = null, pos = null, ic = false;
      Z.ciktiAd = DD();
      function A(k, msg, ys) {
        var cs = {}, rows;
        for (var i = 0; i < s.length; i++) if (pos != null && i < pos) cs[i] = "is-off";
        if (pos != null && pos < s.length) cs[pos] = "is-cmp";
        rows = [sira("s", s, { c: pos != null && pos < s.length ? pos : null }, cs)];
        if (y) rows.push(yiginSatiri(y, ys ? sin(y.length - 1, "is-set") : null));
        Z.kaydet(k, msg, ic ? vlist({ [tx("a", "o")]: pyStr(acik), c: pyStr(c) }) :
          vlist({ c: c == null ? null : pyStr(c), [tx("acik", "opener")]: acik == null ? null : pyStr(acik), [yiginBoy()]: y ? y.length : null }), { satir: rows });
      }
      A("def gecerli_mi", tx("gecerli_mi(\"" + g.s + "\") çağrılır: " + s.length + " karakter soldan sağa taranacak.",
        "is_balanced(\"" + g.s + "\") is called: " + pl(s.length, "character") + " will be scanned left to right."));
      y = [];
      A("yigin = []", tx("Açılış parantezlerini tutacak boş bir liste oluşturulur; liste yığın olarak kullanılacak.", "An empty list is created to hold the opening brackets; the list will be used as a stack."));
      for (pos = 0; pos < s.length; pos++) {
        c = s[pos];
        A("for c in s", tx("c, s dizgisinin " + (pos ? "sıradaki" : "ilk") + " karakterini alır: c = " + pyStr(c) + ".", "c takes the " + (pos ? "next" : "first") + " character of s: c = " + pyStr(c) + "."));
        if (c === "(" || c === "[" || c === "{") {
          A("if c in", tx("c = " + pyStr(c) + " bir açılış parantezi: koşul doğru.", "c = " + pyStr(c) + " is an opening bracket: the condition is true."));
          y.push(c);
          A("yigin.append(c)", tx("append, " + pyStr(c) + " karakterini listenin sonuna, yani yığının tepesine ekler; len(yigin) = " + y.length + ".",
            "append adds " + pyStr(c) + " to the end of the list, which is the top of the stack; len(stack) = " + y.length + "."), true);
          continue;
        }
        A("if c in", tx("c = " + pyStr(c) + " bir kapanış parantezi: koşul yanlış, else dalına geçilir.", "c = " + pyStr(c) + " is a closing bracket: the condition is false, we take the else branch."));
        if (!y.length) {
          A("if not yigin", tx("yigin boş bir liste; boş liste yanlış sayılır, not yigin doğrudur.", "stack is an empty list; an empty list counts as false, so not stack is true."));
          Z.cikti = "False";
          A(["return False", 1], tx(pyStr(c) + " kapanışının eşleşeceği bir açılış yok; False döndürülür.", "There is no opener to match " + pyStr(c) + "; False is returned."));
          return;
        }
        A("if not yigin", tx("yigin boş değil (len(yigin) = " + y.length + "): not yigin yanlış.", "stack is not empty (len(stack) = " + y.length + "): not stack is false."));
        acik = y.pop();
        A("acik = yigin.pop()", tx("pop() listenin son öğesini çıkarır: acik = " + pyStr(acik) + "; yığında " + y.length + " öğe kaldı.",
          "pop() removes the last item of the list: opener = " + pyStr(acik) + "; " + pl(y.length, "item") + " left on the stack."));
        var es = { "(": ")", "[": "]", "{": "}" }[acik] === c, E = tx("eslesir", "matches") + "(" + pyStr(acik) + ", " + pyStr(c) + ")";
        A("if not eslesir(acik, c)", E + tx(" çağrılır.", " is called."));
        ic = true;
        A("return a + c in", tx("a + c = '" + acik + c + "' üç çiftten biri " + (es ? "; True" : "değil; False") + " döndürülür.",
          "o + c = '" + acik + c + "' is " + (es ? "" : "not ") + "one of the three pairs; " + pyBool(es) + " is returned.").replace(" ;", ";"));
        ic = false;
        if (!es) {
          A("if not eslesir(acik, c)", E + tx(" False döndürdü: not False doğrudur.", " returned False: not False is true."));
          Z.cikti = "False";
          A(["return False", 2], tx(pyStr(acik) + " açılışı " + pyStr(c) + " ile kapanamaz; gecerli_mi False döndürür.", pyStr(acik) + " cannot be closed by " + pyStr(c) + "; is_balanced returns False."));
          return;
        }
        A("if not eslesir(acik, c)", E + tx(" True döndürdü: koşul yanlış, sıradaki karaktere geçilir.", " returned True: the condition is false, so we move on to the next character."));
      }
      pos = s.length;
      A("for c in s", tx("s dizgisinde karakter kalmadı: döngü biter.", "There are no characters left in s: the loop ends."));
      Z.cikti = pyBool(!y.length);
      A("return not yigin", y.length ? tx("Yığında " + y.length + " kapanmamış açılış var; not yigin = False döndürülür.", "The stack still holds " + pl(y.length, "unclosed opener") + "; not stack = False is returned.") :
        tx("Yığın boş: bütün parantezler eşleşti; not yigin = True döndürülür.", "The stack is empty: every bracket was matched; not stack = True is returned."));
    }
  };
  MODELLER.postfix = {
    etiket: ["Girdi (tek haneli sayılar ve + - * / işleçleri)", "Input (single digits and the operators + - * /)"],
    en: { postfix_degerlendir: "evaluate_postfix", ifade: "expr", yigin: "stack", hesapla: "apply", sol: "left", sag: "right" },
    coz: function (t) {
      var s = String(t).replace(/\s+/g, "");
      if (!s.length || s.length > 12) hata(tx("İfade 1 ile 12 arasında karakter içermeli (boşluklar atılır).", "The expression must contain 1 to 12 characters (spaces are ignored)."));
      if (!/^[0-9+\-*/]+$/.test(s)) hata(tx("İfadede yalnız 0–9 rakamları ve + - * / işleçleri olmalı.", "The expression may contain only the digits 0–9 and the operators + - * /."));
      return { s: s };
    },
    calis: function (g, Z) {
      var s = g.s.split(""), y = null, c = null, sag = null, sol = null, pos = null, ic = false, H = tx("hesapla", "apply");
      Z.ciktiAd = DD();
      function A(k, msg, ys, ek) {
        var cs = {}, rows;
        for (var i = 0; i < s.length; i++) if (pos != null && i < pos) cs[i] = "is-off";
        if (pos != null && pos < s.length) cs[pos] = "is-cmp";
        rows = [sira(tx("ifade", "expr"), s, { c: pos != null && pos < s.length ? pos : null }, cs)];
        if (y) rows.push(yiginSatiri(y, ys ? sin(y.length - 1, "is-set") : null));
        Z.kaydet(k, msg, ic ? vlist({ [tx("sol", "left")]: sol, op: pyStr(c), [tx("sag", "right")]: sag }) :
          vlist({ c: c == null ? null : pyStr(c), [tx("sag", "right")]: sag, [tx("sol", "left")]: sol, [yiginBoy()]: y ? y.length : null }), { satir: rows }, ek);
      }
      function hataAdimi(k, msg, ad) { Z.cikti = ad; A(k, msg, false, { hata: true }); }
      A("def postfix_degerlendir", tx("postfix_degerlendir(\"" + g.s + "\") çağrılır; ifade soldan sağa bir kez taranacak.",
        "evaluate_postfix(\"" + g.s + "\") is called; the expression will be scanned once, left to right."));
      y = [];
      A("yigin = []", tx("İşlenenleri tutacak boş bir liste oluşturulur; liste yığın olarak kullanılacak.", "An empty list is created to hold the operands; the list will be used as a stack."));
      for (pos = 0; pos < s.length; pos++) {
        c = s[pos];
        A("for c in ifade", tx("c, ifadenin " + (pos ? "sıradaki" : "ilk") + " karakterini alır: c = " + pyStr(c) + ".", "c takes the " + (pos ? "next" : "first") + " character of expr: c = " + pyStr(c) + "."));
        if (/\d/.test(c)) {
          A("if c.isdigit()", tx("c = " + pyStr(c) + " bir rakam: isdigit() True verir.", "c = " + pyStr(c) + " is a digit: isdigit() gives True."));
          y.push(c.charCodeAt(0) - 48);
          A("yigin.append(int(c))", tx("int(" + pyStr(c) + ") = " + c + " yığının tepesine eklenir; len(yigin) = " + y.length + ".",
            "int(" + pyStr(c) + ") = " + c + " is pushed onto the stack; len(stack) = " + y.length + "."), true);
          continue;
        }
        A("if c.isdigit()", tx("c = " + pyStr(c) + " bir işleç: koşul yanlış, else dalında iki işlenen yığından alınacak.", "c = " + pyStr(c) + " is an operator: the condition is false; the else branch pops two operands from the stack."));
        if (!y.length) {
          hataAdimi("sag = yigin.pop()", tx("Yığın boş: pop() IndexError hatası verir (pop from empty list). İşleç için işlenen yok; ifade geçersiz.",
            "The stack is empty: pop() raises IndexError (pop from empty list). The operator has no operands; the expression is invalid."), "IndexError");
          return;
        }
        sag = y.pop();
        A("sag = yigin.pop()", tx("sag = pop() = " + sag + " (sağ işlenen önce çıkar).", "right = pop() = " + sag + " (the right operand comes off first)."));
        if (!y.length) {
          hataAdimi("sol = yigin.pop()", tx("Yığın boş: ikinci pop() IndexError hatası verir (pop from empty list). " + pyStr(c) + " için tek işlenen var; ifade geçersiz.",
            "The stack is empty: the second pop() raises IndexError (pop from empty list). " + pyStr(c) + " has only one operand; the expression is invalid."), "IndexError");
          return;
        }
        sol = y.pop();
        A("sol = yigin.pop()", tx("sol = pop() = " + sol + " (sol işlenen ikinci çıkar).", "left = pop() = " + sol + " (the left operand comes off second)."));
        var cag = H + "(" + sol + ", " + pyStr(c) + ", " + sag + ")";
        A("yigin.append(hesapla", cag + tx(" çağrılır; sonucu yığına eklenecek.", " is called; its result will go onto the stack."));
        ic = true;
        var sirayla = ["+", "-", "*"];
        for (var q = 0; q < 3; q++) {
          A("if op == \"" + sirayla[q] + "\"", c === sirayla[q] ? tx("op = " + pyStr(c) + ": koşul doğru.", "op = " + pyStr(c) + ": the condition is true.") :
            tx("op = " + pyStr(c) + ", " + pyStr(sirayla[q]) + " değil: koşul yanlış.", "op = " + pyStr(c) + ", not " + pyStr(sirayla[q]) + ": the condition is false."));
          if (c === sirayla[q]) break;
        }
        if (c === "/" && sag === 0) {
          hataAdimi("return sol // sag", tx(sol + " // 0: sıfıra bölme; Python ZeroDivisionError hatası verir.", sol + " // 0: division by zero; Python raises ZeroDivisionError."), "ZeroDivisionError");
          return;
        }
        var v = (c === "+" ? sol + sag : c === "-" ? sol - sag : c === "*" ? sol * sag : Math.floor(sol / sag)) || 0;
        var tam = c === "/" && sol % sag === 0;
        A(c === "/" ? "return sol // sag" : "return sol " + c + " sag", sol + " " + (c === "/" ? "//" : c) + " " + sag + " = " + v + tx(" döndürülür", " is returned") +
          (c !== "/" || tam ? "." : v < 0 ? tx(" (// aşağı yuvarlar).", " (// rounds down).") : tx(" (// kesirli kısmı atar).", " (// drops the fraction).")));
        ic = false;
        y.push(v);
        A("yigin.append(hesapla", tx("Sonuç " + v + " yığına eklenir; len(yigin) = " + y.length + ".", "The result " + v + " is pushed back onto the stack; len(stack) = " + y.length + "."), true);
      }
      pos = s.length;
      A("for c in ifade", tx("İfadede karakter kalmadı: döngü biter.", "There are no characters left in expr: the loop ends."));
      if (!y.length) {
        hataAdimi("return yigin.pop()", tx("Yığın boş; pop() IndexError hatası verir (pop from empty list).", "The stack is empty; pop() raises IndexError (pop from empty list)."), "IndexError");
        return;
      }
      var r = y.pop();
      Z.cikti = String(r);
      A("return yigin.pop()", tx("Yığının tepesindeki " + r + " çıkarılıp döndürülür." + (y.length ? " Yığında " + y.length + " değer daha kaldı: işleç eksik, ifade aslında kusurlu." : ""),
        "The top value " + r + " is popped and returned." + (y.length ? " " + (y.length === 1 ? "1 more value remains" : y.length + " more values remain") +
        " on the stack: an operator is missing, so the expression is actually malformed." : "")));
    }
  };

  /* ---------- Bölüm 9: yığın ve kuyrukla ağaç gezinmeleri ---------- */
  function agacGirdisi(t) {
    var p = String(t).split(/[,;\s]+/).filter(function (x) { return x !== ""; });
    if (!p.length || p.length > 15) hata(tx("Girdi en çok 15 öğe (4 düzey) içermeli.", "The input may contain at most 15 items (4 levels)."));
    if (p[0] === "-") hata(tx("Kök boş olamaz: ilk öğe bir değer olmalı.", "The root cannot be empty: the first item must be a value."));
    var dugum = p.map(function (x, i) {
      if (x === "-") return null;
      if (!/^[A-Za-z0-9ÇĞİÖŞÜçğıöşü]{1,3}$/.test(x)) hata(tx("“" + x + "” uygun değil; değerler en çok 3 harf ya da rakam, boş yer için - olmalı.",
        "“" + x + "” is not valid; a value is at most 3 letters or digits, and - marks an empty slot."));
      return { i: i, v: x };
    });
    dugum.forEach(function (d, i) {
      if (!d || i === 0) return;
      if (!dugum[(i - 1) >> 1]) hata(tx((i + 1) + ". öğe (" + d.v + ") boş bir konumun çocuğu; ebeveyni olmayan düğüm olamaz.",
        "Item " + (i + 1) + " (" + d.v + ") is the child of an empty slot; a node cannot exist without a parent."));
    });
    dugum.forEach(function (d) {
      if (!d) return;
      d.sol = dugum[2 * d.i + 1] || null;
      d.sag = dugum[2 * d.i + 2] || null;
    });
    return { dugum: dugum, kok: dugum[0] };
  }
  /* kap: bekleyen düğümler; kuyrukMu ise ön uç 0. indiste, değilse yığının tepesi son indiste */
  function agacG(g, isaretler, ziyaret, kap0, kuyrukMu) {
    var c = {}, kap = kap0 || [];
    for (var k in ziyaret) c[k] = "is-done";
    kap.forEach(function (d) { c[d.i] = (c[d.i] ? c[d.i] + " " : "") + "is-in"; });
    for (var a in isaretler) if (isaretler[a]) c[isaretler[a].i] = (c[isaretler[a].i] ? c[isaretler[a].i] + " " : "") + "is-cur";
    var etiket = {};
    for (var b in isaretler) if (isaretler[b]) etiket[isaretler[b].i] = etiket[isaretler[b].i] ? etiket[isaretler[b].i] + "," + b : b;
    var dl = g.dugum.map(function (d) { return d ? { i: d.i, v: d.v } : null; }).filter(Boolean);
    var vals = kap.map(function (d) { return d.v; });
    var isr = {};
    if (vals.length) isr[kuyrukMu ? tx("ön", "front") : tx("tepe", "top")] = kuyrukMu ? 0 : vals.length - 1;
    return { agac: { d: dl, c: c, e: etiket }, satir: !kap0 ? [] : [sira(kuyrukMu ? tx("kuyruk", "queue") : tx("yigin", "stack"), vals, isr, null, { bos: BOS(), yigin: !kuyrukMu })] };
  }
  function ad(d) { return d ? d.v : "None"; }
  var ETK_AGAC = ["Girdi (düzey sırasıyla değerler, boş yer için -)", "Input (values in level order, - for an empty slot)"];
  var EN_AGAC = { kok: "root", yigin: "stack", kuyruk: "queue", gecici: "temp", simdiki: "current", veri: "data", sol: "left", sag: "right",
    kok_basta_yigin: "preorder_iterative", kok_ortada_yigin: "inorder_iterative", kok_sonda_yigin: "postorder_iterative", seviye_sirasi: "level_order" };
  function dugumSay(n) { return tx(n + " düğüm", pl(n, "node")); }
  function kokVar(A) { A("if kok is None", tx("kok None değil: koşul yanlış, işlev devam eder.", "root is not None: the condition is false, so the function goes on.")); }
  MODELLER.kokBastaYigin = {
    etiket: ETK_AGAC, en: EN_AGAC, coz: agacGirdisi,
    calis: function (g, Z) {
      var y = null, gec = null, zz = {}, G = tx("gecici", "temp");
      function A(k, msg) { Z.kaydet(k, msg, vlist({ [G]: gec ? gec.v : null, [yiginBoy()]: y ? y.length : null }), agacG(g, { [G]: gec }, zz, y, false)); }
      A("def kok_basta_yigin", tx("kok_basta_yigin, kökü " + g.kok.v + " olan ağaçla çağrılır.", "preorder_iterative is called with the tree whose root is " + g.kok.v + "."));
      kokVar(A);
      y = [];
      A("yigin = []", tx("Bekleyen düğümler için boş bir liste oluşturulur; liste yığın olarak kullanılacak.", "An empty list is created for the pending nodes; the list will be used as a stack."));
      y.push(g.kok);
      A("yigin.append(kok)", tx("Kök " + g.kok.v + " yığına eklenir.", "The root " + g.kok.v + " is pushed onto the stack."));
      for (;;) {
        if (!y.length) { A("while yigin", tx("yigin boş, boş liste yanlış sayılır: gezinme bitti. Kök önde sıra: ", "stack is empty, and an empty list counts as false: the traversal is over. Preorder: ") + Z.cikti.trim() + "."); return; }
        A("while yigin", tx("Yığında " + y.length + " düğüm var: döngü sürer.", "The stack holds " + dugumSay(y.length) + ": the loop continues."));
        gec = y.pop();
        A("gecici = yigin.pop()", tx("pop() son ekleneni çıkarır: gecici = " + gec.v + "; yığında " + y.length + " düğüm kaldı.", "pop() removes the last item added: temp = " + gec.v + "; " + dugumSay(y.length) + " left on the stack."));
        zz[gec.i] = 1; Z.cikti += gec.v + " ";
        A("print(gecici.veri", gec.v + tx(" yazılır: düğüm, çocuklarından önce ziyaret edilir.", " is printed: a node is visited before its children."));
        A("if gecici.sag is not None", gec.v + (gec.sag ? tx(" düğümünün sağ çocuğu var: ", " has a right child: ") + gec.sag.v + "." : tx(" düğümünün sağ çocuğu yok (None).", " has no right child (None).")));
        if (gec.sag) {
          y.push(gec.sag);
          A("yigin.append(gecici.sag)", tx("Sağ çocuk " + gec.sag.v + " yığına eklenir; sol çocuk üstte kalsın diye önce sağ eklenir.",
            "The right child " + gec.sag.v + " is pushed; right goes first so that left ends up on top."));
        }
        A("if gecici.sol is not None", gec.v + (gec.sol ? tx(" düğümünün sol çocuğu var: ", " has a left child: ") + gec.sol.v + "." : tx(" düğümünün sol çocuğu yok (None).", " has no left child (None).")));
        if (gec.sol) {
          y.push(gec.sol);
          A("yigin.append(gecici.sol)", tx("Sol çocuk " + gec.sol.v + " yığına eklenir; tepede olduğu için sıradaki ziyaret odur.", "The left child " + gec.sol.v + " is pushed; it is on top, so it will be visited next."));
        }
      }
    }
  };
  MODELLER.kokOrtadaYigin = {
    etiket: ETK_AGAC, en: EN_AGAC, coz: agacGirdisi,
    calis: function (g, Z) {
      var y = null, gec = null, gecVar = false, zz = {}, G = tx("gecici", "temp");
      function A(k, msg) { Z.kaydet(k, msg, vlist({ [G]: gecVar ? ad(gec) : null, [yiginBoy()]: y ? y.length : null }), agacG(g, { [G]: gec }, zz, y, false)); }
      A("def kok_ortada_yigin", tx("kok_ortada_yigin, kökü " + g.kok.v + " olan ağaçla çağrılır.", "inorder_iterative is called with the tree whose root is " + g.kok.v + "."));
      kokVar(A);
      y = [];
      A("yigin = []", tx("Boş bir liste oluşturulur; liste yığın olarak kullanılacak.", "An empty list is created; it will be used as a stack."));
      gec = g.kok; gecVar = true;
      A("gecici = kok", tx("gecici = kok = " + gec.v + "; önce en soldaki düğüme inilecek.", "temp = root = " + gec.v + "; first we walk down to the leftmost node."));
      for (;;) {
        if (!y.length && !gec) {
          A("while yigin or gecici is not None", tx("Yığın boş ve gecici None: gezinme bitti. Kök ortada sıra: ", "The stack is empty and temp is None: the traversal is over. Inorder: ") + Z.cikti.trim() + ".");
          return;
        }
        A("while yigin or gecici is not None", y.length ? tx("Yığında " + y.length + " düğüm var: döngü sürer.", "The stack holds " + dugumSay(y.length) + ": the loop continues.") :
          tx("Yığın boş ama gecici = " + gec.v + " None değil: döngü sürer.", "The stack is empty but temp = " + gec.v + " is not None: the loop continues."));
        if (gec) {
          A("if gecici is not None", tx("gecici = " + gec.v + ": koşul doğru, sola inilecek.", "temp = " + gec.v + ": the condition is true, so we walk left."));
          y.push(gec);
          A("yigin.append(gecici)", gec.v + tx(" yığına eklenir; sol alt ağacı bitince ziyaret edilecek.", " is pushed; it will be visited once its left subtree is done."));
          gec = gec.sol;
          A("gecici = gecici.sol", gec ? tx("gecici = sol çocuk = ", "temp = left child = ") + gec.v + "." : tx("Sol çocuk yok: gecici = None.", "No left child: temp = None."));
        } else {
          A("if gecici is not None", tx("gecici None: koşul yanlış, else dalına geçilir.", "temp is None: the condition is false, so we take the else branch."));
          gec = y.pop();
          A("gecici = yigin.pop()", tx("gecici = pop() = " + gec.v + "; sol alt ağacı tamamlandı.", "temp = pop() = " + gec.v + "; its left subtree is done."));
          zz[gec.i] = 1; Z.cikti += gec.v + " ";
          A("print(gecici.veri", gec.v + tx(" yazılır: sol alt ağacından sonra, sağ alt ağacından önce.", " is printed: after its left subtree, before its right one."));
          gec = gec.sag;
          A("gecici = gecici.sag", gec ? tx("gecici = sağ çocuk = " + gec.v + "; sağ alt ağaç aynı biçimde gezilecek.", "temp = right child = " + gec.v + "; the right subtree is traversed the same way.") :
            tx("Sağ çocuk yok: gecici = None.", "No right child: temp = None."));
        }
      }
    }
  };
  MODELLER.kokSondaYigin = {
    etiket: ETK_AGAC, en: EN_AGAC, coz: agacGirdisi,
    calis: function (g, Z) {
      var y = null, sim = null, gec = null, zz = {}, simVar = false, gecVar = false, S = tx("simdiki", "current"), G = tx("gecici", "temp");
      function A(k, msg) {
        Z.kaydet(k, msg, vlist({ [S]: simVar ? ad(sim) : null, [G]: gecVar ? ad(gec) : null, [yiginBoy()]: y ? y.length : null }), agacG(g, { [S]: sim, [G]: gec }, zz, y, false));
      }
      function yaz(kacinci) {
        gec = y.pop();
        A(["gecici = yigin.pop()", kacinci], tx("gecici = pop() = ", "temp = pop() = ") + gec.v + ".");
        zz[gec.i] = 1; Z.cikti += gec.v + " ";
        A(["print(gecici.veri", kacinci], gec.v + tx(" yazılır: iki alt ağacı da bitti.", " is printed: both of its subtrees are done."));
      }
      A("def kok_sonda_yigin", tx("kok_sonda_yigin, kökü " + g.kok.v + " olan ağaçla çağrılır.", "postorder_iterative is called with the tree whose root is " + g.kok.v + "."));
      sim = g.kok; simVar = true;
      A("simdiki = kok", tx("simdiki = kok = ", "current = root = ") + sim.v + ".");
      y = [];
      A("yigin = []", tx("Boş bir liste oluşturulur; liste yığın olarak kullanılacak.", "An empty list is created; it will be used as a stack."));
      for (;;) {
        if (!sim && !y.length) {
          A("while simdiki is not None or yigin", tx("simdiki None ve yığın boş: gezinme bitti. Kök sonda sıra: ", "current is None and the stack is empty: the traversal is over. Postorder: ") + Z.cikti.trim() + ".");
          return;
        }
        A("while simdiki is not None or yigin", sim ? tx("simdiki = " + sim.v + ", None değil: döngü sürer.", "current = " + sim.v + ", not None: the loop continues.") :
          tx("simdiki None ama yığında " + y.length + " düğüm var: döngü sürer.", "current is None but the stack holds " + dugumSay(y.length) + ": the loop continues."));
        if (sim) {
          A("if simdiki is not None", tx("simdiki = " + sim.v + ": koşul doğru, sola inilecek.", "current = " + sim.v + ": the condition is true, so we walk left."));
          y.push(sim);
          A("yigin.append(simdiki)", sim.v + tx(" yığına eklenir; iki alt ağacı bitince yazılacak.", " is pushed; it will be printed once both of its subtrees are done."));
          sim = sim.sol;
          A("simdiki = simdiki.sol", sim ? tx("simdiki = sol çocuk = ", "current = left child = ") + sim.v + "." : tx("Sol çocuk yok: simdiki = None.", "No left child: current = None."));
          continue;
        }
        A("if simdiki is not None", tx("simdiki None: koşul yanlış, else dalına geçilir.", "current is None: the condition is false, so we take the else branch."));
        var tepe = y[y.length - 1];
        gec = tepe.sag; gecVar = true;
        A("gecici = yigin[-1].sag", tx("yigin[-1] listenin son öğesi, yani tepedeki " + tepe.v + "; " + (gec ? "sağ çocuğu gecici = " + gec.v + "." : "sağ çocuğu yok, gecici = None."),
          "stack[-1] is the last item of the list, the node " + tepe.v + " on top; " + (gec ? "its right child is temp = " + gec.v + "." : "it has no right child, so temp = None.")));
        if (gec) {
          A("if gecici is None", tx("gecici None değil: sağ alt ağaç henüz gezilmedi, else dalına geçilir.", "temp is not None: the right subtree has not been traversed yet, so we take the else branch."));
          sim = gec;
          A("simdiki = gecici", tx("simdiki = " + sim.v + "; sağ alt ağaca inilecek.", "current = " + sim.v + "; we walk down into the right subtree."));
          continue;
        }
        A("if gecici is None", tx("gecici None: tepedeki düğümün iki alt ağacı da bitti.", "temp is None: both subtrees of the node on top are done."));
        yaz(1);
        for (;;) {
          var t = y[y.length - 1], devam = !!t && gec === t.sag;
          A("while yigin and gecici is yigin[-1].sag", !t ? tx("Yığın boş: iç döngü biter.", "The stack is empty: the inner loop ends.") :
            devam ? tx(gec.v + ", tepedeki " + t.v + " düğümünün sağ çocuğu: onun da iki alt ağacı bitti.", gec.v + " is the right child of " + t.v + ", the node on top: both subtrees of that node are done too.") :
              tx(gec.v + ", tepedeki " + t.v + " düğümünün sağ çocuğu değil: iç döngü biter.", gec.v + " is not the right child of " + t.v + ", the node on top: the inner loop ends."));
          if (!devam) break;
          yaz(2);
        }
      }
    }
  };
  MODELLER.seviyeSirasi = {
    etiket: ETK_AGAC, en: EN_AGAC, coz: agacGirdisi,
    calis: function (g, Z) {
      var q = null, gec = null, zz = {}, G = tx("gecici", "temp");
      function A(k, msg) { Z.kaydet(k, msg, vlist({ [G]: gec ? gec.v : null, [tx("len(kuyruk)", "len(queue)")]: q ? q.length : null }), agacG(g, { [G]: gec }, zz, q, true)); }
      A("def seviye_sirasi", tx("seviye_sirasi, kökü " + g.kok.v + " olan ağaçla çağrılır.", "level_order is called with the tree whose root is " + g.kok.v + "."));
      kokVar(A);
      q = [];
      A("kuyruk = deque()", tx("Boş bir deque oluşturulur; kuyruk olarak kullanılacak (ilk giren ilk çıkar).", "An empty deque is created; it will be used as a queue (first in, first out)."));
      q.push(g.kok);
      A("kuyruk.append(kok)", tx("Kök " + g.kok.v + " kuyruğun sonuna eklenir.", "The root " + g.kok.v + " is added at the back of the queue."));
      for (;;) {
        if (!q.length) { A("while kuyruk", tx("kuyruk boş, boş deque yanlış sayılır: gezinme bitti. Düzey sırası: ", "queue is empty, and an empty deque counts as false: the traversal is over. Level order: ") + Z.cikti.trim() + "."); return; }
        A("while kuyruk", tx("Kuyrukta " + q.length + " düğüm var: döngü sürer.", "The queue holds " + dugumSay(q.length) + ": the loop continues."));
        gec = q.shift();
        A("gecici = kuyruk.popleft()", tx("popleft() kuyruğun önündeki düğümü çıkarır: gecici = " + gec.v + ".", "popleft() removes the node at the front of the queue: temp = " + gec.v + "."));
        zz[gec.i] = 1; Z.cikti += gec.v + " ";
        A("print(gecici.veri", gec.v + tx(" yazılır.", " is printed."));
        A("if gecici.sol is not None", gec.v + (gec.sol ? tx(" düğümünün sol çocuğu var: ", " has a left child: ") + gec.sol.v + "." : tx(" düğümünün sol çocuğu yok (None).", " has no left child (None).")));
        if (gec.sol) { q.push(gec.sol); A("kuyruk.append(gecici.sol)", tx("Sol çocuk " + gec.sol.v + " kuyruğun sonuna eklenir.", "The left child " + gec.sol.v + " is added at the back of the queue.")); }
        A("if gecici.sag is not None", gec.v + (gec.sag ? tx(" düğümünün sağ çocuğu var: ", " has a right child: ") + gec.sag.v + "." : tx(" düğümünün sağ çocuğu yok (None).", " has no right child (None).")));
        if (gec.sag) {
          q.push(gec.sag);
          A("kuyruk.append(gecici.sag)", tx("Sağ çocuk " + gec.sag.v + " kuyruğun sonuna eklenir; düğümler kuyrukta düzey sırasıyla bekler.", "The right child " + gec.sag.v + " is added at the back of the queue; nodes wait in the queue in level order."));
        }
      }
    }
  };

  /* ---------- Bölüm 13: sıralı birleşim/kesişim, bit vektörü ---------- */
  MODELLER.birlesimKesisim = {
    etiket: ["Girdi (sıralı a | sıralı b)", "Input (sorted a | sorted b)"],
    en: { birlesim_kesisim: "union_intersection", bir: "uni", kes: "both" },
    coz: function (t) {
      var p = ikiParca(t, tx("sıralı a | sıralı b", "sorted a | sorted b")), not = false;
      function k(x) {
        var d = sayilar(x, 0, 8, -99, 999), s = d.slice().sort(function (u, v) { return u - v; }).filter(function (v, i, a) { return !i || v !== a[i - 1]; });
        if (s.join() !== d.join()) not = true;
        return s;
      }
      var a = k(p[0]), b = k(p[1]);
      if (!a.length && !b.length) hata(tx("Kümelerden en az biri boş olmamalı.", "At least one of the sets must be non-empty."));
      return { a: a, b: b, duzeltildi: not };
    },
    calis: function (g, Z) {
      var a = g.a, b = g.b, n = a.length, m = b.length, i = null, j = null, bir = null, kes = null, BI = tx("bir", "uni"), KE = tx("kes", "both");
      Z.ciktiAd = DD();
      /* ca, cb: karşılaştırılan indis; ek: yeni eklenen satır ("bir" ya da "kes") */
      function A(k, msg, ca, cb, ek) {
        var c1 = {}, c2 = {}, q;
        for (q = 0; q < n; q++) if (i != null && q < i) c1[q] = "is-off";
        for (q = 0; q < m; q++) if (j != null && q < j) c2[q] = "is-off";
        if (ca) c1[i] = "is-cmp";
        if (cb) c2[j] = "is-cmp";
        var s = [sira("a", a, { i: i }, c1, { bos: BOS() }), sira("b", b, { j: j }, c2, { bos: BOS() })];
        if (bir) s.push(sira(BI, bir, null, ek === "bir" ? sin(bir.length - 1, "is-set") : null, { bos: BOS() }), sira(KE, kes, null, ek === "kes" ? sin(kes.length - 1, "is-set") : null, { bos: BOS() }));
        Z.kaydet(k, msg, vlist({ i: i, j: j, "a[i]": i != null && i < n ? a[i] : null, "b[j]": j != null && j < m ? b[j] : null }), { satir: s });
      }
      A("def birlesim_kesisim", tx("a = " + liste(a) + " ve b = " + liste(b) + " sıralı listeleriyle çağrılır." +
        (g.duzeltildi ? " Girdi sıralı ve tekrarsız olmadığından kümeler sıralanıp tekrarlar atılarak kullanılır." : ""),
        "Called with the sorted lists a = " + liste(a) + " and b = " + liste(b) + "." +
        (g.duzeltildi ? " The input was not sorted and duplicate-free, so the sets are sorted and duplicates removed." : "")));
      bir = []; kes = [];
      A("bir, kes = [], []", tx("İki boş liste oluşturulur: bir listesi birleşimi, kes listesi kesişimi tutacak.", "Two empty lists are created: the list uni will hold the union, the list both will hold the intersection."));
      i = 0; j = 0;
      A("i, j = 0, 0", tx("İki imleç listelerin başında: i = 0, j = 0.", "Both cursors start at the front: i = 0, j = 0."));
      var ANA = "while i < len(a) and j < len(b)";
      while (i < n && j < m) {
        A(ANA, tx("İki listede de öğe var: döngü sürer; a[" + i + "] = " + a[i] + " ile b[" + j + "] = " + b[j] + " karşılaştırılacak.",
          "Both lists still have items: the loop continues; a[" + i + "] = " + a[i] + " will be compared with b[" + j + "] = " + b[j] + "."), true, true);
        var x = a[i], y = b[j];
        A("if a[i] < b[j]", x < y ? tx(x + " < " + y + " doğru: " + x + " yalnız a'da var.", x + " < " + y + " is true: " + x + " is only in a.") : tx(x + " < " + y + " yanlış.", x + " < " + y + " is false."), true, true);
        if (x < y) {
          bir.push(x);
          A(["bir.append(a[i])", 1], tx(x + " birleşime eklenir.", x + " goes into the union."), true, false, "bir");
          i++;
          A(["i += 1", 1], tx("a'daki imleç ilerler: i = " + i + ".", "The cursor in a advances: i = " + i + "."));
          continue;
        }
        A("elif a[i] > b[j]", x > y ? tx(x + " > " + y + " doğru: " + y + " yalnız b'de var.", x + " > " + y + " is true: " + y + " is only in b.") :
          tx(x + " > " + y + " de yanlış: iki değer eşit, else dalına geçilir.", x + " > " + y + " is false too: the two values are equal, so we take the else branch."), true, true);
        if (x > y) {
          bir.push(y);
          A(["bir.append(b[j])", 1], tx(y + " birleşime eklenir.", y + " goes into the union."), false, true, "bir");
          j++;
          A(["j += 1", 1], tx("b'deki imleç ilerler: j = " + j + ".", "The cursor in b advances: j = " + j + "."));
          continue;
        }
        bir.push(x);
        A(["bir.append(a[i])", 2], tx("Ortak öğe " + x + " birleşime bir kez eklenir.", "The common item " + x + " goes into the union once."), true, true, "bir");
        kes.push(x);
        A("kes.append(a[i])", tx(x + " kesişime de eklenir.", x + " goes into the intersection too."), true, true, "kes");
        i++;
        A(["i += 1", 2], tx("a'daki imleç ilerler: i = " + i + ".", "The cursor in a advances: i = " + i + "."));
        j++;
        A(["j += 1", 2], tx("b'deki imleç de ilerler: j = " + j + ".", "The cursor in b advances too: j = " + j + "."));
      }
      A(ANA, tx((i >= n ? "i = len(a) = " + n : "j = len(b) = " + m) + ": listelerden biri bitti, ana döngüden çıkılır. Artık ortak öğe olamaz; kesişim tamam.",
        (i >= n ? "i = len(a) = " + n : "j = len(b) = " + m) + ": one list is used up, so the main loop ends. No common items can follow; the intersection is complete."));
      while (i < n) {
        A(["while i < len(a)", 2], tx("i = " + i + " < len(a) = " + n + ": a listesinde öğe kaldı.", "i = " + i + " < len(a) = " + n + ": there are items left in a."), true);
        bir.push(a[i]);
        A(["bir.append(a[i])", 3], tx("Kalan " + a[i] + " doğrudan birleşime eklenir.", "The leftover " + a[i] + " goes straight into the union."), true, false, "bir");
        i++;
        A(["i += 1", 3], "i = " + i + ".");
      }
      A(["while i < len(a)", 2], tx("i = len(a) = " + n + ": a listesinde öğe kalmadı.", "i = len(a) = " + n + ": no items are left in a."));
      while (j < m) {
        A(["while j < len(b)", 1], tx("j = " + j + " < len(b) = " + m + ": b listesinde öğe kaldı.", "j = " + j + " < len(b) = " + m + ": there are items left in b."), false, true);
        bir.push(b[j]);
        A(["bir.append(b[j])", 2], tx("Kalan " + b[j] + " doğrudan birleşime eklenir.", "The leftover " + b[j] + " goes straight into the union."), false, true, "bir");
        j++;
        A(["j += 1", 3], "j = " + j + ".");
      }
      A(["while j < len(b)", 1], tx("j = len(b) = " + m + ": b listesinde öğe kalmadı.", "j = len(b) = " + m + ": no items are left in b."));
      Z.cikti = "(" + liste(bir) + ", " + liste(kes) + ")";
      A("return bir, kes", tx("İki liste bir demet (tuple) olarak döndürülür. Her turda en az bir imleç ilerlediği için en çok n + m tur döner: O(n + m).",
        "The two lists are returned as a tuple. Every round advances at least one cursor, so there are at most n + m rounds: O(n + m)."));
    }
  };
  function ikili(v) { var s = (v >>> 0).toString(2); while (s.length < 8) s = "0" + s; return s.slice(-8); }
  function bitler(v) { return ikili(v).split(""); }
  function kumeOf(v) { var r = []; for (var b = 0; b < 8; b++) if ((v >> b) & 1) r.push(b); return r.length ? "{" + r.join(", ") + "}" : "∅"; }
  MODELLER.bitVektor = {
    etiket: ["Girdi (A öğeleri | B öğeleri, 0–7)", "Input (items of A | items of B, 0–7)"],
    en: { bir: "uni", kes: "both", fark: "diff", var3: "has3" },
    coz: function (t) {
      var p = ikiParca(t, tx("A öğeleri | B öğeleri", "items of A | items of B"));
      return { A: sayilar(p[0], 1, 8, 0, 7), B: sayilar(p[1], 1, 8, 0, 7) };
    },
    kod: function (s, g) {
      var n = 0;
      return yerlestir(s, "for x in [", function (x) { n++; return koseli(x, n === 1 ? g.A : g.B); });
    },
    calis: function (g, Z) {
      var a = null, b = null, x = null, bir = null, kes = null, fark = null, var3 = null, BI = tx("bir", "uni"), KE = tx("kes", "both"), FA = tx("fark", "diff"), VA = tx("var3", "has3");
      Z.ciktiAd = tx("Sonuç", "Result");
      function goster(v) { return v == null ? null : v + " (" + ikili(v) + ")"; }
      function A(k, msg, deg) {
        var rows = [], bas = ["7", "6", "5", "4", "3", "2", "1", "0"];
        function r(ad, v) {
          if (v == null) return;
          var c = {};
          if (deg === ad) bitler(v).forEach(function (bit, q) { if (bit === "1") c[q] = "is-set"; });
          rows.push(sira(ad, bitler(v), null, c, { bas: rows.length ? null : bas }));
        }
        r("a", a); r("b", b); r(BI, bir); r(KE, kes); r(FA, fark);
        Z.kaydet(k, msg, vlist({ x: x, a: goster(a), b: goster(b), [VA]: var3 }), { satir: rows });
      }
      a = 0;
      A("a = 0", tx("a kümesi boş başlar: bütün bitler 0. k. bitin 1 olması, k sayısının kümede olduğunu gösterir.", "The set a starts empty: all bits are 0. Bit k = 1 means that k is in the set."));
      b = 0;
      A("b = 0", tx("b kümesi de boş başlar.", "The set b starts empty too."));
      function doldur(ad, L, kacinci) {
        L.forEach(function (v, q) {
          x = v;
          A(["for x in [", kacinci], tx("x, listenin " + (q ? "sıradaki" : "ilk") + " değerini alır: x = " + x + ".", "x takes the " + (q ? "next" : "first") + " value of the list: x = " + x + "."));
          var once = ad === "a" ? a : b, bit = 1 << x, sonra = once | bit;
          if (ad === "a") a = sonra; else b = sonra;
          A(ad + " |= 1 << x", "1 << " + x + " = " + bit + " (" + ikili(bit) + "); " + ad + " = " + once + " | " + bit + " = " + sonra + "." +
            (once === sonra ? tx(" Bit zaten 1'di; küme değişmez.", " The bit was already 1; the set does not change.") : ""), ad);
        });
        A(["for x in [", kacinci], tx("Listede değer kalmadı: döngü biter. " + ad + " = " + kumeOf(ad === "a" ? a : b) + ".", "There are no values left in the list: the loop ends. " + ad + " = " + kumeOf(ad === "a" ? a : b) + "."));
      }
      doldur("a", g.A, 1);
      doldur("b", g.B, 2);
      bir = a | b;
      A("bir = a | b", tx("Birleşim: a | b = " + bir + " → " + kumeOf(bir) + "; iki kümeden en az birinde olan bitler 1.", "Union: a | b = " + bir + " → " + kumeOf(bir) + "; the bits that are in at least one of the sets are 1."), BI);
      kes = a & b;
      A("kes = a & b", tx("Kesişim: a & b = " + kes + " → " + kumeOf(kes) + "; iki kümede de olan bitler 1.", "Intersection: a & b = " + kes + " → " + kumeOf(kes) + "; the bits that are in both sets are 1."), KE);
      fark = a & ~b;
      A("fark = a & ~b", tx("Fark: a & ~b = " + fark + " → " + kumeOf(fark) + "; a'da olup b'de olmayan bitler 1.", "Difference: a & ~b = " + fark + " → " + kumeOf(fark) + "; the bits that are in a but not in b are 1."), FA);
      var bit3 = (a >> 3) & 1;
      var3 = pyBool(bit3 === 1);
      Z.cikti = BI + " = " + kumeOf(bir) + ", " + KE + " = " + kumeOf(kes) + ", " + FA + " = " + kumeOf(fark) + ", " + VA + " = " + var3;
      A("var3 = ", tx("Üyelik: a >> 3 & 1 = " + bit3 + ", yani var3 = " + var3 + " (3, a kümesinde " + (bit3 ? "var" : "yok") + "). Her işlem O(1).",
        "Membership: a >> 3 & 1 = " + bit3 + ", so has3 = " + var3 + " (3 is " + (bit3 ? "in" : "not in") + " the set a). Each operation is O(1)."));
    }
  };

  /* ---------- Bölüm 14: Kruskal ve Prim ---------- */
  var HARF = "ABCDEFGHIJ";
  function cizgeGirdisi(t) {
    var p = String(t).split(/[,;]+/).map(function (x) { return x.trim(); }).filter(Boolean), maks = 0, E = [];
    if (!p.length || p.length > 20) hata(tx("Girdi 1 ile 20 arasında kenar içermeli.", "The input must contain 1 to 20 edges."));
    p.forEach(function (x) {
      var m = /^([A-Ja-j])\s*[-–]\s*([A-Ja-j])\s*[:=]\s*(\d{1,2})$/.exec(x);
      if (!m) hata(tx("“" + x + "” anlaşılamadı; kenarlar A-B:4 biçiminde, düğümler A–J, ağırlıklar 0–99 olmalı.",
        "“" + x + "” could not be read; write edges as A-B:4, with vertices A–J and weights 0–99."));
      var u = HARF.indexOf(m[1].toUpperCase()), v = HARF.indexOf(m[2].toUpperCase());
      if (u === v) hata(tx(m[1].toUpperCase() + " düğümünde kendine dönen kenar olamaz.", "A self-loop at vertex " + m[1].toUpperCase() + " is not allowed."));
      maks = Math.max(maks, u, v);
      E.push([u, v, parseInt(m[3], 10)]);
    });
    return { n: maks + 1, E: E };
  }
  function konumlar(n, metin) {
    var k = [];
    if (metin) metin.split(/\s+/).forEach(function (x) {
      var m = /^([A-J]):(-?\d+),(-?\d+)$/.exec(x);
      if (m) k[HARF.indexOf(m[1])] = [parseInt(m[2], 10), parseInt(m[3], 10)];
    });
    for (var i = 0; i < n; i++) if (!k[i]) { k = null; break; }
    if (k) return k.slice(0, n);
    var r = [];
    for (var j = 0; j < n; j++) {
      var t = -Math.PI / 2 + 2 * Math.PI * j / n;
      r.push([Math.round(200 + 150 * Math.cos(t)), Math.round(140 + 110 * Math.sin(t))]);
    }
    return r;
  }
  function kAd(e) { return HARF[e[0]] + "–" + HARF[e[1]]; }
  function cizgeG(g, ken, dug) {
    return { d: g.konum.map(function (p, i) { return { ad: HARF[i], x: p[0], y: p[1], c: dug[i] || "" }; }),
      k: g.E.map(function (e, i) { return { u: e[0], v: e[1], w: e[2], c: ken[i] || "" }; }) };
  }
  function kenarSay(n) { return tx(n + " kenar", pl(n, "edge")); }
  /* uzun kenar listesinde bas'tan başlayan en çok 11 öğe; öncesi ve sonrası birer özet etiketiyle */
  function pencere(l, bas, onceAd) {
    var r = l.slice(bas, bas + 11);
    if (bas > 0) r.unshift({ t: kenarSay(bas) + " " + onceAd, c: "is-ozet" });
    if (l.length > bas + 11) r.push({ t: "+" + kenarSay(l.length - bas - 11), c: "is-ozet" });
    return r;
  }
  function demetKenar(e) { return "(" + HARF[e[0]] + ", " + HARF[e[1]] + ", " + e[2] + ")"; }
  function agacCikti(T, top) { return "T = [" + T.map(function (e) { return kAd(e) + " " + e[2]; }).join(", ") + "], " + tx("ağırlık ", "weight ") + top; }
  MODELLER.kruskal = {
    etiket: ["Girdi (kenarlar: A-B:4, …)", "Input (edges: A-B:4, …)"],
    coz: cizgeGirdisi,
    calis: function (g, Z) {
      var n = g.n, E = g.E.map(function (e, i) { return [e[0], e[1], e[2], i]; }), par = null, rank = null, T = null, top = 0, durum = {}, son = null, cur = null, sirali = null, islenen = 0;
      Z.ciktiAd = DD();
      function A(k, msg, degisen) {
        var ken = {}, dug = {};
        for (var i in durum) ken[i] = durum[i];
        if (cur) { ken[cur[3]] = (ken[cur[3]] ? ken[cur[3]] + " " : "") + "is-cur"; dug[cur[0]] = dug[cur[1]] = "is-cur"; }
        var cip = sirali ? pencere(sirali.map(function (e) { return { t: kAd(e) + " " + e[2], c: (durum[e[3]] || "") + (cur && cur[3] === e[3] ? " is-cur" : "") }; }), islenen, tx("işlendi", "processed")) : [];
        var eb = null;
        if (par) {
          eb = par.map(function (x, v) { return x === v ? null : HARF[v] + "→" + HARF[x]; }).filter(Boolean).join(" ") || tx("hepsi kök", "all roots");
          (degisen || []).forEach(function (x) { dug[x] = (dug[x] ? dug[x] + " " : "") + "is-in"; });
        }
        Z.kaydet(k, msg, vlist({ u: son ? HARF[son[0]] : null, v: son ? HARF[son[1]] : null, w: son ? son[2] : null, "len(T)": T ? T.length : null,
          [tx("ağırlık", "weight")]: T ? top : null, [tx("ebeveyn", "parent")]: eb }), { cizge: cizgeG(g, ken, dug), cip: { ad: tx("E sıralı", "E sorted"), d: cip } });
      }
      A("def kruskal", tx("kruskal(n = " + n + ", E) çağrılır; çizgede " + n + " düğüm ve " + E.length + " kenar var.",
        "kruskal(n = " + n + ", E) is called; the graph has " + pl(n, "vertex", "vertices") + " and " + pl(E.length, "edge") + "."));
      sirali = E.slice().sort(function (a, b) { return a[2] - b[2]; });
      A("E.sort(", tx("Kenarlar e[2] değerine, yani ağırlığa göre sıralanır; sıralama kararlı olduğundan eşit ağırlıklı kenarlar girdi sırasını korur. O(m log m).",
        "The edges are sorted by e[2], the weight; the sort is stable, so edges of equal weight keep their input order. O(m log m)."));
      par = []; rank = [];
      for (var i = 0; i < n; i++) { par.push(i); rank.push(0); }
      A("uf = UnionFind(n)", tx("UnionFind(" + n + "): her düğüm kendi kümesinin kökü (ebeveyn[v] = v); henüz hiçbir kenar seçilmedi.",
        "UnionFind(" + n + "): every vertex is the root of its own set (parent[v] = v); no edge is chosen yet."));
      T = [];
      A("T = []", tx("T, seçilen kenarların boş listesi.", "T is the empty list of chosen edges."));
      function find(x, yol) {
        if (par[x] !== x) { var r = find(par[x], yol); if (par[x] !== r) { par[x] = r; yol.push(x); } }
        return par[x];
      }
      var bitti = false;
      for (var q = 0; q < sirali.length; q++) {
        var e = sirali[q], U = HARF[e[0]], V = HARF[e[1]];
        cur = son = e; islenen = q;
        A("for u, v, w in E", tx((q ? "Sıradaki" : "İlk") + " kenar, kalanların en hafifi: u = " + U + ", v = " + V + ", w = " + e[2] + ".",
          "The " + (q ? "next" : "first") + " edge, the lightest one left: u = " + U + ", v = " + V + ", w = " + e[2] + "."));
        var yol = [], kx = find(e[0], yol), ky = find(e[1], yol), not = "", deg = yol.slice(), KX = HARF[kx], KY = HARF[ky];
        if (yol.length) not = tx(" Yol kısaltma: " + yol.map(function (x) { return HARF[x]; }).join(", ") + " artık doğrudan köke bağlı.",
          " Path compression: " + yol.map(function (x) { return HARF[x]; }).join(", ") + " now " + (yol.length === 1 ? "points" : "point") + " directly to the root.");
        if (kx === ky) {
          durum[e[3]] = "is-ret";
          A("if uf.union(u, v)", tx("find(" + U + ") = find(" + V + ") = " + KX + ": iki uç aynı kümede; kenar döngü kurar, union False döndürür.",
            "find(" + U + ") = find(" + V + ") = " + KX + ": both ends are in the same set; the edge would close a cycle, so union returns False.") + not, deg);
        } else {
          var acik;
          if (rank[kx] < rank[ky]) {
            par[kx] = ky; deg.push(kx);
            acik = tx("sira[" + KX + "] < sira[" + KY + "] olduğundan ebeveyn[" + KX + "] = " + KY, "rank[" + KX + "] < rank[" + KY + "], so parent[" + KX + "] = " + KY);
          } else if (rank[kx] > rank[ky]) {
            par[ky] = kx; deg.push(ky);
            acik = tx("sira[" + KX + "] > sira[" + KY + "] olduğundan ebeveyn[" + KY + "] = " + KX, "rank[" + KX + "] > rank[" + KY + "], so parent[" + KY + "] = " + KX);
          } else {
            par[kx] = ky; rank[ky]++; deg.push(kx);
            acik = tx("rütbeler eşit; ebeveyn[" + KX + "] = " + KY + " ve sira[" + KY + "] = " + rank[ky], "the ranks are equal; parent[" + KX + "] = " + KY + " and rank[" + KY + "] = " + rank[ky]);
          }
          A("if uf.union(u, v)", tx("find(" + U + ") = " + KX + ", find(" + V + ") = " + KY + ": kökler farklı, union True döndürür; ",
            "find(" + U + ") = " + KX + ", find(" + V + ") = " + KY + ": different roots, so union returns True; ") + acik + "." + not, deg);
          T.push(e); top += e[2]; durum[e[3]] = "is-tree";
          A("T.append((u, v, w))", tx(demetKenar(e) + " ağaca eklenir: len(T) = " + T.length + ", toplam ağırlık " + top + ".",
            demetKenar(e) + " joins the tree: len(T) = " + T.length + ", total weight " + top + "."));
        }
        if (T.length === n - 1) {
          A("if len(T) == n - 1", tx("len(T) = " + T.length + " = n − 1: koşul doğru, kapsayan ağaç tamamlandı.", "len(T) = " + T.length + " = n − 1: the condition is true, the spanning tree is complete."));
          var kalan = sirali.length - q - 1;
          A("break", kalan ? tx("Döngüden çıkılır; kalan " + kalan + " kenara bakılmaz.", "We leave the loop; the remaining " + pl(kalan, "edge") + " " + (kalan === 1 ? "is" : "are") + " skipped.") :
            tx("Döngüden çıkılır; zaten başka kenar kalmadı.", "We leave the loop; there were no more edges anyway."));
          bitti = true;
          break;
        }
        A("if len(T) == n - 1", tx("len(T) = " + T.length + " < n − 1 = " + (n - 1) + ": koşul yanlış, döngü sürer.", "len(T) = " + T.length + " < n − 1 = " + (n - 1) + ": the condition is false, the loop continues."));
      }
      cur = null;
      if (!bitti) {
        islenen = sirali.length;
        A("for u, v, w in E", tx("E listesinde kenar kalmadı: döngü biter.", "There are no edges left in E: the loop ends."));
      }
      Z.cikti = agacCikti(T, top);
      A("return T", T.length === n - 1 ? tx("T döndürülür: " + T.length + " kenar, toplam ağırlık " + top + " (minimum kapsayan ağaç).",
        "T is returned: " + pl(T.length, "edge") + ", total weight " + top + " (a minimum spanning tree).") :
        tx("Bütün kenarlar denendi ama len(T) = " + T.length + " < n − 1: çizge bağlantılı değil, T bir minimum kapsayan ormandır (ağırlık " + top + ").",
          "Every edge was tried but len(T) = " + T.length + " < n − 1: the graph is not connected, so T is a minimum spanning forest (weight " + top + ")."));
    }
  };
  MODELLER.prim = {
    etiket: ["Girdi (kenarlar: A-B:4, …; başlangıç A)", "Input (edges: A-B:4, …; start A)"],
    en: { agacta: "in_tree" },
    coz: cizgeGirdisi,
    calis: function (g, Z) {
      var n = g.n, adj = [], agacta = null, T = null, top = 0, pq = null, cur = null, durum = {}, D = {}, AG = tx("agacta", "in_tree");
      for (var i = 0; i < n; i++) adj.push([]);
      g.E.forEach(function (e, k) { adj[e[0]].push([e[1], e[2], k]); adj[e[1]].push([e[0], e[2], k]); });
      Z.ciktiAd = DD();
      /* demetler (w, u, v) sırasıyla karşılaştırılır: eşit ağırlıkta önce u, sonra v */
      function cmp(a, b) { return a[2] - b[2] || a[0] - b[0] || a[1] - b[1]; }
      function demet(e) { return "(" + e[2] + ", " + HARF[e[0]] + ", " + HARF[e[1]] + ")"; }
      /* bak: o anda incelenen kenar (sıra numarası) ve komşu düğüm */
      function A(k, msg, bak) {
        var ken = {}, dug = {};
        for (var x in durum) ken[x] = durum[x];
        if (pq) pq.forEach(function (e) { if (!ken[e[3]]) ken[e[3]] = agacta.indexOf(e[1]) >= 0 ? "is-ret" : "is-aday"; });
        if (agacta) agacta.forEach(function (v) { dug[v] = "is-done"; });
        var ak = cur ? [cur[3], cur[1]] : bak;
        if (ak) { ken[ak[0]] = (ken[ak[0]] ? ken[ak[0]] + " " : "") + "is-cur"; dug[ak[1]] = (dug[ak[1]] ? dug[ak[1]] + " " : "") + "is-cur"; }
        var cip = pq ? pencere(pq.map(function (e) { return { t: kAd(e) + " " + e[2], c: agacta.indexOf(e[1]) >= 0 ? "is-ret" : "" }; }), 0) : [];
        Z.kaydet(k, msg, vlist({ n: D.n, [AG]: agacta ? "{" + agacta.slice().sort().map(function (v) { return HARF[v]; }).join(", ") + "}" : null, u: D.u, v: D.v, w: D.w, x: D.x, wx: D.wx,
          "len(T)": T ? T.length : null, "len(pq)": pq ? pq.length : null, [tx("ağırlık", "weight")]: T ? top : null }), { cizge: cizgeG(g, ken, dug), cip: { ad: "pq", d: cip, bos: BOS() } });
      }
      function ekle(e) { pq.push(e); pq.sort(cmp); }
      A("def prim", tx("prim(adj, s = A) çağrılır; ağaç A düğümünden büyütülecek.", "prim(adj, s = A) is called; the tree will grow from vertex A."));
      D.n = n;
      A("n = len(adj)", tx("n = len(adj) = " + n + ": düğüm sayısı.", "n = len(adj) = " + n + ": the number of vertices."));
      agacta = [0];
      A("agacta = {s}", tx("agacta, ağaca giren düğümlerin kümesi; başta yalnız A var.", "in_tree is the set of vertices in the tree; at first it holds only A."));
      T = [];
      A("T = []", tx("T, seçilen kenarların boş listesi.", "T is the empty list of chosen edges."));
      pq = [];
      A("pq = []", tx("Aday kenarların boş listesi; heapq onu min-heap olarak kullanacak. Çizimde adaylar hafiften ağıra sıralı gösterilir.",
        "The empty list of candidate edges; heapq will use it as a min-heap. The drawing shows the candidates from lightest to heaviest."));
      adj[0].forEach(function (f, q) {
        D.v = HARF[f[0]]; D.w = f[1];
        A("for v, w in adj[s]", tx("A düğümünün " + (q ? "sıradaki" : "ilk") + " komşusu: v = " + D.v + ", w = " + D.w + ".", "The " + (q ? "next" : "first") + " neighbor of A: v = " + D.v + ", w = " + D.w + "."), [f[2], f[0]]);
        var e = [0, f[0], f[1], f[2]];
        ekle(e);
        A("heapq.heappush(pq, (w, s, v))", tx(demet(e) + " adayı kuyruğa eklenir. Ağırlık başta durur, çünkü demetler önce ilk öğeye göre karşılaştırılır.",
          "The candidate " + demet(e) + " is pushed. The weight comes first because tuples are compared by their first item."), [f[2], f[0]]);
      });
      A("for v, w in adj[s]", adj[0].length ? tx("A düğümünün komşuları bitti: döngü biter.", "A has no more neighbors: the loop ends.") : tx("A düğümünün komşusu yok: döngü hiç dönmez, kuyruk boş kalır.", "A has no neighbors: the loop body never runs, and the queue stays empty."));
      while (pq.length && T.length < n - 1) {
        A("while pq and len(T) < n - 1", tx("Kuyrukta " + pq.length + " aday var ve len(T) = " + T.length + " < " + (n - 1) + ": döngü sürer.",
          "The queue holds " + pl(pq.length, "candidate") + " and len(T) = " + T.length + " < " + (n - 1) + ": the loop continues."));
        cur = pq.shift();
        var v = cur[1], V = HARF[v];
        D.w = cur[2]; D.u = HARF[cur[0]]; D.v = V;
        A("w, u, v = heapq.heappop(pq)", tx("heappop en küçük demeti çıkarır: w = " + D.w + ", u = " + D.u + ", v = " + V + ".", "heappop removes the smallest tuple: w = " + D.w + ", u = " + D.u + ", v = " + V + "."));
        if (agacta.indexOf(v) >= 0) {
          A("if v in agacta", tx(V + " zaten ağaçta: koşul doğru, bu aday bayat.", V + " is already in the tree: the condition is true, this candidate is stale."));
          if (durum[cur[3]] !== "is-tree") durum[cur[3]] = "is-ret";
          A("continue", tx("Kenar döngü kurardı; atlanır, döngünün başına dönülür.", "The edge would close a cycle, so it is skipped; we go back to the top of the loop."));
          cur = null;
          continue;
        }
        A("if v in agacta", tx(V + " ağaçta değil: koşul yanlış; bu, ağacı dışarıya bağlayan en hafif kenar.", V + " is not in the tree: the condition is false; this is the lightest edge leaving the tree."));
        agacta.push(v);
        A("agacta.add(v)", tx(V + " düğümü ağaca girer.", "Vertex " + V + " joins the tree."));
        T.push(cur); top += cur[2]; durum[cur[3]] = "is-tree";
        A("T.append((u, v, w))", tx(demetKenar(cur) + " T listesine eklenir: len(T) = " + T.length + ", toplam ağırlık " + top + ".", demetKenar(cur) + " is added to T: len(T) = " + T.length + ", total weight " + top + "."));
        cur = null;
        adj[v].forEach(function (f, q) {
          var bak = [f[2], f[0]], var_ = agacta.indexOf(f[0]) >= 0;
          D.x = HARF[f[0]]; D.wx = f[1];
          A("for x, wx in adj[v]", tx(V + " düğümünün " + (q ? "sıradaki" : "ilk") + " komşusu: x = " + D.x + ", wx = " + D.wx + ".", "The " + (q ? "next" : "first") + " neighbor of " + V + ": x = " + D.x + ", wx = " + D.wx + "."), bak);
          A("if x not in agacta", var_ ? tx(D.x + " zaten ağaçta: koşul yanlış, kenar eklenmez.", D.x + " is already in the tree: the condition is false, the edge is not pushed.") :
            tx(D.x + " ağaçta değil: koşul doğru.", D.x + " is not in the tree: the condition is true."), bak);
          if (var_) return;
          var e = [v, f[0], f[1], f[2]];
          ekle(e);
          A("heapq.heappush(pq, (wx, v, x))", tx(demet(e) + " adayı kuyruğa eklenir.", "The candidate " + demet(e) + " is pushed."), bak);
        });
        A("for x, wx in adj[v]", tx(V + " düğümünün komşuları bitti: iç döngü biter.", V + " has no more neighbors: the inner loop ends."));
      }
      A("while pq and len(T) < n - 1", T.length >= n - 1 ? (pq.length ? tx("len(T) = n − 1 = " + (n - 1) + ": bütün düğümler ağaçta, döngü biter.", "len(T) = n − 1 = " + (n - 1) + ": every vertex is in the tree, so the loop ends.") :
        tx("Kuyruk boş, len(T) = n − 1 = " + (n - 1) + ": bütün düğümler ağaçta, döngü biter.", "The queue is empty and len(T) = n − 1 = " + (n - 1) + ": every vertex is in the tree, so the loop ends.")) :
        tx("Kuyruk boş ama len(T) = " + T.length + " < n − 1 = " + (n - 1) + ": döngü biter. A düğümünden ulaşılamayan düğüm var, çizge bağlantılı değil.",
          "The queue is empty but len(T) = " + T.length + " < n − 1 = " + (n - 1) + ": the loop ends. Some vertices cannot be reached from A; the graph is not connected."));
      Z.cikti = agacCikti(T, top);
      A("return T", tx("T döndürülür: " + T.length + " kenar, toplam ağırlık " + top + (T.length === n - 1 ? " (minimum kapsayan ağaç)." : "; yalnız A düğümünün bulunduğu bileşen kapsandı."),
        "T is returned: " + pl(T.length, "edge") + ", total weight " + top + (T.length === n - 1 ? " (a minimum spanning tree)." : "; only the component that contains A is spanned.")));
    }
  };

  /* girdi metni + kod satırları → adımlar; dil "en" ise İngilizce kip */
  function calistir(algo, kodMetni, girdi, konumMetni, dil) {
    var M = MODELLER[algo];
    if (!M) throw new Error("Bilinmeyen algoritma: " + algo);
    var onceki = EN;
    EN = /^en/i.test(String(dil || ""));
    try {
      var satirlar = kodMetni.replace(/^\n/, "").replace(/\s+$/, "").split("\n");
      var etiket = tx(M.etiket[0], M.etiket[1]);
      var g;
      try { g = M.coz(girdi); } catch (e) { if (e instanceof LabHata) return { satirlar: satirlar, hata: e.msg, adimlar: [], etiket: etiket }; throw e; }
      if (g.n != null && g.E) g.konum = konumlar(g.n, konumMetni);
      if (M.kod) satirlar = M.kod(satirlar, g);
      var Z = new Izci(satirlar, M.en);
      M.calis(g, Z);
      return { satirlar: satirlar, adimlar: Z.adimlar, etiket: etiket };
    } finally { EN = onceki; }
  }

  if (typeof module !== "undefined" && module.exports) module.exports = { MODELLER: MODELLER, calistir: calistir };
  if (typeof document === "undefined") return;
  if (["sercankulcu.github.io", "localhost", "127.0.0.1", "[::1]"].indexOf(location.hostname) < 0) return;

  /* ---------- arayüz ---------- */
  var PLAY_MS = 750;
  var KW = /\b(def|class|return|for|while|if|elif|else|in|not|and|or|is|break|continue|pass|import|from|as|with|try|except|finally|raise|lambda|yield|global|nonlocal|assert|del|None|True|False)\b/g;
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function btn(act, text, label) {
    var b = el("button", "ds-deck__button ds-deck__button--sm", esc(text));
    b.type = "button"; b.dataset.act = act;
    if (label) b.setAttribute("aria-label", label);
    return b;
  }
  /* satırı dizgi, yorum ve kod parçalarına böler; sözcük boyama yalnız kod parçalarında yapılır */
  function renkli(s) {
    var h = "", son = 0, m, re = /"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|#.*$/g;
    function kodu(t) { return esc(t).replace(KW, '<span class="lab-kw">$1</span>'); }
    while ((m = re.exec(s))) {
      h += kodu(s.slice(son, m.index)) + '<span class="' + (m[0].charAt(0) === "#" ? "lab-cm" : "lab-st") + '">' + esc(m[0]) + "</span>";
      son = m.index + m[0].length;
    }
    return h + kodu(s.slice(son));
  }

  /* ağaç çizimi: dizi gösterimindeki indisten konum */
  function agacSvg(a, ing) {
    var W = 320, H = 132, R = 12, pos = {}, p = [];
    a.d.forEach(function (d) {
      var dz = Math.floor(Math.log2(d.i + 1)), sira0 = d.i - (Math.pow(2, dz) - 1), adet = Math.pow(2, dz);
      pos[d.i] = [W * (sira0 + 0.5) / adet, 16 + dz * 34];
    });
    a.d.forEach(function (d) {
      if (d.i === 0) return;
      var u = pos[(d.i - 1) >> 1], v = pos[d.i];
      p.push('<line class="line" x1="' + u[0].toFixed(1) + '" y1="' + u[1] + '" x2="' + v[0].toFixed(1) + '" y2="' + v[1] + '"/>');
    });
    a.d.forEach(function (d) {
      var xy = pos[d.i], c = a.c[d.i] || "", e = a.e[d.i];
      p.push('<g class="lab-n ' + c + '"><circle cx="' + xy[0].toFixed(1) + '" cy="' + xy[1] + '" r="' + R + '"/>' +
        '<text class="txt" x="' + xy[0].toFixed(1) + '" y="' + xy[1] + '" text-anchor="middle" dominant-baseline="central">' + esc(d.v) + "</text>" +
        (e ? '<text class="lab-lbl" x="' + (xy[0] + R + 2).toFixed(1) + '" y="' + (xy[1] - R + 2) + '">' + esc(e) + "</text>" : "") + "</g>");
    });
    return '<svg class="ds-svg lab-svg" viewBox="-6 0 ' + (W + 12) + " " + H + '" role="img" aria-label="' + (ing ? "Binary tree" : "İkili ağaç") + '">' + p.join("") + "</svg>";
  }
  function cizgeSvg(z, ing) {
    var xs = z.d.map(function (d) { return d.x; }), ys = z.d.map(function (d) { return d.y; });
    var x0 = Math.min.apply(null, xs) - 26, y0 = Math.min.apply(null, ys) - 25, x1 = Math.max.apply(null, xs) + 26, y1 = Math.max.apply(null, ys) + 25, p = [];
    z.k.forEach(function (k) {
      var a = z.d[k.u], b = z.d[k.v], mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
      p.push('<g class="lab-k ' + k.c + '"><line x1="' + a.x + '" y1="' + a.y + '" x2="' + b.x + '" y2="' + b.y + '"/>' +
        '<text class="lab-w" x="' + mx + '" y="' + my + '" text-anchor="middle" dominant-baseline="central">' + k.w + "</text></g>");
    });
    z.d.forEach(function (d) {
      p.push('<g class="lab-n ' + d.c + '"><circle cx="' + d.x + '" cy="' + d.y + '" r="23"/><text class="txt" x="' + d.x + '" y="' + d.y +
        '" text-anchor="middle" dominant-baseline="central">' + d.ad + "</text></g>");
    });
    return '<svg class="ds-svg lab-svg is-cizge" viewBox="' + x0 + " " + y0 + " " + (x1 - x0) + " " + (y1 - y0) + '" role="img" aria-label="' + (ing ? "Weighted graph" : "Ağırlıklı çizge") + '">' + p.join("") + "</svg>";
  }
  function satirHtml(r, ing) {
    var isaretli = r.son || r.p.some(Boolean), harf = 0;
    r.d.forEach(function (v) { harf += Math.max(2, String(v).length) + 1; });
    var sik = r.d.length > 10 || harf > 30;
    var h = '<div class="lab-row' + (r.yigin ? " is-yigin" : "") + (isaretli ? "" : " is-sade") + (sik ? " is-sik" : "") + '"><b>' + esc(r.ad) + '</b><div class="lab-cells">';
    if (!r.d.length) h += '<span class="lab-bos">' + esc(r.bos || (ing ? "empty" : "boş")) + "</span>";
    r.d.forEach(function (v, i) {
      h += '<span class="lab-cell ' + (r.c[i] || "") + '">' + (r.bas ? "<i>" + esc(r.bas[i]) + "</i>" : "") + "<span>" + esc(v) + "</span><em>" + esc(r.p[i] || "") + "</em></span>";
    });
    if (r.son) h += '<span class="lab-cell is-son"><span></span><em>' + esc(r.son) + "</em></span>";
    return h + "</div></div>";
  }

  document.querySelectorAll('.ds-deck [data-demo="dsy-lab"]').forEach(function (demo) {
    /* dil: html dışındaki en yakın lang özniteliği (sunum kökü) */
    var dilEl = demo.closest("[lang]");
    var ing = !!dilEl && dilEl !== document.documentElement && /^en/i.test(dilEl.getAttribute("lang") || "");
    function ux(tr, en) { return ing ? en : tr; }
    var kodlar = {};
    demo.querySelectorAll('script[type="text/x-python"]').forEach(function (s) { kodlar[s.dataset.algo] = s.textContent; });
    var tpl = demo.querySelector("template.lab-ornekler");
    var ornekler = tpl ? Array.from(tpl.content.querySelectorAll("option")).map(function (o) {
      return { ad: o.textContent.trim(), algo: o.dataset.algo, girdi: o.dataset.girdi || "", konum: o.dataset.konum || "" };
    }).filter(function (o) { return MODELLER[o.algo] && kodlar[o.algo] != null; }) : [];
    if (!ornekler.length) return;
    var slide = demo.closest(".ds-deck__slide");

    var bar = el("div", "lab-bar");
    var pick = el("select");
    pick.setAttribute("aria-label", ux("Hazır örnek", "Example"));
    ornekler.forEach(function (o, i) { var op = el("option", null, esc(o.ad)); op.value = i; pick.appendChild(op); });
    var btns = el("div", "lab-btns");
    var bBack = btn("back", ux("◀ Geri", "◀ Back"), ux("Bir adım geri", "One step back")), bStep = btn("step", ux("Adım ▶", "Step ▶"), ux("Bir adım ilerle", "One step forward"));
    var bPlay = btn("play", ux("Oynat", "Play"), ux("Adımları otomatik oynat", "Play the steps automatically")), bReset = btn("reset", ux("Sıfırla", "Reset"), ux("İlk adıma dön", "Back to the first step"));
    [bBack, bStep, bPlay, bReset].forEach(function (b) { btns.appendChild(b); });
    bar.appendChild(pick); bar.appendChild(btns);

    var gir = el("label", "lab-girdi");
    var girAd = el("span");
    var girIn = el("input");
    girIn.type = "text"; girIn.spellcheck = false; girIn.autocomplete = "off";
    var bUy = btn("apply", ux("Uygula", "Apply"), ux("Girdiyle yeniden çalıştır", "Run again with this input"));
    gir.appendChild(girAd); gir.appendChild(girIn); gir.appendChild(bUy);

    var main = el("div", "lab-main");
    var pKod = el("div", "lab-panel");
    var kodBas = el("p", "lab-title", ux("Kod", "Code"));
    var kod = el("div", "lab-code");
    kod.setAttribute("aria-label", ux("Python kodu", "Python code"));
    pKod.appendChild(kodBas); pKod.appendChild(kod);
    var pSag = el("div", "lab-panel lab-sag");
    var yapi = el("div", "lab-yapi");
    var vars = el("div", "lab-vars");
    vars.setAttribute("aria-label", ux("Değişkenler", "Variables"));
    var cikSat = el("div", "lab-out");
    var cikBas = el("b");
    var cik = el("span");
    cikSat.appendChild(cikBas); cikSat.appendChild(cik);
    cik.setAttribute("aria-live", "polite");
    [yapi, vars, cikSat].forEach(function (x) { pSag.appendChild(x); });
    main.appendChild(pKod); main.appendChild(pSag);
    var status = el("p", "lab-status");
    status.setAttribute("aria-live", "polite");
    [bar, gir, main, status].forEach(function (x) { demo.appendChild(x); });

    var ex = ornekler[0], run = null, k = 0, rows = [], timer = null, sigan = 8;

    function yukle(girdi) {
      stop();
      sigan = 8;
      run = calistir(ex.algo, kodlar[ex.algo], girdi, girdi === ex.girdi ? ex.konum : "", ing ? "en" : "tr");
      girAd.textContent = run.etiket;
      girIn.setAttribute("aria-label", run.etiket);
      kod.innerHTML = "";
      rows = run.satirlar.map(function (s, i) {
        var d = el("div", "lab-ln", "<i>" + (i + 1) + "</i><span>" + (renkli(s) || " ") + "</span>");
        kod.appendChild(d);
        return d;
      });
      kod.classList.toggle("is-dar", run.satirlar.some(function (s) { return s.length > 46; }));
      k = 0;
      render();
    }
    function stop() {
      if (!timer) return;
      clearInterval(timer); timer = null;
      bPlay.textContent = ux("Oynat", "Play"); bPlay.setAttribute("aria-label", ux("Adımları otomatik oynat", "Play the steps automatically"));
    }
    function play() {
      if (timer) { stop(); render(); return; }
      if (!run.adimlar.length) return;
      if (k >= run.adimlar.length - 1) k = 0;
      bPlay.textContent = ux("Durdur", "Pause"); bPlay.setAttribute("aria-label", ux("Otomatik oynatmayı durdur", "Stop autoplay"));
      timer = setInterval(function () {
        if (!slide.classList.contains("is-active") || k >= run.adimlar.length - 1) { stop(); render(); return; }
        k++; render();
      }, PLAY_MS);
      render();
    }
    function render() {
      var A = run.adimlar[k], P = k > 0 ? run.adimlar[k - 1] : null, n = run.adimlar.length;
      rows.forEach(function (r, i) {
        r.classList.toggle("is-current", !!A && A.satir === i + 1);
        r.classList.toggle("is-prev", !!A && !!P && P.satir === i + 1 && A.satir !== i + 1);
        r.classList.toggle("is-error", !!A && !!A.hata && A.satir === i + 1);
      });
      var cur = A && A.satir ? rows[A.satir - 1] : null;
      if (cur) {
        var top = cur.offsetTop - kod.offsetTop, lh = cur.offsetHeight || 16;
        if (top < kod.scrollTop + lh || top + 2 * lh > kod.scrollTop + kod.clientHeight) kod.scrollTop = Math.max(0, top - kod.clientHeight / 3);
      } else kod.scrollTop = 0;
      if (!A) {
        yapi.innerHTML = ""; vars.innerHTML = ""; cik.textContent = "";
        kodBas.textContent = ux("Kod", "Code"); cikBas.textContent = ux("Çıktı", "Output");
        status.classList.add("is-error");
        status.innerHTML = ux("<b>Girdi hatası:</b> ", "<b>Input error:</b> ") + esc(run.hata || ux("girdi çözümlenemedi", "the input could not be parsed")) +
          ux(" Hazır örneklerden biri seçilebilir ya da girdi düzeltilip Uygula düğmesine basılabilir.", " Pick one of the examples, or fix the input and press Apply.");
      } else {
        var g = A.g, h = "";
        if (g.agac) h += agacSvg(g.agac, ing);
        if (g.cizge) h += cizgeSvg(g.cizge, ing);
        if (g.cerceve) {
          /* tepe üstte; sahneye sığmayan ara çerçeveler tek satırda özetlenir */
          var fr = g.cerceve.slice().reverse(), enCok = Math.min(sigan, g.satir ? 6 : 8);
          if (fr.length > enCok) fr = fr.slice(0, enCok - 2).concat([{ ozet: fr.length - enCok + 1 }], fr.slice(-1));
          h += '<div class="lab-frames" aria-label="' + ux("Çağrı yığını (tepe üstte)", "Call stack (top first)") + '">' + fr.map(function (f) {
            if (f.ozet) return '<div class="lab-frame is-ozet">… ' + (ing ? f.ozet + (f.ozet === 1 ? " more frame" : " more frames") : f.ozet + " çerçeve daha") + "</div>";
            return '<div class="lab-frame ' + (f.c || "") + '"><b>' + esc(f.ad) + "</b><span>" + esc(f.d || "") + "</span></div>";
          }).join("") + "</div>";
        }
        if (g.cip) {
          h += '<div class="lab-row"><b>' + esc(g.cip.ad) + '</b><div class="lab-chips">' + (g.cip.d.length ? g.cip.d.map(function (c) {
            return '<span class="' + esc(c.c || "") + '">' + esc(c.t) + "</span>";
          }).join("") : '<span class="lab-bos">' + esc(g.cip.bos || ux("boş", "empty")) + "</span>") + "</div></div>";
        }
        (g.satir || []).forEach(function (r) { h += satirHtml(r, ing); });
        yapi.innerHTML = h;
        if (g.cerceve && yapi.scrollHeight > yapi.clientHeight + 1 && sigan > 3 && yapi.clientHeight > 0) { sigan--; render(); return; }
        var once = {};
        if (P) P.vars.forEach(function (v) { once[v[0]] = v[1]; });
        vars.innerHTML = A.vars.length ? A.vars.map(function (v) {
          var d = P && once[v[0]] !== v[1];
          return '<span class="' + (d ? "is-changed" : "") + '"><i>' + esc(v[0]) + "</i> = <b>" + esc(v[1]) + "</b></span>";
        }).join("") : '<span class="lab-bos">—</span>';
        kodBas.innerHTML = ux("Kod <b>· adım ", "Code <b>· step ") + (k + 1) + " / " + n + "</b>";
        cikBas.textContent = A.ciktiAd;
        var yeni = P && P.cikti !== A.cikti;
        cik.innerHTML = A.cikti ? '<span class="' + (yeni ? "is-new" : "") + '">' + esc(A.cikti.replace(/\n$/, "")) + "</span>" : "—";
        status.classList.toggle("is-error", !!A.hata);
        status.textContent = A.msg;
        if (A.hata) status.innerHTML = ux("<b>Hata:</b> ", "<b>Error:</b> ") + esc(A.msg);
      }
      bBack.disabled = !A || k === 0;
      bStep.disabled = !A || k >= n - 1;
      bPlay.disabled = !A || n < 2;
      bReset.disabled = !A || k === 0;
    }

    bar.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-act]");
      if (!b || b.disabled) return;
      var act = b.dataset.act;
      if (act === "step") { stop(); if (k < run.adimlar.length - 1) k++; render(); }
      else if (act === "back") { stop(); if (k > 0) k--; render(); }
      else if (act === "play") play();
      else if (act === "reset") { stop(); k = 0; render(); }
    });
    bUy.addEventListener("click", function () { yukle(girIn.value); });
    girIn.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); yukle(girIn.value); } });
    pick.addEventListener("change", function () {
      ex = ornekler[+pick.value];
      girIn.value = ex.girdi;
      yukle(ex.girdi);
    });
    girIn.value = ex.girdi;
    yukle(ex.girdi);
  });
})();
