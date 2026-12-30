"""Suburbs of a Paranoiac-Critical Town (1935) uzerine: delikli yuksek blok ve icinden gorunen can kulesi, kirmizi blok onunde kubbeli kemerli yapi, dar sokak, uzum uzatan Gala, at kafatasi, aynali sandik."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 188, seed=21); L = np.array([.55, -.55, .60]); B = c.bump; HZ = 108
def cast(m, dx, dy, r, k): c.mul(c.blur(c.shift(m, dx, dy), r)*k, .12)
def many(ps): return np.clip(sum(ps), 0, 1)
SK = [(0, "#4a2414"), (.35, "#96603c"), (.6, "#cd9668"), (.85, "#efc79a"), (1, "#fde8c8")]
WALL = [(0, "#6e5c44"), (.35, "#a89472"), (.6, "#d2c09a"), (.85, "#eee0bc"), (1, "#fdf6da")]
DK = [(0, "#0a0c0a"), (.4, "#1a1f1a"), (.7, "#2f352b"), (1, "#626250")]
RED = [(0, "#2e0c08"), (.4, "#6e2416"), (.7, "#9c3c24"), (1, "#cc6a44")]
# ---- gok ve yirtik bulutlar ----
c.vgrad(0, HZ, [(0, "#0c2350"), (.3, "#24508c"), (.6, "#6c98b4"), (.82, "#b8ccb0"), (1, "#ece2ac")])
a = np.sin((c.X*.8+c.Y*2.2)*.045+c.noise(14)*7); n = c.noise(2.2, 6)*.5+c.noise(6, 15)*.8+a*.10
env = np.exp(-((c.Y-25-.10*(c.X-60)*(c.X > 60))/17)**2)*np.clip((236-c.X)/80, 0, 1)
cl = np.clip((n-.62)*5, 0, 1)*env; c.fill(cl, c.ramp(np.clip(c.noise(1.4, 4)*1.4-.2, 0, 1), [(0, "#7f98b4"), (.5, "#d4dcd8"), (1, "#fffbe8")]), .95)
c.fill(np.clip((c.noise(1, 3)-.60)*7, 0, 1)*env, "#f4efd8", .5)
# ---- yer: hardal ova, uzak tepeler, blogun golgesi ----
hl = c.poly(list(curve([(-9, 105), (30, 104), (62, 102), (80, 104.6), (120, 104), (180, 103), (240, 105), (299, 104)]))+[(299, 111), (-9, 111)]); c.fill(hl, "#8b9a8c")
c.vgrad(HZ, 188, [(0, "#ecc868"), (.15, "#d8a63e"), (.5, "#b67c26"), (1, "#7a4a18")]); gr = (c.Y > HZ).astype(float); c.px *= 1+((c.noise(.7, 8)-.5)*.2*gr)[..., None]
c.fill(c.blur(c.poly([(-9, 122), (70, 119), (90, 134), (90, 154), (-9, 150)]), 1.4), "#4a2610", .72)
pv = c.poly([(299, 140), (176, 141), (156, 152), (60, 158), (44, 200), (299, 200)]); c.solid(pv, [(0, "#4e3e2c"), (.5, "#a08c68"), (1, "#d6c49a")], [.3, -.4, .9], 2, bump=c.noise(1.4, 6)*1.2)
# ---- kirmizi blok, onunde kemerli ve kubbeli acik renk yapi ----
rb = c.poly([(3, 47), (62, 47), (62, 116), (3, 116)]); cast(rb*(c.Y > 106), -9, 3, 2, .6); c.solid(rb, RED, L, 2, bump=c.noise(1.4)*.9); c.fill(rb, c.ramp((c.X-3)/59, [(0, "#4a1810"), (1, "#a4482a")]), .4); c.fill(c.stroke([(61.4, 47), (61.4, 116)], 1.2, False), "#e08858", .8); c.fill(c.stroke([(3, 47.4), (62, 47.4)], .9, False), "#d47c50", .8)
fa = c.poly([(11, 83), (51, 83), (51, 117.4), (11, 117.4)]); c.mul(c.blur(c.shift(fa, -5, -1), 1.6)*rb*(1-fa), .4); c.fill(fa, c.ramp((c.X-11)/40, [(0, "#b8ac90"), (1, "#f2e6c6")]))
xs = np.linspace(15.4, 46.6, 5); AW = 2.9
def arches(d, dx=0):
    for x in xs+dx: d.ellipse([(x-AW)*SS, 89.6*SS, (x+AW)*SS, (89.6+2*AW)*SS], fill=255); d.rectangle([(x-AW)*SS, (89.6+AW)*SS, (x+AW)*SS, 117.4*SS], fill=255)
am = c._draw(arches); c.fill(am, "#cdbf9c"); ai = am*c._draw(lambda d: arches(d, -.9)); c.fill(ai, c.ramp((c.Y-88)/30, [(0, "#2a1410"), (.6, "#5c3424"), (1, "#8c6038")])); c.fill(c._draw(lambda d: [d.rectangle([(x-3.9)*SS, 96.4*SS, (x-2.7)*SS, 97.4*SS], fill=255) for x in list(xs)+[xs[-1]+7.8]]), "#fff6dc")
for y in (83, 87): c.fill(c.stroke([(10.4, y), (51.8, y)], .9, False), "#fff6dc"); c.fill(c.stroke([(10.4, y+.9), (51.8, y+.9)], .6, False), "#8c7c62")
dr = c.poly([(22, 73), (41, 73), (41, 83), (22, 83)]); c.fill(dr, c.ramp((c.X-22)/19, [(0, "#8c8672"), (.65, "#efe4c4"), (1, "#d8ccae")]))
c.fill(c._draw(lambda d: [d.rectangle([(x-.8)*SS, 75.4*SS, (x+.8)*SS, 80.6*SS], fill=255) for x in np.linspace(24.4, 38.6, 6)]), "#2c2824")
dm = c.ellipse(31.5, 73, 10.4, 11.4)*(c.Y < 73); c.solid(dm, [(0, "#22303a"), (.5, "#567080"), (.85, "#a0b8bc"), (1, "#e2ecdc")], L, 8, bump=np.sin(np.arctan2(c.X-31.5, 86-c.Y)*26)*.10); c.fill(c.stroke([(20.6, 73.2), (42.4, 73.2)], 1.1, False), "#f8eed2"); c.fill(many([c.ellipse(31.5, 60.6, 1.5, 1.8), c.stroke([(31.5, 60), (31.5, 56)], .6, False)]), "#c4bca0")
# ---- uzakta tas heykel (at ve binici, yumru yumru) ----
pdt = c.poly([(63.6, 116), (76, 116), (77, 120.4), (62.6, 120.4)]); cast(pdt, -4, 1.4, 1, .6); c.solid(pdt, WALL, L, 1)
st = many([c.ellipse(*e) for e in ((69.6, 100, 4.4, 4.6), (66.6, 105, 3.4, 4.4), (72.6, 105, 3.6, 4.6), (69.4, 95.2, 2.2, 2.6), (72.4, 97.6, 2, 2.2), (70, 108, 3.4, 3))]+[c.stroke(p, 1.7, False) for p in ([(66, 108), (66.4, 116)], [(73.4, 108), (73, 116)], [(69.4, 109), (69, 116)])]); c.solid(st, WALL, L, 2.4, bump=c.noise(1.2)*1.6)
# ---- saga dogru acik renk duvar: kemer ve dar sokak ----
wt = c.poly([(170, 62), (299, 57), (299, 148), (170, 144)]); c.solid(wt, WALL, L, 2, bump=c.noise(1.6)*.45+c.noise(9)*4); c.fill(wt, c.ramp((c.Y-57)/90, [(0, "#efe2be"), (1, "#c2a878")]), .35); c.fill(c.stroke([(170, 62.4), (299, 57.4)], 1.4, False), "#fffbe4", .8)
def arc(x0, x1, y0, ys, yb):
    t = np.linspace(np.pi, 0, 30); m, r = (x0+x1)/2, (x1-x0)/2; return c.poly([(x0, yb)]+[(m+np.cos(a)*r, ys-np.sin(a)*(ys-y0)) for a in t]+[(x1, yb)])
A = arc(243, 286, 72, 91, 146.4); I = arc(241, 281, 75, 92, 146); c.solid(A, [(0, "#3a2c20"), (.6, "#7c664a"), (1, "#b09a74")], L, 3, bump=c.noise(1.4)*.8)
W = A*I; V = (263, 106)
c.fill(W, c.ramp((c.Y-74)/36, [(0, "#3c6c9c"), (1, "#dce0b8")]))
def quad(p, st, k=0): m = c.poly(p)*W; c.solid(m, st, L, 1.2, bump=c.noise(1.2)*.7); return m
quad([(238, 60), (252, 80), (258, 95), (258, 113), (250, 124), (238, 150)], [(0, "#5a4a36"), (.5, "#bfa880"), (1, "#f2e4bc")])
quad([(286, 60), (274, 78), (268, 94), (268, 113), (276, 124), (288, 150)], [(0, "#1c1814"), (.5, "#544636"), (1, "#8c7858")])
gd = c.poly([(238, 150), (250, 124), (258, 113), (268, 113), (276, 124), (290, 150)])*W; c.fill(gd, c.ramp((c.Y-112)/36, [(0, "#e8d29a"), (1, "#a88c5c")])); c.mul(c.blur(c.poly([(267, 113), (262, 126), (252, 150), (292, 150), (276, 124)]), .8)*gd, .55)
e = c.poly([(257, 97), (269, 97), (269, 113.6), (257, 113.6)])*W; c.fill(e, "#c8a672"); c.fill(arc(260.6, 265.6, 103.4, 106, 113.6), "#2a1c12")
def holes(d):
    for p in ([(253.6, 88), (256, 91.6), (256, 97), (253.6, 95)], [(245.4, 84), (249.4, 88), (249.4, 97), (245.4, 95.6)], [(253, 104), (255.6, 104.6), (255.6, 116), (253, 119.4)], [(244, 106), (249, 106.6), (249, 125.6), (244, 134)], [(270.4, 92), (273.6, 88), (273.6, 96), (270.4, 97.6)], [(271, 105), (275, 104.6), (275, 122), (271, 116)]): d.polygon([(a*SS, b*SS) for a, b in p], fill=255)
hm = c._draw(holes)*W; c.fill(hm, "#2c2018", .85)
def stoop(x, y, h, s, col, a=1.):   # one egilmis kisi: bacaklar, yatay sirt, bas, yere uzanan kol
    T = lambda q: [(x+u*h*s, y-v*h)+tuple(k*h for k in w) for u, v, *w in q]
    c.fill(c.blur(c.ellipse(x-h*.3, y+.3, h*.55, h*.07), .4), "#1c120a", .6)
    c.fill(many([c.stroke(T([(-.12, .5, .17), (-.14, .25, .12), (-.12, 0, .11)])), c.stroke(T([(.02, .5, .17), (.06, .25, .12), (.02, 0, .11)]))]), "#1a1412")
    c.fill(c.stroke(T([(.38, .62, .09), (.42, .42, .08), (.40, .24, .06)])), "#a87048"); m = c.poly(T([(-.2, .44), (-.2, .62), (-.02, .76), (.24, .80), (.42, .74), (.44, .62), (.28, .55), (.12, .46), (.02, .40)]), True); c.solid(m, [(0, "#0c0a0c"), (.5, col), (1, "#ecd8b0")], L, 1.6)
    c.fill(c.ellipse(x+.54*h*s, y-.68*h, .095*h, .115*h), "#b07a50"); c.fill(c.ellipse(x+.52*h*s, y-.73*h, .10*h, .08*h), "#24140c")
stoop(253, 128, 15, 1, "#3c4a5c"); stoop(273, 140, 20, -1, "#8c4a34")
# ---- yuksek blok: golgede kalan on yuz, isikli yan yuz ----
F = c.poly([(80, 25), (84, 24), (96, 25), (156, 25), (156, 152), (80, 152)]); S = c.poly([(156, 25), (174, 40), (174, 142.6), (156, 152)])
c.solid(S, WALL, [.7, -.3, .6], 2, bump=c.noise(1.6)*.45+c.noise(8)*3); c.fill(S, "#fdf4d6", .4)
c.solid(F, DK, L, 2, bump=c.noise(1.2)*1.0+c.noise(5)*4)
rg = np.random.default_rng(8)
def torn(p, k=1.):
    q = curve(p, True, 9); return c.poly(q+rg.normal(0, k*.55, q.shape))
pl = many([torn([(78, 26), (96, 27), (99, 36), (93, 43), (96, 52), (88, 60), (84, 72), (78, 74)]), torn([(147, 84), (158, 78), (158, 118), (150, 114), (146, 100)]), torn([(78, 128), (88, 122), (95, 128), (96, 140), (97, 153), (78, 153)]), torn([(118, 25), (143, 24), (140, 31), (130, 34), (121, 31)])])*F
c.mul(c.blur(c.shift(pl, -.8, 1), .5)*F*(1-pl), .35); c.solid(pl, [(0, "#4c463a"), (.5, "#8c8068"), (1, "#c4b692")], L, 1.4, bump=c.noise(1.6)*.8+c.noise(5)*3)
def bricks(d):
    r = np.random.default_rng(2)
    for y in np.arange(28, 150, 3.2):
        for x in np.arange(81, 156, 6.4):
            if r.random() < .26: d.line([x*SS, y*SS, (x+5)*SS, y*SS], fill=255, width=3); d.line([x*SS, y*SS, x*SS, (y+3)*SS], fill=255, width=3)
c.fill(c._draw(bricks)*F*(1-pl), "#080a08", .7); c.fill(c.stroke([(155.6, 25), (155.6, 152)], .9, False), "#fff8dc", .7)
# yuvarlak delik
O = c.ellipse(133, 45, 8.4, 8.4); c.solid(O, WALL, [-.4, .6, .5], 2); c.fill(O*c.ellipse(135, 47, 8.4, 8.4), c.ramp((c.Y-38)/16, [(0, "#3c6ca2"), (1, "#8cb0bc")]))
# ev bicimli aciklik: kalin duvarin ic yuzleri, arkada gunesli meydan
VP = np.array([158, 108.]); P = np.array([(97, 152), (97, 88), (118, 63), (139, 88), (139, 152)], float); Q = VP+(P-VP)*.74
OP = c.poly(P); c.mul(c.blur(c.shift(OP, 0, 0), 1)*F*(1-OP), .6)
c.solid(c.poly([P[0], P[1], Q[1], Q[0]]), WALL, L, 1.4, bump=c.noise(1.4)*.8); c.fill(c.poly([P[1], P[2], Q[2], Q[1]]), "#d8cba6"); c.fill(c.poly([P[2], P[3], Q[3], Q[2]]), "#6e6350"); c.fill(c.poly([P[3], P[4], Q[4], Q[3]]), "#5c5140"); c.fill(c.poly([P[0], P[4], Q[4], Q[0]]), "#8e7850")
c.fill(OP*(c.noise(2)*.6), "#7a6c52", .3)
G = c.poly(Q); c.fill(G, c.ramp((c.Y-74)/36, [(0, "#4c80a8"), (.6, "#b4ccb8"), (1, "#f2e6b0")])); c.fill(G*(c.Y > 110), c.ramp((c.Y-110)/30, [(0, "#f0d070"), (.5, "#e2ac3c"), (1, "#c2882c")]))
def box(x0, x1, y0, y1, k):   # kucuk yapi: sol yuz golge, sag isik
    m = (x0+(x1-x0)*k); c.fill(c.poly([(x0, y0), (m, y0), (m, y1), (x0, y1)])*G, "#a07c50"); c.fill(c.poly([(m, y0), (x1, y0), (x1, y1), (m, y1)])*G, "#ecd6a0")
box(112, 122, 104, 113.4, .4); box(132, 146, 103, 113.4, .3)
c.fill(c.poly([(111, 104.4), (113, 101.4), (121, 101.4), (123, 104.4)])*G, "#b4552e"); c.fill(c.poly([(131, 103.4), (133, 100.6), (146, 100.6), (146, 103.4)])*G, "#c4623a")
box(121.4, 132.6, 85, 113.6, .34); c.fill(c.stroke([(120.6, 98.4), (133.4, 98.4)], .9, False), "#fff0c4"); c.fill(c.stroke([(120.6, 85.4), (133.4, 85.4)], 1.1, False), "#fff0c4"); c.fill(c.poly([(120.4, 85), (127, 77), (133.6, 85)]), "#bf5a34"); c.fill(c.poly([(120.4, 85), (127, 77), (125, 85)]), "#7c3420"); c.fill(c.ellipse(127, 75.6, 1.3, 1.5), "#d8b870")
c.fill(arc(124.2, 130.4, 88, 91.2, 97.4), "#8db4bc"); bl = c.poly([(126.2, 90.4), (128.4, 90.4), (129, 94), (130, 95.6), (124.6, 95.6), (125.6, 94)], True); c.fill(bl, "#4a3218"); c.fill(c.stroke([(127.3, 88.4), (127.3, 90.6)], .7, False), "#4a3218"); c.fill(c.ellipse(127.3, 96.2, .8, .8), "#4a3218")
c.fill(arc(126, 129.4, 106, 107.6, 113.6), "#3a2414")
# ip atlayan kiz
gx, gy = 128, 133; c.fill(c.blur(c.poly([(gx-1.6, gy+1.6), (gx+1.8, gy+1.6), (gx-9, gy+4.4), (gx-12, gy+4)]), .4), "#6a4414", .7)
wg = [(0, "#8a7a66"), (.5, "#e2d6bc"), (1, "#fffef4")]
c.solid(many([c.stroke([(gx-.8, gy-4), (gx-1.4, gy-.6)], 1, False), c.stroke([(gx+.8, gy-4), (gx+1.8, gy-1.8), (gx+.8, gy-.4)], 1, False)]), SK, L, .6)
c.solid(c.poly([(gx-1.3, gy-10.4), (gx+1.3, gy-10.4), (gx+1.4, gy-7.6), (gx+3, gy-3.4), (gx-3, gy-3.4), (gx-1.4, gy-7.6)], True), wg, L, 1.4); c.fill(c.stroke([(gx-1.4, gy-9.8, .9), (gx-3.4, gy-8.4, .8), (gx-4.8, gy-8.4, .8)]), "#b07848"); c.fill(c.stroke([(gx+1.4, gy-9.8, .9), (gx+3.4, gy-8.4, .8), (gx+4.8, gy-8.4, .8)]), "#d89a64")
c.fill(c.ellipse(gx, gy-12.2, 1.7, 2), "#3c2010"); c.fill(c.ellipse(gx+.4, gy-11.9, 1.1, 1.4), "#dca070"); c.fill(c.stroke([(gx-4.8, gy-8.4), (gx-6.4, gy-13), (gx-2.4, gy-17.4), (gx+2.4, gy-17.4), (gx+6.4, gy-13), (gx+4.8, gy-8.4)], .6), "#4a2c14", .95)
# ---- orta plan: ortulu cift, beyaz koltuk ----
PL = [(0, "#5c4a34"), (.4, "#a89474"), (.7, "#d8c8a4"), (1, "#fff8e0")]
b1 = c.poly([(51, 143), (52, 134), (51.4, 128), (53.4, 124.4), (57, 124), (59, 128), (59.6, 135), (61.6, 143)], True); b2 = c.poly([(58, 143), (58.4, 134), (57.4, 127.6), (59.4, 124.6), (62.6, 125), (65, 129), (65.6, 136), (67.4, 143)], True); hs = many([c.ellipse(56.4, 121.6, 2.1, 2.8, 14), c.ellipse(59.8, 122.2, 2, 2.7, -14)])
cast(np.maximum(b1, b2), -7, 1.6, 1.2, .7)
for b in (b1, b2): c.mul(c.blur(b, .6)*(1-b)*np.maximum(b1, b2), .5); c.solid(b, PL, L, 3.4, bump=np.sin(c.X*1.35+(c.Y-124)*.12)*.42)
c.solid(hs, PL, L, 2); c.solid(c.stroke([(64, 128.6), (60.6, 132), (55, 131)], 2), PL, L, 1)   # basini omzuna yaslamis cift
# koltuk: arkalik, oturak, iki kol
cx, cy = 72, 146; k0 = c.poly([(cx-6, cy-6), (cx-6.6, cy-15), (cx-4, cy-18.4), (cx+2, cy-19), (cx+6, cy-17), (cx+7.4, cy-13), (cx+7, cy-6)], True); k1 = c.poly([(cx-6, cy-8), (cx+6, cy-8), (cx+7, cy-4.4), (cx-7, cy-4.4)]); k2 = c.poly([(cx-7, cy-4.6), (cx+7, cy-4.6), (cx+7, cy+.4), (cx-7, cy+.4)])
cast(many([k0, k2]), -5, 1, 1.4, .7); c.solid(k0, PL, L, 3); c.mul(k0*np.clip((c.Y-cy+12)/5, 0, 1), .6); c.solid(k1, PL, L, 1.4); c.fill(k1, "#fff4d4", .4); c.fill(k2, "#a08a68")
for sx in (-7.4, 7.4): a = c.poly([(cx+sx-1.9, cy+1.6), (cx+sx-2.2, cy-8.6), (cx+sx, cy-10.6), (cx+sx+2.2, cy-8.6), (cx+sx+1.9, cy+1.6)], True); c.mul(c.blur(c.shift(a, -1.2, .4), .7)*np.maximum(k1, k2), .5); c.solid(a, PL, L, 1.8)
# ---- sandik ve ayna ----
def slab(p, st, r=2, b=None): m = c.poly(p); c.solid(m, st, L, r, bump=b); return m
WD = [(0, "#120a06"), (.45, "#3a2414"), (.75, "#6c4826"), (1, "#a87c46")]; g = c.noise(.7, 9)*1.0
bx = c.poly([(6, 150), (52, 150), (52, 184), (6, 184)]); cast(bx, -6, 3, 2, .8); c.solid(bx, WD, L, 2, bump=g); c.fill(c.poly([(9, 156), (49, 156), (49, 181), (9, 181)]), "#120a08")
slab([(4, 147), (54, 147), (56, 151.4), (2, 151.4)], [(0, "#3a2414"), (.5, "#8c6438"), (1, "#d8ac6c")], 1.4, g)
dw = c.poly([(8, 168), (50, 168), (53, 180), (5, 180)]); c.mul(c.blur(c.shift(dw, 0, -2), 1.4)*.6, .3); c.solid(dw, WD, L, 1.6, bump=g); c.fill(c.poly([(10, 165), (48, 165), (50, 169), (8, 169)]), "#2a1810")
c.solid(c.poly(list(curve([(12, 168), (15, 163.4), (22, 165), (30, 162.4), (38, 165), (45, 163), (48, 168)]))), [(0, "#6a4a48"), (.5, "#b48c84"), (1, "#f0d4c4")], L, 2, bump=np.sin(c.X*1.2)*.3)
for x in (20, 38): c.solid(c.ellipse(x, 174.6, 1.4, 1.2), [(0, "#4a3414"), (.6, "#c09a48"), (1, "#fff0b0")], L, 1)
mr = c.ellipse(31, 134.6, 15.4, 11.4, -4); cast(mr*1, -2, 2, 1.4, .4); c.solid(c.poly([(27, 143), (35, 143), (38, 149), (24, 149)], True), WD, L, 2); c.solid(mr, WD, L, 2)
gl = c.ellipse(31, 134.6, 13.4, 9.5, -4); c.fill(gl, c.ramp((c.Y-125)/20, [(0, "#1c4c94"), (.6, "#5c96c8"), (1, "#d2e0cc")])); c.fill(c.blur(c.stroke([(22, 134, .6), (27, 129.4, 1.8), (34, 128, .8)]), .4)*gl, "#f4f8f0", .7)
for x, h, col in ((10, 7, "#b46a4a"), (15, 5, "#8ca88c"), (49.6, 6, "#c4a860")):
    m = many([c.ellipse(x, 146-.24*h, 1.7, .3*h), c.stroke([(x, 146-.4*h), (x, 146-h)], 1.2, False)]); c.solid(m, [(0, "#1c140e"), (.55, col), (1, "#fff4dc")], L, 1.4)
# ---- ortulu masa, at kafatasi, billur tas ----
GR = [(0, "#050a08"), (.45, "#15241c"), (.75, "#2e4a38"), (1, "#7c9470")]
tb = c.poly([(60, 163), (116, 163), (120, 172), (119, 199), (57, 199), (56, 172)]); cast(tb, -5, 2, 2, .7); c.solid(tb, GR, L, 3, bump=np.sin(c.X*.62+c.noise(8, 3)*5)*1.1*(c.Y > 171)); c.fill(c.poly([(60, 163), (116, 163), (120, 171.6), (56, 171.6)]), "#3c5a44", .6)
BN = [(0, "#3a2814"), (.35, "#8c6e44"), (.6, "#c8aa76"), (.85, "#efdcac"), (1, "#fffbe4")]
# uzun burun solda, goz cukuru, elmacik kemeri, cene ayri kemik
jw = c.poly([(64, 168.6), (70, 165.6), (80, 163.6), (90, 160), (95, 153), (100, 150.6), (103.4, 154), (102.6, 162), (97.4, 167.6), (88, 169), (76, 169.6), (68, 170.6)], True); cast(jw, -3, 1.6, 1.2, .8); c.solid(jw, BN, L, 3.4, bump=-B(97, 161, 3.4, 3.4, 1.6))
up = c.poly([(60.6, 163.4), (61, 159.6), (66, 156), (74, 151.6), (82, 146.4), (88, 142.6), (95, 141), (101, 143), (104.4, 147.6), (104, 152.6), (99, 155), (94, 155.4), (90, 158), (82, 160.6), (72, 163.4), (65, 165.6)], True); c.mul(c.blur(c.shift(up, 0, 1.8), .9)*jw*.8, .2)
c.solid(up, BN, L, 6, bump=c.noise(1.4)*.5+sum(B(x, y, 3.4, 1, .9, -30) for x, y in ((76, 153.6), (82, 150)))-B(78, 157.6, 8, 1.6, 1.4, -26)+B(92, 152.4, 7, 1.2, 1.4, -12))
c.fill(c.blur(c.ellipse(91.6, 147.6, 3.6, 3.2, -20), .3), "#1a0e06"); c.solid(c.stroke([(87.6, 146.4, .6), (90.4, 143.6, 1.2), (94.6, 144.6, .8)]), BN, L, .8); c.fill(c.blur(c.poly([(62.4, 160.4), (68, 156.8), (73.6, 154.4), (72, 157.4), (66.4, 160.8), (63, 162.4)], True), .3), "#22140a"); c.fill(c.blur(c.ellipse(99.6, 149.6, 1.8, 2.6, 20), .4), "#3a2410", .8)
def teeth(d):
    for x in np.linspace(66.6, 88, 12): y = 164.6-(x-66)*.27; d.rounded_rectangle([(x-.7)*SS, (y-.6)*SS, (x+.7)*SS, (y+1.7)*SS], 2, fill=255)
th = c._draw(teeth); c.mul(c.blur(c.shift(th, .3, .5), .3), .4); c.fill(th, "#e2cc98")
cr = [(108, 159), (112, 157), (116, 160), (115.4, 166), (110, 167.6), (107, 164)]; cm = c.poly(cr); cast(cm, -2, 1, .8, .6); c.fill(cm, "#a8bcb8"); m0 = (111.4, 162)
for i, k in enumerate(("#f8fcf4", "#dceae4", "#f4f4e4", "#7c9490", "#5c7470", "#b4ccc8")): c.fill(c.poly([cr[i], cr[(i+1) % 6], m0]), k)
# ---- kasa (kucuk metal kutu) ----
bx = c.poly([(252, 158), (268, 158), (268, 178), (252, 178)]); bs = c.poly([(268, 158), (274, 155), (274, 173.6), (268, 178)]); bt = c.poly([(252, 158), (258, 155), (274, 155), (268, 158)])
cast(np.maximum(bx, bs)*(c.Y > 170), -10, 2, 1.6, .8); c.solid(bx, [(0, "#1e1810"), (.5, "#5a4c30"), (1, "#a08a58")], L, 1.4, bump=c.noise(1.2)*.5); c.fill(bs, "#b89c62"); c.fill(bt, "#e4cc90"); c.fill(c.stroke([(254, 160.4), (266, 160.4), (266, 175.6), (254, 175.6), (254, 160.4)], .7, False), "#1c1408"); c.solid(c.ellipse(260, 168, 2.4, 2.4), [(0, "#2a2010"), (.6, "#b09450"), (1, "#fff0b8")], L, 1.4)
# ---- Gala ----
GX = 202
NV = [(0, "#060a18"), (.45, "#17223e"), (.75, "#32456c"), (1, "#7c90b0")]
CR = [(0, "#6c5a42"), (.35, "#b8a480"), (.6, "#e4d4ac"), (.85, "#fbf2d2"), (1, "#fffef2")]
T = lambda q: [(GX+u, v)+tuple(w) for u, v, *w in q]
sk = c.poly(T([(-10, 137), (10, 137), (15, 150), (20, 172), (24, 199), (-23, 199), (-19, 172), (-14.4, 150)])); cast(sk, -8, 0, 3, .5); c.solid(sk, NV, L, 9, bump=np.sin((c.X-GX)*(1.1-.006*(c.Y-137))*.8)*.9)
# sag (izleyenin solu) kol yanda
ra = c.stroke(T([(-13, 100, 7.4), (-16.6, 113, 6.4), (-17.6, 124, 5.4), (-16.4, 136, 4.2)])); c.solid(ra, SK, L, 3.4); c.solid(c.poly(T([(-18.4, 134.4), (-14.4, 134.4), (-13.4, 139), (-14, 143), (-18, 143), (-19, 139)]), True), SK, L, 2)
for q in ([(-17.8, 141.6), (-18, 146), (-17.4, 148.6)], [(-16.2, 142), (-16.2, 147), (-15.6, 149.6)], [(-14.8, 141.6), (-14.4, 146), (-14, 148.4)], [(-13.8, 137), (-12.2, 140.4), (-12.2, 143.4)]): m = c.stroke(T(q), 1.7); c.mul(c.blur(c.shift(m, -.6, .3), .3)*.4, .4); c.solid(m, SK, L, .8)
ts = c.poly(T([(-4.6, 92.6), (-10, 94.4), (-15.4, 97.6), (-17.6, 104), (-13.4, 107), (-12, 116), (-10.2, 126), (-10.4, 139), (10.4, 139), (10.2, 126), (12, 116), (13.2, 107), (17, 104), (15.4, 97.6), (10, 94.4), (4.6, 92.6)]), True); c.mul(c.blur(c.shift(ts, -1.4, .8), .8)*ra*.6, .3)
c.solid(ts, CR, L, 9, bump=B(GX-5.6, 111, 4.4, 5, 2.2)+B(GX+5.6, 111, 4.4, 5, 2.2)+np.sin((c.Y+(c.X-GX)*.5)*.8+c.noise(5)*5)*.28*(c.Y > 116)); c.solid(c.poly(T([(-10.8, 135.4), (10.8, 135.4), (11, 139.4), (-11, 139.4)])), NV, L, 1.6)
nk = c.poly(T([(-4, 84), (4, 84), (4, 90), (6.6, 94), (3.4, 98.4), (0, 99.6), (-3.4, 98.4), (-6.6, 94), (-4, 90)]), True); c.solid(nk, SK, L, 4); c.mul(np.exp(-((c.Y-88.6)/2)**2)*nk*.5, .55)
def beads(d):
    for t in np.linspace(-1, 1, 13): x, y = GX+t*5.4, 92.6+4.4*(1-t*t); d.ellipse([(x-.75)*SS, (y-.75)*SS, (x+.75)*SS, (y+.75)*SS], fill=255)
c.solid(c._draw(beads), [(0, "#4a0a08"), (.6, "#b0281c"), (1, "#ff9a7c")], L, .7)
# hasir sapka, sac, yuz
SF = [(0, "#8a5236"), (.35, "#bc7e58"), (.6, "#dca47c"), (.85, "#f2cda6"), (1, "#fde6ca")]
HT = [(0, "#5a3c14"), (.4, "#a87c34"), (.7, "#d8b05c"), (1, "#fbe6a4")]
ht = c.ellipse(GX, 72, 17.6, 13.6); c.solid(ht, HT, L, 3, bump=np.sin(np.hypot(c.X-GX, (c.Y-72)*1.3)*2.4)*.10)
hr = c.poly(T([(-9.4, 88), (-11.4, 80), (-10.6, 70), (-6, 63.6), (0, 62), (6, 63.6), (10.6, 70), (11.4, 80), (9.4, 88), (5, 86), (-5, 86)]), True); c.mul(c.blur(c.shift(hr, -1, 1), 1)*ht*.8, .3); c.solid(hr, [(0, "#120804"), (.5, "#3a2010"), (.8, "#6e4422"), (1, "#b07c44")], L, 5, bump=np.sin(np.arctan2(c.X-GX, 60-c.Y)*3+c.X*1.1+np.sin(c.Y*.8)*.8)*.35)
fc = c.poly(T([(-7.2, 73), (-6, 68), (0, 66), (6, 68), (7.2, 73), (7, 79), (5.2, 84.4), (2.2, 88), (0, 88.6), (-2.2, 88), (-5.2, 84.4), (-7, 79)]), True); c.mul(c.blur(c.shift(fc, 0, 1), .8)*nk*.35, .5)
c.solid(fc, SF, [.35, -.45, .8], 4.4, bump=B(GX, 80, 9, 12, 2.4)+B(GX+.2, 78.4, 1.2, 3.4, 1.1)+B(GX+.2, 80.6, 1.5, 1.1, .7)-B(GX-3.2, 75.8, 2.2, 1.2, .8)-B(GX+3.2, 75.8, 2.2, 1.2, .8)+B(GX-4, 81, 2, 1.8, .7)+B(GX+4, 81, 2, 1.8, .7)+B(GX, 86.6, 2, 1.4, .6))
for u in (-3.1, 3.1):
    c.fill(c.ellipse(GX+u, 75.9, 1.7, .85), "#f6eada"); c.fill(c.ellipse(GX+u+.1, 75.9, .85, .9), "#2a150a"); c.fill(c.stroke(T([(u-1.8, 75.8, .4), (u, 74.9, .7), (u+1.8, 75.7, .4)])), "#2a140a"); c.fill(c.stroke(T([(u-2, 73.1+.4*(u < 0), .4), (u, 72.5, .6), (u+2, 73.1+.4*(u > 0), .4)])), "#4a2812", .85)
c.fill(c.stroke(T([(-.9, 81.4, .5), (.2, 81.8, .6), (1.2, 81.4, .5)])), "#8a4a30", .7)
c.fill(c.poly(T([(-2.9, 82.9), (-1, 83), (0, 83.3), (1, 83), (2.9, 82.9), (1.6, 84.8), (0, 85.4), (-1.6, 84.8)]), True), "#b84c3c"); c.fill(c.poly(T([(-1.9, 83.4), (0, 83.7), (1.9, 83.4), (1, 84.3), (0, 84.5), (-1, 84.3)]), True), "#fdf4e4")
# alna dusen, yandan ayrilmis sac
c.solid(c.poly(T([(-7.8, 77), (-7.6, 70), (-4, 66), (1, 65.4), (5.6, 66.6), (7.8, 71), (7.9, 77), (6.4, 72.4), (2.4, 69), (-1.4, 69.4), (-5, 72)]), True), [(0, "#120804"), (.5, "#4a2814"), (.8, "#7a4c26"), (1, "#b88450")], L, 2.4, bump=np.sin(c.X*1.4+c.Y*.9)*.2)
# uzum uzatan kol
la = c.stroke(T([(13, 101, 7.4), (18.6, 110, 6.6), (24, 117.4, 6)])); c.mul(c.blur(c.shift(la, -1.4, 1), .8)*ts*.5, .4); c.solid(la, SK, L, 3.4); fr = c.stroke(T([(24, 117.6, 6), (27.6, 108, 5.4), (29.6, 98.6, 4)])); c.mul(c.blur(c.shift(fr, -1, .6), .7)*la*.5, .4); c.solid(fr, SK, L, 3)
c.solid(c.poly(T([(13, 95), (18, 100), (19, 106), (14, 108), (10, 105), (10, 97)]), True), CR, L, 4)
HX, HY = GX+33, 92
def grapes():
    r = np.random.default_rng(6); ps = []
    for i, k in enumerate((3, 4, 4, 4, 3, 3, 2, 1)):
        for j in range(k): ps.append((HX+5+(j-(k-1)/2)*3.3+r.normal(0, .3), HY+7+i*2.9+r.normal(0, .3)))
    sh0 = many([c.ellipse(x, y, 1.9, 2) for x, y in ps]); c.mul(c.blur(c.shift(sh0, -5, 3), 1.6)*wt*.6, .3); c.fill(sh0, "#140a18")
    z = np.zeros_like(c.X); lit = np.zeros_like(c.X)
    for x, y in ps: d = 1-((c.X-x)/1.9)**2-((c.Y-y)/2.0)**2; z = np.maximum(z, np.clip(d, 0, 1)); lit = np.maximum(lit, np.exp(-((c.X-x-.6)/.55)**2-((c.Y-y+.7)/.55)**2))
    c.fill(np.clip(z*1.6, 0, 1)*sh0, c.ramp(z, [(0, "#1a0c20"), (.5, "#3c2048"), (1, "#6a4478")])); c.fill(lit*sh0, "#d8c4e4", .9)
c.fill(c.stroke([(HX+3, HY-3, 1), (HX+5, HY+1, 1), (HX+5, HY+8, .9)]), "#5a3c1a"); grapes()
hd = c.poly([(HX-5, HY+7), (HX-5, HY+1), (HX-3, HY-3), (HX+2, HY-4), (HX+4, HY-1.6), (HX+2, HY+2), (HX-.6, HY+6.6)], True); c.solid(hd, SK, L, 2.6)
for p in ([(HX+1, HY-3), (HX+5, HY-3.4), (HX+7.4, HY-1)], [(HX+1.4, HY-1), (HX+5, HY-1), (HX+7, HY+1.2)], [(HX+.6, HY+1), (HX+4, HY+1.4), (HX+5.8, HY+3.2)], [(HX-3, HY-2), (HX, HY-6), (HX+3.6, HY-5.6)]): m = c.stroke(p, 1.9); c.mul(c.blur(c.shift(m, -.2, .7), .3)*.5, .3); c.solid(m, SK, L, .9)
c.save("suburb")
