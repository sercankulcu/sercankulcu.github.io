OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 5 sunumu: fonksiyon tanımlama ve çağırma, parametreler, dönüş değeri, varsayılan argümanlar, kapsam ve programı bölme.',
    'not': 'Python ile Programlama dersi Bölüm 5 ders notu: def, parametre ve argüman, return, varsayılan ve adla verilen argümanlar, yerel ve genel kapsam, belge dizgisi.',
    'soru': 'Python ile Programlama dersi Bölüm 5 çalışma soruları: fonksiyon çağrısı, dönüş değeri, varsayılan argümanlar ve kapsam üzerine cevaplı sorular.',
}
KONULAR = ['Tanımlama ve çağırma', 'Parametreler', 'Dönüş değeri', 'Varsayılan ve adla verilen argümanlar', 'Kapsam', 'Problemi bölme']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Tanımlama</strong><p><code>def</code> ile fonksiyon tanımlamak ve çağrının hangi sırayla yürüdüğünü izlemek.</p></div>
  <div class="ds-deck__card"><strong>Veri alışverişi</strong><p>Parametre ile değer almak, <code>return</code> ile sonuç döndürmek.</p></div>
  <div class="ds-deck__card"><strong>Argümanlar</strong><p>Varsayılan değerleri ve adla verilen argümanları kullanmak.</p></div>
  <div class="ds-deck__card"><strong>Kapsam ve düzen</strong><p>Yerel ve genel adları ayırt etmek, problemi küçük fonksiyonlara bölmek, hatanın yerini bulmak.</p></div>
</div>'''),
('Tanımlama ve çağırma', 'Fonksiyon Neden Yazılır?', '', '''
<div class="py-cols">
<div><h3>Tekrarlanan kod</h3>[[py]]
print("-" * 20)
print("Fatura")
print("-" * 20)
print("Tutar: 250 TL")
print("-" * 20)
[[/py]]</div>
<div><h3>Fonksiyonla</h3>[[py]]
def cizgi():
    print("-" * 20)

cizgi()
print("Fatura")
cizgi()
print("Tutar: 250 TL")
cizgi()
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li><strong>Tekrar azalır:</strong> çizginin uzunluğu tek yerden değiştirilir.</li>
  <li><strong>Kod adlandırılır:</strong> <code>cizgi()</code> satırı ne yapıldığını söyler.</li>
</ul>'''),
('Tanımlama ve çağırma', 'Tanım ve Çağrı', '', '''
[[py]]
def selamla(ad):
    print("Merhaba", ad)
    print("Derse hoş geldin.")

print("Program başladı")
selamla("Zeynep")
[[/py]]
<ul style="margin-top:12px">
  <li><code>def</code> satırı fonksiyonun adını ve <strong>parametrelerini</strong> verir, iki noktayla biter.</li>
  <li>Girintili satırlar fonksiyonun <strong>gövdesidir</strong>.</li>
  <li>Tanım okunurken gövde çalışmaz; gövde ancak <strong>çağrı</strong> yapılınca çalışır.</li>
  <li>Tanım satırı, ilk çağrıdan önce yürütülmüş olmalıdır.</li>
</ul>'''),
('Tanımlama ve çağırma', 'Bir Çağrının İzlenmesi', 'Adım adım', '''
[[iz]]
def alan(uzun, kisa):  #: Fonksiyon tanımlanır. Gövde henüz çalışmaz.
    sonuc = uzun * kisa  #: <code>sonuc</code> yalnız bu çağrıya ait bir addır.
    return sonuc  #: Değer çağrının yapıldığı yere döner, yerel adlar silinir.

a = alan(5, 3)  #: Çağrı başlar: <code>uzun</code> 5, <code>kisa</code> 3 olur.
b = alan(a, 2)  #: İlk sonuç 15'tir ve ikinci çağrıya argüman olarak verilir.
print(a, b)  #: İki dönüş değeri yazılır.
[[/iz]]'''),
('Parametreler', 'Parametre ve Argüman', '', '''
[[py]]
def ucret(yetiskin, ogrenci):
    toplam = yetiskin * 40 + ogrenci * 20
    print("Toplam:", toplam, "TL")

ucret(2, 1)
ucret(1, 2)
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Parametre</strong> tanımdaki addır, <strong>argüman</strong> çağrıda verilen değerdir.</li>
  <li>Argümanlar parametrelere yazılış sırasına göre bağlanır; sıra değişince sonuç da değişir.</li>
  <li>Argüman bir ifade olabilir; önce hesaplanır, sonra değeri aktarılır.</li>
  <li>Eksik ya da fazla argüman <code>TypeError</code> hatasına yol açar.</li>
</ul>'''),
('Dönüş değeri', 'return ile Sonuç Döndürme', '', '''
[[py]]
def kdv_ekle(tutar):
    return tutar * 120 / 100

defter = kdv_ekle(50)
print(defter)
print(kdv_ekle(200) + kdv_ekle(10))
[[/py]]
<ul style="margin-top:12px">
  <li><code>return</code> hesaplanan değeri çağrının yapıldığı yere gönderir.</li>
  <li>Çağrı, değeri olan bir ifadedir: saklanabilir, toplanabilir, başka bir fonksiyona verilebilir.</li>
  <li><code>return</code> çalışınca fonksiyon biter; aynı akışta ondan sonraki satırlara geçilmez.</li>
</ul>'''),
('Dönüş değeri', 'return ile print Arasındaki Fark', '', '''
<div class="py-cols">
<div><h3>Yalnız yazan</h3>[[py]]
def kare(x):
    print(x * x)

s = kare(4)
print("s =", s)
[[/py]]</div>
<div><h3>Değer döndüren</h3>[[py]]
def kare(x):
    return x * x

s = kare(4)
print("s =", s)
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li><code>print</code> değeri ekrana yazar, programın geri kalanına bir şey vermez.</li>
  <li><code>return</code> bulunmayan fonksiyon <code>None</code> döndürür.</li>
  <li>Hesap yapan fonksiyonun değeri döndürmesi, yazma işinin çağıran yere bırakılması daha kullanışlıdır.</li>
</ul>'''),
('Dönüş değeri', 'Erken Dönüş', '', '''
[[py]]
def asal_mi(n):
    if n < 2:
        return False
    for bolen in range(2, n):
        if n % bolen == 0:
            return False
    return True

print(asal_mi(13), asal_mi(15))
[[/py]]
<ul style="margin-top:12px">
  <li>Bir fonksiyonda birden çok <code>return</code> bulunabilir; ilk ulaşılan geçerlidir.</li>
  <li>Bölen bulununca döngü de fonksiyon da biter.</li>
  <li>Son satıra ancak hiçbir bölen bulunmadığında gelinir.</li>
</ul>'''),
('Dönüş değeri', 'Birden Çok Değer Döndürme', '', '''
[[py]]
def saat_dakika(toplam):
    return toplam // 60, toplam % 60

saat, dakika = saat_dakika(135)
print(saat, "saat", dakika, "dakika")
print(saat_dakika(200))
[[/py]]
<ul style="margin-top:12px">
  <li><code>return</code> satırında virgülle ayrılan değerler birlikte döner.</li>
  <li>Çağrıda aynı sayıda ad yazılırsa değerler sırayla bu adlara atanır.</li>
  <li>Birlikte dönen değerler tek bir <strong>demettir</strong>; parantezli çıktı bunu gösterir. Demetler Bölüm 7'de ele alınır.</li>
</ul>'''),
('Varsayılan ve adla verilen argümanlar', 'Varsayılan Değerler', '', '''
[[py]]
def kdv_ekle(tutar, oran=20):
    return tutar * (100 + oran) / 100

print(kdv_ekle(200))
print(kdv_ekle(200, 10))
[[/py]]
<ul style="margin-top:12px">
  <li>Tanımda <code>oran=20</code> yazılması, argüman verilmediğinde 20 kullanılacağını belirtir.</li>
  <li>Argüman verilirse varsayılan değerin yerini alır.</li>
  <li>Varsayılanı olan parametreler, olmayanlardan <strong>sonra</strong> yazılır; ters sıra <code>SyntaxError</code> verir.</li>
