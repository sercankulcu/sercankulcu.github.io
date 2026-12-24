# -*- coding: utf-8 -*-
"""Art sayfasindaki on ucagi cizer (art/<ad>.html icindeki `var JET = {...}` satiri).

Her ucak gercek olculeriyle (metre) parca parca kurulur: govde kesitlerden, kanat ve kuyruklar
duz levhalardan. Olculer Wikimedia Commons'taki kamu mali uc gorunus cizimlerinden okundu.
Parcalar yazilimla isiklandirilir (gunes, golge, panel cizgileri, boya, isaretler) ve kucuk bir piksel
gorseline indirilir. Turkiye'de ucmus olanlarin (F-4, F-5, F-16, F-104) yalniz kuyrugunda kucuk bir Turk bayragi vardir.
Eksenler: x burundan geriye, y sag kanat ucuna, z yukari.

    python tools/art_jets.py             sahnelerdeki JET satirini yazar (fark yoksa dokunmaz)
    python tools/art_jets.py --out DIR   ayrica buyuk ve kucuk onizleme PNG'leri birakir
"""
import io
import math
import os
import re
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
BIG = 4                                 # buyuk cizim, kucuk pikselin kac kati


# --- parcalar: her biri (ucgenler [n,3,3], normaller [n,3,3], malzeme) ---
def loft(st, mat, y0=0, n=2.2, m=28, cap=None, tail=None):
    """Kesitlerden govde. st: (x, yari en, alt z, ust z); n: 2 elips, buyudukce koselenir."""
    st = np.array(st, float)
    xs = np.unique(np.concatenate([np.linspace(a, b, max(2, int((b - a) / .22) + 1)) for a, b in zip(st[:-1, 0], st[1:, 0])]))
    t = np.linspace(0, 2 * np.pi, m, endpoint=False)
    out = []
    for i in (1, 2, 3):
        out.append(pchip(st[:, 0], st[:, i], xs))
    hw, lo, hi = out
    c, s = np.cos(t), np.sin(t)
    cy = np.sign(c) * np.abs(c) ** (2 / n)
    cz = np.sign(s) * np.abs(s) ** (2 / n)
    P = np.zeros((len(xs), m, 3))
    P[..., 0] = xs[:, None]
    P[..., 1] = y0 + hw[:, None] * cy
    P[..., 2] = ((lo + hi) / 2)[:, None] + ((hi - lo) / 2)[:, None] * cz
    dx = np.gradient(P, axis=0)
    dt = np.roll(P, -1, 1) - np.roll(P, 1, 1)
    N = np.cross(dt, dx)
    N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
    T, M = [], []
    for i in range(len(xs) - 1):
        for j in range(m):
            k = (j + 1) % m
            for q in (((i, j), (i + 1, j), (i + 1, k)), ((i, j), (i + 1, k), (i, k))):
                T.append([P[a] for a in q])
                M.append([N[a] for a in q])
    parts = [(np.array(T), np.array(M), mat)]
    for on, i, sgn in ((cap, 0, -1), (tail, -1, 1)):
        if on:
            c0 = P[i].mean(0)
            Tc = np.array([[c0, P[i][j], P[i][(j + 1) % m]] for j in range(m)])
            parts.append((Tc, np.tile([float(sgn), 0, 0], (m, 3, 1)), on))
    return parts


def pchip(x, y, q):
    """Asmayan duzgun egri (PCHIP)."""
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    m[0], m[-1] = d[0], d[-1]
    i = np.clip(np.searchsorted(x, q) - 1, 0, len(x) - 2)
    t = (q - x[i]) / h[i]
    return ((1 + 2 * t) * (1 - t) ** 2 * y[i] + t * (1 - t) ** 2 * h[i] * m[i] + t * t * (3 - 2 * t) * y[i + 1] + t * t * (t - 1) * h[i] * m[i + 1])


def ears(p):
    """Basit cokgeni ucgenlere ayirir."""
    p = [tuple(q) for q in p]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) < 0:
        p = p[::-1]
    out, idx = [], list(range(len(p)))
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(idx) > 3:
        for k in range(len(idx)):
            a, b, c = p[idx[k - 1]], p[idx[k]], p[idx[(k + 1) % len(idx)]]
            if cr(a, b, c) <= 1e-9:
                continue
            if any(cr(a, b, p[j]) >= 0 and cr(b, c, p[j]) >= 0 and cr(c, a, p[j]) >= 0 for j in idx if p[j] not in (a, b, c)):
                continue
            out.append((a, b, c))
            idx.pop(k)
            break
        else:
            break
    out.append(tuple(p[i] for i in idx))
    return out


def plate(poly, f, mat):
    """Levha: poly iki olcu duzlemde, f onu uzaya tasir."""
    T = np.array([[f(*q) for q in t] for t in ears(poly)], float)
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True)
    return [(T, np.repeat(n[:, None], 3, 1), mat)]


def wing(poly, z, dih=0, mat='wing', y0=None):
    """Iki yana kanat; dih derece, y0'dan sonra yukselir."""
    y0 = min(q[1] for q in poly) if y0 is None else y0
    k = math.tan(math.radians(dih))
    out = []
    for s in (1, -1):
        out += plate(poly, lambda x, y: (x, s * y, z + max(0, y - y0) * k), mat)
    return out


def fin(poly, z=0, y=0, cant=0, mat='fin'):
    """Dik kuyruk: poly (x, yukseklik). y verilirse iki yana konur, cant derece disa yatar."""
    c = math.radians(cant)
    out = []
    for s in ((1, -1) if y else (1,)):
        out += plate(poly, lambda x, h: (x, s * (y + h * math.sin(c)), z + h * math.cos(c)), mat)
    return out


def pipe(x0, x1, r0, r1, z, y=0, mat='nozzle'):
    out = []
    for s in ((1, -1) if y else (1,)):
        out += loft([(x0, r0, z - r0, z + r0), ((x0 + x1) / 2, r0 * 1.0, z - r0, z + r0), (x1, r1, z - r1, z + r1)], mat, s * y, 2, 24, tail='fire')
    return out


def pair(st, mat, y, n=3, **k):
    return loft(st, mat, y, n, **k) + loft(st, mat, -y, n, **k)


def rod(x0, x1, y, z, r, mat='store'):
    d = x1 - x0
    return pair([(x0, .01, z - .01, z + .01), (x0 + d * .16, r, z - r, z + r), (x0 + d * .8, r, z - r, z + r), (x1, r * .5, z - r * .5, z + r * .5)], mat, y, 2, m=12)


