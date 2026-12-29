"""Sun Table (1935-36) uzerine: colde karo doseme, kahve masasi, uc bardak, bir madeni para, cocuk golgesi, deve."""
import numpy as np
from kit import Canvas, SS, curve
c = Canvas(204, 262, seed=31); L = np.array([.62, -.55, .56]); L /= np.linalg.norm(L); H = 92
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
# ---- gok: soluk, ufukta parlak ----
c.vgrad(0, H, [(0, "#7fabc4"), (.35, "#a9c6cc"), (.7, "#dbdfca"), (1, "#f8edc6")])
st = c.noise(2.2, 34); c.fill(sm((st-.58)*5)*(c.Y < H-10)*np.clip(1-c.Y/H*.6, 0, 1), "#fbf5e2", .55)
# ---- kum ----
c.vgrad(H, 262, [(0, "#f3e3b8"), (.12, "#ecd3a0"), (.35, "#dcb880"), (1, "#b98d58")])
for pts, a, b in (([(0, 86), (24, 82), (52, 87), (84, 90), (120, 88), (160, 83), (186, 85), (204, 81)], "#c9bfa6", "#eadbb4"),
                  ([(0, 95), (30, 93), (62, 97), (104, 99), (146, 96), (180, 92), (204, 94)], "#f6e8c0", "#e2c590")):
    m = c.poly(list(curve(pts))+[(204, 112), (0, 112)]); y0 = min(p[1] for p in pts); c.fill(m*np.clip((112-c.Y)/8, 0, 1), c.ramp((c.Y-y0)/18, [(0, a), (1, b)]))
Z = 60/np.maximum(c.Y-H+1.5, .5)
rip = np.sin(Z*46+(c.noise(6, 20)-.5)*26+(c.X-100)*Z*.05); c.px *= 1+(rip*.030*sm((c.Y-H-6)/14)+(c.noise(.5, 3)-.5)*.10*(c.Y > H))[..., None]

# ---- deve: orta uzaklikta, golgesi sola duser ----
def camel(cx, cy, k, paint=True, sh=0.):
    T = lambda p: [(cx+q[0]*k, cy+q[1]*k)+tuple(w*k for w in q[2:]) for q in p]
    S = lambda p: c.stroke(T(p)); COAT = [(0, "#4b3019"), (.35, "#8d6236"), (.6, "#c0915a"), (.85, "#ecca92"), (1, "#fff0c8")]; DARK = [(0, "#35210f"), (.6, "#7a5430"), (1, "#a87d4c")]
    far = np.maximum.reduce([S([(-5, -20, 4), (-4.4, -11, 2.2), (-5.2, -1, 1.5), (-6.2, -.4, 1.8)]), S([(13, -21, 5), (15, -13, 2.6), (13.4, -7, 1.6), (13.6, -1, 1.5), (12.5, -.4, 1.8)])])
    c.solid(far, DARK, L, 2*k)
    body = c.poly(T([(-12, -26), (-8, -29), (-3.4, -31), (-1, -35.6), (2.4, -38), (6, -37), (8.6, -33), (11.6, -28.5), (15, -25), (15.5, -20), (12, -17.5), (6, -16.5), (0, -15), (-6, -15.5), (-11, -18.5)]), True)
    neck = S([(-9, -23.5, 9), (-14, -20.5, 6.4), (-18.5, -23, 5), (-20, -29, 4), (-20.4, -34.5, 3.6)])
    head = np.maximum(S([(-20, -36, 4.2), (-23.5, -36.2, 3.8), (-27.6, -34.4, 2.8)]), S([(-18.8, -37.4, 1.2), (-17.4, -39, .8)]))
    near = np.maximum.reduce([S([(-9, -20, 5), (-9.6, -11, 2.4), (-9, -10, 2.6), (-9.2, -1, 1.6), (-10.4, -.4, 2.1)]), S([(11, -21, 8), (12, -14, 4), (10, -8, 2), (10.4, -1, 1.6), (9.2, -.4, 2.1)])])
    b = c.bump(*T([(3, -31)])[0], 5*k, 6*k, 3*k)+c.bump(*T([(-1, -22)])[0], 9*k, 5*k, 3*k)+c.bump(*T([(11, -22)])[0], 4*k, 6*k, 2*k)
    c.solid(np.maximum.reduce([body, neck, head, near]), COAT, L, 5*k, bump=b)
    c.fill(S([(15.4, -23, 1.2), (17, -17, .9), (16.4, -13, 1.3)]), "#7a5230")
    x, y = T([(-23.4, -36.8)])[0]; c.fill(c.ellipse(x, y, .8*k, .6*k), "#22140a"); c.fill(S([(-28, -33.6, .5), (-25, -34, .6)]), "#4b2d17")
