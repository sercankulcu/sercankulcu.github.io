"""The Sugar Sphinx (1933) uzerine: Gala arkadan, desenli ceketi ve kirmizi etegiyle bir kayada oturur; uzakta iki servi, dua eden cift ve el arabasi, ustte kocaman altin bulut."""
import numpy as np
from kit import Canvas, SS, curve, rgb
from figure import Fig, V, folds
c = Canvas(220, 276, seed=21); H = 206.; L = (.72, -.42, .52); X, Y = c.X, c.Y
# ---- gok: ustte koyu mavi, altinda altin bulut ----
q1, q2, q3 = c.noise(26, 30), c.noise(24, 30), c.noise(9, 13); wx = X+(q1-.5)*90+(q3-.5)*16; wy = Y+(q2-.5)*70+(q3-.5)*18
c.fill(np.ones_like(X), c.ramp(Y/90, [(0, "#0d2a4c"), (.45, "#1b4f7c"), (.8, "#3f83a8"), (1, "#79a9ae")]))
edge = 58-34*np.exp(-((X-168)/52)**2)-10*np.exp(-((X-96)/30)**2)+10*np.sin(X/31+1)*.4  # bulutun ust kiyisi
soft = 3+9*np.clip((X-60)/160, 0, 1); t = (wy*.35+Y*.65-edge); body = 1/(1+np.exp(-t/soft)); rim = np.exp(-((t-1)/(2.4*soft))**2)
g = np.exp(-((wx-118)/74)**2-((wy-168)/52)**2)+.42*np.exp(-((wx-160)/36)**2-((wy-86)/22)**2)+.25*np.exp(-((wx-54)/26)**2-((wy-120)/18)**2)
g = np.clip(g*.95+(c.noise(10, 16)-.5)*.34+(c.noise(4, 9)-.5)*.12+(c.noise(.7, 9)-.5)*.045+.08, 0, 1)
gold = c.ramp(g, [(0, "#6e3a14"), (.2, "#a4591a"), (.42, "#cf7d1c"), (.65, "#eda526"), (.85, "#fccb3f"), (1, "#ffe98a")])
c.fill(body, gold); c.fill(rim, "#8b8a62", .55)
gr = np.exp(-((wx-206)/40)**2-((wy-150)/13)**2)+.8*np.exp(-((wx-14)/46)**2-((wy-186)/8)**2)+.6*np.exp(-((wx-196)/52)**2-((wy-196)/5)**2); c.fill(np.clip(gr*(.7+.6*c.noise(1.2, 20)), 0, 1), "#7d7d63", .62)
c.fill(np.exp(-((Y-H)/9)**2-((X-120)/80)**2), "#ffe66e", .8)
# ---- ova ----
f = Y >= H; d = np.clip((Y-H)/(276-H), 0, 1)
c.vgrad(H, 276, [(0, "#e8ab36"), (.06, "#c4822c"), (.2, "#9c5a20"), (.55, "#7a3f17"), (1, "#4c260f")])
c.px *= 1+(((c.noise(.5, 3)-.5)*.26*(.4+d)+(c.noise(1.6, 16)-.5)*.42)*f)[..., None]
c.fill(np.exp(-((X-126)/46)**2)*np.exp(-((Y-H)/16)**2)*f, "#ffc64a", .5)
hl = [(150, 206.4), (160, 204.8), (168, 204.2), (176, 202.6), (184, 203.6), (193, 201.8), (203, 203.6), (212, 203), (226, 205), (226, 206.6)]
c.fill(c.poly(hl), "#cbbf95"); c.fill(c.poly([(176, 206.4), (184, 203.6), (193, 201.8), (196, 204), (190, 206.4)]), "#8f8a72", .8)
# ---- servilerle cevrili duvar, cift, el arabasi ----
def cyp(x, y, h, w):
    a = np.linspace(0, 1, 22); r = w*np.sin(np.pi*a**.72)**.8; k = lambda s: [(x+s*(q+np.random.default_rng(int(x+s*9+20)).uniform(-.5, .5, 22)[i]*.8), y-h*a[i]) for i, q in enumerate(r)]
    m = c.poly(k(-1)+k(1)[::-1]); c.mul(c.blur(c.poly([(x-1.5, y-.4), (x+2, y+.8), (x-h*.95, y+4.6), (x-h*1.05, y+3.4)]), .5), .42)
    c.solid(m, [(0, "#0c100b"), (.5, "#20281a"), (.8, "#4a4524"), (1, "#8a7034")], L, w*1.5, bump=c.noise(2.4, 1)*1.2); c.fill(c.stroke([(x, y-1), (x, y+.5)], 1.2), "#241509")
