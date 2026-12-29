"""A Couple with Their Heads Full of Clouds (1936) uzerine: bas ve omuz bicimli iki cerceve, icinde gok, ova ve ortulu masa."""
import numpy as np
from scipy.ndimage import distance_transform_edt
from kit import Canvas, SS, curve
c = Canvas(288, 212, seed=23); L = np.array([-.55, -.65, .55]); L /= np.linalg.norm(L); H = 124
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
# duvar
wall = c.ramp(c.X/288+c.Y/420, [(0, "#efe8d8"), (.6, "#ddd3bf"), (1.4, "#b3a68f")]); wall *= 1+((c.noise(.7)-.5)*.05)[..., None]

# ---- iki govde: kadin solda, adam sagda; ikisi de basini egmis ----
woman = [(10, 204), (10, 188), (12, 171), (18, 157), (29, 148), (43, 141), (54, 134), (58, 126), (55, 119), (46, 115), (41, 106), (42, 94), (47, 80), (52, 64), (62, 50), (77, 43), (92, 45), (104, 54), (111, 68), (115, 84), (118, 98), (114, 109), (104, 114), (96, 119), (94, 126), (98, 135), (109, 143), (119, 154), (125, 170), (127, 189), (127, 204)]
man = [(140, 204), (140, 184), (143, 162), (150, 144), (161, 130), (176, 121), (190, 114), (195, 106), (191, 100), (183, 95), (177, 86), (175, 75), (172, 63), (173, 49), (175, 36), (180, 22), (191, 12), (206, 7), (222, 9), (235, 18), (241, 31), (241, 44), (244, 50), (244, 59), (239, 66), (236, 76), (233, 86), (232, 97), (236, 106), (249, 113), (263, 123), (272, 139), (277, 160), (279, 184), (279, 204)]
def outline(p): return [p[0]]+[tuple(q) for q in curve(p[1:-1])]+[p[-1]]
sil = [c.poly(outline(p)) for p in (woman, man)]
d = [distance_transform_edt(m > .5)/SS for m in sil]
FR = 6.4; inn = [np.clip((q-FR)*SS+.5, 0, 1) for q in d]; IN = np.maximum(*inn)

# ---- resmin ici ----
c.vgrad(0, H, [(0, "#1d5596"), (.3, "#3c7ab4"), (.62, "#7fb0cf"), (.86, "#cfdccf"), (1, "#f1e4bd")])
fb = lambda k: c.noise(9*k, 13*k)*.5+c.noise(4.5*k, 6*k)*.33+c.noise(2*k, 2.4*k)*.13+c.noise(1*k)*.04
n = fb(1.0); n2 = fb(.8)
def cloud(parts, n, base):
    """parts: (x, y, rx, ry) kumeleri; tabani duz, ustu kabarik bulut."""
    f = np.full_like(c.X, -9.)
    for x, y, rx, ry in parts: f = np.maximum(f, 1-np.hypot((c.X-x)/rx, (c.Y-y)/ry))
    f = f+(n-.5)*1.5; f -= np.clip((c.Y-base)/5, 0, 3)
    a = sm((f-.02)/.16); z = np.sqrt(np.clip(f, 0, 1))*15+n*15
    v = np.clip(c.light(c.blur(z, .5), (-.6, -.7, .5))*.8+.22-(c.Y-(base-20))/75, 0, 1)
    c.fill(a, c.ramp(v, [(0, "#8497b4"), (.3, "#aebccd"), (.55, "#e2e2de"), (.8, "#fffaf0"), (1, "#ffffff")]), .97)
