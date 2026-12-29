"""Portrait of Mrs. Isabel Styler-Tas (1945) uzerine: kurk sapkali, kirmizi mantolu profil ve karsisinda ayni profili tasiyan kaya."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 220, seed=9); L = np.array([.34, -.58, .74]); L /= np.linalg.norm(L); H = 176

# ---- gok: ustte agir bulut, ufukta soluk isik ----
c.vgrad(0, H, [(0, "#3f5d78"), (.3, "#6d8c9b"), (.58, "#a9b8ac"), (.82, "#e4d7a6"), (1, "#f6dd9a")])
cl = c.noise(9, 30)*.7+c.noise(3, 9)*.3; k = np.clip((cl-.47)*5, 0, 1)*np.clip(1.15-c.Y/92, 0, 1)
c.fill(c.blur(k, .8), "#34414f", .78); c.fill(np.clip(c.shift(k, 0, -2.4)-k, 0, 1), "#d8d3bd", .35)
c.fill(np.clip((c.noise(1.2, 30)-.6)*3, 0, 1)*np.clip((c.Y-90)/40, 0, 1)*(c.Y < H), "#fff3c6", .4)
# ---- uzak tepeler, ova ----
m = c.poly(list(curve([(100, 173), (122, 169), (138, 171), (158, 166), (176, 170), (200, 172), (288, 169)]))+[(288, 180), (100, 180)]); c.fill(m, "#8e9a96")
c.vgrad(H-1, 220, [(0, "#ddbd80"), (.18, "#c79a5c"), (.55, "#9f7040"), (1, "#5f3c25")]); c.px *= 1+((c.noise(.7, 8)-.5)*.2*(c.Y > H-1))[..., None]

# ---- iki profilin ortak cizgisi (saga bakar, yuz boyu 70 birim) ----
FACE = [(98, 62), (100.6, 69), (101.8, 76), (101.4, 81), (99.4, 86.4), (101.8, 92), (105.4, 98), (108.6, 103), (107.6, 106), (102.6, 107.4), (102.4, 110), (104.4, 113), (103.4, 115.4), (101.4, 116.2), (103.6, 118.4), (102.8, 121.6), (100, 124), (101.2, 128), (100.2, 132.4), (96.6, 135.8), (90.6, 136.8), (84, 135), (78, 131)]
face = curve(FACE, False, 8)

# ---- kaya: ayni profil, aynali ve daha uzakta ----
R = lambda p: np.array([(281-(x-32)*.86, 52+(y-40)*.92) for x, y in p])
rf = R(face); rng = np.random.default_rng(3); rf = rf+np.cumsum(rng.normal(0, .16, rf.shape), 0)*.5+rng.normal(0, .25, rf.shape)
base = [(243.5, 154), (241, 160), (235, 166), (226, 171), (216, 175), (204, 180), (212, 184), (292, 188), (292, 62), (284, 55), (277, 58), (268, 50), (258, 54), (249, 51), (240, 56), (232, 60), (226, 66)]
rk = c.poly(list(rf)+base)
xc = lambda x, y: tuple(R([(x, y)])[0])
b = c.bump(*xc(94, 78), 9, 7, 5)+c.bump(*xc(104, 102), 5, 6, 5)+c.bump(*xc(84, 108), 12, 9, 6)+c.bump(*xc(99, 131), 6, 6, 5)+c.bump(*xc(74, 124), 14, 9, 5)-c.bump(*xc(93, 90), 7, 4, 7)-c.bump(*xc(98, 116.4), 7, 1.6, 4)-c.bump(*xc(97, 124.5), 6, 2.4, 3)+c.bump(256, 168, 22, 12, 7)
z = b*1.5+c.noise(13, 7)*17+c.noise(4.5, 2.6)*5+c.noise(1.6, 1.2)*1.1
RK = [(0, "#38251f"), (.3, "#7a5136"), (.55, "#b88752"), (.78, "#e2bd80"), (1, "#fff0c0")]
c.mul(c.blur(c.poly([(206, 180), (292, 184), (292, 196), (200, 188)]), 1.5), .45)
c.solid(rk, RK, np.array([-.30, -.62, .62]), 9, bump=z)
for q, w in ([(xc(60, 74)), xc(66, 96), xc(60, 118), xc(64, 140)], .9), ([xc(78, 72), xc(76, 88), xc(80, 98)], .7), ([xc(48, 90), xc(52, 112), xc(46, 134)], .8): c.fill(c.stroke(q, w)*rk, "#2c1a16", .55)
# goz yerinde karanlik magara
cv = c.poly([xc(98, 91.5), xc(97, 86.5), xc(92, 84.4), xc(86, 86), xc(83.6, 91), xc(88, 93.4), xc(94, 93.6)], True)
c.fill(c.blur(cv, .5), "#6d4328", .6); c.fill(cv, "#150d10"); c.fill(c.stroke([xc(97.4, 86), xc(92, 83.8), xc(85.6, 85.6)], .9), "#ffe6b0", .8)
# yokus yukari yol: ovadan boyuna, ceneye, oradan magaraya
road = [(196, 189, 6.4), (218, 185, 5), (238, 180, 3.8), (254, 174, 3), (262, 166, 2.5), (258, 158, 2.1), (249, 152.6, 1.8), (247, 146, 1.6), (253, 139, 1.4), (257, 131, 1.2), (251, 124, 1.1), (244, 118, .9), (240, 110, .8), (236, 101, .7)]
rd = c.stroke(road); c.fill(c.blur(c.shift(rd, .5, 1), .3), "#4a3022", .75); c.fill(rd, "#dcbc84"); c.fill(c.shift(rd, 0, -.6)*rd, "#f4dcaa", .7)
# selviler: sapkanin yerini tutar
def cypress(x, y, h, w):
    m = c.poly([(x, y-h), (x+w*.32, y-h*.7), (x+w*.5, y-h*.3), (x+w*.3, y), (x-w*.3, y), (x-w*.5, y-h*.3), (x-w*.3, y-h*.72)], True)
    c.solid(m, [(0, "#0c1a18"), (.45, "#23402f"), (.8, "#5d7442"), (1, "#b9b56c")], L, w*.45, bump=c.noise(1.2, .5)*2.4)
CY = [(231, 67, 22, 6), (285, 62, 27, 7), (240, 62, 30, 7), (276, 62, 34, 7.6), (249, 60, 41, 8), (267, 60, 37, 7.6), (258, 59, 48, 8.6), (236, 70, 15, 5.4), (246, 66, 20, 6), (255, 65, 24, 6.4), (264, 66, 19, 6), (272, 66, 23, 6.4), (282, 68, 17, 6)]
for q in CY: c.mul(c.blur(c.ellipse(q[0]+1, q[1]+.6, q[3]*.8, 1.6), .6), .6); cypress(*q)
# ---- filizlenen uzun koltuk degnekleri ----
WD = [(0, "#2c1c14"), (.5, "#8a6440"), (1, "#f0d29a")]
def crutch(x, y, top, w, seed):
    r = np.random.default_rng(seed); c.fill(c.blur(c.stroke([(x, y, w), (x-24, y+5, w*1.3)], smooth=False), .4), "#4a2f20", .5)
    s = c.stroke([(x, y, w*.75), (x+.5, (y+top)/2, w), (x, top+13, w*1.1)]); fk = [c.stroke([(x, top+14, w), (x+k*4.2, top+7, w*.95), (x+k*4.4, top, w*.8)]) for k in (-1, 1)]
    bar = c.stroke([(x-6.6, top+.6, w*1.3), (x, top+2, w*1.35), (x+6.6, top+.2, w*1.3)])
    tw, lf = [], np.zeros_like(c.X)
    for k in (-6, -1.5, 3, 6.4):
        hh = r.uniform(8, 24); lean = k*.9+r.uniform(-3.4, 3.4); q = [(x+k, top), (x+k+lean*.3, top-hh*.5), (x+k+lean, top-hh)]; tw.append(c.stroke([a+(v,) for a, v in zip(q, (1.1, .8, .5))]))
        for t in np.linspace(.34, 1, 5):
            for sd in (-1, 1): lf = np.maximum(lf, c.ellipse(x+k+lean*t*t+sd*1.7, top-hh*t-.6, 1.8, .85, sd*-35))
    c.solid(np.maximum.reduce([s, bar]+fk+tw), WD, L, w*.6); c.solid(lf, [(0, "#29402a"), (.5, "#6f8a45"), (1, "#dfe08a")], L, .8)
crutch(158, 181, 82, 1.5, 4); crutch(184, 186, 62, 1.9, 8)

# ---- uzun, sapkali, koyu silueler ----
def man(x, y, h):
    c.fill(c.blur(c.stroke([(x, y, h*.09), (x-h*1.2, y+h*.24, h*.12)], smooth=False), .3), "#4a2f20", .6)
    m = np.maximum.reduce([c.poly([(x-h*.075, y), (x-h*.10, y-h*.45), (x-h*.075, y-h*.76), (x+h*.075, y-h*.76), (x+h*.11, y-h*.4), (x+h*.09, y)]), c.ellipse(x, y-h*.83, h*.05, h*.075), c.poly([(x-h*.11, y-h*.87), (x+h*.11, y-h*.87), (x+h*.10, y-h*.90), (x-h*.10, y-h*.90)]), c.poly([(x-h*.055, y-h*.9), (x+h*.055, y-h*.9), (x+h*.05, y-h*1.02), (x-h*.05, y-h*1.02)])])
    c.fill(m, "#241a20"); c.fill(m*c.shift(1-m, -.6, 0), "#8d6a4c", .7)
man(141, 184, 23); man(171, 190, 28); man(148.5, 186, 20)

# ---- ISABEL ----
SK = [(0, "#6b3f34"), (.3, "#b27a60"), (.55, "#dfb18f"), (.78, "#f6d9b8"), (1, "#fff3dc")]
# boyun
nk = c.poly([(82, 132), (80, 146), (81, 158), (86, 172), (40, 176), (44, 150), (48, 118), (70, 118)]); c.solid(nk, SK, L, 14, bump=c.bump(62, 150, 7, 22, 3, 14))
c.fill(c.blur(c.poly([(97, 136), (84, 135), (68, 124), (62, 138), (70, 152), (84, 149)]), 2.4)*nk, "#6e3a30", .55)
# yuz
fc = c.poly(list(face)+[(70, 124), (62, 118), (56, 108), (54, 90), (56, 62)])
b = c.bump(90, 74, 13, 10, 3)+c.bump(82, 108, 11, 9, 4.2)+c.bump(104, 102, 4.2, 5, 3.4)+c.bump(99.5, 130, 5, 5, 3)+c.bump(74, 126, 12, 6, 2.4, -14)-c.bump(93, 89, 6, 4.4, 3.4)+c.bump(91.4, 89.6, 3.6, 2.6, 2.2)-c.bump(95.5, 107, 2, 5, 1.2, -20)-c.bump(97, 124.4, 5, 2, 1.4)+c.bump(100, 112.6, 4, 2, 1.2)+c.bump(100, 119.4, 4, 2, 1.3)+c.bump(97, 82, 5, 2, 1.6)
c.solid(fc, SK, L, 13, bump=b)
c.fill(c.blur(c.ellipse(83, 109, 8, 6), 2.6)*fc, "#e58a72", .20)
# goz: yandan
ey = c.poly([(97.4, 89), (95.6, 86.6), (92, 86), (88, 88.6), (91.6, 90.8), (95.4, 91.2)], True)*fc
c.fill(ey, "#f3ebe0"); ir = c.ellipse(94.9, 88.8, 1.7, 2.4)*ey; c.fill(ir, "#5a4030"); c.fill(c.ellipse(95.3, 88.8, .9, 1.4)*ey, "#120c0c"); c.fill(c.ellipse(94.6, 87.8, .5, .5), "#ffffff")
c.fill(c.stroke([(98.6, 87.8, 1), (95.8, 85.8, 1.5), (92, 85.2, 1.4), (87, 88.2, .8)]), "#2a1814"); c.fill(c.stroke([(96.6, 91.4, .5), (92, 91.2, .6), (88.4, 89.2, .4)]), "#8a5344", .8)
c.fill(c.stroke([(97.4, 84, .4), (93, 82.8, .7), (87.4, 85, .4)]), "#a0654f", .7)
c.fill(c.stroke([(99.6, 79.4, 1), (94.4, 77.2, 1.5), (86, 78.8, 1.2), (80.4, 82.4, .5)]), "#3b241c", .92)
c.fill(c.blur(c.ellipse(101.4, 106, 1.9, 1.1, -14), .25)*fc, "#6a2e26", .9); c.fill(c.stroke([(98, 101.6, .4), (96.8, 104.6, .8), (98.4, 107, .5)]), "#a8674f", .7)
up = c.poly([(103.6, 111.4), (105, 113.6), (101.4, 116.3), (94.6, 116.5), (98.6, 113.2)], True)*fc; lo = c.poly([(101.4, 116.3), (104.2, 118.2), (103, 121), (99, 120.4), (94.6, 116.7)], True)*fc
c.fill(up, "#a03732"); c.fill(lo, "#c4524a"); c.fill(c.ellipse(101.4, 118.4, 1.5, .8), "#ffc4b0", .8); c.fill(c.stroke([(101.6, 116.3, .7), (98, 116.4, .7), (93.8, 116.8, .5)]), "#4d1417")
# sac: sapkanin altinda, enseye toplu
HR = [(0, "#120a0a"), (.45, "#3a2018"), (.75, "#74472b"), (1, "#b98250")]
hr = c.poly([(97, 60), (92, 68), (82, 72.6), (74, 79), (71, 90), (70, 98), (64, 101), (61, 112), (61, 124), (54, 134), (42, 136), (33, 127), (30, 108), (33, 80), (40, 58), (70, 52)], True)
c.mul(c.blur(c.shift(hr, 1.6, 1.6), 1)*fc*(1-hr), .5)
u = (c.X-30)*.35+(c.Y-60)*.9; st = np.sin((np.hypot(c.X-104, (c.Y-56)*1.05)+c.noise(7, 7)*9)*2.1); c.solid(hr, HR, L, 10, bump=st*.20+c.noise(5, 5)*4+c.bump(45, 122, 11, 11, 6))
# kulak ve inci
er = c.poly([(72, 96), (67.4, 94.4), (64.4, 99), (65.6, 106), (68.4, 112), (71, 110), (71.6, 104)], True); c.solid(er, SK, L, 3, bump=-c.bump(69, 102, 2, 4, 2)); c.fill(c.stroke([(70.6, 98, .5), (67, 98, .8), (67, 104, .7), (69.4, 107, .5)]), "#8d4c3c", .8)
# yuksek kurk sapka
hat = [(103, 66), (107, 52), (108, 36), (103, 20), (90, 9), (68, 5), (46, 9), (31, 21), (25, 38), (27, 54), (34, 66), (52, 63), (70, 66), (88, 69)]
hm = c.poly(hat, True); rng = np.random.default_rng(6)
def fur(n, lo, hi, w):
    def fn(d):
        for _ in range(n):
            x, y = rng.uniform(24, 109), rng.uniform(5, 69)
            if not hm[int(y*SS), int(min(x, 287)*SS)] > .5: continue
            a = np.arctan2((y-54)*.8+rng.normal(0, 5), x-67+rng.normal(0, 6)); l = rng.uniform(lo, hi); e = l*.35
            d.line([(x*SS, y*SS), ((x+np.cos(a)*l*.55)*SS, (y+np.sin(a)*l*.55+e*.2)*SS), ((x+np.cos(a)*l)*SS, (y+np.sin(a)*l+e)*SS)], fill=255, width=w)
    return c._draw(fn)
c.mul(c.blur(c.shift(hm, 1, 3), 1.4)*fc, .5)
dk = fur(5200, 3, 6, 3); full = np.maximum(hm, dk); c.solid(full, [(0, "#0f0a0c"), (.5, "#2e1f1c"), (.8, "#5f4330"), (1, "#96704a")], L, 24, bump=c.noise(4, 3)*4)
c.fill(fur(2600, 3, 6, 2)*np.clip(.25+c.bump(88, 26, 34, 30, 1), 0, 1), "#a57d53", .75); c.fill(fur(2000, 3, 5.5, 2), "#120b0d", .6); c.fill(fur(520, 3, 6, 2)*c.bump(90, 22, 26, 20, 1), "#ecca90", .8)
# kirmizi manto
RD = [(0, "#22050b"), (.4, "#650f15"), (.68, "#a51d1d"), (.88, "#cf3d2c"), (1, "#f08260")]
co = c.poly([(37, 160), (24, 166), (8, 174), (-6, 184), (-6, 226), (136, 226), (133, 206), (125, 190), (112, 178), (98, 171), (88, 166)], True)
c.mul(c.blur(c.shift(co, 7, 3), 3), .6)
b = c.bump(104, 200, 16, 18, 9)+c.bump(18, 192, 16, 20, 7)-c.bump(52, 200, 3, 34, 3.4, 8)-c.bump(122, 206, 2.6, 20, 2.4, -16)+c.noise(12, 4)*4
c.solid(co, RD, L, 14, bump=b)
cr = c.poly([(41, 148), (35, 157), (36, 170), (58, 177), (82, 178), (97, 172), (95, 163), (89, 156), (84, 156.6), (77, 161), (62, 162), (50, 157), (45, 150)], True)
c.mul(c.blur(c.shift(cr, 1, 3), 1.4)*co, .45); c.solid(cr, RD, L, 6, bump=c.noise(3, 5)*2)
sm = [(91, 175), (100, 188), (105, 204), (106, 222)]; c.fill(c.stroke(sm, .8), "#3a0a0f", .8); c.fill(c.stroke([(x-1.1, y) for x, y in sm], .6), "#ff9a70", .5)

# ---- bros: agaca donusen kadin yuzu, uc damla inci ----
GD = [(0, "#3d2208"), (.45, "#a87324"), (.75, "#ecc05a"), (1, "#fff6c4")]
bx, by = 84, 192
br = [c.stroke([(bx, by-2, 2.4), (bx+dx*.45, by-7-abs(dy)*.35, 1.7), (bx+dx, by-dy, 1)]) for dx, dy in ((-11, 6), (-8.5, 12), (-3.5, 15), (2, 15.6), (7, 13), (11, 7.4), (-12, 0), (12, 1.4))]
gm = np.maximum.reduce(br+[c.stroke([(bx, by+7, 3), (bx-.5, by+12, 2)])]); c.mul(c.blur(c.shift(np.maximum(gm, c.ellipse(bx, by, 6, 8)), -1.6, 2), .8), .45); c.solid(gm, GD, L, 1.4)
lv = np.zeros_like(c.X)
for dx, dy in ((-11, 6), (-8.5, 12), (-3.5, 15), (2, 15.6), (7, 13), (11, 7.4), (-12, 0), (12, 1.4)): lv = np.maximum(lv, c.ellipse(bx+dx, by-dy, 2, 1.5))
c.solid(lv, [(0, "#123a2c"), (.5, "#2f8a62"), (1, "#c8ffd8")], L, 1.4)
hd = c.ellipse(bx, by+1, 5.2, 7); c.solid(hd, [(0, "#7a4a1c"), (.5, "#e0b870"), (1, "#fff8dc")], L, 4.4, bump=c.bump(bx+.4, by+2, 1, 2.4, 1.4))
for u in (-2, 2.2): c.fill(c.ellipse(bx+u, by-.2, 1.2, .65), "#3a2110")
c.fill(c.ellipse(bx+.2, by+4.8, 1.5, .6), "#7c1f1a")
for dx, dy in ((-6, 13), (-.4, 17), (5.4, 13)):
    c.fill(c.stroke([(bx+dx*.6, by+dy-6), (bx+dx, by+dy-2)], .5), "#ecc05a"); c.solid(c.poly([(bx+dx, by+dy-3), (bx+dx+2, by+dy+1), (bx+dx, by+dy+3.2), (bx+dx-2, by+dy+1)], True), [(0, "#7c7480"), (.5, "#dcd6d4"), (1, "#ffffff")], L, 2)
c.save("isabel", colors=150)
