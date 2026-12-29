"""Portrait of Gala with Two Lamb Chops Balanced on Her Shoulder (1933) uzerine: gunese donmus yuz, omuzda iki pirzola, kurak kiyi."""
import numpy as np
from scipy.ndimage import zoom
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 222, seed=9)

# ---- mesafe alani takimi (x sag, y yukari, z bize) ----
nz = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def rot(yaw=0, pitch=0, roll=0):
    a, b, g = np.radians([yaw, pitch, roll]); Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]]); return np.array([[np.cos(g), -np.sin(g), 0], [np.sin(g), np.cos(g), 0], [0, 0, 1]])@Ry@Rx
def ell(p, o, r):
    q = p-np.array(o); r = np.array(r); a = np.linalg.norm(q/r, axis=-1); b = np.linalg.norm(q/r**2, axis=-1); return a*(a-1)/np.maximum(b, 1e-6)
def cap(p, a, b, ra, rb=None):
    rb = ra if rb is None else rb; a, b = np.array(a, float), np.array(b, float); t = np.clip((p-a)@(b-a)/((b-a)@(b-a)), 0, 1); return np.linalg.norm(p-a-t[..., None]*(b-a), axis=-1)-(ra+(rb-ra)*t)
def un(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b+(a-b)*h-k*h*(1-h)
def cut(a, b, k): return -un(-a, b, k)
class World:
    def __init__(s, eye, at, foc, cx, cy, key): s.eye, s.foc, s.cx, s.cy, s.o = np.array(eye, float), foc, cx, cy, []; s.key = nz(np.array(key, float)); f = nz(np.array(at, float)-s.eye); r = nz(np.cross(f, [0, 1, 0])); s.cam = np.stack([r, np.cross(r, f), f])
    def add(s, fn, cen, rad, col): s.o.append((fn, np.array(cen, float), rad, col))
    def dist(s, p, who=False):
        best = np.full(len(p), 9.); w = np.full(len(p), -1)
        for i, (fn, cen, rad, _) in enumerate(s.o):
            b = np.linalg.norm(p-cen, axis=-1)-rad; d = b.copy(); m = (b < .2) & (b < best)
            if m.any(): d[m] = fn(p[m])
            k = d < best; best[k] = d[k]; w[k] = i
        return (best, w) if who else best
    def render(s, c, keyc=(1.0, .93, .80), amb=(.42, .46, .56), K=2, far=16):
        gy, gx = np.mgrid[0:c.h*K, 0:c.w*K]/K+.25; D = nz(np.stack([(gx-s.cx)/s.foc, -(gy-s.cy)/s.foc, np.ones_like(gx)], -1).reshape(-1, 3)@s.cam)
        t = np.full(len(D), .5); live = np.arange(len(D)); hit = np.zeros(len(D), bool)
        for _ in range(90):
            d = s.dist(s.eye+D[live]*t[live, None]); t[live] += d*.85; h = d < .0025; hit[live[h]] = True; live = live[~h & (t[live] < far)]
            if not len(live): break
        p = s.eye+D[hit]*t[hit, None]; _, who = s.dist(p, True); e = .004; n = nz(np.stack([s.dist(p+np.eye(3)[i]*e)-s.dist(p-np.eye(3)[i]*e) for i in range(3)], -1))
        sh = np.ones(len(p)); u = .05
        for _ in range(18): sh = np.minimum(sh, np.clip(7*s.dist(p+n*.012+s.key*u)/u+.35, 0, 1)); u *= 1.24
        ao = np.clip(1-1.5*sum((h-s.dist(p+n*h))*w for h, w in ((.06, 1.6), (.18, .9), (.4, .35))), .2, 1)
        al = np.zeros((len(p), 3))
        for i, o in enumerate(s.o):
            m = who == i
            if m.any(): al[m] = o[3](p[m])
        k = np.clip(n@s.key, 0, 1)*sh; sky = .62+.38*n[:, 1]
        v = al*(k[:, None]*np.array(keyc)+(sky*ao)[:, None]*np.array(amb)+(np.clip(-n[:, 1], 0, 1)*ao*.18)[:, None]*np.array([1, .75, .5]))
        img = np.zeros((len(D), 3)); a = hit.astype(float); img[hit] = np.where(v > .8, .8+.2*np.tanh((v-.8)/.2), v)
        a, img = a.reshape(gx.shape), img.reshape(gx.shape+(3,)); f = SS//K; A = np.clip(zoom(a, f, order=1), 0, 1); I = zoom(img*a[..., None], (f, f, 1), order=1)
        c.px = c.px*(1-A[..., None])+I; return A

# ---- gok, su, kurak ova ----
H = 126
c.vgrad(0, H, [(0, "#4f87a6"), (.3, "#86aeb4"), (.6, "#c6cfae"), (.85, "#f1dc9c"), (1, "#f9e6a8")])
c.fill(np.clip((c.noise(2.2, 26)-.58)*3, 0, 1)*(c.Y < H-10), "#fff3cf", .5)
for pts, a, b in (([(0, 112), (22, 108), (46, 113), (70, 117), (96, 121), (130, 124), (288, 125)], "#8a8f92", "#b7ae94"), ([(0, 120), (30, 119), (60, 122), (110, 124.5), (180, 122), (230, 116), (262, 113), (288, 115)], "#a07c55", "#c49a64")):
    m = c.poly(list(curve(pts))+[(288, 132), (0, 132)]); n = np.clip(c.light(c.noise(2.4, 4)*6, (-.5, -.6, .6))*.8+.1, 0, 1); c.fill(m, c.ramp(n, [(0, a), (1, b)]))
c.vgrad(H, 134, [(0, "#a9c4bd"), (1, "#6d9fae")]); c.fill(((c.Y > H) & (c.Y < 134))*np.clip((c.noise(.5, 9)-.55)*5, 0, 1), "#eef0d2", .6)
c.vgrad(134, 222, [(0, "#e9c988"), (.18, "#d8ab68"), (.5, "#b98249"), (1, "#7d4f2f")]); c.px *= 1+((c.noise(.7, 6)-.5)*.24*(c.Y > 134))[..., None]
# ---- yikik yapi (solda, orta uzaklikta) ----
WL = [(0, "#6b4a33"), (.45, "#b98c5c"), (.75, "#ecd09a"), (1, "#fff3cf")]; LL = (-.62, -.55, .56)
def slab(pts, dark=1., r=3):
    m = c.poly(pts); before = c.px.copy(); c.solid(m, WL, LL, r, bump=c.noise(1.6)*1.5+c.noise(.5)*.4); c.mul(m, dark); return m
c.fill(c.blur(c.poly([(24, 170), (92, 168), (140, 176), (150, 184), (90, 182), (30, 176)]), 1.6), "#5b3a29", .62)
slab([(70, 122), (96, 131), (96, 169), (70, 172)], .60)                                    # golgedeki yan duvar
slab([(20, 112), (27, 109), (33, 113), (40, 111), (45, 118), (52, 117), (58, 124), (64, 121), (71, 122), (71, 172), (20, 174)])
for x, y, w, h in ((28, 126, 8, 13), (53, 134, 7, 11)): c.fill(c.poly([(x, y), (x+w, y), (x+w, y+h), (x, y+h)]), c.ramp((c.X-x)/w, [(0, "#3a271f"), (1, "#7a5a40")]))
a = np.linspace(np.pi, 0, 14); c.fill(c.poly([(43+5*np.cos(q), 152-6*np.sin(q)) for q in a]+[(48, 173), (38, 173.5)]), "#3a271f")
c.fill(c.poly([(78, 142), (85, 144), (85, 156), (78, 156)]), "#231a18")
for x, y, r in ((14, 176, 4), (104, 172, 3.4), (111, 175, 2.2), (82, 175, 2.4), (33, 178, 2.6), (124, 172, 1.6)):
    c.fill(c.blur(c.ellipse(x+r*1.4, y+r*.4, r*1.9, r*.5), .4), "#5b3a29", .6); c.solid(c.ellipse(x, y, r, r*.66), WL, LL, r*.7, bump=c.noise(.8)*1)

# ---- Gala ----
w = World((0, .25, 9.4), (0, .0, 0), 548, 150, 90, (-.50, .58, .64))
HO, HR = np.array([-.10, .12, 0]), rot(-36, -17, 7)
def face(p):
    q = (p-HO)@HR; m = q.copy(); m[..., 0] = abs(m[..., 0])
    d = un(ell(q, (0, .36, -.12), (.74, .80, .88)), ell(q, (0, -.16, .12), (.53, .87, .68)), .15)
    d = un(d, ell(q, (0, -.88, .50), (.15, .14, .16)), .26); d = un(d, ell(m, (.35, -.17, .47), (.22, .20, .22)), .16); d = un(d, ell(m, (.25, -.48, .36), (.20, .26, .26)), .16)
    d = cut(d, ell(m, (.27, .03, .93), (.19, .11, .20)), .14); d = un(d, ell(m, (.27, .19, .635), (.22, .055, .10)), .11)
    d = un(d, ell(m, (.275, .005, .575), (.165, .125, .165)), .035); d = un(d, cap(q, (0, .17, .72), (0, -.25, .95), .050, .074), .09)
    d = un(d, ell(m, (.085, -.275, .86), (.055, .048, .075)), .045); d = un(d, ell(q, (0, -.53, .62), (.25, .20, .17)), .12)
    d = un(d, ell(m, (.055, -.487, .79), (.135, .046, .062)), .03); return un(d, ell(q, (0, -.585, .785), (.145, .058, .068)), .025)
wave = lambda q: np.arctan2(q[..., 0]-.12, q[..., 1]+.45)*7+1.1*np.sin(q[..., 2]*3.4+q[..., 1]*2.2)+.5*np.sin(q[..., 1]*5-q[..., 2]*3)
def hair(p):
    q = (p-HO)@HR; d = ell(q, (0, .42, -.13), (.86, .86, .99))
    for s in (-1, 1): d = un(d, ell(q, (.70*s, -.12, -.24), (.25, .52, .46)), .16)
    d = un(d, ell(q, (0, -.35, -.72), (.62, .55, .40)), .2)
    return cut(d, ell(q, (.03, -.27, .98), (.60, .86, .86)), .06)-.016*np.sin(wave(q)*3)-.007*np.sin(wave(q)*8)
def skin(p):
    q = (p-HO)@HR; mx, y, fr = abs(q[:, 0]), q[:, 1], q[:, 2] > .3; col = np.tile(rgb("#eab88e"), (len(p), 1))
    def t(m, k, a): nonlocal col; m = (np.clip(m, 0, 1)*fr*a)[:, None]; col = col*(1-m)+rgb(k)*m
    t(np.exp(-((mx-.38)/.2)**2-((y+.24)/.17)**2), "#e08e6c", .6)
    cy = y-.10*np.clip(mx-.08, 0, 1)                                   # agiz koseleri yukari: hafif gulumseme
    t(np.clip((1-(mx/.23)**2-((cy+.538)/.090)**2)*5, 0, 1), "#b8453a", .9); t(np.exp(-((cy+.533+.02*np.cos(mx*18))/.012)**2)*(mx < .22), "#4a1a16", .95)
    br = .245-.55*np.clip(mx-.30, 0, 1)**1.2-.10*(mx-.28)**2; t(np.exp(-((y-br)/(.028-.022*np.clip((mx-.2)/.3, 0, 1)))**2)*(mx > .11)*(mx < .50), "#3a2015", .9)
    ly = -.062-.036*np.sqrt(np.clip(1-((mx-.275)/.18)**2, 0, 1)); t(np.exp(-((y-ly)/.022)**2)*(abs(mx-.285) < .185), "#1c0d0a", 1)
    t(np.exp(-((mx-.275)/.15)**2-((y-.10)/.045)**2), "#b87a58", .5); t(np.exp(-((mx-.075)/.035)**2-((y+.325)/.022)**2), "#5a261c", .9); return col
def hcol(p): q = (p-HO)@HR; v = .42+.16*np.sin(wave(q)*3)+.14*np.sin(wave(q)*8)+.12*np.sin(wave(q)*17); return c.ramp(np.clip(v, 0, 1), [(0, "#1c100c"), (.5, "#4a2a1a"), (1, "#8f5a34")])
w.add(face, HO, 1.35, skin); w.add(hair, HO, 1.5, hcol)
w.add(lambda p: un(cap(p, (.10, -.45, -.36), (.26, -1.55, -.42), .29, .33), ell(p, (.24, -2.02, -.54), (.78, .72, .42)), .3), (.2, -1.2, -.4), 1.35, lambda p: np.tile(rgb("#e3ae84"), (len(p), 1)))
# bluz: acik yaka, yumusak kivrim
BR = rot(-24); BO = np.array([.22, -1.62, -.42])
def blouse(p):
    q = (p-BO)@BR; d = un(cap(q, (-1.12, -.42, 0), (-.2, -.02, 0), .40, .36), cap(q, (.2, -.02, 0), (1.18, -.34, .05), .36, .43), .25)
    d = un(d, ell(q, (0, -1.35, .05), (1.25, 1.25, .66)), .3)
    for s in (-1, 1): d = un(d, cap(q, (1.18*s, -.40, .05), (1.36*s, -1.9, .15), .42, .40), .18)
    f = (1.1-abs(np.sin(q[:, 0]*3.4+q[:, 1]*2.4+.8*np.sin(q[:, 1]*2+q[:, 0]*3)))*2.2)*.05*np.clip(-q[:, 1]+.1, 0, 1)+.4*np.sin(q[:, 0]*7+q[:, 1]*3.2+1.6*np.sin(q[:, 1]*2.1))*.05*np.clip(-q[:, 1]+.1, 0, 1)+.035*np.sin(q[:, 0]*3-q[:, 1]*8)*np.clip(abs(q[:, 0])-.6, 0, 1)
    return cut(d-f, np.maximum(abs(q[:, 0])-.40-.62*np.clip(q[:, 1]+.05, -1, .3), -(q[:, 2]-.0)), .03)
w.add(blouse, BO+np.array([0, -.9, 0]), 2.5, lambda p: np.tile(rgb("#6f7a5e"), (len(p), 1)))
# ---- iki pirzola ----
def chop(o, R, k, flip=1):
    o = np.array(o); loc = lambda p: ((p-o)@R)*np.array([flip, 1, 1])/k
    def d2(q): u = np.stack([q[:, 0], q[:, 1], 0*q[:, 0]], -1); m = un(ell(u, (0, 0, 0), (.36, .29, 1)), cap(u, (.12, .06, 0), (.62, .22, 0), .15, .07), .10); b = un(cap(u, (-.30, .24, 0), (.42, .33, 0), .055), cap(u, (.42, .33, 0), (1.15, .20, 0), .052, .062), .05); return m, b
    def fn(p): q = loc(p); m, b = d2(q); a = np.maximum(m+.04, abs(q[:, 2])-.055)-.04+.008*np.sin(q[:, 0]*24)*np.sin(q[:, 1]*21); return un(a, np.maximum(b+.02, abs(q[:, 2])-.045)-.03, .02)*k*.9
    def col(p):
        q = loc(p); m, b = d2(q); face_ = abs(q[:, 2]) > .05; r = np.clip((-m-.055)/.025, 0, 1)*face_
        ma = np.sin(q[:, 0]*17+3*np.sin(q[:, 1]*9))*np.sin(q[:, 1]*19+2*np.sin(q[:, 0]*11)); meat = c.ramp(np.clip(.50+.42*ma+.2*np.sin(q[:, 0]*43+q[:, 1]*31)*np.sin(q[:, 1]*37), 0, 1), [(0, "#a8322c"), (.6, "#c9483c"), (.88, "#d9685a"), (1, "#f0b8a0")])
        x = np.tile(rgb("#f6e2be"), (len(p), 1)); x = x*(1-r[:, None])+meat*r[:, None]; bn = np.clip((.02-b)/.03, 0, 1)*(b < m); x = x*(1-bn[:, None])+rgb("#efe0c4")*bn[:, None]
        e = np.clip((q[:, 0]-1.12)/.05, 0, 1)*bn; return x*(1-e[:, None])+rgb("#b06a50")*e[:, None]
    w.add(fn, o+R@np.array([.35*flip, .1, 0])*k, 1.05*k, col)
chop((.80, -1.08, -.06), rot(-10, -16, 14), .92); chop((1.36, -1.26, .16), rot(-20, -14, 50), .92)
w.render(c)
c.save("lambchops")
