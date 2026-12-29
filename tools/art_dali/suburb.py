"""Suburbs of a Paranoiac-Critical Town (1935) uzerine: uzum uzatan Gala, kizil kubbeli yapi, delik desik kule, beyaz sokak, at kafatasi."""
import numpy as np
from kit import Canvas as _C, SS, curve
from scipy.ndimage import distance_transform_edt, gaussian_filter
class Canvas(_C):  # yalniz maskenin kapladigi pencerede calisir, hizlidir
    def box(s, m, pad=0):
        y = np.flatnonzero(m.any(1)); x = np.flatnonzero(m.any(0))
        if not len(y): return None
        return slice(max(y[0]-pad, 0), y[-1]+pad+1), slice(max(x[0]-pad, 0), x[-1]+pad+1)
    def ellipse(s, cx, cy, rx, ry, angle=0):
        o = np.zeros((s.H, s.W)); r = max(rx, ry)+1; q = slice(max(int((cy-r)*SS), 0), max(int((cy+r)*SS)+2, 0)), slice(max(int((cx-r)*SS), 0), max(int((cx+r)*SS)+2, 0))
        a = np.radians(angle); dx, dy = s.X[q]-cx, s.Y[q]-cy; u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        o[q] = np.clip((1-np.sqrt((u/rx)**2+(v/ry)**2))*min(rx, ry)*SS+.5, 0, 1); return o
    def bump(s, cx, cy, rx, ry, h, angle=0):
        o = np.zeros((s.H, s.W)); r = max(rx, ry)*2.8; q = slice(max(int((cy-r)*SS), 0), max(int((cy+r)*SS), 0)), slice(max(int((cx-r)*SS), 0), max(int((cx+r)*SS), 0))
        a = np.radians(angle); dx, dy = s.X[q]-cx, s.Y[q]-cy; u, v = dx*np.cos(a)+dy*np.sin(a), -dx*np.sin(a)+dy*np.cos(a)
        o[q] = h*np.exp(-(u/rx)**2-(v/ry)**2); return o
    def blur(s, m, r):
        q = s.box(m, int(r*SS*4)+2); o = np.zeros_like(m)
        if q: o[q] = gaussian_filter(m[q], r*SS)
        return o
    def fill(s, m, color, alpha=1.0):
        if not isinstance(color, str): return _C.fill(s, m, color, alpha)
        q = s.box(m)
        if q: a = (m[q]*alpha)[..., None]; s.px[q] = s.px[q]*(1-a)+s.ramp(np.zeros(1), [(0, color), (1, color)])[0]*a
    def solid(s, m, stops, light=(-.6, -.7, .55), round=8, bump=None, alpha=1.0):
        q = s.box(m, int(round+6)*SS)
        if not q: return
        w = m[q]; t = np.clip(distance_transform_edt(w > .5)/SS/round, 0, 1)
        z = gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*round, SS*.6+round*.08*SS)
        if bump is not None: z = z+bump[q]
        a = (w*alpha)[..., None]; s.px[q] = s.px[q]*(1-a)+s.ramp(np.clip((s.light(z, light)*.5+.35)/.85, 0, 1), stops)*a
c = Canvas(288, 204, seed=17); L = np.array([-.60, -.52, .60]); L /= np.linalg.norm(L); H = 112; V = np.array([150., 112.])
def line(pts, h, r=.8): return c.blur(c.stroke(pts), r)*h
def rect(x0, y0, x1, y1): return c.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
def arch(x0, x1, top, y1):  # yuvarlak kemerli bosluk
    r = (x1-x0)/2; a = np.linspace(np.pi, 2*np.pi, 24); return c.poly([(x0+r+np.cos(t)*r, top+r+np.sin(t)*r) for t in a]+[(x1, y1), (x0, y1)])
