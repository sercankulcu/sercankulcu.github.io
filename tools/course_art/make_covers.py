# -*- coding: utf-8 -*-
"""Uc Python dersinin kapagi: images/teaching/teaching-*-with-python(.webp, -thumb.webp) ve images/og/*.jpg

  python tools/course_art/make_covers.py [programming data-structures algorithms]
"""
import os
import sys

import numpy as np
from PIL import Image

from kit import C, INK, Art, curve, goo, oval, poly, tube

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def leaf(a, x, y, n, ang, c='green'):
    p = np.array([(0, 0), (.3, -.2), (.7, -.2), (1, 0), (.7, .16), (.3, .17)]) * n; k, s = np.cos(ang), np.sin(ang)
    a.shape(poly(np.c_[x + p[:, 0] * k - p[:, 1] * s, y + p[:, 0] * s + p[:, 1] * k], True), c, r=6, ink=1.2)
    a.line([(x, y), (x + n * .85 * k, y + n * .85 * s)], 1)


def programming():
    a = Art()
    a.puddle([(40, 560), (200, 538), (420, 552), (640, 536), (770, 558), (640, 588), (330, 592), (120, 586)])
    # eriyen masa
    m = np.maximum.reduce([poly([(30, 418), (200, 396), (420, 402), (620, 392), (775, 414), (768, 446), (560, 456), (300, 454), (60, 450)], True),
                           tube([(120, 440), (128, 500), (104, 566)], 46, 30), tube([(400, 446), (392, 480), (396, 508)], 26, 12), tube([(676, 440), (668, 500), (694, 566)], 48, 30),
                           tube([(250, 446), (250, 486)], 16, 9), tube([(560, 446), (556, 478)], 20, 10), oval(100, 566, 36, 10), oval(698, 566, 38, 10)])
    a.shape(goo(m, 7), r=20)
    # dizustu: ekran ve klavye
    a.shape(goo(poly([(88, 164), (372, 128), (396, 352), (124, 376)]), 5), r=9, shadow=5)
    e = poly([(106, 182), (357, 150), (378, 338), (138, 360)]); a.put(e, a.tone('blue', .5 + .04 * a.grain)); a.ink(e, 1.3)
    ux, uy = np.array([.992, -.126]), np.array([.13, .99])
    for i, (g, n, c) in enumerate(((0, 86, 'red'), (26, 118, 'white'), (52, 74, 'green'), (52, 104, 'white'), (26, 60, 'purple'), (0, 96, 'green'))):
        p = np.array([130, 208]) + ux * g + uy * i * 24; a.put(tube([p, p + ux * n], 9, 9, False), C[c] if c != 'purple' else C['lilac'])
    a.shape(goo(poly([(124, 372), (398, 350), (452, 404), (150, 428)]), 4), r=7, shadow=4)
    for r in range(4):
        for c in range(11):
            p = np.array([150 + r * 6 + c * 22.5, 379 - c * 1.8 + r * 10.4]); q = poly([p, p + (17, -1.4), p + (19.5, 5.4), p + (2.5, 6.8)]); a.put(q, a.tone('lilac', .75)); a.ink(q, .7, .7)
    # kalem
    x = 590
    k = poly([(x - 27, 118), (x + 27, 118), (x + 27, 404), (x - 27, 404)]); a.shape(k, 'red', r=27, soft=2, shadow=5)
    for o in (-10, 10): a.line([(x + o, 120), (x + o, 402)], 1.1, alpha=.55, smooth=False)
    u = poly([(x - 27, 119), (x - 17, 112), (x - 9, 120), (x, 112), (x + 9, 120), (x + 17, 112), (x + 27, 119), (x + 3, 44), (x - 3, 44)]); a.shape(u, 'cream', r=20)
    a.shape(poly([(x - 9, 66), (x + 9, 66), (x + 2, 38), (x - 2, 38)]), 'dark', r=8)
    a.shape(poly([(x - 28, 386), (x + 28, 386), (x + 28, 404), (x - 28, 404)]), r=10); a.shape(goo(poly([(x - 28, 402), (x + 28, 402), (x + 26, 428), (x - 26, 428)]), 5), 'lilac', r=14)
    for i, w in enumerate((46, 32, 19)): a.line(np.c_[300 + w * np.cos(np.linspace(0, 6.3, 40)), 262 + w * .62 * np.sin(np.linspace(0, 6.3, 40))], 1.6, 'white', .9)
    # piton: ekrandan cikar, kaleme dolanir
    P = [(300, 262), (352, 300), (410, 344), (480, 372), (560, 376), (634, 356), (652, 322), (600, 298), (540, 286), (524, 256), (568, 234), (632, 220), (652, 188), (600, 164), (540, 152), (510, 118), (474, 92), (430, 92)]
    # arkada kalan iki parca kalemin altinda: once hepsi, sonra kalemin o dilimi
    q, ang = a.snake(P, 42, z=lambda p, t: t, step=58)
    for y0, y1 in ((270, 322), (134, 190)):
        g = poly([(x - 27, y0), (x + 27, y0), (x + 27, y1), (x - 27, y1)]); b = Art.__new__(Art); b.rgb, b.a, b.grain = a.rgb.copy(), a.a.copy(), a.grain; b.shape(k, 'red', r=27, soft=2, ink=1.5)
        for o in (-10, 10): b.line([(x + o, 120), (x + o, 402)], 1.1, alpha=.55, smooth=False)
        a.rgb = np.where(g[..., None] > .5, b.rgb, a.rgb)
    a.head(q, ang, 74, flip=-1)
    # bitki ve kucuk disli yerine kup
    for d in ((716, 392, 44, -1.9), (718, 392, 50, -1.2), (720, 394, 40, -.55), (714, 394, 38, -2.6)): leaf(a, *d)
    a.shape(goo(poly([(692, 386), (746, 386), (738, 424), (700, 424)]), 4), 'purple', r=12)
    return a.image()


