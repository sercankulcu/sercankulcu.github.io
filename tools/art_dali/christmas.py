"""Allegory of an American Christmas (c. 1943) uzerine: golun ustunde asili dev yumurta; Kuzey Amerika bicimli delikten altin bir ucak cikar, Guney Amerika altin kabartma; kizil kiyi, kaya kulesi, el sallayan figur."""
import numpy as np
from kit import Canvas, SS, curve, rgb
from figure import Fig, V, folds
c = Canvas(224, 280, seed=33); H = 60.; L = np.array([.58, -.62, .53]); L /= np.linalg.norm(L); X, Y = c.X, c.Y; rn = np.random.default_rng(5)
# ---- gok ----
wy = Y+(c.noise(10, 40)-.5)*16
c.fill(np.ones_like(X), c.ramp(wy/H, [(0, "#8f8aa6"), (.4, "#c3bccb"), (.75, "#ece4da"), (1, "#fbf3d4")]))
cl = np.clip((c.blur(c.poly([(-10, -12), (118, -12), (104, 6), (86, 9), (78, 19), (60, 17), (52, 27), (44, 20), (26, 25), (10, 34), (-10, 30)]), 1)+(c.noise(2, 5)-.5)*.5-.45)*5, 0, 1)
c.fill(cl, c.ramp(np.clip(c.light(c.noise(5, 10)*16+c.noise(1.6, 5)*4, L)*.8, 0, 1), [(0, "#24110f"), (.5, "#4b2620"), (1, "#8a5140")])); c.fill(np.clip(cl-c.shift(cl, -.8, -1.4), 0, 1), "#f09a6a", .8)
# ---- daglar ve gol ----
for pts, a, b in (([(-4, 60), (6, 54), (18, 50), (28, 52), (40, 45), (52, 50), (66, 55), (84, 60)], "#7d5058", "#dba690"), ([(150, 60), (166, 55), (180, 51), (192, 44), (200, 47), (212, 50), (228, 46), (228, 60)], "#7a6a78", "#efe0d8")):
    m = c.poly(pts); z = c.noise(6, 6)*20+c.noise(1.6, 3)*3; c.fill(m, c.ramp(np.clip(c.light(z, L)*.8+.1, 0, 1), [(0, "#5a3a42"), (.5, a), (1, b)]))
c.vgrad(H, 280, [(0, "#eef0ea"), (.12, "#c2ccd4"), (.35, "#98a8b6"), (.62, "#a9b6c0"), (1, "#8796a6")])
c.px *= 1+(((c.noise(.6, 26)-.5)*.16+(c.noise(8, 24)-.5)*.16)*(Y >= H))[..., None]
c.fill((Y >= H)*np.exp(-((X-10)/34)**2)*np.exp(-((Y-120)/50)**2), "#e2e7e6", .5)
# ---- yumurta: elips govde, sivri ucu solda ----
cx, cy, rx, ry, T = 112., 112., 91., 57., np.radians(-9)
def egg_xy(p, q):  # birim daire -> ekran
    k = 1+.13*p; return cx+(p*rx*np.cos(T)-q*ry*k*np.sin(T)), cy+(p*rx*np.sin(T)+q*ry*k*np.cos(T))
