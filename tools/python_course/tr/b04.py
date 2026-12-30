OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 4 sunumu: while ve for döngüleri, range, sayaç ve toplam kalıpları, break, continue, iç içe ve sonsuz döngüler.',
    'not': 'Python ile Programlama dersi Bölüm 4 ders notu: while, for ve range, sayma ve toplama, break ve continue, iç içe döngüler, sonsuz döngü nedenleri ve örnekler.',
    'soru': 'Python ile Programlama dersi Bölüm 4 çalışma soruları: while, range sınırları, toplam ve sayaç, break, continue ve iç içe döngüler üzerine cevaplı sorular.',
}
KONULAR = ['while', 'for ve range', 'Sayma ve toplama', 'break ve continue', 'İç içe döngüler', 'Sonsuz döngüler']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Döngü kurma</strong><p>Yinelenen bir işi <code>while</code> ya da <code>for</code> ile yazmak, uygun olanı seçmek.</p></div>
  <div class="ds-deck__card"><strong>Kalıplar</strong><p>Döngüyle saymak, toplamak ve en büyük değeri bulmak.</p></div>
  <div class="ds-deck__card"><strong>Akışı değiştirme</strong><p><code>break</code> ile döngüden çıkmak, <code>continue</code> ile sonraki tura geçmek.</p></div>
  <div class="ds-deck__card"><strong>İzleme</strong><p>İç içe döngüleri adım adım izlemek, sonsuz döngünün nedenini bulmak.</p></div>
</div>'''),
('while', 'while Döngüsü', '', '''
[[py]]
birikim = 0
ay = 0
while birikim < 10000:
    birikim += 1800
    ay += 1
print(ay, "ay sonunda", birikim, "TL")
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Döngü</strong>, bir bloğun yinelenmesini sağlar. Her yinelemeye <strong>tur</strong> denir.</li>
  <li>Koşul her turdan önce denetlenir. Doğruysa blok çalışır, yanlışsa döngüden sonraki satıra geçilir.</li>
  <li>Koşul başta yanlışsa blok hiç çalışmaz.</li>
  <li>Blokta koşulu etkileyen bir değişiklik bulunmalıdır; burada <code>birikim</code> artar.</li>
</ul>'''),
('while', 'Geriye Sayım', 'Adım adım', '''
[[iz]]
kalan = 3  #: Sayaca başlangıç değeri verildi.
while kalan > 0:  #: Koşul her turun başında yeniden denetlenir.
    print(kalan)  #: Sayacın o anki değeri yazılır.
    kalan -= 1  #: Sayaç azalır ve koşula dönülür.
print("Başla")  #: 0 &gt; 0 yanlış olduğu için döngü bitti.
[[/iz]]
<p style="margin-top:10px">Blok üç kez çalışır, koşul ise dört kez denetlenir. Dördüncü denetimin sonucu yanlıştır ve döngüyü bitirir.</p>'''),
('for ve range', 'for Döngüsü ve range', '', '''
[[py]]
for i in range(4):
    print("Tur", i)

for i in range(1, 4):
    print(i, "sayısının karesi", i * i)
[[/py]]
<ul style="margin-top:12px">
  <li><code>for</code>, bir dizideki öğeleri sırayla ele alır; her turda sıradaki öğe değişkene bağlanır.</li>
  <li><code>range(4)</code> 0, 1, 2, 3 sayılarını üretir. <strong>Bitiş değeri diziye girmez.</strong></li>
  <li>Sayacı artıran bir satır gerekmez.</li>
