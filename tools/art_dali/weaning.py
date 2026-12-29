"""The Weaning of Furniture-Nutrition (1934) uzerine: sirti komodin biciminde oyulmus dadi, koltuk degnegi, komodin, sise, kayiklar."""
import numpy as np
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 212, seed=34); L = np.array([-.72, -.46, .52]); L /= np.linalg.norm(L)
VX, HZ = 144, 86  # kacis noktasi ve ufuk

# ---- gok ----
wave = (c.noise(7, 60)-.5)*10
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave)/HZ, [(0, "#4f7490"), (.35, "#7f9ba4"), (.6, "#bdbda6"), (.82, "#ecd097"), (1, "#f8d488")]))
cl = c.noise(2.4, 34); c.fill(np.clip((cl-.60)*3, 0, 1)*(c.Y < 70), "#f5e3bb", .45)

# ---- koyun karsi kiyisi: yumusak, tarasli tepeler ----
def hill(ridge, stops, haze, step):
    r = curve(ridge); m = c.poly(list(r)+[(ridge[-1][0], HZ+1), (ridge[0][0], HZ+1)])
    top = np.interp(c.X[0], r[:, 0], r[:, 1]); h = np.clip(c.Y-top, 0, 99); wob = (c.noise(7, 14)-.5)*13+(c.noise(2, 5)-.5)*2
    z = c.noise(11, 13)*20+c.noise(4, 6)*4
    u = ((h+wob)/step) % 1; ter = np.where(u < .30, -.13, .05)*np.clip((h-3)/6, 0, 1)
    v = np.clip(c.light(z, L)*.75+.20+ter, 0, 1); c.fill(m, c.ramp(v, stops)*(1-haze)+rgb("#d9c6a0")*haze); return m
hill([(-4, 70), (40, 66), (90, 72), (140, 63), (184, 60), (226, 67), (292, 60)], [(0, "#6b6f80"), (.6, "#a8967f"), (1, "#e0c698")], .38, 5)
hill([(-4, 44), (18, 42), (42, 51), (70, 62), (98, 73), (126, 84)], [(0, "#4a4640"), (.45, "#8f7850"), (.75, "#c5a467"), (1, "#f0d596")], .08, 4.4)
hill([(214, 86), (232, 78), (252, 67), (270, 58), (292, 54)], [(0, "#4a4648"), (.45, "#84704f"), (.75, "#b89861"), (1, "#e8cc92")], .14, 4.2)

# ---- koy: durgun su, tepelerin yansimasi ----
shore = curve([(-4, 111), (40, 113), (90, 119), (140, 116), (190, 118), (240, 114), (292, 118)])
sy = np.interp(c.X[0], shore[:, 0], shore[:, 1])[None, :]
water = ((c.Y >= HZ) & (c.Y < sy)).astype(float)
rip = c.noise(.5, 11)-.5
c.fill(water, c.ramp((c.Y-HZ)/32, [(0, "#cfc8a4"), (.2, "#9fb3ac"), (.6, "#7499a3"), (1, "#8fa9a4")]))
src = np.clip((HZ-1-(c.Y-HZ)*1.5+rip*4)*SS, 0, c.H-1).astype(int); ref = c.px[src, np.clip((c.X*SS+rip*10).astype(int), 0, c.W-1)]
c.fill(water*np.clip(1-(c.Y-HZ)/26, 0, 1), ref*.86, .72)
c.fill(water*np.clip((rip-.10)*4, 0, 1), "#efe6c4", .5)

# ---- kumsal ----
sand = (c.Y >= sy).astype(float)
g = 1+((c.noise(.8, 7)-.5)*.13+(c.noise(5, 30)-.5)*.20)[..., None]
c.fill(sand, np.clip(c.ramp((c.Y-112)/100, [(0, "#a98d60"), (.08, "#d2b47c"), (.35, "#c9a469"), (.7, "#ae8450"), (1, "#7d5936")])*g, 0, 1))
c.fill(sand*np.clip(1-(c.Y-sy)/2.4, 0, 1), "#7f6c50", .6); c.fill((abs(c.Y-sy) < .5).astype(float), "#f6ecc9", .8)

