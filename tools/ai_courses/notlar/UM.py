# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 13 ders notu, Üretken Modeller: olabilirlik ve özbağlanımlı modeller, gizil değişkenler ve VAE, çekişmeli ağlar ve difüzyon, çözümlü örnekler.',
    lead=('Bir metin kutusuna "karlı bir dağın başında kırmızı bir ev" yazıyoruz ve birkaç saniye sonra daha önce hiç var '
          'olmamış bir resim ekranda beliriyor. Bu resim hazır bir fotoğrafın kopyası değildir; model, milyonlarca '
          'görüntünün nasıl dağıldığını öğrenmiş ve o dağılımdan yeni bir örnek çekmiştir. Üretken modeller dersi bu '
          'fikrin dersidir: bir veri dağılımını nasıl ifade ederiz, nasıl eğitiriz ve ondan nasıl örnekleriz? Bu not '
          'dersi tanıtır ve üç çekirdek fikri, elle hesaplanabilen küçük örneklerle gösterir.'),
    ciktilar=[
        ('Üretken ve ayırt edici', 'Bir problemi "etiketi tahmin et" ya da "veriyi üret" diye ayırmak; olabilirlik ve '
                                   'şaşkınlık kavramlarını açıklamak.'),
        ('Özbağlanımlı model', 'Küçük bir metinden ikili (bigram) model çıkarıp bir dizinin olabilirliğini ve '
                               'şaşkınlığını elle hesaplamak.'),
        ('Gizil değişken ve VAE', 'Gauss dağılımları arasındaki KL ıraksamasını hesaplamak ve yeniden '
                                  'parametrelemeyle örnek çekmeyi uygulamak.'),
        ('Çekişmeli ağ ve difüzyon', 'En iyi ayırıcıyı bulmak ve difüzyonun ileri sürecinde gürültülü örneği '
                                     'hesaplamak.'),
        ('Dersin yeri', 'Üretken modelleri derin öğrenme, olasılıksal grafik modeller, doğal dil işleme ve bilgisayar '
                        'grafiğinden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Ayırt edici bir model girdi <span class="m">x</span> verildiğinde etiketi, yani koşullu dağılımı '
        '<span class="m">p(y | x)</span> öğrenir. Üretken model ise verinin kendisinin dağılımını, '
        '<span class="m">p(x)</span>\'i, öğrenir. Dağılımı bilen bir model iki şey yapabilir: bir örneğe ne kadar '
        'olası olduğunu söyler (olabilirlik) ve dağılımdan yeni örnekler çeker. İkincisi dersin asıl ilgi alanıdır.',
        'Zorluk, görüntü ya da metin gibi verilerin çok boyutlu olmasıdır. 64×64 renkli bir görüntü 12 288 sayıdan '
        'oluşur ve bu sayıların ortak dağılımını tablo olarak yazmak imkânsızdır. Dersin dört ailesi bu zorluğu '
        'dört farklı yolla aşar: dağılımı koşullu parçalara ayırmak (özbağlanımlı modeller), düşük boyutlu bir '
        'gizil (gözlenmeyen) değişkenden üretmek (değişimsel otokodlayıcı, VAE), olabilirliği hiç hesaplamadan bir '
        'üreticiyi bir ayırıcıyla yarıştırmak (çekişmeli ağ, GAN) ya da gürültüyü '
        'adım adım silmeyi öğrenmek (difüzyon).',
        ('h3', 'Eğitmek ve değerlendirmek'),
        'Çoğu üretken model, gerçek verinin modelde olabilirliğini büyütecek biçimde eğitilir. Bu, gerçek dağılımla '
        'model dağılımı arasındaki KL ıraksamasını küçültmekle aynı şeydir. KL ıraksaması iki dağılımın farkını ölçer ve dağılımlar aynıysa '
        'sıfırdır (bkz. <a href="Bolum_34_Bilgi_Kurami.html">Bilgi Kuramı</a>). Olabilirlik her ailede doğrudan '
        'hesaplanamadığı için örnek kalitesi ayrıca ölçülür: görüntülerde FID (üretilen ve gerçek görüntülerden çıkarılan özelliklerin dağılımlarını '
        'karşılaştırır; küçük olması iyidir), metinde şaşkınlık ve her ikisinde insan '
        'yargısı. "Güzel görünüyor" yetmez; çeşitlilik ve ezberleme de denetlenir.',
    ],
    cekirdek=[
        dict(baslik='Olabilirlik ve özbağlanımlı modeller', govde=[
            'Bir dizinin olasılığı olasılığın çarpma kuralıyla koşullu parçalara ayrılır: '
            '<span class="m">p(x<sub>1</sub>, …, x<sub>n</sub>) = p(x<sub>1</sub>) · p(x<sub>2</sub> | x<sub>1</sub>) '
            '· … · p(x<sub>n</sub> | x<sub>1</sub>, …, x<sub>n−1</sub>)</span>. Özbağlanımlı modeller her koşullu '
            'çarpanı bir sinir ağına (ya da en basit durumda bir sayım tablosuna) öğretir. GPT ailesi bu fikrin '
            'büyük ölçekli biçimidir: her belirteci (sözcük ya da sözcük parçası) öncekilere bakarak tahmin eder, üretirken seçilen belirteci girdiye '
            'ekleyip bir sonrakini çeker.',
            ('tanim', 'Olabilirlik ve şaşkınlık', '<p>Eğitim verisi için <strong>log-olabilirlik</strong> '
             '<span class="m">Σ ln p(x<sub>t</sub> | önceki belirteçler)</span> toplamıdır; eğitim onu büyütür. '
             '<strong>Şaşkınlık</strong> (perplexity) belirteç başına ortalama log-olabilirliğin eksilisinin '
             'üssüdür: <span class="m">exp(−(1/N) Σ ln p)</span>; N belirteç sayısıdır. Modelin her adımda ortalama kaç eşit olasılıklı '
             'seçenek arasında kaldığı olarak okunur.</p>'),
            ('ornek', 'Üç cümlelik bir metinden ikili model', '<p>Eğitim metni üç cümledir: '
             '"bir kedi uyudu", "bir köpek uyudu", "bir kedi koştu". Her cümlenin başına [B], sonuna [S] koyarız. '
             'İkili modelde her sözcük yalnızca bir önceki sözcüğe bağlıdır: '
             '<span class="m">p(w | önceki) = sayım(önceki, w) / sayım(önceki)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Sayımlar.</strong> [B]→bir 3 kez. bir→kedi 2, bir→köpek 1. kedi→uyudu 1, kedi→koştu 1. '
             'köpek→uyudu 1. uyudu→[S] 2, koştu→[S] 1.</li>'
             '<li><strong>Olasılıklar.</strong> <span class="m">p(bir | [B]) = 1</span>; '
             '<span class="m">p(kedi | bir) = 2/3</span>; <span class="m">p(köpek | bir) = 1/3</span>; '
             '<span class="m">p(uyudu | kedi) = p(koştu | kedi) = 1/2</span>; '
             '<span class="m">p(uyudu | köpek) = 1</span>; <span class="m">p([S] | uyudu) = p([S] | koştu) = 1</span>.</li>'
             '<li><strong>Bir cümlenin olabilirliği.</strong> "bir kedi uyudu": '
             '<span class="m">1 · 2/3 · 1/2 · 1 = 1/3</span>. "bir köpek uyudu": '
             '<span class="m">1 · 1/3 · 1 · 1 = 1/3</span>. Üç cümlenin hepsi 1/3 alır; üçünün çarpımı 1/27\'dir.</li>'
             '<li><strong>Şaşkınlık.</strong> Üç cümlede 12 tahmin var (her cümlede bir, kedi/köpek, uyudu/koştu, [S]). '
             'Ortalama log-olabilirlik <span class="m">3 · ln(1/3) / 12 ≈ −0,275</span>; şaşkınlık '
             '<span class="m">exp(0,275) = 3<sup>1/4</sup> ≈ 1,32</span>.</li>'
             '<li><strong>Örnekleme.</strong> [B]\'den başlarız; "bir" gelir. Sonra olasılıkları 2/3 ve 1/3 olan '
             'kedi/köpek arasında rastgele seçeriz, vb. [S] gelince dururuz.</li></ol>'
             '<p>Model eğitim cümlelerini 1,32 şaşkınlıkla açıklıyor: her adımda neredeyse tek seçenek var. '
             '"bir köpek koştu" gibi görülmemiş bir cümlede ise <span class="m">p(koştu | köpek) = 0</span> '
             'olduğundan olabilirlik sıfır, şaşkınlık sonsuz olur.</p>'),
            'Bu son gözlem, en çok olabilirlik kestiriminin zayıf yanını gösterir: sayım tablosu eğitimde görmediğini '
            'imkânsız sayar. Uygulamada sayımlara küçük bir sabit eklenir (düzleştirme) ya da koşullu olasılıklar bir '
            'sinir ağıyla öğrenilir; ağ benzer bağlamlar arasında bilgi paylaştığı için görülmemiş cümleye de pay '
            'verebilir. Dönüştürücü tabanlı büyük dil modelleri bu yolun uç noktasıdır.',
            ('hata', '<p>Şaşkınlığı doğruluk gibi okumak. Şaşkınlık yalnızca aynı sözlük ve aynı belirteçleme '
             'altında karşılaştırılabilir: tek tek harfleri tahmin eden bir modelle sözcükleri tahmin eden bir '
             'modelin şaşkınlığı doğrudan kıyaslanmaz. Her adımda 6 sözcüğe eşit olasılık veren bir modelin '
             'şaşkınlığı tam 6\'dır; rastgele tahminin tabanı budur.</p>'),
        ]),
        dict(baslik='Gizil değişkenler ve değişimsel otokodlayıcı', govde=[
            'Görüntülerin 12 288 boyutlu uzayın küçük bir bölgesinde yaşadığını varsayabiliriz: yüzler çeşitlidir '
            'ama birkaç yüz serbest özellikle (poz, ışık, yaş…) anlatılabilir. Bu özellikleri <em>gizil '
            'değişken</em> <span class="m">z</span> ile gösteririz. Üretim iki adımdır: '
            '<span class="m">z ~ N(0, 1)</span> seç (z\'yi ortalaması 0, varyansı 1 olan normal dağılımdan çek), sonra bir '
            '<em>çözücü</em> ağla <span class="m">x</span>\'i üret. '
            'Eğitimde ise bir <em>kodlayıcı</em> verilen <span class="m">x</span> için olası <span class="m">z</span>\'lerin '
            'dağılımını, <span class="m">N(μ, σ<sup>2</sup>)</span> biçiminde, önerir.',
            ('tanim', 'VAE kaybı', '<p>Bir örnek için kayıp iki terimdir: '
             '<strong>yeniden kurma hatası</strong> (çözücünün <span class="m">x</span>\'i ne kadar kötü kurduğu) '
             'artı <strong>KL terimi</strong>, kodlayıcının önerdiği dağılımın standart normal dağılımdan uzaklığı. '
             'Tek boyutlu Gauss için '
             '<span class="m">KL(N(μ, σ<sup>2</sup>) ‖ N(0, 1)) = ½ (μ<sup>2</sup> + σ<sup>2</sup> − 1 − ln σ<sup>2</sup>)</span>. '
             'Bu toplamın eksilisi, sabit bir terim dışında, ELBO\'dur (evidence lower bound): log-olabilirliğin bir alt '
             'sınırı.</p>'),
            'KL terimi gizil uzayı düzenli tutar; böylece üretimde <span class="m">N(0, 1)</span>\'den çekilen her '
            '<span class="m">z</span> çözücünün tanıdığı bir bölgeye düşer. Eğitim sırasında <span class="m">z</span>\'yi '
            'çekmek gradyanı keser; bunu <strong>yeniden parametreleme</strong> çözer: '
            '<span class="m">z = μ + σ · ε</span>, <span class="m">ε ~ N(0, 1)</span>. Rastgelelik '
            '<span class="m">ε</span>\'a taşınır, <span class="m">μ</span> ve <span class="m">σ</span> üzerinden '
            'gradyan akar.',
            ('ornek', 'Bir örnek için VAE kaybı', '<p>Tek boyutlu bir oyuncak model (değerler temsilidir): gerçek '
             'değer <span class="m">x = 3</span>, çözücü <span class="m">x̂ = 2z</span>, yeniden kurma hatası '
             '<span class="m">(x − x̂)<sup>2</sup></span>. İki farklı kodlayıcıyı karşılaştıralım; çekilen gürültü '
             'her ikisinde <span class="m">ε = 0,8</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kodlayıcı A:</strong> <span class="m">μ = 1, σ = 0,5</span>. '
             'KL = <span class="m">½ (1 + 0,25 − 1 − ln 0,25) = ½ (0,25 + 1,386) ≈ 0,818</span>.</li>'
             '<li><span class="m">z = 1 + 0,5 · 0,8 = 1,4</span>; <span class="m">x̂ = 2,8</span>; hata '
             '<span class="m">(3 − 2,8)<sup>2</sup> = 0,04</span>. Kayıp ≈ <span class="m">0,04 + 0,818 = 0,858</span>.</li>'
             '<li><strong>Kodlayıcı B:</strong> <span class="m">μ = 0, σ = 1</span> (tam standart normal). '
             'KL = <span class="m">½ (0 + 1 − 1 − 0) = 0</span>.</li>'
             '<li><span class="m">z = 0 + 1 · 0,8 = 0,8</span>; <span class="m">x̂ = 1,6</span>; hata '
             '<span class="m">(3 − 1,6)<sup>2</sup> = 1,96</span>. Kayıp = <span class="m">1,96 + 0 = 1,96</span>.</li></ol>'
             '<p>B, KL açısından kusursuzdur ama girdiye bakmadan sabit bir dağılım önerdiği için nesneyi '
             'kuramaz. A girdiye uyum sağlar, bunun karşılığında bir miktar KL öder. VAE eğitimi bu iki '
             'terim arasındaki dengeyi bulmaktır. Kayıp 1,96\'dan 0,86\'ya iner.</p>'),
            ('hata', '<p>Üretimde kodlayıcıyı kullanmak. Kodlayıcı yalnızca eğitimde <span class="m">z</span> '
             'önermek içindir. Yeni örnek üretirken girdi yoktur: <span class="m">z</span> doğrudan '
             '<span class="m">N(0, 1)</span>\'den çekilir ve yalnızca çözücüye verilir. KL terimi tam da bu '
             'çekilen <span class="m">z</span>\'lerin çözücünün gördüğü kodlara benzemesi için vardır.</p>'),
        ]),
        dict(baslik='Çekişmeli ağlar ve difüzyon', govde=[
            'Olabilirliği hesaplamanın zor olduğu durumlarda iki başka yol vardır. <strong>GAN</strong>\'da bir '
            '<em>üretici</em> <span class="m">G</span> gürültüden örnek üretir, bir <em>ayırıcı</em> '
            '<span class="m">D</span> örneğin gerçek mi sahte mi olduğunu tahmin eder; ikisi sıfır toplamlı bir oyun '
            'oynar: birinin kazancı ötekinin kaybıdır. <strong>Difüzyonda</strong> ise veriye adım adım gürültü eklenir ve bir ağ bu gürültüyü tahmin '
            'etmeyi öğrenir; üretim bu sürecin tersidir.',
            ('h3', 'GAN: en iyi ayırıcı'),
            'Üretici sabitken ayırıcının en iyi davranışı bir formülle bilinir. Bir noktada gerçek veri '
            'olasılığı <span class="m">p</span>, üretici olasılığı <span class="m">q</span> ise en iyi ayırıcı '
            '<span class="m">D*(x) = p / (p + q)</span> der. Üretici <span class="m">q = p</span> yapmayı başarırsa '
            'her yerde <span class="m">D* = ½</span> olur: ayırıcı yazı tura atmak zorundadır.',
            ('ornek', 'İki noktalı bir veri dağılımı', '<p>Veri yalnızca A ve B noktalarında yaşasın '
             '(değerler temsilidir): gerçek dağılım <span class="m">p = (0,8; 0,2)</span>, üretici '
             '<span class="m">q = (0,4; 0,6)</span>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>En iyi ayırıcı.</strong> <span class="m">D*(A) = 0,8 / 1,2 ≈ 0,667</span>; '
             '<span class="m">D*(B) = 0,2 / 0,8 = 0,25</span>. A\'yı gerçek, B\'yi sahte sayar.</li>'
             '<li><strong>Oyunun değeri</strong> <span class="m">V = E<sub>p</sub>[ln D] + E<sub>q</sub>[ln(1 − D)]'
             '</span> = <span class="m">0,8 ln(2/3) + 0,2 ln(1/4) + 0,4 ln(1/3) + 0,6 ln(3/4) ≈ −1,214</span>. <span class="m">E<sub>p</sub></span>, p dağılımına göre beklenen '
             'değerdir.</li>'
             '<li><strong>Üretici mükemmelse</strong> (<span class="m">q = p</span>) <span class="m">D* = ½</span> ve '
             '<span class="m">V = ln ½ + ln ½ = −ln 4 ≈ −1,386</span>.</li></ol>'
             '<p>Fark, <span class="m">−1,2137 − (−1,3863) ≈ 0,173</span>, iki dağılım arasındaki uzaklığın '
             'ölçüsüdür (Jensen-Shannon ıraksamasının iki katı: 2 · 0,0863). Üretici <span class="m">V</span>\'yi '
             'küçültmeye, yani en iyi ayırıcıya karşı bu farkı sıfırlamaya çalışır.</p>'),
            ('h3', 'Difüzyon: gürültüyü eklemek ve geri almak'),
            'İleri süreçte her adımda <span class="m">x<sub>t</sub> = √α<sub>t</sub> · x<sub>t−1</sub> + '
            '√(1 − α<sub>t</sub>) · ε<sub>t</sub></span> uygulanır. Bağımsız normal değişkenlerin toplamı da normal olduğundan '
            'bütün adımları tek hamlede yazabiliriz: <span class="m">ᾱ<sub>t</sub> = α<sub>1</sub> · … · '
            'α<sub>t</sub></span> olmak üzere <span class="m">x<sub>t</sub> = √ᾱ<sub>t</sub> · x<sub>0</sub> + '
            '√(1 − ᾱ<sub>t</sub>) · ε</span>. Ağ, verilen <span class="m">x<sub>t</sub></span> için '
            '<span class="m">ε</span>\'u tahmin eder; kayıp <span class="m">(ε − ε̂)<sup>2</sup></span>\'dir.',
            ('ornek', 'Üç adımlı bir ileri süreç', '<p>Tek boyutlu bir veri noktası '
             '<span class="m">x<sub>0</sub> = 2</span>; <span class="m">α = 0,9; 0,8; 0,7</span> '
             '(değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Birikimli çarpım.</strong> <span class="m">ᾱ<sub>1</sub> = 0,9</span>; '
             '<span class="m">ᾱ<sub>2</sub> = 0,9 · 0,8 = 0,72</span>; '
             '<span class="m">ᾱ<sub>3</sub> = 0,72 · 0,7 = 0,504</span>.</li>'
             '<li><strong>Katsayılar (t = 3).</strong> Sinyal <span class="m">√0,504 ≈ 0,710</span>, gürültü '
             '<span class="m">√0,496 ≈ 0,704</span>. Üç adımdan sonra sinyal ile gürültü hemen hemen eşit ağırlıkta.</li>'
             '<li><strong>Bir örnek.</strong> <span class="m">ε = 1</span> için '
             '<span class="m">x<sub>3</sub> = 0,710 · 2 + 0,704 · 1 ≈ 2,12</span>.</li>'
             '<li><strong>Tersine çevirme.</strong> Ağ <span class="m">ε̂ = 0,8</span> tahmin etsin. '
             '<span class="m">x̂<sub>0</sub> = (x<sub>3</sub> − 0,704 · ε̂) / 0,710 ≈ (2,124 − 0,563) / 0,710 ≈ 2,20</span>; '
             'kayıp <span class="m">(1 − 0,8)<sup>2</sup> = 0,04</span>. Tahmin tam olsaydı (ε̂ = 1) '
             '<span class="m">x̂<sub>0</sub> = 2</span> bulunurdu.</li></ol>'
             '<p>Gerçek difüzyon modelleri yüzlerce adım kullanır; ᾱ<sub>t</sub> sıfıra yaklaşır ve '
             '<span class="m">x<sub>T</sub></span> saf gürültü olur. Üretim, saf gürültüden başlayıp ağın '
             'tahminiyle gürültüyü adım adım silmektir.</p>'),
            ('hata', '<p>GAN\'ın ayırıcısını, eğitim bitince de işe yarar bir sınıflandırıcı sanmak. Üretici '
             'mükemmelleştikçe <span class="m">D* → ½</span> olur; ayırıcı sonunda yazı tura atar. Ayırıcının '
             'düşük doğruluğu bu yüzden tek başına hata değildir, eğitimin iyi gittiğini gösterebilir. Asıl sorun '
             'kararlılıktır: üretici yalnızca birkaç örnek türü üretmeye saplanabilir (mod çöküşü).</p>'),
        ]),
    ],
    ozet=[
        'Üretken model verinin dağılımını öğrenir; olabilirlik bir örneğin ne kadar olası olduğunu, örnekleme yeni '
        'örnek üretmeyi sağlar.',
        'Özbağlanımlı modeller dağılımı çarpma kuralıyla koşullu parçalara ayırır; değerlendirme ölçütü şaşkınlıktır '
        've eşit olasılıklı <span class="m">k</span> seçenek için <span class="m">k</span>\'dir.',
        'VAE, gizil <span class="m">z</span> üzerinden üretir; kayıp yeniden kurma hatası artı KL terimidir, '
        '<span class="m">z</span> yeniden parametrelemeyle çekilir, üretimde <span class="m">N(0, 1)</span>\'den.',
        'GAN\'da en iyi ayırıcı <span class="m">p / (p + q)</span>\'dir; üretici dağılımı gerçeğe eşitlerse ayırıcı '
        '½\'de kalır. Eğitim kararlılığı ve mod çöküşü asıl zorluklardır.',
        'Difüzyon ileri süreçte gürültü ekler, ağ gürültüyü tahmin etmeyi öğrenir; kapalı biçimli '
        '<span class="m">x<sub>t</sub> = √ᾱ<sub>t</sub> x<sub>0</sub> + √(1 − ᾱ<sub>t</sub>) ε</span> eğitimi '
        'kolaylaştırır.',
    ],
    sorular=[
        ('Yukarıdaki üç cümlelik metinden çıkarılan ikili modelde "bir kedi koştu" cümlesinin ([B] ve [S] dahil) '
         'olabilirliği nedir? "bir köpek koştu" için ne olur?',
         '<span class="m">p(bir | [B]) · p(kedi | bir) · p(koştu | kedi) · p([S] | koştu) = 1 · 2/3 · 1/2 · 1 = 1/3</span>. '
         '"bir köpek koştu" için <span class="m">p(koştu | köpek) = 0</span> olduğundan çarpım sıfırdır: model '
         'görmediği cümleyi imkânsız sayar; düzleştirme bunu giderir.'),
        ('Bir dil modeli her adımda 8 sözcüğe eşit olasılık veriyor. Şaşkınlığı kaçtır? Hesabı ln ile gösterin.',
         'Her adımda <span class="m">ln p = ln(1/8) = −2,079</span>; ortalaması da aynıdır. Şaşkınlık '
         '<span class="m">exp(2,079) = 8</span>. Model her adımda 8 seçenek arasında kalmış gibidir.'),
        ('Bir kodlayıcı <span class="m">μ = 2, σ = 1</span> öneriyor. KL(N(μ, σ<sup>2</sup>) ‖ N(0, 1)) kaçtır? '
         'Aynı hesabı <span class="m">μ = 0, σ<sup>2</sup> = 4</span> için yapın.',
         'İlkinde <span class="m">½ (4 + 1 − 1 − ln 1) = ½ · 4 = 2</span>. İkincisinde '
         '<span class="m">½ (0 + 4 − 1 − ln 4) = ½ (3 − 1,386) ≈ 0,807</span>. Ortalaması 0\'dan uzak olmak da '
         'varyansı 1\'den uzak olmak da KL\'yi büyütür.'),
        ('İleri difüzyonda iki adım için <span class="m">α<sub>1</sub> = α<sub>2</sub> = 0,5</span>, '
         '<span class="m">x<sub>0</sub> = 4</span> ve <span class="m">ε = −1</span>. '
         '<span class="m">x<sub>2</sub></span> kaçtır?',
         '<span class="m">ᾱ<sub>2</sub> = 0,25</span>. Sinyal katsayısı <span class="m">√0,25 = 0,5</span>, gürültü '
         'katsayısı <span class="m">√0,75 ≈ 0,866</span>. '
         '<span class="m">x<sub>2</sub> = 0,5 · 4 + 0,866 · (−1) ≈ 1,134</span>.'),
        ('Bir noktada gerçek veri olasılığı 0,3, üretici olasılığı 0,1. En iyi ayırıcı bu noktada ne der? '
         'Üretici 0,3\'e ulaşırsa ne olur?',
         '<span class="m">D* = 0,3 / (0,3 + 0,1) = 0,75</span>: nokta büyük olasılıkla gerçek. Üretici 0,3\'e '
         'ulaşırsa <span class="m">D* = 0,3 / 0,6 = 0,5</span>: ayırıcı artık ayıramaz.'),
        ('Bir VAE ile eğitilmiş modelden yeni görüntü üretmek istiyoruz. Hangi adımlar atılır? Kodlayıcı '
         'kullanılır mı?',
         '<span class="m">z</span> doğrudan <span class="m">N(0, 1)</span>\'den çekilir ve çözücüye verilir; kodlayıcı '
         'kullanılmaz, çünkü girdi görüntü yoktur. KL terimi eğitimde çekilen <span class="m">z</span>\'lerin '
         'çözücünün tanıdığı bölgede kalmasını sağladığı için bu yöntem işe yarar.'),
    ],
    ileri=[
        'D. Foster, <em>Generative Deep Learning</em> (2. baskı, 2023): VAE, GAN, difüzyon ve dönüştürücüleri '
        'Keras koduyla sıfırdan kurar; bu notun dört ailesini uygulamalı gösterir.',
        'J. M. Tomczak, <em>Deep Generative Modeling</em> (2022): özbağlanımlı modelleri, akışları, VAE ve GAN\'ı '
        'olasılıksal bir çerçevede, matematiğiyle birlikte anlatır.',
        'I. Goodfellow, Y. Bengio ve A. Courville, <em>Deep Learning</em> (2016): üretken modellerin '
        'kuramsal altyapısını (olabilirlik, gizil değişkenler, örnekleme) ders kitabı düzeyinde verir.',
    ],
)
