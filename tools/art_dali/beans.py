"""Soft Construction with Boiled Beans (1936) uzerine: kendini parcalayan dev govde, haslanmis fasulyeler, bulutlu Katalan gogu."""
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
c = Canvas(288, 226, seed=9); L = np.array([-.62, -.52, .56]); L /= np.linalg.norm(L); H = 184
SK = [(0, "#2a1812"), (.25, "#6b4029"), (.5, "#b0764a"), (.72, "#dcae78"), (.9, "#f6dcaa"), (1, "#fff4d4")]
# ---- gok ----
c.vgrad(0, H, [(0, "#2a5a86"), (.3, "#4f87a6"), (.6, "#8db3b0"), (.82, "#cfcf9e"), (1, "#efdc9a")])
n = c.noise(13, 26)*.62+c.noise(5, 9)*.3+c.noise(2, 3)*.13; band = np.clip(1.05-abs(c.Y-52)/78, 0, 1)
cl = np.clip((n*1.05+band*.22-.60)*6, 0, 1)*(c.Y < H); cv = np.clip(c.light(c.blur(n, 1.2)*34, (-.5, -.75, .45))*.75+.2, 0, 1)
c.fill(cl, c.ramp(cv, [(0, "#5d6068"), (.4, "#98958e"), (.7, "#d8cdb2"), (1, "#fff6dc")]), .93)
n2 = c.noise(2.5, 30); c.fill(np.clip((n2-.58)*4, 0, 1)*np.clip((c.Y-110)/50, 0, 1)*(c.Y < H), "#fbe9b4", .5)
# ---- tepeler, kasaba, ova ----
for pts, a, b_ in (([(0, 172), (28, 166), (58, 172), (96, 176), (140, 173), (190, 176), (232, 168), (262, 163), (288, 168)], "#8a9590", "#b7b08a"), ([(0, 179), (40, 176), (84, 180), (150, 180), (210, 179), (250, 174), (288, 177)], "#8d7650", "#b59c66")):
    c.fill(c.poly(list(curve(pts))+[(288, 190), (0, 190)]), c.ramp(c.X/288, [(0, b_), (1, a)]))
def town(d):
    for x, y, w, h in ((14, 180, 6, 5), (20, 180, 4, 7.5), (24, 180, 7, 4), (32, 180.4, 5, 5.6), (37, 180.5, 7, 3.4), (252, 178, 6, 4), (259, 178, 4, 6), (264, 178, 8, 3.6)): d.rectangle([x*SS, (y-h)*SS, (x+w)*SS, y*SS], fill=255)
tw = c._draw(town); c.fill(tw, "#f2e0b2"); c.fill(np.clip(c.shift(tw, 1.6, 0)-0, 0, 1)*tw*(np.sin(c.X*2.1) > .3), "#a98c62", .8)
c.vgrad(H-3, 226, [(0, "#d9bd80"), (.2, "#bd9556"), (.55, "#966a38"), (1, "#5d3b20")])
g = c.noise(.8, 4); c.px *= 1+((g-.5)*.3*(c.Y > H-3))[..., None]
gz = c.noise(2, 8); c.fill((c.Y > H-2)*np.clip((gz-.58)*3, 0, 1), "#e9cd90", .4)

def shade(m, dx, dy, r, a, on): c.fill(c.blur(c.shift(m, dx, dy), r)*on, "#3d1f12", 1-a)
ALL = np.zeros((c.H, c.W))
def skin(m, r=8, b=0., occ=.45):
    """Et parcasi: once arkasindakine golge dusurur, sonra kendisi boyanir."""
    global ALL
    shade(m, 1.6, 2, 1.8, occ, ALL); c.solid(m, SK, L, r, bump=b+MUS); ALL = np.maximum(ALL, m)
