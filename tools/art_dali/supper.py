"""The Sacrament of the Last Supper (1955) uzerine: masaya capraz ve yukaridan bakilan bir ayin, arkada safak ve koy."""
import os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from kit import Canvas, SS, curve
W, H, HZ = 288, 230, 77
c = Canvas(W, H, seed=11); Q = float(os.environ.get("Q", 2))
f3 = lambda *a: np.array(a, np.float32)

# ==== kamera: ufuk HZ satirinda, dikeyler dik ====
YAW, DIST, CZ, F = np.radians(21), 7.0, 2.62, 286.
fw, rt, up = f3(-np.sin(YAW), np.cos(YAW), 0), f3(np.cos(YAW), np.sin(YAW), 0), f3(0, 0, 1)
CX = 141; cam = f3(0, .1, CZ)-fw*DIST
def proj(p):
    q = np.atleast_2d(np.array(p, float))-cam; w = q@fw; return np.stack([CX+F*(q@rt)/w, HZ-F*q[:, 2]/w], 1)
S = fw*.62-rt*.52+up*.78; S = (S/np.linalg.norm(S)).astype(np.float32)        # gunes arkadan, soldan

# ==== mesafe alanlari ====
def cap(p, a, b, ra, rb):
    a, b = f3(*a), f3(*b); d = b-a; q = p-a; t = np.clip(q@d/(d@d), 0, 1)
    return np.sqrt(((q-t[:, None]*d)**2).sum(1))-(ra+(rb-ra)*t)
def ell(p, m, r, ax=None):
    q = p-f3(*m)
    if ax is not None: q = q@ax
    r = f3(*r); k = np.sqrt(((q/r)**2).sum(1)); return (k-1)*k/np.maximum(np.sqrt(((q/r**2)**2).sum(1)), 1e-5)
def smin(a, b, k):
    h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def axes(upv, side=(1, 0, 0)):
    u = f3(*upv); u /= np.linalg.norm(u); s = f3(*side); s = s-u*(s@u); s /= np.linalg.norm(s); return np.stack([s, np.cross(u, s), u], 1)
crease = lambda x: 1-2*np.sqrt(np.abs(np.sin(x))+.02)      # keskin dipli kumas kivrimi

def monk(bow, ph, turn, arms):
    """Diz cokmus, basi one egik kisi: +y one, z yukari."""
    HC = f3(.02*turn, .33+.05*bow, 1.055-.07*bow); HA = axes((.12*turn, .80+.25*bow, .62-.35*bow))
    def robe(p):
        q = p.copy(); q[:, 0] = abs(q[:, 0]); x, y, z = p.T
        d = ell(p, (0, .02, .76), (.215, .165, .27), axes((0, .42, 1)))
        d = smin(d, cap(q, (0, .10, .945), (.150, .125, .925), .085, .078), .09)
        d = smin(d, ell(p, (0, -.15, .46), (.225, .205, .22)), .13)
        k = cap(q, (.09, -.10, .42), (.115, .06, .10), .155, .125); k = smin(k, cap(q, (.115, .04, .10), (.105, -.52, .08), .125, .115), .16)
        d = smin(d, k, .12)
        d = smin(d, ell(p, (0, -.30, .13), (.26, .36, .15)), .14)
        a = np.arctan2(x, y+.12); low = np.clip((.86-z)/.6, 0, 1)
        d -= low*(.017*crease(a*4.5+ph+.7*np.sin(z*5+ph))+.009*np.sin(a*13+z*6+ph))
        d -= .006*np.sin(z*30+x*14+ph)*np.exp(-((z-.62)/.16)**2)
        e, w = (.285, .29-.02*arms, .80), (.075, .47, .845)            # genis kollar
        s = smin(cap(q, (.175, .115, .90), e, .082, .088), cap(q, e, w, .088, .066+.012*arms), .05)
        s -= .008*np.sin((q[:, 1]*1.2+z-x*.5)*46+ph)
        d = smin(d, s, .035)
        h = ell(p, (0, .055, .985), (.135, .115, .060), axes((0, -.35, 1)))-.005*np.sin(np.arctan2(x, y-.05)*7+ph)   # yaka, sirta dusen kukuleta
        return np.maximum(smin(d, h, .03), .004-z)
    def skin(p):
        q = p.copy(); q[:, 0] = abs(q[:, 0])
        d = np.minimum(ell(p, HC, (.078, .092, .108), HA), cap(p, (0, .10, .98), HC, .055, .055))
        g = (p-HC)@HA; g[:, 0] = abs(g[:, 0]); d = np.minimum(d, ell(g, (.080, .005, -.015), (.012, .022, .032)))
        return np.minimum(d, np.minimum(cap(q, (.07, .47, .845), (.018, .55, .87), .034, .030), cap(q, (.018, .55, .87), (.016, .60, .90), .030, .020)))
    def hair(p):
        g = (p-HC)@HA; x, y, z = g.T; st = .0035*np.sin(np.arctan2(x, y+.02)*17+ph+3*np.sin(z*30))
        d = smin(ell(g, (0, -.012, .014), (.090, .102, .112)), ell(g, (0, -.055, -.055), (.076, .058, .070)), .05)
        return np.maximum(d-st, y*.8-.045+(-z-.02)*.35)
    return [robe, skin, hair], f3(0, .02, .52), .80