def turn(poly, deg, px, py):
    """Ok acisi degisen kanat: (px, py) mili cevresinde geriye doner."""
    a = math.radians(deg)
    return [(px + (x - px) * math.cos(a) + (y - py) * math.sin(a), py - (x - px) * math.sin(a) + (y - py) * math.cos(a)) for x, y in poly]


# --- on ucak ---
def f4():
    p = loft([(.1, .02, .44, .5), (1, .3, .22, .86), (1.9, .46, .15, 1.09), (3.1, .54, .15, 1.32), (4.7, .62, .22, 1.7), (5.6, .66, .22, 1.9), (7, .7, .22, 2.15),
              (9, .72, .22, 2.2), (12, .7, .25, 2.15), (14.1, .62, .6, 2.15), (15.5, .45, .9, 2.15), (17.5, .28, 1.05, 2.05), (19.1, .1, 1.5, 1.9)], 'body')
    p += pair([(6.05, .4, .5, 2.0), (6.7, .55, .35, 2.05), (9, .56, .3, 2.0), (12, .54, .28, 1.9), (14, .46, .3, 1.65), (15.2, .4, .4, 1.35)], 'body', .86, 3.2, cap='dark')
    p += pipe(15.1, 16.1, .42, .36, .86, .72)
    p += loft([(3.6, .2, 1.3, 1.42), (4.3, .42, 1.35, 1.95), (5.4, .45, 1.5, 2.27), (6.5, .44, 1.6, 2.32), (7.6, .36, 1.7, 2.3), (8.5, .15, 1.9, 2.2)], 'glass')
    p += wing([(7.58, 1.2), (10.89, 3.96), (10.77, 4.1), (14.12, 4.1), (13.5, 1.2)], .5)
    p += wing([(10.77, 4.1), (13.1, 5.79), (14.5, 5.8), (14.12, 4.1)], .5, 12)
    p += wing([(16.4, .25), (18.45, 2.49), (19.05, 2.5), (18.8, .25)], 1.75, -23, 'tail')
    p += fin([(14.15, 2.1), (15.93, 2.95), (17.8, 3.75), (19.15, 3.72), (19.05, 1.9)])
    return p


def f5():
    p = loft([(0, .02, .47, .55), (.6, .22, .4, .7), (1.9, .43, .3, .92), (3.7, .5, .22, 1.22), (5.2, .54, .2, 1.4), (7, .6, .17, 1.48), (9, .6, .15, 1.38), (11, .6, .15, 1.28),
              (12.8, .6, .2, 1.18), (13.7, .54, .38, 1.08)], 'body')
    p += pair([(5.95, .26, .5, 1.12), (6.6, .36, .32, 1.2), (8, .38, .26, 1.16), (11, .3, .25, 1.02), (13.5, .2, .42, .95)], 'body', .64, 3, cap='dark')
    p += pipe(13.6, 14.4, .28, .24, .73, .29)
    p += loft([(3.6, .2, 1.05, 1.15), (4.4, .36, 1.1, 1.55), (5.3, .38, 1.2, 1.8), (6.4, .3, 1.3, 1.76), (7.4, .12, 1.35, 1.52)], 'glass')
    p += wing([(6.3, .9), (7.74, 1.41), (9.12, 3.75), (10.12, 3.75), (10.3, .9)], .5)
    p += rod(7.75, 10.5, 3.85, .5, .1)
    p += wing([(12, .5), (13, 2.21), (13.45, 2.21), (13.6, .5)], .6, -4, 'tail')
    p += fin([(10.6, 1.2), (11.4, 1.75), (12.47, 3.25), (13.25, 3.25), (13.7, 1.1)])
    return p


def f14():
    p = loft([(0, .02, .8, .86), (1.5, .5, .5, 1.45), (3, .7, .4, 1.78), (4.6, .78, .5, 2.08), (5.8, .8, .65, 2.18), (8, .68, .95, 2.2), (10, .5, 1.2, 2.15), (13, .2, 1.4, 2.05)], 'body')
    p += loft([(6, 1.3, 1.5, 1.98), (8, 2.2, 1.45, 2.03), (10, 2.45, 1.4, 2.06), (13, 2.35, 1.35, 2.0), (15.5, 2.1, 1.3, 1.88), (18, 1.2, 1.35, 1.7), (19.1, .4, 1.4, 1.55)], 'body')
    p += pair([(5.95, .5, .75, 1.88), (8, .56, .68, 1.9), (13, .58, .55, 1.85), (16, .56, .58, 1.78), (17.9, .5, .72, 1.68)], 'body', 1.38, 5, cap='dark')
    p += pipe(17.8, 19, .5, .4, 1.2, 1.38)
    p += loft([(3.2, .24, 1.7, 1.84), (4, .43, 1.75, 2.42), (5, .47, 1.85, 2.66), (6.4, .42, 1.95, 2.62), (7.7, .2, 2.05, 2.35)], 'glass')
    p += wing([(6.3, 1.5), (9.3, 2.95), (11.6, 2.95), (13.7, 2.2), (13.7, 1.5)], 1.72, 0, 'glove')
    p += wing(turn([(9.4, 2.7), (10.73, 3.73), (12.8, 9.0), (13.2, 9.45), (13.95, 9.5), (14.1, 9.3), (13.85, 4.7), (13.7, 2.5)], 24, 10.9, 2.75), 1.7, 0, 'wing', 0)
    p += wing([(14.9, 2.0), (18.5, 5.1), (19.1, 4.72), (18.1, 2.0)], 1.4, -3, 'tail')
    p += fin([(14.9, 0), (17.7, 2.75), (18.8, 2.75), (18.5, .1)], 1.9, 1.5, 6)
    return p