cloud([(68, 66, 13, 11), (82, 72, 18, 14), (60, 84, 16, 10), (92, 86, 15, 9), (40, 90, 9, 7)], n, 93)
cloud([(200, 33, 15, 13), (216, 40, 18, 14), (190, 50, 17, 11), (212, 55, 26, 10), (234, 54, 12, 8)], n2, 63)
cloud([(204, 87, 9, 5), (215, 89, 9, 5)], n, 93)
cloud([(168, 134, 10, 4), (247, 122, 14, 5), (230, 118, 9, 4)], n2, 123)
cloud([(38, 153, 1, 1), (84, 113, 12, 4)], n2, 116)
# uzak tepeler
for pts, a, b in (([(0, 119), (30, 116), (50, 119), (76, 121), (110, 118), (150, 119), (172, 114), (190, 118), (214, 121), (240, 118), (262, 115), (288, 118)], "#8fa3b0", "#c3b9a0"),):
    m = c.poly(list(curve(pts))+[(288, H+1), (0, H+1)]); c.fill(m, c.ramp(np.clip((c.Y-113)/11, 0, 1), [(0, a), (1, b)]))
# ova
c.vgrad(H, 212, [(0, "#e8d29a"), (.12, "#d9b675"), (.4, "#c0904f"), (1, "#8a5c30")]); c.px *= 1+((c.noise(.5, 6)-.5)*.22*(c.Y > H))[..., None]
# ovadaki taslar ve golgeleri
for x, y, r in ((30, 152, 1.6), (98, 140, 1.3), (106, 154, 2), (90, 130.5, .8), (46, 143, 1.1), (158, 143, 1.6), (262, 150, 1.8), (167, 133, .9)):
    c.mul(c.blur(c.ellipse(x+r*2.2, y+r*.7, r*2.6, r*.45), .25), .45); c.solid(c.ellipse(x, y, r*1.3, r), [(0, "#5a3f26"), (.6, "#c59c66"), (1, "#f8e4b4")], L, r)

# ---- ovada uc kucuk kisi: kasik kadin, hemsire, ufak adam ----
def cast(x, y, l): c.fill(c.blur(c.stroke([(x, y, 1.8), (x+l*.5, y+l*.12, 1.5), (x+l, y+l*.24, .7)]), .35), "#5b3a22", .65)
CR = [(0, "#76603f"), (.5, "#d5c196"), (1, "#fffbe2")]; WH = [(0, "#7c8290"), (.5, "#d2d3d2"), (1, "#ffffff")]; DK = [(0, "#100d12"), (.6, "#3a3440"), (1, "#8a8088")]
x, y = 194, 147; cast(x, y, 17)
c.solid(np.maximum(c.stroke([(x, y, 2.6), (x-.2, y-4, 1.5), (x+.1, y-9, 1.4), (x, y-12, 1.8)]), c.ellipse(x, y-15.5, 2.9, 4.4)), CR, L, 2, bump=-c.bump(x, y-15.5, 2, 3, 1.7))
x, y = 224, 142; cast(x+1, y, 14)
c.solid(c.poly([(x-4.4, y+.6), (x-4, y-4), (x-2.7, y-8.4), (x, y-9.4), (x+2.7, y-8.2), (x+4, y-4), (x+4.6, y+.6)], True), WH, L, 2.6)
c.solid(c.ellipse(x-.4, y-11.4, 1.8, 2.1), WH, L, 1.6); c.fill(c.stroke([(x-1.4, y-9.6), (x+1.1, y-9.6)], .7, False), "#b98d6a")
x, y = 250, 139; cast(x, y, 11)
c.solid(np.maximum.reduce([c.stroke([(x-.8, y, 1.1), (x-.4, y-4, 1.5)], smooth=False), c.stroke([(x+1, y, 1.1), (x+.4, y-4, 1.5)], smooth=False), c.stroke([(x, y-3.6, 2.7), (x, y-6.6, 2.7)], smooth=False)]), DK, L, 1.4); c.solid(c.ellipse(x, y-9, 1.15, 1.35), CR, L, 1)

