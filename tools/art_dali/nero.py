"""Dematerialization Near the Nose of Nero (1947) uzerine: kemerin altinda parcalanan Nero bustu, acik kup ve nar."""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates, zoom
from kit import Canvas, SS, STEP, curve, rgb
c = Canvas(204, 288, seed=9); RS = 8/3; HZ, F, CX, G = 228., 268., 104., -1.0
L = np.array([-.62, .60, -.50]); L /= np.linalg.norm(L); rng = np.random.default_rng(4)
# kamera baslangicta, +z ileri, +y yukari; ufuk ekranda HZ satirinda

# ---- uzaklik fonksiyonlari ----
ln = lambda p: np.sqrt((p*p).sum(-1))
def ell(p, o, r):
    r = np.array(r); q = p-np.array(o); a = ln(q/r); return a*(a-1)/np.maximum(ln(q/(r*r)), 1e-6)
def cap(p, a, b, r1, r2=None):
    a, b = np.array(a, float), np.array(b, float); r2 = r1 if r2 is None else r2; d = b-a; t = np.clip((p-a)@d/(d@d), 0, 1); return ln(p-a-t[:, None]*d)-(r1+(r2-r1)*t)
def box(p, h, r=.02):
    q = abs(p)-np.array(h)+r; return ln(np.maximum(q, 0))+np.minimum(q.max(-1), 0)-r
def su(a, b, k): h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k/4
def ss(a, b, k): return -su(-a, b, k)
def rot(yaw=0, pitch=0, roll=0):
    a, b, g = np.radians([yaw, pitch, roll]); s, k = np.sin, np.cos
    return np.array([[k(a), 0, s(a)], [0, 1, 0], [-s(a), 0, k(a)]])@np.array([[1, 0, 0], [0, k(b), -s(b)], [0, s(b), k(b)]])@np.array([[k(g), -s(g), 0], [s(g), k(g), 0], [0, 0, 1]])
VOL = gaussian_filter(rng.random((40, 40, 40)), 1, mode="wrap"); VOL = (VOL-VOL.mean())/VOL.std()
noise = lambda p, f: map_coordinates(VOL, (p*f).T % 40, order=1, mode="grid-wrap")

# ---- Nero: yuz -z yonune bakar, cene -.9, tepe 1.2 ----
LEAF = []
for i in range(11):
    for s in (-1, 1):
        t = .10+i*.27; u = np.array([s*np.sin(t)*.80, .56+.20*np.cos(t)-.02*i, -np.cos(t)*.99+.08]); v = np.array([-s*np.cos(t), .75*(1 if i % 2 else -.35), -np.sin(t)]); LEAF.append((u*[1, 1, 1], v/np.linalg.norm(v)))
