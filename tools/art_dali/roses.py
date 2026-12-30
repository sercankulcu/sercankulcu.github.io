"""Woman with a Head of Roses (1935) uzerine: bas yerine guller, elbiseyi tutan eller, sirti donuk okuyan kadin, bos sandalye, uzun masa, hayvan basi kaya."""
import numpy as np
from kit import Canvas as _C, SS, curve
from scipy.ndimage import distance_transform_edt, gaussian_filter
class Canvas(_C):  # yalniz maskenin kapladigi pencerede calisir, hizlidir
    def box(s, m, pad=0):
        y = np.flatnonzero(m.any(1)); x = np.flatnonzero(m.any(0))
        if not len(y): return None
        return slice(max(y[0]-pad, 0), y[-1]+pad+1), slice(max(x[0]-pad, 0), x[-1]+pad+1)
    def ellipse(s, cx, cy, rx, ry, angle=0):
        o = np.zeros((s.H, s.W)); r = max(rx, ry)+1; q = slice(max(int((cy-r)*SS), 0), max(int((cy+r)*SS)+2, 0)), slice(max(int((cx-r)*SS), 0), max(int((cx+r)*SS)+2, 0))
        a = np.radians(angle); dx, dy = s.X[q]-cx, s.Y[q]-cy; u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        o[q] = np.clip((1-np.sqrt((u/rx)**2+(v/ry)**2))*min(rx, ry)*SS+.5, 0, 1); return o
    def blur(s, m, r):
        q = s.box(m, int(r*SS*4)+2); o = np.zeros_like(m)
        if q: o[q] = gaussian_filter(m[q], r*SS)
        return o
    def fill(s, m, color, alpha=1.0):
        if not isinstance(color, str): return _C.fill(s, m, color, alpha)
        q = s.box(m)
        if q: a = (m[q]*alpha)[..., None]; s.px[q] = s.px[q]*(1-a)+s.ramp(np.zeros(1), [(0, color), (1, color)])[0]*a
    def solid(s, m, stops, light=(-.6, -.7, .55), round=8, bump=None, alpha=1.0):
        q = s.box(m, int(round+6)*SS)
        if not q: return
        w = m[q]; t = np.clip(distance_transform_edt(w > .5)/SS/round, 0, 1)
        z = gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*round, SS*.6+round*.08*SS)
        if bump is not None: z = z+bump[q]
        a = (w*alpha)[..., None]; s.px[q] = s.px[q]*(1-a)+s.ramp(np.clip((s.light(z, light)*.5+.35)/.85, 0, 1), stops)*a
c = Canvas(228, 268, seed=5); L = np.array([-.60, -.50, .62]); L /= np.linalg.norm(L); H = 172
SKIN = [(0, "#4c2c25"), (.35, "#a3705a"), (.62, "#dba886"), (.84, "#f3d3b2"), (1, "#fff0d6")]
BROWN = [(0, "#26100b"), (.4, "#6e3018"), (.7, "#b05e2f"), (1, "#eeb274")]
BRASS = [(0, "#2a1a08"), (.4, "#80571c"), (.7, "#cd9a3e"), (1, "#ffeaa6")]
SEA = [(0, "#24443f"), (.3, "#5b8a7d"), (.58, "#a0c5b0"), (.8, "#d7e8d0"), (1, "#fbfff0")]
def fold(pts, h, r=.9):  # kumas kivrimi: yumusatilmis cizgi
    return c.blur(c.stroke(pts), r)*h
def limb(pts, stops=SKIN, r=3): c.solid(c.stroke(pts), stops, L, r)
def hand(x, y, ang, s, stops=SKIN, spread=.14, curl=.25, flip=1):
    """Bilekten (x, y) ang yonune uzanan el; tek maske, parmak aralari golgeli."""
    d = lambda a, r: (x+np.cos(a)*r*s, y+np.sin(a)*r*s); palm = c.ellipse(*d(ang, 2.6), 3.1*s, 2.2*s, np.degrees(ang)); m = palm; bn = 0
    for i in range(4):
        a = ang+(i-1.5)*spread; b0 = d(ang+(i-1.5)*.36, 4.6); q = [b0+(1.45*s,)]; px, py = b0
        for j, l in enumerate((2.5, 2.0, 1.5)):
            a2 = a+flip*curl*(j+.4); px += np.cos(a2)*l*s; py += np.sin(a2)*l*s; q.append((px, py, (1.3-.2*j)*s))
        f = c.stroke(q); m = np.maximum(m, f); bn = bn+c.blur(f, .3*s)*1.0*s
    px, py = d(ang-flip*.8, 1.8); a = ang-flip*.75
    t = c.stroke([(px, py, 1.8*s), (px+np.cos(a)*2.4*s, py+np.sin(a)*2.4*s, 1.6*s), (px+np.cos(a+flip*.3)*4.6*s, py+np.sin(a+flip*.3)*4.6*s, 1.1*s)])
    m = np.maximum(m, t); c.solid(m, stops, L, 2*s, bump=bn+c.blur(t, .3*s)*s)

