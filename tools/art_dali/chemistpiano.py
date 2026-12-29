"""A Chemist Lifting with Extreme Precaution the Cuticle of a Grand Piano (1936) uzerine: yumusak piyanonun derisi, Wagner, gazete okuyan adam."""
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
    def bump(s, cx, cy, rx, ry, h, angle=0):
        o = np.zeros((s.H, s.W)); r = max(rx, ry)*2.8; q = slice(max(int((cy-r)*SS), 0), max(int((cy+r)*SS), 0)), slice(max(int((cx-r)*SS), 0), max(int((cx+r)*SS), 0))
        a = np.radians(angle); dx, dy = s.X[q]-cx, s.Y[q]-cy; u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        o[q] = h*np.exp(-(u/rx)**2-(v/ry)**2); return o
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
c = Canvas(288, 204, seed=21); L = np.array([-.58, -.58, .57]); L /= np.linalg.norm(L); H = 88
def line(pts, h, r=.8): return c.blur(c.stroke(pts), r)*h
GR = [(0, "#1b1714"), (.35, "#4b4037"), (.6, "#857462"), (.82, "#bfab8d"), (1, "#eee0bd")]
ASH = [(0, "#2c2724"), (.35, "#6d6259"), (.62, "#a99c8b"), (.84, "#d8ccb4"), (1, "#f7efd8")]
FL = [(0, "#3a211a"), (.4, "#8c5f48"), (.65, "#c99b77"), (.85, "#ecd0a6"), (1, "#f4dcb4")]
DK = [(0, "#0e0d10"), (.4, "#2b2a2e"), (.7, "#57534f"), (1, "#a49a88")]
# ---- gok: gri kahve bulutlar, sagda degil solda acilan mavi ----
c.vgrad(0, H, [(0, "#6b665e"), (.4, "#938a78"), (.75, "#bdb092"), (1, "#dccb9e")])
n = c.noise(12, 30)*.6+c.noise(5, 13)*.3+c.noise(2, 5)*.14; cv = np.clip(c.light(c.blur(n, 1.2)*34, (-.5, -.8, .45))*.8+.12, 0, 1)
c.fill(((c.Y < H))*np.clip((n-.40)*6, 0, 1)*np.clip((H-c.Y)/34, 0, 1), c.ramp(cv, [(0, "#4a4744"), (.4, "#7c756a"), (.7, "#b9ac90"), (1, "#efe2bd")]), .9)
hole = np.clip((c.bump(50, 20, 34, 13, 1.25, 8)-(n-.5)*2.6-.55)*4, 0, 1)
hole = hole*(c.X < 100)*(c.Y < 50); c.fill(c.blur(hole, .5), c.ramp((c.Y-4)/32, [(0, "#1f69a8"), (1, "#7fbbd6")]))
# ---- ufuk: kayaliklar, deniz seridi, kumsal ----
c.fill(((c.Y > H-2) & (c.Y < H+2)).astype(float), "#a9a288")
far = c.poly([(120, 90), (132, 84), (146, 85), (156, 78), (168, 76), (178, 80), (190, 74), (206, 70), (220, 73), (236, 66), (256, 62), (274, 66), (288, 60), (288, 94), (120, 94)])
v = np.clip(c.light(c.noise(7, 6)*24+c.noise(2.4, 2.6)*4, (-.7, -.5, .5))*.8+.14, 0, 1); c.fill(far, c.ramp(v, [(0, "#5a5148"), (.5, "#94846c"), (1, "#d9c79c")]))
c.vgrad(H+1, 204, [(0, "#c9b78e"), (.12, "#ab9a78"), (.4, "#857560"), (.75, "#5d5145"), (1, "#3a322b")])
GY = (c.Y > H+1).astype(float); g = c.noise(1, 6); c.px *= 1+((g-.5)*.26*GY)[..., None]
c.fill(GY*np.clip((c.noise(2.5, 22)-.56)*4, 0, 1), "#d9c8a0", .32); c.fill(GY*np.clip((c.noise(3, 18)-.58)*4, 0, 1), "#4b4038", .35)
def rock(pts, s, r=6):
    m = c.poly(pts, True); x0 = min(p[0] for p in pts); y1 = max(p[1] for p in pts); w = max(p[0] for p in pts)-x0
    c.mul(c.blur(c.poly([(x0+2, y1-3), (x0+w, y1-5), (x0+w*1.5, y1+1), (x0+w*.7, y1+2.6)]), 1)*GY, .45)
    c.solid(m, GR, L, r, bump=-np.abs(c.noise(6*s, 7*s)-.5)*24*s+c.noise(2.6*s, 3.4*s)*2*s)
