"""Mountain Lake (1938) uzerine: balik gibi duran gol, ciplak daglar, koltuk degneginde kordonu kesik ahize."""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 226, seed=23); L = np.array([-.62, -.50, .60]); L /= np.linalg.norm(L)
S0 = 112  # uzak kiyi
Q = lambda p: [(x+4, 150+(y-152)*1.28+(x-170)*.10)+tuple(w) for x, y, *w in p]  # yuksekten bakis, bas bize donuk

# ---- gok: ustte kursuni mavi, daglarin arkasinda soluk sari ----
wave = (c.noise(9, 50)-.5)*20
c.fill(np.ones_like(c.X), c.ramp((c.Y+wave)/S0, [(0, "#3b4a58"), (.25, "#5f7078"), (.5, "#94998c"), (.72, "#cdbf95"), (1, "#ecd9a2")]))
cl = c.noise(5, 34); c.fill(np.clip((cl-.54)*3.2, 0, 1)*np.clip(1.15-c.Y/95, 0, 1), "#2f3a47", .5)

# ---- daglar: tepeden asagi inen yumusak sirtlar ----
def mountain(ridge, base, peak, stops, seed, haze, hz="#c9b98f", amp=1.):
    m = c.poly(list(curve(ridge))+[(ridge[-1][0], base), (ridge[0][0], base)])
    px, py = peak; r = np.random.default_rng(seed); w1 = (c.noise(12, 12)-.5); w2 = c.noise(3, 2)-.5; w3 = c.noise(14, 9)*17+c.noise(5, 3)*4+c.noise(1.6, 1)*.6
    u = np.arctan2(c.X-px, c.Y-py+16)+w1*.20+w2*.10
    z = np.zeros_like(u); xs = np.linspace(-2.2, 2.2, 3000); dist = np.hypot(c.X-px, c.Y-py+16)
    for f, a in ((.10, 1.), (.042, .42), (.017, .13)):
        n = gaussian_filter1d(r.random(3000), f/4.4*3000); n = (n-n.mean())/n.std()
        z += -np.abs(np.interp(u, xs, n))*a*dist*f*1.5*amp
    v = np.clip(c.light(c.blur(z, .7)*.62+w3+w2*.5, L)*.80+.16, 0, 1)
    col = c.ramp(v, stops); h = np.clip(haze+.45*np.clip((c.Y-base+26)/26, 0, 1)*(haze > .1), 0, .9)[..., None]
    c.fill(m, col*(1-h)+rgb(hz)*h)
FAR = [(0, "#4d5560"), (.5, "#8d8a80"), (1, "#d5c49b")]
MID = [(0, "#2b2523"), (.35, "#5f4c3b"), (.62, "#a08258"), (.85, "#d8bd87"), (1, "#f4e2b2")]
mountain([(70, 100), (98, 88), (116, 74), (131, 66), (145, 71), (160, 82), (178, 78), (194, 84), (226, 100)], S0, (131, 64), FAR, 3, .50)
mountain([(-4, 50), (8, 45), (22, 51), (38, 66), (56, 76), (74, 87), (94, 96), (112, 105), (132, 112)], S0+2, (10, 43), MID, 8, .12)
mountain([(144, 112), (160, 102), (173, 89), (188, 80), (201, 60), (215, 43), (227, 34), (239, 37), (251, 48), (265, 52), (279, 65), (292, 71)], S0+2, (229, 32), MID, 15, .08)
sky = c.px.copy()

# ---- masa gibi kiyi ----
top = c.poly([(0, S0), (288, S0), (292, 176), (262, 208), (0, 197)])
c.fill((c.Y >= S0).astype(float), "#1a1413")
g = 1+((c.noise(.8, 9)-.5)*.20+(c.noise(5, 26)-.5)*.30)[..., None]
c.fill(top, np.clip(c.ramp((c.Y-S0)/92, [(0, "#b9a67c"), (.12, "#a48a60"), (.45, "#8d7251"), (.8, "#997a54"), (1, "#ad8e62")])*g, 0, 1))
c.fill(top*np.clip((c.X-150)/170, 0, 1), "#3a2a22", .40)

for x0, x1, k in ((-20, 128, .5), (150, 310, .75)):  # dag eteginin golgesi
    c.fill(c.blur(c.ellipse((x0+x1)/2, S0+1, (x1-x0)/2, 4.5), 1.4)*c.blur(top, .3), "#5e4a35", k)
