# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 36 ders notu, Gömülü Yapay Zekâ: bellek ve hesap bütçesi, nicemleme, budama ve bilgi damıtma, çözümlü örnekler.',
    lead=('Bir akıllı saat, bilek hareketinden düştüğümüzü hemen ve pili tüketmeden anlamak zorundadır; veriyi sürekli '
          'buluta göndermek pili bitirir, bağlantı kesildiğinde ise hiç yanıt gelmez. Oysa modelleri sunucuda '
          'eğitirken bellek ve enerji aklımıza bile gelmez. Gömülü yapay zekâ bu iki dünya arasındaki köprü dersidir: '
          'eğitilmiş bir modeli birkaç yüz kilobayt belleği olan bir cihaza sığdırmak, hızlı çalıştırmak ve ne kadar '
          'enerji harcadığını ölçmek. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, elle hesaplanabilen örneklerle '
          'gösterir.'),
    ciktilar=[
        ('Kaynak bütçesi', 'Bir evrişim katmanının parametre, işlem ve etkinleştirme belleği maliyetini elle '
                           'hesaplamak.'),
        ('Verimli mimari', 'Standart ve derinlemesine ayrılabilir evrişimin maliyetini karşılaştırıp kazancı '
                           'açıklamak.'),
        ('Nicemleme', 'Ağırlıkları 8 bitlik tamsayıya ölçek çarpanıyla çevirmek, yuvarlama hatasını bulmak ve uç '
                      'değerin etkisini göstermek.'),
        ('Budama ve damıtma', 'Büyüklüğe göre budama uygulamak ve sıcaklığın öğretmen çıktısını nasıl yumuşattığını '
                              'hesaplamak.'),
        ('Dersin yeri', 'Gömülü yapay zekâyı derin öğrenme, GPU programlama, MLOps ve robotikten ayıran noktaları '
                        'söylemek.'),
    ],
    giris=[
        'Derin öğrenme dersinde başarı çoğunlukla doğrulukla ölçülür ve model, hızlı bir sunucu ya da GPU varsayılarak '
        'büyütülür. Gömülü yapay zekâda bu varsayım ortadan kalkar. Cihazın belleği, işlem gücü ve pili sabittir; model '
        'bunların içine sığmak zorundadır. Soru şudur: <em>doğruluğu çok az kaybederek modeli ne kadar küçültebiliriz ve '
        'küçülen model cihazda ne kadar hızlı, ne kadar az enerjiyle çalışır?</em>',
        'Bu yüzden dersin başarım tablosunda yalnızca doğruluk yazmaz. Model boyutu (flash), tepe bellek (SRAM), gecikme ve '
        'enerji de aynı satıra girer. Bir model doğruluğu yüksek olsa bile belleğe sığmıyorsa ya da saniyede bir kez '
        'çalışabiliyorsa kullanılamaz.',
        ('h3', 'Eğitim sunucuda, çıkarım cihazda'),
        'Dersin çoğu yanılgısı bu ayrımda çözülür. Eğitim çoğunlukla sunucuda, 32 bitlik kayan noktayla yapılır; cihaza '
        'giden şey eğitilmiş, ağırlıkları artık değişmeyen bir modeldir ve cihaz yalnızca <em>çıkarım</em> yapar, yani bu '
        'modele yeni veri verip sonucunu hesaplar. Küçültme adımları '
        '(nicemleme, budama, damıtma) bu iki aşama arasına girer. Bu notun üç çekirdek bölümü, bir modelin cihaza '
        'sığıp sığmadığını nasıl ölçeceğimizi ve onu nasıl küçülteceğimizi sırayla anlatır.',
    ],
    cekirdek=[
        dict(baslik='Bellek ve hesap bütçesi: verimli evrişim', govde=[
            'Mikrodenetleyici, işlemcisi ve belleği tek yongada olan küçük, ucuz bir bilgisayardır. İki ayrı belleği vardır. '
            'Ağırlıklar, program gibi, güç kesilince silinmeyen <em>flash</em> belleğe yazılır; ara sonuçlar '
            '(katmanların çıktıları, yani etkinleştirmeler) ise çıkarım sırasında <em>SRAM</em>\'de tutulur ve SRAM çoğu zaman yalnızca '
            'birkaç yüz kilobayttır. Bu yüzden bir katmanın üç şeyini sayarız: parametre sayısı (flash), çarpma-toplama '
            'sayısı (hesap, gecikme ve enerjiyle ilişkili) ve etkinleştirme belleği (SRAM).',
            'Kısa bir hatırlatma: evrişim katmanı, <em>çekirdek</em> denen küçük bir ağırlık karesini görüntü üzerinde '
            'kaydırır ve her konumda altındaki sayılarla çarpıp toplar. Renkli bir görüntünün üç kanalı (kırmızı, yeşil, '
            'mavi) olduğu gibi katmanların girişi ve çıkışı da kanallardan oluşur. Ayrıntısı '
            '<a href="Bolum_05_Derin_Ogrenme.html">Derin Öğrenme</a> bölümündedir.',
            ('tanim', 'Evrişim katmanının maliyeti', '<p>Giriş <span class="m">C<sub>g</sub></span> kanallı, çıkış '
             '<span class="m">C<sub>ç</sub></span> kanallı, çekirdek <span class="m">k × k</span> ise parametre sayısı '
             '<span class="m">k<sup>2</sup> · C<sub>g</sub> · C<sub>ç</sub></span>\'dir (çıkış kanalı başına birer '
             'tane olan eşik (bias) terimleri az olduğu için sayılmaz). Çıkış haritası '
             '<span class="m">H × H</span> ise çarpma-toplama sayısı parametre sayısının <span class="m">H<sup>2</sup>'
             '</span> katıdır, çünkü aynı ağırlıklar her konumda yeniden kullanılır.</p>'),
            'MobileNet ailesinin hilesi <strong>derinlemesine ayrılabilir evrişimdir</strong> (depthwise separable '
            'convolution). Standart evrişim aynı anda hem uzamsal komşuluğu hem de kanallar arası karışımı yapar. Bu '
            'yöntem işi ikiye böler: önce her kanal kendi başına <span class="m">k × k</span> çekirdekle süzülür '
            '(derinlemesine), sonra <span class="m">1 × 1</span> evrişim kanalları karıştırır (noktasal).',
            ('ornek', 'Standart ve ayrılabilir evrişim', '<p>Giriş <span class="m">32 × 32 × 16</span>, çıkış '
             '<span class="m">32 × 32 × 32</span>, çekirdek <span class="m">3 × 3</span>; kenarlara sıfır '
             'eklendiği için çıkış haritası da <span class="m">32 × 32</span> kalır.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Standart evrişim.</strong> Parametre: <span class="m">3 · 3 · 16 · 32 = 4608</span>. '
             'Çarpma-toplama: <span class="m">4608 · 1024 = 4 718 592</span>.</li>'
             '<li><strong>Derinlemesine kısım.</strong> Her giriş kanalı için bir <span class="m">3 × 3</span> çekirdek: '
             '<span class="m">3 · 3 · 16 = 144</span> parametre.</li>'
             '<li><strong>Noktasal kısım.</strong> <span class="m">1 · 1 · 16 · 32 = 512</span> parametre.</li>'
             '<li><strong>Toplam.</strong> <span class="m">144 + 512 = 656</span> parametre; çarpma-toplama '
             '<span class="m">656 · 1024 = 671 744</span>.</li>'
             '<li><strong>Oran.</strong> <span class="m">4608 / 656 ≈ 7,0</span>: hem parametre hem işlem yaklaşık '
             'yedi kat azalır.</li>'
             '<li><strong>Bellek (8 bitlik tamsayıyla).</strong> Ağırlıklar 656 bayt. Etkinleştirmeler: giriş '
             '<span class="m">32 · 32 · 16 = 16 384</span> bayt, çıkış <span class="m">32 · 32 · 32 = 32 768</span> '
             'bayt; katman çalışırken ikisi birlikte SRAM\'de durur, tepe bellek <span class="m">49 152</span> bayt '
             '(48 KB).</li></ol>'
             '<p>Parametre sayısı 4608\'den 656\'ya indi, ama SRAM ihtiyacı değişmedi: tepe bellek '
             'etkinleştirmelerin boyutundan gelir.</p>'),
            'Genel kural: ayrılabilir evrişimin işlem sayısının standart evrişime oranı '
            '<span class="m">1/C<sub>ç</sub> + 1/k<sup>2</sup></span> kadardır (örnekte 1/32 + 1/9 ≈ 0,14); çıkış '
            'kanalı çoksa bu, 3 × 3 çekirdekte yaklaşık 8-9 kat azalma demektir. Verimli mimariler bu yüzden küçük cihazlarda '
            'standart seçimdir.',
            ('hata', '<p>Parametre sayısı azalınca modelin aynı oranda hızlanacağını sanmak. Derinlemesine evrişim bellek '
             'erişimi başına az işlem yapar ve birçok donanımda parametre sayısının önerdiği kadar hızlanmaz; hızı '
             'donanımda ölçmek gerekir. Ayrıca yukarıdaki örnekte görüldüğü gibi tepe SRAM kullanımı parametre '
             'sayısıyla azalmaz.</p>'),
        ]),
        dict(baslik='Nicemleme', govde=[
            'Nicemleme, 32 bitlik kayan noktalı sayıları 8 bitlik tamsayılarla temsil etmektir. Bellek dört kat azalır, '
            'tamsayı aritmetiği çoğu donanımda kayan noktadan hızlı ve düşük enerjilidir; birçok küçük işlemcide kayan '
            'nokta birimi hiç yoktur. Bedeli yuvarlama hatasıdır.',
            ('tanim', 'Simetrik 8 bitlik nicemleme', '<p>Ölçek çarpanı <span class="m">s = max|w| / 127</span>. '
             'Nicemlenmiş değer <span class="m">q = yuvarla(w / s)</span> (−127 ile 127 arasında), geri çevrilmiş '
             'değer <span class="m">ŵ = s · q</span>. Yuvarlama hatası en çok <span class="m">s / 2</span>\'dir.</p>'),
            ('ornek', 'Beş ağırlığı nicemlemek', '<p>Ağırlıklar <span class="m">w = (0,80; −1,27; 0,35; 0,004; −0,503)'
             '</span> ve giriş <span class="m">x = (1, 2, −1, 3, 0,5)</span> olsun.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ölçek.</strong> <span class="m">max|w| = 1,27</span>, <span class="m">s = 1,27 / 127 = 0,01</span>.'
             '</li>'
             '<li><strong>Nicemleme.</strong> <span class="m">q = (80, −127, 35, 0, −50)</span>; '
             '0,004/0,01 = 0,4 sıfıra, −0,503/0,01 = −50,3 ise −50\'ye yuvarlanır.</li>'
             '<li><strong>Hata.</strong> <span class="m">ŵ = (0,80; −1,27; 0,35; 0; −0,50)</span>; mutlak hatalar '
             '<span class="m">0, 0, 0, 0,004, 0,003</span>, hepsi <span class="m">s/2 = 0,005</span>\'in altında.</li>'
             '<li><strong>Çıkış.</strong> Gerçek nokta çarpımı <span class="m">w · x = 0,8 − 2,54 − 0,35 + 0,012 − '
             '0,2515 = −2,3295</span>. Nicemlenmişi <span class="m">ŵ · x = 0,8 − 2,54 − 0,35 + 0 − 0,25 = −2,34</span>. '
             'Fark yaklaşık 0,01: göreli hata %0,5\'in altında.</li></ol>'
             '<p>Bellek bakımından 5 ağırlık 20 bayttan (32 bit) 5 bayta indi.</p>'),
            ('h3', 'Uç değer ölçeği bozar'),
            'Ölçek çarpanını en büyük mutlak değer belirlediği için tek bir uç değer bütün ağırlıkların '
            'çözünürlüğünü düşürür. Aynı ağırlıklara 12,7 değerli altıncı bir ağırlık eklersek '
            '<span class="m">s = 12,7 / 127 = 0,1</span> olur. Şimdi <span class="m">q = (8, −13, 4, 0, −5, 127)</span>; '
            'geri çevrilince −1,27 değeri −1,3\'e, 0,35 değeri 0,4\'e kayar (hatalar 0,03 ve 0,05; önceki en büyük '
            'hata 0,004 idi). Bu yüzden kanal başına ayrı ölçek kullanmak, uç değerleri kırpmak ve '
            '<em>nicemlemeye duyarlı eğitim</em> (eğitim sırasında yuvarlamayı taklit etmek) uygulamada sık başvurulan '
            'çarelerdir.',
            ('hata', '<p>Nicemlemenin doğruluğu mutlaka bozacağını ya da hiç bozmayacağını varsaymak. 8 bitlik '
             'eğitim sonrası nicemleme çoğu modelde doğruluğu çok az düşürür; ama uç değerli katmanlarda ya da 4 bit '
             'gibi daha dar temsillerde kayıp büyüyebilir. Nicemlenmiş modeli her zaman gerçek doğrulama verisinde '
             'yeniden ölçeriz.</p>'),
        ]),
        dict(baslik='Budama ve bilgi damıtma', govde=[
            'Nicemleme sayıyı küçültür; <strong>budama</strong> sayıların kendisini azaltır. Bir ağdaki ağırlıkların '
            'çoğu çıkışa çok az katkı yapar. En basit yöntem <em>büyüklüğe göre budamadır</em>: mutlak değeri en küçük '
            'ağırlıkları sıfırlarız, ardından kalan ağırlıklarla modeli kısaca yeniden eğitiriz.',
            ('ornek', 'Yarıya budama', '<p>Bir nöronun sekiz ağırlığı <span class="m">w = (0,9; −0,05; 0,4; 0,02; −0,7; '
             '0,1; −0,03; 0,3)</span>, girişi <span class="m">x = (1, 2, 0, −1, 1, 3, 2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tam çıkış.</strong> <span class="m">0,9 − 0,1 + 0 − 0,02 − 0,7 + 0,3 − 0,06 + 0,3 = 0,62</span>.</li>'
             '<li><strong>%50 budama.</strong> Mutlak değeri en büyük dört ağırlık kalır: '
             '<span class="m">0,9; 0,4; −0,7; 0,3</span> (1., 3., 5. ve 8. ağırlıklar); diğer dördü sıfırlanır.</li>'
             '<li><strong>Budanmış çıkış.</strong> <span class="m">0,9·1 + 0,4·0 − 0,7·1 + 0,3·1 = 0,5</span>.</li>'
             '<li><strong>Yorum.</strong> Ağırlıkların yarısı gitti, çıkış 0,62\'den 0,5\'e kaydı. Kalan ağırlıklar '
             'yeniden eğitilirse bu fark çoğunlukla kapanır.</li></ol>'),
            ('hata', '<p>Ağırlıkların yarısı sıfır olunca modelin yarı boyutta ve iki kat hızlı olacağını sanmak. '
             'Sıfırlar dağınıksa (yapısız budama) donanım yine de hepsini çarpar ve dosya aynı boyutta kalır; '
             'kazanç için seyrek biçim ve onu destekleyen donanım gerekir. Bütün kanalları ya da filtreleri atan '
             '<em>yapısal budama</em> daha az sıfır üretir ama gerçek hızlanma sağlar.</p>'),
            'Üçüncü yol <strong>bilgi damıtmadır</strong>: küçük bir öğrenci model, büyük bir öğretmen modelin '
            'çıktılarını taklit edecek biçimde eğitilir. Öğretmenin yalnızca doğru sınıfı değil, sınıflar arasındaki '
            'olasılık dağılımını da vermesi önemlidir; bu dağılım sınıfların birbirine benzerliğini taşır. Bu bilgiyi '
            'görünür kılmak için, ham çıktıları toplamı 1 olan olasılıklara çeviren softmax\'a <em>sıcaklık</em> <span class="m">T</span> eklenir: '
            '<span class="m">p<sub>i</sub> = exp(z<sub>i</sub>/T) / Σ exp(z<sub>j</sub>/T)</span>.',
            ('ornek', 'Sıcaklığın etkisi', '<p>Öğretmenin üç sınıf için ham çıktıları (logitler) '
             '<span class="m">z = (5, 2, 1)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>T = 1.</strong> <span class="m">exp(5), exp(2), exp(1) ≈ 148,4; 7,39; 2,72</span>, toplam '
             '158,5. Olasılıklar <span class="m">≈ (0,936; 0,047; 0,017)</span>: olasılığın neredeyse tamamı tek '
             'sınıfta, öteki ikisi zor görülüyor.</li>'
             '<li><strong>T = 4.</strong> Logitler <span class="m">z/T = (1,25; 0,5; 0,25)</span>; üstelleri '
             '<span class="m">≈ 3,49; 1,65; 1,28</span>, toplam 6,42. Olasılıklar '
             '<span class="m">≈ (0,543; 0,257; 0,200)</span>.</li>'
             '<li><strong>Yorum.</strong> Yüksek sıcaklıkta öğretmen "ikinci sınıf üçüncüye göre doğruya daha '
             'yakın" bilgisini görünür kılar. Öğrenci bu yumuşak hedeflerle eğitilince yalnızca doğru etiketi değil, bu '
             'ilişkiyi de öğrenir.</li></ol>'),
            'Uygulamada yöntemler birlikte kullanılır: verimli bir mimari seçilir, öğretmenden damıtılarak eğitilir, '
            'ardından budanır ve 8 bite nicemlenir. Her adımdan sonra doğruluk, boyut ve gecikme birlikte ölçülür.',
        ]),
    ],
    ozet=[
        'Gömülü yapay zekâda model, cihazın belleğine, işlem gücüne ve enerjisine sığmak zorundadır; başarı doğrulukla '
        'birlikte boyut, tepe bellek, gecikme ve enerjiyle ölçülür.',
        'Eğitim sunucuda yapılır, cihazda yalnızca çıkarım çalışır; küçültme adımları bu iki aşamanın arasına girer.',
        'Derinlemesine ayrılabilir evrişim, parametre ve işlemi 3 × 3 çekirdekte yaklaşık yedi ile dokuz kat azaltır; ama '
        'tepe SRAM kullanımı etkinleştirmelerin boyutuna bağlıdır.',
        '8 bitlik nicemleme bellek ihtiyacını dörtte birine indirir; yuvarlama hatası en çok ölçek çarpanının yarısıdır '
        've tek bir uç değer ölçeği büyütüp hatayı artırabilir.',
        'Budama ağırlık sayısını, damıtma model boyutunu azaltır; yapısız sıfırlar donanımda otomatik hız getirmez.',
    ],
    sorular=[
        ('Giriş <span class="m">16 × 16 × 8</span>, çıkış <span class="m">16 × 16 × 16</span>, çekirdek '
         '<span class="m">3 × 3</span> bir evrişim katmanının parametre sayısını standart ve derinlemesine ayrılabilir '
         'biçimde hesaplayın.',
         'Standart: <span class="m">3·3·8·16 = 1152</span>. Ayrılabilir: derinlemesine <span class="m">3·3·8 = 72</span>, '
         'noktasal <span class="m">1·1·8·16 = 128</span>, toplam <span class="m">200</span>. Oran '
         '<span class="m">1152 / 200 = 5,76</span>.'),
        ('Soru 1\'deki katmanın standart biçiminde çarpma-toplama sayısı kaçtır? 8 bitlik tamsayıyla giriş ve çıkış '
         'etkinleştirmeleri birlikte kaç bayt SRAM ister?',
         'Çıkış haritası 16 × 16 = 256 konumdur: <span class="m">1152 · 256 = 294 912</span> çarpma-toplama. Giriş '
         '<span class="m">16·16·8 = 2048</span> bayt, çıkış <span class="m">16·16·16 = 4096</span> bayt; toplam '
         '<span class="m">6144</span> bayt (6 KB).'),
        ('Ağırlıklar <span class="m">(0,6; −0,2; 0,9)</span>. Simetrik 8 bitlik nicemleme için ölçek çarpanını ve '
         'nicemlenmiş değerleri bulun.',
         '<span class="m">s = 0,9 / 127 ≈ 0,00709</span>. <span class="m">0,6/0,00709 ≈ 84,7 → 85</span>; '
         '<span class="m">−0,2/0,00709 ≈ −28,2 → −28</span>; <span class="m">0,9/0,00709 = 127</span>. Yani '
         '<span class="m">q = (85, −28, 127)</span>.'),
        ('Ağırlıklar <span class="m">(1,27; 0,46; −0,234; 0,007)</span>. (a) <span class="m">s = 0,01</span> ile '
         'nicemleyip mutlak hataları bulun. (b) Aynı ağırlıklara 12,7 değerli bir ağırlık eklenirse ölçek 0,1 olur; yeni '
         'nicemlenmiş değerleri ve hataları bulun.',
         '(a) <span class="m">q = (127, 46, −23, 1)</span>; geri çevrilince <span class="m">(1,27; 0,46; −0,23; 0,01)'
         '</span>, hatalar <span class="m">0, 0, 0,004, 0,003</span>. (b) <span class="m">s = 0,1</span> ile '
         '<span class="m">q = (13, 5, −2, 0)</span>; geri çevrilince <span class="m">(1,3; 0,5; −0,2; 0)</span>, hatalar '
         '<span class="m">0,03; 0,04; 0,034; 0,007</span>. Tek uç değer hatayı yaklaşık on kat büyüttü.'),
        ('Yarıya budamayı (mutlak değeri en küçük dört ağırlığı sıfırlamak) <span class="m">w = (0,5; −0,1; 0,3; 0,05; '
         '−0,4; 0,2; −0,02; 0,6)</span> ve <span class="m">x = (1, 1, 1, 1, 1, 1, 1, 1)</span> için uygulayın; tam ve '
         'budanmış çıkışı bulun.',
         'Tam çıkış: <span class="m">0,5 − 0,1 + 0,3 + 0,05 − 0,4 + 0,2 − 0,02 + 0,6 = 1,13</span>. En küçük dört '
         'mutlak değer 0,02, 0,05, 0,1, 0,2; kalanlar <span class="m">0,5; 0,3; −0,4; 0,6</span>. Budanmış çıkış '
         '<span class="m">0,5 + 0,3 − 0,4 + 0,6 = 1,0</span>.'),
        ('Öğretmenin logitleri <span class="m">z = (4, 0)</span>. T = 1 ve T = 2 için öğretmenin olasılıklarını '
         'bulun. Hangisi öğrenciye daha çok bilgi verir?',
         'T = 1: <span class="m">e<sup>4</sup> ≈ 54,6</span>, toplam 55,6; <span class="m">p ≈ (0,982; 0,018)</span>. '
         'T = 2: logitler <span class="m">(2, 0)</span>, <span class="m">e<sup>2</sup> ≈ 7,39</span>, toplam 8,39; '
         '<span class="m">p ≈ (0,881; 0,119)</span>. T = 2 daha yumuşaktır; ikinci sınıfın olasılığı 0,018\'den 0,119\'a '
         'çıkar, yani dağılım öğrenciye daha çok bilgi taşır. İki sınıfta bu etki sınırlıdır; asıl yarar '
         'çok sınıflı problemlerde görülür.'),
    ],
    ileri=[
        'P. Warden ve D. Situnayake, <em>TinyML</em> (2019): mikrodenetleyicide anahtar sözcük algılama ve görüntü '
        'sınıflandırma projelerini baştan sona yürütür.',
        'V. Sze, Y.-H. Chen, T.-J. Yang ve J. Emer, <em>Efficient Processing of Deep Neural Networks</em> (2020): '
        'bellek, veri akışı ve donanım hızlandırıcıların derin ağlara etkisini sistematik anlatır.',
        'S. Han, H. Mao ve W. Dally, "Deep Compression" (ICLR 2016): budama, nicemleme ve kodlamayı birlikte '
        'kullanarak ağları onlarca kat küçülten makale.',
    ],
)
