# -*- coding: utf-8 -*-
"""Chrome'un urettigi ders PDF'lerini goruntuyu bozmadan kucultur ve sonucu denetler.

make_slide_pdf.py ve book/compress.py bunu kendiliginden cagirir. Elle:

    python tools/pdf_shrink.py ../courses-pdfs/java/pdf/Bolum_05_Koleksiyonlar.pdf
    python tools/pdf_shrink.py --all       # courses-pdfs'teki butun ders PDF'leri (yalniz Chrome'unkiler)

Chrome her harfi ayri bir komutla ve sekiz haneli konumla yaziyor. Burada harfler TJ dizilerinde
toplanir, cizim sayilari gozle gorulmeyecek kadar yuvarlanir (en cok 0,005 pt), yazi tiplerinin
genislikleri tam sayi yapilip aradaki fark harf harf kapatilir (okuyucularin cogu zaten tam sayi
kullaniyor). Resimlere ve yazi tiplerinin kendisine dokunulmaz.

Yeni dosya eskisinin yerine ancak denetimden gecerse konur: her sayfada ayni harfler ayni yerde,
ayni baglantilar, ayni cizimler, ayni goruntu; ayrica yer imleri, kunye ve etiket agaci. Gecmezse eski dosya kalir.
"""
import argparse, glob, math, os, re, sys, time
import numpy as np
import pymupdf as f

HERE = os.path.dirname(os.path.abspath(__file__))
PDF_REPO = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'courses-pdfs')
HARF = .25      # pt: bir harfin en cok kayabilecegi uzaklik
CIZIM = .05     # pt: bir cizimin en cok kayabilecegi uzaklik
KUTU = 30       # 0-255: 8x8 piksellik bir kutunun ortalama rengindeki en buyuk fark

TOK=re.compile(rb'<<.*?>>|<[0-9A-Fa-f\s]*>|\((?:\\.|[^\\()])*\)|\[|\]|/[^\s<>\[\]()/%]*|[^\s<>\[\]()/%]+',re.S)
NUM=re.compile(rb'[-+]?(?:\d+\.?\d*|\.\d+)$')
YOL={b'm',b'l',b'c',b'v',b'y',b're'}
def say(v,n):
    s=('%.*f'%(n,v))
    if '.' in s: s=s.rstrip('0').rstrip('.')
    if s in('-0',''): s='0'
    if s.startswith('0.'): s=s[1:]
    elif s.startswith('-0.'): s='-'+s[2:]
    return s.encode()
def genislikler(d,x):
    """Type0/Identity-H yazi tipinin genislik tablosu; baska turse None."""
    o=d.xref_object(x,compressed=True)
    if '/Type0' not in o or '/Identity-H' not in o: return None
    t,v=d.xref_get_key(x,'DescendantFonts')
    m=re.search(r'(\d+) 0 R',v)
    if not m: return None
    x=int(m[1]); o=d.xref_object(x,compressed=True)
    if o.startswith('['): x=int(re.search(r'(\d+) 0 R',o)[1])
    dw=d.xref_get_key(x,'DW'); dw=float(dw[1]) if dw[0] in('int','real','float') else 1000.
    t,v=d.xref_get_key(x,'W'); W={}
    if t=='xref': v=d.xref_object(int(v.split()[0]),compressed=True)
    if t!='null':
        a=re.findall(r'\[|\]|-?[\d.]+',v)[1:-1]; i=0
        while i<len(a):
            c=int(a[i])
            if a[i+1]=='[':
                i+=2
                while a[i]!=']': W[c]=float(a[i]); c+=1; i+=1
                i+=1
            else:
                for k in range(c,int(a[i+1])+1): W[k]=float(a[i+2])
                i+=3
        # okuyucularin cogu genisligi tam sayiya cevirir; dosyada da tam sayi olsun
        i=iter(re.findall(r'\[|\]|-?[\d.]+',v)); d.xref_set_key(x,'W',' '.join(t if t in '[]' else str(round(float(t))) for t in i))
    return W,dw
