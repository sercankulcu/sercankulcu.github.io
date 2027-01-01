# -*- coding: utf-8 -*-
"""book-overlay.pdf -> book-final.pdf: gorunmez heceleme isaretlerini siler, dosyayi kucultur.

Heceleme noktalari (&shy;): Chrome satir sonuna denk gelmeyenleri de genisligi sifir bir
bosluk olarak yaziyor; bunlar kopyalanan metne karisiyor. Silmek harflerin yerini
degistirmez. Satir sonunda gorunen tire oldugu gibi kalir.

Yer imleri, sayfa etiketleri, kunye ve etiket agaci (ekran okuyucu icin) korunur;
etiket agacinin yuz binlerce kucuk nesnesi nesne akislarinda sikistirilir.
"""
import os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace', line_buffering=True)
import pymupdf
import common

C = common.course()
OUTDIR = common.build_dir(C)
SRC = os.path.join(OUTDIR, 'book-overlay.pdf')
DST = os.path.join(OUTDIR, 'book-final.pdf')
SHY = re.compile(rb'/Span\s*<<\s*/ActualText\s*<FEFF00AD>\s*>>\s*BDC\s*((?:-?[\d.]+ -?[\d.]+ Td\s*)?)'
                 rb'<0003> Tj\s*EMC')          # 0003: bosluk; gorunen tirenin kodu baskadir

t0 = time.time()
d = pymupdf.open(SRC)
n = 0
for p in d:
    for x in p.get_contents():
        s, k = SHY.subn(rb'\1', d.xref_stream(x))
        if k:
            d.update_stream(x, s)
            n += k
d.save(DST, garbage=3, deflate=True, use_objstms=1)
d.close()
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pdf_shrink
print('kucultme: ' + pdf_shrink.shrink(DST))     # denetimden gecmezse DST oldugu gibi kalir
print('gorunmez heceleme isareti: %d silindi' % n)
print('once  : %.1f MB' % (os.path.getsize(SRC) / 1048576))
print('sonra : %.1f MB  (%.0f sn)' % (os.path.getsize(DST) / 1048576, time.time() - t0))
