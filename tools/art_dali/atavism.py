"""Atavism at Twilight (1933) uzerine: Millet'nin koylu cifti alacakaranlikta; erkek kurukafa, basindan el arabasi, kadinin sirtindan sopa cikar."""
import numpy as np
from scipy.ndimage import zoom
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 222, seed=12)

# ---- mesafe alani takimi (x sag, y yukari, z bize) ----
nz = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def rot(yaw=0, pitch=0, roll=0):
    a, b, g = np.radians([yaw, pitch, roll]); Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]]); return np.array([[np.cos(g), -np.sin(g), 0], [np.sin(g), np.cos(g), 0], [0, 0, 1]])@Ry@Rx
def ell(p, o, r):
    q = p-np.array(o); r = np.array(r); a = np.linalg.norm(q/r, axis=-1); b = np.linalg.norm(q/r**2, axis=-1); return a*(a-1)/np.maximum(b, 1e-6)
def cap(p, a, b, ra, rb=None):
    rb = ra if rb is None else rb; a, b = np.array(a, float), np.array(b, float); t = np.clip((p-a)@(b-a)/((b-a)@(b-a)), 0, 1); return np.linalg.norm(p-a-t[..., None]*(b-a), axis=-1)-(ra+(rb-ra)*t)
def box(p, o, h, r=.0, R=None):
    q = p-np.array(o, float); q = abs(q if R is None else q@R)-np.array(h, float)+r; return np.linalg.norm(np.maximum(q, 0), axis=-1)+np.minimum(q.max(-1), 0)-r
