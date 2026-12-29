"""The Burning Giraffe (1937 dolaylari) uzerine: cekmeceli mavi kadin, uzakta ikinci kadin, yanan zurafa. Yerlesim bizim."""
import numpy as np
from kit import Canvas, SS, curve
class Tuval(Canvas):
    """Yerel koordinat: at(ox, oy, k) ile bir figur tasinir ve olceklenir."""
    def at(s, ox=0, oy=0, k=1.): s.o, s.k = (ox, oy), k; s.lx, s.ly = (s.X-ox)/k, (s.Y-oy)/k
    def tr(s, p): return [(s.o[0]+q[0]*s.k, s.o[1]+q[1]*s.k)+tuple(w*s.k for w in q[2:]) for q in p]
    def poly(s, p, smooth=False): return super().poly(s.tr(p), smooth)
    def stroke(s, p, width=1, smooth=True): return super().stroke(s.tr(p), width*s.k, smooth)
    def ellipse(s, x, y, a, b, angle=0): return super().ellipse(*s.tr([(x, y)])[0], a*s.k, b*s.k, angle)
    def bump(s, x, y, a, b, h, angle=0): return super().bump(*s.tr([(x, y)])[0], a*s.k, b*s.k, h*s.k, angle)
    def blur(s, m, r): return super().blur(m, r*s.k)
    def shift(s, m, dx, dy): return super().shift(m, dx*s.k, dy*s.k)
    def solid(s, m, stops, light=(-.6, -.7, .55), round=8, bump=None, alpha=1.): super().solid(m, stops, light, round*s.k, bump, alpha)
c = Tuval(224, 288, seed=5); c.at(); L = np.array([.62, -.52, .58]); L /= np.linalg.norm(L); H = 222

# ---- gok ----
wave = (c.noise(12, 60)-.5)*16
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave)/H, [(0, "#070d20"), (.09, "#0c1c42"), (.3, "#143a7c"), (.55, "#1f5da6"), (.78, "#4288bd"), (.93, "#8db9c4"), (1, "#c9cfae")]))
band = np.clip((c.noise(7, 40)-.5)*2.4+1.05-c.Y/15, 0, 1); c.fill(c.blur(band, 1), "#05070f", .8)
def cloud(cx, cy, rx, ry, a, tilt=0):
    n = c.noise(2.4, 7)*.6+c.noise(6, 16)*.6; m = np.clip((c.bump(cx, cy, rx, ry, 1, tilt)*1.5+n-1.12)*2, 0, 1)
    c.fill(c.shift(m, -.8, 1.6), "#1a4378", a*.6); c.fill(m, c.ramp(np.clip((cy+ry-c.Y)/(2*ry), 0, 1), [(0, "#6f9cc4"), (.6, "#c6d8e0"), (1, "#f3efe0")]), a)
cloud(180, 44, 44, 9, .6, -10); cloud(20, 60, 40, 8, .4, 8); cloud(200, 142, 36, 6, .5, -4); cloud(20, 176, 40, 6, .5)

# ---- uzak daglar ve ova ----
for pts, a, b in (([(0, 210), (18, 204), (34, 208), (56, 203), (78, 211), (110, 215), (150, 214), (172, 209), (190, 212), (206, 206), (224, 209)], "#4c6f94", "#7d99a4"),
                  ([(0, 217), (26, 214), (52, 218), (90, 220), (140, 220), (180, 218), (224, 216)], "#38506c", "#66798a")):
    c.fill(c.poly(list(curve(pts))+[(224, 224), (0, 224)]), c.ramp(c.X/224, [(0, a), (1, b)]))
c.vgrad(H, 288, [(0, "#b79a63"), (.07, "#8f7347"), (.25, "#5d4a36"), (.6, "#33302f"), (1, "#141a26")])
c.px *= 1+((c.noise(.7, 8)-.5)*.3*(c.Y > H))[..., None]
def ground(pts, a=.6, b=.7): c.fill(c.blur(c.stroke(pts, smooth=False), b), "#0a0d18", a)

