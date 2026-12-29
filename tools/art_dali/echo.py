"""Morphological Echo (1936) uzerine: masada uc yiyecek, ovada uc insan, ufukta uc yapi; capraz bakis, ayni bicim uc boyda."""
import numpy as np
from scipy.ndimage import distance_transform_edt
from kit import Canvas, SS, curve
c = Canvas(288, 212, seed=5); L = np.array([-.66, -.46, .58]); L /= np.linalg.norm(L); H = 88
# her cizginin ortak dis bicimi (x -1..1, y yukari 0..1)
MID = [(-1, 0), (-1, .18), (-.86, .38), (-.66, .58), (-.44, .73), (-.33, .86), (-.22, .98), (-.02, 1), (.11, .89), (.14, .77), (.40, .66), (.64, .47), (.84, .25), (1, .05), (1, 0)]
LONG = [(-.98, 0), (-1, .3), (-.94, .62), (-.82, .92), (-.64, 1), (-.5, .82), (-.42, .60), (-.2, .46), (.02, .48), (.2, .62), (.36, .58), (.55, .38), (.8, .25), (1, .13), (1, 0)]
at = lambda P, x, y, w, h: [(x+a*w, y-b*h) for a, b in P]
def cast(m, y, slope, length, a):
    """Nesnenin golgesi yerde saga dogru uzar."""
    ys = np.nonzero(m > .5)[0]; hh = y-ys.min()/SS; k = np.clip((c.Y-y)/slope, 0, None); sx = c.X-k*length; sy = y-k
    ok = (c.Y >= y-.3) & (k < hh) & (sx >= 0); i = np.clip((sy*SS).astype(int), 0, c.H-1); j = np.clip((sx*SS).astype(int), 0, c.W-1)
    out = np.zeros_like(m); out[ok] = m[i, j][ok]; c.fill(c.blur(out, .7), "#2a1a1c", a)

# ---- gok ----
wv = (c.noise(4, 50)-.5)*16
c.fill(np.ones_like(c.X), c.ramp((c.Y+wv)/H, [(0, "#3f5f78"), (.3, "#6c8a93"), (.6, "#b0b299"), (.82, "#e6cd8c"), (1, "#f8e2a0")]))
s1 = c.noise(2.2, 26); c.fill(np.clip((s1-.56)*3.4, 0, 1)*(c.Y < H-8), "#f3dfb0", .5); s2 = c.noise(2, 30); c.fill(np.clip((s2-.6)*3, 0, 1)*(c.Y < H-14), "#4a5a6c", .4)
# ---- ova ----
c.vgrad(H, 166, [(0, "#ecd08a"), (.05, "#d9b168"), (.3, "#bb8848"), (.7, "#94623a"), (1, "#6d4329")])
c.px *= 1+((c.noise(.7, 9)-.5)*.17*(c.Y > H))[..., None]

