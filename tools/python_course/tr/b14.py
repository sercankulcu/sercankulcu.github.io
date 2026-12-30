OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 14 sunumu: pandas ile tablo okuma, süzme, gruplama ve birleştirme, eksik veri, Matplotlib ile grafik çizme.',
    'not': 'Python ile Programlama dersi Bölüm 14 ders notu: pandas tabloları, seçme, gruplama, eksik veri ve Matplotlib grafikleri; tarayıcıda çalışan örnekler.',
    'soru': 'Python ile Programlama dersi Bölüm 14 çalışma soruları: DataFrame, süzme, groupby, eksik veri ve grafik türü seçimi üzerine cevaplı çalışma soruları.',
}
KONULAR = ['DataFrame', 'Seçme ve süzme', 'Gruplama ve birleştirme', 'Eksik veri', 'Grafikler', 'Uygulama']

TABLO = '''import pandas as pd

df = pd.DataFrame({
    "sehir": ["Giresun", "Ankara", "Giresun", "İzmir", "Ankara"],
    "urun": ["fındık", "simit", "çay", "simit", "çay"],
    "adet": [12, 30, 25, 40, 10],
    "fiyat": [240, 15, 180, 15, 185],
})
'''
CSV = '''from pathlib import Path
import pandas as pd

Path("hava.csv").write_text("""gun,sehir,sicaklik,yagis
Pzt,Giresun,14,8.5
Sal,Giresun,12,15.0
Çar,Giresun,,3.2
Pzt,Ankara,6,0.0
Sal,Ankara,4,1.5
Çar,Ankara,9,0.0
""", encoding="utf8")
'''

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Tablo okuma</strong><p>CSV dosyasını DataFrame'e almak ve ilk incelemesini yapmak.</p></div>
  <div class="ds-deck__card"><strong>Seçme ve gruplama</strong><p>Satır ve sütun seçmek, koşulla süzmek, gruplara göre özetlemek, tabloları birleştirmek.</p></div>
  <div class="ds-deck__card"><strong>Eksik veri</strong><p>Boş değerleri bulmak, silmenin ve doldurmanın etkisini değerlendirmek.</p></div>
  <div class="ds-deck__card"><strong>Grafik</strong><p>Veriye uygun grafik türünü seçmek ve Matplotlib ile çizmek.</p></div>
</div>'''),
('DataFrame', 'pandas ve Matplotlib', '', '''
<ul>
  <li><strong>pandas</strong>, satır ve sütunlardan oluşan tablolarla çalışmak için kullanılır.</li>
  <li><strong>Matplotlib</strong>, verinin grafiğini çizer.</li>
  <li>İkisi de NumPy üzerine kuruludur ve ayrıca kurulur: <code>pip install pandas matplotlib</code></li>
</ul>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Kavram</th><th>Anlamı</th></tr></thead>
  <tbody>
    <tr><td><strong>DataFrame</strong></td><td>Sütunları adlandırılmış iki boyutlu tablo</td></tr>
    <tr><td><strong>Series</strong></td><td>Tek bir sütun; aynı tipte değerler ve bir dizin</td></tr>
    <tr><td><strong>Dizin</strong> (index)</td><td>Satırların etiketleri; verilmezse 0, 1, 2, …</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Yaygın kısaltmalar: <code>import pandas as pd</code>, <code>import matplotlib.pyplot as plt</code></div>'''),
('DataFrame', 'Sözlükten Tablo Oluşturma', '', '[[py]]\n' + TABLO + '''print(df)
print(df.shape)
[[/py]]
<ul style="margin-top:8px">
  <li>Sözlüğün anahtarları sütun adı, listeler sütunların değerleridir.</li>
  <li>En soldaki 0–4 sayıları dizindir; veri değildir.</li>
</ul>'''),
('DataFrame', 'CSV Okuma ve İlk İnceleme', '', '''
<pre class="is-tight">gun,sehir,sicaklik,yagis
Pzt,Giresun,14,8.5
Sal,Giresun,12,15.0
Çar,Giresun,,3.2</pre>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Komut</th><th>Gösterdiği</th></tr></thead>
  <tbody>
    <tr><td><code>df = pd.read_csv("hava.csv")</code></td><td>Dosyayı okur, tabloyu oluşturur</td></tr>
    <tr><td><code>df.head(3)</code></td><td>İlk üç satır</td></tr>
    <tr><td><code>df.shape</code></td><td>Satır ve sütun sayısı</td></tr>
    <tr><td><code>df.dtypes</code></td><td>Her sütunun veri tipi</td></tr>
    <tr><td><code>df.describe()</code></td><td>Sayısal sütunların ortalaması, en küçük ve en büyük değeri</td></tr>
    <tr><td><code>df.isna().sum()</code></td><td>Her sütundaki eksik değer sayısı</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Veriyle çalışmaya başlamadan önce bu denetimler yapılır. Sayı olması gereken bir sütunun tipi <code>object</code> ya da <code>str</code> ise dosyada metin vardır.</div>'''),
('Seçme ve süzme', 'Sütun Seçme ve Yeni Sütun', '', '[[py]]\n' + TABLO + '''df["tutar"] = df["adet"] * df["fiyat"]
print(df[["sehir", "tutar"]])
print(df["tutar"].sum())
[[/py]]
<ul style="margin-top:8px">
  <li><code>df["adet"]</code> tek sütun (Series), <code>df[["sehir", "tutar"]]</code> birkaç sütun (DataFrame) verir.</li>
  <li>Hesap NumPy dizilerindeki gibi bütün sütuna uygulanır.</li>
</ul>'''),
('Seçme ve süzme', 'Koşulla Süzme ve Sıralama', '', '[[py]]\n' + TABLO + '''print(df[df["adet"] > 20])
print(df.sort_values("fiyat", ascending=False).head(2))
[[/py]]
<ul style="margin-top:8px">
  <li>Süzme, Bölüm 13'teki maskeyle aynıdır. Koşullar <code>&amp;</code> ve <code>|</code> ile birleştirilir.</li>
  <li>Süzülen satırlar eski dizin numaralarını korur.</li>
</ul>'''),
('Seçme ve süzme', 'loc ve iloc', '', '[[py]]\n' + TABLO + '''print(df.loc[df["urun"] == "simit", "adet"])
print(df.iloc[0, 2], df.iloc[-1, 0])
[[/py]]
<ul style="margin-top:8px">
  <li><code>loc[satır, sütun]</code> etiket ya da maske ile seçer.</li>
  <li><code>iloc[satır, sütun]</code> sıra numarasıyla seçer.</li>
  <li>Değer değiştirirken tek bir <code>loc</code> kullanılır: <code>df.loc[maske, "adet"] = 0</code></li>
