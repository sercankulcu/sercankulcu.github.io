# -*- coding: utf-8 -*-
"""Ders sayfasinin resmi: siralama cubuklari ve en kisa yol cizgesi. images/teaching/*.webp ve images/og/*.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = lambda n: ImageFont.truetype('C:/Windows/Fonts/consolab.ttf', n)
MAVI, SARI, KOYU, YAZI, GOLGE = '#3f7fb5', '#ffcf4d', '#1b2530', '#eef2f6', '#142c3e'


def ciz(W, H):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=(int(24 + 16 * t), int(58 + 26 * t), int(84 + 34 * t)))
    m = (W - 720) // 2
    # siralama: ilk dort cubuk yerinde
    alt = 236; g = 54
    for i, v in enumerate((2, 3, 5, 6, 9, 4, 8, 7)):
        x = m + 82 + i * (g + 16); h = v * 18
        d.rounded_rectangle((x + 5, alt - h + 6, x + g + 5, alt + 6), 8, fill=GOLGE)
        d.rounded_rectangle((x, alt - h, x + g, alt), 8, fill=SARI if i < 4 else MAVI)
        d.text((x + g / 2, alt - 18), str(v), font=F(24), fill=KOYU if i < 4 else YAZI, anchor='mm')
    d.line((m + 62, alt + 2, m + 658, alt + 2), fill=YAZI, width=5)
    # cizge: A-C-B-D-F en kisa yol
    k = H - 600
    D = {'A': (m + 80, 430 + k), 'B': (m + 270, 330 + k), 'C': (m + 270, 530 + k), 'D': (m + 460, 330 + k), 'E': (m + 460, 530 + k), 'F': (m + 640, 430 + k)}
    yol = [('A', 'C'), ('C', 'B'), ('B', 'D'), ('D', 'F')]
    K = [('A', 'B', 7), ('A', 'C', 2), ('C', 'B', 3), ('B', 'D', 1), ('C', 'E', 8), ('D', 'E', 5), ('D', 'F', 4), ('E', 'F', 6)]
    for a, b, w in K:
        s = (a, b) in yol
        d.line((*D[a], *D[b]), fill=SARI if s else YAZI, width=11 if s else 5)
    for a, b, w in K:
        x, y = (D[a][0] + D[b][0]) / 2, (D[a][1] + D[b][1]) / 2
        d.ellipse((x - 19, y - 19, x + 19, y + 19), fill='#1f4a68'); d.text((x, y), str(w), font=F(26), fill=YAZI, anchor='mm')
    r = 36
    for n, (x, y) in D.items():
        s = n in 'ACBDF'
        d.ellipse((x - r + 4, y - r + 6, x + r + 4, y + r + 6), fill=GOLGE); d.ellipse((x - r, y - r, x + r, y + r), fill=SARI if s else MAVI)
        d.text((x, y), n, font=F(36), fill=KOYU if s else YAZI, anchor='mm')
    return im


a = ciz(800, 600)
a.save(os.path.join(REPO, 'images/teaching/teaching-algorithms-with-python.webp'), quality=86)
a.resize((400, 300), Image.LANCZOS).save(os.path.join(REPO, 'images/teaching/teaching-algorithms-with-python-thumb.webp'), quality=86)
ciz(1200, 630).save(os.path.join(REPO, 'images/og/algorithms-with-python.jpg'), quality=88)
