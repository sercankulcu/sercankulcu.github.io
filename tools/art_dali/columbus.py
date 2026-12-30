"""The Discovery of America by Christopher Columbus (1958-59) uzerine: akli genc karaya cikar, Gala sancagi, gemi, mizrakli gencler, kesis, piskopos, deniz kestanesi."""
import numpy as np
from kit import Canvas, SS, curve
from figure import Fig, V, folds, unit
W, HH = 222, 288
c = Canvas(W, HH, seed=17); L = np.array([-.52, -.58, .62]); one = np.ones_like(c.X); rng = np.random.default_rng(8)
def cast(m, dx, dy, r, k, on=1.): c.mul(c.blur(c.shift(m, dx, dy), r)*k*on, .15)
def soft(m, st, r, bump=None, alpha=1.): c.solid(m, st, L, r, bump=bump, alpha=alpha)
# ---- gumus mavi gok, asagida fark edilmeden denize doner ----
a = np.arctan2(c.Y-40, c.X-44); d = np.hypot((c.X-44)/1.25, c.Y-40); n = c.noise(4, 13); n2 = c.noise(10, 30); n3 = c.noise(1.1, 7)
c.fill(one, c.ramp(np.clip(c.Y/240+(n2-.5)*.5, 0, 1), [(0, "#6d7f8d"), (.25, "#93a9b8"), (.5, "#b9cfd8"), (.75, "#86b2cc"), (1, "#5f96b8")]))
c.fill(np.clip((n-.5)*3.6, 0, 1), "#eef3f0", .75); c.fill(np.clip((.42-n)*4, 0, 1), "#546c80", .45); c.fill(np.clip((n3-.6)*4, 0, 1), "#f4f4ec", .4)
c.fill(np.clip((n2-.56)*5, 0, 1)*np.clip((46-c.Y)/30, 0, 1)*np.clip((c.X-90)/50, .25, 1), "#8a6248", .55)
sw = np.exp(-((d-24)/9)**2)*(.7+.3*np.sin(a*3+d*.35)); c.fill(np.clip(sw, 0, 1), "#dff1f4", .85); c.fill(np.exp(-(d/13)**2), "#a9cfde", .35)
sea = np.clip((c.Y-186)/10, 0, 1); c.fill(sea*np.clip((c.noise(.7, 11)-.52)*5, 0, 1), "#f6faf5", .5); c.fill(sea*np.clip((c.noise(.8, 9)-.56)*5, 0, 1), "#4a83a5", .4)
# ---- gemi: pruvadan, iki dort kose yelken ----
sx, wy = 50, 224; WO = [(0, "#0d0705"), (.4, "#321d11"), (.7, "#6d452a"), (.9, "#ab7a4c"), (1, "#e6bf88")]; SA = [(0, "#5a4634"), (.35, "#a08464"), (.62, "#d3bb95"), (.86, "#f1e4c8"), (1, "#fffaf0")]
c.fill(np.maximum(c.stroke([(sx, wy-20, 2.2), (sx, 74, 1.2)], smooth=False), c.stroke([(sx, 78), (sx+7, 80), (sx+13, 78)], .4)), "#38241a"); c.fill(c.poly([(sx, 75), (sx+13, 76.4), (sx+12, 82), (sx, 81)]), "#b9854c")
c.fill(np.maximum.reduce([c.stroke(p, .55, False) for p in ([(sx, 78), (sx-27, 126)], [(sx, 78), (sx+27, 126)], [(sx-32, 176), (sx-15, 200)], [(sx+32, 176), (sx+15, 200)], [(sx-22, 118), (sx-34, 130)], [(sx+22, 118), (sx+34, 130)])]), "#4a3426", .9)
for y0, y1, w0, w1, r in ((86, 121, 17, 23, 13), (127, 178, 31, 33, 20)):
    ym = (y0+y1)/2; m = c.poly(list(curve([(sx-w0, y0), (sx, y0+.8), (sx+w0, y0)]))+list(curve([(sx+w0, y0), (sx+w0*.5+w1*.5+1.6, ym), (sx+w1, y1)]))+list(curve([(sx+w1, y1), (sx, y1-4), (sx-w1, y1)]))+list(curve([(sx-w1, y1), (sx-w0*.5-w1*.5-1.6, ym), (sx-w0, y0)]))); cast(m, 2, 2, 2, .3)
    soft(m, SA, 7, c.bump(sx, ym+4, w0*.8, (y1-y0)*.5, 6)+np.sin((c.X-sx)*(.62-.004*(c.Y-y0)))*.3+c.noise(6, 3)*1.6); e = r*.36; b = r*.09
    cr = np.maximum(c.poly([(sx-e, ym-r), (sx, ym-r+1.4), (sx+e, ym-r), (sx+b, ym), (sx+e, ym+r), (sx, ym+r-1.4), (sx-e, ym+r), (sx-b, ym)]), c.poly([(sx-r*1.15, ym-e), (sx-r*1.15+1.4, ym), (sx-r*1.15, ym+e), (sx, ym+b), (sx+r*1.15, ym+e), (sx+r*1.15-1.4, ym), (sx+r*1.15, ym-e), (sx, ym-b)]))
    c.fill(cr*m, "#b8552a", .82); c.fill(c.blur(cr, .8)*m*(1-cr), "#e0a070", .5); c.fill(c.ellipse(sx, ym, 2.2, 2.2), "#ffd98a"); c.fill(c.stroke([(sx-w0-2, y0, 1.6), (sx+w0+2, y0, 1.6)], smooth=False), "#3a261a")