def isle(s,fontlar):
    if b'BI' in s and re.search(rb'\sBI\s',s): return None
    out=[]; st=[]; olc=1.; yig=[]; font=None; boy=1.; off=0.; run=None
    def bitir():
        nonlocal run
        if run:
            p=run['p']
            if len(p)==1: out.append(b'<'+p[0]+b'>Tj')
            else: out.append(b'['+b''.join(b'<'+q+b'>' if i%2==0 else q for i,q in enumerate(p))+b']TJ')
            run=None
    kalem=ger=0.   # cikti ve asil kalem yeri, ciktidaki satir basina gore; off: asil satir basi
    def yaz(h,x):
        """h'nin harflerini x'ten baslayarak ideal yerlerine koyar."""
        nonlocal run,kalem,ger
        W,dw=font
        n=0 if boy*olc<20 else 1 if boy*olc<200 else 2
        for i in range(0,len(h),4):
            g=h[i:i+4]; w=W.get(int(g,16),dw)
            if run is None: run={'p':[g]}
            else:
                k=(kalem-x)/boy*1000
                if abs(k)<(.75 if n==0 else .5*10**-n): run['p'][-1]+=g
                else:
                    k=round(k,n); run['p']+=[say(k,n),g]; kalem-=k*boy/1000
            kalem+=round(w)*boy/1000; x+=w*boy/1000
        ger=x
    bek=None  # bekleyen yatay Td
    for t in TOK.findall(s):
        c=t[0]
        if c in b'/<([]' or NUM.match(t): st.append(t); continue
        if t==b'Td' and font and float(st[1])==0 and run is not None and len(st)==2 and bek is None:
            bek=float(st[0]); st=[]; continue
        if t==b'Tj' and font and len(st)==1 and st[0][:1]==b'<' and len(st[0])%4==2:
            h=st[0][1:-1]; st=[]
            if bek is not None:
                off+=bek; bek=None
                if abs(kalem-off)/boy>=40:
                    bitir(); out.append(say(off,5)+b' 0 Td'); off=kalem=0.
                yaz(h,off); continue
            if kalem is None: return None
            yaz(h,ger); continue      # Td'siz Tj: kalem kaldigi yerden surer
        bitir()
        if bek is not None: off+=bek; bek=None
        if t==b'Td':
            out.append(say(float(st[0])+off,5)+b' '+st[1]+b' Td'); off=kalem=ger=0.; st=[]; continue
        if t==b'Tj': kalem=None
        if t in(b'Tc',b'Tw',b'Tz',b'TL',b'T*',b'TD',b"'",b'"',b'TJ'): return None
        if t in(b'BT',b'Tm',b'ET'): off=kalem=ger=0.
        elif t==b'Tf': font=fontlar.get(st[0]); boy=float(st[1]); 
        elif t==b'q': yig.append((olc,font,boy))
        elif t==b'Q':
            if yig: olc,font,boy=yig.pop()
        elif t==b'cm':
            a,b,cc,dd=map(float,st[:4]); olc*=max(math.hypot(a,b),math.hypot(cc,dd))
        elif t in YOL:
            n=min(8,max(0,math.ceil(math.log10(max(olc,1e-9)/0.01))))
            st=[say(float(q),n) if b'.' in q and len(q)-q.index(b'.')-1>n else q for q in st]
        out.append(b' '.join(st+[t])); st=[]
    bitir()
    return b'\n'.join(out)+b'\n'
def fontbul(d,pg,ONB):
    r={}
    for x in d.get_page_fonts(pg,full=True):
        if x[6]==0: r[('/'+x[4]).encode()]=ONB[x[0]] if x[0] in ONB else ONB.setdefault(x[0],genislikler(d,x[0]))
    return {k:v for k,v in r.items() if v}


def harfler(p):
    return [(c['c'], c['origin'], c['bbox']) for b in p.get_text('rawdict', flags=0)['blocks'] for l in b.get('lines', [])
            for s in l['spans'] for c in s['chars'] if not c['c'].isspace()]


def baglar(p):
    return [([round(v, 1) for v in l['from']], l.get('uri'), l.get('page'), l.get('nameddest')) for l in p.get_links()]


def cizimler(p):
    """Her cizimin (turu, renkleri, parca sayisi) ve kapladigi dikdortgen."""
    c = p.get_cdrawings()
    return ([(x.get('type'), x.get('fill'), x.get('color'), x.get('fill_opacity')) for x in c],
            np.array([x['rect'] for x in c] or [(0, 0, 0, 0)]), [x['items'] for x in c])


def ayni_yol(a, b):
    """Parca sayilari ayni mi? Cok noktali egrilerde yuvarlama sonrasi ust uste gelen iki nokta
    teke inebilir; o zaman birkac eksik parcaya, toplam uzunluk degismediyse izin verilir."""
    if len(a) == len(b):
        return True
    if not 0 < len(a) - len(b) <= 2 + len(a) // 50:
        return False
    u, v = (sum(math.dist(t[i], t[i + 1]) for t in y if t[0] in 'lc' for i in range(1, len(t) - 1)) for y in (a, b))
    return abs(u - v) < .1 + .002 * u


