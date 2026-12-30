"""The Great Paranoiac (1936) uzerine: coldeki telasli insanlardan kurulan dev bir yuz; arkada kucuk ikinci bas ve cekilen tekne."""
import numpy as np
from kit import Canvas, SS, curve
from figure import Fig, folds, unit
W, H = 240, 244; c = Canvas(W, H, seed=9); rng = np.random.default_rng(12); HZ = 21; L3 = unit((.60, -.60, .53))

# ==== gok ve col ====
c.vgrad(0, HZ, [(0, "#7f97a0"), (.6, "#c4c8b8"), (1, "#eadfb8")]); n = c.noise(3, 20); c.fill(np.clip((n-.5)*4, 0, 1)*(c.Y < HZ-1), "#f3efe0", .8); c.fill(np.clip((.42-n)*4, 0, 1)*(c.Y < HZ-3), "#5f7684", .6)
c.vgrad(HZ, H, [(0, "#c0a065"), (.12, "#cfae6d"), (.4, "#d8b36a"), (.75, "#c4924b"), (1, "#8a5a2b")])
z = c.noise(6, 26)*4+c.noise(2, 9)*1.2; c.px *= (.80+.30*np.clip(c.light(z, L3)*1.1, 0, 1.4)*1)[..., None]**np.where(c.Y > HZ, 1, 0)[..., None]
hill = c.poly(list(curve([(-4, 20), (14, 14), (30, 17), (52, 20), (90, 20.5), (150, 19), (190, 20), (215, 16), (244, 18)]))+[(244, 23), (-4, 23)]); c.fill(hill, "#a08a62")
# soldaki karanlik vadi ve alttaki kizil kayalar
val = c.poly([(-6, 62), (18, 66), (40, 84), (50, 108), (52, 140), (58, 172), (74, 204), (70, 226), (40, 250), (-6, 250)], True); vz = c.noise(15, 6)*20+c.noise(4, 2.4)*2.6
c.fill(c.blur(val, 4), c.ramp(np.clip(c.light(vz, L3)*.8+.05, 0, 1), [(0, "#0e0c0e"), (.45, "#26201c"), (.8, "#574736"), (1, "#a08357")]), .95)
red = c.poly([(-6, 224), (24, 210), (52, 218), (76, 206), (104, 216), (132, 226), (158, 250), (-6, 250)], True); rz = c.noise(8, 9)*20+c.noise(2.4, 3)*4
c.fill(c.blur(red, .5), c.ramp(np.clip(c.light(rz, L3)*.95, 0, 1), [(0, "#1a0b08"), (.45, "#4e2314"), (.78, "#97502c"), (1, "#dba25f")]))
c.mul(np.clip((c.X-130)/110, 0, 1)*np.clip((c.Y-196)/46, 0, 1), .28)

