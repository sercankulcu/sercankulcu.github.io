"""Two Pieces of Bread Expressing the Sentiment of Love (1940) uzerine: bos sari ova, uc dilim ekmek, kirintilar, piyon, uzakta iki kisi."""
import numpy as np
from scipy.ndimage import distance_transform_edt
from kit import Canvas, SS, curve
c = Canvas(288, 230, seed=21); L = np.array([-.62, -.50, .60]); H = 38; R = np.random.default_rng(4)
# ---- bulutlu gok ----
w = (c.noise(4, 22)-.5)*14; c.fill(np.ones_like(c.X), c.ramp((c.Y+w)/H, [(0, "#6f7a70"), (.4, "#9aa08a"), (.75, "#cdc49a"), (1, "#ead9a2")]))
n = c.noise(3.4, 30); c.fill(np.clip((n-.52)*4, 0, 1)*(c.Y < H-3), "#ece2bf", .7); c.fill(np.clip((c.shift(n, 2, 2.4)-.60)*4, 0, 1)*(c.Y < H-5), "#59635e", .5)
# ---- ova: tuvalin dokusu gorunen duz sari toprak ----
G = (c.Y >= H).astype(float)
c.vgrad(H, 230, [(0, "#d8b66c"), (.10, "#cda255"), (.45, "#bb8a40"), (.8, "#a07031"), (1, "#7e5424")])
c.fill(c.blur(c.ellipse(70, 96, 130, 50), 22)*G, "#e8c67c", .42)
c.px *= 1+((c.noise(.45)-.5)*.13*G+(c.noise(8, 34)-.5)*.12*G+(np.sin(c.X*5.2)+np.sin(c.Y*5.2))*.006*G)[..., None]
# ---- uzak manzara: solda vadi ve koy, sagda yesil tepe ----
v = c.poly(list(curve([(-9, 34), (24, 32.5), (56, 35), (90, 34), (130, 36), (150, 37)]))+[(150, 41), (-9, 42)]); c.fill(c.blur(v, .5), "#8a9468", .9)
for i in range(13):
    x = 24+i*3.6+R.uniform(-1, 1); h = R.uniform(1.6, 3.4); c.fill(c.poly([(x, 37), (x, 37-h), (x+1.6, 36.2-h), (x+3.2, 37-h), (x+3.2, 37)]), ["#e6d3a0", "#cdb07a", "#b98f60"][i % 3]); c.fill(c.poly([(x+2, 37), (x+2, 37-h), (x+3.2, 37-h), (x+3.2, 37)]), "#7d6a4a", .7)
c.fill(c.poly([(46, 37), (46, 29.6), (47.5, 27.6), (49, 29.6), (49, 37)]), "#c9ab76"); c.fill(c.poly([(47.8, 37), (47.8, 28), (49, 29.6), (49, 37)]), "#7d6a4a")
hl = c.poly(list(curve([(136, 40), (156, 35), (172, 29), (188, 26), (202, 20), (216, 15.5), (232, 14), (246, 18), (262, 17), (278, 22), (299, 24)]))+[(299, 48), (240, 46), (190, 43), (136, 41)])
GR = [(0, "#232b1c"), (.35, "#46522e"), (.6, "#74793f"), (.82, "#aaa35a"), (1, "#dfcf8a")]
c.solid(hl, GR, L, 9, bump=c.noise(1.6)*3.2+c.noise(5)*7)
def leaves(d):
    for _ in range(420):
        x = R.uniform(150, 290); top = np.interp(x, [150, 172, 202, 232, 262, 290], [37, 30, 21, 15, 18, 24]); y = R.uniform(top, 44); r = R.uniform(.5, 1.2)
        d.ellipse([(x-r)*SS, (y-r*.8)*SS, (x+r)*SS, (y+r*.8)*SS], fill=255)
