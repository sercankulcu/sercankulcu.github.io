"""Rainy Taxi (Paris, 1938) uzerine: sarmasikli eski siyah taksi, icine yagmur yagar; sofor ve yolcu manken. Uc boyutlu yuzeyler; bakis acisi, acik kapi ve duruslar bizim."""
import numpy as np
from scipy.interpolate import PchipInterpolator as PI
from scipy.ndimage import gaussian_filter, map_coordinates, minimum_filter
from kit import Canvas, curve, rgb
c = Canvas(288, 208, seed=5); W, H = c.W, c.H; A = lambda *v: np.array(v, float); rng = np.random.default_rng(12)
unit = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def prof(d): return PI([k[0] for k in d], [k[1] for k in d], extrapolate=True)
def st(x, y, z): return np.stack(np.broadcast_arrays(x, y, z), -1).astype(float)
clip = np.clip; pi2 = 2*np.pi

# ---- kamera (cm; araba -x yonune bakar, y yukari, z bize dogru) ----
az, el = np.radians(-33), np.radians(9); T0 = A(-6, 87, 0); DIST, F = 640, 1850
back = A(np.sin(az)*np.cos(el), np.sin(el), np.cos(az)*np.cos(el)); right = unit(np.cross(A(0, 1, 0), back)); up = np.cross(back, right); EYE = T0+back*DIST
def proj(P):
    q = P-EYE; d = -(q@back); return W*.5+(q@right)*F/d, H*.5-(q@up)*F/d, d
VOL = gaussian_filter(np.random.default_rng(3).random((64, 64, 64)), 1.1, mode="wrap"); VOL = clip((VOL-.5)/VOL.std()/5+.5, 0, 1)
def noise(P, f): return map_coordinates(VOL, (P.reshape(-1, 3)*f).T, order=1, mode="grid-wrap").reshape(P.shape[:-1])
ZB = np.full(W*H, 1e9); NB, PB, CB = [np.zeros((W*H, 3), np.float32) for _ in range(3)]; GB = np.zeros(W*H, np.float32); CLOUD = []
def splat(P, n, col, gloss, dens=16):
    P, n, col = P.reshape(-1, 3), n.reshape(-1, 3), np.broadcast_to(col, P.shape).reshape(-1, 3)
    CLOUD.append(P[rng.integers(0, len(P), len(P)//dens+30)].astype(np.float32))
    x, y, d = proj(P); xi, yi = np.round(x).astype(int), np.round(y).astype(int); ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
    idx = (yi*W+xi)[ok]; P, n, col, d = P[ok], n[ok], col[ok], d[ok]; o = np.argsort(-d)
    w = np.full(W*H, -1); w[idx[o]] = o; hit = np.nonzero(w >= 0)[0]; w = w[hit]; near = d[w] < ZB[hit]; hit, w = hit[near], w[near]
    ZB[hit] = d[w]; NB[hit] = n[w]; PB[hit] = P[w]; CB[hit] = col[w]; GB[hit] = gloss
def surf(fn, color, gloss, out=None, mask=None, step=.62):
    """fn(u,v) nokta; normal ic noktadan (out) disari, out yoksa kameraya bakar."""
    g = np.linspace(0, 1, 40); U, V = np.meshgrid(g, g, indexing="ij"); x, y, _ = proj(fn(U, V))
    nu = int(np.hypot(np.diff(x, axis=0), np.diff(y, axis=0)).max()*39/step)+8; nv = int(np.hypot(np.diff(x, axis=1), np.diff(y, axis=1)).max()*39/step)+8
    U, V = np.meshgrid(np.linspace(0, 1, min(nu, 2400)), np.linspace(0, 1, min(nv, 2400)), indexing="ij"); P = fn(U, V)
    n = unit(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))); ref = P-out(U, V) if out is not None else EYE-P
    n = n*np.where((ref*n).sum(-1, keepdims=True) < 0, -1, 1)
    col = color(U, V, P, n) if callable(color) else np.broadcast_to(rgb(color), P.shape)
    if mask is not None: k = mask(U, V, P); P, n, col = P[k], n[k], col[k]
    if len(P): splat(P, n, col, gloss)
def tube(pts, color, gloss=.5, hint=(.1, 1, .05), flat=1., rip=None, mask=None):
    """pts: (x,y,z,r) ya da (x,y,z,r,rb); uclari yuvarlak. flat: ikinci yaricap orani."""
    q = np.array(pts, float); q = curve(q, False, 14) if len(q) > 2 else np.linspace(q[0], q[1], 16)
    s = np.linspace(0, 1, len(q)); tn = unit(np.gradient(q[:, :3], axis=0)); L = np.linalg.norm(np.diff(q[:, :3], axis=0), axis=1).sum()
    sm = lambda a, t: np.stack([np.interp(t, s, a[:, i]) for i in range(a.shape[1])], -1); cen = lambda u, v: sm(q[:, :3], u)
    def fn(u, v):
        C, t = sm(q, u), unit(sm(tn, u)); a = unit(np.cross(t, A(*hint))); b = np.cross(a, t); r = np.maximum(C[..., 3:4], .02); rb = C[..., 4:5] if C.shape[-1] > 4 else r*flat
        e = np.minimum(u, 1-u)[..., None]*L/r; k = np.sqrt(clip(1-(1-clip(e, 0, 1))**2, 1e-4, 1)); th = v[..., None]*pi2
        if rip is not None: k = k*(1+rip(u, v)[..., None])
        return C[..., :3]+(a*np.cos(th)*r+b*np.sin(th)*rb)*k
    surf(fn, color, gloss, cen, mask)
def ball(o, r, color, gloss=.5, fr=None, fnr=None):
    ex, ey, ez = fr if fr is not None else (A(1, 0, 0), A(0, 1, 0), A(0, 0, 1)); o = A(*o); r = A(*r)
    def loc(u, v): p, t = u*np.pi, v*pi2; return np.sin(p)*np.cos(t), np.cos(p), np.sin(p)*np.sin(t)
    def fn(u, v):
        a, b, f = loc(u, v); a, b, f = (a*r[0], b*r[1], f*r[2]) if fnr is None else fnr(a, b, f); return o+a[..., None]*ex+b[..., None]*ey+f[..., None]*ez
    surf(fn, (lambda u, v, P, n: color(*loc(u, v), P)) if callable(color) else color, gloss, lambda u, v: o+0*fn(u, v))
def quad(p, a, b, color, gloss=.3, mask=None):
    p, a, b = A(*p), A(*a), A(*b); surf(lambda u, v: p+a*u[..., None]+b*v[..., None], color, gloss, None, mask)
def rr(x, y, x0, x1, y0, y1, r): dx, dy = np.abs(x-(x0+x1)/2)-(x1-x0)/2+r, np.abs(y-(y0+y1)/2)-(y1-y0)/2+r; return np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))+np.minimum(np.maximum(dx, dy), 0)-r
def frame(f): f = unit(A(*f)); a = unit(np.cross(A(0, 1, 0), f)); return a, np.cross(f, a), f   # yan, yukari, ileri

