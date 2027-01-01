# -*- coding: utf-8 -*-
"""Ders haritalari; course_map.py bu tanimlardan files/<ders>/Ders_Haritasi.html uretir.

rows   : satir satir bolum numaralari (ustten alta). Bir satirda en cok 5 dugum.
cols   : istege bagli, {satir: [sutun, ...]} ile dugumleri belirli sutunlara koyar.
edges  : (dayanilan, dayanan[, 'ana']) ; ok yalnizca ayni satirdaki komsular ya da
         ardisik satirlar arasinda. 'ana' kalin vurgulu ok.
hot    : vurgulanan dugumler (dersin birlestigi yer).
table  : (bolum, [dayandigi bolumler], bag aciklamasi) ; her bolum bir kez.
"""

MAPS = {}
L_ = '<a href="#sekil-harita">Şekil 1</a>'
T_ = '<a href="#tablo-baglar">Tablo 1</a>'

MAPS['ds'] = dict(
    figtext=L_+"'de yalnızca en yakın bağlar çizilmiştir; bir bölümün dayandığı bütün bölümler "+T_+"'dedir.",
    title='Veri Yapıları', folder='data_structures', page='data-structures.md',
    file='Ders_Haritasi.html',
    rows=[[1, 2], [3, 4], [5, 9], [6, 7, 8, 10, 11], [12, 13, 14]],
    cols={0: [1.5, 2.5], 1: [1.5, 2.5], 2: [1.5, 3], 4: [0.5, 1.5, 3]},
    edges=[(1, 2), (2, 3), (3, 4), (3, 5), (4, 9), (5, 6), (5, 7), (5, 8), (9, 10), (9, 11),
           (6, 12), (12, 13), (8, 14)],
    table=[
        (1, [], 'Verinin bellekte temsili, ilkel ve referans tipler, soyut veri tipi; bütün yapılar bu dille anlatılır.'),
        (2, [1], 'Bir yapıyı seçmek için işlemlerin maliyetini ölçmek gerekir: Büyük O, Omega ve Teta.'),
        (3, [2], 'İlk yapı: ardışık bellek ve indisle O(1) erişim; ekleme ve silmenin bedeli analizle görülür.'),
        (4, [2, 3], 'Problemi daha küçük örneklerine indirmek; çağrı yığını ve yineleme bağıntısıyla analiz.'),
        (5, [3], 'Dizinin sabit boyu ve kaydırma maliyeti düğümlerle aşılır: başa ekleme O(1), rastgele erişim yok.'),
        (6, [3, 5], 'Dizi ve bağlı liste aynı Liste ADT\'sinin iki gerçeklemesidir; Java koleksiyonları ve Iterator.'),
        (7, [3, 5], 'Yalnızca üstten erişilen liste: push ve pop dizi ya da bağlı listeyle O(1).'),
        (8, [3, 5, 7], 'İki uçlu erişim: dairesel dizi ya da bağlı liste; iki yığınla kuyruk.'),
        (9, [4, 5], 'Düğümler artık birden çok çocuğa bağlanır; gezinmeler özyinelemeyle yazılır.'),
        (10, [9], 'Ağaca sıralama koşulu eklenir: arama, ekleme ve silme O(h); denge yüksekliği O(log n) tutar.'),
        (11, [8, 9], 'Kuyruk ADT\'sinin öncelikli biçimi; tam ikili ağacın dizide saklanmasıyla heap.'),
        (12, [3, 6], 'Eşleme ADT\'si; hash tablosu dizi kovaları ve zincirleme listeleriyle ortalama O(1).'),
        (13, [10, 12], 'Küme, değeri olmayan eşlemedir: hash ve ağaç tabanlı gerçeklemeler; ayrık kümeler ağaçla.'),
        (14, [8, 9, 11, 13], 'Ağacın genellemesi: BFS kuyruk, Dijkstra ve Prim öncelikli kuyruk, Kruskal ayrık küme kullanır.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Diziden başlayan yol bağlı yapılara, ağaçlara ve çizgelere ayrılır.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>analiz → dizi → bağlı yapı → ağaç → çizge</strong>. İlk dört bölüm bütün dersin aracıdır: her yapı bir soyut veri tipi olarak tanımlanır ve işlemleri Büyük O ile ölçülür. Dizi ile bağlı liste, sonraki bütün yapıların iki temel gerçekleme biçimidir; yığın, kuyruk ve liste ADT\'si bu ikisinin üzerine kurulur. Özyineleme ağaçlara götürür; arama ağaçları ile hash tabloları eşleme ve kümelerin iki gerçeklemesidir. Çizgeler son bölümde öncekilerin hepsini kullanır: gezinme kuyruğu ve yığını, öncelikli kuyruk ve ayrık kümeler.',
)

MAPS['os'] = dict(
    title='İşletim Sistemleri', folder='os', page='operating-systems.md',
    rows=[[1, 2], [3], [4, 5, 8], [6, 12, 9, 10], [7, 13, 11], [14, 15]],
    cols={0: [1, 2], 1: [1.5], 2: [0.5, 1.5, 2.5], 4: [0, 1.5, 3], 5: [1, 2]},
    edges=[(1, 2), (2, 3), (3, 4), (3, 5), (3, 8), (4, 6), (5, 12), (8, 9), (9, 10),
           (6, 7), (10, 13), (10, 11), (7, 14), (13, 14), (14, 15, 'ana'), (11, 15, 'ana')],
    hot=[15],
    table=[
        (1, [], 'İşletim sisteminin iki rolü: genişletilmiş makine ve kaynak yöneticisi; çekirdek ve kullanıcı modu.'),
        (2, [1], 'Hizmetler sistem çağrılarıyla sunulur: süreç, adres alanı, dosya ve boru kavramları.'),
        (3, [2], 'Çalışan program: fork, exec ve wait; süreç durumları ve süreç kontrol bloğu.'),
        (4, [3], 'Aynı adres alanında birden çok yürütme akışı; kullanıcı ve çekirdek düzeyi iş parçacıkları.'),
        (5, [3], 'Hazır kuyruğundaki süreçlerden hangisi işlemciyi alır: FCFS, SJF, döner sıralı çizelgeleme ve geri beslemeli kuyruklar.'),
        (6, [4], 'Paylaşılan veriye eş zamanlı erişim yarış durumu doğurur: kritik bölge, mutex ve semafor.'),
        (7, [6], 'Kilitleri yanlış sırada almak kilitlenmeye götürür: dört koşul, bankacı algoritması.'),
        (8, [2, 3], 'Her sürecin adres alanı: mantıksal ve fiziksel adres, bitişik tahsis, sayfalama.'),
        (9, [8], 'Sayfalamanın talebe bağlı biçimi; sayfa hatası ve sayfa yer değiştirme algoritmaları.'),
        (10, [2, 9], 'Dosya kavramının diskteki karşılığı; bellek eşlemeli dosyalar ve sayfa önbelleği sanal belleği kullanır.'),
        (11, [3, 10], 'Dosya sisteminin altındaki katman: aygıt sürücüleri, kesmeler ve DMA; bloke olan süreç bekleme kuyruğuna geçer.'),
        (12, [5, 6], 'Birden çok işlemcide çizelgeleme ve senkronizasyon: önbellek tutarlılığı, spinlock\'ların ölçeklenmesi.'),
        (13, [2, 10], 'Çekirdek ve kullanıcı modundan dosya izinlerine kadar koruma; erişim denetim listeleri ve yetenekler.'),
        (14, [7, 12, 13], 'Önceki bölümlerdeki seçimlerin ortak ilkeleri: mekanizma ile politikanın ayrılması, ödünleşimler.'),
        (15, [11, 12, 14], 'Bütün kavramlar gerçek bir sistemde: task_struct, EEVDF çizelgeleyicisi, sanal adres alanı, VFS.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Bütün yollar Süreçler\'den geçer ve Linux\'ta birleşir.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>süreç → paylaşım → bellek → depolama → gerçek sistem</strong>. Süreç kavramı dersin merkezidir; ondan üç dal çıkar. İşlemci dalı çizelgelemeyle, eş zamanlılık dalı iş parçacıkları, senkronizasyon ve kilitlenmeyle, bellek dalı sayfalama ve sanal bellekle ilerler. Sanal bellek dosya sistemine, dosya sistemi de G/Ç katmanına bağlanır. Çok işlemcili sistemler çizelgeleme ile senkronizasyonu birlikte yeniden sorar. Tasarım bölümü bu seçimlerin ortak ilkelerini toplar, Linux bölümü de hepsini çalışan bir çekirdekte gösterir.',
)

MAPS['dsa_c'] = dict(
    figtext=L_+' konular arasındaki bağları gösterir. Haritada yalnızca en yakın bağlar çizilmiştir; bir bölümün dayandığı bütün bölümler '+T_+"'dedir.",
    title='C ile Veri Yapıları ve Algoritmalar', folder='dsa_c', page='data-structures-and-algorithms-with-c.md',
    rows=[[19, 1, 2, 3], [20, 4, 6, 10], [5, 14, 7, 11, 16], [9, 8, 15, 13, 12], [17, 18]],
    cols={0: [0, 1, 2, 3], 1: [0, 1, 2, 3], 4: [1.5, 2.5]},
    edges=[(1, 19), (1, 2), (2, 3), (19, 20), (2, 4), (3, 6), (3, 10), (4, 5), (4, 14), (6, 7),
           (10, 11), (10, 16), (5, 9), (7, 8), (7, 13), (11, 12), (7, 15), (13, 15), (15, 17), (15, 18)],
    table=[
        (1, [], 'Sistem yaşam döngüsü, soyut veri tipinin C başlık dosyasıyla ifadesi ve asimptotik analiz.'),
        (2, [1], 'Dizi ADT\'si ve dizi ile işaretçi ilişkisi; malloc ile dinamik diziler, yapılar.'),
        (3, [1, 2], 'Özyinelemeyi yığın çerçeveleriyle izlemek; sıralı dizide ikili arama, Hanoi ve permütasyon.'),
        (4, [2], 'Dizinin yetersiz kaldığı yerde malloc ve free ile kurulan düğümler.'),
        (5, [2, 4], 'Aynı ADT\'nin iki gösterimi: katsayı ve terim dizileri, bağlı liste; seyrek matrisler.'),
        (6, [2, 3, 4], 'LIFO yapısı: dizi ve struct ile push ve pop; çağrı yığını özyinelemenin yığınıdır.'),
        (7, [6], 'FIFO yapısı: doğrusal kuyruğun kayma sorunu dairesel kuyrukla çözülür.'),
        (8, [6, 7], 'Labirentte geri izleme, infix ifadeyi postfix\'e çevirme ve değerlendirme.'),
        (9, [4, 5], 'Liste ADT\'sinin sözleşmesi; çok değişkenli polinomlar genelleştirilmiş listeye götürür.'),
        (10, [3, 4], 'İkili ağaç, dizi ve bağlı gösterim; gezinmeler özyinelemeyle yazılır.'),
        (11, [3, 10], 'Ağaca sıralama koşulu: ekleme ve arama ikili aramanın ağaçtaki karşılığıdır.'),
        (12, [10, 11], 'Boş kalan n+1 işaretçi kılavuza dönüşür: yığınsız kök ortada gezinme.'),
        (13, [7, 10], 'Kuyruğun öncelikli biçimi; tam ikili ağacın dizide saklanmasıyla heap.'),
        (14, [2, 4], 'Doğrudan adreslemeden hash\'e; açık adresleme dizi, zincirleme bağlı liste kullanır.'),
        (15, [4, 7, 13], 'Komşuluk listesi bağlı listedir; BFS kuyrukla, DFS yığınla gezinir.'),
        (16, [10], 'Ayrık kümeler ata dizisiyle ağaç olarak saklanır; ağırlıklı birleşim ve yol kısaltma.'),
        (17, [13, 15, 16], 'Açgözlü kapsayan ağaç: Kruskal union-find, Prim heap kullanır.'),
        (18, [13, 15], 'Dijkstra, Bellman-Ford ve Floyd-Warshall; AoV ve AoE ağlarında topolojik sıra ve kritik yol.'),
        (19, [1, 2], 'İlk örnek olan seçimli sıralama genellenir: eklemeli ve kabarcık sıralaması, kararlılık.'),
        (20, [3, 13, 19], 'Böl ve fethet ile hızlı ve birleştirme sıralaması; heap sort ve basamak sıralaması.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Dizi ve özyinelemeden çıkan yollar doğrusal yapılara, ağaçlara, çizgelere ve sıralamaya ayrılır.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>dizi ve işaretçi → bağlı yapı → ağaç → çizge</strong>. Her konu soyut veri tipinden çalışan bir C gerçeklemesine kadar götürülür; bunun iki aracı dizi ile malloc ve free üzerine kurulan bağlı listedir. Yığın ve kuyruk her iki gerçeklemeyle yazılır ve uygulamalarda birleşir. Özyineleme ağaçlara götürür; heap ve ayrık kümeler ağacın dizideki biçimleridir. Çizgeler bu yapıların hepsini birlikte kullanır: kapsayan ağaç için heap ve union-find, en kısa yol için öncelikli kuyruk. Sıralama ise ilk bölümdeki seçimli sıralamadan başlar ve son bölümde böl ve fethet ile heap\'e dayanır.',
)

MAPS['algorithms'] = dict(
    title='Algoritmalar', folder='algorithms', page='algorithms.md',
    rows=[[1, 2], [3, 4], [5, 9], [6, 7, 8, 10, 11]],
    cols={0: [1.5, 2.5], 1: [1.5, 2.5], 2: [1, 3.5], 3: [0, 1, 2, 3, 4]},
    ncols=5,
    edges=[(1, 2), (2, 3), (3, 4), (4, 5), (4, 9), (5, 6), (5, 7), (5, 8), (6, 7), (9, 10), (9, 11), (10, 11)],
    table=[
        (1, [], 'Algoritma kavramı, girdi boyutu ve çalışma süresinin girdiyle büyümesi; satır satır işlem sayma.'),
        (2, [1], 'Asimptotik gösterimler, döngü analizi, yineleme bağıntıları ve Ana Teorem: sonraki bütün bölümlerin ölçüsü.'),
        (3, [2], 'İlk büyük problem sınıfı; O(n²) yöntemlerden O(n log n) yöntemlere geçiş analizle ölçülür.'),
        (4, [2, 3], 'Sıralı dizide ikili arama; hash ile ortalama O(1) arama.'),
        (5, [2, 4], 'Arama çizgeye taşınır: DFS ve BFS, güçlü bağlantılı bileşenler, topolojik sıralama.'),
        (6, [5], 'Gezinmeye ağırlık eklenir: gevşetme, Dijkstra, Bellman-Ford, Floyd-Warshall ve A*.'),
        (7, [5, 6], 'Bütün düğümleri en ucuza bağlayan ağaç; Prim, Dijkstra ile aynı öncelikli kuyruk düzenini kullanır.'),
        (8, [5], 'Artış yolları gezinmeyle bulunur (Edmonds-Karp\'ta BFS); maksimum akış–minimum kesim teoremi.'),
        (9, [2, 4], 'Metinde örüntü arama: KMP, Boyer-Moore, Rabin-Karp; RLE ve LZW ile sıkıştırma.'),
        (10, [3, 9], 'Dizgi sıralama (basamak sıralaması), düzenli ifadeler ve otomatlar, düzenleme uzaklığı, sonek dizisi.'),
        (11, [9, 10], 'Dizgileri ortak önekleriyle saklayan ağaç; otomatik tamamlama, sonek trie\'si ve Aho–Corasick.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Analizden sıralama ve aramaya, oradan solda çizge, sağda dizgi algoritmalarına geçilir.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>analiz → sıralama ve arama → çizgeler ve dizgiler</strong>. İlk iki bölümdeki işlem sayma ve asimptotik analiz sonraki bütün bölümlerin ölçüsüdür. Sıralama ve arama, sonraki bölümlerin hem aracı hem örneğidir: çizgede gezinme aramanın çizgeye taşınmış biçimidir ve en kısa yol, kapsayan ağaç ve akış algoritmaları gezinmenin üzerine kurulur. Dizgi eşleştirme aramanın metne uygulanmasıdır; ileri dizgi algoritmaları ve trie bu temelden çıkar. Tasarım paradigmaları, zor problemler ve diğer hesaplama modelleri <a href="/teaching/advanced-algorithms/">İleri Algoritmalar</a> dersinde bu temelin üzerine kurulur.',
)

MAPS['advanced_algorithms'] = dict(
    title='İleri Algoritmalar', folder='advanced_algorithms', page='advanced-algorithms.md',
    rows=[[3, 1, 2], [7, 9, 6, 4], [8, 5]],
    cols={0: [0.5, 1.5, 2.5], 1: [0, 1, 2, 3], 2: [1, 3]},
    ncols=4,
    edges=[(1, 3), (1, 2), (1, 7), (1, 9), (2, 6), (4, 6), (4, 5), (6, 8)],
    table=[
        (1, [], 'Birleştirme sıralaması ve hızlı sıralamanın ortak şablonu; yineleme bağıntısı ve Ana Teorem (Algoritmalar, Bölüm 2–3).'),
        (2, [1], 'Her adımda en iyi görünen seçim; Prim, Kruskal ve Dijkstra açgözlü çizge algoritmalarıdır (Algoritmalar, Bölüm 6–7).'),
        (3, [1], 'Böl ve fethetin örtüşen alt problemli hâli: bellekleme ve tablolama; dizgilerde LCS ve düzenleme uzaklığı (Algoritmalar, Bölüm 10).'),
        (4, [], 'Durum uzayı ağacında derinlik öncelikli arama (Algoritmalar, Bölüm 5); P, NP ve NP-zor problemlere giriş.'),
        (5, [4], 'Geri izlemeye sınır eklenir: en iyi çözümü içeremeyecek dallar budanır.'),
        (6, [2, 4], 'NP-zor problemlerde kanıtlanmış oranlı çözüm: MST tabanlı 2-yaklaşım, LPT, düğüm kapsama.'),
        (7, [1], 'Rastgele pivotlu hızlı sıralama ve QuickSelect; Las Vegas ve Monte Carlo türleri.'),
        (8, [2, 6], 'Geleceği bilmeden karar: rekabet oranı yaklaşım oranının çevrim içi karşılığıdır; sayfalama.'),
        (9, [1], 'Bağımsız alt problemler paralel çözülür: önek toplamı, paralel birleştirme sıralaması, iş ve derinlik.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Üst satırda tasarım paradigmaları, sağda zor problemler, solda diğer hesaplama modelleri yer alır.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>tasarım paradigmaları → zor problemler → diğer modeller</strong>. Ders, <a href="/teaching/algorithms/">Algoritmalar</a> dersindeki analiz, sıralama, arama, çizge ve dizgi algoritmalarının üzerine kurulur. Böl ve fethet sıralamadan doğar ve dinamik programlamaya, rastgele ve paralel algoritmalara açılır. Açgözlü yöntem çizge algoritmalarından tanıdıktır. Geri izleme ile dal sınır en iyi çözümü üstel zamanda arar; yaklaşım algoritmaları bunun yerine kanıtlanmış bir oranla yetinir. Çevrim içi algoritmalar aynı oran fikrini bilinmeyen geleceğe uygular.',
)

MAPS['computer'] = dict(
    title='Bilgisayar ve Programlamaya Giriş', folder='computer', page='computer-and-programming.md', ncols=4,
    rows=[[1], [2, 4], [3, 5], [6], [7, 8], [9, 10, 11], [12]],
    cols={0: [1.5], 1: [1, 2], 2: [0.5, 2], 3: [2], 4: [1.5, 2.5], 5: [1, 2, 3], 6: [1]},
    edges=[(1, 2), (1, 4), (2, 3), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (8, 10), (10, 11), (9, 12)],
    table=[
        (1, [], 'Verinin bitlerle temsili, donanım ve hesaplamalı düşünme; dersin bütün kavramlarının zemini.'),
        (2, [1], 'Donanımı yöneten yazılım: önyükleme, süreç, bellek ve dosya sistemi.'),
        (3, [2], 'İşletim sistemi üzerinde çalışan uygulamalar: Word, Excel ve PowerPoint.'),
        (4, [1], 'Hesaplamalı düşünme algoritmaya dönüşür: sözde kod, akış diyagramı, arama ve sıralama.'),
        (5, [2, 4], 'Algoritma Java koduna dönüşür: kaynak kod, derleyici, bytecode ve JVM.'),
        (6, [1, 5], 'Verinin programdaki karşılığı: ilkel tipler, taşma, tip dönüşümü ve işleçler.'),
        (7, [6], 'boolean ifadeler programın akışını seçer: if, else if, switch.'),
        (8, [7], 'Koşul doğru kaldıkça tekrar: for, while, do-while; sayaç ve biriktirici.'),
        (9, [8], 'Tekrar eden işi adlandırmak: parametre, dönüş değeri, çağrı yığını.'),
        (10, [8, 9], 'Döngüyle gezilen indisli veri; Algoritmalar bölümündeki arama ve sıralamanın Java kodu.'),
        (11, [9, 10], 'Karakter dizisi: String metotları, değiştirilemezlik ve StringBuilder.'),
        (12, [4, 9], 'Kendini çağıran metot: taban durumu, çağrı yığını, Hanoi ve ikili arama.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Bilgisayarın temellerinden algoritmaya, oradan Java ile programlamaya geçilir.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>bilgisayar → algoritma → program → yapı → yeniden kullanım</strong>. İlk kısım makineyi ve onu yöneten yazılımı tanıtır. Algoritmalar bölümü problem çözme adımlarını dilden bağımsız biçimde yazar; Java bölümleri bu adımları sırayla koda çevirir: önce değişken ve işleç, sonra karar ve döngü, en sonda metot. Diziler ve dizgiler döngü ile metodun birlikte kullanıldığı yerdir; özyineleme ise metot çağrısını problemi küçültmenin aracı yapar.',
)

MAPS['java'] = dict(
    title='Java ile Nesne Yönelimli Programlama', folder='java', page='oop-with-java.md', ncols=4,
    rows=[[1, 2, 3], [4], [5, 6, 9], [10, 7, 8], [11]],
    cols={0: [0.5, 1.5, 2.5], 1: [1.5], 2: [0.5, 1.5, 2.5], 3: [0.5, 1.5, 2.5], 4: [2.5]},
    edges=[(1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (4, 9), (5, 10), (6, 7), (6, 8), (8, 11)],
    table=[
        (1, [], 'Bilginin bellekte temsili, saklanan program ve algoritma; programlamanın zemini.'),
        (2, [1], 'Programlama dilinin söz dizimi ve anlamı; Java\'da derleme, tipler ve değişkenler.'),
        (3, [2], 'Akışı yöneten yapılar, metotlar, diziler ve dizgiler; nesnelerden önceki son araçlar.'),
        (4, [3], 'Veri ve davranış sınıfta birleşir: sarmalama, kalıtım, çok biçimlilik, arayüzler.'),
        (5, [4], 'Hazır sınıflar ve arayüzler: List, Set, Map; jenerikler ve karşılaştırıcılar.'),
        (6, [4], 'Hata da bir nesnedir: istisna hiyerarşisi kalıtımla kurulur; try, catch ve finally.'),
        (7, [4, 6], 'Sınıfların davranışını JUnit ile sınamak; beklenen istisnanın testi; hata ayıklama.'),
        (8, [5, 6], 'Akışlar ve dosyalar; G/Ç hataları kontrol edilen istisnalarla bildirilir.'),
        (9, [4], 'Swing bileşenleri kalıtımla genişletilir; olaylar dinleyici arayüzleriyle yakalanır.'),
        (10, [4, 5], 'Runnable arayüzü ve Thread sınıfı; paylaşılan koleksiyonlarda yarış durumu.'),
        (11, [6, 8], 'Kalıcı verinin ikinci biçimi: dosyadan veri tabanına; JDBC ve SQLException.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Programlama temelleri nesnelere, nesneler sağlam programlara ve uygulamalara götürür.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>temeller → nesne → sağlam program → uygulama</strong>. İlk üç bölüm dili ve yapısal programlamayı kurar. Nesneler ve sınıflar bölümü dersin merkezidir: sonraki her bölüm onun bir aracını kullanır. Koleksiyonlar arayüz ve jenerikleri, istisnalar kalıtım hiyerarşisini, grafik arayüzler kalıtım ile dinleyici arayüzlerini kullanır. Test ve istisnalar programın sağlamlığını, giriş çıkış ve veri tabanı ise verinin kalıcılığını ele alır.',
)

MAPS['microprocessors'] = dict(
    title='Mikroişlemciler', folder='microprocessors', page='microprocessors.md', ncols=4,
    rows=[[1, 2, 3], [4, 6], [5, 7], [10, 8, 11], [9]],
    cols={0: [0.5, 1.5, 2.5], 1: [1, 2.5], 2: [0.5, 2], 3: [0, 1.5, 3], 4: [1.5]},
    edges=[(1, 2), (2, 3), (3, 4), (3, 6), (4, 5), (6, 7), (5, 10), (7, 8), (7, 11), (8, 9)],
    table=[
        (1, [], 'Getir, çöz, yürüt döngüsü; ikili ve onaltılık sayılar, ikiye tümleyen gösterim.'),
        (2, [1], '8086\'nın iç yapısı: BIU ve EU, yazmaçlar, bayraklar ve kesim:bağıl konum adresi.'),
        (3, [2], 'Makine dilinden assembly\'ye: assembler, bağlayıcı ve ilk program.'),
        (4, [2, 3], 'Adresleme modları, etkin ve fiziksel adres; DB, DW, DUP ile değişkenler.'),
        (5, [2, 4], 'INT sırasında FLAGS, CS ve IP yığına yazılır; kesme vektör tablosu bellektedir.'),
        (6, [1, 2, 3], 'Hesabın sonucu bayrakları kurar: CF, ZF, SF, OF; MUL, DIV ve kaydırmalar.'),
        (7, [6], 'Bayrakları okuyan koşullu atlamalar; CMP sonrası karar ve LOOP ile döngü.'),
        (8, [4, 5, 7], 'SS:SP ile yığın; CALL ve RET dönüş adresini yığında saklar; BP ile yığın çerçevesi.'),
        (9, [8], 'Prosedürün metinsel karşılığı: MACRO ile tanım ve açılım, emu8086.inc yordamları.'),
        (10, [2, 5], '40 pinli 8086, yol döngüleri ve 8259A; IN ve OUT ile aygıt kontrolü.'),
        (11, [4, 6, 7], 'Komutların makine kodu: işlem kodu, D ve W bitleri, ModR/M; REP önekli dizgi komutları.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Mimariden assembly diline, komutlara, sistem hizmetlerine ve donanıma geçilir.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>sayı → mimari → assembly → komut → donanım</strong>. İlk üç bölüm işlemciyi ve onu programlamanın dilini kurar. Buradan iki dal çıkar: bellek dalı adresleme ve değişkenlerle başlar, kesmelere ve aygıt kontrolüne varır; komut dalı aritmetik ve bayraklarla başlar, akış kontrolüne ve prosedürlere varır. Yığın iki dalın buluştuğu yerdir: hem CALL ile RET hem INT ile IRET onu kullanır. Komut kodlama bölümü öğrenilen komutların makine kodunda nasıl göründüğünü gösterir.',
)

# C ile Programlama: 56 hafta tek tek sigmaz; dugumler hafta kumeleri (dort duzey x dort kume).
# Satirlar yilan bicimli: ikinci ve dorduncu satir sagdan sola okunur, boylece kume sonu ile
# sonraki kume basi alt alta gelir.
_C_ROWS = [[1, 2, 3, 4], [8, 7, 6, 5], [9, 10, 11, 12], [16, 15, 14, 13]]
_C_EDGES = [(1, 2, 'ana'), (2, 3, 'ana'), (3, 4, 'ana'), (4, 5, 'ana'), (5, 6, 'ana'), (6, 7), (7, 8),
            (8, 9), (6, 10, 'ana'), (9, 10), (10, 11), (11, 12), (12, 13), (12, 14), (11, 15), (15, 16)]
_C_NAMES_TR = {
    1: 'Hafta 1–3: Araç zinciri, derleme ve program yapısı',
    2: 'Hafta 4–7: Veri gösterimi, türler, işleçler, dönüşümler',
    3: 'Hafta 8–11: Girdi ve çıktı, koşullar, döngüler, fonksiyonlar',
    4: 'Hafta 12–14: Diziler, işaretçiler ve dizgiler',
    5: 'Hafta 15–18: İşaretçi aritmetiği, kapsam, bellek düzeni, özyineleme',
    6: 'Hafta 19–20: Dinamik bellek ve bellek hataları',
    7: 'Hafta 21–24: Yapılar, birleşimler, argümanlar, standart kütüphane',
    8: 'Hafta 25–28: Bit işlemleri, dosyalar, hata yönetimi, modüller',
    9: 'Hafta 29–31: Derleme, kütüphaneler, fonksiyon işaretçileri, komut satırı',
    10: 'Hafta 32–34: Bağlı yapılar, ağaçlar, hash tabloları, başarım',
    11: 'Hafta 35–38: Hata ayıklama, tanımsız davranış, taşınabilirlik, niteleyiciler',
    12: 'Hafta 39–42: Süreçler, ağ, eş zamanlılık, usta işi kod',
    13: 'Hafta 43–46: Kod tabanı, ortak geliştirme, paketleme, ABI',
    14: 'Hafta 47–48: Olay güdümlü G/Ç, fuzzing ve güvenlik testi',
    15: 'Hafta 49–52: Gömülü C, yazmaçlar, kesmeler, bağlayıcı betikleri',
    16: 'Hafta 53–56: Kısıtlı kaynaklar, RTOS, gömülü hata ayıklama, uzun ömürlü kod',
}
_C_NAMES_EN = {
    1: 'Weeks 1–3: Toolchain, compilation and program structure',
    2: 'Weeks 4–7: Data representation, types, operators, conversions',
    3: 'Weeks 8–11: Input and output, conditions, loops, functions',
    4: 'Weeks 12–14: Arrays, pointers and strings',
    5: 'Weeks 15–18: Pointer arithmetic, scope, memory layout, recursion',
    6: 'Weeks 19–20: Dynamic memory and memory errors',
    7: 'Weeks 21–24: Structures, unions, arguments, standard library',
    8: 'Weeks 25–28: Bit operations, files, error handling, modules',
    9: 'Weeks 29–31: Builds, libraries, function pointers, command line',
    10: 'Weeks 32–34: Linked structures, trees, hash tables, performance',
    11: 'Weeks 35–38: Debugging, undefined behavior, portability, qualifiers',
    12: 'Weeks 39–42: Processes, networking, concurrency, excellent code',
    13: 'Weeks 43–46: Codebases, collaboration, packaging, ABI',
    14: 'Weeks 47–48: Event-driven I/O, fuzzing and security testing',
    15: 'Weeks 49–52: Embedded C, registers, interrupts, linker scripts',
    16: 'Weeks 53–56: Constrained resources, RTOS, embedded debugging, long-lived code',
}

MAPS['c'] = dict(
    title='C ile Programlama', folder='c', page='programming-with-c.md', ncols=4, names=_C_NAMES_TR,
    file='Ders_Haritasi.html', css='/files/data_structures/notlar/notlar.css', col1='Konu (haftalar)',
    permalink='/teaching/programming-with-c/?lang=tr',
    rows=_C_ROWS, edges=_C_EDGES, hot=[4, 6],
    table=[
        (1, [], 'Bir programın makinede nasıl çalıştığı, derleme aşamaları ve bir C programının iskeleti; dersin geri kalanı bu araç zinciriyle yazılır.'),
        (2, [1], 'Bellekteki bitlerin anlamı: tamsayı ve kayan noktalı gösterim, türler, işleçler ve örtük dönüşümler.'),
        (3, [2], 'Akışı yöneten yapılar ve fonksiyonlar; programlar artık girdi okur, karar verir ve işi parçalara böler.'),
        (4, [2, 3], 'Bellekte yan yana duran öğeler ve onların adresleri; dizgi, sıfırla biten bir karakter dizisidir.'),
        (5, [4], 'İşaretçiyle dizide gezinme, işaretçiyle parametre geçirme, değişkenlerin yaşam süresi ve çağrı yığını.'),
        (6, [5], 'Yaşam süresini programcı belirler: malloc, realloc, free; sızıntı, sarkan işaretçi ve taşma hataları.'),
        (7, [4, 6], 'Verileri bir arada tutan türler ve programın dış dünyayla bağı: argümanlar, güvenli girdi, kütüphane.'),
        (8, [2, 7], 'Bit düzeyinde veri, dosya akışları, hataların bildirilmesi ve programın modüllere bölünmesi.'),
        (9, [8], 'Modüllerin derlenip kütüphaneye dönüşmesi; fonksiyon işaretçileriyle genel kod ve komut satırı arayüzleri.'),
        (10, [6, 9], 'Dinamik bellek ve işaretçiler üstüne kurulan bağlı listeler, ağaçlar ve hash tabloları; bellek düzeni ve hız.'),
        (11, [5, 6, 10], 'Hataları bulmak ve önlemek: test, hata ayıklayıcı, tanımsız davranış, taşınabilir ve niteleyicili kod.'),
        (12, [8, 11], 'İşletim sistemiyle konuşan C: süreçler, sinyaller, soketler, iş parçacıkları; iyi C kodunu okumak.'),
        (13, [9, 12], 'Başkalarının yazdığı kodla çalışmak, kod incelemesi, kütüphane dağıtımı ve diller arası ABI.'),
        (14, [11, 12], 'Ölçeklenebilir sunucular için olay döngüsü ve kodu güvenlik açısından zorlayan fuzzing.'),
        (15, [8, 11], 'İşletim sistemi olmayan donanımda C: çapraz derleme, bellek eşlemeli yazmaçlar, kesmeler ve bellek yerleşimi.'),
        (16, [15], 'Az bellekle program yazmak, gerçek zamanlı işletim sistemleri, donanımda hata ayıklama ve kodun uzun ömrü.'),
    ],
    caption='Oklar, bir konunun hangi konunun üzerine kurulduğunu gösterir. Satırlar dersin dört düzeyidir; ikinci ve dördüncü satır sağdan sola okunur.',
    spine='Haritanın ana omurgası şöyle okunabilir: <strong>araç zinciri → türler → akış → işaretçi → dinamik bellek → veri yapıları</strong>. İlk iki düzey dili ve belleği kurar; işaretçiler ve dinamik bellek (vurgulu kutular) dersin geri kalanının dayandığı iki fikirdir. İleri düzey bu temelin üzerine sistem programlamayı, profesyonel düzey ise gerçek kod tabanlarını ve gömülü sistemleri koyar.',
)

MAPS['c_en'] = dict(
    lang='en', title='Programming with C', folder='c', page='programming-with-c.md', ncols=4, names=_C_NAMES_EN,
    file='Course_Map.html', css='/files/data_structures/notlar/notlar.css',
    permalink='/teaching/programming-with-c/?lang=en',
    rows=_C_ROWS, edges=_C_EDGES, hot=[4, 6],
    table=[
        (1, [], 'How a program runs on the machine, the stages of compilation and the skeleton of a C program; the rest of the course is built with this toolchain.'),
        (2, [1], 'What bits in memory mean: integer and floating-point representation, types, operators and implicit conversions.'),
        (3, [2], 'Control flow and functions; programs now read input, make decisions and split the work into parts.'),
        (4, [2, 3], 'Elements stored side by side in memory and their addresses; a string is a null-terminated array of characters.'),
        (5, [4], 'Walking arrays with pointers, passing pointers as parameters, object lifetime and the call stack.'),
        (6, [5], 'The programmer decides lifetime: malloc, realloc, free; leaks, dangling pointers and overruns.'),
        (7, [4, 6], 'Types that group data, and the program\'s link to the outside world: arguments, safe input, the library.'),
        (8, [2, 7], 'Data at the bit level, file streams, reporting errors and splitting a program into modules.'),
        (9, [8], 'Turning modules into libraries; generic code with function pointers and command-line interfaces.'),
        (10, [6, 9], 'Linked lists, trees and hash tables built on dynamic memory and pointers; memory layout and speed.'),
        (11, [5, 6, 10], 'Finding and preventing bugs: testing, the debugger, undefined behavior, portable and well-qualified code.'),
        (12, [8, 11], 'C that talks to the operating system: processes, signals, sockets, threads; reading excellent C.'),
        (13, [9, 12], 'Working in code written by others, code review, distributing libraries and the ABI across languages.'),
        (14, [11, 12], 'Event loops for scalable servers, and fuzzing that stresses code for security bugs.'),
        (15, [8, 11], 'C on hardware without an operating system: cross-compilation, memory-mapped registers, interrupts and memory layout.'),
        (16, [15], 'Programming with little memory, real-time operating systems, debugging on hardware and keeping code alive for years.'),
    ],
    caption='Each arrow points from a topic to one that builds on it. The rows are the four levels of the course; the second and fourth rows read from right to left.',
    spine='The backbone of the map can be read as <strong>toolchain → types → control flow → pointers → dynamic memory → data structures</strong>. The first two levels build the language and memory; pointers and dynamic memory (the highlighted boxes) are the two ideas the rest of the course rests on. The Advanced level puts systems programming on this base, and the Professional level adds real codebases and embedded systems.',
)