def f15():
    p = loft([(0, .02, 1.05, 1.12), (.6, .32, .85, 1.4), (1.6, .52, .72, 1.75), (3.2, .67, .65, 2.05), (4.5, .75, .6, 2.15), (6, .78, .6, 2.2), (8, .8, .6, 2.35), (10, .8, .6, 2.27),
              (12, .6, .75, 2.02), (15.5, .35, .9, 1.92), (18.6, .1, 1.1, 1.4)], 'body')
    p += pair([(5.7, .44, .75, 2.02), (7.6, .48, .62, 2.0), (10, .5, .58, 1.98)], 'body', 1.12, 8, cap='dark')
    p += loft([(7, 1.4, 1.2, 1.95), (9.6, 1.85, .7, 1.98), (12, 1.85, .58, 1.95), (15.5, 1.65, .55, 1.85), (17.8, 1.38, .62, 1.75)], 'body', n=4.5)
    p += pipe(17.6, 18.95, .6, .46, 1.2, .7)
    p += loft([(3.6, .25, 1.9, 2.08), (4.5, .46, 1.95, 2.7), (6, .52, 2.05, 2.98), (7.3, .42, 2.15, 2.76), (8.6, .18, 2.2, 2.45)], 'glass')
    p += wing([(9.3, 1.5), (14.23, 6.4), (14.6, 6.52), (15.76, 5.83), (15.27, 3.96), (15.27, 1.5)], 1.72)
    p += wing([(16, 1.5), (18.7, 4.33), (18.99, 4.28), (19.43, 4.0), (19.43, 3.7), (19, 1.84), (18.2, 1.3)], 1.3, 0, 'tail')
    p += fin([(15.2, 0), (17.6, 3.05), (18.6, 3.15), (18.5, 0)], 1.75, 1.62, 1)
    return p


def f16():
    p = loft([(0, .02, 1.08, 1.14), (1, .29, .98, 1.4), (1.8, .46, .96, 1.66), (2.9, .58, .98, 1.9), (4.3, .64, .95, 2.1), (5.5, .72, .85, 2.2), (7, .78, .8, 2.2), (10, .72, .75, 2.16),
              (12, .64, .75, 2.1), (13.8, .56, .84, 1.96)], 'body')
    p += loft([(4.6, .7, 1.4, 1.8), (6.5, 1.1, 1.25, 1.88), (8, 1.25, 1.15, 1.93), (11, 1.15, 1.12, 1.88), (13, 1.0, 1.15, 1.75), (14.6, .75, 1.25, 1.55)], 'body')
    p += loft([(4.75, .52, .42, 1.02), (6, .55, .4, 1.1), (9, .55, .42, 1.15), (12, .48, .62, 1.15)], 'body', n=3.4, cap='dark')
    p += pipe(13.7, 15.05, .55, .42, 1.4)
    p += loft([(2.4, .16, 1.7, 1.78), (3.2, .4, 1.75, 2.3), (4.1, .46, 1.85, 2.66), (5.1, .42, 1.95, 2.62), (6.6, .16, 2.0, 2.28)], 'glass')
    p += wing([(3.1, .5), (5.5, 1.0), (7.3, 1.42), (7.95, 1.42), (10.2, 4.65), (11.22, 4.65), (11.25, .9)], 1.52)
    p += rod(8.4, 11.45, 4.75, 1.52, .09)
    p += wing([(12.4, .8), (14.14, 2.95), (14.81, 2.95), (15.05, 2.65), (15.05, .8)], 1.4, -8, 'tail')
    p += fin([(10.4, 2.05), (11.76, 2.6), (14.28, 4.85), (15.1, 4.85), (14.3, 2.6), (14.4, 1.9)])
    return p


def f18():
    p = loft([(0, .08, .8, .95), (.5, .36, .62, 1.15), (1.5, .52, .46, 1.45), (3.2, .56, .46, 1.78), (5, .64, .45, 1.95), (7, .72, .4, 2.12), (9, .66, .4, 2.0), (11, .55, .5, 1.9),
              (13, .45, .6, 1.7), (16, .3, .7, 1.35)], 'body')
    p += pair([(7.45, .34, .62, 1.42), (9, .4, .45, 1.5), (11, .42, .4, 1.5)], 'body', .92, 2.6, cap='dark')
    p += loft([(8, 1.1, .7, 1.6), (9.5, 1.3, .45, 1.64), (12, 1.28, .36, 1.6), (14.5, 1.1, .36, 1.5), (16.3, .92, .5, 1.36)], 'body', n=3.6)
    p += pipe(16.2, 17.1, .43, .34, .93, .47)
    p += loft([(3, .24, 1.6, 1.74), (4.2, .45, 1.7, 2.22), (5.4, .47, 1.8, 2.47), (6.4, .36, 1.9, 2.33), (7.3, .14, 2, 2.14)], 'glass')
    p += wing([(3.3, .5), (3.75, .86), (5.8, 1.05), (7.4, 1.36), (8.75, 1.38), (10.72, 5.55), (12.7, 5.55), (12.93, 1.0)], 1.66, -2)
    p += rod(9.7, 12.75, 5.65, 1.5, .1)
    p += wing([(14, .9), (16.2, 3.19), (16.9, 3.19), (17.07, 2.65), (16.3, .8)], 1.0, -2, 'tail')
    p += fin([(11.3, 0), (13.8, 2.3), (14.95, 2.3), (14.75, .1), (14.3, 0)], 1.5, .95, 20)
    return p


def f22():
    p = loft([(0, .02, 1.08, 1.14), (1.7, .6, .75, 1.55), (3.2, .82, .5, 1.8), (4.7, .92, .4, 1.98), (7, .85, .6, 2.12), (10, .7, .8, 2.05), (14, .5, .8, 1.8), (17, .25, .9, 1.45)], 'body', n=1.75)
    p += loft([(4.75, 1.86, .42, 1.62), (6, 1.98, .22, 1.72), (8.5, 2.1, .15, 1.82), (12, 2.1, .15, 1.78), (15.5, 1.85, .4, 1.68), (17.3, 1.15, .75, 1.48)], 'body', n=3.4, cap='dark')
    p += pair([(17.1, .5, .8, 1.45), (17.95, .46, .95, 1.3)], 'nozzle', .56, 8, tail='fire')
    p += loft([(2.8, .18, 1.6, 1.74), (3.9, .46, 1.72, 2.28), (5, .52, 1.85, 2.48), (6.3, .43, 1.92, 2.36), (7.8, .16, 2, 2.14)], 'gold')
    p += wing([(4.9, 1.8), (8.49, 2.23), (12.59, 6.8), (13.79, 6.8), (14.53, 6.03), (15.32, 3.4), (15.5, 1.8)], 1.2)
    p += wing([(14.8, 1.8), (15.7, 2.95), (17.1, 4.51), (18.39, 4.51), (18.92, 2.87), (17.46, 1.2)], 1.05, 0, 'tail')
    p += fin([(12.8, 0), (14.6, 2.95), (16.0, 2.95), (17.3, .5), (16.9, 0)], 1.55, 1.85, 27)
    return p


