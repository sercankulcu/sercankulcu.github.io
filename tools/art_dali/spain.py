"""Spain (1938) uzerine: colde cekmeceli dolaba yaslanan kadin; basi ve govdesi kucuk atlilardan, aslanlardan olusur. Durus bizim."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(216, 288, seed=9); L = np.array([-.62, -.52, .58]); L /= np.linalg.norm(L); H = 132

# ---- gok, col ----
wv = (c.noise(6, 60)-.5)*22
c.fill(np.ones_like(c.X), c.ramp((c.Y+wv*(c.Y < H))/H, [(0, "#6d8a8a"), (.35, "#9dac9b"), (.7, "#cec59c"), (1, "#ead49a")]))
c.vgrad(H, 288, [(0, "#e3c583"), (.08, "#d0a964"), (.35, "#b98c4b"), (.7, "#96693a"), (1, "#6b4629")])
hill = c.poly(list(curve([(0, 129), (24, 126.5), (48, 129.5), (90, 131), (140, 130), (172, 126.5), (196, 128), (216, 125)]))+[(216, H+.6), (0, H+.6)]); c.fill(hill, "#c3aa78")
c.px *= 1+((c.noise(.7, 9)-.5)*.16*(c.Y > H)*np.clip((c.Y-H)/30, .2, 1))[..., None]

# ---- kucuk figurler: her biri kendi penceresinde cizilir ----
DARK = [(0, "#1c100c"), (.4, "#4a2c1c"), (.7, "#835436"), (1, "#c99a68")]
RUST = [(0, "#38170e"), (.4, "#7c3c22"), (.7, "#b56c40"), (1, "#eeb884")]
PALE = [(0, "#6b4c36"), (.35, "#a98a66"), (.65, "#dcc7a0"), (1, "#fff6dc")]
GREY = [(0, "#2e2c2c"), (.4, "#625a50"), (.7, "#9c8f7a"), (1, "#dcd0b0")]
LION = [(0, "#4a2a10"), (.4, "#94602a"), (.7, "#cf9a4c"), (1, "#f8dc98")]
MANE = [(0, "#2a140a"), (.5, "#6e3d1a"), (1, "#b87c3c")]
def sprite(x, y, k, face, rot, fn, sq=1.):
    R = 21*k; x0, y0 = int(np.clip(x-R, 0, c.w-4)), int(np.clip(y-R, 0, c.h-4)); w, h = min(int(2*R)+1, c.w-x0), min(int(2*R)+1, c.h-y0)
    s = Canvas(w, h, 3); sl = np.s_[y0*SS:(y0+h)*SS, x0*SS:(x0+w)*SS]; s.px = c.px[sl].copy(); a = np.radians(rot)
    def T(p):
        out = []
        for q in p:
            u, v = q[0]*face*k, q[1]*k*sq; out.append((x-x0+u*np.cos(a)-v*np.sin(a), y-y0+u*np.sin(a)+v*np.cos(a))+tuple(t*k for t in q[2:]))
        return out
    fn(s, lambda *ps: np.maximum.reduce([s.stroke(T(p), smooth=len(p) > 2) for p in ps]), k); c.px[sl] = s.px
def horse(coat, cloth, arm=0, rider=True, pose=0):
    def fn(s, S, k):
        so = lambda m, st, r: s.solid(m, st, L, r*k)
        near = [[(-6, 1.5, 3), (-10.5, 4, 1.8), (-14, 2.4, 1.3)], [(6, .5, 4.4), (9.5, 5, 2.1), (14, 8.5, 1.4)]] if pose == 0 else [[(-6, 1.5, 3), (-10, 2, 1.8), (-11, 7, 1.3)], [(6, .5, 4.4), (4.5, 6, 2.1), (8, 11, 1.4)]]
        far = [[(-5, 2, 2.6), (-8, 6.6, 1.6), (-5, 9, 1.2)], [(5, 2, 3), (5.5, 7, 1.8), (10, 10.5, 1.2)]]
        body = S([(-5.4, -.4, 6.4), (0, .6, 5.8), (5.4, -.6, 6.8)], [(-5.6, -1.6, 5.4), (-9, -6, 3.9), (-10.6, -9, 3)], [(-10.2, -9, 3.2), (-13, -6.8, 2.4), (-14.8, -5.2, 1.8)], [(-10, -9.6, 1.2), (-9.6, -12, .5)])
        allm = np.maximum.reduce([body, S(*near)]); s.mul(s.blur(allm, .9*k), .42)
        so(S(*far), [(a, b) for (a, _), (_, b) in zip(coat, [coat[0], coat[0], coat[1], coat[2]])], 1.2)
        so(S([(8, -2.6, 2.2), (12, -4.4, 2.4), (16, -1.4, .8)]), DARK if coat is not DARK else RUST, 1.2)
        so(np.maximum(S(*near), body), coat, 2.6)
        s.fill(S([(-11, -10.6, 1.1), (-7.6, -7, 1.7), (-4.4, -3.4, 1)]), coat[0][1], .75)
        if rider:
            so(S([(1.5, -9, 2.6), (6, -9.4, 3.4), (10.5, -6.6, 1.2)]), cloth, 1.6)
            so(S([(0, -3, 3.2), (-2.4, 2, 2)]), GREY, 1.2); so(S([(.4, -3, 3.8), (-.8, -9, 4)]), cloth, 1.8)
            up = [[(-1, -8.4, 1.7), (-5.4, -9.4, 1.4)], [(-1, -8.6, 1.7), (-3.6, -14, 1.3)]][arm]
            so(S(up), PALE, .8); s.fill(S([[(-15, -11.4, .8), (4, -7.4, .8)], [(-9, -18, .5), (-3.4, -13.6, 1)]][arm]), "#f2e2b8" if coat is DARK else "#3a2415")
            so(S([(-1.6, -12, 3.3), (-1.65, -12.1, 3.3)]), PALE, 1.4); s.fill(S([(-.6, -13.4, 1.8), (.2, -12.6, 1.6)]), "#3a2014")
    return fn
def lion(s, S, k):
    so = lambda m, st, r: s.solid(m, st, L, r*k)
    body = S([(-6, 0, 6.4), (0, .8, 5), (7, 0, 6)], [(-7, 2, 3), (-10.6, 5, 2.4), (-14, 4.4, 2)], [(7, 1, 4), (9.6, 5.6, 2.6), (12.6, 8.4, 2)], [(-5, 2, 2.8), (-7, 7, 2.2), (-9.4, 8.6, 1.8)], [(6, 2, 3), (4.6, 7, 2.2), (7.4, 9.6, 1.7)])
    tail = S([(9, -1.4, 1.5), (14, -5, 1.2), (12.4, -10, 1)]); mane = S([(-6, -1, 7), (-9, -4.4, 9)]); s.mul(s.blur(np.maximum(body, mane), .9*k), .42)
    so(tail, LION, .8); so(S([(12.6, -9.6, 2.2), (12, -11.6, 1.6)]), MANE, 1); so(body, LION, 2.6); so(mane, MANE, 3.4); so(S([(-10.4, -5, 5.4), (-13.4, -3.6, 3.6)]), LION, 2)
    s.fill(S([(-12, -5.8, .9), (-11.5, -5.8, .9)]), "#1c0f08"); s.fill(S([(-15, -4.2, 1.2), (-14.8, -4, 1.2)]), "#1c0f08"); s.fill(S([(-14.6, -2.2, .7), (-12, -1.8, .7)]), "#4a2010")
G = lambda h, x, y, k, f=1, r=0, sq=1.: sprite(x+lean(y), y, k, f, r, h, sq)

# ---- golgeler: isik soldan, yer golgesi saga ----
c.fill(c.blur(c.poly([(120, 262), (190, 271), (214, 262), (260, 262), (260, 244), (150, 244)]), 2.4), "#3c2516", .62)
c.fill(c.blur(c.poly([(40, 268), (60, 280), (100, 282), (150, 274), (140, 260), (90, 262)]), 2.2), "#3c2516", .60)

# ---- dolap ----
g = (c.noise(.7, 9)-.5)*.42; gv = (c.noise(9, .7)-.5)*.38
WOOD = [(0, "#3a2215"), (.35, "#6d4527"), (.65, "#a17040"), (1, "#d9ac6e")]
wood = lambda m, base, n: c.fill(m, c.ramp(np.clip(base+n, 0, 1), WOOD))
wood(c.poly([(191, 161), (207, 151), (207, 250), (191, 269)]), .16+.05*(c.Y < 200), gv)
wood(c.poly([(133, 158), (191, 161), (191, 269), (133, 262)]), .52-(c.Y-160)/420, gv)
yl = lambda t, x: (158+t*104)*(1-(x-133)/58)+(161+t*108)*(x-133)/58
def panel(t0, t1, dx=0, dy=0, b=.62):
    P = [(137+dx, yl(t0, 137)+dy), (187+dx, yl(t0, 187)+dy), (187+dx, yl(t1, 187)+dy), (137+dx, yl(t1, 137)+dy)]; m = c.poly(P)
    c.fill(c.blur(c.stroke(P+[P[0]], 1.8, False), .4), "#24130b", .8); wood(m, b-(c.Y-160)/420, g)
    c.fill(c.stroke([P[3], P[0], P[1]], .8, False), "#e2b97c", .6); return P
def knob(x, y):
    c.mul(c.blur(c.ellipse(x+1.8, y+2, 3.2, 3), .7), .4); c.solid(c.ellipse(x, y, 2.9, 2.8), [(0, "#2a170d"), (.5, "#8a5a30"), (1, "#f4d49a")], L, 2.6)
panel(.39, .63); knob(162, yl(.51, 162)); panel(.69, .92); knob(162, yl(.80, 162))
# catlaklar
for q in ([(170, 203, .4), (173, 212, 1.1), (171, 222, .7), (174, 230, .3)], [(146, 232, .3), (149, 240, 1), (147, 250, .4)], [(197, 170, .3), (199, 192, 1.1), (197, 214, .4)], [(179, 238, .3), (181, 247, .9), (180, 256, .3)]): c.fill(c.stroke(q), "#1d0f08", .85)
# acik cekmece: bosluk, yan, ic, on tahta
D = (-14, 12); P0 = [(137, yl(.06, 137)), (187, yl(.06, 187)), (187, yl(.33, 187)), (137, yl(.33, 137))]; Q = [(x+D[0], y+D[1]) for x, y in P0]
c.fill(c.poly(P0), "#150b07"); c.mul(c.blur(c.poly([(Q[3][0]+4, Q[3][1]), (Q[2][0]+3, Q[2][1]), (190, 204), (191, 214), (176, 222), (134, 216)]), 2), .38)
wood(c.poly([Q[1], P0[1], P0[2], Q[2]]), .16, g); inn = c.poly([Q[0], Q[1], P0[1], P0[0]]); c.fill(inn, "#27150c"); wood(c.poly([Q[0], P0[0], (P0[0][0], P0[0][1]+4), (Q[0][0]+2, Q[0][1])]), .5, g)
wood(c.poly([Q[1], P0[1], (P0[1][0]-2.4, P0[1][1]), (Q[1][0]-2.4, Q[1][1])]), .75, g)
panel(.06, .33, *D, b=.74)
# ust tabla
c.fill(c.poly([(129, 157), (193, 160.4), (193, 164), (129, 160.6)]), "#7a5030"); c.fill(c.poly([(193, 160.4), (210, 149.6), (210, 153), (193, 164)]), "#4a2c1a")
wood(c.poly([(129, 157), (193, 160.4), (210, 149.6), (147, 147)]), .84, g*.8); c.fill(c.stroke([(129, 157), (193, 160.4), (210, 149.6)], .8, False), "#f4d49a", .7)
# kirmizi kumas: cekmecenin icinden cikip on tahtadan sarkar
RED = [(0, "#30040a"), (.35, "#74100f"), (.62, "#ad1c18"), (.85, "#d43c28"), (1, "#ee7a58")]
fold = lambda ls, w: sum(c.blur(c.stroke(q), w)*h for q, h in ls)
ins = c.poly(curve([(132, 171), (139, 164), (147, 166), (153, 161.5), (161, 165), (167, 163.6), (171, 168), (166, 173), (148, 172)], True)); c.solid(ins, RED, L, 3, bump=fold([([(138, 171, 1), (144, 167, 2), (152, 165, 1)], 2.4), ([(152, 172, 1), (158, 167, 2), (166, 166, 1)], 2.4)], .6)); c.mul(ins, .8)
cl = c.poly(curve([(130, 171.4), (141, 170.9), (152, 171.6), (163, 172.6), (163.5, 182), (161, 198), (163, 216), (161.6, 234), (164, 248), (162, 259), (156, 254), (150, 247), (144, 250), (138, 256), (133, 247), (132, 230), (133.4, 212), (130.6, 194), (130, 180)], True))
c.mul(c.blur(c.shift(cl, 4, 3), 1.5), .32)
c.solid(cl, RED, L, 5, bump=fold([([(134, 173, 1), (135.6, 192, 3), (138, 218, 4), (137, 252, 4)], 4.4), ([(144, 172, 1), (143, 196, 2.4), (146, 222, 3), (143, 249, 3)], 4), ([(153, 172, 1), (154, 192, 3), (151.6, 220, 3), (156, 252, 4)], 4.6), ([(160, 173, 1), (160, 196, 2), (158.6, 226, 2), (161, 256, 3)], 3)], 1.15)+fold([([(133, 180, .6), (143, 184, 1.4), (153, 179, .6)], 1.2), ([(147, 206, .6), (154, 211, 1.2), (161, 206, .6)], 1.2)], .8))
c.fill(c.blur(c.stroke([(130, 171.8, .7), (146, 171.4, 1.2), (163, 172.8, .7)]), .3), "#ee7a58", .6)

# ---- kadin: govde dolaba dogru egik, kalca sola cikik; butun noktalar bu egriden gecer ----
lean = lambda y: .17*(150-y) if y < 150 else -7*np.sin(np.pi*min((y-150)/125, 1))
_st, _po, _el, _bu = c.stroke, c.poly, c.ellipse, c.bump
bend = lambda P: [(q[0]+lean(q[1]),)+tuple(q[1:]) for q in P]
c.stroke = lambda P, width=1, smooth=True: _st(bend(P), width, smooth)
c.poly = lambda P, smooth=False: _po(bend(P), smooth)
c.ellipse = lambda x, y, *a: _el(x+lean(y), y, *a)
c.bump = lambda x, y, *a: _bu(x+lean(y), y, *a)

# etek
CL = [(0, "#4c4540"), (.3, "#857a6c"), (.58, "#c0b396"), (.8, "#e8dcbc"), (1, "#fffaea")]; SK = [(0, "#5a3a28"), (.35, "#a0765a"), (.62, "#d2ab82"), (.85, "#f0d6ae"), (1, "#fff4d8")]
for q in ([(102, 266, 8), (107, 272, 6.6), (115, 275.4, 4.8), (120, 276, 2.6)], [(76, 270, 9), (73, 276, 8), (66, 281, 6.2), (61, 282.4, 3.4)]):
    m = c.stroke(q); c.mul(c.blur(c.shift(m, 3, 2), 1), .4); c.solid(m, SK, L, 3.4)
    for i in (1, 2): X, Y = q[3][0]*(1-.1*i)+q[2][0]*.1*i, q[3][1]; c.fill(c.stroke([(X, Y-1.8, .6), (X+(q[3][0]-q[2][0])*.3, Y, .5)], smooth=False), "#7c5238", .5)
sk = c.poly(curve([(65, 145), (56, 156), (50, 172), (49, 200), (45, 230), (34, 258), (28, 268), (38, 272), (47, 269), (56, 275), (66, 272), (76, 276), (87, 272), (97, 274), (109, 269), (118, 260), (119, 236), (121, 208), (119, 184), (111, 163), (101, 145), (84, 143)], True))
FO = [([(68, 148, 1), (57, 176, 3), (52, 214, 4), (36, 266, 6)], 5), ([(72, 150, 1), (67, 190, 3), (60, 232, 4), (51, 270, 6)], 5), ([(76, 176, .6), (77, 214, 2.4), (70, 246, 4), (67, 273, 6)], 4.6), ([(102, 152, 1), (111, 178, 3), (116, 212, 3), (111, 268, 5)], 4.6),
      ([(98, 204, .8), (92, 236, 4), (82, 274, 6)], 5), ([(106, 206, .8), (102, 240, 3.4), (97, 272, 5)], 4.6)]
F2 = [([(60, 160, .5), (80, 182, 2), (102, 194, 2), (117, 192, .5)], 2.6), ([(54, 176, .5), (74, 200, 2), (98, 208, 2), (118, 202, .5)], 2.6), ([(66, 156, .5), (86, 170, 1.6), (110, 174, .5)], 2.2), ([(53, 200, .5), (64, 220, 1.6), (82, 230, .5)], 2)]
c.solid(sk, CL, L, 15, bump=sum(c.blur(c.stroke(q), 1.9)*h for q, h in FO)+sum(c.blur(c.stroke(q), 1.1)*h for q, h in F2)+c.bump(103, 202, 14, 18, 9)+c.bump(64, 172, 13, 18, 4))
c.mul(sk*np.clip((c.X-84)/44, 0, 1), .80)

# ---- govde: kumtasi rengi taban + ortulu gogus ----
c.mul(c.blur(c.stroke([(140, 158, 8), (164, 159.6, 7), (186, 160, 5)]), 1.2)*(c.Y < 163), .4)
armR = c.stroke([(119, 106, 14), (133, 127, 11.6), (146, 148.6, 10), (161, 152, 8.4), (175, 154, 6.4)]); armL = c.stroke([(70, 106, 14), (56, 125, 11.4), (47, 144, 9.6), (56, 153, 8.2), (67, 158, 6.6)])
hR = np.maximum.reduce([c.stroke([(174, 154, 6.4), (182, 156, 6)])]+[c.stroke([(182, 155+i*1.1, 2.3), (189+i*.4-.5*i*i, 156.6+i*2, 2), (192-1.4*i-.4*i*i, 161+i*1.9, 1.5)]) for i in (-1, 0, 1)])
hL = np.maximum.reduce([c.stroke([(66, 157.6, 6.4), (71, 161, 6)])]+[c.stroke([(71+i, 161, 2.3), (76+i*2.2, 166-i, 2), (77+i*2.6, 170.5-i*1.6, 1.5)]) for i in (-1, 0, 1)])
c.mul(c.blur(c.shift(np.maximum(armL, hL), 2.5, 2.5), 1.4)*sk, .3)
nk = c.stroke([(97, 82, 15), (96, 92, 14), (94, 101, 20)]); tor = c.poly(curve([(88, 93), (74, 97), (64, 103), (66, 118), (70, 132), (66, 147), (72, 151), (98, 151), (102, 146), (106, 134), (114, 120), (125, 105), (117, 97), (104, 92)], True))
SD = [(0, "#50341f"), (.35, "#977047"), (.62, "#c9a267"), (.85, "#eacf95"), (1, "#fff0c8")]; ghost = np.clip((c.Y-128)/20, 0, 1)*.4+.6
c.solid(np.maximum(armL, hL), SD, L, 5, alpha=ghost); c.solid(np.maximum(armR, hR), SD, L, 5, alpha=ghost); c.solid(np.maximum(nk, tor), SD, L, 12, alpha=.8)
c.fill(c.blur(c.ellipse(101, 90, 10, 5), 2)*nk, "#5a3a28", .55)
bo = c.poly(curve([(77, 97), (84, 107), (95, 111), (105, 106), (111, 97), (118, 100), (117, 116), (108, 132), (103, 148), (84, 151), (66, 149), (70, 132), (67, 116), (69, 101)], True))
fb = [([(74, 99, 2), (80, 114, 3), (98, 122, 3), (110, 132, 1.6)], 3.4), ([(114, 100, 2), (108, 114, 3), (94, 126, 3), (72, 132, 1.8)], 3.4), ([(72, 104, 2), (74, 122, 3), (84, 136, 2), (92, 148, 2)], 3), ([(88, 112, 1.6), (90, 118, 2.4), (100, 114, 1.6)], 2.4), ([(70, 140, 2), (84, 143, 2.6), (102, 140, 2)], 2.4), ([(79, 128, 1.6), (78, 140, 2), (76, 150, 2)], 2.2), ([(98, 126, 1.6), (96, 138, 2), (94, 150, 2)], 2.2)]
c.mul(c.blur(bo, 1)*(1-bo)*tor, .35); BO = [(0, "#44362a"), (.3, "#7f6a50"), (.58, "#b99f76"), (.8, "#e0ca9e"), (1, "#fbeecb")]; c.solid(bo, BO, L, 10, bump=sum(c.blur(c.stroke(q), 1)*h for q, h in fb)+c.bump(92, 118, 22, 10, 5))
c.mul(c.blur(c.stroke([(65, 150, 3), (84, 152.6, 3), (103, 149, 3)]), .8)*np.maximum(sk, bo), .5); c.solid(c.stroke([(65.4, 148, 3.6), (84, 150.4, 4), (102.6, 147, 3.6)]), RUST, L, 1.8)

# ---- yuz: alttaki yumusak taban ----
FX, FY, RT = 101, 60, np.radians(3); FC = 101+lean(60); F = lambda u, v, *w: (FX+u*np.cos(RT)-v*np.sin(RT), FY+u*np.sin(RT)+v*np.cos(RT))+w
Fs = lambda p: c.stroke([F(*q) for q in p]); B = lambda u, v, a, b, h: c.bump(*F(u, v), a, b, h, 7)
c.solid(c.poly([F(*q) for q in [(-22, -12), (-18, -26), (-4, -32), (12, -30), (22, -18), (22, 0), (19, 12), (13, 13), (8, 0), (-8, 0), (-13, 13), (-20, 10)]], True), DARK, L, 8, bump=c.noise(2)*3)
fm = c.poly([F(*q) for q in [(0, -23), (10, -21), (16, -12), (16.6, 0), (14, 11), (8, 19), (0, 22.6), (-8, 19), (-14, 11), (-16.6, 0), (-16, -12), (-10, -21)]], True)
bb = B(0, 3, 2.6, 8, 5)+B(0, 8, 3.4, 2.6, 3)-B(-7, -2, 5.4, 3.4, 4)-B(7, -2, 5.4, 3.4, 4)+B(-9, 7, 5, 4, 2.4)+B(9, 7, 5, 4, 2.4)+B(0, 13, 6, 2.4, 2)+B(0, 19, 5, 3, 2)
c.solid(fm, SD, L, 13, bump=bb); c.mul(fm*np.clip((c.X-FC-2)/22, 0, 1), .72)

# ---- yuzun atlilari: goz, kas, burun, agiz ----
keep = c.px.copy()
FL = [(0, "#6a4a30"), (.35, "#a88056"), (.62, "#d6b27a"), (.85, "#f2dcaa"), (1, "#fff6da")]   # yuz renginde atlilar
for s in (-1, 1):
    G(horse(FL, FL, 0, False), *F(s*6.4, -14.6), .58, -s, 10+s*14); G(horse(FL, FL, 0, False, 1), *F(s*9.4, 8.6), .46, -s, 10-s*34)
c.px = c.px*.4+keep*.6   # alttaki yuz okunsun
for s in (-1, 1):
    c.mul(c.blur(c.ellipse(*F(s*7, -3), 7, 3.6, 5), 1.4), .72); c.fill(c.blur(c.ellipse(*F(s*7, -1), 6, 3, 5), .4), '#fff6e2', 1)
    G(horse(DARK, DARK, 0, False), *F(s*7, -.4), .43, -s, 10+s*3, .9)
    c.fill(Fs([(s*3, -7.6, .7), (s*8, -9.4, 1.5), (s*13.6, -6.6, .5)]), "#3a2014", .85)   # kargi kas olur
    c.fill(c.ellipse(*F(s*2.2, 8.6), 1.3, .9), "#2a140c", .85)
# burun: ayakta duran pelerinli asker
so = c.poly([F(*q) for q in [(-1.2, -5.4), (1.2, -5.4), (2, 1), (3.6, 7.6), (0, 9), (-3.6, 7.6), (-2, 1)]], True); c.solid(so, PALE, L, 2.4); c.fill(so*np.clip((c.X-FC)/3, 0, 1), "#6b4a34", .5)
c.solid(c.ellipse(*F(0, -7), 1.7, 1.9), SK, L, 1.4); c.fill(c.ellipse(*F(.1, -8), 1.5, .8), "#8a5c38", .8)
# agiz: yere yakin kosan kizil at, ustunde egilmis atli
LP = [(0, "#4a1a12"), (.4, "#8c3a26"), (.7, "#bb6444"), (1, "#e6a580")]
c.fill(c.blur(c.ellipse(*F(.4, 16.6), 5, 1.1), .5), "#6a4630", .6); G(horse(LP, LP, 0, False), *F(.6, 14), .42, 1, 8, .8)
# sac: bas cevresinde dort nala atlilar
hs = [(-21, 13, .72, 95, DARK, RUST), (-23, -1, .84, 98, DARK, PALE), (-21, -16, .9, 122, RUST, GREY), (22, -15, .9, 236, DARK, RUST), (24, 0, .84, 262, RUST, PALE), (21.5, 14, .72, 270, DARK, GREY), (-9, -27, .95, 160, DARK, PALE), (9, -28, .95, 196, DARK, RUST)]
for x, y, k, f, q, a, b in ((58, 44, .52, 1, 8, RUST, PALE), (133, 70, .5, -1, 10, DARK, RUST)): G(horse(a, b), x, y, k, f, q)   # govdeden kopanlar
for i, (u, v, k, r, a, b) in enumerate(hs):
    left = u < 0; G(horse(a, b, i % 2, True, i//2 % 2), *F(u, v), k, 1 if left else -1, (r-180 if left else r-180)+7, 1)

# ---- govdenin atlilari ve aslanlari ----
for h, x, y, k, f, r in ((horse(FL, FL, 1), 74, 122, .82, 1, 12), (horse(FL, FL, 0), 106, 128, .78, -1, -14), (horse(DARK, RUST, 1), 91, 91, .56, 1, 10), (horse(PALE, RUST, 0), 105, 95, .56, -1, -6),
        (lion, 70, 100, .82, 1, -26), (horse(RUST, PALE, 1), 120, 101, .84, -1, 24), (horse(DARK, GREY, 0), 57, 122, .80, 1, -62), (horse(RUST, PALE, 1), 47, 143, .62, 1, -82), (horse(PALE, DARK, 1), 63, 156, .46, -1, 24),
        (horse(DARK, PALE, 1), 131, 122, .82, -1, 60), (lion, 145, 143, .72, -1, 46), (horse(GREY, RUST, 0), 165, 149, .56, -1, 4),
        (horse(DARK, PALE, 1), 80, 114, .84, 1, 4), (horse(RUST, GREY, 0), 104, 115, .82, -1, -4), (horse(PALE, RUST, 0), 92, 130, .78, 1, -4), (horse(DARK, RUST, 0), 74, 139, .64, 1, 8), (lion, 97, 142, .62, -1, -4)):
    G(h, x, y, k, f, r)
# toz
dust = c.noise(5, 9); c.fill(c.blur(np.maximum(c.ellipse(74, 40, 16, 7, -30), c.ellipse(130, 44, 14, 7, 30)), 4)*np.clip((dust-.4)*3, 0, 1), "#e8d3a0", .45)
c.mul(np.clip((c.Y-262)/60, 0, 1), .7)
c.save("spain", 128)
