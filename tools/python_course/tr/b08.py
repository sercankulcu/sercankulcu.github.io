OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 8 sunumu: sözlükte anahtar ve değer, sayma ve gruplama kalıpları, anahtarla aramanın hızı, kümeler ve küme işlemleri.',
    'not': 'Python ile Programlama dersi Bölüm 8 ders notu: sözlük oluşturma, gezinme, sayma, gruplama, karma tablosu düşüncesi ve kümeler; çalıştırılabilen örneklerle.',
    'soru': 'Python ile Programlama dersi Bölüm 8 çalışma soruları: anahtar ve değer, get, sayma, gruplama, karma tablosu ve küme işlemleri üzerine cevaplı sorular.',
}
KONULAR = ['Anahtar ve değer', 'Sözlükte gezinme', 'Sayma ve gruplama', 'Hızlı arama', 'Kümeler', 'Yapı seçimi']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Sözlükler</strong><p>Anahtar ve değer çiftlerini saklamak, anahtarla değere ulaşmak.</p></div>
  <div class="ds-deck__card"><strong>Kalıplar</strong><p>Bir listedeki değerleri saymak ve ortak özelliklerine göre gruplamak.</p></div>
  <div class="ds-deck__card"><strong>Hız</strong><p>Anahtarla aramanın listede aramadan neden hızlı olduğunu açıklamak.</p></div>
  <div class="ds-deck__card"><strong>Kümeler</strong><p>Yinelenenleri ayıklamak; birleşim, kesişim ve fark almak.</p></div>
</div>'''),
('Anahtar ve değer', 'Sözlük Nedir?', '', '''
[[py]]
fiyat = {"simit": 15, "çay": 20, "tost": 85}
print(fiyat["çay"])
print(len(fiyat))
print(fiyat)
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Sözlük</strong> (dict), her biri bir <strong>anahtar</strong> ve bir <strong>değerden</strong> oluşan çiftleri saklar.</li>
  <li>Listede değere sıra numarasıyla, sözlükte anahtarla ulaşılır.</li>
  <li>Süslü ayraç kullanılır; anahtar ile değer arasına iki nokta konur.</li>
  <li>Bir anahtar sözlükte bir kez bulunur, aynı değer birden çok anahtara verilebilir.</li>
</ul>'''),
('Anahtar ve değer', 'Olmayan Anahtar', '', '''
[[py hata]]
fiyat = {"simit": 15, "çay": 20}
print("ayran" in fiyat)
print(fiyat.get("ayran", 0))
print(fiyat["ayran"])
[[/py]]
<ul style="margin-top:12px">
  <li><code>in</code> anahtarın varlığını denetler; değerlere bakmaz.</li>
  <li><code>get</code>, anahtar yoksa <code>None</code> ya da ikinci argümanı verir.</li>
  <li>Köşeli ayraçla erişimde olmayan anahtar <code>KeyError</code> hatasıdır.</li>
</ul>'''),
('Anahtar ve değer', 'Ekleme, Değiştirme ve Silme', '', '''
[[py]]
stok = {"kalem": 40, "defter": 25}
stok["silgi"] = 60        # yeni anahtar
stok["kalem"] = 38        # var olan anahtar
stok["defter"] -= 5
print(stok)
del stok["silgi"]
adet = stok.pop("defter")
print(adet, stok)
[[/py]]
<ul style="margin-top:12px">
  <li>Atama, anahtar yoksa çifti ekler; varsa eski değerin yerine yenisini yazar.</li>
  <li><code>del</code> çifti siler. <code>pop</code> hem siler hem değerini döndürür.</li>
  <li>Sözlük, liste gibi yerinde değişen bir nesnedir; iki ad aynı sözlüğü gösterebilir.</li>
