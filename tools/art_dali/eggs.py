"""Eggs on the Plate without the Plate (1932) uzerine: kizil bloklu yapi, ipte asili yumurta sarisi, tabakta iki yumurta, damlayan saat, misir, baba ile ogul."""
import numpy as np
from PIL import ImageFont, Image, ImageDraw
from kit import Canvas, SS, curve
c = Canvas(200, 284, seed=33); H = 180; L = (-.62, -.50, .60)
gauss = lambda pts, w: c.blur(c.stroke(pts, w), w*.55)
# ---- gok ----
c.vgrad(0, H, [(0, "#1d4a5c"), (.3, "#4b8583"), (.55, "#a9b57c"), (.78, "#f0cb62"), (1, "#f9a63c")])
cl = c.noise(1.8, 26); c.fill(np.clip((cl-.6)*3, 0, 1)*(c.Y < H-6)*np.clip(c.Y/80, 0, 1), "#ffe39a", .45)
# ---- uzak kayalar, ova ----
RK = [(0, "#5a2a16"), (.4, "#a9602c"), (.7, "#e4a24a"), (1, "#ffe59a")]
m = c.poly([(-2, 150), (6, 144), (13, 147), (20, 156), (28, 153), (35, 161), (44, 165), (53, 171), (66, 176), (78, 181), (-2, 182)])
c.solid(m, RK, L, 6, bump=c.noise(6, 4)*14+c.noise(2, 1.4)*4); c.fill(m, "#f0b660", .28)
c.vgrad(H, 284, [(0, "#f4bd58"), (.1, "#dd9440"), (.35, "#a65f2b"), (1, "#54291a")])
gr = (c.Y > H).astype(float); c.px *= 1+((c.noise(.7, 6)-.5)*.2*gr)[..., None]; c.fill(c.stroke([(0, H, .6), (110, H, .6)]), "#ffe39a", .7)
# ---- yapi: uzaga (sola) dogru daralan duvar ----
X0, X1 = 98, 202
tt = lambda x: (x-X0)/(X1-X0)
def Wp(x, h, o=0.):  # duvar noktasi; o: duvardan disari cikma
    t = tt(x); b = 192+50*t; tp = 40-58*t; k = 1+.7*t; return (x-10*o*k, b+(tp-b)*h+4.5*o*k*(1 if h < .5 else .7))
def quad(x0, x1, h0, h1, o=0.): return c.poly([Wp(x0, h0, o), Wp(x1, h0, o), Wp(x1, h1, o), Wp(x0, h1, o)])
n1, n2 = c.noise(9, 7), c.noise(1, 1)
tex = lambda a=.34, b=.12: (1+(n1-.5)*a+(n2-.5)*b)[..., None]
def face(m, stops, v): c.fill(m, np.clip(c.ramp(v, stops)*tex(), 0, 1))
V = np.clip(c.Y/240, 0, 1)
RED = [(0, "#c8542a"), (.35, "#d8602c"), (.7, "#b8421f"), (1, "#7e2716")]
# golge yerde (isik soldan: saga duser), arkadaki yuksek kule
tw = c.poly([(122, 34), (164, 8), (202, 0), (202, -5), (122, -5)])
face(c.poly([(126, 34), (126, 8), (202, -40), (202, 20)]), [(0, "#a63f22"), (1, "#c8542a")], V*3)
face(quad(X0, X1, 0, 1), RED, V)
# sol alcak kanat
an = c.poly([(72, 116), (98, 108), (98, 192), (72, 184)]); face(an, [(0, "#e8853e"), (1, "#b94c22")], (c.Y-108)/84)
c.fill(c.poly([(72, 116), (98, 108), (98, 110), (72, 118)]), "#ffc06a", .8); c.fill(c.stroke([(72, 116), (72, 184)], .8, False), "#ffd07a", .8)
c.fill(c.stroke([(98, 40), (98, 192)], 1, False), "#ffb25c", .85); c.fill(c.stroke([(98, 40.6), (202, -17.4)], 1.2, False), "#ffc87a", .8)
c.fill(c.blur(c.poly([(98, 108), (103, 110), (103, 194), (98, 192)]), 1), "#5c1a12", .3)
def opening(x0, x1, h0, h1, inner, d=1.):
    c.fill(quad(x0, x1, h0, h1), inner)
    a, b, e, f = Wp(x1, h0), Wp(x1, h1), Wp(x1-5*d, h1), Wp(x1-5*d, h0); c.fill(c.poly([a, b, (e[0], e[1]+2), (f[0], f[1]-1)]), "#f08a3c")  # aydinlik ic yan
    a, b = Wp(x0, h1), Wp(x1, h1); c.fill(c.poly([a, b, (b[0]-5*d, b[1]+5*d), (a[0], a[1]+3*d)]), "#1d0907", .9)