def f35():
    p = loft([(0, .02, 1.02, 1.08), (1.6, .55, .6, 1.6), (2.9, .85, .5, 1.9), (4.4, 1.05, .4, 2.05), (6.5, 1.1, .6, 2.22), (9, 1.05, .6, 2.27), (12, .8, .6, 2.02), (14.1, .6, .6, 1.7)], 'body', n=1.9)
    p += loft([(4.35, 1.62, .45, 1.74), (5.5, 1.68, .3, 1.84), (7.6, 1.72, .2, 1.93), (10, 1.7, .15, 1.95), (12.5, 1.35, .3, 1.8), (14, .8, .6, 1.6)], 'body', n=3, cap='dark')
    p += pipe(14, 15.25, .62, .46, 1.12)
    p += loft([(1.9, .18, 1.55, 1.68), (2.9, .45, 1.7, 2.3), (3.8, .54, 1.82, 2.47), (5, .47, 1.95, 2.44), (6.4, .18, 2.12, 2.27)], 'gold')
    p += wing([(6.9, 1.4), (7.7, 1.75), (10.7, 5.35), (11.65, 5.35), (12.5, 2.2), (12.6, 1.0)], 1.3)
    p += wing([(12.6, .8), (13.5, 2.2), (14.5, 3.6), (15.1, 3.65), (15.67, 1.05), (15.2, .8)], 1.1, 0, 'tail')
    p += fin([(11.4, 0), (13.65, 2.4), (14.9, 2.4), (14.3, 0)], 1.65, 1.3, 20)
    return p


def f104():
    p = loft([(-1.0, .015, .75, .78), (0, .03, .72, .8), (1, .28, .5, 1.08), (2.5, .47, .3, 1.45), (4.2, .57, .2, 1.68), (6.3, .62, .2, 1.8), (9, .68, .25, 1.8), (12, .66, .4, 1.8), (14, .58, .5, 1.72),
              (15.5, .5, .68, 1.52)], 'body')
    p += pair([(6.35, .26, .68, 1.38), (7, .38, .52, 1.5), (9, .42, .5, 1.52), (12, .22, .62, 1.42)], 'body', .68, 2.2, cap='dark')
    p += pipe(15.3, 15.95, .48, .42, 1.1)
    p += loft([(2.5, .16, 1.3, 1.42), (3.3, .37, 1.4, 1.87), (4.3, .4, 1.5, 1.98), (5.4, .33, 1.6, 1.92), (6.4, .14, 1.7, 1.82)], 'glass')
    p += wing([(8.68, .8), (9.93, 3.15), (11.45, 3.15), (11.98, .8)], 1.0, -10)
    p += pair([(7.2, .01, .55, .57), (8, .19, .37, .75), (9.6, .25, .31, .81), (11, .22, .34, .78), (12.6, .03, .53, .59)], 'store', 3.35, 2, m=16)
    p += fin([(12.3, 1.7), (13.07, 2.21), (14.4, 3.5), (15.85, 3.5), (15.8, 1.7)])
    p += wing([(14.75, 0), (15.35, 1.84), (16.0, 1.86), (16.66, 0)], 3.45, 0, 'tail')
    return p


def f117():
    V = dict(N=(0, 0, .15), P=(2.6, 0, .95), Q=(3.3, .85, .95), A=(4.7, .3, 2.15), L=(6.2, 2.58, .12), S=(5.4, 1.55, 1.12), T=(12.3, 1.95, 1.02), B=(11.6, .45, 1.62), D=(13.8, 2.7, .12),
             E=(16.6, 0, .3), F=(14.6, 1.72, .42), R=(8.2, 3.05, .42), U=(16.2, 6.1, .16), W1=(15.71, 6.57, .1), W2=(16.73, 6.57, .1), W3=(17.39, 5.92, .1))
    side = ['NPQ', 'NQL', 'PAQ', 'QAS', 'QSL', 'ABT', 'ATS', 'STD', 'SDR', 'SRL', 'BET', 'EFT', 'TFD', ('L', 'R', 'W1'), ('R', 'U', 'W1'), ('R', 'D', 'U'), ('D', 'W3', 'U'), ('U', 'W3', 'W2'), ('U', 'W2', 'W1')]
    T, m = [], []
    for t in side:
        a = [np.array(V[k], float) for k in t]
        for s in (1, -1):
            q = [v * (1, s, 1) for v in a]
            n = np.cross(q[1] - q[0], q[2] - q[0])
            n = n / np.linalg.norm(n) * (1 if n[2] > 0 else -1)
            T.append((q, n, 'glass' if t == 'QAS' and False else 'body'))
    flat = lambda *k: [np.array(V[c.lower().upper() if len(c) == 1 else c], float) for c in k]
    A, B, P, E = (np.array(V[c], float) for c in 'ABPE')
    mir = lambda v: v * (1, -1, 1)
    for q in ([P, A, mir(A)], [A, B, mir(B)], [A, mir(B), mir(A)], [B, E, mir(B)]):
        n = np.cross(q[1] - q[0], q[2] - q[0])
        T.append((q, n / np.linalg.norm(n) * (1 if n[2] > 0 else -1), 'body'))
    parts = [(np.array([q for q, _, _ in T]), np.array([[n] * 3 for _, n, _ in T]), 'body')]
    out = parts
    for s in (1, -1):
        out += plate([(13.3, 0), (18.2, 2.75), (19.95, 2.8), (17.0, 0)], lambda x, h: (x, s * (.28 + h * .48), .85 - max(0, x - 13.3) * .05 * (1 - h / 2.8) + h * .74), 'fin')
    return out


# --- boya ---
def noise(x, y, s=0):
    """Yumusak, tekrarlanabilir gurultu (0-1)."""
    def h(i, j):
        v = np.sin(i * 127.1 + j * 311.7 + s * 74.7) * 43758.5453
        return v - np.floor(v)
    i, j = np.floor(x), np.floor(y)
    u, v = x - i, y - j
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v


def patches(p, cols, scale, seed, cuts=None):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    v = noise(x / scale + 9, (y + z * .8) / scale + 20, seed) * .7 + noise(x / scale * 2.1, (y + z * .8) / scale * 2.1 + 40, seed + 3) * .3
    out = np.zeros(p.shape)
    cuts = cuts or np.quantile(v, np.linspace(0, 1, len(cols) + 1)[1:-1])
    k = np.searchsorted(cuts, v)
    for i, c in enumerate(cols):
        out[k == i] = c
    return out


