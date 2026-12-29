"""Cubist Self-Portrait (1923) uzerine: siyah kasli maske yuz, ucgen iskelet, kisa firca vuruslari, yapistirma gazete ve kagitlar."""
import numpy as np
from PIL import Image, ImageDraw
from kit import Canvas, SS, curve, rgb
W, H = 212, 288
c = Canvas(W, H, seed=31); X, Y = c.X, c.Y; rng = np.random.default_rng(12); L = np.array([-.62, -.58, .54]); L /= np.linalg.norm(L)

def touches(m, n, ln, wd, ang, jit=.10, spread=.18, a=.85):
    """Kisa firca vuruslari: rengi alttan alir."""
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im); src = np.clip(c.px, 0, 1)
    ys, xs = np.nonzero(m[::3, ::3] > .5)
    if len(ys) < 5: return
    k = rng.integers(len(ys), size=n)
    for y, x in zip(ys[k]*3, xs[k]*3):
        t = ang+rng.normal()*spread; l = ln*SS*rng.uniform(.6, 1.3)/2; w = max(int(wd*SS*rng.uniform(.7, 1.3)), 1)
        col = np.clip(src[y, x]*(1+rng.normal()*jit)+rng.normal(size=3)*jit*.2, 0, 1)*255; dx, dy = np.cos(t)*l, np.sin(t)*l
        d.line([x-dx, y-dy, x+dx, y+dy], fill=tuple(int(v) for v in col), width=w)
    c.fill(m, np.asarray(im, float)/255, a)
def plane(pts, c1, c2, ang=60, line=1., sh=0., a=1., dens=1., smooth=False, stroke=None):
    """Duz yuzey: bir kenardan otekine renk gecisi, ustunde kisa vuruslar, siyah cizgi."""
    m = c.poly(pts, smooth); t = np.radians(ang); v = X*np.cos(t)+Y*np.sin(t); q = np.array([p[0]*np.cos(t)+p[1]*np.sin(t) for p in pts])
    if sh: c.mul(c.blur(c.shift(m, 3, 3.6), 2)*(1-m)*sh, .35)
    c.fill(m, c.ramp((v-q.min())/(np.ptp(q)+1e-6), [(0, c1), (1, c2)]), a)
    area = m.sum()/SS**2; touches(m, int(area*.16*dens)+4, 6, 1.7, np.radians(stroke if stroke is not None else ang+90))
    if line: ink(list(pts)+[pts[0]], line, smooth)
    return m
def ink(p, w=1., smooth=False, a=.92, col="#17151a"): c.fill(c.stroke(p, w, smooth), col, a)

# renkler: soguk gri, yesilimsi mavi, toprak sarisi, kirik beyaz, siyah
WHT, CRE, OCH, BRN, GRY, SLT, TEA, NAV, BLK = "#eee9da", "#dccba4", "#c09a5c", "#7d5a3a", "#a3a7a2", "#6a7780", "#5f8684", "#33465a", "#1d1c22"
# ---- zemin: atolyenin parcalari ----
c.fill(np.ones_like(X), c.ramp(Y/H, [(0, "#9b9c94"), (.5, "#8a867a"), (1, "#5d574e")])); touches(np.ones_like(X), 2600, 9, 2.2, .9, .08, .5)
plane([(-4, -4), (70, -4), (40, 66), (-4, 92)], GRY, "#c9c4b2", 70, .8)
plane([(70, -4), (122, -4), (98, 30), (40, 66)], "#7f8a8c", "#b9b8aa", 20, .8)
plane([(122, -4), (216, -4), (216, 54), (152, 40)], CRE, "#968c74", 60, .8)
plane([(152, 40), (216, 54), (216, 120), (172, 104)], TEA, "#a9b9b2", 90, .8)
plane([(-4, 92), (40, 66), (58, 112), (22, 176), (-4, 170)], "#6f7f80", "#b7b39f", 110, .8)
plane([(172, 104), (216, 120), (216, 210), (188, 196)], "#8d7a58", "#c4ab78", 100, .8)
plane([(-4, 170), (22, 176), (8, 236), (-4, 240)], BRN, "#a98a5a", 80, .8)
plane([(188, 196), (216, 210), (216, 292), (196, 292)], SLT, "#444f5c", 90, .8)

