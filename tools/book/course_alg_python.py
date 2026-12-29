# -*- coding: utf-8 -*-
"""Python ile Algoritmalar kitabi: 11 ders notu + sozluk eki."""
import notes_book

PREFACE = '''
<p>Aynı problemi çözen iki algoritmadan biri bir saniyede, öteki bir günde bitebilir. Bu kitap, aradaki
farkın nereden geldiğini açıklar: algoritmaların doğruluğu nasıl gösterilir, zaman ve bellek
gereksinimi nasıl hesaplanır, sıralama, arama, çizge ve dizgi problemlerinde hangi yöntem ne zaman
seçilir. Örnekler Python ile yazılmıştır.</p>

<p>Kitap üç kısımdır. __PARTS__</p>

<p>Okurun Python'da fonksiyon ve sınıf yazabildiği, listeleri, sözlükleri, yığınları ve kuyrukları
tanıdığı varsayılır. Bu konular <em>Python ile Programlama</em> ve <em>Python ile Veri Yapıları</em>
kitaplarındadır.</p>

<p>Her bölüm öğrenme çıktılarıyla açılır. Tanımlar, teoremler, çözülmüş örnekler ve sık yapılan
hatalar adlandırılmış kutulardadır. Kod parçalarının altında programın gerçek çıktısı verilir;
adım adım izlemeler ise yapılan işlemleri tek tek gösterir. Bölüm bir özet, cevaplarıyla birlikte
<em>Kendini Dene</em> soruları ve kaynakçayla kapanır. Kitabın sonundaki sözlük, İngilizce
terimlerin derste kullanılan Türkçe karşılıklarını ve kısa tanımlarını verir.</p>
'''

notes_book.setup(
    globals(),
    folder='alg_python',
    course_page='algorithms-with-python.md',
    title='Python ile Algoritmalar',
    subtitle='Tasarım, Analiz ve Uygulama',
    extra_css=['../python/slides/deck/python.css'],
    output='alg_python/Python-ile-Algoritmalar.pdf',
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'Python ile algoritmalar ders kitabı: karmaşıklık, sıralama, arama, çizge ve dizgi algoritmaları',
          '/Keywords': 'algoritmalar, Python, karmaşıklık, sıralama, arama, çizge, dizgi, ders kitabı'},
    preface=PREFACE,
    colophon='''<p>Sunumlar, çalışma soruları, simülatörler ve kodu tarayıcıda çalıştıran ders notları o sayfadadır.</p>''',
)