def christ():
    """Ayakta, yuzu +y yonunde; bir eli gogu gosterir, oteki ekmegin ustunde acik."""
    HC = f3(0, .035, 1.625)
    ER, HR_, EL, HL = (.335, .055, 1.165), (.355, .215, 1.43), (-.300, .115, 1.12), (-.150, .425, 1.155)
    def robe(p):
        q = p.copy(); q[:, 0] = abs(q[:, 0]); x, y, z = p.T
        d = ell(p, (0, 0, 1.23), (.185, .125, .235))
        d = smin(d, cap(q, (0, -.005, 1.405), (.165, -.005, 1.370), .070, .066), .08)
        d = smin(d, cap(p, (0, 0, 1.05), (0, 0, .30), .150, .235), .12)
        a = np.arctan2(x, y); d -= .0065*crease((x*1.0+(z-1.4)*.55)*13+.8*np.sin(x*7+z*4))*np.clip((1.44-z)*7, 0, 1)   # omuzdan caprazlama kivrimlar
        s = np.minimum(cap(p, (.178, 0, 1.365), ER, .072, .092), cap(p, (-.178, 0, 1.365), EL, .072, .092))
        s = np.minimum(s, np.minimum(cap(p, ER, (.350, .115, 1.262), .092, .088), cap(p, EL, (-.245, .230, 1.120), .092, .092)))
        s = np.minimum(s, np.minimum(cap(p, (.345, .05, 1.17), (.350, .03, 1.00), .072, .050), cap(p, (-.27, .15, 1.09), (-.26, .16, .94), .070, .052)))
        s -= .0035*np.sin((z*1.1+x*.9+y)*40); d = smin(d, s, .04)
        neck = ell(p, (0, .085, 1.455), (.068, .10, .105)); return np.maximum(d, -neck)
    def skin(p):
        g = p-HC; g[:, 0] = abs(g[:, 0])
        d = ell(g, (0, 0, .018), (.072, .088, .100)); d = smin(d, ell(g, (0, .028, -.065), (.046, .050, .056)), .05)
        d = smin(d, cap(g, (0, .084, .020), (0, .106, -.022), .008, .014), .014)                       # burun
        d = smin(d, cap(g, (.008, .080, .034), (.050, .066, .036), .008, .007), .014)                   # kas
        d = smin(d, ell(g, (0, .078, -.062), (.022, .012, .009)), .008); d = np.maximum(d, -ell(g, (.029, .088, .012), (.016, .012, .009)))
        d = smin(d, cap(p, (0, -.01, 1.38), (0, .015, 1.57), .056, .050), .03); d = np.minimum(d, ell(p, (0, .03, 1.36), (.12, .085, .10)))
        r = cap(p, ER, HR_, .044, .027); r = smin(r, ell(p, (.355, .232, 1.475), (.034, .020, .045)), .025)
        r = np.minimum(r, cap(p, (.338, .238, 1.505), (.330, .245, 1.605), .0125, .0100))               # yukari gosteren parmak
        for i in range(3): X = .352+.016*i; r = smin(r, np.minimum(cap(p, (X, .238, 1.505-.004*i), (X, .272, 1.525-.008*i), .012, .011), cap(p, (X, .272, 1.525-.008*i), (X, .270, 1.485-.004*i), .011, .010)), .006)
        r = smin(r, cap(p, (.330, .235, 1.455), (.336, .268, 1.492), .013, .011), .012)
        l = cap(p, EL, HL, .044, .028); l = smin(l, ell(p, (-.128, .468, 1.150), (.040, .046, .017)), .025)
        for i in range(4): t = -.45+.30*i; b = f3(-.140+.022*i, .505-.004*abs(i-1.5), 1.150); l = smin(l, cap(p, b, b+f3(.020*t+.012, .072-.008*abs(i-1.4), -.012), .0115, .0090), .008)
        l = smin(l, cap(p, (-.105, .455, 1.152), (-.058, .485, 1.150), .013, .010), .012)
        return np.minimum(d, np.minimum(r, l))
    def hair(p):
        g = p-HC; x, y, z = g.T; q = g.copy(); q[:, 0] = abs(q[:, 0]); st = .004*np.sin(np.arctan2(x, y+.02)*21+4*np.sin(z*16))
        d = ell(g, (0, -.018, .030), (.090, .100, .108)); d = smin(d, ell(q, (.070, -.022, -.085), (.036, .055, .110)), .04); d = smin(d, ell(g, (0, -.06, -.09), (.082, .045, .12)), .04)
        face = np.maximum(np.maximum(abs(x)-(.054-.25*np.maximum(z-.045, 0)), .02-y), z-.082+3*x*x); return np.maximum(d-st, -face)
    return [robe, skin, hair], f3(0, .06, 1.05), .86