def back(p, t): return tuple(np.array(p, float)*(1-t)+V*t)  # kacis noktasina dogru
# ---- gok ----
c.vgrad(0, H, [(0, "#3f7fae"), (.4, "#7fb0c2"), (.72, "#bfd3bd"), (1, "#f1e3a8")])
n = c.noise(10, 26)*.62+c.noise(4, 10)*.3+c.noise(1.6, 4)*.12; cv = np.clip(c.light(c.blur(n, 1)*30, (-.6, -.7, .45))*.8+.15, 0, 1)
SKY = c.px.copy(); c.fill(np.clip((n+c.bump(150, 22, 90, 16, .14)-.57)*5, 0, 1)*(c.Y < H), c.ramp(cv, [(0, "#8d9299"), (.5, "#d6cdb8"), (1, "#fff8e4")]), .9); SKY = c.px.copy()
hill = c.poly(list(curve([(0, 106), (60, 104), (110, 107), (150, 103), (190, 106), (240, 103), (288, 106)]))+[(288, 114), (0, 114)]); c.fill(hill, "#a5aa98")
c.vgrad(H-1, 204, [(0, "#eed79c"), (.2, "#d9b77a"), (.55, "#b58d58"), (1, "#7a5836")]); G = (c.Y > H-1).astype(float)
c.px *= 1+((c.noise(.8, 7)-.5)*.2*G)[..., None]
def cast(pts, r=.8, a=.5): c.fill(c.blur(c.poly(pts), r)*G, "#54381f", a)

# ---- ortada asinmis, geometrik bosluklu kule ----
cast([(134, 119), (182, 119), (232, 124), (226, 128), (178, 124)], .8, .45)
tw = c.poly([(133, 120), (135, 100), (132, 84), (137, 70), (135, 56), (141, 47), (146, 50), (150, 40), (157, 37), (162, 44), (168, 42), (173, 52), (172, 66), (178, 78), (176, 94), (181, 108), (183, 120)])
hole = np.maximum.reduce([arch(147, 164, 82, 121), rect(143, 60, 150, 71), c.poly([(157, 56), (165, 58), (164, 70), (157, 70)]), c.poly([(168, 86), (173, 88), (174, 98), (168, 97)])])
RK = [(0, "#4b3323"), (.35, "#8f6a45"), (.6, "#c79f68"), (.82, "#ecd09a"), (1, "#fff2cb")]
bpx = c.noise(4, 2.6)*11+c.noise(1.5, 1.3)*2.6; c.solid(tw, RK, L, 9, bump=bpx-hole*2)
in_ = np.clip(c.shift(hole, 2.2, 1.2), 0, 1)*hole; c.fill(hole, c.ramp(c.X*0, [(0, "#4a3426"), (1, "#4a3426")])); see = in_*(c.Y < H)
c.fill(see, SKY); c.fill(in_*(c.Y >= 104)*(c.Y < H), "#a5aa98"); c.fill(in_*(c.Y >= H), "#e3c689")

# ---- solda beyaz evler, kemerli gecit, can kulesi ----
def wall(m, a, b_, f=.10): c.fill(m, np.clip(c.ramp(np.clip((c.Y-40)/90, 0, 1), [(0, a), (1, b_)])*(1+(c.noise(3, 1.4)-.5)*f*2)[..., None], 0, 1))
def house(x0, y0, x1, y1, t, roof=True, col=("#fff6da", "#ecd9ae"), sh=("#a99a86", "#8c7a66")):
    """on yuz + saga bakan golgeli yan yuz + ince sacak"""
    s = c.poly([(x1, y0), back((x1, y0), t), back((x1, y1), t), (x1, y1)]); wall(s, *sh); wall(rect(x0, y0, x1, y1), *col)
    if roof: c.fill(c.poly([(x0-1.4, y0-2), (x1+1.2, y0-2), back((x1+1, y0-2), t), back((x1, y0), t), (x1, y0+.8), (x0-1.4, y0+.8)]), "#a95a3a"); c.fill(rect(x0, y0+.8, x1, y0+2.2), "#8f7b60", .6)
