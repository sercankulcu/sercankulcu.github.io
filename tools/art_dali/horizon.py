"""The Forgotten Horizon (1936) uzerine: Rosas kumsali, onde uc dansci, uzakta yuruyen beyazli kadin."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 226, seed=41); L = np.array([-.62, -.52, .58]); L /= np.linalg.norm(L); H = 86
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
# ---- gok, deniz seridi, bos kumsal ----
c.vgrad(0, H, [(0, "#5f95b4"), (.3, "#86b0bd"), (.6, "#b7cdc2"), (.85, "#e6e2c0"), (1, "#f8ecc4")])
s = c.noise(2.4, 46); c.fill(sm((s-.56)*5)*(c.Y < H-5)*(.35+.65*c.Y/H), "#fbf3dc", .5)
c.vgrad(H, 226, [(0, "#f0dca6"), (.10, "#e6c98c"), (.35, "#d6ae6c"), (.7, "#bd8d4e"), (1, "#8f6334")])
c.fill(((c.Y >= H)&(c.Y < H+5)).astype(float), c.ramp((c.Y-H)/5, [(0, "#7da6b0"), (.6, "#8fb8bc"), (1, "#c9d8c4")])); c.fill(((c.Y > H+.5)&(c.Y < H+5))*(c.noise(.4, 9) > .6), "#f2f3e2", .6)
c.fill(c.blur(((c.Y > H+5)&(c.Y < H+7.5)).astype(float), .4), "#b99c6c", .5)
Z = 60/np.maximum(c.Y-H+1, .5); c.px *= 1+((np.sin(Z*38+(c.noise(7, 26)-.5)*30)*.028*sm((c.Y-H-12)/16)+(c.noise(.45, 3.2)-.5)*.13+(c.noise(9, 40)-.5)*.10)*(c.Y > H+6))[..., None]

SKIN = [(0, "#5a3426"), (.32, "#a26d4e"), (.58, "#d8a680"), (.8, "#f3d3ac"), (1, "#fff0d4")]
HAIR = [(0, "#140c0a"), (.5, "#3a2218"), (.8, "#74492e"), (1, "#c08a58")]
CREAM = [(0, "#6f5f55"), (.3, "#b09b80"), (.55, "#e0cda4"), (.8, "#fbf0d0"), (1, "#ffffff")]
ROSE = [(0, "#5a2530"), (.3, "#9a4a4c"), (.55, "#cf8070"), (.8, "#f2b89a"), (1, "#ffe6cc")]
BLUE = [(0, "#2f3d54"), (.3, "#5d7590"), (.55, "#93adb9"), (.8, "#cfdcd6"), (1, "#fbfaec")]

class Fig:
    def __init__(f, x, y, k): f.x, f.y, f.k = x, y, k
    def T(f, p): return [(f.x+q[0]*f.k, f.y+q[1]*f.k)+tuple(w*f.k for w in q[2:]) for q in p]
    def S(f, p, smooth=True): return c.stroke(f.T(p), smooth=smooth)
    def P(f, p, smooth=True): return c.poly(f.T(p), smooth)
    def E(f, x, y, a, b, an=0): (X, Y), = f.T([(x, y)]); return c.ellipse(X, Y, a*f.k, b*f.k, an)
    def B(f, x, y, a, b, h, an=0): (X, Y), = f.T([(x, y)]); return c.bump(X, Y, a*f.k, b*f.k, h*f.k, an)
    def skirt(f, pts, seed, stops, n=9, origin=(0, -4), amp=.10):
        """Belden asagi acilan kivrimli etek."""
        m = f.P(pts); (ox, oy), = f.T([origin]); th = np.arctan2(c.X-ox, c.Y-oy); r = np.hypot(c.X-ox, c.Y-oy)
        g = np.random.default_rng(seed); w = sum(np.sin(th*g.uniform(n*.7, n*2.0)*1.6+g.uniform(0, 6.3)+.25*np.sin(r/(9*f.k)+g.uniform(0, 6)))*g.uniform(.5, 1) for _ in range(5))/3
        z = np.sign(w)*np.abs(w)**.8*r*amp*sm(r/(26*f.k)); c.solid(m, stops, L, 9*f.k, bump=c.blur(z, .3)); return m
    def arm(f, p):
        m = f.S(p); c.mul(c.blur(c.shift(m, 1.2, 1.4), .7), .8); c.solid(m, SKIN, L, 2.4*f.k)
        (x0, y0, w0), (x1, y1, w1) = p[-2], p[-1]; d = np.array([x1-x0, y1-y0]); d = d/np.hypot(*d); q = np.array([-d[1], d[0]])
        e = np.array([x1, y1]); h = np.maximum.reduce([f.S([tuple(e-d)+(2.9,), tuple(e+d*2)+(3.3,)], False)]+[f.S([tuple(e+d*1.8+q*o*.8)+(1.1,), tuple(e+d*l+q*o*1.5)+(.75,)], False) for o, l in ((-1.1, 4.6), (-.35, 5.8), (.35, 5.8), (1.1, 5))]+[f.S([tuple(e+q*1.1)+(1.2,), tuple(e+d*2.2+q*3)+(.8,)], False)])
        c.solid(h, SKIN, L, 1.5*f.k)
    def head(f, x, y, yaw, tilt, closed=False, bun=None, long=False):
        """yaw -1 sola, +1 saga; tilt derece."""
        a = np.radians(tilt); R = lambda u, v: (x+u*np.cos(a)-v*np.sin(a), y+u*np.sin(a)+v*np.cos(a)); Q = lambda p: [R(q[0], q[1])+tuple(q[2:]) for q in p]
        if bun: c.solid(f.E(*R(*bun), 3.6, 3.2), HAIR, L, 3*f.k)
        if long: c.solid(f.P(Q([(-5, -4), (-6.6, 3), (-6, 12), (-8, 20), (0, 18), (7, 21), (6, 11), (6.4, 2), (4.6, -4)])), HAIR, L, 4*f.k, bump=np.sin((c.X-f.x)*1.7)*.35)
        c.solid(f.P(Q([(-5.4, -2), (-5, -6.6), (-1.6, -8.8), (2.4, -8.6), (5.2, -6), (5.6, -1), (4.8, 2.6), (-4.6, 2.8)])), HAIR, L, 4*f.k)
        fc = f.P(Q([(-4.4+yaw*.7, -3.4), (-2.6+yaw, -5.6), (1.8+yaw, -5.6), (4.2+yaw*.7, -3.4), (4.5+yaw*.6, .4), (3.4+yaw*1.0, 4), (1.2+yaw*1.5, 6.6), (-1+yaw*1.5, 6.6), (-3.4+yaw*1.0, 4), (-4.5+yaw*.6, .4)]))
        c.solid(fc, SKIN, L, 4*f.k, bump=f.B(*R(yaw*2.2, 1), .9, 2.4, 1, tilt)+f.B(*R(yaw*1.5, 5.4), 1.6, 1.3, .6)); m = yaw*1.9
        c.fill(c.blur(f.E(*R(m+2.4, 2.4), 1.7, 1.2), .3)*fc, "#d7785e", .32); c.fill(c.blur(f.E(*R(m-2.4, 2.4), 1.7, 1.2), .3)*fc, "#d7785e", .32)
        for s in (-1, 1):
            if closed: c.fill(f.S(Q([(m+s*2-1.1, -.2, .5), (m+s*2, .4, .8), (m+s*2+1.1, -.2, .5)])), "#2a1510")
            else: c.fill(f.E(*R(m+s*2, 0), 1.2, .75, tilt), "#24130f"); 
            c.fill(f.S(Q([(m+s*2-1.3, -1.7, .45), (m+s*2, -2.3, .6), (m+s*2+1.3, -1.8, .45)])), "#4a2a1c", .85)
        c.fill(f.S(Q([(m*1.15+.5, .8, .4), (m*1.15+.7, 2.1, .7)])), "#a4684a", .6); c.fill(f.E(*R(m, 4.1), 1.3, .62, tilt), "#a8352f"); c.fill(f.S(Q([(m-1, 5, .35), (m+1, 5, .35)]), False), "#f0c09c", .6)
        c.solid(f.P(Q([(-5.4, -2.4), (-4.4, -7), (0, -8.9), (4.4, -7), (5.4, -2.4), (4+yaw*.6, -4), (1+yaw*2, -6), (-1+yaw*2, -6), (-4+yaw*.6, -4)])), HAIR, L, 2*f.k)
    def torso(f, sh, stops, lean=0, seed=2):
        """sh: omuz merkezi kaymasi; ten, sonra korsaj."""
        g = lambda p: [(a+lean*(-b/26), b) for a, b in p]
        c.solid(f.S([(lean*1.3, -34, 4.8), (lean, -26, 5.6)], False), SKIN, L, 2.4*f.k); c.mul(c.blur(f.E(lean*1.25+.6, -31, 3, 1.6), .4), .72)
        c.solid(f.P(g([(-9.6, -23), (-6, -26.4), (0, -27), (6, -26.4), (9.6, -23), (9, -18), (0, -15), (-9, -18)])), SKIN, L, 5*f.k)
        m = f.P(g([(-6.4, 2), (-6.4, -5), (-8, -13), (-9.2, -20), (-7, -22.4), (-3.6, -19), (0, -17.6), (3.6, -19), (7, -22.4), (9.2, -20), (8, -13), (6.4, -5), (6.4, 2)]))
        c.solid(m, stops, L, 7*f.k, bump=f.B(lean*.6-4, -14, 3.6, 3.6, 2)+f.B(lean*.6+4, -14, 3.6, 3.6, 2)+c.noise(2, .8)*.7)
        c.mul(c.stroke(f.T([(-6.6, 0, 1.4), (0, 1.6, 1.6), (6.6, 0, 1.4)])), .6)
def shade(x, y, l, w):
    c.fill(c.blur(c.poly([(x-w*.5, y-1), (x+w*.6, y-3), (x+l*.7, y+l*.08), (x+l, y+l*.18), (x+l*.6, y+l*.21), (x, y+3)], True), 1.1), "#7a5430", .50)

# ---- uzakta yuruyen kadin ----
f = Fig(62, 100.4, .262); shade(60, 114.6, 26, 5)
c.solid(np.maximum(f.S([(-3, 22, 6), (-12, 44, 3.6), (-20, 56, 3), (-24, 55, 2.6)]), f.S([(3, 22, 6), (12, 42, 4), (13, 58, 3), (18, 59, 2.8)])), SKIN, L, 1)
c.solid(f.P([(-7, -20), (7, -20), (6, -2), (12, 18), (18, 40), (6, 42), (-8, 39), (-24, 43), (-15, 18), (-6, -2)]), CREAM, L, 2, bump=np.sin(c.X*2.6)*.35)
c.solid(np.maximum(f.S([(-7, -20, 5), (-14, -4, 4), (-22, 8, 3.4)]), f.S([(7, -20, 5), (15, -6, 4), (24, -2, 3.4)])), SKIN, L, .8)
c.solid(f.S([(1, -34, 13), (-7, -29, 9), (-13, -20, 5)]), HAIR, L, 1.4); c.solid(f.E(3, -32, 5, 7), SKIN, L, 1.2); c.fill(f.S([(-3, -39, 5), (3, -40, 4)]), "#2c1a12")

# ---- soldaki dansci: kollari basinin ustunde ----
f = Fig(138, 124, .98); shade(138, 184, 62, 30)
for p in ([(-7, 48, 5.4), (-9, 58, 3.6), (-14, 62.4, 3)], [(6, 48, 5.4), (6, 59, 3.4), (3, 64.6, 3)]): c.solid(f.S(p), SKIN, L, 2)
for p in ([(-10, 60.4, 3.2), (-16, 63.4, 2.4)], [(6, 62, 3.2), (1.4, 65.6, 2.4)]): c.solid(f.S(p, False), BLUE, L, 1.2)
f.skirt([(-6, -1), (6, -1), (12, 14), (18, 34), (24, 50), (17, 55), (9, 51), (1, 57), (-8, 53), (-17, 58), (-27, 50), (-37, 47), (-29, 30), (-16, 13)], 3, BLUE)
f.arm([(5, -24, 5), (16, -36, 4.6), (13, -47, 3.6), (3, -54, 2.7)])
f.torso(0, BLUE, lean=-3); f.head(-5, -39, -.8, -10, closed=True, bun=(5.4, .5)); f.arm([(-12, -24, 5), (-21, -37, 4.6), (-18, -48, 3.6), (-9, -56, 2.7)])

# ---- ortadaki dansci: bir eli belinde, oburu etegini aciyor ----
f = Fig(191, 131, 1.14); shade(192, 206, 78, 36)
for p in ([(-6, 48, 5.6), (-6, 58, 3.6), (-9, 64, 3)], [(7, 48, 5.6), (9, 57, 3.6), (14, 61, 3)]): c.solid(f.S(p), SKIN, L, 2)
for p in ([(-6.4, 61.6, 3.2), (-11, 65.6, 2.4)], [(10.4, 59, 3.2), (16, 62, 2.4)]): c.solid(f.S(p, False), ROSE, L, 1.2)
f.skirt([(-6, -1), (6, -1), (15, 3), (27, 7), (34, 20), (39, 36), (36, 48), (27, 47), (19, 53), (9, 50), (1, 56), (-9, 51), (-18, 55), (-26, 48), (-22, 32), (-13, 13)], 9, ROSE, n=8)
f.torso(0, ROSE, lean=1.5); f.head(2, -39, .35, 7); f.arm([(-8.6, -24, 5.2), (-20, -13, 4.8), (-15, -5, 3.8), (-8, -1, 2.8)]); f.arm([(10.6, -24, 5.2), (18, -11, 4.8), (23, -2, 3.8), (27, 6, 2.8)])

# ---- sagdaki dansci: kumda oturur, geriye yaslanir ----
f = Fig(246, 183, 1.08); shade(244, 200, 44, 46)
f.arm([(9, -23, 5), (17, -12, 4.6), (20, 0, 3.6), (21, 12, 2.7)])
c.solid(np.maximum(f.S([(-46, 12, 5), (-56, 14, 3.4), (-61, 13, 3)]), f.S([(-40, 17, 5), (-50, 20, 3.4), (-55, 20, 3)])), SKIN, L, 2); c.solid(np.maximum(f.S([(-58, 13.6, 3.2), (-64, 11.6, 2.2)], False), f.S([(-52, 20.4, 3.2), (-58, 19, 2.2)], False)), CREAM, L, 1.2)
f.skirt([(-6, -3), (7, -3), (13, 4), (16, 13), (12, 20), (2, 21), (-8, 25), (-19, 23), (-30, 27), (-42, 23), (-50, 17), (-49, 9), (-38, 4), (-26, -3), (-15, -5)], 14, CREAM, n=7, origin=(4, -10), amp=.085)
f.torso(0, CREAM, lean=3); f.head(3.4, -39, -.7, 12, bun=(4.6, 3.4)); f.arm([(-6.4, -24, 5), (-18, -33, 4.6), (-23, -43, 3.6), (-27, -53, 2.7)])
c.mul(np.clip((c.Y-196)/50, 0, 1), .75)
c.save("horizon")