# ==== buyuk basin topragi: acik renkli kum yuz; sol yani vadinin golgesine karisir ====
head = c.poly([(120, 60), (152, 62), (174, 76), (183, 102), (179, 128), (174, 150), (163, 170), (160, 188), (142, 206), (120, 212), (99, 208), (82, 192), (66, 164), (58, 133), (56, 104), (66, 78), (88, 64)], True)
c.fill(c.blur(c.shift(head, -16, 14), 9), "#2a1a10", .7)
g = c.bump; b = g(122, 90, 46, 19, 7)+g(82, 148, 16, 18, 7)+g(158, 148, 16, 18, 7)+g(120, 202, 18, 9, 6)-g(92, 119, 21, 11, 9)-g(148, 119, 21, 11, 9)-g(120, 189, 14, 3, 2.5)+g(120, 150, 11, 24, 7)-g(76, 172, 8, 18, 3)-g(164, 172, 8, 18, 3)-g(94, 172, 7, 16, 2.4)-g(146, 172, 7, 16, 2.4)+c.noise(4, 9)*2.4+c.noise(1.2, 3)*.5
keep = c.px.copy(); c.solid(head, [(0, "#2c1b10"), (.28, "#735030"), (.5, "#b48a52"), (.72, "#dfc083"), (.9, "#f6e4b2"), (1, "#fff6da")], L3, 30, bump=b)
soft = np.clip(c.blur(head, 1.4)*1.0, 0, 1); lost = np.clip((c.noise(3, 4)-.38)*3.2+(c.X-62)/26, 0, 1)*np.clip((c.noise(3, 5)-.40)*3+(208-c.Y)/16, 0, 1); a = (soft*c.blur(lost, 1.2))[..., None]; c.px = keep*(1-a)+c.px*a
c.mul(c.blur(c.poly([(50, 90), (80, 100), (92, 140), (92, 180), (110, 216), (60, 216)], True), 9), .50)
for x, s in ((92, 1), (148, -1)): c.fill(c.blur(c.ellipse(x, 118, 25, 14, s*4), 3), "#170d08", .95)
c.fill(c.blur(c.ellipse(119, 170, 17, 3.6), 1.8), "#23140b", .88); c.fill(c.blur(c.ellipse(120, 180, 33, 8.5), 3), "#3f2413", .85); c.fill(c.blur(c.ellipse(118, 196, 20, 3.2), 2.2), "#452b17", .7)
c.fill(c.blur(c.poly([(112, 116), (104, 140), (98, 160), (104, 168), (112, 150)], True), 2.5), "#3a2413", .55)

# ==== insanlar ====
SK = [(0, "#2a130b"), (.35, "#7a4526"), (.65, "#c98d58"), (1, "#ffdca4")]
PALE = [(0, "#1f1610"), (.3, "#6b563f"), (.58, "#b89d72"), (.82, "#e9d6a8"), (1, "#fff8e0")]
DARK = [(0, "#0b0806"), (.4, "#2e2017"), (.75, "#6b4c30"), (1, "#b98f5c")]
ROSE = [(0, "#240d08"), (.35, "#66331f"), (.65, "#a86544"), (.88, "#d8a074"), (1, "#f6d3a8")]
RED = [(0, "#3a0a06"), (.5, "#a82a18"), (1, "#f58a58")]; BLUE = [(0, "#0f1522"), (.5, "#3a4c60"), (1, "#8fa3ae")]; HAIR = [(0, "#070504"), (.6, "#2b1a10"), (1, "#7a5330")]
def fig(h):
    f = Fig(c, L3, 2); u = h/60; fo = lambda a: (lambda p: folds(p, 3.4*u, a*u, (0, 1, 0), 2.4))
    for n, s, a in (("skin", SK, 0), ("pale", PALE, .32), ("dark", DARK, .25), ("rose", ROSE, .3), ("red", RED, 0), ("blue", BLUE, .25), ("hair", HAIR, 0)): f.mat(n, s, fo(a) if a else None)
    return f
def man(hip, h, up, face, legs, arms, top="pale", low="pale", hat="hair", look=None, f=None, feet=True, draw=True):
    f = f or fig(h); hip = np.array(hip, float); up = unit(up); F = unit(np.array(face, float)-up*(np.array(face, float)@up)); R = np.cross(up, F); u = h/150
    f.group(3*u+1); nk = hip+up*h*.30; f.bone(hip, hip+up*h*.14, [8.5*u, 7.4*u], top, flat=(F, .8)); f.bone(hip+up*h*.12, nk-up*3*u, [8*u, 10.5*u, 8*u], top, flat=(F, .72)); f.bone(nk-up*4*u-R*12*u, nk-up*4*u+R*12*u, [5*u, 5.6*u, 5*u], top); f.bone(hip-R*5*u, hip+R*5*u, [8*u, 8*u], low)
    for i, l in enumerate(legs):
        kn, an = f.leg(hip+R*(6*u if i else -6*u), l[0], l[1], h, low, front=l[2] if len(l) > 2 else F)
        if feet: f.foot(an, l[3] if len(l) > 3 else F, h, "skin")
    for i, a in enumerate(arms):
        f.group(2*u+.5); e, w = f.arm(nk-up*4*u+R*(13*u if i else -13*u), a[0], a[1], h, top, "skin" if len(a) < 3 else a[2]); f.k = .6; f.bone(w, w+unit(a[1])*7*u, [2.4*u, 3*u, 2*u], "skin")
    f.group(1.5*u+.4); d = unit(look) if look is not None else unit(up+F*.25); hc = nk+d*10*u; f.bone(nk-up*3*u, hc, [4*u, 4*u], "skin"); f.ball(hc, (7*u, 8.6*u, 7.6*u), "skin")
    f.group(.5); f.ball(hc+d*2.6*u-F*2.0*u, (7.9*u, 7.6*u, 7.9*u), hat)
    if draw: f.draw(ao=.9)
    return f
