"""Poetry of America, The Cosmic Athletes (1943) uzerine: iki futbolcu, sise ve telefon, kara leke, kule, saat, sarkan Afrika."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(204, 276, seed=17); L = np.array([-.60, -.52, .60]); H = 190
def cast(m, dx, dy, r, k): c.mul(c.blur(c.shift(m, dx, dy), r)*k, .15)
# ---- gok, col, kayalar ----
w = (c.noise(8, 50)-.5)*22
c.fill(np.ones_like(c.X), c.ramp((c.Y+w)/H, [(0, "#2f5f80"), (.3, "#5f8f9c"), (.6, "#a9bfa6"), (.82, "#ead79c"), (1, "#f8dc8c")]))
n = c.noise(4, 30); c.fill(np.clip((n-.58)*3, 0, 1)*(c.Y < H-10), "#f7ecca", .5)
RK = [(0, "#5a3222"), (.35, "#a0643a"), (.62, "#d39a58"), (.85, "#f3cd86"), (1, "#fff0b8")]
for pts, hz in (([(-9, 178), (12, 176), (15, 166), (34, 165), (38, 177), (60, 181), (110, 184), (146, 181), (150, 170), (158, 169), (176, 170), (181, 179), (215, 176)], .55), ([(-9, 170), (4, 166), (10, 172), (19, 170), (26, 179), (40, 183), (70, 187), (140, 188), (170, 184), (182, 175), (190, 178), (198, 168), (215, 165)], .15)):
    m = c.poly(list(curve(pts, n=6))+[(215, 194), (-9, 194)]); c.solid(m, RK, L, 7, bump=c.noise(4, 1.6)*7+c.noise(1.2, 2)*1.6); c.fill(m, "#ecd296", hz)
c.vgrad(H, 276, [(0, "#eac681"), (.12, "#d3a35c"), (.5, "#a8733c"), (1, "#5f3b20")]); g = (c.Y > H).astype(float); c.px *= 1+((c.noise(.7, 7)-.5)*.2*g)[..., None]
# ---- kule ----
TX = 101; b = [(TX-12, 197), (TX-8.4, 26), (TX, 15), (TX+8.4, 26), (TX+12, 197)]
c.fill(c.blur(c.poly([(TX-10, 197), (TX+12, 196), (TX+130, 210), (TX+130, 219)]), 1.2)*g, "#3c2316", .55)
n = c.noise(.8)*.35+c.noise(3, 2)*.3
c.fill(c.poly([(TX-12, 197), (TX-8.4, 26), (TX+3, 27), (TX+4, 198)]), c.ramp(n+.2, [(0, "#4a2e25"), (1, "#a87048")])); c.fill(c.poly([(TX+4, 198), (TX+3, 27), (TX+8.4, 26), (TX+12, 197)]), c.ramp(n, [(0, "#1e1315"), (1, "#54342c")]))
c.fill(c.poly([(TX-9.6, 27), (TX, 14), (TX+3.4, 28)]), "#bb7f50"); c.fill(c.poly([(TX+3.4, 28), (TX, 14), (TX+9.6, 26.6)]), "#3a2420")
for y in range(70, 196, 13): c.fill(c.stroke([(TX-9.4-(y-26)*.02, y), (TX+3.5, y+.6), (TX+9.4+(y-26)*.02, y)], .5, False), "#24161a", .5)
ck = c.ellipse(TX-1.5, 37, 8.6, 9); cast(ck, 1.5, 1.5, .8, .6); c.solid(ck, [(0, "#4a2c10"), (.6, "#b07a34"), (1, "#f6d98a")], L, 2); c.fill(c.ellipse(TX-1.5, 37, 7, 7.4), "#f5ebcc")
c.fill(np.maximum.reduce([c.ellipse(TX-1.5+np.sin(a)*5.6, 37-np.cos(a)*6, .6, .6) for a in np.arange(12)*np.pi/6]), "#2a1d18"); c.fill(np.maximum(c.stroke([(TX-1.5, 37), (TX+1.6, 34)], 1.1, False), c.stroke([(TX-1.5, 37), (TX-3.6, 32)], .8, False)), "#1a1214")
# ---- sarkan Afrika derisi ----
af = [(.22, .03), (.36, .02), (.50, 0), (.54, .08), (.62, .11), (.70, .07), (.82, .10), (.87, .24), (.93, .37), (.97, .43), (1.09, .41), (1.05, .52), (.93, .67), (.89, .78), (.91, .90), (.81, 1.02), (.77, 1.13), (.67, 1.25), (.52, 1.29), (.47, 1.18), (.42, 1.0), (.45, .86), (.38, .73), (.38, .62), (.29, .57), (.14, .60), (.04, .51), (-.02, .40), (.02, .26), (.11, .14)]
A = [(TX-20+x*38, 50+y*39+1.6*np.sin(x*7)) for x, y in af]; m = c.poly(A, True)
pg = np.maximum(c.stroke([(TX-7, 43, 2), (TX-9, 50, 3.6), (TX-10, 55, 5)]), c.stroke([(TX+4.6, 43, 2), (TX+7, 50, 3.6), (TX+7, 56, 5)])); m = np.maximum(m, pg); cast(m, 4, 4, 2, .7)
fd = np.sin((c.X-TX)*.62+np.sin(c.Y*.09)*2.2)*1.0*np.clip((c.Y-44)/20, .3, 1)+c.noise(3, 1.6)*2.4
c.solid(m, [(0, "#3a1d12"), (.35, "#87502c"), (.6, "#c08848"), (.85, "#eac184"), (1, "#fff0c6")], L, 3.4, bump=fd)

# ---- oyuncular ----
def player(X0, Y0, k, s, J, skin, helm, trim):
    T = lambda q: [(X0+u*s*k, Y0+v*k)+tuple(t*k for t in r) for u, v, *r in q]; P = lambda q, sm=True: c.poly(T(q), sm)
    al = [np.zeros_like(c.X)]; N = c.noise(5*k, 2*k)
    def put(m, st, r, b=None, sh=0): 
        if sh: cast(m*1, 1.6*k, 2*k, 1.1*k, sh)
        c.solid(m, st, L, r*k, bump=b); al.append(m); return m
    PT = [(0, "#3f2b1a"), (.35, "#8c6a42"), (.6, "#c6a26a"), (.85, "#ecd6a2"), (1, "#fffbe2")]; SHO = [(0, "#0c0808"), (.6, "#33221c"), (1, "#8d6a50")]
    def leg(hx, kx, ky, fx, fy, dk):
        st = c.stroke(T([(kx, ky-2, 9.4), (kx-1.6+(fx-kx)*.25, ky+11, 10), (fx-(fx-kx)*.25, fy-14, 6.4), (fx, fy-3, 5.4)])); put(st, J, 4, np.sin(c.Y*1.25/k)*.28*k)
        for j in (0, 1): c.fill(c.stroke(T([(fx-6+(kx-fx)*.45, fy-18-j*5, 2), (fx+7+(kx-fx)*.45, fy-18-j*5, 2)]), smooth=False)*st, trim, .85)
        put(P([(fx-4.4, fy-6), (fx+2.6, fy-6.4), (fx+6, fy-3), (fx+12, fy-.6), (fx+12.6, fy+2), (fx-4.6, fy+2)]), SHO, 2.4)
        br = c.poly(T([(hx-10, -10), (hx+10, -10), (hx+11.6, 6), ((hx+kx)/2+11, ky*.62), (kx+7.4, ky-1), (kx+5.8, ky+4), (kx-5.8, ky+4), (kx-7.4, ky-1), ((hx+kx)/2-11, ky*.62), (hx-11, 6)]), True)
        put(br, PT, 7, np.sin(((c.X-X0)*s/k-(hx+(kx-hx)*(c.Y-Y0)/k/ky))*1.05)*.55*k+N*1.6*k, .5)
        if dk: c.mul(np.maximum(st, br), .72)
        c.fill(c.stroke(T([(kx-6, ky+1.6, 1.6), (kx, ky+3, 1.8), (kx+6, ky+1.6, 1.6)])), trim)
    # yerdeki golge
    for fx, fy in ((-17, 74), (13, 79)):
        a = T([(fx, fy)])[0]; c.fill(c.blur(c.stroke([(a[0]-2, a[1]+1, 5*k), (a[0]+30, a[1]+4, 7*k), (a[0]+90, a[1]+10, 10*k)], smooth=False), 1), "#2c1810", .6)
    # arka kol belde
    ab = [(-18, -61), (-30, -42), (-17, -23)]
    put(c.stroke(T([(*ab[1], 6.4), (-24, -31, 5.6), (*ab[2], 4.6)])), skin, 3); put(P([(-20, -25), (-13, -24.6), (-9, -20), (-12, -16.6), (-18, -18), (-21, -21)]), skin, 2)
    leg(-6, -12, 34, -17, 74, True); leg(6, 11, 36, 13, 79, False)
    # govde: dolgulu forma
    to = P([(-6, -73), (6, -73), (17, -69), (22, -61), (20, -48), (16, -34), (13, -20), (15, -8), (6, -4), (-8, -4), (-15, -8), (-13, -20), (-16, -34), (-20, -48), (-22, -61), (-17, -69)])
    put(to, J, 11, c.bump(*T([(8, -54)])[0], 9*k, 9*k, 4*k)+c.bump(*T([(-9, -54)])[0], 8*k, 9*k, 3*k)+N*2.6*k)
    c.fill(c.stroke(T([(2, -70, .9), (3, -46, .9), (1.4, -20, .9)]))*to, "#1d1211", .6)
    for y in range(-66, -20, 7): c.fill(np.maximum(c.stroke(T([(-1.4, y, 1), (6, y+4, 1)]), smooth=False), c.stroke(T([(6, y, 1), (-1.4, y+4, 1)]), smooth=False))*to, trim, .9)
    c.fill(c.stroke(T([(-15, -10, 3), (0, -7, 3.2), (15, -10, 3)]))*to, "#3a2018"); c.fill(P([(-1, -10.4), (5, -10.4), (5, -5.4), (-1, -5.4)], False), "#d6a850")
    # boyun ve bas
    put(c.stroke(T([(0, -70, 10), (2, -82, 8.6)])), skin, 4); c.mul(c.blur(c.ellipse(*T([(4, -78)])[0], 6*k, 2.4*k), .8)*c.stroke(T([(0, -70, 10), (2, -82, 8.6)])), .5)
    put(c.stroke(T([(-8, -72, 3), (0, -69.4, 3.4), (9, -72, 3)])), [(0, "#6b5644"), (.5, "#d8c6a8"), (1, "#ffffff")], 1.6)
    put(c.poly(T([(-4, -100), (4, -103), (11, -99), (13.4, -91), (12.6, -84), (9, -78.6), (4.4, -77.4), (-1, -81), (-4.6, -90)]), True), skin, 8)
    hl = P([(12.4, -97), (9, -104), (1, -107), (-7, -103), (-10, -95), (-8.4, -86), (-4, -80.6), (0, -81.6), (1, -88), (4, -94.6), (9, -96.4)]); cast(hl, .8*k, 1.6*k, .7*k, .5); c.solid(hl, helm, L, 6*k)
    for q in ([(9, -103, 1.2), (0, -100, 1.2), (-9, -97, 1.2)], [(-2, -106, 1.2), (-4, -96, 1.2), (-3, -84, 1.2)]): c.fill(c.stroke(T(q))*hl, "#2a1610", .7)
    c.solid(c.ellipse(*T([(-3, -90)])[0], 2.6*k, 3.2*k), helm, L, 1.6*k); c.fill(c.ellipse(*T([(-3, -90)])[0], 1*k, 1.3*k), "#1a0e0a")
    # on kol: ortuyu tutar; kabarik omuz
    fa = [(18, -60), (25, -42), (33, -27)]
    put(c.stroke(T([(24, -45, 6.8), (29, -35, 6), (33, -27, 4.6)])), skin, 3, None, .5)
    for (sx, sy), (ex, ey) in ((fa[0], fa[1]), (ab[0], ab[1])):
        a = np.degrees(np.arctan2((ey-sy), (ex-sx)*s)); px, py = T([((sx*.62+ex*.38), sy*.62+ey*.38)])[0]; pf = c.ellipse(px, py, 13.4*k, 9.4*k, a); u = (c.X-px)*np.sin(np.radians(a))-(c.Y-py)*np.cos(np.radians(a))
        put(pf, J, 7, np.cos(u*1.5/k)*.6*k, .55); c.fill(pf*np.clip(np.cos(u*1.5/k)*3-1.9, 0, 1), trim, .75)
        cf = T([(ex-3, ey-2.6*np.sign(1)), (ex+3.4, ey+.4)]); q = c.stroke([(*cf[0], 3.6*k), (*cf[1], 3.6*k)], smooth=False); put(q, [(0, "#6b5644"), (.5, "#d8c6a8"), (1, "#ffffff")], 1.6)
    return np.maximum.reduce(al), T
RED = [(0, "#2a0808"), (.35, "#6e1c18"), (.6, "#a93a2a"), (.85, "#dd7a52"), (1, "#ffcf9e")]; BLU = [(0, "#0c1424"), (.35, "#25405c"), (.6, "#446c88"), (.85, "#86abb4"), (1, "#dcebdc")]
S1 = [(0, "#4a2a1c"), (.35, "#99664a"), (.6, "#cf9c74"), (.85, "#f0cba0"), (1, "#fff2d6")]; S2 = [(0, "#120a09"), (.35, "#3a2118"), (.6, "#643c29"), (.85, "#9c6a49"), (1, "#dcae82")]
HM = [(0, "#200f09"), (.4, "#5e3219"), (.7, "#a2652f"), (.9, "#dba765"), (1, "#fff0c4")]
# sagdaki oyuncunun sirtindan cikan uzanti ve kucuk oyuncu
ex = c.poly([(152, 126), (164, 121), (176, 122), (188, 120.6), (196, 122), (197, 126), (190, 129), (178, 131), (168, 138), (156, 146)], True); c.solid(ex, BLU, L, 6, bump=c.noise(3, 3)*2)
def small(x, y, h):
    P = lambda q: [(x+u*h, y+v*h)+tuple(w*h for w in r) for u, v, *r in q]
    cast(c.ellipse(x+3, y, 7, 1.6), 1, .6, .6, .8)
    c.solid(c.stroke(P([(-.03, -.48, .13), (-.11, -.26, .11), (-.09, -.02, .07)])), RED, L, 2); c.solid(c.stroke(P([(.04, -.48, .13), (.13, -.30, .11), (.05, -.14, .07)])), RED, L, 2); c.solid(c.stroke(P([(-.13, -.01, .05), (-.02, -.01, .06)])), S2, L, 1)
    c.solid(c.stroke(P([(.08, -.72, .07), (.21, -.62, .06), (.13, -.50, .05)])), S2, L, 1.4); c.solid(c.poly(P([(-.13, -.78), (.12, -.78), (.09, -.46), (-.08, -.46)]), True), [(0, "#6b5644"), (.5, "#d8c08c"), (1, "#fff6d8")], L, 2.4)
    c.solid(c.stroke(P([(-.09, -.74, .08), (-.17, -.90, .065), (-.13, -1.08, .045), (-.13, -1.14, .02)])), S2, L, 1.4); c.solid(c.ellipse(x+.01*h, y-.88*h, .07*h, .09*h), S2, L, 2); c.solid(c.ellipse(x+.025*h, y-.92*h, .075*h, .065*h), HM, L, 2)
    c.solid(c.ellipse(x-.13*h, y-1.21*h, .125*h, .075*h, -18), HM, L, 2.4)
small(184, 122.6, 34)
a1, T1 = player(47, 186, .98, 1, RED, S1, HM, "#ecd49a"); a2, T2 = player(155, 184, .98, -1, BLU, S2, HM, "#efe2b8")
# ---- beyaz ortu, iki elin arasinda ----
h1, h2 = T1([(33, -26)])[0], T2([(33, -26)])[0]
cl = c.poly([(h1[0]-2, h1[1]-2), (h1[0]+6, h1[1]), (101, 164), (h2[0]-6, h2[1]), (h2[0]+2, h2[1]-2), (125, 178), (123, 204), (126, 232), (117, 236), (110, 230), (102, 238), (94, 231), (86, 237), (77, 230), (80, 204), (76, 180)], True); cast(cl, 4, 4, 2.4, .7)
u = (c.X-101)/(1+(c.Y-160)*.004); f = np.sin(u*.62+np.sin(c.Y*.05)*.9)*1.5*np.clip((c.Y-168)/30, 0, 1)+np.sin((c.Y-(c.X-101)**2*.035)*.75)*1.1*np.clip(1-(c.Y-160)/28, 0, 1)
WH = [(0, "#6a5a50"), (.35, "#b0a08a"), (.6, "#dfd3b8"), (.85, "#faf3de"), (1, "#ffffff")]; c.solid(cl, WH, L, 6, bump=f)
# ---- kara leke ----
bl = np.maximum.reduce([c.poly([(93, 156), (109, 156), (113, 164), (112, 174), (115, 182), (110, 190), (104, 187), (98, 193), (91, 186), (88, 177), (91, 167)], True)]+[c.stroke([(x, 176, w), (x+.6, y-6, w*.7), (x, y-1.6, w*.6), (x, y, w)]) for x, y, w in ((92, 206, 4), (98, 224, 5), (104, 211, 3.6), (110, 201, 3.4))])*cl
c.solid(bl, [(0, "#020202"), (.6, "#130d0e"), (.88, "#3c2c2a"), (1, "#c0a898")], L, 3, bump=f*.7)
# ---- eller ----
for T, S, s in ((T1, S1, 1), (T2, S2, -1)):
    h = c.poly(T([(30, -31), (35, -31), (40, -27), (40.6, -22), (36, -20.4), (31, -23), (29, -27)]), True); cast(h, 1, 1.4, .7, .5); c.solid(h, S, L, 2.4)
    for v in (-28.6, -26, -23.6): c.fill(c.stroke(T([(35.6, v, .5), (40, v+.8, .6)])), S[0][1], .7)
# ---- sise ve icine gecmis telefon ----
def bottle(x, y, k):
    pr = [(3.4, -55), (3.9, -53), (3.5, -51), (3.5, -47), (4.4, -40), (7.4, -33), (9.4, -26), (9, -20), (7.6, -14), (8, -8), (9, -3), (8.4, 0)]
    q = curve(pr, False, 8); m = c.poly([(x-a*k, y+b*k) for a, b in q]+[(x+a*k, y+b*k) for a, b in q[::-1]]); m = np.maximum(m, c.ellipse(x, y, 8.4*k, 1.7*k)); cast(m, 5, 3, 2, .6)
    rib = np.cos((c.X-x)*1.55/k)*.32*k*((c.Y > y-36*k)*(c.Y < y-24*k)+(c.Y > y-15*k)*(c.Y < y-1*k)); c.solid(m, [(0, "#0a0f0c"), (.35, "#1f3a30"), (.62, "#467261"), (.86, "#94bda4"), (1, "#f2fff0")], L, 7*k, bump=rib)
    c.fill(c.blur(m*np.clip((c.Y-(y-39*k))*3, 0, 1), .3)*m, "#2a120c", .66); c.fill(c.stroke([(x-3.4*k, y-39*k, .6), (x, y-38.4*k, .9), (x+3.6*k, y-39*k, .6)]), "#b57a50", .8)
    c.fill(c.blur(c.stroke([(x-1.8*k, y-50*k, .8), (x-2.2*k, y-41*k, 1.1), (x-5.4*k, y-31*k, 1.5), (x-5.6*k, y-21*k, 1.4), (x-4.8*k, y-10*k, 1)]), .3)*m, "#f4fff2", .85); c.fill(c.blur(c.stroke([(x+5.6*k, y-30*k, .6), (x+6.6*k, y-24*k, .9), (x+5.2*k, y-15*k, .5)]), .3)*m, "#a8d0b4", .6)
    c.solid(np.maximum(c.poly([(x-4.3*k, y-55*k), (x+4.3*k, y-55*k), (x+4.6*k, y-52.4*k), (x-4.6*k, y-52.4*k)]), c.ellipse(x, y-55*k, 4.3*k, 1.3*k)), [(0, "#4a3018"), (.6, "#c09a54"), (1, "#fff3c4")], L, 1.4)
bottle(101, 163, 1.16)
BK = [(0, "#040304"), (.5, "#17131a"), (.78, "#47404b"), (.93, "#a69fae"), (1, "#ffffff")]
tb = c.poly([(94, 148), (108, 148), (111, 155), (113, 163), (89, 163), (91, 155)], True); cast(tb, 2, 2, 1, .6); c.solid(tb, BK, L, 4)
hs = np.maximum.reduce([c.stroke([(90.6, 145, 3.4), (101, 142.4, 3.2), (111.4, 145, 3.4)]), c.ellipse(90, 147.4, 3.4, 3), c.ellipse(112, 147.4, 3.4, 3)]); cast(hs, .8, 1.6, .7, .7); c.solid(hs, BK, L, 1.8); d = c.ellipse(101, 155.6, 5, 4.4); c.solid(d, [(0, "#5a5048"), (1, "#efe6d2")], L, 1.6); c.fill(np.maximum.reduce([c.ellipse(101+np.sin(a)*3.4, 155.6-np.cos(a)*2.9, .62, .56) for a in np.arange(9)*.66+.4]), "#0d0a0c"); c.fill(c.ellipse(101, 155.6, 1.4, 1.2), "#17131a")
c.mul(np.clip((c.Y-250)/50, 0, 1), .55); c.save("poetry")