cyp(178, 224, 31, 3.6)
wl = c.poly([(152, 222), (176, 221.4), (176, 224.6), (152, 225.4)]); c.mul(c.blur(c.shift(wl, -4, 2.4), .6), .5); c.fill(wl, c.ramp((X-150)/28, [(0, "#8a5524"), (1, "#c98b3e")])); c.fill(c.stroke([(152, 222), (176, 221.4)], .7, False), "#f0be64")
cyp(150, 226.5, 23, 3)
def person(x, y, s, woman):
    c.mul(c.blur(c.poly([(x-1, y), (x+1.4, y), (x-s*.9, y+3)]), .3), .45)
    if woman: m = np.maximum.reduce([c.poly([(x-.13*s, y-.66*s), (x+.10*s, y-.68*s), (x+.23*s, y), (x-.25*s, y)]), c.ellipse(x-.1*s, y-.8*s, .115*s, .12*s), c.stroke([(x, y-.6*s), (x-.2*s, y-.52*s), (x-.17*s, y-.62*s)], .12*s)])
    else: m = np.maximum.reduce([c.poly([(x-.13*s, y-.72*s), (x+.14*s, y-.72*s), (x+.13*s, y-.36*s), (x-.12*s, y-.36*s)]), c.stroke([(x-.06*s, y-.4*s), (x-.08*s, y)], .13*s), c.stroke([(x+.07*s, y-.4*s), (x+.09*s, y)], .13*s), c.ellipse(x+.05*s, y-.84*s, .11*s, .12*s), c.stroke([(x-.02*s, y-.62*s), (x+.18*s, y-.5*s), (x+.12*s, y-.6*s)], .1*s)])
    c.fill(m, "#24120a"); c.fill(m*(1-c.shift(m, -.7, 0)), "#e0943c", .8)
person(157.6, 231.4, 14, False); person(168.6, 232, 13.2, True)
c.fill(np.maximum.reduce([c.poly([(171.6, 226), (178, 225.4), (176.6, 228.4), (172.6, 228.4)]), c.stroke([(177, 227), (182.6, 225)], .6, False), c.stroke([(177.6, 227.6), (178.2, 230.6)], .6, False), c.ellipse(171.6, 229.4, 1.4, 1.4)]), "#2a150a")
# ---- kaya cikinti ----
RK = [(0, "#120a06"), (.35, "#3a2010"), (.6, "#7a4a20"), (.82, "#c98d3e"), (1, "#ffdc88")]
rk = [(-6, 252), (12, 247), (30, 249), (46, 246), (66, 247), (88, 246), (104, 248), (116, 252), (122, 258), (138, 262), (148, 269), (152, 282), (-6, 282)]
m = np.clip((c.blur(c.poly(rk), .5)+(c.noise(1.4, 2)-.5)*.35-.5)*6+.5, 0, 1); c.mul(c.blur(c.shift(m, -2, -1.4), 1.5)*(1-m), .6)
z = c.noise(5, 9)*16+c.noise(1.6, 4)*6+c.noise(.7, 1)*1.6; v = np.clip(c.light(z, L)*.75+.02+.18*np.clip((X-60)/60, 0, 1)-.26*np.clip((Y-262)/14, 0, 1), 0, 1); c.fill(m, c.ramp(v, RK))
# ---- Gala, arkadan ----
bx, by = 74, 250; c.mul(c.blur(c.ellipse(bx-10, by+1, 32, 5), 2)*m, .25)
fg = Fig(c, L); h = 132
fg.mat("skirt", [(0, "#3a0a08"), (.35, "#8c1d14"), (.65, "#cf3a22"), (1, "#ff8d55")], fold=lambda p: folds(p, 7, .55, (.25, 1, .1), 4))
fg.group(6); fg.bone(V(bx-16, by-3, 4), V(bx+20, by-3, 4), [4, 6, 6, 4], "skirt")
fg.ball(V(bx, by-9, 0), (17.5, 11, 13), "skirt"); fg.ball(V(bx+1, by-4.5, 3), (21, 6.6, 12), "skirt", rot=-2)
fg.bone(V(bx+8, by-6, -4), V(bx+30, by-3, -9), [8.4, 7, 4.2], "skirt"); fg.bone(V(bx-8, by-6, -4), V(bx-25, by-2.4, -4), [8.4, 6, 3], "skirt")
sk = fg.draw()
J = Fig(c, L); J.mat("coat", [(0, "#3b3430"), (.35, "#857b72"), (.65, "#cfc6b8"), (1, "#ffffff")], fold=lambda p: folds(p, 9, .32, (.5, .6, .2), 2.4))
J.group(5); J.bone(V(bx, by-15, 0), V(bx+.5, by-46, -1), [12.6, 12, 13, 14.6, 15, 12.5], "coat", flat=((0, 0, 1), .68))
J.bone(V(bx-12, by-48, -1), V(bx+12.5, by-48.4, -1), [6, 7, 7, 6], "coat"); J.k = 2.2
for s, e, w in ((-1, V(bx-20.5, by-29, 2), V(bx-14, by-14.5, 9)), (1, V(bx+21, by-29.6, 1), V(bx+16.5, by-14, -7))):
    a = V(bx+s*14.2, by-46.6, 0); J.group(1.8) if s > 0 else None
    J.bone(a, e, [6.4, 6.4, 5.6, 5], "coat"); J.bone(e, w, [5, 5, 4.2, 3.6], "coat")
