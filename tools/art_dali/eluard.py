"""Portrait of Paul Eluard (1929) uzerine: colun ustunde yuzen sair bustu, alninda ince bir el ve pervane, uyuyan bas ile balik ve cekirge, aslan ile kadin yuzlu testi, altta kenetli eller ve sac."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from kit import Canvas, SS, curve, rgb
W, H = 206, 268; c = Canvas(W, H, seed=3); R = np.random.default_rng(4); Q = 2; F4 = np.float32
unit = lambda v: (np.array(v, F4)/np.linalg.norm(v)).astype(F4); LGT = unit([-.64, .56, .60])
CX, CY, S = 104, 88, 31.; nw, nh = W*SS//Q, H*SS//Q; ln = lambda q: np.sqrt((q*q).sum(1))
def ell(p, ce, r): q = p-np.array(ce, F4); r = np.array(r, F4); a = ln(q/r); return a*(a-1)/np.maximum(ln(q/r**2), 1e-6)
def cap(p, a, b, ra, rb): a, b = np.array(a, F4), np.array(b, F4); d = b-a; t = np.clip((p-a)@d/(d@d), 0, 1); return ln(p-a-t[:, None]*d)-(ra+(rb-ra)*t)
def su(a, b, k): h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def sd(a, b, k): return -su(-a, b, k)
def rot(yaw, pitch=0, roll=0):
    y, x, z = np.radians([yaw, pitch, roll]); cy, sy, cx, sx, cz, sz = np.cos(y), np.sin(y), np.cos(x), np.sin(x), np.cos(z), np.sin(z)
    return (np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])@np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])@np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])).astype(F4)
G = 96; vol = lambda s: (lambda n: (n-n.mean())/n.std())(gaussian_filter(R.random((G, G, G)), s, mode="wrap")).astype(F4)
V1, V2 = vol(1.), vol(2.6)
def tex(v, p, k, o=0): return map_coordinates(v, [(p[:, i]*k[i]+o) % G for i in range(3)], order=1, mode="grid-wrap")
stp = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1)); gs = lambda x, y, cx, cy, rx, ry: np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
# ---- sairin basi ----
RH, CH = rot(14, 3, -2), np.array([0, 0, 0], F4); EY = (.285, -.02, .60)
def head(q):
    x = abs(q[:, 0]); m = np.stack([x, q[:, 1], q[:, 2]], 1)
    d = ell(q, (0, .42, -.14), (.76, .76, .93)); d = su(d, ell(q, (0, .40, .22), (.67, .60, .66)), .25); d = su(d, ell(q, (0, -.40, .18), (.57, .74, .64)), .28)
    d = su(d, ell(m, (.36, -.62, .20), (.20, .28, .34)), .20); d = su(d, ell(q, (0, -.98, .52), (.19, .17, .22)), .20); d = su(d, ell(m, (.42, -.28, .50), (.18, .15, .20)), .16)
    d = su(d, cap(m, (.10, .16, .82), (.46, .18, .60), .085, .08), .12); d = sd(d, ell(m, (EY[0]+.02, -.02, .92), (.20, .13, .19)), .14)
    d = su(d, cap(q, (0, .12, .80), (0, -.34, 1.07), .066, .095), .12); d = su(d, ell(q, (0, -.38, 1.06), (.105, .095, .11)), .06); d = su(d, ell(m, (.100, -.41, .94), (.070, .070, .10)), .05); d = sd(d, ell(m, (.055, -.475, .99), (.036, .030, .06)), .03)
    d = su(d, ell(q, (0, -.60, .72), (.28, .12, .16)), .12); d = su(d, ell(m, (.07, -.640, .860), (.14, .036, .05)), .05); d = su(d, ell(q, (0, -.728, .835), (.15, .048, .055)), .07); d = sd(d, cap(m, (0, -.682, .94), (.24, -.690, .76), .014, .012), .035)
    d = sd(d, cap(m, (.19, -.42, .92), (.29, -.68, .76), .016, .012), .10)
    e = m-np.array(EY, F4); dx, dy = e[:, 0], e[:, 1]; lid = np.maximum(ln(e)-.222, -(abs(dy+.004-.01*dx/.2)-.072*(1-(dx/.205)**2))*.8); d = su(d, lid, .035)
    k = q.copy(); k[:, 0] = x; o = ell(k, (.75, -.06, -.10), (.09, .27, .17)); o = sd(o, ell(k, (.84, -.03, -.06), (.07, .17, .09)), .05); return su(d, o, .05)
eye = lambda q: ln(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], 1)-np.array(EY, F4))-.193
def hair(q):
    d = ell(q, (0, .42, -.20), (.835, .83, 1.13))+.022*tex(V1, q, (16, 16, 4)); ax = abs(q[:, 0])
    ln_ = np.minimum(.64+.10*np.cos(q[:, 0]*3+.6)-.35*np.maximum(ax-.42, 0)-q[:, 1], np.maximum(q[:, 2]-.22+.25*np.maximum(-q[:, 1], 0), .0*ax-.02+(.0-.0)*ax-.0+(-.38-q[:, 1])))
    return np.maximum(d, ln_*.7+.02*tex(V1, q, (14, 14, 6)))
RB, CB = rot(22), np.array([-.05, 0, -.35], F4); vee = lambda y: np.interp(y, [-3.6, -2.9, -1.6, -1.1], [.04, .22, .44, .40])
def torso(q): d = ell(q, (0, -2.95, -.1), (1.62, 1.75, 1.0)); d = su(d, ell(q, (0, -2.05, -.32), (1.80, .60, .66)), .4); return su(d, cap(q, (0, -1.1, -.36), (0, -1.75, -.36), .46, .70), .4)
def cloth(q):
    x, y = q[:, 0], q[:, 1]; t = torso(q); s = abs(x)-vee(y); fr = stp(-.2, .2, q[:, 2]); lw = np.interp(y, [-3.6, -2.25, -2.08, -1.3], [.02, .56, .38, .34]); lap = stp(0, .05, s)*stp(0, .10, lw-s)*fr
    fold = .030*tex(V2, q, (13, 3.5, 13), 11)+.02*tex(V2, q, (5, 5, 5), 50); cut = -(y+3.3)        # bust asagida dagilir
    j = t-.12-.08*lap+fold*(1-.8*lap)+.2*stp(0, .10, -s)*fr; sh = np.maximum(t-.03, cut+.02); return np.maximum(np.maximum(j, y+1.30-.22*q[:, 2]), cut*.8), sh
def tie(q):
    x, y, z = q.T; a = ell(q, (0, -1.60, TZ[0]), (.115, .12, .09)); w = np.interp(y, [-3.2, -1.7], [.20, .085]); return np.minimum(a, np.maximum(np.maximum(np.maximum(abs(x)-w, torso(q)-.085), -(y+3.3)), np.maximum(y+1.62, -z)))
zz = np.linspace(0, 2, 500); TZ = [float(zz[np.argmin(abs(torso(np.stack([zz*0, zz*0-1.60, zz], 1).astype(F4))-.03))])]
def collar(q):
    x = abs(q[:, 0]); k = np.stack([x, q[:, 1], q[:, 2]], 1); rr = np.sqrt(q[:, 0]**2+(q[:, 2]+.28)**2); a = np.maximum(abs(rr-.56-.10*(-1.2-q[:, 1]))-.035, abs(q[:, 1]+1.28+.22*q[:, 2])-.20)
    u = (k-np.array([.23, -1.58, .36], F4))@rot(18, -34, 24); b = np.maximum(np.maximum(abs(u[:, 0])-.17, abs(u[:, 1])-.19), abs(u[:, 2]+.25*u[:, 0]**2)-.03)-.02; return np.minimum(a, np.maximum(b, -(x-.02)))
neck = lambda q: cap(q, (-.04, .0, -.10), (0, -1.6, -.32), .44, .52)
# ---- ince el: avuc yukarida, parmaklar asagi ----
def hand(q, fl, bend):
    d = ell(q, (0, 0, 0), (.30, .36, .13)); d = su(d, cap(q, (.02, .25, -.02), (.10, 1.0, -.10), .17, .15), .12)
    for i, (x0, x1, l) in enumerate(((-.22, -.36, .50), (-.075, -.11, .60), (.075, .10, .56), (.21, .31, .42))):
        a, b, e = (x0, -.24, .02), ((x0+x1)/2, -.24-l*.55, .02+bend*.3), (x1, -.24-l, .02-bend); d = su(d, su(cap(q, a, b, .080, .066), cap(q, b, e, .066, .044), .03), .05)
    return su(d, su(cap(q, (.22*fl, .12, .02), (.42*fl, -.12, .10), .09, .075), cap(q, (.42*fl, -.12, .10), (.46*fl, -.36, .08), .075, .05), .03), .06)
HA, HAR = np.array([.10, 1.62, 1.02], F4), rot(10, 18, -10)
# ---- uyuyan bas, balik, cekirge ----
SC, SR, SK = np.array([2.12, -1.95, 1.5], F4), rot(0, 0, 28), .74
def sleeper(p):
    q = ((p-SC)@SR)/SK; q = np.stack([-q[:, 0], -q[:, 2], q[:, 1]], 1); d = ell(q, (0, 0, .06), (.98, .60, .52)); d = su(d, ell(q, (.66, -.02, -.10), (.36, .34, .34)), .25); d = su(d, cap(q, (.80, -.18, .02), (1.24, -.34, -.30), .13, .16), .12); d = su(d, ell(q, (1.02, -.42, -.33), (.10, .10, .08)), .06)
    d = su(d, ell(q, (.10, -.52, -.12), (.30, .14, .20)), .16); d = su(d, cap(q, (.18, -.42, .34), (.62, -.34, .26), .07, .06), .12); d = sd(d, ell(q, (.42, -.62, .10), (.22, .10, .10)), .10); d = su(d, ell(q, (.42, -.42, .08), (.18, .12, .10)), .05); return d*SK, q
FM = np.array([2.72, -.58, 1.0], F4); FR = rot(0, 0, -9)
def fish(p):
    q = (p-FM)@FR; x, y, z = q.T; w = np.interp(y, [-.95, -.75, -.4, 0, .4, .75], [.20, .30, .37, .34, .20, .09]); d = np.maximum(np.hypot(x, z/.62)-w, np.maximum(y-.80, -y-.95))*.62
    a = np.maximum(np.maximum(abs(x)-.07-.62*np.maximum(y-.62, 0), abs(z)-.035), np.maximum(.55-y, y-1.02+.9*np.maximum(.16-abs(x), 0)))*.7; f1 = np.maximum(np.maximum(-x+.05, x-.50+.9*abs(y+.02)), abs(z)-.025)*.7; f2 = np.maximum(np.maximum(x+.05, -x-.44+1.1*abs(y-.10)), abs(z)-.025)*.7
    m = np.maximum(-(np.abs(x)-.17+.0*y), 0)*0+np.maximum(abs(x)-.75*np.maximum(-.62-y, 0), -9); return np.maximum(np.minimum(np.minimum(su(d, a, .08), f1), f2), -m)
def hopper(p):
    A = np.array([.80, -2.84, 2.0], F4); q = (p-A)@rot(0, 0, 16); d = su(cap(q, (-.42, .04, 0), (.05, 0, 0), .12, .13), cap(q, (.05, 0, 0), (.80, -.10, -.02), .12, .045), .08); d = su(d, ell(q, (-.55, .02, 0), (.12, .13, .11)), .03)
    for z in (.12,): d = np.minimum(d, np.minimum(cap(q, (.08, -.02, z), (.46, .46, z+.05), .055, .03), cap(q, (.46, .46, z+.05), (.62, -.30, z+.05), .026, .016)))
    for x in (-.35, -.12): d = np.minimum(d, np.minimum(cap(q, (x, -.05, .08), (x-.08, -.22, .16), .024, .02), cap(q, (x-.08, -.22, .16), (x-.02, -.40, .12), .02, .012)))
    for y in (.02, .10): d = np.minimum(d, cap(q, (-.58, .10, .04), (-.88, .28+y, .1), .016, .008))
    return d
# ---- aslan saga, testi sola bakar ----
LC, JC = np.array([-2.62, 1.62, .5], F4), np.array([-1.42, 1.95, .5], F4)
def lion(p):
    q = (p-LC)*np.array([-1, 1, 1], F4)/1.12; d = ell(q, (0, 0, .10), (.33, .33, .34)); d = su(d, ell(q, (-.28, -.04, .12), (.22, .14, .17)), .10); d = su(d, cap(q, (-.12, -.24, .10), (-.36, -.28, .12), .10, .08), .06); d = su(d, ell(q, (-.44, .02, .12), (.06, .05, .08)), .03)
    d = su(d, ell(q, (-.16, .15, .34), (.12, .05, .07)), .05); d = su(d, ell(q, (.10, .30, .24), (.09, .10, .06)), .03); return d*1.12, (ell(q, (.24, -.06, 0), (.42, .54, .40))+.055*tex(V1, q, (13, 13, 9)))*1.12, q
def jug(p):
    q = p-JC; x, y, z = q.T; rr = np.hypot(x, z); d = ell(q, (0, -.02, 0), (.40, .44, .38)); d = su(d, np.maximum(abs(rr-.15-.35*np.maximum(y-.55, 0)**1.0)-.035, np.maximum(y-.72, .3-y)), .10); d = su(d, np.maximum(rr-.20, abs(y+.46)-.05), .06)
    d = np.minimum(d, np.maximum(np.hypot(np.hypot((x-.34)/.8, y-.22)-.26, z)-.04, -(x-.22)))
    d = su(d, cap(q, (-.38, .10, .10), (-.50, -.05, .12), .045, .06), .06); d = su(d, ell(q, (-.38, -.16, .11), (.06, .028, .07)), .03); d = su(d, ell(q, (-.36, -.22, .11), (.055, .03, .06)), .03); d = su(d, ell(q, (-.27, -.35, .10), (.09, .07, .09)), .06); return sd(d, ell(q, (-.36, .06, .30), (.10, .06, .08)), .06)
# ---- alttaki kenetli eller ----
KC = np.array([-.55, -4.62, .8], F4)
def clasp(p):
    q = (p-KC)/.92; d = np.full(len(p), 9., F4)
    for s in (-1, 1):
        a = su(ell(q, (.36*s, .0, -.02), (.40, .30, .22)), cap(q, (.55*s, -.03, -.05), (1.35*s, -.26, -.15), .22, .19), .2); a = su(a, su(cap(q, (.42*s, .20, .12), (.14*s, .36, .18), .10, .085), cap(q, (.14*s, .36, .18), (-.12*s, .36-.05*s, .16), .085, .06), .03), .06); d = np.minimum(d, a)
    for i in range(8):
        s = 1 if i % 2 else -1; y = .20-.072*i; a, b, e = (.30*s, y+.02, .16), (-.02*s, y, .30), (-.34*s, y-.03, .20); d = np.minimum(d, su(cap(q, a, b, .062, .058), cap(q, b, e, .058, .044), .03))
    return d*.92
def parts(p):
    """0 ten 1 goz 2 sac 3 ceket 4 gomlek 5 yaka 6 kravat 7 ince el 8 uyuyan 9 balik 10 cekirge 11 aslan yuzu 12 yele 13 testi 14 eller"""
    n = len(p); D = np.full((15, n), 9., F4)
    def put(ce, r, ids, f):
        b = ln(p-np.array(ce, F4))-r; k = b < .12; D[ids[0]] = np.minimum(D[ids[0]], np.where(k, 9, b+.05))
        if k.any():
            v = f(p[k]); v = v if isinstance(v, tuple) else (v,)
            for i, a in zip(ids, v): D[i, k] = np.minimum(D[i, k], a)
    put((0, 0, 0), 1.5, (0, 1, 2), lambda g: (lambda q: (np.minimum(head(q), neck((g-CB)@RB)), eye(q), hair(q)))((g-CH)@RH))
    put((0, -2.15, -.3), 2.25, (3, 4, 5, 6, 0), lambda g: (lambda q: cloth(q)+(collar(q), tie(q), neck(q)))((g-CB)@RB))
    put(HA, 1.35, (7,), lambda g: hand((g-HA)@HAR, 1, .10)); put(SC, 1.15, (8,), lambda g: sleeper(g)[0]); put(FM, 1.25, (9,), fish); put((.95, -2.78, 2.0), 1.2, (10,), hopper)
    put(LC, .95, (11, 12), lambda g: lion(g)[:2]); put(JC, .95, (13,), jug); put(KC, 1.6, (14,), clasp); return D
scene = lambda p: parts(p).min(0)
gx, gy = np.meshgrid(((np.arange(nw)+.5)*Q/SS-CX)/S, (CY-(np.arange(nh)+.5)*Q/SS)/S); O = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, 2.7)], 1).astype(F4); DR = np.array([0, 0, -1], F4)
def march(o, d, t0, t1, n, soft=None):
    t = np.full(len(o), t0, F4); live = np.arange(len(o)); hit = np.zeros(len(o), bool); res = np.ones(len(o), F4)
    for i in range(n):
        h = scene(o[live]+d*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(.5+soft*h/np.maximum(t[live], .05), 0, 1))
        e = h < (-.03 if soft else .003); hit[live[e]] = True; t[live] += np.maximum(h*.75, .025 if soft else 0); live = live[~e & (t[live] < t1)]
        if not len(live): break
    return t, hit, res
t, hit, _ = march(O, DR, 0, 4.4, 90); I = np.flatnonzero(hit); P = O[I]+DR*t[I, None]; ID = parts(P).argmin(0); E3 = np.eye(3, dtype=F4)
nr = np.stack([scene(P+E3[i]*.006)-scene(P-E3[i]*.006) for i in range(3)], -1); nr /= np.linalg.norm(nr, axis=1, keepdims=True)+1e-9
lin = lambda h: rgb(h)**2.2; one = np.ones((len(P), 3)); mix = lambda a, b, w: a*(1-w[:, None])+b*w[:, None]
def ramp(v, st): k = [a for a, _ in st]; q = np.array([lin(b) for _, b in st]); return np.stack([np.interp(v, k, q[:, i]) for i in range(3)], -1)
col = np.zeros_like(P, float); spec = np.zeros(len(P)); sharp = np.full(len(P), 20.)
for k, h in {3: "#4a4e5c", 4: "#dcd8ca", 5: "#ebe6d8", 6: "#5e2226", 7: "#e8c3a4", 13: "#c98a6a", 14: "#dcae88"}.items(): col[ID == k] = lin(h)
spec[ID == 13] = .25; spec[ID == 7] = .10; spec[ID == 9] = .30
q = (P-CH)@RH; x, y, z = q.T; ax = abs(x); red = lin("#c0654c"); sk = lin("#deb393")*one
sk = mix(sk, red, np.clip(.36*gs(ax, y, .40, -.32, .2, .17)+.35*gs(x, y, 0, -.38, .12, .12)+.3*gs(ax, y, .76, -.05, .1, .26), 0, 1)); sk = mix(sk, lin("#a08478"), .22*stp(-.5, -.8, y)*stp(-1.3, -1.0, y))
sk = mix(sk, lin("#bc7a74"), .85*(z > .5)*stp(1.1, .8, np.sqrt((x/.22)**2+((y+.70)/.088)**2))); sk = mix(sk, lin("#94614e"), .42*gs(ax, y, .285, -.02, .24, .12)*(z > .4))
br = stp(1.1, .75, np.sqrt(((ax-.30)/.25)**2+((y-.195-.05*(ax-.25))/.046)**2)+.2*tex(V1, q, (10, 34, 5)))*(z > .4); sk = mix(sk, lin("#4a3220"), br*.9)
sk = mix(sk, lin("#3a2018"), .8*(z > .4)*np.exp(-((y-.055-.05*(ax-.285)+1.9*(ax-.285)**2)/.018)**2)*(abs(ax-.285) < .20)); sk = mix(sk, lin("#4a2018"), .7*(z > .6)*np.exp(-((y+.683)/.013)**2)*(ax < .23)); s = ID == 0; col[s] = sk[s]; spec[s] = .08
s = ID == 2; hn = nr+.45*np.stack([tex(V1, q, (20, 20, 5), o) for o in (0, 31, 63)], 1); hn /= np.linalg.norm(hn, axis=1, keepdims=True); nr[s] = hn[s]; col[s] = ramp(.5+.25*tex(V1, q, (20, 20, 5)), [(0, "#2e1c10"), (.5, "#5e3e22"), (1, "#94693a")])[s]; spec[s] = .10
s = ID == 1; ce = np.stack([np.sign(x)*EY[0], x*0+EY[1], x*0+EY[2]], 1); g = q-ce; g /= np.linalg.norm(g, axis=1, keepdims=True); gz = np.array([0, 0, 1])@RH; gz = gz*np.array([.8, 1, 1]); gz /= np.linalg.norm(gz); a = np.arccos(np.clip(g@gz, -1, 1))
ec = mix(lin("#dcd4c6")*one, lin("#7ea2b4"), stp(.50, .44, a)); ec = mix(ec, lin("#0c0c10"), np.maximum(stp(.22, .17, a), .75*np.exp(-((a-.47)/.05)**2))); col[s] = ec[s]; spec[s] = .5; sharp[s] = 60
qb = (P-CB)@RB; s = ID == 3; col[s] *= (1+.12*tex(V2, qb, (13, 3.5, 13), 11)+.04*tex(V1, qb, (30, 30, 30)))[s, None]; s = ID == 6; col[s] *= (1+.25*np.sign(np.sin(26*(qb[:, 1]+qb[:, 0]))))[s, None]
_, q = sleeper(P); s = ID == 8; sl = mix(lin("#e4bd80")*one, lin("#cc6a45"), np.clip(.6*gs(q[:, 0], q[:, 2], .10, -.12, .32, .2)+.6*gs(q[:, 0], q[:, 2], 1.12, -.3, .2, .2), 0, 1)); f = q[:, 1] < -.15; w2 = q[:, (0, 2)]; la = np.zeros(len(P))
for i in range(7): b = (i-3)/3; e = np.array([.42+.19*b, .015+.04*b*b]); g = np.array([.42+.30*b, -.19+.05*abs(b)])-e; u = np.clip((w2-e)@g/(g@g), 0, 1); la = np.maximum(la, stp(.030, .012, ln(w2-e-u[:, None]*g)+.010*u))
xx = q[:, 0]-.42; la = np.maximum(la, np.exp(-((q[:, 2]-.045-xx**2)/.034)**2)*(abs(xx) < .22)); sl = mix(sl, lin("#2a140c")*one, la*f); sl = mix(sl, lin("#7a4a26")*one, .7*f*stp(.05, .02, abs(q[:, 2]-.30+.5*(q[:, 0]-.4)**2))*(abs(q[:, 0]-.4) < .26))
hr = stp(-.30, -.46, q[:, 0]+.35*q[:, 2]+.05*np.sin(14*q[:, 2])); sl = mix(sl, ramp(.5+.35*np.sin(30*(q[:, 2]+.3*q[:, 0]))+.1*tex(V1, q, (12, 12, 12)), [(0, "#3a1d0e"), (.6, "#7a4520"), (1, "#b87a3c")]), hr*.9); col[s] = sl[s]
s = ID == 9; fq = (P-FM)@FR; fx, fy = fq[:, 1], fq[:, 0]; sc = np.maximum(0, np.cos(26*fx+3*np.cos(22*fy)))**2; col[s] = mix(ramp(np.clip(.5+.5*nr[:, 0]*-1, 0, 1), [(0, "#6a5a64"), (.5, "#a9726a"), (1, "#d9a890")]), lin("#4a3440")*one, .35*sc)[s]
s = ID == 10; col[s] = ramp(.5+.3*np.sin(P[:, 0]*34)+.1*tex(V1, P, (20, 20, 20)), [(0, "#4a5a22"), (.6, "#8a9a3a"), (1, "#c2c866")])[s]
_, _, q = lion(P); s = ID == 11; col[s] = mix(lin("#cf9850")*one, lin("#4a1a10")*one, np.clip(stp(.055, .03, abs(q[:, 1]+.165+.12*(q[:, 0]+.3)))*(q[:, 0] < -.10)*(q[:, 0] > -.5)+stp(.055, .035, ln(q[:, :2]-np.array([-.21, .085], F4)))+stp(.05, .03, ln(q[:, :2]-np.array([-.47, .02], F4))), 0, 1))[s]; s = ID == 12; col[s] = ramp(.5+.28*tex(V1, q, (13, 13, 9)), [(0, "#4a240e"), (.5, "#9a5a26"), (1, "#d89a4a")])[s]
q = P-JC; s = ID == 13; jn = np.clip(stp(.022, .010, abs(q[:, 1]-.05+1.5*(q[:, 0]+.32)**2))*(abs(q[:, 0]+.32) < .075)+stp(.02, .01, abs(q[:, 1]-.15+1.2*(q[:, 0]+.31)**2))*(abs(q[:, 0]+.31) < .10), 0, 1)*(q[:, 2] > 0); col[s] = mix(mix(col, lin("#b23c34")*one, .8*stp(.10, .07, np.hypot(q[:, 0]+.38, (q[:, 1]+.19)*1.5))), lin("#3a1810")*one, jn)[s]
# ---- isik ----
nl = nr@LGT; j = np.flatnonzero(nl > 0); sh = np.zeros(len(P)); _, _, r = march((P+nr*.03)[j], LGT, .03, 2.8, 40, soft=6.); sh[j] = np.clip((r-.08)/.7, 0, 1); ao = np.ones(len(P))
for h, w in ((.06, 3.), (.16, 1.3), (.36, .5)): ao -= w*np.clip(h-scene((P+nr*h).astype(F4)), 0, 1)
ao = np.clip(ao, .14, 1); hv = unit(LGT-DR); dif = np.clip(nl, 0, 1)*sh; skn = np.isin(ID, (0, 7, 8, 14)); wrap = np.clip((nl+.35)/1.35, 0, 1)*(.4+.6*sh)*skn; amb = (.17+.10*np.clip(nr[:, 1], 0, 1)+.12*np.clip(nr[:, 0], 0, 1))*ao
out = col*(dif[:, None]*np.array([1.5, 1.38, 1.15])+wrap[:, None]*np.array([.32, .20, .14])+amb[:, None]*np.array([.86, .98, 1.2]))+(spec*np.clip(nr@hv, 0, 1)**sharp*sh)[:, None]; out = 1-np.exp(-out*1.3)
# ---- gok, ova, uzak ----
HZ = 196
c.vgrad(0, HZ, [(0, "#2a5f94"), (.35, "#4f8bb2"), (.68, "#97bcc0"), (.88, "#dcdcb8"), (1, "#f0e2ae")]); cl = np.clip((c.noise(3.5, 26)-.60)*3, 0, 1); c.fill(cl*(c.Y < HZ-12), "#e8ead8", .35)
c.vgrad(HZ, H, [(0, "#e0c890"), (.2, "#c9a566"), (.6, "#a87e48"), (1, "#7a5630")]); c.px *= 1+((c.noise(.8, 7)-.5)*.18*(c.Y > HZ))[..., None]
m = c.poly(list(curve([(118, HZ), (134, HZ-3), (150, HZ-7), (164, HZ-5), (180, HZ-9), (206, HZ-6)]))+[(206, HZ+1), (118, HZ+1)]); c.fill(m, c.ramp(np.clip((HZ-c.Y)/9+.4*(c.noise(1, 1.6)-.5), 0, 1), [(0, "#cbb48c"), (1, "#9a8a84")]))
c.mul(c.blur(c.ellipse(112, 212, 58, 4.6), 2.6)*.75, .42); c.mul(c.blur(c.ellipse(176, 222, 30, 3), 1.6)*.7, .45)       # yuzen seylerin golgesi
for x, h in ((40, 9), (45.5, 5.4)):                          # uzakta adam ile cocuk
    y = 205; c.fill(c.blur(c.poly([(x-1, y), (x+1, y), (x+h*2.1, y+2.4), (x+h*2, y+3.2)]), .2), "#5a3a22", .7); b = np.maximum.reduce([c.stroke([(x-.10*h, y, .13*h), (x, y-.45*h, .2*h)], smooth=False), c.stroke([(x+.12*h, y, .13*h), (x, y-.45*h, .2*h)], smooth=False), c.stroke([(x, y-.42*h, .26*h), (x, y-.78*h, .24*h)], smooth=False), c.ellipse(x, y-.93*h, .09*h, .11*h)]); c.fill(b, "#2c2a34")
c.fill(c.stroke([(41, 199.6), (43.4, 201.2), (45, 201)], .8), "#2c2a34")
# kayalar ve ellere akan sac
K = (-.6, -.6, .55); rk = c.poly([(-2, 236), (6, 229), (15, 232), (22, 226), (31, 233), (38, 241), (45, 250), (38, 256), (-2, 258)]); c.mul(c.blur(c.shift(rk, 5, 2), 1.4)*.8, .4); c.solid(rk, [(0, "#4a3222"), (.45, "#a07848"), (.8, "#dab878"), (1, "#f6e4b0")], K, 6, bump=c.noise(3.4, 2.4)*9+c.noise(1, 1)*1.6)
for i in range(26):
    u = i/25; y0 = 231+14*u; y1 = 236+11*u; dy = 5*np.sin(i*2.1); c.fill(c.stroke([(24+3*np.sin(i), y0, .5), (40, y0+7+dy*.3, .9), (58, y1-7+dy*.5, 1), (78, y1+3+dy*.2, .9), (104, y1+4-dy*.6, .8), (128, y1+1+dy*.4, .7), (146+6*np.sin(i*1.7), y1+9+dy*.6, .35)]), ("#5a3216", "#7e4c22", "#a56e34", "#c99450")[i % 4], .95)
buf = np.zeros((nw*nh, 3)); buf[I] = np.clip(out, 0, 1)**(1/2.2); al = np.zeros(nw*nh); al[I] = np.where(np.isin(ID, (3, 4, 5, 6)), stp(-2.95, -2.35, P[:, 1]+.10*np.sin(4*P[:, 0]+1)+.05*np.sin(11*P[:, 0])), 1); buf *= al[:, None]; up = lambda a: np.asarray(Image.fromarray((np.clip(a, 0, 1)*255).round().astype(np.uint8)).resize((c.W, c.H), Image.BICUBIC), float)/255
hs = up(np.where(np.isin(np.arange(nw*nh), I[ID == 14]), 1., 0).reshape(nh, nw)); c.mul(c.blur(c.shift(hs, 4, 6), 2)*.8, .45)
A = up(al.reshape(nh, nw)); c.px = np.clip(c.px, 0, 1)*(1-A[..., None])+up(buf.reshape(nh, nw, 3))
# balik agzi, disleri, gozu; ellerin onune dusen birkac tel; pervane
s2 = lambda p: (CX+p[0]*S, CY-p[1]*S)
f2s = lambda u, v: s2((FM+FR@np.array([u, v, 0]))[:2]); ex, ey = f2s(.14, -.46); c.fill(c.ellipse(ex, ey, 2.4, 2.4), "#f0e2c0"); c.fill(c.ellipse(ex, ey, 1.3, 1.3), "#140c0c"); c.fill(c.stroke([f2s(-.32, -.30), f2s(0, -.22), f2s(.33, -.30)], .7), "#5a3c40", .8)
for sg in (-1, 1):
    for i in range(4): v = -.70-i*.055; u = sg*.75*(-.62-v); c.fill(c.poly([f2s(u, v+.028), f2s(u, v-.028), f2s(u-sg*.075, v-.02)]), "#fff6e0")
for i in range(5): c.fill(c.stroke([(48+i*2, 240+i*1.6, .5), (66, 236+i*3.4, .8), (92, 246+i*2, .7), (112, 240+i*3, .35)]), ("#7e4c22", "#b57e3c")[i % 2], .8)
mx, my = s2((-.40, .78)); WG = [(0, "#5a3a20"), (.5, "#b48a58"), (.8, "#e2c492"), (1, "#fff0cc")]
for a, b in (([(0, 0), (-8, -6.5), (-13, -5), (-11, 0), (-4, 2)], 0), ([(0, 0), (7, -7.5), (12, -7.5), (11.5, -2), (4, 1.6)], 0), ([(0, .6), (-6, 2), (-8, 6), (-3.6, 7), (0, 3)], 1), ([(0, .6), (6, 1), (9, 4.6), (4.6, 6.6), (.6, 3)], 1)):
    m = c.poly([(mx+u, my+v) for u, v in a], True); c.mul(c.blur(c.shift(m, 1.2, 1.6), .6)*.6, .4); c.solid(m, WG, (-.6, -.6, .6), 1.4, bump=c.noise(.5, .8)*.5)
for u, v in ((-8.6, -3), (8.6, -4)): c.fill(c.ellipse(mx+u, my+v, 1.5, 1.4), "#4a2814"); c.fill(c.ellipse(mx+u, my+v, .6, .6), "#e8c890")
c.solid(c.stroke([(mx, my-2, 1.8), (mx+.2, my+2, 2), (mx+.4, my+5.6, .9)]), [(0, "#2a160c"), (.6, "#7a5434"), (1, "#c89c6a")], (-.6, -.6, .6), 1); c.fill(np.maximum(c.stroke([(mx, my-2.4), (mx-2.6, my-6)], .4), c.stroke([(mx+.2, my-2.4), (mx+3, my-6)], .4)), "#2a160c")
c.save("eluard", 200)