kx, ky, k = 147, 121, 1.0
for x in (-10, -6, 9, 13): c.fill(c.blur(c.stroke([(kx+x, ky, 1.4), (kx+x-20, ky+3.6, 2)], smooth=False), .35), "#9c7850", .6)
c.fill(c.blur(c.poly([(kx-32, ky+2.4), (kx-8, ky+3.4), (kx-14, ky+6.6), (kx-26, ky+7.4), (kx-40, ky+6)], True), .5), "#9c7850", .62)
c.fill(c.blur(c.stroke([(kx-32, ky+5, 3), (kx-47, ky+7, 1.8), (kx-52, ky+8.4, 2.4)]), .5), "#9c7850", .6)
camel(kx, ky, k)

# ---- karo doseme: izgara biraz donuk, uzak kenari kumda biter ----
F = 150.; Zf = F/np.maximum(c.Y-H, 1); Xw = (c.X-102)*Zf/F*1.0; a = np.radians(17)
u = (Xw*np.cos(a)+Zf*np.sin(a))*5.0+20.3; v = (-Xw*np.sin(a)+Zf*np.cos(a))*5.0
edge = 13.0; fl = (v < edge)&(c.Y > H+4); iu, iv = np.floor(u).astype(int), np.floor(v).astype(int); fu, fv = u-iu, v-iv
r = np.random.default_rng(3).random((200, 200)); tone = r[iu % 200, iv % 200]; chk = (iu+iv) % 2
col = c.ramp(np.clip(tone*.55+chk*.0, 0, 1), [(0, "#c06a42"), (.55, "#d98d5e")])*(1-chk[..., None])+c.ramp(tone, [(0, "#e2b384"), (1, "#eec79a")])*chk[..., None]
w = .04; j = (np.minimum(np.minimum(fu, 1-fu), np.minimum(fv, 1-fv)) < w); hi = ((fu < w*2.1)|(fv > 1-w*2.1))&~j
col = np.where(j[..., None], np.array([.60, .47, .36]), col); col = np.where(hi[..., None], col*1.10, col)
col = col*(1+((c.noise(.6, 1.2)-.5)*.13+(c.noise(12, 20)-.5)*.16))[..., None]*(1.05-.22*np.clip((c.Y-150)/112, 0, 1))[..., None]
# dosemenin kalin kenari ve kuma dusen golgesi
em = np.asarray(fl, float); c.fill(c.blur(c.shift(em, 0, -1.6), .8), "#a47c50", .55); c.fill(c.blur(em, .15), np.clip(col, 0, 1))
rim = np.clip(em-c.shift(em, 0, 1), 0, 1); c.fill(rim, "#f7ddb0", .9)