# ---- ortak parcalar ----
RAW = [(0, "#30090c"), (.35, "#84201c"), (.65, "#c9503a"), (.86, "#eea077"), (1, "#ffe1bd")]
WOOD = [(0, "#1e130f"), (.4, "#6a482f"), (.7, "#b98f5c"), (1, "#f2d7a0")]
def raw(m, r=3): c.solid(m, RAW, L, r, bump=c.noise(.5, 2.2)*.8*c.k)
def hand(x, y, a, k, fingers=(-52, -22, -4, 15, 34), lens=(6, 9, 10, 9.4, 7.4)):
    """Bilekten a yonune acilan el."""
    a = np.radians(a); u = np.array([np.cos(a), np.sin(a)]); m = c.ellipse(x+u[0]*3.4*k, y+u[1]*3.4*k, 4.2*k, 2.9*k, np.degrees(a))
    for f, l in zip(fingers, lens):
        g = a+np.radians(f); d = np.array([np.cos(g), np.sin(g)]); g2 = g+np.radians(16 if f < 0 else -6); e = np.array([np.cos(g2), np.sin(g2)])
        n = np.array([-u[1], u[0]])*np.sin(np.radians(f))*3*k; p = np.array([x, y])+u*(4.4 if f > -40 else 1.8)*k+n; q = p+d*l*.55*k; r = q+e*l*.5*k
        m = np.maximum(m, c.stroke([(*p, 2.1*k), (*q, 1.75*k), (*r, 1.1*k)]))
    return m
def folds(lines):
    """(noktalar, genislik, yukseklik) -> kumas kivrimlari"""
    z = np.zeros_like(c.X)
    for p, w, h in lines: z += c.blur(c.stroke(p, w), w*.55)*h*c.k
    return z
def crutch(x, y, bx, by, w=1.8, f=4):
    """Catalli degnek; x,y catalin dibi."""
    d = np.array([x-bx, y-by]); d = d/np.hypot(*d); n = np.array([-d[1], d[0]]); q = np.array([x, y])
    m = c.stroke([(bx, by, w), (x, y, w*.85)], smooth=False)
    for s in (-1, 1): m = np.maximum(m, c.stroke([(x, y, w*.8), (*(q+n*s*f*.75+d*f*.45), w*.75), (*(q+n*s*f+d*f*1.5), w*.5)]))
    c.solid(m, WOOD, L, 1.2)

# ---- ikinci kadin (uzakta, kucuk) ----
c.at(122, 120, .46)
DR2 = [(0, "#1a2c36"), (.32, "#3c5a60"), (.58, "#7c9484"), (.82, "#c5c396"), (1, "#f4eabc")]
SK2 = [(0, "#2a383c"), (.4, "#6c7c70"), (.7, "#b5ae84"), (1, "#f4e6b8")]
ground([(50, 252, 9), (10, 258, 9), (-50, 266, 7)], .5, 1.4)
for i, (x, y, l) in enumerate(((40, 88, 16), (37, 108, 20), (37, 130, 17), (33, 152, 22), (36, 176, 18))):   # bes sarkik cikinti
    tx, ty = x-l, y+2+2*np.sin(i*2.7); crutch(tx+3.5, ty+4, 4+i*7, 252, 1.7, 3)
    c.solid(c.stroke([(x+4, y, 8), (x-l*.4, y-3, 7), (tx+3, ty-1, 6.4), (tx-2, ty+4, 6), (tx-3, ty+10, 3.4)]), DR2, L, 3)
