# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 10 ders notu, Evrimsel ve Metasezgisel Optimizasyon: genetik algoritma, benzetimli tavlama, çok amaçlı arama ve Pareto cephesi, çözümlü örnekler.',
    lead=('Bir kargo firması 50 durağı en kısa turla dolaştırmak istiyor. Olası tur sayısı 49!/2, yani yaklaşık '
          '3 × 10<sup>62</sup>\'dir; hepsini denemek imkânsız, türev almak ise anlamsız. Yine de rastgele birkaç yüz '
          'tur üretip kısa olanları seçerek ve birleştirerek kısa sürede iyi bir tura ulaşabiliriz. Evrimsel ve '
          'metasezgisel optimizasyon bu "dene, seç, değiştir" döngüsünün dersidir. Bu not dersi tanıtır ve üç çekirdek '
          'fikrini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Arama problemi', 'Bir problemi gösterim, uygunluk fonksiyonu ve arama uzayıyla tanımlamak; türevli ya da kapalı '
                           'çözümün neden her zaman mümkün olmadığını açıklamak.'),
        ('Genetik algoritma', 'Bir nesil boyunca rulet seçilimini, tek noktalı çaprazlamayı ve mutasyonu küçük bir '
                              'popülasyonda elle uygulamak.'),
        ('Yerel arama', 'Tepe tırmanmanın yerel en iyide neden takıldığını göstermek; benzetimli tavlamada kabul '
                        'olasılığını hesaplamak.'),
        ('Çok amaçlı arama', 'Çözümler arasındaki üstünlük ilişkisini belirlemek; Pareto cephesini ve kalabalık mesafesini '
                             'hesaplamak.'),
        ('Dersin yeri', 'Evrimsel yöntemleri optimizasyon, yapay zekâdaki durum uzayı araması, pekiştirmeli öğrenme ve '
                        'yapay sinir ağlarından ayıran noktaları söylemek.'),
    ],
    giris=[
        'Klasik optimizasyonda amaç fonksiyonunun türevi ya da konveks yapısı yol gösterir: gradyanın tersine yürürüz. Pek '
        'çok gerçek problemde bu yol kapalıdır. Çözüm bir tur, bir çizelge ya da bir devre yerleşimi olabilir; amaç değeri '
        'kapalı bir formülle değil, bir simülasyon çalıştırılarak elde edilir; arama uzayı çok büyük ve engebelidir. Bu '
        'durumda elimizde yalnızca bir şey vardır: bir çözümü verince ona bir puan veren kara kutu.',
        'Evrimsel ve metasezgisel yöntemler bu kara kutuyu şu döngüyle sorgular: bir ya da birkaç aday çözümü değerlendir, '
        'iyi olanları tut, onlardan küçük değişikliklerle yeni adaylar üret, tekrarla. Dersin sorusu, bu döngünün hangi '
        'parçalarının (gösterim, seçilim, değiştirme işleçleri, durdurma ölçütü) hangi problemde işe yaradığıdır. Yöntemler '
        'en iyiyi garanti etmez; karşılığında türev, konvekslik ya da düzgünlük gibi koşullar aramaz. Bu ödünleşme, '
        'bu dersi <a href="Bolum_33_Optimizasyon.html">Optimizasyon</a> dersinden ayıran temel çizgidir.',
        ('h3', 'Keşif ve sömürü'),
        'Her arama yöntemi iki istek arasında denge kurar. <strong>Keşif</strong> (exploration) henüz bakılmamış bölgeleri '
        'denemektir; <strong>sömürü</strong> (exploitation) bulunmuş iyi bir bölgeyi inceleyip iyileştirmektir. Yalnızca '
        'keşfeden yöntem rastgele aramaya, yalnızca sömüren yöntem ilk bulduğu tepede takılmaya dönüşür. Aşağıdaki üç '
        'çekirdek fikrin hepsi bu dengeyi farklı bir düğmeyle ayarlar: genetik algoritmada mutasyon oranı ve seçilim '
        'baskısı, tavlamada sıcaklık, çok amaçlı aramada çeşitliliği koruyan kalabalık mesafesi.',
    ],
    cekirdek=[
        dict(baslik='Genetik algoritma: seçilim, çaprazlama, mutasyon', govde=[
            'Genetik algoritma (GA), bir <em>popülasyon</em> çözümü birlikte geliştirir. Her çözüm bir <em>gösterimle</em> '
            'kodlanır; en yalın gösterim ikili dizidir. Bir <em>uygunluk</em> fonksiyonu her çözüme bir puan verir. Her nesilde '
            'üç işlem yapılır: puanı yüksek olanlara daha çok çoğalma şansı veren <em>seçilim</em>, iki ebeveynin parçalarını '
            'birleştiren <em>çaprazlama</em> ve çözümü rastgele küçük bir adımla değiştiren <em>mutasyon</em>.',
            ('tanim', 'Rulet seçilimi', 'Uygunlukları <span class="m">f<sub>i</sub></span> olan bir popülasyonda '
             '<span class="m">i</span>. çözümün ebeveyn seçilme olasılığı <span class="m">p<sub>i</sub> = f<sub>i</sub> / '
             'Σ f<sub>j</sub></span> olur. Tek noktalı çaprazlamada rastgele bir kesim noktası seçilir; iki ebeveynin '
             'kesimden önceki ve sonraki parçaları çaprazlanarak iki çocuk oluşur.'),
            ('ornek', 'OneMax ile bir nesil', '<p>OneMax problemi: 8 bitlik dizide birlerin sayısını en büyütmek '
             '(uygunluk = birlerin sayısı). Dört çözümlük bir popülasyon olsun (başlangıç değerleri temsilidir):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Çözüm</th><th>Dizi</th><th>Uygunluk</th>'
             '<th>Seçilme olasılığı</th></tr></thead><tbody>'
             '<tr><td>S1</td><td>10110100</td><td>4</td><td>4/17 ≈ 0,235</td></tr>'
             '<tr><td>S2</td><td>01101101</td><td>5</td><td>5/17 ≈ 0,294</td></tr>'
             '<tr><td>S3</td><td>11100111</td><td>6</td><td>6/17 ≈ 0,353</td></tr>'
             '<tr><td>S4</td><td>00010010</td><td>2</td><td>2/17 ≈ 0,118</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Toplam ve ortalama.</strong> Toplam uygunluk <span class="m">4 + 5 + 6 + 2 = 17</span>, ortalama '
             '<span class="m">17/4 = 4,25</span>.</li>'
             '<li><strong>Seçilim.</strong> Rulet iki kez çevrilir ve ebeveyn olarak S2 ile S3 çıkar (rastgele bir sonuç; '
             'S3 en olası, S4 en az olası adaydı).</li>'
             '<li><strong>Çaprazlama.</strong> Kesim noktası 3: S2 = 011|01101, S3 = 111|00111. Çocuklar '
             '<span class="m">011|00111 = 01100111</span> (uygunluk 5) ve <span class="m">111|01101 = 11101101</span> '
             '(uygunluk 6).</li>'
             '<li><strong>Mutasyon.</strong> Birinci çocuğun 4. biti çevrilir: <span class="m">01100111 → 01110111</span>, '
             'uygunluk 6.</li></ol>'
             '<p>Çocukların uygunluğu 6 ve 6; ebeveynlerin 5 ve 6 idi, popülasyon ortalaması 4,25. Çaprazlama '
             'burada birleri yalnızca yeniden dağıttı (5 ve 6); artış mutasyondan geldi. Mutasyon, popülasyonda eksik kalan bir biti de geri '
             'kazandırabilir. Birkaç nesil sonra popülasyon hep birlere yaklaşır.</p>'),
            'Gerçek problemlerde gösterim işin kalbidir. Gezgin satıcıda çözüm bir <em>permütasyondur</em>; tek noktalı '
            'çaprazlama durakları tekrarlatır, bu yüzden sıra koruyan özel işleçler gerekir. Sürekli problemlerde çözüm '
            'gerçel vektördür ve mutasyon bir Gauss gürültüsü eklemektir. Aynı iskelet, gösterim ve işleçler '
            'değişerek hepsinde çalışır. Seçilim kuralı da değişebilir: yaygın bir seçenek olan <em>turnuvada</em> rastgele '
            'birkaç aday çekilir ve en iyisi ebeveyn olur.',
            'Aynı iskelet bir sinir ağının ağırlıklarını da arayabilir. <a href="Bolum_10_Ogrenen_Arabalar_Simulatoru.html">Öğrenen Arabalar '
            'simülatöründe</a> her çözüm 56 ağırlıktır, uygunluk ise arabanın pistte gittiği tur sayısıdır.',
            'Popülasyonla arayan başka yöntemler de vardır. <em>Sürü zekâsı</em> yöntemlerinde çözümler birbirinden bilgi '
            'alır. Karınca kolonisinde iyi yollara daha çok iz bırakılır ve sonraki karıncalar bu izleri izler. Parçacık '
            'sürüsünde (PSO) her çözüm uzayda bir hızla hareket eden bir parçacıktır; hem kendi bulduğu en iyi konuma hem '
            'sürünün bulduğu en iyi konuma doğru çekilir.',
            ('hata', '<p>Mutasyon oranını "daha çok keşif, daha iyi" diye büyük seçmek. Dizi uzunluğu '
             '<span class="m">L</span> ise yaygın başlangıç oranı <span class="m">1/L</span>\'dir: dizi başına ortalama bir '
             'bit değişir. Oran 0,5\'e çıkarsa her bit yazı tura gibi çevrilir ve çözümler ebeveynleriyle ilgisini yitirir; '
             'GA rastgele aramaya döner. Çok küçük oran ise popülasyonu çeşitsiz bırakır ve erken yakınsamaya yol açar.</p>'),
        ]),
        dict(baslik='Yerel arama ve benzetimli tavlama', govde=[
            'Yerel arama tek bir çözümle çalışır: çözümün "komşularına" bakar ve iyileşme varsa oraya geçer. '
            '<em>Tepe tırmanma</em> yalnızca iyileştiren komşuya geçer. Basit ve hızlıdır, ama bir <em>yerel en iyiye</em> '
            'ulaşınca, yani bütün komşuları daha kötü olan bir noktaya gelince durur; oysa daha iyi çözüm başka bir yerde '
            'olabilir.',
            ('ornek', 'Tepe tırmanma takılıyor', '<p>Maliyeti en küçüklemek istiyoruz. Çözüm <span class="m">x</span> '
             '0\'dan 7\'ye bir tam sayı ve komşuları <span class="m">x − 1</span>, <span class="m">x + 1</span> '
             '(değerler temsilidir):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>x</th><th>0</th><th>1</th><th>2</th>'
             '<th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr></thead><tbody>'
             '<tr><td>maliyet</td><td>5</td><td>3</td><td>4</td><td>5</td><td>2</td><td>0</td><td>1</td><td>4</td></tr>'
             '</tbody></table></div>'
             '<p><span class="m">x = 1</span>\'den başlayan tepe tırmanma komşulara bakar: maliyetler 5 ve 4, ikisi de 3\'ten '
             'kötü. Durur ve 3 maliyetli yerel en iyiyi bildirir; oysa en iyi çözüm <span class="m">x = 5</span> (maliyet 0). '
             'Oraya ulaşmak için önce maliyeti artıran adımlar atmak gerekir.</p>'),
            'Benzetimli tavlama bu adımlara olasılıkla izin verir; adını metalin ısıtılıp yavaş yavaş soğutulmasından alır. Kötüleşen bir komşuya, maliyet artışı '
            '<span class="m">Δ</span> ve sıcaklık <span class="m">T</span> olmak üzere şu kuralla geçilir:',
            ('tanim', 'Metropolis kabul kuralı', 'Komşu daha iyiyse her zaman kabul edilir. Daha kötüyse '
             '<span class="m">p = e<sup>−Δ/T</sup></span> olasılığıyla kabul edilir: bir <span class="m">u</span> sayısı '
             '[0, 1) aralığından rastgele çekilir ve <span class="m">u &lt; p</span> ise geçilir. Sıcaklık yüksekken '
             'neredeyse her adım kabul edilir (keşif), düştükçe yalnızca iyileştirenler kalır (sömürü). Sıcaklık bir '
             '<em>soğutma çizelgesiyle</em> düşürülür; en yaygını geometrik soğutmadır: '
             '<span class="m">T ← α · T</span>, <span class="m">0 &lt; α &lt; 1</span>.'),
            ('ornek', 'Kabul olasılıkları', '<p>Yukarıdaki tabloda <span class="m">x = 1</span>\'den başlıyoruz. '
             'Çıkış için önce <span class="m">x = 2</span> (Δ = 4 − 3 = 1), ardından <span class="m">x = 3</span> '
             '(Δ = 5 − 4 = 1) adımları gerekir; <span class="m">x = 4</span> maliyeti 2\'ye indirir ve oradan '
             'hep inişle <span class="m">x = 5</span>\'e varılır.</p>'
             '<ol class="nt-steps">'
             '<li><strong>T = 2.</strong> Her yokuş adımı için '
             '<span class="m">p = e<sup>−1/2</sup> ≈ 0,607</span>; iki adım birden '
             '<span class="m">0,607<sup>2</sup> = e<sup>−1</sup> ≈ 0,368</span>.</li>'
             '<li><strong>T = 0,2.</strong> Adım başına <span class="m">e<sup>−5</sup> ≈ 0,0067</span>; iki adım '
             '<span class="m">e<sup>−10</sup> ≈ 4,5 × 10<sup>−5</sup></span>. Bu kadar soğuk bir tavlama tepe '
             'tırmanmadan pek farklı değildir.</li>'
             '<li><strong>Tek bir karar.</strong> T = 2 iken Δ = 1 için <span class="m">u = 0,5</span> çekildi: '
             '<span class="m">0,5 &lt; 0,607</span> olduğundan kötü komşu kabul edilir. <span class="m">u = 0,7</span> '
             'olsaydı reddedilirdi.</li>'
             '<li><strong>Soğutma.</strong> <span class="m">T<sub>0</sub> = 10</span>, <span class="m">α = 0,9</span> '
             'ise 10 adım sonra <span class="m">T = 10 × 0,9<sup>10</sup> ≈ 3,49</span>.</li></ol>'
             '<p>Başlangıçta sıcaklık yüksek tutulduğundan yokuşlar sık aşılır; sıcaklık düştükçe arama içinde '
             'bulunduğu çukura yerleşir. Aynı Δ için kabul olasılığı sıcaklıkla 0,607\'den 0,0067\'ye düşer.</p>'),
            ('hata', '<p>Sıcaklığı çok hızlı düşürmek ya da çok düşük başlatmak. Arama daha ilk yokuşu aşamadan tepe '
             'tırmanmaya dönüşür ve ilk bulduğu çukurda kalır. Çizelge, problemin tipik Δ değerlerine göre ayarlanır: '
             'başlangıçta kötüleşen adımların büyük bölümü (örneğin yüzde 80\'i) kabul edilmeli, bitişte ise çok az '
             'kabul edilmelidir.</p>'),
        ]),
        dict(baslik='Çok amaçlı arama ve Pareto cephesi', govde=[
            'Gerçek problemlerde çoğu zaman tek amaç yoktur: maliyet ve süre, getiri ve risk, doğruluk ve model boyutu. '
            'Amaçlar çatışıyorsa "en iyi" tek bir çözüm kalmaz. Çözümler <em>üstünlük</em> ilişkisiyle karşılaştırılır.',
            ('tanim', 'Pareto üstünlüğü', 'Bütün amaçların en küçüklendiğini varsayalım. A çözümü B\'ye <strong>üstündür</strong> '
             'eğer A hiçbir amaçta B\'den kötü değilse ve en az birinde daha iyiyse. Hiçbir çözümün kendisine üstün '
             'gelemediği çözümlere <strong>baskın olmayan</strong> çözümler denir; bunların amaç uzayındaki kümesi '
             '<em>Pareto cephesidir</em>.'),
            ('ornek', 'Cepheyi bulmak', '<p>Altı rota adayının (maliyet, süre) değerleri var; ikisini de küçültmek '
             'istiyoruz (değerler temsilidir): A (2, 9), B (4, 6), C (5, 7), D (6, 3), E (8, 4), F (9, 1).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Üstünlükler.</strong> B, C\'ye üstündür (4 ≤ 5 ve 6 ≤ 7). D, E\'ye üstündür (6 ≤ 8 ve 3 ≤ 4). '
             'Başka üstünlük yoktur.</li>'
             '<li><strong>Cephe.</strong> Baskın olmayanlar A, B, D ve F\'dir. C ve E ikinci cepheyi oluşturur.</li>'
             '<li><strong>Ağırlıklı toplam.</strong> Eşit ağırlıkla (0,5 · maliyet + 0,5 · süre) değerler A 5,5; B 5; C 6; '
             'D 4,5; E 6; F 5 çıkar. Tek amaçlı arama yalnızca D\'yi döndürür; A, B ve F de iyi ödünleşmeler olduğu hâlde '
             'görünmez olur.</li>'
             '<li><strong>Kalabalık mesafesi (NSGA-II).</strong> Cephedeki çözümler birinci amaca göre sıralanır: A, B, D, F. '
             'Uçlara (A ve F) sonsuz değer verilir. Her iç çözüm için iki komşusunun farkı amaç aralığına bölünerek '
             'toplanır (aralıklar: maliyet 9 − 2 = 7, süre 9 − 1 = 8). B için '
             '<span class="m">(6 − 2)/7 + (9 − 3)/8 ≈ 0,571 + 0,750 = 1,321</span>; D için '
             '<span class="m">(9 − 4)/7 + (6 − 1)/8 ≈ 0,714 + 0,625 = 1,339</span>.</li></ol>'
             '<p>NSGA-II önce hangi cephede olduğuna, aynı cephede ise kalabalık mesafesi büyük olana bakar: böylece hem '
             'cepheye yaklaşılır hem de cephe boyunca çeşitlilik korunur. Burada D, B\'den biraz daha "yalnız" olduğu için '
             'tercih edilir.</p>'),
            'Çok amaçlı arama çıktı olarak tek çözüm değil bir çözüm kümesi verir; karar verici ödünleşmeyi bu kümeden, '
            'kendi önceliklerine göre seçer. Portföy seçiminde bu, getiri-risk eğrisidir; hiperparametre aramada '
            'doğruluk-gecikme eğrisidir.',
            ('hata', '<p>Amaçları ağırlıklarla tek sayıya indirip sonucu "optimum" saymak. Ağırlık seçimi cevabı baştan '
             'belirler ve ağırlıklı toplam, cephenin konveks olmayan bölgelerindeki çözümleri hiçbir ağırlıkla bulamaz. Önce cepheyi '
             'çıkarıp sonra seçmek, tercihleri açık eder.</p>'),
        ]),
    ],
    ozet=[
        'Evrimsel ve metasezgisel yöntemler türevsiz, garantisiz ama geniş uygulanabilir bir "dene, seç, değiştir" döngüsüyle '
        'arama yapar; problem bir gösterim ve bir uygunluk fonksiyonuyla tanımlanır.',
        'Genetik algoritmada seçilim iyi çözümlere çoğalma şansı verir, çaprazlama ebeveynleri birleştirir, mutasyon çeşitlilik '
        'katar; gösterim probleme göre seçilir.',
        'Tepe tırmanma yerel en iyide takılır; benzetimli tavlama kötüleşen adımı <span class="m">e<sup>−Δ/T</sup></span> '
        'olasılığıyla kabul ederek bunu aşar ve sıcaklıkla keşif-sömürü dengesini ayarlar.',
        'Çok amaçlı problemde tek en iyi yoktur; üstünlük ilişkisi Pareto cephesini verir, NSGA-II cepheye yaklaşırken '
        'çeşitliliği kalabalık mesafesiyle korur.',
        'Karşılaştırmalar aynı değerlendirme bütçesiyle ve çok koşuyla yapılır; türev varken gradyan yöntemleri genellikle '
        'daha az değerlendirmeyle sonuca ulaşır.',
    ],
    sorular=[
        ('Üç çözümün uygunluğu 3, 1 ve 6. Rulet seçilimiyle her birinin seçilme olasılığı nedir? 100 ebeveyn seçilirse '
         'en iyi çözümden kaç kopya beklenir?',
         'Toplam <span class="m">3 + 1 + 6 = 10</span>. Olasılıklar 0,3; 0,1 ve 0,6. 100 seçimde en iyi çözümden beklenen '
         'kopya sayısı <span class="m">100 × 0,6 = 60</span>.'),
        ('Ebeveynler 110011 ve 001100, kesim noktası 2 (ikinci bitten sonra). Tek noktalı çaprazlamanın çocuklarını '
         'yazın; uygunluk birlerin sayısı ise değerlerini söyleyin.',
         'Çocuk 1 = ilk ebeveynin ilk 2 biti + ikincinin kalanı = <span class="m">11|1100 = 111100</span> (uygunluk 4). '
         'Çocuk 2 = <span class="m">00|0011 = 000011</span> (uygunluk 2). Ebeveynlerin uygunluğu 4 ve 2 idi; toplam '
         'değişmedi, birler ebeveynler arasında yeniden dağıtıldı.'),
        ('Benzetimli tavlamada maliyet artışı Δ = 3 olan kötü bir komşuya T = 1,5 ve T = 0,5 iken geçme olasılığı '
         'nedir? <span class="m">u = 0,2</span> çekilirse her iki durumda sonuç ne olur?',
         '<span class="m">T = 1,5</span>: <span class="m">e<sup>−3/1,5</sup> = e<sup>−2</sup> ≈ 0,135</span>. '
         '<span class="m">T = 0,5</span>: <span class="m">e<sup>−6</sup> ≈ 0,0025</span>. '
         '<span class="m">u = 0,2</span> her iki olasılıktan da büyüktür (0,2 &gt; 0,135 ve 0,2 &gt; 0,0025), bu yüzden '
         'iki durumda da komşu reddedilir.'),
        ('Maliyet ve süre küçültülürken şu adaylar var: (3, 5), (4, 4), (5, 6), (2, 8). Hangileri Pareto cephesindedir?',
         '(5, 6) cephede değildir: hem (3, 5) hem (4, 4) ona üstündür (3 &lt; 5 ve 5 &lt; 6; 4 &lt; 5 ve 4 &lt; 6). Kalan '
         'üç çözüm arasında üstünlük yoktur: (3, 5) ile (4, 4) birinde '
         'iyi, diğerinde kötüdür; (2, 8) maliyette en iyidir. Cephe: (3, 5), (4, 4) ve (2, 8).'),
        ('Parçacık sürüsü optimizasyonunda (PSO) bir parçacığın konumu <span class="m">x = 2</span>, hızı '
         '<span class="m">v = 1</span>, kendi en iyi konumu <span class="m">p = 3</span>, sürünün en iyisi '
         '<span class="m">g = 5</span>. Atalet, yani eski hızın korunan payı, <span class="m">w = 0,5</span>; çekim '
         'katsayıları <span class="m">c<sub>1</sub> = c<sub>2</sub> '
         '= 1</span>, rastgele sayılar <span class="m">r<sub>1</sub> = 0,4</span> ve <span class="m">r<sub>2</sub> = 0,5</span> '
         'ise yeni hız ve konum nedir? Güncelleme: <span class="m">v ← w·v + c<sub>1</sub>r<sub>1</sub>(p − x) + '
         'c<sub>2</sub>r<sub>2</sub>(g − x)</span>, <span class="m">x ← x + v</span>.',
         '<span class="m">v = 0,5·1 + 1·0,4·(3 − 2) + 1·0,5·(5 − 2) = 0,5 + 0,4 + 1,5 = 2,4</span>. '
         '<span class="m">x = 2 + 2,4 = 4,4</span>. Parçacık hem kendi hatırladığı iyi yere hem de sürünün en iyisine '
         'doğru çekiliyor.'),
        ('Bir simülasyon bir çözümü 0,2 saniyede değerlendiriyor. Popülasyon 40, nesil sayısı 250 ve başlangıç '
         'popülasyonunun değerlendirmesi göz ardı ediliyorsa koşu kaç değerlendirme ve ne kadar süre tutar? 8 çekirdekte '
         'paralel değerlendirme süreyi ne yapar? Yeni bir yöntemi bununla karşılaştırırken neye dikkat edilmeli?',
         'Değerlendirme sayısı <span class="m">40 × 250 = 10 000</span>; süre <span class="m">10 000 × 0,2 = 2000 s ≈ 33,3 '
         'dakika</span>. 8 çekirdekte, işler eşit dağılırsa yaklaşık <span class="m">2000/8 = 250 s ≈ 4,2 dakika</span>. '
         'Karşılaştırmada her yönteme aynı değerlendirme bütçesi (10 000) verilmeli ve rastgelelik nedeniyle her '
         'yöntem birçok bağımsız koşuyla, ortalama ve yayılımıyla raporlanmalıdır.'),
    ],
    ileri=[
        'A. E. Eiben ve J. E. Smith, <em>Introduction to Evolutionary Computing</em> (2. baskı, 2015): genetik algoritma, '
        'evrim stratejileri ve çok amaçlı aramayı tek bir düzenli çerçevede öğretir.',
        'E.-G. Talbi, <em>Metaheuristics: From Design to Implementation</em> (2009): yerel arama, tavlama ve popülasyon '
        'yöntemlerini tasarım ve uygulama açısından karşılaştırır.',
        'S. Luke, <em>Essentials of Metaheuristics</em> (2. baskı, 2013): kısa bir kitap; algoritmaları sözde kodla verir.',
    ],
)
