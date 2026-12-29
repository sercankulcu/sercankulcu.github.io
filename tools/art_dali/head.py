"""Raphaelesque Head Exploding (1951) uzerine: egik Meryem basi, ici Pantheon kubbesi, sarmal ucusan boynuz parcalari, ince hale."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
from kit import Canvas, SS
c = Canvas(216, 288, seed=5); L = np.array([-.58, -.52, .62]); L /= np.linalg.norm(L)
CX, CY, K, A = 108, 142, 1.12, np.radians(17)
ca, sa = np.cos(A), np.sin(A)
U = ((c.X-CX)*ca+(c.Y-CY)*sa)/K; V = (-(c.X-CX)*sa+(c.Y-CY)*ca)/K   # basin kendi duzlemi
def T(p): return [(CX+(q[0]*ca-q[1]*sa)*K, CY+(q[0]*sa+q[1]*ca)*K)+tuple(w*K for w in q[2:]) for q in p]
def G(u, v, ru, rv, h=1., a=0.):
    a = np.radians(a); x, y = U-u, V-v; p, q = x*np.cos(a)+y*np.sin(a), -x*np.sin(a)+y*np.cos(a); return h*np.exp(-(p/ru)**2-(q/rv)**2)
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
rng = np.random.default_rng(21)

# ---- fon: solgun sari-gri isik, ince donen cizgiler, tepede kahve bulut ----
r = np.hypot((c.X-112)/150, (c.Y-120)/185)
c.fill(np.ones_like(r), c.ramp(r+(c.noise(26)-.5)*.22, [(0, "#f3e6c0"), (.35, "#e6d5aa"), (.62, "#c9bb98"), (.85, "#a09a8a"), (1.1, "#77766f")]))
def swirl(d):
    for i in range(46):
        a0 = rng.uniform(0, 6.28); R = rng.uniform(70, 175); t = np.linspace(a0, a0+rng.uniform(.5, 1.5), 40); k = 1+.10*np.sin(t*2+i)
        d.line([((112+np.cos(q)*R*.86*w)*SS, (132+np.sin(q)*R*w)*SS) for q, w in zip(t, k)], fill=int(rng.uniform(90, 230)), width=2)
c.fill(c._draw(swirl), "#7d6444", .5)
cl = c.noise(9, 15)*.6+c.noise(4, 7)*.4; band = np.exp(-((c.Y-26-.10*(c.X-110))/21)**2)*np.clip(1.25-abs(c.X-118)/95, 0, 1)
cm = sm((cl*band-.27)*5); sh = np.clip(c.light(c.blur(cl*band, .8)*34, L)*.6+.35, 0, 1)
c.fill(cm*.8, c.ramp(sh, [(0, "#5d4029"), (.5, "#a37d50"), (1, "#ecd6a4")]))

def kay(m, dy, dx):
    """np.roll gibi, ama tasan kisim karsi kenardan geri girmez."""
    o = np.roll(m, (dy, dx), (0, 1)); o[slice(0, dy) if dy >= 0 else slice(dy, None)] = 0; o[:, slice(0, dx) if dx >= 0 else slice(dx, None)] = 0; return o
# ---- parca boyama (yalniz kutu icinde, hizli) ----
def box(m, pad=6):
    ys, xs = np.where(m > .02); p = pad*SS
    return (slice(max(ys.min()-p, 0), ys.max()+p), slice(max(xs.min()-p, 0), xs.max()+p)) if len(ys) else None
def lit(m, rnd, l=L):
    d = distance_transform_edt(m > .5)/SS; t = np.clip(d/rnd, 0, 1); z = gaussian_filter(np.sqrt(np.clip(1-(1-t)**2, 0, 1))*rnd, SS*.45); return c.light(z, l)
def put(b, m, col): a = m[..., None]; c.px[b] = c.px[b]*(1-a)+col*a
HORN = [[(0, "#38220f"), (.35, "#80592f"), (.6, "#bf965c"), (.82, "#ecd3a0"), (1, "#fff6dc")],
        [(0, "#2a1a12"), (.4, "#5e4028"), (.7, "#96714a"), (1, "#dcbd8c")],
        [(0, "#3d3a38"), (.4, "#7d7870"), (.7, "#b7b0a2"), (1, "#f6efdc")],
        [(0, "#5a2f1c"), (.4, "#a8714d"), (.7, "#dfae86"), (1, "#ffe9cf")]]
def horn(x, y, ln, w, a, bend, kind, haze=0., ikiuc=False):
    """Kivrik gergedan boynuzu: x,y taban; a yon; bend kivrim."""
    t = np.linspace(0, 1, 26); an = a+bend*t; dx = np.cumsum(np.cos(an))*ln/26; dy = np.cumsum(np.sin(an))*ln/26; wd = w*np.where(ikiuc, np.sin(np.pi*np.clip(t*.9+.06, 0, 1))**.8*.8, (1-t)*np.clip(.66+t*4, 0, 1))+.3
    m = c.stroke(list(zip(x+dx, y+dy, wd)), smooth=False); b = box(m)
    if b is None: return
    s = gaussian_filter(kay(m[b], int(1.6*SS), int(1.4*SS)), SS*.9); c.px[b] *= 1-.34*(1-haze)*s[..., None]
    v = np.clip((lit(m[b], max(w*.5, .8))*.5+.36)/.86, 0, 1); put(b, m[b], c.ramp(v, HORN[kind])*(1-haze)+np.array([.86, .80, .66])*haze)
def orbit(n, r0, r1, l0, l1, haze):
    """Uzak parcalar basin cevresinde ayni yone doner."""
    for a in np.sort(rng.uniform(0, 6.28, n)):
        R = rng.uniform(r0, r1); ln = rng.uniform(l0, l1)*(1-.45*(R-r0)/(r1-r0))
        horn(112+np.cos(a)*R*.80, 138+np.sin(a)*R, ln, ln*rng.uniform(.24, .36), a+np.pi/2+rng.uniform(-.35, .25), rng.uniform(.5, 1.3), rng.choice([0, 0, 1, 2, 3]), haze)
# sarmal: tepenin arkasindan cikar, solda iner, gogsun onunden saga gecer; one geldikce buyur
yer = []
def spiral(t0, t1, n):
    for t in np.linspace(t0, t1, n):
        a = -.5-t*2*np.pi*.98; f = .30+.70*t; ln = 34*f*rng.choice([.45, .75, 1, 1.3]); an = a-np.pi/2+rng.uniform(-.2, .7); R = 80+12*t+rng.uniform(-14, 14)
        x, y = 110+np.cos(a)*R*.98, 142+np.sin(a)*R*1.16; mx, my = x+np.cos(an)*ln*.4, y+np.sin(an)*ln*.4
        if any(np.hypot(mx-p, my-q) < .46*(ln+l) for p, q, l in yer): continue   # ust uste binmesin
        yer.append((mx, my, ln)); horn(x, y, ln, ln*rng.uniform(.24, .32), an, -rng.uniform(.8, 1.6), rng.choice([0, 0, 0, 1, 2, 3]), .5*(1-t)**2, rng.random() < .45)
orbit(30, 96, 150, 8, 17, .5); spiral(0, .42, 70)

# ---- hale ----
def halo(t0, t1):
    t = np.linspace(t0, t1, 120); p = [(6+68*np.cos(q), -64+16*np.sin(q)) for q in t]
    c.mul(c.blur(c.shift(c.stroke(T(p), 1.6, False), .8, 1.2), .5), .65); c.fill(c.stroke(T(p), 1.6, False), "#8a6226"); c.fill(c.stroke(T([(u, v-.35) for u, v in p]), .9, False), "#fff0b4")
halo(np.pi, 2*np.pi)

# ---- kafatasinin ici: Pantheon kubbesi, gercek izdusumle; alindan ayrilip yukselmis ----
DU, DV, R = 7, -46, 46
x, y = (U-DU)/R, (V-DV)/R; rr = np.hypot(x, y); dome = np.clip((1-rr)*R*K*SS/1.5, 0, 1)
z = -np.sqrt(np.clip(1-x*x-y*y, 0, 1)); tl = np.radians(27)
ax = np.array([-.12, -np.sin(tl), -np.cos(tl)]); ax /= np.linalg.norm(ax); e1 = np.cross(ax, [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(ax, e1)
th = np.arccos(np.clip(x*ax[0]+y*ax[1]+z*ax[2], -1, 1)); ph = np.arctan2(x*e2[0]+y*e2[1]+z*e2[2], x*e1[0]+y*e1[1]+z*e1[2])
OC, T0, T1 = .21, .38, 1.60; row = (th-T0)/(T1-T0)*5; fr = row % 1; fc = (ph/(2*np.pi)*22) % 1
edge = np.maximum(abs(fr-.5), abs(fc-.5)); inn = (row > 0)*(row < 5)
deep = inn*(sm((.40-edge)/.05)+sm((.29-edge)/.05)+sm((.18-edge)/.05))/3
gy, gx = np.gradient(gaussian_filter(deep, 1.0)); ty, tx = np.gradient(th); tn = np.hypot(tx, ty)+1e-9
rad = (gx*tx+gy*ty)/tn                              # isik gozden gelir: yakin kenar golgede, uzak kenar aydinlik
patch = np.exp(-(((x-.45)/.20)**2+((y-.22)/.27)**2)**2)   # duvara dusen gunes
v = .60-.20*sm((th-.3)/1.3)-.26*deep-rad*4.0+patch*.36-.10*sm((x*-1+.1)/.9)
dc = c.ramp(np.clip(v, 0, 1), [(0, "#2b1a12"), (.25, "#5f4128"), (.5, "#a07a4c"), (.72, "#d6b47c"), (.88, "#f6e0ac"), (1, "#fffbe4")])
c.fill(dome, dc); oc = np.clip((OC-th)*60, 0, 1); c.fill(np.clip((OC+.05-th)*50, 0, 1)*dome, "#6d4c2c"); c.fill(oc, "#fffdf0"); c.fill(c.blur(oc, 5), "#fff6d0", .75)
o = np.array([ax[0], ax[1]])*R+[DU, DV]             # gozden inen isik huzmesi
bm = c.blur(c.poly(T([(o[0]-9, o[1]), (o[0]+9, o[1]-1), (DU+36, DV+22), (DU+12, DV+26)])), 1.6); c.fill(bm*dome*np.clip(1.15-(V-o[1])/62, 0, 1), "#fff3c8", .58)
c.mul(dome*sm((rr-.80)/.2), .62)

# ---- butun bas: once kirilmamis olarak ayri katmana ----
back = c.px.copy()
face = c.poly(T([(-9, -38), (-23, -32), (-32, -18), (-34.5, -4), (-33.5, 8), (-31.5, 20), (-27, 32), (-20, 42), (-11, 47.5), (-2, 47), (9, 41), (20, 31), (27, 18), (31, 0), (30, -18), (22, -32), (6, -39)]), True)
hairR = c.poly(T([(-9, -41), (6, -43), (24, -44), (41, -39), (51, -24), (54, -4), (52, 16), (46, 32), (37, 43), (28, 42), (25, 32), (26, 18), (25, 4), (20, -10), (10, -22), (-2, -31)]), True)
hairL = c.poly(T([(-9, -41), (-20, -42), (-33, -36), (-40, -24), (-41, -8), (-38, 6), (-34, 10), (-33, -4), (-29, -16), (-20, -26), (-11, -32)]), True)
neck = c.poly(T([(4, 34), (30, 22), (42, 36), (46, 62), (58, 80), (14, 92), (8, 70), (6, 52)]), True)
bust = c.poly([(18, 276), (34, 248), (58, 232), (80, 224), (104, 232), (130, 222), (152, 212), (176, 222), (196, 242), (206, 268), (208, 306), (14, 306)], True)
SK = [(0, "#3f2417"), (.22, "#7c4c33"), (.45, "#b98560"), (.65, "#e0b68d"), (.84, "#f7dfbc"), (1, "#fff8e6")]
HR = [(0, "#1f120b"), (.35, "#553418"), (.6, "#916030"), (.82, "#cf9d58"), (1, "#f8dc9c")]
CLO = [(0, "#38241a"), (.35, "#745038"), (.6, "#ad8458"), (.82, "#dcbb86"), (1, "#fbeac0")]
strand = np.sin(distance_transform_edt(1-(c.ellipse(*T([(-4, 4)])[0], 34*K, 44*K, 17) > .5))/SS*3.4+c.noise(9)*12)
fold = np.sin((c.X*.55+c.Y*.9)/9+c.noise(16)*6)*.8
c.solid(bust, CLO, L, 24, bump=fold+c.bump(62, 254, 30, 24, 9)+c.bump(176, 248, 26, 28, 9))
c.mul(c.blur(c.shift(neck, 3, 3), 3)*bust, .6)
c.solid(neck, SK, L, 18, bump=G(22, 60, 7, 26, 3, -20)); c.fill(c.blur(c.shift(np.maximum(face, hairR), 3, 9), 5)*neck, "#4a2a1a", .85); c.fill(neck*np.clip((262-c.Y)/40, 0, 1), "#b87a52", .42)
# yuzun yukseklik haritasi: yumusak yumurta + goz kapagi, burun, dudak, cene
zf = 44*np.sqrt(np.clip(1-((U+2)/42)**2-((V-3)/58)**2, .02, 1))
zf = zf+G(-22, 4, 8.5, 6.5, -2.6)+G(5, 5, 11, 7, -3.0)                         # goz cukuru
zf = zf+G(-22.5, 5.5, 6, 4.6, 2.9)+G(5, 6.5, 8.4, 5.2, 3.3)                      # inik kapak
zf = zf+G(-11.5, 4, 3.4, 13, 3.0, 9)+G(-15, 19, 3.8, 4.6, 4.2)+G(-9.8, 20.5, 2.6, 2.6, 1.6)+G(-19, 20.5, 2.0, 2.4, 1.0)
zf = zf+G(-13, 32, 6.0, 1.7, 1.5)+G(-12.4, 36.2, 4.8, 2.1, 2.0)+G(-12.6, 34, 7, .9, -1.2)+G(-12, 39.6, 5, 1.5, -1.0)+G(-1.5, 31.5, 1.8, 2.2, -.7)+G(-11, 44, 6, 4, 2.2)+G(9, 24, 12, 11, 2.0)+G(-27, 21, 6, 9, 1.0)
sh = c.light(zf*K, L); sv = np.clip(.50+.56*(sh-.42), 0, 1)-.16*sm((U-2)/30)
c.fill(face, c.ramp(np.clip(sv+.14, 0, 1), SK))
c.fill(face*np.clip(G(-27, 19, 6, 7)+G(10, 21, 11, 8), 0, 1), "#dd8463", .30); c.fill(face*G(-15.5, 21, 4, 3.4), "#dd8a68", .22)
# kaslar, kapak cizgileri, kirpikler
S = lambda p, col, al: c.fill(c.stroke(T(p)), col, al)
S([(-31, -4, .3), (-26, -8, 1.0), (-20, -8.4, 1.2), (-15.5, -5.5, .8)], "#94643c", .6); S([(-7, -5.5, .8), (0, -9.5, 1.5), (9, -9.8, 1.3), (18, -5, .3)], "#94643c", .66)
S([(-30, 2.5, .3), (-25, -.8, .8), (-19, -.2, .8), (-16, 3, .4)], "#8a5638", .6); S([(-6, 3.5, .4), (0, -.8, .9), (8, -1.2, .9), (15.5, 3.2, .4)], "#8a5638", .65)
S([(-30, 6, .5), (-26.5, 9.6, 1.3), (-21.5, 10.6, 1.6), (-16.5, 8, .7)], "#2e1a10", .95); S([(-6, 8, .7), (-1, 11.4, 1.6), (6, 12.2, 1.9), (12, 10, 1.5), (17, 5.6, .5)], "#2e1a10", .95)
for u0, v0, u1, v1 in ((-29, 7.6, -31, 9.6), (-26.5, 9.8, -28, 12.2), (-23.5, 10.6, -24.4, 13.2), (-20.5, 10.4, -20.8, 12.8), (-1, 11.6, -2, 13.8), (3, 12.2, 2.8, 14.9), (7, 12.2, 8, 15), (11, 10.6, 13, 13.2), (14.4, 8.4, 17, 10.6)): S([(u0, v0, .9), (u1, v1, .3)], "#2e1a10", .8)
# burun kanadi ve deligi, dudaklar
S([(-8.2, 17.5, .3), (-6.8, 20.5, .9), (-8.4, 23.2, .6)], "#8a4e34", .7); S([(-12.8, 23.8, .5), (-10.6, 23, 1.4), (-9, 23.6, .6)], "#5a2c1c", .8); S([(-18.6, 23.4, .4), (-17.2, 23.6, 1.0), (-16.4, 24.2, .4)], "#5a2c1c", .7)
up = c.poly(T([(-20, 32.6), (-16.5, 31.2), (-14, 30.4), (-12.8, 31.1), (-11.2, 30.3), (-7.5, 30.9), (-3.4, 32.0), (-8, 34.0), (-12.8, 34.6), (-17, 34.2)]), True); lo = c.poly(T([(-18.6, 34.2), (-12.8, 34.7), (-5, 33.8), (-7.4, 37), (-11.8, 38.8), (-15.8, 37.6)]), True)
c.fill(up, "#a34d3c", .72); c.fill(lo, "#c96a54", .66); c.fill(c.blur(c.ellipse(*T([(-13.6, 36.2)])[0], 2.6, .9, 14), .4), "#ffd9c4", .6)
S([(-21, 32.0, .4), (-17, 33.9, .8), (-12.8, 34.6, .9), (-8, 34, .8), (-2.4, 31.4, .5)], "#5c2218", .9)
# saclar: ortadan ayrik, iki yana iner
for h in (hairL, hairR):
    c.mul(c.blur(c.shift(h, 1.6, 2.2), 1.8)*face, .55); c.solid(h, HR, L, 13, bump=strand*.17+c.noise(2.5, 5)*2)
S([(-9, -40, 1.1), (-9.5, -31, .4)], "#3a2110", .8)
whole = c.px.copy(); mask = np.maximum.reduce([face, hairR, hairL, neck, bust]); c.px = back

# ---- kir ve dagit: orta yuz neredeyse butun, disari dogru parcalar acilir ----
ins = c.blur(np.maximum.reduce([face, hairR*.9, hairL*.9, neck*np.clip((236-c.Y)/34, 0, 1)*.85]), 1.2); ib = c.ramp(np.clip(c.noise(5, 8)*.9, 0, 1), [(0, "#23140c"), (.5, "#4d3019"), (1, "#80562f")])
c.fill(np.clip(ins*1.4-.4, 0, 1), ib, .93)
mid = np.array([CX-16, CY+9.])
# yuz disindaki yerler hilal bicimli parcalara bolunur: donen halkalar, egik ve sivri uclar
def cells(x, y):
    dx, dy = x-mid[0], y-mid[1]; an = np.arctan2(dy, dx); q = (np.hypot(dx, dy*.88)+7*np.sin(an*2+.6)+3.2*np.sin(an*5))/15.5+an/(2*np.pi); n = np.floor(q); f = q-n
    m = np.maximum(np.round(np.maximum(n, 1)*2.6), 3); g = an/(2*np.pi)*m+n*.37+1.0*(f-.5)**2*np.sign(f-.5)*2+.55*f; return n, np.mod(np.floor(g), m)
rn, sg = cells(c.X, c.Y); lab = (rn*64+sg).astype(int)+1000
corem = c.poly(T([(-12, -34), (-26, -24), (-37, -6), (-37, 16), (-29, 34), (-20, 46), (-9, 52), (4, 48), (15, 38), (24, 22), (26, 4), (22, -14), (12, -27), (0, -33)]), True) > .5
lab[corem & (face > .5)] = 0
# yuzdeki elle konmus hilal yariklar (icten karanlik gorunur)
cuts = np.maximum.reduce([c.stroke(T(p)) for p in (
    [(-30, -18, .3), (-20, -24, 2.6), (-7, -25, 3.2), (6, -21, 2.2), (15, -13, .3)], 
    [(-31.5, 14, .3), (-28, 24, 2.0), (-22, 33, 2.0), (-16, 41.5, .3)], [(18, 25, .3), (13, 34, 2.0), (6, 41, 2.0), (-3, 45, .3)], [(20, -8, .3), (24, 4, 2.4), (22.5, 15, 2.8), (17, 24, .3)])])
ids = [i for i in np.unique(lab[mask > .5]) if i]; cen = {i: np.hypot(*(np.array([c.X[lab == i].mean(), c.Y[lab == i].mean()])-mid)) for i in ids}
for i in sorted(ids, key=lambda i: -cen[i])+[0]:
    m0 = (lab == i)&(mask > .5)
    if i == 0: m0 = m0&(cuts < .5)
    if m0.sum() < 260: continue
    ys, xs = np.where(m0); g = np.array([xs.mean(), ys.mean()])/SS-mid; dist = np.hypot(*g); far = sm((dist-40)/110); hr = sm((g[0]*ca+g[1]*sa-30)/34)*sm((250-g[1]-mid[1])/40)*sm((178-g[1]-mid[1])/20)
    m = (distance_transform_edt(m0)/SS > .25+1.0*far+(.30 if i else 0)).astype(float); m = gaussian_filter(m, SS*(.3+2.4*far)) > .5
    if m.sum() < 800: continue
    d = g/max(dist, 1)*(1.5+15*far+13*hr)+rng.uniform(-2.5, 2.5, 2)*(far+hr) if i else np.zeros(2); d = (d*SS).astype(int)
    p = 40+abs(d).max(); b0 = (slice(max(ys.min()-p, 0), min(ys.max()+p, c.H)), slice(max(xs.min()-p, 0), min(xs.max()+p, c.W)))
    mm, tex = kay(m[b0].astype(float), d[1], d[0]), np.roll(whole[b0], (d[1], d[0]), (0, 1))
    mm = gaussian_filter(mm, .7); s = gaussian_filter(kay(mm, int(3*SS), int(2.4*SS)), SS*1.4); c.px[b0] *= 1-.42*s[..., None]
    k = int((1.0+1.6*far)*SS)                         # parcanin kalinligi
    for j in range(k, 0, -1): put(b0, kay(mm, j, int(j*.7)), np.array([.44, .28, .16])*(1.25-.6*j/k))
    e = lit(mm, 1.8+6*far); f = 1+(e-L[2])*(.62 if i else .38)
    put(b0, mm, np.clip(tex*f[..., None]+np.clip(e-L[2], 0, 1)[..., None]*.10, 0, 1))

# ---- kubbe agzinin kirik kenari, onden gecen sarmal, halenin on yarisi ----
for n_, q in enumerate(np.linspace(-3.3, .35, 17)):
    u, v = DU+np.cos(q)*R*1.03, DV+np.sin(q)*R*1.03; (hx, hy), = T([(u, v)]); ln = rng.uniform(13, 25)
    horn(hx, hy, ln, ln*.30, q+A+np.pi/2-rng.uniform(0, .5), .62, rng.choice([0, 0, 1, 3]), 0., n_ % 2 == 1)
halo(0, np.pi); spiral(.42, 1, 110)
c.save("head")
