"""Feather Equilibrium (1947) uzerine: tas duvarin onunde, birbirine degmeden asili duran on nesne. Yerlesim bizim."""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates, zoom
from scipy.spatial import cKDTree
from kit import Canvas, SS, curve, rgb
F = np.float32; c = Canvas(288, 226, seed=9)
nm = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
L = nm(np.array([-.50, -.60, .62])); HV = nm(L+np.array([0, 0, 1]))      # tek isik: sol ust on
FY, D = 193., 24.                                                       # zemin cizgisi, duvarin uzakligi
A = lambda *v: np.array(v, F)

# ---- uzaklik alani parcalari (x sag, y asagi, z bize) ----
ln = lambda v: np.sqrt((v*v).sum(-1))
def cap(p, a, b, ra, rb):                                               # ucu incelen kapsul
    a, b = A(*a), A(*b); u = b-a; t = np.clip((p-a)@u/(u@u), 0, 1); return ln(p-a-t[:, None]*u)-(ra+(rb-ra)*t)
def ell(p, q, r):
    v = (p-A(*q))/A(*r); k = ln(v); return (k-1)*k/np.maximum(ln(v/A(*r)), 1e-5)
def smin(a, b, k): h = np.clip(k-abs(a-b), 0, None)/k; return np.minimum(a, b)-h*h*k*.25
def chain(p, pts, k=.6):
    d = None
    for a, b in zip(pts[:-1], pts[1:]):
        e = cap(p, a[:3], b[:3], a[3], b[3]); d = e if d is None else smin(d, e, k)
    return d
def rot(ax, ay, az):
    x, y, z = np.radians([ax, ay, az]); C, S = np.cos, np.sin
    return np.array([[C(z), -S(z), 0], [S(z), C(z), 0], [0, 0, 1]])@np.array([[C(y), 0, S(y)], [0, 1, 0], [-S(y), 0, C(y)]])@np.array([[1, 0, 0], [0, C(x), -S(x)], [0, S(x), C(x)]])
NO = gaussian_filter(np.random.default_rng(4).random((48, 48, 48)), 1.0, mode="wrap"); NO = (NO-NO.mean())/NO.std()
def n3(p, f): return map_coordinates(NO, (p*f).T % 48, order=1, mode="grid-wrap")

SCENE = []
def put(sdf, mat, pos, R, k, rad, spec=(.15, 20), amb=.30, lip=.9):
    """Nesneyi sahneye koyar: once duvardaki golgesi, en sonda kendisi cizilir."""
    SCENE.append((sdf, mat, np.array(pos, float), np.asarray(R, float), k, rad, spec, amb, lip))
def march(f, o, d, tmax, n, lip):
    """Isinlari yurutur; carpma uzakligi ile yol boyunca en dar gecisi (yumusak golge) verir."""
    t = np.zeros(len(o), F); hit = np.zeros(len(o), bool); near = np.full(len(o), 9., F); act = np.arange(len(o))
    for _ in range(n):
        if not len(act): break
        r = f(o[act]+t[act, None]*(d if d.ndim == 1 else d[act])); near[act] = np.minimum(near[act], r); h = r < .012; hit[act[h]] = 1
        t[act] += np.maximum(r*lip, .01); act = act[~h & (t[act] < tmax)]
    return t, hit, near
def soft_shadow(f, o, d, tmax, n, w, lip):
    t = np.full(len(o), .05, F); s = np.ones(len(o), F); act = np.arange(len(o))
    for _ in range(n):
        if not len(act): break
        r = f(o[act]+t[act, None]*d); s[act] = np.minimum(s[act], np.clip(.5+.5*r/(w*(t[act]+.4)), 0, 1)); t[act] += np.maximum(abs(r)*lip, .05); act = act[(s[act] > .01) & (t[act] < tmax)]
    return s*s*(3-2*s)
