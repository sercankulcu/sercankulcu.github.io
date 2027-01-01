# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 19 ders notu, Konuşma Tanıma ve Ses İşleme: örnekleme, çerçeveleme ve spektrum, mel ölçeği ve MFCC, akustik ve dil modelinin birleşimi, sözcük hata oranı.',
    lead=('Telefonumuza "yarın hava nasıl" dediğimizde saniyeler içinde doğru cümle ekranda belirir. Oysa mikrofonun '
          've bilgisayarın eline geçen şey yalnızca saniyede on altı bin sayıdan oluşan bir dizidir; sözcük, hece ya da '
          'sessizlik sınırı yoktur. Konuşma tanıma bu sayı dizisinden metne giden yolun dersidir: sesi sayıya çevirmek, '
          'sayılardan kulağın duyduğuna benzer öznitelikler çıkarmak ve en olası sözcük dizisini seçmek. Bu not dersi '
          'tanıtır ve üç çekirdek fikri küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Sayısal ses', 'Örnekleme hızından en yüksek temsil edilebilir frekansı bulmak; bir kayıttan çerçeve sayısını '
                        'hesaplamak.'),
        ('Spektrum', 'Çok küçük bir sinyalin ayrık Fourier dönüşümünü elle hesaplayıp hangi frekansı içerdiğini '
                     'okumak.'),
        ('Mel ve MFCC', 'Hz değerini mel ölçeğine çevirmek ve üçgen süzgeç, logaritma ve kosinüs dönüşümüyle MFCC '
                        'üretiminin adımlarını izlemek.'),
        ('Kod çözme ve değerlendirme', 'Akustik ve dil modeli puanlarını birleştirip en olası cümleyi seçmek; iki '
                                       'cümleden sözcük hata oranını hesaplamak.'),
        ('Dersin yeri', 'Konuşma tanımayı sinyal işleme, doğal dil işleme, derin öğrenme ve biyometriden ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Yazılı bir metinde sözcükler boşlukla ayrılır ve her harf aynı simgeyle yazılır. Konuşmada ise sözcükler arasında '
        'çoğu zaman sessizlik yoktur, aynı ses konuşmacıya, hıza ve çevreye göre çok farklı bir dalga biçimi üretir ve '
        'komşu sesler birbirini etkiler. Bu yüzden "sesi sözcüğe doğrudan eşlemek" işe yaramaz. Ders şu soruyu sorar: '
        'belirsiz, gürültülü ve değişken bir dalga biçiminden en olası metne nasıl varılır?',
        'Yanıt iki parçalıdır. Önce ses, yavaş değişen ve ses birimlerini ayırt eden özniteliklere çevrilir '
        '(spektrogram, MFCC). Sonra bu öznitelikler iki bilgi kaynağıyla yorumlanır: <strong>akustik model</strong> '
        '"bu ses parçası hangi sese benziyor?" sorusuna, <strong>dil modeli</strong> ise "hangi sözcük dizisi bu dilde '
        'daha olası?" sorusuna cevap verir. İkisi çarpılır ya da logaritmaları toplanır; en yüksek puanlı cümle seçilir.',
        ('h3', 'Konuşmanın ötesi'),
        'Ders yalnız konuşma tanımayı kapsamaz. Aynı öznitelikler sesin kime ait olduğunu bulmak (konuşmacı tanıma), '
        'ortamdaki olayları ayırt etmek (siren, cam kırılması, öksürük) ve metni doğal sesli konuşmaya çevirmek '
        '(konuşma sentezi) için de kullanılır. Sinyal işlemenin temelleri '
        '<a href="Bolum_16_Sayisal_Sinyal_Isleme.html">Sayısal Sinyal İşleme</a> dersinde ele alınır; burada yalnız '
        'ihtiyaç duyduğumuz kadarını kullanacağız.',
    ],
    cekirdek=[
        dict(baslik='Sesi sayıya çevirmek: örnekleme, çerçeve ve spektrum', govde=[
            'Mikrofon havadaki basınç değişimini sürekli bir gerilime çevirir. Bilgisayar bu gerilimi eşit aralıklarla '
            'ölçer; saniyedeki ölçüm sayısı <em>örnekleme hızıdır</em>. Konuşma tanımada en yaygın değer 16 kHz, telefon '
            'hattında 8 kHz\'tir. Ölçülen sayı dizisinde, örnekleme hızının yarısından yüksek frekans temsil edilemez.',
            ('tanim', 'Nyquist sınırı', 'Örnekleme hızı <span class="m">f<sub>s</sub></span> ise dizide ayırt edilebilen '
             'en yüksek frekans <span class="m">f<sub>s</sub> / 2</span> kadardır. <span class="m">f<sub>s</sub> / 2</span> ile '
             '<span class="m">f<sub>s</sub></span> arasındaki bir frekans, <span class="m">f<sub>s</sub></span> ile farkı kadar düşük bir frekansmış gibi görünür (örtüşme, '
             'aliasing).'),
            'Konuşmanın özellikleri (hangi ses birimi söyleniyor) yaklaşık 25 milisaniyelik bir pencerede sabit sayılabilir. '
            'Bu yüzden sinyal kısa, üst üste binen <em>çerçevelere</em> bölünür (örneğin 25 ms uzunlukta, 10 ms kaydırmalı) '
            've her çerçevenin frekans içeriği ayrık Fourier dönüşümüyle (DFT) hesaplanır. Çerçevelerin spektrumları '
            'yan yana konunca <strong>spektrogram</strong> elde edilir: yatay eksen zaman, dikey eksen frekans, renk '
            'enerji.',
            ('ornek', 'Sekiz örnekten bir spektrum', '<p>Örnekleme hızı <span class="m">f<sub>s</sub> = 8000 Hz</span> '
             've sinyal <span class="m">x = 1, 0, −1, 0, 1, 0, −1, 0</span> (sekiz örnek; bu, '
             '<span class="m">cos(π n / 2)</span> dizisidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Frekans çözünürlüğü.</strong> <span class="m">N = 8</span> noktalı DFT\'de <span class="m">k</span>. '
             'kutu <span class="m">k · f<sub>s</sub> / N = 1000 k Hz</span> frekansına karşılık gelir: kutular 0, 1000, '
             '2000, … Hz.</li>'
             '<li><strong>Dizi dört örnekte tekrar ediyor.</strong> Bir devir 4 örnek sürer, yani sinyal '
             '<span class="m">8000 / 4 = 2000 Hz</span> frekanslıdır.</li>'
             '<li><strong>DFT.</strong> Hesaplanınca büyüklükler <span class="m">|X<sub>0</sub>…X<sub>7</sub>| = 0, 0, 4, 0, '
             '0, 0, 4, 0</span> çıkar. Enerji yalnızca <span class="m">k = 2</span> kutusundadır (ve onun aynası '
             '<span class="m">k = 6</span>).</li>'
             '<li><strong>Okuma.</strong> <span class="m">k = 2</span> kutusu <span class="m">2 · 1000 = 2000 Hz</span> '
             'demektir; DFT sinyalin 2 kHz\'lik bir ton olduğunu doğru bulmuştur.</li></ol>'
             '<p>Gerçek bir çerçevede 25 ms, 16 kHz\'te 400 örnektir; DFT genellikle 512 noktaya tamamlanarak hesaplanır '
             've kutu aralığı <span class="m">16000 / 512 = 31,25 Hz</span> olur.</p>'),
            ('ornek', 'Bir saniyede kaç çerçeve var?', '<p>16 kHz\'te 1 saniye = 16000 örnek. Çerçeve 25 ms '
             '(<span class="m">0,025 · 16000 = 400</span> örnek), kaydırma 10 ms (<span class="m">160</span> örnek).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Son çerçevenin başlangıcı.</strong> Çerçeve tam sığmalı: başlangıç en çok '
             '<span class="m">16000 − 400 = 15600</span>. örnekte olabilir.</li>'
             '<li><strong>Başlangıç sayısı.</strong> <span class="m">⌊15600 / 160⌋ + 1 = 97 + 1 = 98</span>.</li></ol>'
             '<p>Yani bir saniyelik konuşma, her biri bir spektrum olan 98 çerçeveye dönüşür. Çerçeveler 15 ms (240 örnek) '
             'üst üste biner; böylece bir ses biriminin sınırında bilgi kaybolmaz.</p>'),
            ('hata', '<p>Örnekleme hızını yalnız dosya boyutuna bakarak düşük seçmek. Örneğin 8 kHz\'te kaydedilen bir '
             'kayıtta 7 kHz\'lik bir ses, <span class="m">8000 − 7000 = 1000 Hz</span> gibi görünür: '
             '<span class="m">cos(2π · 7000 n / 8000)</span> ile <span class="m">cos(2π · 1000 n / 8000)</span> '
             'örneklerde aynı sayıları verir. Bu yüzden önce alçak geçiren bir süzgeçle yüksek frekanslar atılır, sonra '
             'örnekleme yapılır; örtüşme sonradan düzeltilemez.</p>'),
        ]),
        dict(baslik='Mel ölçeği ve MFCC', govde=[
            'Spektrogram her çerçevede kutu başına bir sayı verir; 512 noktalı DFT\'de bu 257 sayı eder (0–256 arası kutular; '
            'ötekiler bunların aynasıdır). Bunların çoğu ses birimini '
            'ayırt etmek için gereksizdir ve komşu kutular birbirine çok bağımlıdır. Üstelik kulağımız frekansı doğrusal '
            'algılamaz: 1000 ile 2000 Hz arasındaki farkı, 7000 ile 8000 Hz arasındakinden çok daha belirgin duyarız. '
            '<em>Mel ölçeği</em> bu algıyı modeller.',
            ('tanim', 'Mel ölçeği', '<span class="m">mel(f) = 2595 · log<sub>10</sub>(1 + f / 700)</span>; '
             '<span class="m">f</span> Hz cinsindendir. Bu biçim, ölçeği 1000 Hz\'te yaklaşık 1000 mel olacak şekilde '
             'ayarlar. (Başka sabitlerle yazılmış sürümleri de vardır.)'),
            'MFCC (mel frekansı kepstrum katsayıları) dört adımda üretilir; kepstrum, spektrumun logaritmasına yeniden dönüşüm '
            'uygulanarak bulunan katsayı dizisidir. (1) Çerçevenin güç spektrumu, yani DFT büyüklüklerinin karesi hesaplanır; '
            '(2) spektrum, mel ölçeğinde eşit aralıklı üçgen süzgeçlerden geçirilir ve her süzgeçte enerji toplanır; '
            '(3) enerjilerin logaritması alınır (kulağın şiddet algısı da logaritmiktir); (4) logaritmalara kosinüs '
            'dönüşümü (DCT) uygulanır ve ilk 12–13 katsayı tutulur. DCT, komşu süzgeçlerin birbirine bağımlılığını '
            'giderir.',
            ('ornek', 'Mel değerleri ve üç üçgen süzgeç', '<p>0–4000 Hz aralığına üç üçgen süzgeç yerleştiriyoruz. '
             'Önce uç noktaları mel ölçeğinde bulalım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Hz → mel.</strong> <span class="m">mel(1000) ≈ 1000</span>, <span class="m">mel(2000) ≈ 1521</span>, '
             '<span class="m">mel(4000) ≈ 2146</span>. 1000–2000 Hz aralığı 521 mel, 7000–8000 Hz aralığı yalnız '
             '138 mel tutar: yüksek frekanslar sıkıştırılmıştır.</li>'
             '<li><strong>Mel ekseninde eşit bölme.</strong> 0 ile 2146 mel arası dört eşit parçaya bölünür: '
             '<span class="m">0; 536,5; 1073,0; 1609,5; 2146,1</span> mel.</li>'
             '<li><strong>Hz\'e dönüş.</strong> <span class="m">f = 700 · (10<sup>mel/2595</sup> − 1)</span> ile bu '
             'beş nokta <span class="m">0, 427, 1114, 2220, 4000 Hz</span> olur. Süzgeçler bu noktalar arasındadır: '
             'merkezleri 427, 1114 ve 2220 Hz; genişlikleri frekansla büyür.</li>'
             '<li><strong>Bir ton, iki süzgeç.</strong> 1000 Hz\'lik saf bir ton 1. süzgecin azalan, 2. süzgecin artan '
             'kolundadır. Ağırlıklar: 2. süzgeçte <span class="m">(1000 − 427) / (1114 − 427) ≈ 0,834</span>; '
             '1. süzgeçte <span class="m">(1114 − 1000) / (1114 − 427) ≈ 0,166</span>; 3. süzgeç 1114 Hz\'te başladığı '
             'için 0. Ağırlıklar toplamı 1\'dir.</li></ol>'),
            ('ornek', 'Logaritma ve kosinüs dönüşümü', '<p>Bir çerçevede üç süzgecin enerjileri '
             '<span class="m">E = 100, 10, 1</span> olsun (değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Logaritma.</strong> <span class="m">log<sub>10</sub> E = 2, 1, 0</span>.</li>'
             '<li><strong>DCT.</strong> <span class="m">c<sub>k</sub> = Σ<sub>j</sub> log E<sub>j</sub> · '
             'cos(π k (j + 0,5) / 3)</span>, <span class="m">j = 0, 1, 2</span>.</li>'
             '<li><span class="m">c<sub>0</sub> = 2 + 1 + 0 = 3</span> (toplam şiddet).</li>'
             '<li><span class="m">c<sub>1</sub> = 2 · cos(π/6) + 1 · cos(π/2) + 0 = 2 · 0,866 ≈ 1,73</span> '
             '(enerjinin alçak frekanslara eğimi).</li>'
             '<li><span class="m">c<sub>2</sub> = 2 · cos(π/3) + 1 · cos(π) + 0 · cos(5π/3) = 1 − 1 = 0</span>.</li></ol>'
             '<p>Spektrumun şekli üç sayıya sığdı: <span class="m">c = (3; 1,73; 0)</span>. Gerçek MFCC\'lerde 20–40 '
             'süzgeç vardır ve ilk 13 katsayı tutulur.</p>'),
            ('hata', '<p>MFCC\'nin her koşulda en iyi öznitelik olduğunu sanmak. MFCC, perde (ses yüksekliği) '
             'bilgisini bilerek atar; ses birimini ayırt etmeye odaklanır. Bu yüzden müzik notası tanımada ya da '
             'duygu tanımada ek öznitelikler gerekir. Derin akustik modeller ise çoğu zaman doğrudan log-mel '
             'spektrogramı alır; DCT adımı atlanır.</p>'),
        ]),
        dict(baslik='Akustik model, dil modeli ve sözcük hata oranı', govde=[
            'Akustik öznitelik dizisi <span class="m">X</span> verildiğinde en olası sözcük dizisi '
            '<span class="m">W</span> aranır. Bayes kuralından <span class="m">P(W | X) ∝ P(X | W) · P(W)</span> '
            'çıkar (∝, "orantılıdır" demektir; <span class="m">P(X)</span> bütün adaylarda aynı olduğu için yazılmaz): '
            '<span class="m">P(X | W)</span> akustik modelin, <span class="m">P(W)</span> dil modelinin '
            'verdiği olasılıktır. Pratikte olasılıkların logaritmaları toplanır ve dil modeline bir ağırlık '
            '<span class="m">λ</span> verilir: '
            '<span class="m">puan(W) = log P(X | W) + λ · log P(W)</span>. Tüm aday cümleleri denemek imkânsızdır; '
            'Viterbi algoritması ve ışın araması en iyi adayları ucuz biçimde bulur: ilki ortak ara sonuçları bir kez '
            'hesaplar (dinamik programlama), ikincisi her adımda yalnız en yüksek puanlı birkaç adayı tutar.',
            ('ornek', 'İki aday cümle', '<p>Aynı ses için İngilizce iki aday var: "recognize speech" (konuşmayı tanı) ve kulağa benzer gelen '
             '"wreck a nice beach" (güzel bir kumsalı mahvet). Akustik model ikincisini biraz daha olası bulur; dil modeli ise ilkini çok '
             'daha olası bulur. Log<sub>10</sub> değerleri (temsilidir):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Aday</th><th>log P(X | W)</th>'
             '<th>log P(W)</th><th>Puan, λ = 0</th><th>Puan, λ = 1</th></tr></thead><tbody>'
             '<tr><td>recognize speech</td><td>−42</td><td>−5</td><td>−42</td><td>−47</td></tr>'
             '<tr><td>wreck a nice beach</td><td>−41</td><td>−9</td><td>−41</td><td>−50</td></tr>'
             '</tbody></table></div>'
             '<p>Yalnız akustik modelle (<span class="m">λ = 0</span>) −41 &gt; −42 olduğundan ikinci cümle kazanır; '
             'dil modeliyle (<span class="m">λ = 1</span>) −47 &gt; −50 olduğundan ilk cümle kazanır. '
             '<span class="m">λ = 2</span> için puanlar −52 ve −59\'dur, fark açılır. Dil modeli, benzer '
             'sesleri ayırmada belirleyici olur.</p>'),
            ('h3', 'Sözcük hata oranı'),
            'Bir sistemin başarısı, tanıdığı metni elle yazılmış doğru metinle (referans) karşılaştırarak ölçülür. '
            'İki dizi arasındaki en az düzenleme sayısı üç türden hatayla sayılır: değiştirme (S), silme (D) ve '
            'ekleme (I).',
            ('tanim', 'Sözcük hata oranı (WER)', '<span class="m">WER = (S + D + I) / N</span>; '
             '<span class="m">N</span> referanstaki sözcük sayısıdır. Ekleme hataları yüzünden WER 1\'i aşabilir.'),
            ('ornek', 'Beş sözcüklük bir cümle', '<p>Referans: <em>yarın hava çok güzel olacak</em> '
             '(<span class="m">N = 5</span>). Sistem çıktısı: <em>yarın hava güzeldi olacak mı</em>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Hizalama.</strong> yarın = yarın, hava = hava, <em>çok</em> silinmiş, '
             '<em>güzel</em> yerine <em>güzeldi</em> gelmiş, olacak = olacak, sonda fazladan <em>mı</em> var.</li>'
             '<li><strong>Sayım.</strong> <span class="m">S = 1, D = 1, I = 1</span>; en az düzenleme sayısı '
             '(Levenshtein uzaklığı) bunun 3 olduğunu doğrular. Üç değiştirmeyle yapılan başka bir hizalama da 3 verir; '
             'WER değişmez.</li>'
             '<li><strong>Oran.</strong> <span class="m">WER = 3 / 5 = 0,6</span>, yani %60.</li></ol>'
             '<p>Sözcüklerin çoğu yerinde olsa da <em>güzeldi</em> ve <em>mı</em> anlamı bozar. WER fazladan '
             'sözcükleri de saydığı için sözcük doğruluğundan daha sert bir ölçüttür.</p>'),
            ('hata', '<p>WER\'i "yüzde doğruluk" gibi okumak. WER = %60 demek sözcüklerin %40\'ı doğru demek değildir; '
             'WER 1\'i de aşabilir. Referans beş sözcükse ve sistem sekiz sözcük üretip hiçbirini tutturamazsa en az '
             'düzenleme 5 değiştirme ve 3 ekleme, yani 8 olur: WER = 8/5 = %160. Ayrıca eklemeli Türkçede tek bir ek '
             'farkı bütün sözcüğü yanlış saydığı için WER İngilizceye göre yüksek çıkar; bazı çalışmalar bu yüzden '
             'harf hata oranını da bildirir.</p>'),
        ]),
    ],
    ozet=[
        'Ses, örnekleme hızıyla sayı dizisine çevrilir; örnekleme hızının yarısından yüksek frekanslar temsil edilemez '
        '(Nyquist sınırı).',
        'Sinyal 25 ms\'lik, 10 ms kaydırmalı çerçevelere bölünür; her çerçevenin DFT\'si bir spektrum verir ve spektrumlar '
        'spektrogramı oluşturur (16 kHz\'te 1 saniye = 98 çerçeve).',
        'MFCC, güç spektrumunu mel ölçeğinde üçgen süzgeçlerden geçirir, logaritmasını alır ve DCT uygular; kulağın '
        'frekans ve şiddet algısına uyar.',
        'Tanıma, akustik modelin ve dil modelinin puanlarını birleştirerek en olası cümleyi arar: '
        '<span class="m">log P(X | W) + λ log P(W)</span>.',
        'Başarı sözcük hata oranıyla ölçülür: <span class="m">(S + D + I) / N</span>; 1\'i aşabilir ve "1 eksi doğruluk" '
        'demek değildir.',
    ],
    sorular=[
        ('Telefon hattı 8 kHz\'te örnekleniyor. Dizide temsil edilebilen en yüksek frekans nedir? 5 kHz\'lik bir ton '
         'kayıtta hangi frekansmış gibi görünür?',
         'En yüksek frekans 8000 / 2 = 4000 Hz. 5 kHz bu sınırın üstünde olduğundan örtüşür: 8000 − 5000 = 3000 Hz '
         'gibi görünür (<span class="m">cos(2π · 5000 n / 8000) = cos(2π · 3000 n / 8000)</span>).'),
        ('Kayıt 16 kHz\'te 2 saniye sürüyor; çerçeve 25 ms, kaydırma 10 ms. Kaç çerçeve elde edilir?',
         'Örnek sayısı 32000, çerçeve 400, kaydırma 160. <span class="m">⌊(32000 − 400) / 160⌋ + 1 = ⌊197,5⌋ + 1 = '
         '198</span> çerçeve.'),
        ('16 kHz\'te 512 noktalı DFT kullanılıyor. Kutu aralığı kaç Hz\'tir? 1000 Hz\'lik bir ton hangi kutuya düşer?',
         'Aralık 16000 / 512 = 31,25 Hz. 1000 / 31,25 = 32, yani 32. kutu (kutular 0\'dan sayılırsa).'),
        ('<span class="m">x = 0, 1, 0, −1</span> dizisi 4 örnekte bir devir yapıyor ve örnekleme hızı 8000 Hz. '
         'Sinyalin frekansı nedir?',
         'Bir devir 4 örnek sürer; frekans 8000 / 4 = 2000 Hz. (4 noktalı DFT büyüklükleri 0, 2, 0, 2 çıkar; '
         'enerji <span class="m">k = 1</span> kutusundadır ve <span class="m">1 · 8000 / 4 = 2000 Hz</span> '
         'ile uyuşur.)'),
        ('Referans: <em>lütfen salon ışığını aç</em>. Sistem: <em>salon ışığını açık</em>. S, D, I ve WER kaçtır?',
         'Hizalama: <em>lütfen</em> silinmiş (D = 1), <em>aç</em> yerine <em>açık</em> (S = 1), ekleme yok (I = 0). '
         'N = 4, WER = (1 + 1 + 0) / 4 = 0,5.'),
        ('Aynı ses için A adayının akustik puanı −30, dil modeli puanı −4; B adayının ikisi −28 ve −8 (log değerleri). '
         'λ = 1 için hangisi kazanır? Hangi λ değerinde eşitlik olur? Bu sonuç dil modelinin rolü hakkında ne '
         'söyler?',
         'λ = 1: A = −30 − 4 = −34, B = −28 − 8 = −36; A kazanır. Eşitlik: −30 − 4λ = −28 − 8λ, 4λ = 2, λ = 0,5. '
         'λ &lt; 0,5 için B, λ &gt; 0,5 için A kazanır. B akustik olarak biraz daha iyidir ama dilde çok daha az '
         'olasıdır; dil modelinin ağırlığı arttıkça bu tür adaylar elenir.'),
    ],
    ileri=[
        'D. Jurafsky ve J. H. Martin, <em>Speech and Language Processing</em>: konuşma tanıma, akustik model, dil '
        'modeli ve WER için standart ders kitabı.',
        'L. R. Rabiner ve B.-H. Juang, <em>Fundamentals of Speech Recognition</em> (1993): örnekleme, öznitelik '
        'çıkarma, saklı Markov modelleri ve kod çözmeyi ayrıntılı anlatır.',
        'X. Huang, A. Acero ve H.-W. Hon, <em>Spoken Language Processing</em> (2001): konuşmanın üretimi, algısı, '
        'tanıma ve sentezini tek kitapta toplar.',
    ],
)
