"""Velazquez Painting the Infanta Margarita... (1958) uzerine: karanlik tuval, capraz isik seritleri, parlayan kucuk yuz, firca patlamalari."""
import numpy as np
from kit import Canvas, SS, curve
W, H = 184, 288
c = Canvas(W, H, seed=21); L = np.array([.62, -.55, .56]); L /= np.linalg.norm(L); one = np.ones_like(c.X)
rng = np.random.default_rng(11)
def hz(x): return np.clip(x, 0, 1)
weave = 1+.07*np.sin(c.X*4.6)*np.sin(c.Y*4.6)+(c.noise(.5, 3)-.5)*.16+(c.noise(3, .5)-.5)*.16
# ---- isik degeri: zemin + capraz seritler + dik karanlik kolonlar ----
v = .27+.06*c.noise(24)+.10*hz((c.Y-90)/200)*hz(1.2-c.X/130)
FX, FY = 60, 88                                  # galerinin zemini buradan baslar
k = .52; q = c.Y+k*c.X                            # seritler sag ustten sol alta iner
floor = hz((c.Y-74)/8)
beams = [(112, 121, .50), (131, 151, .62), (161, 170, .42), (183, 208, .66), (221, 231, .40), (246, 279, .58), (296, 306, .30), (322, 352, .34)]
bm = np.zeros_like(v)
for a, b, s in beams: bm = np.maximum(bm, s*hz((q-a)/.5)*hz((b-q)/.5))
v = v+bm*floor*(1-.62*hz((c.X-76)/40))*(.86+.3*c.noise(14))
for x0, x1, f, e in ((62, 71, .62, 1), (71, 74.5, 1.25, 0), (74.5, 94, .55, 1), (94, 99, 1.7, 0), (99, 137, .46, 1), (137, 143.5, 1.95, 0), (143.5, 172, .30, 1), (172, 175, 1.2, 0), (175, 186, .62, 1)):
    bot = {62: 128, 74.5: 236}.get(x0, 300); m = hz((c.X-x0)*2)*hz((x1-c.X)*2)*hz((bot+(c.X-x0)*1.5-c.Y)*1.5) if bot < 300 else hz((c.X-x0)*2)*hz((x1-c.X)*2)
    v = v*(1-m)+m*(v*f+(.10*hz(1-c.Y/330) if e == 0 else .01))
GR = [(0, "#0c0b0b"), (.16, "#23211f"), (.34, "#4a4743"), (.55, "#827e74"), (.78, "#c2bdab"), (1, "#eae5d0")]
c.fill(one, c.ramp(hz(v*weave), GR))
# ---- uzaktaki galeri, sol ust ----
VX, VY = 57, 47; P = lambda x, y, d: (VX+(x-VX)*d, VY+(y-VY)*d)
g = hz((61.5-c.X)*2)*hz((92-.36*c.X-c.Y)*.8+0)*one
g = c.poly([(0, 0), (61.5, 0), (61.5, 66), (50, 70), (0, 92)])
c.fill(g, c.ramp(hz((.52-.0045*c.Y+.22*np.exp(-((c.X-VX)**2+(c.Y-VY)**2)/500))*weave), GR))
wq = lambda d0, d1, y0, y1: [P(-70, y0, d0), P(-70, y0, d1), P(-70, y1, d1), P(-70, y1, d0)]
c.fill(c.poly(wq(.05, .9, -30, 100))*g, c.ramp(hz((.24+c.X*.0035)*weave), GR))
c.fill(c.poly([P(-70, 100, .05), P(-70, 100, 1.2), P(120, 100, 1.2), P(120, 100, .05)])*g, c.ramp(hz((.36+.002*c.X+.18*bm)*weave), GR))
def frames(d):
    for d0, d1 in ((.06, .085), (.095, .13), (.14, .19), (.205, .28), (.30, .42), (.45, .64)):
        for y0, y1 in ((-22, 12), (16, 50), (54, 74)): d.polygon([(a*SS, b*SS) for a, b in wq(d0, d1*.985, y0, y1)], fill=255)
