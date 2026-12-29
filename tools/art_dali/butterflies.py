"""Landscape with Butterflies (1956 dolayi) uzerine: puruzlu sicak kaya, onunde iki kelebek, uzun golgeler, mavi gok."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter, map_coordinates
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 226, seed=23); X, Y = c.X, c.Y; H = 163
smooth = lambda a, b, v: (lambda t: t*t*(3-2*t))(np.clip((v-a)/(b-a), 0, 1))

# ---- gok, ince bulut ----
c.vgrad(0, H+1, [(0, "#2f6fae"), (.35, "#5f9bca"), (.7, "#a3c8dc"), (1, "#eee6cb")], np.ones_like(X))
cl = c.noise(3.2, 26)*.6+c.noise(1.5, 8)*.25+c.noise(7, 40)*.35
c.fill(smooth(.62, .86, cl)*smooth(6, 50, Y)*(Y < H), "#fbf4e4", .75)
# ---- uzak tepeler ----
for pts, a, b in (([(150, 156), (186, 152), (206, 147), (226, 150), (244, 154), (262, 151), (288, 146)], "#8fb0c4", "#c3cfcd"),
                  ([(150, 161), (190, 160), (214, 157), (238, 159), (262, 160), (288, 156)], "#9c8f86", "#cbb596")):
    m = c.poly(list(curve(pts))+[(288, 170), (150, 170)]); g = c.noise(1.2, 3)
    c.fill(m, c.ramp((Y-146)/18+(g-.5)*.5, [(0, a), (1, b)]))
# ---- ova ----
gm = smooth(H-.4, H+.4, Y); c.fill(gm, c.ramp((Y-H)/(226-H), [(0, "#e6cc9b"), (.18, "#d9ae6d"), (.55, "#bd8142"), (1, "#7d4a24")]))
c.px *= 1+((c.noise(.7, 8)-.5)*.22*gm+(c.noise(2.5, 22)-.5)*.22*gm)[..., None]

# ---- kaya: solda tasan yuksek kutle, sagda golgeli yan yuz ----
edge = curve([(171, -6), (168, 12), (174, 30), (170, 48), (176, 66), (173, 86), (179, 104), (174, 122), (180, 142), (177, 160), (184, 178), (186, 197)], n=20)
jag = np.interp(np.arange(len(edge)), np.arange(0, len(edge), 5), c.rng.normal(0, .9, len(np.arange(0, len(edge), 5)))); edge[:, 0] += jag
side = curve([(181, -6), (180, 16), (185, 36), (181, 58), (187, 80), (185, 100), (191, 122), (188, 146), (195, 168), (199, 188)], n=20)
base = [(186, 197), (176, 200), (168, 198.5), (150, 202), (138, 201.5), (122, 205.5), (104, 206), (92, 209), (70, 208.5), (50, 212), (32, 211), (12, 215), (-8, 215)]
# kayanin uzun golgesi saga, ovaya
sh = c.poly([(150, 200), (199, 187), (300, 181), (300, 197), (240, 201), (186, 199)]); c.mul(c.blur(sh, 1.0)*gm, .45)
sd = c.poly(list(edge)+list(side[::-1])); fr = c.poly(list(edge)+[(-8+0*0, 216)][:0]+list(curve(base))+[(-8, -8)])
# genis yumusak yuzeyler, birkac derin catlak, cok hafif tane
def catlak(x, y, yon, boy, w):
    q = [(x, y, w)]; k = int(boy/4)
    for i in range(k): x += np.cos(yon)*4+c.rng.normal(0, 1.1); y += np.sin(yon)*4+c.rng.normal(0, 1.1); q.append((x, y, w*(1-(i+1)/k)+.15))
    return c.stroke(q, smooth=False)
cat = np.maximum.reduce([catlak(*q) for q in ((28, -4, 1.45, 96, 1.5), (8, 96, 1.2, 70, 1.2), (150, -4, 1.75, 60, 1.3), (96, 150, 1.4, 52, 1.4), (168, 112, 1.9, 62, 1.2), (74, -4, 1.7, 34, 1.0), (128, 176, 1.8, 24, .8))]); cat = c.blur(cat, .3)*np.clip(c.noise(3, 3)*1.6, .25, 1)
yarik = c.noise(26, 15)*20+c.noise(9, 5)*6+c.noise(3, 2)*1.6+c.noise(.8, .9)*.22-cat*2.2
sh1 = c.light(yarik*1.0, (-.62, -.45, .62))
t = np.clip((sh1-.62)*.95+.68+(c.noise(20, 2.5)-.5)*.16, 0, 1)
col = c.ramp(t, [(0, "#5a2c16"), (.3, "#96501f"), (.55, "#c47a35"), (.78, "#e0a050"), (1, "#f6cd84")])
c.fill(np.maximum(sd, fr), "#4a2616"); c.fill(sd, c.ramp(np.clip(c.light(yarik, (.6, -.3, .7))-.35, 0, 1), [(0, "#381d15"), (.6, "#6b3c24"), (1, "#97613c")]))
c.fill(fr, col); c.mul(fr*cat, .45)
big = c.noise(16, 20); c.px *= 1+((big-.5)*.35*fr)[..., None]; c.mul(fr*smooth(150, 215, Y), .82); c.fill(fr*smooth(70, -20, X+Y*.5), "#ffe0a0", .22)
c.fill(c.stroke(np.c_[edge, np.full(len(edge), .8)], smooth=False)*(Y < 197), "#f3c783", .35)
# dip golgesi
c.mul(c.blur(c.stroke([(-8, 217, 3), (50, 212, 3), (104, 208, 3), (150, 202, 3), (186, 198, 2.4)]), 1.1), .5)

# ---- kanat dokusu: govde solda, kanat saga acilir ----
OX, OY, TW, TH = 4, 86, 112, 168
class Wing:
    def __init__(s, kind):
        blue = kind == "blue"; t = s.t = Canvas(TW, TH, seed=5 if blue else 9); P = lambda q: [(a+OX, b+OY)+tuple(r) for a, b, *r in q]
        u, v = t.X-OX, t.Y-OY; ang, rad = np.arctan2(v, u+8), np.hypot(u+8, v)
        nz = gaussian_filter(t.rng.random((900, 160)), (1.1, 2.2)); nz = (nz-nz.mean())/nz.std()
        fib = map_coordinates(nz, [np.mod((ang+2)*210, 899), rad*1.25], order=1, mode="wrap")
        if blue:
            fo = [(1, -5), (22, -31), (48, -56), (74, -73), (90, -78), (98, -72), (97, -57), (90, -39), (86, -22), (82, -7), (55, 1), (25, 4), (1, 4)]
            ho = [(1, -2), (26, -6), (56, -8), (76, 0), (84, 17), (82, 36), (74, 52), (62, 64), (50, 74), (38, 69), (24, 56), (12, 36), (3, 14)]
        else:
            fo = [(1, -5), (20, -30), (44, -50), (68, -61), (84, -61), (90, -51), (88, -36), (82, -20), (76, -6), (50, 0), (24, 4), (1, 4)]
            ho = [(1, -2), (24, -5), (50, -6), (69, 2), (77, 18), (75, 36), (64, 52), (48, 60), (32, 57), (18, 44), (8, 26), (2, 10)]
        s.parts = []
        for name, o in (("h", ho), ("f", fo)):
            full = curve(o, True, 24); m = np.array(full); n = len(o)
            # dis kenar: hafif dalgali
            i0, i1 = ((4, 9) if blue else (3, 8)) if name == "f" else ((3, 10) if blue else (3, 9))
            k0, k1 = i0*24, i1*24; tt = np.arange(k0, k1); mid = np.array([30, -14 if name == "f" else 26])
            nv = 8 if name == "f" else 8; wav = np.abs(np.sin(np.linspace(0, np.pi*nv, len(tt)))); d = m[tt]-mid; d /= np.linalg.norm(d, axis=1, keepdims=True)
            m[tt] += d*(wav[:, None]-.5)*(1.7 if blue else 1.0); mask = t.poly(P(m)); margin = m[k0:k1]
            dist = distance_transform_edt(1-(t.stroke(P(margin), .3, False) > .5))/SS
            # damarlar: hucre + uca giden kollar
            if name == "f": cell = [(2, -2), (18, -20), (36, -37), (47, -40), (49, -31), (43, -21), (24, -8), (2, -1)]; hub = lambda f: np.array([(47, -41), (49, -37), (50, -33), (48, -28), (45, -23), (39, -18), (30, -12), (20, -6), (14, -2)])[f]
            else: cell = [(2, 0), (20, 0), (36, 3), (43, 11), (40, 22), (28, 24), (14, 14), (2, 2)]; hub = lambda f: np.array([(22, -1), (33, 2), (40, 6), (43, 12), (42, 19), (37, 23), (29, 24), (18, 18), (10, 11)])[f]
            sc = 1 if blue else .93; ends = [margin[min(len(margin)-1, int(round(j*(len(margin)-1)/8)))] for j in range(9)]
            V = np.zeros_like(t.X); V = np.maximum(V, t.stroke(P([(a*sc, b*sc, .85) for a, b in cell])))
            for j in range(9):
                h = hub(j)*sc; e = ends[j]; mm = (h+e)/2+np.array([1.5, -2.5 if name == "f" else -1]); V = np.maximum(V, t.stroke(P([(*h, 1.0), (*mm, .8), (*e, .7)])))
            dv = distance_transform_edt(V < .5)/SS
            r = rad/95
            if blue:
                C = t.ramp(r+fib*.018, [(0, "#8fb4c8"), (.2, "#cfe6ec"), (.42, "#e9f5f2"), (.62, "#a9d6ea"), (.8, "#5fa9d8"), (1, "#2d70b4")])
                band = 10.5 if name == "f" else 9.5; dark, light_ = "#1c2440", "#e8f2ee"
            else:
                C = t.ramp(r+fib*.02, [(0, "#d9a020"), (.2, "#f4cf3c"), (.5, "#ffe65e"), (.75, "#fbd035"), (1, "#f0a022")])
                band = 8 if name == "f" else 6; dark, light_ = "#4a2812", "#ffe37a"
            t.px = C*(1+fib*.035)[..., None]
            # damar cevresi pullu koyulasma
            t.fill(np.exp(-(dv/1.5)**2), "#3f6f9c" if blue else "#c07a1c", .24)
            # koyu kenar bandi, damar boyunca ice sivrilir
            b = band+np.exp(-(dv/1.6)**2)*(4.5 if blue else 2.5)+fib*.5; apex = np.exp(-(((u-(94 if blue else 86))/20)**2+((v+(74 if blue else 58))/17)**2))*(9 if blue else 7)*(name == "f")
            t.fill(smooth(1.2, -1.2, dist-b-apex), dark, .96); 
            costa = t.stroke(P([(*p, 2.0) for p in full[0:i0*24:6]]), smooth=False)*(name == "f"); t.fill(costa, dark, .8)
            for j in range(8):
                e = margin[int((j+.5)*(len(margin)-1)/8)]; d = np.array([26, -16 if name == "f" else 24])-e; d /= np.hypot(*d); q = e+d*(4.4 if blue else 3.6); a = np.degrees(np.arctan2(d[1], d[0]))
                t.fill(t.ellipse(q[0]+OX, q[1]+OY, 1.3, 2.3 if blue else 1.9, a), light_, .95)
                if blue and name == "h":
                    q = e+d*14; w = t.ellipse(q[0]+OX, q[1]+OY, 3.3, 3.3); t.fill(w, "#16203c", .9); t.fill(t.ellipse(q[0]+OX, q[1]+OY, 2.2, 2.2), "#e58a3a", .95); t.fill(t.ellipse(q[0]+OX, q[1]+OY, 1.0, 1.0), "#14182c")
            if name == "f":
                q = (52*sc, -36*sc); w = t.ellipse(q[0]+OX, q[1]+OY, 2.4, 5.2, -25)
                t.fill(w, "#1c2440" if blue else "#5a2a14", .9)
                if blue: t.fill(t.ellipse(q[0]-11+OX, q[1]+5+OY, 1.9, 4.6, -25), "#1c2440", .75)
            elif not blue: t.fill(t.ellipse(44+OX, 16+OY, 4, 3.6), "#e5701c", .95); t.fill(t.ellipse(44+OX, 16+OY, 1.4, 1.3), "#fff0b0", .9)
            for q0, q1 in (((8, -7), (43, -36)), ((12, -5), (44, -28))) if name == "f" else (((8, 4), (38, 9)), ((10, 8), (37, 17))): t.fill(t.stroke(P([(*q0, .7), (*q1, .5)]), smooth=False), "#5a7f9c" if blue else "#b8781e", .6)
            t.fill(V, "#22304e" if blue else "#6b3a14", .72)
            # govdeye yakin tuyler
            t.fill(np.exp(-(rad/20)**2)*np.clip(.6+fib*.25, 0, 1), "#6d7f8c" if blue else "#8a5a1e", .6)
            s.parts.append((t.px.copy(), mask, V))

def rot(yaw, pitch, roll):
    a, b, g = np.radians([yaw, pitch, roll]); ca, sa, cb, sb, cg, sg = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(g), np.sin(g)
    return np.array([[cg, -sg, 0], [sg, cg, 0], [0, 0, 1]])@np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]])@np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]])
LS = np.array([-.56, -.44, .70]); LS /= np.linalg.norm(LS)   # isik: sol ust on
N = 22
def raster(P2, UV, SHD):
    """Ucgen agini u,v ve isik haritasina cevirir."""
    U = np.full((c.H, c.W, 3), -9.0); Q = P2*SS
    for i in range(N):
        for j in range(N):
            for tri in (((i, j), (i+1, j), (i, j+1)), ((i+1, j), (i+1, j+1), (i, j+1))):
                p = np.array([Q[k] for k in tri]); a = np.array([[*UV[k], SHD[k]] for k in tri])
                x0, y0 = np.maximum(np.floor(p.min(0)).astype(int), 0); x1, y1 = np.ceil(p.max(0)).astype(int)+1; x1, y1 = min(x1, c.W), min(y1, c.H)
                if x0 >= x1 or y0 >= y1: continue
                yy, xx = np.mgrid[y0:y1, x0:x1]; e1, e2 = p[1]-p[0], p[2]-p[0]; det = e1[0]*e2[1]-e1[1]*e2[0]
                if abs(det) < 1e-6: continue
                dx, dy = xx-p[0, 0], yy-p[0, 1]; w1 = (dx*e2[1]-dy*e2[0])/det; w2 = (dy*e1[0]-dx*e1[1])/det
                ok = (w1 >= -.03) & (w2 >= -.03) & (w1+w2 <= 1.03); U[y0:y1, x0:x1][ok] = (a[0]+w1[..., None]*(a[1]-a[0])+w2[..., None]*(a[2]-a[0]))[ok]
    return U

def butterfly(w, cx, cy, k, R, open_l, open_r, wall, seed, ground=None):
    """open_*: kanadin duzlemden kalkis acisi; wall: kaya yuzeyine uzaklik."""
    jobs = []
    def P3(x, y, z=0): return (R@np.array([x, y, z]))*k
    def proj(p): f = 1+p[2]/420; return np.array([cx+p[0]*f, cy+p[1]*f])
    def shadow(p):
        h = p[2]+wall; q = np.array([cx+p[0]-LS[0]/LS[2]*h, cy+p[1]-LS[1]/LS[2]*h])
        if ground is not None:
            g = ground-.06*(q[0]); o = q[1]-g
            if o > 0: q = np.array([q[0]+o*1.5, g+o*.42])       # kayadan yere kirilir
        return q
    for side, dih in ((-1, open_l), (1, open_r)):
        for pi, (tex, mask, V) in enumerate(w.parts):
            us = np.linspace(-3, 106, N+1); vs = np.linspace(-84, 12, N+1) if pi == 1 else np.linspace(-14, 80, N+1)
            pts = np.zeros((N+1, N+1, 3)); uv = np.zeros((N+1, N+1, 2)); a = np.radians(dih+(5 if pi == 1 else -3))
            for i, uu in enumerate(us):
                for j, vv in enumerate(vs):
                    bend = -.0022*uu*uu+1.6*np.sin(vv*.09+uu*.03+seed)*min(1, abs(uu)/40)
                    pts[i, j] = P3(side*(uu*np.cos(a)-bend*np.sin(a)), vv, uu*np.sin(a)+bend*np.cos(a)); uv[i, j] = uu, vv
            du, dv = np.gradient(pts, axis=(0, 1)); n = np.cross(du, dv); n /= np.linalg.norm(n, axis=-1, keepdims=True); n *= np.where(n[..., 2:] < 0, -1, 1)
            P2 = np.array([[proj(p) for p in r] for r in pts]); S2 = np.array([[shadow(p) for p in r] for r in pts])
            jobs.append((pts[..., 2].mean(), tex, mask, V, raster(P2, uv, n@LS), raster(S2, uv, n@LS)))
    def samp(img, U): return map_coordinates(img, [(U[..., 1]+OY)*SS, (U[..., 0]+OX)*SS], order=1, mode="constant")
    # golge: kanattan gecen isik golgeyi hafifce boyar
    A = np.zeros_like(X); T = np.ones_like(c.px)
    for _, tex, mask, V, U, S in jobs:
        m = samp(mask, S)*(S[..., 0] > -2.9); A = np.maximum(A, m); T = T*(1-m[..., None])+T*m[..., None]*np.stack([samp(tex[..., q], S) for q in range(3)], -1)
    body = [(0, -9, 3, 5), (0, 0, 3, 7.5), (0, 12, 2, 6), (0, 24, 1, 4.6), (0, 35, 0, 2)]
    bs = c.stroke([(*shadow(P3(a, b, z)), r*k) for a, b, z, r in body]); A = np.maximum(A, bs); T *= (1-bs*.8)[..., None]
    rock = np.maximum(fr, gm*(Y > 196)); A = c.blur(A, .7)*rock; T = np.stack([c.blur(T[..., q], 1.1) for q in range(3)], -1)
    c.px = c.px*(1-A[..., None]*(1-(.10+.62*T**1.5)*np.array([.90, .92, 1.15])))
    # kanatlar: uzaktan yakina
    order = [0, 1, 2, 3] if jobs[1][0] < jobs[3][0] else [2, 3, 0, 1]
    for q in order:
        _, tex, mask, V, U, S = jobs[q]; m = samp(mask, U)*(U[..., 0] > -2.9)
        sheet = np.stack([samp(tex[..., z], U) for z in range(3)], -1); l = np.clip(U[..., 2], -1, 1)
        if q % 2: c.mul(c.blur(c.shift(m, 1.3, 1.8), 1.1)*prev, .62)
        lit = (.54 if w is BL else .66)+.60*np.clip(l, 0, 1)**.9; glow = np.clip(.62-l, 0, 1)              # isiga ters kanat icten isildar
        sheet = sheet**(1+.35*glow[..., None])*lit[..., None]+glow[..., None]*sheet*np.array([.42, .34, .18])
        c.fill(m, np.clip(sheet+.20*np.clip(l-.90, 0, .1)[..., None]*10*.5, 0, 1)); prev = m
    # govde: gogus tuylu, karin bogumlu
    pr = lambda q: [(*proj(P3(a, b, z)), r*k*1.22) for a, b, z, r in q]
    st = [(0, "#17131c"), (.4, "#4a4048"), (.75, "#93827a"), (1, "#e6d3b4")] if w is BL else [(0, "#24140c"), (.4, "#6b431e"), (.75, "#b98a3e"), (1, "#f7dc92")]
    ab = c.stroke(pr([(0, 6, 3, 6), (0, 16, 3, 6.6), (0, 28, 2, 5), (0, 39, 1, 2)])); th = c.stroke(pr([(0, -7, 4, 6.5), (0, 0, 5, 9), (0, 7, 4, 7)])); hd = c.stroke(pr([(0, -13, 4, 6.4), (0, -14.5, 4, 5.6)]))
    ax = R[:, 1]; along = (X-cx)*ax[0]+(Y-cy)*ax[1]; ring = np.sin(along/k*1.9)*.35*k
    c.mul(c.blur(c.shift(np.maximum(ab, th), .9, 1.2), .9)*np.maximum.reduce([samp(j[2], j[4]) for j in jobs]), .55)
    c.solid(ab, st, LS, 3*k, ring); c.solid(th, st, LS, 4*k, c.noise(.35, .35)*.9*k); c.solid(hd, st, LS, 2.4*k)
    for sg in (-1, 1):
        c.fill(c.stroke(pr([(sg*1.5, -16, 5, .9), (sg*8, -30, 9, .75), (sg*19, -44, 12, .75)])), "#1d1620"); c.fill(c.stroke(pr([(sg*17.4, -42.4, 12, 1.3), (sg*20, -45, 12, 2.3)]), smooth=False), "#1d1620")
        e = proj(P3(sg*2.6, -14.5, 6)); c.fill(c.ellipse(e[0], e[1], 1.5*k, 1.7*k), "#0c0a10"); c.fill(c.ellipse(e[0]-.4*k, e[1]-.5*k, .5*k, .5*k), "#f2ead8")

BL, YL = Wing("blue"), Wing("yellow")
butterfly(BL, 106, 78, .68, rot(-14, 14, -12), 34, 20, 36, 0.)
butterfly(YL, 46, 165, .43, rot(-24, 10, 32), 40, 26, 19, 2., ground=214)
c.mul(np.clip((Y-205)/60, 0, 1), .75)
c.save("butterflies")
