"""The Ghost of Vermeer of Delft Which Can Be Used As a Table (1934 dolayi) uzerine: diz cokmus koyu figur, masa olan uyluk, sise, bardak, ayakkabi, degnek, duvarli yol."""
import numpy as np
from scipy.spatial import cKDTree
from kit import Canvas, SS, curve, rgb
c = Canvas(210, 284, seed=11); L = np.array([-.74, -.44, .5]); L /= np.linalg.norm(L)
VX, HZ = 139, 122  # kacis noktasi ve ufuk

# ---- alacakaranlik gogu ----
w = (c.noise(9, 70)-.5)*12
c.fill(np.ones_like(c.X), c.ramp((c.Y+w)/HZ, [(0, "#2c4560"), (.25, "#4a6a7c"), (.5, "#86968a"), (.72, "#c9b883"), (.9, "#efcb82"), (1, "#f7d28a")]))
cl = c.noise(4.5, 40); c.fill(np.clip((cl-.58)*3.2, 0, 1)*np.clip((100-c.Y)/40, 0, 1), "#e9c48c", .27)
c.fill(np.clip((.40-cl)*3, 0, 1)*(c.Y < 96), "#39495c", .16)

# ---- uzak tepeler ----
def hill(r, stops, haze):
    r = curve(r); m = c.poly(list(r)+[(r[-1][0], 150), (r[0][0], 150)]); z = c.noise(12, 16)*17+c.noise(3, 5)*3.4
    v = np.clip(c.light(z, L)*.8+.12, 0, 1); c.fill(m, c.ramp(v, stops)*(1-haze)+rgb("#cbb38c")*haze)
hill([(-4, 98), (24, 94), (52, 101), (92, 97), (120, 91), (150, 99), (182, 106), (214, 102)], [(0, "#4f5f78"), (.6, "#7f8289"), (1, "#c5a98a")], .32)
hill([(-4, 112), (60, 110), (100, 112), (128, 114), (150, 107), (172, 93), (192, 85), (214, 81)], [(0, "#373a4c"), (.5, "#6e6258"), (.8, "#a48661"), (1, "#dcb67c")], .10)
hill([(-4, 118), (80, 117), (118, 119), (140, 121), (170, 118), (214, 114)], [(0, "#36342f"), (.6, "#75674a"), (1, "#b99c62")], .06)

# ---- yol ----
gr = (c.Y >= HZ).astype(float); d = 1/np.maximum(c.Y-HZ+4, 1)
g = 1+((c.noise(.8, 6)-.5)*.13+(c.noise(4, 26)-.5)*.2)[..., None]
c.fill(gr, np.clip(c.ramp((c.Y-HZ)/162, [(0, "#c9a874"), (.12, "#dcba82"), (.4, "#c79c66"), (.72, "#9d7249"), (1, "#5f4230")])*g, 0, 1))
for x0, x1 in ((112, 126), (186, 206)):  # teker izleri
    r = c.poly([(VX-.2, HZ+3), (VX+.2, HZ+3), (x1*1.0, 292), (x0, 292)]); c.fill(c.blur(r, .8)*gr*np.clip((c.Y-HZ)/60, 0, 1), "#7b5637", .28)

