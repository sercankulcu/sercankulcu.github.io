"""The Average Bureaucrat (1930) uzerine: one egilmis dev kel bas, tepesinde kabuklu iki yarik oyuk, uzun biyik, ciplak gogus; ufukta renkli kayalar, kara golge, minik baba ile cocuk."""
import numpy as np
from scipy.ndimage import zoom
from kit import Canvas, SS, curve
c = Canvas(280, 232, seed=11); HZ = 104
L = np.array([.42, .50, .76]); L /= np.linalg.norm(L)

# ---- gok: ustte yesil, ufukta sari ----
wv = (c.noise(7, 80)-.5)*16
c.fill(np.ones_like(c.X), c.ramp((c.Y+wv)/HZ, [(0, "#2f6f63"), (.25, "#5f9a70"), (.48, "#93a855"), (.70, "#c3a934"), (.88, "#e6bc4a"), (1, "#f2d488")]))
# ---- ova ----
c.vgrad(HZ, 232, [(0, "#e0b877"), (.06, "#cf9a48"), (.25, "#b8812f"), (.6, "#8a5f25"), (1, "#5c401c")])
c.px *= 1+((c.noise(.8, 14)-.5)*.08*(c.Y > HZ)+(c.noise(2.4, 40)-.5)*.14*(c.Y > HZ))[..., None]
c.fill(c.blur(((c.Y > HZ-1) & (c.Y < HZ+1)).astype(float), 1.0), "#f2d08a", .5)

# ---- ufukta renkli kayalar: yuzeyli, catlakli ----
def rock(top, base, st, seed):
    r = np.random.default_rng(seed); x0, x1 = top[0][0], top[-1][0]; m = c.poly(list(top)+[(x1, base), (x0, base)])
    c.mul(c.blur(c.poly([(x0-26, base+1), (x0, base-3), (x1, base-1), (x1-4, base+3.5), (x0-16, base+4)]), .8)*(c.Y > HZ-1), .45)
    z = np.full_like(c.X, 1e9)                        # yontulmus yuzler: duzlemlerin en alcagi
    for i in range(26): a, b = r.normal(0, .75, 2); px, py = r.uniform(x0, x1), r.uniform(min(q[1] for q in top), base); z = np.minimum(z, 9+a*(c.X-px)+b*(c.Y-py)+r.uniform(-2, 2))
    z = c.blur(z, .3)+c.noise(2.2, 1.6)*4.5+c.noise(.9, .7)*.7; c.fill(m, c.ramp(np.clip(c.light(z, (.62, -.6, .5))*.6+.34, 0, 1), st))
rock([(150, 104), (163, 100), (176, 97.5), (196, 95), (214, 97), (232, 99), (252, 98), (281, 101)], 106, [(0, "#4a3a34"), (.5, "#a08c78"), (.8, "#d6c8a8"), (1, "#f4ead0")], 5)
rock([(6, 106), (8, 97), (12, 93), (13, 85), (19, 83), (23, 77), (26, 78), (27, 84), (32, 87), (33, 96), (38, 100), (40, 106)], 108, [(0, "#3a1c0c"), (.4, "#8c4a18"), (.7, "#cf8226"), (1, "#f6c45c")], 3)
rock([(37, 107), (42, 98), (47, 97), (54, 89), (61, 86), (66, 91), (72, 92), (77, 86), (88, 84), (97, 87), (100, 95), (104, 98), (107, 107)], 108.5, [(0, "#16332f"), (.35, "#3f7a72"), (.6, "#7fb8a4"), (.8, "#c9b45c"), (1, "#f2e4a4")], 8)

# ---- kara golge: basin ve omzun ova uzerindeki gölgesi, sola dogru ----
sh = c.poly([(170, 240), (-20, 240), (-20, 150), (-6, 134), (18, 124), (44, 120), (70, 123), (86, 133), (92, 146), (106, 156), (150, 160)], True)
c.fill(c.blur(sh, 2.6)*(c.Y > HZ), "#0d1012", .95)

