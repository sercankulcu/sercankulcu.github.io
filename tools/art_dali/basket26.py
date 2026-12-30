"""The Basket of Bread (1926) uzerine: iki kulplu orme sepette ekmek dilimleri, kopuk somun ve beyaz pecete; kirisik beyaz ortu masadan sarkar, fon karanlik."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates, zoom
from kit import Canvas, SS, rgb
W, H = 256, 240; c = Canvas(W, H, seed=5); R = np.random.default_rng(21); Q = 2; F4 = np.float32
nw, nh = W*SS//Q, H*SS//Q; unit = lambda v: (np.array(v, F4)/np.linalg.norm(v)).astype(F4); LGT = unit([-.78, -.24, .58])
stp = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1)); ln = lambda q: np.sqrt((q*q).sum(1))
G = 96; vol = lambda s: (lambda n: (n-n.mean())/n.std())(gaussian_filter(R.random((G, G, G)), s, mode="wrap")).astype(F4)
V1, V2 = vol(1.), vol(2.6)
def tex(v, p, k, o=0): return map_coordinates(v, [(p[:, i]*k[i]+o) % G for i in range(3)], order=1, mode="grid-wrap")

# ---- sepet: x saga, y uzaga, z yukari; yerel cerceve donuk ----
ED = -1.12; a0 = np.radians(15); BR = np.array([[np.cos(a0), np.sin(a0), 0], [-np.sin(a0), np.cos(a0), 0], [0, 0, 1]], F4); BO = np.array([.02, .10, .05], F4)
loc = lambda p: (p-BO)@BR.T                       # dunya -> sepet
AX, AY, HB = 1.0, .60, .60                         # taban yaricaplari, boy
def wall(z): return 1+.34*np.clip(z/HB, 0, 1.2)**.85
def rimz(th): return HB+.05*np.cos(2*th)
def basket(p):
    x, y, z = p.T; rho = np.sqrt((x/AX)**2+(y/AY)**2)+1e-6; gr = np.sqrt((x/AX**2)**2+(y/AY**2)**2)/rho; th = np.arctan2(y/AY, x/AX); rz = rimz(th)
    q = (rho-wall(z))/gr; sc = 1/gr
    n = 46; u = th*n/np.pi/2*2; v = z/.052; iu, iv = np.floor(u), np.floor(v); fu, fv = u-iu-.5, v-iv-.5; ck = (iu+iv) % 2      # hasir: enine ve boyuna seritler
    b = np.where(ck > .5, np.sqrt(np.clip(1-(fv*1.9)**2, 0, 1))*(1-.9*fu*fu), np.sqrt(np.clip(1-(fu*1.9)**2, 0, 1))*(1-.9*fv*fv))
    d = np.maximum(abs(q)-.022-.017*b, np.maximum(z-rz, -z))*.8
    d = np.minimum(d, np.maximum(rho*0+(rho-1)/gr, abs(z-.03)-.02))
    for zz, rr, k, off in ((0, .036, 34, .02), (HB, .040, 40, .012)):                    # taban ve agiz orgusu
        zc = z-(rz if zz else .035); q2 = (rho-wall(zz))/gr-off
        for j in range(2): a = k*th+j*np.pi; d = np.minimum(d, np.hypot(q2-.026*np.cos(a), zc-.026*np.sin(a))-rr)
    for s in (-1, 1):                                                                    # iki kulp
        ln_ = .34; X0 = AX*wall(HB)*.965; dz = z-HB-.02; b_ = dz*np.cos(ln_)+(s*x-X0)*np.sin(ln_); cc = (s*x-X0)*np.cos(ln_)-dz*np.sin(ln_)
        r2 = np.sqrt((y/.40)**2+(b_/.34)**2)+1e-6; g2 = np.sqrt((y/.40**2)**2+(b_/.34**2)**2)/r2; e = (r2-1)/g2; ph = np.arctan2(b_/.34, y/.40)
        for j in range(2): a = 15*ph+j*np.pi; d = np.minimum(d, np.maximum(np.hypot(e-.026*np.cos(a), cc-.026*np.sin(a))-.038, -b_-.06))
    return d
# ---- ekmek: merkez, donme, yaricaplar, kalinlik ----
def frame(n, up): n = unit(n); u = unit(np.cross(up, n)); return np.stack([u, np.cross(n, u), n], 1).astype(F4)
SL = [((.98, .10, .66), frame((-.72, -.62, .42), (.25, .1, 1)), .46, .39, .045, 1), ((.70, .06, .63), frame((-.66, -.66, .50), (-.1, .1, 1)), .48, .38, .045, 2), ((.36, -.10, .60), frame((-.50, -.66, .72), (.3, .2, 1)), .47, .37, .045, 3)]
CO, CN = np.array([-.56, .06, .64], F4), unit((.42, -.62, .60)); CR = np.array([.50, .36, .36], F4)
def slc(p, i):
    ce, M, ru, rv, h, sd = SL[i]; q = (p-np.array(ce, F4))@M; u, v, w = q.T; w = w+(.18, -.14, .22)[i]*u*u-.10*v*v*(i-1); a = np.arctan2(v, u)
    k = (abs(u/ru)**2.3+abs(v/rv)**2.3+1e-9)**(1/2.3); d = (k-1)*rv*.85+.014*np.sin(3*a+sd*2)+.007*np.sin(9*a+2*sd)+.004*np.sin(23*a+sd)
    r = .02; h = h+.018*stp(-.10, -.01, d); e = abs(w)-h+r; g = d+r; return np.minimum(np.maximum(g, e), 0)+np.hypot(np.maximum(g, 0), np.maximum(e, 0))-r, d, u, v, w
def chunk(p):
    q = p-CO; k0 = ln(q/CR); k1 = ln(q/CR**2)+1e-5; e = k0*(k0-1)/k1+.012*tex(V2, p, (22, 22, 22)); w = q@CN-.10; bowl = w-.10*(ln(q-CN*w[:, None])/.36)**2+.03*tex(V2, p, (14, 14, 14))+.05
    return np.maximum(e, bowl)*.8, e, bowl
def bread(p): return np.min([slc(p, i)[0] for i in range(3)]+[chunk(p)[0]], 0)+.0025*tex(V1, p, (24, 24, 24))
def table(p): a, b = ED-p[:, 1]+.13, p[:, 2]+.13; return np.maximum(np.minimum(np.maximum(a, b), 0)+np.hypot(np.maximum(a, 0), np.maximum(b, 0))-.13, p[:, 1]-2.6)
def scene(p, ids=False):
    D = np.full((3, len(p)), 9., F4); q = loc(p); b = np.maximum(ln((q-np.array([0, 0, .5], F4))/np.array([1.65, 1.05, .75], F4))-1, 0)*.75; D[0] = np.maximum(b, .06); D[1] = D[0]; k = b < .06
    D[0, k] = basket(q[k]); D[1, k] = bread(q[k]); D[2] = table(p); return D.argmin(0) if ids else D.min(0)

# ---- kumas benzetimi: yaylar, cekim, surtunme ----
def cloth(X, U, coll, runs, grav=.0016, bend=.10):
    """X: konum (n,m,3), U: duz kumastaki yer (n,m,2)."""
    V = np.zeros_like(X)
    for lev, (steps, it) in enumerate(runs):
        if lev: X, V, U = [np.stack([zoom(a[..., i], 2, order=1, grid_mode=False) for i in range(a.shape[2])], -1) for a in (X, V, U)]
        n, m = X.shape[:2]; x, v = np.moveaxis(X, 2, 0).astype(F4), np.moveaxis(V, 2, 0).astype(F4); cons = []
        cut = lambda di, dj, p, q: ((slice(p, n-di, q), slice(max(0, -dj), m-max(0, dj))), (slice(p+di, n, q), slice(max(0, dj), m+min(0, dj))))
        for p in (0, 1):
            cons += [cut(1, 0, p, 2)+(.5,), cut(1, 1, p, 2)+(.25,), cut(1, -1, p, 2)+(.25,), ((slice(None), slice(p, m-1, 2)), (slice(None), slice(p+1, m, 2)), .5)]
        for k in (2, 4): cons += [cut(k, 0, 0, 1)+(bend/k*2,), cut(0, k, 0, 1)+(bend/k*2,)]
        cons = [(a, b, np.linalg.norm(U[a]-U[b], axis=-1).astype(F4), k) for a, b, k in cons]
        for st in range(steps):
            old = x.copy(); v[2] -= grav; x = x+v*F4(.965)
            for _ in range(it):
                for a, b, L, k in cons:
                    A, B = x[(slice(None),)+a], x[(slice(None),)+b]; d = A-B; l = np.sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+F4(1e-6); d *= (1-L/l)*F4(k); A -= d; B += d
            x = coll(x.reshape(3, -1).T.copy(), old.reshape(3, -1).T).T.reshape(3, n, m).astype(F4); v = x-old
        X, V = np.moveaxis(x, 0, 2), np.moveaxis(v, 0, 2)
    return X
def dense(X, k):
    n, m = X.shape[:2]; X = np.stack([zoom(gaussian_filter(X[..., i], .7), k, order=3) for i in range(3)], -1); gu, gv = np.gradient(X, axis=0), np.gradient(X, axis=1)
    N = np.cross(gv, gu); N /= np.linalg.norm(N, axis=-1, keepdims=True)+1e-9; return X.astype(F4), N.astype(F4)
# buyuk ortu: sepetin altinda duz, cevresinde toplanmis
n, m = 48, 66; vv, uu = np.meshgrid(np.linspace(-2.2, 1.45, n), np.linspace(-2.5, 2.9, m), indexing="ij"); U = np.stack([uu, vv], -1)
t = np.radians(-27); x, y = uu*np.cos(t)-vv*np.sin(t)+.05, uu*np.sin(t)+vv*np.cos(t)-.02
q = loc(np.stack([x.ravel(), y.ravel(), x.ravel()*0], -1).astype(F4)); foot = (np.sqrt((q[:, 0]/1.0)**2+(q[:, 1]/.6)**2)).reshape(n, m); far = stp(1.05, 2.6, foot)
g = lambda s, a: (lambda k: k/k.std()*a)(gaussian_filter(R.standard_normal((n, m)), s))
sq = 1-.26*far; X = np.stack([x*sq+g(3, .05)*far, y*sq+g(3, .05)*far, .10+far*(.42+g(2.4, .16))], -1)
RID = [((-.95, -.62), (-1.75, -1.15), .16, .30), ((-.45, -.72), (-.95, -1.2), .13, .24), ((.10, -.62), (.02, -1.2), .12, .22), ((.62, -.42), (.95, -1.2), .15, .30), ((1.05, -.10), (1.85, -1.0), .14, .26), ((1.35, .30), (2.4, -.1), .15, .30), ((1.2, .85), (2.2, 1.3), .15, .26), ((-1.05, .0), (-2.3, -.35), .15, .26), ((-.95, .55), (-2.0, .95), .15, .24), ((-.2, 1.0), (-.6, 2.0), .14, .22), ((-1.6, -.95), (-2.5, -.95), .10, .16), ((1.5, -.85), (2.5, -.75), .11, .18)]
def lump(x, y):                                                                          # ortunun altinda kalan katlar: sirt cizgileri
    h = np.zeros_like(x)
    for (ax, ay), (bx, by), wd, hh in RID:
        ex, ey = bx-ax, by-ay; L2 = ex*ex+ey*ey; t = ((x-ax)*ex+(y-ay)*ey)/L2; s = ((x-ax)*-ey+(y-ay)*ex)/np.sqrt(L2)+.10*np.sin(4*t+ax*7); h = np.maximum(h, hh*stp(-.15, .45, t)*stp(1.5, .8, t)*np.exp(-abs(s/wd)**1.7))
    return h
def drop(x, z):                                                                          # on yuzde asagi inen dokumler
    h = np.zeros_like(x); k = stp(.05, 1.0, -z)
    for x0, sl, wd, hh in ((-1.85, -.25, .15, .40), (-1.12, -.30, .17, .55), (-.42, .10, .12, .34), (.22, -.12, .16, .50), (.98, .22, .18, .58), (1.75, .1, .14, .40)): s = x-x0+sl*z; h = np.maximum(h, hh*np.exp(-abs(s/(wd*(.7+.6*k)))**1.8))
    return h*k
def coll(x, old):
    r, Rr = .05, .13; y, z = x[:, 1]-ED, x[:, 2]; q = loc(x); rho = np.sqrt((q[:, 0]/AX)**2+(q[:, 1]/AY)**2); un = rho < 1.05
    top = (y >= Rr) & (z < r+lump(x[:, 0], x[:, 1])*~un) & (z > -.5); cor = (y < Rr) & (z > -Rr) & (np.hypot(y-Rr, z+Rr) < Rr+r); lf = r+drop(x[:, 0], z); fr = (z <= -Rr) & (y > -lf)
    x[top, 2] = (r+lump(x[:, 0], x[:, 1])*~un)[top]; k = (Rr+r)/np.maximum(np.hypot(y-Rr, z+Rr), .01); x[cor, 1] = (ED+Rr+(y-Rr)*k)[cor]; x[cor, 2] = (-Rr+(z+Rr)*k)[cor]; x[fr, 1] = (ED-lf)[fr]
    x[un & (x[:, 1] > ED+Rr), 2] = r; hit = top | un
    w = wall(np.clip(q[:, 2], 0, HB))+.06; ins = (rho < w) & ~un & (q[:, 2] > .02) & (q[:, 2] < HB); k = np.where(ins, w/np.maximum(rho, .1), 1)[:, None]; x[:, :2] = np.where(ins[:, None], (q[:, :2]*k)@BR[:2, :2]+BO[:2], x[:, :2])
    x[hit, :2] = old[hit, :2]*.99+x[hit, :2]*.01; x[cor] = old[cor]*.5+x[cor]*.5; return x
C1, N1 = dense(cloth(X, U, coll, [(260, 8), (70, 8)]), 9)
# pecete: sepetin icinde, on kenardan tasar
n, m = 30, 34; vv, uu = np.meshgrid(np.linspace(-.72, .78, n), np.linspace(-.85, .85, m), indexing="ij"); t = np.radians(28); x, y = uu*np.cos(t)-vv*np.sin(t)-.28, uu*np.sin(t)+vv*np.cos(t)-.36
X = np.stack([x*.86, y*.86, .95+.07*(lambda k: k/k.std())(gaussian_filter(R.standard_normal((n, m)), 2))], -1); U = np.stack([uu, vv], -1)
def hgt(x, y):
    rho = np.sqrt((x/AX)**2+(y/AY)**2); th = np.arctan2(y/AY, x/AX); w = wall(HB)
    return np.where(rho > w+.13, 0, np.where(rho > w-.09, rimz(th)+.105, .47+.10*stp(.3, 1.2, rho)))
def coln(x, old):
    h = hgt(x[:, 0], x[:, 1])+.015; ins = x[:, 2] < h; e = .03; rho = np.sqrt((x[:, 0]/AX)**2+(x[:, 1]/AY)**2); deep = ins & (h-x[:, 2] > .13)
    side = deep & (rho > wall(HB)); x[side, :2] = x[side, :2]/rho[side, None]*(wall(HB)+.16); x[deep & ~side, :2] = old[deep & ~side, :2]; up = ins & ~side
    x[up, 2] = np.where(deep[up], np.maximum(x[up, 2], old[up, 2]), h[up]); x[up, :2] = old[up, :2]*.9+x[up, :2]*.1; return x
C2, N2 = dense(cloth(X, U, coln, [(170, 8), (60, 8)], bend=.14), 7); C2 = (C2@BR+BO).astype(F4); N2 = N2@BR
CP = np.concatenate([C1.reshape(-1, 3), C2.reshape(-1, 3)]); CNr = np.concatenate([N1.reshape(-1, 3), N2.reshape(-1, 3)]); hem = np.concatenate([np.minimum.reduce([a, a[::-1], b, b[:, ::-1]]).ravel() for a, b in [(lambda s: np.mgrid[0:s[0], 0:s[1]])(C1.shape), (lambda s: np.mgrid[0:s[0], 0:s[1]])(C2.shape)]])

# ---- kamera ----
eye, aim = np.array([-1.7, -7.2, 3.3], F4), np.array([.02, -.50, -.10], F4); fw = unit(aim-eye); rt = unit(np.cross(fw, [0, 0, 1])); up = np.cross(rt, fw); F = .272
gx, gy = np.meshgrid((np.arange(nw)+.5)/nw*2-1, 1-(np.arange(nh)+.5)/nh*2); D = fw+(gx.ravel()[:, None]*rt+gy.ravel()[:, None]*up*H/W)*F; D = (D/np.linalg.norm(D, axis=1, keepdims=True)).astype(F4)
def march(o, d, t0, t1, n, soft=None):
    t = np.full(len(d), t0, F4); live = np.arange(len(d)); hit = np.zeros(len(d), bool); res = np.ones(len(d), F4)
    for i in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(.5+soft*h/t[live], 0, 1))
        e = h < (-.02 if soft else .0015); hit[live[e]] = True; t[live] += np.maximum(h*.68, .012 if soft else 0); live = live[~e & (t[live] < t1)]
        if not len(live): break
    return t, hit, res
t, hit, _ = march(np.broadcast_to(eye, D.shape), D, 5.5, 13, 140); t[~hit] = 99
# ortunun noktalari goruntuye serpilir, en yakini kalir
r = CP-eye; zc = r@fw; ix = ((r@rt/zc/F+1)/2*nw).astype(int); iy = ((1-r@up/zc/F*W/H)/2*nh).astype(int); ok = (ix >= 0) & (ix < nw) & (iy >= 0) & (iy < nh); jj = np.flatnonzero(ok); pid = iy[jj]*nw+ix[jj]; dist = ln(r[jj])
o = np.argsort(-dist); near = np.full(nw*nh, -1); near[pid[o]] = jj[o]; zb = np.where(near >= 0, ln(r[near]), 99.).reshape(nh, nw)
hole = zb > 90                                    # tek noktalik delikler komsudan dolar
for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1), (1, 0), (0, 1)):
    s = np.roll(np.roll(near.reshape(nh, nw), dx, 1), dy, 0); s2 = np.roll(np.roll(near.reshape(nh, nw), -dx, 1), -dy, 0); f = hole & (s >= 0) & (s2 >= 0) & (near.reshape(nh, nw) < 0); near = np.where(f, s, near.reshape(nh, nw)).ravel()
zb = np.where(near >= 0, ln(CP[near]-eye), 99.); isC = zb < t-.004
I = np.flatnonzero(hit | isC); P = eye+D[I]*np.minimum(t, zb)[I, None]; P = P.astype(F4); ID = scene(P, True); cl = isC[I]; ID[cl] = 3; E3 = np.eye(3, dtype=F4)
nrm = np.stack([scene(P+E3[i]*.004)-scene(P-E3[i]*.004) for i in range(3)], -1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)+1e-9
nc = CNr[near[I[cl]]]; nrm[cl] = nc*np.where((nc*D[I[cl]]).sum(1) > 0, -1, 1)[:, None]
lin = lambda h: rgb(h)**2.2
def ramp(v, st): k = [a for a, _ in st]; q = np.array([lin(b) for _, b in st]); return np.stack([np.interp(v, k, q[:, i]) for i in range(3)], -1)
col = np.zeros_like(P); spec = np.zeros(len(P)); PL = loc(P)
s = ID == 0; p = PL[s]; th = np.arctan2(p[:, 1]/AY, p[:, 0]/AX); col[s] = ramp(.5+.15*tex(V1, np.stack([th*9, p[:, 2]*70, p[:, 0]*0], -1), (1, 1, 1))+.17*tex(V2, p, (20, 20, 50)), [(0, "#574322"), (.35, "#85693a"), (.65, "#ab8f56"), (1, "#d0ba84")]); spec[s] = .10
hh = hem[near[I[cl]]]; col[cl] = lin("#e9e7e0")*(1-.10*np.exp(-((hh-16)/2.2)**2))[:, None]*(1+.03*tex(V1, P[cl], (50, 50, 50)))[:, None]
s = ID == 2; g_ = tex(V1, np.stack([P[s, 0]*2.6, (P[s, 1]+P[s, 2]*.8)*50, P[s, 0]*0], -1), (1, 1, 1)); col[s] = ramp(.5+.15*g_, [(0, "#1f140d"), (.5, "#38271c"), (1, "#4e392a")])
s = np.flatnonzero(ID == 1); q = np.stack([slc(PL[s], i)[0] for i in range(3)]+[chunk(PL[s])[0]]); w = q.argmin(0)
M = 1000; im = Image.new("F", (M, M), 0); dr = ImageDraw.Draw(im)
for n, r0, r1 in ((1500, 3, 7), (300, 7, 15), (40, 15, 28)):
    for _ in range(n): r = R.uniform(r0, r1); x, y = R.uniform(0, M, 2); e = R.uniform(.5, 1)*r; dr.ellipse([x-r, y-e, x+r, y+e], fill=-r**.75)
hol = gaussian_filter(np.asarray(im, float), 1.8); hm = hol*1.3+gaussian_filter(R.standard_normal((M, M)), 3)*9+gaussian_filter(R.standard_normal((M, M)), 24)*190; hy, hx = np.gradient(hm); pit = np.ones(len(P))
CM = frame(CN, (0, .3, 1))
for i in range(4):
    k = s[w == i]; p = PL[k]
    if i < 3: _, d, u, v, ww = slc(p, i); Mx = SL[i][1]; face = abs(nrm[k]@BR.T@Mx[:, 2]) > .70; edge = d
    else: _, e, bw = chunk(p); Mx = CM; u, v = ((p-CO)@Mx).T[:2]; face = bw > e; edge = e
    at = lambda a: map_coordinates(a, [((v+.6)/1.2*M+i*140) % M, ((u+.6)/1.2*M+i*230) % M], order=1, mode="wrap")
    n = nrm[k]-((at(hx)[:, None]*Mx[:, 0]+at(hy)[:, None]*Mx[:, 1])*(.5 if i < 3 else .28)*face[:, None])@BR; nrm[k] = n/np.linalg.norm(n, axis=1, keepdims=True)
    deep = np.clip(-at(hol)/8, 0, 1)*face; pit[k] = 1-.5*deep; ed = stp(-.050, -.016, edge+.008*tex(V1, p, (30, 30, 30)))[:, None]; nr = stp(-.17, -.04, edge)[:, None]
    crumb = (lin("#dcc292")*(1-nr*.5)+lin("#b98c4c")*nr*.5)*(1-.3*deep[:, None]*np.array([.4, .9, 1.4])); cr = ramp(.5+.15*tex(V2, p, (18, 18, 18))+.09*tex(V1, p, (50, 50, 50)), [(0, "#5a3414"), (.35, "#8a5a26"), (.65, "#b58743"), (1, "#dcb878")])
    col[k] = np.where(face[:, None], crumb*(1-ed)+cr*ed, cr); spec[k] = .06*(1-face)
# ---- isik: golge haritasi (kumas) + sekil golgeleri + gok ortugu ----
def seen(Lv, res, bias, blur=0):
    a = unit(np.cross(Lv, [0, 0, 1])); b = np.cross(a, Lv); f = lambda p: (np.clip(((p@a+3.6)/7.2*res).astype(int), 0, res-1), np.clip(((p@b+3.6)/7.2*res).astype(int), 0, res-1))
    m = np.full((res, res), -9., F4); step = 1 if res > 500 else 5; q = CP[::step]; i, j = f(q); np.maximum.at(m, (i, j), q@Lv); pi, pj = f(P); dp = P@Lv; o = 0; ks = range(-blur, blur+1)
    for u in ks:
        for v in ks: o = o+(m[np.clip(pi+u, 0, res-1), np.clip(pj+v, 0, res-1)] < dp+bias)
    return o/len(ks)**2
nl = nrm@LGT; j = np.flatnonzero(nl > 0); sh = np.zeros(len(P), F4); _, _, r = march((P+nrm*.02)[j].astype(F4), np.broadcast_to(LGT, (len(j), 3)), .02, 3, 60, soft=8.); sh[j] = np.clip((r-.05)/.75, 0, 1)**1.4
sh *= seen(LGT, 620, .045, 2); ao = np.ones(len(P))
for h, wt in ((.05, 4), (.14, 2), (.34, .9)): ao -= wt*np.clip(h-scene((P+nrm*h).astype(F4)), 0, 1)*np.where(cl, .55, 1)
ao = np.clip(ao, .10, 1); sky = np.zeros(len(P)); tot = 0
for i in range(26):
    z = (i+.5)/26; a = i*2.39996; v = unit([np.sqrt(1-z*z)*np.cos(a), np.sqrt(1-z*z)*np.sin(a)-.25, z]); wt = np.clip(nrm@v, 0, 1); sky += wt*seen(v, 200, .07); tot += .5
sky = sky/tot; hv = LGT-D[I]; hv /= np.linalg.norm(hv, axis=1, keepdims=True); dif = np.clip(nl, 0, 1)*sh
fall = np.clip(1.18-np.hypot(P[:, 0]+.35, P[:, 1]*.55+.3)*.17, 0, 1)**1.4*np.clip(1.06+P[:, 2]*.42, 0, 1)**1.1
amb = .13*sky**1.3*ao+.008
out = col*((dif*pit)[:, None]*np.array([1., .95, .84])*1.65+(amb*pit)[:, None]*np.array([.86, .93, 1.05])*1.2)+(spec*np.clip((nrm*hv).sum(1), 0, 1)**24*sh)[:, None]
out = 1-np.exp(-out*fall[:, None]*1.22); buf = np.zeros((nw*nh, 3)); buf[I] = out; buf = np.maximum(np.clip(buf, 0, 1)**(1/2.2), rgb("#0d0b0b")).reshape(nh, nw, 3)
c.px = np.asarray(Image.fromarray((buf*255).round().astype(np.uint8)).resize((c.W, c.H), Image.BICUBIC), float)/255
c.save("basket26")
