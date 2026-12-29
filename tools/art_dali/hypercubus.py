"""Crucifixion (Corpus Hypercubus) (1954) uzerine: sekiz kupluk hac, onunde yuzen beden, satranc tahtasi zemin, koy ustunde karanlik gok."""
import os
import numpy as np
from PIL import Image
from kit import Canvas, SS, curve
W, H = 212, 288
c = Canvas(W, H, seed=11)
f3 = lambda *a: np.array(a, np.float32)
unit = lambda v: v/np.linalg.norm(v)

# ==== uzaklik alani araclari (x: isanin solu, y one, z yukari) ====
def cap(p, a, b, ra, rb):
    a, b = f3(*a), f3(*b); d = b-a; q = p-a; t = np.clip(q@d/(d@d), 0, 1)
    return np.sqrt(((q-t[:, None]*d)**2).sum(1))-(ra+(rb-ra)*t)
def ell(p, m, r, ax=None):
    q = p-f3(*m)
    if ax is not None: q = q@ax.astype(np.float32)
    r = f3(*r); k = np.sqrt(((q/r)**2).sum(1)); return (k-1)*k/np.maximum(np.sqrt(((q/r**2)**2).sum(1)), 1e-5)
def smin(a, b, k):
    h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def smax(a, b, k): return -smin(-a, -b, k)
def box(p, m, r, e=.006):
    q = abs(p-f3(*m))-f3(*r)+e; return np.sqrt((np.maximum(q, 0)**2).sum(1))+np.minimum(q.max(1), 0)-e
def axes(up, side=(1, 0, 0)):
    u = unit(f3(*up)); s = f3(*side); s = unit(s-u*(s@u)); return np.stack([s, np.cross(u, s), u], 1)

# ==== beden: hacin onunde bosta durur ====
CU, FL = .68, -2.30                           # kup kenari, zemin yuksekligi
OFF = f3(0, .95, .14)                        # bedenin yeri
def frame(f, u): f = unit(f3(*f)); u = f3(*u); u = unit(u-f*(u@f)); return np.stack([np.cross(f, u), f, u], 1)
HA, HC = frame((.84, .12, .48), (-.36, -.22, .90)), (.040, .285, -.038)
def bend(p):
    q = p-OFF; q[:, 0] += .020*np.exp(-((q[:, 2]+.95)/.35)**2); return q