hu = c.poly(list(curve([(sx-16, 198), (sx-6, 191), (sx, 188), (sx+6, 191), (sx+16, 198)]))+list(curve([(sx+16, 198), (sx+17, 211), (sx+11, 222), (sx+3, 228)]))+list(curve([(sx-3, 228), (sx-11, 222), (sx-17, 211), (sx-16, 198)]))); cast(hu, 2, 2, 2, .4)
soft(hu, WO, 9, np.sin((c.Y+abs(c.X-sx)*.42)*1.35)*.42); c.fill(c.stroke([(sx, 187, 2.4), (sx, 229, 1.6)], smooth=False), "#1c100a", .9); c.fill(c.stroke([(sx-16, 198, 1.6), (sx-6, 191, 1.6), (sx, 188, 1.8), (sx+6, 191, 1.6), (sx+16, 198, 1.6)]), "#a87a4e"); c.fill(c.stroke([(sx-17, 208, 1.2), (sx, 204, 1.2), (sx+17, 208, 1.2)]), "#8e623c", .9)
soft(c.stroke([(sx, 191, 2.4), (sx+3, 180, 1.4)], smooth=False), WO, 1); c.fill(c.blur(c.ellipse(sx, 229, 20, 2.4), 1), "#2b4a5c", .7); c.fill(c.stroke([(sx-20, 228, .6), (sx-8, 229.6, 1.6), (sx+8, 229.6, 1.6), (sx+20, 228, .6)]), "#f7fbf6", .9)
# ---- uzakta mizrak ormani, sagda sancaklar ve ince haclar ----
fr = np.zeros_like(one)
for i in range(34): x = 166+i*1.75+rng.uniform(-.5, .5); y = 60+rng.uniform(-10, 12)+i*.3; fr = np.maximum(fr, c.stroke([(x, y), (x-1.5, y+rng.uniform(40, 70))], .5, False))
c.fill(fr, "#5c6f7c", .55)
def flag(x, y, w, h, kind, s, al=1.):
    X = lambda u, v: (x+u*w, y+v*h+u*h*.18+2*np.sin(u*5+s)*(.2+u)); t = np.linspace(0, 1, 16); m = c.poly([X(a, 0) for a in t]+[X(a, 1) for a in t[::-1]]); u = (c.X-x)/w; v = (c.Y-y-u*h*.18-2*np.sin(u*5+s)*(.2+u))/h; cast(m, 1.4, 2, 1, .4)
    sh = .88+.2*np.cos(u*5+s+.6)
    if kind == 0: col = np.where((np.floor(v*9) % 2 == 1)[..., None], np.array([.76, .15, .10]), np.array([.97, .74, .20]))
    else: col = np.array({1: (.93, .52, .22), 2: (.90, .66, .56), 3: (.78, .18, .10), 4: (.45, .68, .80)}[kind])*one[..., None]
    c.fill(m, np.clip(col*sh[..., None], 0, 1), al)
