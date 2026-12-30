"""Paranoiac-Astral Image (1934) uzerine: bos kumsalda karaya cekilmis kayikta bonesiyle oturan kadin ve cocuk, sapkali adam, isikta solan kadin, kirik amfora parcasi."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
from figure import Fig, V, folds
c = Canvas(288, 208, seed=17); H = 74.; L = np.array([-.70, -.52, .50]); L /= np.linalg.norm(L); X, Y = c.X, c.Y; rn = np.random.default_rng(8)
# ---- gok ----
wy = Y+(c.noise(12, 50)-.5)*22
c.fill(np.ones_like(X), c.ramp(wy/H, [(0, "#8f9a92"), (.4, "#a2a78f"), (.75, "#b9b687"), (1, "#cfc684")]))
cl = c.blur(c.poly([(-20, -20), (150, -20), (128, 8), (96, 16), (74, 27), (40, 24), (10, 32), (-20, 30)], True), 6); c.fill(np.clip(cl*1.3+(c.noise(5, 24)-.5)*.7-.1, 0, 1)*cl**.5, "#646f78", .88)
c.fill(np.exp(-((X-226)/70)**2-((wy-24)/7)**2), "#7c8786", .55); c.fill(np.exp(-((Y-H)/8)**2)*np.exp(-((X-210)/90)**2), "#eee07c", .75)
# ---- uzak kiyi, deniz, kum ----
mt = [(18, 73), (30, 70.6), (38, 69.8), (47, 66.4), (54, 67.6), (62, 65.2), (72, 68.8), (84, 70), (98, 71.6), (116, 73.4), (116, 75), (18, 75)]
m = c.poly(mt); c.fill(m, "#aeb0a4", .9); c.fill(m*(1-c.shift(m, .8, 1)), "#e6dfc6", .8)
c.fill(c._draw(lambda q: [q.rectangle([x*SS, (73.2-h)*SS, (x+w)*SS, 74*SS], fill=255) for x, w, h in zip(rn.uniform(24, 108, 34), rn.uniform(.8, 2, 34), rn.uniform(.8, 2.6, 34))]), "#f3ead4", .85)
c.vgrad(H, 79, [(0, "#8f9da0"), (.5, "#74878f"), (1, "#a9ab93")]); c.fill((Y >= H)*(Y < 79)*(c.noise(.4, 12) > .6), "#c9ccb8", .5)
d = np.clip((Y-79)/(208-79), 0, 1); f = Y >= 79
c.vgrad(79, 208, [(0, "#e6d765"), (.10, "#dccf72"), (.35, "#c5c186"), (.7, "#adb08c"), (1, "#8f967f")])
c.px *= 1+(((c.noise(.5, 2)-.5)*.10*(.3+d)+(c.noise(3, 26)-.5)*.10)*f)[..., None]
sh = np.clip(c.blur(c.poly([(196, 178), (240, 160), (300, 164), (300, 230), (150, 230), (170, 196)], True), 7)+(c.noise(6, 16)-.5)*.5, 0, 1); c.fill(sh*f, "#727b80", .5)
c.fill(np.exp(-((X-120)/80)**2-((Y-100)/18)**2)*f, "#efe08a", .35)
# ---- isikta eriyen kadin ----
wx, wy0, h = 170, 107, 26.
c.fill(c.blur(c.poly([(wx-3, wy0-.8), (wx+5, wy0-.6), (wx+32, wy0+4.4), (wx+30, wy0+5.6)]), .6), "#8d8a5c", .5)
sk = c.poly(np.vstack([curve([(wx-1.7, wy0-15.4), (wx-2.4, wy0-11), (wx-3.8, wy0-5), (wx-5.4, wy0)]), curve([(wx-5.4, wy0), (wx-1, wy0+.9), (wx+4, wy0+.3), (wx+12, wy0+.2)]), curve([(wx+12, wy0+.2), (wx+6.4, wy0-3.6), (wx+3.4, wy0-9), (wx+1.7, wy0-15.4)])])); c.solid(sk, [(0, "#6e6234"), (.5, "#bcab68"), (1, "#fff6cc")], L, 3, bump=1.0*np.sin((X-wx)/(.35+np.clip(Y-wy0+16, 0, 20)*.055)*1.5), alpha=.8)
G = Fig(c, L, 1); G.mat("dr", [(0, "#6e6234"), (.5, "#bcab68"), (1, "#fffbdc")], fold=lambda p: folds(p, 2.6, .26, (.1, 1, 0), 5)); G.mat("sk", [(0, "#a08a55"), (1, "#f0d9a4")])
G.bone(V(wx, wy0-20, 0), V(wx, wy0-14.4, 0), [2.5, 2.3, 1.8], "dr"); 
G.bone(V(wx-2.2, wy0-19.6, 1), V(wx-4.8, wy0-15.4, 2.4), [1, .8], "dr"); G.bone(V(wx-4.8, wy0-15.4, 2.4), V(wx-5.4, wy0-19.6, 3.4), [.8, .6], "sk"); G.bone(V(wx+2.2, wy0-19.6, 0), V(wx+3.4, wy0-14, 2), [1, .8], "dr"); G.ball(V(wx, wy0-24, 0), (1.9, 2.3, 2), "sk"); G.ball(V(wx+.3, wy0-25, -.4), (2.3, 1.9, 2.3), "dr"); G.draw(alpha=.80)
c.fill(c.stroke([(wx-5.4, wy0-19.8, .9), (wx-9, wy0-19, 1.4), (wx-12.5, wy0-20.4, .9), (wx-15, wy0-18.6, .4)]), "#f6ecbc", .75)

# ---- kayik: kucuk dortgenlerden ----
COL = dict(hull=[(0, "#3d3b30"), (.35, "#8b8a72"), (.65, "#d6d3b6"), (1, "#fffce8")], seam=[(0, "#1f1c14"), (1, "#77704f")], rail=[(0, "#2c1f10"), (.5, "#7a5c30"), (1, "#d3b064")], ins=[(0, "#1d170d"), (.5, "#5e4e2c"), (1, "#b59a5c")], keel=[(0, "#231a0e"), (.6, "#6b5534"), (1, "#c0a56a")])
def hull(u, w, s, inn=0.):
    b = .66*np.sin(np.pi*(.17+.83*u)**1.12)**.62*(1-inn); zg = .74+.30*(2*u-1)**2*(1 if u > .5 else .5); z = .04+.16*max(2*u-1, 0)**3+inn*.12
    x = -1.68+3.36*u+.26*w*max(u-.6, 0)/.4; y = s*b*w**(.52+.5*max(u-.6, 0)); p = np.array([x, y, z+(zg-z)*w])
    q = np.radians(-9); return np.array([p[0], p[1]*np.cos(q)-p[2]*np.sin(q), p[1]*np.sin(q)+p[2]*np.cos(q)])
def quads(fn, nu, nv, col):
    g = [[fn(i/nu, j/nv) for j in range(nv+1)] for i in range(nu+1)]
    return [(np.array([g[i][j], g[i+1][j], g[i+1][j+1], g[i][j+1]]), col(j) if callable(col) else col) for i in range(nu) for j in range(nv)]
pl = lambda j: "seam" if j % 4 == 0 else "hull"
far, near = [], []
for s in (-1, 1):
    far += quads(lambda u, w: hull(u, w, s, .06), 30, 10, "ins"); near += quads(lambda u, w: hull(u, w, s), 34, 24, pl)
tr = [hull(0, w, s) for s in (-1, 1) for w in np.linspace(0, 1, 9)]
near += quads(lambda a, w: hull(0, w, -1)*(1-a)+hull(0, w, 1)*a, 6, 24, pl)
def bar(P0, P1, r, col): 
    P0, P1 = np.array(P0), np.array(P1); return quads(lambda u, w: P0*(1-u)+P1*u+np.array([r*np.cos(2*np.pi*w), 0, r*np.sin(2*np.pi*w)*.6]), 3, 6, col)
for u in (.3, .56, .8): far += bar(hull(u, .84, -1, .05), hull(u, .84, 1, .05), .10, "rail")
yaw = np.radians(150); HI, DS, FO, CX = 1.92, 7.2, 252., 82.
def pr(P):
    P = np.asarray(P, float); D = DS-(P[..., 0]*np.sin(yaw)-P[..., 1]*np.cos(yaw)); return CX+FO*(P[..., 0]*np.cos(yaw)+P[..., 1]*np.sin(yaw))/D, H+4+FO*(HI-P[..., 2])/D, D
wd = np.array([L[0]*np.cos(yaw)+L[2]*np.sin(yaw), L[0]*np.sin(yaw)-L[2]*np.cos(yaw), -L[1]])
def shadow(Q):
    T = np.array([q[0] for q in Q]); G = T-wd*(T[..., 2]/wd[2])[..., None]; x, y, _ = pr(G); return c._draw(lambda q: [q.polygon([(x[i, k]*SS, y[i, k]*SS) for k in range(4)], fill=255) for i in range(len(x))])
def render(Q):
    T = np.array([q[0] for q in Q]); x, y, D = pr(T); n = np.cross(T[:, 2]-T[:, 0], T[:, 3]-T[:, 1]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    n = np.stack([n[:, 0]*np.cos(yaw)+n[:, 1]*np.sin(yaw), -n[:, 2], n[:, 0]*np.sin(yaw)-n[:, 1]*np.cos(yaw)], -1); n *= np.where(n[:, 2] < 0, -1, 1)[:, None]; v = np.clip(n@L*.62+.33, .04, 1)
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im)
    for i in np.argsort(-D.mean(1)):
        s = COL[Q[i][1]]; k = [int(255*np.interp(v[i]*(.75+.25*min(T[i, :, 2].mean()/.3, 1)), [q[0] for q in s], [rgb(q[1])[j] for q in s])) for j in range(3)]; dr.polygon([(x[i, j]*SS, y[i, j]*SS) for j in range(4)], fill=tuple(k))
    c.px = np.asarray(im, float)/255
fac = [q for q in near]; T = np.array([q[0] for q in fac]); n = np.cross(T[:, 2]-T[:, 0], T[:, 3]-T[:, 1]); mid = T.mean(1); n *= np.sign(((mid-np.array([0, 0, .5]))*n).sum(1))[:, None]
cam = np.array([DS*np.sin(yaw), -DS*np.cos(yaw), HI]); see = (n*(cam-mid)).sum(1) > 0
c.fill(c.blur(shadow(near), .6)*(1-0), "#4d5240", .72)
render(far); 
def at(u, y, z): x, yy, D = pr(np.array([-1.68+3.36*u, y, z])); return float(x), float(yy), FO/float(D)
# oturan kadin, bone
sx, sy, k = at(.30, .1, .66); hh = 1.62*k; F = Fig(c, L, 1); F.mat("dress", [(0, "#4a4632"), (.4, "#918a68"), (.7, "#d2caa2"), (1, "#fffbe2")], fold=lambda p: folds(p, 3.4, .32, (.2, 1, 0), 3)); F.mat("skin", [(0, "#6a3a22"), (.5, "#c98c62"), (1, "#ffe0b8")]); F.mat("hat", [(0, "#2a150c"), (.5, "#6e3a20"), (1, "#c9834c")]); F.mat("bow", [(0, "#1a1a1e"), (1, "#5b5c66")])
F.group(3); F.bone(V(sx, sy, 0), V(sx, sy-.30*hh, 0), [4.4, 3.4, 3.9, 3.4], "dress", flat=((0, 0, 1), .8)); F.bone(V(sx-1, sy, 1), V(sx-9, sy+.5, 7), [4.6, 4, 3.4], "dress"); F.bone(V(sx+3, sy, 1), V(sx-4, sy+1, 9), [4.4, 4, 3.4], "dress"); F.bone(V(sx-9, sy, 7), V(sx-10, sy+9, 8), [3.6, 4.4], "dress")
F.k = 1.5; F.bone(V(sx-4, sy-.27*hh, .6), V(sx-6.4, sy-.13*hh, 3), [1.9, 1.7], "dress"); F.bone(V(sx-6.4, sy-.13*hh, 3), V(sx-8.6, sy-.05*hh, 8), [1.7, 1.1], "dress"); F.ball(V(sx-9, sy-.045*hh, 8.6), 1.2, "skin"); F.bone(V(sx+4, sy-.27*hh, .4), V(sx+6, sy-.12*hh, 3), [1.9, 1.7], "dress"); F.bone(V(sx+6, sy-.12*hh, 3), V(sx+1, sy-.05*hh, 8), [1.7, 1.1], "dress")
F.group(1.2); F.bone(V(sx, sy-.31*hh, 0), V(sx-.3, sy-.37*hh, .5), [1.3, 1.2], "skin"); fr = F.head(V(sx-.4, sy-.43*hh, .8), (-.62, .12, .78), (0, -1, 0), hh, "skin", ears=False)
F.group(1); F.ball(V(sx+.5, sy-.46*hh, -.6), (4.6, 4.3, 4.2), "hat"); F.ball(V(sx-.6, sy-.485*hh, 1.2), (6.2, 1.1, 5.6), "hat", rot=-6, tilt=-14); F.ball(V(sx-1.4, sy-.345*hh, 4.2), (2.4, 1.2, 1), "bow", rot=20); F.draw(); F.eyes(fr)
# cocuk: sirti bize donuk, denizci yakasi
bx, by, k = at(.60, -.05, .60); q = 1.18*k; B = Fig(c, L, 1); B.mat("cloth", [(0, "#22303a"), (.45, "#56717c"), (.8, "#a7bdbd"), (1, "#e8f0e4")], fold=lambda p: folds(p, 3, .26, (.3, 1, 0), 3)); B.mat("hair", [(0, "#120c0a"), (.6, "#43281a"), (1, "#8d5c38")], fold=lambda p: folds(p, 1.3, .2, (.1, 1, 0), 6)); B.mat("skin", [(0, "#6a3a22"), (1, "#f2c79a")]); B.mat("col", [(0, "#8b907f"), (1, "#ffffff")])
B.group(2.4); B.bone(V(bx, by+1, 0), V(bx, by-.33*q, 0), [4.8, 4, 4.3, 3.4], "cloth", flat=((0, 0, 1), .8)); B.bone(V(bx-4, by-.31*q, 0), V(bx-6.4, by-.12*q, 1), [2, 1.7], "cloth"); B.bone(V(bx+4, by-.31*q, 0), V(bx+6.4, by-.12*q, 1), [2, 1.7], "cloth"); B.group(.8); B.bone(V(bx-2.8, by-.335*q, 1.8), V(bx+2.8, by-.335*q, 1.8), [2, 2.3, 2], "col", flat=((0, 0, 1), .5)); B.bone(V(bx, by-.36*q, 0), V(bx+.2, by-.44*q, 0), [1.4, 1.4], "skin"); B.ball(V(bx+.3, by-.52*q, 0), (3.5, 4, 3.7), "hair"); B.draw()
render([q for q, s in zip(near, see) if s])
rim = [pr(hull(u, 1, s))[:2] for s in (1, -1) for u in np.linspace(0, 1, 30)]; a, b = np.array(rim[:30]), np.array(rim[30:])
fr2 = b if b[:, 1].mean() > a[:, 1].mean() else a; c.solid(c.stroke([(*p, 1.9) for p in fr2], smooth=False), COL["rail"], L, 1.2)
st = [pr(hull(1, w, 1))[:2] for w in np.linspace(0, 1, 10)]; c.solid(c.stroke([(*p, 2.1) for p in st], smooth=False), COL["keel"], L, 1.2)
# ag ve halat
nt = [pr(hull(u, w, 1 if fr2 is a else -1))[:2] for u, w in ((.04, 1.06), (.12, 1.1), (.24, 1.05), (.33, .98), (.3, .78), (.2, .56), (.12, .7), (.05, .74))]
m = c.poly(nt, True); c.solid(m, [(0, "#2a2414"), (.5, "#7b6c3c"), (1, "#d9c47c")], L, 3, bump=c.noise(1, 1)*2.6)
rp = np.array(pr(hull(.80, 1, 1 if fr2 is a else -1))[:2]); ro = [(rp[0], rp[1], 1.2), (rp[0]+1, rp[1]+13, 1.2), (rp[0]-3, rp[1]+25, 1.2), (rp[0]+9, rp[1]+31, 1.2), (rp[0]+22, rp[1]+30, 1.2), (rp[0]+31, rp[1]+33, 1)]
rm = c.stroke(ro); c.mul(c.blur(c.shift(rm, 1.4, .8), .3), .55); c.solid(rm, [(0, "#5a4a28"), (1, "#f4e6b0")], L, .8)

# ---- adam: elleri arkada, bize dogru yurur ----
mx, my, h = 240, 150, 63.
c.fill(c.blur(c.poly([(mx-5, my-1), (mx-3, my+2.4), (mx+5, my+2.6), (mx+40, my+11), (mx+62, my+18), (mx+62, my+13), (mx+44, my+5), (mx+6, my-2.4)]), .7), "#3c4766", .85)
M = Fig(c, L, 1); M.mat("suit", [(0, "#17110a"), (.4, "#4a3920"), (.7, "#86703f"), (1, "#dcc384")], fold=lambda p: folds(p, 4.2, .34, (.25, 1, .1), 3)); M.mat("vest", [(0, "#2c2412"), (.6, "#8f7a44"), (1, "#dcc684")]); M.mat("skin", [(0, "#4e2414"), (.5, "#b56f48"), (1, "#f8cfa0")]); M.mat("shirt", [(0, "#8d8a72"), (1, "#fffef0")]); M.mat("shoe", [(0, "#0c0806"), (1, "#5c4028")]); M.mat("straw", [(0, "#6a4e1c"), (.5, "#c9a349"), (1, "#fff0a8")]); M.mat("tie", [(0, "#141014"), (1, "#4a3a3a")]); M.mat("beard", [(0, "#6b6455"), (1, "#f4eeda")])
M.group(2); k1, a1 = M.leg(V(mx-2.6, my-.50*h, 0), (-.14, 1, .30), (-.05, 1, -.02), h, "suit", fat=1.12); k2, a2 = M.leg(V(mx+2.6, my-.50*h, 0), (.08, 1, .10), (.04, .74, -.70), h, "suit", fat=1.12); M.bone(k1, a1+V(0, .3, 0), [3, 3, 2.9], "suit"); M.bone(k2, a2, [3, 2.9, 2.8], "suit")
M.group(1); M.foot(a1+V(0, .2, 0), (-.30, .42, .85), h, "shoe"); M.foot(a2, (.22, .95, .35), h, "shoe")
M.group(3); M.bone(V(mx, my-.50*h, 0), V(mx, my-.765*h, 0), [5.8, 5.4, 5.8, 5.4], "suit", flat=((0, 0, 1), .8)); M.bone(V(mx-5, my-.77*h, 0), V(mx+5, my-.77*h, 0), [2.1, 2.9, 2.1], "suit"); M.k = 2; M.bone(V(mx-3.4, my-.56*h, 1), V(mx-4.6, my-.40*h, 1.4), [3.6, 3.8, 3.2], "suit"); M.bone(V(mx+3.4, my-.56*h, 1), V(mx+4.8, my-.40*h, 1), [3.6, 3.8, 3.2], "suit")
for s in (-1, 1): M.group(1.2); M.arm(V(mx+s*6.4, my-.765*h, -.6), (s*.24, 1, -.28), (-s*.30, 1, -.60), h, "suit", out=(s, 0, 0), fat=1.25)
M.group(.8); M.bone(V(mx, my-.75*h, 3.8), V(mx, my-.55*h, 4.4), [1.8, 2.4, 2.7], "vest", flat=((0, 0, 1), .6)); M.bone(V(mx, my-.795*h, 3.2), V(mx, my-.735*h, 4.8), [1.6, .9], "shirt"); M.bone(V(mx, my-.785*h, 4.6), V(mx, my-.735*h, 5.4), [.5, .7], "tie")
M.group(1); M.bone(V(mx, my-.79*h, 0), V(mx, my-.85*h, .4), [2.4, 2.2], "skin"); fr = M.head(V(mx, my-.905*h, .6), (-.40, .10, .92), (0, -1, 0), h*1.14, "skin"); M.group(.6); P = fr[0]; M.ball(P(6.8, -7.4), (1.6, 1.5, 1.2), "beard"); M.bone(P(7.8, -2.9, -1.6), P(7.8, -2.9, 1.6), [.4, .7, .4], "beard")
M.group(.8); M.ball(V(mx+.3, my-.968*h, .1), (4, 2.5, 4.2), "straw"); M.ball(V(mx, my-.950*h, .8), (6.4, .8, 6), "straw", tilt=8); M.draw(); M.eyes(fr)
c.fill(c.stroke([(mx-3.5, my-.966*h, .5), (mx, my-.96*h, 1), (mx+4, my-.967*h, .5)]), "#5c3a1a", .9)
rb = c.stroke([(mx+3.4, my-.96*h, .9), (mx+9, my-1.0*h, .9), (mx+13, my-1.06*h, .8), (mx+18, my-1.07*h, .8), (mx+21, my-1.12*h, .4)]); c.fill(rb, "#fbf3b8"); c.fill(c.stroke([(mx+13, my-1.06*h, .7), (mx+17, my-1.12*h, .3)]), "#e6d68a")
for s in (-1, 1): c.fill(c.stroke([(mx+s*.6, my-.60*h, .6), (mx+s*2.2, my-.45*h, .7), (mx+s*4.6, my-.375*h, .9), (mx+s*7.4, my-.395*h, .6)]), "#1c140a", .7)
for i in range(3): c.fill(c.ellipse(mx-.2, my-(.66-.045*i)*h, .4, .4), "#efdf9c")

# ---- amfora parcasi: boyun, iki kulp ve kirik omuz ----
ax, ay = 164, 186; c.fill(c.blur(c.poly([(ax-12, ay+5), (ax+4, ay+9), (ax+26, ay+13), (ax+50, ay+16), (ax+52, ay+11), (ax+34, ay+6), (ax+12, ay+2)], True), .7), "#5a4570", .85)
A = Fig(c, L, 1); A.mat("clay", [(0, "#5a2a24"), (.35, "#b0654a"), (.6, "#e6a87a"), (.82, "#f8dfbc"), (1, "#fffdf2")], fold=lambda p: folds(p, 3.2, .16, (.3, 1, .2), 1.2, False))
u = np.array([-.42, -.90, .12]); u /= np.linalg.norm(u); n1 = np.array([.90, -.42, .0]); n1 = n1/np.linalg.norm(n1); o = V(ax, ay-1, 0); A.group(2.4)
A.bone(o-u*3, o+u*8, [14.5, 13, 8.5], "clay"); A.bone(o+u*8, o+u*25, [6.6, 4.5, 4.3, 4.7], "clay"); A.group(1.2); A.bone(o+u*25-n1*3.4, o+u*25+n1*3.4, [2.4, 2.6, 2.4], "clay"); A.bone(o+u*27-n1*3.6, o+u*27+n1*3.6, [1.8, 2.2, 1.8], "clay")
for s in (1, -1):
    hk = curve([o+u*22+n1*s*4.2, o+u*24.5+n1*s*9, o+u*20+n1*s*13.4, o+u*11+n1*s*13.6, o+u*3.5+n1*s*10.4], False, 4)
    for i in range(len(hk)-1): A.bone(hk[i], hk[i+1], [1.9, 1.9], "clay")
bg = c.px.copy(); am = A.draw(); q0 = lambda t0, r0: tuple((o+u*t0+n1*r0)[:2])
jag = [(-20, 20), (-2, 20), (-1, 13), (-5, 10), (-1.5, 6.5), (-6, 3), (-2.5, 0), (-7, -4), (-3, -7), (-1, -10), (1.5, -13), (1, -20), (-20, -20)]; br = c.poly([q0(*k) for k in jag])
keep = am*(1-br); c.px = c.px*(1-br[..., None])+bg*br[..., None]; ed = am*br*c.shift(1-br, -.9, 2.6); c.fill(ed, "#7a3a2c"); c.fill(ed*c.shift(1-br, -.3, 1), "#f0cfa6")
e0 = q0(27.6, 0); c.fill(c.ellipse(e0[0], e0[1], 3.6, 1.1, 25), "#5a2a24")
c.solid(c.ellipse(118, 176, 1.7, 1), [(0, "#4a2a1c"), (1, "#d98a5a")], L, 1)
c.save("astral")
