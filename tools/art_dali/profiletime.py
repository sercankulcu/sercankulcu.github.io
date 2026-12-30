"""Profile of Time (tasarim 1977, dokum 1984) uzerine: altin agacin catalina serilmis yesil yumusak saat; kenari bir erkek profili, ucu uzun bir damla."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kit import Canvas, SS, curve
c = Canvas(204, 288, seed=3); L = np.array([-.55, -.62, .56]); L /= np.linalg.norm(L)
BR = [(0, "#0d0805"), (.25, "#33210f"), (.48, "#6e4d22"), (.68, "#b0843f"), (.86, "#e6c479"), (1, "#fff3cc")]
GO = [(0, "#2c1406"), (.30, "#83501a"), (.55, "#cf9438"), (.76, "#f3cc72"), (1, "#fffbe6")]
GR = [(0, "#010f0b"), (.35, "#062e24"), (.6, "#0f5a45"), (.82, "#288a69"), (1, "#9fe0c0")]
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
# ---- studyo: ustu karanlik, alti acik gri ----
c.fill(np.ones_like(c.X), c.ramp(np.clip(c.Y/288+(c.noise(20, 40)-.5)*.03, 0, 1), [(0, "#0c0a0d"), (.35, "#1c191c"), (.62, "#4f4b4b"), (.80, "#96918c"), (1, "#c3beb6")]))
# ---- kaide: ince tunc levha, derzleri var ----
A, B, C, D = (30, 256), (128, 236), (196, 251), (104, 276); th = 7
c.mul(c.blur(c.poly([(22, 264), (120, 246), (200, 258), (108, 290)]), 4), .35)
tp = c.poly([A, B, C, D]); lf = c.poly([A, D, (D[0], D[1]+th), (A[0], A[1]+th)]); rt = c.poly([D, C, (C[0], C[1]+th), (D[0], D[1]+th)])
g = c.noise(5, 9); c.fill(tp, c.ramp(np.clip(.30+(g-.5)*.5+.2*np.exp(-((c.X-70)/40)**2), 0, 1), BR)); c.fill(lf, c.ramp(np.clip(.72+(g-.5)*.4, 0, 1), BR)); c.fill(rt, c.ramp(np.clip(.36+(g-.5)*.4, 0, 1), BR))
mix = lambda p, q, t: (p[0]*(1-t)+q[0]*t, p[1]*(1-t)+q[1]*t)
jo = np.maximum.reduce([c.stroke([mix(A, D, t), mix(B, C, t)], .8, False) for t in (.36, .70)]+[c.stroke([mix(A, B, .52), mix(D, C, .52)], .8, False)]); c.mul(jo*tp, .35)
c.fill(c.stroke([A, D, C], .9, False), "#f2d79a", .8)
# ---- agac: egik, burgulu govde ----
bark = c.noise(11, 2)*3.4+c.noise(1.4, 1)*.8+c.noise(12, 8)*6
def limb(ps, r=6, st=BR, b=1.):
    m = np.maximum.reduce([c.stroke(p) for p in ps]); c.mul(c.blur(c.shift(m, 1, 1.5), 1.5)*.6, .6); c.solid(m, st, L, r, bump=bark*b); return m
def cut(x, y, rx, ry, a): c.solid(c.ellipse(x, y, rx, ry, a), GO, L, 1.5); c.fill(c.ellipse(x, y, rx*.55, ry*.55, a), "#8a5a22", .6)
limb([[(132, 130, 15), (122, 96, 12), (108, 66, 10), (104, 50, 9), (110, 32, 8), (108, 16, 6.6)], [(104, 54, 8), (90, 44, 6.6), (76, 40, 6)]], 5, b=.6); cut(108, 15, 3.4, 2, -8); cut(75, 39.8, 2, 3.1, 10)
limb([[(136, 134, 15), (158, 116, 12), (174, 94, 10), (180, 72, 8.6), (190, 56, 7.4)]], 5, b=.6); cut(190.6, 55, 3.6, 2.2, 24)
c.mul(c.blur(c.ellipse(142, 254, 44, 8), 3)*tp, .4)
roots = [[(148, 226, 18), (136, 242, 10), (116, 249, 6), (94, 250, 4), (78, 255, 1.6)], [(150, 226, 18), (146, 246, 11), (132, 258, 6), (114, 262, 4), (100, 268, 1.6)], [(156, 226, 18), (164, 242, 10), (176, 248, 5), (187, 250, 1.6)], [(152, 226, 18), (154, 246, 10), (150, 257, 5), (138, 265, 1.8)], [(116, 249, 4), (104, 256, 2.6), (90, 259, 1.2)]]
tw = [(132, 126, 20), (136, 146, 21), (146, 168, 23), (156, 190, 24), (158, 210, 25), (153, 230, 27)]
limb(roots, 7, b=.35); tr = limb([r[:2] for r in roots]+[tw], 10)
for k, o in enumerate((-7, -2.5, 3, 7.5)):                                      # burgu olukleri
    p = [(x+o*(w/22)+3*np.sin(i*.9+k), y, 1.5 if 0 < i < 5 else .6) for i, (x, y, w) in enumerate(tw)]; q = c.stroke(p); c.mul(c.blur(q, .6)*tr, .45); c.fill(c.blur(c.shift(q, 1.2, .3), .5)*tr, "#e6bf72", .35)
for i in range(6): c.mul(c.stroke([(139+i*2.1, 152+i*6, .8), (145+i*2, 151+i*6, 1.2), (150+i*1.6, 154+i*6, .6)])*tr, .72)
c.mul(c.blur(c.shift(1-tr, -9, -2), 5)*tr*np.clip((244-c.Y)/8, 0, 1), .5)                                # govdenin golge yani
# ---- saat ----
O = [(100, 82), (126, 82), (150, 87), (167, 101), (170, 118), (159, 132), (146, 137), (141, 146), (136, 139), (124, 137), (113, 143), (107, 156), (106, 172), (103, 188), (95, 200), (86, 207),
     (72, 206), (60, 201), (51, 196), (46, 189), (47, 182), (51, 178), (46, 174), (44, 170), (48, 166.5), (42, 163), (42, 159), (46, 155), (36, 152), (33, 147), (41, 136), (47, 126), (46, 118), (50, 105), (60, 93), (78, 85)]
ol = curve(O, True, 14); m = c.poly(ol)
c.mul(c.blur(c.shift(m, 5, 8), 4)*np.maximum(tr, .0), .7); c.mul(c.blur(c.shift(m, 2, 4), 2)*tr, .5)
bk = np.maximum.reduce([c.shift(m, .45*i, .5*i) for i in range(1, 9)]); c.solid(bk, [(0, '#1f0e04'), (.6, '#6b3f14'), (1, '#c08a3a')], (.3, .5, .6), 2)
# uzun damla: once kenar altinda toplanan kivrimlar, sonra incelen uc
drop = c.poly([(66, 201), (100, 197), (97, 208), (90, 216), (87, 225), (89, 234), (90, 241), (86, 249), (82, 241), (82, 233), (82, 224), (78, 215), (70, 209)], True)
c.solid(drop, GO, L, 5, bump=np.sin((c.Y-.02*(c.X-84)**2)*1.15)*np.clip((222-c.Y)/8, 0, 1)*.8)
c.fill(c.stroke([(84.4, 236, .7), (84.2, 240, 1.4), (84.8, 244, .6)]), "#fffdf0", .9)
c.solid(c.stroke([(141, 138, 5), (141.4, 146, 3.4), (141, 152, 3.8), (141, 154, 3)]), GO, L, 2)
# yumusak kumas gibi: ustte dala oturur, omuzda kivrilir, asagi sarkar
wave = 9*np.exp(-((c.Y-(108-.10*(c.X-100)+.004*(c.X-100)**2))/11)**2)*(1-sm((70-c.X)/20))+7*np.exp(-((c.X-(72+5*np.sin(c.Y*.045)))/10)**2)*sm((c.Y-110)/25)+4*np.exp(-((c.X-c.Y*.2-62)/5)**2)*sm((c.Y-140)/20)
c.solid(m, GR, L, 16, bump=wave+c.noise(.8)*.35+c.noise(9)*3)
hl = c.stroke([(64, 104, 1), (76, 94, 4), (96, 89.5, 5), (120, 88.5, 4), (140, 92, 1)]); c.fill(c.blur(hl, 2)*m, "#a9ebca", .5); c.mul(np.clip(c.blur(c.stroke([(166, 118, 6), (150, 131, 10), (128, 134, 9), (108, 142, 8), (100, 160, 8), (98, 186, 8)]), 4), 0, 1)*m, .55)
rw = 4.6+1.5*np.sin(np.arange(len(ol))*.045+1)+.7*np.sin(np.arange(len(ol))*.13)
rim = c.stroke([(*p, w) for p, w in zip(ol[::3], rw[::3])]+[(*ol[0], rw[0])], smooth=False); c.mul(c.blur(c.shift(rim, 1, 1.6), 1.2)*m, .5); c.solid(rim, [(0, '#200d03'), (.35, '#6e3f12'), (.6, '#c08430'), (.78, '#f0c567'), (.9, '#fff0bd'), (1, '#ffffff')], L, 2.6, bump=c.noise(3)*1.6+c.blur(rim, .5)*2.6)
F = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", int(14*SS))
nm = np.zeros_like(c.X)
for t, x, y, a in ((12, 109, 95, -4), (1, 134, 97, 8), (2, 156, 111, 14), (3, 145, 124, 8), (4, 118, 126, 0), (5, 97, 145, -6), (6, 96, 171, -6), (7, 87, 193, -8), (8, 66, 188, -10), (9, 58, 167, -14), (10, 57, 128, -12), (11, 77, 100, -14)):
    im = Image.new("L", (30*SS, 30*SS), 0); ImageDraw.Draw(im).text((15*SS, 15*SS), str(t), font=F, fill=255, anchor="mm", stroke_width=1); im = im.rotate(-a, Image.BICUBIC); f = Image.new("L", (c.W, c.H), 0); f.paste(im, (int((x-15)*SS), int((y-15)*SS))); nm = np.maximum(nm, np.asarray(f, float)/255)
hd = np.maximum.reduce([c.stroke([(80, 122, 1.6), (90, 114, 3.2), (106, 109, 2.4), (122, 109, 3.6), (134, 112, .6)]), c.stroke([(83, 114, 1.4), (79, 126, 2.8), (79, 144, 2.2), (78, 160, 3.6), (75, 177, .6)]), c.ellipse(81, 119, 3.8, 3.8)])
for q in (nm, hd): c.mul(c.blur(c.shift(q, 1, 1.4), .7)*m, .45); c.solid(q, GO, L, 1.3)
c.save("profiletime", colors=170)
