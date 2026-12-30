OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 7 sunumu: liste oluşturma ve değiştirme, aynı listeyi gösteren adlar, sıralama, liste üreteçleri, demetler ve açma.',
    'not': 'Python ile Programlama dersi Bölüm 7 ders notu: liste metotları, enumerate ve zip, kopyalama, sort ve sorted, liste üreteçleri, demetler, iç içe listeler.',
    'soru': 'Python ile Programlama dersi Bölüm 7 çalışma soruları: liste metotları, takma ad, sıralama, liste üreteçleri ve demetler üzerine cevaplı sorular.',
}
KONULAR = ['Liste oluşturma ve okuma', 'Listeyi değiştirme', 'Aynı listeyi gösteren adlar', 'Sıralama', 'Liste üreteçleri', 'Demetler', 'İç içe listeler']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Listeler</strong><p>Liste oluşturmak, öğelerine ulaşmak, öğe eklemek ve silmek.</p></div>
  <div class="ds-deck__card"><strong>Adlar ve kopyalar</strong><p>İki adın aynı listeyi gösterdiği durumu tanımak ve gerektiğinde kopya almak.</p></div>
  <div class="ds-deck__card"><strong>Sıralama ve üreteçler</strong><p><code>sort</code> ile <code>sorted</code> arasındaki farkı bilmek, liste üreteci yazmak.</p></div>
  <div class="ds-deck__card"><strong>Demetler</strong><p>Demet oluşturmak, değerleri adlara açmak ve liste ile demet arasında seçim yapmak.</p></div>
</div>'''),
('Liste oluşturma ve okuma', 'Liste Nedir?', '', '''
[[py]]
notlar = [70, 85, 60, 95]
print(len(notlar), notlar[0], notlar[-1])
print(notlar[1:3])
print(85 in notlar, sum(notlar) / len(notlar))
bos = []
print(bos, list("abc"), list(range(5)))
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Liste</strong>, birden çok değeri sırayla bir arada tutar. Değerlere <strong>öğe</strong> denir.</li>
  <li>Dizin, dilim ve <code>len</code> dizgilerdeki gibi çalışır. <code>in</code> eşit bir öğe arar, <code>sum</code> sayıları toplar.</li>
  <li>Öğeler farklı tipte olabilir; uygulamada çoğunlukla aynı tiptedir.</li>
  <li><code>list</code>, sırayla dolaşılabilen bir değerden liste oluşturur.</li>
</ul>'''),
('Liste oluşturma ve okuma', 'Liste Üzerinde Dolaşma', '', '''
[[py]]
iller = ["Ordu", "Giresun", "Trabzon"]
plakalar = [52, 28, 61]

for sira, il in enumerate(iller, start=1):
    print(sira, il)
for il, plaka in zip(iller, plakalar):
    print(il, plaka, end="; ")
[[/py]]
<ul style="margin-top:12px">
  <li>Yalnız öğeler gerekiyorsa <code>for il in iller:</code> yeterlidir.</li>
  <li><code>enumerate</code> her turda iki değer verir: sıra numarası ve öğe. <code>start</code> yazılmazsa sayma 0'dan başlar.</li>
  <li><code>zip</code> aynı sıradaki öğeleri eşleştirir ve kısa olan liste bitince durur.</li>
</ul>'''),
('Listeyi değiştirme', 'Öğe Ekleme, Silme ve Değiştirme', '', '''
<table class="ds-deck__table">
  <thead><tr><th>İşlem</th><th>Etkisi</th><th><code>a = [5, 3, 8]</code> iken sonuç</th></tr></thead>
  <tbody>
    <tr><td><code>a[1] = 9</code></td><td>1 dizinindeki öğeyi değiştirir</td><td><code>[5, 9, 8]</code></td></tr>
    <tr><td><code>a.append(4)</code></td><td>Sona bir öğe ekler</td><td><code>[5, 3, 8, 4]</code></td></tr>
    <tr><td><code>a.insert(1, 7)</code></td><td>1 dizinine öğe yerleştirir</td><td><code>[5, 7, 3, 8]</code></td></tr>
    <tr><td><code>a.extend([1, 2])</code></td><td>Başka bir listenin öğelerini sona ekler</td><td><code>[5, 3, 8, 1, 2]</code></td></tr>
    <tr><td><code>a.pop()</code></td><td>Son öğeyi çıkarır ve döndürür</td><td><code>[5, 3]</code>, dönen değer 8</td></tr>
    <tr><td><code>a.remove(3)</code></td><td>Değeri 3 olan ilk öğeyi siler</td><td><code>[5, 8]</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Liste <strong>değiştirilebilir</strong>. Dizgi metotları yeni bir dizgi döndürür; <code>append</code>, <code>insert</code> ve <code>remove</code> ise listenin kendisini değiştirir ve <code>None</code> döndürür.</div>'''),
('Listeyi değiştirme', 'Boş Listeyle Başlayıp Doldurma', 'Adım adım', '''
[[iz]]
notlar = [45, 70, 80]  #: İncelenecek liste.
gecen = []  #: Sonuç listesi boş başlar.
for n in notlar:  #: Döngü öğeleri sırayla alır.
    if n >= 50:  #: Koşul denetlenir.
        gecen.append(n)  #: Not, sonuç listesinin sonuna eklenir.
print(gecen)  #: Süzülmüş liste yazılır.
[[/iz]]'''),
('Aynı listeyi gösteren adlar', 'Atama Kopya Oluşturmaz', 'Adım adım', '''
[[iz]]
a = [1, 2, 3]  #: Bir liste oluşur, <code>a</code> onu gösterir.
b = a  #: Yeni liste oluşmaz; <code>b</code> aynı listeyi gösterir.
c = a[:]  #: Dilim yeni bir liste oluşturur.
b.append(4)  #: Ortak liste değişti; <code>a</code> da değişmiş görünür.
a[0] = 9  #: Değişiklik <code>b</code> adından da görülür, <code>c</code> etkilenmez.
print(a == b, a == c)  #: Liste içerikleri karşılaştırılır.
print(a is b, a is c)  #: <code>is</code>, iki adın aynı listeyi gösterip göstermediğini sorar.
[[/iz]]'''),
('Aynı listeyi gösteren adlar', 'Kopya Alma', '', '''
<div class="py-cols">
<div><h3>Aynı liste</h3>[[py]]
asil = ["un", "süt"]
diger = asil
diger.append("tuz")
print(asil)
print(diger)
[[/py]]</div>
<div><h3>Ayrı liste</h3>[[py]]
asil = ["un", "süt"]
diger = asil.copy()
diger.append("tuz")
print(asil)
print(diger)
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li><code>asil.copy()</code>, <code>asil[:]</code> ve <code>list(asil)</code> aynı işi görür.</li>
  <li>Sayı ve dizgilerde bu sorun yaşanmaz, çünkü değiştirilemezler.</li>
  <li>Kopya <strong>yüzeyseldir</strong>: öğeler de liste ise içteki listeler ortak kalır.</li>
