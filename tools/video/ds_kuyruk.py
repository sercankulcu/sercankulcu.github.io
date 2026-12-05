# -*- coding: utf-8 -*-
"""Onaylanan bolumleri sirayla uretir. Onay: tools/video/build/onay.txt dosyasina bolum numarasi satiri.
Biten bolum bitti.txt'ye yazilir. onay.txt'de 'SON' satiri varsa ve bekleyen yoksa cikar."""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, 'build')
ONAY, BITTI = os.path.join(B, 'onay.txt'), os.path.join(B, 'bitti.txt')


def lines(p):
    return [l.strip() for l in open(p, encoding='utf-8')] if os.path.exists(p) else []


while True:
    done = set(l.split()[0] for l in lines(BITTI) if l)
    todo = [n for n in lines(ONAY) if n and n != 'SON' and n not in done]
    if not todo:
        if 'SON' in lines(ONAY):
            break
        time.sleep(30)
        continue
    nn = todo[0]
    t0 = time.time()
    r = subprocess.run([sys.executable, '-u', os.path.join(HERE, 'ds_bolum.py'), nn],
                       stdout=open(os.path.join(B, 'log_%s.txt' % nn.replace(':', '_')), 'w', encoding='utf-8'), stderr=subprocess.STDOUT)
    status = 'tamam' if r.returncode == 0 else 'HATA %d' % r.returncode
    with open(BITTI, 'a', encoding='utf-8') as fh:
        fh.write('%s %s %.0f dk\n' % (nn, status, (time.time() - t0) / 60))
    print(nn, status, flush=True)
    time.sleep(120)                                     # bolumler arasi soguma (uzun tam yukte bilgisayar donuyor)
