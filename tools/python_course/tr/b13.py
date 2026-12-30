OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 13 sunumu: NumPy dizileri, vektörel işlemler, dizinleme, maskeler, yayımlama kuralı ve rastgele sayılarla benzetim.',
    'not': 'Python ile Programlama dersi Bölüm 13 ders notu: NumPy dizisi oluşturma, vektörel hesap, maskeler, eksenler, yayımlama ve benzetim; çalıştırılabilen örnekler.',
    'soru': 'Python ile Programlama dersi Bölüm 13 çalışma soruları: NumPy dizileri, dilimler, maskeler, eksenler, yayımlama ve benzetim üzerine cevaplı sorular.',
}
KONULAR = ['NumPy dizisi', 'Vektörel işlemler', 'Dizinleme ve maskeler', 'İki boyutlu diziler', 'Yayımlama', 'Benzetim']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Diziler</strong><p>NumPy dizisi oluşturmak, biçimini ve veri tipini açıklamak.</p></div>
  <div class="ds-deck__card"><strong>Vektörel hesap</strong><p>Döngü yazmadan bütün diziyle hesap yapmak.</p></div>
  <div class="ds-deck__card"><strong>Seçme</strong><p>Dilim ve maske ile istenen öğeleri almak, eksen boyunca özetlemek.</p></div>
  <div class="ds-deck__card"><strong>Benzetim</strong><p>Yayımlama kuralını uygulamak ve rastgele sayılarla deney yapmak.</p></div>
</div>'''),
('NumPy dizisi', 'NumPy Neden Gerekli?', '', '''
<ul>
  <li><strong>NumPy</strong>, sayısal hesaplama için yazılmış bir kütüphanedir. Python ile birlikte gelmez, <code>pip install numpy</code> ile kurulur.</li>
  <li>pandas, SciPy ve scikit-learn gibi kütüphaneler NumPy dizilerini kullanır.</li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th></th><th>Liste</th><th>NumPy dizisi</th></tr></thead>
  <tbody>
    <tr><td><strong>Öğe tipi</strong></td><td>Her öğe farklı tipte olabilir</td><td>Bütün öğeler aynı tiptedir</td></tr>
    <tr><td><strong>Bellek</strong></td><td>Ayrı ayrı nesnelere başvurular</td><td>Yan yana duran ham sayılar</td></tr>
    <tr><td><strong>Uzunluk</strong></td><td><code>append</code> ile uzar</td><td>Oluşturulduktan sonra sabittir</td></tr>
    <tr><td><strong>Hesap</strong></td><td>Python döngüsüyle</td><td>C ile yazılmış döngüyle</td></tr>
  </tbody>
</table>'''),
('NumPy dizisi', 'Listeden Dizi Oluşturma', '', '''
[[py]]
import numpy as np

sicaklik = np.array([21.5, 23.0, 19.5, 25.0])
print(sicaklik)
print(sicaklik.shape, sicaklik.size, sicaklik.dtype)
[[/py]]
<ul style="margin-top:12px">
  <li>Kütüphane yaygın olarak <code>np</code> kısaltmasıyla içe aktarılır.</li>
  <li><code>shape</code> dizinin biçimini demet olarak verir, <code>size</code> öğe sayısıdır.</li>
  <li><code>dtype</code> öğelerin tipidir: <code>float64</code>, 64 bitlik ondalıklı sayı demektir.</li>
</ul>'''),
('NumPy dizisi', 'Hazır Dizi Üreten Fonksiyonlar', '', '''
[[py]]
import numpy as np

print(np.zeros(4))
print(np.full(3, 7))
print(np.arange(0, 20, 5))
print(np.linspace(0, 1, 5))
[[/py]]
<ul style="margin-top:12px">
  <li><code>zeros</code> ve <code>ones</code> diziyi 0 ya da 1 ile, <code>full</code> verilen değerle doldurur.</li>
  <li><code>arange</code>, <code>range</code> gibi çalışır: bitiş değeri diziye girmez.</li>
  <li><code>linspace</code> iki uç arasını eşit aralıklarla böler; bitiş değeri diziye girer.</li>
</ul>'''),
('NumPy dizisi', 'Veri Tipi Değişmez', '', '''
[[py]]
import numpy as np

a = np.array([10, 20, 30])
a[0] = 7.9
print(a)
b = a.astype(float)
b[0] = 7.9
print(b)
[[/py]]
<ul style="margin-top:12px">
  <li>Yalnız tam sayılardan oluşturulan dizinin tipi de tam sayıdır ve sonradan değişmez.</li>
  <li>Böyle bir diziye ondalıklı sayı atanınca hata oluşmaz, ondalık kısım atılır.</li>
  <li><code>astype</code> başka tipte yeni bir dizi verir. Tip, oluştururken <code>dtype=float</code> ile de belirtilebilir.</li>
</ul>'''),
('Vektörel işlemler', 'Döngü Yazmadan Hesap', '', '''
[[py]]
import numpy as np

fiyat = np.array([20.0, 35.0, 50.0])
adet = np.array([3, 2, 1])
print(fiyat * adet)
print(fiyat * 1.10)
print((fiyat * adet).sum())
[[/py]]
<ul style="margin-top:12px">
  <li>İşleç, dizilerin aynı sıradaki öğelerine tek tek uygulanır.</li>
  <li>Dizi ile tek bir sayı arasındaki işlem bütün öğelere uygulanır.</li>
  <li>Aynı işlem listeyle yapılmaz: <code>[1, 2] * 2</code> sonucu <code>[1, 2, 1, 2]</code> olur.</li>
</ul>'''),
('Vektörel işlemler', 'Matematik ve Özet Fonksiyonları', '', '''
[[py]]
import numpy as np

x = np.array([1.0, 4.0, 9.0, 16.0])
print(np.sqrt(x))
print(x.mean(), x.min(), x.max())
print(x.argmax(), round(x.std(), 2))
[[/py]]
<ul style="margin-top:12px">
  <li><code>np.sqrt</code>, <code>np.sin</code>, <code>np.exp</code> gibi fonksiyonlar her öğeye uygulanır.</li>
  <li><code>mean</code>, <code>min</code>, <code>max</code>, <code>sum</code> ve <code>std</code> diziyi tek bir sayıya indirger. <code>std</code>, yani standart sapma, değerlerin ortalamadan ne kadar uzaklaştığını ölçer.</li>
  <li><code>argmax</code> en büyük değerin kendisini değil, dizinini verir.</li>