lv = c._draw(leaves); c.fill(c.shift(lv, .5, .6)*hl, "#1b2215", .6); c.fill(lv*hl, "#85894a", .55)
c.fill(c.blur(c.poly([(136, 40), (190, 42), (240, 45), (299, 47), (299, 51), (230, 49), (136, 42)]), .8), "#4a4426", .6)
# iki kisi
for x, y, h, sk in ((118, 53, 12, 0), (129, 54, 11, 1)):
    c.fill(c.blur(c.stroke([(x, y, 1.6), (x+14, y+2.6, 1.9), (x+27, y+5, 1.4)], smooth=False), .4), "#5a3a1c", .6)
    m = np.maximum(c.ellipse(x, y-h*.92, h*.085, h*.1), c.poly([(x-h*.09, y-h*.8), (x+h*.09, y-h*.8), (x+h*.16, y-h*.45), (x+h*(.24 if sk else .12), y), (x-h*(.24 if sk else .12), y), (x-h*.16, y-h*.45)])); c.fill(m, "#2c2418"); c.fill(c.shift(m, -.7, 0)*m, "#7a6238" if sk else "#5a4c34", .6)
# ---- ekmek dilimi ----
CR = [(0, "#1c0d06"), (.35, "#4e2810"), (.6, "#7f4a1e"), (.85, "#b77a38"), (1, "#e6b872")]
IN = [(0, "#4e2f15"), (.25, "#8c6030"), (.5, "#c0924f"), (.78, "#e6c280"), (1, "#fbe6b4")]
def cast(m, vx, vy, k, soft=1.6):
    s = np.maximum.reduce([c.shift(m, vx*t, vy*t) for t in np.linspace(.04, 1, 26)]); s = c.blur(s, soft)*G; c.px = c.px*(1-(s*k)[..., None]*(1-np.array([.34, .24, .20])))
def slab(pts, dx, dy, holes, seed, tone=1.0):
    rr = np.random.default_rng(seed); q = curve(pts, True); q = q+rr.normal(0, .22, q.shape); f = c.poly(q)
    back = np.maximum.reduce([c.shift(f, dx*t, dy*t) for t in np.linspace(0, 1, 14)])
    c.solid(back, CR, L, 5, bump=c.noise(1.4)*1.8+c.noise(4)*4)
    c.solid(f, CR, L, 2.4, bump=c.noise(.6)*.8); d = distance_transform_edt(f > .5)/SS; wob = (c.noise(1.6)-.5)*2.4; inn = np.clip((d+wob-2.6)*2, 0, 1)
    x0, y0 = q.min(0); x1, y1 = q.max(0)
    def fn(dr):
        for i in range(holes):
            x, y = rr.uniform(x0, x1), rr.uniform(y0, y1); r = .45+rr.random()**3.2*3.1; e = rr.uniform(.55, 1); dr.ellipse([(x-r)*SS, (y-r*e)*SS, (x+r)*SS, (y+r*e)*SS], fill=255)
    p = c._draw(fn); pit = c.blur(p, .3)
    c.solid(inn*f, IN, L, 5, bump=c.noise(.5)*.8+c.noise(1.8)*2+c.noise(7)*6-pit*1.5); c.fill(c.blur(p, .2)*inn*f, "#6e4218", .6)
    c.mul(f*np.clip(1-(d-1)/4, 0, 1)*inn, .8)
    if tone < 1: c.mul(back, tone)
    return back
def crumbs(lst):
    for x, y, r, s in lst:
        rr = np.random.default_rng(s); a = np.linspace(0, 2*np.pi, 8, endpoint=False); p = [(x+np.cos(t)*r*rr.uniform(.7, 1.15), y+np.sin(t)*r*rr.uniform(.5, .85)) for t in a]; m = c.poly(p, r > 1.5)
        cast(m, r*2.6, r*.55, .7, .4); c.solid(m, IN if s % 3 else CR, L, max(r*.8, .8), bump=c.noise(.5)*.7 if r > 2 else None)