# ---- uc boyutlu govde: uzaklik fonksiyonu ile isin yurutme ----
CX, CY, K, Q = 172, 98, 47, 2          # merkez, olcek, ag seyreltme
yaw, pit, rol = np.radians((-24, 35, 10))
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
CR_O, CR_R = V(0, .42, -.14), V(.96, 1.10, 1.16)
# iki yarik oyuk: ekrandaki yon, yari boy, yari en, egim, kabuklar (kayma, boy, donus)
PIT = []
for x, y, a, b, deg, shs in ((.16, .52, .42, .20, 14, ((-.13, .20, .6), (.20, .145, 3.4))), (-.10, .02, .38, .165, -8, ((.04, .165, 2.0),))):
    d = R.T@V(x, y, np.sqrt(1-x*x-y*y)); p = d/nrm(d/CR_R)+CR_O; n = (p-CR_O)/CR_R**2; n /= nrm(n)
    t = R.T@V(np.cos(np.radians(deg)), np.sin(np.radians(deg)), 0); t = t-n*(t@n); t /= nrm(t); PIT.append((p.astype(np.float32), n, t, np.cross(n, t), a, b, shs))
def shell(p, P):
    """Helezon boru: her sarim disa dogru buyur, ortasi yuksek."""
    o, n, t, b, ra, rb, shs = P; out = np.full(len(p), 9., np.float32); g = .165
    for du, s, tw in shs:
        q = p-(o-n*rb*.62+t*du); u, v, h = q@t, q@b, q@n; th = np.mod(np.arctan2(v, u)+tw, 2*np.pi); rr = np.hypot(u, v)
        for k in range(4):
            ph = th+2*np.pi*k; A = s*.66*np.exp(g*(np.minimum(ph, 19.8)-19.8)); d = np.hypot(rr-A, h-(s-A)*.75)-A*.50; out = np.where(ph < 2*np.pi*3.15, np.minimum(out, d), out)
        out = np.minimum(out, np.sqrt(u*u+v*v+(h-s*.6)**2)-s*.10)
    return out
MU = [((.03, -.52, 1.17), .085), ((.20, -.555, 1.18), .140), ((.42, -.66, 1.08), .165), ((.68, -.83, .93), .140), ((.93, -1.01, .80), .105), ((1.18, -1.10, .70), .068), ((1.44, -1.06, .64), .012)]
BW = [((.10, .015, 1.05), .045), ((.24, .075, 1.045), .075), ((.42, .085, .96), .065), ((.58, .02, .84), .035), ((.70, -.08, .74), .010)]
def smooth(C, n): p = curve([(*a, r) for a, r in C], False, n); return [(tuple(q[:3]), float(max(q[3], .008))) for q in p]
MU, BW = smooth(MU, 3), smooth(BW, 2)
def lock(m, C, cnt, amp, k):
    """Zincir boyunca incelen kil demeti; teller eksene kosut oluklar."""
    P_ = np.array([a for a, _ in C], np.float32); o = P_.mean(0); far = nrm(m-o)-nrm(P_-o).max()-.18; i = far < .90
    if not i.all():
        d = np.maximum(far, .90); g = np.zeros(len(m), np.float32)
        if i.any(): d[i], g[i] = lock(m[i], C, cnt, amp, k)
        return d, g
    d = np.full(len(m), 9., np.float32); g = np.zeros(len(m), np.float32); L_ = 0.
    for (a, r0), (b, r1) in zip(C[:-1], C[1:]):
        a, b = V(*a), V(*b); v = b-a; h = np.clip(((m-a)@v)/(v@v), 0, 1); e = m-a-h[:, None]*v; u = v/nrm(v); n1 = np.cross(u, V(0, 0, 1)); n1 /= nrm(n1); n2 = np.cross(u, n1); r = r0+(r1-r0)*h
        q = nrm(e)-r; an = np.arctan2(e@n1, e@n2); g = np.where(q < d, np.sin(cnt*an+3.5*(L_+h*nrm(v)))+.7*np.sin(cnt*2.3*an+1-5*(L_+h*nrm(v))), g); d = mn(d, q, k); L_ += nrm(v)
    return d-amp*g*np.exp(-np.maximum(d, 0)/.02), g
def hair(p, tone=False):
    m = np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], -1); d1, g1 = lock(m, MU, 9, .007, .015); d2, g2 = lock(m, BW, 6, .007, .015)
    return np.where(d1 < d2, g1, g2) if tone else np.minimum(d1, d2)
