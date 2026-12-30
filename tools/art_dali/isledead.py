"""The True Painting of the Isle of the Dead (1932) uzerine: bos aksam, ufukta kucuk ada ve uzun duvar, tas blok, icinden ince cubuk yukselen fincan."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(224, 272, seed=21); H = 172; L = (.80, -.30, .46)
# ---- gok: ustte lacivert, ufukta sicak isik (sagda daha parlak) ----
c.fill(np.ones_like(c.X), c.ramp(c.Y/H, [(0, "#0f2233"), (.25, "#1f4354"), (.5, "#47716f"), (.7, "#93a27a"), (.86, "#d9bf78"), (.96, "#f3cd74"), (1, "#f8c765")]))
g = np.exp(-((c.X-222)/95)**2-((c.Y-H)/46)**2); c.fill(g, "#ffe79a", .6)
cl = c.noise(1.3, 40); c.fill(np.clip((cl-.62)*3.4, 0, 1)*np.exp(-((c.Y-140)/18)**2), "#8c6a55", .42); c.fill(np.clip((c.shift(cl, 0, -1.2)-.65)*3.4, 0, 1)*np.exp(-((c.Y-142)/17)**2), "#ffdf96", .42)
# ---- deniz: ince, durgun bir serit ----
Y1 = 187; sea = ((c.Y >= H) & (c.Y < Y1+3)).astype(float)
c.fill(sea, c.ramp((c.Y-H)/(Y1-H), [(0, "#e2c27e"), (.2, "#a3a783"), (.55, "#527c7c"), (1, "#2a4c56")]))
rp = c.noise(.4, 10); c.fill(sea*np.clip((rp-.58)*5, 0, 1), "#e8d79a", .4); c.fill(sea*np.clip((.42-rp)*5, 0, 1), "#163039", .3)
# ---- kucuk ada: alcak kaya, onunde ufuk boyunca uzanan uzun duvar ----
W0 = H+3  # su cizgisi
RK = [(0, "#241f25"), (.35, "#463733"), (.6, "#73573f"), (.85, "#b0834f"), (1, "#e6bd7e")]
top = [(24, W0), (27, 167), (30, 162), (33, 155), (37, 151), (41, 151.5), (44, 155), (48, 157), (51, 154.5), (55, 156), (58, 161), (63, 163.5), (68, 167), (76, 169), (84, W0)]
isl = c.poly(list(curve(top, False, 6)))
c.solid(isl, RK, L, 7, bump=c.noise(3.4, 2.6)*6+c.noise(1.1, 1)*1.2+c.bump(39, 160, 6, 9, 4)+c.bump(54, 162, 5, 7, 3)-c.bump(46, 162, 2, 8, 2))
wall = c.poly([(20, W0), (20, 167.4), (64, 167.2), (64, 166.4), (70, 166.4), (70, 167.6), (104, 168), (104, 168.8), (133, 169.2), (133, W0)])
c.fill(wall, c.ramp((c.X-14)/125, [(0, "#4b4140"), (.5, "#675548"), (1, "#947657")])*(1+(c.noise(.8, 1.4)-.5)*.35)[..., None])
c.fill(c.stroke([(20, 167.6), (64, 167.4)], .6, False)+c.stroke([(70, 167.8), (104, 168.2)], .6, False)+c.stroke([(104, 169), (133, 169.4)], .6, False), "#dcb981", .7)
c.fill(c.poly([(65.6, W0), (65.6, 169), (68.4, 169), (68.4, W0)]), "#17131a", .9)
# duvarin onunde alcak kayalik kiyi, iki ucta suya karisir
rs = np.random.default_rng(4); xs = np.linspace(8, 152, 37); e = np.clip(np.minimum(xs-8, 152-xs)/22, 0, 1)
sh = [(x, W0-(.3+2.6*k*(.35+rs.random()))) for x, k in zip(xs, e)]; shore = c.poly([(8, W0+.4)]+sh+[(152, W0+.4)])
c.solid(shore, RK, L, 1.6, bump=c.noise(1.2, 1.6)*2)
isl = np.maximum(isl, shore)
ref = np.roll(np.maximum(isl, wall)[::-1], int((2*W0-272)*SS), 0)*(c.Y > W0)*sea; j = (c.noise(.4, 9)-.5)*1.6
c.fill(np.clip(c.blur(ref, .7)*(1.05-(c.Y-W0)/14+j), 0, 1), "#20262c", .7)
c.fill(c.poly([(9, W0+.1), (151, W0+.1), (151, W0+.6), (9, W0+.6)]), "#f0d391", .4)
# ---- kara: genis bos duzluk ----
cs = curve([(-6, 189), (30, 187), (70, 188.6), (110, 186), (150, 187.4), (190, 185), (232, 186)]); ld = c.poly(list(cs)+[(232, 280), (-6, 280)])
c.fill(ld, c.ramp((c.Y-184)/88, [(0, "#a87d47"), (.1, "#8a6238"), (.35, "#664830"), (.7, "#4d3525"), (1, "#2a1b17")]))
c.px *= 1+((c.noise(.7, 7)-.5)*.22*ld+(c.noise(4, 24)-.5)*.3*ld)[..., None]
c.fill(c.stroke([(x, y) for x, y in cs[::6]], .8), "#f1cf8c", .6)
c.fill(ld*np.exp(-((c.X-230)/70)**2-((c.Y-196)/15)**2), "#f0b963", .3)
# ---- blok, fincan ve cubugun uzun golgesi (isik sagdan arkadan) ----
SH = "#0d090d"
A, B, C, D = (118, 218), (158, 226), (182, 215.6), (143, 209); h = 27
fade = np.clip((c.X+60)/110, .4, 1)
sb = c.poly([(143, 236), (99, 241), (74, 250), (114, 258), (158, 253)])  # blok
sc = c.poly([(104, 244.6), (90, 246), (74, 246.6), (56, 246.8), (51, 250), (49, 255), (51, 259.6), (58, 261.4), (76, 258), (92, 254.6), (106, 254)])  # fincan
sr = c.stroke([(52, 254.8, 1.9), (-6, 260.6, 2.3)], smooth=False)  # cubuk
c.fill(np.maximum.reduce([c.blur(sb, .9), c.blur(sc, .7), c.blur(sr, .4)])*ld*fade, SH, .74)
# ---- blok ----
c.fill(c.blur(c.poly([(116, 244), (158, 254), (184, 242), (184, 245), (158, 257), (114, 247)]), .7), SH, .8)
n = c.noise(1.4, 1.1); n2 = c.noise(5, 5)
fr = c.poly([A, B, (158, B[1]+h+.6), (119, A[1]+h-1)]); rt = c.poly([B, C, (181, C[1]+h-1), (158, B[1]+h+.6)]); tp = c.poly([A, B, C, D])
c.fill(fr, np.clip(c.ramp((c.Y-218)/36, [(0, "#5a4a42"), (1, "#2a2023")])*(1+(n-.5)*.35+(n2-.5)*.35)[..., None], 0, 1))
c.fill(rt, np.clip(c.ramp((c.Y-215)/36, [(0, "#f2cd8b"), (.6, "#c8924f"), (1, "#7d5632")])*(1+(n-.5)*.3+(n2-.5)*.25)[..., None], 0, 1))
c.fill(tp, np.clip(c.ramp((c.X-118)/64, [(0, "#a48a68"), (.6, "#cfae7c"), (1, "#efd096")])*(1+(n-.5)*.25)[..., None], 0, 1))
c.fill(c.stroke([A, B, C], .7, False), "#ffe7ac", .7); c.fill(c.stroke([B, (158, 252)], .7, False), "#ffdf9e", .55)
# ---- fincan: bos, icinden ince cubuk yukselir ----
PR = [(0, "#3d3b48"), (.3, "#827a7c"), (.55, "#c4b59c"), (.78, "#f3e6c4"), (1, "#fffdf0")]
cx, y0 = 151, 192
c.fill(c.blur(c.poly([(149, 214.5), (154, 218.6), (144, 220.6), (130, 219.6), (120, 218), (128, 214.6)], True), .7)*tp, "#241a1c", .75)
hd = c.stroke([(140, 197, 2.6), (133.5, 195.4, 2.7), (130.6, 201.4, 2.7), (134.4, 207.4, 2.5), (142.4, 208.6, 2.4)]); c.solid(hd, PR, L, 1.6)
cup = c.poly(list(curve([(cx-14, y0), (cx-13.4, y0+8), (cx-10.6, y0+16), (cx-6.4, y0+21.6), (cx-6, y0+24.6)], False, 6))+list(curve([(cx-3, y0+25.8), (cx+3, y0+25.8)], False, 4))+list(curve([(cx+6, y0+24.6), (cx+6.4, y0+21.6), (cx+10.6, y0+16), (cx+13.4, y0+8), (cx+14, y0)], False, 6)))
c.solid(cup, PR, L, 11, bump=c.bump(cx+3, y0+9, 9, 11, 6))
c.fill(c.stroke([(cx-6, y0+22, .6), (cx, y0+23.4, .7), (cx+6, y0+22, .6)]), "#6d625f", .6)
rm = c.ellipse(cx, y0, 14.4, 4.6); c.solid(rm, PR, L, 1.4)
inn = c.ellipse(cx, y0+.2, 12.8, 3.7); c.fill(inn, c.ramp((c.X-cx+13)/26, [(0, "#e3d2ab"), (.45, "#a59786"), (1, "#4a434c")])); c.fill(c.blur(c.ellipse(cx, y0+3, 11, 2.2), .8)*inn, "#3a3036", .7)
rx = cx+1  # cubuk
rod = c.stroke([(rx, y0+3.6, 2.2), (rx, 15, 1.7)], smooth=False)*np.where(c.Y > y0, inn, 1)
c.fill(c.blur(c.stroke([(rx-1, y0+2.6), (rx-9, y0+.2)], 1.6, False), .3)*inn, "#2a2028", .7)
c.fill(rod, c.ramp(np.clip((c.X-(rx-1.1))/2.2, 0, 1), [(0, "#1d1a22"), (.4, "#5b4a40"), (.68, "#e9c27c"), (1, "#fff3c4")]))
c.fill(c.stroke([(cx-13.2, y0+1.4, .7), (cx-7, y0+3.9, .9), (cx, y0+4.4, .9), (cx+7, y0+3.8, 1), (cx+13.2, y0+1.2, .8)]), "#fff6da", .85)
c.fill(c.stroke([(cx+10, y0+5.6, .7), (cx+8.8, y0+11, 1.2), (cx+5.4, y0+17.6, .6)]), "#ffffff", .75)
# kenarlar
c.mul(np.clip((c.Y-252)/40, 0, 1), .5); c.mul(np.clip((40-c.X)/60, 0, 1)*np.clip((c.Y-190)/50, 0, 1), .8)
c.save("isledead")
