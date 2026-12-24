# -*- coding: utf-8 -*-
"""Art sayfasindaki on ucagin uc boyutlu modelini yazar (art/<ad>.html icindeki `var JET = {...}` satiri).

Her ucak gercek olculeriyle (metre) parca parca kurulur: govde kesitlerden, kanat ve kuyruklar
ince levhalardan. Olculer Wikimedia Commons'taki kamu mali uc gorunus cizimlerinden okundu.
Boya (kamuflaj, panel cizgileri, isaretler) kucuk dokulara islenir; ucagi sahnede assets/js/art-jet.js dondurur,
isiklandirir ve piksele indirir. Boylece yatis, takla, kanatcik, firen, kapak ve fuze her karede yeniden cizilir.
Turkiye'de ucmus olanlarin (F-4, F-5, F-16, F-104) yalniz kuyrugunda kucuk bir Turk bayragi vardir.
Eksenler: x burundan geriye, y sag kanat ucuna, z yukari.

    python tools/art_jets.py             sahnelerdeki JET satirini yazar (fark yoksa dokunmaz)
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
SKIN = .07                              # kanat ve kuyruk levhasinin kalinligi (metre)


# --- hareketli gruplar: 0 govdedir; otekiler bir eksen cevresinde doner ya da ucaktan ayrilir ---
GRP = []


def group(p=(0, 0, 0), axis=(1, 0, 0), slide=(0, 0, 0), up=0, store='', **w):
    """w: hangi durus degeri kac derece dondurur (ail=1, flap=-1 ...); slide: derece basina kayma; up: ust grup."""
    GRP.append(dict(p=p, a=axis, s=slide, up=up, store=store, w=w))
    return len(GRP) - 1


def spin(p, axis, d):
    """p + d noktasinin eksen cevresinde kucuk bir donusle nereye gittigi (isaret bulmak icin)."""
    return np.cross(np.asarray(axis, float), np.asarray(d, float))


# --- parcalar ---
def loft(st, mat, y0=0, n=2.2, m=28, cap=None, tail=None, g=0):
    """Kesitlerden govde. st: (x, yari en, alt z, ust z); n: 2 elips, buyudukce koselenir."""
    st = np.array(st, float)
    xs = np.unique(np.concatenate([np.linspace(a, b, max(2, int((b - a) / .22) + 1)) for a, b in zip(st[:-1, 0], st[1:, 0])]))
    q = np.array([pchip(st[:, 0], st[:, i], xs) for i in (1, 2, 3)])
    d = np.zeros(q.shape)
    d[:, 1:-1] = (q[:, 2:] - q[:, :-2]) / (xs[2:] - xs[:-2])
    d[:, 0], d[:, -1] = (q[:, 1] - q[:, 0]) / (xs[1] - xs[0]), (q[:, -1] - q[:, -2]) / (xs[-1] - xs[-2])
    k = thin(xs, np.vstack([q, d * .12]), .008)
    xs, q, d = xs[k], q[:, k], d[:, k]
    parts = [dict(k='g', mat=mat, g=g, y0=y0, n=n, m=m, x=xs, q=q, d=d)]
    if cap is None and st[0, 1] > .3:
        cap = mat
    if tail is None and st[-1, 1] > .3:
        tail = mat
    P = ring(parts[0])[0]
    for on, i, sgn in ((cap, 0, -1), (tail, -1, 1)):
        if on:
            r = P[i]
            tx = dict(mat=on, one=(r.mean(0), (sgn, 0, 0)))
            V = [r.mean(0)] + list(r)
            T = [(0, 1 + j, 1 + (j + 1) % m) if sgn > 0 else (0, 1 + (j + 1) % m, 1 + j) for j in range(m)]
            parts.append(dict(k='s', mat=on, g=g, V=V, T=T, U=[(0, 0)] * len(V), tex=tx))
    return parts


def ring(p):
    """Kesitli parcanin noktalari ve normalleri (art-jet.js ayni hesabi yapar)."""
    t = np.linspace(0, 2 * np.pi, p['m'], endpoint=False)
    c, s = np.round(np.cos(t), 9), np.round(np.sin(t), 9)
    cy, cz = np.sign(c) * np.abs(c) ** (2 / p['n']), np.sign(s) * np.abs(s) ** (2 / p['n'])
    (hw, lo, hi), (dw, dl, dh) = p['q'], p['d']
    P = np.zeros((len(p['x']), p['m'], 3))
    D = np.ones(P.shape)
    P[..., 0] = p['x'][:, None]
    P[..., 1] = p['y0'] + hw[:, None] * cy
    P[..., 2] = ((lo + hi) / 2)[:, None] + ((hi - lo) / 2)[:, None] * cz
    D[..., 1] = dw[:, None] * cy
    D[..., 2] = ((dl + dh) / 2)[:, None] + ((dh - dl) / 2)[:, None] * cz
    N = np.cross(np.roll(P, -1, 1) - np.roll(P, 1, 1), D)
    return P, N / np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)


def thin(x, q, tol):
    """Aradegerle zaten cikan kesitleri atar."""
    keep = [0]
    i = 0
    while i < len(x) - 1:
        j = len(x) - 1
        while j > i + 1:
            t = (x[i:j + 1] - x[i]) / (x[j] - x[i])
            if np.abs(q[:, i:j + 1] - (q[:, i:i + 1] + (q[:, j:j + 1] - q[:, i:i + 1]) * t)).max() < tol:
                break
            j -= 1
        keep.append(j)
        i = j
    return keep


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


def area(p):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2


def ears(p):
    """Basit cokgeni ucgenlere ayirir."""
    p = [tuple(q) for q in p]
    if area(p) < 0:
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


def split(p, a, b):
    """Cokgeni a-b dogrusundan ikiye keser: (sol taraf, sag taraf)."""
    side = lambda q: (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0])
    L, R = [], []
    for q, r in zip(p, p[1:] + p[:1]):
        u, v = side(q), side(r)
        if u >= -1e-9:
            L.append(q)
        if u <= 1e-9:
            R.append(q)
        if (u > 1e-9 and v < -1e-9) or (u < -1e-9 and v > 1e-9):
            k = u / (u - v)
            c = (q[0] + (r[0] - q[0]) * k, q[1] + (r[1] - q[1]) * k)
            L.append(c)
            R.append(c)
    ok = lambda s: s if len(s) > 2 and abs(area(s)) > 1e-4 else []
    return ok(L), ok(R)


def small(t, lim=1.7):
    """Uzun ucgenleri en uzun kenarindan boler."""
    out, todo = [], list(t)
    while todo:
        a, b, c = todo.pop()
        e = [math.dist(a, b), math.dist(b, c), math.dist(c, a)]
        k = e.index(max(e))
        if e[k] < lim:
            out.append((a, b, c))
            continue
        a, b, c = ((a, b, c), (b, c, a), (c, a, b))[k]
        h = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        todo += [(a, h, c), (h, b, c)]
    return out


DARK = dict(mat='dark', one=((0, 0, 0), (0, 0, 1)))


def slab(poly, f, n, g, top, bot, cuts=(), thick=SKIN):
    """Levha: poly iki olcu duzlemde, f onu uzaya tasir, n ust yuzun normali. cuts: menteseler (kesik kenarlar koyu)."""
    poly = [tuple(q) for q in poly]
    if area(poly) < 0:
        poly = poly[::-1]
    n = np.asarray(n, float)
    up = lambda q: np.array(f(*q), float)
    dn = lambda q: up(q) - n * thick
    out = []
    tris = small(ears(poly))

    def add(F, tx, ts, want):
        V, U, T = [], [], []
        for t in ts:
            p = [F(q) if callable(F) else None for q in t]
            c = np.cross(p[1] - p[0], p[2] - p[0])
            o = (0, 1, 2) if c @ want > 0 else (0, 2, 1)
            T.append(tuple(len(V) + i for i in range(3)))
            V += [p[i] for i in o]
            U += [t[i] for i in o]
        out.append(dict(k='s', g=g, V=V, T=T, U=U, tex=tx))
    add(up, top, tris, n)
    add(dn, bot, tris, -n)
    c0 = np.mean(poly, 0)
    W = {0: ([], [], []), 1: ([], [], [])}
    for a, b in zip(poly, poly[1:] + poly[:1]):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        e = (b[1] - a[1], a[0] - b[0])
        L = math.hypot(*e)
        if L < 1e-6:
            continue
        o3 = up((m[0] + e[0] / L * .01, m[1] + e[1] / L * .01)) - up(m)
        cut = any(near(m, h) for h in cuts)
        V, U, T = W[int(cut)]
        q = [up(a), up(b), dn(b), dn(a)]
        ins = [(p[0] + (c0[0] - p[0]) * .03, p[1] + (c0[1] - p[1]) * .03) for p in (a, b, b, a)]
        i = len(V)
        V += q
        U += ins
        w = np.cross(q[1] - q[0], q[2] - q[0]) @ o3 > 0
        T += [(i, i + 1, i + 2), (i, i + 2, i + 3)] if w else [(i, i + 2, i + 1), (i, i + 3, i + 2)]
    for k, tx in ((0, top), (1, DARK)):
        if W[k][0]:
            out.append(dict(k='s', g=g, V=W[k][0], T=W[k][2], U=W[k][1], tex=tx))
    return out


def near(m, h):
    (ax, ay, bx, by) = h
    d = math.hypot(bx - ax, by - ay)
    t = ((m[0] - ax) * (bx - ax) + (m[1] - ay) * (by - ay)) / d / d
    return -.01 < t < 1.01 and abs((m[0] - ax) * (by - ay) - (m[1] - ay) * (bx - ax)) / d < .012


def panel(poly, f, n, mat, g=0, cuts=(), res=24, thick=SKIN, under=None):
    """Hareketli parcalari olan levha. cuts: (tur, x0, y0, x1, y1, {durus: derece}); tur 'te' arkasi, 'le' onu oynar."""
    poly = [tuple(map(float, q)) for q in poly]
    a = np.array(poly)
    box = (a[:, 0].min(), a[:, 1].min(), a[:, 0].max(), a[:, 1].max())
    n = np.asarray(n, float)
    top = dict(mat=mat, f=f, n=n, box=box, res=res)
    bot = dict(mat=under or mat, f=lambda x, y: np.asarray(f(x, y)) - n * thick, n=-n, box=box, res=res)
    rest, out, H = [poly], [], [c[1:5] for c in cuts]
    for kind, x0, y0, x1, y1, w in cuts:
        nxt = []
        for p in rest:
            far, mid = split(p, (0, y1), (1, y1)) if y1 > y0 else split(p, (1, y1), (0, y1))
            low = []
            if mid:
                mid, low = split(mid, (0, y0), (1, y0)) if y1 > y0 else split(mid, (1, y0), (0, y0))
            nxt += [q for q in (far, low) if q]
            if not mid:
                continue
            u, v = split(mid, (x0, y0), (x1, y1))
            back, front = (u, v) if u and np.mean(u, 0)[0] > np.mean(v or [(1e9, 0)], 0)[0] else (v, u)
            if not u or not v:
                nxt.append(mid)
                continue
            mv, fx = (back, front) if kind == 'te' else (front, back)
            nxt.append(fx)
            A, B = np.array(f(x0, y0), float) - n * thick / 2, np.array(f(x1, y1), float) - n * thick / 2
            ax = (B - A) / np.linalg.norm(B - A)
            c = np.array(f(*np.mean(mv, 0)), float) - A
            if spin(A, ax, c) @ n > 0:      # arti aci: arka kenar asagi (dik kuyrukta sola)
                ax = -ax
            s = .006 if kind == 'te' else .003
            gi = group(tuple(A), tuple(ax), (s if kind == 'te' else -s, 0, 0), g, **w)
            out += slab(mv, f, n, gi, top, bot, H, thick)
            d = .12 if kind == 'te' else -.12
            h = lambda x, y: np.asarray(f(x, y)) - n * thick * .45
            out += [q for q in slab([(x0, y0), (x1, y1), (x1 + d, y1), (x0 + d, y0)], h, n, g, DARK, DARK, (), .01)]
        rest = nxt
    for p in rest:
        out += slab(p, f, n, g, top, bot, H, thick)
    return out


def wing(poly, z, dih=0, mat='wing', y0=None, cuts=(), move=None, g=(0, 0), res=24):
    """Iki yana kanat; dih derece, y0'dan sonra yukselir. cuts her iki yana; move: (mil x, {durus: derece}) butun kanat doner."""
    y0 = min(q[1] for q in poly) if y0 is None else y0
    k = math.tan(math.radians(dih))
    out = []
    for i, s in enumerate((-1, 1)):
        f = lambda x, y, s=s: (x, s * y, z + max(0, y - y0) * k)
        n = np.array((0, -s * math.sin(math.radians(dih)), math.cos(math.radians(dih))))
        side = lambda w, e=-1: {q: v * s * e if q == 'ail' else v for q, v in w.items()}   # ail arti: saga yatis
        gi = g[i]
        if move:
            gi = group((move[0], s * y0, z), (0, -1, 0), (0, 0, 0), gi, **side(move[1], 1))
        out += panel(poly, f, n, mat, gi, [c[:5] + (side(c[5]),) for c in cuts], res)
    return out