far = [(R.uniform(56, 262), R.uniform(98, 126), R.uniform(.5, 1.3), int(R.integers(99))) for _ in range(12)]; crumbs(far)
# sol alt dilim: yerde yatik; ustune yaslanan ikinci dilim
low = [(30, 158), (44, 150), (66, 146), (90, 147), (112, 151), (124, 158), (122, 167), (108, 174), (84, 178), (58, 177), (38, 170)]
top = [(x+(168-y)*.10, y) for x, y in [(49, 164), (45, 146), (47, 124), (55, 106), (68, 95), (83, 91), (96, 95), (102, 106), (101, 122), (106, 138), (104, 154), (94, 163), (78, 168), (62, 169)]]
rgt = [(x-(174-y)*.16+6, y) for x, y in [(196, 168), (192, 150), (186, 134), (184, 116), (190, 102), (203, 94), (219, 95), (231, 104), (237, 119), (237, 137), (241, 153), (238, 166), (222, 173), (207, 174)]]
c.fill(c.blur(c.shift(c.poly(low, True), 5, 9), 2)*.8, "#3a2010", .75)
a = c.poly(low, True); cast(a, 20, 9, .8); slab(low, 1.5, 7, 150, 3)
u = c.poly(top, True); x = c.shift(u, 9, 4); c.mul(c.blur(x, 1.8)*np.maximum(a, c.shift(a, 1.5, 7)), .42); cast(c.shift(u, 6, 0), 46, 13, .72, 2); a2 = c.poly(low, True); slab(low, 1.5, 7, 150, 3); c.fill(c.blur(c.shift(u, 10, 5), 1.8)*np.maximum(a, c.shift(a, 1.5, 7)), "#5a3012", .66)
slab(top, 6.5, 1.8, 260, 8)
b = c.poly(rgt, True); cast(b, 52, 15, .75, 2); c.fill(c.blur(c.ellipse(216, 174, 26, 4), 1.6), "#3a2010", .7); slab(rgt, -6, 2.4, 260, 15)
# ---- piyon ----
PW = [(0, "#1c0e07"), (.32, "#5f3517"), (.58, "#a8702f"), (.8, "#dfae60"), (1, "#fff3cc")]
def pawn(x, y, k):
    pr = [(0, 10), (-2.6, 10.6), (-3.6, 9.2), (-4.6, 8.2), (-6, 7.6), (-8.2, 5.2), (-8.6, 3.8), (-6, 3), (-4.4, 1.6), (-3.6, 0)]
    prof = [(-10.5, 0), (-10.5, -3.4), (-8.4, -5), (-7.4, -7.6), (-4.6, -11), (-3.3, -17), (-3, -21.6), (-5.6, -22.6), (-5.6, -24.4), (-2.6, -25.4)]
    m = np.maximum(c.poly([(x+a*k, y+b*k) for a, b in prof]+[(x-a*k, y+b*k) for a, b in prof[::-1]]), c.ellipse(x, y-29.6*k, 5.6*k, 5.6*k)); m = np.maximum(m, c.ellipse(x, y, 10.5*k, 3.2*k))
    cast(m, 30*k, 8.4*k, .8, 1); c.fill(c.blur(c.ellipse(x+1.5, y+1.6, 11*k, 3.4*k), .8), "#3a2010", .7); c.solid(m, PW, L, 5.4*k, bump=c.noise(4, .5)*.5)
    for yy, ww in ((-3.6, 10), (-22.8, 5.2)): c.fill(c.stroke([(x-ww*k, y+yy*k, .4), (x, y+(yy+1.6)*k, .9), (x+ww*k, y+yy*k, .4)]), "#3c1f0d", .65)
    c.fill(c.blur(c.ellipse(x-2*k, y-31.6*k, 1.5*k, 1.3*k), .3), "#fffbe8", .9)
pawn(150, 160, 1.02)
near = [(136, 172, 2.6, 4), (142, 178, 1.5, 7), (128, 186, 3.4, 11), (166, 178, 3.1, 5), (173, 172, 1.3, 2), (178, 187, 1.8, 9), (110, 192, 1.6, 10), (94, 196, 2.7, 13), (152, 194, 1.2, 14), (196, 192, 3.3, 16), (206, 186, 1.4, 17), (232, 190, 2.4, 19), (246, 183, 1.3, 20), (66, 190, 1.5, 22), (44, 188, 2.8, 23), (30, 182, 1.2, 25), (160, 170, 1.1, 26), (133, 164, 1.2, 28), (258, 196, 1.6, 29), (170, 201, 1.4, 31), (118, 204, 1.2, 32), (75, 204, 1.2, 34)]
crumbs(near); crumbs([(R.uniform(24, 268), R.uniform(176, 208), R.uniform(.35, .8), int(R.integers(99))) for _ in range(34)])
c.mul(np.clip((c.Y-196)/60, 0, 1), .55); c.save("twobread")
