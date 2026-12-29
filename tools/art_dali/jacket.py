"""Aphrodisiac Dinner Jacket (1936) uzerine: askida smokin, beyaz gomlek onu, sira sira nane likoru kadehleri."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(210, 264, seed=17); L = np.array([-.60, -.58, .56]); L /= np.linalg.norm(L)
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
def fold(pts, w, h):
    """Kumasta yumusak kivrim: yol boyunca kabarti."""
    return c.blur(c.stroke([(x, y, w) for x, y in pts]), w*.55)*h
# ---- duvar ----
c.px[:] = c.ramp(np.hypot((c.X-60)/210, (c.Y-70)/264), [(0, "#e9dcc2"), (.4, "#cfbd9e"), (.8, "#a08c70"), (1.2, "#6b5a48")]); c.px *= 1+((c.noise(.7)-.5)*.05+(c.noise(20)-.5)*.08)[..., None]

# ---- disi: once bicimler, sonra golge ----
body = c.poly([(82, 47), (68, 53), (52, 60), (45, 68), (45, 84), (50, 106), (54, 128), (55, 146), (50, 172), (46, 200), (46, 221), (60, 226), (80, 227), (92, 222), (100, 206), (108, 221), (121, 227), (146, 228), (165, 225), (166, 200), (160, 172), (155, 146), (157, 126), (163, 104), (170, 84), (171, 69), (163, 60), (144, 53), (126, 47), (104, 52)], True)
slL = c.poly([(56, 58), (46, 63), (39, 74), (35, 94), (31, 118), (27, 142), (24, 166), (23, 188), (24, 205), (33, 208), (43, 206), (46, 186), (49, 164), (53, 142), (56, 118), (58, 94), (60, 72)], True)
slR = c.poly([(158, 58), (168, 62), (176, 74), (181, 94), (185, 118), (188, 142), (191, 166), (192, 188), (190, 206), (180, 209), (170, 206), (168, 188), (166, 166), (161, 142), (157, 118), (155, 94), (154, 72)], True)
allm = np.maximum.reduce([body, slL, slR]); nx, ny = 105, 15
hook = c.stroke([(105, 48, 2), (105, 34, 2), (105.4, 28, 2), (110, 24, 2), (111, 18.5, 2), (107, 14.6, 2), (102, 15.6, 2), (100.4, 19.6, 1.8)])
sh = np.maximum(allm, hook)
c.mul(c.blur(c.shift(sh, 13, 14), 6), .50); c.mul(c.blur(c.shift(sh, 5, 6), 2), .62)
# civi ve kanca
c.solid(c.ellipse(nx+1, ny+4.6, 3.4, 3.4), [(0, "#2c2420"), (.6, "#8f8272"), (1, "#fff6e2")], L, 3)
c.solid(hook, [(0, "#3a3c42"), (.45, "#8d939a"), (.75, "#d6dbde"), (1, "#ffffff")], L, 1)
w = c.poly([(76, 54), (90, 45), (105, 42), (121, 45), (134, 54), (120, 58), (90, 58)], True); c.solid(w, [(0, "#4a2811"), (.5, "#a0672f"), (.8, "#d9a25c"), (1, "#ffe1a4")], L, 4, bump=c.noise(.6, 7)*.8)

BL = [(0, "#030305"), (.40, "#0b0b11"), (.62, "#15161f"), (.80, "#282936"), (.93, "#4a4957"), (1, "#807b84")]
tex = c.noise(.45, .45)*.10
# ---- kollar ----
def sleeve(m, s, x):
    g = lambda p: [(x+s*a, b) for a, b in p]
    b = fold(g([(-6, 70), (-1, 92), (-3, 120)]), 5, 2.4)+fold(g([(7, 128), (-1, 136), (-8, 138)]), 4, 2.6)+fold(g([(8, 142), (0, 149), (-8, 150)]), 3.6, 2.2)+fold(g([(5, 156), (3, 178), (1, 200)]), 5, 2)+fold(g([(-6, 112), (2, 121), (7, 120)]), 3.4, 1.8)+fold(g([(-3, 64), (4, 74), (5, 92)]), 3.4, 1.8)
    c.solid(m, BL, L, 8, bump=b+tex)
    y = 201; c.mul(c.blur(c.shift(m, 0, -7), 1)*0+m*sm((c.Y-y)/1)*(1-sm((c.Y-y-1.2)/1)), .5)
    for i in range(3): c.solid(c.ellipse(x+s*(2.4-.2*i), 187+i*5.2, 1.4, 1.5), [(0, "#08080a"), (.6, "#3b3b48"), (1, "#d8d4d8")], L, 1.2)
# manset beyazlari
for x in (33.5, 180.5): c.solid(c.poly([(x-9, 200), (x+9, 200), (x+9.4, 211), (x, 213), (x-9.4, 211)], True), [(0, "#77788a"), (.5, "#cfced0"), (1, "#ffffff")], L, 5)
sleeve(slL, 1, 40); sleeve(slR, -1, 173)

# ---- govde ----
b = np.zeros_like(c.X)
for p, w, h in (([(60, 66), (66, 90), (64, 118)], 7, 2.6), ([(58, 150), (56, 182), (54, 214)], 6, 2.4), ([(72, 156), (73, 186), (70, 220)], 6, 2.6), ([(128, 156), (132, 190), (134, 222)], 7, 3), ([(150, 150), (153, 184), (156, 216)], 6, 2.8), ([(154, 68), (150, 92), (152, 120)], 7, 2.6), ([(100, 150), (80, 143), (60, 142)], 4, 1.8), ([(102, 150), (126, 143), (152, 142)], 4, 1.8)): b += fold(p, w, h)
c.mul(c.blur(c.shift(body, -3, 2), 1.6)*np.maximum(slL, 0), .6); c.mul(c.blur(c.shift(body, 3, 2), 1.6)*slR, .45)
c.solid(body, BL, L, 5, bump=b*1.15+c.bump(68, 100, 24, 60, 5)+c.bump(142, 100, 24, 60, 5)+tex)
for s in ([(58, 60), (55.5, 78), (56, 98)], [(156, 60), (159, 78), (158, 98)]): c.fill(c.stroke(s, .8), "#040406", .9); c.fill(c.stroke([(x-1, y) for x, y in s], .6), "#5b5a68", .5)
# on kenar: sag on sol onun ustune biner
c.fill(c.stroke([(101, 152), (100, 176), (98, 200), (92, 221)], 1.1), "#020203"); c.fill(c.stroke([(102.2, 152), (101.2, 176), (99.4, 200), (94, 221)], .6), "#6a6876", .6)
# yan cepler
for p in ([(56, 172), (68, 174), (80, 173.4)], [(118, 173.4), (134, 174), (152, 171)]): c.fill(c.stroke(p, 2.6), "#17171f"); c.fill(c.stroke([(x, y+1.6) for x, y in p], .8), "#020203")

# ---- gomlek onu ----
V = c.poly([(86, 47), (105, 52), (124, 47), (121, 80), (112, 118), (103, 149), (93, 118), (87, 80)]); LIN = [(0, "#6c7288"), (.35, "#abb0bd"), (.6, "#dcdcda"), (.82, "#faf6ea"), (1, "#ffffff")]
ax = 105-(c.Y-50)*.02; pl = np.abs(((c.X-ax)/3.1) % 1-.5); z = 7*np.sqrt(np.clip(1-((c.X-105)/24)**2, 0, 1))+pl*1.0*(abs(c.X-ax) > 3.4)
c.fill(V, c.ramp(np.clip(c.light(c.blur(z, .18), L)*.85+.10, 0, 1), LIN))
c.fill(c.stroke([(101.4, 58), (101, 146)], .5, False)*V, "#8f94a4", .8); c.fill(c.stroke([(108.4, 58), (105.4, 140)], .5, False)*V, "#8f94a4", .6)
for y in (76, 97, 118): c.fill(c.blur(c.ellipse(105.6, y+.9, 2, 1.8), .3), "#777d92", .7); c.solid(c.ellipse(104.8, y, 1.7, 1.7), [(0, "#0a0a0e"), (.6, "#30303a"), (1, "#f0f0f4")], L, 1.6)
c.mul(V*np.clip(1-(c.Y-50)/26, 0, 1), .8)
# kirik yaka ve papyon
c.fill(c.poly([(88, 50), (96, 45), (105, 44), (114, 45), (122, 50), (112, 53), (98, 53)], True), "#7c7f90")
for s in (-1, 1): c.solid(c.poly([(105+s*1, 53), (105+s*8, 47), (105+s*17.5, 43), (105+s*20, 50), (105+s*16, 59), (105+s*7, 64)]), LIN, L, 4)
c.fill(c.blur(c.poly([(86, 62), (105, 60), (124, 62), (124, 70), (105, 67), (86, 70)], True), 1.2)*V, "#59607a", .6)
for s in (-1, 1): c.solid(c.poly([(105+s*1, 59.5), (105+s*8, 55), (105+s*16, 53), (105+s*18, 60), (105+s*16, 67), (105+s*8, 65), (105+s*1, 61.5)], True), BL, L, 4, bump=fold([(105+s*3, 60), (105+s*11, 58.5)], 2, 1.4))
c.solid(c.poly([(102, 57), (108, 57), (108.6, 60.5), (108, 64), (102, 64), (101.4, 60.5)], True), BL, L, 3)

# ---- saten yakalar ----
SAT = [(0, "#07070b"), (.42, "#14151d"), (.66, "#30313f"), (.85, "#737281"), (1, "#d6d2d4")]
for s, p in ((-1, [(84, 45), (76, 53), (71, 70), (64.5, 81), (70, 86), (75, 106), (85, 130), (101.5, 152), (98, 130), (92, 106), (88, 78), (87, 56)]), (1, [(126, 45), (134, 53), (139, 70), (146.5, 80), (140, 86), (134, 107), (121, 131), (101.5, 153), (109, 130), (117, 106), (122, 78), (123, 56)])):
    m = c.poly([p[0]]+[tuple(q) for q in curve(p[1:4], n=8)]+p[4:5]+[tuple(q) for q in curve(p[4:], n=8)]); c.mul(c.blur(c.shift(m, 2, 2.4), 1)*body, .3); c.mul(c.blur(c.shift(m, 1.4, 1), .8)*V, .55)
    q = [(105+s*24, 56), (105+s*25, 80), (105+s*19, 110), (105+s*3, 146)]; c.solid(m, SAT, L, 1.8, bump=fold(q, 6, 2.6)+fold([(x+s*7, y) for x, y in q], 4, 1.2))
    c.fill(c.stroke([(p[2][0], p[2][1]+4), ((p[2][0]+105+s*20)/2, p[2][1]+1)], .7, False), "#020204", .9)
c.solid(c.ellipse(103.5, 155, 2.9, 3), [(0, "#060609"), (.5, "#2c2c38"), (1, "#eae6e8")], L, 2.6)

# ---- kadehler: her sira ince bir ipe asili ----
r = np.random.default_rng(4); G = []; rows = []
def edgeL(y): return np.interp(y, [84, 106, 130, 152, 220], [68, 73, 84, 97, 92])
def edgeR(y): return np.interp(y, [84, 106, 130, 152, 220], [143, 136, 123, 109, 108])
for y in np.arange(97, 222, 14.6):
    xl = np.interp(y, [84, 106, 140, 172, 222], [57, 58, 60, 56, 53]); xr = np.interp(y, [84, 106, 140, 172, 222], [158, 156, 151, 155, 159])
    for a, e in ((xl, edgeL(y)-5.5), (edgeR(y)+5.5, xr)):
        n = int((e-a)/11.2)+1 if e >= a else 0
        if n < 1: continue
        xs = np.linspace(a, e, n) if n > 1 else np.array([(a+e)/2]); pts = []
        for x in xs: G.append((x+r.uniform(-.4, .4), y+1.4*np.sin((x-a)/max(e-a, 9)*np.pi)+r.uniform(-.3, .3), r.uniform(6.2, 8.6)))
        rows.append([(a-5, y-8.6), ((a+e)/2, y-7.2), (e+5, y-8.6)])
print(len(G), "kadeh")
def many(shape):
    def fn(d):
        for g in G: d.polygon([(x*SS, y*SS) for x, y in shape(*g)], fill=255)
    return c._draw(fn)
def ell(x, y, a, b, n=22): t = np.linspace(0, 2*np.pi, n, endpoint=False); return list(zip(x+a*np.cos(t), y+b*np.sin(t)))
cup = lambda x, y, f: [(x-4.4, y-10), (x+4.4, y-10), (x+3.3, y-.6), (x+2.2, y+.5), (x-2.2, y+.5), (x-3.3, y-.6)]
hw = lambda f: 3.3+1.1*(f/9.4)
liq = lambda x, y, f: [(x-hw(f)+.5, y-f), (x+hw(f)-.5, y-f), (x+2.7, y-1.2), (x+1.6, y-.6), (x-1.6, y-.6), (x-2.7, y-1.2)]
U = np.zeros_like(c.X); W = np.zeros_like(c.X)
for x, y, f in G:
    i0, i1, j0, j1 = int((y-12)*SS), int((y+3)*SS), int((x-5.2)*SS), int((x+5.2)*SS); U[i0:i1, j0:j1] = (c.X[i0:i1, j0:j1]-x)/4.2; W[i0:i1, j0:j1] = (c.Y[i0:i1, j0:j1]-y+f)/f
g = many(cup)*1.0
c.mul(c.blur(c.shift(g, 2.6, 2.6), .9)*body, .18)
c.fill(c.blur(c.shift(g, 3, 4.4), 1.6)*body*(1-g), "#1f7a48", .42)      # yesil isik kumasa duser
for p in rows: c.fill(c.stroke([(x, y+.5) for x, y in p], .9), "#020203", .8); c.fill(c.stroke(p, .7), "#b9aa88")
c.fill(g, "#8fa8a4", .42)
k = many(liq); v = np.clip(.40+.34*U+.30*W+.30*np.exp(-((U-.45)/.25)**2)*W, 0, 1)
c.fill(k, c.ramp(v, [(0, "#04331f"), (.3, "#0a6a3c"), (.55, "#1ca35a"), (.8, "#5fdc84"), (1, "#d2ffc4")]), .97)
c.fill(many(lambda x, y, f: ell(x, y-f, hw(f)-.4, 1)), "#8ff0a6"); c.fill(many(lambda x, y, f: ell(x+.5, y-f+.15, hw(f)-1.6, .5)), "#3cc070")
c.fill(many(lambda x, y, f: [(x-3, y-1), (x+3, y-1), (x+2.2, y+.5), (x-2.2, y+.5)]), "#d7efe2", .55)
ring = np.clip(many(lambda x, y, f: ell(x, y-10, 4.5, 1.25))-many(lambda x, y, f: ell(x, y-10, 3.8, .7)), 0, 1); c.fill(ring, "#f4fbf6", .95)
c.fill(many(lambda x, y, f: [(x-4.5, y-10), (x-3.9, y-10), (x-2.8, y-.4), (x-3.4, y-.4)]), "#eef8f2", .8); c.fill(many(lambda x, y, f: [(x+3.9, y-10), (x+4.5, y-10), (x+3.4, y-.4), (x+2.8, y-.4)]), "#b8d6c8", .75)
c.fill(many(lambda x, y, f: [(x-2.9, y-8.4), (x-2, y-8.4), (x-1.5, y-2.6), (x-2.2, y-2.6)]), "#ffffff", .85)
c.save("jacket")