def fin(poly, z=0, y=0, cant=0, mat='fin', cuts=(), g=0, res=40):
    """Dik kuyruk: poly (x, yukseklik). y verilirse iki yana konur, cant derece disa yatar."""
    c = math.radians(cant)
    out = []
    for s in ((1, -1) if y else (1,)):
        n = np.array((0, s * math.cos(c), -math.sin(c)))
        f = lambda x, h, s=s: (x, s * (y + h * math.sin(c)) + s * SKIN / 2 * math.cos(c), z + h * math.cos(c) - SKIN / 2 * math.sin(c))
        side = lambda w: {q: -v * s if q == 'rud' else v for q, v in w.items()}
        out += panel(poly, f, n, mat, g, [q[:5] + (side(q[5]),) for q in cuts], res)
    return out


def pipe(x0, x1, r0, r1, z, y=0, mat='nozzle', g=(0, 0)):
    out = []
    for i, s in enumerate((-1, 1) if y else (1,)):
        out += loft([(x0, r0, z - r0, z + r0), ((x0 + x1) / 2, r0 * 1.0, z - r0, z + r0), (x1, r1, z - r1, z + r1)], mat, s * y, 2, 24, tail='fire', g=g[i])
    return out


def pair(st, mat, y, n=3, **k):
    return loft(st, mat, y, n, **k) + loft(st, mat, -y, n, **k)


def turn(poly, deg, px, py):
    """Ok acisi degisen kanat: (px, py) mili cevresinde geriye doner."""
    a = math.radians(deg)
    return [(px + (x - px) * math.cos(a) + (y - py) * math.sin(a), py - (x - px) * math.sin(a) + (y - py) * math.cos(a)) for x, y in poly]


# boy, yaricap, one yakin kanatciklar (x0, x1, uc x, aciklik), kuyruk kanatciklari, boya bantlari (nereden, nereye, renk)
ARMS = {
    'aim9': (3.0, .08, (.42, .72, .7, .27), (2.45, 2.95, 2.7, .32), [(0, .1, (60, 64, 70)), (.42, .45, (196, 160, 60)), (.62, .65, (120, 80, 50))], (226, 228, 230)),
    'aim7': (3.66, .11, (1.25, 1.75, 1.72, .5), (3.15, 3.6, 3.5, .4), [(0, .14, (206, 198, 176)), (.5, .53, (196, 160, 60)), (.68, .7, (120, 80, 50))], (222, 224, 226)),
    'aim120': (3.65, .1, (1.85, 2.25, 2.2, .3), (3.2, 3.6, 3.45, .34), [(0, .16, (206, 208, 206)), (.4, .425, (196, 160, 60)), (.6, .625, (120, 80, 50))], (176, 182, 188)),
    'mk82': (2.25, .15, None, (1.65, 2.2, 1.9, .21), [(.14, .18, (206, 170, 60))], (84, 92, 64)),
}


def arm(kind, name, x0, y, z, up=0, skew=45):
    """Fuze ya da bomba: kendi grubunda durur, birakilinca ucaktan ayrilir."""
    L, r, a, b, _, _ = ARMS[kind]
    g = group((x0 + L / 2, y, z), store=name, up=up)
    o = [(0, .012), (.05, r * .55), (.12, r * .9), (.18, r), (.9, r), (1, r * .72)] if kind != 'mk82' else [(0, .01), (.07, r * .6), (.2, r * .95), (.35, r), (.6, r * .9), (.85, r * .45), (1, r * .3)]
    mat = 'arm:' + kind + ':%g' % x0
    p = loft([(x0 + u * L, q, z - q, z + q) for u, q in o], mat, y, 2, 10, tail='dark', g=g)
    for s in (a, b):
        if s:
            for d in (skew, skew + 90, skew + 180, skew + 270):
                c, e = math.cos(math.radians(d)), math.sin(math.radians(d))
                f = lambda x, h: (x0 + x, y + h * c, z + h * e)
                p += panel([(s[0], 0), (s[2], s[3]), (s[1], s[3]), (s[1], 0)], f, (0, -e, c), mat, g, (), 12, .03)
    return p


def hull(p, x, y, top=True):
    """Kesitli govdenin (x, y) uzerindeki yuzeyi."""
    hw, lo, hi = (np.interp(x, p['x'], p['q'][i]) for i in range(3))
    h = (hi - lo) / 2 * np.maximum(0, 1 - np.minimum(1, np.abs((y - p['y0']) / hw)) ** p['n']) ** (1 / p['n'])
    return (lo + hi) / 2 + (h if top else -h)


