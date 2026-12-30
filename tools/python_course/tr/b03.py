OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 3 sunumu: karşılaştırma işleçleri, if, elif ve else, and, or ve not, iç içe koşullar, koşullu ifade ve match deyimi.',
    'not': 'Python ile Programlama dersi Bölüm 3 ders notu: koşul kurma, if, elif, else, mantıksal işleçler, kısa devre, iç içe koşullar ve match; çalışan örnekler.',
    'soru': 'Python ile Programlama dersi Bölüm 3 çalışma soruları: karşılaştırma, elif sırası, mantıksal işleçler, iç içe koşullar ve match üzerine cevaplı sorular.',
}
KONULAR = ['Karşılaştırma', 'if ve else', 'elif', 'Mantıksal işleçler', 'İç içe koşullar', 'match']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Koşullar</strong><p>Karşılaştırma ve mantıksal işleçlerle bir koşul kurmak, sonucunu bulmak.</p></div>
  <div class="ds-deck__card"><strong>Seçim</strong><p><code>if</code>, <code>elif</code> ve <code>else</code> ile programın izleyeceği yolu belirlemek.</p></div>
  <div class="ds-deck__card"><strong>İç içe yapılar</strong><p>Birbirine bağlı kararları yazmak, gereksiz iç içeliği sadeleştirmek.</p></div>
  <div class="ds-deck__card"><strong>match</strong><p>Bir değerin belirli seçeneklerle karşılaştırıldığı durumları <code>match</code> ile yazmak.</p></div>
</div>'''),
('Karşılaştırma', 'Karşılaştırma İşleçleri', '', '''
<table class="ds-deck__table">
  <thead><tr><th>İşleç</th><th>Anlamı</th><th>Örnek</th><th>Sonuç</th></tr></thead>
  <tbody>
    <tr><td><code>==</code></td><td>Eşit</td><td><code>7 == 7.0</code></td><td><code>True</code></td></tr>
    <tr><td><code>!=</code></td><td>Eşit değil</td><td><code>7 != 7</code></td><td><code>False</code></td></tr>
    <tr><td><code>&lt;</code> &nbsp; <code>&gt;</code></td><td>Küçük, büyük</td><td><code>3 &lt; 7</code></td><td><code>True</code></td></tr>
    <tr><td><code>&lt;=</code></td><td>Küçük ya da eşit</td><td><code>7 &lt;= 7</code></td><td><code>True</code></td></tr>
    <tr><td><code>&gt;=</code></td><td>Büyük ya da eşit</td><td><code>3 &gt;= 7</code></td><td><code>False</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>Karşılaştırmanın sonucu her zaman bir <code>bool</code> değeridir.</li>
  <li><code>=</code> atama yapar, <code>==</code> eşitliği sorar.</li>
  <li>Aralık denetimi matematikteki gibi yazılabilir: <code>0 &lt;= puan &lt;= 100</code></li>
</ul>'''),
('Karşılaştırma', 'Dizgileri Karşılaştırmak', '', '''
[[repl]]
"elma" == "Elma"
"armut" < "elma"
"Zonguldak" < "ankara"
"çay" < "zeytin"
"10" < "9"
[[/repl]]
<ul style="margin-top:12px">
  <li>Dizgiler, sözlükteki gibi ilk farklı karaktere bakılarak karşılaştırılır.</li>
  <li>Sırayı karakterlerin sayısal kodu belirler. Büyük harfler küçüklerden önce, <code>ç</code>, <code>ğ</code>, <code>ş</code> gibi harfler <code>z</code>'den sonra gelir.</li>
  <li><code>"10"</code> ile <code>"9"</code> birer metindir; sayı olarak karşılaştırmak için önce <code>int</code> ile çevrilir.</li>
</ul>'''),
('if ve else', 'if ve else', '', '''
[[py girdi="19"]]
sicaklik = int(input("Sıcaklık: "))
if sicaklik >= 25:
    print("Hava sıcak.")
else:
    print("Hava serin.")
print("Ölçüm tamamlandı.")
[[/py]]
<ul style="margin-top:12px">
  <li>Koşul <code>True</code> ise <code>if</code> altındaki blok, <code>False</code> ise <code>else</code> altındaki blok çalışır.</li>
  <li>Koşulun ve <code>else</code> sözcüğünün sonuna iki nokta konur.</li>
  <li><code>else</code> zorunlu değildir. Yazılmazsa koşul yanlış olduğunda blok atlanır.</li>
  <li>Girintisiz son satır iki durumda da çalışır.</li>
</ul>'''),
('if ve else', 'Blok ve Girinti', '', '''
<div class="py-cols">
<div><h3>İki satır da bloğun içinde</h3>
[[py]]
stok = 12
if stok < 5:
    print("Stok azaldı.")
    print("Sipariş verildi.")
print("Bitti.")
[[/py]]</div>
<div><h3>İkinci satır bloğun dışında</h3>
[[py]]
stok = 12
if stok < 5:
    print("Stok azaldı.")
print("Sipariş verildi.")
print("Bitti.")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>Aynı miktarda girintili satırlar bir <strong>blok</strong> oluşturur; geleneksel girinti dört boşluktur.</li>
  <li>Sağdaki program hata vermez, ancak stok yeterliyken de sipariş verir.</li>
  <li>Boş blok yazılamaz. Şimdilik bir şey yapılmayacaksa <code>pass</code> konur.</li>
</ul>'''),
('elif', 'İkiden Çok Seçenek: elif', 'Adım adım', '''
[[iz]]
desi = 8  #: Paketin büyüklüğü 8 desi.
if desi <= 3:  #: 8 ≤ 3 yanlış, sonraki koşula geçilir.
    ucret = 70
elif desi <= 10:  #: 8 ≤ 10 doğru, bu blok seçilir.
    ucret = 95  #: Ücret belirlendi.
elif desi <= 20:
    ucret = 140
else:
    ucret = 210
print(ucret)  #: Kalan koşullara bakılmadan buraya gelindi.
[[/iz]]
<p style="margin-top:10px">Koşullar yukarıdan aşağıya denenir ve yalnız <strong>ilk doğru</strong> olanın bloğu çalışır. Hiçbiri doğru değilse <code>else</code> bloğuna girilir.</p>'''),
('elif', 'Koşulların Sırası', '', '''
<div class="py-cols">
<div><h3>Yanlış sıra</h3>
[[py]]
puan = 92
if puan >= 50:
    print("Geçti")
elif puan >= 85:
    print("Pekiyi")