c.solid(np.maximum(c.stroke([(47, 246, 5), (50, 252, 5), (57, 254, 3)]), c.stroke([(57, 246, 5), (60, 251, 5), (68, 252.6, 3)])), DR2, L, 2)
c.solid(np.maximum(c.stroke([(58, 86, 8), (68, 106, 6.4), (74, 126, 5), (79, 138, 4)]), hand(79, 138, 60, 1.1)), SK2, L, 2.6)
b2 = c.poly([(48, 74), (56, 74), (62, 79), (64, 90), (66, 98), (62, 108), (58, 119), (62, 134), (68, 152), (69, 172), (66, 200), (66, 226), (69, 249), (56, 251), (42, 249), (39, 226), (36, 200), (33, 172), (32, 150), (36, 132), (40, 118), (36, 104), (38, 90), (42, 79)], True)
c.solid(b2, DR2, L, 11, bump=folds([([(60, 140), (62, 170), (60, 205), (64, 248)], 6, 3), ([(46, 130), (42, 165), (45, 205), (44, 248)], 5, 2.6)])+c.bump(60, 95, 6, 6, 4)+c.bump(42, 145, 9, 12, 3))
bra = [[(54, 54, 3), (52, 44, 2.6), (47, 34, 2), (45, 22, 1)], [(56, 53, 3), (60, 42, 2.4), (59, 31, 1.8), (64, 19, 1)], [(52, 56, 2.8), (43, 48, 2.2), (35, 45, 1.8), (28, 36, 1)], [(60, 41, 1.8), (68, 35, 1.6), (73, 26, 1)], [(41, 47, 1.6), (38, 39, 1.4), (34, 31, 1)]]
c.solid(np.maximum.reduce([c.stroke(q) for q in bra]), WOOD, L, 1.6)
c.solid(c.stroke([(52, 80, 7.4), (53, 72, 5.4), (55, 66, 5.4)]), SK2, L, 3); hd = c.ellipse(56, 60, 6.4, 8.4, 18); c.solid(hd, SK2, L, 6)
arm = c.stroke([(45, 84, 9), (59, 92, 7), (71, 86, 6), (79, 72, 5), (82, 62, 4)])   # kaldirilan kol
c.mul(c.blur(c.shift(arm, -2, 2.6), 1)*b2, .5); c.solid(arm, SK2, L, 2.8)
raw(c.poly([(80, 52), (87, 51), (91, 60), (89, 69), (93, 82), (91, 95), (86, 103), (83, 91), (86, 78), (82, 67)], True), 3)
c.solid(hand(82, 63, -66, .8, (-40, 8, 24, 40), (5, 6, 6, 5)), SK2, L, 1.8)
c.fill(c.blur(np.maximum(b2, hd), .4), "#3a6a9a", .14)   # aradaki hava

# ---- yanan zurafa ----
c.at(); c.fill(np.maximum.reduce([c.ellipse(214.6, 218.6, 1.4, 1.6), c.stroke([(214.6, 221.6, 3.4), (214.4, 226, 2.4)], smooth=False), c.stroke([(214, 226, 1.6), (213.2, 232, 1.3)], smooth=False), c.stroke([(214.8, 226, 1.6), (216, 232, 1.3)], smooth=False)]), "#d9d0b6"); ground([(214, 232, 1), (203, 234, .8)], .4, .3)
c.at(187, 241, 1.42)
HD = [(0, "#3a2010"), (.45, "#94622c"), (.8, "#d8a656"), (1, "#ffe3a0")]
ground([(-2, 5, 1.6), (-26, 8, 2), (-50, 11, 1)], .55, .4)
puf = c.noise(5)*.75+c.noise(2.2)*.25
for q, w, a in (((-3, -50), 6, .8), ((-5, -56), 6.5, .8), ((-7, -62), 7, .75), ((-6, -71), 8, .62), ((1, -82), 10, .45), ((10, -92), 11, .25)):
    e = np.exp(-((c.lx-q[0])/w)**2-((c.ly-q[1])/w)**2); c.fill(np.clip(e*1.5+puf-1.02, 0, 1)*a, "#15161f"); c.fill(np.clip(c.shift(e, 1.6, -1)*1.4+puf-1.28, 0, 1)*a, "#77747c", .6)
c.fill(c.blur(c.stroke([(-8, -31, 9), (2, -36, 9), (8, -50, 8)]), 4), "#ff8a2a", .5)
def flames(pts, sc):
    for col, s in (("#b92a10", 1), ("#f5701c", .74), ("#ffc04a", .5), ("#fff0a8", .26)):
        f = np.zeros_like(c.X)
        for a, b, h in pts:
            h *= s*sc; w = 5*s*sc; f = np.maximum(f, c.stroke([(a, b, w), (a-1.6, b-h*.35, w*.8), (a-.2-h*.08, b-h*.7, w*.42), (a-1.8-h*.24, b-h, .2)]))
        c.fill(c.blur(f, .15), col, .95)
