"""The Swallow's Tail (1983) uzerine: koyu zemine civilenmis soluk bez, kirlangic kuyrugu, S egrisi, viyolonselin ses delikleri."""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
from kit import Canvas, SS, curve
c = Canvas(288, 216, seed=5); L = np.array([-.62, -.56, .55]); L /= np.linalg.norm(L); one = np.ones_like(c.X)
# ---- koyu zemin ----
c.fill(one, c.ramp(c.noise(1.5, 14)*.4+c.noise(20)*.4, [(0, "#0b0c09"), (.6, "#1b1c15"), (1, "#2f3024")]))
# ---- bez: civilerden gerilir, aralari iceri coker ----
TOP = [(9, 8), (62, 11), (127, 7), (186, 12), (236, 8), (279, 10)]
RIG = [(281, 66), (278, 129), (281, 206)]
BOT = [(222, 209), (163, 205), (96, 209), (48, 206), (8, 208)]
LEF = [(11, 142), (7, 72)]
N = TOP+RIG+BOT+LEF; mid = np.array([144, 108]); edge = []; rg = np.random.default_rng(8)
for i, a in enumerate(N):
    a = np.array(a, float); b = np.array(N[(i+1) % len(N)], float); n = np.array([-(b-a)[1], (b-a)[0]])/np.hypot(*(b-a)); l = np.hypot(*(b-a)); s = l*rg.uniform(.10, .15)
    out = (a-mid)/np.hypot(*(a-mid))*3.2
    for t in np.linspace(0, 1, 16, endpoint=False):
        w = t; o2 = (b-mid)/np.hypot(*(b-mid))*3.2
        edge.append(tuple(a*(1-w)+b*w+n*s*np.clip(np.sin(np.pi*w), 0, 1)**.8+out*(1-w)**6+o2*w**6))
sheet = c.blur(c.poly(edge), .12)
c.mul(c.blur(c.shift(sheet, 3, 4), 2.5)*.9, .35)
# yukseklik alani: civi kirisiklari + ortadaki derin cokuntu
Z = np.zeros_like(c.X)
def ridge(pts, h, asym=0.):
    global Z
    p = curve(pts, False, 24); d, i = cKDTree(p[:, :2]).query(np.stack([c.X[::4, ::4].ravel(), c.Y[::4, ::4].ravel()], -1)); sh = c.X[::4, ::4].shape
    t = np.linspace(0, 1, len(p)); a = np.clip(t/.06, 0, 1)*(1-t)**.8
    tg = np.gradient(p[:, :2], axis=0); q = np.stack([c.X[::4, ::4].ravel(), c.Y[::4, ::4].ravel()], -1)-p[i, :2]; sg = np.sign(q[:, 0]*tg[i, 1]-q[:, 1]*tg[i, 0])
    e = (h*p[i, 2]*a[i]*np.exp(-(d/(p[i, 2]*(1+asym*sg)))**2)).reshape(sh); Z += np.kron(e, np.ones((4, 4)))
for (x, y) in N:
    v = mid-np.array([x, y]); base = np.arctan2(v[1], v[0]); ln = rg.uniform(26, 46)
    for da in (-.42, .05, .46):
        a = base+da+rg.uniform(-.12, .12); l = ln*rg.uniform(.6, 1.1)*(1.25 if abs(da) < .1 else .8)
        ridge([(x+np.cos(a)*3, y+np.sin(a)*3, 1.2), (x+np.cos(a)*l*.5, y+np.sin(a)*l*.5, 3), (x+np.cos(a+.1)*l, y+np.sin(a+.1)*l, 5)], .42, .25)
# ortadaki ortu kivrimlari: ustteki iki cividen kuyrugun dugumune dogru toplanir
for pts, h, s in (([(64, 16, 3), (84, 60, 8), (104, 104, 9), (118, 150, 4)], -.75, .3), ([(128, 14, 3), (108, 58, 8), (112, 104, 9), (122, 146, 4)], .50, -.3), ([(187, 18, 3), (176, 62, 9), (152, 108, 10), (126, 150, 4)], -.85, -.3),
                  ([(187, 16, 3), (160, 44, 7), (140, 84, 9), (126, 130, 5)], .55, .3), ([(66, 16, 2), (98, 34, 6), (134, 42, 8), (170, 36, 5)], .40, .2), ([(236, 14, 2), (206, 60, 7), (180, 104, 10), (170, 140, 6)], .42, .3), ([(276, 128, 2), (236, 124, 6), (200, 132, 9), (170, 128, 6)], .5, .3)): ridge(pts, h, s)
