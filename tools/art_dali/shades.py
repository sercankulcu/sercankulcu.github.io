"""Shades of Night Descending (1931) uzerine: aydinlik kumsal, kayalar, one dogru buyuyen piyano golgesi, ak cakil, kayadan cikan kucuk ortulu figur."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(220, 268, seed=9); H = 104; L = (-.72, -.42, .52)
gauss = lambda pts, w: c.blur(c.stroke(pts, w), w*.55)
# ---- gok, deniz ----
c.vgrad(0, H, [(0, "#23486a"), (.3, "#4c7d92"), (.6, "#a3b9a0"), (.84, "#ecd992"), (1, "#f8dc82")])
cl = c.noise(2.2, 26); c.fill(np.clip((cl-.6)*3.2, 0, 1)*(c.Y < H-8)*np.clip(c.Y/50, 0, 1), "#f0c987", .4)
c.vgrad(H, 114, [(0, "#9fbcae"), (.4, "#6f9fa8"), (1, "#a9b893")]); c.fill((c.Y > H)*(c.Y < 114)*(c.noise(.4, 11) > .6), "#dcdcae", .4)
# ---- kumsal ----
c.vgrad(114, 268, [(0, "#f1cd78"), (.18, "#dfae58"), (.42, "#c08940"), (.7, "#94632d"), (1, "#6a421f")])
gr = (c.Y > 114).astype(float); c.px *= 1+((c.noise(.7, 6)-.5)*.16*gr+(c.noise(5, 22)-.5)*.16*gr)[..., None]
RK = [(0, "#3a2013"), (.3, "#7c4a22"), (.55, "#c0813a"), (.78, "#eec06a"), (1, "#fff0b0")]
def rock(m, stops, d, s, haze=0., l=(-.75, -.5, .45), base=None):
    """kaya: iri kutleler + catlaklar"""
    z = c.noise(6*s, 4*s)*20*s+c.noise(2.2*s, 1.5*s)*6*s+c.noise(.8*s, 1.4*s)*1.3*s
    c.solid(m, stops, l, d, bump=z)
    if base: c.fill(m*np.clip((c.Y-base+7*s)/(8*s), 0, 1), "#6b421f", .4)
    if haze: c.fill(m, "#e3c78e", haze)
# uzak burun (sagdan sola iner)
m = c.poly([(74, 114), (84, 109), (96, 106), (104, 99), (114, 97), (122, 88), (134, 86), (142, 78), (152, 81), (160, 70), (172, 72), (182, 62), (196, 65), (206, 56), (220, 58), (220, 115)])
rock(m, RK, 8, .8, .34)
c.fill(c.poly([(72, 113.4), (220, 113.8), (220, 115.2), (74, 114.6)]), "#fbe6a4", .7)
# sol ufukta alcak kaya dili
m = c.poly([(0, 98), (8, 94), (18, 97), (26, 101), (36, 104), (44, 109), (52, 112.5), (0, 113)]); rock(m, RK, 5, .6, .45)
# orta uzak kucuk kayalar
def cast(x, y, w, ln, a=.62, up=.05):
    s = c.poly([(x, y-w*.32), (x+ln*.6, y-w*.30-ln*up), (x+ln, y-ln*up-w*.05), (x+ln*.7, y+w*.16-ln*up), (x, y+w*.24)], True); c.fill(c.blur(s, .7)*gr, "#4a2b18", a)
for x, y, w in ((60, 124, 7), (72, 122, 4.5), (112, 126, 6), (24, 130, 5)):
    cast(x, y, w, w*4.2); rock(c.poly([(x-w*.8, y+.4), (x-w*.7, y-w*.6), (x-w*.1, y-w*.95), (x+w*.5, y-w*.6), (x+w*.85, y+.3)], True), RK, w*.5, .4, .12)
# sagda yuksek karanlik kaya: figur alt ucunda onun icinden cikar
m = c.poly([(150, 232), (153, 214), (151, 196), (156, 178), (153, 160), (158, 142), (157, 122), (163, 104), (162, 86), (168, 70), (167, 54), (173, 40), (180, 33), (190, 35), (197, 28), (208, 31), (222, 25), (222, 270), (160, 270)], True)
z = c.noise(16, 9)*34+c.noise(5, 3.4)*8+c.noise(1.6, 1.8)*2.2+c.bump(170, 90, 12, 40, 10)+c.bump(166, 180, 11, 40, 9)-c.bump(184, 120, 4, 70, 9, 5)
c.fill(c.blur(c.poly([(150, 232), (156, 178), (222, 178), (222, 262), (170, 262)]), 2), "#2a1812", .7)
c.solid(m, [(0, "#150d10"), (.35, "#2f1f1b"), (.6, "#6f4726"), (.82, "#c48b45"), (1, "#f6d185")], (-.85, -.40, .34), 10, bump=z)
c.fill(m*np.clip((c.X-160)/34, 0, 1), "#160d10", .62); c.fill(m*np.clip((c.Y-150)/70, 0, 1), "#160d10", .72)
# ---- ortadaki kaya ve soluk golgesi ----
sh = c.poly([(66, 170), (92, 158), (114, 156), (124, 162), (140, 160), (160, 168), (148, 178), (124, 175), (112, 181), (90, 180)], True); c.fill(c.blur(sh, 1.1), "#54311a", .66)
bm = c.poly([(38, 170), (36, 158), (41, 148), (45, 137), (55, 131), (66, 133), (74, 138), (79, 149), (87, 156), (90, 168), (84, 176), (68, 179), (50, 178)], True)
rock(bm, RK, 15, 1.5, 0, base=178)
for q in ([(44, 146, .5), (52, 152, 1), (50, 166, .6)], [(66, 135, .5), (62, 146, 1.1), (69, 156, .9), (66, 172, .4)], [(78, 152, .5), (73, 160, .8), (80, 170, .4)]): c.fill(c.stroke(q)*bm, "#3b2010", .75); c.fill(c.shift(c.stroke(q), .8, .5)*bm, "#f0c878", .4)
c.mul(c.blur(c.stroke([(42, 177, 2), (66, 181, 3), (90, 176, 2)]), .8), .45)

# ---- on plandaki buyuk golge: kuyruklu piyano ----
pn = curve([(-10, 186), (22, 189), (46, 187), (66, 192), (78, 203), (92, 211), (110, 211), (125, 214), (136, 224), (141, 238), (142, 254), (146, 276)])
pm = c.poly(list(pn)+[(-10, 276)]); lid = c.poly([(-10, 186), (22, 189), (46, 187), (60, 190), (52, 184), (30, 176), (-10, 170)], False)
sm = c.blur(np.maximum(pm, lid*.0), 1.3)
c.fill(sm, c.ramp((c.Y-184)/84, [(0, "#2a1812"), (.5, "#1a0f0e"), (1, "#0c0709")]), .95)
c.px *= 1+((c.noise(.7, 7)-.5)*.35*sm)[..., None]
# ak cakil
wx, wy = 103, 203; c.fill(c.blur(c.ellipse(wx+7, wy+1.6, 8, 1.8, -3), .5), "#4a2a18", .75)
c.solid(c.ellipse(wx, wy, 5, 3.7, -8), [(0, "#7a6450"), (.4, "#c9b698"), (.7, "#f6ecd4"), (1, "#ffffff")], L, 4)

# ---- ortulu kucuk figur: gumus rengi, sag yani kayanin karanliginda erir ----
CL = [(0, "#17151d"), (.28, "#494750"), (.52, "#8d8a8c"), (.76, "#cdcac6"), (1, "#fdfcf4")]
fg = c.poly([(178, 183), (171.6, 185), (168.4, 190.5), (168.6, 197), (165, 201), (156.5, 202), (151, 204), (150, 209), (151.6, 217), (155.5, 225), (158, 231), (155, 236), (148.5, 240.5), (144, 245), (143.6, 250), (146.4, 254), (143.5, 260), (141, 264.6), (156, 265.4), (171, 264.8), (187, 265.6), (205, 265), (207, 246), (205, 224), (200, 207), (193, 199), (188.6, 192), (185, 185)], True)
def rd(pts, w, h):  # iki ucu incelen kivrim
    p = curve(pts, False, 10); k = np.sin(np.linspace(.10, np.pi*.86, len(p)))
    return c.blur(c.stroke([(a, b, w*1.4*q) for (a, b), q in zip(p, k)], smooth=False), w*.5)*h
# ortunun altindaki sert nesneler: bardak ve topuklu ayakkabi
gl = np.maximum(c.poly([(152.5, 206), (169.5, 204), (167, 226), (157, 227.5)]), c.ellipse(161, 205, 8.6, 2.6, -6))
so = c.poly([(145.5, 248.5), (149, 244.6), (156, 243), (163, 239), (169, 233), (175, 229.6), (180, 230.6), (180.8, 236), (179.6, 244), (178.4, 254), (175.6, 254), (174.6, 244.6), (169, 246.6), (162, 251.6), (153, 253), (146.6, 251.6)], True)
z = c.noise(5, 2.4)*2.2+c.bump(177, 191, 7, 8, 8)-c.bump(177, 200.5, 9, 2, 1.8)+c.bump(186, 214, 13, 20, 6)+c.bump(188, 246, 14, 18, 5)
for pts, w, h in [([(172, 197), (165, 201), (156, 204)], 1.6, 2), ([(173, 199), (173.5, 212), (171, 226), (172, 238)], 1.9, 2.8), ([(179, 200), (183, 216), (180, 240), (183, 265)], 2.2, 3), ([(189, 199), (195, 220), (191, 244), (196, 265)], 2.6, 3.4), ([(154, 212), (157, 224), (163, 231), (172, 232)], 1.5, 2.2),
                  ([(160, 228), (162, 236), (168, 236)], 1.3, 1.8), ([(150, 250), (153, 257), (149, 266)], 1.5, 1.7), ([(162, 249), (163, 257), (160, 266)], 1.6, 1.9), ([(172, 243), (170.5, 254), (171.5, 267)], 1.7, 2.2), ([(178, 250), (179, 258), (177, 267)], 1.4, 1.8)]:
    z = z+rd(pts, w, h)
ob = np.maximum(gl, so)
z = z*(1-c.blur(ob, 1)*.8)+c.blur(gl, 1)*5.4+c.blur(so, .95)*5.2+c.bump(161, 216, 6, 14, 2.4)+gauss([(153.4, 206), (161, 208.6), (169, 204.6)], 1)*1.6
c.mul(c.blur(c.shift(fg, 3, 1.6), 1.6)*(1-fg), .35)
c.solid(fg, CL, L, 9, bump=z)
sd = np.clip((c.X-176-2.5*np.sin(c.Y/9))/26, 0, 1)*fg; c.px *= 1-(sd*.86)[..., None]*np.array([.94, .92, .84])
for q in (gl, so):  # nesnelerin kenar golgesi
    c.mul(np.clip(c.shift(c.blur(q, 1.3), 1.7, 1.3)-q, 0, 1)*fg, .66)
c.fill(np.clip(ob-c.shift(ob, .8, .8), 0, 1)*fg, "#ffffff", .2)
c.mul(c.blur(c.ellipse(173.6, 194, 1.8, 1.1), .6)*fg, .72)
c.mul(c.blur(c.stroke([(140, 263, 2), (166, 265, 2.6), (208, 265, 2)]), .8)*(1-fg), .45)
c.mul(np.clip((c.Y-225)/110, 0, 1)*(1-fg), .55)
c.px = c.px[:, ::-1].copy()   # butun sahne aynalanir: gunes sagda, kaya solda
c.save("shades", colors=170)
