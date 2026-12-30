"""Dali from the Back Painting Gala from the Back (1972-73) uzerine: koy goren buyuk pencere, koyu cerceveli ayna, arkadan ressam ve Gala."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(272, 224, seed=14); L = np.array([-.74, -.38, .55]); L /= np.linalg.norm(L); one = np.ones_like(c.X); rng = np.random.default_rng(3)
SKIN = [(0, "#3a1d14"), (.3, "#8a5138"), (.55, "#c68c68"), (.78, "#ebc09a"), (1, "#fff0d8")]
DARK = [(0, "#0b0504"), (.4, "#27120c"), (.68, "#54291a"), (.86, "#935636"), (1, "#dfa878")]
OAK = [(0, "#070303"), (.45, "#1a0c08"), (.7, "#381b11"), (.88, "#6f3f27"), (1, "#c48c5e")]
WHITE = [(0, "#5e5450"), (.3, "#978a82"), (.55, "#cfc4b6"), (.78, "#f1e9da"), (1, "#fffdf4")]
MAUVE = [(0, "#1e1320"), (.3, "#463046"), (.55, "#7c586c"), (.78, "#b88b92"), (1, "#f2ccbc")]
SAIL = [(0, "#22304a"), (.35, "#4f6d90"), (.62, "#86a5bf"), (.85, "#bfd2da"), (1, "#f2f4ec")]
def folds(ps, w, h): return sum(c.blur(c.stroke(p, w), w*.45)*h for p in ps)
def hairs(mask, flow, cols, ln, w, step=6):
    """Saci tel tel tarar; cols = [(renk, sayi, x agirligi, saydamlik)], agirlik sola isik verir."""
    ys, xs = np.where(mask[::4, ::4] > .5); u = (xs-xs.min())/max(np.ptp(xs), 1)-.5
    for col, n, side, a in cols:
        p = np.exp(-side*u*3); idx = rng.choice(len(xs), n, p=p/p.sum())
        def fn(d):
            for i in idx:
                x, y = xs[i]+rng.random(), ys[i]+rng.random(); l = ln*rng.uniform(.5, 1.4); q = [(x*SS, y*SS)]
                for _ in range(step): dx, dy = flow(x, y); r = np.hypot(dx, dy)+1e-6; x += dx/r*l/step; y += dy/r*l/step; q.append((x*SS, y*SS))
                d.line(q, fill=int(rng.uniform(110, 255)), width=max(1, int(round(w*SS*rng.uniform(.5, 1.3)))))
        c.fill(c._draw(fn)*np.clip(c.blur(mask, .5)*1.6, 0, 1), col, a)
# ---- duvar: pencereden uzaklastikca koyulur ----
c.fill(one, c.ramp(np.clip((c.X-80)/190+(c.noise(16)-.5)*.14+(c.Y-60)/900, 0, 1), [(0, "#d39a72"), (.4, "#b97a55"), (.75, "#8e5840"), (1, "#5f3a2c")]))
low = c.poly([(80, 146), (272, 150), (272, 224), (80, 224)]); c.fill(low, c.ramp(np.clip((c.X-90)/180+(c.noise(12)-.5)*.2, 0, 1), [(0, "#efe1ae"), (.5, "#cdb680"), (1, "#8b744e")]))
c.fill(c.stroke([(80, 146), (272, 150)], 1.6, False), "#6d432e", .7); c.fill(c.stroke([(80, 145), (272, 149)], .6, False), "#f0c298", .7)
# ---- pencere ve koy ----
wn = c.poly([(0, 14), (66, 26), (66, 142), (0, 158)])
HZ = 96
c.fill(wn, c.ramp((c.Y-10)/(HZ-10)+(c.noise(5, 40)-.5)*.10, [(0, "#a9c9dc"), (.4, "#d3e0dc"), (.75, "#f4ecc6"), (1, "#fbe3ae")]))
sea = wn*np.clip((c.Y-HZ)*4, 0, 1); c.fill(sea, c.ramp(np.clip((c.Y-HZ)/56+(c.noise(.5, 8)-.5)*.14, 0, 1), [(0, "#cfdcd2"), (.3, "#9fc3cf"), (1, "#5d93b4")]))
xs = np.arange(-2, 70, 2.); far = c.poly([(-2, HZ)]+[(x, HZ-3-3.2*np.sin(x*.075+.4)**2-1.5*np.sin(x*.21)**2-rng.random()*.5) for x in xs]+[(70, HZ)]); c.fill(far*wn, "#a99a9e", .95); c.fill(far*wn*np.clip(c.noise(1, 2)*2-.8, 0, 1), "#d4bba6", .7)
c.fill(c.poly([(-2, HZ), (-2, HZ-6), (12, HZ-10), (24, HZ-6), (33, HZ-1), (38, HZ)], True)*wn, "#85777f", .85); c.fill(c.stroke([(-2, HZ+.3), (68, HZ+.3)], .5, False)*wn, "#fff6dc", .8)
c.fill(c.poly([(45, 107.4), (54, 107.4), (52.4, 109.6), (46.6, 109.6)]), "#6b3b2a"); c.fill(c.stroke([(49.4, 105.4), (49.4, 107.6)], 1.1, False), "#3c2620"); c.fill(c.stroke([(46, 110.8), (54, 110.8)], .5, False), "#e9f1ea", .8)
# pencere kasasi: isik alan ic yuz, denizlik
c.fill(c.poly([(66, 26), (76, 20), (76, 150), (66, 142)]), c.ramp((c.X-66)/10, [(0, "#f6ead0"), (1, "#cdb398")])); c.fill(c.poly([(0, 14), (66, 26), (76, 20), (76, 10), (0, 0)]), c.ramp(np.clip((c.Y-2-c.X*.14)/14, 0, 1), [(0, "#8a5a40"), (1, "#c79a78")]))
c.fill(c.poly([(0, 158), (66, 142), (76, 150), (76, 156), (0, 176)]), "#f3e4c6"); c.fill(c.poly([(0, 176), (76, 156), (76, 224), (0, 224)]), c.ramp(np.clip((c.Y-150)/80, 0, 1), [(0, "#a97555"), (1, "#5e3a2a")])); c.fill(c.stroke([(0, 176), (76, 156)], 1.2, False), "#6d452f", .8)
# ---- perde: mavi, ust firfirla ----
CU = [(0, "#25304c"), (.35, "#50648c"), (.6, "#8095b6"), (.82, "#b7c3d4"), (1, "#eef0ec")]
cu = c.poly([(74, 0), (101, 0), (99, 40), (100, 90), (97, 140), (99, 188), (78, 190), (80, 140), (76, 92), (78, 44)], True); c.mul(c.blur(c.shift(cu, 4, 2), 2.5), .4)
c.solid(cu, CU, L, 5, bump=2.2*np.sin((c.X-76)*.62+.9*np.sin(c.Y*.022)+1.6*np.sin(c.X*.21))+.5*np.sin(c.X*1.7+c.Y*.03))
va = c.poly([(56, -4), (106, -4), (107, 20)]+[(107-i*4.6, 21.5+(2.2 if i % 2 else 0)-i*.35) for i in range(1, 11)]+[(56, 16)]); c.mul(c.blur(c.shift(va, 1.5, 3), 1.8), .45); c.solid(va, CU, L, 3, bump=1.3*np.sin(c.X*1.1+1.5*np.sin(c.X*.23)+.5*np.sin(c.Y*.2)))

# ---- ayna: kalin, koyu, silmeli cerceve ----
MX0, MY0, MX1, MY1 = 121, 32, 189, 106; e0 = 17
box = lambda e: c.poly([(MX0-e, MY0-e), (MX1+e, MY0-e), (MX1+e, MY1+e), (MX0-e, MY1+e)])
c.mul(c.blur(c.shift(box(e0), 6, 6), 4), .5)
dd = np.maximum.reduce([MX0-c.X, c.X-MX1, MY0-c.Y, c.Y-MY1]); hh = np.interp(dd, [0, 1.5, 3, 5, 7, 10.5, 12, 14.5, 15.5, 17], [0, 2.2, 2.2, .8, 2.6, 4.6, 3, 3.4, 5.4, 4])
side = np.where((MX0-c.X == dd) | (c.X-MX1 == dd), c.noise(5, .5), c.noise(.5, 5)); s = c.light(hh, L)*.62+(side-.5)*.24+.02
fr = box(e0); c.fill(fr, c.ramp(np.clip(s, 0, 1), DARK))
for a in ((MX0, MY0, -1, -1), (MX1, MY0, 1, -1), (MX0, MY1, -1, 1), (MX1, MY1, 1, 1)): c.fill(c.stroke([(a[0], a[1]), (a[0]+a[2]*e0, a[1]+a[3]*e0)], .5, False), "#0b0403", .7)
c.fill(box(1), "#d9b48a", .8); g = box(0); keep = c.px.copy()
c.fill(g, c.ramp(np.clip((c.X-MX0)/75+(c.noise(9)-.5)*.25, 0, 1), [(0, "#a08a6e"), (.45, "#75604c"), (1, "#40312a")]))
c.fill(c.poly([(121, 32), (189, 32), (189, 40), (121, 44)])*g, "#4a382c", .5)
# aynada sovalenin arkasi: sasi tahtalari
ez = c.poly([(174, 30), (191, 30), (191, 108), (174, 108)])*g; c.fill(ez, "#c39a62"); c.fill(c.poly([(177.4, 36), (191, 36), (191, 108), (177.4, 108)])*g, "#8a6a42"); c.fill(c.stroke([(174, 30), (174, 108)], .7, False)*g, "#3b2415", .8); c.fill(c.stroke([(184, 30), (184, 108)], 3.4, False)*g, "#5b361f")

def face(x, y, k, man):
    P = lambda p: [(x+a*k, y+b*k)+tuple(max(q*k, .35) for q in r) for a, b, *r in p]
    E = lambda a, b, rx, ry, t=0: c.ellipse(x+a*k, y+b*k, rx*k, ry*k, t); B = lambda a, b, rx, ry, h: c.bump(x+a*k, y+b*k, rx*k, ry*k, h*k)
    if man:   # yaslica, uzun kemikli yuz: genis alin, cukur yanak
        jaw = [(0, -15.6), (-6.4, -14), (-9.6, -8.6), (-9.9, -1), (-9, 5.4), (-6.8, 11), (-3.4, 15), (0, 16), (3.4, 15), (6.8, 11), (9, 5.4), (9.9, -1), (9.6, -8.6), (6.4, -14)]
        rel = B(0, -10, 8, 5, 1.6)+B(-6, 1.8, 2.8, 2.6, 1.7)+B(6, 1.8, 2.8, 2.6, 1.7)-B(-6.6, 7.6, 2.6, 3.4, 1.1)-B(6.6, 7.6, 2.6, 3.4, 1.1)+B(0, 13, 3, 2.4, 1.5)
    else:     # ince uzun yuz, cikik elmacik, sivri cene
        jaw = [(0, -13.6), (-6, -12.6), (-9.2, -7.4), (-9.6, -1), (-8.6, 5), (-6, 10.4), (-2.8, 14), (0, 14.8), (2.8, 14), (6, 10.4), (8.6, 5), (9.6, -1), (9.2, -7.4), (6, -12.6)]
        rel = B(0, -8, 8, 4.6, 1.2)+B(-5.8, 2.6, 3, 2.8, 1.8)+B(5.8, 2.6, 3, 2.8, 1.8)-B(-6, 8, 2.4, 2.6, .6)-B(6, 8, 2.4, 2.6, .6)+B(0, 12.4, 2.6, 2.4, .7)
    rel = rel-B(-4.4, -2, 3.3, 2.2, 1.5)-B(4.4, -2, 3.3, 2.2, 1.5)+B(0, .6, 1.4, 5.2, 1.9)+B(0, 4.2, 2, 1.7, 1.5)+B(-1.9, 5, 1.1, 1, .6)+B(1.9, 5, 1.1, 1, .6)
    m = c.poly(P(jaw), True); c.mul(c.blur(c.shift(m, .8*k, 1.6*k), 1.2*k)*g, .5); c.solid(m, SKIN, L, 9*k, bump=rel)
    c.fill(c.blur(c.stroke(P([(1.9, -3, 1.3), (2.1, 2, 1.5), (2.9, 5, 1.2)])), .5*k), "#7a4028", .42)          # burnun golge yani
    for s in (-1, 1):
        ex, ey = s*4.4, -2
        c.fill(c.stroke(P([(ex-2.5, ey+.2, .3), (ex, ey+.1, 1.7 if man else 1.5), (ex+2.5, ey+.2, .3)])), "#e6d8c4"); c.fill(E(ex+.1, ey+.05, 1.05, 1.0), "#21120d"); c.fill(E(ex-.35, ey-.45, .4, .4), "#fff8ea")
        c.fill(c.stroke(P([(ex-2.7, ey+.1, .4), (ex, ey-.95, .95), (ex+2.7, ey+.1, .4)])), "#2c140d", .9); c.fill(c.stroke(P([(ex-2.2, ey+1.1, .3), (ex, ey+1.4, .45), (ex+2.2, ey+1, .3)])), "#8c543c", .7); c.fill(c.stroke(P([(ex-2.2, ey+2.6, .3), (ex, ey+3.1, .5), (ex+2.4, ey+2.4, .3)])), "#9c6246", .45)
        c.fill(c.stroke(P([(s*1.9, ey-2.3, .9), (s*4.6, ey-3.1, 1), (s*7.4, ey-2, .5)])), "#3a2218", .9)
        c.fill(c.stroke(P([(s*2.4, 5.2, .3), (s*4.2, 8, .5), (s*4.6, 10, .3)])), "#8c5038", .45)
    c.fill(c.stroke(P([(-1.7, 5.7, .5), (-.6, 6.1, .5), (.6, 6.1, .5), (1.7, 5.7, .5)])), "#5e2c1e", .85)
    lx = 2.9 if man else 3.5; c.fill(c.stroke(P([(-lx, 9.3, .4), (-1.1, 8.8, 1), (0, 9.1, .9), (1.1, 8.8, 1), (lx, 9.3, .4)])), "#a05a48" if man else "#b04a42"); c.fill(c.stroke(P([(-lx+.8, 10, .4), (0, 10.4, 1.1), (lx-.8, 10, .4)])), "#c98a70" if man else "#cc6e60"); c.fill(c.stroke(P([(-lx, 9.4, .35), (0, 9.65, .35), (lx, 9.4, .35)])), "#6e2c24", .85)
    if man:
        for s in (-1, 1): c.fill(c.stroke(P([(s*.7, 7, .7), (s*2.4, 7.5, 1.1), (s*4.4, 7.3, .8), (s*5.8, 5.9, .55), (s*6.7, 3.9, .4), (s*7, 2.2, .3)])), "#1a0e0b")
        for b in (-9.2, -11): c.fill(c.stroke(P([(-4.4, b+.3, .3), (0, b, .45), (4.4, b+.3, .3)])), "#a8704f", .4)
def wavy(cx, amp=.75, f=.55, sp=.12): return lambda x, y: (np.clip((x-cx)*sp, -1, 1)*.7+amp*np.sin(y*f+(x-cx)*.35), 1.)
# aynadaki Dali: arkada, omuz ustunden bakar
dx, dy, dk = 165, 62, 1.0
hb = c.poly([(dx+a, dy+b) for a, b in ((0, -18), (-8, -16.4), (-12, -9), (-14, 1), (-15.4, 10), (-14, 18), (-8, 20), (8, 20), (14, 18), (15.4, 10), (14, 1), (12, -9), (8, -16.4))], True)*g; c.mul(c.blur(hb, 1.5)*g, .6); c.fill(hb, "#2b1a12"); GH = [("#5d4130", 160, 0, .8), ("#98755a", 130, .7, .8), ("#d8bd9a", 70, 1.2, .8)]; hairs(hb, wavy(dx), GH, 9, .7)
c.solid(c.stroke([(dx, dy+12, 9), (dx, dy+24, 11)], smooth=False)*g, SKIN, L, 4); c.mul(c.blur(c.ellipse(dx+1, dy+16.6, 8, 4), 1.2)*g, .45)
bd = c.poly([(dx-7, dy+21), (dx-19, dy+27), (dx-24, dy+50), (dx+26, dy+50), (dx+22, dy+28), (dx+7, dy+21), (dx, dy+27)])*g; c.solid(bd, MAUVE, L, 6, bump=folds([[(dx-12, dy+26), (dx-10, dy+46)], [(dx+12, dy+26), (dx+13, dy+46)], [(dx+3, dy+28), (dx+5, dy+48)]], 3, 2.4))
face(dx, dy, dk, True)
fh = c.poly([(dx-10.4, dy-7), (dx-9, dy-14), (dx-3, dy-17.4), (dx+4, dy-17.2), (dx+9.4, dy-13.6), (dx+10.6, dy-7), (dx+7, dy-13), (dx, dy-15), (dx-7, dy-13)]); hairs(fh, lambda x, y: ((1 if x > dx-2 else -1), .55), [("#4a3224", 60, 0, .9), ("#a9876a", 40, .8, .8)], 5, .7)
# aynadaki Gala: onde, siyah fiyonklu
gx, gy, gk = 141, 74, 1.06
hb = c.poly([(gx+a, gy+b) for a, b in ((0, -18), (-9, -16), (-14, -8), (-15.6, 1), (-15.8, 10), (-12, 16), (-6, 15), (6, 15), (12, 16), (15.6, 10), (15.4, 1), (14, -8), (9, -16))], True)*g; c.mul(c.blur(c.shift(hb, 1.5, 1), 2)*g, .55); c.fill(hb, "#22110b"); hairs(hb, wavy(gx, .9), [("#4f2a19", 170, 0, .8), ("#8d5532", 130, .8, .8), ("#cf9560", 60, 1.3, .75)], 8, .8)
c.solid(c.stroke([(gx, gy+11, 8.4), (gx, gy+23, 10)], smooth=False)*g, SKIN, L, 4); c.mul(c.blur(c.ellipse(gx+1, gy+15.6, 8, 3.8), 1.1)*g, .5)
bd = c.poly([(gx-6, gy+19), (gx-18, gy+24), (gx-23, gy+40), (gx+23, gy+40), (gx+18, gy+24), (gx+6, gy+19), (gx, gy+30)])*g; c.solid(bd, WHITE, L, 6, bump=folds([[(gx-14, gy+25), (gx-13, gy+38)], [(gx+13, gy+25), (gx+12, gy+38)]], 3, 2)); c.solid(c.poly([(gx-5, gy+19), (gx+5, gy+19), (gx, gy+31)])*g, SKIN, L, 3)
for s in (-1, 1): cl = c.poly([(gx+s*5.4, gy+17.6), (gx+s*13, gy+21), (gx+s*11, gy+28), (gx, gy+34.6)])*g; c.solid(cl, SAIL, L, 2.4); c.fill(c.stroke([(gx+s*11.4, gy+21.8), (gx+s*9.8, gy+27), (gx+s*.6, gy+32.4)], .55, False)*g, "#f6f6ee", .9)
face(gx, gy, gk, False)
fr = c.poly([(gx-10.4, gy-2), (gx-10.6, gy-10), (gx-6, gy-15.6), (gx, gy-17), (gx+6, gy-15.6), (gx+10.6, gy-10), (gx+10.4, gy-2), (gx+7.6, gy-8.4), (gx+1, gy-11.4), (gx-6.6, gy-9.4)], True); c.fill(fr, "#2a150d", .85); hairs(fr, lambda x, y: ((x-gx)*.25+.2*np.sin(y), .6), [("#5d331e", 60, 0, .8), ("#a5683c", 45, 1, .8), ("#d9a26a", 16, 1.4, .8)], 5, .7)
BOW = [(0, "#050507"), (.6, "#1b1a22"), (.86, "#4a4a5c"), (1, "#a9a9ba")]
def bow(x, y, k):
    for s in (-1, 1): c.solid(c.poly([(x, y+.6*k), (x+s*4*k, y-3.4*k), (x+s*9.4*k, y-6*k), (x+s*11*k, y-1*k), (x+s*9*k, y+3*k), (x+s*4*k, y+2.4*k)], True), BOW, L, 2.6*k, bump=-c.bump(x+s*4.4*k, y-.6*k, 4*k, .9*k, 1.3*k))
    c.solid(c.ellipse(x, y, 2.1*k, 2.7*k), BOW, L, 1.6*k)
bow(gx+.5, gy-17, .84)
c.fill(g, "#d8d0b0", .07); c.fill(c.poly([(121, 62), (150, 32), (158, 32), (121, 71)])*g, "#ffffff", .10); c.fill(c.poly([(121, 76), (165, 32), (168, 32), (121, 80)])*g, "#ffffff", .07)
c.mul(np.clip(1-(c.Y-MY0)/3, 0, 1)*g, .55); c.mul(np.clip(1-(c.X-MX0)/2, 0, 1)*g, .6)
out = 1-np.clip(g, 0, 1); c.px = c.px*(1-out[..., None])+keep*out[..., None]

# ---- sovale ve tuval, sagda ----
ps = c.stroke([(254, -4), (254, 228)], 8, False); c.mul(c.blur(c.shift(ps, 5, 3), 3), .5); c.solid(ps, DARK, L, 3, bump=c.noise(6, .5)*1.6)
T = [(226, 48), (276, 42), (276, 152), (226, 146)]; q = c.poly(T); c.mul(c.blur(c.shift(q, 3, 5), 3), .5)
c.fill(q, c.ramp(np.clip((c.X-226)/50*.5+(c.Y-44)/110*.35+(c.noise(12)-.5)*.3, 0, 1), [(0, "#a3a38a"), (.5, "#747865"), (1, "#474b40")])); c.fill(c.poly([(222.6, 49.4), (226, 48), (226, 146), (222.6, 144.6)]), "#d8bf92"); c.fill(c.stroke([(226, 48), (276, 42)], .8, False), "#dcd9bd", .8)
tr = c.poly([(218, 146), (276, 153), (276, 160), (218, 152)]); c.mul(c.blur(c.shift(tr, 1, 3), 1.5), .5); c.solid(tr, DARK, L, 2.4, bump=c.noise(.5, 5))

# ---- Gala, arkadan ----
x, y = 112, 128
bk = c.poly([(x-5, y+14), (x-17, y+19), (x-25, y+28), (x-28, y+46), (x-24, y+66), (x-23, y+100), (x+23, y+100), (x+23, y+66), (x+26, y+46), (x+24, y+28), (x+17, y+19), (x+5, y+14)], True)
c.mul(c.blur(c.shift(bk, 6, 3), 3.5), .5)
for s in (-1, 1): ar = c.stroke([(x+s*20, y+27, 13), (x+s*28, y+48, 13), (x+s*29, y+66, 11), (x+s*22, y+80, 9)]); c.solid(ar, WHITE, L, 6, bump=folds([[(x+s*34, y+42+i*8), (x+s*22, y+38+i*9)] for i in range(5)], 2.2, 1.6))
c.solid(bk, WHITE, L, 15, bump=folds([[(x-20, y+46), (x-14, y+66), (x-15, y+95)], [(x+18, y+46), (x+13, y+66), (x+14, y+95)], [(x-4, y+54), (x-2, y+94)], [(x+5, y+56), (x+4, y+94)], [(x-24, y+60), (x, y+68), (x+24, y+60)]], 4, 2.6))
co = c.poly([(x-7, y+11), (x-15, y+16), (x-20.4, y+22), (x-21, y+46), (x, y+48.6), (x+20.4, y+46), (x+20, y+22), (x+15, y+16), (x+7, y+11)]); c.mul(c.blur(c.shift(co, 1.4, 2.4), 1.3)*np.maximum(bk, 0), .5); c.solid(co, SAIL, L, 7, bump=folds([[(x-8, y+18), (x-12, y+46)], [(x+7, y+18), (x+9, y+46)], [(x, y+20), (x-1, y+47)]], 4, 1.8))
for i in (2.4, 4.6): c.fill(c.stroke([(x-20+i, y+24), (x-20.6+i, y+46-i), (x, y+48.4-i), (x+20-i, y+46-i), (x+19.6-i, y+24)], .7, False)*co, "#fbfaf0", .92)
hr = c.poly([(x, y-20), (x-10, y-17), (x-15.6, y-8), (x-16.6, y+2), (x-17, y+12), (x-13, y+19), (x-5, y+18), (x+2, y+20), (x+9, y+18), (x+15, y+18), (x+17, y+10), (x+16.4, y), (x+15, y-9), (x+9.6, y-17)], True); c.mul(c.blur(c.shift(hr, 2.4, 2.6), 1.8), .5)
HA = [(0, "#1c0d07"), (.45, "#4a2816"), (.75, "#8a5230"), (1, "#d99d62")]; c.solid(hr, HA, L, 14); hairs(hr, wavy(x, .95, .5), [("#2a140b", 200, -.6, .8), ("#7a472a", 220, .4, .7), ("#bd8049", 170, 1, .75), ("#f0c085", 70, 1.6, .8)], 11, .9)
bow(x+1, y-17, 1.12)
# sandalyesi: kucuk, oymali
def chair(m, noise=1.4, r=3): c.mul(c.blur(c.shift(m, 2, 2.4), 1.8), .5); c.solid(m, OAK, L, r, bump=c.noise(.8, 5)*noise*.6)
ra = [(x-23, y+60)]+[(x-23+i*46/24, y+59-2.2*np.sin(np.pi*i/24)-1.7*abs(np.sin(i*np.pi/6))) for i in range(25)]+[(x+23, y+72)]+[(x+23-i*46/24, y+73-3.4*abs(np.sin(i*np.pi/8))) for i in range(25)]; chair(c.poly(ra)); chair(c.poly([(a, 2*(y+79)-b+4) for a, b in ra]))
for i in (-9, 0, 9): chair(c.stroke([(x+i, y+71, 2.6), (x+i, y+77, 4), (x+i, y+86, 2.6)]), r=2)
for s in (-1, 1): chair(np.maximum(c.stroke([(x+s*24, y+56), (x+s*24, y+100)], 5, False), c.ellipse(x+s*24, y+53, 3, 3.6)))

# ---- Dali, arkadan, onde ----
x, y = 199, 108
b = c.poly([(x-8, y+18), (x-22, y+25), (x-36, y+35), (x-43, y+54), (x-43, y+80), (x-39, y+122), (x+40, y+122), (x+41, y+82), (x+41, y+54), (x+34, y+35), (x+21, y+25), (x+8, y+18)], True)
c.mul(c.blur(c.shift(b, 5, 3), 4), .55)
ar = c.stroke([(x+30, y+42, 22), (x+44, y+62, 20), (x+47, y+66, 18), (x+45, y+50, 14), (x+42.6, y+36, 10.6)]); c.mul(c.blur(c.shift(ar, 3, 3), 3), .5); c.solid(ar, MAUVE, L, 8, bump=folds([[(x+34, y+46+i*6), (x+56, y+40+i*8)] for i in range(5)], 3, 2.4))
la = c.stroke([(x-31, y+42, 21), (x-42, y+66, 19), (x-39, y+92, 16), (x-26, y+108, 13)]); c.solid(la, MAUVE, L, 8, bump=folds([[(x-54, y+58+i*9), (x-32, y+52+i*10)] for i in range(5)], 3, 2.4)); c.mul(c.blur(c.shift(la, 3, 1), 2)*b, .7)
c.solid(b, MAUVE, L, 20, bump=folds([[(x-26, y+30), (x-14, y+56), (x-20, y+110)], [(x+25, y+30), (x+15, y+56), (x+19, y+110)], [(x-6, y+28), (x-3, y+60), (x-6, y+112)], [(x-34, y+50), (x-8, y+62), (x+30, y+48)], [(x-36, y+72), (x-4, y+84), (x+34, y+70)], [(x+6, y+40), (x+7, y+100)]], 6, 4.2)+(c.noise(7)-.5)*3)
c.solid(c.stroke([(x, y+8, 15), (x, y+22, 17)], smooth=False), SKIN, L, 6); c.solid(c.stroke([(x-15, y+22, 5), (x, y+27, 6.4), (x+15, y+22, 5)]), MAUVE, L, 3)
hr = c.poly([(x, y-26), (x-11, y-23), (x-18.6, y-13), (x-20, y-1), (x-22, y+11), (x-19, y+21), (x-11, y+23), (x-4, y+21), (x+3, y+24), (x+11, y+22), (x+19, y+21), (x+22, y+10), (x+20, y-2), (x+18.4, y-13), (x+11, y-23)], True); c.mul(c.blur(c.shift(hr, 3, 3.4), 2.2), .5)
c.solid(hr, [(0, "#1e110a"), (.45, "#553522"), (.75, "#97683f"), (1, "#e7bd86")], L, 17)
hairs(hr, lambda u, w: ((np.clip((u-x)*.10, -1.3, 1.3)*(1 if w < y-8 else .35)+(.25+.75*np.clip((w-y+16)/22, 0, 1))*np.sin(w*.42+(u-x)*.28)), .7 if w < y-14 else 1.), [("#25140c", 300, -.7, .8), ("#80553a", 300, .3, .7), ("#c0915f", 260, 1, .75), ("#f6d5a0", 110, 1.7, .8)], 13, 1.)
c.fill(c.blur(c.ellipse(x-2, y-17, 5.4, 4), 1.6), "#d39c72", .55)
# el ve firca
hx, hy = x+42, y+28
c.solid(c.stroke([(hx+1, hy+9, 9.4), (hx+.6, hy+5, 9)], smooth=False), WHITE, L, 2.4); c.mul(c.blur(c.ellipse(hx+3, hy+2, 6, 5), 1.5), .4)
c.fill(c.stroke([(hx-6, hy+4, 1.1), (hx+6, hy-7, 1.5), (hx+17, hy-17, 1.1)], smooth=False), "#c98a4a"); c.fill(c.stroke([(hx+16, hy-16, 1.8), (hx+18.6, hy-18.4, 1.7)], smooth=False), "#c9c6bb"); c.fill(c.stroke([(hx+18.6, hy-18.4, 1.9), (hx+21.6, hy-21, .6)], smooth=False), "#3f5f80")
c.solid(c.poly([(hx-4.6, hy+4), (hx-5.4, hy-1), (hx-3, hy-5), (hx+2, hy-6), (hx+5, hy-2.6), (hx+4.6, hy+3), (hx+1, hy+6)], True), SKIN, L, 4)
for i, (a, d0) in enumerate(((3.4, -5.4), (3.9, -2.8), (3.6, -.2), (2.8, 2.2))): c.solid(c.stroke([(hx-1.6, hy+d0+.8, 2.7), (hx+a, hy+d0-.6, 2.6), (hx+a+1, hy+d0+1, 2.1)]), SKIN, L, 1.4)
# agir oymali sandalye arkaligi
y0 = y+58
top = [(x-41, y0+8), (x-37, y0+1), (x-30, y0-1), (x-25, y0+3), (x-20, y0+2), (x-15, y0-4), (x-10, y0-3), (x-7, y0-8), (x-3, y0-10), (x, y0-13), (x+3, y0-10), (x+7, y0-8), (x+10, y0-3), (x+15, y0-4), (x+20, y0+2), (x+25, y0+3), (x+30, y0-1), (x+37, y0+1), (x+41, y0+8)]
bot = [(x+41, y0+24), (x+33, y0+22), (x+27, y0+26), (x+18, y0+23), (x+10, y0+18), (x+4, y0+20), (x, y0+24), (x-4, y0+20), (x-10, y0+18), (x-18, y0+23), (x-27, y0+26), (x-33, y0+22), (x-41, y0+24)]
rl = np.clip(c.poly(np.vstack([curve(top, False, 8), curve(bot, False, 8)])), 0, 1); c.mul(c.blur(c.shift(rl, 3, 4), 2.5), .45)
car = folds([[(x+s*5, y0+4), (x+s*12, y0+7), (x+s*18, y0+13), (x+s*26, y0+11), (x+s*32, y0+13)] for s in (-1, 1)]+[[(x+s*30, y0+7), (x+s*24, y0+17), (x+s*16, y0+15)] for s in (-1, 1)], 2.2, 2)+folds([[(x, y0-7), (x, y0+15)]], 3, 1.6)+c.bump(x, y0+2, 4, 4, 2)
c.solid(rl, OAK, L, 4, bump=car+c.noise(.8, 6)*.6)
for s in (-1, 1):
    po = np.maximum.reduce([c.stroke([(x+s*42, y0-1), (x+s*42, y0+70)], 9, False), c.ellipse(x+s*42, y0-8, 4, 5), c.stroke([(x+s*42, y0-3), (x+s*42, y0-2)], 10.5, False), c.stroke([(x+s*42, y0+30, 11), (x+s*42, y0+33, 11)], smooth=False)]); c.mul(c.blur(c.shift(po, 3, 2), 2), .5); c.solid(po, OAK, L, 4, bump=c.noise(6, .8)*.7)
lo = c.poly([(x-41, y0+44), (x-20, y0+46), (x, y0+42), (x+20, y0+46), (x+41, y0+44), (x+41, y0+62), (x-41, y0+62)]); c.mul(c.blur(c.shift(lo, 2, 3), 2), .5); c.solid(lo, OAK, L, 4, bump=c.noise(.8, 6)*.7)
c.mul(np.clip((c.Y-190)/60, 0, 1), .7)
c.save("sixcorneas", colors=112, dither=.009)
