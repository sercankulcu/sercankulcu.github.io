/* 2027 takvim yaprağı: günün hesapları, yaprağın çizimi, düğmeler */
(function () {
  'use strict';
  var YIL = 2027, GUN = 864e5, $ = function (i) { return document.getElementById(i); };
  var AY = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];
  var HAFTA = ['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'];
  var RUMI = ['Kânunusani', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Teşrinievvel', 'Teşrinisani', 'Kânunuevvel'];
  /* Hicri ayların ilk günleri */
  var HICRI = [['2026-12-10', 'Recep', 1448], ['2027-01-09', 'Şaban', 1448], ['2027-02-08', 'Ramazan', 1448], ['2027-03-09', 'Şevval', 1448], ['2027-04-08', 'Zilkade', 1448], ['2027-05-07', 'Zilhicce', 1448], ['2027-06-06', 'Muharrem', 1449], ['2027-07-05', 'Safer', 1449], ['2027-08-03', 'Rebiülevvel', 1449], ['2027-09-02', 'Rebiülahir', 1449], ['2027-10-01', 'Cemaziyelevvel', 1449], ['2027-10-31', 'Cemaziyelahir', 1449], ['2027-11-29', 'Recep', 1449], ['2027-12-29', 'Şaban', 1449]];
  /* 1: resmî tatil */
  var OZEL = {
    '01-01': ['Yılbaşı', 1], '01-04': ['Miraç Kandili'], '01-22': ['Berat Kandili'], '02-08': ['Ramazan başlıyor'], '03-05': ['Kadir Gecesi'],
    '03-08': ['Ramazan Bayramı arifesi'], '03-09': ['Ramazan Bayramı, 1. gün', 1], '03-10': ['Ramazan Bayramı, 2. gün', 1], '03-11': ['Ramazan Bayramı, 3. gün', 1],
    '03-18': ['Çanakkale Zaferi'], '04-23': ['Ulusal Egemenlik ve Çocuk Bayramı', 1], '05-01': ['Emek ve Dayanışma Günü', 1], '05-06': ['Hıdırellez'],
    '05-15': ['Kurban Bayramı arifesi'], '05-16': ['Kurban Bayramı, 1. gün', 1], '05-17': ['Kurban Bayramı, 2. gün', 1], '05-18': ['Kurban Bayramı, 3. gün', 1],
    '05-19': ['Gençlik ve Spor Bayramı · Kurban Bayramı, 4. gün', 1], '06-06': ['Hicri yılbaşı'], '06-15': ['Aşure Günü'], '07-15': ['Demokrasi ve Millî Birlik Günü', 1],
    '08-13': ['Mevlid Kandili'], '08-30': ['Zafer Bayramı', 1], '10-29': ['Cumhuriyet Bayramı', 1], '11-10': ["Atatürk'ü Anma Günü"], '11-24': ['Öğretmenler Günü'], '12-02': ['Regaib Kandili'], '12-24': ['Miraç Kandili']
  };
  var SEHIR = 'Adana 37 35.32,Adıyaman 37.76 38.28,Afyonkarahisar 38.76 30.54,Ağrı 39.72 43.05,Aksaray 38.37 34.03,Amasya 40.65 35.83,Ankara 39.93 32.86,Antalya 36.89 30.71,Ardahan 41.11 42.7,Artvin 41.18 41.82,Aydın 37.85 27.85,Balıkesir 39.65 27.88,Bartın 41.64 32.34,Batman 37.88 41.13,Bayburt 40.26 40.22,Bilecik 40.14 29.98,Bingöl 38.89 40.5,Bitlis 38.4 42.11,Bolu 40.74 31.61,Burdur 37.72 30.29,Bursa 40.19 29.06,Çanakkale 40.15 26.41,Çankırı 40.6 33.61,Çorum 40.55 34.95,Denizli 37.78 29.09,Diyarbakır 37.91 40.24,Düzce 40.84 31.16,Edirne 41.68 26.56,Elazığ 38.68 39.22,Erzincan 39.75 39.49,Erzurum 39.9 41.27,Eskişehir 39.78 30.52,Gaziantep 37.07 37.38,Giresun 40.91 38.39,Gümüşhane 40.46 39.48,Hakkâri 37.58 43.74,Hatay 36.2 36.16,Iğdır 39.92 44.05,Isparta 37.76 30.55,İstanbul 41.01 28.97,İzmir 38.42 27.14,Kahramanmaraş 37.58 36.93,Karabük 41.2 32.63,Karaman 37.18 33.22,Kars 40.6 43.1,Kastamonu 41.38 33.78,Kayseri 38.73 35.49,Kırıkkale 39.85 33.52,Kırklareli 41.73 27.22,Kırşehir 39.15 34.16,Kilis 36.72 37.12,Kocaeli 40.77 29.94,Konya 37.87 32.48,Kütahya 39.42 29.98,Malatya 38.35 38.31,Manisa 38.61 27.43,Mardin 37.31 40.74,Mersin 36.8 34.63,Muğla 37.22 28.36,Muş 38.73 41.49,Nevşehir 38.62 34.71,Niğde 37.97 34.68,Ordu 40.98 37.88,Osmaniye 37.07 36.25,Rize 41.02 40.52,Sakarya 40.76 30.4,Samsun 41.29 36.33,Siirt 37.93 41.94,Sinop 42.03 35.15,Sivas 39.75 37.02,Şanlıurfa 37.16 38.79,Şırnak 37.52 42.46,Tekirdağ 40.98 27.51,Tokat 40.31 36.55,Trabzon 41 39.72,Tunceli 39.11 39.55,Uşak 38.68 29.41,Van 38.49 43.38,Yalova 40.65 29.27,Yozgat 39.82 34.81,Zonguldak 41.45 31.79'.split(',').map(function (x) { var p = x.split(' '); return [p[0], +p[1], +p[2]]; });
  var MODLAR = ['genc', 'orta', 'ileri'];

  function oku(k) { try { return localStorage.getItem('pz-takvim-' + k); } catch (e) { return null; } }
  function yaz(k, v) { try { localStorage.setItem('pz-takvim-' + k, v); } catch (e) { /* kayıt kapalı */ } }
  function iki(n) { return (n < 10 ? '0' : '') + n; }
  function kod(t) { return new Date(t).toISOString().slice(0, 10); }
  function buyuk(s) { return s.toLocaleUpperCase('tr-TR'); }

  var ILK = Date.UTC(YIL, 0, 1), SON = Date.UTC(YIL, 11, 31);
  function sinir(t) { return Math.min(SON, Math.max(ILK, t)); }
  function bugun() { var d = new Date(); return sinir(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate())); }
  function adresten() { var m = /^#(2027-\d\d-\d\d)$/.exec(location.hash), t = m ? Date.parse(m[1]) : NaN; return isNaN(t) || kod(t) !== m[1] ? null : t; }

  var gun = adresten(), mod = oku('mod'), sehir = oku('sehir');
  if (gun === null) gun = bugun();
  if (MODLAR.indexOf(mod) < 0) mod = 'orta';
  if (!SEHIR.some(function (s) { return s[0] === sehir; })) sehir = 'İstanbul';

  var R = Math.PI / 180;
  function gunes(t, en, boy) {
    var n = Math.round(t / GUN + 2440588 - 2451545 + 0.0008), js = n - boy / 360, m = (357.5291 + 0.98560028 * js) % 360;
    var c = 1.9148 * Math.sin(m * R) + 0.02 * Math.sin(2 * m * R) + 0.0003 * Math.sin(3 * m * R), l = (m + c + 282.9372) % 360;
    var oe = js + 0.0053 * Math.sin(m * R) - 0.0069 * Math.sin(2 * l * R), sd = Math.sin(l * R) * Math.sin(23.4397 * R), cd = Math.sqrt(1 - sd * sd);
    var w = Math.acos((Math.sin(-0.833 * R) - Math.sin(en * R) * sd) / (Math.cos(en * R) * cd)) / R;
    function dk(x) { return Math.round((((x + 0.5 + 3 / 24) % 1 + 1) % 1) * 1440); }
    return [dk(oe - w / 360), dk(oe + w / 360)];
  }
  /* Ay ile güneşin açısal farkı, derece */
  function ayAcisi(ms) {
    var T = (ms / GUN + 2440587.5 + 0.0008 - 2451545) / 36525;
    var D = 297.8502 + 445267.1114 * T, M = (357.5291 + 35999.0503 * T) * R, A = (134.9634 + 477198.8675 * T) * R, F = (93.2721 + 483202.0175 * T) * R, d = D * R;
    var x = D + 6.289 * Math.sin(A) - 2.1 * Math.sin(M) + 1.274 * Math.sin(2 * d - A) + 0.658 * Math.sin(2 * d) + 0.214 * Math.sin(2 * A) - 0.114 * Math.sin(2 * F);
    return (x % 360 + 360) % 360;
  }
  function ay(t) {
    var a = ayAcisi(t - 3 * 36e5), b = ayAcisi(t + 21 * 36e5), o = ayAcisi(t + 18 * 36e5), ad;
    function gecti(x) { return ((x - a + 360) % 360) < ((b - a + 360) % 360); }
    ad = gecti(0) ? 'Yeni ay' : gecti(90) ? 'İlk dördün' : gecti(180) ? 'Dolunay' : gecti(270) ? 'Son dördün' : o < 90 || o > 270 ? 'Hilal' : o < 180 ? 'Büyüyen ay' : 'Küçülen ay';
    var k = Math.cos(o * R), sag = o < 180;
    return [ad, '<svg class="tk-ay" viewBox="-22 -22 44 44" aria-hidden="true"><circle r="20" class="k"/><path class="i" d="M0-20A20 20 0 0 ' + (sag ? 1 : 0) + ' 0 20A' + (Math.abs(k) * 20).toFixed(2) + ' 20 0 0 ' + ((k > 0) === sag ? 0 : 1) + ' 0-20Z"/><circle r="20" class="c"/></svg>'];
  }
  function hesap(t) {
    var d = new Date(t), g = d.getUTCDate(), a = d.getUTCMonth(), r = new Date(t - 13 * GUN), h, hk;
    HICRI.forEach(function (x) { if (Date.parse(x[0]) <= t) h = x; });
    function fark(y, m, n) { return Math.round((t - Date.UTC(y, m - 1, n)) / GUN) + 1; }
    hk = a > 10 || (a === 10 && g >= 8) ? ['Kasım', fark(YIL, 11, 8)] : a < 4 || (a === 4 && g < 6) ? ['Kasım', fark(YIL - 1, 11, 8)] : ['Hızır', fark(YIL, 5, 6)];
    return {
      g: g, a: a, hafta: d.getUTCDay(), anahtar: iki(a + 1) + '-' + iki(g), no: fark(YIL, 1, 1), hk: hk,
      hicri: [Math.round((t - Date.parse(h[0])) / GUN) + 1, h[1], h[2]],
      rumi: [r.getUTCDate(), RUMI[r.getUTCMonth()], r.getUTCFullYear() - 584 - (r.getUTCMonth() < 2 ? 1 : 0)]
    };
  }
  /* Diyanet'in 2027 vakitleri: her il ayrı dosyada, vakit başına iki harf (tools/make_prayer_times.py) */
  var VAKIT_AD = ['İmsak', 'Güneş', 'Öğle', 'İkindi', 'Akşam', 'Yatsı'], ALF = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmn', istenen = {};
  function vakitler(t) {
    var v = (window.VAKIT || {})[sehir], i = Math.round((t - ILK) / GUN) * 12;
    return v ? VAKIT_AD.map(function (_, k) { return saat(40 * ALF.indexOf(v[i + 2 * k]) + ALF.indexOf(v[i + 2 * k + 1])); }) : null;
  }
  function vakitYukle() {
    if ((window.VAKIT || {})[sehir] || istenen[sehir]) return;
    var s = document.createElement('script'), ad = sehir;
    istenen[ad] = 1;
    s.src = '/assets/js/vakit-' + YIL + '/' + ad.toLocaleLowerCase('tr-TR').replace(/[çğıöşüâ]/g, function (h) { return 'cgiosua'['çğıöşüâ'.indexOf(h)]; }) + '.js';
    s.onload = function () { if (sehir === ad) ciz(); };
    s.onerror = function () { istenen[ad] = 0; s.remove(); };
    document.head.appendChild(s);
  }
  function saat(dk) { return iki(Math.floor(dk / 60)) + '.' + iki(dk % 60); }

  function dar(s) { return '<span' + (s.length > 10 ? ' class="uzun"' : '') + '>' + s + '</span>'; }
  function onYuz(h, t) {
    var s = SEHIR.filter(function (x) { return x[0] === sehir; })[0], gs = gunes(t, s[1], s[2]), uz = gs[1] - gs[0], a = ay(t), vk = vakitler(t), oz = OZEL[h.anahtar], ic = (window.TAKVIM || {})[h.anahtar];
    var ozel = oz ? oz[0] : ic && ic.m;
    return '<div class="tk-cerceve"><p class="tk-ayad"><b>' + AY[h.a] + '</b> <span>' + YIL + '</span></p>' +
      '<div class="tk-orta"><div class="tk-yan"><p><small>Rumi</small><b>' + h.rumi[0] + '</b>' + dar(h.rumi[1]) + '<i>' + h.rumi[2] + '</i></p><p><small>' + h.hk[0] + '</small><b>' + h.hk[1] + '</b><span>gün</span></p></div>' +
      '<p class="tk-sayi' + (h.hafta === 0 || (oz && oz[1]) ? ' tatil' : '') + '">' + h.g + '</p>' +
      '<div class="tk-yan"><p><small>Hicri</small><b>' + h.hicri[0] + '</b>' + dar(h.hicri[1]) + '<i>' + h.hicri[2] + '</i></p><p class="tk-aykutu"><small>Ay</small>' + a[1] + '<span>' + a[0] + '</span></p></div></div>' +
      '<p class="tk-hafta">' + HAFTA[h.hafta] + '</p>' + (ozel ? '<p class="tk-ozel">' + ozel + '</p>' : '') +
      '<div class="tk-gunes" role="group" aria-label="' + sehir + ' namaz vakitleri">' + VAKIT_AD.map(function (ad, k) { return '<p><small>' + ad + '</small><b>' + (vk ? vk[k] : '--.--') + '</b></p>'; }).join('') + '</div>' +
      '<p class="tk-dip">' + sehir + ' · gündüz ' + Math.floor(uz / 60) + (uz % 60 ? ' saat ' + uz % 60 + ' dakika' : ' saat') + '</p><p class="tk-dip">Yılın ' + h.no + '. günü · ' + (h.no === 365 ? 'yılın son günü' : (365 - h.no) + ' gün kaldı') + '</p>' +
      '<p class="tk-dip">' + h.hk[0] + ' ' + h.hk[1] + ': halk takviminde ' + (h.hk[0] === 'Kasım' ? 'kışın ' : 'yazın ') + h.hk[1] + '. günü</p></div>';
  }
  function bolum(ad, ic, sinif) { return '<section class="' + (sinif || '') + '"><h2>' + ad + '</h2>' + ic + '</section>'; }
  /* Erbain 22 Aralık'ta başlar ve kırk gün sürer, hamsin 31 Ocak'ta başlar ve elli gün sürer */
  function mevsim() {
    var n = Math.round((gun - Date.UTC(YIL - 1, 11, 22)) / GUN) + 1, k = '', s = SEHIR.filter(function (x) { return x[0] === sehir; })[0];
    function boy(t) { var x = gunes(t, s[1], s[2]); return x[1] - x[0]; }
    if (n <= 40) k = 'Kışın en soğuk günleri sayılan erbainin ' + n + '. günü' + (n === 40 ? ', son günü. ' : '. ');
    else if (n <= 90) k = 'Erbainden sonra gelen elli günlük hamsinin ' + (n - 40) + '. günü. ';
    var f = boy(gun) - boy(ILK);
    return k + (f > 0 ? 'Gündüz, yılbaşından bu yana ' + f + ' dakika uzadı.' : '');
  }
  function arkaYuz(h) {
    var g = (window.TAKVIM || {})[h.anahtar], bas = '<p class="tk-arkabas">' + h.g + ' ' + AY[h.a] + ' ' + HAFTA[h.hafta] + '</p>';
    if (!g) return '<div class="tk-cerceve">' + bas + '<p class="tk-bos">Bu yaprağın arkası daha yazılmadı. Ocak yapraklarının arkası dolu.</p></div>';
    var P = {
      o: bolum('Tarihte bugün', '<ul>' + g.o.map(function (x) { return '<li><b>' + x[0] + '</b> ' + x[1] + '</li>'; }).join('') + '</ul>'),
      y: bolum('Günün yemeği', '<p>' + g.y.join(' · ') + '</p>'),
      ad: bolum('Bugün doğana ad', '<p><b>' + g.k[0] + '</b> (kız): ' + g.k[1] + '<br><b>' + g.e[0] + '</b> (erkek): ' + g.e[1] + '</p>'),
      a: bolum('Atasözü', '<p class="tk-soz">' + g.a + '</p>'),
      b: bolum('Bilmece', '<p>' + g.b[0] + ' <i>(' + g.b[2] + ')</i></p><details><summary>Cevabı göster</summary><b>' + g.b[1] + '</b></details>'),
      s: bolum('Eski kelime', '<p><b>' + g.s[0] + '</b>: ' + g.s[1] + '</p>'),
      n: bolum('Bu günlerde', '<p>' + mevsim() + '</p>')
    };
    var sira = { genc: 'o b s y', orta: 'o y ad a', ileri: 'o n y a' }[mod];
    return '<div class="tk-cerceve">' + bas + sira.split(' ').map(function (k) { return P[k]; }).join('') + '</div>';
  }

  /* Paylaşma ve resim için günün bilgisi (takvim-paylas.js) */
  window.TakvimYaprak = function () {
    var h = hesap(gun), oz = OZEL[h.anahtar], g = (window.TAKVIM || {})[h.anahtar];
    return { kod: kod(gun), mod: mod, sehir: sehir, gun: h.g, ay: AY[h.a], yil: YIL, hafta: HAFTA[h.hafta], rumi: h.rumi, hicri: h.hicri, hk: h.hk, evre: ay(gun)[0], vakitler: vakitler(gun), vakitAd: VAKIT_AD, ozel: oz ? oz[0] : g && g.m || '', olay: g && g.o[0], soz: g && g.a };
  };

  var kok = $('takvim'), masa = $('tkMasa'), on = $('tkOn'), arka = $('tkArka'), sec = $('tkSehir'), sakin = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function ciz() {
    var h = hesap(gun);
    kok.setAttribute('data-mod', mod); kok.setAttribute('data-gun', h.hafta);
    on.innerHTML = onYuz(h, gun); arka.innerHTML = arkaYuz(h);
    $('tkTarih').value = kod(gun); $('tkGeri').disabled = gun <= ILK; $('tkIleri').disabled = gun >= SON; $('tkBugun').disabled = gun === bugun();
    Array.prototype.forEach.call(kok.querySelectorAll('[data-sec]'), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-sec') === mod)); });
    document.dispatchEvent(new Event('takvim:degisti'));
  }
  function git(t, kopar) {
    t = sinir(t); if (t === gun) return;
    if (kopar && !sakin && on.animate) {
      var k = on.cloneNode(true); k.removeAttribute('id'); k.removeAttribute('aria-live'); k.setAttribute('aria-hidden', 'true'); k.classList.add('tk-dusen');
      k.style.left = on.offsetLeft + 'px'; k.style.top = on.offsetTop + 'px'; k.style.width = on.offsetWidth + 'px'; k.style.height = on.offsetHeight + 'px';
      if (on.offsetWidth) { masa.appendChild(k); k.animate([{ transform: 'none', opacity: 1 }, { transform: 'translate(-4%,3%) rotate(-5deg)', opacity: 1, offset: .35 }, { transform: 'translate(-16%,45%) rotate(-16deg)', opacity: 0 }], { duration: 520, easing: 'ease-in' }).onfinish = function () { k.remove(); }; }
    }
    gun = t; masa.classList.remove('cevrik'); dugme(); ciz();
    try { history.replaceState(null, '', gun === bugun() ? location.pathname + location.search : '#' + kod(gun)); } catch (e) { /* adres yazılamadı */ }
  }
  function dugme() { var c = masa.classList.contains('cevrik'); $('tkCevir').textContent = c ? 'Önünü çevir' : 'Arkasını çevir'; }

  SEHIR.forEach(function (s) { var o = document.createElement('option'); o.textContent = s[0]; sec.appendChild(o); });
  sec.value = sehir;
  sec.addEventListener('change', function () { sehir = sec.value; yaz('sehir', sehir); ciz(); vakitYukle(); });
  kok.addEventListener('click', function (e) { var b = e.target.closest('[data-sec]'); if (b) { mod = b.getAttribute('data-sec'); yaz('mod', mod); ciz(); } });
  $('tkGeri').addEventListener('click', function () { git(gun - GUN); });
  $('tkIleri').addEventListener('click', function () { git(gun + GUN, true); });
  $('tkBugun').addEventListener('click', function () { git(bugun()); });
  $('tkTarih').addEventListener('change', function () { var t = Date.parse(this.value); if (isNaN(t)) ciz(); else { git(t); ciz(); } });
  $('tkCevir').addEventListener('click', function () { masa.classList.toggle('cevrik'); dugme(); });
  window.addEventListener('hashchange', function () { var t = adresten(); if (t !== null) git(t); });
  /* Sayfa açık kaldıysa gece yarısından sonra yeni güne geçer */
  var sonBugun = bugun();
  function yeniGun() { var b = bugun(); if (!document.hidden && b !== sonBugun) { if (gun === sonBugun) git(b); sonBugun = b; ciz(); } }
  document.addEventListener('visibilitychange', yeniGun);
  setInterval(yeniGun, 30000);
  /* Ok tuşları ve telefonda yana kaydırma */
  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.altKey || e.metaKey || e.shiftKey || /^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName) || document.querySelector('.gs-menu')) return;
    if (e.key === 'ArrowRight') git(gun + GUN, true); else if (e.key === 'ArrowLeft') git(gun - GUN);
  });
  var bx = null, by = 0;
  masa.addEventListener('touchstart', function (e) { bx = e.touches.length === 1 ? e.touches[0].clientX : null; by = e.touches[0].clientY; }, { passive: true });
  masa.addEventListener('touchend', function (e) {
    if (bx === null) return;
    var x = e.changedTouches[0].clientX - bx, y = e.changedTouches[0].clientY - by; bx = null;
    if (Math.abs(x) > 60 && Math.abs(x) > 2 * Math.abs(y)) { if (x < 0) git(gun + GUN, true); else git(gun - GUN); }
  }, { passive: true });
  ciz();
  vakitYukle();
})();