def door(body, x0, x1, y0, y1, hinge, w, top=True, mat='body', lift=.02, slide=(0, 0, 0), g=0):
    """Govde yuzeyine oturan kapak. hinge: 'front', 'y0' ya da 'y1' kenari; altinda koyu yuva kalir."""
    s = 1 if top else -1
    at = lambda e: (lambda x, y: (x, y, hull(body, x, y, top) + s * e))
    n = (0, 0, s)
    c = ((x0 + x1) / 2, (y0 + y1) / 2)
    z = lambda x, y: hull(body, x, y, top)
    if hinge == 'front':
        a, b = (x0, y0, z(x0, c[1])), (x0, y1, z(x0, c[1]))
    else:
        yy = y0 if hinge == 'y0' else y1
        a, b = (x0, yy, z(x0, yy)), (x1, yy, z(x1, yy))
    ax = np.subtract(b, a) / np.linalg.norm(np.subtract(b, a))
    if spin(a, ax, np.subtract((c[0], c[1], z(*c)), a)) @ n < 0:
        ax = -ax
    gi = group(a, tuple(ax), slide, g, **w)
    ys = np.linspace(y0, y1, max(2, int(abs(y1 - y0) / .3) + 1))
    out = []
    box = (x0, min(y0, y1), x1, max(y0, y1))
    for a0, a1 in zip(ys[:-1], ys[1:]):
        for grp, e, tx, m in ((gi, lift, dict(mat=mat, f=at(lift), n=np.array(n, float), box=box, res=24), .04), (g, .006, DARK, .004)):
            T = small(ears([(x0, a0), (x1, a0), (x1, a1), (x0, a1)]), 1.0)
            V, U, I = [], [], []
            for t in T:
                q = [np.array(at(e)(*v)) for v in t]
                o = (0, 1, 2) if np.cross(q[1] - q[0], q[2] - q[0])[2] * s > 0 else (0, 2, 1)
                I.append((len(V), len(V) + 1, len(V) + 2))
                V += [q[i] for i in o]
                U += [t[i] for i in o]
            out.append(dict(k='s', g=grp, V=V, T=I, U=U, tex=tx))
            if grp == gi:           # kapagin ic yuzu
                out.append(dict(k='s', g=grp, V=[v - np.multiply(n, m) for v in V], T=[(a, c2, b2) for a, b2, c2 in I], U=U, tex=dict(mat='inner', one=((0, 0, 0), (0, 0, 1)))))
    return out


# --- on ucak ---
STAB = {'stab': 1}


def f4():
    p = loft([(.1, .02, .44, .5), (1, .3, .22, .86), (1.9, .46, .15, 1.09), (3.1, .54, .15, 1.32), (4.7, .62, .22, 1.7), (5.6, .66, .22, 1.9), (7, .7, .22, 2.15),
              (9, .72, .22, 2.2), (12, .7, .25, 2.15), (14.1, .62, .6, 2.15), (15.5, .45, .9, 2.15), (17.5, .28, 1.05, 2.05), (19.1, .1, 1.5, 1.9)], 'body')
    p += pair([(6.05, .4, .5, 2.0), (6.7, .55, .35, 2.05), (9, .56, .3, 2.0), (12, .54, .28, 1.9), (14, .46, .3, 1.65), (15.2, .4, .4, 1.35)], 'body', .86, 3.2, cap='dark')
    p += pipe(15.1, 16.1, .42, .36, .86, .72)
    p += loft([(3.6, .2, 1.3, 1.42), (4.3, .42, 1.35, 1.95), (5.4, .45, 1.5, 2.27), (6.5, .44, 1.6, 2.32), (7.6, .36, 1.7, 2.3), (8.5, .15, 1.9, 2.2)], 'glass')
    p += wing([(7.58, 1.2), (10.89, 3.96), (10.77, 4.1), (14.12, 4.1), (13.5, 1.2)], .5,
              cuts=[('te', 12.6, 1.45, 12.75, 2.7, {'flap': 1}), ('te', 12.75, 2.7, 12.9, 4.05, {'ail': 1, 'flap': .3})])
    p += wing([(10.77, 4.1), (13.1, 5.79), (14.5, 5.8), (14.12, 4.1)], .5, 12, cuts=[('le', 11.4, 4.25, 13.2, 5.6, {'lef': 1})])
    p += wing([(16.4, .25), (18.45, 2.49), (19.05, 2.5), (18.8, .25)], 1.75, -23, 'tail', move=(18.0, STAB))
    p += fin([(14.15, 2.1), (15.93, 2.95), (17.8, 3.75), (19.15, 3.72), (19.05, 1.9)], cuts=[('te', 18.3, 2.3, 18.6, 3.55, {'rud': 1})])
    # govde altindaki rayda iki uclu salkim Mk 82
    p += loft([(8.2, .03, .02, .1), (8.5, .08, -.04, .2), (12.6, .08, -.04, .2), (13, .03, .02, .1)], 'store', 0, 3, 10)
    for i, x in enumerate((8.35, 10.8)):
        for j, (y, z) in enumerate(((-.27, -.06), (.27, -.06), (0, -.24))):
            p += arm('mk82', 'mk%d' % (i * 3 + j), x, y, z)
    return p


def f5():
    p = loft([(0, .02, .47, .55), (.6, .22, .4, .7), (1.9, .43, .3, .92), (3.7, .5, .22, 1.22), (5.2, .54, .2, 1.4), (7, .6, .17, 1.48), (9, .6, .15, 1.38), (11, .6, .15, 1.28),
              (12.8, .6, .2, 1.18), (13.7, .54, .38, 1.08)], 'body')
    p += pair([(5.95, .26, .5, 1.12), (6.6, .36, .32, 1.2), (8, .38, .26, 1.16), (11, .3, .25, 1.02), (13.5, .2, .42, .95)], 'body', .64, 3, cap='dark')
    p += pipe(13.6, 14.4, .28, .24, .73, .29)
    p += loft([(3.6, .2, 1.05, 1.15), (4.4, .36, 1.1, 1.55), (5.3, .38, 1.2, 1.8), (6.4, .3, 1.3, 1.76), (7.4, .12, 1.35, 1.52)], 'glass')
    p += wing([(6.3, .9), (7.74, 1.41), (9.12, 3.75), (10.12, 3.75), (10.3, .9)], .5,
              cuts=[('te', 9.7, 1.0, 9.66, 2.0, {'flap': 1}), ('te', 9.66, 2.0, 9.6, 3.6, {'ail': 1}), ('le', 8.16, 1.6, 9.32, 3.6, {'lef': 1})])
    p += rod(7.75, 10.5, 3.85, .5, .1)
    p += wing([(12, .5), (13, 2.21), (13.45, 2.21), (13.6, .5)], .6, -4, 'tail', move=(13.0, {'stab': 1, 'ail': .4}))
    p += fin([(10.6, 1.2), (11.4, 1.75), (12.47, 3.25), (13.25, 3.25), (13.7, 1.1)], cuts=[('te', 13.05, 1.7, 12.95, 3.1, {'rud': 1})])
    return p


def rod(x0, x1, y, z, r, mat='store'):
    d = x1 - x0
    return pair([(x0, .01, z - .01, z + .01), (x0 + d * .16, r, z - r, z + r), (x0 + d * .8, r, z - r, z + r), (x1, r * .5, z - r * .5, z + r * .5)], mat, y, 2, m=12)