# ---- masa ----
tx, ty, rx, ry, gy = 122, 160, 53, 12.5, 228
SH = "#5e2f28"
sh = c.ellipse(tx-20, gy+4, rx, 14.5); 
for x0, y0 in ((tx-31, gy+5), (tx+33, gy+3), (tx-22, gy-7), (tx+26, gy-8)): sh = np.maximum(sh, c.stroke([(x0, y0, 3), (x0-20, y0+5, 3)], smooth=False))
c.fill(c.blur(sh, .9)*em, SH, .60)
IRON = [(0, "#5c5a60"), (.3, "#98948f"), (.55, "#cfc8b8"), (.8, "#f6eed8"), (1, "#ffffff")]; BACK = [(0, "#4a4650"), (.6, "#8d867e"), (1, "#c9bda6")]
def leg(s, x, y, back):
    """S bicimli dokum ayak: disa kabarir, bilekte incelir, ucta kivrilir."""
    top = ty+8 if not back else ty+4; h = y-top; q = 1 if not back else .82
    p = [(x-s*7, top, 5.5*q), (x+s*1, top+h*.16, 6*q), (x+s*3.5, top+h*.30, 5.2*q), (x-s*.5, top+h*.52, 3.6*q), (x-s*5, top+h*.74, 2.6*q), (x-s*3.4, top+h*.90, 2.5*q), (x+s*2, top+h*.985, 2.9*q), (x+s*6, top+h*.95, 2.4*q), (x+s*5.4, top+h*.89, 1.6*q), (x+s*3.4, top+h*.91, 1.2*q)]
    m = c.stroke(p); c.mul(c.blur(c.ellipse(x, y+.8, 7*q, 1.9), .5), .45); c.solid(m, BACK if back else IRON, L, 2.6)
    if not back:
        c.solid(np.maximum(c.ellipse(x+s*2.8, top+h*.27, 1.9, 3.4, -s*18), c.ellipse(x-s*5, top+h*.72, 2.3, 1.5)), IRON, L, 1.5)
leg(-1, tx-25, gy-9, True); leg(1, tx+27, gy-10, True)
# ayaklari baglayan ince halka
e = np.clip(c.ellipse(tx, gy-22, 25, 5.4)-c.ellipse(tx, gy-22, 23.4, 4), 0, 1); c.solid(e, BACK, L, 1)
leg(-1, tx-32, gy+2, False); leg(1, tx+34, gy, False)
# tablanin alti, kusak ve mermer
ap = np.maximum(c.ellipse(tx, ty+8, rx-7, ry-1.5), c.poly([(tx-rx+7, ty+2), (tx+rx-7, ty+2), (tx+rx-7, ty+8), (tx-rx+7, ty+8)])); un = (c.X-tx)/(rx-7)
c.fill(ap, c.ramp(np.clip(.42+un*.42+.10*np.sin(np.arcsin(np.clip(un, -1, 1))*38), 0, 1), IRON))
top = c.ellipse(tx, ty, rx, ry); side = np.maximum(c.shift(top, 0, 4), np.maximum(c.shift(top, 0, 2), top)); un = (c.X-tx)/rx
c.mul(c.blur(c.shift(top, 0, 6), .6)*ap, .5)
c.fill(side, c.ramp(np.clip(.52+un*.46, 0, 1), [(0, "#8d8590"), (.5, "#cfc6b8"), (1, "#fffaec")])); c.mul(np.clip(c.shift(top, 0, 2)-c.shift(top, 0, 1.4), 0, 1)*(1-top), .75)
vein = 1-np.clip(abs(c.noise(6, 13)-.5)/.022, 0, 1); vn2 = 1-np.clip(abs(c.noise(3, 8)-.47)/.02, 0, 1)
c.fill(top, c.ramp(np.clip(.5+un*.35-(c.Y-ty)/60, 0, 1), [(0, "#dcd9d6"), (.5, "#f3efe4"), (1, "#fffdf4")])); c.fill(top*c.blur(vein, .2), "#9fa3ad", .22); c.fill(top*c.blur(vn2, .2), "#b9b4b4", .18)
c.fill(np.clip(top-c.shift(top, 0, -.7), 0, 1), "#ffffff", .95)