def body(p):
    o = bend(p); q = o.copy(); q[:, 0] = abs(q[:, 0])
    d = ell(q, (0, .245, -.46), (.158, .115, .215))
    d = smin(d, ell(q, (.082, .318, -.372), (.092, .044, .066)), .05)
    d = smin(d, ell(q, (.110, .215, -.42), (.070, .07, .16)), .05)
    d = smin(d, cap(q, (0, .25, -.205), (.165, .255, -.245), .050, .046), .06)
    d = smin(d, cap(q, (.025, .325, -.262), (.17, .285, -.245), .013, .015), .025)
    d = smin(d, ell(q, (0, .225, -.72), (.120, .085, .17)), .09)
    for z in (-.585, -.655, -.725): d = smin(d, ell(q, (.034, .300, z), (.031, .018, .030)), .022)
    d = smin(d, ell(q, (.034, .287, -.82), (.034, .020, .06)), .03)
    d = smin(d, ell(q, (.108, .262, -.70), (.028, .045, .10)), .04)
    d = smin(d, ell(q, (0, .175, -.90), (.148, .10, .12)), .07)
    # kollar neredeyse yatay, avuclar acik
    d = smin(d, ell(q, (.208, .262, -.250), (.066, .060, .060)), .05)
    d = smin(d, cap(q, (.215, .26, -.245), (.480, .215, -.205), .048, .034), .05)
    d = smin(d, ell(q, (.340, .250, -.205), (.090, .034, .034), axes((-.15, 0, 1))), .03)
    d = smin(d, ell(q, (.320, .230, -.258), (.105, .036, .032), axes((-.12, 0, 1))), .03)
    d = smin(d, cap(q, (.480, .215, -.205), (.735, .195, -.150), .036, .021), .035)
    d = smin(d, ell(q, (.560, .212, -.190), (.085, .034, .035), axes((-.2, 0, 1))), .03)
    d = smin(d, cap(q, (.735, .195, -.150), (.775, .195, -.142), .021, .024), .03)
    d = smin(d, ell(q, (.800, .197, -.137), (.044, .017, .038)), .022)
    for i, z in enumerate((-.106, -.128, -.150, -.172)):
        l = (.038, .044, .041, .032)[i]; a = (.836, .200, z); b = (.836+l, .212, z+(z+.139)*.25+.004); e = (.836+l*1.65, .236, z+(z+.139)*.3+.002)
        d = smin(d, np.minimum(cap(q, a, b, .0118, .0108), cap(q, b, e, .0108, .0086)), .006)
    d = smin(d, np.minimum(cap(q, (.782, .205, -.112), (.812, .222, -.080), .0135, .011), cap(q, (.812, .222, -.080), (.838, .232, -.066), .011, .009)), .014)
    d = smin(d, cap(q, (0, .245, -.225), (.026, .272, -.090), .066, .060), .06)
    d = smin(d, cap(o, (-.028, .312, -.262), (-.034, .272, -.085), .012, .016), .025)      # boyun kasi
    # bacaklar: dizler hafif bukuk, ayak uclari asagi
    for s, kx, ky, ax, ay, az in ((1, .066, .285, .036, .165, -1.735), (-1, .074, .325, .034, .120, -1.700)):
        l = cap(o, (s*.080, .185, -.92), (s*kx, ky, -1.33), .088, .050); l = smin(l, ell(o, (s*.086, .275, -1.12), (.058, .052, .17), axes((0, -.28, 1))), .05)
        l = smin(l, ell(o, (s*kx, ky+.016, -1.335), (.040, .036, .048)), .022)
        l = smin(l, cap(o, (s*kx, ky, -1.33), (s*ax, ay, az), .046, .028), .03); l = smin(l, ell(o, (s*(kx+.004), ky-.075, -1.46), (.050, .048, .12), axes((0, .4, 1))), .04)
        l = smin(l, ell(o, (s*ax, ay-.010, az-.008), (.037, .032, .030)), .02)
        toe = f3(s*(ax+.010), ay+.085, az-.150)
        l = smin(l, cap(o, (s*ax, ay+.005, az-.022), toe, .034, .029), .03); l = smin(l, ell(o, toe, (.042, .026, .030)), .02)
        for i in range(5):
            t = toe+f3(s*(-.029+.015*i), .008, -.022+.005*i); l = smin(l, cap(o, t, t+f3(0, .008, -.020+.002*i), .0115-.001*i, .0095-.001*i), .008)
        d = smin(d, l, .02)
    return d
def head(p):
    q = (p-OFF-f3(*HC))@HA
    d = ell(q, (0, .0, .012), (.077, .096, .100)); d = smin(d, ell(q, (0, .042, -.068), (.050, .052, .058)), .05)
    d = smin(d, ell(q, (0, .078, -.108), (.022, .020, .020)), .03)                          # cene ucu
    d = smin(d, cap(q, (0, .092, .012), (0, .116, -.030), .010, .015), .02)                 # burun
    d = smin(d, ell(q, (0, .088, .028), (.050, .014, .012)), .02); d = smin(d, ell(q, (0, .091, -.066), (.024, .014, .014)), .012)
    m = q.copy(); m[:, 0] = abs(m[:, 0]); d = smin(d, ell(m, (.046, .062, -.018), (.022, .026, .020)), .03)
    return smin(d, ell(m, (.077, -.006, -.018), (.010, .019, .029)), .010)
def hair(p):
    q = (p-OFF-f3(*HC))@HA; x, y, z = q.T; a = np.arctan2(x, z-.02)
    st = .0030*np.sin(y*95+3*np.sin(a*2.3)+a*2)+.0022*np.sin(a*17+y*40)
    d = ell(q, (0, -.012, .022), (.089, .104, .101)); d = smin(d, ell(q, (0, -.062, -.045), (.066, .045, .065)), .04)
    return np.maximum(d-st, smin((y-.066)*.9, (y-.02+(.012-z)*1.1)*.7, .02))
