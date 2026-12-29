"""Swans Reflecting Elephants (1937) uzerine: uc kugu, ciplak agaclar, sudaki yansimalari uc fil; yerlesim bizim."""
import numpy as np
from scipy.ndimage import map_coordinates
from kit import Canvas, SS, curve
c = Canvas(288, 200, seed=5); L = np.array([-.62, -.50, .60]); L /= np.linalg.norm(L); W = 86
Q = lambda pts: [(x, W-(97-y)*.86) for x, y in pts]

# ---- gok, ay, iki bulut ----
c.vgrad(0, W, [(0, "#2f3a68"), (.25, "#47609a"), (.55, "#7d9fbd"), (.8, "#c3d0c0"), (1, "#eedfae")], np.ones_like(c.X))
def cloud(blobs, tilt):
    """kivrimli, yontulmus gibi bulut: ust uste toplar, burulan cizgiler"""
    m = np.zeros_like(c.X); z = m.copy()
    for x, y, rx, ry in blobs:
        m = np.maximum(m, c.ellipse(x, y, rx, ry, tilt)); z = np.maximum(z, np.sqrt(np.clip(1-((c.X-x)/rx)**2-((c.Y-y)/ry)**2, 0, 1))*ry*1.1)
    x0, y0 = blobs[0][:2]; r = np.hypot(c.X-x0, (c.Y-y0)*1.8); z = z+np.sin(r*.62+np.arctan2(c.Y-y0, c.X-x0)*2)*.55
    c.solid(c.blur(m, .5), [(0, "#6b6787"), (.35, "#a99aa6"), (.6, "#e3c9b4"), (.82, "#fbeed4"), (1, "#ffffff")], L, 5, c.blur(z, .7))
cloud([(172, 19, 13, 8), (158, 23, 12, 5.4), (187, 22, 13, 6), (144, 25, 11, 3.2), (203, 25, 12, 3), (176, 26, 26, 3.6)], -4)
cloud([(26, 14, 10, 6), (14, 17, 11, 4), (38, 17, 11, 4), (26, 19, 20, 2.8)], 3)
c.fill(c.ellipse(236, 14, 3.4, 3.4), "#f0ead6", .8); c.fill(c.blur(c.ellipse(237.4, 15, 1.7, 1.3), .5), "#8f9cba", .4)

# ---- deniz araligi ve kucuk yelkenli ----
c.vgrad(74, W, [(0, "#b9d0c6"), (.3, "#86adb6"), (1, "#5d8c9e")]); c.fill(((c.Y > 74)*(c.noise(.4, 9) > .6)).astype(float), "#dfe6cc", .4)

# ---- burgulu kayaliklar ----
def swirl(eddies, sc):
    X, Y = c.X.copy(), c.Y.copy()
    for x, y, r, a in eddies:
        dx, dy = X-x, Y-y; t = a*np.exp(-(dx*dx+dy*dy)/(r*r)); X, Y = x+dx*np.cos(t)-dy*np.sin(t), y+dx*np.sin(t)+dy*np.cos(t)
    n1, n2 = c.noise(9), c.noise(5)
    return (np.sin((Y*1.0+X*.35)/sc+n1*7)*1.5+np.sin((Y*.8-X*.5)/(sc*.43)+n2*8)*.55)*1.35
AUT = [(0, "#3a1a10"), (.28, "#7d3a18"), (.5, "#b8601f"), (.7, "#de9336"), (.88, "#f3c768"), (1, "#fff0b4")]
def cliff(top, eddies, sc, haze=0):
    p = curve(Q(top)); m = c.poly(list(p)+[(top[-1][0], W+.5), (top[0][0], W+.5)])
    z = swirl([(*Q([e[:2]])[0], *e[2:]) for e in eddies], sc)+c.noise(7, 5)*13
    v = np.clip(c.light(z, (-.7, -.5, .55))*.58+.27-(c.Y-60)/300, 0, 1); c.fill(m, c.ramp(v, AUT))
    if haze: c.fill(m, "#d9b98c", haze)