rock([(150, 98), (158, 93), (170, 94), (176, 99), (166, 102), (154, 102)], .6, 4); rock([(2, 112), (8, 104), (18, 103), (25, 109), (20, 115), (6, 116)], .8, 5)
def shadow(x, y, ln, w=4, a=.45): c.mul(c.blur(c.stroke([(x, y, w), (x+ln*.5, y+ln*.07, w*.9), (x+ln, y+ln*.16, w*.5)], smooth=False), .8)*GY, a)

# ---- uzakta beyazli kadin, daha uzakta bir kisi ----
shadow(62, 103, 12, 2); c.solid(c.poly([(60.6, 92.4), (63.6, 92.4), (64.2, 96), (66.4, 103.6), (58.6, 103.6), (60.4, 96)], True), [(0, "#8b8274"), (.5, "#e6dcc4"), (1, "#ffffff")], L, 2); c.fill(c.ellipse(62.1, 90.2, 1.5, 1.8), "#7a5a46")
c.fill(np.maximum(c.stroke([(108, 95.5, 1.5), (108, 90.8, 2)], smooth=False), c.ellipse(108, 88.6, 1, 1.2)), "#39332f"); shadow(108, 95.6, 7, 1.2)

# ---- Wagner: oturur, bere ve ev cubbesi, arkasinda sari isik ----
wx, wy = 122, 136
glow = np.exp(-((c.X-wx)/20)**2-((c.Y-(wy-22))/25)**2); c.fill(np.clip(glow*1.15, 0, 1), c.ramp(glow, [(0, "#c9a03c"), (.5, "#f0c93c"), (1, "#fff29a")]), .93)
shadow(wx+4, wy+1, 26, 9)
W = lambda q: [(wx+p[0], wy+p[1])+tuple(p[2:]) for p in q]
rock(W([(-12, 0), (-13, -9), (-6, -13), (8, -13), (14, -8), (14, 1), (0, 3)]), .7, 5)
RB = [(0, "#1f1013"), (.4, "#54292c"), (.7, "#8d5145"), (1, "#d6a27a")]
robe = c.poly(W([(-8, -31), (0, -34), (8, -31), (12, -22), (12, -13), (14, -9), (13, 1), (9, 3), (-9, 3), (-13, 1), (-14, -9), (-11, -14), (-12, -22)]), True)
c.solid(robe, RB, L, 7, bump=line(W([(-6, -28), (-7, -14), (-10, 2)]), 1.8)+line(W([(6, -28), (6, -14), (9, 2)]), 1.8)+line(W([(-3, -9), (-3, 2)]), 1.6)+line(W([(3, -9), (3, 2)]), 1.6)+c.bump(wx-6, wy-10, 5, 3.4, 2.4)+c.bump(wx+6, wy-10, 5, 3.4, 2.4))
c.fill(c.poly(W([(-3, -32), (3, -32), (1.4, -19), (-1.4, -19)])), "#d8cdb0"); c.solid(c.stroke(W([(-3.6, -32, 2.6), (-2.2, -20, 2)])), [(0, "#4a3a2a"), (1, "#e8cf9c")], L, 1.3); c.solid(c.stroke(W([(3.6, -32, 2.6), (2.2, -20, 2)])), [(0, "#4a3a2a"), (1, "#e8cf9c")], L, 1.3)
for s in (-1, 1): c.solid(c.stroke(W([(8.6*s, -29, 5), (12*s, -20, 5.4), (7*s, -13.4, 4.4)])), RB, L, 2.4); c.solid(c.ellipse(*W([(4.4*s, -12.6)])[0], 2.5, 1.7), FL, L, 1.6)
hd = c.poly(W([(-4.4, -42), (-3.8, -46), (0, -48), (4, -46), (4.6, -42), (3.6, -38), (1.6, -34.4), (-1.6, -34.4), (-3.6, -38)]), True)
c.solid(hd, FL, L, 4.4, bump=c.bump(wx-.3, wy-40.4, 1, 2.4, 1.6)+c.bump(wx, wy-36, 1.6, 1.2, 1)); c.fill(c.stroke(W([(-4.8, -41, 1.8), (-4.4, -37, 1.6), (-2, -34.4, .8)])), "#8a8177", .9); c.fill(c.stroke(W([(4.8, -41, 1.8), (4.4, -37, 1.6), (2, -34.4, .8)])), "#5d564f", .9)
for s in (-1.7, 1.6): c.fill(c.stroke(W([(s-.9, -42, .6), (s+.8, -42, .6)])), "#2c1a14")
c.fill(c.stroke(W([(-1.2, -37.2, .5), (1.2, -37.2, .5)])), "#7c3a2c")
c.solid(c.poly(W([(-6.6, -45), (-6.4, -49), (-1, -52), (6, -51), (8.4, -47), (5, -44.6), (0, -45.6)]), True), [(0, "#120f16"), (.5, "#37303f"), (1, "#8d7d8a")], L, 2.6)