# ==== arka: duvar, dag, kule ====
STONE = [(0, "#5b4240"), (.35, "#94705a"), (.62, "#cda574"), (.85, "#f2d79c"), (1, "#fff0c4")]
BY = 95; XW, XM, XT = 31, 109, 190
mt = c.poly(at(MID, XM, BY, 45, 63), True)*(c.Y < BY); cast(mt, BY, .07, 1.2, .42)
rk = c.noise(13, 6)*34+c.noise(5, 2.6)*7+c.noise(1.6, 1.4)*1.3; c.solid(mt, STONE, L, 24, bump=rk+c.bump(XM-8, BY-20, 17, 60, 9, 12)); c.mul(c.blur(c.poly([(XM+4, BY-58), (XM+16, BY-42), (XM+30, BY-28), (XM+46, BY), (XM+14, BY), (XM+18, BY-16), (XM+5, BY-34)]), 1.5)*mt, .80); c.fill(mt*np.clip((c.Y-BY+12)/12, 0, 1), "#c99c62", .55)
# duvar: ayni cizgi ama kirik koseli, tas orgulu
W = [(-1, 0), (-1, .74), (-.93, .74), (-.93, .92), (-.80, .92), (-.80, 1.02), (-.62, .98), (-.60, .82), (-.50, .80), (-.48, .60), (-.36, .58), (-.34, .46), (-.05, .44), (-.04, .52), (.12, .53), (.13, .64), (.33, .62), (.35, .48), (.50, .46), (.52, .34), (.74, .32), (.76, .22), (.95, .2), (1, .1), (1, 0)]
m = c.poly(at(W, XW, BY, 26, 27)); back = np.maximum.reduce([c.shift(m, .5*i, -.35*i) for i in range(1, 7)])*(c.Y < BY); al = np.maximum(m, back)
cast(al, BY, .07, 1.2, .42); c.fill(back, "#7c5a49")
rows = np.floor((BY-c.Y)/3.4); q = c.X+rows*3.7+np.sin(rows*5.1)*2; joint = np.clip(1-np.minimum(q % 6.8, (BY-c.Y) % 3.4)/.75, 0, 1); tone = np.sin(rows*12.99+np.floor(q/6.8)*78.2)*43758.5; tone -= np.floor(tone)
c.fill(m, c.ramp(np.clip(.52+tone*.2+(c.noise(1.5)-.5)*.3, 0, 1), STONE)); c.fill(m*joint, "#6e4d3d", .6); c.fill(np.clip(m-c.shift(m, .8, .8), 0, 1), "#fff0c0", .75)
# kule: genis dip, dar govde, tasan tepe
def prof(P, x, y, w, h): p = curve(P); return [(x+a*w, y-b*h) for a, b in p]+[(x-a*w, y-b*h) for a, b in p[::-1]]
def round_shade(m, x, half, stops, extra=0.):
    u = np.clip((c.X-x)/half, -1, 1); c.fill(m, c.ramp(np.clip((u*L[0]+np.sqrt(1-u*u)*L[2])*.62+.30+extra, 0, 1), stops))
hw = lambda P, y, w, h: np.maximum(np.interp((y-c.Y)/h, [q[1] for q in P], [q[0] for q in P])*w, .5)
T = [(1, 0), (.92, .05), (.62, .16), (.44, .30), (.38, .44), (.40, .56), (.52, .62), (.80, .66), (.82, .80)]
X = XT; box = lambda a, b, d, e: c.poly([(X+a, BY-b), (X+a, BY-e), (X+d, BY-e), (X+d, BY-b)])
tm = c.poly(prof(T, X, BY, 14, 58)); mer = np.maximum.reduce([box(a-1.5, 45.8, a+1.5, 49) for a in (-10, -5, 0, 5, 10)]); tu = box(-4, 46, 4, 54); roof = c.poly([(X-5.2, BY-54), (X, BY-61), (X+5.2, BY-54)])
tall = np.maximum.reduce([tm, mer, tu, roof]); cast(tall, BY, .07, 1.2, .42)
course = .10*np.clip(1-((BY-c.Y) % 3.4)/.7, 0, 1); nz = (c.noise(1.4, 2)-.5)*.35
round_shade(tu, X, 4, STONE, nz-course); round_shade(roof, X, 5.2, [(0, "#4c2a25"), (.5, "#a25a3a"), (1, "#eaa869")]); round_shade(mer, X, 12, STONE, .05); round_shade(tm, X, hw(T, BY, 14, 58), STONE, nz-course)
for a, b, r in ((-1.2, 26, .9), (-3, 41, .9), (3, 41, .9), (0, 50, .9)): c.fill(box(a-r, b, a+r, b+3.4), "#38211f")
c.fill(c.poly([(X-2.4, BY), (X-2.4, BY-6), (X, BY-8.6), (X+2.4, BY-6), (X+2.4, BY)]), "#38211f")
c.fill(np.maximum.reduce([tall, al, mt]), "#dcc08c", .16)

