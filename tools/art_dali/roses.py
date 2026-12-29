"""Woman with a Head of Roses (1935) uzerine: bas yerine guller, elbiseyi tutan eller, yeni mobilyalar, safak oncesi gok."""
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
c = Canvas(206, 268, seed=5); L = np.array([-.60, -.50, .62]); L /= np.linalg.norm(L); H = 172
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

# ---- safak oncesi gok, yildizlar ----
c.vgrad(0, H, [(0, "#16283f"), (.22, "#27506a"), (.46, "#5b8d92"), (.68, "#a9bd9e"), (.86, "#e4d79a"), (1, "#f8e5a6")])
n = c.noise(3, 30); c.fill(np.clip((n-.6)*3, 0, 1)*(c.Y < H)*np.clip((c.Y-40)/70, 0, 1), "#f6d9a0", .4)
rs = np.random.default_rng(3)
def stars(d):
    for i in range(46):
        x, y = rs.uniform(4, 202)*SS, rs.uniform(4, 82)*SS; r = rs.uniform(1.2, 2.5); d.ellipse([x-r, y-r, x+r, y+r], fill=255)
c.fill(c._draw(stars)*np.clip(1.15-c.Y/85, 0, 1), "#fff6d8")
# ---- uzakta serviler ve kayalar: Bocklin adasi ----
isl = c.poly([(56+a*.98, H-(H-b)*1.15) for a, b in [(6, H), (9, 158), (13, 152), (20, 150), (25, 156), (28, 163), (33, 164), (36, 154), (42, 148), (50, 150), (54, 158), (60, 164), (66, H)]])
c.fill(isl, c.ramp(np.clip(c.light(c.noise(3, 1.6)*7, (-.7, -.5, .5))*.8+.1, 0, 1), [(0, "#4b4a45"), (.6, "#a08a68"), (1, "#e9d2a0")]))
def cyp(d):
    for x, y, h in ((80, 166, 18), (83.4, 166, 25), (87, 166, 29), (90.4, 166, 22), (93, 166, 15)):
        d.polygon([(v[0]*SS, v[1]*SS) for v in curve([(x, y-h), (x+1.5, y-h*.5), (x+1.7, y), (x-1.7, y), (x-1.5, y-h*.5)], True)], fill=255)
c.fill(c._draw(cyp), "#1c2f2b")
# ---- ova ve tahta doseme ----
c.vgrad(H-3, 200, [(0, "#d9c58c"), (.4, "#b59763"), (1, "#8d6a42")])
F = 187; fl = (c.Y >= F).astype(float); dep = np.clip((c.Y-F)/(268-F), 0, 1); vx, vy = 128, 152
u = (c.X-vx)/np.maximum(c.Y-vy, 1)*13; k = np.floor(u); tone = np.random.default_rng(8).random(200)[(k.astype(int)+100) % 200]
gr = c.noise(5, .35)
col = c.ramp(np.clip(tone*.35+gr*.4+.14+dep*.12, 0, 1), [(0, "#50311f"), (.4, "#8a5d38"), (.7, "#b98a56"), (1, "#e0bb82")]); c.fill(fl, col)
c.mul(fl*(np.abs(u-np.round(u)) < .018+.03*(1-dep)), .45); c.fill(((c.Y > F-1.2) & (c.Y < F+.5)).astype(float), "#e6c892", .8)
c.mul(fl*np.clip((c.X-120)/120, 0, 1), .75)
# ---- sagda aslan basi kaya ve kucuk adam ----
lion = c.poly([(180, 183), (177, 178), (172, 176), (170.5, 172), (174, 169.6), (170, 167.6), (168.6, 163), (172, 160.6), (177, 156), (179, 149), (185, 143), (190, 136), (194, 141), (202, 140), (212, 146), (212, 183)], True)
mane = sum(fold([(189+i*3.2, 143+i*1.6), (193+i*3.4, 158), (189+i*3.6, 180)], 1.5, .7) for i in range(6))
b = mane+c.noise(2.4, 1.6)*2+c.bump(174, 163.5, 4, 2.6, 2.6)-c.bump(181, 156, 2.2, 1.6, 3)-c.bump(177, 171, 5, 1.8, 3)+c.bump(182, 150, 5, 2.4, 2)+c.bump(184, 164, 4, 5, 2)
c.solid(lion, [(0, "#3a2a22"), (.4, "#7d6248"), (.7, "#bd9c70"), (1, "#f2d9a4")], L, 7, bump=b)
c.fill(c.poly([(178.6, 156.4), (181.4, 154.6), (184.4, 156.4), (181.4, 157.6)]), "#1f1410", .9); c.fill(c.ellipse(169.8, 162.6, 1.3, 1), "#2a1a14", .85)
c.fill(c.poly([(172.4, 169.6), (178, 167.6), (184.5, 169.4), (182, 174), (176, 176), (173, 174)], True), "#2a1210", .95)
c.fill(c._draw(lambda d: [d.polygon([(x*SS, 167.8*SS), ((x+1.5)*SS, 167.8*SS), ((x+.7)*SS, (167.8+h)*SS)], fill=255) for x, h in ((173.6, 4), (176.4, 2.4), (178.8, 2.4), (181, 2.4))]), "#f0dcb0")
man = np.maximum.reduce([c.stroke([(155, 184, 1.3), (155.6, 177, 1.8)], smooth=False), c.stroke([(158, 184, 1.3), (156.6, 177, 1.8)], smooth=False), c.stroke([(156, 177.5, 3), (156.2, 171.5, 3.2)], smooth=False), c.stroke([(157, 172, 1.2), (161, 173.4, 1)], smooth=False), c.ellipse(156.8, 168.2, 1.3, 1.6)])
c.fill(c.stroke([(156, 184, 1.4), (166, 185.2, 1.2)], smooth=False), "#4a3524", .6); c.fill(man, "#2a2430")

