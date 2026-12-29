"""Self-Portrait with Raphaelesque Neck (c. 1921) uzerine: uzun boyunlu genc ressam, arkasinda gun batiminda Cadaques koyu."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
W, H = 288, 222
c = Canvas(W, H, seed=23); X, Y = c.X, c.Y; rng = np.random.default_rng(8)
L = np.array([-.74, -.34, .58]); L /= np.linalg.norm(L); HZ = 74

def dabs(m, n, ln, wd, ang, jit=.08, spread=.35, a=.85):
    """Firca vurusu: alttaki rengi alir, biraz kaydirir, kisa cizgi olarak yatirir."""
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im); src = np.clip(c.px, 0, 1)
    ys, xs = np.nonzero(m[::3, ::3] > .5); k = rng.integers(len(ys), size=n)
    for y, x in zip(ys[k]*3, xs[k]*3):
        t = (ang(x/SS, y/SS) if callable(ang) else ang)+rng.normal()*spread; l = ln*SS*rng.uniform(.6, 1.3)/2; w = max(int(wd*SS*rng.uniform(.7, 1.3)), 1)
        col = np.clip(src[y, x]*(1+rng.normal()*jit)+rng.normal(size=3)*jit*.32, 0, 1)*255; dx, dy = np.cos(t)*l, np.sin(t)*l
        d.line([x-dx, y-dy, x+dx, y+dy], fill=tuple(int(v) for v in col), width=w)
    c.fill(m, np.asarray(im, float)/255, a)

# ---- gok ----
c.vgrad(0, HZ+4, [(0, "#8a86bd"), (.3, "#c494b8"), (.55, "#f0a78e"), (.8, "#fbcb7e"), (1, "#fee49a")])
for y, h, a in ((12, 5, .6), (27, 4, .7), (43, 3, .7), (56, 2, .6)):
    b = np.clip((c.noise(3, 30)-.5)*4, 0, 1)*np.exp(-((Y-y)/h)**2); c.fill(b, "#ffd9a2", a); c.fill(c.shift(b, 2, 2.6), "#a77fae", a*.6)
dabs((Y < HZ+3).astype(float), 4200, 10, 1.8, lambda x, y: -.08, .03, .15, .8)
# ---- tepeler, arka arkaya ----
def hill(top, y1, a, b, zs=1.):
    m = c.poly(list(curve(top))+[(top[-1][0], y1), (top[0][0], y1)]); z = c.noise(12, 12)*22*zs+c.noise(4, 5)*5*zs
    c.fill(m, c.ramp(np.clip(c.light(z, L)*.8+.12, 0, 1), [(0, a), (1, b)])); return m
m1 = hill([(-4, 55), (24, 50), (52, 46), (84, 52), (112, 60), (140, 66), (172, 70), (200, 72)], 90, "#8d6aa4", "#eea68c", .8)
m2 = hill([(200, 74), (222, 66), (244, 58), (268, 55), (292, 50)], 92, "#7d5f9f", "#e39a88", .8)
m3 = hill([(-4, 70), (20, 66), (44, 68), (70, 74), (96, 80), (116, 87)], 92, "#6a4a86", "#e98c5c")
dabs(np.maximum.reduce([m1, m2, m3]), 3400, 5, 1.5, .3, .06, .4, .75)
# ---- koy: gogun ve evlerin yansimasi ----
c.vgrad(88, 230, [(0, "#fbd08c"), (.09, "#eda394"), (.24, "#a98cc0"), (.46, "#5f78b8"), (1, "#34488a")])
sea = (Y >= 88).astype(float)
def house(x, y, w, h, k, rf):
    s = w*k; q = lambda p, col, a=1.: c.fill(c.poly(p), col, a)
    q([(x, y), (x+w, y), (x+w, y-h), (x, y-h)], "#fff0cf"); q([(x+w, y), (x+w+s, y), (x+w+s, y-h), (x+w, y-h)], "#b590b0")
    if rf: q([(x-.4, y-h), (x+w+s+.4, y-h), (x+w+s*.6, y-h-w*.2), (x+s*.6, y-h-w*.2)], "#cf6844")
    for i in range(max(int(w/3), 1)):
        a = x+(i+.5)*w/max(int(w/3), 1); q([(a-.5, y-h*.72), (a+.5, y-h*.72), (a+.5, y-h*.4), (a-.5, y-h*.4)], "#6c5a80", .9)
for y0, x0, x1, k in ((84, 26, 78, .8), (86.6, 14, 96, .9), (89.4, 6, 108, 1.), (92, 0, 114, 1.05)):
    x = x0+rng.uniform(0, 3)
    while x < x1:
        w = rng.uniform(5, 8.6)*k; house(x, y0, w, rng.uniform(5, 8.5)*k, rng.uniform(.25, .5), rng.random() < .6); x += w*rng.uniform(1.15, 1.7)
c.fill(((Y > 91.6) & (Y < 93.4) & (X < 122)).astype(float), "#f4c999")
top = c.px[int(66*SS):int(93*SS)][::-1]; rf = np.zeros_like(c.px); n = top.shape[0]; rf[int(93*SS):int(93*SS)+n] = top      # yansima
wv = np.clip((X < 128)*1.-np.clip((X-104)/20, 0, 1), 0, 1)*((Y >= 93) & (Y < 119))*np.clip(1.15-(Y-93)/26, 0, 1)
c.fill(wv*.7, rf*np.array([.92, .86, .98]))
c.fill(np.clip((c.noise(.7, 9)-.56)*6, 0, 1)*sea*(Y > 93), "#ffdba0", .6); c.fill(np.clip((c.noise(.9, 8)-.57)*6, 0, 1)*sea*(Y > 96), "#4f5fa6", .5)
dabs(((Y > 94)).astype(float), 5200, 8, 1.3, 0, .06, .1, .75)
# ---- sol onde yamac ve agac ----
bl = c.poly(list(curve([(-4, 150), (18, 152), (40, 160), (64, 173), (88, 186), (118, 198), (150, 206), (292, 212)]))+[(292, 230), (-4, 230)])
c.fill(bl, c.ramp(np.clip(c.light(c.noise(6, 8)*16+c.noise(2, 3)*3, L)*.8+.05, 0, 1), [(0, "#2d2a5c"), (.45, "#6d4c78"), (.75, "#c4735c"), (1, "#f4b266")])); dabs(bl, 2600, 6, 1.7, .5, .1, .4, .85)
BK = [(0, "#1c1433"), (.5, "#4f3550"), (.8, "#9a5f54"), (1, "#e09a62")]
c.solid(np.maximum.reduce([c.stroke(p) for p in ([(30, 172, 6), (33, 154, 4.6), (30, 138, 3.6), (34, 122, 2.4)], [(32, 148, 3), (44, 136, 2.2), (50, 126, 1.4)], [(31, 142, 2.6), (20, 132, 2), (14, 124, 1.2)])]), BK, L, 2.6)
def leaves(blobs, n, ln, pal):
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im); it = []
    for bx, by, rx, ry in blobs:
        for _ in range(int(n*rx*ry/60)):
            a, r = rng.uniform(0, 2*np.pi), rng.random()**.55; u, v = np.cos(a)*r, np.sin(a)*r; zz = np.sqrt(max(1-r*r, 0)); f = rng.random()
            it.append((f+zz*.4, bx+u*rx*1.06, by+v*ry*1.06, (u*L[0]+v*L[1]+zz*L[2])*.5+.42+rng.normal()*.10-(1-f)*.22))
    for _, x, y, v in sorted(it):
        t = rng.normal()*.6+.5; l = ln*SS*rng.uniform(.6, 1.2)/2; col = c.ramp(np.array(np.clip(v, 0, 1)), pal)*255; dx, dy = np.cos(t)*l, np.sin(t)*l
        dr.polygon([(x*SS-dx, y*SS-dy), (x*SS+dy*.42, y*SS-dx*.42), (x*SS+dx, y*SS+dy), (x*SS-dy*.42, y*SS+dx*.42)], fill=tuple(int(q) for q in col))
    c.px = np.asarray(im, float)/255
leaves([(32, 112, 15, 11), (15, 121, 12, 9), (50, 120, 12, 9), (30, 126, 14, 7)], 62, 3.6, [(0, "#1d2350"), (.35, "#3c4d66"), (.6, "#6d7a50"), (.82, "#c99b52"), (1, "#ffdc84")])

# ---- figur ----
SK = [(0, "#43203a"), (.28, "#8a4243"), (.52, "#cc7549"), (.74, "#f0a868"), (.92, "#ffd596"), (1, "#ffeabb")]
CL = [(0, "#0f0c26"), (.4, "#221f48"), (.68, "#3e3a72"), (.88, "#77628f"), (1, "#d29a86")]
HR = [(0, "#06050d"), (.55, "#120d1a"), (.8, "#1f1521"), (.94, "#432a35"), (1, "#8a553f")]
cx, cy, k, A = 176, 60, 1.42, 5; ca, sa = np.cos(np.radians(A)), np.sin(np.radians(A))
T = lambda p: [(cx+k*(q[0]*ca-q[1]*sa), cy+k*(q[0]*sa+q[1]*ca))+tuple(w*k for w in q[2:]) for q in p]
bp = lambda x, y, rx, ry, h, an=0: c.bump(*T([(x, y)])[0], rx*k, ry*k, h*k, A+an)
el = lambda x, y, rx, ry, an=0: c.ellipse(*T([(x, y)])[0], rx*k, ry*k, A+an)
S = lambda p, col, al=1.: c.fill(c.stroke(T(p)), col, al)
VI = np.array([.52, .34, .50])
# sac arkasi: enseye inen uzun siyah saclar
back = c.poly(T([(-6, -34), (8, -36), (22, -29), (29, -15), (30, 2), (29, 16), (31, 27), (25, 33), (17, 29), (12, 18), (4, -10)]), True)
c.solid(back, HR, L, 12, bump=c.noise(8, 1.4)*2.2)
# omuzlar: koyu mor-mavi kaftan, biz sirtinin yanindayiz
cl = c.poly([(92, 232), (100, 204), (114, 186), (134, 174), (152, 168), (166, 170), (186, 174), (206, 170), (226, 174), (248, 184), (264, 202), (274, 232)], True)
c.mul(c.blur(c.shift(cl, 5, 4), 3)*(1-cl)*.6, .4)
B = c.bump(118, 206, 22, 20, 8)+c.bump(238, 204, 26, 22, 7)
for p, w, h in (([(150, 172), (138, 192), (134, 226)], 5, 3.4), ([(170, 188), (158, 204), (152, 228)], 5, -3), ([(206, 174), (196, 196), (186, 228)], 6, 4), ([(224, 178), (222, 204), (210, 230)], 5, -3.4), ([(120, 190), (106, 210), (100, 228)], 5, -2.4), ([(244, 190), (246, 210), (238, 230)], 5, 3)): B = B+h*c.blur(c.stroke(p, w*1.5), 3.4)
c.solid(cl, CL, L, 20, bump=B)
# boyun: cok uzun, hafif egri bir sutun
neck = c.poly([(162, 82), (164, 98), (163, 110), (158.6, 119), (161.4, 130), (157, 152), (148, 166), (144, 174), (156, 182), (176, 186), (196, 180), (209, 171), (200, 158), (195, 140), (195, 118), (199, 98), (206, 78)], True)
c.mul(c.blur(c.shift(neck, 4, 4), 2.4)*cl*.7, .3)
B = 4.6*c.blur(c.stroke([(197, 94, 8), (190, 118, 9), (180, 146, 9), (168, 170, 7)]), 4)-1.6*c.blur(c.stroke([(184, 110, 5), (176, 134, 5), (168, 156, 6)]), 3.4)+c.bump(163, 120, 5, 5, 3.4)-c.bump(163, 171, 7, 4, 3)+3*c.blur(c.stroke([(146, 172, 4), (156, 175, 3)]), 1.4)
c.solid(neck, SK, L, 19, bump=B); c.mul(neck*np.clip((X-180)/24, 0, 1), VI)
c.fill(neck*np.clip((X-190)/10, 0, 1), "#8a6aa8", .35)      # koydan donen mor isik
# yaka kenari
for p in ([(139, 172, 5), (150, 180, 6), (165, 187, 6), (180, 190, 6)], [(212, 168, 5), (206, 177, 6), (194, 185, 6), (178, 191, 6)]):
    m = c.stroke(p); c.mul(c.blur(c.shift(m, 1, -2), 1)*neck*.6, .4); c.solid(m, CL, L, 2.8)
# yuz: uc ceyrek, sola donuk
face = c.poly(T([(1, -25), (-9, -23), (-14.4, -14), (-15, -7), (-14.2, -2), (-15.8, 4), (-14.8, 10), (-13.6, 17), (-11.6, 23), (-6, 26), (1, 25.2), (9, 20.6), (14.8, 13), (17, 3), (17.6, -8), (13, -19)]), True)
c.mul(c.blur(c.shift(face, 4, 7), 3)*neck*.85, VI)
b = bp(-3, -15, 11, 7, 2.4)+bp(6, 7, 7, 5, 2.6, -30)+bp(-13, 6, 3.4, 5, 1.4)+bp(-6.6, 22, 5.6, 3.6, 2.8)+bp(12, 13, 4, 5, 1.4)+bp(9, 14, 6, 5, 1.6)-bp(4, 12.5, 4, 5, 1.6)
b = b+bp(4, -5.6, 7, 1.8, 1.8, 4)+bp(-10.6, -5.6, 3.6, 1.6, 1.4)-bp(4, -.6, 5.6, 2.8, 2)-bp(-10.6, -.6, 3.2, 2.6, 1.8)+bp(4.2, 0, 3.8, 2.3, 1.7)+bp(-10.6, 0, 2.3, 2, 1.4)
b = b+bp(-6.8, .6, 1.9, 7.4, 3.1, 12)+bp(-8.8, 7.2, 2.7, 2.4, 2.8)+bp(-5.4, 8.2, 1.7, 1.5, 1)+bp(-6.8, 13.4, 4.4, 1.1, 1.2)+bp(-6.4, 16.2, 3.8, 1.5, 1.8)-bp(-6.4, 18.6, 3.6, 1.1, 1.1)
c.solid(face, SK, L, 18, bump=b*1.15)
c.fill(c.blur(el(6, 8, 6, 4.4), 2)*face, "#c4503c", .3); c.fill(c.blur(el(-13, 7, 2, 3.4), 1.2)*face, "#c4503c", .2)
c.mul(c.blur(el(-3.4, 3.6, 1.4, 5.6, 10), .8)*face*.7, VI*1.2); c.mul(face*np.clip(c.blur(el(18, 6, 8, 20), 3), 0, 1), VI*1.15)
# gozler: bize bakar
def eye(x, y, w, h, far):
    sg = -1 if far else 1
    a = c.poly(T([(x-w, y+.5), (x-w*.35, y-h), (x+w*.4, y-h*.95), (x+w, y+.1), (x+w*.35, y+h*.72), (x-w*.4, y+h*.76)]), True)
    c.fill(c.blur(el(x, y-1, w*1.25, h*1.7), .8), "#6b3038", .45)
    c.fill(a, "#f0d6b6"); c.fill(a*np.clip((Y-T([(x, y-h)])[0][1])*-.35+1, 0, 1), "#7b5560", .45)
    ix = x+.2*sg; c.fill(el(ix, y-.25, h*.98, h*1.05)*a, "#2c1712"); c.fill(el(ix, y+.35, h*.6, h*.5)*a, "#7a4423", .8); c.fill(el(ix, y-.2, h*.42, h*.46)*a, "#07050a"); c.fill(el(ix-.75, y-1, .5, .48), "#fff6dc")
    S([(x-w, y+.6, .5), (x-w*.35, y-h-.1, 1.15), (x+w*.4, y-h, 1.2), (x+w+.3, y+.2, .6)], "#1e0f16"); S([(x-w*.8, y-h*.6-1.3, .3), (x, y-h-1.9, .7), (x+w, y-h*.4-1.2, .3)], "#6b2f30", .75); S([(x-w*.7, y+h*.8, .3), (x+w*.2, y+h, .6), (x+w*.9, y+h*.5, .3)], "#7d3c38", .7)
eye(4.2, .1, 4.5, 1.95, False); eye(-10.5, .2, 2.8, 1.8, True)
S([(-2.8, -4, 1.4), (1.2, -5.9, 2.8), (6.6, -6.6, 2.6), (12, -4.6, .9)], "#160d14"); S([(-7.6, -4.2, 1.3), (-10.4, -6.1, 2.4), (-14, -5, .9)], "#160d14")
# burun, agiz
c.fill(c.blur(el(-6.4, 9.6, 1.1, .6), .2), "#451a22", .85); c.fill(c.blur(el(-10.2, 9.6, .8, .5), .2), "#451a22", .7); c.mul(c.blur(el(-7, 11, 3.2, .9), .5)*.6, VI); S([(-4, 6.4, .3), (-3.4, 8.4, .8), (-4.4, 9.8, .4)], "#7d3630", .7)
c.fill(c.poly(T([(-11.4, 14), (-9.2, 12.7), (-7.8, 13.2), (-6, 12.6), (-1.4, 14.2), (-6, 15)]), True), "#8c3c38", .7); c.fill(c.poly(T([(-11, 14.4), (-7, 15), (-2, 14.5), (-4.6, 17.2), (-8.4, 17.3)]), True), "#b8604a", .5)
S([(-11.6, 14.7, .4), (-9.4, 14.5, .8), (-6.6, 14.4, 1), (-3.4, 14.6, .8), (-1, 15, .4)], "#4d1522"); c.fill(c.blur(el(-7, 16, 1.4, .4), .2), "#ffcfa2", .6)
# kulak
ear = c.poly(T([(17.4, -3), (20.6, -4), (22, 0), (20.8, 5), (18, 9), (16.2, 6)]), True); c.solid(ear, SK, L, 3, bump=-bp(19.4, 1, 1.6, 3, 2)); c.mul(ear*.5, VI)
# favori ve on saclar
sb = c.poly(T([(12.6, -14), (18.6, -14), (18.8, 2), (17.2, 11), (12.4, 17), (8.6, 17.4), (9.6, 13.6), (13, 7), (13.4, -2)]), True); c.fill(c.blur(sb, .7)*np.maximum(face, c.blur(face, .6)), "#120c18", .97)
c.fill(c.blur(c._draw(lambda d: [d.line([(q[0]*SS, q[1]*SS) for q in T([(12.6-i*.5, 3+i*2.2), (10.4-i*.6, 6+i*2.3)])], fill=255, width=3) for i in range(6)]), .15), "#120c18", .8)
fr = c.poly(T([(-14, -17.6), (-15.2, -22), (-12.6, -29), (-4.6, -35.4), (7, -37.4), (20, -32), (28, -18), (29.6, -3), (25, 2), (22, -3), (17.6, -5), (15.6, -11), (12, -17.4), (5, -20.6), (-2, -20.4), (-8.4, -21)]), True)
c.mul(c.blur(c.shift(fr, 1, 3), 1.2)*face*.8, VI); c.solid(fr, HR, L, 12, bump=bp(2, -30, 12, 7, 2.4)+bp(18, -22, 9, 12, 2.4))
def strands(sd, w, n=20):
    g = np.random.default_rng(sd); ms = []
    for f in np.sort(g.random(n)):
        e = g.random(4)*1.4; ms.append(c.stroke(T([(-12+f*6, -19-f*15, .2), (-3+f*7, -21-f*14+e[0], w), (9+f*7, -20-f*14+e[1], w), (17+f*9, -9-f*13+e[2], w*.8), (21+f*8, 1-f*8, .2)])))
    return np.maximum.reduce(ms)*fr
c.fill(strands(3, .9), "#04030a", .6); c.fill(strands(8, .5), "#b4714e", .38)
lk = np.maximum.reduce([c.stroke(T(p)) for p in ([(23, 0, 5), (25, 12, 5.4), (24, 24, 4), (27, 34, 1)], [(27, -4, 5), (30, 10, 5), (29, 22, 4), (33, 32, 1)], [(20, 6, 3.4), (20.6, 16, 4), (19, 26, 2.6), (21, 33, .8)])])
c.mul(c.blur(c.shift(lk, -1, 2), 1.4)*neck*.7, VI); c.solid(lk, HR, L, 3, bump=np.sin(X*1.7+Y*.35)*.14)
c.mul(np.clip((np.hypot((X-150)/190, (Y-100)/150)-.75)*1.3, 0, 1), np.array([.68, .62, .76]))
c.save("raphneck", colors=176)
