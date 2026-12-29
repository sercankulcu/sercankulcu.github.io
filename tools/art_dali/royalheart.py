"""The Royal Heart (1953, mucevher) uzerine: taclandirilmis altin kalp, acikliginda yakut kapli atan yurek; kadife uzerinde egik duruyor."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter
from kit import Canvas, SS, curve, rgb
c = Canvas(204, 288, seed=17); rng = np.random.default_rng(3); L = np.array([-.5, -.62, .60]); L /= np.linalg.norm(L)
A = np.radians(9); T = lambda p: [(102+(x*np.cos(A)-y*np.sin(A))*.98, 168+x*np.sin(A)+y*np.cos(A))+tuple(w) for x, y, *w in p]
sm = lambda a, b, t: (lambda q: q*q*(3-2*q))(np.clip((t-a)/(b-a), 0, 1))

# ---- lacivert kadife: yumusak dalga ----
z = c.noise(26, 60)*46+c.noise(9, 34)*8; v = np.clip(c.light(z, (-.6, -.6, .5))*.9-.18, 0, 1)
c.fill(np.ones_like(c.X), c.ramp(v, [(0, "#03060d"), (.45, "#0b1a30"), (.8, "#1d3b5c"), (1, "#47709a")])); c.px *= (.35+.75*np.exp(-((c.X-80)/120)**2-((c.Y-140)/150)**2))[..., None]

GOLD = [(0, "#1d0c03"), (.18, "#5b3208"), (.4, "#a86c18"), (.62, "#dda636"), (.8, "#f8d778"), (1, "#fffbe0")]
def metal(m, z, stops=GOLD, a=1.):
    """Altin: yuzeyin egimi iki isik kutusunu ve karanlik odayi yansitir."""
    gy, gx = np.gradient(z, 1/SS); n = np.stack([-gx, -gy, np.ones_like(z)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); r = 2*n[..., 2:3]*n-np.array([0, 0, 1.])
    e = .20+.20*np.clip(-r[..., 1]*.6+.4, 0, 1)+.52*sm(.62, .93, r@L)+.34*sm(.80, .95, r@np.array([.74, .05, .67]))+.14*np.clip(n@L, 0, 1)-.16*sm(.2, .8, r[..., 1]); c.fill(m, c.ramp(np.clip(e, 0, 1), stops), a)
def dome(m, r, k=1.):
    t = np.clip(distance_transform_edt(m > .5)/SS/r, 0, 1); return gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*r*k, SS*.5)

# ---- kalbin dis cizgisi: etli, bakisimsiz ----
HT = [(-3, -44), (-14, -56), (-31, -62), (-50, -58), (-64, -45), (-70, -26), (-68, -4), (-59, 19), (-45, 42), (-28, 63), (-10, 82), (3, 93), (14, 84), (31, 64), (47, 42), (60, 18), (67, -6), (67, -28), (59, -46), (45, -57), (28, -60), (12, -55)]
ho = T(HT); hm = c.poly(ho, True)
c.mul(c.blur(c.shift(hm, 9, 11), 6), .12); c.mul(c.blur(c.shift(hm, 3, 4), 2), .3)
OP = [(-4, -22), (-15, -33), (-30, -34), (-41, -23), (-42, -6), (-35, 13), (-22, 33), (-7, 51), (4, 58), (14, 47), (28, 28), (39, 8), (43, -11), (38, -28), (24, -35), (9, -31)]
om = c.poly(T(OP), True)
# kabuk: kenara kosut kalin kivrimlar, damar gibi kollar
zz = dome(hm, 24, .9); ri = np.zeros_like(c.X)
def ridge(p, h, w): return h*gaussian_filter(c.stroke(T(p)), w*SS*.33)
for p, h in (([(-58, -40, 3), (-60, -16, 6), (-52, 12, 6), (-36, 36, 5), (-16, 60, 4), (0, 78, 3)], 5), ([(-22, -54, 3), (-42, -46, 5), (-51, -30, 5), (-52, -8, 4), (-44, 14, 3)], 4), ([(56, -42, 3), (59, -20, 6), (53, 6, 6), (38, 32, 5), (20, 56, 4), (6, 76, 3)], 5), ([(18, -52, 3), (38, -48, 5), (50, -32, 5), (51, -10, 4), (45, 10, 3)], 4), ([(-4, -40, 3), (-12, -46, 5), (-28, -50, 4)], 3.4), ([(0, -38, 3), (12, -45, 5), (30, -52, 4)], 3.4), ([(-66, -20, 2), (-57, -26, 4), (-46, -40, 3)], 2.6), ([(-60, 14, 2), (-48, 20, 4), (-40, 14, 3)], 2.6), ([(62, 10, 2), (50, 18, 4), (40, 14, 3)], 2.6), ([(-30, 58, 2), (-18, 50, 4), (-12, 46, 3)], 2.6), ([(30, 62, 2), (22, 48, 4), (18, 42, 3)], 2.6), ([(3, 90, 2), (4, 74, 4), (3, 62, 3)], 3)): ri = ri+ridge(p, h, 5)
zz = zz+ri+c.noise(3.2, 3.2)*3.4+c.noise(1.1, 1.1)*1.5; metal(hm, zz)
lip = np.clip(c.poly(T([(x*1.12, y*1.1-1) for x, y in OP]), True), 0, 1); metal(np.clip(lip-om, 0, 1), dome(np.clip(lip-om, 0, 1), 2.6, 1.2)+zz*.3)
for q in ho[::1]: pass
rng2 = np.random.default_rng(9)
# altin damlacik taneleri
for _ in range(46):
    x, y = rng2.uniform(-66, 66), rng2.uniform(-58, 86); px, py = T([(x, y)])[0][:2]; iy, ix = int(py*SS), int(px*SS)
    if hm[iy, ix] < .5 or lip[iy, ix] > .2 or c.ellipse(px, py, 3, 3).max() < .5 or hm[iy, min(ix+12, c.W-1)] < .5: continue
    r = rng2.uniform(1, 1.9); q = c.ellipse(px, py, r, r); c.mul(c.blur(c.shift(q, .5, .7), .4)*hm, .5); metal(q, dome(q, r))

# ---- acikliktaki yakut kapli yurek ----
c.fill(om, "#0c0204"); d = distance_transform_edt(om > .5)/SS; sh = np.clip(d/26, 0, 1); zr = np.sqrt(np.clip(1-(1-sh)**2, 0, 1))*24
gy, gx = np.gradient(gaussian_filter(zr, 6), 1/SS); im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im); P = lambda p: [(a*SS, b*SS) for a, b in p]; col = lambda k: tuple(int(255*min(1, max(0, v))) for v in k)
RT = np.array([[.20, .0, .03], [.42, .01, .05], [.66, .02, .07], [.88, .06, .10], [1., .24, .24], [1., .58, .52]]); step = 5.7; pts = []
for j in range(-12, 16):
    for i in range(-12, 13):
        x, y = (i+.5*(j % 2))*step+rng.normal(0, .28), j*step*.87+10+rng.normal(0, .28); px, py = T([(x, y)])[0][:2]; iy, ix = int(py*SS), int(px*SS)
        if om[iy, ix] > .5 and d[iy, ix] > 1.6: pts.append((d[iy, ix], px, py, iy, ix))
for dd, px, py, iy, ix in sorted(pts):
    n = np.array([-gx[iy, ix], -gy[iy, ix], 1.]); n /= np.linalg.norm(n); li = np.clip(n@L, 0, 1); r = 2.95*min(1, .72+dd/22); sq = max(n[2], .6); th = np.arctan2(n[1], n[0]); a0 = rng.random()*.8
    def E(a, q): u, v = q*r*np.cos(a-th)*sq, q*r*np.sin(a-th); return px+u*np.cos(th)-v*np.sin(th), py+u*np.sin(th)+v*np.cos(th)
    dr.polygon(P([E(a, 1.06) for a in np.linspace(0, 6.28, 18)]), fill=col((.09, 0, .015))); s = np.pi/4
    for k in range(8):
        a = a0+k*s; f = .5+.5*np.cos(a+s/2-np.arctan2(L[1], L[0])); w = np.clip(.12+.55*li*(.35+.65*f)+.28*rng.random(), 0, 1)*5; lo = int(w); t = w-lo; cc = RT[lo]*(1-t)+RT[min(lo+1, 5)]*t
        dr.polygon(P([E(a, 1), E(a+s, 1), E(a+s, .52), E(a, .52)]), fill=col(cc))
    w = np.clip(.22+.55*li+.25*rng.random(), 0, 1)*4.4; lo = int(w); t = w-lo; cc = RT[lo]*(1-t)+RT[lo+1]*t; dr.polygon(P([E(a0+k*s, .54) for k in range(8)]), fill=col(cc))
    if li > .45: hx, hy = E(np.arctan2(L[1], L[0]), .42); q = .62 if li > .8 else .42; dr.ellipse([(hx-q)*SS, (hy-q)*SS, (hx+q)*SS, (hy+q)*SS], fill=(255, 226, 214))
    for k in range(3):
        g = E(a0+k*2.1+.4, 1.12); dr.ellipse([(g[0]-.42)*SS, (g[1]-.42)*SS, (g[0]+.42)*SS, (g[1]+.42)*SS], fill=col(np.array([.95, .70, .28])*(.35+.7*li)))
c.px = np.asarray(im, float)/255
c.mul(np.clip(c.blur(1-om, 2.6)*1.5, 0, 1)*om*np.clip(1.2-(c.Y-110)/110, .35, 1), .38); c.fill(c.blur(c.ellipse(86, 146, 15, 11, -30), 6)*om, "#ff8a78", .20)

# ---- tac ----
def stone(x, y, r, st, ry=None, oval=0):
    p = T([(x, y)])[0][:2]; q = c.ellipse(p[0], p[1], r+.8, (ry or r)+.8, 9+oval); c.mul(c.blur(c.shift(q, .4, .7), .4), .6); metal(q, dome(q, 1.6)); g = c.ellipse(p[0], p[1], r, ry or r, 9+oval); c.fill(g, c.ramp(np.clip(.30+((c.X-p[0])*.45+(c.Y-p[1])*.62)/r*.45, 0, 1), st))
    c.fill(c.ellipse(p[0]-r*.34, p[1]-(ry or r)*.38, r*.30, r*.22, -30), "#ffffff", .95)
SAP, EME, RUB, AQU, AME, PER, GAR = ([(0, a), (.5, b), (1, d_)] for a, b, d_ in (("#06103f", "#173fae", "#74a8ff"), ("#02291a", "#0a7d49", "#76f0a8"), ("#3c0008", "#c00f22", "#ff8f80"), ("#11505f", "#4fb4c6", "#d8fbff"), ("#270c45", "#6f35a8", "#d3a2ff"), ("#33480a", "#8fb52c", "#eaff9a"), ("#4a1a05", "#c0591a", "#ffc070")))
by = -64; band = lambda t, k: (t*35, by-k+7*np.sqrt(max(0, 1-t*t))); ts = np.linspace(-1, 1, 30)
# arka ic yuz
bk = c.poly(T([(t*38, by-13-6*np.sqrt(max(0, 1-t*t))) for t in ts]+[band(t, 2) for t in ts[::-1]])); metal(bk, dome(bk, 5)+c.noise(2, 2)*2, [(0, "#0d0502"), (.5, "#4a2806"), (1, "#a8701c")])
for x, h in ((-24, 17), (0, 20), (24, 17)):
    q = c.poly(T([(x-6, by-14), (x-1.4, by-14-h*.6), (x, by-14-h*.8), (x+1.4, by-14-h*.6), (x+6, by-14)])); metal(q, dome(q, 2), [(0, "#0d0502"), (.5, "#5f360a"), (1, "#c08528")])
# on yuz: sivri yapraklar
tips = [(-1.0, 27, -13), (-.60, 33, -5), (0, 37, 0), (.60, 33, 5), (1.0, 27, 13)]
fr = c.poly(T([band(t, 0) for t in ts]+[band(t, 13) for t in ts[::-1]])); lf = []
for t, h, ln in tips:
    x, y = band(t*.93, 10); lf.append(c.poly(T([(x-8, y+3), (x-7+ln*.2, y-h*.22), (x-3+ln*.5, y-h*.42), (x-4.6+ln*.7, y-h*.58), (x+ln, y-h*.92), (x+4.6+ln*.7, y-h*.58), (x+3+ln*.5, y-h*.42), (x+7+ln*.2, y-h*.22), (x+8, y+3)]), True))
al = np.maximum.reduce(lf+[fr]); c.mul(c.blur(c.shift(al, 1.6, 3), 1.6)*np.maximum(hm, bk), .4); metal(al, dome(al, 6, 1.1)+c.noise(1.4, 1.4)*1.8)
for k, w in ((.4, 2.4), (12.8, 2.2)): q = c.stroke(T([band(t, k)+(w,) for t in ts])); c.mul(c.blur(c.shift(q, 0, 1), .5)*al, .55); metal(q, dome(q, 1.2, 1.3))
for (t, h, ln), st in zip(tips, (EME, RUB, SAP, RUB, EME)): x, y = band(t*.93, 10); stone(x+ln*.25, y-h*.24, 2.7, st, 3.4)
for t, st, r in zip(np.sin(np.linspace(-1.22, 1.22, 9)), (RUB, AQU, SAP, PER, AME, GAR, SAP, AQU, RUB), (1.9, 2.4, 2.7, 3, 3.5, 3, 2.7, 2.4, 1.9)): stone(*band(t, 6.5), r*(.6+.4*np.sqrt(1-t*t)), st, r)
rr = np.linspace(-1.3, 1.3, 26)
for a in rr:
    p = T([band(np.sin(a), 12.8)])[0]; q = c.ellipse(p[0], p[1], .85, .85); c.fill(q, "#dfe9f2"); c.fill(c.ellipse(p[0]-.2, p[1]-.25, .4, .4), "#ffffff"); c.fill(c.ellipse(p[0]+.35, p[1]+.4, .35, .3), "#58677a")
for t, h, ln in tips:
    x, y = band(t*.93, 10); p = T([(x+ln, y-h*.92-3)])[0]; q = c.ellipse(p[0], p[1], 3.9, 3.9); c.mul(c.blur(c.shift(q, .6, 1.2), .6)*np.maximum(al, bk), .5); c.solid(q, [(0, "#4b4148"), (.35, "#a4969a"), (.65, "#e6dcd6"), (1, "#ffffff")], L, 3.9); c.fill(c.ellipse(p[0]-1.3, p[1]-1.5, .8, .6, -30), "#ffffff")
c.save("royalheart")
