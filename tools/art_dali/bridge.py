"""The Broken Bridge and the Dream (1945) uzerine: ucu kopuk basamakli kopru, dibinde uyuyan adam, basamaklarda goge karisan figurler."""
import numpy as np
from kit import Canvas, SS, curve
from figure import Fig, folds, unit
W, H = 288, 218; c = Canvas(W, H, seed=21); rng = np.random.default_rng(5); HZ = 151; L3 = unit((-.60, -.45, .60))

# ==== gok: kopru cevresinde soluk isik, kenarlarda gece ====
d = np.hypot((c.X-140)/205, (c.Y-126)/150)+(c.noise(7, 40)-.5)*.34
c.fill(np.ones_like(c.X), c.ramp(d, [(0, "#eef0c6"), (.22, "#d9e2ba"), (.45, "#a3bfae"), (.68, "#5b8388"), (.86, "#2a454f"), (1.05, "#0f1a20"), (1.3, "#06090c")]))
cl = c.noise(4, 30); m = np.clip((cl-.52)*4.5, 0, 1)*np.exp(-((c.X-30)/80)**2-((c.Y-52)/24)**2); c.fill(m, "#1b2f3a", .75)
c.px *= 1+((c.noise(.5, 5)-.5)*.05)[..., None]
# ==== uzak tepeler ve ova ====
for p, a, b in (([(-4, 146), (20, 143), (44, 147), (76, 145), (110, 149), (150, 146), (172, 140), (190, 138), (206, 142), (222, 145), (250, 141), (292, 146)], "#6d8278", "#93a088"), ([(-4, 149), (60, 148.5), (120, 150), (176, 146), (214, 148), (292, 149)], "#4c5f5c", "#7b7c60")):
    c.fill(c.poly(list(curve(p))+[(292, HZ+1), (-4, HZ+1)]), c.ramp((c.Y-138)/12, [(0, a), (1, b)]))
c.vgrad(HZ, H, [(0, "#4b5250"), (.05, "#7a704e"), (.14, "#c7a458"), (.38, "#e5bd66"), (.66, "#c28c40"), (.9, "#7c4f25"), (1, "#4a2d18")])
c.px *= 1+((c.noise(.7, 9)-.5)*.24*(c.Y > HZ))[..., None]; c.mul(np.clip((40-c.X)/60, 0, 1)*(c.Y > HZ)*.8, .45)
c.fill((c.Y > HZ)*np.clip((156-c.Y)/5, 0, 1)*np.clip((130-c.X)/60, 0, 1), "#2b3d46", .8)

# ==== kopru ====
BX = 118; top = lambda x: 85+np.where(x > BX, (x-BX)**2*.0029, (BX-x)*-.02)
edge = [BX+i*13.4 for i in range(14)]; st = []
for a, b in zip(edge[:-1], edge[1:]): st += [(a, float(top(a))), (b, float(top(a)))]
st.append((edge[-1], float(top(edge[-1]))))
arch = [tuple(q) for q in curve([(126, 172), (127, 145), (138, 123), (161, 110), (190, 110.5), (222, 125), (248, 149), (266, 178)], n=20)]
end = [(66, 86.5), (64.6, 90), (68, 94), (66.5, 98), (73, 104), (82, 113), (90, 126), (93, 142), (93, 173)]
F = end+[(126, 174)]+arch+[(292, 188), (300, 184)]+st[::-1]; front = c.poly(F); DV = np.array([15, -6.0])
c.fill(c.blur(c.poly([(92, 171), (127, 172), (182, 186), (268, 190), (300, 190), (300, 206), (236, 204), (160, 196), (110, 180)]), 2), "#3a2413", .62)   # yerdeki golge
STN = c.noise(2.4, 5)*.30+c.noise(.8, 1.4)*.18
def face(m, stops, v, k=1.): c.fill(m, c.ramp(np.clip(v+(STN-.24)*k, 0, 1), stops))
DK = [(0, "#120b08"), (.35, "#3b2415"), (.65, "#6f4a28"), (1, "#a97a42")]; LT = [(0, "#8a5524"), (.4, "#c98f3e"), (.7, "#ecc673"), (1, "#fff0b8")]
# kemerin ic yuzu (sagdaki, sola bakan parca)
A = np.array(arch); i0 = int(A[:, 1].argmin()); q = A[i0-10:]
face(c.poly(list(map(tuple, q))+list(map(tuple, (q+DV)[::-1]))), LT, .15+.62*np.clip((c.X-165)/80, 0, 1))
# basamaklarin ustu ve dikeyleri
for a, b in zip(edge[:-1], edge[1:]):
    y, y2 = float(top(a)), float(top(b)); face(c.poly([(a, y), (b, y), (b+DV[0], y+DV[1]), (a+DV[0], y+DV[1])]), LT, .62)
    face(c.poly([(b, y), (b, y2), (b+DV[0], y2+DV[1]), (b+DV[0], y+DV[1])]), DK, .3)
