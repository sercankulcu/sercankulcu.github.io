"""The Snail and the Angel (tasarim 1977, dokum 1984) uzerine: yesil kabuklu altin salyangoz, kuyrugunda kanat, kabugunda koltuk degnekli kucuk altin melek."""
import numpy as np
from scipy.ndimage import gaussian_filter
from kit import Canvas, SS, curve

class Fast(Canvas):
    """Ayni cizim, ama yalniz maskenin cevresindeki kutuda; cok parcali resim hizlansin diye."""
    def box(s, m, p):
        ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0))
        return np.s_[max(ys[0]-p, 0):ys[-1]+p+1, max(xs[0]-p, 0):xs[-1]+p+1] if len(ys) else np.s_[:1, :1]
    def solid(s, m, stops, light=None, round=8, bump=None, alpha=1.0):
        b = s.box(m, 12); t = object.__new__(Canvas); t.px = s.px[b]; t.solid(m[b], stops, light, round, None if bump is None else bump[b], alpha); s.px[b] = t.px
    def mul(s, m, f):
        b = s.box(m, 0); s.px[b] = s.px[b]*(1-m[b][..., None]*(1-f))
    def fill(s, m, color, alpha=1.0):
        b = s.box(m, 0); t = object.__new__(Canvas); t.px = s.px[b]; t.fill(m[b], color if isinstance(color, str) or color.ndim < 3 else color[b], alpha); s.px[b] = t.px
    def blur(s, m, r):
        b = s.box(m, int(r*SS*4)+2); o = np.zeros_like(m); o[b] = gaussian_filter(m[b], r*SS); return o
c = Fast(256, 230, seed=6); L = np.array([-.50, -.66, .56]); L /= np.linalg.norm(L)
GR = [(0, "#020c09"), (.3, "#08291f"), (.55, "#134a39"), (.76, "#2f7a5c"), (.9, "#74b492"), (1, "#d8f4dc")]
GO = [(0, "#1f0d04"), (.30, "#6e4117"), (.54, "#b97e35"), (.76, "#ecc06c"), (.92, "#f8dc96"), (1, "#fff2c4")]
one = np.ones_like(c.X)
# ---- zemin: ustu koyu, alti acik mavimsi gri ----
c.fill(one, c.ramp(np.clip(c.Y/230+(c.noise(20, 40)-.5)*.03, 0, 1), [(0, "#0d1216"), (.4, "#26323a"), (.72, "#63747a"), (1, "#a9b4b2")]))
# ---- mermer kaide ----
A, B, C, D = (16, 197), (76, 184), (240, 192), (190, 208); th = 11
c.mul(c.blur(c.poly([(10, 208), (70, 196), (250, 200), (196, 228)]), 4), .35)
ve = np.clip(1-abs(c.noise(8, 5)-.5)/.010, 0, 1)*.7+np.clip(1-abs(c.noise(4, 6)-.4)/.010, 0, 1)*.35
tp = c.poly([A, B, C, D]); lf = c.poly([A, D, (D[0], D[1]+th), (A[0], A[1]+th)]); rt = c.poly([D, C, (C[0], C[1]+th), (D[0], D[1]+th)])
g = c.noise(6, 9); c.fill(tp, c.ramp(g, [(0, "#22302e"), (1, "#4e6460")])); c.fill(lf, c.ramp(g, [(0, "#101a19"), (1, "#2c3d3a")])); c.fill(rt, c.ramp(g, [(0, "#070c0c"), (1, "#182321")])); c.fill(np.maximum.reduce([tp, lf, rt])*ve, "#c9d2c8", .55); c.fill(c.stroke([A, D, C], .9, False), "#a9bdb4", .8)
c.mul(c.blur(c.ellipse(128, 198, 96, 7, 3), 2)*tp, .4)
# ---- arkadaki kanat ve on kanat: kuyruk ucunda, geriye yatik ----
def wing(ox, oy, k, st):
    """Kok (ox, oy); uzun teleklar altta, ustlerinde iki sira kisa ortu tuyu."""
    P = lambda q: [(ox+x*k, oy+y*k, *(r*k for r in w)) for x, y, *w in q]
    ar = curve(np.array(P([(-2, 4), (-2, -14), (3, -32), (12, -48), (26, -62)])), False, 30)
    for tip, n, w, a0 in (([(34, 8), (52, -8), (65, -30), (70, -56), (62, -84)], 9, 9.4, .10), ([(20, 2), (32, -14), (41, -34), (46, -56), (44, -74)], 8, 8, .08), ([(9, -3), (15, -18), (23, -36), (31, -53), (34, -67)], 7, 6.4, .06)):
        b = curve(np.array(P(tip)), False, 30)
        for i in range(n):
            t = i/(n-1); p, q = ar[int((a0+t*(1-a0))*(len(ar)-1))], b[int(t*(len(b)-1))]; d = q-p; nx = np.array([d[1], -d[0]])*.10
            m = c.stroke([(*p, w*.8*k), (*(p+d*.4+nx), w*k), (*(p+d*.75+nx*.9), w*k), (*(p+d*.95+nx*.2), w*.7*k), (*q, w*.4*k)]); c.mul(c.blur(c.shift(m, .6, 1.4), .7), .5)
            c.solid(m, st, L, w*.6*k); c.fill(c.stroke([tuple(p+d*.1), tuple(p+d*.4+nx), tuple(p+d*.75+nx*.9), tuple(q)], .5), "#5a3310", .4)
    s = c.stroke([(*p, 7*k-3.6*k*i/len(ar)) for i, p in enumerate(ar)], smooth=False); c.mul(c.blur(c.shift(s, 1, 1.4), 1), .5); c.solid(s, st, L, 3, bump=c.noise(1.4)*.6)