def win(x0, y0, x1, y1): c.fill(rect(x0-.6, y0-.6, x1+.6, y1+.6), "#cdb78d"); c.fill(rect(x0, y0, x1, y1), "#4d5358"); c.fill(rect(x0, y0, x1, y0+1.2), "#22262c", .8)
# can kulesi, gozunde can
house(80, 44, 97, 118, .10, False); c.fill(c.poly([(79, 44), (88.5, 35), (98.4, 44)]), "#b0623c"); c.fill(c.poly([(88.5, 35), (98.4, 44), back((98, 44), .1), (90, 36)]), "#743c28"); c.fill(rect(79.4, 71, 97.8, 73), "#d3bd90"); c.fill(rect(79.4, 73, 97.8, 74), "#7d6a53", .6)
ho = arch(83, 94, 49, 69); c.fill(ho, "#6d5b4c"); c.fill(ho*c.shift(ho, 1.8, .8), SKY)
c.fill(c.stroke([(83.6, 53, 1), (93.4, 53, 1)], smooth=False), "#3c281c"); bell = c.poly([(87, 54), (90, 54), (91, 58), (92, 62), (93.4, 65), (83.6, 65), (85, 62), (86, 58)], True); c.solid(bell, [(0, "#1d2320"), (.5, "#58675a"), (1, "#d9cf9a")], L, 2.4); c.fill(c.ellipse(88.5, 66, 1, 1), "#22241f")
# arkadaki ev ve kemerli gecit
house(56, 78, 84, 120, .12); win(61, 85, 65.4, 92); win(70, 85, 74.4, 92)
g = arch(62, 78, 98, 120); c.fill(g, "#75624f"); c.fill(g*c.shift(g, 2.4, .8), c.ramp((c.Y-98)/22, [(0, "#e9e2b8"), (.6, "#f1e0a6"), (.64, "#e8cf94"), (1, "#d9b77a")]))
# ortadaki ve ondeki ev
house(30, 60, 58, 126, .13); 
for x in (36, 47): win(x, 70, x+5, 79)
win(36, 89, 41, 98); c.fill(rect(46, 100, 53, 126), "#5b3a28"); c.fill(rect(46, 100, 48, 126), "#2b1a14", .7)
house(-4, 34, 31, 136, .14)
for y in (46, 70): win(5, y, 11, y+12); win(18, y, 24, y+12)
d_ = arch(9, 23, 98, 136); c.fill(d_, "#3a2a24"); c.fill(d_*c.shift(d_, 1.6, .8), "#6b4b36"); c.fill(rect(15.6, 105, 16.4, 136)*d_, "#2a1c16")
cast([(31, 136), back((31, 136), .14), (86, 122), (100, 126), (74, 134), (58, 142)], 1, .42)
# meydanda ip atlayan kiz ve iki kisi
def tiny(x, y, h, col, skirt=False):
    c.fill(c.stroke([(x, y, h*.10), (x+h*.9, y+h*.10, h*.08)], smooth=False), "#54381f", .5)
    m = np.maximum.reduce([c.stroke([(x-.07*h, y, .1*h), (x, y-.45*h, .15*h)], smooth=False), c.stroke([(x+.09*h, y, .1*h), (x, y-.45*h, .15*h)], smooth=False), c.stroke([(x, y-.45*h, .24*h), (x, y-.76*h, .2*h)], smooth=False), c.ellipse(x, y-.92*h, .09*h, .105*h)])
    if skirt: m = np.maximum(m, c.poly([(x-.08*h, y-.7*h), (x+.08*h, y-.7*h), (x+.22*h, y-.26*h), (x-.22*h, y-.26*h)]))
    c.fill(m, col)
tiny(65, 145, 17, "#3c3440", True); c.fill(c.stroke([(59.6, 135, .6), (55, 126, .6), (65, 121, .6), (75, 126, .6), (70.4, 135, .6)]), "#4d3828", .9); c.fill(np.maximum(c.stroke([(65, 132.6, 1.4), (59.6, 135.4, 1.1)], smooth=False), c.stroke([(65, 132.6, 1.4), (70.4, 135.4, 1.1)], smooth=False)), "#3c3440")
tiny(72, 121, 8, "#4a4048"); tiny(76, 121, 7.4, "#5c463c", True)