dx, dy = X-cx, Y-cy; p = (dx*np.cos(T)+dy*np.sin(T))/rx; q = (-dx*np.sin(T)+dy*np.cos(T))/(ry*(1+.13*np.clip(p, -1, 1))); r2 = p*p+q*q; w = np.sqrt(np.clip(1-r2, 0, 1))
a = np.linspace(0, 2*np.pi, 260); em = c.poly(np.stack(egg_xy(np.cos(a), np.sin(a)), 1))
n0, n1 = p/rx*60, q/ry*60; N = np.stack([n0*np.cos(T)-n1*np.sin(T), n0*np.sin(T)+n1*np.cos(T), w], -1); N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-6)
# golge suda
s = c.blur(c.ellipse(76, 201, 88, 15.5, 5), 1.1); c.fill(s, "#1b1a22", .9); c.fill(c.blur(c.ellipse(64, 205, 60, 5, 5), 4)*s, "#4a4350", .5)
lam = N@L; v = np.clip(lam*.62+.36, 0, 1); bounce = np.clip(N[..., 1], 0, 1)**2.2*np.clip(1-lam*2, 0, 1)
shell = c.ramp(v, [(0, "#170d08"), (.2, "#35211a"), (.42, "#7d6a55"), (.62, "#bdb295"), (.82, "#e9e2c8"), (1, "#fffbe8")])
shell = shell*(1-bounce[..., None]*.62)+rgb("#b98a3a")*bounce[..., None]*.62*(1.0); gn = (c.noise(.5, .5)-.5)*.07+(c.noise(3, 5)-.5)*.10; shell = shell*(1+gn[..., None])
c.fill(em, shell)
hv = L+np.array([0, 0, 1]); hv /= np.linalg.norm(hv); c.fill(em*np.clip(N@hv, 0, 1)**16, "#fffdf0", .35)
# ---- kitalar: enlem ve boylamdan, yumurtanin yuzeyine ----
NA = [(-168, 66), (-156, 71), (-141, 70), (-128, 70), (-115, 68), (-108, 68), (-96, 68), (-94, 72), (-88, 68), (-80, 66), (-78, 62), (-70, 61), (-65, 59), (-60, 54), (-56, 52), (-65, 50), (-66, 49), (-61, 46), (-66, 44), (-70, 43), (-70, 41.5), (-74, 40), (-76, 36), (-81, 31), (-80, 26), (-81, 25), (-83, 29), (-89, 30), (-94, 29.5), (-97, 27), (-97, 22), (-95, 18.5), (-91, 18.5), (-90, 21), (-87, 21), (-88, 16), (-84, 15.5), (-83.5, 11), (-80, 9), (-77.5, 8.5), (-80, 7.3), (-83, 8.5), (-86, 11), (-91, 14), (-95, 16), (-105, 20), (-106, 23), (-109, 26), (-112.5, 30.5), (-114.5, 31), (-111, 25), (-110, 23), (-113, 27), (-117, 32.5), (-121, 35), (-124, 40), (-124, 47), (-128, 51), (-134, 57), (-140, 60), (-150, 60.5), (-157, 57), (-163, 55), (-157, 59), (-165, 61.5), (-166, 64)]
SA = [(-77.5, 8), (-75, 11), (-72, 12), (-68, 11), (-62, 10.5), (-57, 6), (-51, 4), (-50, 0), (-44, -2.5), (-38, -4), (-35, -7), (-38, -13), (-39, -18), (-42, -23), (-48, -26), (-49, -29), (-53, -33), (-58, -34.5), (-57, -38), (-62, -39), (-65, -42), (-67, -46), (-66, -48), (-69, -51), (-68.5, -53), (-66, -55), (-71, -54), (-74, -51), (-75, -46), (-73, -40), (-73.5, -36), (-71, -30), (-70, -20), (-76, -14), (-81, -6), (-80, -2), (-80, 1), (-77.5, 4)]
def geo(P):
    P = np.array(P, float); lo = np.radians((P[:, 0]+84)*.70); la = np.radians(P[:, 1]*.82); l0 = np.radians(9)
    x = np.cos(la*.72)*np.sin(lo); y = np.cos(l0)*np.sin(la)-np.sin(l0)*np.cos(la)*np.cos(lo); return np.stack(egg_xy(x, -y), 1)
