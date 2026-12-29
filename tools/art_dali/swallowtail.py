"""The Swallow's Tail (1983) uzerine: Thom'un kirlangic kuyrugu, S egrisi ve viyolonsel parcalari, asili soluk bir bezin ustunde."""
import numpy as np
from scipy.ndimage import map_coordinates, zoom, gaussian_filter
from scipy.spatial import cKDTree
from kit import Canvas, SS, curve
c = Canvas(288, 226, seed=5); L = np.array([-.66, -.52, .54]); L /= np.linalg.norm(L)

# ---- arka duvar: los, mavi gri ----
v = c.noise(26, 34)*.35+.5-.32*(c.X/288-.3)-.25*(c.Y/226-.4)
c.fill(np.ones_like(c.X), c.ramp(v, [(0, "#1b222c"), (.35, "#33404c"), (.65, "#56656d"), (1, "#8b9896")]))

# ---- bez: katlar egri boyunca sirtlar; yukseklik alani 2 piksel/birim ----
gy, gx = np.mgrid[0:c.h*2, 0:c.w*2]/2.
G = np.stack([gx.ravel(), gy.ravel()], -1); hgt = np.zeros_like(gx)
def fold(pts, amp, skew=.0, rise=.10):
    """pts: (x, y, genislik); amp egri boyunca uclara dogru soner, bir yani daha dik."""
    global hgt
    p = curve(pts, False, 40); t = np.linspace(0, 1, len(p)); d, i = cKDTree(p[:, :2]).query(G)
    tg = np.gradient(p[:, :2], axis=0); sg = np.sign((G[:, 0]-p[i, 0])*tg[i, 1]-(G[:, 1]-p[i, 1])*tg[i, 0])
    w = p[i, 2]*(1+skew*sg); a = np.clip(t/rise, 0, 1)*np.clip((1-t)/.35, 0, 1); a = a*a*(3-2*a)
    e = np.exp(-np.abs(d/w)**1.7); hgt += (amp*a[i]*p[i, 2]*e).reshape(gx.shape)
# sol ust koseden yelpaze
fold([(4, 2, 4), (26, 40, 6), (38, 96, 9), (42, 158, 12), (40, 236, 15)], .62, .35)
fold([(4, 0, 4), (44, 30, 6), (72, 76, 9), (88, 130, 13), (96, 190, 17)], .42, -.3)
fold([(8, -3, 4), (62, 18, 6), (112, 44, 9), (156, 62, 13), (196, 66, 15)], .50, .35)
fold([(2, 8, 3), (12, 60, 5), (16, 120, 7), (14, 178, 8), (18, 236, 9)], .55, -.3)
# sag ust koseden gelenler
fold([(292, 0, 4), (262, 22, 6), (222, 40, 9), (176, 48, 12), (128, 42, 14)], .46, -.3)
fold([(294, 2, 4), (270, 46, 7), (250, 92, 10), (236, 150, 13), (232, 230, 16)], .46, .35)
fold([(294, 4, 4), (282, 60, 6), (274, 120, 9), (270, 176, 11), (272, 236, 13)], .62, -.3)
# ortada sarkan genis kavisler
fold([(48, 66, 8), (100, 104, 13), (158, 116, 16), (214, 98, 13), (256, 58, 8)], .34, .3)
fold([(60, 128, 9), (112, 164, 15), (166, 170, 17), (222, 146, 12), (250, 116, 8)], .30, .3)
# alt etege inen
for x, y0, dx, w, a in ((58, 128, -8, 8, .46), (112, 150, 9, 12, .40), (150, 134, -4, 8, .44), (190, 150, 7, 13, .42)): fold([(x, y0, w*.6), (x+dx*.3, y0+32, w*.9), (x+dx, 240, w*1.25)], a, .25, .6)
hgt = hgt+(gaussian_filter(c.rng.random(gx.shape), 13)-.5)*22
Z = zoom(hgt, SS/2, order=1); Z = gaussian_filter(Z, SS*.8)

# bezin kenari: sola ve alta acik, uste ve saga tasar
hem = [(306, 200), (290, 203), (277, 207), (262, 200), (246, 203), (231, 209), (215, 207), (200, 211), (182, 205), (164, 207), (149, 212), (132, 208), (116, 213), (98, 206), (72, 209), (53, 214), (38, 209), (27, 214)]
left = [(17, 211), (20, 184), (15, 150), (18, 112), (13, 74), (13, 38), (5, 8), (-8, -12)]
sheet = c.poly(list(curve(hem, False, 12))+list(curve(left, False, 12))+[(306, -12)])
c.mul(c.blur(c.shift(sheet, 7, 9), 5)*.9, .22); c.mul(c.blur(c.shift(sheet, 2, 3), 1.2)*.7, .4)
CLOTH = [(0, "#4b5a69"), (.22, "#77899a"), (.42, "#a5b4bd"), (.6, "#ccd4d3"), (.78, "#e9e8dd"), (1, "#fffdf2")]
s = c.light(Z, L); occ = gaussian_filter(Z, 9*SS)-Z   # cukurlar kararir
lum = np.clip((s-.54)*1.35+.62-np.clip(occ, -2, 5)*.035-(c.X/288-.4)*.10, 0, 1)
cloth = c.ramp(lum, CLOTH)*(1+(c.noise(.35, .35)-.5)*.03)[..., None]