def un(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b+(a-b)*h-k*h*(1-h)
def cut(a, b, k): return -un(-a, b, k)
class World:
    def __init__(s, eye, at, foc, cx, cy, key): s.eye, s.foc, s.cx, s.cy, s.o = np.array(eye, float), foc, cx, cy, []; s.ground = None; s.haze = (rgb("#c9b48a"), 1e9); s.key = nz(np.array(key, float)); f = nz(np.array(at, float)-s.eye); r = nz(np.cross(f, [0, 1, 0])); s.cam = np.stack([r, np.cross(r, f), f])
    def add(s, fn, cen, rad, col, cast=True): s.o.append((fn, np.array(cen, float), rad, col if callable(col) else (lambda p, k=rgb(col): np.tile(k, (len(p), 1))), cast))
    def dist(s, p, who=False, cast=False):
        best = np.full(len(p), 9.); w = np.full(len(p), -1)
        for i, (fn, cen, rad, _, ca) in enumerate(s.o):
            if cast and not ca: continue
            b = np.linalg.norm(p-cen, axis=-1)-rad; d = b.copy(); m = (b < .2) & (b < best)
            if m.any(): d[m] = fn(p[m])
            k = d < best; best[k] = d[k]; w[k] = i
        return (best, w) if who else best
    def render(s, c, keyc=(1.0, .93, .80), amb=(.42, .46, .56), K=2, far=16):
        gy, gx = np.mgrid[0:c.h*K, 0:c.w*K]/K+.25; D = nz(np.stack([(gx-s.cx)/s.foc, -(gy-s.cy)/s.foc, np.ones_like(gx)], -1).reshape(-1, 3)@s.cam)
        tg = np.where(D[:, 1] < -1e-4, -s.eye[1]/np.minimum(D[:, 1], -1e-4), 1e9)   # duz zemin: isin nerede yere deger
        t = np.full(len(D), .5); live = np.arange(len(D)); hit = np.zeros(len(D), bool)
        for _ in range(120):
            d = s.dist(s.eye+D[live]*t[live, None]); t[live] += d*.85; h = d < .0014; hit[live[h]] = True; live = live[~h & (t[live] < np.minimum(far, tg[live]))]
            if not len(live): break
        G = ~hit & (tg < 300); hit |= G; t[G] = tg[G]; g = G[hit]
        p = s.eye+D[hit]*t[hit, None]; _, who = s.dist(p, True); who[g] = -2; e = .0022; n = nz(np.stack([s.dist(p+np.eye(3)[i]*e)-s.dist(p-np.eye(3)[i]*e) for i in range(3)], -1)); n[g] = (0, 1, 0)
        sh = np.ones(len(p)); u = .015
        for _ in range(36): sh = np.minimum(sh, np.clip(7*s.dist(p+n*.006+s.key*u, cast=True)/u+.35, 0, 1)); u *= 1.155
        ao = np.clip(1-1.5*sum((h-s.dist(p+n*h))*w for h, w in ((.03, 2.2), (.09, 1.5), (.25, .6))), .2, 1)
        al = np.zeros((len(p), 3))
        for i, o in enumerate(s.o):
            m = who == i
            if m.any(): al[m] = o[3](p[m])
        if g.any(): al[g] = s.ground(p[g])
        k = np.clip(n@s.key, 0, 1)*sh; sky = .62+.38*n[:, 1]
        v = al*(k[:, None]*np.array(keyc)+(sky*ao)[:, None]*np.array(amb)+(np.clip(-n[:, 1], 0, 1)*ao*.18)[:, None]*np.array([1, .75, .5])); fo = 1-np.exp(-np.maximum(t[hit]-6, 0)/s.haze[1])[:, None]; v = v*(1-fo)+s.haze[0]*fo
        img = np.zeros((len(D), 3)); a = hit.astype(float); img[hit] = np.where(v > .8, .8+.2*np.tanh((v-.8)/.2), v)
        a, img = a.reshape(gx.shape), img.reshape(gx.shape+(3,)); f = SS//K; A = np.clip(zoom(a, f, order=1), 0, 1); I = zoom(img*a[..., None], (f, f, 1), order=1)
        c.px = c.px*(1-A[..., None])+I; return A


# ---- insan basi: q birimi 1 = k metre ----
def face(q):
    m = q.copy(); m[..., 0] = abs(m[..., 0])
    d = un(ell(q, (0, .36, -.12), (.74, .80, .88)), ell(q, (0, -.16, .12), (.55, .87, .68)), .15)
    d = un(d, ell(q, (0, -.88, .50), (.16, .14, .16)), .26); d = un(d, ell(m, (.35, -.17, .47), (.22, .20, .22)), .16); d = un(d, ell(m, (.25, -.48, .36), (.20, .26, .26)), .16)
    d = cut(d, ell(m, (.27, .03, .93), (.19, .11, .20)), .14); d = un(d, ell(m, (.27, .19, .635), (.22, .055, .10)), .11)
    d = un(d, ell(m, (.275, .005, .575), (.165, .125, .165)), .035); d = un(d, cap(q, (0, .17, .72), (0, -.25, .95), .050, .074), .09)
    d = un(d, ell(m, (.085, -.275, .86), (.055, .048, .075)), .045); d = un(d, ell(q, (0, -.53, .62), (.25, .20, .17)), .12)
    d = un(d, ell(m, (.055, -.487, .79), (.135, .046, .062)), .03); return un(d, ell(q, (0, -.585, .785), (.145, .058, .068)), .025)
def facecol(q, base, lip="#b8453a", smile=.0, brow="#2c1810", look=0., blush=.6, shut=False):
    mx, y, fr = abs(q[:, 0]), q[:, 1], q[:, 2] > .3; col = np.tile(rgb(base), (len(q), 1))
    def t(m, k, a=1.): nonlocal col; m = (np.clip(m, 0, 1)*fr*a)[:, None]; col = col*(1-m)+rgb(k)*m
    t(np.exp(-((mx-.38)/.2)**2-((y+.24)/.17)**2), "#dd8263", blush); cy = y-smile*mx**1.5
    t(np.clip((1-(mx/.27)**2-((cy+.538)/.11)**2)*5, 0, 1), lip, .95)
    t(np.clip((1-(mx/.20)**2-((cy+.525)/.045)**2)*5, 0, 1), "#fff4e4" if smile > .3 else "#4a1a16", .95)
    t(np.exp(-((y-(.275-1.5*(mx-.30)**2))/.040)**2)*(mx > .09)*(mx < .52), brow, .95)
    t(np.exp(-((mx-.275)/.19)**2-((y-.03)/.12)**2), "#7a4a36", .45)
    if not shut: t(np.clip((1-((mx-.275)/.165)**2-((y+.02)/.075)**2)*4, 0, 1), "#f4ead8"); t(np.clip((1-((q[:, 0]-look*.05-np.sign(q[:, 0])*.275)/.075)**2-((y+.015)/.085)**2)*4, 0, 1), "#20140f")
    ly = .005-.055*shut+.055*(1-1.6*shut)*np.sqrt(np.clip(1-((mx-.275)/.19)**2, 0, 1)); t(np.exp(-((y-ly)/.026)**2)*(abs(mx-.28) < .20), "#1c0d0a")
    t(np.exp(-((mx-.075)/.04)**2-((y+.33)/.03)**2), "#5a261c", .9); return col
wave = lambda q: np.arctan2(q[..., 0]-.12, q[..., 1]+.45)*7+1.1*np.sin(q[..., 2]*3.4+q[..., 1]*2.2)+.5*np.sin(q[..., 1]*5-q[..., 2]*3)
def bob(q):
    d = ell(q, (0, .42, -.13), (.88, .88, 1.0))
    for s in (-1, 1): d = un(d, ell(q, (.70*s, -.12, -.24), (.27, .54, .46)), .16)
    d = un(d, ell(q, (0, -.35, -.72), (.62, .55, .40)), .2); return cut(d, ell(q, (.03, -.27, .98), (.60, .86, .86)), .06)-.02*np.sin(wave(q)*3)-.009*np.sin(wave(q)*8)
def haircol(q, lo="#1c100c", mid="#4a2a1a", hi="#8f5a34"): g = wave(q); return c.ramp(np.clip(.42+.18*np.sin(g*3)+.18*np.sin(g*8), 0, 1), [(0, lo), (.5, mid), (1, hi)])
def smooth(parts, k=.03):
    d = parts[0]
    for x in parts[1:]: d = un(d, x, k)
    return d
# ---- alacakaranlik gogu, uzak daglar, sari kayalar ----
H = 116; wv = (c.noise(6, 60)-.5)*18
c.fill(np.ones_like(c.X), c.ramp((c.Y+wv)/H, [(0, "#16243c"), (.3, "#2f4460"), (.55, "#6d6a78"), (.75, "#c28a62"), (.9, "#efb864"), (1, "#fbdc8c")]))
st = c.noise(1.8, 34); c.fill(np.clip((st-.58)*3, 0, 1)*(c.Y < H), "#2a2f46", .45); st = c.noise(1.5, 30); c.fill(np.clip((st-.62)*3, 0, 1)*np.clip((c.Y-40)/50, 0, 1)*(c.Y < H), "#ffcf86", .5)
for pts, a, b in (([(0, 100), (40, 104), (90, 109), (140, 107), (186, 101), (222, 104), (256, 98), (288, 102)], "#5b5568", "#8a7268"), ([(100, 116), (150, 112), (200, 110), (240, 106), (288, 109)], "#4a3c42", "#7a5a48")):
    m = c.poly(list(curve(pts))+[(288, 122), (pts[0][0], 122)]); n = np.clip(c.light(c.noise(2, 4)*6, (-.7, -.4, .5))*.8+.1, 0, 1); c.fill(m, c.ramp(n, [(0, a), (1, b)]))
RK = [(0, "#2b1c1c"), (.3, "#6b3d22"), (.55, "#b87430"), (.8, "#eeb252"), (1, "#ffe19a")]
def rock(pts, hue=1., r=14):
    m = c.poly(pts, True); z = c.noise(5, 4)*16+c.noise(2, 1.4)*5+c.noise(.7)*1.2; c.solid(m, RK, (-.72, -.42, .5), r, bump=z*.8); c.mul(m, hue); return m

w = World((0, 1.08, 6.0), (0, 1.08, 0), 548, 146, H, (-.78, .42, .52)); w.haze = (rgb("#d9a066"), 26)
n2 = lambda p, a, b: np.sin(p[:, 0]*a+2*np.sin(p[:, 1]*b))*np.sin(p[:, 1]*a*.8+2*np.sin(p[:, 0]*b+p[:, 2]*b))
def ground(p):
    x, z = p[:, 0], p[:, 2]; a = np.sin(x*2.1+1.7*np.sin(z*1.3))*np.sin(z*2.7+1.9*np.sin(x*.9)); b = np.sin(x*17+3*np.sin(z*7))*np.sin(z*23+3*np.sin(x*9)); f = np.clip((6-z)/9, .15, 1)
    cr = abs(np.sin(x*1.5+1.4*np.sin(z*1.1+x*.6))*np.cos(z*1.9+1.2*np.sin(x*1.7))); cr = np.clip(1-cr/.045, 0, 1)*np.clip((z+5)/4, 0, 1)
    return rgb("#a9753f")*(1+.13*a+.09*b/f**1.5)[:, None]*(1-.6*cr)[:, None]
w.ground = ground
def part(o, R, fn, cen, rad, col): o = np.array(o, float); w.add(lambda p: fn((p-o)@R), o+R@np.array(cen), rad, col if isinstance(col, str) else (lambda p: col((p-o)@R)))
sym = lambda q: np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1)
def rough(k, a=.10, m=38): return lambda q: rgb(k)*(1+a*n2(q, m, 13)+.06*np.sin(q[:, 1]*120))[:, None]

