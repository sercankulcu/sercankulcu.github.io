OZET = {
    'sunum': 'Python ile Programlama dersi Bölüm 1 sunumu: program ve programlama dili, Python\'un tarihi, çalışma ortamı, print ile ilk program, yorumlar ve hata iletileri.',
    'not': 'Python ile Programlama dersi Bölüm 1 ders notu: program nedir, Python nasıl çalışır, ilk program, print ve input, yorumlar, hata türleri; sayfada çalıştırılabilen örnekler.',
    'soru': 'Python ile Programlama dersi Bölüm 1 çalışma soruları: yorumlayıcı, print, sep ve end, yorumlar, input ve hata türleri üzerine cevaplı sorular.',
}
KONULAR = ['Program ve dil', 'Python\'un tarihi', 'Çalışma ortamı', 'İlk program', 'Kullanıcıdan veri alma', 'Hatalar']

SUNUM = [
('Giriş', 'Öğrenme Çıktıları', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Kavramlar</strong><p>Program, algoritma, programlama dili ve yorumlayıcı kavramlarını açıklamak.</p></div>
  <div class="ds-deck__card"><strong>Çalışma ortamı</strong><p>Bir Python programını yazmak, kaydetmek ve çalıştırmak.</p></div>
  <div class="ds-deck__card"><strong>Girdi ve çıktı</strong><p><code>print</code> ile ekrana yazmak, <code>input</code> ile klavyeden veri almak.</p></div>
  <div class="ds-deck__card"><strong>Hatalar</strong><p>Hata iletisini okumak ve hatanın türünü ayırt etmek.</p></div>
</div>'''),
('Program ve dil', 'Program Nedir?', '', '''
<ul>
  <li><strong>Program</strong>, bilgisayarın bir işi yapması için sırayla izlediği komutlardan oluşur.</li>
  <li><strong>Algoritma</strong> işin adımlarıdır; program, bu adımların bir programlama dilinde yazılmış hâlidir.</li>
  <li>Bilgisayar komutları tam yazıldığı gibi uygular, eksik kalan adımı kendisi tamamlamaz.</li>
</ul>
<div class="py-cols" style="margin-top:14px">
<div><h3>Algoritma</h3><ol><li>Uzun kenarı 5 al.</li><li>Kısa kenarı 3 al.</li><li>İkisini çarp.</li><li>Sonucu yaz.</li></ol></div>
<div><h3>Python programı</h3>[[py]]
uzun = 5
kisa = 3
alan = uzun * kisa
print(alan)
[[/py]]</div>
</div>'''),
('Program ve dil', 'Programlama Dili ve Makine Dili', '', '''
<ul>
  <li>İşlemci yalnız <strong>makine dilini</strong>, yani sayılarla yazılmış basit komutları çalıştırır.</li>
  <li><strong>Yüksek düzeyli diller</strong> insanın okuyup yazabileceği biçimdedir; bir çeviri adımı gerekir.</li>
</ul>
<table class="ds-deck__table">
  <thead><tr><th>Yöntem</th><th>Nasıl çalışır?</th><th>Örnek diller</th></tr></thead>
  <tbody>
    <tr><td><strong>Derleyici</strong></td><td>Programın tamamını önceden makine diline çevirir, sonra çalıştırılır.</td><td>C, C++, Rust</td></tr>
    <tr><td><strong>Yorumlayıcı</strong></td><td>Programı çalışırken okur ve komutlarını yürütür.</td><td>Python, Ruby</td></tr>
    <tr><td><strong>Karma</strong></td><td>Ara koda derler, sanal makine onu çalıştırır ve sık çalışan yerleri makine diline çevirir.</td><td>Java, C#</td></tr>
  </tbody>
</table>
<div class="ds-deck__callout">Derlenmek ya da yorumlanmak dilin değil, dili çalıştıran yazılımın özelliğidir. Aynı dil için hem derleyici hem yorumlayıcı yazılabilir.</div>'''),
('Program ve dil', 'Python Bir Programı Nasıl Çalıştırır?', '', '''
<div class="ds-deck__figure">[[akis]]Kaynak kod / merhaba.py > Bayt kodu / derleme > Sanal makine / yürütme > Çıktı / ekran[[/akis]]</div>
<ul>
  <li>Yaygın kullanılan yorumlayıcının adı <strong>CPython</strong>'dır ve C diliyle yazılmıştır.</li>
  <li>CPython, kaynak kodu önce <strong>bayt koduna</strong> (bytecode) çevirir. Bu adım kendiliğinden olur.</li>
  <li>Bayt kodu makine dili değildir; onu <strong>Python sanal makinesi</strong> adım adım yürütür.</li>
  <li>Aynı <code>.py</code> dosyası Windows, macOS ve Linux'ta çalışır, çünkü her birinin kendi yorumlayıcısı vardır.</li>
</ul>'''),
('Python\'un tarihi', 'Python\'un Kısa Tarihi', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Yıl</th><th>Olay</th></tr></thead>
  <tbody>
    <tr><td><strong>1989</strong></td><td>Guido van Rossum, Amsterdam'daki CWI araştırma merkezinde Python'u yazmaya başladı.</td></tr>
    <tr><td><strong>1991</strong></td><td>İlk sürüm (0.9.0) internette paylaşıldı.</td></tr>
    <tr><td><strong>2000</strong></td><td>Python 2.0 yayımlandı.</td></tr>
    <tr><td><strong>2008</strong></td><td>Python 3.0 yayımlandı; eski sürümle bilerek uyumsuz bırakıldı.</td></tr>
    <tr><td><strong>2020</strong></td><td>Python 2'nin desteği sona erdi. Derste Python 3 kullanılır.</td></tr>
  </tbody>
</table>
<p style="margin-top:14px">Dilin adı yılandan değil, İngiliz güldürü topluluğu <em>Monty Python</em>'dan gelir.</p>'''),
('Python\'un tarihi', 'Python Neden Yaygın?', '', '''
<div class="ds-deck__grid ds-deck__grid--2 ds-deck__grid--roomy">
  <div class="ds-deck__card"><strong>Sade söz dizimi</strong><p>Az sayıda kural ile kısa ve okunabilir program yazılır.</p></div>
  <div class="ds-deck__card"><strong>Geniş kütüphane</strong><p>Dosya, internet, veri analizi ve yapay zekâ için hazır modüller vardır.</p></div>
  <div class="ds-deck__card"><strong>Ücretsiz ve açık</strong><p>Kaynak kodu açıktır, her işletim sisteminde çalışır.</p></div>
  <div class="ds-deck__card"><strong>Zayıf yanı</strong><p>Yoğun hesaplamada C gibi derlenen dillerden yavaştır; bu işler C ile yazılmış kütüphanelere bırakılır.</p></div>
</div>
<div class="ds-deck__callout">Kullanıldığı alanlar: veri bilimi, yapay zekâ, web sunucuları, otomasyon, bilimsel hesaplama, eğitim.</div>'''),
('Çalışma ortamı', 'Kurulum', '', '''
<ol>
  <li>Python 3, <strong>python.org</strong> adresinden indirilir. Windows'ta önerilen araç <strong>Python install manager</strong>'dır.</li>
  <li>Windows için eski kurulum dosyası kullanılırsa <strong>PATH</strong> seçeneği işaretlenir; <code>python</code> komutu böyle bulunur.</li>
  <li>Komut satırı (<strong>Terminal</strong> uygulaması) açılır, sürüm denetlenir: <code>python --version</code></li>
  <li>macOS ve Linux'ta komutun adı genellikle <code>python3</code>'tür.</li>
</ol>
<table class="ds-deck__table" style="margin-top:12px">
  <thead><tr><th>Yazma aracı</th><th>Özelliği</th></tr></thead>
  <tbody>
    <tr><td><strong>IDLE</strong></td><td>Python ile birlikte gelir, başlangıç için yeterlidir.</td></tr>
    <tr><td><strong>VS Code</strong></td><td>Birçok dili destekler; Python eklentisi ayrıca kurulur.</td></tr>
    <tr><td><strong>PyCharm</strong></td><td>Python için hazırlanmış geniş bir geliştirme ortamıdır.</td></tr>
  </tbody>
</table>'''),
('Çalışma ortamı', 'Etkileşimli Kabuk ve Dosya', '', '''
<div class="py-cols">
<div><h3>Etkileşimli kabuk</h3>
[[repl]]
7 + 5
"Python" * 2
sayi = 12
sayi / 5
[[/repl]]
<ul><li>Her satır girilir girilmez çalışır.</li><li>Sonuç kendiliğinden yazılır.</li><li>Küçük denemeler içindir.</li></ul></div>
<div><h3>Program dosyası</h3>
[[py]]
sayi = 12
print(sayi / 5)
[[/py]]
<ul><li><code>.py</code> uzantısıyla kaydedilir.</li><li>Yalnız <code>print</code> edilen değer görünür.</li><li>Komut: <code>python bolme.py</code></li></ul></div>
</div>'''),
('İlk program', 'İlk Program', '', '''
[[py]]
print("Merhaba, dünya!")
[[/py]]
<ul style="margin-top:14px">
  <li><code>print</code> bir <strong>fonksiyondur</strong>: hazır yazılmış bir işi adıyla çağırır.</li>
  <li>Parantez içindeki değere <strong>argüman</strong> denir.</li>
  <li>Tırnak içindeki metin bir <strong>dizgidir</strong> (string). Tırnaklar ekrana yazılmaz.</li>
  <li>Tek tırnak ve çift tırnak aynı işi görür, açılan tırnak aynı tür tırnakla kapanır.</li>
</ul>
<div class="ds-deck__callout">Python büyük ve küçük harfi ayırır: <code>Print</code> ile <code>print</code> aynı ad değildir.</div>'''),
('İlk program', 'print Fonksiyonunun Seçenekleri', '', '''
[[py]]
print("Toplam:", 3 + 4)
print("2026", "12", "29", sep="-")
print("Yükleniyor", end="...")
print("bitti")
print("Birinci satır\\nİkinci satır")
[[/py]]
<ul style="margin-top:12px">
  <li>Virgülle ayrılan değerlerin arasına bir boşluk konur; <code>sep</code> bu ayracı değiştirir.</li>
  <li>Her <code>print</code> satır sonu ekler; <code>end</code> sona ne yazılacağını belirler.</li>
  <li><code>\\n</code> yeni satır, <code>\\t</code> sekme karakteridir.</li>
</ul>'''),
('İlk program', 'Komutlar Sırayla Çalışır', 'Adım adım', '''
[[iz]]
uzun = 5  #: <code>uzun</code> adı 5 değerine bağlandı.
kisa = 3  #: <code>kisa</code> adı 3 değerine bağlandı.
alan = uzun * kisa  #: Önce sağ taraf hesaplanır, sonuç <code>alan</code> adını alır.
print("Alan:", alan)  #: Değer ekrana yazılır.
uzun = 10  #: <code>uzun</code> değişti, <code>alan</code> değişmedi; hesap yeniden yapılmaz.
print("Alan:", alan)  #: Bu yüzden yine 15 yazılır.
[[/iz]]'''),
('İlk program', 'Yorumlar ve Girinti', '', '''
[[py]]
# Dakikayı saat ve dakikaya çevirir
toplam = 135
saat = toplam // 60      # tam sayı bölmesi
dakika = toplam % 60     # kalan
print(saat, "saat", dakika, "dakika")
[[/py]]
<ul style="margin-top:12px">
  <li><code>#</code> işaretinden satır sonuna kadar olan kısım <strong>yorumdur</strong>, çalıştırılmaz.</li>
  <li>İyi bir yorum, kodun ne yaptığını tekrarlamaz; neden öyle yapıldığını anlatır.</li>
  <li>Satır başındaki boşluğun (<strong>girinti</strong>) anlamı vardır: hangi satırların bir blok olduğunu gösterir. Gereksiz girinti hatadır.</li>
</ul>'''),
('Kullanıcıdan veri alma', 'input ile Veri Alma', '', '''
[[py girdi="Zeynep|2006"]]
ad = input("Adın: ")
yil = int(input("Doğum yılın: "))
print("Merhaba", ad)
print("2030 yılında", 2030 - yil, "yaşında olacaksın.")
[[/py]]
<ul style="margin-top:12px">
  <li><code>input</code> parantez içindeki metni yazar, kullanıcının yanıtını bekler.</li>
  <li>Yanıt her zaman <strong>dizgi</strong> olarak gelir; <code>"4" + "6"</code> sonucu 10 değil, <code>"46"</code> olur.</li>
  <li>Hesap yapılacaksa <code>int()</code> ile tam sayıya, <code>float()</code> ile ondalıklı sayıya çevrilir.</li>
</ul>'''),
('Hatalar', 'Üç Tür Hata', '', '''
<table class="ds-deck__table">
  <thead><tr><th>Tür</th><th>Ne zaman ortaya çıkar?</th><th>Örnek</th></tr></thead>
  <tbody>
    <tr><td><strong>Söz dizimi hatası</strong></td><td>Program hiç çalışmadan</td><td><code>print("Merhaba"</code></td></tr>
    <tr><td><strong>Çalışma zamanı hatası</strong></td><td>O satıra gelindiğinde</td><td><code>print(10 / 0)</code></td></tr>
    <tr><td><strong>Mantık hatası</strong></td><td>İleti çıkmaz, sonuç yanlıştır</td><td><code>ortalama = 70 + 90 / 2</code></td></tr>
  </tbody>
</table>
<h3 style="margin-top:16px">Mantık hatası örneği</h3>
[[py]]
print(70 + 90 / 2)      # önce bölme yapılır
print((70 + 90) / 2)    # doğru ortalama
[[/py]]'''),
('Hatalar', 'Hata İletisini Okumak', '', '''
[[py hata]]
sayi = 8
print("Karesi:", sayi * sayi)
print("Küpü:", sayı ** 3)
[[/py]]
<ul style="margin-top:12px">
  <li>İleti <strong>son satırdan</strong> okunmaya başlanır: hatanın türü ve açıklaması oradadır.</li>
  <li>Üstündeki satırlar dosyanın adını ve satır numarasını verir.</li>
  <li><code>NameError</code>: kullanılan ad tanımlı değildir. Burada <code>sayi</code> ile <code>sayı</code> iki ayrı addır. (<code>**</code> üs alma işaretidir.)</li>
  <li>Hatadan önceki satırlar çalışmış, çıktıları yazılmıştır.</li>
</ul>'''),
('Uygulama', 'Bölümün Uygulaması: Market Fişi', '', '''
[[py girdi="Defter|3|45.5"]]
urun = input("Ürün: ")
adet = int(input("Adet: "))
fiyat = float(input("Birim fiyat (TL): "))
tutar = adet * fiyat
print("-" * 24)
print(urun, "x", adet)
print("Tutar:", tutar, "TL")
[[/py]]
<p style="margin-top:12px">Programların çoğu bu düzendedir: <strong>veriyi al, işle, sonucu göster</strong>. Ondalıklı sayılar virgülle değil, noktayla yazılır.</p>'''),
('Özet', 'Özet', '', '''
<ul>
  <li>Program, bir algoritmanın programlama dilinde yazılmış hâlidir.</li>
  <li>CPython kaynak kodu bayt koduna çevirir, sanal makine onu yürütür.</li>
  <li>Kabuk küçük denemeler, <code>.py</code> dosyası kalıcı programlar içindir.</li>
  <li><code>print</code> yazar, <code>input</code> okur; <code>input</code> hep dizgi döndürür.</li>
  <li><code>sep</code> değerlerin arasını, <code>end</code> satırın sonunu belirler.</li>
  <li>Söz dizimi, çalışma zamanı ve mantık hataları farklı zamanlarda fark edilir.</li>
</ul>
<div class="ds-deck__callout">Ders notundaki kod kutuları tarayıcıda çalışır; kod değiştirilip yeniden denenebilir.</div>'''),
('Özet', 'Kaynaklar', '', '''
<ul>
  <li>Python Software Foundation, <em>The Python Tutorial</em>, docs.python.org/3/tutorial.</li>
  <li>A. B. Downey, <em>Think Python</em>, 3. baskı, O'Reilly, 2024.</li>
  <li>E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.</li>
</ul>'''),
]