def f14():
    p = loft([(0, .02, .8, .86), (1.5, .5, .5, 1.45), (3, .7, .4, 1.78), (4.6, .78, .5, 2.08), (5.8, .8, .65, 2.18), (8, .68, .95, 2.2), (10, .5, 1.2, 2.15), (13, .2, 1.4, 2.05)], 'body')
    p += loft([(6, 1.3, 1.5, 1.98), (8, 2.2, 1.45, 2.03), (10, 2.45, 1.4, 2.06), (13, 2.35, 1.35, 2.0), (15.5, 2.1, 1.3, 1.88), (18, 1.2, 1.35, 1.7), (19.1, .4, 1.4, 1.55)], 'body')
    p += pair([(5.95, .5, .75, 1.88), (8, .56, .68, 1.9), (13, .58, .55, 1.85), (16, .56, .58, 1.78), (17.9, .5, .72, 1.68)], 'body', 1.38, 5, cap='dark')
    p += pipe(17.8, 19, .5, .4, 1.2, 1.38)
    p += loft([(3.2, .24, 1.7, 1.84), (4, .43, 1.75, 2.42), (5, .47, 1.85, 2.66), (6.4, .42, 1.95, 2.62), (7.7, .2, 2.05, 2.35)], 'glass')
    p += wing([(6.3, 1.5), (9.3, 2.95), (11.6, 2.95), (13.7, 2.2), (13.7, 1.5)], 1.72, 0, 'glove')
    # acilip kapanan kanat: resimdeki durus 44 derece; sweep -24 iken 20, +24 iken 68 derece
    q = [(10.1, 2.6), (10.3, 3.2), (10.73, 3.73), (12.8, 9.0), (13.2, 9.45), (13.95, 9.5), (14.1, 9.3), (13.85, 4.7), (13.7, 2.5)]
    a = math.radians(24)
    for s in (-1, 1):
        f = lambda x, y, s=s: (10.9 + (x - 10.9) * math.cos(a) + (y - 2.75) * math.sin(a), s * (2.75 - (x - 10.9) * math.sin(a) + (y - 2.75) * math.cos(a)), 1.7)
        g = group((10.9, s * 2.75, 1.7), (0, 0, -s), sweep=1)
        p += panel(q, f, (0, 0, 1), 'wing', g, [('te', 13.15, 3.2, 13.4, 8.7, {'flap': 1}), ('le', 11.12, 3.9, 12.98, 8.8, {'lef': 1})])
    p += wing([(14.9, 2.0), (18.5, 5.1), (19.1, 4.72), (18.1, 2.0)], 1.4, -3, 'tail', move=(17.2, {'stab': 1, 'ail': .7}))
    p += fin([(14.9, 0), (17.7, 2.75), (18.8, 2.75), (18.5, .1)], 1.9, 1.5, 6, cuts=[('te', 17.75, .35, 18.3, 2.6, {'rud': 1})])
    return p


def f15():
    p = loft([(0, .02, 1.05, 1.12), (.6, .32, .85, 1.4), (1.6, .52, .72, 1.75), (3.2, .67, .65, 2.05), (4.5, .75, .6, 2.15), (6, .78, .6, 2.2), (8, .8, .6, 2.35), (10, .8, .6, 2.27),
              (12, .6, .75, 2.02), (15.5, .35, .9, 1.92), (18.6, .1, 1.1, 1.4)], 'body')
    brake = door(p[0], 8.75, 11.7, -.42, .42, 'front', {'brake': 1})
    p += pair([(5.7, .44, .75, 2.02), (7.6, .48, .62, 2.0), (10, .5, .58, 1.98)], 'body', 1.12, 8, cap='dark')
    p += loft([(7, 1.4, 1.2, 1.95), (9.6, 1.85, .7, 1.98), (12, 1.85, .58, 1.95), (15.5, 1.65, .55, 1.85), (17.8, 1.38, .62, 1.75)], 'body', n=4.5)
    p += pipe(17.6, 18.95, .6, .46, 1.2, .7)
    p += loft([(3.6, .25, 1.9, 2.08), (4.5, .46, 1.95, 2.7), (6, .52, 2.05, 2.98), (7.3, .42, 2.15, 2.76), (8.6, .18, 2.2, 2.45)], 'glass')
    p += wing([(9.3, 1.5), (14.23, 6.4), (14.6, 6.52), (15.76, 5.83), (15.27, 3.96), (15.27, 1.5)], 1.72,
              cuts=[('te', 14.3, 1.7, 14.38, 3.75, {'flap': 1}), ('te', 14.38, 3.75, 14.45, 5.6, {'ail': 1})])
    p += wing([(16, 1.5), (18.7, 4.33), (18.99, 4.28), (19.43, 4.0), (19.43, 3.7), (19, 1.84), (18.2, 1.3)], 1.3, 0, 'tail', move=(17.9, {'stab': 1, 'ail': .5}))
    p += fin([(15.2, 0), (17.6, 3.05), (18.6, 3.15), (18.5, 0)], 1.75, 1.62, 1, cuts=[('te', 17.75, .75, 18.1, 2.5, {'rud': 1})])
    for s, n in ((1, 'r'), (-1, 'l')):              # govde koselerinde dort AIM-120
        for i, x in enumerate((9.5, 13.4)):
            p += arm('aim120', 'am%s%d' % (n, i), x, s * 1.5, (.55, .45)[i])
    return p + brake


def f16():
    p = loft([(0, .02, 1.08, 1.14), (1, .29, .98, 1.4), (1.8, .46, .96, 1.66), (2.9, .58, .98, 1.9), (4.3, .64, .95, 2.1), (5.5, .72, .85, 2.2), (7, .78, .8, 2.2), (10, .72, .75, 2.16),
              (12, .64, .75, 2.1), (13.8, .56, .84, 1.96)], 'body')
    p += loft([(4.6, .7, 1.4, 1.8), (6.5, 1.1, 1.25, 1.88), (8, 1.25, 1.15, 1.93), (11, 1.15, 1.12, 1.88), (13, 1.0, 1.15, 1.75), (14.6, .75, 1.25, 1.55)], 'body')
    p += loft([(4.75, .52, .42, 1.02), (6, .55, .4, 1.1), (9, .55, .42, 1.15), (12, .48, .62, 1.15)], 'body', n=3.4, cap='dark')
    p += pipe(13.7, 15.05, .55, .42, 1.4)
    p += loft([(2.4, .16, 1.7, 1.78), (3.2, .4, 1.75, 2.3), (4.1, .46, 1.85, 2.66), (5.1, .42, 1.95, 2.62), (6.6, .16, 2.0, 2.28)], 'glass')
    p += wing([(3.1, .5), (5.5, 1.0), (7.3, 1.42), (7.95, 1.42), (10.2, 4.65), (11.22, 4.65), (11.25, .9)], 1.52,
              cuts=[('te', 10.35, 1.3, 10.55, 4.1, {'flap': 1, 'ail': 1}), ('le', 8.5, 1.7, 10.4, 4.5, {'lef': 1})])
    p += rod(8.95, 11.4, 4.7, 1.5, .06, 'rail')
    p += arm('aim9', 'tipl', 8.42, -4.82, 1.52) + arm('aim9', 'tipr', 8.42, 4.82, 1.52)
    p += wing([(12.4, .8), (14.14, 2.95), (14.81, 2.95), (15.05, 2.65), (15.05, .8)], 1.4, -8, 'tail', move=(14.0, {'stab': 1, 'ail': .35}))
    p += fin([(10.4, 2.05), (11.76, 2.6), (14.28, 4.85), (15.1, 4.85), (14.3, 2.6), (14.4, 1.9)], cuts=[('te', 13.95, 2.75, 14.6, 4.6, {'rud': 1})])
    for s in (-1, 1):                               # luleyle kuyruk arasindaki ikiye acilan hava firenleri
        for u in (1, -1):
            g = group((13.9, s * .8, 1.42), (0, -u, 0), brake=1)
            p += slab([(13.9, .6), (13.9, 1.0), (14.95, .95), (14.95, .6)], lambda x, y: (x, s * y, 1.42 + u * .1), (0, 0, u), g, dict(mat='body', f=lambda x, y: (x, y, 1.6), n=np.array((0, 0, 1.)), box=(13.9, .6, 14.95, 1), res=16),
                      dict(mat='inner', one=((0, 0, 0), (0, 0, 1))), (), .09)
    return p


def f18():
    p = loft([(0, .08, .8, .95), (.5, .36, .62, 1.15), (1.5, .52, .46, 1.45), (3.2, .56, .46, 1.78), (5, .64, .45, 1.95), (7, .72, .4, 2.12), (9, .66, .4, 2.0), (11, .55, .5, 1.9),
              (13, .45, .6, 1.7), (16, .3, .7, 1.35)], 'body')
    brake = door(p[0], 11.7, 13.3, -.3, .3, 'front', {'brake': 1})
    p += pair([(7.45, .34, .62, 1.42), (9, .4, .45, 1.5), (11, .42, .4, 1.5)], 'body', .92, 2.6, cap='dark')
    p += loft([(8, 1.1, .7, 1.6), (9.5, 1.3, .45, 1.64), (12, 1.28, .36, 1.6), (14.5, 1.1, .36, 1.5), (16.3, .92, .5, 1.36)], 'body', n=3.6)
    p += pipe(16.2, 17.1, .43, .34, .93, .47)
    p += loft([(3, .24, 1.6, 1.74), (4.2, .45, 1.7, 2.22), (5.4, .47, 1.8, 2.47), (6.4, .36, 1.9, 2.33), (7.3, .14, 2, 2.14)], 'glass')
    p += wing([(3.3, .5), (3.75, .86), (5.8, 1.05), (7.4, 1.36), (8.75, 1.38), (10.72, 5.55), (12.7, 5.55), (12.93, 1.0)], 1.66, -2,
              cuts=[('te', 11.9, 1.4, 11.88, 3.6, {'flap': 1}), ('te', 11.88, 3.6, 11.85, 5.4, {'ail': 1, 'flap': .5}), ('le', 9.2, 1.5, 11.0, 5.4, {'lef': 1})])
    p += rod(10.2, 12.65, 5.6, 1.48, .06, 'rail')
    p += arm('aim9', 'tipl', 9.72, -5.72, 1.5) + arm('aim9', 'tipr', 9.72, 5.72, 1.5)
    p += wing([(14, .9), (16.2, 3.19), (16.9, 3.19), (17.07, 2.65), (16.3, .8)], 1.0, -2, 'tail', move=(15.7, {'stab': 1, 'ail': .4}))
    p += fin([(11.3, 0), (13.8, 2.3), (14.95, 2.3), (14.75, .1), (14.3, 0)], 1.5, .95, 20, cuts=[('te', 14.15, .45, 14.5, 1.95, {'rud': 1, 'toe': 1})])
    return p + brake