def ground(cx, cy, rx, ry, dx=8, a=.42): c.mul(c.blur(c.ellipse(cx+dx, cy+1.5, rx+dx*.6, ry), 1.6)*fl, a)
# ---- sandalye: ince pirinc bacaklar topuklu ayakkabiyla biter, arkaligi bir kol ----
def shoe(x, y, s, f=1):
    c.solid(c.poly([(x-2.2*f*s, y-5*s), (x+.8*f*s, y-5*s), (x+4*f*s, y-1.6*s), (x+6.4*f*s, y), (x+2.6*f*s, y+.2*s), (x-1.2*f*s, y-2.6*s), (x-1.8*f*s, y+.2*s), (x-2.6*f*s, y+.2*s)]), BRASS, L, 2*s)
for x, y in ((17, 226), (46, 232), (33, 215)): ground(x, y, 6, 1.6, 7, .4)
limb([(35, 193, 3.4), (37, 203, 2.4), (33, 211, 2.2)], BRASS, 1.6); shoe(33, 215, .8)
limb([(24, 196, 3.8), (18, 208, 2.6), (19, 219, 2.2), (17, 222, 2)], BRASS, 1.6); shoe(17, 226.5, .9)
arm = c.stroke([(24, 196, 5), (17, 190, 5), (13, 178, 4.6), (12, 162, 4.2), (17, 149, 3.8), (25, 143, 3)]); c.solid(arm, BRASS, L, 2.4); hand(25, 143, .15, .95, BRASS, curl=.35)
# ---- oturan kadin: turuncu mavi dar elbise, elindeki kagida egilir ----
ORA = [(0, "#4b1410"), (.35, "#ad3b1e"), (.62, "#e57a36"), (.84, "#fbb868"), (1, "#ffe9b4")]
back = c.poly([(27, 194), (24, 180), (25, 166), (29, 154), (36, 147), (43, 148), (47, 155), (45, 166), (43, 176), (44, 188), (40, 196)], True)
thigh = c.poly([(26, 186), (36, 181), (50, 183), (62, 187), (68, 191), (67, 197), (58, 199), (40, 201), (28, 199)], True)
shin = c.stroke([(64, 192, 10), (64, 206, 7.6), (60, 222, 5), (58, 232, 3.6)])
limb([(46, 198, 3.8), (49, 210, 2.6), (46, 222, 2.2), (46, 228, 2)], BRASS, 1.6); shoe(46, 232.5, .9)
seat = c.poly([(18, 193), (30, 190), (52, 193), (58, 197), (50, 201), (28, 201), (19, 198)], True); c.solid(seat, BRASS, L, 3)
ground(60, 238, 10, 2, 8); c.solid(shin, SKIN, L, 4); c.solid(c.poly([(56, 230), (60.5, 230), (66, 236), (71, 239.6), (63, 240), (58, 236), (57.4, 240), (56, 240)]), [(0, "#1c1220"), (.6, "#4d2f55"), (1, "#c79bc0")], L, 2)
f = fold([(30, 192), (42, 190), (58, 190)], 2)+fold([(34, 197), (48, 195), (62, 195)], 2)
c.solid(thigh, ORA, L, 7, bump=f); c.solid(back, ORA, L, 7, bump=fold([(30, 178), (36, 172), (43, 168)], 1.8)+fold([(29, 186), (36, 181), (43, 178)], 1.8)+c.bump(43, 158, 5, 5, 2))
c.solid(c.stroke([(25, 183, 2.6), (34, 183.4, 2.8), (43, 180, 2.6)])*np.maximum(back, thigh), [(0, "#17304c"), (.5, "#2f6f9d"), (1, "#a8dcf0")], L, 1.6)
skirt = c.poly([(56, 187), (69, 189), (71, 203), (69, 213), (60, 212), (57, 200)], True); c.solid(skirt, ORA, L, 5, bump=fold([(62, 190), (63, 202), (61, 212)], 1.8)+fold([(67, 192), (68, 203), (67, 212)], 1.8))
limb([(41, 151, 5.6), (44, 146, 5), (47, 142, 5)], SKIN, 2.4)
head = c.poly([(43, 139), (45, 131), (52, 127), (59, 129), (61.5, 134), (61, 138), (63, 141.5), (60.6, 142.6), (60.5, 146), (57, 148.6), (51, 147), (46, 145)], True)
c.solid(head, SKIN, L, 6, bump=c.bump(56, 143, 3, 3, 1)-c.bump(58, 137, 2, 1.3, 1.2))
hair = c.poly([(60, 131), (57, 125), (49, 123), (41, 127), (38, 135), (40, 143), (45, 146), (49, 142), (50, 136), (55, 134)], True)
c.solid(hair, [(0, "#20110c"), (.5, "#5d3420"), (1, "#c08a54")], L, 5, bump=np.sin((c.X*.7+c.Y)*2.1)*.25)
c.fill(c.stroke([(56.4, 137.6, .4), (58, 138.3, .8), (59.8, 137.6, .4)]), "#3a1c14", .9); c.fill(c.stroke([(58, 145, .5), (60, 144.6, .8)]), "#a83a34", .9)
c.solid(c.poly([(55, 166), (73, 158), (83, 175), (64, 184)]), [(0, "#a9a290"), (.6, "#ece4cc"), (1, "#fffdf0")], L, 1)
c.fill(np.maximum.reduce([c.stroke([(68, 166, .5), (69, 170, .6), (72, 176, .5)]), c.stroke([(66, 168, .5), (69, 170, .5), (71, 165, .5)]), c.stroke([(71, 164, .7), (71.4, 163, .7)])]), "#5a4b4a", .8)
limb([(40, 156, 6.6), (45, 170, 5.6), (54, 176, 4.2), (60, 176, 3.4)], SKIN, 2.6); hand(60, 176, -.1, .85, SKIN)
# ---- alcak sehpa: tek yumurta, ince bacaklar ----
for x, y in ((92, 238), (76, 250), (110, 252)): ground(x-6, y+2, 5, 1.5, 6, .35)