# ---- aksam gogu, yildizsiz ----
c.vgrad(0, H, [(0, "#1b3048"), (.22, "#2f5a70"), (.46, "#5f9093"), (.68, "#a9bd9e"), (.86, "#e4d49a"), (1, "#f8e0a2")])
n = c.noise(3, 30); c.fill(np.clip((n-.6)*3, 0, 1)*(c.Y < H)*np.clip((c.Y-40)/70, 0, 1), "#f6d9a0", .4)
# ---- ova ve tahta doseme ----
c.vgrad(H-3, 200, [(0, "#d9c58c"), (.4, "#b59763"), (1, "#8d6a42")])
F = 187; fl = (c.Y >= F).astype(float); dep = np.clip((c.Y-F)/(268-F), 0, 1); vx, vy = 120, 152
u = (c.X-vx)/np.maximum(c.Y-vy, 1)*13; k = np.floor(u); tone = np.random.default_rng(8).random(200)[(k.astype(int)+100) % 200]
gr = c.noise(5, .35)
col = c.ramp(np.clip(tone*.35+gr*.4+.14+dep*.12, 0, 1), [(0, "#50311f"), (.4, "#8a5d38"), (.7, "#b98a56"), (1, "#e0bb82")]); c.fill(fl, col)
c.mul(fl*(np.abs(u-np.round(u)) < .018+.03*(1-dep)), .45); c.fill(((c.Y > F-1.2) & (c.Y < F+.5)).astype(float), "#e6c892", .8)
c.mul(fl*np.clip((c.X-120)/120, 0, 1), .75)
# ---- sagda hayvan basi kaya, tepesinde serviler ----
Q = lambda ps: [(226-(212-a[0])*1.38, 187-(186-a[1])*1.32)+tuple(a[2:]) for a in ps]
def cyp(d):
    for x, y, h in ((194, 128, 20), (199, 126, 30), (204.4, 125, 37), (210, 125, 31), (215, 126, 24), (220, 128, 17)):
        d.polygon([(v[0]*SS, v[1]*SS) for v in curve([(x, y-h), (x+1.7, y-h*.55), (x+2.5, y-h*.15), (x+1.6, y+5), (x-1.6, y+5), (x-2.5, y-h*.15), (x-1.7, y-h*.55)], True)], fill=255)
c.solid(c._draw(cyp), [(0, "#0f1f1d"), (.6, "#24403a"), (1, "#55785e")], L, 2, bump=c.noise(1.6, .6)*1.2)
lion = c.poly(Q([(180, 183), (177, 178), (172, 176), (170.5, 172), (174, 169.6), (170, 167.6), (168.6, 163), (172, 160.6), (177, 156), (179, 149), (185, 143), (190, 138), (196, 140), (204, 139), (213, 143), (217, 165), (216, 190), (196, 191), (184, 189)]), True)*(c.Y < F-.8)
mane = sum(fold(Q([(190+i*4, 143+i*1.4), (194+i*4, 158), (190+i*4, 180)]), 1.5, 1) for i in range(5))
X, Y = lambda x: 226-(212-x)*1.38, lambda y: 187-(186-y)*1.32
b = mane+c.noise(5, 3.4)*5+c.noise(1.6, 1.3)*1.1+c.bump(X(174), Y(163.5), 6, 3.6, 3.4)-c.bump(X(181), Y(156), 3, 2.2, 4)-c.bump(X(177), Y(171), 7, 2.4, 3.6)+c.bump(X(182), Y(150.6), 7, 2.6, 4)+c.bump(X(185), Y(164), 6, 7, 3)
c.solid(lion, [(0, "#3a2a22"), (.4, "#7d6248"), (.7, "#b99a70"), (1, "#ecd3a0")], L, 9, bump=b)
c.fill(c.blur(c.poly(Q([(178.6, 156.6), (181.4, 154.6), (184.4, 156), (181.4, 157.8)])), .3), "#170e0b", .95); c.fill(c.blur(c.ellipse(X(170), Y(162.8), 1.8, 1.3), .3), "#2a1a14", .8)
c.fill(c.blur(c.poly(Q([(172.4, 169.8), (178, 168.2), (184.5, 169.4), (182, 173.4), (176, 175.2), (173, 173.6)]), True), .4), "#2a1510", .9)
c.fill(c.blur(c.poly([(150, 186), (228, 185), (228, 189), (160, 189)]), 1)*(c.Y < F), "#4a3524", .5)

