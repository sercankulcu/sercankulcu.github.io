"""Poetry of America, The Cosmic Athletes (1943) uzerine: hamle yapan mavi-kirmizi sporcu, sirti donuk akli adam, sise ve kara damla, saat kulesi, Afrika postu."""
import numpy as np
from kit import Canvas, SS, curve
from figure import Fig, V, folds, unit
W, HH, H = 230, 288, 116
c = Canvas(W, HH, seed=17); L = np.array([-.62, -.52, .58]); g = (c.Y > H).astype(float)
def cast(m, dx, dy, r, k, on=1.): c.mul(c.blur(c.shift(m, dx, dy), r)*k*on, .15)
# ---- kemer icinde gece gogu ----
n1 = c.noise(9, 34); n2 = c.noise(5, 14)
c.fill(np.ones_like(c.X), c.ramp(np.clip(c.Y/H+(n1-.5)*.34, 0, 1), [(0, "#0b0c1c"), (.38, "#1a1c36"), (.62, "#3a3f5c"), (.8, "#7d8490"), (.93, "#cfc9ae"), (1, "#ecdca8")]))
c.fill(np.clip((n2-.56)*3.4, 0, 1)*np.clip((H-8-c.Y)/40, 0, 1), "#54434e", .55); c.fill(np.clip((n1-.6)*4, 0, 1)*np.clip((c.Y-50)/40, 0, 1)*(1-g), "#f0e6c6", .5)
for pts, col, hz in (([(-4, 108), (18, 104), (34, 105), (52, 101), (70, 106), (92, 110), (110, 117), (-4, 118)], "#3d5474", .1), ([(150, 117), (168, 111), (186, 106), (200, 108), (214, 101), (232, 98), (232, 118)], "#2c4163", 0)):
    m = c.poly(pts, True)*(c.Y < H+1); c.solid(m, [(0, "#141d33"), (.6, col), (1, "#9fb0b8")], L, 4, bump=c.noise(5, 9)*4)
