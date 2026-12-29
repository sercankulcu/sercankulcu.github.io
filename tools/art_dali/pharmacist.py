"""The Pharmacist of Ampurdan Seeking Absolutely Nothing (1936) uzerine: bos ova, bir ayagi tasta duran eczaci, uzakta tek bir kisi, iri bulutlar."""
import numpy as np
from kit import Canvas as _C, SS, curve
from scipy.ndimage import distance_transform_edt, gaussian_filter
class Canvas(_C):  # yalniz maskenin kapladigi pencerede calisir, hizlidir
    def box(s, m, pad=0):
        y = np.flatnonzero(m.any(1)); x = np.flatnonzero(m.any(0))
        if not len(y): return None
        return slice(max(y[0]-pad, 0), y[-1]+pad+1), slice(max(x[0]-pad, 0), x[-1]+pad+1)
    def ellipse(s, cx, cy, rx, ry, angle=0):
        o = np.zeros((s.H, s.W)); r = max(rx, ry)+1; q = slice(max(int((cy-r)*SS), 0), max(int((cy+r)*SS)+2, 0)), slice(max(int((cx-r)*SS), 0), max(int((cx+r)*SS)+2, 0))
        a = np.radians(angle); dx, dy = s.X[q]-cx, s.Y[q]-cy; u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        o[q] = np.clip((1-np.sqrt((u/rx)**2+(v/ry)**2))*min(rx, ry)*SS+.5, 0, 1); return o
    def bump(s, cx, cy, rx, ry, h, angle=0):
        o = np.zeros((s.H, s.W)); r = max(rx, ry)*2.8; q = slice(max(int((cy-r)*SS), 0), max(int((cy+r)*SS), 0)), slice(max(int((cx-r)*SS), 0), max(int((cx+r)*SS), 0))
        a = np.radians(angle); dx, dy = s.X[q]-cx, s.Y[q]-cy; u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        o[q] = h*np.exp(-(u/rx)**2-(v/ry)**2); return o
    def blur(s, m, r):
        q = s.box(m, int(r*SS*4)+2); o = np.zeros_like(m)
        if q: o[q] = gaussian_filter(m[q], r*SS)
        return o
    def fill(s, m, color, alpha=1.0):
        if not isinstance(color, str): return _C.fill(s, m, color, alpha)
        q = s.box(m)
        if q: a = (m[q]*alpha)[..., None]; s.px[q] = s.px[q]*(1-a)+s.ramp(np.zeros(1), [(0, color), (1, color)])[0]*a
    def solid(s, m, stops, light=(-.6, -.7, .55), round=8, bump=None, alpha=1.0):
        q = s.box(m, int(round+6)*SS)
        if not q: return
        w = m[q]; t = np.clip(distance_transform_edt(w > .5)/SS/round, 0, 1)
        z = gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*round, SS*.6+round*.08*SS)
        if bump is not None: z = z+bump[q]
        a = (w*alpha)[..., None]; s.px[q] = s.px[q]*(1-a)+s.ramp(np.clip((s.light(z, light)*.5+.35)/.85, 0, 1), stops)*a
c = Canvas(288, 176, seed=33); L = np.array([-.70, -.42, .57]); L /= np.linalg.norm(L); H = 98
def line(pts, h, r=.8): return c.blur(c.stroke(pts), r)*h
# ---- gok ----
c.vgrad(0, H, [(0, "#174f8c"), (.35, "#3f86b4"), (.65, "#86b6bd"), (.86, "#d2d6ac"), (1, "#f3dc98")])
n = c.noise(11, 20)*.6+c.noise(4.5, 8)*.3+c.noise(1.8, 3)*.13
# buyuk bulut kutleleri: soldan saga yukselen iki kume
mass = c.bump(66, 40, 56, 17, .46, -10)+c.bump(196, 26, 62, 13, .44, 8)+c.bump(258, 60, 44, 9, .34)+c.bump(132, 74, 70, 5, .24)
cl = np.clip((n+mass-.70)*6, 0, 1)*(c.Y < H); cv = np.clip(c.light(c.blur(n+mass*.6, 1)*36, (-.72, -.55, .42))*.85+.12, 0, 1)
c.fill(cl, c.ramp(cv, [(0, "#50586a"), (.35, "#8b8b90"), (.62, "#d3bf9f"), (.84, "#fbe6b8"), (1, "#fffbe8")]), .96)
# ---- daglar ----
def ridge(pts, stops, s, y1=104):
    m = c.poly(list(curve(pts))+[(288, y1), (0, y1)]); v = np.clip(c.light(c.noise(8*s, 9*s)*30*s+c.noise(3*s, 4*s)*5*s, (-.75, -.5, .45))*.85+.1, 0, 1); c.fill(m, c.ramp(v, stops)); return m
