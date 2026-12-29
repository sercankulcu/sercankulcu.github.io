"""Velazquez Painting the Infanta Margarita... (1958) uzerine: saydam Infanta, Prado galerisi, isik seritleri, kucuk ressam."""
import numpy as np
from kit import Canvas, SS, curve
W, H = 196, 288
c = Canvas(W, H, seed=21); L = np.array([.60, -.55, .58]); L /= np.linalg.norm(L); one = np.ones_like(c.X)
rng = np.random.default_rng(4)
# ---- galeri: kacis noktasi solda, sag duvar resimlerle dolu ----
VX, VY = 66, 128
c.fill(one, c.ramp(np.clip(np.hypot((c.X-VX)/150, (c.Y-VY)/190)+(c.noise(10, 16)-.5)*.14, 0, 1), [(0, "#c9a265"), (.22, "#9b703c"), (.5, "#63411f"), (.8, "#36210f"), (1, "#1c1009")]))
P = lambda x, y, d: (VX+(x-VX)*d, VY+(y-VY)*d)      # d=1 on kenar, kucuk d uzak
def quadw(d0, d1, y0, y1, x=196): return [P(x, y0, d0), P(x, y0, d1), P(x, y1, d1), P(x, y1, d0)]
far = .16
wall = c.poly(quadw(far, 1.3, 4, 214)); c.fill(wall, c.ramp(np.clip((c.X-VX)/130, 0, 1), [(0, "#b98a52"), (.5, "#7d4e2c"), (1, "#472616")]), .9)
wl = c.poly(quadw(far, 1.3, 4, 214, -120)); c.fill(wl, c.ramp(np.clip((VX-c.X)/70, 0, 1), [(0, "#a8794a"), (1, "#3a2012")]), .9)
fl = c.poly([P(196, 214, far), P(196, 214, 2), P(-120, 214, 2), P(-120, 214, far)]); c.fill(fl, c.ramp(np.clip((c.Y-140)/110, 0, 1), [(0, "#c39a62"), (.4, "#8a5d33"), (1, "#3c2314")]), .95)
ce = c.poly([P(196, 4, far), P(196, 4, 2), P(-120, 4, 2), P(-120, 4, far)]); c.fill(ce, c.ramp(np.clip((110-c.Y)/110, 0, 1), [(0, "#d2ad74"), (.5, "#946b41"), (1, "#5a3c22")]), .95)
e0 = [P(196, 4, far), P(196, 214, far), P(-120, 214, far), P(-120, 4, far)]; c.fill(c.poly(e0), "#dcb878"); c.fill(c.poly([P(80, 90, far), P(110, 90, far), P(110, 214, far), P(80, 214, far)]), "#4a2c18")
# tavan pencereleri ve yerdeki isik dikdortgenleri
for d in (.2, .27, .37, .52, .74, 1.05):
    e = d*1.2; c.fill(c.poly([P(60, 4, d), P(120, 4, d), P(120, 4, e), P(60, 4, e)]), "#fdf0c6", .95); c.fill(c.poly([P(-60, 214, d), P(110, 214, d), P(110, 214, e), P(-60, 214, e)]), "#f6dfa2", .72)
# duvardaki tablolar
def pic(d0, d1, y0, y1, k, x=196):
    c.mul(c.blur(c.shift(c.poly(quadw(d0, d1, y0, y1, x)), -.8, 1.6), .5), .5); c.fill(c.poly(quadw(d0, d1, y0, y1, x)), "#d3a24a"); a = (d1-d0)*.09; b = (y1-y0)*.08
    m = c.poly(quadw(d0+a, d1-a, y0+b, y1-b, x)); q = np.clip(c.noise(9, 12)*.6+.22, 0, 1); pal = [[(0, "#1a0f0c"), (.5, "#5a2f22"), (.8, "#a86a44"), (1, "#e8c79a")], [(0, "#14181a"), (.5, "#3f4d4c"), (.8, "#8d9a86"), (1, "#dcd9b8")], [(0, "#1a0b0a"), (.5, "#7a2a1e"), (.8, "#b8604a"), (1, "#efc6a0")]][k % 3]
    c.fill(m, c.ramp(np.clip(q*1.25-.28, 0, 1), pal))
    xm = (P(x, 0, d0)[0]+P(x, 0, d1)[0])/2; s = (d0+d1)/2; ym = (y0+y1)/2; yy = P(x, ym, s)[1]; w = abs(P(x, 0, d1)[0]-P(x, 0, d0)[0]); hh = (y1-y0)*s
    c.fill(c.blur(np.maximum(c.ellipse(xm, yy+hh*.34, w*.30, hh*.32), c.ellipse(xm, yy-hh*.02, w*.13, hh*.17)), .5)*m, "#120b09", .8); c.fill(c.blur(c.ellipse(xm, yy+hh*.10, w*.15, hh*.045), .3)*m, "#e6dcc4", .85); c.fill(c.blur(c.ellipse(xm, yy-hh*.03, w*.085, hh*.105), .3)*m, "#d9a47a", .95)
