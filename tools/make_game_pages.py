# -*- coding: utf-8 -*-
"""Oyunlar: /games/ sayfasi, oyun sayfalarinin arama on bilgisi ve paylasim kartlari.

    python tools/make_game_pages.py

make_app_pages.py ile ayni yontem:
1. _pages/games.md'yi kart duzeniyle yeniden yazar. Gruplar, siralama, emoji ve oyunun
   arayuz dili asagidaki GROUPS listesindedir; ad ve aciklama oyun sayfasinin title ve
   excerpt'inden gelir (hub ile oyun sayfasi ayni adi kullanir). Turkce yazilan oyun hub'da
   Ingilizce kopyasiyla (tools/en_pages.py) listelenir.
2. Her oyun sayfasinin on bilgisine lang, seo_title, og_image ve game_genre yazar;
   _includes/head/custom.html game_genre'den VideoGame JSON-LD'si kurar. Bu dort anahtari
   betik yonetir, elle degistirmeyin.
3. Her oyun icin 1200x630 paylasim karti cizer: images/games/<kart>.jpg
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_app_pages as A
import en_pages as E

REPO, SITE, e = A.REPO, A.SITE, A.e
CARD_DIR = 'images/games'
CARD_BASE = SITE + '/' + CARD_DIR + '/'
MANAGED = ('lang', 'seo_title', 'og_image', 'game_genre')

# (emoji, grup, vurgu rengi, tur, oyunlar: (emoji, kaynak sayfanin adresi, arayuz dili, paylasim karti adi))
# Kaynak sayfa: Ingilizce yazilan oyunda /game/<ad>/, Turkce yazilanda /game/tr/<ad>/ (Ingilizce
# kopyasi tools/en_pages.py'de). Paylasim kartinin adi (images/games/<kart>.jpg) oyunun Ingilizce sayfa adidir.
GROUPS = [
    ('🎮', 'Arcade & action', '#c0392b', 'Arcade', [
        ('🍃', '/game/tea-terraces/', 'en', 'tea-terraces'), ('🍉', '/game/melon-run/', 'en', 'melon-run'), ('🧸', '/game/toy-towers/', 'en', 'toy-towers'), ('🤖', '/game/junkyard-duel/', 'en', 'junkyard-duel'), ('🐿️', '/game/hazelnut-clash/', 'en', 'hazelnut-clash'), ('🚙', '/game/rc-car-race/', 'en', 'rc-car-race'), ('🏎️', '/game/car-race/', 'en', 'car-race'), ('🕹️', '/game/retro-car-race/', 'en', 'retro-car-race'),
        ('🏀', '/game/basketball/', 'en', 'basketball'),
        ('⚡', '/game/fast-reflex/', 'en', 'fast-reflex'), ('🚦', '/game/red-light-green-light/', 'en', 'red-light-green-light'),
        ('🏓', '/game/pong/', 'en', 'pong'), ('🐦', '/game/tr/floppy-kus/', 'tr', 'floppy-bird')]),
    ('🧠', 'Puzzle & logic', '#2f8a6b', 'Puzzle', [
        ('🧶', '/game/kilim-loom/', 'en', 'kilim-loom'), ('🚚', '/game/nut-to-truck/', 'en', 'nut-to-truck'), ('🍒', '/game/harvest-match/', 'en', 'harvest-match'),
        ('💣', '/game/minesweeper/', 'en', 'minesweeper'), ('🔢', '/game/sudoku/', 'en', 'sudoku'),
        ('🗺️', '/game/four-colours/', 'en', 'four-colours'), ('📦', '/game/fifty-one-numbers/', 'en', 'fifty-one-numbers'), ('🟤', '/game/peg-solitaire/', 'en', 'peg-solitaire'), ('🧩', '/game/connections/', 'en', 'connections'), ('🧶', '/game/tr/tema-avi/', 'tr', 'strands'),
        ('🃏', '/game/memory/', 'en', 'memory'), ('🐂', '/game/bulls-and-cows/', 'en', 'bulls-and-cows'),
        ('🔀', '/game/tr/kaydirmali-bulmaca/', 'tr', 'sliding-puzzle'), ('⚓', '/game/tr/amiral-batti/', 'tr', 'battleship')]),
    ('🔤', 'Word games', '#1f6fb2', 'Word game', [
        ('5️⃣', '/game/tr/bes-harf/', 'tr', 'five-letters'), ('6️⃣', '/game/tr/alti-harf/', 'tr', 'six-letters'),
        ('🔤', '/game/tr/bir-kelime/', 'tr', 'one-word'), ('🐝', '/game/tr/kelime-petegi/', 'tr', 'spell-bee'),
        ('🎯', '/game/tr/adam-asmaca/', 'tr', 'hangman'), ('🔡', '/game/tr/harf-avi/', 'tr', 'boggle')]),
    ('🎓', 'Quiz & brain training', '#e08a00', 'Quiz', [
        ('🏳️', '/game/flag-quiz/', 'en', 'flag-quiz'), ('➗', '/game/math-master/', 'en', 'math-master'),
        ('💰', '/game/tr/milyoner/', 'tr', 'millionaire'), ('🌍', '/game/capital-city-quiz/', 'en', 'capital-city-quiz'),
        ('🎬', '/game/movie-quiz/', 'en', 'movie-quiz'), ('🎨', '/game/tr/pixar-renk-milyoneri/', 'tr', 'pixar-color-millionaire'),
        ('🎭', '/game/tr/emoji-quiz/', 'tr', 'emoji-quiz'), ('🗺️', '/game/tr/turkiye-cografya-quiz/', 'tr', 'turkiye-geography-quiz')]),
    ('🎲', 'Classic & casual', '#7b3fa0', 'Casual', [
        ('🎣', '/game/little-boat/', 'en', 'little-boat'), ('🪙', '/game/coin-flip/', 'en', 'coin-flip'), ('🔴', '/game/connect-four/', 'en', 'connect-four'),
        ('❌', '/game/tic-tac-toe/', 'en', 'tic-tac-toe'), ('🌠', '/game/tr/dilek-tut/', 'tr', 'make-a-wish')]),
]

# Ders sayfalarindaki oyunlar: hub'da kartla listelenir, sayfalari ders klasorunde kalir
# (on bilgilerine ve paylasim kartlarina bu betik dokunmaz).
# grup turu -> [(emoji, adres, ad, aciklama, Turkce ad, Turkce aciklama)]
COURSE_GAMES = {
    'Casual': [('🎲', '/files/agt/sunumlar/Bolum_01_Backgammon.html', 'Backgammon',
                'Play backgammon against an AI with an aggressive, balanced or defensive style, or watch two AIs play. Turkish interface.',
                'Tavla', 'Saldırgan, dengeli ya da savunmacı oynayan yapay zekâya karşı tavla oynayın ya da iki yapay zekâyı izleyin.'),
               ('♟️', '/files/agt/sunumlar/Bolum_02_Chess.html', 'Chess',
                'Play chess against a minimax AI at three search depths and see why it chooses each move.',
                'Satranç', 'Üç arama derinliğinde minimaks yapay zekâya karşı satranç oyna; her hamlesini neden seçtiğini gör.'),
               ('⛀', '/files/agt/sunumlar/Bolum_02_Checkers.html', 'Checkers',
                'Play checkers against an alpha-beta AI at three levels, with forced captures and kings.',
                'Dama', 'Üç düzeyli alfa-beta yapay zekâya karşı dama oyna; zorunlu alma ve dama taşı kuralları var.'),
               ('⚫', '/files/agt/sunumlar/Bolum_02_Othello.html', 'Othello',
                'Flip discs against a simple or a minimax AI and watch its move scores.',
                'Othello', 'Basit ya da minimaks yapay zekâya karşı taş çevir, hamle puanlarını izle.'),
               ('🥣', '/files/agt/sunumlar/Bolum_02_Mangala.html', 'Mangala',
                'The Turkish pit-and-stones game against a three-level AI, with captures and extra turns.',
                'Mangala', 'Üç düzeyli yapay zekâya karşı mangala; taş alma ve ek hamle kurallarıyla.'),
               ('⬢', '/files/agt/sunumlar/Bolum_02_Hex.html', 'Hex',
                'Connect your two sides of the board before the AI does; a game that never ends in a draw.',
                'Hex', 'Tahtanın iki kenarını yapay zekâdan önce birleştir; berabere bitmeyen bir oyun.'),
               ('⚔️', '/files/agt/sunumlar/Bolum_14_Age-of-Cotanak.html', 'Age of Çotanak',
                'Expand your territory and capture enemy cells against a minimax AI.',
                'Age of Çotanak', 'Minimaks yapay zekâya karşı topraklarını genişlet, rakip hücreleri ele geçir.'),
               ('🃏', '/files/agt/sunumlar/Bolum_01_Pisti.html', 'Pişti',
                'The Turkish card game Pişti against bots with three playing styles.',
                'Pişti', 'Üç farklı oyun tarzı olan botlara karşı pişti oyna.'),
               ('🀄', '/files/agt/sunumlar/Bolum_01_Okey.html', 'Okey',
                'Four-player Okey against bots that count unseen tiles and weigh draws by expected value.',
                'Okey', 'Görülmeyen taşları sayan ve beklenen değerle karar veren botlara karşı dört kişilik okey.')],
}


def en_course_url(url):
    """English hub links the English twin of a Turkish course game page."""
    return url.replace('/sunumlar/Bolum_', '/slides/Chapter_')

# arama basligi: genel kalip yerine daha aranir bir ifade
SEO = {
    '/game/tr/bes-harf/': 'Beş Harf · Türkçe Wordle, Kelime Tahmin Oyunu',
    '/game/tr/alti-harf/': 'Altı Harf · 6 Harfli Türkçe Wordle',
    '/game/tr/adam-asmaca/': 'Adam Asmaca · Türkçe Kelime Tahmin Oyunu',
    '/game/tr/tema-avi/': 'Tema Avı · Türkçe Temalı Kelime Avı',
    '/game/tr/kaydirmali-bulmaca/': 'Kaydırmalı Bulmaca · 15 Bulmacası Oyna',
    '/game/tr/bir-kelime/': 'Bir Kelime · Türkçe Kelime Türetme Oyunu',
    '/game/tr/kelime-petegi/': 'Kelime Peteği · Türkçe Kelime Oyunu',
    '/game/tr/harf-avi/': 'Harf Avı · Türkçe Kelime Bulma Oyunu',
    '/game/tr/milyoner/': 'Milyoner · Online Bilgi Yarışması Oyunu',
    '/game/tr/turkiye-cografya-quiz/': 'Türkiye Coğrafya Quiz · İller, Bölgeler, Dağlar ve Nehirler',
    '/game/tr/amiral-batti/': 'Amiral Battı · Bilgisayara Karşı Online Oyna',
    '/game/tr/dilek-tut/': 'Dilek Tut · Kartlarla Dilek Tutma ve Sabır Oyunu',
    '/game/tr/emoji-quiz/': 'Emoji Quiz · Emojiden Film ve Ülke Tahmin Etme',
    '/game/tr/floppy-kus/': 'Floppy Kuş · Boruların Arasından Geçme Oyunu',
    '/game/tr/pixar-renk-milyoneri/': 'Pixar Renk Milyoneri · Renklerden Film Tahmini',
    '/game/tea-terraces/': 'Tea Terraces · Free Tower Defence Game on a Tea Hill',
    '/game/kilim-loom/': 'Kilim Loom · Free Weaving Puzzle Game',
    '/game/nut-to-truck/': 'Nut to Truck · Free Sliding Merge Puzzle with a Squirrel',
    '/game/little-boat/': 'Little Boat · Free Fishing Season Game',
    '/game/melon-run/': 'Melon Run · Free Off-Road Hill Driving Game',
    '/game/rc-car-race/': 'RC Car Race · Free Toy Car Racing Game',
    '/game/four-colours/': 'Four Colours · A Map Colouring Game of Turkey',
    '/game/fifty-one-numbers/': 'Fifty-One Numbers · A Divisibility Puzzle Game',
    '/game/peg-solitaire/': 'Peg Solitaire Online · Play or Watch It Solved',
    '/game/toy-towers/': 'Toy Towers · Free Real-Time Card Battle',
    '/game/junkyard-duel/': 'Junkyard Duel · Free Auto-Battler Game',
    '/game/hazelnut-clash/': 'Hazelnut Clash · 3 vs 3 Arena Game',
    '/game/car-race/': 'Car Race · Dodge Traffic and Chain Combos',
    '/game/retro-car-race/': 'Retro Car Race · 8-Bit Pixel Racing Game',
    '/game/basketball/': 'Basketball Shooting Game · 30 Seconds Online',
    '/game/fast-reflex/': 'Fast Reflex · 30-Second Reaction Game',
    '/game/red-light-green-light/': 'Red Light, Green Light · Play the Game Online',
    '/game/pong/': 'Pong · Play Against the Computer Online',
    '/game/harvest-match/': 'Harvest Match · Free Match-3 Puzzle Game',
    '/game/minesweeper/': 'Minesweeper Online · Classic with a Safe First Click',
    '/game/sudoku/': 'Sudoku Online · 4 Levels, Notes and Hints',
    '/game/connections/': 'Connections · Daily Word Grouping Puzzle and Free Play',
    '/game/memory/': 'Memory Game · Match the Picture Pairs Online',
    '/game/bulls-and-cows/': 'Bulls & Cows · Crack the 4-Digit Code',
    '/game/flag-quiz/': 'Flag Quiz · Guess the Flags of 197 Countries',
    '/game/math-master/': 'Math Master · 2-Minute Mental Math Game',
    '/game/capital-city-quiz/': 'Capital City Quiz · Capitals of 174 Countries',
    '/game/movie-quiz/': 'Movie Quiz · Trivia on 200 Top-Rated Films',
    '/game/coin-flip/': 'Coin Flip Online · Guess Heads or Tails',
    '/game/connect-four/': 'Connect Four Online · vs Computer or a Friend',
    '/game/tic-tac-toe/': 'Tic Tac Toe · Play Against the Computer Online',
}
TXT = {
    'en': dict(seo='%s · Free Online Game', kicker='Free browser game', l2='Free · Plays in your browser'),
    'tr': dict(seo='%s · Ücretsiz Online Oyun', kicker='Ücretsiz tarayıcı oyunu', l2='Ücretsiz · Tarayıcıda oynanır'),
}


HUB_CSS = A.HUB_CSS.replace('apps-', 'games-')


def build():
    import make_related as M  # here, not at the top: make_related imports this module
    import tr_pages as T
    items, out, cards, n = [], [], [], 0
    nav = []
    for gi, gname, accent, genre, games in GROUPS:
        gid = 'g-' + genre.lower().replace(' ', '-')
        nav.append('<a href="#%s">%s</a>' % (gid, e(gname)))
        count = len(games) + len(COURSE_GAMES.get(genre, []))
        # the emoji is decoration; screen readers would read its name before the heading
        out.append('<h2 class="games-group" id="%s"><span aria-hidden="true">%s</span> %s <span class="collection-year__count">%d</span></h2>' % (gid, gi, e(gname), count))
        out.append('<div class="games-grid" style="%s">' % (A.TINT % ((accent,) * 4)))
        for ico, url, lang, card in games:
            title, excerpt = A.read_meta(url)
            n += 1
            items.append({'@type': 'ListItem', 'position': n, 'url': SITE + url, 'name': title})
            # a Turkish game is listed with its English-address copy (tools/en_pages.py)
            en = E.GAMES.get(url)
            href, name_, desc_ = (E.en_url(url), en[1], en[3]) if en else (url, title, excerpt)
            desc_ = A.card_text(url, 'en', desc_)
            if en:
                items[-1].update(url=SITE + href, name=name_)
            out.append('<a class="app-card" href="%s"><span class="app-head"><span class="app-ico" aria-hidden="true">'
                       '%s</span>%s</span><span class="app-desc">%s</span></a>' % (href, ico, e(name_), e(desc_)))
            t = TXT[lang]
            # Two share cards per game, each in its page's language: images/games/<card>.jpg for the
            # English address, images/games/tr/<card>.jpg for the Turkish one (tools/make_tr_pages.py
            # points each copy at the card of its own language).
            if lang == 'tr':
                tr_t, tr_x = title, excerpt
                en_t, en_x = (en[1], en[3]) if en else (None, None)
            else:
                en_t, en_x = title, excerpt
                tr_t = M.TR_TITLES.get(url) or title
                tr_x = T.GAMES[url][2] if url in T.GAMES else None
            A.update_front_matter(url, ['lang: ' + lang,
                                        'seo_title: ' + json.dumps(SEO.get(url, t['seo'] % title), ensure_ascii=False),
                                        'og_image: ' + CARD_BASE + ('tr/' if lang == 'tr' else '') + card + '.jpg',
                                        'game_genre: ' + json.dumps(genre)],
                                  path=A.page_file(url), managed=MANAGED)
            if en_x:
                cards.append((card, A.card_html(en_t, en_x, ico, accent, False, kicker=TXT['en']['kicker'], l2=TXT['en']['l2'], lang='en')))
            if tr_x:
                cards.append(('tr/' + card, A.card_html(tr_t, tr_x, ico, accent, False, kicker=TXT['tr']['kicker'], l2=TXT['tr']['l2'], lang='tr')))
        for ico, url, title, desc, _tt, _td in COURSE_GAMES.get(genre, []):
            desc = A.card_text(url, 'en', desc)
            url = en_course_url(url)
            n += 1
            items.append({'@type': 'ListItem', 'position': n, 'url': SITE + url, 'name': title})
            out.append('<a class="app-card" href="%s"><span class="app-head"><span class="app-ico" aria-hidden="true">'
                       '%s</span>%s</span><span class="app-desc">%s</span></a>' % (url, ico, e(title), e(desc)))
        out.append('</div>')

    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Free browser games',
          'numberOfItems': n, 'itemListElement': items}
    desc = ('%d free games that play right in your browser: arcade, puzzle and logic games, '
            'word games, quizzes and classics. No download, no sign-up.' % n)
    hub = """---
layout: archive
permalink: /games/
redirect_from:
  - /game/
title: "Games"
seo_title: "Free Browser Games: Puzzles, Word Games and Quizzes"
description: %s
author_profile: true
og_image: https://sercankulcu.github.io/images/og/games.jpg
json_ld: %s
hreflang: {en: "/games/", tr: "/game/tr/"}
---

%.0s
<p class="games-intro">%d free games that play right in your browser, on a phone or a computer.
No download, no sign-up.
<a href="/game/tr/" hreflang="tr" lang="tr">Türkçe</a></p>

<nav class="collection-years" aria-label="Groups">%s</nav>

%s
""" % (json.dumps(desc, ensure_ascii=False), json.dumps(json.dumps(ld, ensure_ascii=False), ensure_ascii=False),
           HUB_CSS.strip(), n, ' · '.join(nav), '\n'.join(out))
    assert '{{' not in hub and '{%' not in hub
    path = os.path.join(REPO, '_pages', 'games.md')
    old = io.open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != hub:
        io.open(path, 'w', encoding='utf-8', newline='\n').write(hub)
        print('yazildi _pages/games.md')
    A.render_cards(cards, CARD_DIR)


if __name__ == '__main__':
    build()
