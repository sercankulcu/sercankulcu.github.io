"""Eucharistic Still Life (1952) uzerine: caprazlama serilmis ak ortu, uc balik (ucan balik, dil baligi, uskumru), iki yuvarlak ekmek, karanlik fon."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 192, seed=5); L = np.array([-.70, -.42, .50]); L /= np.linalg.norm(L)
HV = L+np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
# ---- karanlik fon ----
glow = np.exp(-((c.X-40)/130)**2-((c.Y-60)/52)**2)
c.fill(np.ones_like(c.X), c.ramp(np.clip(glow+(c.noise(14, 20)-.5)*.14, 0, 1), [(0, "#0a0706"), (.4, "#1c120d"), (.75, "#35211a"), (1, "#4b2f20")]))
# ---- koyu ahsap masa ----
E0 = 168; edge = E0-c.X*.012; tab = ((c.Y > 63-c.X*.01) & (c.Y < edge)).astype(float); fr = (c.Y >= edge).astype(float)
wd = c.noise(.8, 22)*.6+c.noise(2.5, 30)*.4
c.fill(tab, c.ramp(np.clip(wd*.75+.12-c.X/288*.22+(c.Y-63)/420, 0, 1), [(0, "#160d09"), (.4, "#3a2114"), (.7, "#62391f"), (1, "#8d5a30")]))
c.fill(fr, c.ramp(np.clip(wd*.5+.02-c.X/288*.12, 0, 1), [(0, "#0e0806"), (.5, "#2c1910"), (1, "#5a3520")]))
c.fill(c.blur(c.stroke([(0, E0), (288, E0-3.4)], .9, False), .25), "#b27a45", .55)
# ---- ortu: kosesi bize bakan kare, perspektif izgara ----
def homog(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst): A += [[x, y, 1, 0, 0, 0, -u*x, -u*y, -u], [0, 0, 0, x, y, 1, -v*x, -v*y, -v]]
    return np.linalg.svd(np.array(A))[2][-1].reshape(3, 3)
Q = [(3, 98), (152, 50), (286, 104), (128, 206)]; Hm = homog(Q, [(0, 0), (4, 0), (4, 4), (0, 4)])
w = Hm[2, 0]*c.X+Hm[2, 1]*c.Y+Hm[2, 2]; U = (Hm[0, 0]*c.X+Hm[0, 1]*c.Y+Hm[0, 2])/w; V = (Hm[1, 0]*c.X+Hm[1, 1]*c.Y+Hm[1, 2])/w
U = U+(c.noise(9, 16)-.5)*.10; V = V+(c.noise(9, 16)-.5)*.10
sd = lambda q: np.clip((q)*c.w/9, 0, 1)
flat = sd(U)*sd(4-U)*sd(V)*sd(4-V)*(c.Y < edge)
ex = 128; xl, xr = 80, 190   # masadan sarkan ucun ust genisligi
hang = c.poly([(xl-1, E0-1.2), (88, E0+4.5), (100, E0+10.5), (113, E0+17), (126, E0+21), (137, E0+18), (152, E0+11.5), (170, E0+4.6), (xr, E0-2.6)])*(c.Y >= edge-.3)
LIN = [(0, "#2f2927"), (.25, "#6c6157"), (.5, "#aea08a"), (.75, "#e6dcc4"), (1, "#fffcf0")]
cl = np.maximum(flat, hang)
c.mul(c.blur(c.shift(cl, 2.4, 1.6), 1)*(1-cl), .35)
fu, fv = U-np.floor(U), V-np.floor(V)
pu, pv = np.where(np.floor(U)%2 == 0, 1, -1), np.where(np.floor(V)%2 == 0, 1, -1)
tilt = .075*pu*np.cos(fu*np.pi)+.060*pv*np.cos(fv*np.pi)
du, dv = np.minimum(fu, 1-fu), np.minimum(fv, 1-fv); iu, iv = (U > .3)*(U < 3.7), (V > .3)*(V < 3.7)
cre = np.exp(-(du/.020)**2)*iu+np.exp(-(dv/.020)**2)*iv; lit = np.exp(-((fu-.055)/.03)**2)*iu+np.exp(-((fv-.055)/.03)**2)*iv
wav = (c.noise(6, 14)-.5)*.24
t = .84+tilt+wav-cre*.15+lit*.07-np.clip((c.X-120)/190, 0, 1)*.20-np.clip((84-c.Y)/50, 0, 1)*.10+(c.noise(.5, .5)-.5)*.035
c.fill(flat, c.ramp(np.clip(t, 0, 1), LIN))
z = sum(h0*np.exp(-np.abs((c.X-x0-(x0-128)*.02*(c.Y-E0))/w0)**2.2) for x0, w0, h0 in ((96, 9, 1.6), (118, 12, 3.2), (143, 11, 2.8), (168, 10, 1.8)))
v = c.light(c.blur(z, .5), (-.75, -.15, .6))
c.fill(hang, c.ramp(np.clip(v*.62+.02-(c.X-80)/110*.10-(c.Y-E0)/110+(c.noise(2, 3)-.5)*.06, 0, 1), LIN))
c.fill(c.blur(c.stroke([(xl, E0-1), (xr, E0-2.4)], 1.2, False), .35)*cl, "#fffdf2", .7)
hem = np.clip(cl-c.shift(cl, .7, -1.2), 0, 1); c.mul(hem, .72)

def cast(m, dx, dy, r=1.2, k=.24, n=9):
    s = np.maximum.reduce([c.shift(m, dx*i/n, dy*i/n) for i in range(1, n+1)]); on = np.clip(cl+tab, 0, 1)
    c.mul(c.blur(s, r)*on*.94, k); c.mul(c.blur(c.shift(m, .9, 1.3), .6)*.85*on, .4)

# ---- ekmek: yuvarlak, butun, hafif basik kubbe ----
CR = [(0, "#1c0b05"), (.22, "#552610"), (.45, "#94501f"), (.68, "#c98840"), (.86, "#ecc27a"), (1, "#fdebbd")]
def loaf(cx, cy, r, hh, sh, slash, seed):
    th = np.linspace(0, 2*np.pi, 60); rg = np.random.default_rng(seed); wob = 1+.018*np.sin(2*th+rg.uniform(0, 6))+.012*np.sin(3*th+rg.uniform(0, 6))
    x = r*np.cos(th)*wob; y = np.where(np.sin(th) < 0, np.sin(th)*(r*.36+hh), np.sin(th)*r*.46)*wob
    m = c.poly(np.stack([cx+x, cy+y], 1)); cast(m, *sh)
    # kubbe normali: yandan yuvarlanan, alta dogru icine donen
    nx = np.clip((c.X-cx)/r, -1, 1); ny = np.where(c.Y < cy, (c.Y-cy)/(r*.36+hh), (c.Y-cy)/(r*.46)); nz = np.sqrt(np.clip(1-nx**2-ny**2, 0, 1))
    b = c.noise(4.5, 5.5)*2.8+c.noise(1.1, 1.3)*.5; cut = np.zeros_like(b); lip = np.zeros_like(b)
    for q in slash:
        q = [(cx+a*r, cy+e*r) for a, e in q]; n = len(q); s = c.blur(c.stroke([(p[0], p[1], 3.6*np.sin(np.pi*(i+.35)/(n-.3))) for i, p in enumerate(q)]), .5)
        cut = np.maximum(cut, s); lip = np.maximum(lip, c.shift(s, -.9, -1.1)*(1-s))
    b = b-cut*2.2; gy, gx = np.gradient(b, 1/SS); n = np.stack([nx-gx*.55, ny*.9-gy*.55, nz+.12], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    lum = np.clip(n@L, 0, 1)
    c.fill(m, c.ramp(np.clip(.10+lum*.80+(c.noise(2.4, 3)-.5)*.10+np.clip(nx*.5+ny, 0, 1)*.05, 0, 1), CR))
    c.fill(cut*m*np.clip(lum*1.5, 0, 1), "#f3d9a2", .62); c.fill(lip*m, "#fff0c4", .30)
    c.fill(m*np.clip(c.noise(.6, .7)*3-1.75, 0, 1)*np.clip(lum*1.4-.35, 0, 1), "#fff4dc", .55)      # un
    c.fill(m*np.exp(-((ny-.82)/.16)**2)*(nx > 0), "#c9a57a", .13)                               # ortuden yansiyan isik

# ---- balik: u (bas 0 .. kuyruk 1), v (sirt -1 .. karin 1) ----
def frame(P0, P1, side, bend):
    P0, P1, S = [np.array(p, float) for p in (P0, P1, side)]; A = P1-P0; M = np.linalg.inv(np.stack([A, S], 1))
    dx, dy = c.X-P0[0], c.Y-P0[1]; u = M[0, 0]*dx+M[0, 1]*dy; b = lambda q: bend*np.sin(np.clip(q, 0, 1)*np.pi)
    v = M[1, 0]*dx+M[1, 1]*dy-b(u); at = lambda q, r: tuple(P0+A*q+S*(r+b(q))); return u, v, at, np.hypot(*A), np.hypot(*S)
FIN = [(0, "#1d1f22"), (.45, "#5d6058"), (.8, "#a8a28a"), (1, "#e0d8bc")]
def fish(P0, P1, side, bend, sh, kind):
    u, v, at, ln, r2 = frame(P0, P1, side, bend); k = [0, .02, .06, .13, .22, .34, .48, .64, .78, .88, .95, 1]
    if kind == "uskumru": a, b = [.06, .22, .44, .70, .90, 1, .98, .78, .48, .24, .14, .15], [.08, .24, .46, .72, .92, 1, .96, .74, .44, .22, .14, .15]
    else: a, b = [.10, .34, .58, .80, .92, .96, .94, .82, .60, .38, .26, .26], [.10, .34, .60, .84, .98, 1, .96, .80, .54, .34, .24, .26]
    q = np.linspace(0, 1, 90); sm = lambda t_: np.interp(q, k, t_); f = np.ones(7)/7
    up, lo = [np.convolve(np.pad(sm(t_), 3, "edge"), f, "valid") for t_ in (a, b)]; UP, LO = np.interp(u, q, up), np.interp(u, q, lo)
    body = c.poly([at(x, -y) for x, y in zip(q, up)]+[at(x, y) for x, y in zip(q[::-1], lo[::-1])])
    F = lambda *p: c.poly([at(*x) for x in p])
    if kind == "uskumru":
        tail = F((.97, -.14), (1.03, -.42), (1.13, -1.15), (1.105, -.45), (1.085, 0), (1.105, .45), (1.13, 1.15), (1.03, .42), (.97, .14))
        fins = [tail, F((.30, -.93), (.325, -1.75), (.36, -1.55), (.41, -1.2), (.45, -.92)), F((.58, -.82), (.60, -1.35), (.63, -1.05), (.70, -.62)), F((.60, .78), (.62, 1.3), (.65, 1.0), (.71, .58)), F((.29, .95), (.33, 1.42), (.36, .95))]
        fins += [F((x, s*y), (x+.024, s*(y+.30)), (x+.026, s*(y-.12))) for x, y in ((.74, .52), (.785, .41), (.83, .30), (.875, .20)) for s in (-1, 1)]
    else:
        tail = F((.96, -.24), (1.03, -.55), (1.13, -1.3), (1.10, -.45), (1.075, .05), (1.12, .7), (1.23, 1.9), (1.13, 1.35), (1.03, .55), (.96, .24))
        fins = [tail, F((.70, -.72), (.735, -1.45), (.79, -1.1), (.89, -.34)), F((.76, .55), (.79, 1.15), (.84, .8), (.90, .3)), F((.60, .82), (.70, 1.75), (.735, 1.5), (.68, .72))]
    fins = np.maximum.reduce(fins)
    wing = None
    if kind == "ucan":   # uzun kanat yuzgec: solungactan kuyruga dogru yelpaze gibi
        ro = np.array(at(.25, -.05)); tip = np.array(at(.86, -2.75)); low = np.array(at(.80, .05))
        wing = c.poly([at(.245, -.22), at(.40, -1.15), at(.62, -2.1), at(.85, -2.78), at(.875, -2.62), at(.87, -1.95), at(.845, -1.25), at(.80, -.62), at(.72, -.12), at(.55, .18), at(.36, .22), at(.255, .12)], True)
    cast(np.maximum(body, fins) if wing is None else np.maximum.reduce([body, fins, wing]), *sh)
    ray = np.where(u > .93, np.sin(v*17/np.maximum(.5, (u-.85)*5)), np.sin((u*3.2+v*.12)*58)); c.fill(fins, c.ramp(np.clip(.50+.22*ray-.12*(c.X > 200), 0, 1), FIN))
    vv = np.clip(np.where(v < 0, v/np.maximum(UP, .05), v/np.maximum(LO, .05)), -1, 1)
    if kind == "uskumru": col = c.ramp((vv+1)/2, [(0, "#17303a"), (.22, "#23525c"), (.38, "#4d8584"), (.48, "#a9c0ae"), (.60, "#e9ebdc"), (.82, "#fbf6e8"), (1, "#cdbfa6")])
    else: col = c.ramp((vv+1)/2, [(0, "#152238"), (.2, "#263f63"), (.36, "#587594"), (.5, "#aebcc4"), (.66, "#ecebe2"), (.85, "#f6f0e2"), (1, "#c5b69e")])
    if kind == "uskumru":  # sirttaki dalgali koyu cizgiler
        br = np.sin(u*92+1.5*np.sin(vv*5.5)+.8*np.sin(u*31)); g = np.clip(br*2.2-.5, 0, 1)*np.clip((-vv-.04)*7, 0, 1)*(u > .17)*(u < .97)
        col = col*(1-(g*.78)[..., None])+np.array([.04, .10, .13])*(g*.78)[..., None]
    else:
        N = 46; aa = u*N; row = v*6.5; oc = np.floor(row); fr_ = aa+.5*(oc%2); d = np.hypot((fr_-np.floor(fr_))-.15, (row-oc)-.5); col = col*(1-(.22*np.clip((d-.42)*4, 0, 1)*(u > .22)*(u < .95))[..., None])
    zz = np.where(body > .3, np.sqrt(np.clip(1-vv**2, 0, 1))*r2*.72*np.maximum((UP+LO)/2, .1), 0); nr = np.clip(c.light(zz, L), 0, 1); sp = np.clip(c.light(zz, HV), 0, 1)**30
    c.fill(body, np.clip(col*(.34+.80*nr+.14*np.clip(vv, 0, 1))[..., None]+(sp*.5)[..., None]*np.array([1, .97, .88]), 0, 1))
    g0 = .205 if kind == "uskumru" else .20
    gl = [at(g0-.012, -.62), at(g0+.012, -.25), at(g0+.016, .15), at(g0-.02, .62)]; c.mul(c.blur(c.stroke(gl, 1), .45)*body, .45); c.fill(c.blur(c.stroke([at(g0-.03, -.5), at(g0-.012, -.1), at(g0-.02, .35)], .9), .3)*body, "#fffbe8", .35)
    c.fill(c.stroke([at(.0, .02), at(.03, .12), at(.066, .24)], .7)*body, "#1d1512", .85)
    e = .085 if kind == "uskumru" else .088; er = 1.75 if kind == "uskumru" else 2.5; ex_, ey = at(e, -.16)
    c.fill(c.ellipse(ex_, ey, er+.5, er+.5), "#3a4244", .7); c.fill(c.ellipse(ex_, ey, er, er), "#e2d9ae"); c.fill(c.ellipse(ex_, ey, er*.62, er*.62), "#08080a"); c.fill(c.ellipse(ex_-.6, ey-.6, .62, .55), "#ffffff", .95)
    if wing is None:
        pf = c.poly([at(x, r) for x, r in ((.225, -.02), (.27, -.12), (.35, .02), (.345, .20), (.28, .26), (.23, .16))], True); c.mul(c.blur(c.shift(pf, .7, 1), .4)*body, .5); c.fill(pf, c.ramp(np.clip(.42+.2*np.sin((v*2.4+u*3)*14), 0, 1), FIN))
    else:
        c.mul(c.blur(c.shift(wing, 1.2, 1.8), .7)*body, .5); an = np.arctan2(v*r2+.05*r2, (u-.22)*ln); rr = np.hypot(v*r2, (u-.22)*ln)/(ln*.72)
        ry = np.abs(np.sin(an*19)); t = np.clip(.30+.42*(1-ry**.6)+.12*rr+.10*np.sin(rr*34)*(rr > .3)-.16*(ry > .9), 0, 1)
        c.fill(wing, c.ramp(t, [(0, "#1f2c3c"), (.4, "#55697a"), (.7, "#a9b5b2"), (1, "#f2ecd8")]), .93)
        c.fill(np.clip(wing-c.shift(wing, .6, .9), 0, 1), "#fffbea", .55)

def flatfish(P0, P1, side, sh):
    u, v, at, ln, r2 = frame(P0, P1, side, .05); q = np.linspace(0, 1, 90)
    W = lambda t_: np.interp(t_, [0, .02, .07, .16, .30, .46, .62, .78, .90, .96, 1], [.10, .26, .48, .76, .96, 1, .90, .62, .30, .16, .17]); wq = np.convolve(np.pad(W(q), 4, "edge"), np.ones(9)/9, "valid"); WW = np.interp(u, q, wq)
    body = c.poly([at(x, -y*.80) for x, y in zip(q, wq)]+[at(x, y*.80) for x, y in zip(q[::-1], wq[::-1])])
    fq = np.linspace(.07, .90, 60); fw = np.interp(fq, [.07, .16, .5, .8, .90], [.02, .16, .30, .22, .03])*(1+.05*np.sin(fq*110)); wf = np.interp(fq, q, wq)*.80
    fins = np.maximum(c.poly([at(x, -(y+g)) for x, y, g in zip(fq, wf, fw)]+[at(x, y+g) for x, y, g in zip(fq[::-1], wf[::-1], fw[::-1])]), c.poly([at(.96, -.14), at(1.08, -.36), at(1.19, -.42), at(1.215, -.14), at(1.22, .14), at(1.19, .42), at(1.08, .36), at(.96, .14)], True))
    m = np.maximum(body, fins); cast(m, *sh)
    ray = np.where(u > .95, np.sin(v*36), np.sin(u*150+np.abs(v)*5)); c.fill(fins, c.ramp(np.clip(.42+.2*ray-.0*u, 0, 1), [(0, "#17120e"), (.5, "#4a3b2c"), (1, "#937a58")]))
    vv = np.clip(v/np.maximum(WW*.8, .05), -1, 1); zz = np.where(body > .3, (1-np.abs(vv)**2.6)*r2*.34*np.clip(WW, 0, 1), 0)+c.bump(*at(.12, .1), 4, 4, 1.2); nr = np.clip(c.light(zz, L), 0, 1); sp = np.clip(c.light(zz, HV), 0, 1)**24
    mot = c.noise(1.7, 2.4)*.65+c.noise(.7, .8)*.35
    c.fill(body, np.clip(c.ramp(np.clip(mot, 0, 1), [(.15, "#1c1511"), (.45, "#3b2d22"), (.65, "#54412f"), (.9, "#75604a")])*(.38+.82*nr)[..., None]+(sp*.17)[..., None]*np.array([1, .92, .8]), 0, 1))
    c.fill(c.stroke([at(x, y) for x, y in ((.20, .02), (.24, -.16), (.30, -.20), (.36, -.04), (.5, 0), (.75, 0), (.97, 0))], .55), "#a58a62", .55)
    c.mul(c.blur(c.stroke([at(.19, -.50), at(.215, -.1), at(.20, .3), at(.165, .52)], .9), .4)*body, .45)
    c.fill(c.stroke([at(.005, .1), at(.035, .2), at(.05, .34)], .7)*body, "#0d0907", .9)
    for x, y in ((.075, -.16), (.115, .16)):
        X, Y = at(x, y); c.mul(c.blur(c.ellipse(X+.5, Y+.7, 2, 1.7), .4), .5); c.solid(c.ellipse(X, Y, 1.7, 1.4), [(0, "#3a2b1c"), (.6, "#a78a58"), (1, "#d8c08a")], L, 1.6); c.fill(c.ellipse(X, Y, 1.05, .75), "#050404"); c.fill(c.ellipse(X-.5, Y-.5, .4, .35), "#ffffff", .6)

# ---- arkadan one ----
loaf(150, 79, 24, 9.5, (26, 5, 1.3), [[(-.58, -.10), (-.2, -.30), (.2, -.30), (.6, -.08)], [(-.10, -.02), (-.04, -.26), (.10, -.48)]], 1)
flatfish((101, 87), (43, 107), (6.5, 17), (13, 3.4, .9))
loaf(205, 92, 27, 11, (30, 6, 1.3), [[(-.5, .06), (-.24, -.18), (-.08, -.48)], [(.02, .10), (.24, -.14), (.36, -.44)]], 4)
fish((70, 142), (153, 128), (1.6, 8.6), -.12, (12, 4, .9), "uskumru")
fish((165, 150), (238, 127), (2.7, 8.2), .06, (11, 3.6, .9), "ucan")
v = np.clip(np.hypot((c.X-128)/190, (c.Y-108)/125)-.55, 0, 1); c.mul(v, .30)
c.save("eucharistic", colors=160)
