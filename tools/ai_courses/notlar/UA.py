# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 21 ders notu, Uzaktan Algılama: spektral imza ve NDVI, piksel sınıflandırma ve harita doğruluğu, değişim tespiti, çözümlü örnekler.',
    lead=('Bir ormanın bu yaz ne kadar küçüldüğünü öğrenmek için dağlara tırmanıp her tepeyi tek tek gezmek gerekmez; '
          'yüzlerce kilometre yukarıdaki bir uydu aynı yeri her birkaç günde bir ölçer. Ama uydu bir fotoğraf değil, her '
          'pikselde birkaç sayı gönderir: farklı dalga boylarında ne kadar ışık yansıdığını. Uzaktan algılama, bu sayıları '
          'bitki, su, toprak ve yapı hakkında güvenilir bilgiye çevirmenin dersidir. Bu not dersi tanıtır ve üç çekirdek '
          'fikri, elle hesaplanabilen küçük örneklerle gösterir.'),
    ciktilar=[
        ('Spektral imza', 'Bir pikselin bant değerlerinden NDVI ve NDWI gibi bir indeksi hesaplamak ve sonucu yorumlamak.'),
        ('Düzeltme', 'Sayısal değeri yansımaya çevirmenin ve atmosfer düzeltmesinin neden gerektiğini bir örnekle göstermek.'),
        ('Sınıflandırma', 'En yakın ortalama (en küçük uzaklık) yöntemiyle bir pikseli bir sınıfa atamak.'),
        ('Harita doğruluğu', 'Karışıklık matrisinden genel doğruluk, üretici ve kullanıcı doğruluğu ile kappa katsayısını '
                             'hesaplamak.'),
        ('Dersin yeri', 'Uzaktan algılamayı görüntü işleme, bilgisayarlı görü, zaman serisi analizi ve tıbbi görüntü '
                        'işlemeden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Sıradan bir fotoğrafta her piksel üç sayı taşır: kırmızı, yeşil ve mavi. Bir uydu görüntüsünde ise piksel on '
        'üç, yüz kadar bant (dar bir dalga boyu aralığı) taşıyabilir ve bunların çoğu gözün görmediği kızılötesi ya da termal bölgelerdedir. Her '
        'bant, yüzeyin o dalga boyunda ne kadar enerji yansıttığının ya da yaydığının ölçümüdür. Bu yüzden görüntü '
        'bir resim olarak değil, <em>yeryüzünün her noktası için bir ölçüm vektörü</em> olarak okunur.',
        'Dersin sorusu iki parçalıdır. Birincisi fizikseldir: aynı yüzey farklı bantlarda neden farklı davranır ve '
        'algılayıcının ölçtüğü sayı gerçek yüzeyi ne kadar yansıtır? İkincisi yöntemseldir: bu sayılardan haritayı '
        '(hangi piksel orman, hangisi su) nasıl çıkarırız ve haritaya ne kadar güveneceğimizi nasıl söyleriz? Ders '
        'boyunca hep aynı zincir izlenir: ölç, düzelt, hesapla, sınıflandır, doğrula.',
        ('h3', 'Dört çözünürlük'),
        'Bir algılayıcıyı tanımlayan dört çözünürlük vardır ve hepsi birbirinden ödün verilerek elde edilir. '
        '<strong>Uzamsal</strong> çözünürlük bir pikselin yerde kapladığı kenar uzunluğudur (10 m, 30 m). '
        '<strong>Spektral</strong> çözünürlük kaç bant olduğu ve bantların ne kadar dar olduğudur. '
        '<strong>Zamansal</strong> çözünürlük uydunun aynı yere dönme sıklığıdır. <strong>Radyometrik</strong> çözünürlük '
        'ölçümün kaç düzeyle kaydedildiğidir (8 bit için 256 düzey, 12 bit için 4096). Geniş alanı sık izlemek için '
        'orta uzamsal çözünürlük, tek bir binayı seçmek için çok yüksek çözünürlük gerekir; bu yüzden "en iyi" '
        'algılayıcı yoktur, soruya uygun algılayıcı vardır.',
    ],
    cekirdek=[
        dict(baslik='Spektral imza, yansıma ve bant indeksleri', govde=[
            'Yüzeyler ışığı dalga boyuna göre farklı yansıtır. <em>Yansıma</em>, gelen ışığın yüzeyden geri dönen oranıdır: '
            '0 hiç, 1 tam yansıma demektir. Sağlıklı bitki yaprağı klorofil nedeniyle kırmızıyı '
            'soğurur, yakın kızılötesini ise yaprak içi yapısından dolayı güçlü yansıtır. Su yakın kızılötesini '
            'neredeyse tamamen soğurur. Çıplak toprak iki bantta da orta düzeyde, birbirine yakın yansıtır. Bir '
            'yüzeyin bantlara göre yansıma eğrisine <em>spektral imza</em> denir. Bu fark, pikselin sayılarına bakarak '
            'yüzeyin ne olduğunu tahmin etmemizi sağlar.',
            ('tanim', 'NDVI ve NDWI', '<p><strong>NDVI</strong> (normalleştirilmiş fark bitki örtüsü indeksi) = '
             '<span class="m">(YKI − K) / (YKI + K)</span>; burada YKI yakın kızılötesi, K kırmızı yansımadır. '
             '<strong>NDWI</strong> (McFeeters biçimi) = <span class="m">(Y − YKI) / (Y + YKI)</span>; burada Y yeşil '
             'banttır. İkisi de −1 ile +1 arasında kalır; oran aldığı için aydınlatma farklarının bir kısmını giderir.</p>'),
            'Algılayıcının kaydettiği şey çoğu zaman bir <em>sayısal değerdir</em> (SD). Ürünler bunu önce yansımaya '
            'çevirir; birçok ürün yansımayı ölçekleyip tamsayı saklar (örneğin 10 000 ile çarpılmış). Aşağıdaki örnekte bu '
            'ölçek kullanılıyor. Yansıma değerleri temsilidir; gerçek yüzeylerde değişir.',
            ('ornek', 'Üç pikselin NDVI ve NDWI değeri', '<p>Üç pikselin düzeltilmiş yansımaları şöyle olsun '
             '(değerler temsilidir). Ölçek 10 000 olduğu için kırmızı bandın SD\'si 500 ise yansıması '
             '<span class="m">500/10 000 = 0,05</span>\'tir.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Piksel</th><th>Yeşil</th><th>Kırmızı</th>'
             '<th>Yakın kızılötesi</th></tr></thead><tbody>'
             '<tr><td>Bitki</td><td>0,08</td><td>0,05</td><td>0,50</td></tr>'
             '<tr><td>Su</td><td>0,08</td><td>0,04</td><td>0,02</td></tr>'
             '<tr><td>Çıplak toprak</td><td>0,22</td><td>0,25</td><td>0,30</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Bitki NDVI.</strong> <span class="m">(0,50 − 0,05)/(0,50 + 0,05) = 0,45/0,55 ≈ 0,82</span>: '
             'yüksek, yoğun yeşil örtü.</li>'
             '<li><strong>Toprak NDVI.</strong> <span class="m">(0,30 − 0,25)/(0,30 + 0,25) = 0,05/0,55 ≈ 0,09</span>: '
             '0\'a yakın, bitkisiz yüzey.</li>'
             '<li><strong>Su NDVI.</strong> <span class="m">(0,02 − 0,04)/(0,02 + 0,04) = −0,02/0,06 ≈ −0,33</span>: '
             'negatif.</li>'
             '<li><strong>Su NDWI.</strong> <span class="m">(0,08 − 0,02)/(0,08 + 0,02) = 0,06/0,10 = 0,60</span>: '
             'pozitif ve yüksek; bitkinin NDWI\'si <span class="m">(0,08 − 0,50)/(0,58) ≈ −0,72</span>, negatiftir.</li></ol>'
             '<p>İki sayı, üç yüzeyi ayırmaya yetti: NDVI yüksekse bitki, 0 civarındaysa toprak, NDWI yüksekse su.</p>'),
            ('h3', 'Atmosfer neden düzeltilir?'),
            'Işık algılayıcıya ulaşana dek atmosferde saçılır ve soğurulur. Saçılan ışık, yüzeyden gelmeyen bir '
            '<em>toz-pus katkısı</em> ekler ve bandı yukarı çeker. Bu katkı kısa dalga boylarında daha büyüktür, ama '
            'kolaylık için iki banda da aynı 0,05 eklendiğini düşünelim.',
            ('hata', '<p>Düzeltilmemiş görüntüde indeksi hesaplayıp tarihleri karşılaştırmak. Yukarıdaki bitki pikselinin '
             'iki bandına da 0,05 pus katkısı eklenirse kırmızı 0,10, yakın kızılötesi 0,55 olur ve '
             '<span class="m">NDVI = 0,45/0,65 ≈ 0,69</span> çıkar; gerçek değer 0,82 idi. Yüzey hiç değişmedi ama '
             'indeks 0,13 düştü. Farklı tarihlerin pus miktarı farklıysa bu sahte "bitki azalması" olarak okunur. '
             'Bu yüzden tarihler karşılaştırılmadan önce atmosfer düzeltmesi yapılmalıdır.</p>'),
        ]),
        dict(baslik='Pikselleri sınıflandırmak ve haritanın doğruluğunu ölçmek', govde=[
            'Ölçüm vektörünü bir sınıfa çevirmek, makine öğrenmesindeki sınıflandırma problemidir ve aynı kalıpla '
            'kurulur: sahadan ya da bilinen alanlardan <em>eğitim pikselleri</em> toplanır, her sınıf için bant '
            'ortalamaları çıkarılır, geri kalan pikseller bu ortalamalara göre etiketlenir. En yalın yöntem '
            '<strong>en küçük uzaklık</strong> (en yakın ortalama) sınıflandırıcısıdır: pikselin ölçüm vektörü '
            'ile her sınıf ortalaması arasındaki Öklid uzaklığı (bant farklarının kareleri toplamının karekökü) hesaplanır ve '
            'en yakın sınıf seçilir.',
            ('ornek', 'Bir pikseli en yakın ortalamayla etiketlemek', '<p>İki bant kullanıyoruz: '
             '(kırmızı, yakın kızılötesi). Eğitim alanlarından çıkan sınıf ortalamaları (değerler temsilidir): '
             'su <span class="m">(0,04; 0,02)</span>, bitki <span class="m">(0,05; 0,50)</span>, toprak '
             '<span class="m">(0,25; 0,30)</span>. Etiketlenecek piksel <span class="m">P = (0,10; 0,40)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Suya uzaklık.</strong> <span class="m">√(0,06² + 0,38²) = √0,148 ≈ 0,385</span>.</li>'
             '<li><strong>Bitkiye uzaklık.</strong> <span class="m">√(0,05² + 0,10²) = √0,0125 ≈ 0,112</span>.</li>'
             '<li><strong>Toprağa uzaklık.</strong> <span class="m">√(0,15² + 0,10²) = √0,0325 ≈ 0,180</span>.</li>'
             '<li><strong>Karar.</strong> En küçük uzaklık bitkiye aittir: P "bitki" olarak etiketlenir.</li></ol>'
             '<p>Başka bir piksel <span class="m">Q = (0,18; 0,33)</span> için uzaklıklar su 0,340, bitki 0,214, toprak '
             '0,076 çıkar; Q toprak olur. Bu yöntem sınıfların ölçüm uzayında birbirinden ayrık kümeler oluşturduğunu '
             'varsayar. Sınıflar iç içeyse en büyük olabilirlik gibi, sınıf dağılımının yayılımını da hesaba katan '
             'yöntemler ya da rastgele orman (Bölüm 3) ve derin öğrenme (Bölüm 5) kullanılır.</p>'),
            'Harita bitince asıl soru başlar: bu harita ne kadar doğru? Cevap, haritadan bağımsız toplanmış '
            '<em>referans noktalarla</em> verilir ve bir karışıklık matrisinde özetlenir. Uzaktan algılama '
            'geleneğinde satırlar haritadaki sınıfı, sütunlar sahada doğrulanan gerçek sınıfı gösterir.',
            ('tanim', 'Harita doğruluğu ölçütleri', '<p><strong>Genel doğruluk</strong> = köşegen toplamı / örnek sayısı. '
             '<strong>Üretici doğruluğu</strong> (bir sınıf için) = köşegen / sütun toplamı: sahada o sınıf olan '
             'yerlerin ne kadarını haritada bulduk? (duyarlılığın karşılığı). <strong>Kullanıcı doğruluğu</strong> = '
             'köşegen / satır toplamı: haritada o sınıf görünen yerlerin ne kadarı sahada gerçekten o sınıf? '
             '(kesinliğin karşılığı). <strong>Kappa</strong> κ = (G − Ş) / (1 − Ş); G genel doğruluk, Ş şansla beklenen '
             'uyumdur: satır ve sütun toplamlarının çarpımlarının toplamının <span class="m">N²</span>\'ye bölümü.</p>'),
            ('ornek', 'Üç sınıflı haritanın karnesi', '<p>100 referans noktası (satır: harita, sütun: gerçek; '
             'değerler temsilidir):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Harita \\ Gerçek</th><th>Orman</th>'
             '<th>Tarla</th><th>Su</th><th>Satır toplamı</th></tr></thead><tbody>'
             '<tr><td><strong>Orman</strong></td><td>40</td><td>6</td><td>0</td><td>46</td></tr>'
             '<tr><td><strong>Tarla</strong></td><td>8</td><td>30</td><td>2</td><td>40</td></tr>'
             '<tr><td><strong>Su</strong></td><td>2</td><td>0</td><td>12</td><td>14</td></tr>'
             '<tr><td><strong>Sütun toplamı</strong></td><td>50</td><td>36</td><td>14</td><td>100</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Genel doğruluk.</strong> <span class="m">(40 + 30 + 12)/100 = 0,82</span>.</li>'
             '<li><strong>Orman.</strong> Üretici <span class="m">40/50 = 0,80</span>; kullanıcı '
             '<span class="m">40/46 ≈ 0,87</span>.</li>'
             '<li><strong>Tarla.</strong> Üretici <span class="m">30/36 ≈ 0,83</span>; kullanıcı '
             '<span class="m">30/40 = 0,75</span>.</li>'
             '<li><strong>Şansla beklenen uyum.</strong> <span class="m">Ş = (46·50 + 40·36 + 14·14)/100² = '
             '3936/10 000 = 0,3936</span>.</li>'
             '<li><strong>Kappa.</strong> <span class="m">κ = (0,82 − 0,3936)/(1 − 0,3936) ≈ 0,70</span>.</li></ol>'
             '<p>Genel doğruluk %82 iken kappa 0,70: kappa, bazı doğruların şansla da tutturulabileceğini hesaba '
             'katar. Tarla kullanıcı doğruluğu en düşük sınıftır: haritada tarla görünen yerlerin dörtte biri başka bir '
             'sınıftır.</p>'),
            ('hata', '<p>Doğruluğu, sınıflandırıcıyı eğitirken kullanılan pikseller üzerinde ölçmek. Eğitim alanları '
             'haritaya zaten uydurulmuştur ve komşu pikseller birbirine çok benzer; sonuç iyimser olur. Referans '
             'noktalar eğitim alanlarından bağımsız, sınıf başına yeterli sayıda ve tercihen sahada ya da daha '
             'ayrıntılı bir kaynakla doğrulanmış olmalıdır.</p>'),
        ]),
        dict(baslik='Değişim tespiti', govde=[
            'Aynı yerin iki tarihteki görüntüsünü karşılaştırmak, uzaktan algılamanın en güçlü kullanımıdır: yanan '
            'orman, taşan nehir, büyüyen kent. Basit yol, iki tarihin indeksini çıkarıp farkına eşik koymaktır. '
            'Orman yangını için yaygın indeks, yakın kızılötesi ile kısa dalga kızılötesinin normalleştirilmiş farkı olan '
            '<strong>NBR</strong> (normalleştirilmiş yanma oranı) indeksidir. Sağlıklı bitki yakın kızılötesini güçlü '
            'yansıtır, kısa dalga kızılötesini az; yanmış alanda bu ters döner.',
            ('tanim', 'NBR ve dNBR', '<p><span class="m">NBR = (YKI − KDKI) / (YKI + KDKI)</span>; KDKI kısa dalga '
             'kızılötesi yansımadır. Yangın şiddeti <span class="m">dNBR = NBR<sub>önce</sub> − NBR<sub>sonra</sub></span> '
             'ile ölçülür. Fark ne kadar büyükse değişim o kadar şiddetlidir.</p>'),
            ('ornek', 'Yanan alanı hektarla ölçmek', '<p>Bir pikselin yangından önceki yansımaları YKI = 0,40 ve '
             'KDKI = 0,10, sonrasında YKI = 0,20 ve KDKI = 0,25 olsun (değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Önce.</strong> <span class="m">NBR = (0,40 − 0,10)/(0,40 + 0,10) = 0,30/0,50 = 0,60</span>.</li>'
             '<li><strong>Sonra.</strong> <span class="m">NBR = (0,20 − 0,25)/(0,20 + 0,25) = −0,05/0,45 ≈ −0,11</span>.</li>'
             '<li><strong>Fark.</strong> <span class="m">dNBR = 0,60 − (−0,11) ≈ 0,71</span>.</li></ol>'
             '<p>Şimdi 4 × 4 piksellik bir kesitin dNBR değerlerine bakalım ve eşiği 0,5 alalım:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>0,05</td><td>0,10</td><td><strong>0,72</strong></td><td><strong>0,80</strong></td></tr>'
             '<tr><td>0,08</td><td><strong>0,65</strong></td><td><strong>0,75</strong></td><td><strong>0,70</strong></td></tr>'
             '<tr><td>0,02</td><td>0,12</td><td><strong>0,68</strong></td><td>0,15</td></tr>'
             '<tr><td>0,04</td><td>0,06</td><td>0,09</td><td>0,10</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Eşik üstü pikseller.</strong> Kalın yazılı 6 piksel 0,5\'i aşıyor.</li>'
             '<li><strong>Piksel alanı.</strong> Sentinel-2\'nin başlıca kısa dalga kızılötesi bantları 20 m çözünürlüktedir; bir piksel '
             '<span class="m">20 × 20 = 400 m²</span>, yani 0,04 ha.</li>'
             '<li><strong>Yanan alan.</strong> <span class="m">6 × 0,04 = 0,24 ha</span>.</li>'
             '<li><strong>Ortalama şiddet.</strong> <span class="m">(0,72 + 0,80 + 0,65 + 0,75 + 0,70 + 0,68)/6 = '
             '4,30/6 ≈ 0,72</span>.</li></ol>'
             '<p>Gerçek bir yangında aynı hesap yüz binlerce pikselle yapılır; mantık değişmez. Eşik, bölgeye ve '
             'bitki türüne göre sahada doğrulanarak seçilir.</p>'),
            ('hata', '<p>Her büyük farkı gerçek değişim sanmak. Bir buğday tarlasının mayısta NDVI\'si 0,75, hasattan sonra '
             'temmuzda 0,20 ise fark 0,55\'tir (değerler temsilidir) ve 0,5\'lik bir değişim eşiğini aşar; oysa tarlada olağan '
             'bir mevsim döngüsü yaşanmıştır. Bulut ve gölge de aynı biçimde sahte değişim üretir. Bu yüzden tarihler '
             'aynı mevsimden seçilir, bulutlu ve gölgeli pikseller hesaptan çıkarılır (maskelenir) ve sonuç mümkünse sahada ya da yüksek çözünürlüklü '
             'bir görüntüyle denetlenir.</p>'),
            'Tek bir fark yerine yıllık bir indeks serisi de çıkarılabilir; zaman serisi analizi bu noktada devreye girer. '
            'Bulutlu bölgelerde optik görüntü yerine radar (SAR, sentetik açıklıklı radar) kullanmak da çözümlerden biridir, çünkü radar '
            'kendi sinyalini gönderir: gece de bulut altında da ölçüm yapar.',
        ]),
    ],
    ozet=[
        'Uydu görüntüsü çok bantlı bir ölçümdür; yüzeyler bantlara göre farklı yansıttığı için her yüzeyin bir '
        'spektral imzası vardır.',
        'NDVI ve NDWI gibi indeksler iki bandın normalleştirilmiş farkıdır; bitkiyi ve suyu birkaç sayıyla ayırır.',
        'Atmosfer düzeltmesi yapılmadan indeksleri tarihler arasında karşılaştırmak, yüzey değişmemişken değişim '
        'gösterebilir.',
        'En yakın ortalama gibi bir sınıflandırıcı pikseli ölçüm uzayındaki en yakın sınıfa atar; harita, bağımsız referans '
        'noktalarla, genel/üretici/kullanıcı doğruluğu ve kappa ile değerlendirilir.',
        'Değişim tespiti iki tarihin indeks farkına eşik koyar; mevsim, bulut ve gölge sahte değişim üretir, '
        'sonuç sahada doğrulanır.',
    ],
    sorular=[
        ('Bir pikselin yansımaları kırmızı 0,08, yakın kızılötesi 0,40. NDVI kaçtır ve piksel hakkında ne '
         'söylenebilir?',
         '<span class="m">NDVI = (0,40 − 0,08)/(0,40 + 0,08) = 0,32/0,48 ≈ 0,67</span>. Yüksek bir değerdir: büyük olasılıkla '
         'sağlıklı bitki örtüsü.'),
        ('Bir pikselde yeşil yansıma 0,06, yakın kızılötesi 0,30. NDWI kaçtır, piksel su olabilir mi?',
         '<span class="m">NDWI = (0,06 − 0,30)/(0,06 + 0,30) = −0,24/0,36 ≈ −0,67</span>. Negatif: su değil; bitki ya da '
         'toprak olasılığı yüksektir (su pikselinde yeşil, yakın kızılötesinden büyük olur).'),
        ('Eğitim alanlarının ortalamaları (kırmızı, yakın kızılötesi) su (0,04; 0,02), bitki (0,05; 0,50), toprak (0,25; 0,30). '
         'En küçük uzaklık yöntemiyle <span class="m">(0,20; 0,35)</span> pikseli hangi sınıf olur?',
         'Uzaklıklar: su <span class="m">√(0,16² + 0,33²) ≈ 0,367</span>; bitki <span class="m">√(0,15² + 0,15²) ≈ 0,212</span>; '
         'toprak <span class="m">√(0,05² + 0,05²) ≈ 0,071</span>. En küçük uzaklık toprağa aittir: piksel toprak olur.'),
        ('İki sınıflı bir haritada karışıklık matrisi (satır: harita, sütun: gerçek) şöyle: haritada A olan yerler için '
         '(gerçek A, gerçek B) = (45, 5), haritada B olan yerler için (10, 40). Genel doğruluğu ve kappa\'yı hesaplayın.',
         'Genel doğruluk <span class="m">(45 + 40)/100 = 0,85</span>. Satır toplamları 50 ve 50, sütun toplamları 55 ve 45: '
         '<span class="m">Ş = (50·55 + 50·45)/100² = 0,50</span>. <span class="m">κ = (0,85 − 0,50)/(1 − 0,50) = 0,70</span>. '
         '(Ayrıca A için kullanıcı doğruluğu 45/50 = 0,90, üretici doğruluğu 45/55 ≈ 0,82.)'),
        ('Yanmış bir alan 20 m çözünürlüklü görüntüde 2500 piksel olarak bulunuyor. Alan kaç hektardır? '
         '1 km² kaç tane 10 m pikselle örtülür?',
         'Bir piksel <span class="m">400 m²</span>; <span class="m">2500 × 400 = 1 000 000 m²</span> = 100 ha (1 km²). '
         '1 km² = 1000 m × 1000 m olduğundan 10 m piksellerle <span class="m">(1000/10)² = 10 000</span> piksel örter.'),
        ('Bir tropik havzada yıl boyunca sık bulut var ve ormansızlaşma aylık izlenmek isteniyor. Optik uydu yeterli '
         'olur mu, başka ne kullanılabilir?',
         'Optik algılayıcı bulutun altını göremediği için aylık seri boşluklarla dolar. Radar (SAR) bulut ve gece '
         'engelini aşar; optik veriyle birleştirilebilir. Optik görüntülerde ise bulutlu pikseller maskelenir ve '
         'yakın günlerin bulutsuz pikselleri tek bir görüntüde birleştirilir (kompozit).'),
    ],
    ileri=[
        'T. M. Lillesand, R. W. Kiefer ve J. W. Chipman, <em>Remote Sensing and Image Interpretation</em> (7. baskı, 2015): '
        'algılayıcıları, spektral davranışı ve görüntü yorumlamayı ders kitabı düzeyinde anlatır.',
        'J. R. Jensen, <em>Remote Sensing of the Environment: An Earth Resource Perspective</em> (2. baskı, 2007): '
        'algılama sistemlerini ve bitki, su, toprak, kent uygulamalarını ayrıntılı işler.',
        'J. A. Richards, <em>Remote Sensing Digital Image Analysis</em> (5. baskı, 2013): sınıflandırma ve '
        'görüntü çözümlemesinin sayısal yöntemlerini matematiksel olarak anlatır.',
    ],
)