# ---- karaya cekilmis kayiklar ----
def boat(x, y, l, face, paint, band):
    T = lambda p: [(x+a*l*face, y+b*l) for a, b in p]
    c.fill(c.blur(c.poly(T([(-.4, -.02), (.4, -.02), (.4, .05), (-.4, .05)])+[]), .5), "#4c3625", .7)
    c.fill(c.blur(c.ellipse(x+l*.18, y+l*.03, l*.5, l*.055), .5), "#4c3625", .6)
    rim = [(-.50, -.23), (-.25, -.165), (0, -.15), (.25, -.18), (.52, -.29)]; far = [(.52, -.29), (.25, -.235), (0, -.21), (-.25, -.215), (-.50, -.23)]
    c.fill(c.poly(list(curve(T(rim)))+list(curve(T(far)))), "#4a3626")
    hull = c.poly(list(curve(T(rim)))+list(curve(T([(.52, -.29), (.44, -.10), (.28, .0), (0, .03), (-.28, .01), (-.44, -.08), (-.50, -.23)]))))
    c.solid(hull, paint, L, l*.12, bump=c.blur(hull, .3)*0)
    c.fill(c.stroke(T([(-.49, -.20), (-.25, -.135), (0, -.12), (.25, -.15), (.51, -.255)]), l*.045)*hull, band, .95)
    c.fill(c.stroke(T(rim), max(.7, l*.02)), "#f3e4bd", .9)
    for a in (-.22, .06, .28): c.fill(c.stroke(T([(a, -.158), (a+.02, -.215)]), l*.03, False), "#b08a5c", .9)
WH = [(0, "#5b5148"), (.5, "#b5a88f"), (1, "#fff3d2")]; GR = [(0, "#1f3030"), (.5, "#4f7468"), (1, "#c2cfa2")]; BR = [(0, "#38221a"), (.5, "#8b5a36"), (1, "#e6b479")]
boat(62, 115.5, 19, 1, BR, "#d9c89a"); boat(240, 118, 20, -1, WH, "#46727f"); boat(181, 129, 25, 1, WH, "#a8452f"); boat(111, 135, 44, -1, GR, "#e9dcb4"); boat(261, 138, 46, 1, WH, "#3c6b86")

back = c.px.copy()  # deliklerden gorunen manzara
def pierce(P, k, lit, floor):
    """P biciminde temiz bir delik; k derinlik. Ic duvarlar kenar yonune gore boyanir."""
    P = np.array(P, float); F = np.array([VX, HZ])+(P-[VX, HZ])*k; m = c.poly(P); far = c.poly(F)
    lay = np.zeros_like(c.px)+rgb(lit)
    old = c.px; c.px = lay
    for a, b, a2, b2 in zip(P, np.roll(P, -1, 0), F, np.roll(F, -1, 0)):
        c.fill(c.poly([a, b, b2, a2]), floor if abs(b[1]-a[1]) < abs(b[0]-a[0]) else lit)
    c.fill(c.blur(1-far, .1)*0, lit)
    lay, c.px = c.px, old
    c.fill(m, lay); c.fill(m*far, back)
    edge = np.clip(c.blur(m, .35)-m*.98, 0, 1); return m, edge
def shape(x0, x1, y0, y1, leg, w, o=3, t=3):
    return [(x0-o, y0), (x1+o, y0), (x1+o, y0+t), (x1, y0+t), (x1, y1), (x1-w, y1), (x1-w, y1-leg), (x0+w, y1-leg), (x0+w, y1), (x0, y1), (x0, y0+t), (x0-o, y0+t)]

# ---- golgeler: isik soldan, golge saga duser ----
def cast(pts, a, r=1.2): c.fill(c.blur(c.poly(pts, True), r)*sand, "#3b2630", a)
cast([(138, 180), (180, 172), (226, 166), (262, 172), (300, 182), (300, 199), (250, 201), (190, 198), (140, 194)], .62, 2)

# ---- dadi: sirti bize donuk, kumda oturur ----
CL = [(0, "#141826"), (.3, "#303e55"), (.55, "#586d82"), (.78, "#96a5a8"), (1, "#ece0c2")]
def fold(p, w, h): return c.blur(c.stroke(p, w), w*.42)*h
def arm(p, q):
    m = c.stroke(p); c.solid(m, CL, L, 9, bump=sum(fold(f, 2, 1.1) for f in q)+c.noise(4, 5)*1.6); return m
