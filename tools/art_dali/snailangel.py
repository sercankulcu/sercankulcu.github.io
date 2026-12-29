"""The Snail and the Angel (tasarim 1977, dokum 1984) uzerine: dalgada giden kanatli salyangoz, kabugunda koltuk degnekli melek."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(230, 288, seed=6); L = np.array([-.58, -.62, .53]); L /= np.linalg.norm(L)
GR = [(0, "#07120f"), (.28, "#16382f"), (.5, "#2f6b59"), (.7, "#74a687"), (.86, "#c5d2a0"), (1, "#fbfbdc")]
GO = [(0, "#2a1307"), (.32, "#7a4516"), (.56, "#c08630"), (.78, "#edc263"), (1, "#fff8d8")]
GD = [(0, "#140a05"), (.4, "#4a2a10"), (.7, "#8f6126"), (1, "#d8ab5a")]
# ---- salon ----
w = np.exp(-((c.X-100)/105)**2-((c.Y-110)/125)**2); c.fill(np.ones_like(c.X), c.ramp(np.clip(w+(c.noise(12)-.5)*.08, 0, 1), [(0, "#241d20"), (.35, "#4a3d3e"), (.7, "#857468"), (1, "#b9a88f")]))
fl = (c.Y > 256).astype(float); c.fill(fl, c.ramp((c.Y-256)/32, [(0, "#4c3a32"), (1, "#1d1513")]))
c.mul(c.blur(c.poly([(60, 280), (215, 268), (240, 284), (215, 292), (40, 292)]), 3), .4)
ve = np.clip(1-abs(c.noise(6, 5)-.5)/.011, 0, 1)*.5+np.clip(1-abs(c.noise(3, 4)-.42)/.012, 0, 1)*.3
tp = c.poly([(30, 246), (200, 246), (212, 255), (18, 255)]); fr = c.poly([(18, 255), (212, 255), (212, 280), (18, 280)])
c.fill(tp, c.ramp(c.X/230, [(.1, "#7d7a80"), (.5, "#55535c"), (.95, "#25242a")])); c.fill(fr, c.ramp((c.Y-255)/25, [(0, "#1d1c21"), (1, "#070709")])); c.fill(np.maximum(tp, fr)*ve, "#c4beb4", .5); c.fill(c.stroke([(18, 255.3), (212, 255.3)], .8, False), "#dcd8d2", .8)

def feathers(rows, st, amp=.5):
    """Tuyler: her satir (kok yolu, uc yolu, adet, en); uzaktan yakina."""
    for root, tip, n, wd in rows:
        a, b = curve(root, False, 20), curve(tip, False, 20)
        for i in range(n):
            t = i/(n-1); p, q = a[int(t*(len(a)-1))], b[int(t*(len(b)-1))]; d = q-p; nx = np.array([-d[1], d[0]])*.10
            m = c.stroke([(*p, wd*.7), (*(p+d*.35+nx), wd), (*(p+d*.72+nx*.8), wd*.95), (*q, wd*.35)]); c.mul(c.blur(c.shift(m, 1.2, 1.2), .8), .62)
            c.solid(m, st, L, wd*.5); c.fill(c.stroke([tuple(p+d*.08), tuple(p+d*.35+nx), tuple(p+d*.72+nx*.8), tuple(q)], .45), st[1][1], .7)
# ---- arka kanat (sagda, uzakta) ----
feathers([([(128, 146), (142, 122), (160, 100), (176, 84)], [(158, 160), (190, 146), (212, 116), (214, 70)], 11, 10),
          ([(126, 140), (142, 116), (158, 98), (176, 82)], [(146, 146), (170, 128), (190, 104), (196, 78)], 11, 8)], GD)
c.solid(c.stroke([(124, 150, 9), (140, 118, 8), (158, 96, 7), (178, 80, 5)]), GD, L, 4)
# ---- dalgalar ----
def wave(pts, r=8, st=GR):
    m = c.poly(pts, True); c.mul(c.blur(c.shift(m, 1, 1.6), 1.4), .55); s = (c.Y-(200+10*np.sin(c.X*.05)))
    c.solid(m, st, L, r, bump=np.sin(s*.9+np.sin(c.X*.11)*3+c.noise(8, 14)*5)*.55+c.noise(1.6, 7)*1.2)
def curl(x, y, R, f=1):
    """Kirilan dalga tepesi: ice kivrilan sarmal."""
    t = np.linspace(0, 2*np.pi*1.25, 46); q = R*np.exp(-.24*t); P = [(x+f*(q[i]*np.cos(t[i]-2.2)), y+q[i]*np.sin(t[i]-2.2), max(1.4, q[i]*.62)) for i in range(46)]
    m = c.stroke(P, smooth=False); c.mul(c.blur(c.shift(m, 1, 1.4), 1), .55); c.solid(m, GR, L, 3.4)
    for i in range(0, 9): a = -2.0+i*.28; k = R*(1.18+.10*np.sin(i*2.6)); c.solid(c.ellipse(x+f*np.cos(a)*k, y+np.sin(a)*k*.96, 1.7-.09*i, 1.6-.08*i), GO, L, 1.4)
c.mul(c.blur(c.ellipse(116, 251, 92, 4), 1.4)*np.maximum(tp, 0), .35)
wave([(28, 250), (34, 232), (52, 222), (70, 226), (92, 218), (120, 222), (150, 214), (176, 206), (198, 210), (205, 226), (203, 244), (196, 251), (116, 253)], 12)
curl(190, 209, 12, 1)
# ---- salyangozun govdesi ----
b = c.poly([(22, 214), (36, 211), (54, 208), (76, 202), (104, 200), (134, 200), (152, 190), (162, 172), (167, 152), (174, 138), (186, 131), (199, 134), (205, 144), (202, 154), (194, 162), (190, 178), (188, 198), (184, 214), (172, 224), (148, 229), (110, 229), (70, 226), (42, 221)], True)
c.mul(c.blur(c.shift(b, 1, 3), 2.4), .5)
sk = np.sin((c.X*.8+c.Y*.5)*1.1+c.noise(3)*6)*.28+np.sin((c.X*.5-c.Y*.9)*1.1+c.noise(3)*6)*.28
c.solid(b, GR, L, 15, bump=sk+c.bump(186, 146, 11, 10, 4)-c.bump(150, 217, 60, 2.4, 1.6))
ft = c.stroke([(26, 217, 2), (60, 224, 5), (110, 228, 6), (150, 227, 6), (178, 219, 5), (187, 206, 2)]); c.solid(ft, GO, L, 2.6, bump=np.sin(c.X*1.6)*.3)
for q in ([(193, 136, 5), (199, 122, 3.6), (208, 108, 2.8)], [(182, 134, 5), (183, 118, 3.6), (188, 102, 2.8)], [(202, 148, 3.6), (209, 151, 2.6), (214, 156, 2)], [(198, 155, 3.4), (203, 161, 2.4), (206, 167, 1.8)]):
    c.solid(c.stroke(q), GR, L, 2); x, y = q[-1][:2]; k = 3 if q[0][2] == 5 else 1.7; c.solid(c.ellipse(x, y, k, k), GO, L, k)
c.fill(c.stroke([(196, 157, .5), (201, 154, 1), (205, 149, .5)]), "#07120f", .8)
# on dalga kopugu: ayagin onunde
wave([(24, 251), (30, 240), (46, 232), (66, 236), (86, 231), (108, 237), (132, 231), (156, 236), (176, 228), (196, 230), (206, 243), (200, 252), (110, 254)], 7)
for x, y, R in ((48, 236, 8), (92, 236, 8.6), (138, 236, 9), (178, 233, 9.4)): curl(x, y, R)
# ---- kabuk ----
cx, cy, R0 = 104, 164, 47
X, Y = c.X-cx, (c.Y-cy)*1.04; rr = np.hypot(X, Y)+1e-6; th = np.arctan2(Y, X); g = .118*2*np.pi
def spiral(r, a):                          # sarmalin kacinci turundayiz
    p = np.log(R0*1.16/r)/g-(a-.9)/(2*np.pi); return p-np.floor(p), np.floor(p)
f, n = spiral(rr, th)
a = np.linspace(.9, .9+2*np.pi, 90); r_out = R0*1.16*np.exp(-.118*(a-.9)); edge = [(cx+r*np.cos(t), cy+r*np.sin(t)/1.04) for r, t in zip(r_out, a)]
m = c.poly(edge+[(cx+r_out[0]*np.cos(.9)*1.0, cy+r_out[0]*np.sin(.9)/1.04)]); mouth = c.poly([(cx+26, cy+18), (cx+42, cy+28), (cx+39, cy+42), (cx+24, cy+46), (cx+4, cy+44)], True); m = np.maximum(m, mouth)
wd = rr*(1-np.exp(-g)); z = np.sqrt(np.clip(1-(2*f-1)**2, 0, 1))*wd*.52+np.exp(-(rr/7)**2)*3
z = z+np.sin(th*34+n*2)*.012*rr*np.sqrt(np.clip(1-(2*f-1)**2, 0, 1))+c.noise(2)*.6
c.mul(c.blur(c.shift(m, 4, 4), 3), .5)
from scipy.ndimage import gaussian_filter
lit = np.clip((c.light(gaussian_filter(z, 1.6)-(rr/R0)**2*9, L)*.5+.5-.15)/.85, 0, 1); c.fill(m, c.ramp(lit, GO)); seam = np.exp(-(np.minimum(f, 1-f)*wd/1.0)**2); c.mul(seam*m*(rr > 3), .42)
c.fill(m*np.clip(c.noise(7)*1.6-.75, 0, 1), "#3f7a62", .35)
c.mul(m*np.clip((c.Y-184)/34, 0, 1), .62)
# ---- on kanat: kabugun yanindan sola yukari ----
c.mul(c.blur(c.poly([(100, 172), (84, 140), (58, 112), (24, 92), (22, 140), (52, 172)], True), 5), .72)
feathers([([(98, 168), (76, 146), (52, 122), (30, 92)], [(62, 192), (26, 176), (7, 136), (10, 74)], 12, 12.5),
          ([(100, 164), (80, 138), (56, 114), (32, 90)], [(76, 178), (46, 160), (26, 130), (22, 88)], 12, 10),
          ([(102, 160), (84, 132), (60, 108), (36, 88)], [(88, 168), (64, 146), (44, 122), (34, 96)], 11, 8)], GO)
arm = c.stroke([(104, 166, 13), (92, 138, 12), (68, 110, 10), (44, 90, 7.6), (30, 78, 4)]); c.mul(c.blur(c.shift(arm, 1, 2), 1.2), .6); c.solid(arm, GO, L, 5, bump=np.sin(c.X*.9-c.Y*1.3)*.35+c.noise(1)*1.2)
# ---- melek ----
ax, ay, k = 116, 121, 1.0                    # sag ayagin bastigi yer
A = lambda p: [(ax+u*k, ay+v*k)+tuple(q*k for q in r) for u, v, *r in p]
c.mul(c.blur(c.ellipse(ax+3, ay+1, 13, 3), 1)*m, .4)
for s in (1, -1):                          # melegin kendi kanatlari
    F = lambda p: [(ax+3+s*u, ay+v) for u, v in p]
    feathers([(F([(3, -58), (12, -66), (20, -74)]), F([(16, -34), (29, -44), (34, -66)]), 8, 6), (F([(3, -58), (12, -67), (20, -76)]), F([(12, -46), (21, -54), (27, -70)]), 7, 5)], GR if s == 1 else GR); c.solid(c.stroke([(ax+3+s*3, ay-57, 5), (ax+3+s*12, ay-68, 4.4), (ax+3+s*22, ay-77, 2.6)]), GR, L, 2.4)
leg = c.stroke(A([(-3, -30, 8), (-10, -16, 5.4), (-19, -9, 3.6), (-25, -9, 2.4)])); c.solid(leg, GO, L, 3)     # geride kalan bacak
dr = c.poly(A([(-3, -47), (6, -47), (9.6, -36), (9.8, -24), (7.6, -12), (8, -4), (3, -2), (-3, -5), (-9, -8), (-17, -14), (-22, -22), (-15, -22), (-9, -29), (-5.6, -38)]), True)
fo = lambda ps, w, h: sum(c.blur(c.stroke(A(p), w), w*.45)*h for p in ps); c.mul(c.blur(c.shift(dr, 1.5, 2), 1.4), .55)
c.solid(dr, GR, L, 7, bump=fo([[(3, -46), (6, -28), (5, -5)], [(-1, -45), (0, -26), (0, -5)], [(-3, -42), (-6, -26), (-12, -13)], [(7, -44), (9, -26), (8, -8)], [(-4, -38), (-10, -27), (-20, -20)]], 2.6, 2.6))
c.solid(c.stroke(A([(3, -9, 5.4), (2, -3, 3.8), (2.6, 0, 3.4), (7, 1, 2.6)])), GO, L, 2)
bd = c.poly(A([(-4.6, -66), (0, -68.4), (4, -68.4), (9, -66), (10, -61), (7.6, -54), (6.4, -46), (-2.6, -46), (-4.4, -54), (-6, -61)]), True); c.solid(bd, GR, L, 5, bump=fo([[(-4, -65), (1, -56), (0, -47)], [(8, -65), (4, -56), (4, -47)], [(-5, -58), (2, -53), (8, -56)]], 2.2, 1.6))
c.solid(c.stroke(A([(-3.4, -47.6, 2.4), (2, -46.4, 2.6), (7, -48, 2.4)])), GO, L, 1.6)
c.solid(c.stroke(A([(-4.6, -64, 5.2), (-13, -57, 4.2), (-20, -63, 3.2), (-23, -67, 2.6)])), GO, L, 2.4)                       # geri uzanan kol
# koltuk degnegi, kalkik elde
cr = [(24, -44), (33, -112)]; c.solid(c.stroke(A([(24, -44, 2.6), (32.6, -108, 3)]), smooth=False), GO, L, 1.6, bump=np.sin(c.Y*1.2)*.2)
c.solid(c.stroke(A([(32.6, -107, 2.8), (31, -113, 2.8), (27.4, -119, 2.6), (24.6, -122, 3)])), GO, L, 1.6); c.solid(c.stroke(A([(32.6, -107, 2.8), (36, -112, 2.8), (40.6, -115.6, 2.6), (44.4, -116.4, 3)])), GO, L, 1.6)
c.solid(c.stroke(A([(8, -64, 5.4), (17, -68, 4.4), (24, -76, 3.6), (28, -82, 3)])), GO, L, 2.4); c.solid(c.ellipse(ax+28.6, ay-83, 2.7, 2.9), GO, L, 2)
c.solid(c.stroke(A([(2.4, -67, 4.4), (3, -73, 4.2)])), GO, L, 2); hx, hy = ax+4, ay-79
c.solid(c.ellipse(hx-1, hy-.6, 6, 6.8, 12), GR, L, 4, bump=np.sin(c.Y*2.2+c.X)*.4); fc = c.poly([(hx-2.6, hy-4.6), (hx+2.4, hy-5.4), (hx+4.6, hy-2.6), (hx+6.2, hy+.6), (hx+4.6, hy+1.6), (hx+4.8, hy+3.6), (hx+3, hy+5.8), (hx-1, hy+4.8), (hx-3, hy+1)], True); c.solid(fc, GO, L, 3)
c.fill(c.ellipse(hx+3, hy-1.2, 1, .7), "#2a1307"); c.solid(c.ellipse(hx-6.4, hy+2, 2.8, 2.6), GR, L, 2)
c.save("snailangel")
