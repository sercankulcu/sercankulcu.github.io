"""Three Young Surrealist Women Holding in Their Arms the Skins of an Orchestra (1936) uzerine: cicek basli uc kadin, gevsek calgilar, bos kumsal."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 224, seed=36); H = 128
L = np.array([-.66, -.46, .60]); L /= np.linalg.norm(L); HV = L+np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))

# ---- gok, ince deniz, bos kumsal ----
c.vgrad(0, H, [(0, "#4f7f9f"), (.3, "#7ba3b3"), (.6, "#b5c5b6"), (.84, "#e9dcae"), (1, "#f7e3a6")])
st = c.noise(4, 46); c.fill(np.clip((st-.55)*3.4, 0, 1)*np.clip(1-abs(c.Y-62)/60, 0, 1), "#f6ead0", .55)
c.vgrad(H, 224, [(0, "#d9bd86"), (.10, "#cfa969"), (.4, "#b98a4c"), (1, "#80562f")])
c.vgrad(H, H+5, [(0, "#7fa5a8"), (.6, "#96b3a8"), (1, "#dccb9c")])
g = np.clip((c.Y-H)/96, 0, 1); gm = (c.Y > H+5).astype(float)
c.px *= 1+(gm*((c.noise(.7, 7)-.5)*.16+(c.noise(3, 30)-.5)*.30)*(.3+.7*g))[..., None]
c.fill(gm*np.clip((c.noise(1.1, 34)-.6)*4, 0, 1)*(1-g)**2, "#f3e2b4", .55)

# ---- ortak takim ----
M = np.zeros_like(c.X); seen = np.zeros_like(c.X)   # M: o anki kadin ve calgisi, seen: bitmis olanlar
def put(m):
    global M; M = np.maximum(M, m); return m
def ribbon(path, col, w=1., bulge=.96, spec=.2, ex=20, wave=None, drop=(2.4, 2.2, 1.1, .55), m=30, amb=.36, cap=False):
    """path: (x, y, yari en); col(s, u) renk verir (s uzunluk, u enine -1..1); yuzey silindir gibi isik alir."""
    q = curve(path, False, 22); T = np.gradient(q[:, :2], axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)+1e-9
    N = np.stack([-T[:, 1], T[:, 0]], 1); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))]
    u = np.linspace(-1, 1, m)[None]; S = np.broadcast_to(s[:, None], (len(q), m)); U = np.broadcast_to(u, S.shape)
    P = q[:, None, :2]+(u*q[:, 2:3]*w)[..., None]*N[:, None]; b = U*bulge
    n = np.concatenate([b[..., None]*N[:, None], np.sqrt(1-b**2)[..., None]], -1)
    if wave is not None: n[..., :2] += wave(S, U)[..., None]*T[:, None]
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    k = col(S, U)*(amb*np.array([.94, .97, 1.10])+(1.12-amb)*np.clip(n@L, 0, 1)[..., None])+spec*np.clip(n@HV, 0, 1)[..., None]**ex*np.array([1, .96, .86])
    xy = P*SS; Q = np.stack([xy[:-1, :-1], xy[:-1, 1:], xy[1:, 1:], xy[1:, :-1]], 2).reshape(-1, 8); K = (np.clip((k[:-1, :-1]+k[1:, 1:])/2, 0, 1)*255).astype(int).reshape(-1, 3)
    mk = Image.new("L", (c.W, c.H), 0); d = ImageDraw.Draw(mk)
    for a in Q: d.polygon(a.tolist(), fill=255)
    mk = np.asarray(mk, float)/255
    if drop: c.mul(c.blur(c.shift(mk, *drop[:2]), drop[2])*(1-mk)*drop[3]*M, .25)
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for a, e in zip(Q, K): d.polygon(a.tolist(), fill=tuple(e.tolist()))
    c.fill(np.clip(c.blur(mk, .12), 0, 1)*(mk > 0), np.asarray(im, float)/255); return put(mk)
flat = lambda h: (lambda S, U: np.broadcast_to(rgb(h), S.shape+(3,)))
SKIN = flat("#e7b18a")
class Body:
    """Yerel birim: ayak 0, tepe -100."""
    def __init__(s, x, y, k): s.x, s.y, s.k = x, y, k
    def p(s, pts): return [(s.x+a*s.k, s.y+b*s.k)+tuple(w*s.k for w in r) for a, b, *r in pts]
    def bump(s, x, y, rx, ry, h, a=0): return c.bump(s.x+x*s.k, s.y+y*s.k, rx*s.k, ry*s.k, h*s.k, a)
    def dress(s, edge, stops, extra, n, ph, amp, rd=6):
        """edge: (y, sol x, sag x); kivrimlar iki kenar arasinda belden etege acilir."""
        e = curve(edge, False, 16); l = [(x, y) for y, x, _ in e]; r = [(x, y) for y, _, x in e]; m = c.poly(s.p(l+r[::-1]))
        o = np.argsort(e[:, 0]); y = (c.Y-s.y)/s.k; xl, xr = (np.interp(y, e[o, 0], e[o, i]) for i in (1, 2)); u = ((c.X-s.x)/s.k-xl)/np.maximum(xr-xl, .5)
        a = np.interp(y, [v[0] for v in amp], [v[1] for v in amp]); w = ph+.8*np.sin(y*.05+ph)
        f = (1-abs(np.sin(u*n*1.57+w+.35*np.sin(y*.11)))**1.0)*.75+.45*np.sin(u*n*2.3+w*2.1-y*.03)
        z = 1.55*a*f*s.k+sum(s.bump(*b) for b in extra); c.solid(put(m), stops, L, rd*s.k, z); return m
    def arm(s, pts): return ribbon(s.p(pts), SKIN, spec=.10, ex=9, amb=.42)
    def hand(s, x, y, a, sg=1):
        """a: parmaklarin yonu (derece); dort parmak ve basparmak."""
        t = np.radians(a); D = np.array([np.cos(t), np.sin(t)]); N = np.array([-D[1], D[0]])*sg; o = np.array([x, y])
        P = lambda f, n: tuple(o+D*f+N*n)
        ribbon(s.p([(*P(-1.2, 0), 1.35), (*P(1, 0), 1.75), (*P(2.8, .1), 1.6)]), SKIN, spec=.08, ex=9, drop=(1, 1, .5, .4), amb=.42)
        for i, ln in enumerate((3.3, 3.9, 3.7, 2.8)):
            v = -1.3+i*.87; ribbon(s.p([(*P(2.2, v), .50), (*P(2.2+ln*.5, v*1.12+.1), .47), (*P(2.2+ln, v*1.1+.55), .33)]), SKIN, spec=.08, ex=9, drop=(.6, .6, .3, .5), m=10, amb=.42)
        ribbon(s.p([(*P(-.2, -1.2), .6), (*P(1.6, -2.7), .5), (*P(3, -3), .35)]), SKIN, drop=None, m=10, amb=.42)

def bouquet(cx, cy, r, pal, seed):
    """bas yerine cicek demeti: her cicek kat kat tac yaprak, demet bir kure gibi isik alir."""
    g = np.random.default_rng(seed); im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); mk = Image.new("L", im.size, 0); D = (ImageDraw.Draw(im), ImageDraw.Draw(mk))
    def pg(p, col, dz=0):
        p = [tuple(v) for v in np.array(p)*SS]; D[0].polygon(p, fill=tuple((np.clip(col, 0, 1)*255).astype(int).tolist())); D[1].polygon(p, fill=255)
    ball = lambda x, y: .50+.62*np.clip((lambda a, b: a*L[0]+b*L[1]+np.sqrt(max(1-a*a-b*b, 0))*L[2])((x-cx)/r/1.25, (y-cy)/r/1.25), 0, 1)
    t = np.linspace(0, 2*np.pi, 26, endpoint=False)
    def blob(x, y, a, b, ang, col):
        ca, sa = np.cos(ang), np.sin(ang); u, v = a*np.cos(t), b*np.sin(t)*(1+.12*np.cos(t)); pg(np.stack([x+u*ca-v*sa, y+u*sa+v*ca], 1), col)
    for i in range(13):                                             # yapraklar kenardan tasar
        a = i*.483+g.uniform(-.15, .15); q = r*g.uniform(.98, 1.18); x, y = cx+np.cos(a)*q, cy+np.sin(a)*q*1.02; gr = rgb(["#4d6b35", "#6c8743", "#38552f"][i % 3])*ball(x, y)
        blob(x, y, r*.30, r*.115, a+g.uniform(-.5, .5), gr*.55); blob(x-.25, y-.25, r*.26, r*.085, a, gr*1.15)
    spots = [(np.cos(a+.3)*.80, np.sin(a+.3)*.84, .36) for a in np.arange(8)*np.pi/4]+[(np.cos(a)*.40, np.sin(a)*.42, .40) for a in np.arange(4)*np.pi/2+.9]+[(-.02, -.04, .36)]
    for i, (a, b, q) in enumerate(spots):
        x, y, q = cx+a*r+g.uniform(-.06, .06)*r, cy+b*r+g.uniform(-.06, .06)*r, q*r*g.uniform(.88, 1.12); kind, col = pal[i % len(pal)]; col = rgb(col); lt = ball(x, y); w0 = g.uniform(0, 6)
        blob(x+.5, y+.6, q*1.03, q*1.0, 0, col*.34)
        if kind == "rose":
            for ring, n in ((1, 6), (.76, 5), (.54, 4), (.33, 3)):
                for j in range(n):
                    w = w0+ring*5+j*2*np.pi/n; px, py = x+np.cos(w)*q*ring*.52, y+np.sin(w)*q*ring*.52; e = .5+.5*(-np.cos(w)*.75-np.sin(w)*.65); f = lt*(.62+.42*e)*(.72+.28*ring)
                    blob(px, py, q*ring*.56, q*ring*.56, 0, col*f*.76); blob(px+np.cos(w)*q*ring*.07, py+np.sin(w)*q*ring*.07, q*ring*.49, q*ring*.49, 0, col*f*1.12+.05*e)
            blob(x, y, q*.11, q*.11, 0, col*.5)
        else:                                                      # papatya / acik cicek
            n = 9 if kind == "daisy" else 6; wd = .19 if kind == "daisy" else .36
            for j in range(n):
                w = w0+j*2*np.pi/n; e = .5-.5*(np.cos(w)*.75+np.sin(w)*.65); f = lt*(.74+.34*e)
                blob(x+np.cos(w)*q*.6, y+np.sin(w)*q*.6, q*.5, q*wd, w, col*f*.72); blob(x+np.cos(w)*q*.62-.1, y+np.sin(w)*q*.62-.1, q*.43, q*wd*.76, w, col*f*1.1)
            cc = rgb("#e6a52e" if kind == "daisy" else "#3a2030"); blob(x, y, q*.29, q*.27, 0, cc*lt*.7); blob(x-.2, y-.25, q*.19, q*.17, 0, cc*lt*1.25)
    m = np.asarray(mk, float)/255; c.mul(c.blur(c.shift(m, 1.5, 3), 1.6)*(1-m)*M*.6, .3); c.fill(m, np.asarray(im, float)/255); put(m)

def finish(y0, dx=.95, dy=.17, a=.92):
    """yere uzanan golge: siluet sagda kuma yatirilir."""
    global M, seen
    seen = np.maximum(seen, M); h = np.clip((y0-c.Y)/dy, 0, None); sx = ((c.X-h*dx)*SS).astype(int); sy = ((y0-h)*SS).astype(int)
    ok = (sx >= 0) & (sx < c.W) & (sy >= 0) & (c.Y <= y0); s = np.where(ok, M[sy.clip(0, c.H-1), sx.clip(0, c.W-1)], 0)
    s = c.blur(s, .9); bottom = c.blur(M*(c.Y > y0-6), 2.2); bottom = c.shift(bottom, 2, 1.6)
    c.fill(np.clip(np.maximum(s*a*np.clip(1-h/420, .5, 1), bottom*.75), 0, 1)*(1-seen)*gm, "#3f2820"); M = np.zeros_like(M)

# ---- sagda, uzakta: gevsek tuba tutan kadin ----
C = Body(247, 183, 1.30)
ribbon(C.p([(-3, -1.2, 1.4), (-8, .2, 1.5), (-11, .9, .8)]), SKIN, drop=None, m=12)
C.dress([(-79.5, -4, 4.5), (-77.5, -9, 9), (-73, -9.6, 9.6), (-66, -8.4, 7.6), (-60, -6.4, 6.2), (-54, -8, 9.4), (-48, -8.6, 11.6), (-36, -9.5, 11), (-20, -10.5, 11), (-8, -11, 14), (-1.6, -11.5, 20), (.8, -7, 22)],
        [(0, "#3f4358"), (.3, "#74809a"), (.55, "#a9b6bf"), (.8, "#cfd8d6"), (1, "#fbf8ea")], [(-4.5, -70, 4, 4.4, 1.7), (4, -70, 4, 4.4, 1.6), (-5, -34, 4, 16, 3.2, 4), (6, -48, 6, 7, 1.6)], 6, .6, [(-78, .15), (-66, .35), (-58, .8), (-48, .5), (-25, 1.5), (0, 2.0)])
ribbon(C.p([(.4, -76, 3), (.2, -80, 2.4), (-.6, -86, 2.4)]), SKIN, drop=None)
BR = lambda S, U: np.broadcast_to(rgb("#c8902f"), S.shape+(3,))*(1-.10*np.sin(S*.6+U)[..., None])
brass = lambda pts, **k: ribbon(C.p(pts), BR, spec=.85, ex=16, amb=.30, wave=lambda S, U: .16*np.sin(S*.9), **k)
brass([(-8, -61, 2), (-17.5, -52, 2.5), (-18, -38, 2.8), (-15.5, -22, 3), (-7, -13.5, 3.1), (1.5, -19, 2.9), (4.4, -34, 2.6), (1.4, -50, 2.3), (-5, -61, 2)])   # dis halka
C.arm([(8.4, -75, 2.7), (12.6, -68, 2.5), (13.6, -61.5, 2.1), (6, -57.5, 1.8), (-1, -57, 1.4)]); C.hand(-2, -57, 178, -1)
C.arm([(-8.2, -75, 2.6), (-12, -68.5, 2.4), (-13.5, -62, 2.1), (-18, -62.5, 1.7), (-22, -64, 1.4)])
brass([(-4.5, -59, 1.3), (-12, -50, 1.4), (-12.6, -36, 1.5), (-10, -24, 1.5), (-5, -21.5, 1.5), (-1.4, -29, 1.5), (-2.6, -44, 1.3), (-7.6, -56, 1.2)])
for i in range(3):                                                                                                                                   # yamulmus pistonlar
    brass([(-10.6+i*4, -46.5+i*1.3, 1.6), (-10.8+i*4.1, -40, 1.7), (-9.4+i*3.6, -31+i*.8, 1.8)], m=16); c.fill(put(c.ellipse(247+(-10.6+i*4)*1.3, 183+(-47.4+i*1.3)*1.3, 2.6, 1.3)), "#f6dc93")
bell = [(-6, -60, 1.7), (-12, -66.5, 2.1), (-20, -69.5, 2.8), (-27.5, -65, 4.4), (-31.5, -55, 7), (-33, -44, 10.6)]
brass(bell, m=44); ox, oy = C.p([(-33.1, -43.6)])[0]
o = put(c.ellipse(ox, oy, 14, 4.7, 7)); c.fill(o, "#e9bd5c"); c.fill(c.ellipse(ox+.3, oy+.2, 12.8, 3.7, 7), c.ramp((c.X-ox+13)/26, [(0, "#2e1709"), (.5, "#5b3411"), (1, "#a56d20")]))
c.fill(c.stroke([(ox-13, oy-1.4), (ox-6, oy+2.7), (ox+3, oy+4.5)], .7), "#fff3c4")
bouquet(*C.p([(-1.2, -91)])[0], 12.6, [("daisy", "#f6f0e2"), ("open", "#7a86cf"), ("rose", "#a879c4"), ("open", "#4f66b4"), ("rose", "#efe2ea")], 4)
finish(183.5)

# ---- ortada: gevsek piyanonun ustunde oturan kadin, klavye kucagindan kuma akar ----
B = Body(171, 199, 1.46); pb = lambda *q: B.p(q)
B.dress([(-61.5, -4.5, 3.5), (-59.5, -9.5, 8.5), (-55, -9.6, 9.2), (-48, -8, 8), (-42, -6, 7), (-36, -7.5, 10), (-26, -12, 13), (-20, -12, 13)],
        [(0, "#5a3340"), (.3, "#a5636a"), (.6, "#d69a8e"), (.85, "#efc0ab"), (1, "#fdeada")], [(-4.4, -52, 4.6, 4.8, 1.5), (4, -52, 4.6, 4.8, 1.5)], 5, .9, [(-60, .1), (-50, .35), (-41, .7), (-30, .8)], 2.6)
B.dress([(-18, -21, 5), (-10, -22, 6), (-3, -24.5, 8), (3, -26, 9.5), (4.4, -24, 8)],
        [(0, "#5a3340"), (.3, "#a5636a"), (.6, "#d69a8e"), (.85, "#efc4ae"), (1, "#fdeada")], [], 8, .4, [(-18, 1), (4, 1.5)], 2)
ribbon(B.p([(-.2, -58, 3), (-.6, -62, 2.4), (-1.6, -68, 2.4)]), SKIN, drop=None)
B.arm([(8.6, -57, 2.7), (13, -50.5, 2.5), (14.6, -43, 2.2), (11, -38, 1.8), (5, -36.5, 1.5)])
for fx in (-20, -11): ribbon(pb((fx+3, 3, 1.5), (fx-1.5, 4.6, 1.6), (fx-5, 5.6, .9)), SKIN, drop=None, m=12)
sk = c.poly(pb((-6, -38), (4, -37), (13, -34), (19, -26), (24, -15), (32, -8.5), (42, -8), (50, -9.4), (57, -8), (60, -3.4), (55, .8), (44, 2.4), (32, 3), (20, 5), (9, 3.6), (0, -2), (-9, -7.5), (-18, -6), (-26, -7), (-32, -4), (-30, -10), (-28, -22), (-24, -31), (-15, -36)), True)
c.mul(c.blur(c.shift(sk, .8, 2.6), 1.4)*(1-sk)*M*.8, .3)
c.mul(c.blur(c.shift(sk, 1, -2), 1.5)*(1-sk)*M*.6, .3)
z = B.bump(-19, -29, 9, 6, 6, 12)+B.bump(-6, -31, 9, 6, 4)+B.bump(10, -24, 8, 9, 4)                                                                    # diz ve kalca
for pts, h in (([(-20, -30, 3), (-17, -18, 3.4), (-19, -6, 4), (-24, 2, 4)], 3.4), ([(-9, -32, 2.6), (-6, -18, 3), (-8, -5, 4), (-5, 2, 4)], 3), ([(3, -33, 2.4), (6, -18, 3), (5, -6, 3.6), (10, 1, 4)], 3), ([(12, -30, 2.6), (15, -16, 3), (22, -6, 3.4), (34, -2, 3), (46, -4, 3)], 3.2), ([(-16, -22, 2), (-4, -17, 2.6), (9, -21, 2)], 1.6)):
    z = z+c.blur(c.stroke(B.p(pts)), 1.5)*h*1.46
c.solid(put(sk), [(0, "#08070b"), (.45, "#17151d"), (.68, "#2b2934"), (.84, "#5c5f70"), (.94, "#a9b4bf"), (1, "#eef0ea")], (-.62, -.62, .42), 5, z)
rim = lambda d: np.clip(sk-c.shift(sk, -.25*d, -d), 0, 1)*sk                                                                                         # kivrilan kenarin altindan ahsap gorunur
c.fill(rim(2.7), c.ramp((c.X-120)/140, [(0, "#8a4a22"), (.5, "#a8642e"), (1, "#6f3a1c")])); c.fill(np.clip(rim(2.7)-rim(2.0), 0, 1), "#d8a35c", .8)
def leg(pts):                                                                                                                                         # lastik gibi yatan piyano ayagi
    ribbon(B.p(pts), flat("#1b1820"), spec=.8, ex=14, drop=None); x, y = B.p([pts[-1][:2]])[0]; w = put(c.ellipse(x+1.5, y+.4, 2.3, 2)); c.solid(w, [(0, "#3a2208"), (.6, "#b07c2b"), (1, "#ffe9a6")], L, 2)
leg([(14, 1, 3.4), (18, 6, 3.2), (26, 8.6, 2.4), (34, 8, 2), (40, 9.2, 1.7)]); leg([(48, -2, 3), (54, 2.6, 2.6), (61, 3.4, 2), (68, 2.4, 1.6)])
KW = 3.1                                                                                                                                              # tus eni
def keys(S, U):
    col = np.broadcast_to(rgb("#f7efd8"), S.shape+(3,)).copy(); i = np.floor(S/KW).astype(int); f = S/KW-i
    col[(f < .17)] = rgb("#6d5c4c"); near = S/KW+.5; j = np.floor(near).astype(int); bl = (abs(near-j-.5) < .34) & np.isin(j % 7, (1, 2, 4, 5, 6)) & (U < .12) & (U > -.86)
    col[bl] = rgb("#0d0b10"); col[U < -.86] = rgb("#7c1f1c"); col[U > .93] = rgb("#a08c70"); return col
fine = curve([(9, -40.5, 3.2), (0, -39.8, 4.2), (-10, -39.6, 4.8), (-20, -37, 5.2), (-28, -30, 5.4), (-31, -19, 5.6), (-32.5, -8, 5.6), (-38, .2, 5), (-47, 3.4, 4.2)], False, 9)
ribbon(B.p(fine), keys, bulge=.42, spec=.10, ex=20, wave=lambda S, U: .30*np.sin(S*.17+.6), drop=(2.2, 2, 1, .6), m=60, amb=.40)
B.arm([(-9, -57, 2.6), (-14.5, -51, 2.4), (-16.5, -45, 2.1), (-12, -41.5, 1.7), (-8.5, -41, 1.4)]); B.hand(-7.5, -40.8, 14)
B.hand(6, -37.4, 172, -1)
bouquet(*B.p([(-2.2, -73.5)])[0], 14, [("rose", "#e8842f"), ("rose", "#f3c04a"), ("open", "#d8402c"), ("rose", "#f2dba0"), ("daisy", "#fbf3df")], 9)
finish(203)

# ---- solda, yakinda: ceolloyu islak bir ceket gibi kolunda tasiyan kadin ----
A = Body(45, 211, 1.84)
ribbon(A.p([(4, -1, 1.5), (9.5, .2, 1.6), (13.5, .9, .8)]), SKIN, drop=None, m=12)
A.dress([(-79.5, -5, 4), (-77.6, -9.6, 8.6), (-73, -10, 9.4), (-66, -8, 8.6), (-60, -6.2, 6.4), (-54, -9, 7.8), (-48, -11.4, 8.4), (-36, -11, 9.2), (-20, -11, 10), (-8, -13.5, 11.4), (-1.6, -19, 11.8), (.6, -20, 8)],
        [(0, "#574653"), (.3, "#94808a"), (.55, "#cdb7a8"), (.78, "#e2cfb2"), (.92, "#f7ebd2"), (1, "#fffbf0")], [(-3.4, -70, 4, 4.4, 1.6), (5, -70, 4, 4.4, 1.7), (4.4, -34, 4, 16, 3.4, -3), (-6, -48, 6, 7, 1.8)], 7, 2.3, [(-78, .15), (-66, .35), (-58, .8), (-48, .5), (-25, 1.5), (0, 2.1)])
ribbon(A.p([(-.4, -76, 3.1), (-.2, -80, 2.4), (.8, -86, 2.4)]), SKIN, drop=None)
WOOD = lambda S, U: np.broadcast_to(rgb("#241712"), S.shape+(3,))
ribbon(A.p([(18, -69, 1.7), (23, -71, 1.7), (28.5, -68, 1.7), (31.5, -59, 1.7), (31, -49, 1.6), (28.5, -41, 1.5)]), WOOD, spec=.5, ex=12, drop=None)
ribbon(A.p([(28.6, -41.6, 1.7), (27.2, -37, 1.9), (27.4, -32, 1.5), (30.6, -29.6, 1.3), (33, -32, 1.1), (31.4, -34.2, .8)]), flat("#a4531d"), spec=.4, ex=14)
for a, b, x, y in ((25.5, -39, 23.6, -39.6), (25.4, -36, 23.4, -35.8), (30.2, -39, 32.2, -38.6)): c.fill(put(c.stroke(A.p([(a, b), (x, y)]), 1.8)), "#1c1210")
A.arm([(7.8, -75, 2.8), (11.8, -68.5, 2.6), (14, -62.5, 2.2), (20, -64, 1.8), (25, -66, 1.4)]); A.hand(25.5, -66.2, -12, 1)
s0 = 1.84
def cello(S, U):
    t = S/s0; col = c.ramp(np.clip(.5+.5*np.sin(U*9+t*.25)*.35-abs(U)**3*.45+.1, 0, 1), [(0, "#7a3010"), (.5, "#bd6424"), (1, "#dc8e3e")])
    def on(m, h): col[m] = rgb(h)
    on(abs(abs(U)-.88) < .035, "#3f1a0c"); on(abs(U) > .965, "#5a240e")
    fx = .50+.10*np.sin((t-25)*.55); on((abs(abs(U)-fx) < .055) & (abs(t-25) < 5.6), "#170a07")                                                        # f delikleri
    for e in (-5.6, 5.6): on(np.hypot((abs(U)-(.50+.10*np.sin(e*.55)+(.05 if e < 0 else -.05)))*6.5, t-25-e) < .85, "#170a07")
    on((abs(U) < .26-.0*t) & (t < 13), "#221511")                                                                                                       # klavye ucu
    on((abs(U) < .22+(t-34)*.012) & (t > 33) & (t < 44), "#1b1110")                                                                                     # kuyruk
    on((np.minimum.reduce([abs(U-v) for v in (-.15, -.05, .05, .15)]) < .02) & (t < 34), "#eadfc0"); on((abs(t-28) < .7) & (abs(U) < .30), "#ecc88c"); return col
prof = lambda t: np.interp(t, [0, 1.6, 4, 8, 12, 16, 19, 21, 24, 27, 29, 32, 36, 41, 45, 48, 50, 51.5], [2.2, 4.4, 6.2, 7.2, 7.1, 6.3, 5.6, 4.9, 4.6, 5.0, 6.2, 7.6, 8.7, 8.8, 7.8, 5.9, 3.6, .5])
q = curve([(18, -70.5), (15.4, -63), (12.6, -53), (13.6, -42), (18.6, -32), (22.4, -24), (29.4, -18.5)], False, 30); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; s *= 51.5/s[-1]; q = np.c_[q, prof(s)]
ribbon(A.p(q[::6]), cello, bulge=.62, spec=.42, ex=18, wave=lambda S, U: .52*np.sin(S*.13+1.9+U*.9)+.24*np.sin(S*.27-U*1.6), drop=(3, 2.6, 1.8, .7), m=110, amb=.34)
A.arm([(-9, -75, 2.8), (-13.6, -68, 2.6), (-14.4, -60.5, 2.3), (-6, -56, 1.9), (3.4, -53.6, 1.5)]); A.hand(4.4, -53.4, 12)
bouquet(*A.p([(1.4, -91.5)])[0], 17.6, [("rose", "#e2708a"), ("rose", "#f5e3d0"), ("rose", "#c22a3c"), ("daisy", "#fbf4e4"), ("rose", "#f0a9a4")], 2)
finish(211.5)
c.mul(np.clip((c.Y-196)/50, 0, 1), .62)
c.save("orchestra", colors=140)
