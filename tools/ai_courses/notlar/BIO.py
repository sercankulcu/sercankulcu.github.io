# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 24 ders notu, Biyometrik Sistemler: doğrulama, eşik ve hata oranları, şablon eşleme, tanımlamada ölçek ve skor birleştirme, çözümlü örnekler.',
    lead=('Telefonumuzu yüzümüzle açtığımızda cihaz bir an içinde "bu sahibi" ya da "bu sahibi değil" kararını verir. '
          'Bazen sahibini tanımaz ve ikinci kez deneriz; çok seyrek de olsa yabancı birini sahibi sanabilir. İki hata '
          'aynı eşiğin iki yüzüdür ve biri azaldıkça öteki artar. Biyometrik sistemler dersi bu kararın nasıl kurulduğunu, '
          'nasıl ölçüldüğünü ve nasıl kandırılabileceğini inceler. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, '
          'elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Doğrulama ve tanımlama', 'Bir uygulamayı 1:1 doğrulama ya da 1:N tanımlama olarak sınıflandırmak ve kayıt, eşleme '
                                   've karar adımlarını sıralamak.'),
        ('Hata oranları', 'Skor listelerinden bir eşik için FAR ve FRR hesaplamak, eşiği oynatınca iki hatanın nasıl '
                          'değiştiğini görmek ve EER\'in yerini bulmak.'),
        ('Şablon eşleme', 'İki öznitelik vektörünün kosinüs benzerliğini ve iki ikili kodun maskeli Hamming '
                          'uzaklığını elle hesaplamak.'),
        ('Ölçek ve birleştirme', 'Galeri büyüdükçe yanlış eşleşme olasılığının nasıl arttığını hesaplamak; iki kipin (yüz ve ses gibi) '
                                 'skorunu normalleştirip birleştirmek.'),
        ('Dersin yeri', 'Biyometriyi örüntü tanıma, bilgisayarlı görü, siber güvenlik ve konuşma ve ses işlemeden ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Çoğu sınıflandırma probleminde sınıflar baştan bellidir: bir görüntü kedi ya da köpektir. Biyometride ise '
        '"sınıf" bir kişidir; sistemin hiç görmediği milyonlarca kişi olabilir ve yeni kişiler sürekli eklenir. Bu '
        'yüzden sistem her kişi için ayrı bir sınıflandırıcı eğitmez. Onun yerine kişinin örneğinden bir <em>şablon</em> '
        'çıkarır, saklar ve sonradan gelen örneği şablonla <em>karşılaştırır</em>. Asıl çıktı bir sınıf adı değil, bir '
        'benzerlik skorudur; karar ise skora bir eşik uygulanarak verilir.',
        'Bu yapı iki farklı soruyu ayırır. <em>Doğrulamada</em> (1:1) kişi bir kimlik iddia eder ve sistem tek bir '
        'şablonla karşılaştırır: telefon kilidi, banka uygulaması. <em>Tanımlamada</em> (1:N) kişi hiçbir şey '
        'söylemez ve sistem <em>galerideki</em>, yani kayıtlı kişilerin bütün şablonlarına bakar: olay yerinde bulunan bir parmak izini veri tabanında '
        'aramak. İkisi aynı eşleyiciyi kullanabilir ama hata davranışları çok farklıdır; bunu üçüncü çekirdek bölümde '
        'sayıyla göreceğiz.',
        ('h3', 'Güvenlik ve gizlilik karara dahildir'),
        'Biyometrik özelliği parolayla karşılaştıralım. Parola sızarsa değiştirilir; parmak izi ya da yüz '
        'değiştirilemez. Parola tam eşleşmeyi arar; biyometrik örnek ise her ölçümde biraz değişir, bu yüzden eşleme '
        'her zaman "yeterince benzer mi?" sorusudur ve hata kaçınılmazdır. Üstelik saldırgan sisteme sahte bir '
        'örnek, örneğin fotoğraf, sunabilir. Bu üç fark, dersin hata oranlarını, canlılık tespitini ve şablon '
        'korumayı neden konu olarak taşıdığını açıklar.',
    ],
    cekirdek=[
        dict(baslik='Doğrulama, eşik ve hata oranları', govde=[
            'Bir doğrulama sistemi her denemede bir benzerlik skoru üretir. Aynı kişiden gelen denemelere '
            '<em>gerçek</em> (genuine), başka kişiden gelenlere <em>sahtekâr</em> (impostor) deneme diyelim. İyi bir '
            'sistemde gerçek skorlar yüksek, sahtekâr skorlar düşüktür; ama iki küme genellikle üst üste biner. Skor '
            'eşiği geçerse kabul edilir. Bu durumda iki ayrı hata vardır.',
            ('tanim', 'FAR ve FRR', '<p><strong>FAR</strong> (false accept rate, yanlış kabul oranı) = eşiği geçen '
             'sahtekâr denemelerin oranı. <strong>FRR</strong> (false reject rate, yanlış ret oranı) = eşiği geçemeyen '
             'gerçek denemelerin oranı. Eşik '
             'yükseltilirse FAR düşer, FRR artar; eşik düşürülürse tersi olur. İkisinin eşit olduğu noktadaki '
             'orana <strong>EER</strong> (equal error rate, eşit hata oranı) denir.</p>'),
            ('ornek', 'Eşiği oynatmak', '<p>On gerçek ve on sahtekâr denemenin skorları (değerler temsilidir). Skor '
             'eşiğe eşit ya da büyükse kabul edilir.</p>'
             '<ul><li>Gerçek: <span class="m">0,91 0,84 0,77 0,95 0,62 0,88 0,71 0,80 0,93 0,55</span></li>'
             '<li>Sahtekâr: <span class="m">0,12 0,35 0,48 0,22 0,67 0,30 0,41 0,58 0,18 0,74</span></li></ul>'
             '<ol class="nt-steps">'
             '<li><strong>Eşik 0,5.</strong> Hiçbir gerçek skor 0,5\'in altında değil: FRR = 0/10 = 0. Sahtekârlardan '
             '0,67, 0,58 ve 0,74 geçer: FAR = 3/10 = 0,3.</li>'
             '<li><strong>Eşik 0,7.</strong> 0,62 ve 0,55 reddedilir: FRR = 2/10 = 0,2. Yalnız 0,74 geçer: '
             'FAR = 1/10 = 0,1.</li>'
             '<li><strong>Eşik 0,8.</strong> Gerçeklerden 0,77, 0,62, 0,71 ve 0,55 reddedilir: FRR = 4/10 = 0,4. '
             'Hiçbir sahtekâr geçmez: FAR = 0.</li>'
             '<li><strong>EER.</strong> 0,65 eşiğinde reddedilen gerçekler 0,62 ve 0,55, geçen sahtekârlar 0,67 ve 0,74: '
             'FRR = FAR = 0,2. Bu veride EER yaklaşık %20\'dir.</li></ol>'
             '<p>Eşiği 0,5\'ten 0,8\'e çıkarırken FAR 0,3\'ten 0\'a indi, FRR 0\'dan 0,4\'e çıktı. Hangi eşiğin '
             'doğru olduğu veriden değil uygulamanın riskinden çıkar.</p>'),
            ('tablo', ['Uygulama', 'Daha pahalı hata', 'Eşik'],
             [['Telefon kilidi', 'Sahibini sürekli reddetmek (FRR)', 'orta; yeniden deneme hakkı var'],
              ['Banka işlemi onayı', 'Yabancıyı kabul etmek (FAR)', 'yüksek'],
              ['Sınır kapısı', 'Yabancıyı geçirmek (FAR)', 'yüksek; reddedilen görevliye yönlendirilir']]),
            'Sistemleri kıyaslarken tek bir eşikteki sayı yetmez. FAR\'ı yatay, FRR\'ı dikey eksene koyup eşiği taramak '
            'bir <em>DET eğrisi</em> (detection error trade-off) verir; eğri orijine ne kadar yakınsa sistem o kadar iyidir. EER bu eğrinin '
            'tek sayıya özetidir.',
            ('hata', '<p>Bir sistem için "%98 doğru" demek. Bu sayı hangi eşikte, hangi veri kümesinde ve hangi '
             'hatanın payıyla ölçüldü belli değildir. Yukarıdaki veride 0,8 eşiğinde FAR sıfırdır ama gerçek '
             'kullanıcıların %40\'ı reddediliyor. Biyometrik başarım FAR ve FRR çiftiyle, ya da DET eğrisiyle '
             'raporlanır.</p>'),
        ]),
        dict(baslik='Şablon ve eşleme', govde=[
            'Ham görüntüyü doğrudan karşılaştırmak işe yaramaz: aynı yüz ışığa, duruşa ve bakış açısına göre piksel piksel çok '
            'farklı görünür. Bu yüzden önce <strong>öznitelik</strong> çıkarılır ve kişi bir <em>şablonla</em> '
            'temsil edilir. Şablonun türü yönteme göre değişir: parmak izinde çizgilerin bittiği ve çatallandığı noktaların konumları '
            '(minütyeler), yüz tanımada derin bir ağın verdiği sayı vektörü (gömme), iriste ikili bir kod. '
            'Eşleyici de şablonun türüne uyar.',
            ('h3', 'Gömme vektörlerinde kosinüs benzerliği'),
            'Yüz ya da ses şablonu bir vektörse en yaygın benzerlik, iki vektörün arasındaki açının kosinüsüdür: '
            '<span class="m">cos(a, b) = a·b / (‖a‖ ‖b‖)</span>. Burada <span class="m">a·b</span> iç çarpım (karşılıklı '
            'bileşenlerin çarpımlarının toplamı), <span class="m">‖a‖</span> ise norm, yani vektörün uzunluğudur. Aynı yönü gösteren vektörler 1, dik olanlar 0 verir.',
            ('ornek', 'İki yüzü karşılaştırmak', '<p>Gösterim için gömme vektörlerini iki boyutlu alalım (değerler '
             'temsilidir). Kayıtlı şablon <span class="m">a = (3, 4)</span>; yeni örnekler '
             '<span class="m">b = (4, 3)</span> ve <span class="m">c = (4, −3)</span>. Kabul eşiği 0,9.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Normlar.</strong> <span class="m">‖a‖ = √(9 + 16) = 5</span>; '
             '<span class="m">‖b‖ = ‖c‖ = 5</span>.</li>'
             '<li><strong>b için.</strong> <span class="m">a·b = 12 + 12 = 24</span>; '
             '<span class="m">cos = 24/25 = 0,96</span> ≥ 0,9: kabul.</li>'
             '<li><strong>c için.</strong> <span class="m">a·c = 12 − 12 = 0</span>; '
             '<span class="m">cos = 0</span> &lt; 0,9: ret.</li></ol>'
             '<p>Gerçek gömmeler 128 ya da 512 boyutludur ama işlem aynıdır.</p>'),
            ('h3', 'İris kodlarında Hamming uzaklığı'),
            'Daugman yönteminde iris dokusu ikili bir koda çevrilir ve iki kod arasındaki bit farklarının oranı '
            'ölçülür. Göz kapağı ya da kirpikle örtülen bitler güvenilmezdir; bunlar bir <em>maskeyle</em> işaretlenir ve '
            'yalnız iki kodda da geçerli bitler sayılır.',
            ('ornek', 'Maskeli Hamming uzaklığı', '<p>16 bitlik iki kod (değerler temsilidir):</p>'
             '<ul><li>a = <span class="m">1011 0011 1010 0101</span>, maske: ilk 12 bit geçerli</li>'
             '<li>b = <span class="m">1011 1011 1000 0101</span>, maske: 16 bitin hepsi geçerli</li></ul>'
             '<ol class="nt-steps">'
             '<li><strong>Ortak geçerli bitler.</strong> İki maskenin kesişimi ilk 12 bittir: 12 bit.</li>'
             '<li><strong>Farklar.</strong> Kodlar yalnız 5. ve 11. bitlerde ayrışır (soldan sayarak); ikisi de '
             'ilk 12 bit içinde: 2 fark.</li>'
             '<li><strong>Uzaklık.</strong> <span class="m">2/12 ≈ 0,17</span>.</li></ol>'
             '<p>Aynı irisin iki ölçümünde uzaklık küçük çıkar; farklı irislerde bitler birbirinden bağımsız '
             'davrandığı için uzaklık 0,5 dolayında kalır. Eşik bu iki dağılımın arasına konur.</p>'),
            ('hata', '<p>Farklı iki kişinin uzaklığının 1\'e yakın olacağını sanmak. Rastgele iki ikili kod bitlerin '
             'yaklaşık yarısında tutar; "tamamen ilgisiz" demek uzaklık 0,5 demektir. 1\'e yakın bir uzaklık, kodun '
             'tersi olduğunu gösterir.</p>'),
        ]),
        dict(baslik='Tanımlamada ölçek, sahtecilik ve skor birleştirme', govde=[
            'Doğrulamada her deneme tek bir karşılaştırmadır; tanımlamada galerideki her şablonla ayrı '
            'karşılaştırma yapılır. Tek karşılaştırmadaki yanlış kabul olasılığı FAR ise, <span class="m">N</span> '
            'şablonlu bir galeride en az bir yanlış eşleşme olasılığı (karşılaştırmaların bağımsız olduğunu varsayarsak) '
            'şudur:',
            ('tanim', 'Galeride yanlış eşleşme', '<p><span class="m">P = 1 − (1 − FAR)<sup>N</sup></span>. '
             '<span class="m">N · FAR</span> küçükken yaklaşık olarak <span class="m">P ≈ N · FAR</span>.</p>'),
            ('ornek', 'Galeri büyüdükçe', '<p>Eşleyicinin FAR\'ı <span class="m">10<sup>−5</sup></span>. Bu, '
             'doğrulama için çok iyi görünür (100 000 denemede ortalama 1 yanlış kabul).</p>'
             '<ol class="nt-steps">'
             '<li><strong>N = 100 000 kişilik galeri.</strong> Beklenen yanlış eşleşme '
             '<span class="m">N · FAR = 1</span>. Olasılık '
             '<span class="m">1 − (1 − 10<sup>−5</sup>)<sup>100000</sup> ≈ 1 − 0,368 = 0,632</span>.</li>'
             '<li><strong>Yani</strong> her aramada yaklaşık %63 ihtimalle masum biri aday çıkar.</li>'
             '<li><strong>Eşleyiciyi 10 kat sıkılaştırınca</strong> (FAR = <span class="m">10<sup>−6</sup></span>) '
             'olasılık <span class="m">1 − (1 − 10<sup>−6</sup>)<sup>100000</sup> ≈ 0,095</span>; hâlâ yaklaşık %10.</li></ol>'
             '<p>Bu yüzden büyük ölçekli tanımlamada eşleyiciler çok düşük FAR\'a ayarlanır, sonuç listesi bir insan '
             'uzmana verilir ve dizinleme ile ön eleme kullanılır.</p>'),
            'Hata oranlarını düşürmenin bir yolu birden çok <em>kipi</em>, yani yüz ve ses gibi farklı biyometrik '
            'özellikleri birleştirmektir. Skorlar farklı ölçeklerde '
            'olabileceğinden önce aynı aralığa getirilir (örneğin min-maks normalleştirme: '
            '<span class="m">(s − min)/(maks − min)</span>), sonra toplanır ya da ortalaması alınır.',
            ('ornek', 'Yüz ve sesin birleştirilmesi', '<p>Yüz skoru zaten 0 ile 1 arasında: 0,80. Konuşmacı skoru '
             '20 ile 80 arasında ölçekleniyor ve bu denemede 62 çıktı.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Normalleştirme.</strong> Ses: <span class="m">(62 − 20)/(80 − 20) = 42/60 = 0,70</span>.</li>'
             '<li><strong>Birleştirme.</strong> Ortalama: <span class="m">(0,80 + 0,70)/2 = 0,75</span>.</li>'
             '<li><strong>Karar.</strong> Eşik 0,7 ise <span class="m">0,75 ≥ 0,7</span>: kabul.</li></ol>'
             '<p>Birleştirmenin asıl kazancı, bir kipin zayıf olduğu durumda (gürültülü ortam, kirli parmak) '
             'ötekinin kararı taşımasıdır; ayrıca saldırganın iki kipi birden taklit etmesi gerekir.</p>'),
            ('hata', '<p>Doğrulamada başarılı bir eşleyicinin büyük bir galeride de aynı başarıyla çalışacağını '
             'sanmak. FAR tek karşılaştırmayı ölçer; galeri büyüdükçe yanlış eşleşme olasılığı yukarıdaki gibi '
             'N ile büyür.</p>'),
            ('h3', 'Sunum saldırıları'),
            'Eşleyici ne kadar iyi olursa olsun, kameraya tutulan bir fotoğraf ya da kalıp parmak onu '
            'kandırabilir. <em>Canlılık tespiti</em> (presentation attack detection) bu saldırıyı ayrı bir sınıflandırma '
            'problemi olarak ele alır: gerçek canlı örnek mi, sahte sunum mu? Kendi hata oranları vardır ve '
            'eşleme hatalarından ayrı raporlanır.',
        ]),
    ],
    ozet=[
        'Biyometrik sistem kayıt (şablon çıkarma), eşleme (benzerlik skoru) ve karar (eşik) adımlarından oluşur; '
        'doğrulama 1:1, tanımlama 1:N sorusudur.',
        'Eşik iki hatayı değiştirir: yükseltince FAR düşer, FRR artar. EER ikisinin eşit olduğu noktadır; sistemler DET '
        'eğrisiyle kıyaslanır ve "%98 doğru" gibi tek sayı yetmez.',
        'Şablonlar eşleyiciye uygun karşılaştırılır: gömme vektörlerinde kosinüs benzerliği, iris kodlarında maskeli '
        'Hamming uzaklığı; farklı kişilerde iris uzaklığı 0,5 dolayındadır.',
        'Galeri büyüdükçe en az bir yanlış eşleşme olasılığı artar: 1 − (1 − FAR)<sup>N</sup>. Bu yüzden tanımlamada FAR çok '
        'daha düşük olmalıdır.',
        'Biyometrik veri kişisel veridir ve değiştirilemez; sunum saldırıları için canlılık tespiti, sızıntı için şablon '
        'koruma gerekir.',
    ],
    sorular=[
        ('Örnekteki skor listeleriyle eşik 0,8 alınırsa FAR ve FRR ne olur? (Gerçek: 0,91 0,84 0,77 0,95 0,62 0,88 0,71 '
         '0,80 0,93 0,55; sahtekâr: 0,12 0,35 0,48 0,22 0,67 0,30 0,41 0,58 0,18 0,74.) Skor eşiğe eşit ya da '
         'büyükse kabul edilsin.',
         'Reddedilen gerçekler 0,77, 0,62, 0,71, 0,55: FRR = 4/10 = 0,4. 0,80 eşiği geçer. Sahtekârlardan '
         'hiçbiri 0,8\'e ulaşmaz: FAR = 0. Eşik yüksek olduğu için hiçbir yabancı girmez ama gerçek kullanıcıların '
         '%40\'ı reddedilir.'),
        ('Kayıtlı şablon <span class="m">a = (1, 2)</span>, yeni örnek <span class="m">b = (2, 1)</span>. Kosinüs '
         'benzerliği kaçtır? Eşik 0,9 ise sonuç nedir?',
         '<span class="m">a·b = 2 + 2 = 4</span>; <span class="m">‖a‖ = ‖b‖ = √5</span>; '
         '<span class="m">cos = 4/5 = 0,8</span> &lt; 0,9: ret.'),
        ('İki 8 bitlik iris kodu: a = 10110010, b = 10010110. Maske: yalnız soldaki ilk 6 bit geçerli (iki kodda da). '
         'Maskeli Hamming uzaklığı kaçtır? Maske yok sayılsaydı ne olurdu?',
         'Kodlar soldan sayınca 3. ve 6. bitlerde ayrışır; ikisi de ilk 6 bit içinde. Maskeli uzaklık 2/6 ≈ 0,33. '
         'Maske yok sayılırsa 2/8 = 0,25 çıkardı; bu örnekte güvenilir olmayan bitleri de saymak uzaklığı olduğundan '
         'küçük gösterir.'),
        ('Bir tanımlama sisteminin FAR\'ı <span class="m">10<sup>−4</sup></span> ve galeri 2 000 kişi. Bir aramada '
         'en az bir yanlış eşleşme olasılığı yaklaşık kaçtır?',
         '<span class="m">1 − (1 − 10<sup>−4</sup>)<sup>2000</sup> ≈ 0,181</span>. Yaklaşık formül '
         '<span class="m">N · FAR = 0,2</span> verir; N · FAR küçük olmadığı için biraz sapma var.'),
        ('Yüz skoru 0,60, konuşmacı skoru 50 (ses skorları 20 ile 80 arasında). Min-maks normalleştirip ortalamasını alın. '
         'Eşik 0,6 ise sonuç nedir?',
         'Ses: <span class="m">(50 − 20)/60 = 0,5</span>. Ortalama <span class="m">(0,6 + 0,5)/2 = 0,55</span> '
         '&lt; 0,6: ret.'),
        ('Bir şirket çalışanlarının parmak izi şablonlarını tek bir sunucuda saklıyor. Sunucu sızarsa parolalardan '
         'farklı olarak ne olur ve ne yapılabilir?',
         'Parmak izi değiştirilemez; sızan şablon sahibinin ömür boyu riskidir. Şablonlar şifreli saklanmalı, '
         'mümkünse cihazda tutulmalı ya da iptal edilebilir biyometri (şablonu geri döndürülemez biçimde dönüştürüp '
         'sızıntıda dönüşümü değiştirmek) gibi şablon koruma yöntemleri kullanılmalıdır.'),
    ],
    ileri=[
        'A. K. Jain, A. Ross ve K. Nandakumar, <em>Introduction to Biometrics</em> (2011): şablon, eşleme, hata oranları ve '
        'sistem tasarımını tek kitapta anlatır.',
        'D. Maltoni, D. Maio, A. K. Jain ve J. Feng, <em>Handbook of Fingerprint Recognition</em> (3. baskı, 2022): '
        'parmak izi ön işleme, minütyeler ve eşlemeyi ayrıntılı işler.',
        'J. Daugman, "How Iris Recognition Works", <em>IEEE Transactions on Circuits and Systems for Video Technology</em> '
        '(2004): iris kodu ve Hamming uzaklığı yönteminin yazarından özet anlatım.',
    ],
)
