---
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

<div data-lt="tr" lang="tr" markdown="1">

---

## Ders Kitabı

[📕 Python ile Veri Yapıları: Tasarım, Çözümleme ve Uygulama (PDF, 19 MB)](https://sercankulcu.github.io/courses-pdfs/ds_python/Python-ile-Veri-Yapilari.pdf)

---

## Başlangıç Kaynakları

* [Python ile Programlama dersi](/teaching/programming-with-python/?lang=tr) (gereken ön bilgi: Bölüm 1–11)
* [Veri Yapılarında Önemli İsimler](/files/data_structures/Onemli_Isimler.html)
* [Terim Sözlüğü](/files/ds_python/Sozluk.html)

---

## Kısım I: Temeller

### Bölüm 1: Giriş

Veri yapıları, verinin bellekte nasıl düzenleneceğini ve ona nasıl erişileceğini belirler. Bu bölümde verinin sayısal ortamda nasıl temsil edildiği, Python'da adlar ve nesneler, referans kopyalama ve tür ipuçları ele alınır. Soyut veri tipi (hangi işlemlerin sunulduğu) ile veri yapısı (bu işlemlerin nasıl gerçeklendiği) arasındaki ayrım bir yığın örneğiyle gösterilir. Bölüm, veri yapısı seçimi ve dersteki temel yapıların kısa bir karşılaştırma tablosuyla kapanır.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_01_Giris.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_01_Giris.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_01_Giris_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_01_Giris_Calisma_Sorulari.html)

---

### Bölüm 2: Algoritma Analizi

Algoritma analizi, çözümleri uygulamadan önce karşılaştırmayı sağlar. Deneysel ölçüm ve katlama deneyi çalışma süresinin pratikte nasıl büyüdüğünü gösterir; ilkel işlemleri saymak ise makineden bağımsız bir ölçü verir. Büyük O, büyük Omega ve büyük Teta üst, alt ve sıkı sınırları anlatır; en iyi, ortalama ve en kötü durum ayrı ayrı incelenir. Döngü kalıpları, doğrusal ve ikili arama ile önek ortalamaları kodun yapısının karmaşıklığı nasıl belirlediğini gösterir. Alan karmaşıklığı, doğruluk ve sağlamlık da bu bölümdedir.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_02_Algoritma_Analizi.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_02_Algoritma_Analizi.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_02_Algoritma_Analizi_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_02_Algoritma_Analizi_Calisma_Sorulari.html)

---

### Bölüm 3: Diziler

Dizi, öğeleri bellekte ardışık yerleşen en temel veri yapısıdır; her öğeye indisiyle sabit sürede erişilir. Python'da listeyi dizi olarak kullanma, kopyalama, array modülü ve çok boyutlu diziler; ortalama, ortanca, mod ve tersine çevirme gibi temel dizi algoritmaları; matris işlemleri ve küçük bir XOX oyunu bu bölümde yer alır. Erişimin O(1), araya ekleme ve silmenin ise öğe kaydırma yüzünden O(n) olduğu gösterilir; seçimli ve eklemeli sıralama da dizi üzerinde incelenir.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_03_Diziler.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_03_Diziler.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_03_Diziler_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_03_Diziler_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Dizi Simülatörü](/files/data_structures/sunumlar/Bolum_03_Dizi_Simulatoru.html)

---

### Bölüm 4: Özyineleme

Özyineleme, bir problemi taban durumuna ulaşana kadar aynı problemin daha küçük örneklerine indirger. Her özyinelemeli çağrı çağrı yığınında kendi çerçevesini alır; bir özyinelemeli fonksiyonu izlemek bu çerçevelerin eklenip çıkarılmasını izlemektir. Doğrusal özyineleme (toplam, tersine çevirme, hızlı üs alma), ikili özyineleme (Fibonacci, ikili arama), Hanoi Kuleleri ve geri izleme örnekleri (alt kümeler, permütasyonlar) adım adım incelenir. Yineleme bağıntıları özyinelemeli algoritmaların zaman ve alan maliyetini verir; kuyruk özyinelemesi ve döngüye çevirme ile bölüm tamamlanır.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_04_Ozyineleme.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_04_Ozyineleme.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_04_Ozyineleme_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_04_Ozyineleme_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Hanoi Kuleleri Simülatörü](/files/data_structures/sunumlar/Bolum_04_Hanoi_Kuleleri_Simulatoru.html)