# ---- hardal rengi ova ----
c.vgrad(H, HH, [(0, "#dcb060"), (.1, "#cd973f"), (.42, "#b67c2c"), (.75, "#94601f"), (1, "#5f3a15")])
c.px *= 1+((c.noise(.7, 8)-.5)*.13*g+(c.noise(8, 26)-.5)*.2*g)[..., None]; c.fill(c.blur(c.ellipse(120, 176, 74, 44), 12)*g, "#eec676", .42)
# ---- kule: basamaklar, kesik piramit, kapi ----
TX, TB = 144, 124
for i in range(5): k = 4-i; c.fill(c.poly([(TX-26-k*5, TB-1-k*.2), (TX+26+k*4, TB-1-k*.2), (TX+30+k*8, TB+3+k*2.1), (TX-32-k*9, TB+3+k*2.1)]), ("#d6ae62", "#8d6630")[i % 2], .9)
c.fill(c.blur(c.poly([(TX+18, TB-2), (TX+27, TB-3), (232, 130), (232, 141)]), 1)*g, "#3c2412", .6)
nn = c.noise(1.2)*.3+c.noise(.6, 3)*.22
c.fill(c.poly([(TX-27, TB-1), (TX-13, 28), (TX-4, 25), (TX-15, TB+2)]), c.ramp(nn+.32, [(0, "#4a4023"), (1, "#a59052")]))
c.fill(c.poly([(TX-15, TB+2), (TX-4, 25), (TX+16, 26), (TX+27, TB)]), c.ramp(nn+.1+(TB-c.Y)/420, [(0, "#1d1812"), (1, "#5c4c33")])); c.fill(c.stroke([(TX-15, TB+2), (TX-4, 25)], .8, False), "#c3ab6a", .7)
c.fill(c.poly([(TX, TB+1), (TX+1.6, 104), (TX+12, 104.4), (TX+13, TB+.6)]), "#0c0909"); c.fill(c.poly([(TX+3.4, TB+.6), (TX+4, 112), (TX+9.4, 112), (TX+9.8, TB+.4)]), "#ddb873"); c.fill(c.poly([(TX+4, 112), (TX+9.4, 112), (TX+9.5, 117), (TX+3.8, 117)]), "#e9e2c4")
CX, CY = TX+6, 41; ck = c.ellipse(CX, CY, 9.6, 10); cast(ck, 1.4, 1.6, .8, .6); c.fill(ck, "#d9d3b6"); c.fill(c.ellipse(CX, CY, 6.2, 6.6), "#8d929a"); c.solid(c.ellipse(CX, CY, 6.2, 6.6), [(0, "#3b414d"), (.6, "#7f8893"), (1, "#dfe5e6")], L, 5)
c.fill(np.maximum.reduce([c.stroke([(CX+np.sin(a)*7.2, CY-np.cos(a)*7.6), (CX+np.sin(a)*8.8, CY-np.cos(a)*9.2)], .8, False) for a in np.arange(12)*np.pi/6]), "#2a1d18"); c.fill(np.maximum(c.stroke([(CX, CY), (CX-3.8, CY+2)], 1.1, False), c.stroke([(CX, CY), (CX+2.4, CY-5)], .8, False)), "#14100f")
# ---- saatten sarkan Afrika postu ----
af = [(.30, .03), (.42, .02), (.50, .04), (.56, .10), (.66, .12), (.74, .10), (.82, .14), (.86, .26), (.93, .39), (.98, .44), (1.1, .42), (1.04, .54), (.92, .68), (.88, .79), (.90, .91), (.80, 1.03), (.75, 1.15), (.65, 1.27), (.54, 1.31), (.49, 1.2), (.44, 1.0), (.47, .86), (.40, .73), (.39, .62), (.30, .58), (.14, .61), (.03, .52), (-.03, .40), (.02, .26), (.13, .13)]
A = [(CX-13.6+x*25, 58+y*31) for x, y in af]; m = c.poly(A, True); m = np.maximum(m, c.stroke([(CX, CY+5, .8), (CX-.6, 54, .9), (CX-2, 58, 3), (CX-3, 62, 6)])); cast(m, 3, 3, 1.4, .7)
fd = np.sin((c.X-CX)*.95+np.sin(c.Y*.16)*1.7)*.75*np.clip((c.Y-52)/16, 0, 1)
c.solid(m, [(0, "#3a200f"), (.35, "#81551f"), (.6, "#b98a38"), (.85, "#e6c46f"), (1, "#fff0ba")], L, 2.8, bump=fd); c.fill(np.maximum(c.stroke([(CX-10, 77, .7), (CX-10.4, 82, 1.2)]), c.ellipse(CX-10.4, 84, 1.3, 2)), "#f1ecd6")
# uzakta uc kucuk insan
for x, y in ((24, 134), (120, 141), (131, 131)): c.fill(c.stroke([(x, y, .8), (x+9, y+.8, .4)], smooth=False), "#51330f", .7); c.fill(c.stroke([(x, y-5.6, 1.1), (x, y, 2)], smooth=False), "#efe3c0"); c.fill(c.ellipse(x, y-6.8, .9, 1), "#6b4426")
rg = np.random.default_rng(4)
for i in range(9): x, y = rg.uniform(6, 222), rg.uniform(160, 276); c.fill(c.stroke([(x, y+.5, 1.2), (x+5, y+1, .5)], smooth=False), "#4a2c0f", .6); c.fill(c.ellipse(x, y, 1.4, .9), "#e6c27c")
def ground(p, a=.6, r=1.3): c.fill(c.blur(c.poly(p, True), r)*g, "#2c1708", a)
# ---- oturan adam ve direk: orta uzakta, sirti donuk ----
SK = [(0, "#2c140a"), (.35, "#7a4526"), (.6, "#b9794a"), (.85, "#e6b480"), (1, "#ffe6bd")]; HR = [(0, "#120806"), (.6, "#3d2114"), (1, "#80502c")]
WT = [(0, "#40382f"), (.35, "#8d8271"), (.62, "#c9bfa8"), (.85, "#f1ead6"), (1, "#ffffff")]
ground([(190, 199), (212, 197), (232, 203), (232, 209), (206, 208)]); c.fill(c.stroke([(219.5, 201, 1), (232, 203, .8)], smooth=False), "#2c1708", .6)
f = Fig(c, L); h = 68; pv = V(205, 196, 0)
f.mat("ten", SK); f.mat("sac", HR, lambda p: np.sin(p[:, 0]*2.2+np.sin(p[:, 1]*2))*np.sin(p[:, 1]*2.3)*.3); f.mat("bez", WT, lambda p: np.sin(p[:, 1]*1.5+p[:, 0]*.8)*.35)
f.ball(pv+V(0, -2, 0), (5.6, 5, 7), "ten"); ch = f.bone(pv+V(0, -3, 0), pv+V(3.6, -19, 0), [5, 4.8, 6, 5.4], "ten", bow=(-1.8, 0, 0), flat=((1, .2, 0), .8)); f.ball(ch+V(0, 2, 0), (4.6, 5, 7.6), "ten", rot=14)
f.bone(ch, ch+V(3.4, -6, 0), [2.5, 2.2], "ten"); hd = ch+V(5.4, -9.4, 0); f.ball(hd, (3.9, 4.7, 3.6), "ten", rot=16); f.ball(hd+V(3.4, 1.6, 0), (1, 1.3, .8), "ten"); f.group(1.5); f.ball(hd+V(-1.2, -1.2, 0), (4.4, 4.9, 4.3), "sac", rot=20)
f.group(2); f.leg(pv+V(1, -1.6, 4), (.72, -.62, .2), (.42, .9, .1), h, "ten", front=(.6, -.6, 0)); kn = pv+V(1, -1.6, 4)+unit((.72, -.62, .2))*h*.243; an = kn+unit((.42, .9, .1))*h*.235; f.foot(an, (1, .15, .3), h, "ten")
f.group(2); f.leg(pv+V(1, -1.6, -4), (.86, -.36, -.2), (.7, .7, 0), h, "ten", front=(.5, -.8, 0)); f.group(2); f.bone(pv+V(-4, 0, 3), pv+V(9, -5.4, 5), [5.4, 5.6, 5], "bez"); f.ball(pv+V(-1, -.4, 0), (7.2, 5, 8.4), "bez")
f.group(2); sh = ch+V(1.6, 1.6, 6); el, wr = f.arm(sh, (.62, .8, .3), (.95, -.35, -.1), h, "ten"); f.draw()
hx, hy = 219.5, wr[1]-1; pole = c.stroke([(219.5, 28, 1), (219.5, 201, 1.5)], smooth=False); c.fill(c.shift(pole, .6, 0), "#241508", .7); c.fill(pole, "#d9cfb2")
f = Fig(c, L); f.mat("ten", SK); f.bone(wr, V(217, hy, 1), [1.4, 1.6], "ten")
for i in range(4): f.bone(V(217, hy-1.8+i*1.2, 2), V(221, hy-1.8+i*1.2, 1.4), [.8, .7], "ten")
f.draw()
# ---- beyaz bez yerde, iplerle kosesinden asili; ustunde kara damla ----
BX = 104
ground([(76, 252), (110, 246), (150, 250), (158, 262), (140, 280), (96, 282), (72, 268)], .5, 2)
for p in ([(82, 226), (75, 247)], [(167, 214), (138, 238)]): c.fill(c.stroke(p, .6, False), "#e9dcb4", .9)
cl = c.poly(list(curve([(75, 247), (84, 256), (96, 253), (108, 256), (122, 253), (131, 248), (138, 237)]))+list(curve([(138, 237), (141, 249), (149, 256), (160, 255)]))+list(curve([(160, 255), (152, 266), (142, 270), (138, 278), (126, 274), (114, 283), (104, 276), (92, 279), (88, 268), (79, 262), (75, 247)]))); cast(cl, 2, 3, 1.6, .55)
an = np.arctan2(c.Y-238, c.X-137); a2 = np.arctan2(c.Y-247, c.X-75); fo = np.sin(an*15)*1.5*np.clip(1-np.hypot(c.X-138, c.Y-240)/30, 0, 1)+np.sin(a2*13)*1.2*np.clip(1-np.hypot(c.X-75, c.Y-247)/28, 0, 1)+c.noise(4, 7)*3.4+np.sin(c.X*.5+c.Y*.9)*.3
c.solid(cl, [(0, "#4b4038"), (.35, "#9d907e"), (.6, "#d9ceb6"), (.85, "#f8f1df"), (1, "#ffffff")], L, 5, bump=fo)
# ---- soldaki sporcu ----
BL = [(0, "#050912"), (.28, "#143049"), (.52, "#2f7096"), (.76, "#69b4d3"), (.92, "#bfe6ee"), (1, "#ffffff")]; RD = [(0, "#1c0404"), (.3, "#6a130a"), (.55, "#bb2f14"), (.8, "#ec6233"), (.95, "#ffb07a"), (1, "#ffe6c4")]
TA = [(0, "#2a130a"), (.35, "#80492a"), (.6, "#c48757"), (.85, "#efc28f"), (1, "#fff0cf")]; FL = [(0, "#5a5148"), (.4, "#a79c8a"), (.7, "#e9e1cf"), (1, "#ffffff")]; LE = [(0, "#0a0504"), (.45, "#3a2012"), (.75, "#7b4a26"), (1, "#d79a5e")]
h = 168
ground([(14, 268), (30, 262), (60, 266), (100, 262), (150, 272), (120, 280), (60, 278)], .55, 2.4)
f = Fig(c, L); wrk = lambda p: folds(p, 11, .55, (.8, .5, 0), 3)
f.mat("mavi", BL, lambda p: folds(p, 12, .8, (.7, -.5, .2), 3)); f.mat("al", RD, wrk); f.mat("ten", TA); f.mat("tuy", FL, lambda p: (np.sin(p[:, 0]*2.1+p[:, 2])*np.sin(p[:, 1]*2.3+p[:, 0])*.45)); f.mat("deri", LE, lambda p: folds(p, 7, .3, (.3, 1, 0), 2))
pv = V(57, 190, 0); ax = unit((.36, -1, 0)); sx = unit((1, .36, .25)); fr = V(-.15, 0, 1); ch = pv+ax*42
# kalca ve bacaklar
f.k = 6; f.ball(pv+V(0, 1, 0), (13.4, 10, 9), "al", rot=-12); f.ball(pv+ax*8, (11.6, 9, 8), "al", rot=18)
kn1, an1 = f.leg(pv-sx*7+V(0, 4, 0), (-.50, .80, .42), (-.30, .95, -.12), h, "al", front=(-.35, -.1, 1), fat=1.06)
kn2, an2 = f.leg(pv+sx*7+V(0, 5, 0), (.52, .84, .30), (.84, .06, -.54), h, "al", front=(.3, .3, 1), fat=1.04)
f.group(2); f.foot(an1, (-.62, .22, .75), h, "ten", toes=True); f.bone(an1+V(1, -7, 0), an1, [4, 3.4], "ten")
# arkaya kalkan ayakta pabuc: tabani asagi, topuk yukarida
f.group(2); f.foot(an2, (.25, 1, -.1), h, "deri", up=(-.9, .2, .3)); f.bone(an2-unit((.84, .06, -.54))*2, an2+V(1, 1, 0), [4.2, 4.2], "deri")
# govde
f.group(7); f.ball(ch+V(0, 2, -1), (17, 15.4, 10.4), "mavi", rot=20); f.bone(pv+ax*9, ch-ax*4, [10.4, 10, 11.6, 12.6], "mavi", flat=((0, 0, 1), .72)); f.k = 3
for s in (-1, 1):
    f.ball(ch+sx*s*6.6+ax*4+V(0, 0, 5.6), (8.2, 6, 5.2), "mavi", rot=20+s*8); f.ball(ch+sx*s*11.6-ax*5+V(0, 0, -.6), (4.4, 10, 6), "mavi", rot=20-s*6)
    for j in range(3): f.ball(pv+ax*(13.5+j*7)+sx*s*3.5+V(0, 0, 8.2), (3.4, 3.3, 2.4), "mavi", rot=20)