def pole(x0, y0, x1, y1, w=1.5, kind=""):
    m = c.stroke([(x0, y0, w), (x1, y1, w*.8)], smooth=False)
    if "+" in kind: q = 11*w/1.5; yy = y1+10; m = np.maximum(m, c.stroke([(x1-q, yy+.8), (x1+q, yy-.8)], w*.9, False))
    if "l" in kind: m = np.maximum(m, c.poly([(x1-1.7, y1+1), (x1, y1-9), (x1+1.7, y1+1), (x1, y1+4)]))
    if "h" in kind: m = np.maximum.reduce([m, c.poly([(x1-1, y1+8), (x1, y1-9), (x1+1, y1+8)]), c.poly(list(curve([(x1, y1+5), (x1-4, y1+4), (x1-7, y1-.6)]))+list(curve([(x1-7, y1-.6), (x1-5.4, y1+6), (x1-7, y1+12.6)]))+list(curve([(x1-7, y1+12.6), (x1-4, y1+8.6), (x1, y1+8)]))), c.poly([(x1, y1+5), (x1+5.4, y1+6), (x1, y1+7.6)])])
    c.fill(c.shift(m, .5, .4), "#1d120c", .7); soft(m, [(0, "#2a180e"), (.6, "#86603c"), (1, "#f2d6a4")], w*.6); return m
flag(180, 92, 17, 11, 4, .2, .85); flag(197, 74, 16, 11, 2, 1.1, .85)
for x, y in ((186, 34), (204, 48)): c.fill(np.maximum(c.stroke([(x-9, y-3), (x+9, y+3)], 1, False), c.stroke([(x+3, y+5), (x+7, y-1)], 1, False)), "#4a3a30", .85)
# ---- kahverengi kiyi ----
shp = [(-4, 246), (22, 243), (48, 246), (80, 241), (110, 243), (150, 238), (186, 241), (226, 237)]; sh = c.poly(list(curve(shp))+[(228, 290), (-4, 290)])
c.fill(sh, c.ramp(np.clip((c.Y-238)/50+(c.noise(2, 9)-.5)*.35, 0, 1), [(0, "#b98a54"), (.25, "#8f6136"), (.6, "#5c391f"), (1, "#2c1a10")])); c.px *= 1+((c.noise(.6, 4)-.5)*.3*sh)[..., None]
for dy, al, w in ((-1, .95, 1.8), (2.4, .45, 1.1)): c.fill(c.stroke([(x, y+dy+.7*np.sin(x*.21+dy), w) for x, y in shp]), "#fbfdf6", al)
SK = [(0, "#2b130b"), (.3, "#7a452c"), (.55, "#c08059"), (.78, "#eebd90"), (.93, "#ffe3c0"), (1, "#fff6e4")]; HR = [(0, "#070403"), (.55, "#2c1810"), (.85, "#6b432a"), (1, "#b07c50")]
WT = [(0, "#39404a"), (.3, "#7f8790"), (.55, "#bcc1c0"), (.78, "#e9e8df"), (.92, "#fdfcf6"), (1, "#ffffff")]
def fig(step=2):
    f = Fig(c, L, step); f.mat("ten", SK); f.mat("yuz", SK, None, .6); f.mat("sac", HR, lambda p: np.sin(p@np.array([1.6, 1.3, .7])*1.4)*.18); f.mat("bez", WT, lambda p: folds(p, 9, 1.3, (.25, 1, .1), 4), 1.25); f.mat("bez2", WT, lambda p: folds(p, 9, 1.4, (.62, .78, 0), 4), 1.22); return f
def grip(f, x, y, z, h, side):
    """Diregi saran yumruk."""
    u = h/150*1.1
    for i in range(4): q = V(x, y+(i-1.5)*1.75*u, z); f.bone(q+V(-side*2.4*u, 0, .4*u), q+V(-side*.4*u, 0, 2.2*u), [1.15*u, 1.15*u], "ten"); f.bone(q+V(-side*.4*u, 0, 2.2*u), q+V(side*1.8*u, 0, 1.3*u), [1.15*u, .95*u], "ten")
    f.ball((x-side*1.4*u, y, z-1.2*u), (2.8*u, 3.8*u, 2.4*u), "ten")