# ---- boya: egriler matematikten gelir, firca dogrultuya gore kalinlasir ----
Ys, Xs = np.mgrid[0:c.H, 0:c.W].astype(float); zy, zx = np.gradient(Z, 1/SS)
def bend(m): return map_coordinates(m, [Ys+zy*3.4*SS, Xs+zx*3.4*SS], order=1, mode="nearest")   # cizgi katla birlikte kirilir
def pen(p, thin, fat, nib=35, taper=.12, tail=.12, lo=.25, f=1.):
    d = np.gradient(p, axis=0); a = np.arctan2(d[:, 1], d[:, 0])-np.radians(nib); l = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; t = l/l[-1]
    w = (thin+(fat-thin)*np.abs(np.sin(a))**1.4)*np.clip(np.minimum(lo+t/taper, lo+(1-t)/tail), 0, 1)*f
    k = np.linspace(0, l[-1], int(l[-1]*2)); q = np.stack([np.interp(k, l, z) for z in (p[:, 0], p[:, 1], gaussian_filter(w, 3))], -1)
    return c.stroke(q, smooth=False)
def ink(m, col, alpha=.95, dry=.10):
    m = bend(m)*sheet; g = 1-dry*np.clip((c.noise(.5, .5)-.62)*5, 0, 1); f = c.ramp(np.clip(lum*1.05, 0, 1), col)
    c.fill(m*g, f, alpha)
def place(u, v, cx, cy, k, deg):
    a = np.radians(deg); return np.stack([cx+k*(u*np.cos(a)-v*np.sin(a)), cy+k*(u*np.sin(a)+v*np.cos(a))], -1)
c.fill(sheet, cloth)
BLACK = [(0, "#07090d"), (.5, "#14171d"), (.85, "#2a2e35"), (1, "#4a4e54")]; RED = [(0, "#74201c"), (.5, "#a02c24"), (1, "#cf4f3a")]

# kirlangic kuyrugu: x^5+a x^3+b x^2+c x ailesinin a=-1 kesiti; b=-(10x^3+3ax), c=15x^4+3ax^2
A = -1.; x = np.linspace(-.64, .64, 500); st = lambda x: (-(10*x**3+3*A*x), 15*x**4+3*A*x*x)
CX, CY, K, DEG = 64, 52, 55, -36
P = lambda b, w: place(np.asarray(b), np.asarray(w)*1.72, CX, CY, K, DEG)
xx = np.sqrt(.3); inner = np.linspace(-xx, xx, 300); tri = c.poly(P(*st(inner)))
c.fill(bend(tri)*sheet, cloth*np.array([.66, .70, .76]), .75)
t = np.linspace(-1.12, 1.12, 400); S = place(t**3*1.0-.72*t, -t, 158, 108, 82, 14)
ax = P(np.zeros(900), np.linspace(-.42, 1.78, 900)); dd, ii = cKDTree(S).query(ax); n = int(dd.argmin()); d0 = ax[1]-ax[0]; d0 /= np.hypot(*d0); e0 = np.array([-d0[1], d0[0]]); q0 = ax[n]
ax1 = [ax[0], q0-d0*6, q0-d0*3+e0*3.4, q0+d0*1-e0*3.4, q0+d0*5+e0*2, q0+d0*8, ax[-1]]   # eksen S egrisine degdigi yerde kirilir
ink(c.stroke([tuple(q)+(1.0,) for q in ax1], smooth=False), BLACK, .85)
ink(pen(P(*st(x)), 2.0, 5.0, 60, .12, .12, f=.32+.68*np.clip(abs(abs(x)-np.sqrt(.1))/.13, 0, 1)), BLACK)
# S egrisi: kuspun kesiti, a=-(4x^3+2bx)
ink(pen(S, 1.3, 7.6, 0, .3, .3), BLACK)
# viyolonsel: sol yan tam, sag yan ince; sap ve tel yok, tabloda yalniz parcalar var
def cel(p, closed=False): q = curve(p, closed, 26); return place(q[:, 0], q[:, 1], 237, 116, 1.12, 9)
LEFT = [[(-4, -52), (-16, -53), (-26, -44), (-28, -31), (-24, -21), (-28, -17)], [(-28, -17), (-19, -12), (-15, -1), (-19, 9), (-31, 14)], [(-31, 14), (-28, 18), (-36, 28), (-39, 42), (-32, 57), (-16, 64), (0, 65)]]
wash = c.poly(np.vstack([cel(p) for p in LEFT]+[cel([(0, 65), (2, 30), (-3, 0), (1, -30), (-4, -52)])]))
c.fill(bend(wash)*sheet, cloth*np.array([.84, .71, .61]), .75)
for p, f in zip(LEFT, (4.2, 3.6, 5)): ink(pen(cel(p), 1.2, f, 60, .12, .12, .4), RED)
for p, f in zip((LEFT[0], LEFT[1], LEFT[2][:-1]), (3, 2.6, 3.4)): ink(pen(cel([(-a, b) for a, b in p]), .9, f, 120, .12, .12, .4), RED)
# f delikleri: integral isareti
for sx in (-1, 1):
    F = cel([(sx*(17+x), y+4) for x, y in ((-10.5, -14), (-9, -18.5), (-5.6, -19), (-3.4, -13), (-1.5, 0), (.6, 13), (3, 19), (6.4, 18.4), (7.6, 14))]); ink(pen(F, 1.1, 4.2, 0, .3, .3), BLACK)
c.fill(c.stroke([tuple(q)+(.7,) for q in curve(hem, False, 12)], smooth=False)*c.shift(sheet, 0, -1), "#f6f3e6", .5)
c.save("swallowtail", colors=88, dither=.009)
