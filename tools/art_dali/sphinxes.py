"""The Three Sphinxes of Bikini (1947) uzerine: arkadan gorulen uc bas, bos ova; yuksekten bakis bizim."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
from kit import Canvas, SS, curve, rgb
c = Canvas(224, 288, seed=5); L = np.array([-.66, -.52, .54]); L /= np.linalg.norm(L); H = 74

# ---- gok: sari isik, agir bulutlar ----
w = (c.noise(4, 26)-.5)*22
c.fill(np.ones_like(c.X), c.ramp((c.Y+w)/H, [(0, "#5f6f74"), (.25, "#8b9384"), (.5, "#c2b57c"), (.75, "#e8cf7c"), (1, "#fbeeb0")]))
n = c.noise(7, 24)*.72+c.noise(2.4, 8)*.28; lit = np.clip(.5+(n-c.shift(n, 2.6, 3))*6, 0, 1); a = np.clip((n-.46)*4, 0, 1)*np.clip(1.15-c.Y/H, 0, 1)
c.fill(a*(c.Y < H), c.ramp(lit, [(0, "#4d585c"), (.5, "#8f8f7c"), (1, "#f6e3a0")]), .8)
c.fill(np.clip(1-np.hypot((c.X-34)/70, (c.Y-50)/30), 0, 1)*(c.Y < H), "#fff4c0", .75)

# ---- uzak daglar ----
def ridge(pts, y1, lo, hi, amp):
    m = c.poly(list(curve(pts, False, 5))+[(230, y1), (-6, y1)])
    z = c.noise(5, 6)*amp+c.noise(1.6, 2.4)*amp*.10; v = np.clip(c.light(z, (-.7, -.4, .6))*.8+.1, 0, 1)
    c.fill(m, c.ramp(v, [(0, lo), (1, hi)]))
ridge([(-6, 65), (14, 61), (30, 64), (52, 59), (70, 63), (96, 66), (124, 62), (146, 56), (160, 58), (178, 52), (196, 57), (212, 54), (230, 60)], H+1, "#7d8c92", "#c3c1a0", 9)
ridge([(-6, 70), (30, 69), (64, 71), (110, 71.5), (150, 68), (176, 65), (200, 67), (230, 64)], H+1, "#6d6f62", "#c0ab74", 7)

# ---- ova ----
c.vgrad(H, 288, [(0, "#eeda98"), (.10, "#e0c078"), (.3, "#cfa75c"), (.6, "#b28546"), (1, "#7d562c")])
depth = np.clip((c.Y-H)/214, 0, 1)
far, mid, near = c.noise(.35, 8), c.noise(.9, 14), c.noise(2.2, 24)
c.px *= 1+((far*(1-depth)+mid*.5+near*depth*1.2-.5-.25-depth*.35)*.24*(c.Y > H))[..., None]
c.fill(c.blur(((c.Y > H-1) & (c.Y < H+2)).astype(float), 1.2), "#fbeeb8", .6)

def shade(m, r, a, col="#3c2a1e"): c.fill(c.blur(m, r)*(c.Y > H), col, a)
rng = np.random.default_rng(3)

def puffs(cx, cy, k, outline, sizes, seed, squash=.92, warp=1.):
    """Bas bicimindeki kitleyi buyukten kucuge kumelerle kabartir; yukseklik haritasi ve maske verir."""
    r = np.random.default_rng(seed); O = np.array([(cx+x*k, cy+y*k) for x, y in outline]); base = c.poly(O, True)
    D = lambda m: distance_transform_edt(m > .5)/SS
    def domed(m): d = D(m); R = d.max(); return np.sqrt(np.clip(1-(1-np.clip(d/R, 0, 1))**2, 0, 1))*R
    d = D(base); top = np.where(base > .5, domed(base), -99.)
    wx, wy = [(c.noise(q*k)-.5)*q*k*.75*warp for q in (7, 7)]   # kenarlar yuvarlak kalmasin
    for size, count, lift in sizes:
        s = size*k; ys, xs = np.nonzero(d > s*.18); pick = []; tries = 0; old = top.copy()
        while len(pick) < count and tries < count*8:
            tries += 1; i = r.integers(len(ys)); p = (xs[i]/SS, ys[i]/SS)
            if not pick or ((np.array(pick)-p)**2).sum(1).min() > (s*.62)**2: pick.append(p)
        for px, py in pick:
            rr = s*r.uniform(.65, 1.25); x0, x1 = [int(np.clip((px+e*rr*1.4)*SS, 0, c.W-1)) for e in (-1, 1)]; y0, y1 = [int(np.clip((py+e*rr*1.4)*SS, 0, c.H-1)) for e in (-1, 1)]
            sl = np.s_[y0:y1+1, x0:x1+1]; q = 1-((c.X[sl]+wx[sl]-px)/rr)**2-((c.Y[sl]+wy[sl]-py)/(rr*squash))**2
            h = np.where(q > 0, max(old[int(py*SS), int(px*SS)], 0)+lift*rr*(np.sqrt(np.clip(q, 0, 1))-.55), -99); top[sl] = np.maximum(top[sl], h)
    m = gaussian_filter((top > -50).astype(float), 1.1); return m, np.where(top > -50, top, 0), domed(gaussian_filter(m, 2.*SS*k)), base

def paint(m, z, dome, stops, soft, mix=.55, dark=.5):
    zs = gaussian_filter(z, soft*SS); v = np.clip(c.light(zs, L), 0, 1)*(1-mix)+np.clip(c.light(gaussian_filter(dome, 4*SS*soft+4), L), 0, 1)*mix
    cav = np.clip((gaussian_filter(zs, 2.2*SS)-zs)*.5, 0, 1); c.fill(m, c.ramp(np.clip(v-cav*dark, 0, 1), stops))

GROUND = lambda y: c.px[int(min(y, 286)*SS), ::8].mean(0)
CLOUD = [(0, "#4b4138"), (.22, "#7f705c"), (.42, "#b3a283"), (.62, "#ded0aa"), (.8, "#f6ecd0"), (1, "#fffdf2")]
SKIN = [(0, "#3f2a1e"), (.28, "#7d573c"), (.52, "#b98a5f"), (.76, "#e3bc8a"), (1, "#fbe6bd")]
LEAF = [(0, "#1c2114"), (.25, "#3c4522"), (.5, "#6a7434"), (.75, "#a3a34e"), (1, "#e0d684")]

# arkadan bas: tepe genis, kulak hizasinda en dolgun, ensede daralir
HEAD = [(0, -46), (17, -43), (30, -32), (35, -16), (35, -4), (41, 0), (40, 12), (32, 17), (26, 26), (17, 34), (6, 37), (-6, 37), (-17, 33), (-26, 25), (-32, 16), (-40, 11), (-41, -1), (-35, -5), (-34, -18), (-28, -34), (-15, -43)]

def neckmask(cx, cy, k):
    P = lambda p: [(cx+x*k, cy+y*k) for x, y in p]
    return c.poly(P([(-19, 12), (-18.5, 28), (-18, 42), (-20, 52), (-29, 60), (-43, 65), (-54, 71), (-60, 80), (-40, 86), (-10, 88), (20, 88), (46, 85), (62, 78), (55, 70), (43, 64), (30, 59), (21, 51), (18.5, 41), (19, 27), (19, 12)]), True), P

def human(cx, cy, k, seed, sizes, haze=0.):
    b4 = c.px.copy()
    # uzun golge saga ve biraz one duser
    gx, gy = cx, cy+82*k
    sh = np.maximum(c.poly([(gx-20*k, gy-2*k), (gx+20*k, gy-6*k), (gx+118*k, gy+9*k), (gx+112*k, gy+29*k), (gx+10*k, gy+5*k)]), c.ellipse(gx+142*k, gy+23*k, 48*k, 15*k, 9))
    shade(sh, 1.6*k+.3, .62); shade(c.ellipse(gx+4*k, gy, 46*k, 6*k), 2.5*k, .45)
    m, P = neckmask(cx, cy, k)
    bp = lambda x, y, rx, ry, h, a=0: c.bump(cx+x*k, cy+y*k, rx*k, ry*k, h*k, a)
    # gergin ense: iki kas sutunu, ortada oluk, yanlarda kiris
    b = bp(-9, 40, 6.5, 26, 1.9, -2)+bp(9, 40, 6.5, 26, 1.9, 2)-bp(0, 38, 4, 22, .9)+bp(0, 62, 3.6, 3, 1.6)+bp(-27, 66, 20, 6, 3.4, -24)+bp(27, 66, 20, 6, 3.4, 24)-bp(0, 78, 5, 12, 1.6)
    c.solid(m, SKIN, L, 15*k, bump=b)
    c.fill(m*np.clip((c.Y-(cy+72*k))/(14*k), 0, 1), GROUND(cy+84*k), .85)     # taban topraga karisir
    hm, z, dome, base = puffs(cx, cy, k, HEAD, sizes, seed)
    c.fill(c.blur(c.shift(hm, 2*k, 7*k), 3*k)*m, '#6b452d', .62)
    paint(hm, z, dome, CLOUD, .42*k+.12, .5, .45)
    c.fill(hm*np.clip((c.Y-(cy+8*k))/(34*k), 0, 1), "#c08a58", .26)     # yerden sicak yansima
    if haze:
        ch = np.maximum(m, hm); c.fill(ch, "#eed9a0", haze)

# ---- 3. bas, uzakta: ayni bulut ----
human(92, 87, .31, 21, [(14, 16, .9), (8, 50, .9)], .16)

# ---- 2. bas: iki agac ----
cx, cy, k = 170, 141, .66; T = lambda p: [(cx+q[0]*.8*k, cy+q[1]*k)+tuple(v*k for v in q[2:]) for q in p]; gy = cy+80*k
for dx in (-14, 15):
    c.fill(c.blur(c.stroke([(cx+dx*k, gy, 9*k), (cx+(dx+80)*k, gy+12*k, 8*k)], smooth=False), .8), "#3c2a1e", .55)
shade(np.maximum(c.ellipse(cx+108*k, gy+17*k, 44*k, 13*k, 8), c.ellipse(cx+90*k, gy+15*k, 26*k, 9*k)), 1.3, .55)
BARK = [(0, "#22170f"), (.4, "#5c4229"), (.7, "#9c7a4c"), (1, "#e6c88c")]
tr = [c.stroke(T(q)) for q in ([(-29, 82, 3), (-22, 78, 11), (-17, 68, 9), (-15, 54, 7.4), (-17, 40, 7), (-14, 26, 6.4), (-8, 14, 5)], [(-15, 40, 5), (-22, 26, 4), (-26, 14, 3)], [(-14, 78, 6), (-9, 82, 2)],
                                    [(30, 82, 3), (24, 78, 11), (18, 67, 8.6), (16, 53, 7.2), (18, 39, 6.8), (15, 25, 6), (8, 12, 5)], [(17, 40, 5), (24, 27, 4), (28, 16, 3)], [(17, 78, 6), (11, 83, 2)])]
tm = np.maximum.reduce(tr); c.solid(tm, BARK, L, 3, bump=c.noise(2.4, .8)*1.8)
c.mul(tm*np.clip(1-(c.Y-(cy+26*k))/(22*k), 0, 1), .4)
hm, z, dome, base = puffs(cx, cy, k, HEAD, [(13, 22, .9), (6.5, 90, .9), (2.8, 420, 1.0)], 8)
paint(hm, z+c.noise(.45)*.9, dome, LEAF, .1, .5, .7)

# ---- 1. bas, yakinda ----
human(76, 176, 1.12, 4, [(15, 20, .85), (8.5, 75, .9), (4.6, 190, .8)])
c.mul(np.clip((c.Y-250)/60, 0, 1), .72)
c.save("sphinxes")
