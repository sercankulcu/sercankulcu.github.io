"""The Angelus of Gala (1935) uzerine: Gala kendi karsisinda oturur, biri kupte sirti donuk, oteki el arabasinda; duvarda Angelus."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, zoom
from kit import Canvas, SS, curve, rgb
c = Canvas(228, 276, seed=3)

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
    def __init__(s, eye, at, foc, cx, cy, key): s.eye, s.foc, s.cx, s.cy, s.o = np.array(eye, float), foc, cx, cy, []; s.key = nz(np.array(key, float)); f = nz(np.array(at, float)-s.eye); r = nz(np.cross(f, [0, 1, 0])); s.cam = np.stack([r, np.cross(r, f), f])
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
        t = np.full(len(D), .5); live = np.arange(len(D)); hit = np.zeros(len(D), bool)
        for _ in range(120):
            d = s.dist(s.eye+D[live]*t[live, None]); t[live] += d*.85; h = d < .0014; hit[live[h]] = True; live = live[~h & (t[live] < far)]
            if not len(live): break
        p = s.eye+D[hit]*t[hit, None]; _, who = s.dist(p, True); e = .0022; n = nz(np.stack([s.dist(p+np.eye(3)[i]*e)-s.dist(p-np.eye(3)[i]*e) for i in range(3)], -1))
        sh = np.ones(len(p)); u = .015
        for _ in range(36): sh = np.minimum(sh, np.clip(7*s.dist(p+n*.006+s.key*u, cast=True)/u+.35, 0, 1)); u *= 1.155
        ao = np.clip(1-1.5*sum((h-s.dist(p+n*h))*w for h, w in ((.03, 2.2), (.09, 1.5), (.25, .6))), .2, 1)
        al = np.zeros((len(p), 3))
        for i, o in enumerate(s.o):
            m = who == i
            if m.any(): al[m] = o[3](p[m])
        k = np.clip(n@s.key, 0, 1)*sh; sky = .62+.38*n[:, 1]
        v = al*(k[:, None]*np.array(keyc)+(sky*ao)[:, None]*np.array(amb)+(np.clip(-n[:, 1], 0, 1)*ao*.18)[:, None]*np.array([1, .75, .5]))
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
# ---- duvardaki resim: koylu cift el arabasinin icinde ----
def angelus():
    W, H = 420, 330; y = np.linspace(0, 1, H); a = np.stack([np.interp(y, (0, .3, .56, .60, 1), [rgb(k)[i] for k in ("#6f8288", "#c7b487", "#f5d692", "#8a7040", "#4a3720")]) for i in range(3)], -1)[:, None].repeat(W, 1)
    im = Image.fromarray((a*255).astype(np.uint8)); d = ImageDraw.Draw(im); D = "#2a1b14"
    d.polygon([(300, 196), (306, 180), (312, 158), (318, 180), (324, 196)], fill="#8f8360")
    d.polygon([(112, 236), (118, 170), (112, 120), (134, 96), (160, 104), (168, 150), (166, 236)], fill="#34363a"); d.ellipse([136, 62, 168, 102], fill="#6a452e"); d.ellipse([142, 140, 184, 164], fill="#775d3c")
    d.polygon([(226, 238), (230, 176), (222, 138), (238, 104), (268, 100), (290, 138), (296, 238)], fill="#50618a"); d.polygon([(222, 138), (238, 104), (268, 100), (284, 150), (234, 176)], fill="#b2603c"); d.polygon([(224, 104), (222, 76), (242, 62), (262, 72), (266, 102)], fill="#e2cfa4"); d.polygon([(206, 134), (224, 122), (236, 142), (218, 154)], fill="#cf9a6e")
    d.polygon([(84, 222), (322, 222), (296, 268), (112, 268)], fill="#6b4727"); d.line([(84, 222), (322, 222)], fill="#a87a48", width=7); d.line([(18, 208), (110, 246), (350, 280)], fill=D, width=9); d.line([(120, 262), (112, 310)], fill=D, width=8)
    d.ellipse([318, 250, 376, 308], outline=D, width=9); [d.line([(347-24*x, 279-24*y_), (347+24*x, 279+24*y_)], fill=D, width=5) for x, y_ in ((1, 0), (0, 1), (.7, .7), (.7, -.7))]
    return gaussian_filter(np.asarray(im, float)/255, (2.4, 2.4, 0))
ANG = angelus()

w = World((0, 1.36, 5.3), (0, 1.36, 0), 520, 107, 130, (-.60, .56, .58)); FAR = 60
n2 = lambda p, a, b: np.sin(p[:, 0]*a+2*np.sin(p[:, 1]*b))*np.sin(p[:, 1]*a*.8+2*np.sin(p[:, 0]*b+p[:, 2]*b))
def wood(k): return lambda p: rgb(k)*(1+.13*np.sin(p[:, 1]*95+p[:, 2]*60+4*np.sin(p[:, 0]*6))+.05*n2(p, 31, 9))[:, None]
w.add(lambda p: p[:, 2]+1.25, (0, 0, 0), FAR, lambda p: (np.array([.80, .72, .56])*(1+.05*n2(p, 2.7, 2.1)+.025*n2(p, 27, 9)-.10*np.clip(1-p[:, 1]/.5, 0, 1))[:, None]), False)
w.add(lambda p: p[:, 1], (0, 0, 0), FAR, lambda p: rgb("#a98256")*(1+.05*n2(p[:, [0, 2, 1]], 5, 3)-.35*(abs((p[:, 0]*3.2-p[:, 2]*.35) % 1-.5) > .485))[:, None])
w.add(lambda p: box(p, (0, .05, -1.23), (9, .055, .02), .005), (0, 0, 0), FAR, "#7c6140", False)
PX, PY, PW, PH = .10, 2.24, .47, .37
w.add(lambda p: np.maximum(box(p, (PX, PY, -1.21), (PW+.06, PH+.06, .04), .015), -box(p, (PX, PY, -1.17), (PW, PH, .045))), (PX, PY, -1.2), .75, "#8a5a28")
w.add(lambda p: box(p, (PX, PY, -1.23), (PW, PH, .025)), (PX, PY, -1.2), .65, lambda p: ANG[np.clip((PY+PH-p[:, 1])/(2*PH)*329, 0, 329).astype(int), np.clip((p[:, 0]-PX+PW)/(2*PW)*419, 0, 419).astype(int)]*1.22)

def part(o, R, fn, cen, rad, col): o = np.array(o); w.add(lambda p: fn((p-o)@R), o+R@np.array(cen), rad, col if isinstance(col, str) else (lambda p: col((p-o)@R)))
sym = lambda q: np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1)
# ---- Gala (iki kez): islemeli ceket, koyu etek ----
def jacket(q):
    a = sym(q); f = .007*np.sin(q[:, 1]*46+q[:, 0]*24)*np.clip((.98-q[:, 1])*4, 0, 1)
    d = smooth([ell(q, (0, .72, -.02), (.185, .27, .135)), ell(q, (0, .94, -.02), (.195, .17, .12)), cap(a, (0, 1.06, -.03), (.175, 1.03, -.03), .06, .070), ell(q, (0, .57, -.02), (.21, .09, .17))], .05)
    d = un(d, smooth([cap(a, (.195, 1.02, -.03), (.275, .77, .03), .068, .060), cap(a, (.275, .77, .03), (.12, .63, .25), .058, .048)], .03), .022); return d-f
CJ = np.array([rgb(k) for k in ("#e0a336", "#f3dfa6", "#b8402e", "#3f7360", "#e9bf58")])
def pattern(q):
    arm = abs(q[:, 0]) > .20; t = np.where(arm, q[:, 1]*1.2+q[:, 2]*.3, q[:, 1]); x = np.where(arm, q[:, 2]*8.5, q[:, 0]*8.5+.5); i = np.floor(x).astype(int); u = x-i; v = (t*9.5+.5*(i % 2)) % 1
    col = CJ[np.where(i % 2 == 0, 0, 1)]; r = np.hypot((u-.5)*1.0, (v-.5)*1.25); pet = r < .30+.09*np.cos(5*np.arctan2(v-.5, u-.5)); col = np.where(pet[:, None], CJ[np.where(i % 2 == 0, 2, 3)], col); col = np.where((r < .11)[:, None], CJ[4], col)
    col = np.where((abs(u-.5) > .455)[:, None], CJ[2]*.8, col); z = np.floor(t/.012).astype(int); col = col*(1-.06*(z % 2))[:, None]
    trim = (q[:, 1] < .555) | ((abs(q[:, 0]) < .016) & (q[:, 2] > .02)) | (q[:, 1] > 1.075); return np.where(trim[:, None], rgb("#3b2620"), col)
def skirt(q):
    a = sym(q); f = .013*np.sin(q[:, 0]*40+3*np.sin(q[:, 1]*5))*np.clip(.62-q[:, 1], 0, 1)*2
    return smooth([ell(q, (0, .53, .02), (.21, .11, .19)), cap(a, (.085, .54, .05), (.085, .545, .42), .092, .088), cap(q, (0, .53, .10), (0, .53, .43), .10), cap(a, (.085, .53, .43), (.105, .16, .40), .088, .085), cap(q, (0, .52, .43), (0, .14, .40), .09, .10)], .08)-f
def gala(o, R, k, hr, face_=True):
    O = np.array(o); part(O, R, jacket, (0, .80, .05), .55, pattern); part(O, R, skirt, (0, .35, .2), .58, "#38394a")
    part(O, R, lambda q: cap(q, (0, 1.05, -.03), (0, 1.18, -.012), .052, .048), (0, 1.1, 0), .16, "#dfaa82")
    for s in (-1, 1):
        part(O, R, lambda q, s=s: un(ell(q, (.055*s, .645, .305+.02*s), (.046, .029, .056)), smooth([cap(q, (.03*s, .642+.004*i, .30+.017*i), (-.045*s, .63+.004*i, .315+.018*i), .0125, .009) for i in range(3)], .006), .02), (.03*s, .64, .31), .13, "#eab890")
        part(O, R, lambda q, s=s: smooth([cap(q, (.075*s, .24, .40), (.075*s, .07, .39), .040, .030), ell(q, (.08*s, .042, .46), (.042, .038, .115))], .03), (.08*s, .14, .42), .22, lambda q: np.where(q[:, 1:2] > .085, rgb("#d9a17c"), rgb("#2a1c1a")))
    ho, hq = O+R@np.array([0, 1.325, .0]), hr
    w.add(lambda p: face((p-ho)@hq/k)*k, ho, 1.35*k, lambda p: facecol((p-ho)@hq/k, "#efc29a", "#b8453a", .12, blush=.55)); w.add(lambda p: bob((p-ho)@hq/k*1.05)/1.05*k, ho, 1.6*k, lambda p: haircol((p-ho)@hq/k))

# ---- el arabasi: tekerlek sagda, kollar solda ----
WO, WR = np.array([.42, 0, -.36]), rot(-22); FS = WO+np.array([-.02, .0, .02])
def barrow(q):
    a = np.stack([q[:, 0], q[:, 1], abs(q[:, 2])], -1); rail = un(cap(a, (-.82, .47, .30), (-.25, .33, .23), .020, .026), cap(a, (-.25, .33, .23), (.60, .21, .075), .026, .022), .02)
    tray = np.minimum(box(q, (-.02, .345, 0), (.33, .016, .24), .004), box(a, (-.02, .41, .25), (.36, .070, .014), .004, rot(0, -14))); brd = np.minimum(box(q, (.36, .455, 0), (.015, .13, .24), .004, rot(0, 0, -16)), box(q, (-.02, .44, 0), (.27, .014, .20), .004))
    return np.minimum(np.minimum(np.minimum(rail, tray), brd), cap(a, (-.24, .34, .235), (-.29, .02, .26), .024, .018))
part(WO, WR, barrow, (-.1, .3, 0), .95, wood("#a87443"))
def wheel(q):
    x, y = q[:, 0]-.66, q[:, 1]-.205; r = np.hypot(x, y); d = np.maximum(abs(r-.178)-.022, abs(q[:, 2])-.022); g = np.arctan2(y, x); g = (g+np.pi/6) % (np.pi/3)-np.pi/6
    return np.minimum(np.minimum(d, np.maximum(np.maximum(abs(r*np.sin(g))-.013, abs(q[:, 2])-.012), r-.17)), np.maximum(r-.036, abs(q[:, 2])-.085))
part(WO, WR, wheel, (.66, .205, 0), .30, wood("#7d5330"))
gala(FS, rot(-20), .132, rot(-22, 2, -2))
# ---- kup ve sirti bize donuk Gala ----
BO = np.array([-.47, 0, 1.28]); w.add(lambda p: box(p, BO+np.array([0, .225, .0]), (.25, .225, .25), .008, rot(24)), BO+np.array([0, .2, 0]), .5, lambda p: rgb("#d8c194")*(1+.05*n2(p, 14, 7))[:, None])
gala(BO, rot(152), .132, rot(158, 3, 0))
w.render(c, keyc=(1.03, .92, .74), amb=(.42, .43, .47))
c.save("galamoma")
