"""Mae West Lips Sofa (1938) uzerine: dudak bicimli kirmizi kece kanepe, sade bir odada, kendi acimizdan."""
import numpy as np
from PIL import Image
from kit import Canvas, SS, rgb
c = Canvas(288, 200, 5); K = 2; W, H = c.W//K, c.H//K   # isinlar yarim boyda izlenir, sonra buyutulur
nz = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
g = lambda x, s: np.exp(-(x/s)**2)
sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))

# ---- iki dudak: x boyunca degisen kesitler (metre; x en, y yukari, z one) ----
def lower(x):
    t = np.clip(abs(x)/1.01, 0, 1); w = np.sqrt(np.clip(1-t**2.3, 0, 1))
    return .290+.15*t**2.4, .06+.01*t, 0.030+.180*w**1.1-.018*g(x, .13), .030+.385*w**1.05-.02*g(x, .16)
def upper(x):
    a = abs(x); t = np.clip(a/1.0, 0, 1); w = np.clip(1-t**1.9, 0, 1)**.72
    top = .455+.325*w-.115*g(x, .135)+.035*g(a-.27, .17); bot = .425-.11*w-.045*g(x, .2)
    return (top+bot)/2, -.25+.27*t**2.2, (top-bot)/2+.004, .028+.165*w
def tube(P, prof, lean=0):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; yc, zc, ry, rz = prof(x)
    u, v = (y-yc)/ry, (z-zc+lean*(y-yc))/rz; r = (abs(u)**2.25+abs(v)**2.25)**(1/2.25)
    return np.maximum((r-1)*np.minimum(ry, rz), (abs(x)-1.0)*.8), np.arctan2(u, v)
def pleat(x, ph, seams):
    d = 0*x
    for s in seams:                                    # dikis: ince oluk, iki yaninda hafif kabarma ve buzgu
        q = x-s*(1+.10*np.sin(ph)); d = d+.0042*g(q, .006)-.0035*g(abs(q)-.03, .026)
        d = d+.0016*g(q, .05)*np.sin(ph*15+s*9)
    return d+.0035*np.sin(x*21+1.4*np.sin(ph*1.3))*g(ph+.1, 1.0)+.0025*np.sin(x*37+ph*2.2+1)
def base(P):                                           # sacak: alt dudagin altindan yere iner
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; w = np.sqrt(np.clip(1-(x/.80)**2, 0, 1)); R = .02+.335*w
    st = .0025*np.sin(np.arctan2(z-.05, x*.5)*96)*sm(.17, .06, y)
    d = np.maximum((abs(z-.05)-R-.05*(.16-y)-st)*.6, (abs(x)-.80)*.8); return np.maximum(d, np.maximum(y-lower(x)[0], .010+.006*np.sin(x*83)*np.sin(z*61)-y))
def larva(P):                                          # etegin ustune dikili uc yesil kece parca
    x, y = P[..., 0], P[..., 1]; r = 9+0*x
    for s, k in ((-.50, 1), (.0, -1), (.50, 1)):
        q = x-s; e = np.hypot(np.maximum(abs(q)-.10, 0), y-.232-.13*s*s-.014*k*np.sin(q*20))
        r = np.minimum(r, e-.024*(1+.17*np.sin(q*105)))
    return np.where(P[..., 2] > .1, r, 9)
def field(P, fine=False):
    a, pa = tube(P, lower); b, pb = tube(P, upper, .22); x = P[..., 0]
    if fine:
        a = a+pleat(x, pa, (-.56, 0, .56)); b = b+pleat(x, pb, (-.50, .50))
        a = a+.005*g(pa-.95, .022)-.007*g(pa-.95, .10)   # oturma yeri ile on yuz arasindaki uzun dikis
        a = a-.010*sm(.004, -.006, larva(P))
    return a, b, base(P)
def dist(P): return np.minimum.reduce(field(P))