# ---- oyuklu sari kayalar (orta uzaklik) ----
def crag(o, blobs, rad):
    o = np.array(o, float)
    def f(p):
        q = p-o; d = smooth([ell(q, b[:3], b[3:]) for b in blobs], .25); return (d+.11*np.sin(q[:, 0]*4.3+1.7*np.sin(q[:, 1]*3.1))*np.sin(q[:, 1]*5.2+1.9*np.sin(q[:, 0]*2.6))+.05*np.sin(q[:, 0]*13+2*np.sin(q[:, 1]*9))*np.sin(q[:, 1]*15+q[:, 2]*7))*.6
    w.add(f, o+np.array([0, .4, 0]), rad, lambda p: rgb("#d9963c")*(1+.12*n2(p, 9, 5)+.08*n2(p, 31, 13))[:, None])
crag((-2.45, 0, -5), [(-.5, .3, 0, .85, 1.35, .7), (.35, .2, .2, .75, .95, .6), (1.0, 0, .3, .55, .55, .5)], 2.1)
crag((2.75, 0, -6), [(.4, .2, 0, .9, 1.25, .7), (-.5, .1, .2, .6, .65, .5)], 1.9)
crag((-.05, 0, -4.5), [(0, 0, 0, .34, .30, .3), (.4, 0, .1, .2, .16, .2)], .9)
# ---- erkek: kurukafa, sapkasi elinde ----
MO, MR = np.array([-.42, 0, 0]), rot(38)
def trousers(q):
    a = sym(q); return smooth([cap(a, (.09, .88, 0), (.115, .48, .015), .110, .088), cap(a, (.115, .48, .015), (.125, .13, -.01), .088, .080), ell(q, (0, .88, 0), (.19, .13, .14))], .05)-.012*np.sin(q[:, 1]*34+q[:, 0]*22)*np.clip(1-q[:, 1], 0, 1)
