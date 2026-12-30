"""Slave Market with the Disappearing Bust of Voltaire (1940) uzerine: yikik kemer, siyah giysili iki kadindan ve arkalarindaki delikten kurulan yuz, tuccarlar, kirmizi masa, meyvelik, turbanli kadin."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 206, seed=13); L = np.array([-.55, -.55, .60]); B = c.bump
def cast(m, dx, dy, r, k): c.mul(c.blur(c.shift(m, dx, dy), r)*k, .12)
def many(ps): return np.clip(sum(ps), 0, 1)
STONE = [(0, "#140c07"), (.35, "#4b2f17"), (.6, "#8a5c28"), (.85, "#c8944a"), (1, "#ecc47c")]
DARK = [(0, "#060403"), (.45, "#17100b"), (.75, "#2e2015"), (1, "#5a4128")]
GOLD = [(0, "#3a200a"), (.35, "#8a5a18"), (.6, "#c98f2a"), (.85, "#eec052"), (1, "#fbe291")]
SK = [(0, "#2c150b"), (.35, "#7a4a26"), (.6, "#ba7f48"), (.85, "#e6b87c"), (1, "#fbe3b2")]
WH = [(0, "#5a4c3c"), (.35, "#a4967c"), (.6, "#d9cdb0"), (.85, "#f7efd8"), (1, "#ffffff")]
BL = [(0, "#040303"), (.5, "#120e0e"), (.8, "#2c2524"), (1, "#5c4f48")]
RD = [(0, "#1c0405"), (.35, "#560c0c"), (.6, "#96201a"), (.85, "#cc4430"), (1, "#f08a62")]
# ---- gok, dag, sari ova ----
c.vgrad(0, 104, [(0, "#142630"), (.3, "#3c5a62"), (.6, "#94a48e"), (.85, "#dccb8a"), (1, "#f2dc94")])
n = c.noise(4, 24); c.fill(np.clip((n-.55)*5, 0, 1)*np.exp(-((c.Y-30)/15)**2), "#f0e6bc", .8)
mt = c.poly(list(curve([(-9, 88), (6, 77), (17, 71), (28, 73), (38, 82), (52, 92), (76, 101)]))+[(76, 112), (-9, 112)]); c.solid(mt, [(0, "#2c4a60"), (.5, "#58819a"), (1, "#a8c4c0")], L, 12, bump=c.noise(3)*4)
hl = c.poly(list(curve([(-9, 98), (8, 94), (20, 97), (34, 103), (60, 107)]))+[(60, 116), (-9, 116)]); c.solid(hl, [(0, "#1e1408"), (.5, "#4a3416"), (1, "#8c6a2c")], L, 7, bump=c.noise(2)*4)
c.vgrad(104, 206, [(0, "#e8bc4c"), (.2, "#d49a2e"), (.5, "#a8701c"), (1, "#4c2c0c")]); gr = (c.Y > 104).astype(float); c.px *= 1+((c.noise(.7, 8)-.5)*.22*gr)[..., None]
# ---- yikinti: karanlik duvar, iki kemer ----
CX = 146
def arch(x0, x1, y0, ys, yb):
    t = np.linspace(np.pi, 0, 40); m = (x0+x1)/2; r = (x1-x0)/2
    return c.poly([(x0, yb)]+[(m+np.cos(a)*r, ys-np.sin(a)*(ys-y0)) for a in t]+[(x1, yb)])
wl = c.poly([(66, 132), (63, 112), (66, 96), (61, 80), (65, 62), (60, 48), (64, 34), (60, 22), (67, 15), (66, 6), (74, 2), (78, -9), (299, -9), (299, 146), (66, 146)])
A1, A2 = arch(88, 206, 14, 52, 150), arch(224, 262, 36, 56, 150)
O1, O2 = arch(79, 215, 5, 48, 150), arch(217, 269, 28, 52, 150)
c.solid(wl*(1-A2), DARK, L, 6, bump=c.noise(1.6)*.8+c.noise(6)*7)
sky2 = c.px.copy()
for o in (O1, O2): c.solid(o*(1-A1)*(1-A2), STONE, L, 4, bump=c.noise(1.2)*.7+c.noise(5)*6)
def joints(d):
    for (m, r0, r1, ys, y0, y1) in ((147, 59, 68, 50, 14, 5), (243, 19, 26, 54, 36, 28)):
        for a in np.linspace(.12, np.pi-.12, 9 if r0 > 30 else 6): d.line([(m+np.cos(a)*r0)*SS, (ys-np.sin(a)*(ys-y0))*SS, (m+np.cos(a)*r1)*SS, (ys-np.sin(a)*(ys-y1))*SS], fill=255, width=3)
        for s in (-1, 1):
            for y in np.arange(ys+14, 146, 21): d.line([(m+s*r0)*SS, y*SS, (m+s*r1)*SS, (y+1)*SS], fill=255, width=3)
c.fill(c._draw(joints), "#1a0f07", .7)
# kemerin ici: karanlik tonoz, alttan isik alan ikinci duvar
c.fill(A1, c.ramp((c.Y-14)/110, [(0, "#0c0704"), (.4, "#241509"), (.7, "#4a2d10"), (1, "#7a4e18")]))
r = np.hypot(c.X-147, (c.Y-150)*.9); c.px *= 1+(np.sin(r*.35+c.noise(6)*8)*.10*A1+(c.noise(2)-.5)*.5*A1)[..., None]
c.mul(A1*np.clip(1-(c.X-88)/12, 0, 1)*.8, .2); c.mul(A1*np.clip(1-(c.Y-14)/16, 0, 1)*.6, .3)
h1 = c.poly([(176, 36), (181, 31), (187, 32), (191, 28), (196, 33), (197, 39), (192, 43), (186, 41), (180, 44), (176, 41)], True)*A1; c.fill(c.blur(h1, 1.4), "#8a5a22", .7); c.fill(h1, c.ramp((c.Y-28)/16, [(0, "#8fb0ae"), (1, "#f2e8c0")]))
h2 = c.poly([(105, 33), (111, 29), (117, 31), (115, 36), (108, 38)], True)*A1; c.fill(c.blur(h2, 1), "#7a4c1c", .6); c.fill(h2, "#6d929c")
lw = c.poly([(88, 104), (96, 99), (104, 100), (112, 92), (150, 86), (176, 90), (186, 98), (196, 97), (207, 106), (207, 132), (88, 132)])*A1; c.solid(lw, GOLD, L, 3, bump=c.noise(1.3)*.8+c.noise(5)*5); c.mul(lw*.45, .2)
fl = c.blur(c.poly([(52, 206), (62, 139), (88, 128), (207, 128), (212, 134), (299, 134), (299, 206)]), 1.6)*np.maximum((c.Y > 137), np.maximum(A1, A2)); c.fill(fl, c.ramp((c.Y-126)/36, [(0, "#d09228"), (.4, "#a86c1a"), (1, "#5a3410")])); c.px *= 1+((c.noise(.7, 6)-.5)*.25*fl)[..., None]
# ---- delik: alin ve kafatasi ----
rg = np.random.default_rng(11); base = curve([(CX-32, 134), (CX-31, 108), (CX-30.6, 92), (CX-30.4, 79), (CX-32.4, 66), (CX-28, 47), (CX-20, 38), (CX-9, 33.6), (CX+3, 32.6), (CX+14, 35), (CX+24, 41), (CX+30, 51), (CX+33, 64), (CX+31, 78), (CX+31, 92), (CX+31, 108), (CX+32, 134)], True, 4)
sk = base+np.stack([rg.normal(0, .95, len(base)), rg.normal(0, .8, len(base))], 1)
hole = c.poly(sk); mid = np.array([CX, 84]); ou = (base-mid)*[1.13, 1.09]+mid; ou = ou+np.stack([rg.normal(0, 1.5, len(ou)), rg.normal(0, 1.3, len(ou))], 1)
edge = c.poly(ou)*A1; cast(edge*1, 0, 0, 2, .5); c.solid(edge, STONE, -L*[1, 1, -1], 4, bump=c.noise(2)*1.6+c.noise(5)*5); c.mul(edge*np.clip((80-c.Y)/50, 0, 1), .5)
q = np.hypot((c.X-CX+7)/38, (c.Y-60)/50); c.fill(hole, c.ramp(q, [(0, "#fffbe6"), (.45, "#f8efcc"), (.75, "#dccf9e"), (1, "#a89a6c")]))
n = c.noise(5, 9); c.fill(np.clip((n-.54)*5, 0, 1)*np.clip((64-c.Y)/20, 0, 1)*hole, "#b9c4b4", .55)   # solgun mavi gok parcalari
c.fill(hole*(c.Y > 119), c.ramp((c.Y-119)/20, [(0, "#efcf72"), (1, "#c48a2c")])); c.fill(hole*np.clip(1-abs(c.Y-117.6-1.2*np.sin(c.X*.3))/1.6, 0, 1), "#a08a58", .8)
def bands(d):   # ince bulutlar: alin cizgileri
    for x0, x1, y, k in ((-17, 6, 51, .8), (-4, 15, 53.6, .7), (-19, -3, 57.6, .8), (2, 20, 59.4, .8)):
        for t in np.linspace(0, 1, 60):
            r = k*np.sin(t*np.pi)*SS; x = (CX+x0+(x1-x0)*t)*SS; yy = (y-np.sin(t*np.pi)*1.6)*SS; d.ellipse([x-r*2, yy-r, x+r*2, yy+r], fill=255)
c.fill(c.blur(c._draw(bands), .5)*hole, "#c39c5e", .42)
for sg in (-1, 1): c.fill(np.exp(-((c.X-CX-sg*29)/6)**2-((c.Y-72)/13)**2)*hole, "#a08c58", .38)
# ---- kisiler ----
def person(x, y, h, robe, turban=None, arms=(), s=1, w=1., head=True, skin="#8a5630", st=None):
    """x orta, y ayak, h boy; s=1 saga bakar."""
    P = lambda q: [(x+u*h*s*w, y+v*h)+tuple(k*h for k in r) for u, v, *r in q]
    c.fill(c.blur(c.poly(P([(-.12, -.015), (.12, -.015), (.55, .05), (.4, .08)]) if s > 0 else [(x-.12*h, y), (x+.12*h, y), (x+.55*h, y+.05*h), (x+.4*h, y+.08*h)]), .6), "#1e0e04", .6)
    b = c.poly(P([(-.05, -.85), (.05, -.85), (.12, -.80), (.14, -.66), (.12, -.5), (.15, -.25), (.17, -.01), (.06, .015), (-.08, .01), (-.19, 0), (-.15, -.25), (-.12, -.5), (-.15, -.66), (-.13, -.80)]), True)
    st = st or [(0, "#0c0705"), (.45, robe[0]), (.8, robe[1]), (1, "#ffeab8")]
    for a in arms[1:]: c.solid(c.stroke(P(a)), st, L, .05*h)
    fo = np.sin(((c.X-x)*s-(c.Y-y)*.26)*26/h+c.noise(9, 4)*5)*.022*h
    c.solid(b, st, L, .13*h, bump=fo)
    if head:
        hd = c.ellipse(x+.012*h*s, y-.915*h, .056*h, .072*h); c.fill(c.stroke(P([(0, -.87, .06), (0, -.83, .07)]), 1), skin); c.solid(hd, [(0, "#1c0d06"), (.5, skin), (1, "#e8b880")], L, .05*h)
        if turban:
            t = many([c.ellipse(x-.01*h*s, y-.965*h, .085*h, .046*h, -12*s), c.ellipse(x-.02*h*s, y-1.0*h, .055*h, .036*h)]); c.solid(t, [(0, "#2a1a10"), (.5, turban), (1, "#fff4d4")], L, .04*h, bump=np.sin((c.Y+c.X*.4)*22/h*2)*.012*h)
    for a in arms[:1]:
        m = c.stroke(P(a)); cast(m*b, .6, 1, .6, .5); c.solid(m, st, L, .05*h); e = a[-1]
        c.solid(c.ellipse(x+e[0]*h*s*w, y+e[1]*h, .03*h, .024*h), SK, L, 1)
# uzakta minik insanlar
def tiny(d):
    for x, y, h in ((22, 118, 7), (27, 119, 7.6), (40, 113, 5), (44, 113, 5), (246, 121, 7), (251, 122, 7.6), (236, 117, 5)):
        d.ellipse([(x-h*.1)*SS, (y-h)*SS, (x+h*.1)*SS, (y-h*.78)*SS], fill=255); d.polygon([(a*SS, b*SS) for a, b in ((x-h*.14, y-h*.76), (x+h*.14, y-h*.76), (x+h*.2, y), (x-h*.2, y))], fill=255)
        d.line([x*SS, y*SS, (x+h*.9)*SS, (y+h*.2)*SS], fill=130, width=4)
c.fill(c._draw(tiny), "#4a260e", .9)
# isikli sari duvarin onunde oturan ve duran satilik insanlar (ortulu)
person(188, 139, 34, ("#6a3c12", "#c08838"), turban=None, arms=[[(.1, -.78, .09), (.16, -.6, .08), (.02, -.5, .06)]], s=-1, skin="#9a6230")
for x, s in ((107, 1), (92, -1)):
    b = c.poly([(x-5*s, 124), (x+1*s, 121), (x+6*s, 126), (x+9*s, 133), (x+12*s, 141), (x+4*s, 144), (x-8*s, 144), (x-9*s, 134)], True); c.solid(b, [(0, "#1c0e05"), (.5, "#7a4a18"), (1, "#eab860")], L, 6, bump=np.sin(c.X*.9+c.Y*.4)*.5); c.solid(c.ellipse(x+1*s, 118, 2.8, 3.4), SK, L, 2)
# ---- iki kadin: basligi goz cukuru, yakasi elmacik, kolu cene cizgisi, onlugu cene ----
def lady(s, dy, lean):
    """Iki kadinin arasindaki aydinlik bosluk burun, yakalar elmacik, gri kabarik kollar avurt, el ele tutusan kollar alt dudak, onlukler cene."""
    T = lambda q: [(CX+u*s, v+dy*(v < 150))+tuple(w) for u, v, *w in q]
    c.fill(c.blur(c.shift(c.poly(T([(4, 148), (28, 147), (30, 152), (6, 154)])), 5, 0), 1), "#1e0e04", .7)
    dr = c.poly(T([(9, 90), (15, 88), (21, 90), (25.6, 94.6), (25, 102), (22, 111), (24, 121), (28, 136), (31, 149), (22, 151), (10, 151), (.4, 149), (-.3, 132), (-.3, 118), (-.4, 110), (-.4, 105), (-.2, 101.8), (3, 98.6), (4.6, 94.6)]), True)
    c.solid(dr, BL, L, 7, bump=np.sin((c.X-CX)*1.05+(c.Y-110)*.06*s)*.5*(c.Y > 114))
    for u in (12, 19): c.solid(c.ellipse(CX+u*s, 151.2, 3, 1.4), BL, L, 1)
    # yakadan beline inen beyaz atki: ust dudak
    bb = c.poly(T([(4.6, 96), (12, 94), (17, 96), (16, 100.4), (12, 104), (6.6, 106.4), (.6, 107.6), (.3, 105), (1, 101.8)]), True)*dr; c.solid(bb, WD, L, 5, bump=np.sin((c.X-CX)*s*1.0+(c.Y-94)*.8)*.32+B(CX+5*s, 104, 4.4, 3.4, 1.4)); c.mul(bb*np.clip((100.4+dy-c.Y)/3, 0, 1), .42)
    # buzgulu onluk (cene): alti kaidenin arkasinda kalir
    iu = -5.4 if s < 0 else .4   # soldakinin onlugu otekinin ustune biner
    ap = c.poly(T([(iu*.5, 113), (12.8, 112), (14.8, 116), (16.4, 122), (16.6, 129), (15.4, 137), (12, 142), (iu, 142), (iu, 128), (iu*.8, 118)]), True)
    c.solid(ap, WD, L, 8, bump=B(CX+5*s, 123, 8, 6, 4.6)-B(CX+7*s, 115.6, 8, 1.6, 1.4)+np.sin((c.X-CX)*1.7-(c.Y-112)*.05*s*(c.X-CX)*s*.2)*.24); c.fill(ap*np.exp(-((c.X-CX-6)/2.4)**2)*(s < 0), "#d9c598", .55); c.mul(ap*np.clip((c.Y-126)/9, 0, 1), .16)
    # kabarik gri ust kol, dantel mansetli beyaz on kol; iki kadin el ele
    ar = c.poly(T([(18.6, 94), (23.6, 92.8), (27.6, 97), (28, 103), (25.6, 108.4), (21, 109), (17, 105.6), (15.8, 100)]), True); c.mul(c.blur(c.shift(ar, 0, .8), 1)*dr*(1-ar)*.5, .3); c.solid(ar, WG, L, 5, bump=np.sin((c.X-CX)*1.9*s+c.Y*.5)*.34)
    fa = c.stroke(T([(24.6, 106.4, 4.4), (17, 110, 3.8), (11, 111.6, 2.8)])); c.mul(c.blur(c.shift(fa, 0, 1.6), .8)*.6, .3); c.solid(fa, WD, L, 2, bump=np.sin(c.X*2.1)*.16)
    c.solid(c.stroke(T([(10.6, 111.6, 2), (5, 112.4, 1.9), (1.6, 112.2, 2.4), (-.4, 112.6, 1.8)])), SW, L, 1)
    c.solid(c.stroke(T([(11.6, 109.6), (10.6, 113.6)]), 2.2), WC, L, 1)
    # genis kolali yaka: elmacik kemigi
    a = np.linspace(0, 2*np.pi, 150); k = 1+.035*np.cos(a*23); t = np.radians(3); ex, ey = np.cos(a)*11.6*k, np.sin(a)*4.7*k; pt = np.stack([CX+s*(15.6+ex*np.cos(t)+ey*np.sin(t)), 90.2+dy-ex*np.sin(t)+ey*np.cos(t)], 1)
    cl = c.poly(pt); c.mul(c.blur(c.shift(cl, 0, 2), 1)*np.maximum(np.maximum(dr, bb), ar)*.8, .15); an = np.arctan2((c.Y-88-dy)*2.5, c.X-CX-15.6*s)
    c.solid(cl, WC, L, 4, bump=np.sin(an*23)*.22+B(CX+16*s, 92+dy, 8, 2.6, 1.6)-B(CX+15*s, 86.4+dy, 6, 2.2, 1.3)); c.mul(cl*np.clip(1.5-(c.X-CX)*s/7, 0, 1), .5)
    # bas: siyah sapka ve basortusu goz cukuru, yuz goz
    M = lambda q: [(CX+(u-lean*(90-v)*.05)*s, v+dy)+tuple(w) for u, v, *w in q]
    hd = c.poly(M([(9, 79), (9.4, 74), (12, 71), (15, 70), (18.4, 71), (21, 74), (21.6, 80), (20.6, 86), (15, 87.6), (9.8, 86)]), True); c.solid(hd, BL, L, 4)
    fx, fy = CX+(15-lean*.6)*s, 80+dy; hr = c.ellipse(fx, fy-.6, 5, 6.2); c.fill(hr, "#3a2012")
    f = c.ellipse(fx, fy+.3, 4.1, 5.4, 4*lean*s); c.solid(f, SW, L, 3.4, bump=B(fx-.6*s, fy+.8, .8, 2, 1)+B(fx, fy+4, 1.6, 1.2, .5)); c.fill(f*np.clip((fy-3.2-c.Y)/1.2, 0, 1), "#3a2012", .9)
    c.solid(c.poly(M([(9.8, 73), (10.6, 70), (13, 68.6), (17.4, 68.6), (19.8, 70), (20.4, 73)]), True), BL, L, 3); c.solid(c.ellipse(CX+(15-lean*.8)*s, 73.4+dy, 9.4, 2.1, 7*s), BL, L, 1.2)
    for q in (-1.75, 1.75): c.fill(c.ellipse(fx+q, fy-.2, .85, .7), "#1a0c08"); c.fill(c.stroke([(fx+q-1.1, fy-1.6), (fx+q+1.1, fy-1.6)], .5), "#6a3c22", .7)
    c.fill(c.stroke([(fx-1.1, fy+3.2), (fx+1, fy+3.2)], .8), "#9a4030")
WD = [(0, "#5c4830"), (.35, "#a88d62"), (.6, "#d8c496"), (.85, "#f0e2ba"), (1, "#fcf4d8")]
WC = [(0, "#6b563a"), (.35, "#b49b6e"), (.6, "#e4d3a6"), (.85, "#faf1d0"), (1, "#fffef2")]
WG = [(0, "#2a2622"), (.4, "#686254"), (.7, "#a89e86"), (1, "#e8dec0")]
SW = [(0, "#6a4128"), (.4, "#b98a5c"), (.7, "#eac694"), (1, "#fff0cc")]
for x, k in ((CX+3.4, .55), (CX+5, .4)): c.fill(np.exp(-((c.X-x-(c.Y-84)*.06)/1.5)**2)*np.clip((c.Y-72)/16, 0, 1)*(c.Y < 103)*hole, "#8e6430", k)   # iki kadin arasi: burun
# tuccarlar yuzun yanlarini keser
person(CX+41, 153, 66, ("#241c18", "#5a4a38"), turban="#8f8a78", arms=[[(-.10, -.78, .10), (.05, -.60, .09), (.16, -.63, .06)]], s=-1, w=.95)
person(CX-42, 152, 63, ("#2a1a0e", "#7a5424"), turban=None, arms=[[(-.08, -.78, .10), (.06, -.60, .09), (.17, -.68, .06)]], w=1)
lady(1, .8, 1.4); lady(-1, 0, .6)
c.solid(c.poly([(CX-50, 104), (CX-49, 94), (CX-45, 88.4), (CX-41, 88), (CX-37.6, 91), (CX-37, 96), (CX-38, 101), (CX-34, 106)], True), [(0, "#0c0705"), (.5, "#3a2412"), (1, "#b0803c")], L, 5); c.solid(c.ellipse(CX-39.6, 95.4, 2.4, 3.6), SK, L, 2)
# uc kadin: sagda, tek basina
def lady3(x, y, h):
    P = lambda q: [(x+u*h, y+v*h) for u, v in q]
    d = c.poly(P([(-.06, -.80), (.06, -.80), (.15, -.74), (.17, -.58), (.12, -.5), (.2, -.2), (.24, 0), (0, .02), (-.24, 0), (-.2, -.2), (-.12, -.5), (-.17, -.58), (-.15, -.74)]), True); cast(d, 4, 1, 1.4, .6); c.solid(d, BL, L, .14*h)
    c.solid(c.poly(P([(-.10, -.5), (.08, -.5), (.12, -.2), (.13, -.05), (-.13, -.05), (-.13, -.2)]), True), WH, L, .1*h, bump=np.sin((c.X-x)*1.4)*.3)
    c.solid(c.ellipse(x, y-.8*h, .13*h, .055*h), WH, L, 2); c.solid(c.ellipse(x, y-.90*h, .075*h, .085*h), BL, L, 2); c.solid(c.ellipse(x-.01*h, y-.885*h, .042*h, .055*h), SW, L, 2); c.solid(c.ellipse(x, y-.955*h, .13*h, .03*h), BL, L, 1)
lady3(210, 148, 48)
# solda pembe giysili, kolunu kadinlara uzatan adam
person(72, 157, 58, ("#8a3a30", "#d88468"), turban="#c89a50", arms=[[(.08, -.77, .08), (.26, -.74, .06), (.46, -.77, .035)]], skin="#a8683a")
# ---- kirmizi ortulu masa ----
tp = c.poly([(-9, 164), (60, 161), (150, 160), (299, 163), (299, 214), (-9, 214)])
fo = np.sin(c.X*.05-c.Y*.30+c.noise(12, 26)*9)*1.6+c.noise(6, 18)*8; c.mul(c.blur(tp, 1)*(1-tp), .4)
c.solid(tp, RD, L, 5, bump=fo); c.mul(np.clip((c.Y-176)/40, 0, 1)*tp, .4)
c.fill(c.stroke([(-9, 164.6), (60, 161.6), (150, 160.6), (299, 163.6)], .8)*tp, "#f0906a", .55)
# ---- kaide: bustun boynu ----
PD = [(0, "#120e08"), (.35, "#4a4028"), (.6, "#877848"), (.85, "#cdb878"), (1, "#f6e6ac")]
pd = c.poly(list(curve([(CX-12, 133), (CX-11, 141), (CX-9, 150), (CX-9.4, 159), (CX-13, 168), (CX-20, 176), (CX-22.6, 182), (CX-19, 186.6), (CX-9, 189), (CX, 189.6), (CX+9, 189), (CX+19, 186.6), (CX+22.6, 182), (CX+20, 176), (CX+13, 168), (CX+9.4, 159), (CX+9, 150), (CX+11, 141), (CX+12, 133)]))); cast(pd*(c.Y > 168), 12, 4, 3, .85)
c.solid(pd, PD, L, 11, bump=c.noise(1.4)*.35)
rim = c.poly([(CX-13.4, 131.4), (CX-9, 130), (CX-6, 131.6), (CX-2, 131), (CX+2, 132.4), (CX+6, 130.6), (CX+9, 131.4), (CX+13.4, 130.6), (CX+13, 136.4), (CX+6, 138.4), (CX, 139), (CX-6, 138.4), (CX-13, 136.4)]); c.mul(c.blur(c.shift(rim, 0, 2), 1)*pd, .4); c.solid(rim, PD, L, 3)
for q in ([(CX-4, 139), (CX-3, 144), (CX-4.4, 148), (CX-3, 152)], [(CX+8, 176), (CX+6, 181), (CX+8, 185)]): c.fill(c.stroke(q, .7, False), "#1a140a", .8)
# ---- meyvelik: ayakli genis tabak, armut ve elma ----
FX = 46; ST = [(0, "#14130f"), (.35, "#45453a"), (.6, "#7d7d68"), (.85, "#b6b498"), (1, "#eae4c4")]
ft = c.poly(list(curve([(FX-5, 160), (FX-4, 168), (FX-6, 176), (FX-14, 183), (FX-16, 187.6), (FX-9, 190.4), (FX, 191), (FX+9, 190.4), (FX+16, 187.6), (FX+14, 183), (FX+6, 176), (FX+4, 168), (FX+5, 160)]))); cast(ft*(c.Y > 172), 11, 4, 2.6, .85); c.solid(ft, ST, L, 8)
bw = c.poly([(FX-34, 151), (FX+34, 151), (FX+31, 154.6), (FX+20, 159), (FX+8, 162.4), (FX-8, 162.4), (FX-20, 159), (FX-31, 154.6)], True); c.mul(c.blur(c.shift(bw, 2, 5), 2)*ft, .3); c.solid(bw, ST, L, 6); c.fill(c.ellipse(FX, 151.4, 34, 3.9), "#d4ceac"); c.fill(c.ellipse(FX, 151.8, 32, 3), "#38362c")
YE = [(0, "#2c1a08"), (.4, "#7a5520"), (.65, "#bf9038"), (.88, "#eccb74"), (1, "#fff3c0")]
pr = c.poly([(FX-14, 126), (FX-10.6, 125.4), (FX-8.4, 129.4), (FX-6.4, 135), (FX-1.6, 140.4), (FX-1.4, 147.6), (FX-6, 152.8), (FX-13, 153.6), (FX-20.4, 151.6), (FX-22.6, 145), (FX-20, 138), (FX-16.4, 131.6)], True); c.solid(pr, YE, L, 9); c.fill(c.stroke([(FX-12.4, 126.4, 1.2), (FX-10.8, 120.4, .9)]), "#2a180a")
ap = c.poly([(FX+1, 142), (FX+7, 138.6), (FX+12, 140), (FX+17, 138.6), (FX+22, 143), (FX+21.6, 149), (FX+16, 153.6), (FX+7, 153.6), (FX+1.6, 149)], True); cast(ap, -0, 1, 1, .3); c.solid(ap, [(0, "#22070a"), (.45, "#6e241c"), (.75, "#b8553a"), (1, "#f4b884")], L, 8, bump=-B(FX+12, 140.6, 2.2, 3.4, 2.4)); c.fill(c.stroke([(FX+12, 141.6, .9), (FX+13.6, 136.6, .8)]), "#2a180a")
c.fill((c.Y > 151.8)*c.ellipse(FX, 151.4, 34, 3.9)*(1-c.ellipse(FX, 151.8, 32, 3)), "#d4ceac")
# ---- sagda sirti donuk kadin: turban, sal, elini cenesine dayamis ----
SKN = [(0, "#2a140a"), (.35, "#7c4a26"), (.6, "#bd824a"), (.85, "#e8ba7e"), (1, "#fbe4b6")]
SL = [(0, "#0a0c0c"), (.4, "#1f2a2a"), (.7, "#46584f"), (1, "#a0a488")]
ly = c.stroke([(232, 176, 10), (216, 179, 8.6), (202, 180.4, 6.6)]); cast(ly, 1, 3, 1.6, .8); c.solid(ly, SKN, L, 4)
def fingers(pts, w):
    for p in pts: m = c.stroke(p, w); c.mul(c.blur(c.shift(m, .3, .7), .4)*.5, .3); c.solid(m, SKN, L, 1.2)
hb = c.poly([(204, 176.6), (197, 176), (190, 178), (188, 181.6), (192, 184.4), (199, 184.4), (205, 183.4)], True); cast(hb, 0, 2, 1, .8); c.solid(hb, SKN, L, 3)
fingers([[(193, 178), (186, 178), (180, 181)], [(191, 180), (184, 181), (178.6, 184)], [(191, 182), (185, 183.6), (180.6, 186.4)], [(193, 183.6), (188, 185.6), (185, 187.8)], [(200, 177.6), (195, 174.6), (190.6, 174)]], 2.5)
up = c.stroke([(240, 134, 17), (228, 149, 14), (219, 164, 11.4)]); cast(c.ellipse(218, 168, 9, 4), 2, 2, 2, .8); c.solid(up, SKN, L, 7)
fo = c.stroke([(218.4, 165, 11.4), (218, 148, 10.4), (221.6, 132, 7.6), (224, 124, 6.2)]); c.mul(c.blur(c.shift(fo, 2.6, 1), 1.4)*up*(1-fo), .4); c.solid(fo, SKN, L, 5)
nk = c.poly([(238, 98), (256, 96), (260, 110), (270, 121), (250, 130), (236, 122), (240, 110)], True); c.solid(nk, SKN, L, 8)
hd = c.poly([(227.6, 88), (238, 78), (256, 82), (258, 98), (252, 108), (243, 112.6), (234, 113.4), (229.4, 110.6), (229, 106.6), (227.4, 104.6), (228.4, 101.6), (224.6, 98.6), (227.4, 93)], True); c.mul(c.blur(c.shift(hd, 2, 4), 2)*nk, .4); c.solid(hd, SKN, L, 8, bump=-B(231, 94.6, 3, 1.6, 1.2)+B(236, 103, 5, 5, 1.4)); c.fill(c.stroke([(229.2, 94.6, .5), (231, 95.2, .9), (233.6, 94.8, .5)]), "#2a120a", .9); c.fill(c.stroke([(228, 90.6, .6), (232, 89.4, 1), (236, 90.6, .5)]), "#4a2412", .8); c.fill(c.stroke([(228, 106.4, .5), (231.4, 106.6, .8)]), "#8c3426", .9)
c.solid(c.ellipse(249, 97, 3, 4.8, 8), SKN, L, 2, bump=-B(249, 97, 1.5, 2.6, 1.6))
ph = c.poly([(219, 126), (220, 119), (225, 114.4), (232, 113), (236, 115.6), (234, 120.4), (228, 124), (227, 128)], True); c.mul(c.blur(c.shift(ph, 1.6, 1), 1)*np.maximum(nk, hd)*.7, .3); c.solid(ph, SKN, L, 3.4)
fingers([[(222.6, 117), (225, 111.4), (229, 108.8)], [(225, 118), (229, 113.6), (234, 111.8)], [(226, 120.4), (231, 117), (236.4, 115.6)]], 2.4)
def hair(d):
    r = np.random.default_rng(4)
    for _ in range(46):
        x, y = r.uniform(250, 268), r.uniform(94, 100); a = r.uniform(1.1, 1.7); ph0 = r.uniform(0, 6)
        for i in range(12): q = (x+np.cos(a+.5*np.sin(i*.9+ph0))*1.6, y+np.sin(a)*1.6); d.line([x*SS, y*SS, q[0]*SS, q[1]*SS], fill=255, width=3); x, y = q
hm = c._draw(hair); hb2 = c.poly([(251, 90), (268, 88), (271, 100), (269, 112), (262, 118), (254, 110), (252, 100)], True); c.solid(hb2, [(0, "#1a0a04"), (.5, "#4e240e"), (1, "#a8642a")], L, 6, bump=np.sin(c.X*1.7+np.sin(c.Y*.5)*1.4)*.4); c.fill(c.shift(hm, .4, .4), "#2a1006", .8); c.fill(hm, "#a05a26", .75)
bk = c.poly([(299, 214), (222, 214), (223, 196), (227, 180), (229, 164), (229, 150), (233, 138), (242, 128), (254, 122), (268, 117), (280, 118), (299, 124)], True); cast(bk, -5, 3, 3, .5); c.solid(bk, SKN, L, 16, bump=B(262, 140, 13, 14, 4)); c.fill(hm*(c.Y > 112), "#6a3414", .5)
sh = c.poly([(299, 214), (216, 214), (220, 194), (225, 180), (227, 166), (228, 154), (232, 146), (240, 143), (252, 146), (268, 151), (284, 150), (299, 146)], True); cast(sh*1, 0, -1.6, 1.6, .0); c.mul(c.blur(c.shift(sh, -1, -2), 1.2)*bk*(1-sh), .4)
c.solid(sh, SL, L, 10, bump=np.sin(np.hypot(c.X-262, (c.Y-112)*.9)*.42+c.noise(16)*5)*1.5+B(256, 176, 16, 30, 5))
tu = c.poly([(226, 90), (225, 80), (230, 69), (241, 62), (255, 61), (267, 67), (273, 78), (272, 90), (264, 97), (254, 92), (244, 87), (234, 88)], True); cast(tu*1, -.6, 2.6, 1.2, .5)
TW = [(0, "#22262a"), (.35, "#6d7476"), (.6, "#aeb2a6"), (.85, "#e6e2cc"), (1, "#fffdf0")]
q = (c.X-268)*.62+(c.Y-92)*.9+4*np.sin((c.X-226)*.075); c.solid(tu, TW, L, 13, bump=np.sin(q*.62+c.noise(8)*2)*1.15)
for p in ([(262, 66), (268, 60), (274, 56), (276, 60), (272, 66), (268, 71)], [(266, 70), (276, 68), (283, 73), (285, 82), (280, 80), (274, 76), (267, 76)]):
    m = c.poly(p, True); c.mul(c.blur(c.shift(m, 0, 1.4), .8)*.5, .3); c.solid(m, TW, L, 4, bump=np.sin(c.X*.9+c.Y*.6)*.3)
c.solid(c.ellipse(266.4, 71, 4.6, 4), TW, L, 3)
c.save("voltaire")