# ---- kamera ----
eye = np.array([1.50, 1.36, 3.70]); aim = np.array([.0, .40, .0]); f = nz(aim-eye); r = nz(np.cross(f, [0, 1, 0])); up = np.cross(r, f)
X, Y = np.meshgrid((np.arange(W)+.5)/W*2-1, (np.arange(H)+.5)/H*2-1); FO = .300
D = nz(f+X[..., None]*FO*r-(Y*H/W)[..., None]*FO*up)
def march(O, D, t0, t1, n=90, k=0):
    t = np.full(O.shape[0], float(t0)); live = np.ones(len(t), bool); s = np.ones(len(t))
    for _ in range(n):
        i = np.where(live)[0]
        if not len(i): break
        d = dist(O[i]+D[i]*t[i, None])
        if k: s[i] = np.minimum(s[i], np.clip(.5+.5*d*k/t[i], 0, 1))
        t[i] += np.clip(d*.62, .0012, .3) if not k else np.clip(d*.7, .012, .2)
        live[i] = (t[i] < t1)&((d > .0009) if not k else (s[i] > .004))
    return t, s
F = D.reshape(-1, 3); O = np.broadcast_to(eye, F.shape); t, _ = march(O, F, 2.4, 6.2, 150)
hit = t < 6.1
# ---- oda: zemin, arka duvar, sol duvar ----
WZ, WX = -.72, -1.62
with np.errstate(divide="ignore"):
    tf = np.where(F[:, 1] < 0, -eye[1]/F[:, 1], 99); tw = np.where(F[:, 2] < 0, (WZ-eye[2])/F[:, 2], 99); tl = np.where(F[:, 0] < 0, (WX-eye[0])/F[:, 0], 99)
tr = np.minimum.reduce([tf, tw, tl]); P = O+F*np.where(hit, t, tr)[:, None]
fl = ~hit&(tf <= tw)&(tf <= tl); bw = ~hit&~fl&(tw <= tl); lw = ~hit&~fl&~bw
N = np.zeros_like(P); N[fl] = [0, 1, 0]; N[bw] = [0, 0, 1]; N[lw] = [1, 0, 0]
ph, e = P[hit], .0022; mat = np.argmin(np.stack(field(ph)), 0)
def fn(Q): a, b, d = field(Q, True); return np.choose(mat, [a, b, d])
N[hit] = nz(np.stack([fn(ph+e*k)-fn(ph-e*k) for k in np.eye(3)], -1))
# ---- isik: sol ustten yumusak pencere isigi ----
L = nz(np.array([-.62, .92, .78])); sh = np.zeros(len(P)); S = P+N*.012
for a, b in ((0, 0), (.16, .05), (-.16, .05), (.05, -.17), (-.05, .17)):
    l = nz(L+a*np.array([.78, 0, .62])+b*np.array([0, 1, 0])); sh += march(S, np.broadcast_to(l, S.shape), .015, 2.4, 46, 9)[1]/5
ao = np.ones(len(P))
for h, w in ((.03, .30), (.09, .26), (.22, .26), (.42, .22)): ao -= w*np.clip(1-dist(P+N*h)/h, 0, 1)
ao = np.clip(ao, .12, 1); nl = np.clip(N@L, 0, 1); V = -F; hv = nz(V+L); nh = np.clip(np.sum(N*hv, -1), 0, 1); nv = np.clip(np.sum(N*V, -1), 0, 1)
col = np.zeros_like(P)
# ---- duvar ve zemin ----
x, y, z = P.T; rng = np.random.default_rng(3)
wall = rgb("#aebbb4"); lit = .52+.50*np.exp(-((x+.9)/1.9)**2-((y-1.0)/1.3)**2)
skirt = ((y < .13)&~fl)
for m, k in ((bw, 1.0), (lw, .80)):
    q = np.where(skirt[:, None], rgb("#dcd8c8"), wall)*lit[:, None]*k*(.62+.38*sh[:, None])*(.45+.55*ao[:, None]); col[m] = q[m]
