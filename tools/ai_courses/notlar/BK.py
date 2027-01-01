# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 34 ders notu, Bilgi Kuramı: entropi ve KL ıraksaması, Huffman kodu ve sıkıştırma sınırı, kanal kapasitesi, çözümlü örnekler.',
    lead=('"Yirmi soru" oyununda 1 ile 1 000 000 arasındaki bir sayıyı, her seferinde adayları ikiye bölen sorularla en çok yirmi adımda buluruz; '
          'sorularımız adayları bölmüyorsa aynı işi çok daha uzun sürede yaparız. Bir mesajı öğrenmek belirsizliği '
          'azaltmaktır ve bu azalma sayılabilir. Bilgi kuramı bu fikri olasılıkla ölçer: bir olay ne kadar beklenmedikse '
          'o kadar çok bilgi taşır. Bu not dersi tanıtır ve üç çekirdek fikrini, yani entropiyi, sıkıştırma sınırını ve '
          'kanal kapasitesini, küçük ve elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Bilgi ölçüsü', 'Bir olayın bilgisini ve bir kaynağın entropisini bit cinsinden hesaplamak; entropinin en '
                         'büyük ve en küçük olduğu durumları söylemek.'),
        ('Dağılım karşılaştırma', 'İki dağılım için KL ıraksamasını ve çapraz entropiyi hesaplamak; ıraksamanın '
                                  'simetrik olmadığını göstermek.'),
        ('Sıkıştırma', 'Bir kaynak için Huffman kodunu kurmak, ortalama uzunluğu entropiyle karşılaştırmak ve '
                       'sıkıştırmanın neden bir alt sınırı olduğunu açıklamak.'),
        ('Kanal', 'İkili simetrik kanalın kapasitesini hesaplamak ve tekrar koduyla hata olasılığını bulmak.'),
        ('Dersin yeri', 'Bilgi kuramını olasılık, sinyal işleme, makine öğrenmesi ve üretken modellerle bağlayan '
                        'ölçüleri ve bu derslerden ayrıldığı noktaları söylemek.'),
    ],
    giris=[
        'Bir mesajın "ne kadar bilgi" taşıdığı sorusu ilk bakışta anlamla ilgili görünür; oysa mühendisin işi anlamı '
        'değil, mesajı doğru ve ekonomik biçimde taşımaktır. Shannon\'ın büyük adımı, bilgiyi anlamdan ayırıp '
        'olasılığa bağlamaktı. Yağmurun nadir yağdığı bir çöl kentinde "yağmur yağıyor" mesajı, her gün yağmurlu bir '
        'kentteki aynı mesajdan daha çok bilgi taşır, çünkü daha az beklenir. Bu fikirden iki soru çıkar: bir '
        'kaynaktan gelen mesajlar en çok ne kadar kısaltılabilir ve gürültülü bir hattan ne hızla güvenle '
        'gönderilebilir?',
        'İki sorunun cevabı da birer <em>sınırdır</em> ve ders hem bu sınırların nasıl kurulduğunu hem de '
        'pratikte onlara nasıl yaklaşıldığını gösterir. Veri, entropisinin altına kayıpsız sıkıştırılamaz; kanalın kapasitesinin altındaki '
        'hızlarda ise hata olasılığı istenildiği kadar küçültülebilir. Bu iki sonuç hem sıkıştırma programlarının '
        'hem de mobil ağlardaki hata düzelten kodların kuramsal çerçevesidir.',
        ('h3', 'Bit nedir?'),
        'Bit, eşit olası iki sonuçtan birini öğrenmenin bilgisidir. Hilesiz bir yazı-tura sonucu 1 bit, hilesiz bir '
        'zar sonucu <span class="m">log<sub>2</sub> 6 ≈ 2,585</span> bit taşır. Genel olarak olasılığı '
        '<span class="m">p</span> olan bir olayın bilgisi <span class="m">log<sub>2</sub>(1/p)</span> bittir. '
        'Logaritma tabanı 2 yerine <span class="m">e</span> seçilirse birim "nat" olur; makine öğrenmesi yazılımları '
        'çoğunlukla doğal logaritma kullanır, kuram aynıdır.',
    ],
    cekirdek=[
        dict(baslik='Entropi, çapraz entropi ve KL ıraksaması', govde=[
            'Mesaj üreten şeye <em>kaynak</em>, ürettiği harf, bit ya da piksel gibi birimlere <em>sembol</em> denir. Bir '
            'kaynak sembolleri belirli olasılıklarla üretiyorsa, sembol başına ortalama bilgiye <em>entropi</em> denir. '
            'Her sembolün bilgisi <span class="m">log<sub>2</sub>(1/p)</span> bit olduğundan entropi bu değerlerin '
            'olasılıklarla ağırlıklı ortalamasıdır.',
            ('tanim', 'Entropi', '<span class="m">H(p) = −Σ p<sub>i</sub> log<sub>2</sub> p<sub>i</sub></span> bit. '
             'Tüm semboller eşit olasıyken en büyüktür (<span class="m">log<sub>2</sub> n</span>); sonuç kesinse '
             'sıfırdır.'),
            ('ornek', 'İki kaynağın entropisi', '<p>Birinci kaynak <span class="m">p = (1/2, 1/4, 1/8, 1/8)</span> '
             'olasılıklarıyla dört sembol üretiyor. İkincisi hileli bir yazı-turadır: yazı olasılığı 0,9, tura 0,1.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Bilgiler.</strong> Birinci kaynakta semboller sırasıyla 1, 2, 3 ve 3 bit taşır '
             '(<span class="m">log<sub>2</sub> 2, log<sub>2</sub> 4, log<sub>2</sub> 8</span>).</li>'
             '<li><strong>Ortalama.</strong> <span class="m">H = 0,5·1 + 0,25·2 + 0,125·3 + 0,125·3 = 1,75</span> '
             'bit. Dört sembol eşit olası olsaydı 2 bit olurdu.</li>'
             '<li><strong>Hileli yazı-tura.</strong> Yazı <span class="m">log<sub>2</sub>(1/0,9) ≈ 0,152</span> bit, '
             'tura <span class="m">log<sub>2</sub> 10 ≈ 3,322</span> bit taşır.</li>'
             '<li><strong>Ortalama.</strong> <span class="m">H = 0,9·0,152 + 0,1·3,322 ≈ 0,469</span> bit; '
             'hilesiz paranın 1 bitinden çok küçük.</li></ol>'
             '<p>Sonuç beklenene yakınsa sürpriz azdır: yazının çoğu zaman geldiği bir dünyada her atış '
             'yarım bitten az bilgi taşır.</p>'),
            ('h3', 'İki dağılımı karşılaştırmak'),
            'Gerçek dağılım <span class="m">p</span> iken mesajları yanlışlıkla <span class="m">q</span> dağılımına '
            'göre kurulmuş bir kodla yazarsak sembol başına ortalama <em>çapraz entropi</em> '
            '<span class="m">H(p, q) = −Σ p<sub>i</sub> log<sub>2</sub> q<sub>i</sub></span> bit öderiz. Fazladan '
            'ödenen miktar <em>KL ıraksamasıdır</em>: '
            '<span class="m">D(p‖q) = H(p, q) − H(p) = Σ p<sub>i</sub> log<sub>2</sub>(p<sub>i</sub>/q<sub>i</sub>)</span> '
            '(KL(p‖q) diye de yazılır). Hiçbir zaman negatif olmaz ve yalnızca <span class="m">p = q</span> iken sıfırdır.',
            ('ornek', 'KL ıraksaması simetrik değildir', '<p>Hilesiz para <span class="m">p = (0,5; 0,5)</span> '
             've yanlış model <span class="m">q = (0,9; 0,1)</span> olsun.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Çapraz entropi.</strong> <span class="m">H(p, q) = −0,5 log<sub>2</sub> 0,9 − 0,5 '
             'log<sub>2</sub> 0,1 ≈ 0,5·0,152 + 0,5·3,322 ≈ 1,737</span> bit.</li>'
             '<li><strong>Iraksama.</strong> <span class="m">D(p‖q) = 1,737 − 1 ≈ 0,737</span> bit: yanlış modelle '
             'her sembolde 0,737 bit fazla öderiz.</li>'
             '<li><strong>Ters yön.</strong> <span class="m">D(q‖p) = 0,9 log<sub>2</sub>(0,9/0,5) + 0,1 '
             'log<sub>2</sub>(0,1/0,5) ≈ 0,9·0,848 − 0,1·2,322 ≈ 0,531</span> bit.</li></ol>'
             '<p>İki yön farklı sonuç verir, bu yüzden KL ıraksaması bir uzaklık değildir. Sınıflandırmada gerçek '
             'dağılım tek bir sınıfta 1 olan bir vektörse çapraz entropi, modelin doğru sınıfa verdiği '
             '<span class="m">q</span> olasılığı için <span class="m">−log q</span> değerine iner: makine öğrenmesindeki "çapraz entropi kaybı" budur.</p>'),
            ('hata', '<p>Entropiyi mesajın "anlamlı" olmasıyla karıştırmak. Entropi yalnızca olasılık dağılımına '
             'bağlıdır: rastgele karakterlerden oluşan bir metin, anlamlı bir metinden daha yüksek entropiye sahiptir '
             've bu yüzden daha az sıkışır.</p>'),
        ]),
        dict(baslik='Kaynak kodlama: Huffman kodu ve sıkıştırma sınırı', govde=[
            'Semboller ikili dizilerle kodlanacaksa sık görülene kısa, nadir görülene uzun bir kod vermek ortalama '
            'uzunluğu küçültür. Hiçbir kod sözcüğü ötekinin başlangıcı olmayan koda <em>önek kodu</em> denir; böyle '
            'bir kod ayırıcı işaret gerektirmeden tek anlamlı çözülür. Önek kodlarının sözcük uzunlukları '
            '<span class="m">l<sub>i</sub></span> için <span class="m">Σ 2<sup>−l<sub>i</sub></sup> ≤ 1</span> '
            '(Kraft eşitsizliği) sağlanır ve ortalama uzunluk entropiden küçük olamaz.',
            ('tanim', 'Kaynak kodlama teoremi', 'Bir kaynağı kayıpsız kodlayan herhangi bir önek kodunun sembol başına '
             'ortalama uzunluğu <span class="m">L ≥ H</span> bittir; en iyi önek kodu için '
             '<span class="m">H ≤ L &lt; H + 1</span>.'),
            'Huffman algoritması bu en iyi önek kodunu açgözlü bir yöntemle kurar: en küçük iki olasılığı birleştir, '
            'toplamı yeniden listeye koy ve tek düğüm kalana dek sürdür. Birleştirmeler bir ağaç çizer; kökten bir '
            'sembole giden yolun dalları kod sözcüğünü verir.',
            ('ornek', 'Dört sembol için Huffman kodu', '<p>Semboller A, B, C, D; olasılıkları '
             '<span class="m">0,4; 0,3; 0,2; 0,1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Birleştir.</strong> En küçükler 0,2 ve 0,1: toplam 0,3. Liste artık 0,4; 0,3; 0,3.</li>'
             '<li><strong>Yeniden birleştir.</strong> İki 0,3 birleşir: 0,6. Liste 0,4; 0,6.</li>'
             '<li><strong>Son birleştirme.</strong> 0,4 ve 0,6 köke bağlanır.</li>'
             '<li><strong>Uzunluklar.</strong> A kökün hemen altında, uzunluk 1 (kod 0); B uzunluk 2 (10); C ve D '
             'uzunluk 3 (110, 111). Kraft toplamı <span class="m">1/2 + 1/4 + 1/8 + 1/8 = 1</span>.</li>'
             '<li><strong>Ortalama uzunluk.</strong> <span class="m">L = 0,4·1 + 0,3·2 + 0,2·3 + 0,1·3 = 1,9</span> '
             'bit. Entropi <span class="m">H ≈ 1,846</span> bit; sabit uzunluklu kodda ise 2 bit gerekirdi.</li></ol>'
             '<p>Huffman kodu entropiye 0,054 bit kadar yaklaştı, ama ondan aşağı inemez.</p>'),
            'Huffman kodu bir sembolü en az 1 bitle yazar. Bu yüzden entropisi çok küçük kaynaklarda boşa harcama '
            'oranı büyür. Çare, sembolleri gruplar hâlinde kodlamaktır; bütün mesajı tek bir sayıyla yazan '
            'aritmetik kodlama bu fikri sınırına götürür.',
            ('ornek', 'Gruplamanın kazancı', '<p>İki sembollü bir kaynakta olasılıklar 0,9 ve 0,1; entropi 0,469 bit. '
             'Tek tek kodlayınca Huffman 1 bit verir. Şimdi sembolleri ikişer ikişer gruplayalım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Çift olasılıkları.</strong> AA: 0,81; AB: 0,09; BA: 0,09; BB: 0,01.</li>'
             '<li><strong>Huffman.</strong> 0,01 ve 0,09 birleşir (0,10); sonra 0,09 ile 0,10 (0,19); son olarak '
             '0,81 ile 0,19. Uzunluklar 1, 2, 3, 3.</li>'
             '<li><strong>Ortalama.</strong> <span class="m">0,81·1 + 0,09·2 + 0,09·3 + 0,01·3 = 1,29</span> bit '
             'çift başına, yani sembol başına <span class="m">0,645</span> bit.</li></ol>'
             '<p>1 bitten 0,645 bite indik; üçerli ya da daha uzun gruplarla değer 0,469\'a yaklaşır.</p>'),
        ]),
        dict(baslik='Gürültülü kanal ve kanal kapasitesi', govde=[
            'Sıkıştırma kaynağın artıklığını (tahmin edilebilen, yinelenen kısmını) atar; iletimde ise tersine, hatalara '
            'karşı bilerek artıklık eklenir. '
            'En basit gürültülü kanal <em>ikili simetrik kanaldır</em> (BSC): gönderilen her bit, bağımsız olarak, '
            '<span class="m">p</span> olasılığıyla ters çevrilir. Alıcı hangi bitin bozulduğunu '
            'bilmez; yalnızca ortalama ne kadarının bozulduğunu bilir.',
            ('tanim', 'Kanal kapasitesi', 'Kanal kullanımı başına güvenle iletilebilecek en yüksek bit sayısıdır: '
             '<span class="m">C = max I(X; Y)</span>, burada <span class="m">I(X; Y) = H(Y) − H(Y | X)</span> '
             'girişin çıkış hakkında taşıdığı ortak bilgidir; en büyük değer, girişin bütün olasılık dağılımları arasında '
             'aranır. <span class="m">H(Y | X)</span>, <span class="m">X</span> bilindiğinde <span class="m">Y</span>\'de '
             'kalan ortalama belirsizliktir. Aynı ölçü ortak entropiyle de yazılır: '
             '<span class="m">I(X; Y) = H(X) + H(Y) − H(X, Y)</span>. BSC için <span class="m">C = 1 − H(p)</span>; burada '
             '<span class="m">H(p)</span>, yazı olasılığı <span class="m">p</span> olan paranın entropisidir.'),
            'Bir kodun <em>hızı</em> <span class="m">R</span>, kanaldan geçen bit başına taşınan mesaj bitidir: her mesaj '
            'bitini üç kez gönderen kodun hızı 1/3\'tür. Kanal kodlama teoremi iki yönlü bir söz verir: hızı <span class="m">R &lt; C</span> olan bir kod '
            'ailesinde hata olasılığı blok uzatılarak istenildiği kadar küçültülebilir; <span class="m">R &gt; C</span> '
            'iken bu hiçbir kodla mümkün değildir. Teorem yöntemi söylemez, yalnızca sınırı çizer; Hamming, LDPC '
            '(düşük yoğunluklu eşlik denetimi), turbo ve polar kodlar bu sınıra yaklaşma çabasıdır.',
            ('ornek', 'BSC kapasitesi ve tekrar kodu', '<p>Kanal <span class="m">p = 0,1</span> olasılıkla bit '
             'çeviriyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kapasite.</strong> <span class="m">H(0,1) ≈ 0,469</span>, yani '
             '<span class="m">C = 1 − 0,469 ≈ 0,531</span> bit/kullanım. Kanal bitlerin %10\'unu bozsa da '
             'güvenle iletilebilecek en çok bilgi budur.</li>'
             '<li><strong>Tekrar kodu.</strong> Her biti üç kez gönderelim (hız 1/3) ve çoğunluğa göre çözelim. '
             'Çözüm yalnızca üç bitten en az ikisi bozulmuşsa yanlıştır.</li>'
             '<li><strong>Hata olasılığı.</strong> <span class="m">3p<sup>2</sup>(1 − p) + p<sup>3</sup> = '
             '3·0,01·0,9 + 0,001 = 0,028</span>. Hata %10\'dan %2,8\'e düştü.</li>'
             '<li><strong>Beş tekrar.</strong> Beş bitten en az üçü bozulursa yanlış: '
             '<span class="m">10p<sup>3</sup>(1 − p)<sup>2</sup> + 5p<sup>4</sup>(1 − p) + p<sup>5</sup> '
             '= 0,0081 + 0,00045 + 0,00001 ≈ 0,0086</span>; hız 1/5.</li></ol>'
             '<p>Tekrar kodu hatayı küçültür ama hızı da düşürür: hata sıfıra giderken hız da sıfıra gider. '
             'Shannon\'ın kanıtı, hızı 0,531\'in altında sabit tutarken de hatanın sıfıra götürülebileceğini söyler; '
             'uzun bloklu LDPC ve polar kodlar buna yaklaşır.</p>'),
            ('hata', '<p>"Hız kapasiteden küçükse hata olmaz" sanmak. Teorem, hata olasılığının blok uzunluğu '
             'arttıkça istenildiği kadar küçüleceğini söyler; kısa bloklarda hata sıfır olmaz ve kodlama/çözme '
             'gecikmesi artar. Hız kapasiteden büyükse ise hata olasılığı sıfıra yaklaştırılamaz.</p>'),
        ]),
    ],
    ozet=[
        'Olasılığı p olan olayın bilgisi log<sub>2</sub>(1/p) bittir; entropi bu bilginin ortalamasıdır ve dağılım '
        'eşit olduğunda en büyüktür.',
        'Çapraz entropi, yanlış dağılımla kodlamanın maliyetidir; KL ıraksaması entropinin üstünde ödenen fazladan bittir, simetrik değildir ve '
        'sınıflandırma kaybının temelidir.',
        'Kayıpsız önek kodunun ortalama uzunluğu entropiden küçük olamaz; Huffman kodu en iyi önek kodudur ve entropiyi '
        '1 bitten az aşar; gruplama farkı daha da kapatır.',
        'İkili simetrik kanalın kapasitesi 1 − H(p) bittir; hızı kapasiteden küçük kodlarla hata istenildiği kadar '
        'küçültülebilir.',
        'Bilgi kuramı olasılık, sıkıştırma ve makine öğrenmesi kayıpları için ortak bir dil verir; sınırları '
        'çizer, yöntemleri başka dersler geliştirir.',
    ],
    sorular=[
        ('Altı yüzlü hilesiz bir zarın entropisi kaç bittir? Olasılıkları <span class="m">(1/2, 1/4, 1/8, 1/16, 1/32, '
         '1/32)</span> olan hileli bir zarın entropisi kaçtır?',
         'Hilesiz zar: <span class="m">log<sub>2</sub> 6 ≈ 2,585</span> bit. Hileli zar: '
         '<span class="m">0,5·1 + 0,25·2 + 0,125·3 + 0,0625·4 + 2·(0,03125·5) = 0,5 + 0,5 + 0,375 + 0,25 + 0,3125 '
         '= 1,9375</span> bit; hile entropiyi düşürür.'),
        ('İki ikili değişken için ortak dağılım <span class="m">p(0,0) = p(1,1) = 0,4</span>, '
         '<span class="m">p(0,1) = p(1,0) = 0,1</span>. Ortak bilgi <span class="m">I(X; Y)</span> kaçtır?',
         '<span class="m">X</span>\'in ve <span class="m">Y</span>\'nin tek başına dağılımı (kenar dağılımı) (0,5; 0,5) '
         'olduğundan <span class="m">H(X) = H(Y) = 1</span>. Ortak entropi '
         '<span class="m">H(X, Y) = −2·0,4 log<sub>2</sub> 0,4 − 2·0,1 log<sub>2</sub> 0,1 ≈ 1,0575 + 0,6644 = 1,722</span>. '
         '<span class="m">I = 1 + 1 − 1,722 ≈ 0,278</span> bit (bu değer, hata olasılığı 0,2 olan BSC\'nin '
         'kapasitesiyle aynıdır).'),
        ('Olasılıkları <span class="m">0,5; 0,25; 0,125; 0,125</span> olan dört sembol için Huffman kodunu kurun ve '
         'ortalama uzunluğu entropiyle karşılaştırın.',
         '0,125 ile 0,125 birleşir (0,25); sonra 0,25 ile 0,25 (0,5); son olarak 0,5 ile 0,5. Uzunluklar 1, 2, 3, 3. '
         '<span class="m">L = 0,5 + 0,5 + 0,375 + 0,375 = 1,75</span> bit; entropi de 1,75. Olasılıklar 2\'nin '
         'negatif kuvveti olduğundan Huffman entropiye tam ulaşır.'),
        ('Bir BSC\'de bit çevirme olasılığı 0,2 ise kapasite kaçtır? 0,4 bit/kullanım hızıyla hata olasılığı sıfıra '
         'indirilebilir mi?',
         '<span class="m">H(0,2) ≈ 0,722</span>; <span class="m">C = 1 − 0,722 ≈ 0,278</span> bit/kullanım. Hız '
         '0,4 kapasiteyi aştığı için indirilemez; ancak 0,278\'in altındaki hızlarda mümkündür.'),
        ('Bir sınıflandırıcı doğru sınıfa 0,7, öteki iki sınıfa 0,2 ve 0,1 olasılığı veriyor. Gerçek sınıf birincidir. '
         'Çapraz entropi kaybı bit ve nat olarak kaçtır? Doğru sınıfa 0,1 verseydi kayıp ne olurdu?',
         'Gerçek dağılım (1, 0, 0) olduğundan kayıp <span class="m">−log(0,7)</span>: '
         '<span class="m">log<sub>2</sub>(1/0,7) ≈ 0,515</span> bit, <span class="m">ln(1/0,7) ≈ 0,357</span> nat. '
         '0,1 verseydi <span class="m">log<sub>2</sub> 10 ≈ 3,322</span> bit olurdu: güvenle yanılmak pahalıdır.'),
        ('Bir arkadaşınız her 1000 bitlik dosyayı en çok 999 bite sıkıştıran bir program yazdığını söylüyor. Bu '
         'mümkün müdür?',
         'Hayır. 1000 bitlik <span class="m">2<sup>1000</sup></span> farklı dosya vardır; 999 bit ve daha kısa '
         'diziler en çok <span class="m">2<sup>1000</sup> − 1</span> tanedir. Güvercin yuvası ilkesine göre iki dosya '
         'aynı çıktıya gider ve kayıpsız çözme olanaksızlaşır. Kaynak kodlama teoremi aynı sonucu olasılıkla söyler.'),
    ],
    ileri=[
        'T. M. Cover ve J. A. Thomas, <em>Elements of Information Theory</em> (2. baskı, 2006): entropiden kanal '
        'kapasitesine kadar bu notun bütün konularını kanıtlarıyla anlatan standart ders kitabı.',
        'D. J. C. MacKay, <em>Information Theory, Inference, and Learning Algorithms</em> (2003): bilgi kuramını '
        'makine öğrenmesi ve çıkarımla birlikte, sezgisel örneklerle ve alıştırmalarla işler.',
        'C. E. Shannon, "A Mathematical Theory of Communication" (1948): alanı kuran makale; entropi ve kanal '
        'kapasitesi ilk kez burada tanımlandı.',
    ],
)
