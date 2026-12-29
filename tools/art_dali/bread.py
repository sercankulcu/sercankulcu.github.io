"""The Basket of Bread (1945) uzerine: karanlikta, masanin tam kenarinda hasir sepet ve bir ekmek ucu; bakis yeri ve yerlesim bizim."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
from kit import Canvas, SS, rgb
W, H = 288, 224
c = Canvas(W, H, seed=5); R = np.random.default_rng(12)
Q = 1.5                                                   # kac tuval noktasina bir isin
nw, nh = int(W*SS/Q), int(H*SS/Q)
unit = lambda v: np.array(v, np.float32)/np.linalg.norm(v).astype(np.float32)
dot = lambda a, b: a@b
LGT = unit([.70, -.52, .60])                              # tek isik: sagdan, biraz onden

# ---- sahne: x saga, y uzaga, z yukari; sepet agzinin yaricapi 1 ----
A, B = np.array([.70, .05], np.float32), np.array([1.02, .47], np.float32); LEN = float(np.hypot(*(B-A))); T = (B-A)/LEN; NR = np.array([T[1], -T[0]])
ROWS, ST = 8, 44; RH = LEN/ROWS
def rope(rho, z, th, r0, z0, off, rad, k):
    d = 9.
    for j in range(3):
        a = k*th+j*2*np.pi/3; d = np.minimum(d, np.hypot(rho-r0-off*np.cos(a), z-z0-off*.8*np.sin(a))-rad)
    return d
def basket(p):
    x, y, z = p[:, 0], p[:, 1], p[:, 2]; rho = np.hypot(x, y); th = np.arctan2(y, x)
    a, b = rho-A[0], z-A[1]; s = a*T[0]+b*T[1]; q = a*NR[0]+b*NR[1]-.045*np.sin(np.pi*np.clip(s/LEN, 0, 1))
    row = np.clip(np.floor(s/RH), 0, ROWS-1); d = np.full_like(q, 9)
    for k in (0, 1):                                       # sepet orgusu: serit bir cubugun onunden, bir arkasindan gecer
        r = np.clip(row+(k*np.sign(s/RH-row-.5)), 0, ROWS-1); w = .023*np.cos(ST/2*th+np.pi*r)
        d = np.minimum(d, np.hypot(q-w, (s-(r+.5)*RH)*.92)-.030)
    t = (th*ST/2/np.pi+.5) % 1-.5; e = np.maximum(np.maximum(-s, s-LEN), 0)
    d = np.minimum(d, np.sqrt(q*q+(t*2*np.pi/ST*rho)**2+e*e)-.020)
    d = np.minimum(d, rope(rho, z, th, 1.03, .495, .028, .030, 34)); d = np.minimum(d, rope(rho, z, th, .70, .045, .018, .030, 26))
    return np.minimum(d, np.maximum(rho-.70, abs(z-.05)-.02))
N = unit([.84, -.44, .24]); U = unit(np.cross([0, 0, 1], N)); V = np.cross(N, U); C0 = np.array([.30, -.12, .57], np.float32)
def loaf(p):
    """Butun ekmek: kesik yuz N yonune bakar; u, v kesik yuzdeki yerler, w ekmegin icine dogru."""
    q = p-C0; w = -dot(q, N); u, v = dot(q, U), dot(q, V)
    wob = .020*np.sin(5*u+2.2*w+1)+.016*np.sin(7*w-3*v)+.012*np.sin(9*u+5*v+4*w)
    ru, rv, rw = .60, .47, 1.12; k = np.sqrt((u/ru)**2+((v+.05*np.cos(u*3))/rv)**2+(np.maximum(w, 0)/rw)**2+1e-9)
    g = np.exp(-((w-.42-.35*u)/.05)**2)+np.exp(-((w-.76-.35*u)/.045)**2)      # iki bicak izi
    return (k-1)*.45+wob*.55+.011*g*np.clip(v*4, 0, 1), w, u, v
def bread(p):
    d, w, u, v = loaf(p); return np.maximum(d, -w+.020*np.sin(6*u+1)*np.cos(5*v)+.014*np.sin(11*v+4*u))
ca, sa = np.cos(-.36), np.sin(-.36)                       # masa kenari caprazdan gecer, kosesi sagda
def table(p):
    x, y = p[:, 0]*ca-p[:, 1]*sa, p[:, 0]*sa+p[:, 1]*ca
    qx, qy, qz = abs(x+4.4)-6, abs(y-.80)-1.45, abs(p[:, 2]+.8)-.8
    return np.sqrt(np.maximum(qx+.02, 0)**2+np.maximum(qy+.02, 0)**2+np.maximum(qz+.02, 0)**2)-.02+np.minimum(np.maximum(np.maximum(qx, qy), qz)+.02, 0)
def scene(p, ids=False):
    b = np.linalg.norm(p-np.array([0, 0, .5], np.float32), axis=1)-1.25
    d1 = np.maximum(b, .05); d2 = d1.copy(); k = b < .1; d1[k] = basket(p[k]); d2[k] = bread(p[k]); d3 = table(p)
    if ids: return np.argmin(np.stack([d1, d2, d3]), 0)
    return np.minimum(np.minimum(d1, d2), d3)

# ---- kamera ve isin yurutme ----
eye, aim = np.array([.2, -6.9, 3.7], np.float32), np.array([.14, 0, .27], np.float32); fw = unit(aim-eye); rt = unit(np.cross(fw, [0, 0, 1])); up = np.cross(rt, fw)
gx, gy = np.meshgrid((np.arange(nw)+.5)/nw*2-1, 1-(np.arange(nh)+.5)/nh*2); F = .212
D = fw+(gx.ravel()[:, None]*rt+gy.ravel()[:, None]*up*H/W)*F; D = (D/np.linalg.norm(D, axis=1, keepdims=True)).astype(np.float32)
def march(o, d, t0, t1, n, soft=None):
    t = np.full(len(d), t0, np.float32); live = np.arange(len(d)); hit = np.zeros(len(d), bool); res = np.ones(len(d), np.float32)
    for i in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(.5+soft*h/t[live], 0, 1))
        e = h < (-.02 if soft else .0012); hit[live[e]] = True; t[live] += np.maximum(h*.72, .012 if soft else 0)
        live = live[~e & (t[live] < t1)]
        if not len(live): break
    return t, hit, res
t, hit, _ = march(np.broadcast_to(eye, D.shape), D, 5.0, 14, 130)
I = np.flatnonzero(hit); P = eye+D[I]*t[I, None]; ID = scene(P, True); E3 = np.eye(3, dtype=np.float32)
def grad(f, p, e): return np.stack([f(p+E3[i]*e)-f(p-E3[i]*e) for i in range(3)], -1)
nrm = grad(scene, P, .003); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)+1e-9

# ---- dokular ----
G = 96; vol = lambda s: (lambda n: (n-n.mean())/n.std())(gaussian_filter(R.random((G, G, G)), s, mode="wrap")).astype(np.float32)
V1, V2 = vol(1.0), vol(2.6)
def tex(v, p, k): return map_coordinates(v, [(p[:, i]*k[i]) % G for i in range(3)], order=1, mode="grid-wrap")
col = np.zeros_like(P); spec = np.zeros(len(P)); pit = np.ones(len(P))
def bumpn(sel, f, e, amt):
    g = grad(f, P[sel], e)/(2*e); n = nrm[sel]; g -= (g*n).sum(1, keepdims=True)*n; n = n-g*amt; nrm[sel] = n/np.linalg.norm(n, axis=1, keepdims=True)
lin = lambda h: rgb(h)**2.2
def ramp(v, st): k = [a for a, _ in st]; q = np.array([lin(b) for _, b in st]); return np.stack([np.interp(v, k, q[:, i]) for i in range(3)], -1)
# hasir
s = ID == 0; p = P[s]; th = np.arctan2(p[:, 1], p[:, 0]); rr = np.hypot(p[:, 0], p[:, 1])
fib = tex(V1, np.stack([th*9, p[:, 2]*70, rr*40], -1), (1, 1, 1)); big = tex(V2, p, (22, 22, 60))
col[s] = ramp(.5+.16*fib+.17*big, [(0, "#7a4a1e"), (.35, "#b07a38"), (.65, "#d2a358"), (1, "#ecca86")]); spec[s] = .16
# masa: damarlar kenar boyunca
s = ID == 2; p = P[s]; x, y = p[:, 0]*ca-p[:, 1]*sa, p[:, 0]*sa+p[:, 1]*ca; yy = y+p[:, 2]*.8
wv = .05*np.sin(x*1.3+.6)+.03*tex(V2, np.stack([x*3, yy*8, yy*0], -1), (1, 1, 1))
gr = tex(V1, np.stack([x*2.6, (yy+wv)*75, yy*0+7], -1), (1, 1, 1)); g2 = tex(V2, np.stack([x*2.5, (yy+wv)*26, yy*0+31], -1), (1, 1, 1))
col[s] = ramp(.50+.15*gr+.14*g2, [(0, "#3d2212"), (.35, "#74451f"), (.65, "#9c6735"), (1, "#c0905a")]); spec[s] = .10
# ekmek: kabuk ve ic
s = np.flatnonzero(ID == 1); d, w, u, v = loaf(P[s]); cut = (w < .06) & ((nrm[s]@N > .6) | (d < -.012))
k = s[~cut]; bumpn(k, lambda p: tex(V2, p, (26, 26, 26))*.0065+tex(V1, p, (46, 46, 46))*.0042, .008, 1.0)
p = P[k]; m = tex(V2, p, (15, 15, 15)); f = tex(V1, p, (52, 52, 52)); fl = np.clip(tex(V2, p+3, (24, 24, 24))*.5+f*.35-.25, 0, 1)
crust = ramp(.53+.10*m+.08*f-.10*np.clip(p[:, 2]-.75, 0, .3)/.3, [(0, "#4c200a"), (.3, "#8a4414"), (.6, "#bd7228"), (1, "#e2a552")]); col[k] = crust*(1-.30*fl[:, None])+lin("#e6bd80")*.30*fl[:, None]; spec[k] = .10
k = s[cut]; d, u, v = d[cut], u[cut], v[cut]
M = 1200; im = Image.new("F", (M, M), 0); dr = ImageDraw.Draw(im)      # ic: gozenek yukseklik haritasi
for n, r0, r1 in ((1500, 3, 7), (330, 7, 15), (60, 15, 30)):
    for _ in range(n):
        r = R.uniform(r0, r1); X, Y = R.uniform(0, M, 2); e = R.uniform(.55, 1); an = R.uniform(0, 3.14); q = np.linspace(0, 6.283, 18)[:-1]; rad = r*(1+.16*np.sin(3*q+an))
        dr.polygon([(X+a*np.cos(an)-b*np.sin(an), Y+a*np.sin(an)+b*np.cos(an)) for a, b in zip(rad*np.cos(q), rad*e*np.sin(q))], fill=-r**.75)
holes = gaussian_filter(np.asarray(im, float), 1.8)
hm = holes*1.5+gaussian_filter(R.standard_normal((M, M)), 3)*9+gaussian_filter(R.standard_normal((M, M)), 26)*150
hy, hx = np.gradient(hm); at = lambda a: map_coordinates(a, [(v+.65)/1.3*M, (u+.65)/1.3*M], order=1, mode="nearest")
n = nrm[k]-(at(hx)[:, None]*U+at(hy)[:, None]*V)*.62; nrm[k] = n/np.linalg.norm(n, axis=1, keepdims=True)
deep = np.clip(-at(holes)/9, 0, 1); pit[k] = 1-.60*deep
edge = np.clip((d+.030)/.022, 0, 1)[:, None]; near = np.clip((d+.12)/.10, 0, 1)[:, None]
cr = (lin("#e2c48c")*(1-near*.6)+lin("#c08a48")*near*.6)*(1+.10*at(gaussian_filter(R.standard_normal((M, M)), 9)*30))[:, None]*.90; col[k] = (cr*(1-edge)+lin("#8a4a18")*edge)*(1-.35*deep[:, None]*np.array([.4, .9, 1.4]))

# ---- isik: tek yonlu, yumusak golge, az dolgu ----
nl = nrm@LGT; sh = np.zeros(len(P), np.float32); j = np.flatnonzero(nl > 0)
_, _, r = march((P+nrm*.012)[j].astype(np.float32), np.broadcast_to(LGT, (len(j), 3)), .02, 2.8, 60, soft=9.); sh[j] = np.clip((r-.05)/.75, 0, 1)**1.5
ao = np.ones(len(P))
for h, wt in ((.05, 5), (.13, 2.2), (.32, .9)): ao -= wt*np.clip(h-scene((P+nrm*h).astype(np.float32)), 0, 1)
ao = np.clip(ao, .06, 1); hv = LGT-D[I]; hv /= np.linalg.norm(hv, axis=1, keepdims=True)
dif = np.clip(nl, 0, 1)*sh; fall = np.clip(1.10-np.hypot(P[:, 0]-.5, P[:, 1]*.9+.2)*.27, .0, 1)**1.5
amb = (.055+.05*np.clip(nrm[:, 2], 0, 1)+.05*np.clip(-nrm[:, 1], 0, 1))*ao
bounce = .10*np.clip(-nrm[:, 2]*.6+.4, 0, 1)*np.exp(-np.clip(P[:, 2], 0, 9)*2.2)*(P[:, 2] > 0)*ao
sun, sky, war = np.array([1.0, .93, .78]), np.array([.95, .82, .72]), np.array([1, .62, .30])
out = col*((dif*pit)[:, None]*sun*1.75+(amb*pit)[:, None]*sky*1.25+bounce[:, None]*war)+(spec*np.clip((nrm*hv).sum(1), 0, 1)**26*sh)[:, None]*sun
fall *= np.clip(1+P[:, 2]*1.5, 0, 1)**1.6*np.where((ID == 2) & (P[:, 2] < -.02), .55, 1)   # masanin onu karanliga iner
out = 1-np.exp(-out*fall[:, None]*1.35)                      # parlaklik yumusakca doyar
buf = np.zeros((nw*nh, 3)); buf[I] = out; buf = np.maximum(np.clip(buf, 0, 1)**(1/2.2), rgb("#0b0807")).reshape(nh, nw, 3)
c.px = np.asarray(Image.fromarray((buf*255).round().astype(np.uint8)).resize((c.W, c.H), Image.BICUBIC), float)/255
c.save("bread")