wing(184, 172, .72, [(0, "#120803"), (.45, "#4a2a10"), (.8, "#94652a"), (1, "#dcae5e")])
# ---- dalgalar ----
def wave(pts, r=7, st=GR):
    m = c.poly(pts, True); c.mul(c.blur(c.shift(m, 1, 1.6), 1.4), .5)
    c.solid(m, st, L, r, bump=np.sin((c.Y+5*np.sin(c.X*.09))*1.1+c.noise(8, 14)*5)*.5+c.noise(2, 8)*1.2)
def curl(x, y, R, f=1):
    t = np.linspace(0, 2*np.pi*1.15, 40); q = R*np.exp(-.24*t); P = [(x+f*q[i]*np.cos(t[i]-2.2), y+q[i]*np.sin(t[i]-2.2), max(1.2, q[i]*.6)) for i in range(40)]
    m = c.stroke(P, smooth=False); c.mul(c.blur(c.shift(m, 1, 1.4), 1), .5); c.solid(m, GR, L, 3)
wave([(150, 188), (176, 184), (198, 180), (214, 178), (228, 186), (224, 195), (190, 201), (150, 198)], 9); curl(222, 180, 9)
# ---- govde: bas solda, kuyruk kabugun arkasinda ----
b = c.poly([(36, 124), (44, 124), (51, 130), (56, 141), (66, 154), (84, 166), (120, 172), (160, 170), (182, 164), (196, 158), (206, 156), (206, 170), (192, 184), (160, 192), (110, 194), (78, 189), (56, 178), (44, 163), (36, 150), (27, 143), (24, 135), (28, 128)], True)
c.mul(c.blur(c.shift(b, 1, 4), 3), .45)
gr = np.clip(1-abs(c.noise(3.4, 2.2)-.5)/.05, 0, 1)
c.solid(b, GO, L, 13, bump=-c.blur(gr, .4)*.45+c.noise(1.2)*.4+c.noise(5)*2+c.bump(36, 133, 9, 8, 2.5)); c.mul(c.blur(c.stroke([(76, 160, 10), (110, 182, 16), (170, 186, 12)]), 3)*b, .55)
for q, k in (([(41, 128, 4.2), (43, 112, 2.6), (48, 95, 2.2)], 2.4), ([(33, 128, 4.2), (29, 112, 2.6), (25, 98, 2.2)], 2.4), ([(27, 137, 3), (20, 141, 2), (14, 146, 1.8)], 1.5), ([(30, 142, 3), (26, 149, 2), (22, 155, 1.7)], 1.5)):
    c.solid(c.stroke(q), GO, L, 1.8); x, y = q[-1][:2]; c.solid(c.ellipse(x, y, k, k), GO, L, k)
