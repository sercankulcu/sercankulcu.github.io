# -*- coding: utf-8 -*-
"""Programming with C Turkce notlari: on bilgi, baglantilar ve denetim.

Ceviri (files/c/Hafta_NN_*.html) yapildiktan sonra calistirilir:
  - Turkce notun on bilgisini yazar (baslik, permalink, hreflang, ozet: notun giris paragrafindan);
  - notlar arasi baglantilari Turkce dosyalara, ders sayfasi baglantisini ?lang=tr'ye cevirir;
  - Ingilizce notlara Turkce karsiliklarina hreflang ekler;
  - denetler: <pre> bloklari Ingilizce notla birebir ayni mi, id ve SVG sayilari tutuyor mu,
    Turkce metinde Ingilizce kalmis cumle var mi.

    python tools/c_tr/duzenle.py            # yazar ve denetler
    python tools/c_tr/duzenle.py --denetle  # yalniz denetler
"""
import glob
import html
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
C = os.path.join(REPO, 'files', 'c')
sys.path.insert(0, HERE)
from haftalar import HAFTALAR, DUZEYLER, tr_dosya  # noqa: E402

TRY_RE = re.compile(r'<!-- c-try:(\w+) begin -->.*?<!-- c-try:\1 end -->\n?', re.S)
EN_WORDS = set('the and of to is are with that this which for from you your when what into not can will it its'.split())


def en_dosya(n):
    return os.path.basename(glob.glob(os.path.join(C, 'Week_%02d_*.html' % n))[0])


def duzey(n):
    for a, b, ad, _ in DUZEYLER:
        if a <= n <= b:
            return ad


def bolumler(s):
    i = s.index('\n---', 4) + 4
    return s[:i], s[i:]


def ozet(govde):
    m = re.search(r'<p class="c-wk-lead">(.*?)</p>', govde, re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
    t = re.sub(r'\s+', ' ', t)
    if len(t) > 300:
        t = t[:297].rsplit(' ', 1)[0] + '…'
    return t.replace('"', "'")


def yaz(n):
    en, tr = en_dosya(n), tr_dosya(n)
    p = os.path.join(C, tr)
    if not os.path.exists(p):
        return False
    s = io.open(p, encoding='utf-8').read()
    _, govde = bolumler(s)
    for k in range(1, 57):
        govde = govde.replace('href="%s' % en_dosya(k), 'href="%s' % tr_dosya(k))
    govde = govde.replace('<div class="c-wk-eyebrow">Programming with C ·', '<div class="c-wk-eyebrow">C ile Programlama ·')
    govde = re.sub(r'<h1>.*?</h1>', '<h1>%s</h1>' % HAFTALAR[n][0], govde, count=1, flags=re.S)
    govde = re.sub(r'href="(?:\.\./\.\./|/)teaching/programming-with-c/"', 'href="/teaching/programming-with-c/?lang=tr"', govde)
    baslik = 'Hafta %d — %s' % (n, HAFTALAR[n][0])
    fm = ['---', 'layout: without-sidebar', 'title: "%s"' % baslik, 'permalink: /files/c/%s' % tr,
          'excerpt: "%s"' % ozet(govde), 'lang: tr', 'hreflang:', '  tr: /files/c/%s' % tr, '  en: /files/c/%s' % en,
          'seo_title: "%s · C ile Programlama"' % baslik,
          'og_image: https://sercankulcu.github.io/courses-pdfs/covers/programming-with-c.jpg',
          'resource: "Lecture notes"', 'course:', '  name: "C ile Programlama"',
          '  url: "/teaching/programming-with-c/?lang=tr"', '---']
    io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(fm) + govde)
    # Ingilizce nota hreflang
    pe = os.path.join(C, en)
    e = io.open(pe, encoding='utf-8').read()
    if 'hreflang:' not in e.split('\n---', 1)[0]:
        e = e.replace('\nlang: en\n', '\nlang: en\nhreflang:\n  tr: /files/c/%s\n  en: /files/c/%s\n' % (tr, en), 1)
        io.open(pe, 'w', encoding='utf-8', newline='\n').write(e)
    return True


def metin(s):
    s = re.sub(r'<pre>.*?</pre>|<code>.*?</code>|<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', s))


def denetle(n):
    en, tr = en_dosya(n), tr_dosya(n)
    p = os.path.join(C, tr)
    if not os.path.exists(p):
        return ['yok']
    a = TRY_RE.sub('', bolumler(io.open(os.path.join(C, en), encoding='utf-8').read())[1])
    b = TRY_RE.sub('', bolumler(io.open(p, encoding='utf-8').read())[1])
    sorun = []
    pa, pb = re.findall(r'<pre>.*?</pre>', a, re.S), re.findall(r'<pre>.*?</pre>', b, re.S)
    if pa != pb:
        fark = [i for i, (x, y) in enumerate(zip(pa, pb)) if x != y]
        sorun.append('pre farkli (%d/%d, ilk fark %s)' % (len(pa), len(pb), fark[:3]))
    for pat, ad in ((r'\bid="', 'id'), (r'<svg', 'svg'), (r'<section', 'section'), (r'<details', 'details'), (r'<li\b', 'li')):
        x, y = len(re.findall(pat, a)), len(re.findall(pat, b))
        if x != y:
            sorun.append('%s %d/%d' % (ad, x, y))
    if re.search(r'\{\{|\{%', b) or re.search(r'(?<![\w/]):[a-z]+:', metin(b)):
        sorun.append('liquid/emoji')
    if 'Week_' in re.sub(r'https://github[^"]*', '', b):
        sorun.append('Week_ baglantisi kaldi')
    t = metin(b)
    for cumle in re.split(r'(?<=[.!?])\s+', t):
        w = re.findall(r'[A-Za-z]+', cumle)
        if len(w) >= 8 and sum(x.lower() in EN_WORDS for x in w) >= 3:
            sorun.append('Ingilizce?: ' + cumle.strip()[:90])
            break
    return sorun


def main():
    if '--denetle' not in sys.argv:
        yazilan = [n for n in range(1, 57) if yaz(n)]
        print('yazildi:', len(yazilan))
    temiz = 0
    for n in range(1, 57):
        s = denetle(n)
        if s == ['yok']:
            continue
        if s:
            print('Hafta %2d: %s' % (n, '; '.join(s)))
        else:
            temiz += 1
    print('sorunsuz:', temiz)


if __name__ == '__main__':
    main()