LOCK = [(x, .50-.10*abs(x)-.035*(i % 2), -.86+.62*x*x) for i, x in enumerate(np.linspace(-.52, .52, 8))]
def head(p):
    m = p.copy(); m[:, 0] = abs(m[:, 0])   # yuz simetrik
    d = ell(p, (0, .38, .10), (.71, .80, .92)); d = su(d, ell(p, (0, -.20, -.22), (.58, .74, .64)), .2); d = su(d, ell(p, (0, -.60, -.26), (.50, .37, .50)), .2)
    d = su(d, ell(p, (0, -.80, -.63), (.19, .15, .17)), .16); d = su(d, ell(m, (.33, -.34, -.55), (.21, .24, .22)), .16)
    d = su(d, ell(p, (0, -.86, -.25), (.40, .17, .38)), .14)     # gidi
    neck = cap(p, (0, -.75, .20), (0, -1.75, .22), .47, .56)
    chest = ell(p, (0, -2.25, .22), (1.42, .78, .66)); body = su(neck, chest, .40); d = su(d, body, .14)
    d = ss(d, ell(m, (.28, .055, -.95), (.21, .115, .17)), .13)
    d = su(d, cap(m, (.10, .205, -.83), (.44, .20, -.66), .075, .06), .10)   # kas
    d = su(d, ell(m, (.265, .04, -.665), (.155, .125, .14)), .02)          # goz
    lid = np.maximum(ell(m, (.265, .045, -.665), (.18, .15, .165)), .075-(m[:, 1])-.10*m[:, 0]+.0); low = np.maximum(ell(m, (.265, .035, -.665), (.175, .145, .157)), m[:, 1]+.035)
    d = su(d, np.minimum(lid, low), .02)
    d = su(d, cap(p, (0, .17, -.84), (0, -.17, -1.10), .075, .10), .09); d = su(d, ell(p, (0, -.19, -1.09), (.11, .10, .11)), .05); d = su(d, ell(m, (.10, -.215, -.97), (.075, .07, .10)), .04)
    d = ss(d, ell(m, (.055, -.285, -1.03), (.033, .03, .05)), .02)
    d = su(d, ell(p, (0, -.48, -.76), (.27, .16, .14)), .1)
    d = su(d, ell(m, (.07, -.435, -.885), (.12, .045, .06)), .035); d = su(d, ell(p, (0, -.535, -.875), (.15, .05, .06)), .035)
    d = ss(d, cap(m, (0, -.487, -.955), (.215, -.495, -.835), .013), .02)
    ear = ss(ell(m, (.70, .02, .06), (.075, .22, .14)), ell(m, (.79, .04, .03), (.05, .13, .075)), .04); d = su(d, ear, .04)
    # sac: tutam tutam dalga
    a = np.arctan2(p[:, 0], -p[:, 2]+.1); w = .030*np.sin(a*15+3*np.sin(p[:, 1]*7))*np.cos(p[:, 1]*12+1.5*np.sin(a*5))+.018*np.sin(a*31+p[:, 1]*14)
    line = np.maximum(.42-p[:, 1]-.0*a, 0)-np.maximum(p[:, 2]+.02, 0)*1.6   # alin cizgisi, kulak arkasi
    h = np.maximum(ell(p, (0, .36, .14), (.77, .88, .96))-w, line-.03); h = np.maximum(h, -.62-p[:, 1])
    h = np.minimum(h, ell(m, (.62, .10, -.24), (.10, .34, .13))-w*.8)
    for i, (x, y, z) in enumerate(LOCK): h = su(h, cap(p, (x-.05, y+.13, z+.04), (x+.05, y-.05, z-.03), .09, .035), .025)
    d = su(d, h, .02)
    for o, v in LEAF:
        q = p-o; near = (q*q).sum(-1) < .36
        if near.any():
            t = q[near]@v; e = np.sqrt(np.maximum((q[near]**2).sum(-1)-t*t, 0)); rad = o/np.linalg.norm(o*[1, 0, 1]+1e-6)*[1, 0, 1]; s = q[near]@rad
            side = np.sqrt(np.maximum(e*e-s*s, 0)); k = np.sqrt((t/.21)**2+(side/.075)**2+((s-.03)/.045)**2); d[near] = np.minimum(d[near], np.maximum((k-1)*.045, -.02))
    return np.maximum(d, -(p[:, 1]+2.28+.25*p[:, 0]**2*0))

HS, HO, HR = .76, np.array([-.06, 3.36, 9.2]), rot(-33, -3, 3)
# parcalar: kesme fonksiyonu (icerisi eksi) ve kayma, hep bas ekseninde
cutT = lambda p: p[:, 1]*.96+p[:, 2]*.10+p[:, 0]*.16-.86
cutB = lambda p: p[:, 2]*.93-p[:, 1]*.18-.20
cutN = lambda p: p[:, 1]+.30*p[:, 0]+1.17
nose = lambda p: np.maximum(np.maximum(abs(p[:, 0])-.185, abs(p[:, 1]+.09)-.225), p[:, 2]+.79)
cheek = lambda p: np.maximum.reduce([.24-p[:, 0]*.0-p[:, 0]*1., p[:, 1]+.17+.25*p[:, 0], -.92-p[:, 1], p[:, 2]+.05])
half = lambda p: p[:, 0]*.98-.18*p[:, 1]-.62
PARTS = [(lambda p: np.maximum.reduce([cutT(p), cutB(p), -cutN(p), -nose(p), -cheek(p)]), (0, 0, 0), (0, 0, 0), (0, -.1, -.3), 1.25),
         (lambda p: np.maximum(-cutT(p), cutB(p)), (.03, .32, -.02), (0, 4, -7), (0, 1.0, -.2), .95),
         (lambda p: np.maximum(-cutB(p), -cutN(p)), (-.05, .10, .36), (0, 6, 0), (0, .2, .6), 1.35),
         (nose, (.10, .05, -.60), (-8, 0, 9), (0, -.1, -.95), .42),
         (cheek, (.24, -.30, -.10), (4, 0, 14), (.45, -.5, -.5), .72),
         (lambda p: np.maximum(cutN(p), half(p)), (-.10, -.26, 0), (0, 0, 3), (-.4, -1.8, .2), 1.35),
         (lambda p: np.maximum(cutN(p), -half(p)), (.24, -.42, -.05), (0, 0, -9), (.6, -1.7, .2), 1.15)]
