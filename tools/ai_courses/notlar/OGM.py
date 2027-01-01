# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 12 ders notu, Olasılıksal Grafik Modeller: Bayes ağları ve çarpanlara ayırma, koşullu bağımsızlık ve d-ayrılma, saklı Markov modeli, çözümlü örnekler.',
    lead=('Bir hekim öksüren bir hastada kanser olasılığını düşünüyor. Hasta sigara içiyorsa olasılık artar; ama öksürük '
          'başka bir nedenle de açıklanabiliyorsa azalır. Böyle bir akıl yürütmede onlarca belirsiz değişken birbirine '
          'bağlıdır ve hepsinin ortak olasılığını tek bir tabloda tutmak olanaksızdır. Olasılıksal grafik modeller bu tabloyu '
          'bir çizgeyle küçük parçalara böler ve kanıt geldikçe olasılıkları tutarlı biçimde günceller. Bu not dersi '
          'tanıtır ve üç çekirdek fikrini elle hesaplanabilen küçük örneklerle gösterir.'),
    ciktilar=[
        ('Çarpanlara ayırma', 'Bir Bayes ağının koşullu olasılık tablolarından bir değişken atamasının ortak olasılığını '
                              'hesaplamak ve ağın tablodan kaç sayı tasarruf ettirdiğini saymak.'),
        ('Çıkarım', 'Gözlenen kanıt altında bir değişkenin sonsal olasılığını Bayes kuralı ve toplama ile elle hesaplamak.'),
        ('Bağımsızlık', 'Zincir, çatal ve çarpışma yapılarında koşullu bağımsızlığı çizgeden okumak; açıklayarak '
                        'elemeyi sayılarla göstermek.'),
        ('Dizi modelleri', 'Saklı Markov modelinde ileri algoritmasıyla gözlem dizisinin olasılığını ve Viterbi ile en '
                           'olası durum dizisini bulmak.'),
        ('Dersin yeri', 'Olasılıksal grafik modelleri olasılık ve istatistikten, makine öğrenmesinden, üretken '
                        'modellerden ve uzman sistemlerden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Üç ikili (doğru/yanlış) değişkenin ortak dağılımı sekiz olasılıkla, <span class="m">n</span> değişkeninki '
        '<span class="m">2<sup>n</sup></span> olasılıkla verilir. Yirmi değişken bir milyonu aşkın sayı demektir; otuz '
        'değişkende bu sayı bir milyarı geçer. Üstelik bu sayıları verilerden güvenle kestirmek de olanaksızdır. Ders, bu '
        'duvarı aşmanın yolunu öğretir: değişkenlerin çoğu birbirini <em>doğrudan</em> etkilemez, öyleyse '
        'dağılım yalnızca doğrudan ilişkileri tutan küçük çarpanların çarpımı olarak yazılabilir.',
        'Dersin sorusu iki parçalıdır. Birincisi <em>modelleme</em>: bilgimizi bir çizgeye ve çizgenin her düğümü için '
        'küçük bir olasılık tablosuna nasıl dökeriz? İkincisi <em>çıkarım</em>: bazı değişkenler gözlenince, '
        'gözlenmeyenlerin olasılığı ne olur? Makine öğrenmesi çoğunlukla "girdiyi ver, çıktıyı tahmin et" biçiminde tek '
        'yönlü bir soru sorar. Burada ise model kurulduktan sonra herhangi bir değişken sorgulanabilir: belirtiden '
        'hastalığı da, hastalıktan belirtiyi de çıkarabiliriz.',
        ('h3', 'Üç temel gösterim'),
        '<strong>Bayes ağı</strong> yönlü ve döngüsüz bir çizgedir; her düğümün ebeveynlerine koşullu bir olasılık '
        'tablosu vardır ve ok çoğu zaman "etkiler" diye okunur. <strong>Markov ağı</strong> yönsüzdür; komşu '
        'değişkenler arasındaki uyumu potansiyel fonksiyonlarıyla ölçer ve piksel gibi yönü olmayan ilişkiler için uygundur. '
        '<strong>Saklı Markov modeli</strong> zaman içinde ilerleyen, gözlenmeyen bir durum zinciri ve her durumdan çıkan bir '
        'gözlemden oluşur; konuşma tanıma ve dizi etiketlemenin temelidir. Aşağıdaki çekirdek bölümlerin ilk ikisi Bayes '
        'ağını, üçüncüsü saklı Markov modelini ele alır; Markov ağları ile çıkarımın ve öğrenmenin ayrıntıları dersin '
        'sonraki haftalarındadır.',
    ],
    cekirdek=[
        dict(baslik='Çarpanlara ayırma ve Bayes ağları', govde=[
            'Olasılığın çarpım kuralı her ortak dağılımı koşullu olasılıkların çarpımına çevirir: '
            '<span class="m">P(A, B, C) = P(A) · P(B | A) · P(C | A, B)</span>. Bu her zaman doğrudur ve kendi başına bir '
            'tasarruf getirmez. Tasarruf, koşullardan bazılarının gereksiz olduğu bilgisinden gelir. Bayes ağı bu bilgiyi '
            'okla gösterir: her değişken yalnız <strong>ebeveynlerine</strong> koşullanır.',
            ('tanim', 'Bayes ağında çarpanlara ayırma', '<span class="m">P(X<sub>1</sub>, …, X<sub>n</sub>) = '
             'Π P(X<sub>i</sub> | Ebeveyn(X<sub>i</sub>))</span>; <span class="m">Π</span> çarpım işaretidir. Her düğümün koşullu olasılık tablosu (KOT) '
             'ebeveynlerinin her değer birleşimi için bir olasılık dağılımı içerir; satırlar 1\'e toplanır.'),
            ('ornek', 'Sigara, kanser ve öksürük', '<p>Zincir biçiminde bir ağ: Sigara (S) → Kanser (C) → Öksürük (K), hepsi '
             'ikili; <span class="m">¬S</span>, "S değil" demektir. KOT değerleri (değerler temsilidir): <span class="m">P(S) = 0,3</span>; '
             '<span class="m">P(C | S) = 0,10</span>, <span class="m">P(C | ¬S) = 0,02</span>; '
             '<span class="m">P(K | C) = 0,8</span>, <span class="m">P(K | ¬C) = 0,1</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortak olasılık.</strong> Sigara içen, kanserli, öksüren biri: '
             '<span class="m">P(S, C, K) = 0,3 · 0,10 · 0,8 = 0,024</span>.</li>'
             '<li><strong>Tablo tasarrufu.</strong> Tam ortak tablo <span class="m">2<sup>3</sup> − 1 = 7</span> bağımsız '
             'sayı ister (toplam 1 olduğundan sonuncusu hesaplanır); ağ yalnızca <span class="m">1 + 2 + 2 = 5</span> sayı ister. Zincir 20 değişkense fark '
             '<span class="m">2<sup>20</sup> − 1 = 1 048 575</span> sayıya karşı <span class="m">1 + 2 · 19 = 39</span> '
             'sayıdır.</li>'
             '<li><strong>Kanser olasılığı.</strong> <span class="m">P(C) = 0,3 · 0,10 + 0,7 · 0,02 = 0,044</span>.</li>'
             '<li><strong>Öksürük olasılığı.</strong> <span class="m">P(K) = 0,044 · 0,8 + 0,956 · 0,1 = 0,0352 + 0,0956 '
             '= 0,1308</span>.</li>'
             '<li><strong>Kanıt: hasta öksürüyor.</strong> Bayes kuralıyla '
             '<span class="m">P(C | K) = P(C) · P(K | C) / P(K) = 0,0352 / 0,1308 ≈ 0,269</span>.</li>'
             '<li><strong>Bir kanıt daha: hasta sigara içiyor.</strong> Kanser bilinince öksürük sigaradan bağımsızdır, '
             'bu yüzden <span class="m">P(C | S, K) = 0,10 · 0,8 / (0,10 · 0,8 + 0,90 · 0,1) = 0,08 / 0,17 ≈ 0,471</span>.</li>'
             '</ol>'
             '<p>Öksürük gözlenince kanser olasılığı 0,044\'ten 0,269\'a, sigara da öğrenilince 0,471\'e çıktı. Bu hesabın '
             'adı <em>çıkarım</em>dır: ağın çarpanlarını kullanıp kanıta koşullu bir olasılığı bulmak.</p>'),
            'Burada yaptığımız işlem, ortak dağılımın gözlenmeyen değişkenler üzerinden toplanmasıdır (marjinalleştirme). '
            'Dört ya da beş değişkende bunu kaba kuvvetle yapabiliriz. Otuz değişkende toplam bir milyardan çok terimdir; '
            '<em>değişken eleme</em> gibi yöntemler toplamları çarpanların arasına dağıtarak aynı sonucu çok daha az işlemle '
            'bulur. Genel çizgelerde kesin çıkarım yine de NP-zordur, yani her durumda hızlı çalışan bir '
            'yöntem bilinmez; bu yüzden dersin ortasında sonucu yaklaşık olarak bulan örnekleme ve değişimsel yöntemler '
            'gelir.',
            ('hata', '<p>KOT\'u satır toplamı 1 olmadan doldurmak. Yukarıdaki örnekte <span class="m">P(C | S) = 0,10</span> '
             'yazdıysak <span class="m">P(¬C | S) = 0,90</span> kendiliğinden belirlenir; ikisini bağımsız bilgi gibi '
             'yazmak tabloyu tutarsız yapar. Ayrıca her ebeveyn değer birleşimi için ayrı bir satır gerekir: iki ikili '
             'ebeveyni olan bir düğümün tablosunda 4 satır vardır.</p>'),
        ]),
        dict(baslik='Koşullu bağımsızlık ve d-ayrılma', govde=[
            'Çizgenin asıl gücü bağımsızlıkları <em>okutmasıdır</em>. <strong>X ve Y, Z verilince bağımsızdır</strong> '
            'demek, Z biliniyorsa Y\'yi öğrenmenin X hakkında yeni bir şey söylemediği anlamına gelir. Bayes ağında bunu '
            'rakam hesaplamadan, yollara bakarak <strong>d-ayrılma</strong> (d-separation) kuralıyla belirleriz. İki '
            'düğüm arasındaki bir yolu üç kalıp oluşturur:',
            ('tablo', ['Yapı', 'Çizge', 'Z bilinmiyorsa', 'Z bilinirse'],
             [['Zincir', 'X → Z → Y', 'yol açık, X ile Y bağımlı', 'yol kapanır, X ile Y bağımsız'],
              ['Çatal', 'X ← Z → Y', 'yol açık, X ile Y bağımlı', 'yol kapanır, X ile Y bağımsız'],
              ['Çarpışma', 'X → Z ← Y', 'yol kapalı, X ile Y bağımsız',
               'yol açılır (Z ya da soyundan biri bilinirse), X ile Y bağımlı']]),
            'Bir yol, üzerindeki düğümlerden biri bile onu kapatıyorsa kapalıdır. İki düğüm arasındaki bütün yollar '
            'kapalıysa bu iki düğüm d-ayrılmıştır, yani bağımsızdır.',
            'Önceki bölümdeki zincirde Kanser bilinirse Sigara ile Öksürük bağımsız olur: Kanser durumu belli olunca '
            'sigaradan öksürüğe giden tek yol kapanır. Şaşırtıcı olan çarpışmadır: iki neden, ortak sonuçları '
            'gözlenmedikçe birbirinden habersizdir, ama sonuç gözlenince birbirine bağlanır.',
            ('ornek', 'Yağmur, fıskiye ve ıslak çim', '<p>Çarpışma ağı: Yağmur (Y) → Islak çim (Ç) ← Fıskiye (F). '
             'KOT değerleri (değerler temsilidir): <span class="m">P(Y) = 0,2</span>, <span class="m">P(F) = 0,1</span>; '
             '<span class="m">P(Ç | Y, F) = 0,99</span>, <span class="m">P(Ç | Y, ¬F) = 0,90</span>, '
             '<span class="m">P(Ç | ¬Y, F) = 0,80</span>, <span class="m">P(Ç | ¬Y, ¬F) = 0,05</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kanıt yokken.</strong> Y ile F bağımsızdır: <span class="m">P(Y | F) = P(Y) = 0,2</span>.</li>'
             '<li><strong>Dört ortak olasılık (Ç doğru).</strong> '
             '<span class="m">P(Y, F, Ç) = 0,2 · 0,1 · 0,99 = 0,0198</span>; '
             '<span class="m">P(Y, ¬F, Ç) = 0,2 · 0,9 · 0,90 = 0,162</span>; '
             '<span class="m">P(¬Y, F, Ç) = 0,8 · 0,1 · 0,80 = 0,064</span>; '
             '<span class="m">P(¬Y, ¬F, Ç) = 0,8 · 0,9 · 0,05 = 0,036</span>. '
             'Toplamları <span class="m">P(Ç) = 0,2818</span>.</li>'
             '<li><strong>Çim ıslak.</strong> <span class="m">P(Y | Ç) = (0,0198 + 0,162) / 0,2818 ≈ 0,645</span>. '
             'Yağmur olasılığı 0,2\'den 0,645\'e çıktı.</li>'
             '<li><strong>Fıskiyenin açık olduğunu da öğrendik.</strong> '
             '<span class="m">P(Y | Ç, F) = 0,0198 / (0,0198 + 0,064) = 0,0198 / 0,0838 ≈ 0,236</span>. Yağmur olasılığı '
             '0,645\'ten 0,236\'ya düştü; çimin ıslaklığını fıskiye açıklıyor.</li>'
             '<li><strong>Bağımlılığın kanıtı.</strong> Ç bilinirken '
             '<span class="m">P(Y, F | Ç) = 0,0198 / 0,2818 ≈ 0,070</span>. Öte yandan '
             '<span class="m">P(F | Ç) = 0,0838 / 0,2818 ≈ 0,297</span> olduğundan '
             '<span class="m">P(Y | Ç) · P(F | Ç) ≈ 0,645 · 0,297 ≈ 0,192</span>. İkisi eşit değil, yani Y ile F artık '
             'bağımsız değil.</li></ol>'
             '<p>Bu olaya <em>açıklayarak eleme</em> (explaining away) denir: aynı sonucu açıklayan iki nedenden biri '
             'doğrulanınca öteki daha az olası hâle gelir.</p>'),
            'Pratik değeri büyüktür. Bir çıkarım algoritması çizgeden hangi değişkenlerin sorguyla ilgisiz olduğunu '
            'okuyup onları hesaptan atabilir. Modelleyen için ise bağımsızlık bir varsayımdır: iki düğümü okla '
            'bağlamamak "doğrudan bağımlı değil" demektir ve bu yanlışsa model hatalı sonuçlar üretir.',
            ('hata', '<p>"Bağlı olmayan değişkenler her zaman bağımsızdır" ya da "bağımsız değişkenler hiçbir '
             'koşulda bağımlı olamaz" sanmak. Yukarıdaki örnekte Y ve F kanıt yokken bağımsızdır, Ç gözlenince bağımlı '
             'olur. Bağımsızlık gözlenen kümeye göre değişir; bu yüzden "bağımsız" yerine "Z verilince bağımsız" '
             'demek gerekir.</p>'),
        ]),
        dict(baslik='Saklı Markov modeli: ileri algoritması ve Viterbi', govde=[
            'Birçok problemde ilgilendiğimiz süreç doğrudan gözlenmez, yalnız ondan çıkan işaretler gözlenir. Konuşma '
            'tanımada söylenen sözcük gizlidir, ses gözlenir; hava durumu gizlidir, dışarıdaki insanların şemsiye taşıması '
            'gözlenir. <strong>Saklı Markov modeli</strong> (HMM) iki varsayımla kurulur: gizli durum zinciri Markov\'dur, '
            'yani sonraki durum yalnız şimdiki duruma bağlıdır; her gözlem yalnız o andaki gizli durumdan üretilir.',
            ('tanim', 'HMM\'nin üç parçası', '<p><strong>Başlangıç</strong> <span class="m">π</span> (ilk durumun dağılımı), '
             '<strong>geçiş</strong> <span class="m">A<sub>ij</sub> = P(durum j | önceki durum i)</span> ve '
             '<strong>yayılım</strong> <span class="m">B<sub>j</sub>(o) = P(gözlem o | durum j)</span>. Bir durum ve '
             'gözlem dizisinin olasılığı bu çarpanların çarpımıdır.</p>'),
            ('ornek', 'Şemsiye gözlemlerinden havayı kestirmek', '<p>İki gizli durum: Yağmurlu (Y), Güneşli (G). '
             'Gözlem: bir kişinin şemsiye taşıması (Ş) ya da taşımaması (¬Ş). Değerler temsilidir. '
             '<span class="m">π = (0,5; 0,5)</span>; geçiş: <span class="m">P(Y→Y) = 0,7</span>, '
             '<span class="m">P(Y→G) = 0,3</span>, <span class="m">P(G→Y) = 0,4</span>, '
             '<span class="m">P(G→G) = 0,6</span>; yayılım: <span class="m">P(Ş | Y) = 0,9</span>, '
             '<span class="m">P(Ş | G) = 0,2</span>. Üç gün boyunca gözlenen dizi: Ş, Ş, ¬Ş '
             '(şemsiyeli, şemsiyeli, şemsiyesiz).</p>'
             '<ol class="nt-steps">'
             '<li><strong>İleri algoritması, 1. gün.</strong> <span class="m">α<sub>t</sub>(j)</span>, ilk t günün '
             'gözlemlerinin görülmesi ve t. günün durumunun j olmasının ortak olasılığıdır. <span class="m">α<sub>1</sub>(Y) = 0,5 · 0,9 = 0,45</span>; '
             '<span class="m">α<sub>1</sub>(G) = 0,5 · 0,2 = 0,10</span>.</li>'
             '<li><strong>2. gün.</strong> <span class="m">α<sub>2</sub>(j) = [Σ<sub>i</sub> α<sub>1</sub>(i) A<sub>ij</sub>] '
             '· B<sub>j</sub>(Ş)</span>. '
             '<span class="m">α<sub>2</sub>(Y) = (0,45 · 0,7 + 0,10 · 0,4) · 0,9 = 0,355 · 0,9 = 0,3195</span>; '
             '<span class="m">α<sub>2</sub>(G) = (0,45 · 0,3 + 0,10 · 0,6) · 0,2 = 0,195 · 0,2 = 0,039</span>.</li>'
             '<li><strong>3. gün (şemsiyesiz).</strong> '
             '<span class="m">α<sub>3</sub>(Y) = (0,3195 · 0,7 + 0,039 · 0,4) · 0,1 = 0,23925 · 0,1 = 0,023925</span>; '
             '<span class="m">α<sub>3</sub>(G) = (0,3195 · 0,3 + 0,039 · 0,6) · 0,8 = 0,11925 · 0,8 = 0,0954</span>.</li>'
             '<li><strong>Dizinin olasılığı.</strong> <span class="m">P(Ş, Ş, ¬Ş) = 0,023925 + 0,0954 = 0,119325</span>. '
             'Son günün sonsalı: <span class="m">P(G | gözlemler) = 0,0954 / 0,119325 ≈ 0,80</span>.</li>'
             '<li><strong>Viterbi.</strong> Toplam yerine en büyüğü alınır; <span class="m">δ<sub>t</sub>(j)</span>, t. günde j '
             'durumunda biten en olası dizinin olasılığıdır. '
             '<span class="m">δ<sub>1</sub> = (0,45; 0,10)</span>. '
             '<span class="m">δ<sub>2</sub>(Y) = max(0,45 · 0,7; 0,10 · 0,4) · 0,9 = 0,315 · 0,9 = 0,2835</span> (önceki Y); '
             '<span class="m">δ<sub>2</sub>(G) = max(0,45 · 0,3; 0,10 · 0,6) · 0,2 = 0,135 · 0,2 = 0,027</span> '
             '(önceki Y). <span class="m">δ<sub>3</sub>(Y) = max(0,2835 · 0,7; 0,027 · 0,4) · 0,1 = 0,019845</span>; '
             '<span class="m">δ<sub>3</sub>(G) = max(0,2835 · 0,3; 0,027 · 0,6) · 0,8 = 0,08505 · 0,8 = 0,06804</span> '
             '(önceki Y).</li>'
             '<li><strong>Geri izleme.</strong> En büyük değer <span class="m">δ<sub>3</sub>(G) = 0,06804</span>; '
             'işaretçiler geriye doğru Y, Y verir. En olası dizi <strong>Yağmurlu, Yağmurlu, Güneşli</strong>. Kontrol: '
             '<span class="m">0,5 · 0,9 · 0,7 · 0,9 · 0,3 · 0,8 = 0,06804</span>.</li></ol>'
             '<p>Üç gün ve iki durumda toplam <span class="m">2<sup>3</sup> = 8</span> olası durum dizisi var; bunları '
             'tek tek yazmak mümkün. 100 gün olsaydı <span class="m">2<sup>100</sup></span> dizi olurdu. İleri algoritması '
             've Viterbi ise gün başına yalnız <span class="m">N<sup>2</sup></span> işlem yaptığından '
             '<span class="m">T · N<sup>2</sup></span> işlemle biter (T gün sayısı, N durum sayısı): dinamik programlama bu hesabı yönetilebilir yapar.</p>'),
            'İleri algoritması gözlem dizisinin olasılığını verir ve modeller arasında seçim yapmak için kullanılır '
            '(hangi sözcüğün HMM\'si bu sesi daha olası kılıyor?). Viterbi en olası gizli diziyi bulur (hangi sözcük dizisi '
            'söylendi?). Parametreler bilinmiyorsa Baum-Welch algoritması bunları gözlem dizilerinden kestirir; bu, '
            'gizli durumların olasılığını hesaplayıp parametreleri buna göre güncelleyen ve iki adımı yineleyen EM '
            'algoritmasının özel hâlidir. Koşullu rastgele alanlar (CRF) dizi etiketlemede benzer bir yapı kullanır, ama '
            'HMM\'den farklı olarak durumların olasılığını doğrudan gözlemler verilmişken modeller.',
            ('hata', '<p>Viterbi\'nin yolunu, her adımda ayrı ayrı en olası durumun dizisi sanmak. Her günün sonsal '
             'olasılığını ayrı ayrı hesaplayıp en büyüğünü seçmek, bütün diziyi birlikte en olası kılan diziyi vermeyebilir; '
             'çünkü geçişler yolun tutarlılığını da hesaba katar. Viterbi bu yüzden toplam yerine en büyüğü '
             'taşır ve işaretçilerle geriye doğru yolu kurar.</p>'),
        ]),
    ],
    ozet=[
        'Olasılıksal grafik modeller ortak dağılımı çizgeyle küçük çarpanlara böler; Bayes ağında her düğüm yalnız '
        'ebeveynlerine koşullanır ve <span class="m">n</span> ikili değişken için <span class="m">2<sup>n</sup> − 1</span> '
        'yerine çoğu zaman çok daha az sayı gerekir.',
        'Çıkarım, kanıt gözlenince gözlenmeyen değişkenlerin koşullu olasılığını ortak dağılımı toplayarak ve Bayes '
        'kuralıyla bulmaktır; genel çizgelerde kesin çıkarım NP-zordur.',
        'Bağımsızlık çizgeden okunur: zincir ve çatalda ortadaki düğüm bilinirse yol kapanır, çarpışmada ise bilinirse '
        'yol açılır ve açıklayarak eleme doğar.',
        'Bayes ağı yönlü, Markov ağı yönsüzdür; Markov ağları komşu pikseller gibi yönü olmayan ilişkileri potansiyel '
        'fonksiyonlarıyla gösterir.',
        'Saklı Markov modelinde ileri algoritması gözlem dizisinin olasılığını, Viterbi en olası gizli diziyi '
        '<span class="m">T · N<sup>2</sup></span> işlemle bulur.',
    ],
    sorular=[
        ('A → C ← B ve C → D ağında hepsi ikili değişken. Tam ortak tablo kaç bağımsız sayı ister, ağın KOT\'ları kaç '
         'sayı ister?',
         'Tam tablo <span class="m">2<sup>4</sup> − 1 = 15</span> sayı. Ağda A için 1, B için 1, C için ebeveyn '
         'birleşimi başına 1, yani 4, D için 2 sayı gerekir: <span class="m">1 + 1 + 4 + 2 = 8</span>.'),
        ('Sigara-kanser-öksürük zincirinde (<span class="m">P(S) = 0,3</span>, <span class="m">P(C | S) = 0,10</span>, '
         '<span class="m">P(C | ¬S) = 0,02</span>, <span class="m">P(K | C) = 0,8</span>, '
         '<span class="m">P(K | ¬C) = 0,1</span>) sigara içmeyen, kanserli olmayan, öksüren birinin ortak olasılığı nedir?',
         '<span class="m">P(¬S, ¬C, K) = P(¬S) · P(¬C | ¬S) · P(K | ¬C) = 0,7 · 0,98 · 0,1 = 0,0686</span>.'),
        ('Aynı zincirde hastanın öksürdüğünü biliyoruz. Sigara içme olasılığı <span class="m">P(S | K)</span> kaçtır? '
         'İpucu: <span class="m">P(K | S)</span>\'yi önce bulun.',
         '<span class="m">P(K | S) = 0,10 · 0,8 + 0,90 · 0,1 = 0,17</span>. '
         '<span class="m">P(S, K) = 0,3 · 0,17 = 0,051</span>, <span class="m">P(K) = 0,1308</span>; '
         '<span class="m">P(S | K) = 0,051 / 0,1308 ≈ 0,39</span>. Öksürük, sigara olasılığını 0,3\'ten 0,39\'a '
         'çıkarır.'),
        ('Yağmur-fıskiye ağında çim ıslak. O gün yağmur yağmamış ve fıskiye çalışmamış olma olasılığı, yani '
         '<span class="m">P(¬Y, ¬F | Ç)</span> kaçtır? Bu sayı neyi gösterir?',
         '<span class="m">P(¬Y, ¬F, Ç) = 0,8 · 0,9 · 0,05 = 0,036</span> ve <span class="m">P(Ç) = 0,2818</span>; '
         'oran <span class="m">0,036 / 0,2818 ≈ 0,13</span>. Islaklığın yaklaşık %87\'si yağmur ya da fıskiyeyle '
         'açıklanır; kalan pay, modelin "başka nedenler" için bıraktığı 0,05\'lik sızıntıdır.'),
        ('Aynı HMM\'de (<span class="m">π = (0,5; 0,5)</span>, geçiş ve yayılım değerleri örnektekiyle aynı) iki günlük '
         'dizi Ş, ¬Ş (şemsiyeli, ardından şemsiyesiz) için ileri algoritmasıyla dizinin olasılığını bulun.',
         '<span class="m">α<sub>1</sub> = (0,45; 0,10)</span>. '
         '<span class="m">α<sub>2</sub>(Y) = (0,45 · 0,7 + 0,10 · 0,4) · 0,1 = 0,355 · 0,1 = 0,0355</span>; '
         '<span class="m">α<sub>2</sub>(G) = (0,45 · 0,3 + 0,10 · 0,6) · 0,8 = 0,195 · 0,8 = 0,156</span>. '
         'Toplam <span class="m">0,0355 + 0,156 = 0,1915</span>.'),
        ('Bir görüntüdeki komşu piksellerin etiket uyumunu modellemek için Bayes ağı mı Markov ağı mı daha uygundur? '
         'Neden?',
         'Markov ağı. Komşu pikseller arasındaki ilişkinin doğal bir yönü yoktur ("A, B\'yi etkiler" demek yapay '
         'kalır); yönsüz bir çizge ve uyumu ölçen potansiyel fonksiyonlar bu durumu daha doğru anlatır. Görüntü bölütlemede '
         'kullanılan Markov rastgele alanı (MRF), Markov ağının öteki adıdır.'),
    ],
    ileri=[
        'D. Koller ve N. Friedman, <em>Probabilistic Graphical Models: Principles and Techniques</em> (2009): alanın '
        'kapsamlı ders kitabı; Bayes ağları, d-ayrılma, çıkarım ve öğrenmeyi ayrıntılı işler.',
        'J. Pearl, <em>Probabilistic Reasoning in Intelligent Systems</em> (1988): Bayes ağlarını yapay zekâya taşıyan '
        'kaynak eser; inanç yayılımını ayrıntılı anlatır.',
        'L. R. Rabiner, "A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition" '
        '(<em>Proceedings of the IEEE</em>, 1989): ileri algoritmasını, Viterbi\'yi ve Baum-Welch\'i adım adım anlatan '
        'öğretici makale.',
    ],
)
