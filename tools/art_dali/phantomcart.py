"""The Phantom Cart (1933, Figueres) uzerine: genis sari ova, ortulu araba, tekerlek yerine iki kazik, icindeki iki yolcu kasabanin iki kulesi."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 214, seed=5); H = 84; L = (.72, -.55, .5); V = 116.; GY = 144.  # H ufuk, V kacis noktasi, GY arka tekerlegin yeri
# gok: ustte soluk mavi, ufukta sicak krem; cok az ince bulut
wave = (c.noise(6, 70)-.5)*16
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave)/H, [(0, "#7fa6ae"), (.35, "#a9c1b4"), (.7, "#dcd9ad"), (1, "#f8e9b4")]))
st = c.noise(1.4, 40); c.fill(np.clip((st-.62)*3, 0, 1)*np.clip(1-c.Y/H, 0, 1), "#f6efcf", .5)
# ova: ufukta acik saman sarisi, onde koyu altin
d = np.clip((c.Y-H)/(214-H), 0, 1); far = c.Y > H
c.vgrad(H, 214, [(0, "#f6dc8e"), (.10, "#f1cd6c"), (.4, "#e3b047"), (.75, "#c98b2f"), (1, "#a0651f")])
g = (c.noise(.5, 3)-.5)*.10*(.4+d)+(c.noise(1.3, 9)-.5)*.13*d+(c.noise(5, 45)-.5)*.20
c.px *= 1+(g*far)[..., None]
c.px *= 1+(.07*np.exp(-((c.X-215)/90)**2)*far*(1-d))[..., None]

# --- kasaba ---
def boxes(items, haze):
    """(x0, x1, tepe, catili mi, ton): isik sagdan gelir, sol yuz golgede."""
    lit, shd, roof, win, rsh = [], [], [], [], []
    for x0, x1, y, r, b in items:
        m = x0+(x1-x0)*.36; lit.append([(m, y), (x1, y), (x1, H+b), (m, H+b)]); shd.append([(x0, y), (m, y), (m, H+b), (x0, H+b)])
        if r: roof.append([(x0-.5, y+.2), (x0+(x1-x0)*.25, y-r), (x1-(x1-x0)*.15, y-r), (x1+.5, y+.2)])
        for k in range(int((x1-x0)/3.4)):
            wx = m+1.1+k*2.7
            if wx < x1-1: win.append([(wx, y+2), (wx+.9, y+2), (wx+.9, y+3.7), (wx, y+3.7)])
    dr = lambda ps: c._draw(lambda D: [D.polygon([(p[0]*SS, p[1]*SS) for p in q], fill=255) for q in ps])
    ml, ms, mr, mw = dr(lit), dr(shd), dr(roof), dr(win)
    c.fill(ml, "#f7e6b8"); c.fill(ms, "#b98f5c"); c.fill(mr, "#c57f45"); c.fill(mw, "#8a6238", .8)
    c.fill(np.maximum.reduce([ml, ms, mr]), "#f6dfa4", haze)
def tower(x, y, k, hat, haze, base=None):
    """Hem kule hem arkadan gorulen oturan insan: kubbe = bas, dam = omuz. hat: sacakli dam = sapka."""
    P = lambda q: [(x+a*k, y+b*k) for a, b in q]; b = (base-y)/k
    if not hat:
        sh = c.poly(list(curve(P([(-2.9, 10.4), (-4.2, 12.2), (-8.6, 13.7), (-11.4, 17.2), (-12.2, 23), (-12.4, 31)])))+P([(-12.4, b), (12.4, b)])+list(curve(P([(12.4, 31), (12.2, 23), (11.4, 17.2), (8.6, 13.7), (4.2, 12.2), (2.9, 10.4)]))))
        nk = c.poly(P([(-3.2, 6), (3.2, 6), (3.3, 13), (-3.3, 13)])); hd = np.maximum(c.ellipse(x, y+4.4*k, 5.3*k, 6.1*k), c.stroke(P([(0, -2.8), (0, 1)]), .9*k))
    else:
        sh = c.poly(list(curve(P([(-2.5, 10.8), (-3.8, 12.6), (-7.2, 14.2), (-9.4, 17.6), (-10.2, 23), (-10.4, 31)])))+P([(-10.4, b), (10.4, b)])+list(curve(P([(10.4, 31), (10.2, 23), (9.4, 17.6), (7.2, 14.2), (3.8, 12.6), (2.5, 10.8)]))))
        nk = c.poly(P([(-2.8, 5), (2.8, 5), (3, 13), (-3, 13)])); hd = np.maximum.reduce([c.poly(P([(-3.8, 4), (3.8, 4), (3.5, 9), (2, 10.8), (-2, 10.8), (-3.5, 9)])), c.poly(P([(-7, 4.7), (7, 4.7), (6.3, 3.2), (3.7, 2.6), (2.7, -1.6), (0, -3.4), (-2.7, -1.6), (-3.7, 2.6), (-6.3, 3.2)]))])
    st = [(0, "#7a5230"), (.45, "#a8773f"), (.75, "#d9ab66"), (1, "#f8e2a8")]
    al = np.maximum.reduce([sh, nk, hd]); c.solid(sh, st, L, 12*k, c.bump(x+1.5*k, y+22*k, 8*k, 16*k, 4*k)); c.solid(nk, st, L, 2.4*k); c.mul(nk*np.clip(1-(c.Y-y-9*k)/(4*k), 0, 1)*(c.Y > y+8*k), .85); c.solid(hd, st, L, 4*k)
    # kubbe ve dam: yumusak kiremit; omuzda sacak cizgisi, golgede iki pencere, belde kapi
    c.fill(hd*np.clip((y+3.6*k-c.Y)*2, 0, 1), "#a55f35", .45); c.fill(sh*np.clip((y+16.4*k-c.Y)*1.5, 0, 1), "#a55f35", .38)
    if hat: c.fill(c.poly(P([(-6.6, 4.8), (6.6, 4.8), (3.6, 6.3), (-3.6, 6.3)]))*al, "#5d3a22", .5)
    w = np.maximum.reduce([c.poly(P([(a-.75, t), (a+.75, t), (a+.75, t+u), (a-.75, t+u)])) for a, t, u in [(0, 9.6 if hat else 9, 2.6), (0, 18.5, 3.4), (0, 25.5, 3.4)]])
    # payanda = kol: govdenin iki yaninda dusey golge cizgisi
    ar = np.maximum(c.stroke(P([(-7.6, 20), (-7.9, 26), (-7.4, b)]), 1.1*k), c.stroke(P([(7.4, 20), (7.7, 26), (7.2, b)]), 1.1*k)); c.fill(c.blur(ar, .25)*sh, "#6a4526", .55)
    c.fill(w, "#5a3820", .72); c.fill(al, "#f4dba0", haze); return al
rg = np.random.default_rng(21); it = []; x = 26.
while x < 286:
    w = rg.uniform(5, 12); near = np.exp(-((x-172)/62)**2); it.append((x, x+w, H-rg.uniform(3, 5.5)-near*rg.uniform(3, 10), rg.uniform(1, 2.2)*(rg.random() < .7), .4)); x += w*rg.uniform(.75, 1.02)+(rg.uniform(0, 7) if near < .35 else 0)
boxes(it, .42)
tower(84, 64, .62, False, .45, H+.4); tower(262, 66.5, .56, True, .45, H+.4)
it = []; x = 60.
while x < 280:
    w = rg.uniform(5, 10); near = np.exp(-((x-172)/60)**2); it.append((x, x+w, H-rg.uniform(1.5, 3.4)-near*rg.uniform(1, 5), rg.uniform(.8, 1.6)*(rg.random() < .6), 1.1)); x += w*rg.uniform(.9, 1.3)+(rg.uniform(3, 16) if near < .4 else 0)
boxes(it, .22)
c.fill(np.exp(-((c.Y-H-1.6)/1.3)**2)*np.clip((c.X-15)/60, 0, 1), "#a87c3c", .25)
# iki yolcu / iki kule
tower(163, 50, 1.02, False, .06, 100); tower(188, 53.5, .98, True, .06, 100)
boxes([(150, 158, 88, 1.4, 10), (171.5, 180, 86, 1.5, 11), (197, 207, 88.5, 1.2, 10)], .1)
behind = c.px.copy()

# --- araba golgesi (gunes sagda) ---
CX, HW, TOP, FL = 190., 41., 21., 101.
def arch(n=72, grow=0., top=0.):
    th = np.linspace(0, np.pi, n); ex = .72
    ax = CX-(HW+grow)*np.sign(np.cos(th))*np.abs(np.cos(th))**ex; ay = 58-(58-TOP+top)*np.sin(th)**.86
    sag = np.sin(th*5)**2*.7*np.sin(th); return np.vstack([[CX-HW-grow, FL], np.c_[ax, ay+sag], [CX+HW+grow, FL]])
def at(p, s): p = np.asarray(p, float); return np.c_[V+(p[:, 0]-V)*s, H+(p[:, 1]-H)*s]
def shade(p, s, k=.74):
    q = at(p, s); gy = H+(GY-H)*s; h = gy-q[:, 1]; return np.c_[q[:, 0]-h*k, gy+h*.13]
A = arch(); F = .74; m = np.zeros_like(c.X)
for s in np.linspace(F, 1, 12): m = np.maximum(m, c.poly(shade(A, s)))
XW = [(CX-HW-9, .97), (CX+HW+9, .97)]; feet = []
for wx, s in XW:
    p = at([(wx, GY)], s)[0]; feet.append(p); m = np.maximum(m, c.stroke([(p[0], p[1], 4.6), (p[0]-60*.74, p[1]+60*.13, 5)], smooth=False))
m = np.maximum(m, c.stroke([(feet[0][0]-21, feet[0][1]+3.7), (feet[1][0]-21, feet[1][1]+3.7)], 2, False))
c.mul(c.blur(m, .9), .5); c.fill(c.blur(m, .9), "#7a3d2c", .22)

# --- yerdeki kucuk seyler: cakil ve amfora parcasi ---
rg = np.random.default_rng(3); sh, pb = [], []
for _ in range(64):
    k = rg.random()**1.7; y = H+8+k*118; x = rg.uniform(3, 285); r = (.25+1.15*k)*rg.uniform(.6, 1.5)
    if (46 < x < 118 and 160 < y < 206) or any(abs(x-f[0]) < 9 and abs(y-f[1]) < 6 for f in feet): continue
    pb.append((x, y, r*1.35, r*.85)); sh.append((x-r*2.1, y+r*.55, r*2.4, r*.55))
el = lambda q, D: [D.ellipse([(a-e)*SS, (b-f)*SS, (a+e)*SS, (b+f)*SS], fill=255) for a, b, e, f in q]
c.mul(c._draw(lambda D: el(sh, D)), .55); c.solid(c._draw(lambda D: el(pb, D)), [(0, "#6b4522"), (.5, "#b58443"), (1, "#fbe7ae")], L, 1.2)

# --- ortu: iki kemer arasinda orgu ---
def loft(P, col, s0, s1, ns=26):
    im = Image.new("RGB", (c.W, c.H)); mk = Image.new("L", (c.W, c.H)); D, M = ImageDraw.Draw(im), ImageDraw.Draw(mk)
    ss = np.linspace(s0, s1, ns+1)
    for a, b in zip(ss[:-1], ss[1:]):
        p, q = at(P, a)*SS, at(P, b)*SS
        for i in range(len(P)-1):
            quad = [tuple(p[i]), tuple(p[i+1]), tuple(q[i+1]), tuple(q[i])]
            D.polygon(quad, fill=tuple(int(v) for v in np.clip(col(i/(len(P)-2), (a+b)/2), 0, 1)*255)); M.polygon(quad, fill=255)
    return np.asarray(im, float)/255, np.asarray(mk, float)/255
ribs = [.77, .85, .925]
R = lambda v, st: np.array([np.interp(v, [k[0] for k in st], [rgb(k[1])[i] for k in st]) for i in range(3)])
OUTC = [(0, "#4a3122"), (.4, "#7f5d3e"), (.7, "#b58f5f"), (1, "#f4dfae")]; INC = [(0, "#2f1d17"), (.35, "#5e3c26"), (.65, "#9c6a36"), (.85, "#cf9748"), (1, "#edc070")]
def outer(u, s):
    e = np.sin((s-F)/(1-F)*np.pi*3.45)**2; return R(np.clip(.12+u*1.15+.10*e-.05*np.sin(u*40), 0, 1), OUTC)
def inner(u, s):
    # guneste kalan sag taraf bezden icine isik gecirir
    glow = np.exp(-((u-.66)/.24)**2)*.66+.13; e = min(abs(s-r) for r in ribs)
    return R(np.clip(glow+.22*(1-s)/(1-F)-(.22 if e < .006 else 0)+.05*np.sin((s-F)/(1-F)*np.pi*7), 0, 1), INC)
Ao = arch(grow=1.6, top=1.6); near, fa = c.poly(A), c.poly(at(A, F))
im, mk = loft(Ao, outer, F, 1.); c.fill(mk, im)
im, mk = loft(A, inner, F, 1.); c.fill(near, "#3a2419"); c.fill(near*mk, im)
hole = near*fa; c.fill(hole, behind)
# uzak kemerin ince golgesi
c.fill(c.stroke(at(A, F), 1.4, False)*near, "#4a2d1c", .8)
# yakin kemerin kalin bez kenari
rim = c.stroke(Ao, 3.4, False); c.solid(rim, OUTC, L, 1.8)
c.fill(c.stroke(A[1:-1]+[0, 1.4], .7, False)*near, "#2e1b14", .6)
# taban, kapak, dingil
W = [(0, "#2c1a14"), (.4, "#5f3f28"), (.75, "#a67642"), (1, "#eec67c")]
c.solid(c.poly([(CX-HW-3, FL-1.5), (CX+HW+3, FL-1.5), (CX+HW+3, FL+3.2), (CX-HW-3, FL+3.2)]), W, L, 2)
c.solid(c.poly([(CX-HW+1, FL+3), (CX+HW-1, FL+3), (CX+HW-3, FL+6.4), (CX-HW+3, FL+6.4)]), [(0, "#1d110e"), (.6, "#4b3020"), (1, "#7a5432")], L, 2)
ax = H+(115-H)*.97; c.solid(c.stroke([(feet[0][0], ax), (feet[1][0], ax)], 2, False), W, L, 1)
for q in (CX-26, CX+26): c.solid(c.stroke([(q, FL+5), (q, ax)], 1.8, False), W, L, 1)
# tekerlek yerine yere cakili iki kazik
for (fx, fy), t in zip(feet, (-.6, .8)):
    c.mul(c.blur(c.ellipse(fx-2, fy+.6, 7, 1.8), .7), .55)
    p = c.poly([(fx-2.7, fy+.6), (fx+2.7, fy+.6), (fx+2.5+t, fy-55), (fx+.9+t, fy-60), (fx-1.1+t, fy-59.4), (fx-2.3+t, fy-55)])
    c.solid(p, [(0, "#3b2418"), (.4, "#7b5535"), (.7, "#c1935a"), (1, "#fbe2a4")], L, 2.4, c.noise(4, .5)*.5)
    c.solid(c.ellipse(fx+t*.5, ax, 3.6, 2.6), W, L, 2)
    c.fill(c.blur(c.ellipse(fx, fy+1.1, 5.5, 1.3), .3), "#dcae52", .9)

def amphora(ox, oy, k, ang):
    """Yan yatmis amforanin boyun ve omuz parcasi; kirik tarafi bize donuk, ici karanlik."""
    a = np.radians(ang); T = lambda p: [(ox+(q[0]*np.cos(a)-q[1]*np.sin(a))*k, oy+(q[0]*np.sin(a)+q[1]*np.cos(a))*k)+tuple(w*k for w in q[2:]) for q in p]
    brk = [(-13, -14.6), (-16, -11), (-21.5, -10.5), (-20, -6), (-24, -2.5), (-21.5, 2), (-23, 6.5), (-18, 8.5), (-16.5, 12.4), (-12, 13.6), (-10.5, 9), (-12.5, 4), (-9.5, -1), (-12, -5), (-9, -10)]
    body = c.poly(list(curve(T([(-13, 13.4), (-6, 13.6), (1, 11.4), (7, 6.2), (13, 4), (20, 4.4)])))+list(curve(T([(20, -4.4), (13, -4), (7, -5.8), (1, -10.6), (-6, -14), (-13, -14.6)]))))
    wall = c.poly(T(brk)); lip = c.ellipse(*T([(21, 0)])[0], 2.6*k, 6.2*k, ang); hnd = c.stroke(T([(16, -4, 2.8), (15, -10.5, 2.6), (9, -14.8, 2.6), (2, -14, 2.8), (-1, -11.5, 3.2)]))
    al = np.maximum.reduce([body, wall, lip, hnd])
    s = np.maximum.reduce([c.shift(al, -j*k, j*.28*k) for j in range(0, 13)])
    c.mul(c.blur(s*np.clip((c.Y-oy-3*k)/(7*k), 0, 1), .8), .5); c.mul(c.blur(c.ellipse(ox-3*k, oy+14.2*k, 17*k, 2.4*k), .7), .6)
    ST = [(0, "#43210f"), (.3, "#7d4527"), (.55, "#b06a38"), (.8, "#d9a263"), (1, "#fbe3ae")]
    crust = c.noise(5)*2.5+c.noise(1.6)*.5
    c.solid(hnd, ST, L, 1.6*k); c.mul(c.blur(c.shift(hnd, -1*k, 2.5*k), .7)*body, .7); c.solid(np.maximum(body, wall), ST, L, 12*k, crust)
    # ic: ust kenarda karanlik, isigin girdigi solda sicak
    ins = c.poly(T([(x+.9*(1 if x > -14 else 1.6), y*.9) for x, y in brk])); u = (c.X-ox)*np.cos(a)+(c.Y-oy)*np.sin(a); v = -(c.X-ox)*np.sin(a)+(c.Y-oy)*np.cos(a)
    c.fill(ins, c.ramp(np.clip((v/k+13)/26*.8+(-u/k-10)/14*.35, 0, 1), [(0, "#1c0d0a"), (.5, "#3b1d12"), (.85, "#7b4526"), (1, "#a4663a")]))
    c.solid(lip, ST, L, 1.8*k); c.fill(c.ellipse(*T([(21.9, .1)])[0], 1.4*k, 4.3*k, ang), "#2c1610", .9)
    for x, h in ((8.5, 5.4), (5.2, 6.8)): c.fill(c.stroke(T([(x, -h), (x+1.2, 0), (x, h)]), .7*k)*body, "#5b2f1b", .6)
    # denizden kalma acik renkli kabuk lekeleri
    n = c.noise(1.5); c.fill(np.clip((n-.66)*7, 0, 1)*body*(1-hnd), "#efe0b6", .6)
amphora(78, 180, 1.08, -14)
c.mul(np.clip((c.Y-190)/40, 0, 1), .75)
c.save("phantomcart")