[[/py]]</div>
<div><h3>Doğru sıra</h3>
[[py]]
puan = 92
if puan >= 85:
    print("Pekiyi")
elif puan >= 50:
    print("Geçti")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>Soldaki programda 85 ve üstü puanlar ilk koşula takılır, ikinci blok hiç çalışmaz.</li>
  <li>Dar koşul önce, geniş koşul sonra yazılır.</li>
  <li><code>elif</code> yerine ayrı <code>if</code> yazılırsa koşulların hepsi denenir ve birden çok blok çalışabilir.</li>
</ul>'''),
('Mantıksal işleçler', 'and, or, not', '', '''
<table class="ds-deck__table">
  <thead><tr><th><code>a</code></th><th><code>b</code></th><th><code>a and b</code></th><th><code>a or b</code></th><th><code>not a</code></th></tr></thead>
  <tbody>
    <tr><td>True</td><td>True</td><td>True</td><td>True</td><td>False</td></tr>
    <tr><td>True</td><td>False</td><td>False</td><td>True</td><td>False</td></tr>
    <tr><td>False</td><td>True</td><td>False</td><td>True</td><td>True</td></tr>
    <tr><td>False</td><td>False</td><td>False</td><td>False</td><td>True</td></tr>
  </tbody>
</table>
[[py]]
yas = 16
ogrenci = True
print(yas < 7 or yas >= 65)
print(yas < 25 and ogrenci)
[[/py]]
<ul style="margin-top:10px">
  <li>Öncelik sırası: karşılaştırmalar, <code>not</code>, <code>and</code>, <code>or</code>.</li>
  <li><code>and</code> ile <code>or</code> birlikte kullanıldığında parantez anlamı açık kılar.</li>
</ul>'''),
('Mantıksal işleçler', 'Kısa Devre ve in', '', '''
[[py]]
toplam = 240
adet = 0
if adet != 0 and toplam / adet > 50:
    print("Ortalama yüksek")
else:
    print("Ortalama yüksek değil ya da veri yok")
print("@" in "deniz@ornek.com")
print("z" not in "elma")
[[/py]]
<ul style="margin-top:12px">
  <li><code>and</code>, sol taraf yanlışsa sağa bakmaz. Burada sıfıra bölme bu sayede yapılmaz.</li>
  <li><code>or</code>, sol taraf doğruysa sağa bakmaz. Bu davranışa <strong>kısa devre</strong> denir.</li>
  <li><code>in</code>, bir metnin başka bir metnin içinde geçip geçmediğini sorar.</li>
</ul>'''),
('Mantıksal işleçler', 'Değeri Koşul Olarak Kullanmak', '', '''
[[py]]
ad = ""
if ad:
    print("Merhaba", ad)
else:
    print("Ad girilmedi")

kalan = 17 % 5
if kalan:
    print("Tam bölünmez, kalan:", kalan)
[[/py]]
<ul style="margin-top:12px">
  <li>Koşul bir <code>bool</code> değilse Python onu kendiliğinden <code>bool</code> değerine çevirir.</li>
  <li><code>0</code>, <code>0.0</code>, <code>""</code> ve <code>None</code> yanlış; öteki sayılar ve dizgiler doğru sayılır.</li>
  <li><code>if ad:</code> adın boş olmadığını, <code>if not ad:</code> boş olduğunu denetler.</li>
  <li>Klavyeden okunan <code>"0"</code> bir dizgidir ve doğru sayılır.</li>
</ul>'''),
('Mantıksal işleçler', 'or ile Yapılan Hata', '', '''
<div class="py-cols">
<div><h3>Yanlış</h3>
[[py]]
gun = "salı"
if gun == "cumartesi" or "pazar":
    print("Hafta sonu")
else:
    print("Hafta içi")
[[/py]]</div>
<div><h3>Doğru</h3>
[[py]]
gun = "salı"
if gun == "cumartesi" or gun == "pazar":
    print("Hafta sonu")
else:
    print("Hafta içi")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>Soldaki koşul <code>(gun == "cumartesi") or "pazar"</code> olarak okunur.</li>
  <li><code>"pazar"</code> boş olmayan bir dizgidir ve koşulda doğru sayılır; koşul hiçbir gün yanlış çıkmaz.</li>
  <li>Karşılaştırma <code>or</code> işlecinin iki yanında da tam yazılır.</li>
</ul>'''),
('İç içe koşullar', 'İç İçe Koşullar', '', '''
[[py]]
uye = True
tutar = 640
if uye:
    if tutar >= 500:
        indirim = 15
    else:
        indirim = 5
else:
    indirim = 0
print(f"İndirim: %{indirim}")
[[/py]]
<ul style="margin-top:12px">
  <li>İçteki <code>if</code> yalnız dıştaki koşul doğruysa denenir.</li>
  <li>Her <code>else</code>, aynı girintideki <code>if</code> deyimine aittir.</li>
  <li>İç içe iki <code>if</code> arasında başka satır ve <code>else</code> yoksa koşullar <code>and</code> ile birleştirilebilir.</li>
</ul>'''),
('İç içe koşullar', 'Koşullu İfade', '', '''
[[py]]
sayi = 37
tur = "çift" if sayi % 2 == 0 else "tek"
print(sayi, "sayısı", tur)

a = 12
b = 30
buyuk = a if a > b else b
print("Büyük olan:", buyuk)
[[/py]]
<ul style="margin-top:12px">
  <li>Koşullu ifade iki değerden birini seçer: <code>değer1 if koşul else değer2</code></li>
  <li>Kısa seçimlerde kullanılır; uzun koşullarda <code>if</code> ve <code>else</code> blokları daha okunaklıdır.</li>
  <li><code>else</code> kısmı burada zorunludur, çünkü ifadenin her durumda bir değeri olmalıdır.</li>
</ul>'''),
('match', 'match Deyimi', '', '''
[[py girdi="6"]]
ay = int(input("Ay (1-12): "))
match ay:
    case 12 | 1 | 2:
        print("Kış")
    case 6 | 7 | 8:
        print("Yaz")
    case _:
        print("İlkbahar ya da sonbahar")
[[/py]]
<ul style="margin-top:12px">
  <li>Değer, <code>case</code> satırlarıyla yukarıdan aşağıya karşılaştırılır; ilk uyan blok çalışır.</li>
  <li><code>|</code> aynı bloğa giden seçenekleri ayırır.</li>
  <li><code>_</code> her değere uyar ve en sona yazılır; öteki satırlara uymayan değerleri karşılar.</li>
  <li>Blok bitince <code>match</code> deyiminden çıkılır. Bu deyim Python 3.10 ve sonraki sürümlerde vardır.</li>
