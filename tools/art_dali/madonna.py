"""The Madonna of Port Lligat (ilk surum, 1949) uzerine: parcalari havada duran kemer altinda oturan Meryem; bakis yeri ve yerlesim bizim."""
import numpy as np
from PIL import Image
from kit import Canvas, SS, curve
W, H = 212, 288
c = Canvas(W, H, seed=9)
f3 = lambda *a: np.array(a, np.float32)
unit = lambda v: np.array(v, np.float32)/np.float32(np.linalg.norm(v))

# ==== uzaklik fonksiyonlari: x saga, y bize, z yukari (metre) ====
def cap(p, a, b, ra, rb):
    a, b = f3(*a), f3(*b); d = b-a; q = p-a; t = np.clip(q@d/(d@d), 0, 1)
    return np.sqrt(((q-t[:, None]*d)**2).sum(1))-(ra+(rb-ra)*t)
def ell(p, m, r, ax=None):
    q = p-f3(*m)
    if ax is not None: q = q@ax
    r = f3(*r); k = np.sqrt(((q/r)**2).sum(1)); return (k-1)*k/np.maximum(np.sqrt(((q/r**2)**2).sum(1)), 1e-5)
def smin(a, b, k):
    h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def box(p, m, r, e=.008):
    q = abs(p-f3(*m))-f3(*r)+e; return np.sqrt((np.maximum(q, 0)**2).sum(1))+np.minimum(q.max(1), 0)-e
def axes(up, side=(1, 0, 0)):
    u = unit(up); s = f3(*side); s = unit(s-u*(s@u)); return np.stack([s, np.cross(u, s), u], 1)
def fold(t): return np.sin(t)+.28*np.sin(2*t+.7)      # yuvarlak sirtli, dar dipli kivrim

HS = 1.13                                              # bas olcegi
HC, HA = (0, .045, 1.272), axes((.07, .24, 1), (1, .0, -.05))
def head(p):
    q = (p-f3(*HC))@HA/HS; x, y, z = abs(q[:, 0]), q[:, 1], q[:, 2]; q = np.stack([x, y, z], 1)
    d = ell(q, (0, 0, .012), (.077, .092, .103)); d = smin(d, ell(q, (0, .030, -.064), (.046, .052, .050)), .055)
    d = smin(d, ell(q, (.036, .056, -.030), (.026, .024, .026)), .03)                         # yanak
    d = smin(d, cap(q, (0, .088, .022), (0, .108, -.022), .007, .0125), .018)                 # burun
    d = smin(d, ell(q, (.030, .072, .004), (.020, .014, .0125)), .008)                        # goz kapagi
    d = smin(d, ell(q, (0, .084, -.054), (.019, .009, .009)), .010)                           # dudak
    d = smin(d, ell(q, (0, .070, -.090), (.018, .016, .014)), .02)
    return smin(d*HS, cap(p, (0, -.012, 1.05), (0, .022, 1.20), .050, .045), .035)
def hair(p):
    q = (p-f3(*HC))@HA/HS; x, y, z = abs(q[:, 0]), q[:, 1], q[:, 2]
    w = fold(np.arctan2(z-.02, y+.02)*3+x*110)*.0016-.006*np.exp(-(x/.006)**2)*(z > 0)      # ortadan ayrik
    d = ell(q, (0, -.012, .022), (.090, .100, .108)); d = smin(d, ell(q, (0, -.085, -.035), (.062, .048, .055)), .04)-w
    line = (y-.050)*.8+(.060-z)*.75-x*.55+.010; return np.maximum(d, np.where(z > -.10, line, 9)*.8)*HS