def cloth(p):
    q = bend(p); x, y, z = q.T; a = np.arctan2(x, y-.17)
    f = np.sin((z-.13*np.cos(a-.9)+.10*x)*78+1.1*np.sin(a*2))*.0060+np.sin((z+.30*x)*47+a*1.5)*.0055
    d = ell(q, (0, .175, -.915), (.172, .134, .185)); lim = smax(z+.835-.035*np.cos(a+.6), -(z+1.075+.035*np.sin(a*2-.5)), .01)
    b = np.maximum(d-f, lim); b = smin(b, np.minimum(cap(q, (.080, .19, -1.0), (.078, .235, -1.10), .119, .104), cap(q, (-.080, .19, -1.0), (-.080, .245, -1.13), .119, .103))-f*.9, .04)
    k = ell(q, (.150, .245, -.865), (.034, .034, .032))-.004*np.sin(a*30+z*60)
    e = np.minimum(cap(q, (.155, .245, -.88), (.198, .25, -1.03), .020, .036), cap(q, (.198, .25, -1.03), (.225, .22, -1.17), .036, .026))+.006*np.sin((x-.25*z)*175)
    return smin(b, smin(k, e, .02), .02)

# ==== sekiz kup: dort boyutlu kupun acilmis hali ====
NET = [(0, 0, 1), (0, 0, 0), (0, 0, -1), (0, 0, -2), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)]
def cubes(p):
    d = None
    for m in NET: b = box(p, tuple(CU*v for v in m), (CU/2-.004,)*3, .012); d = b if d is None else np.minimum(d, b)
    return d

# ==== kamera ====
YAW, PIT, DIST, FF = np.radians(-20), np.radians(5), 6.1, 450.
SCR = (112, 170)
fw0 = -f3(np.sin(YAW), np.cos(YAW), 0); rt = np.cross(fw0, f3(0, 0, 1)); cam = -DIST*fw0+f3(0, 0, FL+1.05)
fw = np.cos(PIT)*fw0+np.sin(PIT)*f3(0, 0, 1); dn = np.cross(fw, rt); HZ = SCR[1]+FF*np.tan(PIT)
S = unit(rt*.62+f3(0, 0, .62)-fw0*.62).astype(np.float32)         # isik sag ustten, onden

# ==== kadin: alcak bir kup basamakta, basini kaldirmis ====
WS, WH = .76, .30
WP = cam+fw0*5.65+rt*.86; WP[2] = FL+WH
look = f3(0, 1.0, 0)-WP; look[2] = 0; look = unit(unit(look)*.8+fw0*.35); WB = np.stack([np.cross(look, f3(0, 0, 1)), look, f3(0, 0, 1)], 1)
loc = lambda p: (p-WP)@WB/WS
WHA, WHC = frame((-.12, .78, .56), (0, -.55, .8)), (0, .015, 1.575)
ZS = [0, .25, .55, .85, 1.0, 1.10, 1.25, 1.36, 1.43, 1.48]
def shape(q, A, B, back, fold):
    x, y, z = q.T; bk = back*np.clip(1-z/.9, 0, 1)**2*.5; yy = y+bk; a = np.arctan2(x, yy)
    A, B = np.interp(z, ZS, A), np.interp(z, ZS, B)+bk; k = np.clip((1.22-z)/.9, .03, 1)
    f = (np.sin(a*9+1.6*np.sin(z*2.6)+.8*np.sin(a*2))*.60+np.sin(a*15+2.2*np.sin(z*2.1+1)+1)*.35)*fold*k
    return (np.sqrt((x/A)**2+(yy/B)**2)-1)*np.minimum(A, B)-f
def dress(p):
    q = loc(p); d = shape(q, [.265, .235, .205, .175, .150, .130, .150, .150, .09, .05], [.25, .22, .18, .14, .12, .105, .115, .09, .06, .05], .06, .016)
    return smax(d, -q[:, 2], .02)*.7*WS
