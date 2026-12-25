# -*- coding: utf-8 -*-
"""Turkish-address copies of the English apps and games: slug, search title and description.

Used by tools/make_tr_pages.py (the copies) and tools/make_related.py (the strip). The visible
Turkish name comes from make_related.TR_TITLES (each page's own Turkish h1).
"""

TOOLS_HUB = '/apps/tr/'
GAMES_HUB = '/game/tr/'

# English URL: (Turkish slug, seo_title, excerpt)
APPS = {
    '/apps/pdf-signer/': ('pdf-imzala', 'PDF Doldur ve İmzala · Yazı, Tarih ve İmza Ekle, Ücretsiz',
        "PDF sayfalarına yazı, tarih, onay işareti ve imzanızı ekleyin; öğeleri sürükleyip boyutlandırın. Dosya hiçbir yere yüklenmez, tarayıcıda işlenir."),
    '/apps/pdf-merger/': ('pdf-birlestir', 'PDF Birleştir · Ücretsiz Online PDF Birleştirme',
        "Birden çok PDF dosyasını sürükleyin, sırasını oklarla ayarlayın ve tek PDF'de birleştirin. Şifreli dosyalar uyarılır; dosyalar hiçbir yere yüklenmez."),
    '/apps/pdf-splitter/': ('pdf-bol', 'PDF Bölme · Sayfa Ayırma ve Aralık Çıkarma, Ücretsiz',
        "PDF sayfalarını görerek seçin, dosyayı istediğiniz yerden parçalara kesin ya da her sayfayı ayrı PDF yapın. Dosya yüklenmez, tarayıcıda çalışır."),
    '/apps/pdf-compressor/': ('pdf-sikistir', 'PDF Sıkıştırma · PDF Boyutu Küçültme, Ücretsiz',
        "Görsel ağırlıklı PDF'leri kalite ve çözünürlük ayarıyla küçültün, önce ve sonra boyutunu görün. Sıkıştırma tarayıcınızda yapılır, dosya yüklenmez."),
    '/apps/pdf-page-organizer/': ('pdf-sayfa-duzenle', 'PDF Sayfa Düzenleme · Sırala, Sil, Döndür',
        "PDF sayfalarını sürükleyerek yeniden sıralayın, döndürün, çoğaltın ya da silin; boş sayfa ya da ikinci bir PDF ekleyin. Dosya hiçbir yere yüklenmez."),
    '/apps/pdf-to-a4/': ('pdf-a4', 'PDF\'yi A4\'e Sığdır · Sayfa Boyutu Ayarlama, Ücretsiz',
        "Farklı boyuttaki PDF sayfalarını içeriği bozmadan A4'e getirin; yön, kenar boşluğu ve büyütme seçilebilir. Dosya cihazınızda işlenir, yüklenmez."),
    '/apps/pdf-to-image/': ('pdf-gorsele-cevir', 'PDF\'den JPG ve PNG\'ye Çevir · Ücretsiz Online',
        "PDF sayfalarını PNG ya da JPG görsele çevirin; sayfa aralığı ve çözünürlük seçin, tek tek ya da ZIP olarak indirin. Dosya hiçbir yere yüklenmez."),
    '/apps/image-to-a4-pdf/': ('gorselden-a4-pdf', 'Uzun Görseli A4 PDF\'ye Çevir · Ekran Görüntüsünden PDF',
        "Uzun bir ekran görüntüsünü ya da görseli A4 sayfalara bölüp PDF yapın; yön, kenar boşluğu ve kaliteyi ayarlayın. İşlem tarayıcıda, yükleme yok."),
    '/apps/images-to-pdf/': ('gorsellerden-pdf', 'JPG\'den PDF\'ye · Görselleri Tek PDF Yapma, Ücretsiz',
        "Birden çok fotoğrafı ya da görseli sürükleyerek sıralayın ve tek PDF yapın; sayfa boyutu ve kenar boşluğu seçilebilir. Dosyalar yüklenmez."),
    '/apps/pdf-diff/': ('pdf-karsilastir', 'PDF Karşılaştırma · İki PDF Arasındaki Farkları Bul',
        "İki PDF'yi karşılaştırın: eklenen ve silinen metin kelime ya da karakter düzeyinde işaretlenir, sayfalar yan yana görünür. Dosyalar yüklenmez."),
    '/apps/pdf-review-integrity-scanner/': ('pdf-hakem-butunlugu', 'Makalede Gizli Talimat Tarayıcı · Hakemi Etkileme Girişimini Bul',
        "Makale PDF'lerinde hakemi ya da yapay zekâ değerlendiricisini etkilemek için gizlenmiş beyaz, minik ya da sayfa dışı talimatları bulun. Yükleme yok."),
    '/apps/document-scanner/': ('belge-tarayici', 'Belge Tarayıcı · Fotoğraftan PDF, Ücretsiz Online',
        "Belge fotoğraflarını düzeltin, netleştirin ve birden çok sayfayı tek A4 PDF ya da JPG olarak kaydedin. Kamera ya da dosya ile çalışır, yükleme yok."),
    '/apps/signature-maker/': ('imza-olustur', 'İmza Oluşturucu · Şeffaf PNG İmza Yapma',
        "İmzanızı parmakla ya da fareyle çizin veya kâğıttaki imzanın fotoğrafını temizleyin; şeffaf PNG olarak indirin. Görsel cihazınızdan çıkmaz."),
    '/apps/image-background-remover/': ('arka-plan-sil', 'Arka Plan Silme · Fotoğraf Arka Planını Kaldır, Ücretsiz',
        "Fotoğrafların arka planını yapay zekâ ile kaldırın ve şeffaf PNG olarak indirin; hız ve kalite seviyesi seçilebilir. Görsel hiçbir yere yüklenmez."),
    '/apps/image-compressor-resizer/': ('gorsel-sikistir', 'Görsel Sıkıştırma ve Dönüştürme · JPG, PNG, WebP',
        "JPG, PNG ve WebP görselleri sıkıştırın, yeniden boyutlandırın ya da biçimini değiştirin; boyut farkını görün, ZIP ile indirin. Yükleme yok."),
    '/apps/image-redactor/': ('gorsel-karart', 'Görsel Karartma · Ekran Görüntüsünde Bilgi Gizleme',
        "Ekran görüntülerinde ve fotoğraflarda kişisel bilgileri siyah kutu ya da pikselleştirme ile gizleyin, geri alın ve PNG indirin. Yükleme yok."),
    '/apps/image-color-palette/': ('renk-paleti', 'Görselden Renk Paleti Çıkarma · HEX, RGB, HSL',
        "Bir görselden baskın renkleri çıkarın; HEX, RGB ya da HSL kodlarını tek tıkla kopyalayın, CSS değişkeni olarak alın. Görsel tarayıcıda kalır."),
    '/apps/qr-code-generator/': ('qr-kod-olustur', 'QR Kod Oluşturucu · Ücretsiz QR Kod Yapma',
        "Web adresi, metin, Wi-Fi ya da e-posta için QR kod oluşturun; boyut ve hata düzeltme seviyesi seçip PNG indirin. Kayıt ve reklam yok."),
    '/apps/password-generator/': ('sifre-olustur', 'Şifre Oluşturucu · Güçlü ve Rastgele Şifre Üret',
        "Uzunluk ve karakter türlerini seçerek güçlü şifreler ya da akılda kalan kelime parolaları üretin; güç tahmini görün. Hiçbir şey kaydedilmez."),
    '/apps/unit-converter/': ('birim-donustur', 'Birim Dönüştürücü · Uzunluk, Ağırlık, Sıcaklık Çevirme',
        "Uzunluk, kütle, alan, hacim, sıcaklık, zaman, veri ve hız birimleri arasında anında dönüştürme yapın; virgüllü ondalık sayı da girebilirsiniz."),
    '/apps/favicon-generator/': ('favicon-olustur', 'Favicon Oluşturucu · Görselden Favicon Yapma',
        "Bir görselden web siteniz için tüm favicon boyutlarını, Apple ikonunu ve site.webmanifest dosyasını üretin, ZIP olarak indirin. Yükleme yok."),
    '/apps/minimal-timer/': ('geri-sayim', 'Geri Sayım Sayacı · Online Zamanlayıcı',
        "Büyük rakamlı, sade bir geri sayım sayacı: süreyi ayarlayın, ±1 dakika ekleyin, bitince sesli uyarı alın. Tam ekran ve sekme başlığında süre."),
    '/apps/pomodoro-timer/': ('pomodoro', 'Pomodoro Sayacı · Online Odaklanma Zamanlayıcısı',
        "25 dakika çalışma, kısa ve uzun molalardan oluşan Pomodoro döngüsü; süreleri ayarlayın, sesli uyarı alın, tamamlanan oturumları izleyin."),
    '/apps/word-document-diff/': ('word-karsilastir', 'Word Belgesi Karşılaştırma · Değişiklikleri PDF\'de Göster',
        "İki Word belgesini karşılaştırın; eklenen ve silinen yerleri işaretli, sayfa numaralı bir PDF rapor indirin. Belgeler tarayıcıda işlenir."),
    '/apps/pdf-metadata-viewer/': ('pdf-meta-veri', 'Belge Meta Verisi · PDF, Word, Excel ve PowerPoint',
        "PDF, Word, Excel ve PowerPoint dosyalarının yazar, tarih, yazılım ve gizli meta verilerini görün, arayın ve JSON olarak kopyalayın. Yükleme yok."),
    '/apps/image-metadata-viewer/': ('exif-goruntule', 'EXIF Görüntüleyici · Fotoğraf Meta Verisi',
        "Fotoğrafların EXIF meta verilerini görün: kamera, tarih, konum, lens ve diğer etiketler. Arayın, JSON olarak kopyalayın; görsel yüklenmez."),
    '/apps/reaction-time-test/': ('tepki-suresi-testi', 'Tepki Süresi Testi · Refleks Ölçme',
        "Ekran yeşile dönünce dokunun ve tepki sürenizi milisaniye olarak ölçün. Beş denemenin ortalamasını ve en iyi sonucunuzu görün."),
    '/apps/memory-test/': ('bellek-testi', 'Bellek Testi · Sayı, Sıra ve Görsel Hafıza',
        "Sayı, sıra ve görsel kare modlarında kısa süreli belleğinizi deneyin; her seviyede biraz daha uzun dizileri hatırlayın, en iyi sonucunuz saklanır."),
    '/apps/cognitive-reasoning-test/': ('bilissel-test', 'Bilişsel Akıl Yürütme Testi · 30 Soru',
        "Sayısal, mantıksal, sözel, örüntü ve nicel alanlarda 30 soruluk eğlence amaçlı akıl yürütme testi; sonuçları alanlara göre görün ve PDF indirin."),
    '/apps/personality-test/': ('kisilik-testi', 'Kişilik Testi · Beş Boyutlu Kelime Testi',
        "Size en çok uyan kelimeleri seçerek beş kişilik boyutunda kısa, eğlence amaçlı bir profil çıkarın. Sonuçlar cihazınızda kalır, kayıt yok."),
    '/apps/fortune-teller/': ('fal', 'Mistik Fal Küresi · Günlük Fal',
        "Kristal küreye dokunun ve günün mesajını okuyun. Her gün bir mesaj gelir; aynı gün geri dönünce mesajınız sizi bekler. Eğlence amaçlıdır."),
    '/apps/tarot-reader/': ('tarot', 'Tarot Falı · Üç Kartlık Geçmiş, Şimdi, Gelecek',
        "Geçmiş, şimdi ve gelecek için üç tarot kartı çekin, kartları çevirip anlamlarını okuyun. Eğlence amaçlı, Türkçe bir tarot falı."),
    '/apps/mantra/': ('mantra', 'Mantra · Tekrarla Odaklanma Egzersizi',
        "Günün mantrasını yazarak ya da söyleyerek tekrarlayın, taneler tekrarları saysın. Sanskritçe metni, anlamı, kaynağı ve sakin bir müzik de burada."),
}