def tiny(x, y, h, arms, lean=0., col="#d9c594", dark="#5b452c", step=.18):
    p = lambda q: [(x+a*h, y+b*h, max(w*h, .8)) for a, b, w in q]
    c.fill(c.stroke([(x, y, .16*h), (x-.9*h, y+.12*h, .1*h)], smooth=False), "#3b2716", .5)
    m = np.maximum.reduce([c.stroke(p([(-step, 0, .09), (lean*.4, -.47, .15)]), smooth=False), c.stroke(p([(step, 0, .09), (lean*.4, -.47, .15)]), smooth=False), c.stroke(p([(lean*.4, -.45, .2), (lean, -.78, .22)]), smooth=False), c.ellipse(x+lean*1.2*h, y-.93*h, .085*h+.2, .1*h+.2)]+[c.stroke(p([(lean, -.76, .09), (a, b, .07)]), smooth=False) for a, b in arms])
    c.fill(m, col); c.fill(m*np.clip(c.shift(1-m, .09*h, -.02*h), 0, 1), dark, .85)

# ---- arkada solda kucuk ikinci bas ----
hx, hy = 45, 50; m = c.poly([(hx-11, hy-14), (hx-3, hy-19), (hx+7, hy-17), (hx+13, hy-8), (hx+12, hy+3), (hx+6, hy+12), (hx-2, hy+13), (hx-9, hy+7), (hx-13, hy-4)], True)
c.fill(c.blur(c.shift(m, -7, 5), 2.5), "#4a3018", .6)
c.solid(m, [(0, "#3b2615"), (.35, "#99703f"), (.65, "#dcbc80"), (1, "#fff3d0")], L3, 8, bump=c.bump(hx, hy-1, 2.6, 6, 3)+c.bump(hx, hy-11, 9, 5, 2.4)-c.bump(hx-5.5, hy-4, 4, 2.4, 3)-c.bump(hx+6, hy-4, 4, 2.4, 3))
for s in (-1, 1): c.fill(c.ellipse(hx+.3+s*5.6, hy-4, 3.4, 1.6, s*6), "#1d110b", .92); tiny(hx+s*5.6, hy-1.8, 5, [(-.5*s, -.3), (.55*s, -.5)], .1*s)
c.fill(c.stroke([(hx-4, hy+7.4, .8), (hx, hy+6.6, 2), (hx+4.5, hy+7.2, .8)]), "#4a2414", .9); c.fill(c.ellipse(hx+.3, hy+3.2, 2.6, .9), "#2a170d", .85); c.fill(c.stroke([(hx-3, hy+9.2, .5), (hx+3, hy+9.2, .5)]), "#f5dfae", .8)
for i in range(26):
    a = np.pi*(1.02+.96*i/25)+rng.normal()*.04; r = rng.uniform(17, 26); x, y = hx+np.cos(a)*r*1.1, hy-3+np.sin(a)*r*.78+4
    tiny(x, y, rng.uniform(5.5, 8), [(rng.uniform(.25, .7), -rng.uniform(.5, 1.2)), (-rng.uniform(.25, .7), -rng.uniform(.5, 1.2))], rng.uniform(-.14, .14), ("#dcc898", "#6f5231", "#b99a66")[i%3])
