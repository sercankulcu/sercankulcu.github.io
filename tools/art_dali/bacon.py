"""Soft Self-Portrait with Grilled Bacon (1941) uzerine: bos, yumusak yuz maskesi, koltuk degnekleri, karincalar, pastirma, kaide."""
import numpy as np
from scipy.ndimage import map_coordinates, distance_transform_edt
from kit import Canvas, SS, curve
c = Canvas(288, 228, seed=5); L = np.array([-.62, -.58, .53]); L /= np.linalg.norm(L)

# ---- arka plan: koyu kahve, soldan sicak isik ----
g = np.exp(-((c.X-96)/150)**2-((c.Y-120)/105)**2)
c.fill(np.ones_like(c.X), c.ramp(np.clip(g+(c.noise(18, 40)-.5)*.10, 0, 1), [(0, "#1a0f0a"), (.35, "#3f2415"), (.7, "#7a4c26"), (1, "#a8713a")]))
F = 188
c.vgrad(F, 228, [(0, "#8a5a30"), (.3, "#6e4526"), (1, "#2c1a10")]); c.fill((c.Y > F)*np.clip((c.X-150)/150, 0, 1), "#1c110b", .6)
c.px *= 1+((c.noise(.7, 8)-.5)*.18*(c.Y > F))[..., None]
c.fill(c.blur(((c.Y > F-2) & (c.Y < F+2)).astype(float), 1.6), "#5c3a20", .5)

# ---- kaide: egik izdusum, sag yan yuz golgede ----
X0, Y0 = 128, 217
P = lambda x, y, z: (X0+x+z*.52, Y0-y-z*.30)
def box(x0, x1, y0, y1, z0, z1, k=1.):
    q = lambda *v: c.poly([P(*p) for p in v]); n = 1+((c.noise(1.1, 5)-.5)*.10+(c.noise(7, 9)-.5)*.16)[..., None]
    fr = q((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)); sd = q((x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)); tp = q((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1))
    v = (c.X-X0-x0)/(x1-x0)
    c.fill(sd, c.ramp(v*0+.5, [(0, "#4c3520"), (1, "#5f432a")])*n*k); c.fill(fr, np.clip(c.ramp(v, [(0, "#dcc391"), (.5, "#c2a472"), (1, "#957648")])*n*k, 0, 1))
    c.fill(tp, np.clip(c.ramp((c.X-X0-x0)/(x1-x0+25), [(0, "#fbeec4"), (.6, "#ebd5a0"), (1, "#c4a56e")])*n, 0, 1))
    c.fill(c.stroke([P(x0, y1, z0), P(x1, y1, z0)], .7, False), "#fff8d8", .8); c.fill(c.stroke([P(x1, y0, z0), P(x1, y1, z0)], .6, False), "#c9a873", .5)
    return fr, sd, tp
c.mul(c.blur(c.poly([P(-92, 0, 0), P(94, 0, -6), (292, 210), (292, 190), P(94, 0, 60)]), 2.5), .3); c.mul(c.blur(c.poly([P(-98, 0, -4), P(96, 0, -4), P(96, 0, 4), P(-98, 0, 4)]), 1.2), .4)
box(-94, 94, 0, 9, 0, 62)
def drop(x0, x1, y, z, d):   # ust cikintinin alta dusen golgesi
    c.mul(c.blur(c.poly([P(x0, y, z), P(x1, y, z), P(x1, y-d, z), P(x0, y-d, z)]), .7), .5)
c.mul(c.blur(c.poly([P(-80, 9, 5), P(84, 9, 5), P(100, 9, 40), P(84, 9, 56)]), .8), .55)
box(-82, 82, 9, 45, 8, 54); drop(-82, 82, 45, 8, 6)
# bos levha: yazi yok
a, b = P(-62, 15, 8), P(62, 34, 8); fr = c.poly([a, (b[0], a[1]), b, (a[0], b[1])]); c.fill(fr, "#a58553", .30)
c.fill(c.stroke([(a[0], a[1]), (a[0], b[1]), (b[0], b[1])], .7, False), "#6b4e2c", .8); c.fill(c.stroke([(a[0], a[1]), (b[0], a[1]), (b[0], b[1])], .7, False), "#fbeabc", .8)
box(-90, 90, 45, 55, 2, 60)
TOP = 55

