# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 15 ders notu, Açıklanabilir Yapay Zekâ ve Yapay Zekâ Etiği: Shapley değerleri ve karşı olgusal açıklama, gruplar arası adaleti ölçmek.',
    lead=('Bir banka kredi başvurunuzu reddeder ve gerekçe olarak yalnızca "modelimiz uygun görmedi" der. Hangi bilgi '
          'belirleyiciydi, ne değişseydi sonuç değişirdi, aynı model başka bir mahalleden gelen başvuruculara da aynı '
          'gözle mi bakıyor? Bu ders bu üç soruyu sorar: kararı açıklamak, kararın gruplar arasında adil dağılıp '
          'dağılmadığını ölçmek ve ölçütlerin birbiriyle çelişebildiğini bilerek seçim yapmak. Bu not dersi tanıtır ve '
          'üç çekirdek fikri küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Açıklama türleri', 'Yorumlanabilir model, kara kutu model, yerel ve genel açıklamayı örnekle ayırt etmek.'),
        ('Shapley değeri', 'Üç öznitelikli küçük bir modelde Shapley değerlerini bütün sıralamaları dolaşarak elle hesaplamak '
                           've toplamlarını kontrol etmek.'),
        ('Karşı olgusal', 'Doğrusal bir skor için kararı değiştiren en küçük değişikliği bulmak ve başvuru yolu olarak '
                          'sunmak.'),
        ('Adalet ölçütleri', 'Karışıklık matrisinden seçim oranını, duyarlılığı ve yanlış pozitif oranını grup grup '
                             'hesaplamak; ölçütlerin neden birlikte sağlanamadığını taban oranla göstermek.'),
        ('Dersin yeri', 'Bu dersi makine öğrenmesi, veri bilimi, siber güvenlik ve uzman sistemlerden ayıran noktaları '
                        'söylemek.'),
    ],
    giris=[
        'Makine öğrenmesinde başarı çoğu zaman bir sayıyla, örneğin doğrulukla ölçülür. Doğru tahmin eden bir model '
        'yine de kabul edilemez olabilir: kararını kimse anlayamıyorsa, bazı gruplara sistematik olarak daha çok hata '
        'yapıyorsa ya da kararın sorumlusu belli değilse. Bu ders, doğruluğun cevaplamadığı iki soruyu ciddiye alır: '
        '"model bu kararı neden verdi?" ve "bu karar kime, nasıl bir zarar verebilir?".',
        'İlk soru teknik bir sorudur ve iki yoldan yaklaşılır. Birinci yolda baştan <strong>yorumlanabilir</strong> bir '
        'model seçilir: küçük bir karar ağacını ya da doğrusal bir modeli doğrudan okuyabiliriz. İkinci yolda model bir '
        '<strong>kara kutu</strong> kalır (derin ağ, ağaç toplulukları) ve davranışı sonradan açıklanır. Açıklama tek bir '
        'tahmine ilişkinse <em>yerel</em>, modelin bütün davranışına ilişkinse <em>genel</em> adını alır.',
        'İkinci soru teknik olduğu kadar toplumsaldır. Ölçülebilen bir şeyi ölçmek (gruplar arası hata oranları) ile '
        'neyin adil sayılacağına karar vermek (hangi ölçüt, hangi eşik) aynı iş değildir. Ders, birincisini sayılarla '
        'yapmayı öğretir; ikincisinde seçimin bir değer yargısı olduğunu açıkça söyler. İyi bir inceleme iki '
        'soruyu birlikte yanıtlar: açıklama, adalet ölçümü ve belgeleme tek bir çalışmanın parçalarıdır. Belge genellikle bir '
        '<em>model kartıdır</em>: modelin amacını, verisini, ölçüm sonuçlarını ve sınırlarını özetler.',
        ('h3', 'Bu dersin makine öğrenmesinden farkı'),
        'Modeli eğitmek ve değerlendirmek <a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a> dersinde '
        'öğrenilir. Burada model hazır kabul edilir ve ona dışarıdan bir mercekle bakılır: karar neye dayanıyor, '
        'hataları kimin üzerine yığılıyor, kararı kim denetleyecek? Bu yüzden ders karışıklık matrisi gibi araçları '
        'yeniden kullanır, ama her sayıyı bir gruba ve bir insana bağlı olarak okur.',
    ],
    cekirdek=[
        dict(baslik='Bir tahmini açıklamak: Shapley değerleri ve karşı olgusal', govde=[
            'Bir kredi modeli bir başvurucuya yüzde 35 onay olasılığı veriyor; bütün başvurucuların ortalaması ise yüzde '
            '50. Aradaki 15 puanlık düşüş hangi özniteliklerden geliyor? <strong>Shapley değeri</strong> bu soruya oyun '
            'kuramından bir yanıt getirir: öznitelikler bir takımın oyuncuları, tahmindeki fark ise paylaşılacak kazançtır. '
            'Bir özniteliğin payı, onu diğerlerine <em>her olası sırayla</em> katarken tahmine yaptığı eklemenin '
            'ortalamasıdır.',
            ('tanim', 'Shapley değeri', '<span class="m">v(S)</span>, yalnızca <span class="m">S</span> kümesindeki '
             'özniteliklerin başvurucunun değerinde sabitlendiği, kalanların veriden alındığı tahminlerin ortalamasıdır. '
             '<span class="m">i</span> özniteliğinin Shapley değeri, bütün sıralamalarda onu öncesindekilere '
             'eklediğimizde yarattığı değişimin ortalamasıdır: '
             '<span class="m">φ<sub>i</sub> = ortalama [ v(S ∪ {i}) − v(S) ]</span>; burada <span class="m">S</span>, '
             'sıralamada <span class="m">i</span>\'den önce gelenlerin kümesi, <span class="m">∅</span> boş kümedir. Toplam özelliği: '
             '<span class="m">Σ φ<sub>i</sub> = v(tümü) − v(∅)</span>.'),
            ('ornek', 'Üç özniteliğin payı', '<p>Öznitelikler: borç oranı (B), gelir (G), kredi geçmişi (K). Başvurucunun '
             'tahmini <span class="m">v(B,G,K) = 0,35</span>; hiçbiri bilinmezken ortalama '
             '<span class="m">v(∅) = 0,50</span>. Diğer değerler (temsilidir): '
             '<span class="m">v(B) = 0,30</span>, <span class="m">v(G) = 0,55</span>, <span class="m">v(K) = 0,45</span>, '
             '<span class="m">v(B,G) = 0,40</span>, <span class="m">v(B,K) = 0,25</span>, '
             '<span class="m">v(G,K) = 0,55</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Sıralamalar.</strong> Üç öznitelik 3! = 6 farklı sırayla eklenir. Her sırada bir özniteliğin '
             'katkısı, eklendikten sonraki <span class="m">v</span> değerinden öncekini çıkararak bulunur. Örneğin sıra '
             'B, G, K: B\'nin katkısı <span class="m">0,30 − 0,50 = −0,20</span>; G\'nin katkısı '
             '<span class="m">0,40 − 0,30 = +0,10</span>; K\'nin katkısı <span class="m">0,35 − 0,40 = −0,05</span>.</li>'
             '<li><strong>Altı sıra için katkılar.</strong>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Sıra</th><th>B</th><th>G</th><th>K</th>'
             '</tr></thead><tbody>'
             '<tr><td>B, G, K</td><td>−0,20</td><td>+0,10</td><td>−0,05</td></tr>'
             '<tr><td>B, K, G</td><td>−0,20</td><td>+0,10</td><td>−0,05</td></tr>'
             '<tr><td>G, B, K</td><td>−0,15</td><td>+0,05</td><td>−0,05</td></tr>'
             '<tr><td>G, K, B</td><td>−0,20</td><td>+0,05</td><td>0,00</td></tr>'
             '<tr><td>K, B, G</td><td>−0,20</td><td>+0,10</td><td>−0,05</td></tr>'
             '<tr><td>K, G, B</td><td>−0,20</td><td>+0,10</td><td>−0,05</td></tr>'
             '</tbody></table></div></li>'
             '<li><strong>Ortalama.</strong> <span class="m">φ<sub>B</sub> = −1,15/6 ≈ −0,19</span>; '
             '<span class="m">φ<sub>G</sub> = 0,50/6 ≈ +0,08</span>; <span class="m">φ<sub>K</sub> = −0,25/6 ≈ −0,04</span>.</li>'
             '<li><strong>Kontrol.</strong> <span class="m">−0,19 + 0,08 − 0,04 = −0,15 = 0,35 − 0,50</span>. Paylar farkı '
             'tam olarak paylaştırır.</li></ol>'
             '<p>Yorum: borç oranı onay olasılığını yaklaşık 19 puan aşağı çekiyor, gelir 8 puan yukarı itiyor, kredi '
             'geçmişi 4 puan aşağı çekiyor. Başvurucuya "ret nedeniniz ağırlıklı olarak borç oranınız" demek böyle '
             'temellendirilir.</p>'),
            'Öznitelik sayısı <span class="m">n</span> iken sıra sayısı <span class="m">n!</span> olduğundan tam hesap '
            'hızla imkânsızlaşır. Model açıklamada yaygın kullanılan SHAP yöntemi bu yüzden ağaç modellerinde hızlı ve kesin bir algoritma kullanır, '
            'genel modellerde ise değerleri örnekleyerek yaklaşık hesaplar. Bu ikinci durumda sonuç bir kestirimdir.',
            ('h3', 'Karşı olgusal açıklama'),
            'Başvurucu için asıl yararlı soru çoğu zaman "ne değişseydi kabul edilirdim?" sorusudur. '
            '<em>Karşı olgusal açıklama</em> kararı değiştiren en küçük değişikliği bulur ve bir başvuru yolu gösterir.',
            ('ornek', 'Kararı çeviren en küçük değişiklik', '<p>Doğrusal bir skor (temsilidir): '
             '<span class="m">s = 0,04 · g − 5 · b</span>; burada <span class="m">g</span> gelir (bin birim), '
             '<span class="m">b</span> borç oranıdır. <span class="m">s ≥ 0</span> ise kredi onaylanır. Başvurucu: '
             '<span class="m">g = 40</span>, <span class="m">b = 0,5</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Karar.</strong> <span class="m">s = 0,04 · 40 − 5 · 0,5 = 1,6 − 2,5 = −0,9</span>: ret.</li>'
             '<li><strong>Yalnız borç oranı değişirse.</strong> <span class="m">1,6 − 5b ≥ 0</span> için '
             '<span class="m">b ≤ 0,32</span>.</li>'
             '<li><strong>Yalnız gelir değişirse.</strong> <span class="m">0,04 g − 2,5 ≥ 0</span> için '
             '<span class="m">g ≥ 62,5</span>.</li>'
             '<li><strong>İkisi birden.</strong> <span class="m">g = 50</span> ise <span class="m">2,0 − 5b ≥ 0</span> '
             'için <span class="m">b ≤ 0,40</span>.</li></ol>'
             '<p>Başvurucuya üç yol sunulabilir. Hangisinin gerçekçi olduğu bağlama bağlıdır: yaş gibi '
             'değiştirilemeyen öznitelikler öneride kullanılmaz.</p>'),
            ('hata', '<p>Shapley değerinin ya da öznitelik katkısının bir <em>nedensellik</em> kanıtı olduğunu sanmak. '
             'Yukarıdaki pay, modelin tahmini nasıl paylaştığını anlatır; gerçek dünyada borç oranını düşürmenin '
             'borçluyu gerçekten daha güvenilir kılıp kılmadığını söylemez. Ayrıca açıklama yöntemleri yaklaşıktır ve '
             'yanıltıcı olabilir.</p>'),
        ]),
        dict(baslik='Gruplar arası adaleti ölçmek', govde=[
            'Bir modelin ortalama doğruluğu yüksek olabilir, ama hatalar bir gruba yığılmış olabilir. Adalet çalışmasının '
            'ilk işi, hataları ve kararları <strong>korunan özniteliğe</strong> (cinsiyet, yaş, bölge gibi) göre '
            'ayırıp karşılaştırmaktır. Dersin üç ölçütü şunlardır:',
            ('tanim', 'Üç grup ölçütü', '<p><strong>Demografik eşitlik:</strong> olumlu karar (onay) oranı gruplar arasında '
             'eşit olmalı. <strong>Eşit fırsat:</strong> gerçekte hak edenler arasında onay oranı (duyarlılık) eşit olmalı. '
             '<strong>Kalibrasyon (burada karar düzeyindeki biçimi, kesinlik eşitliği):</strong> "onay" denenlerin gerçekten hak eden oranı gruplar '
             'arasında eşit olmalı.</p>'),
            ('ornek', 'İki grubun karışıklık matrisi', '<p>İki grup, her birinde 200 başvurucu (değerler temsilidir). '
             '"Pozitif" kredisini geri ödeyecek olandır; model onay verirse tahmin pozitiftir. DP ve DN doğru '
             'pozitif ve doğru negatif, YP ve YN yanlış pozitif ve yanlış negatif sayılarıdır.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Grup</th><th>DP</th><th>YP</th><th>YN</th>'
             '<th>DN</th></tr></thead><tbody>'
             '<tr><td>A</td><td>80</td><td>20</td><td>40</td><td>60</td></tr>'
             '<tr><td>B</td><td>45</td><td>15</td><td>55</td><td>85</td></tr>'
             '</tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Seçim oranı.</strong> A: <span class="m">(80 + 20)/200 = 0,50</span>; B: '
             '<span class="m">(45 + 15)/200 = 0,30</span>. Oran <span class="m">0,30/0,50 = 0,60</span>.</li>'
             '<li><strong>Duyarlılık</strong> (eşit fırsat). A: <span class="m">80/(80 + 40) ≈ 0,67</span>; B: '
             '<span class="m">45/(45 + 55) = 0,45</span>. Fark yaklaşık 0,22.</li>'
             '<li><strong>Yanlış pozitif oranı.</strong> A: <span class="m">20/(20 + 60) = 0,25</span>; B: '
             '<span class="m">15/(15 + 85) = 0,15</span>.</li>'
             '<li><strong>Kesinlik</strong> (kalibrasyon). A: <span class="m">80/100 = 0,80</span>; B: '
             '<span class="m">45/60 = 0,75</span>.</li>'
             '<li><strong>Doğruluk.</strong> A: <span class="m">140/200 = 0,70</span>; B: '
             '<span class="m">130/200 = 0,65</span>.</li></ol>'
             '<p>Okuma: B grubunun onay oranı A\'nın yalnızca yüzde 60\'ı. Hak eden B başvuruculardan yalnızca yüzde 45\'i '
             'onay alıyor, A\'da bu oran yüzde 67. ABD işe alım uygulamalarından bilinen "yüzde 80 kuralı", '
             'seçim oranları arasındaki oranın 0,80\'in altına düşmesini bir uyarı işareti sayar; burada oran 0,60\'tır. '
             'Kesinlik ise iki grupta birbirine yakındır (0,80 ve 0,75).</p>'),
            'Aynı model aynı veride hangi ölçüte bakıldığına göre farklı görünür: kesinliğe bakınca adalete yakın, '
            'duyarlılığa bakınca belirgin biçimde adaletsizdir. Bu yüzden rapor tek bir "adalet puanı" değil, gruplar '
            'arası tablo ve her ölçütün neden seçildiğinin açıklamasıdır.',
            ('h3', 'Yanlılığı azaltmak'),
            'Eşitsizlik bulunduğunda üç aşamada müdahale edilebilir: <em>ön işleme</em> (veriyi yeniden ağırlıklandırmak '
            'ya da dengelemek), <em>iç işleme</em> (kayba adalet kısıtı eklemek) ve <em>son işleme</em> (grup başına '
            'karar eşiğini ayarlamak). Her müdahale bir şeyi düzeltirken başka bir ölçütü ya da doğruluğu bozabilir; '
            'sonuç yeniden ölçülmelidir.',
            ('hata', '<p>Korunan özniteliği (cinsiyet, ırk) veriden çıkarınca modelin adil olacağını sanmak. Posta kodu, '
             'okul ya da isim gibi <em>vekil</em> öznitelikler aynı bilgiyi taşıyabilir. Adalet, özniteliğin '
             'modelde bulunmasıyla değil, kararların gruplara göre dağılımıyla ölçülür; bunun için o özniteliğin '
             'değerlendirme verisinde bulunması gerekir.</p>'),
        ]),
        dict(baslik='Adalet ölçütleri neden çatışır', govde=[
            'Önceki bölümde üç ölçüt vardı. Hepsini aynı anda sağlamak güzel olurdu, ama çoğu zaman mümkün değildir. '
            'Neden, taban oranlarla ilgilidir. <strong>Taban oranı</strong>, bir gruptaki gerçek pozitiflerin payıdır '
            '(örneğin kredisini ödeyecek olanların oranı). Gruplar arasında taban oranı farklıysa, yanlış onay da veren bir '
            'model için kalibrasyon ve eşit hata oranları birlikte sağlanamaz. ABD mahkemelerinde kullanılan yeniden suç '
            'işleme riski puanı COMPAS üzerine tartışma tam bu çatışmaydı: haber kuruluşu ProPublica yanlış pozitif oranlarındaki farka, risk puanını üreten şirket ise kalibrasyona dayanıyordu.',
            ('tanim', 'Taban oranı ile hata oranları arasındaki bağıntı', '<p>Taban oranı <span class="m">p</span>, '
             'kesinlik <span class="m">K</span>, yanlış negatif oranı <span class="m">YNO</span> ise yanlış pozitif oranı '
             '<span class="m">YPO = p/(1 − p) · (1 − K)/K · (1 − YNO)</span> olur. İki grupta <span class="m">K</span> ve '
             '<span class="m">YNO</span> eşitse, <span class="m">p</span> farklı olduğu sürece <span class="m">YPO</span> '
             'da farklı olur.</p>'),
            ('ornek', 'Aynı kesinlik, aynı duyarlılık, farklı yanlış pozitif oranı', '<p>İki grupta da kesinlik '
             '<span class="m">K = 0,8</span> ve yanlış negatif oranı <span class="m">YNO = 0,2</span>. A grubunda 100 kişi '
             've taban oranı 0,5; B grubunda 100 kişi ve taban oranı 0,2 (değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>A grubu.</strong> Pozitif 50, negatif 50. Duyarlılık 0,8 olduğundan DP = 40, YN = 10. '
             'Pozitif tahmin sayısı <span class="m">DP/K = 40/0,8 = 50</span>, dolayısıyla YP = 10 ve DN = 40. '
             'Yanlış pozitif oranı <span class="m">10/50 = 0,20</span>.</li>'
             '<li><strong>B grubu.</strong> Pozitif 20, negatif 80. DP = 16, YN = 4; pozitif tahmin '
             '<span class="m">16/0,8 = 20</span>, YP = 4, DN = 76. Yanlış pozitif oranı <span class="m">4/80 = 0,05</span>.</li>'
             '<li><strong>Formülle kontrol.</strong> A: <span class="m">(0,5/0,5) · (0,2/0,8) · 0,8 = 0,20</span>; '
             'B: <span class="m">(0,2/0,8) · (0,2/0,8) · 0,8 = 0,05</span>. Sayımla aynı.</li>'
             '<li><strong>Seçim oranı.</strong> A: <span class="m">50/100 = 0,50</span>; B: '
             '<span class="m">20/100 = 0,20</span>. Demografik eşitlik de sağlanmıyor.</li></ol>'
             '<p>Kesinlik ve duyarlılık iki grupta eşit; ama ödemeyecek olan bir A başvurucusunun yanlışlıkla onaylanma '
             'ihtimali, B\'dekinin dört katı. Bu üç oran ancak hiç yanlış onay '
             'yoksa (<span class="m">K = 1</span>) birlikte eşitlenebilir.</p>'),
            'Bunun pratik sonucu şudur: ölçüt seçimi matematiksel bir ayrıntı değil, bir değer yargısıdır. Yanlış '
            'pozitifin bedeli yüksekse (örneğin yanlışlıkla tutuklama) hata oranlarının eşitliği öne çıkar; puanın '
            '"her grupta aynı anlama gelmesi" isteniyorsa kalibrasyon. Karar, etkilenen insanların '
            've alan uzmanlarının katılımıyla alınmalı ve gerekçesiyle model kartına yazılmalıdır.',
            ('hata', '<p>Bir ölçüt tutmadığında modelin "bozuk" olduğunu ya da ölçütlerden birini sağlayınca işin '
             'bittiğini sanmak. Taban oranları farklı gruplarda ölçütlerden birinin ihlali matematiksel olarak '
             'kaçınılmazdır; asıl iş, hangisinin neden seçildiğini ve geri kalanlara ne olduğunu açıkça raporlamaktır. '
             'Ayrıca taban oranlarındaki fark çoğu zaman geçmiş eşitsizliklerin sonucudur; model bu eşitsizliği '
             'ölçeklemeden önce üzerinde düşünülmelidir.</p>'),
        ]),
    ],
    ozet=[
        'Açıklanabilirlik "model neden bu kararı verdi?", etik ise "bu karar kime zarar verebilir, sorumlusu kim?" sorusunu '
        'sorar; doğruluk bu soruların hiçbirine yanıt vermez.',
        'Shapley değeri, bir özniteliğin tahmine katkısını bütün sıralamalardaki eklemenin ortalaması olarak verir; '
        'katkılar toplamı tahminle ortalama arasındaki farka eşittir, ama çoğu zaman yaklaşık hesaplanır ve nedensellik göstermez.',
        'Karşı olgusal açıklama, kararı değiştiren en küçük değişikliği bulup başvurucuya yol gösterir; değiştirilemeyen '
        'öznitelikler öneriye girmez.',
        'Adalet, karışıklık matrisinden grup grup hesaplanır: seçim oranı (demografik eşitlik), duyarlılık (eşit fırsat), '
        'kesinlik (kalibrasyon); korunan özniteliği çıkarmak vekil öznitelikler yüzünden yetmez.',
        'Taban oranları farklıysa kalibrasyon ve eşit hata oranları birlikte sağlanamaz; ölçüt seçimi bir değer yargısıdır '
        've belgelenmelidir.',
    ],
    sorular=[
        ('İki öznitelikli bir modelde <span class="m">v(∅) = 0,5</span>, <span class="m">v(a) = 0,6</span>, '
         '<span class="m">v(b) = 0,4</span>, <span class="m">v(a,b) = 0,7</span>. a ve b\'nin Shapley değerlerini '
         'hesaplayın ve toplamlarını kontrol edin.',
         'İki sıra var. a için: sıra a, b ise <span class="m">0,6 − 0,5 = 0,1</span>; sıra b, a ise '
         '<span class="m">0,7 − 0,4 = 0,3</span>; ortalama <span class="m">φ<sub>a</sub> = 0,2</span>. b için: sıra a, b '
         'ise <span class="m">0,7 − 0,6 = 0,1</span>; sıra b, a ise <span class="m">0,4 − 0,5 = −0,1</span>; ortalama '
         '<span class="m">φ<sub>b</sub> = 0</span>. Toplam <span class="m">0,2 + 0 = 0,2 = 0,7 − 0,5</span>.'),
        ('Skor <span class="m">s = 0,04 · g − 5 · b</span>, onay için <span class="m">s ≥ 0</span>. Başvurucu '
         '<span class="m">g = 30</span>, <span class="m">b = 0,3</span> ise karar nedir? Reddedilmişse yalnızca '
         'gelir ya da yalnızca borç oranı için en küçük değişiklik nedir?',
         '<span class="m">s = 1,2 − 1,5 = −0,3</span>: ret. Yalnız gelir: <span class="m">0,04 g ≥ 1,5</span> için '
         '<span class="m">g ≥ 37,5</span>. Yalnız borç oranı: <span class="m">5b ≤ 1,2</span> için '
         '<span class="m">b ≤ 0,24</span>.'),
        ('X grubunda 50 başvurucudan 20\'si, Y grubunda 80 başvurucudan 48\'i onay alıyor. Seçim oranlarını ve oranlarının '
         'oranını hesaplayın. Yüzde 80 kuralına göre ne denir?',
         'X: <span class="m">20/50 = 0,40</span>; Y: <span class="m">48/80 = 0,60</span>. Oran '
         '<span class="m">0,40/0,60 ≈ 0,67</span>, 0,80\'in altında: uyarı işareti, ayrıntılı inceleme gerekir '
         '(tek başına ayrımcılık kanıtı değildir).'),
        ('X grubunda hak eden 30 kişiden 18\'i, Y grubunda hak eden 40 kişiden 30\'u onay alıyor. Eşit fırsat farkı '
         'nedir? Hangi grup dezavantajlı?',
         'Duyarlılıklar: X için <span class="m">18/30 = 0,60</span>, Y için <span class="m">30/40 = 0,75</span>. Fark '
         '0,15. Hak eden X başvurucuları daha sık reddediliyor, X dezavantajlıdır.'),
        ('Bir ekip işe alım modelinden cinsiyet sütununu çıkarıyor ve modelin artık cinsiyet açısından adil olduğunu '
         'söylüyor. Neden yeterli değildir, ne yapılmalıdır?',
         'Okul, hobi, özgeçmişteki sözcükler gibi öznitelikler cinsiyeti vekil olarak taşıyabilir; model geçmiş '
         'işe alımlardaki yanlılığı yine öğrenir. Adalet, kararların kadın ve erkek adaylar arasındaki dağılımına '
         'bakarak ölçülmelidir (seçim oranı, duyarlılık, yanlış pozitif oranı); bunun için cinsiyet bilgisi '
         'değerlendirme verisinde tutulmalıdır.'),
        ('Taban oranı A grubunda 0,5, B grubunda 0,2; iki grupta da kesinlik 0,75 ve yanlış negatif oranı 0,2. Yanlış '
         'pozitif oranlarını formülle hesaplayın. Bu neyi gösterir?',
         'A: <span class="m">(0,5/0,5) · (0,25/0,75) · 0,8 ≈ 0,267</span>. B: <span class="m">(0,2/0,8) · (0,25/0,75) '
         '· 0,8 ≈ 0,067</span>. Kesinlik ve duyarlılık eşit olduğu hâlde yanlış pozitif oranı dört kat farklı: taban '
         'oranları farklıyken kalibrasyon ve eşit hata oranları birlikte sağlanamaz.'),
    ],
    ileri=[
        'C. Molnar, <em>Interpretable Machine Learning</em> (2. baskı, 2022; çevrim içi): Shapley değerleri, tek bir tahmini basit bir yerel modelle açıklayan LIME ve '
        'karşı olgusal açıklamalar için kullanımı kolay, örnekli bir başvuru kitabıdır.',
        'S. Barocas, M. Hardt ve A. Narayanan, <em>Fairness and Machine Learning</em> (MIT Press, 2023): adalet ölçütlerini '
        've aralarındaki çatışmaları titiz bir dille anlatır.',
        'C. O\'Neil, <em>Weapons of Math Destruction</em> (2016): algoritmik kararların toplumsal zararını gerçek '
        'vakalarla anlatan, matematik gerektirmeyen bir okuma.',
    ],
)
