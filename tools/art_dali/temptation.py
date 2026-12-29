"""The Temptation of Saint Anthony (1946) uzerine: aziz ortada, at sagdan, uzun bacakli filler soldan gelir; yerlesim bizim."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
from kit import Canvas, SS, curve
c = Canvas(288, 216, seed=23); L = np.array([-.62, -.50, .60]); L /= np.linalg.norm(L); H = 162
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))

def sol(m, stops, r=8, b=None, light=L, alpha=1.0):
    """kit.solid ile ayni is, yalniz nesnenin kutusunda (hizli)."""
    ys, xs = np.where(m > 0)
    if not len(ys): return
    p = 3*SS; a = (slice(max(ys.min()-p, 0), ys.max()+p), slice(max(xs.min()-p, 0), xs.max()+p)); q = m[a]
    t = np.clip(distance_transform_edt(np.pad(q, 1) > .5)[1:-1, 1:-1]/SS/r, 0, 1)
    z = gaussian_filter(np.sqrt(1-(1-t)**2)*r, SS*.5+r*.08*SS)
    if b is not None: z = z+b[a]
    col = c.ramp(np.clip((c.light(z, light)*.5+.35)/.85, 0, 1), stops); k = (q*alpha)[..., None]
    c.px[a] = c.px[a]*(1-k)+col*k

class Mirror:
    """Sekilleri saga-sola cevirip olcekler; isik yonu degismez."""
    def __init__(s, x0, xr, yg, k): s.x0, s.xr, s.yg, s.k = x0, xr, yg, k
    def t(s, p): return [(s.x0-(q[0]-s.xr)*s.k, s.yg+(q[1]-s.yg)*s.k)+tuple(w*s.k for w in q[2:]) for q in p]
    def poly(s, p, smooth=False): return c.poly(s.t(p), smooth)
    def stroke(s, p, w=1, smooth=True): return c.stroke(s.t(p), w*s.k, smooth)
    def ellipse(s, x, y, rx, ry, a=0): return c.ellipse(*s.t([(x, y)])[0], rx*s.k, ry*s.k, -a)
    def bump(s, x, y, rx, ry, h, a=0): return c.bump(*s.t([(x, y)])[0], rx*s.k, ry*s.k, h*s.k, -a)

# ---- gok ----
c.fill(np.ones_like(c.X), c.ramp((c.Y+(c.X-150)*-.05)/H, [(0, "#1d4a86"), (.22, "#2f69a4"), (.48, "#5d97bf"), (.72, "#a3c5cb"), (.9, "#e3dcb6"), (1, "#f3e3b0")]))
PALE = [(0, "#8b99a4"), (.35, "#bdbfb6"), (.65, "#ecdfbd"), (1, "#fffcee")]
GREY = [(0, "#34435a"), (.35, "#5b6c80"), (.65, "#919ca2"), (1, "#e2dac2")]
fine = (c.noise(4, 5)-.5)*5+(c.noise(1.6, 2.2)-.5)*2
def cloud(cx, base, w, h, stops, n=46, seed=1, alpha=1.0, soft=3.5, tail=9):
    """Kume bulut: ust uste yuvarlak kabartilar, alti eriyerek dagilir."""
    g = np.random.default_rng(seed); z = np.zeros_like(c.X)
    for _ in range(n):
        u = np.clip(g.normal(0, .42), -1, 1); q = 1-u*u; y = base-h*q*g.random()**.8*.8; R = h*(.16+.24*g.random())*(.45+.6*q); x = cx+u*w
        z = np.maximum(z, R*np.sqrt(np.clip(1-((c.X-x)/(R*1.35))**2-((c.Y-y)/R)**2, 0, 1)))
    zb = gaussian_filter(z, 1.3*SS); a = sm(zb/soft+fine*.05*np.clip(zb, 0, 1)-.06)*sm((base+tail*.5-c.Y+fine)/tail)
    zz = gaussian_filter(z, .9*SS)+fine*.35
    v = np.clip(c.light(zz, (-.55, -.6, .7))*.72+.16-.22*sm((c.Y-base+h*.45)/(h*.5)), 0, 1); c.fill(a, c.ramp(v, stops), alpha)
ci = c.noise(3, 46)*.7+c.noise(1.2, 24)*.3; c.fill(sm((ci-.54)*4)*np.exp(-((c.Y-26-c.X*.04)/20)**2), "#dfe8e6", .34)
cloud(262, 104, 66, 66, GREY, 60, 3, .96, 6, 16); cloud(205, 128, 60, 26, GREY, 40, 8, .7, 5, 12)
cloud(20, 146, 60, 28, PALE, 40, 5, .85, 5, 12)

HIDE = [(0, "#2b2424"), (.3, "#5f544c"), (.55, "#988672"), (.78, "#cdb798"), (1, "#f8e8c6")]
DARK = [(0, "#241d1f"), (.4, "#4c423f"), (.7, "#7b6a5a"), (1, "#b39b7c")]
GOLD = [(0, "#3f2409"), (.35, "#8d5d1f"), (.62, "#cf9a3f"), (.85, "#f3d182"), (1, "#fff6cf")]
STONE = [(0, "#5a4a42"), (.5, "#b09a80"), (.8, "#e6d3b0"), (1, "#fff4d6")]

def cast(x, y, dx, dy, w0, w1, a=.5):
    s = c.stroke([(x, y, w0), (x+dx, y+dy, w1)], smooth=False); c.fill(c.blur(s, .5)*np.clip(1.1-np.hypot(c.X-x, c.Y-y)/np.hypot(dx, dy), 0, 1), "#4a3226", a)

def elephant(cx, cy, k, face, trunk, ground, feet, load, haze=0., hcol="#cfd2c4", shadow=True):
    """face=1 saga, -1 sola bakar; feet: bacaklarin yere bastigi x kaymasi; load: sirttaki yuk."""
    T = lambda p: [(cx-q[0]*k*face, cy+q[1]*k)+tuple(w*k for w in q[2:]) for q in p]; allm = np.zeros_like(c.X)
    def paint(m, stops=HIDE, r=8, b=None):
        nonlocal allm; sol(m, stops, r*k, b); allm = np.maximum(allm, m)
    g = (ground-cy)/k
    def leg(x0, xf, dark, dg=0):
        G = g+dg; ys = np.array([10, 24, 42, 0, 0, 0, G]); ys[3:6] = 42+(G-42)*np.array([.26, .52, .77])
        zig = np.array([0, .5, -1.6, 1.8, -1.5, 1.3, 0]); xs = x0+(xf-x0)*((ys-10)/(G-10))**1.3+zig
        m = c.stroke(T(list(zip(xs, ys, [11, 6.6, 3.2, 2.6, 2.4, 2.2, 2]))))
        for x, y in list(zip(xs, ys))[2:6]: m = np.maximum(m, c.ellipse(*T([(x, y)])[0], 2.6*k, 3.2*k))
        m = np.maximum(m, c.poly(T([(xf-1.5, G-4), (xf+1.5, G-4), (xf+3.3, G+.8), (xf-3.3, G+.8)])))
        if shadow: cast(*T([(xf, G)])[0], 62*k, 8*k, 2.4*k, 3.4*k)
        paint(m, DARK if dark else HIDE, 3)
    leg(-9, feet[1], True, -5); leg(17, feet[3], True, -5)
    body = c.poly(T([(-31, -21), (-36, -14), (-38.5, -4), (-34, 4), (-25, 7), (-20, 13), (-8, 16), (6, 17), (17, 15), (27, 15), (34, 7), (36, -4), (32, -16), (20, -23), (6, -25), (-8, -21), (-17, -19), (-24, -24)]), True)
    wr = c.noise(.5*k, 2.4*k)*.42*k+c.noise(5*k, 3.4*k)*1.5*k
    leg(-17, feet[0], False); leg(27, feet[2], False)
    paint(c.stroke(T([(35, -6, 2.6), (39, 4, 1.8), (38, 16, 1.4), (40, 24, 2.6)])), r=2)
    load(T, k, paint)
    tm = c.stroke(T(trunk)); ring = np.sin(c.Y*2.6/k)*.2*k
    B = lambda x, y, rx, ry, h: c.bump(*T([(x, y)])[0], rx*k, ry*k, h*k)
    b = wr+B(-30, -14, 7, 8, 5)+B(26, 2, 9, 14, 5)+B(-17, 6, 7, 10, 4)+B(4, 2, 18, 12, 4)
    paint(np.maximum(body, tm), r=11, b=b+ring*(tm > .5))
    c.fill(c.stroke(T([(-34, 3.4, .6), (-30, 4.6, 1.2), (-25, 3, .5)])), "#2a1a16", .8)
    paint(c.stroke(T([(-33, 1.5, 3), (-39, 6.5, 2.2), (-44, 7.5, .8)])), [(0, "#8a7252"), (.5, "#ead6ae"), (1, "#fffbe6")], 1.6)
    ex, ey = T([(-31.5, -7)])[0]; c.fill(c.ellipse(ex, ey, 2.2*k, 1.6*k), "#241818", .6); c.fill(c.ellipse(ex, ey, 1.2*k, 1*k), "#0d0708")
    ear = c.poly(T([(-24, -19), (-15, -20), (-8, -14), (-6, -4), (-10, 6), (-15, 11), (-19, 5), (-23, -3), (-25, -11)]), True)
    c.mul(c.blur(c.shift(ear, 2.2*k, 2.2*k), 1.1*k)*body, .35); paint(ear, r=2.6, b=wr*.8+B(-15, -5, 5, 9, -3.2)+B(-19, -12, 4, 5, 2))
    c.fill(c.stroke(T([(-24, -19), (-15, -20), (-8, -14), (-6, -4), (-10, 6), (-15, 11), (-19, 5), (-23, -3)]), .7*k), "#3a2a24", .5)
    if haze: c.fill(allm, hcol, haze)

def box(T, x0, x1, y0, y1): return c.poly(T([(x1, y0), (x0, y0), (x0, y1), (x1, y1)]))
def cup(T, k, P):   # altin kaide, kadeh ve sarinmis heykel
    P(box(T, -9, 21, -29, -20), GOLD, 3); P(box(T, -6, 18, -32, -28), GOLD, 2)
    P(c.stroke(T([(6, -31, 7), (6, -36, 3.2), (6, -39, 4)])), GOLD, 2.5)
    robe = c.poly(T([(1.5, -47), (11, -47), (12, -58), (10.4, -68), (11.4, -75), (8, -79), (4, -79), (1, -75), (2, -68), (-.4, -58)]), True)
    folds = np.sin((c.X*2.2/k)+c.Y*.16/k)*.5*k
    CL = [(0, "#5b4a48"), (.45, "#b79d8c"), (.75, "#ecdcc4"), (1, "#fffaea")]
    for s in (-1, 1): P(c.stroke(T([(6+s*4, -76, 4.4), (6+s*10.5, -81, 3.2), (6+s*7, -88, 2)])), CL, 1.8, folds)
    P(robe, CL, 5, folds); P(c.ellipse(*T([(6, -84)])[0], 2.7*k, 3.5*k), [(0, "#6b4632"), (.6, "#d0a07c"), (1, "#ffe6c4")], 2.4)
    P(c.stroke(T([(9, -82, 2.4), (6, -87.4, 3.6), (3, -84, 2)])), [(0, "#2c1a10"), (1, "#8a5a30")], 1.6)
    P(c.poly(T([(-8, -51), (20, -51), (18, -44), (12, -39), (0, -39), (-6, -44)]), True), GOLD, 6)
    c.fill(c.stroke(T([(-7, -49.6, 1.5), (6, -48.6, 1.7), (19, -49.6, 1.5)])), "#ffeeb0", .9)
def obelisk(T, k, P):
    P(box(T, -8, 20, -28, -20), STONE, 2); P(box(T, -5, 17, -33, -27), GOLD, 2)
    for x in (0, 12): P(c.ellipse(*T([(x, -34.6)])[0], 2.2*k, 2.2*k), GOLD, 2)
    n = c.noise(3*k, 1.2*k)*.45+.3; e = 3.2
    a = c.poly(T([(15, -37), (e, -36), (4.6, -84), (11.6, -84)])); b = c.poly(T([(e, -36), (-3, -37), (.6, -84), (4.6, -84)]))
    c.fill(a, c.ramp(np.clip(n*.5+.4, 0, 1), STONE)); c.fill(b, c.ramp(n*.5, STONE)); c.mul(b, .72)
    c.fill(c.poly(T([(11.6, -84), (4.6, -84), (6, -92)])), "#fff4d6"); c.fill(c.poly(T([(4.6, -84), (.6, -84), (6, -92)])), "#8a7460")
def palace(T, k, P):   # Palladio usulu altin yapi: sutunlar, kemerli bos pencere, alinlik
    P(box(T, -14, 26, -28, -19), STONE, 2)
    m = box(T, -10, 22, -62, -27); c.fill(m, c.ramp((c.X-T([(22, 0)])[0][0])/(32*k), [(0, "#f6dd9c"), (.6, "#d9b066"), (1, "#8d6433")]))
    w = np.maximum(box(T, 1, 11, -46, -31), c.ellipse(*T([(6, -46)])[0], 5*k, 5.5*k)); c.fill(w, "#2c2b33")
    c.fill(c.stroke(T([(.6, -31), (.6, -46), (2.6, -51), (6, -52.4), (9.4, -51), (11.4, -46), (11.4, -31)]), 1.3*k, False), "#fff0c0")
    for x in (19.5, 14.6, -2.4, -7.4): P(c.stroke(T([(x, -30, 3), (x, -58, 2.6)]), smooth=False), GOLD, 1.5); P(box(T, x-2.2, x+2.2, -60, -57.6), STONE, 1)
    P(box(T, -13, 25, -65, -60), STONE, 1.6); P(c.poly(T([(26, -65), (-14, -65), (6, -76)])), GOLD, 2)
    c.fill(c.poly(T([(18, -66.4), (-6, -66.4), (6, -73)])), "#9a7038")
    for x in (24, -12):   # kollari acik iki heykel
        P(np.maximum.reduce([c.stroke(T([(x, -65, 3.4), (x, -74, 2.6)]), smooth=False), c.stroke(T([(x-5.4, -76.6, 1.1), (x, -73, 1.8), (x+5.4, -76.6, 1.1)])), c.ellipse(*T([(x, -77.4)])[0], 1.6*k, 1.9*k)]), STONE, 1.6)
def tower(T, k, P):
    P(box(T, -8, 20, -28, -19), STONE, 2)
    P(c.poly(T([(16, -27), (-4, -27), (-1.4, -112), (13.4, -112)])), STONE, 9)
    for y in (-50, -72, -94): P(box(T, -4.4, 16.4, y, y+2.6), STONE, 1)
    for y in (-40, -60, -82, -104): c.fill(box(T, 4, 8, y, y+6), "#4a4650", .8)
    P(box(T, -4, 16, -115, -111), STONE, 1); P(c.poly(T([(13, -115), (12, -121), (6, -126), (0, -121), (-1, -115)]), True), STONE, 5)

# ---- ova, dag, bulutlardaki fil ve Escorial ----
c.vgrad(H, 216, [(0, "#e8d3a0"), (.10, "#dcbd84"), (.38, "#c69d66"), (.75, "#a67b4d"), (1, "#835b3a")])
c.px *= 1+((c.noise(.7, 9)-.5)*.16*(c.Y > H))[..., None]
sky = c.px.copy()
elephant(260, 66, .36, 1, [(-36, -8, 11), (-43, 2, 8.5), (-46, 14, 7), (-44, 26, 5), (-48, 33, 4)], 161, [-24, -6, 31, 15], tower, .34, "#8f9fae", False)
cloud(262, 138, 44, 34, PALE, 46, 12, .97, 4, 10); cloud(150, 152, 74, 22, PALE, 44, 14, .8, 5, 10)
def esc(d):
    q = lambda *p: d.polygon([(x*SS, y*SS) for x, y in p], fill=255)
    q((98, 50), (98, 42), (140, 42), (140, 50))
    for x, h in ((100, 34), (138, 34), (112, 31), (126, 31)): q((x-2, 50), (x-2, h+3), (x, h-3), (x+2, h+3), (x+2, 50))
    q((115, 42), (115, 34), (117, 29), (119, 25), (121, 29), (123, 34), (123, 42))
c.fill(c._draw(esc)*np.clip((51-c.Y)/7, 0, 1), c.ramp((c.X-96)/46, [(0, "#efe0ba"), (1, "#93a0a4")]), .75)
def win(d):
    for x in range(102, 139, 3):
        for y in (43.6, 46.4): d.rectangle([x*SS, y*SS, (x+1)*SS, (y+1.2)*SS], fill=255)
c.fill(c._draw(win), "#6f8492", .5)
cloud(119, 57, 34, 15, PALE, 40, 21, .97, 2.5, 7)
for pts, a, b in (([(0, 158), (22, 150), (38, 153), (56, 146), (74, 154), (96, 152), (120, 159), (200, 160), (288, 161)], "#9fb0b4", "#c2c6b6"), ([(0, 159), (60, 158), (110, 160), (170, 159), (214, 155), (250, 157), (288, 153)], "#a99b80", "#cbb189")):
    m = c.poly(list(curve(pts))+[(288, 164), (0, 164)]); z = c.noise(2.5, 3)*5; c.fill(m, c.ramp(np.clip(c.light(z, L)*.8+.2, 0, 1), [(0, a), (1, b)]))

elephant(147, 122, .36, 1, [(-36, -8, 11), (-43, 3, 8.5), (-45, 16, 7), (-43, 30, 5.4), (-46, 40, 4), (-51, 42, 3)], 169, [-26, -8, 31, 13], palace, .16)
elephant(104, 108, .50, 1, [(-36, -8, 11.5), (-42, -1, 9), (-48, -5, 7), (-50, -15, 5.6), (-47, -25, 4.6), (-49, -33, 3.6)], 176, [-23, -7, 30, 14], cup, .07)
elephant(44, 88, .84, 1, [(-36, -8, 11.5), (-42, 3, 9), (-43, 16, 7), (-41, 30, 5.6), (-43, 41, 4.4), (-49, 44, 3.2)], 194, [-25, -9, 30, 13], obelisk)

# ---- ovadaki kucuk insanlar ----
def person(x, y, h, col, arms=(), robe=.2):
    p = lambda q: [(x+a*h, y+b*h)+tuple(w*h for w in r) for a, b, *r in q]
    cast(x, y, 1.5*h, .22*h, .2*h, .3*h, .6)
    c.fill(np.maximum.reduce([c.poly(p([(-robe, 0), (robe, 0), (.14, -.8), (-.14, -.8)])), c.ellipse(x, y-.92*h, .1*h, .12*h)]+[c.stroke(p([(0, -.72, .1), (a, b, .08)]), smooth=False) for a, b in arms]), col)
person(84, 180, 7.5, "#5a3a30", [(-.25, -.5)]); person(80, 180.6, 4.6, "#6d4a38")

# ---- at: sagdan gelir, sola bakar ----
M = Mirror(177, 250, 204, .96)
WH = [(0, "#332c30"), (.3, "#6f645f"), (.55, "#a89b8c"), (.76, "#d6cab6"), (.9, "#f3ebdb"), (1, "#fffdf6")]
WD = [(0, "#332a2b"), (.4, "#685a54"), (.75, "#a3927f"), (1, "#d5c5ab")]
HAIR = [(0, "#4a3c36"), (.5, "#b4a088"), (1, "#fff6e0")]
def hoof(x, y, a, s=1.0):   # asinmis, ucu geriye kivrik toynak
    ca, sa = np.cos(a), np.sin(a); R = lambda p: [(x+(u*ca-v*sa)*s, y+(u*sa+v*ca)*s) for u, v in p]
    sol(M.poly(R([(-2, -1), (2, -1), (3.4, 3), (5.6, 5.2), (2, 4.6), (.4, 5.4), (-1.4, 4.4), (-3.2, 5)])), [(0, "#1d1412"), (.5, "#5c4433"), (1, "#b8946a")], 2)
def limb(pts, joints, stops, r):
    m = M.stroke(pts)
    for i, w in joints: m = np.maximum(m, M.ellipse(pts[i][0], pts[i][1], w, w*1.15))
    sol(m, stops, r, c.noise(4, 2)*.8)
for x, y in ((183, 200), (212, 194)): cast(*M.t([(x, y)])[0], 60, 8, 5, 11, .55)
sol(np.maximum.reduce([M.stroke([(169, 116, 5), (159+i*.8, 114+i, 5), (151+i*2, 126+i*2, 4.4), (153-i*1.5, 143, 3.6), (145+i*3.4, 158+i*2, .6)]) for i in range(4)]), HAIR, 3, (c.noise(6, .5)-.5)*2.4)
limb([(218, 78, 13), (232, 66, 8.5), (246, 57, 5), (253, 68, 3.4), (257, 78, 3)], [(2, 3.2), (4, 2.3)], WD, 5); hoof(258.5, 80.5, -.35, .95)
limb([(184, 116, 22), (203, 133, 13), (199, 153, 6), (206, 174, 3.6), (209, 187, 3.2)], [(2, 4), (4, 2.4)], WD, 6); hoof(210.5, 189.5, -.1)
bd = M.poly([(199, 57), (190, 68), (181, 84), (172, 98), (166, 110), (167, 124), (178, 132), (192, 126), (206, 118), (219, 105), (227, 92), (228, 78), (223, 64), (229, 48), (232, 37), (224, 27), (214, 32), (205, 45)], True)
near = np.maximum.reduce([M.stroke([(180, 119, 27), (191, 138, 14), (178, 158, 6.4), (181, 180, 4), (180, 193, 3.4)]), M.ellipse(178, 158, 4.2, 5), M.ellipse(180, 193, 2.6, 2.9)])
fore = np.maximum.reduce([M.stroke([(214, 86, 16), (229, 85, 9.5), (243, 80, 5.4), (247, 94, 3.6), (249, 105, 3.2)]), M.ellipse(243, 80, 3.4, 3.6), M.ellipse(249, 105, 2.4, 2.5)])
u = M.bump
b = u(178, 114, 11, 13, 6, -30)+u(192, 134, 6, 9, 3, 40)+u(214, 82, 8, 11, 6, -30)+u(196, 94, 12, 16, 3, 35)-u(205, 76, 4, 16, 3.4, 28)-u(190, 112, 4, 13, 3, 30)-u(219, 62, 3, 13, 2.4, 20)+u(217, 48, 5, 12, 2, 18)
for i in range(6): b = b-u(188+i*3.8, 106-i*5, 1.2, 7+i*.5, .75, -52)   # kaburgalar
b = b+u(170, 112, 5, 9, 3, 20)-u(185, 124, 3, 10, 3, 50)-u(209, 92, 3, 9, 2.6, -40)-u(212, 40, 2, 9, 1.6, 30)+u(228, 86, 6, 3, 1.5)+u(188, 143, 3, 8, 2, 30)-u(176, 172, 1, 12, 1, -8)
sol(np.maximum.reduce([bd, near, fore]), WH, 11, b); hoof(180, 196, .1); hoof(250, 107.5, -.3)
# bas: agiz acik, yukari dogru
hd = M.poly([(219, 24), (226, 20), (234, 20), (243, 19), (251, 18), (255, 21), (254, 25), (247, 28), (241, 31), (236, 37), (229, 41), (222, 38), (218, 32)], True)
jaw = M.poly([(232, 36), (240, 32), (247, 32.5), (250, 35), (246, 37.5), (238, 39), (232, 41)], True)
c.fill(M.poly([(238, 31), (249, 26), (248, 34), (238, 37)]), "#4a1c1a"); sol(jaw, WH, 3)
sol(hd, WH, 6, u(228, 33, 6, 6, 3)+u(238, 22, 9, 2, 1.6, -5)-u(240, 28, 6, 2, 1.4, -20)+u(251, 21, 3, 3, 1.5))
c.fill(M.stroke([(244.5, 29.3, 1.2), (248.5, 27.3, 1.2)], smooth=False), "#fff3d8"); c.fill(M.stroke([(244.5, 32.6, 1), (248, 33, 1)], smooth=False), "#f0e0c0")
for x, y, rx, ry, a, col in ((251.6, 21.4, 1.5, 1, -30, "#2a1614"), (232, 25.4, 2.3, 1.6, -8, "#4a3830"), (232.3, 25.5, 1.4, 1.2, 0, "#0d0808"), (232.9, 25, .45, .45, 0, "#ffffff")): c.fill(M.ellipse(x, y, rx, ry, a), col)
sol(np.maximum(M.poly([(219, 25), (217, 19), (217.6, 12), (222, 17), (224, 21)]), M.poly([(224, 21.5), (223.6, 16), (225, 10.6), (228.6, 16), (229, 20)])), WH, 2)
mn = np.maximum.reduce([M.stroke([(222-i*2.9, 23+i*4.6, 3.6), (213-i*3, 21+i*4.8+(i % 2)*2, 3.4), (204-i*2.4, 25+i*5, 2.4), (196-i*1.8+(i % 3)*2, 22+i*5.4, .5)]) for i in range(7)])
c.mul(c.blur(c.shift(mn, 1.5, 2), .8)*bd, .5); sol(mn, HAIR, 2.6, (c.noise(.45, 5)-.5)*2.2)

# ---- aziz: ortada, ata donuk ----
M = Mirror(139, 256, 210, 1.12)
SK = [(0, "#3a2218"), (.35, "#80543a"), (.62, "#bd8a62"), (.85, "#eac79a"), (1, "#fff0d0")]
RAG = [(0, "#2a1c16"), (.4, "#66462f"), (.72, "#a37a50"), (1, "#dcb988")]
HR = [(0, "#1e130f"), (.7, "#5d4432"), (1, "#a98a66")]
P = lambda q, s=SK, r=2.4, b=None: sol(q, s, r, b)
rk = M.poly([(262, 211), (264, 201), (268, 196), (274, 193.6), (280, 196), (287, 195), (292, 203), (294, 211), (278, 213)]); cast(107, 210, 40, 3, 8, 9, .5)
P(rk, [(0, "#2d2a2c"), (.45, "#6f6a66"), (.75, "#a9a195"), (1, "#e6dac2")], 6, c.noise(4, 3)*9+c.noise(1.5, 1.8)*.9)
c.mul(c.blur(c.ellipse(141, 211.4, 21, 2.6), 1), .45)
P(M.stroke([(257, 181, 4.4), (264, 186, 3.2), (270, 193, 2.6), (273, 194.4, 2.6)]))
P(M.stroke([(262, 203, 6), (256, 209.4, 4.6), (266, 210.4, 3.6), (273, 210, 2.6), (276, 208.6, 1.8)]))
P(M.stroke([(260, 200, 7.4), (244, 194.5, 5.6), (245, 203, 3.6), (245.4, 209.6, 2.8), (240.4, 211, 2.4)]))
FOLD = sum(M.bump(x, y, 1.1, 11, h, a) for x, y, h, a in ((254, 188, 1.6, 14), (258, 190, -1.5, -8), (261, 192, 1.7, -14), (264, 197, -1.3, -20), (256, 199, 1.5, -50), (251, 197, -1.2, -58)))
P(M.poly([(251, 178), (257, 177.6), (263, 183), (267, 193), (268, 201), (266, 207), (259, 206), (254, 203), (248, 199.4), (246, 194), (251, 191), (251, 185)], True), RAG, 5, FOLD)
P(np.maximum(M.stroke([(237, 178, 1.9), (232.5, 160, 1.8), (228.6, 144, 1.5)]), M.stroke([(222.6, 155.6, 1.4), (231.2, 153.6, 1.8), (239, 151, 1.4)])), [(0, "#2c1a0e"), (.5, "#7a5230"), (1, "#d8ab6c")], 1.4)
c.fill(np.maximum(M.stroke([(229.6, 155.4), (232.4, 152)], .7, False), M.stroke([(229.6, 152.4), (232.6, 155.6)], .7, False)), "#f0dcb0")
P(M.stroke([(252.6, 180.6, 4.8), (244, 176.4, 3.4), (236.4, 172.6, 2.4), (235.6, 171.6, 3)]))
# bas koldan sonra: sakal kolun onunde kalir
M.t = lambda p, o=M.t: [(q[0]+1.5, q[1]-2.8)+q[2:] for q in o(p)]
P(M.stroke([(252, 175, 3.6), (254, 182.4, 4.6)])); P(np.maximum(M.ellipse(250, 171, 3.8, 4.8, -10), M.poly([(247, 168.4), (244.6, 172.2), (247, 173)])), SK, 3.2, -M.bump(247.6, 169.6, 1.2, .8, 1))
P(M.stroke([(247.4, 166.8, 1.4), (251, 165.8, 3.6), (254.2, 169.4, 3.4), (255.4, 175, 1.6)]), HR, 1.8, c.noise(.8, .8)); P(M.stroke([(251.4, 173.6, 1.6), (248.4, 175.2, 2.8), (246, 178, 2.2), (244.8, 181.4, .7)]), HR, 1.6)
c.fill(M.ellipse(247.7, 170, .75, .65), "#1c100c"); c.fill(M.stroke([(246.4, 168.5), (249, 168.4)], .7, False), "#2c1a12")
# kafatasi
kx, ky = 170, 204; cast(kx, ky+4, 18, 2, 5, 5, .5); BN = [(0, "#5a4430"), (.5, "#bda684"), (1, "#fff6de")]
P(np.maximum(c.ellipse(kx, ky, 4.6, 4), c.ellipse(kx-2, ky+3, 2.7, 2.6)), BN, 4)
for x, y, r in ((-2.8, .6, 1.1), (.4, .8, 1.1), (-1.6, 2.7, .55)): c.fill(c.ellipse(kx+x, ky+y, r, r), "#2c1c14")
c.mul(sm((c.Y-196)/40), .7)
c.save("temptation", colors=160)
