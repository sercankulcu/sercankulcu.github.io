"""Christ of Saint John of the Cross (1951) uzerine: capraz ve yukaridan gorulen hac, altta Port Lligat koyu."""
import os
import numpy as np
from PIL import Image
from kit import Canvas, SS, curve
W, H, HH = 208, 288, 226
c = Canvas(W, H, seed=5); L2 = (-.6, -.55, .55)
f3 = lambda *a: np.array(a, np.float32)

# ==== hac ve beden: metre olcekli kucuk bir uc boyutlu model (x sag, y one, z yukari) ====
def cap(p, a, b, ra, rb):
    a, b = f3(*a), f3(*b); d = b-a; q = p-a; t = np.clip(q@d/(d@d), 0, 1)
    return np.sqrt(((q-t[:, None]*d)**2).sum(1))-(ra+(rb-ra)*t)
def ell(p, m, r, ax=None):
    q = p-f3(*m)
    if ax is not None: q = q@ax
    r = f3(*r); k = np.sqrt(((q/r)**2).sum(1)); return (k-1)*k/np.maximum(np.sqrt(((q/r**2)**2).sum(1)), 1e-5)
def smin(a, b, k):
    h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def box(p, m, r, e=.006):
    q = abs(p-f3(*m))-f3(*r)+e; return np.sqrt((np.maximum(q, 0)**2).sum(1))+np.minimum(q.max(1), 0)-e
def axes(up, side=(1, 0, 0)):   # sutunlar: yan, on, tepe
    u = f3(*up); u /= np.linalg.norm(u); s = f3(*side); s = s-u*(s@u); s /= np.linalg.norm(s); return np.stack([s, np.cross(u, s), u], 1)

HC, HA = (.018, .540, -.205), axes((-.05, .86, .36), (1, .06, -.10))
def sway(p):   # kalca hafifce yana kayar
    q = p.copy(); q[:, 0] -= .022*np.exp(-((p[:, 2]+.95)/.35)**2); return q
def torso(p):
    q = sway(p); q[:, 0] = abs(q[:, 0])
    d = ell(q, (0, .265, -.47), (.158, .112, .21))
    d = smin(d, ell(q, (.075, .345, -.40), (.088, .055, .075)), .05)          # gogus
    d = smin(d, ell(q, (.095, .225, -.40), (.075, .06, .13)), .05)            # kurek, sirt
    d = smin(d, cap(q, (0, .30, -.215), (.165, .285, -.262), .052, .046), .06) # trapez
    d = smin(d, cap(q, (.03, .375, -.30), (.17, .33, -.275), .014, .016), .03) # koprucuk
    d = smin(d, ell(q, (0, .215, -.72), (.122, .085, .16)), .09)              # bel
    d = smin(d, ell(q, (.032, .288, -.68), (.034, .025, .13)), .03)           # karin
    d = smin(d, ell(q, (0, .165, -.90), (.150, .10, .12)), .07)
    # kol
    d = smin(d, ell(q, (.205, .305, -.268), (.066, .062, .060)), .055)
    d = smin(d, cap(q, (.215, .30, -.262), (.475, .205, -.135), .050, .034), .05)
    d = smin(d, ell(q, (.335, .272, -.188), (.036, .036, .095), axes((.26, -.095, .127))), .03) # pazi
    d = smin(d, ell(q, (.315, .245, -.235), (.036, .036, .10), axes((.26, -.095, .127))), .03)  # arka kol
    d = smin(d, cap(q, (.475, .205, -.135), (.728, .118, -.008), .036, .022), .035)
    d = smin(d, ell(q, (.555, .178, -.088), (.035, .034, .085), axes((.25, -.087, .127))), .03)
    # el
    d = smin(d, cap(q, (.728, .118, -.008), (.775, .108, .008), .021, .025), .03)
    d = smin(d, ell(q, (.795, .108, .010), (.045, .018, .041)), .025)
    for i, z in enumerate((.045, .020, -.005, -.030)):
        l = (.036, .042, .039, .030)[i]; a = (.832, .110, z); b = (.832+l, .122, z*1.18); e = (.832+l*1.25, .158, z*1.15-.004)
        d = smin(d, np.minimum(cap(q, a, b, .0120, .0112), cap(q, b, e, .0112, .0090)), .006)
    d = smin(d, np.minimum(cap(q, (.775, .115, .038), (.812, .135, .070), .0135, .011), cap(q, (.812, .135, .070), (.835, .150, .072), .011, .009)), .014)
    return smin(d, cap(q, (0, .325, -.225), (0, .455, -.205), .060, .054), .05)   # boyun
