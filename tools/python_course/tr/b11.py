OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 11 sunumu: sınıf ve nesne, __init__, nitelikler, metotlar ve self, özel metotlar, kalıtım, super ve veri sınıfları.',
    'not': 'Python ile Programlama dersi Bölüm 11 ders notu: sınıf tanımlama, nitelik ve metotlar, özel metotlar, kalıtım, veri sınıfları ve ulaşım kartı uygulaması.',
    'soru': 'Python ile Programlama dersi Bölüm 11 çalışma soruları: self, sınıf niteliği, özel metotlar, kalıtım ve veri sınıfları üzerine cevaplı sorular.',
}
KONULAR = ['Sınıf ve nesne', 'Nitelikler', 'Metotlar', 'Özel metotlar', 'Kalıtım', 'Veri sınıfları']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Sınıf ve nesne</strong><p>Veriyi ve onunla çalışan fonksiyonları bir sınıfta toplamak.</p></div>
  <div class="ds-deck__card"><strong>Nitelik ve metot</strong><p><code>__init__</code> ile nesneyi kurmak, <code>self</code> ile nesnenin verisine ulaşmak.</p></div>
  <div class="ds-deck__card"><strong>Özel metotlar</strong><p><code>print</code>, <code>==</code> ve <code>len</code> işlemlerinin nesnelerle nasıl çalışacağını belirlemek.</p></div>
  <div class="ds-deck__card"><strong>Kalıtım ve veri sınıfı</strong><p>Var olan bir sınıfı genişletmek, veri taşıyan sınıfları kısa yazmak.</p></div>
</div>'''),
('Sınıf ve nesne', 'Veri ile İşlem Ayrı Olunca', '', '''
[[py]]
kart = {"sahip": "Zeynep", "bakiye": 100}

def ode(kart, ucret):
    kart["bakiye"] -= ucret

ode(kart, 20)
kart["bakye"] = 500        # yazım yanlışı, hata vermez
print(kart)
[[/py]]
<ul style="margin-top:12px">
  <li>Ulaşım kartının verisi sözlükte, işlemleri ayrı fonksiyonlarda durur.</li>
  <li>Bir sözlüğün kart olup olmadığı, hangi anahtarları taşıması gerektiği koddan anlaşılmaz.</li>
  <li><strong>Sınıf</strong>, veriyi ve o veriyle çalışan fonksiyonları tek bir tanımda toplar.</li>
</ul>'''),
('Sınıf ve nesne', 'Sınıf ve Nesne', '', '''
[[py]]
class Kart:
    def __init__(self, sahip, bakiye):
        self.sahip = sahip
        self.bakiye = bakiye

birinci = Kart("Zeynep", 100)
ikinci = Kart("Deniz", 45)
print(birinci.sahip, birinci.bakiye)
print(ikinci.sahip, ikinci.bakiye)
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Sınıf</strong> yeni bir tiptir; nesnelerin hangi veriyi taşıyacağını ve neler yapabileceğini tanımlar.</li>
  <li><strong>Nesne</strong>, sınıftan üretilen tek bir örnektir. Her kartın kendi sahibi ve bakiyesi vardır.</li>
  <li>Sınıf adları büyük harfle başlar: <code>Kart</code>, <code>OgrenciKarti</code>.</li>
</ul>'''),
('Nitelikler', '__init__ ve Nitelikler', '', '''
<div class="ds-deck__figure">[[akis]]Kart("Zeynep", 100) / çağrı > Boş nesne / oluşturulur > __init__ / nitelikler atanır > birinci / ad nesneye bağlanır[[/akis]]</div>
<ul>
  <li>Sınıf fonksiyon gibi çağrıldığında yeni bir nesne oluşur, ardından <code>__init__</code> kendiliğinden çalışır.</li>
  <li><code>self</code> o sırada kurulan nesnedir; çağrıda yazılmaz.</li>
  <li><code>self.bakiye = bakiye</code> satırı nesnede bir <strong>nitelik</strong> oluşturur. Sağdaki <code>bakiye</code> parametredir, fonksiyon bitince kaybolur.</li>
  <li>Niteliğe dışarıdan nokta ile ulaşılır: <code>birinci.bakiye</code></li>
  <li>Olmayan bir nitelik okunursa <code>AttributeError</code> oluşur.</li>
</ul>
<div class="ds-deck__callout"><code>__init__</code> bir değer döndürmez; görevi yeni nesneyi kullanıma hazırlamaktır.</div>'''),
('Metotlar', 'Metotlar', '', '''
[[py]]
class Kart:
    def __init__(self, sahip, bakiye=0):
        self.sahip = sahip
        self.bakiye = bakiye

    def yukle(self, tutar):
        self.bakiye += tutar

kart = Kart("Zeynep")
kart.yukle(150)
print(kart.bakiye)
[[/py]]
<ul style="margin-top:12px">
  <li><strong>Metot</strong>, sınıfın içinde tanımlanan fonksiyondur ve nesne üzerinden çağrılır.</li>
  <li>İlk parametre <code>self</code>'tir; noktanın solundaki nesne bu parametreye geçer.</li>
