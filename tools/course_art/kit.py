# -*- coding: utf-8 -*-
"""Ders kapaklari icin cizim araci: porselen govdeler, murekkep cizgi, saydam zemin. Birim: 800 x 600."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter
from scipy.spatial import cKDTree

S, W, H = 2, 800, 600
INK = np.array([58, 52, 82]) / 255
C = {k: np.array(v) / 255 for k, v in dict(white=(250, 249, 254), blue=(62, 104, 208), red=(238, 98, 92), green=(136, 214, 170),
                                           purple=(150, 104, 204), lilac=(206, 192, 236), dark=(70, 66, 96), cream=(247, 224, 186)).items()}
LIGHT = np.array([-.5, -.68, .54])


def curve(p, n=24, closed=False):
    """Noktalardan gecen yumusak egri (Catmull-Rom)."""
    p = np.array(p, float)
    q = np.vstack([p[-1], p, p[0], p[1]]) if closed else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, n, endpoint=False)[:, None]
    out = [.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
           for a, b, c, d in zip(q, q[1:], q[2:], q[3:])]
    return np.vstack(out + ([] if closed else [p[-1:]]))


def mask(fn):
    im = Image.new('L', (W * S, H * S)); fn(ImageDraw.Draw(im)); return np.asarray(im, np.float32) / 255


def poly(pts, smooth=False):
    q = curve(pts, closed=True) if smooth else np.array(pts, float)
    return mask(lambda d: d.polygon([tuple(v) for v in q * S], fill=255))


def tube(pts, w0, w1=None, smooth=True):
    q = curve(pts, 40) if smooth else np.vstack([np.linspace(a, b, 60) for a, b in zip(np.array(pts, float), np.array(pts, float)[1:])]); w = np.linspace(w0, w0 if w1 is None else w1, len(q)) / 2 * S

    def fn(d):
        for (x, y), r in zip(q * S, w):
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    return mask(fn)


def oval(cx, cy, rx, ry=None, a=0):
    t = np.linspace(0, 2 * np.pi, 120); ry = rx if ry is None else ry
    x, y, k, s = rx * np.cos(t), ry * np.sin(t), np.cos(a), np.sin(a)
    return poly(np.c_[cx + x * k - y * s, cy + x * s + y * k])


def goo(m, r):
    """Birlesen parcalarin koselerini eritir."""
    return np.clip((gaussian_filter(m, r * S) - .5) * 14 + .5, 0, 1)


def around(m, pad):
    """Maskenin cevresi: hesap yalniz burada yapilir."""
    ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0))
    if not len(ys): return np.s_[0:1, 0:1]
    pad = int(pad * S); return np.s_[max(ys[0] - pad, 0):ys[-1] + pad + 1, max(xs[0] - pad, 0):xs[-1] + pad + 1]


class Art:
    def __init__(s):
        s.rgb = np.ones((H * S, W * S, 3), np.float32); s.a = np.zeros((H * S, W * S), np.float32); s.rng = np.random.default_rng(4)
        g = s.rng.normal(size=s.a.shape).astype(np.float32); g = gaussian_filter(g, (.6 * S, 3.2 * S)); s.grain = g / g.std()

    def put(s, m, col, alpha=1.0, at=None):
        """m tuval boyunda ya da at diliminde; col renk ya da renk dizisi."""
        if at is None:
            at = around(m, 0); m = m[at]; col = col[at] if getattr(col, 'ndim', 1) == 3 else col
        m = m * alpha; A = s.a[at]; n = A + m - A * m; t = (m / np.maximum(n, 1e-4))[..., None]
        s.rgb[at] = s.rgb[at] * (1 - t) + col * t; s.a[at] = n

    def tone(s, c, v):
        """v 0 golge .. 1 isik; beyaz porselen leylak golgeye iner."""
        c = C[c] if isinstance(c, str) else np.array(c); white = c.min() > .9
        lo = np.array([.60, .57, .74]) if white else c * .52 + np.array([.05, .03, .12]); hi = np.ones(3) if white else c * .5 + .5
        mid = np.array([.925, .915, .965]) if white else c
        v = np.clip(v, 0, 1)[..., None]
        return np.where(v < .55, lo + (mid - lo) * (v / .55) ** .8, mid + (hi - mid) * (np.maximum(v - .55, 0) / .45) ** 1.5).astype(np.float32)

    def ink(s, m, w=1.5, alpha=.95):
        at = around(m, w + 4); m = m[at]
        d = np.where(m >= .5, distance_transform_edt(m >= .5), distance_transform_edt(m < .5))
        s.put(np.clip(w * S / 2 * (1 + .12 * np.clip(s.grain[at], -1.5, 1.5)) - d + .75, 0, 1), INK, alpha, at)

    def shape(s, m, c='white', r=14, ink=1.4, flat=0.0, shadow=0, soft=1.6, gloss=False):
        """Sisirilmis govde: kenar yuvarlakligi r, flat duz yuzeyin isigi."""
        full, at = m, around(m, 6 + shadow * 4); m = m[at]
        d = distance_transform_edt(m > .5) / (r * S); h = np.sqrt(np.clip(1 - (1 - np.clip(d, 0, 1)) ** 2, 0, 1)) * r * S
        h = gaussian_filter(h, soft * S); gy, gx = np.gradient(h); n = np.sqrt(gx ** 2 + gy ** 2 + 1)
        v = (-gx * LIGHT[0] - gy * LIGHT[1] + LIGHT[2]) / n; b = gaussian_filter(m, r * 1.1 * S); by, bx = np.gradient(b)
        v = .42 + .6 * v - (bx * LIGHT[0] + by * LIGHT[1]) * r * S * .55 + flat + .012 * s.grain[at]
        if shadow:
            sh = gaussian_filter(np.roll(m, (int(shadow * S), int(shadow * .6 * S)), (0, 1)), shadow * .6 * S)
            s.rgb[at] *= 1 - .34 * sh[..., None] * np.array([1, 1, .72])
        s.put(m, s.tone(c, v * .86), 1, at)
        if gloss: s.put(gaussian_filter(np.clip((v - .98) * 9, 0, 1) * m, .5 * S), np.ones(3), .75, at)
        if ink: s.ink(full, ink)

    def line(s, pts, w=1.3, c=INK, alpha=.9, smooth=True):
        s.put(tube(pts, w, w, smooth), C[c] if isinstance(c, str) else c, alpha)

    def shade(s, m, k=.25):
        """Yumusak golge; yalniz cizilmis yere duser."""
        s.rgb = s.rgb * (1 - k * (m * (s.a > .3))[..., None] * np.array([1, 1.02, .7]))

    def puddle(s, pts, c='lilac', alpha=.75):
        m = poly(pts, True); s.put(m, s.tone(c, .55 + .05 * s.grain), alpha); s.ink(m, .9, .55)

    def box(s, x, y, w, h, dx, dy, c):
        """Uc yuzlu kutu: on yuz (x,y,w,h), ust ve sag yuz (dx,dy) kadar geriye."""
        f = poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)]); t = poly([(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w, y)])
        r = poly([(x + w, y), (x + w + dx, y - dy), (x + w + dx, y + h - dy), (x + w, y + h)])
        g = np.linspace(0, 1, H * S)[:, None]
        for m, v in ((r, .3), (t, .86), (f, .58)): s.put(m, s.tone(c, v + .035 * s.grain + .1 * (.5 - g))); s.ink(m, 1.3)

    def ball(s, x, y, r, c, shadow=0): s.shape(oval(x, y, r), c, r=r, ink=1.4, gloss=True, shadow=shadow)

    def snake(s, pts, w, spots=('blue', 'green', 'red'), tail=.3, z=None, step=54, n=60, neck=.72):
        """Piton govdesi. z(i, u) buyuk olan parca uste gelir. Basin yerini ve yonunu verir."""
        q = curve(pts, n); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; T = L[-1]
        k = np.linspace(0, T, int(T * 1.2)); q = np.c_[np.interp(k, L, q[:, 0]), np.interp(k, L, q[:, 1])]; u = k / T
        wid = w * np.clip((u / tail), .1, 1) ** .6 * np.where(u > .9, 1 - (1 - neck) * ((u - .9) / .1), 1)
        d = np.gradient(q, axis=0); d /= np.hypot(*d.T)[:, None]
        zz = np.zeros(len(q)) if z is None else np.array([z(i, v) for i, v in zip(q, u)])
        s.put(oval(*q[0], wid[0] / 2 + .6), INK)
        own = np.full(s.a.shape, -1e6, np.float32); cut = max(12, int(14)); parts = [range(i, min(i + cut + 1, len(q))) for i in range(0, len(q) - 1, cut)]
        parts.sort(key=lambda r: (zz[r[0]] + zz[r[-1]]) / 2)
        for r in parts:
            i = np.array(r); lo, hi = max(i[0] - 6, 0), min(i[-1] + 7, len(q)); c = q[lo:hi]; R = wid[i].max() / 2 + 12
            x0, y0 = np.maximum(((q[i].min(0) - R) * S).astype(int), 0); x1, y1 = np.minimum(((q[i].max(0) + R) * S).astype(int), (W * S, H * S))
            if x1 <= x0 or y1 <= y0: continue
            yy, xx = np.mgrid[y0:y1, x0:x1]; P = np.c_[xx.ravel(), yy.ravel()] / S
            dist, j = cKDTree(c).query(P, distance_upper_bound=R + 4); j = np.minimum(j, len(c) - 1); dist = np.where(np.isfinite(dist), dist, 999); j += lo; rel = P - q[j]; t = d[j]; side = rel[:, 0] * -t[:, 1] + rel[:, 1] * t[:, 0]; along = (rel * t).sum(1)
            half = wid[j] / 2; e = side / half; inn = (np.abs(along) < 4) & (dist < 900) & (j >= i[0]) & (j <= i[-1])
            sh = (yy.shape); ok = (inn & (np.abs(e) <= 1)).reshape(sh); sl = np.s_[y0:y1, x0:x1]
            ins = np.clip((half - np.abs(side)) * S + .5, 0, 1) * inn
            near = np.clip(1 - (dist - half) / 11, 0, 1) * (np.abs(e) > 1); other = np.abs(own[sl].ravel() - k[j]) > w * 1.3
            g = (.42 * near ** 1.6 * other * (own[sl].ravel() > -1e5)).reshape(sh); s.rgb[sl] *= 1 - g[..., None] * np.array([1, 1, .72])
            nx, ny, nz = e * -t[:, 1], e * t[:, 0], np.sqrt(np.clip(1 - e ** 2, 0, 1))
            v = .06 + .86 * np.clip(.5 + .5 * (nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]), 0, 1)
            v += .012 * np.sin((k[j] + side) * 1.5) * np.sin((k[j] - side) * 1.5) * 2
            col = s.tone('white', v.reshape(sh)); a = k[j] / step; f = np.abs(a % 1 - .5) * 2; num = a.astype(int) % len(spots)
            edge = (1 - f) * 1.25 - .28 - np.abs(e) * .72 - 30 * np.maximum(np.maximum(.07 - u[j], u[j] - .94), 0)
            body = 1
            for n_, name in enumerate(spots):
                m = (np.clip(edge * w / 2 * S / 1.6, 0, 1) * (num == n_) * body).reshape(sh)[..., None]; col = col * (1 - m) + s.tone(name, v.reshape(sh)) * m
            rim = (np.clip(1.1 - np.abs(edge) * w / 2 / 1.0, 0, 1) * body * .8).reshape(sh)[..., None]; col = col * (1 - rim) + INK * rim
            line = np.clip((1.3 - (half - np.abs(side))) * S * .6 + .2, 0, 1).reshape(sh)[..., None]; col = col * (1 - line) + INK * line
            m = ins.reshape(sh)[..., None]; A = s.a[sl]; na = A + m[..., 0] - A * m[..., 0]; tt = m[..., 0] / np.maximum(na, 1e-4)
            s.rgb[sl] = s.rgb[sl] * (1 - tt[..., None]) + col * tt[..., None]; s.a[sl] = na; own[sl] = np.where(ok, k[j].reshape(sh), own[sl])
        return q[-1], np.arctan2(d[-1][1], d[-1][0])

    def head(s, p, a, k, flip=1, tongue=True):
        """Yandan bas: p boyun, a yon, k boy. flip -1 basin ustunu ceviren isaret."""
        def at(L): x, y = np.array(L, float).T * k; y = y * flip; return np.c_[p[0] + x * np.cos(a) - y * np.sin(a), p[1] + x * np.sin(a) + y * np.cos(a)]
        if tongue:
            for e in ((1.62, .02), (1.6, .24)): s.line(at([(1.0, .12), (1.22, .17), (1.42, .13), e]), k * .055, 'red', 1)
        m = poly(at([(-.12, -.27), (.12, -.36), (.42, -.45), (.72, -.34), (1.0, -.13), (1.1, .06), (1.0, .2), (.66, .3), (.3, .37), (-.12, .27), (-.2, 0)]), True)
        s.shape(m, 'white', r=k * .3, ink=1.6, shadow=2)
        s.line(at([(1.08, .08), (.84, .13), (.6, .11), (.38, .15), (.27, .06)]), 1.5)
        s.put(poly(at([(-.02, -.3), (.2, -.38), (.36, -.42), (.3, -.22), (.12, -.14), (-.05, -.16)]), True), C['blue'], .8)
        x, y = at([(.58, -.13)])[0]; s.shape(oval(x, y, k * .135), 'white', r=k * .1, ink=1.2); x, y = at([(.61, -.12)])[0]
        s.put(oval(x, y, k * .085), C['blue']); s.put(oval(x, y, k * .05), INK); s.put(oval(x - k * .03, y - k * .035, k * .025), np.ones(3))
        s.line(at([(.42, -.26), (.56, -.31), (.72, -.24)]), 1.8); s.put(oval(*at([(.98, -.06)])[0], k * .025), INK)

    def image(s):
        im = np.dstack([np.clip(s.rgb, 0, 1), np.clip(s.a, 0, 1)]); return Image.fromarray((im * 255).astype(np.uint8), 'RGBA').resize((W, H), Image.LANCZOS)
