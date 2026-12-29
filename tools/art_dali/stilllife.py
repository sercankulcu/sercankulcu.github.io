"""Nature Morte Vivante (1956) uzerine: masanin ustunde her sey havada; bakis acisi ve yerlesim bizim."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt_
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 225, seed=5); L = np.array([-.58, -.60, .55]); L /= np.linalg.norm(L); HV = L+np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
unit = lambda v: np.array(v, float)/np.linalg.norm(v)

# ---- donel cisim agi: profil (h, r), eksen a; normaller agdan hesaplanir ----
def lathe(pos, a, prof, shade, k=1., n=72, m=70, warp=None, glass=False):
    a = unit(a); e1 = unit(np.cross(a, [0, 0, 1.0001])); e2 = np.cross(a, e1)
    p = np.array(prof, float)*k; t = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; s = np.linspace(0, t[-1], m)
    h, r = np.interp(s, t, p[:, 0])[:, None], np.interp(s, t, p[:, 1])[:, None]; th = np.linspace(0, 2*np.pi, n+1)[None]
    if warp: r = r*warp(th, h/k)
    ro = lambda f: f[..., None]
    P = np.array(pos, float)+ro(h+0*th)*a+ro(r*np.cos(th))*e1+ro(r*np.sin(th))*e2
    N = np.cross(P[1:, 1:]-P[:-1, :-1], P[1:, :-1]-P[:-1, 1:]); N /= np.linalg.norm(N, axis=-1, keepdims=True)+1e-9
    H, T = (h[:-1]+h[1:])/2/k+0*th[:, 1:], (th[:, 1:]+th[:, :-1])/2+0*h[1:]
    # yon: a yukari giderken normal disa bakmali
    rad = np.cos(T)[..., None]*e1+np.sin(T)[..., None]*e2; up = np.diff(h[:, 0]) > 0
    if (N*rad).sum(-1)[up].sum() < 0: N = -N
    z = P[:-1, :-1, 2]+P[1:, 1:, 2]; total = np.zeros_like(c.X)
    for side in ((-1, 1) if glass else (1,)):
        im = Image.new("RGB", (c.W, c.H)); al = Image.new("L", (c.W, c.H)); d, g = ImageDraw.Draw(im), ImageDraw.Draw(al)
        q = N*side; col, A = shade(q, H, T, side); col = (np.clip(col, 0, 1)*255).astype(int); A = (np.clip(A+0*z, 0, 1)*255).astype(int)
        for o in np.argsort(z, axis=None):
            i, j = divmod(o, n)
            if q[i, j, 2] <= 0: continue
            pt = [tuple(P[u, v, :2]*SS) for u, v in ((i, j), (i, j+1), (i+1, j+1), (i+1, j))]; d.polygon(pt, fill=tuple(col[i, j])); g.polygon(pt, fill=int(A[i, j]))
        w = np.asarray(al, float)/255; c.fill(w, np.asarray(im, float)/255); total = np.maximum(total, w)
    return total
def matte(stops, sp=.25, pw=30, tint=None):
    def f(n, h, t, side):
        col = c.ramp(np.clip((n@L*.5+.5-.12)/.88, 0, 1), stops)
        if tint: col = tint(col, h, t)
        return col+(np.clip(n@HV, 0, 1)**pw)[..., None]*sp, 1.
    return f
def silver(n, h, t, side):
    ry = 2*n[..., 2]*n[..., 1]; rx = 2*n[..., 2]*n[..., 0]   # yansiyan gok, ufuk ve beyaz ortu
    col = c.ramp((ry+rx*.25+1.2)/2.4, [(0, "#4a6c94"), (.22, "#9fbcd0"), (.38, "#fff6dc"), (.48, "#cda878"), (.56, "#4a4c5c"), (.66, "#7b8290"), (.8, "#c9ced2"), (1, "#7c8492")])
    return col*(.62+.5*np.clip(n@L, 0, 1))[..., None]+(np.clip(n@HV, 0, 1)**40)[..., None]*.6, 1.
def ball(x, y, r, stops, sp=.6, ry=None, ang=0):
    ry = ry or r; m = c.ellipse(x, y, r, ry, ang); a = np.radians(ang); dx, dy = c.X-x, c.Y-y; u, v = (dx*np.cos(a)+dy*np.sin(a))/r, (-dx*np.sin(a)+dy*np.cos(a))/ry
    w = np.sqrt(np.clip(1-u*u-v*v, 0, 1)); n = np.stack([u*np.cos(a)-v*np.sin(a), u*np.sin(a)+v*np.cos(a), w], -1); l = np.clip((n@L*.5+.5-.12)/.88, 0, 1)
    l = np.clip(l+.2*np.clip(n[..., 1]-.3, 0, 1)*(1-w), 0, 1)
    c.fill(m, np.clip(c.ramp(l, stops)+(np.clip(n@HV, 0, 1)**46)[..., None]*sp, 0, 1)); return m

# ---- gok, deniz, burun ----
H = 92
c.vgrad(0, H, [(0, "#234f86"), (.3, "#4a83ae"), (.58, "#93b9bd"), (.78, "#e3d6a2"), (1, "#f9d587")])
cl = c.noise(2.2, 26); c.fill(np.clip((cl-.58)*3, 0, 1)*np.clip((c.Y-34)/40, 0, 1)*(c.Y < H-3), "#f6b872", .5)
c.vgrad(H, 175, [(0, "#d9c79a"), (.08, "#7fa9b4"), (.35, "#3f7796"), (1, "#285573")])
c.fill((c.Y > H)*(c.noise(.45, 9) > .62), "#cfdcc4", .4)
hd = c.poly([(196, 92.6), (206, 90), (222, 87), (238, 82), (256, 80), (270, 76), (288, 78), (288, 92.6)]); v = np.clip(c.light(c.noise(3, 4)*10, (-.6, -.5, .6))*.8+.05, 0, 1)
c.fill(hd, c.ramp(v, [(0, "#5a5668"), (.5, "#9a8478"), (1, "#e6bd8c")]))
# gokteki sarmal
SX, SY = 34, 30
sp = [(SX+(1.5+t*1.55)*np.cos(t+.5)*1.2, SY+(1.5+t*1.55)*np.sin(t+.5)*.8, (.6+t*.17)*min(1, (17.6-t)/6)) for t in np.linspace(0, 17, 160)]
sw = c.stroke(sp, smooth=False); fade = np.clip(1.3-np.hypot(c.X-SX, (c.Y-SY)*1.2)/34, 0, 1)
c.fill(c.blur(c.shift(sw, 1, 1.4), .7)*fade, "#183a68", .6); c.fill(c.blur(sw, .7)*(.5+.6*c.noise(2, 5)), "#f0e6cc", .62)

# ---- korkuluk: soldan saga uzaklasir ----
ST = [(0, "#54453f"), (.4, "#947a66"), (.72, "#d9bc92"), (1, "#fff0cb")]
yt = lambda x: 122-x*.052; ks = lambda x: 1.42-x*.0024    # korkulugun ustu ve olcegi
yb = lambda x: yt(x)+38*ks(x)
c.fill(np.clip((c.Y-yb(c.X))*SS, 0, 1), "#8c705a")
prof = [(0, 0), (0, 4.6), (3, 4.6), (3.4, 2.8), (6, 3), (10, 5), (14, 4.6), (19, 2.6), (23, 2), (25, 3.4), (27, 4.2), (30, 4.2), (30, 0)]
x = -4.
while x < 292: lathe((x, yb(x)-1, 0), (0, -1, .10), prof, matte(ST, .1), ks(x), n=28, m=34); x += 16.5*ks(x)
tex = 1+((c.noise(1, 3)-.5)*.3)[..., None]
def slab(y, h, st):
    q = (c.Y-y)/h; c.fill(np.clip(q*h*SS, 0, 1)*np.clip((1-q)*h*SS, 0, 1), np.clip(c.ramp(q, st)*tex, 0, 1))
slab(yt(c.X), 9*ks(c.X), [(0, "#fbe6bd"), (.28, "#ecd0a0"), (.32, "#b39474"), (.75, "#9a7d66"), (1, "#5d4a44")]); slab(yb(c.X)-2, 6*ks(c.X), [(0, "#eccfa2"), (.35, "#c7a680"), (.4, "#937763"), (1, "#5d4a44")])

# ---- kosesi bize bakan masa: altta kirmizi, ustte beyaz ortu ----
BK, LF, FR, RT = (176, 150), (-14, 168), (104, 203), (312, 170)
tabl = c.poly([BK, LF, FR, RT]); body = c.poly([BK, LF, (-14, 230), (312, 230), RT])
c.mul(c.blur(c.shift(body, 0, -1.5), 2), .5)
RD = [(0, "#3a0d12"), (.45, "#8a2420"), (.8, "#cc4d34"), (1, "#f09a6a")]
ed = np.where(c.X < 104, 168+(c.X+14)*35/118, 203-(c.X-104)*33/208)      # on kenarin y degeri
left = (c.X < 104); fz = c.noise(20, 3.6)*9*(c.Y > ed)+c.noise(4, 9)*1.6*(c.Y <= ed)
c.fill(body, c.ramp(np.clip(c.light(fz, L)*.95+np.where(c.Y > ed, np.where(left, -.08, -.30), .06), 0, 1), RD)); c.fill(c.stroke([LF, FR, RT], .9, False), "#f3a878", .7)
WH = [(0, "#5f6b88"), (.35, "#a3abb9"), (.65, "#e4e0d6"), (1, "#fffbee")]
q = lambda s, t: tuple(np.array(FR)*(1-s)*(1-t)+np.array(RT)*s*(1-t)+np.array(LF)*(1-s)*t+np.array(BK)*s*t)
W0, W1, W2, W3 = q(0, .74), q(0, 0), q(.70, 0), q(.70, .74)
top = c.poly([W0, W1, W2, W3])
hx = np.linspace(W0[0], W2[0], 90); e0 = np.interp(hx, [W0[0], 104, W2[0]], [W0[1], 203, W2[1]])
hang = c.poly([(a, b-.4) for a, b in zip(hx, e0)]+[(a, b+15+1.8*np.sin(a/6.)+1.1*np.sin(a/3.1+1)) for a, b in zip(hx[::-1], e0[::-1])])
c.mul(c.blur(c.shift(np.maximum(top, hang), 1.2, 2.4), 1)*body, .35)
pl = (1.2*np.sin(c.X/3.6+1+.5*np.sin(c.X/9))+.7*np.sin(c.X/1.9))*np.clip((c.Y-ed)/9, 0, 1)
c.fill(hang, c.ramp(np.clip(c.light(pl, L)*.95+np.where(left, .0, -.24), 0, 1), WH))
fold = c.noise(5, 15)*4+c.noise(2.5, 5)*.9
for s0, t0, s1, t1 in ((.35, 0, .35, .74), (0, .37, .7, .37)):      # utu cizgileri
    (x0, y0), (x1, y1) = q(s0, t0), q(s1, t1); n = np.array([y1-y0, x0-x1])/np.hypot(x1-x0, y1-y0); fold = fold+.8*np.exp(-(((c.X-x0)*n[0]+(c.Y-y0)*n[1])/.9)**2)
c.fill(top, c.ramp(np.clip(c.light(fold, (-.7, -.45, .55))+.10, 0, 1), WH)); c.fill(c.stroke([W0, W1, W2], .8, False), "#fffdf4", .8)
def cast(x, y, rx, ry, a=.5, ang=0, b=1.6): c.fill(c.blur(c.ellipse(x, y, rx, ry, ang), b)*np.maximum(top, tabl), "#2f3350", a)

# ---- gumus meyve kasesi ----
bowl = [(0, 0), (0, 11), (1.6, 11), (3, 6), (6, 3), (12, 2.6), (15, 4.5), (17, 11), (20, 19), (25, 26), (31, 30), (32, 31), (32, 29.4), (26, 24.6), (21.6, 18), (19, 10), (18.2, 0)]
twist = lambda th, h: 1+(.022*np.cos(14*th+h*.25)+.07*np.cos(2*th+.6+h*.05))*np.clip((h-14)/8, 0, 1)
lathe((262, 86, 0), (-.74, -.60, .36), bowl, silver, 1.08, n=120, m=110, warp=twist)
PE = [(0, "#5a1f14"), (.35, "#b9512c"), (.65, "#ee9a4c"), (1, "#ffe39a")]; AP = [(0, "#3a0a10"), (.4, "#96191e"), (.72, "#d8432e"), (1, "#ffb27a")]; GA = [(0, "#26401a"), (.4, "#5f8a30"), (.72, "#a9c850"), (1, "#f3f3ae")]
CH = [(0, "#22040c"), (.45, "#74101c"), (.75, "#bb2430"), (1, "#f2766a")]; PU = [(0, "#161030"), (.45, "#3f2f66"), (.78, "#7c6aa4"), (1, "#c8bfe0")]
def apple(x, y, r, a, st, blush=None):
    pr = [(-.80, 0), (-.86, .25), (-.88, .42), (-.70, .72), (-.30, .96), (.1, 1), (.45, .9), (.68, .66), (.74, .42), (.66, .2), (.5, .03)]
    def tint(col, h, t): w = (np.clip(.5+.5*np.cos(t+1.0), 0, 1)**1.5*.75)[..., None]; return col*(1-w)+col*w*rgb(blush)*1.5
    lathe((x, y, 0), a, pr, matte(st, .4, 34, tint if blush else None), r, n=60, m=60)
    a = unit(a); q = np.array([x, y])+a[:2]*r*.5; c.fill(c.stroke([tuple(q)+(.9,), tuple(q+a[:2]*r*.4+[.6, 0])+(.9,), tuple(q+a[:2]*r*.8+[2, 0])+(1.3,)]), "#3c2413")
ball(222, 66, 8.6, PE, .15); c.fill(c.blur(c.stroke([(215.5, 61, .3), (217.5, 66, 1.1), (217, 72, .3)]), .2), "#a34a22", .6)
apple(207, 44, 12, (.35, -.7, .6), AP); ball(188, 60, 5.6, PU, .25, 6.8, 30); apple(178, 33, 10, (-.6, -.6, .55), GA, "#e08a50")
def cherry(x, y, r, stem):
    ball(x, y, r, CH, .85); c.fill(c.ellipse(x+stem[0][0]*.2, y-r*.6, 1.3, .6), "#2a0510", .8)
    c.fill(c.stroke([(x+stem[0][0]*.2, y-r*.6, .8)]+[(x+a, y+b, .8) for a, b in stem]+[(x+stem[-1][0]+.5, y+stem[-1][1]-.6, 1.7)]), "#5c6a2a")
cherry(150, 28, 4.6, [(2, -7), (7, -13)]); cherry(200, 22, 4.4, [(-1, -7), (-6, -12), (-7, -17)]); cherry(160, 52, 4.4, [(3, -7), (8, -11)])

# ---- kirlangic ----
def swallow(x, y, k, ang):
    ca, sa = np.cos(np.radians(ang)), np.sin(np.radians(ang)); T = lambda p: [(x+(a*ca-b*sa)*k, y+(a*sa+b*ca)*k)+tuple(w*k for w in r) for a, b, *r in p]
    BL = [(0, "#0a0f22"), (.45, "#1f3260"), (.78, "#4a6ea4"), (1, "#bcd4ea")]
    far = c.poly(T([(-6, -2), (-4, -9), (2, -18), (11, -26), (22, -31), (15, -21), (9, -11), (6, -3)])); c.solid(far, [(0, "#131a30"), (.6, "#32466e"), (1, "#7d94b4")], L, 2)
    for p in ([(11, -1), (20, -3), (33, -8), (22, .5), (12, 2)], [(11, 1), (20, 2.4), (34, 4.5), (20, 4.8), (10, 3.4)]): c.solid(c.poly(T(p)), BL, L, 1)
    b = c.poly(T([(-17, -.8), (-13.5, -4), (-8, -4.6), (0, -4), (10, -1.6), (15, .6), (8, 3.4), (-1, 4.8), (-9, 3.6), (-14, 1.2)]), True); c.solid(b, BL, L, 4*k)
    c.fill(c.blur(c.poly(T([(-9, 1.5), (0, 1.8), (13, 1.2), (8, 5), (-2, 6), (-10, 5)]), True), .25)*b, "#f2e6cf"); c.fill(c.poly(T([(-15.5, -.4), (-11, -.8), (-8.4, 1.4), (-9.5, 4), (-14, 2)]), True)*b, "#b4492a")
    c.fill(c.poly(T([(-16, -1.8), (-20.2, -.2), (-16, .6)])), "#0a0c16"); e = T([(-13.2, -1.8)])[0]; c.fill(c.ellipse(*e, .9*k, .9*k), "#05060c"); c.fill(c.ellipse(e[0]-.3, e[1]-.3, .35, .35), "#ffffff")
    w = c.poly(T([(-7, -2), (-3, 6), (4, 15), (15, 24), (29, 31), (20, 19), (13, 8), (6, -1), (-1, -3.6)])); c.solid(w, BL, L, 2.4*k)
    for i in range(6): c.fill(c.stroke(T([(-1+i*1.5, 2+i*1.4, .5), (7+i*2.2, 9+i*3.1, .5), (12+i*2.6, 11+i*3.6, .3)]))*w, "#0a1024", .8)
swallow(42, 82, .84, -12)

# ---- sise ve dokulen su ----
bot = [(0, 0), (0, 10), (1.5, 12), (30, 12), (36, 11), (41, 7), (45, 4.4), (56, 3.8), (57, 5), (60, 5), (60, 3.4)]
ax = unit((.52, .72, .42)); bp = np.array([91., 20., 0]); BK2 = 1.08
def glass(n, h, t, side):
    f = (1-abs(n[..., 2]))**1.5; cut = (abs((h*.16+t*1.43) % 1-.5)+abs((h*.16-t*1.43) % 1-.5))*(h > 3)*(h < 33)   # baklava kesim
    col = c.ramp(np.clip(.25+.5*(n@L)+.35*cut, 0, 1), [(0, "#17394a"), (.4, "#4f8896"), (.75, "#b5dcd8"), (1, "#f6fff6")]); s = np.clip(n@HV, 0, 1)**26
    return col+s[..., None]*.9, np.clip((.22 if side < 0 else .28)+.7*f+.25*(cut > .72)+s*.8, 0, .96)
lathe(bp, ax, bot, glass, BK2, n=96, m=100, glass=True)
mo = bp+ax*60*BK2
def water(p):
    m = c.stroke(p); c.solid(m, [(0, "#2d6480"), (.4, "#7fb6c4"), (.7, "#d5eeea"), (1, "#ffffff")], L, 3, bump=.6*np.sin(c.X*.8+c.Y*.5+c.noise(4)*9), alpha=.88)
water([(mo[0]-.5, mo[1]-.5, 6.2), (133, 76, 6), (141, 87, 6.6), (152, 95, 7.4), (164, 95, 6.4), (171, 88, 4.8), (168, 80, 3), (162, 81, 1.4)]); water([(148, 95, 3.8), (155, 104, 3.4), (153, 113, 2.8), (146, 117, 1)])
for x, y, r in ((179, 86, 1.9), (177, 76, 1.2), (161, 109, 1.6), (143, 125, 1.5), (182, 95, 1.2), (134, 92, 1.3), (157, 120, 1)): ball(x, y, r, [(0, "#2d6480"), (.5, "#9fcfd8"), (1, "#ffffff")], .8)

# ---- karnabahar ----
def cauli(x0, y0, R):
    GR = [(0, "#1c3420"), (.4, "#4f7440"), (.72, "#9dba6c"), (1, "#eef0b4")]
    for ang, ln, w in ((205, 1.42, .52), (158, 1.36, .50), (-22, 1.36, .5), (25, 1.44, .52), (125, 1.42, .55), (55, 1.42, .55), (90, 1.42, .6)):
        a = np.radians(ang); d = np.array([np.cos(a), np.sin(a)]); q = np.array([-d[1], d[0]]); f = lambda s, t: tuple(np.array([x0, y0+2])+d*R*s+q*R*t)
        lf = c.poly([f(.3, -w*.7), f(.8, -w), f(1.15, -w*.8), f(ln-.06, -.2), f(ln, .08), f(1.18, w*.75), f(.8, w), f(.3, w*.7)], True)
        c.mul(c.blur(c.shift(lf, 1, 1.4), .8)*.6, .4); u = (c.X-x0)*q[0]+(c.Y-y0)*q[1]; s = (c.X-x0)*d[0]+(c.Y-y0)*d[1]
        c.solid(lf, GR, L, 3, bump=.5*np.sin((s-abs(u)*.8)*1.3)-1.2*np.exp(-(u/1.2)**2)+c.noise(3)*2); c.fill(c.stroke([f(.5, 0)+(1.5,), f(1.0, .02)+(1.,), f(ln-.1, .05)+(.4,)])*lf, "#dfe6b0", .8)
    Z = np.full_like(c.X, -9.); n = 46
    for i in range(n):   # altin aciya gore dizilmis cicekler
        t = np.sqrt((i+.5)/n); a = i*2.39996; hh = np.sqrt(max(0, 1-(t*.97)**2)); px, py, pz = np.cos(a)*t*R, np.sin(a)*t*R*.9-1.2*hh, hh*R*.75; fr = R*(.13+.085*t)*1.22
        for j in range(17):
            tt = np.sqrt((j+.5)/17); b = j*2.39996+i; qx, qy, qz, r = px+np.cos(b)*tt*fr, py+np.sin(b)*tt*fr*.92, pz+np.sqrt(1-tt*tt*.95)*fr*.8, fr*.34
            x1, x2, y1, y2 = [int(k*SS) for k in (x0+qx-r, x0+qx+r+1, y0+qy-r, y0+qy+r+1)]; sl = np.s_[max(y1, 0):y2, max(x1, 0):x2]
            dd = 1-((c.X[sl]-x0-qx)**2+(c.Y[sl]-y0-qy)**2)/r**2; Z[sl] = np.maximum(Z[sl], np.where(dd > 0, qz+r*np.sqrt(np.clip(dd, 0, 1)), -9))
    m = (Z > -8).astype(float); zz = np.maximum(Z, 0); occ = np.clip((c.blur(zz, 2.2)-zz)/2.0, 0, 1)
    dome = np.sqrt(np.clip(1-((c.X-x0)/R/1.12)**2-((c.Y-y0)/R/1.02)**2, 0, 1))*R*.9
    l = np.clip(.62*c.light(dome, L)+.40*c.light(c.blur(zz, .25), L)-.70*occ+.12, 0, 1)
    c.mul(c.blur(m, 1.4)*.7, .45); c.fill(m, c.ramp(l, [(0, "#4a4a5c"), (.3, "#8e8a8a"), (.58, "#d6cbb2"), (.8, "#f6eed4"), (1, "#fffdf2")]))
cast(66, 187, 25, 5, .7); cauli(48, 143, 23)

# ---- masaya yakin olanlar ----
cast(128, 176, 13, 3, .6); cast(200, 178, 34, 2.4, .7, -10); cast(158, 190, 17, 2.8, .7); cast(112, 194, 9, 1.8, .6); cast(180, 165, 9, 2, .4)
pear = [(-14, 0), (-14.4, 2), (-12, 7), (-7, 10.6), (-1, 11.6), (5, 10), (10, 6.8), (15, 5), (19, 4), (21, 2.4), (21.2, 0)]
def pt(col, h, t): w = np.clip(np.sin(t+.4), 0, 1)[..., None]*.4; return col*(1-w)+w*col*rgb("#d06a38")*1.5
lathe((112, 136, 0), (.55, -.70, .42), pear, matte([(0, "#4a3412"), (.35, "#9a7a24"), (.68, "#dcc04c"), (1, "#fff3a6")], .3, 30, pt), .95, n=64, m=60)
c.fill(c.stroke([(122, 122.5, 1.4), (125, 118, 1.2), (130, 116, 1.8)]), "#3f2815")
# bicak
KA = -.30; T = lambda p: [(198+(a*np.cos(KA)-b*np.sin(KA))*.8, 163+(a*np.sin(KA)+b*np.cos(KA))*.8)+tuple(r) for a, b, *r in p]
bl = c.poly(T([(-50, 2.2), (-42, -1.8), (-30, -3.8), (12, -4), (12, 2.8), (-34, 3.4)]))
c.fill(bl, c.ramp(((c.X-158)/52+(c.Y-168)*.05), [(0, "#8aa0b4"), (.3, "#f4f8f6"), (.48, "#7e93a8"), (.62, "#dfe8ea"), (1, "#56687e")])); c.fill(c.poly(T([(-50, 2.2), (-34, 1.6), (12, 1), (12, 2.8), (-34, 3.4)])), "#ffffff", .75)
c.fill(c.stroke(T([(-42, -1.8), (-30, -3.8), (12, -4)]), .6), "#3d4a5e", .8)
c.solid(c.poly(T([(12, -4.6), (15, -4.6), (15, 3.4), (12, 3.4)])), [(0, "#4a3414"), (.6, "#c79a44"), (1, "#fff0b0")], L, 1.5)
c.solid(c.poly(T([(15, -3.6), (26, -3.2), (38, -4.2), (44, -2.6), (44, 1.8), (38, 3.6), (26, 2.4), (15, 2.6)]), True), [(0, "#1a0f0c"), (.45, "#4c2c1c"), (.8, "#9a6a40"), (1, "#f0cc94")], L, 3)
# kadeh ve sarap
cup = [(0, 0), (.2, 9), (1, 9), (2, 2), (5, 1.2), (17, 1.1), (20, 3), (23, 7.4), (28, 10), (34, 10.4), (42, 9.4), (42.8, 9.2)]
ga = unit((.40, -.86, .30)); gp = np.array([140., 188., 0]); GK = 1.2
def gl2(n, h, t, side):
    f = (1-abs(n[..., 2]))**1.4; s = np.clip(n@HV, 0, 1)**24; wine = ((h > 20.5) & (h < 33+2.5*np.cos(t)))
    col = c.ramp(np.clip(.3+.6*(n@L), 0, 1), [(0, "#38506a"), (.5, "#a9c6d2"), (1, "#ffffff")]); red2 = c.ramp(np.clip(.2+.7*(n@L), 0, 1), [(0, "#2c0410"), (.6, "#96182a"), (1, "#e8604a")])
    return np.where(wine[..., None], red2, col)+s[..., None]*.9, np.where(wine, .86, np.clip(.20+.8*f+s*.8+.6*(h > 41.4), 0, .95))
lathe(gp, ga, cup, gl2, GK, n=72, m=80, glass=True)
rc = gp+ga*42*GK; WN = [(0, "#2c0410"), (.5, "#8e1628"), (.8, "#d24a40"), (1, "#ffc0a0")]
V = lambda p: [(rc[0]+a, rc[1]+b)+tuple(w) for a, b, *w in p]   # sarap: yuzeyden kalkan ince, saydam tabaka ve diller
sheet = c.poly(V([(-10, 9), (-7, 3), (-3, -3), (1, -9), (5, -14), (9, -16), (12, -14), (15, -12), (17, -8), (14, -7), (10, -6), (7, -1), (5, 5), (2, 11), (-4, 12)]), True)
tong = [c.stroke(V(p)) for p in ([(4, -11, 5), (7, -18, 3), (8, -24, 1.8), (12, -28, .7)], [(9, -13, 5), (16, -17, 2.8), (23, -18, 1.8), (28, -15, .6)], [(13, -9, 4), (20, -9, 2.4), (25, -5, 1.5), (26, 0, .6)], [(0, -6, 3.4), (-2, -13, 1.8), (-1, -18, .6)])]
wv = np.maximum.reduce([sheet]+tong); inn = np.clip(edt_(wv > .5)/SS/1.1, 0, 1); rip = c.noise(4)
c.fill(wv, c.ramp(np.clip(.25+.5*rip+.12*np.sin(c.X*.75+c.Y*.45+rip*7), 0, 1), [(0, "#3a0512"), (.5, "#7c1022"), (1, "#b02a34")]), .74)
c.fill(wv*(1-inn), "#e88a7c", .62)      # acik kenar
for p in ([(-5, 4, .5), (-1, -4, 1.3), (4, -11, 1.1), (7, -18, .5)], [(3, 1, .4), (7, -7, 1), (13, -12.5, .9), (20, -16.6, .4)], [(14, -8.6, .4), (20, -8.4, .8), (24, -5, .3)]): c.fill(c.stroke(V(p))*wv, "#fff0e6", .85)
for x, y, r in ((15, -31, 1.7), (20, -34, 1), (32, -13, 2), (37, -9, 1.2), (41, -3, .8), (27, 5, 1.6), (29, 11, 1), (0, -23, 1.1), (24, -24, 1.2)): ball(rc[0]+x, rc[1]+y, r, WN, .9)
# uzum taneleri, yaprak, kiraz
for x, y in ((106, 184), (115, 187)): ball(x, y, 4.6, [(0, "#2e3a16"), (.4, "#7c8e38"), (.75, "#c3d070"), (1, "#fbf8c0")], .7, 5.2, 20)
cast(208, 187, 17, 3, .55, -8); LX, LY = 208, 181
lob = [(-64, .34, 1), (-14, .32, 1.05), (32, .34, 1), (-112, .28, .78), (82, .30, .74)]; vs = []; ms = []
G = lambda x, y: (LX+x*18-4, LY+(y*.55-x*.10)*18)
for an, wd, ln in lob:
    q0 = np.radians(an); dx, dy = np.cos(q0), np.sin(q0); W2_ = lambda s_, t_: G(-.35+dx*ln*s_-dy*t_, dy*ln*s_+dx*t_)
    ms.append(c.poly([W2_(0, -.12), W2_(.5, -wd*.8), W2_(.75, -wd), W2_(1.02, -wd*.35), W2_(1.1, 0), W2_(1.02, wd*.35), W2_(.75, wd), W2_(.5, wd*.8), W2_(0, .12)], True)); vs.append([W2_(0, 0)+(1.1,), W2_(.5, .02)+(.9,), W2_(1, 0)+(.4,)])
lf = np.maximum.reduce(ms); c.solid(lf, [(0, "#152610"), (.45, "#44672c"), (.8, "#8da84e"), (1, "#e6eaa0")], L, 2.2, bump=c.noise(3)*2.4)
for g in vs: c.fill(c.stroke(g), "#dde4a4", .8)
c.fill(c.stroke([G(-.35, 0)+(1.2,), G(-.62, .1)+(1.2,), G(-.85, .0)+(1.5,)]), "#8a9a50")
cherry(86, 178, 4.4, [(3, -7), (9, -11)])

# ---- boynuz tutan el: parmaklar ve el sirti tek yukseklik alaninda ----
O = 20; Q = lambda p: [(a, b+O)+tuple(r) for a, b, *r in p]
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter
SK = [(0, "#3f2018"), (.28, "#8f5a42"), (.55, "#cf9a74"), (.8, "#f2cda2"), (1, "#fff0d2")]
hb = c.stroke(Q([(263, 157, 17), (258, 143, 17.5), (252, 127, 15.5), (244, 111, 12), (232, 96, 7.6), (217, 85, 1)])); c.fill(c.blur(c.shift(hb, 3, 3), 2), "#2a2a3a", .3)
c.solid(hb, [(0, "#100e12"), (.35, "#352d2e"), (.65, "#6e5f54"), (.85, "#b3a184"), (1, "#f6ead0")], L, 8, bump=.22*np.sin((c.Y+c.X*.35)*1.5)*np.clip((c.Y-108-O)/14, 0, 1)+c.noise(6, 1.4)*.8)
def ridge(p):
    m = c.stroke(Q(p)); d = edt(m > .5)/SS; rr = d.max(); return m, np.sqrt(np.clip(rr*rr-(rr-d)**2, 0, None))
fin = [ridge(p) for p in ([(275, 119, 9), (264, 118, 8.8), (253, 119.5, 8), (245, 124, 6.6), (244, 128, 4.6)], [(276, 127, 9), (265, 126.6, 9), (254, 128, 8.4), (246, 133, 6.8), (246, 137, 4.6)],
    [(276, 135, 8.6), (266, 135, 8.6), (256, 136.4, 8), (249, 141, 6.4), (249, 144.6, 4.4)], [(276, 142, 7.4), (267, 142.6, 7.4), (259, 144, 6.8), (253.6, 148, 5.4), (254, 151, 3.8)])]
pm, pz = ridge([(270, 129, 25), (279, 129, 27), (288, 130, 24), (302, 132, 23)]); pz = pz*.62
tm, tz = ridge([(284, 119, 12), (272, 110, 10), (261, 106, 8.6), (252, 108, 7.4), (247, 111, 5.4)])
Z = np.maximum.reduce([pz*np.clip((c.X-262)/8, 0, 1)+0]+[f[1] for f in fin]); Z = gaussian_filter(Z, SS*.45); soft = gaussian_filter(Z, SS*2.2); w = np.clip((c.X-268)/12, 0, 1); Z = Z*(1-w)+soft*w
hm = np.maximum.reduce([pm*(c.X > 266)]+[f[0] for f in fin]); c.fill(c.blur(c.shift(hm, -1, 2.4), 1.1)*hb, "#17100f", .6)
def skin(m, z, crease=0):
    occ = np.clip((gaussian_filter(z, SS*1.5)-z)/2.4, 0, 1); l = np.clip(c.light(z, L)*.5+.5-.14, 0, 1)/.86; l = l-.42*occ-crease; c.fill(m, c.ramp(np.clip(l, 0, 1), SK))
kn = sum(c.bump(x, y+O, 3, 2.6, .9) for x, y in ((270, 118), (271, 126.6), (271.5, 135), (271.5, 142.4)))+sum(c.bump(x, y+O, 2.4, 3, .7) for x, y in ((252, 119.6), (253, 128.2), (255.6, 136.6), (258.6, 144.2)))
ten = sum(c.bump(281, y+O, 7, 1.2, .5, a) for y, a in ((121, 6), (127.5, 2), (134, -3)))
skin(hm, Z+kn+ten, .10*np.clip((c.Y-O-136)/14, 0, 1))
for x, y in ((250.4, 121), (251.6, 129.6), (254, 138), (257.6, 145.4)): c.fill(c.stroke(Q([(x, y-1.8, .3), (x-.9, y, .7), (x-.6, y+1.8, .3)])), "#8f5a42", .55)
c.fill(c.blur(c.shift(tm, 0, 2), 1)*np.maximum(hb, hm), "#2c120e", .5); skin(tm, gaussian_filter(tz, SS*.5)+c.bump(264, 106+O, 3, 3, .8))
c.fill(c.ellipse(249.4, 109+O, 2.7, 1.7, -24), "#f6d8bc"); c.fill(c.ellipse(248.8, 108.5+O, 1.5, .7, -24), "#fff6e6")
c.save("stilllife")
