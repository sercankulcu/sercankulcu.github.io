"""The Space Elephant (mucevher, 1961) uzerine: ince bacakli altin fil, sirtinda akuamarin dikilitas ve saat, altinda ham kristal."""
import numpy as np
from PIL import Image
from kit import Canvas, SS, STEP, OUT, curve
W, H = 200, 288
c = Canvas(W, H, seed=13); L = np.array([-.58, -.58, .57]); L /= np.linalg.norm(L); one = np.ones_like(c.X); rng = np.random.default_rng(12)
def sol(m, stops, r=6, bump=None, alpha=1.):
    ys, xs = np.where(m > 0)
    if len(ys) == 0: return
    p = 10; b = np.s_[max(ys.min()-p, 0):ys.max()+p, max(xs.min()-p, 0):xs.max()+p]; t = object.__new__(Canvas); t.px = c.px[b]
    t.solid(m[b], stops, L, r, None if bump is None else bump[b], alpha); c.px[b] = t.px
# ---- vitrin: koyu kadife, yumusak isik ----
gl = np.exp(-((c.X-86)/88)**2-((c.Y-104)/116)**2)
c.fill(one, c.ramp(np.clip(gl+(c.noise(16, 16)-.5)*.08, 0, 1), [(0, "#07080d"), (.4, "#141724"), (.75, "#2a2c40"), (1, "#454358")]))
fl = c.Y > 244; c.fill(fl.astype(float), c.ramp(np.clip(np.exp(-((c.X-90)/90)**2-((c.Y-256)/22)**2), 0, 1), [(0, "#08080c"), (.6, "#1f1e2b"), (1, "#3b3848")])); c.fill(c.blur(c.stroke([(-4, 244), (204, 244)], 1, False), .8), "#4b4a5c", .4)

# ---- ham akuamarin: kirik yuzeyli kutle ----
AQ = [(0, "#062a34"), (.22, "#0f5664"), (.45, "#2f93a0"), (.66, "#76cbd0"), (.84, "#c4f1ec"), (1, "#ffffff")]
c.fill(c.blur(c.ellipse(108, 270, 84, 9), 3), "#020305", .9); c.fill(c.blur(c.ellipse(140, 274, 46, 5), 3), "#3fa6b0", .35)
def prism(x, y, w, h, lean, sd, flat=True, dim=0.):
    """Altigen akuamarin sutunu: (x, y) ust yuzun ortasi, h boyu; yan yuzler boyuna cizgili."""
    r = np.random.default_rng(sd); a0 = r.uniform(0, np.pi/3); A = a0+np.arange(6)*np.pi/3; q = r.uniform(.86, 1.14, 6); ring = lambda cx, cy, e=1.: [(cx+np.cos(a)*w/2*k*e, cy+np.sin(a)*w/2*.34*k*e) for a, k in zip(A, q)]
    bx, by = x-lean*h, y+h; up, dn = ring(x, y), ring(bx, by, 1.12); hull = np.zeros_like(c.X); u = ((c.X-x)+(c.Y-y)*lean)/w
    st = .5+.22*np.sin(u*31+sd)+.16*np.sin(u*67+sd*2)+.12*np.sin(u*13); mur = c.noise(4, 3)
    if not flat: tip = (x+r.uniform(-.12, .12)*w+lean*w*.6, y-w*r.uniform(.45, .7))
    for i in np.argsort([np.sin(a+np.pi/6) for a in A]):
        j = (i+1) % 6; m = A[i]+np.pi/6
        if np.sin(m) < -.05: continue
        f = c.poly([up[i], up[j], dn[j], dn[i]]); hull = np.maximum(hull, f); v = .46-.38*np.cos(m)*(.6+.4*np.sin(m))+.05*np.sin(m)
        t = v+(st-.5)*.20+(mur-.5)*.42-np.clip((c.Y-y)/h, 0, 1)*.16-dim+.10*np.exp(-((c.Y-y-h*.55)/(h*.18))**2); c.fill(f, c.ramp(np.clip(t, 0, 1), AQ))
        c.fill(c.stroke([up[i], dn[i]], .6, False)*np.clip(1.2-(c.Y-y)/h*1.3, 0, 1), "#d9fbf6", .55*(1-dim*2))
    if flat:
        f = c.poly(up); c.fill(f, c.ramp(np.clip(.84-dim+(mur-.5)*.4-(c.X-x)/w*.18, 0, 1), AQ)); c.fill(c.stroke(up+[up[0]], .6, False), "#f2fffd", .75)
    else:
        for i in range(6):
            j = (i+1) % 6; m = A[i]+np.pi/6
            if np.sin(m) < -.05: continue
            f = c.poly([up[i], up[j], tip]); c.fill(f, c.ramp(np.clip(.60-.36*np.cos(m)-dim+(mur-.5)*.3, 0, 1), AQ)); c.fill(c.stroke([up[i], tip], .6, False), "#eafffb", .6)