def flat(p, c):
    return np.broadcast_to(np.array(c, float), p.shape).copy()


def star(u, v, r, a0=0):
    """Bes koseli yildiz maskesi, dis yaricap r; a0 bir kosenin yonu."""
    a, d = np.arctan2(v, u) - a0, np.hypot(u, v)
    k = 2 * np.pi / 5
    a = np.abs((a + k / 2) % k - k / 2)
    q = r * math.cos(2 * math.pi / 5) / math.cos(math.pi / 5)
    # dis kose (r,0) ile ic kose (q, 36 derece) arasindaki dogru
    ax, ay, bx, by = r, 0, q * math.cos(math.pi / 5), q * math.sin(math.pi / 5)
    X, Y = d * np.cos(a), d * np.sin(a)
    return (bx - ax) * (Y - ay) - (by - ay) * (X - ax) >= 0


def flag(c, u, v, g):
    """Turk bayragi, yuksekligi g; u ucuma, v yukari (sol alt kose 0,0). Oranlar bayrak yasasindaki gibi."""
    u, v = u / g, v / g
    c[(u > -.05) & (u < 1.55) & (v > -.05) & (v < 1.05)] = (244, 244, 244)
    c[(u > 0) & (u < 1.5) & (v > 0) & (v < 1)] = (214, 16, 28)
    y = v - .5
    white = (np.hypot(u - .5, y) < .25) & (np.hypot(u - .5625, y) > .2)
    white |= star(u - .8208, y, .135, math.pi)
    c[white] = (255, 255, 255)


def roundel(c, u, v, r, ink):
    """Dort ucak icin soluk ABD isareti: daire, yildiz ve iki kanat."""
    k = (np.hypot(u, v) < r) | ((np.abs(u) < r * 2) & (np.abs(v + r * .05) < r * .27))
    c[k] = c[k] * .35 + np.array(ink) * .65
    c[star(u, v, r * .95, math.pi / 2)] = np.array(ink) * .2 + np.array((226, 230, 234)) * .8


def seams(c, x, xs, w=.035, k=.72):
    for s in xs:
        c[np.abs(x - s) < w] *= k


JET = {}


def paint(name, mat, p, n):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    a = np.abs(y)
    J = JET[name]
    if mat == 'dark':
        return flat(p, (14, 15, 20))
    if mat == 'fire':
        return flat(p, (58, 44, 44))
    if mat == 'nozzle':
        c = flat(p, J.get('noz', (86, 84, 88)))
        c[(np.floor(np.arctan2(z - z.mean(), y) * 5) % 2) == 0] *= .86
        return c
    if mat in ('glass', 'gold'):
        c = flat(p, (34, 44, 62) if mat == 'glass' else (120, 92, 52))
        for s in J.get('frames', ()):
            c[np.abs(x - s) < .06] = J['paint'](name, 'body', p, n)[np.abs(x - s) < .06] * .9
        return c
    if mat == 'store':
        return flat(p, J.get('store', (150, 154, 160)))
    c = J['paint'](name, mat, p, n)
    up = n[..., 2] > .3
    if mat in ('wing', 'tail', 'glove'):
        # kumanda yuzeyleri ve paneller
        for (x0, y0, x1, y1) in J.get('lines', ()):
            if (mat == 'tail') != (x0 > J.get('tailx', 99)):
                continue
            d = np.abs((x - x0) * (y1 - y0) - (a - y0) * (x1 - x0)) / math.hypot(x1 - x0, y1 - y0)
            lo, hi = sorted((y0, y1)) if abs(y1 - y0) > abs(x1 - x0) else sorted((x0, x1))
            t = a if abs(y1 - y0) > abs(x1 - x0) else x
            c[(d < .035) & (t >= lo) & (t <= hi)] *= .66
    if mat == 'body':
        seams(c, x, J.get('seams', ()))
    if mat == 'wing' and 'us' in J:
        ux, uy, r = J['us']
        k = up & (y < 0)
        q = c[k]
        roundel(q, (y[k] + uy) * J.get('hand', -1), (ux - x[k]) * J.get('hand', -1), r, J.get('ink', (70, 78, 90)))
        c[k] = q
    return c


def p_f4(name, mat, p, n):
    c = patches(p, [(74, 88, 58), (150, 122, 84), (52, 66, 48)], 3.1, 4)
    c[n[..., 2] < -.35] = (176, 180, 178)
    if mat == 'body':
        c[p[..., 0] < 1.55] = (30, 30, 32)
        c[(np.abs(p[..., 1]) < .4) & (p[..., 0] > 1.5) & (p[..., 0] < 3.5) & (n[..., 2] > .5)] = (38, 42, 36)
    if mat == 'fin':
        x, z = p[..., 0], p[..., 2]
        flag(c, x - 17.1, z - 2.61, .6)
    if mat == 'tail':
        c[p[..., 0] > 18.5] = (120, 116, 112)
    return c


def p_f5(name, mat, p, n):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    red, white = (206, 22, 34), (238, 238, 240)
    c = flat(p, red)
    if mat == 'body':
        c[(z < .62 + .02 * x)] = white
        c[x < .55] = (40, 40, 44)
    if mat == 'wing':
        c[:] = white
        c[(x - 7.74) < (np.abs(y) - 1.41) * .59 + .34] = red
        c[np.abs(y) > 3.35] = red
    if mat == 'tail':
        c[np.abs(y) > 1.6] = white
    if mat == 'fin':
        flag(c, x - 12.1 - (z - 1.3) * .22, z - 1.84, .78)
    return c


def p_grey(top, low, nose=None, x0=1.5, camo=None, fin_top=None, seed=2):
    def f(name, mat, p, n):
        x, z = p[..., 0], p[..., 2]
        c = patches(p, camo, 4.2, seed) if camo else flat(p, top)
        c[n[..., 2] < -.3] = low
        if nose and mat == 'body':
            c[x < x0] = nose
        if fin_top and mat == 'fin':
            c[z > fin_top[0]] = fin_top[1]
        return c
    return f


def p_f16(name, mat, p, n):
    c = p_grey(None, (150, 158, 166), (112, 120, 130), 1.6, [(126, 136, 148), (94, 103, 116)], None, 6)(name, mat, p, n)
    if mat == 'fin':
        flag(c, p[..., 0] - 12.82 - (p[..., 2] - 2.9) * .32, p[..., 2] - 3.05, .56)
    return c


