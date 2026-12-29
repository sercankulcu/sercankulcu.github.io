"""Enigmatic Elements in a Landscape (1934) uzerine: Vermeer acik ovada sovalesinin basinda; ortulu figur, kule, selviler, denizci giysili cocuk ve dadisi."""
import numpy as np
from scipy.ndimage import map_coordinates, zoom
from kit import Canvas, SS, curve, rgb
c = Canvas(228, 278, seed=31)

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
def facecol(q, base, lip="#b8453a", smile=.0, brow="#2c1810", look=0., blush=.6):
    mx, y, fr = abs(q[:, 0]), q[:, 1], q[:, 2] > .3; col = np.tile(rgb(base), (len(q), 1))
    def t(m, k, a=1.): nonlocal col; m = (np.clip(m, 0, 1)*fr*a)[:, None]; col = col*(1-m)+rgb(k)*m
    t(np.exp(-((mx-.38)/.2)**2-((y+.24)/.17)**2), "#dd8263", blush); cy = y-smile*mx**1.5
    t(np.clip((1-(mx/.27)**2-((cy+.538)/.11)**2)*5, 0, 1), lip, .95)
    t(np.clip((1-(mx/.20)**2-((cy+.525)/.045)**2)*5, 0, 1), "#fff4e4" if smile > .3 else "#4a1a16", .95)
    t(np.exp(-((y-(.275-1.5*(mx-.30)**2))/.040)**2)*(mx > .09)*(mx < .52), brow, .95)
    t(np.exp(-((mx-.275)/.19)**2-((y-.03)/.12)**2), "#7a4a36", .45)
    t(np.clip((1-((mx-.275)/.165)**2-((y+.02)/.075)**2)*4, 0, 1), "#f4ead8"); t(np.clip((1-((q[:, 0]-look*.05-np.sign(q[:, 0])*.275)/.075)**2-((y+.015)/.085)**2)*4, 0, 1), "#20140f")
    ly = .005+.055*np.sqrt(np.clip(1-((mx-.275)/.19)**2, 0, 1)); t(np.exp(-((y-ly)/.026)**2)*(abs(mx-.28) < .20), "#1c0d0a")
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
# ---- parlak gok ve bulutlar ----
H = 182
c.fill(np.ones_like(c.X), c.ramp((c.Y+(c.noise(8, 60)-.5)*10)/H, [(0, "#2f5f86"), (.25, "#5e92a6"), (.5, "#a9c0a8"), (.72, "#eedd96"), (.9, "#fff0b0"), (1, "#fff6cc")]))
glow = np.exp(-((c.X-66)/70)**2-((c.Y-140)/60)**2); c.fill(np.clip(glow, 0, 1), "#fff8d2", .75)
def cloud(blobs, a=1.):
    d = sum(np.exp(-((c.X-x)/rx)**2-((c.Y-y)/ry)**2) for x, y, rx, ry in blobs); n = c.noise(7, 9)*.6+c.noise(3, 4)*.3+c.noise(1.2, 1.6)*.14; z = d+(n-.52)*1.1
    m = np.clip((z-.52)*3.2, 0, 1); v = np.clip(c.light(z*13, (-.55, .15, .6))*.75+.22-.0*c.Y, 0, 1); c.fill(m*a, c.ramp(v, [(0, "#6f7f92"), (.35, "#b3a98f"), (.65, "#f3dca0"), (1, "#fffbe4")]))
cloud([(150, 34, 46, 13), (190, 48, 40, 14), (112, 44, 30, 9), (218, 30, 24, 12)]); cloud([(30, 70, 34, 8), (60, 78, 26, 6), (6, 64, 18, 8)], .9); cloud([(128, 100, 32, 5), (92, 106, 22, 3.6), (160, 96, 18, 4)], .7)
# ---- uzak tepeler, yikintilar ----
for pts, a, b in (([(0, 166), (24, 160), (52, 164), (90, 171), (130, 174), (170, 170), (228, 164)], "#a9a88f", "#d6c794"), ([(0, 176), (40, 173), (84, 177), (140, 179), (228, 175)], "#8b7a58", "#c2a66c")):
    m = c.poly(list(curve(pts))+[(228, 188), (0, 188)]); n = np.clip(c.light(c.noise(2, 4)*5, (-.7, -.4, .5))*.8+.1, 0, 1); c.fill(m, c.ramp(n, [(0, a), (1, b)]))
