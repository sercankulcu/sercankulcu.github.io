"""Giant Flying Demi-Tasse (1944-45) uzerine: ucan fincan, kulpundan cikan sarmal uzanti, tas kup, nar, kayalik ada, kirmizi figur."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
c = Canvas(192, 288, seed=5); L = np.array([-.62, -.50, .60]); L /= np.linalg.norm(L); H = 197

def mesh(X, Y, Z, col, amb=(.30, .33, .42), key=(1.0, .95, .84), spec=.3, p=30, cull=True):
    """Uc boyutlu ag: normal agdan, isik L'den; dortgenler uzaktan yakina boyanir (z bize dogru)."""
    P = np.stack([X, Y, Z], -1); a, b = P[1:, 1:]-P[:-1, :-1], P[1:, :-1]-P[:-1, 1:]; n = np.cross(a, b); n /= np.linalg.norm(n, axis=-1, keepdims=True)+1e-9
    if cull is None: n *= np.sign(n[..., 2:3]+1e-9)
    l = np.clip(n@L, 0, 1)[..., None]; h = L+np.array([0, 0, 1]); h /= np.linalg.norm(h); s = np.clip(n@h, 0, 1)[..., None]**p
    C = np.clip(col*(np.array(amb)+np.array(key)*l)+s*spec, 0, 1); q = (C*255).astype(int); im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im)
    zc = (Z[1:, 1:]+Z[:-1, :-1])/2; o = np.argsort(zc, axis=None)
    for i, j in zip(*np.unravel_index(o, zc.shape)):
        if cull and n[i, j, 2] < -.02: continue
        d.polygon([(X[i, j]*SS, Y[i, j]*SS), (X[i, j+1]*SS, Y[i, j+1]*SS), (X[i+1, j+1]*SS, Y[i+1, j+1]*SS), (X[i+1, j]*SS, Y[i+1, j]*SS)], fill=tuple(q[i, j]))
    c.px = np.asarray(im, float)/255

# ---- gok ----
c.vgrad(0, H, [(0, "#123a78"), (.22, "#2d68a4"), (.46, "#79a9bd"), (.66, "#c3cfae"), (.84, "#f0d989"), (1, "#f7c765")])
st = c.noise(2.2, 34); c.fill(np.clip((st-.60)*2.6, 0, 1)*np.clip((c.Y-60)/70, 0, 1)*(c.Y < H), "#fff0c0", .5)
# ---- deniz ve kum ----
c.vgrad(H, 288, [(0, "#eab060"), (.08, "#dd9a4d"), (.3, "#c47d3b"), (.65, "#99572b"), (1, "#6a371d")])
c.px *= 1+((c.noise(.7, 6)-.5)*.16*(c.Y > H))[..., None]
sea = c.poly([(-2, H), (192, H), (192, H+7.5), (150, H+9), (96, H+6.2), (60, H+7.6), (28, H+9.4), (-2, H+12)])
c.fill(sea, c.ramp((c.Y-H)/11, [(0, "#d6c98f"), (.25, "#6fa0a6"), (1, "#3f7c96")])); c.fill(sea*(c.noise(.5, 9) > .62), "#f3e2a8", .5)
c.fill(c.stroke([(-2, H+12), (28, H+9.6), (60, H+7.8), (96, H+6.4), (150, H+9.2), (192, H+7.7)], .9), "#fff0cc", .75)
# ---- ada (La Rata): buyuk bloklar, dik yarlar ----
pts = [(3, 205), (4, 190), (8, 181), (9, 169), (14, 160), (20, 157), (23, 147), (29, 141), (36, 143), (40, 137), (47, 136), (52, 142), (54, 151), (60, 154), (63, 164), (70, 168), (73, 178), (80, 183), (86, 192), (89, 201), (70, 205), (40, 206.5)]
m = c.poly(pts)
z = c.bump(24, 172, 11, 26, 13)+c.bump(46, 160, 9, 26, 15, -6)+c.bump(66, 186, 10, 18, 9)+c.bump(36, 196, 16, 9, 6)-c.bump(35, 172, 3, 22, 8, 8)-c.bump(57, 180, 2.6, 18, 6, -10)+c.noise(11, 6)*16+c.noise(3.4, 2.2)*3+c.bump(18, 188, 6, 14, 6)+c.bump(40, 146, 7, 8, 6)
v = np.clip(c.light(z, (-.75, -.5, .5))*.78+.20, 0, 1)
c.fill(m, c.ramp(v, [(0, "#3c2a35"), (.3, "#7c4e3a"), (.55, "#c68646"), (.78, "#f0c272"), (1, "#ffefb8")]))
c.fill(m*np.clip((c.Y-198)/8, 0, 1), "#4d3433", .5)
c.mul(c.blur(c.poly([(6, 205), (89, 200), (112, 205), (96, 209), (30, 210)]), 1)*(1-m), .55)
# tek tuk taslar
RK = [(0, "#4b2c22"), (.5, "#b57643"), (1, "#ffe0a0")]
for x, y, r in ((18, 219, 3.4), (26, 223, 2), (60, 214, 2.2), (12, 246, 4.6), (47, 233, 1.9), (182, 212, 2.2)):
    c.mul(c.blur(c.ellipse(x+r*1.6, y+r*.45, r*2.2, r*.5), .4), .45); c.solid(c.ellipse(x, y, r, r*.72, -8), RK, L, r, bump=c.noise(1, 1)*1.4)