# ---- suda yuruyen gencler: sirtlari bize donuk ----
def lad(x, y, h, px, lean, side):
    """y su cizgisi (bel); side diregi tutan kol."""
    f = fig(); f.k = 4*h/110; u = h/150; pv = V(x, y+2*u, 0); ax = unit((lean, -1, 0)); ch = pv+ax*38*u
    f.ball(pv, (12*u, 10*u, 8*u), "ten"); f.bone(pv+ax*6*u, ch, [9.4*u, 9*u, 11*u, 12.4*u], "ten", flat=((0, 0, 1), .72)); f.ball(ch, (15*u, 13*u, 8.6*u), "ten")
    for s in (-1, 1): f.ball(ch+V(s*7*u, -3*u, 6*u), (5.6*u, 7.6*u, 3.6*u), "ten", rot=s*18); f.bone(pv+V(s*2.4*u, -6*u, 7*u), ch+V(s*2.8*u, 2*u, 7.4*u), [2.6*u, 2.4*u], "ten")
    s1, s2 = ch+V(side*15*u, -9*u, 0), ch+V(-side*15*u, -9*u, 0); f.bone(ch+ax*11*u, s1, [5*u, 5*u], "ten"); f.bone(ch+ax*11*u, s2, [5*u, 5*u], "ten")
    nk = f.bone(ch+ax*10*u, ch+ax*22*u+V(side*2*u, 0, -1), [5*u, 4.6*u], "ten"); hd = nk+V(side*2*u, -8*u, -1); P = f.head(hd, (side*.75, .05, -.62), (0, -1, 0), h, "ten"); f.hair(P, "sac", rng, 80)
    f.group(3); hy = s1[1]-13*u; t = V(px-side*2, hy, -2)-s1; dd = np.linalg.norm(t); a_, b_ = h*.178*1.05, h*.155*1.05; dd = min(dd, a_+b_-.5); tt = unit(t); k = (a_**2-b_**2+dd**2)/(2*dd); up = np.cross(tt, (0, 0, side)); up = up if up[1] > 0 else -up; el = s1+tt*k+up*np.sqrt(max(a_**2-k**2, 0)); wr = s1+tt*dd
    f.ball(s1, 5.4*u, "ten"); f.bone(s1, el, [4.8*u, 4.9*u, 4.6*u, 3.7*u], "ten"); f.bone(el, wr, [3.7*u, 4.2*u, 3.4*u, 2.4*u], "ten"); f.group(1); grip(f, px, wr[1]-3*u, -1, h, side)
    f.group(3); f.arm(s2, (-side*.62, .85, .1), (side*.66, .62, -.35), h, "ten"); f.group(2); f.bone(pv+V(-12*u, -2*u, 2), pv+V(12*u, 1*u, 2), [5*u, 5.6*u, 5*u], "bez2"); f.ball(pv+V(0, 6*u, 0), (13*u, 9*u, 8.6*u), "bez2"); f.draw(hard=1.15)
    c.fill(c.blur(c.poly([(x-17*u, y+9*u), (x+17*u, y+9*u), (x+20*u, y+20*u), (x-20*u, y+20*u)], True), 1.5*u), "#9cc3d5", .8); c.fill(c.stroke([(x-20*u, y+10*u, .6), (x, y+11.6*u, 1.8), (x+20*u, y+10*u, .6)]), "#ffffff", .9)
pole(181, 212, 179, 66, 1.2, "l"); flag(178.6, 74, 18, 14, 1, 1.4); lad(171, 196, 64, 180, -.05, 1)
pole(196, 218, 193, 52, 1.4, "h"); flag(173, 118, 20, 15, 3, .6); flag(193.4, 100, 24, 19, 0, .3)
pole(214, 252, 212, 12, 2, "+"); lad(191, 216, 104, 213, -.05, 1)
# ---- Gala sancagi ----
BX = 134; TOP = 20; BL = [(0, "#0b2036"), (.3, "#17527c"), (.55, "#2f86b4"), (.8, "#7fc0da"), (1, "#eaf7f8")]
def tail(p, r=5):
    m = c.poly(p, True); cast(m, 2, 3, 2, .45); soft(m, BL, r, np.sin((c.X*.9-c.Y*.24)*.75+np.sin(c.Y*.07)*2)*.9+c.noise(6, 3)*2); return m
