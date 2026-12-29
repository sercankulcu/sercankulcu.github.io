"""The Railway Station at Perpignan (1965) uzerine: isiktan hac, havada asili adam, vagon, Angelus koyluleri. Yerlesim bizim."""
import numpy as np
from PIL import Image
from kit import Canvas, SS
W, H = 288, 214
c = Canvas(W, H, seed=11); CX, CY, HZ = 170., 88., 172.
f3 = lambda *a: np.array(a, np.float32)

# ==== uzaklik alanlari (x yan, y one, z yukari; metre) ====
def cap(p, a, b, ra, rb=None):
    rb = ra if rb is None else rb; a, b = f3(*a), f3(*b); d = b-a; q = p-a; t = np.clip(q@d/(d@d), 0, 1)
    return np.sqrt(((q-t[:, None]*d)**2).sum(1))-(ra+(rb-ra)*t)
def path(p, pts, rs, k=.03):
    d = cap(p, pts[0], pts[1], rs[0], rs[1])
    for i in range(1, len(pts)-1): d = smin(d, cap(p, pts[i], pts[i+1], rs[i], rs[i+1]), k)
    return d
def ell(p, m, r, tilt=0):
    q = p-f3(*m)
    if tilt: a, b = np.cos(tilt), np.sin(tilt); q = np.stack([q[:, 0], q[:, 1]*a-q[:, 2]*b, q[:, 1]*b+q[:, 2]*a], 1)
    r = f3(*r); k = np.sqrt(((q/r)**2).sum(1)); return (k-1)*k/np.maximum(np.sqrt(((q/r**2)**2).sum(1)), 1e-5)
def smin(a, b, k):
    h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def box(p, m, r, e=.01):
    q = abs(p-f3(*m))-f3(*r)+e; return np.sqrt((np.maximum(q, 0)**2).sum(1))+np.minimum(q.max(1), 0)-e
def disk(p, m, r, h, ax):   # ekseni ax olan yassi silindir
    q = p-f3(*m); o = [i for i in range(3) if i != ax]; a = np.hypot(q[:, o[0]], q[:, o[1]])-r; b = abs(q[:, ax])-h
    return np.minimum(np.maximum(a, b), 0)+np.hypot(np.maximum(a, 0), np.maximum(b, 0))-.004
def low(*d): return np.minimum.reduce(d)
def mir(p): q = p.copy(); q[:, 0] = abs(q[:, 0]); return q

shift = lambda f, z: (lambda p: f(p+f3(0, 0, z)))

def render(parts, sc, at, az, el, light, bb, dist=9., amb=.2, fill=.25, Q=2.2):
    """parts: (fonksiyon, renk rampasi); sc birim/metre; at modelin sifir noktasinin ekrandaki yeri; bb ekran kutusu."""
    x0, y0, x1, y1 = bb; w, h = int((x1-x0)*Q), int((y1-y0)*Q); az, el = np.radians(az), np.radians(el)
    C = f3(np.sin(az)*np.cos(el), np.cos(az)*np.cos(el), np.sin(el)); fw = -C; rt = np.cross(fw, f3(0, 0, 1)); rt /= np.linalg.norm(rt); dn = np.cross(fw, rt)
    gy, gx = np.mgrid[0:h, 0:w].astype(np.float32); gx = (x0+(gx+.5)/Q-at[0])/sc; gy = (y0+(gy+.5)/Q-at[1])/sc
    D = (fw*dist+gx[..., None]*rt+gy[..., None]*dn).reshape(-1, 3).astype(np.float32); D /= np.linalg.norm(D, axis=1, keepdims=True)
    scene = lambda p: np.min([f(p) for f, _ in parts], 0)
    def march(o, d, t0, t1, n, hit, soft=0):
        t = np.full(len(d), t0, np.float32); live = np.arange(len(d)); ok = np.zeros(len(d), bool); res = np.ones(len(d), np.float32)
        for _ in range(n):
            if not len(live): break
            s = scene(o[live]+d[live]*t[live, None])
            if soft: res[live] = np.minimum(res[live], np.clip(soft*s/t[live], 0, 1))
            ok[live] = s < hit; t[live] += np.maximum(s*.75, hit*.5); live = live[(s >= hit) & (t[live] < t1)]
        return t, ok, res
    O = np.broadcast_to(C*dist, D.shape).astype(np.float32); t, ok, _ = march(O, D, dist-2.6, dist+2.6, 80, .0025)
    P = (O+D*t[:, None])[ok]; ident = np.array([f(P) for f, _ in parts]).argmin(0); n = np.zeros_like(P); e = .003
    for v in f3([1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]): n += v*scene(P+v*e)[:, None]
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6)
    S = (rt*light[0]+dn*light[1]-fw*light[2]).astype(np.float32); S /= np.linalg.norm(S)
    sh = march(P+n*.012, np.broadcast_to(S, P.shape), .015, 1.4, 32, .001, 12)[2]
    ao = np.ones(len(P), np.float32)
    for a, k in ((.03, 5), (.09, 2.4)): ao -= k*np.clip(a-scene(P+n*a), 0, .08)*.8
    ao = np.clip(ao, .1, 1); dif = np.clip(n@S, 0, 1)*sh; back = np.clip(n@(-fw-dn*.5), 0, 1)
    v = np.clip(dif*.85+ao*(amb*.5+fill*back), 0, 1); col = np.zeros((len(P), 3))
    for i, (_, st) in enumerate(parts): k = ident == i; col[k] = c.ramp(v[k], st)
    im = np.zeros((h*w, 3)); im[ok] = col; al = ok.astype(np.float32); X0, Y0 = int(x0*SS), int(y0*SS); nw, nh = int((x1-x0)*SS), int((y1-y0)*SS)
    up = lambda g: np.asarray(Image.fromarray(g.reshape(h, w).astype(np.float32)).resize((nw, nh), Image.BILINEAR), float)
    a = up(al); I = np.stack([up(im[:, i]) for i in range(3)], -1)/np.maximum(a[..., None], .02)
    A = np.zeros((c.H, c.W)); J = np.zeros((c.H, c.W, 3)); ya, xa, yb, xb = max(Y0, 0), max(X0, 0), min(Y0+nh, c.H), min(X0+nw, c.W)
    A[ya:yb, xa:xb] = a[ya-Y0:yb-Y0, xa-X0:xb-X0]; J[ya:yb, xa:xb] = I[ya-Y0:yb-Y0, xa-X0:xb-X0]; return np.clip(A, 0, 1), np.clip(J, 0, 1)