part(MO, MR, trousers, (0, .5, 0), .60, rough("#5a5560"))
part(MO, MR, lambda q: un(ell(sym(q), (.13, .045, .05), (.062, .055, .155)), ell(sym(q), (.13, .075, -.05), (.055, .07, .06)), .02), (0, .05, .05), .28, "#6e4a2a")
def coat(q):
    a = sym(q); d = smooth([ell(q, (0, .98, .0), (.20, .22, .15)), ell(q, (0, 1.20, .03), (.215, .20, .15)), cap(a, (0, 1.33, .03), (.17, 1.31, .03), .07, .085)], .07)
    d = un(d, smooth([cap(a, (.20, 1.30, .03), (.295, 1.04, .05), .078, .066), cap(a, (.295, 1.04, .05), (.10, .93, .26), .064, .046)], .03), .03); return d-.009*np.sin(q[:, 1]*36+q[:, 0]*24)
part(MO, MR, coat, (0, 1.1, .05), .52, lambda q: np.where((abs(q[:, 0]) < .055+.5*np.clip(q[:, 1]-1.18, 0, 1)) [:, None] & (q[:, 2:3] > .05), rgb("#d9cdb0"), rgb("#4c5568"))*(1+.08*n2(q, 40, 13))[:, None])
part(MO, MR, lambda q: smooth([ell(sym(q), (.075, .925, .30), (.040, .030, .048)), cap(sym(q), (.06, .92, .32), (.02, .905, .345), .014, .011)], .02), (0, .92, .3), .16, "#c98f66")
HT = MO+MR@np.array([0, .885, .375]); HQ = MR@rot(8, 66)
w.add(lambda p: (lambda q: un(np.maximum(np.hypot(q[:, 0], q[:, 2]*1.1)-.165, abs(q[:, 1]-.012*np.sin(q[:, 0]*14))-.004)-.008, ell(q, (0, .04, 0), (.100, .085, .105)), .025))((p-HT)@HQ), HT, .24, lambda p: np.where((abs(((p-HT)@HQ)[:, 1:2]-.028) < .012), rgb("#7a2a20"), rgb("#3a2c26")))
part(MO, MR, lambda q: cap(q, (0, 1.32, .03), (0, 1.46, .09), .048, .044), (0, 1.4, .06), .15, "#c9b58c")
SK, SQ, SZ = MO+MR@np.array([0, 1.565, .16]), MR@rot(-10, 20, -4), .148
def skull(q):
    m = sym(q); d = un(ell(q, (0, .34, -.12), (.74, .74, .90)), ell(q, (0, -.05, .22), (.50, .45, .55)), .16); d = un(d, cap(m, (.44, -.12, .55), (.60, .0, .0), .085, .07), .08); d = un(d, ell(q, (0, -.42, .52), (.27, .24, .26)), .10)
    d = un(d, ell(m, (.28, .27, .66), (.24, .06, .12)), .08); jaw = un(cap(m, (.0, -.86, .56), (.26, -.78, .44), .115, .10), cap(m, (.26, -.78, .44), (.52, -.35, .0), .10, .075), .06)
    d = cut(d, ell(m, (.285, .03, .74), (.185, .175, .34)), .04); nose = np.maximum(ell(m, (.05, -.17, .80), (.085, .15, .22)), -9); d = cut(d, nose, .02); d = un(d, cap(q, (0, .14, .74), (0, -.0, .86), .045, .03), .03)
    th = np.minimum(np.maximum(ell(q, (0, -.56, .50), (.28, .15, .30)), -q[:, 1]-.62), np.maximum(ell(q, (0, -.66, .48), (.27, .15, .29)), q[:, 1]+.645)); return np.minimum(np.minimum(d, jaw), th)
