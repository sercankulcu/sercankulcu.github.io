"""The Anthropomorphic Cabinet (1936) uzerine: yere uzanmis, gogsu acik cekmecelerden olusan figur ve uzakta aydinlik sokak."""
import numpy as np
from kit import Canvas, SS, curve
from figure import Fig, folds, unit
W, H = 288, 184; c = Canvas(W, H, seed=5); rng = np.random.default_rng(4)
X0, Y0, K = 166, 155, 1.29; CP, SP = np.cos(np.radians(21)), np.sin(np.radians(21))
P = lambda x, y, z: np.array([X0+x*K, Y0+(-y*CP+z*SP)*K, (y*SP+z*CP)*K])            # dunya (y yukari) -> tuval
D = lambda x, y, z: unit([x, -y*CP+z*SP, y*SP+z*CP])
LIGHT = unit((-.52, -.62, .52))
class Fx(Fig):
    """Kutu parcasi eklenmis yontu takimi."""
    def box(s, o, M, r, mat, cut=False): (s.cut if cut else s.pr).append(("e", np.array(o, float), M, np.array(r, float), mat, s.g, .3, "kutu"))
    def _one(s, q, p):
        if q[0] != "e" or len(q) < 8: return super()._one(q, p)
        v = abs((p-q[1])@q[2])-q[3]+.5; return np.sqrt((np.maximum(v, 0)**2).sum(1))+np.minimum(v.max(1), 0)-.5

# ==== oda: arkada karanlik, onde altin renkli zemin ====
FL = 93
c.vgrad(0, FL, [(0, "#0b0a10"), (.6, "#15131a"), (1, "#1e191a")])
c.vgrad(FL, H, [(0, "#1e191a"), (.18, "#33271d"), (.45, "#6d4c26"), (.75, "#a9762f"), (1, "#8d5d25")])
c.mul(np.clip((c.X-150)/150, 0, 1)*(c.Y > FL), .45); c.mul(np.clip((60-c.X)/70, 0, 1)*np.clip((c.Y-110)/40, 0, 1), .62)
c.fill(c.bump(120, 180, 85, 20, 1)*(c.Y > FL), "#e0a445", .5)
c.px *= 1+((c.noise(.6, 9)-.5)*.22*(c.Y > FL-8))[..., None]

# ==== sokak: karanligin kenarindan gorunen gunesli dunya ====
A, B, T, G = -2, 86, -2, 93
win = c.poly([(A, T), (B, T), (B, G), (A, G)]); keep = c.px.copy()
c.vgrad(T, 64, [(0, "#8fb4c4"), (.6, "#d3dcc6"), (1, "#f4e8c0")]); c.vgrad(62, G+1, [(0, "#f3dfae"), (.5, "#e7c98e"), (1, "#cfa767")])
def facade(x0, x1, y0, y1, b0, b1, col, dark, n, rows):
    m = c.poly([(x0, y0), (x1, y1), (x1, b1), (x0, b0)]); c.fill(m, c.ramp((c.Y-min(y0, y1))/70, [(0, col), (1, dark)]))
    f = lambda u, v: (x0+(x1-x0)*u, (y0+(y1-y0)*u)*(1-v)+(b0+(b1-b0)*u)*v)
    def wd(d):
        for i in range(n):
            for j in range(rows):
                u, v = ((i+.28)/n)**.86, .12+.70*j/rows; w = .42/n; q = [f(u, v), f(u+w, v), f(u+w, v+.5/rows), f(u, v+.5/rows)]; d.polygon([(a*SS, b*SS) for a, b in q], fill=255)
    c.fill(c._draw(wd), "#7d5f42", .8)
    for v in (.06, .82): c.fill(c.stroke([f(0, v), f(1, v)], .7, False), "#fff1cc", .75)
def spire(x, w, top, base):
    c.fill(c.poly([(x-w, top+22), (x+w, top+22), (x+w, base), (x-w, base)]), "#b79c78"); c.fill(c.poly([(x, top+22), (x+w, top+22), (x+w, base), (x, base)]), "#8d7459")
    c.fill(c.poly([(x-w-.5, top+22), (x, top), (x+w+.5, top+22)]), "#8b8076"); c.fill(c.poly([(x, top+22), (x, top), (x+w+.5, top+22)]), "#62594f")
    c.fill(c.ellipse(x, top+29, 1, 3), "#4b3c30")