</ul>'''),
('for ve range', 'range Biçimleri', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Yazım</th><th>Üretilen sayılar</th><th>Açıklama</th></tr></thead>
  <tbody>
    <tr><td><code>range(5)</code></td><td>0, 1, 2, 3, 4</td><td>0'dan başlar, 5 tur sürer.</td></tr>
    <tr><td><code>range(2, 6)</code></td><td>2, 3, 4, 5</td><td>Başlangıç dahil, bitiş hariçtir.</td></tr>
    <tr><td><code>range(0, 10, 3)</code></td><td>0, 3, 6, 9</td><td>Üçüncü değer adımdır.</td></tr>
    <tr><td><code>range(5, 0, -1)</code></td><td>5, 4, 3, 2, 1</td><td>Negatif adımla geriye gidilir.</td></tr>
    <tr><td><code>range(4, 4)</code></td><td>yok</td><td>Döngü hiç çalışmaz.</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>1'den <code>n</code>'ye kadar, <code>n</code> dahil: <code>range(1, n + 1)</code></li>
  <li><code>range</code> yalnız tam sayı kabul eder; <code>range(0, 1, 0.1)</code> <code>TypeError</code> verir.</li>
</ul>'''),
('for ve range', 'Dizgi Üzerinde for', '', '''
[[py]]
sozcuk = "karadeniz"
sesli = 0
for harf in sozcuk:
    if harf in "aeıioöuü":
        sesli += 1
print(sozcuk, "sözcüğünde", sesli, "sesli harf var.")
[[/py]]
<ul style="margin-top:12px">
  <li><code>for</code> bir dizgiyi karakter karakter dolaşır.</li>
  <li>Değişkenin adı öğenin ne olduğunu belirtir: <code>harf</code>, <code>i</code> adından daha açıklayıcıdır.</li>
  <li>Aynı yazım, Bölüm 7 ve 9'da listeler ve dosya satırları için kullanılır.</li>
</ul>'''),
('for ve range', 'while mı, for mu?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Durum</th><th>Uygun döngü</th><th>Örnek</th></tr></thead>
  <tbody>
    <tr><td>Tur sayısı baştan bellidir</td><td><code>for</code> ve <code>range</code></td><td>10 öğrencinin notunu okumak</td></tr>
    <tr><td>Bir dizideki öğeler dolaşılır</td><td><code>for</code></td><td>Bir metnin harflerini saymak</td></tr>
    <tr><td>Tur sayısı bir koşula bağlıdır</td><td><code>while</code></td><td>Hedefe ulaşana kadar biriktirmek</td></tr>
    <tr><td>Kullanıcı bitirene kadar sürer</td><td><code>while</code></td><td>Menü, komut okuma</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Her <code>for</code> döngüsü <code>while</code> ile de yazılabilir. <code>for</code> yazımında başlangıç, sınır ve adım tek satırda bulunduğu için hata yapma olasılığı daha düşüktür.</div>'''),
('Sayma ve toplama', 'Toplam Kalıbı', 'Adım adım', '''
[[iz]]
toplam = 0  #: Toplam, döngüden önce 0 ile başlatılır.
for i in range(1, 5):  #: Sıradaki sayı <code>i</code> adını alır. Sayı kalmadığında döngü biter.
    toplam += i  #: Sayı o ana kadarki toplama eklenir.
print(toplam)  #: 1 + 2 + 3 + 4 = 10
[[/iz]]
<ul style="margin-top:10px">
  <li>Başlatma satırı döngünün <strong>dışındadır</strong>. İçeri alınırsa toplam her turda sıfırlanır.</li>
  <li>Çarpımda başlangıç değeri 1 olur; 0 ile başlayan çarpım hep 0 kalır.</li>
</ul>'''),
('Sayma ve toplama', 'Sayaç ve En Büyük Değer', '', '''
[[py girdi="64|91|47"]]
gecen = 0
en_yuksek = 0
for sira in range(1, 4):
    puan = int(input(f"{sira}. puan: "))
    if puan >= 50:
        gecen += 1
    if puan > en_yuksek:
        en_yuksek = puan
print("Geçen:", gecen, "- En yüksek:", en_yuksek)
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Sayaç</strong> yalnız koşul sağlandığında 1 artar.</li>
  <li><strong>En büyük değer</strong>, daha büyüğü görüldükçe güncellenir.</li>
  <li>Başlangıç değeri 0, puanlar negatif olamadığı için uygundur.</li>
</ul>'''),
('break ve continue', 'break ile Çıkmak', '', '''
[[py]]
sayi = 91
for bolen in range(2, sayi):
    if sayi % bolen == 0:
        print(sayi, "asal değil:", bolen, "ile bölünür")
        break
else:
    print(sayi, "asal")
[[/py]]
<ul style="margin-top:12px">
  <li><code>break</code> içinde bulunduğu döngüyü hemen bitirir. Aranan bulununca kalan turlar yapılmaz.</li>
  <li>Döngüye bağlı <code>else</code> bloğu, döngü <code>break</code> olmadan tamamlanırsa çalışır.</li>
  <li><code>else</code> burada <code>if</code> ile değil, <code>for</code> ile aynı girintidedir.</li>
</ul>'''),
('break ve continue', 'continue ile Atlamak', '', '''
[[py]]
for kat in range(11, 16):
    if kat == 13:
        continue
    print("Kat", kat)
[[/py]]
<ul style="margin-top:12px">
  <li><code>continue</code> turun kalan satırlarını atlar ve sonraki tura geçer.</li>
  <li><code>for</code> döngüsünde sıradaki öğe kendiliğinden gelir.</li>
  <li><code>while</code> döngüsünde sayacı değiştiren satır <code>continue</code> deyiminden sonra kalırsa sayaç ilerlemez ve döngü bitmez.</li>
  <li>Kısa bir <code>if</code> bloğu çoğu zaman <code>continue</code> kadar açıktır. Tek satırlık blok iki noktanın yanına yazılabilir: <code>if kat != 13: print("Kat", kat)</code></li>
</ul>'''),
('break ve continue', 'Geçerli Veri Gelene Kadar Sormak', '', '''
[[py girdi="150|-4|72"]]
while True:
    puan = int(input("Puan (0-100): "))
    if 0 <= puan <= 100:
        break
    print("Puan 0 ile 100 arasında olmalı.")
print("Kaydedildi:", puan)
[[/py]]
<ul style="margin-top:12px">
  <li><code>while True</code> koşulu hep doğrudur; döngüden yalnız <code>break</code> ile çıkılır.</li>
  <li>Bu kalıp, koşulun turun ortasında belli olduğu işlerde kullanılır: önce veri okunur, sonra karar verilir.</li>
</ul>'''),
('İç içe döngüler', 'Döngü İçinde Döngü', 'Adım adım', '''
[[iz]]
for satir in range(1, 3):  #: Dış döngü bir sonraki satıra geçer; satır kalmadıysa program biter.
    for sutun in range(1, 3):  #: İç döngü her satır için baştan başlar.
        print(satir, sutun)  #: İç blok toplam 2 × 2 = 4 kez çalışır.
[[/iz]]
<ul style="margin-top:10px">
  <li>Dış döngünün her turunda iç döngü <strong>bütün turlarını</strong> tamamlar.</li>
  <li>İç bloğun çalışma sayısı tur sayılarının çarpımıdır.</li>
  <li><code>break</code> yalnız kendi döngüsünü bitirir, dıştaki döngü sürer.</li>
</ul>'''),
('İç içe döngüler', 'Çarpım Tablosu', '', '''
[[py]]
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i * j:4}", end="")
    print()
[[/py]]
<ul style="margin-top:12px">
  <li>İç döngü bir satırı yazar. <code>end=""</code> değerlerin yan yana kalmasını sağlar.</li>
  <li><code>:4</code>, sayıyı dört karakterlik bir alana sağa yaslı yerleştirir.</li>
  <li>Boş <code>print()</code> satırı bitirir. Dış döngünün bloğundadır, her satır için bir kez çalışır.</li>
