# -*- coding: utf-8 -*-
"""Ders sayfasini yazar: _teaching/data-structures-with-python.md. Metin Java'li dersin sayfasindan gelir;
yalniz asagidaki paragraflar farklidir. Baglantilar yalniz files/ds_python icinde olan bolumlere konur.

    PYTHONUTF8=1 python tools/ds_python/make_page.py
"""
import glob
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys
sys.path.insert(0, os.path.join(REPO, 'tools'))
import py_links  # noqa: E402
DEGIS = [
    ("Java'daki ilkel ve referans tipler, referans kopyalama ve jenerikler ele alınır.", "Python'da adlar ve nesneler, referans kopyalama ve tür ipuçları ele alınır."),
    ("Java'da dizi tanımlama, kopyalama, java.util.Arrays ve çok boyutlu diziler;", "Python'da listeyi dizi olarak kullanma, kopyalama, array modülü ve çok boyutlu diziler;"),
    ("özyinelemeli metodu", "özyinelemeli fonksiyonu"),
    ("Bölüm 6: Liste ADT ve Java Koleksiyonları", "Bölüm 6: Liste ADT ve Python Koleksiyonları"),
    ("Java'nın koleksiyon hiyerarşisi (Iterable, Collection, List), Iterator ve ListIterator ile gezinme ve gezinirken güvenli silme bu bölümde ele alınır. ArrayList'in dinamik dizi olarak büyümesi ve amortize analizi, LinkedList ile karşılaştırması, konumsal liste ADT'si, Vector, CopyOnWriteArrayList ve Arrays.asList de incelenir.",
     "Python'un koleksiyon hiyerarşisi (Iterable, Collection, Sequence), yineleyiciler ve üreteçlerle gezinme ve gezinirken güvenli silme bu bölümde ele alınır. list türünün dinamik dizi olarak büyümesi ve amortize analizi, deque ile karşılaştırması, konumsal liste ADT'si ve demetler de incelenir."),
    ("Java'nın PriorityQueue sınıfı,", "Python'un heapq modülü,"),
    ("Java'daki equals/hashCode sözleşmesi,", "Python'daki __eq__/__hash__ sözleşmesi,"),
    ("Java HashMap'in iç yapısı", "Python sözlüğünün iç yapısı"),
    ("Java'nın Set arayüzü", "Python'un set türü"),
    ("then turns to Java: primitive and reference types, what copying a reference really copies, and how generics let one class hold any type.",
     "then turns to Python: names and objects, what copying a reference really copies, and what type hints are for."),
    ("We declare and copy arrays in Java, use java.util.Arrays and multidimensional arrays, and write the everyday array algorithms — mean, median, mode, reversal — along with",
     "We use Python lists as arrays, copy them, meet the array module and two-dimensional tables, and write the everyday array algorithms (mean, median, mode, reversal) along with"),
    ("tracing a recursive method", "tracing a recursive function"),
    ("Chapter 6: The List ADT and Java Collections", "Chapter 6: The List ADT and Python Collections"),
    ("This chapter walks through Java's collection hierarchy (Iterable, Collection, List), iterating with Iterator and ListIterator, and removing elements safely while iterating. We look at how ArrayList grows as a dynamic array and why its appends are cheap on average, compare it with LinkedList, and cover the positional list ADT, Vector, CopyOnWriteArrayList and Arrays.asList.",
     "This chapter walks through Python's collection hierarchy (Iterable, Collection, Sequence), iterators and generators, and removing elements safely while iterating. We look at how a list grows as a dynamic array and why its appends are cheap on average, compare it with deque, and cover the positional list ADT and tuples."),
    ("Java's PriorityQueue class,", "Python's heapq module,"),
    ("Java's equals/hashCode contract,", "Python's __eq__/__hash__ contract,"),
    ("a look inside Java's HashMap", "a look inside Python's dict"),
    ("use Java's Set interface,", "use Python's set type,"),
]
BAS = '''---
title: "Data Structures with Python"
description: "Data structures course in Python: arrays, linked lists, stacks, queues, trees, heaps, hash tables and graphs, with code that runs in the browser."
lang_toggle: true
collection: teaching
type: "Undergraduate"
permalink: /teaching/data-structures-with-python/
venue: "Giresun University, Computer Engineering"
date: 2026-12-29
location: "Giresun, Turkey"
og_image: https://sercankulcu.github.io/images/og/data-structures-with-python.jpg
course_language: [tr, en]
---

![Course illustration: Data Structures with Python](/images/teaching/teaching-data-structures-with-python-thumb.webp){: .align-left width="200" height="150" fetchpriority="high" decoding="async" style="float: left; margin-right: 10px;"}
A data structure is a way of arranging data so that a program can find, add and remove things quickly. This course covers algorithm analysis, arrays, recursion, linked lists, stacks, queues, trees, search trees, heaps, hash tables, sets and graphs. Every structure is written from scratch in Python and then compared with the ready-made one in the standard library. The programs in the lecture notes run in the browser, and you can change them and run them again. You should already know basic Python; [Programming with Python](/teaching/programming-with-python/) is enough. The same course is also taught [with Java](/teaching/data-structures/).

'''
KAYNAK = {'tr': '''
---

## Başlangıç Kaynakları

* [Python ile Programlama dersi](/teaching/programming-with-python/?lang=tr) (gereken ön bilgi: Bölüm 1–11)
* [Veri Yapılarında Önemli İsimler](/files/data_structures/Onemli_Isimler.html)
* [Terim Sözlüğü](/files/data_structures/Sozluk.html)
''', 'en': '''
---

## Getting Started

* [Programming with Python](/teaching/programming-with-python/?lang=en) (Chapters 1–11 are the background you need)
* [Important People in Data Structures](/files/data_structures/Important_People.html)
* [Dictionary of Terms](/files/data_structures/Dictionary.html)
'''}


