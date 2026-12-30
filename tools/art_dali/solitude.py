"""Paranoiac-Critical Solitude (1935) uzerine: cicek burumus acik araba, kaya duvarinda ayni arabanin oyugu, kemer ve ondan cikmis tikac kaya."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 216, seed=12); H = 130.; L = np.array([.62, -.60, .50]); L /= np.linalg.norm(L); rn = np.random.default_rng(4)

# ---- gok: mavi, krem bulutlar, solda koyu bulut ----
c.vgrad(0, 140, [(0, "#4f8fae"), (.45, "#8fb8c0"), (.8, "#d8dcc8"), (1, "#f2ead0")])
def cloud(pts, r, lo, hi, a):
    m = c.blur(c.poly(pts, True), r); n = c.noise(9, 22); m = np.clip(m*1.6+(n-.5)*.8-.22, 0, 1)
    z = c.blur(m, 3)*26+n*13+c.noise(4, 9)*3; v = np.clip(c.light(z, (.5, -.75, .45))*.9+.12, 0, 1); c.fill(m, c.ramp(v, lo+hi), a)
W = [(0, "#a08a66"), (.4, "#c9b48a")], [(.75, "#efe2bd"), (1, "#fff8e2")]
cloud([(96, 22), (150, 10), (226, 14), (300, 6), (300, 34), (240, 40), (170, 36), (120, 38)], 6, *W, .95)
cloud([(-10, 52), (50, 42), (112, 52), (168, 60), (150, 74), (80, 78), (-10, 82)], 7, *W, .95)
cloud([(190, 58), (240, 50), (300, 54), (300, 74), (210, 74)], 5, *W, .8)
cloud([(-20, -12), (60, -12), (84, 6), (52, 17), (20, 14), (-20, 26)], 5, [(0, "#2e2a26"), (.5, "#574c40")], [(.8, "#8f7d62"), (1, "#cdb88c")], .95)

# ---- ova ----
d = np.clip((c.Y-H)/(216-H), 0, 1); gr = c.Y >= H
c.vgrad(H, 216, [(0, "#e9cf98"), (.12, "#dcae62"), (.45, "#cf9240"), (1, "#a8662a")])
c.px *= 1+(((c.noise(.5, 3)-.5)*.14*(.3+d)+(c.noise(4, 30)-.5)*.24)*gr)[..., None]
c.fill(c.poly([(0, 131), (0, 127), (30, 125.5), (60, 127.5), (84, 126.6), (100, 131)]), "#b9b39c")
c.fill(c.poly([(20, 134), (64, 133), (64, 135), (20, 136)]), "#b98a50", .5)
def tree(x, y, s): c.fill(c.ellipse(x, y-s, s*1.5, s), "#4c4a2c"); c.fill(c.stroke([(x, y-s), (x, y+.4)], s*.4), "#3a2c1c"); c.fill(c.ellipse(x-s*1.4, y+.5, s*1.8, .5), "#8a6030", .7)
tree(35, 138, 2.2)

# ---- kaya duvari ----
RK = [(0, "#1e0f0b"), (.25, "#4d2516"), (.48, "#8a4a28"), (.68, "#b97b43"), (.86, "#dcae6c"), (1, "#f6dba0")]
top = [(-6, 104), (4, 92), (15, 82), (30, 77), (46, 80), (57, 76), (66, 82), (80, 91), (96, 94), (108, 89), (124, 92), (138, 85), (152, 80), (170, 74), (190, 69), (212, 72), (230, 66), (248, 70), (262, 80), (276, 78), (294, 86)]
base = [(294, 160), (270, 162), (230, 161), (190, 163), (150, 160), (110, 158), (76, 155), (62, 153), (60, 148), (14, 148), (12, 153), (-6, 154)]
arch = [(17, 153), (20, 141), (16, 129), (17, 116), (25, 107), (37, 105), (45, 98), (57, 101), (63, 112), (60, 124), (62, 136), (57, 153)]
wallz = c.noise(9, 12)*38+c.noise(4, 6)*13+c.noise(1.3, 12)*4+c.noise(2, 2.6)*3.6+c.noise(.7, 1.6)*1.2
edge = (c.noise(2, 2)-.5)
wm = np.clip((c.blur(c.poly(top+base), .8)+edge*.5-.5)*6+.5, 0, 1); am = c.poly(arch, True)*(c.Y < 153)
wall = wm*(1-am)
c.mul(c.blur(c.poly([(-6, 152), (294, 158), (294, 163), (250, 168), (180, 169), (120, 165), (60, 160), (-6, 160)]), 1.6), .42)
v = np.clip(c.light(wallz, L)*.78+.16-(c.Y-100)/420, 0, 1); near = np.exp(-((c.X-212)/70)**4-((c.Y-124)/34)**4); v = v*(1-near)+(.44+.52*v)*near; rock = c.ramp(v, RK)
hue = c.noise(9, 20)[..., None]; rock = rock*(1+(hue-.5)*np.array([.5, .1, -.2]))
c.fill(wall, rock)
c.fill(c.blur(wall-c.shift(wall, -1.2, 1.4)*wall, .4)*wall*(c.Y < 110)*(c.X < 285), "#f3d9a0", .5)
# kemerin kalinligi: sag ic yuz golgede, sol ic yuz isikta
inner = am*(1-c.shift(am, -7, 2)); lit = am*(1-c.shift(am, 5, 1.5))
c.fill(inner*np.clip(wm*2, 0, 1), c.ramp(v*.42, RK)); c.fill(lit*wm*(1-inner), c.ramp(np.clip(v+.2, 0, 1), RK))
c.mul(c.blur(c.poly([(18, 152), (60, 152), (52, 156), (12, 157)]), .8), .6)

# ---- araba: kucuk dortgenlerden kurulu; ayni model oyugun kalibi ----
Q = []  # (4x3 noktalar, renk adi)
COL = dict(body=[(0, "#1d1109"), (.4, "#6a4522"), (.7, "#b78a4c"), (1, "#f2d598")], fen=[(0, "#1a100a"), (.45, "#5e3c1e"), (.75, "#a87a42"), (1, "#eecf92")], brass=[(0, "#4a2c0c"), (.5, "#b98634"), (1, "#fff0b4")], grille=[(0, "#1a0f0a"), (1, "#5a3c22")], tyre=[(0, "#5d5244"), (.5, "#c4b698"), (1, "#fff8e6")], wood=[(0, "#2a160a"), (.5, "#8a5a2a"), (1, "#dcae68")], dark=[(0, "#0f0806"), (1, "#3a2414")], seat=[(0, "#1c0e08"), (.6, "#5e2f1c"), (1, "#a8623c")])
def sheet(P, col, nu, nv):
    """P(u, v) parca yuzeyi, u ve v 0..1"""
    g = [[np.array(P(i/nu, j/nv), float) for j in range(nv+1)] for i in range(nu+1)]
    for i in range(nu):
        for j in range(nv): Q.append((np.array([g[i][j], g[i+1][j], g[i+1][j+1], g[i][j+1]]), col))
def box(x0, x1, y0, y1, z0, z1, col, n=6):
    a = lambda u, p, q: p+(q-p)*u
    for y in (y0, y1): sheet(lambda u, w: (a(u, x0, x1), y, a(w, z0, z1)), col, n, 3)
    for x in (x0, x1): sheet(lambda u, w: (x, a(u, y0, y1), a(w, z0, z1)), col, 4, 3)
    for z in (z0, z1): sheet(lambda u, w: (a(u, x0, x1), a(w, y0, y1), z), col, n, 4)
side = np.array([(-1.95, .62), (-1.98, .85), (-1.92, 1.08), (-1.7, 1.14), (-1.3, 1.08), (-.95, .98), (-.6, .98), (-.45, 1.08), (-.2, 1.1), (.1, 1.0), (.45, .98), (.72, 1.04)])
def prof(x): return np.interp(x, side[2:, 0], side[2:, 1])
for s in (-1, 1):
    sheet(lambda u, w: (-1.92+u*2.66, s*(.60+.05*np.sin(np.pi*w)-.12*max(u-.75, 0)/.25*.8-.08*max(.2-u, 0)/.2), .48+w*(prof(-1.92+u*2.66)-.48)), "body", 26, 6)
    # camurluklar
    fr = curve([(2.12, .62), (1.98, .84), (1.68, .97), (1.36, .92), (1.1, .68), (.88, .48), (.7, .44)], n=5); re = curve([(-.72, .44), (-.95, .56), (-1.08, .84), (-1.35, .98), (-1.7, .92), (-1.95, .68), (-2.02, .56)], n=5)
    for f in (fr, re): sheet(lambda u, w: (*[np.interp(u*(len(f)-1), np.arange(len(f)), f[:, k]) for k in (0,)], s*(.52+w*.34), np.interp(u*(len(f)-1), np.arange(len(f)), f[:, 1])+.05*np.sin(np.pi*w)), "fen", 26, 5)
    box(-.75, .75, s*.56 if s > 0 else -.86, .86 if s > 0 else -.56, .40, .45, "wood", 10)
sheet(lambda u, w: (-1.93-.06*np.sin(np.pi*w), -.53+u*1.06, .48+w*.6), "body", 8, 5)
box(-1.5, -.98, -.52, .52, .6, .84, "seat"); box(-1.75, -1.5, -.52, .52, .6, 1.1, "seat"); box(-.1, .25, -.5, .5, .6, .8, "seat"); box(-.35, -.1, -.52, .52, .6, 1.08, "seat")
sheet(lambda u, w: (-1.9+u*2.6, -.55+w*1.1, .56), "dark", 14, 6)
def hood(u, w):
    a = np.pi*w; r = .50-.13*u; return .72+1.05*u, r*np.cos(a), .52+(.52-.06*u)*np.sin(a)**.5
sheet(hood, "body", 12, 16); box(1.74, 1.86, -.33, .33, .42, .98, "brass", 2)
sheet(lambda u, w: (1.868, -.26+u*.52, .5+w*.38), "grille", 6, 6); box(-1.8, 1.9, -.32, .32, .34, .44, "dark", 14)
for x in (1.52, -1.42): box(x-.05, x+.05, -.7, .7, .37, .45, "dark", 2)
for s in (-1, 1):
    sheet(lambda u, w: (1.98+.12*np.cos(np.pi*w)*1., s*.44+.13*np.sin(np.pi*w)*np.cos(2*np.pi*u), .80+.13*np.sin(np.pi*w)*np.sin(2*np.pi*u)), "brass", 12, 7)
    for x, z0, z1 in ((.72, 1.0, 1.52),): box(x-.025, x+.025, s*.46-.025, s*.46+.025, z0, z1, "brass", 1)
box(.695, .745, -.48, .48, 1.5, 1.55, "brass", 1); box(.695, .745, -.48, .48, 1.24, 1.27, "brass", 1)
def wheel(x, y, s):
    R, r = .37, .062
    sheet(lambda u, w: (x+(R+r*np.cos(2*np.pi*w))*np.cos(2*np.pi*u), y+r*1.15*np.sin(2*np.pi*w), .43+(R+r*np.cos(2*np.pi*w))*np.sin(2*np.pi*u)), "tyre", 40, 8)
    sheet(lambda u, w: (x+(.27+.05*w)*np.cos(2*np.pi*u), y+s*.03, .43+(.27+.05*w)*np.sin(2*np.pi*u)), "wood", 36, 1)
    for k in range(12):
        a = k*np.pi/6; t = np.array([-np.sin(a), np.cos(a)])*.021; e = np.array([np.cos(a), np.sin(a)])
        Q.append((np.array([(x+e[0]*q+t[0]*b, y+s*.03, .43+e[1]*q+t[1]*b) for q, b in ((.05, -1), (.29, -1), (.29, 1), (.05, 1))]), "wood"))
    sheet(lambda u, w: (x+.085*w*np.cos(2*np.pi*u), y+s*(.09-.05*w), .43+.085*w*np.sin(2*np.pi*u)), "brass", 12, 2)
for x in (1.52, -1.42):
    for s in (-1, 1): wheel(x, s*.70, s)
T = np.array([q[0] for q in Q]); names = [q[1] for q in Q]
def camera(yaw, high, dist, f, cx, hy):
    """Kamera eksenleri: sag, asagi, derinlik. Araba +x yonune, ekranda saga bakar."""
    a = np.radians(yaw); fw = np.array([np.cos(a), -np.sin(a), 0]); lf = np.array([np.sin(a), np.cos(a), 0])
    def pr(P):
        P = np.asarray(P, float); X = P[..., 0]*np.cos(a)+P[..., 1]*np.sin(a); D = dist-(P[..., 0]*np.sin(a)-P[..., 1]*np.cos(a)); return cx+f*X/D, hy+f*(high-P[..., 2])/D, D
    return pr, a
def rot(n, a): return np.stack([n[..., 0]*np.cos(a)+n[..., 1]*np.sin(a), -n[..., 2], n[..., 0]*np.sin(a)-n[..., 1]*np.cos(a)], -1)

# ---- oyuk: arabanin kalibi kayada ----
pr, _ = camera(9, 1.05, 60, 30.0*60, 212, 121); x, y, D = pr(T)
def polys(X, Y, sel=None):
    return c._draw(lambda dr: [dr.polygon([(X[i, k]*SS, Y[i, k]*SS) for k in range(4)], fill=255) for i in range(len(X)) if sel is None or sel[i]])
sil = polys(x, y); sil = np.maximum(sil, c.poly([pr(p)[:2] for p in [(-1.9, 0, .4), (1.9, 0, .4), (1.8, 0, .95), (.72, 0, 1.0), (.72, 0, 1.5), (.5, 0, 1.2), (-1.8, 0, 1.12)]]))
sil = np.clip((c.blur(sil, .9)+edge*.35-.42)*7, 0, 1)
dep = c.blur(sil, 2.5)
hol = np.clip(c.light(c.noise(3, 4)*9+c.noise(.8, 2)*3, L)*.15-.03+.08*(1-dep), 0, 1); c.fill(sil, c.ramp(hol, RK))
litw = sil*(1-c.shift(sil, 5.4, -3.4)); shw = sil*(1-c.shift(sil, -5, 5))
c.fill(c.blur(litw, .3), c.ramp(np.clip(v+.16, 0, 1), RK), .95); c.fill(c.blur(shw, .8)*sil, "#120806", .75)
rimr = c.blur(np.clip(c.shift(sil, -1.2, 1.2)-sil, 0, 1), .3)*wall; c.fill(rimr, "#f6dca6", .3)
for wx in (1.52, -1.42):  # tekerlek izleri: kaya halkalar
    X0, Y0, _ = pr((wx, .7, .43)); rr = 30*.43; ring = c.ellipse(X0, Y0, rr, rr)*(1-c.ellipse(X0, Y0, rr-2.7, rr-2.7))
    c.mul(c.blur(c.shift(ring, -2.4, 1.6), .7)*sil, .35); c.solid(ring, RK[1:], L, 1.6, bump=c.noise(1, 1)*1.6)
    c.solid(c.ellipse(X0, Y0, 2.4, 2.4), RK[1:], L, 2)
for f in (fr, re):  # camurluk izleri kaya serit
    p = np.array([pr((a, .8, b+.02))[:2] for a, b in f]); st = c.stroke([(*q, 2.4) for q in p], smooth=False)
    c.mul(c.blur(c.shift(st, -2, 2.4), .7)*sil, .35); c.solid(st*1., RK[1:], L, 1.4, bump=c.noise(1, 1)*1.6)
# ---- tikac: kemerin boslugu kadar kaya, duvarin ustunden cikiyor ----
ar = np.array(arch); pl = np.array([(226-(p[0]-38)*.98, 80-(p[1]-126)*-.86) for p in ar])
back = np.maximum.reduce([c.shift(c.poly(pl, True), -k*.7, -k*.28) for k in range(0, 20)]); face = c.poly(pl, True)
face = np.clip((c.blur(face, .5)+edge*.2-.45)*6, 0, 1); back = np.maximum(back, face)
c.mul(c.blur(c.shift(back, -6, 8), 1.6)*wm*.9, .28)
c.solid(back, RK, L, 9, bump=c.noise(1.2, 5)*5+c.noise(2, 2)*3)
c.fill(face, "#9c5636"); fz = c.noise(1.6, 2)*3+c.noise(5, 5)*7; c.fill(face, c.ramp(np.clip(c.light(fz, L)*.62+.24, 0, 1), [(0, "#5a2a1a"), (.5, "#a5603c"), (1, "#e0a470")]), .9)
c.fill(np.clip(face-c.shift(face, -1, 1), 0, 1), "#f0c68c", .8)

# ---- taslar ----
def stone(x, y, w, h, seed):
    r = np.random.default_rng(seed); n = 9; a = np.sort(np.linspace(0, 2*np.pi, n, endpoint=False)+r.uniform(-.25, .25, n)); m = c.poly([(x+np.cos(t)*w*r.uniform(.8, 1.1), y+np.sin(t)*h*r.uniform(.75, 1.05)) for t in a])
    c.mul(c.blur(c.shift(m, -w*.5, h*.45), .7)*(1-m), .32); c.solid(m, RK[1:], L, min(w, h)*.8, bump=c.noise(1, 1.5)*2)
for i, (x, y, w) in enumerate([(148, 171, 3), (158, 168, 1.8), (166, 173, 4), (177, 169, 2), (190, 174, 2.6), (205, 170, 3.4), (217, 176, 2), (232, 171, 4.4), (246, 175, 2.4), (262, 170, 3), (276, 176, 4), (184, 179, 1.6), (222, 183, 5.6), (10, 163, 3), (171, 182, 1.6)]): stone(x, y, w, w*.55, i)
stone(255, 199, 13, 5.5, 41); stone(18, 206, 9, 4, 43)

# ---- asil araba onde ----
pr, a = camera(33, 1.62, 9.0, 272, 88, H+3); x, y, D = pr(T)
wl = np.array([L[0]*np.cos(a)+L[2]*np.sin(a), L[0]*np.sin(a)-L[2]*np.cos(a), -L[1]])   # isik dunya ekseninde
G = T-wl*(T[..., 2]/wl[2])[..., None]; gx, gy, _ = pr(G); sh = polys(gx, gy)
c.mul(c.blur(sh, .5)*(c.Y > 150), .24)
n = np.cross(T[:, 2]-T[:, 0], T[:, 3]-T[:, 1]); n = rot(n/np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9), a); n *= np.where(n[:, 2] < 0, -1, 1)[:, None]
lam = n@L; hv = L+np.array([0, 0, 1]); hv /= np.linalg.norm(hv); sp = np.clip(n@hv, 0, 1)**24
val = np.clip(lam*.72+.24, .04, 1); im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im)
for i in np.argsort(-D.mean(1)):
    s = COL[names[i]]; k = np.array([np.interp(val[i], [q[0] for q in s], [rgb(q[1])[j] for q in s]) for j in range(3)])
    z = T[i, :, 2].mean(); k = k*(.62+.38*min(z/.6, 1))+sp[i]*(.35 if names[i] in ("brass", "body", "fen") else 0)
    dr.polygon([(x[i, j]*SS, y[i, j]*SS) for j in range(4)], fill=tuple(int(q) for q in np.clip(k, 0, 1)*255))
c.px = np.asarray(im, float)/255; cm = polys(x, y)

# ---- cicekler ve sarmasiklar ----
P3 = []
def add(n, fn): P3.extend([np.array(fn(), float) for _ in range(n)])
add(170, lambda: (rn.uniform(-1.98, -1.25), rn.uniform(-.55, .62), 1.06+abs(rn.normal(0, .13))))
add(90, lambda: (rn.uniform(.45, .85), rn.uniform(-.5, .52), rn.uniform(1.0, 1.22)))
add(110, lambda: (lambda u, w: (hood(u, w)[0], hood(u, w)[1]*1.05, hood(u, w)[2]+.03))(rn.uniform(0, 1), rn.uniform(0, .55)))
add(80, lambda: (rn.uniform(-1.2, .6), -.62, 1.02-abs(rn.normal(0, .10))))
add(60, lambda: (rn.uniform(-1.2, .4), rn.uniform(-.4, .4), rn.uniform(.95, 1.12)))
add(45, lambda: (rn.uniform(-.35, .05), rn.uniform(-.84, -.64), rn.uniform(.46, .66)))
P3 = np.array(P3); CL = P3[rn.choice(len(P3), 70, replace=False)]  # cicekler ayni renkte obekler halinde
def spray(mask_fn, dark, col, sz, share):
    k = rn.random(len(CL)) < share*1.6; sel = [p for p in P3 if sz > 1.3 or (k[np.argmin(((CL-p)**2).sum(1))] and rn.random() < .5)]
    px, py, _ = pr(np.array(sel)); px += rn.normal(0, .5, len(px)); py += rn.normal(0, .5, len(px))
    c.fill(c._draw(lambda q: [q.ellipse([(X-s)*SS, (Y-s*.8)*SS, (X+s)*SS, (Y+s*.8)*SS], fill=255) for X, Y, s in zip(px, py, rn.uniform(.7, 1.2, len(px))*sz)]), col, dark)
vines = []
for _ in range(34):  # sarkan dallar
    X = rn.uniform(-1.9, 1.7); s0 = np.array(pr((X, -.63 if X < .7 else -.46, 1.0))[:2]); L0 = rn.uniform(4, 11); vines.append([(s0[0], s0[1]), (s0[0]+rn.normal(0, 1), s0[1]+L0*.5), (s0[0]+rn.normal(0, 1.6), s0[1]+L0)])
vm = np.maximum.reduce([c.stroke(q, .7) for q in vines]); c.fill(vm, "#4a3a18", .9)
leaf = [(q[2][0]*t+q[0][0]*(1-t)+rn.normal(0, .7), q[2][1]*t+q[0][1]*(1-t)) for q in vines for t in np.linspace(.1, 1, 6)]
c.fill(c._draw(lambda q: [q.ellipse([(X-1)*SS, (Y-.7)*SS, (X+1)*SS, (Y+.7)*SS], fill=255) for X, Y in leaf]), "#6d6428"); c.fill(c._draw(lambda q: [q.ellipse([(X-.2)*SS, (Y-.8)*SS, (X+.9)*SS, (Y)*SS], fill=255) for X, Y in leaf[::2]]), "#b9a64e")
spray(None, 1, "#33280f", 2.0, 1); spray(None, 1, "#5f5a25", 1.4, .8); spray(None, .95, "#8f8638", 1.31, .6)
spray(None, 1, "#d98a92", 1.25, .3); spray(None, 1, "#fbf3e6", 1.2, .34); spray(None, 1, "#9aa6cc", 1.0, .16); spray(None, 1, "#c94f4a", .7, .08); spray(None, 1, "#f3c451", .6, .1)
c.save("solitude")
