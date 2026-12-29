# -*- coding: utf-8 -*-
"""Programming with Python dersinin sayfalarini yazar (files/python/...).

    PYTHONUTF8=1 python tools/python_course/make_course.py        # yazili butun bolumler
    PYTHONUTF8=1 python tools/python_course/make_course.py 1 2    # yalniz verilen bolumler

Kaynak: tr/bNN.py ve en/bNN.py (OZET, KONULAR, SUNUM, NOT, SORULAR). Uretilen HTML elle duzenlenmez.
Kod parcalari sayfa yazilirken gercekten calistirilir; cikti ve adim adim izleme oradan gelir:

    [[py]]kod[[/py]]                 kod + ciktisi (notta "Calistir" dugmesiyle)
    [[py girdi="Ada|20"]]...         input() yanitlari, | ile ayrilir
    [[py hata]]...                   hata iletisiyle bitmesi beklenen kod
    [[py yalniz]]...                 yalniz kod, cikti gosterilmez (yine calistirilir)
    [[py grafik="aciklama"]]...      Matplotlib grafigi de sayfaya konur (files/python/grafik/)
    [[repl]]satirlar[[/repl]]        etkilesimli kabuk: her satir >>> ile, sonucu altinda
    [[iz]]kod[[/iz]]                 sunumda adim adim izleme; satir sonundaki "#: not" adimin notudur
    [[akis]]a > b > c[[/akis]]       ok ile baglanan kutular (SVG)
"""
import contextlib, hashlib, html, importlib.util, io, json, keyword, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, 'files', 'python')
DERS = {'tr': 'Python ile Programlama', 'en': 'Programming with Python'}
OG = 'https://sercankulcu.github.io/images/og/programming-with-python.jpg'
BOLUM = [  # no, TR ad, TR dosya, EN ad, EN dosya
    (1, 'Python\'a Giriş ve İlk Program', 'Pythona_Giris_ve_Ilk_Program', 'Introduction and First Program', 'Introduction_and_First_Program'),
    (2, 'Değişkenler, Tipler ve İfadeler', 'Degiskenler_Tipler_ve_Ifadeler', 'Variables, Types and Expressions', 'Variables_Types_and_Expressions'),
    (3, 'Karar Yapıları', 'Karar_Yapilari', 'Making Decisions', 'Making_Decisions'),
    (4, 'Döngüler', 'Donguler', 'Loops', 'Loops'),
    (5, 'Fonksiyonlar', 'Fonksiyonlar', 'Functions', 'Functions'),
    (6, 'Dizgiler', 'Dizgiler', 'Strings', 'Strings'),
    (7, 'Listeler ve Demetler', 'Listeler_ve_Demetler', 'Lists and Tuples', 'Lists_and_Tuples'),
    (8, 'Sözlükler ve Kümeler', 'Sozlukler_ve_Kumeler', 'Dictionaries and Sets', 'Dictionaries_and_Sets'),
    (9, 'Dosyalar ve İstisnalar', 'Dosyalar_ve_Istisnalar', 'Files and Exceptions', 'Files_and_Exceptions'),
    (10, 'Modüller ve Standart Kütüphane', 'Moduller_ve_Standart_Kutuphane', 'Modules and the Standard Library', 'Modules_and_the_Standard_Library'),
    (11, 'Sınıflar ve Nesneler', 'Siniflar_ve_Nesneler', 'Classes and Objects', 'Classes_and_Objects'),
    (12, 'Özyineleme ve Algoritmalar', 'Ozyineleme_ve_Algoritmalar', 'Recursion and Algorithms', 'Recursion_and_Algorithms'),
    (13, 'NumPy ile Sayısal Hesaplama', 'NumPy_ile_Sayisal_Hesaplama', 'Numerical Computing with NumPy', 'Numerical_Computing_with_NumPy'),
    (14, 'Veri Analizi ve Grafikler', 'Veri_Analizi_ve_Grafikler', 'Data Analysis and Charts', 'Data_Analysis_and_Charts'),
]
Y = {  # arayuz yazilari
    'tr': dict(bolum='Bölüm', sunum='Sunum', soru='Çalışma Soruları', not_='Ders Notu', cikti='Çıktı', ozet='Özet', son='Son',
               okul='Sercan KÜLCÜ · Giresun Üniversitesi · Bilgisayar Mühendisliği', hak='Sercan KÜLCÜ, Tüm hakları saklıdır.',
               onceki='Önceki slayt', sonraki='Sonraki slayt', git='Slayta git', tam='Tam ekran', rol='sunum', cevap='Cevabı göster', cvp='Cevap',
               mc='Çoktan Seçmeli', klasik='Klasik Soru', kod='Kod Okuma', iz='Adım Adım Çalıştırma', icerik='Bölüm içeriği', sorukonu='Soruların konuları',
               siradaki='Sonraki sunum', ciktilar='Öğrenme çıktıları', icindekiler='İçindekiler', ilgili='İlgili bağlantılar', sayfalar='İlgili sayfalar',
               dene='Kendini dene', kaynak='Kaynaklar', nothak='© Sercan Külcü. Tüm hakları saklıdır.', anlatim='Konu anlatımı'),
    'en': dict(bolum='Chapter', sunum='Slides', soru='Study Questions', not_='Lecture Notes', cikti='Output', ozet='Summary', son='The End',
               okul='Sercan KÜLCÜ · Giresun University · Computer Engineering', hak='Sercan KÜLCÜ, All rights reserved.',
               onceki='Previous slide', sonraki='Next slide', git='Go to slide', tam='Full screen', rol='slides', cevap='Show the answer', cvp='Answer',
               mc='Multiple Choice', klasik='Classic Question', kod='Output Question', iz='Step by Step', icerik='Topics', sorukonu='Question topics',
               siradaki='Next', ciktilar='Learning outcomes', icindekiler='Contents', ilgili='Related links', sayfalar='Related pages',
               dene='Test yourself', kaynak='References', nothak='© Sercan Külcü. All rights reserved.', anlatim='Lecture'),
}
esc = lambda s: html.escape(s, quote=False)


