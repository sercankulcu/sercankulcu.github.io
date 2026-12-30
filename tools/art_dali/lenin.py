"""Six Apparitions of Lenin on a Grand Piano (1931) uzerine: los oda, piyano, haleli alti bas, oturan adam, kirazli sandalye, kapi."""
import numpy as np
from scipy.ndimage import zoom
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 224, seed=5); HZ, F = 64, 250; L = (.62, -.55, .56)
def P(x, y, z): return (144+F*x/y, HZ+F*(1.45-z)/y)
def S(pts, w):  # 3b cizgi, kalinlik metre
    return [P(*p)+(w*F/p[1],) for p in pts]
Q = lambda *p: c.poly([P(*q) for q in p])
bl = lambda col, m, a=1.: c.fill(m, col, a)
def glow(x, y, rx, ry, col, a): c.px = c.px+(np.exp(-((c.X-x)/rx)**2-((c.Y-y)/ry)**2)*a)[..., None]*np.array(col)

# ---- oda: duvar, yer, supurgelik ----
W = 5.6; yb = P(0, W, 0)[1]
c.vgrad(0, yb, [(0, "#17130c"), (.5, "#3a2d18"), (1, "#4a3719")])
c.px *= (1+(c.noise(7, 5)-.5)*.22+(c.noise(1, 1)-.5)*.06)[..., None]
fl = (c.Y >= yb).astype(float)
c.vgrad(yb, 224, [(0, "#4b341a"), (.4, "#3a2714"), (1, "#1a110a")], fl)
c.px *= (1+(c.noise(.6, 9)-.5)*.25*fl)[..., None]
for x in np.arange(-5, 5, .34): c.fill(c.stroke([P(x, W, 0)+(.3,), P(x, 1.6, 0)+(1.2,)], smooth=False)*fl, "#120b06", .5)
c.fill(Q((-6, W, .16), (6, W, .16), (6, W, 0), (-6, W, 0)), "#221809", .9); c.fill(c.stroke([P(-4, W, .16), P(4, W, .16)], .5), "#6d5128", .6)

# ---- acik kapi, disarida gun batiminda kayalar ----
x0, x1, zt = 1.40, 2.42, 2.02
op = Q((x0, W, 0), (x1, W, 0), (x1, W, zt), (x0, W, zt)); a, b = P(x0, W, zt); a2, b2 = P(x1, W, 0)
fr = Q((x0-.12, W, 0), (x1+.12, W, 0), (x1+.12, W, zt+.12), (x0-.12, W, zt+.12)); c.fill(fr, "#6b4d25"); c.fill(c.stroke([P(x0-.12, W, 0), P(x0-.12, W, zt+.12), P(x1+.12, W, zt+.12)], .7, False), "#a37c40", .8)
c.fill(op, c.ramp((c.Y-b)/(b2-b), [(0, "#6f9aa0"), (.3, "#c6cf9a"), (.5, "#fbe48a"), (.62, "#f7c65a"), (1, "#d9943e")]))
rk = c.poly([(a, 74), (a+5, 68), (a+10, 71), (a+15, 60), (a+21, 56), (a+26, 61), (a+31, 57), (a+38, 66), (a+44, 63), (a+50, 70), (a+50, 118), (a, 118)])*op
z = c.noise(3.5, 2)*9+c.noise(1.2, 1)*2.5
c.fill(rk, c.ramp(np.clip(c.light(z, (-.75, -.5, .5))*.8+.12, 0, 1), [(0, "#5b2f16"), (.4, "#a8652a"), (.7, "#e0a34c"), (1, "#ffe9a0")]))
g = op*np.clip((c.Y-100)/3, 0, 1); c.fill(g, c.ramp((c.Y-100)/30, [(0, "#f0bf62"), (1, "#c98a3c")])); c.fill(c.blur(c.poly([(a, 102), (a+30, 100), (a+50, 104), (a+50, 106), (a, 107)]), .8)*op, "#8a5224", .5)
# kapi kanadi ice dogru acik
dr = [(x1, W, 0), (x1+.10, W-.95, 0), (x1+.10, W-.95, zt), (x1, W, zt)]; c.fill(Q(*dr), "#7d5c2e")
for z0, z1 in ((.2, .85), (1.0, 1.85)): c.fill(Q((x1+.015, W-.12, z0), (x1+.09, W-.82, z0), (x1+.09, W-.82, z1), (x1+.015, W-.12, z1)), "#54390f", .8)
c.fill(c.stroke([P(*dr[1]), P(*dr[2])], .8), "#c79a52", .8)
# kapidan yere dusen isik
lt = Q((x0, W, 0), (x1, W, 0), (x1-.9, 2.9, 0), (x0-1.35, 2.9, 0)); c.fill(c.blur(lt, 1.6)*fl, "#e8a94e", .42)
glow((a+a2)/2, 85, 52, 48, (.30, .20, .07), .55)