# ==== orta: uzanan kadin, oturan dadi, ayakta kadin (kucuk, ovada) ====
SKIN = [(0, "#5d3527"), (.4, "#a9714f"), (.7, "#dda981"), (1, "#ffe6c4")]; HAIR = [(0, "#1c100d"), (.5, "#4a2a1c"), (1, "#a56c3e")]
WHITE = [(0, "#5c5560"), (.35, "#9c938f"), (.65, "#d9cdb8"), (1, "#fffbe8")]; BLUE = [(0, "#1a2234"), (.4, "#374a63"), (.7, "#66829a"), (1, "#bfd2d0")]; RED = [(0, "#3a1414"), (.4, "#7e2c24"), (.7, "#b9553a"), (1, "#f0a876")]
S = lambda p: c.stroke([(x+q[0]*K, y-q[1]*K)+tuple(w*K for w in q[2:]) for q in p]); P = lambda p: c.poly([(x+a*K, y-b*K) for a, b in p], True); E = lambda a, b, r, t: c.ellipse(x+a*K, y-b*K, r*K, t*K)
fold = lambda ls, h, w: sum(c.blur(S(q), w*K)*h*K for q in ls); so = lambda m, s, r, b=None: c.solid(m, s, L, r*K, bump=b)
# uzanan
x, y, K = 48, 128, .84
skirt = P([(-14, 4), (-8, 13), (2, 18), (9, 20.5), (16, 18.5), (23, 12), (31, 8), (35, 6), (35.5, 1.5), (28, 0), (8, 0), (-8, 0)])
torso = P([(-30, 21), (-24, 24.5), (-19, 21), (-13, 16), (-6, 14.5), (0, 15), (0, 3), (-10, 2), (-19, 5), (-26, 11)])
arm = S([(-28, 20, 5), (-32.5, 11, 4), (-34, 2, 3.4), (-28, .9, 2.8), (-24, 1, 2)]); arm2 = S([(-21, 19, 4.4), (-14, 12, 3.6), (-5, 12.5, 3), (4, 17, 2.6)])
head = E(-26, 30, 4.4, 5.4); hair = np.maximum(P([(-33, 27), (-31.5, 34), (-26, 37), (-22, 35), (-23.5, 32.6), (-27, 31), (-28, 26), (-31, 24)]), E(-32.5, 29, 3, 3.4))
neck = S([(-26, 27, 4), (-25, 21, 4.6)]); foot = S([(33, 3.4, 4), (38, 2.6, 2.4), (40, 3.6, 1.6)])
cast(np.maximum.reduce([skirt, torso, arm, head, hair, foot]), y, .15, 1.7, .62); c.mul(c.blur(E(0, -.6, 38, 1.8), .8), .5)
so(foot, SKIN, 2); so(arm, SKIN, 2.4); so(neck, SKIN, 2.4); so(torso, WHITE, 7, fold([[(-24, 20), (-14, 9), (-4, 6)], [(-20, 12), (-10, 6), (0, 5)]], 2, .7))
so(skirt, RED, 9, fold([[(2, 15), (14, 11), (30, 5)], [(-6, 9), (10, 6), (28, 3)], [(6, 17), (4, 9), (-4, 2)]], 3, .7))
so(arm2, SKIN, 2.2); so(head, SKIN, 4); so(hair, HAIR, 3); c.fill(E(-23.8, 30.6, 1, .7), "#2a1510"); c.fill(E(-23.4, 27.2, 1, .5), "#8c3a2c")
# dadi: arkadan, yere oturmus, basi one egik
x, y, K = 136, 125, .78
sk = P([(-33, 0), (-33.5, 7), (-28, 14), (-18, 18), (0, 19), (15, 18), (26, 12), (33, 5), (33, 0), (10, -.8), (-10, -.8)])
bl = P([(-22, 15), (-21, 22), (-16, 29), (-9, 32.5), (0, 33), (8, 30), (15, 25), (19, 18), (17, 13), (0, 12), (-16, 12)])
cap = P([(-10.5, 36), (-10.5, 41), (-7, 44.5), (-2, 45), (2.5, 42), (3, 37), (0, 34.6), (-7, 34.6)])
cast(np.maximum.reduce([sk, bl, cap]), y, .15, 1.7, .62); c.mul(c.blur(E(0, -.6, 34, 2), .8), .5)
so(sk, BLUE, 12, fold([[(-14, 16), (-24, 8), (-30, 1)], [(-6, 15), (-12, 7), (-14, 0)], [(3, 15), (4, 7), (3, 0)], [(11, 15), (18, 7), (22, 1)]], 3.4, .9))
so(bl, WHITE, 12, fold([[(-9, 30), (-13, 22), (-10, 14)], [(7, 28), (9, 21), (6, 14)]], 2.2, .8))
for q in ([(-13, 32, 2.2), (-3, 23, 2.2), (10, 14, 2.2)], [(9, 31, 2.2), (-1, 23, 2.2), (-13, 14, 2.2)]): c.fill(S(q)*bl, "#4b617b", .85)
c.fill(S([(-19, 15, 2.8), (0, 13.5, 3), (18, 15, 2.6)]), "#4b617b"); so(np.maximum.reduce([S([(0, 13.5, 2.6), (-3, 8, 3), (-4.5, 3, 3.6)]), S([(0, 13.5, 2.6), (3, 9, 3), (3.4, 4.5, 3.6)]), E(0, 14, 2.4, 2)]), WHITE, 2)
so(S([(-4, 36, 5.6), (-3, 31, 6.4)]), SKIN, 2.6); so(cap, WHITE, 5.5, fold([[(-9, 38), (-4, 39), (2, 38)]], 1.4, .5))
# ayakta kadin: genis etek, ince bel, belde eller
x, y, K = 212, 130, .84
D = P([(-14.5, .5), (-12, 7), (-8, 15), (-4.6, 22), (-3.4, 25.5), (3.4, 25.5), (4.6, 22), (8, 15), (12, 7), (14.5, .5), (8, -1), (0, -1.5), (-8, -1)])
B = P([(-3.4, 24.5), (-4.6, 29), (-6.4, 35), (-4, 37.6), (0, 38), (4, 37.6), (6.4, 35), (4.6, 29), (3.4, 24.5)])
ar = np.maximum(S([(-5.6, 35.6, 3.6), (-11.6, 31, 2.8), (-10, 28, 2.6), (-3.6, 25.4, 2.2)]), S([(5.6, 35.6, 3.6), (11.6, 31, 2.8), (10, 28, 2.6), (3.6, 25.4, 2.2)]))
hd = E(-.3, 42.6, 2.9, 3.8); hr = np.maximum(E(0, 44.6, 4.1, 4), E(.4, 49.4, 2.4, 2))
cast(np.maximum.reduce([D, B, ar, hd, hr]), y, .15, 1.7, .62); c.mul(c.blur(E(0, -.4, 15, 1.7), .7), .5)
so(D, WHITE, 9, fold([[(-2, 23), (-5, 12), (-8, 0)], [(0, 23), (0, 12), (-1, 0)], [(2, 23), (6, 12), (8, 0)]], 3, .6)); so(S([(0, 41, 2.8), (0, 36, 3.2)]), SKIN, 1.6)
so(ar, SKIN, 1.8); so(B, BLUE, 5); c.fill(S([(-3.6, 25, 1.7), (0, 24.4, 1.8), (3.6, 25, 1.7)]), "#233248"); so(hr, HAIR, 3.6); so(hd, SKIN, 3)
for a in (-1.6, 1): c.fill(E(a, 43.2, .7, .6), "#2a1510")