GAMES = {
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
        "Bilgisayara karşı klasik Pong: kolay, orta ve zor seviye, 7 sayıya ilk ulaşan kazanır. Fare, klavye ya da dokunmatikle raketi yönetin."),
    '/game/minesweeper/': ('mayin-tarlasi', 'Mayın Tarlası · Ücretsiz Online Oyna',
        "Klasik Mayın Tarlası: kolay, orta ve zor seviye, bayrak modu ve ekrana sığdırma seçeneği. Mayınlara basmadan tüm kareleri açın, en iyi süreniz kalır."),
    '/game/sudoku/': ('sudoku', 'Sudoku · Ücretsiz Online Sudoku Oyna',
        "Dört zorluk seviyesinde Sudoku: notlar, geri alma, hata göstergesi ve ipucu ile oynayın; yarım kalan oyun ve en iyi süreleriniz saklanır."),
    '/game/connections/': ('baglantilar', 'Bağlantılar · Kelime Gruplama Oyunu',
        "16 kelimeyi ortak noktası olan dört gruba ayırın; dört hata hakkınız var. Her gün yeni bulmaca, serbest mod ve paylaşılabilir sonuç ızgarası."),
    '/game/memory/': ('hafiza-oyunu', 'Hafıza Oyunu · Kart Eşleştirme, Ücretsiz',
        "12, 16 ya da 24 kartta resim eşlerini bulun: üç resim takımı, hamleye göre bir ile üç arasında yıldız, her boy için ayrı süre ve hamle rekoru."),
    '/game/bulls-and-cows/': ('boga-ve-inek', 'Boğa ve İnek · Sayı Tahmin Oyunu',
        "Rakamları birbirinden farklı dört basamaklı gizli sayıyı bulun; her tahminde doğru yerdeki rakamlar boğa, yanlış yerdekiler inek olarak döner."),
    '/game/flag-quiz/': ('bayrak-quiz', 'Bayrak Quiz · Ülke Bayraklarını Bil',
        "197 ülkenin bayrağını tanıyın: kolay, orta, zor ya da karışık seviyede 10 soruluk turlar, klavye kısayolları ve rekor takibi."),
    '/game/math-master/': ('matematik-ustasi', 'Matematik Ustası · Hızlı İşlem Oyunu',
        "Toplama, çıkarma, çarpma ve bölme sorularını ekrandaki tuş takımıyla hızla çözün; seri bonusu puanı artırır, süre ilk rakamla başlar."),
    '/game/capital-city-quiz/': ('baskent-quiz', 'Başkent Quiz · Ülke ve Başkent Bilgi Yarışması',
        "197 ülkenin başkentini bilin: ülkeden başkente ya da başkentten ülkeye, üç zorluk seviyesi ve Türkçe ya da İngilizce adlarla."),
    '/game/movie-quiz/': ('film-quiz', 'Film Quiz · Sinema Bilgi Yarışması',
        "200 ünlü filmi tanıyın: replik, yıl, yönetmen ve oyuncu sorularından oluşan karışık turlar; soru sayısı ve zorluk seçilebilir."),
    '/game/coin-flip/': ('yazi-tura', 'Yazı Tura At · Online Yazı Tura',
        "Yazı mı tura mı tahmin edin, parayı atın ve serinizi izleyin. Her atışın bağımsız olduğunu ve olasılığın hep %50 kaldığını kendiniz görün."),
    '/game/connect-four/': ('dort-tas', 'Dört Taş · Connect Four Oyna',
        "Dört Taş'ta taşları sütunlara bırakıp yatay, dikey ya da çapraz dörtlü yapın; bilgisayara karşı üç zorlukta ya da iki kişi oynayın."),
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