</ul>'''),
('Dizinleme ve maskeler', 'Dizin ve Dilim', '', '''
[[py]]
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print(a[0], a[-1], a[1:4])
parca = a[1:4]
parca[0] = 99
print(a)
[[/py]]
<ul style="margin-top:12px">
  <li>Yazım listelerdeki gibidir.</li>
  <li>Liste dilimi yeni bir listedir. NumPy dilimi ise aynı belleği gösteren bir <strong>görünümdür</strong> (view).</li>
  <li>Görünümdeki değişiklik asıl diziye yansır. Bağımsız bir dizi için <code>a[1:4].copy()</code> kullanılır.</li>
</ul>'''),
('Dizinleme ve maskeler', 'Mantıksal Maske', '', '''
[[py]]
import numpy as np

notlar = np.array([45, 72, 90, 38, 66])
gecti = notlar >= 50
print(gecti)
print(notlar[gecti])
print(gecti.sum(), gecti.mean())
print(notlar[(notlar >= 50) & (notlar < 80)])
[[/py]]
<ul style="margin-top:12px">
  <li>Karşılaştırma, <code>True</code> ve <code>False</code> değerlerinden oluşan bir dizi verir. Bu diziye <strong>maske</strong> denir.</li>
  <li>Maske köşeli ayraç içinde kullanılınca yalnız <code>True</code> olan yerler seçilir.</li>
  <li>Koşullar <code>and</code> ile değil <code>&amp;</code>, <code>|</code> ve <code>~</code> ile birleştirilir; her koşul paranteze alınır.</li>
</ul>'''),
('Dizinleme ve maskeler', 'where ile Koşula Göre Değer', 'Adım adım', '''
[[iz]]
import numpy as np
x = np.array([4, -2, 7, -5])
m = x < 0  #: Karşılaştırma dört mantıksal değer üretti.
sayi = int(m.sum())  #: <code>True</code> 1 sayılır: iki eksi değer var. <code>int</code>, NumPy sayısını Python tam sayısına çevirir.
y = np.where(m, 0, x)  #: Maskenin <code>True</code> olduğu yere 0, ötekilere <code>x</code> öğesi kondu.
x[m] = 0  #: Maskeyle atama <code>x</code> dizisini yerinde değiştirir.
print(sayi, y.sum())
[[/iz]]'''),
('İki boyutlu diziler', 'Satır ve Sütunlar', '', '''
[[py]]
import numpy as np

n = np.array([[70, 80, 90],
              [50, 60, 40]])
print(n.shape)
print(n[0, 2], n[1])
print(n[:, 0])
[[/py]]
<ul style="margin-top:12px">
  <li><code>shape</code> önce satır, sonra sütun sayısını verir.</li>
  <li><code>n[satır, sütun]</code> tek öğeyi seçer.</li>
  <li><code>:</code> o eksendeki bütün öğeler demektir: <code>n[:, 0]</code> ilk sütundur.</li>
</ul>'''),
('İki boyutlu diziler', 'Eksen Boyunca Özetleme', '', '''
[[py]]
import numpy as np

# satırlar öğrenci, sütunlar sınav
n = np.array([[70, 80, 90],
              [50, 60, 40]])
print("Sınav ortalamaları  :", n.mean(axis=0))
print("Öğrenci ortalamaları:", n.mean(axis=1))
print("Genel ortalama      :", n.mean())
[[/py]]
<ul style="margin-top:12px">
  <li><code>axis=0</code> satırlar boyunca ilerler, her sütun için bir sonuç verir.</li>
  <li><code>axis=1</code> sütunlar boyunca ilerler, her satır için bir sonuç verir.</li>
  <li>Verilen eksen sonuçta ortadan kalkar: (2, 3) biçimi <code>axis=0</code> ile (3,) olur.</li>
</ul>'''),
('İki boyutlu diziler', 'Biçim Değiştirme ve Matris Çarpımı', '', '''
[[py]]
import numpy as np

a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.T.shape)
print(a @ np.array([1, 0, 2]))
[[/py]]
<ul style="margin-top:12px">
  <li><code>reshape</code> öğeleri değiştirmeden yeni bir biçim verir; öğe sayısı aynı kalmalıdır.</li>
  <li><code>a.T</code> satırlarla sütunların yerini değiştirir.</li>
  <li><code>@</code> matris çarpımıdır; ilk satır için 1·1 + 2·0 + 3·2 = 7 bulunur. <code>*</code> ise öğeleri karşılıklı çarpar.</li>
</ul>'''),
('Yayımlama', 'Yayımlama Kuralı', '', '''
<p>Biçimleri farklı iki dizinin işleme girebilmesine <strong>yayımlama</strong> (broadcasting) denir. Biçimler sağdan sola karşılaştırılır. İki boyut <strong>eşitse</strong> ya da <strong>biri 1 ise</strong> uyumludur.</p>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Birinci</th><th>İkinci</th><th>Sonuç</th></tr></thead>
  <tbody>
    <tr><td>(2, 3)</td><td>tek sayı</td><td>(2, 3)</td></tr>
    <tr><td>(2, 3)</td><td>(3,)</td><td>(2, 3): dizi her satıra uygulanır</td></tr>
    <tr><td>(2, 3)</td><td>(2, 1)</td><td>(2, 3): dizi her sütuna uygulanır</td></tr>
    <tr><td>(2, 3)</td><td>(2,)</td><td>Hata: 3 ile 2 uyumsuz</td></tr>
  </tbody>
