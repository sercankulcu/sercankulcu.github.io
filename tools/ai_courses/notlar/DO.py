# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Yapay Zekâ ve Veri Dersleri Rehberi Bölüm 5 ders notu: Derin Öğrenme dersinin sorusu ve temel kavramları; '
             'evrişim ve havuzlama, momentum ve Adam ile normalizasyon, öz dikkat ve dönüştürücüler; çözümlü örnekler, '
             'komşu derslerle örtüşme ve ayrışma.'),
    lead=('Bir telefon uygulaması yaprak fotoğrafından bitki hastalığını tanıyacaksa mühendis hastalığı anlatan kuralları ya da '
          'öznitelikleri tek tek yazmaz; fotoğrafları ve etiketlerini bir ağa verir, ağ kenarı, dokuyu ve lekeyi kendisi '
          'öğrenir. Derin öğrenme bu fikrin dersidir: ham veriden katman katman temsil öğrenmek. Bu not dersi tanıtır ve '
          'üç çekirdek fikri küçük, elle hesaplanabilen örneklerle gösterir: görüntüde evrişim ve havuzlama, derin bir ağı '
          'kararlı biçimde eğitme araçları ve dönüştürücülerin kalbindeki öz dikkat.'),
    ciktilar=[
        ('Temsil öğrenme', 'Derin öğrenmeyi elle öznitelik tasarlamaktan ayıran fikri, yani katmanların ham veriden giderek '
                           'soyut temsiller öğrenmesini, örnekle açıklamak.'),
        ('Evrişim ve havuzlama', 'Küçük bir görüntüye süzgeç uygulayıp çıktı boyutunu ve parametre sayısını hesaplamak; '
                                 'havuzlamayı elle yapmak.'),
        ('Eğitim araçları', 'SGD, momentum ve Adam güncellemelerini birkaç adım hesaplamak; toplu normalizasyonu ve '
                            'artık bağlantıyı neden kullandığımızı söylemek.'),
        ('Dikkat', 'Üç öğelik bir dizide öz dikkat ağırlıklarını ve çıktısını hesaplamak; dönüştürücülerde konum '
                   'bilgisinin neden ayrıca verildiğini açıklamak.'),
        ('Dersin yeri', 'Derin öğrenmeyi yapay sinir ağlarından, klasik makine öğrenmesinden, bilgisayarlı görüden ve '
                        'üretken modellerden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Klasik makine öğrenmesinde işin büyük kısmı öznitelik tasarlamaktır: görüntüden kenar histogramı, metinden kelime '
        'sayıları çıkarılır, model bu özniteliklerin üzerine kurulur. Derin öğrenmede model ham veriyi (piksel, ses '
        'örneği, kelime) doğrudan alır ve ara öznitelikleri, yani <em>temsilleri</em>, eğitim sırasında kendisi bulur. '
        'İlk katmanlar basit örüntüleri (kenar, ses frekansı), sonraki katmanlar bunların birleşimlerini (köşe, göz, hece), '
        'son katmanlar ise sınıfı belirleyen soyut kavramları (yaprak lekesi, kelime anlamı) yakalar.',
        'Bu yaklaşımı pratik kılan üç şeydir: çok büyük etiketli veri, paralel hesaplayan GPU\'lar ve eğitilebilen mimariler. '
        'Fikirlerin çoğu onlarca yıllıktır; 2012\'deki sıçramayı aynı fikirlerin bu üç kaynakla buluşması getirdi. Bu '
        'nedenle ders yalnızca "daha çok katman" demek değildir. Her mimari bir <em>varsayımı</em> koda döker: evrişimli '
        'ağ "aynı örüntü görüntünün her yerinde olabilir" der, yinelemeli ağ "dizi sırayla okunur" der, dönüştürücü '
        '"her öğe, gerekirse çok uzaktaki öğelere doğrudan bakabilir" der. Doğru varsayımı seçmek, derinliğin kendisinden '
        'daha önemlidir.',
        ('h3', 'Dersin yöntemi'),
        'Ders üç parçaya ayrılabilir: <strong>mimariler</strong> (evrişimli ağlar, yinelemeli ağlar, dönüştürücüler), '
        '<strong>eğitim teknikleri</strong> (eniyileyiciler, normalizasyon, dropout, veri artırma) ve '
        '<strong>aktarım</strong> (önceden eğitilmiş modeli yeni göreve uyarlamak). Geri yayılım ve gradyan inişi '
        '<a href="Bolum_04_Yapay_Sinir_Aglari.html">Yapay Sinir Ağları</a> dersinden bilinen kabul edilir; kayıp, '
        'genelleme ve doğrulama kümesi ise <a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a> dersinden gelir. '
        'Ders bu temelin üstüne mimari ve eğitim pratiği ekler.',
    ],
    cekirdek=[
        dict(baslik='Evrişim ve havuzlama', govde=[
            'Bir görüntüyü sıradan bir tam bağlı ağa vermek iki sorun doğurur. Birincisi parametre sayısıdır: 28×28 '
            'boyutunda küçücük bir görüntüden 24×24×6 = 3456 değerlik bir ara çıktı üretmek tam bağlı katmanda '
            '784 · 3456 = 2.709.504 ağırlık ister. İkincisi, bir örüntünün (örneğin dikey kenar) görüntünün her yerinde '
            'aynı anlama gelmesine karşın bu katmanın her konum için ayrı şey öğrenmesidir. <strong>Evrişim</strong> iki '
            'sorunu birlikte çözer: küçük bir <em>süzgeç</em> (çekirdek) görüntü üzerinde kayar ve her konumda aynı '
            'ağırlıklarla bir toplam hesaplar. Ağırlıklar konumlar arasında paylaşılır.',
            ('tanim', 'Evrişim (kuramsal olarak çapraz ilinti)', '<span class="m">n × n</span> bir görüntüye '
             '<span class="m">k × k</span> bir süzgeç adım <span class="m">s</span> ve her kenarda <span class="m">p</span> '
             'sıfır dolgusuyla uygulanırsa çıktı kenarı <span class="m">(n − k + 2p)/s + 1</span> olur. Her çıktı '
             'değeri, süzgeçle üstüne oturduğu görüntü penceresinin elemanlar arası çarpımlarının toplamıdır. '
             'Kütüphaneler süzgeci çevirmez; bu işlem matematikte çapraz ilinti, derin öğrenmede ise "evrişim" diye anılır.'),
            ('ornek', 'Dikey kenar süzgeci', '<p>5×5 bir ikili görüntüde sol iki sütun 1, kalanlar 0; yalnızca üçüncü ve '
             'dördüncü satırlarda üçüncü sütun da 1 (kenar düz olmasın). Süzgeç, her satırı '
             '<span class="m">[1, 0, −1]</span> olan 3×3 bir çekirdektir; adım 1, dolgu yok, yani çıktı '
             '<span class="m">(5 − 3)/1 + 1 = 3</span> kenarlıdır.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Görüntü</th><th></th><th></th><th></th><th></th>'
             '</tr></thead><tbody><tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td></tr>'
             '<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td></tr></tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Sol üst pencere</strong> (satır 1–3, sütun 1–3): üç satırın katkıları '
             '<span class="m">(1 + 0 − 0) + (1 + 0 − 0) + (1 + 0 − 1) = 1 + 1 + 0 = 2</span>.</li>'
             '<li><strong>Üst orta pencere</strong> (sütun 2–4): <span class="m">(1 − 0) + (1 − 0) + (1 − 0) = 3</span>.</li>'
             '<li><strong>Üst sağ pencere</strong> (sütun 3–5): <span class="m">0 + 0 + (1 − 0) = 1</span>.</li>'
             '<li><strong>Öteki altı pencere</strong> aynı yolla hesaplanır. Çıktı '
             '<span class="m">[[2, 3, 1], [1, 3, 2], [1, 3, 2]]</span> olur: orta sütundaki büyük değerler 1\'den 0\'a '
             'geçilen kenarı gösterir.</li>'
             '<li><strong>Havuzlama.</strong> Başka bir 4×4 öznitelik haritası '
             '<span class="m">[[1,3,2,0],[4,2,0,1],[0,1,5,2],[2,3,1,1]]</span> verilsin. Örtüşmeyen 2×2 pencerelerde en '
             'büyük değer alınırsa (<em>maksimum havuzlama</em>) sonuç <span class="m">[[4, 2], [3, 5]]</span>; ortalama '
             'alınırsa <span class="m">[[2,5; 0,75], [1,5; 2,25]]</span> olur. Boyut dörtte bire iner.</li></ol>'
             '<p>Gerçek bir ağda süzgeç elle yazılmaz; ağırlıkları eğitimle öğrenilir. İlk katmandaki süzgeçler çoğunlukla '
             'kenar ve renk geçişi bulucularına dönüşür.</p>'),
            ('tablo', ['Katman', 'Çıktı boyutu', 'Parametre sayısı'],
             [['Girdi', '28 × 28 × 1', '0'],
              ['Evrişim 5×5, 6 süzgeç', '24 × 24 × 6', '5·5·1·6 + 6 = 156'],
              ['Maksimum havuzlama 2×2', '12 × 12 × 6', '0'],
              ['Evrişim 5×5, 16 süzgeç', '8 × 8 × 16', '5·5·6·16 + 16 = 2416'],
              ['Maksimum havuzlama 2×2', '4 × 4 × 16', '0']]),
            'Tablo LeNet tarzı küçük bir ağı gösterir. İlk evrişim katmanı yalnızca 156 parametreyle '
            'çalışır; aynı çıktıyı tam bağlı katman 2,7 milyon ağırlıkla üretirdi. Havuzlamanın öğrenilen parametresi yoktur; '
            'boyutu küçültür ve özniteliğin birkaç piksel kaymasına karşı dayanıklılık verir. Katman katman ilerledikçe '
            'görüntü küçülür, süzgeç sayısı artar: uzamsal ayrıntı soyut özniteliğe dönüşür.',
            ('hata', '<p>Evrişimin görüntüyü "döndürmeye ya da ölçeklemeye de dayanıklı" yaptığını sanmak. Ağırlık paylaşımı '
             'yalnızca <em>öteleme</em> için (örüntü görüntünün başka bir yerine kayarsa aynı süzgeç aynı tepkiyi verir) '
             'ağın işini kolaylaştırır. Dönme ve ölçek değişimi için ağın bunu veride görmesi, yani veri artırmayla '
             'öğretilmesi gerekir.</p>'),
        ]),
        dict(baslik='Derin ağı eğitmek: momentum, Adam ve normalizasyon', govde=[
            'Derin bir ağın kaybı milyonlarca parametreye bağlıdır ve düz bir kase gibi değildir: bir yönde dik, başka bir '
            'yönde neredeyse düzdür, vadiler ve eyer noktaları vardır. Düz gradyan inişi (<em>SGD</em>) her adımda yalnızca '
            'o anki gradyana bakar. Bunu iki yolla iyileştiririz. <em>Momentum</em> geçmiş gradyanların birikimini de '
            'hesaba katar: <span class="m">v ← βv + g</span>, <span class="m">w ← w − ηv</span>; tutarlı bir yönde '
            'giderken hız artar, salınan yönlerde kendini söndürür. <em>Adam</em> ise hem gradyanın üstel ortalamasını '
            '(<span class="m">m</span>) hem karesinin ortalamasını (<span class="m">v</span>) tutar ve adımı '
            '<span class="m">η · m̂ / (√v̂ + ε)</span> olarak ayarlar; böylece her parametrenin adımı kendi gradyan '
            'ölçeğine göre bölünür.',
            ('ornek', 'Üç eniyileyici, aynı kayıp', '<p>Kayıp <span class="m">L(w) = w<sup>2</sup></span> (gradyan '
             '<span class="m">2w</span>), başlangıç <span class="m">w = 1</span>, <span class="m">η = 0,1</span>. '
             'Momentumda <span class="m">β = 0,9</span>; Adam\'da <span class="m">β<sub>1</sub> = 0,9</span>, '
             '<span class="m">β<sub>2</sub> = 0,999</span>, <span class="m">ε</span> ihmal edilecek kadar küçük.</p>'
             '<ol class="nt-steps">'
             '<li><strong>SGD.</strong> <span class="m">g = 2</span>: <span class="m">w = 1 − 0,1·2 = 0,8</span>. '
             'Sonra <span class="m">g = 1,6</span>: <span class="m">w = 0,64</span>.</li>'
             '<li><strong>Momentum.</strong> <span class="m">v = 0,9·0 + 2 = 2</span>, <span class="m">w = 1 − 0,2 = 0,8</span>. '
             'İkinci adım: <span class="m">g = 1,6</span>, <span class="m">v = 0,9·2 + 1,6 = 3,4</span>, '
             '<span class="m">w = 0,8 − 0,34 = 0,46</span>.</li>'
             '<li><strong>Adam, adım 1.</strong> <span class="m">m = 0,1·2 = 0,2</span>, '
             '<span class="m">v = 0,001·4 = 0,004</span>. Sıfırdan başladıkları için düzeltilir: '
             '<span class="m">m̂ = 0,2/(1 − 0,9) = 2</span>, <span class="m">v̂ = 0,004/(1 − 0,999) = 4</span>. Adım '
             '<span class="m">0,1 · 2/√4 = 0,1</span>, yani <span class="m">w = 0,9</span>.</li>'
             '<li><strong>Adam, adım 2.</strong> <span class="m">g = 1,8</span>; <span class="m">m = 0,36</span>, '
             '<span class="m">v ≈ 0,007236</span>; <span class="m">m̂ ≈ 1,895</span>, <span class="m">v̂ ≈ 3,620</span>. '
             'Adım <span class="m">≈ 0,0996</span>, <span class="m">w ≈ 0,8004</span>.</li></ol>'
             '<p>Adam\'ın ilk iki adımı gradyan 2 de olsa 200 de olsa hemen hemen <span class="m">η</span> kadardır; '
             'gradyanın ölçeği bölme yoluyla elenir. Momentum üçüncü adımda <span class="m">w ≈ 0,062</span>\'ye iner ve '
             'dördüncü adımda 0\'ı aşar; SGD ise üçüncü adımda 0,512\'de yavaşça ilerler.</p>'),
            ('h3', 'Toplu normalizasyon'),
            'Katmanların girdi dağılımı eğitim boyunca kaydıkça öğrenme zorlaşır. <em>Toplu normalizasyon</em> bir '
            'mini yığındaki değerleri ortalaması 0, varyansı 1 olacak biçimde ölçekler, sonra öğrenilen '
            '<span class="m">γ</span> ve <span class="m">β</span> ile yeniden kaydırır: '
            '<span class="m">y = γ · (x − μ)/√(σ<sup>2</sup> + ε) + β</span>.',
            ('ornek', 'Dört değeri normalleştirmek', '<p>Bir nöronun mini yığındaki girdileri '
             '<span class="m">2, 4, 6, 8</span>; <span class="m">γ = 2</span>, <span class="m">β = 1</span>, '
             '<span class="m">ε</span> ihmal edilsin.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortalama</strong> <span class="m">μ = 5</span>; <strong>varyans</strong> '
             '<span class="m">σ<sup>2</sup> = (9 + 1 + 1 + 9)/4 = 5</span>, <span class="m">σ ≈ 2,236</span>.</li>'
             '<li><strong>Normalleştirme:</strong> <span class="m">(x − 5)/2,236 ≈ −1,342, −0,447, 0,447, 1,342</span>.</li>'
             '<li><strong>Ölçek ve kayma:</strong> <span class="m">2z + 1 ≈ −1,683, 0,106, 1,894, 3,683</span>.</li></ol>'
             '<p>Toplu normalizasyon eğitimde yığın istatistiğini kullanır; çıkarımda ise eğitim boyunca biriktirilen '
             'hareketli ortalamaları kullanır.</p>'),
            'Çok derin ağlarda bir sorun daha vardır: gradyan katmanlar boyunca çarpılarak geri gider ve sönebilir. '
            '<em>Artık bağlantı</em> katmanı <span class="m">y = x + F(x)</span> biçiminde kurar; türevi '
            '<span class="m">1 + F\'(x)</span> olduğu için gradyan atlama yolundan doğrudan akar. Her katmanın yerel '
            'türevi 0,5 olan 20 katmanlı düz bir ağda gradyan <span class="m">0,5<sup>20</sup> ≈ 10<sup>−6</sup></span> '
            'kadar küçülür; artık bağlantılı ağda <span class="m">F\' = 0,05</span> ise çarpım '
            '<span class="m">1,05<sup>20</sup> ≈ 2,65</span> olur (değerler temsilidir). ResNet\'in 152 katmanı bu '
            'yüzden eğitilebilir.',
            ('hata', '<p>Adam kullanınca öğrenme oranını ayarlamaya gerek kalmadığını sanmak. Yukarıdaki örnekte '
             '<span class="m">η = 2</span> alınırsa ilk adımda <span class="m">w = 1 − 2 = −1</span> olur: kayıp '
             'azalmaz, <span class="m">L = 1</span>\'de kalır. Adım büyüklüğü <span class="m">η</span> ile sınırlıdır '
             've doğru ölçeği yine siz seçersiniz.</p>'),
        ]),
        dict(baslik='Öz dikkat ve dönüştürücüler', govde=[
            'Yinelemeli ağlar (RNN, LSTM) diziyi adım adım okur ve bir durum taşır; uzak iki öğe arasındaki bilgi bu '
            'durumdan birçok kez geçmek zorundadır. <em>Dikkat</em> bu yolu kısaltır: her öğe, dizideki bütün öğelere '
            'doğrudan bakar ve hangisine ne kadar önem vereceğini ağırlıkla seçer. Dönüştürücü (transformer) mimarisi, '
            'yinelemeyi tamamen bırakıp yalnızca dikkatle kurulur.',
            ('tanim', 'Ölçekli nokta çarpımlı öz dikkat', 'Her öğe için bir sorgu <span class="m">q</span>, bir anahtar '
             '<span class="m">k</span> ve bir değer <span class="m">v</span> vektörü üretilir (girdinin öğrenilen '
             'matrislerle çarpımı). Çıktı <span class="m">softmax(QK<sup>T</sup>/√d) · V</span>: sorgunun her anahtarla '
             'nokta çarpımı <span class="m">√d</span>\'ye bölünür, softmax ile ağırlığa çevrilir ve değerler bu ağırlıklarla '
             'toplanır.'),
            ('ornek', 'Üç öğelik dizide dikkat', '<p>Üç öğenin vektörleri <span class="m">x<sub>1</sub> = (1, 0)</span>, '
             '<span class="m">x<sub>2</sub> = (0, 1)</span>, <span class="m">x<sub>3</sub> = (1, 1)</span>. Sayıları '
             'küçük tutmak için sorgu, anahtar ve değer matrislerini birim matris alıyoruz (öyle ki '
             '<span class="m">q = k = v = x</span>), <span class="m">d = 2</span>. Üçüncü öğenin çıktısını '
             'hesaplayalım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Nokta çarpımları.</strong> <span class="m">q<sub>3</sub>·k<sub>1</sub> = 1</span>, '
             '<span class="m">q<sub>3</sub>·k<sub>2</sub> = 1</span>, <span class="m">q<sub>3</sub>·k<sub>3</sub> = 2</span>.</li>'
             '<li><strong>Ölçekleme.</strong> <span class="m">√2 ≈ 1,414</span>\'e bölünce '
             '<span class="m">0,707; 0,707; 1,414</span>.</li>'
             '<li><strong>Softmax.</strong> <span class="m">e<sup>0,707</sup> ≈ 2,028</span>, '
             '<span class="m">e<sup>1,414</sup> ≈ 4,113</span>; toplam <span class="m">≈ 8,169</span>. Ağırlıklar '
             '<span class="m">≈ 0,248; 0,248; 0,503</span>.</li>'
             '<li><strong>Çıktı.</strong> <span class="m">0,248·(1, 0) + 0,248·(0, 1) + 0,503·(1, 1) ≈ (0,752; 0,752)</span>.</li></ol>'
             '<p>Üçüncü öğe en çok kendine (ağırlık 0,503) baktı, kalan payı eşit olarak ötekilere verdi. Eğitimde '
             'matrisler öyle öğrenilir ki ağırlıklar göreve yararlı öğelerde toplanır: çeviride bir zamir kendi '
             'öznesine bakar.</p>'),
            'Neden <span class="m">√d</span>\'ye bölünür? Boyut büyüdükçe nokta çarpımlarının büyüklüğü artar; softmax '
            'uç değerlerde neredeyse tek bir öğeye tüm ağırlığı verir ve gradyanı sönmeye başlar. Bölme bunu dengeler. '
            'Bir dönüştürücü bloğu bu dikkati birkaç <em>başlık</em> halinde paralel çalıştırır ve ardından küçük bir '
            'ileri beslemeli ağ, artık bağlantı ve katman normalizasyonu ekler; bu bloklar üst üste dizilir. '
            'Dikkat matrisi bütün çiftleri hesapladığı için maliyeti dizi uzunluğunun karesiyle büyür, ama tüm adımlar '
            'paralel hesaplanabilir; GPU\'larda eğitimi RNN\'den çok hızlıdır. Bu ölçeklenebilirlik '
            '<a href="Bolum_06_Dogal_Dil_Isleme.html">Doğal Dil İşleme</a> dersinde göreceğiniz büyük dil modellerinin '
            'temelidir.',
            ('hata', '<p>Öz dikkatin sırayı bildiğini sanmak. Yukarıdaki hesapta öğelerin dizilişini değiştirirsek '
             'çıktılar yalnızca aynı biçimde yer değiştirir; dikkat öğeleri bir <em>küme</em> gibi işler. Bu yüzden '
             'dönüştürücülerde her girdiye ayrıca bir <em>konum kodlaması</em> eklenir. Bu olmadan "köpek ısırdı adamı" '
             'ile "adam ısırdı köpeği" ayırt edilemez.</p>'),
        ]),
    ],
    ozet=[
        'Derin öğrenme, elle öznitelik tasarlamak yerine ham veriden katman katman temsil öğrenir; mimari bir varsayımı '
        'koda döker (evrişim: aynı örüntü her yerde olabilir; dikkat: her öğe herkese bakabilir).',
        'Evrişim paylaşılan küçük bir süzgeçle görüntüyü tarar; çıktı kenarı <span class="m">(n − k + 2p)/s + 1</span>, '
        'parametre sayısı süzgeç boyutuna bağlıdır, görüntü boyutuna değil. Havuzlama boyutu küçültür.',
        'Momentum geçmiş gradyanları biriktirir, Adam adımı gradyan ölçeğine böler; toplu normalizasyon ve artık '
        'bağlantı çok derin ağların eğitilebilmesini sağlar.',
        'Öz dikkat <span class="m">softmax(QK<sup>T</sup>/√d)V</span> ile her öğeyi bütün öğelerin ağırlıklı '
        'toplamına çevirir; sırayı bilmediği için konum kodlaması gerekir.',
        'Derin öğrenme büyük veri ve GPU ister; küçük tablo verisinde klasik yöntemler çoğu zaman yeterli ve daha '
        'ucuzdur.',
    ],
    sorular=[
        ('Girdi 32×32×3 (RGB). 16 süzgeçli, 3×3, adım 1, her kenarda 1 dolgulu bir evrişim katmanı uygulanıyor, ardından '
         '2×2 maksimum havuzlama (adım 2). Çıktı boyutlarını ve evrişim katmanının parametre sayısını bulun.',
         'Evrişim çıktısı <span class="m">(32 − 3 + 2)/1 + 1 = 32</span>, yani 32×32×16. Parametre '
         '<span class="m">3·3·3·16 + 16 = 448</span>. Havuzlamadan sonra 16×16×16. (Aynı 3072 girdiden 16384 çıktı '
         'üreten tam bağlı katman 3072·16384 = 50.331.648 ağırlık isterdi.)'),
        ('<span class="m">L(w) = w<sup>2</sup></span>, <span class="m">w = 2</span>, <span class="m">η = 0,1</span>, '
         'momentum <span class="m">β = 0,9</span>. İki momentum adımından sonra <span class="m">w</span> kaçtır?',
         '1. adım: <span class="m">g = 4</span>, <span class="m">v = 4</span>, <span class="m">w = 2 − 0,4 = 1,6</span>. '
         '2. adım: <span class="m">g = 3,2</span>, <span class="m">v = 0,9·4 + 3,2 = 6,8</span>, '
         '<span class="m">w = 1,6 − 0,68 = 0,92</span>. (Aynı iki adımı SGD ile atsaydık '
         '<span class="m">1,6</span> ve sonra <span class="m">1,28</span> olurdu.)'),
        ('Bir nöronun yığındaki girdileri <span class="m">3, 5, 9, 11</span>. <span class="m">γ = 1</span>, '
         '<span class="m">β = 0</span>, <span class="m">ε</span> ihmal edilsin. Toplu normalizasyon çıktılarını bulun.',
         '<span class="m">μ = 7</span>; sapmalar <span class="m">−4, −2, 2, 4</span>; '
         '<span class="m">σ<sup>2</sup> = (16 + 4 + 4 + 16)/4 = 10</span>, <span class="m">σ ≈ 3,162</span>. Çıktılar '
         '<span class="m">≈ −1,265, −0,632, 0,632, 1,265</span>: ortalama 0, varyans 1.'),
        ('Öz dikkatte <span class="m">x<sub>1</sub> = (2, 0)</span>, <span class="m">x<sub>2</sub> = (0, 2)</span>, '
         '<span class="m">q = k = v = x</span>, <span class="m">d = 2</span>. İlk öğenin dikkat ağırlıklarını ve çıktısını '
         'hesaplayın.',
         'Nokta çarpımları <span class="m">4</span> ve <span class="m">0</span>; <span class="m">√2</span>\'ye bölünce '
         '<span class="m">2,828</span> ve <span class="m">0</span>. <span class="m">e<sup>2,828</sup> ≈ 16,92</span>, '
         '<span class="m">e<sup>0</sup> = 1</span>; ağırlıklar <span class="m">16,92/17,92 ≈ 0,944</span> ve '
         '<span class="m">0,056</span>. Çıktı <span class="m">0,944·(2, 0) + 0,056·(0, 2) ≈ (1,888; 0,112)</span>.'),
        ('Yirmi katmanlı düz bir ağda her katmanın yerel türevi 0,5\'tir. Ağın başındaki bir ağırlığa gelen gradyan '
         'bu çarpımla ne kadar küçülür? Her katman <span class="m">y = x + F(x)</span> artık bloğu olsa ve '
         '<span class="m">F\' = 0,05</span> olsa sonuç ne olurdu?',
         'Düz ağda <span class="m">0,5<sup>20</sup> ≈ 9,5 × 10<sup>−7</sup></span>: gradyan neredeyse yok olur. '
         'Artık bloklarla çarpım <span class="m">1,05<sup>20</sup> ≈ 2,65</span>: gradyan sönmez. (Değerler '
         'temsilidir; gerçekte türevler katmandan katmana değişir.)'),
        ('Bir hastane 600 satırlık, 15 sütunlu bir tablodan hastaların yeniden başvurusunu tahmin etmek istiyor. '
         'Derin bir ağ mı, yoksa klasik bir yöntem mi önerirsiniz? Neden?',
         'Klasik bir yöntem (lojistik regresyon ya da gradyan artırmalı ağaçlar). Küçük tablo verisinde derin ağ '
         'aşırı uydurur, kurulumu ve ayarı pahalıdır; tablodaki öznitelikler zaten anlamlıdır. Derin öğrenme '
         'ham ve yüksek boyutlu veride (görüntü, ses, metin) ve büyük veri kümelerinde öne çıkar. Bu ayrım '
         '<a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a> dersinin model seçimi konusuna uzanır.'),
    ],
    ileri=[
        'I. Goodfellow, Y. Bengio ve A. Courville, <em>Deep Learning</em> (2016), Bölüm 8 ve 9: derin modellerde '
        'eniyilemeyi ve evrişimli ağları ders kitabı düzeyinde anlatır.',
        'A. Zhang, Z. Lipton, M. Li ve A. Smola, <em>Dive into Deep Learning</em> (2023): her konuyu çalışan kodla '
        'birlikte işler; evrişim, Adam ve dikkat örneklerini kendiniz çalıştırabilirsiniz.',
        'S. Prince, <em>Understanding Deep Learning</em> (2023): aynı mimarileri ve eğitim tekniklerini sezgisel '
        'şekillerle ve sade bir matematikle açıklar.',
    ],
)