def p_f104(name, mat, p, n):
    x, y = p[..., 0], p[..., 1]
    c = flat(p, (186, 190, 196))
    c *= (.9 + .14 * noise(np.floor(x * 1.3) * 7.1, np.floor(np.arctan2(p[..., 2] - 1, y) * 2) * 3.3, 5))[..., None]
    if mat == 'body':
        c[x < 1.9] = (58, 60, 62)
        c[(x > 1.9) & (x < 3.0) & (n[..., 2] > .55)] = (44, 48, 44)
        c[x > 14.2] = (132, 122, 116)
        c[(x > 6.2) & (x < 6.45) & (np.abs(y) > .45)] = (190, 30, 36)
    if mat == 'wing':
        c = flat(p, (232, 232, 232))
    if mat == 'fin':
        flag(c, x - 14.05 - (p[..., 2] - 2.3) * .22, p[..., 2] - 2.37, .64)
    return c


def p_f14(name, mat, p, n):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    c = flat(p, (168, 176, 182))
    c[n[..., 2] < -.3] = (222, 224, 222)
    if mat == 'body':
        c[(x < 1.15)] = (184, 180, 166)
        c[(np.abs(y) < .42) & (x > 1.5) & (x < 3.6) & (n[..., 2] > .5)] = (36, 38, 42)
    if mat == 'fin':
        c[:] = (34, 36, 42)
        h = z - 1.9
        c[(h > 2.0) & (h < 2.25)] = (222, 180, 60)
    return c


def p_f22(name, mat, p, n):
    c = patches(p, [(120, 128, 138), (92, 100, 112), (138, 146, 154)], 3.6, 8)
    x, a = p[..., 0], np.abs(p[..., 1])
    if mat == 'wing':
        c[(x - 8.49) < (a - 2.23) * .9 + .3] = (150, 156, 162)
        c[(a > 6.45)] = (150, 156, 162)
    if mat == 'fin':
        c = flat(p, (104, 112, 124))
    return c


def p_f35(name, mat, p, n):
    c = flat(p, (98, 104, 112))
    x, a = p[..., 0], np.abs(p[..., 1])
    if mat == 'body':
        for s in (2.0, 4.6, 6.6, 9.2, 11.6):
            zig = np.abs((a * 2.2) % 1 - .5) * .5
            c[np.abs(x - s - zig) < .07] = (118, 124, 131)
        c[x < 1.4] = (112, 118, 124)
    if mat == 'wing':
        c[(x - 7.7) < (a - 1.75) * .833 + .28] = (118, 124, 131)
        c[np.abs(x - (12.5 - (a - 2.2) * .27) + .75) < .05] = (118, 124, 131)
    return c


def p_f117(name, mat, p, n):
    c = flat(p, (46, 48, 56))
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    if mat == 'body':
        a = np.abs(y)
        # camlar: on yuz ve iki yan
        k = (x > 3.35) & (x < 4.6) & (z > 1.18) & (z < 2.0)
        c[k] = (122, 96, 50)
        c[k & ((np.abs(a - .33) < .05) | (z < 1.24))] = (30, 30, 36)
        # izgarali hava aliklari
        g = (x > 5.35) & (x < 6.6) & (a > 1.6) & (a < 2.35) & (z > .45)
        c[g] = (20, 20, 24)
        c[g & ((x * 7 % 1) < .35)] = (52, 54, 60)
    return c


JET.update({
    'f-4-phantom': dict(build=f4, paint=p_f4, frames=(4.45, 5.35, 6.1, 7.0), seams=(3.1, 5.2, 8.8, 12.6), noz=(96, 88, 84),
                        lines=((12.6, 1.3, 12.9, 4.0), (13.1, 4.2, 13.7, 5.7), (10.9, 4.1, 14.1, 4.1)), store=(80, 92, 66)),
    'f-5-freedom-fighter': dict(build=f5, paint=p_f5, frames=(4.35, 5.9), seams=(2.7, 9.6, 12), store=(206, 22, 34),
                                lines=((9.7, 1.0, 9.6, 3.6), (9.7, 2.0, 10.2, 2.0))),
    'f-14-tomcat': dict(build=f14, paint=p_f14, us=(13.5, 5.0, .55), frames=(4.0, 5.2, 6.3), seams=(3.0, 5.9, 8.2, 11, 14.5), lines=(), ink=(80, 90, 104)),
    'f-15-eagle': dict(build=f15, paint=p_grey((132, 146, 160), (150, 162, 174), (112, 122, 134), 1.5, [(140, 154, 168), (118, 132, 148)]), us=(13.2, 3.9, .5), frames=(4.5, 7.2), seams=(3.2, 5.6, 9, 12, 15.4),
                       lines=((14.3, 1.6, 14.45, 5.6), (14.3, 3.7, 15.3, 3.9))),
    'f-16-fighting-falcon': dict(build=f16, paint=p_f16, frames=(5.55,), seams=(1.8, 3.2, 5.8, 8.5, 11.4, 13), store=(214, 218, 222),
                                 lines=((10.35, 1.3, 10.55, 4.1), (8.5, 1.7, 10.4, 4.5), (13.6, 1.0, 14.4, 2.9)), tailx=12),
    'f-18-hornet': dict(build=f18, paint=p_grey((130, 140, 150), (164, 172, 178), (118, 126, 136), .9, [(142, 152, 160), (120, 130, 141)], None, 11), us=(11.0, 3.3, .45), frames=(4.35, 5.2), seams=(1.5, 3.3, 7.5, 10, 13),
                        lines=((11.9, 1.4, 11.85, 5.4), (9.2, 1.5, 11.0, 5.4), (11.9, 3.6, 12.8, 3.6))),
    'f-22-raptor': dict(build=f22, paint=p_f22, us=(12.4, 4.2, .5), frames=(), seams=(1.8, 6.6, 9.8, 13), noz=(70, 72, 78), lines=((14.0, 2.4, 13.2, 6.0), (14.0, 3.9, 15.1, 4.2))),
    'f-35-lightning': dict(build=f35, paint=p_f35, us=(10.4, 3.2, .42), frames=(3.0,), seams=(), noz=(80, 78, 82), lines=((11.6, 1.8, 11.0, 5.2), (11.35, 3.4, 12.2, 3.5)), ink=(60, 66, 74)),
    'f-104-starfighter': dict(build=f104, paint=p_f104, frames=(3.35, 4.7), seams=(2.0, 6.3, 8.6, 12.2, 14.2), store=(196, 200, 206), noz=(70, 66, 66),
                              lines=((11.0, .9, 10.75, 3.1), (9.4, .9, 10.25, 3.1))),
    'f-117-nighthawk': dict(build=f117, paint=p_f117, frames=(), lines=()),
})