# ---------- kodu calistirma ----------
GIRIS = '''import builtins, sys, runpy
_g = iter(%r)
def _al(m=""):
    print(m, end="")
    try: s = next(_g)
    except StopIteration: raise EOFError("EOF when reading a line")
    print(s); return s
builtins.input = _al
sys.argv = ["program.py"]
runpy.run_path("program.py", run_name="__main__")
if "matplotlib.pyplot" in sys.modules:
    import matplotlib.pyplot as plt
    if plt.get_fignums(): plt.savefig("grafik.png")
'''
MPLRC = 'backend: Agg\nfigure.figsize: 6.4, 3.8\nfigure.dpi: 120\nsavefig.dpi: 120\nsavefig.bbox: tight\n'  # isci.js ile ayni
GRAFIK = set()


def calistir(kod, girdi=None, hata=False, grafik=False):
    """Ayni kod bu bilgisayarda bir kez calistirilir; sonucu gecici klasorde saklanir (--yeniden hepsini calistirir)."""
    ad = hashlib.md5(repr((GIRIS, MPLRC, kod, girdi, hata, grafik)).encode()).hexdigest()
    yer = os.path.join(tempfile.gettempdir(), 'python_course_%d%d' % sys.version_info[:2], ad + '.json')
    if '--yeniden' not in sys.argv and os.path.exists(yer):
        with open(yer, encoding='utf8') as f:
            s = json.load(f)
        if not grafik:
            return s
        if os.path.exists(os.path.join(OUT, 'grafik', s[1])):
            GRAFIK.add(s[1]); return s
    s = calistir_(kod, girdi, hata, grafik)
    os.makedirs(os.path.dirname(yer), exist_ok=True)
    with open(yer, 'w', encoding='utf8') as f:
        json.dump(s, f)
    return s


