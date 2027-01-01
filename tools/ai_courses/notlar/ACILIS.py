# -*- coding: utf-8 -*-
NOT = dict(
    excerpt='Bölüm 1 ders notu: rehberin amacı, YZ ⊃ MÖ ⊃ YSA ⊃ DÖ iç içeliği, altı kısım, dersler arası dört ilişki türü, kavşak dersler ve haritayı okuma örnekleri.',
    lead=('Bir öğrenci "görüntülerden hastalık bulan bir sistem yapmak istiyorum" dediğinde hangi derse gitmelidir: Makine '
          'Öğrenmesi, Görüntü İşleme, Bilgisayarlı Görü, Tıbbi Görüntü İşleme? Dört dersin de adı doğru ama hiçbiri tek '
          'başına yetmez. Yapay zekâ ve veri alanı birbirinin üstüne kurulan, birbirinden yöntem ödünç alan otuz sekiz '
          'dersten oluşur ve bunları ayrı ayrı öğrenmeden önce hangisinin nerede durduğunu bilmek zaman kazandırır. Bu not '
          'rehberin açılış bölümüdür: haritanın nasıl çizildiğini, hangi işaretlerle okunacağını ve elimizdeki sayıların '
          'ne söylediğini gösterir.'),
    ciktilar=[
        ('Rehberin amacı', 'Rehberin dersleri öğretmediğini, haritasını çıkardığını ve her ders için hangi soruların '
                           'cevaplandığını söylemek.'),
        ('İç içe terimler', 'Yapay zekâ, makine öğrenmesi, yapay sinir ağları ve derin öğrenmeyi iç içe kümeler olarak '
                            'çizmek ve verilen bir sistemi doğru halkaya yerleştirmek.'),
        ('Altı kısım', 'Otuz sekiz dersin altı kısma nasıl dağıldığını bilmek ve bir problemi ilgili kısma atamak.'),
        ('İlişki türleri', 'Alt alan, temel alma, yöntem paylaşma ve uygulama ilişkilerini ayırt etmek; bir ilişkiyi iki '
                           'dersin gözünden de okumak.'),
        ('Dersin yeri', 'Kısımlar arası bağ ve kavşak ders sayılarını yorumlamak; rehberi amacına göre baştan sona, '
                        'ilgi alanından ya da karşılaştırarak okumak.'),
    ],
    bolumler=[
        dict(baslik='Rehber neyi haritalar?', govde=[
            'Rehberin kırk bölümünün ilki bu açılış, sonuncusu karşılaştırma ve yol haritaları bölümüdür; arada kalan '
            '2\'den 39\'a kadar otuz sekiz bölümün her biri bir üniversite dersini tanıtır. Amaç bu dersleri öğretmek '
            'değildir. Amaç haritalarını çıkarmaktır: her ders hangi soruyu sorar, hangi araçları başka derslerle paylaşır, '
            'nerede ayrılır?',
            'Bu yüzden her bölümde aynı kalıp tekrarlanır: dersin tek cümlelik sorusu, tanımı, kısa tarihçesi, çekirdek '
            'kavramları, ön koşulları, komşu dersleri, uygulama alanları ve araçları. Dersin bütün konuları, formüllerin '
            'türetilmesi, ödevler ve kod örnekleri ise bilinçli olarak yoktur; bunlar ilgili dersin kendi kitabının işidir. '
            'Her bölümün yanındaki ders notu da aynı sınırı korur: dersin ilk haftasında anlatılacak üç fikri küçük '
            'örneklerle gösterir, daha fazlasını değil.',
            ('tablo', ['Rehberde var', 'Rehberde yok'],
             [['Her dersin temel sorusu ve kavramları', 'Bir dersin bütün konuları'],
              ['Kısa tarihçe ve tipik iş akışı', 'Formüllerin türetilmesi'],
              ['Ön koşullar ve komşu dersler', 'Ödev ve kod alıştırmaları'],
              ['Örtüşme ve ayrışma tabloları', 'Dersin yerine geçen bir ders kitabı'],
              ['Uygulama alanları ve araçlar', '']]),
            ('tanim', 'Harita ve ders', 'Bir <em>ders</em> bir konuyu öğretir; bir <em>harita</em> dersleri birbirine göre '
             'konumlandırır. Haritadan hangi dersi seçeceğimizi, derste ise o dersin içeriğini öğreniriz.'),
            ('ornek', 'Dört ders, bir problem', '<p>"Röntgenden zatürre bulan bir sistem" dört dersin kesiştiği bir '
             'problemdir ve haritanın işe yaradığı yer burasıdır.</p>'
             '<ol class="nt-steps">'
             '<li><strong>Genelleme.</strong> Sistem etiketli röntgenlerden öğrenir: '
             '<a href="Bolum_03_Makine_Ogrenmesi.html">Makine Öğrenmesi</a>.</li>'
             '<li><strong>Görüntünün kendisi.</strong> Gürültü giderme, bölütleme gibi işlemler: '
             '<a href="Bolum_17_Goruntu_Isleme.html">Görüntü İşleme</a>.</li>'
             '<li><strong>Görüntüde ne olduğu.</strong> Zatürreli bölgeyi bulup adlandırmak: <a href="Bolum_18_Bilgisayarli_Goru.html">Bilgisayarlı Görü</a>.</li><li><strong>Alanın kuralları.</strong> Tıbbi görüntülerin biçimi, etiketleme ve tanıdaki sorumluluk: '
             '<a href="Bolum_20_Tibbi_Goruntu_Isleme.html">Tıbbi Görüntü İşleme</a>.</li>'
             '</ol><p>Rehberin ilişki tablosunda Tıbbi Görüntü İşleme, Görüntü İşleme ile Bilgisayarlı '
             'Görü\'nün uygulama alanıdır; yani önce ikisini tanımak gerekir.</p>'
             '<p>Harita, "hangi dersi alayım?" sorusunu "bu problemin hangi parçası hangi dersin işi?" sorusuna çevirir.</p>'),
        ]),
        dict(baslik='Terimler iç içe: YZ ⊃ MÖ ⊃ YSA ⊃ DÖ', govde=[
            'Gündelik dilde "yapay zekâ", "makine öğrenmesi" ve "derin öğrenme" çoğu zaman aynı şeymiş gibi kullanılır. '
            'Oysa bunlar iç içe geçmiş dört halkadır ve her halka bir öncekinin alt alanıdır. Başlıktaki ⊃ işareti "kapsar" diye okunur: YZ ⊃ MÖ, yapay zekâ makine öğrenmesini kapsar demektir.',
            ('tablo', ['Halka', 'Kapsadığı yöntemlerden örnekler', 'Rehberdeki ders'],
             [['Yapay Zekâ (YZ)', 'arama, planlama, mantık, uzman sistem', 'Bölüm 2'],
              ['Makine Öğrenmesi (MÖ)', 'karar ağacı, destek vektör makinesi, k-ortalama', 'Bölüm 3'],
              ['Yapay Sinir Ağları (YSA)', 'algılayıcı, çok katmanlı ağ', 'Bölüm 4'],
              ['Derin Öğrenme (DÖ)', 'evrişimli ağlar, dönüştürücü (transformer)', 'Bölüm 5']]),
            'Tablodaki yöntem adlarını şimdiden bilmek gerekmez; her biri kendi bölümünde anlatılır. Bu iç içelik rehberin ilişki tablosunda da görülür: Makine Öğrenmesi Yapay Zekâ\'nın, Yapay Sinir Ağları '
            'Makine Öğrenmesi\'nin, Derin Öğrenme de Yapay Sinir Ağları\'nın alt alanı olarak kayıtlıdır. Her derin öğrenme '
            'modeli bir sinir ağıdır, her sinir ağı bir öğrenme yöntemidir, her öğrenme yöntemi de yapay zekâya girer. '
            'Tersi doğru değildir: her yapay zekâ sistemi öğrenmez.',
            ('ornek', 'Dört sistemi halkalara yerleştirmek', '<p>Sistemin hangi halkaya kadar girdiğini bulmak için '
             'sırayla üç soru sorarız: (1) Kural ya da arama kullanıyor mu, yoksa örneklerden mi öğreniyor? (2) Öğreniyorsa '
             'model sinir ağı mı? (3) Sinir ağı çok katmanlı mı ve verinin işe yarar özelliklerini (temsilini) ham veriden kendisi mi öğreniyor?</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Sistem</th><th>Soru 1</th><th>Soru 2</th>'
             '<th>Soru 3</th><th>En içteki halka</th></tr></thead><tbody>'
             '<tr><td>Hamleleri arayarak en iyisini seçen satranç programı</td><td>arama</td><td>—</td><td>—</td>'
             '<td>yalnız YZ</td></tr>'
             '<tr><td>Etiketli iletilerle eğitilmiş karar ağacı süzgeci</td><td>öğrenir</td><td>hayır</td><td>—</td>'
             '<td>MÖ</td></tr>'
             '<tr><td>Tek gizli katmanlı küçük sinir ağı</td><td>öğrenir</td><td>evet</td><td>hayır</td><td>YSA</td></tr>'
             '<tr><td>Yüzlerce katmanlı, ham görüntüden öğrenen evrişimli ağ</td><td>öğrenir</td><td>evet</td><td>evet</td>'
             '<td>DÖ</td></tr></tbody></table></div>'
             '<p>Her sistem en içteki halkanın yanında dışındakilerin hepsine de girer: son satırdaki ağ aynı zamanda YSA, '
             'MÖ ve YZ örneğidir. "Hangi halkaya girer?" sorusunun tek cevabı yoktur; "en içteki halka hangisi?" '
             'sorusunun vardır.</p>'),
            ('hata', '<p>"Yapay zekâ" ile "derin öğrenme"yi eş anlamlı saymak. Derin öğrenme yapay zekânın bugün en çok '
             'görünen alt alanıdır, ama arama, mantık ve kural tabanlı sistemler de yapay zekâdır. Ayrıca bir başka halka '
             'adı da sık karıştırılır: veri madenciliği bu iç içelikte yer almaz; makine öğrenmesiyle yöntem paylaşan '
             'komşu bir derstir (aşağıya bakın).</p>'),
        ]),
        dict(baslik='Altı kısım, otuz sekiz ders', govde=[
            'Rehber otuz sekiz dersi altı kısma ayırır. Kısımlar konuya göre kurulmuştur: bir ders, en çok hangi '
            'derslerle aynı soruyu paylaşıyorsa onların yanına konur.',
            ('tablo', ['Kısım', 'Ders sayısı', 'Dersler (bölüm numaraları)'],
             [['I. Çekirdek', '4', 'Yapay Zekâ (2), Makine Öğrenmesi (3), Yapay Sinir Ağları (4), Derin Öğrenme (5)'],
              ['II. Yapay Zekânın Dalları', '10', 'Doğal dil işleme (6), pekiştirmeli öğrenme (7), örüntü tanıma (8), bulanık '
               'mantık (9), evrimsel optimizasyon (10), uzman sistemler (11), olasılıksal grafik modeller (12), üretken '
               'modeller (13), çok etmenli sistemler (14), açıklanabilir YZ ve etik (15)'],
              ['III. Sinyal, Görüntü ve Ses', '9', 'Sayısal sinyal işleme (16), görüntü işleme (17), bilgisayarlı görü (18), '
               'konuşma ve ses işleme (19), tıbbi görüntü işleme (20), uzaktan algılama (21), bilgisayar grafiği (22), '
               'robotik (23), biyometri (24)'],
              ['IV. Veri', '6', 'Veri madenciliği (25), veri bilimi (26), büyük veri (27), bilgi erişimi ve öneri (28), '
               'zaman serisi (29), sosyal ağ analizi (30)'],
              ['V. Matematik Temeli', '4', 'Doğrusal cebir (31), olasılık ve istatistik (32), optimizasyon (33), bilgi '
               'kuramı (34)'],
              ['VI. Sistem ve Uygulama', '5', 'MLOps, yani makine öğrenmesi modellerini kullanıma alıp işletme (35), gömülü YZ (36), GPU (grafik işlemci) ve paralel hesaplama (37), siber güvenlikte '
               'YZ (38), biyoenformatik (39)'],
              ['<strong>Toplam</strong>', '<strong>38</strong>', '']]),
            'Dağılımın toplamı 4 + 10 + 9 + 6 + 4 + 5 = 38\'dir. En kalabalık kısım Yapay Zekânın Dalları\'dır, çünkü '
            'yapay zekâ çok farklı soru soran birçok alt alana ayrılır. En küçükleri, sayıca eşit olan Çekirdek ve '
            'Matematik Temeli\'dir; ama ders başına en çok ilişkisi olan kısımlar da bunlardır (aşağıya bakın).',
            ('ornek', 'Bir problemi bir kısma atamak', '<p>Altı kısım bir yerleştirme kılavuzu olarak da kullanılır. '
             'Şu üç problemi düşünelim.</p>'
             '<ul><li><strong>"Bir filmin izleyiciye önerilmesi."</strong> Girdi kullanıcıların geçmiş davranışlarıdır, '
             'çıktı bir sıralamadır: IV. Veri kısmı, Bilgi Erişimi ve Öneri Sistemleri. Rehber bu dersi Doğrusal Cebir\'e '
             '(matris ayrıştırma) ve Veri Madenciliği ile Sosyal Ağ Analizi\'ne bağlar.</li>'
             '<li><strong>"Ses kaydından konuşmacıyı ve sözcükleri çıkarmak."</strong> Girdi bir sinyaldir: III. kısım, '
             'Konuşma ve Ses İşleme. Sayısal Sinyal İşleme önkoşuldur.</li>'
             '<li><strong>"Eğitilmiş modeli bir saatin içindeki çipe sığdırmak."</strong> Sorun modelin kendisi değil '
             'onu çalıştırmaktır: VI. kısım, Gömülü Yapay Zekâ. Rehberde bu ders Derin Öğrenme\'nin uygulama alanıdır '
             '(sayıları daha az bitle saklamak, önemsiz ağırlıkları atmak, küçük modeller kurmak).</li></ul>'
             '<p>Ayırt edici soru "girdi ne?" ve "ders neyi ele alıyor: yöntemi mi, veriyi mi, sistemi mi?" sorusudur. '
             'Bir problem sık sık birden çok kısmı ilgilendirir; harita bunu saklamaz, ilişki tablosunda gösterir.</p>'),
        ]),
        dict(baslik='Dersler arasındaki dört ilişki türü', govde=[
            'İki dersin komşu olması yetmez; nasıl komşu olduklarını da bilmek gerekir. Rehber her ilişkiyi dört türden '
            'birine koyar.',
            ('tablo', ['Tür', 'Anlamı', 'Rehberdeki örnek', 'İlişki sayısı'],
             [['<strong>alt alan</strong>', 'Bütün kavramları devralır, kendine özgü yenilerini ekler',
               'Derin Öğrenme → Yapay Sinir Ağları', '10'],
              ['<strong>temel alma</strong>', 'Öteki ders önce bilinmelidir; bu ders onun üstüne kurulur',
               'Bilgisayarlı Görü → Görüntü İşleme', '21'],
              ['<strong>yöntem paylaşma</strong>', 'Aynı araçları kullanırlar ama farklı sorular sorarlar',
               'Veri Madenciliği ↔ Makine Öğrenmesi', '54'],
              ['<strong>uygulama alanı</strong>', 'Öteki dersin yöntemlerini belirli bir alana, kendi kurallarıyla uygular',
               'Tıbbi Görüntü İşleme → Bilgisayarlı Görü', '11'],
              ['<strong>Toplam</strong>', '', '', '<strong>96</strong>']]),
            'Toplam 10 + 21 + 54 + 11 = 96 ilişkidir. Yarıdan fazlası (54, yani yaklaşık %56) yöntem paylaşmadır: alanın '
            'çoğu ders aynı araçları (en çok makine öğrenmesini, veri madenciliğini ve doğal dil işlemeyi) ödünç alır ve ayrışma '
            'asıl olarak soruda, amaçta ve veride olur. Temel alma ilişkilerinin 21\'inden 14\'ü iki derse gider: '
            'Olasılık ve İstatistik\'e yedi, Doğrusal Cebir\'e yedi ders dayanır.',
            'Alt alan ilişkileri on tanedir ve hepsi dört yöne toplanır: altısı Yapay Zekâ\'ya (Makine Öğrenmesi, '
            'Doğal Dil İşleme, Bulanık Mantık, Evrimsel Optimizasyon, Uzman Sistemler, Çok Etmenli Sistemler), ikisi '
            'Makine Öğrenmesi\'ne (Yapay Sinir Ağları, Pekiştirmeli Öğrenme), biri Yapay Sinir Ağları\'na (Derin '
            'Öğrenme), biri Derin Öğrenme\'ye (Üretken Modeller) bağlanır. Uygulama alanı ilişkileri on bir tanedir ve '
            'bu ilişkilerin kaynağı yalnız yedi dersten gelir: Tıbbi Görüntü İşleme, Uzaktan Algılama, Biyometri, MLOps, '
            'Gömülü YZ, Siber Güvenlikte YZ ve Biyoenformatik.',
            ('ornek', 'Bir ilişkiyi iki taraftan okumak', '<p>Rehber her ilişkiyi tek yerde tutar ve iki dersin sunumuna '
             'tersinden yansıtır; böylece A\'nın sunumu B için ne diyorsa B\'nin sunumu da A için aynı ilişkiyi söyler. '
             'İki ilişkiyi iki yönden okuyalım.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Kayıt</th><th>Birinci dersin sunumunda</th>'
             '<th>İkinci dersin sunumunda</th></tr></thead><tbody>'
             '<tr><td>Derin Öğrenme — alt — Yapay Sinir Ağları</td><td>Bu ders, Yapay Sinir Ağları dersinin alt '
             'alanıdır</td><td>Derin Öğrenme, bu dersin alt alanıdır</td></tr>'
             '<tr><td>Tıbbi Görüntü İşleme — uygulama — Görüntü İşleme</td><td>Bu ders Görüntü İşleme yöntemlerini uygular</td><td>Tıbbi Görüntü İşleme bu dersin yöntemlerini uygular</td></tr>'
             '</tbody></table></div>'
             '<p>Cümle her seferinde okuyanın bulunduğu derse göre kurulur, ama anlattığı şey aynıdır. İlişkinin '
             'yönü önemlidir: "alt alan", "temel alma" ve "uygulama" asimetriktir (Yapay Sinir Ağları\'nın Derin Öğrenme\'nin alt '
             'alanı olduğunu söyleyemeyiz), "yöntem paylaşma" ise iki yönde de aynı okunur.</p>'),
            ('hata', '<p>"Yöntem paylaşıyorlar" cümlesini "aynı dersler" diye okumak. Veri Madenciliği ve Makine '
             'Öğrenmesi için rehberin notu şudur: aynı algoritmalar, amaç tahmin değil keşif. Aynı araç farklı soruya '
             'yöneldiğinde ayrı bir ders doğar.</p>'),
        ]),
        dict(baslik='Karşılaştırma ölçütleri', govde=[
            'Birbirine benzeyen iki dersi ayırmak için rehber her derse aynı altı soruyu sorar ve cevaplarını '
            'her bölümün "Bir bakışta" tablosunda gösterir. Önce dersin tek cümlelik temel sorusu gelir; sonra şu altı '
            'ölçüt.',
            ('tablo', ['Ölçüt', 'Sorduğu şey'],
             [['Yaklaşım', 'Problemi hangi düşünce biçimiyle ele alır: arama, istatistik, mantık, dönüşüm…'],
              ['Girdi', 'Ders hangi tür veriyle ya da tanımla işe başlar?'],
              ['Çıktı', 'Sonunda ne üretilir: karar, model, görüntü, rapor…'],
              ['Başarı ölçütü', 'Bir çözümün iyi olduğu neye bakılarak söylenir?'],
              ['Matematik yükü', 'Ne kadar ve hangi matematiğe dayanır?'],
              ['Veri ihtiyacı', 'Ne kadar veri gerekir; veri olmadan çalışabilir mi?']]),
            ('ornek', 'İki komşuyu altı ölçütle ayırmak', '<p>Makine Öğrenmesi ile '
             '<a href="Bolum_25_Veri_Madenciligi.html">Veri Madenciliği</a> yöntem paylaşan iki derstir. Rehberdeki '
             'profilleri yan yana koyalım.</p>'
             '<div class="nt-tablewrap"><table class="nt-table"><thead><tr><th>Ölçüt</th><th>Makine Öğrenmesi</th>'
             '<th>Veri Madenciliği</th></tr></thead><tbody>'
             '<tr><td>Yaklaşım</td><td>istatistiksel öğrenme</td><td>keşfe dayalı çözümleme</td></tr>'
             '<tr><td>Girdi</td><td>etiketli ya da etiketsiz örnekler</td><td>büyük tablo ya da işlem verisi</td></tr>'
             '<tr><td>Çıktı</td><td>tahmin yapan model</td><td>kural, küme, aykırı değer</td></tr>'
             '<tr><td>Başarı ölçütü</td><td>görülmemiş veride hata</td><td>ilginçlik, destek, güven</td></tr>'
             '<tr><td>Matematik yükü</td><td>yüksek: doğrusal cebir, olasılık, optimizasyon</td><td>orta</td></tr>'
             '<tr><td>Veri ihtiyacı</td><td>orta ve çok</td><td>çok</td></tr></tbody></table></div>'
             '<p>Destek ve güven, bulunan bir kuralın veride ne sıklıkta geçtiğini ve ne sıklıkta doğru çıktığını ölçer (Bölüm 25). Altı satırın hepsinde cevap farklıdır; ayrımı en çok yaklaşım, çıktı ve başarı ölçütü taşır. İki ders '
             'aynı algoritmaları kullanabilir, ama biri yeni örnekte tahmin, öteki veride örüntü keşfi için kullanır. '
             'Aynı kümeleme '
             'algoritması müşterileri gruplayan bir veri madenciliği çalışmasında da, etiketsiz öğrenme '
             'bölümünde de çıkabilir; ayırıcı olan "başarı nasıl ölçülür?" sorusudur.</p>'),
            'Bu altı ölçüt, rehberin son bölümündeki karşılaştırma tablolarının da temelidir. İki dersi karıştırdığımızda '
            'yapılacak en kısa iş, onların "Bir bakışta" tablolarını yan yana koyup hangi ölçütte ayrıldıklarına bakmaktır.',
        ]),
        dict(baslik='Bağlar, kavşaklar ve rehberi okumak', govde=[
            'Haritanın sayılarla özeti, hangi derslerin çok yere dokunduğunu gösterir. Aşağıdaki tablo iki kısım arasında '
            'kaç ilişki bulunduğunu sayar; köşegen bir kısmın kendi içindeki ilişkileridir.',
            ('tablo', ['', 'I', 'II', 'III', 'IV', 'V', 'VI'],
             [['<strong>I. Çekirdek</strong>', '3', '13', '2', '3', '8', '5'],
              ['<strong>II. Dallar</strong>', '13', '7', '9', '3', '5', '2'],
              ['<strong>III. Sinyal, Görüntü, Ses</strong>', '2', '9', '10', '2', '3', '3'],
              ['<strong>IV. Veri</strong>', '3', '3', '2', '5', '5', '4'],
              ['<strong>V. Matematik</strong>', '8', '5', '3', '5', '2', '0'],
              ['<strong>VI. Sistem ve Uygulama</strong>', '5', '2', '3', '4', '0', '2']]),
            'Köşegendeki sayıların toplamı 3 + 7 + 10 + 5 + 2 + 2 = 29\'dur; yani 96 ilişkinin 29\'u bir kısmın kendi '
            'içindedir, 67\'si (yaklaşık %70) iki kısım arasında köprü kurar. En yoğun köprü Çekirdek ile Yapay Zekânın '
            'Dalları arasındadır (13); onu Dallar ile Sinyal, Görüntü ve Ses (9) ve Çekirdek ile Matematik Temeli (8) '
            'izler. Tabloda bir de sıfır vardır: Matematik Temeli ile Sistem ve Uygulama dersleri arasında doğrudan '
            'ilişki kaydı yoktur; bağ her zaman başka bir ders üzerinden kurulur.',
            ('h3', 'Kavşak dersler'),
            'Bir dersin ilişki sayısı, haritadaki derecesidir. Otuz sekiz dersin ortalaması 2 · 96 / 38 ≈ 5,05\'tir '
            '(her ilişki iki dersin sayısına girer). Ortalamanın çok üstünde kalanlar kavşaklardır.',
            ('tablo', ['Ders', 'İlişki sayısı', 'Türlere göre'],
             [['Makine Öğrenmesi', '15', '3 alt alan, 3 temel alma, 6 yöntem paylaşma, 3 uygulama'],
              ['Derin Öğrenme', '9', '2 alt alan, 1 temel alma, 5 yöntem paylaşma, 1 uygulama'],
              ['Yapay Zekâ', '8', '6 alt alan, 1 temel alma, 1 yöntem paylaşma'],
              ['Bilgisayarlı Görü', '8', '1 temel alma, 4 yöntem paylaşma, 3 uygulama'],
              ['Veri Madenciliği', '8', '1 temel alma, 6 yöntem paylaşma, 1 uygulama'],
              ['Olasılık ve İstatistik', '8', '7 ders onu temel alır, 1 yöntem paylaşma'],
              ['Doğal Dil İşleme', '7', '1 alt alan, 6 yöntem paylaşma'],
              ['Doğrusal Cebir', '7', '7 ders onu temel alır']]),
            'Makine Öğrenmesi 15 ilişkiyle açık ara öndedir: 3 + 3 + 6 + 3 = 15. İlk sekiz dersin ikisi (Olasılık ve '
            'İstatistik, Doğrusal Cebir) matematik temelidir; bu iki ders aynı zamanda en çok ders tarafından temel '
            'alınanlardır (ikisi de yedişer ders). Kavşak bir dersi eksik bırakmak, ona dayanan çok sayıda komşu dersi '
            'zorlaştırır.',
            ('ornek', 'Makine Öğrenmesinin on beş komşusu', '<p>On beş ilişkiyi türüne göre dizelim ve her türdeki '
             'komşuları sayalım. Dersin kendi gözünden okuyoruz.</p>'
             '<ul><li><strong>Alt alan (3).</strong> Yapay Zekâ\'nın alt alanıdır; Yapay Sinir Ağları ve Pekiştirmeli '
             'Öğrenme de onun alt alanıdır.</li>'
             '<li><strong>Temel alma (3).</strong> Doğrusal Cebir (öznitelik vektörleri), Olasılık ve İstatistik '
             '(genelleme hatası) ve Optimizasyon (kayıp en küçükleme) önce gelir.</li>'
             '<li><strong>Yöntem paylaşma (6).</strong> Örüntü Tanıma, Olasılıksal Grafik Modeller, Açıklanabilir YZ, '
             'Veri Madenciliği, Veri Bilimi ve Bilgi Kuramı.</li>'
             '<li><strong>Uygulama (3).</strong> MLOps, Siber Güvenlikte YZ ve Biyoenformatik makine öğrenmesinin '
             'yöntemlerini uygular.</li></ul>'
             '<p>Makine öğrenmesi bu sebeple haritada hem bir bölge hem bir kavşaktır: üstüne dersler kurulur (Yapay Sinir Ağları, Pekiştirmeli Öğrenme), '
             'altında temeller yatar, yanında yöntem paylaşan komşular durur, ötesinde uygulamalar vardır.</p>'),
            ('h3', 'Rehberi nasıl okumalı?'),
            'Rehber dört biçimde okunabilir. <strong>Baştan sona</strong> okuyanlar için çekirdek dersler (Bölüm 2–5) '
            'bütün haritanın ortak dilidir; önce onlar okunur. <strong>İlgi alanından</strong> başlayanlar (görüntü, dil, '
            'veri, robotik) ilgilerini çeken kısımdan girer ve ön koşul tablolarını geriye doğru izler. '
            '<strong>Karşılaştırarak</strong> okuyanlar karıştırdıkları iki dersin "Ayrıştığı Noktalar" slaytlarını yan '
            'yana açar. <strong>Seçmeli ders seçerken</strong> son bölümdeki '
            '<a href="Bolum_40_Karsilastirma_ve_Yol_Haritalari.html">yol haritalarına</a> bakılır; orada birlikte '
            'alındığında anlamlı olan ders grupları önerilir. Bölümlerdeki ilişki rozetleri ve etkileşimli harita (bir '
            'derse tıklayınca komşuları renklenir) bu dört okumayı birleştirir.',
        ]),
    ],
    ozet=[
        'Rehber otuz sekiz dersi öğretmez, haritasını çıkarır: her ders hangi soruyu sorar, neyi paylaşır, nerede ayrılır?',
        'Terimler iç içedir: YZ ⊃ MÖ ⊃ YSA ⊃ DÖ. Her derin öğrenme modeli sinir ağıdır, ama her yapay zekâ sistemi '
        'öğrenmez (arama yapan satranç programı yalnız YZ\'dir).',
        'Dersler altı kısımdadır: Çekirdek 4, Dallar 10, Sinyal-Görüntü-Ses 9, Veri 6, Matematik 4, Sistem ve Uygulama 5 '
        '(toplam 38).',
        'Dört ilişki türü vardır (alt alan 10, temel alma 21, yöntem paylaşma 54, uygulama 11; toplam 96) ve her ilişki iki '
        'dersin sunumunda da aynı biçimde yer alır.',
        'Makine öğrenmesi (15 ilişki) ve matematik temeli (olasılık-istatistik, doğrusal cebir) haritanın kavşaklarıdır; '
        '96 ilişkinin yaklaşık %70\'i (67) iki kısım arasında köprü kurar.',
    ],
    sorular=[
        ('Şu üç sistem YZ ⊃ MÖ ⊃ YSA ⊃ DÖ halkalarının hangisine kadar girer? (a) Harita üzerinde en kısa yolu A* arama algoritmasıyla bulan navigasyon. (b) Etiketli verilerle eğitilmiş ve kararını çok sayıda "eğer–ise" kuralı olarak '
         'gösteren karar ağacı. (c) Yüz tanıma için onlarca katmanlı evrişimli ağ.',
         '(a) Yalnız YZ: arama kullanır, öğrenmez. (b) MÖ: öğrenir ama sinir ağı değildir. (c) DÖ: çok katmanlı bir sinir '
         'ağıdır; dolayısıyla aynı zamanda YSA, MÖ ve YZ örneğidir.'),
        ('Altı kısımdaki ders sayıları 4, 10, 9, 6, 4 ve 5\'tir. Toplam kaç derstir? Rehberin toplam bölüm sayısı kaçtır?',
         '4 + 10 + 9 + 6 + 4 + 5 = 38 ders. Bölüm sayısı 40\'tır: 38 ders bölümü (2–39) ve bir açılış (1) ile bir '
         'kapanış (40) bölümü.'),
        ('İlişki sayıları alt alan 10, temel alma 21, yöntem paylaşma 54, uygulama 11\'dir. Toplam kaç ilişki vardır? '
         'Yöntem paylaşma toplamın yüzde kaçıdır? Dersler arasındaki ortalama komşu sayısı kaçtır?',
         'Toplam 10 + 21 + 54 + 11 = 96. Yöntem paylaşma 54/96 = 0,5625, yani yaklaşık %56. Her ilişki iki dersin '
         'sayısına girdiğinden ortalama komşu sayısı 2 · 96 / 38 = 192/38 ≈ 5,05.'),
        ('Bir kayıt şöyle: "Biyoenformatik — uygulama — Veri Madenciliği". Bu ilişkiyi Veri Madenciliği dersinin '
         'gözünden bir cümleyle yazın. Hangi türler yönlüdür (iki taraftan farklı okunur)?',
         'Veri Madenciliği sunumunda: "Biyoenformatik bu dersin yöntemlerini uygular." Biyoenformatik sunumunda: '
         '"Bu ders Veri Madenciliği yöntemlerini uygular." Alt alan, temel alma ve uygulama yönlüdür; '
         'yöntem paylaşma iki taraftan aynı okunur.'),
        ('Kısımlar arası tablonun I. satırı 3, 13, 2, 3, 8, 5\'tir. Çekirdek kısmın başka kısımlarla kurduğu ilişki '
         'sayısı kaçtır? Bu, kısımlar arası 67 ilişkinin yüzde kaçıdır?',
         'Köşegen (3) kısmın kendi içindedir, gerisi köprüdür: 13 + 2 + 3 + 8 + 5 = 31. 31/67 ≈ 0,46, yani köprülerin '
         'yaklaşık %46\'sı Çekirdek\'e dokunur.'),
        ('Makine Öğrenmesi ile Veri Madenciliği aynı kümeleme algoritmasını kullanıyor. Hangi ölçütler bu iki dersi '
         'yine de birbirinden ayırır?',
         'Yaklaşım (istatistiksel öğrenme / keşfe dayalı çözümleme), çıktı (tahmin yapan model / kural, küme, aykırı '
         'değer) ve başarı ölçütü (görülmemiş veride hata / ilginçlik, destek, güven). Yani algoritma ortak olsa da amaç '
         've başarı tanımı farklıdır; rehberin notu: aynı algoritmalar, amaç tahmin değil keşif.'),
    ],
    ileri=[
        'S. Russell ve P. Norvig, <em>Artificial Intelligence: A Modern Approach</em>: yapay zekâ alanını arama, '
        'bilgi, belirsizlik ve öğrenme gibi başlıklarla bütün olarak tanıtan, haritanın "Yapay Zekâ" halkası için standart '
        'ders kitabı.',
        'I. Goodfellow, Y. Bengio ve A. Courville, <em>Deep Learning</em> (2016): derin öğrenmeyi, matematik temelleri '
        '(doğrusal cebir, olasılık, sayısal hesap) dahil, tek kitapta toplar; iç içe halkaların en içindeki dersin '
        'temelini verir.',
    ],
)
