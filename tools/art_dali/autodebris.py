"""Debris of an Automobile Giving Birth to a Blind Horse Biting a Telephone (1938) uzerine: gece, ciplak ampul, araba parcalarindan dogan kor at, agzinda telefon ahizesi, solda ay, sagda kalorifer."""
import numpy as np
from kit import Canvas, SS, curve
from figure import Fig, V, folds
c = Canvas(288, 232, seed=41); rng = np.random.default_rng(12); L = (.34, -.74, .58)
line = lambda p, n=10: list(curve(p, False, n))
# ---- gece gogu: mavi yesil ----
w = (c.noise(5, 34)-.5)*22; c.fill(np.ones_like(c.X), c.ramp((c.Y+w)/96, [(0, "#0a1a1f"), (.35, "#12303a"), (.7, "#24524f"), (1, "#4a7a66")]))
s = c.noise(2, 26); c.fill(np.clip((s-.6)*3, 0, 1)*(c.Y < 96), "#7fa693", .22)
m = np.clip(c.ellipse(21, 15, 6.6, 6.6)-c.ellipse(24.4, 13.4, 6.4, 6.4), 0, 1); c.fill(c.blur(c.ellipse(19, 15.6, 8, 8), 4), "#c9c98a", .22); c.fill(m, "#f3e6a4")
for p, k in (([(0, 82), (18, 77), (34, 80), (52, 72), (66, 76), (84, 80), (110, 76), (150, 82)], "#1d3b3a"), ([(0, 92), (26, 89), (60, 91), (96, 88), (150, 92)], "#0f1d1b")): c.fill(c.poly(line(p)+[(150, 140), (0, 140)]), k)
lt = np.zeros_like(c.X)
for _ in range(70): x, y = rng.uniform(16, 126), 86+abs(rng.normal(0, 3.4)); lt = np.maximum(lt, c.ellipse(x, y, .55, .5)*rng.uniform(.4, 1))
c.fill(lt, "#ffe9a0", .9); c.fill(c.blur(lt, 1.6), "#d6c070", .6)
# soldaki yikik kaya
k = c.poly([(0, 34), (6, 38), (9, 50), (15, 56), (14, 70), (22, 80), (21, 94), (32, 104), (0, 130)]); c.solid(k, [(0, "#050807"), (.6, "#121a16"), (1, "#2c3a30")], L, 6, c.noise(2, 4)*3)
# ---- zemin ----
c.vgrad(100, 232, [(0, "#10170f"), (.3, "#171b10"), (.6, "#26270f"), (1, "#13130a")]); n = c.noise(.8, 5)-.5; c.px *= (1+n*.5*(c.Y > 100))[..., None]
# ---- oda duvari: zeytin yesili, akintili ----
edge = line([(150, 0), (146, 18), (150, 34), (143, 52), (146, 70), (138, 88), (140, 110), (134, 130)]); wall = c.poly(edge+[(134, 168), (288, 176), (288, 0)]); st = c.noise(26, 1.6); s2 = c.noise(9, 7)
v = .16+.30*np.clip((c.X-196)/92, 0, 1)+.34*np.exp(-((c.X-196)/48)**2-((c.Y-34)/40)**2)+(st-.5)*.22+(s2-.5)*.16-.10*np.clip((c.Y-110)/60, 0, 1)
c.mul(c.blur(wall, 3), .5); c.fill(wall, c.ramp(np.clip(v, 0, 1), [(0, "#0a0c06"), (.3, "#25260f"), (.6, "#5a5526"), (1, "#a99a55")])); c.fill(c.stroke([(x+.5, y, .9) for x, y in edge]), "#6a6634", .35)
c.fill(c.blur(c.poly([(134, 167), (288, 175), (288, 179), (134, 172)]), 1.2), "#070804", .7)
# ---- ampul, tabak abajur ----
bx = 208; c.fill(c.stroke([(bx, 0, 1.1), (bx, 17, 1.1)], smooth=False), "#0b0a05"); c.fill(c.blur(c.ellipse(bx, 30, 24, 20), 8), "#ffe680", .42)
for a in np.linspace(.1, np.pi-.1, 11): a += rng.normal(0, .09); r = rng.uniform(10, 26); c.fill(c.stroke([(bx+np.cos(a)*7, 31+np.sin(a)*7, .55), (bx+np.cos(a)*r, 31+np.sin(a)*r, .2)], smooth=False), "#ffe98a", .42)
pl = c.ellipse(bx, 19.5, 22, 4); c.fill(pl, "#4c4014"); c.fill(c.ellipse(bx, 20.8, 20, 2.6), "#e8c766"); c.fill(c.ellipse(bx, 19, 21, 2.6), "#7c6a2a"); c.solid(c.poly([(bx-5, 18), (bx-2, 13), (bx+2, 13), (bx+5, 18)]), [(0, "#17130a"), (1, "#a08a45")], L, 3)
c.fill(c.poly([(bx-2.6, 20), (bx+2.6, 20), (bx+2.4, 25), (bx-2.4, 25)]), "#6d5a24"); bl = np.maximum(c.ellipse(bx, 31, 5.6, 6), c.poly([(bx-2.6, 24), (bx+2.6, 24), (bx+4.6, 29), (bx-4.6, 29)])); c.fill(bl, "#ffd95a"); c.fill(c.ellipse(bx, 31.4, 3.8, 4.2), "#fffbd8"); c.fill(c.stroke([(bx-1.6, 27, .6), (bx-1.4, 31, .6), (bx, 29.6, .6), (bx+1.4, 31, .6), (bx+1.6, 27, .6)], smooth=False), "#e0952a")
# ---- uzakta iki soluk siluet ----
def pale(ps, a=.6): c.fill(np.maximum.reduce([c.stroke(p, smooth=False) for p in ps]), "#b9bd86", a)
pale([[(36, 112, 1), (37, 105, 1.4)], [(39, 112, 1), (38, 105, 1.4)], [(37.6, 106, 2), (37.4, 100, 2.2)], [(37.4, 97.4, 2), (37.5, 97.6, 2)], [(37.4, 101, .8), (33.6, 104, .7)], [(37.4, 101, .8), (41, 98, .7)]])
pale([[(50, 105, 3), (57, 105, 3.2)], [(50, 104, 2), (47.6, 99.6, 1.4), (45.4, 100.6, 1.2)], [(49.6, 106, .9), (49, 113, .7)], [(51.4, 106, .9), (52, 113, .7)], [(57, 106, .9), (56.6, 113, .7)], [(58.4, 105, .9), (59.6, 113, .7)], [(58.4, 104, .8), (61, 108, .5)]], .5)
# ---- kalorifer: sagda, ayaklarindan kok salmis ----
MET = [(0, "#050603"), (.45, "#1c1d0c"), (.72, "#4b4720"), (.9, "#8f8446"), (1, "#d9cd8c")]
def root(x, y, n, r):
    ms = []
    for _ in range(n):
        a = rng.uniform(-.25, 3.4); l = rng.uniform(.5, 1)*r; ms.append(c.stroke([(x, y, 1.6), (x+np.cos(a)*l*.5, y+abs(np.sin(a))*l*.22+rng.normal(0, .6), 1), (x+np.cos(a)*l, y+abs(np.sin(a))*l*.3+1.5, .3)]))
    m = np.maximum.reduce(ms); c.fill(c.shift(m, .3, .6), "#040503", .8); c.fill(m, "#4c4a22", .9)