cliff([(158, 98), (170, 91), (182, 86), (194, 87), (204, 92)], [(182, 91, 9, 2)], 2.4, .45)
cliff([(-4, 44), (6, 42), (14, 47), (24, 45), (38, 52), (52, 50), (66, 58), (84, 60), (98, 70), (114, 74), (126, 84), (138, 90), (146, 98)], [(24, 62, 16, 3.2), (62, 70, 14, -3), (100, 84, 11, 2.6), (6, 84, 13, -2.6)], 2.9)
cliff([(198, 98), (206, 88), (217, 84), (225, 71), (238, 66), (248, 54), (260, 52), (270, 45), (280, 47), (292, 40)], [(232, 82, 12, -3), (260, 68, 15, 3.2), (280, 84, 14, -3)], 2.9)
# yuksekte kucuk yapi
for p, q in (([(0, 8), (8, 8), (8, .5), (0, .5)], "#e9c993"), ([(8, 8), (12, 8), (12, 1.5), (8, .5)], "#8d5a3c"), ([(-.8, 1), (8.6, 1), (6, -3.2), (2, -3.2)], "#b1522a"), ([(8.4, 1), (12.6, 1.8), (10, -2.4), (6, -3.2)], "#6d2f1e"), ([(3, 8), (5, 8), (5, 4), (3, 4)], "#4a2a1c")): c.fill(c.poly([(254+x, 40.5+y) for x, y in p]), q)
c.fill(c.poly([(146, 78.6), (153, 78.6), (152, 80.2), (147, 80.2)]), "#4a2c22"); c.fill(c.poly([(149.3, 78.2), (149.3, 71), (153, 78)]), "#fff4d8"); c.fill(c.poly([(148.7, 78.2), (148.7, 72.6), (146, 78)]), "#e4cfa8")

# ---- su: arka planin yansimasi, one dogru koyulasir ----
k0 = W*SS; up = c.px[:k0][::-1]; n = c.H-k0; low = np.zeros((n, c.W, 3)); q = min(n, k0); low[:q] = up[:q]
if n > q: low[q:] = up[-1]
for i in range(3): c.px[k0:, :, i] = c.blur(low[..., i], .7)
d = np.clip((c.Y-W)/(200-W), 0, 1); wat = (c.Y >= W).astype(float)
c.fill(wat*(.24+.5*d), c.ramp(d, [(0, "#5f7f86"), (.45, "#33505f"), (1, "#101c28")]))