# ---- kirmizi giysili, yuzsuz figur ----
fx, fy = 92, 225
c.fill(c.blur(c.stroke([(fx, fy, 3.6), (fx+13, fy+3, 3), (fx+27, fy+6.4, 2)], smooth=False), .5), "#4a2418", .65)
rob = c.poly([(fx-1.6, fy-18), (fx+1.4, fy-18.2), (fx+3.2, fy-14), (fx+3.4, fy-7), (fx+5, fy+.4), (fx+1, fy+1.2), (fx-4.6, fy+.8), (fx-3.6, fy-6), (fx-3.5, fy-13)], True)
c.solid(rob, [(0, "#3f0b12"), (.45, "#9c2321"), (.8, "#dc5a35"), (1, "#ffb27a")], L, 3, bump=c.noise(6, 1.6)*2)
c.solid(c.ellipse(fx+.2, fy-20.6, 2, 2.6), [(0, "#5d1518"), (.5, "#a9302a"), (1, "#e8844f")], L, 2)
c.fill(c.ellipse(fx-.7, fy-20.2, 1, 1.6), "#e2b98a")

# ---- tas kup ----
A, B, C, D = np.array([(130., 218), (88, 229), (125, 246), (177, 231)]); h = np.array([0, 40.])
g = c.poly([B+h, C+h, D+h, (192, 271), (192, 288), (150, 288), (112, 280)])
c.mul(c.blur(c.poly([B+h, C+h, D+h, (188, 270), (196, 280), (160, 296), (120, 291)]), 3), .42)
def face(q, st, seed):
    m = c.poly(q); n = c.noise(2.5, 3.2)*.5+c.noise(.8, .8)*.22
    c.fill(m, c.ramp(np.clip(n+.14, 0, 1), st)); return m
fl = face([B, C, C+h, B+h], [(0, "#a88f98"), (.5, "#d8bfb6"), (1, "#f8e6cc")], 1)
fr = face([C, D, D+h, C+h], [(0, "#4f4560"), (.5, "#7a6c86"), (1, "#a294a8")], 2)
ft = face([A, B, C, D], [(0, "#c5b0b0"), (.5, "#ecd8c4"), (1, "#fff4d8")], 3)
def on(o, e1, e2, uv): return [tuple(o+e1*u+e2*v) for u, v in uv]
for f, o, e1, k in ((fl, B, C-B, .5), (fr, C, D-C, .55)):
    c.fill(f*np.clip((c.Y-256)/40, 0, 1), "#5c3b34", .5)
