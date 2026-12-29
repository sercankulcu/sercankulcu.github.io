"""Archeological Reminiscence of Millet's Angelus (c. 1934) uzerine: dua eden iki koylu, dev tugla ve tas kalintilar.
Yerlesim bizim: alcak bakis, kadin solda ve cok yakin, erkek sagda ve uzakta."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter, map_coordinates
from kit import Canvas, SS, curve
c = Canvas(288, 226, seed=23); L = np.array([.74, -.36, .57]); L /= np.linalg.norm(L); H = 182

# ---- gok: ustte koyu mavi yesil, ufukta soluk sari ----
wave = (c.noise(7, 70)-.5)*20
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave)/H, [(0, "#0f2a3c"), (.22, "#1d4654"), (.45, "#43736f"), (.66, "#8a9f7c"), (.83, "#d3bf7c"), (1, "#f6d98c")]))
c.px *= (.90+.16*(c.X/288))[..., None]
st = c.noise(2.2, 44); c.fill(np.clip((st-.60)*2.6, 0, 1)*np.clip(1.1-c.Y/H, 0, 1), "#0c2030", .40)
st = c.noise(1.5, 40); c.fill(np.clip((st-.62)*2.6, 0, 1)*np.clip((c.Y-60)/90, 0, 1)*(c.Y < H), "#ffe2a0", .45)
# ---- uzak tepeler ve ova ----
for pts, a, b in (([(0, 174), (26, 172), (50, 175), (84, 177), (130, 176), (160, 172), (184, 174), (214, 177), (250, 174), (272, 170), (288, 171)], "#6f8079", "#96997f"),
                  ([(0, 179), (30, 177.5), (70, 180), (130, 180.6), (190, 180), (236, 179), (264, 177.5), (288, 178)], "#455650", "#64705c")):
    c.fill(c.poly(list(curve(pts))+[(288, 186), (0, 186)]), c.ramp(c.X/288, [(0, a), (1, b)]))
c.vgrad(H, 226, [(0, "#d9b566"), (.10, "#b98f4b"), (.32, "#80633a"), (.62, "#443a2a"), (1, "#1b1d1c")])
c.px *= 1+((c.noise(.6, 8)-.5)*.30*(c.Y > H))[..., None]

# ---- kalinti dokusu ----
W1, W2 = c.noise(2.4)-.5, c.noise(2.4)-.5; F1, F2 = c.noise(.7)-.5, c.noise(.7)-.5
WEAR = c.noise(7, 6); GR = c.noise(.5); BIG = c.noise(4, 3)
BR = [(0, "#1b1a20"), (.25, "#43291f"), (.5, "#824a2b"), (.75, "#c07f40"), (1, "#fbd08a")]
ST = [(0, "#1e2226"), (.25, "#4b4338"), (.5, "#8f7650"), (.75, "#d3af70"), (1, "#fff0bb")]
def ragged(m, a=2.4, b=1.1):
    """Kenari asinmis tas gibi kirar."""
    return map_coordinates(m, [(c.Y+W1*a+F1*b)*SS, (c.X+W2*a+F2*b)*SS], order=1)
def courses(rh, rw, cx, k):
    """Yuvarlak govdeyi saran sira sira tas: derz cizgisi ve her tasin rastgele tonu."""
    y = (c.Y+k*(c.X-cx)**2+W1*1.6)/rh; r = np.floor(y); x = (c.X+W2*1.4)/rw+(r % 2)*.5+np.sin(r*12.9)*.12; q = np.floor(x)
    fy, fx = y-r, x-q; e = np.minimum(np.minimum(fy, 1-fy)*rh, np.minimum(fx, 1-fx)*rw)
    return np.clip(1.25-e/.5, 0, 1), np.modf(np.abs(np.sin(r*12.9898+q*78.233)*43758.5453))[0]

def bow(p, deg, x, y, k=1.):
    """Basi boyundan one egip kucultur."""
    a = np.radians(deg); return [(x+k*((u-x)*np.cos(a)+(v-y)*np.sin(a)), y+k*((v-y)*np.cos(a)-(u-x)*np.sin(a))) for u, v in p]
class Ruin:
    """x0,194 noktasi ekranda cx,by; k olcek, face yon."""
    def __init__(s, x0, cx, by, k, face, lean=0): s.lean = lean; s.x0, s.cx, s.by, s.k, s.f, s.all = x0, cx, by, k, face, np.zeros_like(c.X)
    def T(s, p): return [(s.cx+(q[0]-s.x0+s.lean*max(108-q[1], 0)**1.25)*s.k*s.f, s.by+(q[1]-194)*s.k) for q in p]
    def b(s, x, y, rx, ry, h, a=0): (x, y), k = s.T([(x, y)])[0], s.k; return c.bump(x, y, rx*k, ry*k, h*k, a*s.f)
    def part(s, pts, r, mx, brick=.5, bump=0, dark=1., k=.006, sh=.5):
        K = s.k; m = ragged(c.poly(s.T(pts), True), 2.6*K, 1.2); mx = s.T([(mx, 0)])[0][0]; r = r*K
        c.mul(c.blur(c.shift(m, -3*K, 2.5*K), 1.6*K)*s.all, 1-sh)
        t = np.clip(distance_transform_edt(m > .5)/SS/r, 0, 1); z = gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*r, SS*.9)
        j1, t1 = courses(max(3.1*K, 2.7), max(6.4*K, 5.4), mx, k/K); j2, t2 = courses(7*K, 11*K, mx, k/K)
        p = np.clip((WEAR-(1-brick))*9+.5, 0, 1); j, tn = j1*p+j2*(1-p), t1*p+t2*(1-p); hole = (t1 > .955)*p
        v = np.clip(c.light(z+bump+(BIG*2+GR*.16-j*.22-p*.5)*K, L)*.66+.34, 0, 1)*dark
        v = np.clip(v*(.80+.34*tn)-j*.17-hole*.34, 0, 1)
        c.fill(m, c.ramp(v, BR)*p[..., None]+c.ramp(v, ST)*(1-p[..., None])); s.all = np.maximum(s.all, m)
    def cave(s, x, top, wd, bot, sky=False):
        """Duvarda acilmis kemerli oyuk; sky ise arkadaki gok gorunur."""
        a = np.linspace(np.pi, 0, 12); p = [(x+np.cos(q)*wd/2, top+wd*.62-np.sin(q)*wd*.62) for q in a]+[(x+wd/2, bot), (x-wd/2, bot)]
        m = ragged(c.poly(s.T(p)), 1.6*s.k, .8); inner = c.shift(m, -1.8*s.k, 1.*s.k)*m; y0, y1 = s.T([(x, top)])[0][1], s.T([(x, bot)])[0][1]
        c.fill(m, "#d9ab68", .9); c.fill(inner, BACK if sky else c.ramp(np.clip((c.Y-y0)/(y1-y0)+(GR-.5)*.3, 0, 1), [(0, "#0c0e13"), (1, "#3f2b22")]))
    def cypress(s, x, y, h, w, col=("#060d0e", "#16302a", "#4d6a42")):
        (x, y), h, w = s.T([(x, y)])[0], h*s.k, w*s.k
        t = np.linspace(0, 1, 26); pr = np.sin(np.pi*np.clip(t*.93+.07, 0, 1)**.62)**.8*w/2; ys = y-h*t; le = .55*np.sin(t*4+x)
        m = ragged(c.poly(list(zip(x-pr+le, ys))+list(zip(x+pr+le, ys))[::-1]), 1.6*s.k, 2.4*s.k)
        c.mul(c.blur(c.shift(m, -2*s.k, 1.4*s.k), .9)*s.all, .55)
        v = np.clip(.5+(c.X-x)/w*.75+(c.noise(1.5, .45)-.5)*1.1, 0, 1); c.fill(m, c.ramp(v, [(0, col[0]), (.55, col[1]), (1, col[2])]))

def ground_shadow(pts, a=.75): c.fill(c.blur(c.poly(pts), 1.2)*(c.Y > H), "#1c1f20", a)
ground_shadow([(236, 191), (196, 192), (150, 191), (96, 194), (96, 189), (150, 187.5), (200, 187)], .65)
ground_shadow([(116, 205), (30, 208), (-10, 216), (-10, 196), (30, 197)])
BACK = c.px.copy()

# ---- erkek: uzakta, basi one egik, sapkasi elinde ----
m = Ruin(92, 218, 191, .72, -1, .035); before = c.px.copy()
m.part([(100, 116), (118, 114), (119, 140), (116, 164), (121, 193), (99, 194), (102, 166), (99, 140)], 9, 110, .5, dark=.80)
m.part([(64, 112), (90, 116), (90, 140), (87, 164), (91, 196), (61, 196), (65, 164), (62, 138)], 13, 76, .62)
m.part([(69, 58), (80, 49), (100, 49), (114, 58), (120, 76), (117, 98), (120, 121), (106, 126), (88, 123), (61, 128), (60, 104), (61, 74)], 20, 92, .55, m.b(82, 78, 12, 16, 4)-m.b(103, 80, 2, 22, 3))
h = lambda p: bow(p, -24, 100, 56, .95)
m.part(h([(90, 54), (85, 40), (88, 27), (98, 18), (110, 19), (117, 27), (121, 36), (128, 45), (121, 47), (121, 55), (111, 59), (100, 57)]), 12, 100, .3, -m.b(*h([(115, 40)])[0], 4, 2.4, 2.6)-m.b(*h([(104, 40)])[0], 1.6, 12, 2, -34), k=.01)
m.part([(62, 62), (71, 56), (79, 64), (78, 84), (80, 95), (94, 99), (106, 100), (106, 109), (90, 111), (70, 110), (59, 101), (56, 82)], 8, 70, .66)
m.part([(97, 102), (101, 92), (117, 91), (122, 101), (132, 106), (131, 111), (110, 114), (90, 111), (89, 106)], 6, 112, .1, -m.b(110, 103, 14, 1.2, 1.6))
m.cave(91, 62, 13, 90); m.cave(76, 142, 11, 170); m.cave(110, 64, 7, 82, True)
for q in ((68, 60, 27, 7), (76, 55, 18, 5), (56, 196, 40, 9), (126, 194, 28, 7), (48, 195, 24, 7), (90, 124, 14, 5)): m.cypress(*q)
c.fill(m.all, "#b9a878", .10)

# ---- kadin: yakinda, one egilmis, elleri cenesinin altinda ----
w = Ruin(214, 70, 205, 1.08, -1, -.05)
w.part([(196, 98), (214, 94), (231, 100), (241, 126), (247, 158), (257, 196), (226, 199), (181, 196), (185, 160), (189, 124)], 32, 218, .60, -w.b(204, 150, 2, 40, 3.6)-w.b(232, 156, 2, 38, 3.6)+w.b(218, 150, 6, 40, 2.4))
w.part([(194, 58), (208, 47), (223, 50), (235, 66), (239, 86), (233, 105), (214, 110), (197, 107), (194, 88), (190, 70)], 20, 214, .55, w.b(224, 72, 10, 16, 4))
h = lambda p: bow(p, 17, 206, 58, .88)
w.part(h([(200, 20), (189, 25), (183, 35), (176, 45), (181, 48), (181, 54), (189, 58), (202, 56), (208, 40)]), 10, 196, -.2, -w.b(*h([(187, 39)])[0], 4.5, 2.6, 2.6)-w.b(*h([(183, 50)])[0], 4, 1, 1.2), k=.01)
w.part(h([(191, 21), (198, 13), (210, 12), (220, 21), (223, 36), (217, 50), (207, 60), (198, 58), (201, 44), (198, 30)]), 13, 210, .80, -w.b(*h([(214, 38)])[0], 1.6, 16, 2, -4), k=.01)
w.part([(210, 58), (221, 63), (224, 80), (215, 98), (203, 102), (196, 94), (203, 80)], 9, 210, .66)
w.part([(205, 101), (195, 98), (184, 89), (175, 80), (180, 73), (190, 78), (200, 84), (208, 90)], 6, 194, .5)
w.part([(173, 81), (172, 71), (177, 61), (182, 62), (187, 70), (189, 79), (184, 85), (177, 86)], 6, 179, .1, -w.b(180, 72, 1, 9, 1.2, -12))
w.cave(218, 114, 15, 150); w.cave(200, 158, 14, 201); w.cave(228, 68, 7, 84, True)
for q in ((227, 60, 25, 7), (234, 74, 20, 6), (250, 196, 38, 10), (260, 196, 24, 7), (177, 195, 22, 6), (198, 103, 14, 4.5)): w.cypress(*q)

c.mul(c.blur(c.poly([(20, 207), (104, 206), (102, 209), (18, 211)]), 1.2), .55)
# ---- insanlar ----
def person(x, y, h, limbs, head, col, lit, f=1):
    p = lambda q: [(x+a*h*f, y+b*h)+tuple(w*h for w in r) for a, b, *r in q]
    s = c.stroke([(x, y, .9), (x-h*1.1, y+h*.14, 1), (x-h*2.6, y+h*.34, 1.1)], smooth=False); c.fill(c.blur(s, .3), "#0c0f10", .7)
    m = np.maximum.reduce([c.stroke(p(q), smooth=False) for q in limbs]+[c.ellipse(x+head[0]*h*f, y+head[1]*h, head[2]*h, head[2]*h*1.15)])
    c.fill(m, col); c.fill(m*(1-c.shift(m, -.75, .25)), lit)
person(176, 212, 17, [[(-.10, 0, .11), (-.05, -.45, .15)], [(.12, 0, .11), (.05, -.45, .15)], [(0, -.42, .24), (0, -.76, .27)], [(.06, -.74, .10), (.42, -.86, .07)], [(-.08, -.74, .10), (-.20, -.42, .08)]], (0, -.94, .09), "#1a1a1e", "#c9975a", -1)
person(185.5, 212.8, 11, [[(-.10, 0, .09), (-.06, -.36, .12)], [(.13, 0, .09), (.06, -.36, .12)], [(0, -.36, .22), (0, -.64, .17)], [(.02, -.66, .08), (.46, -.62, .07)], [(-.05, -.66, .08), (-.22, -.42, .07)]], (0, -.90, .12), "#2c2a30", "#f0d9a4", -1)
person(264, 203, 11, [[(-.42, 0, .16), (-.30, -.30, .20), (.05, -.32, .26)], [(.05, -.05, .40), (.06, -.34, .34)], [(.08, -.34, .30), (0, -.72, .28)]], (-.05, -.95, .13), "#23222a", "#d9b98a")
person(250.5, 203.5, 8.5, [[(-.10, 0, .10), (-.04, -.36, .13)], [(.12, 0, .10), (.05, -.36, .13)], [(0, -.34, .26), (0, -.62, .17)], [(.03, -.62, .09), (.34, -.50, .08)]], (.02, -.88, .14), "#2c2a30", "#e9cc98")
c.mul(np.clip((c.Y-207)/40, 0, 1), .55)
c.save("angelus")
