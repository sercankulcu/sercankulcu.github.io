"""The Hallucinogenic Toreador (1968-70) uzerine: arkadan gorulen giyimli Venusler, aralarindan bakan boga guresci yuzu, arena, sinekler, boga, cocuk."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(216, 288, seed=21); L = np.array([.62, -.52, .58]); L /= np.linalg.norm(L)
G = lambda x, y, rx, ry, a=0: c.bump(x, y, rx, ry, 1, a)
rim = lambda x, y0: y0-16*((x-107)/107.)**2
# ---- gok ve arena ----
c.vgrad(0, 60, [(0, "#e9a63a"), (.5, "#f6cf66"), (1, "#fbe7a0")])
D = c.Y-rim(c.X, 0)                      # tribun yuksekligi
c.fill((D > 40).astype(float)*1.0, c.ramp((D-40)/46, [(0, "#8a3a22"), (.4, "#a8402a"), (1, "#c9582f")]))
sun = np.clip((c.X-96-(c.Y-40)*.5)/8, 0, 1)
for i in range(7):                        # basamaklar
    y = 60+i*3.6; c.fill(np.clip(1-abs(D-y)/.7, 0, 1), "#f0b46a", .55*(.35+.65*1)); c.fill(np.clip(1-abs(D-y-1.5)/1.0, 0, 1), "#5a1a18", .5)
rr = np.random.default_rng(4)             # seyirciler: renkli noktalar
def crowd(d, pick):
    r = np.random.default_rng(4)
    for i in range(1500):
        x = r.uniform(0, 216); k = r.integers(0, 7); y = rim(x, 58.6+k*3.6); q = r.integers(0, 5)
        if q == pick: d.ellipse([(x-.8)*SS, (y-.9)*SS, (x+.8)*SS, (y+.8)*SS], fill=255)
for q, col in enumerate(("#f6d9a0", "#d9342a", "#f2b632", "#35514a", "#7a2a2a")): c.fill(c._draw(lambda d: crowd(d, q)), col, .8)
# kemerler ve ust sirada kucuk Venusler
back = ((D > 36) & (D < 58)).astype(float); c.fill(back, c.ramp((D-36)/22, [(0, "#d98d4a"), (1, "#a8552f")]))
def arches(d):
    for i in range(-1, 19):
        x = 6+i*12.2; y = float(rim(x, 0)); d.rectangle([(x-3.6)*SS, (y+45)*SS, (x+3.6)*SS, (y+57)*SS], fill=255); d.ellipse([(x-3.6)*SS, (y+41.4)*SS, (x+3.6)*SS, (y+48.6)*SS], fill=255)
ar = c._draw(arches); c.fill(ar, "#4a1518"); c.fill(ar*np.clip(c.shift(1-ar, 1.4, 0), 0, 1), "#7e2c22")
c.fill(np.clip(1-abs(D-37)/1.1, 0, 1), "#ffe6ae"); c.fill(np.clip(1-abs(D-57.6)/1.0, 0, 1), "#f2c17c")
def tiny(d, x, y, k):
    P = lambda pts: [((x+a*k)*SS, (y+b*k)*SS) for a, b in pts]
    d.ellipse(P([(-1.1, -17), (1.1, -14.2)]), fill=255)
    d.polygon(P([(-.5, -14.6), (.6, -14.6), (2.3, -13.4), (2.1, -11), (1.3, -9.6), (2.2, -7.6), (2.5, -3), (2.2, 0), (-2, 0), (-2.2, -4), (-1.9, -7.6), (-1.2, -9.6), (-2.3, -13.2)]), fill=255)
def row(d, dx=0):
    for i in range(-1, 19):
        x = 6+i*12.2; tiny(d, x+dx, float(rim(x, 36.4)), .72)
c.fill(c._draw(row), "#6e2a22"); c.fill(c._draw(lambda d: row(d, .5))*c._draw(row)*c.blur(c.shift(c._draw(row), 0, 0), .3), "#f2dcae", .8)
def arcv(d):
    for i in range(-1, 19):
        x = 6+i*12.2; tiny(d, x, float(rim(x, 57)), .68)
c.fill(c._draw(arcv), "#e3b27c", .85)
# kizil perde ve kum
c.fill(((D > 84) & (D < 93)).astype(float), c.ramp((D-84)/9, [(0, "#d8362a"), (1, "#7c1519")])); c.fill(np.clip(1-abs(D-84.4)/.8, 0, 1), "#ffd27a")
sand = (D > 93).astype(float); c.fill(sand, c.ramp((c.Y-84)/204, [(0, "#eab04f"), (.35, "#dd8f3c"), (.65, "#c4622c"), (1, "#7a2a1c")]))
c.px *= 1+((c.noise(.8, 4)-.5)*.16*sand)[..., None]
sd = c.poly([(-5, 80), (60, 84), (26, 292), (-5, 292)]); c.mul(c.blur(sd, 4)*sand, .55)
# sagda Cap de Creus kayaliklari
m = c.poly([(220, 104), (208, 110), (200, 122), (193, 127), (188, 140), (180, 146), (176, 160), (170, 170), (168, 232), (220, 244)])
z = c.noise(9, 6)*26+c.noise(3.4, 2)*5; c.mul(c.blur(m, 3), .7); c.fill(m, c.ramp(np.clip(c.light(z, (.7, -.55, .5))*.75+.2, 0, 1), [(0, "#5c2438"), (.4, "#a8566a"), (.7, "#e09a86"), (1, "#ffe2b0")]))

# ---- Venus: arkadan, giyimli ----
MB = [(0, "#4a2418"), (.3, "#935a3a"), (.55, "#cf9a68"), (.78, "#f2d3a0"), (1, "#fff6dc")]
SK = {"w": [(0, "#4a3a48"), (.3, "#8f7f86"), (.55, "#cfc2b4"), (.78, "#f3ead6"), (1, "#ffffff")],
      "r": [(0, "#2e0510"), (.35, "#7c1118"), (.6, "#c42422"), (.82, "#f0563a"), (1, "#ffc98a")],
      "y": [(0, "#5a2408"), (.35, "#a85a14"), (.6, "#e39a26"), (.82, "#f9cf55"), (1, "#fff3b4")]}
def venus(cx, y0, k, s, skirt, tunic, li=None, seed=1):
    l = L if li is None else li; r = np.random.default_rng(seed)
    T = lambda p: [(cx+s*(a+.15*np.sin(b*1.05-1.2)+.02*b-.05)*k, y0+b*k)+tuple(w*k for w in q) for a, b, *q in p]
    def fold(paths, w, h): return sum(c.blur(c.stroke(T([(a, b, w) for a, b in p])), w*k*.42)*h*k for p in paths)
    # etek
    sk = c.poly(T([(-.90, 3.72), (-1.08, 4.4), (-.98, 5.3), (-.82, 6.3), (-.86, 7.4), (-1.02, 8.0), (-.6, 8.22), (-.1, 8.05), (.35, 8.25), (.85, 8.1), (1.35, 8.22), (1.42, 7.95), (1.08, 7.0), (.95, 6.0), (1.08, 4.9), (1.06, 4.2), (.92, 3.65), (.3, 3.35), (-.4, 3.3)]), True)
    c.mul(c.blur(c.shift(sk, -3.5, 1.5), 2.4), .55)
    P = [[(.95, 3.9), (.3+.0*i, 4.6+.35*i), (-.85+.22*i, 5.0+.62*i+.1*np.sin(i*2)), (-.95+.33*i, 8.1)] for i in range(6)]+[[(1.0, 4.2), (.95, 6), (1.0-.1*j, 8)] for j in range(2)]
    c.solid(sk, SK[skirt], l, .95*k, bump=fold(P, .17, .27)+fold([[(a+.13, b) for a, b in p] for p in P], .10, -.16)+c.bump(*T([(-.35, 4.5)])[0], .6*k, .8*k, .28*k)+c.bump(*T([(.5, 4.4)])[0], .55*k, .8*k, .22*k))
    # govde: ince tunik
    bd = c.poly(T([(-.27, 1.12), (-.42, 1.38), (-.86, 1.56), (-1.02, 1.8), (-.98, 2.35), (-.78, 2.62), (-.68, 3.0), (-.78, 3.5), (-.9, 3.95), (0, 4.1), (.92, 3.95), (.82, 3.45), (.72, 2.95), (.80, 2.5), (.98, 2.2), (1.0, 1.75), (.84, 1.54), (.42, 1.38), (.27, 1.12)]), True)
    c.mul(c.blur(c.shift(bd, -2, 1.5), 1.6), .6)
    tf = [[(.80, 1.62), (.45, 2.1), (-.1, 2.75), (-.7, 3.25)], [(.62, 1.52), (.1, 2.05), (-.35, 2.45), (-.78, 2.75)], [(.3, 1.45), (-.2, 1.85), (-.85, 2.2)], [(.86, 1.9), (.55, 2.6), (.1, 3.2), (-.5, 3.75)], [(.8, 2.4), (.6, 3.0), (.3, 3.7)]]
    b = fold(tf, .13, .17)+c.bump(*T([(-.45, 1.95)])[0], .42*k, .5*k, .20*k)+c.bump(*T([(.45, 1.95)])[0], .42*k, .5*k, .20*k)-c.bump(*T([(0, 2.4)])[0], .14*k, .9*k, .14*k)
    c.solid(bd, tunic, l, .8*k, bump=b)
    # kopmus kollar
    for q in ([(-.88, 1.75, .42), (-1.02, 2.2, .40), (-1.0, 2.62, .36)], [(.88, 1.72, .42), (1.04, 1.98, .40)]):
        a = c.stroke(T(q)); c.solid(a, MB, l, .2*k)
        e = T([q[-1][:2]])[0]; c.fill(c.ellipse(e[0], e[1]+.10*k, .15*k, .08*k), "#8a5a44", .8)
    # bel ortusu: kalcada kivrilan rulo
    c.solid(c.stroke(T([(-.92, 3.72, .22), (-.4, 3.92, .30), (.3, 3.86, .32), (.95, 3.55, .24)])), SK[skirt], l, .15*k, bump=c.noise(.5, 1.4)*1.1)
    # boyun, bas, topuz
    c.solid(c.stroke(T([(0, .8, .46), (.0, 1.12, .5), (0, 1.36, .7)])), MB, l, .22*k)
    hd = c.ellipse(*T([(.02, .52)])[0], .42*k, .52*k, s*6); c.solid(hd, MB, l, .4*k)
    hr = c.poly(T([(-.42, .75), (-.46, .4), (-.3, .05), (.04, -.06), (.36, .08), (.47, .42), (.40, .78), (.18, .98), (-.2, .98)]), True)
    HR = [(0, "#1c0b0a"), (.45, "#5a2a1a"), (.75, "#a8683a"), (1, "#f0c884")]
    c.solid(hr, HR, l, .34*k, bump=np.sin((c.Y-y0)/k*15+3*np.cos((c.X-cx)/k*3.4))*.045*k); c.fill(c.stroke(T([(-.44, .52, .07), (-.15, .34, .09), (.2, .32, .09), (.45, .46, .07)])), "#e8b45a"); c.solid(c.ellipse(*T([(0, .72)])[0], .24*k, .21*k), HR, l, .2*k)
    return sk, bd
TN = [(0, "#5a2a1e"), (.3, "#a5684a"), (.55, "#dba878"), (.78, "#f7dcb2"), (1, "#fffaea")]
TD = [(0, "#2c0f12"), (.35, "#6b3226"), (.6, "#a5633e"), (.82, "#d9a060"), (1, "#ffe2a4")]
# orta uzakta kucuk Venus: gurescinin burnu
venus(107.5, 90, 7.0, 1, "w", TN, seed=9)
venus(33, 104, 18.6, -1, "r", TD, seed=2); venus(183, 98, 19.2, 1, "y", TD, seed=3)
venus(84, 90, 20.2, 1, "w", TN, seed=4); venus(131.5, 90, 20.2, -1, "w", TN, np.array([.5, -.55, .6])/.95, seed=5)
# yesil golge: kravat; iki etek arasinda
t = c.poly([(104, 183), (112, 183), (115, 190), (112, 197), (117, 226), (108, 240), (100, 226), (104, 197), (101, 190)], True)
c.mul(c.blur(c.shift(t, -1.5, 1.5), 1.2), .6); c.solid(t, [(0, "#06231c"), (.5, "#14604a"), (.8, "#3fa070"), (1, "#b6e6a0")], L, 5, bump=c.noise(6, 1.2)*3)
# ---- yuz: genis yumusak tonlar ----
face = np.clip(c.blur(c.poly([(60, 84), (78, 72), (107, 68), (137, 72), (155, 84), (157, 112), (151, 140), (136, 164), (118, 178), (97, 178), (79, 164), (64, 140), (58, 112)], True), 2.2), 0, 1)
c.fill(face*np.clip((104-c.Y)/8, 0, 1), "#d89a62", .45)
c.fill(face, "#d08a58", .20)
c.mul(np.clip(face*np.clip((104-c.X)/26, 0, 1), 0, 1), .56)
for x, s in ((84, 1), (131, -1)):
    c.mul(np.clip(G(x, 97, 17, 9)*1.3, 0, 1), .62)                     # goz cukuru
    c.fill(c.blur(c.stroke([(x-17*s, 90, 2.4), (x-3*s, 84, 5), (x+13*s, 88, 3.4)]), 1.0), "#2a0f0c", .82)   # kas
    c.fill(c.blur(c.stroke([(x-14*s, 101, 1), (x, 108.5, 1.8), (x+13*s, 102, 1)]), .6), "#4a1e16", .5)       # alt kapak
    c.fill(np.clip(G(x-3*s, 123, 11, 8)*1.0, 0, 1), "#ffdcae", .35)
c.fill(np.clip(G(108, 112, 4.5, 24), 0, 1), "#fff0cc", .42); c.mul(np.clip(G(96.5, 118, 4, 14), 0, 1), .66)
c.mul(np.clip(G(107, 136, 13, 3.4)*1.2, 0, 1), .42); c.fill(np.clip(G(108, 129, 6, 5), 0, 1), "#fff0cc", .5)
lip = c.poly([(88, 149), (98, 145.4), (107, 147), (116, 145.2), (127, 148.6), (117, 154.6), (107, 156), (97, 154.8)], True)
c.fill(c.blur(lip, .7), "#a3201f", .72); c.fill(c.blur(c.stroke([(87, 149.4, .8), (98, 149.4, 1.5), (107, 150.6, 1.6), (117, 149.2, 1.5), (128, 149, .8)]), .4), "#3a0a0c", .85)
c.fill(c.blur(c.stroke([(100, 153, 1), (108, 153.6, 1.8), (116, 152.6, 1)]), .6), "#ff9a7a", .5)
c.mul(np.clip(G(107, 160, 14, 3.2), 0, 1), .62); c.fill(np.clip(G(108, 168, 12, 6), 0, 1), "#ffe0b0", .4)
out = c.blur(c.poly([(48, 78), (166, 78), (168, 120), (158, 160), (128, 184), (107, 188), (88, 184), (56, 160), (46, 120)], True), 3)*(1-face); c.mul(np.clip(out, 0, 1), .40)
# gozyasi
c.solid(c.poly([(77, 108), (79.4, 114), (78.8, 118), (76.4, 119), (74.2, 117), (74.6, 113)], True), [(0, "#7d8fa0"), (.6, "#dfe9ea"), (1, "#ffffff")], L, 2.5)
# ---- sinekler: sapka, file ----
fl = []
for r in range(6):
    n = 15-r; w = 47-r*2.2
    for i in range(n): u = -1+2*i/(n-1); fl.append((107+u*w, 80-r*4.1-7*(1-u*u), .95, 0))
for s in (-1, 1):
    for x, y in ((55, 70), (59, 74), (54, 78), (59, 82), (50, 75), (51, 82)): fl.append((107+s*(107-x), y, .85, 0))
for s in (-1, 1):
    for a in range(3):
        for i in range(12-a*2): fl.append((107+s*(52.5+a*4.6-i*i*.09), 88+i*6.0+a*2, .78, .5*s))
for i in range(9): fl.append((8+i*9, 176-i*8.5, .7, -.7)); fl.append((4+i*9, 168-i*8.5, .7, -.7))
def flies(d, wing):
    for x, y, k, a in fl:
        ca, sa = np.cos(a), np.sin(a); P = lambda u, v: ((x+(u*ca-v*sa)*k)*SS, (y+(u*sa+v*ca)*k)*SS)
        if wing:
            for s in (-1, 1): d.polygon([P(0, -.5), P(s*2.3, .8), P(s*1.9, 2.1), P(s*.4, 1.2)], fill=255)
        else:
            d.polygon([P(0, -1.6), P(.9, -.4), P(.7, 1.6), P(0, 2.4), P(-.7, 1.6), P(-.9, -.4)], fill=255); q = P(0, -1.6); d.ellipse([q[0]-.75*k*SS, q[1]-.6*k*SS, q[0]+.75*k*SS, q[1]+.6*k*SS], fill=255)
cap = c.blur(c.poly([(55, 88), (47, 82), (46, 73), (54, 66), (66, 63), (76, 54), (107, 47), (138, 54), (148, 63), (160, 66), (168, 73), (167, 82), (159, 88), (140, 79), (107, 73), (75, 79)], True), .8); c.fill(cap, "#1c0c14", .78)
c.fill(c._draw(lambda d: flies(d, 1)), "#b9b3c4", .75); c.fill(c._draw(lambda d: flies(d, 0)), "#0c070c")
# ---- Gala, sag ustte altin isik icinde ----
gx, gy = 185, 34
c.fill(np.clip(G(gx, gy, 25, 27)*1.4, 0, 1), "#ffe07a", .8); h = c.ellipse(gx, gy, 20, 23); c.solid(h, [(0, "#7a3c10"), (.5, "#c9822a"), (.8, "#eeb94e"), (1, "#fff0b0")], L, 4)
c.fill(c.ellipse(gx, gy, 17.4, 20.4), c.ramp((c.Y-gy+20)/40, [(0, "#5a2412"), (1, "#a85a22")])); clip = c.ellipse(gx, gy, 17.4, 20.4)
HRG = [(0, "#140807"), (.5, "#3c1c14"), (.8, "#7a4426"), (1, "#c98a4e")]; GS = [(0, "#5c2c1c"), (.35, "#a8684a"), (.6, "#dfa57a"), (.82, "#f8d6a8"), (1, "#fff6de")]
c.solid(c.poly([(gx-12, gy+9), (gx-13.5, gy-4), (gx-9, gy-14), (gx, gy-17), (gx+9, gy-14), (gx+13.5, gy-4), (gx+12, gy+9), (gx+6, gy+13), (gx-6, gy+13)], True)*clip, HRG, L, 5, bump=c.noise(1.2, .5)*1.5)
c.solid(c.poly([(gx-19, gy+24), (gx-13, gy+15), (gx-4, gy+13), (gx+4, gy+13), (gx+13, gy+15), (gx+19, gy+24)], True)*clip, [(0, "#3a1008"), (.6, "#a34420"), (1, "#f0a050")], L, 4); c.solid(c.stroke([(gx, gy+5, 7), (gx, gy+15, 8)])*clip, GS, L, 3)
fm = c.poly([(gx-8.4, gy-7), (gx-8.6, gy), (gx-6.6, gy+6), (gx-2.4, gy+10.4), (gx+2, gy+10.4), (gx+6.4, gy+6), (gx+8.6, gy), (gx+8.4, gy-7), (gx+4, gy-11.6), (gx-4, gy-11.6)], True)
c.solid(fm, GS, L, 6, bump=c.bump(gx+.2, gy+.6, 1.3, 4.4, 1.6)+c.bump(gx-5, gy+3, 2.4, 2, .8)+c.bump(gx+5, gy+3, 2.4, 2, .8)-c.bump(gx-3.8, gy-1.8, 2.4, 1.4, 1)-c.bump(gx+3.8, gy-1.8, 2.4, 1.4, 1))
for s in (-1, 1): c.fill(c.stroke([(gx+s*1.8, gy-3.6, .7), (gx+s*4, gy-4.4, 1.1), (gx+s*6.4, gy-3.8, .5)]), "#2c120c"); c.fill(c.ellipse(gx+s*3.8, gy-1.6, 1.7, .9), "#2a120e"); c.fill(c.ellipse(gx+s*3.8+.6, gy-2, .5, .4), "#ffffff")
c.fill(c.ellipse(gx, gy+3.9, 1.7, .5), "#6e3422", .7); c.fill(c.stroke([(gx-2.8, gy+6.7, .5), (gx, gy+6.3, 1.2), (gx+2.8, gy+6.8, .5)]), "#9c2a22")
# ---- kan golu, koy, sari yatak ----
blood = c.poly([(150, 268), (140, 258), (120, 254), (98, 255), (76, 260), (62, 269), (60, 280), (72, 292), (150, 292), (160, 280)], True); c.fill(c.blur(blood, .4), "#7e0f14"); c.fill(c.stroke([(150, 262), (120, 255), (90, 257), (66, 267)], .7), "#e8604a", .7)
bay = c.poly([(140, 268), (124, 261), (104, 260), (84, 264), (70, 272), (72, 281), (82, 292), (140, 292), (148, 280)], True); c.fill(c.blur(bay, .5), c.ramp((c.Y-259)/29+(c.noise(.4, 7)-.5)*.5, [(0, "#bfe6d6"), (.35, "#4fb0b8"), (1, "#175f86")])); c.fill(c.stroke([(140, 268.6), (124, 261.6), (104, 260.6), (84, 264.6), (70, 272.6)], .8), "#fff2d0", .9)
c.mul(c.blur(c.ellipse(105, 276.5, 15, 2.6), .7), .5); c.solid(c.poly([(92, 270.6), (118, 268.6), (121, 273.4), (93, 276)]), [(0, "#a86a08"), (.5, "#f0b81e"), (1, "#fff3a0")], L, 1.8, bump=np.sin(c.X*2.4)*.25)
c.solid(c.stroke([(97, 271, 2.6), (103, 270.4, 3.2), (108, 270.8, 2.6), (116, 270.8, 1.6)]), [(0, "#3a1010"), (.6, "#2f5fa0"), (1, "#bcd8f0")], L, 1.6); c.solid(c.ellipse(94.6, 270.6, 1.7, 1.5), GS, L, 1.4); c.fill(c.stroke([(109, 270.8), (117, 271)], 1.3, False), "#e0a077")
# ---- boga basi, sag altta ----
BL = [(0, "#050308"), (.4, "#1c1420"), (.7, "#4a3a4c"), (.88, "#8f7c86"), (1, "#f0dcc8")]
bh = c.poly([(220, 226), (204, 228), (190, 236), (178, 244), (166, 253), (154, 259), (148, 266), (152, 273), (163, 276), (178, 274), (194, 276), (220, 284)], True); c.mul(c.blur(c.shift(bh, -3, 4), 2.4), .4)
hor = c.stroke([(186, 238, 7), (180, 226, 5.4), (168, 217, 3.6), (156, 216, 1.4)]); c.solid(hor, [(0, "#4a3626"), (.5, "#b99c74"), (.8, "#eedcb4"), (1, "#ffffff")], L, 2.6); c.fill(hor*np.clip((166-c.X)/9, 0, 1), "#2c1a18", .7)
c.solid(bh, BL, L, 13, bump=c.noise(2.6, 1.6)*1.3+c.bump(184, 246, 9, 6, 4)+c.bump(158, 262, 7, 6, 3)-c.bump(172, 268, 9, 3, 2))
c.solid(c.poly([(196, 236), (206, 226), (216, 224), (210, 236), (202, 242)], True), BL, L, 4)
c.fill(c.ellipse(182, 250, 3.6, 2.6, -20), "#0a0406"); c.fill(c.ellipse(182, 250.4, 2.4, 1.7, -20), "#b8761e"); c.fill(c.ellipse(182, 250.4, 1.1, 1.2), "#050204"); c.fill(c.ellipse(183, 249.6, .6, .5), "#ffffff")
c.fill(c.ellipse(152.5, 264, 1.5, 2, 20), "#020102"); c.fill(c.stroke([(151, 270, .6), (160, 270.6, 1.3), (170, 268.6, .6)]), "#c4202a", .9)
c.fill(c.stroke([(153, 271, 2.2), (150, 277, 1.8), (144, 280, 3.4)]), "#c4161c"); c.fill(c.stroke([(157, 272, .8), (156, 281, .7), (157, 286, 1.2)]), "#efe6dc", .75)
r = np.random.default_rng(8)            # renkli noktalar patlamasi
for i in range(74):
    x, y = r.uniform(186, 217), r.uniform(228, 286); q = r.uniform(1.1, 2.5); col = ["#e8362c", "#f7c52e", "#2f7fc0", "#3f9f5a", "#f3efe0", "#e8792a", "#7a3f98"][i % 7]
    if x > 190+abs(y-256)*.16: c.solid(c.ellipse(x, y, q, q), [(0, "#120810"), (.5, col), (.86, col), (1, "#ffffff")], (.3, -.3, .9), q)
# ---- denizci giysili cocuk, sol altta, cemberiyle ----
bx, by = 26, 280; NV = [(0, "#05091c"), (.45, "#1b2f62"), (.75, "#4066a4"), (1, "#c4d8ee")]; WH = SK["w"]
c.mul(c.blur(c.poly([(bx+8, by-1), (bx-26, by+4), (bx-26, by+8), (bx+8, by+3)]), 1), .45)
hoop = np.clip(1-abs(np.hypot((c.X-bx-20)/11.5, (c.Y-by+15)/15)-1)*11.5/1.0, 0, 1); c.fill(hoop, "#2a1208"); c.fill(hoop*(c.shift(hoop, .5, .5)), "#d99a4c", .9)
for s in (-1, 1): c.solid(c.stroke([(bx+s*3.4, by-16, 4.6), (bx+s*3.5, by-7, 3.8), (bx+s*3.5, by-2, 3.2)]), GS, L, 2); c.solid(c.stroke([(bx+s*3.5, by-6, 3.8), (bx+s*3.5, by-2, 3.6)]), WH, L, 1.6); c.solid(c.stroke([(bx+s*3.3, by, 3.8), (bx+s*5, by+.6, 3.2)]), BL, L, 1.6)
c.solid(c.poly([(bx-7.6, by-25), (bx+7.6, by-25), (bx+8.2, by-14), (bx+.8, by-13), (bx, by-17), (bx-.8, by-13), (bx-8.2, by-14)]), NV, L, 4, bump=c.noise(1.5, .8)*1.2)
c.solid(c.stroke([(bx+7, by-37, 4.8), (bx+11.5, by-30, 4.2), (bx+13, by-25, 3.4)]), WH, L, 2); c.solid(c.ellipse(bx+13.2, by-23.4, 1.9, 2), GS, L, 1.6); c.solid(c.stroke([(bx-7, by-37, 4.8), (bx-10, by-29, 4.2), (bx-9.4, by-23, 3.4)]), WH, L, 2)
c.solid(c.poly([(bx-7.6, by-39), (bx+7.6, by-39), (bx+8, by-24), (bx-8, by-24)], False), WH, L, 5, bump=c.noise(1.6, .9)*1.4)
c.solid(c.poly([(bx-7.8, by-40), (bx+7.8, by-40), (bx+7, by-31.6), (bx-7, by-31.6)]), NV, L, 2); c.fill(c.stroke([(bx-6.4, by-39), (bx-6, by-32.8), (bx+6, by-32.8), (bx+6.4, by-39)], .7, False), "#f4f0e4")
c.solid(c.stroke([(bx, by-41, 4), (bx, by-38, 4.4)]), GS, L, 2); c.solid(c.ellipse(bx+.4, by-46.4, 5.4, 6.2), GS, L, 4); c.solid(c.poly([(bx-5.6, by-44), (bx-5.8, by-49), (bx-2, by-53), (bx+4, by-52.6), (bx+6, by-48), (bx+4.8, by-43.6), (bx+2, by-41.6), (bx-3, by-41.6)], True), HRG, L, 4, bump=c.noise(1, .5)*1.2)
c.solid(c.ellipse(bx+.2, by-52, 7.6, 3), WH, L, 2.4); c.fill(c.stroke([(bx-6.4, by-50.2, 1.6), (bx, by-49.2, 1.8), (bx+6.6, by-50.4, 1.6)]), "#1b2f62")
c.save("toreador", colors=128)
