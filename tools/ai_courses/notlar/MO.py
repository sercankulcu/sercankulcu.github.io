# -*- coding: utf-8 -*-
NOT = dict(
    excerpt=('Yapay Zekâ ve Veri Dersleri Rehberi Bölüm 3 ders notu: Makine Öğrenmesi dersinin sorusu, tarihçesi ve temel '
             'kavramları; model, kayıp ve gradyan inişi, genelleme ve aşırı uydurma, sınıflandırıcıyı değerlendirme; '
             'çözümlü örnekler, komşu derslerle örtüşme ve ayrışma.'),
    lead=('Bir e-posta süzgecine istenmeyen iletiyi tanıtan kuralları tek tek yazmak yerine ona binlerce etiketli ileti '
          'gösterip kuralı kendisinin bulmasını isteyebiliriz. Makine öğrenmesi bu ikinci yolun dersidir: örneklerden bir '
          'model kurmak, modeli bir kayıp fonksiyonunu küçülterek eğitmek ve sonunda modelin hiç görmediği örneklerde ne '
          'kadar başarılı olduğunu dürüstçe ölçmek. Bu not dersi tanıtır ve dersin üç çekirdek fikrini küçük, elle '
          'hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Öğrenme problemi', 'Bir problemi görev, deneyim ve başarım ölçütüyle tanımlamak; denetimli ve denetimsiz '
                             'öğrenmeyi örnekle ayırt etmek.'),
        ('Model ve kayıp', 'Basit bir modelin ortalama kare hatasını hesaplamak ve gradyan inişinin bir adımını elle '
                           'uygulamak.'),
        ('Genelleme', 'Eğitim ve test hatasına bakarak aşırı uydurmayı tanımak; doğrulama kümesinin ve çapraz '
                      'doğrulamanın neden gerektiğini açıklamak.'),
        ('Değerlendirme', 'Karışıklık matrisinden doğruluk, kesinlik ve duyarlılığı hesaplamak; dengesiz veride doğruluğun '
                          'neden yanıltıcı olduğunu göstermek.'),
        ('Dersin yeri', 'Makine öğrenmesini yapay zekâ, veri madenciliği, istatistik ve derin öğrenmeden ayıran noktaları '
                        'söylemek.'),
    ],
    giris=[
        'Klasik programlamada kuralları insan yazar, bilgisayar uygular: girdi ve program verilir, çıktı alınır. Makine '
        'öğrenmesinde bu ilişki tersine döner. Girdiler ve beklenen çıktılar örnek olarak verilir, bilgisayar bu örnekleri '
        'üreten kuralı, yani <em>modeli</em>, kendisi bulur. Bulunan model sonra yeni girdilere uygulanır.',
        'Mitchell\'in tanımındaki üç harf, bir problemi kurmanın kalıbıdır. İstenmeyen ileti süzgeci için görev (T) '
        'her iletiyi "istenmeyen" ya da "normal" diye sınıflandırmaktır; deneyim '
        '(E) kullanıcıların daha önce etiketlediği iletilerdir; başarım (P) ise süzgecin yeni iletilerde doğru karar verme '
        'oranıdır. Bir problemi bu üç parçaya ayırmak, dersin ilk haftalarında kazanılan en önemli alışkanlıktır: neyi '
        'tahmin edeceğini, hangi veriden öğreneceğini ve başarıyı neyle ölçeceğini söyleyemeyen bir proje henüz bir makine '
        'öğrenmesi problemi değildir.',
        ('h3', 'Denetimli ve denetimsiz öğrenme'),
        'Örneklerin yanında doğru cevap (etiket) da veriliyorsa öğrenme <strong>denetimlidir</strong>. Etiket bir sınıfsa '
        '(istenmeyen/normal, hasta/sağlıklı) problem <em>sınıflandırma</em>, bir sayıysa (ev fiyatı, yarınki talep) '
        '<em>regresyon</em> adını alır. Etiket yoksa öğrenme <strong>denetimsizdir</strong>: amaç verideki yapıyı bulmaktır, '
        'örneğin müşterileri alışveriş alışkanlıklarına göre gruplara ayırmak (kümeleme) ya da yüzlerce ölçümü birkaç '
        'anlamlı boyuta indirmek (boyut indirgeme). Ödülle öğrenme ise ayrı bir derste, '
        '<a href="Bolum_07_Pekistirmeli_Ogrenme.html">Pekiştirmeli Öğrenme</a> dersinde ele alınır.',
    ],
    cekirdek=[
        dict(baslik='Model, kayıp ve gradyan inişi', govde=[
            'Bir modeli eğitmek, modelin parametrelerini öyle seçmektir ki tahminler eğitim örneklerine olabildiğince '
            'yakın olsun. "Yakınlık" bir <em>kayıp fonksiyonuyla</em> ölçülür. Regresyonda en yaygın kayıp ortalama kare '
            'hatasıdır (OKH): her örnekte tahmin ile gerçek değerin farkının karesi alınır ve ortalanır.',
            ('tanim', 'Ortalama kare hatası', '<span class="m">n</span> örnek için '
             '<span class="m">L(w) = (1/n) Σ (ŷ<sub>i</sub> − y<sub>i</sub>)<sup>2</sup></span>; burada '
             '<span class="m">ŷ<sub>i</sub></span> modelin <span class="m">i</span>. örnek için tahmini, '
             '<span class="m">y<sub>i</sub></span> gerçek değerdir.'),
            'Kaybı en küçük yapan parametreyi bulmanın genel yolu <strong>gradyan inişidir</strong>: kaybın parametreye göre '
            'türevi (gradyan) hesaplanır ve parametre bu türevin ters yönünde küçük bir adım atılarak güncellenir: '
            '<span class="m">w ← w − η · dL/dw</span>. Adım büyüklüğü <span class="m">η</span> öğrenme oranıdır. Türev '
            'pozitifse kayıp <span class="m">w</span> büyüdükçe artıyordur, bu yüzden <span class="m">w</span> küçültülür; '
            'negatifse büyütülür.',
            ('ornek', 'Bir gradyan adımı', '<p>Üç örnek veriliyor: <span class="m">(x, y) = (1, 2), (2, 4), (3, 5)</span>. '
             'Model tek parametreli bir doğru: <span class="m">ŷ = w · x</span>. Başlangıçta <span class="m">w = 1</span>, '
             'öğrenme oranı <span class="m">η = 0,1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tahminler ve hatalar.</strong> <span class="m">ŷ = 1, 2, 3</span>; hatalar '
             '<span class="m">ŷ − y = −1, −2, −2</span>.</li>'
             '<li><strong>Kayıp.</strong> <span class="m">L(1) = (1 + 4 + 4) / 3 = 3</span>.</li>'
             '<li><strong>Gradyan.</strong> <span class="m">dL/dw = (2/n) Σ x<sub>i</sub>(ŷ<sub>i</sub> − y<sub>i</sub>)'
             ' = (2/3)(1·(−1) + 2·(−2) + 3·(−2)) = (2/3)(−11) ≈ −7,33</span>.</li>'
             '<li><strong>Güncelleme.</strong> <span class="m">w ← 1 − 0,1 · (−7,33) ≈ 1,73</span>.</li>'
             '<li><strong>Yeni kayıp.</strong> Hatalar yaklaşık <span class="m">−0,27, −0,53, +0,20</span>; '
             '<span class="m">L(1,73) ≈ 0,13</span>.</li></ol>'
             '<p>Tek adımda kayıp 3\'ten 0,13\'e indi. Bu basit modelde en iyi değer kapalı biçimde de bulunabilir: '
             '<span class="m">w* = Σxy / Σx<sup>2</sup> = 25/14 ≈ 1,79</span>, <span class="m">L(w*) ≈ 0,12</span>. '
             'Birkaç adım daha atılırsa gradyan inişi bu değere yaklaşır.</p>'),
            'Gerçek modellerde parametre sayısı binlerden milyarlara çıkar ve kapalı çözüm çoğu zaman yoktur; gradyan '
            'inişi ise aynı fikirle çalışmaya devam eder. Lojistik regresyon, sinir ağları ve derin öğrenme modellerinin '
            'hepsi bu döngüyle eğitilir: tahmin et, kaybı hesapla, gradyanı bul, parametreyi güncelle.',
            ('hata', '<p>Öğrenme oranını ne kadar büyük seçersek o kadar hızlı öğreniriz sanmak. Yukarıdaki örnekte '
             '<span class="m">η = 0,5</span> alınırsa ilk adım <span class="m">w ≈ 4,67</span> verir ve kayıp 3\'ten '
             'yaklaşık 39\'a fırlar: adım vadiyi aşıp karşı yamaca düşer. Çok küçük <span class="m">η</span> ise '
             'eğitimi gereksiz yere yavaşlatır.</p>'),
        ]),
        dict(baslik='Genelleme ve aşırı uydurma', govde=[
            'Bir modelin değeri eğitim örneklerini ne kadar iyi açıkladığıyla değil, <strong>yeni</strong> örneklerde ne '
            'kadar doğru tahmin yaptığıyla ölçülür. Buna genelleme denir. Eğitim verisini ezberleyen bir model eğitimde '
            'kusursuz görünür ama yeni veride başarısız olur; bu duruma <em>aşırı uydurma</em> (overfitting) denir. Tersi, '
            'verideki örüntüyü yakalayamayacak kadar basit bir model seçmektir: <em>eksik uydurma</em> (underfitting).',
            ('ornek', 'Polinom derecesi seçmek', '<p>Gürültülü bir eğriden alınmış 10 noktaya 1., 3. ve 9. dereceden '
             'polinomlar uyduruluyor; sonra aynı eğriden alınan 100 yeni noktada hata ölçülüyor. Tipik bir sonuç şöyledir '
             '(değerler temsilidir):</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Derece</th><th>Eğitim hatası</th>'
             '<th>Test hatası</th><th>Yorum</th></tr></thead><tbody>'
             '<tr><td>1</td><td>0,90</td><td>1,00</td><td>eksik uydurma: doğru eğriyi izleyemiyor</td></tr>'
             '<tr><td>3</td><td>0,30</td><td>0,40</td><td>iyi genelleme</td></tr>'
             '<tr><td>9</td><td>0,00</td><td>2,50</td><td>aşırı uydurma: 10 noktadan tam geçiyor, aralarda savruluyor</td></tr>'
             '</tbody></table></div>'
             '<p>9. derece polinomun 10 katsayısı vardır, yani 10 noktadan tam olarak geçebilir; eğitim hatası sıfırdır. '
             'Ama gürültüyü de öğrendiği için yeni noktalarda en kötü sonucu verir.</p>'),
            'Bu örnek dersin en önemli kuralını gösterir: <strong>model, eğitimde kullanılmamış veriyle '
            'değerlendirilir.</strong> Veri baştan üçe bölünür: eğitim kümesi modeli eğitmek, doğrulama kümesi model '
            'türünü ve ayarlarını (polinom derecesi, ağaç derinliği gibi <em>hiperparametreleri</em>) seçmek, test kümesi '
            'ise en sonda tek bir kez, seçilen modelin gerçek başarısını raporlamak için kullanılır.',
            ('h3', 'Çapraz doğrulama'),
            'Veri azsa ayrı bir doğrulama kümesi ayırmak pahalıdır. <em>k-katlı çapraz doğrulamada</em> eğitim verisi '
            '<span class="m">k</span> eşit parçaya bölünür; model <span class="m">k</span> kez eğitilir, her seferinde '
            'bir parça doğrulama, kalanlar eğitim için kullanılır. <span class="m">k</span> doğrulama hatasının ortalaması '
            'hiperparametre seçiminde kullanılır. 5 ve 10 en yaygın <span class="m">k</span> değerleridir.',
            ('h3', 'Yanlılık ve varyans'),
            'Aşırı ve eksik uydurma iki hata kaynağıyla açıklanır. <em>Yanlılık</em>, modelin varsayımlarının gerçeğe '
            'uymamasından gelen sistematik hatadır (doğruyla eğri izlemek). <em>Varyans</em>, modelin eğitim verisindeki '
            'küçük değişikliklere aşırı duyarlı olmasıdır (9. derece polinom). Model karmaşıklaştıkça yanlılık azalır, '
            'varyans artar; iyi model ikisinin dengesidir. Düzenlileştirme (büyük katsayıları kayba ceza olarak eklemek) '
            've daha fazla veri varyansı azaltmanın iki temel yoludur.',
            ('hata', '<p>Hiperparametreyi test kümesindeki sonuca bakarak seçmek. Test kümesi seçim için bir kez '
             'kullanıldığında artık bağımsız değildir ve raporlanan başarı iyimser olur. Seçim doğrulama kümesiyle ya da '
             'çapraz doğrulamayla yapılır; test kümesine en sonda bir kez bakılır.</p>'),
        ]),
        dict(baslik='Bir sınıflandırıcıyı değerlendirmek', govde=[
            'Sınıflandırmada en akla yatkın ölçüt <em>doğruluktur</em>: doğru sınıflandırılan örneklerin oranı. Ama '
            'sınıflardan biri çok seyrekse doğruluk yanıltır. Bunu görmek için tahminler bir <strong>karışıklık '
            'matrisine</strong> yerleştirilir: ilgilenilen sınıf "pozitif" sayılır ve dört sayı tutulur.',
            ('tablo', ['', 'Gerçekte pozitif', 'Gerçekte negatif'],
             [['<strong>Pozitif tahmin</strong>', 'DP (doğru pozitif)', 'YP (yanlış pozitif)'],
              ['<strong>Negatif tahmin</strong>', 'YN (yanlış negatif)', 'DN (doğru negatif)']]),
            ('tanim', 'Kesinlik ve duyarlılık', '<p><strong>Kesinlik</strong> = DP / (DP + YP): "pozitif" dediklerimizin '
             'ne kadarı gerçekten pozitif? <strong>Duyarlılık</strong> = DP / (DP + YN): gerçek pozitiflerin ne kadarını '
             'yakaladık? İkisinin harmonik ortalamasına <strong>F1</strong> denir: F1 = 2 · K · D / (K + D).</p>'),
            ('ornek', 'Yüzde 95 doğru ama işe yaramaz', '<p>1000 iletinin 50\'si istenmeyen. İki süzgeç deneniyor.</p>'
             '<ul><li><strong>Süzgeç A</strong> her iletiye "normal" der. DP = 0, YN = 50, DN = 950: doğruluk '
             '<span class="m">950/1000 = %95</span>, duyarlılık 0. Tek bir istenmeyen iletiyi yakalamıyor.</li>'
             '<li><strong>Süzgeç B</strong> için DP = 40, YN = 10, YP = 30, DN = 920. Doğruluk '
             '<span class="m">960/1000 = %96</span>; kesinlik <span class="m">40/70 ≈ 0,57</span>; duyarlılık '
             '<span class="m">40/50 = 0,80</span>; F1 <span class="m">≈ 0,67</span>.</li></ul>'
             '<p>İki süzgecin doğruluğu neredeyse aynı, ama yalnızca B iş görüyor. Dengesiz veride doğruluk tek başına '
             'raporlanmaz.</p>'),
            'Hangi ölçütün önemli olduğu uygulamaya bağlıdır. Kanser taramasında hastayı kaçırmak (YN) çok pahalıdır, '
            'duyarlılık öne çıkar. E-posta süzgecinde önemli bir iletiyi çöpe atmak (YP) daha can sıkıcıdır, kesinlik öne '
            'çıkar. Dersin önemli becerilerinden biri, problemi tanımlarken başarım ölçütünü (Mitchell\'in P\'si) bu '
            'maliyetlere göre seçmektir. Regresyonda ise ortalama kare hatası ya da ortalama mutlak hata kullanılır.',
        ]),
    ],
    ozet=[
        'Makine öğrenmesi kuralları elle yazmak yerine örneklerden bir model öğrenir; problem görev (T), deneyim (E) ve '
        'başarım ölçütü (P) ile tanımlanır.',
        'Etiketli veriyle öğrenme denetimli (sınıflandırma, regresyon), etiketsiz veriyle öğrenme denetimsizdir (kümeleme, '
        'boyut indirgeme).',
        'Eğitim, bir kayıp fonksiyonunu küçültmektir; gradyan inişi parametreyi gradyanın ters yönünde '
        '<span class="m">η</span> büyüklüğünde adımlarla günceller.',
        'Asıl hedef genellemedir: eğitim hatası sıfır olan model aşırı uydurmuş olabilir. Model seçimi doğrulama kümesi ya '
        'da çapraz doğrulamayla, son raporlama test kümesiyle yapılır.',
        'Dengesiz sınıflarda doğruluk yanıltır; karışıklık matrisinden kesinlik, duyarlılık ve F1 hesaplanır.',
    ],
    sorular=[
        ('Aşağıdakilerin her biri denetimli mi, denetimsiz mi? Denetimliyse sınıflandırma mı, regresyon mu? '
         '(a) Bir evin metrekaresi ve konumundan fiyatını tahmin etmek. (b) Müşterileri alışveriş geçmişine göre '
         'gruplamak. (c) Bir röntgen görüntüsünde zatürre olup olmadığına karar vermek.',
         '(a) Denetimli, regresyon: etiket bir sayı. (b) Denetimsiz, kümeleme: grupların adı ya da sayısı önceden '
         'verilmemiş. (c) Denetimli, sınıflandırma: etiket "var/yok".'),
        ('Veri <span class="m">(1, 1), (2, 3)</span>, model <span class="m">ŷ = w · x</span>, kayıp OKH, başlangıç '
         '<span class="m">w = 0</span>, <span class="m">η = 0,1</span>. Bir gradyan adımından sonra '
         '<span class="m">w</span> kaç olur?',
         'Hatalar <span class="m">−1, −3</span>. <span class="m">dL/dw = (2/2)(1·(−1) + 2·(−3)) = −7</span>. '
         '<span class="m">w ← 0 − 0,1 · (−7) = 0,7</span>. (En iyi değer <span class="m">Σxy/Σx<sup>2</sup> = 7/5 = 1,4</span>.)'),
        ('Bir modelin eğitim doğruluğu %99, test doğruluğu %70. Bu neyi gösterir, ne yapılabilir?',
         'Aşırı uydurmayı: model eğitim verisini ezberlemiş. Daha basit bir model ya da daha düşük karmaşıklık '
         '(ör. ağaç derinliğini sınırlamak), düzenlileştirme, daha fazla eğitim verisi ve hiperparametreleri çapraz '
         'doğrulamayla seçmek denenebilir.'),
        ('Bir tarama testi için DP = 30, YP = 10, YN = 20, DN = 940. Doğruluk, kesinlik ve duyarlılığı hesaplayın. '
         'Hangi sayı en çok kaygı vermeli?',
         'Doğruluk <span class="m">970/1000 = %97</span>, kesinlik <span class="m">30/40 = 0,75</span>, duyarlılık '
         '<span class="m">30/50 = 0,60</span>. Duyarlılık kaygı verici: gerçek vakaların %40\'ı kaçırılıyor; yüksek '
         'doğruluk bunu gizliyor.'),
        ('Bir öğrenci beş farklı ağaç derinliğini dener ve test kümesinde en iyi sonucu veren derinliği seçip o test '
         'sonucunu raporlar. Hata nedir?',
         'Test kümesi model seçiminde kullanıldığı için raporlanan başarı iyimserdir (bir tür veri sızıntısı). Derinlik '
         'doğrulama kümesi ya da çapraz doğrulamayla seçilmeli, test kümesine yalnızca en sonda bir kez bakılmalıdır.'),
        ('Bir market zinciri hangi ürünlerin birlikte alındığını keşfetmek, ayrıca gelecek haftaki satışları tahmin etmek '
         'istiyor. Hangisi daha çok veri madenciliği, hangisi daha çok makine öğrenmesi sorusudur?',
         'Birlikte alınan ürünleri keşfetmek (birliktelik kuralları) veride örüntü aramaktır, veri madenciliğine daha '
         'yakındır. Gelecek haftanın satışını tahmin etmek yeni örnekte tahmin yapmaktır, makine öğrenmesi (regresyon) '
         'sorusudur. İki ders aynı algoritmaları sıkça paylaşır; ayrım amaçtadır.'),
    ],
    ileri=[
        'T. M. Mitchell, <em>Machine Learning</em> (1997), Bölüm 1: öğrenme problemini T, E ve P ile tanımlar; bu nottaki '
        'tanımın kaynağıdır.',
        'E. Alpaydın, <em>Introduction to Machine Learning</em> (4. baskı, 2020), Bölüm 2: denetimli öğrenmeyi, model '
        'karmaşıklığını ve genellemeyi ders kitabı düzeyinde anlatır.',
        'A. Géron, <em>Hands-On Machine Learning</em> (3. baskı, 2022), Bölüm 2–4: bir projeyi baştan sona scikit-learn '
        'ile yürütür; çapraz doğrulama ve karışıklık matrisini kodla gösterir.',
    ],
)
