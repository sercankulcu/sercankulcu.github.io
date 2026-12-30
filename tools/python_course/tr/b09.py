OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 9 sunumu: metin ve CSV dosyalarını okuma ve yazma, with deyimi, try ve except ile hata yakalama, raise ile hata verme.',
    'not': 'Python ile Programlama dersi Bölüm 9 ders notu: dosya kipleri, with, satır satır okuma, CSV, istisnalar, else, finally ve raise; çalıştırılabilen örnekler.',
    'soru': 'Python ile Programlama dersi Bölüm 9 çalışma soruları: dosya kipleri, satır okuma, CSV, try, except, finally ve raise üzerine cevaplı sorular.',
}
KONULAR = ['Dosyaya yazma', 'Dosyadan okuma', 'CSV dosyaları', 'Hata yakalama', 'Hata verme', 'Uygulama']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Metin dosyaları</strong><p><code>with</code> ve <code>open</code> ile dosyaya yazmak, dosyayı satır satır okumak.</p></div>
  <div class="ds-deck__card"><strong>CSV dosyaları</strong><p>Tablo biçimindeki veriyi <code>csv</code> modülüyle okumak ve yazmak.</p></div>
  <div class="ds-deck__card"><strong>Hata yakalama</strong><p>Beklenen hataları <code>try</code> ve <code>except</code> ile ele almak.</p></div>
  <div class="ds-deck__card"><strong>Hata verme</strong><p>Geçersiz bir durumu <code>raise</code> ile bildirmek.</p></div>
</div>'''),
('Dosyaya yazma', 'Dosyaya Yazma', '', '''
[[py]]
with open("gunluk.txt", "w", encoding="utf-8") as dosya:
    dosya.write("Pazartesi: 5 km\\n")
    dosya.write("Salı: 3 km\\n")
print("Dosya kapandı mı?", dosya.closed)
[[/py]]
<ul style="margin-top:12px">
  <li>Değişkenler program bitince silinir. Kalıcı olması istenen veri dosyaya yazılır.</li>
  <li><code>open</code> dosyayı açar ve bir <strong>dosya nesnesi</strong> döndürür. <code>"w"</code> yazma kipidir.</li>
  <li><code>write</code> satır sonunu kendisi eklemez; <code>\\n</code> yazılmalıdır.</li>
  <li><code>with</code> bloğu bitince dosya kendiliğinden kapanır, blokta hata oluşsa bile. Kapanan dosyada <code>closed</code> değeri <code>True</code> olur.</li>
