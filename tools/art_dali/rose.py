"""The Rose / Meditative Rose (1958) uzerine: acik gokte asili dev kirmizi gul, sari ova, iki kucuk insan, bir su damlasi."""
import numpy as np
from scipy.ndimage import binary_dilation, binary_fill_holes, gaussian_filter, grey_closing, map_coordinates
from kit import Canvas, SS, curve
c = Canvas(216, 288, seed=5); H = 249
nz = lambda v: v/np.linalg.norm(v, axis=-1, keepdims=True)
L = nz(np.array([-.62, -.60, .58]))

# ---- gok ve ova ----
c.vgrad(0, H, [(0, "#1f62ae"), (.3, "#3f86c6"), (.62, "#79b2da"), (.86, "#b9d8e2"), (1, "#eee6c2")])
c.vgrad(H, 288, [(0, "#e9cd84"), (.08, "#deb659"), (.4, "#c8923a"), (1, "#8a5a22")])
g = np.clip((c.Y-H)/39, 0, 1)
c.px *= 1+((c.noise(.6, 9)-.5)*.10*(c.Y > H)*(1-g)+(c.noise(1.3, 12)-.5)*.26*(c.Y > H)*g)[..., None]
c.fill(np.exp(-((c.Y-H)/1.1)**2), "#b9b08a", .75)

# gulun ovaya dusen yumusak golgesi ve iki insan
c.fill(c.blur(c.ellipse(150, 267, 46, 6), 3.4), "#6e421c", .55)
def person(x, y, h, parts, skin, hair, hx):
    """parts: (renk, noktalar) listesi; noktalar boya gore oranli (x, y, kalinlik)."""
    c.fill(c.blur(c.stroke([(x, y, .16*h), (x+.9*h, y+.12*h, .2*h), (x+1.9*h, y+.26*h, .16*h)], smooth=False), .35), "#7a4c20", .75)
    for col, pts in parts:
        m = c.stroke([(x+a*h, y+b*h, w*h) for a, b, w in pts], smooth=False); c.fill(m, col); c.mul(m*np.clip((c.X-x-hx*h*.5)/(.14*h), 0, 1)*(pts[-1][1] > -1), .7)
    c.fill(c.ellipse(x+hx*h, y-.91*h, .085*h, .10*h), skin); c.fill(c.ellipse(x+hx*h-.02*h, y-.95*h, .095*h, .07*h), hair)
person(58, 269, 14.5, [("#2c2f3d", [(-.10, 0, .10), (-.04, -.46, .15)]), ("#2c2f3d", [(.12, 0, .10), (.04, -.46, .15)]), ("#ece4d2", [(0, -.48, .2), (0, -.74, .24)]),
       ("#ece4d2", [(.08, -.76, .08), (.24, -.92, .09), (.34, -1.12, .09)]), ("#ece4d2", [(-.1, -.76, .08), (-.16, -.44, .07)])], "#c98f66", "#33190f", .01)
person(70, 270.5, 13, [("#c98f66", [(-.06, 0, .07), (-.05, -.2, .08)]), ("#c98f66", [(.07, 0, .07), (.05, -.2, .08)]), ("#6a86a8", [(0, -.18, .34), (0, -.34, .27), (0, -.5, .16)]),
       ("#6a86a8", [(0, -.5, .17), (0, -.75, .21)]), ("#c98f66", [(-.1, -.74, .06), (-.2, -.45, .06)]), ("#c98f66", [(.1, -.74, .06), (.17, -.45, .06)])], "#c98f66", "#3a1c10", -.02)

# ---- gul: her tac yaprak uc boyutlu bir yuzey, derinlik tamponuna nokta nokta basilir ----
rng = np.random.default_rng(21)
ax = nz(np.array([.30, -.50, .80]))                       # gulun baktigi yon (x sag, y asagi, z bize)
e1 = nz(np.cross(ax, [0, 1., 0])); e2 = np.cross(ax, e1); B = np.stack([e1, e2, ax])
CX, CY = 106, 122; DROP = (89, 168)
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))

