"""The Sistine Madonna (1958) uzerine: gri ve pembe noktalardan bir kulak, icinde Meryem ile cocuk, ipte kiraz, katli kagit."""
import numpy as np
from kit import Canvas, SS, curve
W, H = 228, 270
c = Canvas(W, H, seed=9); L = np.array([-.55, -.60, .58]); L /= np.linalg.norm(L); G = [(0, "#000000"), (1, "#ffffff")]
one = np.ones_like(c.X)
# ---- 1) kulagin tonu: buyuk ve yumusak ----
e = Canvas(W, H, seed=3); e.fill(one, "#8c8c8c"); e.fill(one, e.ramp(np.clip((e.X/W*.5+e.Y/H*.5), 0, 1), [(0, "#a6a6a6"), (1, "#6e6e6e")]))
ear = e.poly([(70, 60), (86, 30), (116, 14), (150, 14), (178, 32), (192, 64), (190, 100), (178, 132), (164, 160), (156, 188), (150, 216), (134, 240), (110, 246), (92, 234), (86, 212), (84, 186), (76, 164), (66, 140), (64, 100)], True)
e.mul(e.blur(e.shift(ear, 8, 9), 6), .55)
Z = np.zeros_like(c.X)
def ridge(p, h, r=1.5):
    global Z
    Z = np.maximum(Z, e.blur(e.stroke(p), r)*h)
ridge([(72, 118, 10), (70, 84, 15), (82, 48, 17), (108, 27, 18), (142, 25, 19), (170, 44, 20), (181, 78, 19), (176, 112, 17), (164, 142, 15), (154, 170, 14)], 15, 3)   # helis
ridge([(158, 78, 9), (158, 106, 14), (148, 134, 16), (134, 158, 15), (116, 172, 11)], 10, 3.4)      # antihelis
ridge([(158, 80, 9), (142, 60, 9), (124, 52, 6)], 8, 3)
ridge([(74, 128, 14), (82, 146, 19), (88, 160, 13)], 13, 3)                                            # tragus
Z = Z+e.bump(120, 214, 34, 32, 14)
e.solid(ear, G, L, 16, bump=Z*1.15)
for x, y, a, b, an, k in ((110, 128, 26, 30, 20, .60), (100, 146, 16, 16, 0, .55), (120, 88, 24, 15, -30, .35), (164, 62, 6, 26, -22, .30)): e.mul(e.blur(e.ellipse(x, y, a, b, an), 7)*ear, 1-k)
tone = e.px.mean(-1)
# ---- 2) Meryem ile cocuk: daha kucuk olcekli ton ----
m = Canvas(W, H, seed=4); m.fill(one, "#808080"); KK = 1.24; UN = np.zeros_like(c.X)
T = lambda p: [(124+(x-122)*KK, 128+(y-124)*KK) for x, y in p]
def P(p, lo, hi, r, b=None, sm=True):
    global UN; q = m.poly(T(p), sm); UN = np.maximum(UN, q); m.mul(m.blur(m.shift(q, 1.5, 2), 1.8), .62); f = lambda v: "#"+("%02x" % int(v*255))*3; m.solid(q, [(0, f(lo)), (.55, f((lo+hi)/2)), (1, f(hi))], L, r, bump=b); return q
fd = lambda a, b, f, k: k*np.sin((m.X*a+m.Y*b)*f+1.6*np.sin(m.Y*.045))
P([(112, 58), (96, 66), (84, 86), (74, 112), (72, 136), (82, 142), (92, 126), (102, 104), (112, 92)], .30, .80, 9, fd(.9, .3, .30, 1.8))                 # ruzgarla sisen ortu
P([(104, 112), (92, 132), (86, 162), (88, 194), (80, 226), (98, 236), (126, 238), (150, 230), (146, 204), (152, 176), (150, 146), (142, 122), (128, 110)], .12, .72, 14, fd(1, .25, .26, 2.6))   # manto
P([(108, 116), (102, 134), (106, 156), (120, 162), (134, 150), (134, 126), (124, 114)], .38, .86, 8, fd(1, .5, .4, .8))
P([(104, 66), (100, 80), (102, 98), (110, 106), (124, 104), (132, 92), (132, 74), (122, 62), (112, 60)], .10, .58, 9, fd(.6, 1, .6, .6))                       # sac
P([(112, 98), (124, 98), (126, 112), (118, 118), (109, 112)], .50, .92, 5)
fc = P([(106, 82), (107, 93), (112, 102), (118, 105.6), (124, 101), (128, 91), (127, 78), (119, 71), (110, 73)], .52, 1., 8, m.bump(119.0, 79.6, 2.232, 7.44, 2.04)+m.bump(110.4, 82.1, 4.216, 3.72, 1.08)+m.bump(126.5, 82.1, 3.72, 3.72, 1.08))
def feat(cx, cy, s, tilt=0):
    """Asagi bakan sakin yuz: kapak, burun golgesi, agiz."""
    (cx, cy), = T([(cx, cy)]); s *= KK
    for dx in (-1, 1):
        x = cx+dx*4.3*s; y = cy+dx*tilt+1.4*s; m.fill(m.blur(m.ellipse(x, y-1.4*s, 2.9*s, 1.7*s), .6), "#5c5c5c", .5); m.fill(m.stroke([(x-2.5*s, y-.3*s, .6*s), (x, y+.7*s, 1.15*s), (x+2.5*s, y-.3*s, .6*s)]), "#1c1c1c", .95); m.fill(m.stroke([(x-2.8*s, y-4*s, .4*s), (x, y-5.1*s, .8*s), (x+2.8*s, y-4.2*s, .4*s)]), "#5a5a5a", .7)
    m.fill(m.blur(m.stroke([(cx+1.4*s, cy-1*s, 1*s), (cx+1.9*s, cy+4*s, 1.3*s), (cx+1.4*s, cy+7*s, 1.6*s)]), .5), "#6a6a6a", .6); m.fill(m.stroke([(cx-1.5*s, cy+7.4*s, .6*s), (cx+.2*s, cy+7.9*s, .9*s), (cx+1.6*s, cy+7.3*s, .6*s)]), "#4a4a4a", .8); m.fill(m.stroke([(cx-2.7*s, cy+10.6*s, .6*s), (cx, cy+11.1*s, 1.5*s), (cx+2.7*s, cy+10.5*s, .6*s)]), "#363636", .85)
