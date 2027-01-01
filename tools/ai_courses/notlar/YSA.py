# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 4 ders notu, Yapay Sinir Ağları: yapay nöron ve algılayıcı, çok katmanlı ağ ve XOR, geri yayılım, çözümlü örnekler.',
    lead=('Posta idaresi her gün binlerce zarfın üzerindeki el yazısı rakamı okumak zorundadır, ama "dört" rakamının '
          'bütün yazılış biçimlerini anlatan bir kural yazmak neredeyse imkânsızdır. Yapay sinir ağları bu işe başka bir '
          'yoldan yaklaşır: ağırlıklı toplam alıp sonucu basit bir fonksiyondan geçiren çok sayıda küçük birimi katman '
          'katman bağlar ve ağırlıkları örneklerden öğrenir. Bu ders, bir birimin ne yaptığını, birimlerin neden katman '
          'katman dizilmesi gerektiğini ve hatanın ağırlıklara nasıl dağıtıldığını anlatır. Bu not dersi tanıtır ve üç '
          'çekirdek fikri küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Yapay nöron', 'Bir nöronun ağırlıklı toplamını ve etkinleştirme çıktısını hesaplamak; algılayıcı öğrenme '
                        'kuralını küçük bir veri kümesinde elle uygulamak.'),
        ('Doğrusal ayrılabilirlik', 'Tek katmanlı algılayıcının neden XOR\'u öğrenemediğini açıklamak ve gizli katmanın '
                                    'bunu nasıl çözdüğünü göstermek.'),
        ('İleri yayılım', 'Küçük bir çok katmanlı ağda girdiden çıkışa tahmini katman katman hesaplamak ve parametre '
                          'sayısını bulmak.'),
        ('Geri yayılım', 'Zincir kuralıyla bir ağırlığın gradyanını hesaplamak, sonucu sayısal türevle denetlemek ve '
                         'gradyan inişi adımını uygulamak.'),
        ('Dersin yeri', 'Yapay sinir ağlarını makine öğrenmesi, derin öğrenme, optimizasyon ve nöroevrimden ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Makine öğrenmesinde model, örneklerden öğrenilen bir fonksiyondur. Yapay sinir ağları dersi bu fonksiyonun '
        'biçimini seçer: fonksiyon, hepsi aynı türden basit birimlerin katmanlar hâlinde bağlanmasıyla kurulur. Tek bir '
        'birim çok az iş yapar, ama yeterince birim ve doğrusal olmayan bir etkinleştirme fonksiyonuyla ağ, karmaşık '
        'sınırları ve ilişkileri öğrenebilir. Dersin ilk sorusu bu yüzden "bir birim ne hesaplar ve ne hesaplayamaz?"dır.',
        'İkinci soru eğitimle ilgilidir: ağda binlerce ağırlık varsa her birinin hataya ne kadar katkı yaptığını nasıl '
        'buluruz? Cevap geri yayılımdır. Geri yayılım yeni bir öğrenme yöntemi değil, kayıp fonksiyonunun gradyanını '
        'zincir kuralıyla verimli hesaplamanın bir yoludur; ağırlıkları güncelleyen ise '
        '<a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a> dersinden tanıdığımız gradyan inişidir.',
        ('h3', 'Ders neyi bilmeyi gerektirir?'),
        'Zincir kuralı ve kısmi türev bu dersin dilidir; matris-vektör çarpımı ise ağın bir katmanını tek satırda '
        'yazmamızı sağlar. Bu notta bütün hesaplar elle yapılabilecek kadar küçük tutuldu: ikişer, üçer ağırlıklı '
        'ağlar. Gerçek ağlarda hesap aynıdır, yalnızca sayısı çok daha fazladır.',
    ],
    cekirdek=[
        dict(baslik='Yapay nöron ve algılayıcı', govde=[
            'Yapay nöron girdileri ağırlıklarıyla çarpar, toplar, bir eşik (bias) ekler ve sonucu bir etkinleştirme '
            'fonksiyonundan geçirir. Ağırlıklar her girdinin ne kadar önemli olduğunu, eşik ise birimin ne kadar kolay '
            '"ateşlendiğini" belirler.',
            ('tanim', 'Yapay nöron', '<span class="m">z = w<sub>1</sub>x<sub>1</sub> + … + w<sub>n</sub>x<sub>n</sub> + b'
             '</span> ağırlıklı toplam, <span class="m">y = f(z)</span> çıkıştır. Algılayıcıda <span class="m">f</span> '
             'bir basamak fonksiyonudur: <span class="m">z ≥ 0</span> ise <span class="m">y = 1</span>, değilse '
             '<span class="m">y = 0</span>.'),
            'Algılayıcı (perceptron) öğrenme kuralı çok sadedir. Her örnekte tahmin <span class="m">y</span> ile hedef '
            '<span class="m">t</span> karşılaştırılır; ikisi aynıysa hiçbir şey yapılmaz, farklıysa ağırlıklar hataya göre '
            'düzeltilir: <span class="m">w<sub>i</sub> ← w<sub>i</sub> + η(t − y)x<sub>i</sub></span>, '
            '<span class="m">b ← b + η(t − y)</span>. Burada <span class="m">η</span> öğrenme hızıdır.',
            ('ornek', 'OR fonksiyonunu öğrenmek', '<p>Dört örnek: <span class="m">(0,0)→0, (0,1)→1, (1,0)→1, (1,1)→1</span>. '
             'Başlangıç <span class="m">w = (0, 0)</span>, <span class="m">b = 0</span>, <span class="m">η = 1</span>; '
             'örnekler bu sırayla ve tekrar tekrar sunuluyor. Dört örneğin birer kez görülmesine bir <em>dönem</em> (epoch) denir.</p>'
             '<ol class="nt-steps">'
             '<li><strong>1. dönem, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, hedef 0. '
             'Hata <span class="m">−1</span>: <span class="m">b = −1</span>. Ağırlıklar <span class="m">(0, 0)</span>.</li>'
             '<li><strong>1. dönem, (0,1):</strong> <span class="m">z = −1</span>, <span class="m">y = 0</span>, hedef 1. '
             'Hata <span class="m">+1</span>: <span class="m">w = (0, 1)</span>, <span class="m">b = 0</span>. '
             'Sonraki iki örnek doğru.</li>'
             '<li><strong>2. dönem, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, hedef 0: '
             '<span class="m">b = −1</span>.</li>'
             '<li><strong>2. dönem, (1,0):</strong> <span class="m">z = −1</span>, <span class="m">y = 0</span>, hedef 1: '
             '<span class="m">w = (1, 1)</span>, <span class="m">b = 0</span>. (1,1) doğru.</li>'
             '<li><strong>3. dönem, (0,0):</strong> <span class="m">z = 0</span>, <span class="m">y = 1</span>, hedef 0: '
             '<span class="m">b = −1</span>. Diğer üç örnek doğru.</li>'
             '<li><strong>4. dönem:</strong> dört örnekte de hata yok; eğitim durur.</li></ol>'
             '<p>Sonuç <span class="m">w = (1, 1)</span>, <span class="m">b = −1</span>: nöron '
             '<span class="m">x<sub>1</sub> + x<sub>2</sub> − 1 ≥ 0</span> ise 1 verir. Kontrol: '
             '<span class="m">(0,0)→−1→0</span>, <span class="m">(0,1)→0→1</span>, <span class="m">(1,0)→0→1</span>, '
             '<span class="m">(1,1)→1→1</span>. Beş düzeltmede doğru kuralı bulduk.</p>'),
            'Algılayıcının bir garantisi vardır: sınıflar bir doğruyla (çok boyutta bir düzlemle) ayrılabiliyorsa, yani '
            '<em>doğrusal ayrılabilirse</em>, kural sonlu adımda doğru ağırlıkları bulur. OR doğrusal ayrılabilir; doğrusal ayrılamayan sınıflarda ise böyle bir garanti yoktur.',
            ('hata', '<p>Eşiği (bias) unutmak. Eşiksiz nöronun karar sınırı hep orijinden geçer. Yukarıdaki '
             'örnekte <span class="m">b</span> olmasaydı <span class="m">(0,0)</span> örneği için '
             '<span class="m">z</span> her zaman 0 olurdu ve çıkışı 0 olması gereken bu örnek doğru sınıflandırılamazdı.</p>'),
        ]),
        dict(baslik='Çok katmanlı ağ ve XOR', govde=[
            'Tek bir nöronun karar sınırı bir doğrudur. 1969\'da Minsky ve Papert, XOR\'un, yani girdilerden yalnız biri 1 olduğunda 1 veren fonksiyonun (<span class="m">(0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0</span>) tek katmanlı algılayıcıyla öğrenilemeyeceğini '
            'gösterdi. Nedeni kısa bir kanıtla görülür: <span class="m">(0,0)</span> için çıkış 0 olacaksa '
            '<span class="m">b &lt; 0</span> gerekir. <span class="m">(0,1)</span> ve <span class="m">(1,0)</span> için '
            '<span class="m">w<sub>2</sub> + b ≥ 0</span> ve <span class="m">w<sub>1</sub> + b ≥ 0</span> gerekir. '
            'Bu ikisi toplanırsa <span class="m">w<sub>1</sub> + w<sub>2</sub> + 2b ≥ 0</span>, yani '
            '<span class="m">w<sub>1</sub> + w<sub>2</sub> + b ≥ −b &gt; 0</span> bulunur; oysa '
            '<span class="m">(1,1)</span> için <span class="m">w<sub>1</sub> + w<sub>2</sub> + b &lt; 0</span> '
            'olmalıydı. Çelişki var: böyle bir doğru yoktur.',
            'Çözüm, girdi ile çıkış arasına <strong>gizli katman</strong> koymaktır. Gizli birimler girdileri yeni bir '
            'uzaya taşır; çıkış birimi problemi bu yeni uzayda doğrusal olarak çözer.',
            ('ornek', 'XOR\'u iki gizli birimle çözmek', '<p>Ağırlıklar elle seçildi, öğrenilmedi. Tüm birimler basamak '
             'fonksiyonu kullanır (<span class="m">z ≥ 0</span> ise 1).</p>'
             '<ul><li>Gizli birim <span class="m">h<sub>1</sub></span> (OR gibi): '
             '<span class="m">z = x<sub>1</sub> + x<sub>2</sub> − 0,5</span>.</li>'
             '<li>Gizli birim <span class="m">h<sub>2</sub></span> (AND gibi: iki girdi de 1 ise 1): '
             '<span class="m">z = x<sub>1</sub> + x<sub>2</sub> − 1,5</span>.</li>'
             '<li>Çıkış: <span class="m">z = h<sub>1</sub> − h<sub>2</sub> − 0,5</span>.</li></ul>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>(x<sub>1</sub>, x<sub>2</sub>)</th>'
             '<th>h<sub>1</sub></th><th>h<sub>2</sub></th><th>çıkış z</th><th>çıkış</th></tr></thead><tbody>'
             '<tr><td>(0, 0)</td><td>0 (z = −0,5)</td><td>0 (z = −1,5)</td><td>−0,5</td><td>0</td></tr>'
             '<tr><td>(0, 1)</td><td>1 (z = 0,5)</td><td>0 (z = −0,5)</td><td>0,5</td><td>1</td></tr>'
             '<tr><td>(1, 0)</td><td>1 (z = 0,5)</td><td>0 (z = −0,5)</td><td>0,5</td><td>1</td></tr>'
             '<tr><td>(1, 1)</td><td>1 (z = 1,5)</td><td>1 (z = 0,5)</td><td>−0,5</td><td>0</td></tr>'
             '</tbody></table></div>'
             '<p>Dört çıkış XOR\'a uyuyor. Gizli katman noktaları <span class="m">(h<sub>1</sub>, h<sub>2</sub>)</span> '
             'uzayına taşıdı: <span class="m">(0,0)→(0,0)</span>, <span class="m">(0,1)</span> ve '
             '<span class="m">(1,0)→(1,0)</span>, <span class="m">(1,1)→(1,1)</span>. Burada iki sınıf '
             '<span class="m">h<sub>1</sub> − h<sub>2</sub> = 0,5</span> doğrusuyla ayrılır.</p>'),
            ('h3', 'Etkinleştirme fonksiyonları'),
            'Gizli katmanın işe yaraması için etkinleştirme fonksiyonunun doğrusal olmaması gerekir. Basamak '
            'fonksiyonunun türevi sıçrama noktası dışında hep 0\'dır; bu yüzden gradyanla eğitilen ağlarda türevi bilgi taşıyan fonksiyonlar kullanılır. Üç yaygın seçeneğin '
            'bazı değerleri:',
            ('tablo', ['z', 'Sigmoid 1/(1 + e<sup>−z</sup>)', 'tanh(z)', 'ReLU max(0, z)'],
             [['−2', '0,1192', '−0,9640', '0'],
              ['0', '0,5', '0', '0'],
              ['2', '0,8808', '0,9640', '2']]),
            ('hata', '<p>Gizli katmanı doğrusal etkinleştirmeyle kurmak. Etkinleştirme olmadan iki katman tek katmana '
             'çöker: <span class="m">W<sub>2</sub>(W<sub>1</sub>x) = (W<sub>2</sub>W<sub>1</sub>)x</span>. Örneğin '
             '<span class="m">W<sub>1</sub> = [[1, 2], [0, 1]]</span> ve <span class="m">W<sub>2</sub> = [[2, 0], [1, 1]]'
             '</span> için çarpım <span class="m">[[2, 4], [1, 3]]</span> olur; ağ ne kadar derin olursa olsun tek bir '
             'doğrusal dönüşümdür ve XOR\'u yine öğrenemez.</p>'),
        ]),
        dict(baslik='Geri yayılım', govde=[
            'Ağın bir tahmini girdiden çıkışa doğru hesaplanır (ileri yayılım). Eğitimde bu tahminin kaybı ölçülür ve '
            'her ağırlık için <span class="m">∂L/∂w</span> gerekir. Ağ, iç içe geçmiş fonksiyonlardan oluştuğundan bu '
            'türevler <strong>zincir kuralıyla</strong> bulunur: çıkıştaki hata, ağdan geriye doğru katman katman '
            'taşınır ve her ağırlık kendi payını alır. Aynı ara sonuçlar yeniden kullanıldığı için bütün gradyanlar '
            'yaklaşık bir ileri yayılımın maliyetinde hesaplanır.',
            ('ornek', 'İki ağırlıklı bir ağda gradyan', '<p>Girdi <span class="m">x = 1</span>, hedef '
             '<span class="m">t = 1</span>. Ağ: <span class="m">h = σ(w<sub>1</sub>x)</span>, '
             '<span class="m">ŷ = σ(w<sub>2</sub>h)</span>, kayıp <span class="m">L = ½(ŷ − t)<sup>2</sup></span>; '
             'σ sigmoid fonksiyonudur. Başlangıç <span class="m">w<sub>1</sub> = 0,5</span>, '
             '<span class="m">w<sub>2</sub> = −0,4</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>İleri yayılım.</strong> <span class="m">z<sub>1</sub> = w<sub>1</sub>x = 0,5</span>; <span class="m">h = σ(0,5) ≈ 0,6225</span>; '
             '<span class="m">z<sub>2</sub> = −0,4 · 0,6225 ≈ −0,2490</span>; '
             '<span class="m">ŷ = σ(−0,2490) ≈ 0,4381</span>; <span class="m">L ≈ 0,1579</span>.</li>'
             '<li><strong>Çıkıştaki hata.</strong> <span class="m">∂L/∂ŷ = ŷ − t ≈ −0,5619</span>. Sigmoidin türevi '
             '<span class="m">σ\'(z) = σ(z)(1 − σ(z))</span> olduğundan <span class="m">σ\'(z<sub>2</sub>) = '
             '0,4381 · 0,5619 ≈ 0,2462</span>. Buradan <span class="m">δ<sub>2</sub> = ∂L/∂z<sub>2</sub> ≈ '
             '−0,5619 · 0,2462 ≈ −0,1383</span>.</li>'
             '<li><strong>İkinci ağırlık.</strong> <span class="m">∂L/∂w<sub>2</sub> = δ<sub>2</sub> · h ≈ '
             '−0,1383 · 0,6225 ≈ −0,0861</span>.</li>'
             '<li><strong>Hatayı geriye taşı.</strong> <span class="m">∂L/∂h = δ<sub>2</sub> · w<sub>2</sub> ≈ '
             '−0,1383 · (−0,4) ≈ 0,0553</span>; <span class="m">σ\'(z<sub>1</sub>) = 0,6225 · 0,3775 ≈ 0,2350</span>; '
             '<span class="m">δ<sub>1</sub> ≈ 0,0553 · 0,2350 ≈ 0,0130</span>.</li>'
             '<li><strong>Birinci ağırlık.</strong> <span class="m">∂L/∂w<sub>1</sub> = δ<sub>1</sub> · x ≈ '
             '0,0130</span>.</li>'
             '<li><strong>Sayısal denetim.</strong> <span class="m">ε = 10<sup>−6</sup></span> ile '
             '<span class="m">(L(w<sub>1</sub> + ε) − L(w<sub>1</sub> − ε)) / 2ε</span> yaklaşık 0,0130; '
             '<span class="m">w<sub>2</sub></span> için yaklaşık −0,0861 çıkar. Geri yayılım sonuçları doğru.</li>'
             '<li><strong>Gradyan inişi.</strong> <span class="m">η = 1</span> ile '
             '<span class="m">w<sub>1</sub> ← 0,5 − 0,0130 ≈ 0,4870</span>, '
             '<span class="m">w<sub>2</sub> ← −0,4 + 0,0861 ≈ −0,3139</span>. Yeni kayıp '
             '<span class="m">L ≈ 0,1504</span>, yani 0,1579\'dan küçük.</li></ol>'
             '<p>Gradyanın işaretine bakalım: <span class="m">w<sub>2</sub></span> için negatif, '
             'o yüzden <span class="m">w<sub>2</sub></span> büyüdü ve çıkış hedefe biraz yaklaştı. Ayrıca '
             '<span class="m">δ<sub>1</sub> ≈ 0,013</span>, <span class="m">δ<sub>2</sub> ≈ −0,138</span>\'in yaklaşık '
             'onda biri kadar: geriye taşınan hata her sigmoid katmanında ağırlıkla ve en çok 0,25 olan bir türevle çarpılır; ağırlıklar büyük değilse küçülür. '
             'Derin ağlarda bu, gradyanın sönmesi sorunudur ve ReLU gibi etkinleştirmelerin yaygınlaşmasının '
             'nedenlerinden biridir.</p>'),
            'Bu örnekteki iş akışı her ağda aynıdır: ileri yayılımda ara değerleri sakla, çıkıştan başlayarak her '
            'katmanın δ değerini bul, ağırlığın gradyanını "kendi girdisi × kendi δ değeri" olarak yaz, sonra '
            'gradyan inişiyle güncelle. Gradyanı sayısal türevle denetlemek, kendi yazdığın bir geri yayılım '
            'kodunu sınamanın en güvenilir yoludur.',
            'Ağırlıkları ayarlamanın tek yolu bu değildir. <a href="Bolum_10_Ogrenen_Arabalar_Simulatoru.html">Öğrenen Arabalar simülatöründe</a> küçük '
            'bir ağın ağırlıklarını türev kullanmayan bir genetik algoritma bulur. Doğru cevabın bilinmediği, yalnız '
            'sonucun puanlanabildiği yerlerde bu yol işe yarar.',
            ('hata', '<p>Bütün ağırlıkları aynı değerle (örneğin sıfırla) başlatmak. Aynı katmandaki birimler aynı '
             'girdileri aynı ağırlıklarla görür; bu yüzden aynı çıkışı üretir ve aynı gradyanı alır. Güncellemeden sonra '
             'da birbirinin kopyası kalırlar, katmanın kaç birimi olursa olsun tek birim gibi davranır. Simetriyi '
             'küçük rastgele başlangıç değerleri bozar.</p>'),
        ]),
    ],
    ozet=[
        'Yapay nöron girdilerin ağırlıklı toplamını alır, eşik ekler ve bir etkinleştirme fonksiyonundan geçirir; '
        'algılayıcı kuralı yalnız yanlış tahminde ağırlıkları <span class="m">η(t − y)x</span> kadar değiştirir.',
        'Tek katmanlı algılayıcı yalnız doğrusal ayrılabilen sınıfları öğrenir; XOR bunun klasik karşı örneğidir.',
        'Gizli katman ve doğrusal olmayan etkinleştirme, girdileri sınıfların ayrılabildiği yeni bir uzaya taşır; '
        'etkinleştirme olmazsa katmanlar tek bir doğrusal dönüşüme çöker.',
        'Geri yayılım zincir kuralıyla bütün gradyanları ileri yayılım kadar bir maliyetle hesaplar; ağırlıkları '
        'güncelleyen gradyan inişidir. Gradyan sayısal türevle denetlenebilir.',
        'Sigmoid katmanlarında türev en çok 0,25 olduğundan gradyan geriye doğru küçülür; başlatma, ReLU ve '
        'düzenlileştirme eğitimin kararlılığı ve genelleme için önemlidir.',
    ],
    sorular=[
        ('Bir nöronun ağırlıkları <span class="m">w = (2, −1)</span>, eşiği <span class="m">b = 0,5</span>, girdisi '
         '<span class="m">x = (1, 3)</span>. Sigmoid etkinleştirmeyle çıkışı kaçtır?',
         '<span class="m">z = 2·1 + (−1)·3 + 0,5 = −0,5</span>. <span class="m">σ(−0,5) = 1/(1 + e<sup>0,5</sup>) '
         '≈ 0,3775</span>.'),
        ('Algılayıcıda <span class="m">w = (0, 1)</span>, <span class="m">b = −1</span>, <span class="m">η = 1</span>. '
         'Örnek <span class="m">x = (1, 0)</span>, hedef <span class="m">t = 1</span> (basamak: <span class="m">z ≥ 0'
         '</span> ise 1). Güncellemeden sonra ağırlıklar ne olur?',
         '<span class="m">z = 0·1 + 1·0 − 1 = −1</span>, <span class="m">y = 0</span>, hata <span class="m">t − y = 1'
         '</span>. <span class="m">w = (0 + 1·1, 1 + 1·0) = (1, 1)</span>, <span class="m">b = −1 + 1 = 0</span>. '
         'Yeni z <span class="m">= 1</span>, örnek artık doğru.'),
        ('Girdi 784, gizli katman 30, çıkış 10 birimli, tam bağlı bir ağda (her katmanda eşiklerle) kaç parametre '
         'vardır?',
         'Birinci katman <span class="m">784·30 + 30 = 23 550</span>; ikinci katman <span class="m">30·10 + 10 = 310'
         '</span>. Toplam <span class="m">23 550 + 310 = 23 860</span>.'),
        ('<span class="m">W<sub>1</sub> = [[1, 2], [0, 1]]</span>, <span class="m">W<sub>2</sub> = [[2, 0], [1, 1]]'
         '</span> ve etkinleştirmesiz iki katmanlı bir ağ var. <span class="m">x = (1, 1)</span> için çıkışı iki '
         'yoldan hesaplayın; ağ tek katmana indirilebilir mi?',
         '<span class="m">W<sub>1</sub>x = (3, 1)</span>, <span class="m">W<sub>2</sub>(3, 1) = (6, 4)</span>. Çarpım '
         '<span class="m">W<sub>2</sub>W<sub>1</sub> = [[2, 4], [1, 3]]</span> ve <span class="m">[[2, 4], [1, 3]]'
         '(1, 1) = (6, 4)</span>. Evet: iki doğrusal katman tek bir doğrusal katmana eşdeğerdir, bu yüzden gizli '
         'katmanın etkinleştirmesi doğrusal olmamalıdır.'),
        ('Geri yayılım örneğindeki ağda <span class="m">∂L/∂w<sub>2</sub> ≈ −0,0861</span> ve <span class="m">w<sub>2</sub> = '
         '−0,4</span>. <span class="m">η = 0,5</span> ile bir gradyan inişi adımından sonra '
         '<span class="m">w<sub>2</sub></span> kaç olur ve kayıp artar mı azalır mı?',
         '<span class="m">w<sub>2</sub> ← −0,4 − 0,5 · (−0,0861) ≈ −0,357</span>. Gradyan negatif olduğundan '
         '<span class="m">w<sub>2</sub></span> büyür; kayıp küçük bir adımda azalır (gradyanın ters yönü kaybın '
         'azaldığı yöndür). Adım çok büyük seçilirse bu garanti geçerli olmaz.'),
        ('Bir ağın eğitim kaybı her dönemde düşüyor, ama doğrulama kaybı 12. dönemden sonra yükseliyor. Bu neyi '
         'gösterir ve ne yapılabilir?',
         'Aşırı uydurmayı: ağ eğitim verisine özgü ayrıntıları öğrenmeye başlamıştır. 12. dönemde durmak (erken '
         'durdurma), ağırlık cezası eklemek, ağı küçültmek ya da daha fazla veri kullanmak denenebilir. Seçim '
         'doğrulama kümesiyle yapılır, test kümesiyle değil.'),
    ],
    ileri=[
        'M. Nielsen, <em>Neural Networks and Deep Learning</em> (2015, çevrimiçi): geri yayılımı küçük bir ağ ve '
        'el yazısı rakam örneğiyle adım adım türetir.',
        'S. Haykin, <em>Neural Networks and Learning Machines</em> (3. baskı, 2009): algılayıcıdan radyal tabanlı '
        'ağlara ve Hopfield ağına kadar dersin bütün konularını ders kitabı düzeyinde işler.',
        'I. Goodfellow, Y. Bengio, A. Courville, <em>Deep Learning</em> (2016): ileri yayılım ve geri yayılım '
        'konusunu derin öğrenmenin matematiksel temeli olarak anlatır.',
    ],
)
