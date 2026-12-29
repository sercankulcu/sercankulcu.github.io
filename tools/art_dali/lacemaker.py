"""Paranoiac-Critical Study of Vermeer's Lacemaker (1954-55) uzerine: dantelci kadin ucusan gergedan boynuzlarina dagilir."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
W, H = 220, 280
c = Canvas(W, H, seed=5); L = np.array([-.62, -.55, .56]); L /= np.linalg.norm(L); HV = L+np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
mul0 = c.mul; c.mul = lambda m, f: mul0(m, np.array([f*1.5, f, f*.5]) if np.isscalar(f) else f)   # golgeler sicak renkte, parlak yerler grilesmez
YEL = [(0, "#3b230a"), (.35, "#8d5d14"), (.62, "#cb9120"), (.85, "#f0cb52"), (1, "#fbe388")]
BLU = [(0, "#0b1330"), (.35, "#1d3a70"), (.62, "#3d69a8"), (.85, "#83abd8"), (1, "#dcebf9")]
CRM = [(0, "#554738"), (.35, "#9d8b72"), (.62, "#d8c9ae"), (.85, "#f4ead4"), (1, "#fffdf3")]
HAIR = [(0, "#1f1008"), (.35, "#57331a"), (.62, "#93602e"), (.85, "#cb9850"), (1, "#f1d391")]
SKIN = [(0, "#4b2c1e"), (.3, "#98694c"), (.55, "#d6a681"), (.78, "#efcba6"), (1, "#fbe2c4")]
BG = "#b9a88a"; WARM = np.array([.50, .30, .22])

# ---- duvar: solgun, sicak gri, kenarlara dogru kararir ----
d = np.hypot((c.X-84)/150, (c.Y-96)/200)
c.fill(np.ones_like(c.X), c.ramp(d+(c.noise(22)-.5)*.16, [(0, "#e6dabd"), (.4, "#cbbb9b"), (.8, "#95815f"), (1.25, "#54432e")]))

def horn(b, t, r, pal, bend=.16, cap=0., sh=.5, haze=0., end=1., ridge=1., drop=(5, 7, 2.4)):
    """Egri koni: b taban, t uc, r taban yaricapi; cap>0 ise duz taban bize bakar."""
    b, t = np.array(b, float), np.array(t, float); v0 = t-b; ln = np.hypot(*v0); nn = np.array([-v0[1], v0[0]])/ln
    mid = (b+t)/2+nn*bend*ln; n1 = max(24, int(ln*.9)); s = np.linspace(0, end, n1)[:, None]
    P = (1-s)**2*b+2*s*(1-s)*mid+s*s*t; T = 2*(1-s)*(mid-b)+2*s*(t-mid); T /= np.linalg.norm(T, axis=1, keepdims=True)
    R = r*(1-s[:, 0])**.86+.25; tilt = np.full(n1, .9*r/ln)
    if cap <= 0:   # yuvarlak arka
        q = np.linspace(1, .08, 9); P = np.vstack([P[0]-T[0]*(q*r*.5)[:, None], P]); T = np.vstack([np.repeat(T[:1], 9, 0), T])
        R = np.r_[r*np.sqrt(np.clip(1-q*q, .0004, 1))+.1, R]; tilt = np.r_[-1.6*q/np.sqrt(1.02-q*q), tilt]
    N = np.stack([-T[:, 1], T[:, 0]], 1); a = np.linspace(-np.pi/2, np.pi/2, 23); u = np.sin(a)
    X = P[:, 0, None]+N[:, 0, None]*R[:, None]*u; Y = P[:, 1, None]+N[:, 1, None]*R[:, None]*u
    m = c.poly(list(zip(X[:, 0], Y[:, 0]))+list(zip(X[::-1, -1], Y[::-1, -1])))
    if cap > 0:
        cap_m = c.ellipse(b[0], b[1], r*cap, r, np.degrees(np.arctan2(T[0, 1], T[0, 0]))); m = np.maximum(m, cap_m)
    if sh: c.mul(c.blur(c.shift(m, *drop[:2]), drop[2])*sh, .22)
    um = np.sin((a[1:]+a[:-1])/2); zm = np.sqrt(1-um**2); k = len(P)-1; j = np.arange(k); w = np.clip(1-j/k, 0, 1)
    tl = tilt[:-1]+ridge*.16*w**1.5*np.sin(j*1.25+.8*np.sin(j*.37+b[0]))
    n = np.stack([N[:-1, 0, None]*um+T[:-1, 0, None]*tl[:, None], N[:-1, 1, None]*um+T[:-1, 1, None]*tl[:, None], np.repeat(zm[None], k, 0)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    back = np.clip(n@np.array([.75, .5, -.05]), 0, 1)*.13   # duvardan donen isik
    col = c.ramp(np.clip((n@L*.5+.5-.15)/.85+back, 0, 1), pal)+(np.clip(n@HV, 0, 1)**42)[..., None]*np.array([.22, .21, .15])
    col = col*(1-haze)+rgb(BG)*haze
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); dr = ImageDraw.Draw(im); q = (np.clip(col, 0, 1)*255).astype(int); X, Y = X*SS, Y*SS
    for i in range(k):
        for o in range(22):
            dr.polygon([(X[i, o], Y[i, o]), (X[i, o+1], Y[i, o+1]), (X[i+1, o+1], Y[i+1, o+1]), (X[i+1, o], Y[i+1, o])], fill=tuple(q[i, o]))
    c.fill((m > .5).astype(float), np.asarray(im, float)/255)
    if cap > 0:
        g = np.clip(.62-((c.X-b[0])*.62+(c.Y-b[1])*.55)/(3.0*r), 0, 1); an = np.degrees(np.arctan2(T[0, 1], T[0, 0]))
        edge = np.clip(1.25-c.ellipse(b[0], b[1], r*cap, r, an)*0-((((c.X-b[0])*T[0, 0]+(c.Y-b[1])*T[0, 1])/(r*cap))**2+(((c.X-b[0])*T[0, 1]-(c.Y-b[1])*T[0, 0])/r)**2)*.55, 0, 1)
        c.fill(cap_m, c.ramp(np.clip(g*edge, 0, 1), pal)*(1-haze)+rgb(BG)*haze)
    return m

# ---- uzaktaki kucuk boynuzlar ----
rng = np.random.default_rng(21); O = np.array([112, 150])
for i in range(34):
    a = i*2.39996+.4; q = 84+rng.random()*62; p = O+np.array([np.cos(a)*q*.80, np.sin(a)*q*1.02]); u = np.array([np.cos(a+.35), np.sin(a+.35)])
    ln = 11+rng.random()*13; pal = (YEL, CRM, BLU, HAIR, YEL)[i % 5]
    horn(p, p+u*ln, ln*.17, pal, .18, 0, .22, .42-.2*rng.random(), drop=(3, 4, 1.8))

# ---- figurun arkasindan savrulanlar ----
for z in [((66, 60), (22, 24), 9, HAIR, -.2), ((58, 84), (8, 72), 8, HAIR, -.16), ((88, 44), (76, 6), 7, HAIR, -.18), ((132, 52), (158, 12), 7.5, CRM, .18, .4), ((150, 84), (204, 58), 9.5, YEL, .16),
          ((158, 112), (212, 104), 8.5, CRM, -.14), ((50, 122), (6, 112), 9, CRM, .16, .42), ((44, 152), (4, 158), 11, YEL, -.18), ((172, 140), (214, 150), 11, YEL, .18), ((40, 186), (5, 214), 11, YEL, .2)]:
    horn(*z, sh=.4)

# ---- govde: sari korsaj; alt kenari boynuzlara ayrilir ----
for z in [((84, 212), (30, 252), 14, YEL, .24), ((94, 226), (66, 276), 9, YEL, .2, .4), ((110, 204), (120, 272), 13, YEL, .2), ((134, 204), (136, 262), 11, BLU, -.14), ((160, 226), (150, 278), 13, BLU, .2, .42), ((164, 196), (202, 252), 14, BLU, -.18), ((172, 184), (216, 208), 13, BLU, -.18), ((66, 192), (18, 244), 14, YEL, .18)]:
    horn(*z)
body = c.poly([(82, 116), (60, 126), (44, 140), (38, 158), (42, 180), (62, 198), (90, 208), (120, 210), (150, 200), (172, 188), (178, 168), (174, 150), (162, 136), (146, 126), (126, 116)], True)
c.mul(c.blur(c.shift(body, 6, 8), 4)*.6, .2)
B = c.bump(48, 160, 16, 26, 7, 12)+c.bump(172, 170, 12, 26, 6, -8)+c.bump(104, 168, 26, 30, 6)
for pts, w, h in (([(70, 134), (72, 160), (62, 196)], 7, -4), ([(152, 134), (156, 160), (160, 196)], 6, -4), ([(92, 140), (94, 170), (88, 205)], 4, -2), ([(124, 140), (128, 168), (126, 205)], 4, -2), ([(40, 150), (52, 166), (50, 190)], 4, -1.6), ([(34, 178), (48, 184), (64, 180)], 4, -2), ([(176, 160), (166, 176), (170, 194)], 4, -2)):
    B = B+h*c.blur(c.stroke(pts, w), 1.7)
c.solid(body, YEL, L, 20, bump=B)

for z in [((88, 180), (50, 226), 15, YEL, .2), ((138, 180), (166, 218), 10, YEL, -.2), ((106, 188), (88, 244), 11, YEL, .22), ((60, 160), (18, 200), 15, YEL, .2), ((162, 156), (206, 186), 14, YEL, -.2), ((78, 156), (54, 206), 13, YEL, .16), ((146, 154), (178, 200), 12, YEL, -.16),
          ((62, 138), (14, 134), 9, CRM, -.18), ((150, 138), (196, 126), 9, CRM, .18)]:
    horn(*z, ridge=.5, drop=(4, 5, 2))
# ---- boyun, yaka ----
neck = c.poly([(86, 96), (84, 124), (104, 136), (122, 124), (118, 100)], True); c.solid(neck, SKIN, L, 12); c.mul(c.blur(c.ellipse(108, 112, 18, 12, 10), 2)*neck*.8, WARM)
col = c.poly([(83, 114), (70, 121), (57, 133), (52, 142), (66, 150), (84, 152), (99, 145), (106, 134), (116, 145), (131, 149), (146, 144), (154, 137), (146, 125), (133, 118), (122, 115), (116, 123), (105, 130), (94, 124)], True)
c.mul(c.blur(c.shift(col, 3.5, 5), 2.2)*body, .35)
B = -1.3*c.blur(np.maximum.reduce([c.stroke(p, 2) for p in ([(80, 122), (71, 133), (68, 146)], [(134, 121), (143, 131), (145, 141)])]), 1.4)
c.solid(col, CRM, L, 4.5, bump=B+c.bump(80, 136, 15, 9, 2.4, -25)+c.bump(131, 134, 14, 8, 2.4, 25))

# ---- bas ----
cx, cy, k, A = 104, 84, 1.34, 20; ca, sa = np.cos(np.radians(A)), np.sin(np.radians(A))
T = lambda p: [(cx+k*(q[0]*ca-q[1]*sa), cy+k*(q[0]*sa+q[1]*ca))+tuple(w*k for w in q[2:]) for q in p]
def bp(x, y, rx, ry, h, an=0): return c.bump(*T([(x, y)])[0], rx*k, ry*k, h*k, A+an)
def el(x, y, rx, ry, an=0): return c.ellipse(*T([(x, y)])[0], rx*k, ry*k, A+an)
skull = c.poly(T([(12, -20), (6, -29), (-6, -33), (-20, -30), (-30, -18), (-31, -3), (-25, 9), (-16, 13), (-6, 4), (6, -10)]), True)
c.mul(c.blur(c.shift(skull, 4, 5), 3)*.5, .3)
horn(T([(-27, -8)])[0], T([(-52, -20)])[0], 10*k, HAIR, -.3, sh=.4); horn(T([(-28, 2)])[0], T([(-47, 16)])[0], 6.5*k, HAIR, .28, sh=.4)
c.solid(skull, HAIR, L, 16)
face = c.poly(T([(0, -24), (10, -22), (15, -13), (15.6, -6), (14.6, -1), (15.8, 4), (14, 11), (10.5, 17), (6, 21.5), (1, 22.5), (-5, 19.5), (-11, 13), (-15, 5), (-16, -6), (-12, -18)]), True)
c.mul(c.blur(c.shift(face, 2, 7), 2.6)*np.maximum(neck, col)*.8, WARM)
b = bp(2, -14, 11, 7, 2.6)+bp(-6, 6, 8, 7, 3)+bp(13, 5, 4, 6, 1.6)+bp(4.5, 19, 5, 3.6, 2.2)+bp(-3, -2.4, 5.4, 3, 1.9)+bp(11.4, -2.6, 3.2, 2.7, 1.6)-bp(-3, -6.6, 5, 1.8, 1)-bp(11.5, -6.6, 3, 1.7, .9)
b = b+bp(7.2, 1, 1.9, 7, 2.6, -14)+bp(8.8, 7, 2.6, 2.3, 2.4)+bp(5.6, 7.8, 1.5, 1.4, .7)+bp(11.2, 7.8, 1.2, 1.3, .6)+bp(7, 12.6, 4, 1.1, 1.1)+bp(6.8, 15.2, 3.6, 1.3, 1.5)-bp(7, 17.2, 3.4, 1, .9)
c.solid(face, SKIN, L, 15*k*.8, bump=b)
c.fill(c.blur(el(-6, 7, 6, 4.6), 2)*face, "#d6745a", .30); c.fill(c.blur(el(13, 7, 2.4, 3.6), 1.4)*face, "#c9674e", .22); c.fill(c.blur(el(9, 7.4, 2, 1.6), .8), "#d6745a", .2)
c.fill(c.blur(el(11.4, 4, 1.3, 5, -14), .9)*face, "#7c4630", .5); c.fill(c.blur(el(12.5, 14, 3, 6, 20), 2)*face, "#7c4630", .3)
S = lambda p, colr, al=1.: c.fill(c.stroke(T(p)), colr, al)
# inik goz kapaklari, kirpikler
S([(-7.8, -.8, .3), (-5.4, .9, .7), (-2.4, 1.6, .95), (.8, .9, .8), (2.4, -.2, .3)], "#38200f"); S([(9, .1, .3), (11, 1.1, .8), (13.2, .8, .7), (14.6, -.3, .3)], "#38200f")
S([(-7, -4, .2), (-3.4, -5.2, .55), (1.4, -3.8, .25)], "#8a563a", .75); S([(9.4, -4, .2), (12, -4.9, .5), (14.3, -3.7, .2)], "#8a563a", .7)
for x, y, g in ((-6, .8, -.8), (-3.8, 1.6, -.4), (-1.6, 1.7, .1), (.6, 1.2, .6), (10.4, 1.1, 0), (12.2, 1.4, .5), (13.7, .8, .9)): S([(x, y, .42), (x+g, y+1.8, .2)], "#38200f", .8)
S([(-8.4, -9.2, .3), (-4, -11, 1.1), (.4, -10.4, 1.1), (3, -8.8, .4)], "#7a4b28", .7); S([(8.8, -9, .3), (11.6, -10.3, 1), (14.6, -9, .35)], "#7a4b28", .65)
# burun, agiz
c.fill(c.blur(el(6, 9, .9, .5), .15), "#6b3220", .85); c.fill(c.blur(el(10.6, 9.2, .8, .45), .15), "#6b3220", .8); c.fill(c.blur(el(8.6, 10, 2.6, .8), .5), "#8a5238", .4)
c.fill(c.poly(T([(2.8, 13.4), (5.2, 12.2), (7, 12.6), (8.6, 12.1), (11, 13.2), (8, 14)]), True), "#b25446", .75); c.fill(c.poly(T([(3.2, 13.7), (7, 14.1), (10.8, 13.4), (9, 16), (6, 16.4)]), True), "#cb6a58", .7)
S([(2.4, 12.8, .3), (4.6, 13.7, .5), (7, 13.8, .7), (9.4, 13.6, .5), (11.3, 12.6, .3)], "#5f241c", .9); c.fill(c.blur(el(6, 15.2, 1.5, .4), .2), "#ffd9c4", .6)
# saclar: ortadan ayrik, geriye taranmis
front = c.poly(T([(13.5, -17), (8, -28), (-4, -33), (-19, -30), (-30, -18), (-31, -3), (-25, 9), (-17, 13), (-14, 6), (-14.5, -4), (-9, -14), (-1, -20), (6, -22.5)]), True)
c.mul(c.blur(c.shift(front, 1.5, 2.5), 1.2)*face*.7, WARM); hb = c.bump(*T([(-16, -14)])[0], 16, 18, 5)-1.6*c.blur(c.stroke(T([(6, -26), (-10, -22), (-21, -8), (-21, 8)]), 2), 1)
c.solid(front, HAIR, L, 11, bump=hb)
def strands(sd, w):
    g = np.random.default_rng(sd); ms = []
    for f in np.sort(g.random(17)):
        e = g.random(4)*1.6; ms.append(c.stroke(T([(9-f*3, -22-f*7, .2), (-3-f*7, -20.5-f*11.5+e[0], w), (-13-f*13+e[1], -9-f*12, w*(.5+e[2]*.5)), (-15-f*15, 7-f*10+e[3], .2)])))
    return np.maximum.reduce(ms)*front
c.fill(strands(3, .8), "#3a1f0e", .42); c.fill(strands(8, .6), "#f0c980", .45)
horn(T([(-18, 4)])[0], T([(-15, 36)])[0], 4.6*k, HAIR, .20, sh=.5, drop=(3, 3, 1.4)); horn(T([(-24, 5)])[0], T([(-31, 30)])[0], 4.2*k, HAIR, -.18, sh=.5, drop=(3, 3, 1.4))

# ---- kirmizi iplikler: sag elin altindan akar ----
for f in ([(142, 190), (150, 214), (148, 234), (158, 250), (152, 268)], [(146, 190), (160, 212), (161, 232), (173, 246), (171, 270)], [(140, 190), (141, 214), (135, 232), (140, 250), (132, 262)]):
    m = c.stroke(f, 1.2); c.mul(c.blur(c.shift(m, 1.2, 1.7), .6)*.55, .25); c.fill(m, "#b3241a"); c.fill(c.shift(m, -.35, -.35)*m, "#ea6a48", .55)
# ---- on kollar: tabani dirsekte duran iki boynuz ----
horn((172, 188), (126, 186), 15, YEL, .10, end=.56, ridge=.3); horn((50, 194), (124, 194), 17, YEL, .10, end=.62, ridge=.3)
for q, w in (([(92, 184), (95, 193), (93, 204)], 5), ([(149, 176), (146, 184), (148, 193)], 4.6)):
    m = c.stroke(q, w); c.mul(c.blur(c.shift(m, 2, 2), 1)*.6, .3); c.solid(m, CRM, L, 2.6, bump=c.noise(.9, 2)*1.2)

# ---- eller ve iplikler ----
def part(m, r=3., b=None): c.mul(c.blur(c.shift(m, 1.1, 1.5), .7)*.6, .3); c.solid(m, SKIN, L, r, bump=b)
part(c.poly([(147, 178), (138, 177), (131, 181), (129, 187), (134, 192), (142, 192), (148, 190)], True), 5)
for f in ([(134, 189, 5.4), (130, 196, 4.6), (125, 201, 3)], [(131, 186, 5.6), (124, 191, 4.8), (120, 199, 3)], [(133, 181, 5.6), (124, 182, 4.8), (117, 190, 3)]): part(c.stroke(f), 2.4)
part(c.poly([(93, 187), (101, 184), (109, 186), (113, 191), (111, 198), (103, 202), (94, 201)], True), 5.5)
for f in ([(104, 199, 5.2), (111, 206, 4.6), (116, 211, 2.8)], [(108, 196, 5.6), (115, 201, 4.8), (120, 208, 3)], [(110, 191, 5.8), (118, 194, 5), (123, 203, 3)], [(103, 187, 6), (111, 184, 5), (117, 189, 3.2)]): part(c.stroke(f), 2.4)
for f in ([(117, 190), (119, 204), (128, 222), (124, 246)], [(118, 190), (124, 206), (141, 222), (150, 244)]):
    c.fill(c.stroke(f, .8), "#fff9e6")
# ---- bize yakin iri boynuzlar ----
for z in [((26, 238), (2, 194), 13, BLU, .2, .45), ((196, 30), (180, -4), 10, YEL, -.18, .45), ((36, 40), (52, 6), 8, YEL, .2, .45), ((204, 214), (216, 172), 9, CRM, -.2, .42), ((22, 268), (62, 276), 8, CRM, .18, .42), ((198, 84), (176, 118), 7, BLU, .2, .45), ((22, 92), (30, 130), 6.5, BLU, .2)]:
    horn(*z, drop=(7, 10, 3.6))
c.mul(np.clip((np.hypot((c.X-104)/150, (c.Y-130)/185)-.7)*1.3, 0, 1), np.array([.62, .59, .55]))
c.save("lacemaker", colors=208)