GIRIS = 'Bu bölüm, programlamaya ilk kez başlayan biri için yazılmıştır ve önceden bilgi gerektirmez. Programın ne olduğu ve Python\'un bir programı nasıl çalıştırdığı ile başlar. Ardından ilk program yazılır, ekrana yazma ve klavyeden okuma işlemleri tanıtılır. Son kısımda hata iletilerinin nasıl okunacağı anlatılır. Her programın altında çıktısı verilmiştir. Bu notların web sayfasında programlar <strong>Çalıştır</strong> düğmesiyle çalıştırılabilir, <strong>Değiştir</strong> düğmesiyle düzenlenebilir.'
CIKTILAR = [
    ('Kavramlar', 'Program, algoritma, programlama dili ve yorumlayıcı kavramlarını açıklamak.'),
    ('Çalışma ortamı', 'Bir Python programını yazmak, kaydetmek ve çalıştırmak.'),
    ('Girdi ve çıktı', '<code>print</code> ile ekrana yazmak, <code>input</code> ile klavyeden veri almak.'),
    ('Hatalar', 'Hata iletisini okumak; söz dizimi, çalışma zamanı ve mantık hatalarını ayırt etmek.'),
]
NOT = [
('Program ve programlama dili', '''
<h3>Program nedir?</h3>
<div class="nt-box nt-box--tanim"><span class="nt-box__title">Tanım 1.1</span>
<p><strong>Program</strong>, bilgisayarın bir işi yapması için sırayla izlediği komutlardan oluşan metindir. Bu metne <strong>kaynak kod</strong> da denir.</p></div>
<p>Program yazmaya başlamadan önce işin hangi adımlarla yapılacağı belirlenir. Bu adımların tamamına <strong>algoritma</strong> denir. Algoritma günlük dille de anlatılabilir; program ise aynı adımların bir programlama dilinde yazılmış hâlidir.</p>
<p>Örneğin bir dikdörtgenin alanını bulmak için iki kenar bilinir, bunlar çarpılır ve sonuç yazılır. Aynı adımlar Python'da dört satır tutar:</p>
[[py]]
uzun = 5
kisa = 3
alan = uzun * kisa
print(alan)
[[/py]]
<p>İlk satır 5 değerine <code>uzun</code> adını verir. Böyle bir ada <strong>değişken</strong>, <code>=</code> işaretiyle ad verme işlemine <strong>atama</strong> denir; ikisi de Bölüm 2'de ayrıntılı olarak anlatılır. Üçüncü satır iki değeri çarpar (çarpma işareti Python'da <code>*</code> ile yazılır), son satır sonucu ekrana yazar.</p>
<p>Bilgisayar satırları yukarıdan aşağıya, tam yazıldığı gibi uygular. Unutulan bir adımı tahmin etmez, yanlış yazılan bir adımı da düzeltmez. Programlama öğrenmenin önemli bir kısmı, bir işi hiçbir adımı atlamadan anlatmaya alışmaktır.</p>
<h3>Makine dili ve yüksek düzeyli diller</h3>
<p>İşlemcinin doğrudan çalıştırabildiği tek dil <strong>makine dilidir</strong>. Makine dilindeki her komut bir sayıdır ve çok küçük bir iş yapar: bellekten bir değer almak, iki değeri toplamak ya da başka bir komuta geçmek gibi. Bu dilde uzun program yazmak zor ve hataya açıktır. Üstelik her işlemci ailesinin makine dili farklıdır.</p>
<p>Python, Java ve C gibi <strong>yüksek düzeyli diller</strong> insanın okuyabileceği biçimdedir. Bu dillerde yazılan programın çalışması için bir çeviri adımı gerekir. Çeviri iki temel yolla yapılır:</p>
<ul>
<li><strong>Derleyici</strong> (<span lang="en">compiler</span>), programın tamamını çalıştırmadan önce başka bir dile, çoğunlukla makine diline çevirir. C dili genellikle böyle kullanılır.</li>
<li><strong>Yorumlayıcı</strong> (<span lang="en">interpreter</span>), programı çalışma sırasında okur ve komutlarını yürütür. Python genellikle böyle kullanılır.</li>
</ul>
<p>Bu ayrım dilin kendisine değil, dili çalıştıran yazılıma aittir. Aynı dil için hem derleyici hem yorumlayıcı yazılabilir.</p>
<h3>Python programı nasıl çalışır?</h3>
<p>Python'un yaygın kullanılan yorumlayıcısı <strong>CPython</strong>'dır; python.org adresinden indirilen yazılım odur. CPython iki adımda çalışır. Önce kaynak kodu <strong>bayt koduna</strong> (<span lang="en">bytecode</span>) çevirir. Bayt kodu makine dili değildir; Python'un kendi basit komutlarından oluşur. Ardından <strong>Python sanal makinesi</strong> denen kısım bu komutları sırayla yürütür. Bir derleme adımı bulunmasına karşın Python genellikle yorumlanan bir dil sayılır, çünkü programın tamamı önceden makine diline çevrilmez; bayt kodunu yine bir yazılım yürütür.</p>
<figure class="nt-fig">[[akis]]Kaynak kod / merhaba.py > Bayt kodu / derleme > Sanal makine / yürütme > Çıktı / ekran[[/akis]]<figcaption>Şekil 1.1: Bir Python programının çalışması.</figcaption></figure>
<p>İki adım da kendiliğinden yapılır; programı yazan kişi yalnız <code>.py</code> dosyasını çalıştırır. Her işletim sistemi için ayrı bir CPython sürümü bulunduğundan aynı dosya Windows, macOS ve Linux'ta çalışır.</p>
'''),
('Python\'un kısa tarihi', '''
<p>Python'u Hollandalı programcı Guido van Rossum yazdı. Van Rossum 1989'un sonunda Amsterdam'daki CWI araştırma merkezinde çalışıyordu ve önceki yıllarda, öğretim amaçlı bir dil olan ABC'nin geliştirilmesinde yer almıştı. ABC'nin sade yanlarını koruyan, ama günlük işlerde de kullanılabilen bir dil istiyordu. İlk sürüm 1991'de internette paylaşıldı. Dilin adı yılandan değil, van Rossum'un o sırada okuduğu Monty Python metinlerinden gelir.</p>
<p>2008'de yayımlanan Python 3, dildeki eski tasarım kusurlarını gidermek için önceki sürümle bilerek uyumsuz bırakıldı. Programların yeni sürüme taşınması yıllar sürdü. Python 2'nin desteği 1 Ocak 2020'de sona erdi. İnternetteki eski örneklerde görülen parantezsiz <code>print "Merhaba"</code> yazımı Python 2'ye aittir ve Python 3'te çalışmaz.</p>
<p>Dilin geliştirilmesini bugün Python Software Foundation destekler. Her yıl ekim ayında yeni bir sürüm çıkar. Bu dersteki örnekler Python 3.13 ile denenmiştir; ilk bölümlerin örnekleri, Bölüm 3'teki <code>match</code> dışında (3.10 ister), daha eski Python 3 sürümlerinde de çalışır.</p>
<p>Python'un yaygınlığının birkaç nedeni vardır. Söz dizimi sadedir, bu yüzden programlar kısa ve okunaklı olur. <strong>Kütüphane</strong>, başkalarının yazıp kullanıma sunduğu hazır kodların toplamıdır. Python ile birlikte gelen standart kütüphane geniştir; veri analizi ve yapay zekâ gibi alanlar için ayrıca hazır kütüphaneler bulunur. Zayıf yanı hızdır: saf Python ile yazılmış yoğun bir hesap, C ile yazılmış olandan çok daha yavaştır. Bu tür işlerde hesabın ağır kısmı, C gibi dillerle yazılmış kütüphanelere bırakılır. Bölüm 13'te anlatılan NumPy bunlardan biridir.</p>
'''),
('Çalışma ortamı', '''
<h3>Kurulum</h3>
<p>Python 3, python.org adresinden ücretsiz indirilir. Windows'ta önerilen yol, aynı adresteki <strong>Python install manager</strong> adlı kurulum aracıdır; bu araç Python'u kurar ve <code>python</code> komutunu tanıtır. Daha eski sürümlerin kurulum dosyası kullanılıyorsa Python'u <strong>PATH</strong>'e, yani sistemin komutları aradığı klasörlerin listesine ekleyen seçenek işaretlenmelidir. İşaretlenmezse <code>python</code> komutu bulunamayabilir.</p>
<p><strong>Komut satırı</strong>, komutların yazılarak verildiği penceredir. Windows'ta da macOS'ta da <strong>Terminal</strong> uygulamasıyla açılır. Kurulumun başarılı olup olmadığı burada sürüm sorularak anlaşılır:</p>
<pre class="nt-code"><code>python --version</code></pre>
<p>macOS ve Linux'ta komutun adı çoğunlukla <code>python3</code>'tür. Programlar düz metin olarak yazıldığı için herhangi bir metin düzenleyici yeterlidir. IDLE Python ile birlikte gelir. VS Code ve PyCharm ise kod yazmayı kolaylaştıran daha geniş ortamlardır. Örnekleri denemek için kurulum zorunlu değildir; notların web sayfasında bütün programlar tarayıcıda çalışır.</p>
<h3>Etkileşimli kabuk</h3>
<p>Komut satırında yalnız <code>python</code> yazıldığında etkileşimli kabuk açılır. Kabuk <code>&gt;&gt;&gt;</code> işaretiyle komut bekler, yazılan satırı hemen çalıştırır ve sonucunu gösterir:</p>
[[repl]]
7 + 5
"Python" * 2
sayi = 12
sayi / 5
[[/repl]]
<p>İkinci komutta <code>*</code> metni iki kez yineler; kabuk metinleri tırnaklarıyla gösterir. Üçüncü komut bir sonuç göstermez, çünkü atama işleminin yazılacak bir değeri yoktur. Kabuk, bir komutun ne yaptığını hızla denemek için elverişlidir. Yazılanlar kaydedilmez; kabuk <code>exit()</code> ile kapatılır.</p>
<h3>Program dosyası</h3>
<p>Kalıcı programlar <code>.py</code> uzantılı bir dosyaya yazılır ve komut satırında dosyanın adı verilerek çalıştırılır. Komut, dosyanın kaydedildiği klasörde verilmelidir:</p>
<pre class="nt-code"><code>python bolme.py</code></pre>
<p>IDLE kullanılıyorsa komut satırına gerek yoktur. <strong>File → New File</strong> ile boş bir dosya açılır, program yazılıp kaydedilir ve <kbd>F5</kbd> tuşuyla çalıştırılır.</p>
<p>Dosyadan çalışan programda sonuçlar kendiliğinden yazılmaz. Ekranda görünmesi istenen her değer <code>print</code> ile yazılır:</p>
[[py]]
sayi = 12
sayi / 5
print(sayi / 5)
[[/py]]
<p>İkinci satırdaki bölme yapılır, ama sonucu hiçbir yerde kullanılmadığı için kaybolur.</p>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Dosyaya <code>random.py</code> ya da <code>math.py</code> gibi hazır bir modülün adını vermek. <strong>Modül</strong>, adıyla çağrılıp kullanılan bir hazır kod birimidir (Bölüm 10). Python daha sonra o modülü ararken programın kendi dosyasını bulabilir ve anlaşılması güç hatalar oluşur. Dosya adında boşluk ve Türkçe karakter kullanılmaması da kolaylık sağlar.</p></div>
'''),
('İlk program', '''
<h3>print ile ekrana yazma</h3>
[[py]]
print("Merhaba, dünya!")
[[/py]]
<p>Tek satırlık bu programda üç öğe vardır. <code>print</code> bir <strong>fonksiyonun</strong> adıdır; fonksiyon, belirli bir işi yapan ve adıyla çağrılan hazır koddur. Parantezler fonksiyonun çağrıldığını gösterir. Parantez içindeki değere <strong>argüman</strong> denir; burada argüman bir <strong>dizgidir</strong> (<span lang="en">string</span>), yani tırnak içine alınmış bir metindir.</p>
<p>Tırnaklar metnin nerede başlayıp nerede bittiğini gösterir ve ekrana yazılmaz. Tek tırnak da çift tırnak da kullanılabilir. Metnin içinde kesme işareti varsa çift tırnak daha uygundur:</p>
[[py]]
print('Python 3')
print("Ankara'nın nüfusu")
[[/py]]
<p>Python büyük ve küçük harfi ayırır. <code>Print</code> yazıldığında <code>print</code> fonksiyonu bulunmaz ve program hata verir.</p>
<h3>Birden çok değer: sep ve end</h3>
<p><code>print</code> virgülle ayrılmış birden çok değer alabilir. Değerlerin arasına birer boşluk, sonuna da bir satır sonu koyar. Bu davranış iki seçenekle değiştirilir: <code>sep</code> aradaki ayracı, <code>end</code> sona yazılacak metni belirler.</p>
[[py]]
print("Toplam:", 3 + 4)
print("2026", "12", "29", sep="-")
print("Yükleniyor", end="...")
print("bitti")
[[/py]]
<p>Üçüncü satırda satır sonu yerine üç nokta yazıldığı için <code>bitti</code> sözcüğü aynı satırda kalır. Tırnak içindeki <code>3 + 4</code> hesaplanmaz, olduğu gibi yazılır; tırnaksız <code>3 + 4</code> ise önce hesaplanır:</p>
[[py]]
print("3 + 4")
print(3 + 4)
[[/py]]
<h3>Özel karakterler</h3>
<p>Dizgi içinde ters eğik çizgiyle başlayan yazımlar özel karakterleri gösterir. <code>\\n</code> yeni satıra geçirir, <code>\\t</code> sekme ekler, <code>\\"</code> tırnak işaretini metnin parçası yapar.</p>
[[py]]
print("Ad\\tNot")
print("Ali\\t85")
print("Birinci satır\\nİkinci satır")
print("Öğretmen \\"başla\\" dedi.")
[[/py]]
'''),
('Komutların sırası, yorumlar ve girinti', '''
<h3>Komutlar sırayla çalışır</h3>
<p>Aşağıdaki programda <code>uzun</code> değişkeninin değeri sonradan değiştirilir. İkinci çıktının da 15 olduğu görülür:</p>
[[py]]
uzun = 5
kisa = 3
alan = uzun * kisa
print("Alan:", alan)
uzun = 10
print("Alan:", alan)
[[/py]]
<p><code>alan = uzun * kisa</code> satırı bir formül tanımlamaz; o anda çarpma yapılır ve sonuç saklanır. <code>uzun</code> daha sonra değişse de <code>alan</code> kendiliğinden yeniden hesaplanmaz. Güncel alan gerekiyorsa çarpma satırı yeniden çalıştırılmalıdır. Değişkenler Bölüm 2'de ayrıntılı olarak ele alınır.</p>
<h3>Yorum satırları</h3>
<p><code>#</code> işaretinden satır sonuna kadar olan kısım <strong>yorumdur</strong> ve çalıştırılmaz. Yorumlar programı okuyan kişi içindir. Aşağıdaki programda <code>//</code> bölümün tam kısmını, <code>%</code> ise bölmeden kalanı verir: 135 = 2 × 60 + 15.</p>
[[py]]
# Dakikayı saat ve dakikaya çevirir
toplam = 135
saat = toplam // 60      # tam sayı bölmesi
dakika = toplam % 60     # bölmeden kalan
print(saat, "saat", dakika, "dakika")
[[/py]]
<p>Kodun açıkça söylediği bir şeyi yinelemek yararsızdır. <code>x = 5  # x'e 5 atar</code> gibi bir yorum bilgi vermez. Yararlı yorum, kodun amacını ya da ilk bakışta anlaşılmayan bir seçimin nedenini anlatır. Bir satırın başına <code>#</code> koymak, o satırı silmeden geçici olarak devre dışı bırakmak için de kullanılır.</p>
<h3>Girinti</h3>
<p>Satır başındaki boşluğa <strong>girinti</strong> denir. Birçok dilde girinti yalnız görünüm içindir. Python'da ise hangi satırların birlikte bir blok oluşturduğunu gösterir. Bloklar Bölüm 3'te kullanılmaya başlanır. O zamana kadar her satır en soldan başlar; gereksiz bir boşluk hatadır:</p>
[[py hata]]
print("Bir")
  print("İki")
[[/py]]
<p>Python programı çalıştırmadan önce bütünüyle okuduğu için ilk satır da çalışmamıştır.</p>
'''),
('Kullanıcıdan veri alma', '''
<p><code>input</code> fonksiyonu, parantez içindeki metni ekrana yazar ve kullanıcının bir satır yazıp Enter tuşuna basmasını bekler. Yazılan metin bir değişkende saklanır. Aşağıdaki çıktı, kullanıcının <code>Zeynep</code> yazdığı durumu gösterir. Web sayfasında yanıtlar kodun altındaki <strong>Girdi</strong> kutusundan değiştirilebilir; kutudaki her satır bir <code>input</code> çağrısının yanıtıdır.</p>
[[py girdi="Zeynep"]]
ad = input("Adın: ")
print("Merhaba", ad)
[[/py]]
<p><code>input</code> yanıtı her zaman dizgi olarak verir. Kullanıcı 7 yazsa bile gelen değer 7 sayısı değil, <code>"7"</code> metnidir. Bu durum toplama işleminde açıkça görülür, çünkü <code>+</code> işareti dizgileri uç uca ekler:</p>
[[py girdi="7|5"]]
a = input("Birinci sayı: ")
b = input("İkinci sayı: ")
print(a + b)
print(int(a) + int(b))
[[/py]]
<p><code>int()</code> bir metni tam sayıya, <code>float()</code> ondalıklı sayıya çevirir. Metin, tam sayı ve ondalıklı sayı değerlerin ayrı <strong>tipleridir</strong>; tipler Bölüm 2'nin konusudur. Çevirme işlemi çoğunlukla okuma satırında yapılır: <code>adet = int(input("Adet: "))</code>. Burada önce içteki <code>input</code> çalışır, onun verdiği metni <code>int</code> alır.</p>
<div class="nt-box nt-box--ornek"><span class="nt-box__title">Örnek 1.1: Market fişi</span>
<p>Ürünün adını, adedini ve birim fiyatını alan, toplam tutarı yazan program:</p>
[[py girdi="Defter|3|45.5"]]
urun = input("Ürün: ")
adet = int(input("Adet: "))
fiyat = float(input("Birim fiyat (TL): "))
tutar = adet * fiyat
print("-" * 24)
print(urun, "x", adet)
print("Tutar:", tutar, "TL")
[[/py]]
<p>Program üç kısımdan oluşur: verinin alınması, işlenmesi ve sonucun gösterilmesi. Küçük programların çoğu bu düzendedir. <code>"-" * 24</code> ifadesi çizgi karakterini 24 kez yineler.</p></div>
<div class="nt-box nt-box--hata"><span class="nt-box__title">Sık yapılan hata</span>
<p>Ondalıklı sayıyı virgülle yazmak. <code>float("45,5")</code> hata verir; Python ondalık ayracı olarak nokta kullanır.</p></div>
'''),
('Hatalar', '''
<p>Program yazarken hata yapmak olağandır; deneyimli programcılar da sık sık hata yapar. Hatanın türünü tanımak ve iletiyi okuyabilmek düzeltmeyi hızlandırır. Hatalar üç türe ayrılır.</p>
<h3>Söz dizimi hatası</h3>
<p>Yazılan metin dilin kurallarına uymuyorsa program hiç başlamaz. Eksik parantez, kapanmamış tırnak ve yanlış girinti bu türdendir.</p>
[[py hata]]
print("Merhaba"
print("Python")
[[/py]]
<p>İletideki satır numarası, hatanın fark edildiği yeri gösterir. Asıl eksik bazen bir önceki satırdadır.</p>
<h3>Çalışma zamanı hatası</h3>
<p>Metin kurallara uygundur, ancak bir komut yürütülürken sorun çıkar. Hatadan önceki satırlar çalışmış olur.</p>
[[py hata]]
sayi = 8
print("Karesi:", sayi * sayi)
print("Küpü:", sayı ** 3)
[[/py]]
<p>Son satırdaki <code>**</code> üs alma işaretidir, <code>sayi ** 3</code> sayının küpünü verir. Bu tür iletiler son satırdan okunmaya başlanır. Son satır hatanın türünü ve açıklamasını, üstündeki satırlar yerini verir. Burada tanımlı olan ad <code>sayi</code>, kullanılan ad ise noktasız ı ile yazılmış <code>sayı</code>'dır; Python bunları iki ayrı ad sayar. <code>Did you mean</code> ile başlayan kısım Python'un önerisidir: "Bunu mu demek istediniz?"</p>
<div class="nt-tablewrap"><table class="nt-table"><caption>Tablo 1.1: İlk haftalarda sık görülen hata türleri.</caption>
<thead><tr><th scope="col">Hata</th><th scope="col">Anlamı</th><th scope="col">Örnek</th></tr></thead><tbody>
<tr><th scope="row"><code>SyntaxError</code></th><td>Dilin yazım kurallarına uyulmamış</td><td><code>print("Merhaba"</code></td></tr>
<tr><th scope="row"><code>IndentationError</code></th><td>Satır başındaki boşluk yanlış</td><td>gereksiz girinti</td></tr>
<tr><th scope="row"><code>NameError</code></th><td>Kullanılan ad tanımlı değil</td><td><code>Print("Merhaba")</code></td></tr>
<tr><th scope="row"><code>TypeError</code></th><td>İşlem bu tipteki değerlerle yapılamaz</td><td><code>"Yaş: " + 20</code></td></tr>
<tr><th scope="row"><code>ValueError</code></th><td>Tip doğru, değer uygun değil</td><td><code>int("on")</code></td></tr>
<tr><th scope="row"><code>ZeroDivisionError</code></th><td>Sıfıra bölme</td><td><code>10 / 0</code></td></tr>
</tbody></table></div>
<h3>Mantık hatası</h3>
<p>Program sorunsuz çalışır, ancak sonuç yanlıştır. Python bu durumda ileti vermez, çünkü kodun amacını bilemez. İki notun ortalaması için yazılan aşağıdaki ilk satırda önce bölme yapıldığından sonuç yanlış çıkar:</p>
[[py]]
print(70 + 90 / 2)
print((70 + 90) / 2)
[[/py]]
<p>Mantık hatalarını bulmanın en kolay yolu, programı sonucu elle hesaplanabilen küçük değerlerle denemektir. Burada 70 ile 90'ın ortalamasının 80 olması gerektiği bilindiği için ilk sonucun yanlış olduğu hemen görülür.</p>
'''),
('Özet', '''
<ul>
<li>Algoritma bir işin adımlarıdır; program, bu adımların bir programlama dilinde yazılmış hâlidir.</li>
<li>CPython kaynak kodu bayt koduna çevirir, Python sanal makinesi de bayt kodunu yürütür.</li>
<li>Etkileşimli kabuk küçük denemeler, <code>.py</code> dosyaları kalıcı programlar için kullanılır.</li>
<li><code>print</code> değerleri ekrana yazar; <code>sep</code> aradaki ayracı, <code>end</code> satırın sonunu belirler.</li>
<li><code>input</code> klavyeden bir satır okur ve her zaman dizgi verir. Sayı gerekiyorsa <code>int()</code> ya da <code>float()</code> kullanılır.</li>
<li><code>#</code> ile başlayan yorumlar çalıştırılmaz. Girintinin Python'da anlamı vardır.</li>
<li>Söz dizimi hatası program başlamadan, çalışma zamanı hatası ilgili satırda, mantık hatası ise ancak sonuç denetlenince fark edilir.</li>
</ul>
'''),
]
DENE = [
('<p>Aşağıdaki programın çıktısı nedir?</p>[[py yalniz]]\nprint("a", "b", "c", sep="")\nprint("a", end="-")\nprint("b")\n[[/py]]',
 '<p>İlk satır <code>abc</code>, ikinci satır <code>a-b</code> olur. <code>sep=""</code> aradaki boşluğu kaldırır; <code>end="-"</code> satır sonu yerine tire yazdığı için <code>b</code> aynı satırda kalır.</p>'),
('<p>Fahrenhayt değerini alıp Santigrat karşılığını yazan bir program nasıl yazılır? Formül: C = (F − 32) × 5 / 9.</p>',
 '[[py girdi="98.6"]]\nf = float(input("Fahrenhayt: "))\nc = (f - 32) * 5 / 9\nprint("Santigrat:", c)\n[[/py]]<p>Parantez gereklidir. Yazılmazsa önce 32 × 5 / 9 hesaplanır ve sonuç yanlış olur; bu bir mantık hatasıdır.</p>'),
('<p><code>yas = input("Yaşın: ")</code> satırından sonra <code>print(yas + 1)</code> neden hata verir? Nasıl düzeltilir?</p>',
 '<p><code>yas</code> bir dizgidir ve dizgi ile tam sayı toplanamaz; <code>TypeError</code> oluşur. <code>yas = int(input("Yaşın: "))</code> yazıldığında değer sayıya çevrilir ve toplama yapılır.</p>'),
('<p>Bir programda 10 satır vardır. 7. satırda parantez eksiktir, 3. satırda ise sıfıra bölme yapılır. Program çalıştırıldığında hangi hata görülür?</p>',
 '<p>Yalnız 7. satırdaki <code>SyntaxError</code> görülür. Python programı yürütmeden önce bütünüyle okuduğu için 3. satıra hiç gelinmez. Parantez düzeltilip program yeniden çalıştırılınca bu kez <code>ZeroDivisionError</code> ortaya çıkar.</p>'),
]
KAYNAK = [
    'Python Software Foundation, <em>The Python Tutorial</em>, <a href="https://docs.python.org/3/tutorial/">docs.python.org/3/tutorial</a>.',
    'Python Software Foundation, <em>General Python FAQ</em>, <a href="https://docs.python.org/3/faq/general.html">docs.python.org/3/faq/general.html</a>: dilin tarihi ve adı.',
    'A. B. Downey, <em>Think Python</em>, 3. baskı, O\'Reilly, 2024.',
    'E. Matthes, <em>Python Crash Course</em>, 3. baskı, No Starch Press, 2023.',
]