# ==== ARABA ====
BK, CH = "#121318", "#a9acb0"
sec = curve([(44, 63), (76, 67), (108, 67.5), (134, 65), (154, 61), (166, 53), (172, 36), (174, 0)], False, 30); sec = np.vstack([sec, (sec*A(1, -1))[-2::-1]]); sl = np.r_[0, np.cumsum(np.hypot(*np.diff(sec, axis=0).T))]; sl /= sl[-1]
def cab(x, v, off=0.):
    y, z = np.interp(v, sl, sec[:, 0]), np.interp(v, sl, sec[:, 1]); q = clip((x-112)/52, 0, 1); f = clip((-42-x)/14, 0, 1)
    y = y-off*clip((y-140)/30, 0, 1)-8*f**2*clip((y-140)/34, 0, 1)-q**3*.24*np.maximum(y-60, 0); z = z*(1-off/66)*np.sqrt(1-.995*q**4); return st(x, y, z)
FW, RD, RW = (-40, 27, 112, 159, 9), (38, 115, 51, 160, 9), (38, 113, 112, 159, 9)
def solidpart(P):   # pencere ve kapi bosluklari disinda kalan sac
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; side = np.abs(z) > 30; hole = rr(x, y, *FW) < 0
    hole = hole | np.where(z > 0, rr(x, y, *RD) < 0, rr(x, y, *RW) < 0); return ~(hole & side)
def paint(u, v, P, n):
    x, y = P[..., 0], P[..., 1]; g = (np.abs(rr(x, y, -46, 32, 49, 166, 9)) < .55) & (np.abs(P[..., 2]) > 40); return np.where(g[..., None], rgb("#020203"), rgb(BK))
X0, X1 = -56, 163; cx = lambda u: X0+(X1-X0)*u
surf(lambda u, v: cab(cx(u), v), paint, 2., lambda u, v: st(clip(cx(u), -40, 110), 0*u+110, 0*u), lambda u, v, P: solidpart(P))
def cloth(u, v, P, n): return rgb("#a58b6a")*(.9+.2*noise(P, .3))[..., None]*(1-.35*(np.abs((P[..., 0] % 26)-13) < .5))[..., None]
surf(lambda u, v: cab(cx(u), v, 3.), cloth, .1, None, lambda u, v, P: solidpart(P) & (P[..., 0] < 150))
def rim(o, col=BK, r=1.9, gl=2., side=1, k=3.):   # pencere cercevesi
    x0, x1, y0, y1, R = o; t = np.linspace(0, pi2, 80); a = lambda s: np.sign(s)*np.abs(s)**.28; x = (x0+x1)/2+(x1-x0)/2*a(np.cos(t)); y = (y0+y1)/2+(y1-y0)/2*a(np.sin(t))
    i = len(sl)//2; z = np.interp(y, sec[:i, 0], sec[:i, 1])-1.2; tube([(p, q, side*w, r) for p, q, w in zip(x, y, z)], col, gl, (.02, .05, 1))
rim(FW); rim(RD, r=1.7); rim(FW, side=-1); rim(RW, side=-1); rim((-38.6, 25.6, 113.4, 157.6, 9), CH, .7, 3.)
tube([(X0, 106.5, 67.6, 1.1), (-10, 106.5, 68, 1.1), (33, 106.5, 68, 1.1)], BK, 2.); tube([(20, 101, 68, 1.1), (20, 101, 71, 1.1)], CH, 3.); tube([(21, 101, 71, 1.2), (14, 101, 71.5, 1.3), (9, 100.5, 71, .9)], CH, 3.)
# on cam cercevesi, torpido ve bolme
quad((X0, 44, -63), (0, 64, 0), (0, 0, 126), BK, 2.); quad((X0, 108, -64), (18, 0, 0), (0, 0, 128), "#2a2019", .5)
wz = [(X0-.5, 110, 62), (X0-.5, 140, 60), (X0-.5, 157, 55), (X0-.5, 160, 40), (X0-.5, 160, -40), (X0-.5, 157, -55), (X0-.5, 140, -60), (X0-.5, 110, -62)]; tube([p+(2.2,) for p in wz], BK, 2., (1, .02, .01)); tube([(X0-1, 110, -63, 2.), (X0-1, 110, 0, 2.), (X0-1, 110, 63, 2.)], BK, 2., (1, .02, .01)); tube([(X0, 110, 0, 1.2), (X0, 160, 0, 1.2)], BK, 2., (1, 0, 0))
# kaput
HWb = prof([(-154, 26), (-120, 33), (-85, 42), (-68, 52), (-55, 65)]); HTb = prof([(-154, 101), (-120, 105), (-80, 108), (-55, 109.5)])
def hood(x, v):
    t = np.pi*v; k = (np.abs(np.cos(t))**4+np.abs(np.sin(t))**4)**-.25; return st(x, 56+(HTb(x)-56)*np.sin(t)*k, HWb(x)*np.cos(t)*k)
def hoodc(u, v, P, n):
    x, y = P[..., 0], P[..., 1]; lv = (x > -138) & (x < -84) & (y > 66) & (y < 92) & (((x+138) % 6) < 2.1); g = (np.abs(x+76) < .6) | (np.abs(P[..., 2]) < .5); return np.where((lv | g)[..., None], rgb("#030304"), rgb(BK))
