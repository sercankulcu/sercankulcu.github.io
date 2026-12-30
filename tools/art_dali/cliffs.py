"""Penya-segats / Cliffs (1926) uzerine: Norfeu Burnunun dik okra kayaliklari, sakin deniz, onde duz kayalikta oturan kucuk insan."""
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from kit import Canvas, SS, curve
from figure import Fig, V
c = Canvas(288, 196, seed=31); L = np.array([-.62, -.52, .59]); L /= np.linalg.norm(L); HZ = 84
line = lambda p: list(curve(p, False, 10))
# ---- gok ----
c.vgrad(0, HZ, [(0, "#2f5fae"), (.35, "#5f8cc6"), (.75, "#a9c0d6"), (1, "#d8d6cc")])
s = c.noise(1.5, 40); w = np.clip((s-.50)*3.2, 0, 1)*np.clip(1.15-c.Y/38, 0, 1); c.fill(w, "#f2f2ee", .8)
b = np.zeros_like(c.X)
for x, y, rx, ry, h in ((262, 70, 44, 20, 1), (246, 52, 26, 17, .95), (276, 42, 28, 18, .95), (232, 74, 24, 12, .8), (290, 60, 30, 26, 1), (214, 80, 26, 8, .6)): b = np.maximum(b, c.ellipse(x, y, rx, ry)*h)
b = c.blur(b, 3.4)+(c.noise(8, 12)-.5)*.35; m = np.clip((b-.32)*2.6, 0, 1)*(c.Y < HZ); sh = np.clip(c.light(c.blur(m, 2.5)*13+c.noise(7, 10)*8, (-.7, -.6, .5)), 0, 1); c.fill(m, c.ramp(sh, [(0, "#a9a5ae"), (.5, "#d9d0c4"), (1, "#fbf3e2")]), .92)
# ---- deniz ----
c.vgrad(HZ, 196, [(0, "#7d9fc4"), (.12, "#5c82b2"), (.4, "#3e618f"), (.75, "#2c4a72"), (1, "#20375a")])
c.fill(c.poly(line([(206, HZ), (222, HZ-2.6), (240, HZ-1.8), (262, HZ-4), (288, HZ-3)])+[(288, HZ+.4), (206, HZ+.4)]), "#7c93b0")
r = c.noise(.7, 11); c.px *= (1+(r-.5)*.22*np.clip((c.Y-HZ)/60, 0, 1))[..., None]
# ---- kaya dokusu: catlaklarla ayrilan duz yuzler ----
def cells(sx, sy, seed, warp=.8):
    g = np.random.default_rng(seed); wx = (c.noise(sy*.4, sx*2.2)-.5)*sx*warp*1.5; wy = (c.noise(sx*2, sx*2.6)-.5)*sy*warp*.5
    u, v = (c.X+wx)/sx, (c.Y+wy)/sy; n = int((288/sx+4)*(196/sy+4)); p = g.uniform((-2, -2), (288/sx+2, 196/sy+2), (n, 2))
    d, i = cKDTree(p).query(np.stack([u.ravel(), v.ravel()], 1), k=2); d, i = d.reshape(*u.shape, 2), i[:, 0].reshape(u.shape); return g.normal(size=(n, 3))[i], (d[..., 1]-d[..., 0])*sx
big, mid, sml = cells(13, 52, 1), cells(5.2, 24, 2), cells(2, 7.5, 3)
OCH = [(0, "#1d0f0a"), (.2, "#4d2a16"), (.42, "#8b4f22"), (.62, "#bf7a30"), (.8, "#dea650"), (1, "#f6d893")]
OLI = [(0, "#1c1a10"), (.3, "#4a3f24"), (.6, "#7f6f3c"), (.85, "#ab9658"), (1, "#d8c587")]
SHA = [(0, "#120d0e"), (.3, "#332320"), (.6, "#5e4231"), (.85, "#866042"), (1, "#a87f56")]
def rock(m, n0, stops, tx=(big, mid, sml), k=(.42, .30, .16), crack=.8, gain=1., mix=.6):
    """n0 yuzun baktigi yon; hucreler yonu biraz oynatir."""
    n = np.zeros(m.shape+(3,))+np.array(n0, float)
    for (q, e), a in zip(tx, k): n = n+q*np.array([a, a*.55, 0])
    n /= np.linalg.norm(n, axis=-1, keepdims=True); v = np.clip((n@L)*.62+.30, 0, 1)*gain; cs = np.clip((c.noise(11, 8)-.30)*2.1, .06, 1)
    for (q, e), a in zip(tx, (1.1, .5, .22)): v = v*(1-crack*cs*np.exp(-(e/a)**2)*(.8 if a > .4 else .4))
    v = v+tx[1][0][..., 2]*.025*gain; base = c.ramp(np.clip(v, 0, 1), stops); hue = np.clip(.5+tx[0][0][..., 2]*.3+(c.noise(9, 4)-.5), 0, 1)*mix
    c.fill(m, base*(1-hue[..., None]*.35)+c.ramp(np.clip(v, 0, 1), OLI)*hue[..., None]*.35)
    return m