# ---- kugu + agac kumesi; s=1 su ustu, s=-1 yansimasi (ayni noktalar) ----
BARK = [(0, "#24170f"), (.35, "#5e4531"), (.65, "#a38460"), (1, "#f0dcae")]
HIDE = [(0, "#1f1a1c"), (.3, "#51463f"), (.58, "#8c7a67"), (.8, "#bda88a"), (1, "#ecd9b0")]
BANK = [(0, "#22130c"), (.35, "#5d3218"), (.62, "#a15f28"), (.85, "#d99c48"), (1, "#f6d48a")]
SWAN = [(0, "#4f5a7c"), (.3, "#8d97ae"), (.55, "#c6cacf"), (.78, "#f1ebdc"), (1, "#fffefa")]
def parts(g, s):
    cx, wl, k, f, neck, tilt, wing, trees, twig = g
    T = lambda p, y=0: [(cx+a[0]*k*f, wl+y-s*a[1]*k)+tuple(w*k for w in a[2:]) for a in p]
    S = lambda p: T(p, 4*k)
    LL = L if s > 0 else np.array([L[0], -.18, .62])
    def tree(x, top, lean, far):
        m = c.stroke(T([(x, 12, 11), (x+lean*.1, 22, 7.8), (x+lean*1.1, 32, 6), (x+lean*.3, 42, 5.3), (x+lean*.9, top-4, 5.6), (x+lean, top-1, 6.6), (x+lean, top+1, 5)]))
        st = ([(0, "#1b120e"), (.4, "#46362a"), (.75, "#776149"), (1, "#a58f6c")] if s > 0 else [(0, "#17141a"), (.4, "#393233"), (.75, "#625650"), (1, "#8a7a68")]) if far else (BARK if s > 0 else HIDE)
        c.solid(m, st, LL, 3.4*k, c.noise(3.4*k, .55*k)*(1.3 if s > 0 else .8)*k+(np.sin(c.Y*2.6/k)*.10*k if s < 0 else 0))
    def twigs():
        m = np.zeros_like(c.X)
        for t in twig: m = np.maximum(m, c.stroke(T(t)))
        if s < 0: c.fill(m, "#241c1e", .34)
        else: c.solid(m, [(0, "#24170f"), (.4, "#5e4531"), (.75, "#94775a"), (1, "#dcc49a")], LL, 1.8*k)
    def body():
        m = c.poly(T([(-19, -1), (-18, 9), (-11, 18), (0, 22), (12, 21.5), (24, 23.5), (34, 20), (39.5, 11), (40, -1)]), True)*((c.Y <= wl+.2) if s > 0 else (c.Y >= wl-.2))
        c.solid(m, BANK if s > 0 else HIDE, LL, 13*k, (c.noise(2.4, 3.4)*5*k if s > 0 else (c.noise(.8, .7)*.5+c.noise(5, 3)*3)*k)+c.bump(*T([(30, 12)])[0][:2], 9*k, 11*k, 3*k))
        c.solid(c.stroke(T([(39, 6, 2.4), (43, 15, 1.7), (42, 25, 1.4), (44, 33, 1.1), (43, 38, 2.2)])), BARK if s > 0 else HIDE, LL, 1.4)
    def swan():
        st = SWAN if s > 0 else HIDE
        side = (c.Y <= wl+4*k+.2) if s > 0 else (c.Y >= wl+4*k-.2)
        bd = c.poly(S([(-37, -2), (-38, 6), (-34, 12), (-24, 15), (-10, 14), (-1, 11), (6, 11.5), (1, 4), (-6, -2)]), True)*side
        hx, hy = neck[-1][:2]; ca, sa = np.cos(tilt), np.sin(tilt)
        R = lambda p: S([(hx+a*ca-b*sa, hy+a*sa+b*ca)+tuple(w) for a, b, *w in p])   # bas, gaga yonunde
        nk = c.stroke(S(neck))*side; hd = c.stroke(R([(-.4, 0, 4.8), (3.2, 0, 4.4)])); bill = c.stroke(R([(4, 0, 3.8), (7.6, -.5, 2.6), (10.4, -.8, 1.8)]))
        m = np.maximum.reduce([bd, nk, hd]+([bill] if s < 0 else []))
        if s < 0: c.mul(c.blur(c.shift(m, -2*f, 1), 1.2)*wat, .5)
        rg = np.sin((c.Y+c.X*.25*f)*2.5/k)*.22*k*(c.Y > wl+17*k)*(s < 0)
        c.solid(m, st, LL, 8*k, rg+(c.noise(.8, .7)*.4*k*(s < 0))+c.bump(*S([(-30, 6)])[0][:2], 6*k, 6*k, 2.4*k))
        if s > 0:
            c.fill(bill, "#d9772a"); c.fill(c.stroke(R([(3.4, 1, 1.8), (5.4, .9, 1.4)])), "#1a1414"); c.fill(c.ellipse(*R([(1.8, .5)])[0][:2], .6*k, .6*k), "#1a1414")
        # kanat = kulak
        q = curve(S([(-25, 5), (-27, 13), (-25, 21*wing), (-18, 27*wing), (-9, 27.5*wing), (-1, 22*wing), (3, 13), (-1, 6), (-9, 3), (-17, 3)]), True)
        x0, y0 = S([(-23, 7)])[0][:2]; an = np.arctan2((c.Y-y0)*-s, (c.X-x0)*f); rr = np.hypot(c.X-x0, c.Y-y0)/k
        a0 = np.arctan2((q[:, 1]-y0)*-s, (q[:, 0]-x0)*f); rad = np.hypot(q[:, 0]-x0, q[:, 1]-y0)/k
        g = np.where(rad[:, None] > 14, 1-.07*(np.abs(np.sin((a0+.5)*9+.6))**3*np.clip((2.3-a0)/1.2, 0, 1)*(a0 > -.4))[:, None], 1); w = c.poly(np.array([x0, y0])+(q-np.array([x0, y0]))*g)
        c.mul(c.blur(c.shift(w, -1.6*f, 1), 1)*m, .35 if s > 0 else .3); amp = .75 if s > 0 else .12
        # uc sira tuy: omuzda kucuk pullar, ortada orta, disarida uzun teleklar
        row = np.zeros_like(c.X); line = row.copy(); prev = 0
        for R1, fr in ((6, 13), (10.5, 12), (15.5, 11), (99, 9)):
            sc = np.abs(np.sin((an+.5*np.minimum(rr, 26)/26)*fr+.6)); edge = R1*(1-.10*sc**3); z1 = (rr < edge)*(rr >= prev); prev = edge
            row += z1*np.sqrt(np.clip(1-sc**6, 0, 1))*(1-.35*(R1 < 9)); line = np.maximum(line, z1*np.clip((sc-.965)/.035, 0, 1)); line = np.maximum(line, np.clip(1-np.abs(rr-edge)/.45, 0, 1)*(R1 < 90))
        c.solid(w, st, LL, 6*k, c.blur(row, .25*k)*.7*amp*k-c.bump(*S([(-10, 15)])[0][:2], 9*k, 9*k, 4.4*k)*(s < 0))
        c.fill(c.blur(line, .12)*w, "#7f8aa6" if s > 0 else "#3a312d", .5 if s > 0 else .26)
        c.fill(c.stroke(S([(-25, 5), (-27, 13), (-25, 21*wing), (-18, 27*wing)]), .5*k), "#8f97a8", .5*(s > 0))
        if s < 0: c.fill(c.stroke([tuple(v) for v in q[::4]]+[tuple(q[0])], .5*k), "#2c2320", .5); c.mul(c.blur(c.shift(w, -1.8*f*k, 2*k), 1.4*k)*(1-w)*m, .55)
        # boyun dibindeki koyu tuy arasi = fil gozu
        ex, ey = S([(-31, 11)])[0][:2]; c.fill(c.ellipse(ex, ey, 1.7*k, 1.1*k), "#7b8296" if s > 0 else "#120e10", .6 if s > 0 else .95)
    for t in trees[:2]: tree(*t, True)
    twigs()
    for t in trees[2:]: tree(*t, False)
    body(); swan()