# ---- piyano ----
k = np.array([.80, .60]); n = np.array([-.60, .80]); P0 = np.array([-1.02, 2.50])
def G(t, d, z): q = P0+k*t+n*d; return (q[0], q[1], z)
BL = 1.42
sh = Q(G(-.05, -.1, 0), G(BL+.15, -.1, 0), G(BL+.1, .9, 0), G(.9, 1.9, 0), G(-.05, 1.9, 0)); c.mul(c.blur(sh, 3), .25)
def leg(t, d):
    q = G(t, d, 0); c.solid(c.stroke([P(q[0], q[1], .6)+(.12*F/q[1],), P(q[0], q[1], .3)+(.085*F/q[1],), P(q[0], q[1], .05)+(.055*F/q[1],)], smooth=False), [(0, "#050404"), (.5, "#1b140d"), (.85, "#6d4e25"), (1, "#e2b064")], L, 3)
    c.solid(c.ellipse(*P(q[0], q[1], .03), 2.6, 2.6), [(0, "#2a1a08"), (1, "#e0a850")], L, 2)
for t, d in ((.45, 1.7), (BL-.08, .22), (.06, .22)): leg(t, d)
# govde: egri yan
def rim(z):
    u = [(BL, .28), (BL, .65), (BL-.10, .95), (BL-.34, 1.22), (BL-.50, 1.5), (BL-.62, 1.78), (BL-.85, 1.95), (.35, 1.95), (.10, 1.88), (0, 1.7)]
    return [P(*G(t, d, z)) for t, d in u]
top = curve(rim(1.0), False, 10); bot = curve(rim(.62), False, 10)
c.fill(c.poly(list(top)+list(bot[::-1])), "#0d0a08")
c.fill(Q(G(0, .28, .62), G(0, 1.7, .62), G(0, 1.7, 1.0), G(0, .28, 1.0)), "#14100b")
lidm = c.poly([P(*G(0, .28, 1.0))]+list(top))
c.fill(lidm, c.ramp((c.X-10)/150, [(0, "#1a150f"), (.4, "#31261a"), (.75, "#6a4c26"), (1, "#a87a3a")]))
c.fill(c.blur(c.poly([(120, 84), (150, 90), (128, 112), (96, 104)]), 3)*lidm, "#e2ad5c", .35)
c.fill(c.stroke(list(top[::4]), .7), "#d8a052", .65); c.fill(c.stroke([P(*G(0, .28, 1.0)), P(*G(0, 1.7, 1.0))], .7), "#80602f", .8)
# tus yatagi
c.fill(Q(G(-.0, -.20, .60), G(BL, -.20, .60), G(BL, -.20, .72), G(0, -.20, .72)), "#120d08")
c.fill(Q(G(0, -.20, .72), G(BL, -.20, .72), G(BL, .28, .72), G(0, .28, .72)), "#1c140c"); c.fill(c.stroke([P(*G(0, -.2, .72)), P(*G(BL, -.2, .72))], .8), "#9c7439", .8)
c.fill(Q(G(0, .14, .75), G(BL, .14, .75), G(BL, .14, 1.0), G(0, .14, 1.0)), "#0b0806")
c.fill(Q(G(0, .14, 1.0), G(BL, .14, 1.0), G(BL, .30, 1.0), G(0, .30, 1.0)), "#38291a")
t0, t1 = .10, BL-.10; nk = 36
c.fill(Q(G(t0, -.17, .725), G(t1, -.17, .725), G(t1, -.17, .75), G(t0, -.17, .75)), "#8e7446")
kb = Q(G(t0, -.17, .75), G(t1, -.17, .75), G(t1, .14, .75), G(t0, .14, .75)); c.fill(kb, c.ramp((c.X-40)/110, [(0, "#d8bf7e"), (.5, "#f3e2ac"), (1, "#e2c78a")]))
w = (t1-t0)/nk
for i in range(1, nk): c.fill(c.stroke([P(*G(t0+i*w, -.17, .75)), P(*G(t0+i*w, .14, .75))], .32), "#6a5128", .75)
for i in range(1, nk):
    if i % 7 in (0, 3): continue
    q = t0+i*w; c.fill(Q(G(q-.009, -.03, .765), G(q+.009, -.03, .765), G(q+.009, .14, .765), G(q-.009, .14, .765)), "#0a0705"); c.fill(Q(G(q-.009, -.03, .75), G(q+.009, -.03, .75), G(q+.009, -.03, .765), G(q-.009, -.03, .765)), "#40301c")