def legs(p):
    q = sway(p); d = None
    for s, kx, ky, ax, ay, az in ((1, .078, .325, .040, .135, -1.70), (-1, .070, .290, .036, .115, -1.73)):
        hip, kn, an = (s*.080, .165, -.92), (s*kx, ky, -1.32), (s*ax, ay, az)
        l = cap(q, hip, kn, .088, .050); l = smin(l, ell(q, (s*.088, .272, -1.10), (.060, .055, .17), axes((0, -.34, 1))), .05)
        l = smin(l, ell(q, (s*kx, ky+.012, -1.325), (.044, .040, .052)), .025)
        l = smin(l, cap(q, kn, an, .046, .029), .03); l = smin(l, ell(q, (s*(kx-.002), ky-.085, -1.45), (.050, .050, .12), axes((0, .45, 1))), .04)
        l = smin(l, ell(q, (s*ax, ay-.012, az-.008), (.037, .034, .030)), .02)
        toe = f3(s*(ax+.012), ay+.150, az-.105)
        l = smin(l, cap(q, (s*ax, ay+.005, az-.022), toe, .034, .029), .03); l = smin(l, ell(q, toe, (.043, .034, .022)), .02)
        for i in range(5):
            t = toe+f3(s*(-.030+.0155*i), .026-.005*i, -.012); l = smin(l, cap(q, t, t+f3(0, .016-.002*i, -.010), .0115-.001*i, .0095-.001*i), .008)
        d = l if d is None else smin(d, l, .02)
    return d
def head(p):
    d = ell(p, HC, (.079, .095, .102), HA); q = (p-f3(*HC))@HA
    d = smin(d, ell(q, (0, .035, -.075), (.052, .058, .062)), .05)   # cene
    q[:, 0] = abs(q[:, 0]); return smin(d, ell(q, (.076, -.004, -.030), (.010, .020, .030)), .012)
def hair(p):
    q = (p-f3(*HC))@HA; x, y, z = q.T; r = np.sqrt(x*x+(y+.03)**2+1e-6); a = np.arctan2(x, y+.03)
    w = a+7*r+.22*np.sin(r*75+a*2); w = w+.10*np.sin(w*5+r*30); g = np.clip(r/.05, .15, 1); st = g*(.0011*np.sin(w*23+.8*np.sin(w*3))+.0008*np.sin(w*41+1)+.0030*np.sin(w*5+r*34)+.0016*np.sin(w*9-r*50))
    d = ell(q, (0, -.006, .008), (.090, .104, .103))
    d = smin(d, ell(q, (0, -.050, -.070), (.066, .048, .070)), .04)  # ense
    return np.maximum(d-st, (y-.055)*.8+(-z-.005)*.55)
def cloth(p):
    q = sway(p); x, y, z = q.T; a = np.arctan2(x, y-.15)
    f = np.sin((z+.055*np.cos(a+.5)+.10*x)*95+1.4*np.sin(a*2.2))*.0062+np.sin((z-.16*x)*52+a*2)*.0055
    d = ell(q, (0, .165, -.915), (.176, .136, .185)); lim = np.maximum(z+.815+.03*np.cos(a), -(z+1.055+.045*np.sin(a*2+.6)))
    b = np.maximum(d-f, lim); b = smin(b, np.minimum(cap(q, (.080, .175, -1.0), (.082, .235, -1.09), .122, .108), cap(q, (-.080, .175, -1.0), (-.076, .225, -1.07), .122, .109))-f*.9, .04)
    k = ell(q, (-.158, .225, -.875), (.036, .036, .034))-.004*np.sin(a*30+z*60)                      # dugum
    e = np.minimum(cap(q, (-.165, .225, -.885), (-.196, .235, -1.02), .022, .036), cap(q, (-.196, .235, -1.02), (-.190, .225, -1.15), .036, .030))+.006*np.sin((x+.1*z)*190)
    return smin(b, smin(k, e, .02), .02)
def wood(p): return np.minimum(box(p, (0, 0, 0), (.985, .078, .078)), box(p, (0, 0, -.90), (.079, .0775, 1.40)))
def paper(p):
    x, y, z = p.T; y0 = .094+.9*np.maximum(abs(x)-.085, 0)**1.35+.020*np.sin(z*19+.6)+.010*np.sin(x*24+z*9)
    return box(np.stack([x-.02*(z-.3), (y-y0)*.75, z], 1), (0, 0, .315), (.150, .0035, .115), .002)