arm([(154, 92, 17), (145, 103, 19), (139, 117, 18), (137, 130, 16), (145, 141, 14), (156, 146, 12)], [[(134, 121), (141, 124), (149, 122)], [(132, 130), (139, 131), (147, 128)], [(138, 108), (146, 113)]])
arm([(210, 92, 17), (220, 103, 19), (226, 117, 18), (228, 130, 16), (220, 141, 14), (208, 146, 12)], [[(217, 122), (225, 125), (233, 121)], [(219, 129), (227, 132), (235, 129)], [(218, 112), (226, 108)]])
torso = c.poly([(171, 76), (163, 81), (152, 87), (149, 100), (151, 118), (151, 134), (146, 148), (139, 162), (140, 180), (182, 188), (226, 180), (226, 162), (218, 148), (213, 134), (213, 118), (215, 100), (212, 87), (201, 81), (193, 76)], True)
skirt = c.poly([(146, 150), (134, 162), (121, 174), (114, 184), (122, 191), (140, 192), (152, 196), (170, 194), (186, 197), (204, 194), (222, 196), (240, 191), (251, 189), (252, 181), (241, 172), (230, 162), (219, 150), (182, 146)], True)
folds = [([(150, 158), (138, 172), (126, 187)], 4.5, 5), ([(158, 164), (150, 178), (144, 192)], 4, 4), ([(170, 168), (167, 182), (161, 195)], 4.5, 4), ([(184, 168), (187, 182), (193, 196)], 4, 4), ([(198, 166), (207, 180), (214, 194)], 4.5, 4.5), ([(212, 160), (227, 174), (243, 187)], 5, 5)]
b = sum(fold(*f) for f in folds)
b += c.bump(163, 101, 9, 13, 3)+c.bump(202, 101, 9, 13, 3)-c.bump(182, 90, 5, 9, 1.8)+c.bump(163, 162, 19, 14, 3)+c.bump(201, 162, 19, 14, 2)
for f in ([(153, 128), (160, 134), (168, 135)], [(151, 121), (158, 126), (167, 126)], [(211, 126), (205, 132), (198, 134)], [(156, 88), (161, 97), (160, 108)], [(209, 89), (204, 98), (206, 109)], [(172, 82), (170, 88), (166, 92)]): b += fold(f, 2.2, 1.3)
c.mul(c.blur(c.shift(torso, 2, 1), 1.4)*np.maximum(c.stroke([(218, 95, 14), (228, 128, 16), (216, 142, 12)]), 0)*(1-torso), .5)
body = np.maximum(torso, skirt)
c.solid(body, CL, L, 17, bump=b+c.noise(5, 4)*1.5)
c.mul(body*np.clip((c.Y-182)/16, 0, 1), .55); c.fill(c.blur(c.shift(body, .5, 2), .8)*(1-body)*sand, "#2a1a20", .6)
# kusak: onlugun beli
belt = c.stroke([(149, 147, 3), (164, 152.8, 3.2), (182, 154.4, 3.2), (201, 152.8, 3.2), (216, 147, 3)])*body
c.mul(c.blur(c.shift(belt, .4, 1.6), .6)*body, .55); c.solid(belt, [(0, "#3f475a"), (.5, "#98a0a2"), (1, "#ece4cc")], L, 2.4)
# boyun, yaka, sac, topuz, kep
SK = [(0, "#5b3527"), (.45, "#b27c5b"), (.75, "#e3b48a"), (1, "#ffe6bd")]
nk = c.stroke([(179, 62, 15), (180.5, 72, 15), (182, 80, 18)])*(c.Y < 82); c.solid(nk, SK, L, 7)
col = c.poly([(170, 77), (163, 81), (160, 86), (170, 90), (181, 90.5), (182.5, 87), (184, 90.5), (195, 89.6), (204, 85), (201, 80.6), (195, 77), (189, 80.6), (182, 81.8), (175, 80.6)]); c.mul(c.blur(c.shift(col, .8, 1.6), .8)*body, .5)
c.solid(col, [(0, "#686b78"), (.5, "#c5c2b6"), (1, "#fffaea")], L, 3)
HR = [(0, "#1a1210"), (.45, "#4b382c"), (.75, "#8a6b4e"), (1, "#d3b083")]
hair = c.poly([(164.5, 48), (163.6, 57), (166, 65), (171, 70.5), (179, 72.5), (187, 70.5), (192.4, 65), (195, 57), (194.4, 48)], True)
c.mul(c.blur(c.shift(hair, 1, 2.4), 1)*nk, .5)
sweep = sum(fold([(179+dx, 52), (179+dx*.8, 62), (179+dx*.3, 69)], 1.6, .55) for dx in (-13, -9.5, -6, -2.5, 2.5, 6, 9.5, 13)); c.solid(hair, HR, L, 9, bump=sweep)
bun = c.ellipse(179.4, 69.6, 7.6, 5.6); c.mul(c.blur(c.shift(bun, .8, 1.6), .8)*np.maximum(hair, nk), .5)
c.solid(bun, HR, L, 5.5, bump=np.sin((c.Y-69+(c.X-179)**2*.03)*2.6)*.25)
cap = c.poly([(163.4, 55), (162.6, 47), (165, 38), (171, 31.5), (180, 29.6), (188.6, 32), (194.4, 39), (196.2, 47.6), (195, 55), (188, 59), (179, 60.4), (170, 59)], True)
c.mul(c.blur(c.shift(cap, .5, 1.8), .8)*np.maximum(hair, bun), .45)
pl = sum(fold([(179+dx*.4, 36), (179+dx*.85, 47), (179+dx, 58)], 1.7, .9) for dx in (-15, -10.5, -6.3, -2, 2.3, 6.6, 10.8, 15))
WHT = [(0, "#5f6678"), (.35, "#a3a6a8"), (.65, "#dcd7c6"), (1, "#fffbea")]
c.solid(cap, WHT, L, 13, bump=pl+c.noise(5, 5)*2)
hem = c.stroke([(162.4, 53, 1), (170, 56, 1), (179, 57, 1), (188, 56, 1), (196.4, 53, 1)])*cap; c.fill(c.blur(hem, .25), "#7d8290", .75)