Z += c.bump(92, 74, 15, 26, -9, -14)+c.bump(158, 92, 18, 24, -8, 22)+(gaussian_filter(c.rng.random(Z.shape), 14*SS)-.5)*50
Z = gaussian_filter(Z, 1.6*SS)
s = c.light(Z, L); occ = gaussian_filter(Z, 10*SS)-Z
br = (c.noise(.8, 5)-.5)*.07
lum = np.clip((s-.55)*1.05+.80-np.clip(occ, 0, 7)*.1+br+.05*(1-c.X/288), .2, 1)
CL = [(0, "#3c4252"), (.25, "#6d7488"), (.46, "#a0a7b8"), (.64, "#cdd1dc"), (.8, "#e6e8ec"), (1, "#fbfaf5")]
cloth = c.ramp(lum, CL); c.fill(sheet, cloth)
rim = np.clip(sheet-c.shift(sheet, .9, 1), 0, 1); c.fill(rim, "#ffffff", .6); rim = np.clip(sheet-c.shift(sheet, -1, -1), 0, 1); c.mul(rim, .72)
# ---- boya ----
zy, zx = np.gradient(Z, 1/SS); Ys, Xs = np.mgrid[0:c.H, 0:c.W].astype(float)
def bend(m): return map_coordinates(m, [Ys+zy*.9*SS, Xs+zx*.9*SS], order=1, mode="nearest")
shade = (.62+.5*lum)[..., None]
def ink(m, col, a=.96, halo=0):
    m = bend(m)*sheet
    if halo: c.fill(c.blur(m, .9)*sheet, "#ffffff", halo)
    from kit import rgb
    c.fill(m*(1-.12*np.clip((c.noise(.5)-.6)*5, 0, 1)), rgb(col)*shade, a)