def petal(phi, ln, lean, wide, curl, base, lift, spiral, k):
    """phi yon, ln boy, lean disa yatma, wide yarim aci, curl kenar kivrimi; (N,M,3) nokta dondurur."""
    N, M = 620, 860; s = np.linspace(0, 1, N)[:, None]; u = np.linspace(-1, 1, M)[None]
    ph = rng.uniform(0, 6.28, 4)
    lu = ln*(1-.20*np.abs(u)**2.2-.42*np.abs(u)**7+.05*np.exp(-(u/.13)**2)+.022*np.sin(u*7+ph[0])+.014*np.sin(u*13+ph[1]))
    if ln < 40: lu = ln*(1-.10*np.abs(u)**2-.25*np.abs(u)**8+.012*np.sin(u*5+ph[0]))   # gobek sakin
    cl = curl*(.80+.34*np.sin(u*3.1+ph[2])+.16*np.sin(u*8+ph[3]))
    th = 1.45*(1-sm(s/.38))+lean*sm(s/.38)+cl*np.clip((s-.76)/.24, 0, 1)**1.5
    ds = 1/N; r = base+lu*np.cumsum(np.sin(th), 0)*ds; h = lift+lu*np.cumsum(np.cos(th), 0)*ds
    w = wide*(.42+.58*sm(s/.62)); a = phi+u*w
    r = r+spiral*u*sm(s/.4)+.05*ln*np.clip(np.abs(u)-.72, 0, 1)**2*12*sm((s-.3)/.4)*np.clip(curl, 0, 1)
    r = r+ln*(.016 if ln > 40 else .005)*np.sin(u*9+ph[1]+s*3)*sm(s)+ln*(.010 if ln > 40 else .002)*np.sin(u*21+ph[2])*np.clip((s-.6)/.4, 0, 1)             # hafif dalga
    r = np.maximum(r, .3)
    return np.stack([r*np.cos(a), r*np.sin(a), h], -1)@B*1.13

PET = []
for i in range(6):  PET.append((i*2.4, 33+i*.7, -.13+.03*i, 1.9, .12+.12*i, 1.2+i*1.5, 12-i*.6, 2.0))
for i in range(6):  PET.append((1.1+i*2.4, 38+i*1.7, .06+.035*i, 1.30, 1.0+.1*i, 6.5+i*1.6, 6-i*.5, 2.4))
for i in range(8):  PET.append((.4+i*2.4, 50+i*2.0, .30+.05*i, 1.12, 1.5+.08*i, 9+i*.8, 1-i*.6, 3))
for i in range(8):  PET.append((2.0+i*2.4, 67+i*1.2, .80+.07*i, .98, 1.75, 11, -4-i, 3))
W, HH = c.W, c.H; zb = np.full(W*HH, -1e9); nb = np.zeros((W*HH, 3)); ib = np.full(W*HH, -1); eb = np.zeros(W*HH)
# isik yonunden golge haritasi
lx = nz(np.cross(L, [0, 1., 0])); ly = np.cross(L, lx); SN = 640; sb = np.full(SN*SN, -1e9)
def put(buf, idx, z):
    o = np.argsort(z); i, z = idx[o], z[o]; best = np.full(buf.size, -1e9); src = np.full(buf.size, -1); best[i] = z; src[i] = o
    k = best > buf; buf[k] = best[k]; return k, src[k]
for n, q in enumerate(PET):
    P = petal(*q, n); du, dv = np.gradient(P, axis=1), np.gradient(P, axis=0); nr = np.cross(du, dv); nr /= np.linalg.norm(nr, axis=-1, keepdims=True)+1e-9
    nr = np.where(nr[..., 2:] < 0, -nr, nr).reshape(-1, 3); p = P.reshape(-1, 3)
    edge = np.broadcast_to(np.linspace(0, 1, P.shape[0])[:, None], P.shape[:2]).ravel()
    x, y = ((p[:, 0]+CX)*SS).astype(int), ((p[:, 1]+CY)*SS).astype(int); ok = (x >= 0) & (x < W) & (y >= 0) & (y < HH)
    idx = np.where(ok, y*W+x, 0); z = np.where(ok, p[:, 2], -1e9); k, s = put(zb, idx, z); nb[k] = nr[s]; ib[k] = n; eb[k] = edge[s]
    X, Y = ((p@lx*2.6+SN/2).astype(int).clip(0, SN-1), (p@ly*2.6+SN/2).astype(int).clip(0, SN-1)); put(sb, Y*SN+X, p@L)