MUS = c.noise(9, 9)*3.2
def line(pts, h, r=.8): return c.blur(c.stroke(pts), r)*h
def hand(x, y, ang, s, spread=.16, curl=.3, flip=1, thumb=1):
    global ALL
    d = lambda a, r: (x+np.cos(a)*r*s, y+np.sin(a)*r*s); m = c.ellipse(*d(ang, 2.4), 3.4*s, 2.4*s, np.degrees(ang)); bn = 0; F = []
    for i in range(4):
        b0 = d(ang+(i-1.5)*.40, 4.6); q = [d(ang+(i-1.5)*.16, 1.5)+(1.1*s,), b0+(1.55*s,)]; px, py = b0; a = ang+(i-1.5)*spread
        for j, l in enumerate((2.9, 2.4, 1.8)):
            a2 = a+flip*curl*(j+.3); px += np.cos(a2)*l*s; py += np.sin(a2)*l*s; q.append((px, py, (1.35-.22*j)*s)); bn = bn+c.bump(px, py, .8*s, .8*s, .45*s)
        F.append(c.stroke(q)); bn = bn+c.bump(*b0, 1*s, 1*s, .6*s)
    if thumb:
        px, py = d(ang-flip*.9, 1.6); a = ang-flip*.8; F.append(c.stroke([(px, py, 2*s), (px+np.cos(a)*2.8*s, py+np.sin(a)*2.8*s, 1.8*s), (px+np.cos(a+flip*.4)*5.2*s, py+np.sin(a+flip*.4)*5.2*s, 1.2*s)]))
    M = np.maximum.reduce([m]+F); shade(M, 1.4, 2, 1.4, .55, ALL); c.solid(m, SK, L, 2.4*s, bump=bn)
    for f in F: c.mul(c.blur(c.shift(f, .5, .6), .5)*M, .4); c.solid(f, SK, L, 1.5*s, bump=bn)
    ALL = np.maximum(ALL, M)

# yerdeki golgeler
gr = (c.Y > H+4).astype(float)
c.mul(c.blur(c.poly([(160, 206), (212, 206), (288, 214), (288, 222), (190, 216)]), 2.2)*gr, .4)
c.mul(c.blur(c.poly([(60, 202), (104, 198), (150, 206), (130, 212), (70, 209)]), 1.6)*gr, .45)
# ---- komodin ----
WD = [(0, "#24140c"), (.5, "#6e4424"), (1, "#c88f52")]
c.fill(c.poly([(170, 176), (206, 178), (206, 208), (170, 212)]), c.ramp(np.clip(c.noise(5, .8)*.6+.35, 0, 1), WD)); c.fill(c.poly([(206, 178), (216, 174), (216, 203), (206, 208)]), "#2e1a10")
for y in (188, 199): c.fill(c.stroke([(171, y+1, .7), (205, y-.6, .7)], smooth=False), "#1c0f09", .9); c.fill(c.stroke([(171, y+1.8, .4), (205, y+.2, .4)], smooth=False), "#d9a566", .6); c.solid(c.ellipse(188, y-5, 1.3, 1.3), [(0, "#4a2a10"), (1, "#ffe0a0")], L, 1.2)