SH = np.ones((c.H, c.W))
wall = lambda X, Y: np.stack([X, np.where(Y < FY, Y, FY+4), np.where(Y < FY, -D, -D+(Y-FY)*1.35)], -1)   # ekran noktasi -> duvar ya da zemin
def cast(o):
    f, mat, pos, R, k, rad, sp, am, lip = o; st = 4; X, Y = c.X[::st, ::st], c.Y[::st, ::st]; P = wall(X, Y).reshape(-1, 3)
    q = P-pos; t = q@L; near = np.where(ln(q-t[:, None]*L) < rad*k*1.25)[0]; s = np.ones(len(P), F)
    s[near] = soft_shadow(f, ((q[near]@R)/k).astype(F), (L@R).astype(F), (90/k), 90, .11, .75)
    global SH; full = zoom(s.reshape(X.shape), (c.H/X.shape[0], c.W/X.shape[1]), order=1); SH = np.minimum(SH, full)
def draw(o):
    f, mat, pos, R, k, rad, (sp, pw), am, lip = o
    x0, x1, y0, y1 = [int(np.clip(v, 0, m)) for v, m in (((pos[0]-rad*k)*SS, c.W), ((pos[0]+rad*k)*SS, c.W), ((pos[1]-rad*k)*SS, c.H), ((pos[1]+rad*k)*SS, c.H))]
    sl = np.s_[y0:y1, x0:x1]; X, Y = c.X[sl], c.Y[sl]; o = np.stack([X-pos[0], Y-pos[1], np.full_like(X, rad*k)], -1).reshape(-1, 3)
    o = ((o@R)/k).astype(F); d = (A(0, 0, -1)@R).astype(F); l = (L@R).astype(F)
    t, hit, near = march(f, o, d, 2*rad, 110, lip); p = o[hit]+t[hit, None]*d; e = .05
    g = np.stack([f(p+A(*v)*e)-f(p-A(*v)*e) for v in np.eye(3)], -1); n = nm(g)
    col, dn = mat(p, n); n = nm(n+dn) if dn is not None else n
    s = soft_shadow(f, p+n*.12, l, 2*rad, 40, .05, lip); ao = np.clip(.35+.65*np.clip(f(p+n*2.2)/2.2, 0, 1), 0, 1)*np.clip(.6+.4*f(p+n*.9)/.9, 0, 1)
    v = n@R.T; key = np.clip(v@L, 0, 1)*s; up = .5-.5*v[:, 1]
    lum = key[:, None]*A(1.02, .96, .84)+(am*ao*(.55+.55*up))[:, None]*A(.80, .84, 1.)+(ao*.20*np.clip(.25+.5*v[:, 1]+.4*v[:, 0], 0, 1))[:, None]*A(1., .66, .40)   # duvardan sicak yansima
    out = col*lum+((np.clip(v@HV, 0, 1)**pw)*sp*s)[:, None]
    im = np.zeros(X.shape+(3,)); im.reshape(-1, 3)[hit] = np.clip(out, 0, 1)**.90; a = hit.reshape(X.shape).astype(float)
    m = np.zeros((c.H, c.W)); m[sl] = a; c.px[sl] = c.px[sl]*(1-a[..., None])+im*a[..., None]; return m
def mix(a, b, t): return a*(1-t[:, None])+b*t[:, None]
ss = lambda x, a, b: np.clip((x-a)/(b-a), 0, 1)**2*(3-2*np.clip((x-a)/(b-a), 0, 1))

# ---- alci el: elin sirti gorunur, parmaklar asagi uzanir ----
FI = [[(-12.5, 15, 1, 5.0), (-16.5, 32, 3, 4.3), (-17, 44, 0, 3.6), (-16, 53, -4, 2.8)],
      [(-3.5, 17, 2.4, 5.0), (-4.5, 36, 1, 4.3), (-3.5, 48, -6, 3.6), (-2, 55, -13, 2.8)],
      [(5.2, 16, 1.4, 4.7), (7.6, 34, -1, 4.1), (9.4, 44.5, -7, 3.4), (10, 50, -14, 2.7)],
      [(12.8, 12, -1.4, 4.1), (18.5, 26, -4, 3.5), (21.5, 34, -8, 2.9), (23, 39.5, -13, 2.3)]]