feat(119, 81, 1.02, .5)
# cocuk: kucagi kundakli, basi annenin yanaginda
P([(130, 122), (122, 134), (120, 152), (130, 168), (148, 172), (160, 162), (160, 142), (152, 126), (142, 119)], .42, .95, 9, fd(.35, 1, .24, 1.0))
P([(126, 160), (142, 162), (160, 160), (170, 170), (164, 180), (146, 178), (128, 174)], .40, .90, 7, fd(.3, 1, .3, .7))
P([(134, 96), (131, 108), (135, 119), (144, 123.6), (153, 119), (156, 107), (152, 96), (143, 91.6)], .50, 1., 8, m.bump(150.0, 106.9, 1.984, 4.96, 1.44)+m.bump(142.6, 113.1, 3.72, 3.72, 1.2)+m.bump(158.7, 113.1, 3.72, 3.72, 1.2))
P([(133, 103), (133, 95), (139, 89), (148, 89), (155, 95), (157, 105), (152, 99), (144, 96.6), (137, 98.6)], .14, .56, 4, m.noise(1.4, 1.4)*2)
feat(145, 101.5, .82, .2)
P([(110, 156), (122, 164), (138, 172), (150, 172), (153, 178), (144, 182), (126, 178), (110, 170)], .30, .80, 5, fd(.4, 1, .5, .5)); P([(146, 172), (156, 170), (160, 174), (156, 179), (147, 180)], .55, .98, 3)
mad = m.px.mean(-1)
# ---- 3) ikisi birlesir, noktalara cevrilir ----
k = m.blur(UN, 1.6)*.72; edge = .5+(tone-tone.mean())*1.05; t = edge*(1-k)+(mad*.80+.10+(tone-.5)*.35)*k; t = np.clip((t-.5)*1.12+.60, .04, .97)
c.fill(one, c.ramp(t, [(0, "#2f2f36"), (.25, "#5d5c62"), (.5, "#918f91"), (.75, "#c4bfbc"), (1, "#f0e9e1")]))
PP, AN = .75*np.sqrt(20), np.degrees(np.arctan2(2, 4))   # tam piksele oturan egik izgara
def dots(p, ang, off, f):
    """p araligindaki izgarada, her noktanin yaricapi tonun degerinden gelir."""
    a = np.radians(ang); u = (c.X*np.cos(a)+c.Y*np.sin(a))/p+off; v = (-c.X*np.sin(a)+c.Y*np.cos(a))/p+off; iu, iv = np.round(u), np.round(v); x = (iu-off)*p; y = (iv-off)*p
    gx = np.clip(((x*np.cos(a)-y*np.sin(a))*SS).astype(int), 0, c.W-1); gy = np.clip(((x*np.sin(a)+y*np.cos(a))*SS).astype(int), 0, c.H-1); r = f(t[gy, gx])*p
    return np.clip((r-np.hypot(u-iu, v-iv)*p)*SS*.8+.5, 0, 1)