</table>
[[py]]
import numpy as np
n = np.array([[70, 80, 90], [50, 60, 40]])
print(n + np.array([5, 0, 10]))
[[/py]]'''),
('Benzetim', 'Rastgele Sayılar', '', '''
[[py]]
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=10))
print(rng.random(3).round(3))
print(rng.normal(170, 8, size=4).round(1))
[[/py]]
<ul style="margin-top:12px">
  <li><code>default_rng</code> bir üreteç oluşturur. Aynı tohum değeri (42) her çalıştırmada aynı sayıları verir.</li>
  <li><code>integers(1, 7)</code> 1 ile 6 arasında tam sayı üretir, 7 dahil değildir.</li>
  <li><code>random</code> 0 ile 1 arasında, <code>normal(170, 8)</code> ise ortalaması 170, standart sapması 8 olan değerler üretir.</li>
</ul>'''),
('Benzetim', 'Bölümün Uygulaması: İki Zar', '', '''
[[py]]
import numpy as np

rng = np.random.default_rng(1)
atis = rng.integers(1, 7, size=(100_000, 2))
toplam = atis.sum(axis=1)
print(atis[:3])
print("Toplamı 7 olanların oranı:", (toplam == 7).mean())
print("Hesaplanan olasılık      :", round(6 / 36, 5))
[[/py]]
<ul style="margin-top:12px">
  <li>Her satır bir atıştır: (100000, 2) biçimli dizide iki zarın değerleri bulunur.</li>
  <li>Satır toplamları alınır, maske ile 7 olanların oranı bulunur.</li>
  <li>Deney sayısı arttıkça oran, hesaplanan olasılığa yaklaşma eğilimindedir.</li>
</ul>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>NumPy dizisinin öğeleri aynı tiptedir ve bellekte yan yana durur.</li>
  <li>İşlemler bütün diziye uygulanır; Python döngüsü gerekmez.</li>
  <li>Dilim bir görünümdür, <code>copy</code> bağımsız dizi verir.</li>
  <li>Maske, koşulu sağlayan öğeleri seçer.</li>
  <li><code>axis=0</code> sütun başına, <code>axis=1</code> satır başına sonuç üretir.</li>
  <li>Yayımlamada boyutlar sağdan karşılaştırılır; eşit ya da 1 olmalıdır.</li>
  <li>Sabit tohum, rastgele deneyin yinelenebilmesini sağlar.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>NumPy geliştiricileri, <em>NumPy: the absolute basics for beginners</em>, numpy.org/doc.</li>
  <li>C. R. Harris ve diğerleri, "Array programming with NumPy", <em>Nature</em> 585, 2020.</li>
  <li>J. VanderPlas, <em>Python Data Science Handbook</em>, 2. baskı, O'Reilly, 2022.</li>
</ul>'''),
]

GIRIS = 'Python listeleri her türlü veriyi tutabilir, ancak büyük sayısal hesaplarda yavaş kalır. Bu bölümde sayısal hesaplama için geliştirilen NumPy kütüphanesi tanıtılır. Önce dizi oluşturma ve bütün diziyle hesap yapma anlatılır. Ardından öğe seçme, iki boyutlu diziler ve biçimleri farklı dizilerin birlikte kullanılması ele alınır. Bölüm, rastgele sayılarla yapılan küçük benzetimlerle tamamlanır. Örnekler web sayfasında çalıştırıldığında önce NumPy indirilir; bu nedenle ilk sonuç biraz geç gelebilir.'
CIKTILAR = [
    ('Diziler', 'NumPy dizisi oluşturmak; biçim, boyut ve veri tipi kavramlarını açıklamak.'),
    ('Vektörel hesap', 'Döngü yazmadan bütün diziyle hesap yapmak ve diziyi özetlemek.'),
    ('Seçme', 'Dizin, dilim ve maske ile öğe seçmek; görünüm ile kopyayı ayırt etmek.'),
    ('Yayımlama ve benzetim', 'Yayımlama kuralını uygulamak, rastgele sayılarla basit bir benzetim yazmak.'),
]
NOT = [
('NumPy dizisi', '''
<h3>Listeden farkı</h3>
<p>Python listesi, öğelerin kendisini değil, bellekte ayrı ayrı duran nesnelere başvuruları saklar. Bu sayede bir listede sayı ve metin yan yana bulunabilir. Bunun bir bedeli vardır: bir milyon sayı toplanırken Python her adımda bir nesneye gider, tipini denetler ve sonucu yeni bir nesneye yazar.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 13.1</span>
<p><strong>NumPy dizisi</strong> (<code>ndarray</code>), aynı tipteki öğeleri bellekte düzenli biçimde saklayan, bir ya da daha çok boyutlu veri yapısıdır.</p></div>
<p>Bütün öğeler aynı tipte olduğu için tip denetimi bir kez yapılır ve hesap C ile yazılmış bir döngüde yürütülür. Büyük dizilerde bu yöntem, aynı işi yapan Python döngüsünden genellikle onlarca kat hızlıdır. Buna karşılık dizinin uzunluğu sabittir; liste gibi <code>append</code> metodu yoktur. İki dizi uç uca eklenecekse <code>np.concatenate([a, b])</code> yeni bir dizi oluşturur.</p>
<p>NumPy, Python ile birlikte gelmez. Komut satırında <code>pip install numpy</code> ile kurulur ve yaygın olarak <code>np</code> kısaltmasıyla içe aktarılır.</p>
[[py]]
import numpy as np

sicaklik = np.array([21.5, 23.0, 19.5, 25.0])
print(sicaklik)
print(type(sicaklik))
[[/py]]
<p>Dizi yazdırılırken öğelerin arasında virgül bulunmaz. Bu, ekrandaki değerin liste mi dizi mi olduğunu anlamanın kolay bir yoludur.</p>
<h3>Biçim ve veri tipi</h3>
[[py]]
import numpy as np

sicaklik = np.array([21.5, 23.0, 19.5, 25.0])
print(sicaklik.shape)
print(sicaklik.ndim)
print(sicaklik.size)
print(sicaklik.dtype)
[[/py]]
<p><code>shape</code> her boyuttaki öğe sayısını demet olarak verir. Buradaki <code>(4,)</code>, dört öğeli tek boyutlu bir dizi demektir. <code>ndim</code> boyut sayısı, <code>size</code> toplam öğe sayısıdır. <code>dtype</code> öğelerin tipini gösterir; <code>float64</code> 64 bitlik ondalıklı sayıdır.</p>
<p>Listede tam ve ondalıklı sayılar birlikte bulunursa hepsi ondalıklı sayıya çevrilir. Tip istenirse açıkça da verilebilir:</p>
[[py]]
import numpy as np