B1 = [[(-9.5, 55, 3), (-15, 62, 2.2), (-14, 70, 1.6), (-21, 77, 1.1), (-20, 84, .5)], [(-9, 56, 2.6), (-4, 64, 1.8), (-6, 73, 1.2), (-1, 80, .5)], [(-15, 62, 1.6), (-23, 64, 1.2), (-27, 70, .5)],
      [(32.5, 55, 3), (37, 63, 2.2), (34, 71, 1.7), (39, 78, 1.2), (44, 76, 1), (43, 71, .8), (39.5, 72, .5)], [(32, 56, 2.6), (27, 64, 1.8), (28, 73, 1.2), (24, 80, .5)], [(4, 52, 2.6), (7, 61, 1.8), (4, 70, 1.3), (9, 78, .6)], [(20, 52, 2.6), (16, 60, 1.8), (18, 68, 1.2), (14, 75, .6)]]
B2 = [[(a+(b-52)*(.16 if i % 2 else -.12), 52+(b-52)*(.8 if i % 2 else .95), w) for a, b, w in t] for i, t in enumerate(B1)]
B1, B2 = [[[(a, b, w*(1.55 if j == 0 else 1.25 if j == 1 else 1.05)) for j, (a, b, w) in enumerate(t)] for t in B] for B in (B1, B2)]
N1 = [(-29, 8, 11), (-35, 14, 8.6), (-38.6, 22, 6.3), (-38, 31, 5), (-39.5, 38, 4.4), (-44, 41.5, 4.2), (-48.5, 39, 4.2)]
N2 = [(-29, 8, 11), (-34, 15, 8.4), (-35, 24, 6.2), (-37, 33, 5), (-36, 41, 4.4), (-39, 46, 4.2), (-43, 46, 4.2)]
N3 = [(-29, 8, 11), (-37, 12, 8.2), (-43, 19, 6.2), (-44, 27, 5), (-48, 31.5, 4.4), (-53, 30, 4.2), (-55, 26, 4)]
#      x   su   buyukluk yon boyun gaga kanat agaclar dallar ; uzaktan yakina
G = [(254, 90.5, .46, 1, N3, 4.0, .95, [(4, 52, 1), (20, 53, 1), (-7, 55, 1), (32, 55, -1)], B2),
     (193, 95, .70, 1, N2, 3.5, 1.04, [(5, 52, -1), (23, 53, -1), (-9, 56, 1.5), (31, 55, 2)], B2),
     (80, 103, 1.16, -1, N1, 4.1, 1, [(3, 53, 1), (21, 53, -1), (-8, 56, -1.5), (31, 56, 1.5)], B1)]
