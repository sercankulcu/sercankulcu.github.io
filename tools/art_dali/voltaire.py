"""Slave Market with the Disappearing Bust of Voltaire (1940) uzerine: sirti donuk kadin, kirmizi ortu, bust olan iki kadin, kemer, pazar halki, meyvelik."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 206, seed=13); L = np.array([-.55, -.55, .60])
def cast(m, dx, dy, r, k): c.mul(c.blur(c.shift(m, dx, dy), r)*k, .15)
WALL = [(0, "#3a2415"), (.3, "#7a5230"), (.55, "#ad7f4b"), (.8, "#d9b077"), (1, "#f6dcab")]
SK = [(0, "#3b2014"), (.35, "#87553a"), (.6, "#c08c64"), (.85, "#e6bf92"), (1, "#fbe6c4")]
WH = [(0, "#6b5644"), (.35, "#b09a7e"), (.6, "#ddcdb0"), (.85, "#f8efd8"), (1, "#ffffff")]
BL = [(0, "#0b0808"), (.5, "#221919"), (.8, "#4c3b36"), (1, "#8d7464")]
# ---- gok, uzak ova, tepeler ----
c.vgrad(0, 96, [(0, "#7f9493"), (.4, "#b9b79c"), (.75, "#e2cf9f"), (1, "#f4e2b0")])
n = c.noise(5, 22); c.fill(np.clip((n-.54)*4, 0, 1)*(c.Y < 88), "#f7ecca", .6)
hl = c.poly(list(curve([(196, 94), (212, 90), (224, 80), (233, 66), (241, 60), (249, 62), (256, 72), (266, 84), (280, 89), (299, 90)]))+[(299, 104), (196, 104)]); c.solid(hl, [(0, "#8a6444"), (.5, "#c09a68"), (1, "#f0d8a4")], L, 14, bump=c.noise(4)*3); c.fill(hl, "#e2cf9f", .22)
c.vgrad(92, 206, [(0, "#d6b47a"), (.15, "#c39a60"), (.5, "#94663a"), (1, "#4b2e1b")]); gr = (c.Y > 92).astype(float); c.px *= 1+((c.noise(.7, 7)-.5)*.2*gr)[..., None]
# ---- yikik duvar ve kemer ----
CX = 168
wl = c.poly([(62, 126), (62, 22), (70, 14), (80, 17), (90, 8), (104, 11), (118, 5), (136, 9), (152, 4), (170, 7), (186, 3), (200, 10), (210, 8), (217, 19), (213, 28), (220, 40), (216, 54), (221, 70), (217, 88), (222, 104), (219, 126)])
cast(wl, 7, 2, 3, .5); c.solid(wl, WALL, L, 5, bump=c.noise(1.2)*.7+c.noise(5, 7)*6+c.noise(14)*12)
def cracks(d):
    r = np.random.default_rng(3)
    for _ in range(16):
        x, y = r.uniform(66, 216), r.uniform(12, 90); a = r.uniform(0, 6.28)
        for _ in range(9):
            a += r.normal(0, .5); q = (x+np.cos(a)*2.2, y+np.sin(a)*2.2); d.line([x*SS, y*SS, q[0]*SS, q[1]*SS], fill=255, width=2); x, y = q
ck = c._draw(cracks)*wl; c.fill(c.shift(ck, .4, .5), "#e9c891", .5); c.fill(ck, "#3a2415", .6)
# kemer: ustu kafatasi kubbesi olur
def arch(k): return c.poly([(CX-33*k, 122), (CX-35*k, 92), (CX-36.5*k, 72), (CX-35*k, 54), (CX-28*k, 38), (CX-16*k, 28.6), (CX, 25.4), (CX+16*k, 28.6), (CX+28*k, 38), (CX+35*k, 54), (CX+36.5*k, 72), (CX+35*k, 92), (CX+33*k, 122)], False)
rim = c.blur(arch(1.16), .4); c.solid(np.clip(rim, 0, 1)*wl, WALL, L, 5, bump=c.noise(1.4)*.7+c.noise(5)*4); c.fill(c.blur(arch(1.03), .8), "#4a2f1c", .75)
ar = arch(.98); c.fill(ar, c.ramp((c.Y-24)/80, [(0, "#d9d0b0"), (.45, "#f3e8c4"), (.8, "#ecd49a"), (1, "#c9a266")]))
c.fill(c.blur(ar*np.clip((c.Y-66)/20, 0, 1), 1), "#5a3a22", .72)   # kemerin golgeli alt yarisi
# ---- insanlar ----
def folk(x, y, h, robe, skin="#7c4a30", turban=None, arm=None, lean=0, a=1.):
    P = lambda q: [(x+u*h, y+v*h)+tuple(w*h for w in r) for u, v, *r in q]
    c.fill(c.blur(c.poly(P([(-.1, -.02), (.12, -.02), (.62, .06), (.5, .1)])), .5), "#3a2114", .55*a)
    b = c.poly(P([(-.05+lean, -.84), (.05+lean, -.84), (.13, -.79), (.15, -.62), (.105, -.5), (.13, -.25), (.17, 0), (.05, .015), (-.06, .01), (-.17, 0), (-.13, -.25), (-.10, -.5), (-.15, -.62), (-.13, -.79)]), True)
    st = [(0, "#1d120d"), (.4, robe[0]), (.75, robe[1]), (1, "#fff2d0")]; m = b
    if arm: ar = c.stroke(P(arm)); c.solid(ar, st, L, max(.05*h, 1))
    c.solid(b, st, L, .13*h, bump=np.sin((c.X-x)*9/h**.9)*.018*h)
    if h > 20:
        mt = c.poly(P([(-.13, -.8), (-.02, -.83), (.10, -.62), (.15, -.36), (.12, -.10), (.02, -.16), (-.04, -.42), (-.12, -.6)]), True)*b; c.mul(c.blur(c.shift(mt, 1, 1.4), .8)*b, .55); c.solid(mt, [(0, "#4a2e1c"), (.5, robe[1]), (1, "#ffefcc")], L, .06*h, bump=np.sin(((c.X-x)*1.3+(c.Y-y)*.5)*14/h)*.014*h)
        c.fill(c.stroke(P([(-.10, -.49, .035), (0, -.47, .04), (.10, -.49, .035)]))*b*(1-mt), "#d9b070")
        for q in (-.07, .06): c.fill(c.ellipse(x+q*h, y+.012*h, .045*h, .018*h), "#2a1610")
    hd = c.ellipse(x+lean*h, y-.90*h, .062*h, .078*h); c.fill(hd, skin); c.fill(c.shift(hd, -.03*h, 0)*hd, "#c8946a", .5)
    if turban: c.fill(np.maximum(c.ellipse(x+lean*h, y-.965*h, .082*h, .05*h), c.ellipse(x+lean*h, y-.99*h, .055*h, .04*h)), turban)
for x, y, h, rb, tb in ((231, 101, 9, ("#7a5a40", "#c9a878"), None), (238, 102, 10, ("#54352a", "#96644a"), "#e8d8b0"), (264, 100, 8, ("#6a5a4a", "#b09a78"), None), (271, 101, 9, ("#7c3a26", "#bb6a44"), "#d8c49a"), (252, 99, 7, ("#54402e", "#94784e"), None), (33, 101, 9, ("#54352a", "#96644a"), "#e0c89a"), (45, 100, 8, ("#7a5a40", "#c9a878"), None)): folk(x, y, h, rb, turban=tb)
folk(228, 143, 46, ("#6a2c1c", "#b45e3a"), turban="#ead9b0", arm=[(-.1, -.76, .10), (-.24, -.62, .08), (-.36, -.68, .06)])
folk(248, 138, 41, ("#4c3a2c", "#8f7452"), turban="#b9583a", arm=[(.1, -.76, .10), (.2, -.55, .08), (.1, -.42, .06)])
folk(109, 139, 42, ("#54412f", "#a08458"), turban="#d9c08a", arm=[(.1, -.76, .10), (.24, -.66, .08), (.33, -.74, .06)])
folk(90, 135, 37, ("#74402a", "#b87a4c"), turban=None)
# ---- bust: once tas yuz, sonra yuzu kuran iki kadin ----
ST = [(0, "#4a3020"), (.3, "#8f6d4c"), (.55, "#c9aa80"), (.8, "#efdcb4"), (1, "#fffbe8")]
fc = c.poly([(CX, 25.6), (CX-16, 28.8), (CX-27.6, 38), (CX-34, 54), (CX-34, 70), (CX-30, 82), (CX-28, 94), (CX-24, 106), (CX-17, 117), (CX-15, 124), (CX-16, 136), (CX-22, 150), (CX+22, 150), (CX+16, 136), (CX+15, 124), (CX+17, 117), (CX+24, 106), (CX+28, 94), (CX+30, 82), (CX+34, 70), (CX+34, 54), (CX+27.6, 38), (CX+16, 28.8)], True)
cast(fc, 4, 1, 2, .5); B = c.bump
b = sum(-B(CX+q*13.4, 73, 8.6, 7.4, 7)+B(CX+q*13, 63, 11, 3, 1.8)+B(CX+q*19, 87, 8, 7, 5)-B(CX+q*19, 104, 5, 9, 4.6)-B(CX+q*8.4, 97, 1.8, 6, 1.6, q*-24)+B(CX+q*4.4, 94, 2.6, 2.4, 1.5) for q in (-1, 1))
b = b+B(CX, 82, 3, 15, 5.4)+B(CX, 93, 3.6, 4, 3.4)-B(CX, 98.6, 6, 1.6, 1.6)+B(CX, 101.4, 9, 2, 1.7)-B(CX, 104.4, 10, 1, 2)+B(CX, 107.6, 7, 2, 1.6)-B(CX, 111.4, 7, 1.4, 1.4)+B(CX, 118, 7.4, 5, 5)-B(CX, 127, 13, 3.4, 4)+sum(-B(CX, y, 17, .8, .55) for y in (47, 52.6, 58))
c.solid(fc, ST, L, 20, bump=b); c.fill(fc*np.clip((60-c.Y)/28, 0, 1), c.ramp((c.Y-24)/40, [(0, "#d9d0b0"), (1, "#f0e2ba")]), .42)
c.mul(c.blur(c.stroke([(CX-11, 102.6, .5), (CX-6, 104.6, 1.2), (CX, 104.8, 1.3), (CX+6, 104.6, 1.2), (CX+11, 102.6, .5)]), .3), .35)
def lady(s):
    """bas = goz cukuru, yaka = elmacik kemigi, siyah elbise = cokuk yanak, etek = boynun yani."""
    T = lambda q: [(CX+u*s, v)+tuple(w) for u, v, *w in q]; x = CX+13.4*s
    dr = c.poly(T([(11, 90), (17, 87), (25, 90), (28.4, 97), (26, 106), (20.6, 113), (22, 124), (25, 138), (26, 151), (15, 152), (14, 138), (13.4, 122), (12.6, 113), (14, 104), (12, 97)]), True)
    c.solid(dr, [(0, "#0d0808"), (.45, "#2a1d1b"), (.75, "#5c463c"), (1, "#a58a70")], L, 6, bump=np.sin((c.X-CX)*1.5)*.3*(c.Y > 113)+c.noise(4, 2)*1.6)
    c.fill(c.stroke(T([(12.8, 113, 1.6), (17, 114.4, 1.7), (21, 113, 1.4)]))*dr, "#c9a878", .9)
    # kollar one uzanir, eller agzin kosesinde bulusur
    ar = c.stroke(T([(25, 96, 4.6), (23, 104, 4.4), (16.6, 106.4, 3.6), (11.6, 104.6, 2.6)])); c.solid(ar, [(0, "#0d0808"), (.45, "#33241f"), (.75, "#6f564a"), (1, "#b79c80")], L, 2.4); c.solid(c.stroke(T([(14.6, 106, 3.6), (12.8, 105.2, 3.4)]), smooth=False), WC, L, 1.4); c.solid(c.stroke(T([(11.4, 104.6, 2), (8, 104.4, 1.5), (4.6, 104.9, .8)])), SK, L, 1)
    cl = c.poly(T([(8.4, 82.6), (11.6, 79.4), (16, 79.6), (21, 81.6), (26.6, 86), (28, 91), (24, 93.4), (19, 95), (13.6, 95.4), (9.6, 92.4), (7.6, 87)]), True); c.mul(c.blur(c.shift(cl, 1, 1.8), 1)*np.maximum(dr, fc), .5); c.solid(cl, WC, L, 6, bump=B(CX+18*s, 87, 7, 5.6, 3.6)+np.sin(np.arctan2(c.Y-79, c.X-x)*13)*.22)
    c.fill(c.stroke(T([(8.4, 87.6, .4), (10.4, 92, .6), (14, 94.2, .6), (19, 93.8, .6), (24, 92.2, .6), (27, 90, .4)])), "#a58a6c", .8)
    c.solid(c.stroke(T([(13.6, 77, 3.6), (14, 81.6, 4)]), smooth=False), SK, L, 1.6)
    hr = c.poly(T([(6.6, 73), (7.4, 67.6), (12, 65), (17.4, 66), (20.4, 70.4), (20, 76), (17, 79.4), (12, 79.6), (8, 77.6)]), True); c.solid(hr, [(0, "#120b0a"), (.5, "#33211b"), (.8, "#6b4a38"), (1, "#b38c68")], L, 3.4, bump=np.sin(c.X*2.2)*.18)
    fx = x-1.6*s; f = c.ellipse(fx, 73.2, 3.7, 4.7, 10*s); c.solid(f, SK, L, 3.4, bump=B(fx-.4*s, 74, .9, 2, .8)); c.fill(c.stroke([(fx-2.4, 72.4), (fx-.9, 72.5)], .8), "#2a1610"); c.fill(c.stroke([(fx+.9, 72.5), (fx+2.4, 72.4)], .8), "#2a1610"); c.fill(c.stroke([(fx-1, 75.9), (fx+1, 75.9)], .6), "#8a3a28")
    c.solid(c.stroke(T([(7.6, 68.4, 1), (12, 65.4, 2.2), (17.6, 66.2, 2), (20.4, 70, 1)])), WC, L, 1)
WC = [(0, "#7a6048"), (.35, "#b79b76"), (.6, "#e0caa0"), (.85, "#f8eccc"), (1, "#fffdf0")]
lady(-1); lady(1)
# bustun kaidesi
for y0, y1, w in ((150, 155, 21), (155, 170, 15), (170, 176, 23)):
    m = c.poly([(CX-w, y0), (CX+w, y0), (CX+w, y1), (CX-w, y1)]); c.fill(m, c.ramp((c.X-CX+w)/(2*w), [(0, "#a07a52"), (.25, "#ecd2a2"), (.6, "#b48a5c"), (1, "#54361f")])); c.fill(c.stroke([(CX-w, y0+.4), (CX+w, y0+.4)], .8, False), "#fbe8c0", .7); c.fill(c.stroke([(CX-w, y1), (CX+w, y1)], 1, False), "#3a2114", .6)
# ---- masa ve kirmizi ortu ----
tp = c.poly([(40, 172), (236, 170), (299, 182), (299, 210), (-9, 210), (-9, 196)])
RD = [(0, "#24060a"), (.35, "#5e1416"), (.6, "#96281f"), (.82, "#cc5636"), (1, "#f6a56c")]
fo = np.sin(c.X*.11+c.Y*.22+c.noise(9, 16)*9)*1.8+c.noise(6, 16)*8
c.solid(tp, RD, L, 7, bump=fo); cast(c.poly([(CX-23, 170), (CX+23, 170), (CX+23, 176), (CX-23, 176)]), 9, 3, 2, .8)
for y0, y1, w in ((170, 176, 23),):
    m = c.poly([(CX-w, y0), (CX+w, y0), (CX+w, y1), (CX-w, y1)]); c.fill(m, c.ramp((c.X-CX+w)/(2*w), [(0, "#a07a52"), (.25, "#ecd2a2"), (.6, "#b48a5c"), (1, "#54361f")])); c.fill(c.stroke([(CX-w, y0+.4), (CX+w, y0+.4)], .8, False), "#fbe8c0", .7)
# ---- meyvelik ----
FX = 244; G = [(0, "#4a3226"), (.4, "#97795c"), (.65, "#cfb48c"), (.85, "#f4e2ba"), (1, "#ffffff")]
ft = c.ellipse(FX, 188, 15, 3.8); cast(ft, 7, 2, 1.6, .85); c.solid(ft, G, L, 3); st = c.poly([(FX-3.4, 166), (FX+3.4, 166), (FX+2, 176), (FX+8, 187), (FX-8, 187), (FX-2, 176)], True); c.solid(st, G, L, 4)
bw = c.poly([(FX-28, 156), (FX+28, 156), (FX+23, 163), (FX+12, 168), (FX, 169.4), (FX-12, 168), (FX-23, 163)], True); cast(bw, 3, 3, 2, .5); c.solid(bw, G, L, 7); c.fill(c.ellipse(FX, 156.4, 28, 3.6), "#f4e2ba"); c.fill(c.ellipse(FX, 156.6, 26, 2.7), "#33201a")
pr = c.poly([(FX-9, 132), (FX-5.6, 129.6), (FX-3, 133), (FX-1.4, 139), (FX+3.6, 145), (FX+4, 152), (FX-1, 157.6), (FX-9, 158.6), (FX-16.4, 156), (FX-18, 149), (FX-14.6, 142), (FX-11, 138)], True); cast(pr, 3, 1, 1.4, .5); c.solid(pr, [(0, "#4a3010"), (.4, "#9a7428"), (.65, "#d0a848"), (.88, "#f2da8c"), (1, "#fffbdc")], L, 9); c.fill(c.stroke([(FX-7, 130, 1.4), (FX-5, 124, 1)]), "#2c1a0c")
ap = c.poly([(FX+3, 146), (FX+9, 143.6), (FX+13, 145), (FX+18, 143.8), (FX+22, 148), (FX+21.4, 154), (FX+16, 158.4), (FX+8, 158.4), (FX+2.4, 153)], True); cast(ap, 2, 1, 1, .5); c.solid(ap, [(0, "#2a0a10"), (.45, "#73262e"), (.75, "#b65b4c"), (1, "#f6c49c")], L, 8, bump=-c.bump(FX+13, 145, 2.2, 5, 2.2)); c.fill(c.stroke([(FX+13, 146.4, .9), (FX+14.6, 141.4, .8)]), "#2c1a0c")
c.fill((c.Y > 156.8)*c.ellipse(FX, 156.4, 28, 3.6), c.ramp((c.X-FX+28)/56, [(0, "#fffaf0"), (.5, "#e0c79c"), (1, "#8f7054")]))
# ---- soldaki kadin: arkadan, turban, omuzlari ortulu ----
SH = [(0, "#1d1420"), (.35, "#46384a"), (.62, "#857382"), (.85, "#cbb7b0"), (1, "#f8ead6")]
bk = c.poly([(-9, 214), (-9, 128), (2, 121), (14, 116), (24, 114), (36, 115), (50, 119), (62, 126), (69, 136), (74, 148), (78, 160), (84, 170), (78, 181), (66, 186), (62, 196), (60, 214)], True)
cast(bk, 8, 3, 4, .75)
dp = (np.sin(np.hypot(c.X-52, c.Y-108)*.33+c.noise(10)*5)*1.5+np.sin(c.X*.12-c.Y*.05+c.noise(12)*7)*2.6)*np.clip((c.Y-118)/14, 0, 1)
fa = c.stroke([(74, 168, 10), (88, 176, 8.4), (102, 178, 7), (110, 176.6, 6)]); cast(fa, 2, 3.4, 1.6, .8); c.solid(fa, SK, L, 4); hnd = c.poly([(107, 173.6), (115, 172.6), (124, 175), (130, 178.6), (128, 180.4), (118, 180.6), (109, 180.4)], True); cast(hnd, 1.6, 2, 1, .7); c.solid(hnd, SK, L, 3); c.fill(c.stroke([(116, 177.4, .4), (128, 179.2, .5)]), "#6a3a26", .7)
nk = c.poly([(20, 92), (38, 90), (40, 104), (46, 117), (34, 124), (18, 122), (20, 108)], True); c.solid(nk, SK, L, 8)
c.solid(bk, SH, L, 16, bump=dp+c.bump(46, 140, 16, 20, 6)-c.bump(26, 160, 5, 40, 4)); c.fill(c.stroke([(10, 118.6, .5), (24, 122, 1.4), (38, 120.6, 1.4), (50, 119.6, .5)]), "#2a1d2a", .55)
hd = c.poly([(16, 76), (30, 66), (44, 68), (49, 76), (50, 83), (53.4, 88.4), (50.6, 90.6), (51, 94), (48.6, 98), (42, 101), (32, 98), (20, 92)], True); cast(hd*1, 0, 4, 2, .0); c.mul(c.blur(c.shift(hd, 0, 4), 1.6)*nk, .5); c.solid(hd, SK, L, 7)
c.solid(c.ellipse(33.6, 86, 2.6, 4.2, 10), SK, L, 2, bump=-c.bump(33.6, 86, 1.4, 2.4, 1.6)); c.fill(c.stroke([(47, 82.6, .5), (49.8, 82, .8)]), "#2a1610")
tu = c.poly([(10, 84), (7, 70), (12, 57), (24, 49), (38, 49), (48, 56), (51.6, 66), (50.6, 75), (44, 73), (36, 77), (28, 84), (20, 91), (13, 91)], True); cast(tu*1, .6, 2.4, 1, .45)
q = np.hypot(c.X-20, (c.Y-88)*1.15); c.solid(tu, [(0, "#4c3322"), (.35, "#9a7448"), (.62, "#d3ad72"), (.86, "#f4dcaa"), (1, "#fffbe8")], L, 12, bump=np.sin(q*.85)*.75)
kn = c.poly([(6, 88), (12, 84), (19, 87), (20, 94), (14, 98), (7, 95)], True); cast(kn, 1, 1.6, 1, .5); c.solid(kn, [(0, "#4c3322"), (.5, "#bd955e"), (1, "#fbe8bc")], L, 4, bump=np.sin(c.Y*1.6)*.4)
c.mul(np.clip((c.Y-184)/44, 0, 1), .5); c.save("voltaire")