for q0, q1 in ((0, t0), (t1, BL)):  # yanaklar
    c.fill(Q(G(q0, -.19, .72), G(q1, -.19, .72), G(q1, -.19, .82), G(q0, -.19, .82)), "#1b130b"); c.fill(Q(G(q0, -.19, .82), G(q1, -.19, .82), G(q1, .14, 1.0), G(q0, .14, 1.0)), "#4a3620")
    c.fill(c.poly([P(*G(q0, -.19, .72)), P(*G(q0, -.19, .82)), P(*G(q0, .14, 1.0)), P(*G(q0, .14, .72))]), "#17110b")
# nota sehpasi ve karincali nota
c.fill(Q(G(.40, .25, 1.0), G(1.16, .25, 1.0), G(1.16, .33, 1.27), G(.40, .33, 1.27)), "#1a120a"); c.fill(c.stroke([P(*G(.40, .33, 1.27)), P(*G(1.16, .33, 1.27))], .9), "#b0823f", .9)
for s0, s1, col in ((.50, .78, "#efe2b8"), (.78, 1.06, "#dccb98")):
    c.fill(Q(G(s0, .24, 1.015), G(s1, .24, 1.015), G(s1, .325, 1.33), G(s0, .325, 1.33)), col)
    for j in range(7):
        for o in (0, .012):
            z = 1.055+j*.038+o; d = .24+(z-1.015)*.27; c.fill(c.stroke([P(*G(s0+.025, d, z)), P(*G(s1-.025, d, z))], .22), "#8f7a4c", .55)
def ants(d):
    r = np.random.default_rng(4)
    for i in range(34):
        s = .53+r.random()*.5; z = 1.05+r.random()*.25; s += .03*(z-1.1); x, y = P(*G(s, .24+(z-1.015)*.27, z)); h = r.random()*6.28; dx, dy = np.cos(h), np.sin(h)
        for q, e in ((-.9, .55), (0, .34), (.75, .42)): d.ellipse([(x+dx*q-e)*SS, (y+dy*q-e)*SS, (x+dx*q+e)*SS, (y+dy*q+e)*SS], fill=255)
        for q in (-.4, .1, .5): d.line([(x+dx*q-dy*1.2)*SS, (y+dy*q+dx*1.2)*SS, (x+dx*q+dy*1.2)*SS, (y+dy*q-dx*1.2)*SS], fill=170, width=1)
c.fill(c._draw(ants), "#170b05")

