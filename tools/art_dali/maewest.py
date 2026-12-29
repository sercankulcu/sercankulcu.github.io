"""Mae West's Face which May be Used as a Surrealist Apartment (1934-35) uzerine: esyalari bir yuz kuran oda, kendi acimizdan."""
import numpy as np
from PIL import Image
from kit import Canvas, rgb
c = Canvas(288, 232, 5); K = 2; W, H = c.W//K, c.H//K   # isinlar yarim boyda izlenir, sonra buyutulur
nz = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
g = lambda x, s: np.exp(-(x/s)**2)
sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def box(x, y, z, a, b, d, r=0):
    p, q, s = abs(x)-a+r, abs(y)-b+r, abs(z)-d+r
    return np.sqrt(np.maximum(p, 0)**2+np.maximum(q, 0)**2+np.maximum(s, 0)**2)+np.minimum(np.maximum(np.maximum(p, q), s), 0)-r

# ---- oda (metre; arka duvar z=0, on duvar z=3.0) ----
FZ, OX, OY, BASE = 3.0, 2.75, 4.35, -.66
def room(x, y, z):
    front = np.maximum(abs(z-FZ+.1)-.1, -np.maximum(abs(x)-OX, y-OY))          # on duvar, ortasi acik
    inner = np.minimum(np.minimum(z, 3.0-abs(x)), 4.6-y); inner = np.where(z < FZ-.1, inner, 9)
    return np.minimum(front, inner)
def steps(x, y, z):                                                            # yuvarlak onlu zemin ve basamaklar: cene
    d = 9
    for i, (a, b) in enumerate(((2.02, 1.72), (2.46, 2.16), (2.90, 2.60))):
        x_ = x-.22; q = np.maximum(z-FZ, 0); r = np.sqrt((x_/a)**2+(q/b)**2); e = (r-1)*min(a, b)*.9
        e = np.where(z < FZ, abs(x_)-a, e)
        if i == 0: e = np.where(z < FZ-.1, -1, e)
        d = np.minimum(d, np.hypot(np.maximum(e, 0), np.maximum(y+.22*i, 0))+np.minimum(np.maximum(e, y+.22*i), 0)-.02)
    return np.minimum(d, y-BASE)
# ---- burun: somine ----
KY = np.array([.0, .24, .30, .80, .90, 1.02, 1.25, 1.6, 2.1, 2.7, 3.25, 4.6]); KW = [.80, .80, .60, .60, .56, .50, .40, .29, .21, .19, .24, .30]; KD = [.92, .92, .70, .70, .74, .74, .60, .42, .28, .17, .08, .04]
yy = np.linspace(0, 4.6, 400); from scipy.ndimage import gaussian_filter1d as gf
WT, DT = gf(np.interp(yy, KY, KW), 5, mode="nearest"), gf(np.interp(yy, KY, KD), 5, mode="nearest")
def nose(x, y, z):
    w, d = np.interp(y, yy, WT), np.interp(y, yy, DT)
    r = (abs(x/w)**2.3+abs(np.maximum(z, 0)/d)**2.3)**(1/2.3); hood = np.maximum((r-1)*np.minimum(w, d)*.75, .84-y)
    body = np.maximum(box(x, y-.55, z, .68, .32, .64, .05), 0-y)
    q = abs(x)-.32; ar = np.where(y > .56, np.hypot(q, y-.56)-.235, abs(q)-.235); ar = np.maximum(ar, .29-y)
    body = np.maximum(body, -np.maximum(ar, .12-z))                            # iki kemerli ocak agzi: burun delikleri
    shelf = box(x, y-.86, z, .88, .05, .84, .04)
    hearth = box(x, y-.13, z, .90, .15, 1.02, .03)
    return hood, body, np.minimum(shelf, hearth)
# ---- gozler: cerceveler ----
EY, EA, EB, EX = 2.72, .66, .39, 1.13
def frames(x, y, z):
    q = abs(x)-EX; p = np.maximum(abs(q)-EA, abs(y-EY)-EB)                     # p<0 resmin ici
    rail = np.hypot(np.maximum(abs(p-.075)-.045, 0), np.maximum(z-.075, 0))-.03
    return np.where(abs(p) < 1, np.minimum(rail, np.maximum(np.maximum(p, z-.03), -z)), 9)