</ul>'''),
('Aynı listeyi gösteren adlar', 'Listeler ve Fonksiyonlar', '', '''
[[py]]
def zam_yap(fiyatlar):              # verilen listeyi değiştirir
    for i in range(len(fiyatlar)):
        fiyatlar[i] += 5

def zamli(fiyatlar):                # yeni liste döndürür
    yeni = fiyatlar.copy()
    zam_yap(yeni)
    return yeni
liste = [10, 20]
print(zamli(liste), liste)
zam_yap(liste)
print(liste)
[[/py]]
<ul style="margin-top:10px">
  <li>Listeyi argüman olarak vermek kopya oluşturmaz; parametre aynı listeyi gösterir.</li>
  <li>Bu nedenle fonksiyon, çağıranın listesini değiştirebilir.</li>
</ul>'''),
('Sıralama', 'sort ve sorted', '', '''
[[py]]
notlar = [70, 45, 90]
sirali = sorted(notlar)
print(sirali, notlar)
notlar.sort(reverse=True)
print(notlar)
print(notlar.sort())
[[/py]]
<ul style="margin-top:12px">
  <li><code>sorted(liste)</code> yeni ve sıralı bir liste döndürür, özgün liste aynı kalır.</li>
  <li><code>liste.sort()</code> listenin kendisini sıralar ve <code>None</code> döndürür.</li>
  <li><code>reverse=True</code> büyükten küçüğe sıralar.</li>
  <li><code>notlar = notlar.sort()</code> yazılırsa liste kaybolur, <code>notlar</code> <code>None</code> olur.</li>
</ul>'''),
('Sıralama', 'Sıralama Ölçütü ve Özet İşlemler', '', '''
[[py]]
kelimeler = ["portakal", "elma", "nar", "ayva"]
print(sorted(kelimeler, key=len))

olcum = [18.5, 21.0, 16.5]
print(min(olcum), max(olcum), sum(olcum))
print(olcum.index(21.0), olcum.count(16.5))
[[/py]]
<ul style="margin-top:12px">
  <li><code>key</code> ile verilen fonksiyon her öğeye uygulanır, sıralama dönen değerlere göre yapılır.</li>
  <li>Ölçütü eşit olan öğeler ilk sıralarını korur: <code>elma</code>, <code>ayva</code>'dan öncedir.</li>
  <li><code>min</code>, <code>max</code> ve <code>sum</code> listenin tamamı üzerinde çalışır.</li>
  <li><code>index</code> öğenin dizinini verir; öğe yoksa <code>ValueError</code> oluşur.</li>
</ul>'''),
('Liste üreteçleri', 'Liste Üreteci', '', '''
<div class="py-cols">
<div><h3>Döngüyle</h3>[[py]]
kareler = []
for n in range(6):
    kareler.append(n * n)
print(kareler)
[[/py]]</div>
<div><h3>Üreteçle</h3>[[py]]
kareler = [n * n for n in range(6)]
print(kareler)
[[/py]]</div>
</div>
<div style="margin-top:12px">[[py]]
notlar = [45, 70, 80]
print([n for n in notlar if n >= 50])
print([s.upper() for s in "su ve tuz".split() if len(s) > 2])
[[/py]]</div>
<ul style="margin-top:12px">
  <li>Yazılışı: <code>[ifade for ad in dizi if koşul]</code>. Koşul isteğe bağlıdır.</li>
  <li>Dönüştürme ve süzme için uygundur; birkaç adımlı işlerde döngü daha okunaklıdır.</li>
</ul>'''),
('Demetler', 'Demet: Değiştirilemeyen Sıra', '', '''
[[py hata]]
konum = (40.9, 38.4)
print(konum[0], len(konum), konum + (5,))
print(type((5)), type((5,)))
konum[0] = 41
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Demet</strong> (<span lang="en">tuple</span>), öğeleri sonradan değiştirilemeyen bir sıradır.</li>
  <li>Dizin, dilim, <code>len</code> ve <code>in</code> listelerdeki gibidir; <code>append</code> yoktur.</li>
  <li>Demeti oluşturan virgüldür. Tek öğeli demet <code>(5,)</code> biçiminde yazılır.</li>
</ul>'''),
('Demetler', 'Açma', '', '''
[[py]]
ad, yas, sehir = ("Elif", 20, "Rize")
print(ad, sehir)
a, b = 3, 8
a, b = b, a                      # değer değiş tokuşu
print(a, b)
ilk, *kalan = [10, 20, 30, 40]
print(ilk, kalan)
for urun, fiyat in [("simit", 15), ("çay", 20)]:
    print(urun, fiyat, end="; ")
[[/py]]
<ul style="margin-top:12px">
  <li>Sıradaki değerlerin adlara dağıtılmasına <strong>açma</strong> (<span lang="en">unpacking</span>) denir.</li>
  <li>Yıldızlı ad, geriye kalan öğeleri liste olarak alır.</li>