def dens(P): P = np.vstack([P, P[:1]]); return np.vstack([np.linspace(P[i], P[i+1], 6, endpoint=False)+rn.normal(0, .22, (6, 2)) for i in range(len(P)-1)])
na = np.maximum(c.poly(dens(geo(NA))), c.stroke([(*q, 3.6) for q in geo([(-97, 18), (-90, 15), (-85, 11.5), (-81, 8.6), (-76, 7.5)])])); sa = c.poly(dens(geo(SA)))
# delik: karanlik ic, kabugun kalinligi aydinlik kenarda
c.fill(na, c.ramp(np.clip(.5+(Y-60)/120, 0, 1), [(0, "#0c0807"), (1, "#241610")]))
th = na*(1-c.shift(na, 1.8, -1.6)); c.fill(c.blur(th, .25)*na, c.ramp(np.clip(c.noise(1, 2)*.7+.25, 0, 1), [(0, "#8d7350"), (.6, "#d9c08c"), (1, "#fff3cf")])); c.fill(np.clip(c.blur(na, .5)-na, 0, 1), "#fff8df", .8)
def crack(pts, wd):
    p0 = np.array(curve(pts, False, 8)); p0 = p0+rn.normal(0, .38, p0.shape); k = np.linspace(1, .25, len(p0))*wd; m = c.stroke([(x, y, t) for (x, y), t in zip(p0, k)], smooth=False)*em; c.fill(c.shift(m, -.5, .5), "#fffbe6", .7); c.fill(m, "#2a1a12", .95)
g = lambda *P: [tuple(v) for v in geo(P)]
crack(g((-60, 47), (-46, 44), (-34, 47), (-20, 42), (-6, 46)), 1.4); crack(g((-34, 47), (-28, 38), (-16, 34)), .8); crack(g((-124, 44), (-138, 40), (-150, 44)), 1.0); crack(g((-80, 27), (-66, 22), (-52, 25), (-40, 20)), 1.0)
# Guney Amerika: altin ortu gibi kivrimli
c.mul(c.blur(c.shift(sa, -2.2, 2), .9)*em*(1-sa), .4); GD = [(0, "#3b1e08"), (.3, "#8a5312"), (.55, "#d09427"), (.8, "#f6cf58"), (1, "#fff6b8")]
b = 1.5*np.sin((X*.95+Y*.30+6*np.sin(Y/11)+5*np.sin(X/9))/2.5)+c.noise(6, 3)*9; c.solid(sa, GD, L, 5, bump=b)
for lo, la, s0 in ((-59, -51.7, 1.3), (-68, -57, .9)): e0 = geo([(lo, la)])[0]; c.solid(c.ellipse(*e0, s0*1.4, s0), GD, L, 1)
# ---- altin ucak: govdenin kuyrugu delikte kalir ----
def leaf(A, B, wd, bow, n=40, pw=.62):
    A, B = np.array(A, float), np.array(B, float); d0 = B-A; e = np.array([-d0[1], d0[0]])/np.hypot(*d0); t = np.linspace(0, 1, n); mid = A+t[:, None]*d0+np.sin(np.pi*t)[:, None]*e*bow
    r = wd*np.sin(np.pi*np.clip(t, .015, .985)**pw)**.75; return mid, r, e
root = geo([(-88, 44)])[0]; tip = np.array([164., 8.]); ax = (tip-root)/np.hypot(*(tip-root)); sd = np.array([-ax[1], ax[0]]); Ln = np.hypot(*(tip-root))
WG = [(0, "#1f0d07"), (.35, "#5a2a14"), (.65, "#96542a"), (.88, "#d0904c"), (1, "#ffd792")]
def slab(A, B, w0, w1, bow):  # kanat: kokte genis, ucu yuvarlak
    A, B = np.array(A, float), np.array(B, float); t0 = np.linspace(0, 1, 30); e = np.array([-(B-A)[1], (B-A)[0]])/np.hypot(*(B-A)); mid = A+t0[:, None]*(B-A)+np.sin(np.pi*t0)[:, None]*e*bow; k = (w0+(w1-w0)*t0)*np.sqrt(np.clip(1-np.clip((t0-.8)/.2, 0, 1)**2, .02, 1)); return c.poly(np.vstack([mid+e*k[:, None], (mid-e*k[:, None])[::-1]]))