g = dots(PP, AN, 0, lambda q: np.sqrt(np.clip(1-q, 0, 1))*.56); c.fill(g, "#3f3f48", .62)
pk = dots(PP, AN, .5, lambda q: .13+.27*np.clip(1-abs(q-.60)/.5, 0, 1)); c.fill(pk, "#dc8f88", .62)
wh = dots(PP, AN, 0, lambda q: np.clip(q-.58, 0, 1)*.95); c.fill(wh, "#fffaf2", .7)
c.mul(np.clip(np.hypot((c.X-120)/190, (c.Y-130)/210)-.55, 0, 1), .45)
# ---- 4) goz aldatmaca: yirtik ve katli kagit, ip, kiraz, ikinci kagit ----
def paper(p, cr, seed, hi=1.):
    q = c.poly(p); c.mul(c.blur(c.shift(q, 4.5, 5), 1.8), .35); c.mul(c.blur(c.shift(q, 1.2, 1.4), .6), .45)
    v = .74+(c.noise(8, 8)-.5)*.10
    for (x0, y0, x1, y1), k in cr:
        n = np.hypot(x1-x0, y1-y0); d = ((c.X-x0)*(y1-y0)-(c.Y-y0)*(x1-x0))/n; v = v+k*np.exp(-np.clip(d, 0, 99)/9)*(d > 0)-k*.8*np.exp(-np.clip(-d, 0, 99)/6)*(d <= 0)
    c.fill(q, c.ramp(np.clip(v*hi, 0, 1), [(0, "#6f675c"), (.45, "#b5aa99"), (.75, "#ece3d1"), (1, "#fffdf6")])); return q
rng = np.random.default_rng(6)
def torn(a, b, k, n=16): return [(a[0]+(b[0]-a[0])*i/n+rng.uniform(-k, k), a[1]+(b[1]-a[1])*i/n+rng.uniform(-k, k)) for i in range(n+1)]
low = paper([(14, 196)]+[(33, 192), (55, 195.5)]+torn((56, 197), (59, 247), .5)+[(36, 250)]+torn((34, 250), (12, 246), .9), [((12, 221, 60, 219), .16), ((35, 190, 37, 252), -.12)], 1)
up = paper([(10, 22), (44, 17)]+torn((45, 18), (50, 54), 1.0)+torn((49, 55), (13, 60), 1.3), [((9, 41, 50, 37), -.17), ((29, 17, 32, 60), .13)], 2)
c.fill(c.poly([(13, 60), (27, 58), (15.4, 49)]), "#cfc4b0"); c.fill(c.stroke([(27, 58), (15.4, 49)], .5, False), "#8b8070")
# ip: kagittaki delikten cikar
hx, hy = 33, 50; c.fill(c.ellipse(hx, hy, 1.3, 1.1), "#3b3430"); kx, ky = 35, 171
c.fill(c.blur(c.stroke([(hx+3, hy+5), (hx+6.5, 110), (kx+8, 158)], .9), .5), "#3a383d", .5)
c.fill(c.stroke([(hx, hy), (hx+1.2, 100), (kx, 147)], .95), "#efe6d2"); c.fill(c.stroke([(hx+.5, hy+.4), (hx+1.7, 100), (kx+.5, 147)], .4), "#7c6f5c", .8)
kn = c.ellipse(kx, 148, 1.7, 1.5); c.solid(kn, [(0, "#8a7c66"), (1, "#fff8e8")], L, 1.2)
# kirazin alttaki kagida dusen golgesi
sh = np.maximum(c.ellipse(kx+7.5, ky+39, 9.4, 8.6), c.stroke([(kx+7.5, ky+31), (kx+9.5, ky+20), (kx+7, ky+8)], 1)); c.fill(c.blur(sh, .9), "#3d322e", .66)
c.solid(c.stroke([(kx, 148, 1.3), (kx+1.8, 154, 1.1), (kx+.6, 162.5, 1.5)]), [(0, "#33401a"), (.6, "#7d8f3c"), (1, "#d4da8c")], L, 1)
ch = c.poly([(kx+.4, ky-7.6), (kx+5.4, ky-9), (kx+9.6, ky-4.4), (kx+9.4, ky+3), (kx+4.6, ky+8.8), (kx-.4, ky+9.8), (kx-5.6, ky+8), (kx-9.6, ky+2.2), (kx-9.4, ky-4.8), (kx-5, ky-9)], True)
c.solid(ch, [(0, "#2e0408"), (.35, "#7f0d14"), (.65, "#c9202a"), (.88, "#ee5a4e"), (1, "#ff9c86")], L, 9.5, bump=c.bump(kx, ky, 8, 8, 3)-c.bump(kx+.4, ky-9, 3, 2.4, 2.4))
c.fill(c.blur(c.ellipse(kx-4, ky-3.8, 2.2, 1.5, -40), .35), "#fff4ea", .95); c.fill(c.blur(c.stroke([(kx+7, ky+2.6, .6), (kx+4, ky+6.6, 1.1), (kx-.4, ky+7.8, .6)]), .5), "#ff8c78", .5)
c.fill(c.stroke([(kx+.6, 162.5, 1.4), (kx+.5, ky-6.8, 1.5)]), "#5e6a28")
c.save("sistine", colors=72, dither=0)