# ==== renkler: hepsi altin isikla boyanmis ====
SKIN = [(0, "#1c0e08"), (.25, "#5d3219"), (.55, "#b9753c"), (.8, "#efb668"), (1, "#ffeab0")]
JACK = [(0, "#0f0b09"), (.25, "#2b2018"), (.55, "#624832"), (.8, "#a27a49"), (1, "#e6bd78")]
PANT = [(0, "#0c0b0c"), (.25, "#241f1d"), (.55, "#4b4035"), (.8, "#7f6848"), (1, "#c9a870")]
FACE = [(0, "#5a3018"), (.25, "#a8683a"), (.55, "#dc9c5c"), (1, "#ffe2a6")]
BODI = [(0, "#120b0c"), (.25, "#33211f"), (.55, "#674742"), (.8, "#a17a5c"), (1, "#e4bd86")]
TROU = [(0, "#0d0d10"), (.25, "#26272b"), (.55, "#5a5649"), (.8, "#a78f61"), (1, "#f5d796")]
DRES = [(0, "#0b0f14"), (.25, "#1f2c37"), (.55, "#4d6264"), (.8, "#a09a74"), (1, "#f8dda0")]
APRO = [(0, "#101014"), (.25, "#303a44"), (.55, "#74806f"), (.8, "#c4b684"), (1, "#ffecb6")]
RUST = [(0, "#170b07"), (.25, "#47200f"), (.55, "#985024"), (.8, "#d8924a"), (1, "#ffe09a")]
LINE = [(0, "#241a12"), (.25, "#66523a"), (.55, "#b89d6e"), (.8, "#ecd49c"), (1, "#fff6d2")]
WOOD = [(0, "#120a06"), (.25, "#3a2212"), (.55, "#805027"), (.8, "#c98f4c"), (1, "#ffdc94")]
SACK = [(0, "#160e08"), (.25, "#43301d"), (.55, "#80623c"), (.8, "#b58f58"), (1, "#ecca8c")]
HAIR = [(0, "#090504"), (.4, "#28150c"), (.75, "#6e4423"), (1, "#dba458")]