TX, TY, TZ = 1.78, .80, .74
def table(p):
    x, y, z = p.T; fall = np.clip((TZ-.03-z)/.45, 0, 1)
    r = .016*fall*(np.sin(x*13+1.2*np.sin(x*3))+np.sin(y*14+1)+.6*np.sin((x+y)*27))+.05*fall
    q = np.stack([abs(x)-TX-r, abs(y)-TY-r, abs(z-TZ/2-.05)-(TZ/2-.05)], 1)+.035
    return (np.sqrt((np.maximum(q, 0)**2).sum(1))+np.minimum(q.max(1), 0)-.035)*.85
def bread(p):                                  # ikiye bolunmus ekmek
    o = f3(-.30, -.02, TZ); d = None
    for s, dx, dy, an in ((-1, -.17, .02, -.95), (1, .17, -.03, .95)):
        g = p-o-f3(dx, dy, .080); u, v = g[:, 0]*np.cos(an)+g[:, 1]*np.sin(an), -g[:, 0]*np.sin(an)+g[:, 1]*np.cos(an); g = np.stack([u, v, g[:, 2]], 1)
        e = ell(g, (0, 0, 0), (.20, .155, .105)); cut = -s*u-.045+.003*np.sin(v*38)+.003*np.sin(g[:, 2]*45+v*20)
        e = np.maximum(e, cut); d = e if d is None else np.minimum(d, e)
    return d*.8

# ==== isin yuruyusu ve golge haritasi ====
def march(fn, o, d, t0, t1, n=70, hit=.0014):
    t = t0.copy(); live = np.where(t1 > t0)[0]; ok = np.zeros(len(d), bool)
    for _ in range(n):
        if not len(live): break
        h = fn(o[live]+d[live]*t[live, None]); ok[live] = h < hit; t[live] += np.maximum(h*.85, hit*.5); live = live[(h >= hit) & (t[live] < t1[live])]
    return t, ok
def sphere(o, d, m, r):
    q = o-m; b = (q*d).sum(1); k = b*b-(q*q).sum(1)+r*r; s = np.sqrt(np.maximum(k, 0)); return np.where(k > 0, np.maximum(-b-s, 0), 1), np.where(k > 0, -b+s, 0)
class Obj:
    def __init__(s, parts, m, r, pos=(0, 0, 0), ang=0, k=1., mats=()):
        s.parts, s.m, s.r, s.pos, s.k, s.mats = parts, m, r, f3(*pos), k, mats; a = np.radians(ang); s.R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]], np.float32)
        s.fn = lambda p: np.min([f(p) for f in s.parts], 0)
        s.wm = s.R@(s.m*k)+s.pos
    def loc(s, p): return ((p-s.pos)@s.R)/s.k
IV = [(0, "#241a18"), (.18, "#5e4a3e"), (.42, "#a38a6c"), (.70, "#dcc598"), (1, "#fff3cc")]
GD = [(0, "#22140c"), (.18, "#5d3c1f"), (.42, "#a5743a"), (.70, "#dbad66"), (1, "#ffe7a6")]
GB = [(0, "#1a1b22"), (.18, "#454a56"), (.42, "#828583"), (.70, "#c3bd9f"), (1, "#fbf0c8")]
SK = [(0, "#25120c"), (.18, "#65391f"), (.42, "#ae744a"), (.70, "#e3ad78"), (1, "#ffe5b6")]
HB = [(0, "#0e0705"), (.3, "#3a2012"), (.65, "#81522b"), (1, "#d9a264")]
HD = [(0, "#0a0707"), (.3, "#251a16"), (.65, "#5a4334"), (1, "#a98a68")]
HG = [(0, "#2a1509"), (.3, "#7c4c1f"), (.65, "#cf9544"), (1, "#ffe08e")]
CL = [(0, "#38323a"), (.18, "#6f6a70"), (.42, "#b0a798"), (.70, "#e6d9ba"), (1, "#fffbe4")]
BR = [(0, "#2a1408"), (.25, "#7a4319"), (.55, "#c27f38"), (1, "#f8d488")]
B = [Obj([table], f3(0, 0, .37), 2.05, mats=(CL,)), Obj([bread], f3(-.30, -.02, TZ+.05), .50, mats=(BR,))]
# on iki kisi: iki on sol, iki on sag, dort arka, ikiser uclarda
rng = np.random.default_rng(4); e = TY-.40; X2 = TX-.40
SEAT = [(-1.42, -e-.80, 0), (-.68, -e-.83, -5), (.96, -e-.82, 5), (1.62, -e-.80, 0), (-1.50, e+.80, 180), (-.86, e+.82, 184), (.88, e+.82, 176), (1.54, e+.80, 180), (-X2-.82, .33, -90), (-X2-.80, -.36, -90), (X2+.82, .34, 90), (X2+.80, -.36, 90)]
for i, (x, y, a) in enumerate(SEAT):
    pr, m, r = monk((.55, .1, .8, .3, .5, .15, .75, .35, .7, .2, .4, .9)[i], rng.random()*6, rng.uniform(-1, 1), rng.random())
    B.append(Obj(pr, m, r, (x, y, 0), a+rng.uniform(-6, 6), rng.uniform(1.04, 1.12), ((IV, GB, GD, IV, GD, IV, GB, IV, GB, IV, IV, GD)[i], SK, (HB, HD, HB, HD, HD, HB, HB, HD, HB, HD, HB, HD)[i])))