ST = [(0, "#3b2a26"), (.35, "#8a5f3e"), (.62, "#cf9e60"), (.85, "#f5d690"), (1, "#fff3c4")]; LL = (-.80, -.35, .50)
W1, W2 = c.noise(2)-.5, c.noise(2)-.5
def ragged(m, a=2.): return map_coordinates(m, [(c.Y+W1*a)*SS, (c.X+W2*a)*SS], order=1)
def stone(m, r=6, dark=1.): c.solid(m, ST, LL, r, bump=c.noise(1.4)*1.3+c.noise(.5)*.35); c.mul(m, dark)
sh = lambda pts, a=.55: c.fill(c.blur(c.poly(pts), .9)*(c.Y > H-2), "#5b4030", a)
def cave(x, y, wd, h, sky=False):
    a = np.linspace(np.pi, 0, 14); m = c.poly([(x+np.cos(q)*wd/2, y+wd*.5-np.sin(q)*wd*.5) for q in a]+[(x+wd/2, y+h), (x-wd/2, y+h)]); c.fill(m, SKY if sky else c.ramp((c.X-x)/wd+.5, [(0, "#241a1c"), (1, "#5f4433")]))
SKY = c.px.copy()
stone(ragged(c.poly([(4, 186), (5, 160), (10, 156), (14, 160), (18, 152), (26, 150), (31, 156), (38, 154), (42, 163), (52, 166), (54, 186)]), 3), 7); cave(17, 166, 8, 21, True); cave(33, 168, 9, 19, True); cave(47, 173, 5, 14)
# zemin 2B taban; ayrintisi isinlarla gelir
c.vgrad(H, 278, [(0, "#e3c47c"), (1, "#8a5c36")], (c.Y >= H).astype(float))
# ---- kule ve selviler (sagda, uzakta) ----
T0 = c.poly([(168, 192), (169, 92), (167, 90), (167, 84), (197, 84), (197, 90), (195, 92), (196, 192)]); stone(ragged(T0, 1.), 13)
c.fill(ragged(c.poly([(168, 92), (196, 92), (196, 94.5), (168, 94.5)]), .8), "#4a3228", .55); j = (np.sin(c.Y*1.9) > .93)*T0*(c.Y > 95); c.mul(j, .82)
c.solid(c.poly([(165, 85), (182, 66), (199, 85)]), [(0, "#4a2018"), (.5, "#a5522f"), (1, "#eda566")], LL, 7); c.fill(c.poly([(181.5, 67), (182.5, 67), (182.5, 60), (181.5, 60)]), "#3b2a26")
for x, y, wd, h in ((177, 101, 6, 12), (188, 124, 5, 10), (176, 146, 5, 10), (184, 172, 9, 20)): cave(x, y, wd, h)
stone(ragged(c.poly([(196, 192), (196, 160), (206, 157), (213, 162), (222, 159), (232, 164), (232, 192)]), 2.4), 7, .86); cave(212, 171, 9, 21)
def cypress(x, y, h, wd):
    t = np.linspace(0, 1, 30); pr = np.sin(np.pi*np.clip(t*.93+.07, 0, 1)**.62)**.8*wd/2; ys = y-h*t; le = 1.1*np.sin(t*4+x)
    m = ragged(c.poly(list(zip(x-pr+le, ys))+list(zip(x+pr+le, ys))[::-1]), 3); v = np.clip(.5-(c.X-x)/wd*.8+(c.noise(1.6, .5)-.5)*1.1, 0, 1); c.fill(m, c.ramp(v, [(0, "#0a1412"), (.5, "#1c382c"), (1, "#6f8448")]))
for q in ((157, 191, 86, 14), (147, 190, 62, 11), (206, 193, 74, 13), (217, 193, 50, 10), (60, 187, 30, 6), (67, 187.5, 22, 5)): cypress(*q)

w = World((0, 1.36, 9.5), (0, 1.36, 0), 545, 112, H, (-.74, .44, .50)); w.haze = (rgb("#f3dc9a"), 34)
n2 = lambda p, a, b: np.sin(p[:, 0]*a+2*np.sin(p[:, 1]*b))*np.sin(p[:, 1]*a*.8+2*np.sin(p[:, 0]*b+p[:, 2]*b))
def ground(p):
    x, z = p[:, 0], p[:, 2]; f = np.clip((9.5-z)/9, .3, 9); a = np.sin(x*1.3+1.7*np.sin(z*.8))*np.sin(z*1.1+1.9*np.sin(x*.7)); b = np.sin(x*15+3*np.sin(z*6))*np.sin(z*21+3*np.sin(x*8)); far = np.clip((z+16)/8, .0, 1)
    s = sum(np.exp(-((z-zc)/dz)**4)*np.clip((x-x0)*2, 0, 1)*.42 for x0, zc, dz in ((3.2, -15.5, 1.6),)); return rgb("#cf9f5e")*(1+.10*a+.10*b/f**1.4*far)[:, None]*(1-s)[:, None]