# ---- dev govde: arkadan one ----
# baldir ve diz (sag dikey)
skin(c.stroke([(236, 74, 17), (239, 92, 17), (232, 112, 13), (222, 130, 8.6), (214, 146, 7)]), 7, line([(234, 82), (232, 104), (218, 138)], 2.4, 1)+line([(243, 90), (236, 114), (221, 138)], -1.6, .9)+c.bump(242, 96, 5, 14, 3, 12))
# kalca kutlesi
hip = c.poly([(136, 170), (144, 158), (162, 152), (184, 149), (206, 148), (222, 154), (227, 166), (220, 178), (202, 184), (180, 184), (160, 185), (142, 182)], True)
skin(hip, 13, c.bump(208, 163, 13, 11, 5)+c.bump(170, 166, 18, 10, 4)-line([(188, 152), (190, 168), (186, 183)], 3.4, 1.2)+line([(142, 168), (158, 160), (178, 158)], 1.6, 1))
# ayak: kalcanin ustune basar, parmaklari sola
foot = c.poly([(219, 138), (209, 138), (204, 146), (192, 150), (180, 153), (174, 157), (177, 161), (190, 161), (204, 160), (214, 160), (222, 156), (223, 147)], True)
skin(foot, 5, line([(212, 144), (198, 151), (184, 156)], 1.8, .7)+line([(214, 148), (202, 154), (188, 158)], 1.5, .6)+c.bump(217, 153, 4, 4, 2.4)-c.bump(203, 160, 7, 1.6, 2.5))
for i, (x, y) in enumerate(((172, 157), (176.6, 160.2), (182, 162), (187, 163), (191.6, 163.4))): t_ = c.ellipse(x, y, 3.7-.36*i, 2.6-.2*i, -24); skin(t_, 1.8, 0, .5); c.fill(c.ellipse(x-2, y-.4, 1, .8), "#f3d0a4", .8)
# yerdeki kol: kalcadan sola uzanir, el yere tutunur
skin(c.stroke([(152, 172, 19), (136, 180, 13), (118, 184, 9.4), (102, 188, 6.4)]), 7, line([(146, 168), (124, 180), (104, 186)], 2.2, .9)+line([(140, 180), (120, 187), (104, 190)], 1.4, .8))
hand(102, 188.6, 2.95, 2.5, .24, .34, -1)
# ust kol: kalcadan sol yukari dirsege
skin(c.stroke([(154, 168, 18), (138, 157, 19), (121, 143, 20), (104, 128, 18), (88, 112, 13), (76, 100, 10.4), (69, 93, 11)]), 9, line([(146, 154), (120, 132), (94, 110)], 3.4, 1.8)-line([(146, 166), (122, 148), (92, 118)], 2.6, 1.2))
# on kol: dirsekten yukari saga
skin(c.stroke([(68, 95, 12), (72, 80, 13), (88, 67, 11.6), (106, 58, 8), (118, 54, 6.6)]), 6.5, line([(69, 86), (84, 68), (114, 53)], 2.4, .9)+line([(76, 86), (92, 71), (116, 57)], 1.8, .8)+c.bump(66, 94, 5, 5, 3))
# ust kutle ve buyuk yatay but
thigh = c.poly([(142, 52), (160, 47), (182, 50), (206, 52), (228, 55), (243, 62), (248, 73), (243, 84), (230, 87), (212, 84), (190, 86), (170, 88), (152, 82)], True)
skin(thigh, 14, c.bump(238, 72, 7, 8, 4)+line([(160, 56), (196, 58), (228, 64)], 3, 1.6)-line([(166, 74), (196, 74), (226, 78)], 2.6, 1.4)+c.bump(180, 78, 22, 5, 2.6))
torso = c.poly([(120, 58), (128, 46), (142, 38), (158, 38), (170, 46), (172, 60), (166, 76), (154, 88), (138, 90), (126, 80), (120, 70)], True)
skin(torso, 13, line([(134, 48), (146, 60), (150, 82)], 2, 1)+line([(150, 44), (158, 58), (160, 76)], 2, 1)+c.bump(134, 66, 10, 12, 3)+sum(line([(150, 60+i*7), (160, 58+i*7), (168, 60+i*6)], 1.5, .7) for i in range(3)))
hand(117, 55, .28, 3.2, .20, .30, 1)
# ---- boyun ve arkaya atilmis bas ----
A = np.radians(-52); S = 1.32; ox, oy = 166, 27
T = lambda q: [(ox+(x*np.cos(A)-y*np.sin(A))*S, oy+(x*np.sin(A)+y*np.cos(A))*S)+tuple(w*S for w in r) for x, y, *r in q]
skin(c.stroke([(150, 48, 17), (152, 38, 13), (156, 30, 12)]), 6, line([(144, 46), (149, 34), (152, 26)], 2, .7)+line([(152, 48), (156, 38), (160, 30)], 2.4, .7)+line([(158, 48), (161, 40), (163, 33)], 1.6, .6))
hd = c.poly(T([(-3, 15), (4, 17.5), (9.5, 18.5), (12.8, 17), (13, 14.6), (11, 13), (8.4, 9.8), (11.8, 7.6), (13.8, 6), (13, 4), (17.4, 3.2), (17.6, .6), (13.6, -3.4), (12.6, -5.6), (13.6, -8), (11.6, -13), (6, -17), (-3, -18), (-10, -14), (-13, -6), (-11, 4), (-7, 11)]), True)
bp = lambda x, y, rx, ry, h, a=0: c.bump(*T([(x, y)])[0], rx*S, ry*S, h*S, a-52)
ln = lambda q, h, r=.45: line(T(q), h*S, r)
skin(hd, 8, bp(6, 2.5, 3.4, 2.6, 2.4)-bp(9.4, -3.2, 2.6, 1.8, 2.8)+bp(11, -7, 3, 1.6, 1.8)+bp(1, 10, 4, 3, 1.4)-ln([(11, 3.6), (7, 6.4), (4.4, 10.4), (4.2, 14.4)], 2.6)-ln([(7.4, 4.2), (3, 7.4), (.8, 12)], 2)-ln([(5, 5), (1, 6.4), (-1.6, 9)], 1.4)+bp(9.6, 15.6, 3, 1.6, 1.6)-ln([(12.4, -4.6), (9.6, -5.6), (8, -7.6)], 1.8)-ln([(5.4, -3), (3, -1.6), (.6, -2)], 1)-ln([(5.4, -1.6), (3.2, .4), (1, .6)], 1)-ln([(10.6, -10.4), (7, -10.8), (4, -9.6)], .9)-ln([(9.8, -12.4), (6.4, -13), (3.6, -12)], .9)+bp(-3.4, 1, 1.8, 2.8, 2))
c.fill(c.poly(T([(13, 7.9), (9.4, 8.2), (6.6, 10), (5.4, 13.2), (7.6, 13.4), (12, 13.9)]), True), "#2a0c0a", .95)
c.fill(c._draw(lambda d: [d.polygon([(v[0]*SS, v[1]*SS) for v in T([(x, y0), (x+1.3, y0), (x+1.2, y0+h), (x+.2, y0+h)])], fill=255) for x, y0, h in ((11.4, 8.2, 2.4), (9.9, 8.4, 2.3), (8.4, 9, 2), (7, 10.2, 1.6), (10.9, 13.4, -2.1), (9.4, 13.2, -1.9), (7.9, 13, -1.7))]), "#f6e6bc")
c.fill(c.stroke(T([(6.6, -2.6, .4), (9, -1.8, 1), (11.6, -2.8, .5)])), "#2a120c", .95); c.fill(c.stroke(T([(5.4, -7.4, .5), (9, -6.4, 1.3), (12.8, -4, 1)])), "#3a2114", .9); c.fill(c.ellipse(*T([(14.4, 3.6)])[0], 1.3, .8, -52), "#33140d", .9)
hair = c.poly(T([(11, -14), (6, -17.8), (-3, -19), (-11, -15), (-14, -6), (-12.4, 3), (-9, 6), (-7.4, 1), (-6, -4), (-1, -7), (3, -11), (8, -13)]), True)
c.solid(hair, [(0, "#150c0a"), (.5, "#46301f"), (1, "#a5794c")], L, 3, bump=c.noise(1.4, .5)*2.6)
# ---- kalcaya sarkan yumusak bicim ----
soft = c.poly([(206, 153), (212, 147), (222, 147), (230, 151), (236, 160), (238, 172), (241, 184), (240, 192), (236.5, 189), (234, 195), (230.6, 193), (229, 186), (226, 189), (223, 183), (223, 173), (219, 164), (211, 160)], True)
shade(soft, 2, 2, 1.6, .5, ALL)
c.solid(hip*0+soft, [(0, "#24100c"), (.4, "#6e3524"), (.7, "#a9654a"), (1, "#eab890")], L, 5, bump=MUS+line([(212, 152), (228, 158), (232, 188)], 2.4, .9)+line([(218, 150), (234, 162), (238, 186)], 2, .8))
# ---- haslanmis fasulyeler ----
rs = np.random.default_rng(4); B = []
for i in range(46): B.append((rs.normal(196, 40), rs.uniform(203, 222), rs.uniform(0, 180), rs.uniform(1.7, 2.5)))
for i in range(12): B.append((rs.uniform(54, 134), rs.uniform(205, 219), rs.uniform(0, 180), rs.uniform(1.6, 2.2)))
B += [(150, 156.6, 20, 1.8), (154.6, 153.6, 100, 1.7), (145.4, 160, 40, 1.7), (178, 174.6, 0, 0)]
B = sorted([b for b in B if b[3]], key=lambda b: b[1]); m = np.zeros_like(ALL); sh = m.copy(); cr = m.copy(); bz = m.copy()
for x, y, a, r in B:
    e = c.ellipse(x, y, r*1.55, r, a); m = np.maximum(m, e); sh = np.maximum(sh, c.ellipse(x+1.6, y+1, r*1.6, r*.8)); bz = np.where(e > .5, c.bump(x, y, r*1.3, r*.9, r*1.5, a), bz)
