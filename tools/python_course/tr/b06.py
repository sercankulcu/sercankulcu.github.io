OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 6 sunumu: dizgilerde dizin ve dilim, değiştirilemezlik, metotlar, f-dizgisiyle biçimleme, Unicode ve Türkçe harfler.',
    'not': 'Python ile Programlama dersi Bölüm 6 ders notu: dizinleme, dilimleme, dizgi metotları, f-dizgileri, Unicode, UTF-8 ve Türkçe i, ı, İ harfleriyle çalışma.',
    'soru': 'Python ile Programlama dersi Bölüm 6 çalışma soruları: dizin, dilim, dizgi metotları, biçimleme, Unicode ve Türkçe harfler üzerine cevaplı sorular.',
}
KONULAR = ['Dizin ve dilim', 'Değiştirilemezlik', 'Metotlar', 'Biçimleme', 'Unicode', 'Türkçe harfler']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Dizin ve dilim</strong><p>Bir dizginin karakterlerine ve parçalarına ulaşmak, dizginin değiştirilemediğini bilmek.</p></div>
  <div class="ds-deck__card"><strong>Metotlar</strong><p>Metni temizlemek, aramak, bölmek ve birleştirmek için hazır metotları kullanmak.</p></div>
  <div class="ds-deck__card"><strong>Biçimleme</strong><p>f-dizgileriyle hizalı ve okunaklı çıktı hazırlamak.</p></div>
  <div class="ds-deck__card"><strong>Unicode ve Türkçe</strong><p>Karakterlerin nasıl saklandığını açıklamak, Türkçe harflerle doğru işlem yapmak.</p></div>
</div>'''),
('Dizin ve dilim', 'Dizgi ve Dizinler', '', '''
<table class="ds-deck__table">
  <tbody>
    <tr><th>Karakter</th><td><code>P</code></td><td><code>y</code></td><td><code>t</code></td><td><code>h</code></td><td><code>o</code></td><td><code>n</code></td></tr>
    <tr><th>Dizin</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>
    <tr><th>Sondan dizin</th><td>−6</td><td>−5</td><td>−4</td><td>−3</td><td>−2</td><td>−1</td></tr>
  </tbody>
</table>
<div style="margin-top:12px">[[py]]
s = "Python"
print(len(s), s[0], s[3], s[-1])
[[/py]]</div>
<ul style="margin-top:12px">
  <li><strong>Dizgi</strong>, sıralı karakterlerden oluşur. Her karakterin bir <strong>dizini</strong> vardır ve sayma 0'dan başlar.</li>
  <li><code>len</code> karakter sayısını verir; son dizin <code>len(s) - 1</code>'dir.</li>
  <li>Eksi dizinler sondan sayar.</li>
  <li>Olmayan bir dizin <code>IndexError</code> hatasına yol açar: <code>s[6]</code></li>
</ul>'''),
('Dizin ve dilim', 'Dilimleme', '', '''
[[py]]
s = "Programlama"
print(s[0:7])       # 0, 1, ..., 6
print(s[:3], s[7:])
print(s[-4:])
print(s[::2])       # birer atlayarak
print(s[::-1])      # tersten
[[/py]]
<ul style="margin-top:12px">
  <li><code>s[baş:son]</code> baş dizininden başlar, son dizinindeki karakteri <strong>almaz</strong>.</li>
  <li>Yazılmayan baş dizgi başını, yazılmayan son dizgi sonunu gösterir.</li>
  <li>Üçüncü değer adımdır; eksi adım tersten ilerler.</li>
  <li>Dilim sınırı dizgiyi aşarsa hata oluşmaz, var olan kısım alınır.</li>
</ul>'''),
('Değiştirilemezlik', 'Dizgiler Değiştirilemez', '', '''
[[py hata]]
s = "kasa"
yeni = "m" + s[1:]
print(yeni, s)
s[0] = "m"
[[/py]]
<ul style="margin-top:12px">
  <li>Oluşturulan bir dizginin karakterleri sonradan değiştirilemez (<span lang="en">immutable</span>).</li>
  <li>Farklı bir metin gerekiyorsa eski dizginin parçalarından <strong>yeni</strong> bir dizgi oluşturulur.</li>
  <li>Dizgi metotları da böyle çalışır: özgün dizgi aynı kalır, sonuç yeni bir dizgi olarak döner.</li>
</ul>'''),
('Değiştirilemezlik', 'Dizgi Üzerinde Dolaşma', 'Adım adım', '''
[[iz]]
kelime = "kasa"  #: Ters çevrilecek kelime.
ters = ""  #: Boş dizgiyle başlanır.
for harf in kelime:  #: Döngü karakterleri soldan sağa alır.
    ters = harf + ters  #: Yeni harf öne eklenir ve yeni bir dizgi oluşur.
print(ters)  #: Harfler ters sırada birikmiştir.
print(ters == kelime)  #: Kelime tersten aynı okunmaz.
[[/iz]]'''),
('Metotlar', 'Sık Kullanılan Metotlar', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Metot</th><th>Ne döndürür?</th><th>Örnek</th></tr></thead>
  <tbody>
    <tr><td><code>upper()</code>, <code>lower()</code></td><td>Büyük ya da küçük harfli biçim</td><td><code>"Ada".upper()</code> → <code>"ADA"</code></td></tr>
    <tr><td><code>strip()</code></td><td>Baştaki ve sondaki boşluklar atılmış biçim</td><td><code>" su ".strip()</code> → <code>"su"</code></td></tr>
    <tr><td><code>replace(a, b)</code></td><td><code>a</code> yerine <code>b</code> konmuş biçim</td><td><code>"3,5".replace(",", ".")</code> → <code>"3.5"</code></td></tr>
    <tr><td><code>find(a)</code></td><td>İlk bulunduğu dizin, yoksa −1</td><td><code>"kalem".find("l")</code> → <code>2</code></td></tr>
    <tr><td><code>count(a)</code></td><td>Kaç kez geçtiği</td><td><code>"kasa".count("a")</code> → <code>2</code></td></tr>
    <tr><td><code>startswith(a)</code></td><td>Bu metinle başlıyorsa <code>True</code></td><td><code>"ders.py".startswith("ders")</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout"><strong>Metot</strong>, bir değere ait fonksiyondur ve <code>değer.metot(argümanlar)</code> biçiminde çağrılır.</div>'''),
