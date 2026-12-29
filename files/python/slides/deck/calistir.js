/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Ders notlarındaki kod kutuları: çalıştır, değiştir, geri al. Python ilk çalıştırmada bir kez indirilir. */
(function () {
  if (["sercankulcu.github.io", "localhost", "127.0.0.1", "[::1]"].indexOf(location.hostname) < 0) return;
  if (!window.Worker) return;
  var kutular = document.querySelectorAll(".py-kod");
  if (!kutular.length) return;
  var tr = document.documentElement.lang.indexOf("en") !== 0 && document.getElementById("ds-notes").lang !== "en";
  var T = tr
    ? { calis: "▶ Çalıştır", dur: "■ Durdur", degis: "Değiştir", geri: "Geri al", cikti: "Çıktı", girdi: "Girdi (her satır bir yanıt)", kod: "Python kodu", indir: "Python indiriliyor (yalnız ilk seferde, yaklaşık 10 MB)…", suruyor: "Çalışıyor…", durdu: "Durduruldu.", uzun: "Çıktı çok uzadığı için durduruldu.", bos: "(çıktı yok)", grafik: "Programın çizdiği grafik", hata: "Python yüklenemedi. İnternet bağlantısını denetleyip yeniden dene." }
    : { calis: "▶ Run", dur: "■ Stop", degis: "Edit", geri: "Reset", cikti: "Output", girdi: "Input (one answer per line)", kod: "Python code", indir: "Downloading Python (first time only, about 10 MB)…", suruyor: "Running…", durdu: "Stopped.", uzun: "Stopped because the output became too long.", bos: "(no output)", grafik: "Chart drawn by the program", hata: "Python could not be loaded. Check your internet connection and try again." };
  var SINIR = 20000;
  var betik = document.currentScript.src;
  var isci = null, calisan = null;

  function birak(mesaj) {
    if (isci) { isci.terminate(); isci = null; }
    if (calisan) { calisan.bitir(mesaj); }
  }
  function isciAl() {
    if (isci) return isci;
    isci = new Worker(betik.replace("calistir.js", "isci.js"));
    isci.onmessage = function (e) {
      var d = e.data;
      if (!calisan) return;
      if (d.cikti) { calisan.ekle(d.cikti); }
      else if (d.basladi) { calisan.durum(T.suruyor); }
      else if (d.bitti) { calisan.ciz(d.resim); calisan.bitir(""); }
      else if (d.hata) { birak(T.hata); }
    };
    isci.onerror = function () { birak(T.hata); };
    return isci;
  }

  Array.prototype.forEach.call(kutular, function (kutu) {
    var pre = kutu.querySelector("pre.nt-code"), ilk = pre.textContent;
    var alan = null, girdi = null;
    var cub = document.createElement("div"); cub.className = "py-cubuk";
    var dugme = function (ad) { var b = document.createElement("button"); b.type = "button"; b.textContent = ad; cub.appendChild(b); return b; };
    var bCalis = dugme(T.calis), bDegis = dugme(T.degis), bGeri = dugme(T.geri);
    var yazi = document.createElement("span"); yazi.setAttribute("role", "status"); cub.appendChild(yazi);
    bCalis.className = "py-ana"; bGeri.hidden = true;
    pre.after(cub);
    var cik = kutu.querySelector(".py-cikti"), cikIlk = cik ? cik.querySelector("pre").textContent : null;
    if (!cik) {
      cik = document.createElement("div"); cik.className = "py-cikti"; cik.hidden = true;
      cik.innerHTML = '<span class="py-cikti__ad"></span><pre></pre>';
      cik.firstChild.textContent = T.cikti; cub.after(cik);
    }
    var cikPre = cik.querySelector("pre"), resimIlk = cik.querySelector(".py-grafik");
    var resimSil = function () { Array.prototype.forEach.call(cik.querySelectorAll(".py-grafik"), function (r) { r.remove(); }); };
    var boy = function () { alan.rows = Math.max(2, alan.value.split("\n").length); };
    /* data-once: bu kutunun dayandığı kutuların kodu (öğrenci değiştirdiyse değişmiş hâli) önce sessizce çalışır */
    var once = function () {
      return (kutu.dataset.once || "").split(" ").filter(Boolean).map(function (id) {
        var k = document.getElementById(id), a = k.querySelector(".py-alan");
        return a && !a.hidden ? a.value : k.querySelector("pre.nt-code").textContent;
      });
    };
    var girdiAc = function () {
      if (girdi || !/\binput\s*\(/.test(alan ? alan.value : ilk)) return;
      var l = document.createElement("label"); l.className = "py-girdi"; l.textContent = T.girdi;
      girdi = document.createElement("textarea"); girdi.spellcheck = false; girdi.value = kutu.dataset.girdi || ""; girdi.rows = Math.max(1, girdi.value.split("\n").length);
      l.appendChild(girdi); cub.before(l);
    };
    girdiAc();
    bDegis.onclick = function () {
      if (!alan) {
        alan = document.createElement("textarea"); alan.className = "py-alan"; alan.spellcheck = false;
        alan.setAttribute("autocapitalize", "off"); alan.setAttribute("autocomplete", "off"); alan.setAttribute("aria-label", T.kod);
        alan.value = ilk; pre.after(alan);
        alan.addEventListener("input", function () { boy(); girdiAc(); });
        alan.addEventListener("keydown", function (e) {
          if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); bCalis.click(); return; }
          if (e.key !== "Enter" || e.shiftKey || e.isComposing) return;
          var s = alan.selectionStart, satir = alan.value.slice(alan.value.lastIndexOf("\n", s - 1) + 1, s);
          var bosluk = satir.match(/^ */)[0] + (/:\s*(#.*)?$/.test(satir) ? "    " : "");
          if (!bosluk) return;
          e.preventDefault(); alan.setRangeText("\n" + bosluk, s, alan.selectionEnd, "end"); boy(); girdiAc();
        });
      }
      pre.hidden = true; alan.hidden = false; bDegis.hidden = true; bGeri.hidden = false; boy(); alan.focus();
    };
    bGeri.onclick = function () {
      if (calisan && calisan.kutu === kutu) birak("");
      alan.value = ilk; alan.hidden = true; pre.hidden = false; bDegis.hidden = false; bGeri.hidden = true; yazi.textContent = "";
      if (girdi) girdi.value = kutu.dataset.girdi || "";
      cikPre.textContent = cikIlk || ""; cik.hidden = cikIlk === null; resimSil();
      if (resimIlk) cik.appendChild(resimIlk);
      bDegis.focus();
    };
    bCalis.onclick = function () {
      if (calisan && calisan.kutu === kutu) { birak(T.durdu); return; }
      if (calisan) birak(T.durdu);
      var ilkKez = !isci, toplam = "", resimVar = false;
      bCalis.textContent = T.dur; cikPre.textContent = ""; cik.hidden = false; resimSil();
      calisan = {
        kutu: kutu,
        durum: function (m) { yazi.textContent = m; },
        ekle: function (m) {
          toplam += m;
          if (toplam.length > SINIR) { toplam = toplam.slice(0, SINIR); cikPre.textContent = toplam; birak(T.uzun); return; }
          cikPre.textContent = toplam;
        },
        ciz: function (r) {
          if (!r) return;
          resimVar = true;
          r.split("|").forEach(function (v) {
            var im = new Image(); im.className = "py-grafik"; im.src = "data:image/png;base64," + v;
            im.alt = resimIlk ? resimIlk.alt : T.grafik; cik.appendChild(im);
          });
        },
        bitir: function (m) {
          calisan = null; bCalis.textContent = T.calis; yazi.textContent = m;
          cikPre.textContent = toplam.replace(/\n$/, "") || (m || resimVar ? "" : T.bos);
        }
      };
      calisan.durum(ilkKez ? T.indir : T.suruyor);
      isciAl().postMessage({ kod: alan && !alan.hidden ? alan.value : ilk, girdi: girdi ? girdi.value : "", once: once() });
    };
  });
})();
