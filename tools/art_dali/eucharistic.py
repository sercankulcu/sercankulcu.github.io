"""Eucharistic Still Life (1952) uzerine: katli keten ortu, iki balik, ekmekler, karanlik fon."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(288, 192, seed=5); L = np.array([-.62, -.50, .60]); L /= np.linalg.norm(L)
# ---- karanlik fon ----
glow = np.exp(-((c.X-70)/120)**2-((c.Y-74)/60)**2)
c.fill(np.ones_like(c.X), c.ramp(np.clip(glow+(c.noise(14, 20)-.5)*.16, 0, 1), [(0, "#0c0807"), (.4, "#22150f"), (.75, "#432a19"), (1, "#5c3b22")]))
# ---- masa: perspektif izgara ----
def homog(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst): A += [[x, y, 1, 0, 0, 0, -u*x, -u*y, -u], [0, 0, 0, x, y, 1, -v*x, -v*y, -v]]
    return np.linalg.svd(np.array(A))[2][-1].reshape(3, 3)
Q = [(38, 66), (266, 61), (304, 152), (-14, 160)]; Hm = homog(Q, [(0, 0), (4, 0), (4, 3), (0, 3)])
w = Hm[2, 0]*c.X+Hm[2, 1]*c.Y+Hm[2, 2]; U = (Hm[0, 0]*c.X+Hm[0, 1]*c.Y+Hm[0, 2])/w; V = (Hm[1, 0]*c.X+Hm[1, 1]*c.Y+Hm[1, 2])/w
Hi = np.linalg.inv(Hm)
def T(u, v):
    p = Hi@np.array([u, v, 1.]); return p[0]/p[2], p[1]/p[2]
ex = np.linspace(0, 1, 30); wv = lambda a, b, k, s: [(a[0]*(1-t)+b[0]*t+k*np.sin(t*23+s)*.6, a[1]*(1-t)+b[1]*t+k*np.sin(t*17+s*2)) for t in ex]
top = c.poly(wv(Q[0], Q[1], .5, 0)+wv(Q[1], Q[2], .8, 1)+wv(Q[2], Q[3], .5, 2)+wv(Q[3], Q[0], .8, 3)); front = c.poly([(-14, 160), (304, 152), (304, 200), (-14, 200)])
LIN = [(0, "#4a3422"), (.3, "#8c6d4c"), (.55, "#c9ac80"), (.78, "#ecd9b0"), (1, "#fff6dc")]
# utu izleri: kare kare katlanmis ortu, her kare hafifce kabarik
fu, fv = U-np.floor(U), V-np.floor(V)
tilt = .085*np.where(np.floor(U)%2 == 0, 1, -1)*np.sin(fu*np.pi)+.075*np.where(np.floor(V)%2 == 0, 1, -1)*np.sin(fv*np.pi)
du = np.minimum(fu, 1-fu); dv = np.minimum(fv, 1-fv)
cre = np.exp(-(du/.010)**2)*((U > .3) & (U < 3.7))+np.exp(-(dv/.013)**2)*((V > .3) & (V < 2.7)); lit = np.exp(-((fu-.045)/.022)**2)+np.exp(-((fv-.05)/.026)**2)
wav = (c.noise(5, 13)-.5)*.42+(c.noise(2, 7)-.5)*.10; weave = .012*(np.sin(c.X*4.4)+np.sin(c.Y*4.4))
t = .80+tilt*1.5+wav*.55-cre*.12+weave+lit*.05*(fu < .5)-np.clip((c.X-170)/200, 0, 1)*.22-np.clip((84-c.Y)/40, 0, 1)*.14+(c.noise(.5, .5)-.5)*.05
c.fill(top, c.ramp(np.clip(t, 0, 1), LIN))
# on yuz: sarkan ortu, buyuk yumusak kivrimlar
dn = np.clip((c.Y-(160-(c.X+14)/318*8))/34, 0, 1.3); z = np.zeros_like(c.X)
for x0, w0, h0, k in ((-4, 7, 5, -.1), (17, 5, 4, .05), (34, 9, 6, -.12), (57, 5, 4, .10), (76, 10, 7, .02), (101, 5, 4, -.10), (118, 8, 6, .08), (142, 6, 4, -.04), (160, 10, 7, .06), (185, 5, 4, -.08), (203, 9, 6, .10), (226, 5, 4, 0), (243, 9, 7, -.08), (266, 6, 5, .06), (284, 9, 6, .1)):
    u0 = (c.X-x0-k*dn*60)/(w0*(.75+.35*dn)); z += h0*np.clip(dn*1.5, .04, 1)*np.exp(-np.abs(u0)**2.4)
v = c.light(c.blur(z, .5), (-.70, -.25, .62)); g = .02+v*.80-dn*.16-c.X/288*.10+(c.noise(.5, .5)-.5)*.04+(c.noise(4, 1.5)-.5)*.06
c.fill(front*(1-top), c.ramp(np.clip(g, 0, 1), LIN))
for u in (1, 2, 3):
    x, y = T(u, 3); c.fill(c.stroke([(x, y), (x+(u-2)*3, y+44)], .6, False), "#5b432d", .30)
c.fill(c.blur(c.stroke([(-14, 160), (304, 152)], 1.5, False), .35), "#fff6dc", .7); c.mul(c.blur(c.stroke([(-14, 163), (304, 155)], 2, False), .8), .8)
back = c.stroke([Q[0], Q[1]], .8, False); c.fill(back, "#f3e2ba", .6)

def cast(m, dx, dy, r=1.2, k=.32, n=8):
    s = np.maximum.reduce([c.shift(m, dx*i/n, dy*i/n) for i in range(1, n+1)]); c.mul(c.blur(s, r)*np.clip(top+front, 0, 1)*.92, k); c.mul(c.blur(c.shift(m, 1, 1.4), .6)*.8, .45)

# ---- balik: govde u (bas 0 .. kuyruk 1), v (sirt -1 .. karin 1) ----
def fish(P0, P1, side, bend, sh):
    P0, P1, S = [np.array(p, float) for p in (P0, P1, side)]; A = P1-P0; M = np.linalg.inv(np.stack([A, S], 1))
    dx, dy = c.X-P0[0], c.Y-P0[1]; u = M[0, 0]*dx+M[0, 1]*dy; v = M[1, 0]*dx+M[1, 1]*dy
    b = lambda q: bend*np.sin(np.clip(q, 0, 1)*np.pi); v = v-b(u)
    at = lambda q, r: tuple(P0+A*q+S*(r+b(q)))
    k = [0, .03, .08, .16, .28, .42, .58, .74, .86, .93, 1]
    up = lambda q: np.interp(q, k, [.12, .33, .52, .76, .96, 1, .86, .54, .28, .20, .24]); lo = lambda q: np.interp(q, k, [.10, .30, .46, .68, .90, 1, .84, .46, .22, .18, .24])
    q = np.linspace(0, 1, 70); body = c.poly([at(a, -up(a)) for a in q]+[at(a, lo(a)) for a in q[::-1]])
    ln = np.hypot(*A); r2 = np.hypot(*S)
    tail = c.poly([at(a, r) for a, r in ((.93, -.16), (1.03, -.42), (1.17, -.98), (1.20, -.92), (1.15, -.45), (1.115, 0), (1.15, .45), (1.20, .92), (1.17, .98), (1.03, .42), (.93, .16))], True)
    dor = c.poly([at(a, r) for a, r in ((.30, -.9), (.35, -1.42), (.40, -1.38), (.50, -1.16), (.60, -1.0), (.70, -.80), (.70, -.55), (.4, -.8))]); d2 = c.poly([at(a, r) for a, r in ((.74, -.48), (.78, -.78), (.86, -.46), (.85, -.26))])
    an = c.poly([at(a, r) for a, r in ((.68, .56), (.72, .96), (.80, .62), (.85, .28), (.82, .24))]); pel = c.poly([at(a, r) for a, r in ((.38, .92), (.42, 1.36), (.50, 1.22), (.50, .88))])
    fins = np.maximum.reduce([tail, dor, d2, an, pel]); cast(np.maximum(body, fins), *sh)
    ray = np.where(u > .92, np.sin(v*26/np.maximum(.4, (u-.8)*3)), np.sin((u*3.2+v*.25)*46))
    c.fill(fins, c.ramp(np.clip(.52+.2*ray, 0, 1), [(0, "#2a2722"), (.5, "#7a705c"), (1, "#c9b98f")]), .96)
    vv = np.where(v < 0, v/np.maximum(up(u), .05), v/np.maximum(lo(u), .05))
    col = c.ramp((vv+1)/2, [(0, "#1f2c33"), (.16, "#3a5560"), (.32, "#7d98a0"), (.5, "#c3cbc4"), (.72, "#f0eada"), (1, "#c9b598")])
    # pullar
    N = 44; a = u*N; row = v*11; oc = np.floor(row); fr = a+.5*(oc%2); d = np.hypot((fr-np.floor(fr))-.15, (row-oc)-.5); sc = np.clip((d-.42)*4, 0, 1)*(u > .245)*np.clip((.95-u)*12, 0, 1)
    z = np.sqrt(np.clip(1-vv**2, 0, 1))*r2*.62; nrm = c.light(np.where(body > .3, z, 0), L)
    hv = L+np.array([0, 0, 1]); sp = np.clip(c.light(np.where(body > .3, z, 0), hv/np.linalg.norm(hv)), 0, 1)**26
    lum = (.46+.72*np.clip(nrm, 0, 1))*(1-.24*sc)
    px = np.clip(col*lum[..., None]+(sp*(.42-.25*sc))[..., None]*np.array([1, .97, .88]), 0, 1); c.fill(body, px)
    c.fill(c.stroke([at(a, -.16+.12*(a-.25)) for a in np.linspace(.26, .92, 9)], .5), "#50636a", .6)
    # solungac, agiz, goz, gogus yuzgeci
    gl = [at(.205, -.70), at(.235, -.35), at(.245, .05), at(.225, .42), at(.175, .66)]
    c.mul(c.blur(c.stroke(gl, 1.1), .6)*body, .58); c.fill(c.blur(c.stroke([at(.185, -.6), at(.21, -.2), at(.215, .15), at(.195, .42)], .9), .3)*body, "#fbf3dc", .30)
    c.fill(c.stroke([at(.0, .02), at(.035, .10), at(.062, .20)], .8), "#2b211d", .9)
    ex, ey = at(.095, -.12); e = np.clip(1-np.hypot((u-.095)*ln, (v-b(.095)*0+.12)*r2)/(.145*r2), 0, 1); c.fill(np.clip(e*8, 0, 1), "#c9a550"); c.fill(np.clip((e-.30)*8, 0, 1), "#0b0a0c"); c.fill(c.ellipse(ex-.7, ey-.8, .75, .65), "#ffffff", .95)
    pf = c.poly([at(a, r) for a, r in ((.25, .16), (.31, .10), (.42, .30), (.44, .44), (.36, .44), (.27, .34))], True); c.mul(c.blur(c.shift(pf, .8, 1.2), .5)*body, .55); c.fill(pf, c.ramp(np.clip(.6+.22*np.sin((v*2.4+u*3)*11), 0, 1), [(0, "#4d4a40"), (1, "#d9cba4")]), .95)

CR = [(0, "#2c1307"), (.28, "#6d3413"), (.52, "#a9612a"), (.74, "#d99a4e"), (.9, "#f3cb82"), (1, "#fdebb8")]
def loaf(cx, cy, rx, ry, ang, cuts, sh, hh=1.):
    a = np.radians(ang); R = lambda x, y: (cx+x*np.cos(a)-y*np.sin(a), cy+x*np.sin(a)+y*np.cos(a))
    m = c.poly([R(rx*x, ry*y) for x, y in ((-1, .1), (-.86, -.55), (-.5, -.92), (0, -1.02), (.5, -.94), (.88, -.55), (1, .08), (.9, .55), (.5, .84), (0, .92), (-.5, .86), (-.88, .6))], True)
    cast(m, *sh); b = c.noise(1, 1)*.9+c.noise(4, 5)*2.4
    for x in cuts:
        p0, p1 = R(x*rx-.10*rx, ry*.30), R(x*rx+.16*rx, -ry*.74); s = c.blur(c.stroke([p0+(1,), ((p0[0]+p1[0])/2, (p0[1]+p1[1])/2, ry*.36), p1+(1,)]), .5); b = b-s*2.4*hh
    c.solid(m, CR, L, ry*.95, bump=b)
    for x in cuts:
        p0, p1 = R(x*rx-.10*rx, ry*.30), R(x*rx+.16*rx, -ry*.74); s = c.stroke([p0+(.8,), ((p0[0]+p1[0])/2, (p0[1]+p1[1])/2, ry*.26), p1+(.8,)]); c.fill(c.blur(s, .4), "#f6dca4", .62)
    c.fill(m*np.clip(c.noise(.45, .45)*3-2.05, 0, 1), "#fff3d2", .5)   # un
    return m, R

# ---- ekmekler ve baliklar, arkadan one ----
loaf(196, 79, 27, 12.5, -4, (-.5, 0, .5), (13, 5))
loaf(88, 80, 20, 10, 6, (-.35, .3), (11, 4))
# ortadaki buyuk ekmek kirilmis: beyaz ici gorunur
m, R = loaf(146, 112, 37, 19, -7, (-.62, -.22, .16), (17, 8, 1.4))
br = c.poly([R(x, y) for x, y in ((21, -17), (26, -14.5), (31, -13), (36, -9), (38.5, -2), (37.5, 6), (33, 12), (27, 15.5), (21, 16.5), (18.5, 10), (20, 3), (17.5, -4), (20, -11))], True)
c.fill(c.blur(br, .3), "#8a4a1c")
cr = c.poly([R(x, y) for x, y in ((21.8, -14.8), (27, -12.4), (31.5, -10.6), (35, -7), (36.6, -1), (35.6, 5), (31.6, 10.4), (26.6, 13.4), (22, 14), (20.4, 9), (21.6, 3), (19.6, -4), (21.6, -10))], True)
c.solid(cr, [(0, "#8d6335"), (.4, "#d1a769"), (.7, "#f3dcab"), (1, "#fffbe8")], L, 5, bump=c.noise(1.1, 1.1)*4.4+c.noise(.55, .55)*1.4)
fish((52, 92), (28, 150), (17, 1.5), .10, (13, 5, 1.1))
fish((203, 141), (258, 104), (5.5, 14.5), -.10, (10, 6, 1.1))
# kirintilar
cb = np.maximum.reduce([c.ellipse(x, y, r, r*.7) for x, y, r in ((188, 126, 1.5), (194, 131, 1), (183, 134, 1.2), (176, 138, .8), (199, 121, .8), (170, 143, .9))]); c.mul(c.blur(c.shift(cb, 1.4, .8), .3), .45); c.solid(cb, CR, L, 1.4)
v = np.clip(np.hypot((c.X-130)/190, (c.Y-108)/130)-.55, 0, 1); c.mul(v, .25)
c.save("eucharistic")