</ul>'''),
('Metotlar', 'self Neyi Gösterir?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Yazılan</th><th>Python'un yaptığı</th></tr></thead>
  <tbody>
    <tr><td><code>kart.yukle(150)</code></td><td><code>Kart.yukle(kart, 150)</code></td></tr>
    <tr><td><code>"simit".upper()</code></td><td><code>str.upper("simit")</code></td></tr>
  </tbody>
</table>
<h3 style="margin-top:14px">self unutulduğunda</h3>
[[py hata]]
class Kart:
    def yukle(tutar):
        print(tutar)

Kart().yukle(150)
[[/py]]
<p style="margin-top:10px">İletide iki argümandan söz edilir: nesnenin kendisi ve 150. Tanımda ise yalnız bir parametre vardır.</p>'''),
('Metotlar', 'Her Nesnenin Kendi Verisi Vardır', 'Adım adım', '''
[[iz]]
class Kart:  #: Sınıf tanımı okunur; henüz bir kart yoktur.
    def __init__(self, bakiye):  #: Metot tanımlanır, çalışmaz.
        self.bakiye = bakiye  #: Yeni nesneye <code>bakiye</code> niteliği eklenir.
    def yukle(self, tutar):  #: İkinci metot tanımlanır.
        self.bakiye += tutar  #: Yalnız <code>self</code> nesnesi değişir.
    def __repr__(self): return str(vars(self))  #: <code>vars(self)</code> nitelikleri sözlük olarak verir; nesne tabloda böyle görünsün diye eklendi. Gövde kısa olduğu için aynı satırdadır.
a = Kart(50)  #: <code>__init__</code> çağrılır; <code>self</code> şimdilik boştur.
b = Kart(80)  #: İkinci nesne kurulur.
a.yukle(20)  #: <code>self</code>, <code>a</code>'nın gösterdiği nesnedir.
print(a.bakiye, b.bakiye)  #: <code>b</code> değişmemiştir.
[[/iz]]'''),
('Metotlar', 'Nesnenin Verisini Korumak', '', '''
[[py]]
class Kart:
    def __init__(self, bakiye):
        self.bakiye = bakiye

    def ode(self, ucret):
        if ucret > self.bakiye:
            raise ValueError("Bakiye yetersiz")
        self.bakiye -= ucret

try:
    Kart(15).ode(20)
except ValueError as hata:
    print(hata)
[[/py]]
<ul style="margin-top:10px">
  <li>Denetim metodun içinde olunca bakiye hiçbir ödemede eksiye düşmez.</li>
  <li>Adı alt çizgiyle başlayan nitelik (<code>_bakiye</code>) sınıfın iç işidir. Python erişimi engellemez, bu bir yazım anlaşmasıdır.</li>
</ul>'''),
('Metotlar', 'Nitelik Gibi Okunan Metot: @property', '', '''
[[py]]
class Kart:
    def __init__(self, bakiye):
        self._bakiye = bakiye

    @property
    def bakiye(self):
        return self._bakiye

kart = Kart(50)
print(kart.bakiye)
[[/py]]
<ul style="margin-top:12px">
  <li>Üstüne <code>@property</code> yazılan metot, nitelik gibi parantezsiz okunur. <code>@</code> ile başlayan bu satıra <strong>süsleyici</strong> denir.</li>
  <li>Dışarıdan atama yapılamaz: <code>kart.bakiye = 500</code> satırı <code>AttributeError</code> verir.</li>
  <li>Hesaplanan değerler için de kullanılır; sonuç her okumada yeniden bulunur.</li>
</ul>'''),
('Nitelikler', 'Sınıf Niteliği', '', '''
[[py]]
class Kart:
    UCRET = 20                     # sınıf niteliği, ortaktır

    def __init__(self, bakiye):
        self.bakiye = bakiye       # nesne niteliği

a, b = Kart(100), Kart(50)
Kart.UCRET = 25
print(a.UCRET, b.UCRET, a.bakiye, b.bakiye)
[[/py]]
<ul style="margin-top:12px">
  <li>Sınıf gövdesinde atanan ad bütün nesnelerde ortaktır.</li>
  <li>Bir nitelik önce nesnede aranır, bulunmazsa sınıfa bakılır.</li>
  <li><code>a.UCRET = 5</code> sınıfı değiştirmez; yalnız <code>a</code> nesnesine aynı adda bir nitelik ekler.</li>
</ul>'''),
('Nitelikler', 'Ortak Liste Hatası', '', '''
<div class="py-cols">
<div><h3>Yanlış</h3>
[[py]]
class Kart:
    binisler = []

a = Kart()
b = Kart()
a.binisler.append("Sahil")
print(b.binisler)
[[/py]]</div>
<div><h3>Doğru</h3>
[[py]]
class Kart:
    def __init__(self):
        self.binisler = []

a = Kart()
b = Kart()
a.binisler.append("Sahil")
print(b.binisler)
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>Soldaki sınıfta tek bir liste vardır; iki kart da onu gösterir.</li>
  <li><code>append</code> yeni bir nitelik oluşturmaz, var olan listeyi değiştirir.</li>
  <li>Nesneye özgü liste, sözlük ve kümeler <code>__init__</code> içinde kurulur.</li>
</ul>'''),
('Özel metotlar', 'Nesneyi Yazdırmak', '', '''
[[py]]
class Kart:
    def __init__(self, sahip, bakiye):
        self.sahip, self.bakiye = sahip, bakiye

    def __str__(self):
        return f"{self.sahip}: {self.bakiye} TL"

    def __repr__(self):
        return f"Kart({self.sahip!r}, {self.bakiye})"

kart = Kart("Deniz", 45)
print(kart)
print([kart])
[[/py]]
<ul style="margin-top:10px">
  <li><code>__str__</code> kullanıcıya, <code>__repr__</code> programcıya gösterilecek metni verir.</li>
  <li>Listeler öğelerini <code>__repr__</code> ile yazar. <code>!r</code> değerin <code>repr</code> biçimini ister.</li>
</ul>'''),
('Özel metotlar', 'İşleçler ve Özel Metotlar', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Yazılan</th><th>Çağrılan metot</th><th>Dönüş değeri</th></tr></thead>
  <tbody>
    <tr><td><code>print(a)</code>, <code>str(a)</code></td><td><code>__str__</code></td><td>dizgi</td></tr>
    <tr><td><code>len(a)</code></td><td><code>__len__</code></td><td>sıfır ya da pozitif tam sayı</td></tr>
    <tr><td><code>a == b</code></td><td><code>__eq__</code></td><td><code>True</code> / <code>False</code></td></tr>
    <tr><td><code>a &lt; b</code>, <code>sorted(...)</code></td><td><code>__lt__</code></td><td><code>True</code> / <code>False</code></td></tr>
    <tr><td><code>a + b</code></td><td><code>__add__</code></td><td>çoğunlukla yeni bir nesne</td></tr>
  </tbody>
</table>
<ul style="margin-top:12px">
  <li>Bu metotlar doğrudan çağrılmaz; ilgili işlem yapılınca Python çağırır.</li>
  <li><code>__eq__</code> yazılmamışsa <code>==</code> yalnız aynı nesne için <code>True</code> verir.</li>
  <li>Yalnız anlamı açık olan işlemler tanımlanır: iki kartı toplamanın belirgin bir anlamı yoktur.</li>
</ul>'''),
('Kalıtım', 'Kalıtım', '', '''
[[py]]
class Kart:
    UCRET = 20
    def __init__(self, bakiye):
        self.bakiye = bakiye
    def ode(self):
        self.bakiye -= self.UCRET

class OgrenciKarti(Kart):
    UCRET = 10

kart = OgrenciKarti(100)
kart.ode()
print(kart.bakiye, isinstance(kart, Kart))
[[/py]]
<ul style="margin-top:10px">
  <li><code>OgrenciKarti</code> alt sınıf, <code>Kart</code> üst sınıftır. Alt sınıf bütün metotları <strong>kalıtımla</strong> alır; yalnız farkı yazılır.</li>
  <li>Alt sınıfta aynı adla yapılan tanım üst sınıftakinin yerine geçer. <code>isinstance</code> üst sınıf için de <code>True</code> verir.</li>
</ul>'''),
('Kalıtım', 'super ile Üst Sınıfı Çağırmak', '', '''
[[py]]
class Kart:
    def __init__(self, sahip):
        self.sahip = sahip
    def bilgi(self):
        return self.sahip

class OgrenciKarti(Kart):
    def __init__(self, sahip, okul):
        super().__init__(sahip)
        self.okul = okul
    def bilgi(self):
        return super().bilgi() + ", " + self.okul

print(OgrenciKarti("Zeynep", "Giresun Üniversitesi").bilgi())
[[/py]]
<ul style="margin-top:8px">
  <li><code>super()</code> üst sınıfın metoduna ulaşır; ortak iş yeniden yazılmaz.</li>
  <li>Kalıtım “bir türüdür” ilişkisi içindir: öğrenci kartı bir karttır.</li>
</ul>'''),
('Veri sınıfları', 'Veri Sınıfları', '', '''
[[py]]
from dataclasses import dataclass

@dataclass
class Binis:
    hat: str
    ucret: int = 20

a = Binis("Sahil")
print(a)
print(a == Binis("Sahil", 20))
[[/py]]
<ul style="margin-top:12px">
  <li><code>@dataclass</code>, yazılan alanlara bakarak <code>__init__</code>, <code>__repr__</code> ve <code>__eq__</code> metotlarını üretir.</li>
  <li><code>hat: str</code> bir <strong>tip açıklamasıdır</strong>; çalışma sırasında denetlenmez.</li>
  <li>Varsayılan değeri olan alanlar sona yazılır.</li>
  <li>Boş liste için <code>field(default_factory=list)</code> kullanılır.</li>
</ul>'''),
('Veri sınıfları', 'Bölümün Uygulaması: Ulaşım Kartı', '', '''
[[py]]
from dataclasses import dataclass, field

@dataclass
class Kart:
    sahip: str
    bakiye: int
    binisler: list = field(default_factory=list)

    def ode(self, hat, ucret=20):
        if ucret > self.bakiye:
            raise ValueError("Bakiye yetersiz")
        self.bakiye -= ucret
        self.binisler.append(hat)

kart = Kart("Zeynep", 50)
kart.ode("Sahil")
kart.ode("Kampüs")
print(kart)
[[/py]]'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Sınıf bir tip tanımlar; nesne o tipin bir örneğidir.</li>
  <li><code>__init__</code> yeni nesnenin niteliklerini kurar, <code>self</code> üzerinde çalışılan nesnedir.</li>
  <li>Sınıf niteliği ortaktır; liste gibi değişebilen değerler <code>__init__</code> içinde kurulur.</li>
  <li>Özel metotlar <code>print</code>, <code>len</code>, <code>==</code> gibi işlemlerin davranışını belirler.</li>
  <li>Alt sınıf üst sınıfın metotlarını alır; <code>super()</code> üst sınıfın metodunu çağırır.</li>
  <li>Veri sınıfları, görevi veri taşımak olan sınıfların tekrar eden kodunu üretir.</li>
</ul>
<div class="ds-deck__callout">İki değişkenli kısa bir program için sınıf gerekmez. Aynı veri birçok fonksiyona birlikte veriliyorsa sınıf yararlı olur.</div>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Classes”, docs.python.org/3/tutorial/classes.html.</li>
  <li>Python Software Foundation, <em>dataclasses</em>, docs.python.org/3/library/dataclasses.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Önceki bölümlerde sayı, dizgi, liste ve sözlük gibi Python ile gelen tipler kullanıldı. Bu bölümde yeni tiplerin nasıl tanımlandığı anlatılır. Örnekler tek bir uygulama üzerinde ilerler: şehir içi ulaşımda kullanılan bir kart. Önce kartın verisi bir sınıfta toplanır, ardından yükleme ve ödeme metotları eklenir. Sonraki kısımlarda kart ekrana düzgün yazılır, karşılaştırılır ve öğrenci kartı gibi yeni türlere genişletilir. Bölümün sonunda aynı uygulama veri sınıflarıyla kısaltılır.'
CIKTILAR = [
    ('Sınıf ve nesne', 'Sınıf ile nesne arasındaki farkı açıklamak, sınıf tanımlamak ve nesne oluşturmak.'),
    ('Nitelik ve metot', '<code>__init__</code> ile nitelikleri kurmak, <code>self</code> kullanan metotlar yazmak, <code>@property</code> ile salt okunur değer sunmak, sınıf niteliğini nesne niteliğinden ayırt etmek.'),
    ('Özel metotlar', '<code>__str__</code>, <code>__repr__</code>, <code>__eq__</code>, <code>__lt__</code> ve <code>__len__</code> metotlarını tanımlamak.'),
    ('Kalıtım ve veri sınıfı', 'Bir sınıfı kalıtımla genişletmek, <code>super()</code> ile üst sınıfı çağırmak, <code>@dataclass</code> kullanmak.'),
]
NOT = [
('Sınıf ve nesne', '''
<h3>Neden sınıf?</h3>
<p>Bir ulaşım kartının sahibi ve bakiyesi vardır. Bu bilgiler bir sözlükte tutulabilir, ödeme işlemi de bir fonksiyonla yapılabilir:</p>
[[py]]
kart = {"sahip": "Zeynep", "bakiye": 100}

def ode(kart, ucret):
    kart["bakiye"] -= ucret

ode(kart, 20)
kart["bakye"] = 500
print(kart)
[[/py]]
<p>Program çalışır, ancak iki zayıf yanı vardır. Birincisi, kartın hangi bilgileri taşıması gerektiği hiçbir yerde yazılı değildir. Yanlış yazılan <code>"bakye"</code> anahtarı sözlüğe sessizce eklenmiştir. İkincisi, <code>ode</code> fonksiyonunun yalnız kartlarla çalıştığı adından ya da tanımından anlaşılmaz. Program büyüdükçe hangi fonksiyonun hangi sözlükle kullanılacağını izlemek zorlaşır.</p>
<p>Sınıf, veriyi ve o veriyle çalışan fonksiyonları tek bir tanımda birleştirir.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 11.1</span>
<p><strong>Sınıf</strong> (<span lang="en">class</span>), yeni bir tip tanımlar: bu tipteki değerlerin hangi veriyi taşıyacağını ve onlarla hangi işlemlerin yapılabileceğini belirler. Sınıftan üretilen her değere <strong>nesne</strong> (<span lang="en">object</span>) ya da örnek (<span lang="en">instance</span>) denir.</p></div>
<h3>İlk sınıf</h3>
[[py]]
class Kart:
    def __init__(self, sahip, bakiye):
        self.sahip = sahip
        self.bakiye = bakiye

birinci = Kart("Zeynep", 100)
ikinci = Kart("Deniz", 45)
print(birinci.sahip, birinci.bakiye)
print(ikinci.sahip, ikinci.bakiye)
[[/py]]
<p>Tanım <code>class</code> sözcüğüyle başlar. Sınıf adlarının her sözcüğü büyük harfle başlatılır ve sözcükler bitişik yazılır: <code>Kart</code>, <code>OgrenciKarti</code>. Bu bir kural değil, Python programcılarının ortak yazım alışkanlığıdır; böylece sınıf adları değişken ve fonksiyon adlarından kolayca ayrılır.</p>
<p>Tanımın kendisi bir kart oluşturmaz. <code>Kart("Zeynep", 100)</code> yazıldığında sınıf bir fonksiyon gibi çağrılır ve yeni bir nesne üretilir. Yukarıdaki programda bir sınıf, iki nesne vardır. İki kartın sahibi ve bakiyesi birbirinden bağımsızdır. Tanımın içindeki <code>__init__</code> ve <code>self</code> 11.2'de açıklanır.</p>
<p>Nesneler aslında ilk bölümden beri kullanılmaktadır. <code>"simit"</code> değeri <code>str</code> sınıfının, <code>[1, 2]</code> değeri <code>list</code> sınıfının bir nesnesidir. <code>type</code> fonksiyonu bir değerin sınıfını verir:</p>
[[py]]
class Kart:
    pass

print(type("simit"))
print(type([1, 2]))
print(type(Kart()))
[[/py]]
<p><code>pass</code> hiçbir iş yapmaz; içi boş bir bloğun yerini tutar. Son satırdaki <code>__main__</code>, Bölüm 10'da görülen modül adıdır; sınıfın çalıştırılan dosyada tanımlandığını gösterir.</p>
'''),
('Nitelikler ve __init__', '''
<h3>__init__ metodu</h3>
<p>Bir nesnenin taşıdığı değerlere <strong>nitelik</strong> (<span lang="en">attribute</span>) denir. Nitelikler nokta ile yazılır: <code>birinci.bakiye</code>. Nitelikleri başlangıçta kurma işi <code>__init__</code> metoduna verilir. Adın başında ve sonunda ikişer alt çizgi bulunur.</p>
<figure class="nt-fig">[[akis]]Kart("Zeynep", 100) / çağrı > Boş nesne / oluşturulur > __init__ / nitelikler atanır > birinci / ad nesneye bağlanır[[/akis]]<figcaption>Şekil 11.1: Bir nesnenin oluşturulması.</figcaption></figure>
<p>Sınıf çağrıldığında önce boş bir nesne oluşur. Ardından <code>__init__</code> kendiliğinden çalışır ve bu nesneyi <code>self</code> adıyla alır. <code>self.bakiye = bakiye</code> satırında iki ayrı şey aynı adı taşır. Sağdaki <code>bakiye</code> bir parametredir ve metot bitince ortadan kalkar. Soldaki <code>self.bakiye</code> ise nesnenin niteliğidir ve nesne var oldukça kalır.</p>
<p>Parametreler, öteki fonksiyonlarda olduğu gibi varsayılan değer alabilir. Nitelikler sonradan da değiştirilebilir:</p>
[[py]]
class Kart:
    def __init__(self, sahip, bakiye=0):
        self.sahip = sahip
        self.bakiye = bakiye

kart = Kart("Deniz")
print(kart.bakiye)
kart.bakiye = 60
print(kart.bakiye)
[[/py]]
<p>Tanımlanmamış bir nitelik okunursa <code>AttributeError</code> oluşur. Sözlük örneğindeki yazım yanlışı burada okuma sırasında ortaya çıkar, üstelik ileti doğru adı da önerir:</p>
[[py hata]]
class Kart:
    def __init__(self, bakiye):
        self.bakiye = bakiye

kart = Kart(100)
print(kart.bakye)
[[/py]]
<p>Atama için aynı güvence yoktur: <code>kart.bakye = 500</code> satırı hata vermez, nesneye yeni bir nitelik ekler. Bu nedenle niteliklerin hepsi <code>__init__</code> içinde kurulur ve sonraki değişiklikler olabildiğince metotlara bırakılır.</p>
<h3>Sınıf niteliği</h3>
<p>Sınıf gövdesinde, metotların dışında atanan bir ad <strong>sınıf niteliğidir</strong> ve bütün nesnelerde ortaktır. Biniş ücreti gibi her kart için aynı olan değerler böyle yazılır:</p>
[[py]]
class Kart:
    UCRET = 20

    def __init__(self, bakiye):
        self.bakiye = bakiye

a = Kart(100)
b = Kart(50)
Kart.UCRET = 25
print(a.UCRET, b.UCRET)
a.UCRET = 5
print(a.UCRET, b.UCRET, Kart.UCRET)
[[/py]]
<p>Python bir niteliği önce nesnede arar, bulamazsa sınıfa bakar. İlk çıktıda iki nesne de sınıftaki değeri verir. <code>a.UCRET = 5</code> ataması sınıfa dokunmaz; yalnız <code>a</code> nesnesine aynı adda bir nitelik ekler. Bu yüzden son satırda <code>b</code> ve sınıf 25 değerini korur.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Her nesnede ayrı olması gereken bir listeyi sınıf niteliği olarak yazmak. Aşağıda iki kart aynı listeyi paylaşır:</p>
[[py]]
class Kart:
    binisler = []

a = Kart()
b = Kart()
a.binisler.append("Sahil")
print(b.binisler)
[[/py]]
<p><code>append</code> yeni bir nitelik oluşturmaz, sınıftaki tek listeyi değiştirir. Bölüm 7'de iki adın aynı listeyi göstermesiyle ilgili anlatılanlar burada da geçerlidir. Doğrusu, <code>__init__</code> içinde <code>self.binisler = []</code> yazmaktır; o zaman her nesne için yeni bir liste kurulur.</p></div>
'''),
('Metotlar', '''
<h3>Metot tanımlama</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 11.2</span>
<p><strong>Metot</strong>, sınıf içinde tanımlanan ve nesne üzerinden çağrılan fonksiyondur. İlk parametresi, üzerinde çalıştığı nesnedir ve <code>self</code> diye adlandırılır.</p></div>
<p>Karta para yükleme ve ücret ödeme işlemleri birer metot olur:</p>
[[py]]
class Kart:
    def __init__(self, sahip, bakiye=0):
        self.sahip = sahip
        self.bakiye = bakiye

    def yukle(self, tutar):
        self.bakiye += tutar

    def binis_hakki(self, ucret):
        return self.bakiye // ucret

kart = Kart("Zeynep")
kart.yukle(150)
print(kart.bakiye)
print(kart.binis_hakki(20))
[[/py]]
<p><code>yukle</code> nesneyi değiştirir ve bir değer döndürmez. <code>binis_hakki</code> nesneyi değiştirmez, hesapladığı sonucu <code>return</code> ile verir. Bir metodun bu iki işten yalnız birini yapması, sınıfın kullanılmasını kolaylaştırır.</p>
<h3>self parametresi</h3>
<p><code>kart.yukle(150)</code> çağrısında parantez içinde tek argüman vardır, tanımda ise iki parametre bulunur. Aradaki farkı Python kapatır: noktanın solundaki nesneyi ilk argüman olarak ekler. Aşağıdaki iki çağrı aynı işi yapar:</p>
[[py]]
class Kart:
    def __init__(self, bakiye):
        self.bakiye = bakiye

    def yukle(self, tutar):
        self.bakiye += tutar

kart = Kart(0)
kart.yukle(150)
Kart.yukle(kart, 150)
print(kart.bakiye)
[[/py]]
<p>İkinci yazım yalnız ne olduğunu göstermek içindir, uygulamada birincisi kullanılır. <code>self</code> özel bir sözcük değildir; başka bir ad da çalışır. Ancak bütün Python programlarında bu ad kullanıldığı için değiştirilmesi kodu okuyanları yanıltır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Tanımda <code>self</code> parametresini unutmak:</p>
[[py hata]]
class Kart:
    def yukle(tutar):
        print(tutar)

Kart().yukle(150)
[[/py]]
<p>Çağrıda bir argüman yazıldığı hâlde ileti iki argümandan söz eder. Fazladan görünen argüman nesnenin kendisidir. Metodun içinde <code>self.bakiye</code> yerine yalnız <code>bakiye</code> yazmak da benzer bir hatadır; Python bu adı sıradan bir değişken olarak arar ve çoğunlukla <code>NameError</code> verir.</p></div>
<h3>Veriyi denetlemek</h3>
<p>Bakiyenin eksiye düşmemesi gerekiyorsa bu kural ödeme metodunun içine yazılır. Böylece kartı kullanan her program aynı denetimden geçer:</p>
[[py]]
class Kart:
    def __init__(self, bakiye):
        self.bakiye = bakiye

    def ode(self, ucret):
        if ucret > self.bakiye:
            raise ValueError("Bakiye yetersiz")
        self.bakiye -= ucret

kart = Kart(35)
for i in range(2):
    try:
        kart.ode(20)
        print("Ödendi, kalan:", kart.bakiye)
    except ValueError as hata:
        print("Ödenmedi:", hata)
[[/py]]
<p>Denetim, bakiye değiştirilmeden önce yapılır. Hata oluştuğunda nesne eski durumunda kalır.</p>
<p>Dışarıdan <code>kart.bakiye = -10</code> yazılmasını Python engellemez. Bir niteliğin yalnız sınıfın kendi metotlarınca değiştirilmesi isteniyorsa adı tek alt çizgiyle başlatılır: <code>_bakiye</code>. Bu işaret bir kilit değildir; niteliğin sınıfın iç işi olduğunu öteki programcılara bildirir.</p>
<h3>Nitelik gibi okunan metot</h3>
<p>Bakiye <code>_bakiye</code> adıyla saklandığında dışarıdan okunması için ayrı bir yol gerekir. Üstüne <code>@property</code> yazılan bir metot, parantez kullanılmadan, nitelik gibi okunur. <code>@</code> ile başlayan bu tür satırlara <strong>süsleyici</strong> (<span lang="en">decorator</span>) denir; süsleyici, altındaki tanımın davranışını değiştirir ya da genişletir.</p>
[[py]]
class Kart:
    UCRET = 20

    def __init__(self, bakiye):
        self._bakiye = bakiye

    def yukle(self, tutar):
        if tutar <= 0:
            raise ValueError("Tutar pozitif olmalı")
        self._bakiye += tutar

    @property
    def bakiye(self):
        return self._bakiye

    @property
    def binis_hakki(self):
        return self._bakiye // self.UCRET

kart = Kart(50)
kart.yukle(60)
print(kart.bakiye, kart.binis_hakki)
try:
    kart.bakiye = 500
except AttributeError as hata:
    print("Hata:", hata)
[[/py]]
<p><code>bakiye</code> yalnız okunabilir. Değeri değiştirmenin yolu <code>yukle</code> metodudur ve bu metot tutarı denetler. <code>binis_hakki</code> ise hiçbir yerde saklanmaz, her okunduğunda bakiyeden hesaplanır; bu yüzden bakiye değiştiğinde eski bir değer göstermez.</p>
<p>Her nitelik için <code>@property</code> yazmak gerekmez. Denetim ya da hesap gerekmiyorsa sıradan nitelik yeterlidir. İkisi aynı biçimde okunduğundan sonradan geçiş yapılması, değeri okuyan programları etkilemez.</p>
'''),
('Özel metotlar', '''
<p>Adı iki alt çizgiyle başlayıp biten metotlara <strong>özel metot</strong> (<span lang="en">special method</span>) denir. Bunlar genellikle doğrudan çağrılmaz; belirli bir işlem yapıldığında Python tarafından çağrılır. <code>__init__</code> bunların ilkidir.</p>
<h3>__str__ ve __repr__</h3>
<p>Yeni tanımlanmış bir sınıfın nesnesi <code>print</code> ile yazdırıldığında, varsayılan olarak sınıfın adını ve bellekteki adresini içeren, işe yaramayan bir metin çıkar. <code>__str__</code> metodu bu metni belirler:</p>
[[py]]
class Kart:
    def __init__(self, sahip, bakiye):
        self.sahip = sahip
        self.bakiye = bakiye

    def __str__(self):
        return f"{self.sahip}: {self.bakiye} TL"

    def __repr__(self):
        return f"Kart({self.sahip!r}, {self.bakiye})"

kart = Kart("Deniz", 45)
print(kart)
print([kart])
[[/py]]
<p>İki metot da ekrana bir şey yazmaz, dizgi döndürür. <code>__str__</code> kullanıcının okuyacağı metni verir. <code>__repr__</code> ise programcı içindir ve elden geldiğince nesneyi yeniden oluşturacak ifadeye benzetilir. Liste, içindeki öğeleri <code>__repr__</code> ile gösterdiği için iki çıktı farklıdır. f-dizgisindeki <code>!r</code>, değerin <code>repr</code> biçimini ister; <code>Deniz</code> bu yüzden tırnak içinde yazılmıştır.</p>
<p>Yalnız biri yazılacaksa <code>__repr__</code> yeğlenir, çünkü <code>__str__</code> bulunmadığında <code>print</code> de onu kullanır.</p>
<h3>Karşılaştırma</h3>
<p>Sınıfta başka bir tanım yapılmamışsa <code>==</code>, iki adın aynı nesneyi gösterip göstermediğine bakar. Niteliklerin karşılaştırılması isteniyorsa <code>__eq__</code> yazılır. <code>sorted</code> fonksiyonunun nesneleri sıralayabilmesi için de “küçüktür” işleminin karşılığı olan <code>__lt__</code> gerekir:</p>
[[py]]
class Binis:
    def __init__(self, hat, ucret):
        self.hat = hat
        self.ucret = ucret

    def __eq__(self, diger):
        return self.hat == diger.hat and self.ucret == diger.ucret

    def __lt__(self, diger):
        return self.ucret < diger.ucret

    def __repr__(self):
        return f"{self.hat}-{self.ucret}"

a, b, c = Binis("Sahil", 20), Binis("Kampüs", 10), Binis("Sahil", 20)
print(a == c, a is c)
print(sorted([a, b, c]))
[[/py]]
<p><code>a</code> ile <code>c</code> eşittir, ama aynı nesne değildir. <code>__eq__</code> tanımlayan bir sınıfın nesneleri, <code>__hash__</code> metodu da yazılmadıkça sözlük anahtarı ya da küme öğesi olamaz. Yalnız bir kez sıralama yapılacaksa <code>__lt__</code> yazmak gerekmez; <code>sorted(liste, key=...)</code> yeterlidir.</p>
<h3>Uzunluk ve öteki işlemler</h3>
<p><code>__len__</code> metodu <code>len</code> fonksiyonunun vereceği sayıyı belirler. Bir kart için bu sayı, yapılan binişlerin sayısı olabilir:</p>
[[py]]
class Kart:
    def __init__(self):
        self.binisler = []

    def bin(self, hat):
        self.binisler.append(hat)

    def __len__(self):
        return len(self.binisler)

kart = Kart()
kart.bin("Sahil")
kart.bin("Kampüs")
print(len(kart))
[[/py]]
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 11.1: Sık kullanılan özel metotlar.</caption>
<thead><tr><th scope="col">Metot</th><th scope="col">Ne zaman çağrılır?</th><th scope="col">Ne döndürür?</th></tr></thead><tbody>
<tr><th scope="row"><code>__init__</code></th><td>Nesne oluşturulurken</td><td>Değer döndürmez</td></tr>
<tr><th scope="row"><code>__str__</code></th><td><code>print(a)</code>, <code>str(a)</code></td><td>Okunacak metin</td></tr>
<tr><th scope="row"><code>__repr__</code></th><td>Kabukta ve listelerin içinde</td><td>Nesneyi tanıtan metin</td></tr>
<tr><th scope="row"><code>__eq__</code></th><td><code>a == b</code></td><td><code>True</code> ya da <code>False</code></td></tr>
<tr><th scope="row"><code>__lt__</code></th><td><code>a &lt; b</code>, <code>sorted</code></td><td><code>True</code> ya da <code>False</code></td></tr>
<tr><th scope="row"><code>__len__</code></th><td><code>len(a)</code></td><td>Sıfır ya da pozitif tam sayı</td></tr>
<tr><th scope="row"><code>__add__</code></th><td><code>a + b</code></td><td>Çoğunlukla yeni bir nesne</td></tr>
</tbody></table></div>
<p>Bir özel metot, işlemin anlamı açık olduğunda yazılır. İki süreyi toplamanın ne demek olduğu bellidir; iki ulaşım kartını toplamanın ise belirgin bir anlamı yoktur.</p>
'''),
('Kalıtım', '''
<h3>Var olan bir sınıfı genişletmek</h3>
<p>Öğrenci kartı da bir ulaşım kartıdır: para yüklenir, ücret ödenir. Tek fark indirimli ücrettir. <code>Kart</code> sınıfını kopyalayıp değiştirmek yerine ondan yeni bir sınıf türetilir. Buna <strong>kalıtım</strong> (<span lang="en">inheritance</span>) denir.</p>
[[py]]
class Kart:
    UCRET = 20

    def __init__(self, sahip, bakiye):
        self.sahip = sahip
        self.bakiye = bakiye

    def ode(self):
        self.bakiye -= self.UCRET

class OgrenciKarti(Kart):
    UCRET = 10

for kart in [Kart("Ali", 100), OgrenciKarti("Zeynep", 100)]:
    kart.ode()
    print(kart.sahip, kart.bakiye)
[[/py]]
<p>Parantez içindeki <code>Kart</code> <strong>üst sınıf</strong>, <code>OgrenciKarti</code> ise <strong>alt sınıftır</strong>. Alt sınıfta <code>__init__</code> ve <code>ode</code> yazılmamıştır; Python bir adı alt sınıfta bulamazsa üst sınıfta arar. <code>UCRET</code> ise alt sınıfta yeniden tanımlandığı için öğrenci kartında 10 değeri kullanılır.</p>
<p><code>ode</code> metodunun <code>Kart.UCRET</code> yerine <code>self.UCRET</code> yazması burada önemlidir. <code>Kart.UCRET</code> yazılsaydı öğrenci kartından da 20 TL düşülürdü.</p>
<h3>super ile üst sınıfı çağırmak</h3>
<p>Alt sınıf, üst sınıftaki bir metodu aynı adla yeniden tanımlayabilir. Bu durumda alt sınıfın metodu geçerli olur. Üst sınıfın yaptığı iş yine de gerekiyorsa <code>super()</code> ile çağrılır:</p>
[[py]]
class Kart:
    def __init__(self, sahip, bakiye):
        self.sahip = sahip
        self.bakiye = bakiye

    def bilgi(self):
        return f"{self.sahip}: {self.bakiye} TL"

class OgrenciKarti(Kart):
    def __init__(self, sahip, bakiye, okul):
        super().__init__(sahip, bakiye)
        self.okul = okul

    def bilgi(self):
        return super().bilgi() + f" ({self.okul})"

kart = OgrenciKarti("Zeynep", 100, "Giresun Üniversitesi")
print(kart.bilgi())
print(isinstance(kart, OgrenciKarti), isinstance(kart, Kart))
[[/py]]
<p><code>isinstance</code>, bir nesnenin verilen sınıftan ya da onun alt sınıflarından olup olmadığını denetler. Öğrenci kartı her iki sorguda da <code>True</code> verir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Alt sınıfa <code>__init__</code> yazıp <code>super().__init__(...)</code> çağrısını unutmak. O zaman üst sınıfın <code>__init__</code> metodu çalışmaz, <code>sahip</code> ve <code>bakiye</code> nitelikleri kurulmaz. Hata nesne oluşturulurken görülmez; nitelik ilk kez okunduğunda <code>AttributeError</code> olarak ortaya çıkar.</p></div>
<h3>Kalıtım ne zaman uygundur?</h3>
<p>Kalıtım, iki sınıf arasında “bir türüdür” ilişkisi varsa uygundur: öğrenci kartı, kartın bir türüdür. Bir nesnenin başka nesneleri taşıması ise ayrı bir durumdur. Kartın binişleri vardır, ama kart bir biniş değildir. Bu ilişkide binişler kartın bir niteliğinde, örneğin bir listede tutulur. Emin olunamayan durumlarda nesneyi nitelik olarak tutmak çoğunlukla daha sade bir çözüm verir.</p>
'''),
('Veri sınıfları', '''
<p>Bazı sınıfların asıl görevi birkaç değeri bir arada tutmaktır. Bunlar için <code>__init__</code>, <code>__repr__</code> ve <code>__eq__</code> metotlarını her seferinde yazmak aynı kodun yinelenmesi demektir. Standart kütüphanedeki <code>dataclasses</code> modülü bu metotları üretir:</p>
[[py]]
from dataclasses import dataclass

@dataclass
class Binis:
    hat: str
    ucret: int = 20

a = Binis("Sahil")
b = Binis("Sahil", 20)
print(a)
print(a == b)
[[/py]]
<p><code>@dataclass</code> da <code>@property</code> gibi bir süsleyicidir; hemen altındaki sınıf tanımını alır ve ona eklemeler yapar. Sınıf gövdesindeki her satır bir alanın adını ve tipini verir. Varsayılan değeri olan alanlar, olmayanlardan sonra yazılır.</p>
<p><code>hat: str</code> yazımı bir <strong>tip açıklamasıdır</strong>. Kodu okuyana ve düzenleyicilere bilgi verir, ancak program çalışırken denetlenmez:</p>
[[py]]
from dataclasses import dataclass

@dataclass
class Binis:
    hat: str
    ucret: int

print(Binis(52, "yirmi"))
[[/py]]
<p>Tipler yanlış olduğu hâlde nesne oluşturulmuştur. Değerin denetlenmesi gerekiyorsa bu iş yine metotlarda yapılır.</p>
<h3>Liste alanları</h3>
<p>Ortak liste sorunu veri sınıflarında da çıkabileceği için boş listenin varsayılan değer olarak yazılmasına izin verilmez:</p>
[[py]]
from dataclasses import dataclass, field

try:
    @dataclass
    class Kart:
        binisler: list = []
except ValueError as hata:
    print(hata)

@dataclass
class Kart:
    binisler: list = field(default_factory=list)

a, b = Kart(), Kart()
a.binisler.append("Sahil")
print(a, b)
[[/py]]
<p><code>default_factory=list</code>, her yeni nesne için <code>list()</code> çağrısı yapılmasını sağlar; iki kartın listesi artık ayrıdır. Veri sınıfına öteki sınıflarda olduğu gibi metot da eklenebilir.</p>
'''),
('Uygulama: ulaşım kartı', '''
<p>Bölümde tanıtılan parçalar aşağıdaki programda birleşir. Biniş bilgisi bir veri sınıfında, kartın kuralları <code>Kart</code> sınıfında, öğrenciye özgü fark ise alt sınıfta tutulur.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 11.1: Biniş kaydı tutan kart</span>
[[py]]
from dataclasses import dataclass

@dataclass
class Binis:
    hat: str
    ucret: int

class Kart:
    UCRET = 20

    def __init__(self, sahip, bakiye=0):
        self.sahip = sahip
        self.bakiye = bakiye
        self.binisler = []

    def bin(self, hat):
        if self.UCRET > self.bakiye:
            raise ValueError(f"{self.sahip}: bakiye yetersiz")
        self.bakiye -= self.UCRET
        self.binisler.append(Binis(hat, self.UCRET))

    def __len__(self):
        return len(self.binisler)

    def __str__(self):
        return f"{self.sahip:<8}{len(self):>3} biniş{self.bakiye:>6} TL"

class OgrenciKarti(Kart):
    UCRET = 10

kartlar = [Kart("Ali", 50), OgrenciKarti("Zeynep", 50)]
for hat in ["Sahil", "Kampüs", "Sahil"]:
    for kart in kartlar:
        try:
            kart.bin(hat)
        except ValueError as hata:
            print(hata)
for kart in kartlar:
    print(kart)
print(kartlar[1].binisler[0])
[[/py]]
</div>
<p>Ali'nin 50 TL'si iki binişe yeter; üçüncü binişte istisna oluşur ve bakiye 10 TL'de kalır. Zeynep aynı üç binişi 30 TL'ye yapar. Döngüde kartın hangi türden olduğu sorulmaz. Her nesne <code>bin</code> metodunu kendi <code>UCRET</code> değeriyle çalıştırır. Farklı sınıflardan nesnelerin aynı adlı metotla kullanılabilmesine <strong>çok biçimlilik</strong> (<span lang="en">polymorphism</span>) denir.</p>
<p>Yeni bir kart türü eklemek için döngünün değişmesi gerekmez. Örneğin 65 yaş üstü için <code>UCRET = 0</code> olan bir alt sınıf yazılması yeterlidir.</p>
'''),
('Özet', '''
<ul>
<li>Sınıf yeni bir tip tanımlar. Sınıf çağrıldığında o tipte bir nesne oluşur.</li>
<li><code>__init__</code> yeni nesnenin niteliklerini kurar. Metotların ilk parametresi olan <code>self</code>, üzerinde çalışılan nesnedir.</li>
<li>Sınıf niteliği bütün nesnelerde ortaktır. Nesneye özgü listeler <code>__init__</code> içinde oluşturulur.</li>
<li>Kuralların metotların içinde denetlenmesi, nesnenin geçersiz bir duruma düşmesini önler. <code>@property</code> bir değeri dışarıya salt okunur olarak sunar.</li>
<li><code>__str__</code>, <code>__repr__</code>, <code>__eq__</code>, <code>__lt__</code> ve <code>__len__</code>, nesnenin yazdırma, karşılaştırma ve uzunluk işlemlerindeki davranışını belirler.</li>
<li>Alt sınıf, üst sınıfın metotlarını alır ve yalnız farklarını tanımlar. <code>super()</code> üst sınıfın metodunu çağırır.</li>
<li><code>@dataclass</code>, veri taşıyan sınıflar için <code>__init__</code>, <code>__repr__</code> ve <code>__eq__</code> metotlarını üretir.</li>
</ul>
'''),
]
DENE = [
('<p><code>Dikdortgen</code> adında bir sınıf istenmektedir. Nesne iki kenarla kurulmalı, <code>alan()</code> metodu alanı, <code>cevre()</code> metodu çevreyi döndürmelidir. Sınıf nasıl yazılır?</p>',
 '[[py]]\nclass Dikdortgen:\n    def __init__(self, uzun, kisa):\n        self.uzun = uzun\n        self.kisa = kisa\n\n    def alan(self):\n        return self.uzun * self.kisa\n\n    def cevre(self):\n        return 2 * (self.uzun + self.kisa)\n\nd = Dikdortgen(5, 3)\nprint(d.alan(), d.cevre())\n[[/py]]<p>Alan ve çevre nitelik olarak saklanmaz. Kenarlardan biri değiştirilirse metotlar yeni değerlerle hesap yapar.</p>'),
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\nclass Sayac:\n    toplam = 0\n\n    def __init__(self):\n        Sayac.toplam += 1\n        self.no = Sayac.toplam\n\na = Sayac()\nb = Sayac()\nprint(a.no, b.no, a.toplam)\n[[/py]]',
 '<p>Çıktı <code>1 2 2</code> olur. <code>toplam</code> sınıfta tutulduğu için iki nesnede ortaktır ve her yeni nesnede bir artar. <code>no</code> ise nesnenin kendi niteliğidir; oluşturulduğu andaki değeri korur.</p>'),
('<p>Nesne <code>print</code> ile yazdırıldığında bellek adresi içeren bir metin çıkmaktadır. Bunun nedeni nedir, nasıl düzeltilir?</p>',
 '<p>Sınıfta <code>__str__</code> ya da <code>__repr__</code> tanımlı değildir, bu yüzden varsayılan metin kullanılır. Sınıfa dizgi döndüren bir <code>__repr__</code> metodu eklenmesi hem <code>print</code> hem de liste içindeki görünüm için yeterlidir. Metodun içinde <code>print</code> yazıp dizgi döndürmemek ise <code>TypeError</code> verir.</p>'),
('<p>Bir veri sınıfı <code>Urun(ad, fiyat)</code> alanlarını taşısın. Bir ürün listesi, sınıfa metot eklenmeden fiyata göre nasıl sıralanır?</p>',
 '[[py]]\nfrom dataclasses import dataclass\n\n@dataclass\nclass Urun:\n    ad: str\n    fiyat: float\n\ndef fiyat_al(urun):\n    return urun.fiyat\n\nurunler = [Urun("Çay", 15), Urun("Simit", 12.5), Urun("Tost", 60)]\nfor u in sorted(urunler, key=fiyat_al):\n    print(u)\n[[/py]]<p><code>key</code> parametresine verilen fonksiyon her ürün için çağrılır ve sıralama onun döndürdüğü değere göre yapılır.</p>'),
('<p>Bir <code>Araba</code> ve bir <code>Motor</code> sınıfı vardır. <code>class Araba(Motor)</code> yazmak uygun mudur?</p>',
 '<p>Uygun değildir. Araba bir motor türü değildir; arabanın bir motoru vardır. Motor nesnesi arabanın bir niteliği olur: <code>self.motor = Motor(...)</code>. Kalıtım, <code>class ElektrikliAraba(Araba)</code> örneğindeki gibi bir tür ilişkisi için kullanılır.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Classes”, <a href="https://docs.python.org/3/tutorial/classes.html">docs.python.org/3/tutorial/classes.html</a>.',
    'Python Software Foundation, <em>The Python Language Reference</em>, “Data model”, <a href="https://docs.python.org/3/reference/datamodel.html">docs.python.org/3/reference/datamodel.html</a>: özel metotlar.',
    'Python Software Foundation, <em>dataclasses — Data Classes</em>, <a href="https://docs.python.org/3/library/dataclasses.html">docs.python.org/3/library/dataclasses.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

S, N, M, O, K, V = KONULAR
SORULAR = [
dict(tur='mc', konu=S, ad='Sınıf ve Nesne', soru='<p class="dsq-q"><code>class Kart:</code> ile başlayan tanım okunduktan sonra, başka bir satır çalışmadan önce programda kaç <code>Kart</code> nesnesi vardır?</p>',
     sik=['Hiç yoktur', 'Bir tane vardır', 'Metot sayısı kadar vardır', 'Nitelik sayısı kadar vardır'], dogru=0,
     neden='Tanım yalnız tipi oluşturur. Nesne, <code>Kart(...)</code> çağrısıyla üretilir.'),
dict(tur='kod', konu=M, ad='Metot Çağrıları', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nclass Kutu:\n    def __init__(self, n=1):\n        self.n = n\n\n    def ekle(self, k):\n        self.n += k\n        return self.n\n\na = Kutu()\nb = Kutu(5)\na.ekle(3)\nprint(a.n, b.ekle(2), b.n)\n[[/py]]',
     cevap='<pre>4 7 7</pre><ul><li><code>a</code> varsayılan değerle, 1 ile başlar; 3 eklenince 4 olur.</li><li><code>b.ekle(2)</code> niteliği 7 yapar ve bu değeri döndürür.</li><li><code>a</code> ile <code>b</code> ayrı nesnelerdir.</li></ul>'),
dict(tur='iz', konu=S, ad='İki Ad, Bir Nesne', soru='<p class="dsq-q">Program sonunda <code>a.n</code> kaçtır? <code>b</code> ayrı bir nesne midir?</p>',
     kod='[[iz]]\nclass Kutu:  #: Sınıf tanımlanır.\n    def __init__(self, n):  #: Metot tanımlanır.\n        self.n = n  #: Nesnenin <code>n</code> niteliği kurulur.\n    def __repr__(self): return str(vars(self))  #: <code>vars(self)</code> nitelikleri sözlük olarak verir; nesne tabloda böyle görünür.\na = Kutu(1)  #: Bir nesne oluşturulur.\nb = a  #: Yeni nesne oluşmaz; <code>b</code> aynı nesneyi gösterir.\nb.n = 9  #: Değişiklik iki adla da görülür.\nprint(a.n)  #: <code>a</code> üzerinden 9 okunur.\n[[/iz]]'),
dict(tur='mc', konu=M, ad='self', soru='<p class="dsq-q"><code>kart.yukle(50)</code> çağrısında <code>self</code> parametresine hangi değer geçer?</p>',
     sik=['<code>50</code> sayısı', '<code>Kart</code> sınıfının kendi tanımı', '<code>kart</code> adının gösterdiği nesne', '<code>yukle</code> metodunun adı'], dogru=2,
     neden='Noktanın solundaki nesne ilk argüman olarak eklenir. 50 ise ikinci parametreye geçer.'),
dict(tur='mc', konu=M, ad='@property', soru='<p class="dsq-q"><code>Kart</code> sınıfındaki <code>bakiye</code> metodunun üstünde <code>@property</code> satırı vardır. <code>kart</code> nesnesinin bakiyesi nasıl okunur?</p>',
     sik=['<code>kart.bakiye()</code>', '<code>kart.bakiye</code>', '<code>Kart.bakiye</code>', '<code>bakiye(kart)</code>'], dogru=1,
     neden='<code>@property</code> ile tanımlanan metot nitelik gibi, parantezsiz okunur. Parantez yazılırsa Python okunan sayıyı çağırmaya çalışır ve <code>TypeError</code> verir.'),
dict(tur='klasik', konu=M, ad='Su Deposu Sınıfı', yan=True, soru='<p class="dsq-q">Belirli bir kapasitesi olan <code>Depo</code> sınıfı istenmektedir. <code>doldur(miktar)</code> metodu depoya su eklemeli, su kapasiteyi aşacaksa <code>ValueError</code> vermelidir. Sınıf nasıl yazılır?</p>',
     cevap='[[py]]\nclass Depo:\n    def __init__(self, kapasite):\n        self.kapasite = kapasite\n        self.su = 0\n    def doldur(self, miktar):\n        yeni = self.su + miktar\n        if yeni > self.kapasite:\n            raise ValueError("Taşar")\n        self.su = yeni\n\ndepo = Depo(50)\ndepo.doldur(30)\nprint(depo.su)\n[[/py]]<p>Yeni depo boş olduğu için <code>su</code> parametre olarak alınmaz, 0 ile başlatılır. Denetim, <code>su</code> değişmeden önce yapılır; hata oluşursa depodaki su değişmez.</p>'),
dict(tur='kod', konu=M, ad='Metotta Bulunamayan Ad', yan=True, soru='<p class="dsq-q">Program neden hata verir? Hangi satır, nasıl değiştirilmelidir?</p>[[py hata]]\nclass Kart:\n    def __init__(self, bakiye):\n        self.bakiye = bakiye\n    def yeter_mi(self, ucret):\n        return bakiye >= ucret\n\nprint(Kart(50).yeter_mi(20))\n[[/py]]',
     cevap='<p><code>bakiye</code>, <code>__init__</code> metodunun parametresidir ve o metot bitince ortadan kalkar. <code>yeter_mi</code> içinde bu adda bir değişken yoktur.</p><p>Nesnede kalan değer niteliktir, ona <code>self</code> ile ulaşılır:</p><pre>return self.bakiye >= ucret</pre><p>Bu düzeltmeyle çıktı <code>True</code> olur.</p>'),
dict(tur='kod', konu=N, ad='Sınıf Niteliği', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nclass Kart:\n    UCRET = 20\n\na = Kart()\nb = Kart()\na.UCRET = 5\nKart.UCRET = 30\nprint(a.UCRET, b.UCRET)\n[[/py]]',
     cevap='<pre>5 30</pre><p><code>a.UCRET = 5</code> yalnız <code>a</code> nesnesine bir nitelik ekler. Okuma sırasında nesnedeki değer önce bulunur.</p><p><code>b</code> nesnesinde böyle bir nitelik yoktur, bu yüzden sınıftaki güncel değer okunur.</p>'),
dict(tur='klasik', konu=N, ad='Paylaşılan Liste', yan=True, soru='<p class="dsq-q">Zeynep\'in listesine eklenen ders Deniz\'in listesinde de görünmektedir. Nedeni nedir, nasıl düzeltilir?</p>[[py]]\nclass Ogrenci:\n    dersler = []\n\n    def __init__(self, ad):\n        self.ad = ad\n\nz = Ogrenci("Zeynep")\nd = Ogrenci("Deniz")\nz.dersler.append("Fizik")\nprint(d.ad, d.dersler)\n[[/py]]',
     cevap='<p><code>dersler</code> sınıf niteliğidir; bütün öğrenciler için tek bir liste vardır. <code>append</code> bu listeyi değiştirir.</p><p>Liste her nesne için ayrı kurulmalıdır:</p><pre>def __init__(self, ad):\n    self.ad = ad\n    self.dersler = []</pre>'),
dict(tur='mc', konu=O, ad='Özel Metot', soru='<p class="dsq-q">Yalnız <code>__repr__</code> tanımlanmış bir sınıfın nesnesi <code>print</code> ile yazdırılırsa ne olur?</p>',
     sik=['<code>TypeError</code> oluşur', 'Boş bir satır yazılır', 'Nesnenin bellek adresi yazılır', '<code>__repr__</code> metninin kendisi yazılır'], dogru=3,
     neden='<code>__str__</code> yazılmamışsa <code>str</code> ve <code>print</code>, <code>__repr__</code> metodunun döndürdüğü metni kullanır.'),
dict(tur='klasik', konu=O, ad='Süreleri Toplamak', soru='<p class="dsq-q">Dakika ve saniye tutan <code>Sure</code> sınıfında iki süre <code>+</code> ile toplanabilsin. Hangi özel metot gerekir ve ne döndürmelidir?</p>',
     cevap='[[py]]\nclass Sure:\n    def __init__(self, dk, sn):\n        self.dk, self.sn = dk + sn // 60, sn % 60\n    def __add__(self, diger):\n        return Sure(self.dk + diger.dk, self.sn + diger.sn)\n    def __str__(self):\n        return f"{self.dk}:{self.sn:02d}"\n\nprint(Sure(3, 45) + Sure(2, 30))\n[[/py]]<p><code>__add__</code> gerekir. İki süreyi değiştirmez, yeni bir <code>Sure</code> döndürür.</p>'),
dict(tur='kod', konu=K, ad='Hangi Metot Çalışır?', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nclass Hayvan:\n    def ses(self):\n        return "..."\n    def tanit(self):\n        return "Ses: " + self.ses()\n\nclass Kedi(Hayvan):\n    def ses(self):\n        return "miyav"\n\nprint(Hayvan().tanit())\nprint(Kedi().tanit())\n[[/py]]',
     cevap='<pre>Ses: ...\nSes: miyav</pre><p><code>tanit</code> yalnız üst sınıfta yazılıdır ve <code>Kedi</code> onu kalıtımla alır. İçindeki <code>self.ses()</code> çağrısında <code>self</code> bir <code>Kedi</code> nesnesi olduğundan önce alt sınıfa bakılır.</p>'),
dict(tur='kod', konu=K, ad='Eksik super Çağrısı', yan=True, soru='<p class="dsq-q">Program neden hata verir? Hangi satır eklenmelidir?</p>[[py hata]]\nclass Kart:\n    def __init__(self):\n        self.bakiye = 0\n\nclass Ogrenci(Kart):\n    def __init__(self, okul):\n        self.okul = okul\n\nprint(Ogrenci("GRÜ").bakiye)\n[[/py]]',
     cevap='<p>Alt sınıfın <code>__init__</code> metodu üst sınıftakinin yerine geçmiştir. <code>bakiye</code> niteliği hiç kurulmaz.</p><p>Metodun ilk satırına şu çağrı eklenmelidir:</p><pre>super().__init__()</pre>'),
dict(tur='mc', konu=V, ad='@dataclass', soru='<p class="dsq-q"><code>@dataclass</code>, ek bir seçenek verilmediğinde aşağıdakilerden hangisini <strong>üretmez</strong>?</p>',
     sik=['Nesneyi kuran <code>__init__</code>', 'Sıralama için <code>__lt__</code>', 'Yazdırma için <code>__repr__</code>', 'Eşitlik için <code>__eq__</code>'], dogru=1,
     neden='Sıralama metotları yalnız <code>@dataclass(order=True)</code> yazıldığında üretilir.'),
dict(tur='kod', konu=V, ad='Eşit mi, Aynı mı?', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nfrom dataclasses import dataclass\n\n@dataclass\nclass Nokta:\n    x: int\n    y: int = 0\n\na = Nokta(3)\nb = Nokta(3, 0)\nc = a\nprint(a == b, a is b)\nc.y = 5\nprint(a)\nprint(a == b)\n[[/py]]',
     cevap='<pre>True False\nNokta(x=3, y=5)\nFalse</pre><ul><li>Veri sınıfında <code>==</code> alanları karşılaştırır. <code>a</code> ile <code>b</code> eşit, ama ayrı nesnelerdir.</li><li><code>c</code> ile <code>a</code> aynı nesnenin iki adıdır; <code>c.y</code> değişince <code>a</code> da değişmiş görünür.</li></ul>'),
]