</ul>'''),
('Sonsuz döngüler', 'Döngü Neden Bitmez?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Neden</th><th>Hatalı kod</th><th>Düzeltme</th></tr></thead>
  <tbody>
    <tr><td>Sayaç değişmiyor</td><td><code>while i &lt; 5: print(i)</code></td><td>Bloğa <code>i += 1</code> eklenir.</td></tr>
    <tr><td>Sayaç ters yöne gidiyor</td><td><code>while i &gt; 0: i += 1</code></td><td><code>i -= 1</code> yazılır.</td></tr>
    <tr><td>Değer hedefi atlıyor</td><td><code>i = 1</code>, <code>while i != 10: i += 2</code></td><td><code>while i &lt; 10</code> kullanılır.</td></tr>
    <tr><td>Ondalıklı eşitlik</td><td><code>while x != 1.0: x += 0.1</code></td><td>Tam sayı sayaç kullanılır.</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>Bitmeyen program komut satırında <strong>Ctrl + C</strong> ile durdurulur.</li>
  <li>Şüpheli döngünün içine geçici bir <code>print</code> konur, koşuldaki değişkenlerin nasıl değiştiğine bakılır.</li>
</ul>'''),
('Uygulama', 'Bölümün Uygulaması: Sınav Özeti', '', '''
[[py girdi="70|85|40|-1"]]
adet = 0
toplam = 0
while True:
    puan = int(input("Puan (bitirmek için -1): "))
    if puan == -1:
        break
    adet += 1
    toplam += puan
if adet > 0:
    print(f"{adet} sınav, ortalama {toplam / adet:.1f}")
else:
    print("Puan girilmedi.")
[[/py]]'''),
('Özet', 'Özet', '', '''
<ul>
  <li><code>while</code> koşul doğru olduğu sürece, <code>for</code> bir dizideki her öğe için bir kez çalışır.</li>
  <li><code>range(a, b)</code> <code>a</code> ile başlar, <code>b</code>'den bir önceki sayıda biter.</li>
  <li>Toplam ve sayaç döngüden önce 0 ile başlatılır, döngü içinde güncellenir.</li>
  <li><code>break</code> döngüyü bitirir, <code>continue</code> sonraki tura geçer.</li>
  <li>İç içe döngüde iç blok, tur sayılarının çarpımı kadar çalışır.</li>
  <li>Sonsuz döngünün nedeni, koşulu yanlış yapacak değişikliğin gerçekleşmemesidir.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>: More Control Flow Tools, docs.python.org/3/tutorial/controlflow.html.</li>
  <li>Python Software Foundation, <em>The Python Standard Library</em>: Built-in Types (Ranges), docs.python.org/3/library/stdtypes.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Bilgisayarların en güçlü yanlarından biri, aynı işi yorulmadan ve şaşırmadan yinelemesidir. Bu bölümde bir bloğun birden çok kez çalışmasını sağlayan <code>while</code> ve <code>for</code> döngüleri anlatılır. <code>range</code> ile sayı dizileri üretilir, sayma ve toplama gibi sık kullanılan kalıplar kurulur. Ardından döngüden erken çıkma, iç içe döngüler ve bitmeyen döngülerin nedenleri incelenir.'
CIKTILAR = [
    ('Döngü kurma', 'Yinelenen bir işi <code>while</code> ya da <code>for</code> ile yazmak ve uygun olanı seçmek.'),
    ('Kalıplar', 'Döngüyle saymak, toplamak ve en büyük değeri bulmak.'),
    ('Akışı değiştirme', '<code>break</code> ile döngüden çıkmak, <code>continue</code> ile sonraki tura geçmek.'),
    ('İzleme', 'İç içe döngüleri adım adım izlemek, bitmeyen bir döngünün nedenini bulmak.'),
]
NOT = [
('while döngüsü', '''
<h3>Koşula bağlı yineleme</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 4.1</span>
<p><strong>Döngü</strong>, bir bloğun birden çok kez çalıştırılmasını sağlayan yapıdır. Bloğun her çalışmasına bir <strong>tur</strong> denir.</p></div>
<p><code>while</code> deyimi <code>if</code> gibi yazılır: koşul, iki nokta ve girintili blok. Fark, blok bittikten sonra koşula geri dönülmesidir. Aşağıdaki program, her ay 1800 TL biriktirildiğinde 10000 TL'ye kaç ayda ulaşılacağını bulur:</p>
[[py]]
birikim = 0
ay = 0
while birikim < 10000:
    birikim += 1800
    ay += 1
print(ay, "ay sonunda", birikim, "TL")
[[/py]]
<p>Koşul her turdan önce denetlenir. Doğru olduğu sürece blok yeniden çalışır; ilk kez yanlış çıktığında döngüden sonraki satıra geçilir. Beşinci turun sonunda birikim 9000 TL'dir ve koşul hâlâ doğrudur. Altıncı turdan sonra 10800 TL'ye çıkar, sonraki denetimde döngü biter. Koşul en başta yanlış olsaydı blok hiç çalışmazdı.</p>
<p>Denetim yalnız turların arasında yapılır. Koşul, bloğun ortasında yanlış hâle gelse bile o turun kalan satırları çalışır. Örnekteki <code>birikim</code> 10000'i aştıktan sonra <code>ay</code> değişkeninin bir kez daha artması bu yüzdendir.</p>
<h3>Sayaçla yineleme</h3>
<p>Döngünün kaç kez döneceği bir <strong>sayaç</strong> ile de belirlenebilir. Bu düzende üç öğe bulunur: sayaca ilk değerinin verilmesi, koşulda sınanması ve blokta değiştirilmesi.</p>
[[py]]
kalan = 3
while kalan > 0:
    print(kalan)
    kalan -= 1
print("Başla")
[[/py]]
<p>Blok üç kez çalışır, koşul ise dört kez denetlenir. Son denetimde <code>kalan</code> sıfırdır ve sonuç yanlış çıkar. Sayaca ilk değer verilmezse <code>while</code> satırı <code>NameError</code> verir. Sayaç blokta değiştirilmezse döngü bitmez; bu durum 4.6 numaralı kısımda ayrıca ele alınır.</p>
'''),
('for döngüsü ve range', '''
<h3>Bir diziyi dolaşmak</h3>
<p>Art arda sıralanan öğelerin bütününe burada <strong>dizi</strong> denir. <code>for</code> döngüsü bir dizideki öğeleri baştan sona sırayla ele alır. Her turda sıradaki öğe, <code>for</code> sözcüğünden sonra yazılan ada bağlanır. Öğeler bittiğinde döngü de biter. Bir dizgi, karakterlerden oluşan bir dizidir:</p>
[[py]]
sozcuk = "karadeniz"
sesli = 0
for harf in sozcuk:
    if harf in "aeıioöuü":
        sesli += 1
print(sozcuk, "sözcüğünde", sesli, "sesli harf var.")
[[/py]]
<h3>range ile sayı üretmek</h3>
<p>Bir işin belirli sayıda yinelenmesi gerektiğinde <code>range</code> kullanılır. <code>range(4)</code>, 0'dan başlayarak dört sayı üretir:</p>
[[py]]
for i in range(4):
    print("Tur", i)
[[/py]]
<p>Sayma 0'dan başladığı için son değer 4 değil, 3'tür. Başlangıç değeri verildiğinde o değer diziye girer, bitiş değeri yine dışarıda kalır. Üçüncü argüman adımı belirler ve negatif olabilir.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 4.1: range biçimleri.</caption>
<thead><tr><th scope="col">Yazım</th><th scope="col">Üretilen sayılar</th><th scope="col">Açıklama</th></tr></thead><tbody>
<tr><th scope="row"><code>range(5)</code></th><td>0, 1, 2, 3, 4</td><td>Yalnız bitiş verilmiştir</td></tr>
<tr><th scope="row"><code>range(2, 6)</code></th><td>2, 3, 4, 5</td><td>Başlangıç ve bitiş</td></tr>
<tr><th scope="row"><code>range(0, 10, 3)</code></th><td>0, 3, 6, 9</td><td>Başlangıç, bitiş ve adım</td></tr>
<tr><th scope="row"><code>range(5, 0, -1)</code></th><td>5, 4, 3, 2, 1</td><td>Geriye doğru</td></tr>
<tr><th scope="row"><code>range(4, 4)</code></th><td>yok</td><td>Döngü hiç çalışmaz</td></tr>
</tbody></table></div>
<p>Bitişin dışarıda kalması iki kolaylık sağlar. <code>range(n)</code> tam <code>n</code> tur sürer; <code>range(a, b)</code> ise <code>b - a</code> tur sürer. 1'den <code>n</code>'ye kadar bütün sayılar gerekiyorsa bitiş <code>n + 1</code> yazılır:</p>
[[py]]
n = 5
for i in range(1, n + 1):
    print(i, "x 7 =", i * 7)
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p><code>range</code> yazmadan bir sayıyı dolaşmaya çalışmak. Tam sayı bir dizi olmadığı için hata oluşur:</p>
[[py hata]]
for i in 5:
    print(i)
[[/py]]
<p>İletideki <em>not iterable</em> sözü, değerin öğelerinin sırayla alınamayacağını belirtir. Doğrusu <code>for i in range(5):</code> yazmaktır.</p></div>
<h3>Hangi döngü seçilmeli?</h3>
<p>Tur sayısı baştan belliyse ya da bir dizi dolaşılacaksa <code>for</code> uygundur. Başlangıç, sınır ve adım tek satırda toplandığı için sayacı artırmayı unutmak gibi hatalar oluşmaz. Turların ne kadar süreceği döngü sırasında ortaya çıkan bir koşula bağlıysa <code>while</code> kullanılır. Hedefe ulaşana kadar biriktirmek ya da kullanıcı çıkana kadar komut okumak bu türden işlerdir.</p>
<p>Aşağıdaki iki döngü aynı sayıları yazar. <code>while</code> ile kurulan döngüde sayacın üç işi üç ayrı satıra dağılmıştır, <code>for</code> ile kurulanda hepsi <code>range</code> içindedir. Sayılar <code>end=" "</code> ile yan yana yazılır, döngüden sonraki boş <code>print()</code> satırı bitirir:</p>
[[py]]
i = 2
while i < 11:
    print(i, end=" ")
    i += 4
print()

for i in range(2, 11, 4):
    print(i, end=" ")
print()
[[/py]]
<p><code>for</code> döngüsünde değişkene blok içinde yeni bir değer atamak tur sayısını değiştirmez. Sonraki turda <code>range</code> sıradaki sayıyı verir ve atanan değer kaybolur. Adımın döngü sırasında değişmesi gerekiyorsa <code>while</code> seçilir.</p>
'''),
('Sayma ve toplama kalıpları', '''
<h3>Toplam</h3>
<p>Döngülerin büyük bölümü birkaç kalıptan birine uyar. En yaygını toplam kalıbıdır: toplam döngüden önce 0 yapılır, her turda bir değer eklenir, sonuç döngüden sonra kullanılır.</p>
[[py]]
toplam = 0
for i in range(1, 101):
    toplam += i
print(toplam)
[[/py]]
<p>Sonuç, 100 × 101 / 2 formülünden elde edilen 5050 ile aynıdır. Çarpım kalıbında ise başlangıç değeri 1 olur. 1'den <code>n</code>'ye kadar olan tam sayıların çarpımı, yani faktöriyel (<code>n!</code>) buna örnektir:</p>
[[py]]
n = 10
carpim = 1
for i in range(2, n + 1):
    carpim *= i
print(f"{n}! = {carpim}")
[[/py]]
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Başlatma satırını döngünün içine yazmak. Toplam her turda sıfırlanır, geriye yalnız son değer kalır:</p>
[[py]]
for i in range(1, 5):
    toplam = 0
    toplam += i
print(toplam)
[[/py]]
<p>Beklenen sonuç 10'dur. <code>toplam = 0</code> satırı <code>for</code> satırından önce bulunmalıdır.</p></div>
<h3>Sayaç ve en büyük değer</h3>
<p>Sayaç kalıbında her değer değil, yalnız koşulu sağlayan değerler için 1 eklenir. En büyük değeri bulurken o ana kadar görülen en büyük değer saklanır ve daha büyüğü geldikçe güncellenir. Kalıplar aynı döngüde birlikte kullanılabilir:</p>
[[py girdi="64|91|47"]]
gecen = 0
en_yuksek = 0
for sira in range(1, 4):
    puan = int(input(f"{sira}. puan: "))
    if puan >= 50:
        gecen += 1
    if puan > en_yuksek:
        en_yuksek = puan
print("Geçen:", gecen, "- En yüksek:", en_yuksek)
[[/py]]
<p>En yüksek puanın 0 ile başlatılması, puanlar negatif olamadığı için doğrudur. Hava sıcaklığı gibi negatif olabilen değerlerde bu seçim yanlış sonuç verebilir: bütün sıcaklıklar sıfırın altındaysa program en yüksek değeri 0 bulur. Bu durumda ilk okunan değerle başlamak gerekir; Bölüm 3'ün Kendini dene kısmındaki en büyük sayı programı da böyle yazılmıştır.</p>
'''),
('break ve continue', '''
<h3>Döngüden erken çıkmak</h3>
<p><code>break</code> deyimi, içinde bulunduğu döngüyü o anda bitirir. Aranan şey bulunduğunda kalan turların yapılmasına gerek yoktur. Aşağıdaki program bir sayının 1'den büyük en küçük bölenini arar:</p>
[[py]]
sayi = 91
for bolen in range(2, sayi + 1):
    if sayi % bolen == 0:
        break
print("En küçük bölen:", bolen)
[[/py]]
<p>Döngü 7'ye gelindiğinde biter. <code>for</code> değişkeni döngüden sonra da son değerini korur, sonuç bu sayede yazılabilir.</p>
<p>Koşulu baştan yazmanın zor olduğu işlerde <code>while True</code> ile kurulan döngüden <code>break</code> ile çıkılır. Kullanıcıdan geçerli bir değer gelene kadar sormak bunun yaygın örneğidir. Önce değer okunmalı, sonra uygun olup olmadığına bakılmalıdır:</p>
[[py girdi="150|-4|72"]]
while True:
    puan = int(input("Puan (0-100): "))
    if 0 <= puan <= 100:
        break
    print("Puan 0 ile 100 arasında olmalı.")
print("Kaydedildi:", puan)
[[/py]]
<h3>Bir turu atlamak</h3>
<p><code>continue</code> döngüyü bitirmez; o turun kalan satırlarını atlayıp sonraki tura geçer. Aşağıdaki programda 3'ün katları yazılmaz:</p>
[[py]]
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()
[[/py]]
<p><code>while</code> döngüsünde <code>continue</code> kullanılırken dikkat edilmelidir. Sayacı değiştiren satır atlanan bölümde kalırsa sayaç aynı değerde takılır ve döngü bitmez.</p>
<h3>Döngüye bağlı else</h3>
<p>Python'da <code>for</code> ya da <code>while</code> döngüsünün sonuna bir <code>else</code> bloğu eklenebilir. Bu blok, döngü <code>break</code> ile kesilmeden tamamlandığında çalışır. Bir arama sonuçsuz kaldığında yapılacak iş için uygundur.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 4.1: Asal sayı denetimi</span>
<p>1'den büyük bir tam sayı, yalnız 1'e ve kendisine bölünüyorsa asaldır. Program 2'den başlayarak bölen arar:</p>
[[py girdi="97"]]
sayi = int(input("Sayı: "))
for bolen in range(2, sayi):
    if sayi % bolen == 0:
        print(sayi, "asal değil:", bolen, "ile bölünür")
        break
else:
    print(sayi, "asal")
[[/py]]
<p><code>else</code> satırının girintisi <code>if</code> ile değil, <code>for</code> ile aynıdır. Yanlışlıkla içeri alınırsa bölmeyen her sayı için <code>asal</code> yazılır. Program 2 ve üstündeki sayılar için doğrudur; 1 girildiğinde döngü hiç çalışmaz ve sonuç yanlış olur. Sayının karekökünden büyük bölenleri denemek de gerekmez; bu iyileştirme Kendini dene kısmındaki sorulardan biridir.</p></div>
'''),
('İç içe döngüler', '''
<p>Bir döngünün bloğunda başka bir döngü bulunabilir. Dış döngünün her turunda iç döngü baştan başlar ve bütün turlarını tamamlar:</p>
[[py]]
for satir in range(1, 3):
    for sutun in range(1, 4):
        print("satır", satir, "sütun", sutun)
[[/py]]
<p>Dış döngü 2, iç döngü 3 tur sürdüğü için iç blok 2 × 3 = 6 kez çalışır. Tur sayıları büyüdükçe bu çarpım hızla artar: bin turluk iki iç içe döngüde blok bir milyon kez çalışır. Çıktının sırası da döngülerin görevini gösterir: <code>sutun</code> her satırda değişirken <code>satir</code> ancak iç döngü tamamlandığında bir artar.</p>
<h3>Satır ve sütunlarla çalışmak</h3>
<p>İç içe döngüler tablo ve şekil yazdırmada sık kullanılır. Dış döngü satırları, iç döngü satırdaki öğeleri belirler:</p>
[[py]]
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i * j:4}", end="")
    print()
