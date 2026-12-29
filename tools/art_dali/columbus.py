"""The Discovery of America by Christopher Columbus (1958-59) uzerine: sancakli genc, gemi, mizraklar, kesis, deniz kestanesi."""
import numpy as np
from kit import Canvas, SS, curve
W, H = 204, 288
c = Canvas(W, H, seed=17); L = np.array([.58, -.55, .60]); L /= np.linalg.norm(L); one = np.ones_like(c.X); HZ = 190
rng = np.random.default_rng(8)
def sol(m, stops, r=6, bump=None, alpha=1.):
    """solid(), yalniz maskenin kutusunda."""
    ys, xs = np.where(m > 0)
    if len(ys) == 0: return
    p = 10; b = np.s_[max(ys.min()-p, 0):ys.max()+p, max(xs.min()-p, 0):xs.max()+p]; t = object.__new__(Canvas); t.px = c.px[b]
    t.solid(m[b], stops, L, r, None if bump is None else (bump[b] if isinstance(bump, np.ndarray) else bump), alpha); c.px[b] = t.px
# ---- gok: ustte mavi, asagida altin isik ----
rad = np.hypot((c.X-96)/150, (c.Y-168)/190)
c.fill(one, c.ramp(np.clip(rad+(c.noise(14, 34)-.5)*.16, 0, 1.2), [(0, "#fff8dc"), (.18, "#fbe9b2"), (.38, "#ecd09a"), (.6, "#a9b7b4"), (.85, "#5f86a6"), (1.1, "#345a80")]))
cl = c.noise(5, 18); c.fill(np.clip((cl-.56)*4, 0, 1)*np.clip((170-c.Y)/60, 0, 1), "#fff3d4", .55); cl = c.noise(6, 22); c.fill(np.clip((cl-.60)*4, 0, 1)*np.clip((150-c.Y)/70, 0, 1), "#4f6f8c", .40)
an = np.arctan2(c.Y-172, c.X-98); c.fill(np.clip(np.sin(an*26+2*np.sin(an*7)), 0, 1)*np.clip(1-rad, 0, 1)*(c.Y < HZ), "#fffbe6", .22)
# ---- deniz ve islak kumsal ----
c.vgrad(HZ, 240, [(0, "#f6e6b6"), (.12, "#b9c6b4"), (.45, "#6d94a0"), (.8, "#7f9c98"), (1, "#cbbd94")])
rp = c.noise(.5, 9); c.fill((c.Y > HZ)*np.clip((rp-.56)*6, 0, 1)*np.clip((236-c.Y)/20, 0, 1), "#fff7d8", .55); rp = c.noise(.6, 7); c.fill((c.Y > HZ)*np.clip((rp-.58)*6, 0, 1)*np.clip((236-c.Y)/20, 0, 1), "#3d6677", .45)
shore = c.poly(list(curve([(-4, 233), (24, 238), (56, 234), (92, 239), (130, 233), (168, 237), (208, 231)]))+[(208, 290), (-4, 290)])
c.fill(shore, c.ramp(np.clip((c.Y-232)/56, 0, 1), [(0, "#cdb283"), (.3, "#c39a62"), (.7, "#94683d"), (1, "#5f3f26")])); c.px *= 1+((c.noise(.7, 6)-.5)*.24*shore)[..., None]
for dy, a in ((0, .95), (3.2, .5), (6.6, .28)): c.fill(c.stroke([(x, y+dy+.8*np.sin(x*.2+dy), 1.5) for x, y in ((-4, 233), (24, 238), (56, 234), (92, 239), (130, 233), (168, 237), (208, 231))]), "#fffbe8", a)

