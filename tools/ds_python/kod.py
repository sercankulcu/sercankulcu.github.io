# -*- coding: utf-8 -*-
"""Python ile Veri Yapilari: sayfalardaki Python kodunu denetler, renklendirir, calistirir ve ciktisini yerine yazar.

    PYTHONUTF8=1 python tools/ds_python/kod.py [NN ...] [--yeniden]

Sayfa HTML'i elle yazilir; asagidaki isaretli kutularin yalniz kodu elle duzenlenir, renk ve cikti bu betikten gelir.
Kod duz metin yazilabilir (&lt; &gt; &amp; kacisli). Betik iki kez calisinca fark uretmez.

Ders notu:
  <div class="py-kod" id="kod-yigin"><pre class="nt-code"><code>...</code></pre></div>    calisir, ogrenci de calistirir
     data-once="kod-yigin kod-dugum"   once bu kutularin kodu sessizce calisir (tarayicida da)
     data-hata      kod bilerek hata verir      data-gizli   cikti yazilmaz      data-girdi="a&#10;b"  input yanitlari
     data-degisken  cikti her seferinde degisir (sure olcumu); sayfadaki cikti elle yazilir
Sunum, soru ve kisa parcalar:
  <pre data-py>...</pre>               yalniz yazim denetlenir ve renklenir (class="nt-code" ve ds-trace__code de olur)
  <pre data-py="calis">...</pre>       calisir; ciktisi hemen altina <pre class="py-out"> olarak yazilir
  <pre data-py="sinav" data-cikti="2 7">   calisir; cikti data-cikti ile ayni degilse hata verir (satirlar &#10; ile)
     data-once burada once ayni sayfada, sonra bolumun ders notunda aranir.
Sonunda Java'dan kalmis gorunen yerleri "KALAN" diye listeler.
"""
import ast
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, 'files', 'ds_python')
sys.path.insert(0, os.path.join(REPO, 'tools', 'python_course'))
sys.dont_write_bytecode = True
from make_course import esc, renk  # noqa: E402

KOSUCU = '''import builtins, contextlib, io, sys, traceback
once, kod, girdi = %r, %r, %r
_g = iter(girdi)
def _al(m=""):
    print(m, end="")
    try: s = next(_g)
    except StopIteration: raise EOFError("EOF when reading a line") from None
    print(s); return s
builtins.input = _al
g = {"__name__": "__main__", "__file__": "program.py"}
with contextlib.redirect_stdout(io.StringIO()):
    for o in once: exec(compile(o, "once.py", "exec"), g)
try:
    exec(compile(kod, "program.py", "exec"), g)
except BaseException as e:
    sys.stdout.flush()
    sys.stderr.write("".join(traceback.format_exception(type(e), e, e.__traceback__.tb_next)))
    sys.exit(1)
'''
JAVA = re.compile(r'\b(Java|JVM|JDK|JUnit|Javadoc|null|NullPointer\w*|ArrayList|LinkedList|ArrayDeque|HashMap|HashSet|TreeMap|TreeSet|PriorityQueue|Iterator&lt;|Comparable|Comparator|compareTo|equals\(|hashCode|System\.out|println|String\[\]|int\[\]|char\[\]|boolean|double\[\]|implements|extends|interface|isEmpty|\.length\b|toString|instanceof|new [A-Z]\w+|java\.util|IllegalStateException|\w+(?<!Index)(?<!Key)(?<!Value)(?<!Type)OutOfBoundsException|Oracle|jenerik\w*|generics?)\b|(?<=\d)L\b(?=\))')


def hata(yer, s):
    HATA.append('%s: %s' % (yer, s))