---

## Kısım II: Doğrusal Yapılar

### Bölüm 5: Bağlı Listeler

Bağlı liste, her biri veri ve bir sonraki düğüme referans taşıyan düğümlerden oluşur. Ardışık bellek gerektirmediği için başa ekleme ve silme sabit sürede yapılır; buna karşılık rastgele erişim yoktur ve bir öğeye ulaşmak için baştan gezinmek gerekir. Tek yönlü listede gezinme, ekleme, silme, tersine çevirme, tekrarları kaldırma ve sıralı listeleri birleştirme; çift yönlü listede bekçi düğümler; dairesel listede döngü tespiti ve döndürme bu bölümün konularıdır.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_05_Bagli_Listeler.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_05_Bagli_Listeler.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_05_Bagli_Listeler_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_05_Bagli_Listeler_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Bağlı Liste Simülatörü](/files/data_structures/sunumlar/Bolum_05_Bagli_Liste_Simulatoru.html) · [Çift Yönlü Bağlı Liste Simülatörü](/files/data_structures/sunumlar/Bolum_05_Cift_Yonlu_Bagli_Liste_Simulatoru.html) · [Dairesel Bağlı Liste Simülatörü](/files/data_structures/sunumlar/Bolum_05_Dairesel_Bagli_Liste_Simulatoru.html)

---

### Bölüm 6: Liste ADT ve Python Koleksiyonları

Liste, öğelerin sıralı bir dizisini temsil eden soyut veri tipidir; büyüyüp küçülebilir ve ekleme, silme, erişim ve gezinme işlemlerini destekler. Python'un koleksiyon hiyerarşisi (Iterable, Collection, Sequence), yineleyiciler ve üreteçlerle gezinme ve gezinirken güvenli silme bu bölümde ele alınır. list türünün dinamik dizi olarak büyümesi ve amortize analizi, deque ile karşılaştırması, konumsal liste ADT'si ve demetler de incelenir.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_06_Liste_ADT_ve_Python_Koleksiyonlari.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_06_Liste_ADT_ve_Python_Koleksiyonlari.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_06_Liste_ADT_ve_Python_Koleksiyonlari_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_06_Liste_ADT_ve_Python_Koleksiyonlari_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Liste ADT Simülatörü](/files/data_structures/sunumlar/Bolum_06_Liste_ADT_Simulatoru.html)

---

### Bölüm 7: Yığınlar

Yığın, son giren ilk çıkar (LIFO) ilkesiyle çalışır: ekleme (push) ve çıkarma (pop) yalnızca üstten yapılır. Yığın ADT'si, dizi ve bağlı liste ile gerçeklenmesi ve işlemlerin maliyeti ele alınır. Geri/ileri gezinme, çağrı yığını, parantez kontrolü, sonraki büyük öğe, en küçük öğeyi tutan yığın, Hanoi Kulelerinin yığınla çözümü ve stock span problemi yığının uygulamalarıdır. Ara ek (infix), önek (prefix) ve sonek (postfix) gösterimleri arasında dönüşüm ve sonek ifadelerin değerlendirilmesi bölümü tamamlar.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_07_Yiginlar.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_07_Yiginlar.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_07_Yiginlar_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_07_Yiginlar_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Yığın Simülatörü](/files/data_structures/sunumlar/Bolum_07_Yigin_Simulatoru.html) · [Infix → Prefix Simülatörü](/files/data_structures/sunumlar/Bolum_07_Infix_Prefix_Simulatoru.html) · [Infix → Postfix Simülatörü](/files/data_structures/sunumlar/Bolum_07_Infix_Postfix_Simulatoru.html) · [Stock Span](/files/data_structures/sunumlar/Bolum_07_Stock_Span_Simulatoru.html)

---

### Bölüm 8: Kuyruklar ve Deque

