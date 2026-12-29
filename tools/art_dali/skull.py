"""The Skull of Zurbaran (1956) uzerine: kubbeli tas bir yapi ve ak cubbeli kesisler, uzaktan bakinca bir kafatasi."""
import time; T0 = time.time()
import numpy as np
from scipy.ndimage import zoom
from kit import Canvas, SS
c = Canvas(224, 264, seed=5); W, H = c.w, c.h
K = 8/3; F = np.float32                                          # birim basina isin
unit = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
KEY = unit(np.array([-.80, .62, .50])).astype(F); FLOOR = -2.02

# ---- mesafe alani parcalari (x sag, y yukari, z bize) ----
def ell(p, o, r):
    q = p-np.array(o, F); r = np.array(r, F); a = np.linalg.norm(q/r, axis=-1); b = np.linalg.norm(q/r**2, axis=-1); return a*(a-1)/np.maximum(b, 1e-6)
def box(p, o, r, e=.015):
    q = abs(p-np.array(o, F))-np.array(r, F)+e; return np.linalg.norm(np.maximum(q, 0), axis=-1)+np.minimum(q.max(-1), 0)-e
def cap(p, a, b, ra, rb):
    a, b = np.array(a, F), np.array(b, F); t = np.clip((p-a)@(b-a)/((b-a)@(b-a)), 0, 1); return np.linalg.norm(p-a-t[..., None]*(b-a), axis=-1)-(ra+(rb-ra)*t)
