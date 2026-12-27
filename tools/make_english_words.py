# -*- coding: utf-8 -*-
"""English word list shared by the English pages of Boggle, One Word and Spell Bee.

    python tools/make_english_words.py <folder of an unpacked SCOWL release>

Source: SCOWL 2020.12.07 (http://wordlist.aspell.net/), whose licence is copied to
game/assets/words/ENGLISH-WORDS-LICENSE.txt. SCOWL sorts words by how common they are (10 = most
common, 95 = everything). Taken: 3-6 letters up to level 70, 7-9 letters up to level 60, American
and British spellings, and the two-letter words below. Left out: names, abbreviations, words
without a vowel, and crude or insulting words.
The Turkish lists in the same folder are not touched. Five and Six Letters have their own files.
"""
import io, json, os, re, sys

TWO = '''ad ah am an as at ax be by do eh em ex go ha he hi ho id if in is it la lo ma me mi mu my no of oh
om on or ow ox pa pi re so ti to uh um up us we ye yo'''.split()
NO_VOWEL = {'brr', 'hmm', 'nth', 'shh', 'tsk', 'psst'}
CRUDE = re.compile(r'''^(arse(s|d|hole.*)?|ass(es|hole.*)?|bastard.*|bitch.*|bollock.*|boner.*|boob(s|y|ies)?|bugger.*|bullshit.*
|chink(s|y)?|clit.*|cocks?|cocksuck.*|coon(s)?|crap(s|py|ped|pier|ping)?|cum(s|ming)?|cunt.*|dago(s|es)?|dick(s|head.*)?|dildo.*|dyke(s)?
|fag(s|got.*)?|fart(s|ed|ing)?|fuck.*|gook(s)?|horny|hooker(s)?|horseshit|jizz|kike(s)?|knocker(s)?|masturbat.*|negro(es|s)?|negress.*|nigg(er|a).*|nympho.*
|orgasm.*|orgy|orgies|paki.*|penis.*|penile|piss.*|poof(s|ter.*)?|porn.*|prick(s)?|prostitut.*|pussy|pussies|queer(s)?|rape(s|d)?|raping|rapist.*
|rectum.*|retard(s|ed)?|scrot.*|semen|sex(es|ed|y|ier|iest|ual.*|ing|ily)?|shit.*|slag(s)?|slut.*|smut.*|spastic.*|spic(s|k|ks)?|sperm.*|squaw(s)?|tit(s|ties|ty)?
|tranny.*|turd.*|twat.*|vagina.*|vulva.*|wank.*|whore.*|wog(s)?|wop(s)?|abo(s)?|yid(s)?|anus(es)?|anal(ly)?|erotic.*|incest.*|molest.*)$'''.replace('\n', ''))


def levels(src):
    out = {}
    for level in (10, 20, 35, 40, 50, 55, 60, 70, 80):
        for kind in ('english', 'american', 'british'):
            path = os.path.join(src, 'final', '%s-words.%d' % (kind, level))
            if not os.path.exists(path):
                continue
            for w in io.open(path, encoding='latin-1').read().split():
                if re.match(r'^[a-z]+$', w):
                    out.setdefault(w, level)
    return out


def clean(w):
    return not CRUDE.match(w) and (re.search('[aeiouy]', w) or w in NO_VOWEL)


def main(src):
    repo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game', 'assets', 'words')
    words = [w for w, l in levels(src).items()
             if 3 <= len(w) <= 9 and l <= (70 if len(w) <= 6 else 60) and clean(w)]
    words = sorted(set(words) | set(TWO))
    io.open(os.path.join(repo, 'english-words.json'), 'w', encoding='utf-8', newline='\n').write(
        json.dumps({'words': words}, separators=(',', ':')))
    text = io.open(os.path.join(src, 'Copyright'), encoding='latin-1').read()
    io.open(os.path.join(repo, 'ENGLISH-WORDS-LICENSE.txt'), 'w', encoding='utf-8', newline='\n').write(
        'The English word lists in this folder (english-words.json, english-common.json,\n'
        'words-five-letters-en.json and words-six-letters-en.json) are derived from SCOWL, http://wordlist.aspell.net/.\n'
        'Its copyright and permission notices follow.\n\n' + text.replace('\r\n', '\n'))
    print(len(words), 'words')


if __name__ == '__main__':
    main(sys.argv[1])