def cloak(p):   # omuzdan baldira inen ortu, onu acik
    q = loc(p); x, y, z = q.T
    d = shape(q, [.30, .285, .255, .225, .200, .186, .186, .176, .11, .06], [.29, .27, .23, .185, .160, .145, .135, .105, .075, .055], .16, .026)
    lo = z-.17-.10*np.sin(x*7+.6)-.30*np.clip(y+.05, 0, .5)
    d = smax(smax(d, -lo, .015), (y-.045-.22*abs(x))*.9, .02); d = smax(d, z-1.47, .02)
    for s in (1, -1):   # kollar one toplanir
        l = smin(cap(q, (s*.165, -.01, 1.36), (s*.225, .035, 1.10), .062, .072), cap(q, (s*.225, .035, 1.10), (s*.10, .225, 1.20), .070, .050), .04)
        d = smin(d, l+.006*np.sin(z*60+y*25+x*20), .05)
    return d*.7*WS
def wskin(p):
    q = loc(p); d = cap(q, (0, -.005, 1.40), (0, 0, 1.53), .046, .042); h = (q-f3(*WHC))@WHA
    e = ell(h, (0, 0, .012), (.070, .088, .092)); e = smin(e, ell(h, (0, .036, -.062), (.044, .046, .052)), .045)
    e = smin(e, cap(h, (0, .084, .010), (0, .104, -.026), .009, .013), .018); e = smin(e, ell(h, (0, .082, -.056), (.020, .013, .013)), .012)
    d = smin(d, e, .02)
    for s in (1, -1): d = np.minimum(d, smin(cap(q, (s*.09, .225, 1.205), (s*.022, .275, 1.245), .027, .024), cap(q, (s*.022, .275, 1.245), (s*.012, .285, 1.335), .022, .010), .02))
    return d*WS
def whair(p):
    h = (loc(p)-f3(*WHC))@WHA; x, y, z = h.T
    d = ell(h, (0, -.012, .022), (.081, .096, .095)); b = ell(h, (0, -.108, -.005), (.046, .040, .044))
    st = .0028*np.sin(np.arctan2(x, z)*16+y*30)
    return np.minimum(np.maximum(d-st, (y-.040+(-z)*.45)*.8), b-.003*np.sin(z*170+x*60))*WS
def step(p): return box(p-WP, (0, 0, -WH/2), (.34, .34, WH/2), .008)

PARTS = [body, head, hair, cloth, cubes, step, cloak, dress, wskin, whair]
b3 = lambda lo, hi: (OFF+f3(*lo), OFF+f3(*hi))
wb = lambda r, lo, hi: (WP+f3(-r, -r, lo), WP+f3(r, r, hi))
BOX = [b3((-.95, .04, -1.98), (.95, .45, .02)), b3((-.13, .10, -.18), (.24, .45, .18)), b3((-.15, .08, -.18), (.22, .45, .20)), b3((-.24, -.02, -1.30), (.30, .42, -.70)),
       (f3(-1.03, -1.03, -1.71), f3(1.03, 1.03, 1.03)), wb(.37, -WH, .01), wb(.42, .0, 1.20), wb(.36, -.01, 1.20), wb(.25, .85, 1.42), wb(.16, 1.05, 1.42)]
def scene(p, ids=False):
    p = p.astype(np.float32); out = np.empty((len(PARTS), len(p)), np.float32)
    for i, (lo, hi) in enumerate(BOX):   # kaba kutularla hizlandirma
        g = np.sqrt((np.maximum(np.maximum(lo-p, p-hi), 0)**2).sum(1)); k = g < .06; out[i] = g+.03
        if k.any(): out[i, k] = PARTS[i](p[k])
    return out if ids else out.min(0)

Q = float(os.environ.get("Q", 2)); rw, rh = int(W*4/3*Q), int(H*4/3*Q)
gy, gx = np.mgrid[0:rh, 0:rw].astype(np.float32); gx = (gx+.5)*W/rw; gy = (gy+.5)*H/rh
D = (fw+((gx-SCR[0])/FF)[..., None]*rt+((gy-SCR[1])/FF)[..., None]*dn).reshape(-1, 3).astype(np.float32); D /= np.linalg.norm(D, axis=1, keepdims=True)
def march(o, d, t0, t1, n, hit=.0014, soft=0):
    t = np.full(len(d), t0, np.float32); live = np.arange(len(d)); res = np.ones(len(d), np.float32); ok = np.zeros(len(d), bool)
    t1 = np.broadcast_to(t1, len(d))
    for _ in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(soft*h/t[live], 0, 1))
        ok[live] = h < hit; t[live] += np.maximum(h*.85, hit*.5); live = live[(h >= hit) & (t[live] < t1[live])]
        if not len(live): break
    return t, ok, res