# ---- cocuk, cemberi ve cubugu ----
bx, by = 88, 139; B = lambda q: [(bx+p[0], by+p[1])+tuple(p[2:]) for p in q]
shadow(bx, by, 16, 4); shadow(bx-14, by+1, 12, 1.2)
r1 = np.clip(1-abs(np.hypot((c.X-(bx-14))/.86, c.Y-(by-9))-9.4)*2.2+.6, 0, 1); c.solid(r1, [(0, "#3a2414"), (.5, "#a2733c"), (1, "#f2d392")], L, 1)
for s in (-1.8, 2): c.solid(c.stroke(B([(s*.8, -12, 2.8), (s, 0, 1.8)])), FL, L, 1.4); c.fill(c.stroke(B([(s-.4, -.2, 1.8), (s-1.6, .2, 1.5)])), "#2a201c")
c.solid(c.poly(B([(-3.8, -23), (3.6, -23), (4.6, -14), (4.4, -8), (.4, -8), (0, -11), (-.4, -8), (-4.4, -8), (-4.4, -14)]), True), [(0, "#1c2430"), (.5, "#4c6074"), (1, "#a9b9ba")], L, 3)
c.solid(c.stroke(B([(-3, -21, 2.8), (-6, -16, 2.2), (-9, -14, 1.8)])), [(0, "#1c2430"), (.5, "#4c6074"), (1, "#a9b9ba")], L, 1.4); c.fill(c.stroke(B([(-9, -14, .9), (-15, -9, .8)]), smooth=False), "#c9a468"); c.fill(c.ellipse(bx-9.4, by-14, 1.2, 1.1), "#dcb48c")
c.solid(c.ellipse(bx-.4, by-27, 3, 3.6), FL, L, 3); c.fill(c.poly(B([(-2.6, -29), (0, -31.6), (3, -30), (3.2, -26), (1.6, -25), (1, -28.4)]), True), "#4a3020"); c.fill(c.ellipse(bx-1.8, by-27, .5, .5), "#2a1812")