# ==== masa: capraz duran, burusuk beyaz ortu ====
edge = curve([(-6, 160), (36, 157.2), (80, 156.6), (124, 153.4), (170, 152.6), (214, 149.4), (252, 149), (294, 146)])
c.mul(c.blur(c.poly(list(edge+[0, -3])+[(294, 240), (-6, 240)]), 1.6), .45)
cl = c.poly(list(edge)+[(294, 240), (-6, 240)]); fr = curve([(-6, 207), (50, 205), (110, 203.4), (170, 200.4), (230, 199), (294, 195.6)]); fall = c.poly(list(fr)+[(294, 240), (-6, 240)])
z = np.zeros_like(c.X); r = np.random.default_rng(21)
for i in range(34):   # yumusak burusuklar
    a, b = r.uniform(-10, 290), r.uniform(154, 206); dx, dy = r.uniform(12, 44)*r.choice([-1, 1]), r.uniform(-13, 13)
    z += c.blur(c.stroke([(a, b, .5), (a+dx*.5, b+dy*.5+r.uniform(-3, 3), 2.2), (a+dx, b+dy, .5)]), r.uniform(.8, 1.7))*r.uniform(.8, 2.1)*r.choice([1, 1, -1])
z = z*(1-fall)+c.noise(7, 12)*5+c.blur(fall*2.2*np.sin(c.X*.2+2*np.sin(c.X*.05)), 1)
v = np.clip(c.light(z, (-.62, -.42, .62))*.95+.02, 0, 1); LIN = [(0, "#5a5460"), (.35, "#9d9590"), (.6, "#d2c6b1"), (.8, "#f0e5cc"), (1, "#fffcee")]
c.fill(cl, c.ramp(v*np.where(fall > .5, .80, 1), LIN)); c.fill(c.stroke([tuple(q) for q in edge[::6]], .9), "#fffbe6", .8); c.fill(c.blur(c.stroke([tuple(q) for q in fr[::6]], 1.1), .3), "#fffbe6", .7)