def f22():
    p = loft([(0, .02, 1.08, 1.14), (1.7, .6, .75, 1.55), (3.2, .82, .5, 1.8), (4.7, .92, .4, 1.98), (7, .85, .6, 2.12), (10, .7, .8, 2.05), (14, .5, .8, 1.8), (17, .25, .9, 1.45)], 'body', n=1.75)
    q = loft([(4.75, 1.86, .42, 1.62), (6, 1.98, .22, 1.72), (8.5, 2.1, .15, 1.82), (12, 2.1, .15, 1.78), (15.5, 1.85, .4, 1.68), (17.3, 1.15, .75, 1.48)], 'body', n=3.4, cap='dark')
    p += q
    g = group((17.1, 0, 1.12), (0, -1, 0), tv=1)
    p += pair([(17.1, .5, .8, 1.45), (17.95, .46, .95, 1.3)], 'nozzle', .56, 8, tail='fire', g=g)
    p += loft([(2.8, .18, 1.6, 1.74), (3.9, .46, 1.72, 2.28), (5, .52, 1.85, 2.48), (6.3, .43, 1.92, 2.36), (7.8, .16, 2, 2.14)], 'gold')
    p += wing([(4.9, 1.8), (8.49, 2.23), (12.59, 6.8), (13.79, 6.8), (14.53, 6.03), (15.32, 3.4), (15.5, 1.8)], 1.2,
              cuts=[('te', 14.0, 2.4, 13.67, 3.9, {'flap': 1, 'ail': .5}), ('te', 13.67, 3.9, 13.2, 6.0, {'ail': 1, 'flap': .5}), ('le', 9.3, 2.6, 12.55, 6.3, {'lef': 1})])
    p += wing([(14.8, 1.8), (15.7, 2.95), (17.1, 4.51), (18.39, 4.51), (18.92, 2.87), (17.46, 1.2)], 1.05, 0, 'tail', move=(16.9, {'stab': 1, 'ail': .3}))
    p += fin([(12.8, 0), (14.6, 2.95), (16.0, 2.95), (17.3, .5), (16.9, 0)], 1.55, 1.85, 27, cuts=[('te', 16.25, .5, 15.35, 2.75, {'rud': 1, 'toe': 1})])
    for s, n in ((-1, 'l'), (1, 'r')):              # govde altindaki silah yuvalari
        p += door(q[0], 7.5, 11.7, s * .12, s * 1.02, 'y1', {'bay' + n: 1}, top=False)
        p += arm('aim120', 'am' + n, 7.8, s * .55, .16, skew=0)
    return p


def f35():
    p = loft([(0, .02, 1.02, 1.08), (1.6, .55, .6, 1.6), (2.9, .85, .5, 1.9), (4.4, 1.05, .4, 2.05), (6.5, 1.1, .6, 2.22), (9, 1.05, .6, 2.27), (12, .8, .6, 2.02), (14.1, .6, .6, 1.7)], 'body', n=1.9)
    q = loft([(4.35, 1.62, .45, 1.74), (5.5, 1.68, .3, 1.84), (7.6, 1.72, .2, 1.93), (10, 1.7, .15, 1.95), (12.5, 1.35, .3, 1.8), (14, .8, .6, 1.6)], 'body', n=3, cap='dark')
    p += q
    p += pipe(14, 15.25, .62, .46, 1.12)
    p += loft([(1.9, .18, 1.55, 1.68), (2.9, .45, 1.7, 2.3), (3.8, .54, 1.82, 2.47), (5, .47, 1.95, 2.44), (6.4, .18, 2.12, 2.27)], 'gold')
    p += wing([(6.9, 1.4), (7.7, 1.75), (10.7, 5.35), (11.65, 5.35), (12.5, 2.2), (12.6, 1.0)], 1.3,
              cuts=[('te', 11.6, 1.8, 11.0, 5.2, {'flap': 1, 'ail': 1}), ('le', 8.55, 2.2, 10.75, 5.0, {'lef': 1})])
    p += wing([(12.6, .8), (13.5, 2.2), (14.5, 3.6), (15.1, 3.65), (15.67, 1.05), (15.2, .8)], 1.1, 0, 'tail', move=(14.1, {'stab': 1, 'ail': .35}))
    p += fin([(11.4, 0), (13.65, 2.4), (14.9, 2.4), (14.3, 0)], 1.65, 1.3, 20, cuts=[('te', 13.75, .35, 14.25, 2.15, {'rud': 1, 'toe': 1})])
    for s, n in ((-1, 'l'), (1, 'r')):              # her yuvada iki kapak
        p += door(q[0], 6.9, 11.0, s * .2, s * .6, 'y0', {'bay' + n: 1}, top=False)
        p += door(q[0], 6.9, 11.0, s * .6, s * 1.05, 'y1', {'bay' + n: 1}, top=False)
        p += arm('aim120', 'am' + n, 7.15, s * .62, .19, skew=0)
    return p


def f104():
    p = loft([(-1.0, .015, .75, .78), (0, .03, .72, .8), (1, .28, .5, 1.08), (2.5, .47, .3, 1.45), (4.2, .57, .2, 1.68), (6.3, .62, .2, 1.8), (9, .68, .25, 1.8), (12, .66, .4, 1.8), (14, .58, .5, 1.72),
              (15.5, .5, .68, 1.52)], 'body')
    brake = [q for s in (-1, 1) for q in side_brake(s)]
    p += pair([(6.35, .26, .68, 1.38), (7, .38, .52, 1.5), (9, .42, .5, 1.52), (12, .22, .62, 1.42)], 'body', .68, 2.2, cap='dark')
    p += pipe(15.3, 15.95, .48, .42, 1.1)
    p += loft([(2.5, .16, 1.3, 1.42), (3.3, .37, 1.4, 1.87), (4.3, .4, 1.5, 1.98), (5.4, .33, 1.6, 1.92), (6.4, .14, 1.7, 1.82)], 'glass')
    p += wing([(8.68, .8), (9.93, 3.15), (11.45, 3.15), (11.98, .8)], 1.0, -10,
              cuts=[('te', 11.0, .95, 10.87, 2.05, {'flap': 1}), ('te', 10.87, 2.05, 10.75, 3.05, {'ail': 1}), ('le', 9.4, .95, 10.25, 3.05, {'lef': 1})])
    p += pair([(7.2, .01, .55, .57), (8, .19, .37, .75), (9.6, .25, .31, .81), (11, .22, .34, .78), (12.6, .03, .53, .59)], 'store', 3.35, 2, m=16)
    p += fin([(12.3, 1.7), (13.07, 2.21), (14.4, 3.5), (15.85, 3.5), (15.8, 1.7)], cuts=[('te', 15.3, 2.0, 15.4, 3.2, {'rud': 1})])
    g = group((15.8, 0, 3.45), (0, -1, 0), stab=1)
    p += wing([(14.75, 0), (15.35, 1.84), (16.0, 1.86), (16.66, 0)], 3.45, 0, 'tail', g=(g, g))
    # govde altindaki cift ray ve iki Sidewinder
    p += loft([(4.7, .1, .1, .25), (5.0, .3, .06, .3), (7.0, .3, .06, .3), (7.3, .1, .1, .25)], 'rail', 0, 5, 12)
    p += arm('aim9', 'bell', 4.5, -.36, -.02) + arm('aim9', 'belr', 4.5, .36, -.02)
    return p + brake


def side_brake(s):
    """F-104'un arka govdesinin iki yanindaki hava freni."""
    f = lambda x, z: (x, s * (np.interp(x, (12, 14), (.655, .575)) * (1 - abs((z - 1.12) / .68) ** 2.2) ** (1 / 2.2) + .02), z)
    g = group((12.5, s * .66, 1.1), (0, 0, s), brake=1)
    tx = dict(mat='body', f=f, n=np.array((0, float(s), 0)), box=(12.5, .85, 13.7, 1.4), res=24)
    w = lambda x, z: np.subtract(f(x, z), (0, s * .014, 0))
    q = [(12.5, .85), (13.7, .85), (13.7, 1.4), (12.5, 1.4)]
    return slab(q, f, (0, s, 0), g, tx, dict(mat='inner', one=((0, 0, 0), (0, 0, 1))), (), .04) + slab(q, w, (0, s, 0), 0, DARK, DARK, (), .001)