# ---- gemi: sisin icinden gelir ----
def ship(x, y, k, hz):
    T = lambda p: [(x+a*k, y+b*k)+tuple(w*k for w in r) for a, b, *r in p]; keep = c.px.copy(); al = np.zeros_like(c.X)
    ma = np.maximum.reduce([c.stroke(T([(-14, 0, 1.6), (-14, -92, 1)]), smooth=False), c.stroke(T([(10, 0, 1.9), (10, -116, 1.1)]), smooth=False), c.stroke(T([(30, -8, 1.3), (30, -74, .8)]), smooth=False), c.stroke(T([(-32, -12, 1.6), (-52, -30, .8)]), smooth=False)]); c.fill(ma, "#3a2418"); al = np.maximum(al, ma)
    rg = np.maximum.reduce([c.stroke(T(p), .45*k, False) for p in ([(10, -112), (-14, -88)], [(-14, -88), (-50, -29)], [(10, -112), (30, -72)], [(30, -72), (42, -16)], [(10, -100), (24, -8)], [(10, -100), (-4, -6)], [(-14, -80), (-24, -8)])]); c.fill(rg, "#4a3122", .8)
    SA = [(0, "#8a6a48"), (.4, "#d8b98a"), (.7, "#fbeccb"), (1, "#fffdf0")]
    for cx, t, b, w in ((-14, -82, -50, 15), (-14, -46, -16, 17), (10, -106, -80, 13), (10, -76, -22, 21), (30, -66, -38, 10)):
        s = c.poly(T([(cx-w*.86, t), (cx, t+1), (cx+w*.86, t), (cx+w*.99, (t+b)/2), (cx+w, b+1), (cx+w*.4, b-3), (cx-w*.4, b-3), (cx-w, b+1), (cx-w*.93, (t+b)/2)])); xx, yy = T([(cx, (t+b)/2+2)])[0]
        sol(s, SA, 7*k, c.bump(xx, yy, w*.7*k, (b-t)*.45*k, 6*k)+np.sin((c.X-xx)/k*.75)*.25*k); h = (b-t)*.34*k; v = w*.5*k
        cr = np.maximum(c.poly([(xx-1.7*k, yy-h), (xx+1.7*k, yy-h), (xx+1.2*k, yy), (xx+1.7*k, yy+h), (xx-1.7*k, yy+h), (xx-1.2*k, yy)]), c.poly([(xx-v, yy-h*.2-1.7*k), (xx, yy-h*.2-1.1*k), (xx+v, yy-h*.2-1.7*k), (xx+v, yy-h*.2+1.7*k), (xx, yy-h*.2+1.1*k), (xx-v, yy-h*.2+1.7*k)])); c.fill(cr*s, "#b0271f", .9)
        c.fill(c.stroke(T([(cx-w, t, 1.5), (cx+w, t, 1.5)]), smooth=False), "#3a2418"); al = np.maximum(al, s)
    hu = c.poly(T([(-36, -14), (-22, -10), (-6, -4), (16, -5), (24, -17), (42, -21), (41, -6), (36, 8), (24, 14), (-18, 14), (-30, 4)])); sol(hu, [(0, "#1d100b"), (.5, "#4f2f1e"), (.8, "#8f5c36"), (1, "#d9a062")], 9*k, np.sin(c.Y/k*1.5)*.35*k); al = np.maximum(al, hu)
    c.fill(c.stroke(T([(-35, -13, 1.2), (-6, -3.4, 1.2), (16, -4.4, 1.2), (24, -16.6, 1.2), (42, -20.6, 1.2)]), smooth=False), "#d9a45e", .9)
    c.fill(al, "#f7e3b2", hz); rf = c.blur(c.poly([(x-24*k, y+13*k), (x+30*k, y+13*k), (x+22*k, y+34*k), (x-14*k, y+34*k)]), 1.6)*(.4+.6*c.noise(.5, 8)); c.fill(rf*(1-shore), "#3f3429", .6)
ship(82, 194, .92, .16)

# ---- mizraklar, haclı sancaklar, kalabalik ----
def lance(x, t, low=226):
    q = np.maximum(c.stroke([(x+.8, low, 1.5), (x, t, 1.1)], smooth=False), c.poly([(x-1.7, t+1), (x, t-10), (x+1.7, t+1), (x, t+4)])); c.fill(c.shift(q, -.5, .4), "#2a1a12", .8); sol(q, [(0, "#3a2415"), (.6, "#8f6a42"), (1, "#f8e2b0")], 1)
