# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 17 ders notu, Görüntü İşleme: evrişim ve uzamsal süzgeçler, histogram eşitleme, eşikleme ve Otsu yöntemi, çözümlü örnekler.',
    lead=('Eski bir belgeyi tarayıp bilgisayara aktardığımızda sayfa grileşmiş, üzerinde lekeler kalmış ve yazı '
          'silikleşmiştir. Gözümüz yazıyı yine de okur, ama bilgisayar için sayfa yalnızca bir sayı tablosudur. Görüntü '
          'işleme, bu tabloyu başka bir tabloya çevirerek lekeleri silmeyi, karşıtlığı açmayı ve yazıyı zeminden '
          'ayırmayı öğretir. Bu not dersi tanıtır ve üç çekirdek fikrini, yani süzgeç ve evrişimi, histogram eşitlemeyi '
          've eşiklemeyi, küçük, elle hesaplanabilen sayılarla gösterir.'),
    ciktilar=[
        ('Görüntü bir matristir', 'Gri düzeyli bir görüntüyü piksel matrisi olarak okumak; boyut ve bit derinliğinden '
                                  'bellek gereksinimini hesaplamak.'),
        ('Evrişim ve süzgeç', '3×3 bir çekirdekle bir pikselin evrişimini elle hesaplamak; ortalama, keskinleştirme ve '
                              'Sobel çekirdeklerinin ne yaptığını açıklamak.'),
        ('Histogram eşitleme', 'Küçük bir görüntünün histogramından birikimli dağılımı çıkarıp eşitleme tablosunu kurmak.'),
        ('Eşikleme', 'Otsu yönteminde her eşik için sınıflar arası varyansı hesaplayıp en iyi eşiği seçmek.'),
        ('Dersin yeri', 'Görüntü işlemeyi bilgisayarlı görü, sinyal işleme, bilgisayar grafiği ve tıbbi görüntü '
                        'işlemeden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Görüntü işlemenin sorusu şudur: <em>bir görüntüyü, işe yarayan başka bir görüntüye nasıl çeviririz?</em> Girdi '
        'bir sayı matrisidir; her sayı bir pikselin parlaklığıdır. 8 bitlik gri düzeyli görüntüde değerler 0 (siyah) ile '
        '255 (beyaz) arasındadır, renkli görüntüde ise her piksel için üç sayı (kırmızı, yeşil, mavi kanal) vardır. '
        'Çıktı da bir matristir: daha az gürültülü, daha karşıt, kenarları vurgulanmış ya da siyah-beyaza çevrilmiş '
        'bir görüntü.',
        'Bu yüzden derste yöntemlerin çoğu bir tablo üzerinde yapılan aritmetiktir ve öğrenmeyi gerektirmez. Yöntem '
        'önceden tanımlıdır; tek bir görüntü yeter. Yöntemleri iki gruba ayırabiliriz: <em>nokta işlemleri</em> her '
        'pikseli yalnızca kendi değerine bakarak değiştirir (parlaklığı artırmak, histogram eşitleme, eşikleme); '
        '<em>komşuluk işlemleri</em> ise pikselin çevresindeki piksellere de bakar (süzgeçler, kenar bulma, morfoloji).',
        ('h3', 'Bellek hesabı'),
        'Görüntünün boyutu bilinince bellek gereksinimi de bilinir: genişlik × yükseklik × kanal sayısı × piksel başına '
        'bayt. Örneğin 512×512 gri düzeyli, 8 bitlik bir görüntü 262 144 bayttır (256 KiB; 1 KiB = 1024 bayt); renkli '
        '(3 kanal) olsaydı 786 432 bayt (768 KiB) tutardı. Sıkıştırma (JPEG, PNG) bu sayıyı küçültmek için vardır ve dersin son '
        'konularındandır.',
    ],
    cekirdek=[
        dict(baslik='Uzamsal süzgeç ve evrişim', govde=[
            'Bir komşuluk işleminin en yaygın biçimi <strong>evrişimdir</strong>. Küçük bir ağırlık tablosu, yani '
            '<em>çekirdek</em> (kernel), görüntünün üstünde gezdirilir. Her konumda çekirdeğin altında kalan pikseller '
            'çekirdeğin ağırlıklarıyla çarpılır, çarpımlar toplanır ve toplam o konumun yeni değeri olur. Hangi sonucun '
            'elde edileceğini çekirdeğin ağırlıkları belirler.',
            ('tanim', 'Evrişim (3×3 çekirdek)', '<span class="m">g(x, y) = Σ<sub>i=−1..1</sub> Σ<sub>j=−1..1</sub> '
             'h(i, j) · f(x−i, y−j)</span>; burada <span class="m">f</span> girdi, <span class="m">h</span> çekirdek, '
             '<span class="m">g</span> çıktıdır. Gerçek evrişimde çekirdek önce 180° döndürülür; döndürmeden yapılan '
             'toplamaya <em>ilinti</em> (korelasyon) denir. Ortalama çekirdeği gibi simetrik çekirdeklerde ikisi aynı '
             'sonucu verir. Uygulamada çekirdek çoğu zaman döndürülmeden kullanılır ve işleme yine evrişim denir; '
             'aşağıdaki hesaplar da böyledir.'),
            'İki örnek çekirdek dersin başında öğrenilir. <strong>Ortalama çekirdeği</strong> dokuz ağırlığı da '
            '<span class="m">1/9</span> olan çekirdektir; görüntüyü bulanıklaştırır ve gürültüyü azaltır. '
            '<strong>Sobel çekirdekleri</strong> parlaklığın yatay ve düşey değişimini ölçer ve kenarı bulur. Her süzgeç '
            'çekirdekle yazılamaz: <strong>ortanca (medyan) süzgeci</strong>, komşuluktaki dokuz değeri sıralayıp ortadakini '
            'alır; bu yüzden tek tük aykırı pikselleri iz bırakmadan siler.',
            ('ornek', 'Aynı yama, iki çekirdek', '<p>5×5 bir görüntüde sol üç sütun karanlık (10), sağ iki sütun aydınlık '
             '(90) olsun; yalnızca üçüncü satırın ikinci pikseli 20\'dir (gürültü). Görüntünün ortasındaki '
             '3×3 yama şudur:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>10</td><td>10</td><td>90</td></tr>'
             '<tr><td>20</td><td>10</td><td>90</td></tr>'
             '<tr><td>10</td><td>10</td><td>90</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Ortalama.</strong> Toplam <span class="m">10+10+90+20+10+90+10+10+90 = 340</span>; '
             '<span class="m">340/9 ≈ 37,8</span>. Ortadaki piksel 10\'dan 38\'e çıktı: kenar yumuşadı, bulanıklaştı.</li>'
             '<li><strong>Sobel G<sub>x</sub>.</strong> Çekirdek '
             '<span class="m">[−1 0 1; −2 0 2; −1 0 1]</span>. Sol sütun: <span class="m">−1·10 − 2·20 − 1·10 = −60</span>; '
             'sağ sütun: <span class="m">1·90 + 2·90 + 1·90 = 360</span>. '
             '<span class="m">G<sub>x</sub> = −60 + 360 = 300</span>.</li>'
             '<li><strong>Sobel G<sub>y</sub>.</strong> Çekirdek <span class="m">[−1 −2 −1; 0 0 0; 1 2 1]</span>. Üst satır: '
             '<span class="m">−10 − 20 − 90 = −120</span>; alt satır: <span class="m">10 + 20 + 90 = 120</span>. '
             '<span class="m">G<sub>y</sub> = 0</span>.</li>'
             '<li><strong>Kenar şiddeti.</strong> <span class="m">√(300² + 0²) = 300</span>. Büyük değer, yatay yönde bir '
             'parlaklık sıçraması olduğunu gösterir; <span class="m">G<sub>y</sub> = 0</span> olduğundan kenar düşeydir.</li>'
             '<li><strong>Gerçek evrişim.</strong> Çekirdek 180° döndürülürse '
             '<span class="m">G<sub>x</sub> = −300</span> çıkar; yalnızca işaret değişir, şiddet aynı kalır.</li></ol>'
             '<p>Aynı yamadan biri yumuşatma, öteki kenar çıkardı. Süzgeçlerin tek farkı çekirdektir.</p>'),
            ('h3', 'Keskinleştirme'),
            'Keskinleştirme çekirdeği, merkez piksele büyük pozitif, dört komşuya negatif ağırlık verir '
            '(<span class="m">[0 −1 0; −1 5 −1; 0 −1 0]</span>): bir piksel komşularından ne kadar farklıysa, o fark '
            'büyütülür. Gürültü de bir "fark" olduğundan keskinleştirme onu da büyütür. Bu yüzden önce gürültü azaltılır, '
            'sonra keskinleştirilir; keskinleştirme kaydedilmemiş ayrıntıyı geri getirmez.',
            ('hata', '<p>Ortalama çekirdeğinde <span class="m">1/9</span> çarpanını unutmak. Yukarıdaki yamada toplam 340 '
             'çıkar; 8 bitlik bir görüntüde en çok 255 saklanabileceği için değer 255\'te kırpılır ve bu bölge bembeyaz olur. Çekirdek '
             'ağırlıklarının toplamı 1 ise parlaklık korunur; Sobel gibi türev çekirdeklerinde toplam 0\'dır ve sonuç '
             'negatif de olabilir, görüntüleme için ölçeklenir. Görüntünün kenarındaki piksellerde çekirdek dışarı taşar; '
             'bunun için kenarı çoğaltmak ya da sıfırla doldurmak gibi bir kural seçilmelidir.</p>'),
        ]),
        dict(baslik='Histogram eşitleme', govde=[
            'Bir görüntünün <strong>histogramı</strong>, her gri düzeyden kaç piksel bulunduğunu gösterir. Fotoğraf '
            'loşsa histogram sol tarafta toplanır: kullanılabilir 256 düzeyin yalnızca bir bölümü kullanılmıştır ve '
            'görüntü soluk görünür. <em>Histogram eşitleme</em> (histogram equalization), düzeyleri öyle yeniden '
            'dağıtır ki histogram tüm aralığa yayılsın. Bu bir nokta işlemidir: her gri düzey, yalnızca kendi değerine '
            'bağlı bir tabloyla yenisine çevrilir.',
            ('tanim', 'Eşitleme dönüşümü', '<p><span class="m">L</span> düzey, <span class="m">N</span> piksel için '
             '<span class="m">T(v) = yuvarla( (BD(v) − BD<sub>en küçük</sub>) / (N − BD<sub>en küçük</sub>) · (L − 1) )</span>. '
             'Burada <span class="m">BD(v)</span>, değeri <span class="m">v</span> ya da daha küçük olan piksellerin sayısı '
             '(birikimli dağılım), <span class="m">BD<sub>en küçük</sub></span> sıfırdan büyük ilk BD değeridir.</p>'),
            ('ornek', 'Sekiz düzeyli loş bir görüntü', '<p>8×8 = 64 piksellik görüntüde gri düzeyler 0\'dan 7\'ye kadardır. '
             'Histogram: düzey 0..7 için sırasıyla <span class="m">16, 14, 8, 7, 7, 6, 5, 1</span> piksel (değerler '
             'temsilidir). Görüntü loştur: ortalama düzey <span class="m">146/64 ≈ 2,28</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Birikimli dağılım.</strong> <span class="m">BD = 16, 30, 38, 45, 52, 58, 63, 64</span>. '
             'En küçük sıfırdan büyük değer 16\'dır.</li>'
             '<li><strong>Dönüşüm.</strong> <span class="m">T(v) = (BD − 16)/48 · 7</span>: '
             '<span class="m">0; 2,04; 3,21; 4,23; 5,25; 6,13; 6,85; 7</span>.</li>'
             '<li><strong>Yuvarlama.</strong> Yeni düzeyler <span class="m">0→0, 1→2, 2→3, 3→4, 4→5, 5→6, 6→7, 7→7</span>.</li>'
             '<li><strong>Yeni histogram.</strong> Düzey 0: 16, düzey 2: 14, düzey 3: 8, düzey 4: 7, düzey 5: 7, düzey 6: 6, '
             'düzey 7: <span class="m">5 + 1 = 6</span>; düzey 1 boş. Ortalama düzey '
             '<span class="m">193/64 ≈ 3,02</span>.</li></ol>'
             '<p>Piksellerin çoğu daha yüksek bir düzeye taşınmış, ortalama yükselmiştir. Histogram yine de tam düz değildir: '
             'kusursuz eşit dağılımda her düzeyde 8 piksel olurdu, ama aynı düzeydeki pikseller birbirinden ayrılamaz; düzey '
             '0\'daki 16 piksel birlikte kalır. Eşitleme kalabalık düzeylerin arasını açar. Dönüşüm hiç azalmaz: koyu bir piksel hiçbir zaman daha parlak bir pikselin '
             'önüne geçmez.</p>'),
            ('hata', '<p>Eşitlemenin bilgi eklediğini sanmak. Yukarıdaki örnekte 6. ve 7. düzeyler aynı değere (7) '
             'eşlendi; iki düzey birleşti ve bu geri alınamaz. Düzey 1 ise artık hiç kullanılmıyor. Eşitleme var olan '
             'farkları açar, ama gürültüyü de açar; tıbbi ya da adli görüntüde parlaklığı değiştirdiği için ölçüm '
             'yapılacaksa özgün görüntü saklanmalıdır.</p>'),
        ]),
        dict(baslik='Eşikleme ve Otsu yöntemi', govde=[
            'Bir görüntüde nesneyi zeminden ayırmak için en basit yol <strong>eşiklemedir</strong>: bir eşik '
            '<span class="m">t</span> seçilir; <span class="m">t</span>\'ye eşit ya da ondan küçük pikseller '
            '"arka plan", büyük olanlar "ön plan" sayılır. Sonuç siyah-beyaz bir maskedir. Asıl soru eşiği nasıl '
            'seçeceğimizdir. Elle seçmek kolaydır ama ışık değişince bozulur. Otsu yöntemi eşiği histogramdan '
            'otomatik bulur.',
            'Fikir şudur: doğru eşik, pikselleri iki sınıfa öyle ayırır ki sınıflar birbirinden olabildiğince uzak olsun. '
            'Her aday <span class="m">t</span> için iki sınıfın ağırlıkları <span class="m">ω<sub>0</sub>, '
            'ω<sub>1</sub></span> (piksel oranları) ve ortalamaları <span class="m">μ<sub>0</sub>, μ<sub>1</sub></span> '
            'hesaplanır; <strong>sınıflar arası varyans</strong> en büyük olan <span class="m">t</span> seçilir.',
            ('tanim', 'Sınıflar arası varyans', '<span class="m">σ<sub>b</sub><sup>2</sup>(t) = ω<sub>0</sub> · '
             'ω<sub>1</sub> · (μ<sub>0</sub> − μ<sub>1</sub>)<sup>2</sup></span>. İki küme birbirinden ne kadar '
             'uzaksa ve ne kadar dengeliyse bu değer o kadar büyüktür.'),
            ('ornek', 'Sekiz düzeyli histogramda Otsu', '<p>20 piksellik bir görüntünün histogramı, düzey 0..7 için '
             '<span class="m">1, 5, 3, 1, 0, 2, 6, 2</span> piksel (değerler temsilidir). İki tepe görünür: koyu '
             'düzeyler 1–2 civarında, aydınlık düzeyler 6 civarında. Her <span class="m">t</span> için hesap:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>t</th><th>ω<sub>0</sub></th>'
             '<th>μ<sub>0</sub></th><th>μ<sub>1</sub></th><th>σ<sub>b</sub><sup>2</sup></th></tr></thead><tbody>'
             '<tr><td>0</td><td>0,05</td><td>0,00</td><td>3,89</td><td>0,72</td></tr>'
             '<tr><td>1</td><td>0,30</td><td>0,83</td><td>4,93</td><td>3,52</td></tr>'
             '<tr><td>2</td><td>0,45</td><td>1,22</td><td>5,73</td><td>5,02</td></tr>'
             '<tr><td>3</td><td>0,50</td><td>1,40</td><td>6,00</td><td>5,29</td></tr>'
             '<tr><td>4</td><td>0,50</td><td>1,40</td><td>6,00</td><td>5,29</td></tr>'
             '<tr><td>5</td><td>0,60</td><td>2,00</td><td>6,25</td><td>4,34</td></tr>'
             '<tr><td>6</td><td>0,90</td><td>3,33</td><td>7,00</td><td>1,21</td></tr>'
             '</tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong><span class="m">t = 3</span> için sınıflar.</strong> Koyu sınıf düzey 0–3: '
             '<span class="m">1+5+3+1 = 10</span> piksel, ağırlık 0,5; ortalama '
             '<span class="m">(0·1 + 1·5 + 2·3 + 3·1)/10 = 1,4</span>. Aydınlık sınıf düzey 4–7: 10 piksel; ortalama '
             '<span class="m">(5·2 + 6·6 + 7·2)/10 = 6,0</span>.</li>'
             '<li><strong>Varyans.</strong> <span class="m">σ<sub>b</sub><sup>2</sup> = 0,5 · 0,5 · (1,4 − 6,0)<sup>2</sup> '
             '= 0,25 · 21,16 = 5,29</span>.</li>'
             '<li><strong>Karar.</strong> En büyük değer <span class="m">t = 3</span> ve <span class="m">t = 4</span> için '
             'çıkar. Düzey 4\'te hiç piksel olmadığından iki eşik aynı bölünmeyi verir. Eşik 3 alınırsa 0–3 arka plan, 4–7 ön '
             'plan olur.</li></ol>'
             '<p>Eşik, iki tepenin arasındaki çukura düşmüştür. Histogramın tek tepeli olduğu ya da bir sınıfın çok '
             'küçük kaldığı görüntülerde Otsu yöntemi bu kadar iyi çalışmaz.</p>'),
            ('hata', '<p>Bir kez bulunan eşiği bütün görüntülere ya da görüntünün her yerine uygulamak. Yukarıdaki '
             'örnekte görüntü bir gölgeyle iki düzey kararırsa, 5. düzeydeki iki aydınlık piksel 3\'e düşer ve '
             '<span class="m">t = 3</span> ile arka plana atılır. Işık eşit değilse eşik görüntünün bölgelerine göre '
             '(yerel olarak) hesaplanır ya da görüntü önce aydınlatma düzeltmesinden geçirilir.</p>'),
            'Eşikleme sonucunda çoğu zaman tek tük gürültü pikselleri ve harflerde küçük boşluklar kalır. Bunları '
            '<em>morfolojik işlemler</em> düzeltir: <em>aşındırma</em> şekillerin kenarından ince bir katman siler, '
            '<em>genişletme</em> ekler. Ardından bağlı bileşenler etiketlenerek nesneler '
            'sayılır ve ölçülür. Böylece ders, bir ön işlem hattı kurmakla biter: gürültüyü süz, karşıtlığı aç, eşikle, '
            'şekilleri temizle.',
        ]),
    ],
    ozet=[
        'Görüntü bir sayı matrisidir; görüntü işleme bir matrisi başka bir matrise çevirir. Yöntemler önceden '
        'tanımlıdır, veriden öğrenilmez.',
        'Nokta işlemleri her pikseli kendi değerine göre, komşuluk işlemleri çevresindeki piksellere de bakarak '
        'değiştirir; en yaygın komşuluk işlemi çekirdekle evrişimdir.',
        'Aynı yamaya ortalama çekirdeği bulanıklaştırma, Sobel çekirdeği kenar bulma uygular; çekirdek ağırlıkları sonucu '
        'belirler.',
        'Histogram eşitleme, birikimli dağılımı kullanarak gri düzeyleri tüm aralığa yayar; karşıtlığı artırır ama '
        'bilgi eklemez.',
        'Otsu yöntemi, sınıflar arası varyansı en büyük yapan eşiği histogramdan bulur; ışık eşit değilse yerel eşik '
        'gerekir.',
    ],
    sorular=[
        ('<span class="m">[0 −1 0; −1 5 −1; 0 −1 0]</span> keskinleştirme çekirdeğini, ortası 40, dört yanı (üst, alt, sol, '
         'sağ) ve köşeleri 10 olan 3×3 yamanın merkezine uygulayın. Sonuç kaçtır?',
         'Köşelerin ağırlığı 0\'dır. Merkez: <span class="m">5·40 = 200</span>; dört komşu: '
         '<span class="m">−4·10 = −40</span>. Toplam <span class="m">160</span>. Merkez 40\'tan 160\'a çıktı: fark '
         'büyütüldü.'),
        ('Dört düzeyli (0–3) 16 piksellik bir görüntüde histogram <span class="m">4, 4, 0, 8</span>\'dir. Histogram '
         'eşitleme tablosunu çıkarın.',
         'BD = 4, 8, 8, 16; en küçük 4. <span class="m">T(v) = (BD − 4)/12 · 3</span>: '
         '<span class="m">0; 1; 1; 3</span>. Yani 0→0, 1→1, 2→1, 3→3. Düzey 2 hiç piksel içermediği için hangi değere '
         'gittiği yeni histogramı etkilemez.'),
        ('Histogramı düzey 0..7 için <span class="m">3, 1, 1, 0, 0, 1, 1, 3</span> olan görüntüde '
         '<span class="m">t = 1</span> ve <span class="m">t = 2</span> eşiklerini Otsu ölçütüyle karşılaştırın.',
         '<span class="m">t = 1</span>: ω<sub>0</sub> = 0,4, μ<sub>0</sub> = 1/4 = 0,25, ω<sub>1</sub> = 0,6, '
         'μ<sub>1</sub> = 34/6 ≈ 5,67; <span class="m">σ<sub>b</sub><sup>2</sup> = 0,4·0,6·5,42<sup>2</sup> ≈ 7,04</span>. '
         '<span class="m">t = 2</span>: ω = 0,5 ve 0,5, μ<sub>0</sub> = 3/5 = 0,6, μ<sub>1</sub> = 32/5 = 6,4; '
         '<span class="m">σ<sub>b</sub><sup>2</sup> = 0,25·5,8<sup>2</sup> = 8,41</span>. 2 daha iyi (3 ve 4 de aynı '
         'bölünmeyi, aynı değeri verir).'),
        ('3×3 bir yamada sekiz piksel 10, ortadaki piksel 255 (tuz gürültüsü). Ortalama ve ortanca (medyan) '
         'süzgeçlerinin merkezdeki çıktısını hesaplayın; hangisi gürültü için uygundur?',
         'Ortalama: <span class="m">(8·10 + 255)/9 = 335/9 ≈ 37,2</span>; gürültü silinmez, 37\'lik bir leke olarak '
         'yayılır. Ortanca: sıralı dokuz değerin ortancası (5. değer) <span class="m">10</span>; gürültü tümüyle '
         'silinir. Aykırı tek tük piksellerde ortanca süzgeç uygundur.'),
        ('1024×768 piksellik, 8 bitlik gri düzeyli bir görüntü kaç bayt yer tutar? Aynı boyutta 24 bitlik renkli bir '
         'görüntü kaç bayt?',
         'Gri: <span class="m">1024·768 = 786 432</span> bayt (768 KiB). Renkli: piksel başına 3 bayt, '
         '<span class="m">786 432·3 = 2 359 296</span> bayt (2,25 MiB; 1 MiB = 1024 KiB).'),
        ('Taranmış bir fatura önce lekelerden arındırılıyor, karşıtlığı artırılıyor, siyah-beyaza çevriliyor ve '
         'sonra harfleri okunup tutar alanı çıkarılıyor. Hangi adımlar görüntü işlemenin, hangisi bilgisayarlı '
         'görünün işidir?',
         'Leke giderme (medyan süzgeç), karşıtlık (histogram eşitleme) ve siyah-beyaza çevirme (Otsu) görüntü '
         'işlemedir: girdi de çıktı da çoğunlukla görüntüdür. Harfleri okumak ve tutarı çıkarmak görüntüden anlam çıkarmaktır; '
         'bu bilgisayarlı görüdür.'),
    ],
    ileri=[
        'R. C. Gonzalez ve R. E. Woods, <em>Digital Image Processing</em> (4. baskı, 2018): dersin klasik ders kitabı; '
        'nokta işlemlerinden, süzgeçlerden ve eşiklemeden sıkıştırmaya kadar bütün konuları anlatır.',
        'W. Burger ve M. J. Burge, <em>Digital Image Processing: An Algorithmic Introduction</em> (3. baskı, 2022): her '
        'yöntemi algoritma ve kodla verir; bu nottaki türden elle hesapları bilgisayara taşımak için uygundur.',
        'A. K. Jain, <em>Fundamentals of Digital Image Processing</em> (1989): doğrusal sistemler ve dönüşümler '
        'yönünden kuramsal bir çerçeve sunar.',
    ],
)
