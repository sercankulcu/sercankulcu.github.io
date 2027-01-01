# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 29 ders notu, Zaman Serisi Analizi ve Tahmin: eğilim ve mevsimsellik, durağanlık ve öz ilinti, üstel düzleştirme ve tahmin değerlendirme, çözümlü örnekler.',
    lead=('Bir market zinciri gelecek haftanın süt satışını bilmek istiyor. Elinde yıllardır her gün tutulan satış '
          'sayıları var; ama bu sayılar rastgele çekilmiş bağımsız örnekler değil, birbirini izleyen ölçümler. Pazartesi '
          'satışı hafta sonundan, bu yılın yazı geçen yılın yazından etkileniyor. Zaman serisi analizi bu sıranın '
          'bilgisini kullanmanın dersidir: seriyi eğilim, mevsim ve gürültüye ayırmak, geçmişin geleceği nasıl '
          'etkilediğini ölçmek ve tahmini belirsizliğiyle birlikte vermek. Bu not dersi tanıtır ve üç çekirdek fikrini '
          'küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Seri bileşenleri', 'Bir seriyi eğilim, mevsimsellik ve gürültüye ayırmak; eklemeli ayrıştırmayı küçük bir '
                             'seride elle uygulamak.'),
        ('Fark alma', 'Birinci ve mevsimsel farkın hangi bileşeni sildiğini hesaplayarak göstermek.'),
        ('Öz ilinti', 'Bir serinin öz ilinti katsayısını hesaplamak ve özbağlanım (AR) modelinin tahmininin ortalamaya '
                      'nasıl döndüğünü izlemek.'),
        ('Tahmin ve doğrulama', 'Üstel düzleştirmeyle tahmin üretmek, zamana göre doğrulamada hatayı ölçmek ve tahmin '
                                'aralığını yorumlamak.'),
        ('Dersin yeri', 'Zaman serisi analizini istatistik, sinyal işleme, makine öğrenmesi ve derin öğrenmeden ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Olasılık ve istatistikte çoğu zaman gözlemlerin birbirinden bağımsız olduğunu varsayarız: bir örneklemdeki '
        'kişilerin boyu hangi sırayla çekilirse çekilsin sonucu değiştirmez. Zaman serisinde bu varsayım çöker. '
        'Ölçümlerin <em>sırası</em> bilginin kendisidir: dünkü sıcaklık bugünkü hakkında bir şey söyler, ocak ayının '
        'satışı şubat ayınınkini etkiler. Ders bu bağımlılığı bir kusur olarak değil, tahmin için kullanılacak bir '
        'kaynak olarak ele alır.',
        'Bu bakışın iki sonucu hemen görülür. Birincisi, veriyi karıştırarak bölemeyiz: model hep geçmişle eğitilir, '
        'gelecekle sınanır. İkincisi, tahmin tek bir sayı olmaz; ufuk uzadıkça belirsizlik büyür ve bunu söylemeden '
        'verilen tahmin eksiktir. Ders boyunca üç soru dönüp durur: seride ne var (eğilim, mevsim, gürültü)? Geçmiş '
        'geleceği ne kadar belirliyor (öz ilinti)? Tahmine ne kadar güvenebiliriz (doğrulama ve aralık)?',
        ('h3', 'Dört bileşen'),
        'Klasik bakış bir seriyi dört parçaya ayırır: uzun vadeli yön olan <strong>eğilim</strong>, sabit aralıkla '
        'yinelenen <strong>mevsimsellik</strong> (hafta, ay, yıl), eğilim çevresindeki daha uzun ve düzensiz '
        '<em>döngüler</em> ve açıklanamayan <strong>gürültü</strong>. Parçalar toplanıyorsa model <em>eklemelidir</em>; '
        'mevsim dalgası seri büyüdükçe büyüyorsa parçalar çarpılır ve logaritma almak çarpımı toplama çevirir. Aşağıdaki '
        'üç çekirdek bölüm bu ayrımın üstüne kurulur.',
    ],
    cekirdek=[
        dict(baslik='Eğilim, mevsimsellik ve fark alma', govde=[
            'Bir seriyi anlamanın ilk adımı onu parçalarına ayırmaktır. <em>Eklemeli ayrıştırmada</em> '
            '<span class="m">y<sub>t</sub> = T<sub>t</sub> + S<sub>t</sub> + e<sub>t</sub></span> yazılır: eğilim, mevsim '
            've kalan. Eğilim, mevsim uzunluğu kadar pencereli bir <strong>hareketli ortalamayla</strong> kestirilir; '
            'her pencere mevsimin bütün evrelerini bir kez içerdiği için dalga birbirini götürür. Sonra seriden eğilim '
            'çıkarılır ve her mevsim için kalanların ortalaması alınır: bu <em>mevsim indeksidir</em>.',
            ('tanim', 'Merkezli hareketli ortalama', '<p>Dönem uzunluğu çift olduğunda (üç aylık veride 4) pencere '
             'ortalaması iki ölçümün arasına düşer. Bunu düzeltmek için uçlara yarım ağırlık verilir: '
             '<span class="m">T<sub>t</sub> = (½y<sub>t−2</sub> + y<sub>t−1</sub> + y<sub>t</sub> + y<sub>t+1</sub> + '
             '½y<sub>t+2</sub>) / 4</span>.</p>'),
            ('ornek', 'Üç yıllık üç aylık bir seriyi ayrıştırmak', '<p>Üç yılın üç aylık satışı (değerler temsilidir): '
             '<span class="m">12, 18, 14, 8 | 16, 22, 18, 12 | 20, 26, 22, 16</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Eğilim.</strong> <span class="m">T<sub>3</sub> = (6 + 18 + 14 + 8 + 8)/4 = 13,5</span>; '
             '<span class="m">T<sub>4</sub> = (9 + 14 + 8 + 16 + 11)/4 = 14,5</span>. Aynı biçimde '
             '<span class="m">T<sub>3</sub>…T<sub>10</sub> = 13,5; 14,5; 15,5; 16,5; 17,5; 18,5; 19,5; 20,5</span>: '
             'eğilim her çeyrekte 1 artıyor. Uçlarda ikişer değer eksik kalır.</li>'
             '<li><strong>Eğilimsiz seri.</strong> <span class="m">y − T</span> değerleri, <span class="m">t = 3…10</span> '
             'için: <span class="m">0,5; −6,5; 0,5; 5,5; 0,5; −6,5; 0,5; 5,5</span>.</li>'
             '<li><strong>Mevsim indeksleri.</strong> Her çeyreğin iki değeri aynı çıktığından ortalamalar: Ç1 = 0,5, '
             'Ç2 = 5,5, Ç3 = 0,5, Ç4 = −6,5. Toplamları <span class="m">0,5 + 5,5 + 0,5 − 6,5 = 0</span> olduğu için '
             'ayrıca ortalama çıkarmak gerekmez. Dördüncü çeyrek her yıl eğilimin 6,5 altında.</li>'
             '<li><strong>Tahmin.</strong> Eğilim aynı hızla sürerse <span class="m">T<sub>13</sub> = 23,5</span>, '
             '<span class="m">T<sub>14</sub> = 24,5</span>. Dördüncü yılın ilk iki çeyreği: '
             '<span class="m">23,5 + 0,5 = 24</span> ve <span class="m">24,5 + 5,5 = 30</span>.</li></ol>'
             '<p>Bu temsilî seride gürültü sıfır çıktı; gerçek veride kalan değerler küçük ama sıfır olmayan sayılardır.</p>'),
            'Ayrıştırma seriyi anlamak içindir. Modeli kurmadan önce çoğu zaman seriyi <strong>durağan</strong> hale '
            'getirmek gerekir, yani ortalaması zamanla kaymayan bir seri elde etmek. Bunun en kısa yolu <em>fark '
            'almaktır</em>: <span class="m">y′<sub>t</sub> = y<sub>t</sub> − y<sub>t−1</sub></span>. Mevsim varsa '
            '<em>mevsimsel fark</em> kullanılır: <span class="m">y<sub>t</sub> − y<sub>t−4</sub></span> (üç aylık veri '
            'için).',
            ('ornek', 'Fark almak neyi siler?', '<p>Yukarıdaki seriye iki fark da uygulanır.</p>'
             '<ul><li><strong>Birinci fark</strong> (<span class="m">y<sub>t</sub> − y<sub>t−1</sub></span>): '
             '<span class="m">6, −4, −6, 8, 6, −4, −6, 8, 6, −4, −6</span>. Eğilim silindi ama değerler hâlâ dört '
             'adımda bir yineleniyor; mevsim duruyor.</li>'
             '<li><strong>Mevsimsel fark</strong> (<span class="m">y<sub>t</sub> − y<sub>t−4</sub></span>): '
             '<span class="m">4, 4, 4, 4, 4, 4, 4, 4</span>. Mevsim silindi; geriye eğilimin yıllık artışı olan sabit '
             '4 kaldı.</li></ul>'),
            ('hata', '<p>Birinci farkın mevsimselliği de sildiğini sanmak. Yukarıdaki örnekte birinci fark mevsimin '
             'şeklini (6, −4, −6, 8) olduğu gibi taşıyor. Mevsimsel seride önce mevsimsel fark alınır; eğilim hâlâ '
             'duruyorsa ardından birinci fark da uygulanır. Gereğinden fazla fark almak da zararlıdır: gürültüyü '
             'büyütür.</p>'),
        ]),
        dict(baslik='Durağanlık, öz ilinti ve özbağlanım', govde=[
            'Bir seri <strong>durağansa</strong> ortalaması, varyansı ve geçmişiyle ilişkisi zamanla değişmez. Bu '
            'sayede bir dönemde öğrenilen örüntü başka bir dönemde de geçerli sayılabilir; ARIMA ailesi gibi klasik '
            'modeller bu varsayımla kurulur. Eğilimli ya da mevsimli bir seri durağan değildir; fark alma, logaritma ve '
            'ayrıştırma seriyi durağana yaklaştırmak için kullanılır.',
            'Durağan bir serinin yapısını <strong>öz ilinti</strong> gösterir: serinin kendi gecikmeli kopyasıyla '
            'ilintisi (korelasyonu). Gecikme <span class="m">k</span> için öz ilinti katsayısı, ortalamadan sapmaların çarpımlarının '
            'toplamının, sapmaların kareleri toplamına oranıdır.',
            ('tanim', 'Öz ilinti katsayısı', '<p><span class="m">r<sub>k</sub> = Σ<sub>t=k+1…n</sub> (y<sub>t</sub> − ȳ)'
             '(y<sub>t−k</sub> − ȳ) / Σ<sub>t=1…n</sub> (y<sub>t</sub> − ȳ)<sup>2</sup></span>. '
             '<span class="m">r<sub>k</sub></span>, −1 ile 1 arasındadır; gecikmeye göre çizilmiş grafiğine ACF '
             '(autocorrelation function) denir. Gürültüden başka bir şey yoksa katsayıların yaklaşık %95\'i '
             '<span class="m">±2/√n</span> bandının içinde kalır.</p>'),
            ('ornek', 'Sekiz ölçümde öz ilinti', '<p>Seri: <span class="m">3, 5, 4, 6, 8, 7, 9, 10</span> '
             '(<span class="m">n = 8</span>, değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortalama.</strong> <span class="m">ȳ = 52/8 = 6,5</span>; sapmalar '
             '<span class="m">−3,5; −1,5; −2,5; −0,5; 1,5; 0,5; 2,5; 3,5</span>.</li>'
             '<li><strong>Payda.</strong> Sapmaların kareleri toplamı '
             '<span class="m">12,25 + 2,25 + 6,25 + 0,25 + 2,25 + 0,25 + 6,25 + 12,25 = 42</span>.</li>'
             '<li><strong>Gecikme 1.</strong> Komşu sapmaların çarpımları toplamı '
             '<span class="m">20,25</span>; <span class="m">r<sub>1</sub> = 20,25/42 ≈ 0,48</span>.</li>'
             '<li><strong>Gecikme 2.</strong> İki adım ötedeki çarpımların toplamı <span class="m">11</span>; '
             '<span class="m">r<sub>2</sub> = 11/42 ≈ 0,26</span>.</li>'
             '<li><strong>Yorum.</strong> Bant <span class="m">±2/√8 ≈ ±0,71</span>. İki katsayı da bandın içinde: bu '
             'kadar kısa bir seride bağımlılığı gürültüden ayıramayız. Seri yükselme de gösteriyor; gerçek bir çözümlemede öz '
             'ilintiye bakmadan önce farkı alınırdı. Burada amaç yalnızca hesabı göstermektir.</li></ol>'),
            'En basit öz ilintili model <strong>birinci derece özbağlanımdır</strong>, AR(1): '
            '<span class="m">y<sub>t</sub> − μ = φ (y<sub>t−1</sub> − μ) + e<sub>t</sub></span>. Burada '
            '<span class="m">μ</span> serinin ortalaması, <span class="m">φ</span> geçmişin bugüne taşınan payıdır. '
            '<span class="m">|φ| &lt; 1</span> ise seri durağandır ve ACF <span class="m">φ<sup>k</sup></span> hızıyla '
            'söner. Tahmin için gürültünün beklenen değeri 0 alınır, yani <span class="m">h</span> adım ötesinin tahmini '
            '<span class="m">μ + φ<sup>h</sup>(y<sub>n</sub> − μ)</span> olur.',
            ('ornek', 'AR(1) tahmini ortalamaya döner', '<p><span class="m">μ = 50</span>, <span class="m">φ = 0,8</span>, '
             'son gözlem <span class="m">y<sub>n</sub> = 60</span> olsun; son gözlem ortalamanın 10 üstünde.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">h = 1</span>: <span class="m">50 + 0,8 · 10 = 58</span>.</li>'
             '<li><span class="m">h = 2</span>: <span class="m">50 + 0,8<sup>2</sup> · 10 = 56,4</span>.</li>'
             '<li><span class="m">h = 3</span>: <span class="m">50 + 0,8<sup>3</sup> · 10 = 55,12</span>; '
             '<span class="m">h = 4</span>: <span class="m">54,096</span>.</li></ol>'
             '<p>Tahmin her adımda ortalamaya yaklaşıyor: geçmişin etkisi <span class="m">φ</span> ile çarpılarak '
             'eriyor. <span class="m">φ</span> 1\'e yakınsa bellek uzundur, 0\'a yakınsa model neredeyse ortalamayı '
             'tahmin eder. <span class="m">φ = 1</span> olursa seri rastgele yürüyüştür (her değer, bir öncekine '
             'rastgele bir adım eklenmiş hâlidir) ve durağan değildir; farkı alınmalıdır.</p>'),
            '<strong>ARIMA</strong> (autoregressive integrated moving average) adının üç parçası vardır: AR özbağlanımdır; "I" '
            '(bütünleşik) fark almayı, MA ise geçmiş tahmin <em>hatalarının</em> ağırlıklı toplamını modele katmayı gösterir. '
            'Buradaki "hareketli ortalama", yukarıda eğilimi bulan hareketli ortalamadan farklıdır.',
            ('hata', '<p>Öz ilinti grafiğinde bandın dışına çıkan tek bir çubuğu bağımlılık kanıtı saymak. %95 bandı '
             'kullanıldığında saf gürültüde bile yirmi gecikmeden ortalama biri banda sığmaz. Tek tek çubuklardan çok '
             'örüntüye bakılır: ilk gecikmeler anlamlı ve düzgün sönüyor mu, yoksa her mevsim gecikmesinde bir tepe mi '
             'var?</p>'),
        ]),
        dict(baslik='Üstel düzleştirme ve tahmini sınamak', govde=[
            'Modelin yapısı ne olursa olsun, bir tahmin yöntemini asıl ayıran şey yeni veriyle sınandığında ne kadar '
            'yanıldığıdır. En basit ve şaşırtıcı derecede güçlü yöntemlerden biri <strong>üstel düzleştirmedir</strong>: '
            'geleceğin tahmini, geçmiş değerlerin <em>üstel azalan ağırlıklı</em> ortalamasıdır. Yakın geçmiş daha çok, '
            'uzak geçmiş daha az sayılır.',
            ('tanim', 'Basit üstel düzleştirme', '<p><span class="m">ℓ<sub>t</sub> = α y<sub>t</sub> + (1 − α) '
             'ℓ<sub>t−1</sub></span>, başlangıç <span class="m">ℓ<sub>1</sub> = y<sub>1</sub></span>. '
             '<span class="m">ℓ<sub>t</sub></span> serinin düzeyidir; bir sonraki değerin tahmini '
             '<span class="m">ŷ<sub>t+1</sub> = ℓ<sub>t</sub></span> ve ileri ufuklar için de aynıdır. '
             '<span class="m">α</span> 0 ile 1 arasındadır: 1\'e yakınsa tahmin son gözleme yapışır, 0\'a yakınsa '
             'yavaş kayar. Bu basit biçim eğilimi ve mevsimi izlemez; ikisini de ekleyen biçimine Holt-Winters yöntemi '
             'denir.</p>'),
            ('ornek', 'Düzleştirme ve tek adım hatası', '<p>Seri: <span class="m">20, 24, 22, 26, 30, 28</span>, '
             '<span class="m">α = 0,5</span> (değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Düzey.</strong> <span class="m">ℓ<sub>1</sub> = 20</span>; '
             '<span class="m">ℓ<sub>2</sub> = 0,5·24 + 0,5·20 = 22</span>; <span class="m">ℓ<sub>3</sub> = 22</span>; '
             '<span class="m">ℓ<sub>4</sub> = 24</span>; <span class="m">ℓ<sub>5</sub> = 27</span>; '
             '<span class="m">ℓ<sub>6</sub> = 27,5</span>.</li>'
             '<li><strong>Tek adım tahminler.</strong> <span class="m">t = 2…6</span> için tahmin bir önceki düzeydir: '
             '<span class="m">20, 22, 22, 24, 27</span>. Gerçek değerler <span class="m">24, 22, 26, 30, 28</span>; '
             'hataların mutlak değerleri <span class="m">4, 0, 4, 6, 1</span>.</li>'
             '<li><strong>Ortalama mutlak hata.</strong> <span class="m">MAE = (4 + 0 + 4 + 6 + 1)/5 = 3,0</span>.</li>'
             '<li><strong>Karşılaştırma.</strong> "Naif" yöntemin (tahmin = bir önceki değer) mutlak '
             'hataları <span class="m">4, 2, 4, 4, 2</span>, <span class="m">MAE = 3,2</span>. Düzleştirme biraz daha '
             'iyi; ama beş nokta bir sonuç için çok az, fark tesadüf olabilir.</li>'
             '<li><strong>Gelecek.</strong> Sonraki değerin tahmini <span class="m">27,5</span>. Hataların kareleri '
             'ortalaması <span class="m">(16 + 0 + 16 + 36 + 1)/5 = 13,8</span>, karekökü '
             '<span class="m">≈ 3,71</span>. Hatalar yaklaşık normal varsayılırsa %95 tahmin aralığı '
             '<span class="m">27,5 ± 1,96 · 3,71 ≈ 27,5 ± 7,3</span>, yani <span class="m">[20,2; 34,8]</span> olur.</li>'
             '</ol>'
             '<p>Aralık, tek sayının söylemediğini söyler: tahmin 27,5, ama 20 ile 35 arasındaki değerler şaşırtıcı '
             'sayılmaz. Yalnız beş hatadan hesaplandığı için bu aralık da kabadır.</p>'),
            ('h3', 'Zamana göre doğrulama'),
            'Makine öğrenmesinde örnekleri karıştırıp eğitim ve test diye bölmek olağandır. Zaman serisinde bu '
            'yasaktır: rastgele bölünmüş bir test kümesinin noktaları eğitimdeki komşularının arasına düşer ve model '
            'geleceği bilerek geçmişi tahmin eder. Doğru yol <em>kaydırmalı doğrulamadır</em> (rolling origin): ilk '
            '<span class="m">k</span> noktayla eğit, sonraki noktayı tahmin et, hatayı kaydet; pencereyi bir adım '
            'ilerlet ve yinele. Yukarıdaki tek adım hatalar tam olarak bu düzenle hesaplandı: her tahmin yalnızca '
            'kendisinden önceki veriyi kullandı.',
            'Hata ölçütü için de seçim vardır: MAE sade ve aykırı değerlere dayanıklıdır, kök ortalama kare hata (RMSE) '
            'büyük hataları daha çok cezalandırır. Seriler arası karşılaştırmada ölçekten bağımsız olan yüzde hata '
            'ya da naif yönteme oranlanmış hata kullanılır. Hangisi seçilirse seçilsin, her yeni yöntem '
            '<em>naif ya da mevsimsel naif tahminle</em> karşılaştırılır: bunu geçemeyen karmaşık model gereksizdir.',
            ('hata', '<p>Seriyi ölçeklemek ya da bütün seriyle ortalama almak gibi işlemleri bölmeden önce yapmak. '
             'Ortalama ve standart sapma yalnızca eğitim bölümünden hesaplanmalı; aksi halde test dönemindeki değerler '
             'eğitime sızar ve sınamadaki başarı sahte çıkar.</p>'),
        ]),
    ],
    ozet=[
        'Zaman serisinde gözlemlerin sırası bilginin kendisidir; seri eğilim, mevsimsellik ve gürültüye ayrılır ve '
        'tahmin bu yapıyı sürdürür.',
        'Hareketli ortalama eğilimi, mevsim indeksleri tekrarlayan dalgayı verir; birinci fark eğilimi, mevsimsel fark '
        'mevsimi siler.',
        'Durağan seride öz ilinti geçmişin etkisini ölçer; AR(1) tahmini ortalamaya <span class="m">φ<sup>h</sup></span> '
        'hızıyla döner, ARIMA bu fikre fark almayı ekler.',
        'Üstel düzleştirme yakın geçmişe üstel azalan ağırlık verir; basit ama güçlü bir yöntemdir. Her yeni '
        'yöntem önce naif tahmini geçmelidir.',
        'Sınama zaman sırasına uyar (kaydırmalı doğrulama); tahmin aralığıyla birlikte verilir ve naif tahminle kıyaslanır.',
    ],
    sorular=[
        ('Üç aylık bir satış serisinin eğilimi 44, mevsim indeksleri sırayla +5, +10, −3, −12. Eklemeli modelle '
         'üçüncü çeyreğin tahmini nedir? İndekslerin toplamı neden 0 olur?',
         '<span class="m">44 + (−3) = 41</span>. İndeksler eğilimin etrafındaki dalgayı gösterir; ortalama sapma sıfır '
         'olmalıdır, yoksa fark eğilime aittir (burada <span class="m">5 + 10 − 3 − 12 = 0</span>).'),
        ('Seri <span class="m">5, 8, 12, 17, 23</span>. Birinci ve ikinci farkları bulun. Eğilim hangi türdendir?',
         'Birinci fark <span class="m">3, 4, 5, 6</span>; ikinci fark <span class="m">1, 1, 1</span>. Birinci fark '
         'doğrusal arttığı için eğilim ikinci derecedendir; ikinci fark sabit olduğundan iki kez fark almak seriyi '
         'durağan yapar.'),
        ('Seri <span class="m">2, 4, 6, 8</span>. Gecikme 1 öz ilinti katsayısını hesaplayın.',
         '<span class="m">ȳ = 5</span>; sapmalar <span class="m">−3, −1, 1, 3</span>. Payda '
         '<span class="m">9 + 1 + 1 + 9 = 20</span>. Pay '
         '<span class="m">(−1)(−3) + (1)(−1) + (3)(1) = 3 − 1 + 3 = 5</span>. '
         '<span class="m">r<sub>1</sub> = 5/20 = 0,25</span>.'),
        ('AR(1) modelinde <span class="m">μ = 10</span>, <span class="m">φ = 0,5</span>, son gözlem 14. Sonraki üç '
         'değerin tahmini nedir?',
         'Sapma 4. <span class="m">h = 1</span>: <span class="m">10 + 0,5·4 = 12</span>; '
         '<span class="m">h = 2</span>: <span class="m">10 + 0,25·4 = 11</span>; '
         '<span class="m">h = 3</span>: <span class="m">10 + 0,125·4 = 10,5</span>. Tahmin ortalama olan 10\'a yaklaşır.'),
        ('Basit üstel düzleştirme, <span class="m">α = 0,3</span>, seri <span class="m">10, 20, 10</span>. Üçüncü '
         'gözlemden sonra düzeyi ve dördüncü değerin tahminini bulun.',
         '<span class="m">ℓ<sub>1</sub> = 10</span>; <span class="m">ℓ<sub>2</sub> = 0,3·20 + 0,7·10 = 13</span>; '
         '<span class="m">ℓ<sub>3</sub> = 0,3·10 + 0,7·13 = 12,1</span>. Tahmin <span class="m">12,1</span>. Düşük '
         '<span class="m">α</span> ikinci gözlemdeki sıçramaya zayıf tepki verdi.'),
        ('Bir analist aylık satış serisini rastgele %80 eğitim, %20 test diye bölüp çok düşük hata buluyor. Neden '
         'güvenilmez ve doğru yol nedir?',
         'Test ayları eğitimdeki komşu ayların arasına düşer; model aradaki değerleri biliyor (geleceğin bilgisi '
         'sızıyor) ve iyimser bir hata görüyor. Doğru yol zamana göre bölmek ya da kaydırmalı doğrulamadır: eğitim hep '
         'testten önce gelir. Sonuç naif ya da mevsimsel naif tahminle de kıyaslanmalıdır.'),
    ],
    ileri=[
        'R. J. Hyndman ve G. Athanasopoulos, <em>Forecasting: Principles and Practice</em> (3. baskı, 2021): ayrıştırma, '
        'üstel düzleştirme, ARIMA ve kaydırmalı doğrulamayı serbestçe okunabilen, uygulamalı bir anlatımla verir.',
        'G. E. P. Box, G. M. Jenkins, G. C. Reinsel ve G. M. Ljung, <em>Time Series Analysis: Forecasting and Control</em> '
        '(5. baskı, 2015): ARIMA modellerini kurma yönteminin kaynağıdır.',
        'R. H. Shumway ve D. S. Stoffer, <em>Time Series Analysis and Its Applications</em> (4. baskı, 2017): öz ilinti, '
        'AR modelleri, durum uzayı ve spektral analizi daha kuramsal bir düzeyde anlatır.',
    ],
)