ridge([(0, 88), (22, 82), (44, 86), (70, 76), (92, 70), (112, 75), (134, 84), (160, 88), (196, 90), (240, 88), (288, 91)], [(0, "#5a7590"), (.5, "#849bA6"), (1, "#c5c6b0")], .8)
ridge([(0, 95), (40, 92), (84, 94), (130, 96), (176, 95), (210, 90), (232, 82), (250, 78), (268, 83), (288, 86)], [(0, "#594a44"), (.45, "#9a7a58"), (.75, "#d2ab70"), (1, "#f7dfa2")], .8)
# ---- ova ----
c.vgrad(H, 176, [(0, "#ecd08a"), (.10, "#d3a85f"), (.32, "#ab7a3e"), (.62, "#7b5029"), (1, "#3d2616")])
G = (c.Y > H).astype(float); dep = np.clip((c.Y-H)/78, .02, 1)
c.px *= 1+((c.noise(.7, 6)-.5)*.30*G)[..., None]
for t, col, a in (((c.noise(1.1, 20)), "#f6dc9c", .5), ((c.noise(1.4, 26)), "#6b4726", .5)): c.fill(G*np.clip((t-.58)*4, 0, 1)*np.clip(1.15-dep, 0, 1), col, a)
# uzaktaki koy: beyaz evler, can kulesi
def town(d):
    for x, y, w, h in ((132, 99, 5, 3), (137, 99, 4, 4.4), (141.4, 99, 6, 3), (147, 99, 2.6, 9), (150, 99, 7, 3.6), (157, 99, 4, 5), (161.4, 99, 6, 2.8), (170, 99, 4, 3), (54, 98.6, 5, 2.4), (60, 98.6, 3, 3.6)): d.rectangle([x*SS, (y-h)*SS, (x+w)*SS, y*SS], fill=255)
tw = c._draw(town); c.fill(tw, "#fff0c4"); c.fill(tw*(((c.X*1.0) % 4.6) > 3.1), "#a97f56", .85); c.fill(c.poly([(146.6, 90.2), (148.3, 87.4), (150, 90.2)]), "#b0623a")
def trees(d):
    r = np.random.default_rng(2)
    for x in np.r_[r.uniform(100, 131, 12), r.uniform(175, 226, 16), r.uniform(4, 50, 12)]: s = r.uniform(.8, 1.7); d.ellipse([(x-s*1.4)*SS, (99-s*1.6)*SS, (x+s*1.4)*SS, 99.6*SS], fill=255)
c.fill(c._draw(trees), "#5b5a36", .9)
# ---- taslar ----
RK = [(0, "#22150f"), (.35, "#5e4128"), (.6, "#a27a48"), (.82, "#dcb878"), (1, "#fff0c0")]
def shadow(pts, w=1, a=.6): c.fill(c.blur(c.poly(pts, True), w)*G, "#24140e", a)
def rock(pts, s, sl=2.4, r=6):
    m = c.poly(pts, True); x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y1 = max(p[1] for p in pts); h = y1-min(p[1] for p in pts)
    shadow([(x0+2, y1-1), (x1-2, y1-h*.4), (x1+h*sl, y1+h*.10), (x1+h*sl*.8, y1+h*.26), (x0+(x1-x0)*.5, y1+1.4*s)], .5*s)
    c.solid(m, RK, L, r, bump=-np.abs(c.noise(6*s, 7*s)-.5)*26*s+c.noise(2.6*s, 3.4*s)*2.2*s)