sh0 = root+ax*Ln*.60
wg = np.maximum(slab(sh0, (217, 50), 9.5, 6.5, -5), slab(sh0, (72, 9), 9.5, 6.5, 5)); c.mul(c.blur(c.shift(wg, -3, 6), 1.4)*em*(1-wg), .3)
c.solid(wg, WG, L, 7, bump=c.noise(3, 9)*2); c.fill(wg*(1-c.shift(wg, -.6, 1)), "#ffd9a0", .6)
tt = np.linspace(0, 1, 60); rad = 12.*np.sqrt(np.clip(1-((tt-.64)/np.where(tt < .64, .80, .37))**2, 0, 1)); mid = root+tt[:, None]*(tip-root)+np.sin(np.pi*tt)[:, None]*sd*4.5
bd = c.poly(np.vstack([mid+sd*rad[:, None], (mid-sd*rad[:, None])[::-1]])); low = (X-root[0])*ax[0]+(Y-root[1])*ax[1]
bd = bd*np.where(low < Ln*.16, na, 1)
c.mul(c.blur(c.shift(bd, -5, 7), 1.6)*em*(1-na)*(1-bd), .45); c.mul(c.blur(c.shift(bd, -3, 4), 1.2)*wg*(1-bd), .30)
c.solid(bd, GD, L, 12.5, bump=c.noise(5, 5)*3)
for i in (22, 31, 40, 48):  # sac halkalari: yuvarlak govdeyi saran egriler
    P0, P1 = mid[i]+sd*rad[i], mid[i]-sd*rad[i]; m0 = mid[i]-ax*3.4; st = c.stroke([(*P0, .7), (*(m0+sd*rad[i]*.55), .9), (*(m0-sd*rad[i]*.55), .9), (*P1, .7)]); c.fill(st*bd, "#5a3008", .85); c.fill(c.shift(st, .6, -.7)*bd, "#ffefad", .6)
sp = c.stroke([(*(mid[j]+sd*rad[j]*.52), .8) for j in range(16, 56)]); c.fill(sp*bd, "#6e3c0c", .7); c.fill(c.shift(sp, .5, -.6)*bd, "#fff0ae", .5)
c.fill(np.clip((Ln*.46-low)/(Ln*.24), 0, 1)**.8*bd, "#170d09", 1)
# ---- uzak figur ----
def tiny(x, y, h):
    c.mul(c.blur(c.poly([(x-.5, y), (x+1, y), (x-h*1.1, y+h*.42), (x-h*1.2, y+h*.34)]), .3), .5); m = np.maximum.reduce([c.stroke([(x-.5, y, 1.1), (x-.2, y-h*.48, 1.3)]), c.stroke([(x+.9, y, 1.1), (x+.2, y-h*.48, 1.3)]), c.stroke([(x, y-h*.46, 1.8), (x, y-h*.8, 2.2)]), c.ellipse(x, y-h*.93, .85, 1), c.stroke([(x+.8, y-h*.78, .7), (x+2, y-h*.95, .6), (x+2.2, y-h*1.2, .5)])]); c.fill(m, "#4a4650"); c.fill(m*(1-c.shift(m, -.6, .3)), "#efe8dc")