c.fill(c.poly([(40, 66), (40, 47), (46, 39), (52, 47), (52, 66)]), "#a58a68"); c.fill(c.ellipse(46, 51, 2.4, 2.4), "#59483a")
spire(38.5, 3.6, 9, 66); spire(53.5, 3.6, 9, 66)
facade(-4, 33, -4, 33, 80, 66, "#efd6a4", "#d2ab74", 5, 4); facade(B+1, 60, 16, 40, 77, 66, "#bb9869", "#96734c", 4, 3)
def walker(x, y, h, skirt, lean=0., hat=1.):
    c.fill(c.blur(c.poly([(x-1, y), (x+1, y-.3), (x+h*.9, y+h*.2), (x+h*.8, y+h*.26)]), .3), "#7b5a35", .6); q = lambda a, b: (x+(a+lean*-b)*h, y+b*h); s = "#15110f"
    if skirt: m = c.poly([q(-.22, 0), q(.22, 0), q(.13, -.3), q(.07, -.52), q(-.07, -.52), q(-.13, -.3)])
    else: m = np.maximum(c.stroke([(*q(-.09, 0), .1*h), (*q(-.03, -.48), .13*h)], smooth=False), c.stroke([(*q(.1, 0), .1*h), (*q(.03, -.48), .13*h)], smooth=False))
    m = np.maximum.reduce([m, c.poly([q(-.14, -.8), q(.14, -.8), q(.09, -.44), q(-.09, -.44)], True), c.ellipse(*q(0, -.9), .065*h, .085*h), c.stroke([(*q(-.12*hat, -.955), .05*h), (*q(.12*hat, -.955), .05*h)], smooth=False), c.stroke([(*q(0, -.96), .12*h), (*q(0, -1.03), .1*h)], smooth=False), c.stroke([(*q(.12, -.76), .07*h), (*q(.2, -.46), .05*h)], smooth=False)])
    c.fill(m, s)
walker(47, 70, 7, False); walker(53, 71, 7, True); walker(28, 82, 18, True, .02, 1.5); walker(38, 81, 17.5, False); walker(68, 87, 23, True, -.02, 1.4)
wm = win[..., None]; c.px = keep*(1-wm)+c.px*wm
c.fill(c.poly([(B, -2), (B+9, -2), (B+9, G+1), (B, G+1)]), "#343a45", .9); c.fill(c.poly([(B, -2), (B+.8, -2), (B+.8, G+1), (B, G+1)]), "#c9b48c", .7)
sp = c.poly([(-2, G), (B, G), (B+52, G+40), (-2, G+44)])*np.clip(1.05-(c.Y-G)/42, 0, 1); c.fill(np.maximum(c.blur(sp, 3.5), 0)*(c.Y > G), "#d8a45a", .8)