P, H, C, G, I = 'Program ve dil', 'Hatalar', 'İlk program', 'Kullanıcıdan veri alma', 'Çalışma ortamı'
SORULAR = [
dict(tur='mc', konu=P, ad='Bayt Kodu', soru='<p class="dsq-q">CPython bir programı çalıştırırken kaynak kodu önce neye çevirir?</p>',
     sik=['İşlemcinin makine diline', 'Python sanal makinesinin bayt koduna', 'C dilinde yazılmış kaynak koda', 'Tarayıcının anladığı bir betiğe'], dogru=1,
     neden='CPython kaynak kodu bayt koduna çevirir, Python sanal makinesi de bayt kodunu yürütür. Bayt kodu makine dili değildir.'),
dict(tur='klasik', konu=P, ad='Algoritma ve Program', soru='<p class="dsq-q">Algoritma ile program arasındaki fark nedir? Bir algoritma birden çok programlama dilinde yazılabilir mi?</p>',
     cevap='<p>Algoritma bir işin adımlarıdır ve dilden bağımsızdır. Program, bu adımların belirli bir dilde yazılmış hâlidir.</p><p>Evet. Aynı algoritma Python, Java ya da C ile yazılabilir. Söz dizimi değişir, izlenen adımlar aynı kalır.</p>'),
dict(tur='mc', konu=I, ad='Kabuk ve Dosya', soru='<p class="dsq-q">Bir <code>.py</code> dosyasında yalnız <code>7 + 5</code> satırı vardır. Dosya çalıştırıldığında ne olur?</p>',
     sik=['Ekrana <code>12</code> yazılır', '<code>SyntaxError</code> oluşur', 'Ekrana <code>7 + 5</code> yazılır', 'Ekrana bir şey yazılmaz'], dogru=3,
     neden='Toplama yapılır, ancak sonuç yazdırılmaz. Sonucu kendiliğinden gösteren, etkileşimli kabuktur; dosyada <code>print(7 + 5)</code> gerekir.'),
dict(tur='kod', konu=C, ad='sep ve end', yan=True, soru='<p class="dsq-q">Programın çıktısı nedir?</p>[[py yalniz]]\nprint(1, 2, 3, sep="+")\nprint("Sonuç", end=": ")\nprint(1 + 2 + 3)\nprint("1 + 2")\n[[/py]]',
     cevap='<pre>1+2+3\nSonuç: 6\n1 + 2</pre><ul><li><code>sep="+"</code> değerlerin arasına boşluk yerine artı işareti koyar.</li><li><code>end=": "</code> satır sonunu kaldırır; 6 aynı satıra yazılır.</li><li>Tırnak içindeki <code>1 + 2</code> metindir, hesaplanmaz.</li></ul>'),
dict(tur='iz', konu=C, ad='Değer Ne Zaman Değişir?', soru='<p class="dsq-q">Her adımdan sonra değişkenlerin değeri nedir? Program ne yazar?</p>',
     kod='[[iz]]\na = 4  #: <code>a</code> 4 oldu.\nb = a + 1  #: Sağ taraf o anki <code>a</code> ile hesaplandı.\na = b * 2  #: <code>a</code> yeni değer aldı; <code>b</code> aynı kaldı.\nprint(a, b)  #: Son değerler yazıldı.\n[[/iz]]'),
dict(tur='mc', konu=C, ad='Yorum Satırı', soru='<p class="dsq-q">Yorumlarla ilgili hangi ifade <strong>yanlıştır</strong>?</p>',
     sik=['<code>#</code> işaretinden satır sonuna kadar sürer', 'Çalıştırılan komutlar arasında yer almaz', 'Sayısı arttıkça program belirgin biçimde yavaşlar', 'Kodun amacını okuyana anlatmak için yazılır'], dogru=2,
     neden='Yorumlar bayt koduna geçmez; programın çalışma hızını etkilemez.'),
dict(tur='mc', konu=C, ad='Kaç Satır?', soru='<p class="dsq-q">Program ekrana kaç satır yazar?</p>[[py yalniz]]\nprint("Ocak\\nŞubat")\nprint("Mart", end=" ")\nprint("Nisan\\nMayıs")\n[[/py]]',
     sik=['3', '4', '5', '6'], dogru=1,
     neden='<code>\\n</code> metni iki satıra böler. <code>end=" "</code> satır sonunu kaldırdığı için Mart ile Nisan aynı satırda kalır: Ocak, Şubat, Mart Nisan, Mayıs.'),
dict(tur='kod', konu=G, ad='input ve Toplama', yan=True, soru='<p class="dsq-q">Kullanıcı sırayla 4 ve 6 yazarsa çıktı ne olur? Programın 10 yazması için ne değiştirilmelidir?</p>[[py yalniz girdi="4|6"]]\nx = input()\ny = input()\nprint(x + y)\n[[/py]]',
     cevap='<p>Çıktı <strong><code>46</code></strong> olur. <code>input</code> dizgi verir; <code>+</code> iki dizgiyi uç uca ekler.</p><p>Değerler okunurken sayıya çevrilmelidir:</p><pre>x = int(input())\ny = int(input())</pre>'),
dict(tur='klasik', konu=G, ad='Ortalama Hız', yan=True, soru='<p class="dsq-q">Gidilen yolu kilometre, geçen süreyi saat olarak okuyup ortalama hızı yazan bir program yazın. Süre kesirli olabilir.</p>',
     cevap='[[py girdi="210|2.5"]]\nyol = float(input("Yol (km): "))\nsure = float(input("Süre (saat): "))\nhiz = yol / sure\nprint("Ortalama hız:", hiz, "km/sa")\n[[/py]]<p>Hız, yolun süreye bölümüdür. Süre 2.5 gibi bir değer alabildiği için <code>int</code> değil, <code>float</code> kullanılır.</p>'),
dict(tur='mc', konu=H, ad='Hata Türü', soru='<p class="dsq-q"><code>int("on iki")</code> ifadesi hangi hatayı verir?</p>',
     sik=['<code>SyntaxError</code>', '<code>NameError</code>', '<code>ValueError</code>', '<code>TypeError</code>'], dogru=2,
     neden='<code>int</code> dizgi alabilir, yani tip uygundur; ancak bu metin rakamlarla yazılmış bir sayı değildir. Tipi doğru, değeri uygun olmayan durumda <code>ValueError</code> oluşur.'),
dict(tur='kod', konu=H, ad='Eksik Tırnak', soru='<p class="dsq-q">Son satır neden hata verir? İletide geçen ad nereden gelmektedir?</p>[[py hata]]\nsehir = "Rize"\nprint("Şehir:", sehir)\nprint(Yağmurlu)\n[[/py]]',
     cevap='<p><code>Yağmurlu</code> tırnak içinde olmadığı için dizgi değil, değişken adı sayılır. Bu adla bir değer tanımlanmadığından <code>NameError</code> oluşur. Doğrusu <code>print("Yağmurlu")</code> yazmaktır. İkinci satırdaki <code>sehir</code> ise tanımlı bir addır, tırnaksız yazılması gerekir.</p>'),
dict(tur='kod', konu=H, ad='Hata İletisini Okumak', soru='<p class="dsq-q">Aşağıdaki program neden hata verir? Hatadan önce hangi satırlar çalışmıştır, bu nereden anlaşılır?</p>[[py hata]]\nad = "Deniz"\nprint("Merhaba", ad)\nprint("Yaş: " + 20)\n[[/py]]',
     cevap='<p>İlk iki satır çalışmıştır; <code>Merhaba Deniz</code> çıktısı bunu gösterir. Üçüncü satırda dizgi ile tam sayı <code>+</code> ile birleştirilemediği için <code>TypeError</code> oluşur. İletide dizgi <code>str</code>, tam sayı <code>int</code> adıyla geçer. <code>print("Yaş:", 20)</code> yazılması yeterlidir.</p>'),
dict(tur='klasik', konu=H, ad='Mantık Hatası', yan=True, soru='<p class="dsq-q">Program 150 dakikayı saat ve dakika olarak yazmalıdır. Çalışır, ama sonuç yanlıştır. Hata nerededir?</p>[[py]]\ntoplam = 150\nsaat = toplam // 60\ndakika = toplam - 60\nprint(saat, "saat", dakika, "dakika")\n[[/py]]',
     cevap='<p>Kalan dakika için 60 yalnız bir kez çıkarılmıştır. Doğrusu, tam saatlerin tamamını çıkarmaktır:</p><pre>dakika = toplam % 60</pre><p>150 = 2 × 60 + 30 olduğu için sonuç 2 saat 30 dakikadır. Python ileti vermez, çünkü kod kurallara uygundur.</p>'),
]