def arm(p, s):
    q = p*f3(s, 1, 1); x, y, z = q.T; a, b, e = (.205, -.012, .985), (.312, .075, .735), (.290, .325, .770)
    d = smin(cap(q, a, b, .062, .058), cap(q, b, e, .058, .050), .05)
    d = smin(d, cap(q, (.305, .20, .735), (.292, .30, .705), .042, .030), .06)                   # sarkan yen
    f = fold((z*1.1+y*.8-x*.5)*62+1.2*np.sin(x*21))*.0036; return np.maximum(d-f, -cap(q, e, (.285, .44, .80), .038, .046))
def dress(p):
    x, y, z = p.T; q = np.stack([abs(x), y, z], 1)
    d = box(q, (0, -.010, .80), (.212, .068, .225), .055)
    d = smin(d, cap(q, (0, -.018, 1.055), (.198, -.012, 1.000), .058, .060), .05)
    d = d-fold(x*70+2.2*np.sin(z*7)*np.sign(x))*.0036*np.clip((1.04-z)*12, 0, 1)
    d = np.maximum(d, -box(p, (0, 0, .805), (.150, .5, .192), .012))                             # govdedeki aciklik
    d = np.maximum(d, -ell(p, (0, .05, 1.112), (.078, .10, .062)))                                # yaka
    return np.minimum(d, np.minimum(arm(p, 1), arm(p, -1)))
def mantle(p):   # omuzlardan arkaya inen mavi ortu
    x, y, z = p.T; q = np.stack([abs(x), y, z], 1)
    d = smin(cap(q, (.150, -.035, 1.030), (.222, -.030, .985), .066, .078), cap(q, (.222, -.030, .985), (.325, -.005, .760), .078, .082), .05)
    d = smin(d, cap(q, (.322, -.030, .77), (.345, -.070, .42), .078, .092), .07); d = smin(d, cap(q, (.345, -.070, .42), (.370, -.060, .08), .092, .125), .06)
    f = fold((abs(x)*.9+y*1.15)*58+1.5*np.sin(z*8))*.0068
    return np.maximum(np.maximum(d-f, .012-z), np.maximum(y-.078-.10*np.clip(.95-z, 0, .2)+.008*np.sin(z*30), .125-abs(x)))
def hand(p, s):
    q = p*f3(s, 1, 1); w = f3(.288, .345, .782); dr = unit((-.22, .40, .85)); e = unit((.62, .70, -.17)); nn = np.cross(dr, e)
    d = cap(q, w-dr*.02-f3(0, .05, 0), w+dr*.01, .026, .024); d = smin(d, ell(q, w+dr*.050, (.034, .017, .043), np.stack([e, nn, dr], 1)), .02)
    for i, l in enumerate((.056, .066, .062, .046)):
        a = w+dr*.082+e*(i-1.5)*.0185; b = a+dr*l*.55+e*(i-1.5)*.004; k = b+dr*l*.5-f3(.012, 0, 0)
        d = smin(d, np.minimum(cap(q, a, b, .0098, .0092), cap(q, b, k, .0092, .0072)), .006)
    a = w+dr*.025-e*.026; b = a+dr*.030-e*.026; return smin(d, np.minimum(cap(q, a, b, .012, .010), cap(q, b, b+dr*.032-e*.004, .010, .008)), .012)
def skirt(p):
    x, y, z = p.T; q = np.stack([abs(x), y, z], 1)
    d = smin(cap(q, (.115, -.04, .51), (.150, .40, .515), .125, .105), cap(q, (.150, .40, .51), (.160, .47, .06), .105, .130), .05)
    m = smin(d, box(p, (0, .28, .30), (.15, .15, .28), .06), .10)                                 # dizler arasinda gergin kumas
    m = smin(m, cap(q, (0, .49, .04), (.25, .46, .03), .10, .11), .10)
    low = np.clip((.50-z)/.22, 0, 1); top = 1-np.clip((.52-z)/.10, 0, 1); sag = z+.42*np.maximum(.19-abs(x), 0)**1.0-.0
    f = fold(x*47+2.4*np.sin(z*6+1)+y*9)*.0125*low+fold((y*1.0+1.6*x*x)*44)*.0050*top
    f = f+fold((sag-.35*abs(x))*50)*.0070*np.exp(-((z-.40)/.12)**2)*np.exp(-(x/.17)**2)            # dizler arasinda sarkan kivrimlar
    return np.maximum(m-f, .012-z)