def bone(q):
    a = rgb("#e6d3a0")*(1+.07*n2(q, 9, 5))[:, None]; g = (abs(q[:, 1]+.63) < .13) & (q[:, 2] > .35); u = np.arctan2(q[:, 0], q[:, 2]-.2)*8.5; a = np.where((g & (abs(u % 1-.5) > .40))[:, None], rgb("#5a4028"), a)
    s = (abs(q[:, 0]) < .30) & (q[:, 2] < .72) & (ell(sym(q), (.285, .03, .62), (.22, .21, .36)) < .02); return np.where(s[:, None], rgb("#2a1a14"), a)
w.add(lambda p: skull((p-SK)@SQ/SZ)*SZ*.9, SK, 1.35*SZ, lambda p: bone((p-SK)@SQ/SZ))

# ---- el arabasi: kollari kafatasinin arkasindan cikar, ustunde iki cuval ----
wood = lambda k: lambda q: rgb(k)*(1+.13*np.sin(q[:, 1]*95+q[:, 2]*60+4*np.sin(q[:, 0]*6)))[:, None]
K = .84; WR = rot(190)@rot(0, 0, -15); WO = SK+np.array([-.02, .02, -.02])-WR@np.array([-.74, .40, 0])*K   # kol uclari kafatasinin icinde
def barrow(q):
    q = q/K; a = np.stack([q[:, 0], q[:, 1], abs(q[:, 2])], -1); rail = un(cap(a, (-.74, .40, .10), (-.25, .33, .22), .022, .026), cap(a, (-.25, .33, .22), (.60, .21, .075), .026, .022), .02)
    tray = np.minimum(box(q, (-.02, .345, 0), (.33, .016, .24), .004), box(a, (-.02, .41, .25), (.36, .070, .014), .004, rot(0, -14))); brd = box(q, (.36, .47, 0), (.015, .16, .24), .004, rot(0, 0, -16))
    return np.minimum(np.minimum(np.minimum(rail, tray), brd), cap(a, (-.24, .34, .235), (-.29, .06, .26), .024, .018))*K
part(WO, WR, barrow, (-.1, .3, 0), .95, wood("#8a5a30"))
def wheel(q):
    q = q/K; x, y = q[:, 0]-.66, q[:, 1]-.205; r = np.hypot(x, y); d = np.maximum(abs(r-.178)-.022, abs(q[:, 2])-.022); g = np.arctan2(y, x); g = (g+np.pi/6) % (np.pi/3)-np.pi/6
    return np.minimum(np.minimum(d, np.maximum(np.maximum(abs(r*np.sin(g))-.013, abs(q[:, 2])-.012), r-.17)), np.maximum(r-.036, abs(q[:, 2])-.085))*K
part(WO, WR, wheel, (.61, .19, 0), .28, wood("#6b4426"))
def sack(cx, cy, rx, ry, rz, tie):
    def f(q): d = un(ell(q, (cx, cy, 0), (rx, ry, rz)), ell(q, (cx, cy-.05, 0), (rx*1.08, ry*.62, rz*1.05)), .05); d = un(d, cap(q, (cx+tie[0]*.6, cy+tie[1]*.6, 0), (cx+tie[0], cy+tie[1], 0), .045, .030), .03); d = un(d, cap(q, (cx+tie[0], cy+tie[1], 0), (cx+tie[0]*1.35, cy+tie[1]*1.32, .02), .025, .05), .015); return (d-.010*np.sin(q[:, 0]*30+4*np.sin(q[:, 1]*9)))*.85
    part(WO, WR, f, (cx, cy, 0), .42, rough("#d99a3e", .08, 60))