# ---- sagda kizil yapi: dort kemer ustunde kubbe ----
RDF, RDS = ("#d8553a", "#a93a26"), ("#f08a5c", "#cc5a38")
cast([(196, 152), (282, 152), (288, 158), (288, 166), (240, 164)], 1.4, .5)
x0, x1, y0, y1, t = 204, 282, 60, 152, .16
s = c.poly([(x0, y0), back((x0, y0), t), back((x0, y1), t), (x0, y1)]); front = rect(x0, y0, x1, y1)
bx, by = back((x0, y0), t); sx0, sx1 = x0-7, x0-2.4
wall(s, *RDS); so = c.poly([(sx1, 100), ((sx0+sx1)/2, 93), (sx0+.4, 101), (sx0+.4, 146.6), (sx1, 149.6)], False); c.fill(so, "#5e1f18")
wall(front, *RDF)
ao = arch(217, 269, 82, 152); c.fill(ao, c.ramp((c.Y-82)/70, [(0, "#4a1713"), (1, "#7c2d20")]))
bk = arch(222, 262, 90, 146)*ao; c.fill(bk, SKY); c.fill(bk*(c.Y > 105)*(c.Y <= H), "#a5aa98"); c.fill(bk*(c.Y > H), c.ramp((c.Y-H)/36, [(0, "#eed79c"), (1, "#d0ab6c")]))
c.fill(ao*(1-bk)*(c.Y > 146), "#9a4a30"); c.fill(c.poly([(217, 152), (222, 146), (262, 146), (269, 152)]), "#b56a42")
for r_, col, w in ((0, "#ee8058", 1.4), (2.6, "#7e2a1c", .7)):
    a = np.linspace(np.pi, 2*np.pi, 30); c.fill(c.stroke([(243+np.cos(q)*(27+r_), 108+np.sin(q)*(27+r_)) for q in a], w, False), col, .9)
for px in (206, 273): c.solid(rect(px, 71, px+7, 150), [(0, "#6b2016"), (.5, "#cf5236"), (1, "#ffae80")], L, 3); c.fill(rect(px-1, 71, px+8, 74), "#ee9068"); c.fill(rect(px-1, 148, px+8, 152), "#e07a52")
for y, w, col in ((60, 3.4, "#f5a47a"), (63.6, 1.4, "#7e2a1c"), (67.4, 1.6, "#e87c56")): c.fill(rect(x0-1.6, y-w/2, x1+2, y+w/2), col); p = back((x0, y), t); c.fill(c.poly([(x0-1.6, y-w/2), p, (p[0], p[1]+w*.8), (x0-1.6, y+w/2)]), col)
drum = c.poly([(217, 47), (269, 47), (270, 59), (216, 59)]); c.solid(drum, [(0, "#54180f"), (.5, "#c24a30"), (1, "#ffa67a")], L, 16)
for x in (223, 233, 243, 253, 262): c.fill(arch(x-1.8, x+1.8, 49.6, 57), "#54180f", .9)
a = np.linspace(np.pi, 2*np.pi, 40); dome = c.poly([(243+np.cos(q)*25.4, 47+np.sin(q)*27) for q in a]); c.solid(dome, [(0, "#5a1a10"), (.4, "#b04429"), (.7, "#e88a5a"), (1, "#ffd9a8")], L, 25, bump=sum(line([(243+k*25, 47), (243+k*20, 32), (243+k*4, 21)], .8, .5) for k in (-.8, -.45, 0, .45, .8)))
c.fill(rect(216, 46, 270, 48), "#f5a47a"); c.solid(c.ellipse(243, 17.6, 2.6, 2.8), [(0, "#6b2016"), (1, "#ffc090")], L, 2); c.fill(c.stroke([(243, 15.6, .9), (243, 8, .5)]), "#4a1a14")
c.fill(front*np.clip((c.X-262)/40, 0, 1), "#4a1510", .4)

