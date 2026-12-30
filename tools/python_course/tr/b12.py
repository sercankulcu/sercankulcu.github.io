OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 12 sunumu: özyineleme ve çağrı yığını, doğrusal ve ikili arama, basit sıralama yöntemleri ve çalışma süresinin büyümesi.',
    'not': 'Python ile Programlama dersi Bölüm 12 ders notu: özyineli fonksiyonlar, çağrı yığını, arama ve sıralama algoritmaları, adım sayma ve O gösterimi.',
    'soru': 'Python ile Programlama dersi Bölüm 12 çalışma soruları: temel durum, ikili arama, seçmeli sıralama ve adım sayısı üzerine cevaplı sorular.',
}
KONULAR = ['Özyineleme', 'Çağrı yığını', 'Arama', 'Sıralama', 'Çalışma süresi']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Özyineleme</strong><p>Kendini çağıran fonksiyon yazmak, temel durumu belirlemek ve çağrı yığınını izlemek.</p></div>
  <div class="ds-deck__card"><strong>Arama</strong><p>Doğrusal ve ikili aramayı yazmak, ikisinin adım sayılarını karşılaştırmak.</p></div>
  <div class="ds-deck__card"><strong>Sıralama</strong><p>Seçmeli, eklemeli ve birleştirmeli sıralamanın nasıl çalıştığını açıklamak.</p></div>
  <div class="ds-deck__card"><strong>Çalışma süresi</strong><p>Adım sayısının girdi büyüklüğüyle nasıl arttığını belirlemek.</p></div>
</div>'''),
('Özyineleme', 'Özyineli Fonksiyon', '', '''
[[py]]
def faktoriyel(n):
    if n == 0:                       # temel durum
        return 1
    return n * faktoriyel(n - 1)     # özyineli durum

print(faktoriyel(5))
[[/py]]
<ul style="margin-top:12px">
  <li>Kendini çağıran fonksiyona <strong>özyineli</strong> fonksiyon denir.</li>
  <li>5! = 5 × 4! olduğundan problem, aynı problemin daha küçüğüne indirgenir.</li>
  <li><strong>Temel durum</strong> yeni bir çağrı yapmadan yanıt verir ve zinciri bitirir.</li>
  <li>Her çağrı temel duruma yaklaşmalıdır; burada <code>n</code> birer azalır.</li>
  <li>Temel duruma ulaşılamazsa <code>RecursionError</code> oluşur.</li>
</ul>'''),
('Çağrı yığını', 'Çağrılar Üst Üste Birikir', 'Adım adım', '''
[[iz]]
def faktoriyel(n):  #: Fonksiyon tanımlanır, henüz çalışmaz.
    if n == 0:  #: Bu çağrının <code>n</code> değeri temel durum mu?
        return 1  #: Temel durum: yeni çağrı yapılmaz, 1 döner.
    onceki = faktoriyel(n - 1)  #: Bu çağrı bekler, yığına yenisi eklenir.
    return n * onceki  #: Beklenen sonuç geldi; çarpılıp geri verilir.

sonuc = faktoriyel(3)  #: İlk çağrı yapılır.
print(sonuc)  #: Yığında yalnız ana program kalmıştır.
[[/iz]]'''),
('Çağrı yığını', 'İniş ve Dönüş', '', '''
[[py]]
def say(n):
    if n == 0:
        return              # değer yok, çağrı biter
    print("giriş", n)
    say(n - 1)
    print("çıkış", n)

say(3)
[[/py]]
<ul style="margin-top:12px">
  <li>Python her çağrının yerel değişkenlerini ve döneceği yeri <strong>çağrı yığınında</strong> tutar.</li>
  <li>Son yapılan çağrı ilk biter; <code>çıkış</code> satırları bu yüzden ters sıradadır.</li>
</ul>'''),
('Özyineleme', 'İç İçe Veride Özyineleme', '', '''
[[py]]
def boyut(klasor):
    toplam = 0
    for deger in klasor.values():
        if isinstance(deger, dict):
            toplam += boyut(deger)       # alt klasör
        else:
            toplam += deger              # dosya
    return toplam

ders = {"not.txt": 4, "odev": {"o1.py": 2, "eski": {"o0.py": 1}}}
print(boyut(ders), "KB")
[[/py]]
<ul style="margin-top:12px">
  <li>Alt klasör de bir klasördür; aynı fonksiyon onun için de çalışır.</li>
  <li>Kaç düzey olduğu önceden bilinmediğinden döngüyle yazmak daha zordur.</li>
  <li>Bir sayıya kadar toplama gibi düz işlerde döngü daha uygundur.</li>
</ul>'''),
('Özyineleme', 'Aynı Hesabın Yinelenmesi', '', '''
[[py]]
cagrilar = []

def fib(n):
    cagrilar.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

for n in [5, 10, 20]:
    cagrilar.clear()
    print(n, fib(n), len(cagrilar))
[[/py]]
<ul style="margin-top:12px">
  <li>Son sütun çağrı sayısıdır. <code>fib(20)</code> için 21.891 çağrı yapılır.</li>
  <li>Aynı değerler yeniden hesaplanır: <code>fib(5)</code> içinde <code>fib(2)</code> üç kez çağrılır.</li>
  <li>Bulunan sonuçlar bir sözlükte saklanırsa her değer bir kez hesaplanır.</li>
</ul>'''),
('Özyineleme', 'Sonuçları Saklamak', '', '''
[[py]]
from functools import cache

cagrilar = []

@cache
def fib(n):
    cagrilar.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(50), len(cagrilar))
[[/py]]
<ul style="margin-top:12px">
  <li><code>@cache</code> süsleyicisi bulunan sonuçları saklar; aynı argüman yeniden gelirse saklanan sonuç döner. Bu yönteme <strong>sonuç saklama</strong> (<span lang="en">memoization</span>) denir.</li>
  <li>51 çağrı yeterli olur; saklama yapılmasaydı yaklaşık 40 milyar çağrı gerekirdi.</li>
  <li>Yalnız aynı argümana hep aynı sonucu veren fonksiyonlarda kullanılır.</li>
</ul>'''),
('Arama', 'Doğrusal Arama', '', '''
[[py]]
def dogrusal_ara(liste, aranan):
    for i in range(len(liste)):
        if liste[i] == aranan:
            return i
    return -1

numaralar = [46, 8, 29, 3, 17]
print(dogrusal_ara(numaralar, 29))
print(dogrusal_ara(numaralar, 50))
[[/py]]
<ul style="margin-top:12px">
  <li>Öğelere baştan sona sırayla bakılır; listenin sıralı olması gerekmez.</li>
  <li>Aranan değer yoksa <code>n</code> öğenin hepsine bakılır.</li>
  <li>Listelerde <code>in</code> işleci ve <code>index</code> metodu da bu yolla arar.</li>
</ul>'''),
('Arama', 'İkili Arama', '', '''
[[py]]
def ikili_ara(liste, aranan):
    sol, sag = 0, len(liste) - 1
    while sol <= sag:
        orta = (sol + sag) // 2
        if liste[orta] == aranan:
            return orta
        if liste[orta] < aranan:
            sol = orta + 1
        else:
            sag = orta - 1
    return -1

print(ikili_ara([3, 8, 12, 17, 21, 29, 34, 40, 46], 29))
[[/py]]
<ul style="margin-top:10px">
  <li>Yalnız <strong>sıralı</strong> listede çalışır.</li>
  <li>Her adımda ortadaki öğeye bakılır ve aralığın yarısı elenir.</li>