opening(108, 124, .74, .90, "#260d0c"); opening(134, 154, .80, .95, "#260d0c", 1.2)
opening(106, 124, 0, .37, "#2a0f0d")
# kapinin onunde esik
c.fill(c.poly([Wp(104, 0), Wp(126, 0), Wp(124, 0, .8), Wp(102, 0, .8)]), "#e2904a")
# yatay kizil silme: kubist basamak
for x0, x1, h, o, th in ((118, 202, .665, .75, .045),):
    c.fill(c.blur(c.poly([Wp(x0, h), Wp(x1, h), Wp(x1, h-.10), Wp(x0+4, h-.07)]), .8), "#4a130f", .7)
    c.fill(c.poly([Wp(x0, h), Wp(x1, h), Wp(x1, h, o), Wp(x0, h, o)]), "#6a1f14"); face(quad(x0, x1, h, h+th, o), [(0, "#f2934a"), (1, "#d8622c")], V)
    c.fill(c.poly([Wp(x0, h, o), Wp(x0, h+th, o), Wp(x0, h+th), Wp(x0, h)]), "#ffb560"); c.fill(c.stroke([Wp(x0, h+th, o), Wp(x1, h+th, o)], .8, False), "#ffd68a", .85)

# ---- damlayan saat: silmenin ustunden duvara akar ----
def soft_watch(cx, top, w, ln):
    sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
    def P(r, a):
        u, v = r*np.cos(a), r*np.sin(a); s = np.maximum((v+1)/2, 0)
        return cx+u*w*(1-.34*sm((s-.2)/.5)+.10*sm((s-.6)/.4))+3.2*np.sin(s*3.1)-3*s, top+ln*s**1.12+u*(-4.2)*(1-s)+1.4*np.sin(u*2.5+.5)*s
    a = np.linspace(0, 2*np.pi, 90, endpoint=False); ring = lambda r: c.poly(list(zip(*P(r, a))))
    dp = np.maximum(ring(1), c.stroke([(P(1, 1.75)[0], P(1, 1.75)[1]-2, 5), (P(1, 1.75)[0]-.3, P(1, 1.75)[1]+5, 2.6), (P(1, 1.75)[0]-.3, P(1, 1.75)[1]+9, 3.4)]))
    c.mul(c.blur(c.shift(dp, 4, 3), 1.2), .32)
    GOLD = [(0, "#3a2208"), (.45, "#9a651d"), (.75, "#e8b44c"), (1, "#fff2b8")]
    kx, ky = P(1.12, -1.7); c.solid(c.ellipse(kx, ky, 2.2, 2), GOLD, L, 2)
    c.solid(dp, GOLD, L, 3); dl = ring(.84); bend = np.exp(-((c.Y-top-ln*.16)/(ln*.12))**2)
    v = np.clip((c.Y-top)/ln, 0, 1); c.fill(dl, c.ramp(v, [(0, "#e8f4ee"), (.10, "#ffffff"), (.24, "#b9d4d8"), (.42, "#7fa6b6"), (.75, "#a9cad0"), (1, "#5f8596")]))
    c.fill(c.blur(ring(.84)*(1-ring(.76)), .3), "#4a6470", .5); c.fill(c.blur(c.stroke([P(.7, 2.6), P(.62, 3.2), P(.7, 3.9)], 1.6), .5)*dl, "#ffffff", .6)
    f = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", int(5.4*SS))
    def nums(d):
        for i in range(1, 13):
            x, y = P(.62, i*np.pi/6-np.pi/2+.25); d.text((x*SS, y*SS), str(i), font=f, fill=255, anchor="mm")
    c.fill(c._draw(nums), "#13263a")
    o = P(.08, 1.5); c.fill(np.maximum(c.stroke([o, P(.34, -.6)], 1.4, False), c.stroke([o, P(.56, 2.2)], .9, False)), "#0c1522"); c.fill(c.ellipse(o[0], o[1], 1.2, 1.2), "#8a5a1c")
