# -*- coding: utf-8 -*-
"""Turkce C notlarinda terim ve basliklarin tutarliligi.

    python tools/c_tr/tutarlilik.py           # rapor
    python tools/c_tr/tutarlilik.py --duzelt  # DUZELT listesindeki degisiklikleri uygular

<pre> ve <code> iceriklerine dokunmaz; yalniz metin dugumlerinde degistirir.
"""
import collections
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'files', 'c')

# kavram -> [rastlanan bicimler]; raporda hangisinin kac dosyada gectigi gorulur
VARYANT = {
    'sentinel': ['nöbetçi', 'bekçi'],
    'implementation-defined': ['gerçekleştirimce tanımlı', 'gerçekleme tanımlı', 'uygulama tanımlı', 'gerçekleştirime bağlı'],
    'enumeration': ['sayım türü', 'sayım tipi', 'numaralandırma', 'sıralama türü'],
    'firmware': ['bellenim', 'ürün yazılımı', 'donanım yazılımı'],
    'opaque handle': ['opak tutamak', 'opak tutamaç', 'saydam olmayan tutamak', 'saydam olmayan tutamaç', 'opak tanıtıcı'],
    'commit': ['işleme', 'commit'],
    'off-by-one': ['bir fark hatası', 'bir eksik/bir fazla', 'bir eksik bir fazla', 'sınır hatası'],
    'initialize': ['ilklendir', 'ilk değerle', 'ilk değer ver', 'ilkle'],
    'use after free': ['serbest sonrası kullanım', 'serbest bıraktıktan sonra kullan', 'free sonrası kullanım'],
    'strict aliasing': ['katı takma ad', 'katı örtüşme'],
    'core dump': ['çekirdek dökümü', 'bellek dökümü'],
    'output parameter': ['çıkış parametresi', 'çıktı parametresi'],
    'reentrant': ['yeniden girişli', 'yeniden girilebilir'],
    'sanitizer': ['temizleyici', 'sanitizer'],
    'where this leads': [],
    'translation unit': ['çeviri birimi', 'derleme birimi'],
    'parent/child': ['ebeveyn', 'üst süreç', 'ana süreç', 'çocuk süreç', 'alt süreç'],
    'handle': ['tutamak', 'tutamaç', 'tanıtıcı'],
    'peripheral': ['çevre birimi', 'çevresel birim'],
    'segmentation fault': ['bölütleme hatası', 'segmentasyon hatası', 'bölümlendirme hatası'],
}

# (eski, yeni): --duzelt ile metin dugumlerinde uygulanir
DUZELT = [
    ('gerçekleştirimce tanımlı', 'gerçekleme tanımlı'), ('Gerçekleştirimce tanımlı', 'Gerçekleme tanımlı'),
    ('temizleyici (sanitizer)', 'sanitizer'), ('temizleyici', 'sanitizer'),
    ('nöbetçi', 'bekçi'), ('Nöbetçi', 'Bekçi'),
    ('sayım türü', 'numaralandırma türü'),
    ('bir fark hatası', 'bir eksik/bir fazla hatası'),
    ('çıkış parametresi', 'çıktı parametresi'), ('Çıkış parametresi', 'Çıktı parametresi'),
    ('bellenim', 'ürün yazılımı'), ('donanım yazılımı', 'ürün yazılımı'), ('Donanım yazılımı', 'Ürün yazılımı'),
    ('yeniden girilebilir', 'yeniden girişli'),
    ('serbest sonrası kullanım', 'serbest bıraktıktan sonra kullanma'),
    ('bellek dökümü', 'çekirdek dökümü'),
    ('saydam olmayan bir tutamağa', 'opak bir tanıtıcıya'), ('opak tutamağa', 'opak tanıtıcıya'),
    ('Saydam olmayan tutamaçlar', 'Opak tanıtıcılar'), ('saydam olmayan tutamaçlar', 'opak tanıtıcılar'),
    ('opak tutamaç', 'opak tanıtıcı'), ('tutamaçlar', 'tanıtıcılar'), ('tutamaç', 'tanıtıcı'),
]

# "Where this leads" basliginin bicimleri -> tek bicim
SONRA = re.compile(r'(<h2>(?:<span class="c-wk-num">\d+</span>)?)(Bu nereye varıyor|Bu nereye varır\??|Bu bizi nereye götürüyor|'
                   r'Bu, nereye varıyor\?|Bu hafta nereye varıyor\?|Bunun devamı|Buradan nereye|Bundan sonrası)(</h2>)')


def metin_parcalari(s):
    """(pre/code disi metin parcalari) uzerinde calisan bolucu: [(korunan?, parca)]"""
    parts = re.split(r'(<pre>.*?</pre>|<code>.*?</code>|<script.*?</script>|<style.*?</style>|<[^>]+>)', s, flags=re.S)
    return [(bool(re.match(r'<pre>|<code>|<script|<style', p)) or p.startswith('<'), p) for p in parts]


def main():
    files = sorted(glob.glob(os.path.join(C, 'Hafta_*.html'))) + [os.path.join(C, 'On_Bilgiler.html'), os.path.join(C, 'Onemli_Isimler.html')]
    if '--duzelt' in sys.argv:
        for f in files:
            s = io.open(f, encoding='utf-8').read()
            i = s.index('\n---', 4) + 4
            out = []
            for korunan, p in metin_parcalari(s[i:]):
                if not korunan:
                    for a, b in DUZELT:
                        p = p.replace(a, b)
                out.append(p)
            t = SONRA.sub(lambda m: m.group(1) + 'Bundan sonrası' + m.group(3), s[:i] + ''.join(out))
            io.open(f, 'w', encoding='utf-8', newline='\n').write(t)
    h2 = collections.Counter()
    var = collections.defaultdict(collections.Counter)
    for f in files:
        s = io.open(f, encoding='utf-8').read()
        n = int(os.path.basename(f)[6:8]) if os.path.basename(f).startswith('Hafta_') else 0
        for m in re.finditer(r'<h2>(?:<span class="c-wk-num">\d+</span>)?(.*?)</h2>', s, re.S):
            t = re.sub(r'<[^>]+>', '', m.group(1)).strip()
            if not re.match(r'(Çözümlü örnek|Worked)', t):
                h2[t] += 1
        t = ' '.join(p for k, p in metin_parcalari(s) if not k).lower()
        for kav, bic in VARYANT.items():
            for b in bic:
                c = t.count(b.lower())
                if c:
                    var[kav]['%s (H%d:%d)' % (b, n, c)] += 1
    print('== h2 basliklari (birden cok kez gecenler)')
    for t, c in h2.most_common():
        if c > 1:
            print('%3d  %s' % (c, t))
    print('== terim bicimleri')
    for kav, cnt in var.items():
        ozet = collections.Counter()
        for k in cnt:
            ozet[k.split(' (H')[0]] += 1
        print('%-24s %s' % (kav, dict(ozet)))


if __name__ == '__main__':
    main()