def feet(p):
    q = np.stack([abs(p[:, 0]), p[:, 1], p[:, 2]], 1); d = ell(q, (.150, .575, .034), (.040, .085, .032))
    for i in range(5): d = smin(d, cap(q, (.122+.0145*i, .640-.006*i, .022), (.121+.0155*i, .664-.010*i, .018), .0115-.0011*i, .0095-.0009*i), .008)
    return d

# ==== cocuk ve yastik ====
K = f3(0, .115, .700)
def cushion(p):
    x, y, z = (p-K).T; a, b = abs(x)/.135, abs(y)/.100; t = .045*np.sqrt(np.clip(1-a**2.6, 0, 1)*np.clip(1-b**2.6, 0, 1))
    d = np.maximum(np.maximum(abs(z)-t-.004, abs(x)-.137+.018*np.cos(b*1.5)*b), abs(y)-.102+.012*np.cos(a*1.5))*.7
    q = np.stack([abs(x), abs(y), z], 1); return np.minimum(d, ell(q, (.137, .100, 0), (.013, .013, .012)))
C = K+f3(0, .0, .068)                                                                            # yastiga degmez
def kid(p):   # bas, eller, ayaklar
    q = p-C; d = ell(q, (.004, .012, .196), (.047, .050, .054)); d = smin(d, ell(q, (.005, .034, .176), (.030, .026, .026)), .02)
    d = smin(d, ell(q, (.005, .064, .188), (.006, .007, .007)), .008); d = smin(d, cap(q, (0, 0, .125), (.003, .006, .165), .020, .020), .015)
    for a, b, e in (((-.096, .060, .112), (-.120, .078, .128), (-.137, .086, .146)), ((.092, .066, .150), (.106, .084, .176), (.110, .092, .197))):
        d = np.minimum(d, smin(cap(q, a, b, .0135, .0130), cap(q, b, e, .0125, .007), .008))
    for s, h in ((-1, 0.), (1, .012)):
        d = np.minimum(d, smin(cap(q, (s*.046, .135, .012+h), (s*.050, .150, -.052+h), .020, .015), cap(q, (s*.050, .152, -.056+h), (s*.057, .185, -.062+h), .015, .011), .012))
    return d
def kidhair(p):
    x, y, z = (p-C).T; d = ell(p-C, (.004, .003, .205), (.052, .053, .053))-.0022*np.sin(x*150+z*60)*np.sin(z*140-y*70); return np.maximum(d, (y-.034)*.8+(.225-z)*.6)
def tunic(p):
    q = p-C; x, y, z = q.T
    d = cap(q, (0, .0, .018), (0, .002, .108), .060, .046); d = smin(d, cap(q, (-.030, .0, .118), (-.082, .045, .108), .029, .025), .02); d = smin(d, cap(q, (.030, .0, .118), (.080, .050, .140), .029, .025), .02)
    d = smin(d, cap(q, (-.030, .02, .010), (-.046, .118, .016), .040, .036), .02); d = smin(d, cap(q, (.030, .02, .010), (.046, .118, .028), .040, .036), .02)
    d = d-fold((x*.6+y*.8-z*.5)*105)*.0024; return np.maximum(d, -box(np.stack([x+.305*y, y, z-.083], 1), (0, 0, 0), (.0235, .3, .0255), .002))

# ==== kemer, taban ====
def blk(m, r, tilt=0, panel=0):
    a = np.radians(tilt); R = np.array([[np.cos(a), 0, -np.sin(a)], [0, 1, 0], [np.sin(a), 0, np.cos(a)]], np.float32); m = f3(*m)
    def fn(p):
        q = (p-m)@R; d = box(q, (0, 0, 0), r)
        return np.maximum(d, -box(q, (0, r[1], 0), (r[0]-.045, .018, r[2]-.050), .003)) if panel else d
    return fn
