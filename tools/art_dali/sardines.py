"""Telephone in a Dish with Three Grilled Sardines (1939) uzerine: tabakta siyah ahize, uc izgara sardalya, karanlik ova."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 226, seed=39); H, E = 86, 108  # ufuk, masanin uzak kenari

# ---- gok: ince kahverengi yikama, ufukta soluk bir aciklik ----
wave = (c.noise(12, 40)-.5)*34
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave)/H, [(0, "#1d1413"), (.3, "#33231f"), (.6, "#5d443a"), (.82, "#8f6d50"), (1, "#b08c62")]))
glow = np.exp(-((c.X-128+wave)/92)**2-((c.Y-80)/36)**2); c.fill(np.clip(glow*1.1, 0, 1), "#f0ddb0", .92)
st = c.noise(2.4, 40); c.fill(np.clip((st-.56)*3, 0, 1)*(c.Y < H), "#3a2824", .38); c.fill(np.clip((.42-st)*3, 0, 1)*glow, "#fbf0cc", .5)
# alcak uzak tepeler
for pts, col, a in (([(-4, 80), (24, 74), (52, 79), (84, 82), (126, 85), (170, 83), (206, 77), (236, 71), (262, 75), (292, 70)], "#8b6a52", .8), ([(-4, 77), (18, 80), (44, 84), (90, 86), (200, 86), (240, 82), (268, 78), (292, 80)], "#53392f", .85)):
    c.fill(c.poly(list(curve(pts))+[(292, H+1), (-4, H+1)]), col, a)
# ova
g = 1+((c.noise(.7, 9)-.5)*.16+(c.noise(3, 22)-.5)*.22)[..., None]; gm = (c.Y >= H).astype(float)
c.fill(gm, np.clip(c.ramp((c.Y-H)/26, [(0, "#d6ba86"), (.35, "#b08b5e"), (1, "#73543e")])*g, 0, 1))
c.fill(gm*np.clip(abs(c.X-130)/150-.15, 0, 1), "#2a1b18", .8)
# bicimsiz koyu golgeler sahneyi bir magara gibi sarar
dk = np.maximum(c.poly([(-9, -9), (92, -9), (66, 14), (40, 26), (30, 48), (17, 66), (13, 90), (-9, 100)], True), c.poly([(170, -9), (300, -9), (300, 96), (281, 84), (274, 58), (252, 40), (222, 24), (186, 14)], True))
c.fill(c.blur(dk, 7), "#140d0d", .86)

# ---- uzaktakiler: Angelus cifti ve ip atlayan kiz (isik arkadan, golgeler bize dogru) ----
def sil(ms, col="#2a1a18"):
    m = np.maximum.reduce(ms); c.fill(m, col); c.fill(np.clip(m-c.shift(m, .5, .25), 0, 1), "#c79a66", .55)
def shade(x, y, dx, w): c.fill(c.blur(c.poly([(x-w, y), (x+w, y), (x+dx+w*1.7, E+2), (x+dx-w*1.7, E+2)]), .5)*gm, "#2a1a18", .62)
def man(x, y, k):
    P = lambda q: [(x+a*k, y+b*k)+tuple(w*k for w in r) for a, b, *r in q]
    return [c.stroke(P([(-1.7, 0, 1.9), (-1.6, -9, 2.6)]), smooth=False), c.stroke(P([(1.7, 0, 1.9), (1.4, -9, 2.6)]), smooth=False), c.poly(P([(-3.2, -8), (-4, -13), (-3.4, -17.6), (-.6, -19.8), (2.6, -18.4), (3.2, -13.6), (2.7, -8)]), True),
        c.ellipse(x+3*k, y-20.6*k, 1.9*k, 2.3*k, -42), c.stroke(P([(-1.6, -16.6, 2), (.8, -12.8, 1.7), (4.4, -13.6, 1.3)])), c.ellipse(x+4.9*k, y-12.6*k, 1.1*k, 2.5*k, 12)]
def woman(x, y, k):
    P = lambda q: [(x+a*k, y+b*k)+tuple(w*k for w in r) for a, b, *r in q]
    return [c.poly(P([(-3.8, 0), (-3.6, -6), (-2.2, -12), (1.8, -12), (3.9, -6), (4.3, 0)])), c.poly(P([(-2.6, -11), (-2.8, -15), (-.4, -18.4), (2.6, -17.4), (3, -13), (2, -10.6)]), True),
        c.ellipse(x-2.7*k, y-18.8*k, 2*k, 2.4*k, 42), c.stroke(P([(1.6, -16, 1.8), (-1.6, -12.8, 1.6), (-3.8, -15, 1.3)]))]
shade(74, 99, -13, 2.4); shade(92, 100, -10, 3)
sil(man(74, 99, 1.12)); sil(woman(92, 100, 1.12))
gx, gy, k = 214, 95, .92; shade(gx, gy+3, 10, 1.4); q = lambda p: [(gx+a*k, gy+b*k)+tuple(w*k for w in r) for a, b, *r in p]
sil([c.poly(q([(-1.2, -12.5), (1.4, -12.5), (4.2, -5.4), (-3.4, -4.6)])), c.ellipse(gx+.3*k, gy-15*k, 1.8*k, 2.1*k), c.stroke(q([(1.4, -16, 1.5), (3.4, -15.4, 1.1), (4.8, -16.4, .5)])), c.stroke(q([(-1.2, -5, 1.4), (-1.8, -.4, 1.2)]), smooth=False),
     c.stroke(q([(1.4, -5, 1.4), (3.4, -2.6, 1.2), (1.6, -.8, 1.1)]), smooth=False), c.stroke(q([(-1, -12, 1.2), (-4.2, -9.4, 1), (-6, -10.4, .9)]), smooth=False), c.stroke(q([(1, -12, 1.2), (4.6, -9.4, 1), (6.4, -10.4, .9)]), smooth=False)], "#33201c")
c.fill(c.stroke(q([(-6, -10.4), (-8.6, -17), (-5, -23.6), (.4, -25.4), (5.6, -23.4), (8.8, -17), (6.4, -10.4)]), .62), "#2a1a18", .95)

# ---- uc boyutlu takim: x saga, y uzaga, z yukari ----
el = np.radians(36); se, ce = np.sin(el), np.cos(el); X0, Y0 = 158, 171
V = np.array([0, -ce, se]); L = np.array([-.66, -.22, .60]); L /= np.linalg.norm(L); HV = (V+L)/np.linalg.norm(V+L)
U1 = np.cross(L, [0, 1, 0]); U1 /= np.linalg.norm(U1); U2 = np.cross(L, U1)
proj = lambda p: (X0+p[..., 0], Y0-p[..., 1]*se-p[..., 2]*ce)
def normals(p, out):
    a = np.gradient(p, axis=0); b = np.gradient(p, axis=1); n = np.cross(a, b); n /= np.linalg.norm(n, axis=-1, keepdims=True)+1e-9
    return n*np.where((n*out).sum(-1, keepdims=True) < 0, -1, 1)
meshes = []  # (noktalar, normaller, renk, parlaklik, us)
def add(p, out, col, sp, ex, n=None): meshes.append((p, normals(p, out) if n is None else n, np.broadcast_to(col, p.shape), sp, ex))
th = np.linspace(0, 2*np.pi, 200)
def revolve(prof, axis, org, col, sp, ex, sy=1., m=60):
    """prof: (r, t) egrisi; axis boyunca doner."""
    q = curve(prof, False, max(4, m//len(prof))); ax = np.array(axis, float); ax /= np.linalg.norm(ax); a = np.cross(ax, [0, 1, 0]); a /= np.linalg.norm(a); b = np.cross(ax, a)
    d = np.cos(th)[None, :, None]*a+np.sin(th)[None, :, None]*b*sy; p = np.array(org)+q[:, 0, None, None]*d+q[:, 1, None, None]*ax
    t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True)+1e-9
    n = d*(-t[:, 1, None, None])+ax*t[:, 0, None, None]; return p, n, col, sp, ex

# tabak
p, n, *_ = revolve([(.1, 0), (30, 0), (58, .2), (66, 2.2), (74, 7), (82, 9.4), (97, 11.6), (99, 11.4), (98, 10), (80, 5), (62, -2)], (0, 0, 1), (0, 0, 0), None, 0, 0, .90, 110)
r = np.hypot(p[..., 0], p[..., 1]/.9)[..., None]; dish = rgb("#e6d6b4")*(1-.06*np.sin(p[..., :1]*.07+p[..., 1:2]*.05))
dish = np.where(abs(r-92.5) < 1.1, rgb("#8a6a4a"), dish); add(p, None, dish*.93, .10, 20, n)

# ahize: kemerli kol, solda duz kulaklik, sagda acilan agizlik
A = np.radians(17); O = np.array([-3, 19, 0]); W = lambda s, t, z: np.stack(np.broadcast_arrays(O[0]+s*np.cos(A)-t*np.sin(A), O[1]+s*np.sin(A)+t*np.cos(A), z), -1).astype(float)
def tube(path, col, sp, ex, flat=1.):
    q = curve(path, False, 16); T = np.gradient(q[:, :3], axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); S = np.array([-np.sin(A), np.cos(A), 0]); N2 = np.cross(T, S)
    d = np.cos(th)[None, :, None]*S*flat+np.sin(th)[None, :, None]*N2[:, None]; p = q[:, None, :3]+q[:, 3, None, None]*d; add(p, d, col, sp, ex, None)
BK = rgb("#17171b")
tube([(*W(s, 0, z), rr) for s, z, rr in ((-55, 24, 5), (-50, 30, 6.6), (-38, 35, 6.4), (-18, 38.5, 6.8), (4, 39, 7), (26, 36.5, 6.5), (42, 32, 6.4), (51, 26, 6.6), (54, 21, 5.6))], BK, 1., 34, .95)
D = lambda s: W(s, 0, 0)-W(0, 0, 0)
for s, tilt, prof in ((-52, .16, [(.1, 31), (5, 30), (8.4, 26), (9.6, 21), (14.6, 18), (17.4, 15.4), (18, 11), (18, 6), (17, 4), (14, 3.4), (.1, 3.2)]),
                      (51, -.20, [(.1, 30), (5, 29.4), (7.6, 25), (7.6, 19), (9, 13.6), (13, 8.6), (18.6, 5), (19.4, 3.4), (18, 2.4), (.1, 3)])):
    p, n, *_ = revolve(prof, W(0, 0, 0)*0+np.array([0, 0, 1])+D(1)*tilt, W(s-tilt*4, 0, 0), None, 0, 0, 1, 90); add(p, None, BK, 1., 34, n)

# sardalya: yan yatmis govde, sirt koyu, karin gumus, izgara izleri yanik
def fish(cx, cy, ang, ln, bend, seed, side=1, lift=0.):
    r = np.random.default_rng(seed); s = np.linspace(0, 1, 240)[:, None]; a = np.linspace(0, 2*np.pi, 130)[None]
    h = np.interp(s, [0, .015, .05, .12, .22, .36, .52, .68, .80, .87, .90], [.10, .22, .42, .66, .86, 1, .97, .74, .46, .27, .27])*10.2; h = gaussian_filter(h, (4, 0)); L0 = ln*.88
    v = np.cos(a); u = (s-.45)*L0; off = bend*((s-.45)*2)**2; th0 = h*.66+.3
    y = v*h*side+off; z = th0*np.sin(a)+th0+.4+lift
    dent = 1-.10*np.exp(-((s-.215)/.012)**2); z = z*dent
    ca, sa = np.cos(ang), np.sin(ang); M = lambda u, y, z: np.stack(np.broadcast_arrays(cx+u*ca-y*sa, cy+u*sa+y*ca, z), -1).astype(float)
    p = M(u, y, z); ctr = M(u, off, th0+.4+lift)
    vv, S = np.broadcast_arrays(v, s); wob = gaussian_filter(r.random(vv.shape), (5, 4)); wob = (wob-wob.mean())/wob.std()
    col = c.ramp(np.clip((vv+wob*.07+1)/2, 0, 1), [(0, "#fbf0d2"), (.32, "#e6dbbe"), (.56, "#bdb29a"), (.68, "#7f7468"), (.82, "#453a36"), (1, "#2a201f")])
    K = lambda m, cc: col*(1-np.clip(m, 0, 1)[..., None])+rgb(cc)*np.clip(m, 0, 1)[..., None]
    col = K(.42*np.exp(-((vv-.02)/.16)**2)*(S > .2), "#b9793f")                       # altin kizarmis serit
    sc = (np.sin(S*150+vv*5)*np.sin(S*150-vv*9)); col = K(np.clip(sc-.35, 0, 1)*.40*(S > .24)*(S < .84), "#2e2320")
    gr = np.zeros_like(S)
    for i in range(5): gr = np.maximum(gr, np.exp(-((S-(.33+i*.115)-vv*.045)/.013)**2))
    col = K(gr*(.85+.12*wob), "#160d0b")
    col = K((S < .21)*.34, "#7a5a3c"); col = K(.8*np.exp(-((S-.215+.03*vv**2)/.009)**2)*(abs(vv) < .85), "#2a1b17")  # bas ve solungac
    col = K(.8*np.exp(-((vv+.25+S*1.2)/.10)**2)*(S < .075), "#1c100e")                    # agiz
    e = np.hypot((S-.088)*L0, (vv-.20)*h*1.05); col = K(np.clip((2.3-e)*1.6, 0, 1), "#b99d72"); col = K(np.clip((1.6-e)*2.2, 0, 1), "#0c0808")
    add(p, p-ctr, col, .55, 22)
    # catal kuyruk ve yuzgecler: yassi yelpaze
    t = np.linspace(0, 1, 40)[:, None]; w = np.linspace(-1, 1, 60)[None]; reach = (.30+.70*abs(w)**1.1)*17; e0 = bend*((.88-.45)*2)**2
    pu = (.865-.45)*L0+t*reach; py = e0+bend*.12*t*8/8+w*(1.8+t*9.4*(.55+.45*abs(w))); tc = c.ramp(np.clip(.5+.5*np.sin(w*34)*np.ones_like(t)-t*.35, 0, 1), [(0, "#2a1b17"), (1, "#a08158")])
    pt = M(pu, py*np.ones_like(t), 3.2+lift+np.sin(w*34)*.2); add(pt, np.array([0, 0, 1.]), tc, .15, 12)
    for u0, u1, sg, ht in ((.42, .56, 1, 5.2), (.58, .66, -1, 3.4)):
        w2 = np.linspace(0, 1, 40)[None]; su = u0+(u1-u0)*w2; hh = np.interp(su, s[:, 0], h[:, 0]); oo = bend*((su-.45)*2)**2
        pf = M((su-.45)*L0+t*4, oo+sg*side*(hh*.86+t*ht*(1-w2)**.7), 5.4+lift-2.2*t); add(pf, np.array([0, 0, 1.]), c.ramp(np.clip(.5+.5*np.sin(w2*30)*np.ones_like(t), 0, 1), [(0, "#2e1f1a"), (1, "#8d6e4c")]), .1, 12)
rd = np.radians
fish(23, 13, rd(114), 92, 3, 3, 1)                    # kolun altindan gecer
fish(-17, -27, rd(-8), 98, -4, 5, -1, 1.4)
fish(-3, -48.5, rd(4), 92, 4, 9, -1, .6)

# ---- golge haritasi: isiktan bakinca en ondeki nokta ----
CELL = .9; NG = 520; sm = np.full((NG, NG), -1e9)
idx = lambda p: (((p@U1)/CELL+NG/2).astype(int).clip(1, NG-2), ((p@U2)/CELL+NG/2).astype(int).clip(1, NG-2))
for p, *_ in meshes:
    f = p.reshape(-1, 3); i, j = idx(f); np.maximum.at(sm, (i, j), f@L)
def lit(p, bias=2.6):
    o = 0
    for a in np.linspace(-2.2, 2.2, 8):
        for b in np.linspace(-2.2, 2.2, 8):
            i, j = idx(p+U1*a+U2*b); o = o+(sm[i, j] < p@L+bias)
    return o/64

# ---- masa ----
top = (c.Y >= E+(c.X-144)*.012).astype(float); gr = 1+((c.noise(.7, 12)-.5)*.30+(c.noise(3.4, 40)-.5)*.42)[..., None]
c.fill(top, np.clip(c.ramp((c.Y-E)/118, [(0, "#6b4c3a"), (.3, "#7d5a42"), (.65, "#6a4735"), (1, "#3b2621")])*gr, 0, 1))
c.fill(top*np.clip((c.X-190)/130, 0, 1), "#1c1210", .6); c.fill(top*np.exp(-((c.X-40)/70)**2-((c.Y-160)/50)**2), "#c0946a", .30)
wp = np.stack([c.X-X0, -(c.Y-Y0-2*ce)/se, np.full_like(c.X, -2.)], -1)
sh = c.blur(1-lit(wp), .9)*top; c.mul(sh, .20)
c.mul(c.blur(c.ellipse(X0+4, Y0+7, 84, 45), 3)*top, .35)
c.fill(c.stroke([(0, E-1.7), (288, E+1.7)], .8, False), "#caa273", .7)

# ---- yuzeyleri uzaktan yakina boya ----
Q, C, Z = [], [], []
for p, n, col, sp, ex in meshes:
    s = lit(p+n*1.2)[..., None]; d = np.clip(n@L, 0, 1)[..., None]*s; up = (.5+.5*n[..., 2:]); back = np.clip(n@np.array([-.1, .8, .55]), 0, 1)[..., None]
    k = col*(d*np.array([1.02, .97, .86])+up*np.array([.17, .14, .13])+back*np.array([.12, .10, .07]))
    k = k+sp*(np.clip(n@HV, 0, 1)[..., None]**ex*s*.85+np.clip(n@np.array([0, .30, .95]), 0, 1)[..., None]**14*.10+(sp > .9)*np.clip(n@np.array([-.10, .55, .83]), 0, 1)[..., None]**12*.42)*np.array([1, .94, .80])
    x, y = proj(p); xy = np.stack([x, y], -1)*SS
    Q.append(np.stack([xy[:-1, :-1], xy[:-1, 1:], xy[1:, 1:], xy[1:, :-1]], 2).reshape(-1, 8)); C.append(((k[:-1, :-1]+k[1:, 1:])/2).reshape(-1, 3)); w = p@V; Z.append(((w[:-1, :-1]+w[1:, 1:])/2).reshape(-1))
Q, C, Z = np.vstack(Q), np.vstack(C), np.concatenate(Z); o = np.argsort(Z); C = (np.clip(C, 0, 1)*255).astype(int)
im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im)
for i in o: d.polygon(Q[i].tolist(), fill=tuple(C[i].tolist()))
c.px = np.asarray(im, float)/255
c.mul(np.clip((c.Y-206)/40, 0, 1), .5)
c.save("sardines")
