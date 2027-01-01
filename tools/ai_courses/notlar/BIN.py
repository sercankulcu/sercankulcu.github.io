# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 39 ders notu, Biyoenformatik: Needleman-Wunsch dizi hizalama, k-mer ve de Bruijn çizgesiyle genom birleştirme, çoklu test düzeltmesi, çözümlü örnekler.',
    lead=('Bir hastadan alınan bakteri dizilendiğinde elimize milyonlarca kısa DNA parçası geçer; hiçbirinin nereye ait '
          'olduğu, hangi genin parçası olduğu yazılı değildir. Bu parçaları bir genom olarak birleştirmek, genleri '
          'veritabanındaki bilinen dizilerle karşılaştırmak ve binlerce gen arasından gerçekten değişenleri ayırmak '
          'gerekir. Biyoenformatik bu işleri algoritma ve istatistikle yapma dersidir. Bu not dersi tanıtır ve üç '
          'çekirdek fikrini, yani dizi hizalamayı, genom birleştirmeyi ve çoklu testi, elle hesaplanabilen küçük '
          'örneklerle gösterir.'),
    ciktilar=[
        ('Biyolojik veri', 'DNA, RNA ve proteini harf dizisi olarak modellemek; k-mer sayısını hesaplamak.'),
        ('Dizi hizalama', 'İki kısa diziyi Needleman-Wunsch ile hizalamak; puan tablosunu doldurup geriye izlemek.'),
        ('Genom birleştirme', 'Kısa okumalardan k-mer\'leri çıkarıp de Bruijn çizgesini kurmak ve tekrarların neden '
                              'belirsizlik yarattığını açıklamak.'),
        ('Çoklu test', 'Bonferroni ve Benjamini-Hochberg düzeltmelerini küçük bir p değeri listesine uygulamak.'),
        ('Dersin yeri', 'Biyoenformatiği makine öğrenmesi, veri madenciliği, olasılıksal modeller ve tıbbi görüntü '
                        'işlemeden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Bir canlının genomu, dört harfli (A, C, G, T) çok uzun bir dizidir: insanda yaklaşık üç milyar harf. Proteinler '
        'ise yirmi harfli (amino asit) dizilerdir. Biyoenformatik bu dizileri bir metin gibi ele alır, ama sıradan '
        'metinden iki farkı vardır. Birincisi, dizilerin benzerliği anlamlıdır: iki dizi benzerse çoğunlukla ortak bir '
        'atadan gelirler ve benzer iş görürler. İkincisi, veri hem çok büyük hem gürültülüdür: dizileme cihazı kısa '
        'parçalar okur ve zaman zaman yanlış harf verir.',
        'Bu yüzden dersin sorusu üç parçaya ayrılır. Dizileri nasıl karşılaştırırız (hizalama)? Kısa okumalardan bütün '
        'diziyi nasıl kurarız (birleştirme)? Binlerce ölçümden hangi bulgulara güveniriz (istatistik)? İlk ikisi '
        'algoritma ve veri yapısı sorusudur; üçüncüsü istatistik sorusudur. Ders bu üçünü, dizilemeden yorumlamaya '
        'uzanan tek bir iş akışında birleştirir.',
        ('h3', 'Önce biyoloji, sonra bilgisayar'),
        'Bilgi DNA\'dan RNA\'ya, oradan proteine akar: bir genin DNA dizisi RNA\'ya yazılır, RNA\'nın her üç harfi bir '
        'amino asidi belirler. Bir genden ne kadar RNA üretildiğine <em>gen ifadesi</em> denir; genin o hücrede ne kadar '
        'çalıştığını gösterir. Ders için bu özet yeter; asıl iş, bu dizilerin bilgisayarda nasıl karşılaştırıldığı ve '
        'sayıldığıdır. Biyoloji bilgisi bir ön koşuldur, ama dersin ağırlığı algoritmada ve istatistiktedir.',
    ],
    cekirdek=[
        dict(baslik='İkili dizi hizalama: Needleman-Wunsch', govde=[
            'İki dizinin ne kadar benzediğini söylemek için onları harf harf alt alta koyarız; eşleşmeyen yerlere boşluk '
            '(gap) ekleyebiliriz. Her hizalamaya bir puan veririz: eşleşme ödüllendirilir, uyuşmazlık ve boşluk '
            'cezalandırılır. Amaç en yüksek puanlı hizalamayı bulmaktır. Bütün hizalamaları denemek mümkün değildir, '
            'çünkü sayıları dizi uzunluğuyla çok hızlı büyür. Needleman-Wunsch algoritması bunu '
            '<strong>dinamik programlamayla</strong>, iki uzunluğun çarpımı kadar işlemde çözer.',
            ('tanim', 'Needleman-Wunsch özyinelemesi', '<p><span class="m">F(i, j)</span>, birinci dizinin ilk '
             '<span class="m">i</span> harfi ile ikinci dizinin ilk <span class="m">j</span> harfinin en iyi hizalama '
             'puanıdır. <span class="m">F(i, j) = max { F(i−1, j−1) + s(a<sub>i</sub>, b<sub>j</sub>), F(i−1, j) + g, '
             'F(i, j−1) + g }</span>. Burada <span class="m">s</span> eşleşme ya da uyuşmazlık puanı, '
             '<span class="m">g</span> boşluk cezasıdır. Başlangıç: <span class="m">F(i, 0) = i · g</span>, '
             '<span class="m">F(0, j) = j · g</span>.</p>'),
            ('ornek', 'GACTA ile GATA\'yı hizalamak', '<p>Eşleşme <span class="m">+1</span>, uyuşmazlık '
             '<span class="m">−1</span>, boşluk <span class="m">g = −2</span> olsun. Satırlar GACTA, sütunlar GATA '
             'harflerine karşılık gelir.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kenarlar.</strong> İlk satır <span class="m">0, −2, −4, −6, −8</span>, ilk sütun '
             '<span class="m">0, −2, −4, −6, −8, −10</span>: bir diziyi tamamen boşlukla karşılamanın bedeli.</li>'
             '<li><strong>Bir hücre.</strong> <span class="m">F(1, 1)</span> için G ile G eşleşir: '
             '<span class="m">F(0,0) + 1 = 1</span>; boşlukla yollar <span class="m">−2 − 2 = −4</span> verir. '
             'En büyük değer 1.</li>'
             '<li><strong>Tablonun tamamı.</strong> Her satır, <span class="m">F(i, 0)</span> ile başlar:<br>'
             'G: <span class="m">−2, 1, −1, −3, −5</span><br>'
             'A: <span class="m">−4, −1, 2, 0, −2</span><br>'
             'C: <span class="m">−6, −3, 0, 1, −1</span><br>'
             'T: <span class="m">−8, −5, −2, 1, 0</span><br>'
             'A: <span class="m">−10, −7, −4, −1, 2</span></li>'
             '<li><strong>Sonuç.</strong> Sağ alt hücre <span class="m">F(5, 4) = 2</span>: en iyi hizalama puanı.</li>'
             '<li><strong>Geriye izleme.</strong> Sağ alttan, her hücrede değerin hangi komşudan geldiğine bakarak '
             'başa dönülür. Yol şu hizalamayı verir:<br><span class="m">GACTA<br>GA-TA</span><br>'
             'Dört eşleşme <span class="m">+4</span>, bir boşluk <span class="m">−2</span>: toplam 2.</li></ol>'
             '<p>C harfi ikinci dizide karşılıksız kaldı; biyolojide bu, evrim sırasında bir dizide bir harfin silinmesi '
             '(delesyon) ya da öbürüne bir harf eklenmesi olarak yorumlanabilir.</p>'),
            'İki dizi <span class="m">n</span> ve <span class="m">m</span> uzunluğundaysa tabloda '
            '<span class="m">n · m</span> hücre doldurulur. Bu küçük tabloyu elle doldurmak dersin ilk '
            'alıştırmasıdır; Biopython gibi araçlar aynı işi çok daha uzun dizilerde yapar.',
            ('h3', 'Global ve yerel hizalama'),
            'Needleman-Wunsch dizilerin <em>tamamını</em> hizalar (global hizalama). Ama iki protein yalnızca küçük bir '
            'bölgede, örneğin bir enzimin etkin yerinde, benzer olabilir; geri kalanı birbirinden bağımsızdır. '
            'Smith-Waterman algoritması (yerel hizalama) tabloda negatif değerleri sıfıra çeker ve en iyi '
            '<em>alt bölgeyi</em> arar. <span class="m">GATA</span> dizisini, GACTA\'nın iki yanına üçer C eklenmiş '
            '<span class="m">CCCGACTACCC</span> ile karşılaştıralım (aynı puanlarla): global puan '
            '<span class="m">−10</span>, yerel puan <span class="m">2</span> çıkar. Yan taraftaki uyumsuz kısımlar '
            'global hizalamayı cezalandırır, yerel hizalama onları yok sayar. Büyük veritabanlarında BLAST, yerel '
            'hizalamanın hızlı ve sezgisel bir sürümünü kullanır.',
            ('hata', '<p>Yüksek puanı doğrudan biyolojik akrabalık saymak. Puan, seçilen puanlama şemasına '
             '(eşleşme, uyuşmazlık, boşluk) ve dizi uzunluğuna bağlıdır; uzun dizilerin tesadüfen yüksek puan alması '
             'mümkündür. Bu yüzden BLAST puanı bir <em>E-değeri</em> ile birlikte verir: bu puana ya da daha yükseğine tesadüfen kaç kez '
             'rastlanması beklenir. Anlamlılığı söylenmeden verilen bir hizalama puanı yorumlanmaz.</p>'),
        ]),
        dict(baslik='Kısa okumalardan genom: k-mer\'ler ve de Bruijn çizgesi', govde=[
            'Dizileme cihazları bir genomu bütün olarak okuyamaz; yaygın kısa okuma cihazları yüzlerce harflik milyonlarca <em>okuma</em> üretir. '
            'Genomu bir yapboz gibi bu okumalardan kurmak gerekir. En yaygın yöntemin temeli '
            '<strong>k-mer</strong>\'lerdir: uzunluğu <span class="m">k</span> olan ardışık alt diziler. '
            'Uzunluğu <span class="m">L</span> olan bir dizide <span class="m">L − k + 1</span> tane k-mer bulunur '
            '(aynı olanlar da sayılır). K-mer sayım tablosu hash tablosuyla kolayca kurulur; ders burada Veri '
            'Yapıları bilgisini kullanır.',
            ('tanim', 'de Bruijn çizgesi', '<p>Düğümleri uzunluğu <span class="m">k − 1</span> olan dizilerdir. Her '
             'k-mer, ilk <span class="m">k − 1</span> harfinin düğümünden son <span class="m">k − 1</span> harfinin '
             'düğümüne giden bir <em>kenar</em> olur. Genom, bu çizgedeki her kenardan <strong>bir kez</strong> geçen '
             'bir yola, yani Euler yoluna karşılık gelir.</p>'),
            ('ornek', 'On harfli bir diziyi geri kurmak', '<p>Gerçek genom <span class="m">ATGGCGTGCA</span> '
             '(10 harf), <span class="m">k = 3</span> olsun. Genomu bilmiyoruz; yalnızca k-mer\'leri görüyoruz.</p>'
             '<ol class="nt-steps">'
             '<li><strong>k-mer sayısı.</strong> <span class="m">10 − 3 + 1 = 8</span>: ATG, TGG, GGC, GCG, CGT, GTG, '
             'TGC, GCA.</li>'
             '<li><strong>Kenarlar.</strong> Her k-mer ilk iki harfinin düğümünden son iki harfinin düğümüne gider: '
             'AT→TG, TG→GG, GG→GC, GC→CG, CG→GT, GT→TG, TG→GC, GC→CA.</li>'
             '<li><strong>Başlangıç.</strong> AT düğümüne giren kenar yok, o yüzden yol AT\'den başlar; CA\'dan çıkan '
             'kenar yok, yol orada biter.</li>'
             '<li><strong>Yolu izlemek.</strong> AT→TG\'ye varınca iki seçenek vardır: TG→GG ya da TG→GC. Bütün '
             'kenarlardan geçen iki yol bulunur:<br>'
             '<span class="m">AT, TG, GG, GC, CG, GT, TG, GC, CA</span> → ATGGCGTGCA<br>'
             '<span class="m">AT, TG, GC, CG, GT, TG, GG, GC, CA</span> → ATGCGTGGCA</li>'
             '<li><strong>Yorum.</strong> İki yol da sekiz kenarın hepsini kullanır; yani iki farklı dizi aynı '
             'k-mer kümesini üretir.</li></ol>'
             '<p>Belirsizliğin kaynağı tekrardır: TG ve GC ikişer kez geçer. Tekrarın uzunluğu '
             '<span class="m">k − 1</span> ya da daha fazlaysa yolun hangi sırayla izleneceği k-mer\'lerden anlaşılamayabilir.</p>'),
            'Gerçek genomlar tekrarlarla doludur; bu yüzden birleştiriciler çoğu zaman tek bir genom yerine, belirsizliğin '
            'başladığı yerlerde duran <em>kontigler</em> (kesintisiz parçalar) üretir. Daha büyük '
            '<span class="m">k</span> tekrarları ayırır ama okumalardan daha az k-mer çıkarır; daha küçük '
            '<span class="m">k</span> ise çizgeyi karıştırır.',
            ('hata', '<p>Okumalarda hata olmadığını varsaymak. Dizilemede bir harf yanlış okunursa, o harfi kapsayan '
             '<em>bütün</em> k-mer\'ler bozulur. Yukarıdaki dizide beşinci harf C yerine A okunsaydı '
             '(<span class="m">ATGGAGTGCA</span>) k-mer kümesinden GGC, GCG ve CGT çıkar, yerine GGA, GAG ve AGT girerdi: '
             '<span class="m">k = 3</span> tane k-mer değişir. Bu yüzden çok az görülen k-mer\'ler çoğu kez hata sayılıp '
             'elenir.</p>'),
        ]),
        dict(baslik='Binlerce gen sınanınca: çoklu test', govde=[
            'RNA-seq, hücredeki RNA\'ları dizileyip sayarak bütün genlerin ifadesini birden ölçer. Böyle bir deneyde her gen için iki grup arasında (örneğin hasta ve sağlıklı) ifade farkını sınarız ve her '
            'gen için bir p değeri elde ederiz: gerçekte fark yokken en az bu kadar büyük bir farkın görülme olasılığı '
            '(<a href="Bolum_32_Olasilik_ve_Istatistik.html">Olasılık ve İstatistik</a>). Tek bir testte <span class="m">p &lt; 0,05</span> alışılmış eşiktir: '
            'fark yokken bile %5 yanlış alarmı kabul ederiz. Ama deneyde yaklaşık 20 000 gen sınanır. Hiçbir gen '
            'gerçekte değişmese bile ortalama <span class="m">20 000 × 0,05 = 1000</span> gen "anlamlı" çıkar. Çoklu test '
            'problemi budur.',
            'Küçük sayılarda da etki görülür: birbirinden bağımsız 20 testin hepsinde fark yoksa bile en az bir '
            'yanlış alarm olasılığı <span class="m">1 − 0,95<sup>20</sup> ≈ 0,64</span>\'tür.',
            ('tanim', 'İki düzeltme', '<p><strong>Bonferroni</strong>: <span class="m">m</span> test varsa yalnız '
             '<span class="m">p ≤ α / m</span> olanlar anlamlı sayılır; böylece <em>en az bir</em> yanlış keşif yapma '
             'olasılığı en çok <span class="m">α</span> olur. '
             '<strong>Benjamini-Hochberg (BH)</strong>: p değerleri küçükten büyüğe sıralanır '
             '(<span class="m">p<sub>(1)</sub> ≤ … ≤ p<sub>(m)</sub></span>); '
             '<span class="m">p<sub>(i)</sub> ≤ (i / m) · q</span> koşulunu sağlayan en büyük <span class="m">i</span> '
             'bulunur ve ilk <span class="m">i</span> gen ilan edilir. Bu, testler bağımsızsa <em>yanlış keşif oranını</em> (FDR: ilan '
             'edilen genler içinde yanlış olanların beklenen payı) en çok <span class="m">q</span> düzeyinde tutar.</p>'),
            ('ornek', 'On gen, iki düzeltme', '<p><span class="m">m = 10</span> gen, sıralı p değerleri (değerler '
             'temsilidir): <span class="m">0,001, 0,008, 0,012, 0,021, 0,034, 0,041, 0,20, 0,35, 0,62, 0,90</span>. '
             '<span class="m">α = q = 0,05</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Düzeltmesiz.</strong> <span class="m">p &lt; 0,05</span> olan altı gen vardır.</li>'
             '<li><strong>Bonferroni.</strong> Eşik <span class="m">0,05 / 10 = 0,005</span>; yalnızca '
             '<span class="m">0,001</span> altında kalır. Bir gen.</li>'
             '<li><strong>BH eşikleri.</strong> <span class="m">(i / 10) · 0,05</span>: '
             '<span class="m">0,005, 0,010, 0,015, 0,020, 0,025, 0,030, …</span></li>'
             '<li><strong>Karşılaştırma.</strong> <span class="m">0,001 ≤ 0,005</span> ✓, '
             '<span class="m">0,008 ≤ 0,010</span> ✓, <span class="m">0,012 ≤ 0,015</span> ✓, '
             '<span class="m">0,021 ≤ 0,020</span> ✗, ve sonrası da ✗. Koşulu sağlayan en büyük sıra '
             '<span class="m">i = 3</span>.</li>'
             '<li><strong>Sonuç.</strong> BH ilk üç geni ilan eder.</li></ol>'
             '<p>Altı, üç ve bir: düzeltmesiz yöntem en çok keşfi ama en çok yanlış alarmı verir; Bonferroni en '
             'temkinlisidir; BH ikisinin arasındadır. Genomikte BH çok yaygındır, çünkü birkaç yanlış keşfi göze alıp '
             'daha çok gerçek bulguyu yakalamak ister.</p>'),
            ('hata', '<p>"p değeri 0,03, yani bulgunun gerçek olma olasılığı %97" demek. p değeri, fark olmadığı '
             'durumda bu kadar uç bir sonucun görülme olasılığıdır; bulgunun doğru olma olasılığı değildir. '
             'Binlerce testte küçük p değerlerinin bir kısmı tesadüfle de çıkar; düzeltme bu yüzden gerekir.</p>'),
        ]),
    ],
    ozet=[
        'Biyoenformatik DNA, RNA ve protein dizilerini algoritma ve istatistikle çözümler; veri çok büyük ve gürültülüdür.',
        'Needleman-Wunsch iki diziyi dinamik programlamayla, <span class="m">n · m</span> hücrelik bir puan tablosuyla '
        'hizalar; Smith-Waterman aynı fikirle yerel bölgeyi bulur, BLAST bunu hızlandırır.',
        'Uzunluğu <span class="m">L</span> olan bir dizide <span class="m">L − k + 1</span> k-mer vardır; genom '
        'birleştirmede k-mer\'ler de Bruijn çizgesinin kenarları, genom ise bir Euler yoludur.',
        'Tekrarlar ve okuma hataları birleştirmeyi belirsiz kılar; sonuç çoğu zaman tek bir genom değil kontigler olur.',
        'Binlerce gen sınanınca düzeltmesiz p değerleri çok yanlış alarm üretir; Bonferroni ve Benjamini-Hochberg '
        'bunu denetler.',
    ],
    sorular=[
        ('Eşleşme +1, uyuşmazlık −1, boşluk −2 puanıyla AGCT ile AGT\'yi Needleman-Wunsch ile hizalayın. Puan ve '
         'hizalama nedir?',
         'Tablo (satırlar A, G, C, T; her satırın ilk değeri kenar sütunu): A: <span class="m">−2, 1, −1, −3</span>; '
         'G: <span class="m">−4, −1, 2, 0</span>; C: <span class="m">−6, −3, 0, 1</span>; T: '
         '<span class="m">−8, −5, −2, 1</span>. Puan <span class="m">F(4, 3) = 1</span>. Hizalama: '
         '<span class="m">AGCT / AG-T</span>; üç eşleşme <span class="m">+3</span>, bir boşluk '
         '<span class="m">−2</span>, toplam 1.'),
        ('Needleman-Wunsch tablosunda bir hücrenin çaprazındaki hücre 3, üstündeki 2, solundaki 1\'dir. O hücrenin '
         'iki harfi uyuşmuyor (puan −1); boşluk −2. Hücre değeri kaçtır?',
         '<span class="m">max { 3 − 1, 2 − 2, 1 − 2 } = max { 2, 0, −1 } = 2</span>. Değer çaprazdan, yani uyuşmazlıkla '
         'gelir.'),
        ('GATTACA dizisinde <span class="m">k = 3</span> için kaç k-mer vardır, hangileridir? Dördüncü harf (T) yanlış '
         'okunsaydı kaç k-mer etkilenirdi?',
         '<span class="m">7 − 3 + 1 = 5</span> k-mer: GAT, ATT, TTA, TAC, ACA. Dördüncü harfi kapsayan k-mer\'ler '
         'ATT, TTA ve TAC\'tir (ikinci, üçüncü ve dördüncü konumdan başlayanlar); yani üç k-mer etkilenir '
         '(<span class="m">k = 3</span>).'),
        ('Bir RNA-seq deneyinde 5000 gen sınanıyor, <span class="m">α = 0,05</span>. Bonferroni eşiği nedir? Hiçbir gen '
         'gerçekten değişmiyorsa düzeltmesiz yöntemle kaç genin "anlamlı" çıkması beklenir?',
         'Eşik <span class="m">0,05 / 5000 = 0,00001 (10<sup>−5</sup>)</span>. Düzeltmesiz beklenen yanlış alarm '
         '<span class="m">5000 × 0,05 = 250</span> gendir.'),
        ('Beş genin sıralı p değerleri <span class="m">0,004, 0,010, 0,030, 0,040, 0,300</span>; '
         '<span class="m">q = α = 0,05</span>. Bonferroni ve BH kaç gen ilan eder?',
         'Bonferroni eşiği <span class="m">0,05 / 5 = 0,01</span>: <span class="m">0,004</span> ve '
         '<span class="m">0,010</span> eşiğin altında ya da eşittir, yani iki gen. BH eşikleri '
         '<span class="m">0,01, 0,02, 0,03, 0,04, 0,05</span>: <span class="m">0,004 ≤ 0,01</span>, '
         '<span class="m">0,010 ≤ 0,02</span>, <span class="m">0,030 ≤ 0,03</span>, <span class="m">0,040 ≤ 0,04</span> '
         'sağlanır, <span class="m">0,300 ≤ 0,05</span> sağlanmaz. En büyük sıra 4, yani dört gen.'),
        ('İki proteinin yalnızca ortadaki küçük bir bölgesi benzerse, global mi yerel hizalama mı kullanılmalıdır? '
         'Neden?',
         'Yerel hizalama. Global hizalama benzer olmayan yan bölgeleri de cezalandırır; notta GATA ile CCCGACTACCC '
         'örneğinde global puan −10, yerel puan 2\'dir. Yerel hizalama ortak bölgeyi yan taraflardan bağımsız bulur.'),
    ],
    ileri=[
        'N. C. Jones ve P. A. Pevzner, <em>An Introduction to Bioinformatics Algorithms</em> (2004): hizalama, genom '
        'birleştirme ve motif bulmayı algoritma gözüyle, adım adım anlatır.',
        'P. Compeau ve P. Pevzner, <em>Bioinformatics Algorithms: An Active Learning Approach</em> (3. baskı, 2018): '
        'de Bruijn çizgeleriyle genom birleştirmeyi bu notun örneğinden daha ayrıntılı işler.',
        'R. Durbin, S. Eddy, A. Krogh ve G. Mitchison, <em>Biological Sequence Analysis</em> (1998): dizi hizalama '
        've saklı Markov modellerini olasılıksal bir çerçevede verir.',
    ],
)
