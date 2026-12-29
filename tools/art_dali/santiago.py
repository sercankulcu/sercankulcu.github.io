"""Santiago El Grande (1957) uzerine: alttan gorulen saha kalkmis beyaz at, Aziz Yakup, hac, mavi kaburgali kubbe."""
import numpy as np
from PIL import Image
from kit import Canvas, SS, curve
W, H = 208, 288
c = Canvas(W, H, seed=9); L2 = (-.55, -.62, .56)
f3 = lambda *a: np.array(a, np.float32)

# ==== uc boyutlu model: a ileri (ekranda sol), s yan (bize dogru), z yukari ====
def cap(p, a, b, ra, rb):
    a, b = f3(*a), f3(*b); d = b-a; q = p-a; t = np.clip(q@d/(d@d), 0, 1)
    return np.sqrt(((q-t[:, None]*d)**2).sum(1))-(ra+(rb-ra)*t)
def ell(p, m, r, ax=None):
    q = p-f3(*m)
    if ax is not None: q = q@ax
    r = f3(*r); k = np.sqrt(((q/r)**2).sum(1)); return (k-1)*k/np.maximum(np.sqrt(((q/r**2)**2).sum(1)), 1e-5)
def smin(a, b, k):
    h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def frame(up, side=(0, 1, 0)):   # sutunlar: eksen, yan, dik
    u = f3(*up); u /= np.linalg.norm(u); s = f3(*side); s = s-u*(s@u); s /= np.linalg.norm(s); return np.stack([u, s, np.cross(u, s)], 1)
def chain(p, pts, k=.03):
    d = None
    for (a, b) in zip(pts[:-1], pts[1:]):
        e = cap(p, a[:3], b[:3], a[3], b[3]); d = e if d is None else smin(d, e, k)
    return d
TR = frame((.64, 0, .77))                       # govde ekseni; 3. sutun sirt ya da karin yonu
HO, HF = f3(1.05, .01, 1.66), frame((.93, .10, -.36))   # bas
if HF[2, 2] < 0: HF[:, 2] *= -1
KNEES = []
def leg(p, pts, hind):
    d = chain(p, pts[:-1], .045); (a, s, z, r), (a2, s2, z2, r2) = pts[-2], pts[-1]
    for q in pts[2:-1]: d = smin(d, ell(p, q[:3], (q[3]*1.22,)*3), .03)          # eklem kemikleri
    e = f3(a2-a, s2-s, z2-z); return smin(d, cap(p, (a, s, z), f3(a, s, z)+e*.62, r*.92, r*1.0), .02)