def f117():
    V = dict(N=(0, 0, .15), P=(2.6, 0, .95), Q=(3.3, .85, .95), A=(4.7, .3, 2.15), L=(6.2, 2.58, .12), S=(5.4, 1.55, 1.12), T=(12.3, 1.95, 1.02), B=(11.6, .45, 1.62), D=(13.8, 2.7, .12),
             E=(16.6, 0, .3), F=(14.6, 1.72, .42), R=(8.2, 3.05, .42), U=(16.2, 6.1, .16), W1=(15.71, 6.57, .1), W2=(16.73, 6.57, .1), W3=(17.39, 5.92, .1))
    side = ['NPQ', 'NQL', 'PAQ', 'QAS', 'QSL', 'ABT', 'ATS', 'STD', 'SDR', 'SRL', 'BET', 'EFT', 'TFD', ('L', 'R', 'W1'), ('R', 'U', 'W1'), ('R', 'D', 'U'), ('D', 'W3', 'U'), ('U', 'W3', 'W2'), ('U', 'W2', 'W1')]
    out = []

    def facet(a, down=False):
        a = [np.array(q, float) for q in a]
        n = np.cross(a[1] - a[0], a[2] - a[0])
        n = n / np.linalg.norm(n) * (1 if n[2] > 0 else -1)
        f = lambda x, y: (x, y, a[0][2] - (n[0] * (x - a[0][0]) + n[1] * (y - a[0][1])) / n[2])
        if down:
            n = -n
        q = np.array(a)
        tx = dict(mat='body', f=f, n=n, box=(q[:, 0].min(), q[:, 1].min(), q[:, 0].max(), q[:, 1].max()), res=20)
        v, u, t = [], [], []
        for r in small([tuple(tuple(w[:2]) for w in a)], 2.6):
            z = [np.array(f(*w)) for w in r]
            o = (0, 1, 2) if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else (0, 2, 1)
            t.append((len(v), len(v) + 1, len(v) + 2))
            v += [z[i] for i in o]
            u += [r[i] for i in o]
        out.append(dict(k='s', g=0, V=v, T=t, U=u, tex=tx))
    for t in side:
        for s in (1, -1):
            facet([(V[k][0], V[k][1] * s, V[k][2]) for k in t])
    A, B, P, E = (V[c] for c in 'ABPE')
    mir = lambda v: (v[0], -v[1], v[2])
    for q in ([P, A, mir(A)], [A, B, mir(B)], [A, mir(B), mir(A)], [B, E, mir(B)]):
        facet(q)
    M = (12.6, 0, .1)                               # duz karin
    for s in (1, -1):
        w = lambda k: (V[k][0], V[k][1] * s, V[k][2])
        for q in ([V['N'], w('L'), M], [w('L'), w('D'), M], [w('L'), w('W1'), w('D')], [w('W1'), w('W3'), w('D')], [w('W1'), w('W2'), w('W3')], [w('D'), E, M]):
            facet(q, True)
    for s in (1, -1):
        g = group((17.2, s * 1.1, 1.6), (0, .54 * s, .84), rud=1)
        f = lambda x, h, s=s: (x, s * (.28 + h * .48), .85 - max(0, x - 13.3) * .05 * (1 - h / 2.8) + h * .74)
        n = np.array((0, s * .84, -.54))
        out += panel([(13.3, 0), (18.2, 2.75), (19.95, 2.8), (17.0, 0)], f, n, 'fin', g, res=20)
        # arka kenardaki elevonlar
        zt = lambda x, y: .135 + .05 * max(0, 17.4 - x - (5.92 - y) * 1.115)
        f = lambda x, y, s=s: (x, s * y, zt(x, y) + .02)
        side_w = {'stab': -1, 'ail': -s}
        for y0, y1 in ((2.95, 4.35), (4.45, 5.75)):
            xe = lambda y: 13.8 + (y - 2.7) * 1.115
            a, b = np.array(f(xe(y0) - .9, y0)), np.array(f(xe(y1) - .9, y1))
            ax = (b - a) / np.linalg.norm(b - a)
            if spin(a, ax, (1, 0, 0))[2] > 0:
                ax = -ax
            g = group(tuple(a), tuple(ax), (.006, 0, 0), **side_w)
            q = [(xe(y0) - .9, y0), (xe(y1) - .9, y1), (xe(y1) + .02, y1), (xe(y0) + .02, y0)]
            tx = dict(mat='wing', f=f, n=np.array((0, 0, 1.)), box=(12.9, 2.9, 17.4, 5.8), res=16)
            out += slab(q, f, (0, 0, 1), g, tx, tx, ((xe(y0) - .9, y0, xe(y1) - .9, y1),), .06)
            out += slab([(xe(y0) - .9, y0), (xe(y1) - .9, y1), (xe(y1) - .5, y1), (xe(y0) - .5, y0)], lambda x, y, s=s: (x, s * y, zt(x, y) + .006), (0, 0, 1), 0, DARK, DARK, (), .001)
    floor = dict(x=np.array([0, 6.2, 12.6, 16.6]), q=np.array([[9, 9, 9, 9], [.15, .13, .1, .3], [5, 5, 5, 5]]), n=60, y0=0)
    for s, n in ((-1, 'l'), (1, 'r')):
        out += door(floor, 7.6, 11.4, s * .06, s * .95, 'y0', {'bay' + n: 1}, top=False)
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


# kamuflaj lekelerinin esikleri (malzeme, parcanin yeri, degerler); lekeler boylece her durusta ayni kalir
CUT = [None]
CUTS = {
    'f-4-phantom': [('body', (8.4, -0.3, 1.5), [0.4534, 0.5915]), ('body', (9.7, 0.8, 1.9), [0.2541, 0.3508]), ('body', (10.1, -1.2, 1.4), [0.4128, 0.5891]),
                    ('glass', (5.7, -0.2, 2.1), [0.3528, 0.4638]), ('wing', (12.2, 3.5, 0.5), [0.243, 0.2734]), ('wing', (11.5, -2.6, 0.5), [0.4662, 0.585]),
                    ('wing', (13, 4.8, 0.7), [0.3744, 0.5189]), ('wing', (13, -4.8, 0.7), [0.4378, 0.531]), ('tail', (18.1, -1.2, 1.4), [0.2883, 0.3789]),
                    ('fin', (17.4, 0, 2.8), [0.3568, 0.4298])],
    'f-15-eagle': [('body', (5.7, 0.4, 1.8), [0.5445]), ('body', (7.5, 1.4, 1.6), [0.5578]), ('body', (8.7, -1.2, 2), [0.8393]),
                   ('body', (13, 0.5, 1.8), [0.5273]), ('glass', (5.8, 0.2, 2.6), [0.5335]), ('wing', (13.4, 3.6, 1.7), [0.2587]),
                   ('wing', (13.4, -3.6, 1.7), [0.4739]), ('tail', (18.1, 2.6, 1.3), [0.427]), ('tail', (18, -2, 1.3), [0.5147]),
                   ('fin', (17.4, 1.6, 3), [0.2764]), ('fin', (17.4, -1.6, 3), [0.5687])],
    'f-16-fighting-falcon': [('body', (6.7, -0.3, 1.9), [0.6567]), ('body', (9.5, -0.7, 1.7), [0.7333]), ('body', (6.1, -0.5, 0.8), [0.818]),
                             ('glass', (4.3, -0.2, 2.4), [0.7001]), ('wing', (10, 2.6, 1.5), [0.5509]), ('wing', (9.8, -2.5, 1.5), [0.6861]),
                             ('tail', (14.1, 2.5, 1.2), [0.536]), ('tail', (14.1, -1.7, 1.3), [0.727]), ('fin', (13.4, 0, 3.2), [0.577])],
    'f-18-hornet': [('body', (5.6, 0.4, 1.5), [0.3787]), ('body', (8.5, 1.3, 1), [0.304]), ('body', (13.3, 0.4, 1.4), [0.553]),
                    ('glass', (4.9, 0.2, 2.2), [0.3852]), ('wing', (10.5, 2.6, 1.6), [0.4415]), ('wing', (10.8, -2.8, 1.6), [0.7026]),
                    ('tail', (15.9, 2, 1), [0.5306]), ('tail', (16.1, -2.4, 0.9), [0.5765]), ('fin', (13.6, 1.3, 2.5), [0.5215]),
                    ('fin', (13.6, -1.3, 2.4), [0.5952])],
    'f-22-raptor': [('body', (5.8, -0.4, 1.7), [0.4114, 0.5409]), ('body', (10.2, -0.8, 1.6), [0.3684, 0.4679]), ('wing', (12.3, 4.2, 1.2), [0.3947, 0.625]),
                    ('wing', (12.6, -3.9, 1.2), [0.4775, 0.5508]), ('tail', (17.6, 2.4, 1.1), [0.6095, 0.7854]), ('tail', (17.3, -2.9, 1), [0.237, 0.2752]),
                    ('fin', (15.2, 2.4, 2.6), [0.3119, 0.4327]), ('fin', (15.2, -2.4, 2.7), [0.2495, 0.2908])],
}


