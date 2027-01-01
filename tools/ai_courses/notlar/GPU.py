# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 37 ders notu, GPU Programlama ve Paralel Hesaplama: iş parçacığı modeli, bellek hiyerarşisi ve döşeme, Amdahl yasası ve hızlanma, çözümlü örnekler.',
    lead=('İki milyon sayıdan oluşan iki diziyi öğe öğe toplamak gerekiyor. Bir işlemci çekirdeği bunu sırayla yapar; '
          'oysa her toplama diğerlerinden bağımsızdır ve hepsi aynı işlemdir. GPU programlama, bu tür işi binlerce iş '
          'parçacığına paylaştırmayı öğreten derstir. Ama hızlı bir kod yazmak yalnızca işi bölmek değildir: veriyi doğru '
          'bellekte tutmak ve kazancı dürüstçe ölçmek de gerekir. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, elle '
          'hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('İş parçacığı düzeni', 'Bir problem boyutu için blok sayısını hesaplamak ve bir iş parçacığının genel dizin '
                                'numarasını bulmak.'),
        ('Bellek hiyerarşisi', 'Yazmaç, paylaşılan bellek ve global belleği hız ve boyut bakımından ayırt etmek; birleşik '
                               'erişimi örnekle açıklamak.'),
        ('Döşeme', 'Döşemeli matris çarpımında global bellek okuma sayısını elle hesaplamak ve neden azaldığını söylemek.'),
        ('Hızlanma', 'Amdahl yasasıyla beklenen hızlanmayı hesaplamak; veri aktarımının hızlanmayı nasıl düşürdüğünü '
                     'göstermek.'),
        ('Dersin yeri', 'GPU programlamayı derin öğrenme, büyük veri sistemleri, bilgisayar grafiği ve gömülü yapay zekâdan '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Bir CPU az sayıda güçlü çekirdekle her türlü işi hızlı yapmaya çalışır; karmaşık dallanmaları ve büyük önbellekleri '
        'vardır. Bir GPU ise binlerce basit çekirdekle tek bir şeyi iyi yapar: aynı işlemi çok sayıda veri öğesine birden '
        'uygulamak. Bu yüzden ders, "bu işi nasıl daha hızlı yaparım?" sorusunu "bu işin hangi kısmı bağımsız ve benzer '
        'işlemlerden oluşuyor?" sorusuna çevirir.',
        'Dersin ilk becerisi paralellik bulmaktır. Her çıktı öğesi diğerlerinden bağımsız hesaplanabiliyorsa (vektör toplama, '
        'piksel süzgeci) iş kolayca paylaştırılır. Bir öğenin değeri öncekine bağlıysa (birikimli toplam) ya da iş '
        'parçacıkları çok farklı dallara gidiyorsa paylaştırmak zorlaşır; bunun için ayrı desenler öğrenilir.',
        ('h3', 'Hesap mı, bellek mi?'),
        'İkinci beceri, sürenin nereye gittiğini sormaktır. GPU\'nun hesap gücü çok yüksektir ama veriyi bellekten getirmek '
        've CPU ile GPU arasında kopyalamak bu hıza yetişmez. Başarılı GPU programlarının çoğu, hesabı azaltarak değil, '
        'bellek erişimini düzenleyerek hızlanır. <a href="Bolum_05_Derin_Ogrenme.html">Derin Öğrenme</a> dersi bu '
        'donanımı hazır kütüphanelerle kullanır; bu ders ise o kütüphanelerin altında çalışan GPU programlarını yazmayı öğretir.',
    ],
    cekirdek=[
        dict(baslik='İş parçacığı modeli: ızgara, blok, iş parçacığı', govde=[
            'CUDA gibi bir modelde program iki kısımdan oluşur: CPU\'da çalışan ana kod ve GPU\'da çalışan <em>çekirdek</em> '
            '(kernel). Türkçede "çekirdek" iki anlamda kullanılır: donanımdaki işlem birimi (core) ve GPU\'da çalışan program '
            '(kernel). Buradan sonra tek başına "çekirdek" ikincisidir. Çekirdek bir '
            'kez yazılır, ama çok sayıda iş parçacığı onu aynı anda çalıştırır; <em>iş parçacığı</em> (thread), aynı '
            'programı kendi verisi üzerinde yürüten koldur. İş parçacıkları '
            'üç düzeyde düzenlenir: iş parçacıkları <strong>bloklara</strong>, bloklar bir <strong>ızgaraya</strong> '
            'toplanır. Her iş parçacığı kendi blok numarasını ve blok içindeki numarasını bilir; hangi veri öğesiyle '
            'ilgileneceğini bunlardan hesaplar.',
            ('tanim', 'Genel dizin ve blok sayısı', '<p>Tek boyutlu düzende iş parçacığının genel dizini '
             '<span class="m">i = blockIdx · blockDim + threadIdx</span>\'tir. <span class="m">n</span> öğe ve '
             '<span class="m">B</span> iş parçacıklı bloklar için gereken blok sayısı '
             '<span class="m">⌈n / B⌉</span>\'dir (yukarı yuvarlama).</p>'),
            ('ornek', 'İki milyon öğeli vektör toplama', '<p>İki milyon (<span class="m">n = 2 000 000</span>) öğeli '
             '<span class="m">a</span> ve <span class="m">b</span> dizilerinden <span class="m">c[i] = a[i] + b[i]</span> '
             'hesaplanacak. Her öğe için bir iş parçacığı, blok başına <span class="m">B = 256</span> iş parçacığı '
             'kullanılıyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Blok sayısı.</strong> <span class="m">2 000 000 / 256 = 7812,5</span>; yukarı yuvarlanınca '
             '<span class="m">7813</span> blok.</li>'
             '<li><strong>Toplam iş parçacığı.</strong> <span class="m">7813 · 256 = 2 000 128</span>. Yani '
             '<span class="m">128</span> fazladan iş parçacığı vardır; çekirdek <span class="m">if (i &lt; n)</span> '
             'denetimiyle bunları işsiz bırakır.</li>'
             '<li><strong>Bir iş parçacığının dizini.</strong> 3. blokta (<span class="m">blockIdx = 3</span>) '
             '<span class="m">threadIdx = 5</span> olan iş parçacığı <span class="m">i = 3 · 256 + 5 = 773</span> '
             'numaralı öğeyi toplar.</li>'
             '<li><strong>Warp sayısı.</strong> Bir blok <span class="m">256 / 32 = 8</span> warp\'tır. Son blok '
             '(numaralar 0\'dan başlar, 7812. blok) yalnızca <span class="m">2 000 000 − 7812 · 256 = 128</span> '
             'öğe işler: 4 warp çalışır, 4 warp işsizdir.</li></ol>'
             '<p>Bu 2 milyon toplama birbirinden bağımsızdır; GPU bunları bloklar halinde donanım çekirdeklerine '
             'dağıtır.</p>'),
            ('h3', 'Warp ve dallanma ayrışması'),
            'NVIDIA donanımı iş parçacıklarını 32\'lik gruplar halinde, yani <em>warp</em> olarak yürütür; bir warp\'taki 32 iş '
            'parçacığı aynı komutu aynı anda işler (SIMT: tek komut, çok iş parçacığı). Bir <span class="m">if/else</span> warp içinde farklı yollar '
            'seçtirirse (<em>dallanma ayrışması</em>), donanım önce bir yolu, sonra öbürünü çalıştırır; yolu seçmeyenler '
            'bekler. Dolayısıyla ayrışan bir warp\'ın süresi iki yolun süresinin toplamıdır. Bu yüzden çekirdeklerde '
            'karar vermeyi mümkün olduğunca warp sınırlarına hizalamak gerekir.',
            ('hata', '<p>Her iş parçacığının bağımsız bir CPU çekirdeği gibi davrandığını sanmak. Bir warp\'ın 32 iş '
             'parçacığı aynı komutu birlikte yürütür; yarısı bir yola, yarısı öbürüne giderse iki yol sırayla işlenir '
             've yollar eşit uzunluktaysa kazanç yarıya iner. Bir de iş parçacığı sayısı yukarı yuvarlandığı için '
             '<span class="m">i &lt; n</span> denetimi unutulursa çekirdek dizinin dışına yazar.</p>'),
        ]),
        dict(baslik='Bellek hiyerarşisi, birleşik erişim ve döşeme', govde=[
            'GPU\'da hesap ucuz, bellek erişimi pahalıdır. Veri üç ana yerde durur: her iş parçacığına özel '
            '<strong>yazmaçlar</strong> (en hızlı, çok küçük); aynı bloktaki iş parçacıklarının paylaştığı '
            '<strong>paylaşılan bellek</strong> (hızlı, blok başına birkaç on kilobayt); ve bütün ızgaranın gördüğü '
            '<strong>global bellek</strong> (gigabaytlarca yer, ama çok daha yavaş). İyi bir çekirdek, global belleğe mümkün '
            'olduğunca az gidip verileri paylaşılan bellekte yeniden kullanır.',
            ('h3', 'Birleşik erişim'),
            'Bir warp\'ın 32 iş parçacığı global belleğe aynı anda gider. Komşu iş parçacıkları komşu adreslere erişirse '
            'donanım bu 32 isteği birkaç büyük okumada birleştirir. Basitleştirilmiş bir modelde (4 baytlık '
            '<span class="m">float</span>, 128 baytlık okuma birimi) durum şöyledir:',
            ('tablo', ['Erişim biçimi', 'Kapladığı aralık', 'Gereken okuma'],
             [['32 iş parçacığı ardışık 32 öğeyi okur', '32 · 4 = 128 bayt', '1'],
              ['Adım 2: her iki öğeden biri okunur', '256 bayt', '2'],
              ['Satırları art arda saklanan (satır sıralı) 1024 sütunlu matriste bir sütun okunur (öğeler 4096 bayt arayla)', '32 ayrı konum', '32']]),
            'Aynı 32 öğeyi okumak için 32 kat fazla bellek trafiği gerekebilir; bu yüzden matrisleri satır sıralı tutup '
            'komşu iş parçacıklarına komşu öğeleri vermek çoğu zaman en ucuz iyileştirmedir.',
            ('h3', 'Döşemeli matris çarpımı'),
            'Matris çarpımı <span class="m">C = A · B</span> için saf yöntemde her iş parçacığı bir '
            '<span class="m">C[i][j]</span> hesaplar ve A\'nın bir satırını, B\'nin bir sütununu global bellekten okur. '
            'Aynı <span class="m">A</span> ve <span class="m">B</span> öğelerini komşu iş parçacıkları da okur; veri defalarca '
            'boşuna getirilir. <em>Döşemede</em> matrisler <span class="m">T × T</span> boyutlu döşemelere, iş '
            'parçacıkları da <span class="m">T × T</span>\'lik bloklara bölünür; blok her '
            'adımda A ve B\'nin birer döşemesini paylaşılan belleğe bir kez getirir, bütün iş parçacıkları onu '
            'yeniden kullanır.',
            ('ornek', '4 × 4 matris, 2 × 2 döşeme', '<p><span class="m">A = [[1,2,3,4],[5,6,7,8],[1,0,1,0],[0,1,0,1]]</span>, '
             '<span class="m">B = [[1,0,2,1],[0,1,1,2],[3,1,0,0],[1,2,1,0]]</span> ve <span class="m">T = 2</span>. '
             'Her iş parçacığı bir <span class="m">C</span> öğesi hesaplar; 16 iş parçacığı vardır.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Saf yöntem.</strong> Bir <span class="m">C</span> öğesi A\'dan 4, B\'den 4 öğe okur: '
             '<span class="m">8</span> global okuma. Toplam <span class="m">16 · 8 = 128</span>.</li>'
             '<li><strong>Döşemeli.</strong> <span class="m">4 / 2 = 2</span> adım vardır. '
             'Her adımda iş parçacığı A\'dan 1, B\'den 1 öğeyi paylaşılan belleğe getirir: adım başına 2 okuma, '
             'iş parçacığı başına <span class="m">2 · 2 = 4</span>. Genel toplam <span class="m">16 · 4 = 64</span>: okumalar '
             'yarıya, yani <span class="m">T</span> kat azaldı.</li>'
             '<li><strong>Sonuç.</strong> <span class="m">C[0][0]</span> için ilk döşeme çifti '
             '<span class="m">[1, 2]</span> ile <span class="m">[1, 0]</span> verir: '
             '<span class="m">1·1 + 2·0 = 1</span>. İkinci çift <span class="m">[3, 4]</span> ile '
             '<span class="m">[3, 1]</span>: <span class="m">3·3 + 4·1 = 13</span>. Toplam '
             '<span class="m">C[0][0] = 1 + 13 = 14</span>.</li></ol>'
             '<p>Gerçek boyutlarda kazanç büyüktür: <span class="m">1024 × 1024</span> matriste saf yöntem iş parçacığı '
             'başına <span class="m">2 · 1024 = 2048</span> okuma yapar; <span class="m">T = 16</span> döşemeyle bu '
             '<span class="m">2048 / 16 = 128</span> olur.</p>'),
            ('hata', '<p>Paylaşılan belleğe veri yazdıktan sonra bariyer koymamak. Her iş parçacığı döşemenin yalnız bir '
             'parçasını yazar ama hepsinin yazdığını okur; yazma bitmeden okunursa eski veri okunur. '
             'Döşeme yüklemesinden sonra ve bir sonraki döşeme yüklenmeden önce blokta bir bariyer '
             '(<span class="m">__syncthreads</span>, blokta herkesin aynı noktaya gelmesini bekleten komut) gerekir.</p>'),
            'Birden çok iş parçacığı aynı adrese yazıyorsa sonuç hangisinin önce davrandığına bağlı kalabilir; buna '
            '<em>yarış durumu</em> denir. <em>Atomik işlem</em>, okuma, değiştirme ve yazmayı araya başka iş parçacığı '
            'girmeden tek adımda yapar ve yarışı önler, ama iş parçacıklarını sıraya soktuğu için yavaştır.',
        ]),
        dict(baslik='Hızlanma ve Amdahl yasası', govde=[
            'GPU programlamada başarı hızlanmayla ölçülür: <span class="m">S = T<sub>sıralı</sub> / T<sub>paralel</sub></span>. '
            'Ancak programın tamamı paralelleştirilemiyorsa hızlanma sınırlıdır. Sürenin paralelleştirilebilen oranı '
            '<span class="m">p</span> ise ve bu kısım <span class="m">N</span> kat hızlı çalıştırılırsa:',
            ('tanim', 'Amdahl yasası', '<p><span class="m">S(N) = 1 / ((1 − p) + p / N)</span>. '
             '<span class="m">N → ∞</span> iken <span class="m">S → 1 / (1 − p)</span>: sıralı kalan '
             '<span class="m">1 − p</span> kısmı hızlanmanın üst sınırını belirler.</p>'),
            ('ornek', '%90 paralel bir program', '<p>Bir programın süresinin %90\'ı paralelleştirilebiliyor '
             '(<span class="m">p = 0,9</span>).</p>'
             '<ol class="nt-steps">'
             '<li><strong>10 kat.</strong> <span class="m">S = 1 / (0,1 + 0,9/10) = 1 / 0,19 ≈ 5,26</span>.</li>'
             '<li><strong>100 kat.</strong> <span class="m">S = 1 / (0,1 + 0,009) ≈ 9,17</span>.</li>'
             '<li><strong>Sınırsız.</strong> <span class="m">S → 1 / 0,1 = 10</span>.</li></ol>'
             '<p>Paralel kısmı 10 kat yerine 100 kat hızlandırmak, toplam hızlanmayı 5,26\'dan yalnızca 9,17\'ye '
             'taşıdı. Paralel kısım ne kadar hızlanırsa hızlansın toplam hızlanma 10\'u aşamaz.</p>'),
            ('h3', 'Veri aktarımı sürenin içindedir'),
            'Amdahl yasasındaki sıralı kısım yalnızca CPU kodu değildir. Veriyi CPU belleğinden GPU belleğine kopyalamak '
            've sonucu geri getirmek de sürenin parçasıdır. Çekirdek ne kadar hızlı olursa olsun, kopyalama süresi '
            'değişmez. Bir ölçümde yalnız çekirdek süresine bakmak hızlanmayı olduğundan çok büyük gösterir.',
            ('ornek', 'Kopyalama dahil hızlanma (değerler temsilidir)', '<p>Sıralı CPU sürümü <span class="m">100 ms</span> '
             'sürüyor. GPU sürümünde veriyi getirmek <span class="m">12 ms</span>, çekirdek '
             '<span class="m">4 ms</span>, sonucu geri almak <span class="m">9 ms</span> sürüyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Yalnız çekirdek.</strong> <span class="m">100 / 4 = 25</span> kat.</li>'
             '<li><strong>Tüm süre.</strong> <span class="m">12 + 4 + 9 = 25 ms</span>; '
             '<span class="m">100 / 25 = 4</span> kat.</li></ol>'
             '<p>Aynı programın hızlanması 25 mi, 4 mü? Doğru olan ikincisidir: kullanıcı kopyalamayı da bekler. '
             'Bu yüzden veriyi GPU\'da tutup birden çok işlemde yeniden kullanmak ve kopyalamayı hesapla örtüştürmek '
             '(akışlar) önemli bir iyileştirmedir.</p>'),
            ('hata', '<p>Hızlanmayı zayıf bir CPU sürümüyle karşılaştırarak raporlamak. Tek çekirdekli, derleyici '
             'iyileştirmesi kapalı bir CPU kodu GPU\'yu çok iyi gösterir. Dürüst ölçüm, aynı girdide iyi yazılmış bir '
             'CPU sürümüyle (gerekirse OpenMP ile paralel) yapılır ve kopyalama süresini içerir.</p>'),
        ]),
    ],
    ozet=[
        'GPU, aynı işlemi çok sayıda veri öğesine birden uygulayan veri paralel hesaplamayı hızlandırır; ders bunu CUDA '
        'gibi bir modelle öğretir.',
        'İş parçacıkları bloklara, bloklar ızgaraya toplanır; genel dizin <span class="m">blockIdx · blockDim + threadIdx</span>\'tir '
        've blok sayısı <span class="m">⌈n / B⌉</span>\'dir. Donanım 32\'lik warp\'larla çalışır; dallanma ayrışması zaman kaybettirir.',
        'Bellek hesaptan pahalıdır: yazmaç, paylaşılan bellek, global bellek. Birleşik erişim ve döşeme global bellek '
        'trafiğini azaltır.',
        'Hızlanma <span class="m">S = 1 / ((1 − p) + p/N)</span> ile sınırlıdır; sıralı kalan kısım üst sınırı belirler.',
        'Dürüst ölçüm, veri aktarımını sayar ve iyi bir CPU sürümüyle karşılaştırır; eşzamanlaması eksik paralel kod '
        'sessiz hatalar üretir.',
    ],
    sorular=[
        ('<span class="m">n = 1000</span> öğeli bir vektör, blok başına 128 iş parçacığıyla işleniyor. Kaç blok '
         'gerekir, kaç iş parçacığı boşta kalır? <span class="m">blockIdx = 5</span>, <span class="m">threadIdx = 17</span> olan iş parçacığının '
         'genel dizini nedir?',
         '<span class="m">⌈1000/128⌉ = ⌈7,8125⌉ = 8</span> blok; <span class="m">8 · 128 = 1024</span> iş parçacığı, '
         'yani <span class="m">24</span> tanesi boşta. Dizin <span class="m">5 · 128 + 17 = 657</span>.'),
        ('Bir programın %80\'i paralelleştirilebiliyor. Paralel kısım 16 kat hızlandığında toplam hızlanma ne olur? '
         'Sınırsız hızlanmada en çok ne olabilir?',
         '<span class="m">S = 1 / (0,2 + 0,8/16) = 1 / 0,25 = 4</span>. Üst sınır '
         '<span class="m">1 / 0,2 = 5</span>; 4 zaten bu sınırın %80\'idir.'),
        ('Sekiz öğeli <span class="m">[3, 1, 7, 0, 4, 1, 6, 3]</span> dizisinin toplamını ikili ağaç indirgemesiyle '
         'hesaplayın: her adımda öğe <span class="m">i</span>, öğe <span class="m">i + s</span> ile toplanır '
         '(<span class="m">s = 4, 2, 1</span>). Kaç adım sürer?',
         'Adım <span class="m">s = 4</span>: <span class="m">[7, 2, 13, 3]</span>. Adım <span class="m">s = 2</span>: '
         '<span class="m">[20, 5]</span>. Adım <span class="m">s = 1</span>: <span class="m">25</span>. '
         'Toplam 25 (3+1+7+0+4+1+6+3 = 25); <span class="m">log<sub>2</sub> 8 = 3</span> adım. Sıralı toplama 7 adım '
         'gerektirirdi.'),
        ('Sıralı sürüm <span class="m">120 ms</span>. GPU sürümünde veri getirme 12 ms, çekirdek 8 ms, sonucu geri alma '
         '10 ms. Yalnız çekirdeğe ve tüm süreye göre hızlanma nedir?',
         'Yalnız çekirdek: <span class="m">120/8 = 15</span>. Tüm süre <span class="m">12 + 8 + 10 = 30 ms</span>: '
         '<span class="m">120/30 = 4</span>. Doğru rapor 4 kattır.'),
        ('Bir warp\'ta <span class="m">threadIdx</span> çift olanlar 10 çevrimlik, tek olanlar 6 çevrimlik bir dala '
         'gidiyor. Ayrışan warp ne kadar sürer? Karar bütün warp\'ı aynı dala götürseydi (warp\'ın numarasına bağlı '
         'olsaydı) süre ne olurdu?',
         'Ayrışan warp iki yolu sırayla çalıştırır: <span class="m">10 + 6 = 16</span> çevrim. Karar warp sınırına '
         'hizalansa her warp yalnız bir dala gider: <span class="m">10</span> ya da <span class="m">6</span> çevrim.'),
        ('Binlerce iş parçacığı aynı <span class="m">sayac</span> değişkenine <span class="m">sayac = sayac + 1</span> '
         'yazıyor. Sonuç neden beklenenden küçük çıkar, nasıl düzeltilir?',
         'Her iş parçacığı değeri okur, 1 ekler, geri yazar; iki iş parçacığı aynı eski değeri okursa biri diğerinin '
         'güncellemesini ezer (yarış durumu). Örneğin <span class="m">0</span> okuyan iki iş parçacığı da '
         '<span class="m">1</span> yazar; sonuç 2 yerine 1 olur. Düzeltme, atomik işlem kullanmak '
         '(<span class="m">atomicAdd</span>) ya da önce blok içinde indirgeyip blok başına yalnız bir atomik ekleme yapmaktır.'),
    ],
    ileri=[
        'D. B. Kirk, W. W. Hwu ve I. El Hajj, <em>Programming Massively Parallel Processors</em> (4. baskı, 2022): iş '
        'parçacığı modelini, birleşik erişimi, döşemeli matris çarpımını ve indirgeme gibi desenleri adım adım anlatır.',
        'J. Sanders ve E. Kandrot, <em>CUDA by Example</em> (2010): küçük, çalışan CUDA C programlarıyla başlangıç '
        'düzeyinde bir giriş sunar.',
        'J. L. Hennessy ve D. A. Patterson, <em>Computer Architecture: A Quantitative Approach</em> (6. baskı, 2017): '
        'Amdahl yasasını ve GPU gibi veri paralel mimarileri ders kitabı düzeyinde ele alır.',
    ],
)