# ==== gok ve isiktan hac ====
dx, dy = c.X-CX, c.Y-CY; R = np.hypot(dx, dy); TH = np.radians(-4)
base = c.ramp(np.clip(R/215, 0, 1), [(0, "#f6d071"), (.12, "#d39a40"), (.3, "#94602a"), (.55, "#54391f"), (.8, "#2f2619"), (1, "#1a1812")])
c.px[:] = base*(.90+.20*c.noise(9, 26))[..., None]
ang = np.arctan2(dy, dx); q = np.random.default_rng(3); ray = np.zeros_like(R)          # ince yan isinlar
for _ in range(46): a0, wd = q.uniform(-np.pi, np.pi), q.uniform(.012, .05); ray += q.uniform(.2, 1)*np.exp(-(np.angle(np.exp(1j*(ang-a0)))/wd)**2)
c.fill(np.clip(ray, 0, 1)*np.exp(-R/85), "#f3bf5c", .38)
arms = np.zeros_like(R); edge = np.zeros_like(R)
for i, tw in enumerate((.225, .27, .215, .25)):                                         # sag, asagi, sol, yukari
    a = TH+i*np.pi/2; al = dx*np.cos(a)+dy*np.sin(a); ac = -dx*np.sin(a)+dy*np.cos(a); hw = 3.5+np.maximum(al, 0)*tw; s = .7+np.maximum(al, 0)*.012
    m = np.clip((hw-abs(ac))/s+.5, 0, 1)*(al > 0); arms = np.maximum(arms, m*(.80+.20*np.cos(ac/hw*np.pi*.5)))
    edge = np.maximum(edge, np.exp(-((hw-abs(ac))/(.8+al.clip(0)*.012))**2)*(al > 0))
beam = arms*np.clip(1.12-R/330, .3, 1)
c.fill(beam, c.ramp(np.clip(R/190, 0, 1), [(0, "#fff8d8"), (.18, "#ffe9a4"), (.45, "#f6c665"), (.75, "#d9983f"), (1, "#ab6c2c")]), .90)
c.fill(edge*np.exp(-R/150), "#fff3c0", .5); c.fill(np.exp(-(R/21)**2), "#fffbe6", .9)

# ==== deniz ====
sea = np.clip((c.Y-HZ)*SS+.5, 0, 1); lit = np.clip(np.exp(-((dx+(c.Y-HZ)*.1)/(24+(c.Y-HZ)*.45))**2)*1.05+.10, 0, 1)
g = (c.noise(.45, 7)-.5)*np.clip((c.Y-HZ)/14, .2, 1)
c.fill(sea, c.ramp(np.clip(lit*.8+g*.9, 0, 1), [(0, "#16211f"), (.25, "#38473a"), (.5, "#8c7d49"), (.75, "#e0b45d"), (1, "#fff0b4")]))
c.fill(np.exp(-((c.Y-HZ)/.8)**2)*np.exp(-(dx/120)**2), "#ffeeb0", .7)
for pts in ([(0, 165), (18, 164), (42, 167), (74, 170), (104, 172.3), (0, 173)], [(288, 168), (268, 167), (246, 170), (226, 172.3), (288, 173)]): c.fill(c.poly(pts), "#5b4022", .85)

# ==== soluk Isa: isigin icinde, dikenli tac ====
def ibody(p):
    q = mir(p); d = ell(q, (0, 0, -.42), (.165, .115, .25)); d = smin(d, box(q, (.07, .055, -.31), (.085, .045, .055), .04), .08)
    d = smin(d, ell(q, (0, -.01, -.75), (.125, .09, .22)), .09); d = smin(d, cap(q, (0, .02, -.17), (.17, 0, -.20), .05, .05), .06)
    d = smin(d, path(q, [(.18, 0, -.20), (.47, .0, -.10), (.75, .0, .02)], [.062, .043, .028]), .05); d = smin(d, ell(q, (.33, 0, -.16), (.11, .04, .05)), .03)
    d = smin(d, ell(q, (.80, .01, .035), (.055, .02, .034)), .03); d = smin(d, cap(p, (0, .02, -.18), (.01, .07, -.06), .055), .05)
    for z in (-.50, -.57, -.64): d = d+.006*np.exp(-((q[:, 2]-z+abs(q[:, 0])*.35)/.012)**2)*(q[:, 0] > .03)
    return d
def bow(f, y, z, a, b=0):   # basi boyundan one egip yana cevirir
    ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b)
    def g(p):
        u, v = p[:, 1]-y, p[:, 2]-z; v2, u2 = v*ca+u*sa, u*ca-v*sa
        return f(np.stack([p[:, 0]*cb+v2*sb, u2, v2*cb-p[:, 0]*sb], 1).astype(np.float32))
    return g
