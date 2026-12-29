"""Portrait of My Father (1925) uzerine: iri yapili noter, koyu ceket, elinde pipo, sert bakis; durus ve kadraj bizim."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from kit import Canvas, SS, rgb
W, H = 230, 252; c = Canvas(W, H, seed=3); R = np.random.default_rng(4); Q = 2; F4 = np.float32
unit = lambda v: (np.array(v, F4)/np.linalg.norm(v)).astype(F4); LGT = unit([-.66, .58, .62])
CX, CY, S = 106, 78, 42.                                   # dunya baslangicinin tuvaldeki yeri, bir birim kac tuval birimi
nw, nh = W*SS//Q, H*SS//Q; ln = lambda q: np.sqrt((q*q).sum(1))
# ---- uzaklik fonksiyonlari ----
def ell(p, ce, r):
    q = p-np.array(ce, F4); r = np.array(r, F4); a = ln(q/r); return a*(a-1)/np.maximum(ln(q/r**2), 1e-6)
def cap(p, a, b, ra, rb):
    a, b = np.array(a, F4), np.array(b, F4); d = b-a; t = np.clip((p-a)@d/(d@d), 0, 1); return ln(p-a-t[:, None]*d)-(ra+(rb-ra)*t)
def su(a, b, k): h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def sd(a, b, k): return -su(-a, b, k)                      # a eksi b
def rot(yaw, pitch=0, roll=0):
    y, x, z = np.radians([yaw, pitch, roll]); cy, sy, cx, sx, cz, sz = np.cos(y), np.sin(y), np.cos(x), np.sin(x), np.cos(z), np.sin(z)
    return (np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])@np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])@np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])).astype(F4)
G = 96; vol = lambda s: (lambda n: (n-n.mean())/n.std())(gaussian_filter(R.random((G, G, G)), s, mode="wrap")).astype(F4)
V1, V2 = vol(1.), vol(2.6)
def tex(v, p, k, o=0): return map_coordinates(v, [(p[:, i]*k[i]+o) % G for i in range(3)], order=1, mode="grid-wrap")
stp = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
gs = lambda x, y, cx, cy, rx, ry: np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)

RH, CH = rot(-27, 4, 0), np.array([0, 0, 0], F4)              # bas: hafif sola doner
EY = (.30, -.02, .60)
def head(q):
    x = abs(q[:, 0]); m = np.stack([x, q[:, 1], q[:, 2]], 1)
    d = ell(q, (0, .42, -.16), (.78, .70, .96)); d = su(d, ell(q, (0, .36, .22), (.69, .56, .67)), .25)
    d = su(d, ell(q, (0, -.42, .16), (.66, .74, .66)), .30)
    d = su(d, ell(m, (.44, -.66, .16), (.36, .40, .42)), .22)           # gerdan yanlari
    d = su(d, ell(q, (0, -.93, .56), (.27, .20, .24)), .20)              # cene
    d = su(d, ell(q, (0, -1.13, .22), (.56, .26, .46)), .20)            # gidi
    d = su(d, ell(m, (.40, -.33, .54), (.23, .19, .22)), .16)           # yanak
    d = su(d, cap(m, (.10, .135, .83), (.48, .22, .60), .10, .09), .12)   # kas kemigi
    d = sd(d, ell(m, (EY[0]+.02, -.02, .92), (.20, .13, .19)), .14)      # goz cukuru
    d = su(d, cap(q, (0, .12, .80), (0, -.32, 1.07), .075, .125), .13)   # burun
    d = su(d, ell(q, (0, -.36, 1.05), (.135, .115, .13)), .06); d = su(d, ell(m, (.125, -.39, .93), (.085, .085, .11)), .05)
    d = sd(d, ell(m, (.065, -.475, .99), (.042, .035, .06)), .03)
    d = su(d, ell(q, (0, -.585, .74), (.30, .12, .16)), .12)             # agiz yastigi
    d = su(d, ell(m, (.07, -.622, .875), (.15, .034, .05)), .05); d = su(d, ell(q, (0, -.722, .845), (.16, .045, .055)), .07)
    d = sd(d, cap(m, (0, -.668, .95), (.26, -.72, .76), .010, .010), .04)
    d = sd(d, cap(m, (.21, -.40, .92), (.33, -.72, .74), .028, .022), .10)      # burun-agiz cizgisi
    d = sd(d, cap(m, (.27, -.71, .76), (.32, -.90, .66), .02, .015), .08)
    d = sd(d, cap(m, (.045, .22, .90), (.05, .36, .86), .012, .008), .05)       # kas arasi
    for y0, a0 in ((.44, .009), (.57, .008), (.69, .005)): d = d+a0*np.exp(-((q[:, 1]-y0+.05*x-.015*np.sin(7*q[:, 0]+y0*9))/.017)**2)*stp(.50, .25, x)*(q[:, 2] > 0)
    e = m-np.array(EY, F4); dx, dy = e[:, 0], e[:, 1]
    lid = np.maximum(ln(e)-.225, -(abs(dy+.010-.05*dx/.2)-.060*(1-(dx/.205)**2))*.8); d = su(d, lid, .035)
    d = sd(d, cap(m, (.13, -.17, .80), (.42, -.20, .66), .012, .010), .06)     # goz torbasi
    # kulak
    k = q.copy(); k[:, 0] = x; o = ell(k, (.80, -.08, -.10), (.10, .30, .19)); o = sd(o, ell(k, (.90, -.05, -.06), (.07, .19, .10)), .05); d = su(d, o, .05)
    return d
eye = lambda q: ln(np.stack([abs(q[:, 0]), q[:, 1], q[:, 2]], 1)-np.array(EY, F4))-.195
def hair(q):
    x = abs(q[:, 0]); d = ell(q, (0, .30, -.24), (.865, .77, 1.01))+.030*tex(V1, q, (18, 5, 18))
    line = np.maximum(q[:, 2]+.3*(q[:, 0] < 0)-(.34-.22*stp(.1, .9, q[:, 1])), q[:, 1]-(.86-.62*(q[:, 2]+.3)))         # tepe acik, yanlar dolu
    return np.maximum(np.maximum(d, line*.7+.05*tex(V1, q, (20, 7, 9))), -.42-q[:, 1])

RB, CB = rot(-38), np.array([.25, 0, -.35], F4)             # govde daha cok sola
vee = lambda y: np.interp(y, [-4.1, -3.4, -1.6, -1.1], [.05, .32, .60, .50])
def torso(q):
    d = ell(q, (0, -3.7, -.1), (1.95, 2.0, 1.35)); d = su(d, ell(q, (0, -2.25, -.32), (2.05, .82, .85)), .5); d = su(d, ell(q, (0, -5.0, .25), (1.95, 1.9, 1.62)), .7)
    d = su(d, cap(q, (0, -1.2, -.42), (0, -1.9, -.4), .52, .85), .4); return d
def arms(q):
    n = .050*tex(V2, q, (4, 12, 4))
    a = su(cap(q, (1.66, -2.50, -.33), (2.30, -4.55, .10), .62, .60), np.maximum(cap(q, (2.30, -4.55, .10), (1.42, -4.12, 2.12), .60, .43), (q-E0)@AD), .18)
    b = cap(q, (-1.66, -2.5, -.33), (-2.35, -5.2, .0), .66, .60); f = np.zeros(len(q), F4)
    for a0, b0, r in (((2.9, -3.7, .2), (1.9, -4.1, .75), .07), ((3.0, -4.4, .3), (1.8, -4.3, .95), .07), ((2.5, -3.0, .2), (1.4, -2.9, .5), .08), ((1.9, -3.6, 1.3), (1.9, -4.7, 1.6), .06), ((1.6, -3.7, 1.8), (1.75, -4.6, 2.0), .05), ((-2.3, -3.0, .5), (-1.6, -2.6, .7), .06), ((-2.6, -4, .5), (-1.9, -3.6, .9), .05)):
        e = cap(q, a0, b0, 0, 0); f += .055*np.exp(-(e/(r*2.2))**2)-.035*np.exp(-((e-r*3.6)/(r*2.4))**2)
    return su(a, b, .1)+n+f
def cloth(q):
    x, y = q[:, 0], q[:, 1]; t = torso(q); v = vee(y); s = abs(x)-v; fr = stp(-.2, .3, q[:, 2])
    lw = np.interp(y, [-4.1, -2.55, -2.35, -1.3], [.02, .74, .50, .40]); lap = stp(0, .05, s)*stp(0, .11, lw-s)*fr
    fold = (.040*tex(V2, q, (13, 3.5, 13), 11)+.03*tex(V2, q, (5, 5, 5), 50))*(1-.8*lap)
    jac = su(t-.14, arms(q), .28)-.10*lap+fold+.22*stp(0, .11, -s)*stp(-.45, -.15, q[:, 2])
    sh = t-.03+.028*tex(V2, q, (12, 3, 8), 40)-.030*stp(.11, .08, abs(x))
    return np.maximum(jac, y+1.36-.22*q[:, 2]), sh
def collar(q):
    x = abs(q[:, 0]); k = np.stack([x, q[:, 1], q[:, 2]], 1); rr = np.sqrt((q[:, 0]/1.0)**2+(q[:, 2]+.32)**2)
    a = np.maximum(abs(rr-.62-.10*(-1.2-q[:, 1]))-.04, abs(q[:, 1]+1.33+.22*(q[:, 2]))-.24)
    u = (k-np.array([.30, -1.72, .50], F4))@rot(18, -34, 24); b = np.maximum(np.maximum(abs(u[:, 0])-.24, abs(u[:, 1])-.24), abs(u[:, 2]+.25*u[:, 0]**2)-.035)-.02
    return np.minimum(a, np.maximum(b, -(x-.02)))
neck = lambda q: cap(q, (-.14, .0, -.12), (-.02, -1.6, -.36), .50, .60)

# ---- el ve pipo: govde duzleminde ----
HC = np.array([.72, -3.50, 2.42], F4); RHN = rot(-8, 0, 14); AD = unit([-.88, .43, 2.02]); E0 = np.array([1.50, -4.16, 1.94], F4); WR = (E0-HC)@RHN
def hand(q0):
    q = (q0-HC)@RHN; d = ell(q, (.18, -.16, -.10), (.40, .34, .24)); d = su(d, cap(q, (.35, -.25, -.12), WR, .25, .27), .18)
    for i, (y, l) in enumerate(((.13, .42), (-.05, .46), (-.225, .43), (-.38, .36))):          # dort parmak pipoya sarilir
        a, b, e = (.10, y, .06), (-.24, y+.03, .20), (-l, y+.02, -.02)
        g = su(cap(q, a, b, .118, .102), cap(q, b, e, .102, .085), .05); d = su(d, g, .035)
    th = su(cap(q, (.30, .05, .06), (.12, .34, .20), .145, .115), cap(q, (.12, .34, .20), (-.16, .42, .16), .115, .088), .05); return su(d, th, .06)
def pipe(q0):
    q = (q0-HC)@RHN; b = cap(q, (-.13, .04, -.04), (-.13, .64, -.04), .15, .205); b = np.maximum(b, q[:, 1]-.68); b = sd(b, cap(q, (-.13, .5, -.04), (-.13, 1., -.04), .13, .13), .03)
    st = su(cap(q, (-.13, .02, -.04), (-.62, .10, -.02), .10, .075), cap(q, (-.62, .10, -.02), (-1.35, .42, .02), .068, .045), .06); return b, st
def but(q): return np.minimum.reduce([ell(q, (0, y, z), (.06, .06, .11)) for y, z in BT])
BT = []
for y in (-2.05, -2.65, -3.25):
    zz = np.linspace(0, 3, 600); BT.append((y, float(zz[np.argmin(abs(torso(np.stack([zz*0, zz*0+y, zz], 1).astype(F4))-.07))])))

def parts(p):
    """(manset 5 ile) 0 ten, 1 goz, 2 sac, 3 ceket, 4 gomlek, 5 yaka, 6 el, 7 pipo, 8 sap, 9 dugme"""
    n = len(p); D = np.full((10, n), 9., F4); q = (p-CH)@RH; b = ln(q)-1.75; D[0] = np.maximum(b, .1); k = b < .15
    if k.any(): D[0, k] = head(q[k]); D[1, k] = eye(q[k]); D[2, k] = hair(q[k])
    q = (p-CB)@RB; k = p[:, 1] < .3; D[0, k] = np.minimum(D[0, k], neck(q[k])); k = p[:, 1] < -.7
    D[3] = np.maximum(-1-p[:, 1]+0*b, .1); D[3] = np.where(k, 9, np.maximum((p[:, 1]+.85), .1))
    if k.any():
        g = q[k]; D[3, k], D[4, k] = cloth(g); D[5, k] = collar(g); D[9, k] = but(g)
    b = ln(q-HC)-1.7; D[6] = np.maximum(b, .1); k = b < .15
    if k.any(): D[6, k] = hand(q[k]); D[7, k], D[8, k] = pipe(q[k]); D[5, k] = np.minimum(D[5, k], np.maximum(np.maximum(cap(q[k], E0-AD*.5, E0+AD*.6, .40, .37), (q[k]-E0)@AD-.17), -cap(q[k], E0, E0+AD, .33, .33)))
    return D
scene = lambda p: parts(p).min(0)
# ---- isin yurutme (dik izdusum) ----
gx, gy = np.meshgrid(((np.arange(nw)+.5)*Q/SS-CX)/S, (CY-(np.arange(nh)+.5)*Q/SS)/S)
O = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, 3.6)], 1).astype(F4); DR = np.array([0, 0, -1], F4)
def march(o, d, t0, t1, n, soft=None):
    t = np.full(len(o), t0, F4); live = np.arange(len(o)); hit = np.zeros(len(o), bool); res = np.ones(len(o), F4)
    for i in range(n):
        h = scene(o[live]+d*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(.5+soft*h/np.maximum(t[live], .05), 0, 1))
        e = h < (-.03 if soft else .002); hit[live[e]] = True; t[live] += np.maximum(h*.75, .02 if soft else 0); live = live[~e & (t[live] < t1)]
        if not len(live): break
    return t, hit, res
t, hit, _ = march(O, DR, 0, 6.5, 100); hit |= t < 6.2; I = np.flatnonzero(hit); P = O[I]+DR*t[I, None]; ID = parts(P).argmin(0); E3 = np.eye(3, dtype=F4)
nr = np.stack([scene(P+E3[i]*.006)-scene(P-E3[i]*.006) for i in range(3)], -1); nr /= np.linalg.norm(nr, axis=1, keepdims=True)+1e-9
lin = lambda h: rgb(h)**2.2
def mix(a, b, t): return a*(1-t[:, None])+b*t[:, None]
col = np.zeros_like(P, float); spec = np.zeros(len(P)); sharp = np.full(len(P), 20.)
flat = {3: "#41434c", 4: "#d9d2c0", 5: "#e6dfcd", 7: "#5a2a14", 8: "#1c1512", 9: "#cfc6b0", 2: "#a8a298"}
for k, h in flat.items(): col[ID == k] = lin(h)
spec[ID == 7] = .35; spec[ID == 8] = .4; spec[ID == 9] = .2
q = (P-CH)@RH; x, y, z = q.T; ax = abs(x); s = (ID == 0); sk = lin("#c9a184")*np.ones((len(P), 3))
red = lin("#b8583f"); sk = mix(sk, red, np.clip(.42*gs(ax, y, .42, -.34, .22, .2)+.50*gs(x, y, 0, -.38, .15, .13)+.25*gs(ax, y, .82, -.05, .12, .3), 0, 1))
sk = mix(sk, lin("#e3bd98"), .55*stp(.35, .8, y)); sk = mix(sk, lin("#94766a"), .42*stp(-.45, -.75, y)*(1-gs(x, y, 0, -.67, .26, .08))*stp(-1.35, -1.1, y))
sk = mix(sk, lin("#a65a4c"), .55*(z > .5)*stp(1.1, .8, np.sqrt((x/.25)**2+((y+.675)/.075)**2)))
sk = mix(sk, lin("#8a5a48"), .5*gs(ax, y, .30, -.03, .25, .13)*(z > .4))
br = stp(1.15, .75, np.sqrt(((ax-.31)/.27)**2+((y-.185-.26*(ax-.25))/.066)**2+0*x)+.22*tex(V1, q, (10, 34, 5)))*(z > .4); sk = mix(sk, lin("#6e655c"), br*.9)
lc = (z > .4)*np.exp(-((y-.048-.25*(ax-.30)+2.*(ax-.30)**2)/.018)**2)*(abs(ax-.30) < .19); sk = mix(sk, lin("#3a2018"), .8*lc)
sk = mix(sk, lin("#4a2018"), .65*(z > .6)*np.exp(-((y+.668+.10*ax)/.013)**2)*(ax < .24))
nr[ID == 0] = (lambda n: n/np.linalg.norm(n, axis=1, keepdims=True))((nr+.045*np.stack([tex(V1, q, (22, 22, 22), o) for o in (0, 31, 63)], 1))[ID == 0]) ; sk *= (1+.05*tex(V2, q, (14, 14, 14)))[:, None]; col[s] = sk[s]; spec[s] = .10
s = ID == 6; hq = ((P-CB)@RB-HC)@RHN; col[s] = mix(lin("#cf9a76")*np.ones((len(P), 3)), red, .22+.12*np.clip(tex(V2, hq, (12, 12, 12)), -1, 1))[s]; spec[s] = .08
s = ID == 2; hn = np.stack([tex(V1, q, (22, 6, 24), o) for o in (0, 31, 63)], 1)*.42; hn = nr+hn; hn /= np.linalg.norm(hn, axis=1, keepdims=True); nr[s] = hn[s]; col[s] = mix(lin("#8d877e")*np.ones((len(P), 3)), lin("#e4ded2"), np.clip(.45+.28*tex(V1, q, (22, 6, 24)), 0, 1))[s]
s = ID == 1; ce = np.stack([np.sign(x)*EY[0], x*0+EY[1], x*0+EY[2]], 1); g = q-ce; g /= np.linalg.norm(g, axis=1, keepdims=True)
gz = np.array([.04, .02, 1])@RH; gz = gz*np.array([.72, 1, 1]); gz /= np.linalg.norm(gz); a = np.arccos(np.clip(g@gz, -1, 1))
ec = mix(lin("#c9bfae")*np.ones((len(P), 3)), lin("#4a4636"), stp(.50, .44, a)); ec = mix(ec, lin("#0c0a0a"), np.maximum(stp(.24, .19, a), .8*np.exp(-((a-.47)/.05)**2))); col[s] = ec[s]; spec[s] = .5; sharp[s] = 60
qb = (P-CB)@RB; s = ID == 3; col[s] *= (1+.05*tex(V1, qb, (30, 30, 30))+.13*tex(V2, qb, (13, 3.5, 13), 11)+.10*tex(V2, qb, (4, 10, 4), 60))[s, None]
# ---- isik ----
nl = nr@LGT; j = np.flatnonzero(nl > 0); sh = np.zeros(len(P)); _, _, r = march((P+nr*.03)[j], LGT, .03, 3.6, 46, soft=6.); sh[j] = np.clip((r-.08)/.7, 0, 1)
ao = np.ones(len(P))
for h, w in ((.06, 3.2), (.16, 1.4), (.4, .6)): ao -= w*np.clip(h-scene((P+nr*h).astype(F4)), 0, 1)
ao = np.clip(ao, .12, 1); hv = unit(LGT-DR); dif = np.clip(nl, 0, 1)*sh; skn = np.isin(ID, (0, 6))
wrap = np.clip((nl+.35)/1.35, 0, 1)*(.4+.6*sh)*skn; amb = (.16+.10*np.clip(nr[:, 1], 0, 1)+.13*np.clip(nr[:, 0], 0, 1))*ao
out = col*(dif[:, None]*np.array([1.5, 1.40, 1.22])+wrap[:, None]*np.array([.34, .20, .14])+amb[:, None]*np.array([.92, .98, 1.1]))+(spec*np.clip(nr@hv, 0, 1)**sharp*sh)[:, None]
out = 1-np.exp(-out*1.25); s = ID == 1
# ---- zemin: duz, sessiz, hafif ton gecisli ----
bg = c.ramp(np.clip((c.X/W)*.75+(c.Y/H)*.35, 0, 1), [(0, "#9aa39c"), (.5, "#7d8480"), (1, "#565a5a")])*(1+.05*(c.noise(9, 7)-.5)+.05*(c.noise(1, 1.6)-.5))[..., None]
c.px = np.clip(bg, 0, 1)
buf = np.zeros((nw*nh, 3)); buf[I] = np.clip(out, 0, 1)**(1/2.2); al = np.zeros(nw*nh); al[I] = 1
up = lambda a: np.asarray(Image.fromarray((np.clip(a, 0, 1)*255).round().astype(np.uint8)).resize((c.W, c.H), Image.BICUBIC), float)/255
A = up(al.reshape(nh, nw)); B = up(buf.reshape(nh, nw, 3)); c.px = c.px*(1-A[..., None])+B
# goz isiklari
c.save("father", 160)