w.ground = ground
def part(o, R, fn, cen, rad, col): o = np.array(o, float); w.add(lambda p: fn((p-o)@R), o+R@np.array(cen), rad, col if isinstance(col, str) else (lambda p: col((p-o)@R)))
sym = lambda q: np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1)
wood = lambda k: lambda q: rgb(k)*(1+.13*np.sin(q[:, 1]*60+4*np.sin(q[:, 0]*6)))[:, None]

# ---- Vermeer: taburede, sirti bize donuk, sagdaki sovaleye resim yapiyor ----
VO, VR = np.array([-.48, 0, .55]), rot(150)
part(VO, VR, lambda q: smooth([np.maximum(np.hypot(q[:, 0], q[:, 2])-.21, abs(q[:, 1]-.50)-.025)]+[cap(q, (.13*a, .48, .13*b), (.20*a, .02, .20*b), .022, .018) for a in (-1, 1) for b in (-1, 1)], .01), (0, .27, 0), .40, wood("#6b4326"))
def doublet(q):
    a = sym(q); d = smooth([ell(q, (0, .78, 0), (.19, .25, .145)), ell(q, (0, 1.0, .02), (.215, .19, .14)), cap(a, (0, 1.12, .02), (.18, 1.09, .02), .07, .085)], .06)
    d = un(d, smooth([cap(a, (.205, 1.08, .02), (.285, .84, .08), .088, .076), cap(a, (.285, .84, .08), (.20, .78, .34), .070, .050)], .03), .03); return d-.010*np.sin(np.arctan2(q[:, 0], q[:, 2])*14)*(q[:, 1] < 1.1)
def slash(q):
    arm = abs(q[:, 0]) > .215; u = np.where(arm, q[:, 2]*13+q[:, 0]*6, np.arctan2(q[:, 0], -q[:, 2]+.05)*3.6); s = (abs(u % 1-.5) < .17) & (q[:, 1] < 1.09) & (q[:, 1] > .64); return np.where(s[:, None], rgb("#efe6cd"), rgb("#23212a"))
part(VO, VR, doublet, (0, .85, .08), .52, slash)
def hose(q): a = sym(q); return smooth([ell(q, (0, .56, .02), (.23, .12, .19)), cap(a, (.10, .57, .06), (.15, .56, .36), .125, .115)], .06)-.010*np.sin(q[:, 0]*50)
part(VO, VR, hose, (0, .56, .15), .46, "#26232c")
part(VO, VR, lambda q: smooth([cap(sym(q), (.15, .50, .40), (.17, .12, .36), .062, .045)], .02), (0, .3, .38), .34, "#b8452f")
part(VO, VR, lambda q: ell(sym(q), (.175, .045, .42), (.052, .045, .125)), (0, .05, .42), .30, "#1d1917")
part(VO, VR, lambda q: np.maximum(cap(q, (-.10, 1.145, .02), (.10, 1.145, .02), .062), -9), (0, 1.14, .02), .18, "#f2ead6")
HO, HQ, k = VO+VR@np.array([0, 1.34, .05]), VR@rot(-8, 8), .132
w.add(lambda p: face((p-HO)@HQ/k)*k, HO, 1.35*k, lambda p: facecol((p-HO)@HQ/k, "#d9a27a"))
w.add(lambda p: (lambda q: un(bob(q), ell(q, (0, -.72, -.42), (.80, .62, .46)), .2)-.02*np.sin(q[:, 0]*16+2*np.sin(q[:, 1]*5)))((p-HO)@HQ/k)*k*.9, HO, 1.8*k, lambda p: haircol((p-HO)@HQ/k, "#2a160e", "#6b3c20", "#b87a42"))
w.add(lambda p: (lambda q: un(ell(q, (.10, .92, -.14), (1.12, .40, 1.10)), ell(q, (0, .62, -.10), (.92, .30, .98)), .1))((p-HO)@HQ@rot(0, 0, -8)/k)*k*.9, HO, 1.7*k, "#1d1b22")
for s in (-1, 1): part(VO, VR, lambda q, s=s: ell(q, (.19*s, .785, .40), (.046, .036, .060)), (.19*s, .785, .40), .08, "#e0ab82")
# firca (sag elde) ve sovale
hand = VO+VR@np.array([-.19, .80, .44])
EO, ER = np.array([.34, 0, -.42]), rot(-24)
w.add(lambda p: cap(p, hand-np.array([.03, .02, -.03]), EO+ER@np.array([-.16, 1.02, .10]), .009, .007), (hand+EO+np.array([0, 1, 0]))/2, .5, "#e8c07a")
part(EO, ER, lambda q: np.minimum.reduce([cap(sym(q), (.06, 1.92, -.10), (.36, 0, .16), .026), cap(q, (0, 1.80, -.12), (0, 0, -.62), .024), box(q, (0, .70, .10), (.40, .022, .05), .005)]), (0, .95, -.1), 1.12, wood("#8a5a30"))
part(EO, ER, lambda q: box(q, (0, 1.10, .055), (.35, .36, .018), .004, rot(0, -7)), (0, 1.1, .05), .55, lambda q: np.where((np.maximum(abs(q[:, 0])/.335, abs(q[:, 1]-1.10)/.345) < 1)[:, None] & (q[:, 2:3] > .0), np.stack([np.interp(q[:, 1]+.02*np.sin(q[:, 0]*14), (.8, .93, .95, 1.1, 1.4), [rgb(h)[i] for h in ("#a8743e", "#c9995a", "#fbeab0", "#d9d6a6", "#6f9bab")]) for i in range(3)], -1)*np.where((abs(q[:, 0]-.13)+.10*np.clip(q[:, 1]-.95, 0, 1) < .045) & (q[:, 1] < 1.28) & (q[:, 1] > .90), .32, 1)[:, None], rgb("#d8c7a0")))