tail([(140, 130), (164, 128), (167, 154), (158, 182), (150, 200), (153, 216), (164, 230), (180, 240), (197, 246), (180, 250), (158, 247), (141, 237), (131, 220), (130, 200), (136, 180), (140, 160)], 7)
bn = c.poly(list(curve([(95, TOP), (134, TOP+1.4), (171, TOP-1)]))+list(curve([(171, TOP-1), (169, 52), (172, 92), (166, 138)]))+list(curve([(166, 138), (150, 144), (134, 139), (118, 145), (99, 138)]))+list(curve([(99, 138), (97, 102), (100, 62), (95, TOP)]))); cast(bn, 4, 5, 3, .5)
c.fill(bn, c.ramp(np.clip((c.Y-TOP)/124+(c.noise(6, 14)-.5)*.6, 0, 1), [(0, "#0f4a78"), (.4, "#2a7fae"), (.75, "#6aa8c4"), (1, "#a9c3cc")])); c.px *= 1+((np.sin(c.X*.23+.4*np.sin(c.Y*.05))*.13+(c.noise(3, 12)-.5)*.2)*bn)[..., None]
GX, GY = 131, 44; r = np.hypot(c.X-GX, c.Y-GY); c.fill(np.exp(-(r/17)**4)*bn, "#e9f1ee", .8); c.fill(np.exp(-((r-13.4)/2.4)**2)*bn, "#f3b94c", .85)
f = fig(); f.mat("cuppe", WT, lambda p: folds(p, 9, .9, (.1, 1, 0), 5), 1.3); f.mat("kol", WT, lambda p: folds(p, 9, 1.5, (-.5, .8, 0), 4), 1.25); h = 112; u = h/150; f.k = 4
ch = V(131, 74, 0); f.bone(ch+V(0, -6, 0), V(130, 124, -2), [9, 11, 11.5, 13, 14], "cuppe", flat=((0, 0, 1), .75))
f.ball((131, 154, 0), (60, 30, 60), "cuppe", rot=5, cut=True); f.group(3.4)
for x0, x1, y1 in ((-9, -18, 135), (-6, -12.5, 131), (-2.6, -7, 134), (0, -1, 129), (3, 4, 132), (6, 9, 127), (9.4, 14, 130)): f.bone(ch+V(x0, 8, 5), V(131+x1, y1, 6), [2.4, 3.4, 4.4, 5, 2.4], "cuppe", bow=(x1*.12, 0, 4))
f.bone(ch+V(-3, -8, 0), ch+V(-15, -3, 2), [6, 7], "cuppe"); f.bone(ch+V(3, -8, 0), ch+V(15, -3, 2), [6, 7], "cuppe")
f.group(4); f.bone(ch+V(-15, -3, 3), ch+V(-19, 14, 5), [7, 8, 7], "kol"); f.bone(ch+V(-19, 14, 5), ch+V(-5, 2, 13), [7, 6, 4.4], "kol"); f.bone(ch+V(-18, 14, 2), ch+V(-17, 40, 0), [5.6, 5.4, 4, 1.6], "kol", flat=((0, 0, 1), .7))
f.group(4); f.bone(ch+V(15, -3, 3), ch+V(18, 15, 5), [7, 8, 7], "kol"); f.bone(ch+V(18, 15, 5), ch+V(4, 3, 13), [7, 6, 4.4], "kol"); f.bone(ch+V(17, 15, 2), ch+V(17.6, 32, 0), [5.6, 5, 3.4, 1.4], "kol", flat=((0, 0, 1), .7))
f.group(2); f.bone(ch+V(0, -9, 1), ch+V(0, -21, 1), [4, 3.7], "ten"); P = f.head(ch+V(-.4, -29.6, 2), (-.30, -.08, .95), (.12, -1, -.1), h*1.02, "yuz", ears=False)
f.group(1.4); hu_ = u*1.1
for s in (-1, 1):
    k0 = ch+V(s*2.2, 1.6, 15); f.ball(k0, (2.3, 3.4, 2.2), "ten", rot=s*24)
    for i in range(4): f.bone(k0+V(-s*.4, -2.4+i*1.5, 1.8), k0+V(-s*3.4, -6.4+i*1.6, 2.1-.3*i*(s > 0)), [.95, .8], "ten")