</ul>'''),
('match', 'Koşullu case Satırı', '', '''
[[py]]
bakiye = -40
match bakiye:
    case 0:
        print("Hesap boş")
    case tutar if tutar < 0:
        print("Borç:", -tutar)
    case tutar:
        print("Kullanılabilir:", tutar)
[[/py]]
<ul style="margin-top:12px">
  <li><code>case</code> satırındaki yalın bir ad karşılaştırılmaz; gelen değer o ada bağlanır.</li>
  <li>Satıra <code>if</code> eklenirse blok ancak bu koşul da doğruysa seçilir.</li>
  <li>Belirli değerler arasından seçim için <code>match</code>, aralıklar için <code>if</code> ve <code>elif</code> daha uygundur.</li>
</ul>'''),
('elif', 'Bölümün Uygulaması: Otopark Ücreti', '', '''
[[py girdi="3.5|e"]]
saat = float(input("Saat: "))
abone = input("Abone mi? (e/h): ")
if saat <= 1:
    ucret = 60
elif saat <= 4:
    ucret = 110
else:
    ucret = 180
if abone == "e":
    ucret = ucret / 2
print(f"Ücret: {ucret:.2f} TL")
[[/py]]
<p style="margin-top:12px">Süreye göre tek bir ücret geçerlidir, bu yüzden <code>elif</code> kullanılır. Abonelik süreye bağlı değildir ve ayrı bir <code>if</code> ile denetlenir.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Karşılaştırmalar <code>True</code> ya da <code>False</code> verir; eşitlik <code>==</code> ile sorulur.</li>
  <li><code>if</code> bloğu koşul doğruysa, <code>else</code> bloğu yanlışsa çalışır.</li>
  <li><code>if</code>, <code>elif</code>, <code>else</code> zincirinde yalnız ilk doğru koşulun bloğu çalışır; sıra sonucu etkiler.</li>
  <li><code>and</code> iki koşulun da, <code>or</code> en az birinin doğru olmasını ister; <code>not</code> sonucu ters çevirir.</li>
  <li>Koşulda sıfır, boş dizgi ve <code>None</code> yanlış; öteki sayılar ve dizgiler doğru sayılır.</li>
  <li>Girinti, bir satırın hangi bloğa ait olduğunu belirler.</li>
  <li><code>match</code>, bir değeri belirli seçeneklerle karşılaştırır; <code>case _</code> geri kalan her şeye uyar.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>: More Control Flow Tools, docs.python.org/3/tutorial/controlflow.html.</li>
  <li>Python Software Foundation, <em>The Python Language Reference</em>: Compound Statements, docs.python.org/3/reference/compound_stmts.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Önceki bölümlerdeki programlar her çalıştırıldığında aynı satırları aynı sırayla yürütüyordu. Bu bölümde programın verilere bakarak farklı yollar izlemesi sağlanır. Önce karşılaştırma işleçleriyle koşul kurulur, ardından <code>if</code>, <code>elif</code> ve <code>else</code> yapıları incelenir. Birden çok koşulu birleştiren mantıksal işleçler ve iç içe koşullar bunları izler. Son kısımda, bir değerin seçeneklerle karşılaştırıldığı <code>match</code> deyimi tanıtılır.'
