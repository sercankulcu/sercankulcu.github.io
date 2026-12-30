OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 10 sunumu: import, kendi modülünü yazma, math, random, datetime, json ve pathlib, pip ve sanal ortamlar.',
    'not': 'Python ile Programlama dersi Bölüm 10 ders notu: import, kendi modülünü yazma, math, random, datetime, json, pathlib, pip ve sanal ortam.',
    'soru': 'Python ile Programlama dersi Bölüm 10 çalışma soruları: import, __name__, math, random, datetime, json, pathlib ve pip üzerine cevaplı sorular.',
}
KONULAR = ['Modül ve import', 'Kendi modülünü yazma', 'math ve random', 'datetime', 'json', 'pathlib ve ötekiler', 'Paketler ve pip']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>import</strong><p>Bir modülü içe aktarma yollarını ayırt etmek ve uygun olanı seçmek.</p></div>
  <div class="ds-deck__card"><strong>Kendi modülü</strong><p>Fonksiyonları ayrı bir dosyaya koymak ve başka programlardan kullanmak.</p></div>
  <div class="ds-deck__card"><strong>Standart kütüphane</strong><p><code>math</code>, <code>random</code>, <code>datetime</code>, <code>json</code> ve <code>pathlib</code> modüllerini kullanmak.</p></div>
  <div class="ds-deck__card"><strong>Paketler</strong><p>Sanal ortam oluşturmak ve <code>pip</code> ile paket kurmak.</p></div>
</div>'''),
('Modül ve import', 'Modül Nedir?', '', '''
<ul>
  <li><strong>Modül</strong>, içinde fonksiyon ve değişken tanımları bulunan bir Python dosyasıdır.</li>
  <li><code>import</code> modülü çalıştırır ve tanımlarını kullanıma açar.</li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Kaynak</th><th>Nasıl elde edilir?</th><th>Örnek</th></tr></thead>
  <tbody>
    <tr><td><strong>Standart kütüphane</strong></td><td>Python ile birlikte gelir</td><td><code>math</code>, <code>json</code>, <code>csv</code></td></tr>
    <tr><td><strong>Kendi modülü</strong></td><td>Aynı klasöre <code>.py</code> dosyası yazılır</td><td><code>geometri.py</code></td></tr>
    <tr><td><strong>Dış paket</strong></td><td><code>pip</code> ile kurulur</td><td><code>numpy</code>, <code>pandas</code></td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Büyük bir program birkaç modüle bölünür. Her modül bir konuyla ilgilenir, ayrı ayrı denenebilir ve başka programlarda da kullanılabilir.</div>'''),
('Modül ve import', 'İçe Aktarma Yolları', '', '''
[[py]]
import math
import datetime as dt
from random import seed, randint

print(math.sqrt(144), math.pi)
print(dt.date(2026, 12, 29))
seed(3)
print(randint(1, 6))
[[/py]]
<ul style="margin-top:12px">
  <li><code>import math</code>: adlar <code>math.</code> önekiyle kullanılır, nereden geldikleri bellidir.</li>
  <li><code>import ... as</code>: uzun modül adına kısa bir ad verir.</li>
  <li><code>from ... import</code>: yalnız seçilen adları alır, önek gerekmez. Buradaki iki ad <code>random</code> modülü slaytında açıklanır.</li>
  <li><code>from math import *</code> bütün adları getirir. Var olan adların üzerine yazabileceği için kullanılmaz.</li>
</ul>'''),
('Kendi modülünü yazma', 'İki Dosyalı Program', '', '''
<div class="py-cols">
<div><h3>geometri.py</h3>
<pre class="is-tight">"""Alan ve çevre hesapları."""
PI = 3.14159

def daire_alani(r):
    """Dairenin alanını verir."""
    return PI * r ** 2

def kare_cevresi(a):
    return 4 * a</pre></div>
<div><h3>program.py</h3>
<pre class="is-tight">import geometri

alan = geometri.daire_alani(2)
print(f"{alan:.2f}")
print(geometri.kare_cevresi(5))
print(geometri.PI)</pre>
<pre class="is-tight py-out" aria-label="Çıktı">12.57
20
3.14159</pre></div>
</div>
<ul style="margin-top:14px">
  <li>Modülün adı, dosya adının <code>.py</code> uzantısı olmadan yazılmış hâlidir.</li>
  <li>İki dosya aynı klasördeyse ek bir ayar gerekmez.</li>
  <li>Modül, bir programda kaç kez içe aktarılırsa aktarılsın bir kez çalışır.</li>
  <li>Dosyanın başındaki dizgi modülün belge dizgisidir; <code>help(geometri)</code> ile görülür.</li>
</ul>'''),
('Kendi modülünü yazma', '__name__ Değişkeni', '', '''
<pre class="is-tight">def topla(a, b):
    return a + b

if __name__ == "__main__":
    print("Deneme:", topla(2, 3))</pre>
<table class="ds-deck__table" style="margin-top:14px">
  <thead><tr><th>Dosya nasıl çalıştı?</th><th><code>__name__</code> değeri</th><th>if bloğu</th></tr></thead>
  <tbody>
    <tr><td><code>python hesap.py</code></td><td><code>"__main__"</code></td><td>Çalışır</td></tr>
    <tr><td><code>import hesap</code></td><td><code>"hesap"</code></td><td>Atlanır</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Python her modülde <code>__name__</code> değişkenini kendisi oluşturur.</li>
  <li>Bu koşul sayesinde aynı dosya hem program olarak çalıştırılır hem de modül olarak kullanılır.</li>
  <li>Koşul olmasaydı dosya içe aktarıldığında deneme satırı da çalışırdı.</li>
</ul>'''),
('math ve random', 'math Modülü', '', '''
[[py]]
import math
print(math.sqrt(2), math.hypot(3, 4))
print(math.floor(-2.5), math.ceil(-2.5), int(-2.5))
print(math.factorial(5), math.gcd(12, 18))
print(round(math.sin(math.radians(30)), 4))
print(math.isclose(0.1 + 0.2, 0.3))
[[/py]]
<ul style="margin-top:12px">
  <li><code>floor</code> aşağıya, <code>ceil</code> yukarıya yuvarlar; <code>int</code> ondalık kısmı atar.</li>
  <li>Açılar <strong>radyan</strong> cinsindendir; <code>radians</code> dereceyi radyana çevirir.</li>
  <li><code>isclose</code>, ondalıklı sayıları küçük bir hata payıyla karşılaştırır.</li>
  <li><code>hypot(3, 4)</code> dik kenarları 3 ve 4 olan üçgenin hipotenüsü, <code>factorial(5)</code> 5!, <code>gcd</code> en büyük ortak bölendir.</li>
</ul>'''),
('math ve random', 'random Modülü', '', '''
[[py]]
import random
random.seed(7)
print(random.randint(1, 6), random.random())
adlar = ["Zeynep", "Deniz", "Mert", "Elif"]
print(random.choice(adlar))
print(random.sample(adlar, 2))
random.shuffle(adlar)
print(adlar)
[[/py]]
<ul style="margin-top:12px">
  <li><code>randint(1, 6)</code> iki ucu da içerir. <code>random()</code> 0 ile 1 arasında bir sayı verir, 1 çıkmaz.</li>
  <li><code>choice</code> bir öğe, <code>sample</code> yinelemesiz birkaç öğe seçer; <code>shuffle</code> listeyi yerinde karıştırır.</li>
  <li><code>seed</code> başlangıç değerini belirler; aynı değerle hep aynı sayılar üretilir.</li>