# ---- sirttaki delik: komodinin bicimi ----
m, e = pierce(shape(165, 197, 96, 147, 7, 5, 3.4, 4.4), .925, "#8c9dab", "#5d7086")
c.fill(np.clip(c.shift(m, .7, .7)-m, 0, 1), "#dfe0d0", .55); c.fill(np.clip(c.shift(m, -.7, -.7)-m, 0, 1), "#1b2233", .55)

# ---- koltuk degnegi ----
WOOD = [(0, "#2c190e"), (.4, "#7b522d"), (.7, "#c6965a"), (1, "#fbe3ab")]
c.fill(c.blur(c.stroke([(238, 203, 2.6), (262, 205, 3), (290, 208, 3.4)], smooth=False), .6), "#3b2630", .6)
cr = np.maximum.reduce([c.stroke([(238, 203, 3), (217, 124, 4.2)], smooth=False), c.stroke([(217, 124, 4), (210, 114, 3.2), (204.5, 104, 3)]), c.stroke([(217, 124, 4), (217.5, 113, 3.2), (217, 101, 3)])])
bar = c.stroke([(201, 104.6, 4.4), (210.5, 101.4, 5), (220.5, 98.8, 4.4)])
c.mul(c.blur(c.shift(np.maximum(cr, bar), 3, 1.6), .7)*np.maximum(body, 0)*(1-m), .45)
c.solid(cr, WOOD, L, 2, bump=c.noise(4, .5)*.4); c.solid(bar, WOOD, L, 2.4)
c.solid(c.stroke([(215.2, 126.6), (219.6, 125.4)], 2, False), [(0, "#33241a"), (1, "#c9ab78")], L, 1)

# ---- komodin: govdesi acik renk ahsap, icinde kucuk masa ve sise boslugu ----
def box(P, k, front, side, top):
    P = np.array(P, float); F = np.array([VX, HZ])+(P-[VX, HZ])*k; n = 1+((c.noise(4, .7)-.5)*.22)[..., None]
    for i, (a, b, a2, b2) in enumerate(zip(P, np.roll(P, -1, 0), F, np.roll(F, -1, 0))):
        if i and b[1]-a[1] > .1: c.fill(c.poly([a, b, b2, a2]), side)  # yalniz saga bakan yanlar gorunur
    c.fill(c.poly([P[0], P[1], F[1], F[0]]), top)
    m = c.poly(P); c.fill(m, np.clip(front*n, 0, 1)); return m