def face(p):   # tepe .24, cene 0; yuz +y yonunde
    q = mir(p); d = ell(p, (0, -.005, .145), (.074, .094, .100)); d = smin(d, ell(p, (0, .040, .050), (.046, .046, .056)), .05); d = smin(d, cap(q, (.020, .078, .148), (.048, .062, .146), .012), .02)
    d = d+.012*np.exp(-((q[:, 0]-.032)/.018)**2-((p[:, 2]-.126)/.012)**2)*(p[:, 1] > 0)
    d = smin(d, path(p, [(0, .086, .132), (0, .106, .096), (0, .092, .086)], [.008, .013, .011]), .014)
    d = smin(d, cap(q, (0, .084, .060), (.018, .078, .059), .007), .008); d = d+.005*np.exp(-((p[:, 2]-.052)/.005)**2)*(p[:, 1] > .05)*(q[:, 0] < .025)
    return smin(d, ell(q, (.074, -.012, .118), (.010, .018, .030)), .012)
def lids(p): q = mir(p); return cap(q, (.019, .0835, .118), (.044, .073, .117), .0045)
def ihead(p): return face(p)
def ihair(p):
    q = mir(p); x, y, z = p.T; d = np.maximum(ell(p, (0, -.018, .150), (.092, .106, .108)), np.minimum(y-.035, .7*(.172-z)+.012*(abs(p[:, 0])/.05)**2*0))
    d = smin(d, path(q, [(.082, -.01, .14), (.092, .005, .03), (.075, .03, -.10)], [.026, .030, .014]), .04); d = smin(d, ell(p, (0, .058, .022), (.040, .034, .046)), .02)
    return d+.003*np.sin(q[:, 0]*170+8*np.sin(z*16))
def crown(p):
    q = p-f3(0, -.012, .172); a = np.arctan2(q[:, 0], q[:, 1]); r = np.hypot(q[:, 0], q[:, 1]*.9); z = q[:, 2]; d = []
    for k in range(3): d.append(np.hypot(r-.105-.008*np.cos(5*a+k*2.1), z-.012*np.sin(5*a+k*2.1))-.008)
    b = (a*8/np.pi+.5) % 1-.5; d.append(np.maximum(np.hypot(b*.045, (z-(r-.105)*1.0*np.sign(np.sin(a*8)))*.8)-.006, abs(r-.112)-.022)*.7)
    return low(*d)
PALE = [(0, "#6a3812"), (.25, "#a8692c"), (.55, "#dfa24f"), (.8, "#fbdc8f"), (1, "#fffbe0")]; DRK = [(0, "#2a1206"), (.5, "#5c300f"), (1, "#b87a38")]
A, I = render([(ibody, PALE)]+[(bow(f, .035, -.045, .34, .22), k) for f, k in ((ihead, PALE), (lids, DRK), (ihair, DRK), (crown, DRK))], 92, (CX, 50), -8, 2, (-.55, -.65, .5), (84, 22, 256, 150), fill=.3)
fade = np.clip((122-c.Y)/52, 0, 1)*np.clip((86-abs(dx))/44, 0, 1); c.fill(A*np.clip(fade, 0, 1), I, .56)

# ==== yuk vagonu: gokten cikan duz vagonun ustunde kasa ====
def bogie(p): return low(*[disk(p, (s*.40, y, -.30), .155, .035, 0) for s in (-1, 1) for y in (-1.25, -.85, .85, 1.25)], *[cap(p, (-.4, y, -.30), (.4, y, -.30), .03) for y in (-1.25, -.85, .85, 1.25)], *[box(p, (s*.46, y, -.25), (.03, .36, .05)) for s in (-1, 1) for y in (-1.05, 1.05)])
def frame(p): return low(*[box(p, (s*.42, 0, -.06), (.05, 1.62, .07)) for s in (-1, 1)], *[box(p, (0, y, -.05), (.45, .05, .05)) for y in np.linspace(-1.58, 1.58, 7)], box(p, (0, 0, .03), (.50, 1.65, .025)), *[cap(p, (s*.30, 1.62, -.05), (s*.30, 1.78, -.05), .03) for s in (-1, 1)], *[disk(p, (s*.30, 1.80, -.05), .085, .015, 1) for s in (-1, 1)])
def trailer(p):
    q = p.copy(); rib = .014*np.clip(np.cos(p[:, 1]*2*np.pi/.29)*6-4.2, 0, 1); z = p[:, 2]; q[:, 2] = z+p[:, 0]**2*.18
    return box(q, (0, -.02, .78), (.47, 1.50, .55), .05)-rib*(abs(z-.78) < .46)