rock([(92, 107), (96, 103.6), (102, 104), (105, 107.6), (98, 109)], .5, 2.4, 2); rock([(236, 113), (241, 108), (250, 107), (257, 111), (254, 115), (240, 116)], .6, 2.2, 3)
rock([(16, 128), (20, 119), (32, 115), (44, 119), (47, 127), (38, 131), (22, 131)], .9, 2, 5)
def peb(d):
    r = np.random.default_rng(9)
    for i in range(90): q = r.uniform(.05, 1)**1.4; y = H+4+q*70; s = .3+q*1.3; x = r.uniform(0, 288); d.ellipse([(x-s)*SS, (y-s*.55)*SS, (x+s)*SS, (y+s*.55)*SS], fill=255)
pb = c._draw(peb); c.fill(c.shift(pb, 1.6, .5), "#26160e", .5); c.solid(pb, RK, L, 1)
# ---- uzakta yalniz bir kisi ----
shadow([(121, 112.4), (124, 111.8), (140, 113.2), (141, 114), (124, 113.6)], .3, .6)
c.fill(np.maximum.reduce([c.stroke([(121, 112.6, 1.2), (121.6, 107, 1.7)], smooth=False), c.stroke([(123.4, 112.6, 1.2), (122.2, 107, 1.7)], smooth=False), c.stroke([(121.8, 107.4, 2.8), (122, 102.6, 2.9)], smooth=False), c.ellipse(122.1, 99.6, 1.25, 1.6)]), "#2b1f1e")
# ---- eczaci: sagda, sakalli, koyu uzun ceketli, bir ayagi tasta, yere bakar ----
x0, y0 = 206, 160; k = 1.06; P = lambda q: [(x0+p[0]*k, y0+p[1]*k)+tuple(w*k for w in p[2:]) for p in q]
shadow(P([(4, 0), (14, -3), (50, 1), (84, 6), (88, 9), (60, 8), (20, 4)]), 1.2, .62)
rock(P([(-34, 3), (-33, -9), (-25, -17), (-12, -17), (-3, -10), (-2, 0), (-10, 5), (-26, 6)]), 1.2, 1.2, 7)
SU = [(0, "#0a080b"), (.4, "#1f1b20"), (.68, "#40373a"), (.86, "#75645a"), (1, "#c4a884")]; TR = [(0, "#171110"), (.4, "#46382f"), (.68, "#80684f"), (.86, "#c3a57a"), (1, "#f6deac")]
FL = [(0, "#3a211a"), (.4, "#8c5f48"), (.65, "#c99b77"), (.85, "#e3bb8b"), (1, "#f2d5a8")]; SH = [(0, "#080607"), (.5, "#2b2322"), (1, "#a08a70")]
# sag (yerdeki) bacak
c.solid(c.stroke(P([(5, -48, 13), (9, -28, 10.6), (10, -10, 8.4), (10, -3, 8)])), TR, L, 5, bump=line(P([(5, -44), (8, -24), (8, -4)]), 1.8)+line(P([(12, -26), (11, -20), (13, -14)]), 1.4)); c.solid(c.poly(P([(5.4, -4), (14.6, -4), (15.6, 1.6), (8, 2.6), (-2, 2.2), (0, -.6)]), True), SH, L, 2.4)
# tastaki bacak
c.solid(c.stroke(P([(1, -48, 13), (-8, -42, 12.4), (-17, -39, 11.4), (-19, -30, 9.6), (-19.4, -21, 8)])), TR, L, 5, bump=line(P([(-1, -46), (-14, -40), (-18, -24)]), 1.8)+line(P([(-12, -36), (-17, -32), (-14, -28)]), 1.6)); c.solid(c.poly(P([(-23.6, -22), (-15, -22), (-14.4, -16.4), (-22, -15.4), (-31.6, -15.8), (-29.6, -18.6)]), True), SH, L, 2.4)
# arka kol: sirta gider
coat = c.poly(P([(-7, -86), (0, -90), (9, -88), (15, -80), (17, -66), (16, -52), (19, -38), (19, -29), (11, -27), (7, -36), (1, -40), (-7, -35), (-9, -42), (-7, -54), (-9, -66), (-9, -78)]), True)
c.solid(coat, SU, L, 9, bump=line(P([(-3, -84), (-4, -66), (-3, -44)]), 2.4, 1)+line(P([(4, -84), (8, -62), (12, -34)]), 2.4, 1.2)+line(P([(12, -72), (10, -58), (15, -40)]), 2, 1)+c.bump(*P([(-3, -72)])[0], 5, 8, 2))
c.fill(c.poly(P([(-6.4, -86), (-1, -87.6), (-4.8, -73)])), "#eadfc4"); c.fill(c.poly(P([(-5.4, -85), (-3, -85), (-3.4, -76), (-4.8, -73)])), "#1a1214"); c.fill(c.stroke(P([(-1, -88, .8), (-4.6, -72, .9), (-5.4, -52, .8)])), "#0f0b0c", .8)
for q in (-66, -60, -54): c.fill(c.ellipse(*P([(-3.2, q)])[0], .7, .7), "#d9b87c", .8)
# on kol: dirsek arkada, el dizin ustunde
arm = c.stroke(P([(8, -82, 9.4), (13, -70, 8.4), (8, -58, 7.4), (-4, -51, 6), (-10, -48.6, 5)])); c.fill(c.blur(c.shift(arm, .6, 2.2), 1)*np.maximum(coat, 0), "#0d0909", .55); c.solid(arm, SU, L, 4, bump=line(P([(9, -76), (9, -62), (0, -54)]), 1.8)+line(P([(14, -72), (10, -64)]), 1.4))
hm = np.maximum.reduce([c.ellipse(*P([(-13.4, -47)])[0], 3.6, 2.7, 160)]+[c.stroke(P([(-14.6+i*.5, -47.6+i*1.2, 1.8), (-18.4+i*.8, -45.6+i*1.2, 1.5)])) for i in range(4)]); c.fill(c.blur(c.shift(hm, .4, 1.6), .7), "#1a100d", .4); c.solid(hm, FL, L, 2, bump=sum(line(P([(-14.6+i*.5, -47.6+i*1.2), (-18.4+i*.8, -45.6+i*1.2)]), .8, .3) for i in range(4)))
# bas: profil, yere egik
A = np.radians(-14); T = lambda q: P([(-1.5+(x*np.cos(A)-y*np.sin(A)), -97+(x*np.sin(A)+y*np.cos(A)))+tuple(r) for x, y, *r in q])
c.solid(c.stroke(P([(1.4, -95, 8), (2, -86, 8.6)])), FL, L, 3); c.solid(c.stroke(P([(-3.4, -87.4, 2.4), (2, -86.4, 2.8), (6.4, -87.4, 2)])), [(0, "#8d816e"), (1, "#fff6de")], L, 1.2)
hd = c.poly(T([(-6.6, -10), (-1, -13), (6, -12), (9, -6), (8.4, 1), (5, 6), (-1, 9), (-5.6, 8), (-6.6, 4.6), (-7.2, 2.6), (-9.8, 1.2), (-9.4, -.6), (-7.4, -3.4), (-7.8, -5.4), (-7.6, -8)]), True)
bp = lambda x, y, rx, ry, h: c.bump(*T([(x, y)])[0], rx*k, ry*k, h)
c.solid(hd, FL, L, 6, bump=-bp(-5.4, -3, 1.8, 1.2, 1.8)+bp(-3.6, 1, 2.4, 2, 1)+bp(-6.4, -5.6, 1.6, 1, 1)+bp(3.4, -.6, 1.2, 2, 1.8))
HR = [(0, "#1d1512"), (.45, "#54443a"), (.75, "#97806a"), (1, "#e6d0aa")]
c.solid(c.poly(T([(-4, -11.4), (1, -14), (7, -12.6), (10, -6), (9, 2), (6, 4.6), (4.8, 1), (4.6, -4), (1.6, -6), (.6, -9)]), True), HR, L, 2.6, bump=c.noise(1.4, .5)*1.6)
beard = c.poly(T([(-7.4, 4), (-4.4, 3), (0, 3.6), (4, 1), (5.6, 4), (3, 10), (-2, 15), (-6.4, 17), (-8.4, 13), (-8, 8)]), True); c.solid(beard, HR, L, 3, bump=c.noise(1.5, .5)*2)
c.fill(c.stroke(T([(-8, 5.6, .6), (-5, 5.6, .7)])), "#5a2c22"); c.fill(c.stroke(T([(-6.6, -2.8, .9), (-4, -2.6, .6)])), "#20130f"); c.fill(c.stroke(T([(-8, -5, .9), (-4, -5.4, .8)])), "#3a2a22")
c.mul(np.clip((c.Y-146)/50, 0, 1), .6)
c.save("pharmacist", colors=140)