Kuyruk, ilk giren ilk çıkar (FIFO) ilkesiyle çalışır: öğeler bir uçtan eklenir (enqueue), öbür uçtan çıkarılır (dequeue). Basit dizi kuyruğunun sorunu, dairesel kuyruk ve indis formülleri, dolu/boş ayrımı, kuyruğun büyütülmesi ve bağlı liste ile gerçekleme bu bölümdedir. İki uçtan da ekleme ve çıkarmaya izin veren deque, kayan pencere maksimumu gibi problemlerde kullanılır. Round robin çizelgeleme, Josephus problemi, ikilik sayıların üretilmesi ve iki yığınla kuyruk uygulama örnekleridir.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_08_Kuyruklar_ve_Deque.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_08_Kuyruklar_ve_Deque.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_08_Kuyruklar_ve_Deque_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_08_Kuyruklar_ve_Deque_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Kuyruk Simülatörü](/files/data_structures/sunumlar/Bolum_08_Kuyruk_Simulatoru.html) · [Deque Simülatörü](/files/data_structures/sunumlar/Bolum_08_Deque_Simulatoru.html) · [Dairesel Kuyruk Simülatörü](/files/data_structures/sunumlar/Bolum_08_Dairesel_Kuyruk_Simulatoru.html) · [Round Robin Çizelgeleyici Simülatörü](/files/data_structures/sunumlar/Bolum_08_Round_Robin_Cizelgeleyici_Simulatoru.html)

---

## Kısım III: Ağaçlar

### Bölüm 9: Ağaçlar

Ağaç, düğümlerin kenarlarla bağlandığı hiyerarşik bir yapıdır: bir kökten başlar, her düğümün tek ebeveyni ve birden çok çocuğu olabilir. Dosya sistemleri, kurum şemaları ve HTML belgeleri ağaçla temsil edilir. Derece, derinlik ve yükseklik gibi temel kavramlar, ikili ağaç türleri (dolu, tam, mükemmel) ve özellikleri, dizi ve bağlı gösterimler incelenir. Kök önde, kök ortada, kök sonda ve düzey sırası gezinmeleri hem özyinelemeli hem yığın ve kuyrukla gerçeklenir; ifade ağaçları ve özyinelemeli ağaç fonksiyonları (boyut, yükseklik, yaprak sayısı) uygulamalardır.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_09_Agaclar.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_09_Agaclar.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_09_Agaclar_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_09_Agaclar_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Genel Ağaç Simülatörü](/files/data_structures/sunumlar/Bolum_09_Genel_Agac_Simulatoru.html)

---

### Bölüm 10: Arama Ağaçları

İkili arama ağacında (BST) her düğümün sol alt ağacındaki anahtarlar düğümünkinden küçük, sağ alt ağacındakiler büyüktür. Arama, ekleme ve silme O(h) sürer; h ağacın yüksekliğidir. Dengeli ağaçta bu O(log n) olur, en kötü durumda O(n)'ye düşer. BST'de arama, ekleme, ardıl ve öncül, üç durumlu silme ve aralık sorguları incelendikten sonra yüksekliği sınırlı tutan AVL, kırmızı-siyah ve splay ağaçları ele alınır. Diskteki veriler için B-ağacı ve B+ ağacı gibi çok yollu arama ağaçları düğüm başına çok sayıda anahtar tutarak ağacı sığ tutar.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_10_Arama_Agaclari.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_10_Arama_Agaclari.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_10_Arama_Agaclari_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_10_Arama_Agaclari_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [İkili Arama Ağacı Simülatörü](/files/data_structures/sunumlar/Bolum_10_Ikili_Arama_Agaci_Simulatoru.html) · [Kırmızı-Siyah Ağaç Simülatörü](/files/data_structures/sunumlar/Bolum_10_Kirmizi_Siyah_Agac_Simulatoru.html) · [AVL Ağacı Simülatörü](/files/data_structures/sunumlar/Bolum_10_AVL_Agaci_Simulatoru.html) · [Splay Ağacı Simülatörü](/files/data_structures/sunumlar/Bolum_10_Splay_Agaci_Simulatoru.html) · [B-Ağacı Simülatörü](/files/data_structures/sunumlar/Bolum_10_B_Agaci_Simulatoru.html) · [B+ Ağacı Simülatörü](/files/data_structures/sunumlar/Bolum_10_B_Arti_Agaci_Simulatoru.html)

---

### Bölüm 11: Öncelikli Kuyruklar ve Heap

