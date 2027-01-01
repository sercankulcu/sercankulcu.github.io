# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 14 ders notu, Çok Etmenli Sistemler: Nash dengesi, ihale ve açık artırma, ortaya çıkan davranış, çözümlü örnekler.',
    lead=('Dar bir yolda iki sürücü karşılaşır. İkisi de geçmek ister, ikisi de ötekinin ne yapacağını bilmez; ikisi birden '
          'ilerlerse çarpışırlar, ikisi birden beklerse zaman kaybederler. Bir sürücünün en iyi hamlesi, ötekinin hamlesine '
          'bağlıdır. Çok etmenli sistemler dersi bu durumun dersidir: birden çok özerk karar vericinin aynı çevreyi '
          'paylaştığı yerde ne olduğunu, bu karar vericilerin nasıl anlaşabileceğini ve basit kurallardan nasıl toplu bir '
          'düzen doğduğunu inceler. Bu not dersi tanıtır ve üç çekirdek fikri elle hesaplanabilen küçük örneklerle gösterir.'),
    ciktilar=[
        ('Etmen ve çevre', 'Bir sistemi özerk etmenler, hedefleri ve etkileşimleri olarak tanımlamak; tek etmenli ve çok '
                           'etmenli problemi ayırt etmek.'),
        ('Nash dengesi', 'İki kişilik bir kazanç matrisinde en iyi yanıtları işaretleyerek Nash dengesini bulmak ve '
                         'mahkûmun ikilemini yorumlamak.'),
        ('İhale ve açık artırma', 'Sözleşme Ağı\'yla görev dağıtımını elle yürütmek; ikinci fiyatlı açık artırmada gerçek '
                                  'değeri söylemenin neden en iyi olduğunu göstermek.'),
        ('Ortaya çıkan davranış', 'Basit yerel kurallı bir etmen tabanlı simülasyonu adım adım izlemek ve küçük tercihlerin '
                                  'büyük toplu sonuç doğurabileceğini açıklamak.'),
        ('Dersin yeri', 'Çok etmenli sistemleri yapay zekâ, pekiştirmeli öğrenme, robotik ve evrimsel hesaplamadan '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Tek etmenli bir problemde dünya karar vericiye göre sabit kabul edilir: etmen eylemini seçer, çevre tepki verir. '
        'Çok etmenli bir problemde çevrenin bir parçası da kendi hedefleri olan başka karar vericilerdir. Bu yüzden bir '
        'etmenin eyleminin değeri tek başına tanımlanamaz; öteki etmenlerin ne seçeceğine bağlıdır. Yüz depo robotunun '
        'çalıştığı bir koridorda her robot, ötekilerin çevresinin bir parçasıdır.',
        'Ders bu durumdan üç soru çıkarır. Etmenlerin çıkarları çatışırken makul bir sonuç nedir? (oyun kuramı, Nash '
        'dengesi.) Merkezî bir yönetici olmadan işler nasıl bölüştürülür? (iletişim protokolleri, ihale, açık artırma.) '
        'Her etmen yalnızca yerel kuralı izlerken toplu davranış neye benzer? (etmen tabanlı simülasyon, ortaya çıkan '
        'davranış.) Aşağıdaki üç çekirdek bölüm sırayla bu üç soruyu işler.',
        ('h3', 'Özerklik ne demektir?'),
        'Bir yazılım parçasına etmen diyebilmek için üç özellik aranır: çevreyi algılayıp ona tepki vermesi, hedefe yönelik '
        'kendi başına eylem başlatabilmesi ve öteki etmenlerle etkileşebilmesi. Aynı bilgisayarda çalışan iki iş parçacığı '
        'bu anlamda etmen değildir: ikisi de tek bir programcının tek hedefine hizmet eder. Etmenlerin hedefleri çatışabilir '
        've hiçbirinin ötekilerin iç durumunu görme hakkı yoktur; bildiklerini mesajla öğrenirler.',
    ],
    cekirdek=[
        dict(baslik='Oyun kuramı ve Nash dengesi', govde=[
            'Etmenlerin ödülü ötekilerin seçimine de bağlıysa durum bir <em>oyun</em> olarak yazılır. İki etmen için '
            'her etmenin seçebileceği eylemler (<em>stratejiler</em>) ve her eylem çiftinin getirdiği ödüller bir '
            '<strong>kazanç matrisinde</strong> toplanır. Bir etmenin <em>en iyi yanıtı</em>, ötekinin seçimi sabitken '
            'kendi ödülünü en büyük yapan stratejidir.',
            ('tanim', 'Nash dengesi', '<p>Her etmenin stratejisi, ötekilerin stratejilerine karşı en iyi yanıt ise bu '
             'strateji bileşimi bir Nash dengesidir. Başka bir deyişle hiçbir etmen, ötekiler değişmezken tek başına '
             'strateji değiştirerek kazanç sağlayamaz.</p>'),
            ('ornek', 'Mahkûmun ikilemi', '<p>İki etmen ya işbirliği yapar (İ) ya da karşısındakini aldatır (A). Hücrelerde '
             'yazan sayılar (birinci etmenin ödülü, ikincinin ödülü) çiftidir; büyük sayı iyidir (değerler temsilidir).</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><td></td><th>2. etmen İ</th><th>2. etmen A</th>'
             '</tr></thead><tbody><tr><td><strong>1. etmen İ</strong></td><td>(3, 3)</td><td>(0, 5)</td></tr>'
             '<tr><td><strong>1. etmen A</strong></td><td>(5, 0)</td><td>(1, 1)</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>1. etmenin en iyi yanıtı.</strong> 2. etmen İ seçerse 1. etmen İ ile 3, A ile 5 alır: A daha '
             'iyi. 2. etmen A seçerse İ ile 0, A ile 1 alır: yine A daha iyi. Ötekinin seçimi ne olursa olsun A baskındır.</li>'
             '<li><strong>2. etmenin en iyi yanıtı.</strong> Tablo simetriktir, aynı sonuç: A her durumda daha iyi.</li>'
             '<li><strong>Denge.</strong> Tek Nash dengesi (A, A): ödüller (1, 1). Oradan tek başına İ\'ye dönen etmen 1 '
             'yerine 0 alır.</li>'
             '<li><strong>Yorum.</strong> (İ, İ) ödülü (3, 3) iki etmen için de daha iyidir, ama denge değildir: orada '
             'her etmen tek başına A\'ya geçerek 3 yerine 5 alır.</li></ol>'
             '<p>Bireysel olarak akılcı seçimler herkes için kötü bir sonuca varır.</p>'),
            'Mahkûmun ikilemi, çok etmenli sistemlerde neden <em>kural tasarımı</em> gerektiğini gösterir: etmenlere '
            'bırakılan ödül yapısı iyi bir toplu sonuç doğurmuyorsa sonucu iyileştirmenin yolu ödülleri (ceza, '
            'tekrar eden etkileşim, anlaşma) değiştirmektir.',
            ('h3', 'Karma stratejiler'),
            'Her etmenin tek bir eylemi kesin olarak seçtiği dengeye <em>saf</em> denge denir. Bazı oyunların saf dengesi '
            'yoktur, bazılarının birden çok saf dengesi vardır. Böyle durumlarda etmenler eylemlerini olasılıkla '
            'seçebilir. Dar yoldaki sürücüleri düşünelim: iki sürücü de G (geç) ya da B (bekle) seçer. Kazançlar (1. sürücü, '
            '2. sürücü): (G, G) için (−10, −10) çarpışma; (G, B) için (2, 0); (B, G) için (0, 2); (B, B) için (−1, −1) '
            'zaman kaybı. (G, B) ve (B, G) iki saf dengedir, ama simetrik sürücüler bunlardan hangisini seçeceklerini '
            'bilemez. 2. sürücü <span class="m">q</span> olasılıkla G seçerse 1. sürücü şunu bekler: G için '
            '<span class="m">−10q + 2(1 − q) = 2 − 12q</span>, B için <span class="m">0·q − 1·(1 − q) = −1 + q</span>. '
            'Bu iki değer eşitse 1. sürücü için iki eylem de aynı derecede iyidir: <span class="m">2 − 12q = −1 + q</span>, yani '
            '<span class="m">q = 3/13 ≈ 0,23</span>. Simetri nedeniyle iki sürücü de 3/13 olasılıkla geçerse karma '
            'denge olur. Beklenen ödül <span class="m">−1 + 3/13 = −10/13 ≈ −0,77</span>; çarpışma olasılığı '
            '<span class="m">(3/13)<sup>2</sup> = 9/169 ≈ 0,05</span>.',
            ('hata', '<p>Nash dengesinin toplum için en iyi sonuç olduğunu sanmak. Denge yalnızca "kimse tek başına '
             'sapmak istemez" demektir. Mahkûmun ikileminde denge (1, 1) iken en iyi ortak sonuç (3, 3)\'tür; denge ile '
             'toplam ödülü en çok yapan sonuç çoğu zaman farklıdır.</p>'),
        ]),
        dict(baslik='İhale ve açık artırma ile eşgüdüm', govde=[
            'Merkezî bir planlayıcı olmadan işleri etmenlere nasıl dağıtırız? Cevaplardan biri, işi mesajla ilan edip '
            'teklif toplamaktır. <strong>Sözleşme Ağı (Contract Net)</strong> protokolünde işi olan etmen "yönetici" rolünü '
            'alır ve üç adım izler: (1) işi ilan eder; (2) ilgilenen etmenler maliyetlerini teklif olarak yollar; (3) en '
            'düşük teklifi verene işi verir. Teklifin ne olduğu uygulamaya bağlıdır; depo robotunda genellikle ek yol '
            'uzunluğudur.',
            ('ornek', 'İki iş, iki robot', '<p>Düz bir koridorda R1 konum 0\'da, R2 konum 10\'dadır. İşler sırayla gelir: '
             'A işi konum 4\'te, B işi konum 8\'dedir. Teklif, robotun şu anki son konumundan işe olan uzaklıktır '
             '(bu örnekte teklifler eşit çıkmıyor).</p>'
             '<ol class="nt-steps">'
             '<li><strong>A ilanı.</strong> R1\'in teklifi <span class="m">|0 − 4| = 4</span>, R2\'nin '
             '<span class="m">|10 − 4| = 6</span>. En düşük teklif R1\'in: A işi R1\'e verilir, R1\'in planlanan son '
             'konumu 4 olur.</li>'
             '<li><strong>B ilanı.</strong> R1 artık 4\'te sayılır: teklifi <span class="m">|4 − 8| = 4</span>. R2 hâlâ '
             '10\'dadır: <span class="m">|10 − 8| = 2</span>. B işi R2\'ye gider.</li>'
             '<li><strong>Toplam.</strong> Yol uzunluğu <span class="m">4 + 2 = 6</span>.</li>'
             '<li><strong>Karşılaştırma.</strong> Dört atamayı sayalım: R1 ikisini yaparsa 0→4→8 ile 8; R2 ikisini yaparsa '
             '10→8→4 ile <span class="m">2 + 4 = 6</span>; R1 A, R2 B ile 4 + 2 = 6; R1 B, R2 A ile 8 + 6 = 14. En iyi toplam '
             '6\'dır ve ihale buna ulaşmıştır. Daha büyük '
             'problemlerde bu sıralı ihale en iyi çözümü garanti etmez, ama merkezî bilgi gerektirmeden çalışır.</li></ol>'),
            'Çıkarları çatışan etmenler gerçek değerlerini saklamaya çalışabilir. <strong>Açık artırmalar</strong> bu '
            'durumda kuralı öyle tasarlamayı amaçlar ki etmenin kendi çıkarı için doğru bilgiyi vermesi en iyi sonuç '
            'olsun. Bu fikre <em>mekanizma tasarımı</em> denir.',
            ('h3', 'İkinci fiyatlı kapalı açık artırma'),
            'Herkes kapalı bir teklif verir; en yüksek teklifi veren kazanır, ama <strong>ikinci en yüksek teklifi</strong> '
            'öder. Nesneye verdiğiniz gerçek değer <span class="m">v</span>, ödediğiniz fiyat <span class="m">p</span> '
            'ise kazanırsanız yarar <span class="m">v − p</span>, kaybederseniz 0\'dır.',
            ('ornek', 'Üç alıcı', '<p>Alıcıların nesneye verdiği değer 10, 7 ve 4\'tür. Hepsi gerçek değerini teklif '
             'ederse:</p>'
             '<ol class="nt-steps">'
             '<li><strong>Sonuç.</strong> 10 değerli alıcı kazanır, ikinci en yüksek teklif olan 7\'yi öder. Yararı '
             '<span class="m">10 − 7 = 3</span>.</li>'
             '<li><strong>Daha az teklif vermek.</strong> 10 değerli alıcı 6 teklif ederse 7\'ye yenilir, yararı 0 olur: '
             'kaybetti.</li>'
             '<li><strong>Daha çok teklif vermek.</strong> 12 teklif ederse yine 7 öder, yararı yine 3: kazancı yok.</li>'
             '<li><strong>Başkasının sapması.</strong> 7 değerli alıcı 11 teklif ederse kazanır ama 10 öder: '
             '<span class="m">7 − 10 = −3</span>. Sapmak zarar getirir.</li></ol>'
             '<p>Genel gerekçe: kazanma ve ödeme eşiği, öteki en yüksek tekliftir (m). Değeriniz m\'den büyükse dürüst '
             'teklif kazandırır; sahte yüksek teklif aynı fiyatı ödetir. Değeriniz m\'den küçükse dürüst teklif '
             'kaybeder; kazandıran teklif, değerinizden pahalıya mal olur. Bu yüzden gerçek değeri söylemek baskın '
             'stratejidir.</p>'),
            ('hata', '<p>Aynı sonucun birinci fiyatlı açık artırmada da geçerli olduğunu sanmak. Orada kazanan kendi '
             'teklifini öder. Değeri 10 olan alıcı, en yüksek rakip teklifin 7 olduğunu bilse dürüst teklifle yararı '
             '<span class="m">10 − 10 = 0</span> olur; 8 teklif etse yararı 2 olur. Yani birinci fiyatlıda etmenler '
             'teklifi gerçek değerin altına çeker.</p>'),
        ]),
        dict(baslik='Ortaya çıkan davranış ve etmen tabanlı simülasyon', govde=[
            'Bazı sistemlerde toplu davranışı hesapla çıkarmak zordur, ama etmenlerin kurallarını yazıp çalıştırarak '
            'gözlemek kolaydır. Buna <strong>etmen tabanlı simülasyon</strong> denir. Beklenmedik toplu örüntülere '
            '<em>ortaya çıkan davranış</em> denir: kuralların hiçbirinde yazmayan, ama etkileşimden doğan bir düzen.',
            ('tanim', 'Schelling ayrışma modeli', '<p>Etmenler iki türdendir (X ve O) ve bir hat üzerinde dizilidir; '
             'bazı hücreler boştur. Bir etmen, <em>dolu</em> komşularının (soldaki ve sağdaki hücre) en az yarısı kendi '
             'türündense mutludur; komşusu yoksa da mutludur. Mutsuz etmen, taşındığında mutlu olacağı ilk boş hücreye '
             'geçer.</p>'),
            ('ornek', 'Üç hamlede bloklar', '<p>Hat 10 hücrelidir; hücreler 0\'dan sayılır, "." boş hücredir: '
             '<span class="m">OOXOX.XOX.</span>. Her adımda soldan ilk mutsuz etmen taşınır.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Başlangıç.</strong> 0. ve 1. hücredeki O\'lar mutludur (örneğin 1. hücrenin komşuları O ve X: '
             '1/2). Öteki altı etmenin hiçbir dolu komşusu kendi türünden değildir, hepsi mutsuzdur. Aynı türden komşu oranı '
             '<span class="m">2/12 ≈ 0,17</span>.</li>'
             '<li><strong>1. hamle.</strong> 2. hücredeki X, mutlu olacağı ilk boş hücre olan 5\'e gider: '
             '<span class="m">OO.OXXXOX.</span>.</li>'
             '<li><strong>2. hamle.</strong> 3. hücredeki O\'nun tek dolu komşusu X\'tir; 2. hücreye geçer: '
             '<span class="m">OOO.XXXOX.</span>.</li>'
             '<li><strong>3. hamle.</strong> 7. hücredeki O\'nun iki komşusu da X\'tir; 3. hücreye geçer: '
             '<span class="m">OOOOXXX.X.</span>. Bundan sonra herkes mutludur (8. hücrenin dolu komşusu yoktur).</li>'
             '<li><strong>Sonuç.</strong> Aynı türden komşu oranı <span class="m">10/12 ≈ 0,83</span>: hat iki bloğa '
             'ayrıştı.</li></ol>'
             '<p>Tek bir etmen "yarı yarıya" yeterli bulduğu hâlde, toplu sonuç neredeyse tam ayrışmıştır. Kurallarda '
             'ayrışma isteği yoktur.</p>'),
            'Schelling\'in bulgusu, ortaya çıkan davranışın temel dersidir: toplu örüntüyü bireysel niyetten okumak '
            'yanıltıcıdır. Aynı yaklaşım kuşların sürü hareketini (boids), trafik sıkışmasını ve salgın yayılmasını '
            'simüle etmek için kullanılır. Simülasyon sonuçları ise kuralların ve başlangıç durumunun varsayımlarına '
            'bağlıdır; bu yüzden sonucu görmek için birçok rastgele başlangıçla çalıştırmak gerekir.',
            ('hata', '<p>Toplu bir örüntü gördüğümüzde her etmenin o örüntüyü istediğini düşünmek. Yukarıdaki hatta hiçbir '
             'etmen ayrışma istemedi; yalnızca "komşularımın en az yarısı benim türümden olsun" dedi. Ayrışma, '
             'merkezden verilmiş bir emir olmadan, yerel kuralların toplamından doğdu. Simülasyon, hangi kuralın hangi sonucu doğurabildiğini göstermek içindir, gerçek bir kenti '
             'tahmin etmek için değil.</p>'),
        ]),
    ],
    ozet=[
        'Çok etmenli sistemlerde bir etmenin eyleminin değeri ötekilerin seçimine bağlıdır; bu yüzden ders oyun kuramı, '
        'iletişim ve eşgüdüm konularını birlikte işler.',
        'Nash dengesinde hiçbir etmen tek başına strateji değiştirerek kazanmaz; mahkûmun ikileminde denge (1, 1) '
        'olduğu hâlde en iyi ortak sonuç (3, 3)\'tür.',
        'Sözleşme Ağı işi ilan, teklif ve atama adımlarıyla merkezsiz dağıtır; sıralı ihale en iyi çözümü garanti etmez.',
        'İkinci fiyatlı kapalı açık artırmada gerçek değeri teklif etmek baskın stratejidir; birinci fiyatlıda öyle '
        'değildir.',
        'Basit yerel kurallar beklenmedik toplu örüntüler doğurabilir (Schelling modeli); simülasyon bunu göstermek içindir, '
        'gerçek sistemi birebir tahmin etmek için değil.',
    ],
    sorular=[
        ('Geyik avı oyununda kazançlar (1. etmen, 2. etmen): (G, G) için (4, 4), (G, T) için (0, 3), (T, G) için (3, 0), '
         '(T, T) için (3, 3). Burada G geyik, T tavşan avıdır. Saf Nash dengelerini bulun.',
         'Her hücrede tek taraflı sapmaya bakılır. (G, G): sapınca 4 yerine 3 alınır, denge. (T, T): sapınca 3 yerine 0 '
         'alınır, denge. (G, T): 1. etmen G ile 0 alıyor, T\'ye geçse 3 alır, denge değil. (T, G) de aynı nedenle '
         'değil. İki saf denge vardır: (G, G) ikisi için daha iyidir, (T, T) ise riski yoktur. Hangisinin '
         'seçileceği iletişim ve güvenle ilgilidir.'),
        ('Değerleri 12, 9 ve 5 olan üç alıcı ikinci fiyatlı kapalı açık artırmaya gerçek değerini teklif ediyor. Kim '
         'kazanır, ne öder, yararı nedir? 9 değerli alıcı 13 teklif etseydi ne olurdu?',
         '12 değerli alıcı kazanır, 9 öder; yararı <span class="m">12 − 9 = 3</span>. 9 değerli alıcı 13 teklif '
         'etseydi kazanırdı ama 12 öderdi: yararı <span class="m">9 − 12 = −3</span>. Sapmak zarar getirirdi.'),
        ('R1 konum 2\'de, R2 konum 9\'dadır. Önce konum 5\'te bir iş ilan ediliyor; ardından konum 8\'de ikinci bir iş. '
         'Teklif, robotun planlanan son konumundan uzaklıktır. İşleri kim alır, toplam yol ne olur?',
         'İlk iş: R1 <span class="m">|2 − 5| = 3</span>, R2 <span class="m">|9 − 5| = 4</span>; R1 alır ve artık '
         '5\'te sayılır. İkinci iş: R1 <span class="m">|5 − 8| = 3</span>, R2 <span class="m">|9 − 8| = 1</span>; R2 '
         'alır. Toplam yol <span class="m">3 + 1 = 4</span>.'),
        ('Dar yol oyununda (G, G) için (−10, −10), (G, B) için (2, 0), (B, G) için (0, 2), (B, B) için (−1, −1) '
         'kazançları veriliyor. (G, G) kazançlarını (−6, −6) olarak değiştirirsek karma dengedeki geçme '
         'olasılığı q ne olur?',
         '1. sürücü için G: <span class="m">−6q + 2(1 − q) = 2 − 8q</span>; B: <span class="m">−1 + q</span>. '
         'Eşitleyelim: <span class="m">2 − 8q = −1 + q</span>, <span class="m">3 = 9q</span>, '
         '<span class="m">q = 1/3</span>. Çarpışma daha ucuz olduğu için daha çok geçiliyor (3/13 yerine 1/3).'),
        ('<span class="m">XOOX.XO</span> hattında ("." boş, komşular soldaki ve sağdaki dolu hücre) kaç etmen mutsuzdur? '
         'Aynı türden komşu oranını hesaplayın.',
         'Hücreler 0\'dan sayılır. 0 X: komşusu O, mutsuz. 1 O: komşular X ve O, 1/2, mutlu. 2 O: komşular O ve X, '
         'mutlu. 3 X: dolu komşusu O, mutsuz. 5 X: dolu komşusu O, mutsuz. 6 O: komşusu X, mutsuz. Dört etmen '
         'mutsuzdur. Aynı türden komşu sayısı 2, toplam komşuluk 8; oran <span class="m">2/8 = 0,25</span>.'),
        ('Pekiştirmeli öğrenmede tek etmen için çevrenin tepkisi sabit bir olasılık dağılımıdır. Çok etmenli '
         'pekiştirmeli öğrenmede bu neden bozulur?',
         'Öteki etmenler de öğrenip stratejilerini değiştirdiği için bir etmenin gördüğü çevre durağan kalmaz: aynı '
         'eylem farklı zamanlarda farklı sonuç verir. Bu yüzden tek etmen için geçerli yakınsama güvenceleri doğrudan '
         'taşınmaz ve oyun kuramı kavramları (Nash dengesi gibi) devreye girer.'),
    ],
    ileri=[
        'M. Wooldridge, <em>An Introduction to MultiAgent Systems</em> (2. baskı, 2009): etmen mimarilerini, iletişimi, '
        'eşgüdümü ve oyun kuramı temellerini ders kitabı düzeyinde birlikte anlatır.',
        'Y. Shoham ve K. Leyton-Brown, <em>Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations</em> '
        '(2009): oyun kuramını, mekanizma tasarımını ve toplumsal seçimi algoritmik açıdan işler.',
        'T. C. Schelling, <em>Micromotives and Macrobehavior</em> (1978): bu notta kullanılan, 1971 tarihli ayrışma '
        'modelini yazarının kendisi anlatır.',
    ],
)