# ---- turuncu elbiseli, cicek sacli kadin ----
x0, y0 = 30, 158; P = lambda q: [(x0+p[0], y0+p[1])+tuple(p[2:]) for p in q]
shadow(x0+4, y0, 40, 10)
BR = [(0, "#170c0a"), (.4, "#4d2a1d"), (.7, "#875237"), (1, "#d7a077")]; OR = [(0, "#4a1609"), (.35, "#a43f16"), (.62, "#dd7427"), (.84, "#f7b159"), (1, "#ffe8a8")]
c.solid(c.stroke(P([(7, -60, 5.4), (12, -49, 4.8), (11, -38, 4), (5, -33, 3.2)])), BR, L, 2.4)
dr = c.poly(P([(-8, -62), (0, -60), (8, -62), (9, -52), (6.6, -44), (9.6, -34), (10, -20), (13, -6), (17, 1), (4, 3), (-8, 2), (-16, 1), (-12, -8), (-9.6, -20), (-9.6, -34), (-6.6, -44), (-9, -52)]), True)
c.solid(dr, OR, L, 7, bump=sum(line(P([(a*.5, -46), (a, -24), (a*1.6, 0)]), 2, .8) for a in (-7, -3.4, 0, 3.6, 7))+c.bump(x0-4, y0-54, 3.8, 4, 1.8)+c.bump(x0+4, y0-54, 3.8, 4, 1.8))
c.solid(c.poly(P([(-8, -62), (-2.4, -66), (2.4, -66), (8, -62), (3, -58), (-3, -58)]), True), BR, L, 3)
c.solid(c.stroke(P([(0, -70, 4.6), (0, -63, 4.8)])), BR, L, 2); c.solid(c.stroke(P([(-7.6, -60, 5.4), (-12, -46, 4.8), (-12, -34, 3.8), (-11, -27, 2.8)])), BR, L, 2.4); c.solid(c.ellipse(x0-11, y0-25, 2, 3), BR, L, 1.6); c.solid(c.ellipse(x0+4.4, y0-33, 2.6, 1.9), BR, L, 1.6)
fc = c.poly(P([(-3, -83), (3.4, -83), (5.6, -79), (6.6, -75.6), (5.4, -74.6), (5.2, -72), (2.6, -69), (-1.6, -70), (-4.4, -75)]), True); c.solid(fc, BR, L, 4.4)
c.fill(c.stroke(P([(2.6, -77.6, .8), (4.6, -77.8, .6)])), "#120807"); c.fill(c.stroke(P([(3.4, -72, .9), (5, -72.2, .7)])), "#8f3a30")
rs = np.random.default_rng(6); FLO = c.poly(P([(5, -82), (2, -90), (-5, -92), (-11, -87), (-12, -78), (-8, -72), (-4, -73), (-3, -79), (1, -81)]), True); c.fill(FLO, "#5c2436")
for i in range(26):
    px, py = x0+rs.uniform(-11, 4), y0+rs.uniform(-91, -73)
    if FLO[min(int(py*SS), c.H-1), int(px*SS)] < .5: continue
    r = rs.uniform(1.3, 2.1); a, b_ = [("#c94f72", "#ffc4cc"), ("#d9738c", "#ffe0dc"), ("#b83a5c", "#f8a4b4")][i % 3]; m = np.maximum.reduce([c.ellipse(px+np.cos(k*1.257)*r*.62, py+np.sin(k*1.257)*r*.62, r*.62, r*.62) for k in range(5)]); c.solid(m, [(0, a), (1, b_)], L, 1); c.fill(c.ellipse(px, py, r*.3, r*.3), "#f4d060")

