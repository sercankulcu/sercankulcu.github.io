# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 16 ders notu, Sayısal Sinyal İşleme: örnekleme ve örtüşme, evrişim ve süzgeç, ayrık Fourier dönüşümü ve FFT, çözümlü örnekler.',
    lead=('Bir telefonun mikrofonu sesi saniyede binlerce sayıya çevirir; bir EKG bandı kalp atışını yine sayı dizisi '
          'olarak kaydeder. Bu sayıların arasında uğultu, titreşim ve gürültü vardır ve onları ayıklamak için bir şey '
          'öğrenmemiz gerekmez: kesin kurallar yeter. Sayısal sinyal işleme, sayı dizisi hâline gelmiş sinyalin nasıl '
          'ölçüleceğini, süzüleceğini ve frekanslarına ayrılacağını gösteren derstir. Bu not dersi tanıtır ve üç çekirdek '
          'fikri küçük, elle hesaplanabilen örneklerle işler.'),
    ciktilar=[
        ('Örnekleme', 'Bir sinyal için yeterli örnekleme hızını belirlemek ve örtüşmenin hangi frekansta görüneceğini '
                      'hesaplamak.'),
        ('Evrişim', 'İki kısa diziyi elle evriştirmek ve sonucu bir sistemin girdiye yanıtı olarak yorumlamak.'),
        ('Süzgeç', 'Basit bir FIR süzgecin hangi frekansları geçirip hangilerini bastırdığını frekans yanıtından '
                   'söylemek.'),
        ('Fourier dönüşümü', 'Dört noktalı bir DFT\'yi elle hesaplamak ve FFT\'nin neden gerektiğini işlem sayısıyla '
                             'göstermek.'),
        ('Dersin yeri', 'Sinyal işlemeyi görüntü işleme, konuşma tanıma, zaman serisi analizi ve bilgi kuramından '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Doğadaki sinyaller süreklidir: ses basıncı, gerilim, sıcaklık her an bir değer alır. Bilgisayar ise yalnız sayı '
        'dizisi saklayabilir. Ders önce şu soruyla başlar: sürekli bir sinyali belirli aralıklarla ölçersek bilgi kaybeder '
        'miyiz? Cevap şaşırtıcıdır: sinyalin içerdiği en yüksek frekansın iki katından hızlı örneklersek hiçbir şey '
        'kaybetmeyiz; daha yavaş örneklersek de kayıp, sinyalin sessizce başka bir sinyale dönüşmesi biçiminde olur.',
        'İkinci soru şudur: elimizde bir sayı dizisi varsa onunla ne yapabiliriz? Dizinin bir kısmını silmek, bir kısmını '
        'yumuşatmak, yalnız belli titreşimleri ayırmak isteriz. Doğrusal ve zamanla değişmeyen sistemler için bu işlerin '
        'hepsi tek bir işleme, evrişime, indirgenir. Evrişimin kuralı bir kez bilindiğinde süzgeç yazmak, yankı eklemek ya '
        'da gürültü azaltmak aynı çerçevede yapılır.',
        ('h3', 'İki dilde bakmak: zaman ve frekans'),
        'Aynı sinyale iki gözle bakılabilir. Zaman gözüyle sinyal, sırayla gelen sayılardır. Frekans gözüyle sinyal, '
        'farklı hızlarda titreşen sinüslerin toplamıdır ve her sinüsün bir genliği vardır. Fourier dönüşümü bu iki bakış '
        'arasındaki köprüdür. Bazı sorular bir dilde zordur, öbüründe kolaydır: 50 Hz uğultuyu zamanda ayıklamak güçtür, '
        'frekansta ise yalnız tek bir çizgiyi silmek yeter. Dersin büyük kısmı bu iki dil arasında gidip gelmeyi öğretir. '
        'Aynı araçlar iki boyuta taşınınca <a href="Bolum_17_Goruntu_Isleme.html">Görüntü İşleme</a>, dil modelleriyle '
        'birleşince <a href="Bolum_19_Konusma_ve_Ses_Isleme.html">Konuşma ve Ses İşleme</a> olur.',
    ],
    cekirdek=[
        dict(baslik='Örnekleme ve örtüşme', govde=[
            'Sürekli bir sinyali <span class="m">T<sub>s</sub></span> saniyede bir ölçersek örnekleme hızımız '
            '<span class="m">f<sub>s</sub> = 1/T<sub>s</sub></span> olur. Sinyalin içindeki en yüksek frekans '
            '<span class="m">f<sub>maks</sub></span> ise, <span class="m">f<sub>s</sub> &gt; 2 f<sub>maks</sub></span> '
            'olduğunda sinyal örneklerinden tam olarak geri kurulabilir. Bu, Nyquist ölçütüdür. '
            '<span class="m">f<sub>s</sub>/2</span> frekansına Nyquist frekansı denir.',
            ('tanim', 'Örtüşme (aliasing)', '<p>Örnekleme hızı yetmezse <span class="m">f</span> frekansındaki bir sinüs, '
             'örneklerde <span class="m">|f − k · f<sub>s</sub>|</span> frekansında görünür; burada '
             '<span class="m">k</span>, sonucu <span class="m">0</span> ile <span class="m">f<sub>s</sub>/2</span> '
             'arasına düşüren tam sayıdır. Örneklere bakarak iki sinüsü birbirinden ayırmak mümkün değildir.</p>'),
            ('ornek', 'Aynı sekiz örnek, iki ayrı sinyal', '<p>Saniyede <span class="m">f<sub>s</sub> = 8</span> örnek '
             'alıyoruz; iki sinyal şunlar: <span class="m">x<sub>1</sub>(t) = cos(2π · 1 · t)</span> ve '
             '<span class="m">x<sub>2</sub>(t) = cos(2π · 7 · t)</span>. İlk sekiz örneği hesaplayalım '
             '(<span class="m">t = n/8</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>1 Hz.</strong> <span class="m">cos(2πn/8)</span>, <span class="m">n = 0…7</span> için: '
             '1; 0,71; 0; −0,71; −1; −0,71; 0; 0,71.</li>'
             '<li><strong>7 Hz.</strong> <span class="m">cos(2π · 7n/8)</span>: açı <span class="m">2πn − 2πn/8</span> '
             'olduğundan, kosinüs çift ve <span class="m">2π</span> periyotlu olduğu için değer '
             '<span class="m">cos(2πn/8)</span> ile aynıdır. Yani aynı sekiz sayı: '
             '1; 0,71; 0; −0,71; −1; −0,71; 0; 0,71.</li>'
             '<li><strong>Sonuç.</strong> İki sinyalin örnekleri özdeştir. Formülle: '
             '<span class="m">|7 − 1 · 8| = 1 Hz</span>. Örneklerden 7 Hz\'in var olduğunu anlamanın yolu yoktur; '
             'sinyal 1 Hz gibi görünür.</li></ol>'
             '<p>Nyquist frekansı <span class="m">8/2 = 4 Hz</span>\'dir. 7 Hz bu sınırın üstünde olduğu için 1 Hz\'e '
             '"katlanmıştır". Başka bir örnek: 3 Hz ile 5 Hz de <span class="m">f<sub>s</sub> = 8</span> ile aynı '
             'örnekleri verir (1; −0,71; 0; 0,71; −1; 0,71; 0; −0,71).</p>'),
            'Gerçek sistemlerde bunun önüne geçmek için örneklemeden <em>önce</em> bir alçak geçiren süzgeç (örtüşme önleyici '
            'süzgeç) konur: <span class="m">f<sub>s</sub>/2</span>\'nin üstündeki frekanslar örneklenmeden bastırılır. '
            'Örneklemeden sonra bir kez örtüşme olmuşsa onu geri almanın yolu yoktur. Örnekleme hızını yükseltmek her zaman '
            'daha iyi değildir: Nyquist sınırı aşıldıktan sonra yeni bilgi gelmez, yalnız veri ve hesap yükü büyür.',
            ('h3', 'Nicemleme: ikinci kayıp'),
            'Örnekleme zamanı ayrıklaştırır, <em>nicemleme</em> (quantization) genliği. Ölçümü yapan devreye analog-sayısal '
            'dönüştürücü (ADC) denir. B bitlik bir ADC genliği '
            '<span class="m">2<sup>B</sup></span> düzeye yuvarlar. ±1 aralığında 8 bit için adım '
            '<span class="m">2/256 = 0,0078125</span>\'tir; en fazla yarım adım kadar hata yapılır. Her ek bit hatayı '
            'yarıya indirir, yani sinyal-gürültü oranını yaklaşık 6 dB artırır. Desibel (dB), iki gücün oranını logaritmayla '
            'anlatan birimdir: <span class="m">10 · log<sub>10</sub>(oran)</span>. Hata yarıya inince gürültü gücü dörtte '
            'birine iner ve <span class="m">10 · log<sub>10</sub> 4 ≈ 6 dB</span> eder.',
            ('hata', '<p>"Sinyalin en yüksek frekansı 4 kHz ise 4 kHz ile örneklemek yeter" sanmak. Ölçüt iki katını ister: '
             '<span class="m">f<sub>s</sub> &gt; 8 kHz</span>. Örneğin <span class="m">sin(2π · 4000 · t)</span> tam 8 kHz '
             'ile örneklenirse bütün örnekler sıfır çıkar: sinyal hiç yokmuş gibi görünür.</p>'),
        ]),
        dict(baslik='Evrişim ve süzgeç', govde=[
            'Bir sistemin <em>doğrusal</em> ve <em>zamanla değişmeyen</em> (DZD) olması şu demektir: girdileri toplar ya da '
            'ölçeklersek çıktılar da toplanır ya da ölçeklenir, girdiyi kaydırırsak çıktı aynı miktarda kayar. Böyle bir sistem tek bir diziyle tamamen '
            'belirlenir: birim darbeye, yani <span class="m">n = 0</span>\'da 1, başka her yerde 0 olan diziye verdiği yanıt '
            '<span class="m">h[n]</span> (darbe yanıtı). Her girdi, ölçeklenmiş ve '
            'kaydırılmış darbelerin toplamı olduğundan çıktı, girdinin <span class="m">h</span> ile '
            '<strong>evrişimidir</strong>.',
            ('tanim', 'Evrişim', '<span class="m">y[n] = Σ<sub>k</sub> h[k] · x[n − k]</span>; dizilerin dışında kalan değerler 0 sayılır. '
             'Uzunlukları <span class="m">N</span> ve <span class="m">M</span> olan iki dizinin evrişiminin '
             'uzunluğu <span class="m">N + M − 1</span>\'dir. <span class="m">h</span> sonlu uzunlukta ise sisteme '
             'FIR (sonlu darbe yanıtlı) süzgeç denir. Kendi eski çıktılarını da kullanan süzgecin yanıtı ise kuramda hiç '
             'bitmez; ona IIR (sonsuz darbe yanıtlı) süzgeç denir.'),
            ('ornek', 'Üç noktalı toplam ve iki noktalı ortalama', '<p>Önce küçük bir evrişim: '
             '<span class="m">x = [1, 2, 3]</span>, <span class="m">h = [1, 1, 1]</span>.</p>'
             '<ol class="nt-steps">'
             '<li>Uzunluk <span class="m">3 + 3 − 1 = 5</span>.</li>'
             '<li><span class="m">y[0] = 1</span>.</li>'
             '<li><span class="m">y[1] = 1 + 2 = 3</span>.</li>'
             '<li><span class="m">y[2] = 1 + 2 + 3 = 6</span>.</li>'
             '<li><span class="m">y[3] = 2 + 3 = 5</span>; <span class="m">y[4] = 3</span>.</li></ol>'
             '<p>Sonuç <span class="m">[1, 3, 6, 5, 3]</span>. Şimdi <span class="m">h = [0,5; 0,5]</span> (iki noktalı '
             'hareketli ortalama) ile <span class="m">x = [2, 4, 6, 4, 2, 0]</span>: her çıktı, geçerli ve bir önceki '
             'örneğin ortalamasıdır; sonuç <span class="m">[1, 3, 5, 5, 3, 1, 0]</span>. Keskin tepe yumuşadı: tek '
             'bir 6 yerine iki tane 5. Aynı süzgeç, art arda işaret değiştiren '
             '<span class="m">x = [1, −1, 1, −1]</span> dizisine uygulanınca <span class="m">[0,5; 0; 0; 0; −0,5]</span> '
             'verir: ortadaki değerler sıfırdır, yani en hızlı titreşim tamamen silinmiştir (uçtaki iki değer, dizinin '
             'başlayıp bitmesinin sonucudur).</p>'),
            'Bu örnek, süzgecin <em>frekans</em> düzeyinde ne yaptığını gösterir. Her sinyal sinüs toplamı olduğundan, '
            'bir süzgeci anlamak için her sinüsün ondan geçerken ne kadar büyütüldüğüne bakarız; buna '
            '<strong>frekans yanıtı</strong> <span class="m">H(ω)</span> denir. <span class="m">ω = 2πf/f<sub>s</sub></span> '
            'radyan/örnektir; Nyquist frekansı <span class="m">ω = π</span>\'ye karşılık gelir. Hesapta sinüs ile kosinüs tek bir '
            'karmaşık sayıda birleştirilir: <span class="m">j = √(−1)</span> olmak üzere Euler formülü '
            '<span class="m">e<sup>jθ</sup> = cos θ + j sin θ</span> der ve bu sayının büyüklüğü her zaman 1\'dir.',
            ('ornek', 'Hareketli ortalamanın frekans yanıtı', '<p><span class="m">h = [0,5; 0,5]</span> için '
             '<span class="m">H(ω) = 0,5 + 0,5 e<sup>−jω</sup></span>.</p>'
             '<ol class="nt-steps">'
             '<li>Ortak çarpanı dışarı alalım: <span class="m">H(ω) = e<sup>−jω/2</sup> · (e<sup>jω/2</sup> + '
             'e<sup>−jω/2</sup>)/2 = e<sup>−jω/2</sup> cos(ω/2)</span>. Üstel çarpanın büyüklüğü 1 olduğundan genlik '
             '<span class="m">|H(ω)| = |cos(ω/2)|</span>.</li>'
             '<li><span class="m">ω = 0</span> (sabit sinyal): <span class="m">|H| = 1</span>; olduğu gibi geçer.</li>'
             '<li><span class="m">ω = π/2</span> (<span class="m">f<sub>s</sub>/4</span>): '
             '<span class="m">|H| = cos(π/4) ≈ 0,71</span>.</li>'
             '<li><span class="m">ω = π</span> (en hızlı titreşim): <span class="m">|H| = cos(π/2) = 0</span>; tam '
             'bastırılır.</li></ol>'
             '<p>Demek ki hareketli ortalama bir <em>alçak geçiren</em> süzgeçtir. Fark süzgeci '
             '<span class="m">h = [1, −1]</span> ise <span class="m">|H(ω)| = 2|sin(ω/2)|</span> verir: '
             '<span class="m">ω = 0</span>\'da 0, <span class="m">ω = π</span>\'de 2; yani yüksek frekansları geçirir, '
             'sabit değeri keser (yüksek geçiren).</p>'),
            ('hata', '<p>Süzgecin gürültüyü "tanıyıp" sildiğini sanmak. Süzgeç yalnız frekansa bakar. Gürültü sinyalle '
             'aynı frekans bandındaysa hiçbir doğrusal süzgeç onları ayıramaz; pencereyi uzatmak gürültüyü azaltır ama '
             'sinyalin keskin ayrıntısını da, örneğin EKG\'de her vuruşun sivri noktası olan R tepesini, ezer.</p>'),
        ]),
        dict(baslik='Ayrık Fourier dönüşümü ve FFT', govde=[
            'Frekans gözüyle bakmak için, <span class="m">N</span> örnekten oluşan bir diziyi '
            '<span class="m">N</span> adet karmaşık sinüse ayırırız. Bu işlem <em>ayrık Fourier dönüşümüdür</em> (DFT). '
            'Çıktının <span class="m">k</span>. değeri, dizinin <span class="m">k · f<sub>s</sub>/N</span> frekansındaki '
            'bileşenini ölçer.',
            ('tanim', 'Ayrık Fourier dönüşümü', '<span class="m">X[k] = Σ<sub>n=0</sub><sup>N−1</sup> x[n] · '
             'e<sup>−j2πkn/N</sup></span>, <span class="m">k = 0, …, N−1</span>. Genlik '
             '<span class="m">|X[k]|</span> o frekanstaki bileşenin büyüklüğünü verir; gerçek bir sinyalde '
             '<span class="m">k</span> ile <span class="m">N − k</span> aynı bileşenin iki yüzüdür.'),
            ('ornek', 'Dört noktalı DFT', '<p><span class="m">x = [1, 2, 3, 4]</span>, <span class="m">N = 4</span>. '
             'Dönüşüm çarpanları <span class="m">e<sup>−j2π/4</sup> = −j</span>\'nin kuvvetleridir.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">X[0] = 1 + 2 + 3 + 4 = 10</span> (toplam, yani ortalamanın 4 katı).</li>'
             '<li><span class="m">X[1] = 1 + 2(−j) + 3(−1) + 4(j) = −2 + 2j</span>.</li>'
             '<li><span class="m">X[2] = 1 − 2 + 3 − 4 = −2</span>.</li>'
             '<li><span class="m">X[3] = 1 + 2(j) + 3(−1) + 4(−j) = −2 − 2j</span>.</li>'
             '<li><strong>Doğrulama.</strong> Parseval eşitliğine göre enerji iki gösterimde aynıdır: <span class="m">Σ|x|<sup>2</sup> = 1 + 4 + 9 + 16 = 30</span> ve '
             '<span class="m">(1/N) Σ|X|<sup>2</sup> = (100 + 8 + 4 + 8)/4 = 30</span>. İki taraf eşit.</li></ol>'
             '<p>Daha anlaşılır bir örnek: <span class="m">x = [1, 0, −1, 0]</span>, bir kosinüsün '
             '<span class="m">f<sub>s</sub>/4</span> frekansında bir periyotudur. DFT: '
             '<span class="m">X = [0, 2, 0, 2]</span>. Enerji yalnız <span class="m">k = 1</span> ve '
             '<span class="m">k = 3 = N − 1</span> değerlerinde toplanmıştır; kosinüsün tek frekansı budur.</p>'),
            'Tanımı olduğu gibi hesaplarsak her <span class="m">X[k]</span> için <span class="m">N</span> çarpma yapılır; '
            'toplam yaklaşık <span class="m">N<sup>2</sup></span> işlem. Cooley ve Tukey\'nin 1965 algoritması, '
            'diziyi çift ve tek numaralı örneklere bölüp aynı işlemi özyinelemeli uygulayarak sayıyı '
            '<span class="m">N log<sub>2</sub> N</span> mertebesine indirir. <span class="m">N = 1024</span> için '
            '<span class="m">N<sup>2</sup> = 1 048 576</span> iken <span class="m">N log<sub>2</sub> N = 10 240</span>: '
            'yaklaşık 100 kat az işlem. Sonuç aynıdır; bu yüzden FFT ayrı bir dönüşüm değil, DFT\'yi hızlı hesaplamanın '
            'bir yoludur.',
            ('h3', 'Çözünürlük ve sızıntı'),
            'DFT\'nin frekans adımı <span class="m">f<sub>s</sub>/N</span>\'dir; iki yakın frekansı ayırmak için daha uzun '
            'kayıt gerekir. <span class="m">f<sub>s</sub> = 8000 Hz</span> ve <span class="m">N = 1024</span> için adım '
            '<span class="m">8000/1024 ≈ 7,81 Hz</span>\'tir. Ayrıca kayıt bir sinüsün tam sayıda periyotunu içermezse '
            'enerji komşu bölmelere "sızar" (spektral sızıntı); bunu azaltmak için diziyi uçlara doğru sıfıra '
            'yaklaştıran bir pencere (Hann gibi) ile çarparız.',
            ('hata', '<p>Spektrumda görülen her çizginin gerçek bir frekans bileşeni olduğunu sanmak. Pencerelenmemiş '
             'bir FFT\'de sızıntı, aslında olmayan çizgiler ve tepeler üretir; uygun pencere seçilmeden yapılan '
             'yorum yanlış teşhise götürür.</p>'),
        ]),
    ],
    ozet=[
        'Sinyal işleme, örneklenmiş sinyalleri kesin matematikle ölçer, süzer ve dönüştürür; ders öğrenmeye değil '
        'doğrusal sistem kuramına dayanır.',
        '<span class="m">f<sub>s</sub> &gt; 2 f<sub>maks</sub></span> olmazsa örtüşme olur: 7 Hz\'lik sinüs, 8 Hz ile '
        'örneklenince 1 Hz\'lik sinüsle aynı örnekleri verir ve geri alınamaz.',
        'Doğrusal zamanla değişmeyen bir sistemin çıktısı, girdinin darbe yanıtıyla evrişimidir; evrişimin uzunluğu '
        '<span class="m">N + M − 1</span>\'dir.',
        'Süzgeç frekansa göre çalışır: <span class="m">[0,5; 0,5]</span> alçak geçirir '
        '(<span class="m">|H| = |cos(ω/2)|</span>), <span class="m">[1, −1]</span> yüksek geçirir.',
        'DFT zamanı frekansa çevirir; FFT aynı sonucu <span class="m">N<sup>2</sup></span> yerine '
        '<span class="m">N log<sub>2</sub> N</span> işlemle verir. Çözünürlük <span class="m">f<sub>s</sub>/N</span>\'dir; '
        'sızıntıya karşı pencere kullanılır.',
    ],
    sorular=[
        ('Bir sensörün en yüksek frekansı 3 kHz. Örnekleme hızı en az ne olmalı? 8 kHz ile örneklenen 5 kHz\'lik bir '
         'sinüs hangi frekansta görünür?',
         'Nyquist ölçütüyle <span class="m">f<sub>s</sub> &gt; 2 · 3 = 6 kHz</span>. 5 kHz, Nyquist frekansı '
         '<span class="m">4 kHz</span>\'in üstündedir; <span class="m">|5 − 8| = 3 kHz</span> olarak görünür. '
         '(Kosinüsle denersek örnekler 3 kHz\'lik kosinüsünkilerle aynıdır: 1; −0,71; 0; 0,71; −1; 0,71; 0; −0,71.)'),
        ('<span class="m">x = [1, 2, 1]</span> ve <span class="m">h = [1, 3]</span> dizilerini evriştirin.',
         'Uzunluk <span class="m">3 + 2 − 1 = 4</span>. <span class="m">y[0] = 1·1 = 1</span>; '
         '<span class="m">y[1] = 1·3 + 2·1 = 5</span>; <span class="m">y[2] = 2·3 + 1·1 = 7</span>; '
         '<span class="m">y[3] = 1·3 = 3</span>. Sonuç <span class="m">[1, 5, 7, 3]</span>.'),
        ('<span class="m">y[n] = x[n] − x[n−1]</span> süzgecinin <span class="m">ω = π/2</span> ve '
         '<span class="m">ω = π</span> frekanslarındaki genlik yanıtı nedir? Hangi tür süzgeçtir?',
         'Darbe yanıtı <span class="m">[1, −1]</span>; <span class="m">|H(ω)| = 2|sin(ω/2)|</span>. '
         '<span class="m">ω = π/2</span>: <span class="m">2 sin(π/4) ≈ 1,41</span>. '
         '<span class="m">ω = π</span>: <span class="m">2 sin(π/2) = 2</span>. <span class="m">ω = 0</span>\'da 0 olduğundan '
         'yüksek geçiren bir süzgeçtir.'),
        ('<span class="m">x = [1, 1, 0, 0]</span> dizisinin dört noktalı DFT\'sini hesaplayın.',
         '<span class="m">X[0] = 1 + 1 = 2</span>. <span class="m">X[1] = 1 + (−j) = 1 − j</span>. '
         '<span class="m">X[2] = 1 − 1 = 0</span>. <span class="m">X[3] = 1 + j</span>. Sonuç '
         '<span class="m">[2, 1 − j, 0, 1 + j]</span>. Parseval: <span class="m">1 + 1 = 2</span> ve '
         '<span class="m">(4 + 2 + 0 + 2)/4 = 2</span>.'),
        ('<span class="m">f<sub>s</sub> = 44100</span> Hz ile <span class="m">N = 4096</span> noktalık FFT\'nin frekans '
         'adımı nedir? Adımın en çok 5 Hz olması için en az kaç örnek ve kaç saniyelik kayıt gerekir?',
         'Adım <span class="m">44100/4096 ≈ 10,77 Hz</span>. Adımın en çok 5 Hz olması için '
         '<span class="m">N ≥ 44100/5 = 8820</span> örnek gerekir; süre <span class="m">8820/44100 = 0,2</span> s.'),
        ('Bir ADC ±1 V aralığında 12 bitlik. Nicemleme adımı nedir? Bit sayısı 16\'ya çıkarsa adım ne kadar küçülür?',
         'Adım <span class="m">2/2<sup>12</sup> = 2/4096 ≈ 0,000488 V</span>. 16 bitte '
         '<span class="m">2/65536 ≈ 0,0000305 V</span>; adım <span class="m">2<sup>4</sup> = 16</span> kat küçülür. '
         'Bu, sinyal-gürültü oranında yaklaşık <span class="m">4 · 6 = 24 dB</span> iyileşme demektir.'),
    ],
    ileri=[
        'A. V. Oppenheim ve R. W. Schafer, <em>Discrete-Time Signal Processing</em> (3. baskı, 2010): dersin standart '
        'kitabı; örnekleme, evrişim, z-dönüşümü ve DFT\'yi titiz bir dille anlatır.',
        'S. W. Smith, <em>The Scientist and Engineer\'s Guide to Digital Signal Processing</em> (1997): matematiği az, '
        'sezgiyi çok kullanır; evrişim ve FFT\'yi ilk kez görenler için uygundur.',
        'J. G. Proakis ve D. G. Manolakis, <em>Digital Signal Processing</em> (4. baskı, 2007): çok sayıda çözümlü '
        'örnekle süzgeç tasarımını ve spektral analizi işler.',
    ],
)