O = np.broadcast_to(cam.astype(np.float32), D.shape)
tf = np.where(D[:, 2] < -1e-4, (FL-cam[2])/np.minimum(D[:, 2], -1e-4), 1e6)
t, ok, _ = march(O, D, 3.6, np.minimum(tf, 8.2), 100)
ok &= t < tf
P = (O+D*t[:, None])[ok]; ident = scene(P, True).argmin(0); n = np.zeros_like(P); e = .0024
for v in np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], np.float32): n += v*scene(P+v*e)[:, None]
n /= np.linalg.norm(n, axis=1, keepdims=True)
sh = march(P+n*.010, np.broadcast_to(S, P.shape), .012, 2.6, 60, .0008, 18)[2]
ao = np.ones(len(P), np.float32)
for h, k in ((.02, 5), (.05, 3.2), (.11, 1.6)): ao -= k*np.clip(h-np.minimum(scene(P+n*h), P[:, 2]+n[:, 2]*h-FL), 0, .05)*.8
ao = np.clip(ao, .15, 1)
dif = np.clip(n@S, 0, 1)*sh; back = np.clip(n@unit(-rt*.8-fw*.35+f3(0, 0, .1)), 0, 1); low = np.clip(-n[:, 2], 0, 1)
v = np.clip(dif*.82+ao*(.10+.15*back+.07*low), 0, 1)
SK = [(0, "#140b08"), (.14, "#40241a"), (.34, "#8c5a3a"), (.56, "#c68c5e"), (.78, "#edc093"), (1, "#fff0d2")]
HR = [(0, "#080404"), (.25, "#27140c"), (.6, "#5c3419"), (1, "#b07a44")]
CL = [(0, "#17130f"), (.16, "#4c4238"), (.4, "#9b8b75"), (.7, "#dfd2b6"), (1, "#fffcf0")]
CB = [(0, "#0c0705"), (.14, "#33200f"), (.36, "#75501f"), (.6, "#b08238"), (.82, "#dcb662"), (1, "#f8e3a0")]
ST = [(0, "#0c0a0a"), (.3, "#4a4038"), (.65, "#96846a"), (1, "#d8c8a4")]
CK = [(0, "#1a0b04"), (.16, "#5a2c0a"), (.4, "#ad6a14"), (.68, "#e8ae34"), (1, "#fff0a6")]
DR = [(0, "#0c1420"), (.2, "#2c4460"), (.5, "#6f90aa"), (.78, "#b9d0d8"), (1, "#f4faf4")]
col = np.zeros((len(P), 3))
for i, st in enumerate((SK, SK, HR, CL, CB, ST, CK, DR, SK, HR)):
    k = ident == i; col[k] = c.ramp(np.clip(v[k]*(1.25 if st in (CL, CK, DR) else 1), 0, 1), st)
k = ident == 4; q = P[k]; u = np.where(abs(n[k][:, 0]) > .8, q[:, 1], q[:, 0])                   # kuplerde ince damar
gr = np.sin(q[:, 2]*70+3*np.sin(u*4)+np.sin(q[:, 2]*17+u*9)*2)*.5+np.sin(q[:, 2]*160+4*np.sin(u*3))*.35; col[k] *= (1+.035*gr)[:, None]
hv = S-D[ok]; hv /= np.linalg.norm(hv, axis=1, keepdims=True); sp = np.clip((n*hv).sum(1), 0, 1)
for ids, pw, am in (((0, 1), 26, .13), ((6,), 14, .20), ((2, 9), 18, .10)):
    k = np.isin(ident, ids); col[k] += (sp[k]**pw*sh[k]*am)[:, None]*np.array([1, .92, .72])
img = np.zeros((rh*rw, 3)); img[ok] = col; al = ok.astype(float)

