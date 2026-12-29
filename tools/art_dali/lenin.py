"""Six Apparitions of Lenin on a Grand Piano (1931) uzerine: los oda, piyano, haleli alti bas, oturan adam, kirazli sandalye, kapi."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 224, seed=5); HZ, F = 64, 250; L = (.62, -.55, .56)
def P(x, y, z): return (144+F*x/y, HZ+F*(1.45-z)/y)
def S(pts, w):  # 3b cizgi, kalinlik metre
    return [P(*p)+(w*F/p[1],) for p in pts]
Q = lambda *p: c.poly([P(*q) for q in p])
bl = lambda col, m, a=1.: c.fill(m, col, a)
def glow(x, y, rx, ry, col, a): c.px = c.px+(np.exp(-((c.X-x)/rx)**2-((c.Y-y)/ry)**2)*a)[..., None]*np.array(col)

# ---- oda: duvar, yer, supurgelik ----
W = 5.6; yb = P(0, W, 0)[1]
c.vgrad(0, yb, [(0, "#17130c"), (.5, "#3a2d18"), (1, "#4a3719")])
c.px *= (1+(c.noise(7, 5)-.5)*.22+(c.noise(1, 1)-.5)*.06)[..., None]
fl = (c.Y >= yb).astype(float)
c.vgrad(yb, 224, [(0, "#4b341a"), (.4, "#3a2714"), (1, "#1a110a")], fl)
c.px *= (1+(c.noise(.6, 9)-.5)*.25*fl)[..., None]
for x in np.arange(-5, 5, .34): c.fill(c.stroke([P(x, W, 0)+(.3,), P(x, 1.6, 0)+(1.2,)], smooth=False)*fl, "#120b06", .5)
c.fill(Q((-6, W, .16), (6, W, .16), (6, W, 0), (-6, W, 0)), "#221809", .9); c.fill(c.stroke([P(-4, W, .16), P(4, W, .16)], .5), "#6d5128", .6)

# ---- acik kapi, disarida gun batiminda kayalar ----
x0, x1, zt = 1.40, 2.42, 2.02
op = Q((x0, W, 0), (x1, W, 0), (x1, W, zt), (x0, W, zt)); a, b = P(x0, W, zt); a2, b2 = P(x1, W, 0)
fr = Q((x0-.12, W, 0), (x1+.12, W, 0), (x1+.12, W, zt+.12), (x0-.12, W, zt+.12)); c.fill(fr, "#6b4d25"); c.fill(c.stroke([P(x0-.12, W, 0), P(x0-.12, W, zt+.12), P(x1+.12, W, zt+.12)], .7, False), "#a37c40", .8)
c.fill(op, c.ramp((c.Y-b)/(b2-b), [(0, "#6f9aa0"), (.3, "#c6cf9a"), (.5, "#fbe48a"), (.62, "#f7c65a"), (1, "#d9943e")]))
rk = c.poly([(a, 74), (a+5, 68), (a+10, 71), (a+15, 60), (a+21, 56), (a+26, 61), (a+31, 57), (a+38, 66), (a+44, 63), (a+50, 70), (a+50, 118), (a, 118)])*op
z = c.noise(3.5, 2)*9+c.noise(1.2, 1)*2.5
c.fill(rk, c.ramp(np.clip(c.light(z, (-.75, -.5, .5))*.8+.12, 0, 1), [(0, "#5b2f16"), (.4, "#a8652a"), (.7, "#e0a34c"), (1, "#ffe9a0")]))
g = op*np.clip((c.Y-100)/3, 0, 1); c.fill(g, c.ramp((c.Y-100)/30, [(0, "#f0bf62"), (1, "#c98a3c")])); c.fill(c.blur(c.poly([(a, 102), (a+30, 100), (a+50, 104), (a+50, 106), (a, 107)]), .8)*op, "#8a5224", .5)
# kapi kanadi ice dogru acik
dr = [(x1, W, 0), (x1+.10, W-.95, 0), (x1+.10, W-.95, zt), (x1, W, zt)]; c.fill(Q(*dr), "#7d5c2e")
for z0, z1 in ((.2, .85), (1.0, 1.85)): c.fill(Q((x1+.015, W-.12, z0), (x1+.09, W-.82, z0), (x1+.09, W-.82, z1), (x1+.015, W-.12, z1)), "#54390f", .8)
c.fill(c.stroke([P(*dr[1]), P(*dr[2])], .8), "#c79a52", .8)
# kapidan yere dusen isik
lt = Q((x0, W, 0), (x1, W, 0), (x1-.9, 2.9, 0), (x0-1.35, 2.9, 0)); c.fill(c.blur(lt, 1.6)*fl, "#e8a94e", .42)
glow((a+a2)/2, 85, 52, 48, (.30, .20, .07), .55)

# ---- piyano ----
k = np.array([.80, .60]); n = np.array([-.60, .80]); P0 = np.array([-1.02, 2.50])
def G(t, d, z): q = P0+k*t+n*d; return (q[0], q[1], z)
BL = 1.42
sh = Q(G(-.05, -.1, 0), G(BL+.15, -.1, 0), G(BL+.1, .9, 0), G(.9, 1.9, 0), G(-.05, 1.9, 0)); c.mul(c.blur(sh, 3), .25)
def leg(t, d):
    q = G(t, d, 0); c.solid(c.stroke([P(q[0], q[1], .6)+(.12*F/q[1],), P(q[0], q[1], .3)+(.085*F/q[1],), P(q[0], q[1], .05)+(.055*F/q[1],)], smooth=False), [(0, "#050404"), (.5, "#1b140d"), (.85, "#6d4e25"), (1, "#e2b064")], L, 3)
    c.solid(c.ellipse(*P(q[0], q[1], .03), 2.6, 2.6), [(0, "#2a1a08"), (1, "#e0a850")], L, 2)
for t, d in ((.45, 1.7), (BL-.08, .22), (.06, .22)): leg(t, d)
# govde: egri yan
def rim(z):
    u = [(BL, .28), (BL, .65), (BL-.10, .95), (BL-.34, 1.22), (BL-.50, 1.5), (BL-.62, 1.78), (BL-.85, 1.95), (.35, 1.95), (.10, 1.88), (0, 1.7)]
    return [P(*G(t, d, z)) for t, d in u]
top = curve(rim(1.0), False, 10); bot = curve(rim(.62), False, 10)
c.fill(c.poly(list(top)+list(bot[::-1])), "#0d0a08")
c.fill(Q(G(0, .28, .62), G(0, 1.7, .62), G(0, 1.7, 1.0), G(0, .28, 1.0)), "#14100b")
lidm = c.poly([P(*G(0, .28, 1.0))]+list(top))
c.fill(lidm, c.ramp((c.X-10)/150, [(0, "#1a150f"), (.4, "#31261a"), (.75, "#6a4c26"), (1, "#a87a3a")]))
c.fill(c.blur(c.poly([(120, 84), (150, 90), (128, 112), (96, 104)]), 3)*lidm, "#e2ad5c", .35)
c.fill(c.stroke(list(top[::4]), .7), "#d8a052", .65); c.fill(c.stroke([P(*G(0, .28, 1.0)), P(*G(0, 1.7, 1.0))], .7), "#80602f", .8)
# tus yatagi
c.fill(Q(G(-.0, -.20, .60), G(BL, -.20, .60), G(BL, -.20, .72), G(0, -.20, .72)), "#120d08")
c.fill(Q(G(0, -.20, .72), G(BL, -.20, .72), G(BL, .28, .72), G(0, .28, .72)), "#1c140c"); c.fill(c.stroke([P(*G(0, -.2, .72)), P(*G(BL, -.2, .72))], .8), "#9c7439", .8)
c.fill(Q(G(0, .14, .75), G(BL, .14, .75), G(BL, .14, 1.0), G(0, .14, 1.0)), "#0b0806")
c.fill(Q(G(0, .14, 1.0), G(BL, .14, 1.0), G(BL, .30, 1.0), G(0, .30, 1.0)), "#38291a")
t0, t1 = .10, BL-.10; nk = 36
c.fill(Q(G(t0, -.17, .725), G(t1, -.17, .725), G(t1, -.17, .75), G(t0, -.17, .75)), "#8e7446")
kb = Q(G(t0, -.17, .75), G(t1, -.17, .75), G(t1, .14, .75), G(t0, .14, .75)); c.fill(kb, c.ramp((c.X-40)/110, [(0, "#d8bf7e"), (.5, "#f3e2ac"), (1, "#e2c78a")]))
w = (t1-t0)/nk
for i in range(1, nk): c.fill(c.stroke([P(*G(t0+i*w, -.17, .75)), P(*G(t0+i*w, .14, .75))], .32), "#6a5128", .75)
for i in range(1, nk):
    if i % 7 in (0, 3): continue
    q = t0+i*w; c.fill(Q(G(q-.009, -.03, .765), G(q+.009, -.03, .765), G(q+.009, .14, .765), G(q-.009, .14, .765)), "#0a0705"); c.fill(Q(G(q-.009, -.03, .75), G(q+.009, -.03, .75), G(q+.009, -.03, .765), G(q-.009, -.03, .765)), "#40301c")
for q0, q1 in ((0, t0), (t1, BL)):  # yanaklar
    c.fill(Q(G(q0, -.19, .72), G(q1, -.19, .72), G(q1, -.19, .82), G(q0, -.19, .82)), "#1b130b"); c.fill(Q(G(q0, -.19, .82), G(q1, -.19, .82), G(q1, .14, 1.0), G(q0, .14, 1.0)), "#4a3620")
    c.fill(c.poly([P(*G(q0, -.19, .72)), P(*G(q0, -.19, .82)), P(*G(q0, .14, 1.0)), P(*G(q0, .14, .72))]), "#17110b")
# nota sehpasi ve karincali nota
c.fill(Q(G(.40, .25, 1.0), G(1.16, .25, 1.0), G(1.16, .33, 1.27), G(.40, .33, 1.27)), "#1a120a"); c.fill(c.stroke([P(*G(.40, .33, 1.27)), P(*G(1.16, .33, 1.27))], .9), "#b0823f", .9)
for s0, s1, col in ((.50, .78, "#efe2b8"), (.78, 1.06, "#dccb98")):
    c.fill(Q(G(s0, .24, 1.015), G(s1, .24, 1.015), G(s1, .325, 1.33), G(s0, .325, 1.33)), col)
    for j in range(7):
        for o in (0, .012):
            z = 1.055+j*.038+o; d = .24+(z-1.015)*.27; c.fill(c.stroke([P(*G(s0+.025, d, z)), P(*G(s1-.025, d, z))], .22), "#8f7a4c", .55)
def ants(d):
    r = np.random.default_rng(4)
    for i in range(34):
        s = .53+r.random()*.5; z = 1.05+r.random()*.25; s += .03*(z-1.1); x, y = P(*G(s, .24+(z-1.015)*.27, z)); h = r.random()*6.28; dx, dy = np.cos(h), np.sin(h)
        for q, e in ((-.9, .55), (0, .34), (.75, .42)): d.ellipse([(x+dx*q-e)*SS, (y+dy*q-e)*SS, (x+dx*q+e)*SS, (y+dy*q+e)*SS], fill=255)
        for q in (-.4, .1, .5): d.line([(x+dx*q-dy*1.2)*SS, (y+dy*q+dx*1.2)*SS, (x+dx*q+dy*1.2)*SS, (y+dy*q-dx*1.2)*SS], fill=170, width=1)
c.fill(c._draw(ants), "#170b05")

# ---- alti haleli bas ----
SK = [(0, "#54300f"), (.35, "#a86a24"), (.6, "#e8b04c"), (.82, "#ffe28c"), (1, "#fffbd8")]
def head(t):
    q = G(t, .10, .755); x, y = P(*q); s = F/q[1]*.0126  # s: birim, bas ~ 24 birim
    T = lambda p: [(x+u*s, y+v*s)+tuple(e*s for e in r) for u, v, *r in p]
    r = np.hypot((c.X-x)/(12*s), (c.Y-(y-12.5*s))/(13.5*s)); al = np.clip(1.25-r, 0, 1)*np.clip((y+1.5*s-c.Y)/(3*s), 0, 1)
    c.fill(np.clip(al*2.1, 0, 1)**1.4, c.ramp(np.clip(r, 0, 1.3)/1.3, [(0, "#fff6b8"), (.6, "#ffe06a"), (.8, "#f2a92e"), (1, "#a85c14")]), .88)
    c.fill(np.clip(1-abs(r-.96)/.05, 0, 1)*(al > 0), "#fff4b0", .75)
    for e in (-1, 1): c.solid(c.ellipse(x+e*6.7*s, y-11.3*s, 1.3*s, 2.1*s), SK, L, 1.3*s)
    m = c.poly(T([(-6.4, -13), (-6.3, -18), (-3.6, -21.6), (0, -22.6), (3.6, -21.6), (6.3, -18), (6.4, -13), (5.6, -8), (4.3, -4.2), (2, -2), (-2, -2), (-4.3, -4.2), (-5.6, -8)]), True)
    bp = lambda u, v, a, b, h: c.bump(x+u*s, y+v*s, a*s, b*s, h*s)
    b = bp(0, -10, 1.0, 2.6, 1.5)+bp(-3.4, -8.4, 2, 1.7, .8)+bp(3.4, -8.4, 2, 1.7, .8)-bp(-2.7, -12.2, 1.8, 1.1, 1.1)-bp(2.7, -12.2, 1.8, 1.1, 1.1)+bp(0, -18, 4.5, 3, .8)
    c.solid(m, SK, L, 6*s, bump=b)
    hr = "#4a260c"
    for e in (-1, 1):
        c.fill(c.stroke(T([(e*6.1, -16.2, .8), (e*6.5, -13.4, 1.5), (e*6.0, -10.6, .8)])), hr, .8)
        c.fill(c.stroke(T([(e*1.3, -13.2, .6), (e*3, -14, 1), (e*4.7, -13.2, .5)])), hr, .95)
        c.fill(c.stroke(T([(e*1.6, -11.9, .5), (e*2.8, -12.2, 1.0), (e*4, -11.7, .5)])), "#2a1206")
    c.fill(c.stroke(T([(-1.3, -8.2, .5), (0, -7.8, .7), (1.3, -8.2, .5)])), "#8a4c18", .7)
    c.fill(c.stroke(T([(-3.4, -6, .7), (-1.4, -7, 1.5), (0, -6.7, 1.1), (1.4, -7, 1.5), (3.4, -6, .7)])), hr)
    c.fill(c.poly(T([(-1.9, -4.7), (0, -5), (1.9, -4.7), (2.1, -2.4), (0, 1.3), (-2.1, -2.4)]), True), hr)
    c.fill(c.stroke(T([(-1.2, -5.5, .4), (0, -5.3, .6), (1.2, -5.5, .4)])), "#c87a3a")
    c.fill(c.blur(kb*np.exp(-((c.X-x)/(12*s))**2-((c.Y-y-1)/(4*s))**2), .4), "#fff0a0", .3)
for t in np.linspace(1.24, .19, 6): head(t)
glow(95, 135, 70, 40, (.20, .13, .03), .45)

# ---- oturan adam (arkadan) ----
CO = [(0, "#0c0a0a"), (.35, "#2a2420"), (.6, "#4d4032"), (.82, "#8a6c42"), (1, "#d9aa62")]
c.mul(c.blur(c.ellipse(178, 207, 34, 7), 2.5), .3)
# tabure
for x, y in ((165, 208), (190, 209), (177, 203)): c.solid(c.stroke([(177+(x-177)*.6, 180, 3), (x, y, 2.2)]), [(0, "#120a05"), (.6, "#5a381a"), (1, "#c08a48")], L, 1.5)
c.solid(c.ellipse(177, 180, 19, 6.5), [(0, "#1c0d07"), (.6, "#6a3818"), (1, "#c8874a")], L, 4)
# bacaklar piyanoya dogru
for q, y in (([(170, 178, 15), (155, 173, 13), (147, 176, 11), (146, 190, 9), (147, 203, 7.5)], 1), ([(182, 181, 16), (166, 180, 14.5), (157, 184, 12), (156, 197, 9.5), (157, 210, 8)], 0)):
    c.solid(c.stroke(q), [(0, "#090808"), (.5, "#2c2521"), (.85, "#6a5234"), (1, "#a88350")], L, 6, bump=c.noise(4, 2)*2)
    x, yy = q[-1][:2]; c.solid(c.poly([(x-14, yy+3), (x-10, yy-2), (x-3, yy-3), (x+5, yy-2), (x+5, yy+4), (x-12, yy+5)], True), [(0, "#060404"), (.7, "#2c1c10"), (1, "#c09050")], L, 3)
# ceket
bd = c.poly([(171, 119), (161, 123), (154, 131), (152, 144), (155, 160), (156, 176), (160, 186), (176, 189), (194, 187), (199, 180), (198, 164), (201, 148), (201, 134), (195, 125), (184, 119)], True)
fold = lambda pts, h, w: gauss(pts, w)*h
gauss = lambda pts, w: c.blur(c.stroke(pts, w), w*.6)
b = c.bump(166, 136, 8, 10, 3)+c.bump(191, 137, 8, 10, 3)-gauss([(178, 124), (178, 150), (177, 186)], 1.6)*2.4-gauss([(160, 164), (170, 170), (184, 171)], 2)*2-gauss([(198, 158), (188, 166), (178, 168)], 2)*2+c.noise(6, 4)*3
c.solid(bd, CO, L, 14, bump=b)
c.fill(gauss([(178, 128), (178, 150), (177, 188)], .8), "#0a0706", .6)
# sol kol tuslara dogru
c.solid(c.stroke([(161, 130, 13), (154, 142, 12), (149, 149, 10.5), (145, 141, 9), (143, 133, 7.5)]), CO, L, 6, bump=c.noise(3, 3)*2.4)
c.solid(c.stroke([(143, 134, 5.6), (141, 128, 6), (138, 123, 3.4)]), [(0, "#3a1d0f"), (.5, "#a86c42"), (.8, "#e6b07a"), (1, "#ffe6b8")], L, 3)
# sag kol: sandalye arkaligina uzanir
arm = c.stroke([(196, 131, 14), (204, 145, 13), (211, 156, 11), (220, 148, 8.5)]); c.mul(c.blur(c.shift(arm, -2, 2), 1)*bd, .5)
c.solid(arm, CO, L, 7, bump=c.noise(3, 3)*2.4)
# kolluk
bn = c.poly([(195.5, 142), (209.5, 135), (213.5, 142.5), (199.5, 150)])*arm; c.solid(bn, [(0, "#5c0e08"), (.5, "#b32a16"), (.8, "#e85a2c"), (1, "#ffb878")], L, 6)
c.fill(c.stroke([(203, 141, .7), (207, 145, .7)]), "#ffe9b0")
# boyun, bas, pecete
HD = [(0, "#40200f"), (.4, "#96603a"), (.65, "#d29a66"), (.85, "#f3c890"), (1, "#fff0cc")]
c.solid(c.stroke([(178, 104, 13), (178, 122, 15)]), HD, L, 6)
hd = c.poly([(178, 81), (169, 84), (164.5, 92), (165, 102), (169, 109.5), (178, 112), (187, 109.5), (191, 102), (191.5, 92), (187, 84)], True)
for e in (-1, 1): c.solid(c.ellipse(178+e*13.4, 100, 2.1, 4, e*8), HD, L, 2)
c.solid(hd, HD, L, 11)
hr = c.poly([(164.6, 95), (169, 98.5), (178, 96.5), (187, 98.5), (191.4, 95), (191, 103), (187, 110), (178, 112.5), (169, 110), (165, 103)], True)
c.solid(hr, [(0, "#3a3028"), (.45, "#8f8069"), (.8, "#d8c49a"), (1, "#fff3d2")], L, 5, bump=c.noise(1.6, .5)*2.4)
for i in range(9): c.fill(c.stroke([(168+i*2.4, 97.5, .3), (168.8+i*2.2, 91-1.5*(i%2), .25)]), "#cdb892", .5)
NP = [(0, "#6c5a48"), (.4, "#b8a88a"), (.7, "#efe3c2"), (1, "#fffdf0")]
np_ = c.poly([(166, 113), (178, 117), (190, 113), (199, 122), (193, 129), (184, 131), (178, 147), (171, 131), (162, 129), (157, 121)], True); c.mul(c.blur(c.shift(np_, -1.5, 2.5), 1)*bd, .4)
c.solid(np_, NP, L, 5, bump=c.noise(4, 2)*3-gauss([(166, 118), (176, 124), (178, 140)], 1.4)*2-gauss([(190, 118), (181, 124), (178, 138)], 1.4)*2)
kn = c.ellipse(178, 122, 4.4, 3.8); c.mul(c.blur(c.shift(kn, -1, 1.8), .7), .5); c.solid(kn, NP, L, 3)

# ---- sandalye ve kirazlar ----
WD = [(0, "#160a04"), (.4, "#5a2e10"), (.7, "#a8662a"), (1, "#ffd48a")]
sx, sy = 243, 176
c.mul(c.blur(c.ellipse(232, 214, 30, 6), 2.5), .3)
for q in ([(226, 178, 3.4), (222, 194, 3), (219, 210, 2.6)], [(243, 172, 3), (243, 190, 2.6), (243, 203, 2.2)]): c.solid(c.stroke(q), WD, L, 1.8)
bk = c.stroke([(225, 180, 3.6), (219, 162, 3.5), (217, 144, 3.6), (221, 131, 3.8), (231, 127, 3.8), (240, 132, 3.8), (243, 145, 3.5), (243, 160, 3.4), (244, 172, 3.4)])
ib = c.stroke([(227, 174, 2.4), (223.5, 158, 2.4), (224, 144, 2.4), (231, 138, 2.5), (237, 145, 2.4), (238, 158, 2.4), (239, 169, 2.4)])
c.solid(ib, WD, L, 1.6); c.solid(bk, WD, L, 2)
c.solid(c.ellipse(sx, sy+2.4, 26, 10.4, -3), WD, L, 3); st = c.ellipse(sx, sy, 25.6, 9.6, -3); c.solid(st, WD, L, 2.4)
cane = c.ellipse(sx, sy, 21.6, 7.4, -3); c.fill(cane, "#c89a54"); gx = (np.sin((c.X+c.Y*2.4)*2.1) > .55)|(np.sin((c.X-c.Y*2.4)*2.1) > .55); c.fill(cane*gx, "#8a5c28", .6)
for q in ([(262, 180, 3.6), (266, 198, 3.2), (269, 219, 2.8)], [(232, 183, 3.8), (230, 200, 3.4), (228, 221, 3)]): c.solid(c.stroke(q), WD, L, 1.8)
c.solid(c.stroke([(224, 197, 2), (232, 203, 2), (248, 204, 2), (266, 199, 2)]), WD, L, 1.2)
# el arkaligin ustunde
c.solid(c.stroke([(219, 148, 7), (222, 137, 7), (225, 130, 6)]), HD, L, 3.5)
for i, (u, v) in enumerate(((219.5, 135), (222.6, 135.8), (225.8, 136), (228.8, 134.6))): c.solid(c.stroke([(222+i*1.8, 126.5, 3), (u+1.4, 129.5, 3), (u+.6, v, 2.3)]), HD, L, 1.6)
# kirazlar
CH = [(0, "#2c0204"), (.35, "#7a0a0c"), (.65, "#cf2318"), (.88, "#ff6a40"), (1, "#ffd8b0")]
pr = [((234, 173), (244, 171), (241, 158)), ((250, 176), (258, 173), (257, 160)), ((239, 180), (247, 181), (249, 167))]
for a_, b_, s_ in pr:
    for x, y in (a_, b_):
        c.mul(c.blur(c.ellipse(x-2.6, y+2.6, 4.4, 1.9), .5), .3)
for a_, b_, s_ in pr:
    for x, y in (a_, b_):
        c.solid(c.ellipse(x, y, 3.7, 3.5), CH, L, 3.6); c.fill(c.ellipse(x+1.2, y-1.4, .8, .7), "#fff0d8", .9)
        c.fill(c.stroke([(x, y-2.9, .8), ((x+s_[0])/2-.8, (y+s_[1])/2-1, .7), s_+(1.1,)]), "#7a8a2c")
# kenarlar kararir
v = np.hypot((c.X-150)/190, (c.Y-118)/150); c.px *= np.clip(1.22-v**2*.75, .3, 1)[..., None]
c.save("lenin")