# ---- piyano: gercek klavyeden baslar, govdesi yere karisir ----
c.mul(c.blur(c.poly([(150, 158), (178, 176), (240, 170), (268, 158), (250, 146)]), 3)*GY, .45)
BL = [(0, "#0c0a0b"), (.4, "#2f2724"), (.7, "#6b5a4b"), (1, "#d8c5a0")]
side = c.poly([(152, 136), (176, 156), (204, 157), (228, 150), (244, 150), (252, 153), (252, 158), (244, 161), (232, 166), (208, 172), (178, 173), (152, 151)], True)
base = c.ramp(np.clip((c.X-196)/70, 0, 1), [(0, "#231c1a"), (.6, "#5b4d40"), (1, "#7e6e59")]); c.solid(side, BL, L, 5, bump=line([(170, 160), (206, 164), (250, 156)], 1.6, 1)); c.fill(side*np.clip((c.X-205)/62, 0, 1), base, .75)
ins = c.poly([(156, 133), (166, 126), (190, 121), (214, 122), (232, 128), (252, 140), (274, 149), (252, 153), (228, 152), (204, 158), (178, 156)], True); c.solid(ins, [(0, "#2a1a10"), (.5, "#83582c"), (1, "#e4b569")], L, 3); c.fill(ins*np.clip((c.X-226)/40, 0, 1), "#8a7a62", .85)
c.fill(np.maximum.reduce([c.stroke([(174+i*3.4, 153-i*.8, .45), (196+i*5.2, 125+i*1.7, .45)], smooth=False) for i in range(9)])*ins, "#f5dc98", .8)
k0, k1, k2, k3 = map(np.array, ((151., 135.5), (176., 155.5), (182., 151.), (157.5, 131.5)))
kb = c.poly([k0, k1, k2, k3]); c.fill(c.shift(kb, -1, 2.6), "#16100e"); c.fill(kb, "#f3ead2")
sg = [c.stroke([k0+(k1-k0)*t, k3+(k2-k3)*t], .5, False) for t in np.linspace(.04, .97, 17)]; c.fill(np.maximum.reduce(sg)*kb, "#6d5f50")
c.fill(np.maximum.reduce([c.stroke([k0+(k1-k0)*t+(k3-k0)*.42, k3+(k2-k3)*t], 1.1, False) for i, t in enumerate(np.linspace(.07, .94, 16)) if i % 7 not in (2, 6)]), "#15100f")
# yumusak deri: piyanonun ustunden kimyacinin ellerine kalkar
cu = c.poly([(160, 131), (172, 120), (188, 115), (202, 112), (212, 103), (219, 94), (225, 93), (230, 98), (232, 108), (236, 120), (246, 132), (262, 142), (280, 150), (262, 151), (240, 147), (226, 149), (214, 143), (200, 146), (190, 139), (176, 141), (166, 136)], True)
c.mul(c.blur(c.shift(cu, 1, 7), 2.4)*ins, .35)
bmp = line([(222, 95), (210, 116), (190, 138)], 3.2, 1.6)+line([(225, 95), (221, 120), (212, 142)], 3.4, 1.6)+line([(227, 97), (232, 124), (238, 146)], 3, 1.5)+line([(204, 112), (188, 124), (172, 138)], 2.4, 1.4)+line([(230, 106), (246, 134), (268, 148)], 2, 1.4)
c.solid(cu, [(0, "#120e0e"), (.35, "#3b2f2a"), (.62, "#7b6654"), (.84, "#c4ab86"), (1, "#fff0cc")], L, 5, bump=bmp); c.fill(cu*np.clip((c.X-236)/34, 0, 1), "#8d7c64", .7)
c.fill(np.clip(cu-c.shift(cu, -.8, -.9), 0, 1)*(c.X < 228), "#e8d0a0", .55)