def patches(p, cols, scale, seed, cuts=None):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    v = noise(x / scale + 9, (y + z * .8) / scale + 20, seed) * .7 + noise(x / scale * 2.1, (y + z * .8) / scale * 2.1 + 40, seed + 3) * .3
    out = np.zeros(p.shape)
    cuts = cuts or CUT[0] or np.quantile(v, np.linspace(0, 1, len(cols) + 1)[1:-1])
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
    if mat == 'rail':
        return flat(p, (112, 118, 126))
    if mat == 'inner':
        return flat(p, J.get('inner', (186, 190, 186)))
    if mat.startswith('arm'):
        _, kind, x0 = mat.split(':')
        c = flat(p, ARMS[kind][5])
        for b0, b1, col in ARMS[kind][4]:
            c[((x - float(x0)) / ARMS[kind][0] > b0) & ((x - float(x0)) / ARMS[kind][0] < b1)] = col
        return c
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
        for x0, x1, y0, y1 in J.get('doors', ()):       # karindaki inis takimi kapaklari
            k = (n[..., 2] < -.45) & (x > x0 - .035) & (x < x1 + .035) & (a > y0 - .035) & (a < y1 + .035)
            c[k & ~((x > x0 + .035) & (x < x1 - .035) & (a > y0 + .035) & (a < y1 - .035))] *= .66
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
    'f-4-phantom': dict(build=f4, doors=((2.6, 3.9, 0, .22), (9.6, 11.6, .5, 1.3)), paint=p_f4, frames=(4.45, 5.35, 6.1, 7.0), seams=(3.1, 5.2, 8.8, 12.6), noz=(96, 88, 84),
                        lines=((12.6, 1.3, 12.9, 4.0), (13.1, 4.2, 13.7, 5.7), (10.9, 4.1, 14.1, 4.1)), store=(80, 92, 66)),
    'f-5-freedom-fighter': dict(build=f5, doors=((3.1, 4.6, 0, .2), (7.4, 8.9, .12, .6)), paint=p_f5, frames=(4.35, 5.9), seams=(2.7, 9.6, 12), store=(206, 22, 34),
                                lines=((9.7, 1.0, 9.6, 3.6), (9.7, 2.0, 10.2, 2.0))),
    'f-14-tomcat': dict(build=f14, doors=((3.4, 5.4, 0, .3), (10.4, 12.6, 1.1, 1.65)), paint=p_f14, us=(13.5, 5.0, .55), frames=(4.0, 5.2, 6.3), seams=(3.0, 5.9, 8.2, 11, 14.5), lines=(), ink=(80, 90, 104)),
    'f-15-eagle': dict(build=f15, doors=((4.2, 5.9, 0, .28), (11.2, 12.5, 1.1, 1.6)), paint=p_grey((132, 146, 160), (150, 162, 174), (112, 122, 134), 1.5, [(140, 154, 168), (118, 132, 148)]), us=(13.2, 3.9, .5), frames=(4.5, 7.2), seams=(3.2, 5.6, 9, 12, 15.4),
                       lines=((14.3, 1.6, 14.45, 5.6), (14.3, 3.7, 15.3, 3.9))),
    'f-16-fighting-falcon': dict(build=f16, doors=((5.6, 7.1, 0, .22), (8.5, 10.2, .1, .5)), paint=p_f16, frames=(5.55,), seams=(1.8, 3.2, 5.8, 8.5, 11.4, 13), store=(214, 218, 222),
                                 lines=((10.35, 1.3, 10.55, 4.1), (8.5, 1.7, 10.4, 4.5), (13.6, 1.0, 14.4, 2.9)), tailx=12),
    'f-18-hornet': dict(build=f18, doors=((3.2, 5.4, 0, .26), (10.4, 12.2, .55, 1.05)), paint=p_grey((130, 140, 150), (164, 172, 178), (118, 126, 136), .9, [(142, 152, 160), (120, 130, 141)], None, 11), us=(11.0, 3.3, .45), frames=(4.35, 5.2), seams=(1.5, 3.3, 7.5, 10, 13),
                        lines=((11.9, 1.4, 11.85, 5.4), (9.2, 1.5, 11.0, 5.4), (11.9, 3.6, 12.8, 3.6))),
    'f-22-raptor': dict(build=f22, doors=((4.0, 5.9, 0, .3), (12.1, 13.9, .9, 1.7)), paint=p_f22, us=(12.4, 4.2, .5), frames=(), seams=(1.8, 6.6, 9.8, 13), noz=(70, 72, 78), lines=((14.0, 2.4, 13.2, 6.0), (14.0, 3.9, 15.1, 4.2))),
    'f-35-lightning': dict(build=f35, doors=((2.9, 4.6, 0, .3), (11.3, 12.4, .5, 1.0)), paint=p_f35, us=(10.4, 3.2, .42), frames=(3.0,), seams=(), noz=(80, 78, 82), lines=((11.6, 1.8, 11.0, 5.2), (11.35, 3.4, 12.2, 3.5)), ink=(60, 66, 74)),
    'f-104-starfighter': dict(build=f104, doors=((2.9, 4.2, 0, .2), (8.3, 10.6, .08, .4)), paint=p_f104, frames=(3.35, 4.7), seams=(2.0, 6.3, 8.6, 12.2, 14.2), store=(196, 200, 206), noz=(70, 66, 66),
                              lines=((11.0, .9, 10.75, 3.1), (9.4, .9, 10.25, 3.1))),
    'f-117-nighthawk': dict(build=f117, doors=((3.6, 5.4, 0, .4), (11.7, 13.3, .8, 1.5)), paint=p_f117, frames=(), lines=(), inner=(84, 90, 104)),
})

# az: izleyicinin cevresindeki aci (90 ucagin sol yani, -90 sag yani; 0 burnun onu), el: yukseklik acisi,
# slope: burun-kuyruk cizgisinin ekrandaki egimi, at: resmin sol ust kosesi, sun: gunesin yonu,
# mid: bakilan nokta, lo ve k: duz ucusta resmin sol ust kosesi (metre) ve metre basina piksel
VIEW = {
    'f-4-phantom': dict(az=60, el=36, slope=17, at=(46, 32), sun=(-.35, -.55, .75), sunc=(1.1, .98, .84), sky=(.42, .46, .54), mid=(9.625, 0, 1.95), lo=(-8.95508, -3.74891), k=12.66083),
    'f-5-freedom-fighter': dict(az=60, el=42, slope=16, at=(52, 34), sun=(-.4, -.5, .8), sunc=(1.02, .98, .92), sky=(.42, .45, .52), mid=(7.2, 0, 1.7), lo=(-6.78905, -2.62635), k=16.56575),
    'f-14-tomcat': dict(az=56, el=30, slope=15, at=(44, 34), sun=(-.15, .75, .62), sunc=(1.16, .8, .54), sky=(.42, .4, .5), mid=(9.55, 0, 2.51747), lo=(-8.90327, -4.28894), k=12.11475),
    'f-15-eagle': dict(az=-58, el=34, slope=16, at=(46, 30), sun=(-.4, .5, .8), sunc=(1.0, .98, .94), sky=(.38, .44, .54), mid=(9.715, 0, 2.72476), lo=(-9.84813, -4.46818), k=12.0075),
    'f-16-fighting-falcon': dict(az=60, el=38, slope=17, at=(50, 30), sun=(-.35, -.55, .75), sunc=(1.14, 1.04, .9), sky=(.42, .48, .56), mid=(7.55, 0, 2.625), lo=(-7.00836, -3.65296), k=15.19973),
    'f-18-hornet': dict(az=-62, el=32, slope=14, at=(44, 36), sun=(-.3, .5, .8), sunc=(.94, .95, .96), sky=(.46, .49, .54), mid=(8.55, 0, 2.01065), lo=(-8.57329, -3.43435), k=13.74249),
    'f-22-raptor': dict(az=56, el=34, slope=17, at=(46, 32), sun=(-.5, -.6, .55), sunc=(1.06, .84, .8), sky=(.42, .44, .62), mid=(9.46, 0, 2.16423), lo=(-8.80637, -4.54531), k=12.31474),
    'f-35-lightning': dict(az=-58, el=34, slope=16, at=(50, 32), sun=(-.4, .6, .7), sunc=(1.14, 1.02, .88), sky=(.44, .48, .55), mid=(7.835, 0, 2.02763), lo=(-7.86675, -4.05876), k=14.39461),
    'f-104-starfighter': dict(az=62, el=38, slope=16, at=(42, 34), sun=(-.3, -.5, .8), sunc=(.86, .84, .8), sky=(.36, .4, .47), mid=(7.83, 0, 1.85), lo=(-8.39685, -4.09812), k=14.35086),
    'f-117-nighthawk': dict(az=-54, el=32, slope=14, at=(46, 40), sun=(-.5, .7, .6), sunc=(1.36, 1.48, 1.74), sky=(.6, .66, .88), mid=(9.975, 0, 1.511), lo=(-9.15559, -3.66267), k=12.17888),
}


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