TH = [(-9, -14, -4, 6.6), (-19, -1, -5, 5.4), (-25.5, 11, -5, 4.3), (-27.5, 21, -7, 3.1)]
def hand(p):
    d = smin(cap(p, (0, -40, -2), (0, -19, -1), 9.4, 9.2), cap(p, (3.6, -40, -2), (3.6, -19, -1.5), 8.6, 8.8), 3)
    pa = ell(p, (0, 0, -1), (16, 24, 8.2)); pa = smin(pa, ell(p, (-7, 9, 0), (9, 12, 6.6)), 6); pa = smin(pa, ell(p, (8, 6, -1), (9, 13, 6.4)), 6); d = smin(d, pa, 9)
    for q in FI:
        d = smin(d, chain(p, q, .9), 3.4)
        for j, r in ((0, .9), (1, .55)): x, y, z, w = q[j]; d = smin(d, ln(p-A(x, y, z+w*.42))-w*.60*(1+r*.05), 1.4)        # bogumlar
    d = smin(d, chain(p, TH, 2), 6)
    for q in FI: d = d-.32*np.exp(-(np.abs(p[:, 0]-(q[0][0]*.55+(q[0][0]*.45)*np.clip((p[:, 1]+16)/32, 0, 1)))/1.3)**2)*ss(p[:, 1], -14, -2)*(1-ss(p[:, 1], 8, 16))*(p[:, 2] > 0)   # kirisler
    return np.maximum(d, -37-p[:, 1])                                   # bilekten duz kesik alci
def plaster(p, n):
    col = np.broadcast_to(rgb("#f3ead8"), p.shape).copy()*(1+.022*n3(p, .35)[:, None]); dn = np.zeros_like(p)
    for q in FI+[TH]:                                                   # tirnaklar
        a, b = np.array(q[-2][:3]), np.array(q[-1][:3]); u = nm(b-a); w = nm(np.cross(u, [1, 0, 0])); w = w if w[2] > 0 or w[1] > 0 else -w; s = np.cross(u, w)
        v = p-(b+u*.4); du, ds = v@u, v@s; e = np.hypot(du/2.7, ds/(q[-1][3]*.72)); m = (v@w > .4); col *= (1-.20*np.exp(-((e-1)/.16)**2)*m)[:, None]
    return col, None
put(hand, plaster, (95, 62, 6), rot(-14, 20, -22), 1.10, 62, (.10, 12))

# ---- kugu basi ----
NK = [tuple(v) for v in curve([(6, 1, 0, 6.6), (13, 9, 0, 5.8), (17.5, 22, 0, 6.0), (16, 36, 0, 6.8), (11.5, 47, 0, 6.2), (9, 53, 0, 3.4)], n=4)]
def swanhead(p):
    d = ell(p, (0, 0, 0), (12, 8.6, 7.6)); d = smin(d, ell(p, (-6, 2, 0), (9, 6.4, 5.6)), 4); d = smin(d, ell(p, (5, -2, 0), (8, 7, 6.6)), 3)
    nk = chain(p, NK, 3)
    d = smin(d, nk, 6); q = p-A(-24, 7, 0); f = np.clip((p[:, 0]+32)/20, 0, 1)
    bill = chain(p*A(1, 1, .72), [(-9, 3.4, 0, 4.4), (-20, 6.4, 0, 3.0), (-31, 9.4, 0, 2.3)], 3)
    return np.minimum(smin(d, bill, 1.6), ell(p, (-12.6, -1.6, 0), (3.6, 3.0, 2.8)))
def swanmat(p, n):
    st = n3(p*A(1, 1, 1), .9)*.5+n3(p*A(.6, 2.2, 1.4), 1.0)*.5; col = rgb("#fbf6ea")*(1+.035*st[:, None])
    x, y = p[:, 0], p[:, 1]; line = -10.6+.9*np.abs(p[:, 2])*.55-1.2*(y-3)*.12
    lore = (x < line+1.2)|((np.abs(y+.6-(x+11)*.18) < 1.9-(x+11)*.16) & (x < -1.6) & (x > -12)); col[lore] = rgb("#191315")
    b = (x < line-1.4) & ~((y < -.9) & (x > -16)) ; col[b] = mix(np.broadcast_to(rgb("#e8772a"), p[b].shape), np.broadcast_to(rgb("#d2521c"), p[b].shape), ss(y[b], 3, 9))
    col[(x < -33.4)] = rgb("#1c1414"); mo = np.abs(y-(6.6+(-12-x)*.17+.5*np.sin(x*.3))) < .36; col[mo & (x < -7.5)] = rgb("#3a1408")
    e = np.hypot(x+2.6, y+1.7); col[e < 1.55] = rgb("#0a0708"); col[np.hypot(x+3.0, y+2.2) < .34] = .9
    return col, .045*np.stack([n3(p*A(.6, 2.2, 1.4)+7, 1.), st, 0*st], -1)*(x > line)[:, None]