zb, nb, ib, eb = zb.reshape(HH, W), nb.reshape(HH, W, 3), ib.reshape(HH, W), eb.reshape(HH, W); m = (ib >= 0).astype(float)
hole = binary_fill_holes(m > .5) & (m < .5)
sb = grey_closing(sb.reshape(SN, SN), 3); z0 = np.where(m > 0, zb, 0)
nb = np.stack([gaussian_filter(nb[..., i], 1.1) for i in range(3)], -1); nb /= np.linalg.norm(nb, axis=-1, keepdims=True)+1e-9
p = np.stack([c.X-CX, c.Y-CY, z0], -1); u, v, d = p@lx*2.6+SN/2, p@ly*2.6+SN/2, p@L
sh = np.zeros_like(d); off = [(i, j) for i in (-4, -2, 0, 2, 4) for j in (-4, -2, 0, 2, 4)]
for i, j in off: sh += map_coordinates(sb, [v+j, u+i], order=0, mode="nearest") > d+2.2
sh = gaussian_filter(sh/len(off), 1.5)
# cukur yerler koyulasir: cevre bizden ne kadar onde
ao = np.zeros_like(d)
for r, w in ((1.5, .30), (4, .36), (9, .34)):
    mm = gaussian_filter(m, r*SS)+1e-6; ao += w*np.clip((gaussian_filter(z0*m, r*SS)/mm-z0)/(r*1.5), 0, 1)
dif = np.clip(nb@L, 0, 1); sky = .5-.5*nb[..., 1]; hv = nz(L+np.array([0, 0, 1])); sp = np.clip(nb@hv, 0, 1)**22
val = (.14+.20*sky*.8+.70*dif*(1-.86*sh)+.10*(nb[..., 2]))*(1-.72*ao)
RED = [(0, "#1c0308"), (.16, "#4d060f"), (.34, "#8c0d17"), (.54, "#c41c20"), (.74, "#e5392f"), (.92, "#f4654f"), (1, "#fb9580")]
col = c.ramp(np.clip(val+sp*.05*(1-sh)*(1-ao), 0, 1), RED)
col += (np.array([.10, .015, .02])*(eb**10*(1-ao))[..., None])
c.fill(m, col); c.fill(gaussian_filter(binary_dilation(hole, iterations=3).astype(float), 1), "#3a050c")

# su damlasi: isik giren yani koyu, cikan yani parlak
dx, dy = DROP; dr = c.poly([(dx+a*1.3, dy+b*1.3) for a, b in ((-.6, -5.6), (2.6, -1.6), (3.9, 2), (2.4, 5), (-.6, 5.6), (-3.4, 4), (-3.9, .8), (-2.6, -3))], True)
c.mul(c.blur(c.shift(dr, 1.6, 1.8), .8)*(1-dr)*.95, .12)
q = np.clip(((c.X-dx)*.62+(c.Y-dy)*.6)/5.4*.5+.5, 0, 1); c.fill(dr, c.ramp(q, [(0, "#6d0a14"), (.45, "#b81d22"), (.8, "#f4654f"), (1, "#fb9580")]))
c.fill(c.ellipse(dx-1.5, dy-1.2, .95, 1.5, 25), "#ffffff"); c.fill(c.stroke([(dx-1.2, dy+4.6, .4), (dx+1.6, dy+4.2, .8), (dx+3, dy+2, .4)]), "#ffe0d4", .8)
c.save("rose", colors=140)