def door(p): return low(box(p, (-.235, 1.49, .78), (.205, .02, .46)), box(p, (.235, 1.49, .78), (.205, .02, .46)), *[cap(p, (x, 1.525, .34), (x, 1.525, 1.22), .014) for x in (-.05, .05)])
def twheel(p): return low(*[disk(p, (s*.40, y, .13), .115, .05, 0) for s in (-1, 1) for y in (-1.0, -.72, 1.15)])
CAR = [(0, "#160b07"), (.25, "#3f2114"), (.55, "#7d4a2a"), (.8, "#c38b4e"), (1, "#ffe6a6")]
IRON = [(0, "#0a0807"), (.25, "#221b17"), (.55, "#4c3e30"), (.8, "#94784f"), (1, "#ffe7ad")]
A, I = render([(bogie, IRON), (frame, IRON), (trailer, CAR), (door, CAR), (twheel, IRON)], 22, (66, 46), 50, -22, (.62, .55, .50), (10, 0, 122, 80), dist=5.5, amb=.35, fill=.16)
c.fill(c.blur(A, 4), "#ffcf70", .22); c.fill(A, I)

# ==== havada asili adam: ayak tabanlari bize donuk ====
def suit(p):
    q = mir(p); d = ell(q, (0, 0, 1.18), (.20, .14, .33)); d = smin(d, cap(q, (0, 0, 1.40), (.18, 0, 1.39), .08), .06)
    d = smin(d, path(q, [(.19, 0, 1.39), (.47, .02, 1.42), (.72, .06, 1.50)], [.078, .062, .052]), .05)
    return np.maximum(d, .80-q[:, 2])+.004*np.sin(q[:, 0]*50+q[:, 2]*22)
def pants(p): q = mir(p); return smin(path(q, [(.09, 0, .88), (.21, .03, .48), (.32, -.02, .12)], [.105, .08, .062]), ell(q, (0, 0, .88), (.17, .13, .13)), .06)+.002*np.sin(q[:, 2]*48+q[:, 0]*30)
def shoes(p): q = mir(p); return smin(ell(q, (.36, .07, .045), (.060, .155, .055)), ell(q, (.34, -.03, .08), (.055, .065, .075)), .04)
def hands(p):
    q = mir(p); d = ell(q, (.81, .075, 1.53), (.055, .028, .045))
    for i in range(4): d = smin(d, cap(q, (.84, .08, 1.555-.022*i), (.935, .09, 1.60-.036*i), .013, .010), .012)
    return smin(d, cap(q, (.79, .09, 1.56), (.83, .11, 1.625), .014, .011), .015)
def fneck(p): return cap(p, (0, 0, 1.40), (0, .02, 1.52), .055)
def shair(p): return np.maximum(ell(p, (0, -.018, .150), (.090, .106, .112)), np.minimum(p[:, 1]-.020, .200-p[:, 2]))
def stache(p): q = mir(p); return low(cap(q, (0, .098, .074), (.040, .090, .078), .011, .009), cap(q, (.040, .090, .078), (.062, .080, .105), .008, .006))
def shirt(p): return np.maximum(ell(p, (0, .012, 1.25), (.19, .145, .32)), np.maximum(abs(p[:, 0])-.012-.18*np.maximum(p[:, 2]-1.16, 0), 1.0-p[:, 2]))
A, I = render([(shift(f, .95), s) for f, s in ((suit, TROU), (pants, TROU), (shoes, RUST), (hands, SKIN), (fneck, FACE), *[(bow(f, .01, 1.46, .80), k) for f, k in ((face, FACE), (shair, HAIR), (stache, HAIR))], (shirt, LINE))], 36, (CX, 104), 14, -47, (-.35, .75, .55), (CX-46, 56, CX+46, 152), dist=2.9, amb=.3, fill=.25)
c.fill(c.blur(A, 2.2), "#fff3c4", .55); c.fill(A, I)

# ==== kiyi: iki yanda toprak, ortada koy ====
sh = 186+15*np.exp(-((c.X-172)/44)**2)-5*np.clip((70-c.X)/70, 0, 1)-4*np.clip((c.X-236)/52, 0, 1)+(c.noise(200, 5)-.5)*3
gr = np.clip((c.Y-sh)*SS+.5, 0, 1); near = np.exp(-(dx/95)**2); v = np.clip(.62*near+.16-(c.Y-186)/75+(c.noise(.5, 6)-.5)*.42+(c.noise(2, 14)-.5)*.3, 0, 1)
c.fill(gr, c.ramp(v, [(0, "#130d08"), (.25, "#3b2814"), (.5, "#7b5427"), (.75, "#c48e44"), (1, "#f4cf7c")]))
c.fill(np.exp(-((c.Y-sh)/.7)**2)*near, "#ffeab0", .75)
def cast(x, y, w, l):   # isiktan uzaga dusen golge
    s = np.sign(x-CX); c.fill(c.blur(c.poly([(x-w, y-1.5), (x+w, y-1.5), (x+s*l+w*1.2, y+l*.17+2), (x+s*l-w*1.2, y+l*.17+4), (x-w*.8, y+2.5)], True), 1.1)*gr, "#0b0705", .72)