print(np.array([1, 2.5, 3]))
print(np.array([1, 2, 3], dtype=float))
print(np.array([1.9, 2.1, 3.7]).astype(int))
[[/py]]
<p><code>astype(int)</code> yuvarlama yapmaz, ondalık kısmı atar.</p>
<p>Dizinin tipi oluşturulduktan sonra değişmez. Tam sayı dizisine ondalıklı bir sayı atandığında da hata oluşmaz, ondalık kısım yine atılır:</p>
[[py]]
import numpy as np

a = np.array([10, 20, 30])
a[0] = 7.9
print(a)
b = np.array([10, 20, 30], dtype=float)
b[0] = 7.9
print(b)
[[/py]]
<p>İlk dizide 7.9 yerine 7 saklanmıştır. Ondalıklı değer tutacak bir dizi bu nedenle baştan <code>dtype=float</code> ile oluşturulur.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Öğeleri ayrı argümanlar olarak vermek. <code>np.array(1, 2, 3)</code> hata verir; öğeler tek bir liste içinde olmalıdır: <code>np.array([1, 2, 3])</code>.</p></div>
'''),
('Dizi oluşturma', '''
<p>Diziler çoğu zaman elle yazılmaz, bir kurala göre üretilir. En çok kullanılan fonksiyonlar Tablo 13.1'dedir.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 13.1: Dizi üreten fonksiyonlar.</caption>
<thead><tr><th scope="col">Çağrı</th><th scope="col">Sonuç</th></tr></thead><tbody>
<tr><th scope="row"><code>np.zeros(4)</code></th><td>Dört sıfır</td></tr>
<tr><th scope="row"><code>np.ones((2, 3))</code></th><td>2 satır, 3 sütun, hepsi bir</td></tr>
<tr><th scope="row"><code>np.full(3, 7)</code></th><td>Üç tane 7</td></tr>
<tr><th scope="row"><code>np.arange(0, 20, 5)</code></th><td>0'dan 20'ye kadar beşer; 20 dahil değil</td></tr>
<tr><th scope="row"><code>np.linspace(0, 1, 5)</code></th><td>0 ile 1 arasında eşit aralıklı beş değer; 1 dahil</td></tr>
</tbody></table></div>
[[py]]
import numpy as np

print(np.zeros(4))
print(np.ones((2, 3)))
print(np.arange(0, 20, 5))
print(np.linspace(0, 1, 5))
[[/py]]
<p><code>zeros</code> ve <code>ones</code> varsayılan olarak ondalıklı sayı üretir; çıktıdaki <code>0.</code> yazımı bunu gösterir. Çok boyutlu biçim demet olarak verilir, bu yüzden <code>ones((2, 3))</code> yazımında iki parantez vardır.</p>
<p>Aralığın adımı biliniyorsa <code>arange</code>, kaç nokta isteneceği biliniyorsa <code>linspace</code> uygundur. <code>arange</code> ondalıklı adımlarla kullanıldığında yuvarlama hatası yüzünden beklenenden bir fazla öğe üretebilir; bu durumda da <code>linspace</code> daha güvenlidir. Bir fonksiyonun grafiği çizilirken x ekseninin noktaları da genellikle <code>linspace</code> ile üretilir.</p>
'''),
('Vektörel işlemler', '''
<h3>Öğe öğe hesap</h3>
<p>Döngü yazmadan bütün diziye uygulanan işleme <strong>vektörel işlem</strong> denir. İki dizi arasındaki işleç, aynı sıradaki öğelere uygulanır:</p>
[[py]]
import numpy as np

fiyat = np.array([20.0, 35.0, 50.0])
adet = np.array([3, 2, 1])
print(fiyat * adet)
print(fiyat * 1.10)
print((fiyat * adet).sum())
[[/py]]
<p>İkinci satırda dizi tek bir sayıyla çarpılmış, yüzde onluk artış üç fiyata birden uygulanmıştır. Aynı işleçlerin listelerde farklı bir anlamı vardır:</p>
[[py]]
import numpy as np

liste = [1, 2, 3]
dizi = np.array([1, 2, 3])
print(liste * 2, liste + liste)
print(dizi * 2, dizi + dizi)
[[/py]]
<p>Liste çarpıldığında yinelenir, toplandığında uç uca eklenir. Dizi ise sayı gibi davranır. Bir fonksiyonun hangisini aldığı bilinmiyorsa sonuç sessizce yanlış çıkabilir.</p>
<h3>Matematik fonksiyonları</h3>
<p>NumPy'nin <code>sqrt</code>, <code>exp</code>, <code>log</code>, <code>sin</code> gibi fonksiyonları bütün öğelere uygulanır. <code>math</code> modülündeki karşılıkları yalnız tek bir sayı kabul eder. Bir dizinin <code>round(2)</code> metodu da bütün öğeleri noktadan sonra iki basamağa yuvarlar.</p>
[[py]]
import numpy as np

aci = np.array([0, 30, 90])
print(np.sin(np.radians(aci)).round(2))
print(np.sqrt(np.array([1.0, 4.0, 9.0])))
[[/py]]
<h3>Diziyi özetleme</h3>
[[py]]
import numpy as np

x = np.array([12, 7, 25, 18])
print(x.sum(), x.mean(), x.min(), x.max())
print("En büyük değerin dizini:", x.argmax())
print("Standart sapma:", round(x.std(), 2))
print(x.cumsum())
[[/py]]
<p><strong>Standart sapma</strong>, değerlerin ortalamadan ne kadar uzaklaştığını gösteren bir ölçüdür. Her değerin ortalamadan farkının karesi alınır, bu karelerin ortalaması bulunur ve sonucun karekökü hesaplanır. Değerler birbirine yakınsa küçük, dağınıksa büyük çıkar.</p>
<p><code>argmax</code> en büyük, <code>argmin</code> en küçük değerin dizinini verir. İki dizi aynı sırayı paylaştığında bu yararlıdır: en yüksek sıcaklığın dizini bulunur, aynı dizinle günün adı alınır. <code>cumsum</code> birikimli toplamı hesaplar; her öğe, kendisine kadar olan toplamdır.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 13.1: Beden kütle indeksi</span>
<p>Beden kütle indeksi, kilogram cinsinden kütlenin metre cinsinden boyun karesine bölünmesiyle bulunur. Dört kişinin değeri tek satırda hesaplanır:</p>
[[py]]
import numpy as np