hx = lambda u: -154+98*u
surf(lambda u, v: hood(hx(u), v), hoodc, 2., lambda u, v: st(hx(u), 80+0*u, 0*u)); quad((-150, 42, 30), (96, 0, 12), (0, 16, 0), BK, 1.2)
for x in np.arange(-137, -84, 6): quad((x+1.8, 66, float(HWb(x+2))+.1), (3, 0, 1.6), (0, 26, 0), BK, 2.)
# izgara
def gr(u, v): return st(-155.5-2.5*np.cos((v-.5)*np.pi), 50+u*(52-5*np.abs(2*v-1)**3), (v-.5)*2*(27-6*(1-u)**2))
surf(gr, lambda u, v, P, n: np.where((np.abs((P[..., 2] % 4)-2) < .8)[..., None], rgb("#8f9296"), rgb("#0b0b0e")), 1.5)
t = np.linspace(0, 1, 9); ed = [(-156, 50, 21.5)]+[(-156, 50+45*k, 21.5+5.5*(1-(1-k)**2)) for k in t[1:]]+[(-157, 100.5, 21), (-158, 102.5, 0)]; tube([p+(2.3,) for p in ed]+[(a, b, -z, 2.3) for a, b, z in ed[-2::-1]], CH, 3., (1, .02, .01)); tube([(-157, 50, 22, 2), (-158, 48, 0, 2), (-157, 50, -22, 2)], CH, 3., (1, .02, .01)); ball((-156, 106, 0), (2.6, 3, 2.6), CH, 3.)
# camurluklar ve basamak
def fender(path, z0, z1, zs=1):
    q = curve(path, False, 20); s = np.linspace(0, 1, len(q))
    def fn(u, v):
        x, y = np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1]); tx, ty = np.interp(u, s, np.gradient(q[:, 0])), np.interp(u, s, np.gradient(q[:, 1])); m = np.hypot(tx, ty); nx, ny = -ty/m, tx/m
        w = clip(v/.78, 0, 1); lip = clip((v-.78)/.22, 0, 1); h = 7*np.sqrt(np.maximum(1-(2*w-1)**2*.9, 0))-2.2-lip*9*clip((1-u)/.22, 0, 1); return st(x+nx*h, y+ny*h, zs*(z0+(z1-z0)*w+lip*1.2))
    surf(fn, BK, 2.)
for s in (1, -1):
    fender([(-176, 44), (-172, 60), (-158, 73), (-138, 79), (-116, 77), (-98, 66), (-84, 50), (-70, 38), (-54, 33)], 36 if s > 0 else 34, 84, s)
    fender([(78, 33), (86, 44), (94, 60), (108, 72), (126, 77), (146, 73), (162, 60), (172, 40)], 58, 84, s)
ball((4, 33, 73), (72, 3, 14), BK, 1.5, None, lambda a, b, f: tuple(np.sign(k)*np.abs(k)**p*r for k, p, r in ((a, .25, 72), (b, .6, 2.6), (f, .35, 13))))
for z in (66, 71, 76, 81): tube([(-56, 35.8, z, .7), (74, 35.8, z, .7)], "#4a4a4e", 1.)
quad((-56, 34, 62), (140, 0, 0), (0, 14, 1), BK, 1.5)
# tekerlekler
def wheel(x, z, s):
    ez = A(0, 0, s); P0 = A(x, 33, z)
    def rev(r, h): return lambda u, v: P0+st(r(u)*np.cos(v*pi2), r(u)*np.sin(v*pi2), s*h(u))
    ins = lambda u, v: P0+0*rev(lambda u: u, lambda u: u)(u, v)-ez*9
    ty = lambda u, v: P0+st((26.5+6.5*np.cos(u*pi2))*np.cos(v*pi2), (26.5+6.5*np.cos(u*pi2))*np.sin(v*pi2), 7*np.sin(u*pi2))
    surf(ty, lambda u, v, P, n: rgb("#26262a")*(1-.6*((np.abs((v*64) % 1-.5) < .16) & (np.cos(u*pi2) > .55)))[..., None], .35, lambda u, v: P0+st(26.5*np.cos(v*pi2), 26.5*np.sin(v*pi2), 0*u))
    H_ = prof([(0, 5.), (.3, 4.5), (.55, 1.5), (.9, 2.5), (1, 5.5)]); surf(rev(lambda u: 21.5*u, H_), lambda u, v, P, n: np.where(((np.abs(u-.93) < .025) | ((np.abs(((v*10) % 1)-.5) < .13) & (np.abs(u-.68) < .07)))[..., None], rgb("#08080a"), rgb("#4b4f56")), 1.5, ins)
    surf(rev(lambda u: 8*u, lambda u: 5+4*np.sqrt(1.001-u*u)), CH, 3., ins)
wheel(-126, 68, 1); wheel(124, 68, 1); wheel(-126, -68, -1)
# farlar ve tampon
for z in (44, -44):
    ball((-146, 87, z), (0, 0, 0), BK, 2., None, lambda a, b, f: (np.where(a > 0, 15*a, 4*a), 11.5*b, 11.5*f)); tube([(-146, 76, z, 2), (-144, 66, z*1.05, 2.6)], BK, 2., (1, 0, 0))
    t = np.linspace(0, pi2, 40); tube([(-149.5, 87+11.4*np.cos(k), z+11.4*np.sin(k), 1.4) for k in t], CH, 3., (1, .02, .01))
    surf(lambda u, v, z=z: st(-150-3.5*np.sqrt(1.001-u*u), 87+11*u*np.cos(v*pi2), z+11*u*np.sin(v*pi2)), lambda u, v, P, n: rgb("#c9cdc8")*(.72+.12*np.sin(P[..., 2]*2.6)-.35*(u < .2))[..., None], 1.6)
for y in (45, 52): tube([(-172, y, 78, 2.6), (-181, y, 55, 2.6), (-184, y, 0, 2.6), (-181, y, -55, 2.6), (-172, y, -78, 2.6)], CH, 3., (0, 1, 0), .6)
# acik arka kapi: menteşe arkada
th = np.radians(84); dd, dn = A(-np.cos(th), 0, np.sin(th)), A(-np.sin(th), 0, -np.cos(th)); HP = A(117.5, 0, 68.5)
def door(s, y, k): return HP+dd*np.asarray(s)[..., None]+A(0, 1, 0)*np.asarray(y)[..., None]+dn*np.asarray(k)[..., None]
dmask = lambda u, v, P: (lambda s, y: (rr(s, y, 0, 77, 51, 160, 9) < 0) & (rr(s, y, 7, 70, 112, 153, 7) > 0))((P-HP)@dd, P[..., 1])
def trim(u, v, P, n):
    s, y = (P-HP)@dd, P[..., 1]; e = (np.abs(rr(s, y, 8, 69, 58, 100, 6)) < .7); b = rgb("#8d7354")*(.9+.2*noise(P, .3))[..., None]; f = (rr(s, y, 4, 73, 54, 157, 7) > 0) | (y > 108); return np.where(e[..., None], b*.45, np.where(f[..., None], rgb(BK)*1., b))
surf(lambda u, v: door(77*u, 51+109*v, 4+0*u), trim, .35, None, dmask); surf(lambda u, v: door(77*u, 51+109*v, 0*u), BK, 2., None, dmask)
def drim(s0, s1, y0, y1, k, r, col, gl):
    t = np.linspace(0, pi2, 80); a = lambda s: np.sign(s)*np.abs(s)**.28; tube([tuple(door((s0+s1)/2+(s1-s0)/2*a(np.cos(q)), (y0+y1)/2+(y1-y0)/2*a(np.sin(q)), k))+(r,) for q in t], col, gl, tuple(dn+A(.01, .02, 0)))