for g in G: parts(g, -1)
# hafif dalga: yansima satir satir kayar
off = ((c.noise(1.1, 40)-.5)*1.5+(c.noise(3, 60)-.5)*2.6)*np.clip((c.Y-W)/70, .1, 1)*SS*wat
for i in range(3): c.px[..., i] = map_coordinates(c.px[..., i], [c.Y*SS, c.X*SS+off], order=1, mode="nearest")
st = c.noise(.35, 16); c.fill(np.clip((st-.66)*5, 0, 1)*wat, "#c9dbd2", .28)
c.fill(np.clip((d-.72)/.28, 0, 1)*wat, "#0d1620", .5)
for g in G: parts(g, 1)
for g in G:   # su cizgisi
    cx, wl, k, f = g[:4]; c.fill(c.blur(c.stroke([(cx-39*k*f, wl+4*k+.2, .5), (cx-20*k*f, wl+4*k+.7, .9), (cx+5*k*f, wl+4*k+.2, .4)]), .15), "#f2f4e4", .8)

# ---- sag onde kaya ve ayakta duran adam (golden baska yana bakar) ----
top = [(198, 202), (206, 190), (218, 184), (228, 172), (242, 168), (256, 162), (272, 163), (292, 158)]
m = c.poly(list(curve(top))+[(292, 204), (198, 204)]); z = swirl([(236, 186, 13, 3), (272, 180, 15, -2.8)], 3.4)+c.noise(6, 7)*14
c.mul(c.blur(c.shift(m, -3, 2), 2)*wat, .3); c.fill(m, c.ramp(np.clip(c.light(z, (-.7, -.6, .5))*.58+.22-(c.Y-172)/90, 0, 1), AUT))
mx, my, h = 262, 165, 1.45; P = lambda q: [(mx+a*h, my-b*h)+tuple(v*h for v in w) for a, b, *w in q]
c.fill(c.blur(c.stroke(P([(0, 0, 3), (7, .4, 2.8), (15, 1.4, 1.8)])), .8), "#2c140c", .55)
CL = [(0, "#6d5646"), (.45, "#c0a580"), (.8, "#f0dfb8"), (1, "#fffbe8")]
for q in ([(2, .6, 2.4), (1.9, 8, 2.9), (1, 14, 3.5)], [(-1.7, .6, 2.4), (-1.5, 8, 3), (-.5, 14, 3.7)]): c.solid(c.stroke(P(q)), CL, L, 2)
c.solid(c.poly(P([(-3.1, 11.5), (-3.3, 17), (-3.6, 22), (-1.8, 24.2), (1.8, 24.2), (3.3, 21.5), (2.9, 16), (3.1, 11.5)]), True), CL, L, 4)
c.fill(c.stroke(P([(-3, 11.4, .5), (0, 10.8, .6), (3, 11.4, .5)])), "#7d6450", .7); c.solid(c.stroke(P([(-2.6, 22, 2.2), (-3.9, 17, 2), (-3.2, 12, 1.6)])), CL, L, 1.8)
c.solid(c.ellipse(mx+.8*h, my-27.2*h, 1.9*h, 2.4*h), [(0, "#5b3324"), (.6, "#c98f68"), (1, "#f6d3a6")], L, 2.6); c.fill(c.poly(P([(-1.4, 26.4), (-1.3, 29), (.6, 30.2), (2.6, 29.2), (1, 28.4), (.3, 25.6)]), True), "#2a1a14"); c.fill(c.ellipse(mx+2.9*h, my-26.9*h, .7*h, .6*h), "#c98f68")
for x in (-1.2, 2.4): c.fill(c.ellipse(mx+x*h, my-.4*h, 2*h, .8*h), "#2a1812")
c.save("swans")