def calistir(once, kod, girdi, bekle_hata):
    betik = KOSUCU % (once, kod, girdi)
    ad = hashlib.md5(repr((betik, bekle_hata)).encode()).hexdigest()
    yer = os.path.join(tempfile.gettempdir(), 'ds_python_%d%d' % sys.version_info[:2], ad + '.json')
    if '--yeniden' not in sys.argv and os.path.exists(yer):
        with open(yer, encoding='utf8') as f:
            return json.load(f)
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, 'kosucu.py'), 'w', encoding='utf8') as f:
            f.write(betik)
        with open(os.path.join(d, 'program.py'), 'w', encoding='utf8') as f:
            f.write(kod)
        try:
            r = subprocess.run([sys.executable, '-X', 'utf8', 'kosucu.py'], cwd=d, capture_output=True, text=True, encoding='utf8', timeout=20,
                               env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', NO_COLOR='1', PYTHON_COLORS='0'))
        except subprocess.TimeoutExpired:
            return None, '20 saniyede bitmedi'
    t = (r.stdout + r.stderr).rstrip('\n')
    if (r.returncode != 0) != bekle_hata:
        return None, t[-900:]
    s = [re.sub(r' at 0x[0-9A-Fa-f]+', ' at 0x...', t), '']
    os.makedirs(os.path.dirname(yer), exist_ok=True)
    with open(yer, 'w', encoding='utf8') as f:
        json.dump(s, f)
    return s


def duz(h):
    return textwrap.dedent(html.unescape(re.sub(r'<[^>]+>', '', h)).replace('\r', '')).strip('\n')


def ozellik(t, ad):
    m = re.search(r'\s%s(?:="([^"]*)")?(?=[\s>])' % ad, t + '>')
    return None if not m else html.unescape(m.group(1) or '')


KUTU = re.compile(r'(<div class="py-kod"[^>]*>)<pre class="nt-code"><code>(.*?)</code></pre>(?:<div class="py-cikti"><span class="py-cikti__ad">[^<]*</span><pre>(.*?)</pre></div>)?</div>', re.S)
PARCA = re.compile(r'(<pre\b[^>]*\sdata-py(?:="[^"]*")?[^>]*>)(<code>)?(.*?)(</code>)?</pre>(\s*<pre class="[^"]*\bpy-out\b[^"]*"[^>]*>.*?</pre>)?', re.S)


def kutular(s):
    d = {}
    for m in list(KUTU.finditer(s)) + list(PARCA.finditer(s)):
        i = ozellik(m.group(1)[:-1], 'id')
        if i:
            d[i] = duz(m.group(2) if m.re is KUTU else m.group(3))
    return d


def sozdizimi(kod):
    try:
        ast.parse(kod)
        return ''
    except SyntaxError as e:
        for sar in ('def _():\n' + textwrap.indent(kod, '    '), 'while _:\n' + textwrap.indent(kod, '    ')):   # return ya da break iceren parca
            try:
                ast.parse(sar)
                return ''
            except SyntaxError:
                pass
        return '%s (satir %s)' % (e.msg, e.lineno)


def sayfa(yol, not_kutu, say):
    with open(yol, encoding='utf8') as f:
        s = f.read()
    ad, tr = os.path.basename(yol), '\nlang: tr' in s[:3000]
    kendi = kutular(s)

    def once(t, nere):
        o = []
        for i in (ozellik(t, 'data-once') or '').split():
            k = kendi.get(i) or not_kutu.get(i)
            if k is None:
                hata(nere, 'data-once kutusu yok: ' + i)
            else:
                o.append(k)
        return o

    def kutu(m):
        t, kod = m.group(1)[:-1], duz(m.group(2)); nere = '%s "%s"' % (ad, kod.split('\n')[0][:50]); say[0] += 1
        eski = m.group(3)
        if ozellik(t, 'data-degisken') is not None:
            c = html.unescape(eski or '')
            r = calistir(once(t, nere), kod, [], False)
            if r[0] is None:
                hata(nere, r[1])
        else:
            g = ozellik(t, 'data-girdi')
            c, h = calistir(once(t, nere), kod, g.split('\n') if g else [], ozellik(t, 'data-hata') is not None)
            if c is None:
                hata(nere, h); return m.group(0)
        o = '%s><pre class="nt-code"><code>%s</code></pre>' % (t, renk(kod))
        if c and ozellik(t, 'data-gizli') is None:
            o += '<div class="py-cikti"><span class="py-cikti__ad">%s</span><pre>%s</pre></div>' % ('Çıktı' if tr else 'Output', esc(c))
        return o + '</div>'

    def parca(m):
        t, kod = m.group(1)[:-1], duz(m.group(3)); nere = '%s "%s"' % (ad, kod.split('\n')[0][:50]); say[1] += 1
        tur = ozellik(t, 'data-py'); cikti = m.group(5) or ''
        if tur in ('calis', 'sinav'):
            c, h = calistir(once(t, nere), kod, [], ozellik(t, 'data-hata') is not None); say[2] += 1
            if c is None:
                hata(nere, h); return m.group(0)
            if tur == 'sinav' and c.strip() != (ozellik(t, 'data-cikti') or '').strip():
                hata(nere, 'beklenen %r, cikan %r' % (ozellik(t, 'data-cikti'), c))
            if tur == 'calis':
                cikti = '\n<pre class="py-out" aria-label="%s">%s</pre>' % ('Çıktı' if tr else 'Output', esc(c))
        else:
            h = sozdizimi(kod)
            if h:
                hata(nere, 'yazim: ' + h)
        return '%s>%s%s%s</pre>%s' % (t, m.group(2) or '', renk(kod), m.group(4) or '', cikti)

    y = PARCA.sub(parca, KUTU.sub(kutu, s))
    # izleme satirlari kodun disina tasmasin
    for m in re.finditer(r'<div class="ds-trace\b.*?</pre>', y, re.S):
        n = duz(m.group(0)[m.group(0).rindex('<pre'):]).count('\n') + 1
        for k in re.findall(r'data-line="([\d ,-]+)"', m.group(0)):
            if max(map(int, re.findall(r'\d+', k)), default=0) > n:
                hata(ad, 'data-line=%s ama kod %d satir: %s' % (k, n, duz(m.group(0)[m.group(0).rindex('<pre'):]).split('\n')[0]))
    idler = re.findall(r'\sid="([^"]+)"', re.sub(r'<script.*?</script>', '', y, flags=re.S))
    for i in {i for i in idler if idler.count(i) > 1}:
        hata(ad, 'yinelenen id: ' + i)
    for i in set(re.findall(r'href="#([^"]+)"', y)) - set(idler):
        hata(ad, 'olmayan yer: #' + i)
    if y != s:
        with open(yol, 'w', encoding='utf8', newline='\n') as f:
            f.write(y)
    kalan = []
    for no, l in enumerate(y.split('\n'), 1):
        b = sorted({m.group(0) for m in JAVA.finditer(re.sub(r'\b(?:href|src|permalink|class|id)(?:="[^"]*"|: \S+)', '', l))})
        if b:
            kalan.append('%d(%s)' % (no, ','.join(b)))
    for m in re.finditer(r'<pre\b([^>]*)>(.*?)</pre>', y, re.S):
        if 'data-py' not in m.group(1) and 'py-out' not in m.group(1) and re.search(r'[;{]\s*(<span class="cm">.*?</span>\s*)?$', re.sub(r'&\w+;', '', m.group(2)), re.M):
            kalan.append('%d(Java kodu?)' % (y[:m.start()].count('\n') + 1))
    if kalan:
        print('KALAN %s: %s' % (ad, ' '.join(kalan)))


HATA = []
def main(klasor, bolum_sayisi):
    global OUT
    OUT = os.path.join(REPO, 'files', klasor)
    if any(not a.isdigit() and a != '--yeniden' for a in sys.argv[1:]):
        sys.exit('kullanim: kod.py [bolum no ...] [--yeniden]')
    bol = [int(a) for a in sys.argv[1:] if a.isdigit()] or range(1, bolum_sayisi + 1)
    say = [0, 0, 0]
    for b in bol:
        for notu, deste in (('notlar/Bolum', 'sunumlar/Bolum'), ('notes/Chapter', 'slides/Chapter')):
            n = glob.glob(os.path.join(OUT, '%s_%02d_*.html' % (notu, b)))
            nk = {}
            for p in n:
                with open(p, encoding='utf8') as f:
                    nk = kutular(f.read())
            for p in n + sorted(glob.glob(os.path.join(OUT, '%s_%02d_*.html' % (deste, b)))):
                sayfa(p, nk, say)
    print('\n'.join('HATA ' + h for h in HATA))
    print('%d calisan kutu, %d parca (%d calisan); %d hata' % (*say, len(HATA)))
    sys.exit(bool(HATA))


if __name__ == '__main__':
    main('ds_python', 14)
