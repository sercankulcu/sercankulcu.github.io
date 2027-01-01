# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 20 ders notu, Tıbbi Görüntü İşleme: Hounsfield birimi ve pencereleme, bölge büyütme ve Dice katsayısı, görüntü çakıştırma, çözümlü örnekler.',
    lead=('Bir radyolog akciğerin bilgisayarlı tomografi (BT) taramasında bir nodül görür ve üç ay sonraki taramada onun büyüyüp '
          'büyümediğini anlamak ister. Bunun için nodülün sınırını çizmesi, hacmini ölçmesi ve iki taramayı aynı hizaya getirmesi gerekir. '
          'Tıbbi görüntü işleme bu üç işin, yani görüntüyü doğru göstermenin, yapıyı ayırmanın ve görüntüleri '
          'karşılaştırmanın dersidir. Bu not dersi tanıtır ve çekirdek fikirlerini küçük, elle hesaplanabilen sayılarla '
          'gösterir.'),
    ciktilar=[
        ('Piksel değeri', 'Hounsfield birimini soğurma katsayısından hesaplamak; pencere düzeyi ve genişliğiyle bir BT '
                          'değerini ekran gri düzeyine çevirmek.'),
        ('Bölütleme', 'Küçük bir görüntüde bölge büyütmeyi adım adım uygulamak ve toleransın sonucu nasıl değiştirdiğini '
                      'göstermek.'),
        ('Ölçme', 'Dice ve kesişim/birleşim oranını hesaplamak; voksel sayısını ve voksel boyutunu kullanarak hacim '
                  'bulmak.'),
        ('Çakıştırma', 'Kare farklarını en küçük yapan ötelemeyi aramak; yer işaretlerine katı dönüşüm uygulamak ve '
                       'hedef çakıştırma hatasını bulmak.'),
        ('Dersin yeri', 'Tıbbi görüntü işlemeyi görüntü işleme, bilgisayarlı görü, açıklanabilir yapay zekâ ve '
                        'biyoenformatikten ayıran noktaları söylemek.'),
    ],
    giris=[
        'Sıradan bir fotoğrafta piksel, ışığın parlaklığını anlatır ve parlaklığı biraz değiştirmek görüntüyü bozmaz. '
        'Tıbbi görüntüde ise değerlerin fiziksel anlamı vardır: BT\'de bir piksel dokunun X ışınını ne kadar soğurduğunu, '
        'manyetik rezonansta (MR) dokunun manyetik özelliklerini gösterir. Bu yüzden her işlem şu soruyu da sorar: ölçümün anlamını koruyor '
        'muyum?',
        'Dersin sorusu üç adımda özetlenebilir. Önce görüntü doğru okunur ve gösterilir (tıbbi görüntülerin '
        'standart dosya biçimi DICOM ve pencereleme). Sonra '
        'ilgilenilen yapı, örneğin organ ya da tümör ayrılır ve ölçülür (bölütleme). Son olarak aynı hastanın farklı '
        'zamanlardaki ya da farklı cihazlardaki görüntüleri aynı koordinat sistemine oturtulur (çakıştırma). '
        'Başarı da sıradan görüntü işlemeden farklı ölçülür: sonuç bir hekimin çizdiği sınırla ve klinik karar '
        'ölçütleriyle karşılaştırılır.',
        ('h3', 'Piksel mi, voksel mi?'),
        'BT ve MR bir görüntü değil, üst üste dizilmiş kesitlerden oluşan bir <strong>hacim</strong> verir. Hacmin en küçük '
        'öğesi vokseldir ve bir voksel yalnız iki yönde değil üç yönde de boyuta sahiptir; örneğin 0,8 × 0,8 × 2,5 mm. '
        'Kesit kalınlığı çoğu zaman kesit içi piksel aralığından büyüktür. Bir yapının hacmini bulmak için voksel '
        'sayısını bu boyutlarla çarpmak gerekir; boyutları bilmeden yapılan ölçüm yanlış çıkar.',
    ],
    cekirdek=[
        dict(baslik='Hounsfield birimi ve pencereleme', govde=[
            'BT tarayıcısı, X ışınının dokudan geçerken ne kadar zayıfladığını ölçer ve her voksel için bir soğurma '
            'katsayısı <span class="m">μ</span> hesaplar. Bu sayı cihaza ve ışın enerjisine bağlıdır; bu yüzden tarayıcılar '
            'değeri suya göre ölçeklenmiş bir birime çevirir.',
            ('tanim', 'Hounsfield birimi (HU)', '<span class="m">HU = 1000 · (μ − μ<sub>su</sub>) / μ<sub>su</sub></span>. '
             'Su 0 HU, hava yaklaşık −1000 HU olur; yumuşak doku 0 ile 100 arasında, kemik birkaç yüz HU ve üzerindedir.'),
            'Tıbbi görüntüler 12 bit ve üzeri tutulur (örneğin −1024 ile 3071 arası, 4096 düzey); ekran ise 256 gri düzey '
            'gösterir ve göz bu kadar düzeyi zaten ayırt edemez. <strong>Pencereleme</strong> (windowing) HU değerlerinin '
            'bir aralığını 0–255\'e doğrusal olarak yayar. Aralık iki sayıyla verilir: pencere düzeyi '
            '<span class="m">L</span> (merkez) ve pencere genişliği <span class="m">W</span>. '
            '<span class="m">L − W/2</span>\'nin altındaki her şey siyah, <span class="m">L + W/2</span>\'nin üstündeki '
            'her şey beyaz olur: <span class="m">g = 255 · (HU − (L − W/2)) / W</span> (0 ile 255 arasına kırpılarak).',
            ('ornek', 'Soğurma katsayısından pencereye', '<p>Soğurma değerleri temsilidir; suyun katsayısı '
             '<span class="m">μ<sub>su</sub> = 0,20 cm<sup>−1</sup></span> alınıyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Yağ</strong>, <span class="m">μ = 0,18</span>: <span class="m">HU = 1000 · (0,18 − 0,20)/0,20 = −100</span>.</li>'
             '<li><strong>Yumuşak doku</strong>, <span class="m">μ = 0,208</span>: <span class="m">HU = 1000 · 0,008/0,20 = 40</span>.</li>'
             '<li><strong>Kemik</strong>, <span class="m">μ = 0,38</span>: <span class="m">HU = 1000 · 0,18/0,20 = 900</span>.</li>'
             '<li><strong>Yumuşak doku penceresi</strong>, <span class="m">L = 40, W = 400</span>: aralık '
             '<span class="m">[−160, 240]</span>. Yağ için <span class="m">g = 255 · (−100 + 160)/400 ≈ 38</span>; doku için '
             '<span class="m">255 · 200/400 = 127,5 ≈ 128</span>; HU 70 olan bir lezyon için '
             '<span class="m">255 · 230/400 ≈ 147</span>; kemik 240\'ın üstünde olduğundan 255 (beyaz).</li>'
             '<li><strong>Akciğer penceresi</strong>, <span class="m">L = −600, W = 1500</span>: aralık '
             '<span class="m">[−1350, 150]</span>. Akciğer dokusu (−800 HU) için '
             '<span class="m">g = 255 · 550/1500 = 93,5</span>; yumuşak doku (40 HU) için '
             '<span class="m">255 · 1390/1500 ≈ 236</span>, yani neredeyse beyaz.</li></ol>'
             '<p>Aynı 40 HU\'luk doku bir pencerede orta gri (128), ötekinde neredeyse beyaz (236) görünür. '
             'Yağ ile doku arasındaki 140 HU\'luk fark yumuşak doku penceresinde 89 gri düzeye yayılırken, akciğer '
             'penceresinde yalnız 24 gri düzeyle gösterilir. Dar pencere küçük farkları büyütür, geniş pencere '
             'çok farklı dokuları aynı görüntüde tutar.</p>'),
            'Radyolog bu yüzden aynı kesite akciğer, yumuşak doku ve kemik pencerelerinden bakar. Pencere yalnız '
            '<em>gösterimi</em> değiştirir; veri 12 bitlik hâliyle durur. Ölçüm ve model eğitimi için ise ilk HU değerleri '
            'ya da bilinçle seçilmiş bir pencere kullanılır.',
            ('hata', '<p>Pencerelenmiş, 8 bitlik bir görüntüyü kaydedip sonra "HU değerleri" gibi kullanmak. Pencere '
             'dışındaki her değer 0 ya da 255\'e kırpılmıştır ve geri getirilemez: yukarıdaki yumuşak doku penceresinde '
             '300 HU\'luk bir madde ile 900 HU\'luk kemik aynı beyaz olur. Ölçüm için orijinal DICOM değerleri '
             'saklanır.</p>'),
        ]),
        dict(baslik='Bölütleme ve Dice katsayısı', govde=[
            'Bölütleme, her vokseli bir sınıfa atamaktır; en basit biçimiyle "tümör" ya da "tümör değil". Sonuç bir '
            '<em>maske</em>dir: ilgilenilen voksellerde 1, diğerlerinde 0. Klasik yöntemlerin en sezgisel olanı '
            '<strong>bölge büyütmedir</strong>: kullanıcı tümörün içine bir tohum koyar; tohumun komşuları, değeri '
            'tohumdan en çok <span class="m">T</span> farklıysa bölgeye katılır, katılanların komşuları da aynı kuralla '
            'incelenir ve katılacak komşu kalmayınca durulur.',
            ('ornek', 'Beşe beş bir kesitte bölge büyütme', '<p>Kontrast madde verilerek alınmış bir kesitin küçük bir bölümü (değerler '
             'temsilidir). Tümör parlak, çevresi koyu:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><tbody>'
             '<tr><td>40</td><td>42</td><td>45</td><td>41</td><td>38</td></tr>'
             '<tr><td>39</td><td><strong>85</strong></td><td><strong>90</strong></td><td>44</td><td>40</td></tr>'
             '<tr><td>41</td><td><strong>88</strong></td><td><strong>92</strong></td><td><strong>87</strong></td><td>43</td></tr>'
             '<tr><td>40</td><td>43</td><td><strong>86</strong></td><td>41</td><td>42</td></tr>'
             '<tr><td>38</td><td>40</td><td>41</td><td>39</td><td>40</td></tr></tbody></table></div>'
             '<p>Tohum ortadaki 92, komşuluk dört yönlü (üst, alt, sol, sağ), tolerans <span class="m">T = 10</span>: '
             'katılma aralığı <span class="m">82–102</span>.</p>'
             '<ol class="nt-steps">'
             '<li>Tohumun komşuları 90 (üst), 88 (sol), 87 (sağ) ve 86 (alt). Dördü de aralıktadır, hepsi katılır.</li>'
             '<li>90\'ın yeni komşuları 45 (üst) ve 44 (sağ); 88\'in 41 ve 43; 87\'nin 44, 43 ve 41; 86\'nın 43, 41 '
             've 41. Bunların hiçbiri 45\'i geçmez, 82\'ye ulaşmaz, katılmaz. Tek istisna 90\'ın ve 88\'in ortak '
             'komşusu olan sol üstteki 85\'tir: aralıktadır, katılır.</li>'
             '<li>85\'in komşuları 42, 39, 88 ve 90: yeni katılan yok, büyütme durur.</li>'
             '<li>Bölge 6 pikseldir: 85, 90, 88, 92, 87, 86.</li></ol>'
             '<p>Bazı sürümler komşuyu tohumla değil, bölgenin o andaki ortalamasıyla karşılaştırır; sunumdaki Dene slaytı '
             'böyle çalışır.</p>'
             '<p>Uzmanın çizdiği maske bu 6 pikselin tümünü ve 90\'ın sağındaki 44\'lük pikseli, yani 7 pikseli içersin. '
             'İki maskenin kesişimi 6 pikseldir.</p>'),
            ('tanim', 'Dice katsayısı ve IoU', '<p>İki maske <span class="m">A</span> (algoritma) ve <span class="m">B</span> '
             '(uzman) olsun. <span class="m">Dice = 2 |A ∩ B| / (|A| + |B|)</span>; '
             '<span class="m">IoU = |A ∩ B| / |A ∪ B|</span> (kesişim bölü birleşim). İkisi de 0 (hiç örtüşme) ile 1 '
             '(tam örtüşme) arasındadır ve <span class="m">Dice = 2·IoU / (1 + IoU)</span> bağıntısıyla birbirine '
             'çevrilir.</p>'),
            'Örnekte <span class="m">|A| = 6</span>, <span class="m">|B| = 7</span>, <span class="m">|A ∩ B| = 6</span>: '
            '<span class="m">Dice = 2·6/(6 + 7) = 12/13 ≈ 0,92</span>; birleşim 7 piksel olduğundan '
            '<span class="m">IoU = 6/7 ≈ 0,86</span>. Hacim de bölütlemeden gelir: voksel boyutu 1 × 1 × 3 mm ise bir '
            'voksel 3 mm³\'tür; 6 voksel 18 mm³ eder. Radyoterapide, tümör izleminde ve beyin MR\'ında bölge hacimleri bu '
            'şekilde bulunur.',
            ('h3', 'Neden doğruluk değil de Dice?'),
            'Bir lezyon taranan hacmin çok küçük bir kısmıdır. Hiçbir şey bulmayan, tümüyle boş bir maske bile voksellerin '
            'çoğunu doğru sınıflar; doğruluk yüksek çıkar ama Dice 0\'dır. Bölütlemede başarı bu yüzden yalnız lezyonun '
            'kendisine bakan ölçütlerle (Dice, IoU, yüzey uzaklığı) raporlanır.',
            ('hata', '<p>Toleransı büyüterek "daha iyi" sonuç beklemek. Aynı örnekte <span class="m">T = 50</span> '
             'alınırsa katılma aralığı 42–142 olur; çevredeki 42, 43, 44, 45 gibi değerler de katılır ve bölge 12 piksele '
             'sızar. Bu durumda <span class="m">Dice = 2·7/(12 + 7) ≈ 0,74</span>\'e düşer. Tolerans görüntüye göre '
             'ayarlanır; gürültü giderme önce yapılır ve sonuç her zaman uzman maskesiyle karşılaştırılır.</p>'),
        ]),
        dict(baslik='Görüntü çakıştırma', govde=[
            'Aynı hastanın iki taraması hiçbir zaman aynı konumda alınmaz: hasta biraz kaymış, dönmüş, nefesini farklı '
            'tutmuş olabilir. <strong>Çakıştırma</strong> (registration), bir <em>hareketli</em> görüntüyü, bir '
            '<em>sabit</em> görüntüyle aynı koordinat sistemine getiren dönüşümü bulmaktır. Dönüşüm katı olabilir (yalnız '
            'öteleme ve dönme), ya da dokunun esnemesini de anlatan esnek olabilir. Bulma işi bir eniyileme '
            'problemidir: dönüşümü değiştir, iki görüntünün ne kadar benzediğini bir <em>benzerlik ölçütüyle</em> '
            'ölç, ölçütü en iyi yapan dönüşümü seç.',
            ('tanim', 'Benzerlik ölçütleri', '<p>Aynı cihazla alınan görüntülerde karelerin farkları toplamı '
             '(<span class="m">SSD = Σ (f<sub>i</sub> − m<sub>i</sub>)<sup>2</sup></span>) kullanılır; en küçük olduğu '
             'dönüşüm en iyisidir. BT ile MR gibi farklı yöntemlerde aynı doku farklı parlaklıkta görünür; bu '
             'yüzden iki parlaklık dağılımı arasındaki ortak bilgiye dayanan ölçütler (karşılıklı bilgi) kullanılır.</p>'),
            ('ornek', 'Bir boyutlu bir profilde öteleme bulmak', '<p>Sabit görüntüden alınan bir profil '
             '<span class="m">f = [0, 1, 5, 9, 5, 1, 0, 0]</span>, hareketli görüntüden alınan '
             '<span class="m">m = [0, 0, 0, 1, 5, 9, 5, 1]</span>. Hareketli profil, sabitin sağa kaymış bir kopyası '
             'gibi görünüyor. <span class="m">f<sub>i</sub></span> ile <span class="m">m<sub>i+s</sub></span> '
             'karşılaştırılır (yani <span class="m">m</span> sola <span class="m">s</span> kadar çekilir); yalnız '
             'üst üste binen noktalarda ortalama kare farkı hesaplanır.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>s</th><th>Örtüşen nokta</th>'
             '<th>Kare farkları toplamı</th><th>Ortalama</th></tr></thead><tbody>'
             '<tr><td>0</td><td>8</td><td>180</td><td>22,5</td></tr>'
             '<tr><td>1</td><td>7</td><td>66</td><td>9,43</td></tr>'
             '<tr><td>2</td><td>6</td><td>0</td><td>0</td></tr>'
             '<tr><td>3</td><td>5</td><td>65</td><td>13</td></tr>'
             '<tr><td>4</td><td>4</td><td>153</td><td>38,25</td></tr></tbody></table></div>'
             '<p>Örneğin <span class="m">s = 0</span> için farklar <span class="m">0, −1, 5, 8, 0, −8, −5, −1</span>; '
             'kareleri toplamı <span class="m">0 + 1 + 25 + 64 + 0 + 64 + 25 + 1 = 180</span>. '
             '<span class="m">s = 2</span> için iki profil birebir örtüşür, fark sıfırdır. Yani hareketli görüntü '
             '2 piksel sağa kaymıştır ve çakıştırma onu 2 piksel sola çeker.</p>'),
            'Gerçek çakıştırma aynı mantığı üç boyutta, dönmelerle birlikte ve çok sayıda parametreyle uygular. Bütün '
            'dönüşümleri tek tek denemek mümkün olmadığından gradyan inişi gibi bir eniyileme yöntemi kullanılır. Dönüşümü '
            'yer işaretlerinden (iki görüntüde elle ya da otomatik işaretlenen aynı anatomik noktalar) bulmak da '
            'mümkündür. Sonucun kalitesi <strong>hedef çakıştırma hatası</strong> (TRE) ile ölçülür: çakıştırmada '
            'kullanılmamış bir noktanın dönüşüm sonrası konumu ile gerçek konumu arasındaki uzaklık.',
            ('hata', '<p>Benzerlik ölçütü iyileşti diye çakıştırmanın doğru olduğunu varsaymak. İki görüntüde '
             'ortak yapı azsa ya da ölçüt birden çok iyi çözüm veriyorsa eniyileme yanlış bir yerde durabilir. '
             'Sonuç, çakıştırmada kullanılmamış yer işaretlerinde TRE ile ve gözle denetlenir.</p>'),
        ]),
    ],
    ozet=[
        'Tıbbi görüntüde piksel değerlerinin fiziksel anlamı vardır; BT değerleri suya göre ölçeklenen Hounsfield '
        'biriminde verilir ve bir hacmi oluşturan öğe vokseldir.',
        'Pencereleme, HU aralığını 0–255\'e yayarak yalnız gösterimi değiştirir; pencere düzeyi ve genişliği hangi '
        'dokunun görüneceğini belirler, orijinal veri saklanmalıdır.',
        'Bölütleme voksellere sınıf atar; bölge büyütmede tolerans sonucu doğrudan belirler. Hacim, voksel sayısı ile '
        'voksel boyutunun çarpımıdır.',
        'Bölütleme Dice ya da IoU ile uzman maskesine göre ölçülür; küçük lezyonlarda doğruluk yanıltıcı olduğundan '
        'tek başına kullanılmaz.',
        'Çakıştırma, benzerlik ölçütünü en iyi yapan dönüşümü arar; başarı, kullanılmamış yer işaretlerinde hedef '
        'çakıştırma hatasıyla denetlenir.',
    ],
    sorular=[
        ('Suyun soğurma katsayısı 0,20, bir maddenin katsayısı 0,30 cm<sup>−1</sup> ise maddenin HU değeri nedir? '
         'Katsayısı 0,12 olan, hava içeren bir doku için de hesaplayın.',
         '<span class="m">HU = 1000 · (0,30 − 0,20)/0,20 = 500</span>. Hava içeren doku için '
         '<span class="m">1000 · (0,12 − 0,20)/0,20 = −400</span>. Katsayı sudan küçükse HU negatif olur.'),
        ('Yumuşak doku penceresinde (<span class="m">L = 40, W = 400</span>) HU değeri 140, 300 ve −200 olan voksellerin '
         'gri düzeyi nedir?',
         'Aralık <span class="m">[−160, 240]</span>. 140 için <span class="m">255 · 300/400 = 191,25 ≈ 191</span>. '
         '300, 240\'ın üstündedir, 255 olur. −200, −160\'ın altındadır, 0 olur.'),
        ('Algoritmanın maskesi 50, uzmanınki 60 vokseldir ve ikisi 40 vokselde örtüşür. Dice ve IoU nedir?',
         '<span class="m">Dice = 2·40/(50 + 60) = 80/110 ≈ 0,73</span>. Birleşim <span class="m">50 + 60 − 40 = 70</span>, '
         '<span class="m">IoU = 40/70 ≈ 0,57</span>.'),
        ('Voksel boyutu 0,8 × 0,8 × 2,5 mm olan bir BT\'de bölütlenen bir organ 12 500 vokseldir. Hacmi kaç mL\'dir? '
         '(1 mL = 1000 mm³)',
         'Bir voksel <span class="m">0,8 · 0,8 · 2,5 = 1,6 mm³</span>. Hacim <span class="m">12 500 · 1,6 = 20 000 mm³ = '
         '20 mL</span>. Kesit kalınlığını (2,5) unutup yalnız 0,64 ile çarpmak sonucu 2,5 kat küçük verirdi.'),
        ('Sabit görüntüde iki yer işareti A′ = (1, 1) ve B′ = (−1, 2); hareketli görüntüde A = (2, 0) ve B = (2, 2). '
         'Hareketli noktalara önce 90° saat yönünün tersine dönme <span class="m">(x, y) → (−y, x)</span>, sonra '
         '<span class="m">(1, −1)</span> ötelemesi uygulanıyor. Dönüşüm sonrası noktalar nerededir ve B için hata kaçtır?',
         'A: dönme <span class="m">(0, 2)</span>, öteleme <span class="m">(1, 1)</span>; A′ ile tam örtüşür (hata 0). '
         'B: dönme <span class="m">(−2, 2)</span>, öteleme <span class="m">(−1, 1)</span>; B′ = (−1, 2) olduğundan '
         'fark <span class="m">(0, −1)</span>, hata 1 birimdir.'),
        ('Bir BT hacminde 1 000 000 voksel var ve lezyon 100 voksel. Hiçbir şey bulmayan boş bir maskenin doğruluğu ve '
         'Dice\'ı nedir? Bu neyi gösterir?',
         'Doğru sınıflanan voksel 999 900: doğruluk <span class="m">999 900/1 000 000 = %99,99</span>. Kesişim 0 '
         'olduğundan <span class="m">Dice = 0</span>. Lezyon hacmin çok küçük bir parçası olduğundan doğruluk bölütleme '
         'başarısını göstermez; Dice gibi lezyona bakan ölçütler kullanılır.'),
    ],
    ileri=[
        'P. Suetens, <em>Fundamentals of Medical Imaging</em> (3. baskı, 2017): X ışını, BT, MR ve ultrason fiziğini '
        've görüntünün nasıl oluştuğunu anlatır.',
        'I. Bankman (ed.), <em>Handbook of Medical Image Processing and Analysis</em> (2. baskı, 2008): bölütleme, '
        'çakıştırma ve nicelleştirme yöntemlerini bölüm bölüm ele alan geniş bir başvuru kitabıdır.',
        'G. Litjens ve diğerleri, "A Survey on Deep Learning in Medical Image Analysis", <em>Medical Image Analysis</em> '
        '42 (2017): derin öğrenmenin tıbbi görüntüdeki sınıflandırma, bölütleme ve çakıştırma uygulamalarını derler.',
    ],
)