</ul>'''),
('Gruplama ve birleştirme', 'groupby Nasıl Çalışır?', '', '''
<div class="ds-deck__figure">[[akis]]Ayır / sehir değerine göre > Uygula / her gruba sum > Birleştir / tek tablo[[/akis]]</div>
[[py]]
''' + TABLO + '''print(df.groupby("sehir")["adet"].sum())
[[/py]]'''),
('Gruplama ve birleştirme', 'Birkaç Özet Birlikte', '', '[[py]]\n' + TABLO + '''print(df.groupby("urun").agg(
    satis=("adet", "sum"),
    ortalama_fiyat=("fiyat", "mean"),
))
[[/py]]
<ul style="margin-top:8px">
  <li><code>agg</code> içinde yeni sütunun adı, kaynağı ve özet fonksiyonu yazılır.</li>
  <li><code>value_counts</code> her değerin kaç kez geçtiğini sayar.</li>
</ul>'''),
('Gruplama ve birleştirme', 'İki Tabloyu Birleştirme', '', '''
[[py]]
import pandas as pd

satis = pd.DataFrame({
    "sehir": ["Giresun", "Ankara", "Giresun", "İzmir"],
    "adet": [12, 30, 25, 40]})
sube = pd.DataFrame({
    "sehir": ["Giresun", "Ankara"],
    "sorumlu": ["Zeynep", "Deniz"]})
print(satis.merge(sube, on="sehir", how="left"))
[[/py]]
<ul style="margin-top:8px">
  <li><code>on</code> iki tablodaki ortak sütundur. Aynı şehrin satırları eşleştirilir.</li>
  <li><code>how="left"</code> soldaki tablonun bütün satırlarını tutar; karşılığı olmayan yere <code>NaN</code> yazılır.</li>
  <li><code>how</code> verilmezse yalnız iki tabloda da bulunan şehirler kalır, İzmir satırı sonuçta yer almaz.</li>
</ul>'''),
('Eksik veri', 'Boş Değerler', '', '''
[[py]]
import pandas as pd

s = pd.Series([14.0, 12.0, None, 6.0])
print(s.isna().sum(), "eksik değer")
print(s.mean())
print(s.fillna(0).mean())
print(len(s.dropna()))
[[/py]]
<ul style="margin-top:12px">
  <li>Eksik değer <code>NaN</code> ile gösterilir. <code>mean</code> ve <code>sum</code> onu hesaba katmaz.</li>
  <li><code>fillna</code> verilen değerle doldurur, <code>dropna</code> eksik olanları çıkarır.</li>
  <li>Sıfırla doldurmak ortalamayı 10,7'den 8'e düşürdü: ölçülmemiş sıcaklık, 0 derece demek değildir.</li>
</ul>'''),
('Grafikler', 'Hangi Veri İçin Hangi Grafik?', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Soru</th><th>Grafik</th><th>Komut</th></tr></thead>
  <tbody>
    <tr><td>Zamanla nasıl değişti?</td><td>Çizgi</td><td><code>ax.plot(x, y)</code></td></tr>
    <tr><td>Hangi grup daha büyük?</td><td>Sütun</td><td><code>ax.bar(ad, deger)</code></td></tr>
    <tr><td>İki büyüklük ilişkili mi?</td><td>Dağılım</td><td><code>ax.scatter(x, y)</code></td></tr>
    <tr><td>Değerler nasıl dağılıyor?</td><td>Histogram</td><td><code>ax.hist(x, bins=20)</code></td></tr>
  </tbody>
</table>
<ul style="margin-top:14px">
  <li>Her grafikte başlık ve birimleriyle birlikte eksen adları bulunur.</li>
  <li>Sütun grafiğinde dikey eksen 0'dan başlar; başlamazsa küçük farklar büyük görünür.</li>
</ul>'''),
('Grafikler', 'Çizgi Grafik', '', '''
[[py yan grafik="Ocak-Haziran arası Giresun ve Ankara için iki çizgi; Ankara kışın daha soğuk, haziranda daha sıcak."]]
import matplotlib.pyplot as plt

ay = ["Oca", "Şub", "Mar",
      "Nis", "May", "Haz"]
giresun = [7, 7, 8, 12, 16, 20]
ankara = [1, 2, 6, 11, 16, 21]

fig, ax = plt.subplots()
ax.plot(ay, giresun, marker="o",
        label="Giresun")
ax.plot(ay, ankara, marker="s",
        label="Ankara")
ax.set_ylabel("Sıcaklık (°C)")
ax.set_title("Örnek veri")
ax.legend()
plt.show()
[[/py]]
<ul style="margin-top:12px">
  <li><code>fig</code> bütün resim, <code>ax</code> çizimin yapıldığı alandır.</li>
  <li><code>label</code> ile verilen adlar <code>legend</code> kutusunda görünür. <code>marker</code> noktaların işaretidir.</li>
</ul>'''),
('Grafikler', 'Dağılım Grafiği', '', '''
[[py yan grafik="Çalışma saati arttıkça not yükseliyor; noktalar yukarı doğru uzanan geniş bir şerit oluşturuyor."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(5)
saat = rng.uniform(0, 10, 60)
hata = rng.normal(0, 8, 60)
puan = 40 + 5 * saat + hata
fig, ax = plt.subplots()
ax.scatter(saat, puan)
ax.set_title("Örnek veri")
ax.set_xlabel("Çalışma (saat)")
ax.set_ylabel("Not")
plt.show()
r = np.corrcoef(saat, puan)
print(round(r[0, 1], 2))
[[/py]]
<ul style="margin-top:12px">
  <li>Her nokta bir öğrencidir; veri rastgele sayılarla üretilmiştir.</li>
  <li>Korelasyon katsayısı (<code>r[0, 1]</code>) doğrusal ilişkinin gücünü −1 ile 1 arasında ölçer. İlişkinin nedenini göstermez.</li>
</ul>'''),
('Grafikler', 'Histogram ve Dosyaya Kaydetme', '', '''
[[py yan grafik="500 kişinin boyu; çan biçimli dağılım, en yüksek sütunlar 170 ve 175 cm dolayında."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(3)
boy = rng.normal(170, 8, 500)

fig, ax = plt.subplots()
ax.hist(boy, bins=20,
        edgecolor="white")
ax.set_xlabel("Boy (cm)")
ax.set_ylabel("Kişi sayısı")
ax.set_title("Örnek veri")
fig.savefig("boy.png")
plt.show()
[[/py]]
<ul style="margin-top:12px">
  <li>Değerler <code>bins</code> kadar eşit aralığa bölünür; sütunun yüksekliği o aralıktaki değer sayısıdır.</li>
  <li><code>savefig</code> grafiği dosyaya yazar ve <code>show</code> satırından önce gelir.</li>
</ul>'''),
('Uygulama', 'Baştan Sona Bir Analiz', '', '''
<div class="ds-deck__figure">[[akis]]Oku / read_csv > Denetle / isna, dtypes > Düzelt / dropna, fillna > Özetle / groupby > Çiz / bar[[/akis]]</div>
[[py yan grafik="Şehirlere göre toplam yağış: Giresun 26,7 mm, Ankara 1,5 mm."]]
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "sehir": ["Giresun"] * 3
             + ["Ankara"] * 3,
    "yagis": [8.5, 15.0, 3.2,
              0.0, 1.5, 0.0]})
t = df.groupby("sehir")["yagis"].sum()
fig, ax = plt.subplots()
ax.bar(t.index, t.values)
ax.set_ylabel("Yağış (mm)")
ax.set_title("Üç günlük yağış")
plt.show()
[[/py]]
<ul style="margin-top:8px">
  <li>Yağış sütununda eksik değer yoktur; bu analizde hiçbir satır silinmez.</li>
  <li><code>t.index</code> şehir adlarını, <code>t.values</code> toplamları verir.</li>
</ul>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>DataFrame, sütunları adlandırılmış bir tablodur; her sütunu bir Series'tir.</li>
  <li>Dosya okunduktan sonra biçim, veri tipleri ve eksik değerler denetlenir.</li>
  <li>Maske satır süzer; <code>loc</code> etiketle, <code>iloc</code> sıra numarasıyla seçer.</li>
  <li><code>groupby</code> satırları ayırır, her gruba özet uygular ve sonuçları birleştirir.</li>
  <li><code>merge</code> iki tabloyu ortak bir sütuna göre birleştirir.</li>
  <li>Eksik değerin silinmesi de doldurulması da sonucu etkiler; yapılan seçim belirtilir.</li>
  <li>Grafik türünü sorulan soru belirler.</li>
</ul>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>pandas geliştiricileri, <em>10 minutes to pandas</em>, pandas.pydata.org/docs.</li>
  <li>Matplotlib geliştiricileri, <em>Quick start guide</em>, matplotlib.org/stable.</li>
  <li>W. McKinney, <em>Python for Data Analysis</em>, 3. baskı, O'Reilly, 2022.</li>
</ul>'''),
]