</ul>'''),
('Demetler', 'Liste mi, Demet mi?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Özellik</th><th>Liste</th><th>Demet</th></tr></thead>
  <tbody>
    <tr><td><strong>Yazılışı</strong></td><td><code>[1, 2, 3]</code></td><td><code>(1, 2, 3)</code></td></tr>
    <tr><td><strong>Değiştirme</strong></td><td>Öğe eklenir, silinir, değiştirilir</td><td>Değiştirilemez</td></tr>
    <tr><td><strong>Olağan kullanım</strong></td><td>Aynı türden, sayısı değişebilen öğeler: notlar, adlar</td><td>Bir bütünün farklı parçaları: ad, yaş ve şehir</td></tr>
    <tr><td><strong>Sık görüldüğü yer</strong></td><td>Döngüyle doldurulan sonuçlar</td><td>Fonksiyondan dönen değerler, sözlük anahtarları (Bölüm 8)</td></tr>
  </tbody>
</table>
<div style="margin-top:14px">[[py]]
print(list((1, 2)), tuple([1, 2]), (1, 5) < (2, 0))
[[/py]]</div>
<p style="margin-top:10px">İki tip birbirine çevrilebilir. Listeler ve demetler ilk farklı öğelerine göre karşılaştırılır.</p>'''),
('İç içe listeler', 'Listelerden Oluşan Tablo', '', '''
[[py]]
tablo = [[70, 80, 90],
         [50, 65, 40]]
print(tablo[1], tablo[1][2])
print([sum(satir) for satir in tablo])
print([satir[0] for satir in tablo])      # ilk sütun
hatali = [[0] * 2] * 3
hatali[0][0] = 7
print(hatali)
[[/py]]
<ul style="margin-top:10px">
  <li><code>tablo[satır][sütun]</code> ile tek bir öğeye ulaşılır.</li>
  <li><code>* 3</code> satırı kopyalamaz, aynı satırı üç kez koyar. Ayrı satırlar için üreteç kullanılır: <code>[ [0] * 2 for _ in range(3) ]</code></li>
</ul>'''),
('İç içe listeler', 'Bölümün Uygulaması: Başarı Sırası', '', '''
[[py]]
def ortalama(kayit):
    ad, vize, final = kayit
    return (vize * 40 + final * 60) / 100

sinif = [("Deniz", 40, 70), ("Elif", 85, 90), ("Kerem", 60, 35)]
sirali = sorted(sinif, key=ortalama, reverse=True)
for sira, kayit in enumerate(sirali, start=1):
    print(f"{sira}. {kayit[0]:<8}{ortalama(kayit):>5.1f}")
gecen = [k[0] for k in sinif if ortalama(k) >= 50]
print("Geçenler:", ", ".join(gecen))
[[/py]]
<p style="margin-top:10px">Her öğrenci bir demet, sınıf bir listedir. Sıralama ölçütü olarak ortalamayı hesaplayan fonksiyonun kendisi verilmiştir.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Liste değiştirilebilir, demet değiştirilemez; ikisi de sıralıdır ve dizinlenir.</li>
  <li><code>append</code>, <code>insert</code>, <code>pop</code> ve <code>remove</code> listenin kendisini değiştirir.</li>
  <li><code>b = a</code> kopya oluşturmaz. Kopya için <code>copy</code> ya da <code>[:]</code> kullanılır.</li>
  <li><code>sorted</code> yeni liste döndürür, <code>sort</code> listeyi yerinde sıralar.</li>
  <li>Liste üreteci dönüştürme ve süzmeyi tek satırda yazar.</li>
  <li>Açma, sıradaki değerleri bir adımda adlara dağıtır.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, "Data Structures", docs.python.org/3/tutorial/datastructures.html.</li>
  <li>Python Software Foundation, <em>Sorting Techniques</em>, docs.python.org/3/howto/sorting.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Şimdiye kadar her değişken tek bir değer tuttu. Elli öğrencinin notu ya da bir ayın sıcaklıkları için elli ayrı değişken kullanmak uygun değildir. Bu bölümde birden çok değeri sırayla bir arada tutan listeler ve demetler ele alınır. Öğe ekleme, silme ve sıralama işlemlerinden sonra iki adın aynı listeyi göstermesinin sonuçları örneklerle incelenir. Ardından liste üreteçleri, demetler ve değerleri adlara açma işlemi anlatılır.'
CIKTILAR = [
    ('Listeler', 'Liste oluşturmak, öğelerine dizin ve dilimle ulaşmak, öğe eklemek ve silmek.'),
    ('Dolaşma', '<code>enumerate</code> ile sıra numarasına, <code>zip</code> ile iki listenin eş öğelerine ulaşmak.'),
    ('Adlar ve kopyalar', 'İki adın aynı listeyi gösterdiği durumu tanımak ve gerektiğinde kopya almak.'),
    ('Sıralama ve üreteçler', '<code>sort</code> ile <code>sorted</code> arasındaki farkı açıklamak, ölçüte göre sıralamak, liste üreteci yazmak.'),
    ('Demetler', 'Demetin listeden farkını bilmek ve değerleri açma ile adlara dağıtmak.'),
]
NOT = [
('Liste oluşturma ve okuma', '''
<h3>Listenin öğeleri</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 7.1</span>
<p><strong>Liste</strong> (<span lang="en">list</span>), değerleri sırayla bir arada tutan ve sonradan değiştirilebilen bir tiptir. İçindeki değerlere <strong>öğe</strong> denir.</p></div>
<p>Liste köşeli ayraçla yazılır, öğeler virgülle ayrılır. Dizinleme ve dilimleme dizgilerdeki gibidir: ilk öğenin dizini 0'dır, eksi dizinler sondan sayar, dilimin son sınırı dilime girmez.</p>
[[py]]
notlar = [70, 85, 60, 95]
print(len(notlar))
print(notlar[0], notlar[-1])
print(notlar[1:3])
print(85 in notlar, 100 in notlar)
[[/py]]
<p>Bir dizinle tek bir öğe, bir dilimle yeni bir liste elde edilir. Bu yüzden <code>notlar[1:2]</code> bir sayı değil, tek öğeli bir listedir. Olmayan bir dizin <code>IndexError</code> verir.</p>
<p><code>in</code> işleci listede biraz farklı çalışır. Dizgide metnin herhangi bir parçasını arar; listede ise verilen değere eşit bir öğe bulunup bulunmadığına bakar. Bu nedenle <code>"elma" in "elmas"</code> doğru, <code>"elma" in ["elmas"]</code> yanlıştır.</p>
<p>Dilimin ilk sınırı yazılmazsa listenin başından, son sınırı yazılmazsa listenin sonuna kadar alınır. Üçüncü sayı adımdır; <code>-1</code> adımı öğeleri tersten verir. Dizinden farklı olarak dilimde sınırın listeyi aşması hata değildir, var olan öğeler alınır:</p>
[[py]]
notlar = [70, 85, 60, 95]
print(notlar[:2], notlar[-2:])
print(notlar[::2], notlar[::-1])
print(notlar[2:10])
print(notlar)
[[/py]]
<p>Dilimler yeni birer liste olduğu için <code>notlar</code> sonunda aynı kalmıştır.</p>
<p>Boş liste <code>[]</code> ile gösterilir. <code>list</code> fonksiyonu, sırayla dolaşılabilen başka bir değerden liste oluşturur:</p>
[[py]]
print(list("abc"))
print(list(range(5)))
print([1, 2] + [3], [0] * 4)
[[/py]]
<p><code>+</code> iki listeyi uç uca ekleyip yeni bir liste oluşturur, <code>*</code> öğeleri yineler. Bir listede farklı tipte öğeler bulunabilir, ancak uygulamada öğeler çoğunlukla aynı türdendir; böylece hepsine aynı işlem uygulanabilir.</p>
<h3>Öğeler üzerinde dolaşma</h3>
<p><code>for</code> döngüsü öğeleri sırayla verir. Öğeyle birlikte sıra numarası da gerekiyorsa <code>enumerate</code> kullanılır. İki listenin aynı sıradaki öğeleri <code>zip</code> ile birlikte alınır. İkisi de her turda iki değer verdiği için <code>for</code> sözcüğünden sonra virgülle ayrılmış iki ad yazılır; bu yazım, demetlerin anlatıldığı kesimde açıklanır.</p>
[[py]]
iller = ["Ordu", "Giresun", "Trabzon"]
plakalar = [52, 28, 61]

for il in iller:
    print(il, end=" ")
print()
for sira, il in enumerate(iller, start=1):
    print(sira, il)
for il, plaka in zip(iller, plakalar):
    print(il, "->", plaka)
[[/py]]
<p><code>start</code> yazılmazsa numaralar 0'dan başlar. <code>zip</code>, listelerin uzunlukları farklıysa kısa olan bittiğinde durur ve uzun olanın kalan öğeleri işlenmez. Dizinle dolaşmak da olanaklıdır (<code>for i in range(len(iller))</code>), ancak bu yazım çoğunlukla yalnız öğelerin değiştirileceği durumlarda gereklidir.</p>
'''),
('Listeyi değiştirme', '''
<p>Dizgilerin tersine listeler <strong>değiştirilebilir</strong> (<span lang="en">mutable</span>). Bir dizine atama yapılabilir, öğe eklenebilir ve silinebilir.</p>
[[py]]
sepet = ["ekmek", "süt"]
sepet.append("peynir")
sepet.insert(0, "su")
print(sepet)
sepet[1] = "simit"
son = sepet.pop()
sepet.remove("su")
print(sepet, "çıkarılan:", son)
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 7.1: Listeyi değiştiren işlemler. Her satırda <code>a = [5, 3, 8]</code> ile başlanır.</caption>
<thead><tr><th scope="col">İşlem</th><th scope="col">Etkisi</th><th scope="col">Sonraki değer</th></tr></thead><tbody>
<tr><th scope="row"><code>a[1] = 9</code></th><td>1 dizinindeki öğeyi değiştirir</td><td><code>[5, 9, 8]</code></td></tr>
<tr><th scope="row"><code>a.append(4)</code></th><td>Sona bir öğe ekler</td><td><code>[5, 3, 8, 4]</code></td></tr>
<tr><th scope="row"><code>a.insert(1, 7)</code></th><td>1 dizinine öğe yerleştirir, sonrakileri kaydırır</td><td><code>[5, 7, 3, 8]</code></td></tr>
<tr><th scope="row"><code>a.extend([1, 2])</code></th><td>Verilen listenin öğelerini sona ekler</td><td><code>[5, 3, 8, 1, 2]</code></td></tr>
<tr><th scope="row"><code>a.pop()</code></th><td>Son öğeyi çıkarır ve döndürür</td><td><code>[5, 3]</code></td></tr>
<tr><th scope="row"><code>a.pop(0)</code></th><td>0 dizinindeki öğeyi çıkarır ve döndürür</td><td><code>[3, 8]</code></td></tr>
<tr><th scope="row"><code>a.remove(3)</code></th><td>Değeri 3 olan ilk öğeyi siler; yoksa <code>ValueError</code></td><td><code>[5, 8]</code></td></tr>
<tr><th scope="row"><code>del a[0]</code></th><td>0 dizinindeki öğeyi siler</td><td><code>[3, 8]</code></td></tr>
<tr><th scope="row"><code>a.clear()</code></th><td>Bütün öğeleri siler</td><td><code>[]</code></td></tr>
</tbody></table></div>
<p><code>append</code> ile <code>extend</code> karıştırılabilir. <code>append</code> aldığı değeri tek öğe olarak ekler; bu değer bir liste ise listenin içinde liste oluşur:</p>
[[py]]
a = [1, 2]
a.append([3, 4])
b = [1, 2]
b.extend([3, 4])
print(a, len(a))
print(b, len(b))
[[/py]]
<p>Listelerle en sık kullanılan kalıp, boş bir listeyle başlayıp uygun öğeleri döngü içinde eklemektir:</p>
[[py]]
notlar = [45, 70, 80, 30, 55]
gecen = []
for n in notlar:
    if n >= 50:
        gecen.append(n)
print(gecen, len(gecen), "kişi")
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Üzerinde dolaşılan listeden öğe silmek. Silme işleminden sonra kalan öğeler bir sıra öne kayar ve döngü birini atlar. Aşağıda bütün çift sayıların silinmesi beklenirken 6 kalmıştır:</p>
[[py]]
sayilar = [4, 6, 7, 8]
for s in sayilar:
    if s % 2 == 0:
        sayilar.remove(s)
print(sayilar)
[[/py]]
<p>Kalması istenen öğelerden yeni bir liste oluşturmak bu sorunu ortadan kaldırır.</p></div>
'''),
('Aynı listeyi gösteren adlar', '''
<h3>Atama kopya oluşturmaz</h3>
<p><code>b = a</code> ataması yeni bir liste oluşturmaz. İki ad da aynı listeyi gösterir ve birinden yapılan değişiklik ötekinden de görülür. Böyle ikinci bir ada <strong>takma ad</strong> (<span lang="en">alias</span>) denir.</p>
[[py]]
a = [1, 2, 3]
b = a
b.append(4)
print(a)
print(b)
print(a is b)
[[/py]]
<p>Python'un bellekte tuttuğu her değere <strong>nesne</strong> (<span lang="en">object</span>) denir; bir liste de bir nesnedir. Nesneler Bölüm 11'de ayrıntılı olarak ele alınır. <code>is</code> işleci, iki adın aynı nesneyi gösterip göstermediğini sorar. <code>==</code> ise içerikleri karşılaştırır. Aynı öğeleri taşıyan iki ayrı liste için <code>==</code> doğru, <code>is</code> yanlış sonuç verir.</p>
<p>Bu davranış sayılarda ve dizgilerde fark edilmez, çünkü onlar değiştirilemez. <code>b = b + 1</code> gibi bir atama nesneyi değiştirmez, <code>b</code> adını yeni bir değere bağlar. Listede de <code>b = b + [4]</code> yazılırsa yeni bir liste oluşur ve <code>a</code> aynı kalır. <code>b += [4]</code> yazımı ise var olan listeyi yerinde değiştirir; eklenen öğe <code>a</code> adından da görülür.</p>
<h3>Kopya alma</h3>
<p>Listenin ayrı bir kopyası <code>copy</code> metoduyla, <code>a[:]</code> dilimiyle ya da <code>list(a)</code> çağrısıyla alınır:</p>
[[py]]
a = [1, 2, 3]
c = a.copy()
c.append(4)
print(a, c)
print(a is c, a[:] == a)
[[/py]]
<p>Bu kopyalar <strong>yüzeyseldir</strong>. Dıştaki liste yenidir, ancak öğeler ortaktır. Öğelerden biri liste ise, içindeki değişiklik iki yerden de görülür. İç içe listelerin tamamen ayrı bir kopyası için standart kütüphanedeki <code>copy.deepcopy</code> fonksiyonu kullanılır. Bunun için programın başına <code>import copy</code> yazılır; <code>import</code> Bölüm 10'un konusudur.</p>
[[py]]
a = [[1, 2], [3, 4]]
c = a.copy()
c.append([5, 6])
c[0][0] = 99
print(a)
print(c)
[[/py]]
<h3>Fonksiyona liste verme</h3>
<p>Argüman olarak verilen liste kopyalanmaz; parametre, çağıranın listesini gösterir. Fonksiyon bu listeyi değiştirirse değişiklik çağrıdan sonra da kalır:</p>
[[py]]
def zam_yap(fiyatlar):
    for i in range(len(fiyatlar)):
        fiyatlar[i] += 5

def zamli(fiyatlar):
    sonuc = []
    for f in fiyatlar:
        sonuc.append(f + 5)
    return sonuc

liste = [10, 20]
print(zamli(liste), liste)
zam_yap(liste)
print(liste)
[[/py]]
<p><code>zam_yap</code> içinde öğelere dizinle atama yapılır. Döngü <code>for f in fiyatlar</code> biçiminde kurulup gövdede <code>f += 5</code> yazılsaydı liste değişmezdi, çünkü bu atama yalnız <code>f</code> adını yeni bir sayıya bağlar.</p>
<p>İki fonksiyon türü de kullanılır. Listeyi değiştiren fonksiyonun bunu adında ya da belge dizgisinde belirtmesi beklenir. Hem değiştirip hem döndürmek ise karışıklığa yol açar.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Varsayılan değer olarak boş liste yazmak. Varsayılan değer, tanım okunurken bir kez oluşturulur ve bütün çağrılar aynı listeyi kullanır:</p>
[[py]]
def ekle(x, liste=[]):
    liste.append(x)
    return liste

print(ekle(1))
print(ekle(2))
[[/py]]
<p>İkinci çağrıda <code>[2]</code> beklenirken eski öğe de görülür. Bunun yerine varsayılan değer <code>None</code> yapılır ve yeni liste gövdede oluşturulur:</p>
[[py]]
def ekle(x, liste=None):
    if liste is None:
        liste = []
    liste.append(x)
    return liste

print(ekle(1))
print(ekle(2))
[[/py]]</div>
'''),
('Sıralama ve özet işlemler', '''
<h3>sort ve sorted</h3>
<p>Listeyi sıralamanın iki yolu vardır. <code>sorted</code> fonksiyonu sıralı yeni bir liste döndürür. <code>sort</code> metodu listenin kendisini sıralar ve <code>None</code> döndürür.</p>
[[py]]
notlar = [70, 45, 90]
print(sorted(notlar), notlar)
notlar.sort()
print(notlar)
notlar.sort(reverse=True)
print(notlar)
[[/py]]
<p>İlk satırda <code>notlar</code> değişmemiştir. Özgün sıra daha sonra gerekecekse <code>sorted</code> seçilir. <code>notlar = notlar.sort()</code> yazımı listeyi yitirir, çünkü ada <code>None</code> atanır.</p>
<p>Sıralanan öğelerin birbiriyle karşılaştırılabilir olması gerekir. Sayı ile dizginin bir arada bulunduğu <code>[3, "a"]</code> listesinin sıralanması <code>TypeError</code> verir. Türkçe kelimelerin alfabe sırasına konması için Bölüm 6'daki <code>anahtar</code> fonksiyonu kullanılır.</p>
<h3>Ölçüte göre sıralama</h3>
<p><code>key</code> argümanına bir fonksiyon verilir. Fonksiyon her öğe için bir kez çağrılır ve öğeler, dönen değerlere göre sıralanır:</p>
[[py]]
def son_harf(kelime):
    return kelime[-1]

kelimeler = ["portakal", "elma", "nar", "ayva"]
print(sorted(kelimeler, key=len))
print(sorted(kelimeler, key=son_harf))
[[/py]]
<p>Fonksiyonun adı parantezsiz yazılır; burada çağrı yapılmaz, fonksiyonun kendisi verilir. Ölçüt değeri eşit olan öğeler listedeki sıralarını korur. <code>elma</code> ile <code>ayva</code> her iki çıktıda da bu yüzden ilk listedeki sırayla görünür. <code>son_harf</code> gibi tek ifadelik bir ölçüt, Bölüm 5'teki <code>lambda</code> ile çağrının içinde de yazılabilir: <code>sorted(kelimeler, key=lambda k: k[-1])</code>.</p>
<h3>Özet işlemler</h3>
<p>Sayı listelerinde en küçük, en büyük ve toplam değerler hazır fonksiyonlarla bulunur:</p>
[[py]]
olcum = [18.5, 21.0, 16.5, 21.0]
print(min(olcum), max(olcum), sum(olcum) / len(olcum))
print(olcum.index(21.0), olcum.count(21.0))
print("En sıcak gün:", olcum.index(max(olcum)) + 1)
[[/py]]
<p><code>index</code> değerin ilk bulunduğu dizini verir. Dizinler 0'dan başladığı için gün numarasına 1 eklenmiştir. Boş listede <code>max</code> ve <code>min</code> hata verir, ortalama hesabı da sıfıra bölmeye dönüşür; listenin boş olabileceği programlarda önce bu durum denetlenir. Boş liste koşulda yanlış sayıldığından <code>if olcum:</code> yazmak yeterlidir.</p>
'''),
('Liste üreteçleri', '''
<p>Bir listeden yeni bir liste üretmek o kadar sık gerekir ki Python'da bunun için kısa bir yazım vardır: <strong>liste üreteci</strong> (<span lang="en">list comprehension</span>). Köşeli ayraç içine önce yeni öğenin nasıl hesaplanacağı, ardından döngü yazılır.</p>
[[py]]
kareler = []
for n in range(6):
    kareler.append(n * n)

ayni = [n * n for n in range(6)]
print(kareler)
print(ayni == kareler)
[[/py]]
<p>Sona eklenen <code>if</code>, hangi öğelerin alınacağını belirler. Süzme ve dönüştürme aynı üreteçte yapılabilir:</p>
[[py]]
notlar = [45, 70, 80, 30, 55]
print([n for n in notlar if n >= 50])
print([n + 5 for n in notlar])
print([k.upper() for k in "su ve tuz".split() if len(k) > 2])

metin = "12, 7, 30"
sayilar = [int(p) for p in metin.split(",")]
print(sum(sayilar))
[[/py]]
<p>Son örnek, tek satırda yazılmış sayıların okunmasında sık kullanılır. <code>int</code> baştaki boşlukları önemsemediği için <code>" 7"</code> sorunsuz çevrilir.</p>
<p>Üreteç, sonucu liste olan kısa işler içindir. Gövdede birkaç adım varsa, ekrana yazma ya da iç içe koşul gerekiyorsa sıradan döngü daha kolay okunur. Yalnız <code>print</code> çağırmak için üreteç yazmak da uygun değildir, çünkü kullanılmayan bir <code>None</code> listesi oluşur.</p>
'''),
('Demetler ve açma', '''
<h3>Demet</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 7.2</span>
<p><strong>Demet</strong> (<span lang="en">tuple</span>), değerleri sırayla bir arada tutan ve oluşturulduktan sonra değiştirilemeyen bir tiptir.</p></div>
<p>Demet parantezle yazılır, ancak onu oluşturan virgüldür; çoğu yerde parantez olmadan da yazılabilir. Okuma işlemleri listelerdeki gibidir:</p>
[[py hata]]
konum = (40.9, 38.4)
print(konum[0], len(konum), 38.4 in konum)
print(type((5)), type((5,)))
konum[0] = 41
[[/py]]
<p><code>(5)</code> parantez içine alınmış bir tam sayıdır. Tek öğeli demet için sondaki virgül gereklidir. Son satırdaki atama, demet değiştirilemediği için hata verir.</p>
<h3>Açma</h3>
<p>Eşittir işaretinin soluna virgülle ayrılmış adlar yazıldığında sağdaki sıranın öğeleri bu adlara dağıtılır. Bu işleme <strong>açma</strong> (<span lang="en">unpacking</span>) denir ve listelerle de çalışır.</p>
[[py]]
ad, yas, sehir = ("Elif", 20, "Rize")
print(ad, yas, sehir)

a, b = 3, 8
a, b = b, a
print(a, b)

ilk, *kalan = [10, 20, 30, 40]
print(ilk, kalan)
[[/py]]
<p>Değer değiş tokuşunda önce sağ taraftaki demet oluşturulur, sonra adlara dağıtılır; bu yüzden geçici bir değişkene gerek kalmaz. Yıldızlı ad, ötekilere dağıtımdan artan öğeleri liste olarak alır. Yıldızlı ad yoksa soldaki adların sayısı sağdaki öğelerin sayısına eşit olmalıdır, aksi durumda <code>ValueError</code> oluşur. Birden çok değer döndüren fonksiyonlar ile <code>enumerate</code> ve <code>zip</code> kullanan döngüler de açmadan yararlanır.</p>
<h3>Hangisi seçilir?</h3>
<p>Liste, aynı türden ve sayısı değişebilen öğeler için uygundur: bir sınıfın notları, bir klasördeki dosya adları. Demet ise bir bütünün belirli sayıdaki parçalarını tutar: bir noktanın iki koordinatı ya da bir öğrencinin adı, vizesi ve finali. Demetin değiştirilememesi, değerlerin yanlışlıkla bozulmasını önler. Bölüm 8'de görüleceği gibi sözlük anahtarı olarak liste kullanılamaz, öğeleri değiştirilemeyen tipten olan bir demet kullanılabilir.</p>
<p>Listeler ve demetler karşılaştırılırken ilk farklı öğe sonucu belirler. Bu nedenle demetlerden oluşan bir liste, <code>key</code> verilmeden sıralandığında önce ilk öğeye, eşitlikte ikinci öğeye bakılır:</p>
[[py]]
tarihler = [(2026, 12), (2025, 3), (2026, 1)]
print(sorted(tarihler))
print((1, 5) < (2, 0), tuple([1, 2]), list((3, 4)))
[[/py]]
'''),
('İç içe listeler ve uygulama', '''
<h3>Tablolar</h3>
<p>Listenin öğeleri de liste olabilir. Satırları birer liste olan bir liste, tablo gibi kullanılır. İlk dizin satırı, ikinci dizin sütunu seçer:</p>
[[py]]
tablo = [[70, 80, 90],
         [50, 65, 40]]
print(tablo[1], tablo[1][2])
for satir in tablo:
    for deger in satir:
        print(f"{deger:>4}", end="")
    print("  toplam", sum(satir))
print([satir[0] for satir in tablo])
[[/py]]
<p>Satır almak kolaydır, çünkü her satır hazır bir listedir. Sütun için her satırın aynı dizinindeki öğe toplanır; son satırdaki üreteç bunu yapar.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Boş tabloyu yıldız işleciyle oluşturmak. Yıldız içteki listeyi kopyalamaz, aynı listeyi üç kez koyar; bir satırdaki değişiklik bu yüzden hepsinde görülür:</p>
[[py]]
hatali = [[0] * 2] * 3
hatali[0][0] = 7
print(hatali)

dogru = [[0] * 2 for _ in range(3)]
dogru[0][0] = 7
print(dogru)
[[/py]]
<p>Üreteç, her satır için <code>[0] * 2</code> ifadesini yeniden hesaplar ve ayrı bir liste oluşturur. <code>_</code> adı, değeri kullanılmayan döngü değişkenleri için yaygın bir seçimdir.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 7.1: Sınıf başarı sırası</span>
<p>Her öğrencinin adı, vizesi ve finali bir demette, bütün sınıf bir listede tutulur. Program ağırlıklı ortalamaya göre sıralama yapar, geçenleri ve sınıf ortalamasını yazar:</p>
[[py]]
def ortalama(kayit):
    """(ad, vize, final) demetinden ağırlıklı ortalama hesaplar."""
    ad, vize, final = kayit
    return (vize * 40 + final * 60) / 100

sinif = [("Deniz", 40, 70), ("Elif", 85, 90),
         ("Kerem", 60, 35), ("Zeynep", 75, 60)]

sirali = sorted(sinif, key=ortalama, reverse=True)
for sira, kayit in enumerate(sirali, start=1):
    print(f"{sira}. {kayit[0]:<8}{ortalama(kayit):>6.1f}")

gecen = [k[0] for k in sinif if ortalama(k) >= 50]
print("Geçenler:", ", ".join(gecen))
hepsi = [ortalama(k) for k in sinif]
print(f"Sınıf ortalaması: {sum(hepsi) / len(hepsi):.2f}")
[[/py]]
<p>Aynı <code>ortalama</code> fonksiyonu hem yazdırmada hem sıralama ölçütünde hem de süzmede kullanılmıştır. <code>gecen</code> listesi sınıf listesinin sırasını izler, çünkü <code>sorted</code> özgün listeyi değiştirmemiştir.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 7.2: Hareketli ortalama</span>
<p>Günlük sıcaklıklardaki dalgalanmayı azaltmak için her üç günlük dilimin ortalaması alınır:</p>
[[py]]
def hareketli(degerler, pencere=3):
    sonuc = []
    for i in range(len(degerler) - pencere + 1):
        dilim = degerler[i:i + pencere]
        sonuc.append(sum(dilim) / pencere)
    return sonuc

print(hareketli([12, 15, 9, 18, 21, 15]))
[[/py]]
<p>Altı değerden üç uzunluğunda dört dilim çıkar; <code>range</code> sınırı bu sayıyı verir.</p></div>
'''),
('Özet', '''
<ul>
<li>Liste değiştirilebilir, demet değiştirilemez. Dizin, dilim, <code>len</code> ve <code>in</code> ikisinde de aynıdır.</li>
<li><code>append</code> tek öğe, <code>extend</code> bir listenin öğelerini ekler. <code>pop</code> dizine, <code>remove</code> değere göre siler.</li>
<li><code>enumerate</code> sıra numarası, <code>zip</code> eş öğeleri verir.</li>
<li><code>b = a</code> ikinci bir ad oluşturur, liste tektir. Ayrı bir liste için kopya alınır; kopya yüzeyseldir.</li>
<li><code>sorted</code> yeni liste döndürür, <code>sort</code> listeyi yerinde sıralayıp <code>None</code> döndürür. <code>key</code> sıralama ölçütünü belirler.</li>
<li>Liste üreteci <code>[ifade for ad in dizi if koşul]</code> biçimindedir.</li>
<li>Açma, sıradaki değerleri tek atamayla adlara dağıtır.</li>
</ul>
'''),
]
DENE = [
('<p>Programın çıktısı nedir?</p>[[py yalniz]]\na = [3, 1, 2]\nb = a\nc = sorted(a)\nb.append(0)\nprint(a, c)\n[[/py]]',
 '<p>Çıktı <code>[3, 1, 2, 0] [1, 2, 3]</code> olur. <code>b</code> ile <code>a</code> aynı listeyi gösterir, ekleme ikisinden de görülür. <code>sorted</code> ayrı bir liste oluşturduğu için <code>c</code> etkilenmez.</p>'),
('<p>Bir listedeki tekrar eden değerleri, ilk görülme sırasını koruyarak bir kez içeren yeni liste nasıl oluşturulur?</p>',
 '[[py]]\ndef tekrarsiz(liste):\n    sonuc = []\n    for x in liste:\n        if x not in sonuc:\n            sonuc.append(x)\n    return sonuc\n\nprint(tekrarsiz([3, 5, 3, 8, 5, 1]))\n[[/py]]'),
('<p>1 ile 50 arasındaki sayılardan 3\'e bölünen, ancak 2\'ye bölünmeyenler tek bir üreteçle nasıl elde edilir?</p>',
 '[[py]]\nprint([n for n in range(1, 51) if n % 3 == 0 and n % 2 != 0])\n[[/py]]'),
('<p>Program neden <code>None</code> yazar?</p>[[py]]\nadlar = ["Kerem", "Ali"]\nadlar = adlar.sort()\nprint(adlar)\n[[/py]]',
 '<p><code>sort</code> listeyi yerinde sıralar ve <code>None</code> döndürür; bu değer <code>adlar</code> adına atanınca listeye ulaşılamaz. Yalnız <code>adlar.sort()</code> ya da <code>adlar = sorted(adlar)</code> yazılmalıdır.</p>'),
('<p>Ürün adı ve fiyatından oluşan demetlerin listesi, fiyata göre pahalıdan ucuza nasıl sıralanır?</p>',
 '[[py]]\ndef fiyat(urun):\n    return urun[1]\n\nurunler = [("kalem", 25), ("defter", 60), ("silgi", 12)]\nfor ad, f in sorted(urunler, key=fiyat, reverse=True):\n    print(ad, f)\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, "Data Structures", <a href="https://docs.python.org/3/tutorial/datastructures.html">docs.python.org/3/tutorial/datastructures.html</a>.',
    'Python Software Foundation, <em>Sorting Techniques</em>, <a href="https://docs.python.org/3/howto/sorting.html">docs.python.org/3/howto/sorting.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

O, D, A, S, U, T, I = 'Liste oluşturma ve okuma', 'Listeyi değiştirme', 'Aynı listeyi gösteren adlar', 'Sıralama', 'Liste üreteçleri', 'Demetler', 'İç içe listeler'
SORULAR = [
dict(tur='kod', konu=O, ad='enumerate ve zip', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\na = ["x", "y", "z"]\nb = [10, 20]\nfor i, h in enumerate(a):\n    print(i, h, end=" ")\nprint()\nfor h, s in zip(a, b):\n    print(h, s, end=" ")\n[[/py]]',
     cevap='<pre>0 x 1 y 2 z\nx 10 y 20</pre><ul><li><code>enumerate</code> saymaya 0\'dan başlar.</li><li><code>zip</code>, kısa olan <code>b</code> bitince durur; <code>z</code> işlenmez.</li></ul>'),
dict(tur='mc', konu=D, ad='append ve extend', soru='<p class="dsq-q"><code>a = [1, 2]</code> ve <code>a.append([3, 4])</code> satırlarından sonra <code>len(a)</code> kaçtır?</p>',
     sik=['2', '4', '3', '<code>TypeError</code> oluşur'], dogru=2,
     neden='<code>append</code> aldığı değeri tek öğe olarak ekler; üçüncü öğe <code>[3, 4]</code> listesidir. <code>extend</code> kullanılsaydı uzunluk 4 olurdu.'),
dict(tur='kod', konu=D, ad='Kaybolan Sepet', soru='<p class="dsq-q">Sepet neden <code>None</code> olmuştur? Program nasıl düzeltilir?</p>[[py hata]]\nsepet = ["un"]\nsepet = sepet.append("şeker")\nsepet.append("yağ")\n[[/py]]',
     cevap='<p><code>append</code> listenin kendisini değiştirir ve <code>None</code> döndürür. İkinci satırda bu değer <code>sepet</code> adına atanınca listeye ulaşılamaz; hata bir sonraki satırda ortaya çıkar. Atama yapılmadan yalnız <code>sepet.append("şeker")</code> yazılmalıdır.</p>'),
dict(tur='iz', konu=D, ad='Listenin Değişimi', soru='<p class="dsq-q">Her işlemden sonra <code>a</code> listesinin değeri nedir?</p>',
     kod='[[iz]]\na = [4, 7]  #: İki öğeli liste.\na.append(1)  #: Sona eklendi.\na.insert(1, 9)  #: 1 dizinine yerleşti, sonrakiler kaydı.\nx = a.pop(0)  #: İlk öğe çıktı ve <code>x</code> adına atandı.\na.sort()  #: Liste yerinde sıralandı.\na[-1] = x  #: Son öğe değiştirildi.\nprint(a)  #: Listenin son durumu yazıldı.\n[[/iz]]'),
dict(tur='kod', konu=A, ad='Ortak Liste', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ndef ekle(liste):\n    liste.append(0)\n    liste = [9]\n    return liste\n\na = [1, 2]\nb = ekle(a)\nprint(a, b)\n[[/py]]',
     cevap='<pre>[1, 2, 0] [9]</pre><ul><li><code>append</code>, çağıranın listesini değiştirir.</li><li><code>liste = [9]</code> ataması yalnız yerel adı yeni bir listeye bağlar; <code>a</code> bundan etkilenmez.</li></ul>'),
dict(tur='mc', konu=A, ad='Kopya Alma', soru='<p class="dsq-q"><code>a = [1, 2, 3]</code> iken hangi atama ayrı bir liste <strong>oluşturmaz</strong>?</p>',
     sik=['<code>b = a</code>', '<code>b = a[:]</code>', '<code>b = list(a)</code>', '<code>b = a + []</code>'], dogru=0,
     neden='İlk atama aynı listeye ikinci bir ad verir. Dilim, <code>list</code> ve <code>+</code> yeni bir liste oluşturur.'),
dict(tur='klasik', konu=A, ad='Varsayılan Boş Liste', yan=True, soru='<p class="dsq-q">İkinci çağrının sonucunda neden 5 de bulunur? Fonksiyon nasıl düzeltilir?</p>[[py]]\ndef kaydet(x, kutu=[]):\n    kutu.append(x)\n    return kutu\n\nkaydet(5)\nprint(kaydet(6))\n[[/py]]',
     cevap='<p>Varsayılan liste tanım okunurken bir kez oluşturulur; argüman verilmeyen bütün çağrılar aynı listeye ekler.</p><pre>def kaydet(x, kutu=None):\n    if kutu is None:\n        kutu = []\n    kutu.append(x)\n    return kutu</pre>'),
dict(tur='mc', konu=S, ad='sort Metodunun Sonucu', soru='<p class="dsq-q"><code>a = [2, 3, 1]</code> için <code>print(a.sort())</code> ne yazar?</p>',
     sik=['<code>[1, 2, 3]</code>', '<code>None</code>', '<code>[2, 3, 1]</code>', '<code>[3, 2, 1]</code>'], dogru=1,
     neden='<code>sort</code> listeyi yerinde sıralar, değer döndürmez. Sıralı liste isteniyorsa <code>print(sorted(a))</code> yazılır.'),
dict(tur='kod', konu=S, ad='Eşit Puanların Sırası', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ndef puan(kayit):\n    return kayit[1]\n\ns = [("Can", 70), ("Ece", 60), ("Ali", 70)]\nprint([k[0] for k in sorted(s)])\nprint([k[0] for k in sorted(s, key=puan)])\n[[/py]]',
     cevap='<pre>[\'Ali\', \'Can\', \'Ece\']\n[\'Ece\', \'Can\', \'Ali\']</pre><ul><li><code>key</code> verilmezse demetler önce ilk öğelerine, yani adlara göre karşılaştırılır.</li><li>İkinci satırda yalnız puana bakılır. Can ile Ali\'nin puanı eşittir; listedeki sıraları korunur.</li></ul>'),
dict(tur='kod', konu=U, ad='Koşullu Üreteç', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ns = [3, -1, 4, -5, 2]\nprint([x for x in s if x > 0])\nprint([x * x for x in s if x < 0])\nprint(sum([1 for x in s if x > 2]))\n[[/py]]',
     cevap='<pre>[3, 4, 2]\n[1, 25]\n2</pre><ul><li>Koşul, özgün öğeye uygulanır; ifade yalnız seçilen öğeler için hesaplanır.</li><li>Son satır 2\'den büyük öğeleri sayar: her biri için listeye 1 konur ve toplanır.</li></ul>'),
dict(tur='klasik', konu=U, ad='Ortalamanın Üstündekiler', yan=True, soru='<p class="dsq-q">Bir sayı listesi alıp ortalamadan büyük olan öğeleri yeni bir liste olarak döndüren fonksiyonu yazın. Boş liste için boş liste dönmelidir.</p>',
     cevap='[[py]]\ndef ustundekiler(sayilar):\n    if not sayilar:\n        return []\n    ort = sum(sayilar) / len(sayilar)\n    return [x for x in sayilar if x > ort]\n\nprint(ustundekiler([12, 30, 18, 24]))\nprint(ustundekiler([]))\n[[/py]]<p>Ortalama üreteçten önce bir kez hesaplanır. Boş listede bölme yapılmaması için bu durum başta ele alınır.</p>'),
dict(tur='mc', konu=T, ad='Tek Öğeli Demet', soru='<p class="dsq-q">Hangisi tek öğeli bir demettir?</p>',
     sik=['<code>(7)</code>', '<code>[7]</code>', '<code>tuple(7)</code>', '<code>(7,)</code>'], dogru=3,
     neden='Demeti oluşturan virgüldür. <code>(7)</code> bir tam sayıdır; <code>tuple(7)</code> ise 7 üzerinde dolaşılamadığı için <code>TypeError</code> verir.'),
dict(tur='klasik', konu=T, ad='Değiş Tokuş', soru='<p class="dsq-q"><code>a = b</code> ve <code>b = a</code> satırları art arda yazılınca neden değerler yer değiştirmez? <code>a, b = b, a</code> neden çalışır?</p>',
     cevap='<p>İlk atamadan sonra <code>a</code> değişkeninin eski değeri kaybolur; ikinci atama, <code>b</code> adına yine kendi değerini verir.</p><p><code>a, b = b, a</code> yazımında önce sağ taraf hesaplanır ve iki değer bir demette toplanır. Dağıtım bundan sonra yapıldığı için eski değerlerin ikisi de korunmuş olur.</p>'),
dict(tur='klasik', konu=I, ad='Sütun Toplamları', yan=True, soru='<p class="dsq-q">Satırları eşit uzunlukta olan bir tablonun sütun toplamlarını liste olarak döndüren fonksiyon nasıl yazılır?</p>[[py yalniz]]\ntablo = [[1, 2, 3],\n         [4, 5, 6]]\n# beklenen: [5, 7, 9]\n[[/py]]',
     cevap='[[py]]\ndef sutunlar(tablo):\n    sonuc = []\n    for j in range(len(tablo[0])):\n        s = [satir[j] for satir in tablo]\n        sonuc.append(sum(s))\n    return sonuc\n\nprint(sutunlar([[1, 2, 3], [4, 5, 6]]))\n[[/py]]<p>Dıştaki döngü sütun dizinleri üzerinde ilerler.</p>'),
]