[[/py]]
<p><code>end=""</code>, sayıların alt alta yazılmasını önler. f-dizgisindeki <code>:4</code>, sayıyı dört karakterlik bir alana sağa yaslı yerleştirir; sütunlar bu sayede hizalanır. İç döngüden sonraki boş <code>print()</code> satırı bitirir.</p>
<p>İç döngünün tur sayısı dış döngünün değişkenine bağlı olabilir. Aşağıda birinci satırda bir, ikinci satırda iki yıldız bulunur ve bu artış sürer:</p>
[[py]]
for satir in range(1, 5):
    for _ in range(satir):
        print("*", end=" ")
    print()
[[/py]]
<p>Döngü değişkeninin değeri kullanılmıyorsa ad olarak alt çizgi yazmak yaygın bir gelenektir.</p>
<p><code>break</code> ve <code>continue</code> yalnız içinde bulundukları en yakın döngüyü etkiler. İç döngüdeki bir <code>break</code>, dış döngünün sonraki turuna engel olmaz:</p>
[[py]]
for n in range(20, 25):
    for bolen in range(2, n):
        if n % bolen == 0:
            print(n, "->", bolen)
            break
    else:
        print(n, "asal")
[[/py]]
'''),
('Sonsuz döngüler ve sınır hataları', '''
<h3>Bitmeyen döngü</h3>
<p>Koşulu hiçbir zaman yanlış olmayan döngüye <strong>sonsuz döngü</strong> denir. <code>while True</code> bilerek yazılmış bir örnektir ve <code>break</code> ile sonlanır. İstenmeden ortaya çıkan sonsuz döngüde ise program yanıt vermez ya da aynı satırı durmadan yazar. En sık görülen neden, sayacın değişmemesidir. Aşağıdaki parça çalıştırıldığında 1 sayısını sonsuza kadar yazar:</p>
<pre class="nt-code"><code>i = 1
while i &lt;= 5:
    print(i)