# ==== kucuk sandal ====
bx, by = 196, 179
c.fill(c.blur(c.poly([(bx-9, by+1), (bx+9, by+1), (bx+6, by+4), (bx-6, by+4)]), .7), "#2a1f12", .6)
c.fill(c.poly([(bx-10, by-3.2), (bx-6, by-1.8), (bx+6, by-1.8), (bx+10, by-3.6), (bx+7, by+1.6), (bx-7, by+1.6)]), "#3a2412"); c.fill(c.stroke([(bx-10, by-3.2, .8), (bx, by-1.5, .8), (bx+10, by-3.6, .8)]), "#f2c878")

# ==== cuvallar ve el arabasi ====
def sack(m, r, up, tilt=0):
    def f(p):
        q = p-f3(*m); b = box(p, m, r, .13)*.8+.03*(q[:, 0]**2+q[:, 1]**2); a = np.arctan2(q[:, 0], q[:, 1]); t = f3(*up); n = f3(*m)+t*1.0; e = n+t*.16
        b = b+.012*np.sin(a*7+q[:, 2]*8)*np.clip(q@t/(t@t), 0, 1)+.007*np.sin(q[:, 2]*17+2*np.sin(q[:, 0]*9+q[:, 1]*7))
        return smin(b, low(cap(p, n-t*.1, e, .055, .070)+.007*np.sin(a*8)), .06)
    return f
def barrow(p):   # y one: tekerlek onde
    q = mir(p); w = np.hypot(p[:, 1]-1.02, p[:, 2]-.24); tyre = np.hypot(np.maximum(abs(w-.215)-.02, 0), np.maximum(abs(p[:, 0])-.02, 0))-.012; a = np.arctan2(p[:, 2]-.24, p[:, 1]-1.02)
    sp = np.maximum(np.maximum(abs(np.sin(a*2))*w-.018, w-.22), abs(p[:, 0])-.016)*.6
    d = low(tyre, sp, disk(p, (0, 1.02, .24), .045, .06, 0), path(q, [(.09, 1.10, .25), (.20, .25, .40), (.27, -.62, .56)], [.028, .03, .024]), cap(q, (.22, -.12, .46), (.24, -.16, .03), .026))
    for y in np.linspace(-.1, .72, 6): d = np.minimum(d, box(p, (0, y, .445-.16*y), (.27, .035, .013)))
    return low(d, *[cap(q, (.18+.05*i*0, .74, .33+.13*i), (0, .76, .33+.13*i), .02) for i in range(3)], cap(q, (.17, .73, .28), (.19, .80, .66), .02))
sL = (.8, -.55, .42)
cast(34, 198, 20, 26)
A, I = render([(barrow, WOOD), (sack((.02, .27, .60), (.25, .37, .17), (0, -.38, .03)), SACK), (sack((-.02, .22, .90), (.23, .33, .15), (.02, .34, .05)), SACK)], 40, (34, 198), 68, 8, sL, (0, 140, 92, 212))
c.fill(A, I)

# ==== Angelus kadini: soldan yakin ====
def skirt(p):
    a = np.arctan2(p[:, 0], p[:, 1]); z = p[:, 2]; t = np.clip((1.04-z)/1.0, 0, 1); r = np.hypot(p[:, 0]*1.0, p[:, 1]*1.06)
    R0 = .150+.115*t**.65+.055*t**2+t**1.2*(.020*np.sin(a*7+1.6*np.sin(a*2)+t)+.006*np.sin(a*15+2))
    return np.maximum((r-R0)*.75, np.maximum(z-1.06, .05-z+.008*np.sin(a*7)))
def apron(p):
    a = np.arctan2(p[:, 0], p[:, 1]); z = p[:, 2]; return np.maximum(skirt(p)-.014-.004*np.sin(a*13), np.maximum(abs(a)-.92+.12*z, np.maximum(.24-z+.02*np.sin(a*5), z-1.03))*.25)
def lean(f, k=.42, z0=.95):   # govde yukari dogru one egilir
    def g(p): q = p.copy(); q[:, 1] -= k*np.maximum(p[:, 2]-z0, 0)**1.6; return f(q)
    return g