f.hair(P, "sac", rng, 60, 1.7, low=-6); q = P[0]
for s in (-1, 1): f.bone(q(-2.4, 3, s*6.2), q(-5, -8.6, s*5.4), [2.8, 3.2, 2.2], "sac")
G = f.draw(hard=1.15); f.eyes(P); 
yard = c.stroke([(92, TOP+.4), (174, TOP-2)], 1.9, False); cast(yard, .6, 1.6, .5, .6); soft(yard, [(0, "#2a180e"), (.6, "#8b6239"), (1, "#f2d6a4")], 1); c.fill(np.maximum(c.stroke([(92.5, TOP), (BX+3, 6)], .6, False), c.stroke([(173.5, TOP-2), (BX+3, 6)], .6, False)), "#4a3426")
# ---- piskopos: solda, yari saydam ----
f = fig(); f.mat("kap", [(0, "#5e5033"), (.45, "#b79a5e"), (.75, "#eedba6"), (1, "#fffbe6")], lambda p: folds(p, 8, 1.2, (0, 1, 0), 6)); h = 92; bx, by = 16, 254; keep = c.px.copy()
f.bone((bx, by-60, 0), (bx, by-6, 0), [7, 11, 13, 15, 17], "kap", flat=((0, 0, 1), .6)); P = f.head((bx+.6, by-74, 2), (.5, .1, .86), (0, -1, 0), h, "ten", ears=False)
f.group(1.5); f.ball(P[0](5, -10), (3, 4.4, 2.6), "bez"); f.group(1); f.bone(P[0](0, 7), P[0](0, 20), [4.8, 4.6, 3.4, .8], "bez", flat=((0, 0, 1), .8)); f.group(2); f.bone((bx+8, by-54, 4), (bx+11, by-41, 9), [4.4, 4.6], "kap"); f.bone((bx+11, by-41, 9), (bx+14, by-49, 10), [4.2, 3.4], "kap"); f.group(1); grip(f, bx+16, by-51, 10, h, 1)
M = f.draw(shadow=False); f.eyes(P); z = P[0]; c.fill(np.maximum(c.stroke([(*z(6, 8.6, -5)[:2], 1.3), (*z(7.5, 8.2)[:2], 1.3), (*z(5, 8.6, 5)[:2], 1.3)]), c.stroke([(*z(7, 8.2)[:2], 1.2), (*z(1, 24)[:2], 1)], smooth=False))*M, "#c8912f", .9); c.fill(c.stroke([(bx+1, by-58, 3), (bx+2, by-6, 4)], smooth=False)*M, "#a4442c", .7)
cz = np.maximum(c.stroke([(bx+16, by-1, 1.4), (bx+16, by-78, 1.4)], smooth=False), c.stroke([(bx+16+(1-np.cos(t))*4*(1-t/11), by-78-np.sin(t)*4.6*(1-t/14), 1.5) for t in np.linspace(0, 6.5, 20)])); soft(cz, [(0, "#4a3010"), (.5, "#c49236"), (1, "#fff0b0")], .8); c.px = keep*.36+c.px*.64
# ---- Kolomb: ince bir genc, karaya ilk adim ----
SX = 137; c.fill(c.blur(c.poly([(84, 252), (112, 250), (136, 252), (190, 262), (150, 264), (100, 260)], True), 1.6)*sh, "#1c0f08", .65); c.fill(c.blur(c.stroke([(SX, 262, 2), (200, 284, 1.6)], smooth=False), .5)*sh, "#1c0f08", .6)
st = c.stroke([(SX, 262, 2.2), (SX, 2, 1.7)], smooth=False)*(1-G*(c.Y > TOP)*(c.Y < 144))*np.where((c.Y > TOP-1) & (c.Y < 141), 0, 1); cast(st, 1, 1, .5, .6); soft(st, [(0, "#2a180e"), (.55, "#8b6239"), (1, "#f6dcac")], 1.1)
h = 128; u = h/150; f = fig(); f.k = 4.5; pv = V(109, 187, 0); ax = unit((-.10, -1, .04)); ch = pv+ax*35; sd = unit((1, -.06, -.25))
f.ball(pv, (11*u, 10*u, 8*u), "ten"); f.bone(pv+ax*5, ch, [9.2*u, 8.8*u, 11*u, 12*u], "ten", flat=((0, 0, 1), .72)); f.ball(ch, (14.6*u, 13*u, 8.6*u), "ten", rot=-5)
for s in (-1, 1): f.ball(ch+sd*s*6.4*u+ax*4*u+V(0, 0, 5.4*u), (6.8*u, 4.8*u, 3.6*u), "ten", rot=-5+s*8)
s1, s2 = ch-sd*14.6*u+ax*8.6*u, ch+sd*14.6*u+ax*8.6*u; f.bone(ch+ax*10*u, s1, [5*u, 5*u], "ten"); f.bone(ch+ax*10*u, s2, [5*u, 5*u], "ten")
nk = f.bone(ch+ax*9*u, ch+ax*22*u+V(-1.4, 0, 2), [5*u, 4.5*u], "ten"); P = f.head(nk+V(-1.4, -7.2*u, 2), (-.62, .18, .76), (-.06, -1, 0), h*.98, "yuz"); f.hair(P, "sac", rng, 150, 3.6)
f.group(3); k1, a1 = f.leg(pv+V(-5.6*u, 5*u, 1), (-.52, .80, .38), (.02, 1, -.12), h, "ten", front=(-.5, -.1, .8), fat=1.04); f.group(2); f.foot(a1, (-.80, .12, .55), h, "ten", toes=True); f.bone(a1+V(0, -4, 0), a1, [2.7, 2.6], "ten")
f.group(3); k2, a2 = f.leg(pv+V(5.6*u, 5*u, -1), (.16, 1, .04), (.34, .92, -.32), h, "ten", front=(-.3, 0, 1), fat=1.04); f.group(2); f.foot(a2, (-.55, .80, .45), h, "ten", up=(-.7, -.5, .3), toes=True); f.bone(a2+V(-1, -4, .8), a2, [2.7, 2.6], "ten")
# ortu: bir omuzdan carpraz iner, belde toplanir, uyluklari orter
f.group(4); f.bone(ch+V(5, 4, 0), pv+V(0, -5, 0), [9*u, 11*u, 10.6*u], "bez2", flat=((0, 0, 1), .9))
for k in range(5):
    f.bone(s2+V(-5+k*1.9, -2.6+k*.5, 4.4-k*.6), pv+V(-11.6+k*5, -7+k*.3, 5+k*.4-(k == 4)*3), [3.4, 3.8, 4, 3.4], "bez2", bow=(1.6-k*.6, 2.4-k*.4, 7.4-k*.6)); f.bone(s2+V(-5+k*1.9, -2.6+k*.5, 4), s2+V(-4+k*1.7, -2+k*.5, -5), [3.4, 3], "bez2", bow=(0, -2.6, 0))