# ---- alti haleli bas ----
SK = [(0, "#54300f"), (.35, "#a86a24"), (.6, "#e8b04c"), (.82, "#ffe28c"), (1, "#fffbd8")]
def head(t):
    q = G(t, .10, .755); x, y = P(*q); s = F/q[1]*.0078  # s: birim, bas ~ 24 birim
    T = lambda p: [(x+u*s, y+v*s)+tuple(e*s for e in r) for u, v, *r in p]
    r = np.hypot((c.X-x)/(12*s), (c.Y-(y-12.5*s))/(13.5*s)); al = np.clip(1.25-r, 0, 1)*np.clip((y+1.5*s-c.Y)/(3*s), 0, 1)
    c.fill(np.clip(al*2.1, 0, 1)**1.4, c.ramp(np.clip(r, 0, 1.3)/1.3, [(0, "#fff6b8"), (.6, "#ffe06a"), (.8, "#f2a92e"), (1, "#a85c14")]), .88)
    c.fill(np.clip(1-abs(r-.96)/.05, 0, 1)*(al > 0), "#fff4b0", .75)
    for e in (-1, 1): c.solid(c.ellipse(x+e*6.7*s, y-11.3*s, 1.3*s, 2.1*s), SK, L, 1.3*s)
    m = c.poly(T([(-6.4, -13), (-6.3, -18), (-3.6, -21.6), (0, -22.6), (3.6, -21.6), (6.3, -18), (6.4, -13), (5.6, -8), (4.3, -4.2), (2, -2), (-2, -2), (-4.3, -4.2), (-5.6, -8)]), True)
    bp = lambda u, v, a, b, h: c.bump(x+u*s, y+v*s, a*s, b*s, h*s)
    b = bp(0, -10, 1.0, 2.6, 1.5)+bp(-3.4, -8.4, 2, 1.7, .8)+bp(3.4, -8.4, 2, 1.7, .8)-bp(-2.7, -12.2, 1.8, 1.1, 1.1)-bp(2.7, -12.2, 1.8, 1.1, 1.1)+bp(0, -18, 4.5, 3, .8)
    c.solid(m, SK, L, 6*s, bump=b)
    hr = "#4a260c"
    for e in (-1, 1):
        c.fill(c.stroke(T([(e*6.1, -16.2, .8), (e*6.5, -13.4, 1.5), (e*6.0, -10.6, .8)])), hr, .8)
        c.fill(c.stroke(T([(e*1.3, -13.2, .6), (e*3, -14, 1), (e*4.7, -13.2, .5)])), hr, .95)
        c.fill(c.stroke(T([(e*1.6, -11.9, .5), (e*2.8, -12.2, 1.0), (e*4, -11.7, .5)])), "#2a1206")
    c.fill(c.stroke(T([(-1.3, -8.2, .5), (0, -7.8, .7), (1.3, -8.2, .5)])), "#8a4c18", .7)
    c.fill(c.stroke(T([(-3.4, -6, .7), (-1.4, -7, 1.5), (0, -6.7, 1.1), (1.4, -7, 1.5), (3.4, -6, .7)])), hr)
    c.fill(c.poly(T([(-1.9, -4.7), (0, -5), (1.9, -4.7), (2.1, -2.4), (0, 1.3), (-2.1, -2.4)]), True), hr)
    c.fill(c.stroke(T([(-1.2, -5.5, .4), (0, -5.3, .6), (1.2, -5.5, .4)])), "#c87a3a")
    c.fill(c.blur(kb*np.exp(-((c.X-x)/(12*s))**2-((c.Y-y-1)/(4*s))**2), .4), "#fff0a0", .3)
for t in np.linspace(1.24, .19, 6): head(t)
glow(95, 135, 70, 40, (.20, .13, .03), .45)

# ---- oturan adam, tabure, sandalye: uzaklik fonksiyonu, odanin kendi perspektifi ----
V = lambda *a: np.array(a, np.float32); nrm = lambda a: np.sqrt((a*a).sum(-1))
def ell(p, o, r): q = p-V(*o); r = V(*r); a = nrm(q/r); return a*(a-1)/np.maximum(nrm(q/r**2), 1e-3)
def cap(p, a, b, r0, r1=None):
    r1 = r0 if r1 is None else r1; a, b = V(*a), V(*b); d = b-a; h = np.clip(((p-a)@d)/(d@d), 0, 1); return nrm(p-a-h[:, None]*d)-(r0+(r1-r0)*h)
def mn(a, b, k): h = np.clip(k-np.abs(a-b), 0, None)/k; return np.minimum(a, b)-h*h*k*.25
fw_ = V(-.72, .694, 0); rg_ = V(.694, .72, 0); MO = V(.45, 2.56, 0); MB = np.stack([rg_, fw_, V(0, 0, 1)], 1)      # adam: x sagi, y onu, z yukari
cf = V(.88, -.475, 0); cs = V(.475, .88, 0); CM = V(1.13, 2.70, 0); CB = np.stack([cf, cs, V(0, 0, 1)], 1)          # sandalye: x onu
W2M = lambda w: (V(*w)-MO)@MB
HAND = W2M(CM+CB@V(-.21, -.10, .925)); SHR, ELR = V(.200, .02, 1.02), V(.430, -.12, .850); WRR = W2M(CM+CB@V(-.315, -.115, .965))
SHL, ELL, WRL = V(-.195, .02, 1.02), V(-.265, -.04, .74), V(-.17, .20, .635)
def torso(p):
    d = mn(ell(p, (0, -.005, .60), (.180, .145, .17)), ell(p, (0, .005, .90), (.172, .118, .22)), .12); d = mn(d, cap(p, (-.15, .005, 1.035), (.15, .005, 1.035), .055), .10); return mn(d, cap(p, (0, .0, 1.04), (0, .02, 1.12), .068, .055), .08)
