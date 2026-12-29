"""The Enigma of Desire, or My Mother, My Mother, My Mother (1929) uzerine: uyuyan bir bastan buyuyen, oyuk oyuk, sari kaya bicimli kutle; kucuk oyuklarda silik yazi."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
from kit import Canvas, SS, curve, rgb
W, H = 288, 204; c = Canvas(W, H, seed=5); R = np.random.default_rng(8); Q = 2; F4 = np.float32
nw, nh = W*SS//Q, H*SS//Q; unit = lambda v: (np.array(v, F4)/np.linalg.norm(v)).astype(F4); LGT = unit([-.62, -.62, .52]); ln = lambda q: np.sqrt((q*q).sum(1))
stp = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def su(a, b, k): h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def sd(a, b, k): return -su(-a, b, k)
def ell(p, ce, r): q = p-np.array(ce, F4); r = np.array(r, F4); a = ln(q/r); return a*(a-1)/np.maximum(ln(q/r**2), 1e-6)
def cap(p, a, b, ra, rb): a, b = np.array(a, F4), np.array(b, F4); d = b-a; t = np.clip((p-a)@d/(d@d), 0, 1); return ln(p-a-t[:, None]*d)-(ra+(rb-ra)*t)
G = 96; vol = lambda s: (lambda n: (n-n.mean())/n.std())(gaussian_filter(R.random((G, G, G)), s, mode="wrap")).astype(F4)
V1, V2 = vol(1.), vol(2.6)
def tex(v, p, k, o=0): return map_coordinates(v, [(p[:, i]*k[i]+o) % G for i in range(3)], order=1, mode="grid-wrap")
# ---- kutle: x-z duzleminde siluet, kalin ve yuvarlak kenarli ----
SP = [(3.5, .62, .62), (2.6, .95, .85), (1.75, 1.75, .95), (.75, 2.75, 1.25), (-.7, 3.65, 1.62), (-2.4, 4.35, 1.62), (-3.8, 4.55, 1.15), (-4.7, 4.25, .62)]
FT = [((2.5, .9, .8), (1.75, .1, .62)), ((1.75, .1, .62), (.9, .02, .34)), ((.9, .02, .34), (.42, .30, .26)), ((.42, .30, .26), (.62, .70, .19)), ((-3.2, 5.5, .6), (-3.5, 6.0, .36)), ((-.2, 4.9, .5), (.35, 5.05, .34))]
BIG = [(-.35, 3.45, .80, .56, -34), (-2.75, 4.45, .56, .74, 20)]                       # iki buyuk delik, icinden gok gorunur
def sil(x, z):
    q = np.stack([x, z], 1); d = np.full(len(x), 9., F4)
    for a, b in list(zip(SP[:-1], SP[1:]))+FT: d = su(d, cap(q, a[:2], b[:2], a[2], b[2]), .30)
    d = d+.05*np.sin(2.1*x+1.3*z)+.03*np.sin(4.3*x-2*z+1)
    for bx, bz, rx, rz, an in BIG:
        a = np.radians(an); u, v = (x-bx)*np.cos(a)+(z-bz)*np.sin(a), -(x-bx)*np.sin(a)+(z-bz)*np.cos(a); d = sd(d, (np.hypot(u/rx, v/rz)-1)*min(rx, rz), .18)
    return d
gx = np.arange(-6.6, 6.6, .02); gz = np.arange(-1.2, 7.4, .02); GX, GZ = np.meshgrid(gx, gz); SIL = sil(GX.ravel().astype(F4), GZ.ravel().astype(F4)).reshape(GX.shape)
silat = lambda x, z: map_coordinates(SIL, [np.clip((z+1.2)/.02, 0, len(gz)-1), np.clip((x+6.6)/.02, 0, len(gx)-1)], order=1)
# oyuklar: buyukten kucuge, birbirine degmeden
HOLES = []
for r0, n in ((.30, 900), (.23, 1500), (.17, 2000), (.12, 2500)):
    for _ in range(n):
        x, z = R.uniform(-5.2, 2.15), R.uniform(.5, 6.2); r = r0*R.uniform(.85, 1.12)
        if silat(np.array([x]), np.array([z]))[0] > -(r*1.05+.17): continue
        if all(np.hypot(x-a, z-b) > (r+q)*.96+.035 for a, b, q, _, _ in HOLES): HOLES.append((x, z, r, R.uniform(1.0, 1.35), R.uniform(-50, 10)))
HD = np.full(GX.shape, 1., F4); WR = Image.new("L", (len(gx)*4, len(gz)*4), 0); dr = ImageDraw.Draw(WR); near = np.zeros(GX.shape)
for i, (x, z, r, e, an) in enumerate(HOLES):
    a = np.radians(an); u, v = (GX-x)*np.cos(a)+(GZ-z)*np.sin(a), -(GX-x)*np.sin(a)+(GZ-z)*np.cos(a); HD = np.minimum(HD, np.hypot(u/e, v*e**.4)/r)
    if r > .15 and x > -3.0+.8*np.sin(i):                                                   # yazi: iki kisa kelimenin karalamasi
        t = np.linspace(-1, 1, 60); wx = x+t*r*.72; wz = z+r*.20*np.sin(t*15+i)*(abs(t+.12) > .10)-r*.05; keep = abs(t+.12) > .10
        for j in range(59):
            if keep[j] and keep[j+1]: dr.line([((wx[j]+6.6)*200, (wz[j]+1.2)*200), ((wx[j+1]+6.6)*200, (wz[j+1]+1.2)*200)], fill=255, width=7)
HD = gaussian_filter(HD, 1.2); WR = np.asarray(WR.resize((len(gx), len(gz)), Image.BOX), float)/255
hat = lambda A, x, z: map_coordinates(A, [np.clip((z+1.2)/.02, 0, len(gz)-1), np.clip((x+6.6)/.02, 0, len(gx)-1)], order=1)
TK = .62
def mass(p):
    x, y, z = p.T; d2 = silat(x, z); y = y+.10*np.sin(1.3*x+.7*z); r = .40; e = abs(y)-TK-.05+r; a = d2+r
    d = np.minimum(np.maximum(a, e), 0)+np.hypot(np.maximum(a, 0), np.maximum(e, 0))-r
    h = hat(HD, x, z); return d+.34*np.sqrt(np.clip(1-h*h, 0, 1))*(y < .1)+.007*tex(V2, p, (9, 9, 9))
# ---- uyuyan bas: burnu kuma degiyor, agzi yok ----
HC = np.array([4.35, -.35, .66], F4)
def face(p):
    q = (p-HC)/1.28; d = ell(q, (0, 0, .06), (.98, .60, .52)); d = su(d, cap(q, (-.5, .15, .05), (-1.0, .25, .15), .46, .46), .3); d = su(d, ell(q, (.66, -.02, -.10), (.36, .34, .34)), .25)
    d = su(d, cap(q, (.80, -.18, .02), (1.24, -.34, -.27), .12, .17), .10); d = su(d, ell(q, (1.04, -.42, -.30), (.10, .09, .08)), .06)
    d = su(d, ell(q, (.10, -.52, -.12), (.32, .16, .20)), .16); d = su(d, cap(q, (.18, -.42, .34), (.62, -.34, .26), .07, .06), .12)
    d = sd(d, ell(q, (.42, -.62, .10), (.22, .10, .10)), .10); d = su(d, ell(q, (.42, -.42, .08), (.18, .12, .10)), .05); return d*1.28
def lion(p):
    q = (p-np.array([-3.75, -.2, 6.22], F4))/.85; d = ell(q, (0, 0, 0), (.36, .34, .34)); d = su(d, ell(q, (-.30, -.08, .02), (.22, .16, .12)), .10); d = su(d, cap(q, (-.10, -.06, -.16), (-.38, -.08, -.26), .10, .07), .06)
    for y in (-.22, .22): d = su(d, ell(q, (.06, y, .32), (.09, .06, .10)), .04)
    m = ell(q, (.26, .02, -.04), (.38, .42, .46))+.05*tex(V1, q, (9, 9, 16)); return su(d, m, .08)*.85
shell = lambda p: ell(p, (.3, -3.2, .06), (.19, .13, .10))
def scene(p, ids=False):
    n = len(p); D = np.full((5, n), 9., F4); D[0] = p[:, 2]
    b = np.maximum(np.maximum(abs(p[:, 0]+.2)-5.8, abs(p[:, 1])-1.), abs(p[:, 2]-3)-3.4); D[1] = np.maximum(b, .1); k = b < .1; D[1, k] = mass(p[k])*.8
    b = ln(p-HC)-2.0; D[2] = np.maximum(b, 0)+.3; k = b < 0; D[2, k] = face(p[k])
    b = ln(p-np.array([-3.75, -.2, 6.22], F4))-.9; D[3] = np.maximum(b, .1); k = b < .1; D[3, k] = lion(p[k]); D[4] = shell(p)
    if ids: return D.argmin(0)
    m = su(D[1], D[2], .22); return np.minimum(np.minimum(np.minimum(m, D[3]), D[0]), D[4])
eye, aim = np.array([.2, -17., 1.55], F4), np.array([.2, 0, 2.62], F4); fw = unit(aim-eye); rt = unit(np.cross(fw, [0, 0, 1])); up = np.cross(rt, fw); F = .375
sx, sy = np.meshgrid((np.arange(nw)+.5)/nw*2-1, 1-(np.arange(nh)+.5)/nh*2); D = fw+(sx.ravel()[:, None]*rt+sy.ravel()[:, None]*up*H/W)*F; D = (D/np.linalg.norm(D, axis=1, keepdims=True)).astype(F4)
def march(o, d, t0, t1, n, soft=None):
    t = np.full(len(d), t0, F4); live = np.arange(len(d)); hit = np.zeros(len(d), bool); res = np.ones(len(d), F4)
    for i in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(.5+soft*h/t[live], 0, 1))
        e = h < (-.03 if soft else .004); hit[live[e]] = True; t[live] += np.maximum(h*.8, .03 if soft else 0); live = live[~e & (t[live] < t1)]
        if not len(live): break
    return t, hit, res
t, hit, _ = march(np.broadcast_to(eye, D.shape), D, 8., 60, 150)
g = -eye[2]/np.minimum(D[:, 2], -1e-4); far = (~hit) & (D[:, 2] < -.0025); t[far] = g[far]; hit |= far
I = np.flatnonzero(hit); P = eye+D[I]*t[I, None]; ID = scene(P, True); E3 = np.eye(3, dtype=F4)
nrm = np.stack([scene(P+E3[i]*.012)-scene(P-E3[i]*.012) for i in range(3)], -1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)+1e-9
lin = lambda h: rgb(h)**2.2
def ramp(v, st): k = [a for a, _ in st]; q = np.array([lin(b) for _, b in st]); return np.stack([np.interp(v, k, q[:, i]) for i in range(3)], -1)
def mix(a, b, w): return a*(1-w[:, None])+b*w[:, None]
one = np.ones((len(P), 3)); x, y, z = P.T; q = (P-HC)/1.28
och = ramp(.5+.10*tex(V2, P, (7, 7, 7))+.05*tex(V1, P, (18, 18, 18))+.05*(z-3), [(0, "#a8702a"), (.4, "#d29a3e"), (.7, "#e6b95a"), (1, "#f3d88c")])
hh = hat(HD, x, z); och = mix(och, lin("#a4642a")*one, .55*stp(1.0, .55, hh)*(y < 0)); och = mix(och, lin("#3a1c10")*one, np.clip(1.25*hat(WR, x, z), 0, .9)*(y < 0)*(ID == 1))
skin = mix(lin("#e2b174")*one, lin("#c9663f")*one, np.clip(.55*np.exp(-((q[:, 0]-.10)/.34)**2-((q[:, 2]+.12)/.2)**2)+.6*np.exp(-((q[:, 0]-1.12)/.22)**2-((q[:, 2]+.34)/.2)**2), 0, 1))
hair = stp(-.20, -.34, q[:, 0]+.35*q[:, 2]+.05*np.sin(14*q[:, 2]))*stp(-1.05, -.8, q[:, 0]); skin = mix(skin, ramp(.5+.35*np.sin(26*(q[:, 2]+.35*q[:, 0]))+.1*tex(V1, q, (12, 12, 12)), [(0, "#3a1d0e"), (.6, "#7a4520"), (1, "#b87a3c")]), hair*.9)
lash = np.zeros(len(P))
for i in range(7): a = (i-3)/3; e = np.array([.42+.19*a, .015+.04*a*a]); f = np.array([.42+.30*a, -.17+.05*abs(a)]); g = f-e; w = q[:, (0, 2)]-e; u = np.clip(w@g/(g@g), 0, 1); lash = np.maximum(lash, stp(.024, .010, ln(w-u[:, None]*g)+.008*u))
skin = mix(skin, lin('#2a140c')*one, lash*(q[:, 1] < -.2)); skin = mix(skin, lin('#7a4a26')*one, .7*stp(.045, .02, abs(q[:, 2]-.30+.5*(q[:, 0]-.40)**2))*(abs(q[:, 0]-.40) < .26)*(q[:, 1] < -.1))
xx = q[:, 0]-.42; lid = np.exp(-((q[:, 2]-.045-.5*xx**2*2)/.030)**2)*(abs(xx) < .22)*(q[:, 1] < -.2); skin = mix(skin, lin("#2a140c")*one, lid)
sand = ramp(.5+.10*tex(V1, P*np.array([1, .35, 1], F4), (9, 9, 9))*np.exp(-np.maximum(y+8, 0)/14)-.007*np.minimum(y+4, 14), [(0, "#7b5530"), (.5, "#b98d52"), (1, "#d9bd84")]); fog = stp(-2, 95, y)**.8; sand = mix(sand, lin("#e9d9ac")*one, fog)
col = np.where((ID == 0)[:, None], sand, och); w = stp(-.10, .25, D[I][:, 0]*0+(ln(q)*0)+ (mass(P)-face(P))); m = np.isin(ID, (1, 2)); lash = 0; col = np.where(m[:, None], mix(och, skin, w), col)
col[ID == 3] = ramp(.5+.2*tex(V1, P, (14, 14, 22)), [(0, "#6a3c18"), (.5, "#b87a34"), (1, "#e0b060")])[ID == 3]; col[ID == 4] = lin("#e9e2d2")
nl = nrm@LGT; j = np.flatnonzero((nl > 0) & (y < 14)); sh = np.ones(len(P), F4); _, _, r = march((P+nrm*.05)[j].astype(F4), np.broadcast_to(LGT, (len(j), 3)), .05, 11, 60, soft=9.); sh[j] = np.clip((r-.06)/.8, 0, 1); ao = np.ones(len(P))
for h, wt in ((.10, 2.4), (.28, 1.0), (.7, .35)): ao -= wt*np.clip(h-scene((P+nrm*h).astype(F4)), 0, 1)
ao = np.clip(ao, .15, 1); dif = np.clip(nl, 0, 1)*sh
amb = (.17+.13*np.clip(nrm[:, 2], 0, 1)+.10*np.clip(nrm[:, 0], 0, 1))*ao; bn = .12*np.clip(-nrm[:, 2]*.6+.4, 0, 1)*ao*(ID != 0)
out = col*(dif[:, None]*np.array([1., .92, .74])*1.55+amb[:, None]*np.array([.80, .95, 1.25])+bn[:, None]*np.array([1, .75, .4])); out = 1-np.exp(-out*1.35)
# ---- gok ve uzak ----
v = c.Y/H; c.px = c.ramp(v+.03*(c.noise(9, 40)-.5), [(0, "#1f5f9e"), (.25, "#4a8cc0"), (.5, "#94bfd2"), (.70, "#d9e2cf"), (.80, "#f2ead0"), (1, "#f2ead0")])
yy = np.flatnonzero(D.reshape(nh, nw, 3)[:, nw//2, 2] < 0)[0]*Q/SS                              # ufuk satiri
hill = [(0, yy-4), (18, yy-7), (34, yy-5), (52, yy-8.5), (70, yy-3), (96, yy-1), (150, yy-.4), (188, yy-3), (206, yy-5.5), (224, yy-2.5), (252, yy-4.5), (288, yy-2)]
c.fill(c.poly(list(curve(hill))+[(288, yy+3), (0, yy+3)]), c.ramp(np.clip((yy-c.Y)/8+.3*(c.noise(1.2, 2)-.5), 0, 1), [(0, "#c8b089"), (1, "#8f7f7c")]))
buf = np.zeros((nw*nh, 3)); buf[I] = np.clip(out, 0, 1)**(1/2.2); al = np.zeros(nw*nh); al[I] = 1
upz = lambda a: np.asarray(Image.fromarray((np.clip(a, 0, 1)*255).round().astype(np.uint8)).resize((c.W, c.H), Image.BICUBIC), float)/255
A = upz(al.reshape(nh, nw)); c.px = c.px*(1-A[..., None])+upz(buf.reshape(nh, nw, 3)); c.px = np.clip(c.px, 0, 1)

# ---- soldaki kucuk grup: sarilan iki adam, aslan, balik, cekirge, bicak ----
L = (-.62, -.55, .56); gxo, gyo, k = 46, 186, 1.0
T = lambda p: [(gxo+a[0]*k, gyo+a[1]*k)+tuple(b*k for b in a[2:]) for a in p]
s = c.poly(T([(-8, 0), (9, 1), (34, 6), (52, 10), (44, 12), (6, 5), (-6, 3)]), True); c.mul(c.blur(s, .9)*.75, .35)
GR = [(0, "#14161c"), (.45, "#343a44"), (.8, "#626b74"), (1, "#949c9e")]; BR = [(0, "#24140e"), (.5, "#6a4028"), (.8, "#a8744c"), (1, "#d8ac7c")]; SK = [(0, "#5a3020"), (.4, "#b87850"), (.75, "#e8b88c"), (1, "#fff0d4")]
def limb(p, st, r=2.2): m = c.stroke(T(p)); c.solid(m, st, L, r); return m
limb([(6, 0, 3.6), (6.5, -9, 4.6), (4.5, -18, 5.4)], GR); limb([(10, .4, 3.6), (10, -9, 4.6), (7, -18, 5.6)], GR); limb([(-4, .6, 3.4), (-4, -9, 4.4), (-2, -18, 5)], BR); limb([(-8, 1, 3.4), (-8, -9, 4.4), (-4.5, -18, 5.2)], BR)
c.solid(c.poly(T([(1, -17), (1, -27), (4, -33), (9, -33.5), (12, -28), (12, -17)]), True), GR, L, 5); c.solid(c.poly(T([(-9, -16), (-9.5, -26), (-6, -32), (-1, -31), (2, -26), (1.5, -16)]), True), BR, L, 5)
c.solid(c.ellipse(*T([(6.2, -38)])[0], 4.6, 5.6, 12), SK, L, 5); c.fill(c.stroke(T([(3, -37.4, .5), (5.2, -36.6, .9)])), "#3a1c10", .8)
c.solid(c.ellipse(*T([(-2.8, -36.4)])[0], 3.9, 4.8, 16), SK, L, 4); c.solid(c.poly(T([(-6.8, -35), (-7, -40), (-3.4, -42.4), (.6, -40.6), (-1.6, -38.6), (-4.6, -37.6)]), True), [(0, "#120a08"), (.7, "#3c241a"), (1, "#7a5638")], L, 2)
limb([(-5, -29, 4), (1, -30.5, 3.4), (8, -33, 2.8)], BR); c.solid(c.ellipse(*T([(10, -34)])[0], 2, 1.5), SK, L, 1.5)          # genc adamin kolu babanin boynunda
limb([(10, -29, 3.8), (3, -24, 3.2), (-5, -22, 2.8)], GR); c.solid(c.ellipse(*T([(-7, -22)])[0], 1.9, 1.6), SK, L, 1.5); c.fill(c.poly(T([(-7.6, -23.4), (-15.4, -26.6), (-8.6, -21.6)])), "#e8edf0")
# aslan basi, balik, cekirge
lx, ly = T([(-14, -34)])[0]; c.solid(np.clip(c.ellipse(lx, ly, 6.4, 6.6)+0*c.X, 0, 1), [(0, "#4a240e"), (.5, "#a2602a"), (1, "#e6ac5c")], L, 4, bump=c.noise(.5, .5)*1.6); c.solid(c.ellipse(lx-2, ly+.8, 3.8, 4), [(0, "#7a4a20"), (.6, "#d8a058"), (1, "#ffe2a0")], L, 3)
c.fill(c.ellipse(lx-3.4, ly+3, 1.8, 1.3), "#3a0f0a"); c.fill(c.ellipse(lx-3.4, ly+.7, 1, .7), "#2a120a"); c.fill(c.ellipse(lx-1, ly-.8, .6, .6), "#180a06"); c.fill(c.ellipse(lx-4.4, ly-.8, .5, .6), "#180a06")
fx, fy = T([(18, -27)])[0]; m = c.poly([(fx-7, fy), (fx-3, fy-3.4), (fx+4, fy-2.6), (fx+8, fy-.4), (fx+12, fy-3.6), (fx+11, fy), (fx+12, fy+3.4), (fx+8, fy+.8), (fx+3, fy+3), (fx-4, fy+2.8)], True); c.solid(m, [(0, "#3a4450"), (.5, "#8a9aa4"), (.8, "#ccd6d4"), (1, "#ffffff")], L, 3); c.fill(c.ellipse(fx-4, fy-.8, .7, .7), "#101418"); c.fill(c.stroke([(fx-1.6, fy-2.4, .5), (fx-.8, fy, .6), (fx-1.8, fy+2, .5)]), "#56646e", .8)
hx, hy = T([(3, -45)])[0]; ins = [(0, "#22300e"), (.5, "#6a7c2c"), (1, "#c4cc6a")]
c.solid(c.stroke([(hx-6, hy, 2.6), (hx, hy-.8, 2.8), (hx+8, hy-1.6, 1.2)]), ins, L, 1.4); c.solid(np.maximum.reduce([c.stroke([(hx+1, hy, 1.3), (hx+5, hy-6, 1), (hx+7, hy+1.4, .6)], smooth=False), c.stroke([(hx-3, hy, .6), (hx-3.4, hy+3, .5)]), c.stroke([(hx-1, hy, .6), (hx-.6, hy+3, .5)]), c.stroke([(hx-7, hy-1, .5), (hx-11, hy-3.4, .35)])]), ins, L, .8)
c.save("motherdesire")
