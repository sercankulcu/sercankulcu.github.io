# -*- coding: utf-8 -*-
"""One bit per word of english-words.json: is it a common word? (One Word, English page)

    python tools/make_english_common.py <folder of an unpacked SCOWL release>

Run after tools/make_english_words.py. At the end of a round One Word shows the longest word in the
letters; among words of that length it takes a common one if this file says there is one.
Writes game/assets/words/english-common.json:
  words, letters   size of the list the bits belong to; the page ignores the bits if it differs
  bits             base64, lowest bit first, one bit for each word of 2-7 letters in list order,
                   set for SCOWL levels 10-35
"""
import base64, io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_english_words import levels

FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game', 'assets', 'words')


def main(src):
    level = levels(src)
    words = json.load(io.open(os.path.join(FOLDER, 'english-words.json'), encoding='utf-8'))['words']
    short = [w for w in words if 2 <= len(w) <= 7]
    bits = bytearray((len(short) + 7) // 8)
    for i, w in enumerate(short):
        if level.get(w, 99) <= 35:
            bits[i >> 3] |= 1 << (i & 7)
    out = {'words': len(words), 'letters': sum(map(len, words)), 'bits': base64.b64encode(bytes(bits)).decode()}
    io.open(os.path.join(FOLDER, 'english-common.json'), 'w', encoding='utf-8', newline='\n').write(
        json.dumps(out, separators=(',', ':')))
    print(len(short), 'words,', sum(bin(b).count('1') for b in bits), 'common')


if __name__ == '__main__':
    main(sys.argv[1])