# ---- uc bardak, kasiklari ve para ----
def glass(x, y, s, tilt, fillh):
    T = lambda p: [(x+q[0]*s, y+q[1]*s)+tuple(w*s for w in q[2:]) for q in p]
    c.fill(c.blur(c.poly(T([(-4, -.4), (3, 1.8), (-9, 6), (-22, 7), (-23, 4.4)]), True), .5)*top, "#7e7886", .55); c.fill(c.blur(c.poly(T([(-6, 1.2), (-2, 2), (-12, 5.2), (-16, 4.6)]), True), .6)*top, "#e3b98a", .5)
    g = c.poly(T([(-5.4, -17), (5.4, -17), (4.2, 0), (2, 1.2), (-2, 1.2), (-4.2, 0)])); w = np.clip((c.X-x)/(5*s), -1, 1)
    c.fill(g, "#e8eeea", .42)
    ly = y-fillh*s; k = g*sm((c.Y-ly)*2.2)
    c.fill(k, c.ramp(np.clip(.48+.42*w+.10*np.sin(w*15), 0, 1), [(0, "#5f3a20"), (.45, "#a9703f"), (.8, "#d9a56c"), (1, "#f8d7a2")]))
    c.fill(c.ellipse(x, ly, 4.7*s, 1.3*s), "#e3bd8c"); c.fill(c.ellipse(x+.6*s, ly+.2*s, 3*s, .7*s), "#f4d9b0", .8)
    sp = T([(-1*tilt, -fillh, 1.1), (3.4*tilt, -16.6, 1.1), (6.6*tilt, -22.6, 1.3), (7.4*tilt, -24.2, 1.9)]); c.fill(c.stroke(sp, smooth=False), "#6b7078"); c.fill(c.stroke([(a+.25*s, b-.2*s, d*.55) for a, b, d in sp], smooth=False), "#fbfdfb")
    c.fill(np.clip(c.ellipse(x, y-17*s, 5.4*s, 1.6*s)-c.ellipse(x, y-17*s, 4.8*s, 1.1*s), 0, 1), "#ffffff")
    c.fill(c.stroke(T([(-5.3, -17, .55), (-4.1, 0, .55)]), smooth=False), "#7f7b7c", .8); c.fill(c.stroke(T([(5.3, -17, .55), (4.1, 0, .55)]), smooth=False), "#ffffff", .9)
    c.fill(c.blur(c.stroke(T([(3, -14, 1.1), (2.5, -3, 1)]), smooth=False), .2), "#fffdf2", .85); c.fill(c.stroke(T([(-4, 0, .8), (0, 1.2, .8), (4, 0, .8)])), "#fff6e0", .7)
glass(119, 157, .92, -1, 11.5); glass(150, 161, 1.0, 1, 9); glass(95, 165, 1.06, 1, 12.5)
c.fill(c.blur(c.ellipse(125.6, 168.8, 4.6, 1.5), .3), "#6d6874", .6); c.fill(c.ellipse(127, 168.2, 4.3, 1.75), "#77777c"); c.solid(c.ellipse(127, 167.4, 4.3, 1.75), [(0, "#75767c"), (.5, "#c3c4c4"), (1, "#ffffff")], L, .8); c.fill(c.ellipse(126.8, 167.4, 1.7, .8), "#9b9ca0", .8)