GIRIS = 'Dersin son bölümünde önceki konular gerçek bir iş üzerinde bir araya gelir: bir dosyadaki veriyi okumak, düzeltmek, özetlemek ve grafiğini çizmek. Tablolar için pandas, grafikler için Matplotlib kullanılır. Bölümün sonunda küçük bir veri kümesi baştan sona çözümlenir. Örnekler web sayfasında çalıştırıldığında önce bu iki kütüphane indirilir; bu nedenle ilk sonuç önceki bölümlerdekinden geç gelir.'
CIKTILAR = [
    ('Tablo okuma', 'CSV dosyasını DataFrame\'e almak; biçimini, veri tiplerini ve eksik değerlerini denetlemek.'),
    ('Seçme ve gruplama', 'Satır ve sütun seçmek, koşulla süzmek, <code>groupby</code> ile gruplara göre özetlemek, <code>merge</code> ile iki tabloyu birleştirmek.'),
    ('Eksik veri', 'Eksik değerleri bulmak, silmenin ve doldurmanın sonuca etkisini açıklamak.'),
    ('Grafik', 'Soruya uygun grafik türünü seçmek, Matplotlib ile okunaklı bir grafik çizmek ve dosyaya kaydetmek.'),
]
NOT = [
('pandas ile tablolar', '''
<h3>DataFrame ve Series</h3>
<p>NumPy dizisinin bütün öğeleri aynı tiptedir. Günlük veride ise bir sütunda ad, ötekinde tarih, bir başkasında sayı bulunur. pandas bu tür tablolar için geliştirilmiştir. Python ile birlikte gelmez; Matplotlib ile birlikte <code>pip install pandas matplotlib</code> komutuyla kurulur.</p>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 14.1</span>
<p><strong>DataFrame</strong>, sütunları adlandırılmış iki boyutlu bir tablodur. Her sütunu bir <strong>Series</strong>'tir. Satırların etiketlerine <strong>dizin</strong> (<span lang="en">index</span>) denir.</p></div>
<p>Küçük bir tablo sözlükten oluşturulabilir. Anahtarlar sütun adı, listeler sütunun değerleri olur:</p>
[[py]]
''' + TABLO + '''print(df)
print(df.shape)
[[/py]]
<p>Soldaki 0–4 sayıları verinin parçası değil, dizindir. Dizin verilmediğinde pandas satırları sıfırdan başlayarak numaralandırır.</p>
<h3>CSV dosyası okuma</h3>
<p>Bölüm 9'da CSV dosyaları <code>csv</code> modülüyle satır satır okunmuş, sayılar elle dönüştürülmüştü. <code>read_csv</code> bu işi tek çağrıda yapar: ilk satırı sütun adı kabul eder, sayısal sütunları tanır. Aşağıdaki program önce küçük bir dosya yazar, sonra onu okur.</p>
[[py]]
''' + CSV + '''
df = pd.read_csv("hava.csv")
print(df.head(3))
print(df.dtypes)
[[/py]]
<p>Üç çift tırnak, birkaç satıra yayılan bir dizgi yazmayı sağlar; dosyanın bütün satırları bu dizgidedir. Çarşamba günü Giresun'da sıcaklık ölçülmemiştir. Boş alan <code>NaN</code> (<span lang="en">not a number</span>) olarak okunur. <code>NaN</code> bir ondalıklı sayı değeri olduğu için sıcaklık sütununun tamamı <code>float64</code> olmuştur; 14 yerine 14.0 yazılması bundandır.</p>
<p>Metin sütunlarının tipi <code>object</code>, pandas 3 ve sonrasında ise <code>str</code> olarak görünür. Sayı olması beklenen bir sütunun tipi bunlardan biriyse dosyada sayıya çevrilemeyen bir değer vardır. Türkiye'de hazırlanan dosyalarda bunun sık görülen nedeni ondalık virgülüdür. Alanları noktalı virgülle ayrılmış böyle dosyalar <code>pd.read_csv(ad, sep=";", decimal=",")</code> ile okunur.</p>
<h3>İlk inceleme</h3>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 14.1: Yeni bir tabloda ilk bakılacaklar.</caption>
<thead><tr><th scope="col">Komut</th><th scope="col">Gösterdiği</th></tr></thead><tbody>
<tr><th scope="row"><code>df.shape</code></th><td>Satır ve sütun sayısı</td></tr>
<tr><th scope="row"><code>df.head()</code></th><td>İlk beş satır</td></tr>
<tr><th scope="row"><code>df.dtypes</code></th><td>Sütunların veri tipleri</td></tr>
<tr><th scope="row"><code>df.isna().sum()</code></th><td>Her sütundaki eksik değer sayısı</td></tr>
<tr><th scope="row"><code>df.describe()</code></th><td>Sayısal sütunların özeti</td></tr>
<tr><th scope="row"><code>df["sehir"].unique()</code></th><td>Sütundaki farklı değerler</td></tr>
</tbody></table></div>
<p><code>isna</code> her hücre için <code>True</code> ya da <code>False</code> üretir. Ardından gelen <code>sum</code>, maskelerdeki gibi <code>True</code> değerlerini sütun sütun sayar.</p>
<p>Bu denetimler birkaç saniye sürer ve hataları erken gösterir. <code>describe</code> çıktısında en büyük yaşın 340 görünmesi ya da <code>unique</code> sonucunda hem "Ankara" hem "ankara" bulunması, verinin düzeltilmesi gerektiğini gösterir.</p>
<p><code>describe</code> çıktısındaki standart sapma (<code>std</code>), NumPy'nin bulduğu değerden biraz büyüktür. pandas kareler toplamını n − 1'e, NumPy ise varsayılan olarak n'ye böler.</p>
'''),
('Seçme, süzme ve sıralama', '''
<h3>Sütunlar</h3>
<p>Köşeli ayraç içinde sütun adı yazıldığında o sütun Series olarak alınır. Birkaç sütun için ad listesi verilir ve sonuç yine DataFrame olur. Var olmayan bir ada atama yapmak yeni sütun ekler:</p>
[[py]]
''' + TABLO + '''df["tutar"] = df["adet"] * df["fiyat"]
print(df[["sehir", "tutar"]])
print("Toplam:", df["tutar"].sum())
[[/py]]
<h3>Satırlar</h3>
<p>Süzme, NumPy maskeleriyle aynı biçimde yapılır. Karşılaştırma her satır için bir doğruluk değeri üretir ve yalnız <code>True</code> olan satırlar alınır:</p>
[[py]]
''' + TABLO + '''print(df[df["adet"] > 20])
print(df[(df["sehir"] == "Ankara") & (df["urun"] == "çay")])
[[/py]]
<p>Süzülen satırların dizin numaraları değişmez. 0'dan başlayan yeni numaralar istenirse <code>reset_index(drop=True)</code> kullanılır.</p>
<p><code>loc</code> satır ve sütunu birlikte seçer; satır için maske ya da etiket, sütun için ad verilir. <code>iloc</code> aynı işi sıra numarasıyla yapar. Dilimlerde de bir fark vardır: <code>df.iloc[0:2]</code> ilk iki satırı alır, <code>df.loc[0:2]</code> ise bitiş etiketini de kattığı için 0, 1 ve 2 etiketli üç satırı alır. <code>sort_values</code> bir sütuna göre sıralanmış yeni bir tablo döndürür:</p>
[[py]]
''' + TABLO + '''print(df.loc[df["urun"] == "simit", "adet"])
print(df.iloc[0, 2])
print(df.sort_values("fiyat", ascending=False).head(2))
[[/py]]
<p>İlk sonuç tek sütun seçildiği için bir Series'tir. Solda dizin, sağda değerler yazılır; en alttaki satır sütunun adını ve veri tipini gösterir.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Süzülmüş tabloya zincirleme atama yapmak: <code>df[df["adet"] &gt; 20]["fiyat"] = 0</code>. İlk köşeli ayraç yeni bir tablo üretir, atama bu geçici tabloya yapılır ve asıl tablo değişmez. Doğrusu tek adımda yazmaktır: <code>df.loc[df["adet"] &gt; 20, "fiyat"] = 0</code>.</p></div>
'''),
('Gruplama ve birleştirme', '''
<h3>Gruplara göre özetleme</h3>
<p>Veri analizindeki soruların çoğunda "her … için" ifadesi geçer: her şehir için toplam satış, her sınıf için ortalama not. <code>groupby</code> bu işi üç adımda yapar. Satırları verilen sütunun değerlerine göre ayırır, her gruba bir özet uygular ve sonuçları tek bir tabloda birleştirir.</p>
<figure class="nt-fig">[[akis]]Ayır / sehir değerine göre > Uygula / her gruba sum > Birleştir / tek tablo[[/akis]]<figcaption>Şekil 14.1: Gruplamanın üç adımı.</figcaption></figure>
[[py]]
''' + TABLO + '''print(df.groupby("sehir")["adet"].sum())
[[/py]]
<p>Sonuç bir Series'tir ve şehir adları dizin olmuştur; gruplar bu adlara göre sıralanır. Aynı iş Bölüm 8'de sözlükle, her satırda anahtarın değeri artırılarak yapılmıştı.</p>
<p>Bir grup için birden çok özet gerekiyorsa <code>agg</code> kullanılır. Her argümanın adı yeni sütunun adıdır; değeri, kaynak sütun ile özet fonksiyonundan oluşan bir demettir.</p>
[[py]]
''' + TABLO + '''ozet = df.groupby("urun").agg(
    satis=("adet", "sum"),
    ortalama_fiyat=("fiyat", "mean"),
)
print(ozet)
print(df["sehir"].value_counts())
[[/py]]
<p><code>value_counts</code> bir sütundaki değerleri sayar ve çoktan aza sıralar. Veriyi tanımak için ilk kullanılan komutlardan biridir.</p>
<h3>İki tabloyu birleştirme</h3>
<p>Veriler çoğu zaman birden çok tabloda durur: satışlar bir dosyada, şube bilgileri başka bir dosyadadır. <code>merge</code>, iki tablonun satırlarını ortak bir sütundaki değerlere göre eşleştirir:</p>
[[py]]
import pandas as pd

satis = pd.DataFrame({
    "sehir": ["Giresun", "Ankara", "Giresun", "İzmir"],
    "adet": [12, 30, 25, 40]})
sube = pd.DataFrame({
    "sehir": ["Giresun", "Ankara"],
    "sorumlu": ["Zeynep", "Deniz"]})
print(satis.merge(sube, on="sehir", how="left"))
print(len(satis.merge(sube, on="sehir")), "satır")
[[/py]]
<p>Giresun'un sorumlusu iki satış satırına da yazılmıştır. İzmir şube tablosunda bulunmaz. <code>how="left"</code> soldaki tablonun bütün satırlarını tuttuğu için İzmir satırı kalmış, sorumlu sütununa <code>NaN</code> yazılmıştır. Bu seçenek verilmediğinde yalnız iki tabloda da bulunan şehirler alınır ve satır sayısı 3'e iner. Birleştirmeden önceki ve sonraki satır sayısını karşılaştırmak, sessizce kaybolan satırları ortaya çıkarır.</p>
'''),
('Eksik veri', '''
<p>Gerçek verilerde boş alan sık görülür: algılayıcı bozulmuş, soru yanıtsız bırakılmış ya da kayıt silinmiş olabilir. pandas bu değerleri <code>NaN</code> ile gösterir ve özet fonksiyonlarında hesaba katmaz.</p>
[[py]]
import pandas as pd

s = pd.Series([14.0, 12.0, None, 6.0])
print(s.isna().sum(), "eksik değer")
print("Eksikler atlanınca  :", round(s.mean(), 2))
print("Sıfırla doldurulunca:", s.fillna(0).mean())
print("Kalan ölçüm sayısı  :", len(s.dropna()))
[[/py]]
<p>İki ortalama arasındaki fark, yapılan seçimin sonucu nasıl değiştirdiğini gösterir. Ölçülmemiş bir sıcaklığı 0 saymak yanlıştır, çünkü 0 derece de geçerli bir ölçümdür. Buna karşılık satış kaydında boş bırakılmış iade sayısı gerçekten sıfır anlamına gelebilir. Doğru yöntem verinin nasıl toplandığına bağlıdır:</p>
<ul>
<li>Az sayıda satır eksikse ve eksiklik rastgeleyse satırlar <code>dropna</code> ile çıkarılabilir.</li>
<li>Boşluğun anlamı biliniyorsa <code>fillna</code> ile uygun değer yazılır.</li>
<li>Eksiklik belirli bir grupta toplanıyorsa, satırları silmek o grubun sonuçtaki payını azaltır. Bu durum raporda belirtilmelidir.</li>
</ul>
<p>Eşitlik denetimi <code>NaN</code> için çalışmaz; <code>NaN == NaN</code> sonucu <code>False</code>'tur. Bu nedenle eksik değerler her zaman <code>isna</code> ile aranır.</p>
'''),
('Matplotlib ile grafik', '''
<h3>Çizgi grafik</h3>
<p>Matplotlib'de <code>plt.subplots()</code> iki nesne döndürür: <code>fig</code> bütün resimdir, <code>ax</code> ise eksenleriyle birlikte çizim alanıdır. Çizim ve yazılar <code>ax</code> üzerinden eklenir. Aşağıdaki değerler gerçek ölçüm değil, örnek veridir.</p>
[[py grafik="Ocak-Haziran arası Giresun ve Ankara için iki çizgi; Ankara kışın daha soğuk, haziranda daha sıcak."]]
import matplotlib.pyplot as plt

ay = ["Oca", "Şub", "Mar", "Nis", "May", "Haz"]
giresun = [7, 7, 8, 12, 16, 20]
ankara = [1, 2, 6, 11, 16, 21]

fig, ax = plt.subplots()
ax.plot(ay, giresun, marker="o", label="Giresun")
ax.plot(ay, ankara, marker="s", label="Ankara")
ax.set_ylabel("Sıcaklık (°C)")
ax.set_title("Aylık ortalama sıcaklık (örnek veri)")
ax.legend()
plt.show()
[[/py]]
<p>Her <code>plot</code> çağrısı bir çizgi ekler. İlk liste yatay, ikinci liste dikey eksendeki değerlerdir. <code>marker</code> noktaların işaretini seçer: <code>"o"</code> daire, <code>"s"</code> karedir. <code>label</code> ile verilen adlar, <code>legend</code> çağrısının eklediği açıklama kutusunda görünür.</p>
<p>Program bilgisayarda çalıştırıldığında <code>plt.show()</code> grafiği bir pencerede açar. <code>fig.savefig("sicaklik.png")</code> ise dosyaya kaydeder; bu satır <code>show</code> satırından önce yazılmalıdır.</p>
<h3>Grafik türünü seçme</h3>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 14.2: Soruya göre grafik türü.</caption>
<thead><tr><th scope="col">Soru</th><th scope="col">Grafik</th><th scope="col">Komut</th></tr></thead><tbody>
<tr><th scope="row">Zamanla nasıl değişti?</th><td>Çizgi</td><td><code>ax.plot(x, y)</code></td></tr>
<tr><th scope="row">Hangi grup daha büyük?</th><td>Sütun</td><td><code>ax.bar(ad, deger)</code></td></tr>
<tr><th scope="row">İki büyüklük arasında ilişki var mı?</th><td>Dağılım</td><td><code>ax.scatter(x, y)</code></td></tr>
<tr><th scope="row">Değerler nasıl dağılıyor?</th><td>Histogram</td><td><code>ax.hist(x, bins=20)</code></td></tr>
</tbody></table></div>
<p>Çizgi, noktalar arasında bir süreklilik bulunduğunu düşündürür. Bu yüzden şehirler gibi sıralı olmayan gruplar çizgiyle birleştirilmez, sütunla gösterilir.</p>
<h3>Dağılım grafiği</h3>
[[py grafik="Çalışma saati arttıkça not yükseliyor; noktalar yukarı doğru uzanan geniş bir şerit oluşturuyor."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(5)
saat = rng.uniform(0, 10, 60)
puan = 40 + 5 * saat + rng.normal(0, 8, 60)

fig, ax = plt.subplots()
ax.scatter(saat, puan)
ax.set_xlabel("Çalışma süresi (saat)")
ax.set_ylabel("Not")
ax.set_title("Çalışma süresi ve not (örnek veri)")
plt.show()
print("Korelasyon:", round(np.corrcoef(saat, puan)[0, 1], 2))
[[/py]]
<p>Her nokta bir öğrencidir ve veri rastgele sayılarla üretilmiştir: <code>uniform(0, 10, 60)</code> 0 ile 10 arasında 60 sayı verir, <code>normal</code> ile eklenen sapmalar da noktaları bir doğrunun çevresine dağıtır.</p>
<p><strong>Korelasyon katsayısı</strong> −1 ile 1 arasındadır ve doğrusal ilişkinin gücünü ölçer. Biri artarken öteki de artıyorsa katsayı artı, öteki azalıyorsa eksi olur; 0'a yakın değer doğrusal bir ilişki bulunmadığını gösterir. <code>np.corrcoef</code> 2 satır ve 2 sütunlu bir dizi döndürür; iki büyüklük arasındaki katsayı bu dizinin <code>[0, 1]</code> öğesidir. Yüksek korelasyon, bir büyüklüğün ötekine neden olduğunu göstermez; ikisini birden etkileyen üçüncü bir neden bulunabilir.</p>
<h3>Histogram</h3>
<p>Histogram, tek bir sayısal büyüklüğün değerlerinin nasıl dağıldığını gösterir. Değerler eşit genişlikte aralıklara bölünür ve her aralıktaki değerler sayılır. Aşağıda 500 kişinin boyu rastgele sayılarla üretilmiştir:</p>
[[py grafik="500 kişinin boyu; çan biçimli dağılım, en yüksek sütunlar 170 ve 175 cm dolayında."]]
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(3)
boy = rng.normal(170, 8, 500)

fig, ax = plt.subplots()
ax.hist(boy, bins=20, edgecolor="white")
ax.set_xlabel("Boy (cm)")
ax.set_ylabel("Kişi sayısı")
ax.set_title("500 kişinin boyu (örnek veri)")
fig.savefig("boy.png")
plt.show()
[[/py]]
<p>Aralık sayısı <code>bins</code> ile verilir. Az aralık ayrıntıyı gizler, çok aralık ise rastlantısal iniş çıkışları öne çıkarır; bu yüzden birkaç değer denenir. Sütun grafiğinde her sütun ayrı bir grubu gösterir ve sütunlar arasında boşluk bulunur. Histogramda ise yatay eksen sayısaldır, aralıklar birbirini izler.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Eksenleri adsız ve birimsiz bırakmak. Grafiği çizen kişi 20 sayısının derece mi, milimetre mi olduğunu bilir; okuyan bilemez. Sütun grafiğinde dikey ekseni sıfırdan başlatmamak da küçük farkları büyük gösterir.</p></div>
'''),
('Uygulama: hava durumu verisi', '''
<p>Bölümün başındaki hava durumu dosyası bu kez baştan sona incelenir. İki soru vardır: hangi şehir daha çok yağış almıştır ve ortalama sıcaklıklar nedir?</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 14.1: Oku ve denetle</span>
[[py]]
''' + CSV + '''
df = pd.read_csv("hava.csv")
print(df.shape)
print(df.isna().sum())
[[/py]]
<p>Altı satırın birinde sıcaklık eksiktir. Yağış sütunu tamdır. Eksik satır tamamen silinirse Giresun'un 3,2 mm'lik yağışı da kaybolur; bu nedenle satır silinmez, sıcaklık ortalaması eldeki iki ölçümle hesaplanır.</p></div>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 14.2: Özetle ve çiz</span>
[[py grafik="Şehirlere göre toplam yağış: Giresun 26,7 mm, Ankara 1,5 mm."]]
''' + CSV.replace('import pandas as pd', 'import matplotlib.pyplot as plt\nimport pandas as pd') + '''
df = pd.read_csv("hava.csv")
ozet = df.groupby("sehir").agg(
    olcum=("sicaklik", "count"),
    sicaklik=("sicaklik", "mean"),
    yagis=("yagis", "sum"),
)
ozet = ozet.sort_values("yagis", ascending=False)
print(ozet.round(1))

fig, ax = plt.subplots()
ax.bar(ozet.index, ozet["yagis"])
ax.set_ylabel("Üç günlük yağış (mm)")
ax.set_title("Şehirlere göre yağış")
plt.show()
[[/py]]
<p>Gruplamadan sonra şehir adları dizinde bulunduğu için sütunların adları <code>ozet.index</code> ile alınmıştır. <code>count</code> yalnız dolu değerleri sayar. <code>olcum</code> sütunu, Giresun ortalamasının iki ölçüme dayandığını okuyana gösterir. Üç günlük veri iki şehrin iklimi hakkında genel bir sonuç çıkarmaya yetmez; yalnız bu üç gün için konuşulabilir.</p></div>
'''),
('Özet', '''
<ul>
<li>DataFrame adlandırılmış sütunlardan oluşan bir tablodur; <code>read_csv</code> dosyadan tablo oluşturur.</li>
<li>İlk iş olarak biçim, veri tipleri ve eksik değerler denetlenir.</li>
<li>Maske satırları süzer, <code>loc</code> etiketle, <code>iloc</code> sıra numarasıyla seçer. Değer değiştirirken tek bir <code>loc</code> kullanılır.</li>
<li><code>groupby</code> ayırma, uygulama ve birleştirme adımlarından oluşur; <code>agg</code> birkaç özeti birlikte hesaplar.</li>
<li><code>merge</code> iki tabloyu ortak sütuna göre birleştirir; <code>how="left"</code> soldaki satırların hepsini korur.</li>
<li>Eksik değerler <code>isna</code> ile bulunur. Silme ya da doldurma kararı verinin anlamına göre verilir ve belirtilir.</li>
<li>Değişim için çizgi, karşılaştırma için sütun, ilişki için dağılım, tek büyüklüğün dağılımı için histogram kullanılır. <code>savefig</code> grafiği dosyaya kaydeder.</li>
</ul>
<p>Böylece ders, ekrana tek satır yazan bir programla başlayıp veriyi okuyan, özetleyen ve çizen bir programla tamamlanmış olur. Sonraki adım için en verimli yol, ilgi duyulan küçük bir veri kümesi seçip bir soruyu bu yöntemle yanıtlamaktır.</p>
'''),
]
DENE = [
('<p>Bölümün satış tablosunda her şehrin toplam cirosu (adet × fiyat) nasıl bulunur?</p>',
 '[[py]]\n' + TABLO + 'df["tutar"] = df["adet"] * df["fiyat"]\nprint(df.groupby("sehir")["tutar"].sum())\n[[/py]]'),
('<p>Bir sütunda [5, NaN, 7] değerleri vardır. <code>sum()</code>, <code>mean()</code> ve <code>count()</code> ne verir?</p>',
 '<p><code>sum()</code> 12, <code>mean()</code> 6, <code>count()</code> 2 verir. Üçü de eksik değeri atlar; ortalama 12 / 2 olarak hesaplanır.</p>'),
('<p>Beş farklı marketteki süt fiyatını karşılaştırmak için hangi grafik uygundur? Aynı marketteki fiyatın bir yıllık değişimi için hangisi uygundur?</p>',
 '<p>İlki için sütun grafiği uygundur; marketler arasında doğal bir sıra yoktur. İkincisi zamana bağlı bir değişimdir ve çizgi grafikle gösterilir.</p>'),
('<p>"fiyat" sütununun tipi sayı yerine <code>object</code> görünüyor ve ortalama alınamıyor. Olası neden ve çözüm nedir?</p>',
 '<p>Sütunda sayıya çevrilemeyen değerler vardır; örneğin <code>12,50</code> biçiminde ondalık virgülü ya da "yok" yazısı. Dosya <code>decimal=","</code> seçeneğiyle okunabilir. Kalan metinler <code>pd.to_numeric(df["fiyat"], errors="coerce")</code> ile <code>NaN</code> yapılır ve kaç değerin kaybolduğu denetlenir.</p>'),
]
KAYNAK = [
    'pandas geliştiricileri, <em>10 minutes to pandas</em>, <a href="https://pandas.pydata.org/docs/user_guide/10min.html">pandas.pydata.org</a>.',
    'Matplotlib geliştiricileri, <em>Quick start guide</em>, <a href="https://matplotlib.org/stable/users/explain/quick_start.html">matplotlib.org</a>.',
    'W. McKinney, <em>Python for Data Analysis</em>, 3. baskı, O\'Reilly, 2022.',
    'J. VanderPlas, <em>Python Data Science Handbook</em>, 2. baskı, O\'Reilly, 2022.',
]