line = (g(y-.13, .006)+.7*g(y-.108, .005))*~fl; col *= 1-.38*line[:, None]
ed = np.where(bw, x-WX, np.where(lw, z-WZ, 9)); col *= (1-.25*np.exp(-np.clip(ed, 0, 9)/.12))[:, None]
bd = np.floor(z/.115); tone = rng.random(80)[(bd+40).astype(int)%80]; off = rng.random(80)[(bd+40).astype(int)%80]*1.7
grain = np.sin(z*260+3*np.sin(x*2.1+bd*7)+bd*5)*.5+np.sin(z*610+2*np.sin(x*3.3+bd))*.5
wood = rgb("#a97c50")*(.86+.20*tone+.035*grain)[:, None]
gap = np.maximum(g((z/.115-bd-.5)*.115-.0575, .004)+g((z/.115-bd-.5)*.115+.0575, .004), g((x+off+9)%1.7, .005)); wood = wood*(1-.42*gap)[:, None]
fall = .60+.48*np.exp(-((x+.7)/1.9)**2-((z-.7)/1.6)**2)
near = np.exp(-np.minimum(np.clip(z-WZ, 0, 9), np.clip(x-WX, 0, 9))/.10)
rf = nz(F-2*np.sum(F*N, -1)[:, None]*N); idx = np.where(fl)[0]; rt, _ = march(P[idx]+[0, .004, 0], rf[idx], .01, 1.6, 60); mir = np.zeros(len(P)); mir[idx] = (rt < 1.55)*np.exp(-rt*4)
fc = wood*(fall*(.30+.70*sh)*(.40+.60*ao)*(1-.35*near))[:, None]; fc = fc*(1-.30*mir[:, None])+rgb("#7e1210")*.24*mir[:, None]; col[fl] = fc[fl]
# ---- kirmizi kece ----
i = np.where(hit)[0]; s = (nl*(.12+.88*sh))[i]; q = P[i]
bounce = np.clip(-N[i, 1], 0, 1)*.16; amb = (.30+.20*N[i, 1])*ao[i]
v = np.clip(amb*.62+s*.86+bounce*ao[i], 0, 1.2)
red = c.ramp(v, [(0, "#23030a"), (.16, "#560712"), (.38, "#9c0f1a"), (.66, "#bb141e"), (.95, "#d42a2a"), (1.2, "#e85046")])
fuzz = (1-nv[i])**2.6*(.25+.75*sh[i])*ao[i]; red = red+fuzz[:, None]*np.array([.24, .08, .08])+((nh[i]**9)*sh[i]*.10)[:, None]*np.array([1, .74, .68])
# ---- yesil parcalar ----
ld = larva(q); gm = (sm(.003, -.003, ld)*(mat == 0))[:, None]; gv = np.clip(v*1.25+.12, 0, 1.1)
red = red*(1-gm)+c.ramp(gv, [(0, "#0c2413"), (.4, "#2f6d35"), (.8, "#6fae4c"), (1.1, "#b9da7c")])*gm
red *= (1-.45*g(ld-.004, .004)*(mat == 0))[:, None]
# ---- siyah sacak: kordon ve sarkan iplikler ----
ang = np.arctan2(q[:, 2]-.05, q[:, 0]*.5)*96; st = np.sin(ang)*.7+.3*np.sin(ang*2.3+1); wv = np.clip(.10+.42*s+.15*st+.08*amb, .02, 1)
cord = g(q[:, 1]-.150, .016); wv = wv*(1+cord*(.9+.8*np.sin(ang*.9+q[:, 1]*170))); blk = c.ramp(wv, [(0, "#070608"), (.35, "#1d1a1f"), (.7, "#4a4448"), (1, "#857a78")])
col[i] = np.where((mat == 2)[:, None], blk, red)
im = np.clip(col, 0, 1).reshape(H, W, 3)
c.px = np.stack([np.asarray(Image.fromarray(im[..., k].astype(np.float32)).resize((c.W, c.H), 3), float) for k in range(3)], -1)
c.save("lips")