drim(0, 77, 51, 160, 2, 2.4, BK, 2.); drim(7, 70, 112, 153, 2, 2.3, BK, 2.); drim(8.4, 68.6, 113.4, 151.6, 4, .7, CH, 3.)
tube([tuple(door(62, 104, 6))+(1.2,), tuple(door(54, 103, 7.5))+(1.2,)], CH, 3.); ball(door(62, 104, 5), (2.4, 2.4, 2.4), CH, 3.)

# ==== IC MEKAN ====
LE = lambda u, v, P, n: rgb("#7a2f24")*(.85+.3*noise(P, .2))[..., None]*(1-.45*np.exp(-(((P[..., 2]+66) % 12-6)/.8)**2))[..., None]
box = lambda o, r, col, g=.6: ball(o, (1, 1, 1), (lambda a, b, f, P: col(0, 0, P, 0)) if callable(col) else col, g, None, lambda a, b, f: tuple(np.sign(k)*np.abs(k)**.4*q for k, q in zip((a, b, f), r)))
quad((X0, 50, -62), (200, 0, 0), (0, 0, 124), "#3a2a20", .8); box((130, 66, 0), (30, 11, 60), LE); box((146, 100, 0), (11, 34, 58), LE)
box((26, 66, 0), (22, 10, 60), LE); box((47, 88, 0), (6, 27, 59), LE)
for z in (22, -22): tube([(-48, 167, z*1.4, 1.1), (30, 170.2, z*1.3, 1.1), (112, 169, z*1.3, 1.1)], "#b87b45", 2.)   # yagmur borulari
tube([(112, 168.5, -30, 1.1), (113, 169.5, 0, 1.1), (112, 168.5, 30, 1.1)], "#b87b45", 2.)

SK = "#e8c4a6"
def face(o, f, sc=1., glasses=False):
    fr = frame(f); g2 = lambda a, b, a0, b0, ra, rb: np.exp(-((a-a0)/ra)**2-((b-b0)/rb)**2)
    def shape(a, b, f):
        fw = clip(f*3, 0, 1); r = 1+fw*(.20*g2(a, b, 0, -.10, .11, .17)+.06*g2(a, b, 0, .05, .08, .2)-.07*(g2(a, b, .36, .1, .2, .13)+g2(a, b, -.36, .1, .2, .13))+.05*g2(a, b, 0, -.5, .24, .08)+.06*g2(a, b, 0, -.85, .25, .16)+.03*(g2(a, b, .5, -.2, .2, .2)+g2(a, b, -.5, -.2, .2, .2)))
        return a*7.7*(1-.30*clip(-b, 0, 1)**1.5)*r*sc, b*11.4*sc*r**.3, f*9.6*r*sc
    def col(a, b, f, P):
        w = f > .2; k = np.broadcast_to(rgb(SK), a.shape+(3,))*1.; bl = (g2(a, b, .5, -.22, .2, .16)+g2(a, b, -.5, -.22, .2, .16))*w; k = k*(1-.35*bl[..., None])+rgb("#d9715f")*.35*bl[..., None]
        k[w & (np.abs(a) < .25-.8*np.abs(b+.5)) & (np.abs(b+.5) < .10)] = rgb("#b0232b")
        for s in (-1, 1):
            q = a-s*.36; k[w & (np.abs(b-.10) < .10-1.8*q*q)] = rgb("#f4efe6"); k[w & (np.hypot(q+.02, (b-.10)) < .085)] = rgb("#24435c"); k[w & (np.abs(b-(.18-1.8*q*q)) < .035) & (np.abs(q) < .21)] = rgb("#1c1210"); k[w & (np.abs(b-(.36-1.2*q*q)) < .03) & (np.abs(q) < .2)] = rgb("#6d4425")
        return k
    ball(o, (1, 1, 1), col, .7, fr, shape); return fr, A(*o)
LOC = lambda fr, o, p: tuple(o+fr[0]*p[0]+fr[1]*p[1]+fr[2]*p[2])
# ---- sofor: koyu uniforma, kopek baligi agzi ----
UN = "#39456b"
tube([(30, 72, 28, 17, 13), (28, 92, 28, 17, 12), (26, 108, 28, 19.5, 12), (25, 119, 28, 15, 9), (24, 125, 28, 7, 7)], UN, .3, (1, .05, 0))
for s in (1, -1): tube([(25, 116, 28+17*s, 6.5), (16, 101, 28+21*s, 6), (4, 97, 28+19*s, 5.2), (-10, 105, 28+13*s, 4.3)], UN, .3); tube([(-9, 104.5, 28+13*s, 4), (-15, 109, 28+12*s, 4), (-19, 112, 28+11*s, 2.8)], "#ece6da", .3)
sw = frame((-.8, .6, 0)); t = np.linspace(0, pi2, 50); tube([LOC(sw, A(-21, 110, 28), (17*np.cos(k), 17*np.sin(k), 0))+(1.3,) for k in t], "#17120f", 2., tuple(sw[2]+A(0, .01, .02))); tube([(-21, 110, 28, 1.6), (-50, 88, 28, 1.8)], "#17120f", 2.)
fr, o = face((14, 136, 32), (-.90, -.02, .42), 1.02)
for s in (-1, 1): ball(LOC(fr, o, (s*3.1, 1.3, 7.6)), (3.3, 2.7, 1.7), "#050608", .6, fr)
tube([LOC(fr, o, (-1, 1.6, 9.4))+(.5,), LOC(fr, o, (1, 1.6, 9.4))+(.5,)], "#0a0b0e", 2.)
def jaw(t): s = np.sin(t); up_ = clip(s, 0, 1)**2; return np.cos(t)*(12.2-1.6*up_), 1+s*np.where(s > 0, 14.5, 15.5), 3+up_*14+clip(-s, 0, 1)**2*7   # agiz kenari
def shark(u, v):
    t = v*pi2; a, b, f = jaw(t); k = clip(u, 0, 1); g = 1+.38*np.sin(np.minimum(k*1.25, 1)*np.pi/2)-1.32*clip((k-.45)/.55, 0, 1)**2.2; sn = clip(np.sin(t), 0, 1)**2
    f = f*(1-k)**1.4-24*k+4*np.sin(k*np.pi)*1; b = b*g+sn*2.5*np.sin(k*np.pi)-3*k; return o+(a*g)[..., None]*fr[0]+b[..., None]*fr[1]+f[..., None]*fr[2]
def sharkc(u, v, P, n):
    q = P-o; a, b, f = q@fr[0], q@fr[1], q@fr[2]; w = clip((b+4-.25*f)/5+.5+.5*(noise(P, .12)-.5), 0, 1)[..., None]; k = rgb("#e6e6e0")*(1-w)+rgb("#6d8596")*w; k = k*(.9+.2*noise(P, .4))[..., None]
    for g in (-8, -11.5, -15): k[(np.abs(f-g+.1*b) < .6) & (np.abs(b+1) < 9)] = rgb("#2c3740")
    return k