# ==== satranc tahtasi: kareler kup kadar ====
EDGE = 19.
gd = (~ok) & (tf < 60); G = (O+D*tf[:, None])[gd]; dep = (G-cam)@fw0; on = dep < EDGE; gi = np.flatnonzero(gd)[on]; G = G[on].astype(np.float32); dep = dep[on]
up = np.tile(f3(0, 0, 1), (len(G), 1)); G[:, 2] = FL
gs = np.ones(len(G), np.float32); nr = np.sqrt((G[:, :2]**2).sum(1)) < 5.5
gs[nr] = march(G[nr]+up[nr]*.004, np.broadcast_to(S, G[nr].shape), .01, 6.5, 80, .0015, 16)[2]
ga = np.ones(len(G), np.float32)
for h, k in ((.04, 5), (.10, 3)): ga -= k*np.clip(h-scene(G+up*h), 0, .08)
ch = (np.floor(G[:, 0]/CU+.5)+np.floor(G[:, 1]/CU+.5)) % 2
li = (.30+.62*gs*np.clip(1.25-np.hypot(G[:, 0], G[:, 1]-.4)/9, .35, 1))*np.clip(ga, .3, 1)
fc = np.where(ch[:, None] > .5, c.ramp(li, [(0, "#120c08"), (.3, "#5a4630"), (.65, "#b89a68"), (1, "#efd9a4")]), c.ramp(li, [(0, "#060404"), (.3, "#1e120e"), (.65, "#4a2a1e"), (1, "#7a4a32")]))
far = np.clip((dep-8)/11, 0, 1)[:, None]*.55; fc = fc*(1-far)+np.array([.36, .33, .27])*far
img[gi] = fc; al[gi] = 1
img, al = img.reshape(rh, rw, 3), al.reshape(rh, rw)

# ==== gok, koy ====
c.vgrad(0, H, [(0, "#04060a"), (.30, "#070c14"), (.52, "#0e1b28"), (.60, "#1c3a48"), (.665, "#44686a"), (.70, "#98a07c"), (HZ/H, "#ecd08a"), (1, "#ecd08a")])
def cloud(cy, amp, th, lit, dark, a):
    n1 = c.noise(3, 18)*.62+c.noise(1.4, 7)*.38; e = cy+amp*(c.noise(200, 20)-.5)*2; m = c.blur(np.clip((n1-.5)*4+1-abs(c.Y-e)/th, 0, 1), .9)
    b = c.blur(m, 1.6); g = np.clip(.38+(b-c.shift(b, 0, 3))+(n1-.5)*.7, 0, 1); c.fill(m, c.ramp(g, [(0, dark), (1, lit)]), a)
cloud(HZ-62, 8, 7, "#1d3442", "#0a141e", .6)
cloud(HZ-34, 6, 5, "#5d7a78", "#1c3540", .7)
cloud(HZ-14, 3, 3, "#e0bd78", "#6c7a68", .75)
def hill(pts, a, b, y0):
    m = c.poly(list(curve(pts))+[(pts[-1][0], HZ+1), (pts[0][0], HZ+1)]); c.fill(m, c.ramp((c.Y-y0)/(HZ-y0), [(0, a), (1, b)]))
hill([(0, HZ-9), (20, HZ-10), (44, HZ-6), (70, HZ-4), (96, HZ-1), (120, HZ)], "#50686a", "#8f906f", HZ-10)
hill([(212, HZ-15), (196, HZ-14), (180, HZ-9), (160, HZ-8), (140, HZ-3), (118, HZ)], "#2c4046", "#5a6656", HZ-15)
c.vgrad(HZ, H, [(0, "#f0d899"), (.10, "#a8b898"), (.3, "#4c7c84"), (1, "#1c4252")])
c.fill((c.Y > HZ)*np.clip((c.noise(.4, 9)-.55)*6, 0, 1), "#f6e2ac", .45)

# ==== hepsi tuvale ====
big = lambda g: np.asarray(Image.fromarray(g.astype(np.float32)).resize((c.W, c.H), Image.BILINEAR), float)
a = big(al); I = np.stack([big(img[..., i]) for i in range(3)], -1)/np.maximum(a[..., None], .02)
c.fill(np.clip(a, 0, 1), np.clip(I, 0, 1))
c.mul(np.clip((c.Y-262)/40, 0, 1), .62)
c.save("hypercubus", colors=128)