def calistir_(kod, girdi, hata, grafik):
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, 'program.py'), 'w', encoding='utf8') as f:
            f.write(kod + '\n')
        if 'matplotlib' in kod:
            with open(os.path.join(d, 'matplotlibrc'), 'w') as f:
                f.write(MPLRC)
            girdi = girdi or []
        komut = ['-c', GIRIS % girdi] if girdi is not None else ['program.py']
        r = subprocess.run([sys.executable, '-X', 'utf8', *komut], cwd=d, capture_output=True, text=True, encoding='utf8', timeout=60,
                           env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', NO_COLOR='1', PYTHON_COLORS='0'))
        if (r.returncode != 0) != hata:
            sys.exit('Beklenmeyen sonuc (hata=%s):\n%s\n---\n%s%s' % (hata, kod, r.stdout, r.stderr))
        if grafik:
            from PIL import Image
            ad = hashlib.md5(kod.encode()).hexdigest()[:12] + '.webp'; os.makedirs(os.path.join(OUT, 'grafik'), exist_ok=True)
            im = Image.open(os.path.join(d, 'grafik.png')).convert('RGB'); GRAFIK.add(ad)
            im.save(os.path.join(OUT, 'grafik', ad), quality=88, method=6)
            return r.stdout.rstrip('\n'), ad, im.size
        t = re.sub(r'File ".*?[\\/]tmp\w+[\\/](\w+\.py)"', r'File "\1"', r.stdout + r.stderr)
        return re.sub(r'File ".*?program\.py"', 'File "program.py"', t).rstrip('\n')


def izle(kod):
    """Her satirdan sonraki degiskenler ve cikti. Doner: [(satir, degiskenler, cikti, yigin)]"""
    adimlar, buf, bekleyen = [], io.StringIO(), []

    def durum(fr):
        ortam, yigin = fr.f_locals, []
        f = fr
        while f and f.f_code.co_filename == '<iz>':
            yigin.insert(0, 'main' if f.f_code.co_name == '<module>' else f.f_code.co_name); f = f.f_back
        v = '; '.join('%s=%s' % (k, repr(x)) for k, x in ortam.items() if not k.startswith('__') and not callable(x) and not hasattr(x, '__spec__'))
        return v, buf.getvalue(), ' | '.join(yigin)

    def iz(fr, olay, arg):
        if fr.f_code.co_filename != '<iz>':
            return None
        if olay in ('line', 'return'):
            if bekleyen:
                adimlar.append((bekleyen.pop(), *durum(fr)))
            if olay == 'line':
                bekleyen.append(fr.f_lineno)
        return iz

    c = compile(kod, '<iz>', 'exec')
    with contextlib.redirect_stdout(buf):
        sys.settrace(iz)
        try:
            exec(c, {'__name__': '__main__'})
        finally:
            sys.settrace(None)
    return adimlar


# ---------- renklendirme ----------
PARCA = re.compile(r'(?P<cm>\#[^\n]*)|(?P<st>[rbfRBF]{0,2}(?:"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'))|(?P<ad>[^\W\d]\w*)|(?P<diger>[\s\S])')


def renk(kod):
    o = []
    for m in PARCA.finditer(kod):
        t = m.group(0)
        if m.lastgroup in ('cm', 'st'):
            o.append('<span class="%s">%s</span>' % (m.lastgroup, esc(t)))
        elif m.lastgroup == 'ad' and keyword.iskeyword(t):
            o.append('<span class="kw">%s</span>' % t)
        else:
            o.append(esc(t))
    return ''.join(o)