# ---- arkada sagda tekne ve ceken insanlar ----
c.fill(c.blur(c.poly([(170, 50), (240, 47), (244, 56), (182, 57)]), 2), "#3a2413", .7)
bt = c.poly([(171, 34), (184, 38), (208, 39), (240, 34), (246, 34), (246, 49), (206, 51), (184, 48), (176, 43)], True); c.solid(bt, [(0, "#150b07"), (.45, "#4e2c18"), (.8, "#93613a"), (1, "#d2a066")], L3, 7)
for i in range(3): c.fill(c.stroke([(174+i*3, 38+i*3.4, .5), (205, 42+i*3, .7), (244, 37+i*3.6, .7)])*bt, "#1a0d07", .7)
c.fill(c.stroke([(171, 34, 1.4), (184, 38, 1.6), (208, 39, 1.6), (244, 34, 1.6)]), "#c79860", .9)
c.fill(c.stroke([(172, 36, .6), (158, 37, .6), (134, 40, .7)]), "#4a321c")
for x, y, h, l in ((160, 46, 15, -.30), (149, 47.5, 15, -.36), (138, 49, 14, -.32)): tiny(x, y, h, [(l-.30, -.66), (l+.30, -.62)], l, "#a27a48", "#2e1c10", .22)
tiny(208, 40, 19, [(.12, -.44), (-.22, -.42)], .03, "#7a5636", "#2a190f"); c.fill(c.stroke([(211, 10, .8), (206, 44, .9)], smooth=False), "#2a190f"); tiny(226, 57, 12, [(-.3, -.5), (.34, -.4)], .12)

# ==== sac: koyu toprak set, icinde saklanan insanlar ====
hair = c.poly([(58, 106), (54, 88), (62, 70), (80, 58), (102, 51), (128, 50), (154, 53), (174, 65), (187, 86), (184, 108), (178, 92), (166, 79), (146, 74), (120, 71), (96, 73), (76, 82), (66, 94)], True)
hair = np.clip((c.blur(hair, 3)+(c.noise(4, 5)-.5)*.8+(c.noise(1.4, 1.8)-.5)*.35-.5)*9+.5, 0, 1)*(c.blur(hair, 3) > .12); hz = c.noise(5, 3)*13+c.noise(10, 7)*14+c.noise(1.5, 1.2)*2; c.fill(c.blur(c.shift(hair, -4, 5), 2.4), "#2c1a0d", .55); c.solid(hair, [(0, "#0b0705"), (.4, "#2b1a0d"), (.72, "#5f3f20"), (1, "#c0935a")], L3, 6, bump=hz)
U, D_ = (0, -1, 0), (0, 1, 0)
man((68, 92, 6), 46, (.25, -.95, .1), (.9, .2, .5), [((.7, -.5, .5), (-.3, .95, 0)), ((.5, .2, .7), (-.5, .85, 0))], [((.6, .5, .5), (.4, -.8, .4)), ((.7, .4, .5), (.5, -.75, .3))], "dark", "dark", look=(.6, -.6, .3))
man((90, 78, 6), 48, (.55, -.8, .2), (.6, .3, .8), [((-.5, .5, .5), (.3, .9, 0)), ((.2, .5, .8), (-.6, .7, 0))], [((-.4, -.9, .2), (-.1, -1, .1)), ((.8, .1, .4), (.8, .5, .2))], "rose", "dark")
man((115, 68, 6), 46, (-.1, -1, .1), (.2, .1, 1), [((-.35, .7, .5), (.1, .95, -.1)), ((.4, .7, .5), (.0, .95, -.1))], [((-.9, .1, .3), (-.9, -.35, .1)), ((.95, .05, .2), (.95, .2, .1))], "blue", "dark", "red")
man((139, 74, 6), 46, (-.5, -.8, .3), (-.4, .3, .9), [((-.6, .4, .6), (.2, .9, 0)), ((.1, .6, .7), (-.2, .9, 0))], [((-.7, .5, .5), (.3, -.8, .5)), ((.3, .5, .8), (-.7, -.6, .3))], "pale", "pale")
man((159, 78, 8), 47, (.1, -.97, .2), (-.3, .2, .9), [((-.7, -.1, .7), (.1, .98, 0)), ((.5, .0, .8), (-.1, .98, 0))], [((-.5, .6, .6), (.6, -.7, .4)), ((.5, .6, .6), (-.6, -.7, .4))], "pale", "pale", look=(0, -.6, .7))
man((174, 95, 10), 47, (.0, -.97, .2), (.2, .2, .9), [((-.6, .0, .7), (.1, .98, 0)), ((.5, .1, .8), (-.1, .98, 0))], [((-.6, .5, .6), (.6, -.7, .4)), ((.5, .6, .6), (-.6, -.7, .4))], "pale", "pale", look=(-.1, -.5, .8))

