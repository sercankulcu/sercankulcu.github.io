# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 6 ders notu, Doğal Dil İşleme ve Metin Madenciliği: belirteçleme ve TF-IDF, n-gram dil modelleri ve yumuşatma, Naive Bayes ile metin sınıflandırma.',
    lead=('Bir e-ticaret sitesine günde binlerce ürün yorumu gelir ve olumsuz olanların hemen müşteri hizmetlerine '
          'ulaşması gerekir. Yorumları tek tek okumak olanaksızdır; üstelik bilgisayar için bir yorum yalnızca harf '
          'dizisidir. Doğal dil işleme, bu harf dizisini önce sayılara çevirmeyi, sonra sayılar üzerinde olasılıkla '
          'akıl yürütmeyi öğretir. Bu not dersi tanıtır ve dersin üç çekirdek fikrini küçük, elle hesaplanabilen '
          'örneklerle gösterir: metni vektöre çevirmek, sıradaki sözcüğü tahmin etmek ve metni sınıflandırmak.'),
    ciktilar=[
        ('Metni sayılaştırma', 'Bir metni belirteçlere ayırmak; sözcük torbası ve TF-IDF vektörünü elle hesaplamak, '
                               'iki belge arasındaki kosinüs benzerliğini bulmak.'),
        ('Dil modeli', 'Bir derlemden bigram olasılıklarını sayarak kestirmek ve bir cümlenin olasılığı ile '
                       'şaşkınlığını (perplexity) hesaplamak.'),
        ('Yumuşatma', 'Görülmemiş n-gramların neden sıfır olasılık verdiğini açıklamak ve toplama-bir yumuşatmasını '
                      'uygulamak.'),
        ('Metin sınıflandırma', 'Naive Bayes ile küçük bir metni sınıflandırmak; sözcük torbası varsayımının '
                                'sınırlarını söylemek.'),
        ('Dersin yeri', 'Doğal dil işlemeyi konuşma tanıma, bilgi erişimi, veri madenciliği ve üretken modellerden '
                        'ayıran noktaları söylemek.'),
    ],
    giris=[
        'Makine öğrenmesi dersindeki örnekler çoğunlukla sayılardan oluşur: bir evin metrekaresi, bir hastanın '
        'tansiyonu. Dil ise sayı değildir. "Film çok güzeldi" cümlesi bir ölçüm değil, uzunluğu değişen bir '
        'simge dizisidir; sözcükler sınırsız çoğalır, sıra anlamı değiştirir ("Ali Ayşe\'yi gördü" ile "Ayşe Ali\'yi '
        'gördü" aynı sözcüklerle farklı şeyler söyler) ve aynı şey sayısız biçimde yazılabilir. Dersin sorusu bu '
        'yüzden iki parçalıdır: <em>metni makinenin işleyebileceği sayılara nasıl çeviririz ve bu sayılarla dilin '
        'hangi özelliğini yakalayabiliriz?</em>',
        'Ders bu soruya üç katmanda yanıt verir. İlk katman <em>metin ön işlemedir</em>: metni parçalara ayırmak ve '
        'sözcükleri normal biçime getirmek. İkinci katman <em>temsildir</em>: parçaları sözcük sayıları, TF-IDF ağırlıkları '
        'ya da gömme vektörleri (anlamca yakın sözcüklere yakın düşen sayı dizileri) olarak sayılara dökmek. Üçüncü katman <em>modellemedir</em>: bu sayıların üzerinde bir '
        'dil modeli, bir sınıflandırıcı ya da bir dönüştürücü (öz dikkatle çalışan derin ağ, '
        '<a href="Bolum_05_Derin_Ogrenme.html">Bölüm 5</a>) kurmak. Aşağıdaki üç çekirdek bölüm bu katmanların '
        'klasik, el ile izlenebilen biçimlerini işler; dönüştürücüler aynı fikirlerin çok daha büyük ölçekli '
        'halidir.',
        ('h3', 'Neden Türkçe ayrı bir konu?'),
        'İngilizcede bir sözcük çoğunlukla boşluklarla sınırlıdır ve az sayıda biçim alır (<em>book, books</em>). '
        'Türkçe eklemelidir: <em>kitap</em> kökünden <em>kitaplarımızdan</em> gibi yüzlerce biçim türetilir ve bu '
        'biçimlerin her biri sözcük sayımında ayrı bir "sözcük" gibi görünür. Bu yüzden Türkçe için belirteçleme ve '
        'biçimbilim çözümlemesi, sayım yapmadan önce atılması gereken ayrı adımlardır. Dersin Türkçe örnekleri bu '
        'farkı sık sık hatırlatır.',
    ],
    cekirdek=[
        dict(baslik='Metni sayılara çevirmek: belirteçleme ve TF-IDF', govde=[
            'İlk iş metni <em>belirteçlere</em> (token) bölmektir. Boşluğa göre bölmek yetmez: noktalama sözcüğe '
            'yapışık gelir, "Ankara\'da" tek parçada kök ile eki taşır, büyük ve küçük harf aynı sözcüğü ikiye böler. '
            'Bu yüzden belirteçlemeden sonra <em>normalleştirme</em> yapılır: küçük harfe çevirme, noktalamayı '
            'ayıklama, gerekirse kök bulma. Türkçede kök ve ek çözümlemesi (biçimbilim) ek bir adımdır.',
            ('tablo', ['Sözcük', 'Çözümleme', 'Anlamı'],
             [['evlerimizden', 'ev + ler + imiz + den', 'ev, çoğul, "bizim", ayrılma durumu'],
              ['kitaplarımızdan', 'kitap + lar + ımız + dan', 'kitap, çoğul, "bizim", ayrılma durumu'],
              ['gidemedim', 'git + eme + di + m', 'git, yetersizlik-olumsuzluk, geçmiş, "ben"']]),
            'Aşağıda <em>belge</em> tek bir metni (bir yorum, bir haber), <em>derlem</em> (corpus) ise elimizdeki bütün '
            'belgeleri anlatır. '
            'Metni bir vektöre çevirmenin en yalın yolu <strong>sözcük torbasıdır</strong> (bag of words): bir '
            'sözlükteki her sözcük için o sözcüğün belgede kaç kez geçtiğini yazarız, sırayı yok sayarız. Ama ham '
            'sayımın bir kusuru var: "film" ve "çok" gibi her yerde geçen sözcükler büyük sayılar alır, oysa belgeyi '
            'ayırt etmeye yarayan sözcükler daha seyrektir. TF-IDF bunu düzeltir.',
            ('tanim', 'TF-IDF', '<span class="m">tf-idf(t, d) = tf(t, d) × idf(t)</span>; burada '
             '<span class="m">tf(t, d)</span> terimin <span class="m">d</span> belgesindeki sayısı, '
             '<span class="m">idf(t) = log<sub>10</sub>(N / df(t))</span>, <span class="m">N</span> belge sayısı ve '
             '<span class="m">df(t)</span> terimi içeren belge sayısıdır. (Logaritmanın tabanı ve '
             'yumuşatma biçimleri kitaptan kitaba değişir; tabanı değiştirmek sıralamayı etkilemez, yumuşatma etkileyebilir.)'),
            ('ornek', 'Üç belgelik derlemde TF-IDF ve kosinüs', '<p>Derlem: '
             '<span class="m">D1 = "film çok güzel"</span>, <span class="m">D2 = "film çok kötü"</span>, '
             '<span class="m">D3 = "güzel güzel müzik"</span>. Belge sayısı <span class="m">N = 3</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Belge sıklığı.</strong> film, çok, güzel: <span class="m">df = 2</span>; kötü, müzik: '
             '<span class="m">df = 1</span>.</li>'
             '<li><strong>IDF.</strong> <span class="m">log<sub>10</sub>(3/2) ≈ 0,176</span> (film, çok, güzel); '
             '<span class="m">log<sub>10</sub>(3/1) ≈ 0,477</span> (kötü, müzik).</li>'
             '<li><strong>D1 vektörü.</strong> Her terim bir kez geçer: film 0,176; çok 0,176; güzel 0,176; '
             'uzunluk <span class="m">√3 · 0,176 ≈ 0,305</span>.</li>'
             '<li><strong>D2 vektörü.</strong> film 0,176; çok 0,176; kötü 0,477; uzunluk '
             '<span class="m">√(0,031 + 0,031 + 0,228) ≈ 0,538</span>.</li>'
             '<li><strong>Kosinüs benzerliği.</strong> Ortak terimler film ve çok: iç çarpım '
             '<span class="m">0,176<sup>2</sup> + 0,176<sup>2</sup> ≈ 0,062</span>; '
             '<span class="m">cos(D1, D2) = 0,062 / (0,305 · 0,538) ≈ 0,38</span>.</li>'
             '<li><strong>Karşılaştırma.</strong> Ham sayımla aynı iki belgenin kosinüsü '
             '<span class="m">2 / (√3 · √3) ≈ 0,67</span> çıkar. TF-IDF ortak ama ayırt edici olmayan '
             'sözcüklerin ağırlığını düşürdüğü için benzerlik 0,67\'den 0,38\'e iner. D2 ile D3 hiç ortak sözcük '
             'taşımaz: kosinüs 0.</li></ol>'
             '<p>D3\'te "güzel" iki kez geçtiği için TF-IDF değeri <span class="m">2 · 0,176 ≈ 0,352</span>, '
             '"müzik" ise <span class="m">0,477</span> olur: sayım ve seyreklik birlikte ağırlığı belirler.</p>'),
            'Kosinüs benzerliği iki vektör arasındaki açının kosinüsüdür ve iç çarpımın iki uzunluğun çarpımına '
            'bölünmesiyle bulunur: <span class="m">cos(a, b) = a · b / (|a| |b|)</span>. Vektörlerin uzunluğundan bağımsızdır, bu yüzden uzun ve kısa '
            'belgeler adil karşılaştırılır. Bilgi erişimi dersi (<a href="Bolum_28_Bilgi_Erisimi_ve_Oneri_Sistemleri.html">'
            'Bilgi Erişimi</a>) aynı vektör uzayı fikrini sorguyla belge arasındaki benzerlik için kullanır; '
            'gömmeler ise sayım vektörlerinin yerine anlam taşıyan yoğun vektörler koyar.',
            ('hata', '<p>Küçük harfe çevirmeyi her dilde aynı sanmak. Birçok programlama dilinde varsayılan '
             'dönüşüm <span class="m">I → i</span> yapar; Türkçede doğrusu <span class="m">I → ı</span> ve '
             '<span class="m">İ → i</span>\'dir. "IŞIK" sözcüğü varsayılan dönüşümle "işik" olur ve sözlükte bulunamaz. '
             'Türkçe metinde dil ayarlı bir küçültme ya da özel bir eşleme kullanılır.</p>'),
        ]),
        dict(baslik='Dil modelleri: n-gram ve yumuşatma', govde=[
            'Bir <strong>dil modeli</strong> sözcük dizilerine olasılık atar. "Bugün hava çok" ifadesinden sonra '
            '"güzel" gelmesi "tabak" gelmesinden çok daha olasıdır; dil modeli bu sezgiyi sayıya döker. Dizinin '
            'olasılığı zincir kuralıyla koşullu olasılıkların çarpımına ayrılır: '
            '<span class="m">P(w<sub>1</sub>…w<sub>n</sub>) = Π P(w<sub>i</sub> | w<sub>1</sub>…w<sub>i−1</sub>)</span> '
            '(Π, çarpım işaretidir). Bütün geçmişi saymak olanaksızdır, bu yüzden <strong>n-gram</strong> modeli yalnızca son birkaç sözcüğe '
            'bakar. Bigram modelinde <span class="m">P(w<sub>i</sub> | w<sub>i−1</sub>)</span> kullanılır.',
            ('tanim', 'Bigram olasılığı (en çok olabilirlik)', '<span class="m">P(b | a) = sayı(a b) / sayı(a)</span>: '
             '<span class="m">a</span> sözcüğünden sonra <span class="m">b</span> gelme oranı. En çok olabilirlik '
             '(maximum likelihood), eldeki derlemi en olası yapan değeri seçmektir; burada bu değer sayım oranıdır. Cümle başı '
             '<span class="m">&lt;s&gt;</span> ve cümle sonu <span class="m">&lt;/s&gt;</span> imleri eklenir.'),
            'Modelin başarısı <strong>şaşkınlıkla</strong> (perplexity) ölçülür: <span class="m">n</span> sözcük tahmin '
            'edilmiş ve cümlenin olasılığı <span class="m">P</span> bulunmuşsa <span class="m">PP = P<sup>−1/n</sup></span>. '
            'Model sözcüklere ne kadar yüksek olasılık verirse şaşkınlık o kadar küçük olur.',
            ('ornek', 'Bigram olasılıkları ve şaşkınlık', '<p>Üç cümlelik derlem: '
             '<span class="m">&lt;s&gt; ben kitap okurum &lt;/s&gt;</span>, '
             '<span class="m">&lt;s&gt; ben film izlerim &lt;/s&gt;</span>, '
             '<span class="m">&lt;s&gt; sen kitap okursun &lt;/s&gt;</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Sayımlar.</strong> <span class="m">&lt;s&gt;</span> 3 kez, "ben" 2 kez, "kitap" 2 kez, '
             '"okurum" 1 kez geçer.</li>'
             '<li><strong>Olasılıklar.</strong> <span class="m">P(ben | &lt;s&gt;) = 2/3</span>; '
             '<span class="m">P(kitap | ben) = 1/2</span>; <span class="m">P(okurum | kitap) = 1/2</span>; '
             '<span class="m">P(&lt;/s&gt; | okurum) = 1</span>.</li>'
             '<li><strong>Cümle olasılığı.</strong> <span class="m">P("ben kitap okurum") = 2/3 · 1/2 · 1/2 · 1 = 1/6 '
             '≈ 0,167</span>.</li>'
             '<li><strong>Şaşkınlık.</strong> Dört olasılık çarpıldı, yani dört sözcük (&lt;/s&gt; dahil) '
             'tahmin edildi. <span class="m">PP = (1/6)<sup>−1/4</sup> = 6<sup>1/4</sup> ≈ 1,57</span>. Model her '
             'adımda ortalama yaklaşık 1,57 seçenek arasında kalmış gibidir; ne kadar küçükse o kadar iyi.</li>'
             '<li><strong>Görülmemiş bigram.</strong> Derlemde hiçbir cümle "kitap" ile başlamaz: '
             '<span class="m">P(kitap | &lt;s&gt;) = 0/3 = 0</span>. Çarpımın bir çarpanı sıfırsa bütün cümle sıfır olasılık '
             'alır, "kitap okurum" gibi doğru ve sık kullanılan bir cümle bile.</li></ol>'),
            'Sıfır olasılık sorununun çaresi <strong>yumuşatmadır</strong>. En yalın biçimi toplama-bir (Laplace) '
            'yumuşatmasıdır: her bigram sayısına 1 eklenir, payda sözcük dağarcığı <span class="m">V</span> kadar '
            'büyütülür: <span class="m">P(b | a) = (sayı(a b) + 1) / (sayı(a) + V)</span>.',
            ('ornek', 'Toplama-bir yumuşatma', '<p>Aynı derlemde dağarcık '
             '<span class="m">V = 8</span> (ben, kitap, okurum, film, izlerim, sen, okursun, &lt;/s&gt;). '
             '<span class="m">&lt;s&gt;</span> sayılmaz, çünkü hiçbir sözcükten sonra gelmez.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Görülmüş bigram.</strong> <span class="m">P(kitap | ben) = (1 + 1) / (2 + 8) = 0,2</span> '
             '(yumuşatmadan önce 0,5).</li>'
             '<li><strong>Görülmemiş bigram.</strong> <span class="m">P(kitap | &lt;s&gt;) = (0 + 1) / (3 + 8) ≈ 0,091</span>; '
             'artık sıfır değil.</li>'
             '<li><strong>Yeni cümle.</strong> "kitap okurum" için: '
             '<span class="m">P(kitap | &lt;s&gt;) ≈ 0,091</span>; '
             '<span class="m">P(okurum | kitap) = (1+1)/(2+8) = 0,2</span>; '
             '<span class="m">P(&lt;/s&gt; | okurum) = (1+1)/(1+8) ≈ 0,222</span>. Çarpım '
             '<span class="m">≈ 0,00404</span>; üç sözcük tahmin edildiği için şaşkınlık '
             '<span class="m">0,00404<sup>−1/3</sup> ≈ 6,28</span>.</li>'
             '<li><strong>Bedel.</strong> Aynı yumuşatma, görülmüş cümlenin olasılığını da değiştirir: '
             '"ben kitap okurum" için olasılık 1/6\'dan yaklaşık 0,0024\'e iner, şaşkınlık 1,57\'den 4,51\'e çıkar. '
             'Görülmemiş olaylara pay ayırmak görülmüş olayların payını kısar.</li></ol>'
             '<p>Bu bedel gerçek derlemlerde de büyüktür: dağarcık on binlerce sözcüktür, olası bigramların çoğu hiç '
             'görülmez ve toplama-bir onlara gereğinden çok pay ayırır. Bu yüzden n-gram modellerinde Kneser-Ney gibi '
             'daha ölçülü yumuşatma yöntemleri kullanılır.</p>'),
            'Dönüştürücüler ve büyük dil modelleri aynı soruyu yanıtlar: sıradaki sözcüğün olasılığı nedir? Fark, '
            'geçmişin son bir iki sözcükle sınırlanmaması ve olasılıkların sayımla değil sinir ağıyla '
            'hesaplanmasıdır (<a href="Bolum_05_Derin_Ogrenme.html">Derin Öğrenme</a>). Dil modelinin başarısı yine '
            'şaşkınlıkla ölçülür.',
            ('hata', '<p>Şaşkınlığı farklı dağarcıkları olan modeller arasında karşılaştırmak ya da modeli '
             'eğitildiği cümlelerde ölçmek. Dağarcığı küçük olan modelin seçeneği azdır, bu yüzden olduğundan iyi görünür; eğitim cümlelerindeki değer ise '
             'gerçek başarıyı yansıtmaz. Şaşkınlık, ayrılmış bir test derleminde ve aynı dağarcıkla ölçülür.</p>'),
        ]),
        dict(baslik='Metin sınıflandırma: Naive Bayes', govde=[
            'Metin sınıflandırma bir belgeye sınıf atar: olumlu/olumsuz, istenmeyen/normal, spor/ekonomi. Klasik ve '
            'şaşırtıcı biçimde güçlü bir yöntem <strong>Naive Bayes</strong>\'tir. Bayes kuralı ile bir '
            '<span class="m">d</span> belgesi için <span class="m">P(c | d) ∝ P(c) · P(d | c)</span> yazılır '
            '(∝, "ile orantılıdır" demektir; <span class="m">c</span> bir sınıftır); '
            '"naif" varsayım, belgedeki sözcüklerin sınıf verildiğinde birbirinden bağımsız olduğudur: '
            '<span class="m">P(d | c) = Π P(w<sub>i</sub> | c)</span>. Bu, sözcük torbası fikrinin olasılıkla '
            'yeniden söylenmesidir. (Bayes kuralı ve koşullu olasılık için '
            '<a href="Bolum_32_Olasilik_ve_Istatistik.html">Olasılık ve İstatistik</a>.)',
            ('tanim', 'Çok terimli Naive Bayes, toplama-bir yumuşatmalı', '<p><span class="m">P(c) = c sınıfındaki belge '
             'sayısı / toplam belge sayısı</span>; <span class="m">P(w | c) = (c sınıfında w sayısı + 1) / '
             '(c sınıfındaki toplam sözcük sayısı + V)</span>. Seçilen sınıf '
             '<span class="m">P(c) · Π P(w<sub>i</sub> | c)</span> değerini en büyük yapandır.</p>'),
            ('ornek', 'Kısa yorumlar için duygu sınıflandırıcısı', '<p>Eğitim derlemi (beş yorum): '
             'olumlu: <span class="m">"çok güzel film"</span>, <span class="m">"güzel güzel"</span>; '
             'olumsuz: <span class="m">"kötü film"</span>, <span class="m">"çok kötü"</span>, '
             '<span class="m">"kötü kötü film"</span>. Dağarcık <span class="m">V = 4</span> '
             '(çok, güzel, film, kötü). Test yorumu: <span class="m">"güzel film"</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Önsel olasılıklar</strong> (yoruma bakmadan önceki olasılıklar). <span class="m">P(olumlu) = 2/5</span>, '
             '<span class="m">P(olumsuz) = 3/5</span>.</li>'
             '<li><strong>Sözcük sayıları.</strong> Olumlu sınıfta toplam 5 sözcük: güzel 3, çok 1, film 1. '
             'Olumsuz sınıfta toplam 7 sözcük: kötü 4, film 2, çok 1.</li>'
             '<li><strong>Olumlu olabilirlikler.</strong> <span class="m">P(güzel | olumlu) = (3+1)/(5+4) = 4/9</span>; '
             '<span class="m">P(film | olumlu) = (1+1)/9 = 2/9</span>.</li>'
             '<li><strong>Olumsuz olabilirlikler.</strong> <span class="m">P(güzel | olumsuz) = (0+1)/(7+4) = 1/11</span>; '
             '<span class="m">P(film | olumsuz) = (2+1)/11 = 3/11</span>.</li>'
             '<li><strong>Puanlar.</strong> Olumlu: <span class="m">2/5 · 4/9 · 2/9 ≈ 0,0395</span>. '
             'Olumsuz: <span class="m">3/5 · 1/11 · 3/11 ≈ 0,0149</span>.</li>'
             '<li><strong>Karar.</strong> Normalleştirince <span class="m">P(olumlu | d) = 0,0395 / (0,0395 + 0,0149) '
             '≈ 0,73</span>. Olumsuz sınıfın önsel olasılığı büyük olduğu hâlde olumlu sözcük "güzel" olumlu sınıfı '
             'seçtirir.</li></ol>'
             '<p>"güzel kötü" yorumu için puanlar 0,0198 (olumlu) ve 0,0248 (olumsuz) çıkar; olasılıklar yaklaşık '
             '0,44 ve 0,56: karışık yorumda model kararsız kalır ve çok küçük bir farkla olumsuzu seçer.</p>'),
            'Yumuşatma burada da gereklidir: "güzel" sözcüğü olumsuz sınıfta hiç geçmediği için yumuşatma olmasaydı '
            '<span class="m">P(güzel | olumsuz) = 0</span> olur ve içinde "güzel" geçen her yorum, ne yazılırsa yazılsın, '
            'olumsuz sınıf için sıfır puan alırdı. Uzun belgelerde birçok küçük olasılık çarpıldığı için alttan taşma '
            'olmasın diye çarpım yerine logaritmaların toplamı alınır. Değerlendirme için doğruluk, kesinlik, '
            'duyarlılık ve F1 kullanılır (<a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a>).',
            ('hata', '<p>Sözcük torbasının sırayı ve olumsuzlamayı görmediğini unutmak. "Film güzel değil" yorumunda '
             'model "güzel" sözcüğünü olumlu kanıt sayar; "değil" tek başına zayıf bir kanıttır. Çareler: olumsuzlamayı '
             'işaretlemek ("güzel_DEĞİL"), bigram özellikleri eklemek ya da bağlamı gören dönüştürücü modellere '
             'geçmek.</p>'),
        ]),
    ],
    ozet=[
        'Doğal dil işleme metni önce belirteçlere ayırıp normalleştirir, sonra sayılara çevirir; eklemeli Türkçede '
        'kök-ek çözümlemesi ayrı bir adımdır.',
        'Sözcük torbası sayıları, TF-IDF ise belgede sık ama derlemde seyrek sözcüklere yüksek ağırlık verir; '
        'belgeler vektör olarak kosinüs benzerliğiyle karşılaştırılır.',
        'Dil modeli sözcük dizisine olasılık atar; bigram olasılığı <span class="m">sayı(a b) / sayı(a)</span> oranıdır '
        've kalitesi şaşkınlıkla ölçülür.',
        'Görülmemiş n-gramlar sıfır olasılık verir; toplama-bir gibi yumuşatma bu sorunu giderir, ama görülmüş '
        'olayların payını kısar.',
        'Naive Bayes, sözcüklerin sınıf verildiğinde bağımsız olduğunu varsayarak belgeyi sınıflandırır; hızlıdır, '
        'ama sırayı ve olumsuzlamayı görmez.',
    ],
    sorular=[
        ('"Kitaplarımızdan" sözcüğü İngilizcede "from our books" olarak üç sözcüktür. Boşluğa göre bölen bir '
         'belirteçleyici Türkçe metinde neden sorun çıkarır?',
         'Türkçede ekler sözcüğe yapışık gelir; "kitaplarımızdan" tek belirteç olur ve "kitap", "kitaplar", '
         '"kitaplarımız" ayrı sözcükler sayılır. Sözlük şişer, her biçim seyrek kalır ve aynı kökün '
         'istatistiği dağılır. Biçimbilim çözümlemesi ya da alt sözcük belirteçleme bunu çözer.'),
        ('100 belgelik bir derlemde "model" sözcüğü 10 belgede, "ve" sözcüğü 100 belgede geçiyor. '
         'Her ikisi de bir belgede 3 kez geçiyorsa TF-IDF değerleri (log<sub>10</sub> tabanında) nedir?',
         'idf(model) = log<sub>10</sub>(100/10) = 1, TF-IDF = 3 · 1 = 3. '
         'idf(ve) = log<sub>10</sub>(100/100) = 0, TF-IDF = 3 · 0 = 0. Her belgede geçen sözcük ayırt edici '
         'olmadığı için ağırlığı sıfırdır.'),
        ('Bir derlemde "ben" sözcüğü 4 kez geçiyor; bunların 3\'ünde ardından "okurum", 1\'inde "giderim" geliyor. '
         'Dağarcık V = 10. P(okurum | ben) ve P(yüzerim | ben) en çok olabilirlik ve toplama-bir yumuşatmayla nedir?',
         'En çok olabilirlik: P(okurum | ben) = 3/4 = 0,75; P(yüzerim | ben) = 0/4 = 0. '
         'Toplama-bir: P(okurum | ben) = (3+1)/(4+10) = 4/14 ≈ 0,286; P(yüzerim | ben) = (0+1)/14 ≈ 0,071. '
         'Görülmemiş bigram artık sıfır değil, görülen bigramın olasılığı ise düştü.'),
        ('Bir dil modeli 4 sözcüklük bir test cümlesine 0,0016 olasılık veriyor. Şaşkınlığı nedir? '
         'Her sözcüğe aynı olasılığı verseydi bu olasılık ne olurdu?',
         'PP = (0,0016)<sup>−1/4</sup>. 0,2<sup>4</sup> = 0,0016 olduğundan PP = 1/0,2 = 5. '
         'Her sözcüğe aynı olasılık verilseydi bu olasılık 0,2 (yani 1/5) olurdu: model her adımda eşit '
         'olasılıklı 5 seçenek arasında kalmış gibidir.'),
        ('Bölümdeki derlemle eğitilen Naive Bayes sınıflandırıcısı tek sözcüklü "kötü" yorumunu nasıl sınıflandırır? '
         'Olumlu ve olumsuz olasılıkları hesaplayın.',
         'Olumlu puan: P(olumlu) · P(kötü | olumlu) = 2/5 · (0+1)/9 ≈ 0,0444. Olumsuz puan: 3/5 · (4+1)/11 ≈ 0,2727. '
         'Normalleştirince P(olumsuz | d) = 0,2727 / (0,0444 + 0,2727) ≈ 0,86, P(olumlu | d) ≈ 0,14: yorum '
         'olumsuz sınıflanır.'),
        ('Bir çağrı merkezi, kayıtlı görüşmelerden müşteri şikâyetlerini ayıklamak istiyor. Ses kaydını yazıya '
         'çevirmek ve yazıdaki şikâyet konusunu bulmak hangi derslerin işidir?',
         'Ses kaydını yazıya çevirmek konuşma tanımanın işidir (<a href="Bolum_19_Konusma_ve_Ses_Isleme.html">Konuşma ve Ses '
         'İşleme</a>). Elde edilen metinde şikâyet konusunu bulmak (sınıflandırma, konu modelleme, varlık tanıma) '
         'doğal dil işleme ve metin madenciliğinin işidir. İki ders ardışık çalışır: ses önce metne dönüşür, '
         'sonra dil çözümlenir.'),
    ],
    ileri=[
        'D. Jurafsky ve J. H. Martin, <em>Speech and Language Processing</em> (3. baskı, çevrim içi taslak): n-gram '
        'dil modellerini, yumuşatmayı, Naive Bayes ile metin sınıflandırmayı ve vektör anlambilimini ders kitabı '
        'düzeyinde işler.',
        'J. Eisenstein, <em>Introduction to Natural Language Processing</em> (2019): sözcük torbasından sinir ağlarına '
        'uzanan modern bir bakış sunar.',
        'S. Bird, E. Klein ve E. Loper, <em>Natural Language Processing with Python</em> (2009): belirteçleme, '
        'sınıflandırma ve dil işlemeyi NLTK kodlarıyla gösterir.',
    ],
)