surf(shark, sharkc, .9, lambda u, v: o-fr[2]*(8*u)[..., None]+0*shark(u, v))
t = np.linspace(0, pi2, 90); J = np.stack(jaw(t), -1); tube([LOC(fr, o, (a*.97, b*.97, f))+(1.5,) for a, b, f in J], "#a2343a", 1., tuple(fr[2]+A(.01, .02, 0)))
for i in range(30):   # disler ice bakar
    k = (i+.5)*pi2/30; a, b, f = [float(q) for q in jaw(np.array(k))]; L_ = 1-(.40 if i % 2 else .33); tube([LOC(fr, o, (a, b, f+.8))+(1.7,), LOC(fr, o, (a*(L_+1)/2, b*(L_+1)/2, f+1.4))+(1.05,), LOC(fr, o, (a*L_, b*L_, f+1.))+(.15,)], "#fbf8ec", 1.2)
for s in (-1, 1): ball(LOC(fr, o, (s*12.8, 13.5, 1.5)), (1.6, 2.2, 2.2), "#08090b", 3., fr)

# ---- yolcu: islak gece elbisesi ----
GW = "#8fa9cc"; pf = (-.62, 0, .78)
def gown(u, v, P, n): return rgb(GW)*(.93+.14*noise(P*A(1, .25, 1), .25))[..., None]
fold = lambda m, h: (lambda u, v: h*np.sin(v*pi2*m+2*np.sin(u*5))*clip(u*2, .25, 1)+h*.6*np.sin(v*pi2*(m*.6//1+2)+u*4))
PF = frame(pf); ph = tuple(PF[0])
tube([(120, 74, 8, 15, 18), (110, 80, 14, 14, 19), (88, 84, 26, 11, 17), (74, 82, 34, 9.5, 16)], gown, 1.1, (0, 1, .02), 1., fold(7, .035))
tube([(76, 82, 33, 9, 15), (68, 76, 37, 9, 17), (67, 64, 39, 8, 20), (67, 53, 42, 11, 25)], gown, 1.1, (-.6, .05, .8), 1., fold(9, .07))
def torso(u, v, P, n):
    q = P-A(120, 122, 9); side = np.abs(q@PF[0]); fr_ = q@PF[2]; lim = 114.5+.16*side+np.where(fr_ < 0, -6, 0); strap = (np.abs(side-7.6) < 1.0) & (P[..., 1] < 127); return np.where(((P[..., 1] < lim) | strap)[..., None], gown(u, v, P, n), rgb(SK))
tube([(122, 74, 7, 15, 12), (121, 88, 8, 10.5, 8.6), (119.5, 100, 9, 13, 10), (119, 110, 9.5, 14.5, 11), (120, 119, 9, 15.5, 8.4), (120.5, 124, 9, 11, 6.2), (120, 129, 9.2, 4.8, 4.8), (119, 135, 9.6, 4.4, 4.6)], torso, .9, tuple(-PF[2]), 1.)
R_ = lambda s, y, f: LOC(PF, A(120, 0, 9), (s, y, f))
tube([R_(14, 119.5, 0)+(4.6,), R_(19, 110, 1)+(4.1,), R_(21, 97, 5)+(3.5,), R_(15, 91, 14)+(3.1,), R_(6, 90, 21)+(2.4,)], SK, .8); tube([R_(6, 90, 21)+(2.5,), R_(2, 89.8, 24)+(3.,), R_(-3, 89, 27)+(1.6,)], SK, .8, (0, 1, 0), .6)
tube([R_(-14, 119.5, 0)+(4.6,), R_(-20, 111, 2)+(4.1,), R_(-23, 99, 6)+(3.5,), R_(-27, 91, 17)+(3.,), R_(-29, 89, 27)+(2.3,)], SK, .8)
tube([R_(-29, 89, 27)+(2.4,), R_(-29, 88, 31)+(2.9,), R_(-28, 85, 36)+(1.4,)], SK, .8, (0, 1, 0), .6)
fr2, o2 = face((116.5, 141.5, 12), (-.66, -.08, .75), 1.06)
HR = lambda u, v, P, n: c.ramp(noise(P*A(1, .3, 1), .7), [(.2, "#7a5420"), (.5, "#b98d40"), (.8, "#e2c077")])
ball(LOC(fr2, o2, (0, 3.0, -3.2)), (10.2, 12., 10.4), lambda a, b, f, P: HR(0, 0, P, 0)*.75, .6, fr2)
for i in range(120):
    s = 1 if i % 2 else -1; a0 = rng.uniform(1.05, 2.9); L_ = rng.uniform(13, 25); w = rng.uniform(-1.6, 1.6, 4); R0 = 10.4; ca, sa = np.sin(a0)*s, np.cos(a0); fwd = 8.2*sa-2
    q = [(s*1., 14.8, 1.5*sa), (ca*6.6, 13.4+w[0]*.4, fwd*.7), (ca*R0+w[0]*.5, 5+w[1], fwd), (ca*(R0+.6)+w[1]*.7, -3, fwd*.95-1), (ca*(R0-.2)+w[2], -L_*.5-3, fwd*.8-1.5), (ca*(R0+.5)+w[3]*1.6, -L_*.75-3, fwd*.8-1)]
    if sa > .5: q = [(x*1.05, y, f-.8) for x, y, f in q]
    tube([LOC(fr2, o2, p)+(r,) for p, r in zip(q, (.8, 1.1, 1.15, 1.05, .8, .25))], HR, .9)

# ---- salyangozlar ----
def snail(p, d, n=(0, 1, 0), k=1.):
    p, n = A(*p), unit(A(*n)); d = A(*d); d = unit(d-n*(d@n)); l = np.cross(n, d); q = lambda a, b, s=0: tuple(p+(d*a+n*b+l*s)*k)
    tube([q(-6, .4)+(.5*k,), q(-2, 1.0)+(1.7*k,), q(3, 1.1)+(1.6*k,), q(6, 2.2)+(1.3*k,), q(7, 3.2)+(1.1*k,)], "#c9a878", 1.2, tuple(n), .7)
    for s in (-1, 1): tube([q(7, 3.4, .5*s)+(.4*k,), q(8.6, 6.2, 1.3*s)+(.45*k,)], "#b89468", .6)
    t = np.linspace(0, 1, 60)
    if True:
        a = -t*pi2*2.4+.5; r = 4.2*np.exp(-t*1.75); w = 2.9*np.exp(-t*1.5); C = [q(-.6+r_*np.cos(x)*.75, 5.3+r_*np.sin(x)*.75, 1.9*e) for r_, x, e in zip(r, a, t)]
        tube([u_+(w_*k,) for u_, w_ in zip(C, w)], lambda u, v, P, n: c.ramp(clip(.5+.35*np.sin(v*pi2*2)+.3*(noise(P, .5)-.5)-.35*np.sin(u*60)*.3, 0, 1), [(0, "#5f3316"), (.5, "#a96a30"), (1, "#edd09a")]), 1.3, tuple(l), .95)
snail(R_(10.5, 122.4, 4), PF[0]*.9+PF[1]*.2, (.1, 1, .3), 1.35); snail((84, 95, 34), (1, .1, .4), (-.1, 1, .35), 1.35)
snail((64, 72, 50.5), (.2, 1, 0), (-.5, .1, .8), 1.35); snail((20, 38, 76), (-1, 0, .1), k=1.5)

# ---- marul ve hindiba ----
def salad(o, R, seed, tall=1., cols=("#4f8a2c", "#8fbf45", "#e2ecab")):
    r = np.random.default_rng(seed); o = A(*o); n = 17
    for i in range(n):
        q = i/(n-1); az_ = i*2.4+r.uniform(-.2, .2); open_ = .25+1.05*q; L_ = R*(.72+.42*q); wd = R*(.55+.25*q)/tall**.5; d = A(np.cos(az_), 0, np.sin(az_)); l = A(-np.sin(az_), 0, np.cos(az_)); ph_ = r.uniform(0, 6)
        def fn(u, v, d=d, l=l, open_=open_, L_=L_, wd=wd, ph_=ph_):
            s = 2*v-1; e = open_*(.55+.75*u); w = wd*np.sin(clip(u*.86+.10, 0, 1)*np.pi)**.6; x = L_*u*np.sin(e); y = L_*tall*u*np.cos(e)
            k = np.abs(s)**2*u; ru = R*.075*np.sin(s*13+ph_)*np.maximum(k, u**5)+R*.05*np.sin(u*17+ph_+s*4)*np.abs(s)
            return o+d*(x+ru-.35*w*s*s*np.cos(e)*0)[..., None]+A(0, 1, 0)*(y+ru*.8+.28*w*s*s)[..., None]+l*(w*s)[..., None]
        def col(u, v, P, nn, q=q): s = np.abs(2*v-1); a = clip(u*.95+.12*s+.25*(noise(P, .35)-.5)+.12*q-.1, 0, 1); k = c.ramp(a, [(.05, cols[2]), (.5, cols[1]), (.95, cols[0])]); m = np.exp(-(s/.07)**2)*(1-u*.6); m = m[..., None]; return k*(1-m)+rgb(cols[2])*m
        surf(fn, col, .8, None)
salad((104, 77, 48), 15, 1); salad((60, 51, 54), 12.5, 2); salad((92, 51, 55), 15, 3, 1.); salad((78, 51, 58), 10, 4, 1.7, ("#7da23c", "#cfd878", "#f6f3d2")); salad((137, 77, 34), 17, 5, 1.5, ("#5d8f2e", "#b5cd5c", "#f0f0c4")); salad((134, 77, -22), 17, 6, 1.2)

# ---- sarmasik ----
LV = []
def strand(on, pts, n, size=8.5, spread=5.):
    q = curve(pts, False, 20); t = np.sort(rng.random(n)); s = np.linspace(0, 1, len(q)); a, b = np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1]); P = on(a, b); e = .4; P1, P2 = on(a+e, b), on(a, b+e*.004)
    N = unit(np.cross(P1-P, P2-P)); C0_ = A(0, 70, 0); N = N*np.where((N*(P-A(0, 90, 0)*1-A(1, 0, 0)*P[:, :1])).sum(-1, keepdims=True) < 0, -1, 1)
    vv = on(np.interp(np.linspace(0, 1, 40), s, q[:, 0]), np.interp(np.linspace(0, 1, 40), s, q[:, 1])); vn = on(np.interp(np.linspace(0, 1, 40), s, q[:, 0]), np.interp(np.linspace(0, 1, 40), s, q[:, 1]))
    tube([tuple(p+A(0, .8, .6))+(.55,) for p in vv[::3]], "#5a4326", .2)
    P = P+rng.normal(0, spread, P.shape)*(1-np.abs(N)*.95)+N*rng.uniform(1, 4, (n, 1))
    for p, m in zip(P, N): LV.append((p, m, rng.uniform(.7, 1.25)*size))
def leaves(L):
    m = 46; u, v = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, m*2), indexing="ij"); t = v*pi2; r = u*(.66+.34*np.cos(5*t))*(.80+.20*np.cos(t))*1.0
    x, y = r*np.cos(t)+.15, r*np.sin(t); z = -.25*(x*x+y*y)+.10*np.abs(y); vein = np.minimum.reduce([np.abs(np.sin(t-a))+(np.cos(t-a) < 0)*9 for a in np.arange(5)*pi2/5])*r < .035
    for p, n, s in L:
        n = unit(n+rng.normal(0, .33, 3)); d = A(rng.normal(0, .8), -1.1, rng.normal(0, .8)+.5); d = unit(d-n*(d@n)); l = np.cross(n, d); h = s*.62
        P = p+h*(d*x[..., None]+l*y[..., None]+n*z[..., None]); N = unit(np.cross(np.gradient(P, axis=0)+1e-9, np.gradient(P, axis=1))); N = N*np.where((N*n).sum(-1, keepdims=True) < 0, -1, 1); N[0] = n
        k = rgb("#37662e")*(1-(q := rng.random())*.75)+rgb("#7da544")*q*.75; col = np.where(vein[..., None], k*.55+rgb("#c9d69a")*.45, k*(.85+.3*u[..., None])); splat(P, N, col, .7, 6)