put(swanhead, swanmat, (183, 33, 4), rot(4, 20, -4), 1.06, 62, (.18, 16))

# ---- karpuz dilimi ----
def melon(p):
    r = ln(p*A(1, 1, 1)); s = r-26; a = p[:, 2]*np.cos(.40)-p[:, 1]*np.sin(.40); b = -p[:, 2]*np.cos(.40)-p[:, 1]*np.sin(.40)
    return np.maximum(np.maximum(np.maximum(s, a), b), 0*s-40)-.35
SD = [(x, y) for x, y in ((-18, 6), (-13, 12), (-7, 6), (-4, 16), (2, 9.5), (6, 17.5), (9, 6), (14, 12.5), (19, 6.4), (-1, 21), (-10.5, 18))]
def melmat(p, n):
    r = ln(p); fl = np.broadcast_to(rgb("#d8332c"), p.shape)*(1+.10*n3(p, 1.1)+.05*n3(p, 2.5))[:, None]; fl = mix(fl, np.broadcast_to(rgb("#ee6a55"), p.shape), ss(r, 14, 22))
    col = mix(fl, np.broadcast_to(rgb("#f2efcf"), p.shape), ss(r, 21.6, 23.2)); col = mix(col, np.broadcast_to(rgb("#8fae4e"), p.shape), ss(r, 24.2, 25.1))
    sk = r > 25.5; v = np.sin(np.arctan2(p[:, 0], p[:, 1])*13+n3(p, .5)*1.1); col[sk] = mix(np.broadcast_to(rgb("#1f4a22"), p[sk].shape), np.broadcast_to(rgb("#6d9a3c"), p[sk].shape), ss(v[sk], .1, .7))
    yy = np.hypot(p[:, 1], p[:, 2])
    for x, y in SD: e = np.hypot((p[:, 0]-x+(yy-y)*.4*np.sign(x))/1.0, (yy-y)/1.75); col[(e < 1) & (r < 24)] = rgb("#1c0c0a"); col[(e > 1) & (e < 1.3) & (r < 24)] *= .72
    return col, .10*np.stack([n3(p, 1.3), n3(p+9, 1.3), 0*r], -1)*(~sk)[:, None]
put(melon, melmat, (254, 140, 4), rot(12, 14, 16), 1.0, 28, (.28, 24))

# ---- kus ayagi: pullu bacak, uc on parmak, bir arka parmak, tirnaklar ----
TO = [[(0, 0, 0, 3.0), (-7, 8, 5, 2.7), (-16, 15, 7, 2.3), (-23, 23, 5, 1.9)], [(0, 0, 0, 3.0), (0, 11, 7, 2.8), (-1, 22, 8, 2.4), (-2, 33, 5, 1.9)],
      [(0, 0, 0, 3.0), (7, 8, 5, 2.7), (14, 16, 6, 2.3), (19, 25, 3.5, 1.8)], [(0, -2, 0, 2.4), (6, -1, -8, 2.0), (11, 3, -13, 1.5)]]
LEG = [(0, 0, 0, 3.4), (1, -12, -1, 2.8), (2.5, -26, -1, 3.0), (3, -33, -1, 4.2)]
def foot(p):
    d = chain(p, LEG, 2)
    for q in TO:
        d = smin(d, chain(p, q, 1), 1.8); a, b = np.array(q[-2][:3]), np.array(q[-1][:3]); u = nm(b-a)
        for g in q[1:-1]: d = smin(d, ln(p-A(*g[:3]))-g[3]*1.12, 1)
        d = np.minimum(d, chain(p, [tuple(b)+(q[-1][3]*.8,), tuple(b+u*4+[0, 0, 0])+(1.1,), tuple(b+u*7+[0, 2.4, -3])+(.25,)], .5))
    return d