BLK, RED, REDL = "#15160f", "#b81a14", "#e2483a"
def line(p, w): return c.stroke([tuple(q)+(w,) for q in p], smooth=False)
# viyolonselin gri kenari, bezin solunda kesilir
A = [(-6, 28), (20, 27.4), (31, 32), (35.4, 42), (33.6, 50.4), (36.4, 55.4)]; B = [(36.4, 55.4), (29.6, 58.6), (26.6, 66), (28.6, 73.4), (37.6, 76)]; C = [(37.6, 76), (35.4, 82), (40.6, 92), (40, 106), (31.4, 115), (18, 118), (-6, 119)]
out = np.vstack([curve(p, False, 16) for p in (A, B, C)]); body = c.poly(out)*sheet
c.fill(c.blur(c.shift(body, 1.6, 2), 1.4)*sheet, "#5a6072", .5)
c.fill(body, c.ramp(np.clip(c.noise(9, .7)*.7+.18+lum*.12, 0, 1), [(0, "#4e4c55"), (.5, "#77747d"), (1, "#a5a2a8")]))
dep = c.shift(c.poly(out), -7, -1.6); side = np.clip(body-dep, 0, 1); c.fill(side, c.ramp(np.clip((c.X-16)/26+c.noise(1)*.2, 0, 1), [(0, "#6e6c78"), (.6, "#5b5964"), (1, "#454450")]))
c.fill(c.stroke([(x-7, y-1.6) for x, y in out], .7, False)*body, "#b9b7bd", .75); c.fill(c.stroke(out, 1, False)*sheet, "#34333c", .75)
# kirlangic kuyrugu: x^5+ax^3+bx^2+cx ailesinin a=-1 kesiti
st = lambda x: (-(10*x**3-3*x), 15*x**4-3*x*x); CX, CY, K, DEG = 122, 178, 53, 7
def P(b, w, f=1.14): a = np.radians(DEG); b, w = np.asarray(b)*K, -np.asarray(w)*K*f; return np.stack([CX+b*np.cos(a)-w*np.sin(a), CY+b*np.sin(a)+w*np.cos(a)], -1)
x = np.linspace(-.70, .715, 700); T = P(*st(x)); X0 = P([0], [.45])[0]
ink(line(T, 1.75), BLK, .97, .75)
# S egrisi: kuspun kesiti; kuyrugun dugumunden gecer, ustte saga acilir
t = np.linspace(-1.12, 1.235, 500); u = t**3-.70*t; sx, sy = 92, 40; ti = -.93; S = np.stack([u*sx, -t*sy], -1); S += X0-np.array([(ti**3-.7*ti)*sx, -ti*sy])
ink(line(S, 1.35), BLK, .95, .5)
i1, i2 = int(np.argmin(S[:, 0]+(t < 0)*999)), int(np.argmax(S[:, 0]-(t > 0)*999)); yb = 187
ink(line([S[i1], (X0[0]+1, X0[1]), ], 1.0), "#2d2a22", .9); 
ink(line([S[i2], (S[i2][0], yb)], 1.0), "#2d2a22", .9); up = S[np.where(t > 0)[0]][np.argmin(abs(S[t > 0][:, 0]-S[i2][0])+(t[t > 0] < .7)*999)]; ink(line([up, S[i2]], 1.0), "#2d2a22", .9)
xm = S[i2][0]-23; low = S[t < -.5]; q = low[np.argmin(abs(low[:, 0]-xm))]; ink(line([q, (xm, yb-1)], 1.0), "#2d2a22", .9)
# kucuk catlak
q = S[i1]; ink(c.stroke([(q[0]-5, q[1]-1, .4), (q[0], q[1]+.6, 1), (q[0]+7, q[1]+4, 1.3), (q[0]+13, q[1]-.4, .9), (q[0]+20, q[1]-2, .8), (q[0]+25, q[1]-6.4, .6), (q[0]+32, q[1]-6, .3)], smooth=False), "#3b3a3e", .85)
# ses deligi: iki ucu kivrik S, uclarda yuvarlak
def fhole(cx, cy, h, w, deg=0, flip=1):
    up = [(-.035, -.10, 1), (-.072, -.20, .92), (-.1, -.31, .72), (-.075, -.43, .42), (.0, -.495, .30), (.085, -.47, .26), (.115, -.40, .22), (.075, -.345, .22)]
    p = [(-x, -y, k) for x, y, k in up[::-1]]+[(0, 0, 1)]+up; a = np.radians(deg)
    R = lambda x, y: (cx+h*(flip*x*np.cos(a)-y*np.sin(a)), cy+h*(flip*x*np.sin(a)+y*np.cos(a)))
    m = c.stroke([R(x, y)+(max(k*w, .5),) for x, y, k in p]); r = w*.62
    for s in (1, -1): m = np.maximum(m, c.ellipse(*R(s*.055, -s*.375), r, r))
    return m
c0 = P([0], [2.17])[0]
for f in (-1, 1): ink(fhole(c0[0]+f*10, c0[1]+f*1, 30, 3, 7-f*5, f), BLK, .98, .4)
R1 = fhole(239, 133, 88, 6.6, 28, -1); ink(R1, RED, 1, .5); g = bend(R1); c.fill(np.clip(g-c.shift(g, .7, .7), 0, 1), REDL, .8); c.fill(g*np.clip((c.noise(.35)-.6)*5, 0, 1), "#7d0f0d", .45)
tr = P([0], [.17])[0]; ink(fhole(tr[0], tr[1], 19, 1.7, -10, -1), RED, 1, .2)
# ---- civiler ----
for x, y in N:
    m = c.ellipse(x, y, 4.1, 4); c.mul(c.blur(c.shift(m, 1.4, 1.8), 1), .35); c.solid(m, [(0, "#1e0f0a"), (.5, "#4f2c1f"), (.8, "#7a4a37"), (1, "#a87660")], L, 2, bump=c.noise(1)*.8); 
c.save("swallowtail", colors=84, dither=.007)
