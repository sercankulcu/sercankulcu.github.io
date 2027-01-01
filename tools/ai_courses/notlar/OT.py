# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 8 ders notu, Örüntü Tanıma: Bayes karar kuramı, en yakın komşu kuralı ve uzaklık, öznitelik uzayı ve PCA, çözümlü örnekler.',
    lead=('Bir üretim hattında vidaların boyu ölçülüyor ve bir makinenin her vidayı "sağlam" ya da "kusurlu" diye '
          'ayırması isteniyor. Kusurlu vidalar ortalamada biraz daha uzun, ama bazı sağlam vidalar da uzun çıkıyor: '
          'ölçüm tek başına kesin bir karar vermiyor. Örüntü tanıma bu durumun dersidir: ölçümlerden öznitelikler '
          'çıkarmak, sınıfların nasıl dağıldığını ve hangi hatanın ne kadar pahalı olduğunu hesaba katarak karar '
          'kuralı kurmak ve bu kuralın ne kadar yanıldığını ölçmek. Bu not dersi tanıtır ve üç çekirdek fikri küçük, '
          'elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Örüntü tanıma sistemi', 'Bir problemi algılama, ön işleme, öznitelik çıkarma, sınıflandırma ve değerlendirme '
                                  'adımlarına ayırmak; öznitelik vektörünü ve öznitelik uzayını örnekle anlatmak.'),
        ('Bayes kararı', 'Önsel olasılık, olabilirlik ve sonsal olasılıktan bir örneğin sınıfını belirlemek; hata '
                         'maliyetleri değişince karar sınırının nasıl kaydığını hesaplamak.'),
        ('En yakın komşu', 'Küçük bir veri kümesinde Öklid uzaklığıyla k-en yakın komşu kararını elle vermek; '
                           'özniteliklerin ölçeğinin kararı nasıl değiştirdiğini göstermek.'),
        ('Boyut indirgeme', '2×2 bir kovaryans matrisinden temel bileşenleri bulmak ve en büyük varyansın en ayırt edici '
                            'yön olmak zorunda olmadığını açıklamak.'),
        ('Dersin yeri', 'Örüntü tanımayı makine öğrenmesi, bilgisayarlı görü, görüntü işleme ve biyometriden ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Aynı ölçümü veren iki nesne farklı sınıflardan olabilir: 53,5 mm uzunluğunda bir vida hem sağlam hem kusurlu '
        'olabilir. Bu yüzden örüntü tanıma bir "kural bulma" problemi değil, belirsizlik altında karar verme '
        'problemidir. Sorulan şey şudur: elimizde yalnızca ölçümler varken, yanılma olasılığı ve yanılmanın maliyeti '
        'bilinerek hangi sınıfı seçmeliyiz?',
        'Ders bu soruyu bir zincir olarak ele alır. Algılayıcı ölçüm yapar; ön işleme gürültüyü ayıklar; öznitelik '
        'çıkarma ölçümü birkaç ayırt edici sayıya, yani <em>öznitelik vektörüne</em> indirger; sınıflandırıcı bu '
        'vektöre bakarak bir sınıf seçer; değerlendirme hatayı sayar. Zincirin her halkası başarıyı etkiler. '
        'Öznitelikler sınıfları ayırmıyorsa en iyi sınıflandırıcı bile bir şey yapamaz; sınıflar gerçekten '
        'örtüşüyorsa en iyi karar bile belli bir oranda yanılır.',
        ('h3', 'Öznitelik uzayı'),
        '<span class="m">d</span> öznitelik, <span class="m">d</span> boyutlu bir uzay kurar ve her örnek bu uzayda bir '
        'nokta olur. Sınıflandırıcının işi bu uzayı sınıf bölgelerine ayırmaktır; bölgeleri ayıran yüzey '
        '<em>karar sınırıdır</em>. İki öznitelikle bu sınır bir çizgi ya da eğridir, üç öznitelikle bir yüzeydir, '
        'daha fazlasında gözle göremeyiz ama aynı fikir geçerlidir. Dersin üç çekirdek fikri üç soruya karşılık gelir: '
        'en az hatalı karar nasıl verilir (Bayes), yeni nokta komşularına bakılarak nasıl sınıflanır (en yakın komşu) '
        've öznitelik uzayı çok geniş olduğunda ne yapılır (boyut indirgeme).',
    ],
    cekirdek=[
        dict(baslik='Bayes karar kuramı: önsel, olabilirlik ve maliyet', govde=[
            'İki sınıf düşünelim: sağlam (S) ve kusurlu (K) vidalar. Ölçüm yapmadan önce de sınıflar hakkında bir bilgimiz '
            'var: hattaki vidaların yüzde kaçı kusurlu? Buna <em>önsel olasılık</em> denir. Ölçümden sonra bilgimiz '
            'güncellenir. Bayes kuralı bu güncellemeyi söyler.',
            ('tanim', 'Bayes kuralı ve karar', '<p><span class="m">P(K | x) = P(x | K) · P(K) / P(x)</span>. '
             '<span class="m">P(K)</span> önsel, <span class="m">P(x | K)</span> olabilirlik (K sınıfında x ölçümünün '
             'ne kadar olağan olduğu), <span class="m">P(K | x)</span> sonsal olasılıktır. Bayes kararı sonsalı en '
             'büyük sınıfı seçer; iki sınıfta <span class="m">P(x)</span> her iki yanda aynı olduğundan '
             '<span class="m">P(x | K)·P(K)</span> ile <span class="m">P(x | S)·P(S)</span> karşılaştırılır. Bu karar, '
             'olası bütün kararlar arasında beklenen hatayı en aza indirir; sınıflar örtüştüğü için geriye kalan bu en küçük '
             'hataya <em>Bayes hatası</em> denir.</p>'),
            ('ornek', 'Vida boyundan karar vermek', '<p>Sağlam vidaların boyu ortalaması 50 mm, kusurluların 56 mm; ikisinde '
             'de standart sapma 2 mm olan normal dağılım (çan eğrisi, <a href="Bolum_32_Olasilik_ve_Istatistik.html">Bölüm 32</a>) varsayalım. Hattaki vidaların %20\'si kusurlu: '
             '<span class="m">P(K) = 0,2</span>, <span class="m">P(S) = 0,8</span> (değerler temsilidir). '
             'Ölçülen boy <span class="m">x = 53,5</span> mm.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Olabilirlik oranı.</strong> Normal yoğunluğun üssü '
             '<span class="m">−(x − μ)<sup>2</sup> / (2σ<sup>2</sup>)</span> olduğundan: sağlam için '
             '<span class="m">3,5<sup>2</sup>/8 = 1,531</span>, kusurlu için <span class="m">2,5<sup>2</sup>/8 = 0,781</span>. '
             'Oran <span class="m">P(x|K)/P(x|S) = e<sup>1,531 − 0,781</sup> = e<sup>0,75</sup> ≈ 2,12</span>: '
             'ölçüm kusurlu sınıfta yaklaşık iki kat olağan.</li>'
             '<li><strong>Önseli kat.</strong> Sonsal oran '
             '<span class="m">P(K|x)/P(S|x) = 2,12 · (0,2/0,8) ≈ 0,53</span>.</li>'
             '<li><strong>Sonsal olasılık.</strong> <span class="m">P(K|x) = 0,53 / (1 + 0,53) ≈ 0,346</span>, '
             '<span class="m">P(S|x) ≈ 0,654</span>.</li>'
             '<li><strong>Karar.</strong> Hata sayısı en az olsun istiyorsak "sağlam" deriz. Önsel eşit '
             '(0,5/0,5) olsaydı oran 2,12 kalır, <span class="m">P(K|x) ≈ 0,68</span> çıkar ve "kusurlu" derdik.</li>'
             '<li><strong>Maliyet.</strong> Kusurlu vidayı kaçırmak, sağlamı atmaktan 5 kat pahalı olsun. '
             '"Sağlam" demenin beklenen kaybı <span class="m">5 · 0,346 ≈ 1,73</span>, "kusurlu" demenin kaybı '
             '<span class="m">1 · 0,654 ≈ 0,65</span>. Kaybı küçük olan seçilir: şimdi karar "kusurlu".</li></ol>'
             '<p>Aynı ölçüm, önsel ve maliyet değişince farklı karar verdi. Bu, Bayes kuramının asıl dersidir: karar '
             'yalnızca ölçüme değil, sınıfların yaygınlığına ve hataların bedeline de bağlıdır.</p>'),
            'Bu örnekte iki dağılımın varyansı eşit olduğu için karar sınırı tek bir eşiktir: '
            '<span class="m">x* = (μ<sub>S</sub> + μ<sub>K</sub>)/2 + σ<sup>2</sup>/(μ<sub>K</sub> − μ<sub>S</sub>) · '
            'ln(P(S)/P(K))</span>; <span class="m">x &gt; x*</span> ise "kusurlu" deriz. Eşit önsel ve eşit maliyette '
            'eşik iki ortalamanın ortasıdır, yani 53 mm. Önsel 0,8/0,2 iken eşik '
            '<span class="m">53 + (4/6) · ln 4 ≈ 53,92</span> mm\'ye kayar. Kusurluyu kaçırmak 5 kat pahalıysa <span class="m">P(K)</span> 5 ile çarpılır, oran '
            '<span class="m">0,8 / (5 · 0,2) = 0,8</span> olur ve eşik '
            '<span class="m">53 + (4/6) · ln(0,8) ≈ 52,85</span> mm\'ye iner. Kusurlu vidayı kaçırmak pahalı olduğu '
            'için eşik aşağı iner: daha kısa vidalar da şüpheli sayılır.',
            ('hata', '<p>Karar sınırını her zaman iki sınıf ortalamasının ortası sanmak. Ortalamanın ortası yalnızca sınıflar '
             'eşit sıklıkta ve hatalar eşit pahalıysa doğrudur. Yukarıda eşik 53 mm değil 53,92 mm bulundu; 53,5 mm\'lik '
             'vida ortalamanın ortasının üstünde olduğu hâlde "sağlam" seçildi. Sınıflar dengesizse eşik, sık olan sınıftan '
             'uzağa, seyrek olan sınıfa doğru kayar.</p>'),
        ]),
        dict(baslik='En yakın komşu kuralı ve uzaklık', govde=[
            'Bayes kararı sınıf dağılımlarını bilmeyi gerektirir. Gerçek problemlerde elimizde dağılım değil, '
            'etiketli örnekler vardır. <em>En yakın komşu</em> kuralı dağılımı kestirmeden doğrudan örneklere bakar: '
            'yeni nokta, öznitelik uzayında kendisine en yakın etiketli örneğin sınıfına atanır. '
            '<em>k-en yakın komşu</em> (k-NN) kuralında en yakın <span class="m">k</span> örneğe bakılır ve içlerinde en '
            'çok görülen sınıf seçilir. Eğitim yoktur; bütün örnekler saklanır ve karar anında uzaklıklar hesaplanır.',
            ('tanim', 'Öklid uzaklığı', '<p>İki öznitelik vektörü <span class="m">a</span> ve <span class="m">b</span> '
             'için <span class="m">d(a, b) = √( Σ (a<sub>j</sub> − b<sub>j</sub>)<sup>2</sup> )</span>. Başka uzaklıklar '
             'da vardır (Manhattan, Mahalanobis), ama karar her zaman "yakın" sözcüğünün neyi ölçtüğüne bağlıdır.</p>'),
            ('ornek', 'Altı noktayla k-NN', '<p>İki öznitelikli altı etiketli örnek: A sınıfından '
             '<span class="m">(1, 1), (2, 1), (1, 3)</span>; B sınıfından <span class="m">(4, 2), (5, 4), (4, 5)</span>. '
             'Sınıflanacak nokta <span class="m">q = (3, 2)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Uzaklıklar.</strong> B(4,2): <span class="m">√(1 + 0) = 1</span>; A(2,1): '
             '<span class="m">√(1 + 1) ≈ 1,41</span>; A(1,1): <span class="m">√(4 + 1) ≈ 2,24</span>; '
             'A(1,3): <span class="m">√(4 + 1) ≈ 2,24</span>; B(5,4): <span class="m">√(4 + 4) ≈ 2,83</span>; '
             'B(4,5): <span class="m">√(1 + 9) ≈ 3,16</span>.</li>'
             '<li><strong>k = 1.</strong> En yakın örnek B(4,2); karar B.</li>'
             '<li><strong>k = 3.</strong> En yakın üçü B(4,2), A(2,1) ve 2,24 uzaklıktaki A örneklerinden biri; '
             'ikisi de A\'dır. İki A, bir B: karar A.</li>'
             '<li><strong>k = 5.</strong> Üç A (2,24\'e kadar) ve iki B (1 ve 2,83): karar yine A.</li></ol>'
             '<p>Aynı nokta, k\'ye göre farklı sınıflandı. k = 1 tek bir komşuya, belki gürültülü bir örneğe bağlıdır; '
             'k büyüdükçe karar düzleşir. Cover ve Hart\'ın 1967 sonucuna göre örnek sayısı sonsuza giderken 1-NN '
             'kuralının hatası Bayes hatasının en çok iki katıdır; yani bu basit kural, dağılım hakkında hiçbir '
             'varsayım yapmadan bile makul bir sonuç verir.</p>'),
            'k\'yi seçmek bir model seçimidir: çok küçük k aşırı uydurmaya, çok büyük k aşırı düzleşmeye götürür. '
            'İki sınıfta genellikle tek sayı alınır (oylar eşit çıkmasın diye) ve doğrulama kümesiyle ya da çapraz doğrulamayla seçilir; '
            'bu yöntemler <a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a> dersinde işlenir.',
            ('hata', '<p>Öznitelikleri ölçekleri farklı olduğu hâlde doğrudan kullanmak. Bir kişiyi yaş ve gelirle '
             'tanıyalım: sınanan kişi <span class="m">q = (30 yaş, 50 000 TL)</span>; iki örnek '
             '<span class="m">p<sub>1</sub> = (60, 50 500)</span> ve <span class="m">p<sub>2</sub> = (31, 56 000)</span>. '
             'Ham uzaklıklar: <span class="m">d(q, p<sub>1</sub>) = √(30<sup>2</sup> + 500<sup>2</sup>) ≈ 501</span> ve '
             '<span class="m">d(q, p<sub>2</sub>) = √(1 + 6000<sup>2</sup>) ≈ 6000</span>. En yakın '
             'p<sub>1</sub> çıkar; 30 yaş fark, yalnızca gelir sayıları büyük olduğu için hiç hesaba katılmaz. Her özniteliği '
             'aralığına bölersek (yaş aralığı 50, gelir aralığı 80 000 varsayalım) uzaklıklar '
             '<span class="m">√(0,6<sup>2</sup> + 0,00625<sup>2</sup>) ≈ 0,60</span> ve '
             '<span class="m">√(0,02<sup>2</sup> + 0,075<sup>2</sup>) ≈ 0,078</span> olur; en yakın artık '
             'p<sub>2</sub>\'dir. Uzaklığa dayanan yöntemlerde öznitelikler önce ölçeklenir.</p>'),
        ]),
        dict(baslik='Öznitelik uzayı ve boyut indirgeme: PCA', govde=[
            'Ölçüm sayısı arttıkça öznitelik uzayı genişler, ama örnek sayısı aynı kalır; örnekler uzayda seyrekleşir ve '
            'komşular artık gerçekte yakın olmaz. Buna <em>boyut laneti</em> denir. Çözüm, öznitelik sayısını azaltmaktır: '
            'ya en yararlı olanları <em>seçmek</em> ya da özniteliklerin birleşimlerinden daha az sayıda yeni öznitelik '
            '<em>çıkarmaktır</em>. İkinci yolun en bilinen yöntemi <strong>temel bileşen çözümlemesidir</strong> (PCA).',
            ('tanim', 'PCA', '<p>Veriyi, varyansın en büyük olduğu yönlere döndürür. Önce verinin ortalaması çıkarılır; '
             'sonra kovaryans matrisinin özvektörleri bulunur. Özdeğer o yöndeki varyanstır. En büyük özdeğerli özvektör '
             'birinci temel bileşendir. Veri yalnızca ilk birkaç bileşene izdüşürülürse boyut azalır.</p>'),
            ('ornek', 'Beş noktanın temel bileşenleri', '<p>Beş örnek: <span class="m">(1,2), (2,3), (3,5), (4,4), (5,6)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortalama.</strong> <span class="m">(3, 4)</span>. Ortalama çıkarılınca sapmalar '
             '<span class="m">(−2,−2), (−1,−1), (0,1), (1,0), (2,2)</span>.</li>'
             '<li><strong>Kovaryans</strong> (<span class="m">n − 1 = 4</span> ile bölerek): '
             '<span class="m">s<sub>xx</sub> = (4+1+0+1+4)/4 = 2,5</span>; '
             '<span class="m">s<sub>yy</sub> = (4+1+1+0+4)/4 = 2,5</span>; '
             '<span class="m">s<sub>xy</sub> = (4+1+0+0+4)/4 = 2,25</span>. '
             'Matris <span class="m">[[2,5; 2,25], [2,25; 2,5]]</span>.</li>'
             '<li><strong>Özdeğerler.</strong> <span class="m">[[a, b], [b, a]]</span> biçimindeki bir matrisin '
             'özdeğerleri <span class="m">a ± b</span>\'dir; burada köşegen değerleri eşit olduğu için '
             '<span class="m">λ = 2,5 ± 2,25</span>: <span class="m">λ<sub>1</sub> = 4,75</span>, '
             '<span class="m">λ<sub>2</sub> = 0,25</span>. Özvektörler <span class="m">(1, 1)/√2</span> ve '
             '<span class="m">(1, −1)/√2</span>.</li>'
             '<li><strong>Açıklanan varyans.</strong> <span class="m">4,75 / (4,75 + 0,25) = %95</span>. İki özniteliği '
             'tek bileşenle değiştirsek varyansın %95\'ini koruruz.</li>'
             '<li><strong>İzdüşüm.</strong> Birinci bileşendeki değerler '
             '<span class="m">(d<sub>x</sub> + d<sub>y</sub>)/√2</span>: '
             '<span class="m">−2,83; −1,41; 0,71; 0,71; 2,83</span>. İki boyutlu veri tek sayıya indi.</li></ol>'),
            'PCA etiketlere bakmaz. Yalnızca verinin yayıldığı yönü bulur; sınıfları ayıran yönü bulmaz. Sınıfları ayırmayı '
            'amaçlayan bir yöntem, sınıf ortalamalarını uzaklaştırıp her sınıfın içindeki yayılmayı küçülten yönü arayan '
            'Fisher doğrusal ayırtaç analizidir (LDA; <a href="Bolum_06_Dogal_Dil_Isleme.html">Bölüm 6</a>\'daki konu '
            'modelleme yöntemiyle yalnız kısaltması aynıdır). Matris, özdeğer ve özvektör kavramları '
            '<a href="Bolum_31_Dogrusal_Cebir.html">Doğrusal Cebir</a> dersinde ayrıntılı işlenir.',
            ('hata', '<p>En büyük varyanslı yönün en ayırt edici yön olduğunu sanmak. Altı nokta: A sınıfı '
             '<span class="m">(1,2), (3,4), (5,6)</span>, B sınıfı <span class="m">(2,1), (4,3), (6,5)</span>. Kovaryans '
             'matrisi <span class="m">[[3,5; 2,9], [2,9; 3,5]]</span>, özdeğerler <span class="m">6,4</span> ve '
             '<span class="m">0,6</span>; birinci bileşen varyansın %91\'ini taşır. Ama bu yönde (1,1)/√2 iki sınıfın '
             'izdüşümü aynıdır (her ikisi için 3, 7, 11 bölü √2); sınıflar tamamen karışır. Sınıfları ayıran yön '
             '(1,−1)/√2\'dir: A için hep −1/√2, B için hep +1/√2. PCA\'nın "az varyanslı" diye attığı bileşen, '
             'burada bütün ayırt edici bilgiyi taşıyor.</p>'),
        ]),
    ],
    ozet=[
        'Örüntü tanıma, ölçümden öznitelik vektörü çıkarıp sınıf kararı verir; zincir algılama, ön işleme, öznitelik '
        'çıkarma, sınıflandırma ve değerlendirmeden oluşur.',
        'Bayes kararı sonsal olasılığı en büyük sınıfı seçer; sonsal, olabilirlik ile önselin çarpımıyla orantılıdır ve hata '
        'maliyetleri karar sınırını kaydırır.',
        'Sınıflar örtüşüyorsa en iyi karar bile yanılır; bu alt sınır Bayes hatasıdır.',
        'En yakın komşu kuralı dağılımı bilmeden doğrudan etiketli örneklere bakar; sonuç k\'ye ve uzaklığa, dolayısıyla '
        'özniteliklerin ölçeğine bağlıdır.',
        'Öznitelik sayısı artınca örnekler seyrekleşir (boyut laneti); PCA varyansı koruyan yönlere indirger ama sınıfları '
        'ayıran yönü garanti etmez.',
    ],
    sorular=[
        ('Hattaki vidaların %10\'u kusurlu. Bir test kusurlu vidayı %90 olasılıkla, sağlam vidayı %20 olasılıkla '
         '"kusurlu" olarak işaretliyor. Vida "kusurlu" işaretlendi; gerçekten kusurlu olma olasılığı nedir?',
         'Bayes kuralı: <span class="m">P(K|+) = 0,9 · 0,1 / (0,9 · 0,1 + 0,2 · 0,9) = 0,09 / 0,27 = 1/3</span>. '
         'Test iyi görünse de kusurlu vida seyrek olduğu için işaretlenenlerin yalnızca üçte biri gerçekten kusurludur.'),
        ('Sağlam ve kusurlu sınıflarının ortalamaları 10 ve 14, ikisinin de standart sapması 2 olsun. Önsel olasılıklar '
         '0,9 (sağlam) ve 0,1 (kusurlu). Bayes karar eşiğini bulun. Eşit önselde eşik ne olurdu?',
         'Eşit önselde eşik ortalamaların ortasıdır: 12. Önsel 0,9/0,1 iken '
         '<span class="m">x* = 12 + (4/4) · ln(0,9/0,1) = 12 + ln 9 ≈ 14,20</span>. Eşik kusurlu sınıfın ortalamasının '
         '(14) bile üstüne çıkar: sağlam vidalar o kadar çoktur ki ölçüm 14 olsa bile karar "sağlam"dır.'),
        ('Örnek 8.2\'deki altı noktalık veri için <span class="m">q = (3, 2)</span> noktasını k = 1 ve k = 5 ile '
         'sınıflandırın.',
         'Uzaklık sırası: B(4,2) 1; A(2,1) 1,41; A(1,1) ve A(1,3) 2,24; B(5,4) 2,83; B(4,5) 3,16. k = 1: B. k = 5: '
         'üç A, iki B; karar A. k seçimi kararı değiştirdi.'),
        ('Kovaryans matrisi <span class="m">[[3, 1], [1, 3]]</span> olan veride özdeğerleri ve birinci bileşenin açıkladığı '
         'varyans oranını bulun.',
         'Köşegen eşit olduğundan <span class="m">λ = 3 ± 1</span>: 4 ve 2 (özvektörler (1,1)/√2 ve (1,−1)/√2). Oran '
         '<span class="m">4 / (4 + 2) = 2/3 ≈ %66,7</span>. Tek bileşene inersek varyansın üçte biri kaybolur.'),
        ('İki sınıfın öznitelikleri de aynı dağılımdan geliyor ve önseller 0,7 ve 0,3. Hangi sınıflandırıcı kurulursa '
         'kurulsun beklenen hatanın alt sınırı nedir?',
         'Ölçüm sınıfı hakkında hiçbir şey söylemediği için en iyi karar her zaman sık olan sınıfı seçmektir; hata 0,3. '
         'Bu Bayes hatasıdır: sınıflar tamamen örtüştüğünde hiçbir yöntem bundan iyisini yapamaz.'),
        ('Bir öğrenci önce bütün veriye bakıp 1000 öznitelikten sınıfla en ilişkili 20\'sini seçiyor, sonra bu 20 '
         'öznitelikle çapraz doğrulama yapıp hatayı raporluyor. Neden yanıltıcıdır?',
         'Öznitelik seçimi etiketleri kullandı ve test parçalarını da gördü; çapraz doğrulamanın her katında test verisi '
         'seçime sızmış oldu, bu yüzden hata gerçekte olduğundan düşük çıkar. Seçim her katın yalnızca eğitim '
         'parçasında yapılmalıdır.'),
    ],
    ileri=[
        'R. O. Duda, P. E. Hart ve D. G. Stork, <em>Pattern Classification</em> (2. baskı, 2001): Bayes karar kuramından '
        'en yakın komşuya ve PCA\'ya bu notun konularını ders kitabı düzeyinde anlatır.',
        'C. M. Bishop, <em>Pattern Recognition and Machine Learning</em> (2006): olasılıksal bakışı daha geniş '
        'kurar; Bayes yöntemleri ve karışım modelleri için iyi bir sonraki adımdır.',
        'S. Theodoridis ve K. Koutroumbas, <em>Pattern Recognition</em> (4. baskı, 2009): sınıflandırıcılar, öznitelik '
        'seçimi ve kümeleme konularını mühendislik bakışıyla ele alır.',
    ],
)
