OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 2 sunumu: değişkenler, atama, temel tipler, işleç önceliği, tip dönüşümü, ondalıklı sayılar ve f-dizgileri.',
    'not': 'Python ile Programlama dersi Bölüm 2 ders notu: değişken ve atama, int, float, str, bool ve None, işleçler, dönüşüm, yuvarlama; çalıştırılabilen örnekler.',
    'soru': 'Python ile Programlama dersi Bölüm 2 çalışma soruları: atama, değişken adları, bölme ve kalan, öncelik, tip dönüşümü ve yuvarlama üzerine cevaplı sorular.',
}
KONULAR = ['Değişkenler', 'Temel tipler', 'İşleçler', 'Tip dönüşümü', 'Ondalıklı sayılar', 'f-dizgileri']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Değişkenler</strong><p>Atamanın nasıl çalıştığını açıklamak, kurallara uygun ve anlaşılır adlar seçmek.</p></div>
  <div class="ds-deck__card"><strong>Tipler</strong><p>Tam sayı, ondalıklı sayı, dizgi, mantıksal değer ve <code>None</code> tiplerini ayırt etmek.</p></div>
  <div class="ds-deck__card"><strong>İfadeler</strong><p>İşleçlerin önceliğine göre bir ifadenin sonucunu bulmak.</p></div>
  <div class="ds-deck__card"><strong>Dönüşüm</strong><p>Bir değeri başka tipe çevirmek, ondalıklı sayıların sınırlarını bilmek.</p></div>
</div>'''),
('Değişkenler', 'Değişken ve Atama', '', '''
[[py]]
bilet = 18
kisi = 4
toplam = bilet * kisi
print(toplam)
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Değişken</strong>, bir değere verilen addır. Değere daha sonra bu adla ulaşılır.</li>
  <li><code>=</code> işareti <strong>atama</strong> yapar: önce sağ taraf hesaplanır, sonra sonuç soldaki ada bağlanır.</li>
  <li>Sol tarafta hesap bulunmaz; <code>bilet * kisi = toplam</code> bir söz dizimi hatasıdır.</li>
  <li>Değişkenin tipi ayrıca bildirilmez, değerden anlaşılır.</li>