PARTS = [lambda p: np.minimum(torso(p), legs(p)), head, hair, cloth, wood, paper]
BOX = [((-.93, .02, -1.95), (.93, .62, .11)), ((-.13, .36, -.40), (.16, .72, -.05)), ((-.13, .36, -.40), (.16, .72, -.02)), ((-.28, -.02, -1.25), (.25, .38, -.76)), ((-.99, -.08, -2.31), (.99, .08, .51)), ((-.18, .04, .17), (.18, .20, .45))]
def scene(p, ids=False):
    out = np.empty((6, len(p)), np.float32)
    for i, (lo, hi) in enumerate(BOX):   # kaba kutularla hizlandirma
        g = np.sqrt((np.maximum(np.maximum(f3(*lo)-p, p-f3(*hi)), 0)**2).sum(1)); k = g < .06; out[i] = g+.03
        if k.any(): out[i, k] = PARTS[i](p[k])
    return out if ids else out.min(0)

Q = float(os.environ.get("Q", 2)); rw, rh = int(W*4/3*Q), int(HH*4/3*Q)      # Q=2: son pikselin iki kati
EL, YAW, DIST, FF = np.radians(48), np.radians(32), 2.9, 247.
AIM, SCR = f3(0, .15, -.62), (110, 113)
cam = AIM+DIST*f3(np.sin(YAW)*np.cos(EL), np.cos(YAW)*np.cos(EL), np.sin(EL))
fw = AIM-cam; fw /= np.linalg.norm(fw); rt = np.cross(fw, f3(0, 0, 1)); rt /= np.linalg.norm(rt); dn = np.cross(fw, rt)
gy, gx = np.mgrid[0:rh, 0:rw].astype(np.float32); gx = (gx+.5)*W/rw; gy = (gy+.5)*HH/rh
D = (fw+((gx-SCR[0])/FF)[..., None]*rt+((gy-SCR[1])/FF)[..., None]*dn).reshape(-1, 3).astype(np.float32); D /= np.linalg.norm(D, axis=1, keepdims=True)
def march(o, d, t0, t1, n, hit=.0012, soft=0):
    t = np.full(len(d), t0, np.float32); live = np.arange(len(d)); res = np.ones(len(d), np.float32); ok = np.zeros(len(d), bool)
    for _ in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(soft*h/t[live], 0, 1))
        ok[live] = h < hit; t[live] += np.maximum(h*.8, hit*.5); live = live[(h >= hit) & (t[live] < t1)]
        if not len(live): break
    return t, ok, res
O = np.broadcast_to(cam, D.shape); t, ok, _ = march(O, D, 1.0, 5.2, 90)
P = (O+D*t[:, None])[ok]; ident = scene(P, True).argmin(0); n = np.zeros_like(P); e = .0022
for v in np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], np.float32): n += v*scene(P+v*e)[:, None]
n /= np.linalg.norm(n, axis=1, keepdims=True)
S = -rt*.50-dn*.36-fw*.90; S /= np.linalg.norm(S)                                # isik sol ustten
sh = march(P+n*.010, np.broadcast_to(S, P.shape), .012, 1.6, 45, .0008, 16)[2]
ao = np.ones(len(P), np.float32)
for h, k in ((.02, 5), (.05, 3.2), (.11, 1.6)): ao -= k*np.clip(h-scene(P+n*h), 0, .05)*.8
ao = np.clip(ao, .15, 1)
dif = np.clip(n@S, 0, 1)*sh; fill = np.clip(n@(rt*.8-fw*.6), 0, 1)
v = np.clip(dif*.78+ao*(.13+.19*fill), 0, 1)
SK = [(0, "#120a08"), (.14, "#3a2014"), (.34, "#83502f"), (.56, "#c08250"), (.78, "#eab980"), (1, "#ffeac0")]
HR = [(0, "#0d0605"), (.18, "#32170c"), (.5, "#7a4220"), (.8, "#c07f42"), (1, "#f0be7c")]
CL = [(0, "#17120f"), (.16, "#4a3d33"), (.4, "#97846c"), (.7, "#dccba9"), (1, "#fffbea")]
WD = [(0, "#0b0605"), (.16, "#2c160c"), (.42, "#6e3d1d"), (.72, "#b0702f"), (1, "#e0a862")]
col = np.zeros((len(P), 3))
for i, st in enumerate((SK, SK, HR, CL, WD, CL)):
    k = ident == i; col[k] = c.ramp(np.clip(v[k]*(1.4 if st is CL else 1), 0, 1), st)