# ==== figur ====
f = Fx(c, LIGHT, 2)
wr = lambda p: folds(p, 9, .16, (.3, 1, 0), 1.6)
BODY = [(0, "#100a08"), (.3, "#3b2512"), (.56, "#7a5029"), (.8, "#bd8846"), (1, "#f2cc84")]
f.mat("body", BODY, wr); f.mat("arm", BODY, lambda p: folds(p, 6, .42, (1, .35, 0), 1.8))
WOOD = [(0, "#241208"), (.25, "#6b3e18"), (.6, "#9c6624"), (.86, "#cf9640"), (1, "#f3cf7c")]
f.mat("wood", WOOD, lambda p: folds(p, 3.4, .05, s, 9)); f.mat("in", [(0, "#080403"), (.5, "#22120a"), (1, "#5a3818")]); f.mat("knob", [(0, "#120a06"), (.6, "#6a4a22"), (.85, "#e6bc66"), (1, "#fff6cf")])
f.mat("hair", [(0, "#070506"), (.45, "#1d130f"), (.75, "#4d3320"), (1, "#a97b48")])
f.mat("cloth", [(0, "#4f463c"), (.45, "#a99d8b"), (.8, "#e9e0cc"), (1, "#fffdf0")])
h = 172*K; u = D(.64, .71, .24); o = np.array(D(-.68, .50, .42)); o = unit(o-u*(o@u)); s = np.cross(u, o); s = s if s[2] > 0 else -s
hip = P(0, 13, 0); sh = hip+u*60*K
# govde arka parcasi
f.group(8); k = K
f.bone(hip-u*2*k, hip+u*20*k, [15*k, 13*k, 12*k], "body", flat=(o, .8)); f.bone(hip+u*16*k-o*2*k, sh-o*2*k, [12*k, 14*k, 12*k, 9*k], "body", flat=(s, 1.25)); f.bone(sh-s*14*k, sh+s*14*k, [6.5*k, 7*k, 6.5*k], "body")
f.ball(hip+s*8*k-u*2*k, 12*k, "body"); f.ball(hip-s*8*k-u*1*k, 12*k, "body")
# uzak bacak: dizi dik; yakin bacak: yere uzanmis
f.k = 5; kn, an = f.leg(hip-s*8*k, D(-.75, .68, -.12), D(-.30, -.95, .12), h*1.02, "body", front=D(-.7, .7, 0)); f.k = 2.5; f.foot(an, D(-1, -.05, .25), h, "body", up=D(0, 1, 0), toes=True)
f.k = 5; kn2, an2 = f.leg(hip+s*7*k, D(-.95, .05, .36), D(-1, -.10, .10), h*1.02, "body", front=D(-.1, .85, .5)); f.k = 2.5; f.foot(an2, D(-.72, .62, .35), h, "body", up=D(.6, .75, .3), toes=True)
# dayanan kol
G0 = f.g; f.g = 1; f.k = 7*k; S1 = sh+s*13*k-u*2*k; H1 = P(80, 5.5, 34); mid = (S1+H1)/2+D(.8, .5, -.2)*6*k
f.bone(S1, mid, [6.4*k, 6.2*k, 5*k, 4.6*k], "arm"); f.k = 3; f.bone(mid, H1, [4.8*k, 5.6*k, 4.6*k, 3.3*k, 2.9*k], "arm"); f.k = 1.6; f.hand(H1+D(0, -1, 0)*1.5*k, D(.55, -.10, .85), D(0, -1, 0), h, "arm", curl=.12, spread=.3, side=-1)
# uzanan kol, avuc sokaga donuk
f.g = G0; f.group(4); S2 = sh-s*16*k; e = S2+D(-.98, .06, .12)*31*k; w2 = e+D(-.98, .16, .10)*28*k
f.ball(S2, 7*k, "arm"); f.bone(S2, e, [6.2*k, 6*k, 4.8*k, 4.4*k], "arm"); f.bone(e, w2, [4.5*k, 5.2*k, 4.2*k, 3*k, 2.6*k], "arm"); f.k = 1.6; f.hand(w2, D(-.22, .95, .1), D(-.85, -.1, .30), h*1.02, "arm", curl=.10, spread=.24, side=-1)
# cekmeceler: gogus yonunde disari cekili acik kutular
M = np.stack([s, u, o], 1)
def drawer(t, side, wid, out, hh=5.2, knobs=(0,), key=False):
    f.group(.3); f.k = .3; q = hip+u*t*k+s*side*k; L = (out+6)/2; m = q+o*(4+L)*k; f.box(m, M, (wid*k, hh*k, L*k), "wood")
    f.box(m+u*1.6*k-o*.4*k, M, ((wid-1.1)*k, hh*k, (L-1.2)*k), "in", True); f.group(.3); f.k = .3; f.box(m-u*(hh-2)*k, M, ((wid-1.2)*k, .5*k, (L-1.3)*k), "in")
    for i in (-1, 1): f.box(m+s*i*(wid-1.6)*k-u*1.4*k, M, (.45*k, (hh-1.5)*k, (L-1.3)*k), "in")
    face = q+o*(4+2*L)*k
    f.group(.3); f.box(face, M, ((wid+.7)*k, (hh+.5)*k, .8*k), "wood")
    for x in knobs: f.group(.6); f.bone(face+s*x*k, face+s*x*k+o*2.2*k, [.8*k, .8*k], "knob"); f.ball(face+s*x*k+o*2.6*k, 1.6*k, "knob")
    return face