# ---- kimyaci: bir ayagi kayada, iki eliyle deriyi tutar ----
x0, y0 = 258, 158; P = lambda q: [(x0+p[0], y0+p[1])+tuple(p[2:]) for p in q]
shadow(x0+8, y0+1, 26, 6); rock(P([(-26, 2), (-24, -9), (-16, -14), (-6, -12), (-2, -5), (-4, 3), (-16, 5)]), .9, 5)
SU = [(0, "#17120f"), (.4, "#45372c"), (.7, "#7d6650"), (1, "#cdb48c")]
c.solid(c.stroke(P([(4, -40, 10), (8, -22, 8), (10, -4, 6), (10, 0, 6)])), SU, L, 4, bump=line(P([(6, -36), (9, -4)]), 1.4)); c.solid(c.poly(P([(7, -3), (13, -3), (13.6, 1.6), (2, 1.8), (3, -.6)]), True), DK, L, 1.6)
c.solid(c.stroke(P([(0, -40, 10), (-8, -33, 9.4), (-14, -30, 8.6), (-14, -20, 7), (-14, -14, 6)])), SU, L, 4, bump=line(P([(-2, -38), (-12, -32), (-14, -16)]), 1.4)); c.solid(c.poly(P([(-17, -16), (-11, -16), (-11, -11.6), (-23, -11.4), (-21.6, -13.6)]), True), DK, L, 1.6)
c.solid(c.stroke(P([(6, -62, 6), (-4, -56, 5.4), (-16, -59, 4.6), (-28, -63, 4)])), SU, L, 2.4)
coat = c.poly(P([(-3, -68), (4, -70), (11, -66), (13, -54), (12, -40), (13, -26), (6, -24), (2, -34), (-4, -30), (-6, -38), (-6, -52), (-6, -62)]), True)
c.solid(coat, SU, L, 7, bump=line(P([(2, -66), (0, -50), (4, -32)]), 2)+line(P([(10, -58), (8, -40), (10, -28)]), 1.6))
c.fill(c.poly(P([(-3.6, -67), (1, -68), (-2, -58)])), "#e6dcc4"); c.fill(c.stroke(P([(-2.4, -66, 1.2), (-2.4, -59, 1.6)])), "#1a1513")
c.solid(c.stroke(P([(7, -63, 6.6), (4, -53, 6), (-8, -53, 5), (-24, -60, 4)])), SU, L, 2.6)
for hx, hy in ((-29.4, -63.4), (-26, -60.6)): c.solid(np.maximum(c.ellipse(x0+hx, y0+hy, 3, 1.9, 14), c.stroke(P([(hx-1, hy+.4, 1.3), (hx-4.4, hy+.6, 1)]))), FL, L, 1.6)
hd = c.poly(P([(-4, -82), (-1, -86), (5, -86), (8.4, -81), (7.6, -75), (5, -70), (1, -68.4), (-3, -70), (-4.4, -73), (-6.6, -75.4), (-4.8, -78.4)]), True); c.solid(c.stroke(P([(3, -74, 6), (3.6, -66, 6)])), FL, L, 2.4); c.solid(hd, FL, L, 5)
c.solid(c.poly(P([(-3.4, -83), (0, -87.6), (6, -87), (9.6, -81), (8.4, -74), (6.2, -74), (5.6, -79), (2, -83)]), True), [(0, "#1a100c"), (.5, "#4a3527"), (1, "#a48964")], L, 2)
c.fill(c.stroke(P([(-3.8, -78.6, 1.2), (-1.4, -79, .8)])), "#22130e"); c.solid(c.stroke(P([(-5.4, -73, 2), (-3, -72.4, 2.6), (-1.6, -69.6, 1.4)])), [(0, "#1a100c"), (1, "#7d6248")], L, 1.4)