boy = np.array([1.62, 1.75, 1.80, 1.68])
kutle = np.array([58.0, 82.0, 75.0, 63.0])
indeks = kutle / boy ** 2
print(indeks.round(1))
print("En yüksek:", indeks.argmax() + 1, "numaralı kişi")
[[/py]]</div>
'''),
('Dizinleme ve maskeler', '''
<h3>Dilim bir görünümdür</h3>
<p>Tek boyutlu dizide dizin ve dilim yazımı listelerdeki gibidir. Önemli bir fark vardır: liste dilimi yeni bir listedir, NumPy dilimi ise aynı belleğe bakan bir <strong>görünümdür</strong> (<span lang="en">view</span>).</p>
[[py]]
import numpy as np

a = np.array([10, 20, 30, 40, 50])
parca = a[1:4]
parca[0] = 99
print(a)

b = np.array([10, 20, 30, 40, 50])
kopya = b[1:4].copy()
kopya[0] = 99
print(b)
[[/py]]
<p>Görünüm sayesinde milyonlarca öğeli bir dizinin parçası kopyalanmadan kullanılabilir. Parça asıl diziden bağımsız olacaksa <code>copy</code> çağrılır.</p>
<h3>Mantıksal maske</h3>
<p>Bir dizi karşılaştırma işlecine girdiğinde sonuç, <code>True</code> ve <code>False</code> değerlerinden oluşan bir dizidir. Bu diziye <strong>maske</strong> denir. Maske köşeli ayraç içinde kullanıldığında yalnız <code>True</code> olan yerlerdeki öğeler seçilir.</p>
[[py]]
import numpy as np

notlar = np.array([45, 72, 90, 38, 66])
gecti = notlar >= 50
print(gecti)
print(notlar[gecti])
print("Geçen sayısı:", gecti.sum())
print("Geçme oranı :", gecti.mean())
[[/py]]
<p>Toplama sırasında <code>True</code> 1, <code>False</code> 0 sayılır. Bu yüzden maskenin toplamı koşulu sağlayan öğe sayısını, ortalaması da oranını verir.</p>
<p>Birden çok koşul <code>&amp;</code> (ve), <code>|</code> (veya) ve <code>~</code> (değil) ile birleştirilir; örneğin <code>notlar[~gecti]</code> geçemeyenlerin notlarını seçer. Bu işleçlerin önceliği karşılaştırmadan yüksek olduğu için her koşul paranteze alınır.</p>
[[py]]
import numpy as np

notlar = np.array([45, 72, 90, 38, 66])
print(notlar[(notlar >= 50) & (notlar < 80)])
print(np.where(notlar >= 50, "geçti", "kaldı"))
notlar[notlar < 50] += 5
print(notlar)
[[/py]]
<p><code>np.where</code> üç argüman alır: maske, <code>True</code> için değer, <code>False</code> için değer. Son atamada ise yalnız maskenin seçtiği öğeler değişmiştir.</p>
<p>Maskeyle seçilen öğeler, dilimden farklı olarak görünüm değil, yeni bir dizidir. <code>x = notlar[notlar &gt;= 50]</code> satırından sonra <code>x</code> üzerinde yapılan değişiklik <code>notlar</code> dizisini etkilemez. Maske <code>notlar[notlar &lt; 50] += 5</code> satırındaki gibi atamanın sol tarafında bulunduğunda ise doğrudan <code>notlar</code> dizisi değişir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Maskeleri <code>and</code> ile birleştirmek. <code>and</code> tek bir doğruluk değeri bekler, dizi ise birçok değer içerir. Sonuç aşağıdaki hatadır:</p>
<pre class="nt-code"><code>ValueError: The truth value of an array with more than one element
is ambiguous. Use a.any() or a.all()</code></pre></div>
'''),
('İki boyutlu diziler', '''
<h3>Satır, sütun ve eksen</h3>
<p>Listelerden oluşan bir liste iki boyutlu diziye çevrilir. Aşağıda satırlar öğrencileri, sütunlar sınavları gösterir.</p>
[[py]]
import numpy as np

n = np.array([[70, 80, 90],
              [50, 60, 40]])
print(n.shape)
print(n[0, 2])
print(n[1])
print(n[:, 0])
[[/py]]
<p>Dizinler önce satır, sonra sütun olmak üzere tek bir köşeli ayraç içinde yazılır. <code>:</code> o boyuttaki bütün öğeleri seçer; <code>n[:, 0]</code> ilk sınavın notlarıdır. Dizinlerin yerine dilim de yazılabilir: <code>n[0, 1:]</code> ilk öğrencinin son iki notunu verir.</p>
<p>Özet fonksiyonları <strong>eksen</strong> (<span lang="en">axis</span>) alabilir. Eksen, hangi boyut boyunca özetleneceğini belirtir ve sonuçta o boyut ortadan kalkar.</p>
[[py]]
import numpy as np

n = np.array([[70, 80, 90],
              [50, 60, 40]])
print("axis=0:", n.mean(axis=0))
print("axis=1:", n.mean(axis=1))
print("eksensiz:", n.mean())
[[/py]]
<p>(2, 3) biçimli dizide <code>axis=0</code> 2'yi kaldırır ve üç sınavın ortalaması kalır. <code>axis=1</code> 3'ü kaldırır ve iki öğrencinin ortalaması kalır.</p>
<h3>Biçim değiştirme ve matris çarpımı</h3>
[[py]]
import numpy as np

