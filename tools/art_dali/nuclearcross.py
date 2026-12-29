"""Nuclear Cross (1952) uzerine: altin kuplerden hac, ortada yuvarlak ekmek, altta ortu. Yerlesim bizim."""
import numpy as np
from scipy.ndimage import gaussian_filter, minimum_filter, map_coordinates
from kit import Canvas, SS
c = Canvas(210, 288); F = np.float32
nm = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)
L = nm(np.array([-.40, .82, .40]))                       # tek isik: sol ust on
# ---- kamera: y yukari, z bize dogru ----
E = np.array([1.2, 8., 36.]); T = np.array([.2, -3., 0.]); FO = 12.4*37.6   # birim/adim * uzaklik
w = nm(E-T); r = nm(np.cross([0, 1, 0], w)); up = np.cross(w, r)
def proj(P):
    d = P-E; z = -(d@w); return c.w/2+(d@r)/z*FO, c.h/2-(d@up)/z*FO, z
Dv = nm(((c.X-c.w/2)/FO)[..., None]*r-((c.Y-c.h/2)/FO)[..., None]*up-w)
# ---- hac: kendi ekseninde dizilmis, birbirine degmeyen kupler ----
a, b = np.radians(-25), 0.
R = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])@np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
cell = [(i, j) for i in range(4) for j in range(4, 8)]+[(i, j) for i in range(4) for j in range(-7, 0)]+[(i, j) for j in range(4) for i in (-3, -2, -1, 4, 5, 6)]
C = np.array([((i-1.5)*1.03, (j-1.5)*1.03, k*1.03) for i, j in cell for k in (-.5, .5)]); HS = .375
print(len(C), "kup")
def slab(o, d, q):                                       # isin-kup kesisimi, kup ekseninde
    with np.errstate(divide="ignore", invalid="ignore"):
        i = 1/d; t1 = (q-HS-o)*i; t2 = (q+HS-o)*i
    n = np.minimum(t1, t2); f = np.maximum(t1, t2); return n, f.min(-1)
def shade(P, skip=0.02, w=1.):                                 # yumusak kenarli golge: bes isik ornegi
    s = np.zeros(len(P)); Po = (P@R)
    for du, dv in ((0, 0), (.035, .01), (-.035, -.01), (.01, -.035), (-.01, .035)):
        l = nm(L+w*np.array([du, dv, -du]))@R; hit = np.zeros(len(P), bool); o = Po+l*skip
        for q in C:
            m = (q-o); k = m@l; near = np.where((k > -.7) & (((m-k[:, None]*l)**2).sum(-1) < .43) & ~hit)[0]   # kaba eleme
            if len(near):
                n, f = slab(o[near], l, q); hit[near[(n.max(-1) < f) & (f > 0)]] = 1
        m = -o; k = m@l; t = -o[:, 2]/l[2]; h = o+t[:, None]*l; hit |= (t > .25) & (np.hypot(h[:, 0], h[:, 1]) < 1.62)     # ekmegin golgesi
        s += hit/5
    return 1-s
Z = np.full((c.H, c.W), 1e9)
# ---- fon: koyu bosluk, hacin ardinda hafif sicaklik ----
g = np.exp(-((c.X-112)/88)**2-((c.Y-104)/98)**2)
c.px[:] = c.ramp(np.clip(g, 0, 1), [(0, "#0a0a0d"), (.35, "#17120f"), (.7, "#2f2115"), (1, "#49311b")])
c.px *= (1+(c.noise(26, 34)-.5)*.35)[..., None]
# ---- yoguran ag: noktalari derinlik sirasiyla tuvale serper ----
def splat(P, col):
    x, y, z = proj(P.reshape(-1, 3)); col = col.reshape(-1, 3); X, Y = (x*SS).astype(int), (y*SS).astype(int)
    k = np.where((X >= 0) & (X < c.W) & (Y >= 0) & (Y < c.H))[0]; k = k[np.argsort(-z[k])]
    zz = np.full((c.H, c.W), 1e9); im = np.zeros((c.H, c.W, 3)); zz[Y[k], X[k]] = z[k]; im[Y[k], X[k]] = col[k]
    m = zz < Z; c.px[m] = im[m]; Z[m] = zz[m]
def normal(P):
    n = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); return nm(n)