drawer(54, -8.8, 7.6, 3, 5); drawer(51, 8.8, 7.6, 8, 5); drawer(38, 0, 15.5, 17, 5, (-7, 7)); F3 = drawer(24.5, 0, 14.5, 28, 5, (-7, 7)); F4 = drawer(11, 0, 12, 40, 4.6, ())
# cekmeceden sarkan bez
f.group(1.6); a = F3+u*5.6*k
for i, x in enumerate((-1.5, .8, 3, 5)):
    b = a+s*(x*1.15+(i-1.5)*.5)*k+o*2.6*k; f.bone(a+s*x*k-o*8*k-u*3*k, a+s*x*k+o*.4*k+u*1.2*k, [2.2*k, 2*k], "cloth"); f.bone(a+s*x*k+o*.4*k+u*1.2*k, b, [2*k, 1.9*k], "cloth"); f.bone(b, b+D(-.05*(i-1), -1, .05)*(10, 12.5, 11, 8)[i]*k, [1.9*k, 1.6*k, 2*k], "cloth", bow=(.9*k*(-1)**i, 0, 0))
# egik bas ve yuzu orten uzun sac
f.group(2); HC = P(42, 84, 12); f.bone(sh+u*1*k, HC, [5*k, 5*k], "body"); f.ball(HC, (9*k, 10.5*k, 10*k), "hair")
for i in range(46):
    a = np.pi*2*i/46+rng.uniform(-.1, .1); r0 = np.array([np.cos(a)*7.6, 0, np.sin(a)*7.6]); y0 = rng.uniform(-1, 5); p0 = HC+(D(1, 0, 0)*r0[0]+D(0, 0, 1)*r0[2]+D(0, 1, 0)*y0)*k
    top = HC+(D(0, 1, 0)*9.2+D(1, 0, 0)*r0[0]*.3+D(0, 0, 1)*r0[2]*.3)*k; f.k = .9
    ln = rng.uniform(13, 21) if r0[2] > -3 else rng.uniform(9, 14); p1 = p0+D(-.10+.25*np.cos(a)*.5, -1, .10)*ln*k
    f.bone(top, p0, [1.7*k, 1.9*k], "hair", bow=(D(1, 0, 0)*r0[0]+D(0, 0, 1)*r0[2])*.22*k); f.bone(p0, p1, [1.9*k, 1.7*k, 1.3*k, .5*k], "hair", bow=(1.2*np.sin(i*2.3)*k, 0, .8*k))

# yere dusen gercek golge
gy, gx = np.mgrid[104:H:.75, 0:W:.75]; Z = (gy-Y0)/SP; q = np.stack([gx.ravel(), gy.ravel(), Z.ravel()*CP], 1); lit = np.ones(len(q)); t = np.full(len(q), 1.)
for _ in range(34): d = f.dist(q+LIGHT*t[:, None]); lit = np.minimum(lit, np.clip(6*d/t+.35, 0, 1)); t += np.clip(d, 1.2, 9)
from scipy.ndimage import zoom
g = zoom(1-lit.reshape(gx.shape), .75*SS, order=1, grid_mode=True, mode="nearest"); S = np.zeros_like(c.X); y = 104*SS; n = min(g.shape[0], c.H-y); w = min(g.shape[1], c.W); S[y:y+n, :w] = g[:n, :w]
c.fill(c.blur(S, .7), "#0f0908", .84)
f.draw(hard=1.1)
kx, ky, _ = F4+o*1.0*k; c.fill(c.ellipse(kx, ky-.8, 1.5, 1.6), "#120a06"); c.fill(c.poly([(kx-.8, ky), (kx+.8, ky), (kx+1.2, ky+3.2), (kx-1.2, ky+3.2)]), "#120a06")
c.save("cabinet", 124)
