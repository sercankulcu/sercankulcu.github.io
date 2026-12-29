# -*- coding: utf-8 -*-
"""Ders sayfasinin resmi: kod penceresi ve ciktisi. images/teaching/*.webp ve images/og/*.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = lambda n, b=False: ImageFont.truetype('C:/Windows/Fonts/consola%s.ttf' % ('b' if b else ''), n)
KOD = [[('for ', 'k'), ('i ', 'n'), ('in ', 'k'), ('range(', 'n'), ('1', 's'), (', ', 'n'), ('6', 's'), ('):', 'n')],
       [('    print(', 'n'), ('"*"', 't'), (' * i)', 'n')]]
RENK = dict(k='#7cc7ff', n='#eef2f6', s='#ffcf70', t='#a6e08c')


def ciz(W, H, yazi, kenar):
    im = Image.new('RGB', (W, H), '#23506e'); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=(int(38 + 20 * t), int(92 - 26 * t), int(124 - 22 * t)))
    x0, y0, x1, y1 = kenar, kenar, W - kenar, H - kenar
    d.rounded_rectangle((x0 + 8, y0 + 12, x1 + 8, y1 + 12), 22, fill='#183a50')
    d.rounded_rectangle((x0, y0, x1, y1), 22, fill='#1b2530')
    d.rounded_rectangle((x0, y0, x1, y0 + 56), 22, fill='#2c3a48'); d.rectangle((x0, y0 + 34, x1, y0 + 56), fill='#2c3a48')
    for i, c in enumerate(('#ee6a5f', '#f5bd4f', '#61c454')):
        d.ellipse((x0 + 24 + i * 32, y0 + 19, x0 + 42 + i * 32, y0 + 37), fill=c)
    f, sat = F(yazi), int(yazi * 1.35); y = y0 + 56 + yazi // 2
    for s in KOD:
        x = x0 + yazi
        for t, r in s:
            d.text((x, y), t, font=f, fill=RENK[r]); x += d.textlength(t, font=f)
        y += sat
    y += yazi // 3; d.line((x0 + yazi, y, x1 - yazi, y), fill='#43566a', width=3); y += yazi // 2
    for i in range(1, 6):
        d.text((x0 + yazi, y), '*' * i, font=F(yazi, True), fill='#ffcf70'); y += int(yazi * .72)
    return im


a = ciz(800, 600, 48, 44)
a.save(os.path.join(REPO, 'images/teaching/teaching-programming-with-python.webp'), quality=86)
a.resize((400, 300), Image.LANCZOS).save(os.path.join(REPO, 'images/teaching/teaching-programming-with-python-thumb.webp'), quality=86)
ciz(1200, 630, 54, 44).save(os.path.join(REPO, 'images/og/programming-with-python.jpg'), quality=88)
