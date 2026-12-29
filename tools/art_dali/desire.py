"""The Accommodations of Desire (1929) uzerine: ovada iri beyaz cakillar; aslan baslari, yalniz yele, karincalar, peruk, kaplar."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
W, HH, H = 288, 204, 44
c = Canvas(W, HH, seed=5); L = np.array([.62, -.52, .58]); L /= np.linalg.norm(L); R = np.random.default_rng(4)
mix = lambda a, b, t: a*(1-t)+b*t

# ---- gok ve ciplak ova ----
c.vgrad(0, H, [(0, "#1d4470"), (.45, "#4a7d9e"), (.8, "#a3bdb0"), (1, "#e6dba8")])
dep = (c.Y-H)/(HH-H)
c.vgrad(H, HH, [(0, "#d9bd80"), (.10, "#c9a263"), (.35, "#b08449"), (.7, "#8a6036"), (1, "#5d3d24")])
c.px *= 1+(((c.noise(.7, 6)-.5)*.13+(c.noise(7, 40)-.5)*.16)*(c.Y > H)*np.clip(.3+dep*2, 0, 1))[..., None]
c.mul(np.clip((150-c.X)/210, 0, 1)*np.clip(dep*1.6, 0, 1), np.array([.62, .62, .74]))   # sol on taraf serin golge

# ---- cakil: kutupsal bicim, kubbe yuksekligi ----
class Pebble:
    def __init__(s, x, y, rx, ry, seed, rot=0):
        r = np.random.default_rng(seed); s.x, s.y, s.rx, s.ry, s.seed = x, y, rx, ry, seed
        a = np.radians(rot); dx, dy = c.X-x, c.Y-y; u, v = (dx*np.cos(a)+dy*np.sin(a))/rx, (-dx*np.sin(a)+dy*np.cos(a))/ry
        th = np.arctan2(v, u); rad = 1+sum(A*np.cos(n*th+p) for n, A, p in zip((2, 3, 4), (.035, .05, .025), r.uniform(0, 6.28, 3)))
        s.q = np.hypot(u, v)/rad; s.m = np.clip((1-s.q)*min(rx, ry)*SS+.5, 0, 1)
        lump = sum(c.bump(x+r.uniform(-.5, .5)*rx, y+r.uniform(-.5, .5)*ry, rx*.4, ry*.4, r.uniform(-.05, .09)*ry) for _ in range(4))
        s.z = np.sqrt(np.clip(1-s.q**2.3, 0, 1))*ry*.95+lump
    def shadow(s):
        n = 26; m = np.zeros_like(c.X); f = np.zeros_like(c.X)
        for i in range(n):
            t = i/(n-1); e = c.ellipse(s.x-s.rx*1.75*t, s.y+s.ry*(.50+.20*t), s.rx*(.96-.34*t), s.ry*(.52-.22*t)); m = np.maximum(m, e)
        fall = np.clip(1-(s.x-c.X)/(s.rx*4.0), .25, 1)
        c.fill(c.blur(m, .5+s.ry*.022)*(c.Y > H)*fall, "#2b1f2a", .72)
        c.fill(c.blur(c.ellipse(s.x-2, s.y+s.ry*.80, s.rx*.86, s.ry*.27), 1), "#1c1218", .75)
    def draw(s):
        s.l = c.light(s.z, L); s.v = np.clip(s.l*.5+.5, 0, 1)
        col = c.ramp(s.v, [(.1, "#39404f"), (.36, "#66718a"), (.58, "#a9b1bb"), (.76, "#dedbd0"), (.9, "#f7f2e4"), (1, "#fffdf4")])
        c.fill(s.m, col)
        low = np.clip((c.Y-s.y)/s.ry-.45, 0, 1)*s.m; c.fill(low, "#b98a58", .42)   # kumdan yansiyan isik
        c.px *= 1+((c.noise(.5, .9)-.5)*.05*s.m)[..., None]

P = dict(toupee=Pebble(30, 68, 25, 15.5, 3), ants=Pebble(246, 67, 24, 14.5, 12, -4), jars=Pebble(160, 71, 31, 20, 21, 3),
         calm=Pebble(84, 92, 38, 27, 8, -4), mane=Pebble(52, 153, 46, 31, 14, 5), roar=Pebble(207, 142, 65, 50, 30, -5))
for p in P.values(): p.shadow()

# ---- kil: her tutam, ayni uca giden birkac tel ----
class Hair:
    def __init__(s): s.im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); s.d = ImageDraw.Draw(s.im)
    def tuft(s, x, y, dx, dy, ln, w, curl, cols, v, n=6, sag=0.):
        a = np.hypot(dx, dy)+1e-9; dx, dy = dx/a, dy/a; nx, ny = -dy, dx; t = np.linspace(0, 1, 9); lit = np.sign(nx*L[0]+ny*L[1]) or 1
        for j in np.argsort(-abs(np.linspace(-1, 1, n))):
            o = np.linspace(-1, 1, n)[j]; off = o*w*np.sin(np.pi*(.25+.75*t))**.8
            px = x+dx*ln*t+nx*(off+curl*ln*t*t); py = y+dy*ln*t+ny*(off+curl*ln*t*t)+sag*ln*t*t
            for i in range(8):
                q = v+.17*o*lit+R.uniform(-.06, .06)-.30*(1-min(1, t[i]*3.2))+.10*np.sin(np.pi*t[i])
                k = np.array([np.interp(q, [e[0] for e in cols], [e[1][m] for e in cols]) for m in range(3)])
                r = max(1, int(round(w*2.6/n*(1-t[i]*.8)*SS)))
                s.d.line([px[i]*SS, py[i]*SS, px[i+1]*SS, py[i+1]*SS], fill=tuple(int(255*e) for e in np.clip(k, 0, 1)), width=r)
    def done(s, m=None):
        n = np.asarray(s.im, float)/255; c.px = n if m is None else c.px*(1-m[..., None])+n*m[..., None]
hx = lambda st: [(a, rgb(b)) for a, b in st]
OUTER = hx([(0, "#1c0e08"), (.35, "#4a2511"), (.65, "#8a4a1c"), (1, "#c98236")])
INNER = hx([(0, "#3a1c0b"), (.35, "#85491a"), (.65, "#cc8431"), (1, "#f7cd76")])

def mane(cx, cy, k, fw, ft, fb, seed, turn=0, clip=None):
    """Yuz elipsinin (fw yan, ft ust, fb alt) cevresinde uc kat yele, distan ice."""
    global R
    R = np.random.default_rng(seed); h = Hair()
    for s0, ln, n, cols, dv, w in ((1.40, 16, 74, OUTER, .0, 1.9), (1.24, 17, 74, OUTER, .15, 1.8), (1.08, 17, 66, INNER, .0, 1.6), (.96, 14, 60, INNER, .13, 1.4)):
        for i in R.permutation(n):
            a = (i+R.uniform(-.3, .3))*2*np.pi/n; ca, sa = np.cos(a), np.sin(a); ry = fb if sa > 0 else ft; s1 = s0*R.uniform(.93, 1.08); s2 = 1+(s1-1)*.6
            x, y = ca*fw*s1+turn*.3, sa*ry*(s1 if sa < 0 else s2)
            dx, dy = ca, sa*.95+.62*abs(ca)**1.5; g = ln*R.uniform(.68, 1.18)*(1+.12*max(0, sa))
            v = .47+dv+.27*(ca*L[0]+sa*L[1])/.8+R.uniform(-.15, .13)
            h.tuft(cx+x*k, cy+y*k, dx, dy, g*k, w*k, R.uniform(-.42, .42), cols, v, 5, sag=.12)
    h.done(clip)

def lion(p, cx, cy, k, seed, roar=False, turn=0.):
    q = 9. if roar else 0.   # cene ne kadar iner
    c.mul(c.blur(c.ellipse(cx-1.5*k, cy+4*k, 29*k, 32*k), 2*k)*p.m, .55)
    mane(cx, cy+(2+q*.3)*k, k, 15, 19, 19+q, seed, turn, p.m); k = k*1.22
    X = lambda u, d: cx+(u+turn*d)*k
    T = lambda pts, d=1.: [(X(e[0], d), cy+e[1]*k)+tuple(w*k for w in e[2:]) for e in pts]
    B = lambda u, v, ru, rv, h, d=1., an=0: c.bump(X(u, d), cy+v*k, ru*k, rv*k, h, an)
    two = lambda u, v, ru, rv, h, d=1., an=0: B(u, v, ru, rv, h, d, an)+B(-u, v, ru, rv, h, d, -an)
    st = lambda pts, col, a=1., d=1.: c.fill(c.stroke(T(pts, d)), col, a)
    # kulaklar yelenin icinden cikar
    for s in (-1, 1):
        e = c.ellipse(X(s*14.5, .1), cy-17.5*k, 5.2*k, 5.4*k, s*30); c.mul(c.blur(e, 1.0*k), .5); c.solid(e, [(0, "#4a2811"), (.5, "#a96a2c"), (1, "#edbf76")], L, 2.4*k)
        c.fill(c.blur(c.ellipse(X(s*13.8, .1), cy-16.4*k, 3*k, 3.4*k, s*30), .5*k), "#3a1d12", .85)
    out = [(0, -20), (7, -19), (12, -14), (14, -6), (13.5, 2), (12, 9), (9.5, 15+q*.6), (6.5, 20+q), (0, 22.5+q), (-6.5, 20+q), (-9.5, 15+q*.6), (-12, 9), (-13.5, 2), (-14, -6), (-12, -14), (-7, -19)]
    f = c.poly(T([(u*1.1, v) for u, v in out], .35), True); f = np.clip(c.blur(f, .35*k), 0, 1)
    z = np.sqrt(np.clip(1-((c.X-X(0, .5))/(17*k))**2-((c.Y-cy-q*.4*k)/((25+q*.6)*k))**2, 0, 1))*10
    z = z+two(6.5, -9.5, 4.5, 2.4, 1.9, .8, 14)-two(6.6, -4.2, 3.4, 2.4, 2.3, .8, 14)+B(0, -3, 4.9, 9, 2.6)+B(0, 6, 5.4, 5, 2.2)+two(5.0, 10.8, 5.0, 4.2, 3.2, 1.2)
    z = z+two(10, 3, 3.6, 5, 1.2, .6)+B(0, 19+q, 5, 3.4, 2.8)-B(0, -14, 1.6, 5, .8, .6)-two(7.8, 6, 1.6, 4.5, .9, .9, 25)
    if roar: z = z+two(4.6, -.5, .9, 4, .9, 1, -30)-two(6.2, 1.2, .9, 4, 1.1, 1, -30)+two(7.2, 3.2, .9, 3.5, .8, 1, -30)
    l = c.light(z*k, L)
    al = np.ones(c.px.shape)*rgb("#cd8f48")
    def tint(w, col): nonlocal al; w = np.clip(w, 0, 1)[..., None]; al = al*(1-w)+rgb(col)*w
    tint(B(0, -14, 8, 6, .45, .5), "#b06f30"); tint(two(6.8, -.2, 3.6, 1.8, .85, .8, 10), "#f3d9a8"); tint(two(6, -8.6, 3.2, 1.3, .55, .8, 14), "#f0cf98")
    tint(two(5.2, 11, 5.6, 4.1, 1.1, 1.2), "#f8ead0"); tint(B(0, 20+q, 6, 4, 1.1), "#f6e6ca"); tint(B(0, 2, 2.6, 7, .4), "#e0aa62"); tint(two(12.5, 4, 3, 9, .55, .4), "#a4662a")
    al = al*(1+((c.noise(.9*k, .28*k)-.5)*.34))[..., None]
    sh = np.clip(.30+.86*np.clip(l, 0, 1), 0, 1.12)[..., None]
    c.fill(f, np.clip(al*(sh+(1-np.clip(sh, 0, 1))*np.array([.16, .10, .12])), 0, 1))
    # alin cizgileri
    for u in (2.2, 4.6):
        for s in (-1, 1): st([(s*u*.6, -18, .3), (s*u, -14.5, .8), (s*u*.8, -11, .3)], "#7a451b", .55, .6)
    # yuz kenarindan yeleye gecen kisa tuyler
    h = Hair()
    for a in np.linspace(0, 2*np.pi, 60, endpoint=False):
        ca, sa = np.cos(a), np.sin(a); u, v = ca*13.6, (sa*(18+q) if sa > 0 else sa*17.5)
        if sa > .72 and roar: u *= .75
        if sa > .8: continue
        h.tuft(X(u, .35), cy+v*k, ca, sa*.8+.5*abs(ca), 5.6*k, .8*k, R.uniform(-.2, .2), INNER, .72+.22*(ca*L[0]+sa*L[1]), 4)
    h.done()
    # agiz
    if roar:
        mo = c.poly(T([(-7.6, 13.4), (-4, 14.4), (0, 13.2), (4, 14.4), (7.6, 13.4), (8.4, 18), (6.6, 24), (3.6, 26.6), (0, 27.2), (-3.6, 26.6), (-6.6, 24), (-8.4, 18)]), True)
        c.fill(c.blur(mo, .5*k), "#2a0f0a"); c.fill(mo, c.ramp((c.Y-cy-13*k)/(14*k), [(0, "#120404"), (.45, "#4a1212"), (1, "#8c2f28")]))
        c.solid(c.poly(T([(-4, 25.6), (-4.2, 21.5), (-2, 19.4), (0, 19.9), (2, 19.4), (4.2, 21.5), (4, 25.6), (0, 26.6)]), True)*mo, [(0, "#5c1c1c"), (.5, "#b5534a"), (1, "#f0a08c")], L, 2.4*k); st([(0, 20.6, .3), (0, 23, .7), (0, 25.4, .3)], "#7a2a26", .8)
        IV = [(0, "#8a7350"), (.4, "#e2d2a8"), (1, "#fffdf0")]
        for s in (-1, 1):
            c.solid(c.poly(T([(s*4.2, 13.8), (s*6.9, 13.4), (s*6.5, 17), (s*5.3, 21.2), (s*4.5, 17.4)])), IV, L, .9*k)
            c.solid(c.poly(T([(s*3.7, 26.4), (s*5.9, 25), (s*5.5, 21.6), (s*4.9, 19.8), (s*4.1, 22.6)])), IV, L, .8*k)
        for u in (-3, -1.8, -.6, .6, 1.8, 3): c.fill(c.ellipse(X(u, 1), cy+14.5*k, .62*k, 1.0*k), "#f0e4c0"); c.fill(c.ellipse(X(u*.95, 1), cy+26.2*k, .55*k, .8*k), "#e4d3a8")
        lip = 13.3
    else:
        st([(-8.2, 14.6, .5), (-5, 15.9, 1.0), (-1.6, 14.9, 1.0), (0, 13, .9), (1.6, 14.9, 1.0), (5, 15.9, 1.0), (8.2, 14.6, .5)], "#3a1a0f", .95); lip = 13.2
        c.fill(c.blur(c.ellipse(X(0, 1), cy+17*k, 5*k, 1*k), .6*k), "#6a3c20", .5)
    st([(0, 8.6, .7), (0, lip, .8)], "#3a1a0f", .9)
    # burun
    no = c.poly(T([(-5.2, 4.5), (-2.6, 3.8), (0, 4.2), (2.6, 3.8), (5.2, 4.5), (4.9, 6.7), (2.7, 8.4), (0, 9.7), (-2.7, 8.4), (-4.9, 6.7)]), True)
    c.fill(c.blur(no, .4*k), "#5a2c1c", .7); c.solid(no, [(0, "#1e0d0c"), (.5, "#6e3a32"), (.8, "#a8685a"), (1, "#ecc0ae")], L, 1.8*k)
    for s in (-1, 1): st([(s*1.7, 7, .8), (s*3, 6.4, 1.2), (s*3.8, 6.8, .5)], "#120606")
    # biyik noktalari ve biyiklar
    for s in (-1, 1):
        for i in range(3):
            for j in range(3): c.fill(c.ellipse(X(s*(3.4+j*1.7), 1.2), cy+(9.4+i*1.5)*k, .32*k, .32*k), "#4a2614", .8)
            st([(s*6.5, 9.6+i*1.5, .34), (s*13, 9+i*2.6, .28), (s*19, 11+i*4, .14)], "#fff6e0", .75)
    # gozler
    for s in (-1, 1):
        e = [(s*3.6, -2.2), (s*5, -4.4), (s*7.4, -5.9), (s*9.8, -5.6), (s*9, -3.6), (s*6.6, -2.4)]
        m = c.poly(T(e, .8), True); c.fill(np.clip(c.blur(c.poly(T([(u*1.0, v*1.0) for u, v in e], .8), True), .55*k)*2, 0, 1), "#1c0c07", .95)
        ix, iy = X(s*6.9, .9), cy-4.2*k; c.fill(m, "#c98a1e"); c.fill(m*c.ellipse(ix, iy+.6*k, 1.9*k, 1.5*k), "#f6cf56"); c.fill(c.ellipse(ix, iy, .85*k, .95*k), "#0a0503"); c.fill(c.ellipse(ix+.6*k, iy-.6*k, .42*k, .42*k), "#fffbe8")
        st([(s*3.0, -4.6 if roar else -5.2, .6), (s*6, -6.8, 1.0), (s*10.6, -7.0, .4)], "#4a260f", .7, .8); st([(s*3.8, -2.4, .9), (s*3.0, .6, .8), (s*3.4, 3, .3)], "#3a1c0e", .8, .9)

# ---- uzaktan yakina ----
def toupee(p):
    global R
    p.draw(); R = np.random.default_rng(9); x, y = p.x+.5, p.y-2.2
    y -= .6; BR = hx([(0, "#120a08"), (.4, "#3d2114"), (.7, "#7a4a28"), (1, "#cf9a60")])
    dome = c.poly([(x-14, y+4), (x-12.5, y-2), (x-7, y-6.6), (x+1, y-7.6), (x+8, y-5.6), (x+12.5, y-.6), (x+13, y+4.4), (x+7, y+5.6), (x-1, y+6.4), (x-8, y+6)], True)
    c.mul(c.blur(c.shift(dome, -2, 1.5), .9)*p.m, .5); c.solid(dome, [(0, "#120a08"), (.6, "#3d2114"), (1, "#6a3e22")], L, 6); h = Hair(); px, py = x+4.5, y-5
    for i in R.permutation(64):
        a = i*2*np.pi/64; ex, ey = x-.5+np.cos(a)*13.6, y+np.sin(a)*6.4; t0 = R.uniform(0, .12); sx, sy = px+(ex-px)*t0, py+(ey-py)*t0+R.uniform(0, 1.2)
        ln = np.hypot(ex-sx, ey-sy); h.tuft(sx, sy, ex-sx, ey-sy, ln*R.uniform(.92, 1.03), .9, .20*np.sign(-np.cos(a)), BR, .60+.2*np.cos(a)*L[0]-.10*np.sin(a)+R.uniform(-.09, .09), 3)
    h.done(np.clip(c.blur(dome, .5)*1.6, 0, 1)*p.m); c.fill(c.stroke([(px, py-1.4, .3), (px-.4, py+1, .7), (px+.2, py+3.6, .2)]), "#d9b48c", .85)
def ants(p):
    p.draw()
    def fn(d):
        r = np.random.default_rng(6); pts = []
        while len(pts) < 24:
            a, q = r.uniform(0, 6.28), r.uniform(0, 1)**.62; x, y = p.x+np.cos(a)*q*16, p.y-1.5+np.sin(a)*q*8.6
            if all(np.hypot(x-u, (y-v)*1.4) > 3.3 for u, v in pts): pts.append((x, y))
        for x, y in pts:
            h = r.uniform(0, 6.28); dx, dy = np.cos(h)*1.35, np.sin(h)*.95
            for k, w in ((-1, 1.05), (0, .6), (.85, .75)):
                X, Y = (x+dx*k)*SS, (y+dy*k)*SS; d.ellipse([X-w*.75*SS, Y-w*.62*SS, X+w*.75*SS, Y+w*.62*SS], fill=255)
            for k in (-.3, .15, .6): d.line([(x+dx*k-dy*1.5)*SS, (y+dy*k+dx*.9)*SS, (x+dx*k+dy*1.5)*SS, (y+dy*k-dx*.9)*SS], fill=190, width=2)
    m = c._draw(fn); c.mul(c.blur(c.shift(m, -.7, .5), .3)*p.m, .75); c.fill(m*p.m, "#1a0b07")
def jars(p):
    p.draw(); CL = [(0, "#3c1d14"), (.35, "#874a2c"), (.62, "#c4804c"), (.85, "#ecc08a"), (1, "#fff0cc")]; BL = [(0, "#16263c"), (.45, "#3f6686"), (.75, "#8db4c4"), (1, "#eef8f4")]
    x, y = p.x, p.y+10
    def cast(m, dx=-3, dy=1): c.mul(c.blur(c.shift(m, dx, dy), .8)*p.m, .55)
    # sade vazo
    v = c.poly([(x+10, y-17), (x+15, y-17), (x+14.2, y-13.5), (x+18, y-8), (x+17, y-2.5), (x+14.5, y-.5), (x+10.5, y-.5), (x+8, y-2.5), (x+7, y-8), (x+10.8, y-13.5)], True); cast(v); c.solid(v, BL, L, 5); c.fill(c.ellipse(x+12.5, y-16.9, 2.5, .8), "#0f1a28")
    # kadin basi bicimli testi: yuz sola bakar, kulp ensede
    hd = np.maximum(c.stroke([(x+1.5, y-20, 1.6), (x+7, y-19, 1.7), (x+7.4, y-12, 1.7), (x+3, y-7.5, 1.5)]), 0)
    b = c.poly(list(curve([(x-6, y-24), (x-6.6, y-21), (x-8.2, y-18), (x-8.0, y-15.6), (x-10.2, y-12.6), (x-8.4, y-11.8), (x-9.0, y-10.4), (x-8.2, y-9.6), (x-8.6, y-8.4), (x-7.4, y-6.2), (x-4.4, y-5.6), (x-4.2, y-3), (x-6, y-.2)], n=6))+list(curve([(x+3.4, y-.2), (x+2, y-3), (x+2.6, y-6.4), (x+5, y-11), (x+4.4, y-17), (x+1.8, y-21), (x+1.6, y-24)], n=6)))
    cast(np.maximum(b, hd)); c.solid(hd, CL, L, 1); c.solid(b, CL, L, 6, bump=c.bump(x-6.5, y-9.5, 2.4, 2.6, .9)+c.bump(x-7, y-16.5, 3, 1.2, .8)-c.bump(x-5.8, y-14.6, 2, 1.2, 1.0))
    ha = c.poly([(x-5.6, y-20.5), (x-2, y-19), (x-2.6, y-14), (x-1, y-10), (x+2.8, y-7), (x+5, y-11), (x+4.4, y-17), (x+2, y-20.6)], True)*b; c.solid(ha, [(0, "#1e0d0a"), (.5, "#5a2c1a"), (1, "#b87444")], L, 3, bump=np.sin(c.Y*2.6+c.X*.8)*.22)
    c.fill(c.ellipse(x-2.2, y-23.9, 3.9, 1.1), "#e0a873"); c.fill(c.ellipse(x-2.2, y-23.8, 3.0, .7), "#24100b")
    c.fill(c.stroke([(x-7.4, y-14.4, .4), (x-6, y-14.0, .8), (x-4.6, y-14.6, .3)]), "#2a120c"); c.fill(c.stroke([(x-7.8, y-16.8, .3), (x-6, y-17.4, .6), (x-4.2, y-16.6, .3)]), "#4a2416", .8); c.fill(c.stroke([(x-9, y-10.3, .6), (x-6.8, y-10, .4)]), "#7a2418")
    # alcak canak
    k = c.poly([(x-22, y-7), (x-12.5, y-7), (x-13.6, y-2.6), (x-15.6, y-1), (x-19, y-1), (x-21, y-2.6)]); cast(k); c.solid(k, [(0, "#3a2c20"), (.5, "#a08a66"), (1, "#f6e8c2")], L, 3.4); c.fill(c.ellipse(x-17.2, y-7, 4.8, 1.3), "#d8c49a"); c.fill(c.ellipse(x-17.2, y-6.9, 4.0, .9), "#33241a")
toupee(P["toupee"]); ants(P["ants"]); jars(P["jars"])
p = P["calm"]; p.draw(); lion(p, p.x+1, p.y-2.5, .57, 3, False, -2.0)
# yalniz yele: yuzun yerinde duz kirmizi bosluk
p = P["mane"]; p.draw(); x, y, k = p.x+1, p.y-1.2, .70
c.mul(c.blur(c.ellipse(x-1, y+3, 27*k, 29*k), 1.6)*p.m, .55); mane(x, y, .59, 18, 21, 22, 17, 0, p.m)
e = c.poly([(x+u*k, y+v*k) for u, v in [(0, -17), (8, -16), (13, -9), (13.5, 0), (11.5, 9), (8, 16), (0, 20), (-8, 16), (-11.5, 9), (-13.5, 0), (-13, -9), (-8, -16)]], True)
c.fill(e, c.ramp((c.Y-y+17*k)/(37*k), [(0, "#7a140e"), (.3, "#b3241a"), (1, "#cf3a26")])); c.mul(np.clip(1-c.blur(c.shift(e, -1.2, 1.8), 1.3), 0, 1)*e, .35); R = np.random.default_rng(2); h = Hair()
for a in np.linspace(0, 2*np.pi, 64, endpoint=False):
    ca, sa = np.cos(a), np.sin(a); h.tuft(x+ca*12.6*k, y+(1+sa*17.4)*k, ca, sa*.8+.5*abs(ca), 8*k, 1.1*k, R.uniform(-.25, .25), INNER, .66+.26*(ca*L[0]+sa*L[1]), 4)
h.done()
p = P["roar"]; p.draw(); lion(p, p.x-1, p.y-7, .97, 7, True, 1.6)
c.mul(np.clip((c.Y-184)/50, 0, 1), .5)
c.save("desire", 150)