Öncelikli kuyruk, her seferinde en yüksek (ya da en düşük) öncelikli öğeyi çıkaran soyut veri tipidir. Sırasız ve sıralı listeyle gerçeklemenin maliyetleri karşılaştırıldıktan sonra ikili heap incelenir: max-heap'te her ebeveyn çocuklarından büyük ya da onlara eşittir. Dizi gösterimi, yukarı ve aşağı süzmeyle (up-heap, down-heap) ekleme ve silme, uyarlanabilir öncelikli kuyruk, O(n) sürede heap oluşturma ve heap sort bu bölümdedir. Python'un heapq modülü, k'inci en büyük öğe ve öncelikli çizelgeleyici uygulama örnekleridir.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_11_Oncelikli_Kuyruklar_ve_Heap.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_11_Oncelikli_Kuyruklar_ve_Heap.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_11_Oncelikli_Kuyruklar_ve_Heap_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_11_Oncelikli_Kuyruklar_ve_Heap_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [İkili Heap Simülatörü](/files/data_structures/sunumlar/Bolum_11_Ikili_Heap_Simulatoru.html) · [Öncelikli Kuyruk Simülatörü](/files/data_structures/sunumlar/Bolum_11_Oncelikli_Kuyruk_Simulatoru.html)

---

## Kısım IV: Eşlemeler, Kümeler ve Çizgeler

### Bölüm 12: Eşlemeler ve Hash Tabloları

Eşleme (map), anahtarları değerlere bağlayan soyut veri tipidir. Hash tablosu, bir hash fonksiyonuyla anahtardan bir kova indisi hesaplar ve iyi dağılan anahtarlarla ekleme, silme ve aramayı ortalamada O(1) sürede yapar; en kötü durumda bu O(n)'ye çıkabilir. İyi bir hash fonksiyonunun özellikleri, Python'daki __eq__/__hash__ sözleşmesi, çakışmaları çözmek için ayrı zincirleme ve açık adresleme (doğrusal yoklama, karesel yoklama, çift hash), yük faktörü ve yeniden boyutlandırma bu bölümün konularıdır. Python sözlüğünün iç yapısı ve iki toplam gibi uygulamalarla bölüm tamamlanır.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_12_Eslemeler_ve_Hash_Tablolari.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_12_Eslemeler_ve_Hash_Tablolari.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_12_Eslemeler_ve_Hash_Tablolari_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_12_Eslemeler_ve_Hash_Tablolari_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Hash Tablosu Simülatörü](/files/data_structures/sunumlar/Bolum_12_Hash_Tablosu_Simulatoru.html) · [Eşleme Simülatörü](/files/data_structures/sunumlar/Bolum_12_Esleme_Simulatoru.html) · [Açık Adresleme Simülatörü](/files/data_structures/sunumlar/Bolum_12_Acik_Adresleme_Simulatoru.html)

---

### Bölüm 13: Kümeler ve Ayrık Kümeler

Küme, birbirinden farklı öğelerin sırasız topluluğudur; tekrar eden öğe içermez. Birleşim, kesişim ve fark işlemleri, Python'un set türü ve hash tabanlı, ağaç tabanlı ve bit vektörü ile gerçeklemeler karşılaştırılır; çoklu küme ve çoklu eşleme de ele alınır. Ayrık kümeler (union-find) yapısı, boyuta ya da rütbeye göre birleştirme ve yol kısaltmayla bağlantı sorgularını neredeyse sabit amortize sürede yanıtlar; bağlantılı bileşen sayma bunun bir uygulamasıdır.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_13_Kumeler_ve_Ayrik_Kumeler.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_13_Kumeler_ve_Ayrik_Kumeler.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_13_Kumeler_ve_Ayrik_Kumeler_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_13_Kumeler_ve_Ayrik_Kumeler_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Küme ADT Simülatörü](/files/data_structures/sunumlar/Bolum_13_Kume_ADT_Simulatoru.html) · [Ayrık Kümeler Simülatörü](/files/data_structures/sunumlar/Bolum_13_Ayrik_Kumeler_Simulatoru.html)

---

### Bölüm 14: Çizgeler