# ==== on: uzum, ekmek, bardak ====
ts = lambda m, y, a=.55: cast(m*(c.Y < y), y, .15, 1.5, a)
# uzum salkimi
x, y, gwid, ghei = 63, 197, 52, 47; o = c.poly(at(LONG, x, y, gwid, ghei), True); ts(o, y-2); c.mul(c.blur(c.ellipse(x, y-.5, 51, 3), 1), .35)
c.fill(c.poly(at(LONG, x-2, y-2, 44, 38), True), "#1c1022")
STEM = [(0, "#2d1c10"), (.5, "#7d5a30"), (1, "#d9b878")]; c.solid(c.stroke([(x-34, y-42, 2.8), (x-39, y-51, 2.3), (x-47, y-54, 3)]), STEM, L, 1.8)
d = distance_transform_edt(o > .5)/SS; pts = []; rg = np.random.default_rng(4)
for _ in range(16000):
    a, b = rg.uniform(x-gwid, x+gwid), rg.uniform(y-ghei-1, y); q = 5.2-1.1*(a-x+gwid)/(2*gwid)+rg.uniform(-.4, .4)
    if d[min(int(b*SS), c.H-1), int(max(a, 0)*SS)] > q*.80 and all(np.hypot(a-u, b-w) > (q+t)*.53 for u, w, t in pts): pts.append((a, b, q))
GR = [(0, "#140a1c"), (.4, "#3c2146"), (.68, "#71406a"), (.88, "#b57f94"), (1, "#f0cdbf")]
for a, b, q in sorted(pts, key=lambda p: p[1]*.6+rg.uniform(0, 9)):
    X0, X1, Y0, Y1 = [int(np.clip(k*SS, 0, n)) for k, n in ((a-q-2, c.W), (a+q+2, c.W), (b-q-2, c.H), (b+q+2, c.H))]; sl = np.s_[Y0:Y1, X0:X1]
    u, w = (c.X[sl]-a)/q, (c.Y[sl]-b)/(q*1.04); rr = u*u+w*w; mk = np.clip((1-np.sqrt(rr))*q*SS+.5, 0, 1)
    sh = np.clip(1.25-np.sqrt((u-.12)**2+(w-.16)**2), 0, 1)*.45*(rr > .9); c.px[sl] *= 1-sh[..., None]*o[sl][..., None]
    n = u*L[0]+w*L[1]+np.sqrt(np.clip(1-rr, 0, 1))*L[2]; col = c.ramp(np.clip(n*.66+.16+.28*np.clip(w-.1, 0, 1)*np.clip(u+.5, 0, 1)+rg.uniform(-.05, .05), 0, 1), GR)
    hi = np.clip(1-np.hypot(u+.42, w+.40)/.24, 0, 1)[..., None]*.9; col = col*(1-hi)+np.array([1, .95, .86])*hi; c.px[sl] = c.px[sl]*(1-mk[..., None])+col*mk[..., None]