def skin(p):
    q = p; ax = np.abs(q[:, 0]); m = np.stack([ax, q[:, 1], q[:, 2]], -1)
    d = ell(q, CR_O, CR_R)
    d = mn(d, ell(q, (0, -.40, .40), (.60, .80, .70)), .35)
    d = mn(d, ell(m, (.36, -.46, .74), (.26, .24, .24)), .24)                 # elmacik
    d = mn(d, ell(q, (0, -1.02, .84), (.32, .22, .28)), .22)                   # cene
    d = mx(d, -(nrm(m-V(.29, -.13, 1.20))-.20), .12)                          # goz cukuru
    d = mn(d, cap(m, (.07, .06, .99), (.50, .05, .80), .080, .05), .12)       # kas cikintisi
    lid = ell(m, (.285, -.165, .965), (.165, .125, .15)); d = mn(d, lid, .03)  # inik goz kapagi
    d = mn(d, cap(m, (.17, -.27, .99), (.38, -.27, .93), .035, .025), .05)      # goz alti
    d = mn(d, cap(q, (0, .02, 1.02), (0, -.24, 1.17), .062, .078), .14)
    d = mn(d, cap(q, (0, -.22, 1.16), (0, -.40, 1.27), .078, .105), .10)       # burun
    d = mn(d, ell(m, (.10, -.40, 1.16), (.070, .065, .10)), .05)
    f = np.exp(-(ax/.42)**2)*np.clip((q[:, 2]-.55)*4, 0, 1)
    for y0 in (.27, .37): d = d+.010*f*np.exp(-((q[:, 1]-y0+.12*ax*ax)/.022)**2)
    return d
def pits(d, p):
    for o, n, t, b, ra, rb, _ in PIT:
        q = p-(o-n*rb*.02); u = np.stack([q@t/ra, q@b/rb, q@n/(rb*1.25)], -1); a = nrm(u); g = nrm(u/V(ra, rb, rb*1.25)); d = mx(d, -(a*(a-1)/np.maximum(g, 1e-3)), .035)
    return d
def body(p):
    b = ell(p, (-.10, -2.55, -.62), (1.42, 1.35, .82))
    b = mn(b, cap(p, (-1.25, -1.42, -.62), (1.10, -1.36, -.72), .44, .44), .45)           # omuz kusagi
    for x, s in ((-1.46, -1), (1.32, 1)):
        b = mn(b, ell(p, (x, -1.52, -.62), (.52, .50, .50)), .28); b = mn(b, cap(p, (x+s*.10, -1.7, -.62), (x+s*.36, -3.6, -.50), .43, .36), .16)
    for x in (-.68, .52): b = mn(b, ell(p, (x, -2.05, -.16), (.74, .46, .32)), .42)       # gogus
    for x, s in ((-.16, -1), (.02, 1)): b = mn(b, cap(p, (x, -1.50, -.02), (x+s*1.10, -1.24, -.28), .045, .05), .12)      # koprucuk kemigi
    b = b+.05*np.exp(-((p[:, 0]+.07)/.10)**2)*np.clip((-1.75-p[:, 1])*2, 0, 1)*(p[:, 2] > -.2)
    return b