def bod(p):
    q = mir(p); x, y, z = q.T; d = ell(p, (0, 0, 1.14), (.170, .140, .24)); d = smin(d, cap(q, (0, .0, 1.33), (.125, .0, 1.315), .080), .10)
    d = smin(d, path(q, [(.155, .0, 1.28), (.205, .04, 1.08), (.085, .235, 1.135)], [.082, .074, .046], .05), .07)
    f = np.sin((z-y*.7)*62+3*np.sin(x*9))*np.exp(-((y-.05)/.13)**2)*.003+np.sin(y*85+z*20)*np.clip((y-.08)/.1, 0, 1)*.003; return d+f
def cuff(p): q = mir(p); return cap(q, (.105, .215, 1.128), (.088, .238, 1.142), .049)
def whand(p):
    q = mir(p); d = cap(q, (.085, .255, 1.155), (.03, .285, 1.20), .030, .030); d = smin(d, ell(q, (.012, .30, 1.225), (.030, .030, .055), -.3), .02)
    for i in range(3): d = smin(d, cap(q, (.03, .312-.0*i, 1.255-.028*i), (-.0, .335, 1.25-.028*i), .012), .008)
    return d
def wneck(p): return cap(p, (0, .0, 1.33), (0, .03, 1.46), .046)
def bonnet(p):
    x, y, z = p.T; o = smin(ell(p, (0, -.03, .150), (.094, .115, .112)), ell(p, (0, -.115, .135), (.072, .055, .070)), .05)+.0025*np.sin(x*70+z*40)*(y < -.02)
    e = y+.35*(z-.1)*-1; d = np.maximum(o, e-.030); b = np.maximum(ell(p, (0, -.02, .148), (.106, .125, .124)), abs(e-.030)-.012)
    return low(d, b, cap(mir(p), (.083, .02, .06), (.03, .035, -.005), .010))
def kerch(p):
    x, y, z = p.T; d = smin(ell(p, (0, -.015, 1.30), (.205, .135, .125)), ell(p, (0, .09, 1.24), (.085, .055, .08)), .06)
    return np.maximum(d, 1.20+.35*abs(x)-.1*np.clip(y, 0, 1)-z)+.004*np.sin(z*70+abs(x)*45)
def clog(p): q = mir(p); return ell(q, (.10, .24, .045), (.055, .13, .05))
cast(103, 206, 15, 46)
K = 76
A, I = render([(skirt, DRES), (apron, APRO), (lean(bod), BODI), (lean(cuff), LINE), (lean(whand), SKIN), (lean(wneck), SKIN), (lean(kerch), LINE), (clog, WOOD)]+[(lean(bow(f, .025, 1.42, .50)), k) for f, k in ((face, SKIN), (lids, HAIR), (bonnet, LINE))], K, (104, 206), 66, 4, sL, (66, 76, 146, 213))
c.fill(A, I)

# ==== Angelus erkegi: sagda, daha uzakta; yirgasi topraga sapli ====
def mleg(p):
    q = mir(p); d = smin(path(q, [(.088, 0, .86), (.098, .025, .48), (.105, -.01, .10)], [.108, .092, .076]), ell(p, (0, 0, .87), (.17, .13, .12)), .06)
    return d+.004*np.sin(q[:, 2]*70+q[:, 0]*25+2*np.sin(q[:, 1]*14))*np.exp(-((q[:, 2]-.16)/.11)**2)*.5+.0014*np.sin(q[:, 2]*46-q[:, 1]*30)*np.exp(-((q[:, 2]-.52)/.12)**2)
def mcoat(p):
    q = mir(p); x, y, z = q.T; r = np.hypot(x*.80, y*1.10); d = np.maximum((r-.150-.05*np.clip((1.05-z)/.3, 0, 1))*.8, np.maximum(z-1.30, .76-z)); d = smin(d, cap(q, (0, .0, 1.38), (.15, .0, 1.365), .088), .10)
    d = smin(d, path(q, [(.185, .0, 1.33), (.235, .02, 1.07), (.095, .225, 1.01)], [.080, .070, .048], .05), .05)
    return d+np.sin((z-y*.7)*58+3*np.sin(x*9))*np.exp(-((y-.03)/.13)**2)*.004+.012*np.exp(-(p[:, 0]/.012)**2)*(y > 0)*(z < 1.25)
