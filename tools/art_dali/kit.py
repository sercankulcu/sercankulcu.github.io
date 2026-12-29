"""Dali galerisinin (/art/dali/) piksel resimleri icin cizim takimi.

Resim SS kat buyuk bir tuvalde yumusak kenarli maskelerle cizilir; save() her STEP x STEP noktayi
bir piksele indirir (288 birimlik en 384 piksel olur), sinirli bir palete ceker ve
images/art/dali/<ad>.png olarak ZOOM kat buyutup yazar.
"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter
SS, STEP, ZOOM = 4, 3, 3
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "images", "art", "dali")
def rgb(c):
    c = c.lstrip("#"); return np.array([int(c[i:i+2], 16) for i in (0, 2, 4)], float) / 255
def curve(points, closed=False, n=14):
    p = np.array(points, float)
    q = np.vstack([p[-1], p, p[0], p[1]]) if closed else np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]])
    out = []
    for i in range(1, len(q)-2):
        a, b, c, d = q[i-1:i+3]; t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(p[-1:])
    return np.vstack(out)
class Canvas:
    def __init__(s, w, h, seed=7):
        s.w, s.h, s.W, s.H = w, h, w*SS, h*SS
        s.px = np.zeros((s.H, s.W, 3)); s.rng = np.random.default_rng(seed)
        s.Y, s.X = np.mgrid[0:s.H, 0:s.W].astype(float)/SS
    def _draw(s, fn):
        im = Image.new("L", (s.W, s.H), 0); fn(ImageDraw.Draw(im)); return np.asarray(im, float)/255
    def poly(s, pts, smooth=False):
        p = curve(pts, True) if smooth else np.array(pts, float)
        return s._draw(lambda d: d.polygon([tuple(v) for v in p*SS], fill=255))
    def ellipse(s, cx, cy, rx, ry, angle=0):
        a = np.radians(angle); dx, dy = s.X-cx, s.Y-cy
        u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        return np.clip((1-np.sqrt((u/rx)**2+(v/ry)**2))*min(rx, ry)*SS+.5, 0, 1)
    def bump(s, cx, cy, rx, ry, h, angle=0):
        a = np.radians(angle); dx, dy = s.X-cx, s.Y-cy
        u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        return h*np.exp(-(u/rx)**2-(v/ry)**2)
    def stroke(s, pts, width=1, smooth=True):
        p = curve(pts, False, 24) if smooth and len(pts) > 2 else np.array(pts, float)
        def fn(d):
            for a, b in zip(p[:-1], p[1:]):
                for t in np.linspace(0, 1, max(2, int(np.hypot(*(b-a)[:2])*SS/1.5))):
                    q = a*(1-t)+b*t; r = max((q[2] if len(q) > 2 else width)*SS/2, .5); x, y = q[0]*SS, q[1]*SS
                    d.ellipse([x-r, y-r, x+r, y+r], fill=255)
        return s._draw(fn)
    def noise(s, sy=6, sx=None):
        sx = sy if sx is None else sx
        n = gaussian_filter(s.rng.random((s.H, s.W)), (sy*SS/2, sx*SS/2), mode="wrap")
        return np.clip((n-n.mean())/(n.std()*5)+.5, 0, 1)
    def fill(s, m, color, alpha=1.0):
        a = (m*alpha)[..., None]; c = rgb(color) if isinstance(color, str) else color
        s.px = s.px*(1-a)+c*a
    def mul(s, m, f):
        s.px = s.px*(1-m[..., None]*(1-f))
    def ramp(s, v, stops):
        pos = [k[0] for k in stops]; col = np.array([rgb(k[1]) for k in stops])
        return np.stack([np.interp(v, pos, col[:, i]) for i in range(3)], -1)
    def vgrad(s, y0, y1, stops, m=None):
        s.fill(((s.Y >= y0) & (s.Y < y1)).astype(float) if m is None else m, s.ramp((s.Y-y0)/(y1-y0), stops))
    def blur(s, m, r): return gaussian_filter(m, r*SS)
    def light(s, z, l):
        gy, gx = np.gradient(z, 1/SS); n = np.stack([-gx, -gy, np.ones_like(z)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
        l = np.array(l, float); return n @ (l/np.linalg.norm(l))
    def solid(s, m, stops, light=(-.6, -.7, .55), round=8, bump=None, alpha=1.0):
        d = distance_transform_edt(m > .5)/SS; t = np.clip(d/round, 0, 1)
        z = gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*round, SS*.6+round*.08*SS)
        if bump is not None: z = z+bump
        s.fill(m, s.ramp(np.clip((s.light(z, light)*.5+.5-.15)/.85, 0, 1), stops), alpha)
    def shift(s, m, dx, dy):
        o = np.zeros_like(m); dx, dy = int(dx*SS), int(dy*SS); H, W = m.shape
        o[max(dy,0):H+min(dy,0), max(dx,0):W+min(dx,0)] = m[max(-dy,0):H+min(-dy,0), max(-dx,0):W+min(-dx,0)]; return o
    def save(s, name, colors=112, dither=.012):
        path = os.path.join(OUT, name+'.png')
        h, w = s.H//STEP, s.W//STEP
        im = np.clip(s.px[:h*STEP, :w*STEP].reshape(h, STEP, w, STEP, 3).mean((1, 3)), 0, 1); flat = im.reshape(-1, 3)
        rng = np.random.default_rng(1); some = flat[rng.choice(len(flat), 14000, replace=False)]; c = some[:colors].copy(); W = np.array([.55, .8, .45])
        near = lambda v: np.concatenate([(((p[:, None]-c[None])*W)**2).sum(-1).argmin(1) for p in np.array_split(v, len(v)//8000+1)])
        for _ in range(16):
            k = near(some)
            for j in range(colors):
                m = k == j; c[j] = some[m].mean(0) if m.any() else some[rng.integers(len(some))]
        b = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
        t = np.tile(b, (h//4+1, w//4+1))[:h, :w, None]
        k = near((im+t*dither*2).reshape(-1, 3)).astype(np.uint8).reshape(h, w)
        o = Image.fromarray(k.repeat(ZOOM, 0).repeat(ZOOM, 1), "P"); o.putpalette((np.clip(c, 0, 1)*255).round().astype(np.uint8).tobytes()); o.save(path, optimize=True)
        print(name, w, h, os.path.getsize(path)//1024, "KB")