yB = float(top(BX)); face(c.poly([(66, 86.5), (BX, yB), (BX+DV[0], yB+DV[1]), (66+DV[0], 86+DV[1])]), LT, .66)
v = .40-.10*np.clip((c.X-120)/150, 0, 1)+.20*np.clip((c.Y-top(c.X))*-.12+1, 0, 1)
face(front, DK, v, 1.3)
# kopuk uc ve ayagin sola bakan aydinlik yuzu
E = np.array(end); E2 = np.array([(x+7+.2*(y-86)*(y < 126)+8*(y >= 126), y) for x, y in end]); face(c.poly(list(map(tuple, E))+[tuple(p) for p in E2[::-1]], False)*front, LT, .60)
c.fill(c.stroke([(*p, .9) for p in E2], smooth=False)*front, "#4a2c17", .5)
for a, b in zip(st[:-1], st[1:]): c.fill(c.stroke([(*a, .8), (*b, .8)], smooth=False), "#f3d58c", .75 if a[1] == b[1] else .25)
c.fill(c.stroke([(66, 86.5, .9), (BX, yB, .9)], smooth=False), "#f3d58c", .8)
def cracks(D):
    for i in range(9):
        x, y = rng.uniform(100, 122), rng.uniform(100, 165)
        for _ in range(5): x2, y2 = x+rng.uniform(-3, 3), y+rng.uniform(1, 5); D.line([x*SS, y*SS, x2*SS, y2*SS], fill=200, width=2); x, y = x2, y2
c.fill(c._draw(cracks)*front, "#1b0f08", .5)
# ayaga dayanmis kirik tas levhalar
c.mul(c.blur(c.poly([(82, 175), (104, 176), (112, 181), (84, 181)]), 1), .5); face(c.poly([(95, 140), (106, 143), (108, 175), (90, 175)]), LT, .55); face(c.poly([(106, 143), (109, 142), (112, 174), (108, 175)]), DK, .35); face(c.poly([(82, 162), (91, 165), (92, 177), (78, 176)]), LT, .72)

# ==== insanlar ====
SK = [(0, "#32170c"), (.35, "#8a5530"), (.65, "#d69f66"), (1, "#ffe6b8")]; BRN = [(0, "#120906"), (.35, "#4a2813"), (.65, "#8f572b"), (.88, "#cf955a"), (1, "#f6cf94")]
WRP = [(0, "#150c08"), (.4, "#4b2c1b"), (.75, "#8a5b3a"), (1, "#d3a878")]
PALE = [(0, "#4a3d2a"), (.35, "#a08c63"), (.65, "#dccb9c"), (1, "#fffbe2")]; GRN = [(0, "#090b07"), (.4, "#262d20"), (.75, "#626848"), (1, "#c0bd8a")]; HAIR = [(0, "#120a06"), (.6, "#4a2c16"), (1, "#a4743c")]
FEA = [(0, "#29231c"), (.4, "#776a55"), (.75, "#c7bb98"), (1, "#fbf6da")]; RED = [(0, "#3d0905"), (.5, "#b32a16"), (1, "#f58a5c")]; GLD = [(0, "#4a2f12"), (.5, "#b98a3e"), (1, "#f6dc94")]
def fig(h, light=L3):
    f = Fig(c, light, 2); u = h/60; fo = lambda a: (lambda p: folds(p, 3*u, a*u, (0, 1, 0), 3))
    for n, s, a in (("skin", SK, 0), ("brown", BRN, 0), ("pale", PALE, 0), ("green", GRN, .8), ("cream", PALE, .35), ("wrap", WRP, .35), ("hair", HAIR, 0), ("feather", FEA, .2), ("red", RED, 0), ("gold", GLD, 0)): f.mat(n, s, fo(a) if a else None)
    return f