a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.T)
print(a @ np.array([1, 0, 2]))
[[/py]]
<p><code>reshape</code> aynı öğelere yeni bir biçim verir; öğeler satır satır yerleştirilir ve toplam sayı değişemez. <code>T</code> satırlarla sütunların yerini değiştirir; sonuca dizinin <strong>devriği</strong> denir. <code>@</code> işleci matris çarpımıdır: ilk satır için 1·1 + 2·0 + 3·2 = 7, ikinci satır için 4·1 + 5·0 + 6·2 = 16 bulunur. <code>*</code> işleci iki boyutlu dizilerde de öğeleri karşılıklı çarpar, matris çarpımı yapmaz.</p>
'''),
('Yayımlama', '''
<p>Vektörel işlemde iki dizinin biçimi aynı olmak zorunda değildir. Küçük dizinin büyük diziye uyacak biçimde yinelenmiş gibi kullanılmasına <strong>yayımlama</strong> (<span lang="en">broadcasting</span>) denir. Bellekte gerçek bir kopya oluşturulmaz.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 13.2: Yayımlama kuralı</span>
<p>Biçimler sağdan sola karşılaştırılır. İki boyut eşitse ya da biri 1 ise uyumludur. Kısa olan biçimin soluna 1 eklenmiş sayılır. Uyumsuz bir boyut varsa işlem hata verir.</p></div>
[[py]]
import numpy as np

n = np.array([[70, 80, 90],
              [50, 60, 40]])
sinav_eki = np.array([5, 0, 10])        # biçim (3,)
ogrenci_eki = np.array([[1], [2]])      # biçim (2, 1)
print(n + sinav_eki)
print(n + ogrenci_eki)
[[/py]]
<p>İlk toplamada üç öğeli dizi her satıra ayrı ayrı eklenir. İkincisinde tek sütunlu dizi her sütuna eklenir. İki öğeli düz bir dizi ise bu işleme giremez, çünkü sağdan karşılaştırmada 3 ile 2 yan yana gelir:</p>
[[py]]
import numpy as np

n = np.array([[70, 80, 90],
              [50, 60, 40]])
try:
    print(n + np.array([1, 2]))
except ValueError as hata:
    print("Hata:", hata)
[[/py]]
<p>Yayımlamanın sık kullanıldığı bir iş, sütunların ortalamasını çıkarmaktır. <code>n - n.mean(axis=0)</code> ifadesinde (2, 3) biçimli diziden (3,) biçimli ortalamalar çıkarılır ve her not, kendi sınavının ortalamasından farkına dönüşür.</p>
'''),
('Rastgele sayılar ve benzetim', '''
<h3>Rastgele sayı üreteci</h3>
<p>NumPy'de rastgele sayılar bir üreteç nesnesinden alınır. <code>default_rng</code> çağrısına verilen sayıya <strong>tohum</strong> denir; Bölüm 10'daki <code>random.seed</code> fonksiyonuna verilen değer de aynı işi görür. Aynı tohum aynı sayı dizisini üretir; böylece deney başkası tarafından yinelenebilir. Tohum verilmezse her çalıştırmada farklı sayılar elde edilir.</p>
[[py]]
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=10))
print(rng.random(3).round(3))
print(rng.normal(170, 8, size=4).round(1))
[[/py]]
<p><code>integers</code> verilen aralıktan tam sayı seçer ve üst sınırı dahil etmez. <code>random</code> 0 ile 1 arasında sayılar üretir ve aralığın her yerinden değer gelme olasılığı aynıdır. <code>normal</code> ise ortalaması 170, standart sapması 8 olan <strong>normal dağılımdan</strong> sayı üretir: değerlerin çoğu 170'e yakındır, uzaklaştıkça seyrekleşir. Üretilen sayıların yaklaşık üçte ikisi 162 ile 178 arasında kalır.</p>
<h3>İki zarın toplamı</h3>
<p>Bir olayın olasılığı, deney çok kez yinelenerek yaklaşık bulunabilir. İki zarın toplamının 7 gelme olasılığı 6/36, yani yaklaşık 0,167'dir. Benzetim yüz bin atış yapar ve oranı sayar:</p>
[[py]]
import numpy as np

rng = np.random.default_rng(1)
atis = rng.integers(1, 7, size=(100_000, 2))
toplam = atis.sum(axis=1)
print(atis[:3])
print("Oran:", (toplam == 7).mean())
[[/py]]
<p>Her satır bir atıştır. Satır toplamı alınır, 7 ile karşılaştırılır ve maskenin ortalaması aranan oranı verir. Programda döngü yoktur.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 13.2: Pi sayısını tahmin etme</span>
<p>Kenarı 1 olan kareye rastgele noktalar atılır. Bir köşe (0, 0) noktası sayılırsa, Pisagor bağıntısına göre bu köşeye uzaklığı 1'den küçük olan noktalar x² + y² &lt; 1 koşulunu sağlar. Bu noktalar, yarıçapı 1 olan çeyrek dairenin içindedir. Çeyrek dairenin alanı π/4 olduğundan, içeride kalan noktaların oranının dört katı π'ye yakın çıkar.</p>
[[py]]
import numpy as np

rng = np.random.default_rng(7)
for n in (100, 10_000, 1_000_000):
    x, y = rng.random(n), rng.random(n)
    icerde = x ** 2 + y ** 2 < 1
    print(n, 4 * icerde.mean())