# ---- burun: ust duzluk, on yuz bloklari, golgedeki uc yuzu ----
top = c.poly([(14, 34), (30, 29), (44, 27), (60, 28.5), (76, 25), (92, 26), (108, 21), (124, 22), (140, 20.5), (154, 24), (166, 25), (178, 30), (190, 35), (190, 50), (14, 60)]); land = top.copy()
rock(top, (-.1, -.9, .45), OLI, (cells(18, 3.4, 5), cells(8, 2, 6), sml), (.3, .25, .15), .45, .78, .2)
end = c.poly([(160, 37), (172, 34), (182, 31.5), (190, 35), (193, 47), (198, 58), (199, 74), (205, 90), (206, 104), (213, 118), (219, 135), (160, 135)]); rock(end, (.75, -.1, .5), SHA, gain=1.55); land = np.maximum(land, end)
B = [([(14, 52), (24, 47), (38, 45), (50, 46), (60, 43), (64, 135), (14, 135)], (-.15, -.15, .9), 1.),
     ([(100, 38), (114, 34), (128, 35.5), (142, 33), (156, 36), (165, 35), (167, 52), (170, 74), (169, 94), (174, 112), (178, 135), (98, 135)], (-.30, -.12, .9), 1.02),
     ([(56, 47), (68, 41), (80, 42.5), (92, 37), (103, 38), (104, 60), (107, 82), (106, 104), (110, 135), (58, 135), (60, 100), (57, 70)], (-.05, -.2, .95), 1.06)]
for p, n, g in B:
    m = c.poly(p); c.mul(c.blur(c.shift(m, 2.4, 1), 1.2)*land, .45); rock(m, n, OCH, gain=g); land = np.maximum(land, m)
    e = c.stroke([(x, y+.5, .9) for x, y in p if y < 53], smooth=False)*m; c.fill(e, "#f0d592", .55)
# orta sekiler: koseli raflar, altlari golgeli
for p in ([(142, 63), (149, 59), (156, 57.5), (167, 52), (167.5, 55), (158, 61), (150, 62.6)], [(63, 75), (73, 70.5), (86, 72), (103, 67.5), (104, 70), (92, 74.5), (78, 74)], [(108, 90), (113, 86.5), (120, 87), (128, 82), (129, 84.4), (121, 90.4), (114, 90)]):
    m = c.poly(p); c.mul(c.blur(c.shift(m, 1.4, 5), 1.6)*land, .5); rock(m, (-.15, -.8, .55), OCH, (mid, sml, sml), (.3, .2, .1), .4, 1.05, .1); c.fill(c.stroke([(x, y+.3, .7) for x, y in p[:4]], smooth=False), "#f4dc9e", .28)
def jag(p, q=.9):
    """Kirik cizgi: kaya catlagi duz gitmez."""
    g = np.random.default_rng(int(p[0][0]*7)); t = np.linspace(0, len(p)-1, len(p)*4); a = np.array(p, float); o = np.stack([np.interp(t, range(len(p)), a[:, i]) for i in range(a.shape[1])], 1); o[1:-1, 0] += g.normal(0, q, len(o)-2); o[:, 2] *= g.uniform(.45, 1.1, len(o)); return c.stroke(o, smooth=False)
