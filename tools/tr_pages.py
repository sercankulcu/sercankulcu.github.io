# -*- coding: utf-8 -*-
"""Turkish-address copies of the English apps and games: slug, search title and description.

Used by tools/make_tr_pages.py (the copies) and tools/make_related.py (the strip). The visible
Turkish name comes from make_related.TR_TITLES (each page's own Turkish h1).
"""

TOOLS_HUB = '/apps/tr/'
GAMES_HUB = '/game/tr/'

# English URL: (Turkish slug, seo_title, excerpt)
APPS = {
    '/apps/pdf-signer/': ('pdf-imzala', 'PDF Doldur ve İmzala · Form, İmza, Vurgu ve Not, Ücretsiz',
        "PDF'yi imzanızın fotoğrafı ya da çizimiyle imzalayın, formunu doldurun, metni vurgulayın, not ekleyin. Dosyanız hiçbir yere yüklenmez."),
    '/apps/pdf-merger/': ('pdf-birlestir', 'PDF Birleştir · Ücretsiz Online PDF Birleştirme',
        "PDF dosyalarını tek PDF'de birleştirin: her dosyanın ilk sayfasını görün, sürükleyerek sıralayın ve indirin. Dosyalar hiçbir yere yüklenmez."),
    '/apps/pdf-splitter/': ('pdf-bol', 'PDF Bölme · Sayfa Ayırma ve Aralık Çıkarma, Ücretsiz',
        "PDF sayfalarını görerek seçin, dosyayı istediğiniz yerden parçalara kesin ya da her sayfayı ayrı PDF yapın. Dosya yüklenmez, tarayıcıda çalışır."),
    '/apps/pdf-compressor/': ('pdf-sikistir', 'PDF Sıkıştırma · PDF Boyutu Küçültme, Ücretsiz',
        "PDF'yi metnini koruyarak küçültün: yeni boyutu hemen görün, sayfaların önceki ve sonraki hâlini karşılaştırıp indirin. Dosya hiçbir yere yüklenmez."),
    '/apps/pdf-page-organizer/': ('pdf-sayfa-duzenle', 'PDF Sayfa Düzenleme · Sırala, Sil, Döndür',
        "PDF sayfalarını sürükleyerek yeniden sıralayın, döndürün, çoğaltın ya da silin; boş sayfa ya da ikinci bir PDF ekleyin. Dosya hiçbir yere yüklenmez."),
    '/apps/pdf-to-a4/': ('pdf-a4', 'PDF\'yi A4\'e Sığdır · Sayfa Boyutu Ayarlama, Ücretsiz',
        "PDF sayfalarını kırpmadan A4 kâğıda sığdırın; yönü ve kenar boşluğunu seçerken her kâğıdın nasıl çıkacağını görün. Dosya hiçbir yere yüklenmez."),
    '/apps/pdf-to-image/': ('pdf-gorsele-cevir', 'PDF\'den JPG ve PNG\'ye Çevir · Ücretsiz Online',
        "PDF sayfalarını PNG ya da JPG görsele çevirin: sayfaları görerek seçin, tek tek ya da ZIP olarak kaydedin. Dosya hiçbir yere yüklenmez."),
    '/apps/image-to-a4-pdf/': ('gorselden-a4-pdf', 'Uzun Görseli A4 PDF\'ye Çevir · Ekran Görüntüsünden PDF',
        "Uzun ekran görüntüsünü A4 PDF yapın: kesimler yazı satırlarının arasına gelir, bütün sayfaları görür, kesim yerini kendiniz de taşırsınız. Yükleme yok."),
    '/apps/images-to-pdf/': ('gorsellerden-pdf', 'JPG\'den PDF\'ye · Görselleri Tek PDF Yapma, Ücretsiz',
        "Fotoğrafları ve görselleri tek PDF yapın: bütün sayfaları görün, sürükleyerek sıralayın, döndürün, sayfa boyutunu ve kenar boşluğunu seçin. Yükleme yok."),
    '/apps/pdf-diff/': ('pdf-karsilastir', 'PDF Karşılaştırma · İki PDF Arasındaki Farkları Bul',
        "İki PDF'yi karşılaştırın, değişiklikten değişikliğe geçin: eklenen ve silinen kelimeler listelenir, iki sayfada da işaretlenir. Dosyalar yüklenmez."),
    '/apps/pdf-review-integrity-scanner/': ('pdf-hakem-butunlugu', 'Makalede Gizli Talimat Tarayıcı · Hakemi Etkileme Girişimini Bul',
        "Makale PDF'sinde hakemden gizlenmiş talimatları arayın: beyaz, çok küçük ya da sayfa dışı metin. Her parçayı okuyun, sayfadaki yerini görün."),
    '/apps/document-scanner/': ('belge-tarayici', 'Belge Tarayıcı · Fotoğraftan PDF, Ücretsiz Online',
        "Telefonla çekilen sayfaları temiz taramaya çevirin: kâğıt kesilir, düzeltilir, gölgeler silinir. Tek A4 PDF ya da JPG kaydedin; yükleme yok."),
    '/apps/signature-maker/': ('imza-olustur', 'İmza Oluşturucu · Şeffaf PNG İmza Yapma',
        "İmzanızı fare, kalem ya da parmakla çizin veya kâğıttaki imzanın fotoğrafından alın, siyah ya da mavi, saydam PNG olarak kaydedin; yükleme yok."),
    '/apps/image-background-remover/': ('arka-plan-sil', 'Arka Plan Silme · Fotoğraf Arka Planını Kaldır, Ücretsiz',
        "Fotoğrafın arka planını tarayıcınızda çalışan yapay zekâyla silin, kenarları fırçayla düzeltin, saydam ya da renkli zeminle kaydedin; yükleme yok."),
    '/apps/image-compressor-resizer/': ('gorsel-sikistir', 'Görsel Sıkıştırma ve Dönüştürme · JPG, PNG, WebP',
        "Görselleri sıkıştırın, boyutlandırın, WebP, JPEG ya da PNG yapın: kaliteyi ayarlarken özgün görselle sonucu yan yana karşılaştırın. Yükleme yok."),
    '/apps/image-redactor/': ('gorsel-karart', 'Görsel Karartma · Ekran Görüntüsünde Bilgi Gizleme',
        "Ekran görüntüsü ve fotoğraflarda ad, numara ve yüzleri kutularla kapatın, kutuları taşıyıp boyutlandırın, konum bilgisi olmadan kaydedin; yükleme yok."),
    '/apps/image-color-palette/': ('renk-paleti', 'Görselden Renk Paleti Çıkarma · HEX, RGB, HSL',
        "Görselin ana renklerini paylarıyla görün ya da resme tıklayıp istediğiniz rengi alın; HEX, RGB, HSL kodlarını, CSS değişkenlerini kopyalayın. Yükleme yok."),
    '/apps/qr-code-generator/': ('qr-kod-olustur', 'QR Kod Oluşturucu · Ücretsiz QR Kod Yapma',
        "Bağlantı, metin, Wi-Fi ya da e-posta için siz yazarken oluşan QR kod. PNG ya da SVG olarak indirin, resmi kopyalayın. Yazdıklarınız yüklenmez."),
    '/apps/password-generator/': ('sifre-olustur', 'Şifre Oluşturucu · Güçlü ve Rastgele Şifre Üret',
        "Uzunluğunu ve karakterlerini seçtiğiniz rastgele şifreler ya da kolay kelimelerden parola cümleleri, güçleriyle birlikte. Tarayıcınızda üretilir."),
    '/apps/unit-converter/': ('birim-donustur', 'Birim Dönüştürücü · Uzunluk, Ağırlık, Sıcaklık Çevirme',
        "Bir değer yazın, bütün birimlerdeki karşılığını görün: uzunluk, kütle, alan, hacim, hız, zaman, veri ve sıcaklık. İki yönde de çalışır."),
    '/apps/favicon-generator/': ('favicon-olustur', 'Favicon Oluşturucu · Görselden Favicon Yapma',
        "Logodan ya da fotoğraftan favicon yapın: sekmede ve telefonda nasıl göründüğüne bakın; favicon.ico, PNG boyutları ve manifest dosyasını indirin. Yükleme yok."),
    '/apps/minimal-timer/': ('geri-sayim', 'Geri Sayım Sayacı · Online Zamanlayıcı',
        "1–60 dakikalık hazır süreleri ya da yazdığınız süreyi sayan büyük bir geri sayım: tekrarlayan alarm, bitiş saati, tam ekran ve klavye kısayolları."),
    '/apps/pomodoro-timer/': ('pomodoro', 'Pomodoro Sayacı · Online Odaklanma Zamanlayıcısı',
        "Çalışma, kısa mola ve dört oturumdan sonra uzun mola: süreleri siz belirleyin, ses ya da bildirim alın; sayaç arka plandaki sekmede de doğru ilerler."),
    '/apps/word-document-diff/': ('word-karsilastir', 'Word Belgesi Karşılaştırma · Değişiklikleri PDF\'de Göster',
        "İki .docx dosyasını karşılaştırın; yeni sürümü eklenen ve silinen kelimeler işaretli olarak okuyun, sonra PDF olarak indirin. Dosyalar yüklenmez."),
    '/apps/pdf-metadata-viewer/': ('pdf-meta-veri', 'Belge Meta Verisi · PDF, Word, Excel ve PowerPoint',
        "PDF, Word, Excel ve PowerPoint dosyalarında saklı adları, tarihleri ve programları görün; yorum yazanlar da listelenir. Dosya hiçbir yere yüklenmez."),
    '/apps/image-metadata-viewer/': ('exif-goruntule', 'EXIF Görüntüleyici · Fotoğraf Meta Verisi',
        "Fotoğrafın ne zaman, nerede ve hangi kamerayla çekildiğini görün, bütün EXIF alanlarını okuyun, bu bilgiler olmadan kaydedin; yükleme yok."),
    '/apps/reaction-time-test/': ('tepki-suresi-testi', 'Tepki Süresi Testi · Refleks Ölçme',
        "Kutu kırmızıdan yeşile döner dönmez basın. Beş denemeden sonra ortalamanızı, en iyi ve en yavaş sürenizi milisaniye olarak görün."),
    '/apps/memory-test/': ('bellek-testi', 'Bellek Testi · Sayı, Sıra ve Görsel Hafıza',
        "Her seviyede biraz zorlaşan üç bellek oyunu: sayıyı hatırlayın, ışık sırasını tekrarlayın ya da işaretli kareleri bulun. Bakalım nereye kadar?"),
    '/apps/cognitive-reasoning-test/': ('bilissel-test', 'Bilişsel Akıl Yürütme Testi · 30 Soru',
        "Sayısal, mantıksal, sözel, örüntü ve nicel alanlarda 30 soruluk eğlence amaçlı akıl yürütme testi; sonuçları alanlara göre görün ve PDF indirin."),
    '/apps/personality-test/': ('kisilik-testi', 'Kişilik Testi · Beş Boyutlu Kelime Testi',
        "Size en çok uyan kelimeleri seçerek beş kişilik boyutunda kısa, eğlence amaçlı bir profil çıkarın. Sonuçlar cihazınızda kalır, kayıt yok."),
    '/apps/fortune-teller/': ('fal', 'Mistik Fal Küresi · Günlük Fal',
        "Kristal küreye dokunun, günde bir kez falınıza bakın: bir sembol ve anlamı, bir mesaj, günün öğüdü, şanslı sayınız ve renginiz. İsterseniz paylaşın."),
    '/apps/tarot-reader/': ('tarot', 'Tarot Falı · Üç Kartlık Geçmiş, Bugün, Gelecek',
        "Geçmiş, bugün ve gelecek için üç Büyük Arkana kartı açın, aşk, iş ya da genel konuda birlikte ne dediklerini okuyun, açılımınızı paylaşın."),
    '/apps/mantra/': ('mantra', 'Mantra · Tekrarla Odaklanma Egzersizi',
        "Günün mantrasını yazarak ya da söyleyerek tekrarlayın, taneler tekrarları saysın. Sanskritçe metni, anlamı, kaynağı ve sakin bir müzik de burada."),
}

