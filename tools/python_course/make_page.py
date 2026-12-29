# -*- coding: utf-8 -*-
"""Ders sayfasini yazar: _teaching/programming-with-python.md. Baglantilar yalniz yazilmis bolumlere konur.

    PYTHONUTF8=1 python tools/python_course/make_page.py
"""
import os
import sys
from make_course import BOLUM, OUT, REPO, ad, yol
sys.path.insert(0, os.path.join(REPO, 'tools'))
import py_links  # noqa: E402

KISIM = [  # ilk bolum, TR, EN
    (1, 'Kısım I: Temeller', 'Part I: The Basics'),
    (6, 'Kısım II: Veriyle Çalışma', 'Part II: Working with Data'),
    (10, 'Kısım III: Büyük Programlar', 'Part III: Larger Programs'),
    (13, 'Kısım IV: Bilimsel Hesaplama', 'Part IV: Scientific Computing'),
]
METIN = {
1: ('Programın ne olduğu ve Python\'un bir programı nasıl çalıştırdığı anlatılır. İlk program yazılır; print ile ekrana yazma, input ile klavyeden okuma, yorum satırları ve girinti tanıtılır. Hata iletilerinin nasıl okunacağı örneklerle gösterilir.',
    'What a program is, and what happens when Python runs one. You write a first program, print results, read answers from the keyboard, meet comments and indentation, and learn how to read an error message.'),
2: ('Değişkenler ve atama, tam sayı, ondalıklı sayı, dizgi ve mantıksal değer tipleri, işleç önceliği ve tip dönüşümü ele alınır. Ondalıklı sayıların neden bazen beklenmedik sonuç verdiği açıklanır.',
    'Variables and assignment, the basic types, the order of operations and conversion between types. The chapter also explains why decimal numbers sometimes give surprising results.'),
3: ('Karşılaştırma ve mantıksal işleçlerle koşul kurma, if, elif ve else yapıları, iç içe koşullar, değerin koşul olarak kullanılması ve match deyimi işlenir.',
    'Building conditions with comparisons and logical operators, choosing between paths with if, elif and else, nested decisions and the match statement.'),
4: ('while ve for döngüleri, range, break ve continue, sayaç ve toplam kalıpları ile iç içe döngüler adım adım izlenir. Sonsuz döngülerin nedenleri incelenir.',
    'The while and for loops, range, break and continue, counting and adding up, and loops inside loops, each traced step by step. It also looks at why some loops never end.'),
5: ('Fonksiyon tanımlama, parametreler ve dönüş değeri, varsayılan ve adla verilen argümanlar, yerel ve genel kapsam, lambda, tip ipuçları, hata ayıklama ve bir problemi küçük fonksiyonlara bölme konuları işlenir.',
    'Defining functions, parameters and return values, default and keyword arguments, local and global names, lambda, type hints, finding bugs, and splitting a problem into small functions.'),
6: ('Dizgilerde dizinleme ve dilimleme, sık kullanılan metotlar, değiştirilemezlik, f-dizgileriyle biçimleme ve Unicode anlatılır. Türkçe karakterlerle çalışırken dikkat edilecek noktalar da yer alır.',
    'Indexing and slicing, the most useful string methods, why strings cannot be changed, formatting with f-strings, and how Unicode stores the characters of the world.'),
7: ('Liste oluşturma ve değiştirme, dilimleme, sıralama, liste üreteçleri, demetler ve açma işlemi incelenir. İki adın aynı listeyi göstermesinin sonuçları örneklenir.',
    'Creating and changing lists, slicing, sorting, list comprehensions, tuples and unpacking. The chapter shows what happens when two names refer to the same list.'),
8: ('Sözlüklerde anahtar ve değer kavramı, arama, sayma ve gruplama kalıpları ile kümeler ve küme işlemleri ele alınır. Anahtarla aramanın neden hızlı olduğu açıklanır.',
    'Keys and values, looking things up, counting and grouping with dictionaries, and sets with their operations. It also explains why finding a key is so fast.'),
9: ('Metin ve CSV dosyalarının okunması ve yazılması, with deyimi, try ve except ile hata yakalama ve raise kullanımı anlatılır.',
    'Reading and writing text and CSV files, the with statement, catching errors with try and except, and raising your own.'),
10: ('import yolları, kendi modülünü yazma, math, random, datetime, json ve pathlib modülleri ile sanal ortamlar ve pip ile paket kurma tanıtılır.',
     'Ways to import, writing your own module, a tour of math, random, datetime, json and pathlib, and installing packages with pip in a virtual environment.'),
11: ('Sınıf ve nesne, __init__ metodu, nitelikler ve metotlar, özel metotlar, kalıtım ve veri sınıfları küçük bir uygulama üzerinde işlenir.',
     'Classes and objects, __init__, attributes and methods, special methods, inheritance and data classes, built up through one small application.'),
12: ('Özyineli fonksiyonlar ve çağrı yığını, doğrusal ve ikili arama, basit sıralama yöntemleri, birleştirmeli sıralama ve çalışma süresinin girdi büyüklüğüyle nasıl arttığı incelenir.',
     'Recursive functions and the call stack, linear and binary search, simple sorting methods and merge sort, and how running time grows with the size of the input.'),
13: ('NumPy dizileri, vektörel işlemler, dizinleme ve maskeler, yayımlama kuralı ve rastgele sayılarla benzetim ele alınır.',
     'NumPy arrays, calculating with whole arrays at once, indexing and masks, the broadcasting rule, and simulation with random numbers.'),
14: ('pandas ile tablo okuma, süzme, gruplama, tabloları birleştirme ve eksik veriyle çalışma, Matplotlib ile çizgi, sütun, dağılım grafikleri ve histogram işlenir. Bölüm küçük bir veri analizi çalışmasıyla tamamlanır.',
     'Reading, filtering, grouping and joining tables with pandas, dealing with missing data, and drawing line, bar and scatter charts and histograms with Matplotlib. It ends with a small analysis from start to finish.'),
}
BAS = '''---
title: "Programming with Python"
description: "A first programming course in Python, from print to data analysis: slides, study questions and lecture notes with code that runs in the browser."
lang_toggle: true
collection: teaching
type: "Undergraduate"
permalink: /teaching/programming-with-python/
venue: "Giresun University, Computer Engineering"
date: 2026-12-29
location: "Giresun, Turkey"
og_image: https://sercankulcu.github.io/images/og/programming-with-python.jpg
course_language: [tr, en]
---

![Course illustration: Programming with Python](/images/teaching/teaching-programming-with-python-thumb.webp){: .align-left width="200" height="150" fetchpriority="high" decoding="async" style="float: left; margin-right: 10px;"}
This course teaches programming from the very beginning, using Python. No earlier experience is needed. The first part covers the basic tools: variables, decisions, loops and functions. The second works with text, lists, dictionaries and files. After that come modules, classes and a first look at algorithms, and the last two chapters use NumPy, pandas and Matplotlib to analyse data and draw charts. The code in the lecture notes runs in the browser, so you can change an example and see the result without installing anything.

'''