c.fill(c.stroke([(26, 141, .5), (32, 143.6, 1), (38, 142.6, .5)]), "#2a1206", .85)
# ---- kabuk: yesil kure, altin noktali sarmal ----
cx, cy, R0 = 128, 126, 58
RX, RY = 60, 55; sh = c.ellipse(cx, cy, RX, RY, 6); lip = c.poly([(72, 128), (82, 156), (108, 176), (132, 181), (120, 186), (92, 181), (70, 164), (66, 144)], True)
c.mul(c.blur(c.shift(np.maximum(sh, lip), 3, 6), 4), .5)
px, py = 142, 122                                                             # sarmalin gobegi
X, Y = c.X-px, (c.Y-py)*1.06; rr = np.hypot(X, Y)+1e-6; th = np.arctan2(Y, X); b0 = .19; gg = b0*2*np.pi
p = np.log(86/rr)/gg+(th-.6)/(2*np.pi); f = p-np.floor(p); wd = rr*(1-np.exp(-gg))
z = np.sqrt(np.clip(1-(2*f-1)**2, 0, 1))*wd*.30+np.exp(-(rr/6)**2)*2
dome = np.sqrt(np.clip(1-((c.X-cx)/RX)**2-((c.Y-cy)/RY)**2, .02, 1))*46
c.solid(lip, GR, L, 6, bump=c.noise(1.4)*.5)
lit = np.clip((c.light(gaussian_filter(z+dome*.9, 1.6)+c.noise(1.2)*.35, L)*.5+.5-.15)/.85, 0, 1); lit = lit*.93-.05; c.fill(sh, c.ramp(lit, GR))
seam = np.exp(-(np.minimum(f, 1-f)*wd/1.1)**2)*(rr > 3); c.mul(seam*sh, .35)
u = (f-.5)*wd; band = np.exp(-(u/(1.2+wd*.11))**2)*(rr > 5); sp = np.clip((c.noise(.55, .55)-.50)/.05, 0, 1)
c.fill(band*sp*sh, c.ramp(np.clip(lit*1.25, 0, 1), GO), .95)
c.mul(sh*np.clip((c.Y-140)/44, 0, 1)*np.clip((c.X-60)/60, 0, 1), .5); c.fill(c.blur(c.ellipse(104, 92, 10, 5, -32), 3.4)*sh, "#c8efd6", .4)
wing(196, 178, .80, GO)
# ---- on dalgalar ----
wave([(66, 192), (74, 184), (92, 188), (112, 183), (134, 189), (156, 183), (178, 188), (196, 180), (214, 186), (222, 196), (200, 204), (160, 204), (100, 200)], 6)
for x, y, R in ((86, 189, 6), (124, 190, 6.6), (163, 191, 7), (199, 189, 8)): curl(x, y, R)
# ---- melek: kabugun tepesinde, dumduz altin, pelerinimsi kanat ----
ax, ay = 122, 72.4; T = lambda q: [(ax+u, ay+v, *r) for u, v, *r in q]
def part(m, r=2.4, bump=None):
    c.mul(c.blur(c.shift(m, .7, .9), .6), .55); c.solid(m, GO, L, r, bump)
c.mul(c.blur(c.ellipse(ax+2, ay+1.4, 9, 2.6), .8)*sh, .45)
for s in ([(5, -36), (14, -44), (27, -45), (40, -37), (33, -36), (34, -32), (26, -32), (25, -28), (17, -29), (8, -31)], ): part(c.poly(T(s)), 3, np.sin((c.Y-.35*c.X)*1.7)*.5)
part(np.maximum(c.stroke(T([(3, -21, 7), (8, -16.5, 6), (13, -12.5, 4.6)])), c.stroke(T([(13, -12.5, 4.6), (18, -13.6, 4.4), (24, -16, 2.6), (26, -18.6, 2.6), (26, -22, 1.6)]))))      # geriye atilan bacak
part(c.stroke(T([(0, -21, 6.8), (-4, -13, 5.2), (-1, -6, 3.8), (-1, -1, 2.8), (-6, 0, 2.2)])))          # basan bacak
part(c.poly(T([(-5, -38), (0, -40), (6, -38), (7, -33), (5, -27), (6.6, -20), (1, -17), (-4, -20), (-3, -27), (-5.4, -33)]), True), 3.6)
part(c.stroke(T([(5, -36, 4), (12, -31, 3.2), (16, -25, 2.6), (19, -23, 2.2)])))
cr = [(-26, -20), (-11.6, -53)]; part(c.stroke(T([(*cr[0], 1.6), (*cr[1], 2.2)]), smooth=False), 1.2)
part(c.stroke(T([(-11.8, -52.6, 2.2), (-15, -56, 2), (-19, -57, 2.2)])), 1.2); part(c.stroke(T([(-11.8, -52.6, 2.2), (-10, -57, 2), (-7, -60, 2.2)])), 1.2)
part(c.stroke(T([(-4, -36, 4), (-10, -38, 3.2), (-14.6, -45, 2.6)]))); part(c.ellipse(ax-14.8, ay-45.6, 2, 2), 1.4)
part(c.stroke(T([(0, -39, 3.2), (-.6, -43, 3)])), 1.6); hx, hy = ax-1.2, ay-47.4
part(c.poly([(hx-1, hy-5), (hx+3, hy-6.4), (hx+7, hy-6), (hx+11, hy-7), (hx+8.6, hy-4), (hx+11, hy-2.6), (hx+7.4, hy-.6), (hx+8.6, hy+2), (hx+3, hy+3)], True), 1.6, np.sin((c.Y-.2*c.X)*2.6)*.4); part(c.poly([(hx-3, hy-4), (hx+1, hy-5), (hx+4, hy-2), (hx+3.6, hy+2.4), (hx, hy+5), (hx-3, hy+4.4), (hx-3.8, hy+2), (hx-5.2, hy+.8), (hx-4, hy-1.4)], True), 2.6)
c.fill(c.ellipse(hx-2, hy-.4, .8, .6), "#3a1c08", .8)
c.px = c.px[:, ::-1].copy()                                                  # salyangoz saga gitsin
c.save("snailangel", colors=210)
