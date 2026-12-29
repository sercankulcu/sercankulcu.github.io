"""Lobster Telephone (1938) uzerine: siyah cevirmeli telefon, ahizesi alci istakoz. Uc boyutlu yuzeyler; bakis acisi, durus ve kiskaclar bizim."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator as PI
from scipy.ndimage import gaussian_filter, map_coordinates
from kit import Canvas, curve, rgb
c = Canvas(288, 216, seed=5); W, H = c.W, c.H; A = lambda *v: np.array(v, float)
unit = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def prof(d): return PI([k[0] for k in d], [k[1] for k in d])

# ---- kamera (cm, y yukari, z bize dogru) ----
az, el = np.radians(-24), np.radians(26); T0 = A(-1.7, 8.0, 0); DIST, F = 78, 2300
back = A(np.sin(az)*np.cos(el), np.sin(el), np.cos(az)*np.cos(el)); right = unit(np.cross(A(0, 1, 0), back)); up = np.cross(back, right); EYE = T0+back*DIST
def proj(P):
    q = P-EYE; d = -(q@back); return W*.5+(q@right)*F/d, H*.5-(q@up)*F/d, d
rng = np.random.default_rng(3); VOL = gaussian_filter(rng.random((64, 64, 64)), 1.1, mode="wrap"); VOL = np.clip((VOL-.5)/VOL.std()/5+.5, 0, 1)
def noise(P, f): return map_coordinates(VOL, (P.reshape(-1, 3)*f).T, order=1, mode="grid-wrap").reshape(P.shape[:-1])

ZB = np.full(W*H, 1e9, np.float32); NB, PB, CB = [np.zeros((W*H, 3), np.float32) for _ in range(3)]; GB = np.zeros(W*H, np.float32); CLOUD = []; ROLL = [np.radians(17)]   # istakoz bize dogru hafif yatik
def roll(P): q = P-A(0, 12.3, 0); k, m = np.cos(ROLL[0]), np.sin(ROLL[0]); return np.stack([q[..., 0], q[..., 1]*k-q[..., 2]*m+12.3, q[..., 2]*k+q[..., 1]*m], -1)
def surf(fn, color, gloss, out=None, mask=None, step=.62):
    """fn(u,v) -> (...,3) nokta; renk color(u,v,P,n); normal disari bakar (out: ic nokta fonksiyonu)."""
    f0, o0 = fn, out; fn = lambda u, v: roll(f0(u, v)); out = lambda u, v: roll(o0(u, v))
    g = np.linspace(0, 1, 40); U, V = np.meshgrid(g, g, indexing="ij"); x, y, _ = proj(fn(U, V))
    nu = int(np.hypot(np.diff(x, axis=0), np.diff(y, axis=0)).max()*39/step)+8; nv = int(np.hypot(np.diff(x, axis=1), np.diff(y, axis=1)).max()*39/step)+8
    U, V = np.meshgrid(np.linspace(0, 1, min(nu, 2600)), np.linspace(0, 1, min(nv, 2600)), indexing="ij"); P = fn(U, V)
    n = unit(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)))
    n = n*np.where(((P-out(U, V))*n).sum(-1, keepdims=True) < 0, -1, 1)
    col = color(U, V, P, n) if callable(color) else np.broadcast_to(rgb(color), P.shape)
    P, n, col = P.reshape(-1, 3), n.reshape(-1, 3), np.asarray(col).reshape(-1, 3)
    if mask is not None: k = mask(U, V).ravel(); P, n, col = P[k], n[k], col[k]
    CLOUD.append(P[rng.integers(0, len(P), len(P)//18+400)].astype(np.float32))
    x, y, d = proj(P); xi, yi = np.round(x).astype(int), np.round(y).astype(int); ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
    idx = (yi*W+xi)[ok]; P, n, col, d = P[ok], n[ok], col[ok], d[ok]; o = np.argsort(-d)
    w = np.full(W*H, -1); w[idx[o]] = o; hit = np.nonzero(w >= 0)[0]; w = w[hit]; near = d[w] < ZB[hit]; hit, w = hit[near], w[near]
    ZB[hit] = d[w]; NB[hit] = n[w]; PB[hit] = P[w]; CB[hit] = col[w]; GB[hit] = gloss

def tube(pts, color, gloss=.5, hint=(.1, 1, .05)):
    """pts: (x,y,z,r) egri boyunca boru, uclari yuvarlak."""
    q = curve(pts, False, 16); s = np.linspace(0, 1, len(q)); tn = unit(np.gradient(q[:, :3], axis=0)); L = np.linalg.norm(np.diff(q[:, :3], axis=0), axis=1).sum()
    sm = lambda a, t: np.stack([np.interp(t, s, a[:, i]) for i in range(a.shape[1])], -1)
    def cen(u, v): return sm(q[:, :3], u)
    def fn(u, v):
        C, t = sm(q, u), unit(sm(tn, u)); a = unit(np.cross(t, A(*hint))); b = np.cross(a, t); r = np.maximum(C[..., 3:], .005)
        e = np.minimum(u, 1-u)[..., None]*L/r; r = r*np.sqrt(np.clip(1-(1-np.clip(e, 0, 1))**2, 1e-4, 1))
        th = v[..., None]*2*np.pi; return C[..., :3]+a*np.cos(th)*r+b*np.sin(th)*r
    surf(fn, color, gloss, cen)
def plate(o, d, lat, L, lo, hi, th, color, gloss=.5, bend=0., bumpy=None):
    """Yassi parca: d boyunca, lat yonunde lo..hi kenarlari arasinda, kalinlik th."""
    d, lat = unit(A(*d)), A(*lat); lat = unit(lat-d*(lat@d)); n = np.cross(lat, d); n = n*(1 if n[1] >= 0 else -1); lo, hi, th = prof(lo), prof(hi), prof(th)
    def cen(u, v): return A(*o)+d*(u*L)[..., None]-n*(bend*u*u)[..., None]+lat*((lo(u)+hi(u))/2)[..., None]
    def fn(u, v):
        t = v*2*np.pi; z = np.sin(t)*th(u)
        if bumpy is not None: z = z+np.sign(np.sin(t))*np.abs(np.sin(t))**.5*bumpy(u, np.cos(t))
        return cen(u, v)+lat*((hi(u)-lo(u))/2*np.cos(t))[..., None]+n*z[..., None]
    surf(fn, color, gloss, cen)

# ---- istakoz boyasi ----
def shell(tone=1., pale=0.):
    def f(u, v, P, n):
        a = noise(P, 1.7); b = noise(P+9, 5.5); g = noise(P+3, 14); k = np.clip(.50+(a-.5)*.9+(b-.5)*.5-pale, 0, 1)
        col = c.ramp(k, [(0, "#f08a4c"), (.35, "#e2562a"), (.65, "#cf3a1c"), (1, "#a32414")])
        under = np.clip(-n[..., 1]*.9-.05, 0, 1)[..., None]*.5; col = col*(1-under)+rgb("#ee9a62")*under
        return col*(tone*(.93+.14*g))[..., None]
    return f
SH = shell()
# ---- govde: omurga egrisi, ust yone bakan kesit ----
sp = curve([(-10.4, 13.5), (-7, 13.65), (-3, 13.6), (1, 13.5), (4.5, 13.3), (7.5, 13.0), (10, 12.5), (12.2, 11.8), (14.4, 10.9), (16.4, 9.9)], False, 40); sl = np.r_[0, np.cumsum(np.hypot(*np.diff(sp, axis=0).T))]
def spine(s): return np.stack([np.interp(s, sl, sp[:, 0]), np.interp(s, sl, sp[:, 1]), 0*s], -1)
def frame(s): t = unit(spine(s+.4)-spine(s-.4)); return t, np.stack([-t[..., 1], t[..., 0], 0*s], -1)
def ring(s, th, w, h, hb):
    t, n = frame(s); y = np.sin(th); return spine(s)+A(0, 0, 1)*(np.cos(th)*w)[..., None]+n*np.where(y > 0, y*h, y*hb)[..., None]
CW = prof([(1.1, .1), (1.8, .55), (2.7, 1.12), (4, 1.62), (6, 2.02), (8.2, 2.22), (9.8, 2.1), (10.4, 1.85)]); CHH = prof([(1.1, .1), (1.8, .5), (2.7, .95), (4, 1.45), (6, 1.9), (8.2, 2.1), (9.8, 2.0), (10.4, 1.7)])
def carap(u, v):
    s = 1.1+u*9.25; th = v*2*np.pi; y = np.sin(th); gr = 6.6-1.7*np.abs(np.cos(th))**1.5
    k = 1-.10*np.exp(-((s-gr)/.17)**2)*(y > -.2)-.05*np.exp(-((s-9.75)/.09)**2)-.02*np.exp(-((np.abs(th-np.pi/2))/.03)**2)*(s > gr)
    return ring(s, th, CW(s)*k, CHH(s)*k, CHH(s)*.8)
surf(carap, SH, .55, lambda u, v: spine(1.1+u*9.25))
tube([(-10.6, 14.25, 0, .05), (-9.6, 14.3, 0, .17), (-8.2, 14.45, 0, .32), (-6.4, 14.75, 0, .5)], SH, .5)   # burun dikeni
for z in (-1, 1):
    tube([(-8.4, 14.15, .62*z, .16), (-8.9, 14.35, .95*z, .19), (-9.1, 14.45, 1.12*z, .2)], shell(.85), .4); tube([(-9.0, 14.5, 1.1*z, .31), (-9.35, 14.6, 1.27*z, .31)], "#0c0909", 1.)
    for i in range(3): x = -9.4+i*.75; tube([(x+.35, 14.45+i*.07, .16*z, .10), (x, 14.75+i*.07, .30*z, .03)], SH, .4)
# karin bogumlari: her biri bir sonrakinin ustune biner
s0 = 10.0; SEG = []
for i in range(6):
    ln = 1.42 if i < 5 else 1.75; SEG.append((s0, ln, 2.06-.115*i)); s0 += ln
for i, (a, ln, w) in enumerate(SEG):
    def seg(u, v, a=a, ln=ln, w=w):
        s = a+u*(ln+.22); th = v*2*np.pi; k = .84+.20*np.clip(u/.5, 0, 1)**.7-.045*np.exp(-((u-.36)/.05)**2); k = np.where(u > .93, k*(1-.6*((u-.93)/.07)**2), k)
        return ring(s, th, w*k, w*.93*k, w*.5)
    surf(seg, SH, .55, lambda u, v, a=a, ln=ln: spine(a+u*ln))
    t, n = frame(np.array(a+ln*.62)); b = spine(np.array(a+ln*.62))
    for z in (-1, 1):   # yan plakalar
        if i < 5: plate(b+A(0, 0, z*w*.93)-n*.15, -n+t*.42+A(0, 0, z*.16), t, 1.75-.1*i, [(0, -.6), (.4, -.62), (1, -.04)], [(0, .55), (.4, .5), (1, .04)], [(0, .2), (.5, .17), (1, .03)], shell(.98, .08), .5)
# kuyruk yelpazesi
sE = s0-.1; t, n = frame(np.array(sE)); b = spine(np.array(sE)); rib = lambda u, x: .05*np.sin(x*13)*np.clip(u*2-.3, 0, 1)
def fan(ang, off, L, wd, dy, tone):
    a = np.radians(ang); d = t*np.cos(a)+A(0, 0, 1)*np.sin(a); l = A(0, 0, 1)*np.cos(a)-t*np.sin(a)
    plate(b+A(0, 0, off)+n*dy, d, l, L, [(0, -.32), (.3, -.75*wd), (.72, -wd), (.93, -.72*wd), (1, -.25*wd)], [(0, .32), (.3, .75*wd), (.72, wd), (.93, .72*wd), (1, .25*wd)], [(0, .32), (.5, .2), (.9, .1), (1, .03)], shell(tone, .06), .5, -.6, rib)
for z in (-1, 1): fan(62*z, .9*z, 4.2, 1.35, .0, .86); fan(32*z, .55*z, 4.5, 1.25, .16, .97)
fan(0, 0, 4.2, 1.05, .36, 1.06)

# ---- bacaklar ----
for z in (1, -1):
    for i, (x, dx) in enumerate([(-4.6, -1.7), (-3.1, -.7), (-1.6, .7), (-.1, 1.9)]):
        q = [(x, 12.5, 1.5*z, .34), (x+dx*.35, 12.75, 3.2*z, .36), (x+dx*.8, 12.5, 4.55*z, .30)]; r = [(x+dx*.8, 12.5, 4.55*z, .31), (x+dx*1.05, 11.6, 5.0*z, .25), (x+dx*1.1, 10.75, 4.95*z, .22)]; e = [(x+dx*1.1, 10.75, 4.95*z, .22), (x+dx*1.05, 9.95, 5.1*z, .15), (x+dx*1.0, 9.5, 5.4*z, .04)]
        for p in (q, r, e): tube(p, shell(1., .1), .5)
# ---- kiskaclar ----
def arm(z, el1, ca, tip, lat, Lc, wc, fat, teeth, bend, gape):
    el1, ca, tip, lat = A(*el1), A(*ca), A(*tip), A(*lat); tp = lambda p, r: tuple(p)+(r,)
    tube([(-4.6, 12.4, 1.3*z, .55), tp((A(-4.6, 12.4, 1.3*z)+el1)/2+A(0, .15, 0), .62), tp(el1, .72)], SH, .5)
    tube([tp(el1, .52), tp(el1*.55+ca*.45+A(0, .1, 0), .82), tp(el1*.2+ca*.8+A(0, .1, 0), .92), tp(ca, .70)], SH, .5)
    d = unit(tip-ca); o = ca+d*.5; tube([tp(ca-d*.35, .55), tp(ca+d*.25, .88), tp(o+d*.45, 1.08), tp(o+d*1.15, .80)], shell(.95), .55)
    for k in (-.5, .3): tube([tp(o+A(0, .8, k), .17), tp(o+A(-.35, 1.25, k*1.3), .03)], SH, .4)
    p = o+d*1.0; lat = unit(lat-d*(lat@d)); up_ = lambda pts: [(a, y*wc) for a, y in pts]
    saw = [(a, .05*(-1)**j) for j, a in enumerate(np.linspace(.56, .92, teeth))]
    inner = [(0, .30), (.14, .66), (.34, .82), (.46, .78), (.52, .20)]+[(a, -.06-(a-.56)*.30+e) for a, e in saw]+[(1, .06)]
    plate(p, d, lat, Lc, up_([(0, -.32), (.12, -.72), (.36, -1.0), (.62, -.92), (.84, -.58), (1, -.02)]), up_(inner), [(0, .5), (.2, fat), (.42, fat*1.02), (.62, fat*.72), (.85, fat*.45), (1, .08)], SH, .6, bend)
    g = np.radians(gape); d2 = d*np.cos(g)+lat*np.sin(g); l2 = lat*np.cos(g)-d*np.sin(g)   # oynar parmak
    j = [(a, .05*(-1)**i) for i, a in enumerate(np.linspace(.18, .9, teeth))]
    plate(p+d*Lc*.40+lat*wc*.55, d2, l2, Lc*.62, up_([(0, -.25), (.1, -.22)]+[(a, -.16+.10*np.sin(a*np.pi)-.15*a+e) for a, e in j]+[(1, -.42)]), up_([(0, .22), (.14, .42), (.4, .50), (.7, .28), (.9, -.08), (1, -.36)]), [(0, fat*.6), (.2, fat*.68), (.6, fat*.5), (.88, fat*.3), (1, .06)], shell(.95), .6, bend*.4)
arm(-1, (-5.9, 12.9, -3.6), (-8.3, 14.2, -5.4), (-14.8, 17.6, -6.4), (.62, .75, .35), 8.0, 1.65, .85, 9, .3, 20)   # uzaktaki, kalkik
arm(1, (-5.8, 12.6, 3.7), (-8.4, 12.7, 5.2), (-17, 12.6, 6.4), (.0, .30, -1.), 8.8, 2.1, 1.15, 7, .6, 13)
# ---- antenler ----
for z in (1, -1):
    tube([(-8.7, 13.7, .7*z, .30), (-9.7, 13.8, 1.1*z, .30), (-10.5, 14.0, 1.35*z, .22)], SH, .5)
    tube([(-10.4, 14.0, 1.35*z, .19), (-11.6, 15.2+.3*z, 1.8*z, .16), (-10.8, 17.2+.5*z, 2.1*z, .15), (-7, 18.6+1.1*z, 2.2*z, .14), (-1, 19.0+1.3*z, 2.3*z, .125), (4, 18.3+1.1*z, 2.5*z, .11), (8.5-z, 16.9+.9*z, 2.8*z, .08)], SH, .4)
    for k in (0, 1): tube([(-9.8, 14.0, .3*z, .12), (-11.2, 14.3+.3*k, .55*z, .10), (-12.8, 14.3+1.0*k, (.8+.3*k)*z, .05)], SH, .4)

# ---- telefon: siyah bakalit govde ----
ROLL[0] = 0.; BK = "#141213"
HX = prof([(0, 7.5), (.25, 7.75), (1.5, 7.75), (1.75, 7.55), (2.0, 7.35), (3.2, 6.7), (5, 5.95), (7, 5.45), (8.6, 5.2), (9.1, 5.0), (9.3, 4.5)]); HF = prof([(0, 8.2), (.25, 8.45), (1.5, 8.45), (1.75, 8.25), (2.0, 8.0), (3.2, 6.95), (5, 5.3), (7, 3.75), (8.6, 2.95), (9.1, 2.7), (9.3, 2.2)]); HB = prof([(0, 7.2), (.25, 7.4), (1.5, 7.4), (1.75, 7.2), (2, 7), (3.2, 5.9), (5, 4.4), (7, 3.3), (8.6, 2.9), (9.1, 2.7), (9.3, 2.2)])
def sq(th, n): k = (np.abs(np.cos(th))**n+np.abs(np.sin(th))**n)**(-1/n); return np.cos(th)*k, np.sin(th)*k
def body(u, v): y = u*9.3; a, b = sq(v*2*np.pi, 7); return np.stack([a*HX(y), y, b*np.where(b > 0, HF(y), HB(y))], -1)
surf(body, BK, 2., lambda u, v: np.stack([0*u, u*9.3-.4, 0*u], -1), step=.5)
def lid(u, v): a, b = sq(v*2*np.pi, 7); return np.stack([a*4.5*u, 9.3+0*u, b*2.2*u], -1)
surf(lid, BK, 2., lambda u, v: 0*lid(u, v))
def neck(u, v): a, b = sq(v*2*np.pi, 5); r = 1-.12*np.sin(u*np.pi); return np.stack([a*4.1*r, 9.2+u*1.5, b*1.7*r], -1)
surf(neck, BK, 2., lambda u, v: np.stack([0*u, 9.2+u*1.5, 0*u], -1))
for x in (-3.9, 3.9):   # ahize catallari
    tube([(x, 13.3, 3.0, .42), (x, 12.2, 2.9, .5), (x, 11.0, 2.0, .62), (x, 10.75, 0, .7), (x, 11.0, -2.0, .62), (x, 12.2, -2.9, .5), (x, 13.3, -3.0, .42)], BK, 2., (1, .05, .02))
# kadran: on yuzun egiminde
yc = 4.9; dn = unit(A(0, 1.0, 1.12)); ex = A(1, 0, 0); du = np.cross(dn, ex); O = A(0, yc, float(HF(yc)))+dn*.05
def disc(r, h, th): return O+dn*(np.zeros_like(r)+h)[..., None]+ex*(r*np.cos(th))[..., None]+du*(r*np.sin(th))[..., None]
ins = lambda u, v: disc(0*u, -3., 0*u)
def cyl(r0, h0, r1, h1, col, gl): surf(lambda u, v: disc(r0+(r1-r0)*u, h0+(h1-h0)*u, v*2*np.pi), col, gl, ins)
R = 3.95; cyl(R+.35, -2.2, R+.35, .55, BK, 2.); cyl(R+.35, .55, R+.12, .72, "#8d8a84", 3.); cyl(R+.12, .72, R, .5, BK, 2.)
N = 1200; im = Image.new("RGB", (N, N), "#e6dec8"); g = ImageDraw.Draw(im); f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 150); RH, RR = .60, 2.98
HA = np.radians(60+30*np.arange(10))
for k, a in enumerate(HA): g.text((N/2+np.cos(a)*RR/R*N/2, N/2-np.sin(a)*RR/R*N/2), str((k+1) % 10), font=f, fill="#17130f", anchor="mm")
tex = np.asarray(im, float)/255
def dcol(u, v, P, n): r = u*R; t = v*2*np.pi; return tex[np.clip((N/2-r*np.sin(t)/R*N/2).astype(int), 0, N-1), np.clip((N/2+r*np.cos(t)/R*N/2).astype(int), 0, N-1)]
surf(lambda u, v: disc(u*R, .32, v*2*np.pi), dcol, .3, ins, step=.5)
def wm(u, v): r, t = u*3.75, v*2*np.pi; x, y = r*np.cos(t), r*np.sin(t); return np.min([np.hypot(x-RR*np.cos(a), y-RR*np.sin(a)) for a in HA], 0) > RH
surf(lambda u, v: disc(u*3.75, .52+.05*np.cos(u*1.5), v*2*np.pi), "#201f22", 3., ins, wm, .5)
for a in HA:   # delik kenarlari
    o = disc(np.array(RR), .5, np.array(a)); cs = lambda v: ex*np.cos(v*2*np.pi)[..., None]+du*np.sin(v*2*np.pi)[..., None]
    surf(lambda u, v, o=o: o+dn*((u-.5)*.12)[..., None]+cs(v)*(RH-.02+.10*u)[..., None], "#8a8784", 2., lambda u, v, o=o: o-dn*3+cs(v)*0)
cyl(1.62, .5, 1.5, .7, "#9b9790", 3.); surf(lambda u, v: disc(u*1.5, .68, v*2*np.pi), "#e6dec8", .3, ins)
sa = np.radians(-52); tube([tuple(disc(np.array(r), h, np.array(sa+q)))+(w,) for r, h, q, w in ((4.05, .85, -.02, .2), (3.4, .98, .02, .17), (2.75, .85, .08, .12))], "#c9c5bc", 3.)

# ---- zemin ----
sx, sy = np.meshgrid(np.arange(W), np.arange(H)); D = -back+right*((sx-W/2)/F)[..., None]+up*((H/2-sy)/F)[..., None]
obj = (ZB < 1e8).reshape(H, W); G = EYE+D*(-EYE[1]/np.minimum(D[..., 1], -1e-2))[..., None]
PX = np.where(obj[..., None], PB.reshape(H, W, 3), G); NR = unit(np.where(obj[..., None], NB.reshape(H, W, 3), A(0, 1, 0)))
VW = unit(EYE-PX); NR = np.where((NR*VW).sum(-1, keepdims=True) < 0, -NR, NR)

# ---- golge haritalari: yumusak ana isik ve gokyuzu ----
CL = np.concatenate(CLOUD); C0 = A(-2, 7, 0); print("nokta", len(CL))
def shade(l, res, bias):
    l = unit(l); a = unit(np.cross(l, A(.13, 0, 1))); b = np.cross(l, a); sc = res/46; q = CL-C0
    i = np.clip(((q@a)*sc+res/2).astype(int), 0, res-1); j = np.clip(((q@b)*sc+res/2).astype(int), 0, res-1); m = np.full(res*res, -1e9); np.maximum.at(m, j*res+i, q@l); m = m.reshape(res, res)
    q = PX[::2, ::2]+NR[::2, ::2]*bias-C0; u, v = ((q@a)*sc+res/2).astype(int), ((q@b)*sc+res/2).astype(int); k = (u > 1) & (u < res-2) & (v > 1) & (v < res-2); s = np.ones(u.shape)
    s[k] = m[v[k], u[k]] < (q@l)[k]+bias; return s
LK = unit(A(-.62, .95, .62)); key = np.zeros((H//2, W//2)); n1 = 40; e1 = unit(np.cross(LK, A(0, 1, 0))); e2 = np.cross(LK, e1)
for i in range(n1): r, t = .20*np.sqrt((i+.5)/n1), i*2.39996; key += shade(LK+e1*r*np.cos(t)+e2*r*np.sin(t), 420, .14)/n1
amb = 0*key; n2 = 64
for i in range(n2):
    y = 1-(i+.5)/n2*.97; t = i*2.39996; l = A(np.sqrt(1-y*y)*np.cos(t), y, np.sqrt(1-y*y)*np.sin(t)); amb += np.clip(NR[::2, ::2]@l, 0, 1)*shade(l, 240, .26)*2/n2
big = lambda m: gaussian_filter(m, .7).repeat(2, 0).repeat(2, 1)
key, amb = big(key), big(amb)

# ---- isiklandirma ----
nv = np.clip((NR*VW).sum(-1), 0, 1); ndl = np.clip(NR@LK, 0, 1); nh = np.clip((NR*unit(VW+LK)).sum(-1), 0, 1); base = np.where(obj[..., None], CB.reshape(H, W, 3), 0)**2.; gl = GB.reshape(H, W)
fill_ = np.clip(NR@unit(A(.9, .25, .5)), 0, 1)
E = (ndl*key*1.05)[..., None]*A(1.05, 1., .92)+(amb*.55)[..., None]*A(.92, .97, 1.05)+(fill_*.10)[..., None]*A(1, .9, .8)+(np.clip(-NR[..., 1], 0, 1)*.10)[..., None]*A(1, .93, .85)
RF = 2*nv[..., None]*NR-VW; fr = .045+.75*(1-nv)**5
box = lambda d, w: 1/(1+np.exp(-np.clip((RF@unit(d)-w)*26, -50, 50)))   # studyo isik kutulari
env = .10+.40*np.clip(RF[..., 1], 0, 1)**2+7*box(LK, .93)+2*box(A(.85, .35, .45), .93)+.7*box(A(-.95, .15, .1), .85)
occ = np.clip(amb*1.5+.12, 0, 1)
spec = np.where(gl >= 1, env*fr*np.where(gl >= 3, 2.2, 1.25)*occ, nh**55*.7*key*gl+env*fr*.32*occ)
lit = np.sqrt(np.clip(base*E+spec[..., None]*A(1, .98, .95), 0, 1.6)); lit = np.where(lit > .8, .8+.2*np.tanh((lit-.8)/.2), lit)
# duvar ve masa: tek parca, sade, sicak acik gri
bg = c.ramp(c.Y/216, [(0, "#a9a79f"), (.25, "#bdbab0"), (.48, "#cfcbbf"), (.62, "#d9d4c7"), (1, "#c3bcac")])
bg = bg*(1-.22*np.clip(np.hypot((c.X-120)/200, (c.Y-110)/170)-.45, 0, 1))[..., None]
gd = ~obj; bl = lambda m: gaussian_filter(m*gd, 5)/np.maximum(gaussian_filter(gd*1., 5), 1e-3)   # yalniz zemin icinde yumusat
gs = np.clip(.10+.90*(.52*bl(key)+.48*np.clip(bl(amb)/.98, 0, 1)**1.3), 0, 1)[..., None]
bg = bg*gs+rgb("#5d5148")*(1-gs)*.55
c.px = np.where(obj[..., None], lit, bg)
c.save("lobster", dither=.010)
