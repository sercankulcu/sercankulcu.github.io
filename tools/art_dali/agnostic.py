"""Agnostic Symbol (1932) uzerine: catlak duvardan cikan upuzun kasik, yari gomulu kayanin cevresinden dolanir; cukurunda kucuk altin saat."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve
c = Canvas(288, 222, seed=14); H = 78; L = (.52, -.62, .58)
gauss = lambda pts, w: c.blur(c.stroke(pts, w), w*.5)
# ---- gok ve ova: sade, los, cok genis ----
c.vgrad(0, H, [(0, "#1c2426"), (.4, "#3c4743"), (.75, "#7e7b5c"), (1, "#c0a368")])
c.px *= 1+((c.noise(7, 40)-.5)*.22*(c.Y < H))[..., None]
c.vgrad(H, 222, [(0, "#b08a4e"), (.07, "#94713f"), (.25, "#705430"), (.55, "#4b3722"), (1, "#22170f")])
gr = (c.Y > H).astype(float); c.px *= 1+(((c.noise(.7, 6)-.5)*.17+(c.noise(5, 30)-.5)*.24)*gr)[..., None]
c.fill(c.blur(c.ellipse(214, 176, 100, 42), 16)*gr, "#8a6a3c", .42)
c.fill(c.stroke([(60, H, .5), (288, H, .5)]), "#d9bd80", .5)

# ---- duvar: solda, uzaklasarak ----
wl = c.poly([(-4, -4), (72, -4), (72, 92), (-4, 134)])
n1, n2, n3 = c.noise(9, 8), c.noise(2.4, 2.4), c.noise(.6, .7)
u = np.clip(c.X/72, 0, 1)
c.fill(wl, c.ramp(u*.55+np.clip(c.Y/130, 0, 1)*.35, [(0, "#5a5040"), (.45, "#8d7c5c"), (1, "#b59c6c")])*(1+(n1-.5)*.5+(n2-.5)*.2+(n3-.5)*.12)[..., None])
c.fill(c.poly([(72, -4), (77, -4), (77, 90), (72, 92)]), "#dcc48a"); c.fill(c.stroke([(72, 0), (72, 92)], .5, False), "#f0dca6", .7)
c.fill(c.blur(c.poly([(-4, 134), (72, 92), (77, 90), (62, 104), (-4, 152)]), 1.5), "#1d130d", .62)
c.mul(wl*np.clip((c.Y-(134-42*u)+16)/16, 0, 1), .72)
# catlak: ince kollar + dokulmus siva cukuru
ck = [[(30, -2, 1), (33, 9, 1.4), (29, 18, 1.8), (35, 28, 2.6), (32, 38, 4), (36, 48, 5.4), (33, 58, 3.6), (38, 68, 2.4), (35, 79, 1.7), (41, 90, 1.2), (39, 101, .8)], [(35, 47, 2), (44, 42, 1.3), (50, 44, .9), (58, 37, .6), (63, 38, .4)], [(33, 57, 1.8), (23, 62, 1.2), (17, 60, .9), (8, 67, .5)], [(33, 27, 1.4), (24, 23, .9), (16, 26, .5)], [(38, 69, 1.2), (47, 74, .8), (52, 82, .4)]]
cr = np.maximum.reduce([c.stroke(q, smooth=False) for q in ck])
hole = c.poly([(28, 40), (33, 37), (37, 41), (43, 43), (45, 49), (42, 55), (39, 61), (33, 62), (29, 57), (26, 50)]); hole = np.maximum(hole, cr)
c.fill(c.blur(np.maximum(c.shift(hole, -1.1, 1.1), 0), .3)*wl, "#e3cb93", .75); c.fill(hole*wl, "#100b09")

# ---- kaya ----
RK = [(0, "#17110f"), (.3, "#4a3726"), (.55, "#8c6a43"), (.78, "#c9a266"), (1, "#f8e0a4")]
c.fill(c.blur(c.poly([(148, 150), (134, 160), (120, 163), (128, 172), (160, 175), (196, 166), (200, 156)], True), 2), "#120c09", .8)
rk = c.poly([(143, 157), (141, 144), (145, 132), (151, 126), (155, 115), (165, 108), (175, 110), (183, 116), (191, 120), (197, 132), (203, 142), (204, 155), (190, 162), (170, 166), (152, 164)], True)
z = c.noise(8, 7)*22+c.noise(2.6, 2.2)*6.5+c.noise(.8, .9)*1.6+c.bump(166, 124, 12, 10, 5)+c.bump(188, 146, 12, 12, 4)
c.solid(rk, RK, L, 15, bump=z)
for q in ([(164, 109, .4), (160, 122, 1.2), (165, 136, 1), (160, 150, .5)], [(183, 117, .4), (179, 130, 1.1), (184, 144, .9), (181, 158, .5)], [(160, 123, .4), (152, 131, .7), (146, 138, .4)]): c.fill(c.stroke(q)*rk, "#17100c", .8); c.fill(c.shift(c.stroke(q), -.8, .5)*rk, "#e2c085", .4)
c.fill(rk*np.clip((c.Y-150)/14, 0, 1), "#4b3722", .6)
c.fill(c.poly(list(curve([(139, 160), (150, 163.5), (172, 166), (192, 162.5), (206, 155)]))+[(206, 162), (190, 169), (165, 172), (140, 167)])*c.blur(c.ellipse(172, 165, 36, 8), 1), "#4b3722", .75)

# ---- kasik ----
path = [(34, 50, 2.0), (52, 60, 2.6), (74, 76, 3.0), (96, 96, 3.5), (114, 114, 4.0), (126, 130, 4.5), (131, 146, 5), (137, 161, 5.4), (151, 172, 5.7), (171, 176.5, 5.8), (190, 178, 5.8), (206, 183, 6.4), (217, 188, 8.5)]
CX, CY, AN = 243, 198, 21
bl = lambda k: c.poly([(CX+x*np.cos(np.radians(AN))*k-y*np.sin(np.radians(AN))*k, CY+x*np.sin(np.radians(AN))*k+y*np.cos(np.radians(AN))*k) for x, y in [(-35, 0), (-30, -5.5), (-19, -12), (-2, -16), (15, -15), (28, -9), (34, 0), (28, 9.5), (15, 15), (-2, 16), (-19, 12), (-30, 5.5)]], True)
spoon = np.maximum(c.stroke(path), bl(1))
# golge: ova uzerinde sola asagi, kayanin onunde yaklasir
lift = [(67, 95, 2.4), (76, 109, 2.7), (88, 123, 3), (101, 137, 3.4), (113, 150, 4), (122, 161, 4.4), (133, 171, 5), (149, 180, 5.2), (169, 184, 5.4), (189, 186, 5.4), (206, 192, 6)]
sh = c.blur(np.maximum(c.stroke(lift), c.shift(bl(1), -7, 9)), .9)*(1-0*gr)
c.fill(sh*(1-wl), "#0c0706", .78)
c.fill(c.blur(c.stroke([(34, 54, 2), (46, 68, 2.4), (58, 83, 2.6), (68, 97, 2.6)]), .7)*wl, "#2a2017", .6)
MT = [(0, "#0f1114"), (.22, "#3a3b3a"), (.38, "#8b8a80"), (.50, "#d6d0b8"), (.58, "#77766c"), (.70, "#b9b49f"), (.84, "#f4efd8"), (1, "#ffffff")]
q = np.array(path); dq = np.gradient(q[:, :2], axis=0); nn = np.stack([dq[:, 1], -dq[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1, keepdims=True)  # isiga bakan yan
off = lambda k, w: c.stroke([(x+a*k*t, y+b*k*t, t*w) for (x, y, t), (a, b) in zip(path, nn)])
for k, w, col, a in ((0, 1, "#1d1c1d", 1), (.05, .84, "#4d4a45", 1), (-.24, .20, "#a9874f", .9), (.14, .56, "#8f8b80", 1), (.20, .36, "#d8d2be", 1), (.24, .17, "#ffffff", 1)): c.fill(off(k, w), col, a)
c.fill(np.clip(1-(c.X-30)/14, 0, 1)*c.stroke(path), "#100b09", .75)
# cukur: kenar parlak, ici ters isikli ve gogu yansitir
b1 = bl(1); c.solid(b1, MT, L, 3); inn = c.shift(bl(.90), .4, -.4)
d = c.blur(inn, 4.5); zz = -d*17
c.fill(inn, c.ramp(np.clip(c.light(zz, L)*.62+.30, 0, 1), [(0, "#15171a"), (.3, "#4a4b48"), (.55, "#98968a"), (.78, "#dcd7c2"), (1, "#fffef4")]))
c.fill(c.blur(c.poly([(222, 196), (236, 205), (256, 212), (268, 211), (258, 215), (238, 210), (222, 201)], True), .8)*inn, "#fffdf0", .7)
c.fill(c.blur(c.poly([(224, 187), (240, 185), (262, 194), (268, 203), (254, 196), (238, 190)], True), 1)*inn, "#1e1c1a", .55)
c.fill(np.clip(b1-inn, 0, 1)*c.blur(c.ellipse(262, 194, 20, 12), 3), "#ffffff", .6)
# ---- kucuk altin saat ----
wx, wy, r = 245, 199.5, 8.3
c.fill(c.blur(c.ellipse(wx-2.4, wy+2.4, r+1, r*.72, 14), .8)*inn, "#0d0a08", .75)
GD = [(0, "#3a2208"), (.45, "#a86f1f"), (.72, "#efbd50"), (1, "#fff6c4")]
c.solid(c.ellipse(wx+6.6, wy-7, 1.9, 1.7), GD, L, 1.4); rg = c.ellipse(wx+9, wy-9.2, 2.6, 2.1)*(1-c.ellipse(wx+9, wy-9.2, 1.6, 1.2)); c.fill(rg, "#efbd50")
c.fill(c.ellipse(wx, wy+1.4, r, r*.80, 14), "#6a420f"); c.solid(c.ellipse(wx, wy, r, r*.80, 14), GD, L, 2.4)
c.fill(c.ellipse(wx, wy, r*.78, r*.60, 14), "#f6efd8")
def marks(d):
    for i in range(12):
        a = i*np.pi/6; x, y = wx+np.cos(a)*r*.62, wy+np.sin(a)*r*.47+np.cos(a)*r*.10; q = .42 if i % 3 else .7
        d.ellipse([(x-q)*SS, (y-q)*SS, (x+q)*SS, (y+q)*SS], fill=255)
c.fill(c._draw(marks), "#3a2a1c", .9)
c.fill(np.maximum(c.stroke([(wx, wy), (wx+3.9, wy-1.6)], .8, False), c.stroke([(wx, wy), (wx-1.4, wy-2.9)], 1, False)), "#141012")
# kenar karartma
c.mul(np.clip((c.Y-196)/50, 0, 1)*(1-spoon), .55)
c.save("agnostic")