# ---- onde masa: at kafatasi, ayna, siseler ----
WD = [(0, "#24140c"), (.5, "#7a4b28"), (1, "#d9a266")]
cast([(196, 196), (270, 190), (288, 196), (288, 204), (210, 204)], 2, .55)
for x in (199, 279): c.solid(c.stroke([(x, 166, 5), (x+(1 if x < 240 else -1), 184, 3.6), (x, 204, 3)]), WD, L, 2)
c.fill(rect(194, 164, 284, 172), c.ramp(np.clip(c.noise(.8, 7)*.6+.25, 0, 1), WD)); top = c.poly([(192, 164), (206, 152), (276, 152), (287, 164)]); c.fill(top, np.clip(c.ramp(np.clip(c.noise(.6, 9)*.5+.45, 0, 1), WD), 0, 1)); c.fill(rect(192, 163.4, 287, 165), "#eebf82", .9)
# ayna: oval cerceve, ayak
def onT(cx, cy, rx, ry): c.fill(c.blur(c.ellipse(cx, cy, rx, ry), .6)*top, "#23130b", .55)
onT(268, 158.6, 9, 2); c.solid(c.stroke([(262, 156.6, 3), (262, 148, 2)]), WD, L, 1.4); c.solid(c.ellipse(262, 157, 6, 1.8), WD, L, 1.6)
mr = c.ellipse(262, 134, 11.4, 15.4); gl = c.ellipse(262, 134, 9, 12.8); c.solid(mr, [(0, "#3a2208"), (.5, "#a8742a"), (1, "#ffe6a0")], L, 2); c.fill(gl, c.ramp(np.clip((c.Y-122+(c.X-262)*.5)/26, 0, 1), [(0, "#a9cbd2"), (.5, "#dfe6d0"), (.55, "#cfa86a"), (1, "#9c7644")])); c.fill(c.stroke([(256, 130, 1.4), (261, 125, .8)])*gl, "#ffffff", .7); c.fill(np.clip(gl-c.shift(gl, 1, 1.2), 0, 1), "#3a4a50", .6)
# siseler
for x, y, h, w, st in ((277, 160, 20, 3.6, [(0, "#0e2018"), (.5, "#2e6248"), (1, "#c9efc4")]), (246, 157.6, 15, 3.2, [(0, "#2a1208"), (.5, "#95532a"), (1, "#ffd99c")])):
    onT(x+3, y, 5, 1.4); b = c.poly([(x-w, y), (x-w, y-h*.55), (x-w*.35, y-h*.72), (x-w*.35, y-h), (x+w*.35, y-h), (x+w*.35, y-h*.72), (x+w, y-h*.55), (x+w, y)]); c.solid(b, st, L, w*.8); c.fill(c.stroke([(x-w*.5, y-h*.5, .7), (x-w*.5, y-h*.2, .7)]), "#ffffff", .7)
# at kafatasi: uzun burun sola
onT(218, 161.6, 20, 2.6)
BN = [(0, "#4d3a28"), (.35, "#a08863"), (.62, "#dcc89c"), (.85, "#f9edcb"), (1, "#fffdf0")]
jaw = c.poly([(196, 158), (208, 157.4), (222, 153), (232, 149), (237, 152), (236, 159), (228, 162.4), (212, 162.4), (198, 161.6)], True); c.solid(jaw, BN, L, 3)
sk = c.poly([(191.6, 152), (195, 148.6), (206, 145), (216, 139.6), (224, 135.6), (232, 135), (239, 138.6), (242, 145), (240, 151), (234, 152), (230, 150), (222, 153.6), (208, 157), (197, 157.4), (192, 156)], True)
c.solid(sk, BN, L, 6, bump=line([(200, 151), (214, 148), (232, 146)], 1.4, .7)+c.bump(224, 141, 4, 3, 1.6))
c.solid(c.ellipse(228.4, 142.6, 3.6, 2.9, 14), [(0, "#120b08"), (1, "#4a3424")], (.6, .5, .5), 2.4); c.fill(c.poly([(193, 151.4), (199, 148.6), (204, 148), (200, 151.6), (195, 153.4)], True), "#2b1b12", .92); c.fill(c.poly([(233, 146.4), (238, 145), (239, 148), (235, 149)], True), "#4a3423", .8)
c.fill(c.stroke([(196, 158, .8), (210, 157.6, .9), (222, 154, .8)]), "#35241a", .9)
c.fill(np.maximum.reduce([c.stroke([(206+i*2.6, 156.4-i*.62, .5), (206.2+i*2.6, 159.6-i*.62, .5)], smooth=False) for i in range(7)]), "#6b553c", .9)