def suit(p):
    d = torso(p)+.006*np.sin(26*p[:, 2]+9*p[:, 0])*np.exp(-((p[:, 2]-.68)/.10)**2)
    for A, B, C_ in ((SHR, ELR, WRR), (SHL, ELL, WRL)):
        u = p-A; arm = mn(cap(p, A, B, .062, .050), cap(p, B, C_, .050, .036), .03); arm = arm+.005*np.sin(nrm(p-B)*70)*np.exp(-(nrm(p-B)/.09)**2); d = mn(d, arm, .035)
    for x in (-1, 1):
        d = mn(d, cap(p, (x*.085, .02, .555), (x*.125, .43, .545), .088, .066), .05); d = mn(d, cap(p, (x*.125, .43, .54), (x*.125, .44, .10), .064, .050), .03)
    return d
def shoes(p): return np.minimum(*[mn(cap(p, (x*.125, .43, .05), (x*.14, .62, .035), .046, .034), cap(p, (x*.125, .43, .04), (x*.125, .43, .10), .042), .03) for x in (-1, 1)])
def hand(p, W, T, up, k):
    """W: bilek, T: parmak yonu, up: elin sirti; k: parmaklarin kivrilmasi."""
    T = T/nrm(T); up = up-T*(up@T); up = up/nrm(up); s_ = np.cross(T, up); K = W+T*.085; d = mn(cap(p, W-T*.02, W+T*.02, .024, .026), cap(p, W+T*.035-s_*.012, W+T*.075-s_*.010, .024, .022), .02); d = mn(d, cap(p, W+T*.035+s_*.014, W+T*.075+s_*.016, .022, .020), .02)
    for i in range(4): q = K+s_*(i-1.5)*.0185; m1 = q+T*.036*(1-.3*k)-up*.018*k; m2 = m1+T*.030*(1-k)-up*.032*max(k, .15); d = mn(d, np.minimum(cap(p, q-T*.012, m1, .0115, .0105), cap(p, m1, m2, .0105, .009)), .006)
    return d
RT = (W2M(CM+CB@V(0, -.03, .9))-W2M(CM+CB@V(-.315, -.115, .955)))
def RH(p): q = WRR+(p-WRR)/1.2; return np.minimum(hand(q, WRR, RT, V(0, 0, 1), .75), cap(q, WRR+V(.02, -.012, -.005), WRR+RT/nrm(RT)*.075+V(.05, -.03, -.012), .013, .010))*1.2
LH = lambda p: np.minimum(hand(p, WRL+V(0, .02, .0), V(.30, .95, -.10), V(0, 0, 1), .35), cap(p, WRL+V(.022, .045, 0), WRL+V(.055, .085, -.004), .012, .009))
HO = V(0, .045, 1.285); th_ = np.radians(-16); HR = np.array([[np.cos(th_), -np.sin(th_), 0], [np.sin(th_), np.cos(th_), 0], [0, 0, 1]], np.float32)
def headf(p):
    q = (p-HO)@HR; d = mn(ell(q, (0, 0, .01), (.076, .096, .108)), ell(q, (0, .045, -.055), (.054, .060, .068)), .05); d = mn(d, cap(p, (0, .005, 1.10), (0, .03, 1.22), .052, .050), .03)
    d = mn(d, cap(q, (0, .092, .012), (0, .118, -.026), .010, .014), .015); m = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], -1); d = mn(d, ell(m, (.080, .000, -.012), (.012, .021, .032)), .008); return mn(d, ell(m, (.045, .068, -.03), (.022, .02, .022)), .03)