def ground(cx, cy, rx, ry, dx=8, a=.42): c.mul(c.blur(c.ellipse(cx+dx, cy+1.5, rx+dx*.6, ry), 1.6)*fl, a)
# ---- bos sandalye: ince pirinc bacaklar topuklu ayakkabiyla biter, arkaligi bir kol ----
def shoe(x, y, s, f=1):
    c.solid(c.poly([(x-2.2*f*s, y-5*s), (x+.8*f*s, y-5*s), (x+4*f*s, y-1.6*s), (x+6.4*f*s, y), (x+2.6*f*s, y+.2*s), (x-1.2*f*s, y-2.6*s), (x-1.8*f*s, y+.2*s), (x-2.6*f*s, y+.2*s)]), BRASS, L, 2*s)
for x, y in ((71, 226), (92, 229), (84, 214)): ground(x, y, 6, 1.5, 7, .4)
limb([(83, 188, 3), (85.4, 198, 2.2), (84, 209, 1.8)], BRASS, 1.6); shoe(84, 213.6, .8)
c.solid(c.stroke([(72, 188, 5), (67, 180, 4.6), (64, 168, 4.2), (65, 155, 3.8), (70, 147, 3)]), BRASS, L, 2.4); hand(70, 147, -.35, .8, BRASS, curl=.3)
limb([(73, 189, 3.8), (69, 201, 2.7), (71, 214, 2.1), (70.6, 221, 1.8)], BRASS, 1.6); shoe(71, 226, .9)
limb([(92, 190, 3.8), (95, 203, 2.7), (92, 216, 2.1), (92, 224, 1.8)], BRASS, 1.6); shoe(92, 229, .9)
seat = c.poly([(68, 187), (74, 184), (86, 184), (96, 187), (97, 190.6), (88, 193), (76, 193), (69, 191)], True); c.solid(seat, BRASS, L, 3)
# ---- soldaki kadin: sirti bize donuk, beline kadar acik, bir kagit okur ----
NAVY = [(0, "#07090f"), (.45, "#121a28"), (.75, "#223148"), (1, "#5d7286")]; RED = [(0, "#4a0a0c"), (.5, "#b81f22"), (1, "#ff8d6a")]
ground(36, 240, 22, 3.4, 12, .5)
c.solid(c.poly([(57, 113), (74, 108), (80, 128), (63, 134)]), [(0, "#a9a290"), (.6, "#ece4cc"), (1, "#fffdf0")], L, 1)
c.fill(np.maximum.reduce([c.stroke([(63+i*.9, 115.4+i*3.4, .6), (72+i*.9, 112.6+i*3.4, .6)], smooth=False) for i in range(5)]), "#6b5b55", .6)
limb([(22, 120, 6.6), (16, 132, 6), (15, 142, 5), (24, 143.4, 4.2), (34, 141, 4)], SKIN, 3)
bk = c.poly([(33, 108), (39, 107), (41, 112), (48, 115.4), (52.4, 119), (51, 128), (48, 139), (46, 148), (47, 158), (27, 158), (28, 148), (25, 139), (22, 129), (19.4, 121), (23, 116.4), (31, 113)], True)
bk = np.maximum(bk, c.stroke([(36.6, 117, 9), (38, 109, 7), (40, 103, 6.6)]))
sp = c.blur(c.stroke([(36.6, 117, .8), (37.4, 128, 1.8), (37, 142, 2), (37, 154, 2)]), .9)
b = -sp*1.5+c.bump(29.6, 125, 4.6, 6.4, 2.2, 12)+c.bump(44, 125, 4.6, 6.4, 2.2, -12)+c.bump(32, 146, 3.4, 7, 1.2)+c.bump(42, 146, 3.4, 7, 1.2)
c.solid(bk, SKIN, L, 8, bump=b)
limb([(50.4, 119.6, 6.8), (56, 132, 6), (59, 141, 5), (63.6, 135.6, 4), (66.4, 131.6, 3.2)], SKIN, 3); hand(66, 132, -1.0, .72, SKIN, curl=.3)
gown = c.poly([(27.4, 152), (37, 156), (46.4, 152), (50, 163), (51.4, 174), (49, 190), (48.6, 206), (52, 222), (60, 238), (50, 241), (36, 242), (22, 241), (12, 238), (20, 222), (23, 206), (23, 190), (21.6, 174), (23.6, 163)], True)
b = c.bump(30.6, 172, 6, 11, 3)+c.bump(43, 172, 6, 11, 3)
for x1, x2, x3, h in ((27, 27, 18, 1.8), (32, 32, 27, 1.8), (37, 37, 36, 2), (42, 42, 45, 1.8), (46, 45, 53, 1.6)): b = b+fold([(37+(x1-37)*.6, 182), (x2, 206), (x3, 240)], h, .9)
c.solid(gown, NAVY, L, 9, bump=b)
rs = np.random.default_rng(11)
def dots(d):
    for i in range(330):
        x, y, r = rs.uniform(10, 62)*SS, rs.uniform(156, 241)*SS, rs.uniform(1.1, 2.3); d.ellipse([x-r, y-r, x+r, y+r], fill=255)
