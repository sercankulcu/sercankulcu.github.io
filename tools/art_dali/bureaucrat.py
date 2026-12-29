"""The Average Bureaucrat (1930) uzerine: ovanin ustunde egilmis dev kel bas, oyuklarinda salyangoz kabuklari, uzakta baba ile cocuk; bakis ve yerlesim bizim."""
import numpy as np
from scipy.ndimage import zoom
from kit import Canvas, SS
c = Canvas(288, 216, seed=11); HZ = 140
L = np.array([-.60, .52, .61]); L /= np.linalg.norm(L)

# ---- gok: ustte koyu petrol, ufukta kehribar ----
wv = (c.noise(8, 70)-.5)*12
c.fill(np.ones_like(c.X), c.ramp((c.Y+wv)/HZ, [(0, "#16343c"), (.28, "#2f5a5c"), (.52, "#6d8c78"), (.72, "#b9b078"), (.88, "#e6bf68"), (1, "#f3cf7c")]))
# ---- ova ----
c.vgrad(HZ, 216, [(0, "#b98f4c"), (.05, "#94713c"), (.2, "#6f5730"), (.5, "#493c25"), (1, "#1e1a14")])
c.px *= 1+((c.noise(.8, 14)-.5)*.16*(c.Y > HZ)+(c.noise(2.4, 40)-.5)*.22*(c.Y > HZ))[..., None]
c.fill(c.blur(((c.Y > HZ-1) & (c.Y < HZ+1)).astype(float), 1.2), "#e2b866", .45)

# ---- basin ova uzerindeki uzun golgesi, saga ve uzaga ----
sh = c.poly([(120, 216), (300, 216), (300, 176), (262, 160), (236, 155), (214, 156), (196, 162), (170, 178)], True)
c.mul(c.blur(sh, 2.4)*(c.Y > HZ), .5)

# ---- uc boyutlu govde: uzaklik fonksiyonu ile isin yurutme ----
CX, CY, K, Q = 112, 97, 61, 2          # merkez, olcek, ag seyreltme
yaw, pit, rol = np.radians((38, 33, -5))
Ry = np.array([[np.cos(yaw), 0, np.sin(yaw)], [0, 1, 0], [-np.sin(yaw), 0, np.cos(yaw)]])
Rx = np.array([[1, 0, 0], [0, np.cos(pit), -np.sin(pit)], [0, np.sin(pit), np.cos(pit)]])
Rz = np.array([[np.cos(rol), -np.sin(rol), 0], [np.sin(rol), np.cos(rol), 0], [0, 0, 1]])
R = (Rz@Ry@Rx).astype(np.float32); V = lambda *a: np.array(a, np.float32)
nrm = lambda a: np.sqrt((a*a).sum(-1))
def ell(p, o, r):
    q = p-V(*o); r = V(*r); a = nrm(q/r); return a*(a-1)/np.maximum(nrm(q/r**2), 1e-4)
def cap(p, a, b, r0, r1):
    a, b = V(*a), V(*b); d = b-a; h = np.clip(((p-a)@d)/(d@d), 0, 1); return nrm(p-a-h[:, None]*d)-(r0+(r1-r0)*h)
def mn(a, b, k): h = np.clip(k-np.abs(a-b), 0, None)/k; return np.minimum(a, b)-h*h*k*.25
def mx(a, b, k): return -mn(-a, -b, k)
CR_O, CR_R = V(0, .36, -.12), V(.98, 1.02, 1.18)
# oyuklar: ekrandaki yon, yaricap, kabuk boyu (0: bos), donus
PIT = []
for x, y, r, s, tw in ((-.30, .16, .30, .27, .4), (.22, .66, .235, .21, 2.4), (-.70, .50, .20, .18, 4.0), (-.72, -.16, .235, .205, 1.2), (.36, .24, .135, 0, 0), (-.22, -.36, .15, 0, 0), (-.27, .77, .12, 0, 0)):
    d = R.T@V(x, y, np.sqrt(1-x*x-y*y)); p = d/nrm(d/CR_R)+CR_O; n = (p-CR_O)/CR_R**2; n /= nrm(n)
    t = np.cross(n, V(.2, 1, .3)); t /= nrm(t); PIT.append((p.astype(np.float32), n, t, np.cross(n, t), r, s, tw))
def shell(p, P):
    """Helezon boru: her sarim disa dogru buyur, ortasi yuksek."""
    o, n, t, b, r, s, tw = P; q = p-(o-n*r*.50); u, v, h = q@t, q@b, q@n
    th = np.arctan2(v, u)+tw; th = np.mod(th, 2*np.pi); rr = np.hypot(u, v); out = np.full(len(p), 9., np.float32); g = .165
    for k in range(4):
        ph = th+2*np.pi*k; ok = ph < 2*np.pi*3.15; A = s*.66*np.exp(g*(np.minimum(ph, 19.8)-19.8))
        d = np.hypot(rr-A, h-(s-A)*.75)-A*.50
        out = np.where(ok, np.minimum(out, d), out)
    return np.minimum(out, np.sqrt(u*u+v*v+(h-s*.6)**2)-s*.10)
