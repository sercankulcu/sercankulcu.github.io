# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 18 ders notu, Bilgisayarlı Görü: kamera modeli ve stereo derinlik, köşe öznitelikleri, eşleme ve RANSAC, nesne bulmayı IoU ve AP ile değerlendirme.',
    lead=('Telefonunuzun kamerası bir yüzü kareye alıp odaklandığında, bir otomobil ön kameradan yayayı fark edip fren '
          'uyarısı verdiğinde, bilgisayar yalnızca bir sayı tablosuna bakmaktadır; ama bu tablodan "orada biri var ve 8 '
          'metre uzakta" sonucunu çıkarır. Bilgisayarlı görü, piksellerden anlama giden bu yolun dersidir: görüntünün '
          'nasıl oluştuğunu geometriyle anlamak, görüntüde güvenilir noktalar ve desenler bulmak, nesneleri tanıyıp '
          'yerlerini söylemek ve başarıyı dürüstçe ölçmek. Bu not dersi tanıtır ve üç çekirdek fikrini elle '
          'hesaplanabilen küçük örneklerle gösterir.'),
    ciktilar=[
        ('Kamera modeli', 'İğne deliği modeliyle bir üç boyutlu noktanın görüntüdeki piksel konumunu hesaplamak.'),
        ('Stereo derinlik', 'Farklılıktan (disparite) derinliği bulmak ve uzaklaştıkça derinlik hatasının neden büyüdüğünü '
                            'göstermek.'),
        ('Öznitelikler', 'Yapı tensöründen köşe, kenar ve düz bölgeyi Harris ölçütüyle ayırt etmek; oran sınamasını ve '
                         'RANSAC\'ın yineleme sayısını hesaplamak.'),
        ('Değerlendirme', 'İki kutunun IoU değerini, artık kutuları ayıklayan bir adımı ve ortalama kesinliği (AP) elle '
                          'hesaplamak.'),
        ('Dersin yeri', 'Bilgisayarlı görüyü görüntü işleme, derin öğrenme, bilgisayar grafiği ve örüntü tanımadan '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Bir görüntü, dünyadan kaybolmuş bir boyutla gelir: kamera üç boyutlu sahneyi iki boyutlu bir tabloya düşürür ve '
        'derinlik bu sırada yitirilir. Bilgisayarlı görünün sorusu, bu kaybı geri almak ve tablodan anlamlı bir sonuç '
        'çıkarmaktır: sahnede hangi nesneler var, nerede duruyorlar, kameradan ne kadar uzaktalar. Sorunun zor yanı '
        'aynı nesnenin ışığa, bakış açısına ve arka plana göre çok farklı piksel desenleri üretmesidir; insan gözü bunu '
        'zahmetsizce çözer, bilgisayar için bir mühendislik problemidir.',
        'Dersin yöntemleri iki kökten gelir. Birincisi <strong>geometridir</strong>: kamera modeli, kalibrasyon, '
        'stereo ve çoklu görüş, görüntü ile dünya arasındaki ilişkiyi matematikle yazar. İkincisi <strong>öğrenmedir</strong>: '
        'öznitelikler ve evrişimli ağlar, görüntüden etiket, kutu ve maske üretmeyi örneklerden öğrenir. Çıktı hep '
        'görüntünün kendisi değil, ondan çıkarılan bilgidir; görüntüyü dönüştürmek '
        '<a href="Bolum_17_Goruntu_Isleme.html">Görüntü İşleme</a> dersinin konusudur.',
        ('h3', 'Üç ayrı görev, üç ayrı çıktı'),
        'Aynı fotoğraf için üç farklı soru sorulabilir. <em>Sınıflandırma</em> bütün görüntüye tek bir etiket verir '
        '("sokak sahnesi"). <em>Nesne bulma</em> her nesne için bir kutu ve bir etiket verir ("yaya, şu dikdörtgen"). '
        '<em>Bölütleme</em> her piksele bir sınıf verir ("bu piksel yol, bu piksel yaya"). Çıktı ne kadar ayrıntılıysa '
        'etiketlemesi de o kadar pahalıdır; kutu çizmek tek etiket vermekten, maske çizmek kutu çizmekten daha uzun sürer. '
        'Evrişimli ağların nasıl eğitildiği <a href="Bolum_05_Derin_Ogrenme.html">Derin Öğrenme</a> dersinde işlenir; bu '
        'derste ağlar, görü problemlerine uygulanan hazır bir araç olarak kullanılır.',
    ],
    cekirdek=[
        dict(baslik='Kamera modeli ve stereo derinlik', govde=[
            'Bir kameranın görüntü oluşturmasının en basit modeli <strong>iğne deliği modelidir</strong>: sahnedeki her '
            'nokta, kameranın merkezinden geçen bir ışın boyunca görüntü düzlemine düşer. Kamera koordinatlarında bir '
            'nokta <span class="m">(X, Y, Z)</span> ise (<span class="m">Z</span> optik eksen boyunca uzaklık, yani derinlik), '
            'oluşan piksel konumu <span class="m">Z</span>\'ye bölünerek bulunur.',
            ('tanim', 'İğne deliği izdüşümü', '<span class="m">u = f<sub>x</sub> · X / Z + c<sub>x</sub></span>, '
             '<span class="m">v = f<sub>y</sub> · Y / Z + c<sub>y</sub></span>. Burada '
             '<span class="m">f<sub>x</sub>, f<sub>y</sub></span> piksel biriminden odak uzaklığı, '
             '<span class="m">(c<sub>x</sub>, c<sub>y</sub>)</span> görüntünün asal noktasıdır (genellikle orta nokta). '
             'Bu sayılara kameranın <em>iç parametreleri</em> denir; kalibrasyon, onları ölçerek bulmaktır.'),
            ('ornek', 'Bir noktayı piksele düşürmek', '<p>Kameranın iç parametreleri '
             '<span class="m">f<sub>x</sub> = f<sub>y</sub> = 800</span> piksel ve '
             '<span class="m">(c<sub>x</sub>, c<sub>y</sub>) = (320, 240)</span> olsun. Kamera koordinatlarında '
             '<span class="m">(X, Y, Z) = (0,5; 0,25; 5)</span> metre noktası düşünelim (<span class="m">Y</span> aşağı '
             'doğru artar).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Yatay konum.</strong> <span class="m">u = 800 · 0,5 / 5 + 320 = 80 + 320 = 400</span>.</li>'
             '<li><strong>Düşey konum.</strong> <span class="m">v = 800 · 0,25 / 5 + 240 = 40 + 240 = 280</span>.</li>'
             '<li><strong>Uzaklaşınca.</strong> Aynı <span class="m">X, Y</span> ile <span class="m">Z = 10</span> '
             'alınırsa <span class="m">u = 360</span>, <span class="m">v = 260</span>: nokta görüntünün merkezine '
             'yaklaşır, yani uzaktaki cisimler küçük görünür.</li></ol>'),
            'İzdüşümde <span class="m">Z</span> paydadadır; bu yüzden tek bir görüntüden derinliği geri almak mümkün '
            'değildir. Bunun için ikinci bir bakış gerekir. <strong>Stereo görüde</strong> aynı sahneyi birbirinden '
            '<span class="m">B</span> kadar (taban çizgisi) uzak iki kamera görür. Aynı nokta iki görüntüde farklı '
            'sütunlara düşer; bu farka <em>farklılık</em> (disparite) <span class="m">d</span> denir. Kameralar aynı hizada '
            'ise:',
            ('tanim', 'Stereoda derinlik', '<span class="m">Z = f · B / d</span>. Farklılık büyükse nokta yakındır, '
             'küçükse uzaktır.'),
            ('ornek', 'Farklılıktan derinliğe', '<p><span class="m">f = 800</span> piksel, '
             '<span class="m">B = 0,12</span> m. Çarpım <span class="m">f · B = 96</span> piksel·metre.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Yakın nokta.</strong> <span class="m">d = 16</span> piksel için '
             '<span class="m">Z = 96 / 16 = 6</span> m.</li>'
             '<li><strong>Daha uzak nokta.</strong> <span class="m">d = 8</span> için '
             '<span class="m">Z = 12</span> m; <span class="m">d = 4</span> için <span class="m">Z = 24</span> m.</li>'
             '<li><strong>Bir piksellik hata.</strong> <span class="m">d = 16</span> yerine 15 ölçülürse '
             '<span class="m">Z = 6,4</span> m: hata 0,4 m. <span class="m">d = 4</span> yerine 3 ölçülürse '
             '<span class="m">Z = 32</span> m: hata 8 m.</li></ol>'
             '<p>Aynı bir piksellik hata, 6 metrede 0,4 metre, 24 metrede 8 metre yanılgı doğurur. Küçük '
             'farklılık hatalarında derinlik hatası yaklaşık uzaklığın karesiyle büyür; bu yüzden stereo kameralar yakın mesafede güvenilirdir ve uzun menzil '
             'için daha geniş taban çizgisi ya da başka algılayıcılar gerekir.</p>'),
            ('hata', '<p>Tek bir görüntünün geometrisinden derinliğin hesaplanabileceğini sanmak. Yukarıdaki kamerada '
             '<span class="m">(0,5; 0,25; 5)</span> noktası ile iki kat uzaktaki '
             '<span class="m">(1; 0,5; 10)</span> noktası da <span class="m">(u, v) = (400, 280)</span> pikseline düşer: '
             'aynı ışının üzerindeki bütün noktalar aynı pikseli verir. Derinlik, ancak ikinci bir görüntüden, '
             'nesnenin bilinen boyutundan ya da öğrenilmiş bir önsel bilgiden gelir.</p>'),
        ]),
        dict(baslik='Yerel öznitelikler: köşeler, eşleme ve RANSAC', govde=[
            'Birden çok görüntüyü ilişkilendirmek (panorama, stereo, hareketten yapı) için önce görüntüler arasında '
            'tekrar bulunabilen noktalar gerekir. Düz bir duvar parçası kolay ayırt edilmez; bir kenar boyunca kaydırılan '
            'pencere de değişmez. İyi bir öznitelik, pencerenin <strong>her yöne</strong> kaydırılmasında görünümün '
            'belirgin biçimde değiştiği yerdir: <em>köşe</em>. Harris yöntemi bunu, pencere içindeki gradyanlardan kurulan '
            '2×2\'lik bir matrisle ölçer.',
            ('tanim', 'Yapı tensörü ve Harris ölçütü', '<p>Pencere üzerinde '
             '<span class="m">M = [ ΣI<sub>x</sub><sup>2</sup>&nbsp;&nbsp;ΣI<sub>x</sub>I<sub>y</sub> ; '
             'ΣI<sub>x</sub>I<sub>y</sub>&nbsp;&nbsp;ΣI<sub>y</sub><sup>2</sup> ]</span> '
             'matrisi kurulur (<span class="m">I<sub>x</sub>, I<sub>y</sub></span> yatay ve düşey gradyanlar, yani '
             'parlaklığın iki yöndeki değişim hızıdır). '
             '<strong>Harris yanıtı</strong> <span class="m">R = det(M) − k · iz(M)<sup>2</sup></span> ile verilir; '
             '<span class="m">det</span> determinant, <span class="m">iz</span> köşegendeki sayıların toplamıdır; '
             '<span class="m">k</span> genellikle 0,04 ile 0,06 arasında seçilir. Büyük pozitif '
             '<span class="m">R</span> köşe, büyük negatif <span class="m">R</span> kenar, sıfıra yakın '
             '<span class="m">R</span> düz bölge demektir. Matrisin iki özdeğeri, parlaklığın en çok ve en az değiştiği iki '
             'dik yöndeki değişimi ölçer: ikisi de büyükse köşe, yalnızca biri büyükse kenar '
             'söz konusudur.</p>'),
            ('ornek', 'Üç pencerede Harris yanıtı', '<p><span class="m">k = 0,05</span> alalım. Üç pencerenin yapı '
             'tensörleri şöyle olsun (değerler temsilidir).</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Pencere</th><th>M</th><th>det</th>'
             '<th>iz</th><th>R</th><th>Özdeğerler</th></tr></thead><tbody>'
             '<tr><td>Köşe</td><td>[100 20; 20 80]</td><td>7600</td><td>180</td><td>5980</td>'
             '<td>112,4 ve 67,6</td></tr>'
             '<tr><td>Kenar</td><td>[200 10; 10 4]</td><td>700</td><td>204</td><td>−1380,8</td>'
             '<td>200,5 ve 3,5</td></tr>'
             '<tr><td>Düz</td><td>[2 0; 0 3]</td><td>6</td><td>5</td><td>4,75</td><td>3 ve 2</td></tr>'
             '</tbody></table></div>'
             '<p>Köşede <span class="m">R = 7600 − 0,05 · 180<sup>2</sup> = 7600 − 1620 = 5980</span>; kenarda '
             '<span class="m">R = 700 − 0,05 · 204<sup>2</sup> = 700 − 2080,8 = −1380,8</span>; düzde '
             '<span class="m">R = 6 − 0,05 · 25 = 4,75</span>. Kenarda bir özdeğer çok büyük, öbürü çok küçüktür; '
             'determinant küçük kaldığı için ölçüt negatife döner.</p>'),
            ('h3', 'Eşleme ve oran sınaması'),
            'Köşeler bulunduktan sonra her biri bir <em>tanımlayıcı</em> vektörle (SIFT, ORB) betimlenir ve iki görüntü '
            'arasında en yakın tanımlayıcılar eşlenir. Ama en yakın komşu sık sık yanlıştır, özellikle de tekrarlayan '
            'desenlerde. Lowe\'un önerdiği <strong>oran sınaması</strong>, en yakın komşunun uzaklığını ikinci en yakın '
            'komşunun uzaklığına böler ve oran yaklaşık 0,8\'den büyükse eşlemeyi atar. Bir eşlemede uzaklıklar 0,30 ve '
            '0,80 ise oran <span class="m">0,30 / 0,80 = 0,375</span> olur ve eşleme kabul edilir: en yakın komşu belirgin '
            'biçimde daha iyidir. Başka bir eşlemede 0,55 ve 0,60 ise oran <span class="m">0,917</span>\'dir ve eşleme '
            'atılır: iki aday neredeyse aynı derecede iyidir, seçim güvenilmez.',
            ('h3', 'RANSAC'),
            'Sınamadan geçen eşlemelerin içinde bile hatalı olanlar kalır. <strong>RANSAC</strong> bu aykırı değerlerle '
            'başa çıkar: veriden rastgele en az sayıda örnek seçip modeli kurar, kaç eşlemenin '
            'bu modele uyduğunu sayar, bunu yineler ve en çok desteği alan modeli seçer. Model çoğu '
            'zaman bir <em>homografidir</em>: düz bir yüzeyin iki görüntüsünü birbirine taşıyan dönüşüm; onu belirlemeye 4 '
            'eşleme yeter. Eşlemelerin doğru oranı '
            '<span class="m">w</span>, örnek boyutu <span class="m">s</span>, istenen başarı olasılığı '
            '<span class="m">p</span> ise gereken yineleme sayısı '
            '<span class="m">N = log(1 − p) / log(1 − w<sup>s</sup>)</span> olur. Eşlemelerin yarısı doğruysa '
            '(<span class="m">w = 0,5</span>), <span class="m">s = 4</span> ve <span class="m">p = 0,99</span> için '
            '<span class="m">N = log(0,01) / log(1 − 0,0625) ≈ 71,4</span>, yani 72 yineleme yeter. Doğru oranı '
            '0,7\'ye çıkarsa yalnızca 17 yineleme gerekir.',
            ('hata', '<p>En yakın komşuyu eşleme saymak ve geometrik bir doğrulama yapmamak. Görüntüde tekrarlayan bir '
             'desen (bina cephesi pencereleri) varsa pek çok eşleme yanlıştır; oran sınaması ve RANSAC birlikte, '
             'eşlemelerin tek bir geometrik dönüşümle tutarlı olup olmadığına bakarak bu yanlışları ayıklar.</p>'),
        ]),
        dict(baslik='Nesne bulmayı değerlendirmek: IoU, ayıklama ve AP', govde=[
            'Sınıflandırmada bir tahmin ya doğrudur ya yanlış; nesne bulmada ise tahmin bir <em>kutudur</em> ve '
            '"doğru" olması için gerçek kutuyla yeterince örtüşmesi gerekir. Örtüşme, iki kutunun kesişim alanının birleşim '
            'alanına oranıyla ölçülür.',
            ('tanim', 'IoU (kesişimin birleşime oranı)', '<span class="m">IoU = kesişim alanı / birleşim alanı</span>. '
             'Değer 0 ile 1 arasındadır; 1 kutuların çakıştığını, 0 hiç örtüşmediğini gösterir. Yaygın kural, '
             '<span class="m">IoU ≥ 0,5</span> olan tahmini doğru saymaktır.'),
            ('ornek', 'IoU ve artık kutuların ayıklanması', '<p>Kutular <span class="m">(x<sub>1</sub>, y<sub>1</sub>, '
             'x<sub>2</sub>, y<sub>2</sub>)</span> biçiminde verilsin. Gerçek kutu '
             '<span class="m">G = (0, 0, 10, 10)</span>; bir ağ, güvenirlikleriyle şu üç kutuyu üretiyor: '
             '<span class="m">A = (0, 0, 10, 10)</span> (0,9), <span class="m">B = (1, 1, 11, 11)</span> (0,8) ve '
             '<span class="m">C = (20, 20, 30, 30)</span> (0,7).</p>'
             '<ol class="nt-steps">'
             '<li><strong>A ile B.</strong> Kesişim <span class="m">9 × 9 = 81</span>, birleşim '
             '<span class="m">100 + 100 − 81 = 119</span>; <span class="m">IoU = 81 / 119 ≈ 0,68</span>.</li>'
             '<li><strong>Ayıklama (maksimum olmayanı bastırma, NMS).</strong> Kutular güvenirliğe göre sıralanır. A en yüksektir, tutulur. B, A ile '
             '0,68 örtüştüğü (eşik 0,5) için aynı nesnenin ikinci tahmini sayılır ve atılır. C, A ile hiç örtüşmez '
             '(IoU = 0), tutulur.</li>'
             '<li><strong>Sonuç.</strong> İki kutu kalır: A (gerçek kutuyla IoU = 1, doğru) ve C (hiçbir gerçek nesneyle '
             'örtüşmüyor, yanlış pozitif).</li></ol>'),
            'Her sınıf için bir <strong>kesinlik–duyarlılık eğrisi</strong> çizilir: tahminler güvenirliğe göre '
            'sıralanır, eşik düşürüldükçe her adımda kesinlik (kutuların ne kadarı doğru) ve duyarlılık (gerçek '
            'nesnelerin ne kadarı bulundu) hesaplanır. Eğrinin altındaki alana <strong>ortalama kesinlik</strong> '
            '(AP) denir; sınıflar üzerinden ortalaması mAP\'tir.',
            ('ornek', 'Küçük bir AP hesabı', '<p>Bir sınıfta 4 gerçek nesne var. Ağın tahminleri güvenirlikle sıralanınca '
             'sonuçları şöyle: doğru, doğru, yanlış, doğru, yanlış.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Sıra</th><th>Sonuç</th><th>Kesinlik</th>'
             '<th>Duyarlılık</th></tr></thead><tbody>'
             '<tr><td>1</td><td>doğru</td><td>1/1 = 1,00</td><td>1/4 = 0,25</td></tr>'
             '<tr><td>2</td><td>doğru</td><td>2/2 = 1,00</td><td>2/4 = 0,50</td></tr>'
             '<tr><td>3</td><td>yanlış</td><td>2/3 ≈ 0,67</td><td>0,50</td></tr>'
             '<tr><td>4</td><td>doğru</td><td>3/4 = 0,75</td><td>3/4 = 0,75</td></tr>'
             '<tr><td>5</td><td>yanlış</td><td>3/5 = 0,60</td><td>0,75</td></tr>'
             '</tbody></table></div>'
             '<p>Her duyarlılık düzeyi için o düzeyde ve daha yukarıda ulaşılan en yüksek kesinlik alınır: '
             '0,25 için 1, 0,50 için 1, 0,75 için 0,75. Dördüncü nesne hiç bulunmadığı için duyarlılık 1\'e çıkmaz. '
             'Alan <span class="m">AP = 0,25 · 1 + 0,25 · 1 + 0,25 · 0,75 = 0,6875</span>.</p>'),
            ('hata', '<p>"Ağın doğruluğu yüzde 95" gibi tek bir sayıyla yetinmek. Nesne bulmada hangi IoU eşiğinin '
             'kullanıldığı, hangi güvenirlik eşiğinde bakıldığı ve nesnenin boyutu sonucu çok değiştirir; küçük nesneler '
             'için aynı ağın AP\'si belirgin biçimde düşük çıkabilir. Güvenlik açısından kritik uygulamalarda ortalama '
             'AP yetmez, kaçırılan her yaya ayrıca sayılır.</p>'),
        ]),
    ],
    ozet=[
        'Bilgisayarlı görü, görüntüden anlam çıkarır: çıktı bir etiket, kutu, maske ya da derinliktir; görüntüyü '
        'dönüştürmek görüntü işlemenin işidir.',
        'İğne deliği modeli bir noktayı <span class="m">u = f · X / Z + c</span> ile piksele düşürür; derinlik kaybolur ve '
        'stereoda <span class="m">Z = f · B / d</span> ile geri alınır. Derinlik hatası yaklaşık uzaklığın karesiyle büyür.',
        'İyi bir öznitelik köşedir: Harris ölçütü, yapı tensörünün iki özdeğerinin de büyük olduğu pencereleri bulur.',
        'Eşlemeler oran sınamasıyla süzülür, RANSAC ise geometrik olarak tutarlı olanları seçer; gereken yineleme sayısı '
        'doğru oranından ve örnek boyutundan hesaplanır.',
        'Nesne bulma IoU ile (örtüşme), artık kutuları ayıklamayla ve kesinlik–duyarlılık eğrisinin altındaki alanla '
        '(AP, mAP) değerlendirilir.',
    ],
    sorular=[
        ('Kameranın iç parametreleri <span class="m">f = 500</span> piksel, <span class="m">(c<sub>x</sub>, c<sub>y</sub>) '
         '= (320, 240)</span>. Kamera koordinatlarında <span class="m">(X, Y, Z) = (0,4; 0,2; 4)</span> m noktası hangi '
         'piksele düşer?',
         '<span class="m">u = 500 · 0,4 / 4 + 320 = 50 + 320 = 370</span>, <span class="m">v = 500 · 0,2 / 4 + 240 = '
         '25 + 240 = 265</span>. Nokta <span class="m">(370, 265)</span> pikselindedir.'),
        ('Bir stereo çiftte <span class="m">f = 700</span> piksel, <span class="m">B = 0,5</span> m ve bir noktanın '
         'farklılığı <span class="m">d = 35</span> piksel. Derinlik kaçtır? Farklılık 1 piksel yanlış (34 ya da 36) '
         'ölçülürse derinlik ne olur?',
         '<span class="m">Z = 700 · 0,5 / 35 = 350 / 35 = 10</span> m. <span class="m">d = 34</span> için '
         '<span class="m">Z = 350 / 34 ≈ 10,29</span> m, <span class="m">d = 36</span> için '
         '<span class="m">350 / 36 ≈ 9,72</span> m. Bir piksellik hata yaklaşık 0,3 m yanılgıya yol açar; nokta '
         'uzaklaştıkça bu yanılgı büyür.'),
        ('Bir pencerenin yapı tensörü <span class="m">M = [50 0; 0 50]</span> ve <span class="m">k = 0,05</span>. Harris '
         'yanıtı kaçtır; pencere köşe, kenar ya da düz bölgeden hangisidir?',
         '<span class="m">det = 2500</span>, <span class="m">iz = 100</span>, <span class="m">R = 2500 − 0,05 · 100<sup>2'
         '</sup> = 2500 − 500 = 2000</span>. Büyük pozitif değer ve iki eşit büyük özdeğer (50 ve 50): köşe.'),
        ('Eşlemelerin yüzde 70\'i doğru, bir homografi için 4 eşleme seçiliyor ve en az bir kez hepsi doğru örnek '
         'seçilme olasılığının 0,99 olması isteniyor. Kaç RANSAC yinelemesi gerekir?',
         '<span class="m">w<sup>s</sup> = 0,7<sup>4</sup> ≈ 0,2401</span>. '
         '<span class="m">N = log(0,01) / log(1 − 0,2401) ≈ 4,605 / 0,2745 ≈ 16,8</span>; yukarı yuvarlanır: 17 '
         'yineleme.'),
        ('İki kutu <span class="m">(0, 0, 4, 4)</span> ve <span class="m">(2, 2, 6, 6)</span> veriliyor. IoU kaçtır; '
         'eşik 0,5 ise tahmin doğru sayılır mı?',
         'Kesişim <span class="m">2 × 2 = 4</span>, birleşim <span class="m">16 + 16 − 4 = 28</span>; '
         '<span class="m">IoU = 4 / 28 ≈ 0,14</span>. Eşiğin çok altında: tahmin doğru sayılmaz.'),
        ('Aşağıdakilerin her birinde çıktı sınıflandırma, nesne bulma ya da bölütleme midir? (a) "Bu fotoğraf bir '
         'plajdır." (b) Fotoğraftaki her yüz için bir dikdörtgen. (c) Bir tıbbi kesitte tümöre ait her pikselin '
         'işaretlenmesi.',
         '(a) Sınıflandırma: bütün görüntüye tek etiket. (b) Nesne bulma: nesne başına kutu ve etiket. (c) Bölütleme: '
         'piksel başına sınıf. Çıktı ne kadar ayrıntılıysa etiketli veri hazırlamak da o kadar pahalıdır.'),
    ],
    ileri=[
        'R. Szeliski, <em>Computer Vision: Algorithms and Applications</em> (2. baskı, 2022): kamera modelini, öznitelikleri, '
        'eşlemeyi ve nesne bulmayı derinlemesine ve çok sayıda örnekle ele alan başvuru kitabı.',
        'R. Hartley ve A. Zisserman, <em>Multiple View Geometry in Computer Vision</em> (2. baskı, 2004): kamera '
        'geometrisi, homografi ve stereonun matematiksel temelini verir.',
        'S. J. D. Prince, <em>Computer Vision: Models, Learning, and Inference</em> (2012): görüyü olasılıksal modeller '
        've öğrenme açısından anlatır.',
    ],
)