# --- dokular ve yazim ---
def two(v):
    v = max(0, min(4095, int(round(v))))
    return CH[v >> 6] + CH[v & 63]


def cut_of(name, mat, c):
    """Kamuflaj esikleri: ayni malzemeden, yeri en yakin parcanin degeri."""
    best = None
    for m, p, v in CUTS.get(name, ()):
        if m == mat and (best is None or math.dist(p, c) < best[0]):
            best = (math.dist(p, c), v)
    return best and best[1]


def bake(name, mat, P, N):
    CUT[0] = cut_of(name, mat, P.reshape(-1, 3).mean(0))
    c = paint(name, mat, P, N).clip(0, 255)
    CUT[0] = None
    return c


def loft_tex(name, p, res=24):
    P, N = ring(p)
    seg = np.linalg.norm(np.roll(P, -1, 1) - P, axis=2).mean(0)
    v = np.concatenate([[0], np.cumsum(seg)])
    x = p['x']
    w, h = max(2, math.ceil((x[-1] - x[0]) * res)), max(4, math.ceil(v[-1] * res))
    if p['mat'].startswith('arm') or p['mat'] in ('store', 'rail'):
        h = 4
    v = v / v[-1] * h
    tx, tv = x[0] + (np.arange(w) + .5) / w * (x[-1] - x[0]), np.arange(h) + .5
    i = np.clip(np.searchsorted(x, tx) - 1, 0, len(x) - 2)
    j = np.clip(np.searchsorted(v, tv) - 1, 0, p['m'] - 1)
    a = ((tx - x[i]) / (x[i + 1] - x[i]))[None, :, None]
    b = ((tv - v[j]) / (v[j + 1] - v[j]))[:, None, None]
    mix = lambda Q: ((Q[i][:, j] * (1 - a.transpose(1, 0, 2)) + Q[i + 1][:, j] * a.transpose(1, 0, 2)) * (1 - b.transpose(1, 0, 2))
                     + (Q[i][:, (j + 1) % p['m']] * (1 - a.transpose(1, 0, 2)) + Q[i + 1][:, (j + 1) % p['m']] * a.transpose(1, 0, 2)) * b.transpose(1, 0, 2)).transpose(1, 0, 2)
    Pt, Nt = mix(P), mix(N)
    Nt /= np.maximum(np.linalg.norm(Nt, axis=2, keepdims=True), 1e-9)
    return bake(name, p['mat'], Pt, Nt), v


def slab_tex(name, tx):
    if 'one' in tx:
        p, n = tx['one']
        return bake(name, tx['mat'], np.array(p, float).reshape(1, 1, 3), np.array(n, float).reshape(1, 1, 3))
    a0, b0, a1, b1 = tx['box']
    r = tx['res']
    w, h = max(2, math.ceil((a1 - a0) * r)), max(2, math.ceil((b1 - b0) * r))
    P = np.array([[tx['f'](a0 + (i + .5) / r, b0 + (j + .5) / r) for i in range(w)] for j in range(h)], float)
    return bake(name, tx['mat'], P, np.broadcast_to(np.asarray(tx['n'], float), P.shape))


def pack(ix):
    """Satir satir: renk + kosu uzunlugu; '.' + n: ustteki satirin n kez aynisi."""
    out, last, rep = [], None, 0
    flush = lambda: out.append('.' + CH[rep - 1]) if rep else None
    for row in ix:
        s, i = '', 0
        while i < len(row):
            j = i
            while j < len(row) and row[j] == row[i] and j - i < 64:
                j += 1
            s += CH[row[i]] + CH[j - i - 1]
            i = j
        if s == last and rep < 64:
            rep += 1
            continue
        flush()
        out.append(s)
        last, rep = s, 0
    flush()
    return ''.join(out)


def model(name):
    J, vw = JET[name], VIEW[name]
    GRP.clear()
    group()
    parts = J['build']()
    tex, mesh, seen = [], [], {}
    for p in parts:
        if p['k'] == 'g':
            c, v = loft_tex(name, p)
            flag = 1 if p['mat'] in ('glass', 'gold') else 0
            tex.append(c)
            q = ''.join(two((x + 2) * 170) for x in p['x'])
            q += ''.join(two((a + 12) * 170) for r in p['q'] for a in r) + ''.join(two(a * 400 + 2048) for r in p['d'] for a in r) + ''.join(two(a * 8) for a in v)
            mesh.append([1, p['g'], len(tex) - 1, flag, len(p['x']), p['m'], round(p['y0'], 3), p['n'], q])
        else:
            tx = p['tex']
            key = (tx['mat'],) if 'one' in tx else id(tx)
            if key not in seen:
                tex.append(slab_tex(name, tx))
                seen[key] = (len(tex) - 1, tx)
            t = seen[key][0]
            a0, b0, r = (0, 0, 0) if 'one' in tx else (tx['box'][0], tx['box'][1], tx['res'])
            flag = 2 if tx['mat'] == 'fire' else 0
            q = ''.join(two((c + (2, 12, 12)[i]) * 170) for V in p['V'] for i, c in enumerate(V))
            q += ''.join(two((u[0] - a0) * r * 8) + two((u[1] - b0) * r * 8) for u in p['U'])
            q += ''.join(two(i) for t3 in p['T'] for i in t3)
            mesh.append([0, p['g'], t, flag, len(p['V']), len(p['T']), q])
    allc = np.concatenate([c.reshape(-1, 3) for c in tex]).astype('uint8')
    im = Image.fromarray(allc[None]).quantize(62, method=Image.MAXCOVERAGE, dither=Image.NONE)
    ix = np.asarray(im).ravel()
    pal = im.getpalette()[:(int(ix.max()) + 1) * 3]
    T, k = [], 0
    for c in tex:
        h, w = c.shape[:2]
        T.append([w, h, pack(ix[k:k + w * h].reshape(h, w))])
        k += w * h
    R, U, F = basis(vw)
    fl = lambda v, d=4: [round(float(a), d) + 0 for a in v]
    wake = [fl(p['V'][0], 2) for p in parts if p['k'] == 's' and p['tex']['mat'] == 'fire']
    pts = np.concatenate([np.array(p['V']) if p['k'] == 's' else ring(p)[0].reshape(-1, 3) for p in parts if not GRP[p['g']]['store']])
    m = np.abs(pts[:, 1]).max()
    e = pts[np.abs(pts[:, 1]) > m - .05]
    tips = [fl(e[e[:, 1] < 0].mean(0), 2), fl(e[e[:, 1] > 0].mean(0), 2)]
    g = ', '.join('{ up: %d, p: %s, a: %s, s: %s, store: "%s", w: [%s] }' % (q['up'], js(fl(q['p'], 3)), js(fl(q['a'])), js(fl(q['s'])), q['store'], ', '.join('["%s", %g]' % i for i in q['w'].items())) for q in GRP)
    return ('var JET = { cam: %s, mid: %s, x: %g, y: %g, k: %g, sun: %s, sunc: %s, sky: %s, gloss: %g, pal: "%s", wake: %s, tips: %s, grp: [%s], tex: [%s], mesh: [%s] };' % (
        js([fl(v, 5) for v in (R, U, F)]), js(vw['mid']), round(vw['at'][0] - vw['lo'][0] * vw['k'], 3), round(vw['at'][1] - vw['lo'][1] * vw['k'], 3), vw['k'], js(fl(unit(vw['sun']))), js(vw['sunc']), js(vw['sky']),
        J.get('gloss', 26), ''.join('%02x' % v for v in pal), js(wake), js(tips), g, ', '.join('[%d, %d, "%s"]' % tuple(t) for t in T), ', '.join('[' + ', '.join('"%s"' % v if isinstance(v, str) else '%g' % v for v in q) + ']' for q in mesh)))


def js(v):
    return str(list(v) if isinstance(v, tuple) else v).replace(' ', '')


def main():
    only = [a for a in sys.argv[1:] if a in JET]
    wrote = 0
    for name in only or JET:
        code = model(name)
        path = os.path.join(ROOT, 'art', name + '.html')
        s = io.open(path, encoding='utf-8', newline='').read()
        new, n = re.subn(r'var JET = \{.*?\};', lambda m: code, s, flags=re.S)
        if n != 1:
            print('var JET satiri yok:', name)
        elif new != s:
            io.open(path, 'w', encoding='utf-8', newline='').write(new)
            wrote += 1
            print('%-22s %d KB' % (name, len(code) // 1024))
    print(wrote, 'files written')


if __name__ == '__main__':
    main()