</ul>'''),
('datetime', 'Tarihlerle Çalışma', '', '''
[[py]]
from datetime import date, timedelta
bugun = date(2026, 12, 29)
sinav = date(2027, 1, 11)
print((sinav - bugun).days, "gün kaldı")
print(bugun + timedelta(days=100))
print(f"{sinav:%d.%m.%Y}", sinav.weekday())
print(date.fromisoformat("2027-01-11") == sinav)
[[/py]]
<ul style="margin-top:12px">
  <li><code>date</code> yıl, ay ve günden; <code>datetime</code> bunlara ek olarak saatten oluşur.</li>
  <li>İki tarihin farkı bir <code>timedelta</code> (süre) nesnesidir. Tarihe <code>timedelta</code> eklenebilir.</li>
  <li><code>%d</code> gün, <code>%m</code> ay, <code>%Y</code> yıldır. <code>fromisoformat</code> yıl-ay-gün biçimindeki metni tarihe çevirir.</li>
  <li><code>weekday()</code> pazartesi için 0, pazar için 6 verir.</li>
  <li><code>date.today()</code> bugünün tarihini verir; örnekte sabit tarih kullanılmıştır.</li>
</ul>'''),
('datetime', 'Yılın İlk Pazartesisi', 'Adım adım', '''
[[iz]]
from datetime import date, timedelta
gun = date(2027, 1, 1)  #: 1 Ocak 2027 bir cumadır, <code>weekday()</code> 4 verir.
while gun.weekday() != 0:  #: Pazartesi olana kadar sürer.
    gun += timedelta(days=1)  #: Bir sonraki güne geçilir.
print(gun)  #: İlk pazartesi bulundu.
[[/iz]]'''),
('json', 'JSON Biçimi', '', '''
[[py]]
import json
kisi = {"ad": "Çağla", "yas": 20, "notlar": (80, 95), "tel": None}
metin = json.dumps(kisi, ensure_ascii=False)
print(metin)
geri = json.loads(metin)
print(geri["notlar"], geri["tel"])
[[/py]]
<ul style="margin-top:12px">
  <li><strong>JSON</strong>, iç içe verileri metin olarak saklamak ve programlar arasında aktarmak için kullanılan bir biçimdir.</li>
  <li><code>dumps</code> Python verisini metne, <code>loads</code> metni Python verisine çevirir.</li>
  <li><code>None</code> yerine <code>null</code>, <code>True</code> yerine <code>true</code> yazılır. Demet liste olarak geri gelir.</li>
  <li><code>ensure_ascii=False</code> yazılmazsa Türkçe harfler <code>\\u00c7</code> gibi kodlarla gösterilir.</li>
</ul>'''),
('json', 'JSON Dosyası', '', '''
[[py]]
import json
ayarlar = {"tema": "koyu", "ses": 40, "diller": ["tr", "en"]}
with open("ayar.json", "w", encoding="utf-8") as dosya:
    json.dump(ayarlar, dosya, ensure_ascii=False, indent=2)

with open("ayar.json", encoding="utf-8") as dosya:
    okunan = json.load(dosya)
okunan["ses"] += 10
print(okunan)
[[/py]]
<ul style="margin-top:12px">
  <li>Adı <code>s</code> ile biten <code>dumps</code> ve <code>loads</code> dizgiyle, <code>dump</code> ve <code>load</code> dosyayla çalışır.</li>
  <li><code>indent=2</code> dosyayı girintili yazar, böylece dosya gözle de okunur.</li>
  <li>CSV düz tablolar, JSON iç içe veriler için uygundur. JSON sayı ile metni ayırt eder.</li>
</ul>'''),
('pathlib ve ötekiler', 'pathlib ile Dosya ve Klasörler', '', '''
[[py]]
from pathlib import Path

klasor = Path("odevler")
klasor.mkdir(exist_ok=True)
for ad in ["hafta2.txt", "hafta1.txt", "puanlar.csv"]:
    (klasor / ad).write_text("Taslak", encoding="utf-8")

for yol in sorted(klasor.glob("*.txt")):
    print(yol.name, yol.stem, yol.suffix)
print((klasor / "hafta3.txt").exists())
[[/py]]
<ul style="margin-top:12px">
  <li><code>Path</code> bir dosya ya da klasör yolunu tutar; yolun parçaları <code>/</code> ile birleştirilir.</li>
  <li><code>name</code> dosya adı, <code>stem</code> uzantısız ad, <code>suffix</code> uzantıdır.</li>
  <li><code>glob("*.txt")</code> adı kalıba uyan dosyaları bulur.</li>
  <li><code>write_text</code> ve <code>read_text</code> dosyayı açar, yazar ya da okur ve kapatır.</li>
