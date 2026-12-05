# -*- coding: utf-8 -*-
"""Anlatim metni icin hizli denetim: uslup bayraklari, uzunluk aykirilari, son slayt, ornek okuma.

    python tools/video/anlatim_denetle.py 02
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
arg = sys.argv[1]
pre, nn = (arg.split(':')[0] + '_ch', arg.split(':')[1]) if ':' in arg else ('ds_ch', arg)
nn = nn.zfill(2) if nn.isdigit() else nn
cfg = json.load(open(os.path.join(HERE, pre + nn + '.json'), encoding='utf-8'))
segs = cfg['segments']
RHET = r'harika|ilginç|sihir|büyüleyici|muhteşem|şaşırtıcı|dikkat çekici|inanılmaz|müthiş|mükemmel bir|aslında çok|hadi |haydi|!|unutmayın ki|sakın'
flags = []
for s in segs:
    for k, t in enumerate([s['text']] if 'text' in s else s['steps']):
        tag = '%d' % s['slide'] + ('.%d' % (k + 1) if 'steps' in s else '')
        w = len(t.split())
        if re.search(RHET, t, re.I):
            flags.append((tag, 'uslup', re.search(RHET, t, re.I).group(0), t))
        if 'steps' in s and k > 0 and w > 45:
            flags.append((tag, 'uzun adim %d kelime' % w, '', t[:160]))
        if 'text' in s and w > 170:
            flags.append((tag, 'uzun slayt %d kelime' % w, '', t[:120]))
        if w < 3:
            flags.append((tag, 'cok kisa', '', t))
        if re.search(r'\bheap\b', t, re.I) is None and re.search(r'yığın(ı|da|a|ın)? \(heap|yığın bellek', t, re.I):
            flags.append((tag, 'heap/yigin', '', t[:160]))
        if re.search(r'\b(the|and|of|is|are|this)\b', t):
            flags.append((tag, 'ingilizce?', '', t[:160]))
if pre == 'agt_ch':
    TERM = r'oyun teorisi|teorisi|ihale|karma strateji|en iyi yanıt|en iyi cevap|anarşi(nin)? (maliyeti|fiyatı)|itiraf|doğruluk|getiri matrisi|ödül matrisi'
    for s in segs:
        for k, t in enumerate([s['text']] if 'text' in s else s['steps']):
            mo = re.search(TERM, t, re.I)
            if mo:
                flags.append(('%d.%d' % (s['slide'], k + 1), 'terim', mo.group(0), t[:150]))
for f in flags:
    print('[%s] %s %s :: %s' % f)
print('--- son slayt:', segs[-1].get('text', ''))
deck = open(os.path.join(os.path.dirname(os.path.dirname(HERE)), cfg['deck']), encoding='utf-8').read()
plain = re.sub(r'<[^>]+>', ' ', deck.split('data-title')[-1])
nxt = re.search(r'Sonraki (?:sunum|bölüm)\s*:?\s*(Bölüm \d+[^·\n]*)', plain)
print('--- sunumdaki sonraki:', nxt.group(1).strip() if nxt else 'yok')
print('--- ornek: slayt 2:', (segs[1].get('text') or ' | '.join(segs[1]['steps']))[:400])
mid = [s for s in segs if 'steps' in s]
if mid:
    s = mid[len(mid) // 2]
    print('--- ornek adimli slayt %d:' % s['slide'])
    for k, t in enumerate(s['steps'][:6]):
        print('   %d %s' % (k + 1, t))