C_ = lambda x, v: cab(np.asarray(x, float), np.asarray(v, float)); B_ = lambda x, v: hood(np.asarray(x, float), np.asarray(v, float))
strand(C_, [(-50, .40), (-10, .37), (30, .41), (70, .37), (120, .42)], 150); strand(C_, [(-54, .50), (0, .47), (60, .5), (120, .46)], 90); strand(C_, [(-52, .6), (20, .58), (110, .6)], 40)
strand(C_, [(-50, .40), (-49, .30), (-50, .20), (-49, .08)], 48, 7.5, 2.8); strand(C_, [(30, .40), (33, .30), (32, .2), (34, .07)], 46, 7.5, 2.4); strand(C_, [(118, .42), (121, .36), (119, .28)], 14, 7, 2); 
strand(C_, [(-52, .12), (-20, .10), (10, .13), (31, .09)], 48, 7.5, 3.5)
strand(B_, [(-58, .42), (-85, .40), (-110, .52), (-140, .45)], 95, 8, 5); strand(B_, [(-62, .28), (-80, .22), (-100, .26), (-118, .15)], 48, 8, 4)
Ff = lambda x, z: st(x, 79+4*np.sqrt(np.maximum(1-((np.asarray(z)*100-60)/26)**2, 0))-((np.asarray(x)+132)/38)**2*13, np.asarray(z)*100)
strand(Ff, [(-100, .46), (-118, .62), (-136, .72), (-150, .62)], 40, 8, 4)
leaves(LV)

