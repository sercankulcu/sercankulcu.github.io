"""Figure at a Window (1925) uzerine: pencereye yaslanan kiz, koy, mavi perdeler; oda yandan, kendi bakis acimizla."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(220, 288, seed=5); L = np.array([.58, -.50, .64]); L /= np.linalg.norm(L); X, Y = c.X, c.Y
# ---- kamera: x duvar boyunca, y yukari, z odaya dogru; duvar z=0 ----
CX, CY, CZ, FO, HX, HY = 1.0, 1.4, 2.9, 340, 110, 92; sn, cs = np.sin(np.radians(28)), np.cos(np.radians(28))
def P(x, y, z=0.):
    a, b = x-CX, z-CZ; d = -a*sn-b*cs; return HX+FO*(a*cs-b*sn)/d, HY+FO*(CY-y)/d
rx, rz = -sn+cs*(X-HX)/FO, -cs-sn*(X-HX)/FO
def plane(z): t = (z-CZ)/rz; return CX+t*rx, CY-t*(Y-HY)/FO
def quad(pts): return c.poly([P(*p) for p in pts])
def rect(x0, x1, y0, y1, z=0.): return quad([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])
line = lambda pts, w, col, a=1., sm=False: c.fill(c.stroke(pts, w, sm), col, a)
def fold(pts, h):
    """Yukaridan asagi inen kumas kivrimi: (x, y, genislik) noktalari, h yukseklik."""
    p = np.array(pts, float); y = p[:, 1]; q = curve(p[:, 1::-1]); x = np.interp(Y, q[:, 0], q[:, 1]); w = np.interp(Y, y, p[:, 2])
    k = np.clip((Y-y[0])/10, 0, 1)*np.clip((y[-1]-Y)/10, 0, 1); k = k*k*(3-2*k)
    return h*k*np.exp(-((X-x)/w)**2)

# ---- duvar ve zemin ----
wx, wy = plane(0.); wall = np.clip((wy+.004)*120, 0, 1)
c.fill(np.ones_like(X), c.ramp((wx+2)/2.5, [(0, "#7b746a"), (.35, "#958c7e"), (.75, "#a69c8b"), (1, "#8f8576")]))
c.px *= 1+((c.noise(10, 10)-.5)*.12+(c.noise(.8, 1.2)-.5)*.04)[..., None]
c.mul(np.clip((1.0-wy)/1.3, 0, 1), .72); c.mul(np.clip((wy-1.9)/.6, 0, 1), .75)
t = CY*FO/np.maximum(Y-HY, 1); fx, fz = (CX+t*rx)/.21, (CZ+t*rz)/.21; fl = 1-wall
c.fill(fl, c.ramp((fz*.21)/1.3, [(0, "#8a5c46"), (.4, "#a87254"), (1, "#8a5a45")]))
k = np.floor(fx)*7.13+np.floor(fz)*3.71; c.px *= 1+(((np.sin(k*12.9)*43758.5) % 1-.5)*.17*fl)[..., None]
sz = np.maximum(CY*FO/t/CY*.21, 1)
j = np.maximum(np.clip(1.2-abs((fx+.5) % 1-.5)*sz/.6, 0, 1), np.clip(1.2-abs((fz+.5) % 1-.5)*sz*.62/.6, 0, 1)); c.fill(j*fl, "#56372c", .55)
c.mul(np.clip(1-abs(fz)*.21/.16, 0, 1)*fl, .62)

# ---- pencere boslugu ve manzara ----
A, B0, S, T = -1.2, .10, .93, 2.0
op = rect(A, B0, S, T); up = (Y < 160)
c.vgrad(20, 90, [(0, "#a3bfd0"), (.5, "#c6d4d5"), (1, "#ece3cc")], op)
c.fill(np.clip((c.noise(2.6, 28)-.54)*3, 0, 1)*op*(Y < 82), "#f5f0e3", .55)
def hill(pts, base, a, b, tex):
    m = c.poly(list(curve(pts))+[(220, base), (0, base)])*op; n = np.clip(c.light(c.noise(2.6, 6)*7, L)*.8+.1, 0, 1)
    c.fill(m, c.ramp(n*tex+(1-tex)*.5, [(0, a), (1, b)]))
hill([(0, 79), (52, 78), (74, 81), (100, 83), (128, 80), (146, 77), (168, 79), (220, 78)], 91, "#8799a9", "#aebabd", .4)
hill([(0, 78), (50, 79), (64, 81), (80, 84.5), (96, 87), (112, 89.5), (124, 91.5)], 92, "#6f7b74", "#c0b08e", .9)
hill([(120, 92), (140, 90), (152, 87), (166, 85), (220, 82)], 92, "#74807c", "#b9ad91", .9)
sea = op*(Y >= 91.5); d = np.clip((Y-91)/55, 0, 1)
c.vgrad(91.5, 148, [(0, "#a9c5ce"), (.12, "#80a9be"), (.5, "#5b8bab"), (1, "#40708f")], sea)
c.fill(np.clip((c.noise(.55, 7)-.56)*6, 0, 1)*sea, "#d3e3e4", .55); c.fill(np.clip((c.noise(.9, 11)-.57)*6, 0, 1)*sea*d, "#2f5f80", .6)
box = lambda a, b, e, f: c.poly([(a, b), (e, b), (e, f), (a, f)])
c.fill(box(0, 90.9, 220, 91.6)*op, "#ecdfbd", .8)
for hx, hy, w, h in ((65, 88.4, 3.6, 2), (71, 87.6, 3, 1.8), (76, 89, 3.4, 1.8), (66.6, 91, 4.4, 2.4), (72, 91, 3.4, 2), (78, 91, 4.4, 2.2), (85, 91, 3, 1.6), (92, 91, 3.6, 1.5), (144, 91, 3.4, 1.8)):
    c.fill(box(hx, hy-h, hx+w, hy)*op, "#f3e9d6"); c.fill(box(hx-.2, hy-h-.7, hx+w+.2, hy-h)*op, "#b98566"); c.fill(box(hx, hy-h, hx+w*.32, hy)*op, "#a8a29c"); c.fill(box(hx, hy+1, hx+w, hy+1+h)*op, "#e6ecea", .35)
# minik yelkenli
bx, by = 89, 112
c.fill(c.poly([(bx, by-12), (bx, by-1), (bx+6, by-1)]), "#fffaf0"); c.fill(c.poly([(bx-.6, by-10), (bx-.6, by-1), (bx-4, by-1)]), "#c9d3d8")
c.fill(c.poly([(bx-5.4, by-.4), (bx+7, by-.4), (bx+5, by+1.8), (bx-3.8, by+1.8)]), "#4a3a36"); c.fill(c.blur(box(bx-3, by+2.4, bx+5, by+7), .5), "#e6ecea", .4)

# ---- pervaz: duvar kalinligi, kasa, denizlik ----
G = [(0, "#27413f"), (.4, "#4f7470"), (.72, "#86a69b"), (1, "#c8d9c9")]
jam = quad([(A, S, 0), (A, T, 0), (A, T, -.16), (A, S, -.16)])*op; c.fill(jam, "#a9c0b2"); line([P(A, S, -.16), P(A, T, -.16)], .8, "#5d7c74")
top = quad([(A, T, 0), (B0, T, 0), (B0, T, -.16), (A, T, -.16)])*op; c.fill(top, "#47645f")
sl = quad([(A, S, 0), (B0, S, 0), (B0, S, -.16), (A, S, -.16)]); c.fill(sl, "#b4cabb")
fr = np.clip(rect(A-.06, B0+.06, S-.02, T+.06)-op, 0, 1); c.mul(c.blur(c.shift(rect(A-.06, B0+.06, S-.1, T+.06), -2, 3), 1.6)*(1-op)*(1-fr), .65); c.solid(fr, G, L, 2.2)
c.fill(quad([(A-.09, S, .07), (B0+.09, S, .07), (B0+.09, S, -.01), (A-.09, S, -.01)]), "#c3d5c5")
c.solid(quad([(A-.09, S, .07), (B0+.09, S, .07), (B0+.09, S-.07, .07), (A-.09, S-.07, .07)]), G, (.2, -.3, .85), 2.4)
c.mul(c.blur(rect(A-.12, B0+.06, S-.16, S-.07), 1.8)*(1-rect(A-.2, B0+.2, S-.07, S+.05, .07)), .70)

# ---- mavi perdeler (dunya koordinatinda kivrim) ----
B = [(0, "#17304e"), (.3, "#2b527a"), (.6, "#41719b"), (.84, "#6f9dbf"), (1, "#a9cbdc")]
swing = lambda q: .62*np.sin(q+1.1*np.sin(q*.37+1)+.8*np.sin(q*.19))+.38*np.sin(q*.53+2+.7*np.sin(q*.23))
cx, cy = plane(.09); wob = (c.noise(22, 5)-.5)*.045
def drape(m, wave, amp, sh=(-3, 2)):
    c.mul(c.blur(c.shift(m, *sh), 1.8)*(1-m), .6); c.solid(m, B, L, 3, bump=amp*wave+c.noise(12, 1.5)*1.4)
def edge(xs, ys): return [P(a, b, .09) for a, b in curve(list(zip(xs, ys)))]
drape(c.poly(edge([-.13, -.11, -.05, -.09, -.13], [T, 1.6, 1.15, .8, .50])+[P(a, .505+.014*np.sin(a*62)+.008*np.sin(a*27), .09) for a in np.linspace(-.12, .235, 40)]+edge([.24, .25, .21, .26, .27], [.52, .8, 1.15, 1.6, T])), swing((cx+wob)*2*np.pi/.066), 1.9)
drape(c.poly(edge([-1.31, -1.30, -1.29], [T, 1.5, .95])+edge([-1.14, -1.13, -1.05], [.95, 1.5, T])), swing((cx+wob*.7)*2*np.pi/.055), 1.5)
hem = [P(a, 1.83+.016*np.sin(a*44)+.02*np.sin(a*9), .11) for a in np.linspace(.28, -1.33, 90)]
drape(c.poly([P(-1.33, 2.08, .11), P(.28, 2.08, .11)]+hem), swing((cx+wob*.5)*2*np.pi/.073)*np.clip((2.10-cy)/.10, .25, 1), 1.8, (-1, 5))
a, b = P(-1.42, 2.09, .12), P(.36, 2.09, .12); c.solid(c.stroke([a+(2.6,), b+(3.4,)]), [(0, "#33251d"), (.6, "#7d6148"), (1, "#cfae82")], L, 1.5)
for p in (a, b): c.solid(c.ellipse(*p, 2.9, 2.9), [(0, "#33251d"), (.6, "#8d6d50"), (1, "#e4c698")], L, 2)

# ---- iceri acilmis camli kanat (solda) ----
W0, Wd = (A, .04), (-.02, .50)
K = lambda u, v: P(W0[0]+u*Wd[0], T-.02-v*(T-.02-S-.02), W0[1]+u*Wd[1])
q = lambda a, b, d2, e: c.poly([K(a, b), K(d2, b), K(d2, e), K(a, e)])
leaf = q(0, 0, 1, 1); c.mul(c.blur(c.shift(leaf, -8, 7), 4)*(1-leaf)*(X < 48), .72); c.solid(leaf, G, L, 1.8)
gl = np.maximum.reduce([q(.15, a, .87, b) for a, b in ((.05, .34), (.375, .645), (.68, .95))])
xa, xb = K(0, 0)[0], K(1, 0)[0]; u = np.clip((X-xa)/(xb-xa), 0, 1); s0 = K(0, 0)[1]+(K(1, 0)[1]-K(0, 0)[1])*u; s1 = K(0, 1)[1]+(K(1, 1)[1]-K(0, 1)[1])*u; v = (Y-s0)/(s1-s0)
c.fill(gl, c.ramp(v, [(0, "#7393a5"), (.3, "#a6bec8"), (.52, "#d6dbd2"), (.54, "#6b93aa"), (1, "#3b6683")]))
c.fill(q(0, .46, 1, .61)*gl, "#8d8f80", .75)            # camda yansiyan beyaz evler
for a, b, d2, e in ((.14, .42, .46, .61), (.48, .47, .68, .61), (.70, .43, .92, .61)): c.fill(q(a, b, d2, e)*gl, "#f1ecdf"); c.fill(q(d2-.08, b, d2, e)*gl, "#a5adb3")
for a, b in ((.20, .455), (.31, .455), (.20, .53), (.31, .53), (.53, .52), (.75, .47), (.75, .55)): c.fill(q(a, b, a+.06, b+.032)*gl, "#4c6272")
c.fill(gl*np.clip((c.noise(.6, 4)-.55)*6, 0, 1)*(v > .62), "#b9d0d6", .5); c.fill(gl*np.clip(1-abs(X*.9+Y*.35-55)/4, 0, 1), "#f4f8f5", .3)
c.mul(np.clip(gl-c.shift(gl, -1, 1), 0, 1), .6)

# ---- denizlikteki beyaz ortu (sagda) ----
E = lambda x, y, z=.085: P(x, y, z)
cl = c.poly([E(-.31, S+.006, -.08), E(-.09, S+.006, -.08), E(-.07, S, .08), E(-.062, .82), E(-.075, .735), E(-.12, .738), E(-.165, .70), E(-.215, .70), E(-.27, .655), E(-.322, .672), E(-.325, .80), E(-.32, S, .08)], True)
c.mul(c.blur(c.shift(cl, -4, 3), 1.8)*(1-cl), .5); ey = E(-.2, S, .08)[1]; ex = [E(a, .9)[0] for a in (-.29, -.235, -.175, -.115)]
b = sum(fold([(x, ey-9, w*.8), (x+k, ey+8, w), (x-k*2, ey+44, w*1.5)], h) for x, w, k, h in zip(ex, (1.6, 2.4, 1.4, 2), (.8, -.9, 1.2, -.5), (2.2, 3.4, 1.6, 2.8)))
c.solid(cl, [(0, "#5c6c80"), (.35, "#a3b0ba"), (.62, "#dfe3df"), (1, "#fffdf4")], L, 3, bump=b); c.fill(cl*np.clip((ey-Y)/2, 0, 1), "#fffcf2", .7)

# ---- figur: yandan arkadan, pencereye egilmis ----
SK = [(0, "#5a3427"), (.35, "#a06a4e"), (.62, "#d6a27c"), (.85, "#f1cfaa"), (1, "#fff0d6")]
SD = [(0, "#40251e"), (.45, "#7d4f3c"), (.78, "#b07e60"), (1, "#d9ae88")]
SH = [(0, "#141722"), (.5, "#2c3346"), (1, "#7d8798")]
c.fill(c.blur(c.poly([(108, 264), (92, 257), (76, 254), (48, 258), (14, 268), (6, 280), (40, 283), (82, 274), (102, 269)], True), 2.6), "#2c1813", .6)
# arka bacak: parmak ucunda
c.solid(c.stroke([(90, 214, 14), (84, 230, 12), (80, 243, 8), (80, 253, 6)]), SD, L, 5)
s = c.poly([(76.4, 248.4), (79, 252), (82.6, 251.4), (86, 255.6), (90.6, 259), (90.4, 261.6), (86, 262), (81, 258.6), (77, 254)], True); c.mul(c.blur(c.shift(s, -1, 2), 1)*(1-s), .4); c.solid(s, SH, L, 2.4)
c.solid(c.stroke([(101, 214, 15), (101.4, 230, 13.4), (99.6, 245, 9), (99.2, 260, 7)]), SK, L, 5)
s = c.poly([(95, 256), (98.4, 259.6), (103.4, 259), (108, 260.6), (114, 261.6), (116, 263.6), (112, 265.4), (103, 266.4), (96.4, 266), (94.6, 262)], True); c.mul(c.blur(c.shift(s, -2, 2), 1.2)*(1-s), .35); c.solid(s, SH, L, 3)
# uzak kol denizlikte
fa = c.stroke([(118, 137, 8), (132, 139, 7.4), (144, 140.4, 5.4), (149, 141, 4.4)]); c.mul(c.blur(c.shift(fa, 0, 2.4), 1)*(1-fa), .6); c.solid(fa, SK, L, 3.6)
for i, (hx, hy) in enumerate(((154.6, 140), (155, 141.6), (153.8, 143.2))): c.solid(c.stroke([(148.4, 140+i*.9, 2.4), (hx, hy, 1.6)]), SK, L, 1.2)
# bas ve boyun
c.solid(c.stroke([(112, 121, 15), (118, 113, 11.6), (123, 106, 11.6)]), SK, L, 6)
face = c.poly([(124, 86), (131, 86.6), (136, 90), (137.4, 94.6), (137, 97), (139.4, 101), (138, 102.6), (138.4, 105), (137.2, 106.4), (137.4, 109), (134.6, 111.4), (128.6, 111), (122, 106), (118, 96)], True)
c.solid(face, SK, L, 6, bump=c.bump(131, 103, 4, 4, 1.4)-c.bump(134.6, 97, 2.4, 1.8, 1))
line([(132.6, 96.8, .5), (134.6, 97.8, 1.1), (136, 97.2, .5)], 1, "#3a201a", .9); line([(132.4, 93.6, .4), (134.8, 92.8, .9), (136.6, 93.6, .4)], 1, "#4a2c20", .75); line([(135.6, 106, .5), (138, 105.8, .8)], .8, "#8d4236", .8)
c.fill(c.blur(c.ellipse(131.6, 103.4, 3, 2.4), 1), "#d9805f", .3)
# elbise
DR = [(0, "#2c4a76"), (.3, "#5179a4"), (.55, "#8db0cb"), (.78, "#c6d8e2"), (.93, "#eef3f0"), (1, "#fffef8")]
out = [(114, 113.6), (106, 117), (98.5, 125), (93.5, 136), (91, 147), (84, 154), (77, 164), (74.6, 175), (77, 189), (76, 206), (70.6, 225), (72, 230), (78, 230), (84, 233), (91, 232.4), (97, 235.4), (104, 233.6), (110, 234.4), (116, 231), (121, 230), (121.6, 225), (118, 206), (117, 188), (117.6, 172), (114.4, 159), (112.4, 150), (117, 142), (123, 134), (126.4, 125), (122, 117.6)]
m = c.poly(out, True); c.mul(c.blur(c.shift(m, -5, 3), 3)*(1-m)*(Y > 143), .6); c.mul(c.blur(m, 1.6)*(1-m)*(Y > 225), .7)
b = c.bump(87, 169, 13, 14, 10)+c.bump(108, 172, 9, 15, 4.5)-c.bump(99.6, 178, 3.4, 13, 2.6)+c.bump(103, 128, 9, 9, 3, -40)-c.bump(100, 149.6, 24, 2.4, 3.2, 6)
for p, h in (([(81, 178, 1.8), (81.6, 204, 2.8), (77, 244, 3.4)], 4), ([(88, 184, 1.8), (88.6, 208, 2.6), (86, 246, 3.8)], 4.6), ([(96, 172, 1.6), (96.6, 206, 2.6), (95.6, 248, 3.4)], 3.4), ([(104, 180, 1.8), (104.4, 208, 2.6), (106, 248, 3.8)], 5), ([(111.6, 172, 1.8), (111.6, 206, 2.4), (115, 246, 3.2)], 3.4),
             ([(93, 149, 1.2), (89, 157, 1.6), (83, 178, 2)], 1.1), ([(99, 150, 1.2), (97.6, 158, 1.6), (93, 180, 2)], 1.1), ([(105, 151, 1.2), (105.6, 160, 1.6), (104, 178, 2)], 1), ([(110, 151, 1.2), (112, 160, 1.6), (113, 176, 2)], 1),
             ([(107, 119, 1.6), (99.6, 134, 1.6), (96, 152, 1.2)], 1.2), ([(113, 122, 1.6), (106, 137, 1.6), (101, 152, 1.2)], 1.2), ([(119, 128, 1.6), (112.4, 140, 1.6), (106.6, 152, 1.2)], 1.2)): b = b+fold(p, h)
c.solid(m, DR, L, 14, bump=b)
line([(91.6, 147, .8), (97, 149.6, 1.8), (104, 151, 2), (112.6, 150, .8)], 1, "#3f6590", .75, True); c.fill(m*np.clip((Y-196)/50, 0, 1), "#46688f", .18); c.mul(m*np.clip((92-X)/26, 0, 1), .82)
# yakin kol: dirsek pervazda, el yanakta
up = c.stroke([(116, 124, 13), (125, 134, 10.6), (134, 142, 8.6)]); c.mul(c.blur(c.shift(up, -2, 3), 1.2)*(1-up)*np.maximum(m, (Y > 138)), .6); c.solid(up, SK, L, 5)
fo = c.stroke([(134.6, 142, 8.4), (137, 131, 7.6), (136.4, 119, 5.2), (135, 114, 4.8)]); c.mul(c.blur(c.shift(fo, -1.6, 1.6), .8)*up, .6); c.solid(fo, SK, L, 4)
for i, (hx, hy) in enumerate(((128.6, 106), (130, 104), (132, 103.4))): c.solid(c.stroke([(133.4+i, 114, 3), (hx, hy, 1.7)]), SK, L, 1.3)
sv = c.poly([(110, 115.4), (106.6, 122), (109, 130), (114.6, 136.4), (121, 137.4), (126.6, 131), (127, 126), (122, 118), (116, 114)], True); c.mul(c.blur(c.shift(sv, -1.4, 2), 1)*(1-sv)*np.maximum(m, up), .55); c.solid(sv, DR, L, 6, bump=fold([(112, 117, 1.6), (116, 128, 2), (120, 144, 2)], 1.4)+fold([(118, 117, 1.6), (121.6, 126, 2), (125, 142, 2)], 1.2))
# sac: ensede toplanmis, koyu bukleler
HR = [(0, "#0b0708"), (.5, "#20130f"), (.78, "#422819"), (.94, "#74492d"), (1, "#a97a50")]
hair = c.poly([(133.6, 86.6), (127, 81.6), (118.6, 81.4), (111.4, 86), (108.4, 94), (109.6, 102), (114, 107.6), (120, 108.6), (125, 104.6), (127, 99), (129.4, 95), (133, 91)], True)
c.mul(c.blur(c.shift(hair, -1, 2.4), 1.4)*(1-hair)*(X < 130), .6)
rr = np.hypot((X-122)*.95, Y-107)+c.noise(7, 7)*3; st = np.sin(rr*2.1)+.7*np.sin(rr*1.13+1); c.solid(hair, HR, L, 10, bump=st*.24+c.noise(4, 4)*1.5)
cur = [[(111, 99, 4.8), (107.4, 105, 5), (109.4, 111, 4.6), (105.6, 117, 3.8), (106.4, 123, 1.6)], [(116, 105, 5), (112.6, 111, 5), (114.4, 117, 4.4), (110.8, 123, 3.4), (111.4, 128, 1.4)], [(121, 105, 4.6), (119, 111, 4.6), (120.4, 116, 3.8), (117.6, 121, 1.6)]]
cm = np.maximum.reduce([c.stroke(p) for p in cur]); c.mul(c.blur(c.shift(cm, -1.4, 1.6), .9)*(1-cm)*np.maximum(m, sv), .5)
for p in cur: c.solid(c.stroke(p), HR, L, 2.6, bump=np.sin(Y*1.5+X*.8)*.3)
c.mul(np.clip((Y-262)/60, 0, 1)*.6, .4)
c.save("window")