AZ, AR, AY = 1.30, .70, -.34
def vou(a0, a1, off, dz=0, dx=0):     # kemer tasi: yay parcasi
    am, ah = np.radians((a0+a1)/2), np.radians((a1-a0)/2); o = f3(np.cos(am)*off+dx, AY, AZ+np.sin(am)*off+dz)
    def fn(p):
        q = p-o; r = np.hypot(q[:, 0], q[:, 2]); a = np.arctan2(q[:, 2], q[:, 0])-am
        k = np.stack([r-AR, q[:, 1], a*np.clip(r, .4, 1)], 1); d = box(k, (0, 0, 0), (.105, .135, ah*AR))
        return np.minimum(d, box(k, (.085, .02, 0), (.030, .135, ah*AR-.004)))*.9                 # dis silme
    return fn
S1 = "tas"
def pillar(s, dz):
    x = s*.70
    return [(blk((x, AY, .085), (.150, .175, .060)), S1), (blk((x+s*.012, AY, .40+dz*.5), (.108, .135, .205), s*1.2, 1), S1), (blk((x-s*.010, AY, .885+dz), (.108, .135, .205), -s*1.6, 1), S1), (blk((x+s*.006, AY, 1.185+dz*.6), (.145, .170, .042), s*.8), S1)]
def shellf(p):   # ucu yukarida tarak kabugu
    q = p-f3(0, -.20, 2.035); x, y, z = q.T; a = np.arctan2(x, -z+.02); r = np.hypot(x, z-.02)
    d = ell(q, (0, -.01, -.085), (.150, .062, .125))-.0062*np.cos(a*19)*np.clip(r/.13, 0, 1)
    d = np.maximum(d, -(y+.012)); return smin(d, box(q, (0, 0, .040), (.048, .016, .016), .006), .02)
def egg(p):
    q = p-f3(0, -.20, 1.640); r = .0475-.09*q[:, 2]*.10; return np.sqrt((q[:, 0]**2+q[:, 1]**2)/(r/.0475)**2+(q[:, 2]*.76)**2)-.0475
# on basamaktaki kucuk nesneler
ZT = -.205
def lemon(m, an):
    ax = axes((np.cos(an), np.sin(an), .12), (0, 0, 1)); return lambda p: smin(ell(p, m, (.040, .040, .050), ax), cap(p, f3(*m)-ax[:, 2]*.044, f3(*m)+ax[:, 2]*.062, .010, .008), .022)
def fish(p):   # havada, yandan
    q = p-f3(.235, .84, -.115); x, y, z = q.T; z = z-.03*np.cos(x*9)+.028; q = np.stack([x, y, z], 1); t = np.clip((x+.17)/.32, 0, 1)
    h = .050*np.maximum(np.sin(np.pi*t**.72), 0)**.75+.005; d = (np.sqrt((y/.55)**2+z**2+1e-8)-h)*.5; d = np.maximum(d, abs(x+.01)-.16)
    tl = np.maximum(abs(y)-.005, np.maximum(-(x-.125), np.maximum(x-.205+.9*np.maximum(.045-abs(z), 0), abs(z)-.012-(x-.125)*.62)))*.7
    fn = np.maximum(abs(y)-.004, np.maximum(abs(x+.01-.6*(z-.05))-.040, abs(z-.050)-.022))*.7
    return np.minimum(np.minimum(d, tl), fn)