for x, t in ((3, 46), (18, 30), (32, 50), (45, 40), (57, 62)): lance(x, t)
def flag(x, y, w, h, kind, s):
    X = lambda u, v: (x+u*w, y+v*h+2.2*np.sin(u*5+s)*(.2+u)); t = np.linspace(0, 1, 16); m = c.poly([X(a, 0) for a in t]+[X(a, 1) for a in t[::-1]]); u = (c.X-x)/w; v = (c.Y-y-2.2*np.sin(u*5+s)*(.2+u))/h
    c.mul(c.blur(c.shift(m, -1, 1.6), .8), .7); sh = .84+.26*np.cos(u*5+s+.6)
    if kind: col = np.where((np.floor(v*9) % 2 == 1)[..., None], np.array([.72, .13, .11]), np.array([.95, .74, .25]))
    else: col = np.where(((abs(u-.46) < .085) | (abs(v-.5) < .10))[..., None], np.array([.70, .14, .12]), np.array([.97, .93, .82]))
    c.fill(m, np.clip(col*sh[..., None], 0, 1))
flag(63, 66, 17, 15, 0, .4); flag(38, 46, 17, 21, 1, 1.6); flag(11, 36, 15, 14, 0, 2.6)
SK = [(0, "#54301f"), (.3, "#9c6546"), (.58, "#d69f76"), (.82, "#f8d6ac"), (1, "#fff4d8")]
def lad(x, y, k, tun, top):
    """Suda yuruyen sancaktar genc."""
    h = c.ellipse(x, y-29*k, 3.3*k, 4*k); b = c.poly([(x-5*k, y-23*k), (x, y-24.5*k), (x+5*k, y-23*k), (x+6*k, y-12*k), (x+6.4*k, y), (x-6.4*k, y), (x-6*k, y-12*k)], True); ar = np.maximum(c.stroke([(x+4.5*k, y-21*k, 3*k), (x+9*k, y-15*k, 2.5*k), (x+7.6*k, y-22*k, 2.3*k)]), c.stroke([(x-4.5*k, y-21*k, 3*k), (x-3.4*k, y-13*k, 2.6*k), (x+6.8*k, y-13.4*k, 2.2*k)]))
    c.fill(c.ellipse(x, y+1, 9*k, 1.6*k), "#3b4c4c", .5); lg = np.maximum(c.stroke([(x-2.6*k, y-1, 3.4*k), (x-2.8*k, y+8*k, 2.4*k)]), c.stroke([(x+2.6*k, y-1, 3.4*k), (x+3*k, y+8*k, 2.4*k)])); sol(lg, SK, 2*k)
    sol(c.stroke([(x, y-26*k, 2.6*k), (x, y-22*k, 3*k)]), SK, 1.5); sol(b, tun, 4*k, np.sin((c.X-x)*1.3/k)*.35*k); lance(x+7*k, top, y+9*k); c.mul(c.blur(c.shift(ar, 0, 1), .5)*b, .7); sol(ar, SK, 1.6*k); sol(h, SK, 3*k); sol(np.maximum(c.ellipse(x, y-31.2*k, 3.7*k, 2.9*k), c.ellipse(x-2.6*k, y-29.6*k, 1.6*k, 2.6*k)), [(0, "#1d100a"), (.7, "#5b3820"), (1, "#a8743e")], 2*k, c.noise(.8, .8))
WT = [(0, "#6f6250"), (.4, "#b5a689"), (.7, "#ece0c4"), (1, "#fffdf0")]; RD = [(0, "#3e120f"), (.5, "#8f3126"), (.8, "#c9604a"), (1, "#f7b792")]; BL = [(0, "#1c2b3a"), (.5, "#47647a"), (.8, "#83a2b0"), (1, "#d7e4dc")]
for x, y, k, t, tp in ((58, 214, .70, BL, 58), (46, 216, .78, WT, 70), (32, 216, .86, RD, 40), (18, 219, .92, WT, 52), (4, 222, 1., BL, 28)): lad(x, y, k, t, tp)
for x, y, k in ((58, 220, .7), (46, 223, .8), (32, 223, .85), (18, 226, .9), (5, 230, 1)): c.fill(c.stroke([(x-7*k, y, .5), (x, y+.8, 1.1), (x+7*k, y, .5)]), "#fff9e0", .7)

