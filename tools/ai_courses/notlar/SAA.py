# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 30 ders notu, Sosyal Ağ Analizi: merkezilik, kümelenme ve küçük dünya, topluluk bulma ve modülerlik, çözümlü örnekler.',
    lead=('Bir okuldaki öğrencilere "en yakın arkadaşların kim?" diye sorup cevapları kâğıda döktüğümüzü düşünelim. Elimizde '
          'artık öğrencilerin özellikleri değil, aralarındaki ilişkiler var. Sosyal ağ analizi bu ilişkilerin oluşturduğu '
          'çizgenin dersidir: kim ağın merkezinde, kim iki grubu birbirine bağlıyor, gruplar nerede ayrışıyor ve bir söylenti '
          'bu ağda nasıl ilerler? Bu not dersi tanıtır ve üç çekirdek fikrini, altı düğümlü bir ağ üzerinde elle '
          'hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Ağ kurmak', 'Bir ilişki verisini düğüm ve bağlantılardan oluşan çizge olarak yazmak; dereceyi ve yoğunluğu '
                      'hesaplamak.'),
        ('Merkezilik', 'Küçük bir ağda derece, yakınlık ve arasındalık merkeziliğini elle hesaplamak ve sonuçlar '
                       'birbirinden ayrıldığında nedenini açıklamak.'),
        ('Kümelenme ve yol', 'Kümelenme katsayısını ve ortalama yol uzunluğunu hesaplamak; tek bir kısayolun ortalama yolu nasıl '
                             'kısalttığını göstermek.'),
        ('Topluluk bulma', 'Bir bölünmenin modülerliğini hesaplamak ve iki bölünmeyi bu ölçüye göre karşılaştırmak.'),
        ('Dersin yeri', 'Sosyal ağ analizini veri madenciliği, bilgi erişimi, doğrusal cebir ve çok etmenli sistemlerden '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Çoğu veri analizinde satırlar birbirinden bağımsız sayılır: her müşteri, her hasta bir kayıttır. Ağ verisinde ise '
        'asıl bilgi kayıtlar arasındadır. İki kişinin yaşını bilmek onların arkadaş olup olmadığını söylemez; arkadaşlık '
        'başka bir tablodur ve kendi matematiğini ister. Bu yüzden ders, veriyi iki parçalı düşünmeyi öğretir: düğümler '
        '(kimler) ve bağlantılar (kimin kiminle ilişkisi var).',
        'Dersin soruları üç gruba ayrılır. <em>Önem:</em> hangi düğüm ağda kritik bir yerdedir? <em>Yapı:</em> ağ kümeler '
        'hâlinde mi, yoksa tek parça mı, iki rastgele insan arasında kaç adım var? <em>Süreç:</em> bir haber, bir moda ya da '
        'bir hastalık ağda nasıl yayılır? Aşağıdaki üç çekirdek bölüm sırasıyla önemi (merkezilik), yapıyı (kümelenme ve '
        'küçük dünya, topluluklar) ele alır; yayılım modelleri derste bu yapıların üstüne kurulur '
        '(ör. kişileri duyarlı, hastalanmış ve iyileşmiş diye ayıran SIR modeli; adı susceptible, infected, recovered '
        'sözcüklerinden gelir).',
        ('h3', 'Bu notta kullanılan örnek ağ'),
        'Üç bölümde de aynı küçük ağı kullanacağız: altı kişi, yedi dostluk. A, B ve C birbirini tanır; D, E ve F de '
        'birbirini tanır; iki grubu yalnızca C ile D arasındaki tek bağlantı birleştirir. Bağlantılar: '
        '<span class="m">A–B, A–C, B–C, C–D, D–E, D–F, E–F</span>. Yönsüz ve ağırlıksız bir ağdır. Gerçek ağlar binlerce '
        'düğümlüdür ama düşünce biçimi aynıdır; hesaplar da bilgisayara bırakılır (NetworkX gibi).',
        ('tablo', ['Düğüm', 'Komşuları', 'Derece'],
         [['A', 'B, C', '2'], ['B', 'A, C', '2'], ['C', 'A, B, D', '3'], ['D', 'C, E, F', '3'], ['E', 'D, F', '2'],
          ['F', 'D, E', '2']]),
        'Dereceler toplamı <span class="m">2 + 2 + 3 + 3 + 2 + 2 = 14</span>, bağlantı sayısının iki katıdır '
        '(<span class="m">m = 7</span>). Her bağlantı iki düğümün derecesine katkı verir. Olası bağlantı sayısı '
        '<span class="m">6·5/2 = 15</span> olduğundan ağın yoğunluğu <span class="m">7/15 ≈ 0,47</span> olur.',
    ],
    cekirdek=[
        dict(baslik='Merkezilik: kim önemli?', govde=[
            '"Önemli" sözü tek anlamlı değildir. Bir düğüm çok komşusu olduğu için, herkese kısa yoldan ulaştığı için ya da '
            'başkalarının arasındaki yolların üzerinde durduğu için önemli olabilir. Her fikir ayrı bir merkezilik ölçüsüne '
            'karşılık gelir.',
            ('tanim', 'Üç merkezilik ölçüsü', '<p><strong>Derece:</strong> düğümün komşu sayısı. '
             '<strong>Yakınlık:</strong> <span class="m">(n − 1) / Σ d(v, u)</span>; burada '
             '<span class="m">d(v, u)</span> v ile u arasındaki en kısa yolun uzunluğudur. Büyük değer, düğümün herkese '
             'yakın olduğunu gösterir. <strong>Arasındalık:</strong> diğer düğüm çiftleri arasındaki en kısa yolların kaçının '
             'bu düğümden geçtiği; çiftler arasında birden çok en kısa yol varsa her yola eşit pay verilir.</p>'),
            ('ornek', 'Altı düğümlü ağda merkezilik', '<p>Yukarıdaki ağı alalım. Önce her düğümün diğer beş düğüme olan '
             'uzaklıklarını yazıp toplayalım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>C düğümü.</strong> A, B, D bir adım; E, F iki adım. Toplam '
             '<span class="m">1 + 1 + 1 + 2 + 2 = 7</span>. Yakınlık <span class="m">5/7 ≈ 0,71</span>. D için aynı sonuç '
             'çıkar.</li>'
             '<li><strong>A düğümü.</strong> B, C bir adım; D iki adım (A–C–D); E, F üç adım (A–C–D–E). Toplam '
             '<span class="m">1 + 1 + 2 + 3 + 3 = 10</span>. Yakınlık <span class="m">5/10 = 0,50</span>. B, E ve F için de '
             'aynı değer çıkar.</li>'
             '<li><strong>Arasındalık, C için.</strong> A ve B ile D, E, F arasındaki bütün yollar C üzerinden geçer: '
             '<span class="m">2 × 3 = 6</span> düğüm çifti, hepsinin tek bir en kısa yolu var. Başka hiçbir çiftin yolu C\'yi '
             'ara düğüm olarak kullanmaz. Arasındalık = 6. D için de 6.</li>'
             '<li><strong>Arasındalık, A için.</strong> A hiçbir çiftin yolunun ortasında değildir: 0. B, E, F için de 0.</li>'
             '<li><strong>Normalleştirme.</strong> n = 6 düğümde en büyük olası arasındalık '
             '<span class="m">(n − 1)(n − 2)/2 = 10</span> olduğundan C için <span class="m">6/10 = 0,6</span> '
             'bulunur.</li></ol>'
             '<p>Sonuç: C ve D her üç ölçüye göre de en önemli iki düğümdür; ama farkı en çok arasındalık gösterir. Derece '
             'ile ayrım 3\'e karşı 2 iken, arasındalıkta 6\'ya karşı 0 olur. Çünkü C ile D, iki grubu tek başına '
             'birbirine bağlayan köprüdür. Bu düğümlerden biri ağdan çıkarsa iki grup birbirinden kopar.</p>'),
            'Bu küçük örnek, derslerin neden birden çok ölçü öğrettiğini gösterir. Sosyal medyada çok takipçisi olan biri '
            '(yüksek derece) ile farklı toplulukları birbirine bağlayan biri (yüksek arasındalık) aynı kişi olmak '
            'zorunda değildir. Granovetter\'in "zayıf bağların gücü" bulgusu da buradan okunur: iki grubu bağlayan tek bir '
            'tanıdık, grup içindeki birçok yakın bağdan daha değerli bir bilgi kaynağı olabilir.',
            'Bir düğümün önemi, ona bağlantı verenlerin öneminden de gelebilir. PageRank bu fikrin yönlü ağlardaki '
            'biçimidir; <a href="Bolum_28_PageRank_Simulatoru.html">PageRank simülatöründe</a> bir bağlantı eklendiğinde '
            'sıralamanın nasıl değiştiği görülür.',
            ('hata', '<p>Bir ölçüyü "doğru" merkezilik sanmak ya da farklı ağlardaki ham değerleri doğrudan '
             'karşılaştırmak. "Arasındalık 6" tek başına bir şey söylemez: 6 düğümlü bir ağda büyük, 1000 düğümlü bir '
             'ağda çok küçük olabilir. Ölçüyü aynı ağın düğümleri arasında karşılaştırırız ya da yukarıdaki gibi '
             'normalleştiririz. Ayrıca ölçü, sorulan soruyla eşleşmelidir: bilginin hızla yayılması için yakınlık, '
             'grupları bağlayan kişiyi bulmak için arasındalık daha uygundur.</p>'),
        ]),
        dict(baslik='Kümelenme ve küçük dünya', govde=[
            'Gerçek sosyal ağlarda arkadaşımın arkadaşı büyük olasılıkla benim de arkadaşımdır. Bu eğilime <em>üçlü '
            'kapanma</em> denir ve ağda çok sayıda üçgen oluşturur. Kümelenme katsayısı bu eğilimi sayıya döker.',
            ('tanim', 'Kümelenme katsayısı', '<p>Bir düğümün <strong>yerel kümelenme katsayısı</strong>, komşularının '
             'kendi aralarında ne kadarının bağlı olduğudur: <span class="m">C<sub>v</sub> = (komşular arası bağlantı '
             'sayısı) / (k(k − 1)/2)</span>, burada k düğümün derecesidir. Derecesi 0 ya da 1 olan düğüm için değer '
             '0 kabul edilir. Ağın bütününe ilişkin olarak ya yerel değerlerin ortalaması ya da '
             '<strong>geçişlilik</strong> kullanılır: <span class="m">3 × (üçgen sayısı) / (bağlı üçlü sayısı)</span>.</p>'),
            ('ornek', 'Aynı ağda kümelenme', '<p>Altı düğümlü ağı yeniden alalım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>A düğümü.</strong> Komşuları B ve C; bu ikisi birbirine bağlı (B–C): 1 bağlantı, '
             'olası <span class="m">2·1/2 = 1</span>. <span class="m">C<sub>A</sub> = 1</span>. B ve (aynı nedenle) E ve F '
             'için de 1.</li>'
             '<li><strong>C düğümü.</strong> Komşuları A, B, D; olası <span class="m">3·2/2 = 3</span> çiftin yalnızca '
             'A–B bağlı. <span class="m">C<sub>C</sub> = 1/3</span>. D için de 1/3.</li>'
             '<li><strong>Yerel değerlerin ortalaması.</strong> <span class="m">(1 + 1 + 1/3 + 1/3 + 1 + 1)/6 = 4,67/6 '
             '≈ 0,78</span>.</li>'
             '<li><strong>Geçişlilik.</strong> İki üçgen var (ABC, DEF). Bağlı üçlüler, yani bir düğümün iki komşusu: '
             '<span class="m">1 + 1 + 3 + 3 + 1 + 1 = 10</span>. Geçişlilik <span class="m">3·2/10 = 0,6</span>.</li></ol>'
             '<p>İki tanım aynı ağda 0,78 ve 0,6 verdi: köprü düğümleri (C ve D) az üçgen içinde olduğu hâlde çok sayıda '
             'üçlü oluşturur ve geçişlilikte daha ağır basarlar.</p>'),
            ('h3', 'Kısa yollar: küçük dünya'),
            'Milgram\'ın mektup deneyinde, tanımadığı bir hedef kişiye tanıdıktan tanıdığa gönderilen mektupların hedefe '
            'varanları yalnızca birkaç adımda varmıştı: çok büyük ağlarda bile iki kişi arasındaki yol çoğu zaman kısadır. Watts ve Strogatz, bunun için bir ağda yalnızca birkaç "kısayol" bağlantısının yettiğini '
            'gösterdi: çoğu bağlantı yerel kalır (kümelenme yüksek), birkaçı uzağa atlar (ortalama yol kısalır). '
            'Yüksek kümelenme ve kısa ortalama yolun birlikte görüldüğü ağlara <em>küçük dünya</em> ağı denir.',
            ('ornek', 'Tek bir kısayolun etkisi', '<p>Sekiz kişi bir halkada oturuyor ve her biri yalnızca iki '
             'yanındakini tanıyor. Ortalama yolu hesaplayalım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Halka.</strong> Bir kişiden diğer yedisine uzaklıklar <span class="m">1, 1, 2, 2, 3, 3, 4</span>; '
             'toplam 16. Bütün düğümler eşdeğer olduğundan ortalama yol <span class="m">16/7 ≈ 2,29</span>.</li>'
             '<li><strong>Kısayol.</strong> Karşılıklı oturan iki kişi (0 ve 4 numaralı) arasına tek bir bağlantı '
             'ekleyelim. Bütün çiftlerin ortalama uzaklığı <span class="m">55/28 ≈ 1,96</span> olur.</li>'
             '<li><strong>Karşılaştırma.</strong> Tek bir bağlantı ortalama yolu yaklaşık %14 kısalttı; 8 kişilik bir '
             'halkada bile fark görülür; halka büyüdükçe kısayolların etkisi daha da belirgin olur.</li></ol>'),
            ('hata', '<p>Küçük dünyayı "ağın küçük olması" diye anlamak. Ağ milyonlarca düğümlü olabilir; küçük olan, '
             'ortalama yoldur. Ayrıca yüksek kümelenmeyle kısa yol birbirini dışlamaz: rastgele bir çizgede yol '
             'kısadır ama kümelenme düşüktür; herkesin yakın birkaç komşusuna bağlı olduğu düzenli bir halkada kümelenme yüksektir ama yol uzundur (yalnızca iki yanına bağlı halkada üçgen yoktur, kümelenme 0\'dır). Küçük dünya '
             'modeli ikisini birlikte yakalar.</p>'),
        ]),
        dict(baslik='Topluluk bulma ve modülerlik', govde=[
            'Sosyal ağlarda düğümler çoğu kez gruplar hâlinde toplanır: sınıflar, mahalleler, ortak ilgi alanları. '
            '<em>Topluluk</em>, içeride sık, dışarıyla seyrek bağlı düğüm grubudur. Ağı topluluklara bölmek istiyorsak '
            'bir bölünmenin ne kadar iyi olduğunu ölçen bir kıstas gerekir. En yaygını Newman ve Girvan\'ın '
            '<strong>modülerliğidir</strong>.',
            ('tanim', 'Modülerlik', '<p>Ağda <span class="m">m</span> bağlantı varsa, bir bölünmenin modülerliği '
             '<span class="m">Q = Σ<sub>c</sub> [ L<sub>c</sub>/m − (d<sub>c</sub> / 2m)<sup>2</sup> ]</span> '
             'olur. Burada <span class="m">L<sub>c</sub></span> c topluluğunun içindeki bağlantı sayısı, '
             '<span class="m">d<sub>c</sub></span> topluluktaki düğümlerin dereceleri toplamıdır. İlk terim "bağlantıların '
             'ne kadarı topluluk içinde", ikinci terim "derece dağılımı aynı kalıp bağlantılar rastgele kurulsaydı '
             'bunun ne kadarı beklenirdi". Q ne kadar büyükse bölünme o kadar belirgindir.</p>'),
            ('ornek', 'Bölünmeleri karşılaştırmak', '<p>Altı düğümlü ağda <span class="m">m = 7</span> ve toplam derece '
             '<span class="m">2m = 14</span>. Üç bölünmeyi sınayalım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>{A, B, C} ve {D, E, F}.</strong> Her toplulukta 3 iç bağlantı, derece toplamı '
             '<span class="m">2 + 2 + 3 = 7</span>. Her biri '
             '<span class="m">3/7 − (7/14)<sup>2</sup> = 0,4286 − 0,25 = 0,1786</span> katkı verir. '
             '<span class="m">Q = 2 × 0,1786 ≈ 0,357</span>.</li>'
             '<li><strong>{A, B, C, D} ve {E, F}.</strong> Birinci toplulukta 4 iç bağlantı (A–B, A–C, B–C, C–D), derece '
             'toplamı 10; ikincide 1 iç bağlantı (E–F), derece toplamı 4. '
             '<span class="m">Q = (4/7 − (10/14)<sup>2</sup>) + (1/7 − (4/14)<sup>2</sup>) ≈ 0,061 + 0,061 ≈ 0,122</span>.</li>'
             '<li><strong>Herkes tek toplulukta.</strong> <span class="m">L<sub>c</sub> = 7</span>, '
             '<span class="m">d<sub>c</sub> = 14</span>: <span class="m">Q = 7/7 − (14/14)<sup>2</sup> = 0</span>.</li></ol>'
             '<p>En iyi bölünme, gözle de seçeceğimiz üçgen–üçgen ayrımıdır (0,357). D\'yi C\'nin grubuna '
             'geçirmek köprüyü topluluk içine alır ama D–E ve D–F bağlantılarını dışarıda bırakır; puan düşer. Tek topluluk 0 verir: yapıyı açıklamaz.</p>'),
            'Topluluk bulma algoritmaları bu ölçüyü büyütmeye çalışır. Louvain yöntemi, her düğümü komşusunun '
            'topluluğuna taşıdığında Q\'nun artıp artmadığına bakar; en iyi taşımalar bittiğinde toplulukları tek bir '
            'düğüme dönüştürüp aynı işlemi bir üst düzeyde yineler. Bu sayede milyonlarca düğümlü ağlarda hızlı '
            'çalışır. Yukarıdaki üç bölünmeyi elle sınamak, algoritmanın ne yaptığının küçük bir simülasyonudur.',
            ('hata', '<p>Algoritmanın bulduğu bölünmeyi "gerçek gruplar" saymak. Modülerlik bir puandır; en yüksek '
             'puanlı bölünme alan bilgisiyle çelişebilir ve farklı yöntemler farklı bölünmeler verir. Ayrıca rastgele '
             'kurulmuş bir ağda bile pozitif Q\'lu bölünmeler bulunabilir. Sonuç, ağın dışından gelen bilgiyle '
             '(okullar, mahalleler, etiketler) karşılaştırılıp sınanmalıdır.</p>'),
        ]),
    ],
    ozet=[
        'Sosyal ağ analizi veriyi düğümler ve bağlantılar olarak ele alır; asıl bilgi kayıtların kendisinde değil, aralarındaki '
        'ilişkilerdedir.',
        'Merkezilik "önem"in farklı anlamlarını ölçer: derece komşu sayısını, yakınlık herkese ne kadar kısa yoldan ulaşıldığını, arasındalık köprü '
        'olmayı. Köprü düğümleri en açık biçimde arasındalık gösterir.',
        'Kümelenme katsayısı komşuların birbirini tanıma oranıdır; küçük dünya ağlarında kümelenme yüksek, ortalama yol '
        'kısadır ve birkaç kısayol yolu belirgin biçimde kısaltır.',
        'Modülerlik bir bölünmenin topluluk yapısını gözlenen ve beklenen iç bağlantı farkıyla ölçer; Louvain gibi '
        'yöntemler bu ölçüyü büyütür, sonuç alan bilgisiyle sınanır.',
        'Bu ders çizgenin yapısına odaklanır; tablolu kayıtlar (veri madenciliği), sıralama (bilgi erişimi), özdeğerler '
        '(doğrusal cebir) ve etmen kararları (çok etmenli sistemler) komşu derslerin konusudur.',
    ],
    sorular=[
        ('Merkezde bir düğümün, ona bağlı dört yaprak düğümün bulunduğu yıldız ağında (5 düğüm, 4 bağlantı) merkez '
         'düğümün derecesini, arasındalığını ve yakınlığını, bir yaprağın yakınlığını hesaplayın.',
         'Merkezin derecesi 4. Arasındalık: dört yaprak arasında <span class="m">4·3/2 = 6</span> çift var, hepsinin tek en '
         'kısa yolu merkezden geçer: 6. Merkezin yakınlığı <span class="m">4/(1+1+1+1) = 1</span>. Bir yaprağın merkeze uzaklığı '
         '1, öteki üç yaprağa 2: <span class="m">4/(1 + 2 + 2 + 2) = 4/7 ≈ 0,57</span>.'),
        ('Bağlantıları A–B, B–C, A–C, C–D olan ağda (üçgen ve ona bağlı bir uç düğüm) her düğümün yerel kümelenme '
         'katsayısını ve geçişliliği bulun.',
         'A: komşuları B, C ve B–C bağlı: 1. B: aynı nedenle 1. C: komşuları A, B, D; olası 3 çiftten yalnızca A–B bağlı: '
         '1/3. D: derecesi 1, tanım gereği 0. Ortalama <span class="m">(1 + 1 + 1/3 + 0)/4 ≈ 0,58</span>. Geçişlilik: bir '
         'üçgen, bağlı üçlüler <span class="m">1 + 1 + 3 + 0 = 5</span>: <span class="m">3·1/5 = 0,6</span>.'),
        ('Bağlantıları A–B ve C–D olan, iki ayrı bağlantıdan oluşan ağda {A, B}, {C, D} bölünmesinin modülerliğini '
         'hesaplayın.',
         '<span class="m">m = 2</span>, toplam derece 4. Her toplulukta 1 iç bağlantı ve derece toplamı 2: '
         '<span class="m">1/2 − (2/4)<sup>2</sup> = 0,5 − 0,25 = 0,25</span>. İki topluluk '
         '<span class="m">Q = 0,5</span> verir. Ağ tamamen ayrık iki parçadan oluştuğu için bu bölünme çok belirgindir.'),
        ('Altı kişilik bir halkada (her biri iki yanındakiyle bağlı) ortalama yol uzunluğu 1,8\'dir. Karşılıklı '
         'oturan iki kişi arasına bir bağlantı eklenirse ortalama yol ne olur?',
         'Halkada 15 çiftin uzaklıklar toplamı <span class="m">6·1 + 6·2 + 3·3 = 27</span> ve '
         '<span class="m">27/15 = 1,8</span>. Yeni bağlantı yalnızca o iki kişinin uzaklığını 3\'ten 1\'e indirir '
         '(öteki çiftlerin yolu kısalmaz). Toplam 25, ortalama <span class="m">25/15 ≈ 1,67</span>.'),
        ('Bir okul ağında en çok arkadaşı olan öğrenci, ağın en etkili öğrencisi midir? Bu notun örnek ağını '
         'kullanarak savunun.',
         'Zorunlu değildir. Örnek ağda C ve D derece bakımından ancak 3\'e karşı 2 farkla öne çıkar; ama arasındalıkta 6\'ya '
         'karşı 0 ile ağın tek köprüleridir. Çok arkadaşı olan öğrencinin arkadaşları kendi grubundaysa, ağda bilgi '
         'taşımada yeri sınırlı kalabilir. Etki, sorulan soruya göre uygun ölçüyle (derece, yakınlık, arasındalık) '
         'incelenmeli. Bağlı olmak etkilemek anlamına da gelmez: birbirine benzeyen kişiler zaten arkadaş olmaya '
         'yatkındır (buna <em>homofili</em> denir).'),
        ('Bir banka (a) hangi müşterinin kredi kartını bırakacağını tahmin etmek, (b) aynı cihazı ve telefon numarasını '
         'paylaşan sahte hesap halkalarını bulmak istiyor. Hangisi daha çok sosyal ağ analizi, hangisi daha çok '
         'veri madenciliği sorusudur?',
         '(a) Her müşterinin kendi özelliklerinden (yaş, harcama, süre) kurulan tablo üzerinde tahmindir; veri madenciliği ve '
         'makine öğrenmesine daha yakındır. (b) Hesapların ortak cihaz ve numara üzerinden bağlantılarının yapısını '
         'incelemektir: hesaplar düğüm, paylaşım bağlantıdır; bağlı bileşenler (kendi içinde bağlı, '
         'ötekilerden kopuk parçalar) ve topluluklar aranır. Bu, sosyal ağ '
         'analizi sorusudur. Pratikte ikisi birleştirilir: ağdan çıkarılan ölçüler tahmin modeline öznitelik olarak girer.'),
    ],
    ileri=[
        'M. Newman, <em>Networks</em> (2. baskı, 2018): derece, merkezilik, kümelenme, küçük dünya ve modülerlik '
        'tanımlarını ayrıntılı matematikle verir; alanın başvuru kitabıdır.',
        'D. Easley ve J. Kleinberg, <em>Networks, Crowds, and Markets</em> (2010): zayıf bağlar, küçük dünya ve yayılımı '
        'günlük örneklerle ve az matematikle anlatır.',
        'S. Wasserman ve K. Faust, <em>Social Network Analysis: Methods and Applications</em> (1994): alanın klasik ders '
        'kitabı; ağ verisi toplama, ölçüler ve sosyal bilimler yöntemleri.',
    ],
)
