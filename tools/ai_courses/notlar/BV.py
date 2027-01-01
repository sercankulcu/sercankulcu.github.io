# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 27 ders notu, Büyük Veri Sistemleri: bölümleme ve kopyalama, MapReduce, çoğunluk oyu ile tutarlılık, çözümlü örnekler.',
    lead=('Bir video sitesi her gün milyarlarca izleme olayı kaydediyor; bu kayıtlar tek bir bilgisayarın diskine sığmıyor, '
          'sığsa bile tek bilgisayar onları geceden sabaha okuyup özetleyemiyor. Çözüm, işi ve veriyi yüzlerce ucuz makineye '
          'bölmek, ama makineler bozulacak ve aralarındaki ağ kesilecek. Büyük veri sistemleri bu bozulmaları göze alarak '
          'doğru sonuç veren sistemleri kurmayı öğretir. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, elle '
          'hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Bölümleme ve kopyalama', 'Bir dosyanın kaç bloğa bölüneceğini ve kopyalama sayısıyla ne kadar depolama '
                                   'gerektiğini hesaplamak; anahtarları bölümlere dağıtmak.'),
        ('MapReduce', 'Bir sözcük sayma işini eşle, karıştır ve indirge adımlarıyla elle yürütmek; birleştiricinin '
                      'ağ trafiğini nasıl azalttığını göstermek.'),
        ('Ölçeklenme sınırı', 'Seri kalan bir kesirin hızlanmayı nasıl sınırladığını hesaplamak.'),
        ('Tutarlılık', 'Çoğunluk oyu kuralının (W + R > N) bayat okumayı neden engellediğini açıklamak; CAP '
                       'ödünleşimini örnekle anlatmak.'),
        ('Dersin yeri', 'Büyük veri sistemlerini veri madenciliği, veri bilimi, GPU ve MLOps dersinden ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Tek makinede çalışan bir program için bellek, disk ve işlemci hazır kaynaktır; makine bozulursa program durur ve '
        'bu kabul edilebilir. Yüzlerce makinede ise durum değişir: her makine ortalama üç yılda bir bozulsa '
        'bile bin makineden yaklaşık birinin her gün bozulması beklenir. Bu yüzden büyük veri sistemlerinde hata bir istisna '
        'değil, normal işleyişin parçasıdır ve sistem baştan buna göre tasarlanır.',
        'Dersin sorusunu iki parçaya ayırabiliriz. İlki <em>veri nerede durur?</em> sorusudur: veri bloklara ve '
        'bölümlere ayrılır, her parça birden çok makinede kopyalanır. İkincisi <em>hesap nerede yapılır?</em> '
        'sorusudur: veriyi ağdan çekmek pahalı olduğu için hesap, verinin durduğu makineye götürülür. İki parça arasındaki '
        'bütün kararlar bir ödünleşimdir: daha çok kopya daha güvenli ama daha pahalıdır, daha sıkı tutarlılık daha '
        'yavaştır, daha fazla makine daha çok koordinasyon demektir.',
        ('h3', 'Dikey ve yatay ölçekleme'),
        'Büyüyen yüke iki yoldan karşılık verilebilir. <strong>Dikey ölçekleme</strong> makineyi güçlendirmektir (daha çok '
        'bellek, daha hızlı disk); basittir ama bir tavanı vardır ve fiyat doğrusal artmaz. <strong>Yatay '
        'ölçekleme</strong> makine sayısını artırmaktır; tek makinenin tavanına takılmaz ama veriyi bölme, parçaları bir araya getirme ve '
        'arızayı yönetme işini yazılıma yükler. Ders, ikinci yolun yazılımını inceler.',
    ],
    cekirdek=[
        dict(baslik='Bölümleme ve kopyalama', govde=[
            'Veri bir makineye sığmıyorsa onu parçalara ayırmak zorundayız. Bunun iki ayrı biçimi vardır. Dağıtık dosya '
            'sistemlerinde (Google\'ın GFS\'i ve açık kaynak karşılığı olan Hadoop\'un HDFS\'i) büyük bir dosya sabit boyutlu <em>bloklara</em> bölünür. Veri depolarında ise '
            'kayıtlar bir anahtara göre <em>bölümlere</em> dağıtılır. İki durumda da her parça, makine bozulunca '
            'kaybolmasın diye birden çok makinede <em>kopyalanır</em>.',
            ('tanim', 'Kopyalama çarpanı', 'Her bloğun kaç makinede saklandığını gösteren sayıdır. Çarpan '
             '<span class="m">r</span> ise bir blok, en fazla <span class="m">r − 1</span> makine aynı anda bozulsa '
             'bile okunabilir; ham depolama gereksinimi veri boyutunun <span class="m">r</span> katıdır.'),
            ('ornek', 'Bir dosyayı bloklara bölmek', '<p>1000 MB\'lık bir dosya 128 MB\'lık bloklarla saklanıyor ve '
             'kopyalama çarpanı <span class="m">r = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Blok sayısı.</strong> <span class="m">⌈1000 / 128⌉ = 8</span>: yedi blok tam dolu '
             '(<span class="m">7 × 128 = 896</span> MB), sekizincisi <span class="m">1000 − 896 = 104</span> MB.</li>'
             '<li><strong>Kopya sayısı.</strong> <span class="m">8 × 3 = 24</span> blok kopyası, '
             'kümedeki makinelere dağıtılır.</li>'
             '<li><strong>Ham depolama.</strong> <span class="m">3 × 1000 = 3000</span> MB; yani veri başına üç kat yer '
             'ödenir.</li>'
             '<li><strong>Dayanıklılık.</strong> Aynı bloğun üç kopyası farklı makinelerde (tercihen farklı rafta) '
             'durur; iki makine birden bozulsa bile blok okunur.</li></ol>'
             '<p>Sekizinci bloğun yalnızca 104 MB tutması bir sorun değildir: yarım dolu blok için ayrıca yer ayrılmaz.</p>'),
            'Veri depolarındaki bölümlemede en basit kural, anahtarın özetini (hash) bölüm sayısına bölüp kalanı almaktır: '
            '<span class="m">bölüm = özet(anahtar) mod P</span>. Aşağıdaki örneklerde kolaylık olsun diye anahtarın kendisi '
            'özet sayılır: <span class="m">bölüm = anahtar mod P</span>. Kural kolaydır ve anahtarları genelde dengeli dağıtır; ama '
            'bölüm sayısı değişince sorun çıkar.',
            ('ornek', 'Düğüm eklemek anahtarları oynatır', '<p>Kullanıcı numaraları '
             '<span class="m">17, 22, 35, 40, 51, 64, 78, 90</span>; önce <span class="m">P = 4</span> bölüm var.</p>'
             '<ol class="nt-steps">'
             '<li><strong>4 bölümle.</strong> Kalanlar <span class="m">1, 2, 3, 0, 3, 0, 2, 2</span>. Bölüm 0\'da 2, '
             'bölüm 1\'de 1, bölüm 2\'de 3, bölüm 3\'te 2 kayıt var (dağılım biraz dengesiz).</li>'
             '<li><strong>5. bölümü ekliyoruz.</strong> Yeni kalanlar <span class="m">2, 2, 0, 0, 1, 4, 3, 0</span>.</li>'
             '<li><strong>Karşılaştırma.</strong> Yalnızca 22 ve 40 yerinde kalır; <span class="m">17, 35, 51, 64, 78, '
             '90</span> yani 8 kaydın 6\'sı başka bölüme taşınır.</li></ol>'
             '<p>Tek bir düğüm eklemek kayıtların çoğunu yerinden oynattı. Bu yüzden gerçek sistemler çoğunlukla '
             '<em>tutarlı özetleme</em> (consistent hashing) ya da önceden sabitlenmiş çok sayıda küçük bölüm kullanır; '
             'böylece düğüm eklenince verinin yalnızca küçük bir kesri taşınır.</p>'),
            ('hata', '<p>"Anahtarı bölümlere eşit dağıttık, yük de eşittir" sanmak. Bir anahtar çok popülerse (örneğin '
             'bir ünlü kullanıcının numarası) o anahtarın bütün istekleri tek bölüme düşer ve o makine darboğaz olur; '
             'bu duruma <em>sıcak nokta</em> denir. Dağılımı kayıt sayısına değil, istek sayısına bakarak '
             'değerlendirmek gerekir.</p>'),
        ]),
        dict(baslik='MapReduce ve ölçeklenmenin sınırı', govde=[
            'MapReduce, binlerce makineye yayılmış veriyi işlemek için iki fonksiyonlu basit bir model sunar. Programcı yalnızca '
            '<strong>eşle</strong> (map) ve <strong>indirge</strong> (reduce) fonksiyonlarını yazar; veriyi bölmek, işleri '
            'dağıtmak, bozulan görevi yeniden çalıştırmak MapReduce yazılımının (çerçevenin) işidir. Eşleme her girdi kaydından '
            '<span class="m">(anahtar, değer)</span> çiftleri üretir. Araya giren <strong>karıştırma</strong> (shuffle) '
            'adımı aynı anahtarlı çiftleri aynı indirgeyiciye toplar. İndirgeme her anahtarın değerlerini tek sonuca '
            'indirir.',
            ('ornek', 'Sözcük sayma', '<p>Üç girdi satırı üç eşleyiciye veriliyor: '
             '<span class="m">"to be or not to be"</span>, <span class="m">"to do or not to do"</span>, '
             '<span class="m">"be or do"</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Eşleme.</strong> Her sözcük için <span class="m">(sözcük, 1)</span> üretilir. Satırlar '
             'sırasıyla 6, 6 ve 3 çift verir: toplam <span class="m">15</span> çift.</li>'
             '<li><strong>Birleştirici (isteğe bağlı).</strong> Her eşleyici kendi çıktısını ağa göndermeden önce yerelde '
             'toplar. Birinci eşleyici <span class="m">(to,2) (be,2) (or,1) (not,1)</span> = 4 çift, ikincisi '
             '<span class="m">(to,2) (do,2) (or,1) (not,1)</span> = 4 çift, üçüncüsü '
             '<span class="m">(be,1) (or,1) (do,1)</span> = 3 çift gönderir. Ağa giden çift sayısı '
             '<span class="m">15 → 11</span> olur.</li>'
             '<li><strong>Karıştırma.</strong> Aynı sözcükler aynı indirgeyiciye gider; örneğin indirgeyici 1 '
             '<span class="m">to</span> ve <span class="m">be</span>, indirgeyici 2 '
             '<span class="m">or</span>, <span class="m">not</span> ve <span class="m">do</span> sözcüklerini alır.</li>'
             '<li><strong>İndirgeme.</strong> Değerler toplanır: <span class="m">to = 2 + 2 = 4</span>, '
             '<span class="m">be = 2 + 1 = 3</span>, <span class="m">or = 1 + 1 + 1 = 3</span>, '
             '<span class="m">not = 1 + 1 = 2</span>, <span class="m">do = 2 + 1 = 3</span>. Toplam '
             '<span class="m">4 + 3 + 3 + 2 + 3 = 15</span>, yani girdideki sözcük sayısı.</li></ol>'
             '<p>Sonucun toplamının girdi sözcük sayısına eşit çıkması iyi bir sağlama yoludur.</p>'),
            'MapReduce\'ta her adımın ara sonucu diske yazılır; bu hata toleransını kolaylaştırır ama yinelemeli işlerde '
            'yavaştır. Spark aynı eşle-indirge fikrini korur, ara sonuçları bellekte tutar ve bozulan bir parçayı '
            'kaynağından yeniden hesaplar. Sonuç olarak yinelemeli işler çoğu zaman belirgin biçimde daha hızlıdır.',
            'Bu iki sistem birikmiş veriyi topluca işlemek için kuruldu. <em>Akış işleme</em> ise hiç bitmeyen olay akışını geldikçe işler ve '
            'sonuçları <em>pencere</em> denen zaman dilimleri için üretir. Burada iki zaman ayırt edilir: olayın gerçekleştiği an '
            '(<em>olay zamanı</em>) ve kaydın sisteme ulaşıp işlendiği an (<em>işleme zamanı</em>). Ağ gecikmesi yüzünden ikisi '
            'farklı pencerelere düşebilir; 6. soru bu farkı gösterir.',
            ('h3', 'Daha çok makine ne kadar hızlandırır?'),
            'Bir işin <span class="m">f</span> kesri paralelleştirilebiliyor, kalan <span class="m">1 − f</span> kesri '
            'seri kalıyorsa (işi başlatmak, görevleri dağıtmak, son sonucu toplamak) <span class="m">n</span> makineyle '
            'hızlanma <span class="m">1 / ((1 − f) + f / n)</span> olur; bu bağıntıya Amdahl yasası denir.',
            ('ornek', 'Hızlanmanın tavanı', '<p>Bir iş tek makinede 100 dakika sürüyor; %90\'ı paralelleştirilebiliyor '
             '(<span class="m">f = 0,9</span>).</p>'
             '<ul><li><span class="m">n = 2</span>: süre <span class="m">10 + 90/2 = 55</span> dakika, hızlanma '
             '<span class="m">1,82</span> (2 değil).</li>'
             '<li><span class="m">n = 10</span>: süre <span class="m">10 + 9 = 19</span> dakika, hızlanma '
             '<span class="m">5,26</span>.</li>'
             '<li><span class="m">n = 100</span>: süre <span class="m">10 + 0,9 = 10,9</span> dakika, hızlanma '
             '<span class="m">9,17</span>.</li></ul>'
             '<p>Makine sayısı ne kadar artarsa artsın hızlanma <span class="m">1 / 0,1 = 10</span> katı geçemez; '
             'seri kalan 10 dakika tavanı belirler.</p>'),
            ('hata', '<p>"Makineyi iki katına çıkarırsam süre yarıya iner" demek. Yukarıdaki örnekte iki makine süreyi '
             '100\'den 55 dakikaya indirir, 50\'ye değil. Üstelik gerçek kümelerde karıştırmanın ağ trafiği ve en yavaş görevi '
             '(en geç biten makineyi) beklemek, bu hesapta olmayan bir ek süre getirir.</p>'),
        ]),
        dict(baslik='Kopyalar ve tutarlılık: çoğunluk oyu', govde=[
            'Bir veri üç makinede kopyalıysa ve yazma bu üç kopyanın hepsine ulaşmadan biterse, kopyalar bir süre '
            'birbirinden farklı olur. Okuyan kişi hangi kopyayı görecektir? Eski değeri görmesine '
            '<em>bayat okuma</em> denir. Bu soruya verilen yanıt, sistemin '
            '<em>tutarlılık modelidir</em>. <strong>CAP teoremi</strong> (consistency, availability, partition tolerance) bir sınır koyar: ağ iki parçaya bölündüğünde '
            'sistem ya tutarlılığı (her okuma en son yazılanı görür) ya erişilebilirliği (her istek yanıt alır) '
            'seçmek zorundadır; ikisini birden veremez.',
            ('tanim', 'Çoğunluk oyu', '<p><span class="m">N</span> kopya olsun. Bir yazma en az <span class="m">W</span> '
             'kopya onayladığında başarılı, bir okuma <span class="m">R</span> kopyadan yanıt aldığında tamamlanmış '
             'sayılır. Koşul <span class="m">W + R &gt; N</span> ise her okuma kümesi her yazma kümesiyle en az bir kopyada '
             'kesişir. Her kopya değerin sürüm numarasını da tuttuğu için okuyucu gelen yanıtların en yenisini seçer ve en son '
             'başarıyla yazılan değeri görür. Yaygın seçim <span class="m">W</span> ve <span class="m">R</span> için '
             'yarıdan fazla kopyadır; ad (İngilizcesi <em>quorum</em>) buradan gelir.</p>'),
            ('ornek', 'N = 3 için W ve R seçmek', '<p>Üç kopya A, B, C var; hepsinde başlangıçta <span class="m">x = 1</span> '
             '(sürüm 1). <span class="m">x</span> değeri 5 (sürüm 2) olarak yazılıyor, ama C bu sırada ulaşılamıyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>W = 2.</strong> Yazma A ve B\'ye ulaşır, iki onay gelir, yazma başarılıdır. Durum: A = sürüm 2, '
             'B = sürüm 2, C = sürüm 1 (bayat).</li>'
             '<li><strong>R = 2.</strong> Okuyucu iki kopyayı sorar; üç olası çift vardır: '
             '(A, B) → 2, 2; (A, C) → 2, 1; (B, C) → 2, 1. Üç çiftte de sürüm 2 görülür ve en yüksek sürüm alınır. '
             '<span class="m">W + R = 4 &gt; 3</span> olduğu için bayat okuma imkânsızdır.</li>'
             '<li><strong>W = 1, R = 2 olsaydı.</strong> Yazma yalnızca A\'ya ulaşsın. <span class="m">W + R = 3</span>, '
             'koşul sağlanmaz. Okuyucu (B, C) çiftini sorarsa ikisi de sürüm 1 döner: üç çiftten biri (1/3) bayat veriyi '
             'okur.</li>'
             '<li><strong>Bedeli.</strong> <span class="m">W = 2</span> iken bir makine kapalı olsa da yazma sürer; '
             'iki makine kapalıysa yazma reddedilir (tutarlılık için erişilebilirlikten vazgeçilir).</li></ol>'),
            'Seçimler uygulamaya göre değişir. Hızlı okuma isteyen bir sistem <span class="m">R = 1</span>, '
            '<span class="m">W = N</span> alabilir; her zaman yazılabilir olmasını isteyen bir sistem '
            '<span class="m">W = 1</span> alıp bayat okumayı kabul edebilir. Bir alışveriş sepetinde kısa süreli '
            'tutarsızlık çoğu zaman sorun değildir; banka bakiyesinde ise sorundur. Cassandra gibi sistemlerde bu '
            'sayılar sorgu başına ayarlanabilir.',
            ('hata', '<p>Çoğunluk oyunu "bayat okuma hiç olmaz" diye anlamak. <span class="m">W + R &gt; N</span> yalnızca '
             'başarılı yazmanın ardından okunan değerin güncel olmasını söyler. Bir yazma <span class="m">W</span> '
             'onayı toplayamadan yarıda kalırsa kopyalar arasında kısmi bir yazma kalır ve okuma bu kısmi değeri '
             'görebilir; ayrıca makine saatleri ve eşzamanlı yazmalar için ek mekanizmalar (sürüm numarası, uzlaşma '
             'protokolü) gerekir.</p>'),
        ]),
    ],
    ozet=[
        'Büyük veri sistemleri, tek makineye sığmayan veriyi bloklara ve bölümlere ayırıp çok makinede saklar ve işler; '
        'hata bu ortamda olağan sayılır.',
        'Her blok <span class="m">r</span> makinede kopyalanır: depolama maliyeti <span class="m">r</span> kat artar, '
        'en fazla <span class="m">r − 1</span> makine kaybına dayanılır. "Özet mod P" bölümlemesinde düğüm eklemek '
        'çok sayıda anahtarı taşır; tutarlı özetleme bunu azaltır.',
        'MapReduce eşle, karıştır, indirge adımlarıyla çalışır; birleştirici ağ trafiğini azaltır, Spark ara sonuçları '
        'bellekte tutarak yinelemeli işleri hızlandırır.',
        'Seri kalan bir kesir hızlanmayı sınırlar (Amdahl): %10 seri kalan iş en fazla 10 kat hızlanır.',
        '<span class="m">W + R &gt; N</span> koşulu, başarılı yazmalardan sonra bayat okumayı engeller; CAP teoremi ağ bölündüğünde tutarlılık ile '
        'erişilebilirlik arasında seçim yapmayı gerektirir.',
    ],
    sorular=[
        ('500 MB\'lık bir dosya 64 MB\'lık bloklarla ve kopyalama çarpanı 3 ile saklanıyor. Kaç blok, kaç blok kopyası '
         've ne kadar ham depolama gerekir?',
         'Blok sayısı <span class="m">⌈500 / 64⌉ = 8</span> (yedi tam blok 448 MB, sekizincisi 52 MB). Kopya sayısı '
         '<span class="m">8 × 3 = 24</span>. Ham depolama <span class="m">3 × 500 = 1500</span> MB.'),
        ('Anahtarlar <span class="m">5, 8, 11, 14, 17, 20</span> ve bölümleme "anahtar mod 3". Her bölümde kaç kayıt '
         'kalır? Bunun sakıncası nedir?',
         'Kalanlar hepsi 2\'dir: bölüm 2\'de 6 kayıt, bölüm 0 ve 1\'de hiç. Anahtarların ortak bir örüntüsü '
         '(burada 3 farkla artmaları) bölümlemeyi tamamen dengesiz yapar; tek makine bütün yükü alır. Bölüm sayısını '
         'ya da özet fonksiyonunu bu tür örüntüleri bozacak biçimde seçmek gerekir.'),
        ('İki satırlı girdi "a b a" ve "b a c" için sözcük sayma işini yürütün. Birleştirici olmadan ve birleştiriciyle ağa kaç '
         'çift gider? Sonuç nedir?',
         'Birleştirici olmadan <span class="m">3 + 3 = 6</span> çift gider. Birleştiriciyle birinci eşleyici '
         '<span class="m">(a,2) (b,1)</span> = 2, ikincisi <span class="m">(b,1) (a,1) (c,1)</span> = 3 çift yollar; '
         'toplam 5. Sonuç: <span class="m">a = 3</span>, <span class="m">b = 2</span>, <span class="m">c = 1</span> '
         '(toplam 6, girdideki sözcük sayısı).'),
        ('Bir işin %80\'i paralelleştirilebiliyor. 4 makineyle hızlanma ne olur? Makine sayısı sonsuza giderse '
         'hızlanma en çok kaç olur?',
         'Hızlanma <span class="m">1 / (0,2 + 0,8/4) = 1 / 0,4 = 2,5</span>. Sonsuz makinede paralel kısım sıfıra iner: '
         '<span class="m">1 / 0,2 = 5</span> kat sınırdır.'),
        ('N = 5 kopyalı bir sistemde (W, R) = (3, 3) ve (2, 3) seçeneklerinden hangisi bayat okumayı engeller? '
         'Neden?',
         '(3, 3): <span class="m">3 + 3 = 6 &gt; 5</span>, okuma ve yazma kümeleri en az bir kopyada kesişir, '
         'bayat okuma olmaz. (2, 3): <span class="m">2 + 3 = 5</span>, koşul sağlanmaz; yazma {A, B}, okuma '
         '{C, D, E} kümesine düşebilir ve hiç yeni kopya görülmez.'),
        ('Olay zamanları (saniye) <span class="m">1, 2, 6, 7, 8, 11</span> olan olaylar, 5 saniyelik, örtüşmeyen '
         '(tumbling) pencerelere ayrılıyor: [0,5), [5,10), [10,15). Her pencerede kaç olay vardır? '
         'Olay zamanı 6 olan kayıt 5 saniye gecikip 11. saniyede gelirse sonuç değişir mi?',
         'Sayılar: [0,5) → 2 (1 ve 2), [5,10) → 3 (6, 7, 8), [10,15) → 1 (11). Olay zamanıyla pencerelemede geç gelen '
         'kayıt yine [5,10) penceresine girer; yalnızca o pencerenin sonucu, kayıt gelene kadar eksik görünür. İşleme '
         'zamanıyla pencerelemede ise kayıt 11. saniyede geldiği için [10,15) penceresine yazılır. Akış sistemleri bu '
         'yüzden olay zamanı ve geç gelen veriyi karşılamak için "filigran" (watermark) gibi mekanizmalar kullanır.'),
    ],
    ileri=[
        'M. Kleppmann, <em>Designing Data-Intensive Applications</em> (2017): bölümleme, kopyalama, tutarlılık ve akış '
        'işlemeyi ilkelerle birlikte anlatır; ilk okunacak kaynaktır.',
        'T. White, <em>Hadoop: The Definitive Guide</em> (4. baskı, 2015): HDFS ve MapReduce\'u ayrıntısıyla, örnek '
        'programlarla işler.',
        'B. Chambers ve M. Zaharia, <em>Spark: The Definitive Guide</em> (2018): DataFrame, Spark SQL ve akış '
        'işlemeyi uygulamalı olarak gösterir.',
    ],
)