ESKI = {'tr': '* [Terim Sözlüğü](/files/data_structures/Sozluk.html)\n', 'en': '* [Dictionary of Terms](/files/data_structures/Dictionary.html)\n'}  # kendi sozlugu varsa yerine gecer


def main():
    with open(os.path.join(REPO, '_teaching', 'data-structures.md'), encoding='utf8') as f:
        s = f.read()
    for a, b in DEGIS:
        if s.count(a) != 1:
            raise SystemExit('Java sayfasinda bir kez bulunmali: ' + a[:70])
        s = s.replace(a, b)
    o = [BAS]
    for dil, kisim, sunum in (('tr', '## Kısım I:', 'sunumlar/Bolum'), ('en', '## Part I:', 'slides/Chapter')):
        g = re.search(r'<div data-lt="%s".*?</div>' % dil, s, re.S).group(0)
        g = g[g.index(kisim):]

        def link(m):
            no = re.search(r'_(\d\d)_', m.group(0)).group(1)
            p = [x for x in glob.glob(os.path.join(REPO, 'files', 'ds_python', '%s_%s_*.html' % (sunum, no))) if not re.search('Sorulari|Questions', x)]
            if not p:
                return ''
            ad = os.path.basename(p[0])[:-5]; k = '/files/ds_python/'
            e = (('🖼️ Sunum', 'sunumlar/%s'), ('📖 Ders notu', 'notlar/%s_Ders_Notu'), ('📝 Sorular', 'sunumlar/%s_Calisma_Sorulari')) if dil == 'tr' else (
                ('🖼️ Slides', 'slides/%s'), ('📖 Notes', 'notes/%s_Lecture_Notes'), ('📝 Questions', 'slides/%s_Study_Questions'))
            return '- ' + ' · '.join('[%s](%s%s.html)' % (a, k, y % ad) for a, y in e).replace(' · ', py_links.pdf('ds_python', ad) + ' · ', 1) + '\n'
        g = re.sub(r'- \[🖼️ [^\n]*\n', link, g)
        o.append('<div data-lt="%s" lang="%s" markdown="1">\n%s\n---\n\n%s\n%s' % (dil, dil, py_links.kitap('ds_python', dil) + KAYNAK[dil].replace(ESKI[dil], py_links.sozluk('ds_python', dil) or ESKI[dil]), g, '\n' if dil == 'tr' else ''))
    t = ''.join(o)
    k = [l[:120] for l in t.split('\n') if 'Java' in l and 'with Java' not in l]
    if k:
        raise SystemExit('Java kaldi: ' + ' | '.join(k))
    p = os.path.join(REPO, '_teaching', 'data-structures-with-python.md')
    with open(p, 'w', encoding='utf8', newline='\n') as f:
        f.write(t)
    print(p, len(t))


if __name__ == '__main__':
    main()