# ---- cocuk: arkadan, isiga karsi kara bir golge ----
bx, by = 33, 243
P = lambda p: [(bx+q[0], by+q[1])+tuple(q[2:]) for q in p]
s1 = [c.stroke(P(q), smooth=False) for q in ([(-6, 0, 6), (-32, 10, 7)], [(7, 0, 6), (-22, 12, 7)])]
c.fill(c.blur(np.maximum.reduce(s1+[c.poly(P([(-24, 4), (-8, 6), (-40, 24), (-60, 20)]))]), .9), "#4a2420", .62)
parts = [c.poly(P([(-13.5, -86), (-8, -90), (-3, -92.6), (3.6, -92.6), (9, -89.6), (14, -85), (14.6, -76), (12.6, -66), (13.6, -52), (14, -47), (4, -45.6), (-6, -46.4), (-13, -48), (-12.4, -58), (-12, -68), (-13.6, -76)]), True),  # gomlek
    c.poly(P([(-12, -50), (13.4, -50), (14.6, -42), (15.4, -31), (3.4, -29.6), (1.2, -39), (-.6, -29.4), (-12.4, -30.6), (-12.8, -42)])),   # kisa pantolon
    c.stroke(P([(-6.4, -34, 8.6), (-6.6, -26, 6.4), (-6, -20, 6.2), (-6.4, -15, 6.4), (-5.8, -4, 3.8)])), c.stroke(P([(9, -34, 8.6), (10.6, -26, 6.4), (10.4, -20, 6.2), (11.8, -15, 6.4), (12.4, -4, 3.8)])),
    c.poly(P([(-8.6, -4), (-3.2, -4), (-2.4, 0), (-3, 2.4), (-8.8, 2.4), (-9.6, 0)]), True), c.poly(P([(10, -4), (15, -4), (17.4, -.6), (17.6, 1.8), (11, 2.4), (9.4, 0)]), True),
    c.poly(P([(-13.4, -86.4), (-8, -88), (-11.4, -68), (-18.6, -69), (-17, -80)]), True), c.poly(P([(13.6, -86), (8, -88), (12.4, -68), (20, -69.6), (18, -80)]), True),   # kisa kollar
    c.stroke(P([(-14.8, -70, 4.8), (-15.8, -58, 4.2), (-15, -46, 3.2), (-14.6, -42, 3.6), (-13.6, -38.4, 1.8)])), c.stroke(P([(16.4, -70, 4.8), (20.4, -59, 4.2), (17.6, -50, 3.6), (12, -44, 3.8)])),
    c.stroke(P([(0, -91, 7), (.8, -97, 6)])), c.poly(P([(-7.2, -101), (-8, -107), (-6.4, -113.4), (-1, -117), (4.6, -116.6), (8.6, -112.6), (9.6, -106), (8.6, -100.4), (5.6, -95.8), (1, -94.4), (-4, -96)]), True),
    c.ellipse(bx-7.6, by-103.4, 1.3, 2.3, -8), c.ellipse(bx+9.4, by-103, 1.3, 2.3, 8), c.stroke(P([(1, -116, 2), (4.4, -118.6, .7)]))]
b = np.maximum.reduce(parts)
c.solid(b, [(0, "#171014"), (.6, "#20161a"), (1, "#33242a")], L, 5)
edge2 = np.clip(b-c.shift(b, -.8, .3), 0, 1); c.fill(edge2, "#e0a066", .85)   # sagdan gelen ince isik
c.fill(c.stroke(P([(-12.6, -48.6), (4, -46.4), (13.8, -48)]), .7), "#0b0709", .9); c.fill(c.stroke(P([(-5, -91), (1, -89), (7, -90.4)]), .8), "#4a363a", .9)

# ---- ayaklarinin dibinde sigara paketi: yazisiz, yalniz deve resmi ----
px, py = 71, 249
c.fill(c.blur(c.poly([(px-6, py+1), (px+5, py+2.4), (px-6, py+8), (px-21, py+6.4)]), .6), "#4a2420", .6)
f = c.poly([(px-6.5, py-16.4), (px+4, py-15), (px+4, py+2.4), (px-6.5, py+1)]); sd = c.poly([(px+4, py-15), (px+8, py-17), (px+8, py+.2), (px+4, py+2.4)]); tp = c.poly([(px-6.5, py-16.4), (px-2.4, py-18.2), (px+8, py-17), (px+4, py-15)])
c.fill(f, c.ramp((c.Y-py+16)/18, [(0, "#d9b26a"), (.55, "#e9cf92"), (.62, "#d8a552"), (1, "#c18a3c")])); c.fill(sd, "#fbe6ae"); c.fill(tp, "#fffaf0"); c.fill(c.poly([(px-3.4, py-17.4), (px+1.2, py-17), (px+3.6, py-15.9), (px-1.4, py-16.4)]), "#8fa9bd")
q = lambda p: [(px-.6+a*.2, py-3+b*.23+a*.025)+tuple(w*.22 for w in r) for a, b, *r in p]
cm = np.maximum.reduce([c.stroke(q(p), smooth=False) for p in ([(-9, -22, 8), (-16, -21, 6), (-19, -30, 5), (-20, -36, 5), (-27, -35, 4)][0:5], [(-9, -20, 5), (-9, 0, 3)], [(-4, -20, 5), (-4, 0, 3)], [(9, -20, 6), (10, 0, 3)], [(13, -20, 5), (14, 0, 3)], [(-9, -23, 11), (12, -23, 11)], [(-3, -28, 8), (4, -34, 6), (9, -28, 8)])])
c.fill(cm, "#6e3f1c")
c.save("suntable")