# ---- koltuk degnegi ----
WOOD = [(0, "#3d2411"), (.4, "#8e6234"), (.7, "#d6ab6c"), (1, "#fff0c0")]
def crutch(a, b, w=1.5, h=6.5, k=1.):
    """a: ayak, b: catalin tepesi; ustte enine minder."""
    a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.hypot(*(b-a)); n = np.array([-d[1], d[0]]); n = n if n[0] > 0 else -n; j = b-d*h*2.1
    s = lambda pts: c.stroke([tuple(p)+(q,) for p, q in pts])
    m = np.maximum.reduce([s([(a, w*.9), ((a+j)/2+n*.5, w*1.05), (j, w*1.35)])]+[s([(j, w*1.1), (j+d*h*.9+n*t*h*.62, w*.9), (b+n*t*h*.72, w*.8)]) for t in (-1, 1)])
    bar = s([(b-n*h*1.05-d*.5, w*1.3), (b, w*1.75), (b+n*h*1.05-d*.5, w*1.3)]); tie = s([(j-n*w*.75, w*.7), (j+n*w*.75, w*.7)])
    return m, bar, tie
def put(cr, sh=None, on=None, a=.5):
    m, bar, tie = cr; al = np.maximum(m, bar)
    if sh: c.mul(c.blur(c.shift(al, *sh), .6)*(1 if on is None else on)*a, .2)
    c.solid(m, WOOD, L, 1.5); c.fill(tie, "#4a2c16"); c.solid(bar, [(0, "#54301a"), (.5, "#b98a52"), (1, "#fff2cc")], L, 1.8)
def foot(x, y, r=2.2): c.mul(c.blur(c.poly([(x-1, y-1), (x+20, y+1.5), (x+20, y+3), (x-1, y+1.4)]), .6)*np.clip(1-(c.X-x)/20, 0, 1), .3)

# ---- maske: duz uzayda yukseklik, sonra egilip sarkitilir ----
out = [(91, 58), (92, 45), (98, 37), (107, 41), (119, 48), (134, 51), (150, 49), (166, 43), (181, 34), (191, 31), (197, 38), (196, 52), (191, 66), (190, 82), (195, 94), (203, 101), (202, 110), (194, 120), (190, 134), (193, 150), (197, 164), (194, 175), (187, 174), (181, 162), (174, 157), (168, 163), (166, 176), (160, 181), (155, 173), (151, 167), (146, 174), (144, 190), (142, 207), (134, 215), (125, 208), (122, 192), (118, 176), (111, 164), (105, 170), (99, 167), (99, 155), (100, 142), (95, 126), (84, 115), (80, 105), (87, 97), (94, 86), (95, 72)]
fl = c.poly(out, True); d = distance_transform_edt(fl > .5)/SS; t = np.clip(d/7, 0, 1); z = np.sqrt(1-(1-t)**2)*5.5
B = c.bump
fold = lambda pts, h, r: h*c.blur(c.stroke(pts), r)
z += B(145, 96, 36, 48, 15)
# alin: iki uctan asilmis kumas gibi sarkan kivrimlar
z += fold([(97, 44, 2), (112, 55, 3.4), (137, 61, 4), (163, 56, 3.4), (189, 40, 2)], 8, 1.7)+fold([(96, 53, 2), (114, 65, 3), (138, 70, 3.4), (166, 65, 3), (191, 50, 2)], 6.5, 1.8)
z += fold([(105, 80, 2), (111, 74, 4), (122, 73, 5), (133, 79, 3)], 6, 2)+fold([(157, 79, 3), (168, 72, 5), (180, 73, 4), (187, 79, 2)], 6, 2)   # kaslar
z -= B(120, 90, 14, 11, 7)+B(171, 89, 14, 11, 7)                                # goz cukurlari
z += fold([(105, 100, 2), (113, 108, 4), (125, 107, 4), (134, 98, 2)], 6, 1.7)+fold([(157, 98, 2), (166, 107, 4), (179, 107, 4), (188, 98, 2)], 6, 1.7)   # sarkik goz altlari
z += fold([(101, 108, 2), (108, 118, 3), (120, 118, 3), (128, 111, 1.6)], 3.6, 1.7)
z += B(145, 92, 7, 20, 7)+B(146, 114, 10, 10, 12)+B(135.5, 118, 4.5, 4, 4)+B(156, 118, 4.5, 4, 4)
z += B(104, 124, 11, 17, 6)+B(189, 118, 10, 17, 6)
z += B(146, 137, 15, 3.4, 5)+B(147, 147.5, 12, 4.6, 7.5)-B(146.5, 142, 17, 1.2, 4)-B(147, 155, 12, 2.4, 3)
z += B(147, 163, 12, 6, 5)
z += fold([(121, 150, 2), (128, 172, 4), (133, 206, 5)], 6, 1.8)+fold([(141, 166, 2), (139, 186, 3.4), (137, 206, 3)], 3.5, 1.4)+fold([(172, 138, 2), (182, 150, 4), (191, 170, 4)], 5.5, 1.7)+fold([(160, 158, 3), (161, 176, 3.6)], 4, 1.5)+fold([(108, 138, 2), (105, 152, 3.4), (102, 165, 3)], 4.5, 1.6)
eye = np.maximum(c.poly([(105, 98), (109, 90), (117, 84), (127, 84), (134, 90), (131, 97), (123, 100), (114, 103), (107, 104)], True), c.poly([(156, 91), (163, 84.5), (173, 83.5), (182, 89), (187, 97), (186, 104), (179, 103), (169, 100), (160, 98)], True))
line = c.stroke([(128, 145, .4), (137, 142.2, 1), (146, 141.4, 1.1), (155, 142.4, 1), (166, 146, .4)])
nos = np.maximum(c.ellipse(140, 122.5, 2.6, 1.5, 14), c.ellipse(152, 122.5, 2.6, 1.5, -14))
brow = np.maximum(c.stroke([(103, 81, .5), (110, 73.5, 1.5), (121, 71, 1.8), (133, 75, .7)]), c.stroke([(157, 75, .7), (169, 70, 1.8), (181, 73, 1.5), (189, 81, .5)]))
mus = np.maximum(c.stroke([(145.4, 127.5, 1.7), (138, 130, 1.9), (129, 129.6, 1.5), (122.5, 125.5, 1.15), (119.6, 119, .9), (119.4, 112.5, .65), (118, 108, .45)]), c.stroke([(147, 127.5, 1.7), (155, 130, 1.9), (164, 129.2, 1.5), (170.5, 125, 1.15), (173.4, 118.5, .9), (173.6, 112, .65), (175, 107.6, .45)]))
A = np.radians(-11); K = 1.0; CX, CY = 120, 104      # egim, olcek, merkez
yy = c.Y-CY; xx = c.X-CX-7*np.sin(yy/42)-.0012*yy*abs(yy)
u = (xx*np.cos(A)+yy*np.sin(A))/K+145; v = (-xx*np.sin(A)+yy*np.cos(A))/K+110+.0032*np.clip(xx, 0, 99)**2-.002*np.clip(-xx, 0, 99)**2
W = lambda m, o=1: map_coordinates(m, [v*SS, u*SS], order=o, cval=0)
def at(p):   # duz uzaydan ekrana (en yakin nokta)
    e = (u-p[0])**2+(v-p[1])**2; i = np.unravel_index(e.argmin(), e.shape); return i[1]/SS, i[0]/SS