# ---- mizraklarin arasinda saydam carmih figuru ----
GH = [(0, "#6b5a4a"), (.45, "#c4a987"), (.75, "#f6e4c0"), (1, "#ffffff")]
gx, gy = 26, 92; body = np.maximum.reduce([c.poly([(gx-6.5, gy), (gx, gy-1.5), (gx+6.5, gy), (gx+5, gy+13), (gx+4.2, gy+23), (gx-3.4, gy+23), (gx-4.6, gy+13)], True), c.stroke([(gx-6, gy+1.6, 3.6), (gx-13, gy-6, 2.8), (gx-20, gy-14, 2)]), c.stroke([(gx+6, gy+1.6, 3.6), (gx+13, gy-6, 2.8), (gx+20, gy-14, 2)]), c.stroke([(gx-1.6, gy+26, 5.4), (gx+1, gy+40, 4), (gx-.6, gy+56, 2.4)]), c.stroke([(gx+2, gy+26, 5.4), (gx+3.4, gy+40, 4), (gx+.8, gy+56, 2.4)])])
c.fill(np.maximum(c.stroke([(gx, gy-26), (gx, gy+66)], 2.4, False), c.stroke([(gx-24, gy-15), (gx+24, gy-15)], 2.2, False)), "#8a6a48", .55)
hdg = c.ellipse(gx+1.6, gy-6.4, 3.4, 4.4, 18); c.fill(c.blur(np.maximum(body, hdg), 2.4), "#fff6d8", .5); sol(body, GH, 4, alpha=.86); sol(hdg, GH, 3, alpha=.86); c.fill(np.maximum(c.ellipse(gx+1, gy-9, 3.9, 3), c.ellipse(gx-1.6, gy-5.6, 1.7, 4)), "#6b4a30", .75)
sol(c.poly([(gx-5.4, gy+19), (gx+5.6, gy+19), (gx+6, gy+28), (gx+9, gy+34), (gx+3, gy+31), (gx-5.6, gy+29)], True), WT, 3, np.sin(c.Y*2.4+c.X)*.4, .92)

# ---- piskopos: sag altta yari saydam ----
bx, by = 184, 214
bi = c.poly([(bx-13, by-22), (bx, by-27), (bx+13, by-22), (bx+20, by+4), (bx+24, by+46), (bx-22, by+46), (bx-20, by+4)], True)
c.fill(c.blur(bi, 2.5), "#fff4d0", .3); sol(bi, [(0, "#6f5a3a"), (.45, "#c3a468"), (.75, "#f3dfa6"), (1, "#fffbe4")], 12, np.sin((c.X-bx)*(.75-.004*(c.Y-by)))*1.2, .60)
c.fill(c.stroke([(bx-1, by-24, 4), (bx-2, by+46, 5)], smooth=False)*bi, "#a8432f", .45); sol(c.ellipse(bx-1, by-36, 6.6, 8.4), SK, 6, c.bump(bx-3, by-35, 1.6, 3.6, 1.6), .74); sol(c.poly([(bx-7, by-33), (bx-5, by-24), (bx-2, by-20), (bx+3, by-24), (bx+6, by-33), (bx-1, by-29)], True), WT, 3, c.noise(1.2, .6), .74)
for s in (-1, 1): c.fill(c.stroke([(bx-1+s*3-1.4, by-37.4, .5), (bx-1+s*3+1.4, by-37.4, .6)]), "#5a3a26", .6); c.fill(c.stroke([(bx-1+s*3-1.6, by-39.4, .7), (bx-1+s*3+1.6, by-39.2, .7)]), "#efe2c8", .8)
mi = c.poly([(bx-8, by-41), (bx-9.4, by-52), (bx-1, by-64), (bx+7.4, by-52), (bx+6, by-41), (bx-1, by-42.6)]); sol(mi, WT, 4, alpha=.80); c.fill(np.maximum(c.stroke([(bx-8, by-43, 2), (bx-1, by-44.4, 2), (bx+6, by-43, 2)]), c.stroke([(bx-1, by-62, 1.8), (bx-1, by-44, 1.8)], smooth=False))*mi, "#c98f2e", .85)