# ---- ortulu masalar ----
LIN = [(0, "#5f6b84"), (.3, "#98a2b2"), (.55, "#d3d5d6"), (.8, "#f8f4ea"), (1, "#ffffff")]
def table(x0, x1, yb, yf, seed, lean):
    top = [(x0+13, yb), (x1-13, yb), (x1, yf), (x0, yf)]
    c.mul(c.blur(c.poly([(x1-13, yb+2), (x1+16, yb+14), (x1+26, 212), (x1-4, 212)]), 2.4), .5)
    t = c.poly(top); fw = np.clip((c.Y-yb)/(yf-yb), 0, 1)
    z = c.noise(3, 9)*1.2+(np.sin((c.X-x0)*.42+lean)*.10)*fw; v = np.clip(c.light(z, (-.6, -.5, .7))*.62+.38, 0, 1)
    c.fill(t, c.ramp(v, LIN))
    for u in (.33, .67): c.mul(c.stroke([(x0+13+(x1-x0-26)*u, yb), (x0+(x1-x0)*u, yf)], .5, False)*t, .86)   # katlanmis bezin izi
    c.mul(c.stroke([(x0+5, (yb+yf)/2+1), (x1-5, (yb+yf)/2+1)], .5, False)*t, .88)
    # onden dokulen kisim: asagi indikce acilan kivrimlar
    s = np.clip((c.Y-yf)/26, 0, 1); u = (c.X-(x0+x1)/2)/(1+.07*s)
    r = np.random.default_rng(seed); z = np.zeros_like(c.X)
    for cx in np.arange(x0+4, x1, 9.5):
        q = cx+r.uniform(-3, 3)-(x0+x1)/2; w = r.uniform(2, 3.8); z += r.uniform(1.6, 3.6)*np.exp(-((u-q-(q*.05+r.uniform(-2, 2))*s)/w)**2)*(.12+.88*sm(s*1.3))
    f = c.poly([(x0, yf), (x1, yf), (x1+4, 212), (x0-4, 212)])
    v = np.clip(c.light(z, (-.75, -.25, .6))*.80+.02-.10*s, 0, 1); c.fill(f, c.ramp(v, LIN))
    c.fill(c.blur(c.stroke([(x0, yf), (x1, yf)], 1.3, False), .3), "#ffffff", .75)
    c.fill(np.maximum(t, f), "#f2dfb6", .10)
table(26, 114, 157, 174, 5, .4)
table(153, 266, 150, 170, 12, 1.3)
def under(x, y, w, l):
    c.fill(c.blur(c.poly([(x-w, y-1), (x+w, y-2), (x+w+l, y+2.4), (x+w+l*.8, y+4.6), (x-w*.3, y+2.6)], True), .8), "#46506c", .62)

# bir kiloluk agirlik (ortada)
x, y = 210, 165; under(x, y, 7, 12)
ME = [(0, "#1c1408"), (.35, "#6e4f1c"), (.62, "#b98f3a"), (.85, "#f1d586"), (1, "#fffbe0")]
b = c.poly([(x-6.6, y-11), (x+6.6, y-11), (x+6.6, y), (x+3.5, y+1.7), (x, y+2.1), (x-3.5, y+1.7), (x-6.6, y)])
w = np.clip((c.X-x)/6.6, -1, 1); v = .10+.85*np.exp(-((w+.42)/.26)**2)+.22*np.exp(-((w-.75)/.18)**2)+.20*(1-abs(w)); c.fill(b, c.ramp(np.clip(v, 0, 1), ME))
c.solid(c.ellipse(x, y-11, 6.6, 1.9), ME, (-.3, -.3, .9), 2); c.fill(c.stroke([(x, y-11, 2.6), (x, y-14, 2.2)], smooth=False), "#8a6826"); c.solid(c.ellipse(x, y-16.2, 3.6, 2.6), ME, L, 2.4)
c.fill(c.blur(c.ellipse(x-1.2, y-17.2, 1, .6), .2), "#fffdf0")
for yy in (-8.6, -1.2): c.fill(c.stroke([(x-6.4, y+yy, .6), (x, y+yy+1.9, .6), (x+6.4, y+yy, .6)])*b, "#4a3310", .55)