</ul>'''),
('Varsayılan ve adla verilen argümanlar', 'Adla Verilen Argümanlar', '', '''
[[py]]
def bilet(nereden, nereye, kisi=1, donus=False):
    print(nereden, "-", nereye, "|", kisi, "kişi | dönüş:", donus)

bilet("Giresun", "Ankara")
bilet("Giresun", "Ankara", donus=True)
bilet(nereye="İzmir", nereden="Ordu", kisi=3)
[[/py]]
<ul style="margin-top:12px">
  <li>Çağrıda parametrenin adı yazılırsa sıra önemini yitirir.</li>
  <li>Aradaki varsayılan değerler atlanabilir: ikinci çağrıda <code>kisi</code> verilmemiştir.</li>
  <li>Sırayla verilen argümanlar adla verilenlerden önce yazılır.</li>
  <li><code>print</code> fonksiyonunun <code>sep</code> ve <code>end</code> seçenekleri de adla verilen argümanlardır.</li>
</ul>'''),
('Kapsam', 'Yerel ve Genel Adlar', '', '''
[[py]]
oran = 20             # genel ad

def vergi(tutar):
    sonuc = tutar * oran / 100      # sonuc yerel, oran genel
    return sonuc

print(vergi(300))
[[/py]]
<ul style="margin-top:12px">
  <li>Bir adın geçerli olduğu bölgeye <strong>kapsam</strong> denir.</li>
  <li>Parametreler ve gövdede atanan adlar <strong>yereldir</strong>: çağrıyla oluşur, çağrı bitince silinir.</li>
  <li>Dosyanın en dış düzeyinde atanan adlar <strong>geneldir</strong> ve fonksiyonların içinden okunabilir.</li>
  <li><code>print(sonuc)</code> satırı fonksiyonun dışında <code>NameError</code> verir.</li>
</ul>'''),
('Kapsam', 'Aynı Adlı İki Değişken', '', '''
[[py]]
puan = 10

def degistir():
    puan = 99          # yeni bir yerel ad
    print("İçeride:", puan)

degistir()
print("Dışarıda:", puan)
[[/py]]
<ul style="margin-top:12px">
  <li>Gövdede atama yapılan ad, fonksiyonun <strong>tamamında</strong> yerel sayılır.</li>
  <li>Bu nedenle gövdede <code>puan = puan + 1</code> yazmak <code>UnboundLocalError</code> verir: sağdaki yerel <code>puan</code> henüz değer almamıştır.</li>
  <li><code>global puan</code> bildirimi genel adı değiştirmeyi sağlar. Değeri parametreyle alıp <code>return</code> ile döndürmek genellikle daha açıktır.</li>
</ul>'''),
('Kapsam', 'İç İçe Çağrılar ve Çağrı Yığını', 'Adım adım', '''
[[iz]]
def kare(x):  #: İlk fonksiyon tanımlanır.
    return x * x  #: Sonuç, bekleyen <code>kare_top</code> çağrısına döner.

def kare_top(a, b):  #: İkinci fonksiyon tanımlanır.
    ilk = kare(a)  #: <code>kare_top</code> bekler, <code>kare</code> çalışmaya başlar.
    son = kare(b)  #: Aynı fonksiyon bu kez 4 ile çağrılır.
    return ilk + son  #: İki sonuç toplanıp ana programa döner.

