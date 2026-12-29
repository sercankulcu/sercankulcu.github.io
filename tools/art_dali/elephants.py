"""The Elephants (1948) uzerine: ince uzun bacakli iki fil, dikilitaslar, kizil gok, iki kucuk insan."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 228, seed=11); L = np.array([.62, -.42, .60]); L /= np.linalg.norm(L); H = 192
# gok: ustte koyu kirmizi, ufukta sari
wave = (c.noise(5, 60)-.5)*26
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave)/H, [(0, "#7d1710"), (.22, "#b5281a"), (.45, "#d9501f"), (.66, "#ee8a2c"), (.84, "#f8c04c"), (1, "#fde58a")]))
st = c.noise(1.6, 38); c.fill(np.clip((st-.60)*3, 0, 1)*(c.Y < H-14)*np.clip(1.1-c.Y/H, .15, 1), "#6a120f", .42)
st = c.noise(1.6, 34); c.fill(np.clip((st-.62)*3, 0, 1)*(c.Y < H), "#ffd37a", .42)
# uzak tepeler
for pts, col, col2 in (([(0, 183), (22, 179), (48, 184), (70, 181), (104, 187), (150, 189), (196, 186), (226, 180), (250, 183), (270, 178), (288, 181)], "#c46a3a", "#e9a04e"),
                       ([(0, 187), (30, 185), (62, 189), (110, 191), (180, 191), (214, 188), (246, 186), (288, 189)], "#8f4527", "#c87a3c")):
    m = c.poly(list(curve(pts))+[(288, 196), (0, 196)]); c.fill(m, c.ramp((c.X/288), [(0, col), (1, col2)]))
# ova
c.vgrad(H, 228, [(0, "#e2a552"), (.12, "#c98440"), (.45, "#9a5a2e"), (1, "#5c2f1c")]); c.px *= 1+((c.noise(.7, 7)-.5)*.26*(c.Y > H))[..., None]

HIDE = [(0, "#2a1a1a"), (.3, "#5d4540"), (.55, "#957868"), (.78, "#cfa988"), (1, "#ffe6b4")]
def elephant(cx, cy, k, face, trunk, ground, feet, seed, haze=0.):
    """Sola bakan fil, face=-1 ise saga; feet: her bacagin yere bastigi x kaymasi."""
    T = lambda p: [(cx+q[0]*k*face, cy+q[1]*k)+tuple(w*k for w in q[2:]) for q in p]
    before = c.px.copy(); allm = np.zeros_like(c.X); lx = L
    def paint(m, stops=HIDE, r=8, b=None, light=lx):
        nonlocal allm; c.solid(m, stops, light, r*k, bump=b); allm = np.maximum(allm, m)
    def leg(x0, xf, dark):
        g = (ground-cy)/k; ys = np.array([10, 24, 42, 64, 86, 107, 1.0*g]); ys[3:6] = 42+(g-42)*np.array([.26, .52, .77])
        zig = np.array([0, .5, -1.6, 1.8, -1.5, 1.3, 0]); xs = x0+(xf-x0)*((ys-10)/(g-10))**1.3+zig
        w = [11, 6.4, 2.9, 2.3, 2.1, 1.9, 1.8]; m = c.stroke(T(list(zip(xs, ys, w))))
        for x, y in list(zip(xs, ys))[2:6]: m = np.maximum(m, c.ellipse(*T([(x, y)])[0], 2.5*k, 3.1*k))
        m = np.maximum(m, c.poly(T([(xf-1.4, g-4), (xf+1.4, g-4), (xf+3.1, g+.8), (xf-3.1, g+.8)])))
        # uzun golge sola dusar
        fx, fy = T([(xf, g)])[0]; s = c.stroke([(fx, fy, 2.4*k), (fx-34*k, fy+4.6*k, 2.6*k), (fx-74*k, fy+10.5*k, 3.4*k)], smooth=False)
        c.fill(c.blur(s, .5)*np.clip(1.1-(fx-c.X)/(84*k), 0, 1), "#3a1712", .55)
        paint(m, [(a, b) for a, b in (HIDE if not dark else [(0, "#1f1214"), (.4, "#46302e"), (.7, "#7b5a4c"), (1, "#b98c68")])], 3)
    leg(-9, feet[1], True); leg(17, feet[3], True)
    body = c.poly(T([(-31, -21), (-36, -14), (-38.5, -4), (-34, 4), (-25, 7), (-20, 13), (-8, 16), (6, 17), (17, 15), (27, 15), (34, 7), (36, -4), (32, -16), (20, -23), (6, -25), (-8, -21), (-17, -19), (-24, -24)]), True)
    wr = c.noise(.6*k, 1.6*k)*.55*k+c.noise(4*k, 2.4*k)*2.2*k
    leg(-17, feet[0], False); leg(27, feet[2], False)
    # kuyruk
    paint(c.stroke(T([(35, -6, 2.6), (39, 4, 1.8), (38, 16, 1.4), (40, 24, 2.6)])), r=2)
    tm = c.stroke(T(trunk)); ring = np.sin(c.Y*2.6/k)*.22*k
    b = wr+c.bump(*T([(-30, -14)])[0], 7*k, 8*k, 5*k)+c.bump(*T([(26, 2)])[0], 9*k, 14*k, 5*k)+c.bump(*T([(-17, 6)])[0], 7*k, 10*k, 4*k)+c.bump(*T([(4, 2)])[0], 18*k, 12*k, 4*k)
    paint(np.maximum(body, tm), r=11, b=b+ring*(tm > .5))
    # agiz, disler, goz
    c.fill(c.stroke(T([(-34, 3.4, .6), (-30, 4.6, 1.2), (-25, 3, .5)])), "#2a1614", .8)
    paint(c.stroke(T([(-33, 1.5, 3), (-39, 6.5, 2.2), (-44, 7.5, .8)])), [(0, "#8a6a4a"), (.5, "#e8cfa0"), (1, "#fffbe6")], 1.6)
    ex, ey = T([(-31.5, -7)])[0]; c.fill(c.ellipse(ex, ey, 2.2*k, 1.5*k), "#2a1818", .55); c.fill(c.ellipse(ex, ey, 1.2*k, 1*k), "#0d0708"); c.fill(c.ellipse(ex+.4*k, ey-.4*k, .4*k, .4*k), "#ffe9c0")
    # kulak
    ear = c.poly(T([(-24, -19), (-15, -20), (-8, -14), (-6, -4), (-10, 6), (-15, 11), (-19, 5), (-23, -3), (-25, -11)]), True)
    c.mul(c.blur(c.shift(ear, -2.2*k, 2.2*k), 1.1*k)*body, .32); paint(ear, r=2.6, b=wr*.8+c.bump(*T([(-15, -5)])[0], 5*k, 9*k, -3.2*k)+c.bump(*T([(-19, -12)])[0], 4*k, 5*k, 2*k))
    e = c.stroke(T([(-24, -19), (-15, -20), (-8, -14), (-6, -4), (-10, 6), (-15, 11), (-19, 5), (-23, -3)]), .7*k); c.fill(e, "#3a2422", .55)
    # ortu
    cl = c.poly(T([(-7, -22.5), (4, -26), (19, -24.5), (24, -21), (24.5, 0), (9, 3.4), (-6, 1.5)])); 
    paint(cl, [(0, "#3d0d12"), (.5, "#96222a"), (.8, "#d2513c"), (1, "#ffb070")], 9, wr*.9)
    for y, a in ((-1.6, .95), (-5, .5)): c.fill(c.stroke(T([(-6, y+2, 1.3), (9, y+3.6, 1.3), (24, y, 1.3)]))*cl, "#eebf5a", a)
    # dikilitas: sirtin biraz ustunde yuzer
    c.mul(c.blur(c.ellipse(*T([(7, -23.5)])[0], 9*k, 1.8*k), .7), .4)
    O = lambda p: T([(x+7, y-28.5) for x, y in p]); rt = 1 if face > 0 else -1
    lit, drk = ([(0, "#a8785a"), (.6, "#e8bd8c"), (1, "#fff0c4")], [(0, "#4a2a2c"), (1, "#7e4e40")])
    s = rt; n = c.noise(1.5*k, .8*k)
    P1 = c.poly(O([(-1.4*s, 0), (7.6*s, -1), (4.9*s, -40), (-.9*s, -41)])); P2 = c.poly(O([(-1.4*s, 0), (-7*s, -1.4), (-4.6*s, -40.2), (-.9*s, -41)]))
    c.fill(P1, c.ramp(np.clip(n*.5+.35, 0, 1), lit)); c.fill(P2, c.ramp(n, drk))
    c.fill(c.poly(O([(-.9*s, -41), (4.9*s, -40), (.2*s, -48)])), "#fff2cc"); c.fill(c.poly(O([(-.9*s, -41), (-4.6*s, -40.2), (.2*s, -48)])), "#8d5a48")
    c.fill(c.poly(O([(-1.4*s, 0), (7.6*s, -1), (7.6*s, 1), (-1.4*s, 2)])), "#c08a62"); c.fill(c.poly(O([(-1.4*s, 0), (-7*s, -1.4), (-7*s, .4), (-1.4*s, 2)])), "#3c2022")
    allm = np.maximum.reduce([allm, P1, P2])
    if haze: c.fill(allm, "#f0a050", haze)

def person(x, y, h, arms, lean, col):
    p = lambda q: [(x+a*h, y+b*h)+tuple(w*h for w in r) for a, b, *r in q]
    s = c.stroke([(x, y, .9), (x-9, y+1.4, 1), (x-20, y+3, 1.2)], smooth=False); c.fill(c.blur(s, .3), "#3a1712", .6)
    m = np.maximum.reduce([c.stroke(p([(-.13, 0, .10), (-.05+lean*.5, -.45, .14)]), smooth=False), c.stroke(p([(.13, 0, .10), (.03+lean*.5, -.45, .14)]), smooth=False),
        c.stroke(p([(lean*.5, -.42, .22), (lean, -.78, .24)]), smooth=False), c.ellipse(x+lean*1.15*h, y-.93*h, .095*h, .11*h)]+[c.stroke(p([(lean, -.74, .09), (a, b, .07)]), smooth=False) for a, b in arms])
    c.fill(m, col)

elephant(92, 104, .80, -1, [(-36, -8, 11), (-43, 1, 8.5), (-49, 9, 7), (-57, 11, 5.6), (-63, 5, 4.6), (-64, -4, 3.6)], 200, [-22, -6, 31, 15], 3, .13)
elephant(198, 86, 1.0, 1, [(-36, -7, 12), (-42, 5, 9), (-44, 19, 7), (-42, 33, 5.4), (-45, 43, 4.2), (-51, 46, 3.2)], 207, [-24, -7, 30, 13], 5)
person(132, 213, 11, [(.34, -1.08), (-.30, -1.04)], .02, "#2c1214"); person(150, 210, 9.5, [(.36, -.62), (-.24, -.5)], .10, "#3a1816")
c.mul(np.clip((c.Y-208)/40, 0, 1), .6)
c.save("elephants")
