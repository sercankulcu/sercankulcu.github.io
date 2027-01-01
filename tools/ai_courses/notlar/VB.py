# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 26 ders notu, Veri Bilimi: düzenli ve eksik veri, keşifsel analiz ve görselleştirme, A/B testi ve çıkarım, çözümlü örnekler.',
    lead=('Bir mağaza zinciri, mobil uygulamasındaki yeni ödeme ekranının satışları artırıp artırmadığını öğrenmek istiyor. '
          'Elde bir kullanıcı tablosu var; bazı hücreler boş, bazı değerler olanaksız, iki ekranı karşılaştıran sayılar da '
          'birbirine yakın. Veri bilimi, böyle bir soruyu veriden karara taşıyan işin dersidir: veriyi düzene sokmak, '
          'eksiklerle başa çıkmak, ona bakarak tanımak, sonra farkın tesadüf olup olmadığını dürüstçe sınamak. Bu not '
          'dersi tanıtır ve üç çekirdek fikrini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Soru ve süreç', 'Bir iş sorusunu karara bağlanabilir bir soruya ve ölçüte çevirmek; veri bilimi sürecinin '
                          'adımlarını sıralamak.'),
        ('Düzenli ve eksik veri', 'Bir tabloyu düzenli biçime getirmek; eksik değer türlerini ayırmak ve basit '
                                  'doldurma yöntemlerinin sonucu nasıl etkilediğini hesaplamak.'),
        ('Keşifsel analiz', 'Beş sayı özetini ve çeyrekler açıklığı kuralını elle uygulamak; neden grafiğe bakmak '
                            'gerektiğini Anscombe dörtlüsüyle açıklamak.'),
        ('Çıkarım', 'Bir A/B testinde iki oran farkının z istatistiğini, p değerini ve güven aralığını hesaplayıp '
                    'yorumlamak.'),
        ('Dersin yeri', 'Veri biliminin makine öğrenmesi, veri madenciliği, istatistik ve büyük veri sistemleriyle '
                        'ilişkisini söylemek.'),
    ],
    giris=[
        'Veri biliminde iş bir sorudan başlar, veriden değil. "Yeni ödeme ekranı satışları artırdı mı?" bir iş '
        'sorusudur; veriye sorulabilir hâle gelmesi için ölçütün (ödeme tamamlama oranı), kıyaslamanın (eski ekran ile '
        'yeni ekran) ve kararın (yeni ekran herkese açılsın mı?) adının konması gerekir. Soru bulanık kaldıkça en iyi '
        'model bile yanlış şeyi yanıtlar.',
        'Soru netleşince süreç bilinen bir sırayı izler: veri edinmek, temizlemek, keşfetmek, modellemek ya da '
        'sınamak, sonucu anlatmak. Pratikte zamanın büyük kısmı ilk üç adımda geçer, çünkü gerçek veri eksik, tutarsız ve '
        'çoğu zaman başka bir amaç için toplanmıştır. Derste bu yüzden model kurmaktan çok, verinin <em>ne söylediğini ve '
        'ne söyleyemeyeceğini</em> bilmek öğretilir.',
        ('h3', 'Dersin ayırt edici yanı'),
        'Veri bilimi, tahmin başarımını en çoğa çıkarmayı hedefleyen <a href="Bolum_03_Makine_Ogrenmesi.html">makine '
        'öğrenmesinden</a> ve büyük veride örüntü arayan <a href="Bolum_25_Veri_Madenciligi.html">veri '
        'madenciliğinden</a> bir adım geriden bakar: önemli olan modelin kendisi değil, verilen karardır. Bu yüzden '
        'derste "bu fark tesadüf olabilir mi?", "bu veri kimi temsil ediyor?", "bu grafik doğruyu mu söylüyor?" gibi '
        'sorular, bir algoritmanın ayrıntısından daha sık sorulur.',
    ],
    cekirdek=[
        dict(baslik='Düzenli veri ve eksik değerler', govde=[
            'Çözümlemeye geçmeden önce tablonun biçimi doğru olmalıdır. <strong>Düzenli veride</strong> (tidy data) her '
            'değişken bir sütun, her gözlem bir satır, her ölçüm türü ayrı bir tablodur. Aylık satışların her ay için ayrı '
            'sütunda durduğu "geniş" bir tablo çoğu araca uymaz; ayı da bir sütun yapan "uzun" biçim hem gruplamayı hem '
            'çizmeyi kolaylaştırır.',
            ('tablo', ['Geniş (düzensiz)', 'Uzun (düzenli)'],
             [['Mağaza | Ocak | Şubat<br>A | 10 | 12<br>B | 8 | 9',
               'Mağaza | Ay | Satış<br>A | Ocak | 10<br>A | Şubat | 12<br>B | Ocak | 8<br>B | Şubat | 9']]),
            'Düzenli tablodan sonraki ilk sorun eksik değerlerdir. Bir değerin neden eksik olduğu, onunla ne yapılacağını '
            'belirler. Üç durum ayırt edilir. Değer rastgele eksikse (<em>tamamen rastgele eksik</em>, MCAR; örneğin '
            'sensör arada bir kapanıyor) eksiği olan satırları atmak sonucu yanıltmaz, yalnızca veriyi azaltır. Eksiklik '
            'başka bir gözlenen değişkene bağlıysa (<em>rastgele eksik</em>, MAR) o değişkeni hesaba katan yöntemler '
            'gerekir. Eksiklik değerin kendisine bağlıysa (<em>rastgele olmayan eksik</em>, MNAR; yüksek gelirliler gelir '
            'sorusunu boş bırakıyor) veride bu bilgi yoktur ve basit yöntemler yanlış sonuç verir.',
            ('ornek', 'Gelir sorusunda eksik cevaplar', '<p>8 haneye aylık gelir soruluyor (bin TL, değerler temsilidir). '
             'Altısı cevap veriyor: <span class="m">20, 22, 25, 28, 30, 35</span>. İki hane boş bırakıyor; sonradan öğrenilen '
             'gerçek değerleri <span class="m">60</span> ve <span class="m">90</span> (yüksek gelirliler cevap vermemiş).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tam satırlı çözümleme.</strong> Eksik satırlar atılır: ortalama '
             '<span class="m">160/6 ≈ 26,7</span>, standart sapma <span class="m">≈ 5,5</span> (örneklem standart sapması: '
             'kare sapmaların toplamı n − 1\'e bölünür).</li>'
             '<li><strong>Gerçek durum.</strong> Sekiz değerin ortalaması <span class="m">310/8 = 38,75</span>, ortancası '
             '<span class="m">29</span>, standart sapması <span class="m">≈ 24,2</span>. Tam satırlı ortalama yaklaşık 12 '
             'bin TL düşük kaldı.</li>'
             '<li><strong>Ortalamayla doldurma.</strong> İki boşluk <span class="m">26,7</span> ile doldurulur. Ortalama '
             'yine <span class="m">26,7</span> kalır (yanlılık sürer), standart sapma <span class="m">≈ 4,6</span>\'ya iner: '
             'veri olduğundan daha az değişken görünür.</li>'
             '<li><strong>Sonuç.</strong> Eksiklik MNAR olduğu için ne atmak ne ortalamayla doldurmak düzeltir; sorun '
             'veri toplama aşamasında ele alınmalıdır.</li></ol>'),
            'Eksik değerle başa çıkmanın genel kuralı şudur: önce eksikliğin nedenini sormak, sonra yöntemi seçmek ve '
            'seçimin sonucu ne kadar değiştirdiğini göstermek. Ortanca ile doldurmak, gruba göre doldurmak ya da çoklu '
            'atama (boşlukları bir modelle birkaç kez doldurup sonuçları birleştirmek) gibi yöntemler vardır; hiçbiri veride olmayan bilgiyi geri getirmez.',
            ('hata', '<p>Eksik değerleri "temizlemek" için sessizce silmek ya da ortalamayla doldurmak ve sonra '
             'standart sapmayı, güven aralığını normal veriymiş gibi hesaplamak. Doldurulan değerler gerçek '
             'gözlem değildir; örneklemin büyüklüğü olduğundan fazla, değişkenliği olduğundan az görünür.</p>'),
        ]),
        dict(baslik='Keşifsel analiz ve görselleştirme', govde=[
            'Keşifsel veri analizi, bir modele ya da teste geçmeden önce veriye özet sayılar ve grafiklerle bakmaktır. '
            'Tukey\'nin ilkesi: önce bak, sonra modelle. İlk araç <strong>beş sayı özetidir</strong>: en küçük değer, '
            'ilk çeyrek <span class="m">Q<sub>1</sub></span>, ortanca, üçüncü çeyrek <span class="m">Q<sub>3</sub></span> '
            've en büyük değer. Ortalama ve standart sapma uç değerlerden çok etkilenir; ortanca ve çeyrekler çok az etkilenir.',
            ('tanim', 'Çeyrekler açıklığı kuralı', '<p>Çeyrekler açıklığı '
             '<span class="m">ÇA = Q<sub>3</sub> − Q<sub>1</sub></span>. Kutu çiziminde '
             '<span class="m">Q<sub>1</sub> − 1,5·ÇA</span> altındaki ve <span class="m">Q<sub>3</sub> + 1,5·ÇA</span> '
             'üstündeki değerler aykırı değer adayı sayılır. Aday, hatalı olduğu kanıtlanmadan silinmez.</p>'),
            ('ornek', 'Bir aykırı değerin etkisi', '<p>Dokuz müşterinin sepet tutarı (TL, değerler temsilidir): '
             '<span class="m">12, 14, 15, 15, 16, 18, 19, 21, 95</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortanca.</strong> Sıralı dokuz değerin ortancası beşincisidir: <span class="m">16</span>.</li>'
             '<li><strong>Çeyrekler.</strong> Alt yarının (12, 14, 15, 15) ortancası '
             '<span class="m">Q<sub>1</sub> = 14,5</span>; üst yarının (18, 19, 21, 95) ortancası '
             '<span class="m">Q<sub>3</sub> = 20</span>. <span class="m">ÇA = 5,5</span>. (Yazılımlar çeyreği biraz farklı '
             'bir kuralla hesaplayabilir; sonuç az değişir.)</li>'
             '<li><strong>Sınırlar.</strong> <span class="m">14,5 − 8,25 = 6,25</span> ve '
             '<span class="m">20 + 8,25 = 28,25</span>. 95 bu aralığın çok dışında: aykırı değer adayı.</li>'
             '<li><strong>Ortalama.</strong> <span class="m">225/9 = 25</span>; 95 atılırsa '
             '<span class="m">130/8 = 16,25</span>. Ortanca ise 16\'dan 15,5\'e geçer. Tek bir değer ortalamayı 8,75 TL '
             'oynattı, ortancayı 0,5 TL.</li></ol>'
             '<p>95 TL\'lik sepet bir veri girişi hatası olabilir, ya da en değerli müşteri. Karar, sayıdan değil veriyi '
             'tanımaktan gelir.</p>'),
            'Özet sayılar yetmez; aynı sayılar çok farklı verilerden çıkabilir. Bunun klasik gösterimi 1973\'te '
            'F. Anscombe\'un yayımladığı dörtlüdür: dört küçük veri kümesinin (her biri 11 nokta) özet istatistikleri '
            'neredeyse aynıdır. Tablodaki varyans standart sapmanın karesidir; korelasyon (ilinti) katsayısı r ise −1 ile 1 '
            'arasında değişir ve iki değişkenin bir doğruya ne kadar yakın dizildiğini gösterir.',
            ('tablo', ['Küme', 'x ortalaması', 'y ortalaması', 'y varyansı', 'Korelasyon r', 'Doğru', 'Grafikte'],
             [['I', '9,0', '7,50', '4,13', '0,816', 'y = 3,0 + 0,5x', 'dağınık ama doğrusal'],
              ['II', '9,0', '7,50', '4,13', '0,816', 'y = 3,0 + 0,5x', 'kusursuz bir eğri'],
              ['III', '9,0', '7,50', '4,12', '0,816', 'y = 3,0 + 0,5x', 'doğru üstünde, bir aykırı nokta'],
              ['IV', '9,0', '7,50', '4,12', '0,817', 'y = 3,0 + 0,5x', 'x hep 8, bir nokta 19\'da']]),
            'Aynı doğru, aynı r, aynı ortalamalar; yine de yalnızca birinci kümede doğrusal model anlamlıdır. İkincide '
            'doğru yanlış biçimdir, üçüncüde bir noktayı çıkarmak doğruyu değiştirir, dördüncüde tek bir nokta eğimi '
            'belirler. Grafik bu yüzden bir süs değil, çözümlemenin parçasıdır.',
            ('h3', 'Doğru grafiği seçmek'),
            'Seçim, sorulan soruya bağlıdır. Tek bir değişkenin dağılımı için histogram ya da kutu çizimi, iki sayısal '
            'değişkenin ilişkisi için saçılım grafiği, zamanla değişim için çizgi grafiği, kategorileri kıyaslamak için '
            'çubuk grafiği kullanılır. Çubuk grafiğinin ekseni sıfırdan başlamalıdır; kesik eksen küçük bir farkı büyük '
            'gösterir.',
            ('hata', '<p>Yalnızca korelasyon katsayısına ve ortalamaya bakıp "veriyi inceledim" demek. Yukarıdaki dört '
             'küme aynı özetleri verir; özet sayıların hiçbiri ikinci kümenin eğri, dördüncünün tek noktaya bağlı '
             'olduğunu söylemez.</p>'),
        ]),
        dict(baslik='A/B testi ve çıkarım', govde=[
            'İki seçeneği karşılaştırmanın en güvenilir yolu rastgele deneydir. <strong>A/B testinde</strong> kullanıcılar '
            'rastgele iki gruba ayrılır; birine eski (A), diğerine yeni (B) ekran gösterilir ve aynı ölçüt ölçülür. '
            'Rastgele atama, gruplar arasındaki başka farkları ortalama olarak eşitlediği için gruplar arasında gerçek bir fark varsa '
            'kaynağı seçenektir; sadece "yeni ekranı görenler daha çok alıyor" gözlemi bunu söyleyemez. Geriye tek soru '
            'kalır: gözlenen fark tesadüf olabilir mi? Bunu <em>hipotez testi</em> yanıtlar. Temeldeki olasılık ve '
            'örnekleme dağılımları <a href="Bolum_32_Olasilik_ve_Istatistik.html">Olasılık ve İstatistik</a> '
            'dersinde işlenir; burada yalnızca kullanılır.',
            ('tanim', 'İki oran farkı için z testi', '<p>Her grupta <span class="m">n</span> kullanıcıdan <span class="m">x</span> tanesi '
             'ödemeyi tamamlasın; gözlenen dönüşüm oranı <span class="m">p̂ = x/n</span>. Sıfır hipotezi: iki ekranın gerçek '
             'dönüşüm oranı aynı. Birleşik oran '
             '<span class="m">p = (x<sub>A</sub> + x<sub>B</sub>)/(n<sub>A</sub> + n<sub>B</sub>)</span>; standart '
             'hata <span class="m">SH = √(p(1 − p)(1/n<sub>A</sub> + 1/n<sub>B</sub>))</span>; '
             '<span class="m">z = (p̂<sub>B</sub> − p̂<sub>A</sub>) / SH</span>. Standart hata, farkın örneklemden '
             'örnekleme ne kadar oynadığını ölçer. İki yönlü p değeri, sıfır hipotezi doğruyken bu kadar ya da daha uç '
             'bir farkın görülme olasılığıdır: standart normal dağılımda <span class="m">|z|</span>\'nin dışında kalan '
             'iki kuyruğun alanı (tablodan ya da yazılımla bulunur). p, önceden seçilen eşiğin (çoğu zaman 0,05) altındaysa fark '
             '<em>anlamlı</em> sayılır. <strong>%95 güven aralığı</strong> "fark ± 1,96·SH" biçimindedir; deney çok kez '
             'yinelense bu yolla bulunan aralıkların yaklaşık %95\'i gerçek farkı içerir.</p>'),
            ('ornek', 'Aynı fark, iki farklı örneklem', '<p>Yeni ekranın dönüşüm oranı eskisinden yüksek görünüyor '
             '(değerler temsilidir). Önce her ekran 200 kullanıcıya gösteriliyor: A\'da 20, B\'de 32 kişi ödemeyi '
             'tamamlıyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Oranlar.</strong> <span class="m">p̂<sub>A</sub> = 20/200 = 0,10</span>, '
             '<span class="m">p̂<sub>B</sub> = 32/200 = 0,16</span>; fark <span class="m">0,06</span>.</li>'
             '<li><strong>Birleşik oran.</strong> <span class="m">p = 52/400 = 0,13</span>.</li>'
             '<li><strong>Standart hata.</strong> <span class="m">SH = √(0,13·0,87·(2/200)) ≈ 0,0336</span>.</li>'
             '<li><strong>z ve p.</strong> <span class="m">z = 0,06/0,0336 ≈ 1,78</span>; iki yönlü '
             '<span class="m">p ≈ 0,074</span>. %5 düzeyinde anlamlı değil.</li>'
             '<li><strong>Güven aralığı.</strong> Fark için %95 aralık '
             '<span class="m">0,06 ± 1,96·0,0335</span> (burada her grubun kendi oranından hesaplanan standart hata '
             'kullanılır) ≈ <span class="m">(−0,006; 0,126)</span>: yani fark −0,6 ile +12,6 puan arasında olabilir, '
             'sıfır da içinde.</li></ol>'
             '<p>Aynı oranlar her grupta 1000 kullanıcıyla görülseydi (100 ve 160 dönüşüm): '
             '<span class="m">SH ≈ 0,0150</span>, <span class="m">z ≈ 3,99</span>, '
             '<span class="m">p ≈ 0,00007</span>, %95 aralık yaklaşık <span class="m">(0,031; 0,089)</span>. Etki '
             'büyüklüğü aynı, kanıt çok daha güçlü: örneklem büyüdükçe aynı fark daha az tesadüfe benzer.</p>'),
            'İlk sonuç "yeni ekran daha kötü" ya da "fark yok" demek değildir; yalnızca bu veriyle kesin konuşulamayacağını '
            'söyler. Güven aralığı, p değerinden daha çok bilgi verir: etkinin olası büyüklüğünü de gösterir. Karar '
            'vermek için bu büyüklüğü işin maliyetiyle birlikte yorumlamak gerekir; küçük ama kesin bir fark da '
            'yeni ekranın değiştirme maliyetini karşılamayabilir.',
            ('hata', '<p>Testi her gün yeniden çalıştırıp ilk kez p &lt; 0,05 çıktığında durdurmak. Bu "göz atma" '
             'yanlış pozitif oranını %5\'in çok üstüne çıkarır. Örneklem büyüklüğü ve bitiş zamanı deneyden önce '
             'belirlenir; aynı veriden çok sayıda ölçüt ve alt grup denenirse (p-hacking) bir şeyin "anlamlı" çıkması '
             'neredeyse kaçınılmazdır.</p>'),
        ]),
    ],
    ozet=[
        'Veri bilimi bir soruyla başlar ve karara biter; veri edinme, temizleme, keşif, modelleme ya da test ve anlatım '
        'adımlarından oluşur.',
        'Düzenli veride her satır bir gözlem, her sütun bir değişkendir. Eksik değerin nedeni (MCAR, MAR, MNAR) yöntemi '
        'belirler; silmek ya da ortalamayla doldurmak MNAR\'da yanlılığı gidermez.',
        'Keşifsel analiz beş sayı özetini ve grafikleri kullanır; ortanca ve çeyrekler açıklığı aykırı değerlere '
        'dayanıklıdır, ortalama değildir.',
        'Anscombe dörtlüsü: özet istatistikleri aynı olan veriler grafikte bambaşka çıkabilir; her çözümleme bir grafikle '
        'başlar.',
        'A/B testi rastgele deneydir; z testi, p değeri ve güven aralığı farkın tesadüfle açıklanıp açıklanamayacağını gösterir. Aynı fark '
        'küçük örneklemde anlamsız, büyükte anlamlı olabilir; küçük p değeri etkinin önemli olduğu anlamına gelmez.',
    ],
    sorular=[
        ('Bir şirket "müşteri memnuniyetini artırmak" istiyor. Bunu veriye sorulabilir bir soruya çevirin: ölçüt, '
         'kıyaslama ve karar ne olabilir?',
         'Örnek bir çeviri: ölçüt, hizmet sonrası 1-5 puanlı anketin ortalaması; kıyaslama, yeni çağrı merkezi '
         'senaryosu ile eskisi arasında rastgele bölünmüş müşteriler; karar, ortalama puan anlamlı ve yeterince '
         'yükseliyorsa yeni senaryonun tüm çağrılara uygulanması. Önemli olan ölçütün, kıyaslama grubunun ve kararın açıkça '
         'adlandırılmasıdır.'),
        ('Veri: <span class="m">4, 6, 7, 9, 10, 12, 40</span>. Q<sub>1</sub>, Q<sub>3</sub>, ÇA ve aykırı değer '
         'sınırlarını bulun; 40 aykırı mı? 40 çıkarılınca ortalama nasıl değişir?',
         'Ortanca 9. Alt yarı (4, 6, 7): Q<sub>1</sub> = 6; üst yarı (10, 12, 40): Q<sub>3</sub> = 12; ÇA = 6. Sınırlar '
         '<span class="m">6 − 9 = −3</span> ve <span class="m">12 + 9 = 21</span>; 40 &gt; 21, aykırı değer adayı. '
         'Ortalama <span class="m">88/7 ≈ 12,57</span>; 40 çıkarılınca <span class="m">48/6 = 8</span>.'),
        ('Dört gelir cevabı eksik olan 10 kişilik bir ankette cevaplayan altı kişinin ortalaması 30. Eksik kişilerin '
         'gelirinin 30 ile doldurulması ortalamayı ve standart sapmayı nasıl etkiler?',
         'Ortalama 30 olarak kalır, çünkü doldurulan değerler ortalamaya eşittir (10 kişide '
         '<span class="m">(6·30 + 4·30)/10 = 30</span>). Doldurulan dört değer ortalamadan sapmadığı için standart sapma '
         'küçülür; üstelik eksiklik gelire bağlıysa (MNAR) ortalamanın kendisi de yanlı olabilir.'),
        ('Eski ekranda 400 kullanıcıdan 40, yeni ekranda 400 kullanıcıdan 60 kişi satın alıyor. Fark için z '
         'istatistiğini ve p değerini hesaplayın (iki yönlü).',
         'Oranlar 0,10 ve 0,15; fark 0,05. <span class="m">p = 100/800 = 0,125</span>. '
         '<span class="m">SH = √(0,125·0,875·(2/400)) ≈ 0,02338</span>. <span class="m">z ≈ 2,14</span>; iki yönlü '
         '<span class="m">p ≈ 0,032</span>. %5 düzeyinde anlamlı.'),
        ('Aynı deneyde fark için %95 güven aralığını hesaplayın ve yorumlayın.',
         'Her grubun kendi oranıyla <span class="m">SH = √(0,10·0,90/400 + 0,15·0,85/400) ≈ 0,0233</span>. Aralık '
         '<span class="m">0,05 ± 1,96·0,0233</span> ≈ <span class="m">(0,004; 0,096)</span>. Sıfırı içermiyor, fark '
         'anlamlı; ama alt uç 0,4 puan, üst uç 9,6 puan: etki çok küçük de olabilir, bu yüzden karar değişikliğin '
         'maliyetine de bağlıdır.'),
        ('Bir analist 20 farklı ölçütte ve alt grupta test yapıyor ve bir tanesinde p = 0,04 buluyor. Bunu "yeni ekranın '
         'bu grupta etkili olduğu" diye rapor etmek neden sorunludur? Hiçbir gerçek fark yokken en az bir p &lt; 0,05 '
         'çıkma olasılığı yaklaşık kaçtır?',
         'Her testin gerçek fark yokken yanlış pozitif verme olasılığı 0,05\'tir; 20 bağımsız testte en az birinin '
         'anlamlı çıkma olasılığı <span class="m">1 − 0,95<sup>20</sup> ≈ 0,64</span>. Bu yüzden tek bir '
         'p = 0,04 yeterli kanıt sayılmaz; hipotez ve ölçüt deneyden önce belirlenmeli ya da çoklu test için düzeltme '
         'yapılmalıdır.'),
    ],
    ileri=[
        'H. Wickham, M. Çetinkaya-Rundel ve G. Grolemund, <em>R for Data Science</em> (2. baskı, 2023): düzenli veri, '
        'dönüştürme ve görselleştirmeyi baştan sona bir çalışma akışı olarak anlatır.',
        'W. McKinney, <em>Python for Data Analysis</em> (3. baskı, 2022): pandas ile veri okuma, temizleme ve '
        'gruplama işlerini kodla gösterir.',
        'J. W. Tukey, <em>Exploratory Data Analysis</em> (1977): beş sayı özeti ve kutu çiziminin kaynağı; veriye '
        'önce bakma ilkesinin klasik anlatımı.',
    ],
)