s = kare_top(3, 4)  #: Yığına <code>kare_top</code> eklenir.
print(s)  #: Yığında yalnız ana program kalmıştır.
[[/iz]]'''),
('Problemi bölme', 'Belge Dizgisi ve Sınama', '', '''
[[py]]
def artik_yil_mi(yil):
    """Yıl artık yıl ise True, değilse False döndürür."""
    return (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0

print(artik_yil_mi.__doc__)
assert artik_yil_mi(2028)
assert not artik_yil_mi(2100)
print("Denemeler geçti")
[[/py]]
<ul style="margin-top:12px">
  <li>Gövdenin ilk satırındaki dizgi <strong>belge dizgisidir</strong> (docstring); <code>help</code> ve düzenleyiciler bunu gösterir.</li>
  <li><code>assert</code> koşul doğruysa bir şey yapmaz, yanlışsa programı <code>AssertionError</code> ile durdurur.</li>
  <li>Değer döndüren küçük fonksiyonlar tek tek sınanabilir.</li>
</ul>'''),
('Problemi bölme', 'Tip Açıklamaları ve lambda', '', '''
[[py]]
def uzaklik(sayi: int) -> int:
    return abs(sayi - 50)

print(min(38, 55, 71, key=uzaklik))
print(min(38, 55, 71, key=lambda sayi: abs(sayi - 50)))
[[/py]]
<ul style="margin-top:12px">
  <li><code>sayi: int</code> parametrenin, <code>-&gt; int</code> dönüş değerinin beklenen tipini belirtir. Python bu <strong>tip açıklamalarını</strong> denetlemez.</li>
  <li>Adı parantezsiz yazılan bir fonksiyon, başka bir fonksiyona argüman olarak verilebilir. <code>min</code> verilen değerlerin en küçüğünü bulur. <code>key</code> verilince <code>uzaklik</code> sonuçlarını karşılaştırır ve 50'ye en yakın sayıyı seçer.</li>
  <li><code>lambda parametre: ifade</code> adsız ve kısa bir fonksiyon oluşturur; ifadenin değeri döner.</li>
</ul>'''),
('Problemi bölme', 'Hata Ayıklama: Traceback Okuma', '', '''
[[py hata]]
def iki_kati(metin):
    return float(metin) * 2

print(iki_kati("5,5"))
[[/py]]
<ul style="margin-top:10px">
  <li>Okumaya <strong>son satırdan</strong> başlanır: hatanın türü ve nedeni oradadır.</li>
  <li>Yukarı doğru önce hatanın satırı, sonra çağrılar gelir. Düzeltilecek yer 4. satırdır.</li>
  <li>İleti yoksa ara değerlere <code>print</code> ya da <code>breakpoint()</code> ile bakılır.</li>
</ul>'''),
('Problemi bölme', 'Bölümün Uygulaması: Dönem Notu', '', '''
[[py]]
def ortalama(vize, final):
    return (vize * 40 + final * 60) / 100

def gecti_mi(ort):
    return ort >= 50

def satir_yaz(ad, vize, final):
    ort = ortalama(vize, final)
    print(f"{ad}: {ort:.1f}, geçti mi: {gecti_mi(ort)}")

satir_yaz("Deniz", 40, 70)
satir_yaz("Kerem", 60, 35)
[[/py]]
<p style="margin-top:10px">Hesap, karar ve yazma işleri ayrı fonksiyonlardadır. Geçme notu değişirse yalnız <code>gecti_mi</code>, ağırlıklar değişirse yalnız <code>ortalama</code> düzenlenir.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li><code>def</code> fonksiyonu tanımlar, gövde yalnız çağrı yapılınca çalışır.</li>
  <li>Argümanlar parametrelere sırayla ya da adla bağlanır.</li>
  <li><code>return</code> değer döndürür ve fonksiyonu bitirir; <code>return</code> yoksa sonuç <code>None</code> olur.</li>
  <li>Varsayılan değer, argüman verilmediğinde kullanılır.</li>
  <li>Gövdede atanan ad yereldir, genel adlar içeriden okunabilir.</li>
  <li>Tek iş yapan küçük fonksiyonlar programın okunmasını ve sınanmasını kolaylaştırır.</li>
  <li>Traceback sondan başa doğru okunur: önce hatanın türü, sonra oluştuğu satır, sonra çağrılar.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, "Defining Functions", docs.python.org/3/tutorial/controlflow.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Önceki bölümlerde <code>print</code>, <code>input</code> ve <code>int</code> gibi hazır fonksiyonlar kullanıldı. Bu bölümde yeni fonksiyonların nasıl tanımlandığı anlatılır. Önce bir çağrının hangi sırayla yürüdüğü izlenir, ardından parametreler, dönüş değeri, varsayılan ve adla verilen argümanlar ele alınır. Adların nerede geçerli olduğunu belirleyen kapsam kuralları örneklerle açıklanır; fonksiyonların sınanması ve hataların bulunması gösterilir. Bölüm, bir problemin küçük fonksiyonlara bölünmesiyle tamamlanır.'
CIKTILAR = [
    ('Tanımlama', '<code>def</code> ile fonksiyon tanımlamak ve çağrı sırasında programın akışını izlemek.'),
    ('Veri alışverişi', 'Parametre ile değer almak, <code>return</code> ile bir ya da birkaç sonuç döndürmek.'),
    ('Argümanlar', 'Varsayılan değerleri ve adla verilen argümanları yerinde kullanmak.'),
    ('Kapsam', 'Yerel ve genel adları ayırt etmek, <code>UnboundLocalError</code> hatasının nedenini açıklamak.'),
    ('Hata ayıklama', 'Traceback okumak; <code>print</code> ve <code>breakpoint</code> ile yanlış sonucun nedenini bulmak.'),
    ('Problemi bölme', 'Bir programı tek iş yapan, belgelenmiş ve sınanabilir fonksiyonlara ayırmak.'),
]
NOT = [
('Fonksiyon tanımlama ve çağırma', '''
<h3>Tanım ve gövde</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 5.1</span>
<p><strong>Fonksiyon</strong>, bir iş için yazılmış ve ad verilmiş kod parçasıdır. Fonksiyonun çalıştırılmasına <strong>çağrı</strong> denir.</p></div>
<p>Aynı satırlar bir programda birkaç kez gerekiyorsa bunları kopyalamak yerine bir fonksiyona yazmak uygundur. Tanım <code>def</code> sözcüğüyle başlar; ardından fonksiyonun adı, parantezler ve iki nokta gelir. Altındaki girintili satırlar fonksiyonun <strong>gövdesini</strong> oluşturur.</p>
[[py]]
def cizgi():
    print("-" * 20)

cizgi()
print("Fatura")
cizgi()
print("Tutar: 250 TL")
cizgi()
[[/py]]
<p>Çizginin uzunluğu değiştirilmek istendiğinde yalnız gövdedeki sayı düzeltilir. Tekrarlanan kodda ise her kopyanın bulunup düzeltilmesi gerekir ve gözden kaçan bir kopya hataya dönüşür. Fonksiyonun ikinci yararı adlandırmadır: <code>cizgi()</code> satırını okuyan kişi, ayrıntıya bakmadan ne yapıldığını anlar.</p>
<h3>Çağrının akışı</h3>
<p>Python <code>def</code> satırına geldiğinde gövdeyi çalıştırmaz, yalnız fonksiyonu oluşturup adına bağlar. Gövde, çağrı yapıldığında çalışır. Gövde bitince program, çağrının yapıldığı yerden devam eder:</p>
[[py]]
def selamla():
    print("  Merhaba")
    print("  Derse hoş geldin.")

print("Çağrıdan önce")
selamla()
print("Çağrıdan sonra")
[[/py]]
<p>Bu sıra nedeniyle tanımın, ilk çağrıdan önce yürütülmüş olması gerekir. Tanım dosyanın altında kalırsa çağrı satırında ad henüz bilinmez ve <code>NameError</code> oluşur. Yaygın düzen, bütün tanımları dosyanın başına, onları kullanan satırları sonuna koymaktır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Çağrıda parantezleri unutmak. Yalnız <code>selamla</code> yazılan bir satır hata vermez, ama fonksiyonu da çalıştırmaz; programda hiçbir şey olmaz. Çağrı <code>selamla()</code> biçiminde yazılır.</p></div>
'''),
('Parametreler ve argümanlar', '''
<p>Fonksiyonun her çağrıda farklı değerlerle çalışabilmesi için parametre kullanılır. <strong>Parametre</strong>, tanımda parantez içine yazılan addır. <strong>Argüman</strong>, çağrıda bu ada bağlanan değerdir.</p>
[[py]]
def selamla(ad):
    print("Merhaba", ad)

selamla("Zeynep")
selamla("Deniz")
[[/py]]
<p>Birinci çağrıda <code>ad</code> parametresi <code>"Zeynep"</code>, ikincisinde <code>"Deniz"</code> değerini alır. Birden çok parametre virgülle ayrılır. Argümanlar parametrelere yazıldıkları sırayla bağlanır:</p>
[[py]]
def ucret(yetiskin, ogrenci):
    toplam = yetiskin * 40 + ogrenci * 20
    print("Toplam:", toplam, "TL")

ucret(2, 1)
ucret(1, 2)
ucret(1 + 1, 3 * 2)
[[/py]]
<p>İlk iki çağrıda aynı sayılar kullanılmış, ancak sıra değiştiği için tutar da değişmiştir. Üçüncü çağrıda argümanlar birer ifadedir. Python önce ifadeleri hesaplar, sonra 2 ve 6 değerlerini fonksiyona verir.</p>
<p>Argüman bir değişken de olabilir. Değişkenin adı ile parametrenin adının aynı olması gerekmez, çünkü fonksiyona ad değil, değer aktarılır:</p>
[[py]]
def cevre(uzun, kisa):
    print("Çevre:", 2 * (uzun + kisa))

bahce_eni = 12
bahce_boyu = 20
cevre(bahce_boyu, bahce_eni)
[[/py]]
<p>Çağrı sırasında <code>uzun</code> 20, <code>kisa</code> 12 değerini alır. Fonksiyon, bu değerlerin hangi değişkenlerden geldiğini bilmez; aynı fonksiyon bir oda ya da bir masa için de kullanılabilir.</p>
<p>Argüman sayısı parametre sayısına uymadığında gövde hiç çalışmaz. Hata iletisi eksik kalan parametrenin adını da verir. İletideki <span lang="en">positional argument</span>, sırayla verilen argüman demektir:</p>
[[py hata]]
def ucret(yetiskin, ogrenci):
    print(yetiskin * 40 + ogrenci * 20)

ucret(2)
[[/py]]
<p>Python, parametrelerin tipini kendiliğinden denetlemez. <code>ucret("2", 1)</code> çağrısı kabul edilir ve hata gövdedeki toplama işleminde ortaya çıkar, çünkü <code>"2" * 40</code> bir dizgidir.</p>
'''),
('Dönüş değeri', '''
<h3>return deyimi</h3>
<p>Bir fonksiyonun hesapladığı değer çoğunlukla programın devamında gereklidir. <code>return</code> deyimi bu değeri çağrının yapıldığı yere gönderir. Çağrının kendisi böylece değeri olan bir ifade olur:</p>
[[py]]
def kdv_ekle(tutar):
    return tutar * 120 / 100

defter = kdv_ekle(50)
print(defter)
print(kdv_ekle(200) + kdv_ekle(10))
print(round(kdv_ekle(12.5)))
[[/py]]
<p>Dönüş değeri bir değişkende saklanabilir, bir işlemde kullanılabilir ya da başka bir fonksiyona argüman olarak verilebilir. <code>return</code> aynı zamanda fonksiyonu bitirir; hemen altına aynı girintiyle yazılan bir satıra hiç ulaşılmaz.</p>
<h3>return ile print arasındaki fark</h3>
<p><code>print</code> bir değeri ekranda gösterir, ama programın geri kalanına aktarmaz. İki yazım arasındaki fark, sonuç kullanılmak istendiğinde ortaya çıkar. <code>return</code> içermeyen bir fonksiyon, sonunda <code>None</code> döndürür. <code>None</code>, değerin bulunmadığını gösteren özel değerdir.</p>
[[py]]
def kare_yaz(x):
    print(x * x)

def kare(x):
    return x * x

a = kare_yaz(4)
b = kare(4)
print("a =", a)
print("b =", b)
[[/py]]
<p>Çıktının ilk satırını <code>kare_yaz</code> fonksiyonu yazmıştır; <code>a</code> değişkenine ise <code>None</code> atanmıştır. Hesaplayan fonksiyonların değer döndürmesi, yazma işinin çağıran kısma bırakılması yaygın bir ilkedir. Böyle bir fonksiyon hem ekrana yazmak hem de başka bir hesapta kullanılmak için uygundur.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Sonucu hesaplayıp <code>return</code> yazmayı unutmak. Program tanım satırında uyarı vermez; hata, dönen <code>None</code> bir işlemde kullanıldığında ortaya çıkar: <code>unsupported operand type(s) for +: 'NoneType' and 'int'</code>. İletide <code>NoneType</code> geçiyorsa önce fonksiyonların <code>return</code> satırlarına bakılır.</p></div>
<h3>Birden çok return</h3>
<p>Bir gövdede birkaç <code>return</code> bulunabilir ve hangisine önce ulaşılırsa fonksiyon orada biter. Bu özellik, sonucun erken belli olduğu durumlarda gereksiz işi önler. Aşağıdaki fonksiyon bir sayının asal olup olmadığını denetler:</p>
[[py]]
def asal_mi(n):
    if n < 2:
        return False
    for bolen in range(2, n):
        if n % bolen == 0:
            return False
    return True

for sayi in range(1, 20):
    if asal_mi(sayi):
        print(sayi, end=" ")
[[/py]]
<p>Bir bölen bulunduğunda sayının asal olmadığı kesinleşir; <code>return False</code> hem döngüyü hem fonksiyonu bitirir. Son satırdaki <code>return True</code>, döngü hiçbir bölen bulmadan tamamlandığında çalışır. Bu satırın girintisi yanlışlıkla döngünün içine alınırsa fonksiyon daha ilk bölen denendiğinde karar verir ve 9 gibi sayılar için yanlış sonuç üretir.</p>
<h3>Birden çok değer döndürme</h3>
<p><code>return</code> satırına virgülle ayrılmış birkaç değer yazılabilir. Çağrı tarafında aynı sayıda ad kullanılırsa değerler sırayla bu adlara atanır:</p>
[[py]]
def saat_dakika(toplam):
    return toplam // 60, toplam % 60

saat, dakika = saat_dakika(135)
print(saat, "saat", dakika, "dakika")
print(saat_dakika(200))
[[/py]]
<p>Son satırın çıktısındaki parantezler, iki değerin tek bir demet olarak döndüğünü gösterir. Demet (<span lang="en">tuple</span>), birkaç değeri sırayla bir arada tutan bir tiptir ve Bölüm 7'de ele alınır.</p>
'''),
('Varsayılan ve adla verilen argümanlar', '''
<h3>Varsayılan değerler</h3>
<p>Bazı parametreler çoğu çağrıda aynı değeri alır. Tanımda böyle bir parametreye <strong>varsayılan değer</strong> verilebilir. Argüman yazılmazsa bu değer kullanılır:</p>
[[py]]
def kdv_ekle(tutar, oran=20):
    return tutar * (100 + oran) / 100

print(kdv_ekle(200))
print(kdv_ekle(200, 10))
[[/py]]
<p>Varsayılanı olan parametreler listenin sonuna yazılır. <code>def kdv_ekle(oran=20, tutar)</code> biçimindeki bir tanım <code>SyntaxError</code> verir, çünkü tek argümanlı bir çağrıda değerin hangi parametreye ait olduğu belirsiz kalırdı.</p>
<p>Varsayılan değer olarak en sık kullanılan değer seçilir. Çağrıların çoğu böylece kısa kalır, farklı bir değer gereken yerde ise bu değer açıkça yazılır. Doğru bir genel değer yoksa varsayılan vermemek daha güvenlidir; unutulan argüman o zaman sessizce yanlış sonuç üretmek yerine hata iletisiyle fark edilir.</p>
<h3>Adla verilen argümanlar</h3>
<p>Çağrıda parametrenin adı da yazılabilir. Bu durumda argümanların sırası önemli değildir:</p>
[[py]]
def bilet(nereden, nereye, kisi=1, donus=False):
    print(nereden, "-", nereye, "|", kisi, "kişi | dönüş:", donus)

bilet("Giresun", "Ankara")
bilet("Giresun", "Ankara", donus=True)
bilet(nereye="İzmir", nereden="Ordu", kisi=3)
[[/py]]
<p>İkinci çağrıda <code>kisi</code> atlanmış, yalnız <code>donus</code> değiştirilmiştir. Adla vermenin bir yararı da okunurluktur: <code>bilet("Giresun", "Ankara", 1, True)</code> çağrısında <code>True</code> değerinin anlamı tanıma bakılmadan anlaşılmaz.</p>
<p>Sırayla ve adla verilen argümanlar birlikte kullanılabilir, ancak sırayla verilenler önce gelir. Bir parametreye iki kez değer verilmesi de hatadır:</p>
[[py hata]]
def bilet(nereden, nereye, kisi=1):
    print(nereden, nereye, kisi)

bilet("Giresun", "Ankara", nereye="Ordu")
[[/py]]
<p>Burada <code>"Ankara"</code> sıra gereği <code>nereye</code> parametresine bağlanmış, aynı parametre bir kez de adla verilmiştir.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 5.1: <code>def f(a, b=2)</code> biçiminde tanımlanan bir fonksiyonun çağrıları.</caption>
<thead><tr><th scope="col">Çağrı</th><th scope="col">Sonuç</th></tr></thead><tbody>
<tr><th scope="row"><code>f(1)</code></th><td><code>a</code> 1, <code>b</code> varsayılan değer olan 2</td></tr>
<tr><th scope="row"><code>f(1, 5)</code></th><td><code>a</code> 1, <code>b</code> 5</td></tr>
<tr><th scope="row"><code>f(b=5, a=1)</code></th><td><code>a</code> 1, <code>b</code> 5</td></tr>
<tr><th scope="row"><code>f()</code></th><td><code>TypeError</code>: <code>a</code> için değer yok</td></tr>
<tr><th scope="row"><code>f(b=5, 1)</code></th><td><code>SyntaxError</code>: sırayla verilen argüman sonda kalmış</td></tr>
</tbody></table></div>
'''),
('Kapsam: adların geçerli olduğu yer', '''
<h3>Yerel ve genel adlar</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 5.2</span>
<p>Bir adın programda geçerli olduğu bölgeye o adın <strong>kapsamı</strong> (<span lang="en">scope</span>) denir. Fonksiyonun içinde oluşan adlar <strong>yerel</strong>, dosyanın en dış düzeyinde oluşan adlar <strong>genel</strong> kapsamdadır.</p></div>
<p>Parametreler ve gövdede atama yapılan adlar yereldir. Her çağrıda yeniden oluşturulur, çağrı bitince silinirler. Genel adlar ise fonksiyonların içinden okunabilir:</p>
[[py]]
oran = 20

def vergi(tutar):
    sonuc = tutar * oran / 100
    return sonuc

print(vergi(300))
[[/py]]
<p><code>sonuc</code> fonksiyonun dışında tanımlı değildir. Dışarıdan kullanılmak istenirse <code>NameError</code> oluşur:</p>
[[py hata]]
def vergi(tutar):
    sonuc = tutar * 20 / 100
    return sonuc

print(vergi(300))
print(sonuc)
[[/py]]
<p>Bu ayrım büyük programlarda kolaylık sağlar. Bir fonksiyonda kullanılan <code>i</code> ya da <code>toplam</code> gibi adlar, başka fonksiyonlardaki aynı adlı değişkenleri etkilemez.</p>
<h3>Gövdede atama</h3>
<p>Fonksiyon içinde bir ada atama yapıldığında, aynı adlı genel değişken değişmez; yeni bir yerel ad oluşur.</p>
[[py]]
puan = 10

def degistir():
    puan = 99
    print("İçeride:", puan)

degistir()
print("Dışarıda:", puan)
[[/py]]
<p>Python bir adın yerel olup olmadığına gövdenin tamamına bakarak karar verir. Gövdenin herhangi bir yerinde atama varsa ad, bütün gövdede yerel sayılır. Bir genel sayacı artırmak isteyen aşağıdaki kod bu yüzden çalışmaz:</p>
[[py hata]]
sayac = 0

def artir():
    sayac = sayac + 1

artir()
[[/py]]
<p>Atama nedeniyle <code>sayac</code> yerel kabul edilmiştir, sağ taraf hesaplanırken de bu yerel adın henüz bir değeri yoktur. <code>global</code> bildirimi, adın genel kapsamdaki değişkeni gösterdiğini belirtir. Aynı iş, değeri parametreyle alıp döndürerek de yapılabilir:</p>
[[py]]
sayac = 0

def artir():
    global sayac
    sayac = sayac + 1

def bir_fazlasi(n):
    return n + 1

artir()
sayac = bir_fazlasi(sayac)
print(sayac)
[[/py]]
<p>İkinci yol genellikle yeğlenir. <code>sayac = bir_fazlasi(sayac)</code> satırında neyin değiştiği açıkça görülür. <code>artir()</code> satırında ise bunu anlamak için fonksiyonun içine bakmak gerekir. Genel adların değiştirilmeden, sabit değerler için kullanılması sorun çıkarmaz.</p>
<h3>Fonksiyonların birbirini çağırması</h3>
<p>Bir fonksiyonun gövdesinde başka bir fonksiyon çağrılabilir. Çağıran fonksiyon, çağırdığı bitene kadar bekler ve yerel adlarını korur. Bekleyen çağrıların tutulduğu yapıya <strong>çağrı yığını</strong> (<span lang="en">call stack</span>) denir.</p>
[[py]]
def kare(x):
    return x * x

def kareler_toplami(a, b):
    ilk = kare(a)
    son = kare(b)
    return ilk + son

print(kareler_toplami(3, 4))
[[/py]]
<p>Hata iletilerindeki <code>Traceback</code> bölümü bu yığını gösterir: en üstte ana program, en altta hatanın oluştuğu fonksiyon yer alır. Bu bölümün nasıl okunduğu 5.8 numaralı kısımda anlatılır. Çağrı yığını Bölüm 12'de özyineleme anlatılırken yeniden kullanılır.</p>
'''),
('Fonksiyonları argüman olarak verme', '''
<h3>Fonksiyon da bir değerdir</h3>
<p><code>def</code> bir fonksiyon oluşturur ve onu bir ada bağlar. Bu ad parantezsiz yazıldığında fonksiyon çağrılmaz, fonksiyonun kendisi kullanılır. Böylece bir fonksiyon, başka bir fonksiyona argüman olarak verilebilir:</p>
[[py]]
def kare(x):
    return x * x

def tablo(f):
    for x in range(1, 5):
        print(f(x), end=" ")
    print()

tablo(kare)
tablo(float)
[[/py]]
<p><code>tablo</code> hangi fonksiyonla çalışacağını bilmez; <code>f</code> parametresine ne bağlanmışsa onu çağırır. Hazır fonksiyonların bir bölümü de bu yolla ayarlanır. <code>min</code> verilen değerlerin en küçüğünü, <code>max</code> en büyüğünü döndürür. İkisi de <code>key</code> adlı argümanla bir fonksiyon verilirse bu fonksiyonu her değere uygular ve karşılaştırmayı onun sonuçlarıyla yapar. Aşağıda 50'ye en yakın sayı aranmaktadır:</p>
[[py]]
def uzaklik(sayi):
    return abs(sayi - 50)

print(min(38, 55, 71))
print(min(38, 55, 71, key=uzaklik))
[[/py]]
<p>Uzaklıklar sırasıyla 12, 5 ve 21'dir. En küçük uzaklık 5 olduğu için sonuç 55'tir; <code>min</code> uzaklığı değil, sayının kendisini verir. Aynı argüman Bölüm 6 ve 7'de sıralama ölçütünü belirlemek için kullanılacaktır.</p>
<h3>lambda</h3>
<p>Yalnız bir yerde gereken kısa bir fonksiyon için ayrı bir tanım yazmak zorunlu değildir. <code>lambda</code> ifadesi, adı olmayan bir fonksiyon oluşturur. Parametreler iki noktadan önce, döndürülecek değerin ifadesi iki noktadan sonra yazılır; <code>return</code> sözcüğü kullanılmaz:</p>
[[py]]
print(min(38, 55, 71, key=lambda sayi: abs(sayi - 50)))
print(max("kedi", "kaplumbağa", "at", key=lambda ad: len(ad)))
[[/py]]
<p><code>len</code>, bir dizginin karakter sayısını veren hazır fonksiyondur; Bölüm 6'da yeniden ele alınır. İkinci satır bu yüzden en uzun sözcüğü yazar. Buradaki <code>lambda</code> gereksizdir, çünkü <code>key=len</code> aynı işi görür. Gövdeye tek bir ifade yazılabilir. İş birkaç adım gerektiriyorsa ya da başka yerde de kullanılacaksa <code>def</code> daha uygundur.</p>
'''),
('Belgeleme ve sınama', '''
<h3>Belge dizgisi</h3>
<p>Gövdenin ilk satırına yazılan dizgi <strong>belge dizgisi</strong> (<span lang="en">docstring</span>) adını alır. Fonksiyonun ne yaptığını, ne aldığını ve ne döndürdüğünü kısaca anlatır. Yorumdan farkı, program çalışırken de okunabilmesidir; <code>help</code> fonksiyonu ve kod düzenleyicileri bu metni gösterir. Belge dizgisi için üç çift tırnak kullanılır, böylece metin birkaç satıra yayılabilir.</p>
[[py]]
def artik_yil_mi(yil):
    """Yıl artık yıl ise True, değilse False döndürür."""
    if yil % 400 == 0:
        return True
    if yil % 100 == 0:
        return False
    return yil % 4 == 0

print(artik_yil_mi.__doc__)
print(artik_yil_mi(2028), artik_yil_mi(2100))
[[/py]]
<p>Fonksiyonun adından sonra nokta ve <code>__doc__</code> yazılınca belge dizgisi elde edilir. Adın iki yanında ikişer alt çizgi vardır; böyle adları Python kendi kullanımı için ayırmıştır. Aynı metin <code>help(artik_yil_mi)</code> çağrısıyla da görülebilir.</p>
<h3>assert ile sınama</h3>
<p>Fonksiyonun doğru çalıştığını görmek için sonucu bilinen birkaç değerle denenmesi gerekir. <code>assert</code> deyimi bu denemeleri programa yazmayı sağlar. Koşul doğruysa bir şey olmaz, yanlışsa program <code>AssertionError</code> ile durur:</p>
[[py]]
def artik_yil_mi(yil):
    return yil % 400 == 0 or (yil % 4 == 0 and yil % 100 != 0)

assert artik_yil_mi(2028)
assert artik_yil_mi(2000)
assert not artik_yil_mi(2100)
assert not artik_yil_mi(2027)
print("Dört deneme de geçti")
[[/py]]
<p>Deneme değerleri kuralın her kolunu kapsayacak biçimde seçilmiştir: sıradan bir artık yıl, 400'e bölünen bir yıl, 100'e bölünüp 400'e bölünmeyen bir yıl ve 4'e bölünmeyen bir yıl. Fonksiyonun gövdesi daha sonra değiştirilirse aynı denemeler yeniden çalıştırılır.</p>
<h3>Tip açıklamaları</h3>
<p>Parametrelerin ve dönüş değerinin hangi tipte olmasının beklendiği tanım satırına yazılabilir. Parametrenin tipi iki noktayla, dönüş değerinin tipi <code>-&gt;</code> işaretiyle belirtilir. Bunlara <strong>tip açıklaması</strong> (<span lang="en">type hint</span>) denir:</p>
[[py]]
def kdv_ekle(tutar: float, oran: int = 20) -> float:
    """KDV eklenmiş tutarı döndürür."""
    return tutar * (100 + oran) / 100

print(kdv_ekle(200))
print(kdv_ekle(200, oran=10))
[[/py]]
<p>Tip açıklamaları programın çalışmasını etkilemez. Python tipi uymayan bir argümanı geri çevirmez; hata, varsa, yine gövdedeki işlemde ortaya çıkar. Açıklamaların yararı, tanımı okuyan kişinin ne vereceğini hemen görmesi ve kod düzenleyicisinin uymayan çağrıları işaretleyebilmesidir. Yazılmaları zorunlu değildir. Başkalarının kullanacağı kodda ve büyük programlarda yaygındır.</p>
'''),
('Hata ayıklama', '''
<h3>Traceback okuma</h3>
<p>Bir programdaki hatanın yerini bulup düzeltme işine <strong>hata ayıklama</strong> (<span lang="en">debugging</span>) denir. Program bir hata iletisiyle durmuşsa ilk bilgi kaynağı <code>Traceback</code> bölümüdür:</p>
[[py hata]]
def iki_kati(metin):
    return float(metin) * 2

print(iki_kati("5,5"))
[[/py]]
<p>Okumaya son satırdan başlanır. Bu satır hatanın türünü (<code>ValueError</code>) ve nedenini verir: <code>"5,5"</code> metni sayıya çevrilememiştir. Bir üstteki bölüm hatanın 2. satırda, <code>iki_kati</code> çalışırken oluştuğunu gösterir. En üstteki bölüm ise bu fonksiyonun 4. satırdan çağrıldığını belirtir. <code>~</code> ve <code>^</code> işaretleri, satırın ilgili parçasını gösterir.</p>
<p>Hatanın ortaya çıktığı satır ile düzeltilmesi gereken satır aynı olmayabilir. Burada fonksiyon doğru yazılmıştır, yanlış olan çağrıda verilen değerdir. Python ondalık ayracı olarak nokta beklediği için <code>"5.5"</code> yazılmalıdır.</p>
<h3>Ara değerleri yazdırma</h3>
<p>Mantık hatasında ileti çıkmaz, program yalnız yanlış sonuç verir. Aşağıdaki fonksiyonun, bir sayının kaç pozitif böleni olduğunu bulması beklenir. 6'nın bölenleri 1, 2, 3 ve 6'dır, ancak sonuç 3 çıkar. Döngüye eklenen geçici bir <code>print</code> nedeni gösterir:</p>
[[py]]
def bolen_sayisi(n):
    adet = 0
    for b in range(1, n):
        print("b:", b, "kalan:", n % b)   # geçici satır
        if n % b == 0:
            adet += 1
    return adet

print(bolen_sayisi(6))
[[/py]]
<p>Çıktıda <code>b</code> değişkeni 5'te kalmış, 6 hiç denenmemiştir. Döngünün bitiş değeri <code>n + 1</code> olmalıdır. Hata düzeltildikten sonra geçici satır silinir ve <code>assert bolen_sayisi(6) == 4</code> gibi bir deneme eklenir. Böylece aynı hata ileride yeniden yapılırsa hemen fark edilir.</p>
<h3>breakpoint ile durdurma</h3>
<p>Bakılacak değişken çoksa programı istenen yerde durdurmak daha kullanışlıdır. <code>breakpoint()</code> satırına gelindiğinde program bekler ve Python'un hata ayıklayıcısı <code>pdb</code> açılır. Yukarıdaki fonksiyonda geçici <code>print</code> silinip <code>return adet</code> satırından önce <code>breakpoint()</code> yazıldığında ve program komut satırından çalıştırıldığında şuna benzer bir görüntü oluşur:</p>
<pre class="nt-code"><code>&gt; program.py(6)bolen_sayisi()
-&gt; breakpoint()
(Pdb) p adet
3
(Pdb) p b
5
(Pdb) c
3</code></pre>
<p><code>(Pdb)</code> yazısından sonrası klavyeden girilen komuttur. <code>p</code> bir ifadenin değerini yazar, <code>n</code> sıradaki satırı çalıştırıp yeniden durur, <code>c</code> programı sürdürür, <code>q</code> çıkar. Python 3.13'ten önceki sürümler <code>breakpoint()</code> satırında değil, ondan sonraki satırda durur; ilk iki satırda 7 numarası ve <code>return adet</code> görülür. Kod düzenleyicilerinin çoğunda aynı iş, satır numarasının yanına bir durma noktası konarak yapılır; değişkenler o zaman ayrı bir pencerede görünür.</p>
<p>Hangi yol seçilirse seçilsin sıra aynıdır. Önce hatayı ortaya çıkaran en küçük örnek bulunur, sonra ara değerler elle hesaplananlarla karşılaştırılır. Hata, ilk farkın görüldüğü yerde aranır. Hataları program içinde yakalama yolları Bölüm 9'da anlatılır.</p>
'''),
('Bir problemi fonksiyonlara bölme', '''
<p>Uzun bir programı tek parça hâlinde yazmak yerine işi parçalara ayırmak hem yazmayı hem de hata bulmayı kolaylaştırır. Bölerken şu noktalara bakılır:</p>
<ul>
<li>Her fonksiyon tek bir iş yapar. İşin adı kısaca söylenemiyorsa fonksiyon büyük olasılıkla birden çok iş yapmaktadır.</li>
<li>Gereken bilgiler parametreyle alınır, sonuç <code>return</code> ile verilir.</li>
<li>Hesaplama ile ekrana yazma ayrı tutulur.</li>
<li>Ad, yapılan işi anlatır: <code>ortalama</code>, <code>asal_mi</code>, <code>satir_yaz</code>.</li>
</ul>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 5.1: Dönem notu</span>
<p>Vizenin %40, finalin %60 ağırlıkla sayıldığı bir derste ortalama 50 ve üzerindeyse ders geçilir. Program her öğrenci için ortalamayı ve sonucu yazar. İş üçe ayrılmıştır: ortalamayı hesaplamak, karar vermek, satırı yazmak.</p>
[[py]]
def ortalama(vize, final):
    """Ağırlıklı ortalamayı döndürür."""
    return (vize * 40 + final * 60) / 100

def durum(ort, sinir=50):
    """Ortalama sınırın altında değilse 'geçti' döndürür."""
    if ort >= sinir:
        return "geçti"
    return "kaldı"

def satir_yaz(ad, vize, final):
    ort = ortalama(vize, final)
    print(f"{ad}: {ort:.1f} {durum(ort)}")

satir_yaz("Deniz", 40, 70)
satir_yaz("Kerem", 60, 35)
satir_yaz("Elif", 85, 90)
[[/py]]
<p>Ağırlıklar değiştiğinde yalnız <code>ortalama</code>, geçme sınırı değiştiğinde yalnız <code>durum</code> düzenlenir. İlk iki fonksiyon ekrana yazmadığı için <code>assert</code> ile kolayca sınanabilir.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 5.2: Asal çarpanlar</span>
<p>Bir sayının en küçük asal çarpanını bulan bir fonksiyon varsa bütün çarpanlar, bu fonksiyon art arda kullanılarak yazılabilir:</p>
[[py]]
def en_kucuk_carpan(n):
    """n sayısını bölen, 1'den büyük en küçük sayıyı döndürür."""
    bolen = 2
    while n % bolen != 0:
        bolen += 1
    return bolen

def carpanlari_yaz(n):
    print(n, "sayısının çarpanları:", end=" ")
    while n > 1:
        carpan = en_kucuk_carpan(n)
        n = n // carpan
        print(carpan, end=" ")
    print()

carpanlari_yaz(60)
carpanlari_yaz(97)
[[/py]]
<p>Döngü bulunan çarpana bölme yaparak ilerler ve sayı 1 olunca durur. 1'den büyük en küçük bölen her zaman asaldır; asal olmasaydı ondan daha küçük bir bölen sayıyı da böler ve önce o bulunurdu. Sondaki boş <code>print()</code> yalnız satır sonu yazar. Çarpan arama işi ayrı bir fonksiyonda olduğundan ana döngü kısa kalmıştır. Bu iki fonksiyon 1'den büyük tam sayılar için yazılmıştır; <code>en_kucuk_carpan(1)</code> çağrısı sona ermez.</p></div>
'''),
('Özet', '''
<ul>
<li><code>def</code> bir fonksiyonu tanımlar. Gövde, tanım okunurken değil, çağrı yapıldığında çalışır.</li>
<li>Parametre tanımdaki ad, argüman çağrıdaki değerdir. Argümanlar sırayla ya da adla bağlanır.</li>
<li><code>return</code> değeri çağrının yapıldığı yere gönderir ve fonksiyonu bitirir. <code>return</code> çalışmadan biten fonksiyon <code>None</code> döndürür.</li>
<li>Virgülle ayrılmış birden çok değer birlikte döndürülebilir.</li>
<li>Varsayılan değerli parametreler sona yazılır ve çağrıda atlanabilir.</li>
<li>Gövdede atanan adlar yereldir. Genel adlar içeriden okunur; değiştirmek için <code>global</code> gerekir, ancak değer döndürmek genellikle daha açıktır.</li>
<li>Fonksiyon başka bir fonksiyona argüman olarak verilebilir. <code>lambda</code>, tek ifadelik adsız bir fonksiyon oluşturur.</li>
<li>Belge dizgisi fonksiyonun ne yaptığını, tip açıklamaları hangi tiplerin beklendiğini anlatır. <code>assert</code> beklenen sonuçları denetler.</li>
<li>Traceback'in son satırı hatanın türünü ve nedenini verir. Yanlış sonucun nedeni, ara değerlere <code>print</code> ya da <code>breakpoint</code> ile bakılarak bulunur.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\ndef f(a, b=3):\n    return a * b\n\nprint(f(2), f(2, 5), f(b=1, a=7))\n[[/py]]',
 '<p>Çıktı <code>6 10 7</code> olur. İlk çağrıda <code>b</code> varsayılan değer olan 3\'ü alır, ikincisinde 5 olur. Üçüncü çağrıda değerler adla verildiği için sıra önemli değildir.</p>'),
('<p>Üç sayının en büyüğünü döndüren bir fonksiyon, hazır <code>max</code> fonksiyonu kullanılmadan nasıl yazılır?</p>',
 '[[py]]\ndef en_buyuk(a, b, c):\n    sonuc = a\n    if b > sonuc:\n        sonuc = b\n    if c > sonuc:\n        sonuc = c\n    return sonuc\n\nprint(en_buyuk(4, 9, 7), en_buyuk(-3, -8, -5))\n[[/py]]<p>İlk değer geçici olarak en büyük sayılır, sonra ötekilerle karşılaştırılır.</p>'),
('<p>Program neden <code>None</code> yazar? Nasıl düzeltilir?</p>[[py]]\ndef topla(a, b):\n    sonuc = a + b\n\nprint(topla(3, 4))\n[[/py]]',
 '<p>Toplam hesaplanır, ancak döndürülmez; <code>return</code> içermeyen fonksiyon <code>None</code> verir. Gövdenin sonuna <code>return sonuc</code> eklenmesi yeterlidir.</p>'),
('<p>İki sayı alıp önce küçüğünü, sonra büyüğünü döndüren bir fonksiyon nasıl yazılır? Dönen iki değer ayrı adlara nasıl atanır?</p>',
 '[[py]]\ndef sirali(a, b):\n    if a <= b:\n        return a, b\n    return b, a\n\nkucuk, buyuk = sirali(9, 4)\nprint("Küçük:", kucuk)\nprint("Büyük:", buyuk)\n[[/py]]<p>Değerler <code>return</code> satırında virgülle ayrılır. Çağrının solunda da iki ad bulunduğu için ilk değer <code>kucuk</code>, ikincisi <code>buyuk</code> adına atanır.</p>'),
('<p>Bir ürünün fiyatını ve indirim yüzdesini alıp indirimli fiyatı döndüren fonksiyon nasıl yazılır? İndirim belirtilmediğinde %10 uygulanmalıdır.</p>',
 '[[py]]\ndef indirimli(fiyat, yuzde=10):\n    """İndirim uygulanmış fiyatı döndürür."""\n    return fiyat * (100 - yuzde) / 100\n\nprint(indirimli(400))\nprint(indirimli(400, yuzde=25))\n[[/py]]'),
('<p>Fonksiyon içinde <code>global</code> yazılmadan <code>toplam = toplam + x</code> satırı neden hata verir? <code>print(toplam)</code> satırı tek başına neden vermez?</p>',
 '<p>Atama bulunduğu için <code>toplam</code> gövdenin tamamında yerel sayılır ve sağ taraf okunurken henüz değeri yoktur; <code>UnboundLocalError</code> oluşur. Gövdede yalnız okuma varsa ad yerel kapsamda bulunmaz ve genel değişkenin değeri kullanılır.</p>'),
('<p>40, 52 ve 47 sayılarından birler basamağı en büyük olanı, <code>max</code> ve <code>lambda</code> kullanılarak nasıl bulunur?</p>',
 '[[py]]\nprint(max(40, 52, 47, key=lambda n: n % 10))\n[[/py]]<p>Karşılaştırılan değerler 0, 2 ve 7\'dir. En büyüğü 47 sayısından geldiği için sonuç 47 olur.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, "Defining Functions", <a href="https://docs.python.org/3/tutorial/controlflow.html#defining-functions">docs.python.org/3/tutorial/controlflow.html</a>.',
    'Python Software Foundation, <em>Programming FAQ</em>, <a href="https://docs.python.org/3/faq/programming.html">docs.python.org/3/faq/programming.html</a>: yerel ve genel adların kuralları.',
    'Python Software Foundation, <em>The Python Standard Library</em>, pdb, <a href="https://docs.python.org/3/library/pdb.html">docs.python.org/3/library/pdb.html</a>: hata ayıklayıcının komutları.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

T, P, D, V, K, B = 'Tanımlama ve çağırma', 'Parametreler', 'Dönüş değeri', 'Varsayılan ve adla verilen argümanlar', 'Kapsam', 'Problemi bölme'
SORULAR = [
dict(tur='kod', konu=T, ad='Çalışma Sırası', yan=True, soru='<p class="dsq-q">Program hangi satırları, hangi sırayla yazar?</p>[[py yalniz]]\ndef a():\n    print("bir")\n\ndef b():\n    print("iki")\n    a()\n    print("üç")\n\nprint("dört")\nb()\n[[/py]]',
     cevap='<pre>dört\niki\nbir\nüç</pre><ul><li>Tanımlar okunurken gövdeler çalışmaz; ilk yazılan <code>dört</code> olur.</li><li><code>b</code> çalışırken <code>a</code> çağrılır, <code>a</code> bitince <code>b</code> kaldığı yerden sürer.</li></ul>'),
dict(tur='mc', konu=P, ad='Parametre ve Argüman', soru='<p class="dsq-q"><code>def alan(en, boy):</code> tanımı ve <code>alan(4, 6)</code> çağrısı için hangi ifade doğrudur?</p>',
     sik=['4 ve 6 argüman, <code>en</code> ve <code>boy</code> parametredir', '4 ve 6 parametre, <code>en</code> ve <code>boy</code> argümandır', '4 ve <code>en</code> parametre, 6 ve <code>boy</code> argümandır', 'İki terim aynı anlamdadır ve hepsi için kullanılır'], dogru=0,
     neden='Parametre tanımda yazılan addır, argüman çağrıda verilen değerdir.'),
dict(tur='kod', konu=D, ad='Yazan ve Döndüren', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ndef iki_kat(x):\n    print(x * 2)\n\ny = iki_kat(5)\nprint(y)\n[[/py]]',
     cevap='<pre>10\nNone</pre><p>10 değerini fonksiyonun içindeki <code>print</code> yazar. Fonksiyonda <code>return</code> olmadığı için <code>y</code>, <code>None</code> değerini alır.</p>'),
dict(tur='klasik', konu=D, ad='Basamaklar Toplamı', yan=True, soru='<p class="dsq-q">Pozitif bir tam sayının basamaklarının toplamını döndüren <code>basamak_toplami(n)</code> fonksiyonunu yazın. Fonksiyon her uzunluktaki sayı için çalışmalıdır.</p>',
     cevap='[[py]]\ndef basamak_toplami(n):\n    toplam = 0\n    while n > 0:\n        toplam += n % 10\n        n //= 10\n    return toplam\n\nprint(basamak_toplami(4075))\nprint(basamak_toplami(999999))\n[[/py]]<p><code>% 10</code> son basamağı verir, <code>// 10</code> onu sayıdan atar. Basamak kalmayınca <code>n</code> 0 olur ve döngü biter.</p>'),
dict(tur='mc', konu=D, ad='İlk Ulaşılan return', soru='<p class="dsq-q"><code>isaret(-4)</code> çağrısı ne döndürür?</p>[[py yalniz]]\ndef isaret(n):\n    if n < 0:\n        return "eksi"\n    if n < 10:\n        return "küçük"\n    return "büyük"\n[[/py]]',
     sik=['<code>"küçük"</code>', '<code>"eksi küçük"</code>', '<code>"büyük"</code>', '<code>"eksi"</code>'], dogru=3,
     neden='−4 her iki koşulu da sağlar, ancak ilk <code>return</code> fonksiyonu bitirir; ikinci koşula bakılmaz.'),
dict(tur='klasik', konu=D, ad='Döngünün İçinde Kalan return', yan=True, soru='<p class="dsq-q">Fonksiyon 1\'den <code>n</code>\'ye kadar olan sayıları toplamalıdır. 4 için neden 10 değil, 1 döndürür?</p>[[py]]\ndef topla(n):\n    toplam = 0\n    for i in range(1, n + 1):\n        toplam += i\n        return toplam\n\nprint(topla(4))\n[[/py]]',
     cevap='<p><code>return</code> döngünün bloğundadır. İlk turda 1 eklenir ve fonksiyon hemen biter; 2, 3 ve 4\'e sıra gelmez.</p><p>Satır, <code>for</code> ile aynı girintiye alınmalıdır:</p><pre>    for i in range(1, n + 1):\n        toplam += i\n    return toplam</pre>'),
dict(tur='iz', konu=K, ad='Aynı Adlı Parametre', soru='<p class="dsq-q">Fonksiyonun içindeki <code>x</code> ile dışarıdaki <code>x</code> aynı değişken midir? Program ne yazar?</p>',
     kod='[[iz]]\nx = 10  #: Genel <code>x</code> oluştu.\ndef f(x):  #: Fonksiyon tanımlandı.\n    x = x + 1  #: Yalnız yerel <code>x</code> değişti.\n    return x  #: 6 döndü, yerel <code>x</code> silindi.\n\ny = f(5)  #: Yerel <code>x</code> 5 ile başlar.\nprint(x, y)  #: Genel <code>x</code> hâlâ 10\'dur.\n[[/iz]]'),
dict(tur='mc', konu=V, ad='Geçerli Çağrı', soru='<p class="dsq-q"><code>def kutu(en, boy, renk="mavi"):</code> tanımı için hangi çağrı <strong>hatalıdır</strong>?</p>',
     sik=['<code>kutu(3, 4)</code>', '<code>kutu(boy=4, en=3)</code>', '<code>kutu(3, renk="sarı")</code>', '<code>kutu(3, 4, "yeşil")</code>'], dogru=2,
     neden='Üçüncü seçenekte <code>boy</code> için değer verilmemiştir ve bu parametrenin varsayılanı yoktur; <code>TypeError</code> oluşur.'),
dict(tur='klasik', konu=V, ad='Varsayılanın Yeri', soru='<p class="dsq-q"><code>def ucret(saat=1, tarife):</code> tanımı neden kabul edilmez? Nasıl düzeltilir?</p>',
     cevap='<p>Varsayılan değeri olmayan bir parametre, varsayılanı olandan sonra yazılamaz; <code>SyntaxError</code> oluşur. Yazılabilseydi <code>ucret(50)</code> çağrısında 50\'nin hangi parametreye ait olduğu belirsiz kalırdı.</p><p>Doğru sıra: <code>def ucret(tarife, saat=1):</code></p>'),
dict(tur='kod', konu=K, ad='Yerel Atama', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir? Genel <code>n</code> değişir mi?</p>[[py yalniz]]\nn = 5\n\ndef sifirla():\n    n = 0\n    return n\n\nsifirla()\nprint(n)\nn = sifirla()\nprint(n)\n[[/py]]',
     cevap='<pre>5\n0</pre><ul><li>Gövdedeki atama yerel bir <code>n</code> oluşturur; ilk çağrı genel adı değiştirmez ve dönen değer kullanılmaz.</li><li>İkinci çağrıda dönen 0, dışarıda <code>n</code> adına atanmıştır.</li></ul>'),
dict(tur='mc', konu=K, ad='UnboundLocalError', soru='<p class="dsq-q"><code>artir()</code> çağrısı neden <code>UnboundLocalError</code> verir?</p>[[py yalniz]]\nsayac = 0\n\ndef artir():\n    sayac = sayac + 1\n[[/py]]',
     sik=['Genel değişkenler fonksiyon içinden okunamaz', '<code>sayac</code> gövdede yerel sayılır ve henüz değeri yoktur', 'Fonksiyonda bir <code>return</code> deyimi yazılmamıştır', '<code>sayac</code> için parametre tanımlanması zorunludur'], dogru=1,
     neden='Gövdede atama bulunması adı yerel yapar. Sağ taraf hesaplanırken yerel <code>sayac</code> değer almamıştır.'),
dict(tur='kod', konu=B, ad='Argüman Olarak Fonksiyon', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ndef iki_kez(f, x):\n    return f(f(x))\n\nprint(iki_kez(lambda n: n + 3, 10))\nprint(iki_kez(lambda n: n * n, 3))\nprint(min(-8, 5, 3, key=abs))\n[[/py]]',
     cevap='<pre>16\n81\n3</pre><ul><li><code>f</code> parametresi verilen fonksiyonu gösterir ve iki kez çağrılır: 10, 13, 16.</li><li>İkinci satırda 3\'ün karesi 9, onun karesi 81\'dir.</li><li><code>min</code> mutlak değerleri karşılaştırır: 8, 5 ve 3. Dönen değer sayının kendisidir.</li></ul>'),
dict(tur='klasik', konu=B, ad='Fonksiyonları Ayırma', yan=True, soru='<p class="dsq-q">Fonksiyon hem hesap yapar hem yazar. Alanın başka bir hesapta da kullanılabilmesi için nasıl düzenlenmelidir?</p>[[py]]\ndef daire(r):\n    print("Alan:", 3.14 * r * r)\n\ndaire(10)\n[[/py]]',
     cevap='<p>Hesap değer döndüren bir fonksiyona alınır, yazma işi çağıran yere bırakılır:</p><pre>def daire_alani(r):\n    return 3.14 * r * r\n\nprint("Alan:", daire_alani(10))\nhalka = daire_alani(10) - daire_alani(6)</pre><p>Yeni fonksiyon <code>assert</code> ile de sınanabilir.</p>'),
dict(tur='klasik', konu=B, ad='Traceback Okuma', yan=True, soru='<p class="dsq-q">Hata hangi satırda ortaya çıkmıştır? Düzeltilecek yer orası mıdır?</p>[[py hata]]\ndef birim(tutar, adet):\n    return tutar / adet\n\nprint(birim(90, 3))\nprint(birim(60, 0))\n[[/py]]',
     cevap='<p>Traceback\'in son bölümüne göre hata 2. satırda, bölme sırasında ortaya çıkmıştır.</p><p>Fonksiyon 90 ve 3 için doğru çalışır. Nedeni bir üstteki bölüm gösterir: 5. satırdaki çağrıda <code>adet</code> için 0 verilmiştir. Adedin 0 olması bekleniyorsa bu durum <code>if</code> ile ayrıca ele alınır.</p>'),
dict(tur='klasik', konu=B, ad='Mükemmel Sayı', soru='<p class="dsq-q">Kendisi dışındaki pozitif bölenlerinin toplamına eşit olan sayıya mükemmel sayı denir. Bölenleri toplayan bir fonksiyonla 1000\'e kadar olan mükemmel sayılar nasıl bulunur?</p>',
     cevap='[[py]]\ndef bolen_toplami(n):\n    toplam = 0\n    for b in range(1, n // 2 + 1):\n        if n % b == 0:\n            toplam += b\n    return toplam\n\nfor sayi in range(2, 1001):\n    if bolen_toplami(sayi) == sayi:\n        print(sayi, end=" ")\n[[/py]]<p>Bir sayının kendisi dışındaki en büyük böleni yarısını geçemez; döngü bu yüzden <code>n // 2</code> değerinde biter.</p>'),
]