NEARF = [(.84, .17, .64, .125), (1.02, .23, .655, .092), (1.24, .31, .70, .058), (1.15, .36, .39, .040), (1.02, .39, .29, .05)]
FARF = [(.86, -.16, .66, .12), (1.05, -.20, .77, .088), (1.27, -.23, .90, .056), (1.47, -.24, .67, .039), (1.52, -.24, .52, .05)]
NEARH = [(.05, .12, .02, .205), (.31, .20, -.19, .122), (.05, .21, -.54, .066), (.13, .22, -.91, .046), (.26, .22, -1.03, .06)]
FARH = [(.03, -.12, .0, .20), (.26, -.18, -.24, .118), (-.10, -.20, -.53, .064), (-.10, -.21, -.91, .045), (.02, -.21, -1.05, .06)]
LEGS = (NEARF, FARF, NEARH, FARH)
def horse(p):
    q = p.copy(); q[:, 1] = abs(q[:, 1])
    d = smin(ell(p, (.54, 0, .63), (.46, .285, .325), TR), ell(p, (.10, 0, .10), (.33, .245, .275), TR), .20)
    d = smin(d, ell(p, (.35, 0, .33), (.34, .255, .275), TR), .16)
    d = smin(d, ell(p, (.76, 0, .87), (.24, .235, .29), TR), .14)
    d = smin(d, cap(p, (.30, 0, .72), (.56, 0, 1.06), .10, .085), .16)             # sirt, cidago
    d = smin(d, ell(q, (.0, .12, .03), (.27, .145, .23), TR), .08)                 # sagri
    d = smin(d, ell(q, (.76, .165, .84), (.25, .095, .15), frame((.30, 0, -.35))), .06)   # omuz
    d = smin(d, ell(q, (.94, .085, .80), (.10, .095, .14)), .06)                   # gogus kaslari
    d = d+.016*np.exp(-(q[:, 1]/.022)**2)*(p[:, 0] > .86)*(p[:, 2] < 1.0)          # gogus olugu
    n = chain(p, [(.74, 0, 1.02, .225), (.86, 0, 1.33, .165), (1.00, 0, 1.60, .112), (1.06, 0, 1.66, .10)], .10)
    n = smin(n, cap(p, (.90, 0, 1.02), (1.04, 0, 1.40), .13, .075), .09); d = smin(d, n, .10)
    for i, l in enumerate(LEGS): d = smin(d, leg(p, l, i > 1), .07 if i < 2 else .15)
    # aksilik cizgileri: kaburgalar hafifce belli olur
    x = (p-f3(.54, 0, .63))@TR; d = d-.0035*np.sin(x[:, 0]*48)*np.exp(-(x[:, 0]/.24)**2)*np.clip(q[:, 1]*5-.6, 0, 1)
    h = (p-HO)@HF/1.15; g = h.copy(); g[:, 1] = abs(g[:, 1])*1.18
    e = cap(g, (0, 0, .0), (.49, 0, -.005), .114, .074); e = smin(e, ell(g, (.13, .035, -.075), (.135, .070, .108)), .05)   # yanak
    e = smin(e, ell(g, (.51, 0, -.012), (.082, .070, .066)), .05); e = smin(e, ell(g, (.47, 0, -.070), (.055, .040, .034)), .03)
    e = smin(e, ell(g, (.165, .092, .040), (.050, .024, .030)), .022); e = smin(e, cap(g, (.20, .078, -.012), (.42, .060, -.004), .010, .008), .03)
    e = smin(e, ell(g, (.545, .058, .012), (.030, .020, .026)), .02); e = e+.010*np.exp(-((g[:, 2]+.040)/.008)**2)*np.clip((h[:, 0]-.38)*20, 0, 1)
    for s in (1, -1): e = smin(e, ell(h, (-.045, .062*s, .150), (.032, .030, .095)), .02)
    return smin(d, e*1.15, .06)
def hoof(p):
    d = None
    for l in LEGS:
        a, b = f3(*l[-2][:3]), f3(*l[-1][:3]); u = (b-a)/np.linalg.norm(b-a); m = a+(b-a)*.72
        e = np.maximum(cap(p, m, b+u*.03, .050, .078), (p-b)@u); d = e if d is None else np.minimum(d, e)
    return d
def lock(p, pts, tw): return chain(p, pts, .02)
MANE = []
for i in range(12):
    t = i/11; a, z = 1.01-.36*t**.8, 1.86-.62*t; k = (.24+.06*np.sin(i*2.4))*(1-.5*t); w = .07*np.sin(i*1.9); s = .030*(-1)**i
    MANE.append([(a, s, z, .040), (a-k*.40, s*2+.02, z+.07+w*.5, .032), (a-k*.85, s*2.4+.03, z+.02+w, .021), (a-k*1.3, s*2, z+.06+w*1.6, .003)])
MANE.append([(1.03, .02, 1.84, .036), (1.17, .06, 1.86, .030), (1.31, .09, 1.77, .006)])   # percem
TAIL = []
for i in range(7):
    q = (i-3)/3; TAIL.append([(-.17, .015*q, .15, .042), (-.38, .05*q, .25+.05*q, .040), (-.60, .09*q, .10+.09*q, .036), (-.74+.08*q, .11*q, -.18+.10*q, .024), (-.88+.10*q, .12*q, -.44+.16*q+.05*(-1)**i, .003)])