def data_structures():
    a = Art()
    a.puddle([(30, 566), (240, 548), (480, 560), (700, 546), (785, 566), (620, 592), (260, 594), (90, 588)])
    # raf ve ikili agac tek porselen govde
    m = np.maximum.reduce([poly([(30, 480), (220, 472), (460, 478), (700, 468), (768, 476), (758, 500), (560, 514), (250, 516), (40, 504)], True),
                           tube([(752, 488), (776, 482), (782, 464), (770, 456)], 22, 9), tube([(44, 490), (24, 484), (18, 466), (30, 458)], 22, 9),
                           tube([(612, 490), (596, 530), (520, 560), (440, 576)], 84, 16), tube([(612, 490), (636, 536), (700, 566), (764, 570)], 84, 14), tube([(608, 500), (604, 540), (592, 572)], 70, 22),
                           tube([(180, 506), (188, 540), (150, 574)], 44, 20), tube([(186, 510), (200, 546), (244, 574)], 40, 16), tube([(380, 510), (384, 540)], 20, 9),
                           tube([(612, 486), (604, 400), (566, 330), (548, 250)], 74, 26), tube([(612, 486), (560, 478), (500, 496)], 40, 16), tube([(612, 480), (690, 474), (740, 494)], 40, 14),
                           tube([(560, 300), (500, 262), (452, 236)], 22, 13), tube([(552, 262), (606, 236), (656, 232)], 22, 13), tube([(548, 250), (550, 160), (552, 110)], 18, 12),
                           tube([(470, 246), (430, 290), (412, 322)], 12, 9), tube([(462, 242), (484, 290), (492, 322)], 12, 9), tube([(648, 232), (630, 280), (626, 318)], 12, 9), tube([(650, 232), (694, 270), (712, 312)], 12, 9),
                           ])
    a.shape(goo(m, 7), r=20)
    for x, y, r, c in ((552, 92, 30, 'purple'), (450, 226, 24, 'blue'), (660, 222, 24, 'red'), (410, 328, 19, 'green'), (494, 328, 19, 'purple'), (626, 324, 19, 'green'), (714, 318, 19, 'blue')): a.ball(x, y, r, c, 3)
    leaf(a, 590, 388, 46, -.5); leaf(a, 602, 420, 40, -2.7)
    # uc kutu: bagli liste, piton icinden gecer
    B = [(330, 'red'), (468, 'green'), (642, 'blue')]
    P = [(772, 452), (736, 440), (690, 452), (600, 440), (560, 452), (500, 446), (430, 440), (390, 452), (340, 448), (280, 446), (230, 462), (0, 0)]
    # ust uste halkalar: yigin
    cx, cy, rx, ry = 146, 428, 92, 43; t = np.linspace(.12 * np.pi, 6.9 * np.pi, 68)
    coil = np.c_[cx - rx * (1 - .012 * t) * np.sin(t - .25 * np.pi), cy + ry * np.cos(t - .25 * np.pi) - np.maximum(t - 1, 0) / (2 * np.pi) * 45]
    yk = coil[-1][1]; neck = np.array([(cx + 34, yk - 12), (cx + 62, yk - 38), (cx + 66, yk - 74), (cx + 84, yk - 106), (cx + 122, yk - 118)])
    full = np.vstack([P[:-1], coil, neck])
    nP = len(P) - 1; tt = np.r_[np.full(nP, -9.0), t, np.full(len(neck), 99.0)]

    # derinlik: halkada kat ve on/arka; kutularin arkasi ayri
    q = curve(full, 60); T = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; T /= T[-1]
    ti = np.interp(np.arange(len(q)) / 60, np.arange(len(tt)), tt); zq = np.where(ti > 30, 50 + ti, np.where(ti < 0, -1, ti / np.pi + 1.3 * np.cos(ti - .25 * np.pi)))
    e, ang = a.snake(full, 42, tail=.12, z=lambda p, u: np.interp(u, T, zq), step=60)
    for x, c in B:
        a.box(x, 408, 78, 70, 20, 16, 'white'); f = poly([(x + 9, 418), (x + 69, 418), (x + 69, 468), (x + 9, 468)]); a.put(f, a.tone(c, .55 + .04 * a.grain)); a.ink(f, 1.1); a.ball(x + 39, 443, 8, 'white')
    a.head(e, ang, 76, flip=1 if np.cos(ang) > 0 else -1)
    return a.image()