c.fill(c.blur(c.poly([(226, 200), (286, 196), (288, 210), (222, 212)]), 3), "#040502", .75)
for i in range(8):
    x = 283-i*7.6; y0, y1 = 146+i*.9, 196+i*1.1
    for q, o in ((c.stroke([(x-1.9, y0+3, 2.8), (x-1.9, y1-3, 2.8)], smooth=False), 0), (c.stroke([(x+1.9, y0+3, 2.8), (x+1.9, y1-3, 2.8)], smooth=False), 0), (c.ellipse(x, y0+3, 3.9, 4.4), 0), (c.ellipse(x, y1-3, 3.9, 4), 0)): c.solid(q, MET, L, 1.8)
    c.fill(c.stroke([(x, y0+8, .8), (x, y1-8, .8)], smooth=False), "#060703", .9)
    if i in (0, 3, 7): root(x, y1+2, 7, 15); c.solid(c.poly([(x-2, y1-1), (x+2, y1-1), (x+3, y1+4), (x-3, y1+4)]), MET, L, 2)
c.solid(c.stroke([(227, 195, 3), (221, 195, 3)], smooth=False), MET, L, 1.5); c.solid(c.ellipse(219, 192, 3.6, 3), MET, L, 2.5)
# ---- yerdeki golge ----
for x, y, rx, ry, a in ((160, 212, 82, 9, .7), (88, 215, 30, 5, .8), (190, 213, 24, 4, .7)): c.fill(c.blur(c.ellipse(x, y, rx, ry), 3), "#030402", a)
# ---- at ----
HORSE = [(0, "#050604"), (.22, "#17190d"), (.45, "#45431f"), (.66, "#8b8145"), (.84, "#cfc182"), (1, "#fff6cc")]
hatch = lambda p: folds(p, 2.6, .5, (.5, 1, .2), 5.)
sinew = lambda p: folds(p, 2., .5, (.2, 1, 0), 6.)
f = Fig(c, L, 2); f.mat("hide", HORSE, hatch, 1.6); f.mat("leg", HORSE, sinew, 1.55); f.mat("bone", [(0, "#0a0a06"), (.25, "#322d18"), (.5, "#7d7142"), (.75, "#cdbd85"), (1, "#fff8d8")], sinew, 1.45); f.mat("black", [(0, "#020202"), (.5, "#14150f"), (.8, "#3f4236"), (1, "#e8ecd2")], None, 1.2)
f.mat("hoof", [(0, "#040403"), (.5, "#2d2714"), (.8, "#7a6d42"), (1, "#d6ca98")])
def limb(pts, rs, mat="leg"):
    for a, b, r in zip(pts[:-1], pts[1:], rs): f.bone(a, b, r, mat)
    for p, r in zip(pts[1:-1], rs[1:]): f.ball(p, r[0]*1.12, mat)