def hairf(p):
    q = (p-HO)@HR; d = mn(ell(q, (0, -.020, .038), (.090, .104, .098)), ell(q, (0, -.050, -.025), (.074, .062, .070)), .04); d = mn(d, ell(q, (-.02, .055, .092), (.060, .050, .030)), .03)
    a = np.arctan2(q[:, 0], -q[:, 1]-.02); w = q[:, 2]*9; d = d+.0042*np.sin(17*a+w+1.2*np.sin(3*a))+.0028*np.sin(37*a-2*w); cut = np.maximum(q[:, 1]-.030-.55*(q[:, 2]-.03), -(q[:, 2]+.070+.10*q[:, 1])); return np.maximum(d, cut*.8)
def nap(p):
    t = torso(p); z, x = p[:, 2], p[:, 0]; k = np.clip((1.10-z)/.30, 0, 1); w = .070+.080*k**.8; f = k*(.016+.013*np.sin(44*x+9*z+.6)+.007*np.sin(83*x-5*z)); low = .775+.05*np.sin(17*x+1)+.9*(x+.03)**2
    d = np.maximum(np.maximum(np.maximum(np.abs(t-.014-f)-.008, np.abs(x+.055*k)-w), low-z), np.maximum(p[:, 1]-.03, z-1.125)); o = V(0, .008, 1.125); u = p-o; ring = np.hypot(np.hypot(u[:, 0]/1.0, u[:, 1])-.062, u[:, 2]+.25*u[:, 1])-.014
    kn = np.minimum(ell(p, (0, -.075, 1.115), (.024, .020, .020)), np.minimum(cap(p, (.01, -.078, 1.115), (.062, -.098, 1.150), .010, .017), cap(p, (-.01, -.078, 1.115), (-.066, -.098, 1.140), .010, .017))); return np.minimum(d*.7, mn(ring, kn, .02))
def wood(w):
    p = (w-MO)@MB; d = np.maximum(nrm(p[:, :2]-V(0, -.01))-.175, np.abs(p[:, 2]-.435)-.022)                     # tabure
    for x, y in ((-.12, -.13), (.12, -.13), (-.12, .11), (.12, .11)): d = np.minimum(d, cap(p, (x, y, .42), (x*1.35, y*1.35, .01), .019, .014))
    q = (w-CM)@CB                                                                                              # sandalye
    for y in (-.19, .19): d = np.minimum(d, cap(q, (-.20, y, .01), (-.19, y, .46), .017, .021)); d = np.minimum(d, cap(q, (-.19, y, .46), (-.225, y, .90), .021, .017)); d = np.minimum(d, ell(q, (-.227, y, .915), (.022, .022, .020))); d = np.minimum(d, cap(q, (.19, y, .01), (.185, y, .44), .015, .021)); d = np.minimum(d, cap(q, (-.19, y, .20), (.185, y, .20), .010))
    for z0, hh in ((.88, .030), (.70, .020)):
        bow = -.215+(.88-z0)*.07-.030*(1-(q[:, 1]/.19)**2); u = np.stack([q[:, 0]-bow, np.maximum(np.abs(q[:, 1])-.185, 0), np.maximum(np.abs(q[:, 2]-z0-.018*(1-(q[:, 1]/.19)**2))-hh, 0)], -1); d = np.minimum(d, (nrm(u)-.011)*.9)
    d = np.minimum(d, cap(q, (.187, -.19, .27), (.187, .19, .27), .011)); return np.minimum(d, np.maximum(np.maximum(np.abs(q[:, 0])-.20, np.abs(q[:, 1])-.205), np.abs(q[:, 2]-.445)-.018))
def linen(w):
    q = (w-CM)@CB; x, y, z = q[:, 0]-.035, q[:, 1], q[:, 2]; a = np.arctan2(y, x); k = np.clip((.47-z)/.16, 0, 1); f = k*(.020+.017*np.sin(7*a+1)+.010*np.sin(13*a)); r = .04
    qx, qy = np.abs(x)-.185+r, np.abs(y)-.185+r; d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0))+np.minimum(np.maximum(qx, qy), 0)-r-.012-f; top = z-.480-.005*np.sin(20*x+6)*np.sin(17*y); low = .33-.045*np.sin(4*a+.6)-z; e = np.maximum(d, top); return np.maximum(mn(e, e, .01), low)*.75