def footmat(p, n):
    col = np.broadcast_to(rgb("#cfa04a"), p.shape)*(1+.08*n3(p, .6))[:, None]; best = np.full(len(p), 99., F); s = np.zeros(len(p), F); claw = np.zeros(len(p), bool)
    for q in [LEG]+TO:
        at = 0.
        for a, b in zip(q[:-1], q[1:]):
            a_, b_ = A(*a[:3]), A(*b[:3]); u = b_-a_; l = np.sqrt(u@u); t = (p-a_)@u/(l*l); tt = np.clip(t, 0, 1); e = ln(p-a_-tt[:, None]*u); m = e < best; best[m] = e[m]; s[m] = at+t[m]*l; at += l
            if q is not LEG and b is q[-1]: claw |= m & (t > 1.12)
            else: claw &= ~m
    g = np.sin(s*2.9); col = col*(1-.42*ss(-g, .55, 1.))[:, None]; col[claw] = rgb("#33241c")
    return col, (.35*np.cos(s*2.9)*~claw)[:, None]*A(0, 1, 0)
put(foot, footmat, (40, 84, 4), rot(-8, -14, 14), .92, 46, (.25, 18))

# ---- murekkep hokkasi: koyu cam, icinde murekkep ----
def well(p):
    q = np.stack([np.abs(p[:, 0]), np.abs(p[:, 1]-3), np.abs(p[:, 2])], -1)-A(9.4, 7.0, 9.4); d = ln(np.maximum(q, 0))+np.minimum(q.max(-1), 0)-3.0
    r = np.hypot(p[:, 0], p[:, 2]); sh = np.maximum(r-8.2, np.abs(p[:, 1]+9)-2.4)-.3; d = smin(d, sh, 4); lip = np.hypot(r-6.9, p[:, 1]+12.6)-1.9; d = smin(d, lip, .8)
    return np.maximum(d, np.minimum(5.4-r, 99)*(p[:, 1] < -9.4)+(-99)*(p[:, 1] >= -9.4))
def wellmat(p, n):
    r = np.hypot(p[:, 0], p[:, 2]); ink = (r < 5.6) & (p[:, 1] < -8.6); col = np.broadcast_to(rgb("#2c4c63"), p.shape).copy(); f = (1-np.abs(n[:, 2]))[:, None]
    col = col*(.55+1.0*f); lv = p[:, 1] > -3; col[lv] = col[lv]*A(.34, .34, .46); m = np.abs(p[:, 1]+3) < .5; col[m] = rgb("#7fa9b8")
    ed = (np.abs(np.abs(p[:, 0])-10.6) < .9) & (np.abs(p[:, 2]) > 9); col[ed] = col[ed]+.16; col[ink] = rgb("#07070f"); return col, None
put(well, wellmat, (128, 160, 6), rot(-36, -30, 14), 1.12, 25, (.95, 60), .5, .8)

# ---- kalem: koyu sap, celik uc ----
def pen(p):
    d = chain(p, [(0, -34, 0, 1.0), (0, -20, 0, 1.7), (0, 14, 0, 2.3), (0, 22, 0, 2.0)], 2); d = np.minimum(d, cap(p, (0, 22, 0), (0, 25, 0), 2.05, 1.9))
    q = p*A(1, 1, 1.5); nib = chain(q, [(0, 24, 0, 1.7), (0, 29, 0, 2.2), (0, 38, 0, .22)], 1); return np.minimum(d, nib)
def penmat(p, n):
    y = p[:, 1]; col = np.broadcast_to(rgb("#3b1d16"), p.shape).copy(); col[y > 19.6] = rgb("#c79a45"); st = y > 25; col[st] = rgb("#9aa3ac"); col[st & (np.abs(p[:, 0]) < .22) & (y > 31)] = .05; col[(y > 34.5)] = rgb("#15151f"); return col, None
put(pen, penmat, (166, 114, 8), rot(12, 10, 32), 1.0, 41, (.8, 40), .4)

# ---- salyangoz kabugu ----
TT = np.linspace(-13.5, 6.6, 92); GR = np.exp(.155*TT)
SP = np.stack([np.cos(TT)*GR*3.7, np.sin(TT)*GR*3.7, -GR*2.4+4], -1).astype(F); SR = (GR*2.75).astype(F)
def snail(p):
    d = None
    for q, r in zip(SP, SR): e = ln(p-q)-r; d = e if d is None else smin(d, e, .22*r)
    mth = SP[-1]+A(-np.sin(TT[-1]), np.cos(TT[-1]), .15)*3.5; return np.maximum(d, -(ln((p-mth)/A(1, 1, 1))-SR[-1]*.84))