def hairs(p): return np.minimum.reduce([lock(p, m, i) for i, m in enumerate(MANE+TAIL)])
# binici: ust beden biraz geriye yaslanir
def lean(p): q = p.copy(); q[:, 0] += .12*np.clip((p[:, 2]-.85)/.32, 0, 1); return q
def robe(p):
    p = lean(p)
    x, y, z = p.T; f = .013*np.sin(a_(p)*6+z*7)+.013*np.sin(x*44+z*17+2*np.sin(z*6))*np.clip((1.0-z)*4, .25, 1)
    d = smin(ell(p, (.24, 0, .82), (.18, .20, .16)), cap(p, (.27, 0, .92), (.33, 0, 1.17), .145, .145), .08)
    d = smin(d, cap(p, (.33, -.14, 1.20), (.33, .15, 1.20), .078, .078), .06)
    d = smin(d, chain(p, [(.24, .13, .78, .135), (.52, .33, .68, .112), (.42, .37, .36, .142)], .05), .06)
    d = smin(d, chain(p, [(.33, .17, 1.21, .080), (.30, .28, 1.50, .064)], .03), .05)          # yukari kalkan kolun yeni
    d = smin(d, chain(p, [(.34, -.15, 1.18, .076), (.52, -.19, 1.03, .064), (.70, -.11, 1.12, .054)], .03), .05)
    return np.maximum(d-f, .27-z)*.85
def a_(p): return np.arctan2(p[:, 1], p[:, 0]-.28)
def cape(p):   # ruzgarda acilan pelerin
    x, y, z = p.T; t = np.clip((.28-x)/.95, 0, 1); y0 = .02+.05*np.sin(t*5)
    m = 1.21+.20*t-.38*t*t+.06*np.sin(t*7)+(.030+.03*t)*np.sin(y*19+t*4)-.30*(1-t)**6*0
    lim = np.maximum(np.maximum(abs(y-y0)-(.15+.22*t), x-.22), -.62+.10*np.sin(y*9)-x)
    return np.maximum(abs(z-m+.35*abs(y-y0)*(1-t))-.018, lim)*.45
HD = f3(.40, .02, 1.485); HX = frame((.86, .10, .50))   # yukari bakan bas: eksen yuzun yonu
if HX[2, 2] < 0: HX[:, 2] *= -1
def skin(p):
    p = lean(p)
    q = (p-HD)@HX/1.12; d = ell(q, (0, 0, 0), (.098, .078, .105)); d = smin(d, ell(q, (.092, 0, -.015), (.026, .016, .030)), .02); d = smin(d, cap(p, (.33, 0, 1.24), (.38, .01, 1.43), .055, .050), .03)
    d = np.minimum(d, chain(p, [(.30, .27, 1.46, .046), (.30, .28, 1.55, .044), (.32, .15, 1.83, .031), (.32, .12, 1.90, .046)], .02))
    d = np.minimum(d, chain(p, [(.70, -.11, 1.12, .034), (.80, -.06, 1.17, .036)], .02))
    return np.minimum(d, chain(p, [(.43, .40, .30, .044), (.41, .41, .19, .040), (.53, .43, .13, .030)], .02))
def beard(p):
    p = lean(p)
    q = (p-HD)@HX/1.12; w = .004*np.sin(q[:, 1]*160+q[:, 2]*60)
    d = smin(ell(q, (-.030, 0, .030), (.098, .092, .100)), ell(q, (-.075, 0, -.07), (.055, .078, .085)), .03)
    d = np.minimum(d, smin(ell(q, (.045, 0, -.088), (.055, .058, .050)), ell(q, (.055, 0, -.135), (.032, .036, .060)), .03)); return d+w