# ---- Gala: uzum salkimini bize uzatir ----
gx = 122; P = lambda q: [(gx+p[0], p[1])+tuple(p[2:]) for p in q]
FL = [(0, "#4a2a20"), (.35, "#a06a4e"), (.62, "#dba67e"), (.84, "#f5d5ae"), (1, "#fbe2bc")]
JK = [(0, "#0b0d18"), (.4, "#1e2540"), (.72, "#3d4c70"), (.9, "#73839c"), (1, "#b4bcc4")]; HR = [(0, "#100a09"), (.5, "#3a231a"), (1, "#9a6c48")]
cast([(gx-14, 204), (gx+20, 180), (gx+80, 186), (gx+96, 204)], 3, .45)
bh = c.poly(P([(-9, 108), (-12, 94), (-10, 82), (-2, 76), (7, 78), (12, 86), (12, 98), (9, 109), (0, 112)]), True); c.solid(bh, HR, L, 5)
c.solid(c.stroke(P([(0, 106, 9), (0.4, 120, 10)])), FL, L, 3.4)
nk = c.stroke(P([(0, 106, 9), (0.4, 120, 10)])); c.fill(nk*np.clip((113.5-c.Y+(c.X-gx)*.35)/5, 0, 1), "#7d4a35", .5)
bl = c.poly(P([(-9, 119), (0, 122), (9, 119), (10, 160), (0, 170), (-10, 160)]), True); c.solid(bl, [(0, "#7d7266"), (.5, "#e4d9c4"), (1, "#fffef4")], L, 6, bump=line(P([(-3, 124), (-4, 158)]), 1.4)+line(P([(4, 124), (4, 158)]), 1.4)); c.solid(c.poly(P([(-5, 114), (0, 116), (5, 114), (4, 123), (0, 128), (-4, 123)]), True), FL, L, 3)
sk_ = c.poly(P([(-13, 164), (0, 162), (13, 164), (18, 184), (21, 206), (-21, 206), (-18, 184)]), True); c.solid(sk_, [(0, "#24140f"), (.4, "#6b3426"), (.7, "#ad6442"), (1, "#f2b888")], L, 8, bump=sum(line(P([(k*.6, 168), (k, 186), (k*1.3, 206)]), 2, .9) for k in (-12, -5, 2, 9, 15)))
for sd, q, ar in ((-1, [(-8, 116), (-15, 119), (-18, 128), (-18, 146), (-15, 167), (-7, 167), (-6, 146), (-5.4, 130), (-5.6, 119)], [(-15, 122, 8), (-20, 131, 9), (-25, 145, 8), (-26, 153, 7.4)]), (1, [(8, 116), (15, 119), (18, 128), (18, 146), (15, 167), (8, 167), (7, 146), (5.6, 130), (5.6, 119)], [(15, 122, 8), (20, 131, 9), (26, 141, 8.6), (30, 144.6, 8)])):
    m = np.maximum(c.poly(P(q), True), c.stroke(P(ar))); c.solid(m, JK, L, 6, bump=line(P([(sd*11, 130), (sd*11, 162)]), 1.6, .9)-line(P([(sd*15.6, 131), (sd*18, 141), (sd*18.6, 150)]), 1.8, .7)+line(P([(sd*18, 126), (sd*23, 142)]), 1.2, .8))
for sg in (-1, 1): c.fill(c.stroke(P([(5.8*sg, 120, 1.2), (6*sg, 132, 1.2), (6.6*sg, 148, 1.2), (8*sg, 165, 1.2)])), "#d9b25c", .85)
# sol kol belde
c.solid(c.stroke(P([(-26, 150, 8), (-23, 157, 7.6), (-15, 161.6, 6.4)])), JK, L, 3.6, bump=line(P([(-26, 150), (-22, 157), (-16, 160)]), 1.4)); hm = np.maximum.reduce([c.ellipse(gx-11.6, 163, 4, 2.8, 20)]+[c.stroke(P([(-10+i*.2, 162+i*1.2, 1.9), (-5.6-i*.4, 163.4+i*1.3, 1.5)])) for i in range(4)]); c.solid(hm, FL, L, 1.9)
# yuz
fc = c.poly(P([(-8.4, 92), (-7.4, 84), (0, 80), (7.6, 84), (8.6, 92), (7.6, 100), (4.4, 106.4), (0, 109), (-4.4, 106.4), (-7.6, 100)]), True)
B = lambda x, y, rx, ry, h: c.bump(gx+x, y, rx, ry, h)
c.solid(fc, FL, L, 8, bump=B(0, 95.4, 1.3, 3.6, 1.7)+B(0, 98, 2, 1.2, .9)-B(-3.6, 92.6, 2, 1.2, 1.1)-B(3.8, 92.6, 2, 1.2, 1.1)+B(-4.6, 99, 2.4, 2, .9)+B(4.8, 99, 2.4, 2, .9)+B(0, 106.4, 2.4, 1.6, .8))
for x in (-3.5, 3.8):
    c.fill(c.ellipse(gx+x, 92.9, 1.75, .78), "#f3e6d0"); c.fill(c.ellipse(gx+x+.1, 92.9, .85, .85), "#2a1710"); c.fill(c.stroke(P([(x-2.1, 92.8, .5), (x, 91.9, .8), (x+2.1, 92.7, .5)])), "#22120d"); c.fill(c.stroke(P([(x-1.6, 94.1, .4), (x+1.6, 94.1, .4)])), "#8a543e", .6); c.fill(c.stroke(P([(x-2.6, 90, .5), (x, 89.1, .8), (x+2.6, 89.9, .5)])), "#4a2d20", .75)