</ul>'''),
('Arama', 'Aralık Nasıl Daralır?', '', '''
<p><code>[3, 8, 12, 17, 21, 29, 34, 40, 46]</code> listesinde 29 aranır.</p>
<table class="ds-deck__table">
  <thead><tr><th>Adım</th><th>sol</th><th>sag</th><th>orta</th><th>liste[orta]</th><th>Sonuç</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>0</td><td>8</td><td>4</td><td>21</td><td>21 &lt; 29, sağ yarı kalır</td></tr>
    <tr><td>2</td><td>5</td><td>8</td><td>6</td><td>34</td><td>34 &gt; 29, sol yarı kalır</td></tr>
    <tr><td>3</td><td>5</td><td>5</td><td>5</td><td>29</td><td>bulundu, dizin 5</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Dokuz öğeli listede en çok dört adım gerekir.</li>
  <li>Liste iki katına çıktığında en kötü durumdaki adım sayısı yalnız bir artar.</li>
  <li>Bir milyon öğede en çok 20 adım yapılır; doğrusal aramada bu sayı bir milyondur.</li>
</ul>'''),
('Sıralama', 'Seçmeli Sıralama', '', '''
[[py]]
def secmeli_sirala(a):
    for i in range(len(a) - 1):
        en_kucuk = i
        for j in range(i + 1, len(a)):
            if a[j] < a[en_kucuk]:
                en_kucuk = j
        a[i], a[en_kucuk] = a[en_kucuk], a[i]
        print(a)

secmeli_sirala([29, 10, 14, 37, 13])
[[/py]]
<ul style="margin-top:10px">
  <li>Kalan kısmın en küçüğü bulunur ve sıradaki yere alınır.</li>
  <li>Karşılaştırma sayısı her listede aynıdır: n(n − 1) / 2.</li>
</ul>'''),
('Sıralama', 'Eklemeli Sıralama', '', '''
[[py]]
def eklemeli_sirala(a):
    for i in range(1, len(a)):
        deger = a[i]
        j = i
        while j > 0 and a[j - 1] > deger:
            a[j] = a[j - 1]        # büyük öğe sağa kayar
            j -= 1
        a[j] = deger
        print(a)

eklemeli_sirala([29, 10, 14, 37, 13])
[[/py]]
<ul style="margin-top:10px">
  <li>Sıradaki öğe, soldaki sıralı kısımda kendi yerine yerleştirilir.</li>
  <li>Neredeyse sıralı listede çok az iş yapar.</li>
