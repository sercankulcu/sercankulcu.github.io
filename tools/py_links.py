# -*- coding: utf-8 -*-
"""Python derslerinin sayfa ureteclerine ortak baglantilar: sunum PDF'i, ders kitabi, sozluk.

Baglanti yalniz dosya varsa yazilir (PDF'ler yandaki courses-pdfs deposundadir).
"""
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDFS = os.path.join(os.path.dirname(REPO), 'courses-pdfs')
WEB = 'https://sercankulcu.github.io/courses-pdfs/'
KITAP = {  # ders: (TR dosya, TR ad, EN dosya, EN ad)
    'python': ('Python-ile-Programlama', 'Python ile Programlama: İlk Programdan Veri Analizine',
               'Programming-with-Python', 'Programming with Python: From a First Program to Data Analysis'),
    'ds_python': ('Python-ile-Veri-Yapilari', 'Python ile Veri Yapıları: Tasarım, Çözümleme ve Uygulama',
                  'Data-Structures-with-Python', 'Data Structures with Python: Design, Analysis and Practice'),
    'alg_python': ('Python-ile-Algoritmalar', 'Python ile Algoritmalar: Tasarım, Analiz ve Uygulama',
                   'Algorithms-with-Python', 'Algorithms with Python: Design, Analysis and Practice'),
}


def pdf(ders, ad):
    """' · [📄 PDF](...)' ya da bos."""
    p = '%s/pdf/%s.pdf' % (ders, ad)
    return ' · [📄 PDF](%s%s)' % (WEB, p) if os.path.exists(os.path.join(PDFS, *p.split('/'))) else ''


def kitap(ders, dil):
    """Ders kitabi bolumu ya da bos."""
    f, ad = KITAP[ders][:2] if dil == 'tr' else KITAP[ders][2:]
    p = '%s/%s.pdf' % (ders, f); y = os.path.join(PDFS, *p.split('/'))
    if not os.path.exists(y):
        return ''
    mb = max(1, round(os.path.getsize(y) / 1e6))
    if dil == 'tr':
        return '\n---\n\n## Ders Kitabı\n\n[📕 %s (PDF, %d MB)](%s%s)\n' % (ad, mb, WEB, p)
    return '\n---\n\n## Textbook\n\n[📕 %s — the course book (PDF, %d MB)](%s%s)\n' % (ad, mb, WEB, p)


def sozluk(ders, dil):
    f = 'Sozluk.html' if dil == 'tr' else 'Dictionary.html'
    if not os.path.exists(os.path.join(REPO, 'files', ders, f)):
        return ''
    return '* [%s](/files/%s/%s)\n' % ('Terim Sözlüğü' if dil == 'tr' else 'Dictionary of Terms', ders, f)