# ekmek kabugu
x, y, K = 166, 189, 1.2; o = P([(-31, 0), (-35, 6), (-34, 15), (-28, 24), (-19, 31), (-13, 36), (-10, 42), (-3, 45), (4, 42), (6, 36), (15, 32), (25, 25), (32, 15), (34, 6), (30, 0), (10, -1.4), (-12, -1.4)]); ts(o, y-2); c.mul(c.blur(E(0, 0, 35, 2.6), 1), .35)
CR = [(0, "#35160a"), (.3, "#72381a"), (.55, "#a9632d"), (.78, "#cf8f4e"), (1, "#edc48a")]
# firinci cizikleri: govdeyi saran paralel yariklar, acilan yerde acik renk hamur, ust kenarda koyu dudak
CK = [[(-30, 13, .6), (-22, 21, 4), (-12, 25, 4.6), (-3, 25, .8)], [(-27, 3, .6), (-18, 11, 4.4), (-7, 15.5, 5), (3, 15.5, .8)], [(-1, 34, .6), (7, 31, 3.4), (15, 25.5, 3.8), (21, 18.5, .6)]]
ck = np.maximum.reduce([S(q) for q in CK])*o; lip = np.clip(c.shift(ck, 0, -1.3)-ck, 0, 1)*o
de = distance_transform_edt(o > .5)/SS
so(o, CR, 17, c.noise(6, 8)*3+c.noise(1.2)*.7+c.blur(lip, .5)*1.6-c.blur(ck, .8)*1.6)
c.mul(o*np.clip(1-de/6, 0, 1), .66)          # kenarlar daha koyu pismis
fl = np.clip((c.noise(2.6, 4)-.36)*3, 0, 1)*np.clip((c.noise(.55)-.25)*2.4, 0, 1)*np.clip((y-c.Y-8)/18, 0, 1)*np.clip(de/3, 0, 1)
c.fill(fl*o*(1-ck), "#f0e2c8", .62)                                       # un
c.fill(ck, c.ramp(np.clip(.5+(c.noise(.8, 1.6)-.5)*1.3+(c.blur(lip, .8)*-.5), 0, 1), [(0, "#a06a3c"), (.5, "#cfa273"), (1, "#ead0a6")]), .88)
c.fill(c.blur(lip, .3), "#3a1a0c", .85); c.fill(c.blur(np.clip(ck-c.shift(ck, 0, -.7), 0, 1), .3), "#7a4220", .5)
# altta sagda dar, yirtik agiz: duzensiz gozenekli yumusak ic
inn = P([(4, 4.4), (5, 8), (9, 11), (14, 12.6), (18, 15), (23, 15.6), (27.4, 13.4), (30, 9.6), (29.4, 6), (25, 4.2), (19, 3.6), (14, 2.6), (8, 2.8)])*o
c.fill(c.blur(P([(2.6, 3.4), (3.6, 9), (8.4, 12.4), (13.6, 14), (18, 16.6), (24, 17), (29, 14.4), (31.4, 9.6), (30.4, 4.8), (25, 3), (14, 1.4), (7, 1.6)]), .35)*o, "#57280f", .9)
rg = np.random.default_rng(8); hol = np.zeros_like(c.X)
for _ in range(46):
    a, b, q, t = rg.uniform(4, 30), rg.uniform(3, 15), rg.uniform(.35, .7)*(1+.9*(rg.random() < .2)), rg.uniform(0, 6.3)
    hol = np.maximum(hol, P([(a+q*np.cos(k+t)*rg.uniform(.7, 1.4), b+q*np.sin(k+t)*rg.uniform(.5, 1.1)) for k in np.linspace(0, 5.2, 6)]))