def whelk(p):   # sarmal deniz kabugu
    a0 = f3(.575, .80, ZT+.058); ax = axes((.85, .30, .22), (0, 0, 1)); q = (p-a0)@ax; r = np.hypot(q[:, 0], q[:, 1]); t = q[:, 2]; th = np.arctan2(q[:, 1], q[:, 0])
    w = .058*np.clip(1-(t+.02)/.13, 0, 1)*np.clip((t+.105)/.085, 0, 1)**.6; step = ((t/.028+th/6.283) % 1); return np.maximum((r-w-.007*np.sin(step*np.pi)*np.clip(w*30, 0, 1))*.6, np.maximum(t-.106, -.100-t))
UR, UM = .058, f3(-.40, .83, ZT+.062)
def urchin(p): return ell(p, UM, (UR, UR, UR*.86))
def nail(p): return np.minimum(cap(p, (-.70, -.20, 1.03), (-.665, .02, .985), .0085, .0095), ell(p, (-.664, .024, .984), (.020, .008, .020), axes((0, 0, 1))))
BLK = "s"
GROUPS = [((-.51, -.21, -.01), (.51, .70, 1.42), [(head, "ten"), (hair, "sac"), (dress, "kirmizi"), (lambda p: np.minimum(skirt(p), mantle(p)), "mavi"), (feet, "ten"), (lambda p: np.minimum(hand(p, 1), hand(p, -1)), "ten")]),
 ((-.16, -.0, .66), (.16, .33, 1.04), [(cushion, "yastik"), (kid, "ten"), (kidhair, "sac2"), (tunic, "beyaz")]),
 ((-.88, -.54, .0), (-.52, .06, 1.27), pillar(-1, .030)+[(nail, "demir")]), ((.52, -.54, .0), (.88, -.12, 1.27), pillar(1, .012)),
 ((-.96, -.50, 1.24), (.96, -.16, 2.24), [(vou(4, 34, .012), S1), (vou(38, 66, .035, .012), S1), (vou(147, 176, .020, .010), S1), (vou(116, 142, .050, .020, -.012), S1)]),
 ((-.17, -.34, 1.56), (.17, -.04, 2.12), [(shellf, "sedef"), (egg, "yumurta")]),
 ((-.94, -.60, -.40), (.94, 1.0, .45), [(blk((0, .08, -.062), (.60, .56, .048)), S1), (blk((0, .15, -.275), (.66, .82, .070)), S1), (blk((0, -.06, .205), (.335, .235, .165), 0, 0), S1)]),
 ((-.48, .72, -.26), (.72, .92, -.02), [(lemon((-.215, .85, ZT+.040), .5), "limon"), (lemon((-.085, .80, ZT+.040), 2.3), "limon"), (fish, "balik"), (whelk, "sedef"), (urchin, "kestane")])]
FN = [(g, fn, m) for g, (_, _, l) in enumerate(GROUPS) for fn, m in l]; MAT = [m for _, _, m in FN]
def scene(p, ids=False):
    out = np.full(len(p), 9, np.float32); who = np.zeros(len(p), int); j = 0
    for lo, hi, l in GROUPS:
        g = np.sqrt((np.maximum(np.maximum(f3(*lo)-p, p-f3(*hi)), 0)**2).sum(1)); k = np.flatnonzero(g < .06)
        o = g+.03
        if len(k):
            s = p[k]; b = np.full(len(k), 9, np.float32); w = np.zeros(len(k), int)
            for i, (fn, _) in enumerate(l): d = fn(s); w[d < b] = j+i; b = np.minimum(b, d)
            o[k] = b; q = b < out[k]; who[k[q]] = w[q]
        out = np.minimum(out, o); j += len(l)
    return who if ids else out

# ==== kamera ====
Q = 2; rw, rh = int(W*4/3*Q), int(H*4/3*Q); YAW, DIST, FF = np.radians(-17), 4.5, 446.
AIM, SCR = f3(0, 0, .96), (96, 119)
cam = AIM+DIST*f3(np.sin(YAW), np.cos(YAW), 0); fw = unit(AIM-cam); rt = f3(np.cos(YAW), -np.sin(YAW), 0); dn = f3(0, 0, -1)
def proj(p):
    q = np.atleast_2d(p)-cam; k = FF/(q@fw); return np.stack([SCR[0]+q@rt*k, SCR[1]+q@dn*k], 1)