# ---- yolun iki yanindaki tas duvarlar ----
def wall(near, far, stops, seed):
    """near/far: (x, ust, alt). Taslar derinlikle kuculur."""
    (x0, t0, b0), (x1, t1, b1) = near, far; k = (c.X-x0)/(x1-x0)
    wob = np.interp(c.X[0], np.linspace(-10, 220, 60), np.random.default_rng(seed).uniform(-1, 1, 60))[None, :]
    H = (b0+(b1-b0)*k)-(t0+(t1-t0)*k); top = t0+(t1-t0)*k+wob*H*.018; bot = b0+(b1-b0)*k
    lo, hi = min(x0, x1), max(x0, x1); m = np.clip((c.Y-top)*SS*.7, 0, 1)*np.clip((bot-c.Y)*SS*.7, 0, 1)*(c.X >= lo)*(c.X <= hi)
    U = 150/np.maximum(abs(VX-c.X), 2)*4.2; V = np.clip((c.Y-top)/H, -.2, 1.2)*7
    q = np.random.default_rng(seed+1); P = np.array([(i+.5*(j % 2)+q.uniform(-.26, .26), j+.5+q.uniform(-.2, .2)) for i in range(-1, 60) for j in range(-1, 9)])
    dd, ii = cKDTree(P*[1, 1.25]).query(np.stack([U*1.0, V*1.25], -1), k=2); e = np.clip((dd[..., 1]-dd[..., 0])*3.4, 0, 1)
    tone = q.uniform(-.11, .11, len(P))[ii[..., 0]]; z = np.sqrt(e)*np.clip(H/60, .15, 1.4)*1.5+c.noise(2, 2)*.8
    v = np.clip(c.light(z, L)*.62+.18+tone, 0, 1)*(.45+.55*np.sqrt(e)); c.fill(m, c.ramp(v, stops)); return m, top, bot, H
ST = [(0, "#1f1c22"), (.35, "#544a48"), (.7, "#8f7c69"), (1, "#c5a883")]; SR = [(0, "#4a3428"), (.35, "#a07b55"), (.7, "#e0bb82"), (1, "#fbe3b0")]
lm, lt, lb, lh = wall((-4, 104, 232), (118, 119.4, 139), ST, 3)
rm, rt, rb, rh = wall((214, 108, 206), (154, 119, 139), SR, 8)
for m, t, h, s in ((lm, lt, lh, -1), (rm, rt, rh, 1)):  # ustteki yassi kapak taslari
    cap = m*np.clip((h*.085-(c.Y-t))*SS, 0, 1); c.fill(cap, "#e9c891" if s < 0 else "#ffe9b8", .62)
    c.mul(m*np.clip(1-abs(c.Y-t-h*.11)/(h*.035), 0, 1), .55)
c.fill(c.blur(lm+rm, 1)*np.clip(1-abs(c.X-136)/34, 0, 1)*(lm+rm), "#d0b083", .55)  # uzakta yumusar
sh = np.clip((lb+lh*.23-c.Y)/2, 0, 1)*(c.Y >= lb-.6)*(c.X < 118); c.fill(c.blur(sh, .7), "#3d2c34", .55)  # sol duvarin golgesi
c.mul(c.blur(((c.Y > rb-.6)*(c.Y < rb+rh*.03)*(c.X > 154)).astype(float), .5), .6)

# ---- yere dusen golgeler ----
def cast(p, a, r=1.6, s=True): c.fill(c.blur(c.poly(p, s), r)*gr*(1-rm), "#2a1a26", a)
cast([(44, 254), (80, 240), (110, 238), (160, 244), (216, 252), (216, 276), (150, 272), (96, 264), (56, 262)], .62, 2.6)
cast([(180, 247), (196, 248), (216, 252), (216, 256), (194, 252.5), (180, 251)], .5, .8)
cast([(26, 235), (60, 240), (90, 244), (90, 247), (58, 243.5), (26, 238)], .55, .7, False)

CL = [(0, "#0c0a12"), (.45, "#17141d"), (.68, "#2b2630"), (.86, "#5a4b47"), (1, "#c79a6c")]
def fold(p, w, h): return c.blur(c.stroke(p, w), w*.42)*h
SK = [(0, "#4a2a20"), (.45, "#a5714f"), (.75, "#dba678"), (1, "#ffe0ad")]
WD = [(0, "#24150d"), (.4, "#74502f"), (.7, "#bf9159"), (1, "#f9dba0")]
SHOE = [(0, "#0d0908"), (.45, "#3a2820"), (.75, "#7c5a42"), (1, "#e2b98a")]

