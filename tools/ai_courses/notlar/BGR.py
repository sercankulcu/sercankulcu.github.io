# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 22 ders notu, Bilgisayar Grafiği: homojen koordinatlar ve dönüşümler, izdüşüm, rasterleştirme ve z-tampon, aydınlatma ve ışın izleme, çözümlü örnekler.',
    lead=('Bir oyunda kameranın önünden geçen karakterin ekranda doğru yerde, doğru büyüklükte ve doğru ışıkla görünmesi için '
          'her karede milyonlarca küçük hesap yapılır. Bilgisayar grafiği bu hesapların dersidir: bir sahneyi üçgenler, '
          'matrisler ve ışık denklemleriyle tanımlamak, sonra bunu ekrandaki piksellere dönüştürmek. Bu not dersi tanıtır ve '
          'dersin üç çekirdek fikrini, yani dönüşümleri, üçgenden piksele giden yolu ve ışığın hesaplanmasını, elle '
          'çözülebilen küçük örneklerle gösterir.'),
    ciktilar=[
        ('Sahne ve görüntü', 'Bir sahneyi geometri, malzeme, ışık ve kamera olarak tanımlamak; grafiği bilgisayarlı '
                             'görünün tersi olarak açıklamak.'),
        ('Dönüşümler', 'Öteleme, döndürme ve ölçeklemeyi homojen koordinatlarla matris olarak yazmak ve bileşik bir '
                       'dönüşümü bir noktaya uygulamak.'),
        ('Üçgenden piksele', 'Perspektif bölmesini, ağırlık merkezli koordinatları ve z-tamponu küçük bir örnekte elle '
                             'işletmek.'),
        ('Aydınlatma', 'Phong modelinin ortam, yayınık ve parlak bileşenlerini hesaplamak; bir ışının küreyi kesip '
                       'kesmediğini ikinci derece denklemle bulmak.'),
        ('Dersin yeri', 'Bilgisayar grafiğini bilgisayarlı görü, görüntü işleme, üretken modeller ve GPU programlamadan '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Bilgisayarlı görüde elimizde bir görüntü vardır ve ondan sahneyi çıkarmaya çalışırız. Bilgisayar grafiğinde yön '
        'tersine döner: sahne bilinir, görüntü hesaplanır. Sahne dört şeyle tanımlanır: nesnelerin <em>geometrisi</em>, '
        'yüzeylerin <em>malzemesi</em>, <em>ışıklar</em> ve bir <em>kamera</em>. Dersin sorusu, bu dört şey verildiğinde '
        'her pikselin rengini hem doğru hem de yeterince hızlı nasıl hesaplayacağımızdır.',
        '"Yeterince hızlı" ifadesi dersin ikinci yarısını belirler. Bir oyun her kareyi saniyenin altmışta birinde '
        'üretmek zorundadır; bu yüzden gerçek zamanlı grafik, ışığı kaba ama çok hızlı bir yaklaşımla hesaplar ve işi '
        'grafik işlemcisinin (GPU) binlerce çekirdeğine dağıtır. Bir sinema filmi ise kare başına dakikalar harcayabilir; orada ışığın '
        'fiziği çok daha sadık hesaplanır. Aynı sahne için iki yaklaşım vardır ve ders ikisini de tanıtır.',
        ('h3', 'İki temel yaklaşım'),
        '<strong>Rasterleştirme</strong> nesne merkezlidir: her üçgenin ekranda hangi pikselleri kapladığı bulunur. '
        '<strong>Işın izleme</strong> piksel merkezlidir: her piksel için kameradan bir ışın gönderilir ve ışının ilk '
        'çarptığı yüzey aranır. Rasterleştirme hızlıdır ve grafik kartlarının temelidir; ışın izleme gölge, yansıma ve '
        'kırılmayı doğal biçimde verir ama daha pahalıdır. Aşağıdaki üç çekirdek bölüm bu iki yolun ortak matematiğini '
        'kurar: dönüşümler, rasterleştirme ve ışık hesabı.',
    ],
    cekirdek=[
        dict(baslik='Homojen koordinatlar ve dönüşümler', govde=[
            'Bir nesneyi yerleştirmek, döndürmek ya da büyütmek, köşelerinin koordinatlarına bir dönüşüm uygulamaktır. '
            'Döndürme ve ölçekleme bir matrisle çarpmaya indirgenir; ama öteleme koordinatlara bir sayı <em>eklemektir</em> '
            've doğrusal bir çarpma değildir. Çözüm, noktaya fazladan bir koordinat eklemektir: 2B nokta '
            '<span class="m">(x, y)</span> yerine <span class="m">(x, y, 1)</span> yazılır. Böylece üç dönüşümün hepsi '
            'aynı biçimde, bir matris çarpımı olur ve art arda uygulanan dönüşümler tek bir matriste birleştirilebilir.',
            ('tanim', 'Homojen koordinat', 'Bir noktanın 2B\'deki <span class="m">(x, y)</span> değeri '
             '<span class="m">(x, y, 1)</span> sütun vektörü olarak yazılır. Öteleme '
             '<span class="m">T(t<sub>x</sub>, t<sub>y</sub>)</span> matrisinin son sütunu '
             '<span class="m">(t<sub>x</sub>, t<sub>y</sub>, 1)</span> olur; <span class="m">θ</span> açılı döndürme '
             '<span class="m">R(θ) = [[cos θ, −sin θ, 0], [sin θ, cos θ, 0], [0, 0, 1]]</span> olur (her iç köşeli parantez '
             'matrisin bir satırıdır). Ölçekleme <span class="m">S</span>, köşegeninde büyütme katsayılarını taşır. 3B\'de aynı fikir 4×4 matrislerle '
             'kullanılır.'),
            ('ornek', 'Döndür, sonra ötele', '<p><span class="m">P = (2, 1)</span> noktasını önce orijin etrafında '
             '90° döndürüp sonra <span class="m">(4, 1)</span> kadar öteleyelim.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Döndürme matrisi.</strong> <span class="m">R(90°) = [[0, −1, 0], [1, 0, 0], [0, 0, 1]]</span>, '
             'çünkü <span class="m">cos 90° = 0</span>, <span class="m">sin 90° = 1</span>.</li>'
             '<li><strong>Öteleme matrisi.</strong> <span class="m">T = [[1, 0, 4], [0, 1, 1], [0, 0, 1]]</span>.</li>'
             '<li><strong>Birleştirme.</strong> Önce <span class="m">R</span>, sonra <span class="m">T</span> '
             'uygulanacağı için <span class="m">M = T · R = [[0, −1, 4], [1, 0, 1], [0, 0, 1]]</span>; matris çarpımında '
             'ilk uygulanan en sağda yazılır.</li>'
             '<li><strong>Noktaya uygulama.</strong> Her satır noktayla karşılıklı çarpılıp toplanır: <span class="m">M · (2, 1, 1) = (0·2 − 1·1 + 4, 1·2 + 0·1 + 1, 1) '
             '= (3, 3, 1)</span>.</li>'
             '<li><strong>Kontrol.</strong> Adım adım: <span class="m">R · P = (−1, 2)</span>, sonra '
             '<span class="m">(−1 + 4, 2 + 1) = (3, 3)</span>. Sonuç aynıdır.</li></ol>'
             '<p>Birleşik matris bir kez hesaplanır; sonra bir nesnenin binlerce köşesine tek bir çarpımla uygulanır. '
             'Grafik kartlarının dönüşümleri bu kadar ucuz yapabilmesinin nedeni budur.</p>'),
            'Gerçek bir sahnede nesne uzayından ekrana giden yol bu matrislerin çarpımıdır: <em>model</em> matrisi nesneyi '
            'dünyaya yerleştirir, <em>görüş</em> matrisi dünyayı kameraya göre ifade eder, <em>izdüşüm</em> matrisi 3B\'yi '
            'ekrana getirir. Üçünün çarpımına model-görüş-izdüşüm dönüşümü denir.',
            ('hata', '<p>Dönüşümlerin sırasını önemsememek. Aynı iki dönüşümü ters sırayla, yani önce '
             '<span class="m">(4, 1)</span> ötelemeyi, sonra 90° döndürmeyi uygularsak '
             '<span class="m">P = (2, 1)</span> önce <span class="m">(6, 2)</span> olur, sonra <span class="m">(−2, 6)</span> '
             'noktasına gider; öncekinden, <span class="m">(3, 3)</span> noktasından, çok farklı bir yer. Matris çarpımı '
             'değişmeli değildir: <span class="m">T · R ≠ R · T</span>.</p>'),
        ]),
        dict(baslik='Üçgenden piksele: izdüşüm, rasterleştirme, z-tampon', govde=[
            'Kameranın baktığı yönün <span class="m">z</span> ekseni olduğunu ve görüntü düzleminin kameradan '
            '<span class="m">d</span> uzaklıkta durduğunu düşünelim. Kamera uzayındaki bir '
            '<span class="m">(x, y, z)</span> noktası ekranda <span class="m">(d·x/z, d·y/z)</span> noktasına düşer: '
            '<em>perspektif bölmesi</em>. Uzaklık <span class="m">z</span> büyüdükçe nesne küçülür; yakın nesneler büyük, '
            'uzaktakiler küçük görünür.',
            ('ornek', 'Perspektif bölmesi', '<p><span class="m">d = 1</span> alalım. '
             '<span class="m">A = (2, 1, 4)</span> noktası <span class="m">(2/4, 1/4) = (0,5; 0,25)</span> noktasına '
             'düşer. Aynı noktayı yarı uzaklığa, <span class="m">B = (2, 1, 2)</span> konumuna getirirsek '
             '<span class="m">(2/2, 1/2) = (1; 0,5)</span> olur: ekrandaki konum iki katına çıkar, nesne iki kat büyük '
             'görünür.</p>'),
            'Köşeler ekrana düştükten sonra rasterleştirme, her üçgenin hangi pikselleri kapladığını bulur. Bir pikselin '
            'merkezinin üçgenin içinde olup olmadığı <strong>ağırlık merkezli koordinatlarla</strong> sınanır. Köşeleri '
            '<span class="m">A, B, C</span> olan üçgende bir nokta '
            '<span class="m">P = λ<sub>A</sub>A + λ<sub>B</sub>B + λ<sub>C</sub>C</span> biçiminde yazılır ve '
            '<span class="m">λ<sub>A</sub> + λ<sub>B</sub> + λ<sub>C</sub> = 1</span> olur. Üç ağırlığın hepsi '
            'negatif değilse nokta üçgenin içindedir. Aynı ağırlıklar köşelerdeki renk, doku koordinatı (yüzeye giydirilen '
            'resimdeki yer) ve derinlik değerlerini piksele yaymak için de kullanılır.',
            ('ornek', 'Bir piksel, iki üçgen', '<p>Ekran köşeleri <span class="m">A = (0, 0), B = (4, 0), C = (0, 4)</span> '
             'olan üçgeni ve <span class="m">(1, 1)</span> piksel merkezini alalım. Köşelerin kamera uzaklıkları '
             '<span class="m">z<sub>A</sub> = 2, z<sub>B</sub> = 6, z<sub>C</sub> = 10</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ağırlıklar.</strong> Bu üçgende <span class="m">λ<sub>B</sub> = x/4 = 0,25</span> ve '
             '<span class="m">λ<sub>C</sub> = y/4 = 0,25</span>; <span class="m">λ<sub>A</sub> = 1 − 0,25 − 0,25 = 0,5</span>. '
             'Hepsi negatif değil, piksel üçgenin içinde.</li>'
             '<li><strong>Derinlik.</strong> Perspektifte ekranda doğrusal değişen büyüklük <span class="m">z</span> '
             'değil <span class="m">1/z</span>\'dir: <span class="m">1/z = 0,5/2 + 0,25/6 + 0,25/10 ≈ 0,3167</span>, '
             'yani <span class="m">z ≈ 3,16</span>.</li>'
             '<li><strong>Z-tampon.</strong> Tampon başta sonsuzdur; piksele 3,16 yazılır ve üçgenin rengi çerçeve '
             'tamponuna (ekrana gidecek renkleri tutan belleğe) konur. Sonra başka bir üçgen aynı piksele <span class="m">z = 4</span> ile gelir. '
             '<span class="m">4 &gt; 3,16</span> olduğu için arkada kalır ve atılır. Gelen üçgen '
             '<span class="m">z = 2,5</span> ile gelseydi tamponu ve rengi o güncellerdi.</li></ol>'
             '<p>Z-tampon, üçgenleri sıraya dizmeden görünürlüğü çözer: her piksel yalnızca o ana kadarki en yakın '
             'derinliği ve rengi saklar.</p>'),
            ('hata', '<p>Köşelerin arasındaki derinliği ekranda doğrusal değişiyormuş gibi hesaplamak (doğrusal enterpolasyon). Yukarıdaki üçgende köşe derinliklerini doğrudan '
             'ağırlıklarla toplarsak <span class="m">0,5·2 + 0,25·6 + 0,25·10 = 5</span> bulunur; doğru değer ise '
             'yaklaşık 3,16\'dır. Perspektifte ekran koordinatları ile derinlik arasındaki ilişki doğrusal değildir, '
             '<span class="m">1/z</span> doğrusaldır. Aynı hata doku koordinatlarında da dokunun eğrilmesine yol açar; '
             'bu yüzden grafik kartları perspektife göre düzeltilmiş enterpolasyon uygular.</p>'),
        ]),
        dict(baslik='Aydınlatma ve ışın izleme', govde=[
            'Bir yüzeyin pikselde hangi renkte görüneceği ışıkla belirlenir. En yaygın basit model <strong>Phong '
            'modelidir</strong>: renk üç bileşenin toplamıdır. <em>Ortam</em> bileşeni her yere ulaşan dolaylı ışığı '
            'sabit bir değerle taklit eder. <em>Yayınık</em> (diffuse) bileşen mat yüzeyin ışığı her yöne eşit '
            'saçmasıdır; ışık yüzeye ne kadar dik gelirse o kadar parlaktır (Lambert yasası). <em>Parlak yansıma</em> '
            '(specular) bileşeni, ışığın aynadaki gibi yansıdığı yöne bakan göz için parlak lekeyi verir.',
            ('tanim', 'Phong modeli', '<p><span class="m">I = k<sub>a</sub> + k<sub>d</sub> · max(0, n·L) + '
             'k<sub>s</sub> · max(0, R·V)<sup>p</sup></span> (ışık şiddeti 1 iken). Burada <span class="m">k<sub>a</sub>, '
             'k<sub>d</sub>, k<sub>s</sub></span> yüzeyin ortam, yayınık ve parlak katsayıları, <span class="m">n</span> '
             'yüzey normali, yani yüzeye dik birim vektör, '
             '<span class="m">L</span> ışığa, <span class="m">V</span> kameraya giden birim vektör, '
             '<span class="m">R = 2(n·L)n − L</span> ışığın yansıma yönü, <span class="m">p</span> parlaklık '
             'üssüdür; büyük <span class="m">p</span> daha küçük ve keskin leke verir. <span class="m">n·L</span> iç '
             'çarpımdır: karşılıklı bileşenler çarpılıp toplanır. Birim vektörlerde bu sayı aradaki açının '
             'kosinüsüdür.</p>'),
            ('ornek', 'Bir pikselin parlaklığı', '<p>Normal <span class="m">n = (0, 0, 1)</span>, kamera '
             '<span class="m">V = (0, 0, 1)</span> yönünde, ışık yüzeye 45° geliyor: '
             '<span class="m">L = (1, 0, 1)/√2 ≈ (0,707; 0; 0,707)</span>. Katsayılar '
             '<span class="m">k<sub>a</sub> = 0,1, k<sub>d</sub> = 0,8, k<sub>s</sub> = 0,5, p = 8</span>; ışık şiddeti 1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Yayınık.</strong> <span class="m">n·L = 0,707</span>; '
             '<span class="m">0,8 · 0,707 ≈ 0,566</span>.</li>'
             '<li><strong>Yansıma yönü.</strong> <span class="m">R = 2 · 0,707 · (0, 0, 1) − L = (−0,707; 0; 0,707)</span>.</li>'
             '<li><strong>Parlak.</strong> <span class="m">R·V = 0,707</span>; '
             '<span class="m">0,707<sup>8</sup> = 0,0625</span>; <span class="m">0,5 · 0,0625 ≈ 0,031</span>.</li>'
             '<li><strong>Toplam.</strong> <span class="m">I = 0,1 + 0,566 + 0,031 ≈ 0,70</span>.</li></ol>'
             '<p>Parlak bileşen küçüktür çünkü kamera yansıma yönünden 45° uzaktadır; ışığı kameraya doğru yansıtan '
             'bir yüzeyde <span class="m">R·V</span> 1\'e yaklaşır ve parlak leke belirir.</p>'),
            ('h3', 'Işın izleme: ışın ile küre'),
            'Işın izlemede kameradan her piksele bir ışın gönderilir: '
            '<span class="m">p(t) = o + t·d</span>, <span class="m">o</span> başlangıç, <span class="m">d</span> birim '
            'yön, <span class="m">t ≥ 0</span> uzaklıktır. Merkezi <span class="m">c</span>, yarıçapı '
            '<span class="m">r</span> olan kürenin yüzeyi <span class="m">|p − c|<sup>2</sup> = r<sup>2</sup></span> '
            'denklemini sağlar. Işının noktasını buraya koyarsak <span class="m">t</span> için ikinci derece denklem '
            'çıkar: <span class="m">t<sup>2</sup> + 2(d·(o−c))t + |o−c|<sup>2</sup> − r<sup>2</sup> = 0</span>. '
            '<span class="m">B = d·(o−c)</span> ve <span class="m">C = |o−c|<sup>2</sup> − r<sup>2</sup></span> dersek '
            'denklem <span class="m">t<sup>2</sup> + 2Bt + C = 0</span>, diskriminant <span class="m">4B<sup>2</sup> − 4C</span> '
            'olur. Diskriminant negatifse ışın küreyi ıskalar; değilse küçük pozitif kök ilk çarpma noktasıdır.',
            ('ornek', 'Işın küreyi keser mi?', '<p>Bu kez kamera orijinde durup −z yönüne baksın; küre merkezi <span class="m">c = (0, 0, −5)</span> ve '
             'yarıçap 1. Işın yönü <span class="m">d = (0, 0, −1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Katsayılar.</strong> <span class="m">o − c = (0, 0, 5)</span>; '
             '<span class="m">B = d·(o−c) = −5</span>; <span class="m">C = |o−c|<sup>2</sup> − 1 = 24</span>. '
             'Denklem <span class="m">t<sup>2</sup> − 10t + 24 = 0</span>.</li>'
             '<li><strong>Diskriminant.</strong> <span class="m">100 − 96 = 4 &gt; 0</span>, ışın küreyi keser.</li>'
             '<li><strong>Kökler.</strong> <span class="m">t = (10 ± 2)/2 = 4</span> ve <span class="m">6</span>. '
             'İlk çarpma <span class="m">t = 4</span> ile <span class="m">(0, 0, −4)</span> noktasındadır, küreye girdiği '
             'yerdir; <span class="m">t = 6</span> çıktığı yerdir.</li>'
             '<li><strong>Normal.</strong> Çarpma noktasında <span class="m">n = (p − c)/r = (0, 0, 1)</span>; bu normal '
             'Phong denklemine girer.</li>'
             '<li><strong>Iskalayan ışın.</strong> Yön <span class="m">(0,6; 0; −0,8)</span> alınırsa '
             '<span class="m">B = −4</span>, denklem <span class="m">t<sup>2</sup> − 8t + 24 = 0</span> ve '
             'diskriminant <span class="m">64 − 96 = −32 &lt; 0</span>: küreye çarpmaz.</li></ol>'
             '<p>Işın izleyici bu sınamayı her piksel ve her nesne için yapar, en küçük pozitif <span class="m">t</span>\'yi '
             'saklar, çarpma noktasında Phong ile rengi hesaplar. Gölge için çarpma noktasından ışığa bir ışın daha '
             'gönderilir: arada bir şey varsa nokta gölgededir.</p>'),
            ('hata', '<p><span class="m">n·L</span> negatif çıktığında onu olduğu gibi toplamak. Işık yüzeyin arkasından '
             'geliyorsa <span class="m">n·L &lt; 0</span> olur ve yüzey <em>karanlık</em> olmalıdır, ışığı '
             '"eksiltmemelidir". Bu yüzden formülde <span class="m">max(0, ·)</span> vardır. Aynı biçimde ışın '
             'denkleminde negatif <span class="m">t</span> kameranın arkasındaki bir çarpmadır ve atılır.</p>'),
        ]),
    ],
    ozet=[
        'Bilgisayar grafiği, geometri, malzeme, ışık ve kamerayla tanımlı bir sahneden görüntü üretir; bilgisayarlı '
        'görünün tersidir.',
        'Homojen koordinatlarla öteleme, döndürme ve ölçekleme birer matris olur ve çarpılarak birleştirilir; sıra '
        'önemlidir (<span class="m">T·R ≠ R·T</span>).',
        'Perspektifte <span class="m">(x, y, z)</span> noktası <span class="m">(d·x/z, d·y/z)</span> noktasına düşer; '
        'rasterleştirme ağırlık merkezli koordinatlarla pikselleri bulur, z-tampon her pikselde en yakın yüzeyi tutar.',
        'Phong modeli rengi ortam, yayınık ve parlak bileşenlerin toplamı olarak hesaplar; yayınık bileşen '
        '<span class="m">n·L</span> ile orantılıdır.',
        'Işın izleme her pikselden bir ışın gönderip en yakın çarpmayı arar; ışın ile küre ikinci derece denklemle '
        'çözülür. Rasterleştirme hızlıdır, ışın izleme gölge ve yansımayı doğal verir.',
    ],
    sorular=[
        ('<span class="m">(1, 1)</span> noktasına önce 2 katı ölçekleme, sonra <span class="m">(2, 3)</span> öteleme '
         'uygulanıyor. Sonuç nedir? Sıra ters olursa ne olur?',
         'Önce ölçekleme: <span class="m">(2, 2)</span>; sonra öteleme: <span class="m">(4, 5)</span>. Matris olarak '
         '<span class="m">T · S</span>. Sıra ters olursa önce öteleme <span class="m">(3, 4)</span>, sonra ölçekleme '
         '<span class="m">(6, 8)</span>; sonuç farklıdır.'),
        ('<span class="m">d = 1</span> iken <span class="m">(3, 6, 3)</span> noktasının ekran konumu nedir? '
         'x ve y aynı kalıp <span class="m">z = 6</span> olursa ne olur?',
         '<span class="m">(3/3, 6/3) = (1, 2)</span>. <span class="m">z = 6</span> olursa '
         '<span class="m">(3/6, 6/6) = (0,5; 1)</span>: konum yarıya iner, nokta merkeze yaklaşır.'),
        ('Ekran köşeleri <span class="m">(0, 0), (6, 0), (0, 6)</span> olan üçgende <span class="m">(3; 1,5)</span> ve '
         '<span class="m">(4, 4)</span> noktaları üçgenin içinde midir? (Bu üçgende '
         '<span class="m">λ<sub>B</sub> = x/6, λ<sub>C</sub> = y/6</span>.)',
         '<span class="m">(3; 1,5)</span> için <span class="m">λ<sub>B</sub> = 0,5, λ<sub>C</sub> = 0,25, '
         'λ<sub>A</sub> = 0,25</span>: hepsi negatif değil, içinde. <span class="m">(4, 4)</span> için '
         '<span class="m">λ<sub>B</sub> = λ<sub>C</sub> = 2/3</span>, <span class="m">λ<sub>A</sub> = −1/3 &lt; 0</span>: dışında.'),
        ('Bir yüzeyde <span class="m">k<sub>d</sub> = 0,6</span>, ışık şiddeti 1. Işık yüzeye normal ile 60° açı '
         'yapıyorsa ve 90° yapıyorsa yayınık katkı nedir? (<span class="m">cos 60° = 0,5</span>)',
         '60°: <span class="m">0,6 · 0,5 = 0,3</span>. 90°: <span class="m">cos 90° = 0</span>, katkı 0; ışık yüzeye '
         'sıyırarak gelir ve yüzeyi aydınlatmaz.'),
        ('Işın orijinden <span class="m">(0, 0, −1)</span> yönünde çıkıyor; küre merkezi <span class="m">(0, 0, −10)</span>, '
         'yarıçapı 2. İlk çarpma noktası nerededir?',
         '<span class="m">o − c = (0, 0, 10)</span>; denklem <span class="m">t<sup>2</sup> − 20t + 96 = 0</span> '
         '(<span class="m">|o−c|<sup>2</sup> − r<sup>2</sup> = 100 − 4</span>). Diskriminant '
         '<span class="m">400 − 384 = 16</span>; <span class="m">t = (20 ± 4)/2 = 8, 12</span>. İlk çarpma '
         '<span class="m">t = 8</span>, nokta <span class="m">(0, 0, −8)</span>.'),
        ('Bir ekip bir fotoğraftan nesnenin 3B şeklini çıkarmak, bir başka ekip ise elindeki 3B modelden bir görüntü '
         'üretmek istiyor. Hangisi bilgisayar grafiği, hangisi bilgisayarlı görü sorusudur?',
         'Fotoğraftan şekil çıkarmak bilgisayarlı görüdür: görüntüden sahneye. Modelden görüntü üretmek bilgisayar '
         'grafiğidir: sahneden görüntüye. İkisi aynı kamera modelini paylaşır ama zıt yönde çalışır.'),
    ],
    ileri=[
        'S. Marschner ve P. Shirley, <em>Fundamentals of Computer Graphics</em> (4. baskı, 2016): dönüşümleri, '
        'rasterleştirmeyi, ışın izlemeyi ve gölgelendirmeyi ders kitabı düzeyinde anlatır.',
        'T. Akenine-Möller ve ark., <em>Real-Time Rendering</em> (4. baskı, 2018): bu notun rasterleştirme ve '
        'aydınlatma kesimlerindeki fikirlerin gerçek zamanlı uygulamasını, GPU boru hattıyla birlikte ayrıntılı işler.',
        'M. Pharr, W. Jakob ve G. Humphreys, <em>Physically Based Rendering</em> (4. baskı, 2023): ışın izlemeden '
        'fiziğe dayalı görüntülemeye geçişi, çalışan bir görüntüleyicinin kaynak koduyla birlikte gösterir.',
    ],
)