# ---- omuzlar ve govde: buyuk ucgenin tabani ----
plane([(58, 150), (84, 168), (70, 292), (-4, 292), (-4, 238), (18, 196)], NAV, "#5d7484", 120, 1.4, .8)
plane([(150, 146), (186, 188), (214, 246), (214, 292), (150, 292), (134, 176)], "#222c3a", "#4d6070", 60, 1.4, .8)
plane([(84, 168), (134, 176), (150, 292), (70, 292)], "#8f9a98", SLT, 90, 1.2)
plane([(18, 196), (58, 150), (62, 206), (30, 246)], "#8fa5ab", TEA, 60, 1.)
plane([(150, 146), (186, 188), (164, 226), (142, 200)], "#56707c", "#93a6a6", 40, 1.)
plane([(104, 200), (150, 216), (138, 292), (92, 292)], BRN, OCH, 250, 1.1)
# gomlek yakasi ve boyun
plane([(82, 128), (136, 124), (140, 172), (110, 196), (82, 172)], OCH, "#6e4f36", 20, 1.)
plane([(82, 134), (106, 150), (108, 194), (82, 172)], "#e4cf9f", OCH, 30, .8)
plane([(74, 158), (84, 162), (110, 198), (92, 214), (66, 182)], WHT, "#b9bcb6", 60, 1.2, .5); plane([(146, 150), (138, 164), (110, 198), (128, 212), (154, 178)], "#cfd0c6", "#8f9a9c", 100, 1.2, .5)

# ---- sac: koyu kutle, yelpaze gibi yuzeyler ----
plane([(60, 74), (68, 40), (96, 18), (128, 14), (156, 34), (166, 66), (160, 104), (146, 92), (134, 48), (92, 50), (74, 78), (66, 106)], BLK, "#3a3a44", 40, 1.2, .7)
for p, a, b in (([(68, 40), (96, 18), (94, 50), (74, 76)], "#2f343e", "#0f0e14"), ([(96, 18), (128, 14), (118, 48), (94, 50)], "#4b5560", "#16151b"), ([(128, 14), (156, 34), (136, 50), (118, 48)], "#23222a", "#59646c"), ([(156, 34), (166, 66), (150, 84), (136, 50)], "#131218", "#3d434d")): plane(p, a, b, 70, .7, dens=1.4)

# ---- maske yuz: once butun golge, sonra yuzeyler ----
mask = c.poly([(78, 60), (92, 46), (118, 42), (140, 50), (150, 74), (150, 104), (140, 132), (120, 156), (104, 160), (88, 142), (76, 112), (72, 84)], True)
c.mul(c.blur(c.shift(mask, 5, 7), 4)*(1-mask)*.8, .3); c.solid(mask, [(0, "#4e4032"), (.4, "#a08458"), (.7, "#d8bf8c"), (1, "#f3e6c2")], L, 26)
def fp(pts, a, b, ang, line=.8): plane([p for p in pts], a, b, ang, line, a=.92, dens=1.2)
fp([(79, 60), (92, 47), (114, 43), (108, 76), (82, 80)], "#f4e8c6", "#d9bd86", 60); fp([(114, 43), (139, 50), (149, 74), (126, 78), (108, 76)], "#cbb384", "#8c8468", 20)
fp([(82, 80), (108, 76), (102, 100), (77, 104), (73, 88)], "#d2b27a", "#a98753", 80); fp([(126, 78), (149, 74), (150, 102), (128, 102)], "#7c8a84", "#59666a", 60)
fp([(77, 104), (102, 100), (98, 130), (86, 138)], "#ecd6a4", "#c49c60", 50); fp([(128, 102), (150, 102), (140, 131), (122, 138)], "#8d8566", "#5d5a50", 40)
fp([(98, 130), (122, 138), (119, 156), (104, 159), (87, 140)], "#c9ab74", "#8a6a45", 80); fp([(102, 100), (128, 102), (122, 138), (98, 130)], "#e8d3a2", "#a88c60", 30)
# burun: uzun kama, isikli ve golgeli iki yuz; burun deligi yok
nz = c.poly([(112, 70), (120, 70), (131, 122), (100, 121)]); c.mul(c.blur(c.shift(nz, 4, 2), 1.4)*(1-nz)*mask*.8, .45)
plane([(112, 70), (117, 70), (113, 125), (99, 121)], "#fff4d4", "#ebd09a", 90, .9, dens=1.); plane([(117, 70), (121, 70), (131, 121), (113, 125)], "#8a6c48", "#5c4634", 60, .9, dens=1.)
# gozler: badem, biri dolu biri yarim yuzey
def eye(cx, cy, w, h, lit):
    m = c.poly([(cx-w, cy+1), (cx-w*.2, cy-h), (cx+w, cy-.5), (cx+w*.2, cy+h)], True); c.fill(m, WHT if lit else "#aab4ae"); c.fill(m*(X > cx+w*.1), "#8fa0a0" if lit else "#3a454c", .8)
    c.fill(c.ellipse(cx, cy, h*.95, h*.98)*m, "#15131a"); c.fill(c.ellipse(cx-.9, cy-1.2, .9, .9), "#f4efe0")
    ink([(cx-w, cy+1, 1), (cx-w*.2, cy-h, 2), (cx+w, cy-.5, 1.2)], 1, True); ink([(cx-w, cy+1, .6), (cx+w*.2, cy+h, 1.1), (cx+w, cy-.5, .6)], 1, True)
