# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 23 ders notu, Robotik ve Robot Görüsü: kinematik, geri besleme denetimi ve Kalman süzgeciyle konum kestirimi, çözümlü örnekler.',
    lead=('Bir depo robotundan raftaki kutuyu alıp tezgâha bırakmasını istediğimizi düşünelim. Kolun ucunun nereye '
          'gideceğini söylemek kolaydır, ama motorlara uç noktası değil eklem açıları verilir. Tekerlekler kayar, '
          'algılayıcılar gürültülü ölçer, robot kendi konumundan bile tam emin değildir. Robotik bu üç sorunun dersidir: '
          'hareketi geometriyle tarif etmek, hedefe geri beslemeyle ulaşmak ve konumu belirsiz ölçümlerden kestirmek. '
          'Bu not dersi tanıtır ve üç çekirdek fikri küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Çerçeveler', 'Bir noktayı döndürme ve öteleme ile robot çerçevesinden dünya çerçevesine taşımak; iki eklemli '
                       'bir kolun ileri kinematiğini hesaplamak.'),
        ('Ters kinematik', 'İki eklemli kol için eklem açılarını bulmak, iki çözümün (dirsek yukarı ve aşağı) nereden '
                           'çıktığını ve hedefin erişilemez olduğu durumu açıklamak.'),
        ('Geri besleme', 'Orantılı ve orantılı-integral denetimin birkaç adımını elle işletmek; kazanç büyüdükçe '
                         'salınımın ve kararsızlığın nasıl çıktığını göstermek.'),
        ('Konum kestirimi', 'Tek boyutlu Kalman süzgecinin tahmin ve düzeltme adımlarını hesaplamak; belirsizliğin '
                            'hangi adımda arttığını, hangisinde azaldığını söylemek.'),
        ('Dersin yeri', 'Robotiği bilgisayarlı görü, yapay zekâ, pekiştirmeli öğrenme ve gömülü yapay zekâdan ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Yazılım dünyasında bir program girdiyi alır, çıktıyı üretir ve iş biter. Robot ise çevresiyle kapalı bir döngü '
        'içinde yaşar: algılar, kestirir, planlar, denetler ve eyler; eylemi çevreyi değiştirir, değişen çevre bir sonraki '
        'ölçümü belirler. Bu döngünün her halkası kusurludur. Kamera ışık koşullarından, lidar (lazerle uzaklık ölçen algılayıcı) yansıtıcı yüzeylerden etkilenir; '
        'tekerlek kayar; motor komutu ile gerçekleşen hareket arasında gecikme vardır. Robotik dersi, kusurlu halkalardan '
        'oluşan bir sistemin yine de görevini yapabilmesinin yöntemlerini öğretir.',
        'Bu yüzden dersin sorusu "robot ne yapmalı?" kadar "robot ne olduğunu nereden bilecek?" sorusudur. Yapay zekâ '
        'dersinde bir plan soyut durumlar arasında aranır; robotikte aynı plan sürekli bir uzayda, gerçek zamanda ve '
        'ölçüm hatası altında uygulanır. Plan ne kadar iyi olursa olsun, onu tutturan şey sürekli geri beslemedir.',
        ('h3', 'Ders hangi araçları birleştirir?'),
        'Ders üç ayrı birikimi bir araya getirir. Geometri ve doğrusal cebir (<a href="Bolum_31_Dogrusal_Cebir.html">Doğrusal '
        'Cebir</a>), robotun ve nesnelerin konumunu çerçeveler ve dönüşüm matrisleriyle ifade etmeyi sağlar. Denetim '
        'kuramı, robotu istenen hareketi izlemeye zorlar. Olasılık ve istatistik '
        '(<a href="Bolum_32_Olasilik_ve_Istatistik.html">Olasılık ve İstatistik</a>) ise ölçümlerdeki ve hareketteki '
        'belirsizliği hesaba katar. Aşağıdaki üç çekirdek bölüm bu üç birikime birer örnektir: kinematik, denetim ve '
        'konum kestirimi. Yol planlama ve robot görüsü derste bunların üzerine kurulur.',
    ],
    cekirdek=[
        dict(baslik='Çerçeveler ve kinematik', govde=[
            'Bir robotta aynı nokta farklı çerçevelerde farklı sayılarla yazılır: dünya çerçevesi (oda), robot çerçevesi '
            '(robotun gövdesi) ve kamera çerçevesi. Çerçeveler arasında geçmek için iki şey gerekir: bir döndürme ve bir '
            'öteleme. Düzlemde, robot çerçevesinin dünyadaki konumu <span class="m">(t<sub>x</sub>, t<sub>y</sub>)</span> '
            've yönü <span class="m">θ</span> ise robot çerçevesindeki bir nokta '
            '<span class="m">(x, y)</span> dünyada şuraya düşer:',
            ('tanim', 'Düzlemde çerçeve dönüşümü',
             '<span class="m">x<sub>d</sub> = t<sub>x</sub> + x cos θ − y sin θ</span>, '
             '<span class="m">y<sub>d</sub> = t<sub>y</sub> + x sin θ + y cos θ</span>. Matris biçiminde döndürme '
             'matrisi <span class="m">R(θ)</span> ile çarpıp <span class="m">t</span> eklemek demektir.'),
            ('ornek', 'Robotun önündeki nesne', '<p>Robot dünyada <span class="m">(2, 1)</span> noktasında ve '
             '<span class="m">θ = 90°</span> yönünde, yani dünyanın <span class="m">y</span> ekseni boyunca bakıyor. '
             'Robotun tam 1 m önünde bir nesne görüyor: robot çerçevesinde <span class="m">(x, y) = (1, 0)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Trigonometri.</strong> <span class="m">cos 90° = 0</span>, <span class="m">sin 90° = 1</span>.</li>'
             '<li><strong>Dönüşüm.</strong> <span class="m">x<sub>d</sub> = 2 + 1·0 − 0·1 = 2</span>; '
             '<span class="m">y<sub>d</sub> = 1 + 1·1 + 0·0 = 2</span>.</li></ol>'
             '<p>Nesne dünyada <span class="m">(2, 2)</span> noktasındadır: robot yukarı baktığı için "önü" dünyada '
             '<span class="m">y</span> yönündedir.</p>'),
            'Çerçeve dönüşümü bir kolun ucunu hesaplamanın da temelidir. İki eklemli düzlemsel bir kolda birinci kol '
            'boyu <span class="m">L<sub>1</sub></span>, ikinci kol boyu <span class="m">L<sub>2</sub></span>, eklem açıları '
            '<span class="m">θ<sub>1</sub></span> ve <span class="m">θ<sub>2</sub></span>\'dir; ikinci açı birinci '
            'kola göre ölçülür. <strong>İleri kinematik</strong> açılardan uç noktayı verir:',
            ('tanim', 'İki eklemli kolun ileri kinematiği',
             '<span class="m">x = L<sub>1</sub> cos θ<sub>1</sub> + L<sub>2</sub> cos(θ<sub>1</sub> + θ<sub>2</sub>)</span>, '
             '<span class="m">y = L<sub>1</sub> sin θ<sub>1</sub> + L<sub>2</sub> sin(θ<sub>1</sub> + θ<sub>2</sub>)</span>.'),
            ('ornek', 'İleri ve ters kinematik', '<p>Her iki kol 1 m: <span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>İleri.</strong> <span class="m">θ<sub>1</sub> = 30°</span>, <span class="m">θ<sub>2</sub> = 60°</span> '
             'için <span class="m">x = cos 30° + cos 90° = 0,866 + 0 = 0,866</span>, '
             '<span class="m">y = sin 30° + sin 90° = 0,5 + 1 = 1,5</span>. Uç nokta <span class="m">(0,87; 1,5)</span>.</li>'
             '<li><strong>Ters: ikinci açı.</strong> Hedef <span class="m">(1, 1)</span> olsun. Kosinüs yasasından '
             '<span class="m">cos θ<sub>2</sub> = (x² + y² − L<sub>1</sub>² − L<sub>2</sub>²) / (2 L<sub>1</sub> L<sub>2</sub>) '
             '= (1 + 1 − 1 − 1) / 2 = 0</span>; yani <span class="m">θ<sub>2</sub> = ±90°</span>.</li>'
             '<li><strong>Ters: birinci açı.</strong> <span class="m">θ<sub>1</sub> = atan2(y, x) − atan2(L<sub>2</sub> sin θ<sub>2</sub>, '
             'L<sub>1</sub> + L<sub>2</sub> cos θ<sub>2</sub>)</span>; burada <span class="m">atan2(y, x)</span>, orijinden '
             '<span class="m">(x, y)</span> noktasına giden doğrultunun açısıdır. <span class="m">θ<sub>2</sub> = +90°</span> için '
             '<span class="m">45° − atan2(1, 1) = 0°</span>; <span class="m">θ<sub>2</sub> = −90°</span> için '
             '<span class="m">45° − atan2(−1, 1) = 45° + 45° = 90°</span>.</li>'
             '<li><strong>Sağlama.</strong> <span class="m">(0°, 90°)</span>: <span class="m">x = 1 + cos 90° = 1</span>, '
             '<span class="m">y = 0 + 1 = 1</span>. <span class="m">(90°, −90°)</span>: <span class="m">x = cos 90° + cos 0° = 1</span>, '
             '<span class="m">y = sin 90° + sin 0° = 1</span>. İkisi de hedefe varır.</li></ol>'
             '<p>Aynı uç noktaya iki farklı kol duruşu (dirsek aşağı ve dirsek yukarı) götürür. Ters kinematikte çözüm '
             'sayısı genellikle birden fazladır; hedef kolun erişim alanının dışındaysa hiç yoktur: '
             '<span class="m">cos θ<sub>2</sub></span> değeri <span class="m">[−1, 1]</span> aralığına düşmez.</p>'),
            ('hata', '<p>Ters kinematiği "açıların tek bir cevabı vardır" diye çözmek. Yukarıdaki hedefe iki duruş '
             'ulaşır ve hangisinin seçileceği engellere, eklem sınırlarına ve mevcut duruşa göre değişir. Ayrıca '
             '<span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span> kolun <span class="m">(2,5; 0)</span> noktasına '
             'ulaşması imkânsızdır: azami erişim 2 m\'dir; <span class="m">cos θ<sub>2</sub> = (6,25 − 2)/2 = 2,125 &gt; 1</span>.</p>'),
        ]),
        dict(baslik='Geri besleme denetimi', govde=[
            'Plan robota nereye gideceğini söyler, ama ölçülen konum plandan sapar. Denetimin işi bu sapmayı, yani '
            '<em>hatayı</em> sürekli ölçüp motor komutunu ona göre değiştirmektir. En çok kullanılan denetleyici PID\'dir: '
            'komut, hatanın kendisiyle (orantı), geçmiş hataların toplamıyla (integral) ve hatanın değişimiyle (türev) '
            'orantılıdır.',
            ('tanim', 'PID denetleyici (ayrık zaman)',
             '<span class="m">e<sub>k</sub> = r − x<sub>k</sub></span> hata, '
             '<span class="m">u<sub>k</sub> = K<sub>p</sub> e<sub>k</sub> + K<sub>i</sub> Σ e<sub>j</sub> + '
             'K<sub>d</sub> (e<sub>k</sub> − e<sub>k−1</sub>)</span> komuttur. <span class="m">r</span> istenen değer, '
             '<span class="m">K<sub>p</sub>, K<sub>i</sub>, K<sub>d</sub></span> üç terimin katsayılarıdır ve bunlara '
             '<em>kazanç</em> denir; <span class="m">Σ e<sub>j</sub></span> şimdiye kadarki hataların toplamıdır. '
             'Orantı hatayı hemen küçültür, integral kalıcı hatayı siler, türev ani değişimi yumuşatır.'),
            ('ornek', 'Orantılı denetimin üç davranışı', '<p>Basit bir model: her adımda konum, komut kadar değişir, '
             '<span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub></span>. İstenen konum '
             '<span class="m">r = 10</span>, başlangıç <span class="m">x<sub>0</sub> = 0</span>, yalnız orantı '
             '(<span class="m">K<sub>i</sub> = K<sub>d</sub> = 0</span>). Hata her adımda sabit bir çarpanla '
             'çarpılır: <span class="m">e<sub>k+1</sub> = (1 − K<sub>p</sub>) e<sub>k</sub></span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>K<sub>p</sub> = 0,5.</strong> Çarpan 0,5: konum <span class="m">5; 7,5; 8,75; 9,375; …</span> '
             'diye yaklaşır, aşmaz.</li>'
             '<li><strong>K<sub>p</sub> = 1,5.</strong> Çarpan −0,5: konum <span class="m">15; 7,5; 11,25; 9,375; 10,31; …</span> '
             'hedefin iki yanında salınarak oturur.</li>'
             '<li><strong>K<sub>p</sub> = 2,5.</strong> Çarpan −1,5: konum <span class="m">25; −12,5; 43,75; −40,63; …</span> '
             'salınım büyür, sistem kararsızdır.</li></ol>'
             '<p>Çarpanın mutlak değeri 1\'den küçükse hata küçülür; bu modelde kararlılık koşulu '
             '<span class="m">0 &lt; K<sub>p</sub> &lt; 2</span> olur. Kazancı artırmak hızlandırır, ama bir noktadan sonra kararlılığı bozar.</p>'),
            'Gerçek robotta bir de sürekli bir bozucu etki vardır: eğim, sürtünme ya da yük. Orantılı denetim bu durumda '
            'hedefe tam varamaz, çünkü komutu üretebilmek için hatanın sıfırdan farklı kalması gerekir. İntegral terimi '
            'bunu giderir.',
            ('ornek', 'Kalıcı hata ve integral', '<p>Aynı model, ama her adımda konuma <span class="m">−1</span> '
             'bozucu ekleniyor: <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub> − 1</span>; '
             '<span class="m">r = 10</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Yalnız orantı, K<sub>p</sub> = 0,5.</strong> Konum <span class="m">4; 6; 7; 7,5; …</span> '
             'diye gider ve <span class="m">8</span>\'de takılır: orada <span class="m">0,5·(10 − 8) = 1</span> komutu '
             'bozucuyu tam dengeler.</li>'
             '<li><strong>Orantı + integral, K<sub>p</sub> = 0,5, K<sub>i</sub> = 0,1.</strong> Adım 1: '
             '<span class="m">e = 10</span>, toplam 10, <span class="m">u = 5 + 1 = 6</span>, '
             '<span class="m">x = 6 − 1 = 5</span>. Adım 2: <span class="m">e = 5</span>, toplam 15, '
             '<span class="m">u = 2,5 + 1,5 = 4</span>, <span class="m">x = 8</span>. Adım 3: '
             '<span class="m">e = 2</span>, toplam 17, <span class="m">u = 1 + 1,7 = 2,7</span>, '
             '<span class="m">x = 9,7</span>. Adım 4: <span class="m">x = 10,58</span>.</li></ol>'
             '<p>İntegral terimi biriken hatayı komuta ekler ve kalıcı hatayı siler; bedeli kısa bir aşmadır (konum '
             '10\'u geçer). Orantı, integral ve türev kazançlarını ayarlamak (PID ayarı), hız, aşma ve kararlılık '
             'arasında bir denge kurmaktır.</p>'),
            ('hata', '<p>Kazancı sınırsız artırarak robotu "daha hızlı ve daha sağlam" yapmaya çalışmak. Örnekteki '
             '<span class="m">K<sub>p</sub> = 2,5</span> robotu hedeften uzağa fırlatır. Gerçek sistemde gecikme ve '
             'algılayıcı gürültüsü kararlılık sınırını daha da aşağı çeker; kazanç küçükten başlayarak artırılır.</p>'),
        ]),
        dict(baslik='Belirsizlik altında konum kestirimi', govde=[
            'Robot konumunu doğrudan okuyamaz; yalnızca gürültülü ölçümleri ve hareket komutlarını bilir. Olasılıksal '
            'yaklaşım konumu tek bir sayı olarak değil, bir olasılık dağılımı olarak tutar. En basit durumda dağılım '
            'Gauss\'tur ve iki sayıyla anlatılır: ortalama (en iyi tahmin) ve varyans (belirsizlik). Kalman süzgeci iki '
            'adımı sırayla tekrarlar.',
            'Robot ne kadar ilerlediğini tekerleklerinin dönüşünden hesaplar; dönüşü sayan algılayıcıya enkoder, bu hesaba '
            '<em>odometri</em> denir. İki tekerlekli bir robotta sol tekerlek <span class="m">s<sub>sol</sub></span>, sağ '
            'tekerlek <span class="m">s<sub>sağ</sub></span> yol aldıysa ve aralarındaki uzaklık <span class="m">b</span> ise '
            'ilerleme <span class="m">Δs = (s<sub>sol</sub> + s<sub>sağ</sub>)/2</span>, yön değişimi '
            '<span class="m">Δθ = (s<sub>sağ</sub> − s<sub>sol</sub>)/b</span> radyandır. Aşağıdaki '
            '<span class="m">u</span> bu ilerlemedir.',
            ('tanim', 'Tek boyutlu Kalman süzgeci',
             '<strong>Tahmin (hareket):</strong> robot <span class="m">u</span> kadar ilerlerse ortalama '
             '<span class="m">μ ← μ + u</span>, varyans <span class="m">σ² ← σ² + q</span> olur; hareket gürültüsü '
             '<span class="m">q</span> belirsizliği artırır. <strong>Düzeltme (ölçüm):</strong> ölçüm '
             '<span class="m">z</span> ve ölçüm varyansı <span class="m">r</span> (denetimdeki istenen değer değil) ise kazanç '
             '<span class="m">K = σ² / (σ² + r)</span>; ortalama <span class="m">μ ← μ + K (z − μ)</span>, varyans '
             '<span class="m">σ² ← (1 − K) σ²</span>.'),
            ('ornek', 'Bir koridorda konum', '<p>Robot koridorda tek eksende ilerliyor. Başlangıç inancı: ortalama '
             '<span class="m">μ = 10</span> m, varyans <span class="m">σ² = 4</span>. Bir lidar konumu '
             '<span class="m">z = 12</span> m ölçüyor, ölçüm varyansı <span class="m">r = 1</span>. Sonra robot '
             '<span class="m">u = 2</span> m ilerliyor (hareket varyansı <span class="m">q = 1</span>) ve ikinci '
             'ölçüm <span class="m">z = 14</span> geliyor, yine <span class="m">r = 1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>İlk düzeltme.</strong> <span class="m">K = 4 / (4 + 1) = 0,8</span>; '
             '<span class="m">μ = 10 + 0,8 · (12 − 10) = 11,6</span>; <span class="m">σ² = 0,2 · 4 = 0,8</span>.</li>'
             '<li><strong>Tahmin.</strong> <span class="m">μ = 11,6 + 2 = 13,6</span>; '
             '<span class="m">σ² = 0,8 + 1 = 1,8</span>. Belirsizlik arttı.</li>'
             '<li><strong>İkinci düzeltme.</strong> <span class="m">K = 1,8 / 2,8 ≈ 0,643</span>; '
             '<span class="m">μ = 13,6 + 0,643 · (14 − 13,6) ≈ 13,86</span>; <span class="m">σ² = (1 − 0,643) · 1,8 ≈ 0,64</span>.</li></ol>'
             '<p>Her düzeltme belirsizliği küçültür (4 → 0,8 ve 1,8 → 0,64), her hareket büyütür (0,8 → 1,8). Kazanç, ölçüme '
             'ne kadar güvenileceğini belirler: ilk adımda tahmin belirsiz olduğu için ölçüme ağırlık '
             '<span class="m">0,8</span> verildi. Sonuç, ölçüm ile tahmin arasında, daha güvenilir olana yakın bir '
             'ortalamadır.</p>'),
            'Model doğrusal, gürültü Gauss ise ortalama kare hatası en küçük olan kestirimi Kalman süzgeci verir. Robot birden çok olası yerde olabilirse '
            '(simetrik bir koridor gibi) tek tepeli Gauss yetmez; <strong>parçacık süzgeci</strong> konumu çok sayıda '
            'ağırlıklı örnekle temsil eder. Ölçümle uyuşan parçacıkların ağırlığı artar, uyuşmayanlar elenir. Robot '
            'bilinmeyen bir yerde haritayı çıkarırken konumunu da kestirmek zorundaysa bu probleme '
            '<strong>SLAM</strong> (eşzamanlı konumlama ve haritalama) denir; ders bu fikirleri haritalamaya genişletir.',
            ('hata', '<p>Ölçüme güvenip tahmini bırakmak, ya da tersini yapmak. Yalnız ölçüm alınırsa gürültü olduğu '
             'gibi geçer; yalnız hareket modeli kullanılırsa belirsizlik (<span class="m">σ² + q</span>) adım adım '
             'büyür ve robot kaybolur. Kalman süzgecinin değeri ikisini varyanslarıyla ağırlıklandırmasındadır.</p>'),
        ]),
    ],
    ozet=[
        'Robot, algıla-kestir-planla-denetle-eyle döngüsünde çalışır; döngünün her halkası gürültülü ve gecikmelidir.',
        'Çerçeve dönüşümü bir noktayı robot çerçevesinden dünya çerçevesine taşır; ileri kinematik eklem açılarından uç '
        'noktayı verir, ters kinematik ise çoğu zaman birden çok (ya da hiç) çözüm verir.',
        'Geri besleme denetimi hatayı sürekli ölçüp komutu düzeltir; kazancı büyütmek hızlandırır ama bir sınırdan sonra '
        'salınım ve kararsızlık doğurur.',
        'Orantılı denetim sürekli bozucuda kalıcı hata bırakır; integral terimi bunu siler ve kısa bir aşma getirir.',
        'Kalman süzgeci konumu ortalama ve varyansla tutar: hareket belirsizliği artırır, ölçüm azaltır; parçacık '
        'süzgeci ve SLAM aynı fikri çok tepeli ve haritalı durumlara taşır.',
    ],
    sorular=[
        ('Robot çerçevesi dünyada <span class="m">(3, 2)</span> noktasında ve <span class="m">θ = 0°</span> yönünde. '
         'Robot çerçevesindeki <span class="m">(2, 1)</span> noktası dünyada nerededir?',
         '<span class="m">cos 0° = 1</span>, <span class="m">sin 0° = 0</span>: <span class="m">x<sub>d</sub> = 3 + 2 = 5</span>, '
         '<span class="m">y<sub>d</sub> = 2 + 1 = 3</span>. Yön değişmediği için yalnız öteleme uygulanır: '
         '<span class="m">(5, 3)</span>.'),
        ('<span class="m">L<sub>1</sub> = L<sub>2</sub> = 1</span> olan kolda <span class="m">θ<sub>1</sub> = 90°</span>, '
         '<span class="m">θ<sub>2</sub> = −90°</span>. Uç nokta nerededir? Hedef <span class="m">(2,5; 0)</span> '
         'erişilebilir mi?',
         '<span class="m">x = cos 90° + cos 0° = 1</span>, <span class="m">y = sin 90° + sin 0° = 1</span>: uç nokta '
         '<span class="m">(1, 1)</span>. <span class="m">(2,5; 0)</span> için <span class="m">cos θ<sub>2</sub> = '
         '(6,25 − 2)/2 = 2,125 &gt; 1</span>; çözüm yok, nokta azami erişim olan 2 m\'nin dışında.'),
        ('Yalnız orantılı denetim, <span class="m">x<sub>k+1</sub> = x<sub>k</sub> + u<sub>k</sub></span>, '
         '<span class="m">r = 10</span>, <span class="m">x<sub>0</sub> = 0</span>, <span class="m">K<sub>p</sub> = 1,2</span>. '
         'İlk iki adımdan sonra konum kaçtır? Denetim kararlı mıdır?',
         'Adım 1: <span class="m">e = 10</span>, <span class="m">u = 12</span>, <span class="m">x = 12</span>. Adım 2: '
         '<span class="m">e = −2</span>, <span class="m">u = −2,4</span>, <span class="m">x = 9,6</span>. Hata çarpanı '
         '<span class="m">1 − 1,2 = −0,2</span>, mutlak değeri 1\'den küçük: salınarak hedefe yaklaşır, kararlıdır.'),
        ('Bir robot tekerlek enkoderlerinden sol tekerleğin 0,9 m, sağ tekerleğin 1,1 m gittiğini okuyor; tekerlekler '
         'arası uzaklık 0,4 m. Yön değişimi ve ortalama ilerleme nedir? Robot <span class="m">(0, 0)</span>\'da '
         '<span class="m">θ = 0</span> idiyse yaklaşık yeni konum?',
         '<span class="m">Δθ = (1,1 − 0,9)/0,4 = 0,5</span> rad; <span class="m">Δs = (0,9 + 1,1)/2 = 1,0</span> m. '
         'Ortalama yönle (<span class="m">θ + Δθ/2 = 0,25</span> rad): <span class="m">x ≈ 1,0 · cos 0,25 ≈ 0,97</span>, '
         '<span class="m">y ≈ 1,0 · sin 0,25 ≈ 0,25</span>; yeni yön 0,5 rad.'),
        ('Önceki inanç: ortalama 0, varyans 9. Ölçüm 4, ölçüm varyansı 3. Kalman düzeltmesi sonrası ortalama ve '
         'varyans kaçtır? Sonuç neden ölçüme daha yakındır?',
         '<span class="m">K = 9/(9 + 3) = 0,75</span>; <span class="m">μ = 0 + 0,75 · 4 = 3</span>; '
         '<span class="m">σ² = 0,25 · 9 = 2,25</span>. Ölçümün varyansı (3) öncekinden (9) küçük, yani ölçüm daha '
         'güvenilir; kazanç 0,5\'ten büyük olup ortalamayı ölçüme doğru çeker. Varyans da ikisinden küçüktür.'),
        ('Bir ekip robotun yalnız hareket modeliyle (ölçümsüz) konum izlemesini öneriyor: her adımda '
         '<span class="m">q = 0,5</span> varyans ekleniyor. 20 adım sonra konum varyansı ne olur? Bu neden sorun?',
         'Başlangıç varyansı 0 ise <span class="m">σ² = 20 · 0,5 = 10</span>. Belirsizlik adım sayısıyla doğrusal artar '
         've ölçümsüz hiçbir şey onu geri çekmez; sapma (odometri kayması) birikir. Bu yüzden hareket modeli, '
         'lidar, kamera gibi ölçümlerle düzeltilir.'),
    ],
    ileri=[
        'K. M. Lynch ve F. C. Park, <em>Modern Robotics</em> (2017): çerçeveler, ileri ve ters kinematik ve denetimi '
        'tutarlı bir dille anlatan modern ders kitabı.',
        'S. Thrun, W. Burgard ve D. Fox, <em>Probabilistic Robotics</em> (2005): Kalman süzgeci, parçacık süzgeci ve '
        'SLAM için temel kaynak.',
        'R. Siegwart, I. Nourbakhsh ve D. Scaramuzza, <em>Introduction to Autonomous Mobile Robots</em> (2. baskı, 2011): '
        'gezgin robot kinematiği, algılama ve konum kestirimi.',
    ],
)