# ---- sancak: ustunde Gala, Meryem gibi ----
A, B = (128, 258), (150, 6)
ba = [(114, 24), (136, 20), (160, 23), (190, 20), (187, 50), (191, 78), (185, 112), (172, 120), (156, 113), (141, 119), (120, 111), (117, 84), (111, 54)]
t = lambda: None
bn = c.poly(list(curve(ba[:4]))+list(curve(ba[3:7]))+list(curve(ba[6:11]))+list(curve(ba[10:]+ba[:1])))
c.mul(c.blur(c.shift(bn, -5, 6), 3), .62)
wz = 2.0*np.sin(c.X*.17+c.Y*.022)+.6*np.sin(c.X*.33-c.Y*.03+1); wl = c.light(wz, L)
gl = np.hypot((c.X-151)/40, (c.Y-62)/56); c.fill(bn, c.ramp(np.clip(gl, 0, 1.2), [(0, "#fffbe2"), (.45, "#fae3a0"), (.8, "#e3b45e"), (1.1, "#b57a38")])); ga = np.arctan2(c.Y-56, c.X-151); c.fill(bn*np.clip(np.sin(ga*30), 0, 1)*np.clip(1.1-gl, 0, 1), "#fffdf0", .4)
# Gala
def cloth(p, st, r, f=(1, .2, .7, 1.), al=1.):
    m = c.poly(p, True)*bn; c.mul(c.blur(c.shift(m, -.8, 1.2), .8)*bn, .72); sol(m, st, r, f[3]*np.sin((c.X*f[0]+c.Y*f[1])*f[2]+1.2*np.sin(c.Y*.09)), al); return m
BLU = [(0, "#142238"), (.35, "#2f5077"), (.62, "#5b86ac"), (.85, "#a5c4d6"), (1, "#eef6f4")]
cloth([(150, 40), (140, 45), (135, 58), (132, 78), (128, 98), (134, 106), (150, 108), (168, 105), (173, 97), (169, 78), (166, 58), (160, 45)], BLU, 8, (1, .1, .62, 1.3))
cloth([(150, 58), (143, 62), (141, 78), (138, 96), (142, 104), (151, 106), (161, 103), (163, 95), (160, 78), (158, 62)], [(0, "#7a5148"), (.4, "#c79a88"), (.7, "#f3dccb"), (1, "#fffaf0")], 7, (1, .1, .85, .9))
sol(c.stroke([(150.4, 51, 4), (150.4, 59, 5)]), SK, 2); cloth([(144, 40), (142, 50), (145, 57), (156, 57), (159, 50), (157, 40), (150.6, 36.5)], [(0, "#1a0e0a"), (.6, "#57341f"), (1, "#a8753f")], 4, (1, .4, 1.5, .5))
fa = c.poly([(145.6, 44), (146, 50), (148.4, 54.6), (150.8, 55.8), (153.4, 54.4), (155.6, 50), (155.8, 44), (150.8, 40.4)], True); sol(fa, SK, 5, c.bump(150.7, 49, 1, 3, 1.1)+c.bump(147.8, 50.4, 2, 2, .6)+c.bump(153.8, 50.4, 2, 2, .6))
for s in (-1, 1): c.fill(c.ellipse(150.8+s*2.5, 48, 1.5, .85), "#fff4e4"); c.fill(c.ellipse(150.8+s*2.5, 48, .75, .85), "#2a1610"); c.fill(c.stroke([(150.8+s*2.5-1.6, 47.6, .4), (150.8+s*2.5, 46.9, .6), (150.8+s*2.5+1.6, 47.6, .4)]), "#3a1f16", .9); c.fill(c.stroke([(150.8+s*2.5-1.6, 45.3, .4), (150.8+s*2.5+1.6, 45.3, .4)]), "#6b432c", .6)
c.fill(c.stroke([(149.3, 53, .5), (150.8, 53.2, .9), (152.3, 53, .5)]), "#a8433c")
cloth([(143, 62), (138, 70), (140, 79), (148, 78), (151, 72), (148, 68)], BLU, 4, (.6, 1, .9, .6)); cloth([(158, 62), (163, 70), (161, 79), (153, 78), (150, 72), (153, 68)], BLU, 4, (-.6, 1, .9, .6))
sol(np.maximum(c.poly([(147.6, 74), (150.4, 64), (151.6, 65), (151.2, 76)], True), c.poly([(154, 74), (151.2, 64), (150.2, 65), (150.6, 76)], True)), SK, 1.6); c.fill(c.ellipse(150.8, 47, 11.5, 12.5)*(1-c.ellipse(150.8, 47, 10.5, 11.5)), "#fff6cc", .9)
c.fill(bn, np.clip(c.px*(.55+.62*np.clip(wl, 0, 1))[..., None]+np.clip(wl-.82, 0, 1)[..., None]*.5, 0, 1))
ed = c.stroke(list(ba)+[ba[0]], 1.6)*bn; c.fill(ed, "#8f2a20", .75)
yard = c.stroke([(110, 23.5), (194, 19)], 2.2, False); c.mul(c.blur(c.shift(yard, -1, 1.6), .5)*bn, .6); sol(yard, [(0, "#4a2f1a"), (.6, "#a87a48"), (1, "#f7dfae")], 1.2)