pr, m, r = christ(); CR = Obj(pr, m, r, (0, e+.80, 0), 194, 1.36, (IV, SK, HG)); B.append(CR)
# gunesten bakan derinlik haritasi
sx = np.cross(up, S); sx /= np.linalg.norm(sx); sy = np.cross(S, sx); G, N = .017, 420
def smap(p): return (p@sx)/G+N/2, (p@sy)/G+N/2, p@S
smp = np.full((N, N), -99., np.float32)
for o in B:
    a, b, z = [float(v[0]) for v in smap(o.wm[None])]; r = o.r*o.k/G; i0, i1, j0, j1 = [int(np.clip(v, 0, N)) for v in (b-r, b+r+1, a-r, a+r+1)]
    J, I = np.meshgrid(np.arange(j0, j1), np.arange(i0, i1)); P0 = ((J.ravel()-N/2)*G)[:, None]*sx+((I.ravel()-N/2)*G)[:, None]*sy+S*8
    P0 = P0.astype(np.float32); D = np.broadcast_to(-S, P0.shape); lo, ld = o.loc(P0), (D@o.R)
    t0, t1 = sphere(lo, ld, o.m, o.r); t, ok = march(o.fn, lo, ld, t0, t1, 45, .004); v = np.where(ok, 8-t*o.k, -99).reshape(I.shape); smp[i0:i1, j0:j1] = np.maximum(smp[i0:i1, j0:j1], v)
def shade(p, bias=.035):
    a, b, z = smap(p); s = 0
    for dx in (-1.5, -.5, .5, 1.5):
        for dy in (-1.5, -.5, .5, 1.5):
            s = s+(smp[np.clip((b+dy+.5).astype(int), 0, N-1), np.clip((a+dx+.5).astype(int), 0, N-1)] < z+bias)
    return s/16