flames(((-9, -28, 9), (-6, -29.4, 14), (-2, -31, 11), (1.4, -33, 16), (4.4, -36, 12), (6.2, -42, 14), (7.6, -48, 11), (9, -54, 12), (10.4, -59, 7)), 1)
LEG = lambda x, k: c.stroke([(x, -22, 4), (x+k, -14, 2.6), (x+k*.7, -8.6, 1.7), (x+k*.7, -7.4, 2.1), (x+k*.6, -1, 1.25), (x+k*.6, 3.6, 1.3), (x+k*.6+.5, 4.7, 2)])
c.fill(np.maximum(LEG(-4.4, .8), LEG(5, 1.4)), "#4a2b17")
m = np.maximum.reduce([c.poly([(-10, -27), (-7, -31), (-1, -32.4), (4, -36), (8, -37), (10.4, -31), (9.6, -23), (6, -20.6), (0, -21.4), (-6, -20), (-10, -22)], True),
    c.stroke([(5, -30, 10), (8, -39, 6), (10.4, -49, 4), (12.2, -58, 3.2), (12.8, -62, 3)]), c.stroke([(12.2, -62.4, 3.6), (15, -61.4, 3), (19, -58.8, 2)]), c.stroke([(11.4, -62.4, 1.5), (8.6, -63.4, .7)]),
    c.stroke([(11.8, -63.6, .8), (11.2, -66.6, 1)]), c.stroke([(13.4, -63.6, .8), (13.6, -66.8, 1)]),
    LEG(-7.6, -.8), LEG(8, .8), c.stroke([(-10, -26, .9), (-12, -20, .7), (-11.8, -15, 1.3)])])
c.solid(m, HD, L, 3.4, bump=c.bump(6, -29, 4, 5, 1.6)+c.bump(-7, -26, 4, 4, 1.4)); sp = np.zeros_like(c.X)
for a, b, q in ((-7.6, -26, 1.9), (-4, -29, 1.6), (-3.4, -24.6, 1.8), (.4, -28, 1.9), (3.6, -31.6, 1.7), (3.4, -25, 1.7), (7, -28.6, 1.8), (7.2, -23.6, 1.4), (6.6, -35, 1.5), (9.4, -34, 1), (8.4, -40.6, 1.3), (9.6, -45.6, 1.1), (10.4, -50.4, 1), (11.4, -55, .8), (-7.8, -17.6, 1), (8.4, -17, 1), (0, -23, 1)): sp = np.maximum(sp, c.ellipse(a, b, q, q*.8, a*31 % 60-30))
c.fill(sp*m, "#5b3014", .72); c.fill(c.ellipse(13.4, -62.6, .55, .5), "#120806")

# ---- mavi kadin (onde, solda) ----
c.at(-41, 6, 1.0)
BL = [(0, "#050d26"), (.3, "#0f2a62"), (.56, "#22529c"), (.8, "#4f86c2"), (.94, "#9cc2dc"), (1, "#d6e6ea")]
ground([(140, 267, 13), (100, 271, 13), (50, 278, 13), (0, 285, 12)], .7, 1.6)
flaps = [   # sirttan cikip catallara serilen, ucu sarkan yassi ortuler: (kenar, kivrimlar)
    ([(122, 87), (108, 90), (95, 92), (86, 93), (80, 98), (78, 110), (80, 119), (84, 112), (88, 103), (98, 108), (109, 114), (122, 110)], [[(120, 93), (104, 96), (88, 97), (82, 110)], [(120, 103), (106, 104), (91, 99)]]),
    ([(122, 119), (111, 124), (103, 123), (92, 129), (82, 129), (75, 134), (71, 149), (74, 160), (79, 149), (84, 138), (94, 147), (103, 135), (111, 149), (122, 146)], [[(120, 126), (105, 128), (92, 135), (81, 134), (75, 150)], [(119, 138), (111, 138), (104, 130)]]),
    ([(118, 152), (107, 158), (96, 161), (88, 164), (83, 176), (85, 190), (89, 180), (94, 171), (105, 180), (118, 181)], [[(117, 160), (104, 165), (93, 166), (87, 178)], [(117, 173), (106, 172), (96, 168)]])]
for edge, lines in flaps:
    fm = c.poly(edge, True); c.solid(fm, BL, L, 2.4, bump=folds([(q, 1.8, 2.4) for q in lines])+c.noise(3)*.8)
    c.fill(c.stroke([(p[0], p[1]+.5) for p in edge[1:5]], .7)*fm, "#a9cbe0", .75)
for x, y, bx, w in ((87, 98.5, 60, 2.2), (82, 134, 84, 2.4), (93, 166.5, 101, 2.2), (104, 128.5, 112, 1.8)):   # dort degnek
    crutch(x, y+2.5, bx, 268, w, 5.6)