dt = c._draw(dots)*gown; c.fill(dt, "#f0dca4", .85)
for q in ([(28, 156, 2.6), (24.6, 142, 2.6), (22.4, 128, 2.2), (24, 116.6, 1.8)], [(46, 156, 2.6), (48.6, 142, 2.6), (51, 128, 2.2), (47.6, 115.8, 1.8)]): c.solid(c.stroke(q), NAVY, L, 1.4)
c.solid(c.stroke([(26.8, 152.4, 4), (37, 156.4, 4.4), (46.8, 152.4, 4)]), RED, L, 2.2, bump=fold([(27, 153), (37, 157), (47, 153)], -.8, .3))
for q in ([(36.4, 157), (39.6, 158), (39, 168), (38, 178), (38.8, 187.4), (35.6, 185), (32.4, 187), (33.4, 176), (35.4, 166)], [(37.8, 158), (40.6, 157), (43.6, 167), (44, 178), (47, 195), (43.6, 193.4), (40.4, 196.4), (39.4, 182), (39.6, 168)]):
    m = c.poly(q); c.mul(c.blur(c.shift(m, 1.2, .8), .6)*gown, .45); c.solid(m, RED, L, 1.6, bump=fold([((q[0][0]+q[1][0])/2, 158), (q[5][0], q[5][1])], -.9, .5))
c.solid(c.ellipse(38.6, 156.6, 2.8, 2.4), RED, L, 1.8)
# bas: ense acik, saclar toplanmis, kagida dogru egik
c.solid(c.poly([(48, 97), (51.4, 100), (52, 104), (48.6, 109), (43, 110), (40, 104)], True), SKIN, L, 3)
hair = c.poly([(41, 86), (48, 87.6), (51.6, 93), (51, 99.6), (47, 102), (45.6, 106), (41, 108.4), (35.6, 106.4), (32, 100), (32.6, 92), (36, 87.6)], True)
HR = [(0, "#1a0d0a"), (.5, "#4f2b1c"), (1, "#b98250")]; d = np.hypot(c.X-35.6, c.Y-101)
c.solid(hair, HR, L, 7, bump=np.sin(d*2.3)*.22); c.mul(c.blur(c.ellipse(36, 103, 5.4, 4.8), .6), .4); c.solid(c.ellipse(35, 101.6, 4.8, 4.4, -20), HR, L, 4, bump=np.sin(np.hypot(c.X-34, c.Y-100)*3)*.2)
c.solid(c.ellipse(46.6, 101.4, 1.5, 2.2, 15), SKIN, L, 1.2)
# ---- sagda uzun alcak masa, ustunde yumurta ----
for x, y in ((166, 236), (214, 239), (175, 220), (210, 222)): ground(x, y, 6, 1.5, 7, .38)
for q in ([(176, 206, 3), (178, 211, 2), (175.6, 217, 1.6)], [(209, 207, 3), (212, 213, 2), (210, 219, 1.6)]): limb(q, BRASS, 1.5); shoe(q[-1][0], q[-1][1]+3.4, .7)
for q in ([(167, 209, 4.2), (163, 219, 2.9), (166, 231, 2.1)], [(212, 211, 4.2), (217, 222, 2.9), (213.6, 234, 2.1)]): limb(q, BRASS, 1.8); shoe(q[-1][0], q[-1][1]+5, .9)
top = c.poly([(160, 205), (166, 200.6), (182, 199), (202, 200), (217, 202), (222.6, 206), (218, 211), (204, 213), (184, 211), (166, 210.6)], True)
c.fill(c.shift(top, 0, 2.4), "#8f8a80"); c.solid(top, [(0, "#8d8b84"), (.5, "#dad4c4"), (1, "#fffdf2")], L, 1.5)
c.mul(c.blur(c.ellipse(195, 206.6, 9, 2.2), .8)*top, .45); c.solid(c.ellipse(189, 196.6, 7, 9.4, 6), [(0, "#6a5c50"), (.45, "#c4b49a"), (.75, "#f2e8d2"), (1, "#ffffff")], L, 8)