rw, rh = int(W*4/3*Q), int(H*4/3*Q); zb = np.full((rh, rw), 1e3, np.float32); img = np.zeros((rh, rw, 3)); alp = np.zeros((rh, rw)); K = rw/W
def render(o, alpha=None):
    q = proj(o.wm[None])[0]; dep = float((o.wm-cam)@fw); r = o.r*o.k*F/(dep-o.r*o.k*.7)
    x0, x1, y0, y1 = [int(np.clip(v*K, 0, l)) for v, l in ((q[0]-r, rw), (q[0]+r, rw), (q[1]-r, rh), (q[1]+r, rh))]
    X, Y = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1)); sx_, sy_ = (X.ravel()+.5)/K, (Y.ravel()+.5)/K
    D = (fw+((sx_-CX)/F)[:, None]*rt-((sy_-HZ)/F)[:, None]*up).astype(np.float32); ln = np.linalg.norm(D, axis=1); D /= ln[:, None]
    lo = np.broadcast_to(o.loc(cam[None]), D.shape); ld = D@o.R; t0, t1 = sphere(lo, ld, o.m, o.r); t, ok = march(o.fn, lo, ld, t0, t1, 90)
    k = np.where(ok)[0]; dz = t[k]*o.k; i, j = Y.ravel()[k], X.ravel()[k]; see = dz < zb[i, j]; k, dz, i, j = k[see], dz[see], i[see], j[see]
    P = lo[k]+ld[k]*t[k, None]; idn = np.argmin([f(P) for f in o.parts], 0); n = np.zeros_like(P)
    for v in np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], np.float32): n += v*o.fn(P+v*.0025)[:, None]
    n /= np.linalg.norm(n, axis=1, keepdims=True); ao = np.ones(len(P), np.float32)
    for h, w in ((.02, 6), (.06, 3.4), (.13, 1.5)): ao -= w*np.clip(h-o.fn(P+n*h), 0, .07)*.8
    ao = np.clip(ao, .15, 1); nw = n@o.R.T; pw = (P@o.R.T)*o.k+o.pos; sh = shade(pw+nw*.02)
    dif = np.clip(nw@S, 0, 1)*sh; fil = np.clip(nw@(-fw*.62-rt*.45+up*.55), 0, 1); rim = np.clip(1+(nw*D[k]).sum(1), 0, 1)**3*np.clip(nw[:, 2]*.6+.6, 0, 1)*sh
    v = dif*.62+ao*(.12+.40*fil+.06*nw[:, 2])+rim*.22
    if o is not B[0]: v *= np.clip(.62+pw[:, 2]*.55, .4, 1)                                   # yere dogru koyulur
    if o is CR: v = np.where(idn == 1, v*1.35+.12, v*1.22+.09)                                 # yuz ve giysi aydinlik
    col = np.zeros((len(P), 3))
    for u, st in enumerate(o.mats): w = idn == u; col[w] = c.ramp(np.clip(v[w], 0, 1), st)
    if o is B[0]:                                                                             # utu izleri
        g = np.zeros(len(P))
        for s in (-1.2, -.6, 0, .6, 1.2): g += np.clip(1-abs(P[:, 0]-s)/.012, 0, 1)-.6*np.clip(1-abs(P[:, 0]-s-.02)/.014, 0, 1)
        for s in (-.27, .27): g += np.clip(1-abs(P[:, 1]-s)/.014, 0, 1)-.6*np.clip(1-abs(P[:, 1]-s-.025)/.016, 0, 1)
        col *= (1-.13*g*(n[:, 2] > .8))[:, None]
    if o is B[1]:                                                                             # ekmegin beyaz ici
        cut = np.clip((np.maximum(n@f3(.582, -.813, 0), n@f3(-.582, -.813, 0))-.72)*8, 0, 1); col = col*(1-cut[:, None])+c.ramp(np.clip(v*1.1+.30, 0, 1), [(0, "#7a5532"), (.45, "#cfa971"), (.75, "#ecd2a0"), (1, "#fff0cc")])*cut[:, None]
    if o is CR:                                                                               # goz, dudak
        g = P-f3(0, .035, 1.625); ax = abs(g[:, 0]); y = g[:, 2]; fr = (idn == 1)*(g[:, 1] > .03)
        ey = fr*np.exp(-((ax-.030)/.014)**2-((y-.010+6*(ax-.030)**2)/.0065)**2); br = fr*np.exp(-((ax-.031)/.020)**2-((y-.036)/.006)**2)*.6; lp = fr*np.exp(-(ax/.020)**2-((y+.058)/.007)**2)*.6
        for q_, cl in ((ey*.85, "#2a1610"), (br, "#7a4a20"), (lp, "#a04a34")): col = col*(1-q_[:, None])+c.ramp(np.zeros(1), [(0, cl), (1, cl)])*q_[:, None]
    zb[i, j] = dz; img[i, j] = col; alp[i, j] = 1
    if alpha is not None: alp[i, j] = alpha(pw)

# ==== gok, deniz, kiyilar ====
SUN = proj([CR.wm])[0][0]+4
r = np.hypot((c.X-SUN)*.62, (c.Y-HZ)*1.15)
sky = c.ramp(r/120, [(0, "#fffbe0"), (.10, "#ffefb0"), (.30, "#f5cf7c"), (.52, "#cfa873"), (.75, "#8d8a86"), (1, "#56697e")]); c.px[:] = sky
for cy, th, a in ((58, 4, .55), (44, 5, .45), (27, 6, .35)):
    n1 = c.noise(2.2, 16); m = np.clip((n1-.5)*5, 0, 1)*np.exp(-((c.Y-cy)/th)**2); c.fill(m, "#fff0c0", a); c.fill(c.shift(m, 0, 2), "#9b7a62", a*.5)
