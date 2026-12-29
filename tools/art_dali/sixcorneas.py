"""Dali from the Back Painting Gala from the Back (1972-73) uzerine: arkadan ressam, arkadan Gala, ikisinin yuzu aynada."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(270, 228, seed=14); L = np.array([-.60, -.56, .58]); L /= np.linalg.norm(L)
SKIN = [(0, "#3e2219"), (.3, "#865440"), (.55, "#c08d6c"), (.78, "#e6c09a"), (1, "#fff0d6")]
HAIR = [(0, "#0c0808"), (.4, "#2a1b16"), (.7, "#5a4030"), (1, "#b79a7a")]
WOOD = [(0, "#1c0e08"), (.4, "#55321c"), (.7, "#96643a"), (1, "#e6bd82")]
GILT = [(0, "#2a1808"), (.4, "#77521f"), (.72, "#c39a4c"), (1, "#fff0b8")]
JACK = [(0, "#0c1016"), (.35, "#252f3c"), (.62, "#4a5a68"), (.85, "#8a9a9e"), (1, "#d5dcd2")]
BLUE = [(0, "#1a2a44"), (.32, "#466a90"), (.58, "#86aac2"), (.8, "#c4d9de"), (1, "#fbfaf0")]
# ---- duvar ve zemin ----
w = 1-np.hypot((c.X-60)/230, (c.Y-40)/210); c.fill(np.ones_like(c.X), c.ramp(np.clip(w+(c.noise(10)-.5)*.12, 0, 1), [(0, "#4c4137"), (.4, "#7f7263"), (.75, "#b3a68f"), (1, "#d6cbb2")]))
F = 184; fl = (c.Y > F).astype(float); c.fill(fl, c.ramp((c.Y-F)/44, [(0, "#7e583a"), (1, "#4a2d1c")]))
vx, vy = 110, 96                          # taban karolari
u = (c.X-vx)/(c.Y-vy+.01)*3.4; v = 330/(c.Y-vy+.01); ln = np.maximum(np.clip(1-abs(u-np.round(u))/.035, 0, 1), np.clip(1-abs(v-np.round(v))/.05, 0, 1)); c.fill(ln*fl, "#2c190f", .6)
ck = (np.floor(u+.5)+np.floor(v+.5)) % 2; c.fill(ck*fl, "#c08a58", .20); c.fill(((c.Y > F-6) & (c.Y < F)).astype(float), "#5c4a3a"); c.fill(((c.Y > F-6.6) & (c.Y < F-5.8)).astype(float), "#d8c8a8", .6)

def face(x, y, k, hair, brow="#2a1a14", man=False):
    P = lambda p: [(x+a*k, y+b*k)+tuple(q*k for q in r) for a, b, *r in p]
    c.solid(c.poly(P(hair), True), HAIR, L, 4*k, bump=c.noise(1.3*k, .45*k)*2*k)
    c.solid(c.stroke(P([(0, 8, 8.5), (0, 19, 9.5)])), SKIN, L, 4*k); c.mul(np.clip(c.bump(x, y+14.5*k, 7*k, 3.6*k, 1), 0, 1), .5)
    m = c.poly(P([(-9, -6), (-9.4, 1), (-8, 7), (-4.6, 12.4), (0, 14), (4.6, 12.4), (8, 7), (9.4, 1), (9, -6), (5.6, -12), (0, -13.4), (-5.6, -12)]), True)
    b = c.bump(x, y+1.5*k, 1.5*k, 5*k, 2.2*k)+c.bump(x, y+4.6*k, 2.2*k, 1.6*k, 1*k)+c.bump(x-5*k, y+4*k, 3*k, 2.6*k, 1.1*k)+c.bump(x+5*k, y+4*k, 3*k, 2.6*k, 1.1*k)-c.bump(x-4.3*k, y-1.8*k, 3*k, 1.9*k, 1.5*k)-c.bump(x+4.3*k, y-1.8*k, 3*k, 1.9*k, 1.5*k)+c.bump(x, y+11.4*k, 2.6*k, 1.8*k, .7*k)
    c.solid(m, SKIN, L, 7*k, bump=b)
    for s in (-1, 1):
        ex, ey = x+s*4.3*k, y-1.6*k; c.fill(c.ellipse(ex, ey, 2.3*k, 1.35*k), "#e9dfcf"); c.fill(c.ellipse(ex+.1*k, ey, 1.15*k, 1.25*k), "#2a1710"); c.fill(c.ellipse(ex-.4*k, ey-.5*k, .42*k, .42*k), "#ffffff")
        c.fill(c.stroke(P([(s*1.8, -1.7, .5), (s*4.2, -3.1, .8), (s*6.8, -1.6, .5)])), "#24120d", .9); c.fill(c.stroke(P([(s*1.9, -4.4, .7), (s*4.6, -5.8, 1.2), (s*7.4, -4.4, .5)])), brow, .9)
    c.fill(c.stroke(P([(-1.6, 5.6, .6), (0, 6, .5), (1.6, 5.6, .6)])), "#5e3022", .8)
    c.fill(c.stroke(P([(-2.9, 8.8, .5), (0, 8.5, 1.5), (2.9, 8.8, .5)])), "#97443a" if not man else "#8a5040"); c.fill(c.stroke(P([(-2.8, 8.8), (0, 8.9), (2.8, 8.8)]), .4*k), "#4a1e1a")
    if man:                              # yukari kivrik biyik
        for s in (-1, 1): c.fill(c.stroke(P([(s*.3, 7, 1.5), (s*3.4, 7.3, 1.2), (s*6.6, 5.6, .8), (s*8.8, .8, .6), (s*8.6, -3.4, .4)])), "#140c0a")
# ---- ayna ----
M = [(20, 22), (128, 30), (128, 158), (20, 168)]
def quad(e): return c.poly([(M[0][0]-e, M[0][1]-e), (M[1][0]+e, M[1][1]-e), (M[2][0]+e, M[2][1]+e), (M[3][0]-e, M[3][1]+e)])
c.mul(c.blur(c.shift(quad(8), 6, 6), 4), .5)
c.solid(quad(8), GILT, L, 4.5, bump=c.noise(.9, .9)*1.4+np.sin((c.X+c.Y)*1.5)*.12); c.fill(quad(1.4), "#1e120a"); g = quad(0)
keep = c.px.copy()
c.fill(g, c.ramp((c.X-20)/108+(c.noise(12)-.5)*.3, [(0, "#8f8a7c"), (.5, "#6c675e"), (1, "#4a453f")]))
# aynadaki oda: arka duvar, pencere isigi, sovalenin arkasi
c.fill(c.poly([(88, 34), (122, 36), (122, 96), (88, 97)])*g, "#e9ecdf", .55); c.fill(c.poly([(90.5, 37), (104, 38), (104, 64), (90.5, 64)])*g, "#f7f8ec", .8); c.fill(c.poly([(106.5, 38), (119.5, 39), (119.5, 64), (106.5, 64)])*g, "#f7f8ec", .8); c.fill(c.poly([(90.5, 67), (104, 67), (104, 94), (90.5, 95)])*g, "#dfe9e4", .8); c.fill(c.poly([(106.5, 67), (119.5, 67), (119.5, 93), (106.5, 94)])*g, "#dfe9e4", .8)
c.fill(c.poly([(20, 146), (128, 140), (128, 158), (20, 168)]), "#5a3c28", .8)
cv = c.poly([(20, 52), (31, 54), (31, 134), (20, 137)]); c.fill(cv, "#b89a70"); c.fill(c.stroke([(31, 54), (31, 134)], 1.4, False), "#6e4a2a"); c.fill(c.stroke([(25, 40), (25, 160)], 2, False)*g, "#5e3c22")
# aynadaki Dali
d1 = c.poly([(30, 168), (32, 128), (38, 114), (50, 108), (62, 114), (69, 128), (72, 166)], True); c.mul(c.blur(d1, 2)*g, .6); c.solid(d1*g, JACK, L, 8, bump=c.noise(4, 1.6)*2); c.solid(c.poly([(46, 104), (55, 104), (53, 122), (50, 126), (47, 120)]), BLUE, L, 2)
face(50.5, 88, 1.0, [(-11, 9), (-12, -4), (-8.4, -14), (0, -17), (8.4, -14), (12, -4), (11, 9), (6, 14), (-6, 14)], man=True)
c.solid(c.stroke([(35, 128, 9), (30, 140, 7), (38, 128, 5)]), JACK, L, 3); c.solid(c.ellipse(39.5, 125, 3, 2.6), SKIN, L, 2); c.fill(c.stroke([(42, 126.5), (31, 116)], .8, False), "#d9b070")
# aynadaki Gala
d2 = c.poly([(74, 164), (75, 138), (80, 126), (93, 119), (107, 126), (113, 138), (116, 162)], True); c.mul(c.blur(d2, 2)*g, .6); c.solid(d2*g, BLUE, L, 9, bump=c.noise(5, 1.4)*2.4); c.solid(c.poly([(87, 116), (99, 116), (94, 134)]), SKIN, L, 3)
c.fill(c.stroke([(85.5, 117), (93.6, 136), (100.5, 117)], 1.8, False), "#eef2ea")
face(93, 97, 1.14, [(-11, 6), (-12.4, -5), (-9.4, -14), (0, -17.6), (9.4, -14), (12.4, -5), (11, 6), (6, 9), (-6, 9)])
c.solid(c.poly([(82, 79.5), (92, 82.5), (104, 79.5), (103, 74.5), (93, 78), (83, 74.5)]), [(0, "#050506"), (.7, "#262630"), (1, "#8a8a9a")], L, 2)
c.fill(g, "#a9b6b4", .11); c.fill(c.poly([(20, 60), (58, 25), (72, 26), (20, 84)])*g, "#ffffff", .10); c.fill(c.poly([(20, 92), (80, 27), (84, 27), (20, 99)])*g, "#ffffff", .08)
out = 1-np.clip(g, 0, 1); c.px = c.px*(1-out[..., None])+keep*out[..., None]
# ---- tuval ve sovale, sagda ----
c.solid(np.maximum(c.stroke([(262, 20), (262, 228)], 5, False), c.stroke([(240, 40), (232, 226)], 4, False)), WOOD, L, 2.4)
T = [(236, 54), (276, 42), (276, 172), (236, 162)]; q = c.poly(T); c.mul(c.blur(c.shift(q, -4, 4), 3), .55); c.fill(q, c.ramp((c.X-236)/36, [(0, "#cfc3a6"), (1, "#efe6cc")])); c.fill(c.poly([(233, 55.5), (236, 54), (236, 162), (233, 160.5)]), "#8c6c46")
c.px *= 1+((c.noise(3, 1)-.5)*.12*q)[..., None]
t1 = c.poly([(244, 150), (245, 122), (250, 108), (262, 100), (276, 104), (276, 160)], True)*q; c.solid(t1, BLUE, L, 7, bump=c.noise(4, 1)*3, alpha=.8); c.fill(c.poly([(253, 82), (257, 73), (266, 70), (276, 74), (276, 94), (264, 98), (256, 93)], True)*q, "#4a3024", .85); c.fill(c.stroke([(262, 94), (263, 104)], 6)*q, "#b98a6a", .85); c.fill(c.stroke([(254, 76, 2), (262, 80, 3), (274, 75, 3)])*q, "#17151a", .8)
c.solid(c.poly([(230, 163), (276, 174), (276, 180), (230, 168)]), WOOD, L, 2)
# ---- Gala, arkadan, tabureye oturmus ----
x = 146
c.mul(c.blur(c.ellipse(x+12, 206, 46, 8), 3), .45)
for a in (-15, 14): c.solid(c.stroke([(x+a, 176, 4), (x+a*1.25, 208, 3.2)], smooth=False), WOOD, L, 1.8)
sk = c.poly([(x-22, 158), (x-27, 172), (x-29, 190), (x-24, 199), (x-8, 200), (x+10, 202), (x+26, 198), (x+29, 186), (x+26, 170), (x+21, 157)], True)
fo = lambda ps, w, h: sum(c.blur(c.stroke(p, w), w*.45)*h for p in ps)
c.solid(sk, [(a, b) for a, b in BLUE], L, 9, bump=fo([[(x-16+i*7, 158), (x-21+i*9, 180), (x-22+i*9.6, 201)] for i in range(6)], 3.2, 3.6))
bk = c.poly([(x-6, 109), (x-21, 114), (x-27.5, 122), (x-28, 136), (x-23, 148), (x-20, 162), (x, 167), (x+20, 162), (x+22, 148), (x+27, 136), (x+27, 122), (x+20, 114), (x+6, 109)], True)
c.mul(c.blur(c.shift(bk, 3, 3), 2), .6)
for s in (-1, 1): c.solid(c.stroke([(x+s*22.5, 119, 11), (x+s*29, 137, 10.5), (x+s*24, 155, 8.5), (x+s*15, 163, 6)]), BLUE, L, 5, bump=fo([[(x+s*30, 130+i*7), (x+s*22, 127+i*8)] for i in range(4)], 2, 1.7))
c.solid(bk, BLUE, L, 13, bump=fo([[(x-15, 114), (x-10, 138), (x-13, 162)], [(x-5, 118), (x-2, 142), (x-4, 165)], [(x+7, 118), (x+6, 142), (x+7, 165)], [(x+17, 116), (x+13, 140), (x+16, 162)], [(x-19, 126), (x, 134), (x+19, 126)]], 3.4, 2.4))
c.fill(c.stroke([(x-20, 160.5, 2.4), (x, 165, 2.8), (x+20, 160.5, 2.4)]), "#35587c", .85)
c.solid(c.stroke([(x, 96, 11), (x, 108, 11.5), (x, 112, 13)]), SKIN, L, 5); c.solid(c.stroke([(x-10, 111.5, 3.6), (x, 114.6, 4), (x+10, 111.5, 3.6)]), [(0, "#6f8396"), (.6, "#e6eae4"), (1, "#ffffff")], L, 1.8)
hr = c.poly([(x-13.5, 90), (x-14.6, 80), (x-11, 69), (x, 64.4), (x+11, 69), (x+14.6, 80), (x+13.5, 90), (x+8, 98), (x, 100.6), (x-8, 98)], True); c.mul(c.blur(c.shift(hr, 1.5, 3), 1.4), .55)
c.solid(hr, HAIR, L, 10, bump=np.sin(np.arctan2(c.Y-79, c.X-x)*26+c.noise(3)*5)*.36+c.noise(1.6, .5)*1.5)
for s in (-1, 1): c.solid(c.ellipse(x+s*14.4, 88, 1.8, 3), SKIN, L, 1.6)
BW = [(0, "#040406"), (.55, "#17171f"), (.8, "#3f3f50"), (1, "#a6a6ba")]                                    # siyah kadife fiyonk
for s in (-1, 1): c.solid(c.poly([(x, 80), (x+s*7, 74.6), (x+s*15, 73), (x+s*16.4, 80), (x+s*14, 87), (x+s*6, 84.6)], True), BW, L, 3, bump=-c.bump(x+s*7, 80, 6, 1.2, 1.6)); c.solid(c.poly([(x, 82), (x+s*3, 83), (x+s*8, 95), (x+s*3.4, 96)]), BW, L, 1.6)
c.solid(c.ellipse(x, 80, 2.8, 3.8), BW, L, 2)
# ---- Dali, arkadan, on planda sandalyede ----
x = 206
c.mul(c.blur(c.poly([(160, 206), (246, 206), (270, 232), (150, 232)]), 4), .45)
b = c.poly([(x-9, 108), (x-26, 114), (x-37, 124), (x-41, 142), (x-37, 166), (x-34, 192), (x-36, 232), (x+36, 232), (x+34, 192), (x+36, 166), (x+38, 142), (x+34, 124), (x+25, 114), (x+9, 108)], True)
c.mul(c.blur(c.shift(b, -4, 3), 4), .55)
ar = c.stroke([(x+30, 126, 17), (x+42, 142, 15), (x+45, 154, 13), (x+46, 142, 10), (x+45, 130, 8)]); c.solid(ar, JACK, L, 7, bump=fo([[(x+34, 136+i*6), (x+48, 132+i*7)] for i in range(4)], 2.4, 2))
la = c.stroke([(x-32, 126, 17), (x-42, 148, 15), (x-38, 172, 13), (x-26, 186, 11)]); c.solid(la, JACK, L, 7, bump=fo([[(x-50, 142+i*8), (x-34, 138+i*8)] for i in range(5)], 2.6, 2))
c.mul(c.blur(c.shift(la, 3, 2), 2)*b, .7)
c.solid(b, JACK, L, 17, bump=fo([[(x-28, 116), (x-16, 146), (x-22, 200)], [(x+26, 116), (x+16, 146), (x+22, 200)], [(x-30, 134), (x-10, 142), (x+12, 142), (x+30, 132)], [(x-30, 172), (x-8, 178), (x+26, 168)], [(x-8, 120), (x-5, 160)], [(x+10, 122), (x+7, 164)]], 5, 3.4)+c.noise(3, 2)*1.6)
c.fill(c.stroke([(x, 116), (x+.6, 150), (x, 228)], .7), "#0a0e14", .7)
c.solid(c.stroke([(x, 92, 15), (x, 106, 16)]), SKIN, L, 6); c.solid(c.stroke([(x-12, 107, 4.6), (x, 112.4, 5.6), (x+12, 107, 4.6)]), JACK, L, 2.4); c.solid(c.stroke([(x-9, 104, 2), (x, 107.6, 2.6), (x+9, 104, 2)]), [(0, "#6f8396"), (.6, "#e6eae4"), (1, "#ffffff")], L, 1.4)
for s in (-1, 1): c.solid(c.ellipse(x+s*17.6, 82, 2.6, 5), SKIN, L, 2)
hd = c.poly([(x-17, 80), (x-16.6, 68), (x-11, 57), (x, 53), (x+11, 57), (x+16.6, 68), (x+17, 80), (x+16.6, 92), (x+13, 102), (x+7, 106.6), (x, 105), (x-7, 107), (x-13, 102), (x-16.6, 92)], True); c.mul(c.blur(c.shift(hd, 1, 3), 1.6), .55)
c.solid(hd, HAIR, L, 12, bump=np.sin((c.X-x)*(2.4-(c.Y-60)*.012)+c.noise(5, 3)*7)*.34+c.noise(5, .5)*2.2)
c.fill(c.blur(c.ellipse(x-1, 63, 4, 3.4), 1.2), "#a9775a", .45)
# el ve firca
c.solid(c.ellipse(x+44, 125.5, 4.6, 4.2), SKIN, L, 3); 
for i in range(3): c.solid(c.stroke([(x+42+i*2, 124, 2.4), (x+44+i*1.6, 120.6, 2)]), SKIN, L, 1.2)
c.fill(c.stroke([(x+39, 133, 1.2), (x+46, 121, 1.4), (x+53, 109, 1.1)], smooth=False), "#c98f4c"); c.fill(c.stroke([(x+53, 109, 1.7), (x+55.4, 105, .8)], smooth=False), "#3f6a94")
# sandalye arkaligi
for y in (166, 187, 208):
    s = c.poly([(x-33, y), (x, y+2.6), (x+33, y), (x+33, y+8), (x, y+10.6), (x-33, y+8)]); c.mul(c.blur(c.shift(s, 1.5, 3), 1.4), .5); c.solid(s, WOOD, L, 2.6, bump=c.noise(.5, 6)*1.6)
for s in (-1, 1): k = c.stroke([(x+s*35, 156, 6), (x+s*36, 232, 6.6)], smooth=False); c.mul(c.blur(c.shift(k, 2, 1), 1.2), .6); c.solid(k, WOOD, L, 3, bump=c.noise(4, .5)*1.4); c.solid(c.ellipse(x+s*35, 154, 4, 4.6), WOOD, L, 3)
c.mul(np.clip((c.Y-196)/70, 0, 1), .6)
c.save("sixcorneas")