fa = c.stroke([(146, 76, 9.5), (158, 86, 8), (169, 89, 6.6)]); c.solid(fa, BL, L, 4)   # uzak kol
raw(np.maximum(c.stroke([(170, 88.6, 6), (178, 84, 6.2), (190, 75, 3.8)]), hand(190, 75, -34, 1.0)), 3)
def cuff(x, y, a, w):   # yenin agzi: duz kesik kumas, altinda golge
    a = np.radians(a); u = np.array([np.cos(a), np.sin(a)]); n = np.array([-u[1], u[0]]); P = lambda t, g: tuple(np.array([x, y])+u*t+n*g*w)
    c.fill(c.blur(c.poly([P(2, -.44), P(4.4, -.42), P(4.4, .42), P(2, .44)]), .5), "#25060a", .7)
    c.solid(c.poly([P(-6, -.5), P(2, -.58), P(2.8, 0), P(2, .58), P(-6, .5)]), BL, L, w*.45); c.fill(c.stroke([P(1.8, -.54), P(2.6, 0), P(1.8, .54)], .8), "#b7d2e2", .7)
cuff(168, 89, -12, 6.6)
for p in ([(126, 256, 6), (129, 265, 5.4), (139, 267.6, 3)], [(146, 256, 6), (150, 266, 5.6), (162, 269.4, 3.2)]): raw(c.stroke(p), 2.6)
body = c.poly([(127, 64), (137, 63), (146, 67), (152, 75), (152, 86), (157, 95), (155, 105), (148, 116), (145, 126), (149, 141), (155, 160), (158, 184), (155, 208), (153, 232), (159, 259), (148, 262), (134, 260), (119, 261), (121, 236), (120, 210), (118, 184), (114, 163), (114, 146), (118, 131), (121, 119), (117, 104), (114, 88), (116, 74), (120, 67)], True)
z = c.bump(149, 96, 8, 7, 5.5)+c.bump(133, 95, 8, 8, 3.5)+c.bump(120, 152, 11, 15, 5)+c.bump(150, 188, 10, 34, 6, -2)+c.bump(126, 196, 8, 40, 4)
z += folds([([(141, 146), (137, 190), (139, 225), (135, 259)], 3, -4), ([(149, 139), (134, 150), (118, 170)], 2.4, 2.4), ([(147, 145), (133, 162), (121, 192)], 2.2, 2), ([(144, 246), (142, 260)], 2.4, -2.4), ([(127, 236), (125, 260)], 2, -2.4), ([(120, 180), (123, 215), (122, 259)], 3, 2.6), ([(130, 170), (131, 210), (130, 259)], 2.4, 2.4), ([(150, 215), (149, 240), (154, 260)], 3, 2), ([(122, 118), (134, 126), (147, 121)], 2, 1.4), ([(121, 126), (134, 134), (149, 132)], 2, 1.4), ([(118, 138), (134, 144), (151, 142)], 2.2, 1.2), ([(120, 106), (131, 113), (146, 110)], 2, 1.2)])
c.solid(body, BL, L, 14, bump=z)
# boyun ve geriye atilmis yuzsuz bas
nk = c.stroke([(133, 74, 12), (132.4, 65, 8), (131, 55, 6.6), (130, 48, 6)]); yaka = c.poly([(122, 40), (146, 40), (146, 65), (141, 69), (134, 71.4), (127, 69), (122, 65)])
raw(nk*yaka, 4); c.fill(c.stroke([(125.4, 67, .9), (133.6, 71.8, 1.3), (142, 67.6, .9)]), "#8fb6d6", .85); c.fill(c.stroke([(125.4, 65.8, .7), (133.6, 70.4, 1), (142, 66.4, .7)]), "#14060a", .6)
def B(p, a=np.radians(-24), k=.86): x, y = np.array(p, float).T-np.array([[133], [54]]); return list(zip(131+k*(x*np.cos(a)-y*np.sin(a)), 53+k*(x*np.sin(a)+y*np.cos(a))))
hair = c.poly(B([(126, 57), (121, 50), (121, 39), (127, 30), (136, 27), (143, 30), (140, 36), (134, 46), (131, 58)]), True)
c.solid(hair, [(0, "#0d0a12"), (.5, "#3b2a2a"), (.8, "#86634a"), (1, "#d9b483")], L, 6, bump=c.noise(3, .5)*1.6)
face = c.poly(B([(134, 31), (140, 29), (146, 32), (149, 38), (148.6, 45), (146, 52), (141, 58), (134, 57), (130.5, 49), (128, 38)]), True)
c.solid(face, RAW, L, 8, bump=c.noise(2.6, .7)*.6+c.bump(131, 36.4, 4, 1.6, 1.6, -8)+c.bump(139, 35.4, 3, 1.5, 1.5, 8)-c.bump(130.6, 40.4, 2.7, 1.8, 2.2)-c.bump(138.4, 39.6, 2.3, 1.7, 2.1)+c.bump(135.4, 43, 1.3, 3.6, 1.9, -6)+c.bump(129.6, 46, 2.6, 2.2, 1.3)+c.bump(139.6, 45, 1.9, 2.2, 1.2)-c.bump(135.6, 49.4, 2.8, .8, .9))
for q in ([(120, 44), (117, 52), (121, 58)], [(121, 38), (117, 44), (117, 48)], [(124, 50), (121, 57), (125, 62)], [(128, 29.6), (121, 34), (118, 40)]): c.solid(c.stroke([(*q[0], 2.6), (*q[1], 2), (*q[2], .4)]), [(0, "#0d0a12"), (.5, "#3b2a2a"), (.8, "#86634a"), (1, "#d9b483")], L, 1.2)