def man(hip, h, up, face, legs, arms, body="skin", dress=None, hem=.16, hat="hair", look=None, f=None, fat=.86, wings=False, sway=(0, 0, 0), skirt=0):
    f = f or fig(h); hip = np.array(hip, float); up = unit(up); F = np.array(face, float); F = unit(F-up*(F@up)); R = np.cross(up, F); u = h/150; t = body if dress == "wrap" and skirt else dress or body
    f.group(3*u+.8); nk = hip+up*h*.305; f.bone(hip, hip+up*h*.14, [8*u*fat, 6.6*u*fat], t, flat=(F, .8)); f.bone(hip+up*h*.12, nk-up*3*u, [7*u*fat, 9.6*u*fat, 7*u*fat], t, flat=(F, .72)); f.bone(nk-up*4*u-R*11*u, nk-up*4*u+R*11*u, [4*u, 4.8*u, 4*u], t); f.bone(hip-R*4.5*u, hip+R*4.5*u, [7.8*u*fat, 7.8*u*fat], t)
    for i, l in enumerate(legs):
        kn, an = f.leg(hip+R*(5.5*u*fat if i else -5.5*u*fat), l[0], l[1], h, body, front=l[2] if len(l) > 2 else F, fat=fat); f.foot(an, l[3] if len(l) > 3 else F, h*.80, body)
        if dress and hem: q = hip+R*(5.5*u if i else -5.5*u); f.bone(q, q+unit(l[0])*h*hem+np.array(sway)*u, [8.2*u*fat, 8.6*u*fat, 9*u*fat], dress)
    if skirt: f.group(1.5*u); av = unit(unit(legs[0][0])+unit(legs[1][0])); lo = hip+av*skirt*h+F*5*u+np.array(sway)*u; f.bone(hip+up*12*u+F*1*u, lo, [6.4*u, 9*u, 11*u, 12.4*u, 13.6*u], dress, bow=F*2.5*u); f.bone(hip+up*8*u-F*5*u, lo-F*13*u, [6.4*u, 9.5*u, 10*u, 10*u, 10*u], dress); f.ball(lo+av*13*u, 9*u, dress, cut=True)
    if skirt and h < 80: [f.bone(hip+R*q*u, hip+R*q*u+av*h*.12, [9.4*u, 9.8*u], dress) for q in (-7.5, 7.5)]
    for i, a in enumerate(arms):
        f.group(2*u+.5); e, w = f.arm(nk-up*4*u+R*(12*u if i else -12*u), a[0], a[1], h, body, fat=fat); f.k = .5; f.bone(w, w+unit(a[1])*8*u, [2.2*u, 2.7*u, 1.7*u], body)
    if wings:
        for s in (-1, 1):
            f.group(1.2); r = nk-up*8*u-F*5*u+R*s*4*u; tip = r+(R*s*.75+up*.75-F*.4)*h*.26
            f.bone(r, tip, [4*u, 4.4*u, 3*u], "feather")
            for j in range(6): a = r+(tip-r)*(.25+.15*j); f.bone(a, a+(-up*(.30-.012*j)+R*s*(.05+.035*j)-F*.05)*h*(.75+.14*j)*.95, [2.7*u, 2.6*u, 1*u], "feather")
    f.group(1.5*u+.4); dd = unit(look) if look is not None else unit(up+F*.2); hc = nk+dd*11*u; f.bone(nk-up*3*u, hc, [3.2*u, 3.2*u], body); f.ball(hc, (6.4*u, 8.4*u, 7.2*u), body)
    f.group(.5); f.ball(hc+dd*2.6*u-F*1.8*u, (7.2*u, 7*u, 7.4*u), hat); return f, hc, nk
def ground(x, y, l, a=.62): c.fill(c.blur(c.stroke([(x, y, 3), (x+l*.5, y+l*.07, 2.6), (x+l, y+l*.15, 1.4)], smooth=False), .6), "#2e1a0d", a)
def ghost(x, y, h, pose, col, a, side=-1, w=1.):
    """Isikla cizilmis yari saydam kosan figur."""
    p = lambda q: [(x+side*i*h, y+j*h, max(k*h*w, .75)) for i, j, k in q]; m = np.maximum.reduce([c.stroke(p(q)) for q in pose]+[c.ellipse(x+side*pose[0][-1][0]*h, y+(pose[0][-1][1]-.10)*h, .062*h, .08*h)])
    c.fill(c.blur(m, .5), "#fffbdc", a*.45); c.fill(m, col, a); c.fill(m*np.clip(c.shift(1-m, -.05*h, 0), 0, 1), "#8a7a4c", a*.6)
