"""Imperial Violets (1938) uzerine: altin tabakta kopuk ahize ve uc sardalya, piyano kapagi golgesi, el ele iki golge, kulube, sandal."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 204, seed=9); L = np.array([-.55, -.62, .56]); H = 70
def cast(m, dx, dy, r, k): c.mul(c.blur(c.shift(m, dx, dy), r)*k, .12)
# ---- aksam gogu ----
w = (c.noise(6, 60)-.5)*16
c.fill(np.ones_like(c.X), c.ramp((c.Y+w)/H, [(0, "#3f3b4d"), (.3, "#665c6c"), (.6, "#a08a86"), (.85, "#dcc19a"), (1, "#f2dfae")]))
st = c.noise(2.4, 44); c.fill(np.clip((st-.58)*3, 0, 1)*(c.Y < H-4), "#e9cfae", .32); st = c.noise(3, 50); c.fill(np.clip((st-.6)*3, 0, 1)*(c.Y < H-10), "#332f42", .45)
# ---- bulanik daglar ----
for pts, col, r in (([(-9, 60), (24, 56), (52, 61), (84, 53), (112, 57), (150, 65), (200, 66), (240, 58), (270, 52), (299, 57)], "#8d7a86", 1.3), ([(-9, 65), (30, 63), (70, 66), (120, 68), (190, 69), (236, 65), (299, 62)], "#6b5a68", .9)):
    c.fill(c.blur(c.poly(list(curve(pts))+[(299, 73), (-9, 73)]), r)*(c.Y < H+2), col, .85)
# ---- kumsal ----
c.vgrad(H, 204, [(0, "#d9bd8c"), (.12, "#c9a56f"), (.4, "#b08655"), (1, "#8a623c")]); G = (c.Y > H).astype(float)
c.px *= 1+((c.noise(.7, 7)-.5)*.2*G)[..., None]; c.px *= 1+((c.noise(5, 40)-.5)*.16*G)[..., None]
# ---- kulube ----
def house(x, y):
    f = c.poly([(x, y), (x, y-13), (x+9, y-20), (x+18, y-13), (x+18, y)]); s = c.poly([(x+18, y), (x+18, y-13), (x+40, y-12), (x+40, y-1)]); r = c.poly([(x+8.4, y-21), (x+31, y-19.4), (x+41.6, y-11), (x+18, y-12.4)])
    c.fill(c.blur(c.poly([(x+16, y), (x+40, y-1.4), (x+66, y+1.4), (x+48, y+4)]), .7), "#4f3a40", .6)
    n = c.noise(.8, 1.4); c.fill(f, c.ramp(n, [(0, "#d8c3a0"), (1, "#fff3d4")])); c.fill(s, c.ramp(n, [(0, "#7e6a68"), (1, "#a58e80")]))
    c.fill(r, c.ramp((np.sin(c.X*2.2+c.Y*1.5)+1)/2, [(0, "#6e4234"), (1, "#a86a4a")])); c.fill(c.stroke([(x-1.2, y-12), (x+9, y-20.8), (x+19, y-12.4)], 1.1, False), "#8c5540")
    c.fill(c.poly([(x+6, y), (x+6, y-9), (x+12, y-9), (x+12, y)]), "#2a1f24"); c.fill(c.poly([(x+26, y-4.6), (x+26, y-8.4), (x+30, y-8.2), (x+30, y-4.6)]), "#2f252c")
house(217, 79)
# ---- sandal: yalniz cizgi ----
bt = np.maximum.reduce([c.stroke([(143, 79, .7), (149, 84, .9), (160, 86, .9), (173, 85, .9), (182, 78, .7)]), c.stroke([(143, 79), (156, 81.4), (170, 81), (182, 78)], .8), c.stroke([(143, 79), (155, 77.4), (170, 77), (182, 78)], .6), c.stroke([(155, 77.8), (156, 81.2)], .6), c.stroke([(168, 77.2), (169, 81)], .6)])
c.fill(c.blur(c.ellipse(168, 87, 18, 1.6), .6), "#6b4f48", .5); c.fill(bt, "#4a3338", .9)
# ---- piyano kapagi golgesi ----
lid = c.poly(list(curve([(300, 90), (262, 88.6), (232, 90), (208, 95), (192, 102), (174, 107), (152, 108), (136, 112), (122, 122), (106, 134), (80, 141), (48, 145), (18, 154), (-8, 166)]))+[(-8, 214), (300, 214)])
sm = c.blur(lid, 1.1)
# ---- iki kisinin golgesi: buyuk ve cocuk ----
P = lambda x0, y0, k, q: [(x0+(a*.55-b*.42)*k, y0+b*k*.46)+tuple(w*k for w in r) for a, b, *r in q]   # a: yana, b: yukari eksi
def shade(x0, y0, k, skirt, arm):
    ms = [c.poly(P(x0, y0, k, [(-13, -62), (-15, -84), (-10, -96), (0, -100), (10, -96), (15, -84), (12, -62)]), True), c.ellipse(*P(x0, y0, k, [(0, -113)])[0], 5.4*k, 5.2*k), c.stroke(P(x0, y0, k, [(0, -100, 5), (0, -108, 5)]), smooth=False)]
    if skirt: ms.append(c.poly(P(x0, y0, k, [(-12, -66), (12, -66), (25, -22), (-23, -22)])))
    else: ms.append(c.poly(P(x0, y0, k, [(-14, -66), (13, -66), (16, 0), (3, 0), (0, -46), (-6, 0), (-19, 0)])))
    ms += [c.stroke(P(x0, y0, k, [(-8, -30, 6), (-8, 30, 5)]), smooth=False), c.stroke(P(x0, y0, k, [(8, -30, 6), (8, 30, 5)]), smooth=False)]
    ms += [c.stroke(P(x0, y0, k, a)) for a in arm]; return np.maximum.reduce(ms)
A = shade(24, 150, .98, False, [[(-11, -92, 5.4), (-21, -72, 4.6), (-20, -50, 4)]]); K = shade(63, 143, .56, True, [[(11, -90, 5.4), (22, -74, 4.6), (24, -56, 4)]])
ha = P(24, 150, .98, [(11, -92)])[0]; hb = P(63, 143, .56, [(-11, -91)])[0]; arm = c.stroke([(*ha, 3.8), ((ha[0]+hb[0])/2-1, max(ha[1], hb[1])+2, 3), (*hb, 2.6)])
A = c.blur(np.maximum.reduce([A, K, arm]), .45)*G
dark = np.maximum(sm, A*.9)
sh = np.array([.40, .33, .43]); c.px = c.px*(1-dark[..., None]*(1-sh)); c.fill(sm*np.clip((c.Y-150)/60, 0, 1), "#1b1420", .45)
c.fill(c.blur(c.ellipse(150, 154, 120, 30), 14), "#7a5f62", .28)
# ---- altin tabak ----
GO = [(0, "#2b1808"), (.35, "#7a4d18"), (.6, "#bf8a30"), (.82, "#efc766"), (1, "#fff4c0")]
X, Y0 = 150, 158; o = c.ellipse(X, Y0, 92, 28); cast(o, 9, 7, 3, 1); c.solid(c.shift(o, 0, 3), [(0, "#1e1006"), (.6, "#5d3a14"), (1, "#a87a30")], L, 4); c.solid(o, GO, L, 5)
c.fill(c.ellipse(X, Y0, 89, 26.2), c.ramp((c.X-60)/180+(c.noise(1, 30)-.5)*.2, [(0, "#eec25e"), (.35, "#c8933a"), (.7, "#a4722a"), (1, "#d2a04a")]))
i1 = c.ellipse(X, Y0+.6, 70, 18.6); c.fill(c.blur(i1, 1.2), "#5e3b14", .6); i2 = c.ellipse(X, Y0+1.8, 69, 18); r = (c.X-X)/69+(c.Y-Y0)/30
c.fill(i2, c.ramp((r+1.6)/3.2, [(0, "#7a5019"), (.3, "#a8782c"), (.7, "#d8a648"), (1, "#f6da8a")])); c.fill(c.blur(c.ellipse(186, 170, 26, 4), 2)*i2, "#fff0b4", .5)
an = np.arctan2((c.Y-Y0)/27, (c.X-X)/90); rr = np.hypot((c.X-X)/90, (c.Y-Y0)/27); c.fill(np.clip(np.sin(an*56)*2-.6, 0, 1)*(rr > .82)*(rr < .95), "#7a4d18", .5)
# ---- ahize: yan yatmis, kulaklik ve agizlik bize donuk ----
BK = [(0, "#030304"), (.45, "#0f0d11"), (.7, "#29252d"), (.86, "#5d5763"), (.95, "#b5aeb9"), (1, "#ffffff")]
hn = c.stroke([(92, 139, 13), (104, 130.6, 13), (122, 126.4, 12), (146, 124, 12.4), (170, 123.4, 12), (188, 125.6, 13), (201, 132, 13)])
E1, E2 = (87, 146, 17.5, 13.6, 14), (206, 139.6, 19.5, 14.6, -12); hs = []
for x, y, a, b, t in (E1, E2): hs.append(np.maximum(c.ellipse(x, y, a, b, t), c.ellipse(x+(5 if x < 150 else -5), y-5, a*.8, b*.82, t)))
al = np.maximum.reduce([hn]+hs); cast(al, 7, 7, 2.4, .95); c.solid(hn, BK, L, 6.4)
c.fill(c.blur(c.stroke([(103, 126.6, .5), (122, 122.6, 1.7), (146, 120.2, 1.8), (170, 119.8, 1.5), (188, 121.8, .5)]), .35), "#f6eff6", .8); c.fill(c.blur(c.stroke([(108, 134, .6), (146, 128.6, 1.2), (184, 129.6, .6)]), .5), "#7d5a30", .5)
for m, (x, y, a, b, t) in zip(hs, (E1, E2)):
    c.solid(m, BK, L, 6); c.fill(c.ellipse(x, y+1, a*.95, b*.93, t), "#5d5763"); d = c.ellipse(x+.5, y+1.7, a*.89, b*.86, t); c.solid(d, BK, (.5, .6, .62), 5, bump=-c.bump(x, y+1.7, a*.6, b*.6, 5, t))
    c.fill(c.blur(c.stroke([(x-a*.72, y-b*.1, .4), (x-a*.45, y-b*.52, 1.3), (x, y-b*.68, .5)]), .35)*d, "#d9d2dd", .8)
    th = np.radians(t); k = [(0, 0)]+[(np.cos(q)*.24, np.sin(q)*.24) for q in np.arange(6)*np.pi/3]+([(np.cos(q)*.5, np.sin(q)*.5) for q in np.arange(12)*np.pi/6] if x > 150 else [])
    h = np.maximum.reduce([c.ellipse(x+.5+u*a*np.cos(th)-v*b*np.sin(th), y+1.9+u*a*np.sin(th)+v*b*np.cos(th), 1.05, .85) for u, v in k]); c.fill(c.shift(h, .3, .5), "#756e7b", .9); c.fill(h, "#000000")
# ---- uc sardalya ----
FR = [(0, "#1c0f0a"), (.28, "#5a3618"), (.52, "#a06c30"), (.74, "#cf9f5c"), (.9, "#ecd6a6"), (1, "#fffbe6")]
def fish(x, y, k, a, bend, sd):
    ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); T = lambda q: [(x+(p[0]*ca-(p[1]+bend*(p[0]/30)**2)*sa)*k, y+(p[0]*sa+(p[1]+bend*(p[0]/30)**2)*ca)*k)+tuple(v*k for v in p[2:]) for p in q]
    b = c.poly(T([(-33, .6), (-30, -2.2), (-23, -4.8), (-12, -6), (2, -5.6), (15, -3.6), (25, -1.6), (31, -.9), (31, 1), (25, 1.8), (15, 4), (2, 5.8), (-12, 5.8), (-23, 4.2), (-30, 2.4)]), True)
    t = c.poly(T([(29, -.6), (35, -4.4), (41, -7.4), (38.4, -.6), (41.6, 6), (35, 3.6), (29, 1)])); f = np.maximum(c.poly(T([(-4, -5), (2, -9.6), (8, -4.4)])), c.poly(T([(-13, 5), (-7, 8.6), (-6, 5)])))
    al = np.maximum.reduce([b, t, f]); cast(al, 3, 2.6, 1.3, .85); c.solid(np.maximum(t, f), [(0, "#1c0f0a"), (.6, "#7a4a22"), (1, "#d6a45c")], L, 1.4, bump=c.noise(.4, 1)*.5)
    c.solid(b, FR, L, 5.4*k, bump=c.noise(.7)*.75); up = c.stroke(T([(-24, -3.4, 2), (-6, -4.4, 3.2), (14, -2.6, 2), (28, 0, .8)])); c.fill(c.blur(up, .6)*b, "#2c2c34", .62)
    c.fill(c.stroke(T([(-21.6, -4.4, .5), (-19.6, 0, 1), (-21.6, 4, .5)])), "#2a160c", .85); c.fill(c.stroke(T([(-33, 1, .5), (-29, 1.8, .7), (-27, 1.6, .3)])), "#2a160c", .85)
    e = T([(-27.4, -1)])[0]; c.fill(c.ellipse(*e, 1.8*k, 1.7*k), "#f2ead2"); c.fill(c.ellipse(*e, 1.05*k, 1*k), "#120b0a")
fish(148, 150.6, .86, -2, -1, 1); fish(139, 161, .98, -3, 1.4, 2); fish(155, 171.6, 1.04, 3, -1.6, 3)
c.mul(np.clip((c.Y-184)/34, 0, 1), .5); c.mul(np.clip((c.X-236)/90, 0, 1)*G, .6)
c.save("violets")