jm = J.draw()
# desen: govdenin yuvarlakligini izleyen seritler, icinde zikzak
u = np.clip((X-bx)/(15.5+.0*Y), -1.25, 1.25); a = np.arcsin(np.clip(u, -.98, .98)); w = Y+2.6*np.cos(a)*1.5; band = a/1.37*3.5
zz = lambda per, amp: ((w+amp*abs(((X-bx)/2.6) % 2-1)) % per)/per
col = np.ones_like(c.px)*rgb("#eadcc0"); blk = zz(4.2, 3) < .5; col[blk] = rgb("#2e2c38")
def bnd(lo, hi, co, co2, per, amp):
    k = (band > lo) & (band < hi); col[k] = rgb(co); k &= zz(per, amp) < .28; col[k] = rgb(co2)
bnd(-.52, .52, "#ffd044", "#cf8420", 3.4, 1.6); bnd(.52, .95, "#2b2a35", "#2b2a35", 3, 1); bnd(-.95, -.52, "#2b2a35", "#2b2a35", 3, 1); bnd(.95, 1.62, "#dd6a48", "#8c2f24", 3.4, 2); bnd(-1.62, -.95, "#dd6a48", "#8c2f24", 3.4, 2)
bnd(2.35, 2.8, "#5d8f98", "#2f5a66", 3.4, 2); bnd(-2.8, -2.35, "#5d8f98", "#2f5a66", 3.4, 2)
lum = c.px.mean(-1, keepdims=True); warm = np.array([1.06, .98, .84]); c.fill(jm, np.clip(col*(lum**.8*1.12-.04)*warm+np.clip(lum-.8, 0, 1)*.4, 0, 1))
# boyun, bas, sac
B = Fig(c, L); B.mat("skin", [(0, "#4a2213"), (.5, "#b8703f"), (1, "#ffd69a")]); B.bone(V(bx+.5, by-50, -1), V(bx+.8, by-60, -1), [4.6, 4.2, 4.4], "skin"); B.draw()
K = Fig(c, L); K.mat("coat", [(0, "#3a2a20"), (.6, "#cbb68a"), (1, "#fff3cf")]); K.bone(V(bx-6, by-53, 1), V(bx+7, by-53.4, 1), [2, 2.6, 2.6, 2], "coat", bow=(0, 1.6, 0)); K.draw()
hd = Fig(c, L); hx, hy = bx+1.2, by-67
hd.mat("hair", [(0, "#1e0f07"), (.35, "#5b3214"), (.65, "#a4642a"), (.88, "#e0a04a"), (1, "#ffdf92")], fold=lambda p: folds(p, 2.3, .34, (.06, 1, 0), 8))
hd.k = 4; hd.ball(V(hx, hy, 0), (9.6, 10.4, 10), "hair"); hd.ball(V(hx-.3, hy+6.4, .6), (10.6, 7, 9), "hair"); hd.bone(V(hx-7.6, hy+9, 1), V(hx+7.4, hy+9.2, 1), [3.2, 3.8, 3.8, 3.2], "hair", bow=(0, 1.4, 0)); hm = hd.draw()
al = np.clip(sk+jm+hm, 0, 1); c.fill(np.clip(al-c.shift(al, -1.1, .2), 0, 1), "#ffd873", .7)
c.save("sugarsphinx")
