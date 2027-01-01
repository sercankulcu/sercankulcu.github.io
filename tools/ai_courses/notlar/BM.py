# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 9 ders notu, Bulanık Mantık ve Bulanık Sistemler: bulanık kümeler ve işlemler, Mamdani çıkarımı ve durulaştırma, Sugeno çıkarımı ve bulanık denetim.',
    lead=('Bir klimayı kuran mühendise ustanın tarifi şöyledir: "Oda sıcak ve nemliyse fanı hızlı çalıştır, ılıksa orta '
          'çalıştır." Bu cümlede hiçbir sayı yoktur; yine de iyi bir klima bu tarife uyar. Peki 27 °C "sıcak" mıdır? '
          'Tam olarak değil, ama yalnızca "ılık" da değildir. Bulanık mantık, bu ara durumları 0 ile 1 arasında derecelerle '
          'ifade ederek sözel kuralları çalışan bir denetleyiciye çevirmenin dersidir. Bu not dersi tanıtır ve '
          'çekirdek fikirlerini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Bulanık küme', 'Üçgen ve yamuk üyelik fonksiyonlarıyla bir sıcaklık değerinin üyelik derecelerini hesaplamak; '
                         'bulanık küme işlemlerini (en küçük, en büyük, 1 − µ) uygulamak.'),
        ('Dilsel kurallar', 'Bir uzman bilgisini dilsel değişkenler ve EĞER-İSE kurallarıyla yazmak; her kuralın '
                            'tetiklenme derecesini hesaplamak.'),
        ('Mamdani çıkarımı', 'Kural sonuçlarını kırpıp birleştirmek ve sonucu ağırlık merkeziyle tek bir sayıya '
                             'durulaştırmak.'),
        ('Sugeno çıkarımı', 'Sabit sonuçlu kuralların ağırlıklı ortalamasını hesaplamak; çıktının girdiyle yumuşak '
                            'değiştiğini keskin eşik kuralıyla karşılaştırarak göstermek.'),
        ('Dersin yeri', 'Bulanık mantığı olasılıktan, uzman sistemlerden, sinir ağlarından ve robotik denetimden '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Klasik kümede bir öğe ya vardır ya yoktur: 27 °C ya "sıcak"tır ya değildir. Bu keskin ayrım, insanın '
        'kavramları kullanış biçimine uymaz. "Sıcak" kavramının keskin bir sınırı yoktur; 28 °C biraz sıcak, 30 °C epey '
        'sıcak, 38 °C kesinlikle sıcaktır. Bulanık mantık bu kısmi üyeliği ciddiye alır ve sınırı keskin bir çizgi '
        'yerine yumuşak bir geçişle gösterir.',
        'Dersin sorusu iki parçalıdır. Birincisi: belirsiz sınırlı bir kavramı nasıl bir sayıyla temsil ederiz? Cevap '
        '<em>üyelik fonksiyonudur</em>. İkincisi: bu kavramlarla yazılmış kuralları nasıl hesaplayıp sonunda '
        'sayısal bir karar üretiriz? Cevap bulanık çıkarım ve durulaştırmadır. Hesap baştan sona kesindir; belirsiz olan '
        'kavramın sınırıdır, hesabın kendisi değildir. Aynı girdi her zaman aynı çıktıyı verir.',
        ('h3', 'Aynı örnek, üç bölümde'),
        'Aşağıdaki üç çekirdek bölüm tek bir klima problemini adım adım kurar. Girdiler sıcaklık ve bağıl nemdir, '
        'çıktı fan hızıdır (yüzde olarak). Üyelik fonksiyonları dersin etkileşimli sunumundakilerle aynıdır; '
        'sunumda sıcaklığı ve nemi değiştirerek aynı sayıları görebilirsiniz. Sayılar gerçek bir klimanın ayarı değil, '
        'öğretim amaçlı değerlerdir.',
    ],
    cekirdek=[
        dict(baslik='Bulanık kümeler ve üyelik fonksiyonları', govde=[
            'Klasik bir küme, her öğe için "evet" ya da "hayır" diyen bir fonksiyonla tanımlanır (0 ya da 1). Bulanık küme '
            'bu fonksiyonun değerini 0 ile 1 arasındaki her sayıya genişletir: <span class="m">µ<sub>A</sub>(x)</span>, '
            '<span class="m">x</span> öğesinin <span class="m">A</span> kümesine üyelik derecesidir. Pratikte bu '
            'fonksiyon çoğunlukla parçalı doğrudur: köşeleri <span class="m">a ≤ b ≤ c ≤ d</span> olan yamuk '
            '(<span class="m">b = c</span> ise üçgen).',
            ('tanim', 'Yamuk üyelik fonksiyonu', '<span class="m">µ(x) = 0</span> (<span class="m">x &lt; a</span> '
             'veya <span class="m">x &gt; d</span>); <span class="m">(x − a)/(b − a)</span> (<span class="m">a ≤ x &lt; b</span>); '
             '<span class="m">1</span> (<span class="m">b ≤ x ≤ c</span>); <span class="m">(d − x)/(d − c)</span> '
             '(<span class="m">c &lt; x ≤ d</span>).'),
            'Üç dilsel terimli sıcaklık değişkenini şöyle tanımlayalım (köşeler <span class="m">(a, b, c, d)</span> '
            'sırasıyla, °C):',
            ('tablo', ['Terim', 'Köşeler (a, b, c, d)', 'Biçim'],
             [['soğuk', '(10, 10, 16, 22)', 'sol omuz'],
              ['ılık', '(18, 24, 24, 30)', 'üçgen'],
              ['sıcak', '(26, 32, 40, 40)', 'sağ omuz']]),
            'Değişkenin aralığı 10 ile 40 °C arasıdır. Omuz biçiminde aralığın ucundaki kenar dik durur: sol omuzda '
            '<span class="m">a = b</span>, sağ omuzda <span class="m">c = d</span> olur ve derece uca kadar 1 kalır.',
            ('ornek', 'Üyelik dereceleri ve işlemler', '<p>Oda <span class="m">27 °C</span> ve bağıl nem '
             '<span class="m">%50</span>. Nem için "kuru" <span class="m">(20, 20, 40, 60)</span> ve "nemli" '
             '<span class="m">(40, 60, 100, 100)</span> terimlerini kullanıyoruz.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Soğuk.</strong> 27 °C, soğuğun tabanının (22) dışındadır: <span class="m">µ = 0</span>.</li>'
             '<li><strong>Ilık.</strong> 27, ılığın iniş kolundadır (24 ile 30 arası): '
             '<span class="m">µ = (30 − 27)/(30 − 24) = 3/6 = 0,5</span>.</li>'
             '<li><strong>Sıcak.</strong> 27, sıcağın çıkış kolundadır (26 ile 32 arası): '
             '<span class="m">µ = (27 − 26)/(32 − 26) = 1/6 ≈ 0,17</span>.</li>'
             '<li><strong>Nem.</strong> Kuru: <span class="m">(60 − 50)/(60 − 40) = 0,5</span>; nemli: '
             '<span class="m">(50 − 40)/(60 − 40) = 0,5</span>.</li>'
             '<li><strong>VE (en küçük).</strong> "ılık VE nemli" = <span class="m">min(0,5; 0,5) = 0,5</span>; '
             '"sıcak VE nemli" = <span class="m">min(0,17; 0,5) = 0,17</span>.</li>'
             '<li><strong>VEYA (en büyük), DEĞİL.</strong> "ılık VEYA sıcak" = <span class="m">max(0,5; 0,17) = 0,5</span>; '
             '"DEĞİL ılık" = <span class="m">1 − 0,5 = 0,5</span>.</li></ol>'
             '<p>Dikkat: 27 °C için derecelerin toplamı <span class="m">0 + 0,5 + 0,17 ≈ 0,67</span>, 1 değildir. '
             'Bir olasılık dağılımında böyle olamazdı; üyelik dereceleri ise birbirinden bağımsız ölçülür.</p>'),
            'Bulanık işlemler klasik işlemleri 0 ve 1 değerlerinde aynen korur: <span class="m">min(1, 0) = 0</span>, '
            '<span class="m">max(1, 0) = 1</span>, <span class="m">1 − 1 = 0</span>. Aradaki değerlerde en küçük ve '
            'en büyük tek seçenek değildir. VE için çarpım, VEYA için olasılıksal toplam (<span class="m">a + b − ab</span>) gibi başka işlem çiftleri de '
            'vardır (t-norm ve t-konorm ailesi). Bu not en küçük ve en büyüğü kullanır; ders bütün aileyi inceler.',
            ('hata', '<p>Klasik mantıktaki "bir şey ile tümleyeni birleşince her şey olur, kesişince boş küme kalır" '
             'kuralını bulanık kümelere de uygulamak. Yukarıdaki örnekte "ılık VEYA DEĞİL ılık" = '
             '<span class="m">max(0,5; 0,5) = 0,5</span>, 1 değildir; "ılık VE DEĞİL ılık" = '
             '<span class="m">min(0,5; 0,5) = 0,5</span>, 0 değildir. En küçük ve en büyük işlemleriyle bu iki kural geçerli değildir; '
             'bu, hesabın hatası değil, kısmi üyeliğin doğal sonucudur.</p>'),
        ]),
        dict(baslik='Mamdani çıkarımı ve durulaştırma', govde=[
            'Uzman bilgisi dilsel değişkenlerle yazılmış EĞER-İSE kurallarına dökülür. Kural tabanındaki her kuralın '
            'öncülü (EĞER kısmı) bir üyelik derecesi verir; buna kuralın <em>tetiklenme derecesi</em> denir. Birden çok '
            'koşul VE ile bağlanmışsa en küçük alınır. Mamdani çıkarımında kuralın sonucu da bir bulanık kümedir: sonuç '
            'kümesi, tetiklenme derecesinde <em>kırpılır</em>. Bütün kırpılmış kümeler en büyükle birleştirilir ve '
            'ortaya çıkan şekil <strong>durulaştırılarak</strong> tek bir sayıya indirilir.',
            'Fan hızı için üç terim tanımlayalım (köşeler, %): düşük <span class="m">(0, 0, 20, 40)</span>, orta '
            '<span class="m">(25, 50, 50, 75)</span>, yüksek <span class="m">(60, 80, 100, 100)</span>. Kural tabanı '
            'beş kuraldan oluşsun:',
            ('tablo', ['Kural', 'EĞER', 'İSE fan'],
             [['K1', 'soğuk', 'düşük'],
              ['K2', 'ılık VE kuru', 'düşük'],
              ['K3', 'ılık VE nemli', 'orta'],
              ['K4', 'sıcak VE kuru', 'orta'],
              ['K5', 'sıcak VE nemli', 'yüksek']]),
            ('tanim', 'Ağırlık merkezi ile durulaştırma', '<span class="m">y* = Σ µ(y<sub>j</sub>) · y<sub>j</sub> / '
             'Σ µ(y<sub>j</sub>)</span>; burada <span class="m">µ</span>, birleştirilmiş sonuç kümesinin '
             '<span class="m">y<sub>j</sub></span> noktalarındaki değeridir. Noktalar sıklaştıkça oran, şeklin '
             'ağırlık merkezine yaklaşır.'),
            ('ornek', 'Klima: 27 °C ve %50 nem', '<p>Önceki kesimden dereceler: ılık 0,5; sıcak 1/6; kuru 0,5; nemli 0,5; '
             'soğuk 0.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tetiklenme dereceleri.</strong> K1 = 0; K2 = min(0,5; 0,5) = 0,5; K3 = min(0,5; 0,5) = 0,5; '
             'K4 = min(1/6; 0,5) = 1/6; K5 = min(1/6; 0,5) = 1/6.</li>'
             '<li><strong>Terim başına en büyük.</strong> Düşük: max(0; 0,5) = 0,5. Orta: max(0,5; 1/6) = 0,5. '
             'Yüksek: 1/6 ≈ 0,17.</li>'
             '<li><strong>Kırpma ve birleştirme.</strong> Her fan teriminin üyelik fonksiyonu kendi derecesini '
             'aşamaz; sonra üç terim en büyükle birleşir. <span class="m">y</span> = 0, 10, …, 100 noktalarında birleşik '
             'küme şöyledir: 0 ile 60 arasındaki yedi noktada 0,5 (düşük ya da orta kırpılmadan önce 0,5\'e ulaşır '
             'ya da onu aşar); 70\'te 0,2 (orta terimi 0,2, yüksek 0,5 ama 1/6\'da kırpılır, en büyüğü 0,2); '
             '80, 90 ve 100\'de 1/6.</li>'
             '<li><strong>Toplamlar.</strong> <span class="m">Σµ = 7·0,5 + 0,2 + 3·(1/6) = 3,5 + 0,2 + 0,5 = 4,2</span>. '
             '<span class="m">Σµ·y = 0,5·(0 + 10 + … + 60) + 0,2·70 + (1/6)(80 + 90 + 100) = 105 + 14 + 45 = 164</span>.</li>'
             '<li><strong>Durulaştırma.</strong> <span class="m">y* = 164 / 4,2 ≈ 39</span>. Çok daha sık noktalarla '
             '(0,05 adımla) <span class="m">y* ≈ 40,6</span> bulunur; kaba ızgara da neredeyse aynı yere varır.</li></ol>'
             '<p>Fan hızı yaklaşık %40: düşük ile orta arasında, ılık havaya uygun bir karar. Sunumda nemi %50\'ye '
             'getirip sıcaklığı 27 °C yaparsanız aynı dereceleri ve benzer bir fan hızını görürsünüz.</p>'),
            ('hata', '<p>Yalnızca en güçlü kuralı seçmek. 27 °C ve %50 nemde K2 ile K3 aynı derecede (0,5) tetiklenir ve '
             'çıktıları farklıdır (düşük ve orta). Birini seçmek bilgiyi atar; ağırlık merkezi ise bütün kuralların '
             'sonucunu derecesiyle orantılı biçimde harmanlar. Bulanık çıkarımın gücü bu yumuşak karışımdır.</p>'),
        ]),
        dict(baslik='Sugeno çıkarımı ve bulanık denetim', govde=[
            'Mamdani çıkarımı sonuç kümelerini şekil olarak birleştirir ve durulaştırma pahalı bir adımdır. '
            '<strong>Sugeno</strong> çıkarımında kuralın sonucu bir sayıdır (ya da girdilerin bir fonksiyonu). En basit '
            'durumda her kuralın sonucu sabit bir <span class="m">z<sub>i</sub></span>\'dir ve çıktı, bu sabitlerin '
            'tetiklenme dereceleriyle ağırlıklandırılmış ortalamasıdır:',
            ('tanim', 'Sıfırıncı dereceden Sugeno', '<span class="m">y = Σ w<sub>i</sub> z<sub>i</sub> / Σ w<sub>i</sub></span>; '
             '<span class="m">w<sub>i</sub></span> kuralın tetiklenme derecesi, <span class="m">z<sub>i</sub></span> '
             'sabit sonucudur. Şekil birleştirme ve ağırlık merkezi integrali gerekmez; bu yüzden gömülü denetleyicilerde '
             'sık seçilir.'),
            'Aynı klima için sonuçları <span class="m">z</span> = 10 (düşük), 50 (orta), 90 (yüksek) alalım '
            '(değerler temsilidir): K1 → 10, K2 → 10, K3 → 50, K4 → 50, K5 → 90.',
            ('ornek', 'Sugeno ile fan hızı', '<p>27 °C ve %50 nem için tetiklenme dereceleri önceki kesimdeki gibi: '
             'K1 = 0, K2 = 0,5, K3 = 0,5, K4 = 1/6, K5 = 1/6.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Pay.</strong> <span class="m">0,5·10 + 0,5·50 + (1/6)·50 + (1/6)·90 = 5 + 25 + 8,33 + 15 = 53,33</span>.</li>'
             '<li><strong>Payda.</strong> <span class="m">0,5 + 0,5 + 1/6 + 1/6 = 4/3 ≈ 1,33</span>.</li>'
             '<li><strong>Çıktı.</strong> <span class="m">y = 53,33 / 1,33 = 40</span>.</li>'
             '<li><strong>28 °C için.</strong> Ilık <span class="m">(30 − 28)/6 = 1/3</span>, sıcak '
             '<span class="m">(28 − 26)/6 = 1/3</span>: K2 = K3 = K4 = K5 = 1/3. '
             '<span class="m">y = (10 + 50 + 50 + 90)/3 ÷ (4/3) = 50</span>.</li>'
             '<li><strong>29 °C için.</strong> Ilık 1/6, sıcak 3/6: K2 = K3 = 1/6, K4 = K5 = 0,5. '
             '<span class="m">y = (10/6 + 50/6 + 25 + 45) ÷ (4/3) = 80 ÷ (4/3) = 60</span>.</li></ol>'
             '<p>Sıcaklık 27, 28, 29 °C olurken fan hızı %40, %50, %60: her derecede eşit adımla artıyor. '
             '30 °C\'de ılık 0, K4 = K5 = 0,5 olduğundan <span class="m">y = (0,5·50 + 0,5·90)/1 = 70</span>.</p>'),
            ('tablo', ['Sıcaklık (°C), nem %50', 'Bulanık (Sugeno) fan hızı', 'Keskin kural: "28 °C üstü → 90, değilse 10"'],
             [['27', '%40', '%10'], ['28', '%50', '%10'], ['29', '%60', '%90'], ['30', '%70', '%90']]),
            'Keskin eşik kuralında 28 ile 29 °C arasında hız bir anda 80 puan sıçrar; eşik çevresinde fan iki hız arasında gidip gelir. '
            'Bulanık denetleyicide girdi değişince çıktı da kademeli değişir. Bulanık denetim bu yüzden ev aletlerinde ve '
            'metroda tercih edilmiştir: sürecin matematiksel modelini çıkarmadan, usta bilgisini kurala '
            'çevirerek yumuşak ve anlaşılır bir denetleyici elde edilir.',
            ('h3', 'Bir denetleyiciyi ayarlamak'),
            'Tasarımda ayarlanan şeyler üyelik fonksiyonlarının köşeleri, terim sayısı, kural sonuçları ve işlem '
            'seçimidir. Bunlar çoğunlukla deneme yanılmayla ya da veriyle (ANFIS gibi sinir-bulanık yöntemlerle) '
            'ayarlanır. Üyelik fonksiyonlarının komşu terimlerle örtüşmesi önemlidir: örtüşme olmazsa bazı girdilerde '
            'hiçbir kural tetiklenmez ve payda sıfır olur. Ayarlanan denetleyicinin <em>kararlı</em> olup olmadığı, yani '
            'sistemi salınıma sokmadan istenen değere yerleştirip yerleştirmediği ayrıca sınanır.',
            ('hata', '<p>Kural sayısının kendiliğinden küçük kalacağını sanmak. Girdi başına terim sayıları çarpılarak '
             'tam kural tabanı bulunur: üç girdi ve her birinde 5 terim varsa <span class="m">5 × 5 × 5 = 125</span> '
             'kural, dört girdide <span class="m">625</span> kural gerekir. Atlanan bir kombinasyonda denetleyici '
             'öngörülmeyen bir çıktı verebilir. Bu yüzden girdi ve terim sayısı küçük tutulur.</p>'),
        ]),
    ],
    ozet=[
        'Bulanık küme, her öğeye 0 ile 1 arasında bir üyelik derecesi verir; derece bir olasılık değildir ve dereceler '
        'toplamı 1 olmak zorunda değildir.',
        'Üyelik fonksiyonu (üçgen, yamuk, Gauss) bir sayıyı dereceye çevirir; bulanık işlemlerde VE en küçük, VEYA en '
        'büyük, DEĞİL 1 − µ alınır.',
        'Mamdani çıkarımında her kuralın sonuç kümesi tetiklenme derecesinde kırpılır, kümeler birleştirilir ve ağırlık '
        'merkeziyle tek bir sayıya durulaştırılır.',
        'Sugeno çıkarımında sonuçlar sabit sayılardır ve çıktı bunların tetiklenme dereceleriyle ağırlıklı ortalamasıdır; '
        'hesap hızlıdır ve çıktı girdiyle yumuşak değişir.',
        'Bulanık sistem kurallarını uzmandan alır ve okunabilirdir; ancak kural sayısı girdi sayısıyla üstel büyür ve '
        'kararlılık çoğu zaman ayrıca sınanmalıdır.',
    ],
    sorular=[
        ('Bu notun üyelik fonksiyonlarıyla 29 °C için "ılık" ve "sıcak" derecelerini bulun. "ılık VE sıcak", '
         '"ılık VEYA sıcak" ve "DEĞİL sıcak" kaç olur?',
         'Ilık <span class="m">(30 − 29)/6 = 1/6 ≈ 0,17</span>; sıcak <span class="m">(29 − 26)/6 = 0,5</span>. VE '
         '<span class="m">min = 0,17</span>; VEYA <span class="m">max = 0,5</span>; DEĞİL sıcak '
         '<span class="m">1 − 0,5 = 0,5</span>.'),
        ('"Yaklaşık 5" bulanık sayısı köşeleri 3, 5, 7 olan bir üçgendir. 4, 6,5 ve 8 için üyelik derecesi kaçtır?',
         'Sol kolda <span class="m">µ(4) = (4 − 3)/(5 − 3) = 0,5</span>. Sağ kolda '
         '<span class="m">µ(6,5) = (7 − 6,5)/(7 − 5) = 0,25</span>. 8, üçgenin dışındadır: <span class="m">µ(8) = 0</span>.'),
        ('Bir Mamdani denetleyicinin birleşik sonuç kümesi <span class="m">y</span> = 20, 50, 80 noktalarında sırasıyla '
         '0,4; 0,5; 0,1 değerini alıyor. Ağırlık merkezi kaçtır?',
         '<span class="m">Σµ·y = 0,4·20 + 0,5·50 + 0,1·80 = 8 + 25 + 8 = 41</span>; '
         '<span class="m">Σµ = 1,0</span>. <span class="m">y* = 41</span>.'),
        ('Sugeno denetleyicide 30 °C ve %50 nemde ılık 0, sıcak 2/3, kuru 0,5, nemli 0,5. Sonuçlar K4 → 50, K5 → 90 '
         'ise çıktı kaçtır?',
         'K4 = min(2/3; 0,5) = 0,5, K5 = min(2/3; 0,5) = 0,5; diğer kurallar 0. '
         '<span class="m">y = (0,5·50 + 0,5·90)/(0,5 + 0,5) = 70</span>.'),
        ('Bir öğrenci "27 °C için sıcak derecesi 0,17 ise sıcak olmama olasılığı 0,83\'tür" diyor. Neden yanlıştır?',
         'Üyelik derecesi bir olasılık değil, kavramın ne ölçüde geçerli olduğunun ölçüsüdür. Oda sıcaklığı '
         'bilinmektedir; belirsiz olan "sıcak" kavramının sınırıdır. DEĞİL sıcak derecesi 1 − 0,17 = 0,83 olarak '
         'hesaplanır, ama bu "yüzde 83 ihtimalle sıcak değil" demek değildir; "0,83 derecesinde sıcak değil" demektir.'),
        ('Bir bulanık denetleyicinin üç girdisi var; terim sayıları 4, 3 ve 5. Tam kural tabanında kaç kural bulunur? '
         'Dördüncü bir girdi 2 terimle eklenirse kaç olur?',
         '<span class="m">4 × 3 × 5 = 60</span> kural. Dördüncü girdiyle <span class="m">60 × 2 = 120</span>: kural sayısı '
         'girdi eklendikçe çarpımla büyür (kural patlaması).'),
    ],
    ileri=[
        'L. A. Zadeh, "Fuzzy Sets", <em>Information and Control</em> 8(3), 1965: bulanık kümenin ilk tanımı; bu '
        'notun üyelik derecesi kavramının kaynağıdır.',
        'T. J. Ross, <em>Fuzzy Logic with Engineering Applications</em> (4. baskı, 2017): üyelik fonksiyonları, '
        'Mamdani ve Sugeno çıkarımı ve denetleyici tasarımını mühendislik örnekleriyle anlatır.',
        'G. J. Klir ve B. Yuan, <em>Fuzzy Sets and Fuzzy Logic: Theory and Applications</em> (1995): bulanık '
        'kümelerin kuramsal temelini, işlem ailelerini ve bulanık bağıntıları ayrıntılı ele alır.',
    ],
)