# az: izleyicinin cevresindeki aci (90 ucagin sol yani, -90 sag yani; 0 burnun onu), el: yukseklik acisi,
# slope: burun-kuyruk cizgisinin ekrandaki egimi, w: sahnedeki en, at: (x, y), sun: gunesin yonu (ucak eksenlerinde)
VIEW = {
    'f-4-phantom': dict(az=60, el=36, slope=17, w=226, at=(46, 32), sun=(-.35, -.55, .75), sunc=(1.1, .98, .84), sky=(.42, .46, .54)),
    'f-5-freedom-fighter': dict(az=60, el=42, slope=16, w=216, at=(52, 34), sun=(-.4, -.5, .8), sunc=(1.02, .98, .92), sky=(.42, .45, .52)),
    'f-14-tomcat': dict(az=56, el=30, slope=15, w=232, at=(44, 34), sun=(-.15, .75, .62), sunc=(1.16, .8, .54), sky=(.42, .4, .5)),
    'f-15-eagle': dict(az=-58, el=34, slope=16, w=228, at=(46, 30), sun=(-.4, .5, .8), sunc=(1.0, .98, .94), sky=(.38, .44, .54)),
    'f-16-fighting-falcon': dict(az=60, el=38, slope=17, w=220, at=(50, 30), sun=(-.35, -.55, .75), sunc=(1.14, 1.04, .9), sky=(.42, .48, .56)),
    'f-18-hornet': dict(az=-62, el=32, slope=14, w=230, at=(44, 36), sun=(-.3, .5, .8), sunc=(.94, .95, .96), sky=(.46, .49, .54)),
    'f-22-raptor': dict(az=56, el=34, slope=17, w=226, at=(46, 32), sun=(-.5, -.6, .55), sunc=(1.06, .84, .8), sky=(.42, .44, .62)),
    'f-35-lightning': dict(az=-58, el=34, slope=16, w=218, at=(50, 32), sun=(-.4, .6, .7), sunc=(1.14, 1.02, .88), sky=(.44, .48, .55)),
    'f-104-starfighter': dict(az=62, el=38, slope=16, w=236, at=(42, 34), sun=(-.3, -.5, .8), sunc=(.86, .84, .8), sky=(.36, .4, .47)),
    'f-117-nighthawk': dict(az=-54, el=32, slope=14, w=226, at=(46, 40), sun=(-.5, .7, .6), sunc=(1.36, 1.48, 1.74), sky=(.6, .66, .88)),
}


# --- cizim ---
def raster(parts, to_screen, w, h):
    """Derinlik tamponu; her piksel icin uzaydaki yer, normal ve parca numarasi."""
    Z = np.full((h, w), np.inf)
    P = np.zeros((h, w, 3))
    N = np.zeros((h, w, 3))
    M = np.full((h, w), -1)
    for k, (T, Nn, _) in enumerate(parts):
        S = to_screen(T.reshape(-1, 3)).reshape(T.shape)
        for t, s, n in zip(T, S, Nn):
            x0, y0 = np.floor(s[:, :2].min(0)).astype(int)
            x1, y1 = np.ceil(s[:, :2].max(0)).astype(int) + 1
            x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
            if x1 <= x0 or y1 <= y0:
                continue
            d = (s[1, 0] - s[0, 0]) * (s[2, 1] - s[0, 1]) - (s[2, 0] - s[0, 0]) * (s[1, 1] - s[0, 1])
            if abs(d) < 1e-9:
                continue
            yy, xx = np.mgrid[y0:y1, x0:x1] + .5
            b = ((xx - s[0, 0]) * (s[2, 1] - s[0, 1]) - (s[2, 0] - s[0, 0]) * (yy - s[0, 1])) / d
            c = ((s[1, 0] - s[0, 0]) * (yy - s[0, 1]) - (xx - s[0, 0]) * (s[1, 1] - s[0, 1])) / d
            a = 1 - b - c
            z = a * s[0, 2] + b * s[1, 2] + c * s[2, 2]
            Q = Z[y0:y1, x0:x1]
            hit = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6) & (z < Q)
            if not hit.any():
                continue
            Q[hit] = z[hit]
            w3 = np.stack([a[hit], b[hit], c[hit]], 1)
            P[y0:y1, x0:x1][hit] = w3 @ t
            N[y0:y1, x0:x1][hit] = w3 @ n
            M[y0:y1, x0:x1][hit] = k
    return Z, P, N, M


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def basis(vw):
    """Izleyicinin uc ekseni (ucak eksenlerinde): sag, yukari, bakis."""
    a, e = math.radians(vw['az']), math.radians(vw['el'])
    eye = np.array([-math.cos(a) * math.cos(e), -math.sin(a) * math.cos(e), math.sin(e)])
    f = -eye
    rt = unit(np.cross(f, (0, 0, 1)))
    up = np.cross(rt, f)
    # resmi, burun-kuyruk cizgisi istenen egime gelecek kadar dondur
    side = 1 if a > 0 else -1
    r = math.radians(vw['slope']) - math.atan2(up[0], rt[0] * side)
    r *= -side
    c, s = math.cos(r), math.sin(r)
    return rt * c + up * s, up * c - rt * s, f