RUN = [[(0, -.48, .13), (.03, -.62, .10), (.08, -.80, .13)], [(0, -.48, .11), (.20, -.30, .085), (.14, -.02, .05), (.2, 0, .04)], [(0, -.48, .11), (-.12, -.26, .085), (-.36, -.20, .05), (-.42, -.16, .035)], [(.08, -.78, .06), (.26, -.80, .05), (.44, -.94, .035)], [(.08, -.78, .06), (-.10, -.70, .05), (-.26, -.80, .035)]]
LEAP = [[(0, -.5, .13), (.05, -.64, .10), (.10, -.82, .13)], [(0, -.5, .11), (.22, -.40, .085), (.42, -.24, .05), (.5, -.22, .035)], [(0, -.5, .11), (-.20, -.36, .085), (-.42, -.34, .05), (-.5, -.36, .035)], [(.10, -.80, .06), (.2, -.98, .05), (.34, -1.14, .035)], [(.10, -.80, .06), (-.08, -.84, .05), (-.24, -1.0, .035)]]
def horse(x, y, h, col, a, side=-1, wd=.7):
    p = lambda q, k=1.: [(x+side*i*h, y+j*h, max(l*h*k, wd)) for i, j, l in q]
    g = [[(-.42, -.62, .22), (-.1, -.60, .26), (.24, -.66, .24)], [(.24, -.68, .2), (.42, -.92, .14), (.52, -1.06, .10)], [(.50, -1.06, .12), (.72, -.90, .07)], [(.24, -.60, .1), (.52, -.50, .06), (.50, -.22, .045)], [(.20, -.56, .1), (.40, -.30, .06), (.62, -.24, .045)], [(-.42, -.60, .14), (-.52, -.30, .07), (-.42, 0, .05)], [(-.36, -.58, .13), (-.30, -.28, .07), (-.44, -.02, .05)], [(-.5, -.66, .05), (-.72, -.62, .06), (-.84, -.36, .03)],
         [(-.05, -.72, .12), (-.02, -.98, .13)], [(-.05, -.74, .08), (.16, -.62, .06), (.10, -.38, .05)], [(-.02, -1.0, .06), (.26, -1.12, .045)]]
    m = np.maximum.reduce([c.stroke(p(q)) for q in g]+[c.ellipse(x+side*.0*h, y-1.16*h, .07*h+.2, .09*h+.2)]); c.fill(m, col, a); return m

