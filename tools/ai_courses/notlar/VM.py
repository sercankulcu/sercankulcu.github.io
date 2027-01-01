# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 25 ders notu, Veri Madenciliği: Apriori ile destek, güven ve kaldıraç, k-ortalamalar kümelemesi, ön işleme ve aykırı değer, çözümlü örnekler.',
    lead=('Bir market, bir yılın kasa fişlerini saklıyor ve kimsenin sormadığı bir soruyu soruyor: hangi ürünler sepete birlikte '
          'giriyor? Önceden bir hipotez yok; cevap verinin içinde, yalnızca bulunmayı bekliyor. Veri madenciliği bu tür '
          'keşfin dersidir: sık görülen ürün kümelerini saymak, benzer kayıtları gruplamak, çoğunluğa benzemeyenleri '
          'ayıklamak ve bulunanlardan hangisinin gerçekten işe yaradığını ayırt etmek. Bu not dersi tanıtır ve üç çekirdek '
          'fikrini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Keşif problemi', 'Bir veri madenciliği işini bilgi keşfi adımlarına bölmek; tahmin ile keşif arasındaki farkı '
                           'örnekle anlatmak.'),
        ('Birliktelik kuralları', 'Küçük bir sepet verisinde Apriori ile sık öğe kümelerini bulmak; kuralların destek, '
                                  'güven ve kaldıraç değerlerini hesaplamak.'),
        ('Kümeleme', 'k-ortalamalar algoritmasının iki adımını elle uygulamak ve başlangıç seçiminin sonucu nasıl '
                     'değiştirdiğini göstermek.'),
        ('Ön işleme', 'Öznitelikleri min-maks ile ölçeklemek ve ölçeklemenin uzaklığı nasıl değiştirdiğini göstermek; '
                      'aykırı değeri çeyrekler açıklığıyla bulmak.'),
        ('Dersin yeri', 'Veri madenciliğini makine öğrenmesi, veri bilimi, büyük veri ve istatistikten ayıran noktaları '
                        'söylemek.'),
    ],
    giris=[
        'Makine öğrenmesinde soru çoğunlukla "yeni bir örnekte etiket ne olacak?" biçimindedir ve başarı, modelin hiç '
        'görmediği veride ölçülür. Veri madenciliğinde ise eldeki verinin kendisi merak konusudur: <em>bu veride hangi '
        'düzenlilikler var?</em> Bu yüzden iki ders aynı algoritmaları (kümeleme, karar ağacı) sık sık paylaşır, ama '
        'çıktıyı farklı okur. Biri tahmin ister, öteki bulunan örüntüyü bir insana anlatmak ister.',
        'Keşfin kendine özgü bir tehlikesi vardır: yeterince çok şey aranırsa tesadüfler de örüntü gibi görünür. Bu '
        'yüzden dersin gündeminde yalnızca bulmak yok, bulunanı <em>ölçmek</em> de var. Kural için destek, güven ve '
        'kaldıraç; küme için kümeler içi kareler toplamı; aykırılık için eşik kuralları. Bu ölçütlerin hiçbiri tek başına '
        '"bu bilgi değerlidir" demez; son söz, süreci anlatan <em>bilgi keşfi</em> (KDD) zincirinin son halkasında, alanı '
        'bilen insandadır.',
        ('h3', 'Veri bilgiye nasıl dönüşür'),
        'Süreç beş adımdır: ilgili veriyi seçmek, temizlemek (ön işleme), uygun biçime dönüştürmek, algoritmayı çalıştırmak '
        '(asıl madencilik) ve çıkan örüntüyü yorumlamak. Pratikte zamanın büyük kısmı ilk üç adımda geçer. Üçüncü çekirdek '
        'bölüm bunun neden öyle olduğunu gösterecek: algoritma aynı kalsa bile verinin ölçeği sonucu değiştirir.',
    ],
    cekirdek=[
        dict(baslik='Sık öğe kümeleri ve birliktelik kuralları', govde=[
            'Bir <em>işlem</em> (sepet) bir öğe kümesidir. Amaç, çok sayıda işlemde sık birlikte görülen öğe kümelerini '
            'bulmak ve bunlardan "X varsa Y de var" biçiminde kurallar çıkarmaktır. Üç sayı yeterlidir.',
            ('tanim', 'Destek, güven, kaldıraç', '<p><span class="m">destek(X) = X\'i içeren işlem sayısı / toplam işlem '
             'sayısı</span>. Kural <span class="m">X → Y</span> için: <span class="m">güven = destek(X ∪ Y) / destek(X)</span>, '
             'yani X\'i alanların kaçta kaçı Y\'yi de alıyor. Burada <span class="m">X ∪ Y</span>, iki kümenin bütün '
             'öğelerini birden içeren sepetler demektir. <span class="m">kaldıraç = güven / destek(Y)</span>: '
             'birlikteliğin, bağımsızlık durumuna göre kaç kat sık olduğu. Kaldıraç 1\'e yakınsa X ile Y arasında bir ilişki '
             'yoktur; 1\'den küçükse ürünler birlikte beklenenden seyrek görülür.</p>'),
            'Kaba kuvvetle her öğe kümesini saymak olanaksızdır: <span class="m">m</span> öğeden '
            '<span class="m">2<sup>m</sup> − 1</span> boş olmayan küme türer. <strong>Apriori</strong> bunu tek bir '
            'gözlemle budar: <em>sık bir kümenin her alt kümesi de sıktır</em>. Öyleyse bir kümenin bir alt kümesi seyrekse '
            'kendisi de seyrektir ve sayılmasına gerek kalmaz.',
            ('ornek', 'Sekiz fişlik market sepeti', '<p>Sekiz işlem: '
             'T1 {makarna, sos, peynir}; T2 {makarna, sos}; T3 {makarna, ekmek}; T4 {sos, peynir}; '
             'T5 {makarna, sos, ekmek}; T6 {ekmek, süt}; T7 {makarna, sos, süt}; T8 {ekmek, süt, peynir}. '
             'En küçük destek sayısı 2 (yani 2/8 = 0,25).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tek öğeler.</strong> makarna 5, sos 5, ekmek 4, peynir 3, süt 3. Hepsi ≥ 2, hepsi sık.</li>'
             '<li><strong>Aday ikililer.</strong> 5 öğeden <span class="m">C(5,2) = 5·4/2 = 10</span> aday. Sayılar: '
             'makarna-sos 4; ekmek-makarna 2; ekmek-süt 2; peynir-sos 2; ekmek-peynir 1; ekmek-sos 1; makarna-peynir 1; '
             'makarna-süt 1; peynir-süt 1; sos-süt 1. Sık olanlar dört tanedir.</li>'
             '<li><strong>Aday üçlüler.</strong> Örneğin {ekmek, makarna, süt}: alt kümesi {makarna, süt} seyrek '
             '(1), budanır, sayılmaz. {makarna, sos, ekmek} de {sos, ekmek} yüzünden elenir. Hiçbir üçlü '
             'budamadan kurtulmaz; algoritma durur.</li>'
             '<li><strong>Kurallar.</strong> En küçük güven 0,6 olsun. Kaldıraç için '
             'destek(makarna) = 5/8, destek(sos) = 5/8, destek(ekmek) = 4/8, destek(süt) = destek(peynir) = 3/8.</li></ol>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Kural</th><th>Destek</th><th>Güven</th>'
             '<th>Kaldıraç</th></tr></thead><tbody>'
             '<tr><td>makarna → sos</td><td>4/8 = 0,50</td><td>4/5 = 0,80</td><td>0,80 / 0,625 = 1,28</td></tr>'
             '<tr><td>sos → makarna</td><td>0,50</td><td>4/5 = 0,80</td><td>1,28</td></tr>'
             '<tr><td>süt → ekmek</td><td>2/8 = 0,25</td><td>2/3 ≈ 0,67</td><td>0,67 / 0,50 ≈ 1,33</td></tr>'
             '<tr><td>peynir → sos</td><td>0,25</td><td>2/3 ≈ 0,67</td><td>0,67 / 0,625 ≈ 1,07</td></tr>'
             '</tbody></table></div>'
             '<p>Makarna ile sos gerçekten birlikte seçiliyor (kaldıraç 1,28). Peynir → sos kuralı güvenli görünür ama '
             'kaldıracı 1\'e yakın: sos zaten sepetlerin %62,5\'inde var, peynir bu oranı pek değiştirmiyor.</p>'),
            ('hata', '<p>Yalnızca güvene bakmak. Yukarıda ekmek → makarna kuralının güveni 2/4 = 0,50 gibi orta bir değerdir, '
             'ama kaldıracı <span class="m">0,50 / 0,625 = 0,8</span>: ekmek alanlar makarnayı, rastgele bir müşteriden '
             '<em>daha seyrek</em> alıyor. Hedef öğe çok yaygınsa neredeyse her kural yüksek güven alır; ilginçliği kaldıraç '
             'gibi bir ölçüt ayırt eder. Üstelik ilişki kuruyor olmak neden-sonuç demek değildir.</p>'),
        ]),
        dict(baslik='k-ortalamalar ile kümeleme', govde=[
            'Kümelemede etiket yoktur; amaç benzer kayıtları aynı gruba koymaktır. En yaygın yöntem '
            '<strong>k-ortalamalardır</strong>. Küme sayısı <span class="m">k</span> önceden seçilir ve şu döngü '
            'kümeler değişmeyene dek tekrarlanır: (1) her noktayı Öklid uzaklığına göre en yakın merkeze ata; (2) her merkezi, kendi kümesindeki '
            'noktaların ortalamasına taşı. Başarı, <em>kümeler içi kareler toplamıyla</em> (KKT) ölçülür: her noktanın '
            'kendi merkezine uzaklığının karesinin toplamı. Küçük KKT, sıkı kümeler demektir.',
            ('ornek', 'Altı noktada iki adım', '<p>Altı nokta: A(1,1), B(2,1), C(4,3), D(5,4), E(7,5), F(8,6); '
             '<span class="m">k = 2</span>. Başlangıç merkezleri olarak A ve B seçiliyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Atama 1.</strong> Merkezler (1,1) ve (2,1). A birinciye gider. B ikinciye (uzaklık 0). C için '
             'uzaklıklar 3,61 ve 2,83; D için 5,00 ve 4,24; E ve F de ikinciye daha yakın. Kümeler: {A} ve {B, C, D, E, F}.</li>'
             '<li><strong>Taşıma 1.</strong> Merkezler (1, 1) ve ((2+4+5+7+8)/5, (1+3+4+5+6)/5) = (5,2; 3,8).</li>'
             '<li><strong>Atama 2.</strong> B için uzaklıklar 1,00 ve 4,25: birinciye geçer. C için 3,61 ve 1,44: ikinci '
             'kalır. Kümeler: {A, B} ve {C, D, E, F}.</li>'
             '<li><strong>Taşıma 2.</strong> Merkezler (1,5; 1) ve (6; 4,5). Atama 3\'te C için uzaklıklar 3,20 ve 2,50; '
             'kimse yer değiştirmez, algoritma durur.</li>'
             '<li><strong>KKT.</strong> Birinci küme <span class="m">0,25 + 0,25 = 0,5</span>; ikinci küme '
             '<span class="m">6,25 + 1,25 + 1,25 + 6,25 = 15</span>; toplam <span class="m">15,5</span>.</li></ol>'
             '<p>Şimdi başlangıçta A ve F seçilseydi: ilk atamada {A, B, C} ile {D, E, F} çıkar, merkezler '
             '(7/3; 5/3) ve (6,67; 5), KKT = 14 ve algoritma orada durur. Aynı veri, aynı algoritma, iki ayrı sonuç; ikincisi '
             'daha iyidir.</p>'),
            'k-ortalamalar KKT\'yi yalnızca <em>yerel</em> olarak azaltır; hiçbir adım KKT\'yi artırmaz ama başlangıç kötüyse '
            'kötü bir çözümde takılabilir. Bu yüzden algoritma birkaç farklı başlangıçla çalıştırılır ve en küçük KKT\'li '
            'sonuç seçilir; k-means++ gibi başlangıç düzenleri merkezleri birbirinden uzak seçerek işi kolaylaştırır.',
            ('h3', 'k nasıl seçilir?'),
            'KKT, <span class="m">k</span> arttıkça hep küçülür (k = nokta sayısında sıfırdır), bu yüzden tek başına '
            '<span class="m">k</span>\'yi seçmez. Dirsek yöntemi KKT\'nin düşüşünün yavaşladığı yeri arar; silüet gibi '
            'ölçütler kümelerin ayrışmasını ölçer. Her durumda küme sayısı ve uzaklık ölçüsü bir yorum kararıdır; "tek doğru '
            'küme" yoktur.',
            ('hata', '<p>k-ortalamaların bulduğu kümeleri "verideki gerçek gruplar" saymak. Algoritma, veri hiç küme '
            'içermese bile <span class="m">k</span> küme döndürür. Sonucun anlamlı olup olmadığı küme geçerliliği '
            'ölçütleriyle ve alan bilgisiyle sınanır.</p>'),
        ]),
        dict(baslik='Ön işleme: ölçekleme ve aykırı değer', govde=[
            'Gerçek veri algoritmaya hazır gelmez: eksik değerler, farklı birimler, yazım hataları ve tuhaf kayıtlar vardır. '
            'Ön işleme sıkıcı görünür ama sonucu algoritma seçiminden çok etkileyebilir. İki klasik örnek ölçeklemeyle '
            'aykırı değerdir.',
            ('h3', 'Ölçekleme'),
            'Uzaklığa dayanan yöntemler (k-ortalamalar, en yakın komşu) bütün özniteliklerin farklarını tek bir uzaklıkta '
            'birleştirir. Bir öznitelik binlerle, öteki onlarla ölçülüyorsa ilki her şeye hükmeder. <strong>Min-maks ölçekleme</strong> değeri <span class="m">[0, 1]</span> '
            'aralığına çeker: <span class="m">x\' = (x − min) / (maks − min)</span>.',
            ('ornek', 'Yaş ve gelir birlikte', '<p>Beş müşteri (yaş, aylık gelir TL): P(25; 30 000), Q(55; 31 000), '
             'R(26; 40 000), S(40; 35 000), T(34; 38 000). Soru: P kime daha yakın, Q\'ya mı, R\'ye mi?</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ham uzaklık.</strong> <span class="m">d(P,Q) = √(30<sup>2</sup> + 1000<sup>2</sup>) ≈ 1000,4</span>; '
             '<span class="m">d(P,R) = √(1<sup>2</sup> + 10000<sup>2</sup>) ≈ 10000,0</span>. P, Q\'ya on kat yakın görünür: '
             'yaştaki 30 yıl fark, gelirdeki binlerce liranın yanında hiç sayılmıyor.</li>'
             '<li><strong>Ölçekleme.</strong> Yaş: min 25, maks 55, aralık 30. Gelir: min 30 000, maks 40 000, aralık '
             '10 000. P → (0; 0), Q → (1; 0,1), R → (0,033; 1).</li>'
             '<li><strong>Yeni uzaklık.</strong> <span class="m">d(P,Q) = √(1<sup>2</sup> + 0,1<sup>2</sup>) ≈ 1,005</span>; '
             '<span class="m">d(P,R) = √(0,033<sup>2</sup> + 1<sup>2</sup>) ≈ 1,001</span>.</li></ol>'
             '<p>Ölçeklemeden sonra P, R\'ye (hafifçe) daha yakın: sıralama tersine döndü. Ölçekleme, iki özniteliğe eşit söz '
             'hakkı verir; bunun doğru olup olmadığı alan bilgisiyle karar verilecek bir şeydir.</p>'),
            ('h3', 'Aykırı değer'),
            'Aykırı değer, verinin geri kalanına uymayan kayıttır: bir giriş hatası olabilir, bir sahtekârlık da. Sıralı verinin dörtte '
            'biri birinci çeyreğin (Ç1), dörtte üçü üçüncü çeyreğin (Ç3) altında kalır. Basit bir '
            'kural <strong>çeyrekler açıklığıdır</strong> (IQR): <span class="m">K = Ç3 − Ç1</span>; '
            '<span class="m">Ç1 − 1,5K</span>\'nin altı ya da <span class="m">Ç3 + 1,5K</span>\'nin üstü aykırı sayılır.',
            ('ornek', 'Sekiz gelir değeri', '<p>Gelirler (bin TL): 30, 32, 33, 35, 36, 38, 40, 95.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Çeyrekler.</strong> Değerlere 0\'dan 7\'ye sıra numarası verelim. Ç1\'in sırası 0,25 · 7 = 1,75, '
             'Ç3\'ün sırası 0,75 · 7 = 5,25 olur; komşu iki değerin arası buna göre bölünür: Ç1 = 32 + 0,75 · (33 − 32) = 32,75 ve '
             'Ç3 = 38 + 0,25 · (40 − 38) = 38,5; <span class="m">K = 5,75</span>.</li>'
             '<li><strong>Sınırlar.</strong> Alt <span class="m">32,75 − 8,625 = 24,125</span>, üst '
             '<span class="m">38,5 + 8,625 = 47,125</span>. 95 üst sınırın çok üstünde: aykırı.</li>'
             '<li><strong>z-puanıyla karşılaştırma.</strong> z-puanı, bir değerin ortalamadan kaç standart sapma uzakta '
             'olduğudur. Ortalama 42,375, standart sapma (kareler toplamı 8\'e bölünerek) ≈ 20,12. '
             '95 için <span class="m">z = (95 − 42,375)/20,12 ≈ 2,62</span>, yani yaygın 3 eşiğinin altında; z-puanı '
             'aykırılığı <em>kaçırır</em>.</li></ol>'
             '<p>Neden? Aykırı değer ortalamayı da standart sapmayı da kendine doğru şişirir ve kendi z-puanını küçültür. '
             'Çeyrekler ise uç değerlere dayanıklıdır.</p>'),
            ('hata', '<p>Aykırı değeri sormadan silmek ya da ölçeklemeyi aykırı değerden önce yapmak. Yukarıdaki gelirleri '
             'min-maksla ölçersek 95 değeri 1, 40 değeri yalnızca <span class="m">10/65 ≈ 0,15</span> olur; öteki yedi '
             'kayıt 0 ile 0,15 arasına sıkışır. Önce aykırı değer incelenir (hata mı, gerçek mi?), sonra ölçeklenir. Bir '
             'sahtekârlık verisinde aykırı değer atılacak değil, aranacak şeydir.</p>'),
        ]),
    ],
    ozet=[
        'Veri madenciliği, eldeki verideki örüntüleri keşfeder; süreç seçme, ön işleme, dönüştürme, madencilik ve yorumdur, '
        'zamanın çoğu ilk üçünde geçer.',
        'Apriori, "sık kümenin her alt kümesi sıktır" gözlemiyle sayılacak adayları budar; kurallar destek, güven ve '
        'kaldıraçla değerlendirilir.',
        'Yüksek güven tek başına ilginç değildir: kaldıraç 1\'e yakın ya da küçükse kural işe yaramaz; birliktelik neden-sonuç '
        'değildir.',
        'k-ortalamalar atama ve merkez taşıma adımlarını tekrarlar, KKT\'yi yerel olarak azaltır; sonuç başlangıca bağlıdır ve '
        'k bir yorum kararıdır.',
        'Ölçekleme uzaklığı, aykırı değer ortalamayı ve standart sapmayı değiştirir; ön işleme sonucu en az algoritma kadar '
        'etkiler.',
    ],
    sorular=[
        ('Yukarıdaki sekiz fişte peynir → sos kuralının desteğini, güvenini ve kaldıracını hesaplayın.',
         'Peynir ve sos birlikte T1 ve T4\'te: destek <span class="m">2/8 = 0,25</span>. Peynir 3 fişte: güven '
         '<span class="m">2/3 ≈ 0,67</span>. Sos 5 fişte: kaldıraç <span class="m">0,667/0,625 ≈ 1,07</span>; birliktelik '
         'bağımsızlığa çok yakın.'),
        ('a, b, c, d öğelerinde sık ikililer {a,b}, {a,c}, {b,c}, {b,d}. Apriori hangi aday üçlüleri sayar? Budananlar neden '
         'budanır?',
         'Tüm alt ikilileri sık olan üçlüler sayılır: {a,b,c} (ab, ac, bc sık) sayılır. {a,b,d} budanır, çünkü {a,d} sık '
         'değil; {b,c,d} budanır, çünkü {c,d} sık değil; {a,c,d} de {a,d} yüzünden elenir. Yani yalnızca 1 aday sayılır.'),
        ('Tek boyutlu noktalar 1, 2, 6, 7, 10; k = 2, başlangıç merkezleri 1 ve 10. Kümeleri ve merkezleri bulun, KKT\'yi '
         'hesaplayın.',
         '1, 2 birinci merkeze; 6 (uzaklıklar 5 ve 4), 7, 10 ikinciye gider. Yeni merkezler 1,5 ve 23/3 ≈ 7,67. Sonraki '
         'atamada 6 için uzaklıklar 4,5 ve 1,67: kimse değişmez. KKT = '
         '<span class="m">0,25 + 0,25 + (1,67<sup>2</sup> + 0,67<sup>2</sup> + 2,33<sup>2</sup>) ≈ 0,5 + 8,67 ≈ 9,17</span>.'),
        ('Gelir 36 (bin TL) değerini min-maksla ölçekleyin: (a) 30–95 aralığında, (b) 30–40 aralığında. Fark neyi '
         'gösterir?',
         '(a) <span class="m">(36 − 30)/65 ≈ 0,09</span>. (b) <span class="m">(36 − 30)/10 = 0,6</span>. Tek bir '
         'aykırı değer (95) ölçeği değiştirip öteki değerleri sıkıştırır; ölçekten önce aykırı değer ele alınmalıdır.'),
        ('Bir kuralın güveni 0,90. Hedef öğe sepetlerin %90\'ında var. Kaldıraç kaçtır, kural ilginç midir?',
         '<span class="m">0,90 / 0,90 = 1</span>: öğe zaten bu sıklıkta alınıyor, X onu artırmıyor. Güven yüksek ama kural '
         'ilginç değil.'),
        ('Bir analist 1000 rastgele oluşturulmuş "kural"ı %5 anlamlılık düzeyinde sınıyor, yani ilişki yokken "var" deme olasılığı her sınamada %5; hiçbirinde gerçek bir ilişki '
         'yok. Yaklaşık kaç kural "anlamlı" çıkar? Bu veri madenciliği için ne anlama gelir?',
         '<span class="m">1000 × 0,05 = 50</span> kural tesadüfen anlamlı görünür. Çok sayıda örüntü aranınca yanlış '
         'bulgular kaçınılmazdır; sınama sayısı arttıkça eşiği sıkılaştırmak (çoklu karşılaştırma düzeltmesi) ve bulguyu yeni veride sınamak gerekir.'),
    ],
    ileri=[
        'J. Han, M. Kamber, J. Pei, <em>Data Mining: Concepts and Techniques</em> (3. baskı, 2011): Apriori, FP-growth, '
        'kümeleme ve aykırı değer tespitini ders kitabı düzeyinde anlatır.',
        'P.-N. Tan, M. Steinbach, A. Karpatne, V. Kumar, <em>Introduction to Data Mining</em> (2. baskı, 2019): '
        'birliktelik analizi ve kümelemeyi çok sayıda küçük örnekle işler.',
        'I. H. Witten, E. Frank, M. A. Hall, C. J. Pal, <em>Data Mining: Practical Machine Learning Tools and Techniques</em> '
        '(4. baskı, 2017): Weka ile uygulamalı, deney odaklı bir bakış sunar.',
    ],
)