# ---- ortu: masanin ustu, yuvarlanan kenar, sarkan kivrimlar ----
TY, ZF = -10.3, 3.4
u = np.linspace(-10.5, 10.5, 1700); s = np.linspace(0, 19, 1700); U, S = np.meshgrid(u, s)
top, rr = 11., .45; q = np.clip((S-top)/rr, 0, np.pi/2); drop = np.clip(S-top-rr*np.pi/2, 0, None)
z = ZF-top+np.minimum(S, top)+rr*np.sin(q); y = TY-rr*(1-np.cos(q))-drop
grow = 1-np.exp(-(drop/2.3)**1.3); ph = U*1.0+.12*drop*np.sin(U*.9+1)
fold = .62*np.sin(ph*1.55+.6*np.sin(ph*.8))+.34*np.sin(ph*3.3+1.9+.5*np.sin(U*.7))+.16*np.sin(ph*6.1+.7)
z = z+grow*(fold+.75)+.24*fold*np.clip((S-top+2.2)/2.2, 0, 1)**2*(1-grow); x = U+grow*.22*np.cos(ph*1.55+.6)
flat = np.clip(1-drop, 0, 1)*np.clip(S/top, 0, 1)
y = y+(S < top+rr)*(.055*np.sin(U*1.3+S*.5)+.035*np.sin(U*2.9-S*.8+1))*np.clip((top+rr-S)/1.5, 0, 1)
for u0 in (-5.2, 1.4, 8.0): y = y+.028*np.exp(-((U-u0)/.16)**2)*np.clip((top-1-S)/2, 0, 1)          # utu izleri
P = np.stack([x, y, z], -1); n = normal(P); n *= np.sign((n*(E-P)).sum(-1))[..., None]
sh = np.empty(U.shape); sub = P[::4, ::4]; q4 = shade(sub.reshape(-1, 3), .01, 2.2).reshape(sub.shape[:2])
far = np.clip(1-s[::4, None]/8.5, 0, 1); q4 = gaussian_filter(q4, 1.2)*(1-far)+gaussian_filter(q4, 7)*far      # uzaktaki golge yumusar
gy, gx = np.mgrid[0:1700, 0:1700]/4; sh = map_coordinates(q4, [np.clip(gy, 0, 424), np.clip(gx, 0, 424)], order=1)
hol = np.clip((gaussian_filter(z, (1, 45))-z)*1.15, 0, .8)*grow                   # kivrim diplerinin karanligi
# kivrimlarin birbirine dusurdugu golge: isik yonunde birkac adim yuru
self_ = np.ones(U.shape); du = u[1]-u[0]
for t in np.linspace(.12, 1.5, 12):
    zz = map_coordinates(z, [np.clip(np.arange(1700)[:, None]-t*L[1]/(s[1]-s[0]), 0, 1699)+0*U, np.arange(1700)[None]+t*L[0]/du+0*U], order=1, mode="nearest")
    self_ = np.minimum(self_, np.where(drop > .3, 1-np.clip((zz-(z+t*L[2]))*5, 0, 1), 1))
d = np.clip(n@L, 0, 1)*sh*gaussian_filter(self_, 3)
v = np.clip(.10+.06*n[..., 1]+.92*d-hol*.22, 0, 1)
v *= .84-.28*np.clip((drop-1)/6, 0, 1)
v *= .45+.55*np.clip((z+8.5)/7, 0, 1)                                          # masanin arkasi bosluga karisir
splat(P, c.ramp(v, [(0, "#14110f"), (.22, "#4b4038"), (.5, "#a08f79"), (.78, "#e3d6bd"), (1, "#fff9ea")]))
# ---- ekmek: bize bakan, kabarik yuvarlak somun ----
t = np.linspace(0, 1, 700); f = np.linspace(0, 2*np.pi, 2600); Tt, Ff = np.meshgrid(t, f, indexing="ij")
an = Tt*np.pi*.80; BR = 1.62; wob = 1+.018*np.sin(3*Ff+1)+.012*np.sin(5*Ff+.4)
bx, by = np.sin(an)*np.cos(Ff)*wob, np.sin(an)*np.sin(Ff)*wob
cz = np.sign(np.cos(an))*abs(np.cos(an))**.8*.62
def tex(sg, seed):
    k = gaussian_filter(np.random.default_rng(seed).random((420, 420)), sg); k = (k-k.mean())/k.std(); return map_coordinates(k, [(by+1.1)*190, (bx+1.1)*190], order=1)
big, mid, fine = tex(26, 1), tex(9, 2), tex(2.2, 3)
# firincinin iki sig bicak cizigi: acik renk ic, kalkik kabuk kenari
cut = np.zeros_like(bx); lip = np.zeros_like(bx)
for o0, ln in ((-.24, .60), (.24, .56)):
    al, ac = bx*.86+by*.50, -bx*.50+by*.86-o0; ac = ac+.16*al**2; wd = .088*np.sqrt(np.clip(1-(al/ln)**2, 0, 1))
    cut = np.maximum(cut, np.clip((wd-abs(ac))/.035, 0, 1)); lip = np.maximum(lip, np.exp(-((ac-wd-.05)/.045)**2)*(wd > .02)*np.clip(wd/.06, 0, 1))