so(inn, [(0, "#8a6c4c"), (.35, "#b89c78"), (.62, "#d8c3a0"), (1, "#f0e3c8")], 3, c.noise(3)*2.6-c.blur(hol, .25)*.35)
c.fill(c.blur(hol, .15)*inn, "#7c5a3c", .62); c.mul(np.clip(inn-c.blur(c.shift(inn, .8, 2), 1.1), 0, 1), .62)
# bardak ve kasik
x, y, gh, gw = 252, 184, 78, 21; G = [(1, 0), (.98, .02), (.55, .07), (.18, .14), (.13, .24), (.14, .34), (.32, .42), (.62, .53), (.76, .68), (.80, .84), (.82, 1)]
gm = np.maximum(c.poly(prof(G, x, y, gw, gh)), c.ellipse(x, y, gw, 4)); ts(gm, y, .30); c.mul(c.blur(c.ellipse(x+1, y+.8, gw+1, 4.2), .8), .55)
u = np.clip((c.X-x)/hw(G, y, gw, gh), -1, 1); rim = c.ellipse(x, y-gh, 17.2, 3.8); bowl = gm*(c.Y < y-gh*.36)
c.fill(np.maximum(gm, rim), "#dfe8df", .13); c.fill(rim, "#3c4a52", .16)
MET = [(0, "#17171d"), (.4, "#4c4a4e"), (.66, "#9a9282"), (.86, "#d8cba6"), (1, "#fffdf0")]
sb = c.ellipse(x-5.4, y-40.5, 4.8, 8, 16); c.solid(sb, MET, L, 3.4, bump=-c.bump(x-5.4, y-41, 3.4, 5.6, 4.5, 16)); c.fill(np.clip(sb-c.ellipse(x-5.1, y-40.3, 4.1, 7.2, 16), 0, 1), "#fff6da", .7)
c.solid(c.stroke([(x-3, y-48, 2.4), (x+4, y-68, 1.5), (x+9.5, y-83, 1.7), (x+12.5, y-91, 3.6), (x+14, y-95, 4.4), (x+15, y-98, 2.6)]), MET, L, 1.7)
c.fill(np.clip((abs(u)-.72)/.28, 0, 1)**1.6*gm, "#2c3a44", .55); c.fill(np.clip(1-abs(u+.93)/.07, 0, 1)*gm, "#f4fbf0", .75); c.fill(np.clip(1-abs(u-.95)/.05, 0, 1)*gm, "#e2ddc4", .6)
c.fill(c.blur(np.clip(1-abs(u+.58)/.12, 0, 1)*bowl*(c.Y > y-gh+7)*(c.Y < y-gh*.5), .3), "#ffffff", .85); c.fill(c.blur(np.clip(1-abs(u-.5)/.09, 0, 1)*bowl*(c.Y > y-gh+11), .4), "#fff3cf", .4)
ring = lambda a, b, q, r_, w: np.clip(c.ellipse(a, b, q, r_)-c.ellipse(a, b, q-w, r_-w*.75), 0, 1)
c.fill(ring(x, y-gh, 17.5, 4.1, 1), "#f8fff6", .9); c.fill(ring(x, y, 21, 4, 1), "#f4f8ea", .8); c.fill(c.ellipse(x-8, y+.6, 5, 1.1), "#ffffff", .7)
c.fill(c.stroke([(x-1.2, y-12), (x-1.2, y-27)], 1.1, False), "#ffffff", .85); c.fill(c.ellipse(x, y-29, 4, 1.4), "#f0f6ea", .5)
c.save("echo")
