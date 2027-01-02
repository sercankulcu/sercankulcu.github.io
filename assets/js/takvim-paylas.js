/* Takvim yaprağı: yaprağın resmini çizme, paylaşma, yazdırma, ana ekrana ekleme, internetsiz açılma.
   takvim-yapragi.js günün bilgisini window.TakvimYaprak() ile verir. */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, kok = $('takvim'), not = $('tkNot');
  if (!kok || !window.TakvimYaprak) return;
  var EN = 1080, BOY = 1350;

  function satirlar(c, metin, en) {
    var s = '', l = [];
    metin.split(' ').forEach(function (k) { var d = s ? s + ' ' + k : k; if (s && c.measureText(d).width > en) { l.push(s); s = k; } else s = d; });
    if (s) l.push(s);
    return l;
  }
  /* Yazıyı verilen ene sığana kadar küçültür */
  function sigdir(c, metin, agirlik, px, aile, en) {
    do { c.font = agirlik + ' ' + px + 'px ' + aile; px -= 2; } while (px > 20 && c.measureText(metin).width > en);
  }
  function resim() {
    var y = window.TakvimYaprak(), st = getComputedStyle($('tkOn')), v = function (n) { return st.getPropertyValue('--' + n).trim(); };
    var kagit = st.backgroundColor, murekkep = st.color, vurgu = v('vurgu'), kirmizi = v('kirmizi'), baslik = v('baslik'), yazi = v('yazi');
    var rakam = getComputedStyle(document.querySelector('.tk-sayi')).color, kalin = y.mod === 'ileri' ? '400' : '800';
    var t = document.createElement('canvas'), c = t.getContext('2d');
    t.width = EN; t.height = BOY;
    function yaz(m, x, yy, agirlik, px, aile, renk, en) { sigdir(c, m, agirlik, px, aile, en || 900); c.fillStyle = renk; c.fillText(m, x, yy); }
    function cizgi(yy, kal) { c.fillStyle = murekkep; c.fillRect(90, yy, EN - 180, kal); }
    c.fillStyle = kagit; c.fillRect(0, 0, EN, BOY); c.textAlign = 'center'; c.textBaseline = 'alphabetic';
    c.fillStyle = 'rgba(0,0,0,.4)';
    for (var i = 0; i < 20; i++) { c.beginPath(); c.arc(38 + i * 52.8, 22, 7, 0, 7); c.fill(); }
    if (y.mod !== 'genc') { c.strokeStyle = murekkep; c.lineWidth = y.mod === 'ileri' ? 4 : 3; c.strokeRect(50, 62, EN - 100, BOY - 112); if (y.mod === 'ileri') { c.lineWidth = 2; c.strokeRect(60, 72, EN - 120, BOY - 132); } }
    yaz(y.ay + ' ' + y.yil, EN / 2, 150, kalin, 72, baslik, murekkep);
    cizgi(180, 4);
    function yan(x, yy, ust, sayi, alt) {
      yaz(ust, x, yy, '700', 32, yazi, murekkep, 220); yaz(String(sayi), x, yy + 68, kalin, 66, baslik, vurgu, 220); yaz(alt, x, yy + 108, '400', 30, yazi, murekkep, 220);
    }
    yan(195, 290, 'Rumi', y.rumi[0], y.rumi[1]); yan(195, 510, y.hk[0], y.hk[1], 'gün');
    yan(EN - 195, 290, 'Hicri', y.hicri[0], y.hicri[1]);
    yaz('Ay', EN - 195, 510, '700', 32, yazi, murekkep, 220); yaz(y.evre, EN - 195, 650, '400', 30, yazi, murekkep, 220);
    /* ayın evresi, yapraktaki SVG'nin aynısı */
    c.save(); c.translate(EN - 195, 568); c.scale(2.2, 2.2);
    c.beginPath(); c.arc(0, 0, 20, 0, 7); c.fillStyle = '#2c2c33'; c.fill();
    if (window.Path2D) { c.fillStyle = '#f7edcb'; c.fill(new Path2D(document.querySelector('.tk-ay .i').getAttribute('d'))); }
    c.beginPath(); c.arc(0, 0, 20, 0, 7); c.strokeStyle = murekkep; c.lineWidth = 1.5; c.stroke(); c.restore();
    c.save(); c.translate(EN / 2, 640); c.scale(1, 1.25); yaz(String(y.gun), 0, 0, kalin, 400, baslik, rakam, 440); c.restore();
    cizgi(710, 4);
    yaz(y.hafta, EN / 2, 800, kalin, 80, baslik, murekkep);
    var yy = 840;
    if (y.ozel) { c.fillStyle = kirmizi; c.fillRect(90, yy, EN - 180, 70); yaz(y.ozel, EN / 2, yy + 48, '700', 38, yazi, '#fff', 860); yy += 90; }
    cizgi(yy, 2); yy += 62;
    function metin(bas, m, px) {
      yaz(bas, EN / 2, yy, '700', 34, yazi, vurgu); yy += px + 14;
      c.font = '400 ' + px + 'px ' + yazi; c.fillStyle = murekkep;
      satirlar(c, m, 840).slice(0, 3).forEach(function (s) { c.fillText(s, EN / 2, yy); yy += px * 1.3; });
      yy += 26;
    }
    if (y.olay) metin('Tarihte bugün', y.olay[0] + ': ' + y.olay[1], 36);
    if (y.soz && yy < 1010) metin('Atasözü', y.soz, 38);
    if (y.vakitler) {
      cizgi(BOY - 262, 2);
      y.vakitAd.forEach(function (ad, k) { var x = 165 + k * 150; yaz(ad, x, BOY - 220, '700', 30, yazi, murekkep, 140); yaz(y.vakitler[k], x, BOY - 180, '400', 34, yazi, murekkep, 140); });
      yaz(y.sehir + ' namaz vakitleri (Diyanet)', EN / 2, BOY - 128, '400', 26, yazi, murekkep, 860);
    }
    yaz('sercankulcu.github.io/apps/tr/takvim-yapragi', EN / 2, BOY - 84, '700', 28, yazi, murekkep, 860);
    return t;
  }
  function dosya() {
    var y = window.TakvimYaprak(), hazir = document.fonts && document.fonts.load ? Promise.all([document.fonts.load('400 72px "Takvim Slab"', 'Ağ1'), document.fonts.ready]).catch(function () {}) : Promise.resolve();
    return hazir.then(function () {
      return new Promise(function (ok, hata) { resim().toBlob(function (b) { if (b) ok(new File([b], 'takvim-yapragi-' + y.kod + '.png', { type: 'image/png' })); else hata(new Error('resim')); }, 'image/png'); });
    });
  }
  function adres() { return location.origin + location.pathname + '#' + window.TakvimYaprak().kod; }
  function metin() {
    var y = window.TakvimYaprak(), s = [y.gun + ' ' + y.ay + ' ' + y.yil + ' ' + y.hafta + (y.ozel ? ' · ' + y.ozel : '')];
    if (y.olay) s.push('Tarihte bugün: ' + y.olay[0] + ', ' + y.olay[1]);
    if (y.soz) s.push('Atasözü: ' + y.soz);
    if (y.vakitler) s.push(y.sehir + ' namaz vakitleri: ' + y.vakitAd.map(function (ad, k) { return ad + ' ' + y.vakitler[k]; }).join(', '));
    return s.join('\n');
  }
  function indir(f) {
    var a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = f.name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    not.textContent = 'Yaprağın resmi indirildi.';
  }

  /* Paylaşma, tıklamadan hemen sonra başlamak zorunda; resim bu yüzden önceden hazırlanır */
  var hazirResim = null, sira = 0, dokunmatik = window.matchMedia && matchMedia('(pointer: coarse)').matches;
  function hazirla() {
    var n = ++sira; hazirResim = null;
    if (!dokunmatik || !navigator.canShare) return;
    setTimeout(function () { if (n === sira) dosya().then(function (f) { if (n === sira) hazirResim = f; }).catch(function () {}); }, 500);
  }
  document.addEventListener('takvim:degisti', function () { not.textContent = ''; hazirla(); });
  $('tkPaylas').addEventListener('click', function () {
    var u = adres(), m = metin() + '\n' + u, f = hazirResim, notlar = { copied: 'Metin kopyalandı.', failed: 'Metin kopyalanamadı.', url: u };
    if (f && navigator.canShare({ files: [f] })) {
      navigator.share({ files: [f], text: m }).catch(function (e) { if (e && e.name !== 'AbortError') GameShare.share(m, not, notlar); });
      return;
    }
    GameShare.share(m, not, notlar);
  });
  $('tkResim').addEventListener('click', function () { dosya().then(indir).catch(function () { not.textContent = 'Resim hazırlanamadı.'; }); });
  $('tkYazdir').addEventListener('click', function () { window.print(); });

  /* Ana ekrana ekleme: tarayıcı izin verdiğinde düğme görünür */
  var istem = null, ekle = $('tkEkle');
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); istem = e; ekle.hidden = false; });
  window.addEventListener('appinstalled', function () { istem = null; ekle.hidden = true; not.textContent = 'Takvim eklendi.'; });
  ekle.addEventListener('click', function () { if (!istem) return; istem.prompt(); istem.userChoice.then(function () { istem = null; ekle.hidden = true; }); });

  /* İlk ziyaretten sonra internetsiz de açılsın: sayfayı ve dosyalarını sitenin önbelleğine koyar */
  function sakla() {
    caches.keys().then(function (k) {
      var ad = k.filter(function (x) { return x.indexOf('my-pwa-sercan-cache-') === 0; }).pop();
      if (!ad) return;
      return caches.open(ad).then(function (o) {
        var u = [location.pathname];
        document.querySelectorAll('link[rel=stylesheet][href],script[src]').forEach(function (e) { var a = new URL(e.href || e.src, location.href); if (a.origin === location.origin) u.push(a.href); });
        return Promise.all(u.map(function (a) { return o.match(a).then(function (v) { return v || o.add(a); }).catch(function () {}); }));
      });
    }).catch(function () {});
  }
  if ('serviceWorker' in navigator && window.caches) navigator.serviceWorker.ready.then(function () { setTimeout(sakla, 1500); });
  hazirla();
})();