def big(name):
    J, vw = JET[name], VIEW[name]
    parts = J['build']()
    R, U, F = basis(vw)
    pts = np.concatenate([T.reshape(-1, 3) for T, _, _ in parts])
    mid = (pts.min(0) + pts.max(0)) / 2
    far = 46.0                          # hafif perspektif
    def view(p):
        q = p - mid
        d = q @ F + far
        return np.stack([q @ R / d * far, -(q @ U) / d * far, d], 1)
    v = view(pts)
    lo, hi = v[:, :2].min(0), v[:, :2].max(0)
    k = vw['w'] * BIG / (hi[0] - lo[0])
    w, h = vw['w'] * BIG, int(math.ceil((hi[1] - lo[1]) * k / BIG)) * BIG
    Z, P, N, M = raster(parts, lambda p: (view(p) - (lo[0], lo[1], 0)) * (k, k, 1), w, h)
    on = M >= 0
    N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
    # iki yuzlu levhalar: normali izleyiciye cevir
    eye = -F
    N[(N @ eye) < 0] *= -1
    # golge: gunesten bakilan derinlik haritasi
    L = unit(vw['sun'])
    r2 = unit(np.cross(-L, (0, 0, 1)))
    u2 = np.cross(r2, -L)
    sc = 26
    lp = lambda p: np.stack([(p - mid) @ r2 * sc + 330, (p - mid) @ u2 * sc + 330, -(p - mid) @ L], 1)
    SZ = raster(parts, lp, 660, 660)[0]
    s = lp(P[on])
    ix, iy = np.clip(s[:, 0].astype(int), 0, 659), np.clip(s[:, 1].astype(int), 0, 659)
    lit = np.ones(on.shape)
    lit[on] = (s[:, 2] < SZ[iy, ix] + .12).astype(float)
    C = np.zeros((h, w, 3))
    for i, (_, _, mat) in enumerate(parts):
        m = M == i
        if m.any():
            C[m] = paint(name, mat, P[m], N[m])
    diff = np.clip(N @ L, 0, 1) * lit
    sky = .5 + .5 * N[..., 2]
    light = np.array(vw['sunc']) * diff[..., None] * .86 + np.array(vw['sky']) * (.45 + .75 * sky[..., None])
    hv = unit(L + eye)
    gl = np.isin(M, [i for i, q in enumerate(parts) if q[2] in ('glass', 'gold')])
    spec = np.clip(N @ hv, 0, 1)
    shin = np.where(gl, spec ** 26 * 210, spec ** 14 * J.get('gloss', 26)) * lit
    C = C * light + shin[..., None] * np.array(vw['sunc'])
    C[gl] += (np.clip(N[gl][:, 2:3], 0, 1) ** 2) * np.array(vw['sky']) * 70
    # kenar: derinlik ya da parca degisen yerde ince koyu hat
    E = np.zeros(on.shape, bool)
    for ax in (0, 1):
        d = np.abs(np.diff(np.where(on, Z, 99), axis=ax)) > .3
        E[tuple(slice(0, -1) if i == ax else slice(None) for i in (0, 1))] |= d
    C[E & on] *= .72
    return np.dstack([C.clip(0, 255), on * 255.]), (R, U, F, mid, far, lo, k)


def spot(cam, p):
    """Ucaktaki bir noktanin buyuk cizimdeki yeri."""
    R, U, F, mid, far, lo, k = cam
    q = np.asarray(p, float) - mid
    d = q @ F + far
    return ((q @ R) / d * far - lo[0]) * k / BIG, (-(q @ U) / d * far - lo[1]) * k / BIG


def sprite(name, out=None):
    a, cam = big(name)
    if out:
        Image.fromarray(a.astype('uint8'), 'RGBA').save(os.path.join(out, name + '_big.png'))
    h, w = a.shape[0] // BIG, a.shape[1] // BIG
    q = a[:h * BIG, :w * BIG].reshape(h, BIG, w, BIG, 4).transpose(0, 2, 1, 3, 4).reshape(h, w, BIG * BIG, 4)
    al = q[..., 3].mean(2) / 255
    rgb = (q[..., :3] * q[..., 3:]).sum(2) / np.maximum(q[..., 3:].sum(2), 1)
    con = VIEW[name].get('con', 1.08)
    rgb = ((rgb - 118) * con + 118).clip(0, 255).astype('uint8')
    solid = al > .45
    rgb[~solid] = rgb[solid].mean(0)
    im = Image.fromarray(rgb).quantize(62, method=Image.MAXCOVERAGE, dither=Image.NONE)
    idx = np.asarray(im)
    n = int(idx.max()) + 1
    pal = im.getpalette()[:n * 3]
    data = ''.join(CH[i + 1] if s else 'A' for i, s in zip(idx.ravel(), solid.ravel()))
    if out:
        Image.fromarray(np.dstack([np.array(pal).reshape(-1, 3)[idx], solid * 255]).astype('uint8'), 'RGBA').save(os.path.join(out, name + '_px.png'))
    parts = JET[name]['build']()
    wake = []                           # egzozdan geriye dogru noktalar (alev ve duman icin): x, y, piksel/metre
    for T, _, mat in parts:
        if mat == 'fire':
            c = T.reshape(-1, 3).mean(0)
            wake.append(trail(cam, c))
    tips = [trail(cam, t) for t in tip_points(parts)]
    at = VIEW[name]['at']
    js = lambda v: str(v).replace(' ', '')
    return 'var JET = { w: %d, h: %d, x: %d, y: %d, wake: %s, tips: %s, pal: "%s", px: "%s" };' % (
        w, h, at[0], at[1], js(wake), js(tips), ''.join('%02x' % v for v in pal), data)


def trail(cam, p):
    """p noktasindan geriye 0, 2, 5, 10, 20, 40, 80, 160 metre: ekrandaki yer ve olcek."""
    out = []
    for m in (0, 2, 5, 10, 20, 40, 80, 160):
        a, b = spot(cam, p + (m, 0, 0)), spot(cam, p + (m, 0, 1))
        out.append([round(float(a[0]), 1), round(float(a[1]), 1), round(math.hypot(b[0] - a[0], b[1] - a[1]) / math.cos(math.radians(36)), 2)])
    return out


def tip_points(parts):
    """Kanat uclari (seyir isiklari): once sol, sonra sag."""
    p = np.concatenate([T.reshape(-1, 3) for T, _, m in parts if m in ('wing', 'body')])
    m = np.abs(p[:, 1]).max()
    e = p[np.abs(p[:, 1]) > m - .05]
    return [e[e[:, 1] < 0].mean(0), e[e[:, 1] > 0].mean(0)]


def main():
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None
    only = [a for a in sys.argv[1:] if a in JET]
    wrote = 0
    for name in only or JET:
        code = sprite(name, out)
        path = os.path.join(ROOT, 'art', name + '.html')
        if not os.path.exists(path):
            continue
        s = io.open(path, encoding='utf-8', newline='').read()
        new, n = re.subn(r'var JET = \{.*?\};', lambda m: code, s, flags=re.S)
        if n != 1:
            print('var JET satiri yok:', name)
        elif new != s:
            io.open(path, 'w', encoding='utf-8', newline='').write(new)
            wrote += 1
    print(wrote, 'files written')


if __name__ == '__main__':
    main()