OBJ = []   # (merkez, yaricap, uzaklik fn(dunya), malzeme, yerel donusum)
def add(cen, rad, fn, mat, loc): OBJ.append((np.array(cen, float), rad, fn, mat, loc))
def addpart(cut, off, r, bc, br):
    R = rot(*r); o = np.array(off); b = np.array(bc)
    loc = lambda x: ((x-HO)@HR/HS-o-b)@R+b
    add(HO+HR@((b+o)*HS), br*HS, lambda x: np.maximum(head(q := loc(x)), cut(q))*HS, "marble", loc)
for q in PARTS: addpart(*q)

# ---- kemer: iki ayak, birbirinden ayrilmis kemer taslari ----
AO, AR = np.array([.22, 0, 10.6]), rot(24); ay, rm, da = 3.75, 2.32, np.pi/9; al = lambda x: (x-AO)@AR
rise = np.array([0, .05, .16, .30, .62, .34, .20, .04, 0]); tilt = np.radians([0, 2, -4, 5, 0, -6, 4, -2, 0]); push = np.array([0, .02, -.08, .10, -.05, -.14, .06, 0, 0])
def vous(x):
    p = al(x); a = np.arctan2(p[:, 1]-ay, p[:, 0]); i = np.clip(np.floor(a/da), 0, 8).astype(int); i = np.where((a < -np.pi/2), 8, i); best = np.full(len(p), 9.)
    for k in (-1, 0, 1):
        j = np.clip(i+k, 0, 8); m = (j+.5)*da; r = rm+rise[j]; q = np.stack([p[:, 0]-r*np.cos(m), p[:, 1]-ay-r*np.sin(m), p[:, 2]-push[j]], -1); t = m+tilt[j]
        u, v = q[:, 0]*np.cos(t)+q[:, 1]*np.sin(t), -q[:, 0]*np.sin(t)+q[:, 1]*np.cos(t); w = (rm+u)*np.tan(da/2)-.035
        e = np.stack([abs(u)-.42, (abs(v)-w)*.98, abs(q[:, 2])-.52+.05*(u < .20)+.03*(abs(u) < -1)], -1)+.03; best = np.minimum(best, ln(np.maximum(e, 0))+np.minimum(e.max(-1), 0)-.03)
    return best
add(AO+AR@np.array([0, ay+1.3, 0]), 3.35, vous, "stone", al)
def pier(s):
    ys = [(-.42, .55, 0), (.75, .55, 0), (1.92, .55, 0), (3.04, .50, .0)]
    def f(x):
        p = al(x); d = np.full(len(p), 9.)
        for i, (y, h, _) in enumerate(ys): d = np.minimum(d, box(p-[s*(rm+.03*(i % 2)), y, .04*(i % 2)], (.43, h, .50), .03))
        d = np.minimum(d, box(p-[s*rm, -.9, 0], (.56, .14, .62), .03)); return np.minimum(d, box(p-[s*rm, 3.64, 0], (.56, .065, .62), .03))
    return f
