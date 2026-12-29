# -*- coding: utf-8 -*-
"""Ders sayfasinin resmi: liste, yigin ve agac. images/teaching/*.webp ve images/og/*.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = lambda n: ImageFont.truetype('C:/Windows/Fonts/consolab.ttf', n)
MAVI, SARI, KOYU, YAZI = '#3f7fb5', '#ffcf4d', '#1b2530', '#eef2f6'


def ciz(W, H):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=(int(24 + 16 * t), int(58 + 26 * t), int(84 + 34 * t)))

    def kutu(x, y, w, h, s, renk=MAVI, r=12, yazi=YAZI):
        d.rounded_rectangle((x + 5, y + 7, x + w + 5, y + h + 7), r, fill='#142c3e')
        d.rounded_rectangle((x, y, x + w, y + h), r, fill=renk)
        d.text((x + w / 2, y + h / 2), s, font=F(int(h * .5)), fill=yazi, anchor='mm')
    m = (W - 700) // 2
    # liste
    b = 74; x0, y0 = m + 62, 62
    d.text((x0 - 14, y0 + b / 2), '[', font=F(96), fill=SARI, anchor='rm')
    for i, s in enumerate(('7', '3', '9', '1', '5', '8', '2')):
        kutu(x0 + i * (b + 8), y0, b, b, s, SARI if i == 2 else MAVI, yazi=KOYU if i == 2 else YAZI)
    d.text((x0 + 7 * (b + 8) + 6, y0 + b / 2), ']', font=F(96), fill=SARI, anchor='lm')
    # yigin
    alt = H - 62; x = m + 40
    d.line((x - 16, alt - 290, x - 16, alt, x + 156, alt, x + 156, alt - 290), fill=YAZI, width=6, joint='curve')
    for i, s in enumerate(('10', '15', '20')):
        kutu(x, alt - 78 - i * 80, 140, 66, s, SARI if i == 2 else MAVI, yazi=KOYU if i == 2 else YAZI)
    # agac
    r = 38; ax = m + 480
    D = {8: (ax, 236), 3: (ax - 116, 344), 10: (ax + 116, 344), 1: (ax - 176, 452), 6: (ax - 58, 452), 14: (ax + 176, 452)}
    kay = (alt - r) - 452
    D = {k: (x, y + kay * (y - 236) / 216) for k, (x, y) in D.items()}
    for p, c in ((8, 3), (8, 10), (3, 1), (3, 6), (10, 14)):
        d.line((*D[p], *D[c]), fill=YAZI, width=6)
    for k, (x, y) in D.items():
        kutu(x - r, y - r, 2 * r, 2 * r, str(k), SARI if k == 6 else MAVI, r, KOYU if k == 6 else YAZI)
    return im


a = ciz(800, 600)
a.save(os.path.join(REPO, 'images/teaching/teaching-data-structures-with-python.webp'), quality=86)
a.resize((400, 300), Image.LANCZOS).save(os.path.join(REPO, 'images/teaching/teaching-data-structures-with-python-thumb.webp'), quality=86)
ciz(1200, 630).save(os.path.join(REPO, 'images/og/data-structures-with-python.jpg'), quality=88)