i += 1</code></pre>
<p>Artırma satırı bloğun dışında kaldığı için ona hiç sıra gelmez. Dört boşluk içeri alınması yeterlidir.</p>
<p>İkinci neden, sayacın hedefi atlamasıdır. 1'den başlayıp ikişer artan bir sayaç 9'dan 11'e geçer, <code>while i != 10</code> koşulu hep doğru kalır. Sınırları <code>!=</code> yerine <code>&lt;</code> ya da <code>&lt;=</code> ile yazmak bu tuzağı ortadan kaldırır.</p>
<p>Ondalıklı sayılarda da aynı sorun yaşanır. Bölüm 2'de görüldüğü gibi 0.1 tam olarak saklanmaz, on kez toplandığında 1.0 elde edilmez:</p>
[[py]]
x = 0.0
for i in range(10):
    x += 0.1
print(x)
print(x == 1.0)
[[/py]]
<p><code>while x != 1.0</code> koşuluyla yazılan bir döngü bu nedenle durmaz. Turlar bir tam sayıyla sayılıp ondalıklı değer ondan hesaplanırsa, örneğin <code>i / 10</code> biçiminde, hem döngü biter hem de hatalar birikmez.</p>
<p>Komut satırında çalışan bir program <strong>Ctrl + C</strong> ile durdurulur; Python bu durumda <code>KeyboardInterrupt</code> iletisini gösterir. Notların web sayfasında aynı işi <strong>Durdur</strong> düğmesi görür. Döngünün neden bitmediğini anlamak için bloğun içine geçici bir <code>print</code> eklenip koşuldaki değişkenlerin her turda nasıl değiştiğine bakılır.</p>
<h3>Bir eksik ya da bir fazla tur</h3>
<p>Döngü hatalarının bir bölümü tur sayısının bir eksik ya da bir fazla olmasından kaynaklanır. <code>range(1, 10)</code> yazıldığında 10'un dahil olduğu sanılabilir. <code>&lt;</code> ile <code>&lt;=</code> karıştırıldığında da aynı durum oluşur. Program çalıştığı ve makul görünen bir sonuç verdiği için bu tür hatalar gözden kaçabilir. Bulmanın yolu, küçük değerlerle denemektir. Döngünün ilk ve son turunda değişkenlerin aldığı değerler yazılır ve elle hesaplananla karşılaştırılır.</p>
<h3>Uygulama: sınav özeti</h3>
<p>Aşağıdaki program kaç puan girileceğini önceden bilmez. Kullanıcı -1 yazana kadar okur, ardından ortalamayı ve en yüksek puanı verir:</p>
[[py girdi="70|85|40|-1"]]
adet = 0
toplam = 0
en_yuksek = 0
while True:
    puan = int(input("Puan (bitirmek için -1): "))
    if puan == -1:
        break
    if puan < 0 or puan > 100:
        print("Geçersiz puan atlandı.")
        continue
    adet += 1
    toplam += puan
    if puan > en_yuksek:
        en_yuksek = puan