# arka sira koyu, on sira parlak; dort duz ustlu sutun ayaklarin altinda
FT = [(143.1, 219), (55, 231), (104, 219.4), (88.3, 222.4)]
for i, (x, y, w, h, l, fl2, d) in enumerate(((72, 222, 20, 44, -.10, False, .16), (122, 214, 22, 52, .06, False, .16), (160, 224, 20, 44, .20, False, .14), (36, 240, 18, 32, -.28, False, .12), (104, 219.6, 26, 48, .02, True, .06), (88, 222.6, 24, 46, -.04, True, .02), (143, 219.4, 26, 50, .10, True, .02),
        (55, 231.4, 26, 40, -.12, True, 0), (172, 238, 20, 34, .30, False, .04), (120, 232, 22, 40, .08, False, .02), (72, 238, 20, 34, -.08, False, 0), (28, 254, 18, 22, -.42, False, 0), (156, 246, 24, 30, .20, True, 0), (100, 243, 24, 32, 0, False, 0), (184, 256, 16, 20, .45, False, .02), (134, 250, 20, 26, .10, False, 0), (48, 254, 22, 22, -.20, True, 0), (82, 256, 20, 22, -.06, True, 0), (114, 259, 18, 18, .05, True, 0), (168, 263, 18, 14, .24, False, 0), (64, 264, 16, 13, -.16, False, 0), (148, 266, 16, 11, .10, False, 0))):
    prism(x, y, w, h, l, 40+i, fl2, d)
for x, y, r in ((78, 250, 14), (126, 246, 16), (104, 262, 12)): c.fill(c.blur(c.ellipse(x, y, r, r*.6), 5), "#a8f4ee", .22)
c.mul(c.blur(c.poly([(20, 282), (30, 272), (100, 278), (180, 273), (194, 282)]), 2), .5)

# ---- altin fil ----
GO = [(0, "#1f0d02"), (.18, "#5a300a"), (.36, "#a86a1a"), (.52, "#e2a93e"), (.60, "#f6d376"), (.66, "#c98c2c"), (.80, "#f0bf55"), (.92, "#ffeeb0"), (1, "#fffdf0")]
GD = [(0, "#140802"), (.4, "#4a2708"), (.7, "#8f5a18"), (1, "#e0a848")]
cx, cy, k = 100, 112, .98
T = lambda p: [(cx-q[0]*k, cy+q[1]*k)+tuple(w*k for w in q[2:]) for q in p]   # saga bakar
def leg(x0, y0, xf, g, bow, dark):
    n = 7; ys = np.linspace(y0, g, n); f = (ys-y0)/(g-y0); xs = x0+(xf-x0)*f+bow*np.sin(f*np.pi)+np.array([0, .4, -1.2, 1.4, -1.2, .8, 0]); w = [11, 5.6, 3, 2.3, 2, 1.8, 1.9]
    fx, fy = T([(xf, g)])[0]; c.fill(c.blur(c.ellipse(fx+4, fy+1, 7, 2), .8), "#04222a", .6)
    m = c.stroke(T(list(zip(xs, ys, w))))
    for x, y in list(zip(xs, ys))[2:6]: m = np.maximum(m, c.ellipse(*T([(x, y)])[0], 2.5*k, 2.9*k))
    m = np.maximum(m, c.poly(T([(xf-1.3, g-4), (xf+1.3, g-4), (xf+3.4, g+1), (xf-3.6, g+1)]))); sol(m, GD if dark else GO, 2.6)
