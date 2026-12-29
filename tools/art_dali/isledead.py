"""The True Painting of the Isle of the Dead (1932) uzerine: alacakaranlik, deniz, kayalik ada, tas blok ustunde fincan, ince uzun cubuk."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(224, 272, seed=21); H = 146; L = (.80, -.30, .46)
# ---- gok: ustte lacivert, ufukta sicak isik (sagda daha parlak) ----
c.fill(np.ones_like(c.X), c.ramp(c.Y/H, [(0, "#0f2233"), (.25, "#1f4354"), (.5, "#4c7670"), (.7, "#98a57a"), (.86, "#dcc177"), (.96, "#f5cf74"), (1, "#f8c765")]))
g = np.exp(-((c.X-214)/95)**2-((c.Y-H)/46)**2); c.fill(g, "#ffe79a", .62)
cl = c.noise(1.5, 34); c.fill(np.clip((cl-.60)*3.4, 0, 1)*np.exp(-((c.Y-104)/26)**2), "#8c6a55", .5); c.fill(np.clip((c.shift(cl, 0, -1.4)-.63)*3.4, 0, 1)*np.exp(-((c.Y-106)/24)**2), "#ffdf96", .5)
# ---- deniz ----
Y1 = 176; sea = ((c.Y >= H) & (c.Y < Y1+3)).astype(float)
c.fill(sea, c.ramp((c.Y-H)/(Y1-H), [(0, "#e6c47c"), (.12, "#a9ab83"), (.45, "#527c7c"), (1, "#25444f")]))
rp = c.noise(.45, 9); c.fill(sea*np.clip((rp-.58)*5, 0, 1), "#e8d79a", .45); c.fill(sea*np.clip((.42-rp)*5, 0, 1), "#163039", .35)
c.fill(sea*np.exp(-((c.X-206)/26)**2)*(.35+.65*(c.noise(.4, 5) > .5)), "#ffe9a6", .55)
# ---- ada: ortasi alcak, iki yani yuksek kaya; yatan bir bas gibi ----
RK = [(0, "#15131a"), (.3, "#3c2c28"), (.52, "#7d5534"), (.75, "#c98f4a"), (1, "#ffe2a0")]
top = [(20, 148), (23, 137), (30, 131), (34, 118), (43, 111), (49, 100), (60, 95), (69, 97), (75, 104), (81, 108), (88, 106), (94, 112), (101, 115), (108, 113), (113, 119), (120, 121), (124, 128), (133, 131), (139, 137), (147, 141), (153, 148)]
isl = c.poly(list(curve(top, False, 6))+[(152, 151), (22, 151)])
z = c.noise(10, 6)*30+c.noise(4.4, 2.6)*8+c.noise(1.2, 1.2)*1.2+c.bump(60, 118, 17, 20, 10)+c.bump(110, 132, 16, 12, 6)-c.bump(86, 122, 5, 14, 7)
c.solid(isl, RK, L, 9, bump=z)
for q in ([(56, 100, .5), (52, 116, 1.6), (57, 134, 1.2), (54, 147, .5)], [(80, 108, .6), (84, 122, 2.4), (80, 136, 2), (83, 149, 1)], [(104, 116, .5), (101, 130, 1.4), (105, 146, .8)], [(70, 100, .4), (72, 118, 1), (68, 140, .6)]): c.fill(c.blur(c.stroke(q), .5)*isl, "#120f16", .8)
c.fill(isl*np.clip((c.Y-140)/10, 0, 1), "#7b6a58", .32)
c.fill(isl, "#8a7f63", .16)
# yansima
k = int((2*150-272)*SS); ref = np.roll(isl[::-1], k, 0)*sea*(c.Y > 150); j = (c.noise(.5, 12)-.5)*1.4
rf = np.clip(c.blur(ref, 1)*(1.15-(c.Y-150)/44+j), 0, 1); c.fill(rf, "#20262c", .78)
c.fill(c.poly([(19, 150), (155, 150), (155, 151), (19, 151)]), "#f0d391", .7)
# ---- kara: genis bos duzluk ----
cs = curve([(-6, 180), (30, 177), (70, 180), (110, 176), (150, 178), (190, 174), (232, 176)]); ld = c.poly(list(cs)+[(232, 280), (-6, 280)])
c.fill(ld, c.ramp((c.Y-174)/98, [(0, "#a87d47"), (.1, "#8a6238"), (.35, "#5b3f28"), (.7, "#35251c"), (1, "#170f10")]))
c.px *= 1+((c.noise(.8, 7)-.5)*.24*ld+(c.noise(4, 24)-.5)*.3*ld)[..., None]
c.fill(c.stroke([(x, y) for x, y in cs[::6]], .8), "#f1cf8c", .7)
c.fill(ld*np.exp(-((c.X-230)/70)**2-((c.Y-186)/16)**2), "#f0b963", .3)
# ---- cubugun, blogun ve fincanin uzun golgeleri (isik sagdan arkadan) ----
SH = "#0d090d"
bx = 150  # blok
s = c.poly([(130, 226), (168, 236), (128, 254), (58, 262), (22, 258), (76, 236)]); fade = np.clip((c.X-6)/90, .15, 1)
c.fill(c.blur(s, 1.4)*ld*fade, SH, .72)
s = c.stroke([(121, 216, 1.7), (60, 233.5, 2), (-6, 252.5, 2.6)], smooth=False); c.fill(c.blur(s, .4)*ld, SH, .8)
# ---- cubuk ----
rod = c.stroke([(121, 216, 2.3), (121, 22, 1.8)], smooth=False)
t = np.clip((c.X-(121-1.1))/2.2, 0, 1); c.fill(rod, c.ramp(t, [(0, "#1d1a22"), (.45, "#5b4a40"), (.7, "#e9c27c"), (1, "#fff3c4")]))
c.solid(c.ellipse(121, 21.5, 1.5, 1.5), [(0, "#5b4a40"), (1, "#fff3c4")], L, 1.2)
c.fill(c.blur(c.ellipse(120, 217, 4.4, 1.3), .4), SH, .7)
# ---- blok ----
A, B, C, D = (128, 201), (166, 208), (186, 199), (150, 193); h = 27
c.fill(c.blur(c.poly([(126, 227), (166, 236.5), (187, 226), (187, 229), (166, 240), (124, 230)]), .7), SH, .8)
n = c.noise(1.4, 1.1); n2 = c.noise(5, 5)
fr = c.poly([A, B, (166, 208+h+1), (129, 201+h-1)]); rt = c.poly([B, C, (185, 199+h-1), (166, 208+h+1)]); tp = c.poly([A, B, C, D])
c.fill(fr, np.clip(c.ramp((c.Y-201)/34, [(0, "#54463f"), (1, "#2a2023")])*(1+(n-.5)*.5+(n2-.5)*.4)[..., None], 0, 1))
c.fill(rt, np.clip(c.ramp((c.Y-199)/34, [(0, "#f2cd8b"), (.6, "#c8924f"), (1, "#7d5632")])*(1+(n-.5)*.4+(n2-.5)*.25)[..., None], 0, 1))
c.fill(tp, np.clip(c.ramp((c.X-128)/58, [(0, "#a48a68"), (.6, "#cfae7c"), (1, "#efd096")])*(1+(n-.5)*.3)[..., None], 0, 1))
c.fill(c.stroke([A, B, C], .7, False), "#ffe7ac", .75); c.fill(c.stroke([B, (166, 234)], .7, False), "#ffdf9e", .6)
# ---- fincan ----
PR = [(0, "#3d3b48"), (.3, "#827a7c"), (.55, "#c4b59c"), (.78, "#f3e6c4"), (1, "#fffdf0")]
cx, cy = 156, 200
c.fill(c.blur(c.poly([(152, 199), (162, 202), (142, 205.5), (129, 203.5), (133, 200)], True), .6)*tp, "#241a1c", .75)
hd = c.stroke([(147.5, 186, 2), (142.5, 185, 2.1), (140.5, 189.5, 2.1), (143.5, 194, 1.9), (149, 195, 1.8)]); c.solid(hd, PR, L, 1.3)
cup = c.poly([(146, 182), (166, 182), (165.6, 188), (163, 195), (160, 199.5), (160.5, 201.5), (151.5, 201.5), (152, 199.5), (149, 195), (146.4, 188)]); c.solid(cup, PR, L, 8, bump=c.bump(158, 190, 7, 9, 5))
c.fill(c.stroke([(152.5, 200, .6), (156, 200.6, .7), (160, 200, .6)]), "#6d625f", .7)
rm = c.ellipse(cx, 182, 10.3, 3.3); c.solid(rm, PR, L, 1.4); inn = c.ellipse(cx, 182.2, 9, 2.5); c.fill(inn, c.ramp((c.X-147)/18, [(0, "#d9c8a4"), (.5, "#8c7f78"), (1, "#4a434c")])); c.fill(c.ellipse(cx-.4, 183.1, 7, 1.4), "#2c1a14", .85)
c.fill(c.stroke([(163, 184.4, .6), (162.6, 190, 1), (160.4, 196, .5)]), "#ffffff", .8)
# kenarlar
c.mul(np.clip((c.Y-236)/50, 0, 1), .5); c.mul(np.clip((40-c.X)/60, 0, 1)*np.clip((c.Y-150)/60, 0, 1), .6)
c.save("isledead")
