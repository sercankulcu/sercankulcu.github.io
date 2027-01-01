# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 31 ders notu, Doğrusal Cebir: vektör, iç çarpım ve matris çarpımı, özdeğer ve özvektör, tekil değer ayrışımı, çözümlü örnekler.',
    lead=('Bir film öneri sistemi milyonlarca kullanıcının milyonlarca filme verdiği puanı tek bir tabloda tutar. Bu '
          'tablo aslında bir matristir ve iki kullanıcının zevkinin ne kadar benzediği, iki vektör arasındaki açıyla '
          'ölçülür. Doğrusal cebir, bu tür tabloları ve içlerindeki yönleri anlamayı öğreten derstir: veriyi vektöre '
          'çevirmek, matrislerle dönüştürmek ve bir matrisi anlamlı parçalara ayırmak. Bu not dersi tanıtır ve dersin '
          'üç çekirdek fikrini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Vektör ve iç çarpım', 'İki vektörün iç çarpımını, normunu ve aralarındaki kosinüsü hesaplamak; dik vektörleri '
                                'tanımak.'),
        ('Matris çarpımı', 'Bir matrisin bir vektörü nasıl dönüştürdüğünü elle hesaplamak; bir sinir ağı katmanını '
                           'matris çarpımı olarak yazmak.'),
        ('Sistemler ve en küçük kareler', 'Normal denklemleri kurup çözerek üç noktaya en iyi uyan doğruyu bulmak ve '
                                          'hatanın neden dik olduğunu açıklamak.'),
        ('Özdeğer ve SVD', '2×2 bir matrisin özdeğerlerini ve özvektörlerini bulmak; bir matrisin tekil değerlerinden '
                           'en iyi düşük ranklı yaklaşımı kurmak.'),
        ('Dersin yeri', 'Doğrusal cebirin optimizasyon, olasılık, makine öğrenmesi ve bilgisayar grafiğiyle '
                        'ilişkisini ve ayrıldığı noktaları söylemek.'),
    ],
    giris=[
        'Doğrusal cebirin sorusu şudur: veri bir dizi sayıdan oluşuyorsa, bu sayılarla ne yapabilir ve yaptığımızı nasıl '
        'anlayabiliriz? Bir gri tonlu görüntü piksel değerlerinin listesidir, bir sözcük gömmesi birkaç yüz sayıdır, bir '
        'kullanıcı verdiği puanların listesidir. Bunların hepsi vektördür; vektörleri alt alta ya da yan yana dizince '
        'matris elde edilir. Bu notta matrisler satır satır yazılır: <span class="m">[[1, 2], [3, 4]]</span>, ilk satırı '
        '(1, 2), ikinci satırı (3, 4) olan matristir. Ders, bu nesnelerle toplama ve ölçekleme dışında hangi işlemlerin anlamlı olduğunu, '
        'bunların geometrik anlamını ve hesaplanma yolunu öğretir.',
        'Dersin iki ana fikri vardır. Birincisi, matris bir sayı tablosundan çok bir <em>dönüşümdür</em>: bir vektörü '
        'alır, başka bir vektöre çevirir. Dönüşüm doğrusaldır, yani toplamayı ve ölçeklemeyi korur; bu yüzden eksen '
        'yönlerindeki birim vektörlere ne yaptığını bilmek bütün davranışını bilmeye yeter. İkincisi, '
        'karmaşık görünen bir matris çoğu zaman basit parçaların birleşimidir: özdeğer ayrışımı ve tekil değer ayrışımı '
        '(SVD) bir matrisi, her biri tek yönde çalışan parçalara böler. Dersin sonunda bir matrise bakıp ne yaptığını '
        'söyleyebilmek hedeflenir.',
        ('h3', 'Neden yalnızca hesap makinesi yetmez?'),
        'Kütüphaneler çarpmayı, çözmeyi ve ayrıştırmayı zaten yapar. Ama sonucu yorumlamak, hangi işlemin hangi '
        'durumda kararlı olduğunu bilmek ve boyut ya da rank hatalarını fark etmek kuram ister. Bir matrisin '
        '<em>rankı</em>, birbirinden bağımsız sütunlarının sayısıdır. Örneğin iki özniteliği '
        'neredeyse aynı olan bir veri matrisi düşük ranklı olmaya çok yakındır ve bu matrisle kurulan en küçük kareler problemi kötü '
        'koşulludur: verideki küçük bir değişiklik sonucu çok değiştirir. Bunu yalnızca sonuçtaki tuhaf büyük katsayılara bakarak anlamak zordur. Ders bu tür uyarıları '
        'önceden görmeyi öğretir.',
    ],
    cekirdek=[
        dict(baslik='Vektör, iç çarpım ve matris çarpımı', govde=[
            'Bir vektör, sıralı bir sayı listesidir; geometrik olarak uzayda bir noktaya ya da başlangıçtan o noktaya '
            'giden oka karşılık gelir. İki vektörün <strong>iç çarpımı</strong>, karşılıklı elemanların çarpımlarının '
            'toplamıdır. Bir vektörün <strong>normu</strong> (uzunluğu) kendisiyle iç çarpımının karekökü, iki vektör '
            'arasındaki açının kosinüsü ise iç çarpımın normların çarpımına bölümüdür.',
            ('tanim', 'İç çarpım, norm ve kosinüs benzerliği', '<span class="m">a · b = Σ a<sub>i</sub>b<sub>i</sub></span>; '
             '<span class="m">‖a‖ = √(a · a)</span>; <span class="m">cos θ = (a · b) / (‖a‖ ‖b‖)</span>. '
             'İç çarpım sıfırsa vektörler <em>diktir</em> (ortogonal).'),
            ('ornek', 'Üç boyutlu iki vektörün benzerliği', '<p>Üç öznitelikle gösterilen üç öğe olsun (değerler '
             'temsilidir): <span class="m">u = (1, 2, 2)</span>, <span class="m">v = (2, 1, 2)</span>, '
             '<span class="m">w = (2, −2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Normlar.</strong> <span class="m">‖u‖ = √(1 + 4 + 4) = 3</span>; '
             '<span class="m">‖v‖ = √(4 + 1 + 4) = 3</span>; <span class="m">‖w‖ = √(4 + 4 + 1) = 3</span>.</li>'
             '<li><strong>İç çarpımlar.</strong> <span class="m">u · v = 2 + 2 + 4 = 8</span>; '
             '<span class="m">u · w = 2 − 4 + 2 = 0</span>.</li>'
             '<li><strong>Kosinüsler.</strong> <span class="m">cos θ(u, v) = 8/9 ≈ 0,89</span> (açı yaklaşık 27°): '
             'birbirine çok benziyorlar. <span class="m">cos θ(u, w) = 0</span>: dik, yani birbirinden bağımsız '
             'yönler.</li></ol>'
             '<p>Öneri sistemlerinde ve sözcük gömmelerinde "benzerlik" çoğu zaman tam olarak bu kosinüstür.</p>'),
            'Matris çarpımı, iç çarpımın toplu hâlidir. <span class="m">m × n</span> boyutlu bir '
            '<span class="m">A</span> matrisi <span class="m">n</span> boyutlu bir <span class="m">x</span> vektörünü '
            '<span class="m">m</span> boyutlu <span class="m">Ax</span> vektörüne çevirir; sonucun her elemanı '
            '<span class="m">A</span>\'nın bir satırının <span class="m">x</span> ile iç çarpımıdır. Aynı sonuç, '
            '<span class="m">A</span>\'nın sütunlarının <span class="m">x</span>\'in elemanlarıyla ağırlıklı toplamı '
            'olarak da görülebilir. Bu ikinci bakış, "bir matris çarpımı sütunların doğrusal birleşimidir" cümlesinin '
            'kaynağıdır ve rank, taban gibi kavramların başlangıcıdır. İki matrisi çarpmak da aynı işlemin tekrarıdır: '
            '<span class="m">AB</span>\'nin her sütunu, <span class="m">A</span>\'nın <span class="m">B</span>\'deki '
            'karşılık gelen sütunla çarpımıdır; yani i. satır ve j. sütundaki eleman, <span class="m">A</span>\'nın i. '
            'satırı ile <span class="m">B</span>\'nin j. sütununun iç çarpımıdır.',
            ('ornek', 'Bir sinir ağı katmanı', '<p>Bir katman girdiyi <span class="m">W</span> ağırlık matrisiyle '
             'çarpar, <span class="m">b</span> ek terimini toplar ve ReLU uygular (negatifleri sıfırlar). '
             '<span class="m">W = [[1, 0, 2], [−1, 1, 0]]</span>, <span class="m">b = (−8, 0)</span> ve girdi '
             '<span class="m">x = (1, 2, 3)</span> olsun.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Satır × girdi.</strong> <span class="m">Wx = (1·1 + 0·2 + 2·3, −1·1 + 1·2 + 0·3) = (7, 1)</span>.</li>'
             '<li><strong>Ek terim.</strong> <span class="m">Wx + b = (7 − 8, 1 + 0) = (−1, 1)</span>.</li>'
             '<li><strong>ReLU.</strong> <span class="m">(0, 1)</span>.</li></ol>'
             '<p>Üç boyutlu girdi iki boyutlu bir çıktıya indi. Gerçek ağlarda <span class="m">W</span> yüzlerce '
             'satır ve sütundan oluşur, ama her katmanda yapılan iş budur.</p>'),
            ('h3', 'Doğrusal sistemler ve en küçük kareler'),
            '<span class="m">Ax = b</span> denklem sistemi, "<span class="m">A</span>\'nın sütunlarının hangi birleşimi '
            '<span class="m">b</span>\'yi verir?" sorusudur. Denklem (veri) sayısı hemen her zaman bilinmeyen sayısından fazladır ve '
            'sistemin tam çözümü yoktur; bu durumda hatanın karesini en küçük yapan <span class="m">x</span> aranır. '
            'Hata vektörü <span class="m">A</span>\'nın bütün sütunlarına dik olduğunda en küçük hataya ulaşılır; bu '
            'koşul <strong>normal denklemleri</strong> verir: <span class="m">AᵀA x = Aᵀb</span>. Burada '
            '<span class="m">Aᵀ</span>, <span class="m">A</span>\'nın <em>devriğidir</em>: satırları sütun, sütunları '
            'satır yapılmış hâli. Aşağıdaki çözümde geçen <em>determinant</em>, 2×2 bir '
            '<span class="m">[[a, b], [c, d]]</span> matrisi için <span class="m">ad − bc</span> sayısıdır.',
            ('ornek', 'Üç noktaya doğru uydurmak', '<p><span class="m">(1, 1), (2, 2), (3, 2)</span> noktalarına '
             '<span class="m">y = c + d·x</span> doğrusunu uyduralım. <span class="m">A</span>\'nın satırları '
             '<span class="m">(1, 1), (1, 2), (1, 3)</span>, <span class="m">b = (1, 2, 2)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Normal denklemler.</strong> <span class="m">AᵀA = [[3, 6], [6, 14]]</span>, '
             '<span class="m">Aᵀb = (5, 11)</span>; yani <span class="m">3c + 6d = 5</span> ve '
             '<span class="m">6c + 14d = 11</span>.</li>'
             '<li><strong>Çözüm.</strong> Determinant <span class="m">42 − 36 = 6</span>. '
             '<span class="m">c = (14·5 − 6·11)/6 = 2/3</span>, <span class="m">d = (3·11 − 6·5)/6 = 1/2</span>.</li>'
             '<li><strong>Doğru ve hata.</strong> Doğrunun değerleri <span class="m">7/6, 5/3, 13/6</span>; hatalar '
             '(gerçek − tahmin) <span class="m">−1/6, 1/3, −1/6</span>; kare toplamı <span class="m">6/36 = 1/6</span>.</li>'
             '<li><strong>Dikliği sınama.</strong> Hataların toplamı <span class="m">−1/6 + 1/3 − 1/6 = 0</span> ve '
             'x ile ağırlıklı toplamı <span class="m">−1/6 + 2/3 − 1/2 = 0</span>: hata iki sütuna da diktir.</li></ol>'),
            ('hata', '<p>En küçük kareler problemini her zaman <span class="m">AᵀA</span>\'yı kurup tersini alarak '
             'çözmek. Normal denklemler küçük örneklerde sorunsuzdur, ama <span class="m">AᵀA</span> koşul sayısını '
             'karesine çıkarır. Koşul sayısı, girdideki hatanın sonuçta en çok kaç kat büyüyebileceğini söyler; '
             'öznitelikler birbirine yakınsa bu sayı büyüktür ve sonuç ciddi biçimde bozulabilir. Pratikte problem, '
             'matrisi önce parçalarına ayıran QR ya da SVD yöntemiyle çözülür (<code>numpy.linalg.lstsq</code> SVD '
             'kullanır; SVD 31.6\'da anlatılır).</p>'),
        ]),
        dict(baslik='Özdeğer ve özvektör', govde=[
            'Çoğu vektör bir matrisle çarpılınca hem yön hem uzunluk değiştirir. Bazı özel vektörler ise '
            'aynı doğru üzerinde kalır: yalnızca uzar, kısalır ya da ters döner. <span class="m">Av = λv</span> eşitliğini sağlayan sıfırdan farklı '
            '<span class="m">v</span> vektörüne <strong>özvektör</strong>, <span class="m">λ</span> sayısına '
            '<strong>özdeğer</strong> denir. Özvektörler matrisin "doğal eksenlerini", özdeğerler bu eksenlerdeki '
            'ölçek çarpanlarını verir.',
            ('tanim', 'Özdeğer denklemi', '<span class="m">det(A − λI) = 0</span> karakteristik denklemini sağlayan '
             '<span class="m">λ</span> değerleri özdeğerlerdir. İz (köşegen toplamı) özdeğerlerin toplamına, '
             'determinant çarpımına eşittir. <span class="m">I</span> birim matristir: köşegeni 1, öteki elemanları 0 '
             'olan ve çarptığı vektörü değiştirmeyen matris.'),
            ('ornek', '2×2 bir matrisin özdeğerleri', '<p><span class="m">A = [[2, 1], [1, 2]]</span> olsun.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Karakteristik denklem.</strong> <span class="m">det(A − λI) = (2 − λ)<sup>2</sup> − 1 = '
             'λ<sup>2</sup> − 4λ + 3 = (λ − 3)(λ − 1) = 0</span>; yani <span class="m">λ = 3</span> ve '
             '<span class="m">λ = 1</span>. (Sınama: toplam 4 = iz, çarpım 3 = determinant.)</li>'
             '<li><strong>λ = 3 için özvektör.</strong> <span class="m">(A − 3I)v = 0</span> için '
             '<span class="m">−v<sub>1</sub> + v<sub>2</sub> = 0</span>; <span class="m">v = (1, 1)</span>.</li>'
             '<li><strong>λ = 1 için özvektör.</strong> <span class="m">v<sub>1</sub> + v<sub>2</sub> = 0</span>; '
             '<span class="m">v = (1, −1)</span>.</li>'
             '<li><strong>Sınama.</strong> <span class="m">A(1, 1) = (3, 3) = 3·(1, 1)</span> ve '
             '<span class="m">A(1, −1) = (1, −1) = 1·(1, −1)</span>.</li></ol>'
             '<p>Matris, <span class="m">(1, 1)</span> yönünde 3 katına uzatıp <span class="m">(1, −1)</span> yönünü '
             'olduğu gibi bırakıyor. İki özvektör diktir; bunun nedeni matrisin simetrik (devriğine eşit) olmasıdır.</p>'),
            'Özvektörler, bir matrisin tekrar tekrar uygulandığında ne olacağını da söyler. Bir vektör özvektörlerin '
            'birleşimi olarak yazılırsa, <span class="m">A</span>\'yı <span class="m">k</span> kez uygulamak her '
            'bileşeni <span class="m">λ<sup>k</sup></span> ile çarpmaktır. Mutlak değerce en büyük özdeğere ait bileşen zamanla baskın '
            'çıkar. Sayfaları bağlantılarına göre sıralayan PageRank ve aşağıdaki örnekte görülen Markov zinciri (yarının '
            'yalnızca bugüne bağlı olduğu olasılık modeli) bu gözleme dayanır.',
            ('ornek', 'Hava durumu zinciri ve kararlı durum', '<p>Güneşli bir günün ertesinin de güneşli olma '
             'olasılığı 0,9, yağmurlu bir günün ertesinin güneşli olma olasılığı 0,5 olsun. Günün durumu (güneşli, yağmurlu) olasılık '
             'vektörüyle gösterilir ve her gün <span class="m">P = [[0,9; 0,5], [0,1; 0,5]]</span> ile çarpılır '
             '(değerler temsilidir). Başlangıç yağmurlu: <span class="m">(0, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>İlk günler.</strong> <span class="m">(0,5; 0,5)</span> → <span class="m">(0,7; 0,3)</span> → '
             '<span class="m">(0,78; 0,22)</span> → <span class="m">(0,812; 0,188)</span>.</li>'
             '<li><strong>Kararlı durum.</strong> <span class="m">Pπ = π</span>, yani özdeğeri 1 olan özvektör: '
             '<span class="m">0,9a + 0,5b = a</span> ve <span class="m">a + b = 1</span> için '
             '<span class="m">a = 5/6 ≈ 0,833</span>, <span class="m">b = 1/6</span>.</li>'
             '<li><strong>Yakınsama hızı.</strong> İz <span class="m">0,9 + 0,5 = 1,4</span> ve özdeğerlerden biri 1 '
             'olduğundan ikinci özdeğer <span class="m">0,4</span>\'tür; '
             'kararlı değerle fark her gün 0,4 katına iner: <span class="m">0,333 → 0,133 → 0,053</span>.</li></ol>'
             '<p>Uzun vadede başlangıç koşulu önemini yitirir ve zincir, baskın özvektöre yakınsar.</p>'),
            ('hata', '<p>Her kare matrisin, birbirinden bağımsız yeterince özvektörü olduğunu sanmak. '
             '<span class="m">[[1, 1], [0, 1]]</span> matrisinin tek özdeğeri 1\'dir ve özvektörleri yalnızca '
             '<span class="m">(1, 0)</span> yönündedir; bu matris köşegenleştirilemez, yani yalnızca kendi özvektörleri '
             'boyunca ölçekleyen bir dönüşüm olarak yazılamaz. Simetrik matrislerde bu sorun '
             'yoktur, bu yüzden ders simetrik matrislere ayrı bir hafta ayırır.</p>'),
        ]),
        dict(baslik='Tekil değer ayrışımı (SVD)', govde=[
            'Özdeğerler yalnızca kare matrislerde ve çoğunlukla simetrik olanlarda iyi davranır. Veri matrisleri '
            'ise dikdörtgendir. SVD her matris için çalışır: herhangi bir <span class="m">A</span> matrisi '
            '<span class="m">A = UΣVᵀ</span> biçiminde yazılır. <span class="m">V</span> ve <span class="m">U</span> '
            'döndürme (ya da yansıtma) matrisleridir; <span class="m">Σ</span> köşegeninde azalan sırada '
            '<em>tekil değerlerin</em> durduğu ölçekleme matrisidir. Yani her doğrusal dönüşüm bir döndürme, '
            'eksenler boyunca bir ölçekleme ve bir döndürmeden oluşur.',
            ('tanim', 'Tekil değer ve düşük ranklı yaklaşım', 'Tekil değerler <span class="m">σ<sub>i</sub> = '
             '√(AᵀA\'nın özdeğerleri)</span>dir. <span class="m">A</span>\'yı en büyük <span class="m">k</span> tekil '
             'değerle yeniden kurmak, <span class="m">A</span>\'ya en yakın rank-<span class="m">k</span> matrisi verir '
             '(Eckart-Young teoremi). Yakınlık, fark matrisinin elemanlarının kareleri toplamıyla ölçülür.'),
            ('ornek', 'Bir matrisin SVD\'si ve rank-1 yaklaşımı', '<p><span class="m">A = [[3, 0], [4, 5]]</span> '
             'olsun.</p>'
             '<ol class="nt-steps">'
             '<li><strong>AᵀA.</strong> <span class="m">AᵀA = [[25, 20], [20, 25]]</span>. Özdeğerleri '
             '<span class="m">45</span> ve <span class="m">5</span>, özvektörleri <span class="m">(1, 1)/√2</span> ve '
             '<span class="m">(1, −1)/√2</span> (matris simetrik, özvektörleri bir önceki kesimdeki gibi bulunur).</li>'
             '<li><strong>Tekil değerler.</strong> <span class="m">σ<sub>1</sub> = √45 ≈ 6,71</span>, '
             '<span class="m">σ<sub>2</sub> = √5 ≈ 2,24</span>. (Dikkat: <span class="m">A</span>\'nın kendi özdeğerleri '
             '3 ve 5\'tir; tekil değerlerle aynı değildir.)</li>'
             '<li><strong>Sol vektörler.</strong> <span class="m">u<sub>1</sub> = Av<sub>1</sub>/σ<sub>1</sub> = '
             '(1, 3)/√10</span>, <span class="m">u<sub>2</sub> = Av<sub>2</sub>/σ<sub>2</sub> = (3, −1)/√10</span>.</li>'
             '<li><strong>Rank-1 yaklaşım.</strong> <span class="m">A<sub>1</sub> = σ<sub>1</sub> u<sub>1</sub> '
             'v<sub>1</sub>ᵀ = 1,5 · [[1, 1], [3, 3]] = [[1,5; 1,5], [4,5; 4,5]]</span> (sütun çarpı satır, bir matris '
             'verir).</li>'
             '<li><strong>Hata.</strong> <span class="m">A − A<sub>1</sub> = [[1,5; −1,5], [−0,5; 0,5]]</span>; '
             'elemanların kareleri toplamı <span class="m">2,25 + 2,25 + 0,25 + 0,25 = 5 = σ<sub>2</sub><sup>2</sup></span>. '
             'Toplam "enerjinin" (<span class="m">45 + 5 = 50</span>) %90\'ı tek bir yönde toplanmıştır.</li></ol>'),
            'Aynı fikir büyük ölçekte iki şekilde kullanılır. Birincisi <strong>sıkıştırma</strong>: bir görüntüyü ya da '
            'kullanıcı-ürün matrisini, en büyük birkaç tekil değerle yeniden kurmak, saklanacak sayıyı çok düşürür '
            've gürültüyü ayıklar. İkincisi <strong>PCA</strong>: ortalaması çıkarılmış veri matrisinin SVD\'si, verinin '
            'en çok yayıldığı yönleri (temel bileşenleri) verir; veri yalnızca ilk birkaç yöne izdüşürülerek boyut '
            'indirilir. Yüz tanımadaki özyüzler bu hesaptır; öneri sistemlerindeki matris ayrıştırma da aynı fikri yalnız bilinen puanlara uygular.',
            ('hata', '<p>Tekil değerlerle özdeğerleri karıştırmak ya da PCA\'yı ortalamayı çıkarmadan ve öznitelikleri '
             'ölçeklemeden uygulamak. Yukarıdaki örnekte matrisin özdeğerleri 3 ve 5, tekil değerleri 6,71 ve 2,24\'tür. '
             'PCA\'da ortalama çıkarılmazsa ilk bileşen verinin yayılımını değil, başlangıç noktasına olan uzaklığını '
             'yakalayabilir.</p>'),
        ]),
    ],
    ozet=[
        'Veri vektörlere, tablolar matrislere dönüşür; iç çarpım ve kosinüs benzerliği ölçer, matris çarpımı ise bir '
        'dönüşümü ya da bir sinir ağı katmanını uygular.',
        'Ax = b sisteminin tam çözümü yoksa en küçük kareler hatayı en aza indirir; hata, A\'nın sütunlarına diktir ve '
        'normal denklemler AᵀAx = Aᵀb bu dikliği ifade eder.',
        'Özvektör, matrisin yönünü değiştirmediği vektördür; özdeğer onun ölçek çarpanıdır. İz özdeğerlerin toplamı, '
        'determinant çarpımıdır.',
        'SVD her matrisi döndürme, ölçekleme ve döndürmeye ayırır; en büyük k tekil değer en iyi rank-k yaklaşımı verir '
        've PCA ile sıkıştırmanın temelidir.',
        'Doğrusal cebir optimizasyon, olasılık, makine öğrenmesi ve grafik derslerinin dilidir; kendisi veriden '
        'öğrenmez, onların hesabını yapar ve açıklar.',
    ],
    sorular=[
        ('<span class="m">a = (1, 0)</span> ve <span class="m">b = (1, 1)</span> vektörleri arasındaki açının '
         'kosinüsünü bulun. Kaç derecedir?',
         '<span class="m">a · b = 1</span>, <span class="m">‖a‖ = 1</span>, <span class="m">‖b‖ = √2</span>. '
         '<span class="m">cos θ = 1/√2 ≈ 0,71</span>; açı 45°.'),
        ('<span class="m">A = [[1, 2], [3, 4]]</span> ve <span class="m">S = [[0, 1], [1, 0]]</span> için '
         '<span class="m">AS</span> ve <span class="m">SA</span> çarpımlarını hesaplayın. Sonuçlar eşit midir?',
         '<span class="m">AS = [[2, 1], [4, 3]]</span> (A\'nın sütunları yer değiştirir), '
         '<span class="m">SA = [[3, 4], [1, 2]]</span> (satırlar yer değiştirir). Eşit değildir: matris çarpımı '
         'değişmeli değildir.'),
        ('<span class="m">A = [[4, 1], [2, 3]]</span> matrisinin özdeğerlerini ve özvektörlerini bulun.',
         'İz 7, determinant 10: <span class="m">λ<sup>2</sup> − 7λ + 10 = 0</span>, yani <span class="m">λ = 5</span> ve '
         '<span class="m">λ = 2</span>. <span class="m">λ = 5</span> için <span class="m">−v<sub>1</sub> + v<sub>2</sub> = 0</span>, '
         '<span class="m">v = (1, 1)</span>. <span class="m">λ = 2</span> için <span class="m">2v<sub>1</sub> + v<sub>2</sub> = 0</span>, '
         '<span class="m">v = (1, −2)</span>. Sınama: <span class="m">A(1, −2) = (2, −4) = 2(1, −2)</span>.'),
        ('1000 × 1000 boyutlu bir gri tonlu görüntü SVD ile 50 tekil değerle yaklaşıldığında, saklanan sayı '
         'sayısı ve oranı nedir? (Her tekil değer için bir sol vektör, bir sağ vektör ve tekil değerin kendisi '
         'saklanır.)',
         'Her terim için <span class="m">1000 + 1000 + 1</span> sayı: <span class="m">50 · 2001 = 100 050</span> '
         'sayı. Orijinal <span class="m">1 000 000</span> sayıdır; oran yaklaşık %10. Yaklaşımın kalitesi, atılan '
         'tekil değerlerin ne kadar küçük olduğuna bağlıdır.'),
        ('Bir öğrenci <span class="m">Ax = b</span> sistemini <span class="m">x = A<sup>−1</sup>b</span> ile '
         'çözüyor. Neden bu pratikte tercih edilmez?',
         'Ters hesaplamak, sistemi doğrudan çözmekten daha pahalıdır ve sayısal olarak daha kararsızdır. LU, QR ya '
         'da Cholesky ayrışımıyla (matrisi kolay çözülen parçalara bölen yöntemler) doğrudan çözmek hem hızlıdır hem de yuvarlama hatasını daha az büyütür. Ayrıca '
         '<span class="m">A</span> dikdörtgense ya da tekilse ters zaten yoktur; bu durumda en küçük kareler ya da SVD '
         'gerekir.'),
        ('Bir ekip, bir sinir ağının ağırlıkları için en iyi değerleri aradığını söylüyor. Doğrusal cebir mi, '
         'optimizasyon mu bu işin ana dersi? Doğrusal cebir bu işe ne katar?',
         'Ağırlıkları aramak optimizasyondur (gradyan inişi). Doğrusal cebir bu arama içinde hesaplanan şeyin dilidir: '
         'ağırlıklar matristir, katman çıktısı matris çarpımıdır; birinci türevler gradyan vektöründe, ikinci türevler '
         'Hessian matrisinde toplanır. İki ders '
         'birbirini tamamlar; ayrım amaçtadır.'),
    ],
    ileri=[
        'G. Strang, <em>Introduction to Linear Algebra</em> (6. baskı, 2023): bu dersin ders kitabı düzeyindeki kaynağı; '
        'dört temel alt uzayı, özdeğerleri ve SVD\'yi geometrik sezgiyle anlatır.',
        'M. P. Deisenroth, A. A. Faisal, C. S. Ong, <em>Mathematics for Machine Learning</em> (2020), Bölüm 2–4: '
        'doğrusal cebiri, analitik geometriyi ve matris ayrışımlarını makine öğrenmesi örnekleriyle verir.',
        'L. N. Trefethen, D. Bau, <em>Numerical Linear Algebra</em> (1997): SVD, QR ve en küçük kareleri bilgisayarda '
        'nasıl hesaplayacağımızı ve neden kararlılığın önemli olduğunu gösterir.',
    ],
)
