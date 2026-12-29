"""View of Cadaques with Shadow of Mount Pani (1917) uzerine: aksam isigi, koy, kup kup beyaz evler, Pani daginin golgesi."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
W, H = 288, 222
c = Canvas(W, H, seed=17); X, Y = c.X, c.Y; rng = np.random.default_rng(4)
HZ = 70                                                     # ufuk

def dabs(m, n, ln, wd, ang, jit=.08, spread=.35, a=.85):
    """Firca vurusu: alttaki rengi alir, biraz kaydirir, kisa cizgi olarak yatirir."""
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im); src = np.clip(c.px, 0, 1)
    ys, xs = np.nonzero(m[::3, ::3] > .5); k = rng.integers(len(ys), size=n)
    for y, x in zip(ys[k]*3, xs[k]*3):
        t = (ang(x/SS, y/SS) if callable(ang) else ang)+rng.normal()*spread; l = ln*SS*rng.uniform(.6, 1.3)/2; w = max(int(wd*SS*rng.uniform(.7, 1.3)), 1)
        col = np.clip(src[y, x]*(1+rng.normal()*jit)+rng.normal(size=3)*jit*.32, 0, 1)*255; dx, dy = np.cos(t)*l, np.sin(t)*l
        d.line([x-dx, y-dy, x+dx, y+dy], fill=tuple(int(v) for v in col), width=w)
    c.fill(m, np.asarray(im, float)/255, a)

# ---- gok: gunesin karsisindaki ufuk, pembe ve altin ----
c.vgrad(0, HZ+2, [(0, "#7f9cc6"), (.28, "#a9adcf"), (.52, "#dcb6c6"), (.76, "#f3c6ac"), (1, "#f8dcae")])
for y, h, a in ((17, 4, .5), (30, 3, .6), (43, 2.6, .55)):
    b = np.clip((c.noise(3, 34)-.5)*4, 0, 1)*np.exp(-((Y-y)/h)**2); c.fill(b, "#fbd3b8", a); c.fill(c.shift(b, 2, 2.4), "#a898bd", a*.5)
sky = (Y < HZ).astype(float); dabs(sky, 3600, 9, 1.5, 0, .022, .12, .7)

# ---- deniz ----
sea = (Y >= HZ).astype(float)
c.vgrad(HZ, 150, [(0, "#b9b6cf"), (.06, "#8fa9cd"), (.3, "#5f8fc0"), (.7, "#3f74ab"), (1, "#33639a")])
c.fill(np.clip((c.noise(.7, 9)-.55)*5, 0, 1)*sea, "#f2c3b2", .5); c.fill(np.clip((c.noise(.8, 7)-.58)*5, 0, 1)*sea, "#2f5f97", .45)

# ---- burunlar: aksam gunesinde turuncu ve pembe ----
LAND = [(0, "#7d5580"), (.3, "#b56b78"), (.55, "#de8a63"), (.78, "#f2ae6e"), (1, "#fcd99a")]
def hill(top, base, haze, zs=1., hz="#e6bcb4", ref=6):
    p = curve(top); m = c.poly(list(p)+[(top[-1][0], base[-1][1])]+base[::-1]+[(top[0][0], base[0][1])])
    z = c.noise(15, 13)*32*zs+c.noise(5, 6)*7*zs+c.noise(1.6, 2.4)*1.2*zs
    c.fill(m, c.ramp(np.clip(c.light(z, (-.6, -.55, .6))*.82+.1, 0, 1), LAND)); c.fill(m, hz, haze)
    b = curve(base) if len(base) > 2 else np.array(base, float); yb = np.interp(X, b[:, 0], b[:, 1]); r = np.exp(-np.clip(Y-yb, 0, 99)/ref)*(Y > yb)*(X > b[0, 0])*(X < b[-1, 0])
    c.fill(r*(.35+.65*c.noise(.6, 10)), "#e9a183", .75); c.fill(((Y > yb-.7) & (Y < yb+.4) & (X > b[0, 0]) & (X < b[-1, 0])).astype(float), "#ffe3bd", .7)
    return m
far = hill([(150, 70), (166, 66), (184, 62), (202, 60), (222, 55), (246, 56), (268, 52), (290, 50)], [(150, 70.5), (220, 73), (290, 75)], .42, .7)
right = hill([(196, 88), (208, 82), (222, 76), (240, 70), (258, 69), (274, 63), (292, 60)], [(196, 88.6), (230, 92), (260, 97), (292, 101)], .12, 1.)
left = hill([(-4, 40), (14, 43), (34, 41), (54, 50), (74, 56), (92, 64), (108, 69), (122, 75), (131, 80)], [(-4, 104), (60, 96), (100, 86), (131, 80.6)], .14, 1.1)
dabs(np.maximum.reduce([far, right, left]), 5200, 4.4, 1.3, lambda x, y: .25 if x < 140 else -.2, .06, .5, .75)
dabs(sea*(1-np.maximum.reduce([far, right, left])), 5200, 7, 1., 0, .05, .1, .75)

# ---- kiyi ve kasabanin oturdugu yamac ----
sh = [(-4, 101), (22, 100), (44, 101), (62, 106), (76, 113), (96, 117), (116, 117), (134, 121), (150, 128), (170, 131), (186, 128), (204, 131), (226, 140), (252, 145), (292, 146)]
ps = curve(sh); shore = c.poly(list(ps)+[(292, 230), (-4, 230)])
ys = np.interp(X, ps[:, 0], ps[:, 1]); d = np.clip((Y-ys)/90, 0, 1)
z = c.noise(9, 14)*16+c.noise(3, 4)*4
GR = [(0, "#6b6a3a"), (.35, "#9a8d48"), (.6, "#c9a458"), (.85, "#eec878"), (1, "#fde2a0")]
c.fill(shore, c.ramp(np.clip(c.light(z, (-.4, -.75, .55))*.8+.1, 0, 1), GR))
c.fill(np.clip(1-abs(Y-ys-.6)/1.6, 0, 1)*shore, "#fbe2bb", .9)      # kum seridi
# teras duvarlari ve zeytinlikler
def terrace(d0):
    for i, (y0, sl, x0, x1) in enumerate(((151, .05, 120, 290), (159, -.05, -4, 150), (163, .10, 150, 290), (171, -.02, 30, 230), (180, .12, 120, 290), (184, -.10, -4, 120), (196, .05, 20, 290), (208, -.06, -4, 200))):
        x = np.linspace(x0, x1, 40); y = y0+sl*(x-x0)+2.2*np.sin(x*.06+i*2); d0.line([(a*SS, b*SS) for a, b in zip(x, y)], fill=255, width=int((1.2+i*.12)*SS))
t = c._draw(terrace)*shore; c.fill(c.shift(t, 0, 1.6), "#5f4a35", .75); c.fill(t, "#f3d2a4", 1.)
def olives(m, pts):
    """Uzak zeytin toplari: koyu alt, isikli ust."""
    for r, col, dx, dy in ((1., "#33502c", 0, 0), (.74, "#6c8a3e", -.18, -.2), (.4, "#bcc262", -.34, -.42)):
        c.fill(c._draw(lambda q: [q.ellipse([(x+dx*s-s*r)*SS, (y+dy*s-s*r*.78)*SS, (x+dx*s+s*r)*SS, (y+dy*s+s*r*.78)*SS], fill=255) for x, y, s in pts])*m, col)
g = [(rng.uniform(0, 288), rng.uniform(150, 214)) for _ in range(230)]
g = [(x, y, 1.6+(y-146)*.055*rng.uniform(.75, 1.25)) for x, y in g if y > np.interp(x, ps[:, 0], ps[:, 1])+16 and not (y < 156 and x < 170)]
olives(shore, sorted(g, key=lambda q: q[1]))
dabs(shore, 7000, 4.6, 1.5, lambda x, y: .06*np.sin(x*.05), .09, .55, .72)

# ---- evler: kup kup, beyaz kirec, kiremit damlar ----
def house(x, y, w, h, k, roof=True, tone=0.):
    """x,y sol alt kose; on yuz bize, yan yuz sagda; isik soldan arkamizdan."""
    s = w*k; q = lambda p, col, a=1.: c.fill(c.poly(p), col, a); wh = rgb("#fff0d2")*(1-tone)+rgb("#f0bf92")*tone
    q([(x, y), (x+w, y), (x+w, y-h), (x, y-h)], wh); q([(x+w, y), (x+w+s, y-s*.35), (x+w+s, y-h-s*.35), (x+w, y-h)], wh*np.array([.74, .68, .80]))
    r = w*.20 if roof else s*.35
    if roof: q([(x-.5, y-h), (x+w+.3, y-h), (x+w+s+.4, y-h-s*.35), (x+s*.8, y-h-r-s*.2)], "#c9694a"); q([(x-.5, y-h), (x+w+.3, y-h), (x+w+.3, y-h+.7), (x-.5, y-h+.7)], "#8c4a48", .8)
    else: q([(x, y-h), (x+w, y-h), (x+w+s, y-h-s*.35), (x+s, y-h-s*.35)], "#ffe9c4")
    n = max(int(w/3.6), 1); m = max(int(h/5), 1)
    for i in range(n):
        for j in range(m):
            if (i*7+j*3+int(x)) % 5: a, b = x+w*(i+.5)/n, y-h+h*(j+.45)/m; q([(a-.65, b-1), (a+.65, b-1), (a+.65, b+1.1), (a-.65, b+1.1)], "#5d5876", .9)
rows = [(110, 40, 74, .7), (115, 28, 96, .8), (120, 26, 116, .9), (125, 34, 146, 1.), (131, 40, 166, 1.08), (138, 50, 160, 1.18), (146, 66, 140, 1.28)]
for r, (y0, x0, x1, k) in enumerate(rows):
    x = x0+rng.uniform(0, 4)
    while x < x1:
        w, h = rng.uniform(5.5, 9)*k, rng.uniform(6, 10.5)*k; y = y0+(x-90)*.07+rng.uniform(-1.4, 1.4)
        if y > np.interp(x+w/2, ps[:, 0], ps[:, 1])+4: house(x, y, w, h, rng.uniform(.3, .5), rng.random() < .62, rng.uniform(0, .6)**1.6)
        x += w*rng.uniform(1.1, 1.65)
for x, y, w, h in ((196, 143, 8, 7), (208, 147, 7, 8), (232, 153, 9, 7.6), (18, 112, 6, 5), (6, 110, 5.6, 5.4)): house(x, y, w, h, .4)

# ---- Pani daginin golgesi: bizden dogup koye dogru ilerler ----
e = curve([(-4, 117), (30, 121), (58, 127), (84, 128), (108, 126), (130, 123), (150, 122), (170, 126), (190, 133), (214, 139), (244, 139), (270, 135), (292, 132)])
ed = np.interp(X, e[:, 0], e[:, 1])+(c.noise(2, 3)-.5)*3
S = np.clip((Y-ed)/2.4+.5, 0, 1); lum = c.px.mean(-1, keepdims=True)
cool = (c.px*.80+lum*.20)*np.array([.40, .54, .80])+np.array([.055, .075, .15]); c.fill(S, cool)
c.fill(np.exp(-((Y-ed+2)/2.2)**2)*(1-S)*np.maximum(shore, 0), "#ffcf86", .28)
c.mul(np.clip((Y-150)/80, 0, 1), np.array([.66, .70, .74]))

# ---- on plandaki agaclar ----
def leaves(blobs, n, ln, pal, L=(-.6, -.65, .5)):
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im); L = np.array(L)/np.linalg.norm(L); it = []
    for bx, by, rx, ry in blobs:
        for _ in range(int(n*rx*ry/60)):
            a, r = rng.uniform(0, 2*np.pi), rng.random()**.55; u, v = np.cos(a)*r, np.sin(a)*r; zz = np.sqrt(max(1-r*r, 0)); f = rng.random()
            it.append((f+zz*.4, bx+u*rx*1.06, by+v*ry*1.06, (u*L[0]+v*L[1]+zz*L[2])*.5+.42+rng.normal()*.10-(1-f)*.22))
    for _, x, y, v in sorted(it):
        t = rng.normal()*.6+.5; l = ln*SS*rng.uniform(.6, 1.2)/2; col = c.ramp(np.array(np.clip(v, 0, 1)), pal)*255; dx, dy = np.cos(t)*l, np.sin(t)*l
        dr.polygon([(x*SS-dx, y*SS-dy), (x*SS+dy*.42, y*SS-dx*.42), (x*SS+dx, y*SS+dy), (x*SS-dy*.42, y*SS+dx*.42)], fill=tuple(int(q) for q in col))
    c.px = np.asarray(im, float)/255
BK = [(0, "#17142a"), (.5, "#3b3148"), (.8, "#6d5868"), (1, "#a98a86")]; LL = (-.6, -.5, .6)
OL = [(0, "#141b30"), (.3, "#25364a"), (.6, "#456358"), (.85, "#7c9470"), (1, "#b5be8c")]
YG = [(0, "#143024"), (.3, "#24583a"), (.58, "#4b8c45"), (.82, "#92bf57"), (1, "#dce784")]
# sol altta yasli zeytinler
c.solid(np.maximum.reduce([c.stroke(p) for p in ([(24, 222, 8), (26, 210, 6), (22, 200, 5), (15, 190, 3)], [(26, 210, 5), (34, 200, 4), (41, 190, 2.6)])]), BK, LL, 3, bump=c.noise(2, 1)*2)
leaves([(10, 184, 15, 11), (24, 178, 14, 11), (40, 185, 14, 10), (30, 192, 13, 7), (4, 195, 10, 8)], 66, 3.4, OL)
c.solid(c.stroke([(76, 224, 5), (74, 214, 4), (78, 206, 3)]), BK, LL, 2); leaves([(70, 205, 11, 8), (82, 201, 11, 9), (90, 208, 9, 7)], 66, 3, OL)
# sagda ince govdeli genc yesil agac
c.solid(np.maximum.reduce([c.stroke(p) for p in ([(233, 224, 5), (232, 204, 4), (235, 184, 3.4), (233, 164, 2.8), (236, 144, 2), (235, 122, 1.2)], [(234, 176, 2.4), (243, 164, 1.8), (250, 152, 1)], [(233, 166, 2.2), (225, 154, 1.6), (219, 144, .9)], [(235, 150, 1.6), (243, 138, 1.2), (247, 130, .7)])]), BK, LL, 2.2)
leaves([(235, 118, 9, 12), (226, 133, 11, 11), (245, 131, 11, 11), (219, 147, 9, 9), (252, 149, 10, 9), (235, 145, 13, 9), (229, 158, 7, 5)], 60, 3.1, YG)
gr = (Y > 204).astype(float)*shore; dabs(gr, 1500, 6, 1.2, -1.35, .12, .3, .8)
c.mul(np.clip((np.hypot((X-140)/190, (Y-105)/150)-.72)*1.4, 0, 1), np.array([.70, .68, .76]))
c.save("cadaques", colors=160)