sea = c.ramp((c.Y-HZ)/88, [(0, "#f6dc98"), (.10, "#c9b88c"), (.35, "#7f9791"), (.7, "#4d6f7a"), (1, "#335260")]); c.fill((c.Y >= HZ).astype(float), sea)
gl = np.exp(-((c.X-SUN)/(16+(c.Y-HZ)*.75))**2)*(c.Y >= HZ); c.fill(gl*np.clip(1.15-(c.Y-HZ)/80, 0, 1), "#ffe9a8", .70)
c.fill((c.Y > HZ+1)*np.clip((c.noise(.45, 9)-.56)*7, 0, 1), "#fff0bd", .40); c.fill((c.Y > HZ+3)*np.clip((c.noise(.5, 8)-.58)*7, 0, 1), "#2f5260", .30)
def land(top, base, st, rough, haze):
    m = c.poly(list(curve(top))+[(top[-1][0], base), (top[0][0], base)]); z = c.noise(4, 2.6)*9*rough+c.noise(1.6, 1.4)*3*rough; v = np.clip(c.light(z, (.55 if top[0][0] < 100 else -.55, -.6, .5))*.8+.12, 0, 1)
    c.fill(c.shift(m, 0, 0)*0+c.blur(c.poly([(x, base+(base-y)*.55) for x, y in curve(top)]+[(top[-1][0], base), (top[0][0], base)]), .7)*(c.Y > base), "#5a5a52", .45)
    c.fill(m, c.ramp(v, st)); c.fill(m, "#f0cd8c", haze)
RK = [(0, "#46301f"), (.4, "#8c6238"), (.7, "#cc9a58"), (1, "#f8d994")]
land([(-6, 66), (14, 64), (34, 69), (58, 73), (84, 77), (100, 79.6)], 80, RK, .3, .62)
land([(296, 60), (274, 61), (250, 67), (226, 71), (206, 76), (190, 79.6)], 80, RK, .3, .58)
land([(-6, 77), (8, 74), (20, 77), (30, 82), (46, 85), (60, 90)], 91, RK, .9, .18)
land([(296, 80), (282, 78), (270, 82), (256, 85), (242, 91)], 92, RK, .9, .15)
def boat(x, y, k, s, man=True):
    T = lambda q: [(x+a*k*s, y+b*k) for a, b in q]; c.fill(c.blur(c.poly(T([(-26, 4), (24, 4), (20, 12), (-16, 13)])), .7), "#2c3f40", .55)
    rim = [(-31, -10), (-22, -6), (-6, -3.6), (10, -3.6), (22, -5.5), (30, -8.5)]; far = [(30, -8.5), (20, -8.6), (4, -8.2), (-14, -8.6), (-31, -10)]
    c.solid(c.poly(T(list(curve(rim))+list(curve([(30, -8.5), (28, 0), (23, 5), (8, 6.4), (-10, 6), (-21, 4), (-28, -3), (-31, -10)])))), [(0, "#21140d"), (.5, "#6b4527"), (1, "#c98f50")], (.2, -.8, .4), 7*k)
    c.fill(c.poly(T(list(curve(rim))+list(curve(far)))), "#2a1a14"); c.fill(c.stroke(T(far), 1.4*k), "#c39a66"); c.fill(c.stroke(T(rim), 2.0*k), "#f4d798")
boat(79, 103, .42, 1); boat(228, 113, .52, -1); boat(112, 88, .20, -1)