M, Z, E, LN, NO, BR, MU = W(fl), W(c.blur(z, .5)), W(eye), W(line), W(nos), W(brow), W(mus)
SKIN = [(0, "#2e1708"), (.25, "#6e3f18"), (.5, "#b97a34"), (.72, "#e6b160"), (.88, "#fbdc98"), (1, "#fff6d2")]

# arkadaki degnekler: yerden ve kaideden
def prop(base, p, **k):
    x, y = at(p); return crutch(base, (x, y), **k)
foot(22, 211); put(prop((22, 212), (84, 110), w=1.8, h=7.5))
foot(250, 204); put(prop((250, 205), (200, 106), w=1.8, h=7.5))
q = P(70, TOP, 44); foot(*q); put(prop(q, (194, 44), w=1.6, h=7.5))
q = P(-66, TOP, 40); foot(*q); put(prop(q, (96, 52), w=1.5, h=6.5))
# maskenin kaideye golgesi
slab = c.poly([P(-90, TOP, 2), P(90, TOP, 2), P(90, TOP, 60), P(-90, TOP, 60)]); front = c.poly([P(-90, 45, 2), P(90, 45, 2), P(90, TOP, 2), P(-90, TOP, 2)])
low = c.poly([P(-82, 9, 8), P(82, 9, 8), P(82, 45, 8), P(-82, 45, 8)])
c.mul(c.blur(c.shift(M, 12, 4), 2)*slab*.75, .25); c.mul(c.blur(c.shift(M, 3, 2), 1)*front*.7, .25); c.mul(c.blur(c.shift(M, 8, 6), 1.8)*low*.7, .25)
# maske
l = np.clip(c.light(Z, L), -1, 1); val = np.clip((l*.5+.5-.18)/.82, 0, 1)
c.fill(M, c.ramp(val, SKIN))
hv = L+np.array([0, 0, 1]); sp = np.clip(c.light(Z, hv), 0, 1)**46; c.fill(M*sp, "#fffbe8", .5)
c.fill(M*np.clip((c.X-CX-20)/60, 0, 1), "#5a2a12", .28)
c.fill(M*c.blur(LN, 1.6), "#a5452a", .5); c.fill(M*W(c.blur(c.ellipse(147, 142, 15, 7.5), 1.4)), "#b4502e", .38); c.fill(LN*M, "#30120a", .95)
c.fill(NO*M, "#2a1108", .9)
c.fill(c.blur(BR, .3)*M, "#3a1808", .9)
# goz bosluklari: arkasi gorunen ince kabuk
c.fill(E, c.ramp(np.clip(W((c.Y-84)/19), 0, 1), [(0, "#120805"), (.6, "#2a150c"), (1, "#5b341b")])); ed = np.clip(c.shift(E, 0, .01)-c.shift(E, -.6, -1.1), 0, 1)
c.fill(ed, "#ffe3a4", .8); c.fill(np.clip(E-c.shift(E, .8, 1.4), 0, 1), "#080302", .9)
# biyik
c.mul(c.blur(c.shift(MU, 1.6, 2.2), .5)*M*.7, .35); c.fill(np.clip(MU*1.2, 0, 1), "#0f0807"); c.fill(np.clip(MU-c.shift(MU, .5, .6), 0, 1), "#7d5a48", .6)

