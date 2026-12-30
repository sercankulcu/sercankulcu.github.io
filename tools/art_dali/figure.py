"""Insan figurleri icin kucuk uc boyutlu yontu takimi: eklemli kemikler ve kas toplari yumusak birlesir, isikla izlenir.

Koordinatlar tuval birimidir: x saga, y asagi, z bakana dogru. bone() ve ball() govdeyi kurar, draw() tuvale cizer.
"""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates, zoom
from kit import SS
def unit(v):
    v = np.array(v, float); return v/np.linalg.norm(v)
def V(*a): return np.array(a, float)
_G = gaussian_filter(np.random.default_rng(3).random((48, 48, 48)), 1.0, mode="wrap"); _G = (_G-_G.mean())/_G.std()
def folds(p, size, amp, d=(0, 1, 0), stretch=3., ridge=True):
    """Kumas kirisigi: d yonunde uzayan duzensiz sirtlar. size sirt araligi, stretch uzama."""
    d = unit(d); a = p@d; q = p-a[:, None]*d+(a/stretch)[:, None]*d; v = map_coordinates(_G, (q/size*3+11).T, order=1, mode="grid-wrap")
    return amp*(1-np.minimum(abs(v)*1.1, 1.6)) if ridge else amp*v
class Fig:
    def __init__(s, c, light=(-.5, -.6, .62), step=2):
        s.c, s.L, s.step, s.pr, s.cut, s.g, s.k, s.mats = c, unit(light), step, [], [], 0, 2.5, {}
    def mat(s, name, stops, fold=None, hard=1.): s.mats[name] = (stops, fold, hard)
    def group(s, k=2.5):
        """Yeni parca: oncekilerle erimez, keskin degerek durur."""
        s.g += 1; s.k = k
    def bone(s, a, b, radii, mat, bow=(0, 0, 0), flat=None):
        """a'dan b'ye uzanan parca. radii boyunca kalinlik; bow ortadaki egilme; flat=(yon, oran) o yonde basik."""
        a, b = np.array(a, float), np.array(b, float); h = np.linspace(0, 1, 33); r = np.atleast_1d(np.array(radii, float))
        x = np.linspace(0, 1, len(r)); R = np.interp(h, x, r)
        if len(r) > 2: q = np.concatenate([[R[0]]*3, R, [R[-1]]*3]); R = sum(q[i:i+33] for i in range(7))/7
        s.pr.append(("b", a, b-a, R, mat, s.g, s.k, np.array(bow, float), None if flat is None else (unit(flat[0]), 1/flat[1]-1)))
        return b
    def ball(s, p, r, mat, rot=0, tilt=0, turn=0, cut=False):
        """Elipsoit. rot: resim duzleminde, tilt: x ekseninde, turn: y ekseninde derece."""
        r = np.array(r if np.ndim(r) else (r, r, r), float); a, t, u = np.radians([rot, tilt, turn])
        A = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); B = np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]]); C = np.array([[np.cos(u), 0, np.sin(u)], [0, 1, 0], [-np.sin(u), 0, np.cos(u)]])
        (s.cut if cut else s.pr).append(("e", np.array(p, float), (A@B@C), r, mat, s.g, s.k))
    def _one(s, q, p):
        if q[0] == "b":
            _, a, ba, R, _, _, _, bow, flat = q; pa = p-a; h = np.clip(pa@ba/(ba@ba), 0, 1); d = pa-h[:, None]*ba
            if bow.any(): d = d-np.sin(np.pi*h)[:, None]*bow
            if flat is not None: d = d+(d@flat[0])[:, None]*flat[0]*flat[1]
            return np.sqrt((d*d).sum(1))-np.interp(h*32, np.arange(33), R)
        _, o, M, r = q[:4]; v = (p-o)@M; a = np.sqrt(((v/r)**2).sum(1)); b = np.sqrt(((v/r/r)**2).sum(1)); return a*(a-1)/np.maximum(b, 1e-6)
    def dist(s, p, ids=False):
        best = np.full(len(p), 1e9); wid = np.zeros(len(p), int); near = {}; W = {}; D = {}
        for i, q in enumerate(s.pr):
            d = s._one(q, p); g, k = q[5], q[6]
            if ids:
                if g not in near: near[g] = d.copy(); W[g] = np.full(len(p), i)
                else: m = d < near[g]; near[g][m] = d[m]; W[g][m] = i
            if g in D: e = D[g]; h = np.maximum(k-abs(e-d), 0)/k; D[g] = np.minimum(e, d)-h*h*k*.25
            else: D[g] = d
        for q in s.cut:
            if q[5] in D: D[q[5]] = np.maximum(D[q[5]], -s._one(q, p))
        for g, d in D.items():
            if ids: wid = np.where(d < best, W[g], wid)
            best = np.minimum(best, d)
        return (best, wid) if ids else best
    def draw(s, alpha=1., shadow=True, ao=1., hard=1.):
        """Cizer; maskeyi ve derinligi (tuval boyunda) dondurur."""
        c, st = s.c, s.step; P = []
        for q in s.pr:
            r = q[3].max()+abs(q[7]).max() if q[0] == "b" else q[3].max(); P += [q[1]-r, q[1]+r] if q[0] == "e" else [q[1]-r, q[1]+r, q[1]+q[2]-r, q[1]+q[2]+r]
        P = np.array(P); lo, hi = P.min(0)-2, P.max(0)+2
        x0, y0 = max(int(lo[0]*SS)//st*st, 0), max(int(lo[1]*SS)//st*st, 0); x1, y1 = min(int(hi[0]*SS), c.W), min(int(hi[1]*SS), c.H)
        X, Y = np.meshgrid(np.arange(x0, x1, st)/SS+st/SS/2, np.arange(y0, y1, st)/SS+st/SS/2); sh = X.shape; n = X.size
        p = np.stack([X.ravel(), Y.ravel(), np.full(n, hi[2])], 1); act = np.arange(n); md = np.full(n, 1e9); mz = p[:, 2].copy(); hit = np.zeros(n, bool)
        for _ in range(90):
            if not len(act): break
            d = s.dist(p[act]); b = d < md[act]; md[act[b]] = d[b]; mz[act[b]] = p[act[b], 2]; h = d < .04; hit[act[h]] = True
            p[act, 2] -= np.maximum(d*.85, .05); act = act[(~h) & (p[act, 2] > lo[2])]
        a = np.where(hit, 1., np.clip(.5-md*SS/st*.9+.5, 0, 1)); on = np.where(a > 0)[0]; p[:, 2] = mz; q = p[on]
        _, wid = s.dist(q, True); mt = np.array([pr[4] for pr in s.pr])[wid]; N = np.zeros((len(on), 3))
        for e in ((1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, 1, 1)):
            e = np.array(e, float); w = q+e*.18; d = s.dist(w)
            for name in np.unique(mt):
                f = s.mats[name][1]
                if f is not None: m = mt == name; d[m] -= f(w[m])
            N += e*d[:, None]
        N /= np.linalg.norm(N, axis=1, keepdims=True)+1e-9; lam = N@s.L; occ = np.ones(len(on))
        for t in (1.2, 3, 6): occ -= ao*.32*np.clip((t-s.dist(q+N*t))/t, 0, 1)*(1.2/t)**.35
        sun = np.ones(len(on))
        if shadow:
            t = np.full(len(on), .9)
            for _ in range(16): d = s.dist(q+N*.35+s.L*t[:, None]); sun = np.minimum(sun, np.clip(5*d/t+.25, 0, 1)); t += np.clip(d, .7, 5)
        v = np.clip((lam*.5+.5-.15)/.85, 0, 1); v = v*(.55+.45*np.where(lam > 0, sun, 1))*np.clip(occ, .25, 1); v = v**hard; col = np.zeros((n, 3))
        for name in np.unique(mt): m = mt == name; col[on[m]] = c.ramp(v[m]**s.mats[name][2], s.mats[name][0])
        A = zoom(a.reshape(sh), st, order=1, grid_mode=True, mode="nearest"); K = zoom((col*a[:, None]).reshape(*sh, 3), (st, st, 1), order=1, grid_mode=True, mode="nearest")
        hh, ww = min(A.shape[0], c.H-y0), min(A.shape[1], c.W-x0); A, K = A[:hh, :ww], K[:hh, :ww]; b = np.s_[y0:y0+hh, x0:x0+ww]
        c.px[b] = c.px[b]*(1-A[..., None]*alpha)+K*alpha; M = np.zeros((c.H, c.W)); M[b] = A; return M
    # ---- eklemli uzuvlar: boylar vucut boyundan (h) gelir, yalniz yon verilir ----
    def leg(s, hip, d1, d2, h, mat, low=None, front=(0, 0, 1), fat=1.):
        """Kalca, diz, ayak bilegi. front dizin baktigi yon."""
        hip = np.array(hip, float); f = unit(front); u = h/150*fat; kn = hip+unit(d1)*h*.243; an = kn+unit(d2)*h*.235
        s.bone(hip, kn, [8.2*u, 8.6*u, 7.6*u, 6*u, 5*u], mat, bow=f*1.3*u); s.bone(kn, an, [4.7*u, 5.3*u, 5.7*u, 4.6*u, 3.3*u, 2.9*u], low or mat, bow=-f*1.5*u); s.ball(kn+f*1.7*u, 3.9*u, low or mat); return kn, an
    def foot(s, an, d, h, mat, up=(0, -1, 0), toes=False):
        u = h/150; d = unit(d); up = np.array(up, float); up = unit(up-d*(up@d)); sd = np.cross(d, up); he = an-d*3.4*u-up*3.2*u; ba = an+d*12*u-up*4.4*u
        s.bone(an, he, [3*u, 3.3*u], mat); s.bone(an+d*1.2*u-up*.6*u, ba, [3.5*u, 3.4*u, 2.7*u], mat, flat=(sd, 1.35)); s.bone(he, ba, [3*u, 2.6*u, 2.6*u], mat, flat=(sd, 1.3))
        if toes:
            for i in range(5): t = ba+sd*(i-2)*1.75*u-up*.5*u; s.bone(t-d*1.5*u, t+d*(5.4-.65*i)*u-up*.4*u, [1.5*u, (1.55-.13*i)*u], mat)
        else: s.bone(ba, ba+d*5*u-up*.4*u, [3*u, 2.2*u], mat, flat=(sd, 1.35))
        return ba
    def arm(s, sh, d1, d2, h, mat, low=None, out=(0, 0, 1), fat=1.):
        sh = np.array(sh, float); u = h/150*fat; f = unit(out); el = sh+unit(d1)*h*.178; wr = el+unit(d2)*h*.155
        s.ball(sh, 5.4*u, mat); s.bone(sh, el, [4.7*u, 4.8*u, 4.5*u, 3.7*u], mat, bow=f*.7*u); s.bone(el, wr, [3.6*u, 4.2*u, 3.6*u, 2.7*u, 2.3*u], low or mat, bow=f*.4*u); return el, wr
    def hand(s, wr, d, n, h, mat, curl=.4, spread=.12, side=1):
        """d parmaklarin yonu, n avucun baktigi yon, side basparmagin tarafi. curl 0 acik, 1 yumruk."""
        u = h/150*1.05; d = unit(d); n = np.array(n, float); n = unit(n-d*(n@d)); t = np.cross(n, d)*side; kn = wr+d*7*u
        s.bone(wr, kn, [2.2*u, 3*u, 3*u], mat, flat=(t, 1.4))
        for i in range(4):
            a = kn+t*(1.5-i)*1.75*u; L = (4.6, 5, 4.7, 3.8)[i]*u; w = unit(d+t*(1.5-i)*spread+n*curl*1.2); e = a+w*L; w2 = unit(d*(1-1.5*curl)+n*curl*2+t*(1.5-i)*spread*.5); s.bone(a, e, [1.25*u, 1.1*u], mat); s.bone(e, e+w2*L*.9, [1.1*u, .85*u], mat)
        a = wr+d*2*u+t*2.4*u; e = a+unit(d*.8+t*(.75-.3*curl)+n*.5)*5*u; s.bone(a, e, [1.6*u, 1.3*u], mat); s.bone(e, e+unit(d+n*curl*1.4)*3.6*u, [1.25*u, .9*u], mat)
    def head(s, p, fwd, up, h, mat, ears=True):
        """Yuzu olan bas. fwd yuzun, up tepenin yonu. eyes() icin eksenleri dondurur."""
        u = h/150; F = unit(fwd); U = np.array(up, float); U = unit(U-F*(U@F)); R = np.cross(F, U); p = np.array(p, float); P = lambda f, a, r=0: p+(F*f+U*a+R*r)*u
        s.bone(P(-2.4, 2.4), P(1.2, 3), [7.4*u, 7*u], mat); s.bone(P(2, 0), P(3.6, -5.6), [6.3*u, 5.2*u, 3.5*u], mat); s.ball(P(6.2, -7.9), 1.8*u, mat)
        k = s.k; s.k = 1.4*u+.3; s.bone(P(6.7, 3, -3.4), P(6.7, 3, 3.4), [1.1*u, 1.3*u, 1.1*u], mat); s.bone(P(7.6, 2.4), P(9, -1.4), [.6*u, .75*u, .9*u], mat)
        for r in (-1, 1): s.ball(P(5.6, -1.6, r*3.6), 2.2*u, mat); s.ball(P(8.2, -1.8, r*1), .8*u, mat)
        s.k = .7*u; s.bone(P(7.2, -4.2, -1.6), P(7.2, -4.2, 1.6), [.6*u, 1*u, .6*u], mat); s.bone(P(7, -5.4, -1.3), P(7, -5.4, 1.3), [.7*u, 1.05*u, .7*u], mat); s.k = k
        if ears:
            for r in (-1, 1): s.bone(P(-1.2, 2, r*6.9), P(-.4, -1.6, r*6.5), [1.6*u, 1.1*u], mat)
        return P, F, R, u
    def eyes(s, fr, iris="#2a1a12", lid="#4a2716", lips="#b04a3c", white="#efe4d2"):
        """Bastan sonra: gozleri, kaslari, dudagi boyar; arkada kalan taraf atlanir."""
        c, (P, F, R, u) = s.c, fr
        for r in (-1, 1):
            if (F*.8+R*r*.45)[2] < .2: continue
            q = lambda f, a, b: P(f, a, r*b)[:2]; c.fill(c.poly([q(6.3, 1.1, 4.9), q(7.1, 2, 3.2), q(7.3, 1.1, 1.7), q(7.1, .3, 3.2)], True), white); e = q(7.2, 1.2, 3.1); c.fill(c.ellipse(e[0], e[1], .85*u+.12, .95*u+.12), iris)
            c.fill(c.stroke([(*q(6.1, 1, 5), .4*u), (*q(7.1, 1.9, 3.2), .7*u), (*q(7.3, 1.1, 1.6), .4*u)]), lid, .95); c.fill(c.stroke([(*q(6, 3, 5.2), .5*u), (*q(7.4, 4, 3.4), .95*u), (*q(7.8, 3.5, 1.5), .7*u)]), lid, .62)
        m = P(7.6, -3.6)[:2]; c.fill(np.exp(-((c.X-m[0])/(3.6*u))**2-((c.Y-m[1])/(2.6*u))**2), "#efbe96", .55)
        a, b, d = P(7.2, -4.7, -1.8)[:2], P(8.2, -4.7, 0)[:2], P(7.2, -4.7, 1.8)[:2]; c.fill(c.stroke([(*a, .7*u), (*b, 2.1*u), (*d, .7*u)]), lips, .75); c.fill(c.stroke([(*a, .4*u), (*b, .6*u), (*d, .4*u)]), "#6a2a22", .4)
    def hair(s, fr, mat, rng, n=70, curl=2.1, back=-1., low=-3.):
        """Bukleli sac: kafatasinin yuz disinda kalan kismina toplar."""
        P = fr[0]; u = fr[3]; s.group(1.); s.bone(P(-3.4, 3), P(-.6, 4.6), [7.4*u, 7*u], mat)
        for _ in range(n):
            q = rng.normal(size=3); q /= np.linalg.norm(q)
            if q[1] < low/8 or (q[0] > .45 and q[1] < .62): continue
            s.ball(P(-1.8+q[0]*8, 3+q[1]*7.8, q[2]*7.8), rng.uniform(.7, 1.15)*curl*u, mat)
