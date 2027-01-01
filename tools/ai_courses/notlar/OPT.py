# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 33 ders notu, Optimizasyon: doğrusal programlamanın grafikle çözümü, konvekslik ve Lagrange çarpanları, gradyan inişinde adım boyu ve Newton yöntemi.',
    lead=('Bir fabrika iki ürün üretiyor; makine saati ve işçilik sınırlı, kâr ise ürüne göre değişiyor. Yöneticinin sorusu '
          'basit: hangi üründen kaç adet üretmeli? Bir sinir ağını eğiten mühendis de aslında benzer bir soru soruyor: '
          'milyonlarca ağırlığı hangi değerlere ayarlarsam kayıp en küçük olur? Optimizasyon, bu iki soruyu aynı dille, '
          'yani amaç fonksiyonu ve kısıtlarla yazıp çözen derstir. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, '
          'elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Problem kurma', 'Sözlü bir problemi değişken, amaç fonksiyonu ve kısıtlar olarak yazmak.'),
        ('Doğrusal programlama', 'İki değişkenli bir doğrusal programı grafikle çözmek ve en iyi çözümün köşede '
                                 'bulunduğunu göstermek.'),
        ('Konvekslik ve en iyilik', 'Bir fonksiyonun konveks olup olmadığını denetlemek; eşitlik kısıtlı basit bir '
                                    'problemi Lagrange çarpanıyla çözmek.'),
        ('Gradyan yöntemleri', 'Gradyan inişinin birkaç adımını elle uygulamak, adım boyunun yakınsamayı nasıl '
                               'etkilediğini ve Newton adımının farkını göstermek.'),
        ('Dersin yeri', 'Optimizasyonu makine öğrenmesi, evrimsel optimizasyon, pekiştirmeli öğrenme ve yapay zekâdan '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Optimizasyonun sorusu şudur: <em>seçebileceğim değerler arasında, uymam gereken sınırları çiğnemeden, en iyisi '
        'hangisidir?</em> "En iyi" bir sayıyla ölçülür: maliyet, kayıp, kâr, süre. Bu sayıyı veren formüle '
        '<strong>amaç fonksiyonu</strong> deriz. Seçebileceğimiz değerlere <em>değişken</em>, uymamız gereken sınırlara '
        '<em>kısıt</em> denir. Bir problemi bu üç parçaya ayırmak dersin ilk alışkanlığıdır: neyi seçiyorum, neyi en '
        'küçültüyor ya da en büyütüyorum, hangi sınırlar var?',
        'Aynı problem çoğu zaman birkaç biçimde yazılabilir ve yazış biçimi çözümün kolay ya da zor olmasını belirler. '
        'Amaç ve kısıtlar doğrusalsa problem doğrusal programdır ve çok büyük ölçeklerde bile güvenle çözülür. En küçüklenen '
        'amaç ve olurlu bölge (kısıtlara uyan değerlerin kümesi) konveksse her yerel en iyi, yani yakın çevresinin en iyisi, '
        'aynı zamanda global en iyidir, yani bütün bölgenin en iyisidir; yöntem "takılıp kalmaz". Konveksliğin tanımı '
        '33.5\'tedir. Bu '
        'kolay sınıfların dışına çıkıldığında (sinir ağı kaybı, tam sayılı kararlar) garanti azalır ve sezgi, deneme ve '
        'iyi bir yöntem seçimi devreye girer.',
        ('h3', 'Dersin iki yüzü'),
        'Ders, yöneylem araştırması geleneğinden (üretim, taşıma, çizelgeleme) ve makine öğrenmesi geleneğinden '
        '(kayıp fonksiyonu, stokastik gradyan) gelen iki kolu aynı kuramda toplar. Birincisi kısıtlı, genellikle '
        'doğrusal ya da konveks problemlere; ikincisi çok sayıda değişkenli, kısıtsız ama konveks olmayan problemlere '
        'odaklanır. İkisinin ortak araçları üçtür: <em>gradyan</em> (bütün birinci türevlerin vektörü; fonksiyonun en hızlı '
        'arttığı yönü gösterir), <em>Hessian</em> (ikinci türevlerin matrisi; eğriliği gösterir) ve konvekslik. Eğitimin nasıl çalıştığını <a '
        'href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a> dersi kullanır; bu ders ise onun arkasındaki '
        'matematiği açar.',
    ],
    cekirdek=[
        dict(baslik='Amaç, kısıt ve doğrusal programlama', govde=[
            'Bir <em>doğrusal program</em>, doğrusal bir amaç fonksiyonunu doğrusal eşitsizliklerle sınırlı bir bölgede en '
            'büyük ya da en küçük yapmaktır. İki değişkenle problemi düzlemde çizebiliriz: her eşitsizlik bir yarı '
            'düzlemdir, hepsinin kesişimi <strong>olurlu bölge</strong> adı verilen çokgendir. Amaç fonksiyonunun sabit '
            'değerli doğruları birbirine paraleldir; bu doğruyu kârın arttığı yönde kaydırıp bölgeden çıkmadan gidebildiği '
            'son noktaya bakarız.',
            ('tanim', 'Köşe teoremi', 'Olurlu bölge sınırlı ve boş değilse, doğrusal bir amaç fonksiyonunun en iyi değeri '
             'bölgenin bir <strong>köşesinde</strong> bulunur. Bu yüzden köşeleri denemek yeter; simpleks yöntemi köşeden '
             'köşeye kenar boyunca ilerleyerek bunu sistemli yapar.'),
            ('ornek', 'Üretim planı', '<p>Bir atölye iki ürün yapıyor; <span class="m">x</span> ve <span class="m">y</span> '
             'üretilen miktarlar (kesirli de olabilir). Kâr <span class="m">2x + 3y</span> (değerler temsilidir). Makine süresi '
             '<span class="m">x + y ≤ 4</span>, işçilik <span class="m">x + 3y ≤ 6</span>, ayrıca '
             '<span class="m">x, y ≥ 0</span>. Kârı en büyükleyelim.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Köşeleri bul.</strong> Eksenler ve iki doğrunun kesişimlerinden dört köşe çıkar: '
             '<span class="m">(0, 0)</span>; <span class="m">x + y = 4</span> ile <span class="m">y = 0</span> '
             'kesişiminde <span class="m">(4, 0)</span>; <span class="m">x + 3y = 6</span> ile '
             '<span class="m">x = 0</span> kesişiminde <span class="m">(0, 2)</span>; iki doğrunun kesişimi: '
             'taraf tarafa çıkarınca <span class="m">2y = 2</span>, yani <span class="m">y = 1</span>, '
             '<span class="m">x = 3</span>.</li>'
             '<li><strong>Amacı hesapla.</strong> <span class="m">(0,0) → 0</span>, <span class="m">(4,0) → 8</span>, '
             '<span class="m">(3,1) → 9</span>, <span class="m">(0,2) → 6</span>.</li>'
             '<li><strong>En iyiyi seç.</strong> En büyük kâr <span class="m">9</span>, köşe '
             '<span class="m">(3, 1)</span>: 3 birim birinci, 1 birim ikinci ürün. İki kısıt da bu noktada tamamen '
             'doludur.</li></ol>'
             '<p>Köşe sayısı değişken ve kısıtla hızla artar; bu yüzden gerçek problemlerde köşeleri saymak yerine '
             'simpleks ya da iç nokta yöntemi kullanılır.</p>'),
            ('h3', 'Gölge fiyat: kısıtın değeri'),
            'Doğrusal programlamanın en kullanışlı yan ürünü <strong>duyarlılık</strong> bilgisidir. Makine süresini 4 '
            'saatten 5 saate çıkarırsak olurlu bölge genişler. Yeni köşe <span class="m">x + y = 5</span> ile '
            '<span class="m">x + 3y = 6</span> kesişimidir: <span class="m">y = 0,5</span>, '
            '<span class="m">x = 4,5</span>; kâr <span class="m">2·4,5 + 3·0,5 = 10,5</span>. Bir saat fazladan makine '
            'süresi kârı <span class="m">1,5</span> artırdı. Bu sayı makine kısıtının <em>gölge fiyatıdır</em>. Aynı sayı '
            'ikinci bir yoldan da bulunur: her doğrusal programın, kaynaklara fiyat biçen bir eşi vardır ve buna '
            '<em>dual problem</em> denir. Makine saatinin fiyatı <span class="m">y<sub>1</sub></span>, işçilik saatinin '
            'fiyatı <span class="m">y<sub>2</sub></span> olsun; en iyi planda üretilen her ürünün kullandığı kaynakların '
            'değeri o ürünün kârına eşittir: <span class="m">y<sub>1</sub> + y<sub>2</sub> = 2</span> ve '
            '<span class="m">y<sub>1</sub> + 3y<sub>2</sub> = 3</span> denklemlerinden '
            '<span class="m">y<sub>1</sub> = 1,5</span>, <span class="m">y<sub>2</sub> = 0,5</span> çıkar. Gölge fiyat '
            'küçük değişimler için geçerlidir ve "bir kaynağa en çok ne kadar ödemeye değer?" sorusunun cevabıdır.',
            ('hata', '<p>Tam sayılı bir problemi doğrusal olarak çözüp sonucu yuvarlamak. Klasik sırt çantası örneğinde '
             'değerler 60, 100, 120, ağırlıklar 10, 20, 30 ve kapasite 50 olsun; her eşya bir kez alınabilir. Eşyaların '
             'bölünebildiği varsayılırsa (doğrusal gevşetme) ağırlık başına değeri en yüksek olan ilk iki eşya (6 ve 5) tam, '
             'üçüncünün (4) üçte ikisi alınır: değer <span class="m">60 + 100 + 80 = 240</span>. '
             'Ama eşyalar bölünemiyorsa ilk ikisi <span class="m">160</span>, son ikisi <span class="m">220</span> '
             'verir; en iyisi <span class="m">220</span>. Kesirli çözümü yuvarlamak (üçüncüyü atmak) '
             '<span class="m">160</span> verir ve en iyiden çok uzaktır.</p>'),
        ]),
        dict(baslik='Konvekslik ve en iyilik koşulları', govde=[
            'Konvekslik, optimizasyonun en önemli yapı özelliğidir. Bir <em>küme</em>, içindeki iki noktayı birleştiren '
            'doğru parçasını da içeriyorsa konvekstir. Bir <em>fonksiyon</em> ise grafiğinin herhangi iki noktası '
            'arasındaki kiriş grafiğin altına hiç inmiyorsa konvekstir.',
            ('tanim', 'Konveks fonksiyon', '<p>Her <span class="m">a, b</span> ve <span class="m">0 ≤ t ≤ 1</span> için '
             '<span class="m">f(ta + (1−t)b) ≤ t·f(a) + (1−t)·f(b)</span>. İki kez türevlenebilen bir fonksiyonda bu, '
             'ikinci türevin hiçbir yerde negatif olmaması (çok değişkenli durumda Hessian\'ın pozitif yarı tanımlı olması, yani hiçbir yönde eğriliğin negatif '
             'olmaması) demektir. Konveks bir '
             'problemde her yerel en küçük aynı zamanda global en küçüktür.</p>'),
            ('ornek', 'Konveksliği denetlemek', '<p>İki fonksiyonu orta nokta ölçütüyle (<span class="m">t = 1/2</span>) '
             'sınayalım. Ölçütün tek bir çiftte bozulması fonksiyonun konveks olmadığını kanıtlar; tek bir çiftte sağlanması ise '
             'kanıt sayılmaz, bu yüzden ikinci türeve de bakarız.</p>'
             '<ol class="nt-steps">'
             '<li><strong><span class="m">f(x) = x<sup>2</sup></span>.</strong> <span class="m">a = 1</span>, '
             '<span class="m">b = 3</span>: orta nokta 2, <span class="m">f(2) = 4</span>; kiriş ortası '
             '<span class="m">(1 + 9)/2 = 5</span>. <span class="m">4 ≤ 5</span> sağlanır. Ayrıca '
             '<span class="m">f″ = 2 ≥ 0</span>: konveks.</li>'
             '<li><strong><span class="m">f(x) = x<sup>4</sup> − 2x<sup>2</sup></span>.</strong> '
             '<span class="m">a = −1</span>, <span class="m">b = 1</span>: orta nokta 0, <span class="m">f(0) = 0</span>; '
             'kiriş ortası <span class="m">(−1 + −1)/2 = −1</span>. <span class="m">0 ≤ −1</span> sağlanmaz: konveks '
             'değil. Nitekim <span class="m">f″(x) = 12x<sup>2</sup> − 4</span> orijin yakınında negatiftir.</li>'
             '<li><strong>Sonuç.</strong> İkincisinin iki ayrı çukuru vardır, <span class="m">x = −1</span> ve '
             '<span class="m">x = 1</span>; ikisinde de <span class="m">f = −1</span>. Gradyan inişi hangi çukura '
             'düşeceğini başlangıç noktasına göre seçer. Konveks bir problemde böyle bir ikilem yoktur.</li></ol>'),
            ('h3', 'Kısıtlı problem: Lagrange çarpanı'),
            'Kısıt bir eşitlikse, en iyi noktada amacın gradyanı kısıtın gradyanıyla aynı doğrultudadır: amaç kısıt '
            'yüzeyi boyunca daha fazla iyileşemez. Kısıtı <span class="m">g(x) = 0</span> biçiminde yazıp bunu <span class="m">L(x, λ) = f(x) − λ·g(x)</span> fonksiyonunun '
            'gradyanını sıfıra eşitleyerek yazarız; <span class="m">λ</span> Lagrange çarpanıdır. Eşitsizlik kısıtları '
            'için aynı fikrin genellemesi KKT (Karush-Kuhn-Tucker) koşullarıdır.',
            ('ornek', 'Lagrange çarpanıyla çözüm', '<p><span class="m">x<sup>2</sup> + y<sup>2</sup></span> en küçük '
             'olsun; kısıt <span class="m">x + y = 2</span>. Yani orijine en yakın noktayı doğru üzerinde arıyoruz.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Lagrange fonksiyonu.</strong> <span class="m">L = x<sup>2</sup> + y<sup>2</sup> − λ(x + y − 2)'
             '</span>.</li>'
             '<li><strong>Türevleri sıfırla.</strong> <span class="m">∂L/∂x = 2x − λ = 0</span>, '
             '<span class="m">∂L/∂y = 2y − λ = 0</span>; yani <span class="m">x = y = λ/2</span>.</li>'
             '<li><strong>Kısıtı yerleştir.</strong> <span class="m">x + y = λ = 2</span>, buradan '
             '<span class="m">x = y = 1</span>, <span class="m">f = 2</span>.</li>'
             '<li><strong>Çarpanı yorumla.</strong> Kısıt <span class="m">x + y = c</span> olsaydı '
             '<span class="m">x = y = c/2</span> ve <span class="m">f = c<sup>2</sup>/2</span> olurdu; '
             '<span class="m">c = 2</span>\'de <span class="m">df/dc = c = 2 = λ</span>. Çarpan, kısıtı bir birim '
             'gevşetmenin amaca etkisidir; doğrusal programdaki gölge fiyatla aynı fikir.</li></ol>'),
            ('hata', '<p>Gradyanı sıfır olan her noktayı en küçük sanmak. <span class="m">f(x) = x<sup>3</sup></span> '
             'için <span class="m">f′(0) = 0</span> ama 0 ne en küçük ne en büyüktür; <span class="m">f(x, y) = '
             'x<sup>2</sup> − y<sup>2</sup></span> için orijin eyer noktasıdır. Gradyanın sıfır olması yalnızca adaydır; '
             'konveks problemde bu aday kesinlikle en küçüktür, genel problemde ikinci türeve (Hessian) de bakılır.</p>'),
        ]),
        dict(baslik='Gradyan inişi, adım boyu ve Newton yöntemi', govde=[
            'Çözümü formülle bulamadığımızda yinelemeli ilerleriz: bir nokta seçer, bir yön ve adım boyu belirler, '
            'yeni noktaya geçeriz. <strong>Gradyan inişi</strong> yön olarak gradyanın tersini kullanır: '
            '<span class="m">x ← x − η·f′(x)</span>; ok işareti, x\'in yeni değerinin sağdaki sayı olduğunu söyler. Adım boyu <span class="m">η</span> (makine öğrenmesinde öğrenme '
            'hızı) yöntemin başarısını belirler; çok küçük olursa yavaştır, çok büyük olursa minimum aşılır.',
            ('ornek', 'Adım boyunun etkisi', '<p><span class="m">f(x) = x<sup>2</sup></span> için '
             '<span class="m">f′(x) = 2x</span>, dolayısıyla güncelleme <span class="m">x ← (1 − 2η)·x</span>. '
             'Başlangıç <span class="m">x = 1</span>.</p>'
             '<ul><li><span class="m">η = 0,1</span>: <span class="m">x ← 0,8x</span>; adımlar '
             '<span class="m">0,8, 0,64, 0,512, …</span> sıfıra yavaş yaklaşır.</li>'
             '<li><span class="m">η = 0,5</span>: <span class="m">x ← 0</span>; tek adımda çözüm.</li>'
             '<li><span class="m">η = 1</span>: <span class="m">x ← −x</span>; <span class="m">1, −1, 1, …</span> '
             'yerinde sallanır.</li>'
             '<li><span class="m">η = 1,1</span>: <span class="m">x ← −1,2x</span>; <span class="m">1, −1,2, 1,44, …</span> '
             'ıraksar.</li></ul>'
             '<p>Genel kural: <span class="m">|1 − 2η| &lt; 1</span> yani <span class="m">0 &lt; η &lt; 1</span> ise '
             'yakınsar. Eğrilik büyüdükçe izin verilen adım küçülür: <span class="m">f(x) = 5x<sup>2</sup></span> için '
             'koşul <span class="m">η &lt; 0,2</span> olur.</p>'),
            'Eğriliği hesaba katan yöntem <strong>Newton yöntemidir</strong>. Fonksiyonu bulunduğumuz noktada ikinci '
            'dereceden bir parabolle yaklaştırır ve parabolün dibine atlar: <span class="m">x ← x − f′(x)/f″(x)</span> '
            '(<span class="m">f″(x) &gt; 0</span> iken). Çok değişkenli durumda <span class="m">f″</span> yerine Hessian matrisi gelir; BFGS (Broyden, Fletcher, Goldfarb, Shanno) gibi yarı-Newton '
            'yöntemleri Hessian\'ı hesaplamadan kestirir.',
            ('ornek', 'Newton ile gradyan inişi', '<p><span class="m">f(x) = e<sup>x</sup> − 2x</span> konvekstir; '
             '<span class="m">f′(x) = e<sup>x</sup> − 2</span>, <span class="m">f″(x) = e<sup>x</sup></span>. En küçük '
             'nokta <span class="m">x* = ln 2 ≈ 0,6931</span>. İkisi de <span class="m">x = 0</span>\'dan başlıyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Newton.</strong> <span class="m">x<sub>1</sub> = 0 − (1 − 2)/1 = 1</span>; '
             '<span class="m">x<sub>2</sub> = 1 − 0,718/2,718 ≈ 0,7358</span>; '
             '<span class="m">x<sub>3</sub> ≈ 0,6940</span>; <span class="m">x<sub>4</sub> ≈ 0,69315</span>.</li>'
             '<li><strong>Gradyan inişi, <span class="m">η = 0,5</span>.</strong> '
             '<span class="m">x<sub>1</sub> = 0 − 0,5(1 − 2) = 0,5</span>; '
             '<span class="m">x<sub>2</sub> ≈ 0,6756</span>; <span class="m">x<sub>3</sub> ≈ 0,6930</span>; '
             '<span class="m">x<sub>4</sub> ≈ 0,69315</span>.</li>'
             '<li><strong>Yorum.</strong> Burada <span class="m">η = 0,5</span> şans eseri iyi: minimumda '
             '<span class="m">f″(ln 2) = 2</span>, yani <span class="m">1/f″ = 0,5</span> ve gradyan inişi Newton '
             'adımına benzer. Newton eğriliğe göre adım boyunu kendisi ayarlar; gradyan inişinde bu ayarı insan yapar.</li>'
             '</ol>'
             '<p>Newton her adımda Hessian\'ı hesaplayıp onunla bir denklem sistemi çözmek zorundadır; milyonlarca '
             'değişkenli problemde bu pahalıdır. Derin öğrenmede bu yüzden yalnızca gradyanı kullanan yöntemler tercih '
             'edilir: gradyanı her adımda verinin küçük bir parçasından hesaplayan stokastik gradyan inişi ve onu geliştiren '
             'momentum ile Adam (<a href="Bolum_05_Derin_Ogrenme.html">Derin Öğrenme</a>).</p>'),
            ('hata', '<p>Tek bir sabit öğrenme hızının her problemde çalışacağını sanmak. Yukarıdaki örnekte '
             '<span class="m">η = 1,1</span> bir fonksiyonda ıraksar, <span class="m">η = 0,1</span> yavaş yakınsar; '
             'eğriliği farklı bir fonksiyonda ise aynı sayı bambaşka davranır. Adım boyu problemin eğriliğine göre '
             'ayarlanır, kayıp eğrisi izlenir.</p>'),
        ]),
    ],
    ozet=[
        'Optimizasyon, kısıtlara uyarak bir amaç fonksiyonunu en küçük ya da en büyük yapan değişken değerlerini arar; '
        'problem değişken, amaç ve kısıt olarak yazılır.',
        'Doğrusal programın en iyi çözümü olurlu bölgenin bir köşesindedir; kısıtların gölge fiyatı, bir kaynağın '
        'değerini söyler. Tam sayılı problemler yuvarlayarak çözülmez.',
        'Konveks bir problemde her yerel en küçük globaldir; konvekslik ikinci türevle '
        'denetlenir, orta nokta ölçütünü bozan tek bir çift ise konveks olmadığını gösterir.',
        'Eşitlik kısıtlı problemde Lagrange çarpanı, kısıtla birlikte çözülen ek bir bilinmeyendir; değeri '
        'kısıtı gevşetmenin amaca etkisidir. Gradyanın sıfır olması yalnızca adaydır.',
        'Gradyan inişinde adım boyu belirleyicidir (çok büyükse ıraksar); Newton yöntemi eğriliği kullanır ve az adımda '
        'yakınsar ama her adımı pahalıdır.',
    ],
    sorular=[
        ('<span class="m">x + y ≤ 3</span>, <span class="m">y ≤ 2</span>, <span class="m">x, y ≥ 0</span> kısıtlarıyla '
         '<span class="m">x + 2y</span> en büyük olsun. Köşeleri bulup çözün.',
         'Köşeler: <span class="m">(0,0)</span>, <span class="m">(3,0)</span>, <span class="m">(1,2)</span> '
         '(<span class="m">y = 2</span> ile <span class="m">x + y = 3</span> kesişimi), <span class="m">(0,2)</span>. '
         'Amaç değerleri <span class="m">0, 3, 5, 4</span>. En iyisi <span class="m">(1, 2)</span>, değer 5.'),
        ('<span class="m">f(x) = x<sup>3</sup></span> fonksiyonu <span class="m">a = −2</span>, <span class="m">b = 0</span> '
         'noktaları ve orta nokta ölçütüyle konveks midir?',
         'Orta nokta <span class="m">−1</span>, <span class="m">f(−1) = −1</span>; kiriş ortası '
         '<span class="m">(−8 + 0)/2 = −4</span>. <span class="m">−1 ≤ −4</span> sağlanmaz, dolayısıyla '
         '<span class="m">x<sup>3</sup></span> konveks değildir (<span class="m">f″ = 6x</span> negatif değerler alır).'),
        ('<span class="m">x<sup>2</sup> + 2y<sup>2</sup></span> en küçük olsun, kısıt <span class="m">x + y = 3</span>. '
         'Lagrange çarpanıyla çözün.',
         '<span class="m">2x = λ</span>, <span class="m">4y = λ</span>; yani <span class="m">x = 2y</span>. Kısıttan '
         '<span class="m">3y = 3</span>, <span class="m">y = 1</span>, <span class="m">x = 2</span>, '
         '<span class="m">f = 4 + 2 = 6</span>, <span class="m">λ = 4</span>. (Kısıt <span class="m">x + y = c</span> '
         'olsa <span class="m">f = 2c<sup>2</sup>/3</span>, <span class="m">c = 3</span>\'te türev 4: λ ile uyumlu.)'),
        ('<span class="m">f(x) = (x − 3)<sup>2</sup></span>, başlangıç <span class="m">x = 0</span>, '
         '<span class="m">η = 0,25</span>. İki gradyan inişi adımı atın. Newton yöntemi kaç adımda bulur?',
         '<span class="m">f′(x) = 2(x − 3)</span>. <span class="m">x<sub>1</sub> = 0 − 0,25·(−6) = 1,5</span>; '
         '<span class="m">f′(1,5) = −3</span>, <span class="m">x<sub>2</sub> = 1,5 + 0,75 = 2,25</span>. Newton: '
         '<span class="m">f″ = 2</span>, <span class="m">x<sub>1</sub> = 0 − (−6)/2 = 3</span>; ikinci dereceli '
         'fonksiyonda tek adımda tam çözüm.'),
        ('<span class="m">f(x) = 5x<sup>2</sup></span> üzerinde gradyan inişi <span class="m">η = 0,25</span> ile '
         '<span class="m">x = 1</span>\'den başlıyor. Yakınsar mı?',
         '<span class="m">f′ = 10x</span>, güncelleme <span class="m">x ← (1 − 10η)x = −1,5x</span>. Adımlar '
         '<span class="m">1, −1,5, 2,25, …</span>: büyüklük artar, ıraksar. Yakınsama için '
         '<span class="m">|1 − 10η| &lt; 1</span>, yani <span class="m">η &lt; 0,2</span> gerekir.'),
        ('Bir lojistik şirketi bir doğrusal programın çözümünde 7,6 kamyon bulmuş. Kamyon sayısı tam sayı olmak '
         'zorunda. 8\'e yuvarlamak yeterli midir? Sırt çantası örneğiyle (değer 60, 100, 120; ağırlık 10, 20, 30; '
         'kapasite 50) düşünün.',
         'Her zaman değil. Sırt çantasında doğrusal çözüm değeri 240 iken tam sayılı en iyi 220\'dir; yuvarlama '
         'sonucu değer 160\'a (en iyiden 60 az) kadar da düşebilir. Yuvarlama kısıtları bozabilir ya da en iyiden uzak '
         'kalabilir; bu yüzden tam sayılı programlama ve dal-sınır gibi özel yöntemler gerekir.'),
    ],
    ileri=[
        'S. Boyd ve L. Vandenberghe, <em>Convex Optimization</em> (2004), Bölüm 2–4: konveks küme, fonksiyon ve problemleri '
        'bu notun düzeyinden çok daha derin ve örnekle anlatır; kitap yazarların sayfasından ücretsiz indirilebilir.',
        'D. Bertsimas ve J. Tsitsiklis, <em>Introduction to Linear Optimization</em> (1997): simpleks yöntemini, '
        'dualiteyi ve duyarlılık analizini adım adım öğretir.',
        'J. Nocedal ve S. Wright, <em>Numerical Optimization</em> (2. baskı, 2006): gradyan, Newton ve yarı-Newton '
        'yöntemlerini, adım boyu seçimini ve yakınsama çözümlemesini verir.',
    ],
)