</ul>'''),
('Sıralama', 'Birleştirmeli Sıralama', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Aşama</th><th>Listeler</th></tr></thead>
  <tbody>
    <tr><td>Başlangıç</td><td><code>[29, 10, 37, 14]</code></td></tr>
    <tr><td>Bölme</td><td><code>[29, 10]</code> &nbsp; <code>[37, 14]</code></td></tr>
    <tr><td>Bölme</td><td><code>[29]</code> &nbsp; <code>[10]</code> &nbsp; <code>[37]</code> &nbsp; <code>[14]</code></td></tr>
    <tr><td>Birleştirme</td><td><code>[10, 29]</code> &nbsp; <code>[14, 37]</code></td></tr>
    <tr><td>Birleştirme</td><td><code>[10, 14, 29, 37]</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>Liste ikiye bölünür, iki yarı özyineli olarak sıralanır, sonra birleştirilir.</li>
  <li>Temel durum, en çok bir öğesi olan listedir; böyle bir liste zaten sıralıdır.</li>
  <li>Büyük listelerde seçmeli ve eklemeli sıralamadan çok daha az adım yapar.</li>
  <li>Uygulamada <code>sorted</code> ve <code>list.sort</code> kullanılır; onlar da sıralı parçaları birleştirir.</li>
</ul>'''),
('Çalışma süresi', 'Süre Yerine Adım Saymak', '', '''
[[py]]
def yariya_bolme(n):
    adim = 0
    while n > 0:
        n //= 2
        adim += 1
    return adim

def ic_ice(n):
    adim = 0
    for i in range(n):
        for j in range(i + 1, n):
            adim += 1
    return adim

for n in [10, 100, 1000]:
    print(n, yariya_bolme(n), ic_ice(n))
[[/py]]
<p style="margin-top:8px">Geçen süre bilgisayara göre değişir, adım sayısı değişmez.</p>'''),
('Çalışma süresi', 'Büyüme Türleri', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Gösterim</th><th>Örnek</th><th class="num">n = 10</th><th class="num">n = 1000</th><th>n iki katına çıkınca</th></tr></thead>
  <tbody>
    <tr><td>O(1)</td><td>listede dizinle okuma</td><td class="num">1</td><td class="num">1</td><td>değişmez</td></tr>
    <tr><td>O(log n)</td><td>ikili arama</td><td class="num">4</td><td class="num">10</td><td>1 artar</td></tr>
    <tr><td>O(n)</td><td>doğrusal arama</td><td class="num">10</td><td class="num">1000</td><td>2 katı</td></tr>
    <tr><td>O(n log n)</td><td>birleştirmeli sıralama</td><td class="num">33</td><td class="num">9966</td><td>2 katından biraz çok</td></tr>
    <tr><td>O(n²)</td><td>seçmeli sıralama</td><td class="num">100</td><td class="num">1.000.000</td><td>4 katı</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li><strong>O gösterimi</strong> büyümenin türünü verir; sabit çarpanlar ve küçük terimler yazılmaz.</li>
  <li>log n, n sayısının kaç kez ikiye bölünebildiğini gösterir: 1000 için yaklaşık 10.</li>
  <li>n(n − 1) / 2 karşılaştırma yapan bir yöntem O(n²) sınıfındadır.</li>
</ul>'''),
('Çalışma süresi', 'Python İşlemlerinin Maliyeti', '', '''
<table class="ds-deck__table">
  <thead><tr><th>İşlem</th><th>Büyüme</th><th>Neden?</th></tr></thead>
  <tbody>
    <tr><td><code>liste[i]</code></td><td>O(1)</td><td>Öğenin yeri doğrudan hesaplanır.</td></tr>
    <tr><td><code>liste.append(x)</code></td><td>O(1), ortalama</td><td>Sona eklenir, ötekiler kaymaz.</td></tr>
    <tr><td><code>liste.insert(0, x)</code></td><td>O(n)</td><td>Bütün öğeler bir yer kayar.</td></tr>
    <tr><td><code>x in liste</code></td><td>O(n)</td><td>Öğelere sırayla bakılır.</td></tr>
    <tr><td><code>x in kume</code></td><td>O(1), ortalama</td><td>Yer, hash değerinden bulunur.</td></tr>
    <tr><td><code>sorted(liste)</code></td><td>O(n log n)</td><td>Sıralı parçalar birleştirilir.</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Döngünün içindeki <code>x in liste</code> gizli bir ikinci döngüdür. Çok arama yapılacaksa liste bir kez kümeye çevrilir.</div>'''),
('Arama', 'Bölümün Uygulaması: Salon Sırası', '', '''
[[py girdi="2301 2700 2702"]]
from bisect import bisect_left

numaralar = list(range(2301, 2901, 3))      # 200 öğrenci

for metin in input("Numaralar: ").split():
    aranan = int(metin)
    i = bisect_left(numaralar, aranan)
    if i < len(numaralar) and numaralar[i] == aranan:
        print(aranan, "sıra", i + 1)
    else:
        print(aranan, "listede yok")
[[/py]]
<ul style="margin-top:10px">
  <li><code>bisect</code> modülü ikili aramayı hazır olarak sunar.</li>
  <li><code>bisect_left</code>, değerin sıralı listede duracağı ilk yeri verir.</li>
</ul>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Özyineli fonksiyon problemi küçülterek kendini çağırır; temel durum zinciri bitirir.</li>
  <li>Bekleyen çağrılar çağrı yığınında tutulur, son başlayan çağrı ilk biter.</li>
  <li>Doğrusal arama her listede çalışır; ikili arama sıralı liste ister ve çok daha az adım yapar.</li>
  <li>Seçmeli ve eklemeli sıralama en kötü durumda O(n²), birleştirmeli sıralama O(n log n) adım yapar.</li>
  <li>Algoritmalar süreyle değil, adım sayısının büyümesiyle karşılaştırılır.</li>
</ul>
<div class="ds-deck__callout">Uygulamada <code>sorted</code>, <code>in</code> ve <code>bisect</code> kullanılır. Algoritmaların nasıl çalıştığını bilmek, doğru aracın seçilmesini kolaylaştırır.</div>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>Sorting Techniques</em>, docs.python.org/3/howto/sorting.html.</li>
  <li>Python Software Foundation, <em>bisect</em>, docs.python.org/3/library/bisect.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Bu bölümde iki konu bir arada ele alınır. İlki, bir fonksiyonun kendini çağırarak problem çözmesidir. İkincisi, aynı işi yapan iki programdan hangisinin daha az adım attığını belirlemektir. Arama ve sıralama, iki konu için de elverişli örneklerdir: kısa kodla yazılırlar, farkları küçük listelerde bile sayılabilir. Bölümde süre ölçülmez, adımlar sayılır; böylece sonuçlar her bilgisayarda aynı çıkar.'
CIKTILAR = [
    ('Özyineleme', 'Temel durumu ve özyineli durumu olan fonksiyonlar yazmak, çağrı yığınını adım adım izlemek.'),
    ('Arama', 'Doğrusal ve ikili aramayı yazmak, ikili aramanın neden sıralı liste gerektirdiğini açıklamak.'),
    ('Sıralama', 'Seçmeli ve eklemeli sıralamayı yazmak, birleştirmeli sıralamanın düşüncesini açıklamak.'),
    ('Çalışma süresi', 'Bir algoritmanın adımlarını saymak ve büyümesini O gösterimiyle ifade etmek.'),
]
NOT = [
('Özyineli fonksiyonlar', '''
<h3>Kendini çağıran fonksiyon</h3>
<p>Bir fonksiyon başka fonksiyonları çağırabildiği gibi kendini de çağırabilir. Bu yöntem, bir problemin içinde aynı problemin daha küçük bir örneği bulunduğunda işe yarar. Faktöriyel buna örnektir: 5! = 5 × 4 × 3 × 2 × 1 çarpımı, 5 × 4! olarak da yazılabilir.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 12.1</span>
<p>Kendini doğrudan ya da dolaylı olarak çağıran fonksiyona <strong>özyineli</strong> (<span lang="en">recursive</span>) fonksiyon denir. Yeni bir çağrı yapmadan yanıt verdiği duruma <strong>temel durum</strong>, kendini daha küçük bir girdiyle çağırdığı duruma <strong>özyineli durum</strong> denir.</p></div>
[[py]]
def faktoriyel(n):
    if n == 0:
        return 1
    return n * faktoriyel(n - 1)

print(faktoriyel(5))
print(faktoriyel(20))
[[/py]]
<p>Fonksiyon, matematikteki tanımın hemen hemen aynısıdır: 0! = 1 ve n! = n × (n − 1)!. Temel durum <code>n == 0</code> satırıdır. Son satırda ise <code>n</code> her çağrıda bir azalır, böylece temel duruma eninde sonunda ulaşılır.</p>
<p>Özyineli bir fonksiyon yazılırken iki soru yanıtlanır. Yanıtı hemen bilinen en küçük girdi hangisidir? Daha küçük girdinin sonucu bilinseydi, asıl sonuç ondan nasıl elde edilirdi? Listenin öğelerini toplayan fonksiyonda boş listenin toplamı 0'dır; dolu listenin toplamı ise ilk öğe ile geri kalanların toplamından oluşur:</p>
[[py]]
def topla(liste):
    if liste == []:
        return 0
    return liste[0] + topla(liste[1:])

print(topla([4, 7, 2]))
[[/py]]
<h3>Temel duruma ulaşılamazsa</h3>
<p>Temel durum yazılmamışsa ya da atlanıyorsa fonksiyon kendini çağırmayı sürdürür. Python buna sınırsız izin vermez; iç içe çağrıların sayısı belirli bir sınırı aşınca <code>RecursionError</code> oluşur:</p>
[[py]]
def faktoriyel(n):
    if n == 0:
        return 1
    return n * faktoriyel(n - 1)

try:
    print(faktoriyel(-1))
except RecursionError as hata:
    print("Hata:", hata)
[[/py]]
<p>Burada temel durum vardır, ancak −1'den başlayıp birer azalan bir sayı 0'a hiç ulaşmaz. Fonksiyonun başında <code>n &lt; 0</code> için <code>ValueError</code> oluşturmak, sorunu daha açık bir iletiyle bildirir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Özyineli çağrının sonucunu döndürmeyi unutmak:</p>
[[py]]
def ilk_basamak(n):
    if n < 10:
        return n
    ilk_basamak(n // 10)

print(ilk_basamak(7), ilk_basamak(7384))
[[/py]]
<p>7384 için en içteki çağrı 7 değerini bulur, ama onu çağıran satır bu değeri kullanmaz. <code>return</code> deyimine gelmeden biten fonksiyon <code>None</code> verir. Doğru satır <code>return ilk_basamak(n // 10)</code> olmalıdır. Yanında değer olmayan bir <code>return</code> de fonksiyonu hemen bitirir ve <code>None</code> verir; döndürülecek değeri olmayan fonksiyonların temel durumunda kullanılır.</p></div>
'''),
('Çağrı yığını', '''
<p>Bir fonksiyon çağrıldığında, çağıran satır sonucun gelmesini bekler. Python bekleyen her çağrı için parametreleri, yerel değişkenleri ve dönülecek yeri bir kayıtta tutar. Bu kayıtların üst üste durduğu yapıya <strong>çağrı yığını</strong> (<span lang="en">call stack</span>) denir. Yeni çağrı en üste eklenir, biten çağrı üstten kaldırılır.</p>
[[py]]
def faktoriyel(n, girinti=""):
    print(girinti + f"faktoriyel({n}) çağrıldı")
    if n == 0:
        sonuc = 1
    else:
        sonuc = n * faktoriyel(n - 1, girinti + "  ")
    print(girinti + f"faktoriyel({n}) = {sonuc}")
    return sonuc

faktoriyel(3)
[[/py]]
<p>Girinti, yığındaki çağrı sayısıyla birlikte artar. İlk dört satırda çağrılar birikir ve hiçbir çarpma yapılmaz. Temel durumdan sonra çağrılar ters sırayla biter; çarpmalar bu dönüş sırasında yapılır.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 12.1: <code>faktoriyel(3)</code> hesaplanırken yığın. f, <code>faktoriyel</code> yerine kullanılmıştır; en üstteki çağrı en sağdadır.</caption>
<thead><tr><th scope="col">Olay</th><th scope="col">Yığın</th><th scope="col">Dönen değer</th></tr></thead><tbody>
<tr><th scope="row">İlk çağrı</th><td>f(3)</td><td></td></tr>
<tr><th scope="row">Çağrılar birikir</th><td>f(3), f(2), f(1), f(0)</td><td></td></tr>
<tr><th scope="row">Temel durum biter</th><td>f(3), f(2), f(1)</td><td>1</td></tr>
<tr><th scope="row">f(1) biter</th><td>f(3), f(2)</td><td>1 × 1 = 1</td></tr>
<tr><th scope="row">f(2) biter</th><td>f(3)</td><td>2 × 1 = 2</td></tr>
<tr><th scope="row">f(3) biter</th><td>boş</td><td>3 × 2 = 6</td></tr>
</tbody></table></div>
<p>Her çağrının kendi <code>n</code> değişkeni vardır. <code>f(1)</code> çalışırken <code>f(3)</code> çağrısındaki <code>n</code> değişmez, çünkü ayrı bir kayıtta durur. Bölüm 5'te anlatılan yerel kapsam bu durumu sağlar.</p>
<p>Yığın bellekte yer kaplar. CPython'da iç içe çağrı sınırı varsayılan olarak 1000'dir ve <code>sys.getrecursionlimit()</code> ile öğrenilir. Bu nedenle 5000 öğeli bir listeyi öğe öğe özyinelemeyle toplamak uygun değildir; aynı iş döngüyle, sınır sorunu olmadan yapılır.</p>
'''),
('Özyinelemenin kullanıldığı yerler', '''
<h3>İç içe veri</h3>
<p>Bir klasörde dosyalar ve başka klasörler bulunur. Alt klasörlerin içinde yine klasörler olabilir ve kaç düzey olduğu önceden bilinmez. Aşağıda klasörler sözlükle, dosyalar kilobayt olarak boyutlarıyla gösterilmiştir:</p>
[[py]]
def boyut(klasor):
    toplam = 0
    for deger in klasor.values():
        if isinstance(deger, dict):
            toplam += boyut(deger)
        else:
            toplam += deger
    return toplam

ders = {
    "notlar.txt": 4,
    "odevler": {"odev1.py": 2, "odev2.py": 3, "eski": {"taslak.py": 1}},
}
print(boyut(ders), "KB")
[[/py]]
<p>Alt klasör de bir klasör olduğu için aynı fonksiyonla ölçülür. Temel durum burada ayrı bir satır değildir: içinde sözlük bulunmayan bir klasörde yeni çağrı yapılmaz. Bu tür iç içe yapılarda özyineli çözüm, döngüyle yazılandan daha kısa ve anlaşılırdır.</p>
<h3>Yinelenen hesap</h3>
<p>Fibonacci dizisinde her sayı, önceki iki sayının toplamıdır: 0, 1, 1, 2, 3, 5, 8... Tanım doğrudan koda çevrilebilir. Aşağıdaki programda her çağrı bir listeye yazılır, böylece çağrılar sayılabilir:</p>
[[py]]
cagrilar = []

def fib(n):
    cagrilar.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(5), len(cagrilar), cagrilar.count(2))
for n in [10, 15, 20]:
    cagrilar.clear()
    print(n, fib(n), len(cagrilar))
[[/py]]
<p><code>fib(5)</code> için 15 çağrı yapılır ve <code>fib(2)</code> üç kez baştan hesaplanır. <code>n</code> beş arttığında çağrı sayısı yaklaşık 11 katına çıkar. Bu hızla <code>fib(50)</code> için on milyarlarca çağrı gerekir.</p>
<p>Çözüm, bulunan değerleri saklamaktır. Sözlükte bulunan bir değer için yeni çağrı yapılmaz:</p>
[[py]]
bilinen = {0: 0, 1: 1}

def fib(n):
    if n not in bilinen:
        bilinen[n] = fib(n - 1) + fib(n - 2)
    return bilinen[n]

print(fib(50))
print(len(bilinen))
[[/py]]
<p>0'dan 50'ye kadar her değer bir kez bulunmuş, sözlükte 51 kayıt oluşmuştur. Bu yönteme <strong>sonuç saklama</strong> (<span lang="en">memoization</span>) denir. Standart kütüphanedeki <code>functools</code> modülünün <code>cache</code> süsleyicisi aynı işi tek satırla yapar; fonksiyonun gövdesi ilk sürümdeki gibi kalır:</p>
[[py]]
from functools import cache

cagrilar = []

@cache
def fib(n):
    cagrilar.append(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(50), len(cagrilar))
print(fib(50), len(cagrilar))
[[/py]]
<p>İlk satırda gövde 51 kez çalışmıştır. İkinci <code>fib(50)</code> çağrısında sonuç hazır olduğu için gövde hiç çalışmaz ve sayı değişmez. <code>@cache</code> iki koşulla kullanılır: fonksiyon aynı argümana hep aynı sonucu vermeli, argümanlar da sözlük anahtarı olabilen değerlerden seçilmelidir. Rastgele sayı üreten bir fonksiyon birinci koşulu, liste alan bir fonksiyon ikinci koşulu sağlamaz.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Düz bir yinelemeyi özyinelemeyle yazmak. Bir listeyi toplamak ya da 1'den n'ye kadar saymak için <code>for</code> döngüsü yeterlidir. Özyineleme, veri iç içe olduğunda ya da problem kendiliğinden küçük parçalara ayrıldığında üstünlük sağlar.</p></div>
'''),
('Arama', '''
<h3>Doğrusal arama</h3>
<p>Bir listede değer aramanın en basit yolu, öğelere baştan sona sırayla bakmaktır. Buna <strong>doğrusal arama</strong> denir. Fonksiyon, değerin dizinini verir; değer yoksa −1 döndürür:</p>
[[py]]
def dogrusal_ara(liste, aranan):
    for i in range(len(liste)):
        if liste[i] == aranan:
            return i
    return -1

numaralar = [46, 8, 29, 3, 17]
print(dogrusal_ara(numaralar, 29))
print(dogrusal_ara(numaralar, 50))
[[/py]]
<p>29 üçüncü bakışta bulunur. 50 listede olmadığı için beş öğenin hepsine bakılır. Genel olarak <code>n</code> öğeli bir listede en kötü durumda <code>n</code> karşılaştırma gerekir. Listelerdeki <code>in</code> işleci ve <code>index</code> metodu da bu yöntemi kullanır.</p>
<h3>İkili arama</h3>
<p>Liste sıralıysa daha az karşılaştırma yeterlidir. Önce ortadaki öğeye bakılır. Aranan değer ondan büyükse sol yarıda bulunamaz, küçükse sağ yarıda bulunamaz. Her adımda kalan aralığın yarısı elenir; bu yönteme <strong>ikili arama</strong> (<span lang="en">binary search</span>) denir.</p>
[[py]]
def ikili_ara(liste, aranan):
    sol, sag = 0, len(liste) - 1
    while sol <= sag:
        orta = (sol + sag) // 2
        print("aralık", sol, "-", sag, "orta öğe", liste[orta])
        if liste[orta] == aranan:
            return orta
        if liste[orta] < aranan:
            sol = orta + 1
        else:
            sag = orta - 1
    return -1

sirali = [3, 8, 12, 17, 21, 29, 34, 40, 46]
print(ikili_ara(sirali, 29))
[[/py]]
<p>Üç adımda aralık dokuz öğeden bire inmiştir. <code>sol</code> değeri <code>sag</code> değerini geçerse aralık boşalmış, yani aranan değer bulunamamıştır.</p>
<p>Bir milyon öğelik bir liste art arda ikiye bölündüğünde 20 adımda tükenir. Aşağıdaki program, en kötü durumdaki adım sayılarını bulur:</p>
[[py]]
def en_cok_adim(n):
    adim = 0
    while n > 0:
        n //= 2
        adim += 1
    return adim

for n in [10, 100, 1000, 1_000_000]:
    print(f"{n:>9} öğe: doğrusal {n:>9}, ikili {en_cok_adim(n):>3}")
[[/py]]
<p>Sayının içindeki alt çizgi yalnız okumayı kolaylaştırır; <code>1_000_000</code> ile <code>1000000</code> aynı değerdir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Sıralı olmayan bir listede ikili arama yapmak. Program hata vermez, ancak listede bulunan bir değer için “yok” diyebilir. <code>[7, 3, 9, 1, 5]</code> listesinde 3 aranırsa önce 9'a, sonra 7'ye bakılır ve arama sonuçsuz biter. 3 ise 7'nin hemen sağındadır.</p></div>
<p>İkili aramada <code>+ 1</code> ve <code>- 1</code> terimlerini atlamak sonsuz döngüye yol açabilir. Uygulamada standart kütüphanedeki <code>bisect</code> modülü kullanılır; <code>bisect_left(liste, x)</code>, <code>x</code> değerinin sıralı listede duracağı ilk yeri ikili aramayla bulur.</p>
'''),
('Sıralama', '''
<h3>Seçmeli sıralama</h3>
<p><strong>Seçmeli sıralama</strong> (<span lang="en">selection sort</span>), listenin en küçük öğesini bulup ilk sıradaki öğeyle yer değiştirir. Ardından aynı işi ikinci sıradan başlayarak yineler. Aşağıda her turdan sonra liste yazılmıştır:</p>
[[py]]
def secmeli_sirala(a):
    for i in range(len(a) - 1):
        en_kucuk = i
        for j in range(i + 1, len(a)):
            if a[j] < a[en_kucuk]:
                en_kucuk = j
        a[i], a[en_kucuk] = a[en_kucuk], a[i]
        print(a)

secmeli_sirala([29, 10, 14, 37, 13])
[[/py]]
<p>Her turdan sonra soldaki kısım kesin yerindedir. İlk turda dört, sonra üç, iki ve bir karşılaştırma yapılır; toplam 10 eder. Öğe sayısı <code>n</code> ise toplam n(n − 1) / 2'dir. Liste baştan sıralı olsa bile bu sayı değişmez.</p>
<h3>Eklemeli sıralama</h3>
<p><strong>Eklemeli sıralama</strong> (<span lang="en">insertion sort</span>), elde tutulan oyun kâğıtlarının dizilmesine benzer. Soldaki kısım hep sıralı tutulur. Sıradaki öğe alınır, ondan büyük olanlar birer yer sağa kaydırılır ve açılan yere öğe konur.</p>
[[py]]
def eklemeli_sirala(a):
    for i in range(1, len(a)):
        deger = a[i]
        j = i
        while j > 0 and a[j - 1] > deger:
            a[j] = a[j - 1]
            j -= 1
        a[j] = deger
        print(a)

eklemeli_sirala([29, 10, 14, 37, 13])
[[/py]]
<p>Üçüncü turda 37 zaten yerindedir ve hiçbir öğe kaymaz. Bu yüzden eklemeli sıralama, neredeyse sıralı listelerde çok az iş yapar. En kötü durum ters sıralı listedir; o zaman her öğe en başa kadar taşınır ve karşılaştırma sayısı seçmeli sıralamadakiyle aynı olur.</p>
<h3>Birleştirmeli sıralama</h3>
<p>İki sıralı liste, yalnız baştaki öğeler karşılaştırılarak tek bir sıralı listede birleştirilebilir. <strong>Birleştirmeli sıralama</strong> (<span lang="en">merge sort</span>) bu işlemi özyinelemeyle kullanır: liste ikiye bölünür, her yarı aynı yöntemle sıralanır, iki yarı birleştirilir. Bir ya da sıfır öğeli liste zaten sıralı olduğundan temel durumdur.</p>
[[py]]
def birlestir(a, b):
    sonuc = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            sonuc.append(a[i])
            i += 1
        else:
            sonuc.append(b[j])
            j += 1
    return sonuc + a[i:] + b[j:]

def sirala(a):
    if len(a) <= 1:
        return a
    orta = len(a) // 2
    return birlestir(sirala(a[:orta]), sirala(a[orta:]))

print(birlestir([10, 29], [13, 14, 37]))
print(sirala([29, 10, 14, 37, 13]))
[[/py]]
<p><code>i = j = 0</code> satırı iki ada da 0 atar; <code>i</code> birinci, <code>j</code> ikinci listede sıradaki öğeyi gösterir. Önceki iki yöntem verilen listeyi değiştirir, <code>sirala</code> ise yeni bir liste döndürür. Döngü bittiğinde listelerden birinde öğe kalmış olur; <code>birlestir</code> fonksiyonunun son satırındaki dilimler bunları sona ekler.</p>
<p>Bu algoritmalar öğrenmek için yazılır. Gerçek programlarda <code>sorted</code> ve <code>list.sort</code> kullanılır. İkisi de Timsort adlı yönteme dayanır: listede hazır bulunan sıralı parçaları değerlendirir, kısa parçaları eklemeli sıralamayla uzatır ve parçaları birleştirir.</p>
'''),
('Çalışma süresinin büyümesi', '''
<h3>Neden adım sayılır?</h3>
<p>Bir programın kaç saniye sürdüğü bilgisayara, o sırada çalışan öteki programlara ve Python sürümüne bağlıdır. Adım sayısı ise yalnız algoritmaya ve girdiye bağlıdır. Aşağıdaki program üç sıralama yönteminin yaptığı karşılaştırmaları sayar. Karışık listeler, her çalıştırmada aynı olması için sabit bir başlangıç değeriyle üretilir. <code>random.sample(range(n), n)</code>, 0'dan n − 1'e kadar olan sayıları karışık sırayla verir. İlk iki fonksiyon listeyi değiştirdiği için onlara <code>a[:]</code> ile bir kopya gönderilir. <code>birlestirmeli</code> hem sıralı listeyi hem sayıyı döndürür; <code>[1]</code> ile sayı alınır:</p>
[[py]]
import random

def secmeli(a):
    sayi = 0
    for i in range(len(a) - 1):
        k = i
        for j in range(i + 1, len(a)):
            sayi += 1
            if a[j] < a[k]:
                k = j
        a[i], a[k] = a[k], a[i]
    return sayi

def eklemeli(a):
    sayi = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            sayi += 1
            if a[j - 1] <= a[j]:
                break
            a[j - 1], a[j] = a[j], a[j - 1]
            j -= 1
    return sayi

def birlestirmeli(a):
    if len(a) <= 1:
        return a, 0
    orta = len(a) // 2
    sol, s1 = birlestirmeli(a[:orta])
    sag, s2 = birlestirmeli(a[orta:])
    sayi, sonuc, i, j = s1 + s2, [], 0, 0
    while i < len(sol) and j < len(sag):
        sayi += 1
        if sol[i] <= sag[j]:
            sonuc.append(sol[i])
            i += 1
        else:
            sonuc.append(sag[j])
            j += 1
    return sonuc + sol[i:] + sag[j:], sayi

random.seed(1)
print("   n  seçmeli eklemeli birleştirmeli")
for n in [10, 100, 1000]:
    a = random.sample(range(n), n)
    print(f"{n:>4} {secmeli(a[:]):>8} {eklemeli(a[:]):>8} {birlestirmeli(a)[1]:>13}")
[[/py]]
<p><code>n</code> 10 katına çıktığında seçmeli sıralamanın karşılaştırmaları yaklaşık 100 katına çıkar. Eklemeli sıralama karışık listede bunun aşağı yukarı yarısını yapar, ama o da aynı hızla büyür. Birleştirmeli sıralamada artış çok daha yavaştır; 1000 öğede seçmeli sıralamanın yaptığı işin ellide birinden azı yeterlidir.</p>
<h3>O gösterimi</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 12.2</span>
<p><strong>O gösterimi</strong> (<span lang="en">big O notation</span>), girdi büyüdükçe adım sayısının en çok hangi hızla arttığını gösterir. Sabit çarpanlar ve küçük terimler yazılmaz: n(n − 1) / 2 adım yapan bir algoritma <strong>O(n²)</strong> olarak sınıflandırılır.</p></div>
<p>Tablodaki log n, 2 tabanındaki logaritmadır ve n sayısının 1'e inene kadar kaç kez ikiye bölünebildiğini yaklaşık olarak verir. 2<sup>10</sup> = 1024 olduğundan log 1000 yaklaşık 10'dur. İkili aramanın adım sayısı bu yüzden log n ile büyür. Birleştirmeli sıralamada liste yaklaşık log n kez ikiye bölünür ve her düzeyde en çok n öğe birleştirilir; toplam n log n olur.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 12.2: Sık karşılaşılan büyüme türleri ve yaklaşık adım sayıları.</caption>
<thead><tr><th scope="col">Tür</th><th scope="col">Örnek</th><th scope="col">n = 10</th><th scope="col">n = 1000</th><th scope="col">n = 1.000.000</th></tr></thead><tbody>
<tr><th scope="row">O(1)</th><td><code>liste[i]</code></td><td>1</td><td>1</td><td>1</td></tr>
<tr><th scope="row">O(log n)</th><td>ikili arama</td><td>4</td><td>10</td><td>20</td></tr>
<tr><th scope="row">O(n)</th><td>doğrusal arama</td><td>10</td><td>1000</td><td>1 milyon</td></tr>
<tr><th scope="row">O(n log n)</th><td>birleştirmeli sıralama</td><td>33</td><td>9966</td><td>20 milyon</td></tr>
<tr><th scope="row">O(n²)</th><td>seçmeli sıralama</td><td>100</td><td>1 milyon</td><td>1 trilyon</td></tr>
</tbody></table></div>
<p>Küçük girdilerde türler arasındaki fark önemsizdir. Bir milyon öğede ise 20 milyon adım kısa bir beklemedir, bir trilyon adım saf Python'da saatlerce, hatta günlerce sürer. Daha hızlı bir bilgisayar O(n²) bir yöntemi kurtarmaz; yöntemin kendisi değiştirilir.</p>
<h3>Koddan büyümeyi okumak</h3>
<p>Listeyi bir kez gezen döngü O(n), iç içe iki döngü çoğunlukla O(n²) adım yapar. Her turda kalan işi yarıya indiren döngü O(log n) olur. Hazır işlemlerin içindeki döngüler de hesaba katılmalıdır. Aşağıda iki listenin ortak öğeleri aranırken yapılan karşılaştırmalar sayılmıştır:</p>
[[py]]
a = list(range(0, 600, 2))
b = list(range(0, 600, 3))

adim = 0
for x in a:
    for y in b:              # "x in b" bu döngüyü gizler
        adim += 1
        if x == y:
            break
print(len(a), len(b), adim)

kume = set(b)
print(len([x for x in a if x in kume]))
[[/py]]
<p>Listede arama yapılınca 50.000 karşılaştırma gerekir. Küme kullanıldığında <code>a</code> listesinin 300 öğesi için birer sorgu yeterlidir ve her sorgu ortalama O(1) adım yapar. Bunun nedeni Bölüm 8'de anlatılan hash değeridir.</p>
'''),
('Uygulama: sınav salonunda sıra bulma', '''
<p>Bir sınavda öğrenciler, numaralarına göre küçükten büyüğe sıralanmış bir listeyle yerleştirilir. Program, girilen numaraların salondaki sırasını bulur. Liste sıralı olduğundan ikili arama uygundur. Karşılaştırma için adım sayısı da yazılır.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 12.1: Numaradan sıra bulma</span>
[[py girdi="2301 2700 2702"]]
def sira_bul(numaralar, aranan):
    sol, sag, adim = 0, len(numaralar) - 1, 0
    while sol <= sag:
        adim += 1
        orta = (sol + sag) // 2
        if numaralar[orta] == aranan:
            return orta + 1, adim
        if numaralar[orta] < aranan:
            sol = orta + 1
        else:
            sag = orta - 1
    return None, adim

numaralar = list(range(2301, 2901, 3))
print(len(numaralar), "öğrenci")
for metin in input("Numaralar: ").split():
    sira, adim = sira_bul(numaralar, int(metin))
    if sira is None:
        print(f"{metin}: listede yok ({adim} adım)")
    else:
        print(f"{metin}: {sira}. sıra ({adim} adım)")
[[/py]]
</div>
<p>Örnek veride numaralar 2301'den başlayıp üçer artar. Fonksiyon iki değer döndürür: salondaki sıra ve yapılan adım. 200 öğrencide adım sayısı hiçbir zaman 8'i geçmez, çünkü 200 sayısı art arda ikiye bölündüğünde 8 adımda sıfıra iner. Doğrusal aramada listenin sonundaki bir öğrenci için 200 karşılaştırma gerekirdi.</p>
<p>Numara sayısı az ve program bir kez çalışacaksa iki yöntem arasında fark edilir bir süre farkı oluşmaz. Aynı listede binlerce arama yapılacaksa numaraları anahtar, sıraları değer olarak tutan bir sözlük de iyi bir seçimdir. Sıralı liste ise “2500'den büyük ilk numara” gibi sorulara da yanıt verebilir.</p>
'''),
('Özet', '''
<ul>
<li>Özyineli fonksiyon kendini daha küçük bir girdiyle çağırır. Temel durum, yeni çağrı yapmadan yanıt verir.</li>
<li>Bekleyen çağrılar çağrı yığınında tutulur. Temel duruma ulaşılamazsa <code>RecursionError</code> oluşur.</li>
<li>Özyineleme iç içe verilerde uygundur. Aynı değer yeniden hesaplanıyorsa sonuçlar bir sözlükte ya da <code>@cache</code> ile saklanır.</li>
<li>Doğrusal arama her listede çalışır ve en kötü durumda n adım yapar. İkili arama sıralı liste gerektirir; adım sayısı log n ile büyür.</li>
<li>Seçmeli sıralama her zaman n(n − 1) / 2 karşılaştırma yapar. Eklemeli sıralama neredeyse sıralı listede hızlıdır, en kötü durumda O(n²) adım yapar. Birleştirmeli sıralama O(n log n) sınıfındadır.</li>
<li>O gösterimi, adım sayısının girdiyle nasıl büyüdüğünü ifade eder.</li>
<li>Uygulamada <code>sorted</code>, <code>bisect</code>, küme ve sözlük gibi hazır araçlar kullanılır.</li>
</ul>
'''),
]
DENE = [
('<p>Bir tam sayının basamaklarının toplamını özyinelemeyle bulan fonksiyon nasıl yazılır? Örneğin 7384 için sonuç 22 olmalıdır.</p>',
 '[[py]]\ndef basamak_toplami(n):\n    if n < 10:\n        return n\n    return n % 10 + basamak_toplami(n // 10)\n\nprint(basamak_toplami(7384))\n[[/py]]<p>Tek basamaklı sayı temel durumdur. Öteki durumda son basamak <code>n % 10</code> ile alınır, kalan basamaklar <code>n // 10</code> ile aynı fonksiyona verilir.</p>'),
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\ndef yaz(n):\n    if n > 0:\n        yaz(n - 1)\n        print(n, end=" ")\n\nyaz(4)\n[[/py]]',
 '<p>Çıktı <code>1 2 3 4</code> olur. Yazma satırı özyineli çağrıdan sonra geldiği için hiçbir sayı, ondan küçük olanlar yazılmadan yazılmaz. İki satırın yeri değiştirilirse çıktı <code>4 3 2 1</code> olur.</p>'),
('<p>Sıralı 5000 öğelik bir listede ikili arama en çok kaç adım yapar?</p>',
 '<p>En çok 13 adım yapar. 5000 art arda ikiye bölündüğünde 2500, 1250, 625, 312, 156, 78, 39, 19, 9, 4, 2, 1, 0 elde edilir; bu 13 bölmedir. 2<sup>12</sup> = 4096 sayısı 5000\'den küçük, 2<sup>13</sup> = 8192 ise büyüktür.</p>'),
('<p>Zaten sıralı olan 100 öğelik bir listede seçmeli ve eklemeli sıralama kaçar karşılaştırma yapar?</p>',
 '<p>Seçmeli sıralama listenin sıralı olduğunu fark etmez ve 100 × 99 / 2 = 4950 karşılaştırma yapar. Eklemeli sıralamada her öğe yalnız solundakiyle bir kez karşılaştırılır; toplam 99 karşılaştırma yeterlidir.</p>'),
('<p>Birleştirmeli sıralamanın birleştirme aşamasında <code>[2, 5, 9]</code> ile <code>[3, 4]</code> birleştiriliyor. Öğeler sonuca hangi sırayla geçer, kaç karşılaştırma yapılır?</p>',
 '<p>Her adımda yalnız baştaki iki öğe karşılaştırılır. 2 ile 3 karşılaştırılır, 2 geçer. 5 ile 3 karşılaştırılır, 3 geçer. 5 ile 4 karşılaştırılır, 4 geçer. İkinci liste boşaldığı için 5 ve 9 karşılaştırılmadan sona eklenir. Sonuç <code>[2, 3, 4, 5, 9]</code> olur ve üç karşılaştırma yeterlidir.</p>'),
('<p>Bir listede yinelenen değer olup olmadığını bulan aşağıdaki fonksiyonun büyümesi nedir? Nasıl iyileştirilir?</p>[[py yalniz]]\ndef yinelenen_var(liste):\n    for i in range(len(liste)):\n        for j in range(i + 1, len(liste)):\n            if liste[i] == liste[j]:\n                return True\n    return False\n[[/py]]',
 '<p>İç içe iki döngü nedeniyle en kötü durumda O(n²) adım yapılır. Kümede her değer bir kez bulunduğundan uzunlukları karşılaştırmak yeterlidir ve ortalama O(n) adım gerekir:</p>[[py]]\ndef yinelenen_var(liste):\n    return len(set(liste)) < len(liste)\n\nprint(yinelenen_var([4, 7, 4]), yinelenen_var([4, 7, 2]))\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>Sorting Techniques</em>, <a href="https://docs.python.org/3/howto/sorting.html">docs.python.org/3/howto/sorting.html</a>.',
    'Python Software Foundation, <em>bisect — Array bisection algorithm</em>, <a href="https://docs.python.org/3/library/bisect.html">docs.python.org/3/library/bisect.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, “Defining Functions”, <a href="https://docs.python.org/3/tutorial/controlflow.html">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>functools</em>, <a href="https://docs.python.org/3/library/functools.html">docs.python.org/3/library/functools.html</a>: <code>cache</code>.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

R, Y, A, S, C = KONULAR
SORULAR = [
dict(tur='mc', konu=R, ad='Temel Durum', soru='<p class="dsq-q">Özyineli bir fonksiyonda temel durumun görevi nedir?</p>',
     sik=['Fonksiyonun daha hızlı çalışmasını sağlamak', 'Parametrelere varsayılan değer vermek', 'Yeni çağrı yapmadan bir sonuç döndürmek', 'Önceki çağrıların sonuçlarını saklamak'], dogru=2,
     neden='Temel durum çağrı zincirini bitirir. Ona ulaşılamazsa <code>RecursionError</code> oluşur.'),
dict(tur='kod', konu=Y, ad='Çağrıdan Önce ve Sonra', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ndef f(s):\n    if s == "":\n        return\n    print(s[0], end="")\n    f(s[1:])\n    print(s[0], end="")\n\nf("kar")\n[[/py]]',
     cevap='<pre>karrak</pre><ul><li>Çağrılar birikirken ilk harfler sırayla yazılır: <code>kar</code></li><li>Çağrılar ters sırayla biter ve kalan satırlar çalışır: <code>rak</code></li></ul>'),
dict(tur='kod', konu=Y, ad='Atlanan Temel Durum', yan=True, soru='<p class="dsq-q">Fonksiyon <code>n</code> nesneden kaç çift oluşacağını bulmalıdır. Program ne yazar? Hata neden yalnız ikinci çağrıda oluşur?</p>[[py yalniz]]\ndef cift(n):\n    if n == 0:\n        return 0\n    return 1 + cift(n - 2)\n\nfor n in [6, 7]:\n    try:\n        print(n, cift(n))\n    except RecursionError:\n        print(n, "yığın sınırı")\n[[/py]]',
     cevap='<pre>6 3\n7 yığın sınırı</pre><ul><li>6, 4, 2, 0 değerleri temel duruma ulaşır.</li><li>7, 5, 3, 1, −1, −3 değerleri 0\'ı atlar. Hiçbir çağrı bitmez, yığın sınıra kadar dolar.</li></ul><p>Temel durum bütün değerleri yakalayacak biçimde yazılır:</p><pre>if n &lt;= 1:\n    return 0</pre><p>O zaman <code>cift(7)</code> sonucu 3 olur.</p>'),
dict(tur='klasik', konu=R, ad='Eksik return', yan=True, soru='<p class="dsq-q">Fonksiyon <code>2 ** 3</code> değerini bulmalıdır. Neden hata verir?</p>[[py hata]]\ndef us(a, n):\n    if n == 0:\n        return 1\n    a * us(a, n - 1)\n\nprint(us(2, 3))\n[[/py]]',
     cevap='<p>Son satır çarpmayı yapar, ama sonucu döndürmez. <code>us(2, 1)</code> çağrısı bu yüzden <code>None</code> verir ve onu bekleyen <code>us(2, 2)</code> çağrısı 2 ile <code>None</code> değerini çarpmaya çalışır.</p><p>Doğrusu:</p><pre>return a * us(a, n - 1)</pre>'),
dict(tur='klasik', konu=R, ad='Tersten Okunuşu Aynı Sözcükler', soru='<p class="dsq-q"><code>kazak</code> gibi, tersten okunduğunda değişmeyen sözcüklerde <code>True</code> veren özyineli <code>simetrik</code> fonksiyonu nasıl yazılır?</p>',
     cevap='[[py]]\ndef simetrik(s):\n    if len(s) <= 1:\n        return True\n    if s[0] != s[-1]:\n        return False\n    return simetrik(s[1:-1])\n\nprint(simetrik("kazak"), simetrik("kitap"))\n[[/py]]<p>İlk ve son harf aynıysa geriye, aradaki parça için aynı soru kalır. En çok bir harf kaldığında karşılaştırılacak bir şey yoktur; temel durum budur.</p>'),
dict(tur='kod', konu=R, ad='Saklanan Sonuçlar', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nfrom functools import cache\n\ncagrilar = []\n\n@cache\ndef kare(n):\n    cagrilar.append(n)\n    return n * n\n\nfor x in [4, 6, 4, 4]:\n    kare(x)\nprint(cagrilar, kare(6))\n[[/py]]',
     cevap='<pre>[4, 6] 36</pre><ul><li>Gövde 4 ve 6 için yalnız birer kez çalışır.</li><li>Sonraki çağrılarda <code>@cache</code> saklanan sonucu verir, listeye yeni öğe eklenmez.</li></ul>'),
dict(tur='iz', konu=A, ad='İkili Aramayı İzlemek', soru='<p class="dsq-q">11 kaçıncı adımda bulunur? <code>sol</code>, <code>sag</code> ve <code>orta</code> hangi değerleri alır?</p>',
     kod='[[iz]]\na = [2, 5, 8, 11, 14, 17]  #: Sıralı liste, altı öğe.\nsol, sag = 0, len(a) - 1  #: Başta aralık listenin tamamıdır.\nwhile sol <= sag:  #: Aralıkta öğe kaldı mı?\n    orta = (sol + sag) // 2  #: Ortadaki dizin hesaplanır.\n    if a[orta] == 11: break  #: Ortadaki öğe aranan değer mi? Kısa bir blok aynı satıra yazılabilir.\n    if a[orta] < 11:  #: Hangi yarı elenecek?\n        sol = orta + 1  #: Sol yarı elendi.\n    else:\n        sag = orta - 1  #: Sağ yarı elendi.\nprint(orta)  #: Üçüncü adımda, dizin 3\'te bulundu.\n[[/iz]]'),
dict(tur='mc', konu=A, ad='En Çok Kaç Adım?', soru='<p class="dsq-q">Sıralı 1000 öğelik bir listede ikili arama en çok kaç öğeye bakar?</p>',
     sik=['7', '10', '32', '500'], dogru=1,
     neden='2<sup>9</sup> = 512 yetmez, 2<sup>10</sup> = 1024 ise 1000\'i aşar. 1000 sayısı 10 bölmede tükenir.'),
dict(tur='kod', konu=A, ad='Sırasız Liste', yan=True, soru='<p class="dsq-q">Program ne yazar? 3 listede olduğu hâlde sonuç neden böyledir?</p>[[py yalniz]]\na = [7, 3, 9, 1, 5]\nsol, sag, yer = 0, 4, -1\nwhile sol <= sag:\n    orta = (sol + sag) // 2\n    if a[orta] == 3:\n        yer = orta\n        break\n    if a[orta] < 3:\n        sol = orta + 1\n    else:\n        sag = orta - 1\nprint(yer)\n[[/py]]',
     cevap='<pre>-1</pre><ul><li>Önce 9\'a bakılır, 3 küçük olduğu için sol yarı kalır.</li><li>Sonra 7\'ye bakılır; onun solunda öğe yoktur, arama biter.</li><li>Liste sıralı olmadığından 7\'nin sağındaki 3 yanlışlıkla elenmiştir.</li></ul>'),
dict(tur='kod', konu=S, ad='İlk İki Tur', yan=True, soru='<p class="dsq-q">Seçmeli sıralamanın ilk iki turundan sonra liste nasıldır?</p>[[py yalniz]]\na = [6, 2, 9, 1, 5]\nfor i in range(2):\n    k = i\n    for j in range(i + 1, len(a)):\n        if a[j] < a[k]:\n            k = j\n    a[i], a[k] = a[k], a[i]\nprint(a)\n[[/py]]',
     cevap='<pre>[1, 2, 9, 6, 5]</pre><ul><li>İlk turda en küçük öğe 1 bulunur ve 6 ile yer değiştirir.</li><li>İkinci turda kalanların en küçüğü 2\'dir ve zaten yerindedir.</li></ul>'),
dict(tur='iz', konu=S, ad='Eklemeli Sıralamayı İzlemek', soru='<p class="dsq-q">Eklemeli sıralamada 3 ve 5 yerlerine nasıl yerleşir? Kaç kez kaydırma yapılır?</p>',
     kod='[[iz]]\na = [7, 3, 5]\nfor i in range(1, len(a)):  #: Solda kalan kısım sıralıdır.\n    deger, j = a[i], i  #: Yerleştirilecek öğe bir kenara alınır.\n    while j > 0 and a[j - 1] > deger:  #: Soldaki komşu daha büyük mü?\n        a[j] = a[j - 1]  #: Büyük öğe bir yer sağa kayar.\n        j -= 1  #: Boşalan yer bir sola geçer.\n    a[j] = deger  #: Öğe boş yere konur.\nprint(a)  #: İki kaydırma yeterli oldu; 7 iki kez sağa gitti.\n[[/iz]]'),
dict(tur='klasik', konu=S, ad='Hangisi Uygun?', soru='<p class="dsq-q">Sıralı 10.000 kayıtlık bir listenin sonuna bir kayıt eklenmiştir. Listeyi yeniden sıralamak için seçmeli sıralama mı, eklemeli sıralama mı daha az karşılaştırma yapar?</p>',
     cevap='<p>Eklemeli sıralama çok daha az karşılaştırma yapar. Yerinde olan her öğe için bir karşılaştırma yeterlidir; yalnız son öğe sola doğru taşınır. Toplam, en kötü durumda bile yaklaşık 20.000 karşılaştırmadır.</p><p>Seçmeli sıralama listenin durumuna bakmaz. 10.001 öğe için 10.001 × 10.000 / 2, yani yaklaşık 50 milyon karşılaştırma yapar.</p>'),
dict(tur='mc', konu=C, ad='Girdi İki Katına Çıkınca', soru='<p class="dsq-q">O(n²) büyüyen bir algoritma 1000 öğe için yaklaşık 1 milyon adım yapmaktadır. 2000 öğe için yaklaşık kaç adım yapar?</p>',
     sik=['1 milyon', '2 milyon', '3 milyon', '4 milyon'], dogru=3,
     neden='n iki katına çıkınca n² dört katına çıkar: 2000 × 2000 = 4.000.000.'),
dict(tur='kod', konu=C, ad='Adım Sayısı', yan=True, soru='<p class="dsq-q">Program ne yazar? <code>n</code> 64 yerine 128 olursa sonuç nasıl değişir?</p>[[py yalniz]]\nn = 64\nadim = 0\nfor i in range(n):\n    k = n\n    while k > 1:\n        k //= 2\n        adim += 1\nprint(adim)\n[[/py]]',
     cevap='<pre>384</pre><ul><li>İçteki döngü 64 sayısını altı kez ikiye böler, dıştaki 64 kez döner: 64 × 6 = 384.</li><li><code>n = 128</code> için 128 × 7 = 896 olur.</li><li>Büyüme O(n log n) türündedir.</li></ul>'),
dict(tur='mc', konu=C, ad='Hızlı Sorgu', soru='<p class="dsq-q">Bir milyon öğe içinde bir değerin bulunup bulunmadığı binlerce kez sorulacaktır. Hangi yapıda tek bir sorgu ortalama O(1) adım yapar?</p>',
     sik=['Küme', 'Sıralı liste', 'Demet', 'Sırasız liste'], dogru=0,
     neden='Kümede öğenin yeri hash değerinden bulunur. Liste ve demette <code>in</code> işleci öğelere sırayla bakar.'),
]
