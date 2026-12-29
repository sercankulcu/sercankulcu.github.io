"""Rhinoceros Dressed in Lace (1956) uzerine: dantel zirhli tunc gergedan, tas kaide, sahil isigi."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 222, seed=5); L = np.array([.55, -.66, .52]); L /= np.linalg.norm(L)
BR = [(0, "#0b0d0c"), (.3, "#1d2421"), (.52, "#3a4238"), (.72, "#6b6a4a"), (.88, "#b39a5c"), (1, "#ffe9a8")]
DK = [(0, "#0a0e0d"), (.4, "#1c2723"), (.75, "#3b4a3f"), (1, "#6f7a5a")]
# gok, dag, cit, cim
c.vgrad(0, 160, [(0, "#2f74b4"), (.45, "#6ea9d2"), (.8, "#b9d6df"), (1, "#e6e6d2")])
cl = c.noise(3, 26)*np.clip((c.Y-18)/50, 0, 1)*(c.Y < 140); c.fill(np.clip((cl-.50)*3.2, 0, 1), "#fbf3e2", .55)
m = c.poly(list(curve([(-4, 132), (20, 122), (44, 108), (62, 98), (74, 101), (92, 113), (120, 122), (160, 128), (210, 124), (250, 131), (292, 134)]))+[(292, 165), (-4, 165)])
z = c.noise(8, 5)*16+c.noise(2.5, 2)*4; c.fill(m, c.ramp(np.clip(c.light(z, (.7, -.5, .5))*.6+.25, 0, 1), [(0, "#5d7f9a"), (1, "#b4c2bd")])); c.fill(m*np.clip((c.Y-108)/40, 0, 1), "#cfd9d2", .6)
hd = c.noise(3, 5); m = ((c.Y+hd*8) > 152).astype(float)*np.clip((c.Y-148)*2, 0, 1); c.fill(m, c.ramp(np.clip(c.light(c.noise(2.6, 3.4)*9, L), 0, 1), [(0, "#2c4d2e"), (.6, "#4b7040"), (1, "#8ea45c")]))
c.vgrad(164, 222, [(0, "#8fae4c"), (.3, "#6d9440"), (1, "#355a2a")]); c.px *= 1+((c.noise(.7, 1.1)-.5)*.45*(c.Y > 164))[..., None]
# kaide
A = [(30, 172), (250, 172), (262, 182), (20, 182)]
sh = c.poly([(20, 206), (262, 206), (244, 216), (-20, 216)]); c.mul(c.blur(sh, 2), .45)
st = 1+((c.noise(.5)-.5)*.14+(c.noise(8, 14)-.5)*.16)[..., None]
c.fill(c.poly(A), np.clip(c.ramp(c.X/288, [(0, "#d9cdb2"), (1, "#f6ecd2")])*st, 0, 1)); f = c.poly([(20, 182), (262, 182), (262, 207), (20, 207)])
c.fill(f, np.clip(c.ramp((c.Y-182)/25, [(0, "#c3b391"), (1, "#8f7f64")])*st, 0, 1)); c.fill(c.stroke([(20, 182.4), (262, 182.4)], .8, False), "#fff8e2", .9)
for x in (80, 141, 202): c.fill(c.stroke([(x, 183), (x, 207)], .5, False), "#6f614a", .7)
top = c.poly(A)
def shadow(m, a=.5): c.mul(c.blur(m, 1.2)*np.maximum(top, 0), 1-a)
shadow(c.poly([(34, 176), (180, 173), (216, 178), (190, 181.5), (24, 181.5)], True), .55)
# dantel: delikli ag dokusu, yukseklik olarak
def lace(cx, cy, p=6.4, h=1.0, a=20):
    a = np.radians(a); u = ((c.X-cx)*np.cos(a)+(c.Y-cy)*np.sin(a))/p; v = (-(c.X-cx)*np.sin(a)+(c.Y-cy)*np.cos(a))/p/.87
    r = np.round(v); du = u-r*.5; du = du-np.round(du); dv = (v-r)*.87; d = np.hypot(du, dv); th = np.arctan2(dv, du)
    pet = .27+.07*np.cos(5*th)
    return h*(np.exp(-((d-pet)/.09)**2)*1.1+np.exp(-(d/.10)**2)*.9), np.clip((pet-.09-d)/.05, 0, 1)*np.clip((d-.13)/.04, 0, 1)
def body(m, r=16, b=0, st=BR): c.solid(m, st, L, r, bump=b)
def plate(pts, trims, r=11, p=6.4, a=20, b=0, h=1.0):
    """Bir zirh parcasi: govdesi dantelli, kenarinda fisto."""
    global gc
    gc = np.mean(pts, 0); m = c.poly(pts, True); c.mul(c.blur(c.shift(m, -2.2, 2.4), 1.6), .45)
    for t in trims: frill(t, 5, 7.9, 1.6); frill(t, 1.9, 3.3, 0)
    zl, ho = lace(np.mean([q[0] for q in pts]), np.mean([q[1] for q in pts]), p, h, a); inn = np.clip(c.blur(m, 1.4)*2-1, 0, 1)
    c.solid(m, BR, L, r, bump=zl*inn+b); c.fill(ho*inn*m, "#101a16", .72); return m
gc = (0, 0)
def frill(path, r=3.5, gap=4.6, hole=1.25):
    q = curve(path, False, 30); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; n = max(2, int(s[-1]/gap)); t = np.linspace(0, s[-1], n+1)
    P = np.stack([np.interp(t, s, q[:, i]) for i in (0, 1)], 1); m = np.zeros_like(c.X)
    def fn(rr):
        def g(d):
            for x, y in P: d.ellipse([(x-rr)*SS, (y-rr)*SS, (x+rr)*SS, (y+rr)*SS], fill=255)
        return c._draw(g)
    m = fn(r); c.mul(c.blur(c.shift(m, -1.3, 1.6), .9), .5); c.solid(m, BR, L, 2.6 if hole else 1.8); 
    if hole:
        k = c._draw(lambda d: [d.ellipse([(x+dx-hole)*SS, (y+dy-hole)*SS, (x+dx+hole)*SS, (y+dy+hole)*SS], fill=255) for x, y in P for dx, dy in [((x-gc[0])/np.hypot(x-gc[0], y-gc[1])*2.6, (y-gc[1])/np.hypot(x-gc[0], y-gc[1])*2.6)]]); c.fill(k, "#070b09", .9)
def leg(pts, foot, st=BR, w=9.5):
    m = c.stroke(pts); x, y = foot; m = np.maximum(m, c.poly([(x-w, y-9), (x+w-1, y-9), (x+w+1.6, y-1), (x+w, y+1.2), (x-w, y+1.2), (x-w-1, y-1)], True))
    sc = np.sin(c.Y*2.0+1.2*np.sin(c.X*.5))*.22+c.noise(.9, 1.3)*1.1
    c.mul(c.blur(c.ellipse(x-3, y+1, w+6, 2.6), .8), .35); body(m, 9, sc, st)
    for i in (-1, 0, 1): t = c.ellipse(x+1+i*6, y-1.6, 3, 2.9); c.solid(t*(c.Y < y+1.2), st, L, 2.4)
    return m
# uzak bacaklar
leg([(188, 118, 24), (191, 140, 16), (191, 158, 15), (191, 166, 16)], (192, 172.4), DK, 8.6)
leg([(104, 118, 26), (106, 140, 17), (101, 156, 14), (103, 166, 15)], (105, 172.6), DK, 8.6)
# kuyruk
body(c.stroke([(56, 92, 5), (50, 104, 3.6), (48, 118, 2.8), (49, 127, 2.2)]), 3); body(c.stroke([(49, 125, 3), (47, 132, 4.4), (49, 138, 1)]), 2)
# govde
g = [(54, 100), (60, 84), (76, 74), (98, 73), (122, 77), (146, 74), (164, 68), (182, 71), (194, 84), (196, 108), (188, 128), (170, 138), (142, 145), (112, 144), (86, 138), (64, 126)]
gm = c.poly(g, True); body(gm, 34, c.noise(1.1, 1.6)*1.4+c.bump(125, 118, 40, 24, 8))
c.fill(gm*np.clip((c.Y-122)/26, 0, 1), "#0c1412", .6)
# yakin bacaklar
leg([(78, 112, 34), (74, 134, 25), (70, 150, 17), (72, 166, 18)], (73.5, 176), w=10.5); leg([(166, 112, 32), (163, 136, 22), (163, 154, 17), (163, 168, 18)], (164, 176.4), w=10.5)
# karin parcasi, sagri, omuz, boyun
plate([(96, 77), (120, 79), (146, 77), (152, 100), (150, 124), (142, 138), (116, 141), (96, 134), (92, 104)], [[(96, 134), (116, 141.5), (142, 138.5)]], 20, 7.4, 8, c.bump(122, 108, 26, 24, 5))
plate([(56, 101), (61, 85), (76, 75), (97, 74), (104, 88), (105, 108), (99, 126), (86, 137), (70, 136), (59, 124)], [[(100, 75), (106, 88), (107, 108), (101, 126), (88, 138.5), (70, 137.5), (59, 126)]], 18, 6.6, 28, c.bump(82, 102, 20, 22, 5))
plate([(143, 75), (164, 69), (180, 72), (188, 90), (186, 112), (178, 130), (162, 137), (148, 130), (141, 112), (139, 92)], [[(143, 76), (137, 92), (139, 112), (146.5, 131), (162, 139), (179, 132)]], 18, 6.6, -14, c.bump(164, 102, 17, 24, 5))
# bas
hd = [(180, 84), (192, 80), (203, 84), (211, 92), (220, 99), (230, 100), (239, 98), (245, 103), (246, 112), (242, 119), (246, 123), (241, 128), (229, 128), (219, 130), (209, 137), (196, 138), (184, 130), (178, 108)]
c.solid(c.poly([(196, 84), (194, 73), (200, 67), (205, 75), (204, 86)], True), DK, L, 3)
hm = c.poly(hd, True); c.mul(c.blur(c.shift(hm, -3, 3), 2), .5)
bb = c.noise(.9, 1.3)*1.1+c.bump(205, 126, 11, 9, 4)+c.bump(238, 110, 7, 8, 3)-c.bump(224, 111, 9, 5, 2.6, 15)+c.bump(210, 95, 8, 3.5, 2.6, 38)-c.bump(228, 121, 12, 1.6, 2)
body(hm, 17, bb)
for x in (189, 194, 199): c.fill(c.stroke([(x, 129, .3), (x+2.6, 118, .9), (x+1, 106, .3)]), "#0f1815", .55)
c.fill(c.stroke([(245, 121.4, .5), (234, 122.6, 1.2), (222, 121, .9), (217, 118, .3)]), "#0a100e", .85); c.fill(c.ellipse(240.5, 109, 1.8, 2.3, 30), "#0a100e", .9)
c.fill(c.blur(c.ellipse(212, 101.5, 4.6, 3.2, 25), .6), "#0c1412", .8); c.solid(c.ellipse(212.3, 101.7, 2.4, 1.9, 20), BR, L, 1.6); c.fill(c.ellipse(212.8, 101.9, 1.1, 1.1), "#050807"); c.fill(c.stroke([(207, 99, .5), (212, 98, 1.5), (217, 101.5, .5)]), "#a39c68", .8)
# boynuz: iri burun boynuzu, arkasinda kucuk tumsek
hn = c.poly([(228, 102), (230, 88), (232, 74), (231, 60), (226, 46), (237, 57), (244, 72), (248, 88), (247, 104), (237, 106)], True)
body(hn, 9, np.sin(c.Y*1.7+c.X*.35)*.16+c.noise(2, .5)*.8); body(c.ellipse(236.5, 102.5, 10.5, 3.6, 4), 3, c.noise(.8)*1.2); body(c.ellipse(220, 97.5, 4.4, 3.6, 25), 3)
# boyun firfiri: uc sira dantel yaka
for dx, r in ((7, 3.8), (2, 4.2)):
    gc = (150, 102); frill([(174+dx, 70+dx*.8), (184+dx, 82), (187+dx, 100), (184+dx, 118), (175+dx, 135)], r, 4.8)
plate([(168, 69), (177, 69), (185, 82), (188, 100), (185, 118), (176, 134), (171, 128), (177, 112), (178, 96), (174, 80)], [], 5, 5.4, 60, 0, .7)
# yakin kulak
em = c.poly([(188, 88), (182, 76), (184, 66), (191, 72), (196, 82), (194, 90)], True); c.mul(c.blur(c.shift(em, -1.5, 2), 1), .5); body(em, 4, -c.bump(188.5, 79, 3, 7, 3, -20))
# omuzdaki kucuk boynuz yerine deniz kestanesi
ux, uy = 158, 67
def spines(d):
    for i in range(46):
        a = np.pi*(-1.12+1.24*i/45); k = 10+2.6*np.sin(i*2.7); d.line([ux*SS, uy*SS, (ux+np.cos(a)*k)*SS, (uy+np.sin(a)*k)*SS], fill=255, width=3)
c.fill(c._draw(spines), "#1a231e"); c.solid(c.ellipse(ux, uy, 7, 6.2), BR, L, 6, bump=c.noise(.45)*2.2)
for i in range(11): a = np.pi*(-.95+.9*i/10); k = 9+1.6*np.sin(i*3.1); c.fill(c.stroke([(ux+np.cos(a)*3, uy+np.sin(a)*3, .9), (ux+np.cos(a)*k, uy+np.sin(a)*k, .4)], smooth=False), "#c9bd84" if i > 4 else "#6d775a", .85)
c.save("rhinolace")
