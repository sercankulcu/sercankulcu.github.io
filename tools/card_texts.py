# -*- coding: utf-8 -*-
"""Short texts for the app and game cards on the hubs (/apps/, /games/, /apps/tr/, /game/tr/).

A card shows one short sentence (about two lines) instead of the page excerpt, which stays long
for search engines. Keys: the English URL of an app, the source page's URL for a game
('/game/<slug>/' for a game written in English, '/game/tr/<slug>/' for one written in Turkish),
the Turkish deck URL for a course game. Values: (English, Turkish).
"""

CARDS = {
    # PDF and document tools
    '/apps/pdf-signer/': ('Type, tick, date and sign right on the page.', 'Sayfanın üzerine yazın, işaretleyin, tarih ve imza ekleyin.'),
    '/apps/pdf-merger/': ('Put several PDFs into one, in the order you choose.', 'Birden çok PDF\'yi istediğiniz sırayla birleştirin.'),
    '/apps/pdf-splitter/': ('Pick pages, cut into parts or split every page.', 'Sayfa seçin, parçalara bölün ya da her sayfayı ayırın.'),
    '/apps/pdf-compressor/': ('Make image-heavy PDFs smaller.', 'Görsel ağırlıklı PDF\'leri küçültün.'),
    '/apps/pdf-page-organizer/': ('Drag pages into order; rotate, copy or delete them.', 'Sayfaları sürükleyip sıralayın; döndürün, çoğaltın, silin.'),
    '/apps/pdf-to-a4/': ('Fit every page onto A4 without cropping.', 'Her sayfayı kırpmadan A4\'e sığdırın.'),
    '/apps/pdf-to-image/': ('Turn pages into PNG or JPG images.', 'Sayfaları PNG ya da JPG görsele çevirin.'),
    '/apps/image-to-a4-pdf/': ('Slice a long screenshot into A4 pages.', 'Uzun ekran görüntüsünü A4 sayfalara bölün.'),
    '/apps/images-to-pdf/': ('Turn photos and images into one PDF.', 'Fotoğrafları ve görselleri tek PDF yapın.'),
    '/apps/pdf-diff/': ('See what changed between two PDFs.', 'İki PDF arasında neyin değiştiğini görün.'),
    '/apps/pdf-review-integrity-scanner/': ('Find hidden prompts aimed at reviewers.', 'Hakeme yönelik gizli talimatları bulun.'),
    '/apps/document-scanner/': ('Turn photos of pages into clean scans.', 'Sayfa fotoğraflarını temiz taramaya çevirin.'),
    # image tools
    '/apps/signature-maker/': ('Draw a signature and save it as a PNG.', 'İmzanızı çizin, şeffaf PNG olarak kaydedin.'),
    '/apps/image-background-remover/': ('Remove a photo\'s background with AI.', 'Fotoğrafın arka planını yapay zekâyla silin.'),
    '/apps/image-compressor-resizer/': ('Compress, resize and convert images.', 'Görselleri sıkıştırın, boyutlandırın, dönüştürün.'),
    '/apps/image-redactor/': ('Hide names and faces before you share.', 'Paylaşmadan önce ad ve yüzleri gizleyin.'),
    '/apps/image-color-palette/': ('Pick out the main colours of an image.', 'Bir görselin baskın renklerini çıkarın.'),
    '/apps/favicon-generator/': ('Make every favicon size from one image.', 'Tek görselden bütün favicon boyutlarını üretin.'),
    # utilities
    '/apps/qr-code-generator/': ('QR codes for links, text, Wi-Fi or email.', 'Bağlantı, metin, Wi-Fi ya da e-posta için QR kod.'),
    '/apps/password-generator/': ('Strong passwords or easy-to-remember phrases.', 'Güçlü şifre ya da akılda kalan parola.'),
    '/apps/unit-converter/': ('Length, mass, temperature, data and more.', 'Uzunluk, kütle, sıcaklık, veri ve daha fazlası.'),
    '/apps/minimal-timer/': ('A big, simple countdown with a beep.', 'Büyük, sade, sesli uyarılı geri sayım.'),
    '/apps/pomodoro-timer/': ('Work and break cycles that keep count.', 'Çalışma ve mola döngüleri, oturum sayacıyla.'),
    # document and metadata
    '/apps/word-document-diff/': ('Compare two Word files and get a marked PDF.', 'İki Word dosyasını karşılaştırın, işaretli PDF alın.'),
    '/apps/pdf-metadata-viewer/': ('See hidden author and date data in files.', 'Dosyalardaki gizli yazar ve tarih bilgisini görün.'),
    '/apps/image-metadata-viewer/': ('Read a photo\'s EXIF and location data.', 'Fotoğrafın EXIF ve konum bilgisini okuyun.'),
    # tests
    '/apps/reaction-time-test/': ('Click when it turns green; see your time.', 'Yeşile dönünce tıklayın, sürenizi görün.'),
    '/apps/memory-test/': ('Three memory games that grow harder.', 'Gittikçe zorlaşan üç bellek oyunu.'),
    '/apps/cognitive-reasoning-test/': ('30 reasoning questions in five areas.', 'Beş alanda 30 akıl yürütme sorusu.'),
    '/apps/personality-test/': ('Pick words and get a five-trait profile.', 'Kelime seçin, beş boyutlu profilinizi görün.'),
    # fun
    '/apps/fortune-teller/': ('Tap the crystal ball for today\'s reading.', 'Günün mesajı için kristal küreye dokunun.'),
    '/apps/tarot-reader/': ('Three cards for past, present and future.', 'Geçmiş, şimdi ve gelecek için üç kart.'),
    '/apps/mantra/': ('A calm few minutes typing or saying the mantra of the day.', 'Günün mantrasını yazarak ya da söyleyerek sakin birkaç dakika.'),

    # games: arcade and action
    '/game/retro-car-race/': ('8-bit racing with three lives and coins.', 'Üç canla, 8 bit piksel yarışta altın toplayın.'),
    '/game/hazelnut-clash/': ('3 vs 3 arena: grab the hazelnuts and hold them.', 'Üçe üç arena: fındıkları toplayın, elinizde tutun.'),
    '/game/car-race/': ('Dodge traffic and chain near misses.', 'Trafikten kaçın, kıl payı geçişlerle kombo yapın.'),
    '/game/basketball/': ('Point the arrow at the hoop and let go.', 'Oku potaya çevirin, bırakın, basketi atın.'),
    '/game/fast-reflex/': ('Tap the right animals fast, avoid the traps.', 'Doğru hayvanlara hızla dokunun, tuzaklardan kaçının.'),
    '/game/red-light-green-light/': ('Walk on green, freeze on red.', 'Yeşilde yürüyün, kırmızıda donun.'),
    '/game/pong/': ('Classic Pong against the computer.', 'Bilgisayara karşı klasik Pong.'),
    '/game/tr/floppy-kus/': ('Fly through the clay pipes from day into night.', 'Kanat çırpın, borulardan geçin, geceye ulaşın.'),
    # puzzle and logic
    '/game/minesweeper/': ('Clear the board without hitting a mine.', 'Mayına basmadan bütün kareleri açın.'),
    '/game/sudoku/': ('Four levels, with notes, hints and undo.', 'Dört seviye; not, ipucu ve geri alma.'),
    '/game/connections/': ('Sort 16 words into four hidden groups.', '16 kelimeyi dört gizli gruba ayırın.'),
    '/game/tr/tema-avi/': ('Find five hidden words on one theme.', 'Bir temaya bağlı beş gizli kelimeyi bulun.'),
    '/game/memory/': ('Turn the cards and find the pairs, on three board sizes.', 'Kartları çevirin, resim eşlerini bulun; üç ayrı boy var.'),
    '/game/bulls-and-cows/': ('Crack a four-digit code from bulls and cows.', 'Boğa ve inek ipuçlarıyla dört haneli sayıyı bulun.'),
    '/game/tr/kaydirmali-bulmaca/': ('Slide the numbered tiles into order.', 'Numaralı karoları kaydırıp sıraya dizin.'),
    '/game/tr/amiral-batti/': ('Sink the computer\'s fleet before it sinks yours.', 'Bilgisayarın filosunu o sizinkini bulmadan batırın.'),
    # word games
    '/game/tr/bes-harf/': ('Guess the five-letter Turkish word in six tries.', 'Beş harfli kelimeyi altı denemede bulun.'),
    '/game/tr/alti-harf/': ('Guess the six-letter Turkish word in six tries.', 'Altı harfli kelimeyi altı denemede bulun.'),
    '/game/tr/bir-kelime/': ('Build Turkish words from seven letter tiles, in five quick rounds.', 'Yedi harf taşından beş kısa turda kelime kurun.'),
    '/game/tr/kelime-petegi/': ('Make words that use the centre letter.', 'Ortadaki harfi kullanarak kelime türetin.'),
    '/game/tr/adam-asmaca/': ('Find the word before six misses.', 'Altı yanlıştan önce gizli kelimeyi bulun.'),
    '/game/tr/harf-avi/': ('Find Turkish words on a 4×4 grid in 3 minutes.', 'Üç dakikada 4×4 tabloda kelime bulun.'),
    # quizzes
    '/game/flag-quiz/': ('Name the flags of 197 countries.', '197 ülkenin bayrağını tanıyın.'),
    '/game/math-master/': ('Quick arithmetic for two minutes.', 'İki dakikalık hızlı dört işlem.'),
    '/game/tr/milyoner/': ('Ten questions, three lifelines, one top prize.', 'On soru, üç joker, büyük ödül.'),
    '/game/capital-city-quiz/': ('Match countries with their capitals.', 'Ülkeleri başkentleriyle eşleştirin.'),
    '/game/movie-quiz/': ('Guess the year, director or star of top films.', 'Ünlü filmlerin yılını, yönetmenini, oyuncusunu bilin.'),
    '/game/tr/pixar-renk-milyoneri/': ('Name the Pixar film from the colours on the screen.', 'Perdedeki renklerden Pixar filmini bulun.'),
    '/game/tr/emoji-quiz/': ('Guess films, countries and sayings from emoji.', 'Emojilerden film, ülke ve deyim bulun.'),
    '/game/tr/turkiye-cografya-quiz/': ('Türkiye\'s provinces, mountains, rivers and history.', 'Türkiye\'nin illeri, dağları, nehirleri ve tarihi.'),
    # classic and casual
    '/game/coin-flip/': ('Flip a coin and see chance at work.', 'Parayı atın, şansın nasıl işlediğini görün.'),
    '/game/tr/dilek-tut/': ('Make a wish; if all 52 cards fit, it comes true.', 'Dilek tut; 52 kart yerleşirse dileğin tutar.'),
    '/game/connect-four/': ('Drop discs to connect four in a row.', 'Taşları bırakıp dördünü yan yana getirin.'),
    '/game/tic-tac-toe/': ('Noughts and crosses on squared paper, against the computer or a friend.', 'Kareli defterde XOX: bilgisayara ya da arkadaşınıza karşı.'),
    # course games (algorithmic game theory)
    '/files/agt/sunumlar/Bolum_01_Backgammon.html': ('Backgammon against an AI with three styles.', 'Üç farklı tarzda oynayan yapay zekâya karşı tavla.'),
    '/files/agt/sunumlar/Bolum_02_Chess.html': ('Chess against minimax; see why it moves.', 'Minimaksa karşı satranç; hamle gerekçesiyle.'),
    '/files/agt/sunumlar/Bolum_02_Checkers.html': ('Checkers against an alpha-beta AI.', 'Alfa-beta yapay zekâya karşı dama.'),
    '/files/agt/sunumlar/Bolum_02_Othello.html': ('Flip discs and watch the AI\'s move scores.', 'Taş çevirin, yapay zekânın puanlarını izleyin.'),
    '/files/agt/sunumlar/Bolum_02_Mangala.html': ('The Turkish pit-and-stones game against an AI.', 'Yapay zekâya karşı mangala.'),
    '/files/agt/sunumlar/Bolum_02_Hex.html': ('Join your two sides before the AI does.', 'İki kenarınızı yapay zekâdan önce birleştirin.'),
    '/files/agt/sunumlar/Bolum_14_Age-of-Cotanak.html': ('Grow your land against a minimax AI.', 'Minimaksa karşı toprağınızı büyütün.'),
    '/files/agt/sunumlar/Bolum_01_Pisti.html': ('The Turkish card game against three bot styles.', 'Üç farklı tarzdaki botlara karşı pişti.'),
    '/files/agt/sunumlar/Bolum_01_Okey.html': ('Four-player Okey against bots that count tiles.', 'Taş sayan botlara karşı dört kişilik okey.'),
}


def card_text(key, lang, fallback):
    """Short card text for key in 'en' or 'tr'; the fallback (the old long text) if none is set."""
    v = CARDS.get(key)
    return v[0 if lang == 'en' else 1] if v else fallback