def scene(p, mat=False):
    q = p@R; s = pits(skin(q), q); bd = body(p); nk = cap(p, (.0, -.62, -.55), (-.04, -1.45, -.72), .55, .66); bd = mn(bd, nk, .30); s = mn(s, bd, .16)
    k = np.full(len(p), 9., np.float32)
    for P in PIT:
        far = nrm(q-P[0])-P[4]*1.3; i = far < .08; e = np.maximum(far, .08); e[i] = shell(q[i], P); k = np.minimum(k, e)
    h = hair(q)*.75; d = np.minimum(np.minimum(s, k), h)
    return (d, np.argmin(np.stack([s, k, h]), 0)) if mat else d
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
dif = np.clip(N@L.astype(np.float32), 0, 1)*lit; amb = (.5+.5*N[:, 1])*ao; bac = np.clip(N@V(-.80, .15, -.35), 0, 1)*ao
q = P3@R; ax = np.abs(q[:, 0])
val = np.clip(.76*dif+.22*amb+.04, 0, 1)
hot = c.ramp(val, [(0, "#1f150a"), (.16, "#4d3714"), (.34, "#8a6826"), (.55, "#c79c3c"), (.75, "#efcb62"), (1, "#fff0b0")])      # basta sari isik
cool = c.ramp(val, [(0, "#17170f"), (.16, "#3a3b24"), (.34, "#6b6b42"), (.55, "#9d9c66"), (.75, "#cbc68c"), (1, "#f2edbe")])      # govdede yesilimsi
wb = np.clip((-.55-P3[:, 1])/.7, 0, 1)[:, None]; col = hot*(1-wb)+cool*wb
g = lambda v, w: np.exp(-(v/w)**2)
fr = (q[:, 2] > .7)*(mt == 0)
lash = g(q[:, 1]+.235-1.0*(ax-.285)**2, .018)*np.clip((.14-np.abs(ax-.285))*25, 0, 1)*fr
nos = g(ax-.055, .032)*g(q[:, 1]+.475, .03)*(q[:, 2] > 1.1)*(mt == 0)
red = g(ax-.38, .16)*g(q[:, 1]+.42, .16)*fr+g(ax, .10)*g(q[:, 1]+.40, .10)*fr
for w, k, a in ((red, "#b5603c", .20), (lash, "#20130a", .95), (nos, "#24130b", .8)): col = col*(1-(w*a)[:, None])+np.array([int(k[i:i+2], 16) for i in (1, 3, 5)])/255*(w*a)[:, None]
kb = np.zeros(len(P3))
for P in PIT: u = q-P[0]; i = nrm(u) < P[4]*1.3; kb[i] = (.5+.5*np.sin(np.arctan2(u@P[3], u@P[2])*6+nrm(u)*40))[i]
sc = c.ramp(val, [(0, "#1c1009"), (.3, "#7d5230"), (.6, "#dcb88a"), (1, "#fff6e0")])*(1-.34*kb[:, None]*np.array([.5, .9, 1.0]))
hs = np.zeros(len(q)); hs[mt == 2] = .06+.05*hair(q[mt == 2], True)
hc = c.ramp(np.clip(val*1.05-.06+hs-.06, 0, 1), [(0, "#0f0d08"), (.3, "#3a321c"), (.6, "#7c6d3e"), (.85, "#b9a766"), (1, "#e2d496")])
col = np.where((mt == 1)[:, None], sc, np.where((mt == 2)[:, None], hc, col))
col += (bac**2)[:, None]*np.array([.16, .12, .05])
im = np.zeros((len(o), 4)); im[hit, :3] = np.clip(col, 0, 1); im[hit, 3] = 1; im = im.reshape(*xs.shape, 4)
big = np.stack([zoom(im[..., i], Q, order=1, grid_mode=True, mode="nearest") for i in range(4)], -1); al = big[..., 3:]
c.px = c.px*(1-al)+big[..., :3]

# ---- baba ile cocuk: cok uzakta, el ele ----
S = lambda *p: c.stroke(list(p), smooth=False)
def man(x, y, k):
    j = lambda *p: tuple((x+a*k, y-b*k, w*k) for a, b, w in p)
    return np.maximum.reduce([S(*j((-1.3, 0, 1.7), (-.9, 7, 2.4))), S(*j((1.3, 0, 1.7), (.9, 7, 2.4))), S(*j((0, 7, 3.8), (0, 12.5, 4.4))), c.ellipse(x, y-16.6*k, 1.7*k, 2.1*k), S(*j((2.2, 13, 1.5), (2.7, 7.4, 1.2)))])
f1, f2 = man(258, 119, .50), man(252.6, 119.4, .31); hand = S((257, 112.8, .8), (255.6, 115.6, .7), (253.4, 115.8, .6))
for x, y, l, w in ((258, 119, 20, 1.7), (252.6, 119.4, 12, 1.1)): c.mul(c.blur(c.stroke([(x, y, w), (x-l, y+l*.10, w*.8)], smooth=False), .3)*np.clip(1.1-(x-c.X)/l, 0, 1), .4)
c.fill(np.maximum.reduce([f1, f2, hand]), "#33261a")
c.save("bureaucrat")