Çizge, nesneler arasındaki ilişkileri düğümler ve kenarlarla temsil eder. Ağaçlardan farklı olarak döngü ve iki düğüm arasında birden çok yol içerebilir; yönlü ya da yönsüz, ağırlıklı ya da ağırlıksız olabilir. Sosyal ağlar, yol haritaları ve bilgisayar ağları çizgeyle modellenir. Komşuluk matrisi ve komşuluk listesi gösterimleri, genişlik öncelikli (BFS) ve derinlik öncelikli (DFS) arama, bağlantılı bileşenler, iki parçalı çizgeler, topolojik sıralama ve yönlü döngü tespiti incelenir. Ağırlıksız en kısa yol ve Dijkstra algoritmasından sonra minimum kapsayan ağaç problemi ayrık kümelerle Kruskal, öncelikli kuyrukla Prim algoritması üzerinden çözülür.

- [🖼️ Sunum](/files/ds_python/sunumlar/Bolum_14_Cizgeler.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Bolum_14_Cizgeler.pdf) · [📖 Ders notu](/files/ds_python/notlar/Bolum_14_Cizgeler_Ders_Notu.html) · [📝 Sorular](/files/ds_python/sunumlar/Bolum_14_Cizgeler_Calisma_Sorulari.html)
- 🕹️ **Simülatörler:** [Yönsüz Çizge Simülatörü](/files/data_structures/sunumlar/Bolum_14_Yonsuz_Cizge_Simulatoru.html) · [Yönlü Çizge Simülatörü](/files/data_structures/sunumlar/Bolum_14_Yonlu_Cizge_Simulatoru.html) · [Dijkstra Algoritması Simülatörü](/files/data_structures/sunumlar/Bolum_14_Dijkstra_Algoritmasi_Simulatoru.html) · [Ders Ön Koşul Planlayıcı Simülatörü](/files/data_structures/sunumlar/Bolum_14_Ders_On_Kosul_Planlayici_Simulatoru.html) · [Rubik Küpü Simülatörü](/files/data_structures/sunumlar/Bolum_14_Rubik_Kupu_Simulatoru.html) · [Türkiye Yol Ağı Simülatörü](/files/data_structures/sunumlar/Bolum_14_Turkiye_Yol_Agi_Simulatoru.html)

</div>

<div data-lt="en" lang="en" markdown="1">

---

## Textbook