tiny(20, 170, 11)
# ---- kizil kiyi ----
RD = [(0, "#2a0d06"), (.3, "#7a2f14"), (.55, "#b5552a"), (.78, "#dd8a4e"), (1, "#ffcf92")]
sh = [(-6, 222), (12, 224), (26, 221), (40, 227), (58, 229), (74, 224), (92, 228), (108, 222), (124, 224), (140, 216), (156, 217), (170, 210), (184, 206), (200, 207), (230, 202), (230, 290), (-6, 290)]
g0 = np.clip((c.blur(c.poly(sh), .6)+(c.noise(1.6, 3)-.5)*.4-.45)*6, 0, 1); c.mul(c.blur(c.shift(g0, -1.5, -2), 1)*(1-g0), .72); foam = np.clip(c.blur(c.shift(g0, -.5, -1.6), .3)-g0, 0, 1)*(c.noise(2, 6) > .52); c.fill(foam, "#f7f3ea", .85)
z = c.noise(9, 26)*26+c.noise(2, 9)*5+c.noise(.7, 1.4)*1.2; v = np.clip(c.light(z, L)*.62+.24-np.clip((Y-240)/150, 0, .2), 0, 1); c.fill(g0, c.ramp(v, RD))
# ---- kaya kulesi ----
tw = [(190, 214), (192, 196), (188, 186), (194, 174), (192, 162), (199, 154), (198, 146), (206, 141), (216, 143), (230, 140), (230, 222), (206, 220)]
m = np.clip((c.blur(c.poly(tw), .5)+(c.noise(1.2, 2)-.5)*.5-.48)*6, 0, 1); c.mul(c.blur(c.poly([(190, 212), (200, 221), (160, 234), (112, 236), (124, 230)]), 1.6), .4)
z = c.noise(9, 5)*26+c.noise(3, 3)*8+c.noise(1.2, 14)*3.4+c.noise(.8, 1.2)*1.2; c.fill(m, c.ramp(np.clip(c.light(z, L)*.8+.10, 0, 1), RD)); c.fill(m*(1-c.shift(m, 3, .6)), "#3a130a", .45)
cp = c.poly([(200, 141), (204, 136), (214, 134.5), (223, 137), (222, 141), (212, 143)], True); c.mul(c.blur(c.shift(cp, -2, 3), .8)*m, .5); c.solid(cp, RD, L, 3.4, bump=c.noise(1, 3)*2.4)
# ---- el sallayan figur: sade bir heykel gibi, sirti donuk ----
fx, fy, h = 166, 220, 43.; c.fill(c.blur(c.poly([(fx-1.5, fy-.4), (fx+2, fy+.4), (fx-32, fy+9), (fx-34, fy+7)]), .5), "#2a0f0a", .72)
F = Fig(c, L, 1); F.mat("st", [(0, "#26242c"), (.45, "#77767f"), (.75, "#c3c0bd"), (1, "#fffdf4")]); F.group(1.2)
F.k = 1.8; hp = V(fx, fy-.485*h, 0)
_, a1 = F.leg(hp+V(-1.7, 0, 0), (-.03, 1, .05), (-.01, 1, -.05), h, "st", fat=.95); _, a2 = F.leg(hp+V(1.7, 0, 0), (.12, 1, -.05), (.13, 1, -.12), h, "st", fat=.95); F.foot(a1, (-.35, .35, -.85), h, "st"); F.foot(a2, (.45, .35, -.8), h, "st")
F.bone(hp, V(fx+.3, fy-.62*h, 0), [3.4, 2.7, 2.5], "st", flat=((0, 0, 1), .8)); F.bone(V(fx+.3, fy-.62*h, 0), V(fx+.2, fy-.78*h, 0), [2.5, 3.1, 3.5, 3], "st", flat=((0, 0, 1), .75)); F.bone(V(fx-3.2, fy-.795*h, 0), V(fx+3.2, fy-.80*h, 0), [1.5, 1.7, 1.5], "st")
F.arm(V(fx-3.9, fy-.79*h, 0), (-.40, 1, 0), (-.18, 1, .3), h, "st", fat=1.15); el, wr = F.arm(V(fx+3.9, fy-.80*h, 0), (.62, -.80, 0), (.06, -1, 0), h, "st", fat=1.15); F.bone(wr, wr+V(.5, -2.4, 0), [1, .8], "st"); F.bone(V(fx+.1, fy-.80*h, 0), V(fx, fy-.87*h, 0), [1.3, 1.2], "st"); F.ball(V(fx-.1, fy-.93*h, 0), (2.3, 2.9, 2.5), "st"); F.draw()
# ---- kivrilan kuru agac ----
RT = [(0, "#1e0804"), (.4, "#5e2310"), (.7, "#a34c22"), (1, "#eda25e")]
c.mul(c.blur(c.poly([(48, 262), (76, 262), (40, 270), (2, 276), (0, 268)]), 2.5), .5)
hm0 = np.clip((c.blur(c.poly([(6, 274), (12, 262), (26, 256), (40, 260), (54, 250), (70, 251), (82, 259), (96, 256), (112, 264), (124, 273), (100, 276), (60, 277), (24, 277)], True), .8)+(c.noise(2, 2)-.5)*.3-.45)*5, 0, 1); c.solid(hm0, RT, L, 9, bump=c.noise(2, 3)*7)
lo0, hi0 = [], []
for i in range(46):  # kokler: disa akip ucta kivrilan teller
    s = 1 if i % 2 else -1; an = rn.uniform(-.75, .45); x, y = 62+s*rn.uniform(0, 5), 261+rn.uniform(-5, 4); n = int(rn.uniform(16, 40)); cu = rn.uniform(-.02, .02); g1 = rn.choice([-1, 1])*rn.uniform(.012, .022); P = []
    for j in range(n): P.append((x, y, 1.7*(1-j/n)+.45)); x += s*np.cos(an)*1.7; y = min(y+np.sin(an)*1.25, 275.5); an += cu+g1*max(j-n*.45, 0)*1.0
    lo0.append([(a0-.6, b0+.7, w0+.7) for a0, b0, w0 in P]); hi0.append(P)