# ---- karincalar ----
def ants(d):
    r = np.random.default_rng(9); E2 = lambda x, y, w: d.ellipse([(x-w)*SS, (y-w)*SS, (x+w)*SS, (y+w)*SS], fill=255)
    for px, py, h in ((95, 104, .4), (90, 113, 2.9), (113, 119, 1.2), (128, 104, -.5), (125, 113, 2.2), (113, 135, 1.9), (108, 153, 5.4), (193, 108, 2.0), (168, 109, .3), (194, 119, 1.3), (121, 157, 2.0), (130, 172, 1.4), (190, 143, 1.0)):
        x, y = at((px, py)); h += r.normal()*.15; f, n = np.array([np.cos(h), np.sin(h)]), np.array([-np.sin(h), np.cos(h)]); p = np.array([x, y])
        for k, w in ((-2.7, 1.35), (-1.9, 1.15), (0, .72), (1.9, 1.0)): E2(*(p+f*k), w)
        for sgn in (-1, 1):
            for a, e in ((-.5, -1.7), (0, .1), (.5, 1.7)):
                q = [p+f*a, p+f*(a+e*.5)+n*sgn*1.5, p+f*(a+e)+n*sgn*2.7]; d.line([tuple(v*SS) for v in q], fill=235, width=2)
            d.line([tuple((p+f*2.4)*SS), tuple((p+f*4+n*sgn*1.1)*SS)], fill=200, width=2)
c.fill(c._draw(ants), "#120604")

# ---- ondeki degnekler: burun ucu, dudak, cene ----
q = P(-46, TOP, 8); foot(*q); put(prop(q, (108, 109), w=1.25, h=5), (3, 2.2), M, .7)
q = P(36, TOP, 9); foot(*q); put(prop(q, (185, 109), w=1.25, h=5), (3, 2.2), M, .7)

# ---- pastirma dilimi: dalgali serit ----
n = 260; s = np.linspace(0, 1, n); bx = 158+s*58+2*np.sin(s*9); wav = np.sin(s*19+.5); by = 158-9*s-2.6*wav+1.2*np.sin(s*7); wd = 6.6+.8*np.sin(s*13+1)
up = np.c_[bx+1.4, by-wd]; dn = np.c_[bx-1.4, by+wd]; m = c.poly(np.vstack([up, dn[::-1]]))
c.mul(c.blur(c.shift(m, 3.5, 3), 1)*.8, .25)
S = np.clip((c.X-158)/58, 0, 1); T = (c.Y-np.interp(c.X, bx, by))/np.interp(c.X, bx, wd)
st = T+.16*np.sin(S*17)+(c.noise(1.2, 4)-.5)*.7
col = c.ramp(np.clip(st*.5+.5, 0, 1), [(0, "#f2cf94"), (.13, "#f0c888"), (.19, "#8f2f1b"), (.36, "#a83c22"), (.42, "#f3cf98"), (.52, "#f0c284"), (.58, "#98341d"), (.80, "#7a2413"), (.86, "#eebd80"), (1, "#c98a4c")])
lt = .80+.38*np.cos(S*19+.5-.6); c.fill(m, np.clip(col*lt[..., None], 0, 1)); c.fill(m*np.clip(np.cos(S*19+.1)-.86, 0, 1)*5, "#fff0c8", .5)
c.fill(c.stroke(dn[::6], .7), "#5a1d0e", .8); c.fill(c.stroke(up[::6], .5), "#ffe9b8", .7)

c.save("bacon")