leg(-10, 8, -4, 109, -3, True); leg(20, 8, 12, 112, 3, True)
body = c.poly(T([(-30, -22), (-36, -14), (-38, -4), (-34, 4), (-25, 7), (-19, 12), (-6, 16), (8, 16), (20, 14), (29, 13), (35, 5), (36, -6), (31, -17), (19, -23), (5, -24), (-8, -20), (-16, -19), (-23, -25)]), True)
wr = c.noise(3, 3)*1.1+c.noise(6, 5)*2.6; ch = np.sin((c.X*.9+c.Y*.5)*1.5+2*np.sin(c.Y*.12))*.12
leg(-20, 10, -44, 108, 2, False); leg(28, 10, 46, 121, -4, False)
sol(c.stroke(T([(34, -8, 2.6), (41, -2, 1.8), (43, 9, 1.4), (47, 17, 1.6), (48, 21, 2.8)])), GO, 1.6)
tr = c.stroke(T([(-35, -7, 12), (-43, 1, 9.4), (-52, 3, 7.6), (-60, -3, 6.2), (-64, -13, 5), (-62, -23, 4), (-56, -28, 3)])); u = np.hypot(c.X-(cx+48*k), c.Y-(cy-20*k)); ring = np.sin(np.arctan2(c.Y-(cy-18*k), c.X-(cx+46*k))*34)*.30
bb = wr+ch+c.bump(*T([(-30, -15)])[0], 7, 7, 5)+c.bump(*T([(26, 0)])[0], 9, 13, 5)+c.bump(*T([(-17, 5)])[0], 7, 9, 4)+c.bump(*T([(4, 4)])[0], 16, 11, 4)
sol(np.maximum(body, tr), GO, 11, bb+ring*(c.X > cx+38*k))
c.fill(c.stroke(T([(-39, 5.4, .6), (-34, 6, 1.3), (-28, 3.6, .5)])), "#2a1403", .85); sol(c.stroke(T([(-34, 3, 3), (-41, 9, 2.2), (-49, 10, .8)])), [(0, "#6f6a70"), (.5, "#d8d6d8"), (1, "#ffffff")], 1.4)
ex, ey = T([(-32, -8)])[0]; c.fill(c.ellipse(ex, ey, 2.6, 2), "#2a1403", .7); sol(c.ellipse(ex, ey, 1.7, 1.5), [(0, "#3f0410"), (.6, "#c2142c"), (1, "#ffb0a8")], 1.2); c.fill(c.ellipse(ex-.5, ey-.5, .45, .45), "#ffffff")
ear = c.poly(T([(-24, -20), (-15, -22), (-7, -16), (-4, -5), (-8, 6), (-14, 13), (-19, 7), (-24, -2), (-26, -11)]), True); c.mul(c.blur(c.shift(ear, 1.6, 2.4), 1.2)*body, .32); sol(ear, GO, 2.4, wr*.8+c.bump(*T([(-15, -4)])[0], 5, 9, -3.6)+c.bump(*T([(-20, -13)])[0], 4, 5, 2)+np.sin(np.arctan2(c.Y-T([(-24, -16)])[0][1], c.X-T([(-24, -16)])[0][0])*15)*.45); c.fill(c.stroke(T([(-24, -20), (-15, -22), (-7, -16), (-4, -5), (-8, 6), (-14, 13), (-19, 7), (-24, -2)]), .6), "#ffe9a6", .6)