fm = c._draw(frames)*g; c.fill(fm, "#8d8672", .9); 
def inner(d):
    for d0, d1 in ((.06, .085), (.095, .13), (.14, .19), (.205, .28), (.30, .42), (.45, .64)):
        for y0, y1 in ((-22, 12), (16, 50), (54, 74)): e = (d1-d0)*.12; d.polygon([(a*SS, b*SS) for a, b in wq(d0+e, d1*.985-e, y0+3, y1-3)], fill=255)
im = c._draw(inner)*g; c.fill(im, c.ramp(hz(c.noise(1.6, 1.3)*1.5-.45), [(0, "#121111"), (.5, "#4b4842"), (1, "#a9a28e")]))
def bodies(d):                                     # tablolardaki ve duvar dibindeki kucuk figurler
    for d0, d1 in ((.14, .19), (.205, .28), (.30, .42), (.45, .64)):
        for y0, y1 in ((-22, 12), (16, 50)):
            for t in (.35, .68): x, y = P(-70, (y0+y1)/2+4, d0+(d1-d0)*t); s = d0*SS*9; d.ellipse([x*SS-s*.45, y*SS-s*.8, x*SS+s*.45, y*SS+s], fill=170); d.ellipse([x*SS-s*.22, y*SS-s*1.4, x*SS+s*.22, y*SS-s*.8], fill=255)
    for dd in (.09, .12, .16, .22, .31, .44):
        x, y = P(-58, 100, dd); s = dd*SS*46; d.polygon([(x*SS-s*.12, y*SS), (x*SS+s*.12, y*SS), (x*SS+s*.10, y*SS-s*.34), (x*SS-s*.10, y*SS-s*.34)], fill=140); d.ellipse([x*SS-s*.11, y*SS-s*.72, x*SS+s*.11, y*SS-s*.30], fill=225); d.ellipse([x*SS-s*.065, y*SS-s*.88, x*SS+s*.065, y*SS-s*.70], fill=255)
c.fill(c._draw(bodies)*g, "#c9c2ab", .8)
c.fill(c.poly([(54.5, 41.5), (58.5, 41.5), (58.5, 50.6), (54.5, 50.6)]), "#f1b04c"); c.fill(c.poly([(55.4, 43), (57.2, 43), (57.2, 50.6), (55.4, 50.6)]), "#fff0c0")
for a, b in ((38, 46), (52, 58), (66, 78)): c.fill(c.poly([(61, a*.55+16), (61, b*.55+16), (0, b*.55+52), (0, a*.55+52)])*g*hz(c.Y/30-.4), "#f4ead0", .20)
c.fill(c.stroke([(61.5, 0), (61.5, 66)], .5, False), "#0c0b0a", .8)

# ---- firca takimi ----
def strokes(pos, dr, ln, wd, col, a, curl=0., n=None, clip=None, wig=0.):
    """pos: (n,2) baslangic; dr: fonksiyon (x,y)->aci; hepsi tek maskede."""
    def fn(d):
        for x, y in pos:
            t = dr(x, y); l = ln*rng.uniform(.4, 1.5); w = wd*rng.uniform(.55, 1.4); cv = curl*rng.choice([-1, 1])*rng.uniform(.5, 1.2); m = 7; pts = [(x*SS, y*SS)]
            for i in range(m): x += np.cos(t)*l/m; y += np.sin(t)*l/m; t += cv+wig*rng.normal(); pts.append((x*SS, y*SS))
            f = int(rng.uniform(130, 255))
            for i in range(m): d.line(pts[i:i+2], fill=f, width=max(1, int(round(w*SS*np.sin(np.pi*(i+.8)/(m+.6))))))
    m = c._draw(fn); c.fill(m if clip is None else m*clip, col, a)
nrm = lambda cx, cy, sx, sy, n: np.stack([rng.normal(cx, sx, n), rng.normal(cy, sy, n)], -1)
def ang(a, j=.12): return lambda x, y: a+rng.normal()*j
# ---- soluk bulutlar: etegin gumusu ----
IX = 114                                           # Infanta'nin ekseni
for cx, cy, sx, sy, n in ((96, 150, 15, 11, 330), (128, 156, 14, 9, 210), (52, 168, 11, 11, 200), (74, 118, 8, 8, 110), (150, 176, 9, 14, 120), (26, 134, 9, 15, 60)):
    p = nrm(cx, cy, sx, sy, n); c.fill(c.blur(c.ellipse(cx, cy, sx*1.7, sy*1.6), 5), "#8e939a", .20)
    strokes(p, ang(0, 3), 4.2, .8, "#2b2b2e", .65, .42); strokes(p+(.5, -.6), ang(0, 3), 4.2, .75, "#dfe1dc", .75, .42)