# ---- basamaklarda yukseldikce saydamlasan kafile ----
sy = lambda x: float(top(edge[int((x-BX)//13.4)])) if x > BX else 85.
f, *_ = man((268, sy(268)-3-15, 4), 34, (-.12, -1, 0), (-.9, 0, .4), [((-.1, 1, 0), (0, 1, 0)), ((.12, 1, 0), (.05, 1, 0))], [((-.7, .3, .5), (-.6, -.5, .3)), ((-.6, .2, .6), (-.8, -.4, .1))], "skin", "wrap"); f.draw()
f, *_ = man((260, sy(260)-3-15, 2), 33, (.14, -1, 0), (.9, 0, .4), [((.05, 1, 0), (0, 1, 0)), ((-.12, 1, 0), (-.03, 1, 0))], [((.6, .1, .7), (.8, -.5, .2)), ((.6, .3, .6), (.7, -.3, .4))], "pale", "cream"); f.draw()
f, *_ = man((229, sy(229)-3-17, 2), 34, (-.28, -.95, 0), (-.9, 0, .5), [((-.75, .6, .1), (.1, 1, 0), None or (-1, 0, .2)), ((.5, .8, 0), (.85, .5, 0), (-1, 0, .2))], [((-.8, -.6, .1), (-.7, -.7, 0)), ((.8, -.1, .3), (.8, -.5, .1))], "pale", "cream"); f.draw(alpha=.96)
ghost(201, sy(201)-3, 32, LEAP, "#fbf3cc", .92); ghost(176, sy(176)-3, 32, RUN, "#f2dc96", .72); ghost(154, sy(154)-4, 32, LEAP, "#f4e6ae", .52)
ghost(132, sy(132)-5, 30, RUN, "#f9f0c8", .40); c.solid(c.ellipse(116, 56, 3.1, 3.1), [(0, "#1b4a78"), (.5, "#4f9ac8"), (1, "#e4f7ff")], L3, 3)
horse(94, 83, 27, "#fffbe0", .50); c.fill(c.stroke([(70, 40, .7), (74, 46, .9), (71, 50, .6)]), "#b8873e", .7)
for i in range(16): x = rng.uniform(100, 165); y = rng.uniform(40, 74); c.fill(c.stroke([(x, y, .4), (x-4, y-1.8, .8), (x-8, y-1.6, .3)]), "#fffbe0", .42)
# ---- kopru ayaginda uyuyan adam, kirmizi barretina ----
c.mul(c.blur(c.ellipse(141, 171.5, 19, 2.6), 1), .5)
f, hc, nk = man((134, 166, 8), 46, (-.30, -.95, .1), (.8, .1, .6), [((.72, -.68, .3), (.30, .95, .1), (.5, -.8, 0), (1, .1, .2)), ((.9, -.28, .3), (.8, .5, .2), (.3, -1, 0), (1, -.2, .2))], [((.55, .7, .5), (.9, -.2, .2)), ((.6, .6, .6), (.8, -.5, -.1))], "skin", "cream", .2, "red", look=(.65, -.65, .4)); f.group(.6); f.bone(hc+np.array([-1.5, -2.4, 0]), hc+np.array([-4.8, -1.2, 1.5]), [2.4, 1.8], "red"); f.draw(); c.solid(c.poly([(hc[0]-4.6, hc[1]-.4), (hc[0]-4, hc[1]-4), (hc[0], hc[1]-5.4), (hc[0]+3.4, hc[1]-3.4), (hc[0]+3, hc[1]-1.6), (hc[0]-1.5, hc[1]-1.6), (hc[0]-4, hc[1]+2.4), (hc[0]-6.4, hc[1]+2)], True), [(0, "#7a140a"), (.5, "#d02a16"), (1, "#ff6a44")], L3, 2.5)
# ---- uzakta kanatli cift, ovada minik atlilar ----
for x, y, h, k in ((211, 160, 11, 1), (218, 160.6, 11, -1)):
    c.fill(c.stroke([(x, y, .9), (x+14, y+2, .8)], smooth=False), "#4a2d16", .5); q = c.poly([(x-k*1, y-8.5), (x-k*6, y-14), (x-k*7, y-9), (x-k*4, y-4.5)], True); c.fill(q, "#d9d3b0"); ghost(x, y, h, LEAP if k > 0 else RUN, "#8a5a30", 1., k, 1.25)
for i, (x, h) in enumerate(((112, 0), (6, 6), (15, 6.5), (80, 6), (88, 5.5))):
    if h: horse(x, 158+i*.4, h, "#d8d9c0", .8, 1 if i%2 else -1, .55)
c.fill(c.stroke([(17, 151, .4), (17, 145, .5)], smooth=False), "#3b3a30"); c.fill(c.poly([(17, 145), (24, 146.2), (17, 148)]), "#3f8fc4")

# ---- ortada egilen kadin ----
ground(198, 206, 46); f, hc, nk = man((192, 173, 14), 68, (-.62, -.74, .2), (-.75, .5, .4), [((-.45, .88, .2), (.10, 1, 0), (-1, 0, .2), (-1, .15, .3)), ((.35, .92, -.1), (.62, .8, -.1), (-1, .2, .2), (-.6, .7, .3))], [((-.75, .62, .3), (-.95, -.05, .2)), ((-.6, .75, .4), (-.98, .1, .2))], "pale", "green", 0, look=(-.7, -.55, .3), sway=(5, 2, 0), skirt=.17); f.draw()
for i in range(5): c.fill(c.stroke([(150-i*1.5, 172+i*.8, .5), (159+i*2, 179+i*2.6, .9), (174+i*2, 177+i*3, .8), (187, 186+i*2, .4)]), "#e9dfb8", .62)
# ---- sag onde kanatli grup ----
rk = c.poly([(196, 220), (206, 206), (228, 200), (250, 196), (276, 190), (292, 186), (292, 222)], True); c.solid(rk, [(0, "#120a07"), (.4, "#43280f"), (.7, "#8a5a2a"), (1, "#cf9a52")], L3, 8, bump=c.noise(6, 12)*12+c.noise(1.5, 3)*1.5)
b0 = np.array([258, 204, 12.]); f = fig(50); f.group(2); f.bone(b0, b0+np.array([-18, 1, 2]), [4.2, 4, 4.6], "cream"); f.bone(b0, b0+np.array([13, -4, 3]), [4, 3.4, 2.4], "skin"); f.bone(b0+np.array([13, -4, 3]), b0+np.array([20, 5, 4]), [2.4, 2, 1.4], "skin"); f.bone(b0+np.array([-17, 0, 3]), b0+np.array([-27, 6, 4]), [1.9, 1.5, 1.2], "skin"); f.ball(b0+np.array([-24, -.4, 4]), (2.7, 2.6, 2.7), "skin"); f.group(.6); f.ball(b0+np.array([-24, -1, 3]), (3, 2.7, 2.7), "hair"); f.draw()
f, *_ = man((236, 190, 8), 56, (.30, -.95, .1), (.85, .2, .4), [((.75, .65, .2), (-.5, .9, 0), (1, 0, 0), (1, .1, .2)), ((.2, .9, .3), (-.75, .65, 0), (1, 0, 0), (.8, .3, .2))], [((.85, .2, .4), (.95, -.1, .1)), ((.8, .45, .3), (.9, .2, .2))], "skin", "gold", .2, look=(.6, -.75, .2), wings=True); f.draw()
f, *_ = man((268, 187, 10), 54, (-.42, -.9, .1), (-.85, .2, .5), [((-.5, .8, .4), (.7, .7, 0), (-1, 0, 0), (.6, .5, .3)), ((.1, .95, .4), (.8, .6, 0), (-1, 0, 0), (.6, .5, .3))], [((-.85, .1, .3), (-.8, -.4, .1)), ((-.75, .4, .4), (-.9, .1, .1))], "pale", "cream", .24, look=(-.7, -.6, .2)); f.draw()
# ---- solda onde iki uzun figur ----
ground(27, 209, 66); ground(54, 206, 60)
def face(f, nk, fwd, h, hat, body):
    f.group(1.2); fr = f.head(nk+np.array([0, -h*.075, 0])+unit(fwd)*h*.01, fwd, (.02, -1, .1), h*.92, body); f.bone(nk-np.array([0, -2, 0]), nk+np.array([0, -h*.05, 0]), [2.6*h/150, 2.6*h/150], body); f.hair(fr, hat, rng, 60, 1.7); return fr
def tall(hip, h, up, F, legs, arms, body, dress, skirt, fat, sway):
    f, hc, nk = man(hip, h, up, F, legs, arms, body, dress, 0, fat=fat, sway=sway, skirt=skirt); f.pr = [q for q in f.pr if q[5] < f.g-1]; f.g -= 2; return f, nk      # duz basi atar
f, nk = tall((29, 158, 20), 106, (.03, -1, 0), (.45, 0, .9), [((-.24, .97, .1), (-.02, 1, -.06), (.2, 0, .9), (-.5, .1, .8)), ((.30, .95, .12), (.10, 1, -.1), (.3, 0, .9), (.6, .1, .8))], [((.62, .74, .2), (-.86, -.18, .5)), ((-.40, .90, .1), (-.42, .90, .2))], "brown", "wrap", .15, .82, (1, 0, 0)); fr = face(f, nk, (.6, .06, .75), 106, "hair", "brown"); f.draw(); f.eyes(fr, lips="#7a3a22", white="#d9b98c")
f, nk = tall((57, 154, 14), 106, (-.08, -1, 0), (-.55, .05, .8), [((-.20, .98, .1), (.04, .99, -.05), (-.5, 0, .8), (-.7, .1, .7)), ((.52, .82, 0), (.88, .46, -.1), (-1, .3, .3), (.75, .6, .1))], [((.80, .42, .2), (.62, -.76, .3)), ((-.50, -.86, .1), (.16, -.98, .1))], "pale", "green", .19, .78, (4, 0, 0)); fr = face(f, nk, (-.75, -.05, .6), 106, "hair", "pale"); f.draw(); f.eyes(fr, lid="#7d6040"); hc = fr[0](0, 2)
for i in range(24):                                                     # ucusan sac ve yaprak seritleri
    a = rng.uniform(-1.4, .9); r = rng.uniform(5, 13); x, y = hc[0]+1, hc[1]-3; c.fill(c.stroke([(x, y, 1.1), (x+np.cos(a)*r*.6, y+np.sin(a)*r*.5-1, .9), (x+np.cos(a)*r+2, y+np.sin(a)*r*.8+rng.uniform(-1, 2), .4)]), ("#f6e7ac", "#c79a4a", "#8a6a34")[i%3], .9)
for i in range(9): x, y = 55+rng.uniform(-3, 5), 172+rng.uniform(-6, 2); c.fill(c.stroke([(x+3, y+3, 1.3), (x+3+rng.uniform(3, 8), y+rng.uniform(3, 8), 1), (x+rng.uniform(8, 17), y+rng.uniform(4, 12), .4)]), ("#22312b", "#5b6f58", "#d5cfa0")[i%3], .9)
c.save("bridge", 236)
