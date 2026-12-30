"""Ruby Lips (1949, mucevher) uzerine: yakutla kapli aralik dudaklar, dis yerine on uc inci; koyu kadife uzerinde egik duruyor."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter
from kit import Canvas, SS
c = Canvas(288, 212, seed=23); rng = np.random.default_rng(8); L = np.array([-.48, -.66, .58]); L /= np.linalg.norm(L)
A = np.radians(-11)
def T(p):
    """Egik durus; sag uc bakana biraz daha yakin."""
    o = []
    for x, y, *w in p:
        k = 1.17/(1-x*.0009); x, y = x*k*.98, y*k; o.append((138+x*np.cos(A)-y*np.sin(A), 106+x*np.sin(A)+y*np.cos(A))+tuple(v*k for v in w))
    return o
# ---- koyu yesil kadife ----
z = c.noise(30, 54)*44+c.noise(10, 26)*7; v = np.clip(c.light(z, (-.5, -.7, .5))*.85-.2, 0, 1)
c.fill(np.ones_like(c.X), c.ramp(v, [(0, "#020605"), (.45, "#08201b"), (.8, "#16423a"), (1, "#3a7466")])); c.px *= (.3+.7*np.exp(-((c.X-110)/150)**2-((c.Y-80)/110)**2))[..., None]
# ---- dudaklar ----
OUT = [(-113, 8), (-96, -9), (-70, -31), (-44, -47), (-20, -52), (-3, -45), (14, -50), (38, -47), (64, -32), (90, -12), (108, 4), (100, 22), (80, 42), (50, 58), (14, 64), (-24, 61), (-58, 49), (-86, 30), (-103, 18)]
INN = [(-85, 4), (-62, -9), (-34, -17), (-4, -16), (26, -18), (54, -11), (82, 3), (62, 15), (34, 24), (2, 27), (-30, 24), (-62, 14)]
om = c.poly(T(OUT), True); im_ = c.poly(T(INN), True); ring = np.clip(om-im_, 0, 1)
for dx, dy, b, f in ((9, 13, 8, .16), (4, 6, 3, .3)): c.mul(c.blur(c.shift(om, dx, dy), b), f)
# yukseklik: iki dolgun boru
d = distance_transform_edt(ring > .5)/SS; t = np.clip(d/22, 0, 1); zz = gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*22, SS*1.6); gy, gx = np.gradient(zz, 1/SS)
c.fill(ring, "#3a130a")
# ---- agzin ici ve inciler ----
c.fill(im_, "#060202")
def pearl(x, y, r):
    x, y, r = T([(x, y, r)])[0]; m = c.ellipse(x, y, r, r); c.mul(c.blur(c.shift(m, 1.2, 2.2), 1.2)*im_, .35)
    u, w = (c.X-x)/r, (c.Y-y)/r; q = np.clip(u*u+w*w, 0, 1); n = np.stack([u, w, np.sqrt(1-q)], -1); l = n@L; R = 2*l[..., None]*n-L; hi = np.clip(R[..., 2], 0, 1)
    e = np.clip(.34+.50*l-.30*q**4+.10*np.exp(-((u-.45)/.3)**2-((w-.5)/.22)**2)-.10*np.exp(-((w-.12+.2*u)/.16)**2), 0, 1); col = c.ramp(e, [(0, "#2c1d24"), (.25, "#7d6668"), (.48, "#c4afa6"), (.68, "#ead9c8"), (.86, "#f8eede"), (1, "#fffef8")])
    edge = np.clip((q-.55)/.45, 0, 1)**1.5*np.clip(abs(w)*1.3-.1, 0, 1); col = col*(1-.5*edge[..., None])+np.array([.62, .16, .20])*.5*edge[..., None]
    col = col+(hi[..., None]**40)*np.array([.8, .8, .76]); c.fill(m, np.clip(col, 0, 1))
# alt sira arkada, ust sira onde
for x, y, r in ((-62, 11, 7.2), (-42.5, 14, 10.3), (-17.5, 16.6, 12.6), (8.5, 17, 12.8), (33.5, 13.6, 11), (53.5, 9.5, 8)): pearl(x, y, r)
for x, y, r in ((-71, 1.5, 7), (-54, -4, 9.6), (-31, -6.6, 12.4), (-5, -6.8, 13), (21, -7.6, 12.6), (44, -4.4, 10), (62, 0, 7.6)): pearl(x, y, r)
c.mul(np.clip(c.blur(1-im_, 2.4)*1.5, 0, 1)*im_, .45)
# ---- tas dizilisi: buyukten kucuge sikisik ----
ys, xs = np.where((ring > .5) & (d > 1.2)); S = []; P = np.zeros((0, 6))
for r0, tries in ((9, 1500), (8, 5000), (7, 9000), (6, 12000), (5, 16000), (4, 22000), (3.1, 24000), (2.5, 20000)):
    for k in rng.integers(0, len(xs), tries):
        iy, ix = ys[k], xs[k]; n = np.array([-gx[iy, ix], -gy[iy, ix], 1]); n /= np.linalg.norm(n); r = r0*rng.uniform(.92, 1.06)
        if d[iy, ix] < r*.62*max(n[2], .45): continue
        x, y = ix/SS, iy/SS; g = np.hypot(n[0], n[1])+1e-6
        # uzaklik yuzey uzerinde olculur: egimli yerde taslar basik gorunur
        dx, dy, a, b = P[:, 0]-x, P[:, 1]-y, P[:, 3]+n[0]/g*g, P[:, 4]+n[1]/g*g; h = np.hypot(a, b)+1e-6; q = (dx*a+dy*b)/h; nz = np.maximum((P[:, 5]+n[2])/2, .42)
        if (np.sqrt(np.maximum(dx*dx+dy*dy-q*q, 0)+(q/nz)**2) < (P[:, 2]+r)*.93).any(): continue
        P = np.vstack([P, [x, y, r, n[0], n[1], n[2]]]); S.append((zz[iy, ix], x, y, r, n))
im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im); col = lambda k: tuple(int(255*min(1, max(0, v))) for v in k); Q = lambda p: [(a*SS, b*SS) for a, b in p]
RT = np.array([[.16, .0, .03], [.36, .01, .05], [.62, .02, .08], [.86, .06, .13], [1., .26, .30], [1., .62, .60]])
def ruby(w): w = np.clip(w, 0, 1)*4.99; lo = int(w); return RT[lo]*(1-w+lo)+RT[lo+1]*(w-lo)
def bead(x, y, r, li):
    for q, k in ((1, (.30, .15, .03)), (.82, np.array([.86, .60, .20])*(.45+.7*li)), (.45, np.array([1., .90, .58])*(.45+.65*li))):
        s = (1-q)*r*.35; dr.ellipse([(x-s-r*q)*SS, (y-s-r*q)*SS, (x-s+r*q)*SS, (y-s+r*q)*SS], fill=col(k))
G = []
for h, x, y, r, n in sorted(S, key=lambda q: q[0]):
    li = np.clip(n@L, 0, 1); sq = max(n[2], .42); th = np.arctan2(n[1], n[0]); ov = rng.uniform(.8, 1); tw = rng.random()*3.1; a0 = rng.random()*.8
    def E(a, q):
        u, w = q*r*np.cos(a), q*r*ov*np.sin(a); u, w = u*np.cos(tw)-w*np.sin(tw), u*np.sin(tw)+w*np.cos(tw); p, s = (u*np.cos(th)+w*np.sin(th))*sq, -u*np.sin(th)+w*np.cos(th); return x+p*np.cos(th)-s*np.sin(th), y+p*np.sin(th)+s*np.cos(th)
    dr.polygon(Q([E(a, 1.09) for a in np.linspace(0, 6.28, 24)]), fill=(20, 2, 5)); s = np.pi/4; fl = rng.integers(0, 8)
    for k in range(8):
        a = a0+k*s; f = .5+.5*np.cos(a+s/2+tw-np.arctan2(L[1], L[0])); w = .20+.42*li*(.35+.65*f)+.20*(1-f)*rng.random()+.10*rng.random()
        dr.polygon(Q([E(a, 1), E(a+s/2, 1.02), E(a+s, 1), E(a+s, .58), E(a, .58)]), fill=col(ruby(w))); dr.polygon(Q([E(a+s*.1, .98), E(a+s*.9, .98), E(a+s/2, .62)]), fill=col(ruby(w+.13*rng.random()-.03)))
    dr.polygon(Q([E(a0+k*s, .60) for k in range(8)]), fill=col(ruby(.10+.32*li+.12*rng.random())))
    for k in range(4): a = a0+rng.integers(0, 8)*s; dr.polygon(Q([E(a, .55), E(a+s, .55), (x, y)]), fill=col(ruby(.16+.42*li+.26*rng.random())))
    # yansiyan kucuk yuzler
    if li > .9 and r > 5 and rng.random() < .22: dr.polygon(Q([E(a0+k*s, .56) for k in range(8)]), fill=(255, 238, 230))
    elif li > .6: a = a0+np.round((np.arctan2(L[1], L[0])-tw-a0)/s-.5)*s; dr.polygon(Q([E(a+.1, .92), E(a+s-.1, .92), E(a+s-.15, .64), E(a+.15, .64)]), fill=(255, 196, 186) if li > .8 else (240, 120, 118))
    b0 = rng.random()*1.5
    for k in range(4): G.append((*E(b0+k*np.pi/2, 1.1), li))
for x, y, li in G:
    iy, ix = int(y*SS), int(x*SS)
    if 0 <= iy < c.H and 0 <= ix < c.W: bead(x, y, 1.05, li)
c.px = np.asarray(im, float)/255
c.fill(c.blur(c.ellipse(96, 72, 34, 12, -28), 9)*ring, "#ff9a86", .16); c.mul(np.clip((c.Y-c.X*-.19-168)/40, 0, 1)*ring, .55)
c.save("rubylips")