# ---- ortulu figur (solda, geride) ----
DO, DR = np.array([-1.75, 0, -2.0]), rot(38)
def shroud(q):
    y = q[:, 1]; a = np.arctan2(q[:, 0], q[:, 2]); zc = .10*np.sin(np.clip(y, 0, 2)*1.5)-.02; R = np.interp(y, (0, .15, .7, 1.2, 1.5, 1.72, 1.95), (.47, .37, .285, .265, .225, .13, .02)); f = .028*np.sin(a*9+2.2*np.sin(y*2.3))+.014*np.sin(a*17+y*5)
    b = np.maximum((np.hypot(q[:, 0], (q[:, 2]-zc)*1.15)-R-f*np.clip(1.8-y, .1, 1))*.7, np.maximum(-y, y-1.9)); h = ell(q, (0, 1.80, .13), (.150, .205, .175))-.010*np.sin(a*11+y*8)
    return un(un(b, h, .16), cap(q, (.05, 1.22, .16), (.0, 1.10, .42), .075, .055), .10)*.85
part(DO, DR, shroud, (0, 1, .05), 1.20, "#f0e6cc")

# ---- denizci giysili cocuk: elinde cember ve kemik ----
CO, CR = np.array([1.34, 0, 1.45]), rot(-34); G = .92
def kid(f, cen, rad, col): w.add(lambda p: f((p-CO)@CR/G)*G, CO+CR@np.array(cen)*G, rad*G, col if isinstance(col, str) else (lambda p: col((p-CO)@CR/G)))
kid(lambda q: smooth([cap(sym(q), (.065, .46, 0), (.075, .08, 0), .046, .034)], .01), (0, .27, 0), .32, lambda q: np.where(q[:, 1:2] < .22, rgb("#f1ead8"), rgb("#e0ab82")))
kid(lambda q: ell(sym(q), (.078, .04, .035), (.042, .042, .085)), (0, .04, .03), .16, "#241d1c")
kid(lambda q: smooth([cap(sym(q), (.06, .62, 0), (.078, .42, 0), .080, .080)], .04), (0, .5, 0), .24, "#2f4a78")
def blouse(q): a = sym(q); return smooth([ell(q, (0, .75, 0), (.135, .19, .105)), cap(a, (0, .89, 0), (.10, .87, 0), .05, .056), cap(a, (.125, .86, 0), (.19, .70, .05), .050, .044), cap(a, (.19, .70, .05), (.20, .64, .19), .042, .032)], .035)-.004*np.sin(q[:, 1]*50)
kid(blouse, (0, .75, .05), .34, lambda q: np.where((((q[:, 1:2] > .80) & (abs(q[:, 0:1]) < .125) & ((q[:, 2:3] < 0) | (abs(q[:, 0:1]) < .02+.9*(q[:, 1:2]-.80)))) | (abs(q[:, 1:2]-.605) < .018)), rgb("#2f4a78"), rgb("#f4eedd")))
kid(lambda q: ell(sym(q), (.20, .635, .215), (.028, .032, .036)), (0, .63, .2), .26, "#e0ab82")
KO, KQ, kk = CO+CR@np.array([0, 1.07, .01])*G, CR@rot(20, 6), .118*G
w.add(lambda p: face((p-KO)@KQ/kk)*kk, KO, 1.35*kk, lambda p: facecol((p-KO)@KQ/kk, "#eab890", "#b8584a", .2)); w.add(lambda p: bob((p-KO)@KQ/kk*1.06)/1.06*kk, KO, 1.6*kk, lambda p: haircol((p-KO)@KQ/kk, "#20130e", "#4a2c1c", "#8a5a36"))
w.add(lambda p: (lambda q: np.minimum(ell(q, (0, .98, -.16), (.96, .30, .98)), np.maximum(np.hypot(q[:, 0], q[:, 2]+.14)-.86, abs(q[:, 1]-.78)-.12)))((p-KO)@KQ/kk)*kk*.9, KO, 1.7*kk, lambda p: np.where((((p-KO)@KQ/kk)[:, 1:2] < .90), rgb("#2f4a78"), rgb("#f4eedd")))
kid(lambda q: np.hypot(np.hypot(q[:, 1]-.36, (q[:, 2]-.26)*1.0)-.345, q[:, 0]-.225)-.014, (.225, .36, .26), .40, "#8a4a26")
def bone(q): u = q-np.array([-.21, .66, .23]); d = cap(u, (0, -.12, .02), (0, .20, .0), .017); return np.minimum(d, np.minimum.reduce([ell(u, (s*.022, y, .01), (.030, .028, .026)) for s in (-1, 1) for y in (-.135, .215)]))
kid(bone, (-.21, .70, .23), .24, "#fff4d6")