if adet > 0:
    print(f"{adet} sınav, ortalama {toplam / adet:.1f}")
    print("En yüksek:", en_yuksek)
else:
    print("Puan girilmedi.")
[[/py]]
<p>Sayaç, toplam ve en büyük değer kalıpları tek döngüde birleşmiştir. -1 bir puan olamayacağı için bitiş işareti olarak seçilmiştir. Son kısımdaki <code>if</code>, hiç puan girilmediğinde sıfıra bölmeyi önler.</p>
'''),
('Özet', '''
<ul>
<li><code>while</code>, koşulu her turdan önce denetler ve koşul doğru olduğu sürece bloğu yineler.</li>
<li><code>for</code>, bir dizideki öğeleri sırayla ele alır. Tur sayısı belli olan işlerde <code>range</code> ile birlikte kullanılır.</li>
<li><code>range(a, b, adım)</code> başlangıcı içerir, bitişi içermez.</li>
<li>Toplam 0, çarpım 1 ile başlatılır; başlatma satırı döngünün dışındadır.</li>
<li><code>break</code> en yakın döngüyü bitirir, <code>continue</code> turun kalanını atlar.</li>
<li>Döngünün <code>else</code> bloğu, <code>break</code> çalışmadığında yürütülür.</li>
<li>İç içe döngülerde iç bloğun çalışma sayısı tur sayılarının çarpımıdır.</li>
<li>Sonsuz döngü çoğunlukla sayacın değişmemesinden ya da hedefi atlamasından kaynaklanır.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\nfor i in range(10, 0, -3):\n    print(i, end=" ")\nprint()\n[[/py]]',
 '<p>Çıktı <code>10 7 4 1</code> olur. Sıradaki değer -2\'dir ve bitiş değeri 0\'ın ötesinde kaldığı için üretilmez.</p>'),
('<p>Girilen pozitif bir tam sayının basamak sayısı döngüyle nasıl bulunur?</p>',
 '[[py girdi="40725"]]\nn = int(input("Sayı: "))\nbasamak = 0\nwhile n > 0:\n    n //= 10\n    basamak += 1\nprint("Basamak sayısı:", basamak)\n[[/py]]<p>Her turda son basamak atılır; sayı 0 olana kadar geçen tur sayısı basamak sayısını verir. Kaç tur gerektiği baştan bilinmediği için <code>while</code> uygundur.</p>'),