def un(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b+(a-b)*h-k*h*(1-h)
def cut(a, b, k): return -un(-a, b, k)
def drum(p, y0, y1, o, rx, rz, e=.02):                           # elips tabanli basamak
    x, z = p[..., 0]-o[0], p[..., 2]-o[1]; r = np.hypot(x/rx, z/rz); g = np.hypot(x/rx**2, z/rz**2)
    d = np.maximum(r*(r-1)/np.maximum(g, 1e-5), abs(p[..., 1]-(y0+y1)/2)-(y1-y0)/2); return d
def niche(m, w, h, ox, oy, z0, r=.0):                            # kemerli oyuk: ustte yarim daire, altta duz
    x, y = abs(m[..., 0]-ox), m[..., 1]-oy
    a = np.where(y > 0, np.hypot(x/w, np.maximum(y, 0)/h)-1, x/w-1)*w
    b = -(y+h*.80)
    c_ = un(-a, -b, .10)*-1 if r else np.maximum(a, b)
    return np.maximum(c_, z0-m[..., 2])

def building(p):
    m = p.copy(); m[..., 0] = abs(m[..., 0]); x, y, z = m[..., 0], m[..., 1], m[..., 2]
    d = ell(p, (0, .54, -.22), (.98, .86, 1.10))                # kubbe = kafa kubbesi
    d = un(d, ell(p, (0, .02, -.34), (.80, .66, .86)), .30)     # sakaklar
    d = un(d, ell(p, (0, .42, .36), (.80, .50, .56)), .16)       # alin
    d = un(d, box(p, (0, -.20, .20), (.66, .56, .58), .03), .10) # yuz duvari
    d = un(d, box(m, (.68, -.17, .40), (.17, .075, .34), .02), .05)     # elmacik = cikma
    d = un(d, box(p, (0, -.60, .46), (.50, .20, .44), .05), .06) # ust cene duvari
    d = un(d, box(p, (0, -1.10, .04), (.69, .40, .46), .03), .05) # alt kat: yan ayaklar = cene kollari
    # goz cukurlari: ust uste iki kademeli kemerli oyuk
    d = cut(d, niche(m, .262, .28, .358, .10, .50, 1), .05)
    d = cut(d, niche(m, .20, .20, .345, .09, .02), .02)
    # burun: ortasi direkli sivri kapi
    t = np.clip((.10-y)/.52, 0, 1); nose = np.maximum.reduce([x-(.025+.155*t**.8), -.42-y+.35*np.maximum(.09-x, 0), y-.10, .30-z])
    d = cut(d, nose, .025); d = np.minimum(d, np.maximum(box(p, (0, -.2, .60), (.020, .28, .12), .01), y-.04))
    # revak: dislerin arkasindaki karanlik
    d = cut(d, np.maximum(np.maximum(niche(p, .52, .9, 0, -1.30, -.25), y+.80), -1.5-y), .02)
    # kemer pervazlari
    r = abs(np.hypot((x-.358)/.283, (y-.10)/.285)-1)*.284; d = un(d, np.maximum(np.hypot(r, np.maximum(abs(z-.79)-.05, 0))-.020, .0-y), .07)
    return d
def stairs(p):
    d = drum(p, -2.1, -1.42, (0, .18), .74, .74); d = np.minimum(d, drum(p, -2.1, -1.63, (0, .20), .92, 1.03))
    return np.minimum(d, drum(p, -2.1, -1.84, (0, .22), 1.04, 1.20))
# kesisler: x, z, taban, olcek, yana egim, one egim, diz cokmus mu
rng = np.random.default_rng(8); M = []
for i, a in enumerate(np.linspace(-1.12, 1.12, 8)): M.append((.50*np.sin(a), .22+.56*np.cos(a), -1.42, rng.uniform(1.13, 1.22), rng.uniform(-.05, .05), rng.uniform(.0, .10), 0))
for i, a in enumerate(np.linspace(-.92, .92, 7)): M.append((.78*np.sin(a), .20+.86*np.cos(a), -1.63, rng.uniform(1.08, 1.2), rng.uniform(-.05, .05), rng.uniform(.10, .22), 1))
M = np.array(M, F)
TURN = np.array([-1.7, -2.1, -.3, .2, 1.9, .3, 1.9, 1.7, -.9, .8, .3], F)   # kimi yandan gorunur
def monks(p, info=None):
    best = np.full(p.shape[:-1], 9, F)
    for row in (0, 1):
        A = M[M[:, 6] == row]; q = np.maximum.reduce([abs(p[:, 0])-.82, abs(p[:, 1]+1.24)-.42, abs(p[:, 2]-.70)-.62]); near = q < .10
        o = q+.06; v = p[near]
        if len(v):
            i = np.hypot(v[:, None, 0]-A[None, :, 0], v[:, None, 2]-A[None, :, 1]).argmin(1); k = A[i]; s = k[:, 3]
            u = (v-np.stack([k[:, 0], k[:, 2], k[:, 1]], -1))/s[:, None]; u[:, 0] -= k[:, 4]*u[:, 1]; u[:, 2] += k[:, 5]*u[:, 1]
            ta = k[:, 0]*1.1+(TURN[i] if row == 0 else TURN[i+3]*.25); u = np.stack([u[:, 0]*np.cos(ta)-u[:, 2]*np.sin(ta), u[:, 1], u[:, 0]*np.sin(ta)+u[:, 2]*np.cos(ta)], -1)
            hh = .30 if row == 0 else .165; an = np.arctan2(u[:, 0], u[:, 2]); f = np.clip(1-u[:, 1]/hh, 0, 1)
            fold = np.cos(an*7+i*1.7+u[:, 1]*3)*.0085*(f+.12)**.6
            d = cap(u, (0, .0, 0), (0, hh-.05, 0), .078 if row == 0 else .082, .050)-fold
            if row: d = un(d, ell(u, (0, .0, .045), (.078, .06, .115))-fold, .06)
            d = un(d, ell(u, (0, hh-.052, .002), (.078, .064, .054))-fold*.4, .022)  # omuz pelerini
            d = un(d, ell(u, (0, hh+.062, -.006), (.037, .052, .043)), .012)        # kukuleta
            d = un(d, cap(u, (0, hh+.080, .024), (0, hh-.02, .056), .014, .008), .014)
            for sx in (-1, 1): d = un(d, cap(u, (sx*.070, hh-.05, .0), (sx*.050, hh-.125, -.055), .024, .032), .016)   # kollar, eller onde
            if info is not None:                                 # 1 yuz, 2 kusak
                y = u[:, 1]-hh; g = np.where((u[:, 2] < -.018) & (abs(y-.055) < .030) & (abs(u[:, 0]) < .027), 1, np.where((abs(y+.125) < .007) & (row == 0), 2, 0))
                info[near] = np.where(d*s*.8 < best[near], g, info[near])
            o[near] = d*s*.8
        best = np.minimum(best, o)
    return best
def arch(p):                                                     # arkadaki buyuk kemer
    q = p@Ry.astype(F); x, y, z = q[..., 0], q[..., 1], q[..., 2]
    r = np.where(y > .15, np.hypot(x, y-.15), abs(x)); d = np.maximum(abs(z+1.75)-.5, 1.62-r)
    return np.minimum(d, np.maximum(abs(z+1.25)-.1, abs(r-1.71)-.10))
def scene(p): return np.stack([building(p), stairs(p), monks(p), arch(p), p[..., 1]-FLOOR], -1)
low = lambda p: scene(p).min(-1)

# ---- kamera: soldan ve hafif yukaridan ----
yaw, pit = np.radians(-21), np.radians(7)
Ry = np.array([[np.cos(yaw), 0, np.sin(yaw)], [0, 1, 0], [-np.sin(yaw), 0, np.cos(yaw)]]); Rx = np.array([[1, 0, 0], [0, np.cos(pit), np.sin(pit)], [0, -np.sin(pit), np.cos(pit)]])
R = Ry@Rx; D = 7.; h, w = int(H*K), int(W*K); gy, gx = np.mgrid[0:h, 0:w]/K
S = 64.; px = np.stack([(gx-112)/S, (122-gy)/S, np.zeros_like(gx)], -1).reshape(-1, 3)
eye = (R@np.array([0, 0, D])+np.array([.02, -.26, 0])).astype(F); ray = unit((px-np.array([0, 0, D]))@R.T).astype(F)
def march(o, r, t0, t1, n, soft=0):
    t = np.full(len(r), t0, F); live = np.arange(len(r)); vis = np.ones(len(r), F)
    for i in range(n):
        d = low((o[live] if o.ndim > 1 else o)+r[live]*t[live, None])
        if soft: vis[live] = np.minimum(vis[live], np.clip(.5+.5*soft*d/t[live], 0, 1)); go = (vis[live] > .02); d = np.maximum(d, .015)
        else: go = d > .0012
        t[live] += np.where(go, d*.86, 0); live = live[go & (t[live] < t1)]
        if not len(live): break
    return vis if soft else t
t = march(eye, ray, 4.6, 12., 90); P = eye+ray*t[:, None]; hit = t < 12
col = np.zeros((h*w, 3)); p = P[hit]; who = scene(p).argmin(-1); e = .0035
N = unit(np.stack([low(p+np.eye(3, dtype=F)[i]*e)-low(p-np.eye(3, dtype=F)[i]*e) for i in range(3)], -1))
dif = np.clip(N@KEY, 0, 1); sh = march(p+N*.012, np.tile(KEY, (len(p), 1)), .01, 3.2, 34, 14); sh = sh*sh*(3-2*sh)
ao = np.ones(len(p), F)
for q, k in ((.05, 2.2), (.13, 1.5), (.30, .8)): ao -= k*np.clip(q-low(p+N*q), 0, 1)*.8
ao = np.clip(ao, .10, 1); up = N[:, 1]*.5+.5; fill = np.clip(N@unit(np.array([.8, .1, .6])), 0, 1)
val = dif*sh*.84*(.55+.45*ao)+ao*(.045+.08*up+.08*fill)
# tas derzleri ve ince leke
x, y, z = p.T; n3 = lambda a, b, s: np.sin(a*s+1.7*np.sin(b*s*.7+1))*np.sin(b*s*1.1+1.3*np.sin(a*s*.8))
mott = .5+.25*n3(x+z*.4, y, 9)+.25*n3(x-z, y+z*.6, 21)
B = (who == 0); cy = y/.135; row = np.floor(cy); az = np.where(y > .1, np.arctan2(x, z+.22)*1.0, x+z*.9)
cx = az/.235+.5*(row % 2); jy = abs(cy-np.round(cy))*.135; jx = abs(cx-np.round(cx))*.235
joint = np.clip(1-np.minimum(jy, jx)/.0075, 0, 1)*B*np.clip(1.2-abs(N[:, 1]), 0, 1); tone = np.sin(row*12.9+np.floor(cx+.5)*78.2)*43758.5; tone -= np.floor(tone)
val *= 1-.17*joint; val *= np.where(B, .93+.09*tone+.10*(mott-.5), 1)
STONE = [(0, "#0a090b"), (.10, "#25211f"), (.24, "#4f473e"), (.42, "#8a7656"), (.62, "#c6a873"), (.82, "#ecd8a6"), (1, "#fff6da")]
ROBE = [(0, "#17120f"), (.12, "#453a30"), (.28, "#77716a"), (.50, "#b2a997"), (.72, "#e6d9ba"), (.88, "#faf2d8"), (1, "#fffdf0")]
WALL = [(0, "#060504"), (.2, "#2a1d14"), (.5, "#5a4330"), (1, "#8d7050")]
out = c.ramp(np.clip(val, 0, 1), STONE)
i = who == 2; inf = np.zeros(len(p)); monks(p, inf); out[i] = c.ramp(np.clip(val[i]*1.0+.01, 0, 1), ROBE)
j = i & (inf == 1); out[j] = c.ramp(np.clip(val[j]+.05, 0, 1), [(0, "#1a100c"), (.4, "#6b4230"), (1, "#c88f68")]); out[i & (inf == 2)] *= .72
i = who == 3; out[i] = c.ramp(np.clip((dif*.30+ao*.16*(1+N[:, 2]))[i]*np.clip(1.2-(y[i]+.2)*.25, .5, 1), 0, 1), WALL)
i = who == 4; chk = (np.floor(x/.36+.2)+np.floor(z/.36)) % 2; g = np.minimum(abs(x/.36+.2-np.round(x/.36+.2)), abs(z/.36-np.round(z/.36)))*.36
fv = val*(.50+.42*chk)*(1-.4*np.clip(1-g/.010, 0, 1))*np.clip(1.15-np.hypot(x, z-.6)/4.2, .12, 1); out[i] = c.ramp(np.clip(fv[i], 0, 1), STONE)
i = who == 1; cz = np.arctan2(x, z-.2)/.21+np.floor(y/.18)*.5; out[i] *= (1-.28*np.clip(1-abs(cz-np.round(cz))*.21/.008, 0, 1)*(abs(N[:, 1]) < .5))[i][:, None]
fog = np.clip((-z-1.2)/2.2, 0, 1)*(who == 4); out *= (1-fog)[:, None]
col[hit] = out; im = col.reshape(h, w, 3); im[~hit.reshape(h, w)] = np.array([.035, .027, .022])
c.px = np.clip(np.stack([zoom(im[..., j], (c.H/h, c.W/w), order=1) for j in range(3)], -1), 0, 1)
# koseler karanliga gomulur
v = np.hypot((c.X-108)/150, (c.Y-125)/178); c.mul(np.clip((v-.62)*1.5, 0, 1), .30)
c.save("skull")
print(round(time.time()-T0), "s")