# hac ve Isa: kendi eksen takimi
E, AZ = np.radians(28), np.radians(32)
KH = f3(np.sin(AZ), np.cos(AZ), 0); k_ = f3(*(KH*np.cos(E)))-f3(0, 0, np.sin(E)); r_ = f3(-np.cos(AZ), np.sin(AZ), 0); u_ = KH*np.sin(E)+f3(0, 0, np.cos(E))
CU = f3(.16, 0, .99); CU /= np.linalg.norm(CU); CS = r_*.95+k_*.30; CS = CS-CU*(CS@CU); CS /= np.linalg.norm(CS); CN = np.cross(CS, CU); CN *= np.sign(CN@k_)
CO, CM = f3(.20, .12, 1.90), np.stack([CS, CN, CU], 1)     # yan, on, yukari
def box(q, m, r): e = abs(q-f3(*m))-f3(*r); return np.sqrt((np.maximum(e, 0)**2).sum(1))+np.minimum(e.max(1), 0)-.004
def wood(p): q = (p-CO)@CM; return np.minimum(box(q, (0, 0, .42), (.020, .018, .56)), box(q, (0, 0, .78), (.34, .018, .020)))
def christ(p):
    q = (p-CO)@CM; h = ell(q, (.015, .085, .845), (.041, .043, .052)); q[:, 0] = abs(q[:, 0])
    d = smin(ell(q, (0, .055, .70), (.070, .042, .085)), ell(q, (0, .048, .56), (.050, .036, .085)), .05)
    d = smin(d, chain(q, [(.055, .060, .745, .033), (.18, .052, .785, .027), (.315, .038, .82, .021)], .02), .03)
    d = smin(d, chain(q, [(.032, .050, .50, .036), (.026, .090, .32, .026), (.016, .045, .13, .017), (.018, .085, .08, .015)], .02), .03)
    return np.minimum(smin(d, cap(q, (0, .06, .76), (.0, .08, .83), .02, .02), .02), h)
def loin(p):
    q = (p-CO)@CM; return np.maximum(ell(q, (0, .055, .49), (.072, .058, .085)), -(q[:, 2]-.435))-.004*np.sin(q[:, 2]*150+q[:, 0]*60)
PARTS = [horse, hoof, hairs, robe, cape, skin, beard, wood, christ, loin]
BOX = [((-.32, -.42, -1.10), (1.84, .48, 2.0)), ((-.10, -.35, -1.12), (1.62, .48, .66)), ((-.92, -.16, -.45), (1.30, .16, 2.02)), ((-.10, -.34, .26), (.82, .54, 1.62)), ((-.76, -.42, .85), (.32, .46, 1.46)),
       ((.10, -.24, .08), (.90, .48, 1.98)), ((.10, -.13, 1.24), (.60, .16, 1.68)), ((-.22, -.28, 1.70), (.80, .56, 2.95)), ((-.22, -.28, 1.90), (.80, .56, 2.95)), ((.05, -.10, 2.2), (.60, .45, 2.6))]
def scene(p, ids=False):
    out = np.empty((len(PARTS), len(p)), np.float32)
    for i, (lo, hi) in enumerate(BOX):
        g = np.sqrt((np.maximum(np.maximum(f3(*lo)-p, p-f3(*hi)), 0)**2).sum(1)); k = g < .05; out[i] = g+.03
        if k.any(): out[i, k] = PARTS[i](p[k])
    return out if ids else out.min(0)