('<p>1 ile 50 arasında hem 4\'e hem 6\'ya bölünen sayıların toplamı nasıl bulunur?</p>',
 '[[py]]\ntoplam = 0\nfor i in range(1, 51):\n    if i % 4 == 0 and i % 6 == 0:\n        toplam += i\nprint(toplam)\n[[/py]]<p>Koşulu sağlayan sayılar 12, 24, 36 ve 48\'dir.</p>'),
('<p>Asal sayı denetiminde neden yalnız karesi sayıyı aşmayan bölenleri denemek yeterlidir? Döngü buna göre nasıl yazılır?</p>',
 '<p>Sayı iki çarpana ayrılıyorsa çarpanlardan en az biri karekökten büyük değildir. Bu küçük çarpan bulunamadıysa büyüğü de yoktur.</p>[[py]]\nsayi = 9973\nbolen = 2\nwhile bolen * bolen <= sayi:\n    if sayi % bolen == 0:\n        print(sayi, "asal değil")\n        break\n    bolen += 1\nelse:\n    print(sayi, "asal")\n    print("Denenen son bölen:", bolen - 1)\n[[/py]]<p>Binlerce tur yerine yüzden az tur yeterli olur.</p>'),
('<p>Aşağıdaki parça neden hiç bitmez?</p><pre class="nt-code"><code>i = 0\nwhile i &lt; 5:\n    if i == 2:\n        continue\n    print(i)\n    i += 1</code></pre>',
 '<p><code>i</code> 2 olduğunda <code>continue</code> artırma satırını atlar. <code>i</code> 2 olarak kalır ve aynı tur sonsuza kadar yinelenir. <code>for i in range(5)</code> kullanıldığında sorun ortadan kalkar, çünkü sıradaki değer kendiliğinden gelir.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, More Control Flow Tools, <a href="https://docs.python.org/3/tutorial/controlflow.html">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, Built-in Types, <a href="https://docs.python.org/3/library/stdtypes.html#ranges">docs.python.org/3/library/stdtypes.html#ranges</a>: <code>range</code>.',
    'Python Software Foundation, <em>The Python Language Reference</em>, Compound Statements, <a href="https://docs.python.org/3/reference/compound_stmts.html">docs.python.org/3/reference/compound_stmts.html</a>: <code>while</code>, <code>for</code> ve döngüye bağlı <code>else</code>.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

W, R, T, B, N, S = 'while', 'for ve range', 'Sayma ve toplama', 'break ve continue', 'İç içe döngüler', 'Sonsuz döngüler'
SORULAR = [
dict(tur='iz', konu=W, ad='İkiye Bölmek', soru='<p class="dsq-q">Döngü kaç tur sürer? Her adımdan sonra değerler nedir?</p>',
     kod='[[iz]]\nn = 13  #: Başlangıç değeri 13.\ntur = 0  #: Henüz tur yapılmadı.\nwhile n > 1:  #: <code>n</code> 1\'den büyük olduğu sürece sürer.\n    n = n // 2  #: Yarısı alınır, kesirli kısım atılır.\n    tur += 1  #: Tur sayısı 1 artar.\nprint(tur)  #: 13, 6, 3, 1: üç tur.\n[[/iz]]'),
dict(tur='mc', konu=W, ad='Koşulun Denetimi', soru='<p class="dsq-q">Bir <code>while</code> döngüsünün bloğu 6 kez çalışmış ve döngü koşul yanlış olduğu için bitmiştir. Koşul kaç kez denetlenmiştir?</p>',
     sik=['5', '6', '7', '12'], dogru=2,
     neden='Koşul her turdan önce bir kez, son olarak da yanlış çıktığı denetimde sınanır: 6 + 1 = 7.'),
dict(tur='klasik', konu=W, ad='Kâğıt Katlama', yan=True, soru='<p class="dsq-q">0.1 mm kalınlığındaki bir kâğıdın kalınlığı her katlamada iki katına çıkar. İstenildiği kadar katlanabilseydi kalınlığı kaçıncı katlamada 8849 metreyi, yani Everest\'in yüksekliğini aşardı? Bunu bulan bir program yazın.</p>',
     cevap='[[py]]\nkalinlik = 0.1\nkatlama = 0\nwhile kalinlik <= 8849 * 1000:\n    kalinlik *= 2\n    katlama += 1\nprint("Katlama sayısı:", katlama)\n[[/py]]<p>Tur sayısı baştan bilinmediği için <code>while</code> uygundur. Karşılaştırmanın iki yanı da milimetre olmalıdır; metre 1000 ile çarpılır.</p>'),
dict(tur='mc', konu=R, ad='range Sınırları', soru='<p class="dsq-q"><code>range(3, 12, 4)</code> hangi sayıları üretir?</p>',
     sik=['3, 7, 11', '3, 7, 11, 15', '4, 8, 12', '3, 4, 5, 6'], dogru=0,
     neden='3 ile başlanır, her adımda 4 eklenir ve 12\'ye ulaşmadan durulur.'),
dict(tur='kod', konu=R, ad='Dizgi Üzerinde Döngü', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nsonuc = ""\nfor harf in "liman":\n    sonuc = harf + sonuc\nprint(sonuc)\n[[/py]]',
     cevap='<pre>namil</pre><p>Her harf, o ana kadarki metnin <strong>önüne</strong> eklenir: <code>l</code>, <code>il</code>, <code>mil</code>, <code>amil</code>, <code>namil</code>. Böylece dizgi ters çevrilmiş olur.</p>'),
dict(tur='klasik', konu=T, ad='Yanlış Toplam', yan=True, soru='<p class="dsq-q">Program 1\'den 10\'a kadar olan sayıların toplamını, yani 55\'i yazmalıdır. Hata nerededir?</p>[[py]]\ntoplam = 0\nfor i in range(1, 10):\n    toplam += i\nprint(toplam)\n[[/py]]',
     cevap='<p><code>range(1, 10)</code> 9\'da biter, 10 toplama girmez. Bitiş değeri bir artırılmalıdır:</p><pre>for i in range(1, 11):</pre><p>Sonucun beklenenden tam 10 eksik olması, son turun yapılmadığını gösterir.</p>'),
dict(tur='klasik', konu=T, ad='Çift Rakamları Saymak', yan=True, soru='<p class="dsq-q">8461357 sayısında kaç çift rakam bulunduğunu sayan program nasıl yazılır?</p>',
     cevap='[[py]]\ncift = 0\nfor rakam in "8461357":\n    if int(rakam) % 2 == 0:\n        cift += 1\nprint("Çift rakam:", cift)\n[[/py]]<p>Sayı dizgi olarak yazıldığında <code>for</code> rakamları tek tek verir. Her rakam bir metin olduğu için <code>int</code> ile çevrilir.</p>'),
dict(tur='klasik', konu=T, ad='En Soğuk Gün', yan=True, soru='<p class="dsq-q">Üç günün sıcaklığını okuyup en düşüğünü yazan bir program yazın. Sıcaklıklar negatif olabilir. En düşük değer 0 ile başlatılırsa ne olur?</p>',
     cevap='[[py girdi="7|4|9"]]\nen_dusuk = int(input("1. gün: "))\nfor gun in range(2, 4):\n    derece = int(input(f"{gun}. gün: "))\n    if derece < en_dusuk:\n        en_dusuk = derece\nprint("En düşük:", en_dusuk)\n[[/py]]<p>İlk değer döngüden önce okunur, öteki iki değer onunla karşılaştırılır. 0 ile başlanırsa 7, 4 ve 9 için sonuç 0 çıkar; bu sıcaklık hiç girilmemiştir.</p>'),
dict(tur='kod', konu=B, ad='break ve continue', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nfor i in range(1, 10):\n    if i == 3:\n        continue\n    if i == 6:\n        break\n    print(i, end=" ")\nprint("bitti")\n[[/py]]',
     cevap='<pre>1 2 4 5 bitti</pre><ul><li>3 için turun kalanı atlanır, döngü sürer.</li><li>6 olduğunda döngü biter; 7, 8 ve 9\'a sıra gelmez.</li></ul>'),
dict(tur='klasik', konu=B, ad='Erken Verilen Karar', yan=True, soru='<p class="dsq-q">Metinde 7 rakamı vardır, ancak program <code>Yok</code> yazar. Hata nerededir?</p>[[py]]\nfor rakam in "20726":\n    if rakam == "7":\n        print("Var")\n        break\n    else:\n        print("Yok")\n        break\n[[/py]]',
     cevap='<p>İlk rakam 7 değildir; <code>else</code> bloğu çalışır ve döngü biter. Öteki rakamlara bakılmaz.</p><p><code>Yok</code> kararı, bütün rakamlar denendikten sonra verilebilir. Bunun için <code>else</code> döngüye bağlanır:</p><pre>for rakam in "20726":\n    if rakam == "7":\n        print("Var")\n        break\nelse:\n    print("Yok")</pre>'),
dict(tur='mc', konu=B, ad='Döngünün else Bloğu', soru='<p class="dsq-q">Bir <code>for</code> döngüsüne bağlı <code>else</code> bloğu ne zaman çalışır?</p>',
     sik=['Döngüdeki son <code>if</code> koşulu yanlış olduğunda', 'Döngü <code>break</code> ile kesildiğinde', 'Dizide yinelenen bir öğe bulunduğunda', 'Döngü <code>break</code> olmadan bittiğinde'], dogru=3,
     neden='Blok, bütün öğeler dolaşılıp döngü olağan biçimde tamamlandığında çalışır. Arama sonuçsuz kaldığında yapılacak iş buraya yazılır.'),
dict(tur='mc', konu=N, ad='İç Bloğun Sayısı', soru='<p class="dsq-q">Dış döngü <code>range(4)</code>, iç döngü <code>range(1, 6)</code> üzerindedir. İç blok kaç kez çalışır?</p>',
     sik=['9', '20', '24', '30'], dogru=1,
     neden='Dış döngü 4 tur, iç döngü her seferinde 5 tur sürer: 4 × 5 = 20.'),
dict(tur='kod', konu=N, ad='Rakam Üçgeni', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nfor i in range(1, 4):\n    for j in range(1, i + 1):\n        print(j, end="")\n    print()\n[[/py]]',
     cevap='<pre>1\n12\n123</pre><p>İç döngü <code>i</code>. satırda 1\'den <code>i</code>\'ye kadar sayar. Boş <code>print()</code> her satırın sonunda bir kez çalışır.</p>'),
dict(tur='iz', konu=N, ad='İç Döngüdeki break', soru='<p class="dsq-q"><code>break</code> hangi döngüyü bitirir? Program hangi satırları yazar?</p>',
     kod='[[iz]]\nfor i in range(1, 4):  #: Dış döngü sıradaki değere geçer; değer kalmadıysa program biter.\n    for j in range(1, 4):  #: İç döngüde sıradaki <code>j</code> alınır.\n        if j == i:  #: İki değer eşit mi?\n            break  #: Yalnız iç döngü biter, dış döngü sürer.\n        print(i, j)  #: Buraya yalnız <code>j</code>, <code>i</code>\'den küçükken gelinir.\n[[/iz]]'),
dict(tur='klasik', konu=S, ad='Bitmeyen Döngü', yan=True, soru='<p class="dsq-q">Aşağıdaki parça 100\'ü aşana kadar üçer artmak için yazılmıştır, ancak durmaz. Neden?</p><pre class="is-tight">i = 0\nwhile i != 100:\n    i += 3\nprint(i)</pre>',
     cevap='<p><code>i</code> yalnız 3\'ün katlarını alır; 99\'dan 102\'ye geçer ve hiçbir zaman 100 olmaz. Koşul hep doğru kalır.</p><p>Sınır, eşitlikle değil sırayla yazılmalıdır:</p><pre>while i &lt;= 100:</pre><p>Bu durumda döngü 102\'de biter.</p>'),
]