rc = np.random.default_rng(9); CH = [(-.03, .01, .021), (.02, .05, .021), (.045, .0, .020), (.0, -.05, .021), (-.06, .06, .020), (.075, .055, .020), (.06, -.065, .021), (-.055, -.045, .020), (.01, .10, .020), (.005, .012, .055), (.03, -.028, .054), (-.03, .045, .054), (.13, -.02, .020), (.115, .10, .020)]
def cher(w): q = (w-CM)@CB; return np.min([nrm(q-V(x+.03, y, .478+z))-.0215 for x, y, z in CH], 0)
ST_ = [((-.03, .01, .04), (-.005, -.03, .115)), ((.03, -.028, .07), (-.005, -.03, .115)), ((.045, .0, .04), (.10, .03, .105)), ((.075, .055, .04), (.10, .03, .105)), ((.13, -.02, .04), (.165, .02, .075)), ((.115, .10, .04), (.165, .02, .075))]
def stem(w): q = (w-CM)@CB; return np.min([cap(q, (a[0]+.03, a[1], a[2]+.478), (b[0]+.03, b[1], b[2]+.478), .0045) for a, b in ST_], 0)
def cuff(p): return np.minimum(cap(p, WRR-(WRR-ELR)*.10, WRR+(WRR-ELR)*.02, .034), cap(p, WRL-(WRL-ELL)*.10, WRL+(WRL-ELL)*.03, .034))
def scene(w, mat=False):
    p = (w-MO)@MB; fs = [suit, shoes, lambda p: np.minimum(RH(p), LH(p)), headf, hairf, nap, cuff]; D = [np.full(len(p), 9., np.float32) for _ in range(11)]
    far = np.maximum(nrm((p-V(.03, .10, .70))/V(.62, .72, .86))-1, 0)*.6; i = far < .12
    for j, fn in enumerate(fs): D[j] = np.maximum(far, .12); D[j][i] = fn(p[i])*.85
    D[7] = wood(w); q = (w-CM)@CB; far = nrm(q-V(.03, 0, .47))-.33; i = far < .12
    for j, fn in enumerate((linen, cher, stem)): D[8+j] = np.maximum(far, .12); D[8+j][i] = fn(w[i])
    D = np.stack(D); return (D.min(0), D.argmin(0)) if mat else D.min(0)
def march(o, d, t0, tmax, n, eps, k=10):
    t = np.full(len(o), t0, np.float32); live = np.arange(len(o)); hit = np.zeros(len(o), bool); near = np.ones(len(o), np.float32)
    for i in range(n):
        e = scene(o[live]+d[live]*t[live, None]); near[live] = np.minimum(near[live], np.clip(e/np.maximum(t[live], .02)*k, 0, 1)); h = e < eps; hit[live[h]] = True; t[live] += np.where(h, 0, np.maximum(e*.85, eps)); live = live[~h & (t[live] < tmax)]
        if not len(live): break
    return t, hit, near