for k, (d0, d1, y0, y1) in enumerate([(.20, .26, 40, 140), (.29, .38, 20, 92), (.29, .38, 104, 160), (.42, .55, 14, 78), (.42, .55, 88, 168), (.60, .78, 16, 66), (.60, .78, 76, 128), (.60, .78, 136, 178), (.84, 1.02, 12, 84), (.84, 1.02, 96, 172)]): pic(d0, d1, y0, y1, k)
for k, (d0, d1, y0, y1) in enumerate([(.21, .27, 34, 120), (.30, .38, 24, 96), (.30, .38, 108, 164)]): pic(d0, d1, y0, y1, k+1, -120)
# duvar dibindeki heykeller
for d, s in ((.36, 1), (.50, 1.1), (.72, 1.2)):
    x, y = P(182, 214, d); h = 74*d*s; ST = [(0, "#4b3626"), (.5, "#a98c66"), (1, "#f6e7c2")]
    m = np.maximum.reduce([c.poly([(x-h*.10, y-h*.52), (x+h*.10, y-h*.52), (x+h*.12, y), (x-h*.12, y)]), c.poly([(x-h*.15, y-h*.56), (x+h*.15, y-h*.56), (x+h*.15, y-h*.51), (x-h*.15, y-h*.51)])]); c.mul(c.blur(c.shift(m, -2*d, 1), .8), .6); c.solid(m, ST, L, 1.6)
    m = np.maximum.reduce([c.poly([(x-h*.16, y-h*.58), (x-h*.15, y-h*.70), (x-h*.05, y-h*.77), (x+h*.05, y-h*.77), (x+h*.15, y-h*.70), (x+h*.16, y-h*.58)], True), c.stroke([(x, y-h*.74), (x, y-h*.84)], h*.075, False), c.ellipse(x-h*.008, y-h*.90, h*.066, h*.092)]); c.solid(m, ST, L, 2)
# ---- ressam: kucuk karanlik siluet, onunde kisaltilmis siyah beyaz Infanta ----
px0, py0 = 151, 196
c.mul(c.blur(c.poly([(150, 194), (158, 196), (120, 214), (104, 212)]), 1.4), .45)
pan = [(163, 112), (181, 103), (181, 209), (163, 199)]; c.mul(c.blur(c.shift(c.poly(pan), -3, 3), 1.6), .45)
c.fill(c.poly(pan), c.ramp((c.Y-103)/100, [(0, "#8d877c"), (.5, "#57534c"), (1, "#2c2925")])); c.fill(c.stroke(pan+[pan[0]], .8, False), "#e9d9b0", .9)
mp = c.poly(pan)
c.solid(c.poly([(170, 158), (175, 158), (179.6, 176), (180.5, 200), (172, 201), (164.3, 193), (165.5, 172)], True)*mp, [(0, "#4d4a46"), (.6, "#b9b5ab"), (1, "#f7f4ea")], L, 5, bump=c.noise(1.2, .7)*1.6)
c.solid(c.poly([(169.5, 142), (175.5, 141.5), (177, 150), (174.6, 160), (170.6, 160), (168, 150)], True), [(0, "#3b3936"), (.6, "#9d998f"), (1, "#efece2")], L, 2)
c.fill(c.ellipse(172.6, 132.5, 4.1, 6.6), "#77736b"); c.solid(c.ellipse(172.6, 133, 2.5, 4.7), [(0, "#8d8980"), (1, "#fbf8ee")], L, 2)
DK = [(0, "#070404"), (.6, "#1d110d"), (1, "#5a3a24")]
vz = np.maximum.reduce([c.poly([(144, 164), (147, 161.4), (153, 161.4), (156.4, 165), (157.5, 178), (156, 187), (145, 187), (142.6, 178)], True), c.stroke([(147, 185, 4), (146, 199, 2.4), (143.4, 200.6, 2)], smooth=False), c.stroke([(153, 185, 4), (154, 200, 2.4), (156.8, 201.4, 2)], smooth=False), c.stroke([(155, 166, 3.2), (159.5, 172, 2.6), (164, 166, 1.8)], smooth=False), c.stroke([(145.4, 167, 3.2), (143.6, 175, 2.8), (147, 180, 2.2)], smooth=False), c.ellipse(150.4, 156, 3.1, 4), c.ellipse(149.2, 157.4, 3.6, 4.2)])
c.solid(vz, DK, L, 3); c.fill(c.stroke([(163, 167), (168.6, 159.5)], .6, False), "#e8cf96"); c.fill(c.ellipse(147.4, 181.6, 4, 2.4, 20), "#8a6236"); c.fill(c.stroke([(152.4, 153, .5), (153.4, 156.5, .7)]), "#d9a676", .8)