KISA = 'import pandas as pd\ndf = pd.DataFrame({\n    "ad": ["Ali", "Ece", "Can", "Su"],\n    "sinif": ["A", "B", "A", "B"],\n    "puan": [60, 90, 80, 70]})\n'
F, S, G, E, C = 'DataFrame', 'Seçme ve süzme', 'Gruplama ve birleştirme', 'Eksik veri', 'Grafikler'
SORULAR = [
dict(tur='mc', konu=F, ad='Series Nedir?', soru='<p class="dsq-q"><code>df["puan"]</code> ifadesi ne verir?</p>',
     sik=['Tek satırlık bir sözlük', 'Sütunun değerlerini tutan bir Series', 'Sütunun adını taşıyan bir dizgi', 'Aynı tablonun bütün satırlarının kopyası'], dogru=1,
     neden='Tek ad verildiğinde sütun Series olarak alınır. DataFrame istenirse ad listesi verilir: <code>df[["puan"]]</code>.'),
dict(tur='kod', konu=F, ad='Uç Uca Eklenen Sayılar', yan=True, soru='<p class="dsq-q">Satılan ürün sayısı 24 olmalıdır. Program neden başka bir değer yazar?</p>[[py]]\nimport pandas as pd\ndf = pd.DataFrame({\n    "gun": ["Pzt", "Sal", "Çar"],\n    "adet": ["12", "7", "5"]})\nprint(df["adet"].sum())\n[[/py]]',
     cevap='<p><code>adet</code> sütunundaki değerler sayı değil, dizgidir. Dizgiler toplandığında uç uca eklenir: <code>"12" + "7" + "5"</code></p><p>Sütun önce sayıya çevrilir, sonra 24 bulunur:</p><pre>df["adet"] = df["adet"].astype(int)</pre><p><code>df.dtypes</code> çıktısı bu durumu baştan gösterir.</p>'),
dict(tur='kod', konu=S, ad='Süzme', yan=True, soru='<p class="dsq-q">Hangi adlar yazılır?</p>[[py yalniz]]\n' + KISA + 'x = df[df["puan"] >= 70]\nprint(list(x["ad"]))\n[[/py]]',
     cevap='<pre>[\'Ece\', \'Can\', \'Su\']</pre><p>Maske 70 ve üstü için <code>True</code> olur. Satırların sırası korunur.</p>'),
dict(tur='mc', konu=S, ad='loc ile Değiştirme', soru='<p class="dsq-q">Puanı 50\'nin altında olanların puanını asıl tabloda 50 yapan satır hangisidir?</p>',
     sik=['<code>df[df["puan"] &lt; 50]["puan"] = 50</code>', '<code>df["puan"] &lt; 50 = 50</code>', '<code>df.iloc["puan"] = 50</code>', '<code>df.loc[df["puan"] &lt; 50, "puan"] = 50</code>'], dogru=3,
     neden='Satır ve sütun tek bir <code>loc</code> içinde seçilir. İlk seçenek geçici bir tabloyu değiştirir, asıl tablo aynı kalır.'),
dict(tur='klasik', konu=S, ad='En Yüksek Puanlılar', soru='<p class="dsq-q"><code>ad</code> ve <code>puan</code> sütunları olan bir tabloda en yüksek puanlı <code>n</code> kişinin adını liste olarak veren <code>ilkler(df, n)</code> fonksiyonu nasıl yazılır?</p>',
     cevap='[[py]]\nimport pandas as pd\ndf = pd.DataFrame({"ad": ["Ali", "Ece", "Can", "Su"],\n                   "puan": [60, 90, 80, 70]})\n\ndef ilkler(df, n):\n    sirali = df.sort_values("puan", ascending=False)\n    return list(sirali["ad"].head(n))\n\nprint(ilkler(df, 2))\n[[/py]]<p>Tablo puana göre büyükten küçüğe sıralanır, <code>head</code> ilk <code>n</code> satırı alır. <code>sort_values</code> yeni bir tablo döndürdüğü için asıl tablonun sırası bozulmaz.</p>'),
dict(tur='kod', konu=S, ad='Süzme Sonrası loc ve iloc', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\n' + KISA + 'x = df[df["sinif"] == "B"]\nprint(list(x.index))\nprint(x.iloc[1, 0], x.loc[1, "ad"])\n[[/py]]',
     cevap='<pre>[1, 3]\nSu Ece</pre><ul><li>Süzülen satırlar eski dizin numaralarını korur: Ece 1, Su 3.</li><li><code>iloc[1, 0]</code> sıraya bakar ve ikinci satırı, yani Su\'yu verir.</li><li><code>loc[1, "ad"]</code> etikete bakar; 1 etiketli satır Ece\'nindir.</li></ul>'),
dict(tur='kod', konu=G, ad='Grup Ortalaması', yan=True, soru='<p class="dsq-q">Programın çıktısında A ve B için hangi değerler görünür?</p>[[py yalniz]]\n' + KISA + 'g = df.groupby("sinif")["puan"]\nprint(g.mean())\nprint(g.max())\n[[/py]]',
     cevap='<p>Ortalamalar: A için (60 + 80) / 2 = 70, B için (90 + 70) / 2 = 80.</p><p>En büyük değerler: A için 80, B için 90.</p>'),
dict(tur='klasik', konu=G, ad='Gruplamanın Adımları', soru='<p class="dsq-q"><code>groupby</code> işleminin üç adımı nedir? "Her sınıfın en yüksek puanı" sorusu üzerinde nasıl açıklanır?</p>',
     cevap='<ul><li><strong>Ayır:</strong> satırlar sınıf değerine göre gruplara bölünür.</li><li><strong>Uygula:</strong> her grubun puan sütununa <code>max</code> uygulanır.</li><li><strong>Birleştir:</strong> sonuçlar, dizini sınıf adı olan tek bir tabloda toplanır.</li></ul>'),
dict(tur='kod', konu=G, ad='Birleştirme', yan=True, soru='<p class="dsq-q">Program hangi iki sayıyı yazar?</p>[[py yalniz]]\nimport pandas as pd\na = pd.DataFrame({\n    "no": [1, 2, 3],\n    "ad": ["Ali", "Ece", "Can"]})\nb = pd.DataFrame({\n    "no": [1, 3, 4],\n    "puan": [60, 80, 90]})\nx = a.merge(b, on="no")\ny = a.merge(b, on="no", how="left")\nprint(len(x), len(y))\n[[/py]]',
     cevap='<pre>2 3</pre><p>İki tabloda da bulunan numaralar 1 ve 3\'tür; <code>x</code> iki satırdır.</p><p><code>how="left"</code> ile <code>a</code> tablosunun üç satırı da kalır. Ece\'nin puanı <code>NaN</code> olur.</p>'),
dict(tur='mc', konu=E, ad='Eksik Değer ve Ortalama', soru='<p class="dsq-q">Değerleri 10, NaN ve 20 olan bir Series için <code>mean()</code> kaç verir?</p>',
     sik=['10', '<code>NaN</code>', '15', '30'], dogru=2,
     neden='Eksik değer atlanır: (10 + 20) / 2 = 15. Sıfır sayılsaydı sonuç 10 olurdu.'),
dict(tur='klasik', konu=E, ad='Sil ya da Doldur', soru='<p class="dsq-q">Bir ankette gelir sorusunu yanıtlamayanların çoğu yüksek gelirli kişilerdir. Eksik satırları silmek sonucu nasıl etkiler?</p>',
     cevap='<p>Kalan verideki ortalama gelir, gerçek ortalamadan düşük çıkar. Eksiklik rastgele değildir, belirli bir grupta toplanmıştır.</p><p>Eksik oranı ve bu olasılık raporda belirtilmelidir. Boşlukları ortalamayla doldurmak da aynı yanlılığı sürdürür.</p>'),
dict(tur='mc', konu=C, ad='Grafik Türü', soru='<p class="dsq-q">Yüz evin alanı ile fiyatı arasındaki ilişkiyi görmek için hangi grafik uygundur?</p>',
     sik=['Dağılım grafiği', 'Çizgi grafik', 'Sütun grafiği', 'Histogram'], dogru=0,
     neden='İki sayısal büyüklük arasındaki ilişki her ev bir nokta olacak biçimde dağılım grafiğinde gösterilir.'),
dict(tur='klasik', konu=C, ad='Histogram ve Sütun Grafiği', soru='<p class="dsq-q">Histogram ile sütun grafiği arasındaki fark nedir? <code>bins</code> değerinin çok küçük ya da çok büyük seçilmesi neye yol açar?</p>',
     cevap='<p>Sütun grafiği ayrı grupların değerlerini karşılaştırır. Histogram tek bir sayısal büyüklüğü aralıklara böler ve her aralıktaki değerleri sayar.</p><p>Çok az aralık dağılımın biçimini gizler. Çok fazla aralıkta ise her sütuna birkaç değer düşer ve rastlantısal iniş çıkışlar öne çıkar.</p>'),
dict(tur='klasik', konu=C, ad='Yanıltıcı Grafik', yan=True, soru='<p class="dsq-q">Grafik iki ürünün memnuniyet puanını gösterir. Neden yanıltıcıdır, nasıl düzeltilir?</p>[[py grafik="İki sütun; dikey eksen 95\'ten başladığı için B, A\'dan çok daha yüksek görünüyor."]]\nimport matplotlib.pyplot as plt\nfig, ax = plt.subplots()\nax.bar(["A", "B"], [96, 98])\nax.set_ylim(95, 99)\nplt.show()\n[[/py]]',
     cevap='<p>Dikey eksen 95\'ten başladığı için B sütunu A\'nın üç katı yüksekliğinde görünür. Gerçek fark yaklaşık yüzde 2\'dir.</p><p><code>set_ylim(0, 100)</code> yazılmalı, eksene ad ve başlık eklenmelidir.</p>'),
dict(tur='klasik', konu=C, ad='Korelasyon ve Neden', soru='<p class="dsq-q">Bir sahil kentinde dondurma satışı ile denizde boğulma sayısı arasında yüksek korelasyon bulunmuştur. Dondurma satışını yasaklamak çözüm müdür?</p>',
     cevap='<p>Hayır. İkisini birden artıran ortak bir neden vardır: sıcak havada hem dondurma satışı hem denize girenlerin sayısı artar. Korelasyon ilişkinin varlığını gösterir, nedenini göstermez.</p>'),
dict(tur='klasik', konu=C, ad='Sütun Grafiği Çizme', soru='<p class="dsq-q">Bir sınıfta 14 öğrenci okula yürüyerek, 9 öğrenci otobüsle, 6 öğrenci arabayla, 3 öğrenci bisikletle gelmektedir. Bu verinin sütun grafiğini çizen ve grafiği <code>ulasim.png</code> dosyasına kaydeden program nasıl yazılır?</p>',
     cevap='[[py yan grafik="Dört sütun: yürüyerek 14, otobüs 9, araba 6, bisiklet 3 öğrenci."]]\nimport matplotlib.pyplot as plt\n\nyol = ["Yürüyerek", "Otobüs",\n       "Araba", "Bisiklet"]\nkisi = [14, 9, 6, 3]\n\nfig, ax = plt.subplots()\nax.bar(yol, kisi)\nax.set_ylabel("Öğrenci sayısı")\nax.set_title("Okula ulaşım")\nfig.savefig("ulasim.png")\nplt.show()\n[[/py]]'),
]