def snmat(p, n):
    k = np.stack([ln(p-q)/r for q, r in zip(SP, SR)], -1); i = k.argmin(-1); v = (p-SP[i])/SR[i][:, None]; e = np.hypot(p[:, 0], p[:, 1]); rad = (v[:, 0]*np.cos(TT[i])+v[:, 1]*np.sin(TT[i])); th = np.arctan2(v[:, 2], rad)
    col = np.broadcast_to(rgb("#d9b27c"), p.shape)*(1+.10*np.sin(TT[i]*9+n3(p, .5))+.05*n3(p, 1))[:, None]
    for a, w in ((1.75, .13), (.95, .20), (.25, .16)): col = mix(col, np.broadcast_to(rgb("#6a3a20"), p.shape), .85*np.exp(-((th-a)/w)**2))
    inn = ln(p-SP[-1]-A(-np.sin(TT[-1]), np.cos(TT[-1]), .15)*3.5) < SR[-1]*.88; col[inn] = rgb("#8a5a3c"); return col, None
put(snail, snmat, (28, 26, 4), rot(24, -22, 12), 1.14, 24, (.45, 30))

# ---- patates ----
EY = [(-6, -3, 7.6), (3, 3, 8.4), (8, -4, 6), (-10, 4, 5), (0, -7, 5), (12, 3, 5)]
def potato(p):
    d = ell(p, (0, 0, 0), (15.5, 10, 9.4)); d = smin(d, ell(p, (-7, 1.6, 0), (9.6, 9.4, 9)), 5)-.42*n3(p, .16)-.10*n3(p, .45)
    for x, y, z in EY: d = d+.75*np.exp(-((p[:, 0]-x)/2.0)**2-((p[:, 1]-y)/1.0)**2)*(p[:, 2] > 0)
    return d
def pomat(p, n):
    s = n3(p, .9); col = np.broadcast_to(rgb("#b98a55"), p.shape)*(1+.10*n3(p, .3)+.06*s)[:, None]; col[s > 2.1] *= .62
    for x, y, z in EY: col *= (1-.35*np.exp(-((p[:, 0]-x)/1.8)**2-((p[:, 1]-y+.3)/.7)**2)*(p[:, 2] > 0))[:, None]
    return col, .10*np.stack([s, n3(p+5, .9), 0*s], -1)
put(potato, pomat, (262, 32, 4), rot(10, 20, -24), 1.0, 20, (.08, 12), lip=.75)

# ---- burusuk beyaz bez: kabarik bir yuzey ----
def cloth():
    """Ortasindan tutulmus gibi toplanan kare ortu: kivrimlar tepeden koselere acilir."""
    N = 1300; g = np.linspace(-1, 1, N); U, V = np.meshgrid(g, g); r0 = np.hypot(U, V); th = np.arctan2(V, U)
    lo = lambda q, k: zoom(gaussian_filter(np.random.default_rng(q).standard_normal((40, 40)), k), N/40, order=3)
    n1, n2 = lo(2, 3.2)*8, lo(5, 1.5)*3.6
    ph = th*6+.7*np.sin(th*2+1)+n1*.55; am = ss(r0, .04, .55); fo = np.cos(ph)+.35*np.cos(ph*2+1.3)*ss(r0, .3, 1.)
    rho = r0*(.60+.10*r0)*(1+.30*am*fo+.05*n2); a2 = th+.16*am*np.sin(ph)
    X, Z, H = rho*np.cos(a2), rho*np.sin(a2), .66*r0**1.15+.05*n1*r0+.035*n2*am     # H: tepeden uzaklik
    P = np.stack([X, H, Z], -1)*31@rot(-26, 0, 24).T+np.array([56., 140., 4.]); n = nm(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)))
    n = n*np.sign(n[..., 2])[..., None]
    occ = .30*np.clip(-fo, 0, 1)*am; hem = np.maximum(abs(U), abs(V)); l = np.clip(n@L, 0, 1)
    v = .12+.92*l-occ-.10*np.exp(-((hem-.93)/.010)**2)+.05*(hem > .975)
    col = c.ramp(np.clip(v, 0, 1), [(0, "#4f4648"), (.25, "#8f857d"), (.5, "#cbbda8"), (.75, "#efe4cf"), (1, "#fffdf4")])
    x, y = (P[..., 0]*SS).astype(int).ravel(), (P[..., 1]*SS).astype(int).ravel(); k = np.argsort(P[..., 2].ravel()); im = np.zeros((c.H, c.W, 3)); m = np.zeros((c.H, c.W))
    im[y[k], x[k]] = col.reshape(-1, 3)[k]; m[y[k], x[k]] = 1; return m, im
