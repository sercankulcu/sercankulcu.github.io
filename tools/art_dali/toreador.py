"""The Hallucinogenic Toreador (1969-70) uzerine: kemer onunde tek Milo Venusu; basi goz, gogsu burun, beli agiz, ortusu gomlek ve kravat olur."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(216, 288, seed=21); L = np.array([.62, -.52, .58]); L /= np.linalg.norm(L)
G = lambda x, y, rx, ry, a=0: c.bump(x, y, rx, ry, 1, a)
rim = lambda x, y0: y0-16*((x-107)/107.)**2
# ---- gok ve arena ----
c.vgrad(0, 60, [(0, "#e9a63a"), (.5, "#f6cf66"), (1, "#fbe7a0")])
D = c.Y-rim(c.X, 0)                      # tribun yuksekligi
c.fill((D > 40).astype(float)*1.0, c.ramp((D-40)/46, [(0, "#8a3a22"), (.4, "#a8402a"), (1, "#c9582f")]))
sun = np.clip((c.X-96-(c.Y-40)*.5)/8, 0, 1)
for i in range(7):                        # basamaklar
    y = 60+i*3.6; c.fill(np.clip(1-abs(D-y)/.7, 0, 1), "#f0b46a", .55*(.35+.65*1)); c.fill(np.clip(1-abs(D-y-1.5)/1.0, 0, 1), "#5a1a18", .5)
rr = np.random.default_rng(4)             # seyirciler: renkli noktalar
def crowd(d, pick):
    r = np.random.default_rng(4)
    for i in range(1500):
        x = r.uniform(0, 216); k = r.integers(0, 7); y = rim(x, 58.6+k*3.6); q = r.integers(0, 5)
        if q == pick: d.ellipse([(x-.8)*SS, (y-.9)*SS, (x+.8)*SS, (y+.8)*SS], fill=255)
for q, col in enumerate(("#f6d9a0", "#d9342a", "#f2b632", "#35514a", "#7a2a2a")): c.fill(c._draw(lambda d: crowd(d, q)), col, .8)
# kemerler ve ust sirada kucuk Venusler
back = ((D > 36) & (D < 58)).astype(float); c.fill(back, c.ramp((D-36)/22, [(0, "#d98d4a"), (1, "#a8552f")]))
def arches(d):
    for i in range(-1, 19):
        x = 6+i*12.2; y = float(rim(x, 0)); d.rectangle([(x-3.6)*SS, (y+45)*SS, (x+3.6)*SS, (y+57)*SS], fill=255); d.ellipse([(x-3.6)*SS, (y+41.4)*SS, (x+3.6)*SS, (y+48.6)*SS], fill=255)
ar = c._draw(arches); c.fill(ar, "#4a1518"); c.fill(ar*np.clip(c.shift(1-ar, 1.4, 0), 0, 1), "#7e2c22")
c.fill(np.clip(1-abs(D-37)/1.1, 0, 1), "#ffe6ae"); c.fill(np.clip(1-abs(D-57.6)/1.0, 0, 1), "#f2c17c")
def tiny(d, x, y, k):
    P = lambda pts: [((x+a*k)*SS, (y+b*k)*SS) for a, b in pts]
    d.ellipse(P([(-1.1, -17), (1.1, -14.2)]), fill=255)
    d.polygon(P([(-.5, -14.6), (.6, -14.6), (2.3, -13.4), (2.1, -11), (1.3, -9.6), (2.2, -7.6), (2.5, -3), (2.2, 0), (-2, 0), (-2.2, -4), (-1.9, -7.6), (-1.2, -9.6), (-2.3, -13.2)]), fill=255)
def row(d, dx=0):
    for i in range(-1, 19):
        x = 6+i*12.2; tiny(d, x+dx, float(rim(x, 36.4)), .72)
c.fill(c._draw(row), "#6e2a22"); c.fill(c._draw(lambda d: row(d, .5))*c._draw(row)*c.blur(c.shift(c._draw(row), 0, 0), .3), "#f2dcae", .8)
def arcv(d):
    for i in range(-1, 19):
        x = 6+i*12.2; tiny(d, x, float(rim(x, 57)), .68)
c.fill(c._draw(arcv), "#e3b27c", .85)
# kizil perde ve kum
c.fill(((D > 84) & (D < 93)).astype(float), c.ramp((D-84)/9, [(0, "#d8362a"), (1, "#7c1519")])); c.fill(np.clip(1-abs(D-84.4)/.8, 0, 1), "#ffd27a")
sand = (D > 93).astype(float); c.fill(sand, c.ramp((c.Y-84)/204, [(0, "#eab04f"), (.35, "#dd8f3c"), (.65, "#c4622c"), (1, "#7a2a1c")]))
c.px *= 1+((c.noise(.8, 4)-.5)*.16*sand)[..., None]
sd = c.poly([(-5, 80), (60, 84), (26, 292), (-5, 292)]); c.mul(c.blur(sd, 4)*sand, .55)
# sagda Cap de Creus kayaliklari
m = c.poly([(220, 104), (208, 110), (200, 122), (193, 127), (188, 140), (180, 146), (176, 160), (170, 170), (168, 232), (220, 244)])
z = c.noise(9, 6)*17+c.noise(3.4, 2)*2; c.mul(c.blur(m, 3), .7); c.fill(m, c.ramp(np.clip(c.light(z, (.7, -.55, .5))*.75+.2, 0, 1), [(0, "#6e3440"), (.4, "#a86058"), (.7, "#e09a86"), (1, "#ffe2b0")]))

sh = lambda m, a: c.fill(np.clip(m, 0, 1), "#5a2216", a)      # sicak golge
# ---- olculer: K heykel basi, CX heykel ekseni, yuzun ekseni FX ----
K, CX, Y0 = 25.5, 92, 85; FX = CX+.45*K
F = lambda a, b, *q: (CX+a*K, Y0+b*K)+tuple(w*K for w in q)
# duvar: kemerin ici gunesli tas, disi golgede
wall = ((D > 93) & (c.Y < 196)).astype(float)
def archp(r, y1=300, top=0):               # kemer acikligi, yuzun tepesi ve sakaklari
    return c.poly([(FX-r, y1)]+[(FX+r*np.cos(t), 108-(56+top)*np.sin(t)) for t in np.linspace(np.pi, 0, 60)]+[(FX+r, y1)])
face = c.poly([(FX-49, 90), (FX-44, 72), (FX-26, 57), (FX, 52), (FX+26, 57), (FX+44, 72), (FX+49, 90), (FX+48, 122), (FX+43, 150), (FX+30, 175), (FX+14, 189), (FX-14, 189), (FX-30, 175), (FX-43, 150), (FX-48, 122)], True)
out = archp(60, 300, 9)
c.fill(c.blur(out, 6)*np.clip((215-c.Y)/40, 0, 1), "#3a1a1a", .62)
c.fill(c.blur(c.poly([(FX-26, 176), (FX-58, 196), (FX-66, 215), (FX-66, 262), (FX+66, 262), (FX+66, 215), (FX+58, 196), (FX+26, 176)]), 3), "#3a1420", .55)
FL = [(0, "#3f1c16"), (.25, "#83452f"), (.5, "#c98a60"), (.72, "#eebe8e"), (.88, "#fbe0b6"), (1, "#fff6dc")]
q = np.clip((c.Y-118)/45, 0, 1); sf = c.blur(face, 1.2)*(1-q)+c.blur(face, 5)*q; c.fill(sf, c.ramp(np.clip(.76-.10*(c.X-FX)/49-.0012*(c.Y-100)+(c.noise(2, 5)-.5)*.05, 0, 1), FL))
# yanaklar cene cizgisine dogru doner
edge = np.clip(1-c.blur(face, 9)*1.0, 0, 1)*sf; sh(edge*1.5*np.clip((c.Y-60)/60, .3, 1), .5)
sh(G(FX+47, 140, 20, 40)*sf, .42); sh(G(FX-46, 158, 13, 20)*sf, .32)
band = np.clip(archp(57, 300, 7)-archp(49), 0, 1)*np.clip((150-c.Y)/50, 0, 1)
c.fill(band, c.ramp(np.clip((c.X-FX)/-110+.55+(np.hypot(c.X-FX, (c.Y-108))-50)*.03, 0, 1), [(0, "#8f3f3c"), (.4, "#d47f70"), (.7, "#f0b09a"), (1, "#ffe0c8")]))
# kemerin alt golgesi ve iki kor kemer: kaslar
c.mul(c.blur(np.clip(face-c.shift(face, 0, 5), 0, 1), 2)*np.clip((80-c.Y)/14, 0, 1), .55)
E1, E2 = F(-.42, .5), F(1.32, .5)
for (x, y), s in ((E1, 1), (E2, -1)):
    sh(G(x-1*s, y, 18, 10), .46)
    c.fill(c.blur(c.stroke([(x-17*s, y-8, 1.6), (x-8*s, y-15, 4.4), (x+5*s, y-14.5, 5.4), (x+13*s, y-10, 3.4)]), .9), "#3a1812", .60)

STN = [(0, "#4a231a"), (.25, "#8f5438"), (.5, "#cf976c"), (.72, "#efc597"), (.88, "#fce4bc"), (1, "#fffaea")]
STD = [(0, "#35161a"), (.3, "#7a4434"), (.55, "#b97f58"), (.8, "#e2b482"), (1, "#ffe9c0")]
SKC = {"w": [(0, "#4d4454"), (.3, "#94888f"), (.55, "#d2c8bc"), (.78, "#f5eeda"), (1, "#ffffff")],
       "r": [(0, "#2e0510"), (.35, "#7c1118"), (.6, "#c42422"), (.82, "#ee5238"), (1, "#ffc498")],
       "o": [(0, "#3f1d10"), (.35, "#7d4a1e"), (.6, "#b97e2e"), (.82, "#e2b356"), (1, "#fde8ac")]}
LL = np.array([-.55, -.6, .58]); LL /= np.linalg.norm(LL)
L2 = LL
def statue(cx, y0, k, s, skirt, stone, main=False):
    T = lambda p: [(cx+s*a*k, y0+b*k)+tuple(w*k for w in q) for a, b, *q in p]
    B = lambda a, b, rx, ry, h, an=0: c.bump(cx+s*a*k, y0+b*k, rx*k, ry*k, h*k, an*s)
    fold = lambda paths, w, h: sum(c.blur(c.stroke(T([(a, b, w) for a, b in p])), w*k*.4)*h*k for p in paths)
    # etek: agirlik bir bacakta, oteki diz onde; kumas kalcadan dokulur
    sk = c.poly(T([(-.62, 3.82), (-.74, 4.4), (-.80, 5.2), (-.70, 6.2), (-.66, 7.1), (-.80, 7.95), (-.4, 8.12), (.1, 8.0), (.6, 8.14), (1.1, 8.02), (1.55, 8.1), (1.46, 7.2), (1.42, 6.1), (1.46, 5.1), (1.40, 4.35), (1.20, 3.72), (.7, 3.98), (0, 4.02)]), True)
    c.mul(c.blur(c.shift(sk, 3.4, 1.6), 2.4)*(1-sk), .55)
    P = [[(1.25, 4.0), (.9, 4.7+.3*i), (.1-.10*i, 5.0+.42*i), (-.55+.02*i, 5.0+.5*i)] for i in range(4)]
    Q = [[(1.30-.1*j, 4.3), (1.32-.16*j, 6), (1.36-.24*j, 8.1)] for j in range(4)]+[[(-.52+.2*j, 6.9), (-.60+.26*j, 8.1)] for j in range(4)]
    b = fold(P, .15, .20)+fold(Q, .12, .17)+B(-.05, 5.7, .42, .8, .34)+B(.0, 4.7, .5, .7, .16)
    c.solid(sk, SKC[skirt], LL, .8*k, bump=b)
    # govde: S egrisi, yumusak tas
    bd = c.poly(T([(-.42, 1.18), (-.60, 1.34), (-.98, 1.5), (-1.08, 1.85), (-.86, 2.2), (-.62, 2.55), (-.40, 2.95), (-.42, 3.3), (-.60, 3.75), (-.5, 4.1), (.6, 4.2), (1.26, 3.95), (1.24, 3.55), (1.06, 3.15), (.98, 2.8), (1.00, 2.4), (1.10, 2.0), (1.12, 1.68), (.82, 1.42), (.30, 1.32), (-.02, 1.2)]), True)
    nk = c.stroke(T([(-.40, .85, .38), (-.31, 1.12, .40), (-.20, 1.42, .66)]))
    a1, a2 = c.stroke(T([(-.86, 1.76, .46), (-1.08, 2.2, .40), (-1.12, 2.52, .35)])), c.stroke(T([(.96, 1.74, .42), (1.14, 1.98, .36)]))
    bd = np.maximum(np.maximum(bd, nk), np.maximum(a1, a2))
    c.fill(c.blur(c.shift(bd, 2.6, 1.4), 1.8)*(1-bd), "#4a1a14", .34 if main else .45)
    b = B(.48, 1.95, .34, .36, .20)+B(-.42, 1.95, .34, .36, .07 if main else .15)-B(.05, 1.9, .10, .4, .05 if main else .03)-(0 if main else B(.40, 3.34, .05, .09, .05))-fold([[(-.28, 2.95), (.05, 2.55), (.24, 2.42), (.45, 2.52), (.86, 2.9)]], .20, 0 if main else .05)+B(.38, 3.55, .42, .36, .10)
    b = b-fold([[(-.72, 1.75), (-.84, 2.2), (-.86, 2.6)]], .07, .10)-fold([[(.92, 1.85), (.98, 2.2)]], .07, .08)-fold([[(-.30, 1.5), (.0, 1.62), (.5, 1.52)]], .06, .03)
    c.solid(bd, stone, LL, .5*k, bump=b)
    for a, b_ in ((-1.12, 2.62), (1.16, 2.06)):
        e = T([(a, b_)])[0]; c.fill(c.ellipse(e[0], e[1], .13*k, .07*k), "#8a5038", .75)
    # kalcada kivrilan rulo
    c.solid(c.stroke(T([(-.58, 3.92, .20), (0, 4.10, .27), (.65, 4.04, .29), (1.22, 3.74, .22)])), SKC[skirt], LL, .13*k, bump=c.noise(.5, 1.4)*.9)
    # boyun ve bas: hafif yana donuk, dalgali sac, topuz
    c.fill(c.blur(c.stroke(T([(-.50, 1.0, .1), (-.36, 1.06, .2), (-.2, 1.0, .1)])), .06*k), '#5a2216', .6)
    h = lambda p: T([(a-.42, b) for a, b in p])
    hd = c.poly(h([(-.30, .12), (-.38, .42), (-.33, .72), (-.16, .97), (.02, 1.02), (.18, .92), (.32, .62), (.36, .3), (.22, .02), (0, -.06)]), True)
    c.solid(hd, stone, LL, .34*k, bump=B(-.50, .6, .06, .2, .07)-B(-.63, .48, .10, .06, .06)-B(-.36, .48, .10, .06, .06)+B(-.50, .8, .1, .05, .03))
    ex = [T([(a, .49)])[0] for a in (-.63, -.35)]
    for x, y in ex: c.fill(c.blur(c.ellipse(x, y, .085*k, .045*k), .25), "#43201a", .8)
    c.fill(c.stroke(T([(-.60, .80, .03), (-.50, .795, .06), (-.40, .80, .03)])), "#6e3428", .75); c.fill(c.stroke(T([(-.54, .67, .03), (-.46, .675, .03)])), "#7a4030", .6)
    hr = c.poly(h([(-.40, .56), (-.44, .30), (-.34, .02), (-.05, -.15), (.24, -.08), (.46, .12), (.60, .32), (.54, .56), (.38, .64), (.30, .46), (.16, .26), (-.04, .17), (-.24, .28), (-.33, .48)]), True)
    HR = [(0, "#1c0b0a"), (.45, "#55291c"), (.75, "#9a6240"), (1, "#e3b684")]
    c.solid(hr, HR if main else stone, LL, .2*k, bump=np.sin((c.Y-y0)/k*17+3*np.cos((c.X-cx)/k*3.6))*.03*k)
    if main:
        hh = np.maximum(hd, hr); c.fill(hh*np.clip(1-abs(c.Y-y0-.42*k)/(.50*k), 0, 1)**.7, "#40160d", .76)
        c.fill(hh*np.clip((c.Y-y0-.72*k)/(.2*k), 0, 1), '#e8b586', .45)
        c.fill(c.stroke(T([(-.86, .30, .02), (-.80, .55, .03), (-.70, .82, .03)])), "#e9b07c", .7)
    return sk
# arkadaki siradaki heykeller
for x, y in (E1,): sh(G(x-10, y+.5, 9, 5), .66); sh(G(x+13, y+1, 6, 5), .5)
statue(23, 112, 19.5, 1, "o", STD); statue(180, 108, 20.5, 1, "r", STD)
# asil heykel: basinin golgesi duvarda ikinci goz
hs = c.poly([(E2[0]+a*K, E2[1]+(b-.5)*K) for a, b in ((-.44, .5), (-.46, .28), (-.30, .02), (0, -.10), (.30, 0), (.50, .26), (.56, .46), (.44, .60), (.30, .74), (.14, .96), (-.08, 1.0), (-.28, .80))], True)
c.fill(c.blur(hs, 1.6)*np.clip(1-abs(c.Y-E2[1]+1)/17, 0, 1)**.7, "#4a1c14", .72)
c.fill(np.clip(G(E2[0], E2[1]-.5, 7, 5)*1.3, 0, 1), "#1c0908", .45)
c.fill(c.blur(c.stroke([(E2[0]-15, E2[1]+2, 1), (E2[0], E2[1]-6.5, 2.4), (E2[0]+16, E2[1]+1, 1)]), .8), "#2a100c", .5)
sk = statue(CX, Y0, K, 1, "w", STN, True)
# yesil kumas: kravat, beyaz ortunun kivrimlari icinde
t = c.poly([F(.28, 4.18), F(.64, 4.16), F(.72, 4.42), F(.58, 4.66), F(.84, 5.9), F(.50, 6.6), F(.14, 5.9), F(.38, 4.66), F(.22, 4.42)], True)
c.mul(c.blur(c.shift(t, 1.5, 1.5), 1.2), .6); c.solid(t, [(0, "#06231c"), (.5, "#14604a"), (.8, "#3fa070"), (1, "#b6e6a0")], LL, 5, bump=sum(c.blur(c.stroke([F(.45+.08*j, 4.6), F(.45+.17*j, 6.5)], 1.2), .8) for j in (-1.6, 0, 1.6))*1.4)
# ---- yuzun genis tonlari, heykelin kendi golgeleri ----
sh(G(*F(.46, 2.36), 11, 3.4)*1.2, .66)          # gogus alti: burun deligi golgesi
sh(G(*F(.93, 1.75), 6, 15), .36); sh(G(*F(.02, 2.22), 5, 5), .30); sh(G(*F(.92, 2.25), 4.5, 5), .34)
c.fill(np.clip(G(*F(.44, 1.45), 5.6, 21), 0, 1), "#fff0cc", .5)  # burun sirti
lip = c.poly([F(-.18, 2.98), F(.20, 2.80), F(.45, 2.86), F(.70, 2.80), F(1.06, 2.96), F(.76, 3.14), F(.45, 3.20), F(.14, 3.14)], True)
c.fill(c.blur(lip, 1.0), "#a8402e", .55); c.fill(c.blur(c.stroke([F(-.22, 2.98, .03), F(.18, 2.95, .07), F(.45, 2.99, .08), F(.72, 2.95, .07), F(1.10, 2.96, .03)]), .5), "#3f120e", .8)
sh(G(*F(.45, 3.36), 12, 3), .42)
# gozyasi, ensenin yaninda
c.solid(c.poly([(E1[0]-10, E1[1]+9), (E1[0]-8.4, E1[1]+14), (E1[0]-8.8, E1[1]+16.6), (E1[0]-10.4, E1[1]+17.4), (E1[0]-12, E1[1]+16), (E1[0]-11.6, E1[1]+13)], True), [(0, "#7d8fa0"), (.6, "#dfe9ea"), (1, "#ffffff")], LL, 2.5)
# ---- sinekler: sapka, sac filesi, omuz ----
fl = []
for r in range(5):
    for i in range(19-r): u = -1+2*i/(18-r); fl.append((FX+u*(57-r*3), 66-r*4.4-24*(1-u*u)**.8, .95, 0))
for s in (-1, 1):
    for a in range(3):
        for i in range(13-a*2): fl.append((FX+s*(55+a*4.6-i*i*.09), 88+i*6.0+a*2, .78, .5*s))
def flies(d, wing):
    for x, y, k, a in fl:
        ca, sa = np.cos(a), np.sin(a); P = lambda u, v: ((x+(u*ca-v*sa)*k)*SS, (y+(u*sa+v*ca)*k)*SS)
        if wing:
            for s in (-1, 1): d.polygon([P(0, -.5), P(s*2.3, .8), P(s*1.9, 2.1), P(s*.4, 1.2)], fill=255)
        else:
            d.polygon([P(0, -1.6), P(.9, -.4), P(.7, 1.6), P(0, 2.4), P(-.7, 1.6), P(-.9, -.4)], fill=255); q = P(0, -1.6); d.ellipse([q[0]-.75*k*SS, q[1]-.6*k*SS, q[0]+.75*k*SS, q[1]+.6*k*SS], fill=255)
cap = c.blur(c.poly([(FX-63, 84), (FX-69, 73), (FX-62, 59), (FX-40, 34), (FX-20, 24), (FX, 21), (FX+20, 24), (FX+40, 34), (FX+62, 59), (FX+69, 73), (FX+63, 84), (FX+56, 72), (FX+36, 52), (FX, 43.5), (FX-36, 52), (FX-56, 72)], True), .9); c.fill(cap, "#1c0c14", .74)
c.fill(c._draw(lambda d: flies(d, 1)), "#b9b3c4", .75); c.fill(c._draw(lambda d: flies(d, 0)), "#0c070c")
# ---- Gala, sag ustte altin isik icinde ----
gx, gy = 185, 34
c.fill(np.clip(G(gx, gy, 25, 27)*1.4, 0, 1), "#ffe07a", .8); clip = c.blur(c.ellipse(gx, gy, 18, 19), 1.6)
HRG = [(0, "#140807"), (.5, "#3c1c14"), (.8, "#7a4426"), (1, "#c98a4e")]; GS = [(0, "#5c2c1c"), (.35, "#a8684a"), (.6, "#dfa57a"), (.82, "#f8d6a8"), (1, "#fff6de")]
c.solid(c.poly([(gx-12, gy+9), (gx-13.5, gy-4), (gx-9, gy-14), (gx, gy-17), (gx+9, gy-14), (gx+13.5, gy-4), (gx+12, gy+9), (gx+6, gy+13), (gx-6, gy+13)], True)*clip, HRG, L, 5, bump=c.noise(1.2, .5)*1.5)
c.solid(c.poly([(gx-19, gy+24), (gx-13, gy+15), (gx-4, gy+13), (gx+4, gy+13), (gx+13, gy+15), (gx+19, gy+24)], True)*clip, [(0, "#3a1008"), (.6, "#a34420"), (1, "#f0a050")], L, 4); c.solid(c.stroke([(gx, gy+5, 7), (gx, gy+15, 8)])*clip, GS, L, 3)
fm = c.poly([(gx-8.4, gy-7), (gx-8.6, gy), (gx-6.6, gy+6), (gx-2.4, gy+10.4), (gx+2, gy+10.4), (gx+6.4, gy+6), (gx+8.6, gy), (gx+8.4, gy-7), (gx+4, gy-11.6), (gx-4, gy-11.6)], True)
c.solid(fm, GS, L, 6, bump=c.bump(gx+.2, gy+.6, 1.3, 4.4, 1.6)+c.bump(gx-5, gy+3, 2.4, 2, .8)+c.bump(gx+5, gy+3, 2.4, 2, .8)-c.bump(gx-3.8, gy-1.8, 2.4, 1.4, 1)-c.bump(gx+3.8, gy-1.8, 2.4, 1.4, 1))
for s in (-1, 1): c.fill(c.stroke([(gx+s*1.8, gy-3.6, .7), (gx+s*4, gy-4.4, 1.1), (gx+s*6.4, gy-3.8, .5)]), "#2c120c"); c.fill(c.ellipse(gx+s*3.8, gy-1.6, 1.7, .9), "#2a120e"); c.fill(c.ellipse(gx+s*3.8+.6, gy-2, .5, .4), "#ffffff")
c.fill(c.ellipse(gx, gy+3.9, 1.7, .5), "#6e3422", .7); c.fill(c.stroke([(gx-2.8, gy+6.7, .5), (gx, gy+6.3, 1.2), (gx+2.8, gy+6.8, .5)]), "#9c2a22")
# ---- kan golu, koy, sari yatak ----
blood = c.poly([(150, 268), (140, 258), (120, 254), (98, 255), (76, 260), (62, 269), (60, 280), (72, 292), (150, 292), (160, 280)], True); c.fill(c.blur(blood, .4), "#7e0f14"); c.fill(c.stroke([(150, 262), (120, 255), (90, 257), (66, 267)], .7), "#e8604a", .7)
bay = c.poly([(140, 268), (124, 261), (104, 260), (84, 264), (70, 272), (72, 281), (82, 292), (140, 292), (148, 280)], True); c.fill(c.blur(bay, .5), c.ramp((c.Y-259)/29+(c.noise(.4, 7)-.5)*.5, [(0, "#bfe6d6"), (.35, "#4fb0b8"), (1, "#175f86")])); c.fill(c.stroke([(140, 268.6), (124, 261.6), (104, 260.6), (84, 264.6), (70, 272.6)], .8), "#fff2d0", .9)
c.mul(c.blur(c.ellipse(105, 276.5, 15, 2.6), .7), .5); c.solid(c.poly([(92, 270.6), (118, 268.6), (121, 273.4), (93, 276)]), [(0, "#a86a08"), (.5, "#f0b81e"), (1, "#fff3a0")], L, 1.8, bump=np.sin(c.X*2.4)*.25)
c.solid(c.stroke([(97, 271, 2.6), (103, 270.4, 3.2), (108, 270.8, 2.6), (116, 270.8, 1.6)]), [(0, "#3a1010"), (.6, "#2f5fa0"), (1, "#bcd8f0")], L, 1.6); c.solid(c.ellipse(94.6, 270.6, 1.7, 1.5), GS, L, 1.4); c.fill(c.stroke([(109, 270.8), (117, 271)], 1.3, False), "#e0a077")
# ---- boga basi, sag altta ----
BL = [(0, "#050308"), (.4, "#1c1420"), (.7, "#4a3a4c"), (.88, "#8f7c86"), (1, "#f0dcc8")]
bh = c.poly([(220, 226), (204, 228), (190, 236), (178, 244), (166, 253), (154, 259), (148, 266), (152, 273), (163, 276), (178, 274), (194, 276), (220, 284)], True); c.mul(c.blur(c.shift(bh, -3, 4), 2.4), .4)
hor = c.stroke([(186, 238, 7), (180, 226, 5.4), (168, 217, 3.6), (156, 216, 1.4)]); c.solid(hor, [(0, "#4a3626"), (.5, "#b99c74"), (.8, "#eedcb4"), (1, "#ffffff")], L, 2.6); c.fill(hor*np.clip((166-c.X)/9, 0, 1), "#2c1a18", .7)
c.solid(bh, BL, L, 13, bump=c.noise(2.6, 1.6)*1.3+c.bump(184, 246, 9, 6, 4)+c.bump(158, 262, 7, 6, 3)-c.bump(172, 268, 9, 3, 2))
c.solid(c.poly([(196, 236), (206, 226), (216, 224), (210, 236), (202, 242)], True), BL, L, 4)
c.fill(c.ellipse(182, 250, 3.6, 2.6, -20), "#0a0406"); c.fill(c.ellipse(182, 250.4, 2.4, 1.7, -20), "#b8761e"); c.fill(c.ellipse(182, 250.4, 1.1, 1.2), "#050204"); c.fill(c.ellipse(183, 249.6, .6, .5), "#ffffff")
c.fill(c.ellipse(152.5, 264, 1.5, 2, 20), "#020102"); c.fill(c.stroke([(151, 270, .6), (160, 270.6, 1.3), (170, 268.6, .6)]), "#c4202a", .9)
c.fill(c.stroke([(153, 271, 2.2), (150, 277, 1.8), (144, 280, 3.4)]), "#c4161c"); c.fill(c.stroke([(157, 272, .8), (156, 281, .7), (157, 286, 1.2)]), "#efe6dc", .75)
r = np.random.default_rng(8)            # renkli noktalar patlamasi
for i in range(74):
    x, y = r.uniform(186, 217), r.uniform(228, 286); q = r.uniform(1.1, 2.5); col = ["#e8362c", "#f7c52e", "#2f7fc0", "#3f9f5a", "#f3efe0", "#e8792a", "#7a3f98"][i % 7]
    if x > 190+abs(y-256)*.16: c.solid(c.ellipse(x, y, q, q), [(0, "#120810"), (.5, col), (.86, col), (1, "#ffffff")], (.3, -.3, .9), q)
# ---- denizci giysili cocuk, sol altta, cemberiyle ----
bx, by = 26, 280; NV = [(0, "#05091c"), (.45, "#1b2f62"), (.75, "#4066a4"), (1, "#c4d8ee")]; WH = SKC["w"]
c.mul(c.blur(c.poly([(bx+8, by-1), (bx-26, by+4), (bx-26, by+8), (bx+8, by+3)]), 1), .45)
hoop = np.clip(1-abs(np.hypot((c.X-bx-20)/11.5, (c.Y-by+15)/15)-1)*11.5/1.0, 0, 1); c.fill(hoop, "#2a1208"); c.fill(hoop*(c.shift(hoop, .5, .5)), "#d99a4c", .9)
for s in (-1, 1): c.solid(c.stroke([(bx+s*3.4, by-16, 4.6), (bx+s*3.5, by-7, 3.8), (bx+s*3.5, by-2, 3.2)]), GS, L, 2); c.solid(c.stroke([(bx+s*3.5, by-6, 3.8), (bx+s*3.5, by-2, 3.6)]), WH, L, 1.6); c.solid(c.stroke([(bx+s*3.3, by, 3.8), (bx+s*5, by+.6, 3.2)]), BL, L, 1.6)
c.solid(c.poly([(bx-7.6, by-25), (bx+7.6, by-25), (bx+8.2, by-14), (bx+.8, by-13), (bx, by-17), (bx-.8, by-13), (bx-8.2, by-14)]), NV, L, 3, bump=c.noise(2, .8)*.4)
c.solid(c.stroke([(bx+7, by-37, 4.8), (bx+11.5, by-30, 4.2), (bx+13, by-25, 3.4)]), WH, L, 2); c.solid(c.ellipse(bx+13.2, by-23.4, 1.9, 2), GS, L, 1.6); c.solid(c.stroke([(bx-7, by-37, 4.8), (bx-10, by-29, 4.2), (bx-9.4, by-23, 3.4)]), WH, L, 2)
c.solid(c.poly([(bx-7.6, by-39), (bx+7.6, by-39), (bx+8, by-24), (bx-8, by-24)], False), WH, L, 5, bump=c.noise(1.6, .9)*1.4)
c.solid(c.poly([(bx-7.8, by-40), (bx+7.8, by-40), (bx+7, by-31.6), (bx-7, by-31.6)]), NV, L, 2); c.fill(c.stroke([(bx-6.4, by-39), (bx-6, by-32.8), (bx+6, by-32.8), (bx+6.4, by-39)], .7, False), "#f4f0e4")
c.solid(c.stroke([(bx, by-41, 4), (bx, by-38, 4.4)]), GS, L, 2); c.solid(c.ellipse(bx+.4, by-46.4, 5.4, 6.2), GS, L, 4); c.solid(c.poly([(bx-5.6, by-44), (bx-5.8, by-49), (bx-2, by-53), (bx+4, by-52.6), (bx+6, by-48), (bx+4.8, by-43.6), (bx+2, by-41.6), (bx-3, by-41.6)], True), HRG, L, 4, bump=c.noise(1, .5)*1.2)
c.solid(c.ellipse(bx+.2, by-52, 7.6, 3), WH, L, 2.4); c.fill(c.stroke([(bx-6.4, by-50.2, 1.6), (bx, by-49.2, 1.8), (bx+6.6, by-50.4, 1.6)]), "#1b2f62")
c.save("toreador", colors=150)
