"""Apparition of Face and Fruit Dish on a Beach (1938) uzerine: armut tabagi bir yuz, manzara bir kopek."""
import numpy as np
from scipy.ndimage import distance_transform_edt
from kit import Canvas, SS, curve
c = Canvas(288, 216, seed=5); L = np.array([-.55, -.62, .56]); L /= np.linalg.norm(L)
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))

# ---- gok, uzak daglar, koy ----
H = 58
c.vgrad(0, H, [(0, "#3f6e8e"), (.4, "#7fa3ae"), (.75, "#cfcfae"), (1, "#efdca6")])
cl = c.noise(2.6, 26); c.fill(np.clip((cl-.56)*3, 0, 1)*(c.Y < H)*np.clip(1-c.Y/60, 0, 1), "#e9dcc0", .55)
for pts, a, b in (([(0, 47), (20, 43), (44, 48), (80, 44), (130, 46), (190, 40), (214, 33), (232, 37), (250, 30), (268, 37), (288, 33)], "#8ea3a8", "#b9bca6"),
                  ([(0, 54), (30, 52), (60, 55), (180, 54), (220, 47), (246, 50), (266, 45), (288, 49)], "#7f8a80", "#b5a582")):
    m = c.poly(list(curve(pts))+[(288, 60), (0, 60)]); v = c.light(c.noise(5, 3)*12+c.noise(2, 1.2)*3, (-.7, -.5, .5))
    c.fill(m, c.ramp(np.clip(v*.8+(58-c.Y)/60, 0, 1), [(0, a), (1, "#e3d4b0")]), 1); c.fill(m*np.clip((c.Y-44)/14, 0, 1), b, .5)
c.vgrad(H, 112, [(0, "#d8d8bc"), (.08, "#8fb0b4"), (.45, "#5f8fa3"), (.85, "#7fa9ab"), (1, "#b9c4ac")])
c.fill(((c.Y > H) & (c.Y < 112))*np.clip((c.noise(.5, 12)-.56)*6, 0, 1), "#dfe3cc", .4)

# ---- kum = masa ortusu ----
SAND = [(0, "#6e4c30"), (.3, "#a47d55"), (.55, "#cfae80"), (.8, "#ecd6ab"), (1, "#fbefd0")]
shore = list(curve([(0, 113), (26, 109), (60, 112), (100, 106), (160, 101), (215, 101), (244, 92), (266, 87), (288, 86)]))
sand = c.poly(shore+[(288, 216), (0, 216)])
z = c.noise(9, 40)*9+c.noise(3, 16)*1.6
for pts, r, h in (([(0, 172), (60, 178), (120, 186)], 3.5, 2.2), ([(288, 150), (262, 170), (228, 188)], 4, 2.6), ([(20, 192), (24, 160), (40, 132)], 4, 1.8), ([(120, 180), (160, 183), (210, 178)], 3.5, 2.4)):
    d = distance_transform_edt(c.stroke(pts, .5) < .5)/SS; z = z+h*np.exp(-(d/r)**2)
v = c.light(z, (-.55, -.55, .62)); c.fill(sand, c.ramp(np.clip(v*.95-.02-.10*sm((c.Y-150)/60), 0, 1), SAND))
c.fill(np.clip(1-abs(c.Y-np.interp(c.X[0], *np.array(shore).T)-.6)/1.1, 0, 1), "#fff6dc", .8)

cx = 178; gap = np.clip((c.Y-100)/12, 0, 1)*np.clip((200-c.Y)/18, 0, 1)*np.clip((c.X-96)/14, 0, 1)*np.clip((288-c.X)/40, 0, 1)*sand
face = c.blur(c.poly([(cx-54, 86), (cx-54, 112), (cx-49, 138), (cx-37, 160), (cx-19, 178), (cx, 184), (cx+19, 178), (cx+37, 160), (cx+49, 138), (cx+54, 112), (cx+54, 86)], True), 3.2)
c.fill(gap*(1-face), "#5a3a25", .6); c.fill(face*sand, "#e4c697", .55)
c.fill(face*sand*np.clip((c.X-cx-8)/44, 0, 1), "#8c5c3a", .45)
c.fill(c.blur(c.ellipse(cx-2, 178, 15, 5), 2)*face, "#fff0cc", .7); c.fill(c.blur(c.ellipse(cx, 172, 13, 1.6), 1), "#8a5a3a", .6)
for q in (-1, 1):
    c.fill(c.blur(c.ellipse(cx+q*34, 146, 12, 8), 4)*face, "#c98f62", .2); c.fill(c.blur(c.ellipse(cx+q*29, 121, 22, 9), 3), "#6e4529", .6)
    c.fill(c.blur(c.stroke([(cx+q*15, 150, 1), (cx+q*22, 157, 2.4), (cx+q*25, 165, 1)]), 1.6), "#8a5a3a", .35)