# ==== kaslar: yuzukoyun surunen iki kisi ====
for s in (-1, 1):
    X = 120+s*18; man((X+s*18, 101, 7), 44, (-s*.96, .16, .1), (0, .4, .9), [((s*.98, .05, .15), (s*.9, .40, 0)), ((s*.98, .22, .1), (s*.85, .55, 0))], [((-s*.8, .5, .3), (-s*.55, .8, .1)), ((-s*.95, .1, .3), (-s*.9, .4, .1))], "dark", "dark", feet=False)
# ==== gozler: kollarina kapanmis iki adam; bas gozbebegi, sirt ve kollar goz kapagi ====
for s, x in ((-1, 92), (1, 148)):
    f = fig(54); f.group(3); y = 119
    f.bone((x-19, y+1, 0), (x+19, y+1, 0), [1.6, 3, 3.8, 3, 1.6], "dark", bow=(0, -10.5, 0)); f.bone((x-13, y+2, -3), (x+13, y+2, -3), [4, 6.6, 7.4, 6.6, 4], "pale")
    f.group(1.4); f.bone((x-19, y, 2), (x-12, y+8, 5), [2.2, 2.2], "pale"); f.bone((x-12, y+8, 5), (x+5, y+9.6, 7), [2.2, 2, 1.5], "skin"); f.bone((x+19, y, 2), (x+12, y+8.4, 3), [2.2, 2.2], "pale"); f.bone((x+12, y+8.4, 3), (x-4, y+8, 5), [2.2, 2, 1.5], "skin")
    f.group(.6); f.ball((x+1, y+1.6, 6), (6.6, 6.8, 4), "hair"); f.draw(ao=.9); c.fill(c.blur(c.stroke([(x-17, y-3.5, 1), (x, y-7, 3), (x+17, y-3.5, 1)]), .8), "#0d0705", .75)
    c.fill(c.ellipse(x+3.6, y-1, 1.4, 1), "#e8cc98", .85)
# ==== burun: sirti donuk, topuklarina oturmus kadin ====
f = fig(80); f.mat("pale", PALE, lambda p: folds(p, 5, .9, (0, 1, 0), 3.4)); f.group(5)
f.bone((120, 114, 6), (120, 134, 9), [6.4, 5.4, 5.0, 5.8], "pale"); f.bone((120, 134, 9), (120, 156, 13), [7, 9, 11.5, 12], "pale"); f.ball((110.5, 160, 11), (7.4, 6.6, 8), "pale"); f.ball((129.5, 160, 11), (7.4, 6.6, 8), "pale")
for s in (-1, 1): f.bone((120+s*5, 115, 6), (120+s*14, 108.5, 8), [4, 2.8, 2.5], "pale"); f.bone((120+s*14, 108.5, 8), (120+s*24, 111, 8), [2.4, 2, 1.7], "skin")
f.group(1); f.ball((120, 107, 9), (4.8, 4.4, 4.6), "dark")
for s in (-1, 1): f.group(1); f.bone((120+s*7, 165, 12), (120+s*11.5, 169, 12), [2.7, 2.2], "skin")
f.draw(ao=1)
for s in (-1, 1): c.fill(c.blur(c.ellipse(120+s*5.6, 166.6, 4, 1.8, s*-14), .6), "#160c07", .9)
# ==== agiz: sirt sirta uzanan ortulu kisiler ====
f = fig(60); f.mat("rose", ROSE, lambda p: folds(p, 4, .34, (1, .12, 0), 4))
for s in (-1, 1):
    f.group(3); f.bone((120+s*2, 179.5, 6), (120+s*12, 176.8, 7), [4.4, 5.2, 5], "rose"); f.bone((120+s*12, 176.8, 7), (120+s*31, 182, 3), [5, 4.2, 3, 2.2], "rose")
