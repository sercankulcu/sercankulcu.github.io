# -*- coding: utf-8 -*-
"""Python ile Programlama kitabi: 14 ders notu + terim sozlugu eki."""
import notes_book

PREFACE = '''
<p>Bu kitap, programlamaya Python ile başlayanlar için yazılmıştır ve önceden programlama
bilgisi gerektirmez. Konular küçük adımlarla ilerler: önce tek satırlık programlar yazılır,
son bölümde ise bir veri dosyası baştan sona incelenir. Bölümlerin sırası, Python ile
Programlama dersinin sunumlarıyla aynıdır.</p>

<p>Kitap dört kısımdır. __PARTS__</p>

<p>Her bölüm öğrenme çıktılarıyla açılır. Tanımlar, çözülmüş örnekler ve sık yapılan hatalar
adlandırılmış kutulardadır. Kod parçalarının altında programın gerçek çıktısı yer alır; örnekler
okunurken bilgisayarda da yazılıp denenirse konular daha kolay yerleşir. Bölüm, bir özet ve
cevaplarıyla birlikte <em>Kendini dene</em> soruları ve kaynaklarla kapanır. Kitabın sonunda,
İngilizce terimlerin derste kullanılan Türkçe karşılıklarını ve kısa tanımlarını veren bir
sözlük vardır.</p>

<p>Örnekler Python 3 ile yazılmıştır. İlk on iki bölüm için Python'un kendisi yeterlidir; son iki
bölümde NumPy, pandas ve Matplotlib paketleri de kullanılır. Notların web sayfalarında bütün
örnekler hiçbir şey kurmadan tarayıcıda çalıştırılıp değiştirilebilir.</p>
'''

notes_book.setup(
    globals(),
    folder='python',
    course_page='programming-with-python.md',
    title='Python ile Programlama',
    subtitle='İlk Programdan Veri Analizine',
    output='python/Python-ile-Programlama.pdf',
    extra_css=['slides/deck/python.css'],
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'Python ile programlamaya giriş kitabı: değişkenler, karar yapıları, döngüler, fonksiyonlar, '
                      'dizgiler, listeler, sözlükler, dosyalar, sınıflar, özyineleme, NumPy ve pandas',
          '/Keywords': 'Python, programlamaya giriş, programlama, NumPy, pandas, Matplotlib, ders kitabı'},
    preface=PREFACE,
    colophon='''<p>Sunumlar, çalışma soruları ve kodu tarayıcıda çalıştıran ders notları o sayfadadır.</p>''',
)