# ---- gul basli kadin ----
X0 = 134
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
for i, (x, y, r, k) in enumerate(((-15, 60, 7.4, RD), (15, 61, 7.4, PK), (0, 66, 6.6, YL), (-19, 45, 7.4, OR), (19, 46, 7.6, RD), (-13, 29, 7.6, PK), (12, 28, 7.6, YL), (-1, 23, 6.4, RD), (-5, 56, 8.4, PK), (9, 53, 8.2, WH), (-9, 41, 9.4, WH), (8, 38, 8.4, PK), (0.5, 47.5, 5.4, RD))): rose(X0+x, y, r, k, i)
# ---- on sehpa ve yumurta ----
limb([(97, 228, 3.4), (95, 236, 2.4), (96, 239, 2)], BRASS, 1.6); shoe(96, 242.5, .7)
for q, sx in (([(81, 228, 4), (77, 238, 2.8), (75, 245, 2.2)], 75), ([(103, 230, 4), (108, 240, 2.8), (108, 247, 2.2)], 108)): limb(q, BRASS, 1.8); shoe(sx, q[-1][1]+5, .85, 1)
top = c.poly([(73, 226), (80, 220), (96, 218), (110, 221), (114, 227), (106, 232), (90, 234), (78, 231)], True)
c.fill(c.shift(top, 0, 2.4), "#8f8a80"); c.solid(top, [(0, "#8d8b84"), (.5, "#dad4c4"), (1, "#fffdf2")], L, 1.5)
c.mul(c.blur(c.ellipse(98, 225.5, 8, 2.4), .8)*top, .45); c.solid(c.ellipse(93, 217, 6, 8.4, 6), [(0, "#6a5c50"), (.45, "#c4b49a"), (.75, "#f2e8d2"), (1, "#ffffff")], L, 7)
c.mul(np.clip((c.Y-244)/40, 0, 1), .7)
c.save("roses")