def hoof(p, d, r=4.6): p = np.array(p, float); d = np.array(d, float); f.bone(p, p+d*5, [r*.72, r, r*1.12], "hoof")
# uzak arka ayak: karnin altinda one bukulu
limb([(186, 122, -13), (164, 146, -13), (180, 170, -12), (154, 182, -11), (145, 186, -11)], [[17, 11, 7.5], [7, 5, 4.4], [3.6, 2.8, 3.2], [3.2, 3]]); hoof((145, 186, -11), (-.7, .75, 0), 4)
f.group(5.)
# govde
f.ball((194, 106, 0), (30, 29, 21), "hide", rot=8); f.bone((184, 106, 0), (122, 108, 0), [26, 23, 21, 22], "hide"); f.ball((116, 104, 0), (19, 22, 17), "hide")
f.bone((114, 94, 0), (92, 44, 0), [17, 12, 9.4, 8], "hide", bow=(7, 0, 0), flat=((0, 0, 1), .75)); f.bone((112, 100, 6), (95, 52, 5), [6, 4, 3.4], "leg", bow=(5, 0, 0))
# yakin arka ayak
limb([(196, 116, 11), (184, 147, 14), (208, 173, 14), (199, 200, 14), (192, 206, 15)], [[20, 14, 9], [9, 6, 5], [4.4, 3.2, 3.6], [3.8, 3.4]]); f.bone((208, 172, 14), (211, 166, 13), [4, 2.4], "leg"); hoof((192, 206, 15), (-.8, .62, .1), 5)
# bas: gozsuz, kafatasina yakin
f.group(2.6); f.ball((88, 40, 0), (10.5, 9.5, 7.5), "bone", rot=-6); f.bone((84, 37, 0), (54, 34, 0), [8, 6.2, 5.2, 5.4, 4.8], "bone", bow=(0, 1.6, 0)); f.bone((80, 45, 4), (70, 43, 4.4), [3.4, 2.2], "bone"); f.ball((52, 35.4, 0), (5.2, 4.6, 4.6), "bone")
f.bone((88, 47, 0), (72, 55, 0), [7, 5, 4.2], "bone", bow=(0, 1.5, 0)); f.bone((72, 55, 0), (54, 53.4, 0), [4, 3, 3.2], "bone"); f.ball((76, 36.4, 7), (4.6, 3.8, 4.4), "bone", rot=-15, cut=True); f.ball((51, 33.4, 4.4), (2, 1.4, 2), "bone", cut=True)
f.bone((93, 32, 4), (100, 23, 5), [2.4, 2.7, .7], "bone"); f.bone((92, 31, -4), (95, 22, -5), [2.2, 2.4, .7], "bone")
# ahize
f.group(1.2); a, b = V(37, 36, -5), V(66, 64, 17); f.bone(a, b, [2.6, 2.4, 2.4, 2.6], "black", bow=(3.4, -4, 0)); e = V(-.75, .62, .2); f.bone(a+e*-1, a+e*5, [3.6, 5.6, 6.2], "black"); f.bone(b+e*-1, b+e*5, [3.6, 5.8, 6.6], "black")
f.draw(ao=1.1)
c.fill(c.blur(c.ellipse(76, 36.6, 3.6, 2.8, -15), .7), "#040402", .85)
# disler
for x0, x1, y, d, n in ((50, 70, 40.4, 1, 8), (52, 69, 50, -1, 7)):
    for i in range(n):
        x = x0+(x1-x0)*i/(n-1); 
        if 0 <= i < n: q = c.poly([(x-1.1, y-d*.6), (x+1.1, y-d*.6), (x+.95, y+d*2.5), (x-.95, y+d*2.5)]); hid = c.stroke([(44, 40, 5), (54, 46.6, 5), (64, 58, 5)]); q = q*(1-hid); c.fill(q, "#d8cc98"); c.fill(c.stroke([(x+1.25, y, .4), (x+1.2, y+d*3, .4)], smooth=False)*(1-hid), "#1a160b", .8)