# ---- isik seritleri (arka) ----
ray = c.noise(.5, .5)
def beam(x0, x1, sl, a, col="#ffeab4"):
    m = c.poly([(x0, 0), (x1, 0), (x1-sl*H, H), (x0-sl*H, H)]); c.fill(m*np.clip(1.15-c.Y/H*.9, 0, 1), col, a)
for q in ((226, 240, .62, .30), (250, 256, .62, .34), (200, 205, .62, .22)): beam(*q)

# ---- Infanta: once butunu cizilir, sonra arkadaki galeriyle karistirilir ----
back = c.px.copy(); veil = np.zeros_like(c.X)
def lay(m, a):
    global veil
    veil = np.where(m > .02, np.maximum(veil*(1-m), a*m), veil)
def dabs(mask, flow, cols, ln, w, a):
    """Kumas yonunde kisa firca darbeleri: cols = [(renk, sayi, x agirligi)]."""
    ys, xs = np.where(mask[::4, ::4] > .5)
    for col, n, side in cols:
        p = np.exp(side*(xs/xs.max()-.5)*2-abs(side)*.4*(ys/ys.max()-.5)); idx = rng.choice(len(xs), n, p=p/p.sum())
        def fn(d):
            for i in idx:
                x, y = float(xs[i])+rng.random(), float(ys[i])+rng.random(); l = ln*rng.uniform(.4, 1.3); q = [(x*SS, y*SS)]
                for _ in range(5): dx, dy = flow(x, y); x += dx*l/5; y += dy*l/5; q.append((x*SS, y*SS))
                d.line(q, fill=int(rng.uniform(120, 255)), width=max(1, int(w*SS*rng.uniform(.5, 1.2))))
        c.fill(c._draw(fn)*mask, col, a)
SIL = [(0, "#4f3d3a"), (.3, "#8f756c"), (.55, "#cbb2a2"), (.78, "#f0e0cc"), (1, "#fffaf0")]; ROSE = [(0, "#5a1c1a"), (.45, "#b04a40"), (.75, "#e38a74"), (1, "#ffd3bd")]
skirt = c.poly([(74, 172), (56, 177), (32, 185), (12, 199), (2, 220), (-3, 246), (-1, 266), (22, 275), (52, 279), (84, 280), (116, 277), (142, 270), (155, 262), (156, 240), (149, 215), (133, 196), (110, 184), (90, 175)], True)
ang = np.arctan2(c.X-80, c.Y-118); rr = np.clip((c.Y-176)/50, 0, 1); fold = (np.sin(ang*13+.7*np.sin(c.Y*.045))*2.2+np.sin(ang*29+2)*.5)*rr
c.mul(c.blur(c.shift(skirt, -3, 4), 3), .5); c.solid(skirt, SIL, L, 22, bump=c.bump(30, 222, 32, 34, 7)+c.bump(118, 222, 30, 32, 7)+fold); lay(skirt, .66)
def fl(x, y): v = np.array([x-80, y-118.]); v = v/np.hypot(*v); return v+np.array([.10*np.sin(y*.12+x*.1), 0])
dabs(skirt, fl, [("#5d4a48", 260, -1.6), ("#8c7a78", 240, -1), ("#fff8ea", 520, 1.5), ("#ffffff", 200, 2), ("#c9695a", 90, 0), ("#8fa0a8", 120, -.6)], 9, .8, .62)
for y, w in ((1.0, 5), (.79, 4.2), (.59, 3.4)):
    pts = [(80+(x-80)*(.38+.62*y), 174+(yy-174)*y-6*y) for x, yy in ((-4, 258), (24, 269), (54, 274), (84, 275), (116, 271), (154, 257))]
    m = c.stroke([p+(w,) for p in pts])*skirt; c.mul(c.blur(c.shift(m, -.5, 1.6), .7)*skirt, .7); c.solid(m, ROSE, L, 2.4, bump=fold*.8); c.fill(c.stroke([(p[0], p[1]-w*.5, .7) for p in pts])*skirt, "#fff3dc", .75)
    q = curve(pts, False, 5)
    for x, yy in q[2::4]: c.solid(np.maximum(c.ellipse(x-2.2, yy, 2.6, 1.9, 25), c.ellipse(x+2.2, yy, 2.6, 1.9, -25))*skirt, ROSE, L, 1.6); c.fill(c.ellipse(x, yy, 1, 1)*skirt, "#fff3dc")
