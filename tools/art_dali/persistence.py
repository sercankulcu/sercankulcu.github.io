"""The Persistence of Memory (1931) uzerine: yalniz tablodaki nesneler, yerlesim bizim."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 216); L = np.array([-.55, -.62, .56]); L /= np.linalg.norm(L)

# ---- saat: kadran dokusu bir yuzeye giydirilir, isik yuzeyin egiminden gelir ----
def dial(h1, h2):
    N = 600; im = Image.new("RGB", (N, N), "#c98f2e"); d = ImageDraw.Draw(im); m = N/2
    e = lambda r, col: d.ellipse([m-r*m, m-r*m, m+r*m, m+r*m], fill=col)
    e(1, "#a8701f"); e(.97, "#e0ab48"); e(.90, "#f7d98a"); e(.87, "#7a4b14"); e(.845, "#a9cfdc"); e(.80, "#d3e6e6"); e(.45, "#e2efec")
    f = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 82)
    for i in range(1, 13):
        a = i*np.pi/6; t = Image.new("L", (150, 150), 0); ImageDraw.Draw(t).text((75, 75), str(i), font=f, fill=255, anchor="mm")
        t = t.rotate(-np.degrees(a)); x, y = m+np.sin(a)*.64*m, m-np.cos(a)*.64*m; im.paste("#1d2c40", (int(x-75), int(y-75)), t)
    for a, r, w in ((h1, .38, 20), (h2, .60, 13)):
        d.line([m-np.sin(a)*.1*m, m+np.cos(a)*.1*m, m+np.sin(a)*r*m, m-np.cos(a)*r*m], fill="#101a2c", width=w)
    d.ellipse([m-17, m-17, m+17, m+17], fill="#8a5a1c")
    return np.asarray(im, float)/255

def watch(P, nrm, h1, h2, shadow=(5, 3, 1.6, .5), rot=0, thick=1.7, crown=-1.57):
    """P(u,v) -> ekran (x,y); nrm(u,v) -> yuzey normali (x, y asagi, z bize dogru)."""
    tex = dial(h1, h2); N = 110; g = np.linspace(-1, 1, N+1)
    U, V = np.meshgrid(g, g); R = np.maximum(np.hypot(U, V), 1e-9); M = np.maximum(abs(U), abs(V)); U, V = U*M/R, V*M/R  # kare ag -> daire
    X, Y = P(U, V); x, y = X*SS, Y*SS
    a = np.linspace(0, 2*np.pi, 160); ox, oy = P(np.cos(a), np.sin(a)); m = c.poly(list(zip(ox, oy)))
    c.mul(c.blur(c.shift(m, *shadow[:2]), shadow[2])*(1-0*m)*shadow[3], .12)
    kx, ky = P(np.array(1.10*np.cos(crown)), np.array(1.10*np.sin(crown))); k = c.ellipse(float(kx), float(ky), 2.6, 2.3); c.solid(k, GOLD, L, 2)
    back = np.maximum.reduce([c.shift(m, .28*i, .6*i) for i in range(1, int(thick/.55)+1)]); c.solid(back, [(0, "#2a1505"), (.6, "#8c5a1a"), (1, "#d9a23c")], L, 1.6)
    um, vm = [(q[:-1, :-1]+q[1:, 1:])/2 for q in (U, V)]
    n = np.stack(np.broadcast_arrays(*nrm(um, vm)), -1); n = n/np.linalg.norm(n, axis=-1, keepdims=True)
    r = np.hypot(um, vm); rim = np.clip(1-abs(r-.93)/.07, 0, 1); n[..., 0] += um/np.maximum(r, .01)*rim*(r-.93)*9; n[..., 1] += vm/np.maximum(r, .01)*rim*(r-.93)*9; n /= np.linalg.norm(n, axis=-1, keepdims=True)
    l = np.clip(n@L, 0, 1); hv = L+np.array([0, 0, 1]); hv /= np.linalg.norm(hv); sp = np.clip(n@hv, 0, 1)**38
    ca, sa = np.cos(rot), np.sin(rot); tu, tv = um*ca-vm*sa, um*sa+vm*ca
    col = tex[np.clip(((tv+1)*300).astype(int), 0, 599), np.clip(((tu+1)*300).astype(int), 0, 599)]
    cool = np.array([.30, .36, .52]); sh = (.10+1.02*l)[..., None]
    col = col*(sh+(1-np.clip(sh, 0, 1))*cool*.55)+sp[..., None]*.30
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im); q = (np.clip(col, 0, 1)*255).astype(int)
    for i in range(N):
        for j in range(N):
            d.polygon([(x[i, j], y[i, j]), (x[i, j+1], y[i, j+1]), (x[i+1, j+1], y[i+1, j+1]), (x[i+1, j], y[i+1, j])], fill=tuple(q[i, j]))
    n2 = np.asarray(im, float)/255; c.fill((np.maximum(m, c.blur(m, .15)) > .4).astype(float), n2)
    return m

GOLD = [(0, "#3a2208"), (.45, "#9a651d"), (.75, "#e3b04c"), (1, "#fff2b8")]
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))

# ---- gok, deniz, kumsal ----
H = 82
c.vgrad(0, H, [(0, "#3d7ba6"), (.35, "#6ea2b6"), (.62, "#b9c9a8"), (.82, "#ecdc96"), (1, "#f6e08c")])
c.vgrad(H, 99, [(0, "#a8c4bd"), (.12, "#6f9fb0"), (.6, "#5c8ea4"), (1, "#a7b9a0")])
c.fill(((c.Y > H) & (c.Y < 99))*(c.noise(.5, 14) > .6), "#d5dfc4", .35)
c.vgrad(99, 216, [(0, "#b08a50"), (.06, "#94683a"), (.2, "#6a4527"), (.42, "#40281a"), (.7, "#24160f"), (1, "#150d09")])
c.px *= 1+((c.noise(.8, 5)-.5)*.22*(c.Y > 99))[..., None]
# ---- kayaliklar ----
top = [(0, 50), (6, 47), (13, 50), (19, 48), (26, 55), (33, 54), (40, 49), (47, 52), (52, 60), (60, 61), (67, 66), (75, 65), (82, 72), (92, 75), (99, 80), (108, 83), (118, 86)]
m = c.poly(top+[(118, 88), (0, 88)])
z = c.noise(9, 5)*22+c.noise(3.4, 2.2)*8+c.noise(1, 3)*2.4
v = np.clip(c.light(z, (.75, -.55, .5))*.75+.18+(88-c.Y)/160, 0, 1)
RK = [(0, "#5a3418"), (.35, "#a4682a"), (.6, "#d99c45"), (.82, "#f2cb70"), (1, "#fff0ae")]
rock = c.ramp(v, RK); c.fill(m, rock)
c.fill(m*np.clip((c.Y-80)/8, 0, 1), "#8a6034", .5)
rf = c.shift(m[::-1], 0, 0); k = int((88*2-216)*SS)
flip = np.roll(m[::-1], k, 0)*(c.Y > 88)*(c.Y < 98); c.fill(c.blur(flip, 1.4)*(.55+.45*c.noise(.5, 12)), "#c79a57", .6)
c.fill(c.poly([(0, 87.4), (119, 87.4), (119, 88.2), (0, 88.2)]), "#f4e2a8", .7)
# mavi levha
t = c.poly([(196, 101), (292, 98), (292, 103), (204, 107)]); c.fill(t, c.ramp((c.X-196)/92, [(0, "#8fc3d6"), (1, "#5f97b4")]))
c.fill(c.poly([(204, 107), (292, 103), (292, 106), (204, 110)]), "#2f5f7c"); c.fill(c.poly([(196, 101), (204, 107), (204, 110), (196, 104)]), "#bfe0e6")
# kumsaldaki tek cakil
c.mul(c.blur(c.ellipse(141, 113.6, 5, 1.1), .4), .35); c.solid(c.ellipse(138, 112, 2.6, 1.8), [(0, "#4a3020"), (.6, "#b99468"), (1, "#f4deb4")], L, 2)

# ---- blok ----
A, B, C, D = (150, 143), (177, 168), (292, 158), (292, 132)
c.mul(c.blur(c.poly([(150, 190), (177, 216), (230, 230), (120, 230), (128, 196)]), 4), .35)
g = 1+((c.noise(1, 7)-.5)*.5)[..., None]
side = c.poly([A, B, (177, 224), (150, 192)]); front = c.poly([B, C, (292, 224), (177, 224)]); upper = c.poly([A, B, C, D])
c.fill(side, np.clip(c.ramp((c.Y-143)/70, [(0, "#a87444"), (1, "#5a3820")])*g, 0, 1))
c.fill(front, np.clip(c.ramp((c.Y-158)/60, [(0, "#6b4427"), (.5, "#442a1a"), (1, "#26170f")])*g, 0, 1))
c.fill(upper, np.clip(c.ramp((c.X-150)/140, [(0, "#d3a469"), (.5, "#bd8a52"), (1, "#966639")])*g, 0, 1))
c.fill(c.stroke([A, B, C], .9, False), "#f0cd92", .8); c.fill(c.stroke([B, (177, 220)], .7, False), "#c48f58", .6)

# ---- zeytin agaci ----
BARK = [(0, "#1d130d"), (.4, "#5c4634"), (.7, "#a08663"), (1, "#eadbb2")]
trunk = [(272, 140, 13), (270, 133, 9.5), (271, 118, 8), (266, 101, 7.4), (268, 84, 6.8), (263, 68, 6.4), (264, 54, 5.4), (260, 43, 4.6), (262, 35, 4)]
main = [(264, 72, 5.4), (249, 59, 4.8), (229, 53, 4), (212, 54, 3.4), (196, 51, 2.8), (182, 53, 2), (172, 50, 1)]
twig = [(263, 52, 3.4), (271, 41, 2.6), (273, 30, 1.8), (278, 21, .8)]; tw2 = [(212, 54, 2), (205, 46, 1.4), (203, 39, .7)]
tr = np.maximum.reduce([c.stroke(q) for q in (trunk, main, twig, tw2)])
c.mul(c.blur(c.poly([(268, 141), (278, 139), (292, 145), (292, 150)]), .8)*.8, .35)
c.solid(tr, BARK, L, 3.4, bump=c.noise(2.2, 1.1)*2.4+c.noise(6, 3)*3)
c.solid(c.ellipse(267.5, 92, 2.2, 3), BARK, (.5, .6, .5), 2); c.fill(c.ellipse(262, 35, 1.9, 1), "#d9c08e")

# ---- uyuyan yuz ----
out = [(147, 173), (138, 162), (127, 151), (114, 142), (99, 136), (83, 136), (70, 141), (60, 149), (51, 151), (41, 155), (32, 162), (28, 171), (33, 178), (42, 178), (49, 175), (54, 179), (60, 183), (68, 181), (74, 186), (86, 188), (102, 186), (116, 185), (129, 182), (140, 178)]
f = c.poly(out, True)
c.mul(c.blur(c.shift(f, 7, 8), 3.2)*.95, .15); c.mul(c.blur(c.shift(f, 0, 2.5), 1)*.9, .2)
b = c.bump(38, 166, 9, 8, 5)+c.bump(74, 152, 13, 6, 4, -14)+c.bump(75, 162, 10, 5, 3.4, 6)-c.bump(58, 159, 5, 6, 3)-c.bump(75, 169.5, 12, 1.8, 1.6, 6)+c.bump(92, 172, 14, 9, 3.4)-c.bump(43, 175, 3, 1.6, 2.4)-c.bump(63, 177, 7, 1.5, 2, 8)+c.bump(59, 174, 6, 2.4, 1.6)
SKIN = [(0, "#4d3426"), (.3, "#97745a"), (.55, "#d0ae8b"), (.78, "#f0dcbd"), (1, "#fffaea")]
c.solid(f, SKIN, L, 17, bump=b)
c.fill(f*np.clip((c.X-116)/32, 0, 1), "#1c110c", .85)   # boyun karanlikta kaybolur
c.fill(c.blur(c.ellipse(37, 170, 8, 5), 2)*f, "#d58f6c", .28); c.fill(c.blur(c.ellipse(92, 172, 12, 7), 3)*f, "#d58f6c", .2)
lid = [(63, 163.5), (69, 167.5), (77, 168.8), (85, 167)]; c.fill(c.stroke([(63, 163.5, .7), (69, 167.5, 1.4), (77, 168.8, 1.6), (85, 167, .8)]), "#2f1c12")
lp = curve(lid, False, 12)
for i in range(2, len(lp)-1, 3):
    x, y = lp[i]; s = (x-74)/11; c.fill(c.stroke([(x, y, 1.0), (x+s*3, y+4.5, .8), (x+s*7, y+8.2-abs(s), .35)]), "#2a180f", .95)
c.fill(c.stroke([(60, 153, .4), (68, 147.5, 1.2), (78, 145.5, 1.2), (87, 148, .4)]), "#8a674c", .7)
c.fill(c.blur(c.ellipse(41.5, 175, 2.4, 1.2, -15), .3), "#3a2015", .85); c.fill(c.stroke([(54, 178, .4), (60, 177.4, 1), (67, 178.6, .5)]), "#5a3322", .8)

# ---- uc yumusak saat ----
def hangP(u, v):
    s = np.maximum((v+1)/2, 0); w = 18.5*(1-.42*sm((s-.05)/.6)+.30*sm((s-.62)/.38))
    return 206+u*w-5*np.sin(s*3.0)+3.5*s, 50.6+64*s**1.1+(5.5*u*u-1.5*u)*(1-s)**1.5+7*u*s*s
def hangN(u, v):
    s = (v+1)/2; t = sm(s/.16); return .55*np.sin(u*3.2+.5+s*2.4), -(1-t)*1.4-.08-.34*np.cos(s*5.4), .35+t*.75
watch(hangP, hangN, -.9, .5, shadow=(3, 2, 1.4, 0), rot=.12)
def slideP(u, v):
    e = -.22; a = np.clip(e-v, 0, 2); b2 = np.clip(v-e, 0, 2); edge = 165.8-(u*21)*.087
    return 204+u*(22-6.5*b2+2.4*b2*b2)-a*9+4*b2*b2-2*np.sin(b2*3), edge-a*18+b2*36+3.5*np.sin(u*2.4+.5)*b2-1.4
def slideN(u, v):
    t = sm((v+.42)/.40); return .50*np.sin(u*3.2+.4+v)*t-.05, -(1-t)*1.25-.16-.2*np.cos(v*4)*t, .25+t*.85
sl = watch(slideP, slideN, 1.9, -.55, shadow=(5, 4, 1.8, .6), rot=-.35)
def sadP(u, v):
    s = (v+1)/2; a = (s-.30)*2.5; return 103+u*(18-3*s)+12*s-5+4*np.sin(s*3.2), 153.5-17*np.cos(a)+u*5+19*s**2+4*u*s*s
def sadN(u, v):
    s = (v+1)/2; a = (s-.30)*2.2; return .22*np.sin(u*2.6)-.1, -np.cos(a)*1.0, .35+np.clip(np.sin(a), 0, 1)
watch(sadP, sadN, 2.6, .9, shadow=(4, 4, 1.8, .55), rot=.5, crown=-2.3)

# ---- karincali kapali saat ----
ox, oy = 251, 151
o = c.ellipse(ox, oy-1, 14, 6.2, -4); c.mul(c.blur(c.shift(o, 4, 2.4), 1)*.8, .2)
OR = [(0, "#5c1f08"), (.45, "#c4591c"), (.75, "#ee9440"), (1, "#ffe0a0")]
c.fill(c.shift(o, 0, 2), "#7a3210"); c.solid(o, OR, L, 5)
c.fill(c.blur(c.ellipse(ox-5, oy-4, 5, 1.2, -10), .5), "#ffeec4", .5)
c.solid(c.ellipse(ox-15.5, oy+1.8, 2.4, 1.8), GOLD, L, 1.6); c.fill(c.ellipse(ox-19.8, oy+2.6, 3.2, 2.2)*(1-c.ellipse(ox-19.8, oy+2.6, 2, 1.2)), "#d79a3c")
def ants(d):
    for r, n, o0 in ((3.4, 5, .2), (8.6, 9, .5)):
        for i in range(n):
            a = o0+i*2*np.pi/n+.35*np.sin(i*7.3+r); q0 = r+1.5*np.sin(i*4.1+r); px, py = ox+np.cos(a)*q0*1.12, oy-1.2+np.sin(a)*q0*.43; h = a+np.pi*(i%2)+.9*np.sin(i*5.7+r*2); dx, dy = np.cos(h)*1.25, np.sin(h)*.7
            for k, w in ((-1, 1.25), (0, .8), (.9, .9)):
                X, Y, p, q = (px+dx*k)*SS, (py+dy*k)*SS, w*.75*SS, w*.6*SS; d.ellipse([X-p, Y-q, X+p, Y+q], fill=255)
            for k in (-.35, .15, .6): d.line([((px+dx*k-dy*1.9)*SS), (py+dy*k+dx*.65)*SS, (px+dx*k+dy*1.9)*SS, (py+dy*k-dx*.65)*SS], fill=210, width=1)
c.fill(c._draw(ants), "#140805")
# sinek
fx, fy = 196.5, 174.5; c.fill(c.ellipse(fx, fy, 2.5, 1.5, -25), "#0f0c10"); c.fill(c.ellipse(fx-2.5, fy+1.1, 1.2, 1.1), "#0f0c10")
for s in (-1, 1): c.fill(c.ellipse(fx+1.5, fy-.4+s*.8, 2.6, .8, -25+s*24), "#5d6b78", .8)
# on koseler kararir
c.mul(np.clip((c.Y-185)/60, 0, 1)*.6, .3)
c.save("persistence")