# ==== kamera: asagidan yukari ====
Q = 1.5; rw, rh = int(W*4/3*Q), int(H*4/3*Q); DIST, FF, SCR, AIM = 5., 325., (108, 128), f3(.55, 0, .55)
cam = AIM+DIST*k_
def proj(p): d = f3(*p)-cam; z = -(d@k_); return SCR[0]+FF*(d@r_)/z, SCR[1]-FF*(d@u_)/z
gy, gx = np.mgrid[0:rh, 0:rw].astype(np.float32); gx = (gx+.5)*W/rw; gy = (gy+.5)*H/rh
D = (-k_+((gx-SCR[0])/FF)[..., None]*r_-((gy-SCR[1])/FF)[..., None]*u_).reshape(-1, 3).astype(np.float32); D /= np.linalg.norm(D, axis=1, keepdims=True)
def march(o, d, t0, t1, n, hit=.0016, soft=0):
    t = np.full(len(d), t0, np.float32); live = np.arange(len(d)); res = np.ones(len(d), np.float32); ok = np.zeros(len(d), bool)
    for _ in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(soft*h/t[live], 0, 1))
        ok[live] = h < hit; t[live] += np.maximum(h*.85, hit*.6); live = live[(h >= hit) & (t[live] < t1)]
        if not len(live): break
    return t, ok, res
t, ok, _ = march(np.broadcast_to(cam, D.shape), D, 3.2, 7.6, 80)
P = (cam+D*t[:, None])[ok].astype(np.float32); idd = scene(P, True).argmin(0); n = np.zeros_like(P); e = .003
for v in np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], np.float32): n += v*scene(P+v*e)[:, None]
n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6)
S = -r_*.58+u_*.52+k_*.62; S = (S/np.linalg.norm(S)).astype(np.float32)
sh = march(P+n*.014, np.broadcast_to(S, P.shape), .015, 1.4, 34, .001, 12)[2]*.84+.16
ao = np.ones(len(P), np.float32)
for h, k in ((.03, 4), (.09, 2.2), (.18, 1.1)): ao -= k*np.clip(h-scene(P+n*h), 0, .09)*.8
ao = np.clip(ao, .15, 1); dif = np.clip(n@S, 0, 1)*sh; fill = np.clip(n@(r_*.75-u_*.45+k_*.3), 0, 1)
v = np.clip(dif*.80+ao*(.13+.17*fill), 0, 1)
WH = [(0, "#0e1c3a"), (.16, "#2f4876"), (.36, "#7188af"), (.58, "#b4c2d3"), (.78, "#e6e6df"), (1, "#fffdf2")]
MN = [(0, "#1a2c50"), (.2, "#536c95"), (.5, "#a9b8ca"), (.8, "#ece8da"), (1, "#fffcec")]
RB = [(0, "#1f1a26"), (.18, "#59483f"), (.42, "#a88e6c"), (.72, "#dfcfa8"), (1, "#fff6d8")]
CP = [(0, "#2a1418"), (.2, "#5c2f28"), (.45, "#a05c3c"), (.75, "#d49a62"), (1, "#f6d49c")]
SK = [(0, "#1a0f12"), (.18, "#5a3426"), (.45, "#ad7450"), (.75, "#e5b288"), (1, "#ffe6c0")]
HR = [(0, "#0e0809"), (.3, "#3c2418"), (.7, "#7c5232"), (1, "#c39662")]
HV = [(0, "#17141c"), (.3, "#4f4644"), (.7, "#a08d78"), (1, "#e2cfae")]
WD = [(0, "#140a0a"), (.3, "#43241a"), (.7, "#7d4e2a"), (1, "#c08c50")]
CH = [(0, "#3a2320"), (.2, "#8a5c42"), (.45, "#d6a47a"), (.75, "#f7d6ac"), (1, "#fff3d8")]
col = np.zeros((len(P), 3))
for i, st in enumerate((WH, HV, MN, RB, CP, SK, HR, WD, CH, WH)):
    k = idd == i; col[k] = c.ramp(v[k], st)