f.k = 5; s1, s2 = ch-sx*17+ax*9, ch+sx*17+ax*9
f.bone(ch+ax*11, s1, [6, 5.4], "mavi"); f.bone(ch+ax*11, s2, [6, 5.4], "mavi")
e1 = f.bone(s1, s1+unit((-.62, -.72, .3))*29, [7, 7, 6, 4.6], "mavi"); w1 = f.bone(e1, e1+unit((.10, -1, .35))*17, [4.8, 5.6, 4.2], "mavi")
e2 = f.bone(s2, s2+unit((.75, .10, .65))*27, [7, 7, 6, 4.8], "mavi"); w2 = f.bone(e2, e2+unit((.62, -.62, .4))*13, [4.6, 4.8, 4], "mavi")
nk = f.bone(ch+ax*10, ch+ax*22, [6, 5], "mavi")
f.group(1.2)
for w, d in ((w1, unit((.10, -1, .35))), (w2, unit((.62, -.62, .4)))):
    f.ball(w+d*2, 5.6, "tuy")
    for i in range(26): q = rg.normal(size=3); q /= np.linalg.norm(q); f.ball(w+d*2+q*4.8, 2.1, "tuy")
hc = nk+V(3, -10, 2); f.group(2); f.ball(hc, (13.4, 14.6, 12), "deri", rot=14); f.ball(hc+V(-3, -2, -4), (14, 14, 9), "deri", rot=14); f.ball(hc+V(0, 0, 8), (10.6, 11.6, 13), "deri", rot=14, cut=True)
body = f.draw(hard=1.45)
# yirtiklar, dikis, kirmizi pantolondaki kara anahtar deligi
hook = ch+sx*13-ax*1+V(0, 0, 6)
for u, v in ((-7, 9), (4, 8), (-2, 0), (6, -9), (-6, -12), (9, 2)): q = ch+sx*u+ax*v; c.fill(c.ellipse(q[0]+.5, q[1]+.6, 2, 1.1, 25), "#d6eef0", .7); c.fill(c.ellipse(q[0], q[1], 1.7, .9, 25), "#081018")
a, b = pv-sx*7+V(-3, 10, 0), kn1+V(-3, -4, 0); t = lambda k: a*(1-k)+b*k
key = np.maximum(c.stroke([(*t(0)[:2], 1.6), (*t(.18)[:2], 5), (*t(.36)[:2], 1.6), (*t(.5)[:2], 1.6), (*t(.72)[:2], 5.4), (*t(1)[:2], 1.4)]), 0); c.fill(key, "#140506"); c.fill(c.stroke([(t(0)[0]-1, t(0)[1]), (t(.18)[0]-2.2, t(.18)[1]), (t(.4)[0]-.8, t(.4)[1])], .6), "#ffc79a", .5)
# mum: bas oyugunun icinde
hx, hy = hc[0], hc[1]; ho = c.ellipse(hx, hy, 10.4, 11.4, 14); c.fill(ho, "#0a0605", .72); c.fill(c.blur(c.ellipse(hx, hy-3, 5, 6), 2.4)*ho, "#c8691c", .75)
c.solid(c.poly([(hx-2, hy+1), (hx+2, hy+1), (hx+2.4, hy+8.6), (hx-2.4, hy+8.6)]), [(0, "#8a6a48"), (.6, "#efdcb4"), (1, "#fffdf0")], L, 1.8); c.fill(c.ellipse(hx, hy+8.8, 4.6, 1.5), "#b98f58"); c.fill(c.poly([(hx, hy-9), (hx+2, hy-3.4), (hx, hy), (hx-2, hy-3.4)], True), "#ffb63a"); c.fill(c.ellipse(hx, hy-2.8, 1, 2.1), "#fff8d2")
c.fill(c.stroke([(hx+np.sin(a)*11.2-2*np.cos(a)*0, hy-np.cos(a)*12.2) for a in np.linspace(-1.5, .9, 9)], .8), "#d9a468", .6)
# ---- sise, iplik ve kara damla ----
KX = hook[0]+7; k = .80; y = 212; c.fill(c.stroke([(KX, hook[1]+.6), (KX, y-54*k)], .8, False), "#f0e4c0"); c.solid(c.stroke([(hook[0]-2, hook[1]-1, 2.2), (KX+1.6, hook[1]+.4, 1.6)], smooth=False), [(0, "#0b0b0e"), (1, "#8a7a68")], L, 1)
pr = [(3.2, -55), (3.7, -53), (3.3, -51), (3.4, -47), (4.4, -40), (7.2, -33), (8.8, -26), (8.4, -20), (7.2, -14), (7.6, -8), (8.4, -3), (7.6, 0)]
q = curve(pr, False, 8); m = c.poly([(KX-a*k, y+b*k) for a, b in q]+[(KX+a*k, y+b*k) for a, b in q[::-1]]); cast(m, 2.4, 2, 1.4, .5)
rib = np.cos((c.X-KX)*1.6/k)*.3*k*((c.Y > y-36*k)*(c.Y < y-24*k)+(c.Y > y-15*k)*(c.Y < y-1*k)); c.solid(m, [(0, "#080303"), (.4, "#2a100a"), (.68, "#6a2c18"), (.88, "#b87350"), (1, "#fff0d8")], L, 6*k, bump=rib); c.fill(m*(c.Y < y-43*k), "#7e9c8c", .55); c.fill(c.poly([(KX-8.7*k, y-25*k), (KX+8.7*k, y-25*k), (KX+8*k, y-16*k), (KX-8*k, y-16*k)])*m, "#8f1d16", .55)
c.fill(c.blur(c.stroke([(KX-1.8*k, y-50*k, .7), (KX-2.2*k, y-41*k, .9), (KX-5*k, y-31*k, 1.3), (KX-5.2*k, y-21*k, 1.2), (KX-4.6*k, y-8*k, .9)]), .25)*m, "#fff6e2", .85)
c.solid(c.poly([(KX-4*k, y-55.4*k), (KX+4*k, y-55.4*k), (KX+4.3*k, y-52*k), (KX-4.3*k, y-52*k)]), [(0, "#4a3018"), (.6, "#c09a54"), (1, "#fff3c4")], L, 1.2)
DX = KX+4; dr = np.maximum(c.stroke([(KX, y-1, 9), (KX+.6, y+3, 7), (KX, y+9, 3.4), (KX+.8, y+16, 5), (KX+1.4, y+20, 6), (KX+1.8, y+25, 2.4), (KX+2.6, y+34, 1.8), (KX+3.2, y+42, 3), (DX, y+50, 9)]), c.poly([(DX-1.6, y+38), (DX-6, y+48), (DX-14, y+54), (DX-16.6, y+61), (DX-10, y+66), (DX+3, y+67), (DX+16, y+64), (DX+19, y+58), (DX+12, y+52), (DX+5, y+47), (DX+1.6, y+38)], True))
cast(dr, 2, 2, 1.2, .5); c.solid(dr, [(0, "#010101"), (.6, "#0d090b"), (.82, "#3b2d33"), (.94, "#a9939a"), (1, "#ffffff")], L, 6); c.fill(c.blur(c.stroke([(DX-11, y+58, .8), (DX-7, y+53.6, 1.8), (DX-2, y+49, .8)]), .4), "#f6eee8", .8)

