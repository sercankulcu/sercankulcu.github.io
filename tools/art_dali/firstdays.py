"""The First Days of Spring (1929) uzerine: ufka uzanan gri duzluk ve basamaklar, ortada cocuk fotografi, bebege yaslanan adam, resim levhasi, renkli balik basli yaratik, sirti donuk oturan adam, uzakta baba ile cocuk."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates
from kit import Canvas, SS, curve, rgb
W, H = 288, 206; c = Canvas(W, H, seed=5); R = np.random.default_rng(8); Q = 2; F4 = np.float32
nw, nh = W*SS//Q, H*SS//Q; unit = lambda v: (np.array(v, F4)/np.linalg.norm(v)).astype(F4); LGT = unit([.80, -.30, .44]); ln = lambda q: np.sqrt((q*q).sum(1))
stp = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def su(a, b, k): h = np.maximum(k-abs(a-b), 0)/k; return np.minimum(a, b)-h*h*k*.25
def ell(p, ce, r): q = p-np.array(ce, F4); r = np.array(r, F4); a = ln(q/r); return a*(a-1)/np.maximum(ln(q/r**2), 1e-6)
def cap(p, a, b, ra, rb): a, b = np.array(a, F4), np.array(b, F4); d = b-a; t = np.clip((p-a)@d/(d@d), 0, 1); return ln(p-a-t[:, None]*d)-(ra+(rb-ra)*t)
def box(q, h, r=.01): e = abs(q)-np.array(h, F4)+r; return ln(np.maximum(e, 0))+np.minimum(e.max(1), 0)-r
def rz(deg): a = np.radians(deg); return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]], F4)
G = 96; vol = lambda s: (lambda n: (n-n.mean())/n.std())(gaussian_filter(R.random((G, G, G)), s, mode="wrap")).astype(F4)
V1, V2 = vol(1.), vol(2.6)
def tex(v, p, k, o=0): return map_coordinates(v, [(p[:, i]*k[i]+o) % G for i in range(3)], order=1, mode="grid-wrap")
# ---- basamaklar ufka dogru gider: sagda yuksek, solda alcak ----
ST = [(1.75, 0.), (.78, -.34), (-.42, -.68)]; LOW = -1.02
def ground(p):
    d = p[:, 2]-LOW
    for e, h in ST: a, b = e-p[:, 0], p[:, 2]-h; d = np.minimum(d, np.hypot(np.maximum(a, 0), np.maximum(b, 0))+np.minimum(np.maximum(a, b), 0))
    return d
def many(q, L_, k=.05):
    d = np.full(len(q), 9., F4)
    for a, b, r, s in L_: d = su(d, cap(q, a, b, r, s), k)
    return d
# ---- diz cokmus adam ile bebek ----
M0, MR = np.array([-2.95, -2.9, LOW], F4), rz(-8)
KN = [((-.30, .02, .56), (.02, -.12, .14), .125, .095), ((.02, -.12, .14), (-.52, -.10, .08), .09, .06), ((-.52, -.10, .08), (-.62, -.10, .03), .06, .055), ((-.28, .12, .58), (.16, .14, .56), .12, .09), ((.16, .14, .56), (.14, .14, .08), .085, .06), ((.14, .14, .06), (.30, .13, .04), .055, .045),
      ((-.28, .05, .60), (-.02, .03, 1.02), .165, .175), ((-.02, .03, 1.02), (.06, .02, 1.14), .15, .075), ((.0, -.17, 1.05), (.18, -.30, .84), .075, .062), ((.18, -.30, .84), (.44, -.24, .98), .06, .045), ((.02, .20, 1.05), (.36, .24, .92), .075, .05)]
suit = lambda q: many(q, KN)
def mhead(q): q = (q-np.array([.17, .0, 1.30], F4)); d = ell(q, (0, 0, .02), (.125, .11, .145)); d = su(d, ell(q, (.05, 0, -.08), (.075, .07, .07)), .04); d = su(d, cap(q, (.115, -.01, .02), (.150, -.01, -.03), .015, .022), .03); return su(d, cap(q, (-.05, 0, -.08), (-.11, 0, -.2), .06, .065), .03)
mhair = lambda q: np.maximum(ell(q, (.155, .0, 1.335), (.142, .125, .150)), np.maximum((q[:, 0]-.155)*.9-(q[:, 2]-1.36)*.9-.02, -(q[:, 2]-1.27)))
mhand = lambda q: np.minimum(ell(q, (.50, -.23, 1.01), (.065, .04, .045)), ell(q, (.42, .24, .92), (.06, .04, .04)))
DX = .60
def dress(q): q = q-np.array([DX, 0, 0], F4); r = np.hypot(q[:, 0], q[:, 1]); th = np.arctan2(q[:, 1], q[:, 0]); d = r-np.interp(q[:, 2], [0, .15, .72, .80], [.36, .33, .125, .12])-.016*np.sin(11*th)*stp(.75, .2, q[:, 2]); d = np.maximum(d*.8, np.maximum(q[:, 2]-.80, -q[:, 2])); return su(su(d, cap(q, (0, 0, .82), (0, 0, 1.10), .125, .150), .06), su(cap(q, (-.13, 0, 1.13), (-.17, -.02, 1.08), .07, .06), cap(q, (.13, 0, 1.13), (.19, -.02, 1.07), .07, .06), .02), .06)
def doll(q): q = q-np.array([DX, 0, 0], F4); d = np.minimum(cap(q, (.19, -.02, 1.05), (.43, -.10, .74), .042, .032), ell(q, (.45, -.105, .70), (.035, .03, .055))); return np.minimum(d, cap(q, (0, 0, 1.15), (0, 0, 1.32), .05, .045))
def whirl(q): q = q-np.array([DX+.02, -.02, 1.52], F4); r = np.hypot(q[:, 0], q[:, 2]*.95); return np.maximum(abs(q[:, 1]+.05-.30*np.exp(-r/.085))-.03, r-.235)*.7
# ---- levha ve fotograf ----
P0, PR = np.array([-3.35, -1.15, LOW+1.02], F4), rz(8); PH = (1.32, .03, 1.0); F0, FR = np.array([.16, -1.9, -.68+.58], F4), rz(-13); FH = (.42, .018, .58)
panel = lambda p: box((p-P0)@PR, PH); easel = lambda p: np.minimum(cap(p, (-4.3, -.95, LOW), (-4.1, -1.05, LOW+1.2), .035, .03), cap(p, (-2.35, -.75, LOW), (-2.4, -.98, LOW+1.2), .035, .03))
photo = lambda p: box((p-F0)@FR, FH)
# ---- balik basli, mercan govdeli renkli yaratik ----
C0 = np.array([2.95, -2.3, 0], F4)
def coral(p):
    q = p-C0; d = su(ell(q, (0, 0, .10), (.30, .24, .13)), cap(q, (0, 0, .10), (.02, 0, .62), .17, .13), .12)
    for a, b, e in (((.05, -.05, .30), (.34, -.10, .46), (.38, -.10, .74)), ((-.05, -.05, .22), (-.33, -.12, .34), (-.42, -.10, .58)), ((.0, .05, .42), (.24, .06, .60), (.22, .05, .86)), ((.30, -.10, .44), (.46, -.12, .50), (.54, -.10, .62)), ((-.32, -.12, .36), (-.46, -.16, .36), (-.56, -.15, .46))): d = su(d, su(cap(q, a, b, .062, .05), cap(q, b, e, .05, .036), .03), .05)
    return d+.010*tex(V1, q, (30, 30, 30))
def fishy(p): q = p-C0-np.array([-.06, 0, .96], F4); d = ell(q, (0, 0, 0), (.40, .20, .27)); d = su(d, ell(q, (-.36, 0, -.05), (.13, .12, .13)), .10); d = np.maximum(d, .022-abs(q[:, 2]+.075+.15*(q[:, 0]+.35))*1.-(q[:, 0] > -.24)*9); return su(d, np.maximum(ell(q, (.10, 0, -.26), (.20, .16, .16)), -9), .10)
def tuft(p):
    q = p-C0-np.array([.02, 0, 1.16], F4); d = np.full(len(p), 9., F4)
    for i in range(9): a = (i-4)/4; d = np.minimum(d, su(cap(q, (.10*a, .03*np.sin(i*2), 0), (.20*a+.06, .05*np.sin(i*2), .10), .030, .026), cap(q, (.20*a+.06, .05*np.sin(i*2), .10), (.24*a+.30, .06*np.sin(i*2), .04+.08*np.cos(i*3)), .026, .012), .03))
    return d
# ---- sirti donuk oturan adam; uzakta adam ile cocuk ----
S0, SRR = np.array([-2.35, 4.2, LOW], F4), rz(28)
def seated(p): q = (p-S0)@SRR; return many(q, [((0, 0, .55), (.0, -.02, 1.05), .19, .20), ((0, -.02, 1.05), (0, .02, 1.20), .15, .08), ((-.11, .05, .52), (-.13, .50, .50), .11, .09), ((.11, .05, .52), (.13, .50, .50), .11, .09), ((-.13, .5, .5), (-.13, .48, .08), .08, .06), ((.13, .5, .5), (.13, .48, .08), .08, .06), ((-.23, 0, 1.08), (-.31, .08, .78), .075, .065), ((.23, 0, 1.08), (.31, .08, .78), .075, .065), ((-.31, .08, .78), (-.16, .34, .64), .06, .05), ((.31, .08, .78), (.16, .34, .64), .06, .05)])
def shead(p): q = (p-S0)@SRR; return np.minimum(ell(q, (0, .04, 1.37), (.115, .135, .15)), cap(q, (0, .02, 1.18), (0, .03, 1.3), .065, .06))
def chair(p):
    q = (p-S0)@SRR; d = box(q-np.array([0, .10, .40], F4), (.27, .27, .025)); d = np.minimum(d, np.minimum(box(q-np.array([0, -.19, .88], F4), (.27, .02, .05)), box(q-np.array([0, -.19, .66], F4), (.27, .02, .04))))
    k = q.copy(); k[:, 0] = abs(k[:, 0]); return np.minimum(d, np.minimum(cap(k, (.24, -.17, 0), (.24, -.2, .95), .024, .02), cap(k, (.24, .34, 0), (.24, .34, .4), .024, .024)))
D0 = np.array([3.6, 13.5, 0], F4)
pair = lambda p: (lambda q: many(q, [((-.10, 0, .05), (-.07, 0, .8), .09, .12), ((.10, .05, .05), (.07, 0, .8), .09, .12), ((0, 0, .85), (0, 0, 1.3), .17, .20), ((0, 0, 1.56), (0, 0, 1.62), .10, .11), ((.2, 0, 1.32), (.36, 0, .92), .07, .05), ((-.2, 0, 1.32), (-.26, 0, .8), .07, .05), ((.50, 0, .05), (.52, 0, .5), .09, .10), ((.52, 0, .5), (.52, 0, .74), .13, .12), ((.52, 0, .93), (.52, 0, .97), .085, .09), ((.44, 0, .72), (.37, 0, .92), .04, .04)], .03))(p-D0)
def parts(p):
    """0 zemin 1 takim 2 yuz 3 sac 4 el 5 elbise 6 bebek 7 girdap 8 levha 9 ayak 10 foto 11 mercan 12 balik 13 tutam 14 oturan 15 basi 16 iskemle 17 uzaktakiler"""
    n = len(p); D = np.full((18, n), 9., F4); D[0] = ground(p)
    def put(ce, r, ids, f):
        b = ln(p-np.array(ce, F4))-r; k = b < .12; D[ids[0]] = np.minimum(D[ids[0]], np.where(k, 9, b+.05))
        if k.any():
            v = f(p[k]); v = v if isinstance(v, tuple) else (v,)
            for i, a in zip(ids, v): D[i, k] = a
    put(M0+np.array([.2, 0, .8], F4), 1.25, (1, 2, 3, 4, 5, 6, 7), lambda g: (lambda q: (suit(q), mhead(q), mhair(q), mhand(q), dress(q), doll(q), whirl(q)))((g-M0)@MR))
    put(P0, 1.75, (8,), panel); put(P0+np.array([0, .15, -.4], F4), 1.6, (9,), easel); put(F0, .8, (10,), photo); put(C0+np.array([0, 0, .7], F4), 1.0, (11, 12, 13), lambda g: (coral(g), fishy(g), tuft(g))); put(S0+np.array([0, .1, .75], F4), 1.05, (14, 15, 16), lambda g: (seated(g), shead(g), chair(g))); put(D0+np.array([.2, 0, .85], F4), 1.1, (17,), pair); return D
scene = lambda p: parts(p).min(0)
eye, aim = np.array([.25, -10.6, 2.75], F4), np.array([-.15, 0, .12], F4); fw = unit(aim-eye); rt = unit(np.cross(fw, [0, 0, 1])); up = np.cross(rt, fw); F = .52
sx, sy = np.meshgrid((np.arange(nw)+.5)/nw*2-1, 1-(np.arange(nh)+.5)/nh*2); D = fw+(sx.ravel()[:, None]*rt+sy.ravel()[:, None]*up*H/W)*F; D = (D/np.linalg.norm(D, axis=1, keepdims=True)).astype(F4)
def march(o, d, t0, t1, n, soft=None):
    t = np.full(len(d), t0, F4); live = np.arange(len(d)); hit = np.zeros(len(d), bool); res = np.ones(len(d), F4)
    for i in range(n):
        h = scene(o[live]+d[live]*t[live, None])
        if soft: res[live] = np.minimum(res[live], np.clip(.5+soft*h/t[live], 0, 1))
        e = h < (-.02 if soft else .003); hit[live[e]] = True; t[live] += np.maximum(h*.85, .02 if soft else 0); live = live[~e & (t[live] < t1)]
        if not len(live): break
    return t, hit, res
t, hit, _ = march(np.broadcast_to(eye, D.shape), D, 5., 34, 150)
far = (~hit) & (D[:, 2] < -.0015); tb = np.full(len(D), 1e5)
for i, (e, h) in enumerate(ST+[(-1e9, LOW)]):
    g = (h-eye[2])/np.minimum(D[:, 2], -1e-4); x = eye[0]+D[:, 0]*g; ok = (x >= e) & (x < (ST[i-1][0] if i else 1e9)); tb = np.where(ok, np.minimum(tb, g), tb)
t[far] = np.minimum(tb, 9e4)[far]; hit |= far; I = np.flatnonzero(hit); P = eye+D[I]*t[I, None]; fr = far[I]; ID = parts(P).argmin(0); ID[fr] = 0; E3 = np.eye(3, dtype=F4)
nr = np.stack([scene(P+E3[i]*.006)-scene(P-E3[i]*.006) for i in range(3)], -1); nr[fr] = (0, 0, 1); nr /= np.linalg.norm(nr, axis=1, keepdims=True)+1e-9
lin = lambda h: rgb(h)**2.2; one = np.ones((len(P), 3)); mix = lambda a, b, w: a*(1-w[:, None])+b*w[:, None]
def ramp(v, st): k = [a for a, _ in st]; q = np.array([lin(b) for _, b in st]); return np.stack([np.interp(v, k, q[:, i]) for i in range(3)], -1)
# ---- levha resmi: gri serit ve renkli soyut figur ----
im = Image.new("RGB", (660, 500), "#5b93bb"); d = ImageDraw.Draw(im); d.rectangle([0, 190, 660, 500], fill="#a4a49e"); d.polygon([(300, 190), (322, 190), (610, 500), (110, 500)], fill="#c9c6bb"); d.polygon([(300, 190), (110, 500), (30, 500)], fill="#6f706e")
bl = lambda pts, col: d.polygon([tuple(v) for v in curve(pts, True)], fill=col)
sl = Image.new("L", (660, 500), 0); bd = ImageDraw.Draw(sl)
for pts in ([(252, 430), (262, 330), (236, 262), (262, 206), (300, 190), (352, 202), (384, 262), (368, 330), (398, 400), (360, 446), (300, 440)], [(284, 206), (246, 170), (250, 104), (300, 66), (366, 80), (392, 128), (366, 160), (338, 208)], [(366, 246), (430, 226), (470, 170), (520, 128), (534, 160), (494, 232), (420, 286), (370, 290)], [(262, 268), (204, 270), (150, 220), (118, 160), (142, 146), (184, 196), (228, 232), (270, 226)]): bd.polygon([tuple(v) for v in curve(pts, True)], fill=255)
sl = np.asarray(sl.filter(ImageFilter.GaussianBlur(1.5)), float)/255; vy, vx = np.mgrid[0:500, 0:660]/100.; wv = vx*1.3+.9*vy+.55*np.sin(2.3*vy+1.1*vx)+.4*np.sin(3.1*vx-1.7*vy); pal = np.array([rgb(h) for h in ("#c23a26", "#eeb23a", "#f4e6c4", "#2c5fae", "#3c8f62", "#e0702c", "#6d2f7c")])*255
bk = np.floor(wv*3.1).astype(int) % 7; hh = gaussian_filter(sl, 14); gy2, gx2 = np.gradient(hh); shd = np.clip(.95+(-gx2-gy2)*-26, .55, 1.25)
im = Image.fromarray(np.clip(np.asarray(im, float)*(1-sl[..., None])+pal[bk]*shd[..., None]*sl[..., None], 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 659, 499], outline="#6a4a2c", width=16)
PT = np.asarray(im.filter(ImageFilter.GaussianBlur(2)), float)/255
# ---- fotograf: siyah beyaz, kucuk oglan (bizim cizimimiz) ----
im = Image.new("RGB", (420, 580), "#efe8d8"); d = ImageDraw.Draw(im); d.rectangle([30, 30, 390, 550], fill="#8f8674"); d.rectangle([30, 420, 390, 550], fill="#6c6456"); d.ellipse([60, 60, 360, 440], fill="#a59b87")
bl([(150, 500), (140, 380), (156, 300), (210, 282), (264, 300), (282, 380), (272, 500), (210, 512)], "#ece5d4"); bl([(158, 320), (128, 380), (136, 430), (156, 424), (168, 370)], "#ddd5c2"); bl([(262, 320), (294, 380), (286, 430), (266, 424), (252, 370)], "#cfc6b2"); d.rectangle([172, 495, 200, 545], fill="#3b342b"); d.rectangle([222, 495, 250, 545], fill="#3b342b")
bl([(164, 300), (210, 326), (256, 300), (246, 284), (174, 284)], "#fbf6ea"); d.ellipse([150, 150, 272, 296], fill="#dccfb8"); bl([(142, 226), (140, 166), (176, 128), (226, 122), (276, 156), (282, 226), (264, 210), (250, 176), (204, 186), (160, 190)], "#463c30")
for x in (184, 236): d.ellipse([x-9, 214, x+9, 230], fill="#2c251e")
d.line([210, 226, 206, 248, 214, 250], fill="#a6957c", width=5); d.line([194, 270, 226, 270], fill="#80604e", width=7); FT_ = np.asarray(im.filter(ImageFilter.GaussianBlur(2)), float)/255
pick = lambda A, u, v: np.stack([map_coordinates(A[..., i], [np.clip(v, 0, 1)*(A.shape[0]-1), np.clip(u, 0, 1)*(A.shape[1]-1)], order=1) for i in range(3)], 1)**2.2
# ---- renkler ----
col = np.zeros_like(P, float); spec = np.zeros(len(P)); q = (P-M0)@MR
for k, h in {1: "#3c3f4a", 4: "#dba886", 6: "#e9d0b8", 9: "#6a4a2c", 14: "#3a3a40", 15: "#9c7a62", 16: "#6e4a2a", 17: "#3a3c48", 13: "#5a3a20", 3: "#1d1512"}.items(): col[ID == k] = lin(h)
dist = np.maximum(P[:, 1]+10, 0); nz = tex(V2, P, (2.2, 1.0, 2.2)); n2 = tex(V1, P, (18, 9, 18))*np.exp(-dist/9); s = ID == 0; gr = ramp(.55+.07*nz*np.exp(-dist/30)+.05*n2, [(0, "#6b6d6e"), (.5, "#a2a3a0"), (1, "#c9c8c0")]); gr = mix(gr, lin("#c9d3d2")*one, .75*stp(8, 150, dist)); lev = np.interp(P[:, 2], [LOW, -.68, -.34, 0], [.84, .92, 1.0, 1.08]); gr = gr*(lev*(1-.34*stp(5.6, 1.2, dist))*np.where(nr[:, 2] > .6, 1, .55))[:, None]; col[s] = gr[s]
s = ID == 2; b = q-np.array([.17, 0, 1.30], F4); fc = mix(lin("#dfae8a")*one, lin("#2a1810")*one, np.clip(stp(.022, .012, np.hypot(b[:, 0]-.075, b[:, 2]-.035))+.8*stp(.014, .006, abs(b[:, 2]-.068))*(b[:, 0] > .04)*(b[:, 0] < .11)+stp(.016, .008, abs(b[:, 2]+.052-.10*(b[:, 0]-.1)))*(b[:, 0] > .05), 0, 1)); col[s] = fc[s]
s = ID == 5; z = q[:, 2]; col[s] = mix(ramp(np.clip(.5+.3*tex(V2, q, (20, 20, 4)), 0, 1), [(0, "#8c4048"), (.5, "#b8686a"), (1, "#d69a90")]), lin("#f0dfc4")*one, np.maximum(stp(.05, .03, abs(z-.10)), stp(.03, .015, abs(z-.80))))[s]
s = ID == 7; b = q-np.array([DX+.02, -.02, 1.52], F4); r = np.hypot(b[:, 0], b[:, 2]*.95); a = np.arctan2(b[:, 2], b[:, 0]); w = .5+.5*np.sin(a*2+34*np.sqrt(r)*1.6); col[s] = mix(mix(lin("#c8b49c")*one, lin("#33242c")*one, stp(.35, .65, w)), lin("#050405")*one, stp(.10, .035, r))[s]
g = (P-P0)@PR; s = ID == 8; col[s] = np.where((g[:, 1] < -.02)[:, None], pick(PT, (g[:, 0]/PH[0]+1)/2, (1-g[:, 2]/PH[2])/2), lin("#6a4a2c"))[s]
g = (P-F0)@FR; s = ID == 10; col[s] = np.where((g[:, 1] < -.01)[:, None], pick(FT_, (g[:, 0]/FH[0]+1)/2, (1-g[:, 2]/FH[2])/2), lin("#efe8d8"))[s]
g = P-C0; s = ID == 11; col[s] = ramp(np.clip(.5+.22*tex(V2, g, (16, 16, 16))+.35*(g[:, 2]-.4), 0, 1), [(0, "#1d3f8c"), (.45, "#2f7cc0"), (.75, "#4fb8b4"), (1, "#e6c24a")])[s]
g = g-np.array([-.06, 0, .96], F4); s = ID == 12; sc = np.maximum(0, np.cos(38*g[:, 0]+3*np.cos(34*g[:, 2])))**2; fc = ramp(np.clip(.5-1.2*g[:, 0], 0, 1), [(0, "#e08a2c"), (.45, "#d8432a"), (1, "#b82434")]); fc = mix(fc, lin("#f4c85a")*one, .55*sc*(g[:, 0] > -.12)); fc = mix(fc, lin("#2f8fa8")*one, .9*stp(.035, .02, abs(g[:, 0]+.10-.8*g[:, 2]**2)))
er = np.hypot(g[:, 0]+.215, g[:, 2]-.065); fc = mix(fc, lin("#f0c24a")*one, stp(.052, .042, er)); fc = mix(fc, lin("#0a0a10")*one, stp(.032, .024, er)); fc = mix(fc, lin("#f6e6cc")*one, .8*(abs(g[:, 2]+.075+.15*(g[:, 0]+.35)) < .055)*(g[:, 0] < -.27)); col[s] = fc[s]; spec[s] = .25; spec[ID == 11] = .12
# ---- isik ----
nl = nr@LGT; j = np.flatnonzero((nl > 0) & (P[:, 1] < 24)); sh = np.ones(len(P), F4); _, _, r = march((P+nr*.02)[j].astype(F4), np.broadcast_to(LGT, (len(j), 3)), .02, 5, 60, soft=12.); sh[j] = np.clip((r-.06)/.8, 0, 1); k = (P[:, 1] >= 24) & (ID == 0)
for e, _ in ST: sh[k & (P[:, 0] < e) & (P[:, 0] > e-.62)] = 0          # uzakta golge hesapla konur
ao = np.ones(len(P))
for h, w in ((.05, 4), (.15, 1.8), (.4, .6)): ao -= w*np.clip(h-scene((P+nr*h).astype(F4)), 0, 1)
ao = np.clip(ao, .12, 1); ao[fr] = 1; hv = LGT-D[I]; hv /= np.linalg.norm(hv, axis=1, keepdims=True); dif = np.clip(nl, 0, 1)*sh; amb = (.13+.13*np.clip(nr[:, 2], 0, 1)+.06*np.clip(-nr[:, 1], 0, 1))*ao
out = col*(dif[:, None]*np.array([1., .95, .82])*1.7+amb[:, None]*np.array([.80, .95, 1.25]))+(spec*np.clip((nr*hv).sum(1), 0, 1)**24*sh)[:, None]; out = 1-np.exp(-out*1.3)
yy = np.flatnonzero(D.reshape(nh, nw, 3)[:, nw//2, 2] < 0)[0]*Q/SS; c.px = c.ramp(c.Y/yy+.04*(c.noise(6, 40)-.5), [(0, "#2c69a6"), (.4, "#4f8fc0"), (.8, "#9cc3d2"), (1, "#d3e0dc")])
buf = np.zeros((nw*nh, 3)); buf[I] = np.clip(out, 0, 1)**(1/2.2); al = np.zeros(nw*nh); al[I] = 1; up_ = lambda a: np.asarray(Image.fromarray((np.clip(a, 0, 1)*255).round().astype(np.uint8)).resize((c.W, c.H), Image.BICUBIC), float)/255
A = up_(al.reshape(nh, nw)); c.px = np.clip(c.px, 0, 1)*(1-A[..., None])+up_(buf.reshape(nh, nw, 3))
c.save("firstdays")