gy, gx = np.mgrid[0:rh, 0:rw].astype(np.float32); gx = (gx+.5)*W/rw; gy = (gy+.5)*H/rh
D = (fw+((gx-SCR[0])/FF)[..., None]*rt+((gy-SCR[1])/FF)[..., None]*dn).reshape(-1, 3).astype(np.float32); D /= np.linalg.norm(D, axis=1, keepdims=True)
def march(o, d, t0, t1, n, hit=.0012, soft=0):
    t = np.full(len(d), t0, np.float32); live = np.arange(len(d)); res = np.ones(len(d), np.float32); ok = np.zeros(len(d), bool)
    for _ in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(soft*h/t[live], 0, 1))
        ok[live] = h < hit; t[live] += np.maximum(h*.8, hit*.5); live = live[(h >= hit) & (t[live] < t1)]
        if not len(live): break
    return t, ok, res
t, ok, _ = march(np.broadcast_to(cam, D.shape), D, 3.3, 5.6, 80)
P = (cam+D*t[:, None])[ok]; ident = scene(P, True); mat = np.array(MAT)[ident]; n = np.zeros_like(P); e = .0018
for v in np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], np.float32): n += v*scene(P+v*e)[:, None]
n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-9
S = unit(-rt*.62-dn*.62-fw*.60)                                                                # isik sol ustten, biraz onden
sh = march(P+n*.008, np.broadcast_to(S, P.shape), .010, 1.5, 40, .0008, 13)[2]
ao = np.ones(len(P), np.float32)
for h, k in ((.015, 5), (.045, 3.2), (.11, 1.5)): ao -= k*np.clip(h-scene(P+n*h), 0, .05)*.8
ao = np.clip(ao, .15, 1); dif = np.clip(n@S, 0, 1)*sh; back = np.clip(n@(rt*.8-fw*.5), 0, 1)
v = np.clip(dif*.74+ao*(.20+.16*back+.05*np.clip(n[:, 2], 0, 1)), 0, 1)
RM = {"tas": [(0, "#2c2a30"), (.2, "#6a655f"), (.42, "#a3957e"), (.68, "#d9c7a0"), (1, "#fff4d4")],
 "ten": [(0, "#3a1d14"), (.2, "#84503a"), (.42, "#c08a66"), (.68, "#eabd92"), (1, "#ffe9c8")],
 "sac": [(0, "#100805"), (.25, "#33190e"), (.6, "#6b3b1f"), (1, "#96562c")], "sac2": [(0, "#4a2810"), (.3, "#8d5a26"), (.65, "#cf9a4c"), (1, "#f8d88c")],
 "kirmizi": [(0, "#2a0a10"), (.2, "#5e1a20"), (.45, "#a23a34"), (.72, "#d66b52"), (1, "#f8b08c")],
 "mavi": [(0, "#0a1230"), (.2, "#1a2f62"), (.45, "#2f5a9c"), (.72, "#5f93cc"), (1, "#bfe0f2")],
 "yastik": [(0, "#3a200a"), (.25, "#83551a"), (.55, "#c8932f"), (.8, "#eec65e"), (1, "#fff0b4")],
 "beyaz": [(0, "#4a4a5a"), (.25, "#8d8b94"), (.5, "#c9c3b8"), (.75, "#f1ead8"), (1, "#fffdf2")],
 "sedef": [(0, "#4a2e26"), (.25, "#94685a"), (.5, "#d3a58c"), (.75, "#f2d6bc"), (1, "#fff8ea")],
 "yumurta": [(0, "#4c5260"), (.25, "#8b9099"), (.5, "#cbc8c0"), (.75, "#f4eedd"), (1, "#fffef6")],
 "limon": [(0, "#4a3806"), (.25, "#947210"), (.5, "#d8b01e"), (.75, "#f6da48"), (1, "#fff6b0")],
 "balik": [(0, "#16222e"), (.25, "#43586a"), (.5, "#8399a5"), (.75, "#c6d2d2"), (1, "#fafcf2")],
 "kestane": [(0, "#0c0610"), (.4, "#2e1836"), (1, "#7a4a80")], "demir": [(0, "#141414"), (.4, "#3c3a3a"), (1, "#b8aea0")]}