# ---- Kolomb: tunikli bir genc, kiyiya ilk adim ----
c.fill(c.blur(c.poly([(96, 262), (106, 258), (140, 258), (150, 262), (120, 268), (88, 267)]), 1.6), "#2b1a10", .5)
st = c.stroke([A+(2.4,), (149, 18, 2.)], smooth=False)
def limb(p, r=None, b=None, more=None):
    m = c.stroke(p); m = m if more is None else np.maximum(m, more); c.mul(c.blur(c.shift(m, -.8, .8), .8), .74); sol(m, SK, r or max(q[2] for q in p)*.5, b); return m
# arka bacak, parmak ucunda
limb([(128, 196, 14), (132, 211, 11.6), (134, 223, 8.6), (137, 233, 9), (139.6, 244, 6.4), (141, 253, 4.6)], b=c.bump(134, 223, 4, 4, .8), more=c.poly([(143.4, 250), (143.6, 255), (140, 258), (134.6, 260.6), (128.6, 262), (127.6, 260), (132, 256.6), (137, 252)], True))
# on bacak
limb([(114, 196, 15), (108, 211, 12.4), (104.4, 224, 9.2), (105, 234, 9.4), (105.8, 245, 6.6), (105.6, 254, 4.8)], b=c.bump(103.6, 224.6, 4, 4, 1.2), more=c.poly([(108.4, 251), (109, 256), (107.6, 260), (101, 261.6), (94, 263.4), (91.4, 262.4), (92.6, 260), (99, 256.6), (103, 252)], True))
# sancak diregi govdenin onunde, elin icinde
TU = [(0, "#5f5140"), (.32, "#a8977a"), (.6, "#e0d2b3"), (.84, "#fbf4e0"), (1, "#ffffff")]
tu = c.poly([(110, 148), (118, 143.6), (128, 144.6), (135, 149), (136, 162), (134, 178), (139, 194), (145, 208), (136, 211), (127, 208), (118, 213), (107, 210), (98, 211), (103, 195), (109, 179), (107, 162)], True)
c.mul(c.blur(c.shift(tu, -1.5, 2.6), 1.6), .6); lowf = np.clip((c.Y-176)/14, 0, 1)
sol(tu, TU, 11, lowf*1.5*np.sin((c.X-122)*(.95-.006*(c.Y-176)))+(1-lowf)*1.0*np.sin((c.X*.7+c.Y*.75)*.62)+c.noise(4, 2.4)*.8)
sash = c.stroke([(108, 179, 4), (121, 182.6, 5), (135, 178, 4)]); sol(sash, RD, 2.4, np.sin(c.Y*2.2+c.X*.3)*.4); sol(c.poly([(112, 181), (117, 182), (116, 196), (111, 205), (107, 202), (111, 192)], True), RD, 3, np.sin(c.X*1.6)*.5)
# omuzdan geriye ucusan bez, sonra geri uzanan sol kol
cp = c.poly([(129, 144), (140, 146), (153, 155), (167, 172), (177, 193), (170, 191), (166, 200), (158, 193), (152, 201), (146, 188), (139, 172), (132, 158)], True); c.mul(c.blur(c.shift(cp, -1.6, 2), 1.2), .6); ca = np.arctan2(c.Y-138, c.X-128); sol(cp, TU, 7, np.sin(ca*19)*np.clip((c.X-132)/14, 0, 1)*1.6)
limb([(133, 151, 7.6), (140, 164, 6.4), (145, 174, 5.4), (152, 184, 3.8), (156, 189, 3.6), (158, 194, 2)])
# bas: yukari ve ileri bakar
limb([(121, 136, 7.6), (121.5, 147, 8.6)], 4)
HR = [(0, "#1e0f08"), (.4, "#4c2a15"), (.7, "#805026"), (1, "#c99650")]; wave = np.sin((c.X-116)*1.1+(c.Y-114)*.5+1.4*np.sin(c.Y*.5))*.5
hr = c.poly([(121, 113), (113, 115), (110, 121), (112, 126), (117, 131), (119, 138), (124, 142), (130, 140), (133, 132), (133, 122), (129, 115)], True); sol(hr, HR, 7, wave)
fc = c.poly([(112, 119), (110.8, 124), (108.2, 128.6), (110, 130), (110, 133.4), (111.4, 137), (116, 138.8), (121, 135.6), (124, 129), (123.4, 121), (118, 117)], True); sol(fc, SK, 7, c.bump(116, 131, 3.4, 3.4, 1.2)+c.bump(111, 127.6, 1.6, 3, .9))
sol(np.maximum.reduce([c.ellipse(117, 116.6, 6, 3.4, -10), c.ellipse(123.6, 121, 3.6, 5.6), c.ellipse(112.6, 118.2, 2.4, 1.9, -30)]), HR, 3, wave*.8); sol(c.ellipse(122.4, 128.4, 1.5, 2.4, -10), SK, 1.4)
c.fill(c.ellipse(113.2, 125.4, 1.7, 1.1), "#fff4e2"); c.fill(c.ellipse(112.7, 125.3, .85, 1.1), "#2a1a12"); c.fill(c.stroke([(111.4, 124.8, .4), (113.2, 124, .7), (115.3, 125.2, .5)]), "#4a2716", .9); c.fill(c.stroke([(111.4, 122.4, .4), (113.8, 121.4, .7), (116.4, 122.4, .4)]), "#6b4021", .7); c.fill(c.stroke([(109.8, 133.6, 1), (112.6, 133.9, .7)]), "#9b4136"); c.fill(c.ellipse(109.9, 130.2, .6, .4), "#6b3a28", .8)
# direk ve sag kol
sm = st*(c.Y > 112); c.mul(c.blur(c.shift(sm, -1.6, 1), .8), .72); sol(sm, [(0, "#3f2715"), (.55, "#99703f"), (1, "#f7dda8")], 1.2)
limb([(113, 151, 8), (110, 164, 7), (117, 171.4, 6), (128, 169, 5), (134, 164, 4)], b=c.bump(110, 160, 4, 5, 1.2)); fi = np.maximum.reduce([c.stroke([(132.6, 161.4+k*1.7, 1.8), (137, 160.6+k*1.7, 1.7), (139, 162+k*1.7, 1.2)]) for k in range(4)]); sol(fi, SK, 1.1)
sol(c.poly([(108, 148), (114, 144.6), (119, 148), (118, 157), (111, 160), (106.4, 156)], True), TU, 5, np.sin(c.Y*1.1+c.X*.5)*.8)