# telefon kordonu: agizdan asagi kivrilir
t = np.linspace(0, 1, 90); cx, cy = 66+10*np.sin(t*2.6)-4*t+1.5*np.sin(t*70), 69+46*t+1.2*np.cos(t*70); m = c.stroke(np.stack([cx, cy, np.full(90, 1.1)], 1), smooth=False); c.fill(c.shift(m, .5, .6), "#030302", .7); c.fill(m, "#8c7a3c")
# isikli tel tel cizgiler: kas, boyun, sagri
def hairs(a, b, bow, n, col, al, wd=.55, fan=0.):
    a, b, bow = (np.array(q, float) for q in (a, b, bow)); m = np.zeros_like(c.X); ps = []
    for i in range(n):
        u = (i+.5)/n; p, q = a[0]*(1-u)+a[1]*u, b[0]*(1-u)+b[1]*u; j = rng.normal(0, .7, 2); k0, k1 = rng.uniform(0, .18), rng.uniform(.8, 1); g = [p*(1-k)+q*k+(bow+j)*np.sin(np.pi*k) for k in np.linspace(k0, k1, 9)]; ps.append([(x, y, wd*np.sin(np.pi*(.12+.8*z/8))) for z, (x, y) in enumerate(g)])
    m = np.maximum.reduce([c.stroke(p) for p in ps]); c.fill(m, col, al)