col = np.zeros((len(P), 3))
for k, st in RM.items(): m = mat == k; col[m] = c.ramp(v[m]**.92, st)
hv = S-D[ok]; hv /= np.linalg.norm(hv, axis=1, keepdims=True); sp = np.clip((n*hv).sum(1), 0, 1)**34*sh
for k, a in (("ten", .07), ("sac", .16), ("limon", .3), ("balik", .45), ("sedef", .25), ("yumurta", .15), ("yastik", .15), ("demir", .5)): col[mat == k] += (sp[mat == k]*a)[:, None]
def paint(m, a, hexs): col[:] = col*(1-(m*a)[:, None])+c.ramp(v, [(0, "#120806"), (.75, hexs), (1, hexs)])*(m*a)[:, None]
soft = lambda d, w: np.clip(1.5-d/w, 0, 1)
# yuz: inik goz kapaklari, kaslar, dudak
q = (P-f3(*HC))@HA/HS; fc = (ident == 0) & (q[:, 1] > .03); x, z = abs(q[:, 0]), q[:, 2]; u = (x-.031)/.019
paint(fc*soft(abs(z+.0045-.0045*u*u), .0028)*(abs(u) < 1.1), .92, "#4a2417")
paint(fc*soft(abs(z-.034+.005*u*u-.002*u), .0024)*(abs(u) < 1.15), .60, "#6e4028")
paint(fc*np.clip(1.6-np.hypot(x/.019, (z+.0555)/.0085)*1.3, 0, 1), .75, "#b8483e"); paint(fc*soft(abs(z+.0555), .0016)*(x < .017), .55, "#6a2420")
paint(fc*np.exp(-((x-.045)/.018)**2-((z+.030)/.018)**2), .22, "#e08468")
q = P-C; fk = (ident == 7) & (q[:, 1] > .02); x, z = abs(q[:, 0]-.005), q[:, 2]
paint(fk*soft(np.hypot((x-.019)*.75, z-.195), .0036), .9, "#3a1c14"); paint(fk*soft(np.hypot(x*.45, z-.168), .0030), .7, "#b04a40")
# balik: sirt koyu, goz, pul
q = P-f3(.235, .84, -.115); m = mat == "balik"; zz = q[:, 2]-.03*np.cos(q[:, 0]*9)+.028; col[m] *= (1-.50*np.clip(zz[m]/.035, 0, 1))[:, None]
col[m] *= (1+.10*np.sin(q[m, 0]*230+zz[m]*150)*np.sin(q[m, 0]*230-zz[m]*150)*(abs(q[m, 0]) < .12))[:, None]
paint(m*soft(np.hypot(q[:, 0]+.128, zz-.010), .0065), 1, "#101010"); paint(m*soft(abs(q[:, 0]+.095+3*zz**2*3), .0026)*(abs(zz) < .035), .5, "#38424a")
# tasta hafif damar; etekte altin serit
G = np.random.default_rng(3); m = mat == "tas"; w = P[m]; g = sum(np.sin(w@(G.normal(size=3)*f)+G.uniform(0, 6)) for f in (7, 11, 17, 26, 40, 60)); col[m] *= (1+.013*g)[:, None]
m = (mat == "mavi")*soft(abs(P[:, 2]-.045), .007); paint(m, .8, "#eec25a")
img = np.zeros((rh*rw, 3)); img[ok] = np.clip(col, 0, 1); img = img.reshape(rh, rw, 3); al = ok.astype(float).reshape(rh, rw)