</ul>'''),
('Anahtar ve değer', 'Neler Anahtar Olabilir?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Tip</th><th>Anahtar olur mu?</th><th>Örnek</th></tr></thead>
  <tbody>
    <tr><td><strong>Dizgi, sayı, bool</strong></td><td>Evet</td><td><code>{"ad": "Ece"}</code>, <code>{28: "Giresun"}</code></td></tr>
    <tr><td><strong>Demet</strong></td><td>İçindekiler de uygunsa evet</td><td><code>{(2, 3): "vezir"}</code></td></tr>
    <tr><td><strong>Liste, sözlük, küme</strong></td><td>Hayır, <code>TypeError</code></td><td><code>{[2, 3]: "vezir"}</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Değiştirilebilen yerleşik tipler anahtar olamaz. Anahtar sonradan değişseydi yeri de bulunamazdı.</li>
  <li>Değer için kısıt yoktur: liste, başka bir sözlük ya da fonksiyon olabilir.</li>
</ul>
<div class="ds-deck__callout"><code>1</code> ile <code>"1"</code> iki ayrı anahtardır. <code>1</code> ile <code>1.0</code> eşit olduğundan aynı anahtar sayılır.</div>'''),
('Sözlükte gezinme', 'Sözlükte Gezinme', '', '''
[[py]]
plaka = {"Giresun": 28, "Ordu": 52, "Trabzon": 61}
for il in plaka:
    print(il, end=" ")
print()
for il, no in plaka.items():
    print(f"{no}: {il}")
print(sum(plaka.values()))
[[/py]]
<ul style="margin-top:12px">
  <li>Doğrudan yazılan <code>for</code> döngüsü <strong>anahtarları</strong> verir.</li>
  <li><code>items()</code> çiftleri demet olarak, <code>values()</code> yalnız değerleri verir.</li>
  <li>Sıra, anahtarların eklenme sırasıdır.</li>
</ul>'''),
('Sözlükte gezinme', 'Sözlük Üreteci ve Sıralama', '', '''
[[py]]
notlar = {"Zeynep": 85, "Deniz": 45, "Mert": 70}
gecen = {ad: n for ad, n in notlar.items() if n >= 50}
print(gecen)
print(sorted(notlar))
def degeri(ad):
    return notlar[ad]
for ad in sorted(notlar, key=degeri, reverse=True):
    print(ad, notlar[ad])
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Sözlük üreteci</strong>, liste üreteci gibidir; <code>anahtar: değer</code> çifti üretir.</li>
  <li><code>sorted(sozluk)</code> anahtarların sıralı listesini verir.</li>
  <li>Değere göre sıralamak için <code>key</code>, anahtarı alıp değerini döndüren bir fonksiyon olur.</li>
</ul>'''),
('Sayma ve gruplama', 'Sayma Kalıbı', 'Adım adım', '''
[[iz]]
sayac = {}  #: Başlangıçta sözlük boştur.
for harf in "yayla":  #: Sıradaki harf alınır.
    sayac[harf] = sayac.get(harf, 0) + 1  #: Harf ilk kez görülüyorsa <code>get</code> 0 verir; her durumda 1 eklenir.
print(sayac)  #: Anahtarlar harfler, değerler kaç kez geçtikleridir.
[[/iz]]'''),
('Sayma ve gruplama', 'Gruplama Kalıbı', '', '''
[[py]]
kayitlar = [("Zeynep", "A"), ("Deniz", "B"), ("Mert", "A")]
subeler = {}
for ad, sube in kayitlar:
    if sube not in subeler:
        subeler[sube] = []
    subeler[sube].append(ad)
print(subeler)
[[/py]]
<ul style="margin-top:12px">
  <li>Anahtar grubun adı, değer ise o gruptakilerin listesidir.</li>
  <li>Grup ilk kez görüldüğünde boş liste oluşturulur, sonra eklemeye geçilir.</li>
  <li>Aynı iş tek satırla da yazılır: <code>subeler.setdefault(sube, []).append(ad)</code></li>
</ul>'''),
('Sayma ve gruplama', 'İç İçe Sözlükler', '', '''
[[py]]
ogrenciler = {
    "2601": {"ad": "Zeynep", "notlar": [80, 90]},
    "2602": {"ad": "Deniz", "notlar": [55, 65]},
}
print(ogrenciler["2601"]["ad"])
ogrenciler["2602"]["notlar"].append(75)
for no, kisi in ogrenciler.items():
    ort = sum(kisi["notlar"]) / len(kisi["notlar"])
    print(no, kisi["ad"], ort)
[[/py]]
<ul style="margin-top:12px">
  <li>Değerin kendisi sözlük ya da liste olabilir. Ayraçlar soldan sağa okunur.</li>
  <li>Öğrenci numarası tek olduğu için anahtar olarak addan daha uygundur.</li>
</ul>'''),
('Hızlı arama', 'Anahtarın Yeri Nasıl Bulunur?', '', '''
<div class="ds-deck__figure">[[akis]]Anahtar / "kiraz" > Karma değeri / 545 > Kova / 545 % 8 = 1 > Değer / kovadaki çift[[/akis]]</div>
<ul>
  <li>Sözlük bir <strong>karma tablosudur</strong> (hash table). Karma fonksiyonu anahtardan bir sayı üretir.</li>
  <li>Bu sayı, çiftin tablodaki yerini gösterir. Bütün anahtarlara tek tek bakılmaz.</li>
  <li>Şekildeki sayı harf kodlarının toplamıdır; Python'un kullandığı fonksiyon bundan daha karmaşıktır.</li>
  <li>İki anahtar aynı yeri gösterebilir. Buna <strong>çakışma</strong> denir; anahtarların kendileri de karşılaştırılarak doğru çift bulunur.</li>
</ul>
<div class="ds-deck__callout">Aynı düzen kümelerde de vardır. <code>in</code> işleminin sözlük ve kümede hızlı olması bundandır.</div>'''),
('Hızlı arama', 'Listede ve Sözlükte Arama', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Öğe sayısı</th><th>Listede en çok karşılaştırma</th><th>Sözlükte ortalama</th></tr></thead>
  <tbody>
    <tr><td>10</td><td>10</td><td>birkaç</td></tr>
    <tr><td>1.000</td><td>1.000</td><td>birkaç</td></tr>
    <tr><td>1.000.000</td><td>1.000.000</td><td>birkaç</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Listede <code>in</code>, öğe bulunana kadar baştan sona ilerler. Süre öğe sayısıyla orantılı artar.</li>
  <li>Sözlükte ortalama süre öğe sayısına bağlı değildir.</li>
  <li>Karşılığında sözlük, aynı sayıda öğeyi tutan listeden daha çok bellek kullanır.</li>
  <li><code>deger in sozluk.values()</code> yine baştan sona arar; hız yalnız anahtarlar için geçerlidir.</li>
</ul>'''),
('Kümeler', 'Küme', '', '''
[[py]]
sayilar = [4, 7, 4, 1, 7, 7]
tekil = set(sayilar)
print(len(sayilar), len(tekil))
print(sorted(tekil))
tekil.add(9)
tekil.discard(4)
print(9 in tekil, 4 in tekil)
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Küme</strong> (set), her değeri bir kez tutar; sırası ve dizini yoktur.</li>
  <li><code>add</code> ekler, <code>discard</code> varsa çıkarır. <code>remove</code> ise öğe yoksa hata verir.</li>
  <li>Kümeye yalnız anahtar olabilecek değerler konur.</li>
</ul>
<div class="ds-deck__callout">Boş küme <code>set()</code> ile oluşturulur; <code>{}</code> boş sözlüktür.</div>'''),
('Kümeler', 'Küme İşlemleri', '', '''
[[py yalniz]]
fizik = {"Zeynep", "Deniz", "Mert"}
kimya = {"Deniz", "Elif"}
[[/py]]
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>İşlem</th><th>Yazım</th><th>Sonuç</th></tr></thead>
  <tbody>
    <tr><td><strong>Birleşim</strong></td><td><code>fizik | kimya</code></td><td>Deniz, Elif, Mert, Zeynep</td></tr>
    <tr><td><strong>Kesişim</strong></td><td><code>fizik &amp; kimya</code></td><td>Deniz</td></tr>
    <tr><td><strong>Fark</strong></td><td><code>fizik - kimya</code></td><td>Mert, Zeynep</td></tr>
    <tr><td><strong>Simetrik fark</strong></td><td><code>fizik ^ kimya</code></td><td>Elif, Mert, Zeynep</td></tr>
    <tr><td><strong>Alt küme mi?</strong></td><td><code>{"Deniz"} &lt;= fizik</code></td><td><code>True</code></td></tr>
  </tbody>
</table>
<p style="margin-top:14px">İlk dört işlem yeni bir küme üretir, <code>fizik</code> ve <code>kimya</code> değişmez. Farkta sıra önemlidir: <code>kimya - fizik</code> yalnız Elif'i verir.</p>'''),
('Yapı seçimi', 'Hangi Yapı Seçilir?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Yapı</th><th>Özelliği</th><th>Uygun olduğu durum</th></tr></thead>
  <tbody>
    <tr><td><strong>Liste</strong></td><td>Sıralı, değiştirilebilir</td><td>Sırası önemli olan, yinelenebilen değerler</td></tr>
    <tr><td><strong>Demet</strong></td><td>Sıralı, değiştirilemez</td><td>Birlikte anlam taşıyan sabit sayıda değer</td></tr>
    <tr><td><strong>Sözlük</strong></td><td>Anahtardan değere</td><td>Bir ad ya da numarayla aranan bilgi</td></tr>
    <tr><td><strong>Küme</strong></td><td>Yinelenmeyen değerler</td><td>Var mı denetimi ve ortak öğeler</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Yapılar iç içe kullanılabilir: değeri liste olan sözlük, öğesi sözlük olan liste gibi.</li>
  <li>Bir listede sürekli <code>in</code> ile arama yapılıyorsa küme ya da sözlük daha uygundur.</li>
</ul>'''),
('Yapı seçimi', 'Bölümün Uygulaması: Kantin Siparişi', '', '''
[[py]]
fiyat = {"simit": 15, "çay": 20, "tost": 85}
siparis = {}
for urun in ["simit", "ayran", "çay", "simit"]:
    if urun in fiyat:
        siparis[urun] = siparis.get(urun, 0) + 1
toplam = 0
for urun, adet in siparis.items():
    toplam += adet * fiyat[urun]
    print(f"{urun:<6}{adet} x {fiyat[urun]}")
print("Toplam:", toplam, "TL")
[[/py]]
<p style="margin-top:12px">Fiyatlar bir sözlükte, adetler ikinci bir sözlüktedir. <code>fiyat</code> sözlüğünde bulunmayan <code>ayran</code> sayılmaz.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Sözlük, anahtar ve değer çiftlerini saklar; değere anahtarla ulaşılır.</li>
  <li>Olmayan anahtar için <code>in</code> ile denetim yapılır ya da <code>get</code> kullanılır.</li>
  <li><code>items()</code> döngüde anahtarı ve değeri birlikte verir.</li>
  <li>Saymada değer bir sayı, gruplamada bir listedir.</li>
  <li>Karma tablosu, aranan anahtarın yerini hesapladığı için arama hızlıdır.</li>
  <li>Küme yinelenenleri tutmaz; <code>|</code>, <code>&amp;</code>, <code>-</code> ve <code>^</code> ile işlem yapılır.</li>
  <li>Anahtarlar ve küme öğeleri liste gibi değiştirilebilen bir değer olamaz.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Data Structures”, docs.python.org/3/tutorial/datastructures.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Listede bir değere sıra numarasıyla ulaşılır. Oysa birçok bilgi bir adla ya da numarayla aranır: bir ürünün fiyatı, bir ilin plakası, bir öğrencinin notu. Bu bölümde böyle bilgiler için kullanılan sözlükler, ardından da yinelenen değer barındırmayan kümeler anlatılır. Sayma ve gruplama kalıpları kurulur, anahtarla aramanın neden hızlı olduğu küçük bir karma tablosu üzerinde gösterilir.'
CIKTILAR = [
    ('Sözlükler', 'Sözlük oluşturmak; çift eklemek, değiştirmek, silmek ve olmayan anahtarları hatasız ele almak.'),
    ('Kalıplar', 'Sözlükle sayma ve gruplama yapmak, sözlüğü değerine göre sıralamak.'),
    ('Hız', 'Karma tablosunun çalışma düşüncesini ve anahtarla aramanın neden hızlı olduğunu açıklamak.'),
    ('Kümeler', 'Yinelenenleri ayıklamak; birleşim, kesişim ve fark işlemlerini kullanmak.'),
]
NOT = [
('Sözlük: anahtar ve değer', '''
<h3>Sözlük oluşturma ve değere ulaşma</h3>
<p>Kantindeki ürünlerin fiyatları iki ayrı listede tutulabilir: birinde adlar, ötekinde aynı sırayla fiyatlar. Bu durumda çayın fiyatını bulmak için önce adının kaçıncı sırada olduğu aranır, sonra öteki listede o sıraya bakılır. Bir listeye ekleme yapılıp öteki unutulursa bütün eşleşmeler kayar. Sözlük, birbirine ait bu iki bilgiyi bir arada tutar.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 8.1</span>
<p><strong>Sözlük</strong> (<span lang="en">dictionary</span>), her biri bir <strong>anahtar</strong> ile bir <strong>değerden</strong> oluşan çiftleri saklayan veri yapısıdır. Anahtarlar yinelenmez ve değere anahtarıyla ulaşılır. Python'daki tip adı <code>dict</code>'tir.</p></div>
[[py]]
fiyat = {"simit": 15, "çay": 20, "tost": 85}
print(fiyat["çay"])
print(len(fiyat))
print(fiyat)
[[/py]]
<p>Çiftler süslü ayraç içine yazılır, aralarına virgül konur. İki noktanın solunda anahtar, sağında değer yer alır. Köşeli ayraç listedeki gibi kullanılır, ancak içine sıra numarası değil anahtar yazılır. <code>len</code> çift sayısını verir. Boş sözlük <code>{}</code> ile oluşturulur.</p>
<h3>Olmayan anahtar</h3>
<p>Sözlükte bulunmayan bir anahtar köşeli ayraçla istenirse <code>KeyError</code> oluşur. Hata iletisinde aranan anahtar yazar:</p>
[[py hata]]
fiyat = {"simit": 15, "çay": 20}
print(fiyat["ayran"])
[[/py]]
<p>Anahtarın bulunup bulunmadığı kesin değilse iki yol vardır. Birincisi <code>in</code> işleciyle önceden denetlemektir. İkincisi <code>get</code> metodudur; bu metot anahtar yoksa hata vermez, <code>None</code> döndürür. İkinci argüman verilmişse <code>None</code> yerine o değer gelir.</p>
[[py]]
fiyat = {"simit": 15, "çay": 20}
if "ayran" in fiyat:
    print(fiyat["ayran"])
else:
    print("Ayran satılmıyor")
print(fiyat.get("ayran"))
print(fiyat.get("ayran", 0))
print(20 in fiyat)
[[/py]]
<p>Son satırın sonucu <code>False</code> olur, çünkü <code>in</code> yalnız anahtarlara bakar. 20 bu sözlükte bir değerdir, anahtar değildir. <code>get</code> sözlüğe yeni bir çift de eklemez. Her anahtarın bulunması gereken bir programda köşeli ayraç daha uygundur, çünkü eksik bir anahtar hata iletisiyle hemen fark edilir.</p>
<h3>Ekleme, değiştirme ve silme</h3>
<p>Ekleme ile değiştirme aynı biçimde yazılır. Anahtar sözlükte yoksa yeni bir çift eklenir, varsa eski değerin yerine yenisi geçer.</p>
[[py]]
stok = {"kalem": 40, "defter": 25}
stok["silgi"] = 60        # yeni anahtar
stok["kalem"] = 38        # var olan anahtar
stok["defter"] -= 5
print(stok)
del stok["silgi"]
adet = stok.pop("defter")
print(adet, stok)
[[/py]]
<p><code>del</code> çifti siler. <code>pop</code> da siler, ayrıca silinen değeri döndürür. İkisi de anahtar yoksa <code>KeyError</code> verir; <code>pop</code> için ikinci bir argüman yazılırsa hata yerine o değer döner. Bir sözlüğün çiftlerini ötekine aktarmak için <code>update</code> kullanılır: <code>stok.update(yeni_gelenler)</code>. İki sözlükte de bulunan bir anahtarın değeri toplanmaz; eskisinin yerine yeni gelen yazılır.</p>
<p>Sözlük, liste gibi yerinde değişen bir nesnedir. Bölüm 7'de listeler için anlatılan durum burada da geçerlidir: <code>b = a</code> ataması sözlüğü kopyalamaz, aynı sözlüğe ikinci bir ad verir. Ayrı bir sözlük gerekiyorsa <code>a.copy()</code> yazılır.</p>
<h3>Anahtar olabilen değerler</h3>
<p>Dizgiler, sayılar ve içinde yalnız bu tür değerler bulunan demetler anahtar olabilir. Liste, sözlük ve küme anahtar olamaz, çünkü sonradan değiştirilebilir. Demet anahtar, iki bilgiyle birlikte aranan veriler için elverişlidir:</p>
[[py hata]]
tahta = {(1, 4): "şah", (1, 5): "vezir"}
print(tahta[(1, 4)])
tahta[[2, 3]] = "piyon"
[[/py]]
<p>Değerler için böyle bir kısıt yoktur; değer bir liste ya da başka bir sözlük olabilir. <code>28</code> ile <code>"28"</code> farklı tiplerde olduğundan iki ayrı anahtardır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Klavyeden okunan numarayı sayı anahtarlı bir sözlükte aramak. <code>input</code> dizgi verdiği için <code>plaka[input()]</code> ifadesi, anahtarlar tam sayıysa <code>KeyError</code> oluşturur. Okunan değer önce <code>int()</code> ile çevrilmelidir.</p></div>
'''),
('Sözlükte gezinme', '''
<h3>keys, values ve items</h3>
<p>Bir sözlük <code>for</code> döngüsüne doğrudan verildiğinde sırayla anahtarları üretir. Yalnız değerler için <code>values()</code>, ikisi birden gerekiyorsa <code>items()</code> kullanılır. <code>items()</code> her çifti iki öğeli bir demet olarak verir; döngüde bu demet iki ada açılır.</p>
[[py]]
plaka = {"Giresun": 28, "Ordu": 52, "Trabzon": 61}
for il in plaka:
    print(il)
for il, no in plaka.items():
    print(f"{no}: {il}")
print(sum(plaka.values()))
[[/py]]
<p>Sözlük, çiftleri eklendikleri sırada tutar ve döngü de bu sırayı izler. Var olan bir anahtarın değeri değiştirildiğinde yeri değişmez. Bununla birlikte sözlükte sıra numarasıyla erişim yoktur; <code>plaka[0]</code> ilk çifti vermez, 0 adlı anahtarı arar.</p>
<h3>Sözlük üreteci</h3>
<p>Liste üretecinin sözlük için olan biçimi süslü ayraçla yazılır ve her adımda bir <code>anahtar: değer</code> çifti üretir. Sözlük süzmek ya da iki listeyi eşleştirmek için kullanışlıdır:</p>
[[py]]
adlar = ["Zeynep", "Deniz", "Mert"]
puanlar = [85, 45, 70]
notlar = {ad: puan for ad, puan in zip(adlar, puanlar)}
print(notlar)
gecen = {ad: n for ad, n in notlar.items() if n >= 50}
print(gecen)
[[/py]]
<p>Koşulsuz eşleştirmede <code>dict(zip(adlar, puanlar))</code> yazımı da aynı sonucu verir.</p>
<h3>Değere göre sıralama</h3>
<p><code>sorted(notlar)</code> yalnız anahtarları alır ve sıralı bir liste döndürür. Değere göre sıralamak için <code>key</code> argümanına, anahtarı alıp değerini döndüren bir fonksiyon verilir:</p>
[[py]]
notlar = {"Zeynep": 85, "Deniz": 45, "Mert": 70}
print(sorted(notlar))
def degeri(ad):
    return notlar[ad]
for ad in sorted(notlar, key=degeri, reverse=True):
    print(ad, notlar[ad])
print("En yüksek:", max(notlar, key=degeri))
[[/py]]
<p>Aynı fonksiyon <code>max</code> ve <code>min</code> ile de kullanılabilir. Fonksiyon adından sonra parantez yazılmaz, çünkü fonksiyonu <code>sorted</code> kendisi çağırır. <code>key=notlar.get</code> yazımı da aynı işi görür; <code>get</code> zaten anahtarı alıp değerini döndüren bir metottur.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Sözlükte gezinirken çift eklemek ya da silmek. Python <code>dictionary changed size during iteration</code> iletisiyle <code>RuntimeError</code> verir. Silinecekler varsa döngü anahtarların kopyası üzerinde kurulur: <code>for ad in list(notlar):</code>. Çoğu durumda, kalacakları seçen bir sözlük üreteci daha kısadır.</p></div>
'''),
('Sayma ve gruplama', '''
<h3>Sayma</h3>
<p>Sözlüğün en sık kullanıldığı işlerden biri saymadır. Anahtar sayılan şey, değer ise o ana kadar kaç kez görüldüğüdür. Yeni bir harfle karşılaşıldığında sözlükte henüz sayısı yoktur; <code>get(harf, 0)</code> bu durumda 0 verir ve toplama iki durumda da çalışır.</p>
[[py]]
sayac = {}
for harf in "yayla":
    sayac[harf] = sayac.get(harf, 0) + 1
    print(harf, sayac)
[[/py]]
<p>Aynı kalıp oyların, kelimelerin ya da sınav notlarının sayılmasında değişmeden kullanılır. Standart kütüphanedeki <code>collections</code> modülünde bu iş için hazır bir <code>Counter</code> tipi de bulunur; modüllerin kullanımı Bölüm 10'da anlatılır.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 8.1: Kelime sıklığı</span>
<p>Bir metindeki kelimelerin kaç kez geçtiğini bulan ve en sık geçenleri yazan program:</p>
[[py]]
metin = "Az veren candan, çok veren maldan. Çok söz, az iş."
sayac = {}
for kelime in metin.lower().split():
    kelime = kelime.strip(".,")
    sayac[kelime] = sayac.get(kelime, 0) + 1

def sikligi(kelime):
    return sayac[kelime]

for kelime in sorted(sayac, key=sikligi, reverse=True)[:4]:
    print(f"{kelime:<8}{sayac[kelime]}")
[[/py]]
<p>Metin önce küçük harfe çevrilir, yoksa <code>Çok</code> ile <code>çok</code> ayrı sayılırdı. <code>strip(".,")</code> kelimenin uçlarındaki noktalamayı atar. <code>sorted</code> eşit değerlerde ilk sırayı koruduğu için iki kez geçen kelimeler metindeki sırasıyla yazılır.</p></div>
<h3>Gruplama</h3>
<p>Gruplamada anahtar grubun adı, değer ise o gruba girenlerin listesidir. Bir grupla ilk kez karşılaşıldığında boş bir liste oluşturulur, ardından öğe bu listeye eklenir.</p>
[[py]]
kayitlar = [("Zeynep", "A"), ("Deniz", "B"), ("Mert", "A"), ("Elif", "C")]
subeler = {}
for ad, sube in kayitlar:
    if sube not in subeler:
        subeler[sube] = []
    subeler[sube].append(ad)
for sube, adlar in subeler.items():
    print(sube, len(adlar), adlar)
[[/py]]
<p>Koşul ile eklemeyi <code>setdefault</code> metodu birleştirir. Bu metot anahtar varsa değerini verir; yoksa ikinci argümanı sözlüğe ekleyip onu verir. Döngünün gövdesi <code>subeler.setdefault(sube, []).append(ad)</code> satırına iner.</p>
<h3>İç içe sözlükler</h3>
<p>Bir kişi ya da ürün hakkında birden çok bilgi varsa değer olarak yine sözlük kullanılabilir. Dıştaki anahtar kaydı, içteki anahtar kayıttaki bilgiyi seçer.</p>
[[py]]
ogrenciler = {
    "2601": {"ad": "Zeynep", "notlar": [80, 90]},
    "2602": {"ad": "Deniz", "notlar": [55, 65]},
}
print(ogrenciler["2601"]["ad"])
ogrenciler["2602"]["notlar"].append(75)
for no, kisi in ogrenciler.items():
    ort = sum(kisi["notlar"]) / len(kisi["notlar"])
    print(no, kisi["ad"], ort)
[[/py]]
<p>Dıştaki anahtar olarak öğrenci numarası seçilmiştir. Ad anahtar olsaydı aynı adı taşıyan iki öğrenciden yalnız sonuncusu sözlükte kalırdı.</p>
'''),
('Anahtarla arama neden hızlıdır?', '''
<h3>Listede arama</h3>
<p>Bir değerin listede bulunup bulunmadığına bakan <code>in</code>, öğeleri baştan başlayarak tek tek karşılaştırır. Aranan değer sondaysa ya da listede yoksa bütün öğelere bakılmış olur. Liste on kat büyürse en kötü durumdaki iş de on kat artar. Sözlükte ise ortalama arama süresi çift sayısına bağlı değildir.</p>
<h3>Karma tablosu</h3>
<p>Bunu sağlayan yapıya <strong>karma tablosu</strong> (<span lang="en">hash table</span>) denir. Tablo, <strong>kova</strong> adı verilen numaralı yerlerden oluşur. <strong>Karma fonksiyonu</strong> anahtardan bir sayı üretir ve bu sayı anahtarın hangi kovaya konacağını belirler. Aramada aynı hesap yeniden yapılır; böylece doğrudan ilgili kovaya gidilir.</p>
<figure class="nt-fig">[[akis]]Anahtar / "kiraz" > Karma değeri / 545 > Kova / 545 % 8 = 1 > Değer / kovadaki çift[[/akis]]<figcaption>Şekil 8.1: Sekiz kovalı bir tabloda anahtarın yerinin bulunması.</figcaption></figure>
<p>Aşağıdaki basit karma fonksiyonu harflerin Unicode kodlarını toplar ve toplamı kova sayısına böldüğünde kalan sayıyı verir:</p>
[[py]]
def kova(anahtar):
    toplam = 0
    for harf in anahtar:
        toplam += ord(harf)
    return toplam % 8

for meyve in ["elma", "armut", "kiraz", "muz"]:
    print(meyve, kova(meyve))
[[/py]]
<p><code>armut</code> ile <code>kiraz</code> aynı kovaya düşer. Buna <strong>çakışma</strong> denir ve bütünüyle önlenemez, çünkü olası anahtar sayısı kova sayısından çok daha fazladır. Bu yüzden tabloda değerin yanında anahtar da saklanır ve aramada karşılaştırılır. Bir kovada ortalama birkaç çift bulunduğu sürece arama kısa kalır. Python'un tablosu çakışan çiftleri başka biçimde yerleştirir ve doldukça büyütülür, ama düşünce aynıdır.</p>
<h3>Karşılaştırma sayısı</h3>
<p>Farkı görmek için bin öğrenci numarası hem listeye hem de basit bir karma tablosuna konur ve son numara ikisinde de aranır:</p>
[[py]]
numaralar = list(range(2601000, 2602000))
aranan = 2601999

adim = 0
for no in numaralar:
    adim += 1
    if no == aranan:
        break
print("Listede:", adim, "karşılaştırma")

kovalar = [[] for i in range(1024)]
for no in numaralar:
    kovalar[no % 1024].append(no)
adim = 0
for no in kovalar[aranan % 1024]:
    adim += 1
    if no == aranan:
        break
print("Tabloda:", adim, "karşılaştırma")
[[/py]]
<p>Ardışık numaralar kovalara eşit dağıldığı için burada tek karşılaştırma yeter. Bütün anahtarlar aynı kovaya düşseydi arama yine liste kadar uzun sürerdi; iyi bir karma fonksiyonu anahtarları dağıtarak bu durumu çok seyrek kılar.</p>
<p>Listenin neden anahtar olamadığı da buradan anlaşılır. Anahtarın yeri içeriğinden hesaplanır. İçerik sonradan değişseydi hesap başka bir kovayı gösterir, çift yerinde durduğu hâlde bulunamazdı. Karma değeri hesaplanabilen nesnelere İngilizcede <span lang="en">hashable</span> denir; <code>unhashable type: 'list'</code> iletisi bununla ilgilidir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Hızlı aramanın değerler için de geçerli olduğunu sanmak. <code>61 in plaka.values()</code> bütün değerlere tek tek bakar. Plaka numarasından ilin adı sık sık aranıyorsa ters sözlük bir kez kurulur: <code>{no: il for il, no in plaka.items()}</code>.</p></div>
'''),
('Kümeler', '''
<h3>Küme oluşturma</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 8.2</span>
<p><strong>Küme</strong> (<span lang="en">set</span>), her değeri en çok bir kez tutan, sırasız bir veri yapısıdır. Python'daki tip adı <code>set</code>'tir.</p></div>
<p>Küme, süslü ayraç içine değerler yazılarak ya da <code>set()</code> fonksiyonuna bir liste, demet veya dizgi verilerek oluşturulur. Yinelenen değerler kendiliğinden bire iner:</p>
[[py]]
sayilar = [4, 7, 4, 1, 7, 7]
tekil = set(sayilar)
print(len(sayilar), len(tekil))
print(sorted(tekil))
print(sorted(set("kelebek")))
print(sorted({len(k) for k in ["ev", "su", "dağ"]}))
[[/py]]
<p>Son satırda süslü ayraç içine yazılan <strong>küme üreteci</strong> kullanılmıştır. Sözlük üretecinden farkı, iki nokta ile ayrılmış bir çift yerine tek bir ifade bulunmasıdır.</p>
<p>Kümenin yazdırılma sırasına güvenilmez; dizgilerden oluşan bir kümenin sırası programın her çalışmasında değişebilir. Düzenli bir çıktı için <code>sorted</code> kullanılır ve sonuç bir liste olur. Küme öğelerinin sırası bulunmadığı için <code>tekil[0]</code> gibi bir erişim de yoktur.</p>
<h3>Ekleme, çıkarma ve denetim</h3>
[[py]]
katilan = {"Zeynep", "Mert"}
katilan.add("Deniz")
katilan.add("Mert")
print(len(katilan))
katilan.discard("Elif")
katilan.remove("Mert")
print("Mert" in katilan, "Deniz" in katilan)
[[/py]]
<p>Kümede bulunan bir değer yeniden eklenirse hiçbir şey değişmez. <code>discard</code> olmayan öğede sessiz kalır, <code>remove</code> ise <code>KeyError</code> verir. Kümeler de karma tablosuyla çalışır. Bu nedenle <code>in</code> denetimi hızlıdır ve öğelerin sözlük anahtarlarıyla aynı koşulu sağlaması gerekir: bir küme liste ya da başka bir küme içeremez. Küme içinde küme gerekiyorsa değiştirilemeyen <code>frozenset</code> tipi kullanılır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Boş kümeyi <code>{}</code> ile oluşturmak. Bu yazım boş bir sözlük verir ve ardından gelen <code>add</code> çağrısı <code>AttributeError</code> ile sonuçlanır. Bu hata, değerin tipinde istenen metodun bulunmadığını bildirir; sözlüklerde <code>add</code> yoktur. Boş küme <code>set()</code> biçiminde yazılır.</p></div>
'''),
('Küme işlemleri ve yapı seçimi', '''
<h3>Birleşim, kesişim ve fark</h3>
<p>Matematikteki küme işlemlerinin her biri için bir işleç vardır. Birleşim, kesişim, fark ve simetrik fark yeni bir küme üretir, var olan kümeleri değiştirmez. Alt küme denetimi ise <code>True</code> ya da <code>False</code> verir.</p>
[[py]]
fizik = {"Zeynep", "Deniz", "Mert"}
kimya = {"Deniz", "Elif"}
print(sorted(fizik | kimya))
print(sorted(fizik & kimya))
print(sorted(fizik - kimya))
print(sorted(fizik ^ kimya))
print({"Deniz"} <= fizik)
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 8.1: Küme işlemleri.</caption>
<thead><tr><th scope="col">İşlem</th><th scope="col">İşleç</th><th scope="col">Sonuçta kalanlar</th></tr></thead><tbody>
<tr><th scope="row">Birleşim</th><td><code>a | b</code></td><td>En az birinde bulunanlar</td></tr>
<tr><th scope="row">Kesişim</th><td><code>a &amp; b</code></td><td>İkisinde de bulunanlar</td></tr>
<tr><th scope="row">Fark</th><td><code>a - b</code></td><td><code>a</code>'da olup <code>b</code>'de olmayanlar</td></tr>
<tr><th scope="row">Simetrik fark</th><td><code>a ^ b</code></td><td>Yalnız birinde bulunanlar</td></tr>
<tr><th scope="row">Alt küme</th><td><code>a &lt;= b</code></td><td><code>a</code>'nın bütün öğeleri <code>b</code>'deyse <code>True</code></td></tr>
</tbody></table></div>
<p>Birleşim, kesişim ve simetrik farkta kümelerin yeri değişse de sonuç aynıdır. Farkta ise sıra önemlidir: <code>fizik - kimya</code> yalnız fizik alanları, <code>kimya - fizik</code> yalnız kimya alanları verir.</p>
<h3>Hangi yapı ne zaman kullanılır?</h3>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 8.2: Dört temel veri yapısı.</caption>
<thead><tr><th scope="col">Yapı</th><th scope="col">Sıra</th><th scope="col">Değiştirilebilir mi?</th><th scope="col">Uygun olduğu durum</th></tr></thead><tbody>
<tr><th scope="row">Liste</th><td>Var</td><td>Evet</td><td>Sırası önemli olan, yinelenebilen değerler</td></tr>
<tr><th scope="row">Demet</th><td>Var</td><td>Hayır</td><td>Koordinat gibi sabit sayıda, birlikte anlamlı değerler</td></tr>
<tr><th scope="row">Sözlük</th><td>Eklenme sırası</td><td>Evet</td><td>Ad ya da numarayla aranan bilgi</td></tr>
<tr><th scope="row">Küme</th><td>Yok</td><td>Evet</td><td>Yinelenmeyen değerler, var mı denetimi, ortak öğeler</td></tr>
</tbody></table></div>
<p>Seçim yapılırken veriye en çok hangi yoldan ulaşılacağına bakılır. Sırayla geziliyorsa liste yeterlidir. Bir adla aranıyorsa sözlük, yalnız varlığı denetleniyorsa küme daha uygundur.</p>
'''),
('Uygulama: yoklama ve kantin', '''
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 8.2: Yoklama çizelgesi</span>
<p>Her haftanın katılanları bir kümede tutulur. Program bütün haftalara gelenleri, hiç gelmeyenleri ve her öğrencinin kaç hafta geldiğini bulur:</p>
[[py]]
sinif = {"Zeynep", "Deniz", "Mert", "Elif", "Kaan"}
haftalar = [
    {"Zeynep", "Deniz", "Mert"},
    {"Zeynep", "Elif", "Mert"},
    {"Zeynep", "Mert"},
]
hep = sinif.copy()
hic = sinif.copy()
katilim = {ad: 0 for ad in sorted(sinif)}
for gelen in haftalar:
    hep = hep & gelen
    hic = hic - gelen
    for ad in gelen:
        katilim[ad] += 1
print("Her hafta gelen:", sorted(hep))
print("Hiç gelmeyen:", sorted(hic))
print(katilim)
[[/py]]
<p><code>hep</code> bütün sınıfla başlar ve her hafta o gün gelenlerle kesiştirilir. Bir hafta gelmeyen kişi kümeden düşer ve bir daha giremez. <code>hic</code> kümesinden ise her hafta gelenler çıkarılır. Sayma işini sözlük yapar; bütün adlar baştan 0 ile eklendiği için <code>get</code> gerekmez.</p></div>
<p>Aşağıdaki program klavyeden ürün adlarını okur, boş satırda durur ve hesabı yazar. Fiyatlar bir sözlükte, siparişteki adetler ikinci bir sözlüktedir. Döngünün sonundaki <code>input</code> satırı bir sonraki ürünü okur; koşul da bu yeni değere göre denetlenir.</p>
[[py girdi="simit|ayran|çay|simit|"]]
fiyat = {"simit": 15, "çay": 20, "tost": 85}
siparis = {}
urun = input("Ürün: ")
while urun != "":
    if urun in fiyat:
        siparis[urun] = siparis.get(urun, 0) + 1
    else:
        print("Listede yok")
    urun = input("Ürün: ")

toplam = 0
for urun, adet in siparis.items():
    tutar = adet * fiyat[urun]
    toplam += tutar
    print(f"{urun:<6}{adet} x {fiyat[urun]} = {tutar}")
print("Toplam:", toplam, "TL")
[[/py]]
<p>Yeni bir ürün satışa çıktığında yalnız <code>fiyat</code> sözlüğüne bir çift eklenir. Aynı program <code>if</code> ve <code>elif</code> zinciriyle yazılsaydı her ürün için yeni bir dal gerekirdi.</p>
'''),
('Özet', '''
<ul>
<li>Sözlük, anahtar ve değer çiftlerini saklar. Olmayan bir anahtar köşeli ayraçla istenirse <code>KeyError</code> oluşur; <code>get</code> ise <code>None</code> ya da ikinci argümanı döndürür.</li>
<li>Atama, anahtar yoksa ekler, varsa değerini değiştirir. <code>del</code> ve <code>pop</code> siler.</li>
<li>Döngü anahtarları verir; <code>items()</code> anahtar ile değeri birlikte üretir. Çiftler eklenme sırasındadır.</li>
<li>Sayma <code>s[x] = s.get(x, 0) + 1</code> satırına dayanır. Gruplamada her anahtarın değeri bir listedir.</li>
<li>Sözlük ve küme karma tablosu kullanır; anahtarın yeri hesaplandığı için arama süresi ortalamada öğe sayısından bağımsızdır.</li>
<li>Küme yinelenenleri tutmaz ve sırasızdır. Birleşim, kesişim, fark ve simetrik fark birer işleçle yazılır.</li>
<li>Liste gibi değiştirilebilen tipler anahtar ya da küme öğesi olamaz.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\nd = {"a": 1, "b": 2}\nd["a"] = 5\nd["c"] = d["a"] + d["b"]\nprint(len(d), d["c"], 5 in d)\n[[/py]]',
 '<p>Çıktı <code>3 7 False</code> olur. İkinci satır yeni çift eklemez, <code>"a"</code> anahtarının değerini 5 yapar. <code>in</code> anahtarlara baktığı için 5 bulunmaz.</p>'),
('<p>Bir oylamada kullanılan oylar <code>["mavi", "yeşil", "mavi", "sarı", "mavi"]</code> listesindedir. En çok oy alan renk ve oy sayısı nasıl bulunur?</p>',
 '[[py]]\noylar = ["mavi", "yeşil", "mavi", "sarı", "mavi"]\nsayac = {}\nfor renk in oylar:\n    sayac[renk] = sayac.get(renk, 0) + 1\nkazanan = max(sayac, key=sayac.get)\nprint(kazanan, sayac[kazanan])\n[[/py]]<p><code>max</code> anahtarlar arasından seçim yapar; <code>key</code> her anahtar için karşılaştırılacak sayıyı verir.</p>'),
('<p>Bir dizgide yinelenen harf olup olmadığı, harfleri döngüyle tek tek incelemeden nasıl anlaşılır?</p>',
 '[[py]]\nfor kelime in ["masa", "kitap"]:\n    print(kelime, len(set(kelime)) < len(kelime))\n[[/py]]<p>Döngü yalnız iki kelimeyi denemek içindir. Küme yinelenen harfleri bire indirir. Kümenin uzunluğu dizgininkinden küçükse en az bir harf yinelenmiştir.</p>'),
('<p>Kayıtlı 50.000 e-posta adresi bir listededir ve gelen her yeni adresin kayıtlı olup olmadığına <code>in</code> ile bakılır. Program neden yavaşlar? Hangi değişiklik yeterlidir?</p>',
 '<p>Listede <code>in</code>, adres bulunana kadar baştan ilerler; adres kayıtlı değilse 50.000 karşılaştırma yapılır. Adresler bir kez kümeye çevrilir: <code>kayitli = set(adresler)</code>. Sonraki denetimler kümede yapıldığından süre adres sayısına bağlı olarak artmaz.</p>'),
('<p>Değerleri yinelenen bir sözlük, <code>{d: a for a, d in sozluk.items()}</code> ile ters çevrilirse ne olur?</p>',
 '<p>Değerler anahtar olur ve bir anahtar yalnız bir kez bulunabilir. Aynı değeri taşıyan çiftlerden sonuncusu kalır, ötekiler kaybolur. Hiçbiri kaybolmasın isteniyorsa gruplama kalıbı kullanılır; her değerin karşısına anahtarların listesi konur.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Data Structures”, <a href="https://docs.python.org/3/tutorial/datastructures.html">docs.python.org/3/tutorial/datastructures.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, “Built-in Types”, <a href="https://docs.python.org/3/library/stdtypes.html">docs.python.org/3/library/stdtypes.html</a>: <code>dict</code> ve <code>set</code> metotları.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

A, G, S, H, K, Y = 'Anahtar ve değer', 'Sözlükte gezinme', 'Sayma ve gruplama', 'Hızlı arama', 'Kümeler', 'Yapı seçimi'
SORULAR = [
dict(tur='mc', konu=A, ad='Olmayan Anahtar', soru='<p class="dsq-q"><code>d = {"x": 1}</code> atamasından sonra hangi ifade hata verir?</p>',
     sik=['<code>d["y"]</code>', '<code>d.get("y")</code>', '<code>"y" in d</code>', '<code>d.get("y", 0)</code>'], dogru=0,
     neden='Köşeli ayraçla istenen anahtar yoksa <code>KeyError</code> oluşur. <code>get</code> sırasıyla <code>None</code> ve 0, <code>in</code> ise <code>False</code> verir.'),
dict(tur='kod', konu=A, ad='Ekleme mi, Değiştirme mi?', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nstok = {"elma": 3, "muz": 5}\nstok["muz"] = 2\nstok["incir"] = 7\nstok["elma"] += 1\nprint(stok.pop("incir"))\nprint(stok)\n[[/py]]',
     cevap='<pre>7\n{\'elma\': 4, \'muz\': 2}</pre><ul><li><code>"muz"</code> zaten vardır, yalnız değeri değişir.</li><li><code>"incir"</code> eklenir, sonra <code>pop</code> ile silinir ve değeri olan 7 yazılır.</li></ul>'),
dict(tur='klasik', konu=A, ad='Neler Anahtar Olabilir?', soru='<p class="dsq-q">Koordinatlar anahtar yapılacaktır. <code>[3, 4]</code> yerine <code>(3, 4)</code> kullanılmasının nedeni nedir?</p>',
     cevap='<p>Sözlük, anahtarın yerini içeriğinden hesaplar. Liste sonradan değiştirilebildiği için bu hesap geçersizleşebilir; Python listeyi anahtar olarak kabul etmez ve <code>TypeError</code> verir.</p><p>Demet değiştirilemez. İçindeki sayılar da değiştirilemediğinden anahtar olarak kullanılabilir.</p>'),
dict(tur='mc', konu=G, ad='Döngü Ne Verir?', soru='<p class="dsq-q"><code>for x in {"a": 1, "b": 2}:</code> döngüsünde <code>x</code> sırayla hangi değerleri alır?</p>',
     sik=['<code>1</code> ve <code>2</code>', '<code>0</code> ve <code>1</code>', '<code>"a"</code> ve <code>"b"</code>', '<code>("a", 1)</code> ve <code>("b", 2)</code>'], dogru=2,
     neden='Sözlük doğrudan gezildiğinde anahtarlar gelir. Değerler için <code>values()</code>, çiftler için <code>items()</code> yazılır.'),
dict(tur='kod', konu=G, ad='Döngüde Silme', soru='<p class="dsq-q">Program, stokta kalmayan ürünleri sözlükten çıkarmalıdır. Neden hata verir? Nasıl düzeltilir?</p>[[py hata]]\nstok = {"kalem": 4, "silgi": 0, "defter": 7}\nfor urun in stok:\n    if stok[urun] == 0:\n        del stok[urun]\nprint(stok)\n[[/py]]',
     cevap='<p>Döngü sözlüğün üzerinde ilerlerken <code>del</code> bir çifti silmiş, sözlüğün boyu değişmiştir. Python bu durumda <code>RuntimeError</code> verir.</p><p>Döngü, anahtarların ayrı bir listesi üzerinde kurulur:</p><pre>for urun in list(stok):</pre><p>Çıktı <code>{\'kalem\': 4, \'defter\': 7}</code> olur.</p>'),
dict(tur='klasik', konu=S, ad='Zar Atışlarını Sayma', yan=True, soru='<p class="dsq-q">Zar atışlarının listesini alıp her sayının kaç kez geldiğini sözlük olarak döndüren <code>say</code> fonksiyonunu yazın. Bu sözlükle 1\'den 6\'ya kadar her sayının kaç kez geldiğini yazdırın; hiç gelmeyenler için 0 yazılsın.</p>',
     cevap='[[py]]\ndef say(atislar):\n    sayac = {}\n    for a in atislar:\n        sayac[a] = sayac.get(a, 0) + 1\n    return sayac\n\nsonuc = say([3, 6, 3, 1, 6, 3])\nfor yuz in range(1, 7):\n    print(yuz, sonuc.get(yuz, 0))\n[[/py]]<p>Hiç gelmeyen sayılar sözlükte yoktur. <code>get</code> onlar için 0 verir; köşeli ayraç <code>KeyError</code> oluştururdu.</p>'),
dict(tur='kod', konu=S, ad='Uzunluğa Göre Gruplama', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ng = {}\nfor k in "ev su dağ ay".split():\n    n = len(k)\n    g.setdefault(n, []).append(k)\nprint(g[2])\nprint(len(g))\n[[/py]]',
     cevap='<pre>[\'ev\', \'su\', \'ay\']\n2</pre><p>Anahtar kelimenin uzunluğudur. İki harfliler bir listede toplanır, <code>dağ</code> 3 anahtarının altındadır. Sözlükte iki anahtar olduğu için <code>len(g)</code> 2 verir.</p>'),
dict(tur='klasik', konu=S, ad='İllerin Ortalama Sıcaklığı', soru='<p class="dsq-q">Bir listede <code>(il, sıcaklık)</code> biçiminde ölçümler vardır ve bir ilin birden çok ölçümü olabilir. Her ilin ortalama sıcaklığını sözlük olarak döndüren <code>ortalamalar</code> fonksiyonu nasıl yazılır?</p>',
     cevap='[[py]]\ndef ortalamalar(olcumler):\n    gruplar = {}\n    for il, derece in olcumler:\n        gruplar.setdefault(il, []).append(derece)\n    return {il: sum(d) / len(d) for il, d in gruplar.items()}\n\nprint(ortalamalar([("Rize", 12), ("Van", 4), ("Rize", 16)]))\n[[/py]]<p>Ölçümler önce illere göre gruplanır. Sözlük üreteci daha sonra her listeyi ortalamasına çevirir.</p>'),
dict(tur='kod', konu=S, ad='İç İçe Sözlük', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nnotlar = {\n    "Ece": {"fizik": 70, "kimya": 90},\n    "Can": {"fizik": 50},\n}\nnotlar["Can"]["kimya"] = 60\nnotlar["Ece"]["fizik"] += 5\nprint(len(notlar), notlar["Ece"]["fizik"])\nprint(sum(notlar["Can"].values()))\n[[/py]]',
     cevap='<pre>2 75\n110</pre><ul><li>Dıştaki sözlükte iki kişi vardır; eklenen ders Can\'ın sözlüğüne girer, <code>len(notlar)</code> değişmez.</li><li>Can\'ın değerleri 50 ve 60\'tır, toplamları 110 eder.</li></ul>'),
dict(tur='mc', konu=H, ad='Arama Süresi', soru='<p class="dsq-q">Bir sözlükteki çift sayısı 1.000\'den 100.000\'e çıkarsa anahtarla arama süresi ortalamada nasıl değişir?</p>',
     sik=['Yaklaşık yüz katına çıkar', 'Çift sayısının karesiyle artar', 'Son eklenen anahtarlar için uzar', 'Hemen hemen aynı kalır'], dogru=3,
     neden='Anahtarın yeri karma değerinden hesaplanır, bütün çiftlere bakılmaz. Çift sayısıyla orantılı artan, listede aramadır.'),
dict(tur='klasik', konu=H, ad='Çakışma', soru='<p class="dsq-q">Karma tablosunda çakışma nedir? Çakışma olduğunda doğru değer nasıl bulunur?</p>',
     cevap='<p>İki farklı anahtarın tabloda aynı yeri göstermesidir. Örneğin harf kodlarının toplamına bakan bir karma fonksiyonu <code>"kasa"</code> ile <code>"saka"</code> için aynı sayıyı üretir.</p><p>Tabloda yalnız değer değil, anahtar da saklanır. Aramada karma değerinin gösterdiği yerdeki anahtarlar aranan anahtarla karşılaştırılır ve eşit olanın değeri alınır.</p>'),
dict(tur='mc', konu=K, ad='Küme Farkı', soru='<p class="dsq-q"><code>a = {1, 2, 3}</code> ve <code>b = {3, 4}</code> için <code>a - b</code> nedir?</p>',
     sik=['<code>{1, 2, 4}</code>', '<code>{1, 2}</code>', '<code>{4}</code>', '<code>{3}</code>'], dogru=1,
     neden='Fark, <code>a</code>\'da olup <code>b</code>\'de olmayanları verir. <code>{4}</code> ters yöndeki farktır; <code>{3}</code> kesişim, <code>{1, 2, 4}</code> simetrik farktır.'),
dict(tur='iz', konu=K, ad='Yinelenen Değerleri Bulma', soru='<p class="dsq-q">Her adımdan sonra <code>gorulen</code> ve <code>yinelenen</code> ne içerir?</p>',
     kod='[[iz]]\ngorulen = set()  #: Boş küme oluşturuldu.\nyinelenen = []\nfor s in [3, 5, 3]:  #: Sıradaki sayı alınır.\n    if s in gorulen:  #: Sayı daha önce görülmüş mü?\n        yinelenen.append(s)  #: Görülmüşse listeye eklenir.\n    gorulen.add(s)  #: Var olan değeri eklemek kümeyi değiştirmez.\nprint(yinelenen)  #: Yalnız 3 yinelenmiştir.\n[[/iz]]'),
dict(tur='kod', konu=K, ad='Boş Küme', soru='<p class="dsq-q">Program neden hata verir? Nasıl düzeltilir?</p>[[py hata]]\nharfler = {}\nfor h in "aba":\n    harfler.add(h)\n[[/py]]',
     cevap='<p><code>{}</code> boş küme değil, boş sözlüktür; sözlüğün <code>add</code> metodu yoktur. İlk satır şöyle yazılır:</p><pre>harfler = set()</pre><p>Bu düzeltmeyle küme <code>a</code> ve <code>b</code> harflerini içerir.</p>'),
dict(tur='klasik', konu=Y, ad='Yapı Seçimi', soru='<p class="dsq-q">Şu bilgiler için hangi yapı uygundur: bir şarkı listesinin çalma sırası, ülkelerin başkentleri, bir siteye bugün giren kullanıcılar, bir noktanın x ve y değeri?</p>',
     cevap='<ul><li>Çalma sırası: <strong>liste</strong>. Sıra önemlidir, aynı şarkı yinelenebilir.</li><li>Başkentler: <strong>sözlük</strong>. Ülke adı anahtar, başkent değerdir.</li><li>Bugün giren kullanıcılar: <strong>küme</strong>. Birkaç kez giren kişi bir kez sayılır.</li><li>Nokta: <strong>demet</strong>. Sabit sayıda iki değer birlikte anlam taşır.</li></ul>'),
]