for f, uv, w in ((ft, [(0, .62), (.12, .6), (.2, .7), (.34, .66), (.42, .8)], .7), (fr, [(.74, 0), (.70, .12), (.78, .26), (.73, .42), (.82, .6), (.80, .8), (.9, 1)], .9), (fr, [(.73, .42), (.6, .5), (.56, .62)], .6), (fl, [(.3, 1), (.34, .82), (.26, .7), (.31, .56)], .8)):
    o, e1, e2 = (A, B-A, D-A) if f is ft else ((C, D-C, h) if f is fr else (B, C-B, h)); p = np.array(on(o, e1, e2, uv))
    c.fill(c.stroke(p+[.45, .35], w, False)*f, "#fff0d8", .45); c.fill(c.stroke(p, w, False)*f, "#2c2130", .9)
for p in ([B, C, D], [C, C+h]): c.fill(c.stroke(p, .8, False), "#fff3d8", .75)
# yesil madalyon ve Meduza basi: sag yuzun egimine gore
e1 = (D-C)/np.linalg.norm(D-C); M = C+(D-C)*.37+h*.53
def med(u0, v0, ru, rv):
    dx, dy = c.X-M[0], c.Y-M[1]; u = dx/e1[0]; v = dy-u*e1[1]; return np.clip((1-np.hypot((u-u0)/ru, (v-v0)/rv))*min(ru, rv)*SS+.5, 0, 1)
c.fill(med(0, 0, 16, 15), "#8fae8c"); c.fill(med(0, 0, 14.2, 13.2), "#28594a"); c.fill(med(0, 0, 11.2, 10.4), "#3f8468")
P2 = lambda u, v: (M[0]+u*e1[0], M[1]+u*e1[1]+v)
SK = [(0, "#4a3a34"), (.5, "#b99576"), (1, "#ffe7c0")]
SN = []
for k in range(13):
    a = -np.pi*1.22+k*np.pi*1.44/12; s = 1 if k % 2 else -1
    q = [P2(np.cos(a+s*.34*t*np.sin(t*5))*(4+6.6*t), np.sin(a+s*.34*t*np.sin(t*5))*(4.6+5.6*t)-.2) for t in np.linspace(0, 1, 8)]
    SN.append(c.stroke([(x, y, 2.3-1.3*i/7) for i, (x, y) in enumerate(q)]))
sn = np.maximum.reduce(SN); c.fill(c.shift(sn, .5, .8), "#0f2c24"); c.solid(sn, [(0, "#4b7f5a"), (.5, "#9cc489"), (1, "#f0f6c4")], L, 1.2)
hd = med(0, .8, 5.8, 7.4); c.fill(med(0, .8, 6.4, 8), "#1f2a22"); c.solid(hd, SK, L, 5, bump=c.bump(*P2(.2, 2), 1.2, 3, 1.4))
for u in (-2.4, 2.4): c.fill(med(u, -.6, 1.5, .85), "#1c1512")
c.fill(med(0, 5, 1.9, 1), "#4a1512")

# ---- fincanin kubun ustundeki, narin yan yuzdeki golgesi ----
c.fill(c.blur(c.ellipse(140, 233, 18, 4.8, 6), 1.2)*ft, "#46344a", .66)
c.fill(c.blur(c.ellipse(108, 262, 6.6, 7.6, 12), .7)*fl, "#4a3546", .7)