# ==== ZEMIN VE DUVAR ====
sx, sy = np.meshgrid(np.arange(W), np.arange(H)); D = -back+right*((sx-W/2)/F)[..., None]+up*((H/2-sy)/F)[..., None]
obj = (ZB < 1e8).reshape(H, W); ZW = -175.; tg = np.where(D[..., 1] < -1e-3, -EYE[1]/np.minimum(D[..., 1], -1e-3), 1e9); tw = (ZW-EYE[2])/D[..., 2]; isg = tg < tw; G = EYE+D*np.minimum(tg, tw)[..., None]
PX = np.where(obj[..., None], PB.reshape(H, W, 3), G); NR = unit(np.where(obj[..., None], NB.reshape(H, W, 3), np.where(isg[..., None], A(0, 1, 0), A(0, 0, 1))))
VW = unit(EYE-PX); NR = np.where((NR*VW).sum(-1, keepdims=True) < 0, -NR, NR)
gx, gz, gy = G[..., 0], G[..., 2], G[..., 1]; nz = noise(G, .05); nf = noise(G, .45)
row = np.floor(gz/34); sx_ = (gx+17*(row % 2)*1.3) % 48; jo = np.minimum(np.minimum(sx_, 48-sx_), np.minimum(gz % 34, 34-gz % 34)); tone = np.sin(np.floor((gx+22*(row % 2))/48)*12.9+row*78.2)*.5
gcol = rgb("#8b8478")*(.86+.10*tone+.30*(nz-.5)+.34*(nf-.5))[..., None]*(1-.55*np.exp(-(jo/1.1)**2))[..., None]
r2 = np.floor(gy/38); s2 = (gx+44*(r2 % 2)) % 88; j2 = np.minimum(np.minimum(s2, 88-s2), np.minimum(gy % 38, 38-gy % 38)); t2 = np.sin(np.floor((gx+44*(r2 % 2))/88)*7.7+r2*31.7)*.5
wcol = rgb("#a39a88")*(.88+.08*t2+.30*(nz-.5)+.26*(nf-.5))[..., None]*(1-.42*np.exp(-(j2/1.2)**2))[..., None]
GC = np.where(isg[..., None], gcol, wcol); pud = clip((1-np.hypot((gx-62)/98, (gz-104)/44)+.9*(noise(G, .022)-.5))*7, 0, 1)*isg*~obj

# ==== GOLGELER ====
CL = np.concatenate(CLOUD); CL = CL[rng.permutation(len(CL))[:900000]]; C0 = A(0, 80, 0); print("nokta", len(CL))
sP, sN = PX[::2, ::2], NR[::2, ::2]
def shade(l, res, bias, cl):
    l = unit(l); a = unit(np.cross(l, A(.13, 0, 1))); b = np.cross(l, a); sc = res/520; q = cl-C0
    i = clip(((q@a)*sc+res/2).astype(int), 0, res-1); j = clip(((q@b)*sc+res/2).astype(int), 0, res-1); m = np.full(res*res, -1e9); np.maximum.at(m, j*res+i, q@l); m = m.reshape(res, res)
    q = sP+sN*bias-C0; u, v = ((q@a)*sc+res/2).astype(int), ((q@b)*sc+res/2).astype(int); k = (u > 1) & (u < res-2) & (v > 1) & (v < res-2); s = np.ones(u.shape); s[k] = m[v[k], u[k]] < (q@l)[k]+bias; return s
LK = unit(A(-.50, .95, .72)); e1 = unit(np.cross(LK, A(0, 1, 0))); e2 = np.cross(LK, e1); key = np.zeros(sP.shape[:2])
for i in range(20): r, t = .10*np.sqrt((i+.5)/20), i*2.39996; key += shade(LK+e1*r*np.cos(t)+e2*r*np.sin(t), 400, 1.8, CL)/20
amb = 0*key
for i in range(44):
    y = 1-(i+.5)/44*.97; t = i*2.39996; l = A(np.sqrt(1-y*y)*np.cos(t), y, np.sqrt(1-y*y)*np.sin(t)); amb += clip(sN@l, 0, 1)*shade(l, 200, 3., CL[:350000])*2/44
def lamp(o, bias=2.5, R=300):   # kabin lambasi: kuresel golge haritasi
    q = CL-o; d = np.linalg.norm(q, axis=1); m = np.full((R, 2*R), 1e9); i = clip((np.arccos(clip(q[:, 1]/d, -1, 1))/np.pi*R).astype(int), 0, R-1); j = ((np.arctan2(q[:, 2], q[:, 0])/pi2+.5)*2*R).astype(int) % (2*R)
    np.minimum.at(m.ravel(), i*2*R+j, d); m = minimum_filter(m, 3, mode="wrap"); q = sP+sN*1.5-o; d = np.linalg.norm(q, axis=-1); i = clip((np.arccos(clip(q[..., 1]/d, -1, 1))/np.pi*R).astype(int), 0, R-1); j = ((np.arctan2(q[..., 2], q[..., 0])/pi2+.5)*2*R).astype(int) % (2*R)
    return (m[i, j] > d-bias)*clip(-(sN*q).sum(-1)/d, 0, 1)/(1+(d/85)**2)
