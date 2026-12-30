"""Portrait of Gala with Two Lamb Chops Balanced on Her Shoulder (c. 1934) uzerine: gunese donmus yuz, omuzda iki pirzola, arkada kurak avlu."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, map_coordinates, zoom
from kit import Canvas, SS, rgb
c = Canvas(288, 216, seed=9)
R = np.random.default_rng(4)

# ---- mesafe alani takimi (x sag, y yukari, z bize) ----
nz = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def rot(yaw=0, pitch=0, roll=0):
    a, b, g = np.radians([yaw, pitch, roll]); Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]]); return np.array([[np.cos(g), -np.sin(g), 0], [np.sin(g), np.cos(g), 0], [0, 0, 1]])@Ry@Rx
def ell(p, o, r):
    q = p-np.array(o); r = np.array(r); a = np.linalg.norm(q/r, axis=-1); b = np.linalg.norm(q/r**2, axis=-1); return a*(a-1)/np.maximum(b, 1e-6)
def cap(p, a, b, ra, rb=None):
    rb = ra if rb is None else rb; a, b = np.array(a, float), np.array(b, float); t = np.clip((p-a)@(b-a)/((b-a)@(b-a)), 0, 1); return np.linalg.norm(p-a-t[..., None]*(b-a), axis=-1)-(ra+(rb-ra)*t)
def un(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b+(a-b)*h-k*h*(1-h)
def cut(a, b, k): return -un(-a, b, k)
def sm(x, a, b): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def tex(h, w, sy, sx): n = gaussian_filter(R.random((h, w)), (sy, sx), mode="wrap"); return np.clip((n-n.mean())/(n.std()*5)+.5, 0, 1)
def look(T, y, x): return map_coordinates(T, [np.asarray(y) % 1*T.shape[0], np.asarray(x) % 1*T.shape[1]], order=1, mode="grid-wrap")
flat = lambda k: lambda p: np.tile(rgb(k), (len(p), 1))

class World:
    def __init__(s, eye, foc, cx, cy, key, ground=None): s.eye, s.foc, s.cx, s.cy, s.o, s.g = np.array(eye, float), foc, cx, cy, [], ground; s.key = nz(np.array(key, float))
    def add(s, fn, cen, rad, col, wrap=0., gloss=0.): s.o.append((fn, np.array(cen, float), rad, col, wrap, gloss))
    def dist(s, p, who=False):
        best = np.full(len(p), 9.); w = np.full(len(p), -1)
        for i, o in enumerate(s.o):
            b = np.linalg.norm(p-o[1], axis=-1)-o[2]; d = b.copy()+.05; m = (b < .2) & (b < best)
            if m.any(): d[m] = o[0](p[m])
            k = d < best; best[k] = d[k]; w[k] = i
        return (best, w) if who else best
    def render(s, c, keyc, amb, bounce, near, far, e, u0, soft, aos, fog=None, K=2):
        gy, gx = np.mgrid[0:c.h*K, 0:c.w*K]/K+.25; D = nz(np.stack([(gx-s.cx)/s.foc, -(gy-s.cy)/s.foc, -np.ones_like(gx)], -1).reshape(-1, 3))
        lim = np.full(len(D), float(far)); 
        if s.g is not None: dn = D[:, 1] < -1e-4; lim[dn] = np.minimum(1e4, -s.eye[1]/D[dn, 1])
        t = np.full(len(D), float(near)); live = np.arange(len(D)); hit = np.zeros(len(D), bool)
        for _ in range(130):
            d = s.dist(s.eye+D[live]*t[live, None]); t[live] += d*.8; h = d < e*.5; hit[live[h]] = True; live = live[~h & (t[live] < np.minimum(lim[live], far))]
            if not len(live): break
        gr = np.zeros(len(D), bool)
        if s.g is not None: gr = ~hit & (lim < 1e4) & (D[:, 1] < -1e-4); t[gr] = lim[gr]
        on = hit | gr; p = s.eye+D[on]*t[on, None]; isg = gr[on]; _, who = s.dist(p, True); who[isg] = -2
        n = nz(np.stack([s.dist(p+np.eye(3)[i]*e)-s.dist(p-np.eye(3)[i]*e) for i in range(3)], -1)); n[isg] = [0, 1, 0]
        al = np.zeros((len(p), 3)); wr = np.zeros(len(p)); gl = np.zeros(len(p))
        for i, o in enumerate(s.o):
            m = who == i
            if m.any(): al[m] = o[3](p[m]); wr[m], gl[m] = o[4], o[5]
        if isg.any(): al[isg] = s.g(p[isg])
        sh = np.ones(len(p)); u = u0
        for _ in range(30): sh = np.minimum(sh, np.clip(soft*s.dist(p+n*e*2+s.key*u)/u+.5, 0, 1)); u *= 1.2
        sh = sh*sh*(3-2*sh)
        at = 0 if s.g is not None else (1-sm(n@s.key, -.04, .16))*yuz(p); sh = np.where(wr > .2, sh*(1-at)+at, sh)          # tende donen yuzde keskin golge cizgisi olmasin
        ao = np.clip(1-sum(np.clip(h-s.dist(p+n*h), 0, 9)*w for h, w in aos), .25, 1)
        nl = n@s.key; k = np.clip((nl+wr)/(1+wr), 0, 1)
        ks = k[:, None]**np.where(wr[:, None] > .2, np.array([.88, 1.04, 1.12]), 1.)*sh[:, None]**np.where(wr[:, None] > 0, np.array([.72, 1.0, 1.12]), 1.)          # tende golge siniri kizil ve yumusak
        sky = .60+.40*n[:, 1]
        v = al*(ks*np.array(keyc)+(sky*ao)[:, None]*np.array(amb)+((.5-.5*n[:, 1])*ao)[:, None]*np.array(bounce))
        hv = nz(s.key-D[on]); v += (gl*sh*np.clip((n*hv).sum(-1), 0, 1)**38)[:, None]*np.array([1, .95, .85])
        v = np.where(v > .78, .78+.22*np.tanh((v-.78)/.22), v)
        if fog is not None: f = (1-np.exp(-np.maximum(t[on]-fog[1], 0)/fog[2]))[:, None]; v = v*(1-f)+rgb(fog[0])*f
        img = np.zeros((len(D), 3)); a = on.astype(float); img[on] = v
        a, img = a.reshape(gx.shape), img.reshape(gx.shape+(3,)); f = SS//K; A = np.clip(zoom(a, f, order=1), 0, 1); I = zoom(img*a[..., None], (f, f, 1), order=1)
        c.px = c.px*(1-A[..., None])+I; return A

# ---- gok ----
HZ = 134
c.vgrad(0, HZ+2, [(0, "#4d86a8"), (.3, "#7fabb6"), (.62, "#bccbb0"), (.86, "#eed99a"), (1, "#f8e4a4")])
c.fill(c.blur(np.clip((c.noise(3, 34)-.60)*2.6, 0, 1), .6)*(c.Y < HZ-14)*np.clip(c.Y/40, .3, 1), "#fff1cc", .42)

# ---- arka plan: yikik duvar, kirik kuyu, cemberli cocuk (metre) ----
T1, T2 = tex(256, 256, 2.2, 2.2), tex(256, 256, 7, 7)
def gcol(p):
    x, z = p[:, 0], p[:, 2]; far = np.clip(-z/60, 0, 1); v = .5+.55*(look(T2, z/9, x/14)-.5)*(1-far)+.45*(look(T1, z/2.2, x/3)-.5)*np.exp(z/14)
    return c.ramp(np.clip(v, 0, 1), [(0, "#a06e3e"), (.5, "#cf9c5c"), (1, "#eac78a")])
b = World((0, 1.25, 0), 400, 130, HZ, (-.62, .50, .52), gcol)
WO, WR = np.array([-5.6, 0, -21.]), rot(9)
top = PchipInterpolator([-6, -1.2, -1.0, -.5, -.35, .4, .55, 1.0, 1.15, 1.85, 1.97, 2.35, 2.5, 2.9, 3.05, 3.4, 3.5], [4.2, 4.2, 3.9, 3.95, 3.6, 3.7, 3.95, 3.85, 3.4, 3.25, 2.6, 2.5, 1.7, 1.55, .8, .6, .02])
def stones(x, y): r = np.floor(y/.30); u = x/.52+.5*(r % 2)+.13*np.sin(r*5.1); return np.minimum(abs(u % 1-.5)*-2+1, 9), abs(y/.30 % 1-.5)*-2+1, r, np.floor(u)
def bare(q): return sm(look(T2, q[:, 1]/7+.31, q[:, 0]/8+.1)+.30*(1-sm(top(q[:, 0])-q[:, 1], 0, .8)), .56, .62)
def wall(p):
    q = (p-WO)@WR; x, y = q[:, 0], q[:, 1]; j = .05*np.sin(x*17)+.04*np.sin(x*31+1)
    d = np.maximum(np.maximum(abs(q[:, 2])-.24, (y-top(x)-j)*.6), x-3.45); a, e, *_ = stones(x, y); br = bare(q)
    d = d+(br*(.018+.05*np.clip(.20-np.minimum(a*1.6, e), 0, .2)*3))*(q[:, 2] > 0)
    for x0, y0, w, h in ((-.25, 1.0, .46, 1.05), (1.35, 2.05, .36, .48)): d = np.maximum(d, -np.maximum(abs(x-x0)-w, abs(y-y0)-h))
    return d
def wcol(p):
    q = (p-WO)@WR; a, e, r, u = stones(q[:, 0], q[:, 1]); br = bare(q)[:, None]*(q[:, 2] > .15)[:, None]; v = look(T2, q[:, 1]/5, q[:, 0]/7); g = (look(T1, q[:, 1]/2, q[:, 0]/2)-.5)[:, None]*.25
    pl = c.ramp(v, [(.2, "#d8b685"), (.8, "#f3dfb6")]); st = c.ramp((np.sin(r*12.9+u*78.2)*43758.5) % 1, [(0, "#9c7450"), (1, "#c9a274")])*np.where(np.minimum(a*1.6, e) < .13, .62, 1)[:, None]
    return (pl*(1-br)+st*br)*(1+g)
b.add(wall, WO+np.array([-.5, 1.8, 0]), 6., wcol)
WE = np.array([-2.4, 0, -13.])
def well(p):
    q = p-WE; r = np.hypot(q[:, 0], q[:, 2]); a = np.arctan2(q[:, 2], q[:, 0]); y = q[:, 1]; h = .86+0*a       # agzi basamak basamak kirik
    for a0, a1 in ((.42, 2.02), (.70, 1.72), (.92, 1.36)): h = h-.215*sm(a, a0-.03, a0+.03)*sm(-a, -a1-.03, -a1+.03)
    e = abs(y/.215 % 1-.5)*-2+1; u = abs((a/.42+.5*(np.floor(y/.215) % 2)) % 1-.5)*-2+1
    return np.maximum(np.maximum(abs(r-.80)-.15, (y-h)*.22), -y-.1)+.05*np.clip(.22-np.minimum(e, u*1.5), 0, .22)*1.6
def wecol(p):
    q = p-WE; a = np.arctan2(q[:, 2], q[:, 0]); r = np.floor(q[:, 1]/.215); u = np.floor(a/.42+.5*(r % 2)); k = (np.sin(r*12.9+u*78.2)*43758.5) % 1
    return c.ramp(k, [(0, "#b58d62"), (1, "#e2c394")])*(1+.3*(look(T1, a/2, q[:, 1]/2)-.5))[:, None]
b.add(well, WE+np.array([0, .4, 0]), 1.15, wecol)
for x, z, r in ((-1.3, -12.2, .16), (-2.1, -11.6, .10), (-3.5, -11.9, .09), (-2.95, -14.4, .22), (-2.5, -14.9, .13), (-3.6, -14.2, .12), (4.6, -19, .3), (6.3, -24, .3), (3.2, -30, .4), (5.0, -11.5, .09)):
    b.add(lambda p, x=x, z=z, r=r: ell(p, (x, r*.45, z), (r*1.15, r*.75, r)), (x, .1, z), r*1.4, flat("#c9a273"))
CO = np.array([-1.62, 0, -22.])                                          # cocuk, gunese dogru yurur; cemberi onunde
for a, e, ra, rb, k in (((-.05, .95, 0), (.03, .55, 0), .15, .19, "#3d4a5c"), ((-.02, .52, .05), (-.20, .06, .05), .08, .055, "#8a5a40"), ((.06, .52, -.05), (.22, .10, -.05), .08, .055, "#8a5a40"), ((-.10, .93, .08), (-.42, .72, .1), .06, .045, "#3d4a5c"), ((-.08, 1.10, 0), (-.08, 1.17, 0), .13, .13, "#5b3823")):
    b.add(lambda p, a=a, e=e, ra=ra, rb=rb: cap(p-CO, a, e, ra, rb), CO+np.array([0, .6, 0]), .95, flat(k))
def hoop(p): q = p-CO-np.array([-.72, .46, .1]); return np.hypot(np.hypot(q[:, 0], q[:, 1])-.42, q[:, 2])-.035
b.add(hoop, CO+np.array([-.72, .46, .1]), .5, flat("#4a2a1a"))
b.render(c, (1.0, .92, .74), (.34, .37, .44), (.20, .13, .06), 6, 40, .006, .04, 9, ((.08, 2.5), (.3, .9)), fog=("#f3dca0", 14, 60))

# ---- Gala: bas, silindir koordinatta r(aci, y) olarak kurulur ----
P = lambda *k: PchipInterpolator(*np.array(sorted(k)).T)
prof = P((1.32, .02), (1.24, .30), (1.1, .55), (.9, .755), (.7, .86), (.5, .905), (.37, .915), (.24, .868), (.12, .895), (-.03, .975), (-.17, 1.065), (-.245, 1.095), (-.30, 1.06), (-.345, .93), (-.42, .895), (-.55, .885), (-.66, .866), (-.73, .852), (-.80, .846), (-.86, .840), (-.92, .805), (-.98, .725), (-1.03, .59), (-1.07, .40), (-1.12, .1), (-1.3, .02))
base = P((1.32, .02), (1.24, .30), (1.1, .55), (.9, .745), (.7, .84), (.5, .875), (.37, .875), (.2, .84), (0, .835), (-.2, .84), (-.35, .845), (-.55, .85), (-.75, .80), (-.84, .765), (-.92, .70), (-.98, .61), (-1.04, .45), (-1.12, .1), (-1.3, .02))
half = P((1.32, .02), (1.24, .32), (1.1, .50), (.9, .63), (.6, .72), (.3, .735), (.1, .725), (-.1, .705), (-.3, .65), (-.5, .565), (-.7, .45), (-.84, .345), (-.93, .25), (-1.0, .16), (-1.06, .07), (-1.3, .02))
back = P((1.32, .02), (1.1, .60), (.8, .88), (.4, .98), (0, .92), (-.3, .72), (-.5, .50), (-.7, .42), (-.9, .34), (-1.05, .2), (-1.3, .02))
axis = lambda y: .34*sm(-y, .35, 1.0)                                       # cene altinda eksen one kayar
NT, NY = 900, 900; YA, YB = -1.3, 1.32
th, yy = np.meshgrid(np.linspace(-np.pi, np.pi, NT), np.linspace(YA, YB, NY))
ff, hh, bb = base(yy)-axis(yy), half(yy), back(yy); S, C = np.sin(th), np.cos(th); L = np.where(C > 0, ff, bb); L = np.maximum(L, .01)
ex = 2.25; r0 = (np.abs(S/hh)**ex+np.abs(C/L)**ex)**(-1/ex)
x = r0*S; m = np.abs(x); y = yy; F = sm(C, .15, .55); G = lambda cx, cy, rx, ry, h: h*np.exp(-((m-cx)/rx)**2-((y-cy)/ry)**2)
d = (prof(y)-base(y))*np.where(y > .30, np.exp(-(m/.30)**2), 1)
wid = PchipInterpolator([-1.3, -.60, -.46, -.36, -.30, -.24, -.10, .10, .24, .40, 1.32], [.27, .27, .24, .16, .128, .118, .10, .084, .10, .24, .30])(y)
f = gaussian_filter(d*np.exp(-(m/wid)**2.2), (7, 2))
f += G(.122, -.265, .050, .055, .100)-G(.178, -.25, .024, .07, .016)-G(.055, -.338, .036, .018, .05)          # burun kanadi, delik
f += G(.30, .325, .21, .055, .030)-G(.30, .16, .22, .125, .055)-G(.155, .19, .065, .085, .045)            # kas kemeri, goz cukuru
f += G(.305, .125, .150, .088, .078)                                        # kapali goz kapagi
lid = .060+.052*((m-.30)/.17)**2; f -= .020*np.exp(-((y-lid+.012)/.016)**2)*sm(.185-abs(m-.30), 0, .05)
crease = .205-.055*((m-.29)/.17)**2; f -= .012*np.exp(-((y-crease)/.014)**2)*sm(.18-abs(m-.29), 0, .06)
f += G(.47, -.08, .17, .15, .040)-G(.47, -.42, .13, .17, .028)+G(.24, -.30, .13, .14, .018)               # elmacik, yanak
ym = -.548+.55*m**2; ev = np.sqrt(np.clip(1-(m/.235)**2, 0, 1)); up = .055-.022*np.exp(-(m/.03)**2)+.012*np.exp(-((m-.07)/.05)**2)
f += ev*(.052*np.exp(-((y-ym-.034)/.034)**2)+.074*np.exp(-((y-ym+.052)/.046)**2))-.030*np.sqrt(ev)*np.exp(-((y-ym)/.013)**2)-G(.262, -.515, .05, .06, .008)
f -= G(0, -.42, .022, .05, .012)                                             # burun alti olugu
RG = gaussian_filter((r0+f*F)*(1-.09*np.maximum(sm(y, .74, .88), 1-sm(C, -.1, .3)*1)*sm(y, -.35, .1)), 1.2)      # sac altinda kafa biraz kucuk
RG = RG+(gaussian_filter(RG, (22, 10))-RG)*sm(-y, .64, .78)                   # cene yumusak donsun
def polar(q): z = q[:, 2]-axis(q[:, 1]); return np.arctan2(q[:, 0], z), np.hypot(q[:, 0], z)
def head(q):
    t, r = polar(q); g = map_coordinates(RG, [np.clip((q[:, 1]-YA)/(YB-YA), 0, 1)*(NY-1), (t+np.pi)/(2*np.pi)*(NT-1)], order=1); return np.maximum(np.maximum((r-g)*.62, ell(q, (0, -.1, 0), (1.0, 1.45, 1.6))), -(q[:, 1]+1.06)*.8)

w = World((0, 0, 11.), 545, 152, 82, (-.56, .52, .66))
HO, HR = np.array([0., .02, 0]), rot(-46, -13, 5); BR = rot(-14); BO = np.array([.18, -2.02, -.50])
def body(p):
    q = (p-BO)@BR; m = q.copy(); m[:, 0] = abs(m[:, 0])
    d = un(cap(m, (.15, .10, -.08), (1.42, -.17, -.10), .36, .37), ell(q, (0, -.9, .02), (1.45, 1.2, .62)), .45); d = un(d, cap(m, (1.50, -.25, -.08), (1.72, -1.9, 0), .38, .33), .18)
    d = un(d, cap(m, (0, .0, .34), (1.15, .20, .16), .04, .05), .12)      # koprucuk kemigi
    return d
A0, A1 = HO+HR@np.array([0, -.42, -.30]), BO+np.array([0, .15, 0]); NOTCH = BO+BR@np.array([.0, .02, .36])
def neck(p):
    d = cap(p, A0, A1, .35, .42)
    for s_ in (-1, 1): d = un(d, cap(p, HO+HR@np.array([.50*s_, -.36, -.22]), NOTCH+BR@np.array([.12*s_, .02, -.06]), .09, .05), .22)
    d = un(d, cap(p, HO+HR@np.array([0, -.80, .42]), HO+HR@np.array([0, -.88, -.25]), .15, .28), .18)      # cene alti
    return un(d, body(p), .34)
def flesh(p): return un(head((p-HO)@HR), neck(p), .16)
def edge(p): q = (p-BO)@BR; return q[:, 1]+.20-.55*np.clip(abs(q[:, 0])/1.0, 0, 1.2)**2.2-.15*np.clip(-q[:, 2], 0, 1)      # yaka cizgisi: altinda kumas
def yuz(p): q = (p-HO)@HR; return sm(q[:, 1], -1.02, -.86)*sm(q[:, 2], .20, .50)
def skin(p):
    q = (p-HO)@HR; mx, y = abs(q[:, 0]), q[:, 1]; fr = sm(q[:, 2], .35, .55)*(y > -1.05); col = np.tile(rgb("#eebb93"), (len(p), 1))
    def t(m, k, a, fr=fr): nonlocal col; m = (np.clip(m, 0, 1)*fr*a)[:, None]; col = col*(1-m)+rgb(k)*m
    t(np.exp(-((mx-.42)/.20)**2-((y+.18)/.17)**2), "#e18d69", .42, sm(q[:, 2], -.1, .4)); t(np.exp(-(mx/.10)**2-((y+.25)/.09)**2), "#e59a78", .4); t(np.exp(-((mx-.30)/.18)**2-((y-.13)/.08)**2), "#cf9072", .45)
    ym = -.548+.55*mx**2; ev = np.sqrt(np.clip(1-(mx/.228)**2, 0, 1)); hu = (.074-.022*np.exp(-(mx/.03)**2)+.006*np.exp(-((mx-.07)/.05)**2))*ev; hl = .110*np.sqrt(np.clip(1-(mx/.235)**4, 0, 1))
    t(sm(ym+hu-y, -.010, .012)*sm(y-ym, -.006, .002)*(ev > .02), "#b3574b", .85); t(sm(y-ym+hl, -.010, .014)*sm(ym-y, -.004, .004)*(ev > .02), "#c9685a", .92)
    t(np.exp(-((y-ym)/.010)**2)*sm(.222-mx, 0, .06), "#6e2a22", .85)
    t(np.exp(-((mx-.058)/.034)**2-((y+.335)/.016)**2), "#6a2f22", .85)
    br = .378-1.25*np.clip(mx-.27, 0, 1)**2-.5*np.clip(.27-mx, 0, 1)**2; t(np.exp(-((y-br)/(.032-.019*np.clip((mx-.22)/.32, 0, 1)))**2)*sm(mx, .12, .17)*sm(.56-mx, 0, .06), "#5a3521", .82)
    lid = .060+.052*((mx-.30)/.17)**2; on = sm(.195-abs(mx-.305), 0, .02); t(np.exp(-((y-lid)/(.015+.010*sm(mx, .2, .45)))**2)*on, "#2c1510", 1)
    t(np.exp(-((y-.205+.055*((mx-.29)/.17)**2)/.012)**2)*sm(.17-abs(mx-.29), 0, .05), "#9a5f48", .55); return col
w.add(lambda p: flesh(p), HO+np.array([.1, -1.5, 0]), 3.6, skin, wrap=.30, gloss=.07)
def dress(p):
    q = (p-BO)@BR; k = .022*np.sin(q[:, 0]*9+q[:, 1]*5+1.5*np.sin(q[:, 1]*3))*sm(-edge(p), .05, .5); return cut(un(body(p), 9+p[:, 0]*0, .1)-.045-k, -edge(p), .03)*.8
w.add(dress, BO+np.array([0, -.9, 0]), 2.7, flat("#b9973a"), wrap=.1)

# ---- sac: kulagin cevresinde dalga dalga geriye taranmis ----
TH, TW = tex(512, 256, 1.1, 14), tex(512, 256, 5, 22)
def flow(q): dy, dz = q[:, 1]+.88, q[:, 2]-.10; a = np.arctan2(dy, dz); u = np.sqrt(dy**2+dz**2+.35*q[:, 0]**2); return u+.045*np.sin(a*5.5+u*3)+.012*np.sin(a*12), a
def hair(p):
    q = (p-HO)@HR; u, a = flow(q); mx = abs(q[:, 0])
    d = ell(q, (0, .36, -.13), (.85, 1.05, 1.08)); m = q.copy(); m[:, 0] = mx
    d = un(d, ell(m, (.62, -.10, -.22), (.24, .52, .42)), .22); d = un(d, ell(q, (0, -.42, -.68), (.60, .46, .36)), .22)
    line = np.stack([q[:, 0], (q[:, 1]-.10)*1.0, q[:, 2]], -1)
    fc = ell(line, (0, -.27, .98), (.665, 1.00, .92))+.13*(look(TW, u*.8, a*.09)-.5); d = cut(d, fc, .10); k = sm(fc, .0, .28)            # alin ve sakak cizgisi
    k = k*(1-.85*sm(u, 1.65, 2.1))
    return (d-k*.055*(look(TW, u*.55, a*.09)-.5)*1.6-k*.013*(look(TH, u*.55, a*.11)-.5)*1.6-.016*np.sin(a*5.5+u*3)*sm(u, .3, .7))*.8
def hcol(p):
    q = (p-HO)@HR; u, a = flow(q); v = .5+.95*(look(TH, u*.55, a*.11)-.5)+.5*(look(TW, u*.55, a*.09)-.5); return c.ramp(np.clip(v, 0, 1), [(0, "#50301c"), (.5, "#8f5f3a"), (1, "#c9935e")])
w.add(hair, HO+HR@np.array([0, .1, -.2]), 1.62, hcol, wrap=.08, gloss=.10)

# ---- koyu boncuklar: boyun yuzeyine oturtulur ----
def seat(p, off):
    p = np.array(p, float)[None]
    for _ in range(12):
        g = np.array([(neck(p+np.eye(3)[i]*.01)-neck(p-np.eye(3)[i]*.01))[0] for i in range(3)]); p = p-(neck(p)[0]-off)*nz(g)[None]*.8
    return p[0]
ring = []
for a in np.linspace(-1.75, 1.75, 60): ring.append(seat(BO+BR@np.array([.62*np.sin(a), .56-.30*np.cos(a), .52*np.cos(a)]), .035))
ring = np.array(ring); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ring, axis=0), axis=1))]; nb = int(s_[-1]/.125); at = np.stack([np.interp(np.linspace(0, s_[-1], nb), s_, ring[:, i]) for i in range(3)], -1)
w.add(lambda p: np.min(np.linalg.norm(p[:, None]-at[None], axis=-1), 1)-.062, at.mean(0), 1.1, flat("#3a1d1c"), gloss=.8)

# ---- iki cig pirzola: et, yag, kaburga kemigi ----
def chop(o, Rm, k, flip=1):
    o = np.array(o, float); loc = lambda p: ((p-o)@Rm)*np.array([flip, 1, 1])/k
    def d2(q): u = np.stack([q[:, 0], q[:, 1], 0*q[:, 0]], -1); m = un(ell(u, (0, 0, 0), (.38, .30, 1)), cap(u, (.12, .07, 0), (.60, .23, 0), .16, .07), .10); b_ = un(cap(u, (-.26, .27, 0), (.42, .33, 0), .05), cap(u, (.42, .33, 0), (1.22, .16, 0), .048, .058), .06); return m, b_
    def fn(p): q = loc(p); m, b_ = d2(q); a = np.maximum(m+.05, abs(q[:, 2])-.07)-.05; a = un(a, np.linalg.norm(np.stack([np.maximum(b_+.05, 0), q[:, 2]], -1), axis=-1)-.055, .02); return a*k*.85
    def col(p):
        q = loc(p); m, b_ = d2(q); fc = abs(q[:, 2]) > .085; wob = .012*np.sin(q[:, 0]*23)*np.sin(q[:, 1]*19); r = sm(-m-.040-.045*np.clip(.5+q[:, 0]*.9-q[:, 1]*1.4, 0, 1.4)*(q[:, 0] < .45)+wob, 0, .022)*fc
        ma = .15+.35*look(T2, q[:, 0]*1.1, q[:, 1]*1.5)+.55*look(T1, q[:, 0]*.35+q[:, 1]*.25, q[:, 1]*.8-q[:, 0]*.3); meat = c.ramp(np.clip(ma, 0, 1), [(.25, "#6c181b"), (.52, "#8e2726"), (.68, "#a03a33"), (.82, "#c98474")])
        z = c.ramp(look(T2, q[:, 0]*.9, q[:, 1]*.9+q[:, 2]), [(.25, "#e6bd97"), (.55, "#f2dcb8")]); z = z*(1-r[:, None])+meat*r[:, None]; bn = sm(-b_, -.005, .02)*(b_ < m); z = z*(1-bn[:, None])+rgb("#efdcb8")*bn[:, None]
        e = sm(q[:, 0], 1.17, 1.22)*bn; return z*(1-e[:, None])+rgb("#a5604a")*e[:, None]
    w.add(fn, o+Rm@np.array([.4*flip, .1, 0])*k, 1.1*k, col, wrap=.12, gloss=.12)
chop((1.02, -1.36, .16), rot(-8, -20, 24), .86); chop((1.55, -1.45, .20), rot(-14, -24, 50), .86)
w.render(c, (1.06, .95, .76), (.27, .29, .34), (.28, .18, .11), 6.5, 16, .008, .05, 4.5, ((.06, 1.6), (.2, 1.0), (.5, .35)))
c.save("lambchops", colors=208)