f.group(4); f.ball(pv, (12.6*u, 9*u, 10*u), "bez")
for k in range(7): t = k/6-.5; f.bone(pv+V(t*17, -5, 4-abs(t)*7), pv+V(-3+t*40, 33-abs(t+.1)*5, 10-abs(t)*16), [2.6, 3.8, 4.6, 5], "bez", bow=(t*3-(k in (1, 2))*1.5, 0, 5.4+3*(k in (1, 2, 3))))
f.bone(pv+V(-5, 2, 3), pv+V(-15, 25, 12), [9*u, 11*u, 11.6*u], "bez"); f.bone(pv+V(4, 0, -2), pv+V(6, 28, -2), [9*u, 11*u, 12*u], "bez"); f.ball((94, 252, 6), (62, 39, 70), "bez", rot=-5, cut=True)
f.group(1.6); f.bone(pv+V(-12*u, -7*u, 4), pv+V(12.4*u, -9*u, 3), [3.4*u, 4.2*u, 3.4*u], "bez2", bow=(0, 1.4, 8))
# kollar: biri diregi tutar, oteki gemiden gelen halati
f.group(3.4); e2, w2 = f.arm(s2, (.50, .84, .30), (.30, -.72, .40), h, "ten"); f.group(1); grip(f, SX, w2[1]-3, w2[2], h, 1); f.bone(w2, V(SX-1.5, w2[1]-2.4, w2[2]-.6), [2.2, 2.6], "ten")
f.group(3.4); e1, w1 = f.arm(s1, (-.50, .84, .26), (-.86, -.12, .48), h, "ten", out=(0, 1, 0)); f.group(1); f.hand(w1, (-1, .05, .25), (0, 1, .3), h, "ten", curl=.75, side=1)
hx, hy = w1[0]-8*u, w1[1]+1; c.fill(c.stroke([(sx+4, 184, .8), (66, hy+9, .9), (hx, hy, 1)]), "#6d4d2f"); keep = c.px.copy(); CM = f.draw(hard=1.1); dr = c.px; c.px = keep; cast(CM, 2.6, 2, 2, .5, c.Y < 200); c.px = c.px*(1-CM[..., None])+dr*CM[..., None]; f.eyes(P)
c.fill(c.stroke([(hx+1, hy, 1), (hx+2.4, hy+9, 1), (hx-.4, hy+19, .8)]), "#7d5a38")
# ---- kesis: diz cokmus, basligi inik, elinde hac ----
KB = [(0, "#070404"), (.4, "#22140e"), (.7, "#4c3224"), (.9, "#87634a"), (1, "#c9a27c")]; c.fill(c.blur(c.poly([(20, 268), (52, 266), (96, 272), (60, 279), (24, 277)], True), 1.4), "#120906", .7)
f = fig(); f.mat("aba", KB, lambda p: folds(p, 11, 1.1, (.25, 1, 0), 5)); f.k = 4; kx, ky = 40, 271
f.bone((kx-4, ky-14, 0), (kx+4, ky-34, 0), [10, 9.6, 8.6], "aba", bow=(-3, 0, 0), flat=((0, 0, 1), .85)); f.bone((kx-12, ky-6, 0), (kx+10, ky-5, 4), [7, 9, 7.4], "aba"); f.bone((kx-13, ky-3, -2), (kx-19, ky-1, -2), [4.4, 2.6], "aba"); f.bone((kx+4, ky-14, 3), (kx+11, ky-4, 5), [7, 6], "aba")
hd = V(kx+10, ky-42, 1); P = f.head(hd, (.86, .42, .30), (.35, -.9, 0), 84, "ten", ears=False); f.group(2.4); f.ball(hd+V(-1.6, -1, 0), (7, 7.6, 7), "aba", rot=22); f.bone(hd+V(-3, -5, 0), hd+V(-8, 1, 0), [4.4, 3], "aba"); f.ball(hd+V(5.4, 2.4, 1.4), (5.6, 6, 5), "aba", cut=True)
f.group(3); f.bone((kx+5, ky-31, 6), (kx+8, ky-20, 8), [4.6, 4.8], "aba"); f.bone((kx+8, ky-20, 8), (kx+19, ky-25, 8), [4.6, 4.8, 4.2], "aba"); f.group(1); grip(f, kx+25, ky-27, 8, 88, 1); f.bone((kx+19, ky-25, 8), (kx+23.4, ky-26.6, 7.6), [1.9, 2], "ten")
X0 = kx+25; cr = np.maximum(c.stroke([(X0-.6, ky-18), (X0+.6, ky-54)], 1.9, False), c.stroke([(X0-7.4, ky-47.4), (X0+8.4, ky-46.6)], 1.8, False)); cast(cr, 1, 1.4, .5, .5); soft(cr, [(0, "#1c0e07"), (.6, "#6b4022"), (1, "#c88f58")], 1)
soft(np.maximum.reduce([c.stroke([(X0+.4, ky-45, 2.2), (X0+.2, ky-39, 1.6), (X0, ky-34, 1)]), c.stroke([(X0-5.8, ky-48, .9), (X0+.4, ky-45.4, 1.2), (X0+6.8, ky-47.4, .9)]), c.ellipse(X0+.2, ky-47.8, 1.1, 1.3)]), [(0, "#7a5230"), (.6, "#e6c48c"), (1, "#fff8dc")], .8); f.draw(hard=1.1)
# ---- deniz kestanesi, cevresinde ince halka ----
ux, uy = 166, 272; c.fill(c.blur(c.ellipse(ux+6, uy+6, 22, 6), 1.6), "#0f0705", .75); f = Fig(c, L); f.mat("k", [(0, "#0c0503"), (.4, "#40200f"), (.7, "#87502a"), (.9, "#cc9055"), (1, "#f8dca4")]); f.k = 1.2; f.ball((ux, uy, 0), (16, 11.6, 16), "k")
for j in range(6):
    t = .32+j*.27
    for i in range(20): p = i*np.pi/10+j*.16; q = V(np.cos(p)*np.sin(t)*16, -np.cos(t)*11.6, np.sin(p)*np.sin(t)*16); (f.ball(V(ux, uy, 0)+q, 1.35*np.sin(t)**.5, "k") if q[2] > -6 else None)
f.draw(); c.fill(c.ellipse(ux, uy-11, 3.4, 1.2), "#120804", .9)
for i in (0, 1): c.fill(np.clip(1-abs(np.hypot((c.X-ux)/(24+i*.1), (c.Y-uy+1+(c.X-ux)*.16)/7.4)-1)*7.4/.6, 0, 1)*((c.Y > uy-1-(c.X-ux)*.16) | (abs(c.X-ux) > 15.6)), "#fff0c4", .55)
# direk golgeleri
for x0, y0 in ((214, 250),): c.fill(c.blur(c.stroke([(x0, y0, 2), (x0+10, y0+30, 2)], smooth=False), .5)*sh, "#120906", .6)
c.save("columbus")