B = np.stack([bx*BR, by*BR, cz*BR*.62+(big*.022+mid*.002+lip*.05-cut*.055)*np.clip(np.cos(an)+.3, 0, 1)], -1)
Bw = B@R.T; n = normal(B)@R.T; n *= np.sign((n*(Bw-R@np.array([0, 0, -.3]))).sum(-1))[..., None]
q = Bw[::7, ::13]; q4 = shade((q+.03*n[::7, ::13]).reshape(-1, 3), .30).reshape(q.shape[:2])
gy, gx = np.mgrid[0:700, 0:2600]; sh = map_coordinates(q4, [np.clip(gy/7, 0, 99), np.clip(gx/13, 0, 199)], order=1)
sh = .4+.6*gaussian_filter(sh, (12, 24)); d = np.clip(n@L*.8+.2, 0, 1)*sh; cr = np.clip(np.sin(an)**3*.75+big*.035+mid*.02+lip*.22, 0, 1)
base = c.ramp(cr, [(0, "#dc9c4e"), (.35, "#c9803a"), (.7, "#a05a22"), (1, "#6e3512")])
base = base*(1-cut[..., None])+cut[..., None]*np.array([1, .88, .64])
hv = nm(L+w); sp = np.clip(n@hv, 0, 1)**22*sh
splat(Bw, np.clip(base*(np.array([.17, .14, .14])+np.array([1.12, 1.06, .95])*d[..., None]+.10*np.clip(-n[..., 1:2], 0, 1))+sp[..., None]*np.array([.16, .13, .08]), 0, 1))
# ---- kupler: isin izleme, egik kenarlar, golge ----
o = E@R; dl = Dv@R; zc = Dv@(-w); ID = np.full(Z.shape, -1); TT = np.full(Z.shape, 1e9)
for i, p in enumerate(C):
    px, py, _ = proj(p@R.T); x0, x1, y0, y1 = [int(v*SS) for v in (px-11, px+11, py-11, py+11)]
    k = np.s_[max(y0, 0):max(y1, 0), max(x0, 0):max(x1, 0)]; near, far = slab(o, dl[k], p); near = near.max(-1); far = far.min(-1) if far.ndim > 2 else far
    m = (near < far) & (near < TT[k]) & (near*zc[k] < Z[k]); TT[k] = np.where(m, near, TT[k]); ID[k] = np.where(m, i, ID[k])
yy, xx = np.where(ID >= 0); tt = TT[yy, xx]; H = o+dl[yy, xx]*tt[:, None]; q = (H-C[ID[yy, xx]])/HS
ax = abs(q).argmax(-1); nl = np.zeros_like(q); nl[np.arange(len(q)), ax] = np.sign(q[np.arange(len(q)), ax]); fl = nl.copy()
bev = np.clip((abs(q)-.80)/.20, 0, 1); bev[np.arange(len(q)), ax] = 0; nl = nm(nl+np.sign(q)*bev*.9)
nw = nl@R.T; Hw = H@R.T; sh = shade(Hw+(fl@R.T)*.02, .02)
d = np.clip(nw@L, 0, 1)*sh; V = nm(E-Hw); hv = nm(L+V); sp = np.clip((nw*hv).sum(-1), 0, 1)**40*sh
rng = np.random.default_rng(4); tone = rng.uniform(.93, 1.05, len(C))[ID[yy, xx]]
low = np.clip((-Hw[:, 1]-1)/9, 0, 1)                                                # ortuden donen isik asagida guclu
amb = .13+.07*np.clip(nw[:, 1], 0, 1)+.30*low*np.clip(-nw[:, 1]*.6+nw[:, 2]*.35, 0, 1)+.05*np.clip(nw[:, 0], 0, 1)
inner = 1-.45*(C[ID[yy, xx], 2] < 0)*(1-sh)                                         # arka sira golgede daha koyu
v = np.clip((amb*inner+.86*d)*tone*(1+.10*(np.take_along_axis(q, ((ax+1)%3)[:, None], 1)[:, 0])*(ax == 0)+.13*q[:, 1]*(ax == 2)), 0, 1)
col = c.ramp(v, [(0, "#1c0e04"), (.16, "#4f2c0c"), (.36, "#93591a"), (.58, "#cf922f"), (.80, "#f2c65c"), (1, "#fff0b0")])
c.px[yy, xx] = np.clip(col+sp[:, None]*np.array([.38, .32, .18]), 0, 1)
# ---- isigin cevresinde cok hafif hale, koseler kararir ----
glow = np.stack([c.blur(np.clip(c.px[..., i]-.72, 0, 1), 5) for i in range(3)], -1); c.px = np.clip(c.px+glow*.35, 0, 1)
c.px *= (1-.35*np.clip(np.hypot((c.X-105)/150, (c.Y-140)/190)-.62, 0, 1))[..., None]
c.save("nuclearcross", colors=150)