</ul>'''),
('Değişkenler', 'Değişken Adları', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Ad</th><th>Geçerli mi?</th><th>Açıklama</th></tr></thead>
  <tbody>
    <tr><td><code>ogrenci_sayisi</code></td><td>Evet</td><td>Sözcükler alt çizgiyle ayrılır.</td></tr>
    <tr><td><code>sinav2</code></td><td>Evet</td><td>Rakam başta olmamak koşuluyla kullanılır.</td></tr>
    <tr><td><code>2sinav</code></td><td>Hayır</td><td>Ad rakamla başlayamaz.</td></tr>
    <tr><td><code>birim-fiyat</code></td><td>Hayır</td><td>Tire çıkarma işareti sayılır.</td></tr>
    <tr><td><code>class</code></td><td>Hayır</td><td>Dilin ayrılmış sözcüklerindendir.</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>Büyük ve küçük harf ayrıdır: <code>Fiyat</code> ile <code>fiyat</code> iki değişkendir.</li>
  <li>Programda değişmeyecek değerler büyük harfle adlandırılır: <code>KDV_ORANI = 0.20</code>. Bu bir kural değil, gelenektir.</li>
</ul>'''),
('Değişkenler', 'İki Değişkenin Değerini Değiştirmek', 'Adım adım', '''
[[iz]]
sol = "çay"  #: Sol bardakta çay var.
sag = "su"  #: Sağ bardakta su var.
gecici = sol  #: Soldaki değere üçüncü bir ad verildi.
sol = sag  #: <code>sol</code> artık <code>"su"</code> değerini gösterir. Eski değer <code>gecici</code> ile korunur.
sag = gecici  #: Korunan değer sağa verildi; değiştirme tamamlandı.
print(sol, sag)  #: Değerler yer değiştirmiştir.
[[/iz]]
<p style="margin-top:10px">Python'da aynı işin kısa yazımı da vardır: <code>sol, sag = sag, sol</code>. Sağ taraf bütünüyle hesaplandıktan sonra atama yapılır.</p>'''),
('Değişkenler', 'Değeri Güncellemek', '', '''
[[py]]
bakiye = 500
bakiye = bakiye - 120
print(bakiye)
bakiye += 40
print(bakiye)
[[/py]]
<ul style="margin-top:12px">
  <li><code>bakiye = bakiye - 120</code> bir denklem değildir. Eski değerden 120 çıkarılır, sonuç aynı ada bağlanır.</li>
  <li><code>bakiye += 40</code>, <code>bakiye = bakiye + 40</code> satırının kısa yazımıdır. <code>-=</code>, <code>*=</code> ve <code>/=</code> de aynı biçimde çalışır.</li>
  <li>Güncellenen değişkene daha önce bir değer atanmış olmalıdır; aksi durumda <code>NameError</code> oluşur.</li>
</ul>'''),
('Temel tipler', 'Beş Temel Tip', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Tip</th><th>Ne tutar?</th><th>Örnek</th></tr></thead>
  <tbody>
    <tr><td><code>int</code></td><td>Tam sayı</td><td><code>42</code>, <code>-7</code>, <code>1_000_000</code></td></tr>
    <tr><td><code>float</code></td><td>Ondalıklı sayı</td><td><code>3.14</code>, <code>-0.5</code>, <code>2.0</code></td></tr>
    <tr><td><code>str</code></td><td>Dizgi, yani metin</td><td><code>"Giresun"</code>, <code>"42"</code></td></tr>
    <tr><td><code>bool</code></td><td>Mantıksal değer</td><td><code>True</code>, <code>False</code></td></tr>
    <tr><td><code>NoneType</code></td><td>Değer yok</td><td><code>None</code></td></tr>
  </tbody>
</table>
[[py]]
print(type(42), type("42"))
print(type(2.0), type(True))
[[/py]]
<p style="margin-top:8px"><code>type</code> bir değerin tipini verir. Çıktıdaki <code>class</code> burada tip demektir. Tırnak içindeki 42 metindir.</p>'''),
('Temel tipler', 'Tam Sayılar ve Ondalıklı Sayılar', '', '''
[[py]]
print(2 ** 70)
print(10 / 2, 10 // 2)
print(3 + 0.5)
nufus = 85_000_000
print(nufus)
[[/py]]
<ul style="margin-top:12px">
  <li>Tam sayıların sabit bir üst sınırı yoktur; büyüklüğü bellek belirler.</li>
  <li>Ondalıklı sayılar sabit yer kaplar ve yaklaşık 15-17 anlamlı basamak taşır.</li>
  <li>Bir işlemde iki tip karışırsa sonuç <code>float</code> olur.</li>
  <li><code>/</code> işlemi iki tam sayıda bile <code>float</code> verir.</li>
</ul>'''),
('İşleçler', 'Aritmetik İşleçler', '', '''
<table class="ds-deck__table">
  <thead><tr><th>İşleç</th><th>İşlem</th><th>Örnek</th><th>Sonuç</th></tr></thead>
  <tbody>
    <tr><td><code>+</code> &nbsp; <code>-</code></td><td>Toplama, çıkarma</td><td><code>17 - 5</code></td><td><code>12</code></td></tr>
    <tr><td><code>*</code></td><td>Çarpma</td><td><code>17 * 5</code></td><td><code>85</code></td></tr>
    <tr><td><code>/</code></td><td>Bölme</td><td><code>17 / 5</code></td><td><code>3.4</code></td></tr>
    <tr><td><code>//</code></td><td>Aşağı yuvarlayan bölme</td><td><code>17 // 5</code></td><td><code>3</code></td></tr>
    <tr><td><code>%</code></td><td>Bölmeden kalan</td><td><code>17 % 5</code></td><td><code>2</code></td></tr>
    <tr><td><code>**</code></td><td>Üs alma</td><td><code>2 ** 5</code></td><td><code>32</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Dizgilerde <code>+</code> uç uca ekler, <code>*</code> yineler: <code>"ha" * 3</code> sonucu <code>"hahaha"</code> olur.</div>'''),
('İşleçler', 'Bölüm ve Kalanın Kullanımı', '', '''
[[py]]
saniye = 7384
saat = saniye // 3600
dakika = saniye % 3600 // 60   # önce %, sonra //
kalan = saniye % 60
print(saat, dakika, kalan)
[[/py]]
<ul style="margin-top:12px">
  <li><code>n % 2</code> çift sayılarda 0, tek sayılarda 1 verir.</li>
  <li><code>n % 10</code> pozitif bir tam sayının son basamağını, <code>n // 10</code> son basamağı atılmış hâlini verir.</li>
  <li><code>//</code> her zaman aşağı yuvarlar: <code>-7 // 2</code> sonucu <code>-4</code>'tür.</li>
</ul>'''),
('İşleçler', 'İşlem Önceliği', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Sıra</th><th>İşleç</th><th>Not</th></tr></thead>
  <tbody>
    <tr><td>1</td><td><code>( )</code></td><td>Parantez içi önce hesaplanır.</td></tr>
    <tr><td>2</td><td><code>**</code></td><td>Sağdan sola: <code>2 ** 3 ** 2</code> = 2⁹</td></tr>
    <tr><td>3</td><td><code>-x</code></td><td>Bu yüzden <code>-3 ** 2</code> = -9</td></tr>
    <tr><td>4</td><td><code>*</code> <code>/</code> <code>//</code> <code>%</code></td><td>Soldan sağa</td></tr>
    <tr><td>5</td><td><code>+</code> <code>-</code></td><td>Soldan sağa</td></tr>
  </tbody>
</table>
[[py]]
print(20 - 6 / 2 * 3)
print((20 - 6) / (2 * 3))
[[/py]]'''),
('Tip dönüşümü', 'Tipler Arasında Dönüşüm', '', '''
[[repl]]
int("250")
int(3.9)
float("3.9")
str(250) + " TL"
bool(0)
bool("0")
[[/repl]]
<ul style="margin-top:12px">
  <li><code>int</code> ondalık kısmı atar, yuvarlamaz.</li>
  <li><code>str</code> sayıyı metne çevirir; böylece başka bir metne eklenebilir.</li>
  <li><code>bool</code>, sıfır, boş dizgi ve <code>None</code> için <code>False</code> verir. Sayıların ve dizgilerin geri kalanı <code>True</code> olur.</li>
</ul>'''),
('Tip dönüşümü', 'Başarısız Dönüşüm', '', '''
[[py hata]]
yanit = "3.5"    # input ile gelen metin
kilo = int(yanit)
print(kilo * 60)
[[/py]]
<ul style="margin-top:12px">
  <li><code>int</code>, dizgide yalnız tam sayı yazımı kabul eder; <code>"3.5"</code> bu yazıma uymaz.</li>
  <li>Kesirli bir değer beklenen yerde <code>float(input(...))</code> kullanılır.</li>
</ul>'''),
('Ondalıklı sayılar', '0.1 + 0.2 Neden 0.3 Değildir?', '', '''
[[py]]
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)   # iki değer eşit mi?
print(f"{0.1:.20f}")      # 20 ondalık basamak
print(0.5 + 0.25)
[[/py]]
<ul style="margin-top:12px">
  <li><code>float</code> değerleri ikilik tabanda (yalnız 0 ve 1 ile) ve sınırlı basamakla saklanır.</li>
  <li>1/3 onluk tabanda nasıl sonsuza kadar sürüyorsa 0.1 de ikilik tabanda öyle sürer. Saklanan, en yakın değerdir.</li>
  <li>0.5 ve 0.25 ikinin kuvvetlerinin tersidir, tam olarak saklanır.</li>
  <li>Bu durum Python'a özgü değildir; aynı sayı biçimini kullanan dillerin çoğunda görülür.</li>
</ul>'''),
('Ondalıklı sayılar', 'Yuvarlama ve Karşılaştırma', '', '''
[[py]]
toplam = 0.1 + 0.2
print(round(toplam, 2))
print(abs(toplam - 0.3) < 0.000001)
print(round(2.5), round(3.5))
[[/py]]
<ul style="margin-top:12px">
  <li><code>round(x, n)</code> sayıyı noktadan sonra <code>n</code> basamağa yuvarlar. <code>n</code> yazılmazsa sonuç tam sayıdır.</li>
  <li>İki ondalıklı sayı <code>==</code> ile değil, aralarındaki farkın küçüklüğüyle karşılaştırılır. <code>abs</code> mutlak değeri verir.</li>
  <li>Tam ortadaki değer en yakın <strong>çift</strong> sayıya yuvarlanır.</li>
  <li>Para hesabı kuruş cinsinden tam sayıyla yapılırsa hata birikmez.</li>
</ul>'''),
('f-dizgileri', 'f-dizgileriyle Yazdırma', '', '''
[[py]]
urun = "peynir"
kilo = 0.75
fiyat = 390.5
print(f"{kilo} kg {urun}")
print(f"Tutar: {kilo * fiyat:.2f} TL")
print(f"{kilo * fiyat = }")
[[/py]]
<ul style="margin-top:12px">
  <li>Tırnağın önüne <code>f</code> konur; süslü ayraç içindeki ifade hesaplanıp metne yerleştirilir.</li>
  <li><code>:.2f</code> sayıyı noktadan sonra iki basamakla yazar. Değişkenin değeri aynı kalır.</li>
  <li><code>=</code> eklenirse ifadenin kendisi de yazılır; hata ararken elverişlidir.</li>
</ul>'''),
('f-dizgileri', 'Bölümün Uygulaması: Yol Masrafı', '', '''
[[py girdi="420|6.5|52.4|3"]]
yol = float(input("Yol (km): "))
tuketim = float(input("100 km'de yakıt (litre): "))
fiyat = float(input("Litre fiyatı (TL): "))
kisi = int(input("Kişi sayısı: "))
litre = yol * tuketim / 100
masraf = litre * fiyat
print(f"Yakıt: {litre:.1f} litre")
print(f"Kişi başı: {masraf / kisi:.2f} TL")
[[/py]]
<p style="margin-top:12px">Kişi sayısı tam sayı, öteki veriler ondalıklı olarak okunur. Yuvarlama yalnız yazdırma sırasında yapılır.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Atamada önce sağ taraf hesaplanır, sonuç soldaki ada bağlanır.</li>
  <li>Temel tipler <code>int</code>, <code>float</code>, <code>str</code>, <code>bool</code> ve <code>NoneType</code>'tır; <code>type</code> tipi gösterir.</li>
  <li><code>/</code> hep <code>float</code> verir; <code>//</code> bölümü, <code>%</code> kalanı bulur.</li>
  <li>Üs çarpmadan, çarpma toplamadan önce yapılır; parantez sırayı değiştirir.</li>
  <li><code>int</code> ondalık kısmı atar, <code>round</code> yuvarlar.</li>
  <li>Ondalıklı sayıların çoğu yaklaşık saklanır, bu yüzden <code>==</code> ile karşılaştırılmaz.</li>
  <li>f-dizgisi değerleri metnin içine yerleştirir ve biçimler.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>: An Informal Introduction to Python; Floating-Point Arithmetic, docs.python.org/3/tutorial.</li>
  <li>Python Software Foundation, <em>The Python Standard Library</em>: Built-in Types, docs.python.org/3/library/stdtypes.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Programlar verilerle çalışır ve bu verilere adlarıyla ulaşır. Bu bölümde önce değişken ve atama kavramları açıklanır, sonra Python\'un temel veri tipleri tanıtılır. İşleçler, öncelik kuralları ve tipler arası dönüşüm bunları izler. Ondalıklı sayılarla yapılan hesapların bazen neden beklenmedik sonuç verdiği ayrı bir kısımda ele alınır. Bölüm, sonuçları düzgün biçimde yazdırmayı sağlayan f-dizgileriyle biter.'
CIKTILAR = [
    ('Değişkenler', 'Atamanın nasıl çalıştığını açıklamak, kurallara uygun ve anlaşılır adlar seçmek.'),
    ('Tipler', 'Tam sayı, ondalıklı sayı, dizgi, mantıksal değer ve <code>None</code> tiplerini ayırt etmek.'),
    ('İfadeler', 'İşleç önceliğini kullanarak bir ifadenin sonucunu ve tipini bulmak.'),
    ('Dönüşüm', 'Değerleri tipler arasında çevirmek; ondalıklı sayıları doğru yuvarlamak ve karşılaştırmak.'),
]
NOT = [
('Değişkenler ve atama', '''
<h3>Değere ad vermek</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 2.1</span>
<p><strong>Değişken</strong>, bir değere verilen addır. Bir adı bir değere bağlama işlemine <strong>atama</strong> denir ve <code>=</code> işaretiyle yapılır.</p></div>
<p>Atama satırının iki tarafı vardır. Önce sağ taraftaki işlem yapılır, ardından çıkan sonuç soldaki ada bağlanır:</p>
[[py]]
bilet = 18
kisi = 4
toplam = bilet * kisi
print(toplam)
[[/py]]
<p>Matematikteki eşitlikten farklı olarak iki taraf birbirinin yerine geçmez. <code>bilet * kisi = toplam</code> yazımı söz dizimi hatasıdır, çünkü solda bir ad bulunması gerekir. Değişkenin önceden bildirilmesine de gerek yoktur; ad, ilk atama yapıldığında oluşur. Değer atanmamış bir ad kullanılırsa <code>NameError</code> ortaya çıkar.</p>
<h3>Değeri güncellemek</h3>
<p>Bir ad program boyunca farklı değerlere bağlanabilir. Yeni değer çoğu zaman eskisinden hesaplanır:</p>
[[py]]
bakiye = 500
bakiye = bakiye - 120
print(bakiye)
bakiye += 40
print(bakiye)
[[/py]]
<p>İkinci satır matematikte çözümsüz bir denklem gibi görünür. Atama olarak okunduğunda anlamı açıktır: bakiyenin o anki değerinden 120 çıkarılır, sonuç yeniden <code>bakiye</code> adını alır. Bu kalıp çok sık kullanıldığı için kısa bir yazımı vardır. <code>bakiye += 40</code> satırı <code>bakiye = bakiye + 40</code> ile aynı işi yapar. <code>+</code> ve <code>*</code> gibi işlem işaretlerine <strong>işleç</strong> denir; öteki aritmetik işleçlerin de <code>-=</code>, <code>*=</code>, <code>/=</code>, <code>//=</code> gibi kısa biçimleri bulunur.</p>
<h3>İki değeri değiştirmek</h3>
<p>İki değişkenin değerleri yer değiştirecekse yalnız iki atama yetmez. İlk atama, değerlerden birine ulaşan tek adı başka yere bağlar ve o değer kaybolur:</p>
[[py]]
sol = "çay"
sag = "su"
sol = sag
sag = sol
print(sol, sag)
[[/py]]
<p>Çözüm, ilk değeri geçici bir adla korumaktır: önce <code>gecici = sol</code>, sonra <code>sol = sag</code>, en son <code>sag = gecici</code> yazılır. Python aynı işi tek satırda da yapabilir:</p>
[[py]]
sol = "çay"
sag = "su"
sol, sag = sag, sol
print(sol, sag)
[[/py]]
<p>Virgülle yazılan bu atamada sağdaki iki değer önce okunur, ardından soldaki adlara sırasıyla bağlanır.</p>
<h3>Ad seçmek</h3>
<p>Değişken adlarında harf, rakam ve alt çizgi kullanılır; ad rakamla başlayamaz, içinde boşluk ya da tire bulunamaz. <code>if</code>, <code>for</code>, <code>class</code> gibi dilin kendine ayırdığı sözcükler de ad olamaz. Büyük ve küçük harf ayrı sayıldığından <code>Fiyat</code> ile <code>fiyat</code> farklı değişkenlerdir.</p>
<p>Kurallara uymak yeterli değildir, adın neyi gösterdiği de anlaşılmalıdır. <code>x1</code> yerine <code>birim_fiyat</code> yazmak birkaç saniye sürer, programı okuyanı ise geriye dönüp anlam aramaktan kurtarır. Python programlarında birden çok sözcükten oluşan adlar küçük harfle yazılır ve alt çizgiyle ayrılır. Program boyunca değişmeyecek değerler geleneğe göre büyük harfle adlandırılır: <code>KDV_ORANI = 0.20</code>. Türkçe harfler de geçerlidir, ancak bu derste adlar <code>ogrenci_sayisi</code> örneğindeki gibi Türkçe karakter kullanılmadan yazılır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Hazır bir fonksiyonun adını değişken olarak kullanmak. Aşağıdaki programda <code>int</code> artık bir sayının adıdır, dönüşüm fonksiyonuna ulaşılamaz:</p>
[[py hata]]
int = 12
print(int("5"))
[[/py]]
<p>Python ilk satıra izin verir; hata, fonksiyon gerektiğinde ortaya çıkar. İletideki <code>not callable</code>, bir sayının fonksiyon gibi çağrılamayacağını söyler. <code>input</code>, <code>str</code> ve ileride kullanılacak <code>sum</code> ile <code>max</code> adlarında da aynı sorun yaşanır.</p></div>
'''),
('Temel tipler', '''
<p>Her değerin bir <strong>tipi</strong> vardır. Tip, değerin nasıl bir bilgi olduğunu ve onunla hangi işlemlerin yapılabileceğini belirler. Bir değerin tipi <code>type</code> fonksiyonuyla öğrenilir:</p>
[[py]]
print(type(42))
print(type(2.0))
print(type("42"))
print(type(True))
print(type(None))
[[/py]]
<p>Çıktıdaki <code>class</code> sözcüğü sınıf anlamına gelir ve burada tip ile aynı şeyi anlatır. Sınıflar Bölüm 11'de ele alınır; şimdilik tırnak içindeki ada bakmak yeterlidir. Dersin ilk yarısında en çok karşılaşılan tipler Tablo 2.1'dedir.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 2.1: Temel tipler.</caption>
<thead><tr><th scope="col">Tip</th><th scope="col">Tuttuğu değer</th><th scope="col">Örnek</th></tr></thead><tbody>
<tr><th scope="row"><code>int</code></th><td>Tam sayı</td><td><code>42</code>, <code>-7</code></td></tr>
<tr><th scope="row"><code>float</code></th><td>Ondalıklı sayı</td><td><code>3.14</code>, <code>2.0</code></td></tr>
<tr><th scope="row"><code>str</code></th><td>Dizgi</td><td><code>"Giresun"</code></td></tr>
<tr><th scope="row"><code>bool</code></th><td>Mantıksal değer</td><td><code>True</code>, <code>False</code></td></tr>
<tr><th scope="row"><code>NoneType</code></th><td>Değer bulunmadığını gösteren tek değer</td><td><code>None</code></td></tr>
</tbody></table></div>
<h3>Sayılar</h3>
<p>Python'da tam sayıların sabit bir üst sınırı yoktur; sayı büyüdükçe daha çok bellek kullanılır. Uzun sayıların okunması için basamaklar alt çizgiyle ayrılabilir. Alt çizgi değeri etkilemez.</p>
[[py]]
print(2 ** 70)
print(85_000_000)
[[/py]]
<p>Ondalıklı sayılar ise sabit büyüklükte bir yerde saklanır ve yaklaşık 15-17 anlamlı basamak taşır. Çok büyük ve çok küçük değerler üslü biçimde yazılabilir: <code>1.5e3</code>, 1.5 × 10³ demektir. Noktanın bulunması tipi belirlemeye yeter; <code>2.0</code> değeri bir tam sayıya eşit olsa da tipi <code>float</code>'tur.</p>
<h3>Dizgiler, mantıksal değerler ve None</h3>
<p>Tırnak içindeki her şey dizgidir. <code>"42"</code> iki karakterden oluşan bir metindir ve onunla sayı hesabı yapılmaz. Dizgiler Bölüm 6'da ayrıntılı olarak işlenir.</p>
<p>Mantıksal tipin yalnız iki değeri vardır: <code>True</code> (doğru) ve <code>False</code> (yanlış). İlk harfleri büyüktür. Bu değerler genellikle bir karşılaştırmanın sonucu olarak ortaya çıkar:</p>
[[py]]
sicaklik = 31
print(sicaklik > 30)
print(sicaklik < 0)
[[/py]]
<p>Karşılaştırmalar Bölüm 3'ün konusudur. <code>None</code> ise henüz değer bulunmadığını belirtir. Sıfırdan ve boş dizgiden farklıdır: sınav notunun sıfır olması ile notun daha girilmemiş olması ayrı durumlardır.</p>
<h3>Tip değere aittir</h3>
<p>Python'da tip ada değil, değere bağlıdır. Aynı ad önce bir sayıyı, sonra bir metni gösterebilir:</p>
[[py]]
cevap = 7
print(type(cevap))
cevap = "yedi"
print(type(cevap))
[[/py]]
<p>Dil buna izin verse de bir adın program boyunca aynı tipte değerleri göstermesi, kodun izlenmesini kolaylaştırır.</p>
'''),
('İşleçler ve öncelik', '''
<h3>Aritmetik işleçler</h3>
<p>Değerlerin, adların ve işleçlerin birleşerek bir sonuç verdiği yazıma <strong>ifade</strong> denir. <code>17 / 5</code> bir ifadedir, <code>3.4</code> değerini verir. Aritmetik işleçler Tablo 2.2'de toplanmıştır.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 2.2: Aritmetik işleçler.</caption>
<thead><tr><th scope="col">İşleç</th><th scope="col">İşlem</th><th scope="col">Örnek</th><th scope="col">Sonuç</th></tr></thead><tbody>
<tr><th scope="row"><code>+</code>, <code>-</code></th><td>Toplama, çıkarma</td><td><code>17 - 5</code></td><td><code>12</code></td></tr>
<tr><th scope="row"><code>*</code></th><td>Çarpma</td><td><code>17 * 5</code></td><td><code>85</code></td></tr>
<tr><th scope="row"><code>/</code></th><td>Bölme</td><td><code>17 / 5</code></td><td><code>3.4</code></td></tr>
<tr><th scope="row"><code>//</code></th><td>Aşağı yuvarlayan bölme</td><td><code>17 // 5</code></td><td><code>3</code></td></tr>
<tr><th scope="row"><code>%</code></th><td>Bölmeden kalan</td><td><code>17 % 5</code></td><td><code>2</code></td></tr>
<tr><th scope="row"><code>**</code></th><td>Üs alma</td><td><code>2 ** 5</code></td><td><code>32</code></td></tr>
</tbody></table></div>
<p>İki tam sayının toplamı, farkı ve çarpımı yine tam sayıdır. İşleme bir ondalıklı sayı girerse sonuç da ondalıklı olur. <code>/</code> işleci bölme tam çıksa bile <code>float</code> verir:</p>
[[py]]
print(6 * 2)
print(6 * 2.0)
print(6 / 2)
[[/py]]
<h3>Bölüm ve kalan</h3>
<p><code>//</code> ile <code>%</code> çoğunlukla birlikte kullanılır. Bir miktarı büyük birimlere ayırırken birincisi kaç tam birim olduğunu, ikincisi geriye ne kaldığını bulur:</p>
[[py]]
saniye = 7384
saat = saniye // 3600
dakika = saniye % 3600 // 60
kalan = saniye % 60
print(saat, dakika, kalan)
[[/py]]
<p>Dakika satırında önce <code>saniye % 3600</code> ile tam saatlerden artan saniyeler bulunur, sonra bunun içinde kaç tam dakika olduğu hesaplanır.</p>
<p>Kalan işlemi başka işlerde de kullanılır. <code>n % 2</code> sonucunun 0 olması <code>n</code> sayısının çift olduğunu gösterir. Pozitif bir tam sayının son basamağı <code>n % 10</code> ile bulunur.</p>
<p><code>//</code> ondalık kısmı silmez, aşağı yuvarlar. Pozitif sayılarda iki işlem aynı sonucu verir, negatif sayılarda vermez:</p>
[[py]]
print(7 // 2, 7 % 2)
print(-7 // 2, -7 % 2)
[[/py]]
<p>-3.5'in altındaki ilk tam sayı -4 olduğu için ikinci satırdaki bölüm -4'tür. Kalan da buna uyar: -4 × 2 + 1 = -7.</p>
<h3>Öncelik</h3>
<p>Birden çok işleç içeren ifadelerde önce parantez içi, sonra üs, ardından çarpma ve bölme grubu, en son toplama ve çıkarma hesaplanır. Aynı gruptaki işleçler soldan sağa uygulanır. Üs alma bu kuralın dışındadır, sağdan sola ilerler.</p>
[[py]]
print(20 - 6 / 2 * 3)
print((20 - 6) / (2 * 3))
print(2 ** 3 ** 2)
print(-3 ** 2)
[[/py]]
<p>İlk satırda önce 6 / 2, sonra 3 ile çarpma, en son çıkarma yapılır. Üçüncü satır 2 ** 9 anlamına gelir. Son satırda üs, eksi işaretinden önce uygulandığı için sonuç 9 değil, -9'dur; eksi üçün karesi isteniyorsa <code>(-3) ** 2</code> yazılır.</p>
<p>Öncelik sırası bilinse bile karmaşık ifadelerde parantez kullanmak yararlıdır. Fazladan bir parantez sonucu değiştirmez, okuyanın işini kolaylaştırır.</p>
<h3>Dizgilerle + ve *</h3>
<p>Aynı işleçler dizgilerde başka anlam taşır: <code>+</code> uç uca ekler, <code>*</code> yineler.</p>
[[py]]
print("kara" + "deniz")
print("ha" * 3)
[[/py]]
'''),
('Tip dönüşümü', '''
<p>Dizgi ile sayı doğrudan toplanamaz, çünkü Python toplama mı yoksa birleştirme mi istendiğini tahmin etmez. Bu durumda değerlerden biri, tip adıyla aynı adı taşıyan bir fonksiyonla dönüştürülür.</p>
[[py]]
adet = int("250")
print(adet + 1)
print(str(adet) + " TL")
print(float("3.9"))
print(int(3.9), int(-3.9))
[[/py]]
<p><code>int</code> bir ondalıklı sayı aldığında ondalık kısmı atar; yuvarlama yapmaz. Bu yüzden 3.9'dan 3, -3.9'dan -3 elde edilir. En yakın tam sayı gerekiyorsa <code>round</code> kullanılır.</p>
<p>Dönüşüm eski değeri değiştirmez, yeni bir değer üretir. <code>int(yas)</code> tek başına yazıldığında sonuç kaybolur; <code>yas = int(yas)</code> biçiminde atanması gerekir.</p>
<h3>Mantıksal değere dönüşüm</h3>
<p><code>bool</code>, sıfırı, boş dizgiyi ve <code>None</code> değerini <code>False</code> sayar. Bunların dışındaki sayılar ve dizgiler <code>True</code> olur:</p>
[[py]]
print(bool(0), bool(0.0), bool(""), bool(None))
print(bool(-5), bool("0"), bool(" "))
[[/py]]
<p><code>"0"</code> ve <code>" "</code> birer karakter içerdiği için boş sayılmaz. Ters yönde, <code>True</code> hesapta 1, <code>False</code> ise 0 gibi davranır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Kesirli bir girdiyi <code>int</code> ile okumak. <code>int</code>, dizgide yalnız tam sayı yazımı kabul eder:</p>
[[py hata]]
yanit = "3.5"    # input ile gelen metin
kilo = int(yanit)
print(kilo * 60)
[[/py]]
<p>İleti, metnin onluk tabanda (<code>base 10</code>) yazılmış bir tam sayı olmadığını söyler. Değer kesirli olabiliyorsa <code>float(yanit)</code> yazılır. <code>int(3.5)</code> çalıştığı hâlde <code>int("3.5")</code> hata verir; ilki bir sayıyı, ikincisi bir metni dönüştürür.</p></div>
'''),
('Ondalıklı sayılarla çalışma', '''
<h3>Yaklaşık değerler</h3>
<p>Aşağıdaki sonuç, programlamaya yeni başlayanları çoğu zaman şaşırtır:</p>
[[py]]
print(0.1 + 0.2)
print(0.5 + 0.25)
[[/py]]
<p>Nedeni, <code>float</code> değerlerinin saklanma biçimidir. Bilgisayar bu sayıları ikilik tabanda, yani yalnız 0 ve 1 basamaklarıyla ve sınırlı uzunlukta tutar. Onluk tabanda 1/3 sayısı 0.333... biçiminde bitmeden sürer; ikilik tabanda da 0.1 aynı durumdadır. Bu yüzden 0.1'in kendisi değil, ona en yakın ikilik sayı saklanır. Çok sayıda basamak istendiğinde fark görünür. Aşağıdaki yazım sayıyı noktadan sonra 20 basamakla yazdırır; nasıl kurulduğu bir sonraki kesimde, f-dizgileriyle birlikte anlatılır:</p>
[[py]]
print(f"{0.1:.20f}")
print(f"{0.5:.20f}")
[[/py]]
<p>0.5 ve 0.25 ise 1/2 ve 1/4'tür, ikilik tabanda tam yazılır. Python bir <code>float</code> değerini yazdırırken onu ayırt etmeye yeten en kısa yazımı seçer. <code>print(0.1)</code> çıktısının <code>0.1</code> olması bundandır; saklanan değer yine yaklaşıktır. Bu durum Python'un kusuru değildir. C ve Java gibi, aynı sayı biçimini kullanan dillerde de aynı değer elde edilir.</p>
<h3>Yuvarlama</h3>
<p><code>round(x, n)</code> sayıyı noktadan sonra <code>n</code> basamağa yuvarlar. İkinci argüman yazılmazsa sonuç bir tam sayıdır.</p>
[[py]]
print(round(3.14159, 2))
print(round(7.6))
print(round(2.5), round(3.5))
[[/py]]
<p>Son satırda iki sayı da tam ortadadır. Python böyle değerleri en yakın çift sayıya yuvarlar; 2.5'ten 2, 3.5'ten 4 elde edilir. Hep yukarı yuvarlamak uzun toplamlarda sonucu büyütürdü, çift sayı kuralı bu kaymayı azaltır.</p>
<h3>Karşılaştırma</h3>
<p>İki değerin eşit olup olmadığını soran işleç <code>==</code>'dir. Ondalıklı sayılarda küçük bir fark bile bu sorunun yanıtını <code>False</code> yapar. Bunun yerine farkın yeterince küçük olup olmadığına bakılır; <code>abs</code> bir sayının mutlak değerini verir.</p>
[[py]]
toplam = 0.1 + 0.2
print(toplam == 0.3)
print(abs(toplam - 0.3) < 0.000001)
[[/py]]
<p>Para hesaplarında yaygın bir çözüm, tutarları kuruş cinsinden tam sayı olarak saklamaktır. Tam sayılarda toplama kesindir; liraya yalnız yazdırırken çevrilir:</p>
[[py]]
simit = 1510
ayran = 2520
toplam = simit + ayran
print(toplam // 100, "lira", toplam % 100, "kuruş")
[[/py]]
'''),
('f-dizgileriyle yazdırma', '''
<p>Metin ile değerleri virgülle ya da <code>+</code> ile birleştirmek uzun satırlarda karışıklık yaratır. <strong>f-dizgisi</strong> değerlerin metin içine doğrudan yerleştirilmesini sağlar. Açılış tırnağının önüne <code>f</code> yazılır, ifadeler süslü ayraç içine alınır:</p>
[[py]]
urun = "peynir"
kilo = 0.75
fiyat = 390.5
print(f"{kilo} kg {urun}")
print(f"Tutar: {kilo * fiyat} TL")
print(f"Tutar: {kilo * fiyat:.2f} TL")
[[/py]]
<p>İki nokta üst üste işaretinden sonra biçim belirtilir. <code>.2f</code>, noktadan sonra iki basamak demektir ve yalnız yazılan metni etkiler; değişkenin değeri aynı kalır. <code>round</code> ile 12.5 değeri iki basamağa yuvarlandığında ekranda yine <code>12.5</code> görülür, <code>:.2f</code> ise <code>12.50</code> yazar. Para tutarlarında bu yüzden biçimleme yeğlenir.</p>
<p>Süslü ayracın içindeki ifadenin sonuna <code>=</code> konursa ifadenin kendisi de yazılır. Bir hesabın ara değerlerini denetlerken kullanışlıdır:</p>
[[py]]
en = 4
boy = 7
print(f"{en * boy = }")
[[/py]]
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 2.1: Yol masrafı</span>
<p>Birlikte yolculuk edenlerin yakıt giderini paylaştıran program:</p>
[[py girdi="420|6.5|52.4|3"]]
yol = float(input("Yol (km): "))
tuketim = float(input("100 km'de yakıt (litre): "))
fiyat = float(input("Litre fiyatı (TL): "))
kisi = int(input("Kişi sayısı: "))

litre = yol * tuketim / 100
masraf = litre * fiyat
print(f"Yakıt: {litre:.1f} litre")
print(f"Toplam: {masraf:.2f} TL")
print(f"Kişi başı: {masraf / kisi:.2f} TL")
[[/py]]
<p>Kişi sayısı kesirli olamayacağı için <code>int</code>, öteki değerler <code>float</code> ile okunur. Ara sonuçlar yuvarlanmadan saklanır. Yuvarlama en sona, yazdırma satırlarına bırakıldığında küçük hatalar sonraki hesaplara taşınmaz.</p></div>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Tırnağın önündeki <code>f</code> harfini unutmak. Program hata vermez, süslü ayraçlar metin olarak yazılır:</p>
[[py]]
puan = 85
print("Puan: {puan}")
print(f"Puan: {puan}")
[[/py]]</div>
'''),
('Özet', '''
<ul>
<li>Değişken, bir değere verilen addır. Atamada önce sağ taraf hesaplanır, sonra sonuç ada bağlanır.</li>
<li>Adlar harf, rakam ve alt çizgiden oluşur, rakamla başlamaz. Hazır fonksiyonların adları değişken olarak kullanılmaz.</li>
<li>Temel tipler <code>int</code>, <code>float</code>, <code>str</code>, <code>bool</code> ve <code>None</code> değerinin tipidir. Tip ada değil, değere aittir.</li>
<li><code>/</code> her zaman <code>float</code> verir. <code>//</code> aşağı yuvarlanmış bölümü, <code>%</code> kalanı bulur.</li>
<li>Öncelik sırası parantez, üs, çarpma ve bölme, toplama ve çıkarmadır.</li>
<li><code>int</code> ondalık kısmı atar; <code>round</code> yuvarlar ve tam ortadaki değerlerde çift sayıyı seçer.</li>
<li>Ondalıklı sayıların çoğu yaklaşık saklanır. Karşılaştırma, farkın küçüklüğüne bakılarak yapılır.</li>
<li>f-dizgisi değerleri metne yerleştirir; <code>:.2f</code> iki ondalık basamak yazar.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\na = 10\nb = a\na = a + 5\nprint(a, b)\n[[/py]]',
 '<p>Çıktı <code>15 10</code> olur. <code>b = a</code> satırı <code>b</code> adını o anki değere, 10\'a bağlar. <code>a</code> sonradan yeni bir değer aldığında <code>b</code> bundan etkilenmez.</p>'),
('<p>Üç basamaklı bir tam sayının basamakları toplamı, yalnız aritmetik işleçlerle nasıl bulunur?</p>',
 '[[py girdi="472"]]\nn = int(input("Sayı: "))\nyuzler = n // 100\nonlar = n // 10 % 10\nbirler = n % 10\nprint(yuzler + onlar + birler)\n[[/py]]<p><code>n // 10</code> son basamağı atar; <code>% 10</code> geriye kalan sayının son basamağını, yani onlar basamağını verir.</p>'),
('<p><code>7 / 2</code>, <code>7 // 2</code>, <code>int(-3.5)</code> ve <code>-7 // 2</code> ifadelerinin sonuçları nedir?</p>',
 '<p>Sırasıyla <code>3.5</code>, <code>3</code>, <code>-3</code> ve <code>-4</code>. <code>int</code> ondalık kısmı atarak sıfıra yaklaşır, <code>//</code> ise her zaman aşağı yuvarlar. Fark negatif sayılarda görülür.</p>'),
('<p>Bir kargo kolisine 12 şişe sığmaktadır. Verilen şişe sayısı için kaç dolu koli çıkacağını ve kaç şişe artacağını yazan program nasıl olur?</p>',
 '[[py girdi="150"]]\nsise = int(input("Şişe sayısı: "))\nprint(f"{sise // 12} koli, {sise % 12} şişe artar")\n[[/py]]<p>Bölüm dolu kolileri, kalan ise açıkta kalan şişeleri verir: 12 × 12 + 6 = 150.</p>'),
('<p><code>0.1 * 3 == 0.3</code> ifadesinin sonucu neden <code>False</code> olur? Karşılaştırma nasıl yazılmalıdır?</p>',
 '<p>0.1 yaklaşık saklandığı için çarpım 0.3 için saklanan değerden çok az farklıdır. <code>abs(0.1 * 3 - 0.3) &lt; 0.000001</code> ifadesi farkın küçük olup olmadığını sorar ve <code>True</code> verir.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, An Informal Introduction to Python, <a href="https://docs.python.org/3/tutorial/introduction.html">docs.python.org/3/tutorial/introduction.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, Floating-Point Arithmetic: Issues and Limitations, <a href="https://docs.python.org/3/tutorial/floatingpoint.html">docs.python.org/3/tutorial/floatingpoint.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, Built-in Types, <a href="https://docs.python.org/3/library/stdtypes.html">docs.python.org/3/library/stdtypes.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

D, T, O, C, F, Y = 'Değişkenler', 'Temel tipler', 'İşleçler', 'Tip dönüşümü', 'Ondalıklı sayılar', 'f-dizgileri'
SORULAR = [
dict(tur='mc', konu=D, ad='Geçerli Ad', soru='<p class="dsq-q">Hangisi geçerli bir değişken adıdır?</p>',
     sik=['<code>_puan2</code>', '<code>2puan</code>', '<code>son-puan</code>', '<code>son puan</code>'], dogru=0,
     neden='Ad alt çizgiyle başlayabilir ve içinde rakam bulunabilir. Rakamla başlayan, tire ya da boşluk içeren yazımlar ad olamaz.'),
dict(tur='iz', konu=D, ad='Güncellenen Değerler', soru='<p class="dsq-q">Her adımdan sonra değişkenlerin değeri nedir? Program ne yazar?</p>',
     kod='[[iz]]\nx = 6  #: <code>x</code> 6 oldu.\ny = x // 4  #: 6 içinde 4 bir kez bulunur; <code>y</code> 1 oldu.\nx += y  #: <code>x</code> önceki değerinden 1 fazla.\ny = x * y  #: Yeni <code>x</code> ile eski <code>y</code> çarpıldı.\nx = x % 4  #: 7\'nin 4 ile bölümünden kalan 3\'tür.\nprint(x, y)  #: Son değerler yazıldı.\n[[/iz]]'),
dict(tur='kod', konu=D, ad='Yer Değiştiren İşaretler', yan=True, soru='<p class="dsq-q">Program puana 5 eklemek için yazılmıştır, ancak 65 yerine 5 yazar. Hata nerededir?</p>[[py]]\npuan = 60\npuan =+ 5\nprint(puan)\n[[/py]]',
     cevap='<p>İşaretlerin sırası terstir. Python ikinci satırı <code>puan = +5</code> olarak okur: <code>+5</code>, artı işaretli 5 sayısıdır. Eski değer kullanılmaz.</p><p>Doğru yazım:</p><pre>puan += 5</pre><p>İki yazım da kurallara uygun olduğu için hata iletisi çıkmaz.</p>'),
dict(tur='klasik', konu=D, ad='Kaybolan Değer', yan=True, soru='<p class="dsq-q">Program iki değeri yer değiştirmek için yazılmıştır, ancak iki değişken de aynı değeri gösterir. Neden?</p>[[py]]\nilk = "Deniz"\nson = "Zeynep"\nilk = son\nson = ilk\nprint(ilk, son)\n[[/py]]',
     cevap='<p>Üçüncü satırdan sonra <code>"Deniz"</code> değerini gösteren bir ad kalmaz. Dördüncü satır, <code>ilk</code> adının yeni değerini geri verir.</p><p>Çözüm eski değeri korumaktır:</p><pre>gecici = ilk\nilk = son\nson = gecici</pre><p>Kısa yazımı: <code>ilk, son = son, ilk</code></p>'),
dict(tur='mc', konu=T, ad='Sonucun Tipi', soru='<p class="dsq-q"><code>8 / 4</code> ifadesinin sonucu nedir?</p>',
     sik=['<code>int</code> tipinde <code>2</code>', '<code>str</code> tipinde <code>"2"</code>', '<code>float</code> tipinde <code>2.0</code>', '<code>bool</code> tipinde <code>True</code>'], dogru=2,
     neden='<code>/</code> işleci bölme tam çıksa da <code>float</code> verir. Tam sayı sonuç için <code>8 // 4</code> yazılır.'),
dict(tur='iz', konu=T, ad='Değişen Tipler', soru='<p class="dsq-q">Her satırdan sonra <code>n</code> değişkeninin değeri ve tipi nedir?</p>',
     kod='[[iz]]\nn = 9  #: <code>int</code>: tam sayı.\nn = n / 3  #: <code>float</code>: <code>/</code> her zaman ondalıklı sayı verir.\nn = str(n)  #: <code>str</code>: değer artık üç karakterlik bir metindir.\nn = n + "5"  #: <code>str</code>: toplama yapılmadı, metnin sonuna 5 eklendi.\nn = float(n)  #: <code>float</code>: metin yeniden sayıya çevrildi.\nprint(n + 1)  #: Bu kez sayı toplaması yapıldı.\n[[/iz]]'),
dict(tur='kod', konu=O, ad='Öncelik', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nprint(2 + 3 * 4)\nprint((2 + 3) * 4)\nprint(2 * 3 ** 2)\nprint(17 % 5 * 2)\n[[/py]]',
     cevap='<pre>14\n20\n18\n4</pre><ul><li>Çarpma toplamadan önce yapılır, parantez sırayı değiştirir.</li><li>Üs çarpmadan önce gelir: 2 × 9.</li><li><code>%</code> ile <code>*</code> aynı önceliktedir, soldan sağa uygulanır: 2 × 2.</li></ul>'),
dict(tur='klasik', konu=O, ad='Süreyi Ayırmak', yan=True, soru='<p class="dsq-q">Bir film 137 dakika sürmektedir. Süreyi <code>2 saat 17 dakika</code> biçiminde yazan program nasıl yazılır?</p>',
     cevap='[[py]]\nsure = 137\nsaat = sure // 60\ndakika = sure % 60\nprint(f"{saat} saat {dakika} dakika")\n[[/py]]<p>Bölüm tam saatleri, kalan ise artan dakikaları verir.</p>'),
dict(tur='klasik', konu=O, ad='Varış Saati', yan=True, soru='<p class="dsq-q">Bir otobüs 21.40\'ta kalkar ve yol 390 dakika sürer. Varış saatini hesaplayan bir program yazın. Gece yarısından sonra saat yeniden 0\'dan başlamalıdır.</p>',
     cevap='[[py]]\nkalkis = 21 * 60 + 40\nvaris = (kalkis + 390) % (24 * 60)\nsaat = varis // 60\ndakika = varis % 60\nprint(f"Varış: {saat}.{dakika}")\n[[/py]]<p>Saat önce dakikaya çevrilir. Bir gün 1440 dakikadır; bu sayıya göre alınan kalan, gece yarısını aşan süreyi verir.</p>'),
dict(tur='mc', konu=C, ad='Metin ve Sayı', soru='<p class="dsq-q"><code>"4" * 3</code> ifadesinin sonucu nedir?</p>',
     sik=['<code>12</code>', '<code>"12"</code>', '<code>TypeError</code>', '<code>"444"</code>'], dogru=3,
     neden='Dizgi ile tam sayının çarpımı dizgiyi yineler. Sayı hesabı için <code>int("4") * 3</code> yazılmalıdır.'),
dict(tur='kod', konu=C, ad='Dönüşümler', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nprint(int(9.99))\nprint(int(-9.99))\nprint(float(5))\nprint(bool("False"))\n[[/py]]',
     cevap='<pre>9\n-9\n5.0\nTrue</pre><ul><li><code>int</code> ondalık kısmı atar.</li><li><code>float(5)</code> aynı büyüklükte, ama ondalıklı bir sayıdır.</li><li><code>"False"</code> boş olmayan bir dizgidir; anlamına bakılmaz.</li></ul>'),
dict(tur='mc', konu=F, ad='Yuvarlama', soru='<p class="dsq-q"><code>round(4.5)</code> hangi değeri verir?</p>',
     sik=['<code>4</code>', '<code>5</code>', '<code>4.5</code>', '<code>5.0</code>'], dogru=0,
     neden='4.5 iki tam sayının tam ortasındadır. Python bu durumda çift olanı, yani 4\'ü seçer.'),
dict(tur='klasik', konu=F, ad='Beklenmedik Toplam', soru='<p class="dsq-q"><code>0.1 + 0.2</code> sonucu neden tam olarak <code>0.3</code> çıkmaz? Para hesabında bu sorun nasıl önlenir?</p>',
     cevap='<p><code>float</code> değerleri ikilik tabanda, sınırlı basamakla saklanır. 0.1 ve 0.2 bu tabanda bitmeden sürdüğü için yerlerine en yakın değerler tutulur; küçük farklar toplamda görünür hâle gelir.</p><p>Tutarlar kuruş cinsinden tam sayı olarak saklanırsa toplamlar kesin olur. Liraya yalnız sonucu yazarken geçilir.</p>'),
dict(tur='kod', konu=Y, ad='f-dizgisi', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nfiyat = 12.5\nadet = 3\nprint(f"{adet} x {fiyat:.2f}")\nprint("{adet} adet")\nprint(f"{fiyat * adet:.0f}")\n[[/py]]',
     cevap='<pre>3 x 12.50\n{adet} adet\n38</pre><ul><li><code>:.2f</code> iki ondalık basamak yazar.</li><li>İkinci dizginin önünde <code>f</code> yoktur, süslü ayraç metin sayılır.</li><li>37.5 ondalıksız yazılırken yuvarlanır; çift olan 38 seçilir.</li></ul>'),
]