# derin yariklar
for p in ([(105, 38, .8), (104, 56, 2), (108, 78, 2.6), (106, 102, 3.4), (110, 130, 3)], [(57, 48, .6), (59, 66, 1.6), (56, 86, 2.2), (60, 108, 2.6), (58, 130, 2)], [(140, 36, .4), (137, 50, 1), (141, 74, 1.4), (138, 92, .8)], [(84, 42, .4), (86, 60, .9), (82, 80, 1.2), (85, 100, .7)], [(184, 40, .5), (187, 62, 1.4), (190, 88, 1.8), (196, 112, 1)]): m = jag(p); c.fill(m, "#140a08", .86); c.fill(c.shift(m, 1.1, 0)*land*(1-m), "#f0c983", .22)
# egik gun golgesi: soldaki yakin kayaligin golgesi
g = c.poly([(0, 30), (40, 30), (58, 52), (74, 66), (96, 92), (108, 112), (128, 134), (0, 134)]); g = c.blur(g, .9)*land; c.px = c.px*(1-g[..., None]*.70)+c.px*np.array([.72, .80, 1.05])*g[..., None]*.28
# ---- dipteki bloklar ----
def slabs(L_, stops, gain):
    global land
    for p, n in L_:
        m = c.poly(p); c.mul(c.blur(c.shift(m, 1.6, .5), 1.1)*land, .4); rock(m, n, stops, (mid, sml, sml), (.35, .22, .1), .6, gain); land = np.maximum(land, m); q = np.array(p); t = q[np.argsort(q[:, 0])]; t = [(x, y+.4, .7) for x, y in p[:len(p)//2]]; c.fill(c.stroke(t, smooth=False)*m, "#e8c483", .4)
slabs([([(112, 122), (118, 108), (128, 101), (141, 104), (147, 116), (150, 132), (110, 132)], (-.3, -.3, .8)), ([(142, 124), (152, 114), (163, 113), (172, 121), (178, 133), (140, 133)], (-.2, -.45, .8))], OCH, 1.)
slabs([([(170, 127), (180, 119), (194, 116), (206, 121), (224, 135), (222, 134), (170, 134)], (.2, -.7, .6)), ([(92, 128), (100, 120), (112, 122), (126, 128), (130, 134), (90, 134)], (-.2, -.6, .7))], SHA, 1.25)
# uc onundeki iki kaya
for p, n in (([(232, 126), (236, 118), (240, 112), (244, 114), (249, 120), (254, 127), (252, 128.4), (233, 128.4)], (-.3, -.3, .8)), ([(256, 127), (260, 122.6), (265, 124.6), (268, 128), (256, 128.4)], (-.3, -.3, .8))): slabs([(p, n)], OCH, .95)
# ---- soldaki yakin kayalik, golgede ----
near = c.poly([(0, 0), (6, 2), (10, 9), (17, 14), (19, 28), (25, 40), (25, 58), (31, 72), (32, 90), (39, 104), (42, 120), (52, 135), (58, 139), (0, 143)]); c.mul(c.blur(c.shift(near, 3, 0), 2.5)*land, .5); rock(near, (.35, -.1, .8), SHA, gain=1.3); land = np.maximum(land, near); c.fill(jag([(12, 10, .6), (10, 40, 1.6), (17, 76, 1.8), (15, 110, 2.4), (24, 140, 2)]), "#0d0808", .85)
# ---- suda yansima ----
wl = 134; Yr = np.clip((2*wl-c.Y)*SS, 0, c.H-1).astype(int); jx = np.clip(c.X*SS+(c.noise(.6, 9)-.5)*34, 0, c.W-1).astype(int); rf, ra = gaussian_filter(c.px, (SS*1.3, SS*.5, 0))[Yr, jx], land[Yr, jx]
f = np.clip(1.25-(c.Y-130)/34, 0, 1)*(1-land)*(c.Y > 127)*ra; c.px = c.px*(1-f[..., None]*.86)+rf*np.array([.78, .70, .62])*f[..., None]*.86
c.fill(c.blur(land, .8)*(1-land)*(c.Y > 126), "#0f1826", .5)
s = c.noise(.5, 14); c.fill(np.clip((s-.63)*4, 0, 1)*(1-land)*np.clip((c.Y-100)/40, 0, 1), "#9db4cf", .28)
# ---- ondeki basamakli duz kayalar: aydinlik ust duzlem, koyu kirik alin ----
fl = (cells(30, 2, 11), cells(11, 1, 12), cells(3.4, 1.2, 13)); al = (cells(5, 5, 14), cells(2.4, 3.4, 15), sml); FG = [(0, "#1a1210"), (.3, "#4a362c"), (.55, "#7d614c"), (.8, "#b19472"), (1, "#dcc096")]; g = np.random.default_rng(6)
def edge(x0, x1, y, a, st, sl=0.):
    o, x = [(x0, y)], x0
    while x < x1:
        x += g.uniform(*st); h = y+sl*(x-x0)+g.normal(0, a); o += [(x, h)]
        if g.random() < .45: o += [(x+g.uniform(.6, 1.8), h+g.uniform(-1.6, 1.6)*a)]
    return o
for x0, x1, yb, yf, sl, h, k in ((132, 300, 156, 164, -.012, 6, .84), (92, 206, 169, 174.6, .03, 6, .80), (158, 300, 172.6, 182, .024, 8, .90), (54, 172, 184, 190, -.016, 9, .86), (188, 300, 191, 195.6, -.01, 9, .92)):
    bk = [(x0+7, yb+3)]+edge(x0+15, x1-26, yb, .5, (8, 20), sl); fr = edge(x0, x1-14, yf, 1.1, (5, 15), sl); up = c.poly(bk+fr[::-1]); fa = c.poly(fr+[(x, y+h) for x, y in fr[::-1]]); al_ = np.maximum(up, fa)
    c.fill(c.blur(c.shift(al_, -1.2, 3.2), 1.2)*(1-al_), "#0a1220", .78); rock(up, (-.12, -.80, .55), FG, fl, (.2, .2, .14), .6, k, .12); rock(fa, (.1, .35, .9), FG, al, (.4, .3, .1), .6, .62, .1)
    c.mul(c.blur(c.shift(fa, 0, 2.4), 1)*fa, .8); c.fill(c.stroke([(x, y-.1, .7) for x, y in fr], smooth=False), "#f0d9ac", .55)
# ---- oturan kucuk insan: sirti yari donuk, kayaliga bakar ----
px, py, H = 204, 158.6, 45; F = V(-.80, 0, -.60); S = V(-.60, 0, .80); U = V(0, -1, 0); P = lambda f, a, r=0: V(px, py, 0)+F*f+U*a+S*r
c.fill(c.blur(c.poly([(px-14, py+.4), (px+4, py-.6), (px+34, py+3.4), (px+36, py+5.6), (px+4, py+4), (px-12, py+3)], True), .7), "#120c10", .62)
f = Fig(c, (-.62, -.52, .59), 1); f.mat("skin", [(0, "#5a3020"), (.3, "#a5694a"), (.55, "#d99f78"), (.8, "#f3cda6"), (1, "#fff0d6")]); f.mat("hair", [(0, "#120a08"), (.5, "#3a2116"), (1, "#7d5232")])
u = H/150; f.group(2*u+.3); pe = P(0, 2.9)
for r in (-1, 1): f.ball(pe+S*r*1.7+F*-.3, 2.75, "skin")
ch = P(2.2, 13.4); f.bone(pe+U*.6, ch, [2.9, 2.55, 3.1, 3.2], "skin", bow=F*-1.1, flat=(F, .72)); f.bone(P(2, 15.2, -3.1), P(2, 15.2, 3.1), [1.45, 1.6, 1.45], "skin"); hd = P(3.6, 20.4)
f.bone(P(2.2, 15.4), P(3, 18.4), [1.3, 1.15], "skin")
for r, k in ((-1, 9.4), (1, 8.2)):
    kn = P(k, 11.2+(r < 0)*.5, r*1.9); an = P(k+3+(r > 0)*.8, 1.3, r*1.6); f.bone(pe+S*r*1.8+F*.6, kn, [2.5, 2.1, 1.6], "skin"); f.bone(kn, an, [1.5, 1.6, .95], "skin"); f.bone(an, an+F*3+U*-.4, [.95, .7], "skin")
    el = P(6.4, 9.2, r*4.1); f.bone(P(2, 15, r*3.5), el, [1.3, 1.2, 1.05], "skin"); f.bone(el, P(11.6, 7.6, r*.8), [1.1, .8], "skin")
f.group(.8); f.ball(hd, (2.5, 3, 2.6), "skin"); f.ball(hd-F*.5+U*.5, (2.75, 2.95, 2.8), "hair"); f.ball(hd-F*2.5+U*-.1, 1.45, "hair")
f.draw(ao=.8)
c.save("cliffs")