for s in (-1, 1): add(AO+AR@np.array([s*rm, 1.35, 0]), 2.6, pier(s), "stone", al)
# alinlik: ikiye bolunmus, havada
def pedim(s):
    o = AO+AR@np.array([s*.24, 7.12+(.10 if s > 0 else -.02), -.1]); R = AR@rot(0, 0, -5 if s > 0 else 4); loc = lambda x: (x-o)@R
    def f(x):
        p = loc(x); t = p[:, 1]*.94+abs(p[:, 0])*.342; tri = np.maximum(t-.96, -p[:, 1]); e = lambda a, z: np.maximum(a, abs(p[:, 2])-z)
        d = e(tri, .40); d = np.minimum(d, e(np.maximum(abs(t-.90)-.075, -p[:, 1]), .56)); d = np.minimum(d, e(np.maximum(abs(p[:, 1]-.07)-.085, abs(p[:, 0])-2.72), .56))
        return np.maximum(d, .03-s*p[:, 0]+s*.07*np.sin(p[:, 1]*9)+.12*s*p[:, 1])*.9
    add(o+R@np.array([s*1.3, .4, 0]), 1.62, f, "stone", loc)
for s in (-1, 1): pedim(s)

# ---- kup: sekize bolunmus, onu oyuk, icinde nar ----
KO, KR, KH = np.array([-.50, -.03, 7.2]), rot(-24, 15, -5), .55; kl = lambda x: (x-KO)@KR; NC = np.array([0, 0, -.24])
def cube(x):
    p = kl(x); s = np.where(p >= 0, 1., -1.); gap = np.array([.10, .10, .13]); q = p-s*gap
    d = np.maximum(box(q, (KH,)*3, .015), (-(q*s)).max(-1)); return np.maximum(d, .455-ln(q-NC))*.95