# ==== gok, koy ====
HZ = SCR[1]
c.vgrad(0, HZ, [(0, "#2f86ae"), (.35, "#66aebf"), (.68, "#a9d2c2"), (.88, "#ecdfa4"), (1, "#f8e4a0")])
b = np.clip((c.noise(3, 13)-.57)*5, 0, 1)*np.clip(1-abs(c.Y-74)/42, 0, 1); c.fill(c.blur(b, .8), "#fdf3d2", .65)
c.vgrad(HZ, H, [(0, "#d8dcb4"), (.02, "#84b8b8"), (.09, "#4e97a8"), (.5, "#2c7088"), (1, "#184a62")])
s = np.clip((c.Y-HZ)/150, .02, 1); c.fill((c.Y > HZ+1)*np.clip((c.noise(.55, 8)-.58)*6, 0, 1)*(1-s*.5), "#cfe6d2", .42)
def land(pts, base, seed):   # burun: ustu isikli, dibi golgeli kayalik
    pts = [(x, y-10) for x, y in pts]; base -= 10
    m = c.poly(list(curve(pts))+[(pts[-1][0], base), (pts[0][0], base)]); z = c.noise(5, 4)*7+c.noise(2, 1.6)*1.2; g = np.clip(c.light(z, (-.7, -.6, .55))*.8+.1, 0, 1)
    c.fill(c.blur(c.shift(m[::-1], 0, 0)*0+np.roll(m[::-1], int((2*base-H)*SS), 0)*(c.Y > base), 1), "#3d6a68", .55); c.fill(m, c.ramp(g, [(0, "#5a4a44"), (.45, "#a07c56"), (.8, "#dcb87c"), (1, "#f8e2ac")])); c.fill(m, "#cfcaa4", .42); c.fill(c.stroke([(pts[0][0], base), (pts[-1][0], base)], .7, False), "#f2ecc8", .7)
land([(108, 129), (124, 125), (138, 124), (152, 121), (168, 122), (184, 117), (200, 114), (214, 115)], 131, 1)
land([(-2, 118), (10, 117), (22, 121), (36, 124), (50, 127), (62, 131)], 133, 2)
# tabanin suya dusen golgesi
g = proj(np.array([[-.66, .97, -.52], [.66, .97, -.52], [.66, -.67, -.52], [-.66, -.67, -.52]])); c.mul(c.blur(c.poly([(x+5, y) for x, y in g]), 3.5), .42)

# ==== sahne tuvale, ip, dikenler ====
up = lambda g: np.asarray(Image.fromarray(g.astype(np.float32)).resize((c.W, c.H), Image.BILINEAR), float)
a = up(al); c.fill(np.clip(a, 0, 1), np.clip(np.stack([up(img[..., i]) for i in range(3)], -1)/np.maximum(a[..., None], .02), 0, 1))
c.fill(c.stroke(proj(np.array([[0, -.21, 1.840], [0, -.20, 1.700]])), .55, False), "#4a4238", .95)
k = np.arange(170)+.5; zz = 1-2*k/170; th = k*2.39996; d = np.stack([np.sqrt(1-zz**2)*np.cos(th), np.sqrt(1-zz**2)*np.sin(th), zz], 1); d = d[(d[:, 2] > -.45)]; d = d[np.argsort(d[:, 1])]
for lit in (0, 1):
    l = [np.c_[proj(np.array([UM+w*UR*.9, UM+w*(UR+.034)])), [.95, .35]] for w in d if (w@S > .35) == bool(lit)]
    c.fill(np.maximum.reduce([c.stroke(q, smooth=False) for q in l]), ("#2a1632", "#8a5a92")[lit])
c.save("madonna", 128)