# ---- dadi: yerde oturur, sirti bize donuk ----
NO, NR = np.array([.70, 0, 1.62]), rot(196); F = 1.
def nurse(f, cen, rad, col): w.add(lambda p: f((p-NO)@NR/F)*F, NO+NR@np.array(cen)*F, rad*F, col)
nurse(lambda q: (smooth([ell(q, (0, .13, .12), (.37, .20, .44)), ell(q, (0, .22, .0), (.225, .18, .19))], .10)-.013*np.sin(np.arctan2(q[:, 0], q[:, 2]-.1)*15+3*q[:, 1]))*.8, (0, .15, .1), .60, "#59688c")
def bodice(q): a = sym(q); return smooth([ell(q, (0, .46, 0), (.155, .22, .12)), ell(q, (0, .62, .02), (.175, .15, .12)), cap(a, (0, .72, .02), (.14, .69, .02), .055, .065), cap(a, (.165, .67, .02), (.225, .46, .10), .060, .052), cap(a, (.225, .46, .10), (.08, .40, .30), .050, .040)], .04)-.006*np.sin(q[:, 1]*44+q[:, 0]*20)
nurse(bodice, (0, .55, .05), .42, "#59688c")
nurse(lambda q: np.minimum(np.maximum(abs(ell(q, (0, .43, .0), (.168, .20, .135)))-.004, abs(q[:, 1]-.40)-.028), np.maximum(ell(q, (.0, .30, -.16), (.05, .13, .06)), -9)), (0, .37, -.05), .27, "#f6efde")
nurse(lambda q: cap(q, (0, .74, .02), (0, .84, .035), .044), (0, .8, .03), .12, "#dba67e")
NH, NQ, nk_ = NO+NR@np.array([0, .945, .06])*F, NR@rot(12, 22), .122*F
w.add(lambda p: face((p-NH)@NQ/nk_)*nk_, NH, 1.35*nk_, "#dba67e"); w.add(lambda p: un(bob((p-NH)@NQ/nk_*1.05)/1.05, ell((p-NH)@NQ/nk_, (0, .10, -1.05), (.36, .34, .30)), .12)*nk_, NH, 1.7*nk_, lambda p: haircol((p-NH)@NQ/nk_))
w.add(lambda p: ell((p-NH)@NQ/nk_, (0, 1.02, -.22), (.66, .36, .70))*nk_, NH, 1.7*nk_, "#fbf5e6")
w.render(c, keyc=(1.10, .94, .68), amb=(.38, .42, .50))
c.save("enigmatic")