def skin(p):
    q = p.copy(); ax = np.abs(q[:, 0]); m = np.stack([ax, q[:, 1], q[:, 2]], -1)
    d = ell(q, CR_O, CR_R)
    d = mn(d, ell(q, (0, -.38, .36), (.66, .82, .72)), .35)
    d = mn(d, ell(m, (.40, -.46, .66), (.30, .30, .24)), .32)                 # yanak
    d = mn(d, ell(q, (0, -1.00, .80), (.40, .25, .32)), .25)                   # cene
    d = mx(d, -(nrm(m-V(.33, -.17, 1.20))-.21), .16)                          # goz cukuru
    d = mn(d, cap(m, (.07, .05, .99), (.52, .04, .78), .085, .06), .14)       # kas cikintisi
    d = mn(d, ell(m, (.32, -.19, .86), (.19, .145, .17)), .05)                # inik goz kapagi
    d = mn(d, cap(q, (0, .02, .98), (0, -.24, 1.17), .085, .10), .20)
    d = mn(d, cap(q, (0, -.22, 1.15), (0, -.45, 1.24), .10, .135), .16)        # burun
    d = mn(d, ell(m, (.125, -.47, 1.13), (.085, .08, .13)), .08)
    f = np.exp(-(ax/.46)**2)*np.clip((q[:, 2]-.55)*4, 0, 1)                   # alin kirisiklari
    for y0 in (.22, .33, .45): d += .013*f*np.exp(-((q[:, 1]-y0+.10*ax*ax)/.022)**2)
    return d
def pits(d, p):
    for P in PIT:
        o, n, r = P[0], P[1], P[4]; d = mx(d, -(nrm(p-(o-n*r*.10))-r), r*.34)
    return d
def scene(p, mat=False):
    q = p@R                                # dunya -> bas
    s = pits(skin(q), q)
    s = mn(s, cap(p, (-.36, -.75, -.30), (-.50, -1.5, -.45), .42, .56), .16)
    k = np.full(len(p), 9., np.float32)
    for P in PIT:
        if P[5]:
            far = nrm(q-P[0])-P[4]*1.3; i = far < .08; e = np.maximum(far, .08); e[i] = shell(q[i], P); k = np.minimum(k, e)
    b = ell(p, (-.45, -2.12, -.55), (1.72, .86, .80)); b = mn(b, cap(p, (-1.0, -1.72, -.45), (.25, -1.66, -.35), .30, .28), .3)
    d = np.minimum(np.minimum(s, k), b)
    return (d, np.argmin(np.stack([s, k, b]), 0)) if mat else d
def march(o, d, tmax, n, eps):
    t = np.zeros(len(o), np.float32); live = np.arange(len(o)); hit = np.zeros(len(o), bool); near = np.full(len(o), 9., np.float32)
    for i in range(n):
        e = scene(o[live]+d*t[live, None]); near[live] = np.minimum(near[live], e/np.maximum(t[live], .05)*7); h = e < eps; hit[live[h]] = True
        t[live] += np.where(h, 0, e*.8); live = live[~h & (t[live] < tmax)]
        if not len(live): break
    return t, hit, near