clm, clim = cloth()

# ---- tuy: ortadaki sapin iki yaninda yelpaze, dipte yumusak hav ----
RA = curve([(199, 205), (203, 190), (207, 168), (213, 140), (222, 108), (233, 78), (242, 56)], n=60); sl_ = np.r_[0, np.cumsum(np.hypot(*np.diff(RA, axis=0).T))]; SL = sl_[-1]; S0 = sl_/SL
def feather():
    dd, ix = cKDTree(RA).query(np.stack([c.X, c.Y], -1).reshape(-1, 2), distance_upper_bound=26); ok = np.isfinite(dd); ix = np.where(ok, ix, 0); tg = nm(np.gradient(RA, axis=0))
    v = np.stack([c.X, c.Y], -1).reshape(-1, 2)-RA[ix]; u = (v[:, 0]*tg[ix, 1]-v[:, 1]*tg[ix, 0]); s = S0[ix]; u = np.where(ok, u, 99); a = np.abs(u); side = u > 0
    b = s*SL-a*1.35                                                     # teller uca dogru egik
    rn = np.random.default_rng(3); g1 = gaussian_filter(rn.standard_normal((2, 2400)), (0, 2)); g1 /= g1.std(); g2 = gaussian_filter(rn.standard_normal((2, 2400)), (0, 9)); g2 /= g2.std()
    lk = lambda g: map_coordinates(g, [side.astype(float), np.clip(b*12+300, 0, 2399)], order=0)
    w = np.where(side, 12.5, 8.0)*np.clip(ss(s, .15, .36), 0, 1)*np.sqrt(np.clip((1.0-s)/.24, 0, 1)); w = np.where(ix >= len(RA)-2, 0, np.minimum(w, 13))*(1+.035*lk(g1)+.045*lk(g2))
    gap = np.zeros_like(a)
    for sd, b0, wd in ((1, .47, 1.5), (1, .70, 1.0), (0, .55, 1.1), (0, .36, 1.2), (1, .30, 1.6)):
        gap = np.maximum(gap, (side == sd)*(np.abs(b-b0*SL+4) < wd*np.clip((a/np.maximum(w, 1)-.35), 0, 1)))
    m = (np.clip((w-a)*SS*.6+.5, 0, 1)*(s > .14)*(ix < len(RA)-2)*(1-gap)).reshape(c.X.shape)
    f = np.clip(a/np.maximum(w, .5), 0, 1); lum = np.where(side, .74-.22*f+.10*np.sin(f*3), .97-.12*f)+.055*lk(g1)+.04*lk(g2)-.12*np.exp(-(a/1.2)**2)
    col = c.ramp(np.clip(lum, 0, 1).reshape(c.X.shape), [(0, "#6b6470"), (.4, "#a39c9c"), (.65, "#d8cfc0"), (.85, "#f8f2e4"), (1, "#fffef8")])
    rn = np.random.default_rng(8); hav = []
    for i in range(150):                                                # dipteki hav
        k = rn.uniform(.115, .33); j = int(np.searchsorted(S0, k)); q = RA[j]; t = tg[j]; sd = rn.choice([-1, 1]); n = np.array([-t[1], t[0]])*sd; l = rn.uniform(5, 13)*(1.25-abs(k-.21)*3); cv = rn.uniform(-.5, .9)
        hav.append([tuple(q)+(.65,), tuple(q+n*l*.5+t*l*.25)+(.5,), tuple(q+n*l+t*l*cv*.6)+(.22,)])
    h = np.maximum.reduce([c.stroke(q) for q in hav[:75]]); h2 = np.maximum.reduce([c.stroke(q) for q in hav[75:]])
    sh = [tuple(p)+(w_,) for p, w_ in zip(RA[::20], np.interp(S0[::20], [0, .05, .3, 1], [.5, 2.3, 1.7, .5]))]; r = c.stroke(sh, smooth=False)
    return m, col, h, h2, r
