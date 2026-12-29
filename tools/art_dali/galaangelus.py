"""Gala and the Angelus of Millet Preceding the Imminent Arrival of the Conical Anamorphoses (1933) uzerine: kapidan gorunen aydinlik oda."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, zoom
from kit import Canvas, SS, curve, rgb
c = Canvas(226, 284, seed=3)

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
def facecol(q, base, lip="#b8453a", smile=.0, brow="#2c1810", look=0., blush=.6, mw=.27):
    mx, y, fr = abs(q[:, 0]), q[:, 1], q[:, 2] > .3; col = np.tile(rgb(base), (len(q), 1))
    def t(m, k, a=1.): nonlocal col; m = (np.clip(m, 0, 1)*fr*a)[:, None]; col = col*(1-m)+rgb(k)*m
    t(np.exp(-((mx-.38)/.2)**2-((y+.24)/.17)**2), "#dd8263", blush); cy = y-smile*mx**1.5
    t(np.clip((1-(mx/mw)**2-((cy+.538)/.12)**2)*5, 0, 1), lip, .95)
    t(np.clip((1-(mx/mw/.76)**2-((cy+.525)/(.045+.1*(mw-.27)))**2)*5, 0, 1), "#fff4e4" if smile > .3 else "#4a1a16", .95)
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
# ---- kapinin ustundeki Angelus baskisi (doku) ----
def angelus():
    W, H = 390, 300; y = np.linspace(0, 1, H)[:, None]; a = np.stack([np.interp(y[:, 0], (0, .3, .52, .56, 1), [rgb(k)[i] for k in ("#7d8a80", "#c9b27a", "#f3cf86", "#7a6036", "#3d2d1c")]) for i in range(3)], -1)[:, None].repeat(W, 1)
    im = Image.fromarray((a*255).astype(np.uint8)); d = ImageDraw.Draw(im); D = "#2a1d18"
    d.polygon([(95, 270), (100, 180), (92, 120), (112, 92), (138, 98), (146, 140), (142, 200), (146, 270)], fill="#33302f"); d.ellipse([112, 62, 142, 98], fill="#5a3b28"); d.ellipse([116, 134, 152, 156], fill="#6e5638")
    d.polygon([(228, 272), (236, 190), (232, 140), (246, 106), (272, 104), (290, 140), (292, 200), (304, 272)], fill="#4a5a78"); d.polygon([(232, 140), (246, 106), (272, 104), (284, 150), (240, 176)], fill="#a5573c"); d.polygon([(236, 102), (234, 74), (252, 62), (270, 72), (272, 104)], fill="#d9c49a"); d.polygon([(222, 132), (236, 122), (244, 142), (230, 150)], fill="#c99368")
    d.line([(72, 268), (70, 150)], fill=D, width=6); [d.line([(70+k, 150), (70+k, 124)], fill=D, width=4) for k in (-9, 0, 9)]
    d.polygon([(300, 226), (372, 214), (364, 250), (316, 254)], fill="#3b2c20"); d.ellipse([318, 196, 362, 226], fill="#8a734c"); d.ellipse([302, 240, 332, 270], outline=D, width=5); d.ellipse([172, 250, 212, 272], fill="#6b4a2a")
    d.polygon([(330, 160), (330, 146), (335, 132), (340, 146), (340, 160)], fill="#8d7a58")
    return gaussian_filter(np.asarray(im, float)/255, (2.4, 2.4, 0))
ANG = angelus()

w = World((.10, 1.72, 5.5), (.05, 1.50, 0), 522, 104, 142, (-.31, .60, .70)); FAR = 60
n2 = lambda p, a, b: np.sin(p[:, 0]*a+2*np.sin(p[:, 1]*b))*np.sin(p[:, 1]*a*.8+2*np.sin(p[:, 0]*b+p[:, 2]*b))
wall = lambda k, amp=.05: (lambda p: rgb(k)*(1+amp*n2(p, 3.1, 2.3)+amp*.6*n2(p, 23, 9))[:, None])
DX0, DX1, DT = -.40, .56, 2.12                                    # kapi boslugu
# ---- on odanin duvari, zemin, arka oda ----
def front(p): return np.maximum(abs(p[:, 2]+.09)-.09, -np.maximum(np.maximum(DX0-p[:, 0], p[:, 0]-DX1), p[:, 1]-DT))
w.add(front, (0, 0, 0), FAR, wall("#8d8a68"), False)
def frame(p):
    q = np.maximum(np.maximum(DX0-p[:, 0], p[:, 0]-DX1), p[:, 1]-DT); return np.maximum(abs(q-.035)-.045, abs(p[:, 2]-.012)-.022)-.006
w.add(frame, (0, 1, 0), 1.6, "#b59a68", False)
def tiles(p):
    k = np.floor(p[:, 0]/.34)+np.floor(p[:, 2]/.34); f = np.minimum(abs((p[:, 0]/.34) % 1-.5), abs((p[:, 2]/.34) % 1-.5)); a = np.where(k[:, None] % 2 > 0, rgb("#a0603f"), rgb("#8a4e35")); return a
w.add(lambda p: p[:, 1], (0, 0, 0), FAR, tiles)
w.add(lambda p: p[:, 2]+2.5, (0, 0, 0), FAR, wall("#e8c273", .035), False); w.add(lambda p: 1.5-p[:, 0], (0, 0, 0), FAR, lambda p: np.where(p[:, 2:3] < -.1, rgb("#d9b068"), rgb("#7f7c5e")), False)
w.add(lambda p: p[:, 0]+1.5, (0, 0, 0), FAR, lambda p: np.where(p[:, 2:3] < -.1, rgb("#d9b068"), rgb("#7f7c5e")), False)
# baski ve cercevesi
PX, PY, PW, PH = .10, 2.56, .37, .285
w.add(lambda p: np.maximum(box(p, (PX, PY, .025), (PW+.05, PH+.05, .03), .01), -box(p, (PX, PY, .06), (PW, PH, .045))), (PX, PY, 0), .6, "#6b3f22", False)
def print_(p):
    u = np.clip((p[:, 0]-PX+PW)/(2*PW)*389, 0, 389).astype(int); v = np.clip((PY+PH-p[:, 1])/(2*PH)*299, 0, 299).astype(int); return ANG[v, u]*1.08
w.add(lambda p: box(p, (PX, PY, .02), (PW, PH, .012)), (PX, PY, 0), .5, print_, False)
# raf ve iki alci bust (solda)
w.add(lambda p: box(p, (-.79, 1.93, .16), (.30, .022, .17), .008), (-.79, 1.93, .16), .4, "#7a5230")
for bx in (-.90, -.63):
    w.add(lambda p, bx=bx: box(p, (bx, 1.98, .17), (.065, .03, .065), .01), (bx, 1.98, .17), .12, "#d8cdb4")
    Rb = rot(24 if bx < -.8 else 50, 4)
    def bust(p, bx=bx, Rb=Rb):
        k = .098; q = (p-np.array([bx, 2.265, .17]))@Rb/k; h = ell(q, (0, .42, -.13), (.82, .86, .96)); h = cut(h, ell(q, (.03, -.27, .98), (.60, .86, .86)), .06)-.03*np.sin(wave(q)*3); sh = np.maximum(un(cap(q, (-.6, -1.9, -.25), (.6, -1.9, -.25), .5), cap(q, (0, -.6, -.2), (0, -1.8, -.25), .36), .3), -2.55-q[:, 1])
        return un(un(face(q), h, .03), sh, .1)*k*.9
    w.add(bust, (bx, 2.2, .17), .27, "#ddd3bd")

def head(o, R, k, col, hair=None, hcol=haircol, extra=()):
    o = np.array(o); w.add(lambda p: face((p-o)@R/k)*k, o, 1.35*k, lambda p: col((p-o)@R/k))
    if hair: w.add(lambda p: hair((p-o)@R/k)*k, o, 1.6*k, lambda p: hcol((p-o)@R/k))
    for f, r, cc in extra: w.add(lambda p, f=f: f((p-o)@R/k)*k, o, r*k, cc if isinstance(cc, str) else (lambda p, cc=cc: cc((p-o)@R/k)))
def part(o, R, fn, cen, rad, col): o = np.array(o); w.add(lambda p: fn((p-o)@R), o+R@np.array(cen), rad, col if isinstance(col, str) else (lambda p: col((p-o)@R)))

# ---- Gala: arka odada, sandalyede, bize gulumsuyor ----
GO, GR = np.array([.07, 0, -.85]), rot(-10)
def jacket(q):
    a = np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1); fold = .006*np.sin(q[:, 1]*52+q[:, 0]*30)
    d = smooth([ell(q, (0, .70, -.02), (.175, .25, .125)), ell(q, (0, .93, -.02), (.19, .17, .115)), cap(a, (0, 1.05, -.03), (.165, 1.03, -.03), .062, .068)], .05)
    d = un(d, smooth([cap(a, (.185, 1.02, -.03), (.262, .77, .02), .064, .056), cap(a, (.262, .77, .02), (.12, .615, .24), .055, .046)], .03), .025); return d-fold
def pattern(q):
    y, x = q[:, 1], np.arctan2(q[:, 0], q[:, 2]+.15); band = np.floor(y/.052).astype(int); C = np.array([rgb(k) for k in ("#d8572c", "#f2c24a", "#2f6f8c", "#f4e6c0", "#8c2f3a")])
    a = C[band % 5]; z = abs((x*5+.5*(band % 2)) % 1-.5)*2; u = (y/.052) % 1; m = (z > abs(u-.5)*2)[:, None]; return np.where(m, C[(band+2) % 5], a)
part(GO, GR, jacket, (0, .82, .05), .50, pattern)
def skirt(q):
    a = np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1); f = .012*np.sin(q[:, 0]*46+3*np.sin(q[:, 1]*5))
    return smooth([ell(q, (0, .55, .02), (.205, .12, .19)), cap(a, (.085, .555, .05), (.085, .55, .42), .098, .085), cap(a, (.085, .54, .43), (.09, .12, .40), .088, .085), cap(q, (0, .52, .10), (0, .52, .43), .095), cap(q, (0, .52, .43), (0, .10, .41), .09, .10)], .09)-f*np.clip(.6-q[:, 1], 0, 1)*1.4
part(GO, GR, skirt, (0, .35, .2), .55, "#5a3346")
part(GO, GR, lambda q: cap(q, (0, 1.05, -.03), (0, 1.17, -.015), .05, .046), (0, 1.1, 0), .15, "#dba67e")
for s in (-1, 1): part(GO, GR, lambda q, s=s: un(ell(q, (.055*s, .635, .29+.02*s), (.045, .028, .055)), cap(q, (.03*s, .63, .30), (-.045*s, .62, .325), .017, .012), .02), (.05*s, .63, .29), .12, "#e6b48c")
head(GO+GR@np.array([0, 1.315, .0]), rot(-4, 2, -4), .138, lambda q: facecol(q, "#efc096", "#c23c34", .95, blush=.75, mw=.39), lambda q: bob(q*1.07)/1.07)
for dx in (-.21, .21): w.add(lambda p, dx=dx: smooth([cap(p, (.07+dx, 0, -1.10), (.07+dx, 1.0, -1.16), .018)], .01), (.07+dx, .5, -1.1), .6, "#6b3f22")
w.add(lambda p: np.minimum(box(p, (.07, .43, -.88), (.23, .025, .22), .01), box(p, (.07, .92, -1.155), (.21, .04, .012), .008)), (.07, .65, -1), .5, "#6b3f22")

# ---- kapi kanadi: sagda, bize dogru acik ----
DH = np.array([DX1+.02, 1.06, .03]); DR = rot(-75)
def door(p):
    q = (p-DH)@DR; d = box(q, (.44, 0, 0), (.44, 1.05, .022), .004)
    for y, h in ((-.62, .30), (.42, .52)): d = np.maximum(d, -(np.maximum(box(q, (.44, y, .024), (.31, h, .012)), -box(q, (.44, y, .024), (.27, h-.04, .02), .01))))
    return d
w.add(door, DH+DR@np.array([.44, 0, 0]), 1.2, wall("#a87f4c", .05), False)
w.add(lambda p: ell((p-DH)@DR, (.82, -.03, .05), (.025, .025, .03)), DH+DR@np.array([.82, -.03, .05]), .05, "#e0b050")

# ---- Gorki: kanadin arkasindan bakiyor, basinda istakoz ----
KO, KR = np.array([1.115, 0, .22]), rot(-20)
def coat(q):
    a = np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1)
    return smooth([cap(a, (0, 1.42, -.02), (.17, 1.38, -.02), .085, .08), ell(q, (0, 1.1, 0), (.22, .38, .15)), ell(q, (0, .6, 0), (.21, .5, .15)), cap(a, (.20, 1.36, -.02), (.26, 1.08, .04), .075, .066)], .06)-.008*np.sin(q[:, 1]*24+q[:, 0]*18)
part(KO, KR, coat, (0, .9, 0), .85, "#3c3230")
part(KO, KR, lambda q: cap(q, (0, 1.42, 0), (0, 1.56, .02), .062), (0, 1.5, 0), .16, "#c08a66")
KH = KO+KR@np.array([0, 1.70, .03]); KQ = rot(-30, 6, 6)
must = lambda q: un(cap(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1), (.03, -.40, .93), (.30, -.62, .74), .085, .05), cap(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1), (.28, -.60, .74), (.36, -.80, .62), .055, .02), .05)-.012*np.sin(q[:, 0]*60)
crop = lambda q: cut(ell(q, (0, .44, -.14), (.88, .90, 1.0)), ell(q, (.0, -.30, .95), (.80, 1.02, .92)), .05)-.03*np.sin(wave(q)*4)
head(KH, KQ, .128, lambda q: facecol(q, "#d39c72", "#8d4a3a", 0, look=-.5, blush=.35), crop, lambda q: haircol(q, "#1a1210", "#3a2a22", "#6d5442"), ((must, 1.5, "#4a3022"),))
# istakoz: baslik gibi yatar, kuyrugu arkaya kivrilir
def lob(q):
    s = np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1); d = ell(q, (0, .05, .10), (.34, .26, .62))
    for i in range(6): t = i/5; d = np.minimum(d, ell(q, (0, .04-.55*t*t, -.48-.62*t+.12*t*t), (.29-.12*t, .19-.05*t, .16)))
    d = un(d, ell(s, (.13, -.60, -1.05), (.13, .20, .05)), .05)
    arm = smooth([cap(s, (.26, -.02, .45), (.66, .10, .62), .055, .06), cap(s, (.66, .10, .62), (.60, .06, 1.02), .06, .08)], .05)
    claw = np.minimum(ell(s, (.55, .06, 1.28), (.17, .10, .30)), ell(s, (.36, .06, 1.26), (.07, .07, .24))); d = un(d, un(arm, claw, .05), .04)
    for i in range(4): z = .30-.2*i; d = np.minimum(d, un(cap(s, (.28, -.02, z), (.62, .10, z-.05), .034), cap(s, (.62, .10, z-.05), (.82, -.26, z-.08), .032, .018), .03))
    d = np.minimum(d, cap(s, (.08, .10, .66), (.50, .62, 1.0), .024, .015)); return np.minimum(d, ell(s, (.13, .20, .60), (.055, .055, .055)))
LO, LR, LK = KH+KQ@np.array([-.01, .262, .075]), rot(180, -72, 10), .150
w.add(lambda p: lob((p-LO)@LR/LK)*LK*.9, LO, 1.95*LK, lambda p: c.ramp(np.clip(.55+.4*n2((p-LO)/LK, 9, 4), 0, 1), [(0, "#b32417"), (1, "#ee5a35")]))
# kapi kenarini tutan el
HP = DH+DR@np.array([.88, .22, 0])
w.add(lambda p: smooth([cap((p-HP)@DR, (.035, -.05+.032*i, -.02), (-.035, -.045+.034*i, .036), .0155, .013) for i in range(4)]+[ell((p-HP)@DR, (.045, 0, -.03), (.03, .07, .04))], .012), HP, .14, "#c9926c")
w.add(lambda p: cap(p, HP+DR@np.array([.05, -.01, -.05]), KO+KR@np.array([.24, 1.08, .06]), .042, .062), (HP+KO+np.array([0, 1.08, 0]))/2, .5, "#3c3230")

# ---- Lenin'e benzeyen adam: on solda, kup uzerinde, sirti yari bize donuk ----
LNO, LNR = np.array([-.60, 0, 1.55]), rot(128)
w.add(lambda p: box(p, (-.60, .21, 1.55), (.24, .21, .24), .012, rot(18)), (-.60, .2, 1.55), .5, wall("#b9a06c", .06))
SU = "#3a3f4a"
def suit(q):
    a = np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1); f = .007*np.sin(q[:, 1]*34+q[:, 2]*26)
    d = smooth([ell(q, (0, .68, .0), (.195, .27, .15)), ell(q, (0, .92, .045), (.20, .19, .14)), cap(a, (0, 1.05, .05), (.17, 1.03, .05), .075, .08)], .06); d = un(d, smooth([cap(a, (.20, 1.02, .05), (.275, .76, .10), .074, .062), cap(a, (.275, .76, .10), (.15, .62, .34), .06, .045)], .03), .03); return d-f
part(LNO, LNR, suit, (0, .82, .08), .55, SU)
part(LNO, LNR, lambda q: (lambda a: smooth([cap(a, (.08, .52, .02), (.10, .54, .45), .10, .078), cap(a, (.10, .52, .46), (.10, .08, .42), .076, .058)], .04))(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1))-.006*np.sin(q[:, 1]*30), (0, .32, .25), .6, "#343843")
part(LNO, LNR, lambda q: ell(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1), (.10, .04, .50), (.05, .045, .13)), (0, .04, .5), .25, "#1d1a1a")
part(LNO, LNR, lambda q: ell(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1), (.13, .635, .39), (.045, .03, .06)), (0, .63, .39), .24, "#d39c72")
part(LNO, LNR, lambda q: np.minimum(cap(q, (0, 1.06, .055), (0, 1.17, .08), .062), 9), (0, 1.1, .07), .18, "#c98f69"); part(LNO, LNR, lambda q: np.maximum(cap(q, (0, 1.095, .06), (0, 1.125, .068), .069), -9), (0, 1.1, .07), .16, "#ece6d8")
side = lambda q: np.maximum(ell(q, (0, .10, -.18), (.79, .74, .86)), q[:, 1]-.36+.35*(q[:, 2] > .3))-.012*np.sin(q[:, 0]*30+q[:, 1]*25)
beard = lambda q: un(ell(q, (0, -.92, .62), (.15, .24, .13)), cap(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1), (.03, -.42, .92), (.26, -.52, .76), .06, .03), .05)
ears = lambda q: ell(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], -1), (.70, -.02, -.02), (.09, .21, .14))
head(LNO+LNR@np.array([0, 1.32, .10]), LNR@rot(0, 8), .132, lambda q: facecol(q, "#e0ab80", "#8d4a3a", 0, blush=.3), None, None, ((side, 1.5, "#5a3a26"), (beard, 1.6, "#5a3a26"), (ears, 1.2, "#d89a72")))
w.render(c, keyc=(1.02, .92, .74), amb=(.40, .41, .44))
c.save("galaangelus")