for sgn in (-1, 1):
    arm = c.poly([(78+sgn*16, 129), (78+sgn*26, 129.6), (78+sgn*35, 138), (78+sgn*41, 153), (78+sgn*45, 168), (78+sgn*44, 177), (78+sgn*37, 179), (78+sgn*32, 169), (78+sgn*25, 156), (78+sgn*18, 144)], True)
    al = (c.Y*.92+sgn*(c.X-78)*.40); c.mul(c.blur(c.shift(arm, -1.4, 2), 1.4)*skirt, .7); c.solid(arm, SIL, L, 8, bump=np.sin(al*.52)*1.7); lay(arm, .86); dabs(arm, lambda x, y: np.array([.45*sgn, .9]), [("#6b5550", 40, -1), ("#fffaf0", 110, 1.2), ("#ffffff", 40, 1.6)], 5, .7, .6)
    for h in (2.2, 8.2, 14.2): c.fill(arm*np.clip(1-abs(al-(131+h*2.9+10*(sgn > 0)*0))/1.3, 0, 1), "#b5483c", .8)
    cf = c.ellipse(78+sgn*42, 179.6, 7.4, 4.2, sgn*20); c.solid(cf, [(0, "#8a7c72"), (.6, "#e8ddcc"), (1, "#ffffff")], L, 3, bump=np.sin(np.arctan2(c.Y-176, c.X-78-sgn*42)*12)*.7); lay(cf, .92)
bod = c.poly([(58, 131), (67, 127), (78, 129), (89, 127), (98, 131), (96, 145), (91, 160), (86, 172), (78, 180), (70, 172), (65, 160), (60, 145)], True)
c.mul(c.blur(c.shift(bod, -1, 3), 2)*skirt, .6); c.solid(bod, SIL, L, 10, bump=c.bump(71, 142, 6, 9, 1.4)+c.bump(86, 142, 6, 9, 1.4)+np.sin((c.X-78)*(.55+.004*(c.Y-130)))*.55); lay(bod, .92)
dabs(bod, lambda x, y: np.array([-(x-78)*.018, 1]), [("#6b5550", 60, -1.4), ("#fffaf0", 170, 1.1), ("#ffffff", 60, 1.6), ("#c9695a", 16, 0)], 6, .7, .55)
for k in range(5): y = 138+k*8.4; h = 11-k*1.7; m = c.stroke([(78-h, y-2.4, 1), (78, y+1.6, 2.2), (78+h, y-2.4, 1)]); c.mul(c.blur(c.shift(m, 0, 1), .5), .7); c.solid(m, ROSE, L, 1.2)
SKIN = [(0, "#7a4b38"), (.35, "#bd8a70"), (.62, "#ecc4a6"), (.84, "#fde6cf"), (1, "#fffbf0")]
nk = c.poly([(72, 106), (84.6, 106), (85, 116), (97, 124), (101, 131), (90, 131), (78, 133.4), (66, 131), (55, 131), (59, 124), (71, 116)], True); c.solid(nk, SKIN, L, 8); lay(nk, .95); c.mul(c.blur(c.ellipse(77, 112.6, 8, 3.4), 1.6)*nk, .62)
lace = c.stroke([(54, 130, 2.6), (65, 131.4, 3), (78, 134.6, 3.2), (91, 131.4, 3), (102, 130, 2.6)]); c.solid(lace, [(0, "#93867b"), (.6, "#efe6d6"), (1, "#ffffff")], L, 1.6, bump=np.sin(c.X*2.2)*.5); lay(lace, .95)
c.solid(c.ellipse(78, 140, 4, 3.6), ROSE, L, 2, bump=np.sin(np.arctan2(c.Y-140, c.X-78)*6)*.6); c.solid(c.ellipse(78, 140, 1.6, 1.5), [(0, "#5a3a10"), (.6, "#d7a43c"), (1, "#fff3b8")], L, 1.4)
# saclar: ince ve yumusak, yandan ayrilmis, omuza inen
HA = [(0, "#4f3014"), (.35, "#94642e"), (.62, "#cf9f55"), (.84, "#edcb88"), (1, "#fdeec4")]
hair = c.poly([(76, 70), (67, 70.6), (60, 76), (56, 85), (55, 96), (52, 106), (51, 116), (56, 122), (62, 121), (66, 113), (67, 102), (90, 102), (91, 112), (95, 121), (101, 123), (106, 117), (105, 107), (101.4, 97), (100.6, 86), (96, 76.6), (87, 71)], True)
c.mul(c.blur(c.shift(hair, -1.4, 2), 1.6), .7); c.solid(hair, HA, L, 10); lay(hair, .94)
def hf(x, y):
    t = np.clip((y-70)/40, 0, 1); s = np.sign(x-82) or 1; return np.array([s*(1-t)**2*1.5+.28*np.sin(y*.36+x*.2), .25+t*1.2])
