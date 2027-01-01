# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 35 ders notu, Makine Öğrenmesi Sistemleri ve MLOps: model sunma, gecikme ve kapasite, veri kaymasını ölçmek, kanarya dağıtımı ve A/B testi, çözümlü örnekler.',
    lead=('Bir bankanın kredi modeli, geliştirildiği not defterinde (notebook) çok iyi sonuç vermiş olabilir; asıl sınav, o modelin her gün binlerce '
          'başvuruya yanıt verdiği, başvuru kitlesinin zamanla değiştiği ve kimsenin ekrana bakmadığı aylarda başlar. '
          'MLOps bu ikinci dönemin dersidir: modeli bir hizmet olarak çalıştırmak, ne kadar hızlı ve ne kadar çok isteğe '
          'yetişebildiğini bilmek, verideki kaymayı sayıyla izlemek ve yeni sürümü kullanıcıları riske atmadan devreye '
          'almak. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Üretim sorusu', 'Bir modelin not defterindeki başarısıyla üretimdeki başarısı arasındaki farkı örneklerle '
                          'açıklamak; eğitim-sunum çarpıklığını tanımak.'),
        ('Sunma', 'Gecikme ölçümlerinden ortalama, ortanca ve yüzdelik değerleri hesaplamak; Little yasasıyla kaç kopya '
                  'gerektiğini kestirmek.'),
        ('İzleme', 'İki dağılım arasındaki kaymayı nüfus kararlılık endeksiyle (PSI) hesaplamak ve sonucu yorumlamak.'),
        ('Dağıtım', 'Kanarya dağıtımının ve A/B testinin nasıl okunacağını göstermek; iki oranın farkı için z değerini ve '
                    'gereken örneklem büyüklüğünü hesaplamak.'),
        ('Dersin yeri', 'MLOps\'u makine öğrenmesi, büyük veri, veri bilimi ve gömülü yapay zekâ derslerinden ayıran '
                        'noktaları söylemek.'),
    ],
    giris=[
        'Makine öğrenmesi dersinde veri sabittir: bir veri kümesi verilir, model eğitilir, test kümesindeki sayı '
        'raporlanır ve iş biter. Üretimde ise hiçbir şey sabit değildir. Veri akar ve değişir, model her saniye yeni '
        'isteklere yanıt vermek zorundadır, bir hata gerçek kullanıcıya ulaşır. MLOps dersinin sorusu şudur: '
        '<em>modelin kendisi değil, onu çalıştıran sistem nasıl güvenilir olur?</em>',
        'Sculley ve arkadaşlarının 2015 tarihli makalesinin vurguladığı gibi, gerçek bir makine öğrenmesi sisteminde '
        'model kodu küçük bir kutudur; çevresinde veri toplama, doğrulama, yapılandırma, sunum ve izleme altyapısı durur. '
        'Bu yüzden derste modelden çok <em>boru hattı</em> konuşulur: her adımı kayda geçen, yeniden çalıştırılabilen '
        've geri alınabilen bir zincir.',
        ('h3', 'Eğitim-sunum çarpıklığı'),
        'Üretimdeki en sinsi hatalardan biri, bir özniteliğin eğitimde ve sunumda farklı hesaplanmasıdır. Örneğin eğitim '
        'verisini hazırlayan kod "son 30 günün harcama ortalaması"nı bir betikle, canlı sistem aynı öznitelik için başka '
        'bir kodla ve 28 günlük pencereyle üretiyor olabilir. Model testte iyi görünür, canlıda ise hafifçe farklı bir '
        'girdi alır ve sessizce kötü tahmin yapar; hiçbir hata iletisi çıkmaz. Öznitelik depoları ve tek bir ortak '
        'öznitelik kodu bu çarpıklığı önlemek için vardır.',
        'Dersin geri kalanı üç soruya iner: modeli bir hizmet olarak nasıl çalıştırır ve boyutlandırırız (sunma), canlıda '
        'bozulduğunu nasıl fark ederiz (izleme) ve yeni sürümün gerçekten daha iyi olduğuna nasıl güvenle karar veririz '
        '(dağıtım)? Çekirdek bölümler bu üç soruyu sırayla ele alır.',
    ],
    cekirdek=[
        dict(baslik='Modeli sunmak: gecikme, ölçek ve kapasite', govde=[
            'Model bir API\'nin (başka programların istek gönderip yanıt aldığı arayüz) arkasına konduğunda başarı ölçütü yalnızca doğruluk olmaz; <strong>gecikme</strong> (bir isteğin '
            'yanıtlanma süresi) ve <strong>verim</strong> (saniyede yanıtlanan istek sayısı) de başarının parçasıdır. '
            'Gecikmeye ortalamayla bakmak yanıltıcıdır, çünkü ortalama, az sayıdaki çok yavaş isteği (ağır kuyruk) gizler. '
            'Bu yüzden izleme panolarında '
            'ortanca ve yüzdelik değerler (p95, p99) kullanılır.',
            ('tanim', 'Yüzdelik değer', '<span class="m">p95</span>: isteklerin %95\'inin bu değerden hızlı ya da ona eşit '
             'sürede yanıtlandığı süre. En yakın sıra yöntemiyle <span class="m">n</span> sıralı ölçümün '
             '<span class="m">p</span> yüzdeliği, <span class="m">⌈p · n⌉</span>. sıradaki ölçümdür; '
             '<span class="m">⌈ ⌉</span> işareti yukarı yuvarlamadır.'),
            ('ornek', 'Ortalama neden yetmez?', '<p>Bir model hizmetinden 20 isteğin gecikmesi milisaniye olarak ölçülüyor '
             '(değerler temsilidir): <span class="m">12, 13, 13, 14, 14, 15, 15, 15, 16, 16, 17, 17, 18, 18, 19, 20, 22, 25, '
             '60, 180</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortalama.</strong> Toplam <span class="m">539</span>, ortalama '
             '<span class="m">539 / 20 = 26,95 ms</span>.</li>'
             '<li><strong>Ortanca.</strong> Sıralı listede 10. değer <span class="m">16</span>, 11. değer '
             '<span class="m">17</span>; ortanca <span class="m">(16 + 17) / 2 = 16,5 ms</span>.</li>'
             '<li><strong>p95.</strong> <span class="m">⌈0,95 · 20⌉ = 19</span>. değer: <span class="m">60 ms</span>.</li>'
             '<li><strong>p99.</strong> <span class="m">⌈0,99 · 20⌉ = 20</span>. değer: <span class="m">180 ms</span>.</li>'
             '<li><strong>Hedef.</strong> "Her istek 20 ms\'de yanıtlansın" hedefini 16 istek '
             '(<span class="m">%80</span>) tutturmuş, 4 istek kaçırmıştır.</li></ol>'
             '<p>Ortalama (yaklaşık 27 ms) ve ortanca (16,5 ms) sağlıklı görünür, ama her yirmi kullanıcıdan biri 60 ms, biri '
             '180 ms bekler. Hedefler ve sözleşmeler bu yüzden p95 ya da p99 üzerinden yazılır.</p>'),
            'İkinci soru, modelin aynı anda kaç kopyasını çalıştıracağımızdır. Bir sistemde aynı anda işlenen istek sayısı '
            '<strong>Little yasası</strong> ile bulunur: <span class="m">L = λ · W</span>; burada '
            '<span class="m">λ</span> saniyedeki istek sayısı, <span class="m">W</span> bir isteğin sistemde geçirdiği '
            'ortalama süre, <span class="m">L</span> ise aynı anda sistemde bulunan ortalama istek sayısıdır.',
            ('ornek', 'Kaç kopya gerekir?', '<p>Hizmete saniyede <span class="m">λ = 200</span> istek geliyor, bir istek '
             'ortalama <span class="m">W = 50 ms = 0,05 s</span> sürüyor. Bir kopya aynı anda en fazla 4 isteği '
             'işleyebiliyor (değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Eşzamanlı istek.</strong> <span class="m">L = 200 · 0,05 = 10</span>.</li>'
             '<li><strong>En az kopya.</strong> <span class="m">10 / 4 = 2,5</span>, yani en az 3 kopya.</li>'
             '<li><strong>Doluluk.</strong> 3 kopyada kapasite 12, doluluk <span class="m">10 / 12 ≈ %83</span>; 4 kopyada '
             'kapasite 16, doluluk <span class="m">10 / 16 = %62,5</span>.</li>'
             '<li><strong>Karar.</strong> Ani yük artışlarına ve bir kopyanın çökmesine karşı pay bırakmak için 4 kopya '
             'seçilir.</li></ol>'
             '<p>Çok yüksek doluluk gecikmeyi hızla artırır: istekler kuyrukta beklemeye başlar. Bu yüzden kapasite '
             'ortalama yüke değil, zirve yüke ve bir kopyanın kaybına göre hesaplanır.</p>'),
            ('h3', 'Çevrimiçi ve toplu sunma'),
            'Her model anlık yanıt gerektirmez. Çevrimiçi sunmada (API) gecikme kritiktir: sahtekârlık kararı milisaniyede '
            'verilmelidir. Toplu sunmada (gece çalışan talep tahmini gibi) tahminler önceden hesaplanıp saklanır; burada '
            'gecikme yerine toplam işlem süresi ve maliyet önemlidir. Çıkarımı hızlandırmanın yolları arasında istekleri '
            'toplu işlemek, modeli küçültmek ve sonuçları önbelleğe almak vardır; hepsinde doğruluk, gecikme ve maliyet '
            'arasında bir denge kurulur.',
            ('hata', '<p>Yalnızca ortalama gecikmeye bakmak. Yukarıdaki örnekte ortalama yaklaşık 27 ms iken en yavaş istek '
             '180 ms sürmüştür. Ağır kuyruk, kullanıcının gerçekten hissettiği yavaşlıktır; hedefler p95 ya da p99 ile '
             'konur.</p>'),
        ]),
        dict(baslik='Üretimde bozulmayı izlemek: veri kayması', govde=[
            'Bir model eğitildiği dağılıma göre ayarlanmıştır. Üretimde girdilerin dağılımı değişirse (müşteri kitlesi '
            'yaşlanır, yeni bir kampanya başlar, bir sensör kalibrasyonunu kaybeder) model hata vermeden kötüleşir. '
            'İki tür kayma ayırt edilir: <em>veri kayması</em>, girdi dağılımının değişmesidir; <em>kavram kayması</em>, '
            'girdi ile çıktı arasındaki ilişkinin değişmesidir (aynı özniteliklere sahip bir başvuru artık başka bir '
            'risk taşır). Gerçek etiketler çoğu zaman geç geldiğinden (bir kredinin geri ödenip ödenmediği aylar sonra '
            'bellidir) izleme önce girdi dağılımına bakar.',
            ('tanim', 'Nüfus kararlılık endeksi (PSI)', '<p>Bir özniteliğin değerleri <span class="m">k</span> aralığa '
             'bölünür. <span class="m">e<sub>i</sub></span> eğitimde, <span class="m">a<sub>i</sub></span> üretimde '
             '<span class="m">i</span>. aralığa düşen oran olmak üzere '
             '<span class="m">PSI = Σ (a<sub>i</sub> − e<sub>i</sub>) · ln(a<sub>i</sub> / e<sub>i</sub>)</span>; ln doğal logaritmadır. '
             'Her terim sıfır ya da pozitiftir; dağılımlar aynıysa PSI sıfırdır.</p>'),
            ('ornek', 'Bir özniteliğin kaymasını hesaplamak', '<p>Eğitim verisinde bir özniteliğin değerleri dört eşit '
             'kalabalıklı aralığa bölünüyor: her aralıkta <span class="m">%25</span> var. Bir ay sonra üretim '
             'verisinde oranlar <span class="m">%10, %20, %30, %40</span> çıkıyor (değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>1. aralık.</strong> <span class="m">(0,10 − 0,25) · ln(0,10 / 0,25) = (−0,15)(−0,916) ≈ '
             '0,137</span>.</li>'
             '<li><strong>2. aralık.</strong> <span class="m">(0,20 − 0,25) · ln(0,20 / 0,25) = (−0,05)(−0,223) ≈ '
             '0,011</span>.</li>'
             '<li><strong>3. aralık.</strong> <span class="m">(0,30 − 0,25) · ln(0,30 / 0,25) = (0,05)(0,182) ≈ '
             '0,009</span>.</li>'
             '<li><strong>4. aralık.</strong> <span class="m">(0,40 − 0,25) · ln(0,40 / 0,25) = (0,15)(0,470) ≈ '
             '0,071</span>.</li>'
             '<li><strong>Toplam.</strong> <span class="m">PSI ≈ 0,137 + 0,011 + 0,009 + 0,071 ≈ 0,228</span>.</li></ol>'
             '<p>Kredi riski uygulamalarında yaygın bir pratik kural şöyledir: PSI 0,1\'in altındaysa kararlı, 0,1 ile 0,25 '
             'arasındaysa orta düzeyde kayma, 0,25\'in üstündeyse büyük kayma. Bu eşikler bir gelenektir, kanıtlanmış bir '
             'yasa değildir; her ekip kendi verisine göre ayarlar. Burada 0,228 "orta" bölgededir ve uyarı vermek için '
             'yeterlidir. En büyük katkı 1. aralıktan gelir: düşük değerler üretimde beklenenin yarısından azdır.</p>'),
            'PSI tek bir sayıdır; kaymanın <em>nerede</em> olduğunu aralık aralık katkılar gösterir. Pratikte her öznitelik '
            've model çıktısı için günlük ya da haftalık hesaplanır, eşiği aşan özniteliklerde uyarı oluşur. '
            'Uyarının ardından yapılacak şey kaymanın nedenini araştırmaktır: bir veri hattı bozulmuş olabilir, '
            'gerçek bir değişim olmuş olabilir ya da yeniden eğitim gerekebilir.',
            ('h3', 'Yeniden eğitim ne zaman?'),
            'Takvime göre (her ay), olaya göre (PSI eşiği aşılınca) ya da başarıma göre (etiketler geldikçe doğruluk '
            'düşünce) yeniden eğitim tetiklenebilir. Hangisi seçilirse seçilsin yeni model, eski modelle aynı doğrulama '
            'sürecinden geçmeden devreye alınmaz; bu, bir sonraki kesimin konusudur.',
            ('hata', '<p>Kaymayı yalnızca doğrulukla izlemeyi düşünmek. Etiketler günler ya da aylar sonra geldiği için '
             'doğruluk geç haber verir; girdi dağılımındaki kayma ise anında ölçülebilir. Öte yandan kayma her zaman '
             'başarım kaybı demek değildir: bir öznitelik kaysa bile modelin kararı etkilenmeyebilir. İzleme ikisini '
             'birlikte kullanır.</p>'),
        ]),
        dict(baslik='Güvenle dağıtmak: kanarya ve A/B testi', govde=[
            'Yeni bir model sürümü çevrimdışı testte, yani geçmiş veriyle yapılan denemede, eskisinden iyi çıksa bile canlı veride davranışı farklı olabilir. '
            'Bu yüzden yeni sürüm herkese birden açılmaz. <strong>Kanarya dağıtımında</strong> yeni sürüm önce trafiğin '
            'küçük bir payına (örneğin %1) açılır, hata oranı ve gecikme izlenir, sorun yoksa pay kademeli olarak artırılır. '
            '<strong>Gölge dağıtımda</strong> yeni model gerçek istekleri alır ama yanıtı kullanıcıya gitmez; çıktıları '
            'yalnızca eski modelle karşılaştırılır. <strong>A/B testinde</strong> ise kullanıcılar rastgele iki gruba '
            'ayrılır ve bir iş ölçütü karşılaştırılır; bu çoğu zaman dönüşüm oranıdır, yani beklenen işi (örneğin satın '
            'almayı) yapan kullanıcıların oranı. Farkın şansla açıklanıp açıklanamayacağına <em>z değeri</em> ile bakılır: '
            'fark, kendi standart hatasının kaç katıdır? Standart hata ve anlamlılık düzeyi '
            '<a href="Bolum_32_Olasilik_ve_Istatistik.html">Olasılık ve İstatistik</a> bölümünde anlatılır.',
            ('ornek', 'A/B testi sonucu anlamlı mı?', '<p>Eski model (A) ve yeni model (B), rastgele ayrılmış 10 000\'er '
             'kullanıcıya gösteriliyor. A grubunda 500 dönüşüm (<span class="m">%5,0</span>), B grubunda 560 dönüşüm '
             '(<span class="m">%5,6</span>) var (değerler temsilidir). Fark gerçek mi, şans mı?</p>'
             '<ol class="nt-steps">'
             '<li><strong>Fark.</strong> <span class="m">0,056 − 0,050 = 0,006</span>; göreli artış '
             '<span class="m">%12</span>.</li>'
             '<li><strong>Ortak oran.</strong> Fark yokmuş gibi iki grubu birleştirelim: '
             '<span class="m">p = 1060 / 20 000 = 0,053</span>.</li>'
             '<li><strong>Standart hata.</strong> <span class="m">SH = √(p(1 − p) · (2 / 10 000)) = '
             '√(0,053 · 0,947 · 0,0002) ≈ 0,00317</span>.</li>'
             '<li><strong>Test istatistiği.</strong> <span class="m">z = 0,006 / 0,00317 ≈ 1,89</span>.</li>'
             '<li><strong>Karar.</strong> İki yönlü %5 düzeyinde eşik <span class="m">1,96</span>\'dır; '
             '<span class="m">1,89 &lt; 1,96</span> olduğundan fark istatistiksel olarak anlamlı değildir.</li></ol>'
             '<p>%12\'lik göreli artış etkileyici görünür, ama bu örneklemde şansla da açıklanabilir. Karar vermek için ya '
             'daha çok veri gerekir ya da farkın küçük olabileceği kabul edilir.</p>'),
            'Peki kaç kullanıcı gerekirdi? Gerçek oranlar <span class="m">%5,0</span> ve <span class="m">%5,6</span> '
            'ise, %5 anlamlılık düzeyinde ve %80 güçle (var olan farkı yakalama olasılığı %80) her grupta gereken örneklem yaklaşık '
            '<span class="m">n ≈ (1,96 + 0,84)<sup>2</sup> · (0,05·0,95 + 0,056·0,944) / 0,006<sup>2</sup> ≈ 21 900</span> '
            'kullanıcıdır; elimizdeki 10 000, bu küçük farkı güvenle görmeye yetmez. Formüldeki 1,96 ve 0,84, bu düzeyin ve '
            'bu gücün normal dağılımdaki karşılıklarıdır. Gereken örneklem, fark küçüldükçe '
            'farkın karesiyle ters orantılı büyür.',
            ('h3', 'Kanarya dağıtımında yeterli kanıt'),
            'Kanaryada soru "yeni sürüm bozuk mu?" sorusudur ve çoğu zaman az trafikle yanıtlanmak zorundadır. Pratik '
            'bir kestirim <strong>üç kuralıdır</strong>: <span class="m">n</span> istekte hiç hata gözlenmediyse, hata '
            'oranının %95 güvenle üst sınırı yaklaşık <span class="m">3 / n</span>\'dir. Saniyede 200 isteğin %1\'i '
            'kanaryaya yönlendiriliyorsa 10 dakikada <span class="m">200 · 0,01 · 600 = 1200</span> istek gelir; hiç hata '
            'yoksa üst sınır <span class="m">3 / 1200 = 0,0025</span>, yani %0,25\'tir. Eski sürümün hata oranı '
            '%0,01 gibi çok daha düşükse bu kanıt yeni sürümün aynı kalitede olduğunu göstermeye yetmez; pay artırılmadan '
            'önce daha uzun beklenir ya da daha çok trafik verilir.',
            ('hata', '<p>A/B testine her gün bakıp fark anlamlı görünür görünmez durdurmak. Anlamlılık eşiği, önceden '
             'belirlenmiş bir örneklem büyüklüğünde bir kez bakıldığında geçerlidir; sürekli bakıp ilk anlamlı anda '
             'durmak yanlış pozitifi çok artırır. Gereken örneklem önceden hesaplanır ve test o büyüklüğe ulaşınca '
             'değerlendirilir.</p>'),
        ]),
    ],
    ozet=[
        'MLOps, modeli değil modeli çalıştıran sistemi ele alır: boru hattı, sürümleme, dağıtım ve izleme; model kodu '
        'sistemin küçük bir parçasıdır.',
        'Sunumda başarı doğrulukla birlikte gecikme ve maliyettir; gecikme ortalamayla değil ortanca ve yüzdelik (p95, p99) '
        'değerlerle okunur, kapasite Little yasasıyla (<span class="m">L = λ · W</span>) kestirilir.',
        'Üretimde girdi dağılımı kayar; PSI gibi bir ölçüt eğitim ve üretim dağılımını karşılaştırır ve etiketler gelmeden '
        'uyarı verir.',
        'Yeni sürüm kanarya, gölge ya da A/B testiyle kademeli açılır; farkın anlamlı olup olmadığı z gibi bir '
        'istatistikle ve önceden hesaplanmış örneklemle değerlendirilir.',
        'Eğitim-sunum çarpıklığı, sessiz bozulma ve izlenemeyen sürümler MLOps\'un önlemeye çalıştığı hatalardır.',
    ],
    sorular=[
        ('Bir sahtekârlık modelinin eğitimde "son 7 günün işlem sayısı" özniteliği evrensel saatle (UTC), canlı sistemde yerel saatle '
         'hesaplanıyor. Bu hangi sorundur ve nasıl önlenir?',
         'Eğitim-sunum çarpıklığıdır: aynı öznitelik iki yerde farklı hesaplanıyor, model testte iyi, canlıda kötü '
         'çalışır ve hata iletisi çıkmaz. Öznitelik hesabını eğitim ve sunumda tek bir ortak koddan (öznitelik deposu) '
         'üretmek ve canlı öznitelik değerlerini eğitim değerleriyle karşılaştırmak çözümdür.'),
        ('10 isteğin gecikmeleri (ms): <span class="m">10, 11, 12, 12, 13, 14, 15, 16, 18, 100</span>. Ortalama, ortanca '
         've p90 değerini bulun.',
         'Toplam <span class="m">221</span>, ortalama <span class="m">22,1 ms</span>. Ortanca 5. ve 6. değerlerin '
         'ortalamasıdır: <span class="m">(13 + 14) / 2 = 13,5 ms</span>. p90: <span class="m">⌈0,9 · 10⌉ = 9</span>. '
         'değer, <span class="m">18 ms</span>. Ortalama tek bir ağır istekle şişmiştir.'),
        ('Hizmete saniyede 120 istek geliyor, bir istek ortalama 80 ms sürüyor, bir kopya aynı anda 3 isteği işleyebiliyor. '
         'En az kaç kopya gerekir? 5 kopyada doluluk kaç olur?',
         '<span class="m">L = 120 · 0,08 = 9,6</span>; <span class="m">9,6 / 3 = 3,2</span>, yani en az 4 kopya. '
         '5 kopyada kapasite 15, doluluk <span class="m">9,6 / 15 = %64</span>.'),
        ('Eğitimde bir özniteliğin üç eşit kalabalıklı aralıkta oranları <span class="m">1/3, 1/3, 1/3</span>; üretimde '
         '<span class="m">0,2, 0,3, 0,5</span>. PSI\'yı hesaplayın.',
         'Aralık katkıları: <span class="m">(0,2 − 0,3333) · ln(0,2/0,3333) ≈ 0,0681</span>; '
         '<span class="m">(0,3 − 0,3333) · ln(0,3/0,3333) ≈ 0,0035</span>; '
         '<span class="m">(0,5 − 0,3333) · ln(0,5/0,3333) ≈ 0,0676</span>. Toplam '
         '<span class="m">PSI ≈ 0,139</span>: orta düzeyde kayma.'),
        ('Bir A/B testinde A grubunda 1000 kullanıcıdan 50, B grubunda 1000 kullanıcıdan 56 dönüşüm var. '
         'Fark anlamlı mı?',
         'Fark <span class="m">0,006</span>; ortak oran <span class="m">106/2000 = 0,053</span>; '
         '<span class="m">SH = √(0,053 · 0,947 · 2/1000) ≈ 0,0100</span>; <span class="m">z ≈ 0,60</span>. '
         '1,96\'nın çok altında: fark anlamlı değil. Aynı oranlar 10 000\'er kullanıcıda z ≈ 1,89 verir; o da henüz '
         'eşiğin altındadır. Örneklem büyüklüğü, görmek istediğimiz farkın küçüklüğüne göre seçilmelidir.'),
        ('Bir ekip modelini her gece yeniden eğitiyor ve her sabah ürüne alıyor; hangi sürümün hangi veriyle eğitildiğini '
         'kaydetmiyor. Bir müşteri bir ay önceki kararı sorgulayınca ne olur? Hangi MLOps öğeleri bunu çözer?',
         'Model ve veri sürümü bilinmediği için karar yeniden üretilemez, açıklanamaz ve gerekirse geri alınamaz. '
         'Veriyi, kodu ve modeli birlikte sürümlemek (kod için Git, veri ve model için DVC gibi araçlar), her eğitimi parametre ve ölçütleriyle kaydetmek '
         '(MLflow gibi deney takibi) ve onaylı sürümleri bir model kaydında tutmak çözümdür.'),
    ],
    ileri=[
        'C. Huyen, <em>Designing Machine Learning Systems</em> (2022): veriden dağıtıma, izlemeden kaymaya kadar üretim '
        'sistemlerini uçtan uca anlatır; bu notun konularının çoğunu kapsar.',
        'D. Sculley ve ark., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015): makine öğrenmesi '
        'sistemlerinin neden bakımı pahalı olduğunu gösteren kısa ve kurucu makale.',
        'A. Burkov, <em>Machine Learning Engineering</em> (2020): bir projenin gereksinimden üretime ve bakıma uzanan '
        'aşamalarını pratik bir dille anlatır.',
    ],
)