strokes(nrm(24, 132, 7, 14, 30), ang(1.5, .25), 16, .6, "#8fa9bd", .55, 0, wig=.35); strokes(nrm(30, 140, 8, 12, 26), ang(1.6, .25), 14, .5, "#e8efef", .5, 0, wig=.35)
# turuncu yagmur: isik seritlerine ters
OR, OD, YE, BL = "#d9562a", "#96301a", "#f6c23e", "#3f76a6"
for cx, cy, sx, sy, n, a in ((24, 190, 15, 14, 70, .95), (62, 206, 9, 10, 36, .95), (150, 190, 15, 15, 70, .75), (112, 172, 16, 8, 40, 2.6)):
    strokes(nrm(cx, cy, sx, sy, n), ang(a, .08), 9, .8, OD, .8); strokes(nrm(cx, cy, sx, sy, n*2//3), ang(a, .08), 8, .7, OR, .85)
# sag ustte koyu kolon uzerinde kisa darbeler
p = np.stack([rng.uniform(145, 184, 260), rng.beta(1.2, 2.2, 260)*120], -1); strokes(p, lambda x, y: rng.choice([0, 1.57]), 3.4, 1.0, "#0a0909", .9); strokes(p[:130]+1, lambda x, y: rng.choice([0, 1.57]), 3, .8, OD, .85); strokes(p[100:150], lambda x, y: rng.choice([0, 1.57]), 2.6, .8, YE, .8)
strokes(np.stack([rng.uniform(84, 100, 60), rng.uniform(24, 92, 60)], -1), ang(1.3, .4), 6, .9, "#a53a1f", .8, .1)

# ---- Infanta ----
# bas, omuz hizasina gore kucultulur: cizim islevleri gecici olarak olceklenir
KH, OX, OY = .84, IX, 101
raw = c.poly, c.stroke, c.ellipse, c.bump
sc = lambda x, y: (OX+(x-OX)*KH, OY+(y-OY)*KH)
c.poly = lambda pts, smooth=False: raw[0]([sc(*p[:2]) for p in pts], smooth)
c.stroke = lambda pts, width=1, smooth=True: raw[1]([sc(*p[:2])+tuple(max(q*KH, .4) for q in p[2:]) for p in pts], width*KH, smooth)
c.ellipse = lambda x, y, rx, ry, a=0: raw[2](*sc(x, y), rx*KH, ry*KH, a)
c.bump = lambda x, y, rx, ry, h, a=0: raw[3](*sc(x, y), rx*KH, ry*KH, h*KH, a)
FXc, FYc = IX, 62
# sac: iki yana acilan, alev gibi taranmis kitle
hair = c.poly([(IX, 33), (IX-13, 35), (IX-23, 43), (IX-28, 55), (IX-31, 70), (IX-29, 83), (IX-19, 87), (IX-10, 78), (IX+10, 78), (IX+20, 88), (IX+32, 84), (IX+35, 70), (IX+31, 54), (IX+24, 42), (IX+13, 35)], True)
c.fill(c.blur(hair, 3), "#1a0c06", .8)
def hd(x, y):
    dx, dy = x-IX, y-55; s = 1 if dx > 0 else -1; t = hz((abs(dx)-3)/24); return (1.57-s*(1.35*(1-t)-.12)) + .22*np.sin(y*.35+x*.1)
ys, xs = np.where(hair[::4, ::4] > .4)
def hp(n, w): p = np.exp(w*(xs-IX)/30.-(((xs-IX)/30.)**2)*.4); i = rng.choice(len(xs), n, p=p/p.sum()); return np.stack([xs[i]+rng.random(n), ys[i]+rng.random(n)], -1)-(0, 4)
for n, co, w, a, wd in ((420, "#5b2408", 0, .8, 1), (360, "#a9550f", 0, .8, .9), (260, "#e28d1d", .4, .85, .8), (150, "#ffd257", .8, .9, .65), (60, "#fff1b0", 1, .85, .5)): strokes(hp(n, w), hd, 8, wd, co, a, 0, wig=.05)
SK = [(0, "#4a2c22"), (.3, "#96684e"), (.55, "#d3a584"), (.78, "#f7dfc2"), (1, "#fffdf2")]
# boyun ve omuz
nk = c.poly([(IX-6, 80), (IX+6, 80), (IX+7, 91), (IX+19, 96), (IX+25, 101), (IX, 106), (IX-25, 101), (IX-19, 96), (IX-7, 91)], True); c.solid(nk, SK, L, 7, alpha=.92); c.mul(c.blur(c.ellipse(IX-2, 87, 9, 4), 1.6)*nk, .5)
fx, fy = IX, 66
face = c.poly([(fx, fy-19), (fx-8.6, fy-17), (fx-13, fy-9), (fx-13.4, fy), (fx-11.4, fy+8), (fx-6.4, fy+15.6), (fx, fy+18.6), (fx+6.4, fy+15.6), (fx+11.4, fy+8), (fx+13.4, fy), (fx+13, fy-9), (fx+8.6, fy-17)], True)
c.mul(c.blur(c.shift(face, -1, 1.5), 1.6), .45)
bp = c.bump(fx, fy-10, 11, 6, 1.6)+c.bump(fx-6.8, fy+5, 5, 5, 2.3)+c.bump(fx+6.8, fy+5, 5, 5, 2.3)+c.bump(fx, fy+15, 4, 3, 1.5)-c.bump(fx-5.6, fy-1.6, 4.4, 2.6, 1.1)-c.bump(fx+5.6, fy-1.6, 4.4, 2.6, 1.1)+c.bump(fx, fy+.5, 1.5, 6, 1.6)+c.bump(fx, fy+4.6, 2.2, 1.7, 1.3)
c.solid(face, SK, L, 12, bump=bp)
c.fill(c.stroke([(fx-1.3, fy-6), (fx-1.7, fy+2), (fx-2, fy+5)], .7)*face, "#a5714f", .5)
for s in (-1, 1):
    ex, ey = fx+s*5.7, fy-1.4
    c.fill(c.stroke([(ex-3.3, ey+.3, .5), (ex, ey, 2.7), (ex+3.3, ey+.3, .5)]), "#f4ead9"); c.fill(c.ellipse(ex, ey, 1.55, 1.6), "#3a2a22"); c.fill(c.ellipse(ex+.6, ey-.6, .5, .5), "#ffffff")
    c.fill(c.stroke([(ex-3.6, ey+.1, .6), (ex, ey-1.7, 1), (ex+3.6, ey, .6)]), "#3c2015", .95); c.fill(c.stroke([(ex-3, ey+1.2, .3), (ex, ey+1.6, .5), (ex+3, ey+1.1, .3)]), "#9a6248", .7); c.fill(c.stroke([(ex-s*3.4, ey-4.3, .6), (ex+s*.6, ey-5.2, .9), (ex+s*4, ey-3.7, .4)]), "#8a5228", .75)
c.fill(c.stroke([(fx-2, fy+6.2, .5), (fx, fy+6.8, .7), (fx+2, fy+6.2, .5)]), "#8c4c38", .7)
c.fill(c.stroke([(fx-3.9, fy+9.6, .5), (fx-1.3, fy+9.7, 1.3), (fx, fy+10.1, 1.1), (fx+1.3, fy+9.7, 1.3), (fx+3.9, fy+9.6, .5)]), "#b13d33"); c.fill(c.stroke([(fx-2.6, fy+11.4, .5), (fx, fy+12, 1.5), (fx+2.6, fy+11.4, .5)]), "#dc7363")
# yuzu kuran boynuz bicimli isik yuzeyleri
for pts, co, a in (([(fx-12, fy+6, 3), (fx-13, fy-4, 2.6), (fx-9, fy-14, 1.6), (fx-1, fy-18, .4)], "#ffffff", .34), ([(fx+12, fy+6, 3), (fx+12.6, fy-4, 2.8), (fx+9, fy-13, 1.8), (fx+3, fy-18, .4)], "#ffffff", .5), ([(fx+3, fy+16, .4), (fx+8, fy+11, 1.8), (fx+11, fy+5, .5)], "#ffffff", .4), ([(fx-3, fy+16, .4), (fx-8, fy+11, 1.6), (fx-11, fy+4, .5)], "#6b3b28", .3)): c.fill(c.blur(c.stroke(pts), .3)*face, co, a)
# sac telleri alnin ustune
strokes(np.stack([fx+rng.uniform(-8, 8, 60), sc(0, fy-19)[1]+rng.uniform(-2, 1.2, 60)], -1), hd, 7, .7, "#c9771a", .85); strokes(np.stack([fx+rng.uniform(-7, 8, 30), sc(0, fy-20)[1]+rng.uniform(-1, 1.2, 30)], -1), hd, 6, .6, "#ffd866", .9)
c.poly, c.stroke, c.ellipse, c.bump = raw
# yuzden cikan ince isinlar
def rays(cx, cy, r0, r1, n, col, a, w=.6, a0=0, a1=2*np.pi):
    def fn(d):
        for t in rng.uniform(a0, a1, n):
            u, z = rng.uniform(r0, r0*2), rng.uniform(r1*.4, r1); d.line([((cx+np.cos(t)*u)*SS, (cy+np.sin(t)*u)*SS), ((cx+np.cos(t)*z)*SS, (cy+np.sin(t)*z)*SS)], fill=int(rng.uniform(120, 255)), width=max(1, int(w*SS*rng.uniform(.6, 1.3))))
    c.fill(c._draw(fn), col, a)
# yuzun ustunden gecen dik isik ve isinlar: yuz tuvale karisir
c.fill(raw[0]([(IX+3.5, 40), (IX+7, 40), (IX+7, 104), (IX+3.5, 104)]), "#fff8e4", .22); c.fill(raw[0]([(IX-14, 30), (IX-6.5, 30), (IX-6.5, 104), (IX-14, 104)]), "#141012", .26)
rays(IX+1, sc(0, fy)[1], 9, 36, 34, "#fff3cf", .5, .45); rays(IX+1, sc(0, fy)[1], 10, 27, 20, "#e98f3a", .5, .45)
strokes(nrm(IX, 97, 12, 2.6, 80), ang(0, 3), 4, .8, "#141010", .8, .3); strokes(nrm(IX, 98, 12, 2.4, 70), ang(0, 3), 3.4, .7, "#e9e4d6", .8, .35)
# govde: siyah korse darbelerle
bod = c.poly([(IX-24, 100), (IX-10, 104), (IX+10, 104), (IX+24, 100), (IX+22, 114), (IX+13, 132), (IX, 142), (IX-13, 132), (IX-22, 114)], True); c.fill(c.blur(bod, 1.5), "#131011", .72)
ys, xs = np.where(bod[::4, ::4] > .4); i = rng.choice(len(xs), 200); bp = np.stack([xs[i], ys[i]], -1).astype(float)
strokes(bp, ang(0, 3), 4, .9, "#0b0a0a", .9, .3); strokes(bp[:110], ang(0, 3), 3.6, .8, "#c9ccd0", .8, .35); strokes(bp[110:150], ang(0, 3), 3.6, .8, "#54789a", .8, .35)
for s in (-1, 1):                                  # kollar: iki yana inen siyah kivrimlar
    c.fill(c.stroke([(IX+s*22, 103, 3), (IX+s*31, 113, 8), (IX+s*36, 127, 7), (IX+s*37, 137, 3)]), "#100e0e", .8); q = nrm(IX+s*32, 118, 3, 9, 46); strokes(q, ang(1.2, .7), 5, .8, "#b9bec4", .7, .25)
rays(IX, 112, 1.5, 15, 90, OD, .9, .9); rays(IX, 112, 1, 13, 70, OR, .95, .8); rays(IX, 112, 0, 8, 40, YE, .95, .7); c.fill(c.blur(c.ellipse(IX, 112, 2.6, 2.6), .5), "#fff3b4")
# sag eldeki patlama: mavi, sari, turuncu
hx, hy = IX+37, 141
strokes(nrm(hx-6, hy-10, 11, 6, 130), lambda x, y: np.arctan2(y-hy, x-hx)+rng.normal()*.5, 6, 1, "#274f78", .85, .2); strokes(nrm(hx-6, hy-10, 11, 6, 80), lambda x, y: np.arctan2(y-hy, x-hx)+rng.normal()*.5, 5, .9, "#6fa6cf", .85, .2)
rays(hx, hy, 3, 27, 90, "#0c0b0b", .8, .8); rays(hx, hy, 2, 24, 70, BL, .85, .7); rays(hx, hy, 2, 25, 70, "#eef0e6", .8, .5); rays(hx, hy, 1, 17, 70, OR, .95, 1.1, -.7, 1.0); rays(hx, hy, 1, 14, 60, YE, .95, 1, 1.0, 3.4)
c.fill(c.blur(c.ellipse(hx-1, hy+1, 5, 4, 30), 1.2), "#ffdf74", .9); c.fill(c.blur(c.ellipse(hx-1.4, hy, 2.6, 2), .6), "#fffbe2"); c.fill(c.blur(c.ellipse(hx+6, hy-1, 5, 2.6, -14), 1), "#e2461c", .85)
# sol elde kucuk kivilcim
rays(IX-37, 139, 1, 10, 40, OR, .85, .7); rays(IX-37, 139, 0, 7, 26, "#ffe9a8", .9, .6)
# etegin ucu: tek hamlede atilmis siyah kavisler
def whip(pts, w, a=.96):
    q = curve([p+(w*f,) for p, f in zip(pts, np.r_[.12, .5+.5*np.sin(np.linspace(.4, 2.6, len(pts)-2)), .08])], False, 20); c.fill(c.stroke(q, smooth=False), "#080707", a)
whip([(50, 152), (66, 165), (92, 173), (122, 174), (152, 165), (171, 148), (176, 128)], 5.6); whip([(56, 160), (84, 171), (120, 171), (146, 162), (166, 146)], 1.6); whip([(62, 146), (84, 164), (118, 166), (150, 156)], .9)

# ---- egik duran tuval, uzerinde soluk ayakta Infanta ----
pan = [(76, 158), (92, 170), (92, 232), (76, 206)]; pm = c.poly(pan); c.mul(c.blur(c.shift(pm, -4, 5), 2), .5); c.fill(pm, c.ramp(hz(.20+(c.Y-160)*.0016+.10*c.noise(5)), GR)); c.fill(c.stroke([pan[0], pan[1], pan[2]], .7, False), "#c8c2ae", .85); c.fill(c.stroke([pan[2], pan[3], pan[0]], .6, False), "#0d0c0b", .8)
gl = [(0, "#353a40"), (.5, "#7f8890"), (.8, "#c3c9c8"), (1, "#f4f3e8")]
c.solid(c.poly([(82, 184), (86, 186), (90, 202), (91, 224), (84, 217), (78, 204), (79, 194)], True)*pm, gl, L, 4, bump=c.noise(2, .6)*2); c.solid(c.poly([(81.6, 174), (86.4, 177), (87, 183), (85.4, 189), (82.2, 187), (81, 180)], True)*pm, gl, L, 2.4); c.solid(c.ellipse(84, 171, 2.5, 3.6, 10), gl, L, 2)
c.fill(c.stroke([(81.8, 178, 1.6), (79.4, 186, 1.5), (79.2, 192, 1)]), "#9fa7ac"); c.fill(c.stroke([(86.6, 180, 1.6), (89.4, 188, 1.5), (89.6, 194, 1)]), "#c3c9c8")
# ---- ressam: sol altta, arkadan, yari saydam koyu govde ----
px, py = 40, 230                                   # ayak ucu
Q = lambda p: [(px+a, py+b)+tuple(r) for a, b, *r in p]
c.mul(c.blur(c.poly([(px-5, py-1), (px+7, py-1), (px-20, py+22), (px-34, py+20)]), 1.8), .45)
vz = np.maximum.reduce([c.poly([q[:2] for q in Q([(-7, -49), (-3, -52), (3.4, -52), (7.4, -48.6), (7.4, -40), (5.8, -32), (8, -23), (7.4, -17), (.4, -17.6), (-7, -17), (-8, -23), (-5.6, -32), (-7.4, -40)])], True),
    c.stroke(Q([(-3.8, -21, 6), (-4.4, -9, 4), (-4.2, -1, 2.4), (-6.4, .4, 2.4)]), smooth=False), c.stroke(Q([(3.6, -21, 6), (4.6, -9, 4), (4.6, 0, 2.4), (7.4, 1.6, 2.4)]), smooth=False),
    c.stroke(Q([(0, -53, 3.8), (0, -56, 3.6)]), smooth=False), c.ellipse(px+.4, py-59.6, 3.5, 4.6), c.poly([q[:2] for q in Q([(-3.8, -61.5), (-5, -56.4), (-4, -53.4), (0, -52.8), (4, -53.4), (4.8, -56.4), (3.8, -61.5), (0, -64)])], True),
    c.stroke(Q([(7, -47, 4.6), (13.6, -41.6, 3.8), (19, -46.4, 2.8), (21, -48.4, 2.4)])), c.stroke(Q([(-7, -47, 4.6), (-11.6, -38, 4), (-7, -32.6, 3)]))])
c.mul(c.blur(vz, 1.2), .55); c.solid(vz, [(0, "#0a0909"), (.55, "#1f1c1b"), (.85, "#4b453f"), (1, "#a39a86")], L, 3, alpha=.93)
c.fill(c.stroke(Q([(-5, -51), (0, -49.6), (5, -51)]), 1, True), "#b9b19c", .75)
c.fill(c.ellipse(px-10, py-32.4, 5.2, 3.2, 24), "#5d4a38"); 
for a, b, co in ((-12.6, -34, OR), (-10.4, -34.4, YE), (-8, -33, "#e9e4d2"), (-11.6, -31.6, BL)): c.fill(c.ellipse(px+a, py+b, .9, .8), co)
c.fill(c.stroke(Q([(19, -46), (30, -52.6)]), .7, False), "#d9caa2"); c.fill(c.ellipse(px+30.6, py-53, 1.1, .9), "#f4efe0")
# ---- on plan: siyah hat darbeleri ve savrulan boya parcalari ----
for pts, w in (([(84, 210), (104, 224), (132, 230), (160, 222), (184, 206)], 4.2), ([(92, 232), (112, 238), (140, 236), (166, 242)], 3.4), ([(104, 214), (120, 226), (130, 244), (128, 254)], 2.4), ([(140, 206), (146, 222), (160, 236), (178, 240)], 3), ([(166, 190), (160, 210), (168, 228), (160, 246)], 2.6), ([(118, 246), (136, 242), (156, 250), (176, 230)], 2)): whip(pts, w)
p = nrm(134, 230, 22, 9, 120); strokes(p, ang(0, 3), 8, 1.1, "#0a0909", .9, .12)
def bits(cx, cy, sx, sy, n, col, s=1.):
    def fn(d):
        for x, y in nrm(cx, cy, sx, sy, n):
            t = rng.choice([.5, 2.1])+rng.normal()*.2; l, w = rng.uniform(1.2, 3)*s, rng.uniform(.4, .8)*s; u = np.array([np.cos(t), np.sin(t)]); z = np.array([-u[1], u[0]]); o = np.array([x, y]); d.polygon([tuple((o+a*u*l+b*z*w)*SS) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=int(rng.uniform(170, 255)))
    c.fill(c._draw(fn), col, .95)
bits(82, 240, 16, 7, 40, "#8c4a2a"); bits(84, 242, 16, 8, 26, OR); bits(134, 236, 22, 9, 44, OD); bits(136, 236, 22, 9, 36, OR, .9); bits(134, 234, 24, 9, 24, YE, .8); bits(140, 226, 22, 10, 34, "#efeee2", .8); bits(164, 96, 10, 24, 22, "#efe9cf", .7); bits(98, 258, 14, 9, 12, "#25211e", 1.1)
strokes(nrm(150, 208, 15, 9, 60), ang(0, 3), 3.4, .8, "#e7e8e0", .8, .4)
# seritler figurun ustunden de hafifce gecer
c.px = np.clip(c.px*(1+.30*(bm > .45)*floor*hz((c.X-74)/10))[..., None], 0, 1); c.px *= (1+(weave-1)*.7)[..., None]
c.save("velazquez", colors=112, dither=.008)