</ul>'''),
('pathlib ve ötekiler', 'Standart Kütüphaneden Başka Modüller', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Modül</th><th>Kullanım alanı</th><th>Örnek</th></tr></thead>
  <tbody>
    <tr><td><code>collections</code></td><td>Sayma ve ek veri yapıları</td><td><code>Counter("yayla")</code></td></tr>
    <tr><td><code>statistics</code></td><td>Ortalama, ortanca, sapma</td><td><code>median([3, 9, 4])</code></td></tr>
    <tr><td><code>secrets</code></td><td>Parola ve güvenlik kodu üretme</td><td><code>token_hex(8)</code></td></tr>
    <tr><td><code>time</code></td><td>Süre ölçme, bekleme</td><td><code>perf_counter()</code></td></tr>
    <tr><td><code>re</code></td><td>Metinde kalıp arama (örnekte sayılar)</td><td><code>findall("[0-9]+", metin)</code></td></tr>
    <tr><td><code>sqlite3</code></td><td>Dosyada tutulan veritabanı</td><td><code>connect("okul.db")</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Bütün modüllerin listesi docs.python.org/3/library sayfasındadır.</li>
  <li><code>dir(modul)</code> modüldeki adları listeler, <code>help(modul.ad)</code> açıklamasını gösterir.</li>
</ul>'''),
('Paketler ve pip', 'pip ile Paket Kurma', '', '''
<ul>
  <li>Standart kütüphanede bulunmayan paketler <strong>PyPI</strong> (pypi.org) üzerinden dağıtılır.</li>
  <li><strong>pip</strong>, paketi ve gerektirdiği öteki paketleri indirip kurar. Komutlar Python içinde değil, komut satırında yazılır:</li>
</ul>
<pre class="is-tight">python -m pip install pandas
python -m pip list
python -m pip install --upgrade pandas
python -m pip uninstall pandas</pre>
<ul style="margin-top:14px">
  <li><code>python -m pip</code> yazımı, paketin o anda kullanılan Python'a kurulmasını sağlar.</li>
  <li>Kurma adı ile içe aktarma adı farklı olabilir: <code>scikit-learn</code> kurulur, <code>sklearn</code> içe aktarılır.</li>
</ul>
<div class="ds-deck__callout">PyPI'ye herkes paket yükleyebilir. Paket adı kurulmadan önce belgelerden denetlenir; bir harfi farklı, zararlı paketlerle karşılaşılabilir.</div>'''),
('Paketler ve pip', 'Sanal Ortam', '', '''
<ul>
  <li><strong>Sanal ortam</strong>, paketleri bir projeye özel klasörde tutar. İki proje aynı paketin farklı sürümlerini kullanabilir.</li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>İşlem</th><th>Komut</th></tr></thead>
  <tbody>
    <tr><td>Oluşturma</td><td><code>python -m venv .venv</code></td></tr>
    <tr><td>Etkinleştirme (Windows, PowerShell)</td><td><code>.venv\\Scripts\\Activate.ps1</code></td></tr>
    <tr><td>Etkinleştirme (macOS, Linux)</td><td><code>source .venv/bin/activate</code></td></tr>
    <tr><td>Paket listesini kaydetme</td><td><code>python -m pip freeze &gt; requirements.txt</code></td></tr>
    <tr><td>Listedeki paketleri kurma</td><td><code>python -m pip install -r requirements.txt</code></td></tr>
    <tr><td>Ortamdan çıkma</td><td><code>deactivate</code></td></tr>
  </tbody>
</table>
<p style="margin-top:14px">Etkin ortamın adı komut satırının başında <code>(.venv)</code> olarak görünür. <code>.venv</code> klasörü başkalarına gönderilmez; <code>requirements.txt</code> ile yeniden kurulabilir.</p>'''),
('Paketler ve pip', 'Bölümün Uygulaması: Sınav Takvimi', '', '''
[[py]]
import json
from datetime import date
metin = '{"Fizik": "2027-01-14", "Python": "2027-01-11"}'
sinavlar = json.loads(metin)
bugun = date(2026, 12, 29)
for ders in sorted(sinavlar, key=sinavlar.get):
    gun = date.fromisoformat(sinavlar[ders])
    kalan = (gun - bugun).days
    print(f"{ders:<8}{gun:%d.%m.%Y}  {kalan} gün")
[[/py]]
<p style="margin-top:12px">JSON biçiminde tarih tipi yoktur, tarihler <code>yıl-ay-gün</code> biçiminde metin olarak saklanır. Bu biçimde metin sıralaması ile tarih sıralaması aynıdır.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Modül bir Python dosyasıdır; <code>import</code> onu bir kez çalıştırır ve adlarını kullanıma açar.</li>
  <li><code>if __name__ == "__main__":</code> bloğu yalnız dosya doğrudan çalıştırıldığında yürütülür.</li>
  <li><code>math</code> hesap, <code>random</code> rastgele seçim, <code>datetime</code> tarih işlemleri içindir.</li>
  <li><code>json</code> iç içe veriyi metne ve dosyaya çevirir, geri okur.</li>
  <li><code>pathlib</code> yolları birleştirir ve klasördeki dosyaları bulur.</li>
  <li><code>pip</code> dış paketleri kurar, sanal ortam bunları projeye özel tutar.</li>
  <li>Program dosyasına <code>random.py</code> gibi hazır bir modülün adı verilmez; Python hazır modül yerine bu dosyayı içe aktarır.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Modules” ve “Virtual Environments and Packages”, docs.python.org/3/tutorial.</li>
  <li>Python Software Foundation, <em>The Python Standard Library</em>, docs.python.org/3/library.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Bir programda gereken işlerin çoğu daha önce yazılmıştır. Karekök, rastgele sayı, tarih farkı ya da dosya biçimleri için hazır modüller Python ile birlikte gelir. Bu bölümde modüllerin nasıl içe aktarıldığı, büyüyen bir programın kendi modüllerine nasıl bölündüğü ve sık kullanılan beş hazır modül anlatılır. Son kısımda Python ile gelmeyen paketlerin <code>pip</code> ve sanal ortam ile kurulması ele alınır.'
CIKTILAR = [
    ('import', 'Bir modülü içe aktarma yollarını ayırt etmek ve uygun olanı seçmek.'),
    ('Kendi modülü', 'Fonksiyonları ayrı bir dosyaya koymak; <code>__name__</code> koşulunun ne işe yaradığını açıklamak.'),
    ('Standart kütüphane', '<code>math</code>, <code>random</code>, <code>datetime</code>, <code>json</code> ve <code>pathlib</code> modülleriyle küçük programlar yazmak.'),
    ('Paketler', 'Sanal ortam oluşturmak, <code>pip</code> ile paket kurmak ve paket listesini paylaşmak.'),
]
NOT = [
('Modül ve import', '''
<h3>Modül nedir?</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 10.1</span>
<p><strong>Modül</strong>, fonksiyon, değişken ve sınıf (Bölüm 11) tanımları içeren, başka programlardan kullanılabilen bir Python dosyasıdır. Birden çok modülü bir klasör altında toplayan yapıya <strong>paket</strong> denir. <code>pip</code> ile kurulan yazılımlara da paket adı verilir.</p></div>
<p>Modüller üç kaynaktan gelir. <strong>Standart kütüphane</strong> Python ile birlikte kurulur ve iki yüze yakın modül içerir. Dış paketler ayrıca kurulur. Bunların dışında, yazılan her <code>.py</code> dosyası da bir modüldür.</p>
<p>Bir modülün içindekiler doğrudan kullanılamaz; önce <code>import</code> ile içe aktarılması gerekir. Python böylece her programda yalnız gerekli olan modülleri belleğe alır.</p>
<h3>İçe aktarma yolları</h3>
[[py]]
import math
import datetime as dt
from random import seed, randint

print(math.sqrt(144), math.pi)
print(dt.date(2026, 12, 29))
seed(3)
print(randint(1, 6))
[[/py]]
<p>Birinci yazımda modülün adı önek olarak kullanılır. <code>math.sqrt</code> yazan bir satırda fonksiyonun nereden geldiği açıktır. <code>sqrt</code> karekök alan bir fonksiyondur; <code>math.pi</code> ise π sayısını tutan bir değer olduğu için parantezsiz yazılır. İkinci yazım modüle kısa bir ad verir; Bölüm 13 ve 14'te kullanılacak <code>numpy</code> için <code>np</code>, <code>pandas</code> için <code>pd</code> gibi yerleşmiş kısaltmalar vardır. Üçüncü yazım yalnız seçilen adları alır ve önek gerektirmez. Örnekteki <code>seed</code> ve <code>randint</code>, <code>random</code> modülüyle birlikte aşağıda açıklanır.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 10.1: İçe aktarma yolları.</caption>
<thead><tr><th scope="col">Yazım</th><th scope="col">Kullanım</th><th scope="col">Uygun olduğu durum</th></tr></thead><tbody>
<tr><th scope="row"><code>import math</code></th><td><code>math.sqrt(9)</code></td><td>Çoğu durum</td></tr>
<tr><th scope="row"><code>import numpy as np</code></th><td><code>np.array([1, 2])</code></td><td>Sık yazılan uzun modül adları</td></tr>
<tr><th scope="row"><code>from math import sqrt</code></th><td><code>sqrt(9)</code></td><td>Modülden bir iki ad çok kullanılıyorsa</td></tr>
<tr><th scope="row"><code>from math import *</code></th><td><code>sqrt(9)</code></td><td>Program dosyalarında kullanılmaz</td></tr>
</tbody></table></div>
<p>Yıldızlı yazım modüldeki bütün adları getirir ve aynı adlı değişkenlerin üzerine yazabilir. Aşağıda <code>e</code> değişkeninin değeri fark edilmeden değişir, çünkü <code>math</code> modülünde de <code>e</code> adlı bir sabit vardır:</p>
[[py]]
e = 5
from math import *
print(e)
[[/py]]
<p><code>import</code> satırları dosyanın başına yazılır. Böylece programın hangi modüllere bağlı olduğu ilk bakışta görülür. Bir modüldeki adlar <code>dir(math)</code> ile listelenir, bir fonksiyonun açıklaması <code>help(math.gcd)</code> ile okunur.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Program dosyasına <code>random.py</code> adını vermek. <code>import random</code> satırı çalıştığında Python önce programın bulunduğu klasöre bakar ve hazır modül yerine bu dosyayı bulur. Sonuç çoğunlukla <code>module 'random' has no attribute 'randint'</code> gibi bir iletidir. Yeni Python sürümleri iletiye dosya adıyla ilgili bir uyarı da ekler. Dosyanın adını değiştirmek sorunu giderir.</p></div>
'''),
('Kendi modülünü yazma', '''
<h3>İki dosyaya bölme</h3>
<p>Bir program uzadıkça aranan fonksiyonu bulmak zorlaşır. Birbiriyle ilgili fonksiyonlar ayrı bir dosyaya taşındığında hem ana program kısalır hem de bu fonksiyonlar başka programlarda kullanılabilir. Alan ve çevre hesapları <code>geometri.py</code> adlı bir dosyada toplanabilir:</p>
<pre class="nt-code"><code>"""Alan ve çevre hesapları."""
PI = 3.14159

def daire_alani(r):
    """Yarıçapı r olan dairenin alanını verir."""
    return PI * r ** 2

def kare_cevresi(a):
    """Kenarı a olan karenin çevresini verir."""
    return 4 * a</code></pre>
<p>Aynı klasördeki ikinci dosya bu modülü adıyla içe aktarır; <code>.py</code> uzantısı yazılmaz. Aşağıdaki kutu tek başına çalışabilsin diye modül dosyasını önce kendisi oluşturur. Gerçek bir projede dosya bir kez düzenleyicide yazılır ve ilk satırlara gerek kalmaz.</p>
[[py]]
with open("geometri.py", "w", encoding="utf-8") as dosya:
    dosya.write("""
PI = 3.14159
def daire_alani(r):
    return PI * r ** 2
def kare_cevresi(a):
    return 4 * a
""")

import geometri
print(f"{geometri.daire_alani(2):.2f}")
print(geometri.kare_cevresi(5))
print(geometri.PI)
[[/py]]
<p>Modüldeki adlar programdakilerle karışmaz. Programda <code>PI</code> adlı başka bir değişken tanımlansa bile <code>geometri.PI</code> değişmez, çünkü her modülün adları ayrı bir yerde tutulur. Bu yere modülün <strong>ad alanı</strong> (<span lang="en">namespace</span>) denir.</p>
<h3>Modül içe aktarılınca ne olur?</h3>
<p><code>import</code> satırında Python modülü arar, dosyayı baştan sona çalıştırır ve oluşan adları modül nesnesinde toplar. Fonksiyon tanımları çalıştırıldığında fonksiyonlar oluşur, ama gövdeleri çağrılmadıkça yürütülmez. Aynı program içinde modül ikinci kez içe aktarılırsa dosya yeniden çalıştırılmaz, bellekteki modül kullanılır.</p>
<p>Arama, <code>sys</code> modülündeki <code>sys.path</code> listesinde yazan klasörlerde sırayla yapılır. Listenin başında çalıştırılan programın klasörü bulunur, ardından standart kütüphane ve kurulan paketlerin klasörleri gelir. Hiçbirinde bulunamayan modül <code>ModuleNotFoundError</code> verir:</p>
[[py hata]]
import geometrii
[[/py]]
<p>İçe aktarılan modüllerin bayt kodu <code>__pycache__</code> adlı bir klasörde saklanır ve sonraki çalışmada başlangıcı hızlandırır. Bu klasör silinirse yeniden oluşur.</p>
<h3>__name__ koşulu</h3>
<p>Bir modülün sonunda, fonksiyonları deneyen birkaç satır bulunması yararlıdır. Bu satırların yalnız dosya doğrudan çalıştırıldığında yürütülmesi istenir. Python bunun için her modülde <code>__name__</code> değişkenini oluşturur. Değeri, doğrudan çalıştırılan dosyada <code>"__main__"</code>, içe aktarılan dosyada modülün adıdır.</p>
[[py]]
with open("sicaklik.py", "w", encoding="utf-8") as dosya:
    dosya.write("""
def fahrenhayt(c):
    return c * 9 / 5 + 32

if __name__ == "__main__":
    print("Deneme:", fahrenhayt(100))
""")

import sicaklik
print("Programın adı:", __name__)
print("Modülün adı:", sicaklik.__name__)
print(sicaklik.fahrenhayt(20))
[[/py]]
<p>Çıktıda <code>Deneme</code> satırı yoktur, çünkü modül içe aktarılmıştır ve koşul sağlanmamıştır. Komut satırında <code>python sicaklik.py</code> yazılsaydı deneme satırı çalışırdı.</p>
'''),
('math ve random', '''
<h3>math</h3>
<p><code>math</code> modülü tam ve ondalıklı sayılar için matematik fonksiyonlarını içerir. Aşağıda <code>sqrt</code> karekökü, <code>hypot</code> dik kenarları verilen üçgenin hipotenüsünü, <code>factorial</code> faktöriyeli, <code>gcd</code> iki sayının en büyük ortak bölenini hesaplar:</p>
[[py]]
import math
print(math.sqrt(2), math.hypot(3, 4))
print(math.floor(-2.5), math.ceil(-2.5), int(-2.5))
print(math.factorial(5), math.gcd(12, 18))
print(round(math.sin(math.radians(30)), 4))
print(math.isclose(0.1 + 0.2, 0.3))
[[/py]]
<p><code>floor</code> sayıdan büyük olmayan en büyük tam sayıyı, <code>ceil</code> sayıdan küçük olmayan en küçük tam sayıyı verir. Negatif sayılarda <code>floor</code> ile <code>int</code> bu nedenle farklı sonuç üretir. Trigonometri fonksiyonları açıyı radyan olarak bekler (180 derece π radyandır), bu yüzden derece önce <code>radians</code> ile çevrilir. <code>isclose</code>, Bölüm 2'de anlatılan küçük yuvarlama farklarını göz ardı ederek karşılaştırma yapar.</p>
<h3>random</h3>
<p>Oyunlar, benzetimler ve örnekleme için rastgele sayılar gerekir. <code>random</code> modülündeki sayılar bir formülle üretilir, bu nedenle bunlara <strong>sözde rastgele</strong> sayılar denir. Üretimin başladığı değere <strong>tohum</strong> (<span lang="en">seed</span>) adı verilir.</p>
[[py]]
import random
random.seed(7)
print(random.randint(1, 6), random.random())
adlar = ["Zeynep", "Deniz", "Mert", "Elif"]
print(random.choice(adlar))
print(random.sample(adlar, 2))
random.shuffle(adlar)
print(adlar)
[[/py]]
<p><code>randint(1, 6)</code> iki ucu da içerir; <code>range</code>'den farklı olarak 6 da çıkabilir. <code>random()</code> 0 ile 1 arasında ondalıklı bir sayı verir. <code>choice</code> tek öğe, <code>sample</code> birbirinden farklı konumlardan istenen sayıda öğe seçer. <code>shuffle</code> listeyi yerinde karıştırır ve <code>None</code> döndürür.</p>
<p>Tohum verilmezse program her çalıştığında farklı sayılar gelir. Sabit bir tohum, bir hatayı yinelemek ya da sonuçları karşılaştırmak istendiğinde yararlıdır:</p>
[[py]]
import random
for deneme in range(2):
    random.seed(42)
    print([random.randint(1, 100) for i in range(5)])
[[/py]]
<p>Parola ve güvenlik kodu üretiminde <code>random</code> kullanılmaz, çünkü ürettiği sayılar tahmin edilebilir. Bu amaç için <code>secrets</code> modülü vardır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p><code>adlar = random.shuffle(adlar)</code> yazmak. <code>shuffle</code> listeyi yerinde değiştirip <code>None</code> döndürdüğü için liste kaybolur. Asıl listenin korunması isteniyorsa <code>random.sample(adlar, len(adlar))</code> karıştırılmış yeni bir liste verir.</p></div>
'''),
('datetime ile tarihler', '''
<p>Tarih hesabı elle yapıldığında ayların farklı uzunlukları ve artık yıllar nedeniyle hataya açıktır. <code>datetime</code> modülü bu kuralları bilir. Modüldeki üç tip sık kullanılır: <code>date</code> yalnız tarihi, <code>datetime</code> tarih ve saati, <code>timedelta</code> ise bir süreyi tutar. Modül ile içindeki <code>datetime</code> tipi aynı adı taşır; <code>from datetime import datetime</code> satırı modülden bu tipi alır.</p>
[[py]]
from datetime import date, timedelta
bugun = date(2026, 12, 29)
sinav = date(2027, 1, 11)
fark = sinav - bugun
print(fark.days, "gün kaldı")
print(bugun + timedelta(days=100))
print(sinav > bugun, sinav.year, sinav.month)
[[/py]]
<p>İki tarihin farkı bir <code>timedelta</code> nesnesidir ve gün sayısı <code>fark.days</code> ile okunur; sonuna parantez yazılmaz. Tarihler karşılaştırma işleçleriyle de karşılaştırılır; sonraki tarih daha büyük sayılır. Bugünün tarihi <code>date.today()</code>, şu anki tarih ve saat <code>datetime.now()</code> ile alınır. Bu bölümdeki örneklerde çıktılar değişmesin diye sabit tarihler kullanılmıştır.</p>
<h3>Metin ve tarih dönüşümü</h3>
<p>Tarih, f-dizgisinde <code>%</code> kodlarıyla biçimlendirilir. <code>%d</code> gün, <code>%m</code> ay, <code>%Y</code> dört haneli yıl, <code>%H</code> saat, <code>%M</code> dakikadır. Ters yönde <code>strptime</code>, verilen kalıba göre metni tarihe çevirir. Metin <code>2027-01-11</code> biçimindeyse <code>fromisoformat</code> yeterlidir.</p>
[[py]]
from datetime import date, datetime
an = datetime.strptime("11.01.2027 09:30", "%d.%m.%Y %H:%M")
print(an)
print(f"Sınav {an:%d.%m.%Y} günü saat {an:%H.%M}")
gunler = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
print(gunler[an.weekday()])
print(date.fromisoformat("2027-01-11"))
[[/py]]
<p><code>weekday()</code> pazartesi için 0, pazar için 6 verir. Gün adları için <code>%A</code> kodu da vardır, ancak bu kod adları çoğunlukla İngilizce yazar; Türkçe adlar için bir liste kullanmak daha güvenilirdir.</p>
<p>Var olmayan bir tarih <code>ValueError</code> ile reddedilir. Bu özellik, kullanıcıdan alınan tarihi denetlemek için de kullanılır:</p>
[[py]]
from datetime import date
for yil in [2027, 2028]:
    try:
        print(date(yil, 2, 29), "geçerli")
    except ValueError:
        print(yil, "yılında 29 Şubat yok")
[[/py]]
'''),
('json ile veri saklama', '''
<p>CSV düz tablolar için elverişlidir. Bir öğrencinin birden çok telefonu ve notu varsa veri artık tabloya sığmaz; iç içe sözlük ve listeler gerekir. <strong>JSON</strong> (<span lang="en">JavaScript Object Notation</span>) böyle verileri metin olarak yazmanın yaygın yoludur. Adı JavaScript'ten gelse de bütün yaygın diller bu biçimi okur ve web servislerinin çoğu verilerini JSON olarak gönderir.</p>
[[py]]
import json
kisi = {"ad": "Çağla", "yas": 20, "notlar": (80, 95), "tel": None}
metin = json.dumps(kisi, ensure_ascii=False)
print(metin)
geri = json.loads(metin)
print(type(geri), geri["notlar"], geri["tel"])
[[/py]]
<p><code>dumps</code> veriyi dizgiye, <code>loads</code> dizgiyi veriye çevirir. JSON metni Python sözlüğüne çok benzer, ancak aynı değildir: dizgiler yalnız çift tırnakla yazılır, <code>None</code> yerine <code>null</code>, <code>True</code> yerine <code>true</code> kullanılır. <code>ensure_ascii=False</code> verilmezse Türkçe harfler <code>\\u00c7</code> gibi kodlarla yazılır; veri bozulmaz, yalnız gözle okunması zorlaşır.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 10.2: Python ve JSON karşılıkları.</caption>
<thead><tr><th scope="col">Python</th><th scope="col">JSON</th><th scope="col">Geri okununca</th></tr></thead><tbody>
<tr><th scope="row"><code>dict</code></th><td>nesne <code>{"a": 1}</code></td><td><code>dict</code>; anahtarlar dizgi olur</td></tr>
<tr><th scope="row"><code>list</code>, <code>tuple</code></th><td>dizi <code>[1, 2]</code></td><td><code>list</code></td></tr>
<tr><th scope="row"><code>str</code></th><td>dizgi <code>"a"</code></td><td><code>str</code></td></tr>
<tr><th scope="row"><code>int</code>, <code>float</code></th><td>sayı</td><td><code>int</code> ya da <code>float</code></td></tr>
<tr><th scope="row"><code>True</code>, <code>None</code></th><td><code>true</code>, <code>null</code></td><td><code>True</code>, <code>None</code></td></tr>
<tr><th scope="row"><code>set</code>, <code>date</code></th><td>karşılığı yok</td><td><code>TypeError</code>; önce listeye ya da metne çevrilir</td></tr>
</tbody></table></div>
<h3>Dosyaya yazma ve dosyadan okuma</h3>
<p>Sonunda <code>s</code> bulunmayan <code>dump</code> ve <code>load</code> doğrudan dosyayla çalışır. <code>indent</code> argümanı metni girintili yazar.</p>
[[py]]
import json
ayarlar = {"tema": "koyu", "ses": 40, "diller": ["tr", "en"]}
with open("ayar.json", "w", encoding="utf-8") as dosya:
    json.dump(ayarlar, dosya, ensure_ascii=False, indent=2)

with open("ayar.json", encoding="utf-8") as dosya:
    print(dosya.read())
with open("ayar.json", encoding="utf-8") as dosya:
    okunan = json.load(dosya)
okunan["ses"] += 10
print(okunan["ses"])
[[/py]]
<p>CSV'den farklı olarak <code>ses</code> değeri sayı olarak geri gelmiştir ve dönüştürme gerekmez. Biçimi bozuk bir metin <code>json.JSONDecodeError</code> verir. Bu tür <code>ValueError</code>'ın alt türü olduğundan <code>except ValueError</code> ile de yakalanır.</p>
'''),
('pathlib ile dosya ve klasörler', '''
<h3>Path nesnesi</h3>
<p>Bölüm 9'da dosya adları <code>open</code> fonksiyonuna dizgi olarak verildi. Program birden çok klasörle çalışıyorsa yolların birleştirilmesi, parçalarına ayrılması ve dosyanın var olup olmadığının denetlenmesi gerekir. <code>pathlib</code> modülündeki <code>Path</code> tipi bu işler için hazırlanmıştır:</p>
[[py]]
from pathlib import Path

klasor = Path("odevler")
klasor.mkdir(exist_ok=True)
for ad in ["hafta2.txt", "hafta1.txt", "puanlar.csv"]:
    (klasor / ad).write_text("Taslak", encoding="utf-8")

for yol in sorted(klasor.glob("*.txt")):
    print(yol.name, yol.stem, yol.suffix)
print((klasor / "hafta3.txt").exists())
[[/py]]
<p>Buradaki <code>/</code> bölme yapmaz, klasör yolu ile dosya adını birleştirir. Araya konacak ayırıcıyı Python işletim sistemine göre seçer. <code>mkdir</code> klasörü oluşturur; <code>exist_ok=True</code> verilmezse klasörün zaten bulunduğu ikinci çalıştırmada hata oluşur. <code>glob</code>, adı kalıba uyan dosyaları verir. Kalıptaki yıldız herhangi bir karakter dizisinin yerini tutar, bu yüzden <code>puanlar.csv</code> çıktıda yoktur. <code>name</code> dosyanın adını, <code>stem</code> uzantısız adını, <code>suffix</code> uzantısını verir. Dosyaların hangi sırayla geleceği belli olmadığından sonuç <code>sorted</code> ile sıralanmıştır.</p>
<p>Kısa dosyalarda <code>write_text</code> ve <code>read_text</code>, <code>with</code> bloğuna gerek bırakmaz. <code>write_text</code>, <code>"w"</code> kipinde olduğu gibi dosyanın eski içeriğini siler. Aşağıdaki program, bir klasördeki metin dosyalarının sözcük sayılarını yazar:</p>
[[py]]
from pathlib import Path

klasor = Path("siirler")
klasor.mkdir(exist_ok=True)
(klasor / "deniz.txt").write_text("mavi deniz uzak kıyı", encoding="utf-8")
(klasor / "kar.txt").write_text("sessiz kar", encoding="utf-8")

for yol in sorted(klasor.glob("*.txt")):
    sozcukler = yol.read_text(encoding="utf-8").split()
    print(f"{yol.stem:<7}{len(sozcukler)} sözcük")
[[/py]]
<p><code>Path</code> nesnesi <code>open</code> fonksiyonuna da verilebilir: <code>with open(klasor / "kar.txt", encoding="utf-8") as dosya:</code>. Başında klasör bulunmayan bir yol, Bölüm 9'daki gibi çalışma klasöründe aranır. Bu klasörün hangisi olduğu <code>Path.cwd()</code> ile öğrenilir.</p>
<h3>Öteki modüller</h3>
<p>Standart kütüphane bu beş modülle sınırlı değildir. <code>collections</code> içindeki <code>Counter</code>, Bölüm 8'de elle yazılan sayma kalıbını tek satıra indirir. <code>most_common(2)</code> en çok geçen iki öğeyi sayılarıyla birlikte verir. <code>statistics</code> modülündeki <code>mean</code> ortalamayı, <code>median</code> ortancayı, yani değerler sıralandığında ortada kalanı hesaplar.</p>
[[py]]
from collections import Counter
from statistics import mean, median
print(Counter("yayla").most_common(2))
puanlar = [40, 55, 60, 65, 100]
print(mean(puanlar), median(puanlar))
[[/py]]
<p>Bunların yanında süre ölçümü için <code>time</code>, metinde kalıp arama için <code>re</code>, küçük veritabanları için <code>sqlite3</code> sık kullanılır. Bir işi yapan kodu yazmaya başlamadan önce kütüphane belgelerine bakmak çoğu zaman vakit kazandırır.</p>
'''),
('Paketler, pip ve sanal ortam', '''
<h3>pip ile kurma</h3>
<p>Python ile birlikte gelmeyen paketler <strong>PyPI</strong> (<span lang="en">Python Package Index</span>, pypi.org) adlı depoda yayımlanır. <strong>pip</strong> bu depodan paketi ve paketin gerektirdiği öteki paketleri indirip kurar. Komutlar Python kabuğunda değil, işletim sisteminin komut satırında yazılır:</p>
<pre class="nt-code"><code>python -m pip install pandas
python -m pip list
python -m pip install --upgrade pandas
python -m pip uninstall pandas</code></pre>
<p>Bu komutlar sırasıyla paketi kurar, kurulu paketleri listeler, paketi yeni sürümüne geçirir ve kaldırır.</p>
<p>Yalnız <code>pip install pandas</code> yazmak da çoğu zaman çalışır. Bilgisayarda birden çok Python kuruluysa <code>python -m pip</code> biçimi, paketin <code>python</code> komutunun gösterdiği sürüme kurulmasını sağlar. Bir paketin kurulum adı ile içe aktarma adı farklı olabilir: <code>pillow</code> kurulur, <code>import PIL</code> yazılır.</p>
<p>PyPI'ye herkes paket yükleyebilir. Yaygın paketlerin adına çok benzeyen adlarla zararlı paketler yayımlandığı olmuştur. Paketin adı, kurulmadan önce kendi belgelerinden denetlenmelidir.</p>
<h3>Sanal ortam</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 10.2</span>
<p><strong>Sanal ortam</strong> (<span lang="en">virtual environment</span>), kendi paketleri olan ve öteki projelerden ayrı tutulan bir Python çalışma ortamıdır. Bir klasörden ibarettir ve silinip yeniden oluşturulabilir.</p></div>
<p>Bütün paketler tek bir yere kurulduğunda projeler birbirini etkiler. Bir proje bir paketin eski, öteki yeni sürümünü istiyorsa ikisi birlikte çalışamaz. Her proje için bir sanal ortam oluşturmak bu sorunu giderir. Komutlar proje klasöründe çalıştırılır:</p>
<pre class="nt-code"><code>python -m venv .venv

.venv\\Scripts\\Activate.ps1        # Windows, PowerShell
source .venv/bin/activate         # macOS ve Linux

python -m pip install pandas matplotlib
python -m pip freeze &gt; requirements.txt
deactivate</code></pre>
<p>İlk komut <code>.venv</code> klasörünü oluşturur. Etkinleştirme komutundan sonra satır başında <code>(.venv)</code> görünür ve <code>python</code> komutu bu ortamı kullanır. Bazı Windows bilgisayarlarda PowerShell bu komut dosyasını çalıştırmayı reddeder; o durumda Komut İstemi açılır ve <code>.venv\\Scripts\\activate.bat</code> yazılır. <code>pip freeze</code> kurulu paketleri sürümleriyle listeler; komutun sonundaki <code>&gt; requirements.txt</code>, bu listeyi ekran yerine dosyaya yazdırır. Projeyi alan kişi kendi sanal ortamını oluşturur ve aynı paketleri tek komutla kurar:</p>
<pre class="nt-code"><code>python -m pip install -r requirements.txt</code></pre>
<p><code>.venv</code> klasörü büyüktür ve oluşturulduğu bilgisayara özeldir; bu yüzden projeyle birlikte gönderilmez, yalnız <code>requirements.txt</code> paylaşılır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Paketi bir ortama kurup programı başka bir ortamla çalıştırmak. Paket kurulmuş olduğu hâlde <code>ModuleNotFoundError</code> görülüyorsa neden çoğunlukla budur. Programın hangi Python ile çalıştığı <code>import sys</code> ve <code>print(sys.executable)</code> satırlarıyla öğrenilir. VS Code gibi ortamlarda kullanılacak yorumlayıcı ayrıca seçilir.</p></div>
'''),
('Uygulama: sınav takvimi', '''
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 10.1: Kalan günler</span>
<p>Sınav tarihleri bir JSON dosyasında tutulur. Program dosyayı okur, geçmiş sınavları atlar, kalanları tarih sırasıyla ve kalan gün sayısıyla yazar:</p>
[[py]]
import json
from datetime import date

with open("sinavlar.json", "w", encoding="utf-8") as dosya:
    dosya.write("""{"Fizik": "2027-01-14", "Tarih": "2026-12-21",
                    "Python": "2027-01-11"}""")

def takvimi_oku(ad):
    with open(ad, encoding="utf-8") as dosya:
        veri = json.load(dosya)
    return {ders: date.fromisoformat(gun) for ders, gun in veri.items()}

bugun = date(2026, 12, 29)
sinavlar = takvimi_oku("sinavlar.json")
for ders in sorted(sinavlar, key=sinavlar.get):
    kalan = (sinavlar[ders] - bugun).days
    if kalan >= 0:
        print(f"{ders:<8}{sinavlar[ders]:%d.%m.%Y}  {kalan} gün")
[[/py]]
<p>JSON biçiminde tarih tipi bulunmadığı için tarihler metin olarak saklanır ve okunduğunda <code>fromisoformat</code> ile çevrilir. Gerçek kullanımda <code>bugun</code> satırı <code>date.today()</code> olur. Fonksiyon <code>takvim.py</code> adlı bir modüle taşınırsa, örneğin hatırlatma gönderen başka bir program da onu içe aktarabilir.</p></div>
'''),
('Özet', '''
<ul>
<li>Modül bir Python dosyasıdır. <code>import</code> dosyayı ilk seferde çalıştırır ve adlarını modül adıyla kullanıma açar.</li>
<li><code>as</code> kısa ad verir, <code>from ... import</code> seçilen adları alır. Yıldızlı içe aktarma adları karıştırabilir.</li>
<li>Bir dosya doğrudan çalıştırıldığında <code>__name__</code> değeri <code>"__main__"</code>, içe aktarıldığında modülün adıdır.</li>
<li><code>randint</code> iki ucu da içerir. Aynı tohum aynı sayıları üretir.</li>
<li>Tarihlerin farkı <code>timedelta</code> verir. Metin ile tarih arasında <code>strptime</code>, <code>fromisoformat</code> ve <code>%</code> kodları kullanılır.</li>
<li>JSON iç içe veriyi saklar. <code>dump</code> ve <code>load</code> dosyayla, <code>dumps</code> ve <code>loads</code> dizgiyle çalışır.</li>
<li><code>pathlib</code> modülündeki <code>Path</code>, klasör ve dosya adlarını <code>/</code> ile birleştirir; <code>glob</code> kalıba uyan dosyaları bulur.</li>
<li><code>pip</code> paket kurar, sanal ortam her projenin paketlerini ayırır, <code>requirements.txt</code> paket listesini taşır.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki iki satırdan sonra <code>sqrt(16)</code> ve <code>math.sqrt(16)</code> ifadelerinden hangisi çalışır?</p>[[py yalniz]]\nfrom math import sqrt\nprint(sqrt(25))\n[[/py]]',
 '<p>Yalnız <code>sqrt(16)</code> çalışır. <code>from math import sqrt</code> yalnız <code>sqrt</code> adını getirir, <code>math</code> adını tanımlamaz; ikinci ifade <code>NameError</code> verir. İkisi de gerekiyorsa <code>import math</code> satırı eklenir.</p>'),