eye(92, 87, 10, 4.6, True); eye(136, 86, 9, 4.8, False)
# kalin siyah kaslar
ink([(77, 82, 2.4), (86, 72, 5.4), (98, 71, 5), (108, 77, 2)], 1, True, 1); ink([(123, 77, 2), (131, 69.5, 5.2), (142, 70, 5), (149.4, 79, 2)], 1, True, 1)
# favoriler, cene cizgisi
plane([(73, 88), (79, 90), (84, 116), (78, 114)], BLK, "#33333c", 90, .6); plane([(150, 86), (145, 90), (142, 118), (148, 110)], BLK, "#33333c", 90, .6)
# kulak: yarim daire yuzey
plane([(152, 78), (162, 74), (166, 88), (158, 104), (151, 100)], OCH, "#7a5a3a", 50, 1.); plane([(155, 82), (161, 80), (159, 97), (154, 95)], "#6a4c34", "#b98f58", 50, .6)

# ---- kucuk saydam bolmeler: govde cevreye karisir ----
def shard(p, col, ang, a=.6, line=.7):
    m = c.poly(p)*(1-mask); t = np.radians(ang); v = X*np.cos(t)+Y*np.sin(t); q = np.array([u*np.cos(t)+w*np.sin(t) for u, w in p]); g = np.clip((v-q.min())/np.ptp(q), 0, 1)
    c.fill(m*g, col, a); touches(m, int(m.sum()/SS**2*.10)+3, 5, 1.6, t+1.57); c.fill(c.stroke(list(p)+[p[0]], line, False)*(1-mask), "#17151a", .85)
for p, col, ang in (([(40, 66), (68, 58), (62, 100), (30, 92)], "#dfe2d6", 200), ([(30, 92), (62, 100), (56, 150), (22, 140)], "#4d6872", 60), ([(56, 150), (22, 140), (4, 172), (40, 178)], "#c8b48a", 120), ([(4, 172), (40, 178), (28, 206), (-4, 206)], "#33424c", 80),
    ([(152, 40), (178, 46), (184, 84), (164, 78)], "#e8dfc2", 270), ([(164, 78), (184, 84), (196, 116), (168, 112)], "#3d5862", 80), ([(178, 46), (216, 54), (216, 88), (184, 84)], "#50706f", 60), ([(168, 112), (196, 116), (190, 176), (160, 160)], "#5c4b38", 100),
    ([(190, 176), (216, 170), (216, 216), (196, 204)], "#e2cd98", 80), ([(70, 24), (98, 8), (92, 22), (62, 48)], "#46555c", 60), ([(20, 30), (50, 24), (40, 66), (8, 74)], "#77888a", 70), ([(122, -4), (150, -4), (156, 34), (134, 16)], "#5b6a6c", 80),
    ([(70, 200), (104, 200), (98, 232), (66, 236)], "#dfe0d2", 220), ([(104, 200), (128, 212), (122, 240), (98, 232)], "#4b3526", 60), ([(128, 212), (150, 216), (146, 250), (122, 240)], "#e6c98a", 90), ([(66, 236), (98, 232), (92, 262), (60, 268)], "#2c3b46", 70),
    ([(150, 216), (176, 206), (190, 244), (146, 250)], "#a9bcba", 250), ([(146, 250), (190, 244), (186, 292), (140, 292)], "#141c26", 90), ([(164, 188), (186, 188), (200, 220), (176, 206)], "#1b2733", 50), ([(18, 196), (44, 172), (52, 204), (30, 214)], "#e0e4d8", 230)): shard(p, col, ang)