k = ident == 4; x, y, z = P[k].T; beam = abs(z) < .0785; u, w2 = np.where(beam, x, z), np.where(beam, z+y*1.3, x+y*1.3)
gr = np.sin(w2*150+4*np.sin(u*3.1)+2*np.sin(u*7+w2*30))*.5+np.sin(w2*330+3*np.sin(u*5))*.35; col[k] *= (1+.09*gr)[:, None]
hv = S-D[ok]; hv /= np.linalg.norm(hv, axis=1, keepdims=True); sp = np.clip((n*hv).sum(1), 0, 1)**26*sh; k = ident < 2; col[k] += (sp[k]*.14)[:, None]*np.array([1, .9, .7])
fade = np.clip((P[:, 2]+2.35)/.75, .30, 1); k = ident == 4; col[k] *= fade[k, None]    # dibe dogru karanlik
img = np.zeros((rh*rw, 3)); img[ok] = col; img = img.reshape(rh, rw, 3); al = ok.astype(float).reshape(rh, rw)

# ==== gok, bulut isigi, koy ====
HZ = 240
c.vgrad(0, H, [(0, "#050507"), (.58, "#07080d"), (.66, "#101a2a"), (.72, "#25425c"), (.775, "#5e8796"), (.82, "#d9c98e"), (.84, "#f3dc98"), (1, "#f3dc98")])
def cloud(cy, amp, th, lit, dark, a):
    n1 = c.noise(4.2, 11)*.62+c.noise(1.8, 4)*.38; e = cy+amp*(c.noise(200, 12)-.5)*2; m = np.clip((n1-.5)*4+1-abs(c.Y-e)/th, 0, 1); m = c.blur(m, .8)
    b = c.blur(m, 1.6); g = np.clip(.38+(b-c.shift(b, 0, 3))*1.2+(n1-.5)*.8, 0, 1); c.fill(m, c.ramp(g, [(0, dark), (.5, lit), (1, "#fff6cf")]), a)
cloud(201, 5, 6, "#3d5a70", "#142336", .75)
cloud(213, 5, 6, "#8d9a92", "#35566c", .9)
cloud(224, 4, 5, "#ecca84", "#7f8a80", .95)
# uzak daglar
for pts, a, b in (([(0, 234), (18, 232), (46, 234), (70, 236), (104, 236), (134, 232), (160, 227), (184, 224), (208, 226)], "#7f98a0", "#c9c19a"), ([(0, 228), (14, 227), (30, 231), (50, 236), (70, 239.5), (92, 241), (208, 241)], "#3d5560", "#7c8478"), ([(208, 232), (190, 233), (172, 236), (152, 238), (130, 241), (208, 241)], "#4a5f63", "#8b8d78")):
    m = c.poly(list(curve(pts))+[(pts[-1][0], 242), (pts[0][0], 242)]); c.fill(m, c.ramp((c.Y-225)/16, [(0, a), (1, b)]))
# deniz
c.vgrad(HZ, 288, [(0, "#f0dca0"), (.08, "#a9c4b4"), (.3, "#5f99a4"), (.6, "#3a7386"), (1, "#234a5a")])
c.fill((c.Y > HZ)*np.clip((c.noise(.5, 9)-.56)*6, 0, 1)*np.clip(1.2-abs(c.X-104)/90, .15, 1)*np.clip(1.4-(c.Y-HZ)/36, 0, 1), "#fbe7ae", .55)
# kiyi: sagda genis, sola dogru incelir
sho = [(208, 256), (190, 259), (168, 264), (140, 270), (112, 276), (80, 281), (44, 285), (0, 287)]
m = c.poly(list(curve(sho))+[(0, 289), (208, 289)])
c.fill(m, c.ramp((c.Y-256)/32, [(0, "#b08a58"), (.3, "#85603c"), (.7, "#4f3725"), (1, "#22160f")])); c.px *= 1+((c.noise(.6, 4)-.5)*.35*m)[..., None]
c.fill(c.stroke(sho, .8), "#e8dcae", .7)
OCH = [(0, "#1d130f"), (.35, "#5a3a26"), (.65, "#a9784a"), (1, "#f0cf94")]
def boat(x, y, k, s):   # suda yuzer
    T = lambda q: [(x+a*k*s, y+b*k) for a, b in q]
    c.fill(c.blur(c.poly(T([(-28, 4), (24, 4), (26, 9), (6, 14), (-20, 12)])), 1), "#12303c", .65)
    rim = [(-31, -10), (-22, -6), (-6, -3.6), (10, -3.6), (22, -5.5), (30, -8.5)]; far = [(30, -8.5), (20, -8.6), (4, -8.2), (-14, -8.6), (-31, -10)]
    hull = c.poly(T(list(curve(rim))+list(curve([(30, -8.5), (28, 0), (23, 5), (8, 6.4), (-10, 6), (-21, 4), (-28, -3), (-31, -10)])))); ins = c.poly(T(list(curve(rim))+list(curve(far))))
    c.solid(hull, OCH, L2, 7*k)
    for d in (3, 6): c.fill(c.stroke(T([(a*(1-.012*d), b+d) for a, b in rim]), .5*k)*hull, "#2a1911", .6)
    c.fill(ins, "#2a1a14")
    for a in (-14, 2, 15): c.fill(c.poly(T([(a-2, -8.6), (a+1.4, -8.6), (a+2.4, -3.8), (a-1.4, -3.8)])), "#b98d59")
    c.fill(c.stroke(T(far), .9*k), "#c39a66"); c.fill(c.stroke(T([(-31, -13), (-30, -8), (-27, -1)]), 1.7*k), "#e3c188")
    return lambda: c.fill(c.stroke(T(rim), 1.5*k), "#ecd09a")
