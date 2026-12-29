# -*- coding: utf-8 -*-
"""Ders sayfasini yazar: _teaching/algorithms-with-python.md. Metin Java'li dersin sayfasindan gelir;
yalniz asagidaki cumleler farklidir. Baglantilar yalniz files/alg_python icinde olan bolumlere konur.

    PYTHONUTF8=1 python tools/alg_python/make_page.py
"""
import glob
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys
sys.path.insert(0, os.path.join(REPO, 'tools'))
import py_links  # noqa: E402
DEGIS = [
    ("adım adım izlenir ve Java kodlarıyla çözümlenir.", "adım adım izlenir ve Python kodlarıyla çözümlenir."),
    ("analyzing each with Java code.", "analyzing each with Python code."),
]
BAS = '''---
title: "Algorithms with Python"
description: "Algorithms course in Python: complexity analysis, sorting, searching, graph algorithms, network flow and strings, with code that runs in the browser."
lang_toggle: true
collection: teaching
type: "Undergraduate"
permalink: /teaching/algorithms-with-python/
venue: "Giresun University, Computer Engineering"
date: 2026-12-29
location: "Giresun, Turkey"
og_image: https://sercankulcu.github.io/images/og/algorithms-with-python.jpg
course_language: [tr, en]
---

![Course illustration: Algorithms with Python](/images/teaching/teaching-algorithms-with-python-thumb.webp){: .align-left width="200" height="150" fetchpriority="high" decoding="async" style="float: left; margin-right: 10px;"}
An algorithm is a finite, well-defined sequence of steps for solving a problem. This course first shows how to measure the running time and memory use of an algorithm, and then studies the classic ones: sorting and searching, graph traversal, shortest paths, minimum spanning trees, network flow, pattern matching, compression and tries. Every algorithm is traced by hand on a small example and written in Python. The programs in the lecture notes run in the browser, and you can change them and run them again. You should already know basic Python and the main data structures; [Programming with Python](/teaching/programming-with-python/) and [Data Structures with Python](/teaching/data-structures-with-python/) are enough. The same course is also taught [with Java](/teaching/algorithms/).

'''
KAYNAK = {'tr': '''
---

## Başlangıç Kaynakları

* [Python ile Programlama dersi](/teaching/programming-with-python/?lang=tr) ve [Python ile Veri Yapıları dersi](/teaching/data-structures-with-python/?lang=tr) (gereken ön bilgi)
* [Algoritmalarda Önemli İsimler](/files/algorithms/Onemli_Isimler.html)
* [Terim Sözlüğü](/files/algorithms/Sozluk.html)
''', 'en': '''
---

## Getting Started

* [Programming with Python](/teaching/programming-with-python/?lang=en) and [Data Structures with Python](/teaching/data-structures-with-python/?lang=en) (the background you need)
* [Important People in Algorithms](/files/algorithms/Important_People.html)
* [Dictionary of Terms](/files/algorithms/Dictionary.html)
'''}


ESKI = {'tr': '* [Terim Sözlüğü](/files/algorithms/Sozluk.html)\n', 'en': '* [Dictionary of Terms](/files/algorithms/Dictionary.html)\n'}  # kendi sozlugu varsa yerine gecer


def main():
    with open(os.path.join(REPO, '_teaching', 'algorithms.md'), encoding='utf8') as f:
        s = f.read()
    for a, b in DEGIS:
        if s.count(a) != 1:
            raise SystemExit('Java sayfasinda bir kez bulunmali: ' + a[:70])
        s = s.replace(a, b)
    o = [BAS]
    for dil, kisim, sunum in (('tr', '## Kısım I:', 'sunumlar/Bolum'), ('en', '## Part I:', 'slides/Chapter')):
        g = [x for x in re.findall(r'<div data-lt="%s".*?</div>' % dil, s, re.S) if kisim in x][0]
        g = g[g.index(kisim):]

        def link(m):
            no = re.search(r'_(\d\d)_', m.group(0)).group(1)
            p = [x for x in glob.glob(os.path.join(REPO, 'files', 'alg_python', '%s_%s_*.html' % (sunum, no))) if not re.search('Sorulari|Questions', x)]
            if not p:
                return ''
            ad = os.path.basename(p[0])[:-5]; k = '/files/alg_python/'
            e = (('🖼️ Sunum', 'sunumlar/%s'), ('📖 Ders notu', 'notlar/%s_Ders_Notu'), ('📝 Sorular', 'sunumlar/%s_Calisma_Sorulari')) if dil == 'tr' else (
                ('🖼️ Slides', 'slides/%s'), ('📖 Notes', 'notes/%s_Lecture_Notes'), ('📝 Questions', 'slides/%s_Study_Questions'))
            return '- ' + ' · '.join('[%s](%s%s.html)' % (a, k, y % ad) for a, y in e).replace(' · ', py_links.pdf('alg_python', ad) + ' · ', 1) + '\n'
        g = re.sub(r'- \[🖼️ [^\n]*\n', link, g)
        o.append('<div data-lt="%s" lang="%s" markdown="1">\n%s\n---\n\n%s\n%s' % (dil, dil, py_links.kitap('alg_python', dil) + KAYNAK[dil].replace(ESKI[dil], py_links.sozluk('alg_python', dil) or ESKI[dil]), g, '\n' if dil == 'tr' else ''))
    t = ''.join(o)
    k = [l[:120] for l in t.split('\n') if 'Java' in l and 'with Java' not in l]
    if k:
        raise SystemExit('Java kaldi: ' + ' | '.join(k))
    p = os.path.join(REPO, '_teaching', 'algorithms-with-python.md')
    with open(p, 'w', encoding='utf8', newline='\n') as f:
        f.write(t)
    print(p, len(t))


if __name__ == '__main__':
    main()