# ==== saydam on iki yuzlunun arkadaki alti penceresi ====
ph = (1+5**.5)/2; V = [f3(a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]
for a in (-1/ph, 1/ph):
    for b in (-ph, ph): V += [f3(0, a, b), f3(a, b, 0), f3(b, 0, a)]
V = np.array(V)/3**.5; NR = []
for s in (-1, 1):
    for t in (-1, 1):
        for v in ((0, s, t*ph), (s, t*ph, 0), (s*ph, 0, t), (0, s*ph, t), (s, 0, t*ph), (s*ph, t, 0)):
            d = V@np.array(v); 
            if (d > d.max()-1e-3).sum() == 5: NR.append(np.array(v)/np.linalg.norm(v))
NR = np.array(NR); n0 = NR[0]; fc = V[np.argsort(-(V@n0))[:5]]; u0 = fc[0]-n0*(fc[0]@n0); u0 /= np.linalg.norm(u0)
M = np.stack([np.cross(n0, u0), n0, u0]); V, NR = V@M.T, NR@M.T                  # bir yuz geriye bakar, kosesi yukarida
RD, CD = 3.95, np.array([.05, .45, 2.35])
for nn in sorted(NR[NR[:, 1] > .1], key=lambda v: v[1]):
    fc = V[np.argsort(-(V@nn))[:5]]; m = fc.mean(0); a = np.cross(nn, fc[0]-m); a /= np.linalg.norm(a); b = np.cross(a, nn); fc = fc[np.argsort(np.arctan2((fc-m)@a, (fc-m)@b))]
    P3 = lambda k, d=0.: [tuple(v) for v in proj((m+(fc-m)*k-nn*d)*RD+CD)]
    o0, o1, o2 = c.poly(P3(1)), c.poly(P3(.915)), c.poly(P3(.885, -.035)); lit = .5+.5*float(-nn[2]*.3-nn[0]*.55)
    c.fill(o1, "#e6ecdf", .05+.10*lit)                                                      # cam
    st = [(0, "#4a3426"), (.5, "#93704a"), (1, "#d9b67c")]
    ring = np.clip(o0-o1, 0, 1); c.fill(ring, c.ramp(np.clip(lit*.75+.1+.25*np.exp(-r/50), 0, 1), st), .93)
    for i in range(5):                                                                      # pervazin ic kalinligi
        p, q, p2, q2 = P3(.915)[i], P3(.915)[(i+1) % 5], P3(.885, -.035)[i], P3(.885, -.035)[(i+1) % 5]; hi = q[1]-p[1] < 0
        c.fill(c.poly([p, q, q2, p2]), "#f3d79a" if (p[1]+q[1])/2 > np.mean([w[1] for w in P3(.915)]) else "#59412f", .9)
    for i in range(5): c.fill(c.stroke([P3(1)[i], P3(1)[(i+1) % 5]], .5), "#3a281d", .8)

# ==== gogu kaplayan saydam govde ve kollar ====
def big(p):
    q = p.copy(); q[:, 0] = abs(q[:, 0])
    d = ell(q, (0, 0, -.27), (.175, .115, .26)); d = smin(d, ell(q, (.085, .085, -.17), (.095, .050, .078)), .045)
    d = smin(d, ell(q, (.120, -.01, -.24), (.070, .080, .15)), .05); d = smin(d, cap(q, (0, -.01, .035), (.175, .0, -.035), .055, .050), .07)
    d = smin(d, cap(q, (.02, .075, -.045), (.18, .045, -.020), .013, .015), .03); d = smin(d, ell(q, (0, .0, -.55), (.135, .092, .18)), .09)
    for z in (-.36, -.44, -.52): d = smin(d, ell(q, (.035, .088, z), (.032, .020, .032)), .025)
    A, E, R_ = (.215, .0, -.055), (.505, .03, -.010), (.765, .085, -.090)
    d = smin(d, ell(q, (.215, .0, -.050), (.072, .068, .068)), .05); d = smin(d, cap(q, A, E, .056, .040), .05)
    ua = axes(np.subtract(E, A)); d = smin(d, ell(q, (.345, .030, -.020), (.042, .040, .095), ua), .03); d = smin(d, ell(q, (.330, .005, -.065), (.040, .036, .10), ua), .03)
    d = smin(d, cap(q, E, R_, .042, .025), .035); d = smin(d, ell(q, (.590, .050, -.038), (.040, .042, .085), axes(np.subtract(R_, E))), .03)
    d = smin(d, ell(q, (.810, .098, -.106), (.050, .022, .040), axes((-.2, 0, 1), (1, .3, -.3))), .03)
    for i in range(4):
        b = f3(.845+.004*(i == 1), .108, -.080-.021*i); g = f3(.048-.008*abs(i-1.2), .020, -.030-.006*i); d = smin(d, np.minimum(cap(q, b, b+g, .0125, .0115), cap(q, b+g, b+g*1.7+f3(-.012, .012, -.012), .0115, .0085)), .008)
    d = smin(d, np.minimum(cap(q, (.785, .100, -.085), (.832, .130, -.050), .0145, .0120), cap(q, (.832, .130, -.050), (.870, .140, -.055), .012, .009)), .014)
    return smin(d, cap(q, (0, .0, .0), (0, .03, .16), .062, .058), .05)
ya, el = np.radians(-14), np.radians(-9); bf = f3(np.sin(ya)*np.cos(el), -np.cos(ya)*np.cos(el), -np.sin(el)); br_ = np.cross(bf, f3(0, 0, 1)); br_ /= np.linalg.norm(br_); bd = np.cross(bf, br_); sc = 137.
X, Y = np.meshgrid(np.arange(rw), np.arange(int(130*K))); bx, by = (X.ravel()+.5)/K, (Y.ravel()+.5)/K
O = (((bx-SUN+5)/sc)[:, None]*br_+((by-25)/sc)[:, None]*bd-bf*2).astype(np.float32); D = np.broadcast_to(bf, O.shape).astype(np.float32); t, ok = march(big, O, D, np.full(len(O), .9, np.float32), np.full(len(O), 3., np.float32), 70)
P = O[ok]+D[ok]*t[ok, None]; n = np.zeros_like(P)
for v in np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], np.float32): n += v*big(P+v*.003)[:, None]
n /= np.linalg.norm(n, axis=1, keepdims=True); l = -br_*.45-bd*.55-bf*.55; l /= np.linalg.norm(l); v = np.clip(n@l, 0, 1)*.80+.16+.14*np.clip(1+n@bf, 0, 1)
gi = np.zeros((len(O), 3)); gi[ok] = c.ramp(np.clip(v, 0, 1), [(0, "#5b3520"), (.3, "#97633a"), (.6, "#d9a067"), (.85, "#f8d49a"), (1, "#fff0c4")]); ga = ok.astype(float)
def upsc(g, h): return np.asarray(Image.fromarray(g.astype(np.float32)).resize((c.W, h*SS), Image.BILINEAR), float)
a = np.zeros((c.H, c.W)); a[:130*SS] = upsc(ga.reshape(X.shape), 130); I = np.zeros((c.H, c.W, 3)); I[:130*SS] = np.stack([upsc(gi[:, i].reshape(X.shape), 130) for i in range(3)], -1); I /= np.maximum(a, .02)[..., None]
c.fill(a*np.clip((112-c.Y)/45, 0, 1), np.clip(I, 0, 1), .74)