('<p>İki zar 1000 kez atıldığında toplamın 7 geldiği atış sayısı nasıl bulunur?</p>',
 '[[py]]\nimport random\nrandom.seed(1)\nsayi = 0\nfor i in range(1000):\n    if random.randint(1, 6) + random.randint(1, 6) == 7:\n        sayi += 1\nprint(sayi, "kez")\n[[/py]]<p>36 olası sonuçtan 6\'sında toplam 7\'dir; beklenen sayı 1000 / 6, yani yaklaşık 167\'dir. Tohum değiştirildiğinde sonuç bu değerin çevresinde oynar.</p>'),
('<p>2028 yılının şubat ayının kaç gün sürdüğü, ay uzunlukları yazılmadan nasıl hesaplanır?</p>',
 '[[py]]\nfrom datetime import date\nprint((date(2028, 3, 1) - date(2028, 2, 1)).days)\n[[/py]]<p>İki ayın ilk günleri arasındaki fark, ayın uzunluğudur. 2028 artık yıl olduğu için sonuç 29\'dur.</p>'),
('<p><code>{1: "bir", 2: "iki"}</code> sözlüğü JSON\'a çevrilip geri okunduğunda <code>geri[1]</code> neden hata verir?</p>',
 '[[py]]\nimport json\ngeri = json.loads(json.dumps({1: "bir", 2: "iki"}))\nprint(geri)\nprint(geri["1"])\n[[/py]]<p>JSON\'da anahtarlar yalnız dizgi olabilir. Tam sayı anahtarlar yazılırken dizgiye çevrilir ve öyle geri gelir.</p>'),