FR = c.ramp((c.X-20)/62+(c.Y-122)/240, [(0, "#bd7a45"), (.5, "#965a30"), (1, "#673a1e")])
cast([(72, 184), (96, 182), (116, 185), (118, 193), (98, 196), (30, 195), (28, 190)], .62, 1.1)
nt = shape(25, 73, 122, 192, 12, 6, 3.5, 4)
# arka ayaklar
for x in (25, 67):
    q = np.array([(x, 178), (x+6, 178), (x+6, 192), (x, 192)], float); c.fill(c.poly(np.array([VX, HZ])+(q-[VX, HZ])*.89), "#4d3019")
f = box(nt, .89, FR, "#472412", "#dfa86a")
c.mul(c.blur(c.shift(c.poly([(21, 122), (77, 122), (77, 126), (21, 126)]), .5, 1.8), .5)*f*(c.Y > 126), .55)
c.fill(c.stroke([(21.5, 122.4), (76.5, 122.4)], .8, False), "#f7cf94", .9)
for q, col, a in (([(29, 176), (29, 130), (69, 130)], "#542d16", .8), ([(69, 130), (69, 176), (29, 176)], "#d99b60", .7)): c.fill(c.stroke(q, .8, False), col, a)
def flask(x, y, h, w):  # sise dis cizgisi, tabani y
    return [(x-w, y), (x-w, y-h*.52), (x-w*.8, y-h*.64), (x-w*.36, y-h*.72), (x-w*.36, y-h*.93), (x-w*.5, y-h*.94), (x-w*.5, y-h), (x+w*.5, y-h), (x+w*.5, y-h*.94), (x+w*.36, y-h*.93), (x+w*.36, y-h*.72), (x+w*.8, y-h*.64), (x+w, y-h*.52), (x+w, y)]
tb = shape(35.5, 62.5, 154, 175, 13, 5, 2, 4); fl = flask(49, 154, 22, 6)
back = back*.88+rgb("#fff0c4")*.12  # delikten gorunen kum biraz daha aydinlik
m, e = pierce(fl+tb[1:]+tb[:1], .965, "#3f2011", "#7c4826")
c.fill(np.clip(c.shift(m, .6, .6)-m, 0, 1)*f, "#f0b97c", .6); c.fill(np.clip(c.shift(m, -.6, -.6)-m, 0, 1)*f, "#4a2d16", .6)

# ---- kucuk masa ve sise ----
cast([(112, 199), (134, 197), (146, 200), (140, 205), (100, 205), (92, 202)], .6, .8)
st = shape(90, 114, 181, 203, 14, 3.4, 2, 2.6)
for x in (90, 110.6):
    q = np.array([(x, 189), (x+3.4, 189), (x+3.4, 203), (x, 203)], float); c.fill(c.poly(np.array([VX, HZ])+(q-[VX, HZ])*.93), "#4d3019")
FR2 = c.ramp((c.X-88)/30, [(0, "#bf7d47"), (1, "#7c4825")]); f = box(st, .93, FR2, "#472412", "#dfa86a")
c.mul(c.blur(c.shift(c.poly([(88, 181), (116, 181), (116, 183.6), (88, 183.6)]), 0, 1.4), .4)*f*(c.Y > 183.6), .55)
c.mul(c.blur(c.poly([(101, 178), (120, 177), (122, 180), (101, 181)]), .5)*c.poly([(88, 181), (116, 181), (119, 174.4), (92, 174.4)]), .5)
b = c.poly(flask(102, 179.6, 24, 5.6))
c.solid(b, [(0, "#0f2522"), (.4, "#2b5a4c"), (.7, "#6f9a7c"), (1, "#e4f0c8")], L, 5)
c.fill(c.blur(c.ellipse(104.4, 173, 1.8, 5.5), .7)*b, "#a8cf9a", .55); c.fill(c.stroke([(98.6, 177), (98.6, 168.5)], 1, False)*b, "#fffbe0", .85)
c.solid(c.poly([(100, 155), (104, 155), (103.6, 152.4), (100.4, 152.4)]), [(0, "#6d4425"), (1, "#e6bd84")], L, 1.4)
c.mul(np.clip((c.Y-196)/36, 0, 1), .6)
c.px = c.px*np.array([1.02, .985, .93])  # gec saatin sicak isigi
c.save("weaning")