# ==== zemin ====
D = np.maximum(c.Y-HZ, .5); dep = F*CZ/D; lat = (c.X-CX)*dep/F; gx = cam[0]+fw[0]*dep+rt[0]*lat; gy = cam[1]+fw[1]*dep+rt[1]*lat
EDGE = 2.15; m = np.clip((EDGE-gy)*30, 0, 1)*(c.Y > HZ+5)
gp = np.stack([gx, gy, np.zeros_like(gx)], -1).reshape(-1, 3).astype(np.float32); s = np.ones(c.H*c.W); k = m.ravel() > 0; s[k] = shade(gp[k], .03); s = gaussian_filter(s.reshape(c.H, c.W), 2)
occ = np.zeros_like(gx)
for o in B[2:]: occ = np.maximum(occ, np.exp(-((gx-o.wm[0])**2+(gy-o.wm[1])**2)/.42**2))
occ = np.maximum(occ, np.clip(1.25-np.hypot(np.maximum(abs(gx)-TX, 0), np.maximum(abs(gy)-TY, 0))/.5, 0, 1))
v = .14+.46*s*(1-.35*occ)-.10*occ-.10*np.clip((c.Y-170)/50, 0, 1)+.10*(c.noise(1.2, 6)-.5)+.12*np.exp(-((gx+.2)**2+(gy-2)**2)/3)
c.fill(m, c.ramp(np.clip(v, 0, 1), [(0, "#1c120d"), (.25, "#4a3122"), (.55, "#8f6740"), (.8, "#c79a5f"), (1, "#f0cd8a")]))
c.fill(np.clip(1-abs(gy-EDGE)/.05, 0, 1)*(c.Y > HZ+5), "#fbdf9e", .8)
for o in B: render(o, (lambda p: np.clip(.84+(p[:, 2]-1.15)*.4, .84, .98)) if o is CR else None)
a = upsc(alp, H); I = np.stack([upsc(img[..., i]*alp, H) for i in range(3)], -1)/np.maximum(a, .02)[..., None]; c.fill(np.clip(a, 0, 1), np.clip(I, 0, 1))

# ==== sarap kadehi: yarisi dolu duz bardak ====
g = f3(.24, -.02, TZ); (bx, by), (tx, ty) = proj([g, g+f3(0, 0, .32)]); w0, w1 = 4.6, 5.8; ym = by-(by-ty)*.52; wm = 5.2
sd = proj([g+f3(-S[0], -S[1], 0)*(.32/S[2])])[0]
c.mul(c.blur(c.poly([(bx-w0, by), (bx+w0, by+.5), (sd[0]+w1, sd[1]), (sd[0]-w1, sd[1]+1)]), .6), .72); c.fill(c.blur(c.ellipse((bx+sd[0])/2, (by+sd[1])/2, 3, 1.6), .7), "#d2503a", .6)
c.fill(c.poly([(tx-w1, ty), (tx+w1, ty), (bx+w0, by), (bx-w0, by)]), "#f4efd8", .30)
wn = np.maximum(c.poly([(bx-wm, ym), (bx+wm, ym), (bx+w0-.5, by-1.4), (bx-w0+.5, by-1.4)]), c.ellipse(bx, by-1.4, w0-.5, 1.5)); c.fill(wn, c.ramp((c.X-bx+5)/10, [(0, "#d8283a"), (.3, "#a00c22"), (.75, "#7a0618"), (1, "#c01c30")]))
c.fill(c.ellipse(bx, ym, wm, 1.5), "#e0405a"); c.fill(c.stroke([(tx-w1, ty), (bx-w0, by)], .5), "#fffbe0", .85); c.fill(c.stroke([(tx+w1, ty), (bx+w0, by)], .5), "#fffbe0", .6)
c.fill(np.clip(c.ellipse(tx, ty, w1, 1.8)-c.ellipse(tx, ty, w1-.6, 1.3), 0, 1), "#fffdea", .95); c.fill(c.stroke([(bx-w0, by), (bx, by+1.4), (bx+w0, by)], .6), "#fff3cf", .8); c.fill(c.stroke([(tx-2.9, ty+3), (bx-2.4, by-3)], .7), "#fffbe6", .7)
c.save("supper", colors=208)