[[/py]]
<p>Rastgele sayılarla yapılan bu tür hesaplara <strong>Monte Carlo yöntemi</strong> denir. Hata, nokta sayısının kareköküyle ters orantılı olarak azalır: hatayı on kat küçültmek için yaklaşık yüz kat nokta gerekir.</p></div>
'''),
('Özet', '''
<ul>
<li>NumPy dizisi aynı tipte öğelerden oluşur; <code>shape</code>, <code>size</code> ve <code>dtype</code> ile tanınır.</li>
<li>Dizinin veri tipi sonradan değişmez; tam sayı dizisine atanan ondalıklı sayının ondalık kısmı kaybolur.</li>
<li><code>arange</code> adım, <code>linspace</code> nokta sayısı verilerek dizi üretir.</li>
<li>İşleçler ve NumPy fonksiyonları bütün öğelere uygulanır; <code>sum</code> ve <code>mean</code> gibi fonksiyonlar diziyi özetler.</li>
<li>Dilim, asıl diziyi gösteren bir görünümdür. Bağımsız dizi için <code>copy</code> gerekir.</li>
<li>Maske koşulu sağlayan öğeleri seçer; koşullar <code>&amp;</code>, <code>|</code> ve <code>~</code> ile birleştirilir.</li>
<li>Eksen, sonuçta ortadan kalkan boyuttur.</li>
<li>Yayımlamada biçimler sağdan karşılaştırılır; boyutlar eşit ya da 1 olmalıdır.</li>
<li>Sabit tohumla başlatılan üreteç, rastgele deneyin yinelenebilmesini sağlar.</li>
</ul>
'''),
]
DENE = [
('<p><code>np.linspace(0, 10, 5)</code> ile <code>np.arange(0, 10, 5)</code> hangi dizileri üretir?</p>',
 '[[py]]\nimport numpy as np\n\nprint(np.linspace(0, 10, 5))\nprint(np.arange(0, 10, 5))\n[[/py]]<p>Üçüncü argüman birincisinde öğe sayısı, ikincisinde adımdır.</p>'),
('<p>Günlük sıcaklıkları tutan bir diziden ortalamanın üstündeki değerler nasıl seçilir?</p>',
 '[[py]]\nimport numpy as np\n\nt = np.array([18, 22, 25, 19, 27, 21])\nprint(t.mean())\nprint(t[t > t.mean()])\n[[/py]]'),
('<p>(4, 3) biçimli bir dizi, (4,) biçimli bir diziyle toplanabilir mi? (4, 1) biçimli bir diziyle?</p>',
 '<p>İlki toplanamaz: sağdan karşılaştırmada 3 ile 4 uyumsuzdur. İkincisi toplanır: 3 ile 1, sonra 4 ile 4 uyumludur ve sonuç (4, 3) olur. (4,) biçimli dizi <code>reshape(4, 1)</code> ile uygun biçime getirilebilir.</p>'),
('<p><code>b = a[:3]</code> satırından sonra <code>b[0] = 0</code> yazılıyor. <code>a</code> bir liste ise ne olur, NumPy dizisi ise ne olur?</p>',
 '<p>Liste dilimi yeni bir liste olduğu için <code>a</code> değişmez. NumPy dilimi görünüm olduğu için <code>a[0]</code> da 0 olur. Değişmemesi isteniyorsa <code>a[:3].copy()</code> kullanılır.</p>'),
]
KAYNAK = [
    'NumPy geliştiricileri, <em>NumPy: the absolute basics for beginners</em>, <a href="https://numpy.org/doc/stable/user/absolute_beginners.html">numpy.org</a>.',
    'NumPy geliştiricileri, <em>Broadcasting</em>, <a href="https://numpy.org/doc/stable/user/basics.broadcasting.html">numpy.org</a>.',
    'C. R. Harris ve diğerleri, "Array programming with NumPy", <em>Nature</em> 585, 357–362, 2020.',
    'J. VanderPlas, <em>Python Data Science Handbook</em>, 2. baskı, O\'Reilly, 2022.',
]

D, V, M, I, B, R = 'NumPy dizisi', 'Vektörel işlemler', 'Dizinleme ve maskeler', 'İki boyutlu diziler', 'Yayımlama', 'Benzetim'
SORULAR = [
dict(tur='mc', konu=D, ad='Dizi ve Liste', soru='<p class="dsq-q">NumPy dizisi ile Python listesi arasındaki farklardan hangisi doğrudur?</p>',
     sik=['Dizinin öğeleri aynı tiptedir', 'Dizi yalnız tam sayı saklayabilir', 'Liste en çok bin öğe alabilir', 'Dizide dilim alma işlemi yapılamaz'], dogru=0,
     neden='Dizinin bütün öğeleri tek bir <code>dtype</code> değerine sahiptir. Hesabın hızlı olmasının başlıca nedeni budur.'),
dict(tur='kod', konu=D, ad='Tam Sayı Dizisine Atama', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nimport numpy as np\nx = np.array([1, 2, 3])\nx[1] = 9.7\ny = x / 2\nprint(x)\nprint(y)\n[[/py]]',
     cevap='<pre>[1 9 3]\n[0.5 4.5 1.5]</pre><p><code>x</code> tam sayı dizisidir, 9.7 değerinin ondalık kısmı atılır. Bölme ise ondalıklı sayılardan oluşan yeni bir dizi üretir.</p>'),
dict(tur='kod', konu=V, ad='Çarpma İşleci', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nimport numpy as np\na = [1, 2]\nb = np.array([1, 2])\nprint(a * 3)\nprint(b * 3)\n[[/py]]',
     cevap='<pre>[1, 2, 1, 2, 1, 2]\n[3 6]</pre><p>Liste üç kez yinelenir. Dizide ise her öğe 3 ile çarpılır.</p>'),
dict(tur='klasik', konu=V, ad='Değerleri 0 ile 1 Arasına Getirme', soru='<p class="dsq-q">Bir diziyi, en küçük değeri 0 ve en büyük değeri 1 olacak biçimde ölçekleyen <code>olcekle</code> fonksiyonu döngü kullanılmadan nasıl yazılır?</p>',
     cevap='[[py]]\nimport numpy as np\n\ndef olcekle(x):\n    return (x - x.min()) / (x.max() - x.min())\n\nprint(olcekle(np.array([20, 50, 35, 40])).round(2))\n[[/py]]<p>En küçük değer çıkarılınca dizi 0\'dan başlar, değer aralığına bölününce en büyük öğe 1 olur. İşlemler bütün öğelere birden uygulanır. Öğelerin hepsi eşitse payda sıfır olacağından bu durum ayrıca ele alınmalıdır.</p>'),
dict(tur='mc', konu=M, ad='Maskenin Toplamı', soru='<p class="dsq-q"><code>x = np.array([3, 8, 5, 9])</code> için <code>(x &gt; 4).sum()</code> kaçtır?</p>',
     sik=['22', '25', '3', '4'], dogru=2,
     neden='Maske <code>[False, True, True, True]</code> olur. Toplanan, öğeler değil doğruluk değerleridir; üç tane <code>True</code> vardır.'),
dict(tur='kod', konu=M, ad='İki Koşullu Maske', soru='<p class="dsq-q">10 ile 20 arasındaki sıcaklıklar seçilmek isteniyor. Program neden hata verir?</p>[[py hata]]\nimport numpy as np\nt = np.array([8, 14, 19, 23])\nprint(t[(t > 10) and (t < 20)])\n[[/py]]',
     cevap='<p><code>and</code> solundaki ifadenin tek bir doğruluk değeri olmasını ister. <code>t &gt; 10</code> ise dört değerli bir dizidir; bütününün doğru mu yanlış mı sayılacağı belli değildir.</p><p>Maskeler öğe öğe çalışan <code>&amp;</code> ile birleştirilir:</p><pre>t[(t &gt; 10) &amp; (t &lt; 20)]</pre><p>Sonuç <code>[14 19]</code> olur.</p>'),
dict(tur='kod', konu=M, ad='Görünüm', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nimport numpy as np\na = np.array([1, 2, 3, 4])\nb = a[2:]\nc = a[2:].copy()\nb[0] = 30\nc[1] = 40\nprint(a)\n[[/py]]',
     cevap='<pre>[ 1  2 30  4]</pre><p><code>b</code> bir görünümdür, değişiklik <code>a</code> dizisine yansır. <code>c</code> bağımsız bir kopyadır; <code>c[1] = 40</code> ataması <code>a</code> dizisini etkilemez.</p>'),
dict(tur='iz', konu=M, ad='Maskeyle Atama', soru='<p class="dsq-q">Her adımdan sonra dizinin öğeleri nedir?</p>',
     kod='[[iz]]\nimport numpy as np\na = np.arange(6)  #: 0\'dan 5\'e kadar altı öğe.\ncift = a % 2 == 0  #: Çift sayıların yerleri <code>True</code>.\na[cift] = -1  #: Yalnız çift öğeler değişti.\na = a[a &gt; 0]  #: Artı değerler yeni bir diziye alındı.\nprint(a.sum())\n[[/iz]]'.replace('&gt;', '>')),
dict(tur='mc', konu=I, ad='Eksen', soru='<p class="dsq-q">(5, 3) biçimli <code>a</code> dizisi için <code>a.sum(axis=0)</code> hangi biçimdedir?</p>',
     sik=['(5,)', '(3,)', '(5, 1)', '(1, 5)'], dogru=1,
     neden='Verilen eksen ortadan kalkar. <code>axis=0</code> 5 değerli boyutu özetler ve her sütun için bir toplam kalır.'),
dict(tur='kod', konu=I, ad='Satır ve Sütun Seçme', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nimport numpy as np\na = np.arange(1, 9).reshape(2, 4)\nprint(a[:, 1])\nprint(a[1, 2:])\nprint(a.T.shape)\n[[/py]]',
     cevap='<pre>[2 6]\n[7 8]\n(4, 2)</pre><ul><li>Dizinin satırları <code>1 2 3 4</code> ve <code>5 6 7 8</code> olur.</li><li><code>a[:, 1]</code> iki satırın da ikinci öğesini alır.</li><li><code>a[1, 2:]</code> ikinci satırın son iki öğesidir.</li><li>Devrikte satır ve sütun sayıları yer değiştirir.</li></ul>'),
dict(tur='klasik', konu=I, ad='İki Tür Çarpma', soru='<p class="dsq-q">İki boyutlu dizilerde <code>a * b</code> ile <code>a @ b</code> arasındaki fark nedir?</p>[[py]]\nimport numpy as np\na = np.array([[1, 2], [3, 4]])\nb = np.array([[10, 0], [0, 10]])\nprint(a * b)\nprint(a @ b)\n[[/py]]',
     cevap='<p><code>*</code> aynı yerdeki öğeleri çarpar. <code>@</code> matris çarpımıdır: birincinin satırları, ikincinin sütunlarıyla çarpılıp toplanır.</p>'),
dict(tur='mc', konu=B, ad='Uyumlu Biçimler', soru='<p class="dsq-q">Hangi iki biçim yayımlama kuralına göre <strong>uyumsuzdur</strong>?</p>',
     sik=['(4, 3) ile (3,)', '(4, 3) ile (4, 1)', '(1, 3) ile (4, 1)', '(4, 3) ile (4,)'], dogru=3,
     neden='Sağdan karşılaştırıldığında 3 ile 4 yan yana gelir; eşit değildir ve hiçbiri 1 değildir.'),
dict(tur='klasik', konu=B, ad='Ortalamadan Fark', yan=True, soru='<p class="dsq-q">Satırları öğrenci, sütunları sınav olan <code>n</code> dizisinde her notun, o öğrencinin kendi ortalamasından farkı nasıl bulunur?</p>',
     cevap='[[py]]\nimport numpy as np\nn = np.array([[70, 80, 90],\n              [50, 60, 40]])\nort = n.mean(axis=1)\nprint(n - ort.reshape(2, 1))\n[[/py]]<p>Ortalamalar (2,) biçimindedir. Satırlara uygulanabilmesi için (2, 1) biçimine getirilir.</p>'),
dict(tur='klasik', konu=R, ad='Tohum Değeri', soru='<p class="dsq-q">Bir benzetimde <code>default_rng(42)</code> yazmanın yararı nedir? Tohumu değiştirmek sonuç hakkında ne gösterir?</p>',
     cevap='<p>Aynı tohum aynı sayıları üretir; program her çalıştığında aynı sonucu verir, hata aramak ve sonucu başkasına doğrulatmak kolaylaşır.</p><p>Farklı tohumlarla alınan sonuçlar birbirine yakınsa benzetim yeterince büyüktür. Çok değişiyorsa deney sayısı artırılmalıdır.</p>'),
dict(tur='kod', konu=R, ad='Yazı Tura', soru='<p class="dsq-q">Program neyi hesaplar? Sonucun hangi değere yakın çıkması beklenir?</p>[[py]]\nimport numpy as np\nrng = np.random.default_rng(3)\na = rng.integers(0, 2, size=(50_000, 3))\nprint((a.sum(axis=1) == 3).mean())\n[[/py]]',
     cevap='<p>Üç paranın birlikte atıldığı 50.000 deneyde, üçünün de tura (1) geldiği atışların oranını hesaplar. Beklenen değer 1/2 × 1/2 × 1/2 = 0,125\'tir.</p>'),
]