hairs([(84, 50), (98, 44)], [(104, 100), (130, 92)], (5, 0), 15, "#efe3a8", .55)
hairs([(182, 82), (216, 88)], [(170, 122), (222, 122)], (6, 2), 20, "#f2e6a6", .42)
hairs([(186, 122), (208, 118)], [(180, 148), (196, 146)], (-3, 2), 10, "#e4d798", .45)
hairs([(97, 34), (104, 48)], [(118, 58), (130, 90)], (4, -5), 16, "#6d6636", .8, .8)
# ---- kapi, cami, kaburga gibi kaput yariklari ----
CR = [(0, "#070805"), (.4, "#26260f"), (.64, "#655e30"), (.84, "#b9ac70"), (.96, "#f2e9ba"), (1, "#fffbe2")]
for i in range(6): x = 113+i*4; c.fill(c.stroke([(x-1, 92+i*.4, 1.3), (x+.6, 108, 2), (x-1, 126, 1.2)]), "#070804", .85); c.fill(c.stroke([(x+1, 92+i*.4, .5), (x+2.4, 108, .9), (x+1, 126, .5)]), "#d9cd90", .7)
dq = [(137, 90), (166, 85), (171, 126), (140, 131)]; do = c.poly([(133, 86.5), (169, 81), (176, 131), (136.5, 136.5)]); c.mul(c.blur(c.shift(do, 1.5, 2.5), 1.5), .4); c.solid(do, CR, L, 2.2); gl = c.poly(dq)
c.fill(gl, c.ramp(np.clip((c.Y-86)/46+(c.noise(12, 12)-.5)*.3, 0, 1), [(0, "#a3b088"), (.5, "#66755a"), (1, "#26301f")])); c.fill(c.poly([(137, 104), (154, 96), (163, 131), (137, 134)])*gl, "#0c110b", .82); c.fill(c.stroke([(158, 88, 1.2), (164, 126, 1.2)], smooth=False)*gl, "#e9edc4", .5)
c.fill(c.stroke([(137.6, 91, 1.2), (165.6, 86, 1.2)], smooth=False)*gl, "#050603", .7)
# basamak
bd = c.poly([(134, 136), (179, 133.6), (182, 138), (179, 142), (138, 144.4), (126, 141)]); c.mul(c.blur(c.shift(bd, 0, 3), 1.6), .35); c.solid(bd, CR, L, 4)
# ---- camurluktan cikan bukulu on ayak ----
g = Fig(c, L, 2); g.mats = f.mats; f = g; f.k = 2.2
limb([(82, 124, 6), (44, 134, 12), (50, 166, 12), (44, 174, 13)], [[9, 8, 6.4], [6, 4, 3.6, 4], [4, 3.6]]); hoof((43, 174, 13), (-.55, .85, .2), 5.6)
# tekerlegi tutan kemiksi catal
f.bone((92, 128, 4), (86, 158, 8), [8, 5, 5, 6.4], "leg"); f.draw(ao=1.)
c.solid(np.clip(c.ellipse(39.4, 181.6, 6.6, 3.2, 26)-c.ellipse(40.6, 180.6, 3.6, 1.3, 26), 0, 1), CR, L, 1.4)
hairs([(52, 128), (50, 140)], [(42, 160), (54, 160)], (-5, 0), 5, "#f0e6b4", .5); 
for _ in range(9): x = 52+rng.uniform(-2, 4); c.fill(c.stroke([(x, 160, .8), (x+rng.uniform(2, 6), 166+rng.uniform(-2, 4), .3)]), "#e6dca6", .75)
# ---- tekerlek: soluk lastik, telli jant ----
wx, wy = 84, 186; T0 = c.ellipse(wx+3.4, wy, 25, 28); c.fill(T0, "#0c0d08"); ty = c.ellipse(wx, wy, 25, 28); rim = c.ellipse(wx, wy, 17.4, 20); c.fill(ty, "#15150d"); c.solid(np.clip(ty-rim, 0, 1), CR, L, 4); c.fill(np.clip(c.ellipse(wx, wy, 22.6, 25.6)-c.ellipse(wx, wy, 21.8, 24.8), 0, 1), "#1b1a0e", .6)
c.fill(rim, "#0a0c07"); c.fill(np.clip(rim-c.ellipse(wx, wy, 16, 18.6), 0, 1), "#aa9d60"); c.fill(np.maximum.reduce([c.stroke([(wx+np.cos(a)*3, wy+np.sin(a)*3.4, .7), (wx+np.cos(a+.14*(-1)**i)*16, wy+np.sin(a+.14*(-1)**i)*18.6, .6)], smooth=False) for i, a in enumerate(np.linspace(0, 2*np.pi, 20, endpoint=False))]), "#b9ad72", .8); h = c.ellipse(wx, wy, 4.6, 5); c.solid(h, CR, L, 3.4)
# ---- camurluk: basamaktan yukselip tekerin ustunden asan soluk kabuk ----
fn = c.poly([(168, 136.4), (150, 133.4), (134, 124), (119, 113), (103, 106.6), (84, 107), (64, 113), (50, 121), (45, 127), (49, 130.5), (62, 127.6), (80, 124), (96, 123.6), (109, 128.6), (121, 136), (134, 140.6), (150, 141.4), (168, 140.4)], True); c.mul(c.blur(c.shift(fn, .5, 4), 2.2), .35); c.solid(fn, CR, L, 9, c.noise(3, 14)*.8); c.fill(c.stroke([(60, 118.6, .7), (84, 111, 1.8), (104, 111.4, 1.6), (120, 119, .8)]), "#fffde8", .6)
# ---- kuyruk ----
for col, n, al, wd in (("#1b1c0e", 26, 1, 2.6), ("#6f6636", 26, .9, 1.2), ("#e2d69c", 20, .75, .7)):
    ms = []
    for _ in range(n):
        u = rng.normal(0, 1); q = [(213+u*.7, 96+u*.6), (232+u*1.4, 78-u*1.6), (250+u*2, 74-u*3), (263+u*3.4, 86-u*2), (263+u*5, 104), (270+u*5+rng.normal(0, 2), 122+rng.normal(0, 3)), (262+u*5+rng.normal(0, 4), 136+rng.normal(0, 5))]; ms.append(c.stroke([(x, y, wd*(.12+1.35*np.sin(np.pi*min(.9, .05+i/6.4)))) for i, (x, y) in enumerate(q)]))
    c.fill(np.maximum.reduce(ms), col, al)
# ---- pencelesen toynak kokleri, taslar ----
root(190, 210, 7, 13); root(144, 191, 5, 9)
for _ in range(30):
    x, y = rng.uniform(4, 284), rng.uniform(196, 230); r = rng.uniform(.5, 1.7)*(y/230)**2; c.fill(c.ellipse(x+r*.5, y+r*.6, r*1.5, r*.7), "#040502", .8); c.fill(c.ellipse(x, y, r*1.3, r), "#36341a", .8); c.fill(c.ellipse(x+r*.3, y-r*.4, r*.6, r*.35), "#8d8450", .5)
c.px *= np.clip(1.08+.22*np.exp(-((c.X-196)/60)**2-((c.Y-80)/50)**2)-.34*(((c.X-150)/170)**2+((c.Y-108)/150)**2), .5, 1.22)[..., None]
c.save("autodebris")