hv = S-D[ok]; hv /= np.linalg.norm(hv, axis=1, keepdims=True); sp = np.clip((n*hv).sum(1), 0, 1)**22*sh
k = idd == 0; col[k] += (sp[k]*.07)[:, None]
# kosum: gogus kayisi, burun ve yanak kayislari; goz, burun deligi
G = (P-HO)@HF/1.15; strap = k & (abs(P[:, 2]-.93+.05*(P[:, 0]-.7)) < .021) & (P[:, 0] > .30) & (P[:, 0] < 1.10) & (P[:, 1] > .07) & (P[:, 0] < 1.02)
nose = k & (G[:, 0] > .02) & (G[:, 2] < .16) & (G[:, 2] > -.24) & (G[:, 0] < .70) & ((abs(G[:, 0]-.34) < .012) | ((abs(G[:, 0]-.055-.10*G[:, 2]) < .012) & (P[:, 2] > 1.48)) | ((abs(G[:, 2]-.0) < .010) & (G[:, 0] > .055) & (G[:, 0] < .34) & (abs(G[:, 1]) > .05)))
for m in (strap, nose): col[m] = c.ramp(v[m], [(0, "#1c0b0a"), (.4, "#6e2c1c"), (1, "#c97a44")])
eye = np.sqrt(((G-f3(.172, .100, .040))**2*f3(1, .5, 2)).sum(1)); m = k & (eye < .036); col[m] = c.ramp(np.clip((eye[m]-.022)/.014, 0, 1), [(0, "#120c12"), (.6, "#241a22"), (1, "#8a8a9a")])
no = np.sqrt(((G-f3(.560, .060, .010))**2*f3(1, .4, 1.6)).sum(1)); m = k & (no < .022); col[m] = np.array([.16, .12, .18])
img = np.zeros((rh*rw, 3)); img[ok] = col; img = img.reshape(rh, rw, 3); al = ok.astype(float).reshape(rh, rw)

# ==== kubbe: iki yone donen kaburgalar kesisir, aralari istiridye gibi cukur ====
AX, AY = proj(CO+CU*.80); AY -= 2; X, Y = c.X-AX, (c.Y-AY)*.74; rho = np.hypot(X, Y)+1; phi = np.arctan2(X, Y); NN = 9
lr = np.log(rho/10)*.80; ua, ub = phi*NN/np.pi/1.0+lr, phi*NN/np.pi-lr
fa, fb = ua-np.floor(ua), ub-np.floor(ub); cell = rho*np.pi/NN; bowl = np.sin(np.pi*fa)*np.sin(np.pi*fb)
da, db = np.minimum(fa, 1-fa)*cell*.78, np.minimum(fb, 1-fb)*cell*.78; wr = .7+rho*.017
rib = np.maximum(np.clip(1-(da/wr)**2, 0, 1), np.clip(1-(db/wr)**2, 0, 1))
z = -bowl**.7*np.minimum(cell, 34)*.27+np.sqrt(rib)*wr*.9
l = np.clip(c.light(c.blur(z, .3), (-.5, -.62, .60)), 0, 1)
g = np.clip(l*.80+.30*np.exp(-rho/34)+.02, 0, 1)
c.px = c.ramp(g, [(0, "#071638"), (.22, "#123872"), (.45, "#2766ac"), (.66, "#4f97cf"), (.85, "#a4d1e8"), (1, "#eef8f6")])
c.fill(rib*(.25+.35*np.clip(l, 0, 1)), "#c4e2ee"); far = np.clip((c.Y-60)/190, 0, 1)
puff = c.noise(7, 14)*.6+c.noise(2.6, 5)*.4
sky = c.ramp(np.clip(far*.75+(puff-.5)*1.1, 0, 1), [(0, "#5fa3d3"), (.5, "#a9d2e4"), (.8, "#eef0df"), (1, "#fff6da")])
win = np.clip((bowl-.30)*4, 0, 1)*np.clip((rho-62)/45, 0, 1); c.fill(win*.88, sky)                 # aralardan gorunen aydinlik gok
c.fill(np.clip((c.Y-178)/66, 0, 1)**1.2*.95, "#eef0de")
rays = np.clip((np.sin(np.arctan2(c.X-AX, c.Y-AY)*21)+.35*np.sin(np.arctan2(c.X-AX, c.Y-AY)*57)-.25)*1.5, 0, 1)
c.fill(rays*np.exp(-np.hypot(c.X-AX, c.Y-AY)/26)*.75, "#fff3c0"); c.fill(np.exp(-(np.hypot(c.X-AX, c.Y-AY)/15)**2)*.6, "#fff6d2")