ys, xs = np.mgrid[0:c.H//Q, 0:c.W//Q]; s2 = Q/SS
wx, wy = ((xs+.5)*s2-CX)/K, -((ys+.5)*s2-CY)/K
o = np.stack([wx, wy, np.full_like(wx, 2.)], -1).reshape(-1, 3).astype(np.float32); D = V(0, 0, -1)
t, hit, near = march(o, D, 4.2, 80, .003)
P3 = o[hit]+D*t[hit, None]; _, mt = scene(P3, True); e = .006
N = np.stack([scene(P3+V(*a)*e)-scene(P3-V(*a)*e) for a in np.eye(3)], -1); N /= np.maximum(nrm(N), 1e-6)[:, None]
_, sb, nr = march(P3+N*.02, L.astype(np.float32), 2.6, 34, .004)
lit = np.where(sb, 0, np.clip(nr, 0, 1))
ao = np.ones(len(P3), np.float32)
for a in (.05, .12, .25): ao -= .30*np.clip(a-scene(P3+N*a), 0, None)/a
ao = np.clip(ao, .12, 1)
dif = np.clip(N@L.astype(np.float32), 0, 1)*lit; amb = (.5+.5*N[:, 1])*ao; bac = np.clip(N@V(.85, .05, -.35), 0, 1)*ao
q = P3@R; ax = np.abs(q[:, 0])
val = np.clip(.74*dif+.24*amb+.05, 0, 1)
col = c.ramp(val, [(0, "#1d130d"), (.16, "#4a321f"), (.34, "#8a6440"), (.55, "#c39a66"), (.75, "#ebcb93"), (1, "#fff3d0")])
# goz kapagi cizgisi, kas, burun deligi, yanakta hafif kizillik
g = lambda v, w: np.exp(-(v/w)**2)
fr = (q[:, 2] > .7)*(mt == 0)
lash = g(q[:, 1]+.275-1.1*(ax-.34)**2, .018)*np.clip((.15-np.abs(ax-.35))*25, 0, 1)*fr
brow = g(q[:, 1]-.085+.5*(ax-.28)**2, .032)*np.clip((ax-.08)*14, 0, 1)*np.clip((.52-ax)*9, 0, 1)*fr
nos = g(ax-.07, .036)*g(q[:, 1]+.545, .03)*(q[:, 2] > 1.1)*(mt == 0)
red = g(ax-.42, .2)*g(q[:, 1]+.5, .2)*fr+g(ax, .12)*g(q[:, 1]+.42, .12)*fr
for w, k, a in ((red, "#b5603c", .20), (brow, "#3a2617", .55), (lash, "#24130b", .9), (nos, "#24130b", .8)): col = col*(1-(w*a)[:, None])+np.array([int(k[i:i+2], 16) for i in (1, 3, 5)])/255*(w*a)[:, None]
# kabuk: boydan boya kahverengi serit
kb = np.zeros(len(P3))
for P in PIT:
    if P[5]:
        u = q-P[0]; i = nrm(u) < P[4]*1.3; th = np.mod(np.arctan2(u@P[3], u@P[2])+P[6], 2*np.pi); kb[i] = (.5+.5*np.sin(th*5+nrm(u)/P[5]*7))[i]
sc = c.ramp(val, [(0, "#1c1009"), (.3, "#7d5230"), (.6, "#d2a467"), (1, "#fff0c4")])*(1-.30*kb[:, None]*np.array([.6, .9, 1.1]))
bc = c.ramp(val*.8, [(0, "#0d0e10"), (.3, "#22231f"), (.65, "#4a4536"), (1, "#857a5c")])
col = np.where((mt == 1)[:, None], sc, np.where((mt == 2)[:, None], bc, col))
col += (bac**2)[:, None]*np.array([.20, .13, .045])*np.where(mt == 2, .5, 1)[:, None]   # ufuktan sicak yansima
im = np.zeros((len(o), 4)); im[hit, :3] = np.clip(col, 0, 1); im[hit, 3] = 1; im = im.reshape(*xs.shape, 4)
big = np.stack([zoom(im[..., i], Q, order=1, grid_mode=True, mode="nearest") for i in range(4)], -1); al = big[..., 3:]
c.px = c.px*(1-al)+big[..., :3]
c.mul(al[..., 0]*np.clip((c.Y-168)/60, 0, 1), .45)       # omuzlar golgeye karisir

# ---- baba ile cocuk: orta uzaklikta, el ele, golgeleri saga ----
S = lambda *p: c.stroke(list(p), smooth=False)
def man(x, y, k):
    j = lambda *p: tuple((x+a*k, y-b*k, w*k) for a, b, w in p)
    return np.maximum.reduce([S(*j((-1.3, 0, 1.5), (-.9, 7, 2.2))), S(*j((1.3, 0, 1.5), (.9, 7, 2.2))), S(*j((0, 7, 3.6), (0, 12.5, 4.4))), c.ellipse(x, y-16.6*k, 1.55*k, 2*k), S(*j((-2.2, 13, 1.5), (-2.7, 7.4, 1.2)))])
f1, f2 = man(243, 152, .92), man(251.5, 152.6, .56); hand = S((245.2, 140.4, 1.3), (247.4, 145.6, 1.1), (250.2, 145.8, .9))
for x, y, l, w in ((243, 152, 40, 2.6), (251.5, 152.6, 26, 1.7)): c.mul(c.blur(c.stroke([(x, y, w), (x+l, y-l*.10, w*.8)], smooth=False), .35)*np.clip(1.1-(c.X-x)/l, 0, 1), .35)
c.solid(np.maximum.reduce([f1, f2, hand]), [(0, "#14110f"), (.5, "#3d3324"), (.8, "#8a7046"), (1, "#e2c17c")], (-.7, -.4, .5), 1.6)
for x, y, r in ((243, 136.6, 1.2), (251.5, 143.2, .8)): c.fill(c.ellipse(x-.2, y, r, r*1.25), "#d9b27c", .8)
c.save("bureaucrat")