add(KO, 1.32, cube, "grey", kl)
nR = .345; ND = np.array([.18, .22, -1.]); ND /= np.linalg.norm(ND)
e1 = np.cross(ND, [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(e1, ND); SEED = []
for i in range(1, 80):
    r, a = .292*np.sqrt(i/80), i*2.39996; k = (a/(2*np.pi/6)) % 1
    if .10 < k < .90 and r > .05: SEED.append(e1*r*np.cos(a)+e2*r*np.sin(a)+ND*.112)
SEED = np.array(SEED)
def seeds(p, S, r): return np.min([ln((p-o)) for o in S], 0)-r
def fruit(x):
    p = kl(x)-NC; d = np.maximum(ln(p)-nR, p@ND-.10); return np.minimum(d, seeds(p, SEED, .027))
add(KO+KR@NC, .42, fruit, "fruit", lambda x: kl(x)-NC)
# kopan kabuk parcasi, tacli
PO, PR = np.array([.72, -.08, 6.5]), rot(35, 25, -38); pl = lambda x: (x-PO)@PR
def peel(x):
    p = pl(x); d = np.maximum(ln(p)-nR, -p[:, 1]-.02); a = np.arctan2(p[:, 2], p[:, 0]); r = np.hypot(p[:, 0], p[:, 2]); y = p[:, 1]
    top = .56-.10*abs(np.sin(a*3)); cr = np.maximum(abs(r-.055-(y-.34)*.42)-.018, np.maximum(y-top, .30-y))*.7; d = su(d, cr, .05); return np.minimum(d, seeds(p, PS, .032))
PS = np.array([(r*np.cos(a), -.035, r*np.sin(a)) for i in range(1, 66) for r, a in [(.29*np.sqrt(i/66), i*2.4)] if .12 < (a/(np.pi/3)) % 1 < .88])
add(PO+PR@np.array([0, .2, 0]), .50, peel, "peel", pl)
FS = np.array([.24, .10, 0])+np.array([(.02, .16, 6.4), (.16, .27, 6.6), (-.10, -.02, 6.2), (.10, -.30, 6.4), (-.02, -.44, 6.3), (.30, .34, 6.5), (.52, .46, 6.7), (-.20, -.62, 6.3), (.22, .02, 6.3)])
add(FS.mean(0), .85, lambda x: seeds(x, FS, .036), "seed", lambda x: x)

# ---- murekkep hokkalari ----
def well(o, R, k):
    o = np.array(o, float); loc = lambda x: ((x-o)@R)/k
    def f(x):
        p = loc(x); r, y = np.hypot(p[:, 0], p[:, 2]), p[:, 1]; w = np.interp(y, [-.5, -.42, .10, .28, .36, .46, .5], [.60, .62, .44, .25, .24, .33, .31])
        d = np.maximum((r-w)*.85, abs(y)-.5); d = np.maximum(d, -np.maximum(r-.20, .24-y)); return d*k*.9
    add(o, .82*k, f, "ink", loc)
well((1.42, -.52, 6.3), rot(0, -40, -16), .36); well((1.40, 1.75, 7.9), rot(0, -52, 20), .36)

# ---- sahne: isin yurutme ----
def smap(x, skip=()):
    d = np.full(len(x), 1e3)
    for i, (o, r, f, *_ ) in enumerate(OBJ):
        if i in skip: continue
        b = ln(x-o)-r; far = b > .25; d = np.where(far, np.minimum(d, b), d); n = np.where(~far & (b < d+.3))[0]
        if len(n): d[n] = np.minimum(d[n], f(x[n]))
    return d
def shadow(x, n, steps=34, k=11):
    s = np.ones(len(x)); t = np.full(len(x), .05); on = np.arange(len(x)); o = x+n*.02
    for _ in range(steps):
        d = smap(o[on]+L*t[on, None]); s[on] = np.minimum(s[on], np.clip(k*d/t[on]+.0, 0, 1)); t[on] += np.clip(d, .035, .9); on = on[(s[on] > .02) & (t[on] < 9)]
        if not len(on): break
    return s
w, h = int(c.w*RS), int(c.h*RS); sy, sx = np.mgrid[0:h, 0:w]; sx = (sx+.5)/RS; sy = (sy+.5)/RS; D = np.stack([(sx-CX)/F, (HZ-sy)/F, np.ones_like(sx)], -1).reshape(-1, 3); DL = ln(D)
depth = np.full(h*w, 1e3); who = np.full(h*w, -1)
for i, (o, r, f, *_ ) in enumerate(OBJ):
    u = D/DL[:, None]; b = u@o; q = b*b-(o@o-r*r); n = np.where(q > 0)[0]; t = b[n]-np.sqrt(q[n]); end = b[n]+np.sqrt(q[n]); on = np.arange(len(n)); hit = np.zeros(len(n), bool)
    for _ in range(90):
        d = f(u[n[on]]*t[on, None]); z = d < .0012; hit[on[z]] = True; t[on] += np.where(z, 0, d*.85); on = on[~z & (t[on] < end[on])]
        if not len(on): break
    k = n[hit & (t < depth[n])]; tt = t[hit & (t < depth[n])]; depth[k] = tt; who[k] = i
img = np.zeros((h*w, 3)); alpha = (who >= 0).astype(float)
def tone(v, st): return c.ramp(v, st)
LIN = lambda s: np.array([rgb(a) for a in s])
SKY, GRD = rgb("#7fa6c4"), rgb("#c79a62")
for i, (o, r, f, mat, loc) in enumerate(OBJ):
    n = np.where(who == i)[0]
    if not len(n): continue
    u = D[n]/DL[n, None]; x = u*depth[n, None]; e = .004 if mat in ("marble", "fruit", "seed", "peel") else .006
    N = np.stack([f(x+np.eye(3)[a]*e)-f(x-np.eye(3)[a]*e) for a in range(3)], -1); N /= ln(N)[:, None]+1e-9; p = loc(x)
    if mat in ("marble", "stone", "grey"):   # tas puruzu
        g = np.stack([noise(p@rot(33, 21, 40)+a*3.1, 10) for a in range(3)], -1); N = N+g*(.024 if mat == "marble" else .06); N /= ln(N)[:, None]
    ndl = np.clip(N@L, 0, 1); sh = np.where(ndl > 0, shadow(x, N), 0); ao = np.ones(len(x))
    for k, a in ((.05, .5), (.16, .32), (.4, .18)): ao -= a*np.clip(1-smap(x+N*k)/k, 0, 1)
    ao = np.clip(ao, .12, 1); H = L-u; H /= ln(H)[:, None]; sp = np.clip((N*H).sum(-1), 0, 1); gloss = 0
    n1, n2 = noise(p, 3.2), noise(p+5, 11)
    if mat == "marble":
        vein = np.exp(-(abs(np.sin(p[:, 0]*2.2+p[:, 1]*3.1+p[:, 2]*1.3+n1*.9))/.045)**2)
        al_ = rgb("#efe2cb")*(1+.035*n1+.02*n2)[:, None]*(1-.17*vein[:, None]*[.8, .9, 1]); gloss = .13*sp**26
        eye = 0
    elif mat == "stone": al_ = rgb("#dcc39a")*(1+.045*rng.standard_normal(len(p))+.05*n1+.06*n2)[:, None]*(1-.10*np.clip(noise(p@rot(20, 30, 50)+9, 9)-1, 0, 1))[:, None]; gloss = .02*sp**10
    elif mat == "grey": al_ = rgb("#c2c0ba")*(1+.05*n1+.04*n2)[:, None]; gloss = .05*sp**14
    elif mat in ("fruit", "peel", "seed"):
        rind = rgb("#b3301f")*(1+.10*n1+.06*n2)[:, None]+np.array([.12, .10, .02])*np.clip(n1*.5+.1, 0, 1)[:, None]; flesh = rgb("#f0cf8c")*np.ones((len(p), 1)); S = rgb("#d5182c")*np.ones((len(p), 1))
        if mat == "seed": al_ = S; gloss = .75*sp**40; sS = 1
        else:
            pts, rr, cutv = (SEED, .027, p@ND > .085) if mat == "fruit" else (PS, .032, p[:, 1] < -.005)
            isS = (seeds(p, pts, rr) < .004) & cutv; al_ = np.where(isS[:, None], S, np.where((cutv & (ln(p) < .325))[:, None], flesh, rind)); gloss = np.where(isS, .75*sp**40, np.where(cutv, .05, .32*sp**22))
            if mat == "peel": al_ = al_*(1-.25*np.clip((p[:, 1]-.36)/.2, 0, 1))[:, None]+rgb("#e0a050")*(.25*np.clip((p[:, 1]-.36)/.2, 0, 1))[:, None]
    else:
        rr = np.hypot(p[:, 0], p[:, 2]); inn = (p[:, 1] > .20) & (rr < .215); al_ = np.where(inn[:, None], rgb("#0a0d1c"), rgb("#dfe4e2")*(1-.45*np.exp(-((p[:, 1]+.30)/.035)**2)[:, None]*[1, .75, .3])); gloss = .75*sp**60*np.where(inn, .5, 1)
    hem = N[:, 1]*.5+.5; amb = (SKY*hem[:, None]*.52+GRD*(1-hem)[:, None]*.50)*ao[:, None]; back = np.clip(N@np.array([.75, -.25, -.3]), 0, 1)*.10*ao
    lit = (ndl*sh)[:, None]*rgb("#fff0d0")*1.02
    col = al_*(lit+amb+back[:, None]*GRD)+(gloss*(.15+.85*sh))[:, None]*rgb("#fff6e0")
    if mat in ("fruit", "seed", "peel"): col += al_*(.26 if mat == "fruit" else .06)
    img[n] = col/(1+np.maximum(col-.78, 0)*.55)
T = zoom(img.reshape(h, w, 3), (c.H/h, c.W/w, 1), order=1); A = np.clip(zoom(alpha.reshape(h, w), (c.H/h, c.W/w), order=1), 0, 1)

# ---- gok ----
c.vgrad(0, HZ, [(0, "#1f4f7f"), (.30, "#3f7ba3"), (.58, "#82adb9"), (.80, "#cfd3b4"), (.93, "#f3dca4"), (1, "#f8e3b0")])
cl = c.noise(5, 24)*.7+c.noise(1.8, 9)*.3; k = np.clip((cl-.53)*4.2, 0, 1)*np.clip((c.Y-20)/70, 0, 1)*np.clip((HZ-6-c.Y)/20, 0, 1)
c.fill(c.shift(k, 1, 1.6), "#6d8f9e", .28); c.fill(k, "#fbeccb", .55)
# uzak tepeler
for pts, a, b in (([(0, 216), (18, 212), (40, 209), (62, 213), (84, 217), (112, 219), (140, 216), (164, 210), (186, 206), (204, 209)], "#9db0ae", "#c3bd9f"), ([(0, 220), (30, 217), (58, 220), (96, 222), (138, 221), (170, 217), (204, 218)], "#8a8f78", "#b8a574")):
    m = c.poly(list(curve(pts))+[(204, 226), (0, 226)]); c.fill(m, c.ramp(c.X/204, [(0, b), (1, a)]))
    v = c.light(c.noise(2, 5)*5, (-.7, -.5, .5)); c.px *= 1+(m*(v-.5)*.16)[..., None]
# ---- ova: golgeler ayni isikla duser ----
c.vgrad(HZ, 288, [(0, "#e8cd92"), (.10, "#d9b272"), (.4, "#b98850"), (1, "#7f5633")]); c.px *= 1+((c.noise(.5, 6)-.5)*.20*(c.Y > HZ)*np.clip((c.Y-HZ)/14, .2, 1))[..., None]
g = np.where((sy.ravel() > HZ+1) & (who < 0))[0]; P = D[g]*(G/D[g, 1])[:, None]; sf = np.ones(h*w); near = P[:, 2] < 22; sf[g[near]] = shadow(P[near], np.tile([0, 1., 0], (near.sum(), 1)), 44, 9)
sf = zoom(sf.reshape(h, w), (c.H/h, c.W/w), order=1); c.mul(1-np.clip(sf, 0, 1), np.array([.42, .40, .50]))
# ---- serviler ve dort kucuk insan (uzakta, uzun golgeli) ----
def cast(x, y, l): c.fill(c.blur(c.stroke([(x, y, .9), (x+l, y-.28*l*.35, .5)], smooth=False), .25), "#6b4a38", .55)
for x, y, hh in ((133, 233, 31), (141, 231.5, 22), (20, 231, 24)):
    cast(x, y, hh*.8); q = c.poly([(x-.5, y), (x-hh*.085, y-hh*.12), (x-hh*.10, y-hh*.38), (x-hh*.055, y-hh*.75), (x, y-hh), (x+hh*.055, y-hh*.72), (x+hh*.10, y-hh*.36), (x+hh*.08, y-hh*.1), (x+.5, y)], True)
    c.solid(q, [(0, "#14261f"), (.5, "#2f4a33"), (1, "#7c8850")], (-.7, -.5, .5), 2, bump=c.noise(1.4, .8)*1.6)
for x, y, hh, k, a1, a2 in ((30, 248, 18, "#5b2d2a", (.30, -.62), (-.26, -.42)), (9, 240, 12, "#2f3f55", (.24, -.40), (-.24, -.42)), (123, 240, 12, "#6a3d26", (.32, -1.0), (-.22, -.42)), (195, 241, 13, "#3a3a44", (-.36, -.66), (.24, -.42))):
    cast(x, y, hh*1.2); q = lambda ps: [(x+a*hh, y+b*hh, w*hh) for a, b, w in ps]
    m = np.maximum.reduce([c.stroke(q(z), smooth=False) for z in ([(-.11, 0, .10), (-.04, -.46, .11)], [(.13, 0, .10), (.04, -.46, .11)], [(0, -.42, .17), (0, -.72, .20)], [(.10, -.76, .09), (a1[0], a1[1], .07)], [(-.10, -.76, .09), (a2[0], a2[1], .07)])]+[c.ellipse(x, y-.94*hh, .10*hh, .115*hh)])
    c.fill(m, k); c.fill(m*(c.X < x-.03*hh), "#e0b080", .5)
c.fill(A, T/np.maximum(A, .02)[..., None])
# az sayida kirmizi renk bant yapmasin: narda daha guclu nokta deseni
B = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])/16-.47; B = np.kron(np.tile(B, (c.H//STEP//4+2, c.W//STEP//4+2)), np.ones((STEP, STEP)))[:c.H, :c.W]
red = c.blur(((c.px[..., 0] > c.px[..., 1]*1.9) & (c.px[..., 0] > .25)).astype(float), .3); c.px = np.clip(c.px+(red*B)[..., None]*[.12, .08, .05], 0, 1)
c.save("nero", colors=200)