soft_watch(148, 62.5, 16, 50)

# ---- misir kocani: duvara tutturulmus ----
A0 = np.radians(-19); ox, oy = 187, 160; dx, dy = c.X-ox, c.Y-oy
u, v = -(dx*np.cos(A0)-dy*np.sin(A0)), dx*np.sin(A0)+dy*np.cos(A0)   # u: uca dogru (sola)
u, v = -(dx*np.cos(.28)+dy*np.sin(.28)), -dx*np.sin(.28)+dy*np.cos(.28)
ln = 52; wd = 9.4*np.sqrt(np.clip(1-np.clip((u-6)/(ln-5), 0, 1)**2.6, 0, 1))
cob = np.clip((wd-abs(v))*SS*.7+.5, 0, 1)*(u > -4)*(u < ln+2)
c.mul(c.blur(c.shift(cob, 5, 7), 1.6)*(1-cob), .30)
ph = np.arcsin(np.clip(v/np.maximum(wd, .1), -.999, .999)); rows = ph/np.pi*8.5; col = (u+1.5*np.sin(rows*np.pi)*0)/3.3+np.floor(rows)*.5
fr = lambda q: q-np.floor(q)-.5
kz = np.sqrt(np.clip(1-(fr(rows)*2)**2*.9-(fr(col)*2)**2*.9, 0, 1)); base = np.sqrt(np.clip(1-(v/np.maximum(wd, .1))**2, 0, 1))*9.4
c.solid(cob, [(0, "#4a1f08"), (.35, "#b0661a"), (.6, "#f0ae2c"), (.82, "#ffdc60"), (1, "#fffbd0")], L, .5, bump=base*.8+kz*1.5); c.mul(cob*np.clip(.42-kz, 0, 1)*2, .55)
HK = [(0, "#2f2a10"), (.4, "#7d7a30"), (.7, "#bdb65a"), (1, "#f4eba0")]
for q in ([(201, 160), (190, 151), (176, 146), (163, 144), (176, 151), (188, 161), (201, 170)], [(202, 164), (190, 168), (178, 173), (166, 178), (180, 178), (192, 175), (203, 171)], [(203, 156), (194, 158), (182, 158), (174, 157), (184, 164), (194, 168), (203, 170)]):
    h = c.poly(q, True); c.mul(c.blur(c.shift(h, 1.5, 2.5), .8), .5); c.solid(h, HK, L, 3, bump=np.sin((v)*3)*.35)

# ---- ip ve asili yumurta sarisi ----
sx = 57; c.fill(c.stroke([(sx, -2), (sx, 88)], .9, False), "#2a1c14"); c.fill(c.stroke([(sx-.35, -2), (sx-.35, 88)], .3, False), "#f6dca0", .8)
WH = [(0, "#8b7a72"), (.35, "#d3c6b2"), (.6, "#fbf3dd"), (1, "#ffffff")]
YK = [(0, "#8a2c06"), (.3, "#e0720c"), (.55, "#ffab14"), (.8, "#ffd84a"), (1, "#fffbd0")]
wt = c.poly([(sx, 84), (sx+3, 90), (sx+11, 96), (sx+16.5, 106), (sx+15.5, 117), (sx+10, 125), (sx+4, 128), (sx+1.5, 136), (sx-1.5, 137), (sx-4, 128), (sx-11, 125), (sx-16, 116), (sx-16.5, 105), (sx-11, 96), (sx-3, 90)], True)
g = np.exp(-((c.X-sx)/30)**2-((c.Y-110)/30)**2); c.fill(g*(1-wt), "#ffe27a", .38)
c.solid(wt, WH, L, 7, bump=c.noise(5, 5)*3); yk = c.ellipse(sx, 110, 11.2, 11.8); c.mul(c.blur(c.shift(yk, 1.4, 1.8), 1)*wt, .62)
def yolk(m, x, y, rx, ry):
    c.solid(m, YK, L, rx*.95); c.fill(c.blur(c.ellipse(x-rx*.36, y-ry*.42, rx*.24, ry*.17, -25), .35), "#fffdf0", .95); c.fill(c.blur(c.ellipse(x+rx*.38, y+ry*.5, rx*.36, ry*.2, -25), .8)*m, "#ffe37a", .6)
