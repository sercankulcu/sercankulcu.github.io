# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 7 ders notu, Pekiştirmeli Öğrenme: ödül, getiri ve politika, Bellman denklemi ve değer yinelemesi, Q-öğrenme ve keşif, çözümlü örnekler.',
    lead=('Bir çocuğa bisiklet sürmeyi anlatan bir kural listesi yazmak neredeyse imkânsızdır; çocuk düşe kalka dener ve '
          'dengenin nasıl kurulduğunu kendisi bulur. Elinde yalnızca "düştün" ya da "ilerledin" gibi gecikmeli geri '
          'bildirimler vardır. Pekiştirmeli öğrenme bu öğrenme biçiminin dersidir: bir etmen çevreyle etkileşir, yalnız '
          'ödül sinyaline bakar ve uzun vadede toplam ödülü en büyük yapan davranışı bulmaya çalışır. Bu not dersi '
          'tanıtır ve üç çekirdek fikrini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Etkileşim döngüsü', 'Bir problemi etmen, çevre, durum, eylem ve ödül cinsinden kurmak; pekiştirmeli öğrenmeyi '
                              'denetimli öğrenmeden ayırmak.'),
        ('Getiri', 'Bir ödül dizisinin indirimli getirisini hesaplamak ve indirim çarpanının davranışa etkisini açıklamak.'),
        ('Değer yinelemesi', 'Küçük bir Markov karar sürecinde Bellman en iyilik denklemini elle birkaç tur uygulayıp en '
                             'iyi politikayı okumak.'),
        ('Q-öğrenme ve keşif', 'Bir Q-öğrenme güncellemesini hesaplamak; ε-açgözlü seçimi ve keşif ile sömürü dengesini '
                               'açıklamak.'),
        ('Dersin yeri', 'Pekiştirmeli öğrenmeyi makine öğrenmesi, optimizasyon, çok etmenli sistemler ve robotikten '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Denetimli öğrenmede her örneğin yanında doğru yanıt bulunur. Pekiştirmeli öğrenmede böyle bir öğretmen yoktur: '
        'etmen bir eylem yapar, çevre ona yeni bir durum ve bir sayı, yani <em>ödül</em>, döndürür. Ödül "iyi gittin" '
        'der ama "şunu yapmalıydın" demez. Üstelik ödül çoğu zaman gecikmelidir: satrançta bir hamlenin değeri '
        'oyun bittikten sonra anlaşılır. Etmenin sorusu şudur: şimdi hangi eylemi seçersem <em>ilerideki</em> toplam '
        'ödül en büyük olur?',
        'Bu soru iki zorluk getirir. Birincisi <em>kredi atama</em>: sonuçta alınan ödül, daha önceki hangi eylemler '
        'sayesindedir? İkincisi <em>veri</em>: etmen verisini kendi eylemleriyle toplar, yani yaptığı seçimler '
        'karşılaşacağı örnekleri belirler. Hiç denemediği bir eylemin iyi olup olmadığını bilemez; bilineni '
        'kullanmakla yeniyi denemek arasında bir denge gerekir (keşif ve sömürü).',
        ('h3', 'Dersin kurduğu çerçeve'),
        'Ders bu problemi önce biçimsel bir modelle, <em>Markov karar süreciyle</em> (MKS) kurar: durumlar, eylemler, '
        'geçiş olasılıkları ve ödüller. "Markov" sözü, bir sonraki durumun yalnız şimdiki duruma ve seçilen eyleme '
        'bağlı olduğunu, daha eski geçmişe bakmak gerekmediğini anlatır. Çevrenin modeli biliniyorsa dinamik programlama ile en iyi davranış hesaplanır. '
        'Model bilinmiyorsa etmen deneyimden öğrenir: Monte Carlo ve zamansal fark yöntemleri, Q-öğrenme ve SARSA bunun '
        'klasik örnekleridir. Durum sayısı büyüyünce tablo yerine bir fonksiyon yaklaşıklayıcı, günümüzde çoğunlukla bir '
        'sinir ağı, kullanılır; buna derin pekiştirmeli öğrenme denir. Aşağıdaki üç çekirdek bölüm bu zincirin '
        'ilk halkalarını, yani getiriyi, Bellman denklemini ve Q-öğrenmeyi, küçük bir koridor dünyasında işler.',
    ],
    cekirdek=[
        dict(baslik='Ödül, getiri ve politika', govde=[
            'Etmen her adımda bir <em>durum</em> görür, bir <em>eylem</em> seçer, çevreden bir <em>ödül</em> ve yeni '
            'durum alır. Eylem seçme kuralına <strong>politika</strong> denir. Amaç tek bir adımın ödülünü değil, '
            'ödüllerin uzun vadeli toplamını, yani <em>getiriyi</em>, en büyük yapmaktır. Gelecekteki ödüller '
            'bugünküler kadar değerli sayılmaz; her adım için bir <em>indirim çarpanı</em> '
            '<span class="m">γ</span> (0 ≤ γ ≤ 1) uygulanır.',
            ('tanim', 'İndirimli getiri', '<span class="m">G<sub>t</sub> = r<sub>t+1</sub> + γ r<sub>t+2</sub> + '
             'γ<sup>2</sup> r<sub>t+3</sub> + … = r<sub>t+1</sub> + γ G<sub>t+1</sub></span>. γ sıfıra yakınsa etmen '
             'yalnız yakın ödüle bakar, bire yakınsa uzak ödülleri de önemser.'),
            'Elle hesaplayacağımız dünya bir koridordur: durumlar <span class="m">1, 2, 3</span> ve hedef durum '
            '<span class="m">H</span> yan yana dizilmiştir (1 − 2 − 3 − H). Eylemler "sağ" ve "sol"dur. Sağ eylemi bir '
            'sonraki duruma götürür, sol eylemi bir önceki duruma; 1. durumda sol eylem yerinde bırakır. Her adım '
            '−1 ödül verir (zaman kaybı bir maliyettir); yalnız hedefe giren adımın ödülü −1 yerine +10\'dur. Hedefe '
            'ulaşınca <em>bölüm</em> (episode), yani baştan sona bir deneme, biter. '
            'İndirim çarpanı <span class="m">γ = 0,9</span> alınır.',
            ('ornek', 'İki politikanın getirisi', '<p>Etmen 1. durumdan başlıyor. İki politikayı karşılaştıralım.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Doğrudan git.</strong> Eylemler sağ, sağ, sağ; ödüller <span class="m">−1, −1, +10</span>. '
             '<span class="m">G = −1 + 0,9·(−1) + 0,9<sup>2</sup>·10 = −1 − 0,9 + 8,1 = 6,2</span>.</li>'
             '<li><strong>Dolambaçlı git.</strong> Önce sol (yerinde kalır), sonra sağ, sağ, sağ; ödüller '
             '<span class="m">−1, −1, −1, +10</span>. <span class="m">G = −1 − 0,9 − 0,81 + 0,9<sup>3</sup>·10 = '
             '−2,71 + 7,29 = 4,58</span>.</li>'
             '<li><strong>Karşılaştırma.</strong> Doğrudan yol daha büyük getiri verir (6,2 &gt; 4,58). Getiri, iki '
             'ödül dizisini tek bir sayıyla sıralamamızı sağlar.</li>'
             '<li><strong>Özyineli yazış.</strong> <span class="m">G<sub>t</sub> = r + γ G<sub>t+1</sub></span> '
             'ilişkisiyle sondan başa gidelim: 3. durumdan sağa gidince getiri 10; 2. durumda '
             '<span class="m">−1 + 0,9·10 = 8</span>; 1. durumda <span class="m">−1 + 0,9·8 = 6,2</span>. İlk '
             'hesapla aynı sonuç.</li></ol>'
             '<p>İndirim çarpanı davranışı değiştirir. <span class="m">γ = 0</span> alınırsa her iki yolun getirisi de '
             'yalnız ilk adımın ödülüdür (−1); etmen hedefi hiç göremez. <span class="m">γ = 1</span> alınırsa doğrudan '
             'yolun getirisi <span class="m">−2 + 10 = 8</span>, dolambaçlı yolunki <span class="m">−3 + 10 = 7</span> '
             'olur; sıralama korunur ama hiç bitmeyen görevlerde toplam sonsuza gidebilir. Bu yüzden γ genellikle '
             '1\'den biraz küçük seçilir.</p>'),
            'Politika deterministik olabilir, yani aynı durumda hep aynı eylemi seçer ("1. durumda sağ"), ya da olasılıksal ("%90 sağ, %10 sol"). Dersin geri '
            'kalanı, getiriyi en büyük yapan <em>en iyi politikayı</em> bulmanın yollarını anlatır.',
            ('hata', '<p>Ödül ile getiriyi karıştırmak. Ödül bir adımda çevreden gelen anlık sayıdır; getiri, o andan '
             'sonraki bütün ödüllerin indirimli toplamıdır. Yukarıdaki koridorda 1. durumda atılan ilk sağ adımın ödülü '
             '−1\'dir, ama getirisi 6,2\'dir. Etmen anlık ödüle göre değil, getiriye göre karar vermelidir.</p>'),
        ]),
        dict(baslik='Bellman denklemi ve değer yinelemesi', govde=[
            'Getiriyi her seferinde baştan toplamak yerine <strong>değer fonksiyonu</strong> kullanılır: bir durumdan '
            'başlayıp bir politikayı izlerken beklenen getiri. En iyi politikanın değerine <em>en iyi değer</em> '
            '<span class="m">V*</span> denir. Özyineli yazış (<span class="m">G = r + γ G\'</span>) en iyi değerler için '
            'aşağıdaki denkleme varır; Bellman bu fikri 1957\'de ortaya koymuştur.',
            ('tanim', 'Bellman en iyilik denklemi (deterministik dünya)', '<span class="m">V*(s) = max<sub>a</sub> '
             '[ r(s, a) + γ · V*(s\') ]</span>; burada <span class="m">s\'</span>, <span class="m">s</span> durumunda '
             '<span class="m">a</span> eyleminden sonra gelinen durumdur; <span class="m">max<sub>a</sub></span>, bütün eylemler '
             'denenince çıkan en büyük değerdir. Dünyanın deterministik olması, bir eylemin hep aynı duruma götürmesi '
             'demektir. Hedef durumun değeri 0 sayılır.'),
            'Denklemin sağ yanı bilinmeyen <span class="m">V*</span> değerlerini içerir; bu yüzden tek seferde çözmek '
            'yerine <strong>değer yinelemesi</strong> uygulanır: bütün değerlerle sıfırdan başla, denklemin sağ yanını '
            'her durum için hesaplayıp değerleri yenile, değerler değişmeyince dur. Her turda değerler gerçeğe biraz '
            'daha yaklaşır.',
            ('ornek', 'Koridorda değer yinelemesi', '<p>Bir önceki kesimdeki koridor: <span class="m">γ = 0,9</span>, '
             'hedefe girişte +10, diğer adımlarda −1. Başlangıçta <span class="m">V = (0, 0, 0)</span> '
             '(1., 2., 3. durum). Her turda değerleri bir önceki turun değerlerinden hesaplıyoruz.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tur 1.</strong> 3. durum: sağ <span class="m">10 + 0,9·0 = 10</span>, sol '
             '<span class="m">−1 + 0 = −1</span>; en büyüğü 10. 2. ve 1. durumda her iki eylem '
             '<span class="m">−1 + 0,9·0 = −1</span>. Sonuç <span class="m">V = (−1, −1, 10)</span>.</li>'
             '<li><strong>Tur 2.</strong> 2. durum: sağ <span class="m">−1 + 0,9·10 = 8</span>, sol '
             '<span class="m">−1 + 0,9·(−1) = −1,9</span>; en büyüğü 8. 1. durum: iki eylem de '
             '<span class="m">−1 + 0,9·(−1) = −1,9</span>. 3. durum 10 olarak kalır. '
             '<span class="m">V = (−1,9, 8, 10)</span>.</li>'
             '<li><strong>Tur 3.</strong> 1. durum: sağ <span class="m">−1 + 0,9·8 = 6,2</span>, sol '
             '<span class="m">−1 + 0,9·(−1,9) = −2,71</span>; 6,2. 2. durum 8, 3. durum 10 olarak kalır. '
             '<span class="m">V = (6,2, 8, 10)</span>.</li>'
             '<li><strong>Tur 4.</strong> 1. durumda sol eylem artık <span class="m">−1 + 0,9·6,2 = 4,58</span>; yine '
             'sağ (6,2) kazanır. Hiçbir değer değişmedi: yineleme bitti. '
             '<span class="m">V* = (6,2, 8, 10)</span>.</li>'
             '<li><strong>Politikayı okumak.</strong> Her durumda en büyük değeri veren eylem sağdır: '
             'en iyi politika "hep sağa git". 1. durumun değeri olan 6,2, önceki kesimde elle bulduğumuz '
             'doğrudan yolun getirisidir.</li></ol>'
             '<p>Bilgi hedeften geriye doğru yayıldı: 3. durum ilk turda, 2. durum ikinci turda, 1. durum üçüncü turda '
             'doğru değerini aldı. Hedef kaç adım uzaktaysa o kadar tur gerekir.</p>'),
            'Değer yinelemesi çevrenin modelini, yani hangi eylemin hangi duruma götürdüğünü ve ödülü bilmeyi '
            'gerektirir. Bu bir dinamik programlama yöntemidir ve <a href="Bolum_33_Optimizasyon.html">Optimizasyon</a> '
            'ile Algoritmalar derslerinde görülen fikirlerin akrabasıdır. Durum sayısı çok büyükse tüm durumları '
            'taramak mümkün olmaz; model bilinmiyorsa hesap hiç yapılamaz. Üçüncü çekirdek bölüm bu iki '
            'engeli aşar.',
            ('hata', '<p>Yinelemeyi erken bırakmak. Tur 1\'in sonunda 2. durumun değeri −1\'dir, oysa en iyi değeri '
             '8\'dir; hedefteki ödül bilgisi her turda yalnız bir durum daha geriye ulaşır. Değerler artık '
             'değişmeyene kadar sürmeyen bir yineleme yanlış bir politika verebilir: Tur 1\'in sonundaki '
             'değerlerle 1. durumda sağ ve sol eylemler eşit görünür (ikisi de −1 + 0,9·(−1) = −1,9).</p>'),
        ]),
        dict(baslik='Q-öğrenme ve keşif', govde=[
            'Çevrenin modeli bilinmiyorsa etmen deneyimden öğrenir. Bunun için durum yerine <em>durum-eylem çiftinin</em> '
            'değeri tutulur: <span class="m">Q(s, a)</span>, <span class="m">s</span> durumunda <span class="m">a</span> '
            'eylemini yapıp ardından en iyi davranışı izlemenin beklenen getirisi. Q tablosu bilinince politika kolaydır: '
            'her durumda Q\'su en büyük olan eylemi seç. Watkins\'in 1989\'da önerdiği <strong>Q-öğrenme</strong>, '
            'Q değerlerini her adımdan sonra, görülen geçişle günceller.',
            ('tanim', 'Q-öğrenme güncellemesi', '<span class="m">Q(s, a) ← Q(s, a) + α · [ r + γ · max<sub>a\'</sub> '
             'Q(s\', a\') − Q(s, a) ]</span>. Köşeli parantezin içi <em>zamansal fark (TD) hatasıdır</em>: '
             '"hedef" (<span class="m">r + γ max Q(s\', ·)</span>) ile eski tahmin arasındaki fark. '
             '<span class="m">a\'</span>, yeni durumda seçilebilecek eylemleri; <span class="m">max Q(s\', ·)</span>, bu '
             'eylemlerin Q değerlerinden en büyüğünü gösterir. <span class="m">α</span> öğrenme hızıdır.'),
            'Bu, gradyan inişine benzer: tahmin, hedefe doğru küçük bir adımla çekilir. Hedefin kendisi de '
            'bir tahmin içerir (bir sonraki durumun Q değeri); bu yüzden yönteme "tahmini tahminle düzeltme" '
            'denir (Sutton\'ın 1988\'deki zamansal fark fikri).',
            ('ornek', 'Bir Q-öğrenme güncellemesi', '<p>Aynı koridor. Q tablosunun şu anki değerleri: '
             '<span class="m">Q(2, sağ) = 0</span> ve 3. durumda <span class="m">max Q(3, ·) = 4</span> '
             '(değerler temsilidir). <span class="m">α = 0,5</span>, <span class="m">γ = 0,9</span>. Etmen 2. durumda sağ '
             'eylemini seçiyor, 3. duruma geçiyor ve −1 ödül alıyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Hedef.</strong> <span class="m">r + γ max Q(3, ·) = −1 + 0,9·4 = 2,6</span>.</li>'
             '<li><strong>TD hatası.</strong> <span class="m">2,6 − Q(2, sağ) = 2,6 − 0 = 2,6</span>.</li>'
             '<li><strong>Güncelleme.</strong> <span class="m">Q(2, sağ) ← 0 + 0,5 · 2,6 = 1,3</span>.</li>'
             '<li><strong>Yorum.</strong> Doğru değer 8 olduğundan tahmin az yaklaştı. Q değerleri tek '
             'adımda değil, aynı geçişler defalarca görülerek gerçeğe yakınsar; bilgi hedeften geriye doğru, '
             'değer yinelemesindeki gibi, yayılır.</li></ol>'),
            ('h3', 'Keşif ve sömürü'),
            'Etmen hep Q\'su en büyük eylemi seçerse (açgözlü politika), erken tahminler yanlışsa daha iyi bir eylemi '
            'hiç denemeyebilir. Bu yüzden bazen rastgele eylem seçilir. En yaygın kural <strong>ε-açgözlüdür</strong>: '
            '<span class="m">1 − ε</span> olasılıkla en iyi bilinen eylem, <span class="m">ε</span> olasılıkla '
            'rastgele bir eylem seçilir. Rastgele seçim bütün eylemler arasından yapıldığı için açgözlü eylemin toplam '
            'olasılığı <span class="m">1 − ε + ε/k</span>\'dır (<span class="m">k</span> eylem sayısı).',
            ('ornek', 'Çok kollu haydutta tahmin', '<p>"Çok kollu haydut", her kolu farklı '
             'ortalama ödül veren bir kumar makinesidir; durum yoktur, tek soru hangi kolun çekileceğidir. Makinemiz iki '
             'kollu olsun. Etmen 1. kolu üç kez çekiyor ve '
             '<span class="m">1, 0, 1</span> ödüllerini alıyor. Değer tahmini her ödülle <em>artımlı ortalamayla</em> '
             'güncellenir: <span class="m">Q<sub>n</sub> = Q<sub>n−1</sub> + (r<sub>n</sub> − Q<sub>n−1</sub>)/n</span>.</p>'
             '<ol class="nt-steps">'
             '<li><span class="m">Q<sub>1</sub> = 0 + (1 − 0)/1 = 1</span>.</li>'
             '<li><span class="m">Q<sub>2</sub> = 1 + (0 − 1)/2 = 0,5</span>.</li>'
             '<li><span class="m">Q<sub>3</sub> = 0,5 + (1 − 0,5)/3 ≈ 0,667</span>; üç ödülün ortalamasıyla aynıdır.</li>'
             '<li>2. kol hiç çekilmedi, tahmini hâlâ 0. Açgözlü etmen 1. kolu çekmeyi sürdürür ve 2. kolun belki '
             'daha iyi olduğunu hiç öğrenemez. <span class="m">ε = 0,1</span> ve iki kolla 2. kol her adımda '
             '<span class="m">ε/2 = %5</span> olasılıkla denenir.</li></ol>'),
            'Q-öğrenme <em>politika dışı</em> (off-policy) bir yöntemdir: güncellemede bir sonraki durumda en iyi eylemi '
            '(max) varsayar, etmenin gerçekte hangi eylemi seçtiğine bakmaz. Etmenin gerçekten seçtiği eylemi '
            'kullanan benzeri <strong>SARSA</strong>\'dır (politika içi; adı kullandığı beşliden gelir: durum, eylem, '
            'ödül, durum, eylem). Durum sayısı çok büyükse tablo yerine bir '
            'sinir ağı kullanılır (derin Q-ağı; ortak zemin için '
            '<a href="Bolum_05_Derin_Ogrenme.html">Derin Öğrenme</a>).',
            ('hata', '<p>Q-öğrenmenin tek bir geçişten sonra doğru değeri bulacağını sanmak, ya da keşfi tümüyle '
             'kapatmak. Yukarıdaki güncellemede Q 0\'dan 1,3\'e çıktı, oysa doğru değer 8\'di. Ayrıca öğrenme '
             'bittikten sonra da eğitimdeki ε ile değerlendirme yapmak başarımı olduğundan düşük gösterir; '
             'değerlendirmede genellikle ε = 0 ya da çok küçük bir değer kullanılır.</p>'),
        ]),
    ],
    ozet=[
        'Pekiştirmeli öğrenmede etmen çevreden yalnız durum ve ödül alır; doğru eylem söylenmez ve ödül gecikmeli '
        'gelebilir.',
        'Amaç anlık ödül değil indirimli getiridir: <span class="m">G = r<sub>1</sub> + γ r<sub>2</sub> + '
        'γ<sup>2</sup> r<sub>3</sub> + …</span>; politika, durumdan eyleme giden kuraldır.',
        'Değer fonksiyonu beklenen getiridir; Bellman en iyilik denklemi <span class="m">V*(s) = max<sub>a</sub> '
        '[r + γ V*(s\')]</span> ve değer yinelemesi, model biliniyorsa en iyi politikayı bulur.',
        'Model bilinmiyorsa Q-öğrenme <span class="m">Q ← Q + α(r + γ max Q\' − Q)</span> güncellemesiyle deneyimden '
        'öğrenir; parantezin içi zamansal fark hatasıdır.',
        'Keşif ile sömürü dengelenmelidir: ε-açgözlü seçim bazen rastgele eylem deneyerek yanlış tahminlerde '
        'takılmayı önler.',
    ],
    sorular=[
        ('Ödüller <span class="m">2, 0, 4</span> ve <span class="m">γ = 0,5</span> ise getiri kaçtır?',
         '<span class="m">G = 2 + 0,5·0 + 0,5<sup>2</sup>·4 = 2 + 0 + 1 = 3</span>.'),
        ('Koridor dünyasında <span class="m">γ = 0,8</span>, hedefe girişte +10, diğer adımlarda −1 olsun. '
         '3. durumun değeri 10 ise 2. durumun en iyi değeri kaçtır?',
         'Sağ eylemi: <span class="m">−1 + 0,8·10 = 7</span>. Sol eylemi bundan düşük olacağından en iyi değer 7\'dir.'),
        ('<span class="m">Q(s, a) = 2</span>, ödül <span class="m">r = 1</span>, bir sonraki durumda '
         '<span class="m">max Q = 5</span>, <span class="m">α = 0,1</span>, <span class="m">γ = 0,9</span>. Q-öğrenme '
         'güncellemesinden sonra <span class="m">Q(s, a)</span> kaç olur?',
         'Hedef <span class="m">1 + 0,9·5 = 5,5</span>; TD hatası <span class="m">5,5 − 2 = 3,5</span>; yeni değer '
         '<span class="m">2 + 0,1·3,5 = 2,35</span>.'),
        ('Üçüncü sorudaki durumda etmen bir sonraki durumda keşif yapıp Q değeri 2 olan eylemi seçti. SARSA aynı '
         'geçişte Q\'yu ne yapar? Fark neyi gösterir?',
         'SARSA hedefi seçilen eylemin Q değeriyle kurar: <span class="m">1 + 0,9·2 = 2,8</span>; TD hatası '
         '<span class="m">2,8 − 2 = 0,8</span>; yeni değer <span class="m">2 + 0,1·0,8 = 2,08</span>. Q-öğrenme '
         'max aldığı için 2,35 bulmuştu. Q-öğrenme etmenin kendi keşif adımlarını hesaba katmaz (politika dışı); '
         'SARSA katar (politika içi).'),
        ('<span class="m">ε = 0,2</span> ve dört eylem için ε-açgözlü politikada en iyi eylemin ve diğer her eylemin '
         'seçilme olasılığı nedir? Toplamları 1 eder mi?',
         'Rastgele seçimde her eylem <span class="m">ε/4 = 0,05</span> alır. Açgözlü eylem '
         '<span class="m">0,8 + 0,05 = 0,85</span>, diğer üçü 0,05\'er. Toplam <span class="m">0,85 + 3·0,05 = 1</span>.'),
        ('Bir satranç etmeninin ödülü "alınan her taş için +1" olarak yazılıyor. Bu neden riskli? Daha iyi bir '
         'ödül ne olabilir?',
         'Etmen oyunu kazanmak yerine taş toplamayı en büyük yapabilir; yani ödül sömürülür (reward hacking), '
         'şah mat olmayı göze alıp taş alabilir. Hedefi doğrudan yansıtan ödül daha iyidir: oyun sonunda kazanç +1, '
         'kayıp −1, ara adımlarda 0. Bunun bedeli ödülün seyrek ve gecikmeli olmasıdır; kredi atama zorlaşır.'),
    ],
    ileri=[
        'R. S. Sutton ve A. G. Barto, <em>Reinforcement Learning: An Introduction</em> (2. baskı, 2018): alanın standart '
        'ders kitabı; MKS, dinamik programlama, zamansal fark ve Q-öğrenme bu notun akışıyla örtüşür.',
        'C. Szepesvári, <em>Algorithms for Reinforcement Learning</em> (2010): kısa ve kuram ağırlıklı bir '
        'özet; algoritmaların neden yakınsadığını görmek isteyen için.',
        'D. P. Bertsekas, <em>Reinforcement Learning and Optimal Control</em> (2019): pekiştirmeli öğrenmeye '
        'dinamik programlama ve en iyi denetim cephesinden bakar.',
    ],
)