def mhand(p): q = mir(p); return smin(cap(q, (.09, .25, 1.02), (.045, .285, 1.03), .032), ell(q, (.03, .30, 1.045), (.045, .026, .04)), .02)
def mhat(p): return smin(ell(p, (0, .325, .985), (.155, .030, .150), .35), ell(p, (0, .285, .965), (.085, .07, .085), .35), .03)
def mneck(p): return cap(p, (0, .0, 1.40), (0, .02, 1.53), .056)
def mhair(p): q = mir(p); return np.maximum(ell(p, (0, -.018, .150), (.086, .102, .108)), np.minimum(np.maximum(p[:, 1]-.015, .075-p[:, 2]-.5*p[:, 1]), .215-p[:, 2]+.05*(p[:, 1] > .075)))+.003*np.sin(q[:, 0]*130+p[:, 2]*60)
def mclog(p): return ell(mir(p), (.115, .07, .045), (.058, .15, .052))
def fork(p): return low(cap(p, (0, 0, .30), (.0, .0, 1.38), .016), path(p, [(-.12, 0, .0), (-.12, 0, .22), (0, 0, .32), (.12, 0, .22), (.12, 0, .0)], [.008, .012, .016, .012, .008], .02), cap(p, (0, 0, .30), (0, 0, 0), .011, .008))
mL = (-.8, -.55, .42)
cast(242, 195, 8, 44)
A, I = render([(fork, WOOD)], 52, (219, 200), 20, 3, mL, (208, 120, 230, 205))
c.fill(c.blur(c.poly([(215, 199.5), (223, 199.5), (236, 203), (229, 204)]), .8), '#0b0705', .6); c.fill(A, I)
A, I = render([(mleg, PANT), (lean(mcoat, .30), JACK), (lean(mhand, .30), SKIN), (lean(mhat, .30), HAIR), (lean(mneck, .30), SKIN), (mclog, WOOD)]+[(lean(bow(f, .02, 1.50, .55), .30), k) for f, k in ((face, SKIN), (lids, HAIR), (mhair, HAIR))], 55, (245, 195), -62, 4, mL, (210, 92, 272, 202)); c.fill(A, I)
A, I = render([(sack((0, 0, .27), (.21, .20, .28), (0, 0, .27)), SACK), (sack((.52, .1, .16), (.28, .2, .16), (.28, .02, .03)), SACK)], 33, (280, 208), -20, 10, mL, (248, 174, 288, 214))
cast(275, 207, 12, 16); c.fill(A, I)

# ==== arkasi donuk kadin (Gala), koya bakar ====
def gskirt(p):
    a = np.arctan2(p[:, 0], p[:, 1]); z = p[:, 2]; t = np.clip((1.0-z)/.6, 0, 1); r = np.hypot(p[:, 0], p[:, 1]*1.15); return np.maximum((r-.145-.075*t**.7-.012*t*np.sin(a*8+1))*.8, np.maximum(z-1.02, .42-z))
def gjack(p): q = mir(p); return low(smin(np.maximum(ell(p, (0, 0, 1.16), (.165, .115, .31)), .90-p[:, 2]), cap(q, (0, 0, 1.37), (.13, 0, 1.36), .06), .05), path(q, [(.16, 0, 1.35), (.215, .0, 1.10), (.20, .07, .88)], [.055, .046, .034]))
def gskin(p): q = mir(p); return low(cap(p, (0, 0, 1.38), (0, .01, 1.50), .046), ell(q, (.20, .085, .82), (.025, .03, .055)), path(q, [(.07, 0, .45), (.07, -.015, .28), (.065, 0, .08)], [.052, .050, .030]), ell(p, (0, .04, 1.57), (.07, .08, .10)))
def ghair(p): return ell(p, (0, .0, 1.60), (.105, .11, .115))+.004*np.sin(p[:, 0]*90)
def gshoe(p): return ell(mir(p), (.07, .05, .035), (.04, .11, .04))
s = c.poly([(150, 206.5), (158, 206.5), (150, 214), (134, 214)]); c.fill(c.blur(s, 1), "#0b0705", .7)
A, I = render([(gskirt, DRES), (gjack, LINE), (gskin, SKIN), (ghair, HAIR), (gshoe, HAIR)], 26, (154, 207), 172, 4, (.55, -.8, .10), (138, 158, 170, 210), amb=.35, fill=.3); c.fill(A, I)

# ==== isik herkesin ustune tasar, kenarlar kararir ====
c.fill(np.exp(-(R/62)**2)*beam, "#ffedb0", .10)
glow = np.stack([c.blur(np.clip(c.px[..., i]-.74, 0, 1), 6) for i in range(3)], -1); c.px = np.clip(c.px+glow*.45, 0, 1)
c.mul(np.clip((c.Y-203)/22, 0, 1), .7)
c.save("perpignan", colors=150)