# ---- agiz: kanepe ----
SX, SZ = .30, 3.60
def sofa(x, y, z):
    x = x-SX; a = abs(x); t = np.clip(a/1.04, 0, 1); w = np.sqrt(np.clip(1-t**2.2, 0, 1)); z = z-SZ
    yc, ry, zc, rz = .33+.16*t**2.2, .035+.205*w**1.1, .10, .05+.42*w
    lo = (((abs(y-yc)/ry)**2.3+(abs(z-zc)/rz)**2.3)**(1/2.3)-1)*np.minimum(ry, rz)
    lo = np.maximum(lo, (a-1.04)*.8)+.006*np.sin(np.arctan2(y-yc, z-zc)*2+x*9)*w
    w2 = np.clip(1-t**1.7, 0, 1)**.8; top = .53+.41*w2-.15*g(x, .15)+.05*g(a-.30, .17); bot = .46-.10*w2
    yc, ry, zc, rz = (top+bot)/2, (top-bot)/2+.006, -.24+.26*t**2, .035+.19*w2
    up = (((abs(y-yc)/ry)**2.3+(abs(z-zc+.2*(y-yc))/rz)**2.3)**(1/2.3)-1)*np.minimum(ry, rz); up = np.maximum(up, (a-1.04)*.8)
    pl = np.maximum((np.sqrt((x/.86)**2+((z-.08)/.40)**2)-1)*.36+.004*np.sin(np.arctan2(z-.08, x*.5)*70), abs(y-.10)-.10)   # altin puskul
    return lo, up, pl
# ---- sac: perdeler, korni, halkalar ----
RY, CZ = 4.50, FZ+.24
CY = np.array([-.62, -.3, .1, .6, 1.1, 1.7, 2.3, 2.9, 3.4, 3.8, 4.1, 4.4])
def prof(k): return gf(np.interp(np.linspace(-.7, 4.5, 500), CY, k), 14, mode="nearest")
yc_ = np.linspace(-.7, 4.5, 500)
LI, LO = prof([2.72, 2.50, 2.30, 2.12, 2.12, 2.26, 2.34, 2.20, 1.82, 1.30, .74, .26]), prof([3.95, 3.90, 3.80, 3.62, 3.55, 3.72, 3.84, 3.74, 3.55, 3.42, 3.36, 3.34])
RI, RO = prof([2.92, 2.72, 2.40, 2.16, 2.06, 2.12, 2.24, 2.20, 1.92, 1.42, .80, .10]), prof([3.80, 3.84, 3.86, 3.76, 3.62, 3.60, 3.76, 3.82, 3.66, 3.48, 3.36, 3.34])
def hairu(x, y):
    s = x > 0; a = abs(x); i = np.where(s, np.interp(y, yc_, RI), np.interp(y, yc_, LI)); o = np.where(s, np.interp(y, yc_, RO), np.interp(y, yc_, LO))
    return (a-i)/(o-i), i, o, s
def hair(x, y, z, fine=False):
    u, i, o, s = hairu(x, y); a = abs(x); wd = o-i
    ph = u*np.where(s, 6.5, 5.6)+np.where(s, .3, .9)+.12*np.sin(y*2.3+s*2)
    f = np.sin(2*np.pi*ph)*.5+.25*np.sin(2*np.pi*ph*1.9+1)
    th = .12+.085*f
    if fine: th = th+.007*np.sin(2*np.pi*ph*3.3+y*1.2)
    th = th*(.35+.65*np.sqrt(np.clip(1-np.clip(abs(u-.5)*2, 0, 1)**4, 0, 1)))+.05*sm(.5, 1.5, 2.2-abs(y-1.5))
    e = np.maximum(i-a, a-o)*.72; dz = abs(z-CZ)-th
    d = np.maximum(np.maximum(dz*.55, e), np.maximum(y-RY+.10, -.60-y)); return np.where(dz > .5, dz*.8, d)