# ---- eyer ortusu: zumrut, yakut, elmas ----
EM = [(0, "#02180e"), (.35, "#0a5a36"), (.6, "#1fa765"), (.82, "#83e8b2"), (1, "#ffffff")]; RU = [(0, "#2a0208"), (.4, "#94101f"), (.68, "#e0323c"), (.88, "#ff9c94"), (1, "#ffffff")]; DI = [(0, "#5d6a7c"), (.4, "#b4c4d4"), (.7, "#f2f8ff"), (1, "#ffffff")]
cl = c.poly(T([(-4, -21.6), (6, -25.4), (18, -24.4), (26, -20.4), (27, -4), (24, 8), (11, 11.4), (-2, 8), (-4, -6)]), True); c.mul(c.blur(c.shift(cl, 1.4, 2), 1), .5); sol(cl, [(0, "#3a1d05"), (.5, "#a86c1c"), (.8, "#ecc05a"), (1, "#fff7d0")], 4, c.noise(3, 3)*.9)
def gem(x, y, r, st, sq=0):
    x, y = T([(x, y)])[0]; c.mul(c.blur(c.ellipse(x+.7, y+.9, r+.9, r+.9), .4), .5); sol(c.ellipse(x, y, r+.75, r+.75), GO, 1)
    p = [(x+np.cos(a)*r*(1.12 if sq else 1), y+np.sin(a)*r*(1.12 if sq else 1)) for a in np.linspace(0, 2*np.pi, 5 if sq else 9)[:-1]+(np.pi/4 if sq else .2)]; m = c.poly(p); sol(m, st, r, c.bump(x, y, r*.5, r*.5, -.5)); q = c.poly([(x+(a-x)*.5, y+(b-y)*.5) for a, b in p]); c.fill(q, c.ramp(one*.62, st), .55); c.fill(c.ellipse(x-r*.4, y-r*.45, r*.26, r*.2), "#ffffff", .95)
for i, (x, y) in enumerate(((-.4, 6.4), (5.2, 8.6), (11, 9.2), (16.8, 8.4), (22.4, 6.4))): gem(x, y, 2.05, (RU, EM)[i % 2])
for i, y in enumerate((-15, -9.6, -4.4, .6)): gem(-1, y, 1.9, (EM, RU)[i % 2]); gem(24, y+.6, 1.9, (EM, RU)[i % 2])
for i, (x, y) in enumerate(((4, -19), (18.4, -18.6))): gem(x, y, 1.9, DI)
# saat: ortunun ortasinda, kucuk kadran
wx, wy = T([(11.4, -6.4)])[0]; c.mul(c.blur(c.ellipse(wx+1, wy+1.6, 11, 11), .8), .5); sol(c.ellipse(wx, wy, 10.4, 10.4), GO, 2.2); c.fill(c.ellipse(wx, wy, 8.4, 8.4), "#4a2a0a"); c.fill(c.ellipse(wx, wy, 7.9, 7.9), c.ramp(np.clip(np.hypot(c.X-wx+3, c.Y-wy+3)/12, 0, 1), [(0, "#ffffff"), (.6, "#efe9da"), (1, "#b9ad95")]))
for i in range(12): a = i*np.pi/6; r0 = 5.4 if i % 3 == 0 else 6.1; c.fill(c.stroke([(wx+np.sin(a)*r0, wy-np.cos(a)*r0), (wx+np.sin(a)*7.1, wy-np.cos(a)*7.1)], .95 if i % 3 == 0 else .6, False), "#2a1a10")
for a, r, w in ((-1.0, 3.9, 1.25), (.62, 5.9, .85)): c.fill(c.stroke([(wx-np.sin(a)*1.2, wy+np.cos(a)*1.2), (wx+np.sin(a)*r, wy-np.cos(a)*r)], w, False), "#10131f")
c.fill(c.ellipse(wx, wy, .9, .9), "#c98c2c"); c.fill(c.blur(c.poly([(wx-5.6, wy-3), (wx-2.6, wy-6), (wx-.4, wy-6), (wx-5.4, wy-.6)]), .3), "#ffffff", .35)