# ==== deniz ve kayalik kiyi ====
HZ = 252
c.vgrad(HZ, 288, [(0, "#bcd9da"), (.10, "#6fa9c4"), (.4, "#2f74a4"), (1, "#123a68")])
c.fill((c.Y > HZ)*np.clip((c.noise(.5, 9)-.56)*6, 0, 1), "#e8f1e4", .5)
def rocks(top, base, seed_hi):
    m = c.poly(top); zz = c.noise(4, 5)*16+c.noise(1.4, 1.8)*5; vv = np.clip(c.light(zz, (-.6, -.6, .5))*.8+.08-(c.Y-top[1][1])/110, 0, 1)
    c.fill(m, c.ramp(vv, [(0, "#0d0d16"), (.4, "#33303a"), (.7, "#7a6a5c"), (1, "#e0c79c")])); return m
rocks([(208, 253), (196, 249), (186, 250), (176, 253), (160, 254), (208, 256)], 0, 0)
rocks([(-2, 262), (10, 260), (24, 263.5), (40, 265), (52, 269), (66, 275), (84, 280), (108, 283), (134, 284), (160, 281), (182, 275), (198, 271), (212, 269), (212, 290), (-2, 290)], 0, 0)

# ==== bulut: yaseminden patlayip ati kaldiran sutun ====
fx, fy = 112, 262; hx, hy = proj((.14, .0, -1.0))
def puffs(bl, seed, bright=1.):
    m = np.zeros_like(c.X); zz = np.zeros_like(c.X)
    for x, y, r in bl:
        d2 = ((c.X-x)**2+((c.Y-y)*1.12)**2)/r**2; b = np.sqrt(np.clip(1-d2, 0, 1))*r; zz = np.maximum(zz, b)
        m = np.maximum(m, np.clip((1-np.sqrt(d2))*r*1.6, 0, 1))
    zz = c.blur(zz, .5)+c.noise(3, 3.4)*3.4+c.noise(1.2, 1.4)*.35
    c.fill(c.blur(m, .35), c.ramp(np.clip(c.light(zz, L2)*.86+.14, 0, 1)*bright, [(0, "#33507e"), (.3, "#7d97ba"), (.55, "#c9d3da"), (.8, "#fbf2dc"), (1, "#fffdf2")]))
# dort yaprakli yasemin denizin ustunde acik durur
fy = 265; c.fill(c.blur(c.ellipse(fx, fy+5, 21, 5), 1.2), "#0f2f58", .6)
for an in (262, 172, 352, 82):
    ar = np.radians(an); br = np.radians(np.linspace(0, 360, 40, False)); u = .60+.44*np.cos(br); w = .36*np.sin(br)*(.62+.5*u)
    m = c.poly([(fx+17*(p*np.cos(ar)-q*np.sin(ar)), fy+9.5*(p*np.sin(ar)+q*np.cos(ar))) for p, q in zip(u, w)], True)
    c.mul(c.blur(c.shift(m, .5, .9), .5), .55); c.solid(m, [(0, "#7388ad"), (.4, "#c9d3da"), (.7, "#faf4e2"), (1, "#fffef6")], L2, 3.4)
    c.fill(c.stroke([(fx+17*p*np.cos(ar), fy+9.5*p*np.sin(ar), w) for p, w in ((.2, .9), (.5, .7), (.85, .2))]), "#a9b9c9", .6)