# ---- sagdaki akli adam: sirti donuk, basini koluna dayamis ----
GR = [(0, "#17151a"), (.28, "#4b484c"), (.52, "#88847f"), (.74, "#c4beb0"), (.92, "#f2ecdc"), (1, "#ffffff")]
h = 156; ground([(158, 268), (176, 272), (196, 270), (232, 276), (232, 284), (180, 282)], .6, 2)
f = Fig(c, L); f.mat("ak", GR, lambda p: folds(p, 15, 1.5, (.62, .7, .2), 3.4)); f.mat("corap", GR, lambda p: folds(p, 8, .18, (0, 1, 0), 3)); f.mat("ten", TA); f.mat("kep", FL); f.mat("kosele", [(0, "#0a090a"), (.5, "#3a3636"), (.8, "#8b8680"), (1, "#f0ece0")])
pv = V(180, 194, 0); ax = unit((-.24, -1, -.06)); ch = pv+ax*40; f.k = 5
f.ball(pv+V(0, 0, -1), (13, 11, 9), "ak")
for s in (-1, 1): f.ball(pv+V(s*6, 5, 4), (7, 7.4, 6.4), "ak")
ka, aa = f.leg(pv+V(-7, 6, 0), (-.02, 1, -.12), (-.10, 1, .16), h, "ak", "corap", front=(-.2, 0, -1), fat=1.06)
kb, ab = f.leg(pv+V(7, 6, 0), (.12, .92, -.42), (-.34, .9, .42), h, "ak", "corap", front=(.3, 0, -1), fat=1.06)
f.group(2); f.foot(aa, (-.75, .25, -.45), h, "kosele"); f.foot(ab, (.5, .75, -.45), h, "kosele")
f.group(7); f.ball(ch+V(0, 1, 0), (17, 15.4, 10.4), "ak", rot=-10); f.bone(pv+ax*8, ch, [10.4, 10.4, 12, 14], "ak", flat=((0, 0, 1), .72)); f.k = 4
for s in (-1, 1): f.ball(ch+V(s*7.6, -3, 7), (6.4, 9, 4.6), "ak", rot=s*16); f.ball(ch+V(s*11, 8, 1), (5, 11, 7), "ak", rot=s*10)
s1, s2 = ch+V(-17, -8, 0), ch+V(17, -12, 0); f.k = 5; f.bone(ch+V(0, -11, 0), s1, [6.4, 6], "ak"); f.bone(ch+V(0, -11, 0), s2, [6.4, 6], "ak")
e2, w2 = f.arm(s2, (.20, 1, -.12), (.04, 1, -.42), h, "ak", fat=1.12); f.bone(w2-unit((.02, 1, -.42))*5, w2, [3.8, 4.2], "ak")
f.group(2); f.hand(w2, (-.05, 1, -.3), (-1, 0, 0), h, "ten", curl=.35, side=1)
nk = f.bone(ch+V(0, -12, 0), ch+V(-5, -22, -1), [6, 5.2, 5], "ten")
f.group(1.6)
for k_, a_ in ((ka, aa), (kb, ab)): q = k_+(a_-k_)*.10; e = unit(a_-k_); f.bone(q-e*1.6, q+e*1.2, [6.1, 6.6], "ak")
f.bone(w2-unit((.04, 1, -.42))*3, w2+unit((.04, 1, -.42))*.6, [4.4, 4.8], "ak")
# bas sola yatik; kol kalkar, bilek alnin altina girer
hd = ch+V(-9.6, -27.4, 0); f.group(3); f.ball(hd, (8.4, 9.6, 9), "ten", rot=-34); f.group(2); f.ball(hd+V(-1.4, -3, 1), (9.4, 9.2, 10), "kep", rot=-34); f.bone(hd+V(-9.4, 4, 4), hd+V(8, -6, 6), [2.4, 2.6, 2.4], "kep", bow=(0, 1, 5))
f.group(4); e1, w1 = f.arm(s1, (-.80, -.66, .1), (.55, -.60, -.55), h, "ak", fat=1.12, out=(-1, 0, 0)); f.group(2); f.hand(w1, (.85, -.45, -.4), (.3, .8, .2), h, "ten", curl=.3)
body2 = f.draw(hard=1.22)
for i in range(7): t = i/6; q = (hd+V(-9.4, 4, 0))*(1-t)+(hd+V(8, -6, 0))*t+V(0, np.sin(np.pi*t)*1, 0); c.fill(c.ellipse(q[0], q[1], .8, .9), "#3a3230", .9)
c.fill(c.stroke([(ch[0]+1, ch[1]-10, .7), (ch[0]+1.6, ch[1]+8, 1), (pv[0]-1, pv[1]-10, .7)]), "#2b2728", .45)
# beldeki cekmece
bx, by = pv[0]-9, pv[1]-13
WD = [("#7a5228", [(bx-9, by-2), (bx+8, by-4), (bx+11, by-1), (bx-7, by+1.4)]), ("#4a2d13", [(bx-7, by+1.4), (bx+11, by-1), (bx+10.6, by+7), (bx-6.6, by+10)]), ("#2b180a", [(bx-9, by-2), (bx-7, by+1.4), (bx-6.6, by+10), (bx-8.6, by+5.6)])]
m = c.poly([(bx-9, by-2), (bx+8, by-4), (bx+11, by-1), (bx+10.6, by+7), (bx-6.6, by+10), (bx-8.6, by+5.6)]); cast(m, 2, 3, 1.4, .7)
for col, p in WD: c.fill(c.poly(p), col)
c.fill(c.poly([(bx-7.2, by-1.2), (bx+7.4, by-3), (bx+9, by-1.4), (bx-6, by+.6)]), "#120a05"); c.px *= 1+((c.noise(.4, 5)-.5)*.3*m)[..., None]; c.fill(c.stroke([(bx-7, by+1.4), (bx+11, by-1)], .7, False), "#d29c58", .8); c.solid(c.ellipse(bx+2.4, by+4.2, 1.5, 1.4), [(0, "#3a2410"), (1, "#f2cd84")], L, 1.2)
# ---- omuzundan buyuyen kucuk sporcu ----
OL = [(0, "#0f1005"), (.32, "#474817"), (.56, "#85822c"), (.8, "#c9c062"), (1, "#fffbc4")]
f = Fig(c, L); f.mat("z", OL); f.mat("koyu", [(0, "#070708"), (.6, "#28272b"), (1, "#7b7672")]); h = 66; ph = V(196, 117, 6); f.k = 3
f.ball(ph, (4.6, 4.4, 3.8), "z"); cz = f.bone(ph, ph+V(-.6, -17, 0), [3.6, 3.4, 5, 5], "z", flat=((0, 0, 1), .75)); f.ball(cz, (6, 5.6, 4), "z", rot=-14)
for s in (-1, 1): f.ball(cz+V(s*2.6, 0, 2.6), (2.8, 2.4, 1.8), "z")
a, b = f.leg(ph+V(-2.4, 2, 0), (-.42, 1, .15), (.10, 1, -.3), h, "z", fat=1.1); f.foot(b, (-.3, .9, .2), h, "z"); a, b = f.leg(ph+V(2.4, 2, 0), (.28, 1, .2), (.36, 1, -.3), h, "z", fat=1.1); f.foot(b, (.3, .9, .2), h, "z")
el, wr = f.arm(cz+V(5.4, -3.4, 0), (.16, -1, .1), (-.16, -1, .05), h, "z", fat=1.15); f.hand(wr, (0, -1, 0), (0, 0, 1), h, "z", curl=.1); el, wr = f.arm(cz+V(-5.4, -2.4, 0), (-.85, .55, .1), (-.45, .9, .3), h, "z", fat=1.15); f.hand(wr, (-.2, 1, 0), (1, 0, 0), h, "z", curl=.3)
f.bone(cz+V(0, -4, 0), cz+V(-1.4, -9, 0), [2.2, 2], "z"); f.ball(cz+V(-2.6, -12.4, -.6), (3.2, 4.2, 3.6), "z", rot=-30)
f.group(3); f.bone(cz+V(1, 5, -2), s2+V(-3, 0, 5), [2.4, 3.4, 5, 7], "koyu", bow=(5, 0, 0)); f.draw()
eg = c.ellipse(199.5, 58, 6, 4.2, -24); c.solid(eg, [(0, "#4d566b"), (.5, "#aab6c4"), (.8, "#eaf0f0"), (1, "#ffffff")], L, 4)
# ---- kemerin disi: boyanmamis acik koseler ----
arch = np.where(c.Y < 112, np.clip((1-np.hypot((c.X-114)/110, (c.Y-114)/106))*110*SS*.5+.5, 0, 1), np.clip((110-abs(c.X-114))*SS+.5, 0, 1)); top = (c.Y < 112)*(1-arch)
iv = c.ramp(np.clip(.5+(c.noise(5, 9)-.5)*.55, 0, 1), [(0, "#c2ab7c"), (.5, "#dccca4"), (1, "#efe4c6")]); c.fill(top, iv); c.fill(np.clip(1-abs(np.hypot((c.X-114)/110, (c.Y-114)/106)-1)*110/1.1, 0, 1)*(c.Y < 112), "#7a5226", .8)
cu = np.zeros_like(c.X)
for s in (-1, 1):
    for x0, y0, r in ((100, 14, 8), (88, 10, 6), (105, 32, 6), (78, 6, 4), (108, 48, 4)): t = np.linspace(0, 10, 40); cu = np.maximum(cu, c.stroke([(114+s*(x0+np.cos(a)*r*(1-a/12)), y0+np.sin(a)*r*(1-a/12)) for a in t], .6, False))
c.fill(cu*top, "#a07a48", .5); c.mul(np.clip((c.Y-262)/60, 0, 1), .6)
c.save("poetry")
