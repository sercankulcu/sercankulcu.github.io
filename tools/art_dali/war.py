"""The Face of War (1940) uzerine: colde kurumus bir yuz, gozlerinde ve agzinda ayni yuz, yilanlar, kayada el izi. Kadraj bizim."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from kit import Canvas, SS, curve, rgb
W, HH, H = 288, 226, 166
c = Canvas(W, HH, seed=5); L = np.array([.62, -.52, .59]); L /= np.linalg.norm(L)
FX, FY, K, YAW, ROT = 180, 103, 90, .30, .13   # bas: hafif donuk ve yana egik

# ---- gok, col ----
wave = (c.noise(7, 70)-.5)*20
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave*(c.Y < H))/H, [(0, "#2c5560"), (.3, "#4d7c7c"), (.58, "#8ea68c"), (.82, "#d3c78c"), (1, "#f0dc9c")]))
c.vgrad(H, HH, [(0, "#e6c071"), (.1, "#d6a552"), (.4, "#b87f3a"), (.75, "#7d5026"), (1, "#4d2f19")])
c.px *= 1+((c.noise(.8, 9)-.5)*.16*(c.Y > H)*np.clip((c.Y-H)/25, .2, 1))[..., None]
c.fill(c.blur(c.ellipse(168, 199, 66, 9, -3), 3.5), "#2a170e", .72)   # havadaki basin yerdeki golgesi

# ---- soldaki yakin kaya ----
rk = [(-6, 74), (10, 70), (20, 77), (30, 75), (39, 86), (44, 100), (54, 108), (56, 124), (66, 136), (69, 152), (80, 166), (84, 184), (98, 202), (108, 236), (-6, 236)]
m = c.poly(list(curve(rk[:-2]))+rk[-2:])
z = c.noise(17, 12)*32+c.noise(6, 7)*10+c.noise(2.2, 2.6)*3.2+c.noise(.8, 1.2)*.7
v = np.clip(c.light(z, L)*.62+.24, 0, 1)
c.mul(c.blur(c.poly([(50, 180), (84, 196), (92, 236), (0, 236)]), 5), .55)
c.fill(m, c.ramp(v, [(0, "#2c1a11"), (.35, "#6a4326"), (.62, "#a87341"), (.85, "#d9ab69"), (1, "#f5d99a")]))
c.mul(m*np.clip((c.Y-140)/130, 0, 1), .6)

# ---- el izi: soluk toprak boyasi ----
def hand(ox, oy, k, rot):
    a = np.radians(rot); T = lambda p: [(ox+(x*np.cos(a)-y*np.sin(a))*k, oy+(x*np.sin(a)+y*np.cos(a))*k)+tuple(w*k for w in q) for x, y, *q in p]
    h = c.poly(T([(-7, 1), (-7.5, -5), (-4, -8), (2, -8.4), (7, -6), (7.4, 0), (5.6, 7), (1, 9), (-4, 8)]), True)
    for x0, y0, x1, y1 in ((-6, -9.5, -9, -18), (-1.8, -10.8, -2.6, -22), (2.6, -10.4, 4, -21), (6.6, -8, 10, -16)):
        h = np.maximum(h, c.stroke(T([(x0+(x1-x0)*t, y0+(y1-y0)*t, w) for t, w in ((-.15, 3.9), (.3, 3.3), (.65, 3.5), (1, 2.7))])))
    h = np.maximum(h, c.stroke(T([(-5, 5, 5), (-9.5, 2, 4), (-13, -2, 3.7), (-15.4, -6, 2.8)])))
    gap = np.maximum.reduce([c.stroke(T(q)) for q in ([(-6, 2, .5), (-1, -2, 1), (6, -3.6, .6)], [(-3, 6, .5), (1, 1.6, .9), (6.6, .4, .5)], [(-10.5, -6, .5), (-2, -8.8, .9), (9, -6, .5)])])
    return h*(1-.6*gap)
hd = hand(39, 196, 1.45, 8); c.fill(c.blur(hd, .25)*np.clip(1.5*c.noise(1.3)+.16, .3, 1), "#efd29a", .85)

# ---- yuz: tek islev, kendi icinde kendini cagirir ----
SKIN = [(0, "#1d100b"), (.2, "#442719"), (.42, "#754729"), (.62, "#a06a3f"), (.8, "#c4925c"), (1, "#e6c48c")]
HOLES = [(-.305, -.20, .245, .275), (.305, -.20, .245, .275), (0, .56, .225, .25)]
kr = lambda t: 1-2.2*(1-abs(np.sin(t/2)))**3   # yumusak et, dar kirisik
g = lambda x, y, cx, cy, rx, ry, a=0: np.exp(-(((x-cx)*np.cos(a)+(y-cy)*np.sin(a))/rx)**2-((-(x-cx)*np.sin(a)+(y-cy)*np.cos(a))/ry)**2)
PROF = [(-1, .0), (-.985, .16), (-.94, .31), (-.85, .455), (-.72, .56), (-.55, .625), (-.38, .635), (-.22, .61), (-.08, .595), (.06, .605), (.18, .555), (.32, .435), (.46, .395), (.62, .385), (.8, .32), (.9, .235), (.965, .13), (1, 0)]
TY = np.linspace(-1, 1, 801); TW = np.interp(TY, *zip(*PROF)); TW = np.where(abs(TY) > .93, TW, gaussian_filter(TW, 14))
def face(k, depth, yaw, rot, seed=0):
    """k: yarim yukseklik (tuval noktasi), yaw: saga sola donus, rot: yana egilme. Doner: renk, ortu."""
    n = int(k*1.12); Yy, Xx = np.mgrid[-n:n+1, -n:n+1]/k; co, si = np.cos(rot), np.sin(rot)
    sx, y = Xx*co+Yy*si, -Xx*si+Yy*co; w = np.interp(y, TY, TW)*(abs(y) < 1)
    cov = np.clip((w-abs(sx))*k*.8+.5, 0, 1)*(abs(y) < 1); qs = np.clip(sx/np.maximum(w, .02), -1, 1); q = abs(qs)
    th = np.arcsin(qs*.985)-yaw; x = np.sin(np.clip(th, -1.5, 1.5))*np.maximum(w, .02)   # yuz cizgileri donen basa sarilir
    z = .50*np.sqrt(np.clip(1-q**2.3, 0, 1))*np.sqrt(np.clip(1-np.clip((-y-.45)/.56, 0, 1)**2, 0, 1))*np.sqrt(np.clip(1-.8*np.clip((y-.7)/.32, 0, 1)**2, 0, 1))
    ax = abs(x)
    z += .10*g(ax, y, .30, -.50, .24, .055, .42)+.05*g(ax, y, .10, -.55, .07, .09)          # kederli kas kemeri
    z += .13*g(ax, y, .44, .15, .15, .075, -.45)-.10*g(ax, y, .36, .42, .085, .20, .12)     # elmacik, cokuk yanak
    z -= .05*g(ax, y, .56, -.52, .08, .16)
    z += .15*g(x, y, 0, -.12, .055, .22)+.21*g(x, y, 0, .12, .07, .085)+.075*g(ax, y, .09, .16, .042, .045)-.05*g(x, y, 0, .29, .12, .035)
    z += .07*g(x, y, 0, .89, .13, .07)
    mr = np.hypot(x/.225, (y-.56)/.25); er = np.hypot((ax-.305)/.245, (y+.20)/.275)
    z += .055*np.exp(-((mr-1.10)/.13)**2)+.045*np.exp(-((er-1.08)/.11)**2)
    if depth <= 1:  # kirisiklar
        s = seed; amp = .0125 if depth == 0 else .016; f = 1 if depth == 0 else .62
        wob = .02*np.sin(x*9+s)+.012*np.sin(x*21+1+s)
        fh = np.clip((-.50-y)/.1, 0, 1)*np.clip((y+.97)/.15, 0, 1)*(1-q**4)
        z += amp*1.0*kr((y+wob+.20*ax-.12*np.exp(-(x/.12)**2))*82*f)*fh
        an = np.arctan2(y+.20, ax-.305); z += amp*.9*kr(er*24*f+.6*np.sin(an*5+s))*np.exp(-((er-1.42)/.24)**2)*(ax > .10)
        am = np.arctan2(y-.56, x); z += amp*.75*kr(am*34*f+.9*np.sin(mr*4))*np.exp(-((mr-1.36)/.27)**2)
        z += amp*.9*kr((ax-.25*y+.02*np.sin(y*13+s))*105*f)*g(ax, y, .42, .38, .13, .26)
        fold = ax-(.105+.27*np.clip((y-.14)/.46, 0, 1)**.75); z -= .03*np.exp(-(fold/.022)**2)*np.clip((y-.13)/.06, 0, 1)*np.clip((.74-y)/.12, 0, 1)
        z -= .026*np.exp(-((ax-.045)/.014)**2)*np.clip((-.42-y)/.05, 0, 1)*np.clip((y+.66)/.08, 0, 1)
    z = gaussian_filter(z, .6)
    gy, gx = np.gradient(z*k*(.84 if depth == 0 else .95 if depth == 1 else 1.25)); nn = np.stack([-gx, -gy, np.ones_like(z)], -1); nn /= np.linalg.norm(nn, axis=-1, keepdims=True)
    li = np.clip((nn@L)*.80+.19, 0, 1); li = np.clip(li+np.clip((z-gaussian_filter(z, k*.10))*2.6, -.22, .1), 0, 1)
    col = np.stack([np.interp(li, [p for p, _ in SKIN], [rgb(h)[i] for _, h in SKIN]) for i in range(3)], -1)
    for s1 in (-1, 1): col *= 1-(.92*np.clip(1.4-np.hypot((x-s1*.052)/.032, (y-.212)/.024), 0, 1))[..., None]
    # oyuklar: koyu cukur, icinde bir sonraki yuz
    for i, (cx, cy, rx, ry) in enumerate(HOLES):
        a = np.arctan2(y-cy, x-cx); r = np.hypot((x-cx)/rx, (y-cy)/ry)*(1+.02*np.sin(a*3+i)); hole = np.clip((1-r)*rx*k*.8+.5, 0, 1)*(abs(th) < 1.5)
        deep = np.clip(.5+.55*((x-cx)/rx*-.62+(y-cy)/ry*.52), 0, 1)[..., None]; pit = rgb("#140a07")*(1-deep)+rgb("#5a3219")*deep
        col = col*(1-hole[..., None])+pit*hole[..., None]
        if depth < 2:
            wc = np.interp(cy, TY, TW); px = np.sin(np.arcsin(cx/wc)+yaw)*wc-.035*(i == 1); X1, Y1 = px*co-cy*si, px*si+cy*co
            kk = ry*k*.98; fc, fa = face(kk, depth+1, yaw*.6, rot, seed+i+1); m2 = fa.shape[0]//2; X0, Y0 = n+int(X1*k)-m2, n+int((Y1+.012)*k)-m2
            sl = (slice(Y0, Y0+2*m2+1), slice(X0, X0+2*m2+1)); u = np.mgrid[-m2:m2+1, -m2:m2+1]/kk
            sh = np.clip(1.06-.42*np.clip((u[1]*.62-u[0]*.5)-.05, 0, 1), .5, 1)[..., None]
            al = (fa*hole[sl])[..., None]; col[sl] = col[sl]*(1-al)+fc*sh*al
    return col, cov
fc, fa = face(K*SS, 0, YAW, ROT); n = fa.shape[0]//2; y0, x0 = FY*SS-n, FX*SS-n
def paste(a):
    o = np.zeros((c.H, c.W)+a.shape[2:]); ys, xs = max(y0, 0), max(x0, 0); part = a[ys-y0:c.H-y0, xs-x0:c.W-x0]; o[ys:ys+part.shape[0], xs:xs+part.shape[1]] = part; return o
fs, fcol = paste(fa), paste(fc)

# ---- yilanlar: govde kesiti yuvarlak, sirtta desen ----
SN = [rgb(h) for h in ("#241509", "#7b5a2c", "#d8b56a", "#fdeeb8")]
def snake(pts, wd, seed=0, sh=True, tuck=0):
    p = curve(pts, False, 26); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; N = int(d[-1]/.42); t = np.linspace(0, d[-1], N)
    p = np.stack([np.interp(t, d, p[:, i]) for i in (0, 1)], -1); tg = np.gradient(p, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); no = np.stack([-tg[:, 1], tg[:, 0]], -1)
    s = t/d[-1]; r = wd/2*np.clip(.16+1.5*s, 0, 1)*(1-.25*np.clip((s-.88)/.12, 0, 1))
    if sh:
        body = c.stroke([(a[0], a[1], b*2) for a, b in zip(p[::4], r[::4])], smooth=False); c.mul(c.blur(c.shift(body, -1.6, 2.4), .9)*fs, .30)
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im); M = 9; e = np.linspace(-1, 1, M+1)
    for i in range(N-1):
        for j in range(M):
            u = (e[j]+e[j+1])/2; l = np.clip(np.array([*(no[i]*u), np.sqrt(1-u*u)])@L*.8+.2, 0, 1); pat = (np.sin(t[i]*1.55+seed) > .15) and abs(u+.1) < .62
            q = np.array([np.interp(l, [0, .4, .8, 1], [a[k] for a in SN]) for k in range(3)])*(.50 if pat else 1)
            a, b = p[i]*SS, p[i+1]*SS; f1, f2 = no[i]*r[i]*SS, no[i+1]*r[i+1]*SS
            dr.polygon([tuple(a+f1*e[j]), tuple(a+f1*e[j+1]), tuple(b+f2*e[j+1]), tuple(b+f2*e[j])], fill=tuple(int(v) for v in np.clip(q, 0, 1)*255))
    c.px = np.asarray(im, float)/255
    if tuck: c.fill(fs*c.ellipse(*pts[0], tuck, tuck), fcol)   # kuyruk basin arkasindan gelir
    # bas: acik cene, goz
    o, f, sd = p[-1], tg[-1], no[-1]; sd = sd if sd[1] > 0 else -sd; k = wd/4.4; P = lambda a, b: tuple(o+f*a*k+sd*b*k)
    c.fill(c.poly([P(2, -1), P(7.4, -2.6), P(5, 1), P(6.4, 3.4), P(1, 1)]), "#3a120d")
    TO = [(0, "#2c1a0c"), (.45, "#86632f"), (.75, "#d9b66c"), (1, "#fff0bd")]
    c.solid(c.poly([P(-1.6, 1.2), P(1.6, 1.0), P(4.4, 2.6), P(7, 4.4), P(6.2, 5), P(3, 4.1), P(-.4, 2.6)], True), TO, L, 1.4)
    c.solid(c.poly([P(-2.2, -1.6), P(.8, -3.3), P(4, -3.7), P(7.6, -3.7), P(8.6, -2.6), P(6, -1.5), P(3, .2), P(-1, 1.4)], True), TO, L, 2)
    c.fill(c.stroke([P(7.4, -2.6), P(7.3, -.8)], .5, False), "#fff6d8"); c.fill(c.ellipse(*P(3.2, -2.5), .72*k, .66*k), "#120806")

# once arkadan cikanlar, sonra yuz, sonra yuzun onunden gecenler
BACK = [([(154, 40), (134, 34), (116, 42), (97, 34), (89, 18), (101, 8), (115, 14)], 5), ([(134, 88), (114, 84), (98, 92), (82, 84), (66, 90), (52, 80), (54, 66), (66, 62)], 4.6),
        ([(214, 32), (226, 18), (241, 24), (254, 14), (270, 15)], 4.2), ([(226, 74), (244, 66), (258, 74), (272, 68), (279, 52), (270, 40), (257, 43), (252, 54)], 5),
        ([(222, 104), (238, 104), (247, 114), (260, 112), (272, 118)], 4.2), ([(142, 124), (126, 118), (112, 126), (98, 120), (90, 126)], 4.2), ([(186, 26), (190, 10), (178, 6), (168, 9)], 3.6)]
for i, (p, w) in enumerate(BACK): snake(p, w, i*1.7, False)
c.fill(fs, fcol)
FRONT = [([(200, 158), (220, 152), (240, 158), (254, 148), (248, 134), (232, 133), (220, 142), (206, 150)], 4.8, 15), ([(150, 62), (128, 64), (116, 54), (122, 38), (136, 27), (152, 25), (166, 31)], 5, 14),
         ([(156, 154), (138, 158), (124, 168), (112, 160), (118, 146), (132, 142), (143, 136)], 4.4, 13)]
for i, (p, w, t) in enumerate(FRONT): snake(p, w, i*2.1+.6, True, t)
c.mul(np.clip((c.Y-200)/50, 0, 1), .6)
c.save("war")
