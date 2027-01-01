# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 32 ders notu, Olasılık ve İstatistik: koşullu olasılık ve Bayes kuralı, beklenen değer, varyans ve merkezi limit teoremi, kestirim ve hipotez testi.',
    lead=('Bir hastanede yeni bir tarama testi uygulanıyor ve üreticisi "yüzde 95 güvenilir" diyor. Testi pozitif çıkan '
          'bir hastaya ne söylemeliyiz? Cevap, çoğu kişinin sandığından çok daha düşük bir sayı olabilir ve onu bulmanın yolu '
          'olasılık hesabından geçer. Olasılık ve istatistik dersi, belirsizliği sayıyla ifade etmeyi ve sınırlı veriden ne '
          'kadar emin sonuç çıkarabileceğimizi söylemeyi öğretir. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, elle '
          'hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Olasılık ve Bayes', 'Koşullu olasılığı tanımlamak ve Bayes kuralıyla bir test sonucundan hastalık olasılığını '
                              'hesaplamak.'),
        ('Rastgele değişken', 'Kesikli bir rastgele değişkenin beklenen değerini ve varyansını hesaplamak; ortalamanın '
                              'standart hatasını bulmak.'),
        ('Kestirim', 'Bir oranı örnekten kestirmek ve yaklaşık %95 güven aralığını hesaplamak.'),
        ('Hipotez testi', 'İki oranın farkı için z istatistiğini ve p değerini bulmak; p değerini doğru yorumlamak.'),
        ('Dersin yeri', 'Olasılık ve istatistiğin makine öğrenmesi, veri bilimi, olasılıksal grafik modeller ve bilgi '
                        'kuramıyla ilişkisini söylemek.'),
    ],
    giris=[
        'Gerçek dünyada kesin bilgi nadirdir. Bir paranın yazı gelme olasılığını bilmeyiz, bir ilacın etkisini '
        'yalnızca birkaç yüz hastada gözleriz, bir modelin başarısını yalnızca elimizdeki test örneğinde ölçeriz. Ders bu '
        'durumda iki soru sorar. Birincisi <em>olasılık</em> sorusudur: süreç bilindiğinde hangi sonuçlar ne sıklıkta '
        'beklenir? İkincisi <em>istatistik</em> sorusudur: sonuçlar gözlendiğinde süreç hakkında ne söylenebilir? '
        'Olasılık süreçten sonuca, istatistik sonuçtan sürece doğru gider.',
        'Bu yönlerin karıştırılması sık yapılan bir düşünce hatasıdır. "Hasta kişide test pozitif çıkar mı?" ile "testi '
        'pozitif çıkan kişi hasta mıdır?" iki ayrı sorudur ve cevapları çok farklı olabilir; ikisini birbirine bağlayan '
        'köprü Bayes kuralıdır. İlk çekirdek bölüm bu köprüyü kurar.',
        ('h3', 'Örneklem ve anakütle'),
        'İstatistiğin temel ayrımı, gözlediğimiz <em>örneklem</em> ile ilgilendiğimiz <em>anakütle</em> arasındadır. '
        'Kullanıcıları rastgele ikiye ayırıp iki sürümü karşılaştıran deneye A/B testi denir. Bir A/B testinde yeni ekranı görmüş 4000 kullanıcı örneklemdir; ilgilendiğimiz ise sistemi gelecekte kullanacak '
        'herkestir. Örneklem rastgele seçildiğinde örneklemden hesaplanan her sayı (ortalama, oran) kendisi de rastgele bir '
        'değişkendir: başka bir örneklemle başka bir değer çıkardı. Bu değişimin ne kadar olduğunu bilmek, bir sonuca ne '
        'kadar güvenilebileceğini belirler. Kestirim ve hipotez testi bu değişimi ölçen araçlardır. Aynı araçlar makine '
        'öğrenmesinde de geçer: <a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a> dersindeki test kümesi '
        'başarısı da bir örneklemden hesaplanmış bir sayıdır.',
    ],
    cekirdek=[
        dict(baslik='Koşullu olasılık ve Bayes kuralı', govde=[
            'Bir olay hakkında bilgi edindiğimizde olasılığı değişir. <em>Koşullu olasılık</em>, B olayının '
            'gerçekleştiği bilindiğinde A olayının olasılığıdır. Bayes kuralı bu iki yönü birbirine çevirir: kanıtın '
            'hipotez altındaki olasılığını bildiğimizde hipotezin kanıt altındaki olasılığını verir.',
            ('tanim', 'Koşullu olasılık ve Bayes kuralı', '<p><span class="m">P(A | B) = P(A ∩ B) / P(B)</span> '
             '(<span class="m">P(B) &gt; 0</span> iken); <span class="m">A ∩ B</span>, iki olayın birlikte '
             'gerçekleşmesidir. Bayes kuralı: '
             '<span class="m">P(H | K) = P(K | H) · P(H) / P(K)</span>; burada '
             '<span class="m">P(H)</span> önsel olasılık, <span class="m">P(K | H)</span> olabilirlik, '
             '<span class="m">P(H | K)</span> sonsal olasılıktır. Payda toplam olasılık yasasıyla bulunur: '
             '<span class="m">P(K) = P(K | H) P(H) + P(K | H<sup>c</sup>) P(H<sup>c</sup>)</span>; <span class="m">H<sup>c</sup></span>, hipotezin doğru '
             'olmadığı durumdur.</p>'),
            ('ornek', 'Pozitif çıkan test ne kadar şey söyler?', '<p>Bir hastalığın görülme sıklığı (taban oranı) '
             '<span class="m">%1</span> olsun. Test, hastaların <span class="m">%90</span>\'ında pozitif çıkıyor '
             '(duyarlılık 0,90), sağlıklıların <span class="m">%95</span>\'inde negatif çıkıyor (özgüllük 0,95; yani '
             'yanlış alarm oranı 0,05). Testi pozitif çıkan bir kişinin hasta olma olasılığı nedir? En kolay yol '
             '10 000 kişiyi düşünmektir (doğal sıklıklar).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Hastalar.</strong> 10 000 kişinin %1\'i hasta: 100 hasta, 9 900 sağlıklı.</li>'
             '<li><strong>Doğru pozitifler.</strong> 100 hastanın %90\'ı pozitif: <span class="m">90</span> kişi.</li>'
             '<li><strong>Yanlış alarmlar.</strong> 9 900 sağlıklının %5\'i pozitif: '
             '<span class="m">495</span> kişi.</li>'
             '<li><strong>Bütün pozitifler.</strong> <span class="m">90 + 495 = 585</span> kişi.</li>'
             '<li><strong>Sonsal olasılık.</strong> <span class="m">P(hasta | pozitif) = 90 / 585 ≈ 0,154</span>.</li>'
             '</ol>'
             '<p>Aynı sonuç formülle de çıkar: <span class="m">0,90 · 0,01 / (0,90 · 0,01 + 0,05 · 0,99) = '
             '0,009 / 0,0585 ≈ 0,154</span>. Testi pozitif çıkan kişi, "çok güvenilir" bir testle bile, yalnızca '
             'yaklaşık %15 olasılıkla hastadır; çünkü hastalık nadirdir ve sağlıklı kişiler hastalardan çok daha '
             'kalabalıktır. (Değerler temsilidir.)</p>'
             '<p>Aynı kişi testi ikinci kez yaptırır ve yine pozitif çıkar (iki test bağımsız sayılsın). Önsel '
             'olasılık artık 0,154\'tür. Hesap, olasılığın tümleyenine bölümü olan <em>oran</em> (odds) ile kısalır: '
             '<span class="m">0,154 / 0,846 ≈ 0,182</span>; her pozitif sonuç oranı '
             '<span class="m">0,90 / 0,05 = 18</span> katına çıkarır: <span class="m">0,182 · 18 ≈ 3,27</span>, '
             'yani olasılık <span class="m">3,27 / 4,27 ≈ 0,77</span>. İkinci pozitif sonuçtan sonra hasta olma '
             'olasılığı yaklaşık %77\'ye çıkar.</p>'),
            'Bu hesap yalnız hekimleri ilgilendirmez. İstenmeyen e-posta süzgeci olan Naive Bayes sınıflandırıcısı '
            'aynı işlemi yapar: bir iletide "kampanya" sözcüğü geçtiğinde iletinin istenmeyen olma olasılığını, '
            'önsel oranı ve sözcüğün iki sınıftaki sıklığını kullanarak günceller. Kanıt ekledikçe olasılığı '
            'güncellemek Bayesçi çıkarımın özüdür.',
            ('hata', '<p>"Test %95 doğru" ifadesini "pozitif çıkan kişi %95 olasılıkla hastadır" diye okumak. İlk '
             'ifade <span class="m">P(pozitif | hasta)</span> hakkındadır, ikincisi '
             '<span class="m">P(hasta | pozitif)</span> hakkında. İkisi arasındaki fark taban orandır: yukarıdaki '
             'örnekte 0,90 ile 0,154 arasındaki uçurum buradan gelir. Taban oranını yok sayan akıl yürütmeye '
             '<em>taban oranı yanılgısı</em> denir.</p>'),
        ]),
        dict(baslik='Beklenen değer, varyans ve merkezi limit teoremi', govde=[
            'Sonuçları sayı olan bir rastgele deneyi <em>rastgele değişken</em> ile tanımlarız. Bir dağılımın '
            'merkezini <em>beklenen değer</em>, yayılmasını <em>varyans</em> ölçer. Varyansın karekökü '
            '<em>standart sapma</em> olup değişkenle aynı birimdedir.',
            ('tanim', 'Beklenen değer ve varyans', '<p>Kesikli <span class="m">X</span> için '
             '<span class="m">E[X] = Σ x · P(X = x)</span> ve '
             '<span class="m">Var(X) = E[(X − E[X])<sup>2</sup>] = E[X<sup>2</sup>] − (E[X])<sup>2</sup></span>. '
             'Doğrusal dönüşümde <span class="m">E[aX + b] = a E[X] + b</span> ve '
             '<span class="m">Var(aX + b) = a<sup>2</sup> Var(X)</span>.</p>'),
            ('ornek', 'Hilesiz zarın ortalaması ve ortalamanın yayılması', '<p><span class="m">X</span>, hilesiz bir '
             'zarın üst yüzündeki sayı olsun.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Beklenen değer.</strong> <span class="m">E[X] = (1 + 2 + 3 + 4 + 5 + 6) / 6 = 3,5</span>.</li>'
             '<li><strong>İkinci moment.</strong> <span class="m">E[X<sup>2</sup>] = (1 + 4 + 9 + 16 + 25 + 36) / 6 '
             '= 91/6 ≈ 15,167</span>.</li>'
             '<li><strong>Varyans.</strong> <span class="m">Var(X) = 91/6 − 3,5<sup>2</sup> = 35/12 ≈ 2,917</span>; '
             'standart sapma <span class="m">σ ≈ 1,708</span>.</li>'
             '<li><strong>Doğrusal dönüşüm.</strong> <span class="m">Y = 2X + 1</span> için '
             '<span class="m">E[Y] = 2 · 3,5 + 1 = 8</span> ve <span class="m">Var(Y) = 4 · 35/12 ≈ 11,67</span>.</li>'
             '<li><strong>36 atışın ortalaması.</strong> Bağımsız <span class="m">n</span> gözlemin ortalaması '
             '<span class="m">X̄</span> için <span class="m">E[X̄] = 3,5</span> ve '
             '<span class="m">Var(X̄) = σ<sup>2</sup>/n</span>. Standart sapması (standart hata) '
             '<span class="m">σ/√n = 1,708 / 6 ≈ 0,285</span>.</li>'
             '<li><strong>Merkezi limit teoremi.</strong> <span class="m">X̄</span> yaklaşık normal dağılır. '
             'Normal dağılım çan biçimlidir; z değeri, bir sonucun merkezden kaç standart sapma uzakta olduğunu söyler. '
             'Ortalamanın 4\'ü aşma olasılığı için <span class="m">z = (4 − 3,5) / 0,285 ≈ 1,76</span>; normal '
             'dağılımdan <span class="m">P(X̄ &gt; 4) ≈ 0,039</span>.</li></ol>'
             '<p>Tek bir atış 3,5\'ten 2,5 uzağa kadar sapabilir, ama 36 atışın ortalaması 3,5\'in çevresinde çok '
             'dar bir bölgede kalır: bu tür ortalamaların %4\'ten azı 4\'ü aşar.</p>'),
            ('h3', 'Neden normal dağılım her yerde?'),
            '<em>Merkezi limit teoremi</em>, bağımsız, aynı dağılımlı ve varyansı sonlu gözlemlerin ortalamasının, tek tek gözlemler '
            'normal olmasa bile, <span class="m">n</span> büyüdükçe normal dağılıma yaklaştığını söyler. Zar tek '
            'başına düzgün dağılımlıdır, çan eğrisine hiç benzemez; ama ortalamaları benzer. Kuramın pratik değeri, '
            'dağılımı bilmediğimiz bir süreçte bile ortalamalar için güven aralığı ve test kurabilmemizdir. '
            '<em>Büyük sayılar yasası</em> ise <span class="m">X̄</span>\'nın <span class="m">n</span> büyüdükçe '
            'beklenen değere yaklaştığını söyler; bu, örnek ortalamasını kestirim olarak kullanmanın gerekçesidir.',
            ('hata', '<p>Standart sapmayı standart hata ile karıştırmak. Standart sapma (1,708) tek bir gözlemin '
             'yayılmasıdır; standart hata (0,285) <em>ortalamanın</em> yayılmasıdır ve <span class="m">√n</span> ile '
             'küçülür. Hata payını yarıya indirmek için gözlem sayısını dört katına çıkarmak gerekir.</p>'),
        ]),
        dict(baslik='Kestirim, güven aralığı ve hipotez testi', govde=[
            'Parametresini bilmediğimiz bir dağılımdan örnek aldığımızda önce bir <em>kestirim</em> (nokta tahmini) '
            'yaparız. Örneğin <span class="m">n</span> kullanıcıdan <span class="m">k</span>\'sı tıkladıysa, tıklama '
            'olasılığı <span class="m">p</span> için <em>en çok olabilirlik</em> kestirimi, yani gözlenen veriyi en olası '
            'kılan değer, gözlenen orandır: <span class="m">p̂ = k / n</span> (p şapka). İkinci adım kestirimin '
            'belirsizliğini ölçmektir. Oran için standart hata <span class="m">√(p̂(1 − p̂)/n)</span>\'dir ve '
            'yaklaşık %95 güven aralığı <span class="m">p̂ ± 1,96 · SH</span> ile verilir (SH: standart hata). 1,96 '
            'çarpanı normal dağılımdan gelir: değerlerin %95\'i merkezden en çok 1,96 standart sapma uzaktadır. Örneklem '
            'çok kez yenilense bu yolla kurulan aralıkların yaklaşık %95\'i gerçek <span class="m">p</span>\'yi içerir. '
            'Üçüncü adım <em>hipotez testidir</em>: "fark yok" diyen sıfır hipotezi doğru varsayılır ve gözlenen sonucun '
            'bu varsayımla ne kadar bağdaştığına bakılır. Bağdaşmanın ölçüsü örnekten sonra tanımlanan p değeridir; '
            'genellikle 0,05\'ten küçükse (%5 anlamlılık düzeyi) sıfır hipotezi reddedilir.',
            ('ornek', 'A/B testi: yeni model gerçekten daha mı iyi?', '<p>Yeni öneri modelinin tıklamayı artırıp '
             'artırmadığı soruluyor. Kullanıcılar rastgele iki gruba ayrılıyor. Eski model (A): 2000 kullanıcıdan '
             '200 tıklama; yeni model (B): 2000 kullanıcıdan 250 tıklama (değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kestirimler.</strong> <span class="m">p̂<sub>A</sub> = 200/2000 = 0,100</span>, '
             '<span class="m">p̂<sub>B</sub> = 250/2000 = 0,125</span>; fark <span class="m">0,025</span>.</li>'
             '<li><strong>Farkın standart hatası.</strong> '
             '<span class="m">√(0,1·0,9/2000 + 0,125·0,875/2000) = √(9,97·10<sup>−5</sup>) ≈ 0,00998</span>.</li>'
             '<li><strong>%95 güven aralığı.</strong> '
             '<span class="m">0,025 ± 1,96 · 0,00998</span> → yaklaşık <span class="m">[0,0054; 0,0446]</span>. '
             'Aralık 0\'ı içermiyor.</li>'
             '<li><strong>Test.</strong> Sıfır hipotezi <span class="m">H<sub>0</sub>: p<sub>A</sub> = p<sub>B</sub></span>. '
             'Ortak oran <span class="m">450/4000 = 0,1125</span>; standart hata '
             '<span class="m">√(0,1125 · 0,8875 · (1/2000 + 1/2000)) ≈ 0,00999</span>.</li>'
             '<li><strong>z istatistiği.</strong> <span class="m">z = 0,025 / 0,00999 ≈ 2,50</span>.</li>'
             '<li><strong>p değeri.</strong> İki yönlü <span class="m">p = 2 · P(Z &gt; 2,50) ≈ 0,012</span>.</li></ol>'
             '<p>p = 0,012 &lt; 0,05 olduğu için sıfır hipotezi %5 düzeyinde reddedilir: iki model aynı olsaydı bu '
             'kadar büyük bir fark rastlantıyla yalnızca yaklaşık yüzde 1,2 olasılıkla görülürdü. Güven aralığı '
             'daha fazla şey söyler: fark 0,5 ile 4,5 yüzde puan arasında olabilir; yani artış gerçek '
             'olabilir ama küçüktür. Karar verirken bu etkinin maliyetine değip değmediğine de bakılır.</p>'),
            ('tanim', 'p değeri', '<p>Sıfır hipotezi doğruysa, gözlenen kadar ya da daha uç bir sonucun görülme '
             'olasılığı. Küçük p değeri, sıfır hipotezi altında veriyi şaşırtıcı kılar; '
             'sıfır hipotezinin doğru olma olasılığı <em>değildir</em>.</p>'),
            ('hata', '<p>"p = 0,012, yani yeni modelin daha iyi olma olasılığı %98,8" demek. p değeri hipotezin '
             'olasılığı değildir; hipotezlerin olasılığını hesaplamak için Bayesçi çıkarım ve bir önsel gerekir. '
             'Ayrıca aynı veride yüzlerce karşılaştırma yapıp yalnız p &lt; 0,05 olanı rapor etmek (p-hacking, çoklu '
             'test) sahte bulgu üretir: 20 bağımsız testin hiçbirinde gerçek fark yokken en az birinin '
             '"anlamlı" çıkma olasılığı <span class="m">1 − 0,95<sup>20</sup> ≈ 0,64</span>\'tür.</p>'),
        ]),
    ],
    ozet=[
        'Olasılık süreçten sonuca, istatistik sonuçtan sürece gider; kestirim ve test, örneklemden gelen sayının '
        'rastgele değiştiğini hesaba katar.',
        'Bayes kuralı <span class="m">P(hasta | pozitif)</span>\'i <span class="m">P(pozitif | hasta)</span>\'ten '
        'çıkarır; nadir bir hastalıkta pozitif testlerin çoğu yanlış alarm olabilir, çünkü taban oranı sonucu belirler.',
        'Beklenen değer merkezi, varyans yayılmayı ölçer; <span class="m">n</span> gözlemin ortalamasının standart hatası '
        '<span class="m">σ/√n</span>\'dir ve merkezi limit teoremi sayesinde ortalama yaklaşık normaldir.',
        'Nokta kestirimi tek bir sayı verir; güven aralığı kestirimin belirsizliğini, hipotez testi ise farkın '
        'rastlantı olup olmadığını söyler.',
        'p değeri sıfır hipotezinin olasılığı değildir; çoklu test ve p-hacking sahte bulgu üretir. Ders, makine '
        'öğrenmesi, veri bilimi ve olasılıksal grafik modellerin temelidir.',
    ],
    sorular=[
        ('Bir hastalığın taban oranı %2, testin duyarlılığı 0,80, özgüllüğü 0,90. Testi pozitif çıkan birinin hasta '
         'olma olasılığı nedir?',
         '10 000 kişide 200 hasta ve 9 800 sağlıklı vardır. Doğru pozitif: <span class="m">200 · 0,80 = 160</span>. '
         'Yanlış alarm: <span class="m">9 800 · 0,10 = 980</span>. '
         '<span class="m">P = 160 / (160 + 980) = 160/1140 ≈ 0,140</span>. Duyarlılık yüksek olsa da pozitif çıkanların '
         'yalnızca yaklaşık %14\'ü hastadır.'),
        ('İki hilesiz zarın toplamı <span class="m">S</span> için <span class="m">E[S]</span> ve '
         '<span class="m">Var(S)</span> nedir? Bir zarın varyansının 35/12 olduğunu kullanın.',
         'Beklenen değer toplamadır: <span class="m">E[S] = 3,5 + 3,5 = 7</span>. Zarlar bağımsız olduğu için '
         'varyanslar da toplanır: <span class="m">Var(S) = 35/12 + 35/12 = 35/6 ≈ 5,83</span>.'),
        ('Beş ölçüm: 4, 6, 5, 7, 8. Ortalamayı, örnek standart sapmasını (paydası <span class="m">n − 1</span>) ve '
         'ortalamanın standart hatasını hesaplayın.',
         'Ortalama <span class="m">30/5 = 6</span>. Sapmaların kareleri: 4, 0, 1, 1, 4; toplam 10. Örnek varyansı '
         '<span class="m">10/4 = 2,5</span>, standart sapma <span class="m">≈ 1,58</span>. Standart hata '
         '<span class="m">1,58/√5 ≈ 0,71</span>.'),
        ('Bir para 100 atışta 60 kez yazı geliyor. Yazı olasılığı için %95 güven aralığını ve '
         '<span class="m">H<sub>0</sub>: p = 0,5</span> için z istatistiğini bulun. Para hileli midir?',
         'Aralık için <span class="m">SH = √(0,6 · 0,4 / 100) ≈ 0,049</span>; '
         '<span class="m">0,6 ± 1,96 · 0,049</span> → yaklaşık <span class="m">[0,504; 0,696]</span>. Test için sıfır '
         'hipotezi altında standart hata <span class="m">√(0,5 · 0,5 / 100) = 0,05</span>; '
         '<span class="m">z = (0,6 − 0,5) / 0,05 = 2</span>, iki yönlü <span class="m">p ≈ 0,046</span>. Kanıt '
         'sınırdadır: %5 düzeyinde red var, ama p 0,05\'e çok yakın ve aralığın alt ucu 0,5\'e çok yakın. Tek bir '
         'deneyle "hileli" demek için erken; deney tekrarlanmalıdır.'),
        ('Bir makale "p = 0,03" bulmuş ve "sonuç %97 olasılıkla doğru" diyor. Neden yanlış?',
         'p değeri, sıfır hipotezi doğruyken bu kadar uç verinin görülme olasılığıdır, hipotezin doğru olma '
         'olasılığı değil. Hipotezin olasılığı için önsel olasılık da gerekir (Bayes kuralı); önsel olasılığı düşük '
         'bir hipotezde p = 0,03 bile hipotezi çoğu zaman doğru kılmaz.'),
        ('Bir araştırmacı aynı veri kümesinde 20 farklı özelliği sonuçla ayrı ayrı karşılaştırıyor ve 0,05 düzeyinde '
         'bir test uyguluyor; gerçekte hiçbir özelliğin etkisi yok. Kaç "anlamlı" sonuç beklenir, en az bir tanesi '
         'çıkma olasılığı nedir? Ne yapılmalıdır?',
         'Beklenen sayı <span class="m">20 · 0,05 = 1</span>. Testler bağımsız sayılırsa en az bir tanesi çıkma olasılığı '
         '<span class="m">1 − 0,95<sup>20</sup> ≈ 0,64</span>. Test sayısı baştan belirtilmeli ve düzeltme '
         'uygulanmalıdır (örneğin Bonferroni: her testte <span class="m">0,05/20 = 0,0025</span> eşiği); bulgu '
         'ayrı bir veriyle doğrulanmalıdır.'),
    ],
    ileri=[
        'L. Wasserman, <em>All of Statistics</em> (2004): olasılığı ve çıkarımı kısa ve yoğun biçimde anlatır; '
        'kestirim ve hipotez testi bölümleri bu notun ikinci yarısını derinleştirir.',
        'M. DeGroot ve M. Schervish, <em>Probability and Statistics</em> (4. baskı, 2012): bu notun konularını ders '
        'kitabı düzeyinde, çok sayıda çözümlü örnekle işler.',
        'J. Blitzstein ve J. Hwang, <em>Introduction to Probability</em> (2. baskı, 2019): Bayes kuralı ve koşullu '
        'olasılık gibi kavramları sezgisel örneklerle ve bol alıştırmayla verir.',
    ],
)