yolk(yk, sx, 110, 11.2, 11.8)
c.solid(c.ellipse(sx, 87, 1.7, 1.9), [(0, "#2a1c14"), (1, "#c99a5a")], L, 1.5)

# ---- baba ile ogul, uzakta ----
def person(x, y, h, col, hat=False):
    k = h; s = c.stroke([(x, y, .9), (x+h*.9, y+1.6, 1.1), (x+h*1.9, y+3, 1.3)], smooth=False); c.fill(c.blur(s, .3), "#5a2412", .7)
    q = np.maximum.reduce([c.stroke([(x-.10*k, y, .10*k), (x-.03*k, y-.45*k, .15*k)], smooth=False), c.stroke([(x+.11*k, y, .10*k), (x+.03*k, y-.45*k, .15*k)], smooth=False), c.stroke([(x, y-.42*k, .25*k), (x, y-.76*k, .27*k)], smooth=False), c.ellipse(x, y-.92*k, .085*k, .10*k)]); c.fill(q, col)
    c.fill(c.shift(q, -.5, 0)*q*(1-c.shift(q, .9, 0)), "#f0b060", .8)
person(27, 203, 17, "#241318"); person(36, 204.5, 10, "#3a1c18"); c.fill(c.stroke([(28.6, 191, 1.2), (31.5, 197, 1.1), (35, 198.6, 1)]), "#241318")

# ---- on plandaki kizil tabla, tabak ve iki yumurta ----
tp = c.poly([(-4, 226), (128, 220), (168, 246), (-4, 262)]); fr_ = c.poly([(-4, 262), (168, 246), (168, 290), (-4, 290)])
c.fill(c.blur(c.poly([(120, 218), (172, 246), (190, 262), (204, 262), (204, 246), (150, 222)]), 2), "#2c0f0c", .6)
c.fill(tp, np.clip(c.ramp(c.X/168, [(0, "#f2a052"), (.6, "#d9702f"), (1, "#b44c22")])*tex(.3, .14), 0, 1)); c.fill(fr_, np.clip(c.ramp((c.Y-248)/36, [(0, "#a8401f"), (1, "#4e1810")])*tex(.4, .14), 0, 1))
c.fill(c.stroke([(-4, 262), (168, 246)], 1, False), "#ffcf86", .85); c.fill(c.stroke([(128, 220), (168, 246)], .6, False), "#ffc070", .6)
PX, PY = 72, 238
c.fill(c.blur(c.ellipse(PX+8, PY+5, 48, 13.5, -2), 1.4)*np.maximum(tp, fr_*.0), "#4a140e", .75)
PL = [(0, "#756a78"), (.35, "#b9aeb0"), (.6, "#efe6d6"), (.85, "#ffffff"), (1, "#ffffff")]
c.solid(c.ellipse(PX, PY+2, 46, 13.6, -2), PL, L, 3); o = c.ellipse(PX, PY, 46, 13.4, -2); c.solid(o, PL, L, 3)
inn = c.ellipse(PX, PY+.4, 35, 9.4, -2); c.fill(inn, c.ramp((c.X-PX+35)/70, [(0, "#b4a9ae"), (.4, "#ddd2c8"), (1, "#fbf5e8")])); c.fill(np.clip(inn-c.ellipse(PX+.6, PY+.9, 34.4, 9, -2), 0, 1), "#8d8088", .7)
for x, y, sg in ((PX-15.5, PY-1, 1), (PX+16, PY-1.6, -1)):
    w = c.poly([(x-18, y+1), (x-14, y-4), (x-5, y-5.6), (x+6, y-5.2), (x+15, y-3.4), (x+18, y+1.4), (x+13, y+5), (x+4, y+6.8), (x-6, y+6), (x-14, y+5)], True)
    c.mul(c.blur(c.shift(w, 1, 1.4), .7), .72); c.solid(w, WH, L, 3.4, bump=c.noise(3, 4)*1.6)
    y0 = y-3.6; ym = np.maximum(c.ellipse(x+sg, y0, 8.4, 7.2)*(c.Y < y0+2), c.ellipse(x+sg, y0+1.6, 8.4, 4.6)); c.mul(c.blur(c.shift(ym, 2.4, 1.6), 1), .6); yolk(ym, x+sg, y0-.6, 8.4, 6.6)
c.mul(np.clip((c.Y-258)/50, 0, 1), .6)
c.save("eggs")
