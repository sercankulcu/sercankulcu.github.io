"""A Couple with Their Heads Full of Clouds (1936) uzerine: biri basini one egmis kadin, biri dik duran erkek biciminde iki yaldizli cerceve; icinde tek ufuk, bulutlar, kum ova, ortulu masalar."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
from kit import Canvas, SS, curve
c = Canvas(288, 216, seed=9); L = np.array([-.5, -.62, .60]); B = c.bump; HZ = 128
def many(ps): return np.clip(sum(ps), 0, 1)
# ---- koyu, sakin duvar ----
c.px[:] = c.ramp(np.clip(np.hypot((c.X-120)/230, (c.Y-60)/190), 0, 1), [(0, "#4c5a55"), (.5, "#35413f"), (1, "#1b2424")]); c.px *= (1+(c.noise(1)-.5)*.10+(c.noise(12)-.5)*.16)[..., None]
# ---- iki siluet: kadin one egik, erkek dik ----
wom = c.poly(list(curve([(10, 208), (11, 176), (13, 150), (17, 130), (24, 119), (35, 110), (45, 99), (53, 87), (60, 77), (66.4, 69), (68, 61), (64.6, 53), (64.6, 42), (70, 30), (81, 21.6), (95, 18.6), (109, 21.6), (122, 30), (132, 42), (138, 55), (139.4, 67), (135, 76), (126, 80), (116, 79), (107, 79), (99, 82.6), (95, 89), (97, 98), (108, 104), (117, 112), (122, 126), (125, 150), (127, 178), (128, 208)])))
man = c.poly(list(curve([(146, 208), (147, 180), (149, 156), (153, 136), (161, 122), (174, 114), (188, 108), (195, 100), (197, 90), (195, 82), (188, 74), (184, 64), (184, 54), (180, 50), (179, 40), (183, 35), (185, 24), (193, 13), (205, 8), (216, 7.4), (227, 10), (236, 18), (241, 30), (243, 36), (246, 41), (244, 51), (240, 55), (239, 65), (234, 75), (227, 82), (225, 90), (227, 100), (235, 108), (250, 114), (263, 121), (271, 134), (275, 154), (277, 180), (278, 208)])))
FW = 7.6
def deep(m): return distance_transform_edt(m > .5)/SS
dW, dM = deep(wom), deep(man)
for m in (wom, man): c.mul(c.blur(c.shift(m, 5, 5), 3.4)*.85, .22); c.mul(c.blur(c.shift(m, 1.4, 1.8), 1)*.7, .3)
inW, inM = (np.clip((d-FW)*SS+.5, 0, 1) for d in (dW, dM)); inn = np.maximum(inW, inM)
# ---- icerdeki manzara: ikisinde de ayni gok ve ayni ufuk ----
sky = c.ramp(c.Y/HZ, [(0, "#123a80"), (.25, "#3474b4"), (.5, "#8cb8c8"), (.72, "#dbe2c8"), (1, "#f8edc6")]); c.fill(inn*(c.Y < HZ), sky)
u, v = c.X*.9+c.Y*.5, c.Y-c.X*.38
w = c.noise(9)*9
def puffs(cx, cy, rx, ry, seed, n=30, ang=0):
    """yumrulardan yigilan kume bulutu; yukseklik alani dondurur"""
    r = np.random.default_rng(seed); z = np.zeros_like(c.X); a = np.radians(ang)
    for _ in range(n):
        t, k = r.uniform(-1, 1), r.uniform(-1, .6); s = r.uniform(.24, .5)*(1.1-abs(t)*.6); px, py = t*rx, k*ry*(1-abs(t)*.6)
        x, y = cx+px*np.cos(a)-py*np.sin(a), cy+px*np.sin(a)+py*np.cos(a); z = np.maximum(z, s*ry*2*np.sqrt(np.clip(1-((c.X-x)/(s*rx*.75+2))**2-((c.Y-y)/(s*ry*1.5))**2, 0, 1)))
    return z
def cloud(cx, cy, rx, ry, seed, n=30, ang=0, a=1.):
    z = puffs(cx, cy, rx, ry, seed, n, ang); z = gaussian_filter(z*(1+(c.noise(1.8)-.5)*.34), SS*.9); m = np.clip(z/(ry*.28), 0, 1)**.8*inn
    t = np.clip(c.light(z*.9, L)*.62+.36-(c.Y-cy)/(ry*5), 0, 1); c.fill(m*a, c.ramp(t, [(0, "#5c6a78"), (.35, "#98a4a4"), (.6, "#d4d4c2"), (.82, "#f6f0da"), (1, "#fffef6")]))
cloud(82, 46, 18, 8, 3, 34, -22); cloud(114, 50, 19, 9, 5, 36, 20); cloud(94, 62, 22, 6.4, 8, 26, 6, .9); cloud(78, 78, 13, 4.4, 12, 20, -6, .75)
cloud(201, 36, 21, 10, 21, 34, -22); cloud(226, 50, 18, 10, 23, 32, 14); cloud(208, 62, 23, 9, 25, 32, -8, .95); cloud(212, 82, 14, 4.4, 28, 20, 4, .7)
pl = inn*(c.Y >= HZ); c.fill(pl, c.ramp((c.Y-HZ)/80, [(0, "#f2e2b0"), (.25, "#e2cb8c"), (.5, "#b49c5c"), (.8, "#6e5e34"), (1, "#4e4226")])); c.px *= 1+((c.noise(.6, 7)-.5)*.14*pl)[..., None]
c.fill(inn*np.exp(-((c.Y-HZ)/1.2)**2), "#e8d8aa", .5)
# ufukta alcak tepeler ve kucuk bir kasaba
def far(d):
    d.polygon([(x*SS, y*SS) for x, y in curve([(150, 129), (160, 127), (172, 126), (184, 123.8), (198, 124.4), (208, 126.6), (222, 128), (224, 129.4), (150, 130)])], fill=255); d.polygon([(x*SS, y*SS) for x, y in curve([(18, 129), (30, 127.4), (42, 126.6), (52, 127.8), (62, 129), (40, 130)])], fill=255)
c.fill(c._draw(far)*inn, "#a08c62", .9)
for x, y, a, b in ((184, 121.4, 4, 4.4), (189, 118.6, 2.8, 7), (192.4, 122, 5, 4), (198.4, 122.6, 3.6, 3.4)):
    c.fill(c.poly([(x, y), (x+a, y), (x+a, y+b), (x, y+b)])*inn, "#cdae76"); c.fill(c.poly([(x+a*.6, y), (x+a, y), (x+a, y+b), (x+a*.6, y+b)])*inn, "#7a6440")
# ---- ovadaki minik kisiler ----
def spot(x, y, l): c.fill(c.blur(c.poly([(x-.8, y-.5), (x+.8, y+.5), (x+l, y+l*.22), (x+l*.8, y+l*.26)]), .3)*inn, "#5c4826", .7)
spot(202, 143, 7); c.solid(many([c.ellipse(202, 132.8, 2, 2.8), c.stroke([(202, 135), (202, 143)], 1.4, False)]), [(0, "#6a6458"), (.6, "#cfcab8"), (1, "#ffffff")], L, 1)   # kasik kadin
spot(231, 145, 7); c.solid(c.poly([(229.9, 137.4), (232.1, 137.4), (232.8, 140.4), (234.4, 145.4), (227.6, 145.4), (229.2, 140.4)], True), [(0, "#7c7468"), (.5, "#dcd4c0"), (1, "#ffffff")], L, 1.6); c.fill(c.ellipse(231, 135.8, 1.4, 1.6), "#b07a50"); c.fill(c.ellipse(231, 134.7, 1.8, 1.0), "#fbf6e8")   # bakici
spot(60, 143, 6); c.solid(c.poly([(58.8, 137.2), (61.2, 137.2), (61.8, 140), (61.4, 143.2), (58.6, 143.2), (58.2, 140)], True), [(0, "#0e0c10"), (.6, "#2c2630"), (1, "#7c7078")], L, 1); c.fill(c.ellipse(60, 135.8, 1.1, 1.4), "#c89468")   # kucuk Lenin
# ---- masalar ----
CL = [(0, "#3c342a"), (.3, "#847866"), (.55, "#c4b8a0"), (.8, "#ece3cc"), (1, "#fffdf2")]
def table(x0, x1, yb, yf, d0, d1, inm, folds, seed):
    """d: arka kenarin yanlardan daralmasi; folds: (x ust, x alt, genislik, yukseklik)"""
    y2 = 206; r = np.random.default_rng(seed); k = c.Y-yf
    al = c.poly([(x0+d0, yb), (x1-d1, yb), (x1, yf), (x1+1.6, y2), (x0-2, y2), (x0, yf)])*inm; top = c.poly([(x0+d0, yb), (x1-d1, yb), (x1, yf), (x0, yf)])*inm
    c.mul(c.blur(c.shift(al, 7, 1), 2.4)*inm*(1-al)*.8, .25); z = np.zeros_like(c.X); f = np.clip(k/24, 0, 1)
    for a, b, wd, h in folds: xx = a+(b-a)*np.clip(k/32, 0, 1)**.8+np.sin(k*.13+a)*1.1; z += h*.82*np.exp(-np.abs((c.X-xx)/(wd*(.9+.7*f)))**1.6)*np.clip(k/9+.12, 0, 1)*(.75+.25*np.sin(k*.12+b))
    z += (c.noise(7, 5)-.5)*7*f+1.5*np.exp(-((k-9-6*np.sin(c.X*.075+seed))/3.4)**2); t = c.light(gaussian_filter(z, SS*.6), [-.55, -.35, .7])*.80+.14; c.fill(al, c.ramp(np.clip(t, 0, 1), CL)); c.mul(al*np.clip((k-8)/40, 0, 1), .62)
    zt = c.noise(2.4, 7)*3+sum(-.8*np.exp(-((c.X-x-(c.Y-yb)*q)/1)**2) for x, q in ((x0+(x1-x0)*.36, -.5), (x0+(x1-x0)*.68, .4))); c.fill(top, c.ramp(np.clip(c.light(zt, L)*.7+.36, 0, 1), CL)); c.fill(top, "#fff8e2", .30)
    c.fill(c.blur(c.stroke([(x0, yf), (x1, yf)], 1.1, False), .3)*inm, "#fffdf0", .7)
    return al
table(32, 116, 166, 175, 9, 7, inW, [(36, 33, 3.4, 4.4), (45, 43, 4, 3.4), (56, 50, 2.6, 5), (66, 72, 5, 5.4), (76, 86, 2.6, 4.6), (88, 92, 3.4, 4), (100, 101, 3, 4.6), (111, 113, 3, 4)], 3)
table(162, 262, 164, 174, 8, 11, inM, [(166, 163, 3, 4), (175, 171, 3.6, 4.4), (187, 190, 5, 3.4), (201, 196, 2.6, 5), (212, 216, 4.4, 4.4), (226, 222, 3, 4.8), (238, 243, 4.4, 4), (250, 249, 2.8, 4.8), (259, 262, 3, 4)], 5)
def drop(m, l=6): c.mul(c.blur(c.shift(m, l*.5, 1.2)*(1-m), .8)*.6, .2)
# onun masasinda: ayakli bardakta sutlu kahve ve kasik, koyu kutle agirlik
gx = 184; g = c.poly([(gx-6.2, 146), (gx+6.2, 146), (gx+5.4, 155), (gx+2, 159.6), (gx-2, 159.6), (gx-5.4, 155)]); ft = c.ellipse(gx, 169, 5.4, 1.7); stm = c.stroke([(gx, 159), (gx, 163), (gx, 168.4)], 2, False); ft = np.maximum(ft, c.ellipse(gx, 162.6, 1.9, 1.2))
c.fill(c.blur(c.poly([(gx, 168.4), (gx+5, 169.6), (gx+20, 173), (gx+16, 174), (gx, 170.6)]), .6)*inM, "#4c3c28", .6)
c.solid(np.maximum(ft, stm), [(0, "#4a4236"), (.6, "#a89c80"), (1, "#fffbea")], L, 1.2); c.fill(g, c.ramp((c.X-gx+6.2)/12.4, [(0, "#ece2c6"), (.14, "#b88f5e"), (.45, "#a4774a"), (.85, "#6c4826"), (1, "#d0bc94")])); c.fill(g*(c.Y < 149.4), "#cfcdb0", .8); c.fill(c.ellipse(gx, 149.6, 5.9, 1.2), "#dcb888")
c.solid(c.stroke([(gx+3, 150, 1), (gx-7, 138, 1)]), [(0, "#4c463c"), (.6, "#b0a68e"), (1, "#fffdf0")], L, .6); c.fill(c.stroke([(gx-4, 150.4), (gx-3.4, 155.6)], 1, False), "#fff8e4", .85); c.fill(c.stroke([(gx-6.2, 146), (gx+6.2, 146)], .7, False), "#fffbea")
bx = 220; A = c.poly([(bx-7, 162.6), (bx+6, 162.6), (bx+8, 171), (bx-9, 171)]); c.fill(c.blur(c.poly([(bx, 170), (bx+8, 166), (bx+19, 170), (bx+17, 173), (bx-6, 172)]), .7)*inM, "#4c3c28", .75)
c.solid(A, [(0, "#0a0808"), (.5, "#241a18"), (1, "#70584a")], L, 1.6, bump=c.noise(1)*.5); c.fill(c.poly([(bx-7, 162.6), (bx-4, 160), (bx+8, 160), (bx+6, 162.6)]), "#6a4438"); c.fill(c.poly([(bx+6, 162.6), (bx+8, 160), (bx+10.4, 168.6), (bx+8, 171)]), "#120c0a"); c.fill(c.stroke([(bx-7, 162.7), (bx+6, 162.7)], .7, False), "#c09a80", .8); c.fill(c.stroke([(bx-6.4, 164.6), (bx-7.6, 169.4)], .6, False), "#8c7464", .7)
# kadinin masasinda: kara uzum
r = np.random.default_rng(6); ps = [(66+i*2.9+r.normal(0, .5), 168.6-j*2.3-(1.4-abs(i-3)*.3)*(j > 0)+r.normal(0, .3)) for j in range(3) for i in range(j, 8-j)]
c.fill(c.blur(c.poly([(66, 169), (88, 169), (99, 172), (90, 174), (70, 172.6)]), .9)*inW, "#4c3c28", .7); z = np.zeros_like(c.X); li = np.zeros_like(c.X)
for x, y in ps: q = 1-((c.X-x)/1.95)**2-((c.Y-y)/1.95)**2; z = np.maximum(z, np.clip(q, 0, 1)); li = np.maximum(li, np.exp(-((c.X-x+.6)/.55)**2-((c.Y-y+.7)/.55)**2))
c.fill(many([c.ellipse(x, y, 2, 2) for x, y in ps]), "#0a080e"); c.fill(np.clip(z*1.5, 0, 1), c.ramp(z, [(0, "#0e0a14"), (.6, "#282238"), (1, "#4a4260")])); c.fill(li, "#d4d0e4", .85); c.fill(c.stroke([(87, 167), (91, 164, ), (94, 164.6)], .9), "#5a4020")
# cercevenin iceriye dusen golgesi
for m in (inW, inM): e = 1-m; c.mul(c.blur(c.shift(e, 2, 2.4), 1.2)*m*.8, .28)
# ---- yaldizli, basamakli cerceve ----
GD = [(0, "#1c0e06"), (.3, "#5c3612"), (.55, "#a06e28"), (.78, "#d8ac58"), (.92, "#f6dc9a"), (1, "#fff8dc")]
def frame(m, d, inm):
    prof = lambda q: np.interp(q, [0, .5, 1.3, 2.2, 2.9, 3.6, 4.6, 5.3, 6.0, 6.5, 7.1, FW], [0, 1.7, 2.5, 2.2, 1.2, 2.3, 2.7, 1.9, .7, 1.3, 1.1, 0])
    z = gaussian_filter(prof(d), SS*.28)*1.0; wear = c.noise(1.1)-.5; t = np.clip(c.light(z, L)*.60+.30+wear*.14, 0, 1); f = m*(1-inm); c.fill(f, c.ramp(t, GD))
    for q, s in ((2.9, .35), (6.1, .3)): c.fill(f*np.exp(-((d-q)/s)**2), "#2a1408", .55)
    c.fill(f*np.clip((c.noise(2.4, 3)-.64)*8, 0, 1), "#6a2c14", .45)
frame(wom, dW, inW); frame(man, dM, inM)
for m, x0, x1 in ((wom, 10, 128), (man, 146, 278)):   # alt kenarin kose birlesimleri
    for x, s in ((x0, 1), (x1, -1)): c.fill(c.stroke([(x+.6*s, 207.4), (x+FW*s, 207.6-FW)], .5, False)*m, "#2a1408", .6)
c.save("clouds")