def man(x, y, h, parts, hd, shadow=True):
    p = lambda q: [(x+a*h, y+b*h)+tuple(w*h for w in r) for a, b, *r in q]
    if shadow: c.fill(c.blur(c.poly(p([(-.1, 0), (.16, -.02), (.95, .10), (.80, .16), (.1, .06)])), .5), "#130b08", .6)
    for q, st in parts: c.solid(c.stroke(p(q)), st, L2, .09*h)
    X, Y = p([hd])[0]; c.solid(c.ellipse(X, Y, .062*h, .078*h), [(0, "#2a150c"), (.5, "#8a5634"), (1, "#e2ac78")], L2, 2)
    c.fill(c.ellipse(X+.012*h, Y-.028*h, .066*h, .056*h), "#24130c")
SH = [(0, "#4d463e"), (.5, "#b3a68c"), (1, "#fff4d2")]; TR = [(0, "#101820"), (.5, "#39404a"), (1, "#7c838a")]; OC = [(0, "#2c1a10"), (.5, "#7c5030"), (1, "#cf9a5e")]; AR = [(0, "#3a1e12"), (.5, "#9a6239"), (1, "#e8b47e")]
rim = boat(62, 266, .95, 1)
# teknede ayakta duran, uzun kurekle iten balikci
man(76, 260.5, 26, [([(-.08, 0, .08), (-.06, -.24, .09), (-.02, -.46, .14)], OC), ([(.10, 0, .08), (.08, -.24, .09), (.02, -.46, .14)], OC), ([(0, -.46, .20), (.03, -.62, .20), (.06, -.76, .21)], SH)], (.10, -.90), False)
c.fill(c.stroke([(70, 233, 1), (90, 268, 1.2)], smooth=False), "#d8b27a")
man(76, 260.5, 26, [([(.0, -.76, .085), (-.10, -.88, .07), (-.14, -1.0, .055)], SH), ([(.12, -.76, .085), (.24, -.66, .07), (.22, -.52, .055)], SH)], (.10, -.90), False); rim()
# kiyida sirti donuk balikci
man(166, 281, 31, [([(-.11, 0, .075), (-.09, -.24, .085), (-.04, -.48, .13)], TR), ([(.10, 0, .075), (.08, -.24, .085), (.04, -.48, .13)], TR), ([(0, -.46, .19), (-.01, -.62, .20), (-.02, -.78, .22)], SH), ([(-.11, -.79, .09), (-.21, -.66, .075), (-.14, -.53, .055)], SH), ([(.08, -.79, .09), (.17, -.65, .075), (.13, -.50, .055)], SH)], (-.03, -.925))
c.mul(np.clip((c.Y-276)/16, 0, 1), .6)

# ==== hac tuvale yerlesir ====
hh = HH*SS; up = lambda g: np.asarray(Image.fromarray(g.astype(np.float32)).resize((c.W, hh), Image.BILINEAR), float)
a = np.zeros((c.H, c.W)); I = np.zeros((c.H, c.W, 3)); a[:hh] = up(al)
I[:hh] = np.stack([up(img[..., i]) for i in range(3)], -1)/np.maximum(a[:hh, :, None], .02)
c.fill(np.clip(a, 0, 1), np.clip(I, 0, 1))
c.save("christ")
