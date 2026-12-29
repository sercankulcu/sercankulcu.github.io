# -*- coding: utf-8 -*-
"""Python ile Veri Yapıları kitabi: 14 ders notu + sozluk eki."""
import notes_book

PREFACE = '''
<p>Bir programın hızı çoğu zaman, verisini nasıl sakladığına bağlıdır. Bu kitap, veriyi düzenlemenin
temel yollarını ve her birinin hangi işlemi hızlandırdığını anlatır. Örnekler Python ile
yazılmıştır. Yapılar önce sıfırdan kurulur, ardından Python'un hazır <code>list</code>,
<code>dict</code>, <code>set</code>, <code>deque</code> ve <code>heapq</code> araçlarıyla
karşılaştırılır.</p>

<p>Kitap dört kısımdır. __PARTS__</p>

<p>Okurun Python'da fonksiyon, liste, sözlük ve sınıf yazabildiği varsayılır. Bu konular
<em>Python ile Programlama</em> kitabının ilk on bir bölümünde anlatılır.</p>

<p>Her bölüm öğrenme çıktılarıyla açılır. Tanımlar, teoremler, çözülmüş örnekler ve sık yapılan
hatalar adlandırılmış kutulardadır. Kod parçalarının altında programın gerçek çıktısı verilir;
adım adım izlemeler ise yapılan işlemleri tek tek gösterir. Bölüm bir özet, cevaplarıyla birlikte
<em>Kendini Dene</em> soruları ve kaynakçayla kapanır. Kitabın sonundaki sözlük, İngilizce
terimlerin derste kullanılan Türkçe karşılıklarını ve kısa tanımlarını verir.</p>
'''

notes_book.setup(
    globals(),
    folder='ds_python',
    course_page='data-structures-with-python.md',
    title='Python ile Veri Yapıları',
    subtitle='Tasarım, Çözümleme ve Uygulama',
    extra_css=['../python/slides/deck/python.css'],
    output='ds_python/Python-ile-Veri-Yapilari.pdf',
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'Python ile veri yapıları ders kitabı: algoritma çözümlemesi, diziler, bağlı listeler, yığınlar, kuyruklar, ağaçlar, yığıtlar, karma tablolar ve çizgeler',
          '/Keywords': 'veri yapıları, Python, algoritma çözümlemesi, ağaçlar, çizgeler, ders kitabı'},
    preface=PREFACE,
    colophon='''<p>Sunumlar, çalışma soruları, simülatörler ve kodu tarayıcıda çalıştıran ders notları o sayfadadır.</p>''',
)
