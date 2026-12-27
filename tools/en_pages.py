# -*- coding: utf-8 -*-
"""English-address copies of the Turkish games: slug, title, search title and description.

Used by tools/make_tr_pages.py (the copies, the /games/ hub links) and tools/make_related.py.
The Turkish page is the source at /game/tr/<Turkish slug>/ and opens in Turkish; its copy at
/game/<English slug>/ opens in English (ui_lang: en). Until 2026-12 the copies lived at
/game/en/<English slug>/ (OLD_PREFIX); each copy carries its old address as redirect_from.
"""

GAMES_HUB = '/games/'
PREFIX = '/game/'

# Turkish source page URL: (English slug, English title, seo_title, excerpt)
GAMES = {
    '/game/tr/bes-harf/': ('five-letters', 'Five Letters', 'Five Letters · Free Daily Word Guessing Game',
        "Guess the five-letter English word in six tries; colours show right and misplaced letters. A new daily puzzle, free play mode and a shareable result."),
    '/game/tr/alti-harf/': ('six-letters', 'Six Letters', 'Six Letters · Daily 6-Letter Word Guessing Game',
        "A harder word puzzle: guess the six-letter English word in six tries with an on-screen keyboard. Daily puzzle, free play and separate streaks."),
    '/game/tr/bir-kelime/': ('one-word', 'One Word', 'One Word · Word Building Game with Seven Letters',
        "Build as many English words as you can from seven letters in five rounds of 30 seconds. Longer words score more; your best score is kept."),
    '/game/tr/kelime-petegi/': ('spell-bee', 'Spell Bee', 'Spell Bee · Free Seven-Letter Word Puzzle',
        "Make English words from seven letters, always using the centre one. 30 hives, five levels, saved progress and a best score for each hive."),
    '/game/tr/adam-asmaca/': ('hangman', 'Hangman', 'Hangman · Word Guessing Game with English Words',
        "Find the hidden word letter by letter before six misses, with an on-screen keyboard, keyboard play and a streak of solved words. English words."),
    '/game/tr/harf-avi/': ('boggle', 'Boggle', 'Boggle · Free Online 4×4 Word Search Game',
        "Find English words on a 4×4 letter grid in three minutes by joining neighbouring letters. Afterwards, see the words you missed and where they were."),
    '/game/tr/tema-avi/': ('strands', 'Strands', 'Strands · Themed Daily Word Search',
        "Find five hidden English words on one theme by joining neighbouring letters; hints help when you are stuck. A new daily grid and free play mode."),
    '/game/tr/kaydirmali-bulmaca/': ('sliding-puzzle', 'Sliding Puzzle', 'Sliding Puzzle · Play the 15 Puzzle Online',
        "Classic 15 puzzle: slide wooden tiles or pieces of a seaside picture into order on a 3×3, 4×4 or 5×5 board, whole rows at once. Best times and moves kept."),
    '/game/tr/dilek-tut/': ('make-a-wish', 'Make a Wish', 'Make a Wish · Solitaire Card Game for Wishes',
        "Make a wish and turn the cards: if all 52 of them reach the ace and king piles, it will come true. Play them yourself or let the computer do it."),
    '/game/tr/amiral-batti/': ('battleship', 'Battleship', 'Battleship · Free Online Game Against the Computer',
        "Place your fleet, rotate or move ships, then sink the computer's hidden ships before it sinks yours. Play on a phone or a computer, no sign-up."),
    '/game/tr/floppy-kus/': ('floppy-bird', 'Floppy Bird', 'Floppy Bird · Tap to Fly Through the Pipes',
        "Tap or press Space to fly a little kingfisher through clay pipes. The sun sets as you score, and there are medals at 5, 15, 30 and 50 points."),
    '/game/tr/milyoner/': ('millionaire', 'Millionaire', 'Millionaire · Online Trivia Quiz Game',
        "Answer 10 questions from easy to hard for the top prize, with 50:50, ask the audience and phone a friend lifelines. Safe levels keep winnings."),
    '/game/tr/pixar-renk-milyoneri/': ('pixar-color-millionaire', 'Pixar Color Millionaire',
        'Pixar Color Millionaire · Guess Pixar Films from Their Colors',
        "Name 15 Pixar films from their colours alone, shown on a cinema screen. 20 seconds a question, three lifelines, two safe steps and a saved record."),
    '/game/tr/emoji-quiz/': ('emoji-quiz', 'Emoji Quiz', 'Emoji Quiz · Guess Films and Countries from Emojis',
        "Guess the film, country or food from emoji clues before the 15-second clock runs out. 15 questions per round, keys 1–4 to answer."),
    '/game/tr/turkiye-cografya-quiz/': ('turkiye-geography-quiz', 'Türkiye Geography Quiz',
        'Türkiye Geography Quiz · Provinces, Regions, Mountains and Rivers',
        "A quiz of more than 200 questions on the provinces, regions, mountains, rivers, lakes and history of Türkiye: 20 seconds each, with a record for every category."),
}


def en_url(tr_url):
    return PREFIX + GAMES[tr_url][0] + '/' if tr_url in GAMES else None



# The copies' former address (/game/en/<English slug>/ until 2026-12): the copy redirects from it.
OLD_PREFIX = '/game/en/'


def old_en_url(tr_url):
    return OLD_PREFIX + GAMES[tr_url][0] + '/' if tr_url in GAMES else None