# ---- akuamarin dikilitas ----
bx, by = T([(11, -25.5)])[0]
pl = c.poly([(bx-12, by-4), (bx+12, by-3), (bx+13, by+2.6), (bx, by+4.4), (bx-13, by+1.6)]); c.mul(c.blur(c.shift(pl, 1, 2.4), 1), .45); sol(pl, GO, 2.4); c.fill(c.stroke([(bx-12, by-4), (bx+12, by-3)], .7, False), "#fff3c0", .8)
for i in range(5): sol(c.ellipse(bx-9+i*4.5, by+.4+.5*(i-2 == 0), 1.7, 1.7), (EM, RU)[i % 2], 1.2)
tp = 30; A, B, C = (bx-9.4, by-4.6), (bx-2.4, by-3.2), (bx+9.4, by-4.4); a, b, d = (bx-6, tp), (bx-1.6, tp+1), (bx+6, tp+.2); ap = (bx-.4, tp-13)
c.fill(c.blur(c.poly([A, C, d, ap, a]), 5), "#6fd6dc", .30)
left, right = c.poly([A, B, b, a]), c.poly([B, C, d, b]); st = c.noise(9, .7); s2 = c.noise(1.2, 1.4); yy = np.clip((c.Y-tp)/(by-tp), 0, 1)
c.fill(left, c.ramp(np.clip(.60+(st-.5)*.45+.20*np.sin(yy*9)*.6+.12*(1-yy), 0, 1), AQ)); c.fill(right, c.ramp(np.clip(.26+(st-.5)*.45+.22*yy+(s2 > .76)*.12, 0, 1), AQ))
# ic kirilmalar
for y0, y1, v in ((.16, .30, .85), (.44, .52, .7), (.70, .86, .9)):
    p = lambda t, q: (np.interp(t, (0, 1), (a[0], A[0]))*(1-q)+np.interp(t, (0, 1), (d[0], C[0]))*q, tp+(by-4-tp)*t); m = c.poly([p(y0, .42), p(y0+.05, .95), p(y1, .80), p(y1-.02, .46)]); c.fill(m*right, c.ramp(one*v, AQ), .42); m = c.poly([p(y0+.08, .05), p(y0+.02, .26), p(y1+.04, .30), p(y1+.02, .08)]); c.fill(m*left, "#ffffff", .30)
c.fill(c.poly([a, b, ap]), "#e6fffb"); c.fill(c.poly([b, d, ap]), c.ramp(np.clip((c.X-b[0])/9, 0, 1), [(0, "#7fd2d6"), (1, "#256f7c")]))
for p in ([A, a, ap], [B, b, ap], [C, d, ap], [a, b, d]): c.fill(c.stroke(p, .7, False), "#f4fffd", .8)
for x, y, r in ((ap[0]-.4, ap[1]+3, 6), (a[0]+.6, tp+14, 4), (wx+7.4, wy-7.6, 4), (52, 232, 5), (146, 226, 4.4)):
    c.fill(np.maximum(c.poly([(x-r, y), (x, y-.55), (x+r, y), (x, y+.55)]), c.poly([(x, y-r), (x+.55, y), (x, y+r), (x-.55, y)])), "#ffffff", .92)
# yansiyan mavi isik karin altina
c.fill(c.blur(c.ellipse(cx, cy+12, 24, 5), 2)*body, "#7fe0e0", .22)
c.save("spaceelephant")
# yakut ve zumrut cok kucuk: palette kaybolmasin diye kendi renkleri eklenir
f = OUT+"/spaceelephant.png"; im = Image.open(f); a = np.array(im); h, w = c.H//STEP, c.W//STEP; z = a.shape[0]//h
q = c.px[:h*STEP, :w*STEP].reshape(h, STEP, w, STEP, 3).mean((1, 3)); R, G, B = q[..., 0], q[..., 1], q[..., 2]; pal = im.getpalette()[:112*3]; n = 112; small = a[::z, ::z].copy()
for m in ((R > .30) & (G < R*.55) & (B < R*.60), (G > .22) & (R < G*.62) & (B < G*.80)):
    for lo, hi in ((0, .45), (.45, .62), (.62, .8), (.8, 1.1)):
        k = m & (np.maximum(R, G) >= lo) & (np.maximum(R, G) < hi)
        if k.any(): pal += [int(v*255) for v in q[k].mean(0)]; small[k] = n; n += 1
o = Image.fromarray(small.repeat(z, 0).repeat(z, 1), "P"); o.putpalette(pal); o.save(f, optimize=True)