# ---- kopek: tepeler ve kayalar ----
COAT = [(0, "#20130e"), (.28, "#4d3422"), (.52, "#80593a"), (.76, "#b58a5a"), (1, "#ecca95")]
ROCK = c.noise(7, 5)*13+c.noise(2.4, 2.6)*2.4+c.noise(.9, 4)*.6      # oluklu yamac
SOFT = c.noise(5, 9)*7+c.noise(1.2, 5)*1.1
GRASS = np.clip((c.noise(3, 9)-.52)*5, 0, 1)
def land(pts, r, b, green=.35, smooth=True):
    m = c.poly(pts, smooth); c.solid(m, COAT, L, r, bump=b); c.fill(m*GRASS, "#77713f", green); return m
body = [(96, 52), (124, 50), (150, 55), (200, 54), (228, 45), (256, 38), (280, 42), (300, 56), (300, 104), (289, 124), (284, 138), (287, 152), (285, 168), (280, 176), (260, 178), (257, 173), (267, 165), (268, 150), (261, 134), (248, 120), (238, 106), (200, 104), (150, 104), (122, 110), (110, 126), (103, 142), (102, 158), (108, 172), (112, 180), (64, 180), (72, 172), (80, 158), (81, 140), (74, 120), (66, 100)]
base = c.blur(c.poly([(60, 176), (116, 176), (142, 184), (110, 188), (70, 184)], True), 2); c.fill(base, "#5a3a25", .6)
c.fill(c.blur(c.poly([(256, 175), (288, 175), (288, 184), (262, 183)]), 2), "#5a3a25", .6)
# basin suya vuran golgesi
c.fill(c.blur(c.poly([(6, 90), (40, 94), (62, 104), (76, 116), (60, 113), (26, 109), (4, 103)], True), 3)*(.4+.6*(c.noise(.5, 12) > .45)), "#3f5f68", .4)
bb = c.bump(262, 86, 22, 28, 12)+c.bump(98, 104, 14, 24, 7)-c.bump(232, 78, 6, 28, 5)
bd = land(body, 17, SOFT*.7+ROCK*.45+bb)
c.fill(bd*np.clip((c.Y-164)/16, 0, 1), "#c9a475", .7)        # ayaklar kuma karisir
c.fill(bd*c.blur(c.ellipse(178, 104, 66, 15), 4), "#2c1a11", .5)
head = [(116, 46), (106, 32), (92, 24), (77, 20), (64, 25), (56, 36), (44, 42), (28, 44), (13, 46), (5, 52), (4, 62), (7, 74), (12, 84), (24, 89), (38, 87), (52, 92), (64, 100), (74, 113), (92, 112), (110, 88), (120, 62)]
hb = c.bump(74, 32, 16, 8, 4)+c.bump(28, 57, 26, 9, 4)+c.bump(26, 80, 15, 7, 4)+c.bump(72, 72, 16, 16, 6)-c.bump(53, 52, 8, 9, 4)-c.bump(48, 86, 11, 5, 3)
hd = land(head, 15, hb+ROCK*.75, .45)
c.fill(hd*c.blur(c.poly([(4, 48), (28, 43), (46, 42), (56, 52), (48, 60), (28, 63), (8, 61)], True), 2.5), "#e6cc9a", .6)      # burun sirti kumsal
# agiz: iki kaya arasinda dar bogaz
c.fill(c.blur(c.stroke([(8, 72, 1), (24, 79, 3.6), (42, 81, 3), (54, 84, 1)]), 1), "#24130d", .6)
c.fill(c.stroke([(8, 71, .5), (13, 74.6, 1.4), (20, 75.4, 1), (28, 78.4, 1.7), (37, 78.6, 1), (46, 82.4, 1.5), (52, 86, .5)]), "#150b08", .95)
nose = c.poly([(3, 49), (10, 44.6), (20, 46), (20, 54), (14, 60), (5, 59.4)]); c.solid(nose, [(0, "#0c0809"), (.5, "#33272a"), (1, "#a59284")], L, 3, bump=ROCK*.35); c.fill(c.ellipse(8.4, 56, 1.8, 1.1, -30), "#050304")
# goz: tepenin icinden gecen kemerli tunel, ustunde kaya sacagi
ax, ay = 66, 49
c.fill(c.blur(c.ellipse(ax, ay-1, 11, 8, 10), 2), "#1d100b", .6)
arch = lambda k, dx=0: c.poly([(ax+dx-k, ay+3)]+[(ax+dx-k*np.cos(a), ay-k*.9*np.sin(a)) for a in np.linspace(0, np.pi, 18)]+[(ax+dx+k, ay+3)])
c.fill(arch(6.8), "#c9a676"); c.fill(arch(5.2), "#0d0707"); c.fill(arch(1.3, .6)*(c.Y > ay-.4), "#d9b878")
for a in np.linspace(.25, np.pi-.25, 8): c.fill(c.stroke([(ax-5.2*np.cos(a), ay-4.7*np.sin(a)), (ax-6.8*np.cos(a), ay-6.1*np.sin(a))], .45, False), "#5a3d28", .8)
br = c.poly([(53, 47), (59, 39.5), (68, 37), (78, 41), (83, 49), (76, 46.4), (68, 43.4), (60, 44)]); c.mul(c.blur(c.shift(br, .8, 2), .7)*hd, .4); c.solid(br, COAT, L, 2.6, bump=ROCK*.3)
# su kemeri = tasma
p = curve([(124, 48), (122, 64), (113, 84), (98, 103), (78, 117)], False, 30); t = np.gradient(p, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.stack([-t[:, 1], t[:, 0]], 1); n *= np.sign(n[:, :1]+1e-9)
s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; at = lambda q, k: np.array([np.interp(q, s, p[:, i])+k*np.interp(q, s, n[:, i]) for i in (0, 1)])
band = c.poly([at(q, -5.6) for q in np.linspace(0, s[-1], 40)]+[at(q, 5.6) for q in np.linspace(s[-1], 0, 40)])
c.fill(c.blur(c.shift(band, 3, 3), 1.2)*bd, "#1d110c", .7); c.solid(band, [(0, "#5a4433"), (.5, "#b99c76"), (1, "#f3e0b8")], L, 2.2, bump=c.noise(.6)*.6)
N = 11; w = s[-1]/N
for i in range(N):
    q = (i+.5)*w; e = w*.32; m = c.poly([at(q-e, 4.6), at(q-e, -1)]+[at(q-e*np.cos(a), -1-e*np.sin(a)) for a in np.linspace(0, np.pi, 10)]+[at(q+e, -1), at(q+e, 4.6)])
    c.fill(m, "#2c1c14"); c.fill(m*c.shift(m, 1.1, .8), "#6b4a31")
# kulak: asagi sarkan karanlik yamac
ear = c.poly([(88, 32), (98, 31), (108, 42), (113, 60), (112, 80), (104, 93), (95, 90), (89, 74), (85, 56), (82, 42)], True)
c.mul(c.blur(c.shift(ear, 2.4, 2.8), 1.6)*np.maximum(hd, bd)*(1-0*band), .4); c.solid(ear, COAT, L, 7, bump=ROCK*.6); c.fill(ear, "#2c1810", .45); c.fill(ear*GRASS, "#4f4c2c", .4)

# ---- tabak ----
W = [(0, "#5d412c"), (.3, "#94714e"), (.55, "#cfae82"), (.8, "#f0dab0"), (1, "#fffaea")]
c.fill(c.blur(c.stroke([(cx+4, 166, 12), (cx+26, 169, 10), (cx+52, 172, 4)]), 2), "#6b472c", .55)
foot = c.ellipse(cx, 162.5, 25, 5); c.fill(c.blur(c.ellipse(cx+1, 168, 21, 3), 1), "#4a2a1c", .85)
LIP = [(0, "#5a3222"), (.35, "#a87353"), (.65, "#e0ba90"), (1, "#fff2d8")]
c.solid(np.maximum(c.shift(foot, 0, 2.4), c.shift(foot, 0, 3.6)*(abs(c.X-cx) < 15)), LIP, L, 3); c.solid(foot, LIP, L, 4); c.fill(c.stroke([(cx-25, 163, .4), (cx-12, 166.8, .9), (cx, 167.4, 1), (cx+12, 166.8, .9), (cx+25, 163, .4)]), "#3a1a12", .8)
stem = c.poly([(cx-9, 108), (cx-5, 116), (cx-4.4, 128), (cx-7, 137), (cx-12, 145), (cx-12, 150), (cx-6, 153), (cx-4, 157), (cx-8, 162), (cx+8, 162), (cx+4, 157), (cx+6, 153), (cx+12, 150), (cx+12, 145), (cx+7, 137), (cx+4.4, 128), (cx+5, 116), (cx+9, 108)], True)
c.fill(c.blur(c.shift(stem, 3.6, 1), 1.8)*(c.Y > 112)*(c.Y < 160), "#7a4e30", .7)
c.fill(c.blur(stem, 1)*(c.Y > 114), "#6b4329", .75); c.solid(stem, [(0, "#6f5038"), (.3, "#ab8a64"), (.55, "#e6cda4"), (.8, "#fff2d6"), (1, "#fffdf4")], L, 6, bump=c.bump(cx, 146, 6, 5, 3)-c.bump(cx-8, 144, 1.6, 4, .8)-c.bump(cx+8, 144, 1.6, 4, .8))
for sx in (-1, 1): c.fill(c.blur(c.ellipse(cx+sx*6, 151, 3, 1.4), .3), "#5a3524", .55)
bowl = c.poly([(cx+54*np.cos(a), 84+7*np.sin(a)) for a in np.linspace(np.pi, 2*np.pi, 30)]+list(curve([(cx+54, 84), (cx+50, 98), (cx+38, 109), (cx+22, 113), (cx+8, 115), (cx, 116), (cx-8, 115), (cx-22, 113), (cx-38, 109), (cx-50, 98), (cx-54, 84)])))
c.fill(c.blur(c.shift(bowl, 2, 4), 2)*.9, "#4a2c1a", .75); c.solid(bowl, W, L, 22, bump=c.bump(cx-26, 100, 18, 6, 2)+c.bump(cx+26, 100, 18, 6, 2))
inn = c.ellipse(cx, 84, 52, 6); c.fill(c.ellipse(cx, 84, 54, 7.4), "#fff6de"); c.fill(inn, "#5a3a26")
# ---- armutlar = sac ----
PEAR = [(0, "#1e0f09"), (.3, "#52301a"), (.55, "#8c5a2a"), (.78, "#c78d45"), (1, "#fbd995")]
def pear(x, y, k, ang, tint=None):
    a = np.radians(ang); q = np.array([(0, -13), (2.6, -11.5), (3.8, -6), (7.4, 0), (8.2, 5.5), (5, 10), (0, 11), (-5, 10), (-8.2, 5.5), (-7.4, 0), (-3.8, -6), (-2.6, -11.5)])*k
    R = lambda P: np.stack([x+P[:, 0]*np.cos(a)-P[:, 1]*np.sin(a), y+P[:, 0]*np.sin(a)+P[:, 1]*np.cos(a)], 1)
    m = c.poly(R(q), True); c.mul(c.blur(c.shift(m, 1.6, 1.4), 1), .45)
    c.solid(m, PEAR, L, 7.5*k); 
    if tint: c.fill(m, tint, .22)
    c.fill(m*np.clip((c.noise(.5)-.66)*6, 0, 1), "#5a3014", .35)
    c.fill(c.stroke(R(np.array([(0, -12), (.8, -15), (2.6, -17.5)])*k), 1.1), "#2a170e")
for a in [(128, 64, .95, -30, 0), (150, 58, 1, 14, "#7a8a3a"), (172, 57, 1, -12, 0), (194, 64, .95, 34, "#a04a22"),
          (117, 76, .95, -62, "#a04a22"), (203, 76, .95, 66, 0), (139, 71, 1.05, -46, 0), (182, 71, 1.05, 48, "#7a8a3a"), (161, 72, 1.08, 6, "#a04a22"),
          (126, 81, .85, -98, 0), (194, 81, .85, 100, 0), (113, 85, .8, -140, 0), (207, 85, .8, 140, "#a04a22"), (150, 80, .82, -76, "#7a8a3a"), (173, 81, .82, 80, 0)]: pear(a[0]+18, *a[1:])
rim = c.ellipse(cx, 84, 54, 7.4)*(1-c.ellipse(cx, 83, 52, 6.6))*(c.Y > 84); c.solid(np.maximum(rim, 0), W, L, 1.5)

# ---- gozler: yatik testi ve yatan cocuk ----
CLAY = [(0, "#3a1d12"), (.35, "#8a5230"), (.65, "#c98a56"), (1, "#f8d9a6")]
k = 1.36; vx, vy = 149, 128; Q = lambda P, x=vx, y=vy: [(x+a*k, y+b*k)+tuple(w*k for w in e) for a, b, *e in P]
c.fill(c.blur(c.ellipse(vx+2, vy+6.4, 20, 3), .9), "#4a2a1a", .8)
v = c.poly(Q([(-13, -2.5), (-9, -3), (-5, -6), (3, -7), (10, -4.6), (14, .5), (10, 4.6), (2, 6), (-5, 5), (-9, 3), (-13, 3)]), True)
c.solid(v, [(0, "#4e2a1a"), (.35, "#9a5f3c"), (.65, "#d39a68"), (1, "#fbdcae")], L, 6); c.fill(c.stroke(Q([(-9.6, -2.6, .9), (-9, -6.6, 1), (-2.6, -6.4, .9)])), "#7a4326")
c.solid(c.ellipse(*Q([(-13, .3)])[0], 2.4*k, 3.8*k), CLAY, L, 1.5); c.fill(c.ellipse(*Q([(-13.3, .3)])[0], 1.4*k, 2.7*k), "#1c0e0a")
c.fill(c.blur(c.ellipse(vx+1, vy-1, 6, 6.2), .5), "#26130c", .95); c.fill(c.stroke([(vx-4, vy-5, .6), (vx, vy-6.4, .9), (vx+5, vy-5, .6)]), "#f3c892", .7)
kx, ky = 207, 128; K = lambda P: Q(P, kx, ky); SK = [(0, "#5e301c"), (.55, "#c07e52"), (1, "#f8cf9c")]
c.fill(c.blur(c.ellipse(kx+2, ky+6.4, 20, 3), .9), "#4a2a1a", .8)
c.solid(np.maximum(c.stroke(K([(9, .6, 5.4), (12.5, 3, 4), (15, 4.6, 2.4)])), c.stroke(K([(9, 0, 5), (13, .4, 3.6), (17, 3, 2)]))), [(0, "#26333c"), (.6, "#56707a"), (1, "#b4c4bf")], L, 3)
c.solid(c.stroke(K([(13.4, 4.4, 2.6), (17.4, 5, 2.1), (20, 4.2, 1.5)])), SK, L, 1.2); c.solid(c.stroke(K([(14, 1, 2.6), (18, 2, 2.1), (21, 1, 1.5)])), SK, L, 1.2)
c.solid(c.stroke(K([(0, .8, 7.4), (7, .4, 7)])), [(0, "#8a6a48"), (.6, "#e2cca2"), (1, "#fff8e4")], L, 4)
c.solid(c.stroke(K([(1, 3.4, 2.6), (-6, 4.8, 2.2), (-12, 3, 1.8)])), SK, L, 1.4); c.solid(c.stroke(K([(-2, -2, 2.4), (-8, -2.4, 2), (-13, 1, 1.6)])), SK, L, 1.4)
c.solid(c.ellipse(kx-1.6, ky-1, 6.2, 6.4), [(0, "#120a08"), (.7, "#2a170f"), (1, "#7a4c30")], L, 5); c.solid(c.ellipse(kx-6, ky+2.4, 2.8, 3), SK, L, 2)
# goz kapagi gibi iki kum sirti
for x in (vx, kx): c.fill(c.blur(c.stroke([(x-21, 127, .8), (x-10, 118.6, 2.4), (x+3, 117, 2.8), (x+14, 120.4, 2.2), (x+21, 127, .8)]), .7), "#4a2a19", .75)
c.solid(c.stroke(Q([(-10.5, -2.4, 1.5), (-10.4, -7, 1.7), (-6, -9, 1.7), (-1.5, -6, 1.5)])), CLAY, L, 1.2)

# ---- kucuk tabak, dagilmis armutlar, uzaktaki kopekler ve insanlar ----
def tiny(x, y, k):
    c.fill(c.blur(c.stroke([(x, y, 3*k), (x+14*k, y+1.6*k, 1.6*k)]), .5), "#5a3a24", .6)
    m = np.maximum.reduce([c.ellipse(x, y, 4*k, 1.2*k), c.stroke([(x, y, 2*k), (x, y-8*k, 1.8*k)], smooth=False), c.poly([(x-8*k, y-12*k), (x+8*k, y-12*k), (x+5*k, y-8.4*k), (x, y-7*k), (x-5*k, y-8.4*k)], True)]); c.solid(m, W, L, 2)
    for dx, dy in ((-4.6, -13), (0, -14.4), (4.6, -13), (-1.6, -12.6), (2.4, -12.6)): c.solid(c.ellipse(x+dx*k, y+dy*k, 2.6*k, 2.9*k), PEAR, L, 2)
tiny(36, 150, 1.05)
for x, y in ((21, 151), (50, 154), (28, 158)): c.fill(c.blur(c.ellipse(x+1.6, y+1.4, 3.4, 1), .3), "#5a3a24", .6); c.solid(np.maximum(c.ellipse(x, y, 2.4, 2), c.ellipse(x+2, y-.6, 1.6, 1.1)), PEAR, L, 2)
def tdog(x, y, k, f):
    q = lambda *P: [(x+a*k*f, y+b*k)+tuple(w*k for w in r) for a, b, *r in P]
    c.fill(c.stroke(q((-3, .2, .7), (4, .8, .7))), "#6a4a30", .6)
    c.fill(np.maximum.reduce([c.stroke(q((-3, -3.4, 1.7), (3, -3.6, 2))), c.stroke(q((3, -4, 1.4), (4.6, -5.6, 1.6), (6.4, -5.2, .8)))]+[c.stroke(q((a, -3, .8), (a+b, 0, .6)), smooth=False) for a, b in ((-3, -1.6), (-2.4, .6), (2.6, -.4), (3.2, 1.8))]+[c.stroke(q((-3.4, -3.8, .7), (-6, -5.6, .5)))]), "#38231a")
tdog(18, 121, .8, 1); tdog(34, 124, .9, -1)

# ---- ortunun on kenari ve karanlik on yuz ----
xs = np.linspace(0, 288, 200); e = 193+2*np.sin(xs/21+.6)+1.2*np.sin(xs/9)
hem = 207+3.6*np.sin(xs/11.5)+2*np.sin(xs/5.3+1)
c.fill(c.poly(list(zip(xs, e))+[(288, 216), (0, 216)]), "#1d120d")
fold = c.poly(list(zip(xs, e))+list(zip(xs[::-1], hem[::-1])))
fx = np.sin(c.X/5.75+.5*np.sin(c.X/17)+(c.Y-193)*.03)*2.2*sm((c.Y-191)/10)
vv = c.light(fx, (-.6, -.3, .6)); c.mul(c.blur(c.shift(fold, 1, 3), 1.4)*(1-fold), .4)
c.fill(fold, c.ramp(np.clip(vv*1.05-.2, 0, 1), SAND)); c.fill(c.blur(c.stroke(list(zip(xs[::6], e[::6])), 1.4), .3), "#fff4d6", .55)
c.save("fruitdish")
