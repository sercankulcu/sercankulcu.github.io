# -*- coding: utf-8 -*-
"""Short texts for the app and game cards on the hubs (/apps/, /games/, /apps/tr/, /game/tr/).

A card shows one short sentence (about two lines) instead of the page excerpt, which stays long
for search engines. Keys: the English URL of an app, the source page's URL for a game
('/game/<slug>/' for a game written in English, '/game/tr/<slug>/' for one written in Turkish),
the Turkish deck URL for a course game. Values: (English, Turkish).
"""

CARDS = {
    # PDF and document tools
    '/apps/pdf-signer/': ('Fill in forms, sign, highlight and add notes on the page.', 'Form doldurun, imzalayın, vurgulayın, not ekleyin.'),
    '/apps/pdf-merger/': ("See the files, put them in order and make one PDF.", "Dosyaları görün, sıralayın, tek PDF yapın."),
    '/apps/pdf-splitter/': ('Pick pages, cut into parts or split every page.', 'Sayfa seçin, parçalara bölün ya da her sayfayı ayırın.'),
    '/apps/pdf-compressor/': ("Make a PDF smaller and compare before you download.", "PDF'yi küçültün, indirmeden önce karşılaştırın."),
    '/apps/pdf-page-organizer/': ('Drag pages into order; rotate, copy or delete them.', 'Sayfaları sürükleyip sıralayın; döndürün, çoğaltın, silin.'),
    '/apps/pdf-page-numbers/': ('Page numbers, headers, a watermark, cropped margins.', 'Sayfa numarası, üst ve alt bilgi, filigran, kırpma.'),
    '/apps/pdf-to-a4/': ('Fit every page onto A4 without cropping.', 'Her sayfayı kırpmadan A4\'e sığdırın.'),
    '/apps/pdf-to-image/': ("Pick pages and save them as PNG or JPG.", "Sayfaları seçin, PNG ya da JPG olarak kaydedin."),
    '/apps/image-to-a4-pdf/': ('Slice a long screenshot into A4 pages.', 'Uzun ekran görüntüsünü A4 sayfalara bölün.'),
    '/apps/images-to-pdf/': ('Turn photos and images into one PDF.', 'Fotoğrafları ve görselleri tek PDF yapın.'),
    '/apps/pdf-diff/': ('See what changed between two PDFs.', 'İki PDF arasında neyin değiştiğini görün.'),
    '/apps/pdf-review-integrity-scanner/': ('Find hidden prompts aimed at reviewers.', 'Hakeme yönelik gizli talimatları bulun.'),
    '/apps/image-to-text/': ('Get the text out of a photo or a scanned PDF.', 'Fotoğraftaki ya da taranmış PDF\'teki yazıyı metne çevirin.'),
    '/apps/document-scanner/': ('Turn photos of pages into clean scans.', 'Sayfa fotoğraflarını temiz taramaya çevirin.'),
    # image tools
    '/apps/signature-maker/': ("Draw a signature or lift it from a photo.", "İmzanızı çizin ya da fotoğraftan alın."),
    '/apps/image-background-remover/': ('Remove a photo\'s background with AI.', 'Fotoğrafın arka planını yapay zekâyla silin.'),
    '/apps/image-compressor-resizer/': ('Compress, resize and convert images.', 'Görselleri sıkıştırın, boyutlandırın, dönüştürün.'),
    '/apps/image-redactor/': ('Hide names and faces before you share.', 'Paylaşmadan önce ad ve yüzleri gizleyin.'),
    '/apps/image-color-palette/': ('Pick out the main colours of an image.', 'Bir görselin baskın renklerini çıkarın.'),
    '/apps/favicon-generator/': ('Make every favicon size from one image.', 'Tek görselden bütün favicon boyutlarını üretin.'),
    # utilities
    '/apps/qr-code-generator/': ('QR codes for links, text, Wi-Fi or email.', 'Bağlantı, metin, Wi-Fi ya da e-posta için QR kod.'),
    '/apps/qr-code-reader/': ('Read codes with the camera or from a picture.', 'Kodları kamerayla ya da görselden okuyun.'),
    '/apps/password-generator/': ('Strong passwords or easy-to-remember phrases.', 'Güçlü şifre ya da akılda kalan parola.'),
    '/apps/unit-converter/': ('Length, mass, temperature, data and more.', 'Uzunluk, kütle, sıcaklık, veri ve daha fazlası.'),
    '/apps/minimal-timer/': ("Ready times or your own, with an alarm that repeats.", "Hazır ya da kendi süreniz, tekrarlayan alarmla."),
    '/apps/pomodoro-timer/': ("Work sessions and breaks, with lengths you choose.", "Süresini sizin seçtiğiniz çalışma oturumları ve molalar."),
    # document and metadata
    '/apps/word-document-diff/': ('Compare two Word files and get a marked PDF.', 'İki Word dosyasını karşılaştırın, işaretli PDF alın.'),
    '/apps/pdf-metadata-viewer/': ("See the names, dates and programs hidden in a file.", "Bir dosyada saklı adları, tarihleri ve programları görün."),
    '/apps/image-metadata-viewer/': ("See a photo's date, camera and place, and remove them.", "Fotoğrafın tarihini, kamerasını ve konumunu görün, isterseniz silin."),
    # tests
    '/apps/reaction-time-test/': ("Five attempts, then your average and best time.", "Beş deneme, ardından ortalamanız ve en iyi süreniz."),
    '/apps/memory-test/': ("Remember numbers, lights and squares, one more at each level.", "Sayıları, ışıkları ve kareleri aklınızda tutun; her seviyede bir fazlası."),
    '/apps/cognitive-reasoning-test/': ('30 reasoning questions in five areas.', 'Beş alanda 30 akıl yürütme sorusu.'),
    '/apps/personality-test/': ('Pick words and get a five-trait profile.', 'Kelime seçin, beş boyutlu profilinizi görün.'),
    # fun
    '/apps/fortune-teller/': ('Tap the crystal ball for today\'s reading.', 'Günün mesajı için kristal küreye dokunun.'),
    '/apps/tarot-reader/': ('Three cards for past, present and future.', 'Geçmiş, bugün ve gelecek için üç kart.'),
    '/apps/mantra/': ('A calm few minutes typing or saying the mantra of the day.', 'Günün mantrasını yazarak ya da söyleyerek sakin birkaç dakika.'),

    # games: arcade and action
    '/game/retro-car-race/': ('8-bit racing with three lives and coins.', 'Üç canla, 8 bit piksel yarışta altın toplayın.'),
    '/game/tea-terraces/': ('Pick the tea, send it down the cable and keep the animals out.', 'Çayı toplayın, teleferikle indirin, hayvanları ocaklardan uzak tutun.'),
    '/game/kilim-loom/': ('Fill rows with dyed wool and weave your own kilim.', 'Boyalı yünlerle sıraları doldurun, kendi kiliminizi dokuyun.'),
    '/game/nut-to-truck/': ('Slide hazelnut loads together until the truck is full.', 'Fındık yüklerini birleştirip kamyonu doldurun, sincaba dikkat.'),
    '/game/little-boat/': ('A calm fishing season on an old sea chart.', 'Eski bir deniz haritasında sakin bir av sezonu.'),
    '/game/melon-run/': ('Drive five watermelons over the hills to market.', 'Beş karpuzu tepelerden aşırıp pazara götürün.'),
    '/game/rc-car-race/': ('Toy cars race through the house and garden.', 'Oyuncak arabalarla evde ve bahçede yarışın.'),
    '/game/four-colours/': ('A map of Turkey, four colours, no matching neighbours.', 'Türkiye haritasını dört renkle boyayın.'),
    '/game/fifty-one-numbers/': ('Half the numbers, and none divides another.', 'Birbirini bölmeyen sayılardan yarısını seçin.'),
    '/game/peg-solitaire/': ('Leave one peg, or make the computer do it.', 'Tek taş bırakın ya da bilgisayara bıraktırın.'),
    '/game/toy-towers/': ('Send wind-up toys over the bridges, topple towers.', 'Kurmalı oyuncakları yollayın, rakibin kulelerini yıkın.'),
    '/game/junkyard-duel/': ('Build a cart from scrap parts and let it fight.', 'Hurda parçalardan araç kurun, dövüşe gönderin.'),
    '/game/hazelnut-clash/': ('3 vs 3 arena: grab the hazelnuts and hold them.', 'Üçe üç arena: fındıkları toplayın, elinizde tutun.'),
    '/game/car-race/': ('Dodge traffic and chain near misses.', 'Trafikten kaçın, kıl payı geçişlerle kombo yapın.'),
    '/game/basketball/': ('Point the arrow at the hoop and let go.', 'Oku potaya çevirin, bırakın, basketi atın.'),
    '/game/fast-reflex/': ('Tap the right animals fast, avoid the traps.', 'Doğru hayvanlara hızla dokunun, tuzaklardan kaçının.'),
    '/game/red-light-green-light/': ('Walk on green, freeze on red.', 'Yeşilde yürüyün, kırmızıda donun.'),
    '/game/pong/': ('Classic Pong against the computer.', 'Bilgisayara karşı klasik Pong.'),
    '/game/tr/floppy-kus/': ('Fly through the clay pipes from day into night.', 'Kanat çırpın, borulardan geçin, geceye ulaşın.'),
    # puzzle and logic
    '/game/harvest-match/': ('Line up three crops and clear forty garden trays.', 'Üç ürünü sıraya getirin, kırk bölümü geçin.'),
    '/game/minesweeper/': ('Clear the board without hitting a mine.', 'Mayına basmadan bütün kareleri açın.'),
    '/game/sudoku/': ('Four levels, with notes, hints and undo.', 'Dört seviye; not, ipucu ve geri alma.'),
    '/game/connections/': ('Sort 16 words into four hidden groups.', '16 kelimeyi dört gizli gruba ayırın.'),
    '/game/tr/tema-avi/': ('Find five hidden words on one theme.', 'Bir temaya bağlı beş gizli kelimeyi bulun.'),
    '/game/memory/': ('Turn the cards and find the pairs, on three board sizes.', 'Kartları çevirin, resim eşlerini bulun; üç ayrı boy var.'),
    '/game/bulls-and-cows/': ('Crack a four-digit code from bulls and cows.', 'Boğa ve inek ipuçlarıyla dört haneli sayıyı bulun.'),
    '/game/tr/kaydirmali-bulmaca/': ('Slide wooden tiles or pieces of a picture into order.', 'Ahşap karoları ya da resim parçalarını kaydırıp sıraya dizin.'),
    '/game/tr/amiral-batti/': ('Sink the computer\'s fleet before it sinks yours.', 'Bilgisayarın filosunu o sizinkini bulmadan batırın.'),
    # word games
    '/game/tr/bes-harf/': ('Guess the five-letter English word in six tries.', 'Beş harfli kelimeyi altı denemede bulun.'),
    '/game/tr/alti-harf/': ('Guess the six-letter English word in six tries.', 'Altı harfli kelimeyi altı denemede bulun.'),
    '/game/tr/bir-kelime/': ('Build English words from seven letter tiles, in five quick rounds.', 'Yedi harf taşından beş kısa turda kelime kurun.'),
    '/game/tr/kelime-petegi/': ('Make words that use the centre letter.', 'Ortadaki harfi kullanarak kelime türetin.'),
    '/game/tr/adam-asmaca/': ('Find the word before six misses.', 'Altı yanlıştan önce gizli kelimeyi bulun.'),
    '/game/tr/harf-avi/': ('Find English words on a 4×4 grid in 3 minutes.', 'Üç dakikada 4×4 tabloda kelime bulun.'),
    # quizzes
    '/game/flag-quiz/': ('Name the flags of 197 countries.', '197 ülkenin bayrağını tanıyın.'),
    '/game/math-master/': ('Quick arithmetic for two minutes.', 'İki dakikalık hızlı dört işlem.'),
    '/game/tr/milyoner/': ('Ten questions, three lifelines, one top prize.', 'On soru, üç joker, büyük ödül.'),
    '/game/capital-city-quiz/': ('Match countries with their capitals.', 'Ülkeleri başkentleriyle eşleştirin.'),
    '/game/movie-quiz/': ('Guess the year, director or star of top films.', 'Ünlü filmlerin yılını, yönetmenini, oyuncusunu bilin.'),
    '/game/tr/pixar-renk-milyoneri/': ('Name the Pixar film from the colours on the screen.', 'Perdedeki renklerden Pixar filmini bulun.'),
    '/game/tr/emoji-quiz/': ('Guess films, countries and foods from emoji.', 'Emojilerden film, ülke ve deyim bulun.'),
    '/game/tr/turkiye-cografya-quiz/': ('Türkiye\'s provinces, mountains, rivers and history.', 'Türkiye\'nin illeri, dağları, nehirleri ve tarihi.'),
    # classic and casual
    '/game/coin-flip/': ('Flip a coin and see chance at work.', 'Parayı atın, şansın nasıl işlediğini görün.'),
    '/game/tr/dilek-tut/': ('Make a wish; if all 52 cards fit, it comes true.', 'Dilek tut; 52 kart yerleşirse dileğin tutar.'),
    '/game/connect-four/': ('Drop discs to connect four in a row.', 'Taşları bırakıp dördünü yan yana getirin.'),
    '/game/tic-tac-toe/': ('Play the computer or a friend on squared paper.', 'Bilgisayara ya da arkadaşınıza karşı XOX.'),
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