c.mul(c.blur(sh, .4), .5); c.solid(m, [(0, "#5a3a22"), (.35, "#b98c58"), (.65, "#ecd2a0"), (1, "#fffbe8")], L, 1.4, bump=bz)
# ---- elin ardindan bakan kucuk adam ----
x, y = 58, 196
c.fill(c.stroke([(x, y, 2), (x+12, y+1.6, 1.8)], smooth=False), "#3e2614", .6)
c.fill(np.maximum.reduce([c.stroke([(x-2, y, 1.8), (x-1.6, y-7, 2.4)], smooth=False), c.stroke([(x+1.6, y, 1.8), (x, y-7, 2.4)], smooth=False), c.stroke([(x-1, y-7, 4.4), (x+1.4, y-14, 4.4)], smooth=False), c.stroke([(x+1.6, y-13.4, 1.8), (x+4.6, y-9.6, 1.5)], smooth=False)]), "#2a2220")
c.fill(c.ellipse(x+3.6, y-17.4, 1.9, 2.2, 20), "#c99a70"); c.fill(c.ellipse(x+2.8, y-18.6, 1.9, 1.4, 20), "#4a3a30"); c.fill(c.stroke([(x+3.2, y-15.4, .9), (x+4.8, y-15.6, .8)]), "#8f7f6c")
c.mul(np.clip((c.Y-205)/42, 0, 1), .6)
c.save("beans")
