"""Sleep (c. 1937) uzerine: koltuk degneklerinin tasidigi dev uyuyan bas; bakis, durus ve yerlesim bizim."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from kit import Canvas, SS, curve
c = Canvas(288, 200, seed=5); L = np.array([.50, -.66, .56]); L /= np.linalg.norm(L); H = 160; B = c.bump

# ---- gok: ustte koyu mavi, ufukta soluk ----
wv = (c.noise(9, 60)-.5)*10
c.fill(np.ones_like(c.X), c.ramp((c.Y+wv)/H, [(0, "#143a6b"), (.25, "#23588c"), (.5, "#4a83ab"), (.72, "#86afc0"), (.9, "#c3d5cd"), (1, "#e6e6cf")]))
# ---- ova ----
c.vgrad(H, 200, [(0, "#93a5a4"), (.07, "#6d8893"), (.25, "#456880"), (.6, "#2a4964"), (1, "#152a44")])
c.px *= 1+((c.noise(.7, 9)-.5)*.16*(c.Y > H))[..., None]
# uzak tepe ve koy, sagda
m = c.poly(list(curve([(196, 160.4), (216, 157), (236, 152), (256, 149), (274, 150), (292, 153)]))+[(292, 161), (196, 161)])
c.fill(m, c.ramp((c.Y-147)/14, [(0, "#8a9890"), (1, "#5f7a85")]))
def house(x, y, w, h, tower=False):
    k = w*.6  # isik sagdan: sag yuz acik
    c.fill(c.poly([(x, y-h), (x+k, y-h), (x+k, y), (x, y)]), "#a99f8c"); c.fill(c.poly([(x+k, y-h), (x+w, y-h), (x+w, y), (x+k, y)]), "#f0e3c2")
    if tower: c.fill(c.poly([(x-.4, y-h), (x+w/2, y-h-3.4), (x+w+.4, y-h)]), "#8d6e5e")
    else: c.fill(c.poly([(x-.5, y-h), (x+1, y-h-1.6), (x+w-.6, y-h-1.6), (x+w+.5, y-h)]), "#a27a64")
    for i in range(int(w/3)): q = x+1.2+i*2.6; c.fill(c.poly([(q, y-h*.68), (q+.9, y-h*.68), (q+.9, y-h*.38), (q, y-h*.38)]), "#4c5a68")
for a in ((246, 151, 7, 5), (254, 150, 6, 6), (262, 150, 4.4, 12, True), (268, 151, 8, 6), (278, 152, 7, 5), (236, 155, 7, 4.5), (246, 155.6, 8, 5), (258, 155.6, 7, 5.5), (269, 156, 8, 4.6)): house(*a)

def shadow(x, y, l, w, a=.5):
    """Yerdeki golge sola ve biraz one duser."""
    s = c.stroke([(x, y, w), (x-l, y+l*.17, w*1.3)], smooth=False)
    c.fill(c.blur(s, .4)*np.clip(1.05-(x-c.X)/l, 0, 1), "#0c1a30", a)
# ---- kayik gibi koyu bicim ve kucuk insan ----
c.fill(c.poly([(16, 162.6), (36, 162), (32, 165.4), (20, 165.8)], True), "#26333f"); c.fill(c.stroke([(17, 162.6), (35, 162.1)], .6), "#8a8f86")
shadow(262, 172, 15, 1.6)
c.solid(np.maximum.reduce([c.stroke([(261, 172, 1.2), (261.6, 166, 1.8), (261.8, 162, 2.6)]), c.stroke([(263, 172, 1.2), (262.4, 166, 1.8)], smooth=False), c.ellipse(262, 158.4, 1.3, 1.6)]), [(0, "#1a222e"), (.6, "#5c5a58"), (1, "#d8c49c")], L, 1.4)

WOOD = [(0, "#24140c"), (.4, "#6e4526"), (.7, "#b9824a"), (1, "#f3d49a")]
def crutch(x, y, bx, by, w=1.9, k=1., sh=True):
    """x,y: catalin tasidigi nokta; bx,by: yere basan uc."""
    d = np.array([bx-x, by-y], float); d /= np.hypot(*d); p = np.array([-d[1], d[0]])
    P = lambda s, t, w: tuple(np.array([x, y])+d*t*k+p*s*k)+(w,)
    if sh: shadow(bx, by, 40, w*.9)
    arm = lambda s: c.stroke([P(0, 12, w), P(2.4*s, 8, w*.95), P(3.7*s, 3, w*.9), P(4.6*s, -1.8, w*.95)])
    c.solid(np.maximum.reduce([c.stroke([P(0, 10, w*1.15), (bx, by, w*.8)], smooth=False), arm(1), arm(-1), c.stroke([P(-4, .8, w), P(0, 2.4, w*1.1), P(4, .8, w)])]), WOOD, L, 1.3)
    c.fill(c.stroke([P(-1, 12.5, 1.5*k), P(1, 12.5, 1.5*k)], smooth=False), "#d9c39a", .8)

# basin yerdeki genis golgesi
c.fill(c.blur(c.ellipse(120, 180, 92, 7, 1), 4), "#0c1a30", .38)
# ---- arkadaki degnekler ----
for a in ((118, 78, 113, 168), (146, 92, 151, 169), (190, 116, 186, 168), (212, 112, 217, 169)): crutch(*a, w=1.4, k=.8)

# ---- bas: tam yandan, one egik ----
out = [(52, 56), (58, 55), (64, 60), (74, 66), (84, 63), (94, 55), (106, 44), (120, 31), (138, 20), (160, 15), (182, 18), (200, 28), (210, 40), (214, 49), (213, 56), (219, 63), (228, 71), (236, 79), (236, 86), (229, 89), (221, 89), (222, 94), (225, 99), (222, 103), (218, 104), (221, 108), (219, 113), (212, 115), (213, 121), (208, 129), (197, 131), (184, 124), (170, 112), (152, 100), (132, 90), (112, 82), (94, 79), (78, 83), (68, 78), (62, 74), (61, 84), (63, 98), (62, 110), (56, 117), (49, 112), (47, 98), (46, 82), (46, 66)]
f = c.poly(out, True)
def inflate(m):
    """Maskeyi balon gibi sisirir: Poisson denklemi, yarim birimlik agda."""
    q = 2; s = m[::SS//q, ::SS//q] > .5; h, w = s.shape; i = s.ravel().astype(float)
    ex = i[:-1]*i[1:]; ex[w-1::w] = 0; ey = i[:-w]*i[w:]
    u = np.sqrt(np.clip(spsolve(diags([np.full(h*w, 4.), -ex, -ex, -ey, -ey], [0, 1, -1, w, -w], format="csc"), i), 0, None)*2).reshape(h, w)/q
    return gaussian_filter(np.asarray(Image.fromarray(u.astype(np.float32)).resize((c.W, c.H), Image.BICUBIC), float), SS*.7)
def crease(pts, depth, r=.7, w=1.2): return -c.blur(c.stroke([p if len(p) > 2 else p+(w,) for p in pts]), r)*depth
z = inflate(f)*.9
z += B(193, 62, 10, 7.5, 5, 25)-B(209, 60, 4, 6, 1.6, 20)+B(196, 46, 15, 4.5, 2.4, 28)-B(191, 53, 11, 3, 1.4, 25)   # goz kapagi, kas
z += B(188, 92, 14, 13, 4)+B(202, 122, 9, 6, 3)+B(224, 84, 4.4, 4, 2.4)-B(215, 88, 3, 6, 1.4, 25)   # yanak, cene, burun kanadi
z += B(217, 99, 7, 3.2, 2.6, 10)+B(214, 108.5, 7, 3.2, 2.8, 5)+B(160, 40, 32, 16, 3.5, -10)
z += crease([(180, 62, .6), (186, 68, 1.4), (194, 71.5, 1.6), (202, 71, 1.2), (206, 68, .5)], 2.4, .5)
z += crease([(182, 55, .4), (191, 54, 1.2), (201, 58, 1.2), (206, 63, .4)], 1.2, .8)
z += crease([(203, 102, .8), (210, 103, 1.4), (221, 103.8, 1.4)], 3, .5)+crease([(217, 82, .6), (208, 91, 1.4), (201, 104, .7)], 1.6, 1.4)
for q, a in (([(200, 60), (208, 64), (213, 63)], 1.2), ([(176, 66), (182, 74), (192, 78), (202, 77)], 1.0), ([(196, 106), (194, 114), (199, 121)], 1.3), ([(168, 100), (178, 110), (190, 116)], 1.5), ([(166, 92), (178, 101), (188, 104)], .9), ([(204, 116), (209, 116.5), (213, 115)], 1.5)): z += crease(q, a, 1.2, 1.3)
for x, y in ((168, 111), (203, 128), (97, 76), (69, 78), (233, 86), (223, 105)): z += B(x-5, y-3, 3, 4, 1.4)+B(x+5, y-2, 3, 4, 1.4)-B(x, y-1, 3.2, 5, 1.6)   # degnek uclarinda ezilen et
for q in ([(180, 26), (192, 32), (202, 42)], [(174, 30), (187, 36), (198, 47)]): z += crease(q, .6, .9)
# boyundan kuyruga giden yumusak kivrimlar
for q, a in (([(54, 60), (66, 66), (80, 69), (98, 62), (118, 50)], 1.5), ([(56, 65), (68, 73), (84, 74), (104, 70), (126, 70)], 1.6), ([(92, 77), (112, 77), (134, 83)], 1.1), ([(51, 62), (51, 82), (54, 98), (54, 112)], 1.5), ([(57, 66), (57, 82), (59, 98)], 1.1)): z += crease(q, a, 1.5, 1.6)
SKIN = [(0, "#2c2622"), (.2, "#5d4a38"), (.42, "#a07c52"), (.62, "#d3aa6e"), (.8, "#f0d39a"), (1, "#fff3cf")]
v = c.light(z, L); ao = np.clip((gaussian_filter(z, SS*3)-z)*.16, 0, .4)
c.fill(f, c.ramp(np.clip(v*.62+.33-ao, 0, 1), SKIN))
c.fill(f*c.blur(np.clip((c.Y-.42*c.X-28)/40, 0, 1), 3), "#3c4c5e", .22)   # alt yanda gokten serin yansima
for x, y, a, b, t in ((190, 94, 13, 9, .22), (232, 83, 5, 5, .22), (150, 80, 7, 9, .14)): c.fill(c.blur(c.ellipse(x, y, a, b), 3)*f, "#c9684a", t)
c.fill(c.blur(np.maximum(c.ellipse(218, 99.5, 8, 2.8, 14), c.ellipse(215, 108, 7, 2.8, 5)), .8)*f, "#b0573f", .4)
# kapali goz, kirpik, kas, agiz, burun deligi
lid = [(180, 62, .4), (186, 68, 1.1), (194, 71.8, 1.4), (202, 71.4, 1.1), (206, 68.4, .4)]
c.fill(c.stroke(lid), "#3a2114", .95); lp = curve([p[:2] for p in lid], False, 8)
for i in range(4, len(lp)-1, 3):
    x, y = lp[i]; s = (x-192)/14; c.fill(c.stroke([(x, y, .7), (x+s*1.6+.3, y+2, .6), (x+s*3.4+1, y+3.4-abs(s), .3)]), "#3a2114", .85)
c.fill(c.stroke([(203, 102, .4), (210, 103.2, .9), (221, 104, 1)])*f, "#4a1f16", .9); c.fill(c.blur(c.ellipse(229, 87, 3, 1.1, 5), .3)*f, "#2c150f", .85)
def brow(d):
    for x in np.arange(181, 209, .8):
        t = (x-181)/28; y = 45+9*t*t-4*np.sin(t*np.pi)+1.5
        for o in (0, 1.1, 2): d.line([x*SS, (y+o)*SS, (x+2.4)*SS, (y+o-1)*SS], fill=200, width=2)
c.fill(c._draw(brow)*f, "#6b4a30", .55)
# kulak
ear = c.poly([(145, 60), (150, 54), (158, 55), (163, 62), (163, 72), (160, 80), (156, 85), (151, 82), (149, 74), (145, 67)], True)
c.mul(c.blur(c.shift(ear, -2.5, 2), 1.4)*f, .5); c.solid(ear, SKIN, L, 3, bump=-B(155, 69, 3.2, 7, 3, -8)+B(155, 81, 3, 3, 1))
c.fill(c.blur(c.stroke([(149, 63, .8), (154, 59, 1.3), (159, 63, 1.3), (159, 71, 1), (155, 76, .6)]), .3), "#5d3a26", .6)
# kulagin arkasindan sarkan koyu kumas
# ustten boynun kivrimina girer, asagida sivri uclarla biter
cl = c.poly(list(curve([(146, 57), (139, 58), (131, 61), (124, 66), (121, 72)]))+list(curve([(121, 72), (123, 84), (120, 97), (121, 108), (118, 121)]))+list(curve([(118, 121), (125, 116), (130, 111)]))+list(curve([(130, 111), (133, 119), (135, 128)]))+list(curve([(135, 128), (140, 118), (143, 106)]))+list(curve([(143, 106), (145, 95), (143, 82), (147, 70), (146, 57)])))
c.mul(c.blur(c.shift(cl, -4, 3), 1.8)*f, .4)
def fold(top, mid, low, end):
    """Kat, ustteki tek noktadan asagi dogru acilir."""
    return curve([(143, 58), top, mid, low, end], False, 10)
fd = np.zeros_like(z)
for q, a in ((fold((131, 66), (127, 82), (124, 100), (121, 114)), 2.6), (fold((135, 67), (132, 84), (130, 98), (130, 110)), 3.2), (fold((139, 68), (137, 86), (137, 104), (136, 122)), 2.8), (fold((142, 68), (140, 82), (141, 96), (140, 112)), 2.0)): fd += crease([tuple(p)+(1.1,) for p in q], a, .9)
c.solid(cl, [(0, "#090d15"), (.35, "#1d2735"), (.65, "#3d4b5b"), (.85, "#71818a"), (1, "#a9b3ae")], L, 2.2, bump=c.blur(fd, .5)*.8+c.noise(9, 4)*3)

# ---- ondeki degnekler: tepeleri eti kaldirir ----
for a in ((72, 81, 65, 185, 1.8, .9), (97, 76, 88, 178, 1.7, .9), (168, 112, 164, 184, 2, 1.), (203, 129, 203, 189, 2.1, 1.), (223, 107, 228, 181, 1.7, .75), (233, 88, 245, 186, 1.9, .9)): crutch(*a)

# ---- kopek: one yakin, saga bakar, cenesi kucuk degnekte ----
FUR = [(0, "#1c1714"), (.4, "#5b4836"), (.7, "#a98a62"), (1, "#f0dab0")]
D = lambda p: [(100+q[0]*1.35, 190+q[1]*1.35)+tuple(w*1.35 for w in q[2:]) for q in p]; S = lambda p, **k: c.stroke(D(p), **k)
shadow(112, 191, 38, 7, .45)
far = np.maximum(S([(8, -11, 2.6), (7.6, -5, 1.5), (8.4, 0, 1.4)]), S([(-9, -11, 3), (-10.6, -6, 1.7), (-9, -1, 1.3)])); c.solid(far, [(0, "#14110f"), (.6, "#4a3b2e"), (1, "#8a7050")], L, 1.6)
dog = np.maximum.reduce([c.poly(D([(11, -17.6), (4, -16.8), (-3, -17), (-9, -18), (-14, -15.6), (-14.6, -10.6), (-9, -9.8), (-3, -10.6), (3, -8.6), (9, -7.4), (13, -10), (13.6, -14)]), True),
    S([(10.4, -11, 4), (11.4, -5.4, 2), (10.6, 0, 1.5), (12.4, 1.2, 1.4)]), S([(-11.6, -13, 5), (-11.8, -8, 3.2), (-14.4, -4.8, 1.8), (-12.6, .6, 1.5), (-11, 1.2, 1.4)]), S([(-14, -15, 1.7), (-17, -10, 1.3), (-16.8, -5, 1), (-18.6, -2, .6)]),
    S([(10, -14, 6), (15, -15.6, 4.8)]), c.ellipse(*D([(17.6, -15.6)])[0], 4.8, 4, 25), S([(19, -14.6, 4), (24.6, -11.4, 2.5)])])
c.solid(dog, FUR, L, 3.6); c.fill(S([(16, -17.6, 1.8), (14.6, -13.8, 3), (15.2, -10.2, 1.6)]), "#3b2a20")
c.fill(S([(18.8, -15.8, .7), (20, -15, .8), (21.4, -15, .6)]), "#140d0a"); c.fill(c.ellipse(*D([(25.4, -11.7)])[0], 1.2, 1.1), "#140d0a")
crutch(*D([(22.2, -11.2)])[0], *D([(23.4, 2)])[0], w=1.2, k=.6)
c.mul(np.clip((c.Y-184)/30, 0, 1), .7)
c.save("sleep")