c.fill(c.stroke(P([(-1.2, 98.7, .6), (1.3, 98.7, .6)])), "#8a4a36", .7); c.fill(c.poly(P([(-3.4, 101.8), (-1, 101.6), (0, 101.9), (1, 101.6), (3.4, 101.8), (1.8, 104), (0, 104.5), (-1.8, 104)]), True), "#b23a34"); c.fill(c.poly(P([(-2.2, 102.2), (0, 102.5), (2.2, 102.2), (1, 103), (-1, 103)]), True), "#f6e6d2")
c.fill(c.blur(c.poly(P([(3, 84), (9, 86), (9, 100), (4, 107), (6, 96)]), True), 1.4)*fc, "#7a4632", .3); c.solid(c.poly(P([(-1, 81.6), (4, 80), (9.6, 85), (10, 94), (9.6, 102), (12.6, 98), (13, 86), (7, 77.4), (-1, 75.4), (-9, 78), (-13, 86), (-12.6, 98), (-9.6, 102), (-9.6, 93), (-8, 86)]), True), HR, L, 2.6, bump=c.noise(1.6, .6)*1.4)
# uzum: kolu one uzanir
c.fill(c.blur(c.poly(P([(16, 132), (34, 146), (44, 150), (30, 160), (12, 146)]), True), 1.6)*np.maximum(bl, sk_), "#0c0c14", .4)
arm = c.stroke(P([(27, 142.6, 8.6), (34, 144.6, 8.2), (42, 141, 7)])); c.solid(arm, JK, L, 4.4, bump=line(P([(28, 143), (34, 144), (40, 141)]), 2)); c.solid(c.stroke(P([(42, 141, 7.6), (43.6, 140, 7.4)])), [(0, "#7d7266"), (1, "#fffef4")], L, 2); c.solid(c.stroke(P([(44, 139.8, 4.6), (47, 138, 4.6)])), FL, L, 2)
hx, hy = gx+50, 136; c.solid(c.ellipse(hx, hy, 4.6, 3.4, -20), FL, L, 2.4)
c.fill(c.stroke([(hx+4, hy-5, 1), (hx+4.4, hy+3, 1.2), (hx+4, hy+10, 1)]), "#5a4426")
rs = np.random.default_rng(12); gr = []
for r_ in range(8):
    w = [9, 10.4, 10, 8.4, 6.6, 4.8, 3, 0][r_]; k = max(1, int(w/2.0)+1)
    for i in range(k): gr.append((hx+4+(-w+2*w*i/max(k-1, 1) if k > 1 else 0)+rs.uniform(-.7, .7), hy+7+r_*3.5+rs.uniform(-.7, .7), rs.uniform(2.5, 3)))
c.fill(c.blur(c.ellipse(hx+8, hy+22, 9, 14), 1.4), "#2a1a12", .3)
GP = [(0, "#0f0716"), (.4, "#3b1c48"), (.68, "#7a4a82"), (.9, "#a884aa"), (1, "#d8c0dc")]
for x, y, r in gr: c.mul(c.ellipse(x+.3, y+.4, r+.5, r+.6), .45); c.solid(c.ellipse(x, y, r, r*1.06), GP, L, r); c.fill(c.ellipse(x-r*.35, y-r*.4, .5, .45), "#f0e4f4", .8)
for a in (-150, -20): c.solid(c.ellipse(hx+4+np.cos(np.radians(a))*6, hy+2.6-np.sin(np.radians(a))*1, 5.4, 3, a+180), [(0, "#1a2c14"), (.5, "#5b8038"), (1, "#d3dd8c")], L, 2, bump=c.noise(1, 1)*.8)
for i in range(4): q = c.stroke([(hx-1.6+i*2, hy-3+i*.5, 2.7), (hx+1.6+i*1.7, hy-4.4+i*.9, 2.6), (hx+3.4+i*1.2, hy-.8+i*1, 2.1)]); c.fill(c.blur(c.shift(q, .4, .6), .4), "#4a2a20", .4); c.solid(q, FL, L, 1.4)
c.mul(np.clip((c.Y-184)/50, 0, 1), .75)
c.save("suburb", colors=150)