[📕 Data Structures with Python: Design, Analysis and Practice — the course book (PDF, 17 MB)](https://sercankulcu.github.io/courses-pdfs/ds_python/Data-Structures-with-Python.pdf)

---

## Getting Started

* [Programming with Python](/teaching/programming-with-python/?lang=en) (Chapters 1–11 are the background you need)
* [Important People in Data Structures](/files/data_structures/Important_People.html)
* [Dictionary of Terms](/files/ds_python/Dictionary.html)

---

## Part I: Foundations

### Chapter 1: Introduction

A data structure decides how data sits in memory and how we get at it. This chapter starts with how text, numbers, images and sound become bits, then turns to Python: names and objects, what copying a reference really copies, and what type hints are for. A stack example draws the line between an abstract data type, which says what the operations are, and a data structure, which says how they are carried out. The chapter ends with how to choose a structure and a side-by-side look at the ones covered in the course.

- [🖼️ Slides](/files/ds_python/slides/Chapter_01_Introduction.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_01_Introduction.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_01_Introduction_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_01_Introduction_Study_Questions.html)

---

### Chapter 2: Algorithm Analysis

Algorithm analysis lets us compare solutions before we write them. Timing experiments and the doubling test show how running time grows in practice, while counting primitive operations gives a measure that doesn't depend on the machine. Big O, Big Omega and Big Theta express upper, lower and tight bounds, and we look at best, average and worst cases separately. Loop patterns, linear and binary search, and prefix averages show how the shape of the code sets its cost. The chapter also covers space complexity, correctness and robustness.

- [🖼️ Slides](/files/ds_python/slides/Chapter_02_Algorithm_Analysis.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_02_Algorithm_Analysis.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_02_Algorithm_Analysis_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_02_Algorithm_Analysis_Study_Questions.html)

---

### Chapter 3: Arrays

The array is the simplest data structure: its elements sit side by side in memory, and any of them can be reached by index in constant time. We use Python lists as arrays, copy them, meet the array module and two-dimensional tables, and write the everyday array algorithms (mean, median, mode, reversal) along with matrix operations and a small tic-tac-toe game. Access is O(1), but inserting or deleting in the middle is O(n) because the other elements have to shift; selection sort and insertion sort round out the chapter.

- [🖼️ Slides](/files/ds_python/slides/Chapter_03_Arrays.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_03_Arrays.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_03_Arrays_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_03_Arrays_Study_Questions.html)
- 🕹️ **Simulators:** [Array Simulator](/files/data_structures/slides/Chapter_03_Array_Simulator.html)

---

### Chapter 4: Recursion

Recursion solves a problem by reducing it to smaller copies of itself until it reaches a base case. Each call gets its own frame on the call stack, so tracing a recursive function means watching frames being pushed and popped. We work step by step through linear recursion (summing, reversing, fast exponentiation), binary recursion (Fibonacci, binary search), the Towers of Hanoi and backtracking (subsets, permutations). Recurrence relations give the time and space a recursive algorithm needs, and the chapter closes with tail recursion and turning recursion into a loop.

- [🖼️ Slides](/files/ds_python/slides/Chapter_04_Recursion.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_04_Recursion.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_04_Recursion_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_04_Recursion_Study_Questions.html)
- 🕹️ **Simulators:** [Tower of Hanoi Simulator](/files/data_structures/slides/Chapter_04_Towers_of_Hanoi_Simulator.html)

---

## Part II: Linear Structures

### Chapter 5: Linked Lists

A linked list is a chain of nodes, each holding a value and a reference to the next node. Because it needs no contiguous block of memory, inserting or removing at the front takes constant time; the price is that there is no random access, so reaching an element means walking from the head. For singly linked lists we cover traversal, insertion, deletion, reversal, removing duplicates and merging sorted lists; for doubly linked lists, sentinel nodes; and for circular lists, cycle detection and rotation.

- [🖼️ Slides](/files/ds_python/slides/Chapter_05_Linked_Lists.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_05_Linked_Lists.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_05_Linked_Lists_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_05_Linked_Lists_Study_Questions.html)
- 🕹️ **Simulators:** [Linked List Simulator](/files/data_structures/slides/Chapter_05_Linked_List_Simulator.html) · [Doubly Linked List Simulator](/files/data_structures/slides/Chapter_05_Doubly_Linked_List_Simulator.html) · [Circular Linked List Simulator](/files/data_structures/slides/Chapter_05_Circular_Linked_List_Simulator.html)

---

### Chapter 6: The List ADT and Python Collections

The list is the abstract data type for an ordered sequence that can grow and shrink, with operations to add, remove, get and traverse elements. This chapter walks through Python's collection hierarchy (Iterable, Collection, Sequence), iterators and generators, and removing elements safely while iterating. We look at how a list grows as a dynamic array and why its appends are cheap on average, compare it with deque, and cover the positional list ADT and tuples.

- [🖼️ Slides](/files/ds_python/slides/Chapter_06_The_List_ADT_and_Python_Collections.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_06_The_List_ADT_and_Python_Collections.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_06_The_List_ADT_and_Python_Collections_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_06_The_List_ADT_and_Python_Collections_Study_Questions.html)
- 🕹️ **Simulators:** [List ADT Simulator](/files/data_structures/slides/Chapter_06_List_ADT_Simulator.html)

---

### Chapter 7: Stacks

A stack is last in, first out (LIFO): items are added (push) and removed (pop) only at the top. We define the stack ADT, implement it with an array and with a linked list, and analyze the cost of each operation. The applications are many: back and forward navigation, the call stack, bracket matching, the next greater element, a stack that tracks its minimum, the Towers of Hanoi with an explicit stack, and the stock span problem. The chapter ends with converting between infix, prefix and postfix notation and evaluating postfix expressions.

- [🖼️ Slides](/files/ds_python/slides/Chapter_07_Stacks.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_07_Stacks.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_07_Stacks_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_07_Stacks_Study_Questions.html)
- 🕹️ **Simulators:** [Stack Simulator](/files/data_structures/slides/Chapter_07_Stack_Simulator.html) · [Infix → Prefix Simulator](/files/data_structures/slides/Chapter_07_Infix_to_Prefix_Simulator.html) · [Infix → Postfix Simulator](/files/data_structures/slides/Chapter_07_Infix_to_Postfix_Simulator.html) · [Stock Span](/files/data_structures/slides/Chapter_07_Stock_Span_Simulator.html)

---

### Chapter 8: Queues and Deques

A queue is first in, first out (FIFO): items join at one end (enqueue) and leave from the other (dequeue). We see why a simple array queue runs into trouble, then build a circular queue with its index formulas, tell a full queue from an empty one, grow it when needed, and implement it with a linked list. The deque, which allows adding and removing at both ends, solves problems such as the sliding-window maximum. Round-robin scheduling, the Josephus problem, generating binary numbers and a queue built from two stacks are worked examples.

- [🖼️ Slides](/files/ds_python/slides/Chapter_08_Queues_and_Deques.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_08_Queues_and_Deques.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_08_Queues_and_Deques_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_08_Queues_and_Deques_Study_Questions.html)
- 🕹️ **Simulators:** [Queue Simulator](/files/data_structures/slides/Chapter_08_Queue_Simulator.html) · [Deque Simulator](/files/data_structures/slides/Chapter_08_Deque_Simulator.html) · [Circular Queue Simulator](/files/data_structures/slides/Chapter_08_Circular_Queue_Simulator.html) · [Round-Robin Scheduler Simulator](/files/data_structures/slides/Chapter_08_Round_Robin_Scheduler_Simulator.html)

---

## Part III: Trees

### Chapter 9: Trees

A tree is a hierarchy of nodes joined by edges: it starts at a root, and every other node has exactly one parent and any number of children. File systems, organization charts and HTML documents are all trees. We cover the basic vocabulary (degree, depth, height), the kinds of binary trees (full, complete, perfect) and their properties, and how to store a tree in an array or with linked nodes. Preorder, inorder, postorder and level-order traversals are written both recursively and with an explicit stack or queue; expression trees and recursive tree functions such as size, height and leaf count put them to use.

- [🖼️ Slides](/files/ds_python/slides/Chapter_09_Trees.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_09_Trees.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_09_Trees_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_09_Trees_Study_Questions.html)
- 🕹️ **Simulators:** [General Tree Simulator](/files/data_structures/slides/Chapter_09_General_Tree_Simulator.html)

---

### Chapter 10: Search Trees

In a binary search tree (BST), every key in a node's left subtree is smaller than the node's key and every key in its right subtree is larger. Search, insertion and deletion take O(h), where h is the height of the tree — O(log n) when the tree is balanced, but O(n) in the worst case. After search, insertion, successor and predecessor, three-case deletion and range queries on a plain BST, we study the AVL, red-black and splay trees, which keep the height in check. For data on disk, multiway trees such as the B-tree and B+ tree pack many keys into each node so the tree stays shallow.

- [🖼️ Slides](/files/ds_python/slides/Chapter_10_Search_Trees.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_10_Search_Trees.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_10_Search_Trees_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_10_Search_Trees_Study_Questions.html)
- 🕹️ **Simulators:** [Binary Search Tree Simulator](/files/data_structures/slides/Chapter_10_Binary_Search_Tree_Simulator.html) · [Red-Black Tree Simulator](/files/data_structures/slides/Chapter_10_Red_Black_Tree_Simulator.html) · [AVL Tree Simulator](/files/data_structures/slides/Chapter_10_AVL_Tree_Simulator.html) · [Splay Tree Simulator](/files/data_structures/slides/Chapter_10_Splay_Tree_Simulator.html) · [B-Tree Simulator](/files/data_structures/slides/Chapter_10_B_Tree_Simulator.html) · [B+ Tree Simulator](/files/data_structures/slides/Chapter_10_B_Plus_Tree_Simulator.html)

---

### Chapter 11: Priority Queues and Heaps

A priority queue always removes the element with the highest (or lowest) priority. After comparing what unsorted and sorted lists cost, we turn to the binary heap: in a max-heap every parent is at least as large as its children. We store the heap in an array, insert and remove with up-heap and down-heap, update priorities in an adaptable priority queue, build a heap in O(n) time and use it for heap sort. Python's heapq module, finding the k-th largest element and a priority scheduler are worked examples.

- [🖼️ Slides](/files/ds_python/slides/Chapter_11_Priority_Queues_and_Heaps.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_11_Priority_Queues_and_Heaps.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_11_Priority_Queues_and_Heaps_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_11_Priority_Queues_and_Heaps_Study_Questions.html)
- 🕹️ **Simulators:** [Binary Heap Simulator](/files/data_structures/slides/Chapter_11_Binary_Heap_Simulator.html) · [Priority Queue Simulator](/files/data_structures/slides/Chapter_11_Priority_Queue_Simulator.html)

---

## Part IV: Maps, Sets and Graphs

### Chapter 12: Maps and Hash Tables

A map associates keys with values. A hash table turns a key into a bucket index with a hash function, and with well-spread keys it inserts, deletes and looks up in O(1) time on average, though the worst case can reach O(n). We discuss what makes a good hash function, Python's __eq__/__hash__ contract, and the two ways to resolve collisions — separate chaining and open addressing (linear probing, quadratic probing, double hashing) — along with the load factor and resizing. The chapter ends with a look inside Python's dict and applications such as two-sum.

- [🖼️ Slides](/files/ds_python/slides/Chapter_12_Maps_and_Hash_Tables.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_12_Maps_and_Hash_Tables.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_12_Maps_and_Hash_Tables_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_12_Maps_and_Hash_Tables_Study_Questions.html)
- 🕹️ **Simulators:** [Hash Table Simulator](/files/data_structures/slides/Chapter_12_Hash_Table_Simulator.html) · [Map Simulator](/files/data_structures/slides/Chapter_12_Map_Simulator.html) · [Open Addressing Simulator](/files/data_structures/slides/Chapter_12_Open_Addressing_Simulator.html)

---

### Chapter 13: Sets and Disjoint Sets

A set is an unordered collection of distinct elements. We implement union, intersection and difference, use Python's set type, and compare hash-based, tree-based and bit-vector implementations, then extend the idea to multisets and multimaps. The disjoint-set (union-find) structure, with union by size or rank and path compression, answers "are these two connected?" in nearly constant amortized time; counting connected components is one application.

- [🖼️ Slides](/files/ds_python/slides/Chapter_13_Sets_and_Disjoint_Sets.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_13_Sets_and_Disjoint_Sets.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_13_Sets_and_Disjoint_Sets_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_13_Sets_and_Disjoint_Sets_Study_Questions.html)
- 🕹️ **Simulators:** [Set ADT Simulator](/files/data_structures/slides/Chapter_13_Set_ADT_Simulator.html) · [Disjoint Sets Simulator](/files/data_structures/slides/Chapter_13_Disjoint_Sets_Simulator.html)

---

### Chapter 14: Graphs

A graph models relationships between objects with vertices and edges. Unlike a tree, it can have cycles and several paths between two vertices, and its edges may be directed or undirected, weighted or unweighted. Social networks, road maps and computer networks are all graphs. We cover adjacency-matrix and adjacency-list representations, breadth-first (BFS) and depth-first (DFS) search, connected components, bipartite graphs, topological sorting and directed cycle detection. After unweighted shortest paths and Dijkstra's algorithm, we solve the minimum spanning tree problem with Kruskal's algorithm, using disjoint sets, and Prim's algorithm, using a priority queue.

- [🖼️ Slides](/files/ds_python/slides/Chapter_14_Graphs.html) · [📄 PDF](https://sercankulcu.github.io/courses-pdfs/ds_python/pdf/Chapter_14_Graphs.pdf) · [📖 Notes](/files/ds_python/notes/Chapter_14_Graphs_Lecture_Notes.html) · [📝 Questions](/files/ds_python/slides/Chapter_14_Graphs_Study_Questions.html)
- 🕹️ **Simulators:** [Undirected Graph Simulator](/files/data_structures/slides/Chapter_14_Undirected_Graph_Simulator.html) · [Directed Graph Simulator](/files/data_structures/slides/Chapter_14_Directed_Graph_Simulator.html) · [Dijkstra's Algorithm Simulator](/files/data_structures/slides/Chapter_14_Dijkstras_Algorithm_Simulator.html) · [Course Prerequisite Planner Simulator](/files/data_structures/slides/Chapter_14_Course_Prerequisite_Planner_Simulator.html) · [Rubik's Cube Simulator](/files/data_structures/slides/Chapter_14_Rubiks_Cube_Simulator.html) · [Turkey Road Network Simulator](/files/data_structures/slides/Chapter_14_Turkey_Road_Network_Simulator.html)

</div>