lam = 0*key
for o_ in (A(-14, 163, 14), A(-30, 154, 46), A(-36, 150, 40)): lam += lamp(o_)*.52
for o_ in (A(62, 164, 30), A(68, 165, 22), A(74, 163, 38), A(80, 165, 12)): lam += lamp(o_)*.37
k = (50-sP[..., 1])/(164-sP[..., 1]+1e-6); xq, zq = sP[..., 0]+(64-sP[..., 0])*k, sP[..., 2]+(26-sP[..., 2])*k; lam[(sP[..., 1] < 32) & (np.abs(zq) < 63) & (xq > -60) & (xq < 160)] = 0   # taban isigi keser
big = lambda m: gaussian_filter(m, .8).repeat(2, 0).repeat(2, 1)
key, amb, lam = big(key), big(amb), big(lam)
# ==== ISIK ====
nv = clip((NR*VW).sum(-1), 0, 1); ndl = clip(NR@LK, 0, 1); nh = clip((NR*unit(VW+LK)).sum(-1), 0, 1); base = np.where(obj[..., None], CB.reshape(H, W, 3), GC)**2.; gl = np.where(obj, GB.reshape(H, W), 0)
base = base*(1-.55*pud[..., None]); bgd = (~obj)*1.
fall = 1-.62*bgd*clip(np.hypot((c.X-120)/190, (c.Y-120)/120)-.25, 0, 1)
inside = clip(lam*2.2, 0, 1)
E = (ndl*key*.72*fall)[..., None]*A(.86, .96, 1.18)+(amb*.32*fall)[..., None]*A(.72, .92, 1.32)+(lam*1.45)[..., None]*A(1.22, 1., .70)+.012
RF = 2*nv[..., None]*NR-VW; fr_ = .05+.75*(1-nv)**5
bx = lambda d, w, s=22: 1/(1+np.exp(-clip((RF@unit(d)-w)*s, -50, 50)))
env = (.02+.34*clip(RF[..., 1]*1.05-.02, 0, 1)**1.5)[..., None]*A(.72, .92, 1.3)+(8.*bx(LK, .94))[..., None]*A(.92, 1., 1.12)+(1.5*bx(A(-.95, .25, .35), .86, 14)+bx(A(.6, .0, .8), .80, 14)*(.10+.75*np.exp(-(((PX[..., 0]-.55*(PX[..., 1]-80)+52) % 84-30)/8)**2)))[..., None]*A(.9, .97, 1.1)
occ = clip(amb*1.6+.10, 0, 1); warm = clip(lam, 0, 1)
spec = np.where((gl >= 1)[..., None], env*(fr_*np.where(gl >= 3, 7., 1.9)*occ)[..., None], (nh**40*.35*key*gl)[..., None]*A(.9, 1, 1.1)+env*(fr_*.3*occ*gl)[..., None])
hl = unit(VW+unit(A(66, 165, 26)-PX)); spec = spec+((clip((NR*hl).sum(-1), 0, 1)**45)*warm*clip(gl, 0, 1.5)*1.3)[..., None]*A(1.15, 1, .8)
Y = base*E+spec
# su birikintisi: ekran uzerinde yansima izi surulur
yy, xx = np.nonzero(pud > .02); O = PX[yy, xx]; rip = np.stack([noise(O*A(1, 1, 3), .10)-.5, 0*O[:, 0]+1, noise(O*A(1, 1, 3)+50, .10)-.5], -1)*A(.05, 1, .05); rip = unit(rip); V_ = -VW[yy, xx]; Rr = V_-2*(V_*rip).sum(-1, keepdims=True)*rip
RC = np.tile(A(.012, .02, .035), (len(O), 1)); done = np.zeros(len(O), bool); ZG = ZB.reshape(H, W)
for s in np.linspace(3, 260, 130):
    x, y, d = proj(O+Rr*s); xi, yi = np.round(x).astype(int), np.round(y).astype(int); k = ~done & (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H); q = np.nonzero(k)[0]; g = d[q]-ZG[yi[q], xi[q]]; h = q[(g > 0) & (g < 22)]; RC[h] = Y[yi[h], xi[h]]; done[h] = True
ff = (.10+.9*(1-nv[yy, xx])**3)*pud[yy, xx]; Y[yy, xx] = Y[yy, xx]*(1-ff[:, None])+np.minimum(RC, 1.2)*ff[:, None]*1.5
lit = np.sqrt(clip(Y, 0, 4)); lit = np.where(lit > .72, .72+.28*np.tanh((lit-.72)/.42), lit)
c.px = clip(lit, 0, 1)

# ==== KABININ ICINDEKI YAGMUR ====
def drops(P0, P1, w, soft=.2):
    m = np.zeros(W*H); n = 40; t = np.linspace(0, 1, n)[:, None, None]; P = P0+(P1-P0)*t; x, y, d = proj(P); al = np.broadcast_to(np.sin(np.linspace(.25, np.pi*.9, n))[:, None], d.shape)
    for dx in np.arange(w)-w//2:
        xi, yi = np.round(x+dx).astype(int), np.round(y).astype(int); k = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H); q = (yi*W+xi)[k]; v = d[k] < ZB[q]-.5; np.maximum.at(m, q[v], al[k][v])
    return gaussian_filter(m.reshape(H, W), (.6, .35))
r = np.random.default_rng(8); n = 620; P0 = np.stack([r.uniform(-50, 140, n), r.uniform(58, 168, n), r.uniform(-58, 60, n)], -1); L_ = r.uniform(7, 16, n)
for h_, R2 in ((o, 46), (o2, 44)):   # yuzlerin onu acik kalsin
    a_, b_ = proj(P0-A(0, 6, 0)), proj(h_); k = (np.hypot(a_[0]-b_[0], a_[1]-b_[1]) > R2) | (r.random(len(P0)) < .12); P0, L_ = P0[k], L_[k]
c.fill(clip(drops(P0, P0+np.stack([.05*L_, -L_, 0*L_], -1), 3)*1.1, 0, 1), "#e4f1fb", .62)
# sicrayan damlalar
hits = []
for y0, x0, x1, z0, z1, k in ((52, 42, 112, 20, 64, 60), (99, 80, 112, 14, 40, 16), (127, 112, 128, -4, 24, 14), (118, 14, 34, 12, 46, 18), (36, 40, 74, 64, 84, 26)):
    q = np.stack([r.uniform(x0, x1, k), np.full(k, y0*1.), r.uniform(z0, z1, k)], -1); v = np.stack([r.uniform(-4, 4, k), r.uniform(2, 6, k), r.uniform(-2, 4, k)], -1); hits.append((q, q+v))
c.fill(drops(np.concatenate([a for a, _ in hits]), np.concatenate([b for _, b in hits]), 2), "#f2f8ff", .7)
# esikten ve basamaktan akan su
n = 34; x = r.uniform(42, 110, n); q0 = np.stack([x, np.full(n, 50.), np.full(n, 68.6)], -1); c.fill(drops(q0, q0-np.stack([0*x, r.uniform(8, 14, n), 0*x-1.5], -1), 4), "#d5e6f2", .55)
n = 46; x = r.uniform(12, 74, n); q0 = np.stack([x, r.uniform(20, 34, n), np.full(n, 87.)], -1); c.fill(drops(q0, q0-np.stack([0*x, r.uniform(7, 18, n), 0*x], -1), 3), "#d5e6f2", .6)
def rings(d):
    for i in range(17):
        x, y, _ = proj(A(r.uniform(5, 110), 0, r.uniform(88, 122))); a = r.uniform(5, 15); d.ellipse([x-a, y-a*.24, x+a, y+a*.24], outline=255, width=2)
c.fill(c.blur(c._draw(rings), .12)*pud, "#cfe0ee", .5)
c.save("rainytaxi", dither=.010)