dabs(hair, hf, [("#6d431c", 130, -.8), ("#a87434", 150, 0), ("#f7dc9c", 170, .8), ("#fff2cc", 60, 1.4)], 11, .5, .65)
# yuz: cocuk yuzu, uzerinde ust uste gelen boynuzlar
face = c.poly([(78.4, 77), (70.4, 78.6), (65.6, 85.6), (65, 94), (67.4, 102), (72.6, 108.6), (78.2, 111), (83.8, 108.6), (89, 102), (91.4, 94), (91, 85.6), (86.4, 78.6)], True); c.mul(c.blur(c.shift(face, -1, 1.8), 1.3)*np.maximum(hair, nk), .62)
fb = c.bump(71.4, 100, 5, 5, 1.9)+c.bump(85.6, 100, 5, 5, 1.9)+c.bump(78.4, 84, 10, 6, 1.6)+c.bump(78.3, 107.6, 3.4, 2.4, 1.1)-c.bump(72, 93.6, 4, 2.4, 1)-c.bump(85, 93.6, 4, 2.4, 1)+c.bump(78.6, 98.4, 1.7, 3.4, 1.7); c.solid(face, SKIN, L, 13, bump=fb); lay(face, .97)
def horn(p, w, stops=SKIN, al=1., r=None):
    q = curve(p, False, 6); n = len(q); m = c.stroke([(x, y, max(w*(1-i/(n-1))**.85, .3)) for i, (x, y) in enumerate(q)], smooth=False); c.mul(c.blur(c.shift(m, -.4, .8), .5), .80); c.solid(m, stops, L, r or w*.55, alpha=al); return m
for p, w, a in (([(66.6, 100), (65.8, 92), (67.6, 84), (74, 78.6), (82, 77.6)], 4.4, .9), ([(90.4, 99), (91.2, 91), (89, 84), (83.6, 80.4)], 4.0, .9), ([(73.6, 108.4), (69.4, 104.6), (68.4, 100), (71, 97), (75, 97.4)], 4.2, .8), ([(83.6, 108.2), (88, 104), (88.8, 99.6), (86, 97), (82.4, 97.6)], 4.2, .8), ([(78.6, 101.4), (78.9, 97), (78.4, 91), (76.4, 87)], 3.2, .95)): lay(horn(p, w, al=a), .96)
for sx in (-1, 1):
    x = 78.4+sx*6.2; y = 92.6; c.fill(c.stroke([(x-2.9, y+.3, .5), (x, y, 2.5), (x+2.9, y+.3, .5)]), "#f7eee0"); c.fill(c.ellipse(x+.2, y, 1.5, 1.5), "#33211b"); c.fill(c.ellipse(x+.7, y-.5, .45, .45), "#ffffff"); c.fill(c.stroke([(x-3.1, y, .5), (x, y-1.5, .9), (x+3.1, y, .5)]), "#5a3626", .9); c.fill(c.stroke([(x-3.2, y-3.6, .4), (x, y-4.5, .7), (x+3.2, y-3.6, .4)]), "#a87a48", .6)