# ---- gul basli kadin ----
X0 = 124
P = lambda q: [(X0+a[0],)+tuple(a[1:]) for a in q]
ground(X0+2, 247, 24, 4, 14, .5)
dress = c.poly(P([(-9, 77), (-3, 81), (4, 81), (11, 77), (14, 85), (13, 95), (10, 106), (8.5, 114), (12, 126), (17, 140), (17, 156), (14, 175), (11, 195), (13, 215), (20, 234), (30, 246), (14, 250), (-4, 249), (-20, 250), (-17, 236), (-12, 215), (-11, 195), (-14, 175), (-16.5, 156), (-15, 140), (-10, 126), (-7.5, 114), (-10, 105), (-13, 95), (-13, 85)]), True)
b = c.bump(X0-6, 92, 5.5, 6, 2.8)+c.bump(X0+6, 92, 5.5, 6, 2.8)+c.bump(X0-6, 160, 7, 34, 3.4)+c.bump(X0+8, 158, 6, 30, 2)+c.bump(X0-3, 194, 6, 9, 1.8)
for x0, x1, x2, x3, h in ((-9, -8, -10, -15, 2), (-4, -1, -5, -8, 1.8), (2, 5, 1, -1, 2.2), (6, 8, 5, 7, 2), (10, 12, 8, 15, 2), (12, 14, 10, 23, 1.6)):
    b = b+fold(P([(x0*.55, 122), (x1, 150), (x2, 200), (x3, 246)]), h, .8)
