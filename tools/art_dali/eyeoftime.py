"""The Eye of Time (1949, mucevher) uzerine: kadife uzerinde yakin plan, yandan ve alttan bakis."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 216, 11); R = np.random.default_rng(5)
nz = lambda v: np.asarray(v, float)/np.linalg.norm(v)
sm = lambda a, b, t: (lambda q: q*q*(3-2*q))(np.clip((t-a)/(b-a), 0, 1))

# ---- kamera: z kadifeden bize dogru, y yukari; bakis sagdan ve alttan ----
EYE, AT = np.array([4.7, -3.0, 9.6]), np.array([.18, -.50, .2])
F = nz(AT-EYE); RT = nz(np.cross(F, [0, 1, 0])); UP = np.cross(RT, F); FOC = 304
def pr(p):
    q = np.asarray(p, float)-EYE; d = q@F
    return np.stack([144+FOC*(q@RT)/d, 108-FOC*(q@UP)/d], -1)
L = nz([-.55, .75, .62])
def env(r):
    """Karanlik odada iki isik kutusu: metal ve tas bunu yansitir."""
    r = np.asarray(r, float); x, y, z = r[..., 0], r[..., 1], r[..., 2]
    a = sm(.45, .75, r@nz([-.5, .75, .5])); b = sm(.86, .93, r@nz([.8, .1, .6])); g = np.clip(.5+.5*y, 0, 1)
    return .06+.24*g**2+1.0*a+.75*b
IM = [None]; DR = [None]
def begin(): IM[0] = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); DR[0] = ImageDraw.Draw(IM[0])
def end(): c.px = np.asarray(IM[0], float)/255
def pol(p, col):
    DR[0].polygon([tuple(v) for v in pr(p)*SS], fill=tuple(int(v) for v in np.clip(np.asarray(col)*255, 0, 255)))
def mask(p): return c.poly(pr(p))
PT = np.array([.90, .94, 1.0])
def metal(p, n, k=1.0):
    p = np.asarray(p, float); n = nz(n); v = nz(p.mean(0)-EYE); r = v-2*(v@n)*n
    e = env(r); pol(p, k*(PT*(.17+.85*e)+.12*max(n@L, 0)*np.array([1, .95, .85])))
def ball(o, r, k=1.0):
    """Kucuk platin tirnak: koyu taban, isikli tepe."""
    q = pr(np.array([o]))[0]*SS; s = r*FOC/((np.asarray(o)-EYE)@F)*SS
    for f, dx, dy, col in ((1, 0, 0, .16), (.8, -.1, -.12, .5), (.45, -.28, -.32, 1.0)):
        DR[0].ellipse([q[0]+dx*s-f*s, q[1]+dy*s-f*s, q[0]+dx*s+f*s, q[1]+dy*s+f*s], fill=tuple(int(255*min(1, col*k*t)) for t in PT))
def frame(n, t):
    n = nz(n); t = np.asarray(t, float); t = nz(t-(t@n)*n); return t, np.cross(n, t), n
FIRE = np.array([[1, .62, .28], [.35, .62, 1], [1, .9, .4], [.45, 1, .85], [.8, .5, 1]])
def gem(p, n, inner, k=1.0):
    """Bir faset: yuzey yansimasi + tasin icinden donen isik (inner)."""
    p = np.asarray(p, float); n = nz(n); v = nz(p.mean(0)-EYE); r = v-2*(v@n)*n
    col = np.array([.93, .97, 1.03])*(.05+inner*1.02+.30*env(r))
    if R.random() < .10 and inner > .3: col = col*(.35+.75*FIRE[R.integers(5)])
    pol(p, col*k)
TON = np.array([.05, .13, .28, .5, .78, 1.05])
def brill(o, r, n, t, k=1.0):
    """Yuvarlak pirlanta: tabla, yildiz, ucurtma ve kusak fasetleri."""
    T, B, N = frame(n, t); a0 = R.random()*.8; o = np.asarray(o, float)
    P = lambda a, q, h: o+r*(q*np.cos(a+a0)*T+q*np.sin(a+a0)*B+h*N)
    s = np.pi/8; ev = np.arange(8)*2*s; h1, h2 = .40, .22
    pol([P(a, 1.03, -.02) for a in np.linspace(0, 6.28, 24, endpoint=False)], [.05, .06, .08])
    nv = lambda a, e: np.cos(a+a0)*np.sin(e)*T+np.sin(a+a0)*np.sin(e)*B+np.cos(e)*N
    li = lambda m, w=.5: np.clip(w+.5*(m@L), 0, 1)
    for i, a in enumerate(ev):
        m = nv(a, .62); gem([P(a, .56, h1), P(a+s, .80, h2), P(a, 1, 0), P(a-s, .80, h2)], m, TON[R.integers(1, 6)]*(.45+.75*li(m, .35)), k)
        for d in (0, 1):
            b = a+s*d; m = nv(b+s/2, .78); gem([P(a+s, .80, h2), P(a+2*s*d, 1, 0), P(a+s*(.5+d), 1, 0), P(a+s, 1, 0)], m, TON[R.integers(0, 6)]*(.4+.8*li(m, .3)), k)
        m = nv(a+s, .32); gem([P(a, .56, h1), P(a+2*s, .56, h1), P(a+s, .80, h2)], m, TON[R.integers(2, 6)], k)
    # tabla: altta gorunen sekiz ok
    ph = R.integers(2)
    for i, a in enumerate(ev):
        d = 1.0 if (i+ph) % 2 else .30
        gem([P(a, .56, h1), P(a+s, .52, h1), o+r*h1*N], N, d*R.uniform(.75, 1), k)
        gem([P(a+s, .52, h1), P(a+2*s, .56, h1), o+r*h1*N], N, (.72 if (i+ph) % 2 else .12)*R.uniform(.7, 1.2), k)
    pol([P(a+s*.5, .17, h1) for a in ev], np.array([.86, .93, 1])*R.choice([.25, .9])*k)
def bag(q, n, h=.13, k=1.0):
    """Baget: q dort kose (ic sol, ic sag, dis sag, dis sol), basamakli fasetler."""
    q = np.asarray(q, float); n = nz(n); m = q.mean(0); rings = []
    al, ac = nz((q[2]+q[3]-q[0]-q[1])/2), nz((q[1]+q[2]-q[0]-q[3])/2); wl, wc = np.linalg.norm(q[3]-q[0]), np.linalg.norm(q[1]-q[0])
    for f, z in ((0, 0), (.13, h*.6), (.27, h)):
        w = f*wc; g = np.array([q[0]+al*w+ac*w, q[1]+al*w-ac*w, q[2]-al*w-ac*w, q[3]-al*w+ac*w])+z*n; rings.append(g)
    lit = .62+.45*np.clip(n@L, 0, 1)
    for A, B, e in ((rings[0], rings[1], .9), (rings[1], rings[2], .5)):
        for i in range(4):
            j = (i+1) % 4; out = [-al, ac, al, -ac][i]; mm = nz(n*np.cos(e)+out*np.sin(e)); gem([A[i], A[j], B[j], B[i]], mm, np.clip(mm@L*.9+.32, .12, 1.1)*R.uniform(.7, 1.1), k)
    a, b, cc, d = rings[2]; tn = R.permutation([1.0, .22, .7, .45]); cut = [0, R.uniform(.2, .34), .5, R.uniform(.62, .8), 1]
    for i in range(4):   # icteki uzun basamaklar
        u, w = cut[i], cut[i+1]; mid = R.uniform(.35, .65)
        lo, hi = a+(b-a)*u, a+(b-a)*w; lo2, hi2 = d+(cc-d)*u, d+(cc-d)*w
        gem([lo, hi, hi+(hi2-hi)*mid, lo+(lo2-lo)*mid], n, tn[i]*lit, k); gem([lo+(lo2-lo)*mid, hi+(hi2-hi)*mid, hi2, lo2], n, tn[(i+2) % 4]*lit, k)

# ---- kadife ----
g = c.noise(26, 40)*.5+c.noise(12, 60)*.5; fold = np.clip(c.light(g*52, (-.5, -.7, .5)), 0, 1)
v = .16+.62*np.exp(-((c.X-70)/150)**2-((c.Y-40)/120)**2); v = v*(.35+.9*fold**1.6)
c.px = c.ramp(np.clip(v, 0, 1), [(0, "#07050d"), (.3, "#160f26"), (.6, "#2b1d45"), (1, "#54407a")])
c.px *= 1+((c.noise(.7, .5)-.5)*.22)[..., None]

# ---- cizgiler (mucevher duzleminde) ----
iu = curve([(-3.35, -.1), (-2.5, .85), (-1.3, 1.62), (0, 1.88), (1.25, 1.62), (2.3, .82), (3.15, -.45)], False, 30)
ou = curve([(-4.35, .1), (-3.15, 1.75), (-1.6, 2.8), (.1, 3.12), (1.75, 2.66), (3.0, 1.45), (3.72, -.25)], False, 30)
il = curve([(-3.35, -.1), (-2.4, -.82), (-1.2, -1.33), (.1, -1.5), (1.3, -1.35), (2.4, -.98), (3.15, -.45)], False, 30)
ol = curve([(-4.35, .1), (-2.8, -1.18), (-1.4, -1.82), (.1, -2.04), (1.55, -1.92), (2.8, -1.5), (3.72, -.25)], False, 30)
P3 = lambda p, z: np.column_stack([p, np.broadcast_to(z, len(p))])
DC, DR0 = np.array([0., .2]), 1.42
bulge = lambda p: .58-.034*((p[..., 0])**2+(p[..., 1]-.2)**2)
full = np.vstack([ou, ol[::-1]])
def link(z): return np.vstack([P3(ou, z), P3(ol[::-1], z)])

# ---- damla (ruby altindan sarkar) ----
TX, TY = 3.30, -1.55
def pear(s=1.0, n=60, z=.3):
    a = np.linspace(0, 2*np.pi, n, endpoint=False); y = np.cos(a); w = np.sin(a)*np.sin(a/2)**1.5
    return np.column_stack([TX+.80*s*w*1.18, TY-1.0+1.0*s*y*1.04, np.full(n, z)])

# ---- golge ----
def drop(p, k): return p+np.array([.55, -.75, 0])*k
sh = np.maximum(mask(np.r_[[drop(q*[1, 1, 0], .75) for q in link(0)]]), mask(np.r_[[drop(q*[1, 1, 0], .6) for q in pear()]]))
c.mul(c.blur(sh, 3.4)*.92, .05); c.mul(c.blur(np.maximum(mask(link(0)), mask(pear(z=0))), 2)*.9, .1)
# taslardan kadifeye dusen isik benekleri
def specks(d):
    for _ in range(46):
        a = R.uniform(0, 2*np.pi); q = R.uniform(1.0, 1.32); x, y = pr(np.array([[np.cos(a)*4.3*q+.5, np.sin(a)*2.7*q-.35, 0]]))[0]*SS; r = R.uniform(1.4, 3.6); t = R.uniform(0, 3); d.polygon([(x-r*1.9*np.cos(t), y-r*1.9*np.sin(t)), (x+r*np.sin(t), y-r*np.cos(t)), (x+r*1.9*np.cos(t), y+r*1.9*np.sin(t))], fill=int(R.uniform(90, 230)))
c.fill(c.blur(c._draw(specks), .35), "#b9b2f0", .7)

begin()
def wall(a, b, z0, z1, side, k=1.0):
    for i in range(len(a)-1):
        t = np.append(a[i+1]-a[i], 0); n = nz(np.cross(t, [0, 0, 1]))*side
        for zz0, zz1, tilt in ((z0, z0+(z1-z0)*.4, -.35), (z0+(z1-z0)*.4, z1, .25)):
            metal([[*a[i], zz0], [*a[i+1], zz0], [*a[i+1], zz1], [*a[i], zz1]], n+[0, 0, tilt], k)
wall(ol, ol, 0, .34, 1); wall(ou, ou, 0, .34, -1)
pol(link(.33), [.10, .11, .14])
end(); begin()
# ---- goz aki: kadranin cevresinde siralanan pirlantalar ----
from matplotlib.path import Path
op = np.vstack([iu, il[::-1]]); path = Path(op); seg = np.vstack([iu, il])
pol(np.column_stack([op, bulge(op)-.04]), [.20, .22, .27])
gx = np.random.default_rng(2).uniform([-3.4, -1.5], [3.2, 1.9], (26000, 2)); gx = gx[path.contains_points(gx)]
de = np.min(np.hypot(gx[:, None, 0]-seg[None, ::3, 0], gx[:, None, 1]-seg[None, ::3, 1]), 1); dd = np.hypot(*(gx-DC).T); put = []
for r in (.235, .17, .115, .08):
    ok = np.where((de > r*.95) & (dd > DR0+.17+r) & ((gx[:, 0] < 2.55) | (r < .1)))[0]
    for i in ok[np.argsort(dd[ok])]:
        if all(np.hypot(gx[i, 0]-q[0], gx[i, 1]-q[1]) > r+q[2]+.012 for q in put): put.append((*gx[i], r))
put.sort(key=lambda q: q[0]-q[1]*.5)
for x, y, r in put:
    n = [x*.10, (y-.2)*.10, 1]; brill([x, y, bulge(np.array([x, y]))], r, n, [1, 0, 0], .9)
for x, y, r in put:
    if r > .15:
        a = R.uniform(0, 6); 
        for j in range(3):
            u = np.array([x, y])+(r+.02)*np.array([np.cos(a+j*2.09), np.sin(a+j*2.09)])
            if np.hypot(*(u-DC)) > DR0+.16: ball([*u, bulge(u)+.06], .045)

# ---- kadran: uc mavi mine, gozbebegi, cubuk saat isaretleri ----
N, M = 40, 180; a = np.linspace(0, 2*np.pi, M+1); D0 = lambda q, t, z: np.array([DC[0]+q*np.cos(t), DC[1]+q*np.sin(t), z])
prof = [(1.60, .50), (1.56, .62), (1.50, .67), (1.44, .63), (1.42, .57)]
for (q0, z0), (q1, z1) in zip(prof[:-1], prof[1:]):
    for i in range(M):
        m = (a[i]+a[i+1])/2; nq = nz([-(z1-z0), -(q1-q0)]) ; metal([D0(q0, a[i], z0), D0(q0, a[i+1], z0), D0(q1, a[i+1], z1), D0(q1, a[i], z1)], [nq[0]*-np.cos(m)*-1, nq[0]*np.sin(m), nq[1]])
BL = c.ramp(np.linspace(0, 1, 200), [(0, "#05060f"), (.255, "#070a1c"), (.275, "#bfe9f5"), (.33, "#8fd6ef"), (.50, "#58b4e2"), (.525, "#3f9fd8"), (.54, "#2a7cc6"), (.74, "#1a5aa8"), (.765, "#164d98"), (.78, "#0f2f74"), (.98, "#0a1f55"), (1, "#050d28")])
qs = np.linspace(DR0, 0, N+1)
for j in range(N):
    for i in range(M):
        q0, q1 = qs[j], qs[j+1]; m = (a[i]+a[i+1])/2; f = (q0+q1)/2/DR0; col = BL[int(f*199)].copy()
        if .28 < f < .76: col *= 1+.13*np.sin(m*37+2*np.sin(m*5))*np.sin((f-.28)/.48*np.pi)
        n = nz([.30*f*np.cos(m), .30*f*np.sin(m), 1]); col = col*(.50+.62*max(n@L, 0)); z = lambda q: .60+.09*(1-(q/DR0)**2)
        pol([D0(q0, a[i], z(q0)), D0(q0, a[i+1]+.002, z(q0)), D0(q1, a[i+1]+.002, z(q1)), D0(q1, a[i], z(q1))], col)
TILT = -.10   # goz hafif egik
def bar(t, q0, q1, w0, w1, z, col):
    d = np.array([np.sin(t+TILT), np.cos(t+TILT)]); s = np.array([d[1], -d[0]]); e = [DC+d*q0+s*w0, DC+d*q1+s*w1, DC+d*q1-s*w1, DC+d*q0-s*w0]; pol([[*u, z] for u in e], col)
for h in range(60):
    t = h*np.pi/30
    if h % 5: bar(t, 1.30, 1.35, .010, .010, .62, [.55, .72, .9])
    else:
        big = h % 15 == 0; bar(t, 1.10 if big else 1.17, 1.355, .045 if big else .028, .045 if big else .028, .625, [.93, .96, 1])
end(); hv = lambda t, l, w: [DC+np.array([np.sin(t+TILT), np.cos(t+TILT)])*u+np.array([np.cos(t+TILT), -np.sin(t+TILT)])*s for u, s in ((-.13, w*.6), (l*.55, w), (l, .008), (l*.55, -w), (-.13, -w*.6))]
H1, H2 = (10+9/60)*np.pi/6, 9*np.pi/30
for t, l, w in ((H1, .78, .075), (H2, 1.20, .052)):
    c.mul(c.blur(mask([[u[0]+.07, u[1]-.09, .66] for u in hv(t, l, w)]), .5)*.75, .15)
# ust kapagin kadrana golgesi
top = np.vstack([iu+[.12, -.34], iu[::-1]+[0, .3]]); c.mul(c.blur(mask(P3(top, .62)), 1.6)*mask(np.column_stack([op, bulge(op)]))*.8, .22)
begin()
for t, l, w in ((H1, .78, .075), (H2, 1.20, .052)):
    p = hv(t, l, w); pol([[*p[0], .74], [*p[1], .74], [*p[2], .74], [*((p[0]+p[4])/2), .76]], [1, .98, .92]); pol([[*p[4], .74], [*p[3], .74], [*p[2], .74], [*((p[0]+p[4])/2), .76]], [.62, .68, .78])
ball([*DC, .78], .10)
end()
# saat cami: pencere yansimasi
disc = mask([D0(1.40, t, .70) for t in a])
arc = lambda q0, q1, t0, t1: mask([D0(q0, t, .74) for t in np.linspace(t0, t1, 30)]+[D0(q1, t, .74) for t in np.linspace(t1, t0, 30)])
c.fill(c.blur(arc(1.26, .82, 2.25, 2.95), .5)*disc, "#eaf6ff", .34); c.fill(c.blur(arc(1.32, 1.22, 5.3, 6.0), .5)*disc, "#cfe6ff", .30)

# ---- goz kapaklari ----
begin()
wall(iu, iu, .50, .86, 1, .75)
def lid(I, O, zi, zo, nb, rr, sgn):
    s = np.linspace(0, 1, len(I)); w = O-I; wl = np.hypot(*w.T)
    at = lambda t: (np.array([np.interp(t, s, I[:, k]) for k in (0, 1)]), np.array([np.interp(t, s, O[:, k]) for k in (0, 1)]))
    # platin zemin
    for i in range(len(I)-1):
        A, B, C_, D_ = [*I[i], zi], [*I[i+1], zi], [*O[i+1], zo], [*O[i], zo]; n = np.cross(np.subtract(B, A), np.subtract(D_, A)); n = n*np.sign(n[2]); metal([A, B, C_, D_], n, .55)
    def pos(t, f):
        i, o = at(t); return np.array([*(i+(o-i)*f), zi+(zo-zi)*f])
    def nor(t):
        i, o = at(t); d = nz(np.append(o-i, 0)); W = np.hypot(*(o-i)); return nz([d[0]*(zi-zo)/W, d[1]*(zi-zo)/W, 1])
    ts = np.linspace(0, 1, 2000); mid = np.array([pos(t, rr/np.interp(t, s, wl))[:2] for t in ts]); al = np.r_[0, np.cumsum(np.hypot(*np.diff(mid, axis=0).T))]
    return pos, nor, ts, al, lambda t: np.interp(t, s, wl)
def rows(I, O, zi, zo, rr, nb, k=1.0):
    pos, nor, ts, al, wid = lid(I, O, zi, zo, nb, rr, 1)
    if nb:   # yelpaze gibi acilan bagetler
        tb = np.interp(np.linspace(al[-1]*.035, al[-1]*.965, nb+1), al, ts); g = .012
        for i in range(nb):
            t0, t1 = tb[i], tb[i+1]; tm = (t0+t1)/2; W = wid(tm); f0, f1 = (2*rr+.07)/W, 1-.09/W; e = (t1-t0)*.055
            q = [pos(t0+e, f0), pos(t1-e, f0), pos(t1-e, f1), pos(t0+e, f1)]; bag(q, nor(tm), .13, k)
    n = int(al[-1]/(2*rr+.025)); st = (np.arange(n)+.5)/n*al[-1]
    for u in st:
        t = np.interp(u, al, ts); brill(pos(t, (rr+.02)/wid(t))+[0, 0, .02], rr*.97, nor(t), [1, 0, 0], k)
    for u in st[:-1]+al[-1]/n/2:
        t = np.interp(u, al, ts)
        for f in (.035, 2*rr+.0): ball(pos(t, f/wid(t))+[0, 0, .08], .045)
    if not nb:   # alt kapakta ikinci, kucuk tas sirasi
        for u in np.linspace(al[-1]*.07, al[-1]*.955, 36):
            t = np.interp(u, al, ts); W = wid(t); rq = min(.125, (W-2*rr-.08)/2)
            if rq > .05: brill(pos(t, (2*rr+.04+rq)/W)+[0, 0, .02], rq, nor(t), [1, 0, 0], k)
rows(iu, ou, .90, .42, .19, 29)
rows(il, ol, .80, .42, .175, 0)

# ---- ic kosede yakut ----
def ring(o, ax, ay, r0, h, n=70, k=1.0):
    """Yuvarlak kesitli platin cerceve."""
    a = np.linspace(0, 2*np.pi, n+1); f = np.linspace(-.2, np.pi, 8)
    q = lambda t, g: np.array([o[0]+(ax+r0*np.cos(g))*np.cos(t), o[1]+(ay+r0*np.cos(g))*np.sin(t), o[2]+h*np.sin(g)])
    for g0, g1 in zip(f[:-1], f[1:]):
        for i in range(n):
            m, gm = (a[i]+a[i+1])/2, (g0+g1)/2; metal([q(a[i], g0), q(a[i+1], g0), q(a[i+1], g1), q(a[i], g1)], [np.cos(gm)*np.cos(m), np.cos(gm)*np.sin(m), np.sin(gm)], k)
RX, RY, RZ = 3.13, -.42, .82
for i in range(40):   # yuvanin yan duvari
    t = np.linspace(0, 2*np.pi, 41); e = lambda u, z: [RX+.60*np.cos(u), RY+.53*np.sin(u), z]; m = (t[i]+t[i+1])/2
    metal([e(t[i], .3), e(t[i+1], .3), e(t[i+1], RZ), e(t[i], RZ)], [np.cos(m), np.sin(m), 0])
ring((RX, RY, RZ), .52, .45, .08, .10)
g = np.linspace(0, np.pi/2, 26); a = np.linspace(0, 2*np.pi, 91)
S = lambda t, h: np.array([RX+.47*np.cos(h)*np.cos(t), RY+.40*np.cos(h)*np.sin(t), RZ+.36*np.sin(h)])
for h0, h1 in zip(g[:-1], g[1:]):
    for i in range(90):
        m, h = (a[i]+a[i+1])/2, (h0+h1)/2; n = nz([np.cos(h)*np.cos(m)/.47, np.cos(h)*np.sin(m)/.40, np.sin(h)/.36]); vv = nz(S(m, h)-EYE); rr_ = vv-2*(vv@n)*n
        glow = np.clip(n@nz([.62, -.75, .35]), 0, 1)**2.2; dif = max(n@L, 0); col = np.array([.34, .005, .04])+dif*np.array([.38, .01, .06])+glow*np.array([.75, .10, .12])
        col = col+sm(.955, .975, rr_@nz([-.42, .66, .62]))*np.array([.9, .75, .78])+.10*sm(.8, .9, rr_@nz([.8, .1, .6]))
        pol([S(a[i], h0), S(a[i+1], h0), S(a[i+1], h1), S(a[i], h1)], col)
for t in (.8, 2.35, 3.95, 5.5): ball([RX+.50*np.cos(t), RY+.43*np.sin(t), RZ+.12], .075)

# ---- halka ve damla ----
p0, p1 = pear(1.0, 90, .12), pear(1.0, 90, .34); q1 = pear(.86, 90, .36)
for y, r in ((-1.02, .10), (-1.30, .13)): ring((TX-.04 if y > -1.2 else TX, y, .40), r, r*1.1, .038, .05, 36)
for i in range(90):
    j = (i+1) % 90; t = p1[j]-p1[i]; n = nz([-t[1], t[0], 0]); n = n*np.sign(n[:2]@(p1[i][:2]-[TX, TY-1.1])+1e-9)
    metal([p0[i], p0[j], p1[j], p1[i]], n+[0, 0, .1])
for i in range(90):
    j = (i+1) % 90; t = p1[j]-p1[i]; n = nz([-t[1], t[0], 0]); n = n*np.sign(n[:2]@(p1[i][:2]-[TX, TY-1.1])+1e-9)
    metal([p1[i], p1[j], q1[j], q1[i]], n*.45+[0, 0, 1])
pol(q1, [.10, .11, .14])
CY = TY-1.0
from matplotlib.path import Path as _P
inn = pear(.86, 200)[:, :2]; pi_ = _P(inn); st = [(TX, CY-.42, .40)]
gg = np.random.default_rng(8).uniform([TX-.9, CY-1.1], [TX+.9, CY+1.05], (9000, 2)); gg = gg[pi_.contains_points(gg)]; gd = np.min(np.hypot(gg[:, None, 0]-inn[None, :, 0], gg[:, None, 1]-inn[None, :, 1]), 1)
for y in (.16, .44, .64): st.append((TX, CY+y, {.16: .165, .44: .105, .64: .07}[y]))
for r in (.13, .095, .06):
    for i in np.argsort(-gg[:, 1]):
        if gd[i] > r*.9 and all(np.hypot(gg[i, 0]-x, gg[i, 1]-y) > r+q+.01 for x, y, q in st): st.append((*gg[i], r))
for x, y, r in sorted(st, key=lambda q: q[2]): brill([x, y, .37], r, [(x-TX)*.35, (y-CY+.4)*.25, 1], [1, 0, 0], 1.05)
for x, y, r in st[:1]:
    for t in np.arange(6)*np.pi/3+.3: ball([x+(r+.02)*np.cos(t), y+(r+.02)*np.sin(t), .46], .045)
end()

# ---- mercek: en uzak uc hafif yumusar, parlak yerler hafif tasar ----
from kit import STEP, ZOOM, OUT
import os
far = np.clip((78-c.X)/60, 0, 1)*.8; bl = np.stack([c.blur(c.px[..., k], .75) for k in range(3)], -1); c.px = c.px*(1-far[..., None])+bl*far[..., None]
hot = np.clip(c.px-.80, 0, 1); hot = np.stack([c.blur(hot[..., k], 2.6) for k in range(3)], -1); c.px = c.px+hot*1.5
# ---- parilti: birkac fasette kucuk yildiz ----
for x, y, z, s in ((-2.0, 1.38, .9, 9), (1.45, 1.85, .9, 8), (TX-.14, CY-.32, .5, 9), (-.75, -1.66, .75, 6)):
    u, w = pr(np.array([x, y, z])); dx, dy = abs(c.X-u), abs(c.Y-w); q = np.hypot(dx, dy)
    f = np.exp(-dx/s*2.6)*np.exp(-(dy/.55)**2)+np.exp(-dy/s*2.6)*np.exp(-(dx/.55)**2)+np.exp(-(q/1.6)**2)+.28*np.exp(-q/3)
    c.fill(np.clip(f, 0, 1), "#ffffff")

def save_red(name, colors=128, d=.014):
    """kit.save gibi; yakut kucuk oldugu icin palete kirmizi ornek agirlikla girer."""
    h, w = c.H//STEP, c.W//STEP; im = np.clip(c.px.reshape(h, STEP, w, STEP, 3).mean((1, 3)), 0, 1); fl = im.reshape(-1, 3); W = np.array([.55, .8, .45])
    g = np.random.default_rng(1); red = np.where(fl[:, 0]-fl[:, 2] > .18)[0]
    so = np.vstack([fl[g.choice(len(fl), 13000, replace=False)], fl[g.choice(red, 2200)]]); g.shuffle(so); k0 = so[:colors].copy()
    near = lambda v: np.concatenate([(((p[:, None]-k0[None])*W)**2).sum(-1).argmin(1) for p in np.array_split(v, len(v)//8000+1)])
    for _ in range(18):
        k = near(so)
        for j in range(colors): k0[j] = so[k == j].mean(0) if (k == j).any() else so[g.integers(len(so))]
    b = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])/16-.47; t = np.tile(b, (h//4+1, w//4+1))[:h, :w, None]
    k = near((im+t*d*2).reshape(-1, 3)).astype(np.uint8).reshape(h, w); o = Image.fromarray(k.repeat(ZOOM, 0).repeat(ZOOM, 1), "P")
    o.putpalette((np.clip(k0, 0, 1)*255).round().astype(np.uint8).tobytes()); p = os.path.join(OUT, name+".png"); o.save(p, optimize=True); print(name, w, h, os.path.getsize(p)//1024, "KB")
c.save = save_red
c.save("eyeoftime")