c.fill(c.stroke([(75.8, 105, .5), (77.4, 104.5, 1.1), (78.5, 104.9, 1), (79.6, 104.5, 1.1), (81.2, 105, .5)]), "#b8463c"); c.fill(c.stroke([(76.6, 105.9, .5), (78.5, 106.4, 1.1), (80.4, 105.9, .5)]), "#db7d6e")
c.fill(c.stroke([(77, 101.8, .4), (78.6, 102.3, .7), (80.2, 101.8, .4)]), "#a5634c", .6)
for x, a in ((70.4, .28), (86.6, .24)): c.fill(c.blur(c.ellipse(x, 101, 3.4, 2.6), 1.2), "#e0786a", a)
bw = np.maximum.reduce([c.poly([(97, 86), (101, 78.6), (107, 78), (109, 83), (105, 88)], True), c.poly([(97, 88), (104, 89), (109, 95), (106, 100), (99.6, 95)], True)]); c.solid(bw, ROSE, L, 3, bump=np.sin(np.arctan2(c.Y-87, c.X-97)*9)*.8); c.solid(c.ellipse(97.6, 87.4, 2.2, 2.4), ROSE, L, 2); lay(bw, .95)
hn = c.poly([(30, 178), (39, 178), (40, 185), (35, 190), (29, 187)], True); c.solid(hn, SKIN, L, 4); lay(hn, .95)
hk = c.poly([(28, 184), (36, 185), (43, 194), (46, 208), (42, 226), (36, 219), (29, 234), (22, 221), (15, 226), (18, 207), (21, 193)], True); c.mul(c.blur(c.shift(hk, -2, 3), 1.6), .6)
c.solid(hk, [(0, "#8a7a72"), (.45, "#cfc2b4"), (.75, "#f6efe2"), (1, "#ffffff")], L, 7, bump=np.sin(np.arctan2(c.X-32, c.Y-172)*15)*1.7); lay(hk, .95); dabs(hk, lambda x, y: np.array([(x-32)*.03, 1]), [("#9c8e84", 30, -1), ("#ffffff", 90, .6)], 8, .6, .6)
hd = c.poly([(116, 180), (123, 178), (129, 183), (130, 190), (124, 194), (117, 189)], True); c.solid(hd, SKIN, L, 4); lay(hd, .85)
# saydamlik
c.px = back*(1-veil[..., None])+c.px*veil[..., None]
def tracks(d):
    for i in range(26):
        a = rng.uniform(-1.0, 1.9); cv = rng.uniform(-.05, .05); r = rng.uniform(10, 34); x, y = 121+rng.uniform(-3, 4), 185+rng.uniform(-4, 4)
        for k in range(int(r)):
            x += np.cos(a); y += np.sin(a); a += cv*(1+k*.04); q = (.5-.25*k/r)*SS; d.ellipse([x*SS-q, y*SS-q, x*SS+q, y*SS+q], fill=int(255-120*k/r))
c.fill(c._draw(tracks), "#fff6da", .95)
c.solid(c.ellipse(131, 193, 2.8, 2.4), ROSE, L, 2, bump=np.sin(np.arctan2(c.Y-193, c.X-131)*6)*.5)

# ---- etek ucunda siyah boynuzlar ve at basi ----
BK = [(0, "#050304"), (.55, "#1c1416"), (.85, "#5b4a48"), (1, "#cdbba6")]
for x, y, k, s in ((8, 268, 1, 1), (24, 274, .8, -1), (72, 279, 1.05, 1), (90, 280, .75, -1), (107, 278, 1, 1), (126, 273, .8, -1), (143, 266, .95, 1)): horn([(x, y), (x+s*2*k, y-9*k), (x+s*7*k, y-17*k), (x+s*14*k, y-21*k)], 8*k, BK)
hx, hy = 43, 260; ho = c.poly([(hx+q*1.15, hy+r*1.15) for q, r in ((8, 18), (9, 4), (6, -6), (3, -12), (1, -7), (-3, -6), (-8, 1), (-13, 7), (-13, 11), (-9, 12), (-4, 9), (-1, 10), (-3, 18))], True); c.mul(c.blur(c.shift(ho, -1, 1.5), .8), .6); c.solid(ho, BK, L, 4, bump=c.bump(hx-3, hy+2, 5, 4, 2)); c.fill(c.ellipse(hx-3, hy-.6, 1, .8), "#e8d2ac"); c.fill(c.stroke([(hx+7.5, hy-10, 1), (hx+12, hy, 2), (hx+12, hy+14, 2.4)]), "#120b0c")

