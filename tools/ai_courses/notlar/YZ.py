# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 2 ders notu, Yapay Zekâ: akıllı etmen ve rasyonellik, durum uzayında A* araması, belirsizlik altında karar, çözümlü örnekler.',
    lead=('Bir depo robotuna A rafından B rafına gitmesini söylediğimizde robotun elinde bir harita, bir hedef ve '
          'yüzlerce olası yol vardır. Yolu biz çizmeyiz; robot kendisi seçer. Yapay zekâ bu seçmenin dersidir: çevreyi '
          'algılayan, hedefe en uygun eylemi bulan bir <em>etmen</em> tasarlamak. Seçim bazen yolları aramakla, bazen '
          'mantıksal çıkarımla, bazen de eksik bilgiyle olasılık hesaplamakla yapılır. Bu not dersi tanıtır ve '
          'üç çekirdek fikrini küçük, elle hesaplanabilen örneklerle gösterir.'),
    ciktilar=[
        ('Etmen ve çevre', 'Bir problemi algılayıcı, eyleyici, çevre ve başarım ölçütüyle tanımlamak; çevreyi '
                           'gözlemlenebilirlik ve belirlilik gibi özelliklerine göre sınıflandırmak.'),
        ('Rasyonellik', 'Basit bir etmenin başarımını bir ölçütle hesaplamak ve iki etmeni bu ölçüte göre karşılaştırmak.'),
        ('Arama', 'Küçük bir çizgede genişlik öncelikli aramanın ve A* aramanın adımlarını elle yürütmek; sezgisel '
                  'fonksiyonun kabul edilebilirliğini denetlemek.'),
        ('Belirsizlik', 'Bayes kuralıyla bir inancı yeni bir gözlemle güncellemek ve beklenen faydası en yüksek '
                        'eylemi seçmek.'),
        ('Dersin yeri', 'Yapay zekâyı makine öğrenmesi, uzman sistemler, optimizasyon ve çok etmenli sistemlerden '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Yapay zekâ dersi tek bir algoritmayı değil, bir bakış açısını öğretir: akıllı davranışı bir <em>etmenin</em> '
        'çevresiyle kurduğu döngü olarak görmek. Etmen algılar, bildiklerine bakarak bir eylem seçer, eylemi uygular '
        've çevre değişir. Dersin geri kalanı, "seçer" sözcüğünün arkasına neyin konabileceğini sıralar: durumları '
        'sistemli biçimde aramak, kurallardan sonuç çıkarmak, olasılıkla akıl yürütmek ya da bir eylem dizisi planlamak.',
        'Bu bakışın iki sonucu önemlidir. Birincisi, "akıllı" sözcüğü bir ölçüte bağlanır: etmen, kendisine verilen '
        'başarım ölçütünü en büyük yapmaya çalışıyorsa rasyoneldir. İnsan gibi düşünüp düşünmediği ikinci planda kalır. '
        'İkincisi, aynı etmen çerçevesi çok farklı problemleri aynı dille anlatır: bir satranç motoru, bir rota '
        'planlayıcı ve bir tanı sistemi, algıladıklarına göre eylem seçen etmenlerdir; yalnız çevreleri ve ölçütleri '
        'farklıdır.',
        ('h3', 'Her problem bir çevreyle başlar'),
        'Bir probleme algoritma seçmeden önce çevresi sorgulanır. Etmen çevreyi tam görebiliyor mu? Eylemin sonucu kesin '
        'mi, yoksa şansa mı bağlı? Çevre etmen düşünürken değişiyor mu? Bu soruların yanıtı hangi tekniğin işe '
        'yarayacağını belirler: tam görülen, belirli bir çevrede arama yeter; kısmen görülen ya da rastlantılı bir '
        'çevrede olasılık gerekir. Aşağıdaki üç çekirdek bölüm bu sırayı izler: önce etmen ve ölçüt, sonra arama, '
        'sonra belirsizlik.',
    ],
    cekirdek=[
        dict(baslik='Akıllı etmen ve rasyonellik', govde=[
            'Etmen, çevresini <em>algılayıcılarla</em> algılayan ve onu <em>eyleyicilerle</em> etkileyen her şeydir. '
            'Etmenin davranışı bir <em>etmen fonksiyonudur</em>: o ana kadarki algılar dizisinden bir eyleme giden eşleme. '
            'Bir etmeni tanımlamanın kalıbı PEAS adıyla bilinir (İngilizce performance, environment, actuators, sensors): başarım ölçütü, çevre, eyleyiciler, algılayıcılar.',
            ('tanim', 'Rasyonel etmen', 'Her algı dizisi için, o ana kadar edindiği bilgiyle <strong>başarım ölçütünün '
             'beklenen değerini en büyük yapan</strong> eylemi seçen etmendir. Rasyonellik her şeyi bilmek '
             'ya da hiç hata yapmamak demek değildir; eldeki bilgiyle en iyisini yapmaktır.'),
            ('tablo', ['Öğe', 'Robot süpürge örneği'],
             [['Başarım ölçütü', 'her adımın sonunda temiz karelerin sayısı'],
              ['Çevre', 'iki kareli bir oda (A ve B), kareler kirli ya da temiz'],
              ['Eyleyiciler', 'emmek, öbür kareye geçmek'],
              ['Algılayıcılar', 'bulunduğu kare ve o karenin kirli olup olmadığı']]),
            ('ornek', 'Üç etmeni ölçütle karşılaştırmak', '<p>Oda iki kareden oluşuyor. Robot <strong>A</strong>\'da '
             'başlıyor ve ikisi de kirli. Dört zaman adımı var; her adımın sonunda temiz kare sayısı puan olarak '
             'yazılıyor. Üç etmeni deniyoruz:</p>'
             '<ol class="nt-steps">'
             '<li><strong>Refleks etmen:</strong> bulunduğu kare kirliyse emer, değilse öbür kareye geçer. '
             '1. adım: A\'yı emer, temiz kare 1. 2. adım: B\'ye geçer, temiz 1. 3. adım: B\'yi emer, temiz 2. '
             '4. adım: A\'ya geçer, temiz 2. Toplam <span class="m">1 + 1 + 2 + 2 = 6</span>.</li>'
             '<li><strong>Hep emen etmen:</strong> yerinden kımıldamaz, A\'yı emer. Her adımda temiz kare 1. '
             'Toplam <span class="m">4 × 1 = 4</span>.</li>'
             '<li><strong>Hep geçen etmen:</strong> hiç emmez. Temiz kare hep 0. Toplam <span class="m">0</span>.</li></ol>'
             '<p>Ölçüte göre sıralama refleks etmen (6), hep emen (4), hep geçen (0) olur. Basit bir kural bile '
             'ölçütü iyi karşıladığında rasyoneldir; ama aynı kural başka bir çevrede, örneğin kirin yeniden '
             'biriktiği bir odada, aynı başarımı vermeyebilir. Etmenin değeri çevresiyle birlikte ölçülür.</p>'),
            'Çevrenin özellikleri etmenin ne kadar karmaşık olması gerektiğini söyler. Dört sık sorulan soruyu iki '
            'çevre için karşılaştıralım.',
            ('tablo', ['Özellik', 'Satranç', 'Taksi sürmek'],
             [['Çevre tam görülüyor mu?', 'evet, tahta ortada', 'hayır, diğer sürücülerin niyeti görülmez'],
              ['Eylemin sonucu kesin mi?', 'evet', 'hayır, trafik ve yol rastlantılı'],
              ['Çevre etmen düşünürken değişir mi?', 'hayır (saat yoksa)', 'evet, trafik akar'],
              ['Durumlar ayrık mı?', 'evet', 'hayır, konum ve hız sürekli']]),
            'Satranç bu yüzden arama için elverişlidir; taksi sürmek ise algı, tahmin ve olasılık gerektirir. Dersin '
            'sıralaması da böyledir: önce tam görülen, belirli çevreler, sonra belirsizlik.',
            ('hata', '<p>Başarım ölçütünü, istediğimizi değil kolay ölçtüğümüzü ödüllendirecek biçimde seçmek. '
             'Yukarıdaki robota "emilen kir miktarı" için puan verirsek, kiri döküp yeniden emen bir robot en yüksek '
             'puanı alır ve oda hiç temizlenmez. Ölçüt, çevrede istenen durumu (temiz kare) ödüllendirmeli, etmenin '
             'nasıl davrandığını değil.</p>'),
        ]),
        dict(baslik='Durum uzayında arama ve A*', govde=[
            'Çevre tam görülüyor ve eylemler kesinse etmen sonucu zihninde deneyebilir. Problem bir <em>durum '
            'uzayı</em> olarak kurulur: başlangıç durumu, her durumdaki eylemler ve maliyetleri, bir hedef sınaması. '
            'Çözüm, başlangıçtan hedefe giden bir eylem dizisidir; arama bu diziyi bulmak için durumları sistemli '
            'biçimde açar. Bilgisiz aramalar hedefin ne kadar uzakta olduğunu bilmez. Genişlik öncelikli arama (BFS) başlangıca önce bir, sonra iki, sonra üç eylem uzaklıktaki durumlara bakar ve en az eylemli yolu bulur; düzgün maliyetli arama her adımda başlangıçtan en ucuza varılan durumu açar ve en ucuz yolu bulur. <strong>A*</strong> ise hedefe ne kadar kaldığını tahmin eden '
            'bir sezgisel fonksiyondan yararlanır.',
            ('tanim', 'A* araması', 'Her düğüm için <span class="m">f(n) = g(n) + h(n)</span> hesaplanır; burada '
             '<span class="m">g(n)</span> başlangıçtan n\'ye şimdiye kadarki maliyet, <span class="m">h(n)</span> n\'den '
             'hedefe kalan maliyetin tahminidir. Her adımda <span class="m">f</span> değeri en küçük düğüm açılır. '
             '<span class="m">h</span> gerçek maliyeti hiçbir zaman fazla tahmin etmiyorsa (<em>kabul edilebilir</em>) '
             've daha ucuz yolu bulunan düğüm yeniden açılıyorsa A* en ucuz yolu bulur.'),
            ('ornek', 'Dört düğümlü bir çizgede A*', '<p>Çizgede kenar maliyetleri: S–A 1, S–B 4, A–B 2, A–G 12, '
             'B–G 5. Başlangıç S, hedef G. Sezgisel değerler <span class="m">h(S) = 7, h(A) = 6, h(B) = 5, '
             'h(G) = 0</span>. Gerçek kalan maliyetler S için 8, A için 7, B için 5 olduğundan hiçbir h değeri onu '
             'aşmaz: h kabul edilebilir.</p>'
             '<ol class="nt-steps">'
             '<li><strong>S açılır</strong> (<span class="m">f = 0 + 7 = 7</span>). Komşular: A, '
             '<span class="m">g = 1, f = 1 + 6 = 7</span>; B, <span class="m">g = 4, f = 4 + 5 = 9</span>.</li>'
             '<li><strong>A açılır</strong> (en küçük f = 7). B\'ye A üzerinden gidiş '
             '<span class="m">g = 1 + 2 = 3</span> daha ucuzdur: <span class="m">f = 3 + 5 = 8</span>. '
             'G, <span class="m">g = 1 + 12 = 13, f = 13</span>.</li>'
             '<li><strong>B açılır</strong> (<span class="m">f = 8</span>). G\'ye B üzerinden '
             '<span class="m">g = 3 + 5 = 8, f = 8</span>; önceki 13\'ten iyi.</li>'
             '<li><strong>G açılır</strong> (<span class="m">f = 8</span>) ve hedef bulunur. Yol '
             'S → A → B → G, maliyet <span class="m">8</span>.</li></ol>'
             '<p>Karşılaştırma: BFS en az eylemli yolu arar; S → A → G (maliyet 13) ve S → B → G (maliyet 9) iki '
             'eylemlidir, 3 eylemli ama en ucuz yol (8) onun gözünde daha kötüdür. A\'yı B\'den önce açarsa 13 maliyetli yolu döndürür. Yalnız <span class="m">h</span>\'ye '
             'bakan açgözlü arama S\'den sonra h\'si küçük olan B\'yi seçer ve G\'ye 9 maliyetle varır. A* ise '
             'g ile h\'yi toplayarak en ucuz yolu, 8\'i, bulur.</p>'),
            ('h3', 'Sezgisel fonksiyon nasıl seçilir?'),
            'İyi bir h, gerçeğe yakın ama onu aşmayan bir tahmindir. Izgarada dört yöne birer kare ilerleyen bir robot için Manhattan uzaklığı (satır farkı + sütun farkı) kabul edilebilir bir tahmindir, çünkü engeller yolu ancak uzatır. 8-bulmacada 3 × 3 tahtadaki sekiz taş, boş kareye kaydırılarak istenen dizilişe getirilir; burada da her taşın hedefine Manhattan uzaklığı toplanır. h ne kadar gerçeğe yakınsa '
            'A* o kadar az düğüm açar. h hep 0 olursa A* düzgün maliyetli aramaya dönüşür.',
            ('hata', '<p>Sezgisel fonksiyonu "iyi tahmin olsun" diye cömert seçmek. Yukarıdaki çizgede '
             '<span class="m">h(B)</span> 5 yerine 12 alınırsa B\'nin f değeri 15\'e çıkar. A açılınca G, '
             '<span class="m">f = 13</span> ile B\'den (<span class="m">f = 3 + 12 = 15</span>) önce açılır ve A* '
             'maliyeti 13 olan yolu döndürür; oysa en ucuz yol 8\'dir. Gerçek maliyeti aşan h en ucuz yolu '
             'kaçırtabilir.</p>'),
        ]),
        dict(baslik='Belirsizlik altında karar', govde=[
            'Gerçek çevrelerde algılayıcılar gürültülüdür, durumun tamamı görünmez. Etmen yalnız bir <em>inanç</em> '
            'taşır: olası durumlar üzerinde bir olasılık dağılımı. Yeni bir gözlem geldiğinde inanç <strong>Bayes '
            'kuralıyla</strong> güncellenir; ardından etmen, sonuçlarının faydasına bakarak eylem seçer.',
            ('tanim', 'Bayes kuralı ve beklenen fayda', '<p><span class="m">P(H | G) = P(G | H) · P(H) / P(G)</span>; '
             'burada H bir varsayım (örneğin "önümde engel var"), G gözlemdir. Bir eylemin <strong>beklenen '
             'faydası</strong>, her sonucun faydasının olasılığıyla çarpılıp toplanmasıdır: '
             '<span class="m">EF(a) = Σ P(s) · U(s, a)</span>. Rasyonel etmen EF\'si en büyük eylemi seçer.</p>'),
            ('ornek', 'Engel algılayan robot', '<p>Bir robotun önünde engel bulunma olasılığı '
             '<span class="m">P(E) = 0,2</span>. Ön algılayıcı engel varken %90, engel yokken %10 oranında alarm '
             'verir. Alarm çaldı. (Değerler temsilidir.)</p>'
             '<ol class="nt-steps">'
             '<li><strong>Alarmın olasılığı.</strong> <span class="m">P(alarm) = 0,9 · 0,2 + 0,1 · 0,8 = '
             '0,18 + 0,08 = 0,26</span>.</li>'
             '<li><strong>Güncelleme.</strong> <span class="m">P(E | alarm) = 0,18 / 0,26 ≈ 0,69</span>. '
             'İnanç 0,20\'den 0,69\'a çıktı.</li>'
             '<li><strong>Faydalar.</strong> Fren yapmak, engel yoksa 1 birim kayıp (gereksiz duruş); engel varsa 0. '
             'Devam etmek, engel varsa 100 birim kayıp (çarpma); engel yoksa 0.</li>'
             '<li><strong>Beklenen faydalar.</strong> <span class="m">EF(fren) = −1 · 0,31 ≈ −0,31</span>; '
             '<span class="m">EF(devam) = −100 · 0,692 ≈ −69,2</span>. Robot frene basar.</li>'
             '<li><strong>İkinci alarm.</strong> İlk alarmdan sonra engelin var olma olasılığının yok olma olasılığına oranı 0,18/0,08 = 2,25\'tir. Alarm, engel varken yokken olduğundan 90/10 = 9 kat sık çalar; iki alarmın hataları birbirinden bağımsızsa ikinci alarm oranı 9 ile çarpar: 2,25 × 9 = 20,25, yani <span class="m">P(E) = 20,25/21,25 ≈ 0,95</span>.</li></ol>'
             '<p>Fren kararı küçük bir inançta bile doğrudur. İki kayıp <span class="m">100p = 1 − p</span> iken eşitlenir; devam etmek yalnız '
             '<span class="m">P(E) &lt; 1/101 ≈ 0,01</span> iken daha iyidir. Çarpmanın maliyeti büyük olduğu '
             'için robot, engelden emin olmasa da yavaşlar.</p>'),
            'Burada üç şey birbirine bağlanır: gözlem inancı değiştirir, fayda sonuçları değerlendirir, rasyonel '
            'etmen ikisini birlikte tartar. Bu çerçeve Bayes ağlarına, Markov karar süreçlerine ve pekiştirmeli '
            'öğrenmeye genişler.',
            ('hata', '<p>Alarm çalınca engeli kesin saymak ya da "alarm %90 doğru, demek ki engel %90 olası" '
             'demek. %90 değeri <span class="m">P(alarm | engel)</span>\'dir, <span class="m">P(engel | alarm)</span> '
             'değil; ikisi arasındaki fark ön olasılıktır. Burada ön olasılık 0,2 olduğundan sonuç 0,69 çıktı; '
             'engel çok seyrek olsaydı aynı alarm çok daha az güven verirdi.</p>'),
        ]),
    ],
    ozet=[
        'Yapay zekâ, çevresini algılayıp eylem seçen etmenleri inceler; etmen PEAS ile tanımlanır: başarım ölçütü, '
        'çevre, eyleyiciler, algılayıcılar.',
        'Rasyonel etmen, eldeki bilgiyle başarım ölçütünün beklenen değerini en büyük yapan eylemi seçer; '
        'ölçüt yanlış seçilirse etmen yanlış şeyi iyi yapar.',
        'Tam görülen, belirli çevrelerde problem durum uzayı olarak kurulur; BFS en az eylemli, düzgün maliyetli '
        'arama en ucuz yolu bulur, A* ise sezgisel fonksiyonla aramayı daraltır.',
        'Sezgisel fonksiyon gerçek maliyeti aşmıyorsa (kabul edilebilir) A* en ucuz yolu verir; aşıyorsa '
        'verdiği yol en ucuz olmayabilir.',
        'Belirsizlikte etmen inancı Bayes kuralıyla günceller ve beklenen faydası en yüksek eylemi seçer; '
        'ön olasılık ve eylemlerin maliyeti karar kadar önemlidir.',
    ],
    sorular=[
        ('Bir bahçe sulama robotunun PEAS tanımını yazın ve çevresini dört özelliğe göre (tam görülür mü, '
         'belirli mi, ayrık mı, etmen düşünürken değişir mi) niteleyin.',
         'Başarım ölçütü: toprağın nemi istenen aralıkta kalan zaman, harcanan su. Eyleyiciler: vana, tekerlekler. '
         'Algılayıcılar: nem ve yağmur algılayıcısı, konum. Çevre: yağmur ve güneşe bağlı olduğundan kısmen '
         'görülür, rastlantılı, sürekli ve etmen düşünürken değişen bir çevredir.'),
        ('Refleks etmen ("kirliyse emer, değilse öbür kareye geçer") iki karelik odada B\'de başlıyor; B temiz, A '
         'kirli. Her adımda temiz kare sayısı puan, dört adım. Toplam puan kaç olur?',
         '1. adım: B temiz, A\'ya geçer; temiz kare 1 (B). 2. adım: A kirli, emer; temiz 2. 3. adım: A temiz, '
         'B\'ye geçer; temiz 2. 4. adım: A\'ya geçer; temiz 2. Toplam <span class="m">1 + 2 + 2 + 2 = 7</span>.'),
        ('Her durumda 3 eylem bulunan bir ağaçta hedef 4. derinlikte. BFS en kötü durumda kaç düğüm üretir?',
         'Derinlik 0\'dan 4\'e düğüm sayıları 1, 3, 9, 27, 81\'dir. Toplam '
         '<span class="m">1 + 3 + 9 + 27 + 81 = 121</span>. Bu sayı derinlikle üstel büyür: derinlik 8\'de '
         '9841 olur; bu yüzden sezgisel arama gerekir.'),
        ('8-bulmacada başlangıç durumu "2 8 3 / 1 6 4 / 7 _ 5" (satırlar / ile ayrılmıştır, _ boş karedir), hedef "1 2 3 / 8 _ 4 / 7 6 5" ise yanlış '
         'yerdeki taşların sayısını ve Manhattan toplamını bulun.',
         'Yanlış yerdeki taşlar 2, 8, 1 ve 6\'dır: sayı 4. Manhattan: 2 bir sütun uzakta (1), 8 iki kare (2), '
         '1 bir kare (1), 6 bir kare (1); 3, 4, 5 ve 7 yerindedir. Toplam <span class="m">1 + 2 + 1 + 1 = 5</span>. '
         'Manhattan sayımı yanlış yerdeki taş sayısından büyük (5 &gt; 4) ve gerçek maliyeti aşmaz; ikisi de '
         'kabul edilebilirdir, ama Manhattan daha bilgilidir.'),
        ('Bir hırsız alarmı için P(hırsız) = 0,01; hırsız varken alarm olasılığı 0,95, yokken 0,05. Alarm '
         'çaldığında hırsızlık olasılığı kaçtır? Sonucu sezgiyle karşılaştırın.',
         '<span class="m">P(alarm) = 0,95 · 0,01 + 0,05 · 0,99 = 0,0095 + 0,0495 = 0,059</span>. '
         '<span class="m">P(hırsız | alarm) = 0,0095 / 0,059 ≈ 0,16</span>. Alarm %95 duyarlı olsa da olay çok '
         'seyrek olduğu için yalnız yaklaşık altıda bir ihtimalle hırsız vardır.'),
        ('Yağmur olasılığı 0,3. Şemsiye almanın faydası: yağmurda 0, yağmursuzda −1 (taşımak zahmet). Almamanın '
         'faydası: yağmurda −10, yağmursuzda 0. Hangisi seçilir? Hangi yağmur olasılığından sonra şemsiye '
         'alınmaya değer?',
         '<span class="m">EF(al) = −1 · 0,7 = −0,7</span>; <span class="m">EF(alma) = −10 · 0,3 = −3</span>. '
         'Şemsiye alınır. Eşitlik <span class="m">10p = 1 − p</span> iken olur, yani '
         '<span class="m">p = 1/11 ≈ 0,09</span>; olasılık bunun üstündeyse almak daha iyidir.'),
    ],
    ileri=[
        'S. Russell ve P. Norvig, <em>Artificial Intelligence: A Modern Approach</em> (4. baskı, 2020): etmen çerçevesini, '
        'aramayı ve olasılıklı akıl yürütmeyi derse en yakın kitap düzeyinde anlatır; bu notun etmen ve PEAS dili '
        'buradan gelir.',
        'D. Poole ve A. Mackworth, <em>Artificial Intelligence: Foundations of Computational Agents</em> (3. baskı, 2023): '
        'aynı konuları etmen bakışıyla ve çok sayıda çözümlü örnekle işler.',
        'N. Nilsson, <em>The Quest for Artificial Intelligence</em> (2010): alanın tarihini, fikirlerin nereden '
        'geldiğini okunaklı biçimde anlatır.',
    ],
)