def blok(dil):
    tr = dil == 'tr'
    o = ['\n<div data-lt="%s" lang="%s" markdown="1">\n' % (dil, dil)]
    kisim = {k[0]: k[1 if tr else 2] for k in KISIM}
    o.append(py_links.kitap('python', dil))
    soz = py_links.sozluk('python', dil)
    if soz:
        o.append('\n---\n\n## %s\n\n%s' % ('Başlangıç Kaynakları' if tr else 'Getting Started', soz))
    for b in BOLUM:
        no = b[0]
        o.append('\n---\n')
        if no in kisim:
            o.append('\n## %s\n' % kisim[no])
        o.append('\n### %s\n\n%s\n' % (ad(dil, no), METIN[no][0 if tr else 1]))
        if os.path.exists(os.path.join(OUT, yol(dil, no, 'sunum'))):
            o.append('\n- ' + ' · '.join('[%s](/files/python/%s)' % (e, yol(dil, no, t)) for t, e in (
                ('sunum', '🖼️ Sunum' if tr else '🖼️ Slides'), ('not', '📖 Ders notu' if tr else '📖 Lecture notes'), ('soru', '📝 Sorular' if tr else '📝 Questions'))).replace(' · ', py_links.pdf('python', os.path.basename(yol(dil, no, 'sunum'))[:-5]) + ' · ', 1) + '\n')
    o.append('\n</div>\n')
    return ''.join(o)


p = os.path.join(REPO, '_teaching', 'programming-with-python.md')
with open(p, 'w', encoding='utf8', newline='\n') as f:
    f.write(BAS + blok('tr') + blok('en'))
print(p)