# sutlu kahve bardagi (solda), icinde kasik
x, y = 178, 163; under(x, y, 5, 11)
g = c.poly([(x-6.6, y-20), (x+6.6, y-20), (x+4.8, y), (x+2.4, y+1.4), (x-2.4, y+1.4), (x-4.8, y)])
c.fill(g, "#dfe8ea", .42)
k = g*sm((c.Y-(y-16.2))*2); w = np.clip((c.X-x)/6, -1, 1)
c.fill(k, c.ramp(np.clip(.42-.5*w+.12*np.sin(w*16), 0, 1), [(0, "#6d4526"), (.5, "#b78354"), (1, "#eccb98")]))
c.fill(c.ellipse(x, y-16.2, 6.1, 1.5), "#d8ab78"); c.fill(c.stroke([(x-5.8, y-16.4), (x, y-15), (x+5.8, y-16.4)], .5), "#f7dfb4")
c.fill(c.stroke([(x+1, y-16.4, 1), (x+4.8, y-22, 1), (x+8.8, y-28, 1.4)], smooth=False), "#707a86"); c.fill(c.stroke([(x+.7, y-16.5, .5), (x+4.4, y-22.2, .5), (x+8.4, y-28.2, .7)], smooth=False), "#f4f8fa")
e = np.clip(c.ellipse(x, y-20, 6.6, 1.7)-c.ellipse(x, y-20, 6, 1.2), 0, 1); c.fill(e, "#ffffff", .9)
c.fill(c.stroke([(x-6.5, y-20), (x-4.8, y)], .6, False), "#f6fbfc", .85); c.fill(c.stroke([(x+6.5, y-20), (x+4.8, y)], .6, False), "#8d8a88", .8); c.fill(c.blur(c.stroke([(x-3.8, y-14, 1.1), (x-3, y-4, .9)], smooth=False), .2), "#fffaf0", .8)

# siyah uzum salkimi (sagda)
x, y = 240, 163; under(x+1, y+.5, 10, 10)
r = np.random.default_rng(8); gr = []
for i in range(46):
    t = r.random()**.8; gr.append((x-11+t*23, y-1.6-(9.5*np.sin(np.pi*(t*.8+.16)))*r.random()+1.6*t, r.uniform(1.7, 2.3)))
c.fill(c.stroke([(x+9, y-4, 1.1), (x+14, y-8, .9), (x+17, y-7, 1.1)]), "#6d5330")
gr.sort(key=lambda q: -q[1]+q[2]*.1); gr = gr[::-1]
for gx, gy, q in gr:
    c.solid(c.ellipse(gx, gy, q, q*1.02), [(0, "#07050d"), (.5, "#15101f"), (.8, "#352d4c"), (1, "#8a88ac")], L, q); c.fill(c.ellipse(gx-q*.32, gy-q*.4, q*.24, q*.22), "#eef2ff", .95)

# ---- cerceveler ----
inside = c.px.copy(); c.px = wall
for m in sil:
    c.mul(c.blur(c.shift(m, 4.5, 6), 2.6), .42); c.mul(c.blur(c.shift(m, 1.2, 1.6), .7), .55)
gn = c.noise(.6, 1.2)*.5
for m, q, i in zip(sil, d, inn):
    # profil: dis kabarik cubuk, oluk, ic ince cubuk
    z = 3.2*np.sqrt(np.clip(1-((q-2.3)/2.4)**2, 0, 1))+1.4*np.sqrt(np.clip(1-((q-5.5)/1.0)**2, 0, 1))+gn*.35
    v = np.clip(c.light(c.blur(z, .22), L)*.78+.16, 0, 1)
    c.fill(m, c.ramp(v, [(0, "#2b1808"), (.3, "#6f4617"), (.55, "#b07c30"), (.78, "#e6bf6c"), (1, "#fff3c2")]))
    c.fill(i, inside)
    c.mul(i*(1-np.clip(c.blur(c.shift(i, 1.8, 2.4), .9), 0, 1)), .5)
c.save("clouds")