# ---- gol = balik: bas sagda, kuyruk solda sivri kaya ----
fish = Q([(84, 151), (95, 147.6), (104, 143), (117, 139.5), (123, 135), (140, 131.6), (158, 129), (170, 129.4), (180, 127.8), (204, 131), (221, 134.4), (228, 138), (243, 142.6), (251, 148), (258, 151.4), (251, 154), (247, 155.6), (251, 158), (254, 160), (244, 164.6), (229, 167.4), (218, 172), (199, 174), (180, 176.6), (160, 174.6), (148, 175), (133, 169), (118, 166.4), (106, 160), (95, 157)])
f = c.poly(fish, True); rim = c.poly([(x+(x-170)*.028, y+(y-150)*.06+.5) for x, y in fish], True)
c.fill(c.blur(rim, 1.1)*top, "#4c3828", .75)
yt = np.where(f > .5, c.Y, 999).min(0); yb = np.where(f > .5, c.Y, -999).max(0); t = np.clip((c.Y-yt)/np.maximum(yb-yt, 1), 0, 1)
rip = c.noise(.55, 9)-.5; t2 = t+rip*.10
c.fill(f, c.ramp(t2, [(0, "#596062"), (.2, "#77807e"), (.42, "#aab2a4"), (.62, "#e4e0c4"), (.8, "#cfcfb8"), (.93, "#98a097"), (1, "#626860")]))
# daglarin ve gogun yansimasi: baligin koyu sirti
ys = np.clip((S0-(c.Y-yt)*2.5+rip*9)*SS, 0, c.H-1).astype(int); refl = sky[ys, np.clip((c.X*SS+rip*8).astype(int), 0, c.W-1)]
refl = np.stack([c.blur(refl[..., k], .45) for k in range(3)], -1)
c.fill(f*np.clip(1.5-t2*1.7, 0, .86), refl*.82*np.array([.82, .84, .80])+refl.mean(-1, keepdims=True)*.02); c.fill(f*np.clip((rip-.12)*5, 0, 1)*np.clip(t*2, 0, 1), "#fbf4d8", .45); c.fill(f*np.clip((-rip-.14)*5, 0, 1), "#46555c", .35)
# dalgaciklar pul olur
def scales(d):
    for j in range(-9, 10):
        for i in range(26):
            x = 104+i*5.6+(j%2)*2.8; y = 153+j*3.3+(x-170)*.10
            if x < 216: d.arc([(x-3)*SS, (y-1.9)*SS, (x+3)*SS, (y+1.9)*SS], -80, 80, fill=255, width=3)
sc = c._draw(scales)*c.blur(f, 1.6)**4*np.clip((218-c.X)/16, 0, 1)*np.clip((c.X-108)/30, 0, 1)*np.clip((c.noise(6, 14)-.28)*3, 0, 1)
c.fill(sc, "#48555a", .40); c.fill(c.shift(sc, -.8, -.3), "#fbf6de", .22)
# solungac kivrimi ve goz tasi
gl = c.stroke(Q([(213, 137, .3), (219, 145, 1), (220, 155, 1.2), (215, 165, .3)])); c.fill(c.blur(gl, .35)*f, "#3d484c", .6); c.fill(c.shift(gl, 1.4, 0)*f, "#fdf8e2", .45)
ex, ey = Q([(236, 147.5)])[0]
for r, a in ((6, .30), (4.4, .45)): c.fill((c.ellipse(ex, ey, r, r*.7)-c.ellipse(ex, ey, r-.8, r*.7-.7)).clip(0, 1)*f, "#f6f1da", a)
c.solid(c.ellipse(ex, ey-.5, 2.9, 2.3), [(0, "#0c0a0a"), (.7, "#2e2622"), (1, "#a8946e")], L, 2)
c.fill(np.clip(c.shift(rim, 0, 1)-rim, 0, 1), "#dcc08a", .5)
# kuyruk: sivri kaya
tail = c.poly([(x+5, y-9) for x, y in [(99, 152), (88, 147), (80, 141.5), (73, 133), (69, 137), (62, 130), (63.5, 140), (58, 142), (66, 150), (62, 153), (67, 158), (57, 166), (65, 167), (63, 176), (73, 170), (78, 172), (84, 162), (92, 157)]])
c.mul(c.blur(c.shift(tail, 5, 2.5), 1.2)*.9, .3)
b = np.sin(np.arctan2(c.Y-143, 105-c.X)*26+c.noise(4)*3)*np.hypot(c.X-105, c.Y-143)*.030
c.solid(tail, [(0, "#1f1a1a"), (.4, "#4d443c"), (.72, "#8d7c62"), (1, "#dcc899")], L, 4, bump=b+c.noise(1.4)*1.2)