for y in (128, 134, 141): b = b+fold(P([(-12, y+3), (0, y-3), (13, y+4)]), 1.2, .7)
for x in (-8, -3, 3, 8): b = b+fold(P([(x*1.1, 82), (x*.6, 96), (x*.4, 110)]), 1.1, .6)
# sag kol geride: bel uzerinde
limb(P([(12, 81, 7), (20, 96, 6.4), (24, 108, 5.4)]), SKIN, 3)
limb(P([(-1, 80, 9), (0, 70, 7.4), (0, 60, 7)]), SKIN, 3.4)
c.solid(c.poly(P([(-11, 78), (-4, 74), (5, 74), (13, 78), (10, 85), (0, 87), (-9, 85)]), True), SKIN, L, 5)
c.solid(dress, SEA, L, 10, bump=b)
c.fill(c.blur(c.poly(P([(-9, 145), (-2, 143), (-3, 190), (-8, 200), (-10, 180)]), True), 1.6)*dress, "#e6b596", .32)
c.fill(c.blur(c.poly(P([(4, 146), (12, 146), (9, 190), (5, 200), (2, 180)]), True), 1.6)*dress, "#c98f74", .25)
limb(P([(24, 108, 5.4), (18, 114, 4.4), (12, 119, 3.4)]), SKIN, 2.4); hand(X0+12, 119, 2.6, .8, SKIN, flip=-1)
# kirmizi kemer
c.solid(c.stroke(P([(-7.6, 113, 3), (0, 115.4, 3.2), (8.4, 113, 3)]))*dress, [(0, "#4a0a0c"), (.5, "#b81f22"), (1, "#ff8d6a")], L, 1.5)
# asagi uzanan kol
limb(P([(-12, 82, 7.4), (-19, 100, 6.6), (-25, 117, 5.2), (-34, 131, 3.8), (-37, 135, 3.2)]), SKIN, 3.2); hand(X0-37, 135, 2.25, .9, SKIN, curl=.12)
# elbisenin elleri: beli ve kolu kavrar
sl = c.stroke(P([(15.5, 162, 1), (17.5, 150, 5.5), (16, 139, 5), (12, 131, 4)]))
c.solid(sl, SEA, L, 2.4); c.solid(sl*np.clip((146-c.Y)/9, 0, 1), BROWN, L, 2.4); hand(X0+12, 131, 3.55, 1.25, BROWN, spread=.18, curl=.14)
s2 = c.stroke(P([(-7, 106, 2), (-7.5, 101, 4.4), (-10, 97.4, 3.8)])); c.solid(s2, SEA, L, 2); c.solid(s2*np.clip((102-c.Y)/4, 0, 1), BROWN, L, 2)
hand(X0-10, 97, 3.35, 1.05, BROWN, spread=.2, curl=-.22, flip=1)
# ---- gullerden bas ----
def rose(x, y, r, cols, seed):
    """Dista genis, acik taclar; ice dogru birbirine sarilan kivrimlar."""
    g = np.random.default_rng(seed); dk, md, lt = cols; st = [(0, dk), (.5, md), (1, lt)]; tilt = g.uniform(-.25, .25)
    c.mul(c.blur(c.ellipse(x+.6, y+1.1, r*1.12, r*1.08), .7), .5)
    def petal(a, d, w, h):
        px, py = x+np.cos(a)*d, y+np.sin(a)*d*.94; m = c.ellipse(px, py, w, h, np.degrees(a)+90)
        c.mul(c.blur(c.shift(m, -np.cos(a)*.5, -np.sin(a)*.5+.25), .35), .62)
        c.solid(m, st, (-.55-np.cos(a)*.35, -.6-np.sin(a)*.35, .5), h*.8, bump=-c.bump(x+np.cos(a)*d*.75, y+np.sin(a)*d*.75, w*.7, h*.6, h*.7, np.degrees(a)+90))
    a0 = g.uniform(0, 6)
    for i in range(6): petal(a0+i*1.047+g.uniform(-.2, .2), r*.58, r*g.uniform(.58, .7), r*g.uniform(.44, .56))
    for i in range(5): petal(a0+.5+i*1.256+g.uniform(-.2, .2), r*.36, r*g.uniform(.48, .56), r*.38)
    for i in range(3): petal(a0+i*2.09, r*.17, r*.36, r*.26)
    sp = [(x+np.cos(q*1.1+a0)*r*.045*q, y+np.sin(q*1.1+a0)*r*.045*q, .55) for q in range(7)]; c.fill(c.stroke(sp), dk, .85)
PK = ("#6d1c33", "#d56a80", "#ffd0cc"); RD = ("#48060f", "#b3202b", "#f58568"); WH = ("#8b7a72", "#ead9c6", "#fffdf2"); YL = ("#8a5316", "#e6ad4e", "#fff0b0"); OR = ("#7a2a10", "#e07a42", "#ffd49a")
LEAF = [(0, "#10241a"), (.5, "#3c6a3e"), (1, "#b0cf84")]
for x, y, a in ((-24, 53, 160), (-20, 35, 205), (6, 17, 280), (21, 34, 325), (25, 55, 15), (-14, 70, 130), (17, 70, 50)):
    c.solid(c.ellipse(X0+x, y, 6, 2.6, a), LEAF, L, 2, bump=fold([(X0+x-np.cos(np.radians(a))*5, y-np.sin(np.radians(a))*5), (X0+x+np.cos(np.radians(a))*5, y+np.sin(np.radians(a))*5)], -1, .3))
c.mul(c.blur(c.ellipse(X0+2, 68, 12, 6), 2), .55)
c.fill(c.ellipse(X0, 45, 19, 22), "#24301f")
for i, (x, y, r, k) in enumerate(((-1, 32, 5.4, OR), (-15, 60, 7.4, RD), (15, 61, 7.4, PK), (0, 66, 6.6, YL), (-19, 45, 7.4, OR), (19, 46, 7.6, RD), (-13, 29, 7.6, PK), (12, 28, 7.6, YL), (-1, 23, 6.4, RD), (-5, 56, 8.4, PK), (9, 53, 8.2, WH), (-9, 41, 9.4, WH), (8, 38, 8.4, PK), (0.5, 47.5, 5.4, RD))): rose(X0+x, y, r, k, i)
c.mul(np.clip((c.Y-244)/40, 0, 1), .7)
c.save("roses")