def rod(x, y, z):
    r = np.hypot(y-RY, z-CZ); d = np.maximum(r-.045, abs(x)-3.62)
    d = np.minimum(d, np.sqrt((abs(x)-3.66)**2+(y-RY)**2+(z-CZ)**2)-.11)
    q = (np.clip(abs(x), .18, 3.3)-.18)/.3467; q = abs(x)-(np.round(q)*.3467+.18)
    return np.minimum(d, np.hypot(np.hypot(y-RY+.03, z-CZ)-.085, q)-.018)
def field(P, fine=False):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; h, b, m = nose(x, y, z); lo, up, pl = sofa(x, y, z)
    if fine:
        for s in (-.52, 0, .52): lo = lo+.012*g(x-SX-s*(1+.1*y), .010)
        for s in (-.40, .40): up = up+.012*g(x-SX-s, .010)
    return room(x, y, z), steps(x, y, z), h, b, m, frames(x, y, z), lo, up, pl, hair(x, y, z, fine), rod(x, y, z)
def dist(P): return np.minimum.reduce(field(P))

# ---- kamera: bas hizasindan biraz yuksek, ortanin saginda ----
eye = np.array([1.25, 2.95, 11.2]); aim = np.array([.10, 1.72, 2.3]); f = nz(aim-eye); r = nz(np.cross(f, [0, 1, 0])); up = np.cross(r, f)
X, Y = np.meshgrid((np.arange(W)+.5)/W*2-1, (np.arange(H)+.5)/H*2-1); FO = .505
F = nz(f+X[..., None]*FO*r-(Y*H/W)[..., None]*FO*up).reshape(-1, 3); O = np.broadcast_to(eye, F.shape)
def march(O, D, t0, t1, n=90, k=0):
    t = np.full(O.shape[0], float(t0)); live = np.ones(len(t), bool); s = np.ones(len(t))
    for _ in range(n):
        i = np.where(live)[0]
        if not len(i): break
        d = dist(O[i]+D[i]*t[i, None])
        if k: s[i] = np.minimum(s[i], np.clip(.5+.5*d*k/t[i], 0, 1))
        t[i] += np.clip(d*.85, .002, 2) if not k else np.clip(d*.9, .025, .5)
        live[i] = (t[i] < t1)&((d > .0018) if not k else (s[i] > .01))
    return t, s
t, _ = march(O, F, 4.0, 16, 110); P = O+F*t[:, None]
mat = np.argmin(np.stack(field(P)), 0); N = np.zeros_like(P); e = .005
for q in np.array_split(np.arange(len(P)), 4):
    fn = lambda Q: np.choose(mat[q], field(Q, True)); N[q] = nz(np.stack([fn(P[q]+e*k)-fn(P[q]-e*k) for k in np.eye(3)], -1))