('<p>Bir projede <code>.venv</code> klasörü yanlışlıkla silinmiştir, <code>requirements.txt</code> dosyası durmaktadır. Proje yeniden nasıl çalışır hâle getirilir?</p>',
 '<p>Ortam <code>python -m venv .venv</code> ile yeniden oluşturulur, etkinleştirilir ve <code>python -m pip install -r requirements.txt</code> komutuyla paketler kurulur. Klasörde programın kendi dosyaları bulunmadığı için kod kaybı olmaz.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Modules”, <a href="https://docs.python.org/3/tutorial/modules.html">docs.python.org/3/tutorial/modules.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, “Virtual Environments and Packages”, <a href="https://docs.python.org/3/tutorial/venv.html">docs.python.org/3/tutorial/venv.html</a>.',
    'Python Software Foundation, <em>The Python Standard Library</em>, <a href="https://docs.python.org/3/library/">docs.python.org/3/library</a>: <code>math</code>, <code>random</code>, <code>datetime</code>, <code>json</code> ve <code>pathlib</code> sayfaları.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

M, K, R, D, J, F, P = KONULAR
SORULAR = [
dict(tur='mc', konu=M, ad='import Yazımı', soru='<p class="dsq-q">Programda <code>import math as m</code> satırı vardır. Hangi ifade çalışır?</p>',
     sik=['<code>sqrt(9)</code>', '<code>m.sqrt(9)</code>', '<code>math.sqrt(9)</code>', '<code>m(sqrt(9))</code>'], dogru=1,
     neden='<code>as m</code> modüle yalnız <code>m</code> adını verir. <code>math</code> adı tanımlanmadığı için <code>math.sqrt</code> <code>NameError</code> verir.'),
dict(tur='klasik', konu=M, ad='Yıldızlı İçe Aktarma', soru='<p class="dsq-q"><code>from modul import *</code> yazımı neden önerilmez?</p>',
     cevap='<p>Modüldeki bütün adlar programa karışır. Aynı adlı bir değişken ya da fonksiyon varsa uyarı verilmeden üzerine yazılır.</p><p>Ayrıca kodu okuyan kişi bir adın nereden geldiğini göremez. İki modül yıldızla alınmışsa ve ikisinde de aynı ad varsa sonuncusu geçerli olur.</p>'),
dict(tur='mc', konu=K, ad='__name__ Değeri', soru='<p class="dsq-q"><code>arac.py</code> dosyası başka bir programda <code>import arac</code> ile kullanılıyor. <code>arac.py</code> içinde <code>__name__</code> değeri nedir?</p>',
     sik=['<code>"arac"</code>', '<code>"__main__"</code>', '<code>"arac.py"</code>', '<code>None</code>'], dogru=0,
     neden='İçe aktarılan modülde <code>__name__</code> modülün adıdır. <code>"__main__"</code> değeri yalnız doğrudan çalıştırılan dosyada görülür.'),
dict(tur='klasik', konu=K, ad='Dosya Adı Çakışması', soru='<p class="dsq-q">Zar programını <code>random.py</code> adıyla kaydeden bir öğrenci <code>random.randint</code> satırında <code>AttributeError</code> alıyor. Nedeni nedir?</p>',
     cevap='<p>Python modülü ararken standart kütüphaneden önce programın klasörüne bakar. <code>import random</code>, öğrencinin kendi dosyasını bulur ve bu dosyada <code>randint</code> yoktur.</p><p>Dosyaya <code>zar.py</code> gibi başka bir ad verilmesi yeterlidir.</p>'),
dict(tur='iz', konu=R, ad='Yuvarlama Fonksiyonları', soru='<p class="dsq-q">52 öğrenci 15 kişilik gruplara ayrılacaktır. Değişkenlerin değeri her adımda ne olur?</p>',
     kod='[[iz]]\nimport math\nogrenci = 52\noran = ogrenci / 15  #: Bölme ondalıklı sayı verir.\ndolu = math.floor(oran)  #: Aşağıya yuvarlama: tam dolu grup sayısı.\ngrup = math.ceil(oran)  #: Yukarıya yuvarlama: gereken grup sayısı.\nartan = ogrenci - dolu * 15  #: Son gruptaki öğrenciler.\nprint(grup, "grup, sonuncusu", artan, "kişi")\n[[/iz]]'),
dict(tur='mc', konu=R, ad='randint Aralığı', soru='<p class="dsq-q"><code>random.randint(1, 4)</code> hangi değerleri verebilir?</p>',
     sik=['Yalnız 1, 2 ve 3', 'Yalnız 2 ve 3', '1 ile 4 arasında ondalıklı sayılar', '1, 2, 3 ve 4'], dogru=3,
     neden='<code>randint</code> iki ucu da içerir. Üst sınırı içermeyen, <code>range(1, 4)</code> ve <code>random.randrange(1, 4)</code> yazımlarıdır.'),
dict(tur='kod', konu=R, ad='Tohum', yan=True, soru='<p class="dsq-q">İki satırda yazılan sayılar için ne söylenebilir?</p>[[py yalniz]]\nimport random\nrandom.seed(5)\na = [random.randint(1, 9),\n     random.randint(1, 9)]\nrandom.seed(5)\nb = [random.randint(1, 9),\n     random.randint(1, 9)]\nprint(a == b)\n[[/py]]',
     cevap='<p>Çıktı <strong><code>True</code></strong> olur. Aynı tohumla başlayan üretici aynı sayıları aynı sırayla verir.</p><p>İkinci <code>seed</code> satırı silinseydi <code>b</code>, dizinin sonraki iki sayısını alırdı.</p>'),
dict(tur='kod', konu=R, ad='Kaybolan Liste', soru='<p class="dsq-q">Program kartları karıştırıp ilk kartı yazmalıdır. Neden hata verir?</p>[[py hata]]\nimport random\nkartlar = ["kupa", "maça", "sinek", "karo"]\nkartlar = random.shuffle(kartlar)\nprint(kartlar[0])\n[[/py]]',
     cevap='<p><code>shuffle</code> listeyi yerinde karıştırır ve <code>None</code> döndürür. Atama sonucunda <code>kartlar</code> adı artık listeyi değil <code>None</code> değerini gösterir.</p><p>Atama kaldırılır, çağrı tek başına yazılır:</p><pre>random.shuffle(kartlar)</pre>'),
dict(tur='kod', konu=D, ad='Tarih Farkı', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nfrom datetime import date\nfrom datetime import timedelta\nt = date(2027, 2, 27)\ns = t + timedelta(days=3)\nprint(s)\nprint((s - t).days)\nprint(s < t)\n[[/py]]',
     cevap='<pre>2027-03-02\n3\nFalse</pre><ul><li>2027 artık yıl değildir, şubat 28 gün sürer. Üç gün sonrası 2 Mart olur.</li><li>Sonraki tarih daha büyük sayılır, bu yüzden <code>s &lt; t</code> yanlıştır.</li></ul>'),
dict(tur='klasik', konu=D, ad='Haftalık Ders Tarihleri', soru='<p class="dsq-q">Bir ders her hafta aynı gün yapılır. İlk dersin tarihini ve hafta sayısını alıp bütün ders tarihlerini liste olarak döndüren <code>dersler</code> fonksiyonu nasıl yazılır?</p>',
     cevap='[[py]]\nfrom datetime import date, timedelta\n\ndef dersler(ilk, hafta):\n    return [ilk + timedelta(days=7 * i) for i in range(hafta)]\n\nfor gun in dersler(date(2027, 2, 15), 3):\n    print(f"{gun:%d.%m.%Y}")\n[[/py]]<p>Her tarih, ilk derse yedi günün katları eklenerek bulunur. Şubattan marta geçişi <code>datetime</code> modülü kendisi hesaplar.</p>'),
dict(tur='mc', konu=J, ad='dump ve dumps', soru='<p class="dsq-q">Bir sözlüğü JSON biçiminde <strong>dizgiye</strong> çeviren fonksiyon hangisidir?</p>',
     sik=['<code>json.load</code>', '<code>json.dump</code>', '<code>json.dumps</code>', '<code>json.loads</code>'], dogru=2,
     neden='Sonundaki <code>s</code>, <span lang="en">string</span> sözcüğünden gelir. <code>dump</code> dosyaya yazar; <code>load</code> ve <code>loads</code> ters yönde çalışır.'),
dict(tur='klasik', konu=J, ad='CSV mi, JSON mu?', soru='<p class="dsq-q">Bir okulun not çizelgesi ile bir oyunun kayıt dosyası (oyuncu adı, seviye, çantadaki eşyalar, ayarlar) için hangi biçim uygundur?</p>',
     cevap='<p><strong>Not çizelgesi için CSV:</strong> Her satırda aynı sütunlar vardır ve dosya hesap tablosu programında açılabilir.</p><p><strong>Oyun kaydı için JSON:</strong> Eşyalar bir liste, ayarlar bir sözlüktür; iç içe yapı tabloya sığmaz. Sayılar ve mantıksal değerler de tipleriyle geri okunur.</p>'),
dict(tur='kod', konu=F, ad='Yolun Parçaları', yan=True, soru='<p class="dsq-q">Bilgisayarda <code>rapor</code> adlı bir klasör yoktur. Programın çıktısı nedir?</p>[[py yalniz]]\nfrom pathlib import Path\nyol = Path("rapor") / "mart.docx"\nprint(yol.name)\nprint(yol.suffix)\nprint(yol.exists())\n[[/py]]',
     cevap='<pre>mart.docx\n.docx\nFalse</pre><ul><li><code>name</code> yolun son parçasını, <code>suffix</code> dosyanın uzantısını verir.</li><li><code>Path</code> yazmak dosya ya da klasör oluşturmaz, yalnız yolu belirtir. Bu yüzden klasör bulunmadığı hâlde hata oluşmaz.</li></ul>'),
dict(tur='kod', konu=F, ad='Kalıba Uyan Dosyalar', soru='<p class="dsq-q">Program boş bir klasörde çalıştırılıyor. Çıktısı nedir?</p>[[py yalniz]]\nfrom pathlib import Path\nklasor = Path("foto")\nklasor.mkdir(exist_ok=True)\nfor ad in ["deniz.jpg", "dere.png", "ada.jpg"]:\n    (klasor / ad).write_text("deneme", encoding="utf-8")\nprint([yol.stem for yol in sorted(klasor.glob("*.jpg"))])\nprint(len(list(klasor.glob("de*"))))\n[[/py]]',
     cevap='<pre>[\'ada\', \'deniz\']\n2</pre><ul><li>İlk kalıba uzantısı <code>.jpg</code> olan iki dosya uyar. <code>sorted</code> onları ada göre sıralar, <code>stem</code> uzantıyı atar.</li><li><code>de*</code> kalıbı uzantıya bakmaz; <code>deniz.jpg</code> ve <code>dere.png</code> uyar. <code>glob</code> liste vermediği için sonuç, <code>len</code> öncesinde <code>list</code> ile listeye çevrilir.</li></ul>'),
dict(tur='klasik', konu=P, ad='Sanal Ortamın Yararı', soru='<p class="dsq-q">Aynı bilgisayardaki iki proje bir paketin farklı sürümlerine gerek duyuyor. Sanal ortam bu sorunu nasıl çözer?</p>',
     cevap='<p>Her sanal ortamın kendi paket klasörü vardır. Proje klasörlerinde birer ortam oluşturulur ve her birine gereken sürüm kurulur; biri etkinken öteki etkilenmez.</p><p>Hangi sürümlerin kurulu olduğu <code>requirements.txt</code> dosyasına yazılırsa aynı ortam başka bir bilgisayarda da kurulabilir.</p>'),
]