# ---- kesis: sol onde diz cokmus, elinde haç ----
kx, ky = 34, 268; WB = [(0, "#24170f"), (.35, "#5a4029"), (.62, "#8f6d47"), (.85, "#c4a270"), (1, "#f0d8a6")]
c.fill(c.blur(c.poly([(8, 268), (54, 268), (44, 275), (-4, 276)]), 1.6), "#24160e", .55)
rb = c.poly([(33, 228), (26, 233), (20, 246), (14, 262), (8, 270), (24, 272), (44, 271), (56, 270), (54, 262), (47, 252), (44, 238), (40, 230)], True); sol(rb, WB, 11, 1.0*np.sin((c.X*1.0-c.Y*.28)*.42)*np.clip((c.Y-236)/18, .1, 1)+c.noise(6, 4)*1.6)
hd = c.poly([(38, 208), (29, 210), (24, 219), (24, 230), (31, 235), (40, 233), (44, 226), (45, 217), (43, 211)], True); c.mul(c.blur(c.shift(hd, -.6, 2), 1), .7); sol(hd, WB, 7, np.sin((c.X-c.Y*.5)*.5)*.4); c.fill(c.blur(c.poly([(40, 212), (45, 217), (45, 228), (39, 230), (36, 221)], True), .5), "#1d1009", .9)
sol(c.poly([(41, 215), (45, 217.4), (47.4, 222), (45.6, 223.4), (45, 228), (41, 229), (38.8, 222)], True), SK, 4); c.fill(c.ellipse(43.8, 220.4, .8, .7), "#2f170f"); c.fill(c.stroke([(42.4, 218.6, .4), (44.8, 218.4, .6)]), "#5a3a26", .8); c.fill(c.stroke([(43.6, 225.4, .5), (45.4, 225.2, .8)]), "#5a2a20")
CX = [(0, "#2a160c"), (.6, "#7a4c28"), (1, "#dca868")]; x0, y0 = 65, 232
cs = np.maximum(c.stroke([(62.5, 256, 2.6), (67.5, 210, 2.6)], smooth=False), c.stroke([(56.5, 220.4, 2.5), (76, 222.6, 2.5)], smooth=False)); c.mul(c.blur(c.shift(cs, -.8, 1), .5), .7); sol(cs, CX, 1.3)
sol(np.maximum.reduce([c.stroke([(66, 222.6, 2.8), (65, 232, 2.4), (64, 242, 1.4)]), c.stroke([(58, 220, 1), (66, 223, 1.5), (74.6, 221.8, 1)]), c.ellipse(66.9, 219.6, 1.5, 1.8)]), [(0, "#7a5230"), (.6, "#e6c48c"), (1, "#fff8dc")], 1.2)
slv = c.poly([(38, 236), (46, 242), (56, 243), (60, 248), (56, 254), (46, 254), (36, 248)], True); c.mul(c.blur(c.shift(slv, -.6, 1.6), .8), .65); sol(slv, WB, 5, np.sin((c.X+c.Y*.4)*.5)*.6); sol(np.maximum(c.ellipse(61.4, 247.4, 3.4, 2.6, -20), c.ellipse(62.4, 250.8, 3, 2.2, -10)), SK, 2)