def bundle(Ps):
    def fn(dr):
        for P in Ps:
            for a0, b0, w0 in curve(P, False, 5): dr.ellipse([(a0-w0/2)*SS, (b0-w0/2)*SS, (a0+w0/2)*SS, (b0+w0/2)*SS], fill=255)
    return c._draw(fn)
for q0 in range(0, 46, 6): c.fill(bundle(lo0[q0:q0+6]), "#1e0804", .8); c.solid(bundle(hi0[q0:q0+6]), RT, L, 1.2)
tk = [(62, 268, 13), (60, 256, 9.5), (66, 246, 7.4), (60, 237, 6), (54, 230, 4.6), (58, 222, 3.4), (66, 217, 2.4)]
br = [[(66, 247, 5), (78, 240, 3.8), (90, 241, 2.8), (100, 234, 1.8), (110, 236, .7)], [(58, 236, 4.4), (46, 234, 3.2), (36, 226, 2.4), (26, 228, 1.5), (18, 222, .6)], [(57, 226, 3.2), (48, 218, 2), (46, 208, 1.1), (40, 203, .5)], [(66, 217, 2.4), (74, 210, 1.6), (73, 202, 1), (78, 196, .5)], [(90, 241, 2), (96, 248, 1.2), (104, 249, .5)], [(36, 226, 1.8), (33, 217, 1), (28, 214, .5)]]
tm = np.maximum.reduce([c.stroke(k) for k in [tk]+br]); c.mul(c.blur(c.shift(tm, -4, 2.5), 1)*g0, .45); c.solid(tm, RT, L, 4, bump=2.0*np.sin((X*1.1+Y*.5+4*np.sin(Y/6))*1.1)+c.noise(2, 1)*2)
# ---- altin renkli tas ve kucuk yumurta ----
sb = c.poly([(176, 246), (180, 236), (190, 232), (203, 234), (210, 241), (207, 249), (194, 252), (182, 251)], True); c.mul(c.blur(c.poly([(178, 246), (194, 252), (160, 262), (138, 262), (150, 254)]), 1), .4)
z = c.noise(4, 5)*12+c.noise(1.6, 2.4)*2.4; c.solid(sb, [(0, "#4a2610"), (.4, "#a86a30"), (.7, "#e3ac5c"), (1, "#fff0c0")], L, 8, bump=z)
c.mul(c.blur(c.ellipse(143, 270.4, 8, 2.2, -8), .6), .35); c.solid(c.ellipse(149, 268, 5.4, 3.9, -12), [(0, "#4a2c1c"), (.4, "#a58a6a"), (.7, "#e6d8ba"), (1, "#fffdf0")], L, 4)
c.save("christmas", colors=128)