('Metotlar', 'Metni Temizleme', '', '''
[[py]]
giris = "  Zeynep KAYA "
temiz = giris.strip()
print("[" + giris + "]", "[" + temiz + "]")
giris.lower()                        # sonuç kullanılmadı
print(giris)
print(giris.strip().lower().replace(" ", "."))
[[/py]]
<ul style="margin-top:12px">
  <li>Metotlar art arda yazılabilir; her biri bir öncekinin sonucu üzerinde çalışır.</li>
  <li><code>giris.lower()</code> tek başına bir şey değiştirmez. Sonuç bir ada atanmalıdır: <code>giris = giris.lower()</code></li>
  <li>Kullanıcıdan alınan metin, karşılaştırılmadan önce çoğunlukla <code>strip</code> ile temizlenir.</li>
</ul>'''),
('Metotlar', 'Arama ve Denetleme', '', '''
[[py]]
eposta = "deniz@ornek.edu.tr"
yer = eposta.find("@")
print(eposta[:yer], eposta[yer + 1:])
print("edu" in eposta, eposta.endswith(".com"))
print("2026".isdigit(), "20.5".isdigit(), "Ordu".isalpha())
[[/py]]
<ul style="margin-top:12px">
  <li>Yalnız var olup olmadığı soruluyorsa <code>in</code>, yeri gerekiyorsa <code>find</code> kullanılır.</li>
  <li><code>find</code> bulamayınca −1 döndürür. −1 koşulda doğru sayıldığı için <code>if s.find("x"):</code> yazmak yanlıştır.</li>
  <li><code>isdigit</code> bütün karakterler rakamsa <code>True</code> verir; nokta ve eksi işareti rakam değildir.</li>
</ul>'''),
('Metotlar', 'Bölme ve Birleştirme', '', '''
[[py]]
satir = "Giresun;28;Karadeniz"
il, plaka, bolge = satir.split(";")
print(il, "|", plaka, "|", bolge)

for kelime in "kısa  bir   cümle".split():
    print(kelime, end="/")
print()
print("-".join(["2026", "12", "29"]))
[[/py]]
<ul style="margin-top:12px">
  <li><code>split(ayraç)</code> dizgiyi parçalara böler ve parçaları bir <strong>liste</strong> olarak verir. Listeler Bölüm 7'de ele alınır.</li>
  <li>Ayraç yazılmazsa boşluklardan bölünür, art arda gelen boşluklar tek sayılır.</li>
  <li><code>ayraç.join(parçalar)</code> parçaları araya ayraç koyarak birleştirir.</li>
</ul>'''),
('Biçimleme', 'f-Dizgisinde Genişlik ve Hizalama', '', '''
[[py]]
print(f"{'Ürün':<10}{'Adet':>5}{'Tutar':>10}")
print(f"{'Simit':<10}{4:>5}{60:>10.2f}")
print(f"{'Çay':<10}{12:>5}{240.5:>10.2f}")
print(f"{' SON ':*^25}")
[[/py]]
<ul style="margin-top:12px">
  <li>Süslü ayraç içinde iki noktadan sonra <strong>biçim</strong> yazılır: <code>{değer:biçim}</code></li>
  <li>Sayı en az genişliği, <code>&lt;</code> sola, <code>&gt;</code> sağa, <code>^</code> ortaya hizalamayı belirtir.</li>
  <li>Hizalama işaretinden önceki karakter boşluğu doldurur: <code>*^25</code></li>
  <li>Hizalama işareti yazılmazsa metinler sola, sayılar sağa hizalanır.</li>
</ul>'''),
('Biçimleme', 'Sayı Biçimleri', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Biçim</th><th>Anlamı</th><th>Örnek</th><th>Sonuç</th></tr></thead>
  <tbody>
    <tr><td><code>.2f</code></td><td>Virgülden sonra iki basamak</td><td><code>f"{3.14159:.2f}"</code></td><td><code>3.14</code></td></tr>
    <tr><td><code>,</code></td><td>Binlik ayracı</td><td><code>f"{1250000:,}"</code></td><td><code>1,250,000</code></td></tr>
    <tr><td><code>.1%</code></td><td>100 ile çarpıp yüzde yazma</td><td><code>f"{0.256:.1%}"</code></td><td><code>25.6%</code></td></tr>
    <tr><td><code>03d</code></td><td>Üç basamağa sıfırla tamamlama</td><td><code>f"{7:03d}"</code></td><td><code>007</code></td></tr>
    <tr><td><code>b</code></td><td>İkili taban</td><td><code>f"{10:b}"</code></td><td><code>1010</code></td></tr>
  </tbody>
</table>
<div style="margin-top:14px">[[py]]
hiz, sure = 82.5, 3
print(f"{hiz * sure = }")
[[/py]]</div>
<p style="margin-top:10px">Ayraç içindeki ifadenin sonuna <code>=</code> konduğunda ifadenin kendisi de yazılır; bu, ara değerleri denetlerken kullanışlıdır.</p>'''),
('Unicode', 'Her Karakterin Bir Numarası Vardır', '', '''
[[py]]
for k in "Aaç€":
    print(k, ord(k), end="   ")
print()
print(chr(66), chr(351), "\\u015f")
print("Zeynep" < "ali", "çam" < "dut")
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Unicode</strong>, dünyadaki yazı sistemlerinin karakterlerine birer numara (kod noktası) verir.</li>
  <li><code>ord</code> karakterin numarasını, <code>chr</code> numaranın karakterini verir.</li>
  <li>Dizgiler bu numaralara göre karşılaştırılır. A–Z harflerinin numaraları a–z harflerininkinden küçük olduğu için <code>"Zeynep" &lt; "ali"</code> doğrudur.</li>
  <li><code>ç</code> harfinin numarası (231) <code>z</code>'den (122) büyüktür; alfabe sırası bozulur.</li>
</ul>'''),
('Unicode', 'UTF-8: Karakterden Bayta', '', '''
[[py]]
for metin in ("cam", "çam", "5 €"):
    baytlar = metin.encode("utf-8")
    print(metin, len(metin), len(baytlar), baytlar)
[[/py]]
<ul style="margin-top:12px">
  <li>Dosyada ve ağda karakterler <strong>bayt</strong> (0–255 arası sayı) olarak bulunur. Numaraların bayta çevrilme kuralına <strong>kodlama</strong> denir.</li>
  <li>En yaygın kodlama <strong>UTF-8</strong>'dir ve bir karakter için 1 ile 4 arasında bayt kullanır.</li>
  <li>İngilizce harfler 1, Türkçeye özgü harfler 2, <code>€</code> 3 bayttır.</li>
  <li>Dosya yanlış kodlamayla okunursa <code>çam</code> yerine <code>Ã§am</code> gibi bozuk metinler görülür.</li>
</ul>'''),
('Türkçe harfler', 'i, ı, İ ve I Harfleri', '', '''
[[py]]
print("istanbul".upper(), "ISPARTA".lower())
print("İzmir".lower() == "izmir", len("İ".lower()))
def buyuk(metin):
    return metin.replace("i", "İ").upper()

def kucuk(metin):
    return metin.replace("İ", "i").replace("I", "ı").lower()

print(buyuk("istanbul"), kucuk("ISPARTA"), kucuk("İzmir"))
[[/py]]
<ul style="margin-top:10px">
  <li><code>upper</code> ve <code>lower</code> dile bakmaz: <code>i</code> ile <code>I</code> harflerini birbirinin karşılığı sayar.</li>
  <li><code>"İ".lower()</code> iki karakter verir: <code>i</code> ve ayrı bir nokta işareti.</li>
  <li>Bu harfler önce <code>replace</code> ile değiştirilir, gerisi hazır metoda bırakılır.</li>
</ul>'''),
('Türkçe harfler', 'Türkçe Alfabeye Göre Sıralama', '', '''
[[py]]
ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"
def anahtar(kelime):
    sonuc = ""
    for harf in kelime:
        sonuc += chr(100 + ALFABE.find(harf))
    return sonuc

iller = ["van", "çorum", "izmir", "ığdır", "bursa"]
print(sorted(iller))
print(sorted(iller, key=anahtar))
[[/py]]
<ul style="margin-top:10px">
  <li><code>sorted</code> bir listeyi sıralar; kendi hâlinde Unicode numaralarına bakar.</li>
  <li><code>key</code> ile verilen fonksiyon her kelimeye uygulanır, karşılaştırma onun sonucuyla yapılır.</li>
  <li><code>anahtar</code> her harfi alfabedeki sırasını gösteren bir karaktere çevirir.</li>
</ul>'''),
('Türkçe harfler', 'Bölümün Uygulaması: Web Adresi', '', '''
[[py]]
TABLO = str.maketrans("çğıöşü", "cgiosu")

def adres(baslik):
    metin = baslik.replace("İ", "i").replace("I", "ı").lower()
    sonuc = ""
    for k in metin.translate(TABLO):
        if k.isalnum():
            sonuc += k
        elif not sonuc.endswith("-"):
            sonuc += "-"
    return sonuc.strip("-")

print(adres("Işık Hızı Nasıl Ölçüldü?"))
[[/py]]
<p style="margin-top:10px">Başlık küçük harfe çevrilir, Türkçe harfler <code>translate</code> ile karşılıklarına dönüştürülür, harf ve rakam dışındaki karakterlerin yerine tek bir tire konur.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Dizinler 0'dan başlar, eksi dizinler sondan sayar. <code>s[a:b]</code> diliminde <code>b</code> yer almaz.</li>
  <li>Dizgi değiştirilemez; metotlar yeni bir dizgi döndürür.</li>
  <li><code>strip</code>, <code>replace</code>, <code>find</code>, <code>split</code> ve <code>join</code> metin işlerinin çoğuna yeter.</li>
  <li><code>{değer:biçim}</code> genişliği, hizalamayı ve basamak sayısını belirler.</li>
  <li>Unicode karakterlere numara verir, UTF-8 bu numaraları bayta çevirir.</li>
  <li><code>upper</code>, <code>lower</code> ve sıralama Türkçenin kurallarını bilmez; <code>i</code>, <code>ı</code> ve alfabe sırası ayrıca ele alınır.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>Text Sequence Type: str</em>, docs.python.org/3/library/stdtypes.html.</li>
  <li>Python Software Foundation, <em>Unicode HOWTO</em>, docs.python.org/3/howto/unicode.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Dizgiler ilk bölümden beri ekrana yazmak ve kullanıcıdan veri almak için kullanıldı. Bu bölümde dizginin yapısı incelenir: karakterlere dizinle ulaşma, dilim alma ve dizginin neden değiştirilemediği. Ardından metni temizleyen, arayan ve bölen metotlar ile f-dizgilerinin biçim seçenekleri tanıtılır. Son kısımda karakterlerin bilgisayarda nasıl saklandığı ve Türkçe harflerle çalışırken nelere dikkat edildiği anlatılır.'
CIKTILAR = [
    ('Dizin ve dilim', 'Bir dizginin karakterlerine dizinle, parçalarına dilimle ulaşmak.'),
    ('Değiştirilemezlik', 'Dizgilerin değiştirilemediğini bilmek ve gereken metni yeni bir dizgi olarak kurmak.'),
    ('Metotlar', '<code>strip</code>, <code>replace</code>, <code>find</code>, <code>split</code> ve <code>join</code> gibi metotları kullanmak.'),
    ('Biçimleme', 'f-dizgilerinde genişlik, hizalama ve basamak sayısı belirtmek.'),
    ('Unicode ve Türkçe', 'Kod noktası ile UTF-8 arasındaki farkı açıklamak; <code>i</code>, <code>ı</code>, <code>İ</code> harflerini doğru dönüştürmek ve Türkçe alfabeye göre sıralama yapmak.'),
]
NOT = [
('Dizinleme ve dilimleme', '''
<h3>Karakterlere ulaşma</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 6.1</span>
<p><strong>Dizgi</strong> (<span lang="en">string</span>), sıralı karakterlerden oluşan bir değerdir. Bir karakterin sırasını gösteren sayıya <strong>dizin</strong> (<span lang="en">index</span>) denir.</p></div>
<p>Dizinler 0'dan başlar. İlk karakter <code>s[0]</code>, ikinci karakter <code>s[1]</code> ile alınır. Eksi dizinler sondan sayar: <code>s[-1]</code> son karakterdir. <code>len</code> fonksiyonu dizgideki karakter sayısını verir.</p>
[[py]]
s = "Python"
print(len(s))
print(s[0], s[3])
print(s[-1], s[-2])
print(s[len(s) - 1])
[[/py]]
<p>Altı karakterlik bir dizgide en büyük dizin 5'tir. 6 yazıldığında <code>IndexError</code> oluşur:</p>
[[py hata]]
s = "Python"
print(s[6])
[[/py]]
<p>Python'da tek bir karakter için ayrı bir tip yoktur; <code>s[0]</code> bir karakterlik dizgidir.</p>
<h3>Dilimler</h3>
<p>Dizginin bir parçası <code>s[baş:son]</code> yazımıyla alınır. Bu yazıma <strong>dilimleme</strong> denir. Baş dizinindeki karakter dilime girer, son dizinindeki girmez. Böylece dilimin uzunluğu iki sayının farkına eşit olur ve <code>s[:k] + s[k:]</code> her zaman dizginin tamamını verir.</p>
[[py]]
s = "Programlama"
print(s[0:7])
print(s[:3])
print(s[7:])
print(s[-4:])
print(s[:7] + s[7:] == s)
[[/py]]
<p>Baş yazılmazsa dilim en baştan başlar, son yazılmazsa en sona kadar gider. Dilim sınırlarının dizginin uzunluğunu aşması hata değildir; <code>"Python"[2:100]</code> ifadesi <code>"thon"</code> verir.</p>
<p>Üçüncü bir sayı adımı belirler. 2 adımı karakterleri birer atlayarak alır, −1 adımı dizgiyi tersten okur:</p>
[[py]]
s = "Programlama"
print(s[::2])
print(s[::-1])
kelime = "kavak"
print(kelime == kelime[::-1])
[[/py]]
<p>Son satır, bir kelimenin tersten de aynı okunup okunmadığını denetler. Böyle kelimelere palindrom denir.</p>
'''),
('Değiştirilemezlik ve dolaşma', '''
<h3>Dizgi değiştirilemez</h3>
<p>Oluşturulmuş bir dizginin karakterleri sonradan değiştirilemez. Bu özelliğe <strong>değiştirilemezlik</strong> (<span lang="en">immutability</span>) denir. Bir dizine atama yapmak <code>TypeError</code> verir:</p>
[[py hata]]
s = "kasa"
s[0] = "m"
[[/py]]
<p>Farklı bir metin gerektiğinde, eskisinin parçalarından yeni bir dizgi oluşturulur. Yeni dizgi aynı ada atanabilir. Bu durumda değişen dizgi değildir, adın gösterdiği değerdir:</p>
[[py]]
s = "kasa"
eski = s
s = "m" + s[1:]
print(s, eski)
[[/py]]
<p><code>eski</code> adı ilk dizgiyi göstermeye devam eder. Değiştirilemezlik, aynı dizgiyi kullanan başka bir kod parçasının onu bozmasını önler. Bölüm 7'deki listelerde durum farklıdır.</p>
<h3>Karakterler üzerinde dolaşma</h3>
<p><code>for</code> döngüsü dizginin karakterlerini soldan sağa sırayla alır. Sayma, süzme ve dönüştürme işleri aynı kalıpla yapılır: boş bir sonuçla başlanır, her karakter incelenir, gerekirse sonuca eklenir.</p>
[[py]]
def unlu_sayisi(metin):
    adet = 0
    for harf in metin:
        if harf in "aeıioöuüAEIİOÖUÜ":
            adet += 1
    return adet

def rakamlar(metin):
    sonuc = ""
    for k in metin:
        if k in "0123456789":
            sonuc += k
    return sonuc

print(unlu_sayisi("Karadeniz"))
print(rakamlar("0 (454) 310 10 00"))
[[/py]]
<p>Karakterin kendisiyle birlikte dizini de gerekiyorsa <code>range(len(metin))</code> üzerinde dönülür. Aşağıdaki fonksiyon iki kelimenin kaç konumda farklı olduğunu bulur:</p>
[[py]]
def fark(a, b):
    adet = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            adet += 1
    return adet

print(fark("kitap", "kitan"), fark("masa", "kasa"), fark("1011", "1101"))
[[/py]]
<p>Fonksiyon eşit uzunlukta iki dizgi bekler. <code>b</code> daha kısaysa <code>b[i]</code> bir noktada <code>IndexError</code> verir.</p>
'''),
('Dizgi metotları', '''
<h3>Metot çağrısı</h3>
<p>Bir değere ait fonksiyonlara <strong>metot</strong> denir. Metot, değerden sonra nokta konarak çağrılır: <code>"ada".upper()</code>. Dizgi metotları özgün dizgiyi değiştirmez, sonucu döndürür.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 6.1: Sık kullanılan dizgi metotları.</caption>
<thead><tr><th scope="col">Metot</th><th scope="col">Döndürdüğü değer</th><th scope="col">Örnek</th></tr></thead><tbody>
<tr><th scope="row"><code>upper()</code>, <code>lower()</code></th><td>Büyük ya da küçük harfli biçim</td><td><code>"Ada".lower()</code> → <code>"ada"</code></td></tr>
<tr><th scope="row"><code>strip()</code></th><td>Başındaki ve sonundaki boşluklar atılmış biçim</td><td><code>" su ".strip()</code> → <code>"su"</code></td></tr>
<tr><th scope="row"><code>replace(a, b)</code></th><td>Bütün <code>a</code> parçaları <code>b</code> ile değiştirilmiş biçim</td><td><code>"3,5".replace(",", ".")</code> → <code>"3.5"</code></td></tr>
<tr><th scope="row"><code>find(a)</code></th><td><code>a</code> parçasının ilk dizini, yoksa −1</td><td><code>"kalem".find("l")</code> → <code>2</code></td></tr>
<tr><th scope="row"><code>count(a)</code></th><td><code>a</code> parçasının kaç kez geçtiği</td><td><code>"kasa".count("a")</code> → <code>2</code></td></tr>
<tr><th scope="row"><code>startswith(a)</code>, <code>endswith(a)</code></th><td>Bu metinle başlıyorsa ya da bitiyorsa <code>True</code></td><td><code>"not.py".endswith(".py")</code> → <code>True</code></td></tr>
<tr><th scope="row"><code>isdigit()</code>, <code>isalpha()</code></th><td>Bütün karakterler rakamsa ya da harfse <code>True</code></td><td><code>"2026".isdigit()</code> → <code>True</code></td></tr>
<tr><th scope="row"><code>split(ayraç)</code></th><td>Parçaların listesi</td><td><code>"a;b".split(";")</code> → <code>['a', 'b']</code></td></tr>
<tr><th scope="row"><code>ayraç.join(liste)</code></th><td>Parçaların birleştirilmiş biçimi</td><td><code>"-".join(["a", "b"])</code> → <code>"a-b"</code></td></tr>
</tbody></table></div>
<p>Harf büyüklüğünü değiştiren iki metot daha vardır. <code>capitalize</code> yalnız dizginin ilk harfini, <code>title</code> her sözcüğün ilk harfini büyütür; ikisi de kalan harfleri küçültür. <code>"ada kaya".title()</code> sonucu <code>"Ada Kaya"</code> olur.</p>
<h3>Temizleme</h3>
<p>Kullanıcının yazdığı metinde fazladan boşluk ya da farklı harf büyüklüğü bulunabilir. Metotlar art arda yazıldığında her biri, bir öncekinin sonucu üzerinde çalışır:</p>
[[py girdi="  EVET "]]
yanit = input("Devam edilsin mi? ")
if yanit.strip().lower() == "evet":
    print("Devam ediliyor")
else:
    print("Durduruldu")
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Metodun sonucunu kullanmadan bırakmak. <code>ad.strip()</code> satırı tek başına <code>ad</code> değişkenini değiştirmez. Temizlenmiş metin <code>ad = ad.strip()</code> biçiminde yeniden atanmalıdır.</p></div>
<h3>Arama</h3>
<p>Bir parçanın dizgide bulunup bulunmadığı <code>in</code> işleciyle sorulur. Bulunduğu yer gerekiyorsa <code>find</code> kullanılır:</p>
[[py]]
eposta = "deniz@ornek.edu.tr"
yer = eposta.find("@")
print("Kullanıcı:", eposta[:yer])
print("Alan adı:", eposta[yer + 1:])
print("edu" in eposta, eposta.find("#"))
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p><code>if metin.find("x"):</code> yazmak. Parça bulunamadığında dönen −1 koşulda doğru, parça en başta olduğunda dönen 0 ise yanlış sayılır; iki durumda da sonuç terstir. Doğru yazım <code>if "x" in metin:</code> biçimindedir.</p></div>
<h3>Bölme ve birleştirme</h3>
<p><code>split</code> bir dizgiyi verilen ayraçtan böler. Sonuç bir <strong>listedir</strong>: köşeli ayraç içinde sıralanan değerler. Listeler Bölüm 7'nin konusudur. Parça sayısı biliniyorsa parçalar doğrudan adlara atanabilir ya da <code>for</code> ile tek tek alınabilir.</p>
[[py]]
satir = "Giresun;28;Karadeniz"
il, plaka, bolge = satir.split(";")
print(il, int(plaka) + 1, bolge)

for kelime in "kısa  bir   cümle".split():
    print(kelime, len(kelime))

print("-".join(["2026", "12", "29"]))
[[/py]]
<p>Ayraç verilmediğinde bölme boşluklardan yapılır ve art arda gelen boşluklar tek ayraç sayılır. Parçalar her zaman dizgidir; plakayla hesap yapmak için <code>int</code> gerekir. <code>join</code> ters işi yapar, ancak yazılışı alışılmadıktır: metot ayraca aittir, birleştirilecek parçalar argüman olarak verilir.</p>
'''),
('f-dizgileriyle biçimleme', '''
<p>f-dizgisinde süslü ayraç içine yazılan ifade hesaplanır ve sonucu metne yerleştirilir. İfadeden sonra iki nokta konarak değerin nasıl yazılacağı belirtilebilir: <code>{değer:biçim}</code>.</p>
<h3>Genişlik ve hizalama</h3>
<p>Biçimdeki sayı, değerin en az kaç karakter yer tutacağını gösterir. <code>&lt;</code> sola, <code>&gt;</code> sağa, <code>^</code> ortaya hizalar. Sütunlu çıktı bu yolla hazırlanır:</p>
[[py]]
print(f"{'Ürün':<10}{'Adet':>5}{'Tutar':>10}")
print("-" * 25)
print(f"{'Simit':<10}{4:>5}{60:>10.2f}")
print(f"{'Çay':<10}{12:>5}{240.5:>10.2f}")
print(f"{' SON ':*^25}")
[[/py]]
<p>f-dizgisi çift tırnakla yazıldığında içindeki metinler için tek tırnak kullanmak okumayı kolaylaştırır. Hizalama işareti yazılmazsa metinler sola, sayılar sağa hizalanır. İşaretten önce yazılan karakter boş yerleri doldurur; son satırdaki <code>*^25</code> bu yüzden yıldız yazar. Değer verilen genişlikten uzunsa kesilmez, tamamı yazılır.</p>
<h3>Sayılar</h3>
[[py]]
print(f"{3.14159:.2f}")
print(f"{1250000:,}")
print(f"{0.256:.1%}")
print(f"{7:03d}")
print(f"{10:b} {255:x}")
[[/py]]
<p><code>.2f</code> virgülden sonra iki basamak yazar ve yuvarlar. Virgül binlik gruplarını ayırır. <code>%</code> değeri 100 ile çarpıp yanına yüzde işareti koyar. <code>03d</code> sayıyı üç basamağa sıfırla tamamlar; <code>d</code> tam sayı biçimidir. <code>b</code> ikili, <code>x</code> on altılı tabanda yazar. On altılı tabanda 10'dan 15'e kadar olan değerler <code>a</code>–<code>f</code> harfleriyle gösterilir; <code>ff</code>, 15 × 16 + 15 = 255 demektir. Biçimleme yalnız yazılan metni etkiler, sayının kendisi değişmez.</p>
<p>Python İngilizce yazımı kullanır: ondalık ayracı nokta, binlik ayracı virgüldür. Türkçe yazımda ikisi yer değiştirir. Araya geçici bir karakter konarak dönüşüm yapılabilir:</p>
[[py]]
def para(tutar):
    metin = f"{tutar:,.2f}"
    metin = metin.replace(",", "_").replace(".", ",").replace("_", ".")
    return metin + " TL"

print(para(1234567.5))
print(para(80))
[[/py]]
<p>Doğrudan <code>replace(",", ".").replace(".", ",")</code> yazılsaydı ikinci adım, birincinin koyduğu noktaları da virgüle çevirirdi.</p>
<h3>Ara değerleri yazma</h3>
<p>İfadenin sonuna <code>=</code> konursa hem ifade hem değeri yazılır. Bir hesabın ara sonuçlarına bakarken yazımı kısaltır:</p>
[[py]]
hiz = 82.5
sure = 3
print(f"{hiz = }, {sure = }, {hiz * sure = :.1f}")
[[/py]]
'''),
('Karakterler ve Unicode', '''
<h3>Kod noktaları</h3>
<p>Bilgisayar karakterleri sayı olarak saklar. Hangi sayının hangi karakteri gösterdiğini belirleyen uluslararası standart <strong>Unicode</strong>'dur. Bir karakterin numarasına <strong>kod noktası</strong> denir. Standart, farklı yazı sistemlerinden, noktalama işaretlerinden ve simgelerden oluşan 150 binden fazla karakter içerir. <code>ord</code> bir karakterin numarasını, <code>chr</code> bir numaranın karakterini verir:</p>
[[py]]
print(ord("A"), ord("a"), ord("ç"), ord("€"))
print(chr(66), chr(351))
print("\\u015f", ord("ş") == 0x15f)
[[/py]]
<p>Kod noktaları çoğunlukla on altılı tabanda yazılır. <code>ş</code> harfinin numarası 351'dir ve bu sayı on altılı tabanda 15f eder: 1 × 256 + 5 × 16 + 15 = 351. Kodda başına <code>0x</code> konan sayı on altılı tabanda okunur. Dizgi içindeki <code>\\u015f</code> yazımı aynı karakteri gösterir.</p>
<p>Dizgilerin karşılaştırılmasında da bu numaralar kullanılır. İki dizgi baştan başlayarak karakter karakter karşılaştırılır ve ilk farklı karakter sonucu belirler:</p>
[[py]]
print("kalem" < "kalıp")
print("Zeynep" < "ali")
print("10" < "9")
[[/py]]
<p>Birinci satırda <code>e</code> ile <code>ı</code> karşılaştırılmıştır. İkinci satır, A–Z harflerinin numaraları a–z harflerininkinden küçük olduğu için doğrudur. Üçüncü satırda sayılar değil, <code>"1"</code> ile <code>"9"</code> karakterleri karşılaştırılmıştır; sayı olarak karşılaştırma isteniyorsa değerler önce <code>int</code> ile çevrilir.</p>
<h3>UTF-8</h3>
<p>Kod noktası soyut bir numaradır. Metin dosyaya yazılırken ya da ağdan gönderilirken bu numaraların baytlara çevrilmesi gerekir. Çevirme kuralına <strong>kodlama</strong> denir. <strong>Bayt</strong>, sekiz ikili basamaktan oluşan ve 0 ile 255 arasında değer alan saklama birimidir. Bugün en yaygın kodlama UTF-8'dir. UTF-8 bir karakter için 1 ile 4 arasında bayt kullanır: İngilizce harfler ve rakamlar 1, Türkçeye özgü harfler 2 bayttır. Aşağıdaki döngü, parantez içinde virgülle sıralanan üç dizgiyi tek tek alır:</p>
[[py]]
for metin in ("cam", "çam", "5 €"):
    baytlar = metin.encode("utf-8")
    print(metin, len(metin), len(baytlar), baytlar)

print(b"\\xc3\\xa7am".decode("utf-8"))
[[/py]]
<p><code>encode</code> metni bayta, <code>decode</code> baytı metne çevirir. Çıktıda <code>b</code> ile başlayan değerler bayt dizileridir; İngilizce harflere karşılık gelmeyen baytlar <code>\\x</code> ile gösterilir. <code>len</code> dizgide karakterleri, bayt dizisinde baytları sayar.</p>
<p>UTF-8 ile yazılmış bir metin başka bir kodlamayla okunursa <code>ç</code> yerine <code>Ã§</code> gibi anlamsız karakterler çıkar. Böyle bir görüntü, verinin bozulduğunu değil, yanlış kuralla okunduğunu gösterir. Dosya okurken kodlamanın nasıl belirtileceği Bölüm 9'da anlatılır.</p>
'''),
('Türkçe harflerle çalışma', '''
<h3>Büyük ve küçük harf dönüşümü</h3>
<p>Latin alfabesi kullanan dillerin çoğunda <code>i</code> harfinin büyüğü <code>I</code>'dır. Türkçede ise iki ayrı harf vardır: <code>i</code> ile <code>İ</code>, <code>ı</code> ile <code>I</code> birbirinin karşılığıdır. Python'un <code>upper</code> ve <code>lower</code> metotları metnin hangi dilde olduğunu bilmez ve genel kuralı uygular:</p>
[[py]]
print("istanbul".upper())
print("ISPARTA".lower())
print("ığdır".upper())
print("İzmir".lower() == "izmir")
print(len("İ"), len("İ".lower()))
[[/py]]
<p>İlk iki satır Türkçe yazım bakımından yanlıştır. Üçüncü satır doğrudur, çünkü <code>ı</code> harfinin büyüğü Unicode kuralında da <code>I</code>'dır. Son iki satır daha az beklenen bir durumu gösterir: <code>"İ".lower()</code> tek harf vermez, <code>i</code> ile onun üstüne gelen ayrı bir nokta karakteri verir. Ekranda ikisi benzer görünür, ancak karşılaştırma sonucu <code>False</code> olur. <code>capitalize</code> ve <code>title</code> metotları da aynı kurala uyar; <code>"istanbul".title()</code> sonucu <code>Istanbul</code>'dur.</p>
<p>Çözüm, farklı davranan harfleri önce elle değiştirmek, kalanını hazır metoda bırakmaktır:</p>
[[py]]
def buyuk(metin):
    """Türkçe kurallara göre büyük harfe çevirir."""
    return metin.replace("i", "İ").upper()

def kucuk(metin):
    """Türkçe kurallara göre küçük harfe çevirir."""
    return metin.replace("İ", "i").replace("I", "ı").lower()

print(buyuk("istanbul, ığdır"))
print(kucuk("ISPARTA, İZMİR"))
print(kucuk("İzmir") == kucuk("izmir"))
[[/py]]
<p>Diğer Türkçe harflerde (<code>ç</code>, <code>ğ</code>, <code>ö</code>, <code>ş</code>, <code>ü</code>) hazır metotlar doğru sonuç verir. Yazılan fonksiyonlar yalnız Türkçe metin içindir. İngilizce bir metinde <code>kucuk("INPUT")</code> sonucu <code>ınput</code> olur; dosya uzantısı ve komut adı gibi metinlerde <code>lower</code> kullanılmalıdır.</p>
<h3>Alfabeye göre sıralama</h3>
<p>Kod noktaları Türk alfabesinin sırasını izlemez. <code>ç</code>, <code>ğ</code>, <code>ı</code>, <code>ö</code>, <code>ş</code> ve <code>ü</code> harflerinin numaraları <code>z</code> harfininkinden büyüktür. <code>sorted</code> fonksiyonu verilen listeyi sıralar ve bu yüzden <code>çorum</code> sözcüğünü <code>van</code> sözcüğünden sonraya koyar. Bölüm 5'te <code>min</code> ile kullanılan <code>key</code> argümanı burada da geçerlidir. Bir fonksiyon verildiğinde kelimeler, bu fonksiyonun döndürdüğü değerlere göre karşılaştırılır:</p>
[[py]]
ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"

def anahtar(kelime):
    """Kelimeyi, alfabe sırasına göre karşılaştırılabilen bir dizgiye çevirir."""
    sonuc = ""
    for harf in kelime:
        sonuc += chr(100 + ALFABE.find(harf))
    return sonuc

iller = ["van", "çorum", "izmir", "ığdır", "bursa", "denizli"]
print(sorted(iller))
print(sorted(iller, key=anahtar))
[[/py]]
<p><code>anahtar</code> her harfin yerine, alfabedeki sırasıyla aynı sırada bulunan başka bir karakter koyar. Bu karakterlerin ne olduğu önemli değildir; yalnız aralarındaki sıra kullanılır. 100 sayısı, bulunamayan bir harf için dönen −1 değerinde de <code>chr</code> fonksiyonuna geçerli bir sayı gitmesini sağlar. Böyle karakterler başa gelir, bu yüzden boşluk içeren adlar da beklendiği gibi sıralanır. Büyük harf bulunan metinler önce <code>kucuk</code> fonksiyonundan geçirilmelidir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Kullanıcının yazdığı şehir adını <code>lower</code> ile küçültüp hazır bir adla karşılaştırmak. Program Ankara için çalışır, İzmir ya da Iğdır yazıldığında adı bulamaz. Türkçe metin alan programlar, içinde <code>i</code>, <code>ı</code>, <code>İ</code> ve <code>I</code> geçen örneklerle denenmelidir.</p></div>
'''),
('Uygulama: başlıktan web adresi üretme', '''
<p>Web sayfalarının adresleri çoğu zaman başlıktan üretilir. Adreste küçük harf, rakam ve tire kullanılır; boşluk, noktalama işareti ve Türkçe harf bulunmaması beklenir. Dosya adı hazırlarken de aynı işlem gerekir.</p>
<p>Türkçe harflerin karşılıklarına çevrilmesi altı ayrı <code>replace</code> ile yapılabilir. Daha kısa yol, <code>str.maketrans</code> ile bir dönüşüm tablosu hazırlayıp <code>translate</code> metoduna vermektir. Tablo, birinci dizgideki her karakterin yerine ikinci dizgide aynı sırada duran karakteri koyar.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 6.1: Web adresi</span>
[[py]]
TABLO = str.maketrans("çğıöşü", "cgiosu")

def kucuk(metin):
    return metin.replace("İ", "i").replace("I", "ı").lower()

def adres(baslik):
    """Başlıktan küçük harf, rakam ve tire içeren bir adres üretir."""
    sonuc = ""
    for k in kucuk(baslik).translate(TABLO):
        if k.isalnum():
            sonuc += k
        elif not sonuc.endswith("-"):
            sonuc += "-"
    return sonuc.strip("-")

print(adres("Işık Hızı Nasıl Ölçüldü?"))
print(adres("  İstanbul'un 7 Tepesi: Kısa Rehber "))
assert adres("Çay & Simit") == "cay-simit"
[[/py]]
<p><code>isalnum</code> karakter harf ya da rakamsa <code>True</code> verir. Başka bir karakter geldiğinde, sonuç zaten tireyle bitmiyorsa bir tire eklenir; art arda gelen boşluk ve noktalama böylece tek tireye iner. <code>strip("-")</code> baştaki ve sondaki tireleri atar.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 6.2: Ad gizleme</span>
<p>Sınav sonuçları gibi listelerde adların bir kısmı yıldızla kapatılır. Her sözcüğün ilk harfi bırakılıp kalan harf sayısı kadar yıldız yazılır:</p>
[[py]]
def gizle(ad_soyad):
    sonuc = ""
    for sozcuk in ad_soyad.split():
        sonuc += sozcuk[0] + "*" * (len(sozcuk) - 1) + " "
    return sonuc.strip()

print(gizle("Zeynep Kaya"))
print(gizle("Ali Deniz Şahin"))
[[/py]]</div>
'''),
('Özet', '''
<ul>
<li>Dizinler 0'dan başlar; <code>s[-1]</code> son karakterdir. <code>s[a:b]</code> dilimi <code>a</code> dizinini içerir, <code>b</code> dizinini içermez.</li>
<li>Dizgiler değiştirilemez. Metotlar yeni bir dizgi döndürür ve sonucun bir ada atanması gerekir.</li>
<li>Varlık denetimi <code>in</code> ile, yer bulma <code>find</code> ile yapılır. <code>split</code> böler, <code>join</code> birleştirir.</li>
<li>f-dizgisinde iki noktadan sonra genişlik, hizalama, basamak sayısı ve taban belirtilir.</li>
<li>Unicode her karaktere bir kod noktası verir. UTF-8 kod noktalarını 1 ile 4 arasında bayta çevirir.</li>
<li><code>upper</code> ve <code>lower</code>, Türkçedeki <code>i</code>/<code>İ</code> ve <code>ı</code>/<code>I</code> çiftlerini tanımaz; bu harfler önceden <code>replace</code> ile değiştirilir.</li>
<li>Sıralama kod noktalarına göre yapılır. Türk alfabesinin sırası için <code>sorted</code> fonksiyonuna bir <code>key</code> fonksiyonu verilir.</li>
</ul>
'''),
]
DENE = [
('<p><code>s = "bilgisayar"</code> için <code>s[2]</code>, <code>s[-3:]</code>, <code>s[:5]</code> ve <code>s[1:6:2]</code> ifadelerinin değeri nedir?</p>',
 '[[py]]\ns = "bilgisayar"\nprint(s[2], s[-3:], s[:5], s[1:6:2])\n[[/py]]<p>Son ifade 1, 3 ve 5 dizinlerindeki karakterleri alır.</p>'),
('<p>Program neden ilk biçimi değiştirmeden yazar?</p>[[py]]\nad = " kerem "\nad.strip()\nad.title()\nprint("[" + ad + "]")\n[[/py]]',
 '<p>Dizgi değiştirilemez; <code>strip</code> ve <code>title</code> yeni dizgiler döndürür, ancak bunlar hiçbir ada atanmamıştır. <code>ad = ad.strip().title()</code> yazılmalıdır.</p>'),
('<p>Bir cümledeki en uzun sözcüğü döndüren fonksiyon nasıl yazılır?</p>',
 '[[py]]\ndef en_uzun(cumle):\n    sonuc = ""\n    for sozcuk in cumle.split():\n        if len(sozcuk) > len(sonuc):\n            sonuc = sozcuk\n    return sonuc\n\nprint(en_uzun("Damlaya damlaya göl olur"))\n[[/py]]<p>Eşit uzunlukta sözcükler varsa ilk bulunan kalır. Bunun nedeni, karşılaştırmada <code>&gt;=</code> yerine <code>&gt;</code> kullanılmasıdır.</p>'),
('<p><code>"İ".lower() == "i"</code> neden <code>False</code> verir?</p>',
 '<p><code>lower</code> bu harf için iki karakterlik bir dizgi döndürür: <code>i</code> ve onun üstüne yerleşen nokta karakteri. Tek karakterlik <code>"i"</code> ile eşit değildir. Dönüşümden önce <code>replace("İ", "i")</code> uygulanması sorunu giderir.</p>'),
('<p>1 ile 5 arasındaki sayıların karelerini ve küplerini, sağa hizalı sütunlar hâlinde yazan program nasıl yazılır?</p>',
 '[[py]]\nprint(f"{\'n\':>3}{\'kare\':>7}{\'küp\':>7}")\nfor n in range(1, 6):\n    print(f"{n:>3}{n ** 2:>7}{n ** 3:>7}")\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>Text Sequence Type: str</em>, <a href="https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str">docs.python.org/3/library/stdtypes.html</a>.',
    'Python Software Foundation, <em>Format Specification Mini-Language</em>, <a href="https://docs.python.org/3/library/string.html#formatspec">docs.python.org/3/library/string.html</a>.',
    'Python Software Foundation, <em>Unicode HOWTO</em>, <a href="https://docs.python.org/3/howto/unicode.html">docs.python.org/3/howto/unicode.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

D, G, M, B, U, T = 'Dizin ve dilim', 'Değiştirilemezlik', 'Metotlar', 'Biçimleme', 'Unicode', 'Türkçe harfler'
SORULAR = [
dict(tur='kod', konu=D, ad='Dilimler', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ns = "KARADENİZ"\nprint(s[4:])\nprint(s[:4])\nprint(s[-1] + s[0])\nprint(s[::3])\n[[/py]]',
     cevap='<pre>DENİZ\nKARA\nZK\nKAN</pre><ul><li>4 dizinindeki karakter <code>D</code>\'dir; ilk dilim onunla başlar, ikinci dilim ondan önce biter.</li><li>3 adımı 0, 3 ve 6 dizinlerini alır.</li></ul>'),
dict(tur='mc', konu=D, ad='Dizin Sınırı', soru='<p class="dsq-q"><code>s = "masa"</code> için hangi ifade hata verir?</p>',
     sik=['<code>s[-4]</code>', '<code>s[2:50]</code>', '<code>s[4]</code>', '<code>s[4:]</code>'], dogru=2,
     neden='Dört karakterlik dizgide son dizin 3\'tür; <code>s[4]</code> <code>IndexError</code> verir. Dilimlerde sınırın aşılması hata değildir, <code>s[4:]</code> boş dizgidir.'),
dict(tur='klasik', konu=D, ad='Yan Yana Aynı Harf', yan=True, soru='<p class="dsq-q">Program yan yana gelen aynı harfleri bulur, ancak sonunda hata verir. Neden?</p>[[py hata]]\ns = "saat"\nfor i in range(len(s)):\n    if s[i] == s[i + 1]:\n        print("Çift harf:", s[i])\n[[/py]]',
     cevap='<p>Son turda <code>i</code> 3\'tür ve <code>s[4]</code> istenir. Dört karakterlik dizgide bu dizin yoktur.</p><p>Son harfin sağında komşusu bulunmadığı için döngü bir tur erken bitmelidir:</p><pre>for i in range(len(s) - 1):</pre><p>Dört harfte üç komşu çift vardır; tur sayısı da 3 olur.</p>'),
dict(tur='klasik', konu=G, ad='İlk Harfi Değiştirme', soru='<p class="dsq-q"><code>s = "bal"</code> iken <code>s[0] = "d"</code> satırı neden hata verir? <code>"dal"</code> nasıl elde edilir?</p>',
     cevap='<p>Dizgiler değiştirilemez; bir dizine atama yapmak <code>TypeError</code> verir.</p><p>Yeni bir dizgi oluşturulur: <code>s = "d" + s[1:]</code>. <code>s.replace("b", "d")</code> de burada aynı sonucu verir, ancak dizgideki bütün <code>b</code> harflerini değiştirir.</p>'),
dict(tur='iz', konu=G, ad='Tekrarları Atlama', soru='<p class="dsq-q">Her adımda <code>sonuc</code> değişkeninin değeri nedir?</p>',
     kod='[[iz]]\nmetin = "anne"  #: İncelenecek dizgi.\nsonuc = ""  #: Sonuç boş başlar.\nfor k in metin:  #: Sıradaki karakter alınır.\n    if k not in sonuc:  #: Karakter daha önce eklenmiş mi?\n        sonuc += k  #: İlk kez görüldü, eklendi.\nprint(sonuc)  #: Her harf bir kez yazılır.\n[[/iz]]'),
dict(tur='mc', konu=M, ad='Metodun Etkisi', soru='<p class="dsq-q">Bu satırlardan sonra <code>s</code> değişkeninin değeri nedir?</p>[[py yalniz]]\ns = "kara"\ns.replace("a", "e")\ns = s.upper()\n[[/py]]',
     sik=['<code>"KERE"</code>', '<code>"KARA"</code>', '<code>"kere"</code>', '<code>"kara"</code>'], dogru=1,
     neden='<code>replace</code> sonucu hiçbir ada atanmadığı için kaybolur. <code>upper</code> sonucu ise yeniden <code>s</code> adına atanmıştır.'),
dict(tur='kod', konu=M, ad='split ve join', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ntarih = "29.12.2026"\ng, a, y = tarih.split(".")\nprint(y + a + g)\nprint("/".join([y, a]))\nprint(len("a  b".split()))\n[[/py]]',
     cevap='<pre>20261229\n2026/12\n2</pre><ul><li>Parçalar dizgidir; <code>+</code> onları uç uca ekler.</li><li>Ayraç verilmeyen <code>split</code>, iki boşluğu tek ayraç sayar ve iki parça bulur.</li></ul>'),
dict(tur='klasik', konu=M, ad='Parola Denetimi', yan=True, soru='<p class="dsq-q">En az 8 karakterden oluşan ve içinde en az bir rakam bulunan parolalar için <code>True</code>, ötekiler için <code>False</code> döndüren bir fonksiyon yazın.</p>',
     cevap='[[py]]\ndef uygun_mu(parola):\n    if len(parola) < 8:\n        return False\n    for k in parola:\n        if k.isdigit():\n            return True\n    return False\n\nprint(uygun_mu("yayla2150"))\nprint(uygun_mu("karadeniz"), uygun_mu("a1b2"))\n[[/py]]<p>İlk rakam bulununca sonuç bellidir. <code>parola.isdigit()</code> yazılsaydı bütün karakterlerin rakam olması istenirdi.</p>'),
dict(tur='mc', konu=M, ad='find Sonucu', soru='<p class="dsq-q"><code>"armut".find("z")</code> ne döndürür?</p>',
     sik=['<code>0</code>', '<code>None</code>', '<code>False</code>', '<code>-1</code>'], dogru=3,
     neden='<code>find</code>, parça bulunamadığında −1 döndürür. 0, parçanın en başta bulunduğu anlamına gelir.'),
dict(tur='kod', konu=B, ad='Biçim Yazımı', yan=True, soru='<p class="dsq-q">Köşeli ayraçların arasında ne yazar?</p>[[py yalniz]]\nx = 2.71828\nprint(f"[{x:.3f}]")\nprint(f"[{x:8.1f}]")\nprint(f"[{\'ev\':<5}]")\nprint(f"[{42:05d}]")\n[[/py]]',
     cevap='<pre>[2.718]\n[     2.7]\n[ev   ]\n[00042]</pre><ul><li><code>8.1f</code>: en az 8 karakter, virgülden sonra 1 basamak. Sayılar sağa hizalanır.</li><li><code>05d</code>: 5 basamağa sıfırla tamamlanır.</li></ul>'),
dict(tur='mc', konu=U, ad='Karakter ve Bayt', soru='<p class="dsq-q"><code>len("göl")</code> ve <code>len("göl".encode("utf-8"))</code> sonuçları hangisidir?</p>',
     sik=['3 ve 4', '3 ve 3', '4 ve 4', '3 ve 6'], dogru=0,
     neden='Dizgide 3 karakter vardır. UTF-8\'de <code>g</code> ve <code>l</code> birer, <code>ö</code> iki bayt tutar.'),
dict(tur='iz', konu=U, ad='Bir Sonraki Karakter', soru='<p class="dsq-q">Her harfin yerine, kod noktası 1 büyük olan karakter yazılır. Sonuç ne olur?</p>',
     kod='[[iz]]\nsonuc = ""  #: Sonuç boş başlar.\nfor k in "zar":  #: Sıradaki harf alınır.\n    kod = ord(k) + 1  #: Harfin kod noktası bulunur ve 1 artırılır.\n    sonuc += chr(kod)  #: Bu numaranın karakteri sonuca eklenir.\nprint(sonuc)  #: Kod noktalarında <code>z</code>\'den sonra harf değil, süslü ayraç gelir.\n[[/iz]]'),
dict(tur='klasik', konu=T, ad='Şehir Arama', yan=True, soru='<p class="dsq-q">Kullanıcı <code>IĞDIR</code> yazdığında program ili bulamaz. Neden? Nasıl düzeltilir?</p>[[py girdi="IĞDIR"]]\nil = input("İl: ").lower()\nprint(il == "ığdır")\n[[/py]]',
     cevap='<p><code>lower</code>, <code>I</code> harfini <code>i</code> yapar; sonuç <code>iğdir</code> olur.</p><p>Türkçeye özgü dönüşüm önce yapılmalıdır:</p><pre>il = input("İl: ")\nil = il.replace("İ", "i")\nil = il.replace("I", "ı").lower()</pre>'),
dict(tur='klasik', konu=T, ad='Sıralama', soru='<p class="dsq-q"><code>sorted(["şeker", "tuz", "çay"])</code> ifadesi hangi sırayı verir? Türkçe sıradan farkı nedir?</p>',
     cevap='[[py]]\nprint(sorted(["şeker", "tuz", "çay"]))\n[[/py]]<p>Karşılaştırma kod noktalarıyla yapılır: <code>t</code> 116, <code>ç</code> 231, <code>ş</code> 351. Türk alfabesinde sıra çay, şeker, tuz olmalıdır. Bunun için <code>sorted</code> fonksiyonuna, harflerin alfabedeki yerini kullanan bir <code>key</code> fonksiyonu verilir.</p>'),
]