sack(.10, .49, .21, .16, .19, (.05, .15)); sack(-.17, .47, .15, .14, .17, (-.05, .14))

# ---- kadin: one egik, elleri cenesinde ----
FO, FR = np.array([.66, 0, .05]), rot(-52)
def skirt(q):
    r = np.array([1., 1.]); y = np.clip(q[:, 1], 0, 1); a = np.arctan2(q[:, 0], q[:, 2]+.03); R = .30-.155*y**1.2+.013*np.sin(a*13+2*np.sin(y*4))*(1.1-y); zc = .10*np.clip(y-.55, 0, 1)*1.2
    d = np.hypot(q[:, 0], (q[:, 2]-zc)*1.12)-R; return np.maximum(d*.8, np.maximum(q[:, 1]-.95, .055-q[:, 1]))
part(FO, FR, skirt, (0, .5, 0), .66, rough("#4a5a80", .08))
part(FO, FR, lambda q: np.maximum(np.hypot(q[:, 0], (q[:, 2]-.06)*1.12)-(.312-.155*np.clip(q[:, 1], 0, 1)**1.2+.012*np.sin(np.arctan2(q[:, 0], q[:, 2])*9)), np.maximum(np.maximum(q[:, 1]-.93, .24-q[:, 1]), .10-q[:, 2]))*.8, (0, .55, .2), .5, rough("#8a8a92", .06))
def jumper(q):
    a = sym(q); d = smooth([ell(q, (0, .98, .05), (.175, .16, .145)), ell(q, (0, 1.17, .12), (.195, .19, .15)), cap(a, (0, 1.29, .15), (.15, 1.26, .14), .065, .078)], .07)
    d = un(d, smooth([cap(a, (.175, 1.25, .14), (.235, 1.02, .24), .072, .060), cap(a, (.235, 1.02, .24), (.07, 1.17, .40), .056, .042)], .03), .025); return d-.008*np.sin(q[:, 1]*40+q[:, 0]*26)
part(FO, FR, jumper, (0, 1.1, .15), .48, rough("#b8402c", .08))
part(FO, FR, lambda q: un(ell(sym(q), (.028, 1.25, .425), (.026, .060, .040)), cap(sym(q), (.02, 1.28, .43), (.012, 1.34, .425), .017, .012), .02), (0, 1.27, .42), .13, "#d99e74")
part(FO, FR, lambda q: cap(q, (0, 1.27, .15), (0, 1.40, .22), .05, .046), (0, 1.33, .18), .15, "#d99e74")
part(FO, FR, lambda q: ell(sym(q), (.08, .04, .16), (.05, .045, .12)), (0, .04, .15), .22, "#5a3c26")
FH, FQ = FO+FR@np.array([0, 1.495, .27]), FR@rot(6, 26, 0); k = .132
w.add(lambda p: face((p-FH)@FQ/k)*k, FH, 1.35*k, lambda p: facecol((p-FH)@FQ/k, "#dda679", "#a34a3a", 0, blush=.6, shut=True))
def bonnet(q): d = un(ell(q, (0, .34, -.20), (.90, .92, .98)), ell(q, (0, -.30, -.52), (.70, .62, .52)), .2); return cut(d, ell(q, (0, -.30, .95), (.62, 1.0, .92)), .05)-.018*np.sin(np.arctan2(q[:, 0], q[:, 1])*14)
w.add(lambda p: bonnet((p-FH)@FQ/k)*k, FH, 1.5*k, "#e4d3ac")
# sirtindan yatay cikan uzun sopa, ucunda catal disleri
A, B = np.array([.74, 1.16, .02]), np.array([1.22, 1.30, .10]); u = nz(B-A); v = np.array([0, 0, 1.])
w.add(lambda p: smooth([cap(p, A, B, .021, .019), cap(p, B-.075*np.array([0, 1, 0]), B+.075*np.array([0, 1, 0]), .016)]+[cap(p, B+np.array([0, s, 0]), B+u*.20+np.array([0, s*1.15, 0]), .013, .007) for s in (-.075, 0, .075)], .008), (A+B)/2, .60, wood("#a8442c"))
w.render(c, keyc=(1.16, .84, .52), amb=(.34, .38, .52))
c.save("atavism")