# ---- isik: sol ustten, onden yumusak ----
L = nz(np.array([-.55, .80, 1.0])); sh = np.zeros(len(P)); S = P+N*.03; ls = ((0, 0), (.13, .08), (-.13, -.08))
for a, b in ls: sh += march(S, np.broadcast_to(nz(L+a*np.array([.88, 0, .48])+b*np.array([0, 1, 0])), S.shape), .03, 4.5, 30, 9)[1]/len(ls)
ao = np.ones(len(P))
for h, w in ((.05, .24), (.16, .24), (.42, .24)): ao -= w*np.clip(1-dist(P+N*h)/h, 0, 1)
ao = np.clip(ao, .15, 1); nl = np.clip(N@L, 0, 1); nh = np.clip(np.sum(N*nz(L-F), -1), 0, 1); x, y, z = P.T
inside = (z < FZ-.02)&(mat != 9)
sh = np.where(inside, .32+.68*sh, sh)                                          # perdenin arkasi tam kararmasin
v = (.42+.12*N[:, 1])*ao+.62*nl*sh
col = np.zeros_like(P); rng = np.random.default_rng(3)
def put(m, a): col[m] = a[m] if a.ndim > 1 else a
R = lambda v, st: c.ramp(v, st)
# duvarlar: ten rengi arka duvar, yanaklarda pembelik; on duvar mavi gri
skin = [(0, "#4a2620"), (.3, "#96604c"), (.6, "#d3a083"), (.85, "#ecc8a8"), (1.1, "#fbe8cf")]
wall = R(v+.03, skin); rouge = (g(abs(x)-1.55, .85)*g(y-1.40, .62)*(z < .3)*(.42+.14*(x > 0)))[:, None]; wall = wall*(1-rouge)+wall*np.array([1.02, .64, .60])*rouge
br = abs(x)-EX; by = 3.60-.42*(br-.05)**2-.10*sm(0, .8, br); bw = .050*sm(-.78, -.45, br)*(1-.75*sm(-.1, .80, br)); brow = sm(.018, -.018, abs(y-by)-bw)*(z < .1)*(abs(br) < .82)
wall = wall*(1-.6*brow[:, None])+rgb("#7d4c28")*.6*brow[:, None]
sk = (y < .20)&(mat == 0); wall[sk] = R(v*1.02+.06, [(0, "#4a2620"), (.5, "#c0957c"), (1.1, "#fff0dc")])[sk]
wall *= (1-.4*(g(y-.20, .012)*(mat == 0)))[:, None]
fw = z > FZ-.12; blue = R(v*(.72+.32*np.exp(-((x+2.6)/3.2)**2-((y-3.2)/2.4)**2)), [(0, "#0e1a20"), (.35, "#2c4a52"), (.7, "#5c8384"), (1.1, "#a5c0b4")])
bs = (y < BASE+.34)&fw; blue[bs] *= .72; blue *= (1-.45*g(y-BASE-.34, .014))[:, None]; put(mat == 0, np.where(fw[:, None], blue, wall))
# zemin: ten rengi tahtalar, onde yuvarlak basamaklar
bd = np.floor(x/.30+.5); tone = rng.random(60)[(bd+30).astype(int)%60]; of = rng.random(60)[(bd+30).astype(int)%60]*2
gap = np.maximum(g(x/.30+.5-bd, .03)+g(x/.30-.5-bd, .03), g((z+of)%2.1, .014))*(y > -.03)*(N[:, 1] > .8)
fl = R(v*(.93+.07*tone+.014*np.sin(x*150+2*np.sin(z*2+bd*5)))-.02, [(0, "#43211b"), (.3, "#8d5642"), (.6, "#cb9172"), (.9, "#e8b996"), (1.15, "#f8dcbd")])*(1-.26*gap)[:, None]
low = y < BASE+.012; lf = R(v*(.92+.05*np.sin(z*3+np.sin(x*1.3))), [(0, "#150f12"), (.4, "#3c2a2a"), (.8, "#6b4a40"), (1.15, "#94705a")])
put(mat == 1, np.where(low[:, None], lf, fl))
# burun: ten rengi baca, acik mermer raf, karanlik ocak
put(mat == 2, R(v+.05, skin)); hole = (z < .60)&(abs(abs(x)-.32) < .25)&(y < .82)
bod = R(v+.04, skin); dk = np.clip((.60-z)/.30, 0, 1)*hole; row = np.floor(y/.09); mort = np.maximum(g(y/.09-row-.5, .10), g((x/.2+.5*(row%2))%1-.5, .06))   # tugla astar, isli
brick = R(.20+.5*sm(.75, .30, y)+.12*N[:, 0], [(0, "#120909"), (.4, "#43201a"), (.8, "#84452f")])*(1-.45*mort)[:, None]; bod = np.where((dk > .12)[:, None], brick, bod*(1-.5*dk[:, None]))
put(mat == 3, bod); vein = g(np.sin(x*9+3*np.sin(z*5+y*3)+y*8), .14)
put(mat == 4, R(v*1.02+.02-.06*vein, [(0, "#3d2925"), (.4, "#94796c"), (.75, "#d9c4b1"), (1.1, "#fff6e6")]))
# gozler: altin cerceve; icinde gol, ortada yansimasiyla yuvarlak gorunen koyu ada
q = abs(x)-EX; xx = np.where(x > 0, x-EX, x+EX); yy2 = y-EY; pic = (np.maximum(abs(q)-EA, abs(yy2)-EB) < -.002)&(mat == 5)&(z < .06)
put(mat == 5, R(v*1.05+.5*nh**14, [(0, "#2a1607"), (.35, "#7d5118"), (.7, "#c9973c"), (1.0, "#f0d27e"), (1.5, "#fffbe0")]))
im = R((yy2+EB)/(2*EB), [(0, "#6f8b92"), (.30, "#a9bfbd"), (.49, "#e9e6d2"), (.52, "#f3ecd6"), (.72, "#c3cfca"), (1, "#7f99a3")])
rip = .02*np.sin(yy2*130+2*np.sin(xx*7))*(yy2 < 0); im = im*(1+rip)[:, None]
hl = .085*np.exp(-((abs(xx)-.62)/.26)**2)*(1+.25*np.sin(xx*17)); hm = sm(.012, -.012, abs(yy2)-hl)*(.85-.3*(yy2 < 0)); im = im*(1-hm[:, None])+rgb("#77919a")*hm[:, None]
tr = .5*np.sin(xx*61)+.5*np.sin(xx*103+1); rr = np.hypot((xx-.04)*.98, yy2)-.010*tr*(yy2 > 0)+rip*1.1
isl = sm(.262, .246, rr); up_ = yy2 > 0
lobe = np.maximum.reduce([1-np.hypot(xx-.04-px, yy2-py)/.115 for px, py in ((-.15, .06), (-.05, .15), (.06, .16), (.15, .07), (.01, .04))])
sun = .5-.5*(xx-.04)/.25; tree = R(.10+.75*np.clip(lobe, 0, 1)**.7*(.35+sun)+.6*yy2, [(0, "#0a1614"), (.35, "#1f3a30"), (.7, "#56794f"), (1, "#a5b878")])
refl = R(.42+.35*sun+.9*yy2+.16*np.sin(yy2*110+xx*8), [(0, "#0f2120"), (.5, "#2c4d48"), (1, "#6d938a")]); ic = np.where(up_[:, None], tree, refl)
im = im*(1-isl[:, None])+ic*isl[:, None]; im = im+(.42*g(yy2+.004, .010)*isl)[:, None]*(rgb('#dfe9dc')-im)
hi = sm(.05, .03, np.hypot(xx+.40, yy2-.17)); im = im*(1-hi[:, None])+rgb("#fff9e6")*hi[:, None]                     # gokte ay
lid = sm(.0, .10, yy2-.27+.42*xx**2); im = im*(1-.62*lid[:, None])+rgb("#33302f")*.62*lid[:, None]                   # ustte koyu bulut kusagi
im = im*(.62+.45*np.clip(v, 0, 1))[:, None]; put(pic, im)
# agiz: iki tonlu kanepe
sv = v+.30*nh**22*sh
put(mat == 6, R(sv, [(0, "#2c0409"), (.25, "#7a0d18"), (.55, "#c41f2b"), (.9, "#e8504a"), (1.3, "#ffb59c")]))
put(mat == 7, R(sv, [(0, "#240308"), (.25, "#5e0914"), (.55, "#9c1322"), (.9, "#c42c33"), (1.3, "#f08a78")])); put(mat == 8, R(v+.12*np.sin(np.arctan2(z-SZ-.08, x*.5)*70)-.05, [(0, "#2a1305"), (.35, "#7f5117"), (.7, "#cf9a3a"), (1.1, "#f6db8c")]))
# sac: sari perde, tel tel parlaklik
u, _, _, s = hairu(x, y); st = .55*np.sin(u*61+1.6*np.sin(y*1.1+u*5))+.45*np.sin(u*103+y*.7+2*np.sin(y*.8)); band = g(y-3.0-.25*np.sin(u*12), .42)+.7*g(y-1.15-.2*np.sin(u*9), .34)
put(mat == 9, R(v*1.04-.03+.05*st+.16*band*nl*sh+.08*nh**10, [(0, "#2e1706"), (.22, "#6f4312"), (.45, "#b5802c"), (.68, "#dfb557"), (.9, "#f4da8f"), (1.15, "#fff6cf")]))
put(mat == 10, R(v+.6*nh**16, [(0, "#1d0f06"), (.4, "#6b4317"), (.8, "#b98a3c"), (1.4, "#fff0b8")]))
im = np.clip(col, 0, 1).reshape(H, W, 3)
c.px = np.stack([np.asarray(Image.fromarray(im[..., k].astype(np.float32)).resize((c.W, c.H), 3), float) for k in range(3)], -1)
c.save("maewest")