CIKTILAR = [
    ('Koşullar', 'Karşılaştırma ve mantıksal işleçlerle bir koşul kurmak ve sonucunu bulmak.'),
    ('Seçim', '<code>if</code>, <code>elif</code> ve <code>else</code> ile programın izleyeceği yolu belirlemek.'),
    ('İç içe yapılar', 'Birbirine bağlı kararları yazmak, gereksiz iç içeliği sadeleştirmek.'),
    ('match', 'Belirli seçenekler arasından yapılan seçimleri <code>match</code> ile yazmak.'),
]
NOT = [
('Koşul kurma', '''
<h3>Karşılaştırma işleçleri</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 3.1</span>
<p><strong>Koşul</strong>, sonucu doğru ya da yanlış olarak yorumlanan bir ifadedir. Programın hangi satırları çalıştıracağı koşulun sonucuna göre belirlenir.</p></div>
<p>En basit koşullar iki değeri karşılaştırır. Sonuç, Bölüm 2'de tanıtılan <code>bool</code> tipindedir:</p>
[[py]]
puan = 62
print(puan >= 50)
print(puan == 100)
print(puan != 0)
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 3.1: Karşılaştırma işleçleri.</caption>
<thead><tr><th scope="col">İşleç</th><th scope="col">Anlamı</th><th scope="col">Örnek</th><th scope="col">Sonuç</th></tr></thead><tbody>
<tr><th scope="row"><code>==</code></th><td>Eşit</td><td><code>7 == 7.0</code></td><td><code>True</code></td></tr>
<tr><th scope="row"><code>!=</code></th><td>Eşit değil</td><td><code>7 != 7</code></td><td><code>False</code></td></tr>
<tr><th scope="row"><code>&lt;</code></th><td>Küçük</td><td><code>3 &lt; 7</code></td><td><code>True</code></td></tr>
<tr><th scope="row"><code>&gt;</code></th><td>Büyük</td><td><code>3 &gt; 7</code></td><td><code>False</code></td></tr>
<tr><th scope="row"><code>&lt;=</code></th><td>Küçük ya da eşit</td><td><code>7 &lt;= 7</code></td><td><code>True</code></td></tr>
<tr><th scope="row"><code>&gt;=</code></th><td>Büyük ya da eşit</td><td><code>3 &gt;= 7</code></td><td><code>False</code></td></tr>
</tbody></table></div>
<p>Sınır değerin koşula dahil olup olmadığı baştan belirlenmelidir. En az 50 alanların geçtiği bir derste koşul <code>puan &gt;= 50</code> biçimindedir. <code>puan &gt; 50</code> yazılırsa tam 50 alan öğrenci kalmış görünür ve bu yanlış, 62 ya da 40 gibi değerlerle yapılan denemelerde ortaya çıkmaz.</p>
<p>Bir değerin iki sınır arasında olup olmadığı, matematikteki yazıma benzer biçimde sorulabilir. Aşağıdaki karşılaştırma, puanın hem 0'dan küçük olmadığını hem de 100'ü aşmadığını denetler:</p>
[[py]]
puan = 62
print(0 <= puan <= 100)
[[/py]]
<h3>Dizgilerin karşılaştırılması</h3>
<p>Dizgilerin eşit sayılması için bütün karakterlerinin aynı olması gerekir; büyük ve küçük harf farkı da eşitliği bozar. <code>&lt;</code> ve <code>&gt;</code> işleçleri ise ilk farklı karaktere bakar, sözlük sırasına benzer bir sonuç verir.</p>
[[py]]
print("elma" == "Elma")
print("armut" < "elma")
print("Zonguldak" < "ankara")
print("çay" < "zeytin")
[[/py]]
<p>Sırayı karakterlerin sayısal kodları belirler. Büyük harflerin kodu küçük harflerinkinden daha küçüktür; <code>ç</code>, <code>ğ</code>, <code>ş</code> gibi harflerin kodu ise <code>z</code> harfininkinden büyüktür. Üçüncü satırın <code>True</code>, dördüncü satırın <code>False</code> olması bundandır. Türkçe alfabeye uygun sıralama ayrı bir iştir ve Bölüm 6'da ele alınır.</p>
<p>Sayı ile dizgi eşit olmaz: <code>7 == "7"</code> sonucu <code>False</code>'tur. <code>7 &lt; "8"</code> ise <code>TypeError</code> verir, çünkü sayı ile metin arasında bir sıra tanımlı değildir. <code>input</code> ile alınan değerler bu yüzden karşılaştırmadan önce sayıya çevrilir.</p>
'''),
('if ve else', '''
<p><code>if</code> deyimi, koşul doğru olduğunda çalışacak satırları belirler. Koşuldan sonra iki nokta konur, çalışacak satırlar içeriden yazılır:</p>
[[py girdi="3"]]
stok = int(input("Stok: "))
if stok < 5:
    print("Stok azaldı.")
print("Denetim bitti.")
[[/py]]
<p>Stok 5 ya da daha fazlaysa içerideki satır atlanır, son satır yine çalışır. İki durumda da bir iş yapılacaksa <code>else</code> eklenir:</p>
[[py girdi="19"]]
sicaklik = int(input("Sıcaklık: "))
if sicaklik >= 25:
    print("Hava sıcak.")
else:
    print("Hava serin.")
[[/py]]
<p><code>else</code> için ayrı bir koşul yazılmaz; <code>if</code> koşulunun sağlanmadığı bütün durumları kapsar. İki bloktan her zaman tam olarak biri çalışır.</p>
<h3>Blok ve girinti</h3>
<p>Aynı miktarda içeriden başlayan ardışık satırlar bir <strong>blok</strong> oluşturur. Birçok dilde bloklar süslü ayraçla gösterilir, Python'da bu işi girinti görür. Geleneksel girinti dört boşluktur; düzenleyicilerin çoğu iki noktadan sonra Enter'a basıldığında bu boşluğu kendisi ekler.</p>
<p>Girintinin değişmesi programın anlamını değiştirir. Aşağıdaki programda ikinci <code>print</code> bloğun dışında kaldığı için stok yeterliyken de çalışır:</p>
[[py]]
stok = 12
if stok < 5:
    print("Stok azaldı.")
print("Sipariş verildi.")
[[/py]]
<p>Python bu durumda ileti vermez, çünkü iki yazım da geçerlidir. Satır, sipariş yalnız stok azaldığında verilecekse içeriden yazılmalıdır.</p>
<p>Tek satırlık bir blok, iki noktanın ardından aynı satıra da yazılabilir: <code>if stok &lt; 5: print("Stok azaldı.")</code>. Bu derste bloklar genellikle alt satırda, girintili yazılır.</p>
<p>Bir blok boş bırakılamaz. İçeriği daha sonra yazılacaksa hiçbir iş yapmayan <code>pass</code> deyimi yer tutar.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Eşitliği tek <code>=</code> ile sormak. Bu işaret atama içindir ve koşulda kabul edilmez:</p>
[[py hata]]
kat = 3
if kat = 3:
    print("Üçüncü kat")
[[/py]]
<p>İleti çoğu zaman düzeltmeyi de önerir: burada <code>==</code> gerekir. İletide geçen <code>:=</code> başka bir işleçtir ve bu derste kullanılmaz. Koşulun sonundaki iki noktanın unutulması da aynı türden bir söz dizimi hatasıdır.</p></div>
'''),
('Çok seçenekli kararlar: elif', '''
<p>Seçenek sayısı ikiyi aştığında <code>if</code> ile <code>else</code> arasına <code>elif</code> kısımları eklenir. Sözcük, <em>else if</em> yazımının kısaltmasıdır. Aşağıdaki program kargo ücretini paketin desisine, yani hacme göre hesaplanan büyüklüğüne bakarak bulur:</p>
[[py girdi="8"]]
desi = int(input("Desi: "))
if desi <= 3:
    ucret = 70
elif desi <= 10:
    ucret = 95
elif desi <= 20:
    ucret = 140
else:
    ucret = 210
print("Ücret:", ucret, "TL")
[[/py]]
<p>Koşullar yukarıdan aşağıya denenir. İlk doğru koşulun bloğu çalışır ve zincirin geri kalanı atlanır. İkinci koşula gelindiğinde ilkinin yanlış olduğu, yani desinin 3'ten büyük olduğu bilinir. Bu nedenle <code>desi &gt; 3 and desi &lt;= 10</code> yazmaya gerek kalmaz.</p>
<h3>Sıranın önemi</h3>
<p>Yalnız ilk doğru koşul seçildiği için koşulların sırası sonucu etkiler. Aşağıdaki programda 92 puan ilk koşulu sağladığından ikinci bloğa hiç ulaşılmaz:</p>
[[py]]
puan = 92
if puan >= 50:
    print("Geçti")
elif puan >= 85:
    print("Pekiyi")
[[/py]]
<p>Doğru sonuç için dar koşul, yani <code>puan &gt;= 85</code>, önce yazılmalıdır.</p>
<h3>elif ile ayrı if deyimleri</h3>
<p><code>elif</code> yerine art arda <code>if</code> yazıldığında her koşul bağımsız olarak denenir ve birden çok blok çalışabilir. Bu bazen istenen davranıştır. Bir siparişe aynı anda birkaç ek hizmet uygulanabilir:</p>
[[py]]
tutar = 900
hediye = True
if tutar >= 750:
    print("Kargo ücretsiz")
if hediye:
    print("Hediye paketi eklendi")
[[/py]]
<p>Seçeneklerden yalnız birinin geçerli olduğu durumlarda <code>elif</code>, birbirinden bağımsız durumlarda ayrı <code>if</code> deyimleri kullanılır.</p>
'''),
('Mantıksal işleçler', '''
<h3>and, or ve not</h3>
<p>Birden çok koşul mantıksal işleçlerle birleştirilir. <code>and</code> iki tarafın da doğru olmasını, <code>or</code> en az bir tarafın doğru olmasını ister. <code>not</code> ise sonucu ters çevirir.</p>
[[py]]
yas = 16
ogrenci = True
print(yas < 7 or yas >= 65)
print(yas < 25 and ogrenci)
print(not ogrenci)
[[/py]]
<p>Bir ifadede önce aritmetik işlemler, sonra karşılaştırmalar, ardından sırasıyla <code>not</code>, <code>and</code> ve <code>or</code> uygulanır. <code>a or b and c</code> yazımı bu nedenle <code>a or (b and c)</code> anlamına gelir. İki işleç bir arada kullanıldığında parantez yazmak yanlış okumayı önler.</p>
<p>Bir koşulun tersini alırken her karşılaştırma ters çevrilir, <code>and</code> ile <code>or</code> da yer değiştirir. Puanın geçerli olması <code>puan &gt;= 0 and puan &lt;= 100</code> koşuluna bağlıysa geçersiz olması <code>puan &lt; 0 or puan &gt; 100</code> ile anlatılır.</p>
<h3>Kısa devre</h3>
<p><code>and</code> işlecinin sol tarafı yanlışsa sonuç bellidir ve sağ taraf hesaplanmaz. <code>or</code> işlecinde de sol taraf doğruysa sağa bakılmaz. <strong>Kısa devre</strong> denen bu davranış, hata verebilecek bir işlemi korumak için kullanılır:</p>
[[py]]
toplam = 240
adet = 0
if adet != 0 and toplam / adet > 50:
    print("Ortalama 50'den büyük")
else:
    print("Ortalama büyük değil ya da veri yok")
[[/py]]
<p>Adet sıfır olduğu için bölme hiç yapılmaz. İki koşul yer değiştirseydi program <code>ZeroDivisionError</code> ile dururdu.</p>
<h3>in işleci</h3>
<p><code>in</code>, bir dizginin başka bir dizgi içinde geçip geçmediğini denetler. Tersi <code>not in</code> ile yazılır:</p>
[[py]]
adres = "deniz@ornek.com"
if "@" in adres and " " not in adres:
    print("Adres biçimi uygun görünüyor")
[[/py]]
<h3>Koşula ad vermek</h3>
<p>Karşılaştırmanın sonucu bir değer olduğuna göre bir değişkende saklanabilir. Uzun bir koşul parçalara ayrılıp her parçaya anlamını belirten bir ad verildiğinde <code>if</code> satırı kolay okunur:</p>
[[py]]
yas = 68
gelir = 21000
yasli = yas >= 65
dusuk_gelir = gelir < 25000
if yasli and dusuk_gelir:
    print("Destek başvurusu yapılabilir")
[[/py]]
<p>Bu adlar zaten <code>True</code> ya da <code>False</code> değerini taşır. <code>if yasli == True:</code> yazmaya gerek yoktur, <code>if yasli:</code> yeterlidir.</p>
<h3>Koşul yerine değer</h3>
<p>Koşul bir <code>bool</code> olmak zorunda değildir. Bölüm 2'deki dönüşüm kuralı burada kendiliğinden uygulanır: sıfır, boş dizgi ve <code>None</code> yanlış, bunların dışındaki sayılar ve dizgiler doğru sayılır. <code>if ad:</code> yazımı, adın boş olup olmadığını denetlemenin yaygın yoludur; <code>if not ad:</code> ise adın boş olduğu durumu yakalar.</p>
[[py]]
adet = "0"    # input ile gelen metin
if adet:
    print("Bir yanıt yazılmış")
if not int(adet):
    print("Yazılan sayı sıfır")
[[/py]]
<p>Dizgi olarak <code>"0"</code> boş değildir, bu yüzden ilk koşul doğrudur. Sayıya çevrilince elde edilen 0 ise yanlış sayılır, <code>not</code> bunu doğruya çevirir. Sıfırın sorulduğu yerde <code>int(adet) == 0</code> yazmak amacı daha açık gösterir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Karşılaştırmanın sol tarafını <code>or</code> işlecinden sonra yinelememek:</p>
[[py]]
gun = "salı"
if gun == "cumartesi" or "pazar":
    print("Hafta sonu")
[[/py]]
<p>Python bu koşulu <code>(gun == "cumartesi") or "pazar"</code> olarak okur. <code>"pazar"</code> boş olmayan bir dizgi olduğundan koşul her gün doğru sayılır. Doğrusu <code>gun == "cumartesi" or gun == "pazar"</code> yazmaktır.</p></div>
'''),
('İç içe koşullar ve koşullu ifade', '''
<h3>İç içe koşullar</h3>
<p>Bir bloğun içinde başka bir <code>if</code> deyimi bulunabilir. İkinci sorunun yalnız ilk sorunun yanıtına göre anlam taşıdığı durumlarda bu yapı kullanılır:</p>
[[py]]
uye = True
tutar = 640
if uye:
    if tutar >= 500:
        indirim = 15
    else:
        indirim = 5
else:
    indirim = 0
print(f"İndirim: %{indirim}")
[[/py]]
<p>Her <code>else</code>, kendisiyle aynı girintide olan <code>if</code> deyimine bağlanır. Tutar yalnız üyeler için sorulduğundan üye olmayanlarda indirim doğrudan sıfırdır.</p>
<p>İç içe yapılar derinleştikçe okunması güçleşir. İki <code>if</code> art arda geliyorsa ve aralarında başka satır ya da <code>else</code> yoksa koşullar <code>and</code> ile birleştirilebilir. <code>if uye:</code> altında yalnız <code>if tutar &gt;= 500:</code> bulunan bir yapı, <code>if uye and tutar &gt;= 500:</code> biçiminde tek satıra iner.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 3.1: Artık yıl</span>
<p>4'e bölünen yıllar artık yıldır. 100'e bölünenler bu kuralın dışında kalır, 400'e bölünenler ise yine artık yıldır. Kural tek bir koşulda toplanabilir:</p>
[[py girdi="1900"]]
yil = int(input("Yıl: "))
if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print(yil, "artık yıldır, şubat 29 gün çeker.")
else:
    print(yil, "artık yıl değildir.")
[[/py]]
<p>1900 hem 4'e hem 100'e bölünür, 400'e bölünmez; bu yüzden artık yıl değildir. Programın doğruluğu 2024, 1900, 2000 ve 2026 gibi her durumu temsil eden değerlerle denetlenir. Bu dört yıl sırasıyla artık, artık değil, artık ve artık değil sonucunu vermelidir.</p></div>
<h3>Koşullu ifade</h3>
<p>Bir değişkene iki değerden biri verilecekse dört satırlık <code>if</code> ve <code>else</code> yapısı tek satırda yazılabilir:</p>
[[py]]
sayi = 37
tur = "çift" if sayi % 2 == 0 else "tek"
print(sayi, "sayısı", tur)
[[/py]]
<p>Koşul doğruysa <code>if</code> sözcüğünün solundaki, yanlışsa <code>else</code> sözcüğünün sağındaki değer alınır. Bu yazım kısa seçimler için uygundur. Birkaç koşul iç içe geçtiğinde bilinen blok yapısı daha okunaklı olur.</p>
'''),
('match deyimi', '''
<p>Bir değer belirli seçeneklerle tek tek karşılaştırılacaksa uzun bir <code>elif</code> zinciri yerine <code>match</code> kullanılabilir:</p>
[[py girdi="6"]]
ay = int(input("Ay (1-12): "))
match ay:
    case 12 | 1 | 2:
        print("Kış")
    case 3 | 4 | 5:
        print("İlkbahar")
    case 6 | 7 | 8:
        print("Yaz")
    case 9 | 10 | 11:
        print("Sonbahar")
    case _:
        print("Böyle bir ay yok.")
[[/py]]
<p><code>match</code> sözcüğünden sonraki değer, <code>case</code> satırlarındaki kalıplarla sırayla karşılaştırılır. İlk uyan bloğun ardından deyimden çıkılır, sonraki <code>case</code> satırlarına bakılmaz. Dikey çizgi, aynı bloğa giden kalıpları ayırır. Alt çizgi her değere uyar ve geri kalan durumlar için en sona yazılır. <code>case _</code> bulunmuyorsa ve hiçbir kalıp uymuyorsa <code>match</code> bir şey yapmadan biter. Deyim dile Python 3.10 ile eklenmiştir; daha eski sürümlerde <code>SyntaxError</code> oluşur.</p>
<h3>Kalıba koşul eklemek</h3>
<p><code>case</code> satırında bir değer yerine yalın bir ad bulunursa gelen değer o ada bağlanır. Sonuna <code>if</code> ile bir koşul eklenebilir:</p>
[[py]]
bakiye = -40
match bakiye:
    case 0:
        print("Hesap boş")
    case tutar if tutar < 0:
        print("Borç:", -tutar)
    case tutar:
        print("Kullanılabilir:", tutar)
[[/py]]
<p>Bu örnek <code>if</code> ve <code>elif</code> ile de aynı açıklıkta yazılabilir. Genel olarak aralıklar ve birleşik koşullar için <code>if</code>, menü seçimi ya da komut adı gibi belirli değerler için <code>match</code> yeğlenir. Listeleri ve sözlükleri parçalarına ayıran daha gelişmiş kalıplar da vardır; bunlar sonraki bölümlerdeki veri yapılarını gerektirir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p><code>case</code> satırında bir değişkenin değeriyle karşılaştırma yapılacağını sanmak:</p>
[[py hata]]
DUR = "kırmızı"
isik = "yeşil"
match isik:
    case DUR:
        print("Araç durur")
    case _:
        print("Araç geçer")
[[/py]]
<p>Yalın ad her değere uyduğu için sonraki <code>case</code> satırına hiç ulaşılamaz. Python bunu söz dizimi hatası sayar ve programı başlatmaz. Karşılaştırılacak değer <code>case "kırmızı":</code> biçiminde doğrudan yazılmalı ya da <code>if isik == DUR:</code> kullanılmalıdır.</p></div>
<h3>Uygulama: otopark ücreti</h3>
<p>Aşağıdaki program bölümde anlatılan yapıları birleştirir. Önce verinin geçerli olup olmadığına bakılır, ücret süreye göre seçilir, en sonda abone indirimi uygulanır:</p>
[[py girdi="3.5|e"]]
saat = float(input("Saat: "))
abone = input("Abone mi? (e/h): ")

if saat <= 0:
    print("Süre geçersiz.")
else:
    if saat <= 1:
        ucret = 60
    elif saat <= 4:
        ucret = 110
    else:
        ucret = 180
    if abone == "e":
        ucret = ucret / 2
    print(f"Ücret: {ucret:.2f} TL")
[[/py]]
<p>Süre basamakları birbirini dışladığı için <code>elif</code> ile, abonelik ise süreden bağımsız olduğu için ayrı bir <code>if</code> ile yazılmıştır. Böyle bir program denenirken sınır değerlere özellikle bakılır: 1 saat 60 TL, 4 saat 110 TL vermeli, 4.5 saat ise son basamağa geçmelidir.</p>
'''),
('Özet', '''
<ul>
<li>Koşul, sonucu doğru ya da yanlış olarak yorumlanan bir ifadedir. Eşitlik <code>==</code> ile sorulur, <code>=</code> atama yapar.</li>
<li><code>if</code> bloğu koşul doğruysa, <code>else</code> bloğu yanlışsa çalışır. Bloğun sınırlarını girinti belirler.</li>
<li><code>elif</code> zincirinde koşullar sırayla denenir ve yalnız ilk doğru olanın bloğu çalışır.</li>
<li><code>and</code> iki koşulu da, <code>or</code> en az birini ister; <code>not</code> sonucu ters çevirir. Sonuç sol taraftan belliyse sağ taraf hesaplanmaz.</li>
<li>Bir değer tek başına koşul olabilir: sıfır, boş dizgi ve <code>None</code> yanlış, öteki sayılar ve dizgiler doğru sayılır.</li>
<li><code>x == 1 or 2</code> yazımı iki karşılaştırma yapmaz; ikinci karşılaştırma da tam yazılır.</li>
<li>İç içe koşullar birbirine bağlı kararlar içindir; bazıları <code>and</code> ile sadeleşir.</li>
<li>Koşullu ifade iki değerden birini seçer: <code>a if koşul else b</code>.</li>
<li><code>match</code> bir değeri belirli kalıplarla karşılaştırır; <code>case _</code> kalan durumları karşılar.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\nx = 15\nif x % 3 == 0:\n    print("üç")\nif x % 5 == 0:\n    print("beş")\nelif x > 10:\n    print("büyük")\n[[/py]]',
 '<p><code>üç</code> ve <code>beş</code> alt alta yazılır. İki <code>if</code> birbirinden bağımsızdır, ikisi de denenir. <code>elif</code> ikinci <code>if</code> deyimine bağlıdır; onun koşulu doğru çıktığı için atlanır.</p>'),
('<p>Girilen üç sayının en büyüğünü yalnız <code>if</code> kullanarak bulan program nasıl yazılır?</p>',
 '[[py girdi="8|21|13"]]\na = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nen_buyuk = a\nif b > en_buyuk:\n    en_buyuk = b\nif c > en_buyuk:\n    en_buyuk = c\nprint("En büyük:", en_buyuk)\n[[/py]]<p>İlk sayı geçici olarak en büyük kabul edilir, daha büyüğü görüldükçe değer güncellenir. Aynı düşünce Bölüm 4\'te döngülerle çok sayıda değere uygulanır.</p>'),
('<p><code>not (yas &gt;= 18 and kayitli)</code> koşulu, parantezin önünde <code>not</code> bulunmadan nasıl yazılır?</p>',
 '<p><code>yas &lt; 18 or not kayitli</code>. Tersi alınırken her parça ters çevrilir, <code>and</code> yerine <code>or</code> gelir.</p>'),
('<p>Vücut sıcaklığı 35.5 ile 37.5 arasındaysa (sınırlar dahil) <code>normal</code>, altındaysa <code>düşük</code>, üstündeyse <code>yüksek</code> yazan program nasıl olur?</p>',
 '[[py girdi="38.2"]]\nderece = float(input("Derece: "))\nif derece < 35.5:\n    print("düşük")\nelif derece <= 37.5:\n    print("normal")\nelse:\n    print("yüksek")\n[[/py]]<p>İkinci koşula gelindiğinde derecenin 35.5\'ten küçük olmadığı bilindiği için yalnız üst sınıra bakılır.</p>'),
('<p>Kullanıcının yazdığı <code>ekle</code>, <code>sil</code> ya da <code>çık</code> komutuna göre farklı bir ileti yazan, başka bir komutta uyarı veren program <code>match</code> ile nasıl yazılır?</p>',
 '[[py girdi="sil"]]\nkomut = input("Komut: ")\nmatch komut:\n    case "ekle":\n        print("Kayıt eklendi")\n    case "sil":\n        print("Kayıt silindi")\n    case "çık":\n        print("Program kapanıyor")\n    case _:\n        print("Bilinmeyen komut:", komut)\n[[/py]]'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, More Control Flow Tools, <a href="https://docs.python.org/3/tutorial/controlflow.html">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>The Python Language Reference</em>, Compound Statements, <a href="https://docs.python.org/3/reference/compound_stmts.html">docs.python.org/3/reference/compound_stmts.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, Built-in Types, <a href="https://docs.python.org/3/library/stdtypes.html">docs.python.org/3/library/stdtypes.html</a>: karşılaştırmalar ve mantıksal işleçler.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

K, F, E, L, N, M = 'Karşılaştırma', 'if ve else', 'elif', 'Mantıksal işleçler', 'İç içe koşullar', 'match'
SORULAR = [
dict(tur='mc', konu=K, ad='Metinlerin Sırası', soru='<p class="dsq-q"><code>"100" &lt; "20"</code> ifadesinin sonucu nedir?</p>',
     sik=['<code>False</code>, çünkü 100 sayısı 20\'den büyüktür', '<code>True</code>, çünkü <code>"1"</code> karakteri <code>"2"</code>\'den önce gelir', '<code>TypeError</code>, çünkü metinler sıralanamaz', '<code>True</code>, çünkü uzun metin küçük sayılır'], dogru=1,
     neden='İki değer de dizgidir ve ilk farklı karaktere bakılır. Sayı olarak karşılaştırmak için <code>int</code> ile çevrilmeleri gerekir.'),
dict(tur='klasik', konu=K, ad='Açılmayan Kapı', yan=True, soru='<p class="dsq-q">Kullanıcı doğru kodu yazdığı hâlde kapı açılmaz. Neden?</p>[[py girdi="4512"]]\nkod = input("Kapı kodu: ")\nif kod == 4512:\n    print("Kapı açıldı")\nelse:\n    print("Kod yanlış")\n[[/py]]',
     cevap='<p><code>input</code> dizgi verir. <code>"4512" == 4512</code> karşılaştırmasında bir yanda metin, öteki yanda sayı vardır; sonuç her zaman <code>False</code> olur ve ileti çıkmaz.</p><p>Kod ile hesap yapılmayacağı için metin olarak karşılaştırılması yeterlidir:</p><pre>if kod == "4512":</pre>'),
dict(tur='kod', konu=F, ad='Girintinin Etkisi', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nhiz = 40\nif hiz > 50:\n    print("Hızlı")\n    print("Ceza")\nprint("Yola devam")\n[[/py]]',
     cevap='<pre>Yola devam</pre><p>Koşul yanlış olduğundan bloktaki iki satır da atlanır. Son satır bloğun dışındadır, koşuldan bağımsız çalışır.</p>'),
dict(tur='iz', konu=F, ad='Art Arda İki if', soru='<p class="dsq-q">İkinci koşul hangi değerle denetlenir? Program ne yazar?</p>',
     kod='[[iz]]\nfiyat = 900  #: Başlangıç fiyatı.\nif fiyat > 500:  #: 900 &gt; 500 doğru, blok çalışır.\n    fiyat = fiyat - 100  #: Fiyat 800 oldu.\nif fiyat > 700:  #: Ayrı bir <code>if</code>: güncel değerle, 800 ile denetlenir.\n    fiyat = fiyat - 50  #: İkinci indirim de uygulandı.\nprint(fiyat)  #: <code>elif</code> yazılsaydı ikinci blok atlanır, 800 yazılırdı.\n[[/iz]]'),
dict(tur='iz', konu=E, ad='elif Zinciri', soru='<p class="dsq-q">Hangi satırlar çalışır? Program ne yazar?</p>',
     kod='[[iz]]\npuan = 74  #: Puan 74.\nif puan >= 85:  #: Yanlış; sonraki koşula geçilir.\n    harf = "A"\nelif puan >= 70:  #: Doğru; bu blok çalışır.\n    harf = "B"  #: Zincirin geri kalanı atlanır.\nelif puan >= 50:\n    harf = "C"\nelse:\n    harf = "F"\nprint(harf)  #: 74, C koşulunu da sağlar, ancak o koşul denenmemiştir.\n[[/iz]]'),
dict(tur='klasik', konu=E, ad='Hiç Yazılmayan İleti', yan=True, soru='<p class="dsq-q">Program 40 derecede <code>Çok sıcak</code> yazmalıdır, ancak <code>Sıcak</code> yazar. Neden?</p>[[py]]\nderece = 40\nif derece > 25:\n    print("Sıcak")\nelif derece > 35:\n    print("Çok sıcak")\nelse:\n    print("Ilık")\n[[/py]]',
     cevap='<p>35\'ten büyük her değer 25\'ten de büyüktür. İlk koşul bu değerlerin tümünü alır, ikinci bloğa ulaşılamaz.</p><p>Dar koşul başa alınmalıdır:</p><pre>if derece &gt; 35:\n    print("Çok sıcak")\nelif derece &gt; 25:\n    print("Sıcak")</pre>'),
dict(tur='klasik', konu=E, ad='Maç Sonucu', yan=True, soru='<p class="dsq-q">Ev sahibi ve konuk takımın gol sayılarını okuyup <code>Ev sahibi kazandı</code>, <code>Konuk kazandı</code> ya da <code>Berabere</code> yazan bir program yazın.</p>',
     cevap='[[py girdi="1|3"]]\nev = int(input("Ev sahibi: "))\nkonuk = int(input("Konuk: "))\nif ev > konuk:\n    print("Ev sahibi kazandı")\nelif ev < konuk:\n    print("Konuk kazandı")\nelse:\n    print("Berabere")\n[[/py]]<p>Üç durumdan yalnız biri gerçekleşir. İlk iki koşul yanlışsa goller eşittir, <code>else</code> için ayrıca koşul gerekmez.</p>'),
dict(tur='mc', konu=L, ad='Öncelik', soru='<p class="dsq-q"><code>True or False and False</code> ifadesinin sonucu nedir?</p>',
     sik=['<code>False</code>', '<code>None</code>', '<code>SyntaxError</code>', '<code>True</code>'], dogru=3,
     neden='<code>and</code>, <code>or</code> işlecinden önce uygulanır: <code>True or (False and False)</code>. Sol taraf doğru olduğu için sonuç <code>True</code>\'dur.'),
dict(tur='kod', konu=L, ad='Kısa Devre', soru='<p class="dsq-q">Aşağıdaki program hatasız çalışır. <code>and</code> işlecinin iki yanı yer değiştirirse hata oluşur. Neden?</p>[[py]]\nkisi = 0\nif kisi > 0 and 100 / kisi > 10:\n    print("Kişi başına 10\'dan çok")\nelse:\n    print("Hesap yapılmadı ya da pay küçük")\n[[/py]]',
     cevap='<p><code>kisi &gt; 0</code> yanlış olduğunda <code>and</code> sağ tarafı hesaplamaz, bölme yapılmaz. <code>100 / kisi &gt; 10 and kisi &gt; 0</code> yazımında ise bölme önce gelir ve <code>ZeroDivisionError</code> oluşur.</p>'),
dict(tur='kod', konu=L, ad='Boş ve Dolu Değerler', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nad = ""\npuan = 0\nif ad or puan:\n    print("Bilgi var")\nelse:\n    print("Bilgi yok")\nif "0":\n    print("Dolu")\n[[/py]]',
     cevap='<pre>Bilgi yok\nDolu</pre><ul><li>Boş dizgi ve sıfır yanlış sayılır; <code>or</code> işlecinin iki yanı da yanlıştır.</li><li><code>"0"</code> bir karakter içeren dizgidir, bu yüzden doğru sayılır.</li></ul>'),
dict(tur='mc', konu=L, ad='Doğru Koşul', soru='<p class="dsq-q"><code>renk</code> değişkeni <code>"mavi"</code> ya da <code>"yeşil"</code> ise doğru olan koşul hangisidir?</p>',
     sik=['<code>renk == "mavi" or "yeşil"</code>', '<code>renk == ("mavi" and "yeşil")</code>', '<code>renk == "mavi" or renk == "yeşil"</code>', '<code>renk == "mavi" and renk == "yeşil"</code>'], dogru=2,
     neden='Karşılaştırma iki yanda da tam yazılmalıdır. İlk seçenek her renkte doğru sayılır, son seçenek hiçbir renkte sağlanamaz.'),
dict(tur='klasik', konu=N, ad='Sadeleştirme', yan=True, soru='<p class="dsq-q">Aşağıdaki iç içe yapı daha kısa nasıl yazılır?</p>[[py yalniz]]\nyas = 20\nbilet = True\nif yas >= 18:\n    if bilet:\n        print("Girebilir")\n[[/py]]',
     cevap='<p>İki <code>if</code> arasında başka satır ve <code>else</code> bulunmadığı için koşullar birleştirilebilir:</p><pre>if yas &gt;= 18 and bilet:\n    print("Girebilir")</pre><p>Yaşı uygun olup bileti olmayanlara ayrı bir ileti verilecekse iç içe yapı korunur.</p>'),
dict(tur='kod', konu=N, ad='Koşullu İfade', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nadet = 1\nek = "" if adet == 1 else " toplam"\nprint(f"{adet} ürün{ek}")\nadet = 4\nprint(f"{adet} ürün{ek}")\n[[/py]]',
     cevap='<pre>1 ürün\n4 ürün</pre><p><code>ek</code> yalnız ikinci satırda, <code>adet</code> 1 iken hesaplanmıştır. <code>adet</code> sonradan değişse de <code>ek</code> boş dizgi olarak kalır.</p>'),
dict(tur='mc', konu=M, ad='Uymayan Değer', soru='<p class="dsq-q">Hiçbir <code>case</code> kalıbı değere uymuyor ve <code>case _</code> yazılmamışsa ne olur?</p>',
     sik=['<code>match</code> bir şey yapmadan biter', 'Program <code>ValueError</code> ile durur', 'İlk <code>case</code> bloğu çalıştırılır', 'Son <code>case</code> bloğu çalıştırılır'], dogru=0,
     neden='<code>match</code> için bütün durumların karşılanması zorunlu değildir. Uyan kalıp yoksa program <code>match</code> deyiminden sonraki satırla sürer.'),
dict(tur='klasik', konu=M, ad='if ya da match', yan=True, soru='<p class="dsq-q">Haftanın gününe göre çalışma saatini yazan program <code>match</code> ile nasıl yazılır? Hafta içi 09-18, cumartesi 10-14, pazar kapalıdır.</p>',
     cevap='[[py]]\ngun = "cumartesi"\nmatch gun:\n    case "cumartesi":\n        print("10-14")\n    case "pazar":\n        print("Kapalı")\n    case _:\n        print("09-18")\n[[/py]]<p>Karşılaştırma belirli değerlerle yapıldığı için <code>match</code> uygundur. Yanlış yazılan bir gün de son satıra düşer; bu istenmiyorsa beş gün <code>|</code> ile ayrıca yazılır.</p>'),
]