def _denetle(A, B):
    """Ilk bulunan farki yazi olarak dondurur; fark yoksa (None, en buyuk harf kaymasi, en buyuk kutu farki)."""
    kay = kutu = 0.
    if len(A) != len(B):
        return 'sayfa sayisi', kay, kutu
    if A.get_toc() != B.get_toc():
        return 'yer imleri', kay, kutu
    if any(A.metadata[k] != B.metadata[k] for k in ('title', 'author', 'subject')):
        return 'kunye', kay, kutu
    for k in ('StructTreeRoot', 'Lang', 'PageLabels', 'MarkInfo', 'ViewerPreferences'):
        if (A.xref_get_key(A.pdf_catalog(), k)[0] == 'null') != (B.xref_get_key(B.pdf_catalog(), k)[0] == 'null'):
            return k, kay, kutu
    for i in range(len(A)):
        p, q = A[i], B[i]
        u, v = harfler(p), harfler(q)
        if [x[0] for x in u] != [x[0] for x in v]:
            return 'sayfa %d: harfler' % (i + 1), kay, kutu
        if u:
            m = float(np.abs(np.array([x[1] for x in u]) - np.array([x[1] for x in v])).max())
            kay = max(kay, m)
            if m > HARF:
                return 'sayfa %d: harf %.2f pt kaymis' % (i + 1, m), kay, kutu
        if baglar(p) != baglar(q):
            return 'sayfa %d: baglantilar' % (i + 1), kay, kutu
        u, v = cizimler(p), cizimler(q)
        if (u[0] != v[0] or np.abs(u[1] - v[1]).max() > CIZIM
                or not all(map(ayni_yol, u[2], v[2]))):
            return 'sayfa %d: cizimler' % (i + 1), kay, kutu
        g = [np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride).astype(np.int16)
             for x in (z.get_pixmap(dpi=96, colorspace=f.csGRAY) for z in (p, q))]
        if g[0].shape != g[1].shape:
            return 'sayfa %d: boyut' % (i + 1), kay, kutu
        h, w = g[0].shape[0] // 8, g[0].shape[1] // 8
        m = float(np.abs((g[0] - g[1])[:h * 8, :w * 8].reshape(h, 8, w, 8).mean((1, 3))).max())
        kutu = max(kutu, m)
        if m > KUTU:
            return 'sayfa %d: goruntu (%.0f)' % (i + 1, m), kay, kutu
    return None, kay, kutu


def denetle(eski, yeni):
    A, B = f.open(eski), f.open(yeni)
    try:
        return _denetle(A, B)
    finally:
        A.close()          # Windows acik dosyanin yerine yenisini koydurmaz
        B.close()


def shrink(path):
    """path'i yerinde kucultur; kisa bir sonuc yazisi dondurur. Denetimden gecmezse dosya degismez."""
    t0 = time.time()
    once = os.path.getsize(path)
    zaman = os.stat(path)
    gecici = path + '.kucuk'
    d = f.open(path)
    if 'Skia' not in (d.metadata.get('producer') or ''):
        d.close()
        return 'atlandi (Chrome PDF\'i degil)'
    ONB, gorulen, degisen = {}, set(), 0
    for i in range(len(d)):
        fb = None
        for c in d[i].get_contents():
            if c in gorulen:
                continue
            gorulen.add(c)
            s = d.xref_stream(c)
            if b'Tj' not in s and len(s) < 200:
                continue
            if fb is None:
                fb = fontbul(d, i, ONB)
            y = isle(s, fb)
            if y is not None and len(y) < len(s):
                d.update_stream(c, y)
                degisen += 1
    if not degisen:
        d.close()
        return 'zaten kucuk'
    try:
        d.save(gecici, garbage=4 if len(d) < 600 else 3, deflate=True, use_objstms=1, compression_effort=100)
        d.close()
        sonra = os.path.getsize(gecici)
        if sonra > once * .98:
            return 'zaten kucuk'
        hata, kay, kutu = denetle(path, gecici)
        if hata:
            return 'UYARI: kucultulmedi, denetimde fark: ' + hata
        os.utime(gecici, ns=(zaman.st_atime_ns, zaman.st_mtime_ns))   # --stale yaniltilmasin
        os.replace(gecici, path)
    finally:
        if os.path.exists(gecici):
            f.TOOLS.store_shrink(100)
            os.remove(gecici)
    return '%d -> %d KB (%%%d az), harf kaymasi %.2f pt, goruntu farki %.0f, %.0f sn' % (
        once >> 10, sonra >> 10, 100 - 100 * sonra / once, kay, kutu, time.time() - t0)


def _is(p):
    try:
        return p, shrink(p)
    except Exception as e:
        return p, 'UYARI: hata: %r' % e


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace', line_buffering=True)
    ap = argparse.ArgumentParser(description='Ders PDF\'lerini kucultur.')
    ap.add_argument('pdf', nargs='*')
    ap.add_argument('--all', action='store_true', help='courses-pdfs altindaki butun ders PDF\'leri')
    ap.add_argument('-j', type=int, default=3, help='ayni anda islenen dosya sayisi')
    a = ap.parse_args()
    if a.all:
        a.pdf = [p for p in glob.glob(os.path.join(PDF_REPO, '*', '**', '*.pdf'), recursive=True)
                 if os.path.relpath(p, PDF_REPO).split(os.sep)[0] not in ('papers', 'presentations')]
        a.pdf.sort(key=os.path.getsize)
    from multiprocessing import Pool
    uyari = 0
    with Pool(a.j, maxtasksperchild=8) as havuz:
        for n, (p, s) in enumerate(havuz.imap_unordered(_is, a.pdf), 1):
            uyari += s.startswith('UYARI')
            print('%d/%d %s: %s' % (n, len(a.pdf), os.path.relpath(p, PDF_REPO).replace(os.sep, '/'), s))
    sys.exit(1 if uyari else 0)
