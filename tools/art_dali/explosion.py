"""Soft Watch at the Moment of First Explosion (c. 1954) uzerine: raftan sarkan tek buyuk saat ilk patlama aninda."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.spatial import cKDTree
from kit import Canvas, SS, curve
c = Canvas(288, 216, seed=19); R = np.random.default_rng(5)
L = np.array([-.55, -.62, .56]); L /= np.linalg.norm(L); Hv = L+np.array([0, 0, 1]); Hv /= np.linalg.norm(Hv)
GOLD = [(0, "#3a2208"), (.45, "#9a651d"), (.75, "#e3b04c"), (1, "#fff2b8")]
FNT = "C:/Windows/Fonts/BOD_B.TTF"
try: ImageFont.truetype(FNT, 20)
except OSError: FNT = "C:/Windows/Fonts/timesbd.ttf"

# ---- karanlik altin gok, uzak kiyi, dar su seridi, ova ----
H = 78; w = (c.noise(12, 44)-.5)*30
c.fill(np.ones_like(c.X), c.ramp((c.Y+w)/H, [(0, "#1c100a"), (.3, "#3a2110"), (.6, "#7a4a1c"), (.84, "#c98c38"), (1, "#f0c66c")]))
c.fill(np.exp(-((c.X-112)/74)**2-((c.Y-60)/38)**2)*(c.Y < H), "#d99a45", .34)
def coast(top, y1, col, k):
    m = c.poly(top+[(top[-1][0], y1), (top[0][0], y1)]); z = c.noise(7, 4)*17+c.noise(2.4, 1.6)*6
    c.fill(m, c.ramp(np.clip(c.light(z, (-.8, -.5, .5))*.8+.12, 0, 1), col), k); return m
coast([(-2, 58), (6, 55), (13, 58), (20, 56), (27, 62), (36, 61), (42, 66), (51, 66), (58, 71), (68, 73), (78, 77), (84, 78.4)], 79, [(0, "#4b2c18"), (.4, "#8c5a2a"), (.7, "#d29a4c"), (1, "#ffe2a0")], 1)
c.vgrad(H, 92, [(0, "#e9cd8c"), (.12, "#a9a688"), (.5, "#6f8588"), (1, "#8f8c70")])
c.fill(((c.Y > H) & (c.Y < 92))*(c.noise(.5, 12) > .6), "#e6d6a0", .4)
c.fill(np.clip((c.Y-H)/1, 0, 1)*(c.Y < 87)*np.clip((78-c.X)/26, 0, 1)*(.5+.5*c.noise(.5, 10)), "#8a5e30", .7)
c.vgrad(92, 216, [(0, "#a87c44"), (.08, "#7d5129"), (.3, "#4a2c18"), (.65, "#28170e"), (1, "#150c08")])
c.px *= 1+((c.noise(.8, 6)-.5)*.24*(c.Y > 92))[..., None]

# ---- raf ----
yE = lambda x: 127+(x-144)*.035
g = 1+((c.noise(.9, 9)-.5)*.42)[..., None]; xl = 58
up = c.poly([(xl, yE(xl)), (92, 89), (292, 89), (292, yE(292))]); fr = c.poly([(xl, yE(xl)), (292, yE(292)), (292, 220), (xl+3, 220)])
c.mul(c.blur(c.poly([(xl+2, 132), (xl+4, 220), (xl-26, 220), (xl-10, 150)]), 5), .55)
c.fill(up, np.clip(c.ramp((c.X-60)/230, [(0, "#d8a765"), (.5, "#c08a48"), (1, "#a06c38")])*g, 0, 1))
c.fill(fr, np.clip(c.ramp((c.Y-126)/92, [(0, "#8a5a30"), (.3, "#64401f"), (.7, "#3e2514"), (1, "#25150c")])*g, 0, 1))
c.fill(c.stroke([(xl, yE(xl)), (292, yE(292))], 1, False), "#f3d190", .85); c.fill(c.stroke([(xl, yE(xl)+1), (xl+3, 218)], .8, False), "#b98650", .6)
c.fill(c.stroke([(92, 89), (292, 89)], .7, False), "#e3bb78", .55)

# ---- saatin yuzeyi: u,v -> x, y, z ----
sp = lambda t, k=.05: k*np.logaddexp(0, t/k); E0 = -.20; CX = 172
def S(u, v):
    A, B = sp(E0-v), sp(v-E0); q = np.clip(1-u*u, 0, 1)
    wd = 70-13*A-47*np.clip(B, 0, 2)**1.1+95*np.clip(B-.55, 0, 2)**2
    x = CX+u*wd-15*B*B+8*A+10*np.sin(B*3.6)-5*np.clip(B*1.4, 0, 1)
    y = yE(x)-(52+13*q)*A+63.5*B+11*u*B*B+5*np.sin(u*3.2+.6)*np.clip(B, 0, 1)*(1-.5*B)-3*A*np.sin(u*4)
    z = -44*A+18*np.sin(np.clip(A/.8, 0, 1)*np.pi)*q+(10*np.sin(u*3.7+.7+B*1.5)*np.clip(B*1.6, 0, 1))
    return x, y, z
# ---- kadran ve bos kasanin dokulari ----
N = 1000; mm = N/2
def dial(nums=True):
    im = Image.new("RGB", (N, N), "#b07a24"); d = ImageDraw.Draw(im)
    e = lambda r, col: d.ellipse([mm-r*mm, mm-r*mm, mm+r*mm, mm+r*mm], fill=col)
    e(1, "#a8701f"); e(.975, "#e6b352"); e(.91, "#fbe09a"); e(.88, "#6d4312"); e(.86, "#b9cdd2"); e(.79, "#e4e9e0"); e(.42, "#d3dcd8")
    for i in range(60):
        a = i*np.pi/30; r0 = .80 if i % 5 else .775; d.line([mm+np.cos(a)*r0*mm, mm+np.sin(a)*r0*mm, mm+np.cos(a)*.835*mm, mm+np.sin(a)*.835*mm], fill="#2a2c34", width=4 if i % 5 else 10)
    f = ImageFont.truetype(FNT, 165)
    for i in range(1, 13):
        if i in GONE: continue
        a = i*np.pi/6; t = Image.new("L", (260, 260), 0); ImageDraw.Draw(t).text((130, 130), str(i), font=f, fill=255, anchor="mm")
        t = t.rotate(-np.degrees(a)); im.paste("#1b2230", (int(mm+np.sin(a)*.61*mm-130), int(mm-np.cos(a)*.61*mm-130)), t)
    a = 2.45; d.polygon([(mm+np.cos(b)*r*mm, mm+np.sin(b)*r*mm) for b, r in ((a-np.pi/2, .66), (a-np.pi/2+.10, .40), (a, .035), (a+np.pi/2, .12), (a+np.pi, .035), (a-np.pi/2-.10, .40))], fill="#141420")
    d.ellipse([mm-30, mm-30, mm+30, mm+30], fill="#9a651d"); d.ellipse([mm-14, mm-14, mm+14, mm+14], fill="#fff2b8")
    return np.asarray(im, float)/255
def inner():
    im = Image.new("RGB", (N, N), "#4a2c10"); d = ImageDraw.Draw(im); d.ellipse([22, 22, N-22, N-22], fill="#e0a94a"); d.ellipse([44, 44, N-44, N-44], fill="#7a4c1c"); d.ellipse([80, 80, N-80, N-80], fill="#24140a")
    return np.asarray(im, float)/255
GONE = (10, 11, 12, 1)

# ---- ag, parcalar ----
M = 330; gr = np.linspace(-1, 1, M+1); U, V = np.meshgrid(gr, gr); r = np.maximum(np.hypot(U, V), 1e-9); mx = np.maximum(abs(U), abs(V)); U, V = U*mx/r, V*mx/r
X, Y, Z = S(U, V); av = lambda q: (q[:-1, :-1]+q[1:, 1:])/2; um, vm = av(U), av(V); rm = np.hypot(um, vm)
h = 1e-3; du = [(a-b) for a, b in zip(S(um+h, vm), S(um-h, vm))]; dv = [(a-b) for a, b in zip(S(um, vm+h), S(um, vm-h))]
NR = np.stack([du[1]*dv[2]-du[2]*dv[1], du[2]*dv[0]-du[0]*dv[2], du[0]*dv[1]-du[1]*dv[0]], -1); NR /= np.linalg.norm(NR, axis=-1, keepdims=True); NR *= np.sign(NR[..., 2:3]+1e-9)
bev = np.clip(1-abs(rm-.94)/.06, 0, 1)*(rm-.94)*12
NB = NR.copy(); NB[..., 0] += um/np.maximum(rm, .01)*bev; NB[..., 1] += vm/np.maximum(rm, .01)*bev; NB /= np.linalg.norm(NB, axis=-1, keepdims=True)
bu, bv = -.20, -.60                                     # patlamanin merkezi
seeds = np.vstack([R.normal((bu, bv), .30, (75, 2)), R.uniform(-.9, .9, (46, 2))]); seeds = seeds[np.hypot(*seeds.T) < .86]
_, cell = cKDTree(seeds).query(np.stack([um, vm], -1)); ang = np.arctan2(vm, um); nr = 26
edges = np.sort((np.arange(nr)+R.uniform(-.3, .3, nr))*2*np.pi/nr-np.pi); cell = np.where(rm > .87, 1000+np.searchsorted(edges, ang) % nr, cell)
def shade(tex, n, spec=.3, lo=.16):
    col = tex[np.clip(((vm+1)*mm).astype(int), 0, N-1), np.clip(((um+1)*mm).astype(int), 0, N-1)]
    l = np.clip(n@L, 0, 1); s = np.clip(n@Hv, 0, 1)**34; sh = (lo+1.0*l)[..., None]
    return col*(sh+(1-np.clip(sh, 0, 1))*np.array([.34, .30, .34])*.55)+s[..., None]*spec
def paint(quads):
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for q, col in quads: d.polygon(q, fill=col)
    c.px = np.asarray(im, float)/255
def quads(idx, x, y, col):
    k = (np.clip(col, 0, 1)*255).astype(int); out = []
    for i, j in zip(*idx): out.append(([(x[a, b]*SS, y[a, b]*SS) for a, b in ((i, j), (i, j+1), (i+1, j+1), (i+1, j))], tuple(k[i, j])))
    return out
# golge ve arka kasa
a = np.linspace(0, 2*np.pi, 260, endpoint=False); ox, oy, _ = S(np.cos(a), np.sin(a)); body = c.poly(list(zip(ox, oy)))
c.mul(c.blur(c.shift(body, 9, 7), 3)*np.maximum(fr, up*.9), .30); c.mul(c.blur(c.shift(body, 3, 2.5), 1)*np.maximum(fr, up), .45)
back = np.maximum.reduce([c.shift(body, .3*i, .6*i) for i in range(1, 6)]); c.solid(back, [(0, "#2a1505"), (.6, "#8c5a1a"), (1, "#d9a23c")], L, 1.8)
allq = np.nonzero(np.ones_like(rm, bool)); paint(quads(allq, X, Y, shade(inner(), NR, .1, .3)))
DC = shade(dial(), NB, .34); bx, by, _ = S(bu, bv)
pieces = []; R2 = np.random.default_rng(12)
for k in np.unique(cell):
    idx = np.nonzero(cell == k)
    if len(idx[0]) < 6: continue
    cu, cv = um[idx].mean(), vm[idx].mean(); x0, y0 = av(X)[idx].mean(), av(Y)[idx].mean(); D = np.hypot(cu-bu, cv-bv)
    f = np.exp(-(D/.42)**2) if k < 1000 else .8*np.exp(-(D/.44)**2)
    dx, dy = x0-bx, y0-by; q = np.hypot(dx, dy)+1e-6; mv = f*(34+R.uniform(-8, 26))
    ddx, ddy = dx/q*mv*1.25, dy/q*mv-f*19
    if ddy > 0: ddy *= .25
    ro, k_ = f*R.uniform(-1.5, 1.5), 1-f*R.uniform(.0, .3)
    if k < 1000 and f > .12 and R2.random() < .80:      # cogu parca yerinde kalir, aralari acilir
        mv = 7*f; ddx, ddy = dx*.20*f+R2.uniform(-1, 1)*f, dy*.20*f-5*f+R2.uniform(-1, 1)*f; ro, k_ = R2.uniform(-.28, .28)*f, 1-.20*f
    pieces.append((mv, idx, x0, y0, ddx, ddy, ro, k_, f))
pieces.sort(key=lambda p: p[0])
base = c.px.copy()
for mv, idx, x0, y0, ddx, ddy, ro, k, f in pieces:
    cs, sn = np.cos(ro)*k, np.sin(ro)*k; sq = 1-f*R.uniform(0, .45)
    x1 = x0+ddx+(X-x0)*cs-(Y-y0)*sn*sq; y1 = y0+ddy+(X-x0)*sn+(Y-y0)*cs*sq
    col = DC.copy() if f > .03 else DC
    if f > .03: col = col*(1+f*R.uniform(-.38, .22))
    # catlak: parca biraz kuculur, kalinligi asagi saga gorunur
    x1 = x0+ddx+(x1-x0-ddx)*.965; y1 = y0+ddy+(y1-y0-ddy)*.965
    if f > .02:
        for s in (3, 2, 1): paint(quads(idx, x1+.42*s, y1+.62*s, np.ones_like(DC)*np.array([.36, .24, .13])*(1.25-.18*s)))
    paint(quads(idx, x1, y1, col))
# ---- ucusan rakamlar, akrep, zerreler ----
def sprite(im, x, y, rot, sx, sy, col, th=1.5, edge="#6b4a22"):
    """im: L maskesi; hafif kalinlikli, donmus kati parca."""
    n = im.width; W = c.W; H_ = c.H; cr, sr = np.cos(rot), np.sin(rot); s1, s2 = n/(sx*SS), n/(sy*SS)
    def at(ox, oy):
        px, py = (x+ox)*SS, (y+oy)*SS
        return np.asarray(im.transform((W, H_), Image.AFFINE, (cr*s1, sr*s1, n/2-(cr*px+sr*py)*s1, -sr*s2, cr*s2, n/2-(-sr*px+cr*py)*s2), Image.BICUBIC), float)/255
    for t in np.arange(th, 0, -.3): c.fill(at(t*.6, t*.8), edge)
    m = at(0, 0); c.solid(m, col, L, 1.6); return m
INK = [(0, "#10121c"), (.5, "#2b3448"), (.8, "#6d7c94"), (1, "#dfe7ee")]
def num(t, *a, **k):
    im = Image.new("L", (300, 300), 0); ImageDraw.Draw(im).text((150, 150), t, font=ImageFont.truetype(FNT, 230), fill=255, anchor="mm"); sprite(im, *a, INK, edge="#c89a4c", **k)
def dust(n, r0, r1, s0, s1):
    for _ in range(n):
        t = R.uniform(-np.pi*1.02, .06); q = R.uniform(r0, r1); x, y = bx+np.cos(t)*q*1.25, by+np.sin(t)*q*.8
        s = R.uniform(s0, s1)*(1.3-.6*q/r1); b = np.sort(R.uniform(0, 2*np.pi, R.integers(3, 6))); e = R.uniform(.35, 1)
        p = [(x+np.cos(z)*s, y+np.sin(z)*s*e) for z in b]; m = c.poly(p); c.fill(c.shift(m, .5, .7), "#4a2c12"); c.fill(m, R.choice(["#e9eee6", "#b7c6c8", "#f3cf78", "#c48c36", "#7d97a2", "#fff4cf"]))
dust(120, 45, 150, .5, 1.7); dust(26, 30, 90, 1.4, 3)
num("11", 104, 24, -.55, 32, 35); num("12", 178, 21, .3, 27, 25); num("10", 71, 52, -.75, 23, 25); num("1", 222, 50, .75, 25, 28)
c.solid(c.stroke([(136, 44, .6), (143, 33, 3), (150, 21, .5)]), INK, L, 1.4)   # kopan akrep
# taci
kx, ky, _ = S(.62, -.86)
c.solid(c.stroke([(kx, ky, 6), (kx+7, ky-6, 5)]), GOLD, L, 2.4); c.solid(c.ellipse(kx+10, ky-8.5, 5.6, 4.6, -45), GOLD, L, 3, bump=np.sin((c.X-c.Y)*2.6)*.25)

# ---- guve ve sinek ----
def moth(x, y, k, rot):
    cr, sr = np.cos(rot), np.sin(rot); T = lambda p: [(x+(q[0]*cr-q[1]*sr)*k, y+(q[0]*sr+q[1]*cr)*k)+tuple(w_*k for w_ in q[2:]) for q in p]
    ms = [c.poly(T([(s*a_, b_) for a_, b_ in w_]), True) for s in (-1, 1) for w_ in ([(1, 0), (8, 1), (11, 5), (8, 10), (3, 8)], [(1, -3), (7, -9), (15, -10), (15.5, -6), (11, 1), (4, 2)])]
    c.mul(c.blur(c.shift(np.maximum.reduce(ms), 2.2, 2.6), .9), .25)
    for i, m in enumerate(ms):
        c.solid(m, [(0, "#33200f"), (.5, "#86603a"), (.8, "#b98f5e"), (1, "#ecd3a0")], L, 2.4)
        c.fill(c.blur(m-np.minimum(m, c.blur(m, 1.4)), .3)*m, "#3b2314", .75)
    for s in (-1, 1):
        c.fill(c.stroke(T([(s*5, -7.4, .9), (s*7.4, -3, 1), (s*8, 1, .8)])), "#5d3a20", .85); c.fill(c.ellipse(*T([(s*11.4, -6)])[0], 1.7*k, 1.5*k), "#2a170d"); c.fill(c.ellipse(*T([(s*11.4, -6)])[0], .8*k, .7*k), "#f3dca8"); c.fill(c.ellipse(*T([(s*7.4, 5)])[0], 1.2*k, 1.1*k), "#3b2314", .9)
        c.fill(c.stroke(T([(s*.6, -6, .5), (s*2.6, -9.6, .45), (s*5, -11.5, .4)])), "#1d100a")
    b = c.stroke(T([(0, -5.4, 2.2), (0, -2, 3.2), (0, 3, 2.6), (0, 8, 1.2)])); c.solid(b, [(0, "#2a180e"), (.6, "#7a5534"), (1, "#e2c190")], L, 1.6, bump=np.sin(c.Y*3)*.15)
moth(256, 176, 1.25, .42)
def fly(x, y, k):
    c.mul(c.blur(c.ellipse(x+3*k, y+2*k, 5*k, 1.8*k), .6), .3)
    for s in (-1, 1):
        for q in (-2, 0, 2): c.fill(c.stroke([(x+q*k*.6, y, .6), (x+q*k*1.3, y+s*2.4*k, .5), (x+q*k*1.7, y+s*3.4*k+.6*k, .4)], smooth=False), "#0d0908")
    c.solid(c.ellipse(x+1.6*k, y, 3.2*k, 1.8*k, 8), [(0, "#07070a"), (.6, "#22242e"), (1, "#8894a4")], L, 2); c.solid(c.ellipse(x-1.8*k, y-.2*k, 1.9*k, 1.7*k), [(0, "#07070a"), (.6, "#2a2c36"), (1, "#97a3b2")], L, 1.6); c.fill(c.ellipse(x-4*k, y, 1.2*k, 1.3*k), "#5a1c10")
    for s in (-1, 1): c.fill(c.ellipse(x+2.6*k, y+s*1.5*k-.4*k, 3.9*k, 1.2*k, s*20), "#c4ced2", .6)
fly(98, 113, 1.15)
c.mul(np.clip((c.Y-180)/60, 0, 1)*(1-body)*.6, .35)
c.save("explosion")