# ---- degnek ----
cr = np.maximum(c.stroke([(27, 236, 3), (22, 146, 4.2)], smooth=False), np.maximum(c.stroke([(22, 148, 4), (17, 140, 3.2), (15, 132, 2.8)]), c.stroke([(22, 148, 4), (26.5, 140, 3.2), (28, 131, 2.8)])))
c.solid(cr, WD, L, 2, bump=c.noise(4, .5)*.4); c.solid(c.stroke([(19.6, 150.5), (24.6, 150)], 2, False), SHOE, L, 1)
bar = c.stroke([(10.5, 132.5, 4), (21, 131.4, 4.8), (32, 129.6, 4)]); c.solid(bar, WD, L, 2.2)

# ---- sag kol govdenin arkasinda ----
a2 = c.stroke([(99, 119, 17), (110, 133, 15), (114, 146, 13), (106, 157, 11), (96, 162, 9)])
c.solid(a2, CL, L, 8, bump=fold([(106, 146), (113, 143), (120, 146)], 2, 1.2)+fold([(105, 138), (112, 136), (118, 138)], 2, 1))

# ---- diz cokmus bacak: uyluk dik, baldir yerde ----
foot = c.poly([(50, 247), (41, 244), (33, 243), (28.5, 246), (28, 252), (31, 258), (36, 260), (41, 257), (50, 258)], True)
c.mul(c.blur(c.shift(foot, 1, 2.4), 1)*gr, .35); c.solid(foot, SHOE, L, 5)
c.fill(c.stroke([(28.6, 247, 1.4), (28.6, 252, 2), (32, 258.4, 1.8), (36.4, 260, 1.2)]), "#c79a6a", .8)
sock = c.stroke([(58, 251.6, 11), (46, 251.6, 9)]); c.solid(sock, [(0, "#1c1416"), (.5, "#5a3a34"), (1, "#c58a66")], L, 5)
leg = np.maximum(c.stroke([(92, 246, 21), (76, 249, 20), (62, 251.4, 15), (54, 252, 12.5)]), c.poly([(61, 186), (60, 204), (66, 222), (75, 240), (84, 254), (96, 257), (105, 250), (104, 236), (101, 218), (103, 196), (100, 186)], True))
b = sum(fold(*f) for f in [([(62, 214), (76, 224), (92, 226)], 3, 2.2), ([(70, 232), (82, 238), (98, 238)], 3, 2.4), ([(88, 210), (98, 222), (103, 236)], 3, 2), ([(66, 246), (72, 251), (76, 257)], 2.4, 1.6), ([(80, 243), (84, 249), (86, 256)], 2.6, 1.6)])-c.bump(78, 241, 12, 2.6, 3, 10)
c.mul(c.blur(c.shift(leg, 0, 2), .9)*gr, .3); c.solid(leg, CL, L, 11, bump=b+c.noise(4, 4))

