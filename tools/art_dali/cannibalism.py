"""Autumnal Cannibalism (1936) uzerine: komodinin ustunde birbirini kasik, bicak ve catalla yiyen iki yumusak insan; durus ve yerlesim bizim."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 226, seed=36); L = np.array([-.62, -.60, .54]); L /= np.linalg.norm(L); H = 118; B = c.bump
G = lambda m, r: c.blur(m, r)

# ---- gok: soluk mavi, ufukta sicak ----
wv = (c.noise(8, 60)-.5)*14
c.fill(np.ones_like(c.X), c.ramp((c.Y+wv)/H, [(0, "#4d7390"), (.35, "#7fa0ab"), (.65, "#b9c3b2"), (.88, "#ead8a6"), (1, "#f3d896")]))
cl = c.noise(5, 26)*.7+c.noise(1.6, 9)*.3
c.fill(np.clip((cl-.53)*4, 0, 1)*np.clip(1.1-c.Y/H, 0, 1), "#f4ead0", .62); c.fill(np.clip((c.shift(cl, 0, -2)-.60)*4, 0, 1)*np.clip(1-c.Y/H, 0, 1), "#6f8290", .30)
# ---- uzak tepeler ----
def hill(r, stops, haze):
    p = curve(r); m = c.poly(list(p)+[(292, H+1), (-4, H+1)]); v = np.clip(c.light(c.noise(7, 11)*17+c.noise(2, 4)*3, L)*.8+.15, 0, 1)
    c.fill(m, c.ramp(v, stops)*(1-haze)+rgb("#d3c3a4")*haze)
hill([(-4, 104), (24, 98), (50, 101), (84, 108), (130, 113), (170, 112), (214, 104), (246, 95), (270, 97), (292, 92)], [(0, "#53607a"), (.6, "#93897f"), (1, "#d6b98c")], .30)
hill([(-4, 112), (30, 110), (64, 115), (120, 117.5), (190, 117), (236, 112), (292, 107)], [(0, "#6b4a35"), (.6, "#a87a48"), (1, "#dcb06a")], .15)
# ---- guz ovasi ----
gr = (c.Y >= H).astype(float); n = 1+((c.noise(.7, 8)-.5)*.20+(c.noise(3, 26)-.5)*.34)[..., None]
c.fill(gr, np.clip(c.ramp((c.Y-H)/108, [(0, "#d9ab62"), (.10, "#c98f48"), (.35, "#ab6a33"), (.7, "#7f4524"), (1, "#532b1a")])*n, 0, 1))
c.fill(G(c.ellipse(262, 127, 34, 1.8), .5)*gr, "#7d4a2a", .5)
# uzaktaki beyaz ev
c.fill(G(c.poly([(41, 123.4), (62, 123.4), (66, 125.4), (44, 125.4)]), .4), "#6b3d22", .6)
c.fill(c.poly([(28, 114), (36, 114), (36, 123.6), (28, 123.6)]), "#fff3d6"); c.fill(c.poly([(36, 114), (45, 114.6), (45, 123.4), (36, 123.6)]), "#b9a68c")
c.fill(c.poly([(27.4, 114.2), (32, 110.6), (41, 111.2), (45.6, 114.8), (36, 114.4)]), "#a8603c")
for q in ((30, 117), (38.6, 117.2)): c.fill(c.poly([q, (q[0]+2, q[1]), (q[0]+2, q[1]+2.4), (q[0], q[1]+2.4)]), "#4c3a34")

# ---- komodin ----
A, Q, C, D = np.array([(14, 184), (218, 202), (280, 176), (92, 163)], float)
g = 1+((c.noise(.7, 9)-.5)*.34)[..., None]
c.fill(G(c.poly([(218, 202), (280, 176), (300, 182), (300, 240), (218, 240)]), 3), "#2b1610", .6)
c.fill(c.poly([A, Q, (218, 240), (14, 240)]), np.clip(c.ramp((c.X-14)/204, [(0, "#a86a38"), (.6, "#8a5029"), (1, "#6d3b1e")])*g, 0, 1))
c.fill(c.poly([Q, C, (280, 240), (218, 240)]), np.clip(c.ramp((c.X-218)/62, [(0, "#3f2113"), (1, "#54301c")])*g, 0, 1))
top = c.poly([A, Q, C, D]); c.fill(top, np.clip(c.ramp((c.X-14)/266, [(0, "#dca865"), (.5, "#c48a4b"), (1, "#a16a38")])*g, 0, 1))
F = lambda u, v: A+(Q-A)*u+np.array([0, 33.])*v  # on yuz: u boyunca, v asagi
c.mul(c.poly([F(0, .05), F(1, .05), F(1, .17), F(0, .17)]), .55); c.fill(c.stroke([F(0, .03), F(1, .03)], 1.5, False), "#edbd7c", .9); c.fill(c.stroke([Q, C], 1.2, False), "#a9713f")
WOOD = [(0, "#2a150c"), (.45, "#7d4826"), (.75, "#c08a50"), (1, "#f6d398")]; BR = [(0, "#3a2208"), (.5, "#a5752c"), (1, "#ffeeb0")]
def knob(k): c.mul(G(c.ellipse(k[0]+1.8, k[1]+1.8, 3, 2.6), .6), .45); c.solid(c.ellipse(*k, 2.9, 2.7), BR, L, 2.6)
def drawer(u0, u1):
    p = [F(u0, .28), F(u1, .28), F(u1, 1.2), F(u0, 1.2)]; m = c.poly(p)
    c.solid(m, WOOD, L, 1.8, bump=c.noise(.7, 9)*.7); c.fill(c.stroke(p+[p[0]], .9, False), "#2a150c", .9)
    knob(F((u0+u1)/2, .68))
drawer(.03, .33); drawer(.68, .97)
# ortadaki cekmece acik: once karanlik bosluk, sonra one cikan goz
c.fill(c.poly([F(.355, .26), F(.655, .26), F(.655, 1.2), F(.355, 1.2)]), "#1c0d08")
o = np.array([-9, 9.]); a0, a1 = F(.36, .28), F(.65, .28)
c.fill(c.poly([a0, a1, a1+o, a0+o]), c.ramp((c.Y-190)/20, [(0, "#24120a"), (1, "#5d3419")])); c.fill(c.poly([a1, a1+o, a1+o+[0, 30], a1+[0, 30]]), "#4a2917")
c.fill(c.stroke([a1, a1+o], 1.4, False), "#c08a50"); c.fill(c.stroke([a0, a0+o], 1.2, False), "#dba768")
m = c.poly([a0+o, a1+o, a1+o+[0, 30], a0+o+[0, 30]]); c.solid(m, WOOD, L, 1.8, bump=c.noise(.7, 9)*.7); c.fill(c.stroke([a0+o, a1+o], 1.1, False), "#f2c586"); knob((a0+a1)/2+o+[0, 11])

# ---- hamur gibi sisirme ----
def inflate(m):
    q = 2; s = m[::SS//q, ::SS//q] > .5; ys, xs = np.where(s); y0, y1, x0, x1 = max(ys.min()-2, 0), ys.max()+3, max(xs.min()-2, 0), xs.max()+3; t = s[y0:y1, x0:x1]; h, w = t.shape; i = t.ravel().astype(float)
    ex = i[:-1]*i[1:]; ex[w-1::w] = 0; ey = i[:-w]*i[w:]
    u = np.zeros(s.shape); u[y0:y1, x0:x1] = np.sqrt(np.clip(spsolve(diags([np.full(h*w, 4.), -ex, -ex, -ey, -ey], [0, 1, -1, w, -w], format="csc"), i), 0, None)*2).reshape(h, w)/q
    return gaussian_filter(np.asarray(Image.fromarray(u.astype(np.float32)).resize((c.W, c.H), Image.BICUBIC), float), SS*.6)
def fold(p, w, h, r=.45): return G(c.stroke(p, w), w*r)*h
def shade(z): return np.clip(c.light(z, L)*.60+.36-np.clip((gaussian_filter(z, SS*3)-z)*.15, 0, .35), 0, 1)
def body(m, stops, k=.8, b=0, alpha=1.):
    z = inflate(m)*k+b; c.fill(m, c.ramp(shade(z), stops) if not callable(stops) else stops(shade(z)), alpha); return m
def cast(m, on, dx=2, dy=2, r=1.2, a=.5): c.mul(G(c.shift(m, dx, dy), r)*on, 1-a)

BL = [(0, "#5c5566"), (.3, "#98908f"), (.55, "#d3c8b2"), (.8, "#f6ecd2"), (1, "#fffdf0")]      # krem bluz
JK = [(0, "#1c1a1f"), (.3, "#3b3a3c"), (.55, "#66615a"), (.8, "#a3957c"), (1, "#e3d0a4")]      # koyu gri ceket
S1 = [(0, "#5e372b"), (.25, "#a06c54"), (.5, "#d9a585"), (.75, "#f5d3b0"), (1, "#fff3dc")]
S2 = [(0, "#40241a"), (.25, "#7f4e34"), (.5, "#b87f52"), (.75, "#deae76"), (1, "#fbe0ae")]
MT = [(0, "#5a2020"), (.4, "#a34138"), (.7, "#cc7060"), (1, "#f4bfa6")]; ST = [(0, "#2c3440"), (.4, "#7f8a92"), (.7, "#cfd2cc"), (1, "#ffffff")]

def hand(x, y, a, stops, k=1., flip=1):
    """Sapi kavrayan yumusak el: a parmaklarin saran yonu (derece)."""
    r = np.radians(a); d = np.array([np.cos(r), np.sin(r)]); p = np.array([-d[1], d[0]])*flip; P = lambda s, t, w: tuple(np.array([x, y])+(p*s+d*t)*k)+(w*k,)
    palm = c.stroke([P(-6.5, -5, 7), P(-2, -2, 9.5), P(0, 0, 9)]); body(palm, stops, .8)
    for i, s in enumerate((3.6, 1.2, -1.2, -3.4)):
        f = c.stroke([P(s*.9, -2.4, 3.2), P(s*1.15, 2.6, 3.2), P(s*1.1, 5.4-abs(i-1)*.5, 2.7)]); cast(f, palm, .4, .7, .4, .35); c.solid(f, stops, L, 1.7)
    return palm

# ---- masadaki golge ----
c.mul(G(c.poly([(60, 184), (130, 190), (236, 188), (268, 180), (262, 172), (200, 168), (80, 172)], True), 3)*top, .42)

# ---- kadinin uzak kolu: adamin arkasindan dolanir ----
body(c.stroke([(118, 114, 17), (140, 112, 16), (164, 110, 15), (192, 112, 15), (214, 112, 15), (230, 101, 13), (236, 89, 11.5), (236.5, 81, 9.5)]), BL, .8, sum(fold(f, 1.8, 1) for f in ([(134, 106), (137, 113), (136, 119)], [(146, 105), (149, 112), (147, 118)], [(218, 104), (224, 109), (226, 114)], [(225, 97), (231, 101), (237, 101)])))

# ---- adam: ceket, sola egik ----
man = c.poly([(184, 101), (198, 104), (212, 113), (221, 128), (224, 146), (227, 164), (238, 178), (232, 183), (214, 184), (204, 189), (192, 186), (178, 190), (164, 188), (156, 180), (158, 168), (163, 154), (160, 140), (160, 126), (166, 113), (174, 104)], True)
fm = sum(fold(*f) for f in [([(214, 134), (206, 142), (192, 146)], 3, 2.2), ([(220, 156), (208, 166), (190, 170)], 3.4, 2.4), ([(164, 142), (174, 150), (186, 152)], 2.6, 1.8), ([(162, 164), (174, 170), (190, 180)], 3.4, 2.4), ([(226, 172), (214, 178), (206, 188)], 3.4, 2)])
body(man, JK, .75, fm)
# gomlek yakasi ve klapa
sh = c.poly([(170, 105), (184, 104), (178, 116), (171, 132), (164, 124)], True)*man; body(sh, BL, .5)
lp = c.poly([(184, 102), (192, 106), (190, 118), (181, 128), (173, 140), (173, 130), (178, 116)], True); cast(lp, man, -1, 1.6, 1, .5); body(lp, JK, .8)

# ---- kadin: krem bluz, saga egik ----
wo = c.poly([(98, 104), (84, 107), (72, 117), (65, 132), (63, 150), (58, 166), (49, 176), (54, 182), (68, 180), (80, 183.5), (95, 181), (108, 184.5), (122, 183), (130, 178), (127, 166), (125, 154), (133, 145), (140, 136), (139, 127), (131, 118), (122, 108), (112, 104)], True)
cast(wo, man, 3, 2, 2, .35)
fw = sum(fold(*f) for f in [([(74, 136), (84, 144), (98, 146)], 3, 2.2), ([(66, 158), (80, 166), (100, 166)], 3.4, 2.4), ([(124, 156), (112, 160), (100, 158)], 2.8, 2), ([(60, 172), (76, 178), (84, 190)], 3.4, 2.2), ([(126, 172), (114, 178), (104, 188)], 3.4, 2.2), ([(100, 112), (108, 122), (122, 126)], 2.4, 1.6)])
body(wo, BL, .75, fw+B(127, 134, 10, 8, 3))

# ---- iki bas: alinlar ve burunlar tek hamur ----
out = [(97, 92), (89, 82), (87, 68), (91, 55), (101, 45), (114, 42), (126, 46), (135, 53), (145, 56), (155, 51), (164, 42), (176, 36), (190, 38), (201, 47), (206, 61), (204, 76), (197, 88), (198, 100), (199, 109), (186, 114), (172, 109), (174, 100), (166, 99), (158, 97), (155.5, 92), (158, 88), (154.5, 85), (157, 81), (154, 77), (146, 73.5), (139, 78), (136, 82), (138.6, 86), (135.6, 89), (137.6, 93), (134.4, 99), (127, 102), (118, 102), (118, 110), (110, 116), (98, 112), (96, 103)]
hd = c.poly(curve(out, True, 10)); cast(hd, np.maximum(wo, man), 1.5, 3, 1.6, .45)
z = inflate(hd)*.85
z += B(125, 90, 9, 8, 2.4)+B(170, 87, 9, 8, 2.4)+B(131, 60, 9, 3, 1.6, 20)+B(160, 57, 9, 3, 1.6, -22)+B(146, 66, 5, 7, 2)-B(130, 67, 5, 3, 1.6)-B(163, 65, 5, 3, 1.6)+B(129.5, 70, 4.6, 2.6, 1.6)+B(163.5, 68, 4.6, 2.6, 1.6)
z -= fold([(136, 89), (132, 89.4), (128.6, 89.8)], 1.1, 1.1)+fold([(157, 84.8), (161, 85.2), (164.6, 85.6)], 1.1, 1.1)
for q, a in (([(138, 54), (143, 63), (145, 72)], .9), ([(153, 53), (148, 62), (147, 72)], .9), ([(118, 101), (110, 98), (106, 90)], 1.2), ([(174, 99), (184, 96), (189, 88)], 1.2)): z -= fold(q, 1.5, a)
v = shade(z); t = np.clip((c.X-137+(c.noise(5, 4)-.5)*10)/18, 0, 1); t = (t*t*(3-2*t))[..., None]
c.fill(hd, c.ramp(v, S1)*(1-t)+c.ramp(v, S2)*t)
for x, y, a, b, k in ((126, 82, 8, 6, .28), (168, 79, 8, 6, .22)): c.fill(G(c.ellipse(x, y, a, b), 2.4)*hd, "#cc6a4c", k)
for q in ([(135.6, 87.4), (133.6, 89.3), (136, 91.2)], [(158, 83.4), (160, 85.2), (158.4, 87.4)]): c.fill(G(c.stroke(q, 2.2), .4)*hd, "#a34a3a", .5)
for q in ([(137.4, 88.8, .5), (133, 89, 1), (129.4, 89.4, .4)], [(156, 84.6, .5), (160, 84.8, 1), (163.8, 85.2, .4)]): c.fill(c.stroke(q), "#5a2a20", .85)
# kapali gozler
for q, s in (([(125, 70.6, .4), (129, 73, 1.3), (134, 72.6, 1.2), (136.6, 70.6, .4)], 1), ([(156.8, 68.8, .4), (159.4, 71, 1.2), (164.4, 71.2, 1.3), (168.6, 68.6, .4)], -1)):
    c.fill(c.stroke(q), "#3a2018", .95); e = curve([w[:2] for w in q], False, 6)
    for x, y in e[2:-1:3]: c.fill(c.stroke([(x, y, .7), (x+s*.9, y+1.8, .35)], smooth=False), "#3a2018", .8)
for q in ([(123, 62.6, .4), (129, 60, 1), (136, 60.6, .4)], [(157, 58.6, .4), (164, 57, 1.1), (171, 60, .4)]): c.fill(c.stroke(q), "#6a4430", .45)
# saclar
HR1 = [(0, "#2e150d"), (.4, "#6f3a1f"), (.7, "#b06c38"), (1, "#eec083")]; HR2 = [(0, "#120e0e"), (.4, "#2f2521"), (.7, "#645042"), (1, "#bfa27c")]
h1 = c.poly([(119, 44), (108, 41.6), (97, 45.6), (88, 55), (84.6, 68), (86.6, 83), (91, 94), (97, 100), (105, 98), (107, 88), (109, 78), (114, 70), (117, 60), (124, 51)], True)
cast(h1, hd, 1.4, 1, .8, .4); body(h1, HR1, .7, sum(fold([(119+d*.2, 46+d*.3), (103+d*.5, 58+d*.5), (96+d, 80), (99+d*.7, 97)], 1.1, .55) for d in (-9, -6, -3, 0, 3, 6, 9)))
h2 = c.poly([(170, 41), (178, 34.6), (191, 36.4), (203, 45.6), (208.4, 60), (206.6, 76), (199.6, 89), (192, 91), (190, 82), (188, 72), (183, 62), (175, 52)], True)
cast(h2, hd, -1, 1.4, .8, .4); body(h2, HR2, .7, sum(fold([(174+d*.3, 42-d*.3), (188+d, 54-d*.3), (196+d, 72), (195+d*.6, 88)], 1.1, .5) for d in (-7, -4, -1, 2, 5, 8)))
ear = c.ellipse(186, 74, 3.6, 5.4, 12); cast(ear, np.maximum(hd, h2), 1, 1, .6, .4); c.solid(ear, S2, L, 2.4, bump=-B(186.4, 74, 1.8, 3.2, 1.8, 12))

# ---- kadinin basinda et dilimi ve elma ----
mt = c.poly([(82, 50), (87, 43), (98, 39), (112, 37.6), (124, 40), (130, 46), (129, 54), (124, 53), (119, 47), (106, 48), (97, 52), (93, 60), (86, 62), (82, 57)], True); cast(mt, h1, 1, 2.4, 1, .5)
c.solid(mt, MT, L, 4.5, bump=c.noise(1, 3)*1.0); c.fill(c.stroke([(82, 52, 2), (87, 44, 2.6), (98, 40, 2.4), (112, 38.6, 2.4), (124, 41, 2.4), (130, 48, 2)])*mt, "#f6dcbc", .8)
def apple(x, y, r, stops, stem=True):
    m = c.poly([(x-r*.35, y-r*.86), (x-r*.85, y-r*.62), (x-r, y), (x-r*.72, y+r*.7), (x-r*.2, y+r*.92), (x+r*.2, y+r*.92), (x+r*.72, y+r*.7), (x+r, y), (x+r*.85, y-r*.62), (x+r*.35, y-r*.86), (x, y-r*.7)], True)
    c.solid(m, stops, L, r, bump=-B(x, y-r*.8, r*.3, r*.2, r*.35)); c.fill(G(c.ellipse(x-r*.42, y-r*.35, r*.2, r*.26, 20), .4), "#fffbe6", .8)
    if stem: c.fill(c.stroke([(x, y-r*.66, 1.3), (x+r*.12, y-r*1.15, 1)]), "#3a2212")
    return m
c.mul(G(c.ellipse(107, 40, 9, 2), .8)*mt, .5)
ap = apple(105, 29.5, 10.5, [(0, "#4a1a10"), (.35, "#a5381d"), (.6, "#d9702c"), (.8, "#efbb52"), (1, "#fff0ae")])

# ---- catal: adamin basina girer ----
def fork(x, y, a, l):
    r = np.radians(a); d = np.array([np.cos(r), np.sin(r)]); p = np.array([-d[1], d[0]]); P = lambda s, t, w: tuple(np.array([x, y])+p*s+d*t)+(w,)
    m = np.maximum.reduce([c.stroke([P(0, 12, 2), P(0, 20, 1.5), P(0, l, 2.6)])]+[c.stroke([P(s*.9, 0, .9), P(s, 7, 1.1), P(s*.55, 11, 1.6)]) for s in (-2.9, -1, 1, 2.9)]+[c.stroke([P(-2.2, 10, 2.2), P(2.2, 10, 2.2)], smooth=False)]); return m
fk = fork(204, 60, 27, 40); c.fill(G(c.ellipse(203.4, 60, 3, 4.6, 27), .8)*h2, "#0c0808", .7); cast(fk, h2, 1, 2, .5, .4); c.solid(fk, ST, L, 1.4)
hand(230, 75, 200, S1, .95, -1)

# ---- masaya akan hamur etek ve bicak ----
lobe = c.poly([(172, 176), (160, 174), (148, 177), (140, 183), (141, 190), (150, 194), (163, 193.6), (178, 191)], True); cast(lobe, np.maximum(top, man), 3, 2.4, 1.2, .5); body(lobe, JK, .9, fold([(164, 176), (168, 184), (166, 192)], 2.4, 1.4))
CR = [(0, "#7b5138"), (.45, "#dfb489"), (.75, "#f8dfb8"), (1, "#fffbea")]
cut = c.ellipse(143.4, 185.4, 5, 6.8, 12); c.solid(cut, JK, L, 2); c.solid(c.ellipse(142.8, 185.6, 3.9, 5.7, 12), CR, L, 3)
for x, y, a in ((130, 189.4, 62), (117.5, 188.6, 80)):
    s = c.ellipse(x, y, 4, 7.4, a); cast(s, top, 2, 1.6, .8, .5); c.solid(c.shift(s, 0, 1.2), JK, L, 2); c.solid(c.ellipse(x, y, 3, 6.3, a), CR, L, 3)

# ---- yakin kollar ----
# adam: kasik kadinin gogsunden bir parca hamur alir
sp = c.stroke([(172, 152, 2.6), (158, 144, 1.6), (145, 137, 1.8)]); bowl = c.ellipse(139, 133.4, 7.6, 4.6, 30)
c.fill(G(c.ellipse(135, 131, 8, 6.4, 30), .8)*wo, "#7a5a52", .65); cast(np.maximum(sp, bowl), np.maximum(wo, man), 1.4, 2.4, .8, .45)
c.solid(sp, ST, L, 1.4); c.solid(bowl, ST, L, 3); c.solid(c.poly([(130, 130), (133, 124.6), (139, 124.4), (144, 129), (145.4, 135), (139, 134.6)], True), BL, L, 4)
arm = c.stroke([(207, 124, 21), (214, 140, 20), (212, 155, 18.5), (198, 163, 16.5), (182, 158, 13.5)]); cast(arm, man, -1, 4, 2, .55)
body(arm, JK, .85, sum(fold(f, 2.2, 1.3) for f in ([(204, 146), (212, 150), (222, 148)], [(203, 153), (209, 158), (218, 162)], [(200, 155), (204, 162), (204, 170)], [(200, 132), (208, 135), (218, 132)])))
body(c.stroke([(183, 153, 5), (180.6, 158, 5), (180, 163, 5)]), BL, .8)
hand(172, 152.6, 208, S2, 1.0, 1)
# kadin: bicak adamin etegini ekmek gibi dilimler
kn = c.poly([(131, 175), (133, 171.4), (150, 179), (155, 184.6), (153, 187.4), (146, 184)], False); cast(kn, np.maximum(lobe, top), 1, 2, .6, .5)
c.solid(kn, ST, L, 1.2); c.fill(c.stroke([(133, 172.4), (150, 180)], .7), "#ffffff", .9); c.solid(c.stroke([(116, 167, 3.4), (132, 173.4, 3)], smooth=False), WOOD, L, 1.6)
arm = c.stroke([(80, 126, 20), (75, 143, 19), (79, 158, 18), (92, 166, 16), (107, 166, 13)]); cast(arm, wo, 2.5, 3, 2, .42)
body(arm, BL, .85, sum(fold(f, 2.2, 1.3) for f in ([(66, 148), (76, 150), (84, 146)], [(70, 160), (78, 158), (86, 153)], [(88, 158), (86, 166), (84, 173)], [(72, 134), (80, 137), (88, 134)])))
hand(119, 167.6, 22, S1, 1.0, -1)

# ---- masadaki yiyecekler ----
cast(c.ellipse(39, 182, 17, 4), top, 4, 1.6, 1, .5)
br = c.poly([(17, 180), (20, 172.6), (31, 168), (44, 168), (53, 172), (56, 178), (53, 184), (42, 185.4), (25, 184)], True)
c.solid(br, [(0, "#4e2a12"), (.4, "#a5672c"), (.7, "#d9a052"), (1, "#ffe5a6")], L, 7, bump=c.noise(.8, 1.4)*.35)
for x in (23, 30, 37): q = c.stroke([(x-1, 176, .6), (x+3, 171.6, 2.4), (x+8, 169.8, .8)])*br; c.fill(c.shift(q, 0, .7)*br, "#6d3a16", .6); c.fill(q, "#f7deac", .95)
c.solid(c.ellipse(50, 177.4, 5.4, 6.8, 14), [(0, "#7a4318"), (1, "#cf9348")], L, 2); c.solid(c.ellipse(50.2, 177.5, 4.4, 5.8, 14), CR, L, 2, bump=c.noise(.5)*1.2)
for x, y, a in ((84, 186.6, 4), (236, 187.6, -8)):
    s = c.poly([(x-10, y), (x-5, y-4), (x+4, y-4.4), (x+10, y-1), (x+7, y+3), (x-3, y+3.4)], True); cast(s, top, 2.6, 1.6, .8, .5); c.solid(c.shift(s, 0, 1), [(0, "#4a201c"), (1, "#8a463a")], L, 2); c.solid(s, MT, L, 3, bump=c.noise(.8, 2)*.8); c.fill(c.stroke([(x-9, y-.6, 1), (x-4, y-3.4, 1.8), (x+4, y-3.6, 1.4)])*s, "#f8dfc2", .85)
cast(c.ellipse(258, 178.5, 7, 3), top, 3, 1.4, 1, .5)
ap = apple(256, 172.6, 7.6, [(0, "#8a6238"), (.4, "#d9b97a"), (.7, "#f6e6b4"), (1, "#fffef0")]); RD = [(0, "#4a1a10"), (.4, "#a5381d"), (.7, "#d9702c"), (1, "#f8c868")]
c.solid(ap*c.poly([(244, 172), (252, 175), (260, 173.6), (268, 169), (268, 184), (244, 184)]), RD, L, 3)
pe = c.stroke([(262.6, 174, 2.4), (268, 176, 3), (267, 180, 2.8), (261, 181.4, 2.4), (257.6, 184, 1.6)]); cast(pe, top, 1.4, 1, .5, .5); c.solid(pe, RD, L, 1.6)
for i, (x, y) in enumerate(((190, 195), (197, 192.6), (201, 197), (209, 193.6), (182, 194.4))):
    b = c.ellipse(x, y, 2.6, 1.7, i*50); cast(b, top, 1, .8, .4, .5); c.solid(b, [(0, "#5e3a24"), (.6, "#d8b98a"), (1, "#fff5d8")], L, 1.6)
c.mul(np.clip((c.Y-204)/40, 0, 1), .55)
c.save("cannibalism")