Qk = 2; ys, xs = np.mgrid[0:c.H//Qk, 0:c.W//Qk]; X2, Y2 = (xs+.5)*Qk/SS, (ys+.5)*Qk/SS; EY = V(0, 0, 1.45); LW = V(.55, -.52, .66); LW /= nrm(LW); GL = V(-.72, .45, .20); GL /= nrm(GL)
rays = np.stack([(X2-144)/F, np.ones_like(X2), (HZ-Y2)/F], -1).astype(np.float32)
box = (X2 > 120) & (Y2 > 66); fy = 1.45*F/np.maximum(Y2-HZ, 1); fbox = (Y2 > yb) & (X2 > 0); fp = np.stack([(X2-144)/F*fy, fy, 0*fy], -1)[fbox].astype(np.float32)   # yerdeki golge
_, hb, nr = march(fp, np.broadcast_to(LW, fp.shape), .01, 2.2, 45, .004, 7); g_ = np.ones(X2.shape); g_[fbox] = np.where(hb, 0, nr); ao = np.clip(scene(fp+V(0, 0, .03))/.05, 0, 1)*.5+.5; a_ = np.ones(X2.shape); a_[fbox] = ao
c.px *= (.38+.62*np.clip(zoom(g_, Qk, order=1, grid_mode=True, mode="nearest"), 0, 1))[..., None]*zoom(a_, Qk, order=1, grid_mode=True, mode="nearest")[..., None]
d = rays[box]; ln_ = nrm(d); d = d/ln_[:, None]; o_ = np.broadcast_to(EY, d.shape); t, hit, _ = march(o_, d, 1.7, 4.2, 110, .0012); P3 = o_[hit]+d[hit]*t[hit, None]; _, mt = scene(P3, True)
e = .0025; N = np.stack([scene(P3+V(*a)*e)-scene(P3-V(*a)*e) for a in np.eye(3)], -1); N /= np.maximum(nrm(N), 1e-7)[:, None]
_, sb, nr = march((P3+N*.008).astype(np.float32), np.broadcast_to(LW, P3.shape), .004, 1.6, 45, .0015, 12); lit = np.where(sb, 0, nr); ao = np.ones(len(P3))
for a in (.015, .04, .09): ao -= .28*np.clip(a-scene((P3+N*a).astype(np.float32)), 0, None)/a
ao = np.clip(ao, .15, 1); val = np.clip(.72*np.clip(N@LW, 0, 1)*lit+.22*(.55+.45*N[:, 2])*ao+.03, 0, 1); rim = np.clip(N@GL, 0, 1)**1.5*ao
RM = [[(0, "#0b0a0a"), (.3, "#2b2622"), (.6, "#55473a"), (1, "#a98a5e")], [(0, "#080504"), (.4, "#2f1c10"), (1, "#a87a48")], [(0, "#3a1c10"), (.35, "#9a6240"), (.65, "#dca275"), (1, "#ffe6c0")], [(0, "#3a1c10"), (.35, "#9a6240"), (.65, "#dca275"), (1, "#ffe6c0")], [(0, "#3c342b"), (.3, "#80766a"), (.6, "#bdb29c"), (1, "#f6eed6")],
      [(0, "#5a5140"), (.3, "#a59b80"), (.6, "#ddd4b8"), (1, "#fffbea")], [(0, "#5a5140"), (.5, "#ddd4b8"), (1, "#fffbea")], [(0, "#1a0a05"), (.35, "#5c2612"), (.65, "#a4522a"), (1, "#f0b070")], [(0, "#4c4638"), (.3, "#9a927a"), (.6, "#dad2b8"), (1, "#fffbea")], [(0, "#3a0406"), (.3, "#8c0f10"), (.6, "#d62a1c"), (1, "#ff9a70")], [(0, "#1c1c08"), (.5, "#68702a"), (1, "#b8b85c")]]
col = np.zeros_like(P3, float)
for j in range(11): k = mt == j; col[k] = c.ramp(val[k], RM[j])
p = (P3-MO)@MB; ax_ = (ELR-SHR)/nrm(ELR-SHR); h = (p-SHR)@ax_; e = p-SHR-h[:, None]*ax_; bn = (mt == 0) & (h > .115) & (h < .245) & (nrm(e) < .085)                   # beyaz kolluk, ustunde kirazlar
col[bn] = c.ramp(val[bn], RM[5]); n1 = np.cross(ax_, V(0, 0, 1)); n1 /= nrm(n1); n2 = np.cross(ax_, n1); an = np.arctan2(e@n1, e@n2)
for i in range(8): a0_, h0 = -np.pi+i*.785, .155+.046*(i % 2); u = np.hypot(np.mod(an-a0_+np.pi, 2*np.pi)*.058-np.pi*.058, h-h0); k = bn & (u < .0145); col[k] = c.ramp(val[k], RM[9])
col += rim[:, None]*np.array([.30, .20, .07])*np.where(mt == 0, .8, 1)[:, None]
im = np.zeros(X2.shape+(4,)); tmp = np.zeros((len(d), 4)); tmp[hit, :3] = np.clip(col, 0, 1); tmp[hit, 3] = 1; im[box] = tmp; big = np.stack([zoom(im[..., i], Qk, order=1, grid_mode=True, mode="nearest") for i in range(4)], -1); c.px = c.px*(1-big[..., 3:])+big[..., :3]
# kenarlar kararir
v = np.hypot((c.X-150)/190, (c.Y-118)/150); c.px *= np.clip(1.22-v**2*.75, .3, 1)[..., None]
c.save("lenin")