f.group(3); f.bone((94, 183.5, 3), (120, 188, 9), [2.4, 4.4, 6, 6.6], "rose"); f.bone((120, 188, 9), (145, 183.5, 3), [6.6, 6, 4.4, 2.4], "rose")
f.group(1); f.ball((90.5, 180, 4), (3.6, 3.3, 3.3), "skin"); f.ball((150, 180.6, 4), (3.6, 3.3, 3.3), "skin"); f.group(.5); f.ball((89.4, 178.8, 4.4), (3.5, 3.1, 3.4), "hair"); f.ball((151.2, 179.4, 4.4), (3.5, 3.1, 3.4), "hair")
f.group(1); f.bone((103, 178.6, 9), (112, 184, 12), [1.7, 1.4], "skin"); f.bone((139, 179, 9), (131, 184.6, 12), [1.7, 1.4], "skin"); f.draw(ao=1)
c.fill(c.stroke([(92, 183, .9), (107, 182, 2.4), (120, 183.8, 2.6), (133, 182, 2.4), (148, 183, .9)]), "#160a06", .85)
# ==== yanaklarin kenarinda ayakta duranlar ====
def standing(x, y, h, s, **k):
    c.fill(c.blur(c.stroke([(x, y, 5), (x-34, y+7, 4), (x-58, y+13, 2)], smooth=False), 1), "#2c1a0d", .62)
    man((x, y-h*.50, 12), h, (-s*.14, -1, .05), (s*.5, .1, .85), [((-.26, 1, .1), (-.06, 1, -.1), (0, 0, 1), (-.5, .15, .8)), ((.30, 1, .05), (.06, 1, -.15), (0, 0, 1), (.5, .15, .8))], [((s*.9, -.05, .3), (s*.97, .06, .1)), ((-s*.55, .7, .3), (-s*.7, -.2, .5))], **k)
standing(63, 186, 74, -1, top="pale", low="dark", look=(-.45, -.8, .3)); standing(180, 178, 74, 1, top="pale", low="pale", hat="red", look=(.4, -.85, .3))
# cenenin altinda oturan
man((121, 212, 14), 44, (-.35, -.85, .4), (-.6, .3, .7), [((-.8, -.2, .5), (.0, .98, .1)), ((-.4, .1, .8), (-.7, .7, 0))], [((-.6, .6, .5), (-.1, -.9, .3)), ((-.3, .8, .5), (-.7, -.5, .3))], "dark", "dark", look=(-.5, -.3, .7))
# basi hafifce egip cevirir: yuz tam karsidan bakmaz
from scipy.ndimage import map_coordinates
X, Y = c.X-120, c.Y-138; k = np.clip(1.55-np.hypot(X/92, Y/98), 0, 1); k = k*k*(3-2*k); a = np.radians(-9)*k
sx = 120+X*np.cos(a)-Y*np.sin(a)+9*np.exp(-(X/42)**2-((Y+2)/62)**2); sy = 138+X*np.sin(a)+Y*np.cos(a)
c.px = np.stack([map_coordinates(c.px[..., i], [sy*SS, sx*SS], order=1, mode="nearest") for i in range(3)], -1)
c.fill(np.ones_like(c.X), "#a5752f", .07); c.save("paranoiac", 124)
