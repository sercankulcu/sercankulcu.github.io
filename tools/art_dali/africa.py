"""Impressions of Africa (1938) uzerine: tuvalinin arkasindaki ressam, bize uzanan el, arkada Gala'nin kemer gozlu yuzu ve col."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 224, seed=53); L = np.array([-.62, -.56, .55]); L /= np.linalg.norm(L); H = 98
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
ROCK = [(0, "#24140c"), (.28, "#5f3a1f"), (.5, "#a06c39"), (.72, "#d6a761"), (.9, "#f4d99a"), (1, "#fff0c0")]
# ---- gok ----
c.vgrad(0, H, [(0, "#3c5d6c"), (.3, "#6b8a8b"), (.6, "#a9b094"), (.85, "#e0c787"), (1, "#f3dc98")])
s = c.noise(3.5, 30); c.fill(sm((s-.52)*4)*(c.Y < H)*(1-.4*c.Y/H), "#d9cda4", .5); c.fill(sm((c.noise(4, 34)-.58)*5)*(c.Y < 60), "#2b4350", .4)
# ---- uzak tepeler ve ova ----
c.vgrad(H, 224, [(0, "#e2bd7a"), (.10, "#cc9c58"), (.3, "#a9743c"), (.6, "#70451f"), (1, "#371f11")])
for pts, a, b in (([(0, 90), (18, 84), (34, 87), (52, 91), (80, 93), (112, 90), (140, 92), (180, 95)], "#8d8468", "#cdb07a"), ([(0, 96), (26, 94), (60, 97), (96, 95), (130, 97), (180, 96)], "#a5763f", "#d9b06c")):
    m = c.poly(list(curve(pts))+[(180, H+3), (0, H+3)]); y0 = min(p[1] for p in pts); c.fill(m*sm((H+3-c.Y)/3), c.ramp((c.Y-y0)/11, [(0, a), (1, b)]))
Z = 60/np.maximum(c.Y-H+1, .5); c.px *= 1+(((c.noise(.5, 4)-.5)*.24+(c.noise(4, 24)-.5)*.30)*(c.Y > H+2))[..., None]

# ---- Gala: kayalarin arasindan cikan yuz ----
gx, gy = 196, 52
rk = c.noise(6, 5)*10+c.noise(2, 1.6)*4
hair = c.poly([(140, 100), (143, 78), (150, 60), (153, 38), (163, 19), (180, 8), (200, 5), (220, 10), (236, 24), (243, 44), (246, 62), (256, 80), (264, 100)], True)
c.solid(hair, [(0, "#160d0a"), (.3, "#38221a"), (.55, "#68442c"), (.8, "#a2774a"), (1, "#dcb67c")], L, 14, bump=rk*.9)
face = c.poly([(168, 40), (172, 24), (185, 16), (201, 15), (215, 21), (223, 36), (224, 52), (219, 68), (210, 82), (198, 90), (186, 84), (175, 72), (169, 57)], True)
def B(x, y, a, b, h, an=0): return c.bump(gx+x, gy+y, a, b, h, an)
b = B(-1, -22, 17, 9, 3)+B(-1.5, 4, 2.8, 11, 5.5)+B(-1.5, 12, 4.2, 3, 4)+B(-15, 9, 7, 7, 3.4)+B(13, 9, 7, 7, 3.4)-B(-12, -5, 7, 5, 4)-B(11, -5, 7, 5, 4)+B(-1, 22.5, 7, 2, 2.4)+B(-1, 27, 6, 2, 2.6)-B(-1, 24.7, 8, .9, 1.8)-B(-1, 31, 6, 1.6, 1.4)+B(-1, 36, 6, 4, 3)
c.solid(face, [(0, "#4b2c18"), (.3, "#8d5e35"), (.55, "#cf9d62"), (.78, "#efcf94"), (1, "#fff1c8")], L, 13, bump=b+c.noise(1.4, 2.4)*.8)
c.fill(c.blur(c.ellipse(gx-1, gy+24.8, 7.4, 3), .7)*face, "#a5512f", .45); c.fill(c.stroke([(gx-8, gy+24.4, .5), (gx-1, gy+25.2, 1.1), (gx+6, gy+24.2, .5)]), "#4a2014", .85)
# kemerli yapi: iki kemer ayni zamanda iki goz
WL = [(0, "#6b4527"), (.45, "#c0905a"), (.8, "#eccb90"), (1, "#fff0c4")]
def bar(x0, x1, y0a, y0b, y1a, y1b): return c.poly([(x0, y0a), (x1, y0b), (x1, y1b), (x0, y1a)])
wall = bar(96, gx+26, 49, 38.6, 60, 57.4)*(1-face); c.mul(c.blur(c.shift(wall, 1.5, 2), 1), .5)
c.fill(wall, np.clip(c.ramp(np.clip(.95-(c.X-96)/190+(c.noise(1.2, .8)-.5)*.4, 0, 1), WL), 0, 1))
def arch(x, w, y0, y1):
    """yuvarlak kemer: ici karanlik, sol ic yuzu aydinlik."""
    m = np.maximum(c.ellipse(x, y0+w, w, w), c.poly([(x-w, y0+w), (x+w, y0+w), (x+w, y1), (x-w, y1)])); return m
for i, x in enumerate((105, 116, 128.4, 142, 157)):
    w = 3.1+i*.45; yt = 50.6-i*1.65; yb = 60-i*.45; m = arch(x, w, yt, yb); c.fill(m, "#2c170d"); c.fill(m*(1-c.shift(m, -1.3, 0)), "#a87440", .9)
for x, w in ((gx-12.4, 7.2), (gx+10.6, 6.8)):   # goz cukuru olan kemerler
    y0 = gy-12; full = np.maximum(c.ellipse(x, y0+7, w, 6.6), c.poly([(x-w, y0+7), (x+w, y0+7), (x+w*.86, y0+14.6), (x, y0+16.2), (x-w*.86, y0+14.6)])); c.fill(c.blur(full, .5), "#5d371d", .55)
    m = np.maximum(c.ellipse(x, y0+7.4, w-1.2, 5.6), c.poly([(x-w+1.2, y0+7.4), (x+w-1.2, y0+7.4), (x+w-1.8, y0+13.6), (x, y0+14.9), (x-w+1.8, y0+13.6)])); c.fill(m, "#1c0e09")
    c.fill(m*(1-c.shift(m, -1.5, 0)), "#a56f3d", .85); c.fill(c.blur(c.ellipse(x+.4, y0+11.4, 2.6, 1.9), .5)*m, "#5b7a80", .55)
    c.fill(c.stroke([(x-w, y0+6, .8), (x-w*.6, y0+1.4, 1.2), (x, y0-.2, 1.4), (x+w*.6, y0+1.4, 1.2), (x+w, y0+6, .8)]), "#f7dfa4", .85)
c.fill(c.stroke([(96, 49), (170, 42.9)], 1.4, False), "#fff0c0", .9)
c.fill(c.blur(c.poly([(140, 96), (264, 96), (270, 112), (130, 112)], True), 3), "#a9743c", .8)

# ---- esek basi gibi duran kaya: ayni zamanda egilmis bir papaz ----
dx, dy = 58, 128
c.fill(c.blur(c.poly([(dx-16, dy), (dx+18, dy-2), (dx+50, dy+7), (dx+74, dy+13), (dx+40, dy+13), (dx-8, dy+5)], True), 1.4), "#2e180d", .6)
DK = [(0, "#0f0a0b"), (.4, "#33241f"), (.65, "#6a4c39"), (.85, "#ab825a"), (1, "#e8c48c")]
c.solid(c.poly([(dx+1, dy-37), (dx+4, dy-50), (dx+9.4, dy-57), (dx+10, dy-46), (dx+7.6, dy-36)], True), DK, L, 3)
hd = c.poly([(dx-20, dy+1), (dx-21, dy-5), (dx-16, dy-15), (dx-10, dy-27), (dx-5, dy-36), (dx+2, dy-40.5), (dx+10, dy-38), (dx+16, dy-29), (dx+20, dy-16), (dx+23, dy-4), (dx+22, dy+2), (dx+8, dy+3.4), (dx+3, dy-5), (dx-3, dy-6), (dx-8, dy+2), (dx-14, dy+4)], True)
c.solid(hd, DK, L, 8, bump=c.bump(dx+7, dy-18, 6, 9, 3)+c.bump(dx-8, dy-17, 4, 10, 2, 30)+c.noise(2.4, 1.4)*2.2+c.noise(5)*2)
c.solid(c.poly([(dx-6, dy-36), (dx-7.6, dy-48), (dx-4, dy-59), (dx+1.4, dy-49), (dx+2, dy-38)], True), DK, L, 3, bump=-c.bump(dx-3, dy-47, 1.6, 7, 2))
c.fill(c.ellipse(dx-.4, dy-28, 2.6, 1.7, -30), "#0c0708"); c.fill(c.ellipse(dx-1, dy-28.6, .7, .6), "#f0d9ae"); c.fill(c.ellipse(dx-17, dy-4, 1.6, 1, -50), "#0c0708"); c.fill(c.stroke([(dx-19, dy+.4, .5), (dx-13, dy-1.2, .9), (dx-9, dy-4, .5)]), "#0c0708")
# birkac tas ve uzun golgeleri
for x, y, q in ((20, 118, 2), (106, 112, 1.6), (118, 126, 2.4), (90, 106, 1), (14, 150, 3), (128, 107, 1.1)):
    c.mul(c.blur(c.ellipse(x+q*2.6, y+q*.8, q*3.2, q*.5), .3), .45); c.solid(c.ellipse(x, y, q*1.4, q), ROCK, L, q, bump=c.noise(.8)*.6)

# ---- ressam ----
SK = [(0, "#2f1810"), (.26, "#7a4630"), (.48, "#b87a54"), (.68, "#e0ab7e"), (.87, "#f7d8ae"), (1, "#fff2d8")]
JK = [(0, "#120b0a"), (.35, "#33211b"), (.6, "#5d4030"), (.82, "#8f6a4a"), (1, "#c79e6e")]
fx, fy = 204, 112
bod = c.poly([(148, 232), (150, 196), (156, 172), (168, 160), (184, 153), (194, 148), (216, 148), (232, 154), (250, 162), (262, 180), (266, 232)], True)
c.solid(bod, JK, L, 16, bump=c.blur(c.stroke([(176, 160, 5), (182, 190, 5), (180, 224, 5)]), 2.5)*3+c.blur(c.stroke([(160, 176, 4), (168, 200, 4), (164, 224, 4)]), 2)*3+c.noise(.6)*.4)
F = lambda p: [(fx+q[0], fy+q[1])+tuple(q[2:]) for q in p]; B = lambda x, y, a, b, h, an=0: c.bump(fx+x, fy+y, a, b, h, an)
c.solid(c.stroke(F([(0, 14, 16), (1, 32, 17), (1, 42, 18)])), SK, L, 7); c.mul(c.blur(c.ellipse(fx+3, fy+27, 11, 7), 1.4), .45)
c.solid(c.poly(F([(-13, 30), (-8, 33), (0, 45), (9, 33), (14, 29), (18, 38), (10, 54), (0, 60), (-10, 54), (-18, 38)])), [(0, "#6b6470"), (.5, "#cbc2b4"), (1, "#fffbf0")], L, 5); c.solid(c.poly(F([(-4, 45), (4, 45), (5.4, 60), (4, 84), (-3, 84), (-5.4, 60)]), True), [(0, "#24090c"), (.5, "#6d1f22"), (1, "#c2604a")], L, 4)
for q in (-1, 1): c.solid(c.poly(F([(q*17, 33), (q*21, 44), (q*18, 54), (q*4, 84), (q*3, 78), (q*10, 54)])), JK, L, 3)
c.solid(c.ellipse(fx+15.4, fy+4, 3.4, 6.4, 8), SK, L, 3, bump=-c.bump(fx+15.6, fy+4, 1.4, 3.4, 1.6))
c.solid(c.poly(F([(-15.4, 0), (-16, -11), (-12, -20), (-3, -25), (7, -24.6), (14, -19), (17, -9), (16.4, 3), (13, 0), (-13, 2)]), True), [(0, "#070506"), (.5, "#1d1614"), (.8, "#4a3a30"), (1, "#a58a6c")], L, 7, bump=np.sin((c.X-fx)*1.9+(c.Y-fy)*.4)*.3)
fc = c.poly(F([(-13.6, -8), (-10, -16), (-3, -19), (5, -18.4), (11, -14), (14, -7), (14.4, 3), (12.4, 12), (8, 20), (1, 25), (-5, 24.4), (-10, 19), (-13, 11), (-14.2, 2)]), True)
b = B(-1, -11, 12, 6, 2.4)-B(-7.4, .6, 4.4, 2.8, 2.6)-B(5.6, .6, 4.4, 2.8, 2.6)+B(-7.4, .8, 2.6, 1.8, 1.5)+B(5.6, .8, 2.6, 1.8, 1.5)+B(-1.6, 3, 1.7, 7, 3.4)+B(-1.8, 8.4, 2.6, 2, 2.8)+B(-10, 8.4, 3.4, 4, 1.8)+B(8.6, 8.6, 3.8, 4.4, 1.8)-B(-6.4, 12.6, 1.2, 3.4, 1, 25)-B(4, 12.6, 1.2, 3.4, 1, -25)+B(-1.4, 15.4, 4.2, 1.2, 1)+B(-1.4, 17.9, 3.6, 1.2, 1.4)-B(-1.4, 20, 4, .9, 1)+B(-1.4, 22.6, 4, 2.6, 1.8)
c.solid(fc, SK, L, 10, bump=b)
c.fill(c.blur(c.ellipse(fx-1, fy+17, 9, 6), 2)*fc, "#6d5a52", .22)
for q, x in ((-1, -7.4), (1, 5.6)):
    e = c.poly(F([(x-3.7, .8), (x-1.8, -1.2), (x+.4, -1.6), (x+2.6, -.8), (x+3.7, .9), (x+1.8, 2.3), (x-1.6, 2.4)]), True); c.fill(c.blur(e, .5), "#5a2c1c", .5); c.fill(e, "#efe6d6")
    c.fill(c.ellipse(fx+x-.2, fy+.4, 1.75, 1.85)*e, "#2d170e"); c.fill(c.ellipse(fx+x-.2, fy+.4, .8, .85), "#060303"); c.fill(c.ellipse(fx+x-.8, fy-.3, .5, .5), "#ffffff")
    c.fill(c.stroke(F([(x-3.8, .8, .6), (x-1.8, -1.4, 1), (x+.4, -1.8, 1.1), (x+2.7, -1, 1), (x+3.9, .9, .6)])), "#1c0d09")
    c.fill(c.stroke(F([(x-4.4*1, -4.0+(q > 0)*.6, .8), (x-1, -6, 1.7), (x+2, -5.8, 1.6), (x+4.6, -4.6+(q < 0)*1, .8)])), "#1a100d", .92)
for x in (-3.4, .3): c.fill(c.blur(c.ellipse(fx+x, fy+10.3, .9, .55), .15), "#2e120c", .9)
c.fill(c.stroke(F([(3.2, -.4, .5), (1.2, 4, .8), (1.8, 9, .9)])), "#7d4a32", .35)
c.fill(c.poly(F([(-5.2, 15.9), (-2.6, 14.8), (-1.4, 15.2), (-.2, 14.8), (2.6, 15.9), (-1.4, 16.6)]), True), "#8a3a2c", .85); c.fill(c.stroke(F([(-5.4, 16, .5), (-1.4, 16.6, .8), (2.8, 16, .5)])), "#3a120d"); c.fill(c.ellipse(fx-1.4, fy+18, 3.2, 1), "#b86450", .7)
c.fill(c.stroke(F([(-12, 10.4, .4), (-9.4, 13.2, .7), (-5, 12.9, 1.3), (-1.6, 12.3, 1), (2, 12.9, 1.3), (6.6, 13, .7), (9.4, 10, .4)])), "#120a08")

# ---- tuvalin arkasi ve sehpa ----
A, Bq, Cq, D = (222, 134), (300, 112), (300, 240), (214, 240)
sh = c.poly([A, Bq, Cq, D]); c.mul(c.blur(c.shift(sh, -5, 3), 2.5), .4)
WD = [(0, "#2a160b"), (.35, "#74481f"), (.6, "#b27a3c"), (.82, "#e2b36c"), (1, "#ffe6ac")]; gr = c.noise(5, .5)*1.0
c.fill(sh, c.ramp(np.clip(.72-(c.Y-120)/210-(c.X-222)/330+(c.noise(.4)-.5)*.35, 0, 1), [(0, "#5c4630"), (.5, "#a88a62"), (1, "#dcc496")]))
def plank(p, w, b=None):
    m = c.stroke([(x, y, w) for x, y in p], smooth=False)*0+c.poly([(p[0][0]+w/2*n[0], p[0][1]+w/2*n[1]) for n in [NN(p)]]+[(p[1][0]+w/2*n[0], p[1][1]+w/2*n[1]) for n in [NN(p)]]+[(p[1][0]-w/2*n[0], p[1][1]-w/2*n[1]) for n in [NN(p)]]+[(p[0][0]-w/2*n[0], p[0][1]-w/2*n[1]) for n in [NN(p)]])
    c.mul(c.blur(c.shift(m, 1.6, 2), .9)*np.maximum(sh, 0), .5); c.solid(m, WD, L, 1.6, bump=gr*.7+(c.noise(.5, 4)*.6))
def NN(p): d = np.array(p[1])-np.array(p[0]); d = d/np.hypot(*d); return (-d[1], d[0])
plank([(221, 184), (300, 172)], 8)                      # orta citalar
plank([(222, 138.4), (300, 116.4)], 9); plank([(226.6, 134), (219, 240)], 9)
for i in range(7): c.fill(c.ellipse(229+i*11, 136.6-i*3.1, .8, .7), "#2a160b"); c.fill(c.ellipse(225.8-i*.95, 144+i*13, .7, .8), "#2a160b")
c.fill(c.stroke([(222, 133.8), (300, 111.8)], .9, False), "#fff0c4", .9); c.fill(c.stroke([(221.8, 134), (213.8, 240)], .9, False), "#ffe9b4", .9)
plank([(262, 96), (258, 240)], 8.4); plank([(249, 119), (276, 113)], 6)   # sehpanin diregi ve mandali

# ---- one uzanan kol ve el: kisalmis, avuc bize donuk ----
c.mul(c.blur(c.poly([(150, 176), (176, 170), (188, 196), (176, 232), (140, 232), (118, 200)], True), 5), .5)
arm = c.stroke([(172, 176, 26), (158, 184, 29), (144, 187, 31), (132, 186, 32)]); c.solid(arm, JK, L, 12, bump=c.blur(c.stroke([(168, 162, 3), (160, 180, 3), (164, 198, 3)]), 1.4)*2.6+c.blur(c.stroke([(152, 170, 3), (146, 186, 3), (152, 202, 3)]), 1.4)*2.6+c.noise(.6)*.4)
c.solid(c.ellipse(130, 185.6, 15.4, 17.4, -8), [(0, "#6b6470"), (.5, "#cbc2b4"), (1, "#fffbf0")], L, 5); c.mul(c.blur(c.ellipse(127, 184, 12, 14), 1.2), .4)
hx, hy = 112, 176; G = lambda p: [(hx+q[0], hy+q[1])+tuple(q[2:]) for q in p]; B = lambda x, y, a, b, h, an=0: c.bump(hx+x, hy+y, a, b, h, an)
def finger(p, crease):
    m = c.stroke(G(p)); (x0, y0, w0), (x1, y1, w1) = p[-2], p[-1]
    c.mul(c.blur(c.shift(m, 2.2, 2.4), 1.4), .55); c.solid(m, SK, L, 5.4, bump=B(x1, y1, w1*.42, w1*.42, 2.0)+sum(-c.blur(c.stroke(G([(x-a, y-d, .9), (x+a, y+d, .9)]), smooth=False), .35)*1.5 for x, y, a, d in crease))
    c.fill(c.blur(c.ellipse(hx+x1, hy+y1, w1*.38, w1*.38), 1), "#d9674a", .30)
palm = c.poly(G([(-14, -13), (-6, -16.5), (4, -16.5), (13, -12), (18, -3), (18.6, 8), (13, 18), (3, 22), (-8, 19), (-15, 11), (-17, 0)]), True)
c.solid(palm, SK, L, 11, bump=B(-9, 9, 7, 10, 4.4, 30)+B(10, 6, 6, 10, 3.6, -14)-B(0, 1, 7, 7, 3.6)+B(-9, -10, 4, 3.4, 1.8)+B(-1, -12, 4, 3.4, 1.8)+B(7, -10, 4, 3.4, 1.8))
for p in ([(-13, -4, .6), (-5, -5, 1), (2, -8, 1), (6, -12.5, .5)], [(-12, -1.6, .6), (-3, 0, 1.1), (5, 5, 1), (9, 11, .5)], [(-10.6, -1, .6), (-3, 4.6, 1.1), (0, 12, 1), (0, 18, .5)], [(15.4, -4, .5), (8, -5.4, 1), (2, -5, .5)]): c.fill(c.blur(c.stroke(G(p)), .2), "#6d3522", .62)
finger([(14, -7, 9), (20, -15, 8.6), (25.6, -22, 8.8)], [(18.4, -13, 2.6, -1.9)])
finger([(8, -12, 10), (11.4, -24, 9.6), (14.6, -34, 10)], [(10.6, -21, 3.6, -1)])
finger([(-1.4, -13, 10.4), (-2.6, -27, 10.2), (-3.4, -39, 10.8)], [(-2, -23.4, 3.8, 0)])
finger([(-10.4, -11, 10.4), (-16.4, -23, 10.2), (-22, -33, 10.8)], [(-14.6, -20, 3.4, 1.9)])
finger([(-10, 9, 12.4), (-22, 5, 11.6), (-31, -3.6, 11.4), (-35.4, -11, 10.6)], [(-25, 2, 2.6, 3)])
c.mul(np.clip((c.Y-196)/46, 0, 1), .62)
c.save("africa")