# ---- firca izleri: rahat, hizli darbeler ----
def dash(pts, w, col, a):
    q = curve(pts, False, 12); t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nr = np.stack([-t[:, 1], t[:, 0]], 1); n = len(q)
    def fn(d):
        for o in np.linspace(-.5, .5, max(5, int(w*2.4))):
            i0, i1 = int(rng.uniform(0, .22)*n), int(n*rng.uniform(.62, 1)); p = q+nr*o*w*np.sin(np.pi*np.linspace(.2, .95, n))[:, None]; d.line([tuple(v*SS) for v in p[i0:i1]], fill=int(rng.uniform(110, 255)), width=max(1, int(rng.uniform(.35, .8)*SS)))
    c.fill(c._draw(fn), col, a)
for pts, w, col, a in (([(4, 196), (30, 206), (62, 200), (96, 210), (150, 206)], 5, "#fff8e4", .8), ([(150, 232), (120, 240), (84, 232), (40, 244)], 4, "#fff4d2", .75), ([(140, 218), (156, 222), (172, 214), (190, 222)], 4.4, "#e7b765", .75), ([(30, 128), (20, 142), (8, 146), (-4, 138)], 4, "#f4dca8", .7),
                       ([(112, 150), (130, 158), (138, 172), (134, 190)], 2.4, "#1b100c", .75), ([(60, 214), (66, 232), (58, 252), (64, 268)], 2.6, "#231310", .65), ([(100, 220), (108, 240), (102, 258)], 3, "#a93b30", .7), ([(20, 244), (40, 250), (60, 246)], 2.4, "#6f7f88", .8), ([(110, 128), (122, 118), (120, 104)], 2.2, "#fdf0cd", .7), ([(56, 66), (44, 72), (40, 92)], 3, "#f0cd86", .7)): dash(pts, w, col, a)
def drops(d):
    for i in range(70):
        x, y = rng.normal(80, 46), rng.normal(222, 26); r = rng.uniform(.3, 1.2)*SS; d.ellipse([x*SS-r, y*SS-r, x*SS+r, y*SS+r], fill=255)
c.fill(c._draw(drops), "#fff6da", .8)
# isik seritleri (on): figurun ustunden de gecer
for q in ((230, 243, .62, .30), (254, 259, .62, .34), (206, 210, .62, .26), (160, 172, .62, .20), (290, 306, .62, .22)): beam(*q)
c.mul(np.clip((c.Y-262)/50, 0, 1), .45)

# ---- on planda burusuk kagit ----
pp = c.poly([(156, 243), (166, 238), (178, 239), (190, 234), (193, 246), (191, 258), (195, 270), (182, 274), (170, 272.4), (159, 278), (157, 266), (152, 255)])
c.mul(c.blur(c.shift(pp, -5, 5), 2.2), .22); c.mul(c.blur(c.shift(pp, -1.4, 1.4), .7), .4)
pt = rng.uniform((144, 228), (194, 280), (26, 2)); hz = rng.uniform(0, 7, 26); d = np.stack([np.hypot(c.X-a, c.Y-b) for a, b in pt]); o = np.argsort(d, 0)[:2]; d1, d2 = np.take_along_axis(d, o, 0); z = (hz[o[0]]*(1/(d1+1.5))+hz[o[1]]*(1/(d2+1.5)))/(1/(d1+1.5)+1/(d2+1.5)); z = c.blur(z, .5)
v = np.clip(c.light(z, L)*.95+.02, 0, 1); c.fill(pp, c.ramp(v, [(0, "#8b7a68"), (.4, "#c9bba4"), (.7, "#f2ead8"), (1, "#ffffff")]))
c.fill(c.stroke([(156, 243), (166, 238), (178, 239), (190, 234)], .5, False), "#ffffff", .8)
c.save("velazquez")
