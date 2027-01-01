# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 28 ders notu, Bilgi Erişimi ve Öneri Sistemleri: ters dizin ve puanlama, sıralamayı değerlendirme, işbirlikçi süzme ve matris ayrıştırma, çözümlü örnekler.',
    lead=('Bir arama kutusuna iki sözcük yazdığımızda yanıt milisaniyeler içinde gelir; oysa arkada milyonlarca belge '
          'vardır ve hepsini tek tek okumak imkânsızdır. Bir video platformu ise biz hiçbir şey yazmadan bize bir sonraki '
          'videoyu önerir. İki sistem de sıralı bir liste üretir ve işin zor yanı listenin ilk birkaç satırını doğru '
          'kurmaktır. Bu not dersi tanıtır ve üç çekirdek fikrini küçük, elle hesaplanabilen örneklerle gösterir: '
          'belgeleri hızlı bulduran ters dizin, listeyi ölçen sıralama ölçütleri ve geçmişten öneri üreten işbirlikçi '
          'süzme.'),
    ciktilar=[
        ('Ters dizin', 'Küçük bir belge koleksiyonu için ters dizini kurmak ve iki terimli bir Boole sorgusunu liste '
                       'kesişimiyle yanıtlamak.'),
        ('Puanlama', 'Terim sıklığı ve ters belge sıklığıyla belgeleri puanlayıp sıralamak.'),
        ('Sıralama ölçütleri', 'Bir sıralı liste için P@k, duyarlılık, AP ve NDCG değerlerini elle hesaplamak.'),
        ('Öneri', 'Kullanıcı-ürün puan tablosundan komşu tabanlı tahmin yapmak ve matris ayrıştırmanın bir '
                  'gradyan adımını uygulamak.'),
        ('Dersin yeri', 'Bilgi erişimini veri madenciliği, doğal dil işleme, makine öğrenmesi ve sosyal ağ '
                        'analizinden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Bilgi erişiminde elimizde bir belge koleksiyonu ve kullanıcının aklındaki bir ihtiyaç vardır. İhtiyaç çoğu zaman '
        'birkaç sözcüklük bir sorgu olarak dile getirilir ve belirsizdir: "jaguar" yazan kişi hayvanı mı, otomobili mi '
        'arıyor? Sistem bu yüzden "doğru yanıtı" değil, "ilgili olma ihtimali en yüksek belgeleri en üstte" veren bir '
        'sıra üretir. Başarı, ilgili belgelerin listenin başına ne kadar yakın durduğuyla ölçülür.',
        'Dersin ilk yarısı bu sorunun iki bileşenini işler. <strong>Hız</strong>: milyonlarca belgeyi taramadan '
        'yalnızca sorgudaki terimleri içerenlere ulaşmak için ters dizin kurulur. <strong>Sıra</strong>: bulunan '
        'belgeler puanlanır (TF-IDF, BM25; ikisi de aşağıda açıklanır) ve ilgililik tahminine göre dizilir. İkinci yarıda sorgu ortadan kalkar; öneri '
        'sistemi kullanıcının geçmiş davranışından ne isteyeceğini kestirmeye çalışır.',
        ('h3', 'Bu ders neden makine öğrenmesi dersi değildir?'),
        'Makine öğrenmesinde başarı çoğunlukla tek tek örneklerde doğru tahmin etmektir. Burada tek tek tahmin değil, '
        'listenin düzeni önemlidir: kullanıcı ilk üç sonuca bakar, yüzüncüye bakmaz. Bu yüzden doğruluk yerine '
        'sıra duyarlı ölçütler kullanılır. Öğrenme yöntemleri derste elbette vardır (öğrenerek sıralama, matris '
        'ayrıştırma), ama problemi kuran şey sıralanmış bir liste üretme zorunluluğudur.',
    ],
    cekirdek=[
        dict(baslik='Ters dizin ve puanlama', govde=[
            'Her sorguda tüm belgeleri baştan sona okumak mümkün değildir. <em>Ters dizin</em> (inverted index) bir '
            'kitabın arkasındaki dizine benzer: sözlükteki her terim için o terimi içeren belgelerin numaraları '
            'sıralı bir listede, yani <em>gönderi listesinde</em> (postings list) tutulur. Sorgu geldiğinde yalnızca '
            'sorgu terimlerinin listelerine bakılır.',
            ('tanim', 'Boole sorgusu ve liste kesişimi', '<p>"A <em>ve</em> B" sorgusu için iki gönderi listesi aynı '
             'anda taranır. İki göstericiden küçük olanı ilerletilir; numaralar eşitse belge sonuca eklenir. Adım sayısı '
             'en çok iki listenin uzunlukları toplamı kadardır; koleksiyonun bütünü taranmaz.</p>'),
            ('ornek', 'Dört belgelik bir dizin', '<p>Dört kısa belge var: '
             '<span class="m">D1</span> = "kedi süt içer, süt sever"; <span class="m">D2</span> = "köpek kemik yer"; '
             '<span class="m">D3</span> = "kedi köpek ile oynar"; <span class="m">D4</span> = "kedi süt ve balık sever". '
             'Sorgu "kedi süt".</p>'
             '<ol class="nt-steps">'
             '<li><strong>Dizin.</strong> kedi → <span class="m">{1, 3, 4}</span>; süt → '
             '<span class="m">{1, 4}</span>; köpek → <span class="m">{2, 3}</span>.</li>'
             '<li><strong>Boole VE.</strong> <span class="m">{1, 3, 4}</span> ile <span class="m">{1, 4}</span> '
             'kesiştirilir: 1 = 1 ekle; 3 &lt; 4, 3\'ü atla; 4 = 4 ekle. Sonuç <span class="m">{1, 4}</span>.</li>'
             '<li><strong>Ters belge sıklığı (idf).</strong> <span class="m">N = 4</span> belge var; '
             '<span class="m">df</span>, terimi içeren belge sayısıdır. '
             '<span class="m">idf = log<sub>10</sub>(N / df)</span>: kedi için '
             '<span class="m">log<sub>10</sub>(4/3) ≈ 0,125</span>, süt için '
             '<span class="m">log<sub>10</sub>(4/2) ≈ 0,301</span>. Nadir olan "süt" daha çok ağırlık taşır.</li>'
             '<li><strong>Terim ağırlığı.</strong> <span class="m">tf</span>, terimin o belgede kaç kez geçtiğidir (terim '
             'sıklığı). <span class="m">w = (1 + log<sub>10</sub> tf) · idf</span>. '
             'D1\'de "süt" iki kez geçer: <span class="m">1 + log<sub>10</sub> 2 ≈ 1,301</span>.</li>'
             '<li><strong>Puanlar.</strong> Belgenin puanı, sorgu terimlerinin o belgedeki ağırlıklarının toplamıdır; '
             'bu yönteme TF-IDF denir. D1: <span class="m">0,125 · 1 + 0,301 · 1,301 ≈ 0,517</span>; '
             'D4: <span class="m">0,125 + 0,301 ≈ 0,426</span>; D3 (yalnız kedi): <span class="m">0,125</span>; '
             'D2: <span class="m">0</span>.</li></ol>'
             '<p>Sıra D1, D4, D3, D2 olur. Boole sorgusu D1 ve D4\'ü eşit saydı; puanlama "süt"ü daha çok geçen D1\'i öne '
             'aldı. D2 hiçbir sorgu terimini içermediği için gönderi listelerinde hiç görülmedi bile.</p>'),
            'Gerçek sistemlerde de aynı iki adım vardır: ters dizin aday kümeyi çok hızlı daraltır, puanlama adayları '
            'sıralar. BM25, bu puanlamanın terim sıklığını doyuran (tekrar eden terimin katkısı sınırsız artmaz) ve belge '
            'uzunluğuna göre düzelten olasılıksal biçimidir; yukarıdaki toplam aynı iskeleti kullanır.',
            'Web aramasında metne bir işaret daha eklenir: sayfaya kimlerin bağlantı verdiği. '
            '<a href="Bolum_28_PageRank_Simulatoru.html">PageRank simülatöründe</a> rastgele dolaşan bir gezginin en çok '
            'hangi sayfalarda vakit geçirdiği adım adım izlenir.',
            ('hata', '<p>Her sözcüğün aynı değerde olduğunu sanmak. Bir terim koleksiyondaki bütün belgelerde geçiyorsa '
             '<span class="m">idf = log<sub>10</sub>(N/N) = 0</span> olur ve belgeyi birbirinden ayırmaz. Örnek dizinde '
             'her belgede geçen bir sözcük olsaydı, sorguya eklenmesi sıralamayı hiç değiştirmezdi. "ve", "bir" gibi '
             'sözcüklerin atılması (durak sözcükler) bu gözlemin pratik sonucudur.</p>'),
        ]),
        dict(baslik='Sıralamayı değerlendirmek', govde=[
            'Bir arama sistemi iyi mi? Bunu söylemek için sorular, belgeler ve her belgenin ilgili olup olmadığını '
            'söyleyen insan yargıları gerekir (Cranfield koleksiyonu bu yaklaşımın klasiğidir). Sistem bir sorguya '
            'sıralı bir liste verir; ölçüt bu listeyi yargılarla karşılaştırır. Sıra önemli olduğu için '
            '<a href="Bolum_03_Makine_Ogrenmesi.html">makine öğrenmesindeki</a> kesinlik (getirilenlerin ne kadarı ilgili) '
            've duyarlılık (ilgililerin ne kadarı getirildi) yeterli olmaz; listenin önüne ağırlık veren ölçütler gerekir.',
            ('tanim', 'Başlıca sıralama ölçütleri', '<p><strong>P@k</strong>: ilk <span class="m">k</span> sonucun '
             'ilgili olanlarının oranı. <strong>Duyarlılık@k</strong>: koleksiyondaki ilgili belgelerin ilk '
             '<span class="m">k</span>\'da bulunan oranı. <strong>AP</strong> (ortalama kesinlik): her ilgili belgenin '
             'sırasında hesaplanan P@k değerlerinin, koleksiyondaki toplam ilgili sayısına bölünmüş toplamı. '
             '<strong>NDCG</strong> (normalized discounted cumulative gain): dereceli ilgililik için kullanılır. '
             '<span class="m">i</span>. sıradaki belgenin derecesi <span class="m">g<sub>i</sub></span> ise sıradaki konumla '
             'azaltılmış kazanç <span class="m">DCG = Σ g<sub>i</sub> / log<sub>2</sub>(i + 1)</span> olur; NDCG bu '
             'değerin kusursuz sıralamanın DCG\'sine bölümüdür.</p>'),
            ('ornek', 'Aynı listede dört ölçüt', '<p>Bir sorgunun ilk beş sonucundan ilgili olanlar (1) ve olmayanlar '
             '(0) sırayla <span class="m">1, 0, 1, 1, 0</span>. Koleksiyonda bu sorgu için toplam 4 ilgili belge var.</p>'
             '<ol class="nt-steps">'
             '<li><strong>P@5.</strong> 5 sonucun 3\'ü ilgili: <span class="m">3/5 = 0,6</span>.</li>'
             '<li><strong>Duyarlılık@5.</strong> 4 ilgili belgenin 3\'ü getirildi: <span class="m">3/4 = 0,75</span>.</li>'
             '<li><strong>AP.</strong> İlgili belgeler 1., 3. ve 4. sırada. P@1 = 1/1, P@3 = 2/3, P@4 = 3/4. '
             '<span class="m">AP = (1 + 0,667 + 0,75) / 4 ≈ 0,604</span>. Bölen 3 değil 4\'tür: getirilemeyen ilgili belge '
             'puanı düşürür.</li>'
             '<li><strong>NDCG@5.</strong> Dereceli yargılar (3 çok ilgili, 0 ilgisiz) sırayla '
             '<span class="m">3, 0, 2, 3, 0</span>, getirilemeyen ilgili belgenin derecesi 1 olsun. '
             '<span class="m">DCG = 3/1 + 0/1,585 + 2/2 + 3/2,322 + 0/2,585 ≈ 3 + 0 + 1 + 1,292 + 0 ≈ 5,29</span>. '
             'Kusursuz sıra <span class="m">3, 3, 2, 1, 0</span>: '
             '<span class="m">3 + 1,893 + 1 + 0,431 + 0 ≈ 6,32</span>. '
             '<span class="m">NDCG ≈ 5,29 / 6,32 ≈ 0,84</span>.</li></ol>'
             '<p>(Son adımdaki yargılar temsilidir; log tabanı 2 ve kazanç doğrudan derece alınmıştır. '
             'Bazı kaynaklar kazancı <span class="m">2<sup>g</sup> − 1</span> olarak yazar.)</p>'),
            'Tek sorguda ölçüt gürültülüdür. Bu yüzden değerler onlarca ya da yüzlerce sorgu üzerinden ortalanır: '
            'AP\'nin ortalamasına MAP denir. Yalnızca ilk ilgili sonucun yeri önemliyse (ör. "tek yanıt arıyorum") '
            'ters sıra kullanılır: ilk ilgili belge 2. sıradaysa bu sorgunun değeri 1/2 olur. Bu değerin sorgular üzerinden '
            'ortalamasına MRR denir.',
            ('hata', '<p>P@k ile değerlendirirken ilk k içindeki sıranın önemsiz olduğunu unutmak. Toplam iki ilgili belge 1. ve '
             '2. sırada olsa da, 4. ve 5. sırada olsa da P@5 = 0,4\'tür. AP ise ilkinde '
             '<span class="m">(1 + 1)/2 = 1</span>, ikincisinde <span class="m">(1/4 + 2/5)/2 = 0,325</span> çıkar ve '
             'farkı gösterir.</p>'),
        ]),
        dict(baslik='İşbirlikçi süzme ve matris ayrıştırma', govde=[
            'Öneri sisteminde sorgu yoktur; elimizde kullanıcıların ürünlere verdiği puanlar (ya da izlemeler, tıklamalar) '
            'vardır. Bu veri kullanıcı × ürün tablosudur ve çoğu hücresi boştur. <em>İşbirlikçi süzme</em> '
            '(collaborative filtering) şu varsayıma dayanır: geçmişte benzer beğeniler gösteren kullanıcılar '
            'bundan sonra da benzer beğeniler gösterir. Boş hücreyi doldurmak için iki yaygın yol vardır: benzer '
            'kullanıcıların puanlarını ortalamak (komşu tabanlı) ya da tabloyu gizli etkenlere ayırmak (matris '
            'ayrıştırma).',
            ('ornek', 'Komşu tabanlı tahmin', '<p>Dört ürünü (u1–u4) puanlayan kullanıcılar: A = '
             '<span class="m">(5, 4, ?, 1)</span>, B = <span class="m">(5, 5, 4, 1)</span>, C = '
             '<span class="m">(1, 2, 5, 4)</span>. A\'nın u3\'e vereceği puanı tahmin edeceğiz.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortak ürünler.</strong> A ile B\'nin ortak puanladığı ürünler u1, u2, u4: '
             '<span class="m">A = (5, 4, 1)</span>, <span class="m">B = (5, 5, 1)</span>, '
             '<span class="m">C = (1, 2, 4)</span>.</li>'
             '<li><strong>Kosinüs benzerliği A–B.</strong> İki vektörün iç çarpımı, uzunluklarının çarpımına bölünür; değer '
             '1\'e yaklaştıkça vektörler aynı yöne bakar. <span class="m">(25 + 20 + 1) / (√42 · √51) = 46 / '
             '(6,481 · 7,141) ≈ 0,994</span>.</li>'
             '<li><strong>Kosinüs benzerliği A–C.</strong> <span class="m">(5 + 8 + 4) / (√42 · √21) = 17 / '
             '(6,481 · 4,583) ≈ 0,572</span>.</li>'
             '<li><strong>Ağırlıklı ortalama.</strong> B u3\'e 4, C 5 vermiş: '
             '<span class="m">(0,994 · 4 + 0,572 · 5) / (0,994 + 0,572) ≈ 4,37</span>.</li></ol>'
             '<p>A\'ya u3 yüksek puanla önerilir. Tahmin B\'ye daha yakındır, çünkü A\'ya daha çok benziyor.</p>'),
            ('hata', '<p>Ham puanlar üzerinde kosinüs kullanmanın bütün kullanıcıları birbirine benzer göstereceğini '
             'unutmak. Yukarıda A ile C\'nin zevkleri ters olduğu hâlde benzerlik 0,57 çıktı, çünkü bütün puanlar '
             'pozitif. Uygulamada her kullanıcının ortalama puanı önce çıkarılır (Pearson ilintisi, yani korelasyonu, ya da merkezlenmiş '
             'kosinüs); böylece "ortalamanın üstünde mi altında mı" karşılaştırılır.</p>'),
            ('h3', 'Matris ayrıştırma'),
            'Matris ayrıştırmada her kullanıcıya bir <span class="m">p<sub>u</sub></span> ve her ürüne bir '
            '<span class="m">q<sub>i</sub></span> vektörü atanır (gizli etkenler: ör. "aksiyon ağırlığı", "duygusallık"). '
            'Tahmin iç çarpımdır: <span class="m">r̂ = p<sub>u</sub> · q<sub>i</sub></span>. Vektörler, bilinen puanlardaki '
            'kare hatayı küçülterek öğrenilir. 2006\'da başlayan Netflix Prize yarışmasında öne çıkan bu fikir, gradyan inişiyle '
            '(hatayı azaltan yönde küçük adımlarla) makine öğrenmesi dersindekiyle aynı biçimde eğitilir.',
            ('ornek', 'Bir gradyan adımı', '<p>Kullanıcı vektörü <span class="m">p = (1; 0,5)</span>, ürün vektörü '
             '<span class="m">q = (2; 1)</span>, gerçek puan <span class="m">r = 4</span>, öğrenme hızı '
             '<span class="m">η = 0,1</span> (düzenlileştirme yok).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tahmin.</strong> <span class="m">r̂ = 1 · 2 + 0,5 · 1 = 2,5</span>; hata '
             '<span class="m">e = r − r̂ = 1,5</span>.</li>'
             '<li><strong>Güncelleme.</strong> <span class="m">p ← p + η e q = (1 + 0,3; 0,5 + 0,15) = (1,3; 0,65)</span>; '
             '<span class="m">q ← q + η e p = (2 + 0,15; 1 + 0,075) = (2,15; 1,075)</span> (ikisi de eski değerlerle '
             'hesaplanır).</li>'
             '<li><strong>Yeni tahmin.</strong> <span class="m">1,3 · 2,15 + 0,65 · 1,075 ≈ 3,49</span>: hata 1,5\'ten '
             '0,51\'e indi.</li></ol>'),
            'Bilinen puanların tümü üzerinde bu adım defalarca tekrarlanır. Eğitim sonunda boş bir hücrenin tahmini yine '
            'iç çarpımdır; ürünler tahminlerine göre sıralanır ve ilk birkaçı öneri olarak gösterilir. Yeni kullanıcı '
            'ya da ürünün hiç puanı yoksa vektörü öğrenilemez: soğuk başlangıç sorunu budur.',
        ]),
    ],
    ozet=[
        'Bilgi erişimi ve öneri sistemleri tek yanıt değil, sıralı bir liste üretir; başarı ilgili belgelerin listenin '
        'başına ne kadar yakın olduğuyla ölçülür.',
        'Ters dizin her terimden o terimi içeren belgelere giden listedir; Boole sorgusu liste kesişimiyle, sıralama '
        'TF-IDF ya da BM25 puanıyla yapılır.',
        'Terimin ağırlığı belgedeki sıklığıyla artar, koleksiyondaki yaygınlığıyla azalır: '
        '<span class="m">idf = log(N/df)</span>.',
        'P@k, duyarlılık, AP ve NDCG sıralı listeyi ölçer; AP ve NDCG sıra duyarlıdır, P@k değildir.',
        'İşbirlikçi süzme benzer kullanıcıların ya da gizli etkenlerin (matris ayrıştırma) boş hücreleri doldurmasına dayanır; '
        'geçmişi olmayan kullanıcı ya da ürün için soğuk başlangıç sorunu vardır.',
    ],
    sorular=[
        ('"ağaç" teriminin gönderi listesi <span class="m">{2, 5, 9, 14}</span>, "orman" teriminin listesi '
         '<span class="m">{1, 2, 9, 10, 14, 20}</span>. "ağaç VE orman" sorgusunun sonucu nedir?',
         'Listeler kesiştirilir: 2 ile 1 karşılaştırılır, 1 atlanır; 2 = 2 (ekle); 5 &lt; 9, 5 atlanır; 9 = 9 (ekle); '
         '14 &gt; 10, 10 atlanır; 14 = 14 (ekle). Sonuç <span class="m">{2, 9, 14}</span>.'),
        ('<span class="m">N = 1000</span> belgelik bir koleksiyonda bir terim 10 belgede, başka bir terim 1000 belgede '
         'geçiyor. İkisinin ters belge sıklığını (log tabanı 10) hesaplayın. Sonuçlar neyi gösterir?',
         '<span class="m">log<sub>10</sub>(1000/10) = log<sub>10</sub> 100 = 2</span> ve '
         '<span class="m">log<sub>10</sub>(1000/1000) = 0</span>. Her belgede geçen terim ayırt edici değildir; '
         'sıralamaya katkısı sıfırdır.'),
        ('Bir listede ilgililer sırayla <span class="m">0, 1, 1, 0, 1</span>; koleksiyonda toplam 3 ilgili belge var. '
         'P@5, AP ve ters sıra değerini bulun.',
         'P@5 = 3/5 = 0,6. İlgililer 2., 3. ve 5. sırada: P@2 = 1/2, P@3 = 2/3, P@5 = 3/5. '
         '<span class="m">AP = (0,5 + 0,667 + 0,6) / 3 ≈ 0,589</span>. İlk ilgili belge 2. sırada: ters sıra = 1/2.'),
        ('Dereceli yargılarla bir sistemin sırası <span class="m">2, 0, 1</span>. Kusursuz sıra '
         '<span class="m">2, 1, 0</span>. NDCG@3 kaçtır? (kazanç = derece, log tabanı 2)',
         '<span class="m">DCG = 2/1 + 0/1,585 + 1/2 = 2,5</span>. '
         '<span class="m">IDCG = 2/1 + 1/1,585 + 0 ≈ 2,631</span>. <span class="m">NDCG ≈ 2,5/2,631 ≈ 0,95</span>.'),
        ('Matris ayrıştırmada <span class="m">p = (1, 1)</span>, <span class="m">q = (2, 1)</span>, gerçek puan 5, '
         '<span class="m">η = 0,1</span>. Bir gradyan adımından sonra tahmin kaç olur?',
         'İlk tahmin <span class="m">3</span>, hata <span class="m">2</span>. '
         '<span class="m">p ← (1 + 0,4; 1 + 0,2) = (1,4; 1,2)</span>, <span class="m">q ← (2 + 0,2; 1 + 0,2) = (2,2; 1,2)</span>. '
         'Yeni tahmin <span class="m">1,4 · 2,2 + 1,2 · 1,2 = 3,08 + 1,44 = 4,52</span>.'),
        ('Yeni açılan bir film sitesine ilk kez giren kullanıcıya işbirlikçi süzme neden iyi öneri veremez? '
         'Hangi çözümler denenebilir?',
         'Kullanıcının hiç puanı olmadığı için benzer kullanıcılar ya da gizli etken vektörü bulunamaz (soğuk başlangıç). '
         'Çözümler: ilk girişte birkaç tür ya da film sormak, içerik tabanlı öneriye geçmek (film özellikleri), '
         'başlangıçta popüler ürünleri göstermek ve davranış biriktikçe işbirlikçi modele geçmek.'),
    ],
    ileri=[
        'C. D. Manning, P. Raghavan ve H. Schütze, <em>Introduction to Information Retrieval</em> (2008): ters dizin, '
        'puanlama ve değerlendirme konularını ders kitabı düzeyinde anlatır; yazarların sitesinde ücretsiz erişilebilir.',
        'C. C. Aggarwal, <em>Recommender Systems: The Textbook</em> (2016): komşu tabanlı yöntemleri, matris ayrıştırmayı '
        've değerlendirmeyi tek kitapta toplar.',
        'Y. Koren, R. Bell ve C. Volinsky, "Matrix Factorization Techniques for Recommender Systems" (2009): bu notta '
        'kullanılan gradyan adımının hangi hedefle neden eğitildiğini kısa bir makalede gösterir.',
    ],
)
