"""Metamorphosis of Narcissus (1937) uzerine: ayni egriden cikan altin figur ve tas el; yerlesim bizim."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 200, seed=5); L = np.array([.62, -.55, .56]); L /= np.linalg.norm(L)
Z = np.zeros_like(c.X); HZ = 100; BASE = 154   # BASE: su cizgisi

# ---- ortak bicim: figur de el de bu parcalardan kurulur ----
HEAD = (43, 21, 14, 18.5, 16)
PARTS = dict(
    thigh=[(51, 52, 15), (43, 66, 15.5), (35, 82, 20), (32, 100, 25), (34, 126, 26)],
    back=[(31, 36, 11), (24, 42, 14.5), (14.5, 54, 18), (12, 69, 20.5), (14, 85, 27), (18, 100, 32), (23, 126, 33)],
    shin=[(55, 46.5, 19), (57, 57, 19), (55.5, 70, 17), (55.5, 84, 19.5), (58, 101, 20), (58, 126, 20)],
    arm=[(14, 56, 13), (15, 71, 12), (21, 85, 10.5), (32, 95, 9), (42, 103, 7.4), (47, 126, 7)])
def shape(ox, oy, k):
    t = lambda p: [(ox+q[0]*k, oy+(q[1]-122)*k)+tuple(w*k for w in q[2:]) for q in p]
    m = {n: c.stroke(t(p)) for n, p in PARTS.items()}
    x, y = t([HEAD[:2]])[0]; m["head"] = c.ellipse(x, y, HEAD[2]*k, HEAD[3]*k, HEAD[4])
    return t, m

# ---- gok ve bulutlar ----
c.vgrad(0, HZ+2, [(0, "#1f4a78"), (.3, "#3f7ca6"), (.62, "#86b3bf"), (.86, "#dfd9b0"), (1, "#f2dfa6")])
n = c.noise(6, 30)*.75+c.noise(1.8, 8)*.25; a = np.clip((n-.5)*6, 0, 1)*np.clip(1.15-c.Y/62, 0, 1)
c.fill(a, c.ramp(np.clip(c.light(c.noise(4, 9)*16, (.5, -.7, .5)), 0, 1), [(0, "#26344a"), (.55, "#5d6c7e"), (.8, "#a9a89c"), (1, "#f0ddb4")]), .9)
# ---- uzak daglar, tepede egilmis kar tanrisi ----
def ridge(pts, base, stops, z, hz, ha):
    m = c.poly(list(pts)+[(pts[-1][0], base), (pts[0][0], base)]); v = np.clip(c.light(z, (.7, -.5, .5))*.8+.12, 0, 1)
    c.fill(m, c.ramp(v, stops)); c.fill(m, hz, ha)
z = c.noise(5, 4)*20+c.noise(1.8, 1.3)*6
r1 = [(90, 92), (110, 84), (122, 80), (132, 70), (141, 66), (148, 60), (160, 59), (168, 66), (180, 70), (196, 79), (214, 76), (232, 82), (250, 78), (268, 85), (288, 82)]
ridge(r1, HZ, [(0, "#3d5878"), (.5, "#7f93a4"), (.8, "#c3c4bb"), (1, "#f6ecd2")], z, "#8fb0c0", .25)
tp = np.interp(c.X, *np.array(r1).T); c.fill((c.Y > tp)*(c.X > 100)*np.clip((tp+7+c.noise(1, 2)*9-c.Y)/3, 0, 1), "#f4f1e4", .75)
t, g = shape(148, 62, .17); c.solid(np.maximum.reduce(list(g.values())), [(0, "#60809c"), (.5, "#a9bcc6"), (1, "#f4f1e4")], L, 2)
ridge([(90, 96), (140, 93), (165, 95), (190, 90), (214, 92), (240, 87), (262, 90), (288, 84)], HZ+2, [(0, "#4a4038"), (.5, "#94785a"), (1, "#e6c88e")], z, "#a9b0a0", .3)
# ---- ova ----
c.vgrad(HZ, 200, [(0, "#d9b878"), (.12, "#c39a5c"), (.4, "#97683a"), (.75, "#5d3b24"), (1, "#38241a")])
c.px *= 1+((c.noise(.7, 6)-.5)*.3*(c.Y > HZ))[..., None]
# ---- kizil kayalik ----
CL = [(0, "#2a120c"), (.3, "#6b2f1a"), (.58, "#b05f2c"), (.82, "#e2a253"), (1, "#ffe09a")]
z = c.noise(9, 7)*30+c.noise(3.4, 3)*8+c.noise(1.2, 1)*2
top = [(0, 40), (9, 30), (20, 33), (30, 24), (44, 27), (56, 20), (68, 29), (78, 33), (85, 46), (94, 52), (99, 68), (108, 76), (112, 90), (120, 99), (126, 107)]
m = c.poly(top+[(120, 114), (100, 126), (0, 134)]); v = np.clip(c.light(z, (.75, -.5, .5))*.8+.06, 0, 1)
c.fill(m, c.ramp(v, CL)); c.fill(m*np.clip((70-c.X)/90, 0, 1), "#2a1410", .55)
c.fill(c.blur(m*np.clip((c.Y-104)/22, 0, 1), 1), "#3a1c12", .6)

# ---- satranc zemini, kirmizi ortulu kaide ve heykel ----
A, B, C, D = [np.array(p, float) for p in ((148, 106), (184, 106), (194, 118), (147, 118))]
def quad(u, v):
    w = v**1.25; return (A*(1-u)+B*u)*(1-w)+(D*(1-u)+C*u)*w
c.fill(c.poly([A, B, C, D]), "#e9dcc0"); N = 6; sq = Z.copy()
for i in range(N):
    for j in range(N):
        if (i+j) % 2: sq = np.maximum(sq, c.poly([quad(i/N, j/N), quad((i+1)/N, j/N), quad((i+1)/N, (j+1)/N), quad(i/N, (j+1)/N)]))
c.fill(sq, "#3a2420"); c.fill(c.poly([D, C, C+[0, 2], D+[0, 2]]), "#8a6a4c")
def person(x, y, h, lean, arms, col, legs=.12):
    p = lambda q: [(x+a*h, y+b*h)+tuple(w*h for w in r) for a, b, *r in q]
    c.fill(c.blur(c.stroke([(x, y, 1.2), (x-h*.8, y+h*.13, 1.4)], smooth=False), .3), "#3a2014", .6)
    m = np.maximum.reduce([c.stroke(p([(s*legs, 0, .09), (s*.07+lean*.3, -.25, .11), (s*.05+lean*.5, -.48, .16)])) for s in (-1, 1)]
        +[c.stroke(p([(lean*.5, -.46, .21), (lean*.8, -.62, .18), (lean, -.78, .25)])), c.ellipse(x+lean*1.2*h, y-.93*h, .075*h, .095*h)]
        +[c.stroke(p([(lean, -.78, .1), (a, b, .08), (a2, b2, .06)])) for a, b, a2, b2 in arms])
    c.solid(m, col, L, 1.3)
c.fill(c.blur(c.poly([(163, 112), (172, 113), (154, 117), (149, 116)]), .5), "#24130f", .6)
c.solid(c.poly([(162, 97), (173, 97), (173.6, 113), (161.4, 113)]), [(0, "#3c0810"), (.45, "#8e1a1a"), (.8, "#cc3626"), (1, "#ee6a48")], L, 3, bump=c.noise(12, .7)*5)
c.fill(c.poly([(161.4, 95.8), (173.6, 95.8), (173.6, 97.4), (161.4, 97.4)]), "#e88a62")
person(167.5, 96, 21, -.03, [(-.2, -.62, -.08, -.46), (.19, -.62, .1, -.44)], [(0, "#3c342e"), (.55, "#97886f"), (1, "#f0dcb0")], .06)
# ---- orta plandaki topluluk ----
RD = [(0, "#4a1c10"), (.5, "#a8562e"), (1, "#f0b87a")]; PL = [(0, "#54291a"), (.55, "#bb7e50"), (1, "#f6cf9a")]; DK = [(0, "#24100c"), (.5, "#6e3420"), (1, "#c98452")]
for q in ((116, 121, 16, .04, [(.2, -.62, .28, -.84), (-.18, -.6, -.1, -.42)], RD), (132, 120, 16, -.03, [(-.2, -.95, -.1, -1.16), (.18, -.6, .1, -.4)], DK),
          (124, 122.5, 16.5, .02, [(.2, -.62, .3, -.5), (-.17, -.6, -.2, -.38)], PL), (140.5, 122.5, 16, -.08, [(-.24, -.72, -.4, -.84), (.14, -.6, .16, -.4)], PL)): person(*q)

# ---- altin figur ----
GOLD = [(0, "#2c0f06"), (.28, "#7a3510"), (.52, "#c2701f"), (.76, "#efb347"), (1, "#fff0a8")]
STONE = [(0, "#262c3a"), (.3, "#58616e"), (.56, "#8f959a"), (.8, "#c4c3b8"), (1, "#f4eedb")]
def body(ox, oy, K, col, stone):
    t, m = shape(ox, oy, K); al = np.maximum.reduce(list(m.values())); b = c.noise(1.3)*(.35 if stone else .1)+c.noise(3)*(.9 if stone else .35)
    bp = lambda x, y, rx, ry, h, a=0: c.bump(*t([(x, y)])[0], rx*K, ry*K, h*K, a)
    c.solid(m["thigh"], col, L, 8*K, bump=b); c.mul(m["thigh"], .74)
    c.mul(c.blur(m["back"], 2)*m["thigh"], .55)
    c.solid(m["back"], col, L, 10*K, bump=b+bp(12, 58, 7, 7, 2.5)+bp(17, 88, 10, 14, 3))
    if not stone:
        c.mul(c.blur(c.shift(m["arm"], -1.5, 1.5), 1.2)*al, .5); c.solid(m["arm"], col, L, 5*K, bump=b)
    else:
        c.mul(c.blur(c.stroke(t([(21, 60, .5), (20, 74, 1.4), (26, 90, 1.6), (36, 104, .8)])), .7)*al, .5)   # iki parmak arasi
        for y in (52, 55, 58): c.mul(c.blur(c.stroke(t([(7, y+3, .5), (12, y, .9), (17, y-3, .5)])), .45)*m["back"], .62)
    if stone:   # avuc: parmaklari dipte birlestirir
        pm = c.poly(t([(4, 100), (18, 97), (32, 99), (44, 94), (58, 92), (67, 104), (69, 130), (5, 130)]), True); pm = pm*np.clip((c.Y-t([(0, 95)])[0][1])/12, 0, 1)
        al = np.maximum(al, pm*(pm > .5)); c.fill(c.blur(pm, 1.2)*al, c.ramp(np.clip((c.X-190)/78+(c.noise(2)-.5)*.2, 0, 1), [(0, "#5d656f"), (.35, "#989b98"), (1, "#d2cdbc")]))
    c.mul(c.blur(c.shift(m["shin"], -2.5, 1), 1.6)*al*(1-m["shin"]), .3)
    c.solid(m["shin"], col, L, 9*K, bump=b+bp(55, 47, 7, 7, 2)+bp(59, 98, 7, 14, 2.5))
    c.mul(c.blur(c.shift(m["head"], -2, 4), 2)*al, .3)
    return t, m, al
t, m, fig = body(31, BASE+18, 1.0, GOLD, False); hd = m["head"]
x0, y0 = t([HEAD[:2]])[0]
# bas one egik: yalniz saclari gorunur, teller tepedeki topuzdan asagi akar
hs = Z.copy(); q0 = t([(48, 6)])[0]
for i in range(17):
    a = np.radians(-10+i*200/16); ex, ey = x0+np.cos(a)*15, y0+4+np.sin(a)*19
    hs = np.maximum(hs, c.stroke([(*q0, .5), ((q0[0]+ex)/2+np.cos(a)*4, (q0[1]+ey)/2-1, 1.1), (ex, ey, .8)]))
HAIR = [(0, "#200b05"), (.3, "#5e280d"), (.56, "#a35a1a"), (.8, "#dd9a3a"), (1, "#ffe08c")]
c.solid(hd, HAIR, L, 14, bump=c.blur(hs, .7)*1.5)
c.solid(c.ellipse(*q0, 5, 4, 20), HAIR, L, 3)

# ---- golet onde boydan boya uzanir, figuru yansitir ----
pool = c.poly([(-9, 140), (20, 136), (60, 137), (100, 141), (128, 148), (150, 154), (166, 163), (172, 174), (166, 186), (172, 212), (-9, 212)], True)
rip = (np.sin(c.Y*2.3)*.9+(c.noise(.4, 9)-.5)*4)*np.clip((c.Y-BASE)/12, 0, 1)
at = lambda q: q[np.clip((2*BASE-c.Y)*SS, 0, c.H-1).astype(int), np.clip((c.X+rip)*SS, 0, c.W-1).astype(int)]
bg = c.ramp((c.Y-136)/64, [(0, "#7a5a3c"), (.2, "#3f5560"), (.6, "#1f3a4c"), (1, "#0f2130")])
gl = (c.noise(.35, 10) > .66)*.18; bg = bg*(1-gl[..., None])+gl[..., None]*np.array([.75, .8, .75])
low = c.Y > BASE; f2 = (at(fig)*low*.72)[..., None]
c.fill(pool*(1-fig*(1-low)), bg*(1-f2)+at(c.px)*np.array([.85, .8, .78])*f2)
edge = np.clip(c.blur(pool, .5)-c.blur(c.shift(pool, -1.2, 1), .5), 0, 1); c.fill(edge*(c.X > 100), "#e8c88a", .6)
c.fill(c.stroke([(36, BASE, .4), (60, BASE+.8, 1), (98, BASE, .4)]), "#f4dc9c", .55)

# ---- zayif kopek, karsi kiyida et yiyor ----
FUR = [(0, "#1c100c"), (.4, "#5c3a26"), (.7, "#a87848"), (1, "#f0cc8c")]; gx, gy = 137, 145
P = lambda p: [(gx+q[0]*.85, gy+q[1]*(1.08 if q[1] < -8 else 1.0)-(.6 if q[1] < -8 else 0))+tuple(w*.85 for w in q[2:]) for q in p]
c.fill(c.blur(c.poly(P([(32, 0), (-8, 0), (-22, 4), (6, 5), (28, 3)])), .8), "#150b08", .75)
for leg in ([(24, -13, 5), (27, -7, 2.6), (24.5, -3, 1.7), (25.5, 0, 1.8)], [(7, -12, 3.6), (8, -6, 2), (7.5, 0, 1.8)]):
    q = c.stroke(P(leg)); c.solid(q, FUR, L, 2); c.mul(q, .55)
bd = c.stroke(P([(4, -15, 7), (9, -14, 8.4), (17, -16.4, 5), (23, -16.5, 6.6), (26, -14, 5)])); ribs = np.sin((c.X-c.Y*.3)*2.6)*.25*c.ellipse(*P([(10, -14)])[0], 5, 4)
c.solid(c.stroke(P([(27, -15, 2), (32, -11, 1.5), (33, -5, 1), (31, -2, .7)])), FUR, L, 1.2)
c.solid(np.maximum(bd, c.stroke(P([(4, -15, 6.4), (-2, -11, 4.6), (-6, -7, 4)]))), FUR, L, 4, bump=ribs)
for leg in ([(26, -13, 6), (30, -7, 3), (27.5, -2.6, 1.8), (28, .8, 1.9), (26, 1, 1.6)], [(4, -12, 4.6), (3, -5, 2.2), (3.4, .8, 1.8), (1.6, 1, 1.5)]): c.solid(c.stroke(P(leg)), FUR, L, 2)
c.solid(c.poly(P([(-3, -10), (-7, -10.4), (-10, -7), (-14, -3), (-13.4, -1.2), (-10, -1.6), (-5, -4)]), True), FUR, L, 2.4)
c.solid(c.poly(P([(-4, -10.4), (-1, -9), (-1.6, -5), (-4, -6.4)])), [(0, "#120a08"), (1, "#6e4a30")], L, 1.4); c.fill(c.ellipse(*P([(-8.4, -7)])[0], .6, .5), "#0a0506")
c.solid(c.poly(P([(-20, 1.4), (-18, -1.6), (-13, -2.2), (-9, -.4), (-10, 2), (-16, 2.8)]), True), [(0, "#4a0c0c"), (.5, "#9c2220"), (1, "#d8503c")], L, 2)

# ---- tas el: onde, daha buyuk ----
KH, HB = 1.2, 188
c.fill(c.blur(c.poly([(196, 182), (262, 182), (250, 196), (190, 204), (150, 204), (166, 190)]), 2), "#1e120e", .75)
soil = c.px.copy(); t, m, hand = body(188, HB, KH, STONE, True)
gr = c.poly(t([(-12, 119), (0, 116), (9, 118.5), (20, 116), (31, 119), (44, 117), (55, 119), (66, 116), (74, 118), (84, 121), (84, 150), (-12, 150)]))
fade = np.clip((c.Y-HB+22+c.noise(2, 3)*8)/20, 0, 1); c.fill(fade*hand, soil*.8, .85); c.fill(c.blur(gr, .8), soil)   # dibi topraga gomulu
# basparmak tirnagi ve catlak
nl = c.poly(t([(51, 44), (56, 41.5), (61, 44), (62, 51), (58, 56), (53, 55), (50.5, 50)]), True)
c.mul(c.blur(c.shift(nl, -.5, .7), .5)*m["shin"], .45); c.solid(nl, [(0, "#7a7a78"), (.5, "#d8d0bc"), (1, "#fffdf0")], L, 3)
c.fill(c.stroke(t([(52, 66, .5), (57, 67.5, .9), (63, 66, .4)])), "#5c6068", .8); c.fill(c.stroke(t([(53, 69, .3), (57, 70, .7), (62, 69, .3)])), "#5c6068", .6)
c.fill(c.stroke(t([(60, 78, .3), (57, 86, .9), (59, 93, .7), (55, 102, .9), (57, 112, .4)]), smooth=False), "#3c424c", .75)
# yumurta
c.solid(m["head"], [(0, "#59606a"), (.3, "#a39f94"), (.55, "#dcd5c2"), (.8, "#f8f2e0"), (1, "#ffffff")], L, 17)
c.fill(c.stroke(t([(45, 2.5, 1.6), (42, 7, 1.7), (46, 11, 1.4), (42.5, 16, 1.3), (46, 21, .9), (43.5, 26, .4)]), smooth=False), "#2a211e"); c.fill(c.stroke(t([(46, 11, .8), (50, 14, .6), (52, 13, .3)]), smooth=False), "#2a211e", .9)
# nergis
sx, sy = t([(45, 4)])[0]; GR = [(0, "#1f3a1c"), (.5, "#5c8a3c"), (1, "#c4dc84")]
c.solid(c.stroke([(sx-1, sy+2, 1.8), (sx-3, sy-8, 2.9), (sx-10, sy-16, .5)]), GR, L, 1.2)
c.solid(c.stroke([(sx, sy+2, 1.8), (sx+1, sy-9, 1.7), (sx+3, sy-19, 1.6)]), GR, L, .8)
fx, fy = sx+3.6, sy-21
for i in range(6):
    a = i*np.pi/3+.3; e = c.ellipse(fx+np.cos(a)*5.8, fy+np.sin(a)*5.2, 5, 2.9, np.degrees(a)); c.fill(c.shift(e, -.4, .6), "#6a7484", .6)
    c.solid(e, [(0, "#a8aeb4"), (.5, "#ece8da"), (1, "#ffffff")], L, 2)
c.solid(c.ellipse(fx, fy, 3, 2.8), [(0, "#a85a10"), (.5, "#f0b428"), (1, "#fff08a")], L, 1.4); c.fill(c.ellipse(fx-.2, fy+.2, 1.3, 1.2), "#b85a14")
# karincalar
def ants(d):
    for i, (x, y, h) in enumerate([(55, 104, 1.3), (60, 99, 1.8), (52, 96, 1.1), (62, 107, 2.2), (57, 112, .7), (64, 114, 1.5), (50, 109, 2)]):
        px, py = t([(x, y)])[0]; dx, dy = np.cos(h)*1.4, -np.sin(h)*1.4
        for k, r in ((-1, 1), (0, .55), (.9, .75)): d.ellipse([(px+dx*k-r)*SS, (py+dy*k-r)*SS, (px+dx*k+r)*SS, (py+dy*k+r)*SS], fill=255)
        for k in (-.4, .2, .7): d.line([(px+dx*k-dy*1.3)*SS, (py+dy*k+dx*1.3)*SS, (px+dx*k+dy*1.3)*SS, (py+dy*k-dx*1.3)*SS], fill=200, width=2)
c.fill(c._draw(ants), "#160a08")
c.mul(np.clip((c.Y-184)/30, 0, 1), .55)
c.px = c.px[:, ::-1].copy()   # el solda onde, figur sagda geride
c.save("narcissus", colors=200)