# ---- ucgen iskelet: yuzden omuza inen siyah cizgiler ----
for p, w in (([(116, 6), (12, 262)], 1.5), ([(116, 6), (204, 250)], 1.5), ([(12, 262), (204, 250)], 1.3), ([(40, 192), (172, 162)], 1.1), ([(70, 118), (188, 206)], .9), ([(150, 60), (52, 284)], .9), ([(88, 74), (164, 286)], .8)):
    q = c.stroke(p, w, False); c.fill(q*(1-mask*.72), "#17151a", .85)

# ---- yapistirma kagitlar ----
def paper(ctr, w, h, ang, col, draw=None, sh=.8):
    """Tuvale yapisik kagit; draw(d, P) ustundeki baskiyi maskeye cizer."""
    t = np.radians(ang); P = lambda u, v: (ctr[0]+u*w*np.cos(t)-v*h*np.sin(t), ctr[1]+u*w*np.sin(t)+v*h*np.cos(t))
    e = [P(-.5, -.5), P(-.1, -.505), P(.5, -.5), P(.495, .1), P(.5, .5), P(.12, .492), P(-.5, .5), P(-.492, -.1)]; m = c.poly(e)
    c.mul(c.blur(c.shift(m, 2, 2.6), 1.2)*(1-m)*sh, .3); U = ((X-ctr[0])*np.cos(t)+(Y-ctr[1])*np.sin(t))/w; c.fill(m, c.ramp(U+.5, [(0, col[0]), (1, col[1])])); c.px *= 1+((c.noise(3, 3)-.5)*.10*m)[..., None]
    if draw: draw(P, m)
    ink([(a+.3, b+.3) for a, b in e[4:7]], .5, False, .4); return m
def news(cols, rows, seed, head):
    g = np.random.default_rng(seed)
    def f(P, m):
        def fn(d):
            q = lambda u0, v0, u1, v1, w: d.line([tuple(z*SS for z in P(u0, v0)), tuple(z*SS for z in P(u1, v1))], fill=255, width=max(int(w*SS), 1))
            y0 = -.42
            if head: q(-.44, -.40, .40, -.40, 2.6); q(-.44, -.31, .16, -.31, 1.1); y0 = -.22
            for i in range(cols):
                a, b = -.45+.92*i/cols, -.45+.92*(i+1)/cols-.03
                for j in range(rows):
                    v = y0+(.45-y0)*(j+.5)/rows; u = a
                    if (i*5+j) % 11 == 7: q(a, v, b, v, 1.2); continue
                    while u < b-.01: l = g.uniform(.02, .07); q(u, v, min(u+l, b), v, .62); u += l+.014
        c.fill(c._draw(fn)*m, "#4a453e", .8)
    return f
paper((49, 236), 66, 54, -17, ("#ddd0a8", "#c2b082"), news(3, 13, 3, True))
paper((126, 262), 58, 20, 9, ("#cfc096", "#b5a377"), news(3, 5, 5, False))
# sagda bej reklam kagidi, yarim daire koyu acikligi
def arch(P, m):
    a = np.linspace(0, np.pi, 30); s = c.poly([P(.02+.30*np.cos(q), .22-.34*np.sin(q)) for q in a]); c.fill(s, "#2a2a30"); c.mul(np.clip(s-c.shift(s, 1.4, 1.6), 0, 1), .5)
    c.fill(c.stroke([P(-.40, .36), P(.40, .36)], 1., False), "#8a5a3a", .8); c.fill(c.stroke([P(-.40, -.38), P(.40, -.38)], 1., False), "#8a5a3a", .8)
paper((180, 146), 40, 52, 12, ("#e6d3a6", "#cdb27c"), arch)
# ince sigara kagidi ve kucuk dia cercevesi
sg = paper((36, 124), 20, 46, 24, ("#f1efe6", "#dad9cf"), None, .5); 
for u in (-.18, .18): t = np.radians(24); ink([(36+u*20*np.cos(t)-v*46*np.sin(t), 124+u*20*np.sin(t)+v*46*np.cos(t)) for v in (-.49, .49)], .4, False, .3)
def dia(P, m):
    q = c.poly([P(-.28, -.26), P(.28, -.26), P(.28, .26), P(-.28, .26)]); c.fill(q, c.ramp((Y-196)/24, [(0, "#1b2834"), (1, "#5e7a84")])); c.mul(np.clip(q-c.shift(q, 1, 1.2), 0, 1), .4)
paper((172, 226), 27, 27, -11, ("#efe9d8", "#d6cdb4"), dia)
c.mul(np.clip((np.hypot((X-108)/140, (Y-130)/190)-.7)*1.2, 0, 1), np.array([.62, .60, .60]))
c.save("cubistself", colors=176)