# ---- masanin on yuzu ----
fr = c.poly([(0, 197), (262, 208), (262, 230), (0, 230)]); sd = c.poly([(262, 208), (292, 176), (292, 214), (262, 230)])
gg = 1+((c.noise(1.1, 8)-.5)*.5)[..., None]
c.fill(fr, np.clip(c.ramp((c.Y-197-c.X*.042)/28, [(0, "#5b412c"), (.35, "#3c2b20"), (1, "#1b1412")])*gg, 0, 1)); c.fill(sd, np.clip(rgb("#211917")*gg, 0, 1))
c.fill(c.stroke([(0, 197.3), (262, 208.3)], 1, False), "#e9cb93", .8); c.fill(c.stroke([(262, 208), (290, 178)], .8, False), "#9a7a50", .7)

# ---- koltuk degnegi ----
WOOD = [(0, "#2c190e"), (.4, "#77502c"), (.7, "#c09052"), (1, "#f7dca0")]
bx, by, kx, ky = 43, 191, 53, 50
c.fill(c.blur(c.stroke([(bx, by, 3), (bx+34, by+3.4, 3.4), (bx+62, by+6, 4)], smooth=False), .8)*np.clip(1.15-(c.X-bx)/66, 0, 1)*top, "#1d120d", .7)
P = lambda a: (bx+(kx-bx)*a, by+(ky-by)*a); jx, jy = P(.80)
stem = c.stroke([(*P(0), 3), (*P(.4), 4.2), (*P(.78), 5), (*P(.83), 5.4)], smooth=False)
fork = np.maximum(c.stroke([(jx, jy, 5), (jx-4, jy-13, 4), (jx-14, jy-24, 3.6), (jx-17, jy-33, 4)]), c.stroke([(jx, jy, 5), (jx+5, jy-13, 4), (jx+16, jy-23, 3.6), (jx+19, jy-31, 4)]))
c.solid(np.maximum(stem, fork), WOOD, L, 2.6, bump=c.noise(5, .5)*.5)
c.solid(c.ellipse(jx, jy, 3.9, 1.8, 3), [(0, "#3a2a1c"), (.6, "#a98d60"), (1, "#fff0c0")], L, 1.4)

# ---- ahize ----
BLK = [(0, "#050506"), (.45, "#0f1013"), (.72, "#23272c"), (.90, "#697277"), (1, "#f4f1e0")]
def cord(pts):
    p = curve(pts, False, 40); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = np.linspace(0, d[-1], 500); x, y = [np.interp(q, d, p[:, i]) for i in (0, 1)]
    c.solid(c.stroke(np.c_[x, y], 2.3, False), BLK, L, 1.2, bump=np.sin((c.X*.8+c.Y)*2.6)*.16); return x[-1], y[-1]
x, y = cord([(89, 62), (95, 74), (91, 85), (94, 96), (103, 99), (109, 92), (103, 84), (96, 89), (97, 101), (102, 111)])
for dx, dy in ((-1.2, 5.6), (1.6, 4.6), (4.4, 3.4)): c.fill(c.stroke([(x, y), (x+dx*.4, y+dy*.5), (x+dx, y+dy)], .85), "#8f4a1c")
bar = c.stroke([(23, 45, 9), (33, 42, 8.6), (52, 40.6, 10), (72, 43, 8.8), (86, 48, 9)])
def cup(cx, cy, a, s):
    r = np.radians(a); T = lambda q: [(cx+u*s*np.cos(r)-v*s*np.sin(r), cy+u*s*np.sin(r)+v*s*np.cos(r))+tuple(w) for u, v, *w in q]
    return c.poly(T([(-5, -6), (5, -6), (7, 1), (11, 8), (11, 11), (-11, 11), (-11, 8), (-7, 1)]), True), T
m1, T1 = cup(21, 49.5, 10, 1.1); m2, T2 = cup(91, 54, -3, 1.18)
c.mul(c.blur(c.shift(bar, 1, 5), 1)*np.maximum(stem, fork), .35)
c.solid(np.maximum.reduce([bar, m1, m2]), BLK, L, 5)
for T in (T1, T2):
    c.fill(c.stroke(T([(-11, 7.4), (0, 9), (11, 7.4)]), .8), "#4d555a", .8); c.fill(c.stroke(T([(-8, 5.2), (-5, 0)]), 1.1), "#e9e4cd", .55)
c.fill(c.blur(c.stroke([(29, 40, .5), (52, 37.4, 1.6), (76, 41, .5)]), .25), "#f8f2da", .8)
c.mul(np.clip((c.Y-208)/40, 0, 1), .5)
c.save("lake")