# ---- onde uzanmis gazete okuyan kul rengi adam ----
c.mul(c.blur(c.poly([(28, 190), (60, 184), (150, 192), (176, 196), (170, 203), (60, 204)]), 2), .42)
c.solid(c.stroke([(92, 187, 16), (118, 183, 13), (140, 190, 10), (164, 196, 7)]), DK, L, 5, bump=line([(96, 182), (120, 179), (160, 194)], 2)); c.solid(c.poly([(160, 191), (167, 191), (173, 187), (176, 189), (172, 199), (161, 199)], True), DK, L, 2)
c.solid(c.stroke([(90, 190, 17), (112, 177, 13), (126, 172, 12), (134, 184, 10), (146, 197, 7)]), DK, L, 5, bump=line([(98, 180), (124, 168), (138, 188)], 2)+line([(100, 186), (122, 175)], 1.6)); c.solid(c.poly([(141, 194), (148, 193), (157, 195), (160, 199), (142, 200.6)], True), DK, L, 2)
tor = c.poly([(50, 166), (60, 163), (72, 168), (86, 176), (98, 184), (97, 196), (84, 199), (66, 198), (52, 192), (45, 180)], True); c.solid(tor, DK, L, 9, bump=line([(60, 168), (72, 180), (76, 196)], 2.4, 1)+line([(68, 170), (84, 184), (90, 196)], 2, 1)+line([(56, 172), (58, 184), (64, 196)], 2, 1))
c.fill(c.poly([(58, 164), (66, 167), (68, 178)]), "#d9d0bc")
c.solid(c.stroke([(50, 172, 10), (38, 186, 9), (32, 196, 7.6), (42, 199, 6), (50, 198, 5)]), DK, L, 4)
hd = c.poly([(40, 150), (46, 141), (56, 139), (65, 143), (68, 150), (71, 155.4), (68, 157), (67.4, 161), (63, 167.6), (56, 167), (47, 164), (41, 158)], True)
c.solid(c.stroke([(52, 162, 12), (54, 170, 12)]), ASH, L, 4); c.solid(hd, ASH, L, 9, bump=c.bump(66, 163, 3, 2.4, 1.4)-c.bump(64, 152.4, 2.6, 1.6, 2.2)+c.bump(63, 148.6, 4, 1.4, 1.3)+c.bump(60, 157.6, 4, 3, 1.4)+c.bump(48.6, 155, 1.6, 2.6, 1.8))
c.fill(c.stroke([(61, 152.8, .5), (64, 153.8, 1.1), (66.6, 153.2, .6)]), "#1c1715", .95); c.fill(c.stroke([(60, 148.6, .6), (64, 147.6, 1.2), (67.4, 149.4, .7)]), "#4a4038", .9)
c.solid(c.poly([(62.6, 159.6), (68, 157.6), (70, 160), (67.6, 162), (67.8, 167), (64.4, 170), (62, 166)], True), [(0, "#2a211b"), (.6, "#6f5d4c"), (1, "#b8a282")], L, 1.6); c.fill(c.stroke([(66, 161.4, .6), (68.6, 161.2, .7)]), "#43241f")
c.fill(c.blur(c.poly([(40.6, 157), (40.6, 150), (44, 146.6), (46.4, 150), (45.6, 160), (43, 162)], True), .5), "#4f453c", .8)
c.solid(c.ellipse(49, 156, 2.4, 3.8, -8), ASH, L, 1.8); c.fill(c.stroke([(48.4, 153.6, .6), (50, 155.4, .8), (49, 158, .6)]), "#4f453c", .7)
c.solid(c.poly([(65.6, 151), (68, 151), (72, 156.6), (69.6, 158.4), (66, 158)], True), ASH, L, 2)
np1 = c.poly([(76, 157), (96, 152), (100, 184), (82, 190)]); np2 = c.poly([(96, 152), (117, 158), (118, 187), (100, 184)])
c.mul(c.blur(c.shift(np1, -4, 4), 2), .6); bb = line([(80, 166), (98, 164)], .8, 2)
c.fill(np1, c.ramp((c.X-76)/24, [(0, "#efe6cb"), (1, "#c3b797")])); c.fill(np2, c.ramp((c.X-96)/22, [(0, "#f7efd6"), (1, "#d8ccab")]))
def rows(d):
    for a, b_, e, f in (((78.6, 161), (94.6, 157), (83.6, 186.6), (98, 181.4)), ((98.6, 157), (115, 161.6), (102, 181.4), (116, 184))):
        a, b_, e, f = map(np.array, (a, b_, e, f))
        for k in range(12):
            t = k/11; p, q = a+(e-a)*t, b_+(f-b_)*t
            for u, w in ((0, .29), (.36, .64), (.71, 1)):
                if k > 1: s0, s1 = p+(q-p)*u, p+(q-p)*w; d.line([tuple(s0*SS), tuple(s1*SS)], fill=200, width=2)
            if k == 0: d.line([tuple(p*SS), tuple(q*SS)], fill=255, width=7)
c.fill(c._draw(rows), "#5a5148", .75)
for q in ([(56, 178, 9), (66, 190, 8), (78, 184, 6)],): c.solid(c.stroke(q), DK, L, 3)
for x, y in ((80, 181), (116.4, 176)):
    m = np.maximum.reduce([c.ellipse(x, y, 3.2, 2.6)]+[c.stroke([(x-1+i*1.5, y-1, 1.6), (x+.4+i*1.5, y-4.6, 1.3)]) for i in range(3)]); c.solid(m, ASH, L, 1.8)
c.mul(np.clip((c.Y-176)/50, 0, 1), .7)
c.save("chemistpiano", colors=150)