# ---- masa olan uzanmis bacak ----
def turned(x, prof, stops):  # tornali ayak: (y, yaricap)
    p = curve(prof); m = c.poly([(x-r, y) for y, r in p]+[(x+r, y) for y, r in p[::-1]])
    R = np.interp(c.Y, p[:, 0], p[:, 1]); u = np.clip((c.X-x)/np.maximum(R, .4), -1, 1); slope = np.gradient(R, axis=0)*SS
    n = np.stack([u, -slope*np.sqrt(1-u*u), np.sqrt(1-u*u)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    c.fill(m, c.ramp(np.clip((n@L)*.62+.33, 0, 1), stops)); return m
X0 = 181
turned(X0, [(184, 9), (196, 9.6), (204, 8.2), (212, 5.4), (218, 3.6), (221, 3.4), (222.6, 5.2), (224.4, 5.2), (226, 3.2), (229, 3.2), (234, 4.6), (238, 4.4), (243, 2.4), (246, 1.8), (249, 1.8), (250, 1.2)], CL)
c.solid(c.ellipse(X0, 249.6, 2.4, 1.2), CL, L, 1)
front = c.poly(list(curve([(92, 186), (130, 187.4), (166, 187), (184, 185), (192, 180)]))+list(curve([(192, 180), (193.4, 190), (189, 199), (178, 203), (160, 202), (136, 205), (114, 210), (92, 214)])))
top = c.poly(list(curve([(88, 176), (130, 172.6), (172, 170.8), (186, 172.4), (192.4, 177), (190, 183.4), (182, 186.6), (166, 188.2), (130, 188.8), (90, 188)])))
b = sum(fold(*f) for f in [([(104, 196), (120, 200), (136, 204)], 3, 2), ([(106, 206), (122, 205), (136, 200)], 2.6, 1.6), ([(166, 190), (171, 196), (172, 203)], 2.6, 1.8), ([(176, 189), (181, 195), (188, 196)], 2.4, 1.5), ([(146, 192), (152, 198), (154, 204)], 2.6, 1.4)])
c.mul(c.blur(c.shift(front, 0, 5), 2)*c.poly([(170, 200), (192, 200), (192, 214), (170, 214)]), .55)
c.solid(front, CL, L, 9, bump=b+c.noise(4, 4))
g = 1+((c.noise(1.2, 9)-.5)*.16)[..., None]
c.fill(top, np.clip(c.ramp((c.X-96)/96+(c.Y-180)/60, [(0, "#4d4247"), (.3, "#7d6a62"), (.7, "#94796a"), (1, "#a98971")])*g, 0, 1))
c.fill(c.stroke([(100, 188.6, .6), (130, 189, .9), (166, 188.4, 1), (182, 186.8, 1), (190.4, 183.4, 1), (192.6, 177.4, .7)]), "#e3b98a", .8)

# ---- govde ----
torso = c.poly([(73, 104), (62, 109), (54, 115), (51, 125), (55, 139), (59, 153), (60.5, 164), (59.6, 177), (58.6, 191), (59, 205), (71, 209.5), (87, 209.5), (100.6, 205), (101.6, 194), (101, 181), (99, 169), (98.4, 160), (102, 147), (107, 131), (106, 117), (98, 109), (87, 104)], True)
c.mul(c.blur(c.shift(torso, 6, 1), 2)*np.maximum(top, front), .4)
b = sum(fold(*f) for f in [([(62, 163), (74, 168), (90, 166)], 2.6, 1.8), ([(59, 156), (68, 162), (80, 163)], 2.4, 1.5), ([(99, 156), (92, 162), (84, 170)], 2.4, 1.5), ([(56, 128), (63, 138), (66, 150)], 2.6, 1.4), ([(103, 128), (97, 138), (95, 150)], 2.6, 1.4), ([(79, 126), (80, 146), (80, 164)], 1.6, -1), ([(60, 180), (68, 194), (80, 203)], 4, 2), ([(100, 176), (96, 192), (86, 204)], 4, 2)])
b += c.bump(66, 124, 8, 13, 3)+c.bump(94, 125, 8, 13, 3)+c.bump(69, 191, 10, 16, 1.6)+c.bump(92, 192, 10, 16, 1.4)-c.bump(80, 165, 24, 2, 1.8)+fold([(72, 172), (70, 188), (70, 206)], 2.6, 1.5)+fold([(80, 170), (81, 190), (80, 207)], 1.6, -1.2)+fold([(90, 172), (92, 188), (91, 206)], 2.6, 1.5)
c.solid(torso, CL, L, 17, bump=b+c.noise(4, 4))

# ---- sol kol ve degnege yaslanan el ----
hand = np.maximum.reduce([c.stroke([(28, 128, 6), (21, 126.4, 6.4), (14.6, 127.6, 5.6)])]+[c.stroke([(14.6+i*1.5, 127.6-i*.1, 2.5), (9.4+i*2.5, 131.4, 2.2), (8.2+i*2.9, 136.4+(1.6 if i in (1, 2) else 0), 1.4)]) for i in range(4)])
c.mul(c.blur(c.shift(hand, .8, 1.4), .6)*np.maximum(cr, bar), .5); c.solid(hand, SK, L, 3)
for i in range(3): c.fill(c.stroke([(13.6+i*1.5, 129.4, .3), (10.7+i*2.5, 132.4, .6), (9.7+i*2.9, 136, .5)]), "#5a3425", .7)
arm = np.maximum(c.stroke([(60, 118, 18), (51, 130, 16.5), (43, 141, 15), (38, 142, 13.5)]), c.stroke([(41, 141, 14.5), (34, 134, 12), (26.5, 128.4, 8.6)]))
c.mul(c.blur(c.shift(arm, 2.4, 1.6), 1.4)*torso, .5)
c.solid(arm, CL, L, 8, bump=sum(fold(*f) for f in [([(43, 128), (48, 134), (54, 137)], 2.2, 1.4), ([(37, 134), (41, 139), (48, 142)], 2.2, 1.5), ([(47, 122), (53, 128), (61, 130)], 2.2, 1.1), ([(33, 138), (37, 135), (40, 130)], 2, 1)])+c.noise(3, 3))
cuff = c.stroke([(28.6, 124.6, 2.4), (26.4, 128.4, 2.8), (25.6, 132, 2.2)]); c.solid(cuff, [(0, "#2c262c"), (.5, "#776a62"), (1, "#d8c3a0")], L, 1.2)

# ---- uzun sacli bas ----
HR = [(0, "#0e0808"), (.42, "#261611"), (.7, "#50301f"), (.88, "#8f5d38"), (1, "#e0aa6c")]
q = np.random.default_rng(5); lay = np.zeros_like(c.X); b = 0
def lock(s, end, w, ph):  # tepeden dogar, basin yuvarlagini izler, sonra dalgalanarak iner
    f = np.linspace(.12, 1, 7)*np.pi/2; t = np.linspace(.08, 1, 12)
    x = np.r_[80+s*14.6*np.sin(f), 80+s*(14.6+5.5*np.clip(t*1.2, 0, 1))+np.sin(t*12+ph)*(.4+2*t)*np.minimum(t*4, 1)]
    y = np.r_[80-16.4*np.cos(f), 80+t*(end-80)]; return list(zip(x, y, w*np.r_[np.linspace(.35, 1, 7), 1-.8*np.clip((t-.5)/.5, 0, 1)**1.4]))
cap = c.poly([(80, 61.6), (71, 64), (65, 70.5), (63.6, 80), (64.6, 90), (68, 97), (80, 101), (92, 97), (95.6, 90), (96.4, 80), (95, 70.5), (89, 64)], True)
hair = cap.copy(); locks = [lock(u, 128-9*abs(u)**2+q.uniform(-4, 4), 4.3, u*2.2+q.uniform(-.35, .35)) for u in np.linspace(-1, 1, 21)]
for k in locks:
    hair = np.maximum(hair, c.stroke(k))
    k = np.array(k); b = np.maximum(b, c.blur(c.stroke(np.column_stack([k[:, 0], k[:, 1], k[:, 2]*.4])), .55)*1.7)
c.mul(c.blur(c.shift(hair, 2, 2.4), 1.6)*np.maximum(torso, arm), .45)
c.solid(hair, HR, L, 10, bump=b)

# ---- sise ve bardak ----
def vessel(x, y, prof, col, a):  # saydam cam: arkasi gorunur
    p = curve(prof, n=8); m = c.poly([(x-r, y-h) for h, r in p]+[(x+r, y-h) for h, r in p[::-1]]); m = np.maximum(m, c.ellipse(x, y, prof[0][1], prof[0][1]*.32))
    R = np.interp(y-c.Y, p[:, 0], p[:, 1]); u = np.clip((c.X-x)/np.maximum(R, .4), -1, 1); return m, u
tm = np.maximum(top, front)
for x, l, w0 in ((140, 34, 7), (170, 18, 5)): c.mul(c.blur(c.poly([(x-2, 177.6), (x+l, 180), (x+l, 180+w0*.6), (x, 183.4)]), .7)*top, .42)
m, u = vessel(136, 181, [(0, 7.2), (3, 7.6), (15, 7.6), (20, 6.4), (24.5, 3), (29, 2.2), (36, 2.1), (38, 2.7), (39.6, 2.6)], 0, 0)
c.fill(m, c.ramp(np.abs(u)**1.6, [(0, "#4f7258"), (.6, "#27473a"), (1, "#0c1d1a")]), .84)
wine = m*(c.Y > 166); c.fill(wine, c.ramp(abs(u-.35), [(0, "#a33a2c"), (.5, "#5c1a1c"), (1, "#260c12")]), .88); c.fill(m*c.ellipse(136, 166, 7.4, 1.7), "#c4603f", .8)
c.fill(c.blur(c.stroke([(131.6, 178), (131.5, 165), (133, 160)], 1.4), .25)*m, "#fff2cc", .9); c.fill(c.blur(c.stroke([(142, 177), (142, 164)], .9), .2)*m, "#d9c08c", .5); c.fill(c.stroke([(134.8, 155), (134.8, 145)], .8)*m, "#f4e6bd", .8)
c.solid(c.poly([(134.2, 141.6), (137.8, 141.6), (137.5, 138), (134.5, 138)]), WD, L, 1.3)
m, u = vessel(163, 181.6, [(0, 4.2), (6, 4.7), (13.5, 5.6)], 0, 0)
c.fill(m, "#dfe6cf", .30); c.fill(m*(c.Y > 174.4), c.ramp(abs(u-.35), [(0, "#c0452f"), (1, "#4a141a")]), .85); c.fill(c.ellipse(163, 174.4, 4.8, 1.2), "#d8704a", .85)
c.fill(m*np.clip((abs(u)-.76)*5, 0, 1), "#f3ecd0", .7)
o = c.ellipse(163, 168.1, 5.9, 1.7); c.fill(o*(1-c.ellipse(163, 168.1, 5.0, 1.05)), "#fff7dc", .9); c.fill(c.stroke([(159.8, 179.6), (159.4, 171.5)], 1, False), "#fffbe6", .85)
c.fill(c.ellipse(163, 181.8, 4.3, 1.3)*(c.Y > 181.8), "#f0d9ac", .6)

# ---- yerde yatan ayakkabi ----
s = c.poly([(136, 262), (135, 256), (138, 252.5), (144, 253), (150, 256), (158, 258), (165, 260), (168.6, 264), (166, 268), (156, 269.4), (146, 269), (138, 267.6)], True)
cast([(140, 266), (170, 262), (186, 266), (184, 271), (160, 274), (138, 271)], .65, 1)
c.solid(s, SHOE, L, 6, bump=c.bump(158, 262, 6, 4, 1.5)); c.fill(c.ellipse(142.6, 256, 6, 2.5, 14), "#e0b27e", .9); c.fill(c.ellipse(143, 256.4, 4.9, 1.7, 14), "#120a0a")
c.fill(c.stroke([(136.6, 266.6, 1.6), (146, 268.8, 1.6), (157, 269.2, 1.5), (166.6, 267.4, 1)]), "#a0744c", .9); c.fill(c.stroke([(149, 256, 1.2), (152, 259.6, 1.8), (152, 264, 1.2)]), "#8d6a4a", .7)
c.solid(c.poly([(136, 266), (142, 268), (142, 271.4), (136.4, 270)]), SHOE, L, 1.6)

c.mul(np.clip((c.Y-250)/46, 0, 1)*.6, .5); c.mul(np.clip((26-c.Y)/40, 0, 1), .75)
c.save("vermeertable")