# ---- fincan ----
cx, y0 = 132, 214; sa, ca = np.sin(np.radians(15)), np.cos(np.radians(15)); WH = rgb("#f4ece0")
# ---- kulp ve bes metrelik uzanti: altin oranli sarmal ----
K = np.log(1.618)/(np.pi/2); O = np.array([110., 82]); t = np.linspace(0, 9.8, 420); r0 = 118
a = np.pi*.5-.03+t; r = r0*np.exp(-K*t); sx, sy = O[0]+r*np.cos(a), O[1]+r*np.sin(a)
head = np.array([(cx-15, y0-29), (cx-22, y0-31.5), (cx-29, y0-31.6)]); keep = sx < cx-33
i0 = np.argmax(keep & (sy < y0-34)); ctr = np.vstack([curve(np.vstack([head, np.stack([sx, sy], 1)[[i0+6, i0+16, i0+26]]]), False, 14)[:-1], np.stack([sx, sy], 1)[i0+26:]])
n = len(ctr); s = np.linspace(0, 1, n); rad = 3.3*(1-s)**.75+.75
low = curve([(cx-15, y0-11), (cx-22, y0-12), (cx-29, y0-18), (cx-32, y0-27), (cx-36, y0-32)], False, 10)
def tube(ctr_, rad, col, **k):
    p = ctr_[:, :2]; d = np.gradient(p, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)+1e-9; nn = np.stack([-d[:, 1], d[:, 0]], 1); q = np.linspace(-np.pi/2, np.pi/2, 13)
    X = p[:, :1]+nn[:, :1]*np.sin(q)*rad[:, None]; Y = p[:, 1:]+nn[:, 1:]*np.sin(q)*rad[:, None]; Z = np.cos(q)*rad[:, None]*np.ones_like(X); mesh(X, Y, Z, col, cull=None, **k)
kw = dict(amb=(.40, .42, .52), key=(.74, .68, .56), spec=.45, p=30)
tube(low, np.linspace(2.4, 2.8, len(low)), WH, **kw); tube(ctr, rad, WH, **kw)

# ---- fincanin govdesi ----
def lathe(prof, col, flip=1, T=120, **k):
    pr = curve(prof, False, 10); t = np.linspace(0, 2*np.pi, T); r, hh = pr[:, 0][:, None], pr[:, 1][:, None]
    x, zz = r*np.cos(t), r*np.sin(t); X = cx+x; Y = y0-hh*ca+zz*sa; Z = zz*ca+hh*sa
    if flip < 0: X, Y, Z = X[:, ::-1], Y[:, ::-1], Z[:, ::-1]
    mesh(X, Y, Z, col, **k)
out = [(0, 0), (6, 0), (9.6, .3), (9.8, 1.6), (8, 3), (10, 5), (15, 10), (18.4, 17), (20, 25), (21, 33), (21.6, 35)]
# ic yuzey once, sonra dis
c.fill(c.ellipse(cx, y0-35*ca, 21.6, 21.6*sa), "#b9a99c")
ins = c.ellipse(cx, y0-35*ca, 20.6, 20.6*sa); c.fill(ins, c.ramp((c.X-cx+21)/42, [(0, "#8a7d84"), (.45, "#c9bcb0"), (1, "#fff3dc")]))
c.fill(ins*c.ellipse(cx+1, y0-35*ca+3.2, 17, 4), "#5b4a50", .35)
SGN = [1]
lathe(out, WH, SGN[0], amb=(.40, .42, .52), key=(.74, .68, .56), spec=.35, p=40)
rim = np.clip(c.ellipse(cx, y0-35*ca, 21.6, 21.6*sa)-c.ellipse(cx, y0-35*ca, 20.4, 20.4*sa), 0, 1); c.fill(rim, "#fffaf0")

# ---- nar: kubun sol yuzunun onunde havada ----
nx, ny = 94, 259; u = np.linspace(0, np.pi, 60)[:, None]; v = np.linspace(0, 2*np.pi, 90)[None]
R = 9.2*(1+.035*np.cos(6*v)*np.sin(u)); X = nx+R*np.sin(u)*np.cos(v); Y = ny-R*.94*np.cos(u)+0*v; Z = R*np.sin(u)*np.sin(v)
col = c.ramp(np.clip(.5+.32*np.sin(v*2+u*2)+.25*np.cos(u), 0, 1), [(0, "#a32a1c"), (.5, "#cc4a26"), (1, "#e8913c")])[:-1, :-1]
mesh(X[:, ::-1], Y[:, ::-1], Z[:, ::-1], col[:, ::-1], spec=.4, p=22)
for k in (-1, -.35, .35, 1): c.solid(c.poly([(nx+k*2.1-1.1, ny-7.8), (nx+k*2.1+1.1, ny-7.8), (nx+k*4, ny-13.4+abs(k)*1.3)]), [(0, "#5c1a10"), (.6, "#c86a30"), (1, "#ffd08a")], L, 1.2)
c.save("demitasse")
