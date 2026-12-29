"""The Basket of Bread (1926) uzerine: beyaz, kirisik ortu ustunde hasir sepette ekmek dilimleri, bir dilim ayri; karanlik fon, isik soldan."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
from kit import Canvas, SS, rgb
W, H = 256, 240; c = Canvas(W, H, seed=5); R = np.random.default_rng(21); Q = 2; F4 = np.float32
nw, nh = W*SS//Q, H*SS//Q; unit = lambda v: (np.array(v, F4)/np.linalg.norm(v)).astype(F4); LGT = unit([-.74, -.42, .62])
stp = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1)); ln = lambda q: np.sqrt((q*q).sum(1))
def su(a, b, k): h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
G = 96; vol = lambda s: (lambda n: (n-n.mean())/n.std())(gaussian_filter(R.random((G, G, G)), s, mode="wrap")).astype(F4)
V1, V2 = vol(1.), vol(2.6)
def tex(v, p, k, o=0): return map_coordinates(v, [(p[:, i]*k[i]+o) % G for i in range(3)], order=1, mode="grid-wrap")
def rotm(ax, deg):
    a = np.radians(deg); u = unit(ax); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); return (np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K).astype(F4)
# ---- masa ve ortu: x saga, y uzaga, z yukari ----
ED, TH = -1.72, -.10; ca, sa = np.cos(TH), np.sin(TH)
def tab(p): return p[:, 0]*ca-p[:, 1]*sa, p[:, 0]*sa+p[:, 1]*ca
def box(x, y, z, r): qx, qy, qz = abs(x)-7+r, abs(y-ED-2.2)-2.2+r, abs(z+1.5)-1.5+r; return np.sqrt(np.maximum(qx, 0)**2+np.maximum(qy, 0)**2+np.maximum(qz, 0)**2)-r+np.minimum(np.maximum(np.maximum(qx, qy), qz), 0)
def table(p): x, y = tab(p); return box(x, y, p[:, 2], .03)
FOLD = [((-2.3, -.9), (-.7, -1.25), .10, .13), ((-2.1, .3), (-1.0, .1), .09, .11), ((-1.5, -1.7), (-.5, -1.05), .08, .10), ((.1, -1.7), (.35, -1.0), .08, .10), ((1.0, -1.72), (.75, -.85), .10, .13), ((1.2, -.5), (2.3, -1.1), .09, .12), ((1.05, .3), (2.5, .15), .09, .10), ((.6, 1.0), (1.6, 2.0), .09, .10), ((-.7, 1.0), (-1.7, 1.7), .10, .12), ((-1.9, -1.3), (-1.0, -.75), .06, .07), ((1.5, -1.7), (1.4, -.7), .07, .08), ((-.35, -1.72), (-.15, -1.1), .06, .08)]
def cloth(p):
    x, y = tab(p); z = p[:, 2]; d = box(x, y, z, .10)-.075; w = x+.10*np.sin(3*z+x); f = np.zeros_like(x)
    for (ax, ay), (bx, by), wd, hh in FOLD:
        ex, ey = bx-ax, by-ay; L2 = ex*ex+ey*ey; t = ((x-ax)*ex+(y-ay)*ey)/L2; s = ((x-ax)*-ey+(y-ay)*ex)/np.sqrt(L2)+.05*np.sin(5*t+ax*9); k = stp(-.35, .15, t)*stp(1.12, .7, t)
        f += hh*k*np.where(s > 0, np.exp(-(s/wd)**2), np.exp(-(s/(wd*2.1))**2))
    top = stp(-.10, .02, z)*stp(0, .25, y-ED); hang = stp(.05, -.30, z)                      # on yuzde dokum
    f = f*top+hang*(0.05*np.sin(5.2*w+.8*np.sin(2.3*w+1))+.03*np.sin(11*w+2)+.10)*stp(0, .6, -z)
    f += (.007)*np.exp(-(abs((y-.18*x)-(-1.12))/.018)**2)*top+(.007)*np.exp(-(abs(x+.25*y+1.42)/.018)**2)+(.007)*np.exp(-(abs(x+.25*y-1.55)/.018)**2)      # utu izleri
    f += .010*tex(V2, p, (12, 12, 12))
    ed = np.maximum(np.maximum(-(x+.22*y+2.45+.04*np.sin(4*y)), x+.16*y-2.35+.05*np.sin(3*y+z)), np.maximum(-z-1.02-.10*np.sin(1.7*x+.4), y-1.95+.3*x))
    return np.maximum(d-f, ed*.8)
# ---- sepet: dik cubuklar, ince yatay sazlar ----
B0 = np.array([-.10, .02, .085], F4); ROWS, ST = 11, 60; A, Bb = np.array([.72, .03], F4), np.array([1.04, .50], F4); LEN = float(np.hypot(*(Bb-A))); T = (Bb-A)/LEN; NR = np.array([T[1], -T[0]]); RW = LEN/ROWS
def basket(p):
    x, y, z = p[:, 0], p[:, 1]*1.12, p[:, 2]; rho = np.hypot(x, y); th = np.arctan2(y, x); a, b = rho-A[0], z-A[1]; s = a*T[0]+b*T[1]; q = a*NR[0]+b*NR[1]-.05*np.sin(np.pi*np.clip(s/LEN, 0, 1))
    row = np.clip(np.floor(s/RW), 0, ROWS-1); d = np.full_like(q, 9)
    for k in (0, 1):
        r = np.clip(row+k*np.sign(s/RW-row-.5), 0, ROWS-1); w = .017*np.cos(ST/2*th+np.pi*r); d = np.minimum(d, np.hypot(q-w, (s-(r+.5)*RW)*.95)-.0215)
    t = (th*ST/2/np.pi+.5) % 1-.5; e = np.maximum(np.maximum(-s, s-LEN), 0); d = np.minimum(d, np.sqrt(q*q+(t*2*np.pi/ST*rho)**2+e*e)-.016)
    for j in range(2): a = 26*th+j*np.pi; d = np.minimum(d, np.hypot(rho-1.055-.022*np.cos(a), z-.515-.020*np.sin(a))-.030)
    return np.minimum(d, np.maximum(rho-.72, abs(z-.03)-.02))
# ---- dilimler: merkez, donme, yaricaplar, kalinlik, tohum ----
def frame(n, up): n = unit(n); u = unit(np.cross(up, n)); return np.stack([u, np.cross(n, u), n], 1).astype(F4)      # sutunlar: en, boy, kalinlik
SL = [((.30, .36, .66), frame((-.30, -.80, .38), (.18, 0, 1)), .62, .47, .085, 1), ((-.36, .16, .60), frame((-.42, -.70, .62), (-.30, .1, 1)), .55, .43, .085, 2), ((.24, -.24, .45), frame((-.10, -.52, .90), (.55, .5, .8)), .58, .42, .08, 3),
      ((1.12, -1.20, .19), frame((-.10, -.10, 1), (.25, -1, 0)), .52, .40, .085, 4)]
def slc(p, i):
    ce, M, ru, rv, h, sd = SL[i]; q = (p-np.array(ce, F4))@M; u, v, w = q.T; w = w+.05*u*u*(1 if i != 1 else -1); a = np.arctan2(v, u)
    top = np.where(v > 0, 1., .86); k = (abs(u/ru)**2.6+abs(v/(rv*top))**2.6+1e-9)**(1/2.6); d = (k-1)*rv*.85+.012*np.sin(3*a+sd)+.004*np.sin(8*a+2*sd)
    if i == 3:                                             # isirilmis kose
        for bu, bv, br in ((.44, .30, .15), (.27, .40, .12), (.52, .10, .12)): d = np.maximum(d, br-np.hypot(u-bu, v-bv))
    r = .03; e = abs(w)-h+r; g = d+r; return np.minimum(np.maximum(g, e), 0)+np.hypot(np.maximum(g, 0), np.maximum(e, 0))-r, d, u, v, w
def bread(p): return np.min([slc(p, i)[0] for i in range(4)], 0)+.003*tex(V1, p, (24, 24, 24))
def scene(p, ids=False):
    D = np.full((4, len(p)), 9., F4); b = ln(p-np.array([-.1, 0, .4], F4))-1.35; D[0] = np.maximum(b, .06); k = b < .1; D[0, k] = basket(p[k]-B0)
    b = np.minimum(b, ln(p-np.array([1.12, -1.22, .15], F4))-.75); D[1] = np.maximum(b, .06); k = b < .1; D[1, k] = bread(p[k])
    D[2] = np.where(p[:, 2] > .6, np.minimum(p[:, 2]-.4, 9), 9); k = p[:, 2] <= .6; D[2, k] = cloth(p[k]); D[3] = table(p); return D.argmin(0) if ids else D.min(0)
eye, aim = np.array([.9, -7.4, 3.0], F4), np.array([.10, -.35, .20], F4); fw = unit(aim-eye); rt = unit(np.cross(fw, [0, 0, 1])); up = np.cross(rt, fw); F = .240
gx, gy = np.meshgrid((np.arange(nw)+.5)/nw*2-1, 1-(np.arange(nh)+.5)/nh*2); D = fw+(gx.ravel()[:, None]*rt+gy.ravel()[:, None]*up*H/W)*F; D = (D/np.linalg.norm(D, axis=1, keepdims=True)).astype(F4)
def march(o, d, t0, t1, n, soft=None):
    t = np.full(len(d), t0, F4); live = np.arange(len(d)); hit = np.zeros(len(d), bool); res = np.ones(len(d), F4)
    for i in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(.5+soft*h/t[live], 0, 1))
        e = h < (-.02 if soft else .0015); hit[live[e]] = True; t[live] += np.maximum(h*.68, .012 if soft else 0); live = live[~e & (t[live] < t1)]
        if not len(live): break
    return t, hit, res
t, hit, _ = march(np.broadcast_to(eye, D.shape), D, 5., 14, 130); I = np.flatnonzero(hit); P = eye+D[I]*t[I, None]; ID = scene(P, True); E3 = np.eye(3, dtype=F4)
nrm = np.stack([scene(P+E3[i]*.004)-scene(P-E3[i]*.004) for i in range(3)], -1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)+1e-9
lin = lambda h: rgb(h)**2.2
def ramp(v, st): k = [a for a, _ in st]; q = np.array([lin(b) for _, b in st]); return np.stack([np.interp(v, k, q[:, i]) for i in range(3)], -1)
col = np.zeros_like(P); spec = np.zeros(len(P))
def rough(s, k, amt, v=V1): global nrm; n = nrm[s]+amt*np.stack([tex(v, P[s], k, o) for o in (0, 31, 63)], 1); nrm[s] = n/np.linalg.norm(n, axis=1, keepdims=True)
s = ID == 0; p = P[s]-B0; th = np.arctan2(p[:, 1], p[:, 0]); col[s] = ramp(.5+.15*tex(V1, np.stack([th*9, p[:, 2]*70, p[:, 0]*0], -1), (1, 1, 1))+.16*tex(V2, p, (20, 20, 50)), [(0, "#5e3a18"), (.35, "#93622c"), (.65, "#b98a48"), (1, "#dcb878")]); spec[s] = .12
s = ID == 2; rough(s, (34, 34, 34), .05); col[s] = lin("#ece6d8")*(1+.03*tex(V1, P[s], (40, 40, 40)))[:, None]
s = ID == 3; x, y = tab(P[s]); g = tex(V1, np.stack([x*2.6, (y+P[s, 2]*.8)*60, y*0], -1), (1, 1, 1)); col[s] = ramp(.5+.17*g, [(0, "#1e110a"), (.5, "#4a2c18"), (1, "#7a5030")]); spec[s] = .08
s = np.flatnonzero(ID == 1); q = np.stack([slc(P[s], i)[0] for i in range(4)]); w = q.argmin(0)
M = 1000; im = Image.new("F", (M, M), 0); dr = ImageDraw.Draw(im)
for n, r0, r1 in ((1500, 3, 7), (420, 7, 14), (70, 14, 24)):
    for _ in range(n):
        r = R.uniform(r0, r1); X, Y = R.uniform(0, M, 2); e = R.uniform(.5, 1)*r; dr.ellipse([X-r, Y-e, X+r, Y+e], fill=-r**.75)
hol = gaussian_filter(np.asarray(im, float), 1.8); hm = hol*1.4+gaussian_filter(R.standard_normal((M, M)), 3)*9+gaussian_filter(R.standard_normal((M, M)), 24)*130; hy, hx = np.gradient(hm); pit = np.ones(len(P))
for i in range(4):
    k = s[w == i]; _, d, u, v, ww = slc(P[k], i); Mx = SL[i][1]; at = lambda a: map_coordinates(a, [((v+.75)/1.5*M+i*140) % M, ((u+.75)/1.5*M+i*230) % M], order=1, mode="wrap")
    face = abs(nrm[k]@Mx[:, 2]) > .72; n = nrm[k]-(at(hx)[:, None]*Mx[:, 0]+at(hy)[:, None]*Mx[:, 1])*.55*face[:, None]; nrm[k] = n/np.linalg.norm(n, axis=1, keepdims=True)
    deep = np.clip(-at(hol)/8, 0, 1)*face; pit[k] = 1-.55*deep; ed = stp(-.055, -.020, d+.008*tex(V1, P[k], (30, 30, 30)))[:, None]*face[:, None]; near = stp(-.17, -.04, d)[:, None]
    crumb = (lin("#dcbf90")*(1-near*.55)+lin("#b98548")*near*.55)*(1-.35*deep[:, None]*np.array([.4, .9, 1.4])); cr = ramp(.5+.13*tex(V2, P[k], (18, 18, 18))+.08*tex(V1, P[k], (50, 50, 50)), [(0, "#3c1a0a"), (.35, "#6e3514"), (.65, "#9a5a24"), (1, "#c98e48")])
    bite = 0
    if i == 3: bite = (np.min([np.hypot(u-a, v-b)-r for a, b, r in ((.44, .30, .15), (.27, .40, .12), (.52, .10, .12))], 0) < .03)[:, None]
    fm = np.maximum(face[:, None]*1., bite*1.); ed = ed*(1-bite*1.); col[k] = np.where(fm > 0, crumb*(1-ed)+cr*ed, cr); spec[k] = .06*(1-fm[:, 0])
nl = nrm@LGT; j = np.flatnonzero(nl > 0); sh = np.zeros(len(P), F4); _, _, r = march((P+nrm*.015)[j].astype(F4), np.broadcast_to(LGT, (len(j), 3)), .02, 3, 60, soft=8.); sh[j] = np.clip((r-.05)/.75, 0, 1)**1.4
ao = np.ones(len(P))
for h, wt in ((.05, 4), (.14, 2), (.34, .9)): ao -= wt*np.clip(h-scene((P+nrm*h).astype(F4)), 0, 1)
ao = np.clip(ao, .08, 1); hv = LGT-D[I]; hv /= np.linalg.norm(hv, axis=1, keepdims=True); dif = np.clip(nl, 0, 1)*sh
fall = np.clip(1.15-np.hypot(P[:, 0]+.35, P[:, 1]*.55+.3)*.20, 0, 1)**1.5*np.clip(1.06+P[:, 2]*.62, 0, 1)**1.1
amb = (.05+.05*np.clip(nrm[:, 2], 0, 1)+.05*np.clip(-nrm[:, 1], 0, 1))*ao
out = col*((dif*pit)[:, None]*np.array([1., .93, .80])*1.75+(amb*pit)[:, None]*np.array([.90, .92, 1.0])*1.2)+(spec*np.clip((nrm*hv).sum(1), 0, 1)**24*sh)[:, None]
out = 1-np.exp(-out*fall[:, None]*1.4); buf = np.zeros((nw*nh, 3)); buf[I] = out; buf = np.maximum(np.clip(buf, 0, 1)**(1/2.2), rgb("#0c0908")).reshape(nh, nw, 3)
c.px = np.asarray(Image.fromarray((buf*255).round().astype(np.uint8)).resize((c.W, c.H), Image.BICUBIC), float)/255
c.save("basket26")