def akis(metin):
    ad = [x.strip() for x in metin.split('>')]
    w, gap = 150, 46
    W = len(ad) * w + (len(ad) - 1) * gap + 4
    p = []
    for i, a in enumerate(ad):
        x = 2 + i * (w + gap); ust, _, alt = a.partition('/')
        p.append('<rect class="box" x="%d" y="10" width="%d" height="64" rx="8"/>' % (x, w))
        p.append('<text class="lbl" x="%d" y="%d" text-anchor="middle">%s</text>' % (x + w // 2, 38 if alt else 47, esc(ust.strip())))
        if alt:
            p.append('<text class="txt" style="font-size:12.5px" x="%d" y="59" text-anchor="middle">%s</text>' % (x + w // 2, esc(alt.strip())))
        if i:
            p.append('<path class="line" d="M%d 42h%d"/><path class="ah" d="M%d 36l10 6l-10 6z"/>' % (x - gap + 4, gap - 16, x - 12))
    return '<svg class="ds-svg" viewBox="0 0 %d 84" role="img" aria-label="%s" style="display:block;margin:0 auto;max-width:%dpx;width:100%%;height:auto">%s</svg>' % (
        W, html.escape(' → '.join(a.replace('/', ': ') for a in ad)), W, ''.join(p))


# ---------- [[...]] isaretleri ----------
def isle(t, dil, tur):
    y = Y[dil]

    def py(m):
        ozellik, kod = m.group(1) or '', m.group(2).strip('\n')
        g = re.search(r'girdi="([^"]*)"', ozellik); girdi = g.group(1).split('|') if g else None
        g = re.search(r'grafik="([^"]*)"', ozellik); resim = ''
        if g:
            cikti, dosya, (en, boy) = calistir(kod, girdi, grafik=True)
            resim = '<img class="py-grafik" src="../grafik/%s" width="%d" height="%d" alt="%s" loading="lazy">' % (dosya, en, boy, html.escape(g.group(1)))
        else:
            cikti = calistir(kod, girdi, 'hata' in ozellik.split())
        goster = cikti and 'yalniz' not in ozellik.split()
        if tur == 'not':
            s = '<div class="py-kod"%s><pre class="nt-code"><code>%s</code></pre>' % (
                ' data-girdi="%s"' % html.escape('\n'.join(girdi)).replace('\n', '&#10;') if girdi else '', renk(kod))
            if goster or resim:
                s += '<div class="py-cikti"><span class="py-cikti__ad">%s</span><pre>%s</pre>%s</div>' % (y['cikti'], esc(cikti), resim)
            return s + '</div>'
        s = '<pre class="is-tight">%s</pre>' % renk(kod)
        if goster:
            s += '<pre class="is-tight py-out" aria-label="%s">%s</pre>' % (y['cikti'], esc(cikti))
        if resim:
            return '<div class="py-cols py-cols--grafik"><div>%s</div><div>%s</div></div>' % (s, resim) if 'yan' in ozellik.split() else s + resim
        return s

    def repl(m):
        satir, o = m.group(1).strip('\n').split('\n'), []
        ortam = {}
        for s in satir:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                try:
                    v = eval(s, ortam)
                    if v is not None:
                        print(repr(v))
                except SyntaxError:
                    exec(s, ortam)
            o.append('<span class="ps">&gt;&gt;&gt;</span> ' + renk(s))
            if buf.getvalue():
                o.append(esc(buf.getvalue().rstrip('\n')))
        return '<pre class="%s">%s</pre>' % ('nt-code' if tur == 'not' else 'is-tight', '\n'.join(o))

    def iz(m):
        satir = m.group(1).strip('\n').split('\n'); notlar = {}
        for i, s in enumerate(satir, 1):
            if '#:' in s:
                s, n = s.split('#:', 1); satir[i - 1] = s.rstrip(); notlar[i] = n.strip()
        kod = '\n'.join(satir); adim = izle(kod); yigin = any(' | ' in a[3] for a in adim)
        o = ['<div class="ds-trace dsq-tr">', '<div class="ds-deck__steps">', '<div class="ds-deck__step" data-line="" data-vars="" data-out=""></div>']
        for no, v, c, st in adim:
            q = lambda s: html.escape(s.rstrip('\n')).replace('\n', '&#10;')
            o.append('<div class="ds-deck__step" data-line="%d" data-vars="%s" data-out="%s"%s>%s</div>' % (
                no, q(v), q(c), ' data-stack="%s"' % st if yigin else '', '<p class="ds-deck__stepnote">%s</p>' % notlar[no] if no in notlar else ''))
        o += ['</div>', '<pre class="ds-trace__code">%s</pre>' % renk(kod),
              '<div class="ds-trace__col">%s<div class="ds-trace__vars"></div><div class="ds-trace__out"></div></div></div>' % ('<div class="ds-trace__stack"></div>' if yigin else '')]
        return '\n'.join(o)

    t = re.sub(r'\[\[py([^\]]*)\]\](.*?)\[\[/py\]\]', py, t, flags=re.S)
    t = re.sub(r'\[\[repl\]\](.*?)\[\[/repl\]\]', repl, t, flags=re.S)
    t = re.sub(r'\[\[iz\]\](.*?)\[\[/iz\]\]', iz, t, flags=re.S)
    t = re.sub(r'\[\[akis\]\](.*?)\[\[/akis\]\]', lambda m: akis(m.group(1)), t, flags=re.S)
    k = re.search(r'\[\[/?(py|repl|iz|akis)\b.{0,60}', t)
    if k:
        sys.exit('Islenmemis isaret: ' + k.group(0))
    return t


# ---------- sayfa parcalari ----------
def guard():
    s = open(os.path.join(REPO, 'files', 'algorithms', 'notlar', sorted(os.listdir(os.path.join(REPO, 'files', 'algorithms', 'notlar')))[0]), encoding='utf8').read()
    return re.search(r'<!-- ds-guard:begin -->.*?<!-- ds-guard:end -->', s, re.S).group(0)


def yol(dil, no, tur):
    b = BOLUM[no - 1]
    if dil == 'tr':
        return ('notlar/' if tur == 'not' else 'sunumlar/') + 'Bolum_%02d_%s%s.html' % (no, b[2], {'sunum': '', 'soru': '_Calisma_Sorulari', 'not': '_Ders_Notu'}[tur])
    return ('notes/' if tur == 'not' else 'slides/') + 'Chapter_%02d_%s%s.html' % (no, b[4], {'sunum': '', 'soru': '_Study_Questions', 'not': '_Lecture_Notes'}[tur])


def ad(dil, no):
    return '%s %d: %s' % (Y[dil]['bolum'], no, BOLUM[no - 1][1 if dil == 'tr' else 3])


def onbilgi(dil, no, tur, ozet):
    y = Y[dil]; a = ad(dil, no)
    baslik = {'sunum': a, 'soru': a + ': ' + y['soru'], 'not': a + ' — ' + y['not_']}[tur]
    seo = a + ' · ' + DERS[dil] + ' ' + {'sunum': 'Sunumu' if dil == 'tr' else 'Slides', 'soru': y['soru'], 'not': y['not_']}[tur]
    return '''---
layout: without-sidebar
title: "%s"
permalink: /files/python/%s
excerpt: "%s"
lang: %s
seo_title: "%s"
og_image: %s
hreflang:
  tr: /files/python/%s
  en: /files/python/%s
resource: "%s"
course:
  name: "%s"
  url: "/teaching/programming-with-python/?lang=%s"
---

%s
''' % (baslik, yol(dil, no, tur), ozet, dil, seo, OG, yol('tr', no, tur), yol('en', no, tur),
       {'sunum': 'Presentation', 'soru': 'Practice questions', 'not': 'Lecture notes'}[tur], DERS[dil], dil, guard())


STIL = '''<link rel="stylesheet" href="../slides/deck/deck.css">
<link rel="stylesheet" href="../slides/deck/python.css">
'''


def deste(dil, no, baslik, altbaslik, konular, slaytlar, son, soru=False):
    y = Y[dil]
    o = ['''
<div class="ds-deck" id="ds-deck" lang="%s">
  <div role="region" class="ds-deck__screen" id="ds-deck-screen" tabindex="0" aria-roledescription="%s" aria-label="%s">
    <div class="ds-deck__stage" id="ds-deck-stage">
      <div class="ds-deck__progress" aria-hidden="true"><span id="ds-deck-progress"></span></div>

      <div class="ds-deck__viewport" aria-live="polite">

<section class="ds-deck__slide ds-deck__slide--title" data-title="%s" data-section="">
  <h1>%s</h1>
  <div class="ds-deck__subtitle">%s</div>
  <div role="group" class="ds-deck__agenda" aria-label="%s">%s</div>
  <small>%s</small>
</section>
''' % (dil, y['rol'], html.escape(baslik), html.escape(baslik), ad(dil, no), altbaslik, y['sorukonu' if soru else 'icerik'], ''.join('<span>%s</span>' % k for k in konular), y['okul'])]
    for bolum, bas, ust, govde in slaytlar:
        o.append('''
<section class="ds-deck__slide" data-title="%s" data-section="%s">
  <p class="ds-deck__kicker">%s</p>
  <h2>%s</h2>
%s
</section>
''' % (html.escape(re.sub('<[^>]+>', '', bas)), html.escape(bolum), ust, bas, govde.strip('\n')))
    o.append('''
<section class="ds-deck__slide ds-deck__slide--title" data-title="%s" data-section="">
  <h1>%s</h1>
  <div class="ds-deck__subtitle">%s</div>
  <small>%s</small>
</section>

      </div>

      <div class="ds-deck__bar">
        <button class="ds-deck__button" type="button" id="ds-deck-prev" aria-label="%s">←</button>
        <span class="ds-deck__counter" id="ds-deck-counter">1 / 1</span>
        <button class="ds-deck__button" type="button" id="ds-deck-next" aria-label="%s">→</button>
        <span class="ds-deck__section" id="ds-deck-section">%s</span>
        <select class="ds-deck__select" id="ds-deck-jump" aria-label="%s"></select>
        <button class="ds-deck__button" type="button" id="ds-deck-full" aria-label="%s">⛶</button>
      </div>
    </div>
  </div>
</div>

<script src="../slides/deck/deck.js"></script>
''' % (y['son'], y['son'], ad(dil, no) + (': ' + y['soru'] if soru else ''), son, y['onceki'], y['sonraki'], y['hak'], y['git'], y['tam']))
    return ''.join(o)


def soru_slayti(dil, i, s):
    y = Y[dil]; tur = s['tur']
    if tur == 'mc':
        g = '<div class="dsq-mc">%s<div class="dsq-opts">%s</div><p class="dsq-why">%s</p></div>' % (
            s['soru'], ''.join('<button type="button" class="dsq-opt"%s><b>%s)</b><span>%s</span></button>' % (' data-ok' if k == s['dogru'] else '', 'ABCDE'[k], x) for k, x in enumerate(s['sik'])), s['neden'])
    elif tur == 'iz':
        g = s['soru'] + s['kod']
    else:
        cvp = '<details class="ds-deck__answers"><summary>%s</summary>%s</details>' % (y['cevap'], s['cevap'])
        g = '<div class="ds-deck__two dsq-two"><div>%s</div>%s</div>' % (s['soru'], cvp) if s.get('yan') else s['soru'] + cvp
    n = '%s %d: %s' % ('Soru' if dil == 'tr' else 'Question', i, s['ad'])
    return (s['konu'], n, y[tur] + ' · ' + s['konu'], isle(g, dil, 'sunum'))


def not_sayfasi(dil, no, m, var):
    y = Y[dil]; toc, govde = [], []
    for i, (bas, metin) in enumerate(m.NOT, 1):
        alt = []

        def h3(k):
            alt.append(k.group(1)); n = len(alt)
            return '<h3 id="s%d-%d-%d"><span class="nt-num">%d.%d.%d</span>%s</h3>' % (no, i, n, no, i, n, k.group(1))
        metin = re.sub(r'<h3>(.*?)</h3>', h3, metin)
        toc.append('<li><a href="#s%d-%d">%d.%d %s</a>%s</li>' % (no, i, no, i, bas, '<ol>%s</ol>' % ''.join(
            '<li><a href="#s%d-%d-%d">%d.%d.%d %s</a></li>' % (no, i, k, no, i, k, a) for k, a in enumerate(alt, 1)) if alt else ''))
        govde.append('<h2 id="s%d-%d"><span class="nt-num">%d.%d</span>%s</h2>\n%s' % (no, i, no, i, bas, isle(metin.strip('\n'), dil, 'not')))
    n = len(m.NOT)
    for ek, (bas, ic) in enumerate(((y['dene'], '<ol class="nt-quiz">%s</ol>' % ''.join('<li>%s<details><summary>%s</summary>%s</details></li>' % (isle(s, dil, 'not'), y['cvp'], isle(c, dil, 'not')) for s, c in m.DENE)),
                                    (y['kaynak'], '<ol class="nt-refs">%s</ol>' % ''.join('<li>%s</li>' % k for k in m.KAYNAK))), n + 1):
        toc.append('<li><a href="#s%d-%d">%d.%d %s</a></li>' % (no, ek, no, ek, bas))
        govde.append('<h2 id="s%d-%d"><span class="nt-num">%d.%d</span>%s</h2>\n%s' % (no, ek, no, ek, bas, ic))
    bag = [(yol(dil, no, 'sunum'), y['sunum']), (yol(dil, no, 'soru'), y['soru'].capitalize())]
    kod = '''<link rel="stylesheet" href="../notlar/notlar.css">
<link rel="stylesheet" href="../slides/deck/python.css">

<article class="ds-notes" id="ds-notes" lang="%s">
<header class="nt-head">
  <p class="nt-kicker">%s · %s</p>
  <h1>%s</h1>
  <p class="nt-lead">%s</p>
  <ul class="nt-links" aria-label="%s">%s</ul>
</header>

<section class="nt-goals" aria-labelledby="ciktilar">
  <h2 id="ciktilar">%s</h2>
  <dl>%s</dl>
</section>

<nav class="nt-toc" aria-labelledby="icindekiler">
  <h2 id="icindekiler">%s</h2>
  <ol>%s</ol>
</nav>

%s

<p class="nt-foot">%s: %s · %s</p>
</article>

<script src="../slides/deck/not.js"></script>
<script src="../slides/deck/calistir.js"></script>
''' % (dil, DERS[dil], y['not_'], ad(dil, no), m.GIRIS, y['ilgili'], ''.join('<li><a href="../%s">%s</a></li>' % b for b in bag),
       y['ciktilar'], ''.join('<dt>%s</dt><dd>%s</dd>' % c for c in m.CIKTILAR), y['icindekiler'], '\n'.join(toc), '\n\n'.join(govde),
       y['sayfalar'], ' · '.join('<a href="../%s">%s</a>' % b for b in bag), y['nothak'])
    return kod


def yaz(yolu, metin):
    metin = re.sub(r'\{(?=[{%#])', '&#123;', metin)
    p = os.path.join(OUT, yolu); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf8', newline='\n') as f:
        f.write(metin)
    print(yolu, len(metin) // 1024, 'KB')


def yukle(dil, no):
    p = os.path.join(HERE, dil, 'b%02d.py' % no)
    if not os.path.exists(p):
        return None
    s = importlib.util.spec_from_file_location('%s%02d' % (dil, no), p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def main():
    sys.dont_write_bytecode = True
    istenen = [int(x) for x in sys.argv[1:] if x.isdigit()] or range(1, 15)
    var = [n for n in range(1, 15) if all(os.path.exists(os.path.join(HERE, d, 'b%02d.py' % n)) for d in ('tr', 'en'))]
    for no in istenen:
        if no not in var:
            continue
        for dil in ('tr', 'en'):
            m = yukle(dil, no); y = Y[dil]
            slayt = [(b, h, b if not u else b + ' · ' + u, isle(g, dil, 'sunum')) for b, h, u, g in m.SUNUM]
            dosya = lambda t: yol(dil, no, t).split('/')[1]
            nt = '../' + yol(dil, no, 'not')
            son = ('%s: <a href="%s">%s</a> · ' % (y['siradaki'], yol(dil, no + 1, 'sunum').split('/')[1], ad(dil, no + 1)) if no + 1 in var else '') + \
                '<a href="%s">%s</a> · <a href="%s">%s</a>' % (nt, y['not_'].capitalize(), dosya('soru'), y['soru'].capitalize())
            yaz(yol(dil, no, 'sunum'), onbilgi(dil, no, 'sunum', m.OZET['sunum']) + STIL + deste(dil, no, ad(dil, no), DERS[dil], m.KONULAR, slayt, son))
            yaz(yol(dil, no, 'not'), onbilgi(dil, no, 'not', m.OZET['not']) + not_sayfasi(dil, no, m, var))
            ss = [soru_slayti(dil, i, s) for i, s in enumerate(m.SORULAR, 1)]
            yaz(yol(dil, no, 'soru'), onbilgi(dil, no, 'soru', m.OZET['soru']) + STIL + deste(
                dil, no, ad(dil, no) + ': ' + y['soru'], y['soru'], list(dict.fromkeys(s['konu'] for s in m.SORULAR)), ss,
                '%s: <a href="%s">%s</a>' % (y['anlatim'], dosya('sunum'), ad(dil, no)), True) + '<script src="../slides/deck/calisma.js"></script>\n')
    if not [x for x in sys.argv[1:] if x.isdigit()] and os.path.isdir(os.path.join(OUT, 'grafik')):
        for f in set(os.listdir(os.path.join(OUT, 'grafik'))) - GRAFIK:
            os.remove(os.path.join(OUT, 'grafik', f))


if __name__ == '__main__':
    main()
