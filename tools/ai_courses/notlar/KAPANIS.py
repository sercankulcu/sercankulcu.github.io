# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 40 ders notu: derslerin altı ölçütle karşılaştırılması, sık karıştırılan çiftler, bir problemi doğru derse yerleştirme, altı yol haritası, ders seçimi.',
    lead=('Bir öğrenci "görüntülerle çalışmak istiyorum" dediğinde önünde Görüntü İşleme, Bilgisayarlı Görü, Tıbbi '
          'Görüntü İşleme, Uzaktan Algılama ve daha birçok ders durur; adlar birbirine benzer, konular iç içe geçer. '
          'Rehberin son bölümü bu yığını düzenlemek içindir. Dersleri hep aynı altı soruyla karşılaştırmayı, '
          'birbirine karışan çiftleri ayırmayı, elimizdeki gerçek bir problemin hangi derse düştüğünü '
          'bulmayı ve ilgi alanımıza göre bir yol seçmeyi öğreniriz. Bu not, otuz sekiz dersin özetini tekrar etmez; '
          'haritayı kullanmayı gösterir.'),
    ciktilar=[
        ('Altı ölçüt', 'Bir dersi yaklaşım, girdi, çıktı, başarı ölçütü, matematik yükü ve veri ihtiyacı açısından '
                       'tanımlamak ve iki dersi bu ölçütlerle karşılaştırmak.'),
        ('Çiftleri ayırma', 'Görüntü İşleme ile Bilgisayarlı Görü gibi sık karıştırılan çiftleri, sordukları soruya '
                            'bakarak ayırt etmek.'),
        ('Problemi derse yerleştirme', 'Bir problemi parçalarına bölüp her parçanın hangi dersin işi olduğunu '
                                       'gerekçesiyle söylemek.'),
        ('Yol haritaları', 'Altı yol haritasını sıralarıyla anlatmak ve bir hedef için uygun yolu seçmek.'),
        ('İlgi alanından seçim', 'İlgi alanlarından başlayarak seçmeli dersleri kaç alana dokunduklarına göre sıralamak.'),
    ],
    bolumler=[
        dict(baslik='Dersleri altı ölçütle karşılaştırmak', govde=[
            'İki ders aynı algoritmayı kullanabilir; bu yüzden algoritma listesine bakarak ders ayırt edilmez. Rehber, '
            'her dersi aynı altı soruyla tanımlar: <strong>yaklaşım</strong> (ders problemi nasıl ele alır), '
            '<strong>girdi</strong>, <strong>çıktı</strong>, <strong>başarı ölçütü</strong>, <strong>matematik '
            'yükü</strong> ve <strong>veri ihtiyacı</strong>. Bu bölümün sunumundaki büyük tablo, bütün derslerin bu '
            'altı ölçütlük profilidir; son iki ölçüt ayrı slaytlardadır. Aşağıda dört dersin profili, tablodan olduğu gibi alınmıştır.',
            ('tablo', ['Ölçüt', 'Görüntü İşleme', 'Bilgisayarlı Görü', 'Makine Öğrenmesi', 'Veri Madenciliği'],
             [['<strong>Yaklaşım</strong>', 'piksel düzeyinde dönüşüm', 'görüntüden anlam çıkarma',
               'istatistiksel öğrenme', 'keşfe dayalı çözümleme'],
              ['<strong>Girdi</strong>', 'görüntü', 'görüntü ya da video', 'etiketli ya da etiketsiz örnekler',
               'büyük tablo ya da işlem verisi'],
              ['<strong>Çıktı</strong>', 'işlenmiş görüntü ya da bölgeler', 'etiket, kutu, derinlik, 3B yapı',
               'tahmin yapan model', 'kural, küme, aykırı değer'],
              ['<strong>Başarı ölçütü</strong>', 'görsel kalite, PSNR (tepe sinyal-gürültü oranı)', 'doğruluk, mAP, IoU',
               'görülmemiş veride hata', 'ilginçlik, destek, güven'],
              ['<strong>Matematik yükü</strong>', 'orta: evrişim, Fourier', 'yüksek: geometri, doğrusal cebir',
               'yüksek: doğrusal cebir, olasılık, optimizasyon', 'orta'],
              ['<strong>Veri ihtiyacı</strong>', 'az; öğrenme şart değil', 'çok etiketli görüntü', 'orta ve çok',
               'çok']]),
            ('ornek', 'Tabloyu okumak', '<p>Tablodan iki karşılaştırma çıkarılabilir.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Görüntü İşleme ve Bilgisayarlı Görü.</strong> Girdi aynıdır (görüntü), çıktı farklıdır: '
             'biri işlenmiş görüntü, öbürü etiket ya da kutu verir. Başarı ölçütü de buna göre değişir: görsel kalite '
             '(PSNR) ile doğruluk, IoU (bulunan kutu ile gerçek kutunun kesişiminin birleşimine oranı) ve mAP (sınıflar '
             'üzerinden ortalaması alınmış ortalama kesinlik). Veri ihtiyacı da farklıdır: görüntü işleme için az veri yeter, '
             'bilgisayarlı görü çok etiketli görüntü ister.</li>'
             '<li><strong>Makine Öğrenmesi ve Veri Madenciliği.</strong> Girdileri birbirine yakındır (örnekler, '
             'tablo); çıktıları ve ölçütleri ayrılır. Makine öğrenmesi görülmemiş veride hatayı küçültmek ister, veri '
             'madenciliği kural, küme ya da aykırı değer bulur ve bunları ilginçlik, destek, güven ile '
             'değerlendirir.</li>'
             '<li><strong>Genel sonuç.</strong> Altı satırdan en açıklayıcı olanları çıktı ve başarı ölçütüdür: '
             'bir dersin ne ürettiğini ve neyle değerlendirildiğini söyleyebilen, dersi tanımış olur.</li></ol>'),
            'Matematik yükü ve veri ihtiyacı satırları ise bir <em>planlama</em> aracıdır. Dersi seçmeden önce '
            'yeterli matematik bilgisine ve gerekli veriye sahip olup olmadığımızı bu iki satırdan görürüz. '
            'Örneğin Optimizasyon dersinin matematik yükü profilde "kuramın kendisi", veri ihtiyacı "gerekmez" '
            'diye yazılıdır; Derin Öğrenmenin veri ihtiyacı ise "çok; GPU gerekir"dir.',
            ('hata', '<p>Profili bir derecelendirme sanmak. Tablo "hangi ders daha iyi" sorusunu cevaplamaz; yalnızca '
             'dersin neyi girdi alıp neyi çıktı verdiğini ve neyle ölçüldüğünü gösterir. Orta matematik yüklü bir '
             'ders, yüksek yüklü bir dersten daha az değerli değildir; farklı bir soruya cevap verir.</p>'),
        ]),
        dict(baslik='Sık karıştırılan çiftler', govde=[
            'Bazı ders çiftleri adlarıyla, algoritmalarıyla ya da uygulamalarıyla birbirine yakındır. Rehber bu '
            'çiftleri tek tek ele alır. Çiftlerin çoğunda ayrımı belirleyen şey algoritma değil, '
            '<em>sorulan sorudur</em>. Dört örnek:',
            ('tablo', ['Çift', 'Fark'],
             [['Görüntü İşleme ↔ Bilgisayarlı Görü', 'Görüntü işlemede girdi de çıktı da çoğunlukla görüntüdür; bilgisayarlı '
                                                      'görüde girdi görüntü, çıktı anlamdır: etiket, kutu, derinlik.'],
              ['Makine Öğrenmesi ↔ Veri Madenciliği', 'Aynı algoritmaları kullanırlar; makine öğrenmesi (MÖ) yeni örnekte tahmini, veri '
                                                       'madenciliği veride keşfi amaçlar.'],
              ['Yapay Zekâ ↔ Makine Öğrenmesi', 'Yapay zekâ (YZ) çerçevedir; MÖ bu çerçevede yalnızca veriden öğrenmeye '
                                                'odaklanır.'],
              ['Veri Bilimi ↔ Veri Madenciliği', 'Veri bilimi sorudan karara bütün süreci kapsar; veri madenciliği bu '
                                                  'süreçteki örüntü bulma adımına odaklanır.']]),
            'Bu dört cümleden üç ilişki türü okunur. Görüntü İşleme ile Bilgisayarlı Görü <em>girdisi aynı, çıktısı '
            'farklı</em> derslerdir. Makine Öğrenmesi ile Veri Madenciliği <em>yöntemi ortak, amacı farklı</em> '
            'derslerdir. Yapay Zekâ ile Makine Öğrenmesi ve Veri Bilimi ile Veri Madenciliği ise <em>çerçeve ve '
            'parça</em> ilişkisindedir: biri öbürünün içinde yer alır. Hangi çiftin hangi türden olduğunu bilmek, '
            'tabloyu ezberlemekten daha kalıcıdır.',
            ('ornek', 'Aynı yöntem, iki soru', '<p>Bir marketin satış tablosuna aynı kümeleme algoritmasını '
             'uygulayalım.</p>'
             '<ol class="nt-steps">'
             '<li>Amaç "hangi müşteri grupları var?" ise sonuç bir keşiftir; kümeler ilginçlik ve yorumlanabilirlik '
             'ile değerlendirilir. Bu bir <strong>veri madenciliği</strong> sorusudur.</li>'
             '<li>Amaç "yeni gelen müşteri hangi gruba düşer ve bir sonraki alışverişini tahmin edebilir miyiz?" ise '
             'küme, yeni örneklerde tahmin için kullanılır ve görülmemiş veride hatayla ölçülür. Bu bir '
             '<strong>makine öğrenmesi</strong> sorusudur.</li>'
             '<li>Algoritma aynıdır; değişen şey çıktının nasıl kullanıldığı ve başarının nasıl ölçüldüğüdür.</li></ol>'),
            ('hata', '<p>"Bu iki ders aynı şeyi anlatıyor, birini seçmek yeter" demek. Ortak yöntem, ortak konu '
             'anlamına gelmez; <a href="Bolum_17_Goruntu_Isleme.html">Görüntü İşleme</a> ve '
             '<a href="Bolum_18_Bilgisayarli_Goru.html">Bilgisayarlı Görü</a> aynı görüntüleri farklı amaçlarla ele '
             'alır ve biri öbürünün yerini tutmaz.</p>'),
        ]),
        dict(baslik='Gerçek bir problemi derse yerleştirmek', govde=[
            'Gerçek problemler ders adıyla gelmez; "hastane", "e-ticaret" ya da "dron" olarak gelir. Bir problemi derse '
            'yerleştirmenin yolu, onu önce parçalara bölmektir. Kullanılacak üç soru: girdi nedir, çıktı ne olmalı, '
            'başarı nasıl ölçülecek? Her parçanın cevabı, profil tablosundaki bir dersin satırına uyar. Çoğu problem '
            'tek bir derse değil, <strong>iki ya da üç derse</strong> düşer; asıl iş, her dersin payını ayırmaktır.',
            ('ornek', 'Tümör sınırlarını çizmek', '<p><em>Problem:</em> Bir hastanenin MR görüntülerinde tümörün '
             'sınırlarını otomatik çizmek.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Girdi ve çıktı.</strong> Girdi görüntü, çıktı bölgeler: bölütleme. Bu, görüntü işlemenin ve '
             'bilgisayarlı görünün temel işidir.</li>'
             '<li><strong>Bağlam.</strong> Veri klinik, etiketler az, karar sağlıkla ilgili ve sorumluluk '
             'taşıyor. Başarı, çizilen sınırın uzmanın çizdiğiyle ne kadar örtüştüğüyle ölçülür. Bunlar problemi genel bir '
             'bölütleme olmaktan çıkarıp tıbbi görüntü işleme yapar.</li>'
             '<li><strong>Cevap.</strong> Tıbbi Görüntü İşleme, Bilgisayarlı Görü ve Görüntü İşleme.</li></ol>'),
            ('ornek', 'Birlikte alınanlar listesi', '<p><em>Problem:</em> Bir e-ticaret sitesinde "bunu alanlar şunları '
             'da aldı" listesini kurmak.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Parça 1.</strong> Hangi ürünlerin birlikte alındığını bulmak, işlem verisinde örüntü '
             'aramaktır: birliktelik kuralları, veri madenciliğinden gelir.</li>'
             '<li><strong>Parça 2.</strong> Bulunan ilişkiyi kullanıcıya sıralı bir liste olarak sunmak, bilgi '
             'erişimi ve öneri sistemlerinin işidir. Başarı, kullanıcının aldığı ürünlerin listenin üst sıralarında '
             'çıkmasıyla ölçülür.</li>'
             '<li><strong>Cevap.</strong> Bilgi Erişimi ve Öneri Sistemleri ile Veri Madenciliği.</li></ol>'),
            ('ornek', 'Rüzgârda dengelenen dron', '<p><em>Problem:</em> Bir insansız hava aracının rüzgârda dengede '
             'kalmayı deneyerek öğrenmesi.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Etiket var mı?</strong> Yok. Doğru hareketi söyleyen bir öğretmen yoktur; yalnızca '
             'dengede kalınca bir ödül vardır ve başarı toplanan ödülle ölçülür. Ödülle deneme yanılma, '
             '<a href="Bolum_07_Pekistirmeli_Ogrenme.html">Pekiştirmeli Öğrenme</a> dersinin sorusudur.</li>'
             '<li><strong>Gövde ve algılayıcılar.</strong> Araç fiziksel bir sistemdir; algılama ve eyleme geçirme '
             'robotiğin konusudur.</li>'
             '<li><strong>Cevap.</strong> Pekiştirmeli Öğrenme ve Robotik.</li></ol>'),
            'Üç örnekte de aynı yöntem işledi: önce girdi, çıktı ve ölçüt belirlendi; sonra her parça bir dersin '
            'profiline eşlendi. Rehberin "Hangi ders?" sorularının hepsi aynı kalıpla çözülür.',
        ]),
        dict(baslik='Yol haritaları', govde=[
            'Bir dersi seçmek bir karardır; bir <em>yol</em> seçmek ise bir dizi karardır. Rehber altı yol önerir. '
            'Her yol, temel derslerden uzmanlığa doğru sıralanmış altı dersten oluşur. Yollar kesişir: örneğin '
            'Doğrusal Cebir üç yolun başındadır, Derin Öğrenme üç yolun içindedir.',
            ('tablo', ['Yol', 'Amaç', 'Sıra'],
             [['<strong>Görü yolu</strong>', 'Görüntüden anlam çıkaran sistemler',
               'Doğrusal Cebir → Sayısal Sinyal İşleme → Görüntü İşleme → Bilgisayarlı Görü → Derin Öğrenme → '
               'Tıbbi Görüntü İşleme'],
              ['<strong>Dil yolu</strong>', 'Metin ve konuşmayla çalışan sistemler',
               'Olasılık ve İstatistik → Makine Öğrenmesi → Doğal Dil İşleme → Derin Öğrenme → Üretken Modeller → '
               'Bilgi Erişimi ve Öneri Sistemleri'],
              ['<strong>Veri yolu</strong>', 'Veriden karar ve öngörü çıkarmak',
               'Olasılık ve İstatistik → Veri Bilimi → Veri Madenciliği → Büyük Veri → Zaman Serisi → Sosyal Ağ '
               'Analizi'],
              ['<strong>Robotik yolu</strong>', 'Fiziksel dünyada algılayıp hareket etmek',
               'Doğrusal Cebir → Optimizasyon → Robotik → Pekiştirmeli Öğrenme → Çok Etmenli Sistemler → Gömülü YZ'],
              ['<strong>Kuram yolu</strong>', 'Araştırmaya hazırlanmak',
               'Doğrusal Cebir → Olasılık ve İstatistik → Optimizasyon → Bilgi Kuramı → Olasılıksal Grafik Modeller → '
               'Makine Öğrenmesi'],
              ['<strong>Üretim yolu</strong>', 'Modeli gerçek bir ürüne dönüştürmek',
               'Makine Öğrenmesi → Derin Öğrenme → GPU ve Paralel Hesaplama → MLOps → Gömülü YZ → '
               'Siber Güvenlikte YZ']]),
            ('ornek', 'İki yolu birlikte izlemek', '<p>Bir öğrenci Dil yolu ile Üretim yolunu birlikte izlemek '
             'istiyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Ortak dersleri bulmak.</strong> Dil yolu: Olasılık ve İstatistik, Makine Öğrenmesi, Doğal '
             'Dil İşleme, Derin Öğrenme, Üretken Modeller, Bilgi Erişimi. Üretim yolu: Makine Öğrenmesi, Derin '
             'Öğrenme, GPU, MLOps, Gömülü YZ, Siber Güvenlikte YZ. Ortak olanlar Makine Öğrenmesi ve Derin '
             'Öğrenmedir (2 ders).</li>'
             '<li><strong>Toplam.</strong> <span class="m">6 + 6 − 2 = 10</span> ders; ortak dersler bir kez '
             'alınır.</li>'
             '<li><strong>Sonuç.</strong> İkinci yol 6 ders yerine yalnızca 4 ek ders getirir. Yolların '
             'kesişmesi, ikinci yolu ucuza getirir.</li></ol>'),
            'Yollar bir zorunluluk değil, bir sıralama önerisidir: "bu hedef için hangi derse önce bakmalıyım" '
            'sorusunu cevaplarlar. Başta gelen dersler ardından gelenleri kolaylaştırır; asıl ön koşullar her dersin kendi bölümündedir.',
        ]),
        dict(baslik='İlgi alanından seçmeli derse', govde=[
            'Rehber ayrıca dersleri sekiz ilgi alanına göre listeler: görüntü ve video, dil ve konuşma, veri ve iş '
            'dünyası, robotlar ve fiziksel dünya, matematik ve kuram, sistemler ve donanım, güven-toplum-sağlık, '
            'oyunlar ve karar verme. Bir ders birden çok alana girebilir. Seçim kuralı basittir: bir ya da birkaç '
            'ilgi alanı seçilir ve dersler, kaç alana dokunduklarına göre sıralanır.',
            ('ornek', 'İki alanı birlikte seçmek', '<p>Bir öğrenci "Görüntü ve video" ile "Güven, toplum ve sağlık" '
             'alanlarını seçiyor.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Birinci liste.</strong> Görüntü ve video: Görüntü İşleme, Bilgisayarlı Görü, Tıbbi Görüntü '
             'İşleme, Uzaktan Algılama, Bilgisayar Grafiği, Biyometri, Sayısal Sinyal İşleme, Derin Öğrenme '
             '(8 ders).</li>'
             '<li><strong>İkinci liste.</strong> Güven, toplum ve sağlık: Açıklanabilir YZ ve Etik, Siber Güvenlikte '
             'YZ, Tıbbi Görüntü İşleme, Biyoenformatik, Biyometri (5 ders).</li>'
             '<li><strong>Sayım.</strong> İki listede de yer alan dersler Tıbbi Görüntü İşleme ve Biyometri\'dir: '
             'her biri 2 alana dokunur. Toplam <span class="m">8 + 5 − 2 = 11</span> farklı ders vardır; '
             'kalan 9\'u (6 + 3) 1 alana dokunur.</li>'
             '<li><strong>Sıralama.</strong> Önce Tıbbi Görüntü İşleme ve Biyometri gelir. Öğrenci bunlardan '
             'başlayıp ardından Bilgisayarlı Görü ve Açıklanabilir YZ gibi tek alanlı derslerle genişletebilir.</li></ol>'),
            'Sıralama bir karar değil, bir başlangıç noktasıdır. İlgi alanı seçimi derslerin ön koşullarını '
            'ortadan kaldırmaz; seçilen dersin ön koşulları varsa onlara önce bakılır.',
            ('hata', '<p>Yalnızca en çok alana dokunan dersleri seçmek. Çok alana dokunan ders çoğu zaman bir kesişim '
             'dersidir ve ilginin derin bir yönünü karşılamayabilir. Sıralamanın birinci sırası ile en çok '
             'ilgi duyulan konuyu öğreten ders aynı olmayabilir.</p>'),
        ]),
    ],
    ozet=[
        'Dersleri algoritma değil, altı ölçüt ayırır: yaklaşım, girdi, çıktı, başarı ölçütü, matematik yükü, veri '
        'ihtiyacı; en açıklayıcıları çıktı ve ölçüttür.',
        'Sık karıştırılan çiftler üç türdendir: girdisi aynı çıktısı farklı, yöntemi ortak amacı farklı, çerçeve ve '
        'parça.',
        'Bir problem girdi, çıktı ve başarı ölçütüyle parçalara bölünür; çoğu problem birden çok dersin birleşimidir.',
        'Altı yol haritası (görü, dil, veri, robotik, kuram, üretim) temel derslerden uzmanlığa doğru sıralanmıştır ve kesişir.',
        'İlgi alanından seçimde dersler kaç alana dokunduklarına göre sıralanır; sıralama başlangıç noktasıdır, '
        'ön koşulların yerine geçmez.',
    ],
    sorular=[
        ('"Görüntü İşleme" ile "Bilgisayarlı Görü" profillerinde çıktı ve başarı ölçütü satırları nasıl farklıdır?',
         'Görüntü İşlemede çıktı işlenmiş görüntü ya da bölgeler, ölçüt görsel kalite ve PSNR\'dir. Bilgisayarlı '
         'Görüde çıktı etiket, kutu, derinlik ya da 3B yapı; ölçüt doğruluk, mAP ve IoU\'dur. Girdi aynıdır, anlam '
         'çıkarma çıktıyı ve ölçütü değiştirir.'),
        ('Bir ilgi alanı seçiminde A listesi 6, B listesi 4 ders içeriyor ve 2 ders iki listede de yer alıyor. '
         'Kaç farklı ders vardır, kaç ders 2 alana dokunur?',
         'Farklı ders sayısı <span class="m">6 + 4 − 2 = 8</span>. İki listede de yer alan 2 ders 2 alana dokunur; '
         'kalan 6 ders 1 alana dokunur.'),
        ('Bir yol 6 dersten oluşuyor. Bir öğrenci iki yolu izliyor ve yolların 2 ortak dersi var. Kaç ders alır?',
         '<span class="m">6 + 6 − 2 = 10</span> ders. Ortak dersler bir kez alınır; ikinci yol 4 ek ders getirir.'),
        ('Üç yolun listelerinde bir ders sırasıyla 5., 4. ve 2. sırada yer alıyor. Bu hangi derstir '
         've hangi yollardır?',
         'Derin Öğrenme: Görü yolunda 5., Dil yolunda 4., Üretim yolunda 2. sıradadır (yolların sıralarına '
         'bakarak sayılır).'),
        ('Bir fırının sıcaklığını "biraz sıcak", "çok sıcak" gibi kurallarla denetlemek hangi derse girer? '
         'Neden Makine Öğrenmesi değil?',
         'Bulanık Mantık: keskin sınırı olmayan dilsel kurallar ve denetim bu dersin klasik uygulamasıdır. Burada '
         'örneklerden öğrenilen bir model değil, elle yazılmış kurallar vardır.'),
        ('Bir bankanın ağ trafiğinde olağandışı bağlantıları yakalamak hangi derslerin işidir?',
         'Aykırı değer bulma veri madenciliğinden gelir. Saldırgan uyum sağladığı için problem bir siber güvenlik '
         'problemi de olur. Cevap: Veri Madenciliği ve Siber Güvenlikte YZ.'),
    ],
    ileri=[
        'S. Russell ve P. Norvig, <em>Artificial Intelligence: A Modern Approach</em>: yapay zekâ alanının dallarını '
        'tek kitapta bir arada gösterir; bu rehberin haritası için geniş bir arka plandır.',
        'T. M. Mitchell, <em>Machine Learning</em> (1997): makine öğrenmesini ölçüt ve yöntemleriyle tanımlar; '
        'veri madenciliği ve istatistikle farkı anlamak için iyi bir başlangıçtır.',
        'T. Hastie, R. Tibshirani ve J. Friedman, <em>The Elements of Statistical Learning</em>: istatistik ve makine '
        'öğrenmesinin ortak yöntemlerini matematiksel derinlikle anlatır; Kuram yolundaki okurlar için uygundur.',
    ],
)
