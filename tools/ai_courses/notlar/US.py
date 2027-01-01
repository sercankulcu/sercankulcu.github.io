# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 11 ders notu, Uzman Sistemler ve Bilgi Temsili: kural tabanı ve ileri zincirleme, geri zincirleme, açıklama ve güven çarpanları.',
    lead=('Bir servis teknisyeni "far sönükse akü zayıftır, motor da dönmüyorsa akü boşalmıştır" diye düşünür ve bunu '
          'yıllar içinde yüzlerce arızada sınar. Bu bilgiyi eğer-ise kuralları olarak bir programa yazarsak program, '
          'teknisyen olmadan da arızayı bulabilir ve neden öyle düşündüğünü söyleyebilir. Uzman sistemler ve bilgi temsili '
          'dersi, bilginin bilgisayarın akıl yürütebileceği biçimde nasıl yazılacağını ve bu bilgiden sonucun nasıl '
          'çıkarılacağını öğretir. Bu not dersi tanıtır ve üç çekirdek fikri küçük, elle izlenebilen örneklerle gösterir.'),
    ciktilar=[
        ('Kural tabanı', 'Bir alanın bilgisini olgular ve eğer-ise kuralları olarak yazmak; çıkarım motorunun '
                         'çalışma döngüsünü anlatmak.'),
        ('İleri zincirleme', 'Küçük bir kural tabanında ileri zincirlemeyi adım adım yürütmek ve çatışma çözümünü '
                             'uygulamak.'),
        ('Geri zincirleme', 'Bir hedefi geri zincirlemeyle kanıtlamak, kullanıcıya hangi soruların sorulacağını '
                            'söylemek ve sonucu açıklamak.'),
        ('Güven çarpanı', 'Bir kuralın ve iki kuralın birlikte verdiği güveni MYCIN biçimindeki çarpanlarla hesaplamak.'),
        ('Dersin yeri', 'Ontolojiyi ve bilgi çizgesini kural tabanından ayırmak; uzman sistemleri makine öğrenmesi, '
                        'bulanık mantık ve olasılıksal modellerden ayıran noktaları söylemek.'),
    ],
    giris=[
        'Makine öğrenmesinde bilgi örneklerden çıkarılır. Uzman sistemlerde ise bilgi bir insandan alınır ve açıkça '
        'yazılır: "şu belirtiler varsa şu sonuç çıkar". Bilginin açık yazılması iki şey sağlar. Birincisi, sistem '
        'sonucuna hangi kurallarla vardığını gösterebilir, yani kendini açıklar. İkincisi, bilgi sistemden bağımsız '
        'olarak okunabilir ve düzeltilebilir: bir kuralı değiştirmek için modeli yeniden eğitmek gerekmez.',
        'Dersin sorusu bu yüzden iki parçalıdır. <strong>Temsil:</strong> bilgi hangi biçimde yazılırsa hem insana '
        'anlamlı hem de bilgisayara işlenebilir olur? <strong>Çıkarım:</strong> yazılmış bilgiden yeni bilgiyi hangi '
        'yöntemle türetiriz? Kural, mantık, çerçeve ve ontoloji farklı temsil dilleridir; zincirleme ise bunların '
        'üzerinde çalışan çıkarım yöntemlerinden biridir.',
        ('h3', 'Bilginin yazılması neden zor?'),
        'Bir uzman, bildiğinin çoğunu söyleyemez: deneyimli bir teknisyen "bu ses bana yanlış geliyor" der ama kuralı '
        'yazamaz. Bilgiyi uzmandan çıkarıp kurala dökmeye <em>bilgi edinme</em> denir ve sistemlerin darboğazı olarak '
        'bilinir. Kural sayısı arttıkça bir kural ötekinin ateşlenmesini engelleyebilir (gölgeleme) ya da onunla çelişebilir. Bu yüzden ders, çıkarım '
        'yöntemlerinin yanında bilgi tabanını nasıl denetleyip bakımda tutacağımızı da ele alır. Bilgi yalnız '
        'kurallarla da yazılmaz: nesneler, sınıflar ve ilişkiler ontolojiyle temsil edilir (üçüncü çekirdek bölüm).',
    ],
    cekirdek=[
        dict(baslik='Kural tabanı ve ileri zincirleme', govde=[
            'Bir kural tabanlı sistemin üç parçası vardır: <strong>olgular</strong> (şu an doğru bilinenler), '
            '<strong>kurallar</strong> (EĞER koşullar İSE sonuç) ve kuralları olgulara uygulayan '
            '<strong>çıkarım motoru</strong>. <em>İleri zincirleme</em> (forward chaining) olgulardan başlar: koşulları '
            'olgularla sağlanan bir kural bulunur, ateşlenir ve sonucu yeni bir olgu olarak eklenir. Yeni olgu başka '
            'kuralları uygun hale getirebilir; hiçbir kural kalmayıncaya kadar döngü sürer.',
            ('tanim', 'Çıkarım motorunun döngüsü', '<p><strong>1. Eşle:</strong> koşulları olgularla sağlanan ve henüz '
             'ateşlenmemiş kuralları bul (çatışma kümesi). <strong>2. Seç:</strong> çatışma çözümüyle birini seç '
             '(örneğin en çok koşullu, yani en özel olanı). <strong>3. Ateşle:</strong> sonucu olgulara ekle. Küme '
             'boşalınca dur.</p>'),
            ('ornek', 'Akü arızasının izlenmesi', '<p>Kural tabanı (arıza teşhisi örneğinin küçük bir parçası; ∧ işareti "ve" demektir):</p>'
             '<ul><li><span class="m">K1:</span> far sönük → akü zayıf</li>'
             '<li><span class="m">K2:</span> motor dönmüyor ∧ akü zayıf → akü boşalmış</li>'
             '<li><span class="m">K3:</span> akü boşalmış ∧ akü eski → aküyü değiştir</li>'
             '<li><span class="m">K4:</span> akü boşalmış ∧ akü yeni → aküyü şarj et</li>'
             '<li><span class="m">K5:</span> yakıt göstergesi boş → depo boş</li></ul>'
             '<p>Başlangıç olguları: <em>far sönük</em>, <em>motor dönmüyor</em>, <em>akü eski</em>.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Tur 1.</strong> Çatışma kümesi {K1}: K2 için "akü zayıf" yok, K3 ve K4 için "akü boşalmış" yok, '
             'K5 için gösterge olgusu yok. K1 ateşlenir; yeni olgu <em>akü zayıf</em>.</li>'
             '<li><strong>Tur 2.</strong> Çatışma kümesi {K2}. K2 ateşlenir; yeni olgu <em>akü boşalmış</em>.</li>'
             '<li><strong>Tur 3.</strong> Çatışma kümesi {K3}: K4 için "akü yeni" olgusu yok, eşleşmez. K3 ateşlenir; '
             'yeni olgu <em>aküyü değiştir</em>.</li>'
             '<li><strong>Tur 4.</strong> Ateşlenmemiş ve eşleşen kural kalmadı; sistem durur.</li></ol>'
             '<p>Beş kuraldan üçü ateşlendi; K4 ve K5 hiç eşleşmedi. Çıkarılan zincir: far sönük → akü zayıf → akü '
             'boşalmış → aküyü değiştir. Bu zincir aynı zamanda sistemin vereceği açıklamadır.</p>'),
            ('h3', 'Çatışma çözümü'),
            'Bir turda birden çok kural eşleşebilir. Hangisinin önce ateşleneceği <em>çatışma çözümü</em> stratejisiyle '
            'belirlenir. Yaygın stratejiler şunlardır: <strong>özgüllük</strong> (koşulu daha çok olan kural önce, çünkü '
            'daha özel bir durumu anlatır), <strong>öncelik</strong> (kurala elle verilen sayı), <strong>yenilik</strong> '
            '(en son eklenen olguyu kullanan kural önce) ve kural sırası. Büyük sistemlerde her turda bütün kuralları '
            'olgularla baştan karşılaştırmak yavaştır; Rete algoritması eşleşmeleri saklayıp yalnızca değişen olgulara '
            'bağlı olanları yeniden hesaplar. Yaygın kural motorlarından CLIPS bunu, Drools ise ondan türeyen Phreak algoritmasını kullanır.',
            ('hata', '<p>Bir kuralı aynı olgularla sonsuza kadar ateşlemek. Koşulları sağlanan kural her turda yeniden '
             'eşleşirse sistem hiç durmaz. Motorlar bunu, bir kuralın aynı olgu kümesiyle yalnız bir kez ateşlenmesiyle '
             've ateşlenmiş kuralları çatışma kümesinden çıkararak önler (yukarıdaki "henüz ateşlenmemiş" koşulu). Ayrıca '
             'kural yazarken, olgu eklemeyen ya da kendi koşulunu yeniden üreten kurallardan kaçınılır.</p>'),
        ]),
        dict(baslik='Geri zincirleme, açıklama ve güven çarpanları', govde=[
            '<em>Geri zincirleme</em> (backward chaining) hedeften başlar. Hedefi sonuç olarak veren bir kural bulunur ve '
            'kuralın koşulları alt hedefler olur. Bir alt hedef olguysa kanıtlanmıştır; başka bir kuralın sonucuysa '
            'onun koşullarına inilir; ne olgu ne de bir kuralın sonucuysa kullanıcıya sorulur. Bu yöntem, '
            'mantık programlama dili Prolog\'un çalışma biçimidir ve tanı sistemlerinde doğaldır: yalnız hedefle ilgili soruları sorar.',
            ('ornek', 'Hedeften geriye doğru', '<p>Yukarıdaki kural tabanı kullanılıyor, başlangıçta hiçbir olgu bilinmiyor. '
             'Hedef: <em>aküyü şarj et</em>. Koşullar soldan sağa, derinlik öncelikli denenir; kullanıcının cevapları '
             'parantez içinde.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Hedef:</strong> aküyü şarj et. Bunu yalnız K4 verir; alt hedefler: akü boşalmış, akü yeni.</li>'
             '<li><strong>Alt hedef:</strong> akü boşalmış. Bunu K2 verir; alt hedefler: motor dönmüyor, akü zayıf.</li>'
             '<li><strong>Soru 1:</strong> motor dönmüyor mu? (evet).</li>'
             '<li><strong>Alt hedef:</strong> akü zayıf. K1 verir; alt hedef: far sönük.</li>'
             '<li><strong>Soru 2:</strong> far sönük mü? (evet). Akü zayıf, sonra akü boşalmış kanıtlandı.</li>'
             '<li><strong>Soru 3:</strong> akü yeni mi? (hayır). K4 başarısız; başka kural yok, hedef kanıtlanamadı.</li></ol>'
             '<p>Üç soru soruldu. İlk cevap "hayır" olsaydı yalnız bir soruyla (motor dönmüyor mu?) K2 ve dolayısıyla K4 '
             'elenir, sistem dururdu. Hedef <em>aküyü değiştir</em> olsaydı sorular aynı olur, üçüncüsü "akü eski mi?" '
             'diye sorulur ve cevap evetse hedef kanıtlanırdı. İleri zincirleme ise olgular baştan verildiği için bu '
             'soruları sormaz; hangi olguların toplanacağı önceden bilinmiyorsa geri zincirleme daha az veri ister.</p>'),
            ('tablo', ['', 'İleri zincirleme', 'Geri zincirleme'],
             [['<strong>Başlangıç</strong>', 'olgular', 'hedef'],
              ['<strong>Yön</strong>', 'veriden sonuca', 'sonuçtan veriye'],
              ['<strong>Uygun iş</strong>', 'izleme, yapılandırma: çok sonuç çıkar', 'tanı, soru-cevap: belirli bir hipotezi sınar'],
              ['<strong>Ders aracı</strong>', 'CLIPS, Drools', 'Prolog']]),
            ('h3', 'Açıklama birimi'),
            'Uzman sistemlerin güveni kazanmasının nedeni açıklamadır. Kullanıcı iki soru sorabilir. Sistem '
            'ona bir soru yöneltince <em>Neden?</em> diye sorar ve "bu bilgiye şu kuralı denemek için ihtiyacım var" cevabını alır; yukarıdaki '
            'örnekte "motor dönmüyor mu?" sorusunun nedeni K2\'dir. Sonuç çıkınca <em>Nasıl?</em> diye sorar ve "bu sonuca şu kural '
            've şu olgularla vardım" cevabını alır: kuralların zinciri açıklamadır. Öğrenilmiş modellerde bu açıklamayı '
            'sonradan aramak gerekir (bkz. <a href="Bolum_15_Aciklanabilir_YZ_ve_Etik.html">Açıklanabilir YZ ve Etik</a>).',
            ('h3', 'Belirsizlik: güven çarpanları'),
            'Gerçek kurallar kesin değildir. 1970\'lerde kan enfeksiyonları için geliştirilen uzman sistem MYCIN, kurallara <em>güven çarpanı</em> (certainty factor, GÇ) ekler. '
            'Çarpan −1 ile 1 arasında bir sayıdır; bu bölümde yalnız olumlu değerler ele alınır. Bir kuralın sonucunun '
            'güveni, koşullarının güveninin en küçüğü ile kuralın kendi çarpanının çarpımıdır. Aynı sonucu destekleyen '
            'iki kuralın güvenleri <span class="m">g₁</span> ve <span class="m">g₂</span> ise birleşik güven '
            '<span class="m">g₁ + g₂ · (1 − g₁)</span> olur.',
            ('ornek', 'İki kural, bir hipotez', '<p>Hipotez H için iki kural var. Kural a: A ∧ B → H, kural çarpanı 0,9; '
             'olguların güveni GÇ(A) = 0,8 ve GÇ(B) = 0,6. Kural b: C → H, kural çarpanı 1,0 ve GÇ(C) = 0,5 '
             '(değerler temsilidir).</p>'
             '<ol class="nt-steps">'
             '<li><strong>Kural a.</strong> Koşulların en küçüğü <span class="m">min(0,8; 0,6) = 0,6</span>; '
             '<span class="m">0,6 × 0,9 = 0,54</span>.</li>'
             '<li><strong>Kural b.</strong> <span class="m">0,5 × 1,0 = 0,50</span>.</li>'
             '<li><strong>Birleştirme.</strong> <span class="m">0,54 + 0,50 · (1 − 0,54) = 0,54 + 0,23 = 0,77</span>.</li></ol>'
             '<p>İki zayıf kanıt birlikte daha güçlü bir sonuç verdi (0,77), ama güven hiçbir zaman 1\'i aşmaz. '
             'Birleştirme sırası sonucu değiştirmez: <span class="m">0,50 + 0,54 · 0,50 = 0,77</span>.</p>'),
            ('hata', '<p>Güven çarpanını olasılık sanmak. Çarpanlar kuralların uzman tarafından yazılan inanç '
             'derecelerinden hesaplanır; olasılık kurallarına uymak zorunda değildir ve aynı sonucu destekleyen kanıtlar birbirinden '
             'bağımsız varsayılır. Belirsizliği tutarlı biçimde ele almak için '
             '<a href="Bolum_12_Olasiliksal_Grafik_Modeller.html">Olasılıksal Grafik Modeller</a> kullanılır; kısmi '
             'doğruluk ise <a href="Bolum_09_Bulanik_Mantik.html">Bulanık Mantık</a> konusudur.</p>'),
        ]),
        dict(baslik='Ontolojiler ve bilgi çizgeleri', govde=[
            'Kurallar "ne yapmalı" bilgisini iyi yazar, ama bir alanın <em>neleri</em> içerdiğini yazmak için ayrı '
            'bir dile ihtiyaç vardır. Köpek bir memelidir, memeli bir hayvandır: bu tür sınıf ilişkileri '
            '<strong>ontolojide</strong> tutulur. Bilgi, <em>üçlüler</em> (özne, ilişki, nesne) biçiminde yazılırsa, '
            'bütün bilgi tabanı bir <em>bilgi çizgesi</em> olur: düğümler kavramlar ya da nesneler, kenarlar ilişkilerdir. Üçlü, '
            'web\'de bilgi yazma standardı RDF\'nin ve Google\'ın bilgi çizgesi gibi uygulamaların temel veri modelidir. Ontoloji dili OWL ise üçlülere sınıf, '
            'alt sınıf ve kısıtlama gibi anlamlar katar.',
            ('tanim', 'Üçlü ve alt sınıf kuralı', '<p>Bir üçlü <span class="m">(özne, ilişki, nesne)</span> biçimindedir, '
             'örneğin <span class="m">(Rex, tür, Köpek)</span>. İki temel çıkarım yeterlidir: '
             '<strong>(1)</strong> (X, altSınıfı, Y) ve (Y, altSınıfı, Z) ise (X, altSınıfı, Z); '
             '<strong>(2)</strong> (a, tür, X) ve (X, altSınıfı, Y) ise (a, tür, Y). Buna kalıtım da denir: alt sınıf '
             'üst sınıfın özelliklerini miras alır.</p>'),
            ('ornek', 'Küçük bir hayvan ontolojisi', '<p>Yazılmış (açık) yedi üçlü var:</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>No</th><th>Özne</th><th>İlişki</th>'
             '<th>Nesne</th></tr></thead><tbody>'
             '<tr><td>1</td><td>Köpek</td><td>altSınıfı</td><td>Memeli</td></tr>'
             '<tr><td>2</td><td>Kedi</td><td>altSınıfı</td><td>Memeli</td></tr>'
             '<tr><td>3</td><td>Memeli</td><td>altSınıfı</td><td>Hayvan</td></tr>'
             '<tr><td>4</td><td>Kuş</td><td>altSınıfı</td><td>Hayvan</td></tr>'
             '<tr><td>5</td><td>Rex</td><td>tür</td><td>Köpek</td></tr>'
             '<tr><td>6</td><td>Minnoş</td><td>tür</td><td>Kedi</td></tr>'
             '<tr><td>7</td><td>Maviş</td><td>tür</td><td>Kuş</td></tr>'
             '</tbody></table></div>'
             '<ol class="nt-steps">'
             '<li><strong>Kural 1\'i uygula.</strong> (1)+(3): Köpek altSınıfı Hayvan; (2)+(3): Kedi altSınıfı Hayvan. '
             'İki yeni üçlü.</li>'
             '<li><strong>Kural 2\'yi uygula.</strong> Rex: Memeli ve Hayvan (2 üçlü). Minnoş: Memeli ve Hayvan '
             '(2 üçlü). Maviş: Hayvan (1 üçlü). Beş yeni üçlü.</li>'
             '<li><strong>Toplam.</strong> 7 açık + 2 + 5 = 14 üçlü; 7\'si çıkarımla bulundu.</li>'
             '<li><strong>Sorgu.</strong> "Hayvan olan bütün nesneler" (bilgi çizgelerinin sorgu dili SPARQL\'de <span class="m">?x tür Hayvan</span> '
             'örüntüsü) üç sonuç verir: Rex, Minnoş, Maviş. "Memeli olanlar" ise ikisini verir: Rex ve Minnoş.</li></ol>'
             '<p>Maviş için "Hayvan" olduğunu kimse yazmadı; ontoloji bunu alt sınıf zincirinden türetti. Çıkarım '
             'olmadan sorgu yalnız açık yazılanı bulurdu ve hayvan sorgusu boş dönerdi.</p>'),
            ('h3', 'Çerçeveler ve anlamsal ağlar'),
            'Aynı bilgiyi nesne odaklı yazmak da mümkündür. <em>Çerçeve</em> (frame), bir nesnenin yuvalarını (slot) '
            'tutar: Rex çerçevesinin "tür" yuvası Köpek, "sahibi" yuvası bir kişidir. Yuva değeri yoksa üst sınıfın '
            'varsayılan değeri kullanılır; bu, sınıf hiyerarşisinde kalıtımdır ve Java\'daki kalıtıma benzer. '
            '<em>Anlamsal ağ</em> ise aynı bilgiyi düğüm ve etiketli kenarlarla çizer; üçlüler bunun ve çerçevenin '
            'sade biçimidir. Betimleme mantıkları bu yapılara tutarlı, karar verilebilir (her sorunun sonlu adımda cevaplanabildiği) bir mantıksal temel sağlar.',
            ('hata', '<p>Ontolojide yazılmayan bir olguyu yanlış saymak. OWL açık dünya varsayımıyla çalışır: '
             '"Maviş bir köpek değildir" yazılmamışsa sistem bunu bilmez, yanlış da saymaz. Prolog ve CLIPS ise '
             'kapalı dünya varsayımıyla çalışır: kanıtlanamayan şey yanlış sayılır. Örneğin koşulu "akü yeni değil" olan '
             'bir kural, "akü yeni" olgusu yazılmadığı sürece bu koşulu doğru sayar. İki dünya varsayımını karıştırmak mantıksız sonuçlara '
             'götürür.</p>'),
        ]),
    ],
    ozet=[
        'Uzman sistem, uzmanın bilgisini olgular ve eğer-ise kuralları olarak bilgi tabanına yazar; çıkarım motoru '
        'kuralları eşleyip seçerek ateşler.',
        'İleri zincirleme olgulardan başlayıp ulaşılabilen her sonucu türetir; çatışma çözümü (özgüllük, öncelik, '
        'yenilik) aynı turda eşleşen kurallardan hangisinin önce ateşleneceğini belirler.',
        'Geri zincirleme hedeften başlar, alt hedeflere iner ve yalnız gerekli olguları sorar; kural zinciri sonucun '
        'açıklamasıdır (neden ve nasıl soruları).',
        'Güven çarpanlarında kural sonucu min(koşullar) × kural çarpanıdır; aynı sonucu veren iki kural '
        '<span class="m">g₁ + g₂(1 − g₁)</span> ile birleşir.',
        'Ontoloji, alanın sınıflarını ve ilişkilerini üçlülerle yazar; alt sınıf çıkarımı yazılmayan bilgiyi türetir. '
        'Açık dünya (OWL) ile kapalı dünya (Prolog, CLIPS) varsayımları farklıdır.',
    ],
    sorular=[
        ('Kurallar: K1: A ∧ B → C; K2: C → D; K3: D ∧ E → F; K4: B → E. Başlangıç olguları A ve B. Kurallar her turda '
         'listedeki sırayla denenerek ileri zincirleme yürütülüyor (bir tur içinde eklenen olgu aynı turda '
         'kullanılabiliyor). Hangi olgular hangi turda eklenir, kaç tur gerekir?',
         'Tur 1: K1 ile C, K2 ile D, K3 için E yok, K4 ile E eklenir. Tur 2: K3 ile F eklenir. Tur 3: yeni olgu '
         'eklenmez, sistem durur. Eklenen olgular C, D, E, F; üç tur gerekir (üçüncüsü yalnız durma denetimidir).'),
        ('Metindeki kural tabanında hedef "aküyü şarj et" ve kullanıcı ilk soruya ("motor dönmüyor mu?") "hayır" '
         'cevabı veriyor. Geri zincirleme kaç soru sorar ve sonuç ne olur?',
         'Hedef K4\'e, onun ilk alt hedefi "akü boşalmış" K2\'ye iner; K2\'nin ilk koşulu "motor dönmüyor" sorulur '
         've cevap hayır olduğundan K2 başarısız olur. "Akü boşalmış" başka kuralla elde edilemez, K4 başarısız olur. '
         'Yalnız 1 soru sorulur; hedef kanıtlanamaz.'),
        ('Bir hipotez için iki kural var: kural a çarpanı 0,8, koşullarının güvenleri 0,7 ve 0,9; kural b çarpanı 0,6, '
         'tek koşulunun güveni 0,5. Birleşik güven kaçtır?',
         'Kural a: min(0,7; 0,9) × 0,8 = 0,7 × 0,8 = 0,56. Kural b: 0,5 × 0,6 = 0,30. Birleşik: '
         '0,56 + 0,30 × (1 − 0,56) = 0,56 + 0,132 = 0,692.'),
        ('Ontolojide Kartal altSınıfı Kuş, Kuş altSınıfı Hayvan ve Zeus tür Kartal üçlüleri var. Alt sınıf ve tür '
         'çıkarımları uygulanınca hangi yeni üçlüler bulunur?',
         'Kartal altSınıfı Hayvan (alt sınıf geçişliliği). Zeus tür Kuş ve Zeus tür Hayvan (tür çıkarımı). Toplam 3 yeni '
         'üçlü.'),
        ('Kurallar: K1: A → X; K2: A ∧ B → Y; K3: B → Z. Olgular A ve B. Özgüllük çatışma çözümüyle ateşlenme sırası '
         'nedir? Her kural olgu kümesiyle yalnız bir kez ateşlenirse toplam kaç ateşleme olur?',
         'Üç kural da eşleşir. K2 iki koşulludur, en özeldir ve ilk ateşlenir. K1 ve K3 birer koşulludur; eşitlik '
         'kural sırasıyla çözülürse sıra K2, K1, K3 olur. Her kural bir kez ateşlendiği için toplam 3 ateşleme '
         'yapılır ve sistem durur.'),
        ('Bir ontolojide "Ali tür Hasta" yazılıdır, "Ali tür Sağlıklı" yazılı değildir. OWL ve Prolog bu soruya nasıl '
         'cevap verir: Ali sağlıklı mı?',
         'OWL açık dünya varsayımıyla "bilinmiyor" der: yazılmamış olgu yanlış sayılmaz. Prolog kapalı dünya '
         'varsayımıyla "hayır" (kanıtlanamıyor) der. Aynı bilgi tabanı iki sistemde farklı sorgu sonucu verir; hangi '
         'varsayımın gerektiği uygulamaya bağlıdır.'),
    ],
    ileri=[
        'P. Jackson, <em>Introduction to Expert Systems</em> (3. baskı, 1999): kural tabanlı sistemleri, zincirlemeyi ve '
        'bilgi edinmeyi ders kitabı düzeyinde anlatır.',
        'R. J. Brachman ve H. J. Levesque, <em>Knowledge Representation and Reasoning</em> (2004): mantık, kurallar, '
        'çerçeveler ve betimleme mantıklarına temsil ve çıkarım açısından bakar.',
        'B. G. Buchanan ve E. H. Shortliffe (ed.), <em>Rule-Based Expert Systems</em> (1984): MYCIN deneylerini ve '
        'güven çarpanlarını kaynağından okumayı sağlar.',
    ],
)