FE = feather(); fm = np.maximum.reduce([FE[0], .55*FE[2], .55*FE[3], FE[4]])

# ---- duvar: buyuk tas levhalar, altta tas zemin ----
gr = c.noise(1.1, 1.6)*.5+c.noise(.5)*.3+c.noise(5, 9)*.5+c.noise(16, 24)*.7; gr = (gr-gr.mean())/gr.std()
wl = c.ramp(np.clip(1.02-(c.X/288)*.42-(c.Y/226)*.30, 0, 1), [(0, "#5c4029"), (.35, "#8a6440"), (.7, "#b88d5c"), (1, "#d6ac75")])
flr = c.ramp((c.Y-FY)/(226-FY), [(0, "#7c5836"), (.25, "#a37a4c"), (1, "#b58958")])
c.px[:] = np.where((c.Y < FY)[..., None], wl, flr)*(1+.045*gr)[..., None]
def joint(p, w=.9, a=.62):                                              # derz: koyu cizgi, alt kenarinda isik
    m = c.stroke(p, w, False); c.fill(c.shift(m, .9, .9), "#ecc893", .35*a); c.fill(m, "#2f1d12", a)
Y1, Y2 = 64, 132
for q in ([(0, Y1), (288, Y1)], [(0, Y2), (288, Y2)], [(74, 0), (74, Y1)], [(222, 0), (222, Y1)], [(148, Y1), (148, Y2)], [(74, Y2), (74, FY)], [(222, Y2), (222, FY)]): joint(q)
for x in (-60, 20, 100, 180, 260, 340): joint([(148+(x-148)*.86, FY), (148+(x-148)*1.25, 227)], 1., .55)
c.fill(c.blur(c.stroke([(0, FY-.6), (288, FY-.6)], 2.2, False), .9), "#24150d", .55); c.fill(c.stroke([(0, FY+.8), (288, FY+.8)], .7, False), "#e9c692", .45)

# ---- golgeler, sonra nesneler ----
for o in SCENE: cast(o)
P = wall(c.X, c.Y)                                                      # duz nesneler: golge noktasi isiga dogru z=4 duzlemine tasinir
def flat(m, z0): t = (z0-P[..., 2])/L[2]; return map_coordinates(gaussian_filter(m, SS*1.3), [(P[..., 1]+t*L[1])*SS, (P[..., 0]+t*L[0])*SS], order=1)
global_sh = np.minimum(SH, 1-np.maximum(flat(fm, 4), flat(clm, 4))); global_sh = gaussian_filter(global_sh, SS*.5)
c.px *= 1-(1-global_sh)[..., None]*(1-np.array([.44, .42, .50]))
c.fill(clm, clim)
for o in SCENE: draw(o)
rn = np.random.default_rng(6)                                           # boynun ucundaki kisa tuyler
def plume(x, y, l, a, w): a = np.radians(a); return c.stroke([(x, y, w), (x+np.cos(a)*l*.6, y+np.sin(a)*l*.6, w*.9), (x+np.cos(a)*l, y+np.sin(a)*l, .3)])
for i in range(64):
    t = i/63; x = 191.5+rn.uniform(0, 15); y = 90-22*t+rn.uniform(-1.5, 1.5); q = plume(x+4*t, y, rn.uniform(4, 7.5), 101+rn.uniform(-11, 11)-(x-198)*1.6, 2.3); al = .92-.62*t
    c.fill(c.shift(q, .5, .6), "#7d756f", .34*al); c.fill(q, c.ramp(np.clip((c.X-191-4*t)/17, 0, 1), [(0, "#fffcf2"), (.55, "#f0e9dc"), (1, "#a39b96")]), al)
m, col, h, h2, r = FE
c.fill(h, "#cfc6bb", .75); c.fill(m, col); c.fill(h2, "#fffaf0", .85); c.fill(c.shift(r, .5, .4), "#7a6a58", .6); c.fill(r, "#f6e6c2"); c.fill(c.shift(r, -.3, -.2)*r, "#fffaf0", .6)
c.save("feather")