</ul>'''),
('Dosyaya yazma', 'Dosya Kipleri', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Kip</th><th>İşlem</th><th>Dosya varsa</th><th>Dosya yoksa</th></tr></thead>
  <tbody>
    <tr><td><code>"r"</code></td><td>Okuma (varsayılan)</td><td>Baştan okunur</td><td>Hata oluşur</td></tr>
    <tr><td><code>"w"</code></td><td>Yazma</td><td>İçeriği silinir</td><td>Oluşturulur</td></tr>
    <tr><td><code>"a"</code></td><td>Sona ekleme</td><td>İçeriği korunur</td><td>Oluşturulur</td></tr>
    <tr><td><code>"x"</code></td><td>Yeni dosya yazma</td><td>Hata oluşur</td><td>Oluşturulur</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Resim ve ses gibi metin olmayan dosyalarda kipe <code>b</code> eklenir: <code>"rb"</code>, <code>"wb"</code>.</li>
  <li><code>encoding="utf-8"</code> Türkçe karakterlerin her bilgisayarda aynı okunmasını sağlar.</li>
</ul>
<div class="ds-deck__callout">Var olan bir dosya <code>"w"</code> ile açıldığı anda boşalır; hiçbir şey yazılmasa da eski içerik geri gelmez.</div>'''),
('Dosyadan okuma', 'Satır Satır Okuma', '', '''
[[py]]
with open("iller.txt", "w", encoding="utf-8") as dosya:
    dosya.write("Giresun\\nOrdu\\nTrabzon\\n")

with open("iller.txt", encoding="utf-8") as dosya:
    for satir in dosya:
        print(repr(satir), len(satir.strip()))
[[/py]]
<ul style="margin-top:12px">
  <li>Dosya nesnesi <code>for</code> döngüsüne verilince her adımda bir satır gelir.</li>
  <li><code>repr</code> dizgiyi tırnakları ve özel karakterleriyle gösterir. Satırın sonundaki <code>\\n</code> dizginin içindedir; <code>strip()</code> ya da <code>rstrip("\\n")</code> ile atılır.</li>
  <li>Dosyanın tamamı belleğe alınmaz, bu nedenle büyük dosyalar da okunabilir.</li>
</ul>'''),
('Dosyadan okuma', 'Öteki Okuma Yolları ve Dosya Yolu', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Yazım</th><th>Sonuç</th></tr></thead>
  <tbody>
    <tr><td><code>dosya.read()</code></td><td>Bütün içerik tek dizgi olarak gelir</td></tr>
    <tr><td><code>dosya.readline()</code></td><td>Sıradaki satır; dosya bittiyse boş dizgi</td></tr>
    <tr><td><code>dosya.readlines()</code></td><td>Satırların listesi, <code>\\n</code> karakterleriyle</td></tr>
    <tr><td><code>dosya.read().splitlines()</code></td><td>Satırların listesi, <code>\\n</code> olmadan</td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Okuma bir kez ilerler. Sona gelindikten sonra <code>read()</code> boş dizgi verir.</li>
  <li>Yalnız dosya adı yazıldığında dosya <strong>çalışma klasöründe</strong> aranır. Bu klasör, programın bulunduğu klasörden farklı olabilir.</li>
  <li>Klasör adları eğik çizgiyle ayrılır: <code>"veri/iller.txt"</code>. Bu yazım Windows'ta da geçerlidir.</li>
</ul>'''),
('CSV dosyaları', 'CSV Biçimi', '', '''
<div class="py-cols">
<div><h3>notlar.csv</h3>
<pre class="is-tight">ad,vize,final
Zeynep,80,90
"Kaya, Deniz",55,65
Mert,70,60</pre></div>
<div><h3>Tablo olarak</h3>
<table class="ds-deck__table">
  <thead><tr><th>ad</th><th>vize</th><th>final</th></tr></thead>
  <tbody>
    <tr><td>Zeynep</td><td>80</td><td>90</td></tr>
    <tr><td>Kaya, Deniz</td><td>55</td><td>65</td></tr>
    <tr><td>Mert</td><td>70</td><td>60</td></tr>
  </tbody>
</table></div>
</div>
<ul style="margin-top:14px">
  <li><strong>CSV</strong> (comma-separated values) tablo verisinin düz metin hâlidir. Her satır bir kayıt, virgüller sütun ayracıdır.</li>
  <li>Hesap tablosu programları CSV dosyalarını açabilir ve kaydedebilir.</li>
  <li>İçinde virgül bulunan değer tırnağa alınır. <code>split(",")</code> bu değeri yanlış böler; <code>csv</code> modülü doğru okur.</li>
  <li>Türkçe ayarlı Excel ayraç olarak çoğunlukla noktalı virgül kullanır: <code>delimiter=";"</code></li>
</ul>'''),
('CSV dosyaları', 'CSV Dosyası Yazma ve Okuma', '', '''
[[py]]
import csv
with open("a.csv", "w", newline="", encoding="utf-8") as dosya:
    yazici = csv.writer(dosya)
    yazici.writerow(["ad", "not"])
    yazici.writerow(["Kaya, Deniz", 65])

with open("a.csv", newline="", encoding="utf-8") as dosya:
    for satir in csv.reader(dosya):
        print(satir)
[[/py]]
<ul style="margin-top:12px">
  <li><code>import csv</code> satırı hazır <code>csv</code> modülünü kullanıma açar (Bölüm 10).</li>
  <li><code>writerow</code> bir listeyi satır olarak yazar, gerekli tırnakları ekler.</li>
  <li>Okunan her satır bir listedir ve bütün değerler <strong>dizgidir</strong>.</li>
  <li><code>newline=""</code>, satır sonlarını <code>csv</code> modülüne bırakır; yazılmazsa Windows'ta araya boş satırlar girer.</li>
</ul>'''),
('CSV dosyaları', 'Sütun Adıyla Okuma', '', '''
[[py]]
import csv
with open("n.csv", "w", newline="", encoding="utf-8") as dosya:
    dosya.write("ad,vize,final\\nZeynep,80,90\\nMert,70,60\\n")

with open("n.csv", newline="", encoding="utf-8") as dosya:
    for kayit in csv.DictReader(dosya):
        ort = int(kayit["vize"]) * 0.4 + int(kayit["final"]) * 0.6
        print(kayit["ad"], f"{ort:.1f}")
[[/py]]
<ul style="margin-top:12px">
  <li><code>DictReader</code> ilk satırı başlık sayar ve her kaydı bir sözlük olarak verir.</li>
  <li>Sütunların sırası değişse de program çalışmaya devam eder.</li>
  <li>Hesaptan önce değerler <code>int</code> ya da <code>float</code> ile sayıya çevrilir.</li>
</ul>'''),
('Hata yakalama', 'try ve except', '', '''
[[py girdi="yirmi|20"]]
while True:
    try:
        yas = int(input("Yaş: "))
        break
    except ValueError:
        print("Tam sayı bekleniyor.")
print("Gelecek yıl:", yas + 1)
[[/py]]
<ul style="margin-top:12px">
  <li>Çalışma zamanı hatalarına <strong>istisna</strong> (exception) denir. Yakalanmayan istisna programı durdurur.</li>
  <li>Hata verebilecek satır <code>try</code> bloğuna, hata durumunda yapılacak iş <code>except</code> bloğuna yazılır.</li>
  <li>Yalnız adı yazılan türdeki hatalar yakalanır.</li>
  <li>Hata oluşunca <code>try</code> bloğunun kalan satırları atlanır; burada <code>break</code> çalışmaz.</li>
</ul>'''),
('Hata yakalama', 'Akış Nasıl İlerler?', 'Adım adım', '''
[[iz]]
toplam = 0
for metin in ["12", "on", "8"]:  #: Sıradaki metin alınır.
    try:
        toplam += int(metin)  #: Çevrilebilen metin toplama eklenir.
    except ValueError:  #: <code>"on"</code> çevrilemedi; toplama yapılmadan buraya gelindi.
        print("Atlandı:", metin)  #: Hata ele alındı, döngü sürüyor.
print("Toplam:", toplam)  #: 12 ile 8 toplandı.
[[/iz]]'''),
('Hata yakalama', 'Birden Çok Hata Türü', '', '''
[[py]]
def bol(a, b):
    try:
        print(float(a) / float(b))
    except ValueError as hata:
        print("Sayı değil:", hata)
    except ZeroDivisionError:
        print("Bölen sıfır olamaz")

bol("9", "iki")
bol("9", "0")
[[/py]]
<ul style="margin-top:12px">
  <li>İlk uyan <code>except</code> bloğu çalışır. <code>as</code>, hata nesnesine ad verir; yazdırılınca iletisi görünür.</li>
  <li>Aynı işlem yapılacaksa türler demetle yazılır: <code>except (ValueError, TypeError):</code></li>
</ul>'''),
('Hata yakalama', 'else ve finally', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Blok</th><th>Ne zaman çalışır?</th></tr></thead>
  <tbody>
    <tr><td><code>try</code></td><td>Her zaman; hata oluşursa kalan satırları atlanır</td></tr>
    <tr><td><code>except</code></td><td>Belirtilen türde bir hata oluşursa</td></tr>
    <tr><td><code>else</code></td><td><code>try</code> bloğu hatasız biterse</td></tr>
    <tr><td><code>finally</code></td><td>Her durumda, en sonda</td></tr>
  </tbody>
</table>
[[py]]
try:
    n = int("42")
except ValueError:
    print("sayı değil")
else:
    print("okundu:", n)
finally:
    print("işlem bitti")
[[/py]]'''),
('Hata yakalama', 'Bulunmayan Dosya', '', '''
[[py]]
def satirlari_oku(ad):
    try:
        with open(ad, encoding="utf-8") as dosya:
            return dosya.read().splitlines()
    except FileNotFoundError:
        print(ad, "bulunamadı")
        return []

print(satirlari_oku("olmayan.txt"))
[[/py]]
<ul style="margin-top:12px">
  <li>Dosya, program çalışırken silinebilir ya da adı değişebilir. Bu yüzden açma işlemi <code>try</code> içinde yapılır.</li>
  <li><code>FileNotFoundError</code> dosyanın bulunmadığını, <code>PermissionError</code> erişim izni olmadığını bildirir.</li>
  <li>İkisi de daha genel olan <code>OSError</code> türünün özel durumudur; <code>except OSError</code> ikisini de yakalar.</li>
</ul>'''),
('Hata verme', 'raise ile Hata Verme', '', '''
[[py]]
def ortalama(notlar):
    if not notlar:
        raise ValueError("not listesi boş")
    return sum(notlar) / len(notlar)

try:
    print(ortalama([70, 90]))
    print(ortalama([]))
except ValueError as hata:
    print("Hata:", hata)
[[/py]]
<ul style="margin-top:12px">
  <li><code>raise</code> bir istisna oluşturur ve fonksiyonu o noktada bitirir.</li>
  <li>Fonksiyon yanlış veriyi bildirir; ne yapılacağına onu çağıran kod karar verir.</li>
  <li>Yakalanmayan istisna, çağıran fonksiyona geçer. Hiçbiri yakalamazsa program durur.</li>
</ul>'''),
('Hata verme', 'Ne Yakalanmalı?', '', '''
<div class="py-cols">
<div><h3>Yazım hatasını gizler</h3>
[[py]]
fiyat = "45"
try:
    print(int(fiyta) * 2)
except:
    print("fiyat hatalı")
[[/py]]</div>
<div><h3>Yalnız bekleneni yakalar</h3>
[[py]]
fiyat = "45"
try:
    print(int(fiyat) * 2)
except ValueError:
    print("fiyat hatalı")
[[/py]]</div>
</div>
<ul style="margin-top:12px">
  <li>Soldaki programda ad yanlış yazılmıştır. Türü belirtilmeyen <code>except</code> bu hatayı da yakalar ve yanıltıcı bir ileti verir.</li>
  <li><code>try</code> bloğu kısa tutulur, yalnız hata verebilecek satırı içerir.</li>
  <li>Boş bir <code>except</code> bloğu hatayı ortadan kaldırmaz, yalnız görünmez yapar.</li>
</ul>'''),
('Uygulama', 'Bölümün Uygulaması: Harcama Dosyası', '', '''
[[py]]
import csv
with open("h.csv", "w", newline="", encoding="utf-8") as dosya:
    dosya.write("simit,15\\nkitap,iki yüz\\ndefter,45.5\\n")
toplam = 0
with open("h.csv", newline="", encoding="utf-8") as dosya:
    for urun, tutar in csv.reader(dosya):
        try:
            toplam += float(tutar)
        except ValueError:
            print("Atlandı:", urun, tutar)
print("Toplam:", toplam, "TL")
[[/py]]
<p style="margin-top:12px"><code>try</code> döngünün içindedir. Dışında olsaydı ilk bozuk satır okumayı bitirirdi.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Dosyalar <code>with open(...) as dosya:</code> ile açılır; blok bitince kapanır.</li>
  <li><code>"w"</code> eski içeriği siler, <code>"a"</code> sona ekler, <code>"r"</code> okur.</li>
  <li>Dosya nesnesi üzerinde dönen <code>for</code> döngüsü satırları sırayla verir.</li>
  <li><code>csv</code> modülü tablo verisini okur ve yazar; okunan değerler dizgidir.</li>
  <li><code>except</code> bloğunda beklenen hatanın türü yazılır.</li>
  <li><code>else</code> hata yoksa, <code>finally</code> her durumda çalışır.</li>
  <li><code>raise</code>, geçersiz veriyi çağıran koda bildirir.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, “Input and Output” ve “Errors and Exceptions”, docs.python.org/3/tutorial.</li>
  <li>Python Software Foundation, <em>csv — CSV File Reading and Writing</em>, docs.python.org/3/library/csv.html.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Program kapandığında değişkenlerdeki değerler kaybolur. Verinin kalıcı olması için dosyaya yazılması, sonraki çalışmada da oradan okunması gerekir. Bu bölümün ilk yarısında metin ve CSV dosyalarıyla çalışma anlatılır. Dosya bulunmayabilir, içindeki bir satır bozuk olabilir ya da kullanıcı sayı yerine metin yazabilir. İkinci yarıda böyle durumlarda programın durmadan devam etmesini sağlayan istisna yakalama konusu işlenir. Her örnek, kullandığı dosyayı kendisi oluşturur. Programlar ders sayfasında çalıştırıldığında bu dosyalar tarayıcının belleğinde kalır; bilgisayarda çalıştırıldığında ise çalışma klasörüne yazılır.'
CIKTILAR = [
    ('Metin dosyaları', '<code>with</code> ve <code>open</code> ile dosya açmak, uygun kipi seçmek, dosyayı satır satır okumak.'),
    ('CSV dosyaları', 'Tablo biçimindeki veriyi <code>csv</code> modülüyle okumak ve yazmak.'),
    ('Hata yakalama', 'Beklenen istisnaları <code>try</code>, <code>except</code>, <code>else</code> ve <code>finally</code> ile ele almak.'),
    ('Hata verme', 'Geçersiz veriyi <code>raise</code> ile bildirmek ve istisnanın çağıran koda nasıl geçtiğini açıklamak.'),
]
NOT = [
('Dosyaya yazma', '''
<h3>open ve with</h3>
<p>Dosyayla çalışma üç adımdan oluşur: dosya açılır, okunur ya da yazılır, sonra kapatılır. <code>open</code> fonksiyonu dosyayı açar ve bir <strong>dosya nesnesi</strong> döndürür. İşlemler bu nesnenin metotlarıyla yapılır.</p>
[[py]]
with open("gunluk.txt", "w", encoding="utf-8") as dosya:
    dosya.write("Pazartesi: 5 km\\n")
    dosya.write("Salı: 3 km\\n")
print("Dosya kapandı mı?", dosya.closed)
[[/py]]
<p>İlk argüman dosyanın adı, ikincisi açma kipidir. <code>"w"</code> yazma kipini gösterir. <code>as dosya</code> kısmı dosya nesnesine bir ad verir. <code>write</code> yalnız kendisine verilen metni yazar; <code>print</code> gibi satır sonu eklemez. Yazılacak değer dizgi olmalıdır, sayılar <code>str()</code> ya da f-dizgisiyle metne çevrilir. Son satırdaki <code>closed</code> bir metot değil, dosya nesnesinde tutulan bir değerdir; bu yüzden sonuna parantez yazılmaz. Dosya kapandığında <code>True</code> olur.</p>
<p>Kapatma işini <code>with</code> yapar. Blok bittiğinde ya da blokta bir hata oluştuğunda dosya kapatılır. Bu önemlidir, çünkü yazılanlar hız için önce bellekte biriktirilir ve dosyaya sonra aktarılır. Kapatılmayan bir dosyada son satırlar eksik kalabilir.</p>
<p>Bloğun içinde hata çıksa bile dosyanın kapandığı aşağıdaki denemede görülür. Hatanın programı durdurmaması için kullanılan <code>try</code> ve <code>except</code> bu bölümün ikinci yarısında açıklanır:</p>
[[py]]
try:
    with open("deneme.txt", "w", encoding="utf-8") as dosya:
        dosya.write("ilk satır\\n")
        sayi = int("on")
except ValueError:
    print("Hata oluştu, dosya kapalı:", dosya.closed)
[[/py]]
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 9.1</span>
<p><strong>with</strong> deyimi, kullanımdan sonra bırakılması gereken bir kaynağı blok süresince açık tutar ve bloktan nasıl çıkılırsa çıkılsın bırakılmasını sağlar. Dosyalarda bırakma, dosyanın kapatılmasıdır.</p></div>
<h3>Kipler</h3>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 9.1: Metin dosyalarında açma kipleri.</caption>
<thead><tr><th scope="col">Kip</th><th scope="col">İşlem</th><th scope="col">Dosya varsa</th><th scope="col">Dosya yoksa</th></tr></thead><tbody>
<tr><th scope="row"><code>"r"</code></th><td>Okuma (varsayılan)</td><td>Baştan okunur</td><td><code>FileNotFoundError</code></td></tr>
<tr><th scope="row"><code>"w"</code></th><td>Yazma</td><td>İçeriği silinir</td><td>Oluşturulur</td></tr>
<tr><th scope="row"><code>"a"</code></th><td>Sona ekleme</td><td>İçeriği korunur</td><td>Oluşturulur</td></tr>
<tr><th scope="row"><code>"x"</code></th><td>Yeni dosya yazma</td><td><code>FileExistsError</code></td><td>Oluşturulur</td></tr>
</tbody></table></div>
<p>Aşağıdaki program aynı dosyayı önce yazma, sonra ekleme kipinde açar. <code>print</code> fonksiyonunun <code>file</code> argümanı çıktıyı ekran yerine dosyaya yönlendirir ve satır sonunu da ekler:</p>
[[py]]
with open("liste.txt", "w", encoding="utf-8") as dosya:
    print("ekmek", file=dosya)
with open("liste.txt", "a", encoding="utf-8") as dosya:
    print("süt", 2, "litre", file=dosya)
with open("liste.txt", encoding="utf-8") as dosya:
    print(dosya.read())
[[/py]]
<p>İkinci <code>open</code> çağrısında <code>"a"</code> yerine <code>"w"</code> yazılsaydı dosyada yalnız süt satırı kalırdı. Resim, ses ve sıkıştırılmış dosya gibi metin olmayan içerikte kipe <code>b</code> eklenir (<code>"rb"</code>, <code>"wb"</code>); bu durumda dizgi yerine baytlarla çalışılır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Var olan bir dosyaya ekleme yapmak isterken <code>"w"</code> kipini kullanmak. Dosya açıldığı anda boşalır ve eski içerik geri alınamaz. Üzerine yazılması istenmeyen dosyalarda <code>"x"</code> kipi güvenlidir; dosya zaten varsa hata verir.</p></div>
'''),
('Dosyadan okuma', '''
<h3>Satır satır okuma</h3>
<p>Dosya nesnesi bir <code>for</code> döngüsüne verildiğinde her adımda bir satır üretir. Satırın sonundaki <code>\\n</code> karakteri de dizginin parçasıdır. <code>repr</code>, dizgiyi tırnakları ve özel karakterleriyle birlikte gösterdiği için bu durum aşağıda görülebilir:</p>
[[py]]
with open("iller.txt", "w", encoding="utf-8") as dosya:
    dosya.write("Giresun\\nOrdu\\nTrabzon\\n")

with open("iller.txt", encoding="utf-8") as dosya:
    for satir in dosya:
        print(repr(satir), "->", satir.strip())
[[/py]]
<p><code>strip()</code> baştaki ve sondaki bütün boşlukları atar. Baştaki boşluklar anlamlıysa <code>rstrip("\\n")</code> yazılır. Döngü bir anda yalnız bir satırla ilgilendiği için bellekten büyük dosyalar da bu yolla işlenebilir.</p>
<h3>İçeriğin tamamını alma</h3>
<p>Küçük dosyalarda <code>read()</code> bütün içeriği tek dizgi olarak verir. <code>splitlines()</code> bu dizgiyi satır sonları olmadan listeye ayırır.</p>
[[py]]
with open("puan.txt", "w", encoding="utf-8") as dosya:
    dosya.write("70\\n85\\n40\\n")

with open("puan.txt", encoding="utf-8") as dosya:
    puanlar = [int(s) for s in dosya.read().splitlines()]
    kalan = dosya.read()
print(puanlar, sum(puanlar))
print(repr(kalan))
[[/py]]
<p>İkinci <code>read()</code> boş dizgi vermiştir. Dosya nesnesi en son nerede kalındığını tutar ve okuma hep ileriye doğru gider. İçerik yeniden gerekiyorsa bir değişkende saklanmalı ya da dosya yeniden açılmalıdır.</p>
<h3>Karakter kodlaması</h3>
<p>Dosyada harfler değil baytlar bulunur. Hangi baytın hangi harfe karşılık geldiğini <strong>karakter kodlaması</strong> belirler. Bir dosya yazıldığı kodlamayla okunmazsa Türkçe harfler bozulur. Aşağıdaki dosya UTF-8 ile yazılır, sonra bir kez yanlış, bir kez doğru kodlamayla okunur. <code>latin-1</code>, her karakteri tek baytla gösteren eski bir kodlamadır:</p>
[[py]]
with open("icecek.txt", "w", encoding="utf-8") as dosya:
    dosya.write("çay")
with open("icecek.txt", encoding="latin-1") as dosya:
    print(dosya.read())
with open("icecek.txt", encoding="utf-8") as dosya:
    print(dosya.read())
[[/py]]
<p><code>encoding</code> yazılmadığında kullanılan kodlama bilgisayarın ayarlarına bağlı olabilir. Programın her yerde aynı davranması için <code>encoding="utf-8"</code> açıkça belirtilir.</p>
<h3>Dosya yolu</h3>
<p>Yalnız dosya adı verildiğinde dosya <strong>çalışma klasöründe</strong>, yani programın başlatıldığı klasörde aranır. Bu klasör <code>.py</code> dosyasının bulunduğu yer olmayabilir; var olduğu bilinen bir dosyanın bulunamamasının en yaygın nedeni budur. Başka bir klasördeki dosya için yol yazılır: <code>"veri/iller.txt"</code>. Eğik çizgi Windows'ta da çalışır.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Windows yolunu <code>"C:\\dersler\\notlar.txt"</code> biçiminde yazmak. Dizgi içindeki <code>\\n</code> yeni satır karakteri sayılır ve yol bozulur. <code>"C:/dersler/notlar.txt"</code> yazımında bu sorun yoktur.</p></div>
'''),
('CSV dosyaları', '''
<h3>CSV biçimi</h3>
<p>Tablo biçimindeki verinin düz metin olarak saklanmasında en yaygın biçim <strong>CSV</strong>'dir (<span lang="en">comma-separated values</span>). Her satır bir kayıttır, sütunlar virgülle ayrılır ve ilk satırda çoğunlukla sütun adları bulunur. Hesap tablosu programları tablolarını CSV olarak kaydedebilir.</p>
<p>Böyle bir satırı <code>split(",")</code> ile bölmek ilk bakışta yeterli görünür. Değerin kendisinde virgül varsa sonuç yanlış olur. CSV biçiminde bu değerler tırnağa alınır ve standart kütüphanedeki <code>csv</code> modülü tırnakları dikkate alır. <code>import csv</code> satırı bu modülü programa dâhil eder; modüller Bölüm 10'da ayrıntılı anlatılır.</p>
[[py]]
import csv
satir = '"Kaya, Deniz",55,65'
print(satir.split(","))
print(next(csv.reader([satir])))
[[/py]]
<p><code>csv.reader</code> satırlardan oluşan bir liste ya da bir dosya alır ve satırları tek tek üretir; <code>next</code> bunlardan ilkini ister.</p>
<h3>Yazma ve okuma</h3>
[[py]]
import csv
kayitlar = [["ad", "vize", "final"], ["Zeynep", 80, 90], ["Kaya, Deniz", 55, 65]]
with open("notlar.csv", "w", newline="", encoding="utf-8") as dosya:
    yazici = csv.writer(dosya)
    for kayit in kayitlar:
        yazici.writerow(kayit)

with open("notlar.csv", newline="", encoding="utf-8") as dosya:
    for satir in csv.reader(dosya):
        print(satir)
[[/py]]
<p><code>writerow</code> bir listeyi satıra dönüştürür ve gerekli yerlere tırnak ekler. Okumada her satır liste olarak gelir. 80 sayı olarak yazılmıştı, <code>'80'</code> dizgisi olarak geri geldi; CSV dosyasında tip bilgisi tutulmaz, dönüşümü program yapar.</p>
<p><code>newline=""</code> argümanı satır sonlarının yönetimini <code>csv</code> modülüne bırakır. Yazılmazsa Windows'ta oluşturulan dosyada kayıtların arasına boş satırlar girer.</p>
<h3>Sütun adıyla okuma</h3>
<p><code>DictReader</code> ilk satırı başlık sayar ve her kaydı, anahtarları sütun adları olan bir sözlük olarak verir. Böylece kodda <code>satir[2]</code> yerine <code>kayit["final"]</code> yazılır ve sütunların sırası değişse de program doğru çalışır.</p>
[[py]]
import csv
with open("notlar.csv", "w", newline="", encoding="utf-8") as dosya:
    dosya.write("ad,vize,final\\nZeynep,80,90\\nMert,70,60\\n")

with open("notlar.csv", newline="", encoding="utf-8") as dosya:
    for kayit in csv.DictReader(dosya):
        ort = int(kayit["vize"]) * 0.4 + int(kayit["final"]) * 0.6
        print(kayit["ad"], f"{ort:.1f}")
[[/py]]
<p>Türkçe ayarlı Excel, virgül ondalık ayracı olduğu için CSV dosyalarında sütunları çoğunlukla noktalı virgülle ayırır. Bu dosyalar <code>csv.reader(dosya, delimiter=";")</code> ile okunur. Sayılar da <code>45,5</code> biçimindeyse <code>float</code> öncesinde virgül noktaya çevrilmelidir: <code>float(metin.replace(",", "."))</code>.</p>
<p>Excel, UTF-8 ile yazılmış bir CSV dosyasında Türkçe harfleri bozuk gösterebilir. Dosya <code>encoding="utf-8-sig"</code> ile yazılırsa başına kodlamayı belirten bir işaret konur ve harfler doğru görünür. Excel'in “CSV UTF-8” biçiminde kaydettiği dosyalar da bu işaretle başlar ve aynı kodlama adıyla okunur; <code>"utf-8"</code> kullanılırsa işaret ilk sütunun adına karışır.</p>
'''),
('Hata yakalama', '''
<h3>try ve except</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 9.2</span>
<p><strong>İstisna</strong> (<span lang="en">exception</span>), program çalışırken ortaya çıkan ve olağan akışı kesen durumdur. Yakalanmayan istisna programı sona erdirir ve hata iletisi yazılır.</p></div>
<p>Kullanıcıdan sayı isteyen bir program, metin yazıldığında <code>ValueError</code> ile durur. Oysa yapılması gereken, soruyu yinelemektir. Hata verebilecek satır <code>try</code> bloğuna, hata oluştuğunda yapılacak iş <code>except</code> bloğuna yazılır:</p>
[[py girdi="yirmi|20"]]
while True:
    try:
        yas = int(input("Yaş: "))
        break
    except ValueError:
        print("Tam sayı bekleniyor.")
print("Gelecek yıl:", yas + 1)
[[/py]]
<p>İlk yanıtta <code>int</code> hata verir. <code>try</code> bloğunun kalanı atlanır, bu yüzden <code>break</code> çalışmaz ve döngü yeniden sorar. İkinci yanıtta hata oluşmaz; <code>except</code> bloğu atlanır, <code>break</code> döngüyü bitirir.</p>
<h3>Hata türleri</h3>
<p>Bir <code>try</code> bloğunun ardına birden çok <code>except</code> yazılabilir. Yukarıdan aşağıya bakılır ve ilk uyan blok çalışır. <code>as</code> ile hata nesnesine ad verilir; bu nesne yazdırıldığında hatanın açıklaması görünür.</p>
[[py]]
def bol(a, b):
    try:
        return float(a) / float(b)
    except ValueError as hata:
        print("Sayı değil:", hata)
    except ZeroDivisionError:
        print("Bölen sıfır olamaz")

print(bol("9", "2"))
print(bol("9", "iki"))
print(bol("9", "0"))
[[/py]]
<p>Hata durumunda fonksiyon bir değer döndürmediğinden sonuç <code>None</code> olur. Farklı türlerde aynı iş yapılacaksa türler parantez içinde yazılır: <code>except (ValueError, ZeroDivisionError):</code>.</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 9.2: Sık yakalanan istisnalar.</caption>
<thead><tr><th scope="col">İstisna</th><th scope="col">Nedeni</th><th scope="col">Örnek</th></tr></thead><tbody>
<tr><th scope="row"><code>ValueError</code></th><td>Tip uygun, değer uygun değil</td><td><code>int("on")</code></td></tr>
<tr><th scope="row"><code>KeyError</code></th><td>Sözlükte anahtar yok</td><td><code>{}["a"]</code></td></tr>
<tr><th scope="row"><code>IndexError</code></th><td>Dizin sınırın dışında</td><td><code>[1, 2][5]</code></td></tr>
<tr><th scope="row"><code>ZeroDivisionError</code></th><td>Sıfıra bölme</td><td><code>10 / 0</code></td></tr>
<tr><th scope="row"><code>FileNotFoundError</code></th><td>Dosya bulunamadı</td><td><code>open("yok.txt")</code></td></tr>
<tr><th scope="row"><code>PermissionError</code></th><td>Dosyaya erişim izni yok</td><td>korunan bir dosyaya yazma</td></tr>
</tbody></table></div>
<h3>else ve finally</h3>
<p><code>else</code> bloğu, <code>try</code> bloğu hatasız tamamlandığında çalışır. Böylece <code>try</code> içinde yalnız hata verebilecek satır kalır. <code>finally</code> bloğu hata oluşsa da oluşmasa da en sonda çalışır ve temizlik işleri için kullanılır.</p>
[[py]]
for metin in ["42", "kırk"]:
    try:
        n = int(metin)
    except ValueError:
        print(metin, "sayı değil")
    else:
        print("okundu:", n)
    finally:
        print("işlem bitti")
[[/py]]
<p>Dosyalarda <code>finally</code> yazmaya çoğunlukla gerek kalmaz, çünkü kapatma işini <code>with</code> üstlenir.</p>
<h3>Dosya hataları</h3>
<p>Okunacak dosya bulunamazsa <code>open</code> istisna verir. Köşeli ayraç içindeki hata numarası işletim sistemine göre değişebilir:</p>
[[py hata]]
with open("olmayan.txt", encoding="utf-8") as dosya:
    print(dosya.read())
[[/py]]
<p>Dosyanın bulunmaması olağan bir durumsa, örneğin program ilk kez çalışıyorsa, hata yakalanıp boş bir liste ile devam edilebilir:</p>
[[py]]
def satirlari_oku(ad):
    try:
        with open(ad, encoding="utf-8") as dosya:
            return dosya.read().splitlines()
    except FileNotFoundError:
        print(ad, "bulunamadı, boş liste ile başlanıyor")
        return []

gorevler = satirlari_oku("olmayan.txt")
print(gorevler)
[[/py]]
<p><code>FileNotFoundError</code> ve <code>PermissionError</code>, daha genel olan <code>OSError</code> türünün alt türleridir. Alt tür, genel bir türün özel bir durumudur; genel türü yakalayan blok alt türlerini de yakalar (türler arasındaki bu ilişki Bölüm 11'de kalıtım başlığında anlatılır). Bu nedenle <code>except OSError</code> iki hatayı da yakalar. Genel tür ile özel tür birlikte kullanılıyorsa özel olan üste yazılır, yoksa sıra ona hiç gelmez.</p>
'''),
('Hata verme ve doğru yakalama', '''
<h3>raise</h3>
<p>Bir fonksiyon kendisine verilen değerle doğru bir sonuç üretemiyorsa bunu bildirmelidir. Ekrana ileti yazmak yetmez, çünkü çağıran kod iletiyi okuyamaz ve yanlış değerle devam eder. <code>raise</code> bir istisna oluşturur ve fonksiyonu o noktada bitirir:</p>
[[py]]
def ortalama(notlar):
    if not notlar:
        raise ValueError("not listesi boş")
    for n in notlar:
        if n < 0 or n > 100:
            raise ValueError(f"geçersiz not: {n}")
    return sum(notlar) / len(notlar)

for liste in [[70, 90], [], [80, 850]]:
    try:
        print(ortalama(liste))
    except ValueError as hata:
        print("Hata:", hata)
[[/py]]
<p>Uygun hazır tür çoğunlukla vardır: değer geçersizse <code>ValueError</code>, tip yanlışsa <code>TypeError</code> seçilir. İletide geçersiz değerin kendisinin de yazması hatanın bulunmasını kolaylaştırır.</p>
<h3>İstisnanın ilerleyişi</h3>
<p>Bir fonksiyonda oluşan istisna orada yakalanmazsa fonksiyon biter ve istisna, onu çağıran koda geçer. Orada da yakalanmazsa bir üst düzeye ilerler. Hiçbir düzeyde yakalanmayan istisna programı durdurur. Hata iletisinde alt alta görünen satırlar bu yoldur:</p>
[[py hata]]
def kareye_cevir(metin):
    return int(metin) ** 2

def kareleri_topla(metinler):
    return sum([kareye_cevir(m) for m in metinler])

print(kareleri_topla(["3", "4"]))
print(kareleri_topla(["3", "x"]))
[[/py]]
<p>Bu nedenle hata, oluştuğu yerde değil, ne yapılacağına karar verilebilen yerde yakalanır. <code>kareye_cevir</code> bozuk bir değerle karşılaşıldığında atlanacak mı, sorulacak mı bilemez; onu kullanan program bilir.</p>
<h3>Önceden denetlemek ya da yakalamak</h3>
<p>Aynı durum çoğu zaman iki yolla ele alınabilir. Sıfıra bölme, bölmeden önce <code>if b != 0:</code> ile önlenebilir ya da oluştuktan sonra yakalanabilir. Denetim basit ve kesinse <code>if</code> daha okunaklıdır. Bir metnin sayıya çevrilip çevrilemeyeceği ise kolayca denetlenemez: eksi işareti, ondalık nokta ve baştaki boşluklar ayrı ayrı düşünülmelidir. Bu durumda çevirmeyi deneyip hatayı yakalamak daha kısa ve güvenilirdir.</p>
<p>Dosyalarda da yakalama yeğlenir. Dosyanın var olduğu denetlendikten sonra, açılmasından önce başka bir program onu silebilir. Denetim ile kullanım arasındaki bu boşluk, açma işlemi <code>try</code> içinde yapıldığında ortadan kalkar.</p>
<h3>Yakalamanın sınırları</h3>
<p>Türü belirtilmeyen <code>except:</code> her hatayı yakalar. Aşağıdaki programda değişken adı yanlış yazılmıştır, ama program fiyatın hatalı olduğunu söyler:</p>
[[py]]
fiyat = "45"
try:
    print(int(fiyta) * 2)
except:
    print("fiyat hatalı")
[[/py]]
<p><code>except ValueError:</code> yazılsaydı <code>NameError</code> yakalanmaz, yanlış ad hata iletisinde görünürdü. Beklenmeyen bir hatanın programı durdurması, sonucun fark edilmeden yanlış çıkmasından iyidir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Bütün programı tek bir <code>try</code> bloğuna almak ve <code>except: pass</code> yazmak. <code>pass</code> hiçbir şey yapmayan bir deyimdir; hata görünmez olur, ama nedeni yerinde durur. <code>try</code> bloğu kısa tutulur ve yalnız beklenen tür yakalanır.</p></div>
'''),
('Uygulama: harcama dosyası', '''
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 9.1: Bozuk satırları atlayan toplam</span>
<p>Bir CSV dosyasında harcamalar tutulur. Elle yazılan bu dosyada bazı satırlar hatalıdır. Program geçerli tutarları toplar ve atlanan satırları numarasıyla bildirir:</p>
[[py]]
import csv
with open("harcama.csv", "w", newline="", encoding="utf-8") as dosya:
    dosya.write("simit,15\\nkitap,iki yüz\\ndefter,45.5\\nkalem\\n")

toplam = 0
with open("harcama.csv", newline="", encoding="utf-8") as dosya:
    for no, satir in enumerate(csv.reader(dosya), start=1):
        try:
            toplam += float(satir[1])
        except ValueError:
            print(f"Satır {no}: tutar sayı değil ({satir[1]})")
        except IndexError:
            print(f"Satır {no}: tutar yazılmamış")
print("Toplam:", toplam, "TL")
[[/py]]
<p><code>try</code> bloğu döngünün içindedir ve her satır için ayrı ayrı çalışır. Döngünün dışına alınsaydı ilk bozuk satırda okuma biter, <code>defter</code> toplama girmezdi. İki istisna türü, kullanıcıya iki farklı açıklama verilmesini sağlar.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 9.2: Türlere göre özet yazma</span>
<p>Bu program harcamaları türlerine göre toplar (Bölüm 8'deki sayma kalıbı) ve özeti yeni bir CSV dosyasına yazar:</p>
[[py]]
import csv
with open("harcama.csv", "w", newline="", encoding="utf-8") as dosya:
    dosya.write("tur,tutar\\nyemek,85\\nulaşım,30\\nyemek,60\\nulaşım,30\\n")

toplamlar = {}
with open("harcama.csv", newline="", encoding="utf-8") as dosya:
    for kayit in csv.DictReader(dosya):
        tur = kayit["tur"]
        toplamlar[tur] = toplamlar.get(tur, 0) + float(kayit["tutar"])

with open("ozet.csv", "w", newline="", encoding="utf-8") as dosya:
    yazici = csv.writer(dosya)
    yazici.writerow(["tur", "toplam"])
    for tur, toplam in toplamlar.items():
        yazici.writerow([tur, toplam])

with open("ozet.csv", encoding="utf-8") as dosya:
    print(dosya.read())
[[/py]]
<p>Kaynak dosya okunduktan sonra kapatılır, sonuç ayrı bir dosyaya yazılır. Okunan dosyanın üzerine yazmaktan kaçınmak, programda bir hata olduğunda asıl verinin yerinde kalmasını sağlar.</p></div>
'''),
('Özet', '''
<ul>
<li><code>open</code> dosyayı açar, <code>with</code> bloğun sonunda kapatır. Kip yazılmazsa dosya okumak için açılır.</li>
<li><code>"w"</code> var olan içeriği siler, <code>"a"</code> sona ekler. <code>write</code> satır sonu eklemez.</li>
<li><code>for satir in dosya</code> satırları sırayla verir; dosyanın son satırı dışında her satır <code>\\n</code> ile biter, son satırda bulunmayabilir.</li>
<li>Metin dosyalarında <code>encoding="utf-8"</code> açıkça yazılır.</li>
<li><code>csv.reader</code> satırları liste, <code>csv.DictReader</code> sözlük olarak verir. Değerler dizgidir.</li>
<li><code>except</code> yalnız belirtilen türü yakalar. <code>else</code> hata oluşmadığında, <code>finally</code> her durumda çalışır.</li>
<li><code>raise</code> geçersiz durumu bildirir. Yakalanmayan istisna, çağıran fonksiyonlara doğru ilerler.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki program bittiğinde dosyada ne bulunur?</p>[[py yalniz]]\nfor gun in ["Pzt", "Sal", "Çar"]:\n    with open("d.txt", "w", encoding="utf-8") as dosya:\n        dosya.write(gun)\n[[/py]]',
 '<p>Yalnız <code>Çar</code> bulunur. Dosya her adımda <code>"w"</code> kipiyle yeniden açıldığı için önceki içerik silinir. Üç günün de kalması için dosya döngüden önce bir kez açılır ya da <code>"a"</code> kipi kullanılır.</p>'),
('<p>Bir metin dosyasındaki boş olmayan satırların sayısı nasıl bulunur?</p>',
 '[[py]]\nwith open("siir.txt", "w", encoding="utf-8") as dosya:\n    dosya.write("birinci\\n\\nikinci\\n   \\nüçüncü\\n")\n\nsayi = 0\nwith open("siir.txt", encoding="utf-8") as dosya:\n    for satir in dosya:\n        if satir.strip():\n            sayi += 1\nprint(sayi)\n[[/py]]<p>Boş görünen satırda en az <code>\\n</code> bulunduğundan satırın kendisi boş dizgi değildir. <code>strip()</code> sonrasında kalan dizgi boşsa koşul yanlış sayılır.</p>'),
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\ntry:\n    d = {"a": 1}\n    print(d["a"])\n    print(d["b"])\n    print("bitti")\nexcept KeyError:\n    print("anahtar yok")\n[[/py]]',
 '<p>Önce <code>1</code>, sonra <code>anahtar yok</code> yazılır. Hatadan önceki satırın çıktısı kalır; hatadan sonraki <code>print("bitti")</code> satırına gelinmez.</p>'),
('<p>Yalnız 1 ile 12 arasındaki tam sayıları kabul eden, başka değerlerde istisna veren <code>ay_oku(metin)</code> fonksiyonu nasıl yazılır?</p>',
 '[[py]]\ndef ay_oku(metin):\n    ay = int(metin)\n    if not 1 <= ay <= 12:\n        raise ValueError(f"ay 1-12 arasında olmalı: {ay}")\n    return ay\n\nfor m in ["7", "13", "mayıs"]:\n    try:\n        print(ay_oku(m))\n    except ValueError as hata:\n        print("Hata:", hata)\n[[/py]]<p><code>int</code> sayı olmayan metinde zaten <code>ValueError</code> verir. Aralık denetimi de aynı türü kullandığından çağıran kodda tek <code>except</code> yeterlidir.</p>'),
('<p><code>except Exception:</code> bloğu <code>except ValueError:</code> bloğunun üstüne yazılırsa ne olur?</p>',
 '<p><code>Exception</code> neredeyse bütün hataların genel türüdür ve <code>ValueError</code> da ona dâhildir. Bloklara yukarıdan aşağıya bakıldığı için alttaki <code>except ValueError:</code> hiç çalışmaz. Özel türler üste, genel tür alta yazılır.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, “Input and Output”, <a href="https://docs.python.org/3/tutorial/inputoutput.html">docs.python.org/3/tutorial/inputoutput.html</a>.',
    'Python Software Foundation, <em>The Python Tutorial</em>, “Errors and Exceptions”, <a href="https://docs.python.org/3/tutorial/errors.html">docs.python.org/3/tutorial/errors.html</a>.',
    'Python Software Foundation, <em>csv — CSV File Reading and Writing</em>, <a href="https://docs.python.org/3/library/csv.html">docs.python.org/3/library/csv.html</a>.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

W, R, C, E, V = 'Dosyaya yazma', 'Dosyadan okuma', 'CSV dosyaları', 'Hata yakalama', 'Hata verme'
SORULAR = [
dict(tur='mc', konu=W, ad='Dosya Kipi', soru='<p class="dsq-q">Bir programın her çalıştığında aynı dosyanın sonuna bir satır eklemesi istenir. Hangi kip uygundur?</p>',
     sik=['<code>"r"</code>', '<code>"w"</code>', '<code>"a"</code>', '<code>"x"</code>'], dogru=2,
     neden='<code>"a"</code> var olan içeriği korur ve sona ekler. <code>"w"</code> içeriği siler, <code>"x"</code> dosya varsa hata verir, <code>"r"</code> yalnız okur.'),
dict(tur='klasik', konu=W, ad='with Neden Kullanılır?', soru='<p class="dsq-q"><code>with open(...)</code> yazımının, <code>open</code> ve <code>close</code> çağrılarını ayrı ayrı yazmaya göre üstünlüğü nedir?</p>',
     cevap='<p><code>with</code>, bloktan nasıl çıkılırsa çıkılsın dosyayı kapatır. <code>open</code> ile <code>close</code> arasında bir hata oluşursa <code>close</code> satırına gelinmez ve dosya açık kalır.</p><p>Kapanmayan dosyada son yazılanlar bellekte bekleyebilir ve dosyaya geçmeyebilir.</p>'),
dict(tur='kod', konu=W, ad='Dosyaya Sayı Yazma', soru='<p class="dsq-q">Program neden hata verir? Her puanın ayrı satırda durması için ne yazılmalıdır?</p>[[py hata]]\npuanlar = [70, 85]\nwith open("puan.txt", "w", encoding="utf-8") as dosya:\n    for puan in puanlar:\n        dosya.write(puan)\n[[/py]]',
     cevap='<p><code>write</code> yalnız dizgi kabul eder, sayıyı kendisi metne çevirmez. Satır sonu da eklemez. İkisi bir f-dizgisiyle sağlanır:</p><pre>dosya.write(f"{puan}\\n")</pre><p>Yalnız <code>str(puan)</code> yazılsaydı hata oluşmaz, ama dosyada <code>7085</code> bulunurdu.</p>'),
dict(tur='kod', konu=R, ad='İki Kez Okuma', soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nwith open("s.txt", "w", encoding="utf-8") as dosya:\n    dosya.write("ab\\ncd\\n")\nwith open("s.txt", encoding="utf-8") as dosya:\n    ilk = dosya.readline()\n    kalan = dosya.read()\n    son = dosya.read()\nprint(len(ilk), repr(kalan), repr(son))\n[[/py]]',
     cevap="<pre>3 'cd\\n' ''</pre><ul><li><code>readline</code> satır sonunu da verir: <code>a</code>, <code>b</code> ve <code>\\n</code> üç karakterdir.</li><li><code>read</code> kalınan yerden devam eder; ikinci çağrıda okunacak bir şey kalmamıştır.</li></ul>"),
dict(tur='klasik', konu=R, ad='Dosyada Sözcük Arama', soru='<p class="dsq-q">Bir metin dosyasında verilen sözcüğün geçtiği satırları, satır numarasıyla birlikte yazan <code>ara(ad, sozcuk)</code> fonksiyonu nasıl yazılır?</p>',
     cevap='[[py]]\ndef ara(ad, sozcuk):\n    with open(ad, encoding="utf-8") as dosya:\n        for no, satir in enumerate(dosya, start=1):\n            if sozcuk in satir:\n                print(f"{no}: {satir.strip()}")\n\nwith open("tarif.txt", "w", encoding="utf-8") as dosya:\n    dosya.write("iki yumurta\\nbir bardak süt\\nyarım bardak un\\n")\nara("tarif.txt", "bardak")\n[[/py]]<p><code>enumerate</code> dosyanın satırlarını numaralandırır. <code>strip</code> satır sonunu atar; atılmasaydı çıktıda araya boş satırlar girerdi.</p>'),
dict(tur='mc', konu=C, ad='CSV Değerleri', soru='<p class="dsq-q">Dosyadaki satır <code>Mert,70</code> ise <code>csv.reader</code> bu satırı nasıl verir?</p>',
     sik=['<code>["Mert", "70"]</code>', '<code>["Mert", 70]</code>', '<code>("Mert", 70)</code>', '<code>"Mert,70"</code>'], dogru=0,
     neden='Her satır bir liste, her değer bir dizgi olarak gelir. Hesap yapılacaksa <code>int</code> ya da <code>float</code> ile çevrilir.'),
dict(tur='klasik', konu=C, ad='split Yerine csv', soru='<p class="dsq-q">CSV satırlarını <code>satir.split(",")</code> ile bölmek hangi durumda yanlış sonuç verir?</p>',
     cevap='<p>Değerin içinde virgül varsa yanlış sonuç verir. <code>"Kaya, Deniz",55</code> satırı iki sütundan oluşur, ama <code>split</code> üç parça üretir ve tırnaklar da metinde kalır.</p><p><code>csv.reader</code> tırnak içindeki virgülü ayraç saymaz ve tırnakları kaldırır.</p>'),
dict(tur='kod', konu=C, ad='Sütun Adıyla Okuma', yan=True, soru='<p class="dsq-q"><code>csv.DictReader</code> dosya yerine satır listesi de alabilir. Programın çıktısı nedir?</p>[[py yalniz]]\nimport csv\nsatirlar = ["urun;adet", "çay;4", "su;10"]\ntoplam = 0\nfor k in csv.DictReader(satirlar,\n                        delimiter=";"):\n    print(k["urun"], k["adet"] * 2)\n    toplam += int(k["adet"])\nprint(toplam)\n[[/py]]',
     cevap='<pre>çay 44\nsu 1010\n14</pre><ul><li>İlk satır başlık sayılır, döngü iki kez döner.</li><li>Okunan <code>adet</code> bir dizgidir; <code>"4" * 2</code> dizgiyi yineler.</li><li><code>int</code> ile çevrilen değerler ise toplanabilir: 4 + 10 = 14.</li></ul>'),
dict(tur='iz', konu=E, ad='Hangi Satırlar Çalışır?', soru='<p class="dsq-q">Program sırayla neleri yazar?</p>',
     kod='[[iz]]\nx = 4\ntry:\n    y = x / 0  #: Sıfıra bölme bir istisna oluşturur.\n    print("A")\nexcept ZeroDivisionError:  #: Tür uyduğu için bu blok çalışır.\n    print("B")  #: Hata ele alındı.\nfinally:\n    print("C")  #: Bu satır hata olsa da olmasa da çalışır.\nprint("D")  #: Program olağan akışına döndü.\n[[/iz]]'),
dict(tur='mc', konu=E, ad='else Bloğu', soru='<p class="dsq-q"><code>try</code> yapısındaki <code>else</code> bloğu ne zaman çalışır?</p>',
     sik=['Hiçbir <code>except</code> uymadığında', '<code>try</code> hatasız tamamlandığında', 'Her durumda, en son sırada', 'Hata yakalandıktan hemen sonra'], dogru=1,
     neden='<code>else</code>, <code>try</code> bloğunda istisna oluşmadığında çalışır. Her durumda çalışan blok <code>finally</code>\'dir.'),
dict(tur='kod', konu=E, ad='Geniş Yakalama', yan=True, soru='<p class="dsq-q">Program <code>veri hatalı</code> yazar, oysa veri doğrudur. Asıl hata nedir ve neden görünmez?</p>[[py]]\nveri = ["3", "4"]\ntry:\n    t = 0\n    for v in veri:\n        t += int(v)\n    print(tolam)\nexcept:\n    print("veri hatalı")\n[[/py]]',
     cevap='<p>Son satırda <code>t</code> yerine tanımsız <code>tolam</code> adı yazılmıştır. Oluşan <code>NameError</code>, türü belirtilmeyen <code>except</code> tarafından yakalanır.</p><p><code>except ValueError:</code> yazılsaydı program durur, ileti yanlış adı ve satır numarasını gösterirdi.</p>'),
dict(tur='mc', konu=V, ad='raise Sonrası', soru='<p class="dsq-q">Bir fonksiyonda <code>raise ValueError("eksi")</code> satırı çalışırsa ne olur?</p>',
     sik=['Fonksiyon <code>"eksi"</code> dizgisini döndürür', 'İleti yazılır ve sonraki satıra geçilir', 'Fonksiyon <code>None</code> döndürerek biter', 'Fonksiyon biter, istisna çağırana geçer'], dogru=3,
     neden='<code>raise</code> sonrasındaki satırlar çalışmaz ve değer döndürülmez. İstisna, çağıran kodda yakalanana kadar ilerler.'),
dict(tur='kod', konu=V, ad='İstisna Nerede Yakalanır?', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\ndef ic(n):\n    if n < 0:\n        raise ValueError("eksi")\n    return n * 2\n\ndef dis(n):\n    s = ic(n)\n    print("dis:", s)\n\ntry:\n    dis(3)\n    dis(-1)\nexcept ValueError as h:\n    print("Hata:", h)\n[[/py]]',
     cevap='<pre>dis: 6\nHata: eksi</pre><p>İkinci çağrıda <code>ic</code> istisna verir. <code>dis</code> onu yakalamadığı için kendi <code>print</code> satırına gelmeden biter. İstisna, en dıştaki <code>try</code> yapısında yakalanır.</p>'),
dict(tur='klasik', konu=E, ad='try Döngünün Neresinde?', soru='<p class="dsq-q">Bin satırlık bir dosyada birkaç satır bozuktur. <code>try</code> yapısının döngünün içinde ya da dışında olması sonucu nasıl değiştirir?</p>',
     cevap='<p><strong>Dışında:</strong> İlk bozuk satırda döngü biter, sonraki satırlar hiç okunmaz.</p><p><strong>İçinde:</strong> Yalnız bozuk satır atlanır ve döngü sürer. Atlanan satırların yazdırılması, sonucun eksik veriden hesaplandığının görülmesini sağlar.</p>'),
]
