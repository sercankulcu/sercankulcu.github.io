"""Portrait of Pablo Picasso in the Twenty-First Century (1947) uzerine: kaide ustunde yumusak bust, kaya, boynuz, kasik dil, mandolin, cicekler."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve
c = Canvas(240, 284, seed=13); L = np.array([-.56, -.58, .59]); L /= np.linalg.norm(L); H = 226

# ---- gok ve ova: koyu tepeden altin ufka ----
c.vgrad(0, H, [(0, "#2c3f52"), (.3, "#56727c"), (.58, "#a3a988"), (.82, "#e3c67c"), (1, "#f8df96")])
k = np.clip((c.noise(6, 34)*.75+c.noise(2, 12)*.25-.52)*4, 0, 1)*(c.Y < H-20); c.fill(k, "#e8d6a4", .30); c.fill(c.shift(k, 0, 3)*(1-k), "#31424c", .22)
m = c.poly(list(curve([(-2, 221), (22, 215), (46, 219), (70, 217), (108, 222), (150, 222), (186, 216), (214, 219), (242, 213)]))+[(242, 230), (-2, 230)]); c.fill(m, c.ramp(c.X/240, [(0, "#a9824f"), (1, "#7f6547")]))
c.vgrad(H, 284, [(0, "#d8ac62"), (.2, "#b9813f"), (.6, "#865428"), (1, "#4a2c18")]); c.px *= 1+((c.noise(.7, 7)-.5)*.22*(c.Y > H))[..., None]

ST = [(0, "#2f211c"), (.28, "#6d4e3a"), (.52, "#aa8258"), (.76, "#dfbd88"), (1, "#fff0c8")]
BONE = [(0, "#39291f"), (.35, "#87694b"), (.65, "#cfae7c"), (1, "#fff3cf")]
SV = [(0, "#22262e"), (.3, "#5f6871"), (.55, "#a9b0b0"), (.78, "#e6e4d6"), (1, "#ffffff")]
def cast(m, dx, dy, r, a, on=1.): c.mul(c.blur(c.shift(m, dx, dy), r)*on, a)

# ---- kaide: klasik pervazlar, yontulmus tas ----
c.mul(c.blur(c.poly([(100, 272), (196, 268), (242, 280), (242, 290), (120, 290)]), 2.5), .4)
def slab(x0, x1, y0, y1, top=0, tone=1.):
    d = 13; f = c.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); s = c.poly([(x1, y0), (x1+d*tone, y0-4*tone), (x1+d*tone, y1-4*tone), (x1, y1)])
    n = c.noise(2.4, 3.4)*.42+c.noise(.8, .8)*.18
    c.fill(f, c.ramp(np.clip(n+.36+(x0-c.X)/(x1-x0)*.16, 0, 1), [(0, "#735338"), (.5, "#bd976a"), (1, "#f0d6a4")])); c.fill(s, c.ramp(n, [(0, "#2f211b"), (1, "#7a5b42")]))
    t = c.poly([(x0, y0), (x0+d*tone, y0-4*tone), (x1+d*tone, y0-4*tone), (x1, y0)]); c.fill(t, "#f3dcae"); c.fill(c.stroke([(x0, y0), (x1, y0)], .8, False), "#fff2cc", .9)
    return f
slab(96, 180, 262, 273); slab(100, 176, 256, 262); die = slab(106, 170, 212, 256); slab(101, 175, 207, 213); slab(97, 179, 199, 207)
c.fill(die*np.clip((222-c.Y)/10, 0, 1), "#3f2a1e", .5)
# kaidedeki silik Velazquez yuzu: iki goz cukuru, burun sutunu, agiz, biyik
for x in (124, 151): c.fill(c.blur(c.ellipse(x, 226, 7, 3.6), 1)*die, "#4f3526", .62); c.fill(c.stroke([(x-6, 222.6, .6), (x, 220.6, 1.1), (x+6, 222.6, .6)])*die, "#ffe9bc", .6)
c.fill(c.blur(c.poly([(140, 222), (143.5, 238), (140, 240)]), .5)*die, "#4f3526", .6); c.fill(c.stroke([(136, 222, .8), (134, 237, 1.4)])*die, "#ffe9bc", .55)
c.fill(c.stroke([(119, 239, .5), (127, 244.6, 1.4), (137, 242.4, 1.8), (148, 244.6, 1.4), (156, 239, .5)])*die, "#4f3526", .7); c.fill(c.blur(c.ellipse(137.5, 249, 6, 1.6), .5)*die, "#4f3526", .6)

# ---- sirttaki dinozor omurgasi ----
sp = curve([(170, 116), (180, 136), (184, 158), (181, 180), (172, 198)], False, 6); sm = np.zeros_like(c.X)
for i in range(0, len(sp)-1, 3):
    x, y = sp[i]; d = sp[i+1]-sp[i]; d = d/np.hypot(*d); n = np.array([-d[1], d[0]])*-1; n = n if n[0] > 0 else -n; w = 5+7*np.sin(np.pi*(i+3)/(len(sp)+5))
    q = c.poly([(x-d[0]*3.6, y-d[1]*3.6), tuple(np.array([x, y])+n*w-d*2.2), tuple(np.array([x, y])+n*(w+2.4)+d*.4), tuple(np.array([x, y])+n*w*.8+d*2.4), (x+d[0]*3.4, y+d[1]*3.4)], True); c.solid(q, BONE, L, 3)

# ---- govde: kaidenin ustunden akan iki uzun sarkik kat ----
bd = c.poly([(116, 134), (113, 150), (105, 166), (98, 184), (96, 204), (99, 222), (105, 233), (112, 236), (119, 231), (124, 217), (129, 203), (135, 198), (141, 205), (145, 222), (150, 239), (157, 245), (165, 241), (171, 227), (175, 206), (179, 186), (181, 164), (176, 142), (168, 124), (140, 122)], True)
cast(bd, 6, 4, 2.4, .38); b = c.bump(107, 218, 11, 20, 7)+c.bump(158, 226, 12, 22, 8)+c.bump(118, 172, 14, 18, 4)+c.bump(160, 176, 14, 20, 4)-c.bump(134, 184, 5, 26, 5)+c.bump(136, 146, 15, 10, 4)
for i, (x0, x1) in enumerate(((112, 106), (121, 112), (152, 153), (164, 164))):
    c0 = np.array([(x0, 160), ((x0+x1)/2, 190), (x1, 224)], float); b = b-1.4*c.blur(c.stroke([tuple(p)+(2.2,) for p in c0]), 1)
b = b-2.2*c.blur(c.stroke([(122, 152, 1.4), (134, 156, 2.4), (150, 153, 2), (166, 146, 1)]), .9)-1.8*c.blur(c.stroke([(120, 144, 1), (134, 148, 2), (152, 145, 1.4)]), .8)
c.solid(bd, ST, L, 11, bump=b+c.noise(3, 3)*1.6)

# ---- bas: yumusak tas, profil sola bakar ----
hd = c.poly([(104, 62), (97, 70), (93, 80), (94, 88), (99, 92), (103, 96), (101, 104), (96, 110), (90, 115), (89, 120), (93, 123), (92, 127), (96, 131), (97, 137), (103, 144), (113, 149), (126, 149), (142, 144), (158, 138), (171, 124), (175, 104), (172, 82), (162, 66), (140, 58), (118, 57)], True)
cast(hd, 4, 6, 3, .42, bd); b = c.bump(104, 74, 12, 9, 5)+c.bump(122, 112, 13, 11, 7)+c.bump(105, 138, 9, 7, 5)+c.bump(96, 118, 7, 4, 3)-c.bump(110, 94, 9, 8, 7)+c.bump(144, 128, 18, 10, 4)
for q in ([(104, 78, .6), (114, 80, 1.6), (128, 84, .7)], [(102, 73, .5), (115, 73.6, 1.4), (130, 77, .6)], [(110, 112, .6), (108, 121, 1.6), (112, 132, 1), (120, 140, .5)], [(116, 113, .5), (117, 123, 1.3), (122, 134, .5)], [(120, 95, .5), (128, 98, 1.3), (136, 104, .5)], [(119, 89, .5), (130, 90, 1.2), (138, 95, .5)]): b = b-2.4*c.blur(c.stroke([p[:2]+(p[2]*1.4,) for p in q]), .6)
c.solid(hd, ST, L, 13, bump=b+c.noise(2.6, 2.6)*1.5)
# bos goz cukuru
sk = c.poly([(100, 91), (106, 86), (115, 86.6), (120, 92), (118, 99), (110, 102), (102, 99)], True); c.fill(c.blur(sk, 1.4)*hd, "#3a231a", .7); c.fill(sk, "#0e0a0c")
c.fill(c.stroke([(99, 89, .6), (106, 84.4, 1.6), (116, 85, 1.4), (121.4, 91, .6)]), "#f7dfae", .75)
# metal burun: goz cukurundan cikip kivrilan ilmek
ns = [(110, 95, 3.6), (103, 87, 4.6), (92, 85, 5.6), (80, 92, 6.6), (74, 104, 7.6), (78, 114, 7.6), (87, 114, 6), (95, 106, 4.8), (104, 98, 3.4)]
nm = c.stroke(ns); cast(nm, 3, 4, 1.4, .5, hd); c.solid(nm, SV, L, 3.6); c.fill(c.ellipse(80, 117, 1.9, 1.3, 20), "#1b1a20", .9)
# dudaklar
for q in ([(88, 121, 2), (94, 120.4, 4), (103, 122, 3), (111, 126, 1)], [(90, 129, 2), (96, 131.6, 4.2), (104, 130, 3), (111, 127, 1)]): c.solid(c.stroke(q), [(0, "#3a1712"), (.45, "#8d4a38"), (.8, "#d39372"), (1, "#ffe0bc")], L, 2)
c.fill(c.stroke([(88, 125.4, 1.6), (98, 126, 2.6), (110, 126.6, .8)]), "#1a0b0b")

# ---- beyaz sac tutamlari ve orgulu beyin ----
rng = np.random.default_rng(4); WH = [(0, "#4c443c"), (.45, "#a59a86"), (.75, "#e9dfc8"), (1, "#ffffff")]
for i in range(15):
    x, y = 158+i*1.1, 72+i*2.2; l = 26+12*np.sin(i*1.7); q = [(x, y, 2), (x+7, y+l*.32, 2.6), (x+5+3*np.sin(i), y+l*.68, 2), (x+11+2*np.cos(i*2), y+l, .7)]; c.solid(c.stroke(q), WH, L, 1.6)
for i in range(9):
    x = 104+i*7.6; y = 62-6.5*np.sin(np.pi*(i+.6)/9.4); s = 1 if i % 2 else -1; q = c.ellipse(x, y+s*1.6, 7.4, 4.6, s*34); cast(q, 1, 1.4, .8, .5, 1.); c.solid(q, [(0, "#4a2a26"), (.5, "#b57e68"), (.8, "#e9bfa0"), (1, "#ffeeda")], L, 3.4, bump=.5*np.sin((c.X*.6+s*c.Y)*2.2))

# ---- sarmal boynuz ----
t = np.linspace(0, 1, 150); a = -1.9+t*10.6; r = 27*np.exp(-1.75*t); w = 15*(1-t)**.85+1.4; hx, hy = 146+r*np.cos(a), 104+r*np.sin(a)
pts = list(zip(hx, hy, w))
hm = c.stroke(pts[::3]); cast(hm, 3, 5, 2, .45, np.maximum(hd, bd))
def seg(i0, i1):
    P = np.array(pts[i0:i1]); d = np.gradient(P[:, :2], axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); n = np.stack([-d[:, 1], d[:, 0]], 1); return P, n
P, n = seg(0, 150)
im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im); HN = [(0, "#241a16"), (.35, "#6f5438"), (.62, "#b99463"), (.85, "#eed29a"), (1, "#fff7d8")]
S = np.sin(np.linspace(-np.pi/2, np.pi/2, 17)); arc = np.concatenate([[0], np.cumsum(np.hypot(np.diff(hx), np.diff(hy)))]); fine = np.linspace(0, 1, 900)
X = np.array([np.interp(fine, t, hx), np.interp(fine, t, hy), np.interp(fine, t, w), np.interp(fine, t, n[:, 0]), np.interp(fine, t, n[:, 1]), np.interp(fine, t, arc)]).T
for i in range(899):
    for j in range(16):
        s = (S[j]+S[j+1])/2; rg = np.cos(X[i, 5]*2*np.pi/4.2+s*.8); N = np.array([X[i, 3]*s+X[i, 4]*rg*.42, X[i, 4]*s-X[i, 3]*rg*.42, np.sqrt(1-s*s)+.05]); N /= np.linalg.norm(N); v = np.clip((N@L*.5+.5-.15)/.85, 0, 1)*(1-.28*(rg < -.55))
        col = c.ramp(np.array(v), HN); q = [((X[a_, 0]+X[a_, 3]*S[b_]*X[a_, 2]/2)*SS, (X[a_, 1]+X[a_, 4]*S[b_]*X[a_, 2]/2)*SS) for a_, b_ in ((i, j), (i, j+1), (i+1, j+1), (i+1, j))]; d.polygon(q, fill=tuple(int(k*255) for k in col))
c.px = np.asarray(im, float)/255

# ---- basin uzerinde asili agir kaya ----
RK = [(0, "#2c221f"), (.3, "#66503f"), (.55, "#a5855d"), (.78, "#dcbf8c"), (1, "#fff1c6")]
rk = c.poly([(84, 38), (88, 26), (98, 19), (108, 10), (124, 6), (139, 9), (152, 7), (168, 15), (178, 24), (188, 30), (190, 40), (181, 47), (166, 49), (150, 53), (132, 50), (114, 51), (98, 48), (88, 46)])
c.mul(c.blur(c.ellipse(136, 58, 42, 5), 2)*np.maximum(hd, .0)*1., .5)
c.solid(rk, RK, L, 9, bump=c.noise(10, 12)*17+c.noise(3, 3.4)*4+c.noise(1, 1)*1.2)
for q in ([(108, 12), (112, 24), (108, 34), (114, 49)], [(152, 9), (148, 22), (156, 32), (152, 50)], [(112, 24), (124, 28), (130, 38)]): c.fill(c.stroke(q, .9)*rk, "#241814", .7); c.fill(c.shift(c.stroke(q, .7), .8, .6)*rk, "#ffe7b0", .4)

# ---- catal dil, gumus kasik ve mandolin ----
TG = [(0, "#4a1512"), (.4, "#a04a3c"), (.75, "#e39a80"), (1, "#ffe2d0")]
tg = np.maximum(c.stroke([(106, 126.4, 5), (92, 126.6, 6.6), (78, 131, 7), (66, 140, 6.4), (59, 151, 5), (57, 160, 2)]), c.stroke([(70, 136.5, 5), (58, 141, 4), (50, 150, 2.6), (48, 157, 1)])); cast(tg, 1, 3, 1.4, .55, hd); c.solid(tg, TG, L, 3, bump=-1.2*c.blur(c.stroke([(100, 126.4, 1), (80, 130.6, 1.4), (66, 141, 1)]), .5))
hn = c.stroke([(64, 141, 4.6), (55, 151, 3.6), (48.6, 163, 3), (44.6, 176, 3.2), (42.6, 188, 5)]); c.solid(hn, SV, L, 1.8)
for x, y, rr in ((59, 146.6, 3.6), (48.8, 162.6, 2.7), (44.4, 177, 2.8)): c.solid(c.ellipse(x, y, rr, rr*.8, -50), SV, L, 2)
bw = c.poly([(43, 184), (31, 190), (22, 203), (18, 219), (22, 234), (33, 242), (46, 241), (57, 231), (61, 216), (58, 201), (52, 190)], True)
c.solid(bw, SV, L, 5); inn = c.poly([(42, 189), (33, 194), (26, 205), (22.6, 219), (26, 231), (34, 238), (45, 237), (53, 229), (56.6, 215), (54, 202), (49, 193)], True)
c.solid(inn, SV, (.56, .58, .62), 11, bump=None); c.fill(inn*np.clip((214-c.Y+(40-c.X)*.6)/40, 0, 1), "#15191f", .45)
cast(c.ellipse(41, 217, 11, 14, 14), 2, 3, 1.6, .4, inn)
MD = [(0, "#32150a"), (.4, "#8d4a1e"), (.72, "#d98f45"), (1, "#ffe3a0")]
mb = c.poly([(41.6, 204), (36, 208), (31.6, 215), (31.4, 223), (36, 229), (42.6, 229.6), (48.6, 225), (50.4, 217), (47.6, 209)], True); nk = c.stroke([(42.2, 206, 3), (45, 196, 2.6), (47.6, 187, 2.6)], smooth=False)
c.solid(nk, [(0, "#1d0f0a"), (.6, "#6a3f22"), (1, "#d9a868")], L, 1.4); c.solid(c.poly([(46, 188), (49.6, 188.8), (52, 181), (47, 180)]), MD, L, 1.6); c.solid(mb, MD, L, 3)
c.fill(c.ellipse(41.8, 214, 2.9, 2.9), "#f6d98e"); c.fill(c.ellipse(41.8, 214, 2.2, 2.2), "#1a0c08"); c.fill(c.stroke([(36.4, 222.4), (43.4, 224)], 1.1, False), "#3a1a0c")
for k in (-.9, 0, .9): c.fill(c.stroke([(40+k, 223), (47.4+k*.6, 187)], .32, False), "#fff3cc", .9)

# ---- gogsun arasinda nergis ve golgesi, kaidede tek kirmizi karanfil ----
c.mul(c.blur(c.ellipse(139, 181, 6, 7), 1)*bd, .4); c.fill(c.stroke([(134, 178, 1.2), (136, 190, 1.2), (133, 199, .9)]), "#4d6a35")
for i in range(6):
    a = i*np.pi/3+.3; c.solid(c.ellipse(134+4.4*np.cos(a), 175+4*np.sin(a), 3.9, 2, np.degrees(a)), [(0, "#a59c80"), (.6, "#f2ead0"), (1, "#ffffff")], L, 1.8)
c.solid(c.ellipse(134, 175, 2.3, 2.1), [(0, "#9b5a10"), (.6, "#f0ae2e"), (1, "#fff0a0")], L, 1.6)
kx, ky = 76, 268; c.mul(c.blur(c.ellipse(kx+4, ky+4.4, 12, 2.4), .8), .4)
st = c.stroke([(kx+3, ky+1, 1.3), (kx+17, ky+5, 1.3), (kx+33, ky+7.6, 1.2)]); c.solid(st, [(0, "#1f3018"), (.6, "#5f8040"), (1, "#c9d48a")], L, .9)
for q in ([(kx+17, ky+5, 1.4), (kx+22, ky-1, 1), (kx+26, ky-2, .4)], [(kx+22, ky+6, 1.3), (kx+27, ky+10.6, .8), (kx+32, ky+11, .4)]): c.solid(c.stroke(q), [(0, "#1f3018"), (.6, "#6f9050"), (1, "#d5dfa0")], L, .8)
c.solid(c.stroke([(kx+1.6, ky+.6, 4.6), (kx+7, ky+2.4, 2.6)]), [(0, "#24381d"), (.6, "#6a8c48"), (1, "#d5dfa0")], L, 1.8)
for ring, rr, cl in ((13, 7.4, 0), (11, 5.6, 1), (8, 3.6, 2), (5, 1.6, 3)):
    for i in range(ring):
        a = i*2*np.pi/ring+ring*.7; px, py = kx-3+rr*np.cos(a)*.85, ky-.6+rr*np.sin(a)*.8; p = c.poly([(px+3.1*np.cos(a+g)*(.72+.28*(j % 2)), py+2.9*np.sin(a+g)*(.72+.28*(j % 2))) for j, g in enumerate(np.linspace(0, 2*np.pi, 11)[:-1])])
        c.mul(c.blur(c.shift(p, .6, .6), .4), .7); c.solid(p, [(0, "#4d0710"), (.5, "#bd1f24"), (.85, "#ee5a48"), (1, "#ffb4a0")], L, 1.8)
c.save("picasso")