# ---- deniz kestanesi: halkalar icinde ----
ux, uy = 116, 275; c.mul(c.blur(c.ellipse(ux-4, uy+3.4, 12, 3.4), 1), .45)
sp = np.zeros_like(c.X)
def spines(d):
    for i in range(64):
        a = rng.uniform(-np.pi*1.1, .1*np.pi); r = rng.uniform(10.5, 13.6); d.line([(ux+np.cos(a)*6)*SS, (uy+np.sin(a)*4.8)*SS, (ux+np.cos(a)*r)*SS, (uy+np.sin(a)*r*.86)*SS], fill=255, width=3)
c.fill(c._draw(spines), "#33190f", .9); ub = c.ellipse(ux, uy-.6, 8.6, 6.8)
aa = np.arctan2(c.Y-uy+6, (c.X-ux)*.9); rr = np.hypot((c.X-ux)*.9, c.Y-uy+6); sol(ub, [(0, "#24110a"), (.45, "#6e4020"), (.75, "#b57d44"), (1, "#f7d79a")], 7, np.sin(aa*14)*np.sin(rr*2.6)*.55)
for rx, ry, a in ((17, 6.6, .85), (22, 8.6, .45)): c.fill(np.clip(1-abs(np.hypot((c.X-ux)/rx, (c.Y-uy)/ry)-1)*ry/.55, 0, 1)*(1-ub*(c.Y < uy+4)), "#fff2bc", a)
c.mul(np.clip((c.Y-262)/60, 0, 1), .6)
c.save("columbus")