def drawer(x, y, w, h, o, sl=.8):
    """x,y: on yuzun sol ust kosesi; o: disari cekilme; ici karanlik gorunur."""
    bx, by = x-o, y-o*.42
    c.mul(c.blur(c.poly([(bx, by+2), (x, y+h), (x+w-2, y+h+3), (bx+w-3, by+h+5), (bx-2, by+h+4)]), .8)*body, .4)
    c.fill(c.poly([(bx, by), (bx+w, by+sl), (x+w, y+sl), (x, y)]), "#050a18")
    c.fill(c.poly([(bx, by), (bx+1.2, by), (x+1.2, y), (x, y)]), "#86a6c8"); c.fill(c.poly([(bx+w-1.2, by+sl), (bx+w, by+sl), (x+w, y+sl), (x+w-1.2, y+sl)]), "#b9cfdc")
    c.fill(c.poly([(bx, by), (x, y), (x, y+h), (bx, by+h)]), "#102a5c")
    f = c.poly([(x, y), (x+w, y+sl), (x+w, y+h+sl), (x, y+h)]); c.fill(f, c.ramp(np.clip((c.lx-x)/w*.7+(y+h-c.ly)/h*.3, 0, 1), [(0, "#3f6da8"), (.5, "#7ea6cd"), (1, "#cfdfe6")]))
    c.fill(c.stroke([(x, y, .8), (x+w, y+sl, .8)], smooth=False), "#f0f2e6", .9); c.fill(c.stroke([(x, y+h, .8), (x+w, y+h+sl, .8)], smooth=False), "#122c5c", .8)
    kx, ky = x+w/2, y+h/2+sl/2; c.fill(c.ellipse(kx-.7, ky+.9, 1.5, 1.4), "#122c5c", .8); c.solid(c.ellipse(kx, ky, 1.35, 1.35), [(0, "#5a3a18"), (.6, "#d5a24a"), (1, "#fff0bc")], L, 1.3)
drawer(138, 91, 17, 9, 6)
for i, (y, o) in enumerate(((152, 6), (171, 10), (190, 5), (208, 9), (225, 6))):   # bacakta bes cekmece
    k = 1-i*.06; drawer(146.5-i*.5+o*.35, y, 16.5*k, 11*k, o)
# yakin kol yoklar gibi one uzanir
na = c.stroke([(121, 74, 11), (118, 92, 9.4), (124, 110, 8), (134, 118, 7)]); sh = np.maximum(na, c.stroke([(134, 118, 7), (160, 120, 5)]))
c.mul(c.blur(c.shift(sh, -2, 4), 1.2)*body, .4); c.solid(na, BL, L, 4.6, bump=folds([([(115, 96), (122, 100)], 1.6, 1), ([(117, 104), (126, 105)], 1.6, 1)]))
raw(np.maximum(c.stroke([(131, 117, 7), (144, 121, 6.8), (158, 120, 5), (168, 117, 3.8)]), hand(168, 117, -4, 1.05)), 3.2); cuff(134, 118, 18, 8.4)
c.mul(np.clip((c.Y-268)/36, 0, 1)*.6, .4)
c.save("giraffe")