GAMES = {
    '/game/melon-run/': ('karpuz-yolu', 'Karpuz Yolu · Ücretsiz Arazi Arabası Oyunu',
        "Kırmızı arazi arabasının kasasında beş karpuz: tepeleri, dereleri, kumulları ve karlı geçidi devrilmeden aşıp pazara varın. Ücretsiz, üyeliksiz."),
    '/game/rc-car-race/': ('kumandali-araba-yarisi', 'Kumandalı Araba Yarışı · Ücretsiz Oyuncak Araba Oyunu',
        "Kumandalı oyuncak arabalarla salonda, mutfakta ve bahçede yarışın: üç tur, üç rakip, piller, rampalar ve dökülen süt. Ücretsiz, üyeliksiz."),
    '/game/peg-solitaire/': ('solo-test', 'Solo Test · Online Oyna, Bilgisayara Çözdür',
        "Solo Test'i tarayıcıda ücretsiz oynayın: taşları atlatarak tek taş bırakın ya da kaç taş kalacağını söyleyin, bilgisayar tam o kadar bıraksın."),
    '/game/toy-towers/': ('oyuncak-kuleler', 'Oyuncak Kuleler · Gerçek Zamanlı Kart Savaşı',
        "Halının üstünde iki yollu, ücretsiz kart savaşı: enerji harcayıp kurmalı oyuncakları köprülerden geçirin, kuleleri yıkın ve on rakibi yenin."),
    '/game/junkyard-duel/': ('hurdalik-duellosu', 'Hurdalık Düellosu · Otomatik Dövüş Oyunu',
        "Tarayıcıda ücretsiz otomatik dövüş oyunu: hurda parçalar alın, aracınıza yan yana takın, aynı parçaları birleştirin ve üç canla on rakibi yenin."),
    '/game/hazelnut-clash/': ('findik-kapismasi', 'Fındık Kapışması · Üçe Üç Arena Oyunu',
        "Tarayıcıda ücretsiz üçe üç arena oyunu: sincap, kirpi, ayı ya da tilkiyi seçin, takımla 10 fındık toplayıp 15 saniye elinizde tutun."),
    '/game/car-race/': ('araba-yarisi', 'Araba Yarışı · Üç Şeritli Trafikten Kaçma Oyunu',
        "Şerit değiştirerek trafikten kaçın; kıl payı geçişlerle kombo yapıp puanınızı katlayın, hız arttıkça rekorunuzu kırın. Klavye ya da dokunmatik."),
    '/game/retro-car-race/': ('retro-araba-yarisi', 'Retro Araba Yarışı · 8 Bit Piksel Yarış Oyunu',
        "80'lerin atari salonu tarzında piksel yarış: üç canla trafikten kaçın, altın toplayın; kırdan çöle, geceden kara ve sahile etap etap ilerleyin."),
    '/game/basketball/': ('basketbol', 'Basketbol · Ücretsiz Online Basket Atma Oyunu',
        "Topa basın, çıkan oku potaya çevirin ve bırakın. Her basketten sonra top yer değiştirir; 30 saniyede en çok basketi atıp rekorunuzu kırın."),
    '/game/fast-reflex/': ('hizli-refleks', 'Hızlı Refleks · Ücretsiz Online Refleks Oyunu',
        "Doğru hayvanlara hızla dokunun, tuzaklardan kaçının; kolay ve zor modda 30 saniyede puan toplayın. Tepki sürenizi ve isabetinizi görün."),
    '/game/red-light-green-light/': ('kirmizi-isik-yesil-isik', 'Kırmızı Işık, Yeşil Işık · Online Oyna',
        "Kırmızı ışıkta durun, yeşil ışıkta ilerleyin; bilgisayar oyuncularıyla yarışarak bitiş çizgisine ilk siz ulaşın. Klavye ya da dokunmatik."),
    '/game/pong/': ('pong', 'Pong · Ücretsiz Online Oyna',
        "Bilgisayara karşı klasik Pong: kolay, orta ya da zor, 7 sayıya ulaşan kazanır. Fare, parmak ya da klavyeyle oynayın; rekorlarınız saklansın."),
    '/game/harvest-match/': ('hasat-zamani', 'Hasat Zamanı · Ücretsiz Üçlü Eşleştirme Oyunu',
        "Karadeniz bahçesinde üçlü eşleştirme oyunu: kırk bölüm, birleşen güç parçaları, günün tepsisi ve sonsuz hasat. Süre yok, can yok, ücretsiz."),
    '/game/minesweeper/': ('mayin-tarlasi', 'Mayın Tarlası · Ücretsiz Online Oyna',
        "Klasik Mayın Tarlası: kolay, orta ve zor seviye, bayrak modu ve ekrana sığdırma seçeneği. Mayınlara basmadan tüm kareleri açın, en iyi süreniz kalır."),
    '/game/sudoku/': ('sudoku', 'Sudoku · Ücretsiz Online Sudoku Oyna',
        "Tek çözümlü, tahmin gerektirmeyen klasik Sudoku: dört seviye, notlar, nedenini açıklayan ipuçları, geri alma ve isteğe bağlı hata gösterme."),
    '/game/connections/': ('baglantilar', 'Bağlantılar · Kelime Gruplama Oyunu',
        "16 kelimeyi ortak noktası olan dört gruba ayırın; dört hata hakkınız var. Her gün yeni bulmaca, serbest mod ve paylaşılabilir sonuç ızgarası."),
    '/game/memory/': ('hafiza-oyunu', 'Hafıza Oyunu · Kart Eşleştirme, Ücretsiz',
        "12, 16 ya da 24 kartta resim eşlerini bulun: üç resim takımı, hamleye göre bir ile üç arasında yıldız, her boy için ayrı süre ve hamle rekoru."),
    '/game/bulls-and-cows/': ('boga-ve-inek', 'Boğa ve İnek · Sayı Tahmin Oyunu',
        "Ahır kapısındaki dört rakamlı şifreyi çözün: her boğa yeri de doğru bir rakam, her inek yeri yanlış bir rakamdır. Not alıp rakamları eleyin."),
    '/game/flag-quiz/': ('bayrak-quiz', 'Bayrak Quiz · Ülke Bayraklarını Bil',
        "197 ülkenin bayrağını on soruluk turlarda, üç seviyede tanıyın. Birbirine çok benzeyen bayraklar yan yana gelmez; cevaptan sonra her şıkkın bayrağı görünür."),
    '/game/math-master/': ('matematik-ustasi', 'Matematik Ustası · Hızlı İşlem Oyunu',
        "Kara tahtada iki dakikalık işlem yarışı: sorular gittikçe zorlaşır, seriler ek puan getirir. Oyunun sonunda her işlem türündeki başarınızı görürsünüz."),
    '/game/capital-city-quiz/': ('baskent-quiz', 'Başkent Quiz · Ülke ve Başkent Bilgi Yarışması',
        "174 ülkenin başkentini bilin: ülkeden başkente ya da başkentten ülkeye 10 sorudan tamamına, üç seviye, her doğru cevaba bir pasaport damgası ve rekorlar."),
    '/game/movie-quiz/': ('film-quiz', 'Film Quiz · Sinema Bilgi Yarışması',
        "En beğenilen 200 film üzerine çoktan seçmeli quiz: yılını, yönetmenini, oyuncusunu, türünü ya da adını bilin, 10 sorudan tamamına, üç seviyede salonu doldurun."),
    '/game/coin-flip/': ('yazi-tura', 'Yazı Tura At · Online Yazı Tura',
        "Yazı mı tura mı tahmin edin, parayı atın ve serinizi izleyin. Her atışın bağımsız olduğunu ve olasılığın hep %50 kaldığını kendiniz görün."),
    '/game/connect-four/': ('dort-tas', 'Dört Taş · Connect Four Oyna',
        "Bilgisayara karşı üç seviyede ya da aynı cihazda bir arkadaşınızla dört taşı dizin. Hamle geri alınabilir, renk seçilir, maç skoru saklanır."),
    '/game/tic-tac-toe/': ('xox', 'XOX · Tic Tac Toe Oyna',
        "Kareli defterde XOX: bilgisayara karşı kolay, orta ya da zor seviyede, isterseniz yanınızdaki arkadaşınızla oynayın. Üç tur kazanan maçı alır."),
}


def tr_url(en_url):
    if en_url in APPS:
        return TOOLS_HUB + APPS[en_url][0] + '/'
    if en_url in GAMES:
        return GAMES_HUB + GAMES[en_url][0] + '/'
    return None


def all_pages():
    return [(u, TOOLS_HUB) for u in APPS] + [(u, GAMES_HUB) for u in GAMES]