def algorithms():
    a = Art()
    a.puddle([(30, 566), (240, 548), (480, 560), (700, 546), (785, 566), (620, 592), (260, 594), (90, 588)])
    m = np.maximum.reduce([poly([(20, 500), (130, 484), (300, 494), (480, 484), (690, 478), (774, 498), (766, 526), (560, 534), (250, 536), (36, 528)], True)] +
                          [tube([(x, 520), (x + k, 548), (x + 2 * k, 578)], 46, 24) for x, k in ((70, -8), (250, 2), (500, -2), (726, 8))] + [oval(x, 580, 32, 8) for x in (56, 254, 496, 740)] +
                          [tube([(750, 508), (776, 502), (783, 484), (771, 476)], 22, 9), tube([(160, 524), (162, 552)], 14, 7), tube([(610, 524), (608, 558)], 16, 7)])
    a.shape(goo(m, 7), r=20)
    # cizge: beyaz yollar, mor en kisa yol
    N = dict(A=(70, 220), B=(178, 118), C=(190, 300), D=(322, 196), E=(420, 82))
    road = np.maximum.reduce([tube([N[u], ((N[u][0] + N[v][0]) / 2 + ox, (N[u][1] + N[v][1]) / 2 + oy), N[v]], 17) for u, v, ox, oy in (('A', 'B', -8, -12), ('A', 'C', -6, 12), ('B', 'D', 4, -12), ('C', 'D', 8, 14), ('B', 'E', 0, -26), ('D', 'E', 14, 6), ('B', 'C', 14, 0))] + [oval(*p, 33, 24) for p in N.values()] + [tube([(74, 236), (66, 300), (70, 336)], 17, 6), tube([(192, 318), (196, 372), (190, 404)], 18, 7), tube([(322, 212), (318, 244)], 14, 6)])
    a.shape(goo(road, 4), r=9)
    for u, v, ox, oy in (('A', 'C', -6, 12), ('C', 'D', 8, 14), ('D', 'E', 14, 6)):
        a.line([N[u], ((N[u][0] + N[v][0]) / 2 + ox, (N[u][1] + N[v][1]) / 2 + oy), N[v]], 7, 'purple', .95)
    for k, c in zip('ABCDE', ('red', 'white', 'blue', 'green', 'purple')): a.ball(N[k][0], N[k][1] - 8, 21, c, 3)
    # sirali kutular: basamaklar
    X = [236, 322, 408, 494, 580]; Y = [442, 398, 352, 304, 254]
    for x, y, c in zip(X, Y, ('green', 'blue', 'red', 'green', 'blue')): a.box(x, y, 70, 492 - y, 22, 17, c)
    # piton basamaklari cikar
    P = [(76, 476), (118, 452), (164, 474), (212, 468), (244, 424), (300, 416), (330, 380), (386, 372), (416, 334), (474, 325), (502, 286), (560, 277), (588, 236), (646, 226), (676, 190), (664, 146), (620, 122)]
    q, ang = a.snake(P, 38, tail=.22, step=52)
    a.head(q, ang, 70, flip=-1)
    # eriyen kronometre
    w = np.maximum(oval(712, 440, 44, 50, .2), tube([(736, 480), (742, 520), (738, 546)], 26, 11)); w = goo(w, 5)
    a.shape(tube([(722, 396), (726, 380)], 12, 12), 'purple', r=6); a.shape(w, 'purple', r=12, shadow=5); f = oval(715, 443, 33, 38, .2); a.shape(f, r=8, ink=1.2)
    for i in range(12):
        t = i * np.pi / 6; a.line([(715 + 26 * np.sin(t), 443 - 31 * np.cos(t)), (715 + 30 * np.sin(t), 443 - 35 * np.cos(t))], 1.4, smooth=False)
    a.line([(715, 443), (715, 420)], 2.2, 'red', 1, False); a.line([(715, 443), (730, 452)], 2.2, INK, 1, False)
    return a.image()


JOBS = {'programming': programming, 'data-structures': data_structures, 'algorithms': algorithms}
if __name__ == '__main__':
    for name in sys.argv[1:] or JOBS:
        im = JOBS[name](); p = os.path.join(ROOT, 'images', 'teaching', f'teaching-{name}-with-python')
        im.save(p + '.webp', quality=88); im.resize((400, 300), Image.LANCZOS).save(p + '-thumb.webp', quality=86)
        im.save(os.path.join(ROOT, 'tools', 'images', 'teaching_originals', os.path.basename(p) + '.webp'), quality=92)  # kitap kapagi
        og = Image.new('RGB', (1200, 630), 'white'); b = im.resize((800, 600), Image.LANCZOS); og.paste(b, (200, 15), b); og.save(os.path.join(ROOT, 'images', 'og', f'{name}-with-python.jpg'), quality=88)
        print(name, os.path.getsize(p + '.webp') // 1024, 'KB')
