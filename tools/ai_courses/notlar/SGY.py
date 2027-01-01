# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 38 ders notu, Siber Güvenlikte Yapay Zekâ: temel oran ve yanlış alarm, anormallik tabanlı tespit, düşmanca örneklere dayanıklılık, çözümlü örnekler.',
    lead=('Bir kurumun ağ geçidinden günde bir milyon bağlantı geçer ve bunların yalnızca bin kadarı saldırıdır. Her '
          'bağlantıya bakacak insan yoktur; bir model bakar ve şüpheli gördüklerini analiste gönderir. Model çok sayıda '
          'yanlış alarm verirse analist uyarılara bakmaz olur, saldırgan da modelin neye baktığını öğrenip ondan kaçacak '
          'biçimde davranır. Bu not dersi tanıtır ve üç çekirdek fikri küçük, elle hesaplanabilen örneklerle gösterir: '
          'nadir olayları aramanın aritmetiği, anormallik tabanlı tespit ve bir modelin bilerek kandırılabilmesi. Anlatım '
          'baştan sona savunma amaçlıdır: tespit etmek ve dayanıklılığı ölçmek.'),
    ciktilar=[
        ('Tehdit ortamı', 'Bu alanda modeli neyin farklı kıldığını söylemek: karşıda uyum sağlayan bir saldırgan olduğu için '
                          'veri dağılımı sabit kalmaz.'),
        ('Temel oran', 'Saldırı oranı, duyarlılık ve yanlış alarm oranından bir alarmın gerçek saldırı olma olasılığını '
                       '(kesinliği) hesaplamak.'),
        ('Anormallik tespiti', 'Olağan davranıştan ortalama ve standart sapma çıkarıp yeni gözlemin z puanını bulmak; eşik '
                               'seçiminin yanlış alarm ile kaçırma arasında bir takas olduğunu açıklamak.'),
        ('Dayanıklılık', 'Doğrusal bir sınıflandırıcıda küçük, sınırlı bir değişikliğin kararı nasıl çevirdiğini hesaplamak ve '
                         'karar sınırına olan uzaklığı bir dayanıklılık ölçüsü olarak okumak.'),
        ('Dersin yeri', 'Siber güvenlikte yapay zekâyı makine öğrenmesi, açıklanabilir YZ, biyometri ve veri madenciliğinden '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Makine öğrenmesi derslerinde varsayım şudur: eğitim verisi ile yarın gelecek veri aynı dağılımdan gelir. Güvenlikte '
        'bu varsayım doğrudan bozulur. Karşıda modelin nasıl çalıştığını anlamaya, ona yakalanmayacak biçimde davranmaya '
        've gerekirse onu yanıltmaya çalışan biri vardır. Bu yüzden güvenlikteki her model iki sınavdan geçer: olağan '
        'koşullarda ne kadar iyi çalışıyor, bir saldırgan karşısında ne kadar dayanıyor?',
        'İkinci özellik, saldırıların nadir olmasıdır. Bir ağda bağlantıların çok büyük çoğunluğu zararsızdır. Bu, ilk '
        'derslerde öğrendiğimiz ölçütleri (doğruluk gibi) kullanışsız kılar ve bizi kesinlik, duyarlılık ve yanlış alarm '
        'oranına yöneltir. Dersin ilk çekirdek bölümü bu aritmetiği kurar.',
        ('h3', 'İki ayrı soru'),
        'Ders iki yöne bakar. Birincisi <strong>yapay zekâ ile güvenlik</strong>: saldırı tespiti, zararlı yazılım sınıflama, '
        'oltalama ve sahtekârlık tespiti gibi işlerde modeli savunma aracı olarak kullanmak. İkincisi '
        '<strong>yapay zekânın güvenliği</strong>: modelin kendisinin düşmanca örnekler, veri zehirleme ya da istem '
        'enjeksiyonuyla bozulabilmesi. Notun üç çekirdek bölümünden ilk ikisi birinci yöne, üçüncüsü ikinci yöne aittir. '
        'Hepsinde amaç, savunanın bakış açısından ölçmek ve iyileştirmektir; saldırı yöntemleri yalnızca savunmanın ne '
        'kadar sağlam olduğunu sınamak için, yalıtılmış ve izinli bir laboratuvarda ele alınır.',
    ],
    cekirdek=[
        dict(baslik='Nadir olayları aramak: temel oran ve yanlış alarm', govde=[
            'Saldırı tespitinde pozitif sınıf (saldırı) çok seyrektir. Böyle bir veride doğruluk işe yaramaz: her bağlantıya '
            '"normal" diyen bir model de neredeyse her zaman doğrudur. Bunun yerine üç sayı birlikte okunur: saldırı oranı '
            '(temel oran), duyarlılık (saldırıların ne kadarı yakalanıyor) ve yanlış alarm oranı (normal bağlantıların ne '
            'kadarına yanlışlıkla alarm veriliyor). Bu üçünden bir alarmın gerçekten saldırı olma olasılığı, yani kesinlik '
            'çıkar.',
            ('tanim', 'Yanlış alarm oranı ve kesinlik', '<p><strong>Yanlış alarm oranı</strong> = YP / (YP + DN): normal '
             'olayların alarm alan payı. <strong>Kesinlik</strong> = DP / (DP + YP): alarmların gerçek saldırı olan payı. '
             'Burada DP (doğru pozitif) alarm verilen saldırıları, YP (yanlış pozitif) alarm verilen normal olayları, '
             'DN (doğru negatif) alarm verilmeyen normal olayları sayar; kaçırılan saldırılar YN\'dir (yanlış negatif). '
             'Temel oran düşükken yanlış alarm oranının küçük görünen bir değeri bile alarmların çoğunu yanlış yapar. '
             'Bayes kuralıyla: <span class="m">P(saldırı | alarm) = D·p / (D·p + F·(1 − p))</span>; burada '
             '<span class="m">p</span> temel oran, <span class="m">D</span> duyarlılık, <span class="m">F</span> yanlış alarm '
             'oranıdır.</p>'),
            ('ornek', 'Günde bir milyon bağlantı', '<p>Bir ağ geçidinden günde <span class="m">1 000 000</span> bağlantı '
             'geçiyor; bunların <span class="m">%0,1</span> kadarı, yani <span class="m">1000</span> tanesi saldırı. '
             'Bir detektörün duyarlılığı <span class="m">%99</span> ve yanlış alarm oranı <span class="m">%1</span>. '
             'İlk bakışta çok iyi görünür.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Saldırılar.</strong> DP = <span class="m">0,99 · 1000 = 990</span>; YN = '
             '<span class="m">1000 − 990 = 10</span>.</li>'
             '<li><strong>Normal bağlantılar.</strong> <span class="m">1 000 000 − 1000 = 999 000</span>. '
             'YP = <span class="m">0,01 · 999 000 = 9990</span>; DN = <span class="m">989 010</span>.</li>'
             '<li><strong>Alarm sayısı.</strong> <span class="m">990 + 9990 = 10 980</span> alarm.</li>'
             '<li><strong>Kesinlik.</strong> <span class="m">990 / 10 980 ≈ 0,09</span>. Her on alarmdan yaklaşık dokuzu '
             'yanlıştır.</li>'
             '<li><strong>Doğruluk.</strong> <span class="m">(990 + 989 010) / 1 000 000 = %99</span>. Hiçbir şey '
             'yapmayan, her şeye "normal" diyen modelin doğruluğu ise <span class="m">%99,9</span>: yani bu detektör '
             'doğrulukta onun gerisindedir.</li></ol>'
             '<p>Yanlış alarm oranı onda bire, <span class="m">%0,1</span>\'e indirilirse YP = 999 olur, alarm sayısı '
             '<span class="m">1989</span>\'a düşer ve kesinlik <span class="m">990 / 1989 ≈ 0,50</span> olur. Detektörün '
             'saldırıyı bulma gücü değişmedi; yalnızca yanlış alarm oranı azaldı ve kesinlik beş katının üstüne çıktı.</p>'),
            'Bu aritmetiğin pratik sonucu şudur: analistin günde bakabileceği alarm sayısı sınırlıdır. Her alarma beş dakika '
            'ayırırsak 1989 alarm yaklaşık 166 saat iş demektir; 10 980 alarm ise hiç bakılamayacak bir yığındır. Bu '
            'yüzden güvenlik ekipleri modeli yalnızca duyarlılığına göre değil, <em>üretilen alarm yüküne</em> göre de '
            'seçer ve alarmları puana göre sıralayıp yalnızca en üsttekilere bakar.',
            ('hata', '<p>"%99 duyarlılık ve %1 yanlış alarm" cümlesini "alarmların %99\'u doğrudur" diye okumak. Bu iki sayı '
             'farklı paydalar üzerindedir: duyarlılık saldırılar içindeki, yanlış alarm oranı normal bağlantılar içindeki '
             'paydır. Alarmların ne kadarının doğru olduğunu temel oran belirler; yukarıda %0,1 temel oranla bu pay '
             'yalnızca %9 çıktı.</p>'),
        ]),
        dict(baslik='Anormallik tabanlı tespit', govde=[
            'Saldırı tespitinin iki klasik yaklaşımı vardır. <strong>İmza tabanlı</strong> tespit bilinen saldırıların '
            'izlerini (belirli bir bayt dizisi, bilinen bir alan adı) arar: yanlış alarmı azdır ama yeni saldırıyı '
            'göremez. <strong>Anormallik tabanlı</strong> tespit ise olağan davranışı öğrenir ve ondan çok sapanı işaretler: '
            'daha önce görülmemiş saldırıyı yakalayabilir, fakat olağandışı olan her şeyi, zararsız olanı da, işaretler.',
            ('tablo', ['', 'İmza tabanlı', 'Anormallik tabanlı'],
             [['<strong>Neyi bilir?</strong>', 'bilinen saldırıları', 'olağan davranışı'],
              ['<strong>Yeni saldırı</strong>', 'kaçırır', 'yakalayabilir'],
              ['<strong>Yanlış alarm</strong>', 'az', 'çok olabilir'],
              ['<strong>Etiket gerekir mi?</strong>', 'evet, saldırı örneği', 'hayır, yalnız olağan veri']]),
            'En basit anormallik modeli, olağan davranıştan bir ortalama ve bir standart sapma çıkarır ve yeni bir gözlemin '
            'ortalamadan kaç standart sapma uzakta olduğuna bakar. Bu uzaklığa <strong>z puanı</strong> denir.',
            ('tanim', 'z puanı', '<span class="m">z = (x − μ) / σ</span>; burada <span class="m">μ</span> olağan '
             'verinin ortalaması, <span class="m">σ</span> standart sapmasıdır. Eşik <span class="m">T</span> seçilir ve '
             '<span class="m">|z| &gt; T</span> ise alarm verilir. Verinin yaklaşık çan eğrisi biçiminde dağıldığı '
             'varsayılırsa <span class="m">|z| &gt; 3</span> olağan gözlemlerin yaklaşık %0,27\'sinde görülür.'),
            ('ornek', 'Saatlik bağlantı sayısı', '<p>Bir sunucunun olağan bir gününden sekiz saatlik, birimi yüz bağlantı '
             'olan sayım alınıyor: <span class="m">4, 6, 5, 7, 5, 6, 4, 5</span>. Yeni saatlerde şu değerler geliyor: '
             '6, 8, 9, 12. Eşik <span class="m">T = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortalama.</strong> <span class="m">μ = 42 / 8 = 5,25</span>.</li>'
             '<li><strong>Standart sapma.</strong> Kareler toplamı '
             '<span class="m">Σ(x − μ)<sup>2</sup> = 7,5</span>; <span class="m">σ = √(7,5 / 8) = √0,9375 ≈ 0,97</span>.</li>'
             '<li><strong>z puanları.</strong> Gözlem 6: <span class="m">(6 − 5,25)/0,97 ≈ 0,77</span>. Gözlem 8: '
             '<span class="m">≈ 2,84</span>. Gözlem 9: <span class="m">≈ 3,87</span>. Gözlem 12: '
             '<span class="m">≈ 6,97</span>.</li>'
             '<li><strong>Karar.</strong> <span class="m">T = 3</span> ile yalnız 9 ve 12 alarm verir. Eşik '
             '<span class="m">2,5</span>\'a indirilirse 8 de alarm verir: daha çok sapma yakalanır, ama daha çok normal '
             'dalgalanma da alarma dönüşür.</li></ol>'
             '<p>Eşik, yanlış alarm ile kaçırma arasındaki takası ayarlayan düğmedir. Şu hesap yük büyüklüğünü gösterir: '
             '<span class="m">|z| &gt; 3</span> eşiğiyle, her saat ölçülen tek bir sayıda yılda (8760 saat) yaklaşık '
             '<span class="m">0,0027 · 8760 ≈ 24</span> yanlış alarm beklenir; böyle 1000 ölçüm izleniyorsa günde '
             'yaklaşık 65 yanlış alarm eder.</p>'),
            'Bu model basit olduğu için sınırlarını açıkça görürüz. Olağan davranışın dağılımı çan eğrisi değilse ya da gün '
            'içinde değişiyorsa (gündüz ve gece farklıysa) z puanı yanıltır. Saldırgan da olağan aralığın içinde kalan '
            '"yavaş ve sinsi" bir davranış seçebilir; yukarıdaki örnekte saatte 8 birimi (800 bağlantı) aşmayan bir etkinlik hiç alarm '
            'üretmez. Bu yüzden gerçek sistemler gün saati gibi bağlamı modele katar, birden çok öznitelikle çalışır ve '
            'modeli yeni veriyle düzenli olarak yeniler; verinin zamanla değişip modeli eskitmesine <em>kavram kayması</em> '
            'denir.',
            ('hata', '<p>Anormali kötü niyetli saymak. Bir yazılım güncellemesi, yeni bir kampanya ya da yoğun bir iş günü '
             'de olağandışıdır. Anormallik modeli "ne kadar alışılmadık" sorusunu yanıtlar, "ne kadar zararlı" sorusunu '
             'değil; bu iki soru arasındaki boşluğu analist ya da ikinci bir model kapatır.</p>'),
        ]),
        dict(baslik='Düşmanca örnekler ve dayanıklılık', govde=[
            'İkinci yön, modelin kendisinin saldırı hedefi olmasıdır. <em>Düşmanca örnek</em>, bir modelin kararını '
            'değiştirmek için girdide yapılan küçük ve özenle seçilmiş değişikliktir. Görüntülerde değişiklik göze '
            'görünmez olabilir; zararlı yazılım ya da e-posta gibi alanlarda ise girdi hâlâ işlevini koruyan geçerli bir '
            'dosya ya da ileti olmak zorundadır, bu da saldırganın hareket alanını daraltır. Savunmacı bunu şöyle sorar: '
            'bir girdiyi sınıf değiştirmeye zorlamak için ne kadar değişiklik gerekir? Bu sorunun cevabı modelin '
            '<em>dayanıklılığıdır</em>.',
            'Kavramı en açık biçimde doğrusal bir sınıflandırıcıda görürüz. Model <span class="m">s = w · x + b</span> '
            'puanını hesaplar; <span class="m">s &gt; 0</span> ise "zararlı" der. Her özniteliği en çok '
            '<span class="m">ε</span> kadar değiştirmeye izin veren bir sınır (L<sub>∞</sub> sınırı) altında puanı en çok '
            'düşüren değişiklik her öznitelikte ağırlığın ters işaretinde adım atmaktır; puan en çok '
            '<span class="m">ε · Σ|w<sub>j</sub>|</span> kadar değişir.',
            ('ornek', 'Karar sınırına olan uzaklık', '<p>Üç öznitelikli bir zararlı yazılım sınıflandırıcısı: '
             '<span class="m">w = (2, −1, 3)</span>, <span class="m">b = −4</span>. Bir dosyanın öznitelikleri '
             '<span class="m">x = (2, 1, 1)</span>. (Değerler temsilidir.)</p>'
             '<ol class="nt-steps">'
             '<li><strong>Puan.</strong> <span class="m">s = 2·2 + (−1)·1 + 3·1 − 4 = 2</span>; pozitif, dosya '
             '"zararlı" olarak işaretlenir.</li>'
             '<li><strong>En büyük etki.</strong> <span class="m">Σ|w<sub>j</sub>| = 2 + 1 + 3 = 6</span>. Her özniteliği '
             'en çok <span class="m">ε</span> kaydırınca puan en çok <span class="m">6ε</span> değişir.</li>'
             '<li><strong>Kararı çeviren en küçük ε.</strong> <span class="m">6ε = 2</span> ise '
             '<span class="m">ε = 1/3 ≈ 0,33</span>. Bu, örneğin karar sınırına L<sub>∞</sub> uzaklığıdır.</li>'
             '<li><strong>Doğrulama.</strong> <span class="m">ε = 0,5</span> için en kötü değişiklik '
             '<span class="m">x\' = (1,5; 1,5; 0,5)</span>: <span class="m">s = 3 − 1,5 + 1,5 − 4 = −1</span>. Karar '
             '"zararsız"a döner. <span class="m">ε = 1/3</span> için puan tam sıfır olur.</li></ol>'
             '<p>Burada savunmacı için ders şudur: örneğin sınıra uzaklığı <span class="m">0,33</span> ise, bu kadar küçük '
             'bir değişiklik kararı çevirebilir. Dayanıklılık, bu uzaklıkların veri kümesi boyunca ne kadar büyük '
             'olduğuyla ölçülür.</p>'),
            'Savunma yöntemlerinden biri <strong>düşmanca eğitimdir</strong>: eğitim sırasında modelin kendi zayıf noktasından '
            'üretilmiş değiştirilmiş örnekler, doğru etiketleriyle eğitim kümesine eklenir; model bu değişikliklere karşı '
            'kararlı olmayı öğrenir. Bedeli, daha uzun eğitim ve çoğu zaman temiz veride biraz düşük başarıdır. Bir '
            'savunmanın sağlam olduğunu söylemek için onu <em>uyum sağlayan</em> bir saldırganla sınamak gerekir; yalnızca '
            'bilinen bir saldırıya karşı sonuç göstermek yetmez.',
            ('hata', '<p>Test kümesindeki başarıyı dayanıklılık saymak. Temiz örneklerde %99 doğru olan bir model, her '
             'öznitelikte küçük bir kaydırmayla büyük ölçüde yanılabilir; yukarıdaki örnekte sınıra uzaklık yalnızca '
             '0,33\'tür. Dayanıklılık ayrı ölçülür: değiştirilmiş girdilerdeki başarı ya da sınıra uzaklık olarak '
             'raporlanır.</p>'),
        ]),
    ],
    ozet=[
        'Güvenlikte yapay zekânın ayırıcı özelliği düşmanca ortamdır: karşıda uyum sağlayan bir saldırgan olduğu için veri '
        'dağılımı sabit kalmaz ve model iki sınavdan geçer, olağan koşullar ve saldırgan karşısı.',
        'Saldırılar nadir olduğu için doğruluk yanıltır; alarmların güvenilirliğini temel oran, duyarlılık ve yanlış alarm '
        'oranı birlikte belirler (örnekte %99 duyarlılıkla kesinlik yalnızca %9 çıktı).',
        'İmza tabanlı tespit bilineni az yanlış alarmla yakalar, anormallik tabanlı tespit yeniyi yakalayabilir ama çok yanlış '
        'alarm verebilir; eşik bu takasın düğmesidir.',
        'Basit bir anormallik modeli olağan verinin ortalama ve standart sapmasından z puanı hesaplar; model olağan '
        'davranışın değiştiğini ve saldırganın sınırın altında kalabileceğini hesaba katmalıdır.',
        'Düşmanca örnekler modelin karar sınırına yakın girdileri hedef alır; dayanıklılık sınıra uzaklıkla ya da '
        'değiştirilmiş girdilerdeki başarıyla ölçülür, düşmanca eğitim bir savunmadır.',
    ],
    sorular=[
        ('Günde 100 000 bağlantı geçen bir ağda saldırı oranı %0,5, detektörün duyarlılığı %90 ve yanlış alarm oranı %2. '
         'Kaç alarm üretilir ve kesinlik nedir?',
         'Saldırı sayısı 500, DP = <span class="m">0,90 · 500 = 450</span>, YN = 50. Normal bağlantı 99 500; YP = '
         '<span class="m">0,02 · 99 500 = 1990</span>. Alarm sayısı <span class="m">450 + 1990 = 2440</span>. Kesinlik '
         '<span class="m">450 / 2440 ≈ 0,18</span>: alarmların yaklaşık %18\'i gerçek saldırı.'),
        ('Bir sunucunun olağan saatlik sayımı <span class="m">10, 12, 14, 12</span>. Yeni saatlerde 15 ve 17 geliyor. '
         '<span class="m">T = 3</span> eşiğiyle hangisi alarm verir?',
         '<span class="m">μ = 12</span>, <span class="m">Σ(x − μ)<sup>2</sup> = 8</span>, '
         '<span class="m">σ = √(8/4) = √2 ≈ 1,41</span>. 15 için <span class="m">z = 3 / 1,41 ≈ 2,12</span>: alarm yok. '
         '17 için <span class="m">z = 5 / 1,41 ≈ 3,54</span>: alarm verir.'),
        ('Doğrusal sınıflandırıcıda <span class="m">w = (1, −2, 2)</span>, <span class="m">b = −1</span>, '
         '<span class="m">x = (3, 1, 1)</span>. Puan nedir? Karar kaç ε değişiklikle çevrilebilir?',
         '<span class="m">s = 3 − 2 + 2 − 1 = 2</span>, pozitif. <span class="m">Σ|w<sub>j</sub>| = 1 + 2 + 2 = 5</span>. '
         'Kararı çevirmek için <span class="m">5ε ≥ 2</span> gerekir: <span class="m">ε = 0,4</span>. '
         '<span class="m">ε = 0,2</span> ile puan en çok <span class="m">2 − 1 = 1</span>\'e düşer, karar değişmez.'),
        ('Bir ekip "modelimiz %99,9 doğru" diyor; saldırı oranı %0,1. Bu sayıdan neden etkilenmemeliyiz?',
         'Her bağlantıya "normal" diyen model de aynı oranda doğrudur (%99,9); ama hiçbir saldırıyı yakalamaz '
         '(duyarlılık 0). Güvenilir bir değerlendirme için kesinlik, duyarlılık ve yanlış alarm oranı birlikte '
         'verilmelidir.'),
        ('Bir anormallik tespit sistemi eğitildiği ağda iyi çalışıyor, bir yıl sonra yanlış alarmlar artıyor. İki olası '
         'neden ve çare söyleyin.',
         'Birincisi kavram kayması: ağ davranışı değişti (yeni uygulamalar, çalışma saatleri), eski "olağan" artık '
         'olağan değil; çare, modeli yeni veriyle yeniden eğitmek ve kaymayı izlemek. İkincisi verinin '
         'toplanma biçiminin değişmesi (yeni bir algılayıcı, farklı bir kayıt biçimi); çare, öznitelik çıkarmayı '
         'düzeltip olağan davranışı yeniden ölçmektir.'),
        ('Analist her alarma 5 dakika ayırıyor ve günde 6 saat alarm incelemeye vakti var. Hangi alarm hacmine kadar tüm '
         'alarmlara bakabilir? Yukarıdaki %1 yanlış alarmlı detektör (10 980 alarm) için ne yapılabilir?',
         '6 saat = 360 dakika; <span class="m">360 / 5 = 72</span> alarm. 10 980 alarm bunun çok üstündedir. Çareler: '
         'yanlış alarm oranını düşürmek, alarmları puana göre sıralayıp yalnızca en üsttekilere bakmak, benzer alarmları '
         'birleştirmek ve düşük riskli olanları otomatik elemek.'),
    ],
    ileri=[
        'C. Chio ve D. Freeman, <em>Machine Learning and Security</em> (O\'Reilly, 2018): saldırı tespiti, zararlı yazılım ve '
        'oltalamada makine öğrenmesini kod örnekleriyle gösterir.',
        'R. Sommer ve V. Paxson, "Outside the Closed World: On Using Machine Learning for Network Intrusion Detection" '
        '(IEEE Symposium on Security and Privacy, 2010): anormallik tabanlı tespitin neden zor olduğunu ve yanlış alarm '
        'maliyetini tartışır.',
        'I. Goodfellow, J. Shlens ve C. Szegedy, "Explaining and Harnessing Adversarial Examples" (ICLR, 2015): '
        'düşmanca örneklerin doğrusal modellerle açıklanmasını anlatır.',
    ],
)