c.solid(c.ellipse(fx, fy, 3, 2), [(0, "#8a6a1c"), (1, "#ffe88a")], L2, 1.6)
rg = np.random.default_rng(4)
stem = [(fx+(hx-fx)*(i/13)+rg.uniform(-1, 1)*(2+i*.25), fy-3-(fy-hy-10)*(i/13), 2.6+4.6*(i/13)+rg.uniform(0, 1.4)) for i in range(14)]
puffs(stem, 1, .96)
puffs([(hx+a, hy+b, r) for a, b, r in ((-47, 6, 6), (-37, 1, 9), (-24, -4, 14), (-6, -8, 13), (13, -7, 16), (31, -2, 11), (43, 4, 8), (-30, 7, 8), (-13, 6, 12), (6, 8, 9), (22, 7, 12), (-52, 9, 3.5), (52, 8, 4))], 2)

# ==== at ve binici ====
up = lambda g: np.asarray(Image.fromarray(g.astype(np.float32)).resize((c.W, c.H), Image.BILINEAR), float)
a = up(al); I = np.stack([up(img[..., i]) for i in range(3)], -1)/np.maximum(a[..., None], .02); c.fill(np.clip(a, 0, 1), np.clip(I, 0, 1))
# gogus kayisindaki istiridye kabugu
sx, sy = proj((.985, .125, .93)); T = lambda q: [(sx+x, sy+y) for x, y in q]
fan = [(-1.7, -4.6), (1.7, -4.6), (6.2, -1.6), (7.0, 2.2), (4.6, 5.6), (0, 7.0), (-4.6, 5.6), (-7.0, 2.2), (-6.2, -1.6)]
sm = c.poly(T(fan), True); c.mul(c.blur(c.shift(sm, 1.2, 1.4), .7)*a, .45); ang = np.arctan2(c.X-sx, c.Y-sy+5.2)
c.solid(sm, [(0, "#5c3418"), (.4, "#b97b3a"), (.7, "#ecc079"), (1, "#fff2c8")], L2, 5, bump=.55*np.cos(ang*15))
c.solid(c.poly(T([(-3.2, -5.4), (3.2, -5.4), (2.4, -3.4), (-2.4, -3.4)])), [(0, "#7a4a22"), (1, "#f4d592")], L2, 1.4)
# arka toynaklari orten on bulutlar
puffs([(hx+a, hy+b, r) for a, b, r in ((-17, 5, 8), (-4, 3, 9), (9, 4, 7), (21, 6, 9), (-28, 9, 6), (2, 10, 8), (32, 9, 5))], 3)

# ==== kiyida pelerinli kucuk figur ====
gx0, gy0 = 27, 282
c.fill(c.blur(c.poly([(gx0-3, gy0), (gx0+4, gy0-1), (gx0+24, gy0+3), (gx0+20, gy0+5)]), .6), "#06060c", .7)
body = c.poly([(gx0-6.6, gy0+1.4), (gx0-6, gy0-6), (gx0-6, gy0-14), (gx0-5, gy0-19.5), (gx0-2.6, gy0-22), (gx0-2.6, gy0-25), (gx0-.2, gy0-27.6), (gx0+2.6, gy0-26), (gx0+3.1, gy0-22.4), (gx0+5.6, gy0-19.5), (gx0+6, gy0-12), (gx0+7.5, gy0-5), (gx0+9.4, gy0+1.2), (gx0+1, gy0+2)], True)
c.solid(body, RB, L2, 5, bump=.42*np.sin((c.X-gx0)*1.45+(c.Y-gy0)*.16)*np.clip((c.Y-gy0+20)/8, 0, 1))
c.fill(c.stroke([(gx0-2.4, gy0-20.5), (gx0, gy0-19.6), (gx0+2.7, gy0-20.5)], .7), "#5b4a3e", .7)
c.save("santiago")
