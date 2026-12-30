"""The Space Elephant (mucevher, 1961) uzerine: upuzun kus ayakli altin fil, sirtinda akuamarin dikilitas, tasta eriyen altin saat, tepede hilal, altta ham kristal."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from kit import Canvas, SS, STEP, OUT, curve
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
W, H = 208, 288
c = Fast(W, H, seed=13); L = np.array([-.52, -.62, .58]); L /= np.linalg.norm(L); one = np.ones_like(c.X)
AQ = [(0, "#04222a"), (.24, "#0c4b56"), (.46, "#23808c"), (.66, "#5fbcc0"), (.84, "#b4ebe4"), (1, "#ffffff")]
GO = [(0, "#1c0c02"), (.22, "#5e350c"), (.44, "#ab7224"), (.64, "#dfae4c"), (.82, "#f8dc8c"), (1, "#fffdf0")]
GD = [(0, "#120802"), (.4, "#4a2a0a"), (.7, "#8f601e"), (1, "#dcac50")]
EM = [(0, "#01160c"), (.35, "#085632"), (.6, "#1a9d5c"), (.82, "#7fe6b0"), (1, "#ffffff")]; RU = [(0, "#2a0208"), (.4, "#94101f"), (.68, "#e0323c"), (.88, "#ff9c94"), (1, "#ffffff")]
# ---- karanlik vitrin ----
gl = np.exp(-((c.X-108)/80)**2-((c.Y-120)/120)**2); c.fill(one, c.ramp(np.clip(gl+(c.noise(16)-.5)*.06, 0, 1), [(0, "#050508"), (.5, "#0e0f16"), (1, "#22222d")]))
# ---- ham kristal kutle: boydan damarli, kahverengi kusakli, kenarlari kirik ----
top = [(20, 240), (34, 232), (62, 229), (98, 231), (132, 227), (166, 229), (190, 235), (178, 242), (150, 245), (112, 243), (76, 247), (44, 245)]
frt = [(20, 240), (44, 245), (76, 247), (112, 243), (150, 245), (178, 242), (190, 235), (194, 247), (188, 258), (192, 268), (170, 279), (140, 276), (118, 281), (82, 278), (60, 282), (38, 274), (26, 266), (28, 254)]
c.fill(c.blur(c.ellipse(106, 281, 92, 6), 3), "#000000", .9)
tm, fm = c.poly(top), c.poly(frt); al = np.maximum(tm, fm)
lay = c.noise(1.1, 14); lay2 = c.noise(3.4, 26); big = c.noise(7, 16)
v = .42+(lay-.5)*.75+(lay2-.5)*.5+(big-.5)*.4-np.clip((c.Y-246)/36, 0, 1)*.22
c.fill(fm, c.ramp(np.clip(v, 0, 1), AQ)); c.fill(tm, c.ramp(np.clip(.68+(lay-.5)*.6+(big-.5)*.4, 0, 1), AQ))
# kirik yuzler: once iri, sonra kucuk bloklar; her yuzun kendi aydinligi var
for q, a in (([(28, 242), (58, 246), (50, 262), (26, 266), (28, 254)], .34), ([(58, 246), (92, 245), (100, 258), (72, 268), (50, 262)], -.30), ([(92, 245), (128, 244), (136, 262), (100, 258)], .22), ([(128, 244), (160, 244), (158, 256), (136, 262)], -.24), ([(26, 266), (50, 262), (72, 268), (60, 282), (38, 274)], -.42), ([(72, 268), (100, 258), (118, 281), (82, 278), (60, 282)], .12), ([(100, 258), (136, 262), (140, 276), (118, 281)], -.42), ([(136, 262), (158, 256), (188, 258), (170, 279), (140, 276)], .10),
             ([(66, 250), (84, 249), (80, 256), (64, 258)], .3), ([(108, 249), (122, 249), (124, 255), (106, 254)], -.3), ([(34, 252), (48, 252), (44, 259), (32, 260)], -.3), ([(84, 266), (98, 264), (104, 273), (88, 274)], -.3), ([(146, 262), (164, 261), (160, 270), (148, 270)], .28), ([(112, 263), (128, 264), (128, 271), (116, 272)], .2)):
    m = c.poly(q)*fm; c.fill(m, "#c4f2ea", a) if a > 0 else c.mul(m, 1+a); e = c.stroke(q[:3], .7, False)*fm; c.fill(e, "#e6fff8" if a > 0 else "#062a30", .6)
c.fill(al*np.clip((c.noise(2.6, 34)-.60)/.10, 0, 1), "#7a5426", .72); c.fill(al*np.clip((c.noise(1.6, 12)-.70)/.08, 0, 1), "#c08c46", .5)
c.fill(c.stroke(top[7:]+[top[0]], .7, False), "#e4fff8", .75)
c.mul(np.clip((c.X-120)/80, 0, 1)*al, .62)
# ---- fil ----
cx, cy, k = 98, 122, .78
T = lambda p: [(cx-q[0]*k, cy+q[1]*k)+tuple(w*k for w in q[2:]) for q in p]
def leg(pts, st, up=False):
    """pts: kalca, diz, bilek, ayak (tuval birimi); araya hafif bukumler, eklemlere bogum."""
    P = np.array(pts, float); q = []
    for i in range(len(P)-1):
        for t in (0, .5): d = P[i+1]-P[i]; o = np.array([d[1], -d[0]])/np.hypot(*d); q.append(P[i]+d*t+o*((.7, -.8)[i % 2] if t else 0))
    q.append(P[-1]); w = [8.6, 4.4, 2.7, 2.2, 2.0, 1.9, 1.7, 1.7, 1.7][:len(q)-1]+[1.8]; m = c.stroke([(*p, a) for p, a in zip(q, w)])
    for p in P[1:-1]: m = np.maximum(m, c.ellipse(*p, 2.5, 3))
    fx, fy = P[-1]
    if up: toes = [[(0, 0), (5, 3), (9, 8)], [(0, 0), (2.4, 4), (3, 10)], [(0, 0), (-2, 4), (-3, 7)]]
    else: toes = [[(0, -1), (5, .4), (12, 1.6)], [(0, -1), (3, 2), (8, 4.6)], [(0, -1), (-3, 1.8), (-5, 4)], [(0, -1), (-4, -.4), (-8, -.4)]]; c.mul(c.blur(c.ellipse(fx+3, fy+3, 13, 3), 1)*al, .45)
    for t in toes: m = np.maximum(m, c.stroke([(fx+t[0][0], fy+t[0][1], 2), (fx+t[1][0], fy+t[1][1], 1.8), (fx+t[2][0], fy+t[2][1], .7)]))
    c.solid(m, st, L, 2.4)
leg([(82, 130), (74, 158), (80, 194), (66, 233)], GD); leg([(118, 130), (134, 156), (130, 190), (146, 231)], GD)
body = c.poly(T([(-30, -22), (-36, -14), (-38, -4), (-34, 4), (-25, 7), (-19, 12), (-6, 16), (8, 16), (20, 14), (29, 13), (35, 5), (36, -6), (31, -17), (19, -22), (5, -22), (-8, -20), (-16, -19), (-23, -25)]), True)
leg([(76, 129), (60, 160), (62, 198), (42, 240)], GO); leg([(113, 130), (118, 162), (106, 198), (112, 240)], GO)
c.solid(c.stroke(T([(34, -10, 2.8), (43, -10, 2), (50, -3, 1.6), (56, -8, 1.8)])), GO, L, 1.6); c.solid(c.ellipse(*T([(57.5, -9)])[0], 1.7, 2.3, 30), RU, L, 1.6)
tr = c.stroke(T([(-35, -7, 13), (-43, 1, 10), (-53, 5, 8), (-64, 3, 6.6), (-73, -5, 5.4), (-78, -15, 4.4), (-84, -20, 3.4)]))
hd = c.stroke(T([(-34, 3, 3.2), (-43, 5, 2.6), (-54, -1, 1.2)]))
wr = np.sin((c.X*.7+c.Y*.9)*1.9+c.noise(4)*9)*.16+np.sin((c.X*.9-c.Y*.6)*1.9+c.noise(4)*9)*.16+c.noise(5)*2
bb = wr+c.bump(*T([(-31, -15)])[0], 6, 6, 4.5)+c.bump(*T([(26, 0)])[0], 7, 11, 4)+c.bump(*T([(-17, 6)])[0], 6, 8, 3.4)+c.bump(*T([(4, 5)])[0], 13, 9, 3)
ang = np.arctan2(c.Y-(cy-22), c.X-(cx+50)); c.solid(np.maximum(body, tr), GO, L, 9, bb+np.sin(ang*30)*.28*(c.X > cx+33))
c.fill(c.stroke(T([(-38, 7, .7), (-34, 8, 1.4), (-28, 5, .5)])), "#2a1403", .8)
IV = [(0, "#5e430f"), (.5, "#e8cc80"), (1, "#fffbe8")]; c.solid(hd, IV, L, 1.4); c.solid(c.stroke(T([(-38, 0, 2.6), (-46, 0, 2), (-55, -7, 1)])), IV, L, 1.2)
ex, ey = T([(-35, -9)])[0]; c.fill(c.ellipse(ex, ey, 2.3, 1.7), "#2a1403", .75); c.solid(c.ellipse(ex, ey, 1.2, 1.1), GO, L, 1); c.fill(c.stroke([(ex-2.6, ey-1.6, .5), (ex, ey-2.6, 1.1), (ex+2.6, ey-1.4, .5)]), "#f8dc8c")
ear = c.poly(T([(-26, -18), (-20, -32), (-12, -37), (-5, -31), (-3, -18), (-6, -6), (-11, 6), (-17, 11), (-21, 3), (-25, -6)]), True); c.mul(c.blur(c.shift(ear, -1.4, 2.4), 1.2)*body, .4); eg = T([(-25, -10)])[0]
c.solid(ear, GO, L, 2.6, wr*.6+c.bump(*T([(-13, -14)])[0], 6, 13, -4)+np.sin(np.arctan2(c.Y-eg[1], c.X-eg[0])*13)*.4)
# ---- dikilitas: tek parca kristal, dogrudan sirtta ----
yb, yt = 106.6, 41; bl, bm, br = 77, 88, 105.; tl, tmx, trr = 80.6, 90, 102.; ax, ay = 92.4, 26
lf = c.poly([(bl, yb-1), (bm, yb+1.6), (tmx, yt+2), (tl, yt)]); rt = c.poly([(bm, yb+1.6), (br, yb-1), (trr, yt-.6), (tmx, yt+2)]); p1 = c.poly([(tl, yt), (tmx, yt+2), (ax, ay)]); p2 = c.poly([(tmx, yt+2), (trr, yt-.6), (ax, ay)]); ob = np.maximum.reduce([lf, rt, p1, p2])
c.fill(c.blur(ob, 5)*(1-body), "#3fa6b0", .22); c.mul(c.blur(c.shift(ob, 1, 3), 1.4)*body, .5)
st, s2 = c.noise(14, .8), c.noise(2.2, 6); yy = np.clip((c.Y-yt)/(yb-yt), 0, 1)
c.fill(lf, c.ramp(np.clip(.64+(st-.5)*.5+(s2-.5)*.5-.14*yy, 0, 1), AQ)); c.fill(rt, c.ramp(np.clip(.36+(st-.5)*.55+(s2-.5)*.6+.16*yy, 0, 1), AQ)); c.fill(p1, "#c8f5ee"); c.fill(p2, c.ramp(np.clip(.5+(st-.5)*.3, 0, 1), AQ))
for y, h, x0, x1, a in ((52, 2.4, 79, 90, .4), (60, 1.6, 90, 103, .5), (71, 4, 79, 88, .3), (88, 3, 89, 104, .45), (95, 1.6, 78, 88, .5), (99, 2.6, 92, 104, .35)): c.fill(c.poly([(x0, y), (x1, y-h*.8), (x1, y+h*.3), (x0+3, y+h)])*np.maximum(lf, rt), "#eafff9", a)
c.fill(rt*np.exp(-((c.Y-102)/6)**2), "#63c98f", .35)
for q in ([(bl, yb-1), (tl, yt), (ax, ay)], [(bm, yb+1.6), (tmx, yt+2), (ax, ay)], [(br, yb-1), (trr, yt-.6), (ax, ay)], [(tl, yt), (tmx, yt+2), (trr, yt-.6)]): c.fill(c.stroke(q, .7, False), "#f0fffb", .75)
# hilal
c.solid(np.maximum(c.stroke([(ax, ay+3, 4.4), (ax, ay-1, 2.4), (ax, ay-4, 1.8)]), np.maximum(c.ellipse(ax, ay-2.4, 2.4, 1.8), c.ellipse(ax, ay+2.4, 3.6, 2))), GO, L, 1.8)
c.solid(c.stroke([(ax-6, ay-13, .7), (ax-5.4, ay-8.4, 1.9), (ax, ay-5.2, 3), (ax+5.4, ay-8.4, 1.9), (ax+6, ay-13, .7)]), GO, L, 1.6)
# yumusak saat ve damlalari
wt = curve([(94, 51), (99.6, 52.6), (101.6, 58), (100.4, 64), (98.6, 69), (97.6, 74.6), (95.6, 77), (94, 73), (92.4, 67.6), (89.6, 62), (89.6, 55.4)], True); wm = c.poly(wt); c.mul(c.blur(c.shift(wm, 1.2, 1.6), 1), .55)
c.solid(wm, [(0, "#3a2610"), (.5, "#8a6a3a"), (1, "#e6cf9a")], L, 5); c.solid(c.stroke([(*p, 2.3) for p in wt]+[(*wt[0], 2.3)], smooth=False), GO, L, 1.4)
c.fill(c.stroke([(95.4, 59, .9), (98.4, 55.6, .8)], 1, False), "#1c0f05"); c.fill(c.stroke([(95.4, 59, .9), (95.8, 68, .7)], 1, False), "#1c0f05")
c.fill(c.stroke([(95.8, 77), (95.8, 96)], .5, False), "#dfae4c", .8)
def drop(x, y, r, st): m = c.poly([(x, y-r*1.9), (x+r*.55, y-r*.6), (x+r, y+r*.35), (x, y+r*1.25), (x-r, y+r*.35), (x-r*.55, y-r*.6)], True); c.mul(c.blur(c.shift(m, .6, .9), .5), .6); c.solid(m, st, L, r); c.fill(c.ellipse(x-r*.35, y, r*.24, r*.34), "#ffffff", .95)
for y, r in ((82.6, 1.5), (88.6, 1.8), (95.4, 2.1)): drop(95.8, y, r, GO)
# ---- taslar: eyer cizgisi, sarkan damlalar, gogusteki zumrut ----
sad = curve([(73, 104.4), (78, 110), (92, 112.4), (104, 109.6), (108.6, 104)]); c.solid(c.stroke([(*p, 1.8) for p in sad], smooth=False), GO, L, 1.2)
for i, t in enumerate((.06, .28, .5, .72, .94)): x, y = sad[int(t*(len(sad)-1))]; drop(x, y+5.4, 2.5, (EM, RU)[i % 2])
sw = curve([(70, 116), (78, 123.6), (91, 121.4), (101, 125), (108, 118)]); c.fill(c.stroke([(*p, .7) for p in sw], smooth=False), "#fff0b8", .8)
for t in np.linspace(.04, .96, 11): x, y = sw[int(t*(len(sw)-1))]; c.solid(c.ellipse(x, y, 1.25, 1.25), RU, L, 1.2)
x, y = T([(-23, 11)])[0]; c.fill(c.stroke([(x, y-3), (x+.4, y+4)], .7, False), "#dfae4c"); drop(x+.4, y+9, 3.1, EM)
for x, y, r in ((ax-4.6, ay-9, 4), (tl+.4, yt+8, 3.4), (100.8, 53.4, 3.4), (54, 238, 4)): c.fill(np.maximum(c.poly([(x-r, y), (x, y-.5), (x+r, y), (x, y+.5)]), c.poly([(x, y-r), (x+.5, y), (x, y+r), (x-.5, y)])), "#ffffff", .85)
c.save("spaceelephant", colors=150)
# yakut ve zumrut cok kucuk: palette kaybolmasin diye kendi renkleri eklenir
f = OUT+"/spaceelephant.png"; im = Image.open(f); a = np.array(im); h, w = c.H//STEP, c.W//STEP; z = a.shape[0]//h
q = c.px[:h*STEP, :w*STEP].reshape(h, STEP, w, STEP, 3).mean((1, 3)); R, G, B = q[..., 0], q[..., 1], q[..., 2]; pal = im.getpalette()[:150*3]; n = 150; small = a[::z, ::z].copy()
for m in ((R > .30) & (G < R*.55) & (B < R*.60), (G > .22) & (R < G*.62) & (B < G*.80)):
    for lo, hi in ((0, .45), (.45, .62), (.62, .8), (.8, 1.1)):
        k = m & (np.maximum(R, G) >= lo) & (np.maximum(R, G) < hi)
        if k.any(): pal += [int(v*255) for v in q[k].mean(0)]; small[k] = n; n += 1
o = Image.fromarray(small.repeat(z, 0).repeat(z, 1), "P"); o.putpalette(pal); o.save(f, optimize=True)
