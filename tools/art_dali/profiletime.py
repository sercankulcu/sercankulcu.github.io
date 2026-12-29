"""Profile of Time (tasarim 1977, dokum 1984) uzerine: agaca asili yumusak saat, sag kenari bir insan profili, gozunde yas."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kit import Canvas, SS, curve
c = Canvas(204, 288, seed=3); L = np.array([.58, -.60, .55]); L /= np.linalg.norm(L)
TREE = [(0, "#0b1210"), (.28, "#1f3a33"), (.5, "#3c6a58"), (.7, "#79a07a"), (.86, "#c9c78c"), (1, "#fff4c6")]
GOLD = [(0, "#2a1407"), (.35, "#7a4716"), (.6, "#c48a32"), (.8, "#eec469"), (1, "#fff6cf")]
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
# ---- sergi salonu: duvar, zemin, isik ----
w = np.exp(-((c.X-118)/92)**2-((c.Y-118)/120)**2); c.fill(np.ones_like(c.X), c.ramp(np.clip(w+(c.noise(12)-.5)*.10, 0, 1), [(0, "#1b1a24"), (.35, "#3b3a48"), (.7, "#74717a"), (1, "#aaa49e")]))
fl = (c.Y > 250).astype(float); c.fill(fl, c.ramp((c.Y-250)/38, [(0, "#4a403c"), (1, "#1e1817")])); c.fill(fl*np.exp(-((c.X-110)/80)**2), "#8d7c6c", .35)
# kaide: siyah mermer
MA = [(0, "#050506"), (.5, "#17171c"), (.85, "#44444e"), (1, "#a8a8b0")]
c.mul(c.blur(c.poly([(20, 276), (150, 270), (176, 280), (150, 292), (-10, 292)]), 3), .4)
ve = np.clip(1-abs(c.noise(7, 4)-.5)/.012, 0, 1)*.5+np.clip(1-abs(c.noise(3, 5)-.42)/.012, 0, 1)*.3
tp = c.poly([(44, 246), (160, 246), (172, 255), (32, 255)]); fr = c.poly([(32, 255), (172, 255), (172, 281), (32, 281)])
c.fill(tp, c.ramp(c.X/204, [(.15, "#2c2c34"), (.7, "#7b7b84"), (.9, "#50505a")])); c.fill(fr, c.ramp((c.Y-255)/26, [(0, "#1c1c22"), (1, "#08080a")])); c.fill(np.maximum(tp, fr)*ve, "#b9b4ac", .5); c.fill(c.stroke([(32, 255.3), (172, 255.3)], .8, False), "#d6d4d2", .8)
# ---- agac ----
bark = c.noise(3.2, .9)*3.4+c.noise(8, 2)*3+c.noise(.9, .6)*.7
def limb(ps, r=6, st=TREE):
    m = np.maximum.reduce([c.stroke(p) for p in ps]); c.solid(m, st, L, r, bump=bark); return m
roots = [[(78, 214, 20), (70, 236, 15), (56, 246, 9), (44, 250, 3)], [(80, 214, 20), (82, 238, 18), (84, 252, 12)], [(82, 214, 20), (96, 236, 14), (112, 246, 9), (126, 251, 3)]]
c.mul(c.blur(c.ellipse(76, 251, 44, 4), 1.2)*np.maximum(tp, 0), .35)
back = limb([[(83, 74, 13), (100, 52, 9), (112, 36, 7), (116, 22, 5.4)], [(112, 38, 6), (126, 30, 4.4), (134, 20, 3)]])
tr = limb(roots+[[(80, 232, 24), (72, 204, 20), (66, 176, 18), (72, 146, 17.5), (82, 118, 17), (84, 92, 16), (80, 74, 14), (66, 56, 10), (54, 40, 7.6), (50, 26, 6)], [(56, 42, 6), (42, 34, 4.6), (32, 22, 2.8)], [(68, 178, 12), (52, 164, 8), (44, 152, 6)]], 9)
for x, y, rx, ry, a in ((50, 25.4, 3, 1.5, -12), (116, 21.4, 2.8, 1.4, 6), (43.4, 150.6, 3.2, 1.7, -28)): c.solid(c.ellipse(x, y, rx, ry, a), GOLD, (.4, -.8, .5), 1.4); c.fill(c.ellipse(x, y, rx*.45, ry*.45, a), "#5a3410", .7)
c.solid(c.ellipse(72, 196, 3.4, 5), TREE, (-.5, .6, .5), 3); c.solid(c.ellipse(80, 128, 2.6, 4), TREE, (-.5, .6, .5), 3)
br = [(82, 104, 15), (100, 90, 12.5), (120, 82, 11), (142, 78, 9.6), (162, 70, 8), (176, 62, 6.4)]
limb([br, [(150, 76, 6), (162, 84, 4.4), (174, 86, 2.6)]], 6); c.solid(c.ellipse(177, 61.4, 2.4, 3.1, 20), GOLD, L, 1.6)

# ---- saat ----
def dial(h1, h2):
    N = 700; im = Image.new("RGB", (N, N), "#8a5718"); d = ImageDraw.Draw(im); m = N/2
    e = lambda r, col: d.ellipse([m-r*m, m-r*m, m+r*m, m+r*m], fill=col)
    e(1, "#a8701f"); e(.97, "#e6b550"); e(.92, "#f7d98a"); e(.885, "#4a2c0e"); e(.865, "#9fb894"); e(.80, "#c9d2a6"); e(.45, "#dcdcb2")
    for i in range(60):
        a = i*np.pi/30; d.line([m+np.sin(a)*.80*m, m-np.cos(a)*.80*m, m+np.sin(a)*(.855 if i % 5 else .86)*m, m-np.cos(a)*.86*m], fill="#3b2a12", width=3 if i % 5 else 8)
    f = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 92)
    for i in range(1, 13):
        a = i*np.pi/6; t = Image.new("L", (170, 170), 0); ImageDraw.Draw(t).text((85, 85), str(i), font=f, fill=255, anchor="mm")
        t = t.rotate(-np.degrees(a)); x, y = m+np.sin(a)*.65*m, m-np.cos(a)*.65*m; im.paste("#2c2412", (int(x-85), int(y-85)), t)
    for a, r, wd in ((h1, .34, 22), (h2, .55, 14)): d.line([m-np.sin(a)*.1*m, m+np.cos(a)*.1*m, m+np.sin(a)*r*m, m-np.cos(a)*r*m], fill="#1d1608", width=wd)
    d.ellipse([m-19, m-19, m+19, m+19], fill="#a8701f")
    return np.asarray(im, float)/255
def watch(P, nrm, h1, h2, rot=0, thick=3.4):
    tex = dial(h1, h2); S = len(tex)/2; N = 130; g = np.linspace(-1, 1, N+1)
    U, V = np.meshgrid(g, g); R = np.maximum(np.hypot(U, V), 1e-9); M = np.maximum(abs(U), abs(V)); U, V = U*M/R, V*M/R
    X, Y = P(U, V); x, y = X*SS, Y*SS; a = np.linspace(0, 2*np.pi, 360); m = c.poly(list(zip(*P(np.cos(a), np.sin(a)))))
    c.mul(c.blur(c.shift(m, -7, 5), 3)*np.maximum(tr, .25), .5)
    bk = np.maximum.reduce([c.shift(m, -.35*i, .45*i) for i in range(1, int(thick/.5)+1)]); c.solid(bk, [(0, "#1a0d05"), (.5, "#5c3812"), (1, "#b88238")], L, 2)
    um, vm = [(q[:-1, :-1]+q[1:, 1:])/2 for q in (U, V)]; n = np.stack(np.broadcast_arrays(*nrm(um, vm)), -1); n = n/np.linalg.norm(n, axis=-1, keepdims=True)
    r = np.hypot(um, vm); rim = np.clip(1-abs(r-.93)/.07, 0, 1); n[..., 0] += um/np.maximum(r, .01)*rim*(r-.93)*10; n[..., 1] += vm/np.maximum(r, .01)*rim*(r-.93)*10; n /= np.linalg.norm(n, axis=-1, keepdims=True)
    l = np.clip(n@L, 0, 1); hv = L+np.array([0, 0, 1]); hv /= np.linalg.norm(hv); sp = np.clip(n@hv, 0, 1)**30
    ca, sa = np.cos(rot), np.sin(rot); tu, tv = um*ca-vm*sa, um*sa+vm*ca; col = tex[np.clip(((tv+1)*S).astype(int), 0, 2*int(S)-1), np.clip(((tu+1)*S).astype(int), 0, 2*int(S)-1)]
    sh = (.08+1.0*l)[..., None]; col = col*(sh+(1-np.clip(sh, 0, 1))*np.array([.24, .27, .30])*.6)+sp[..., None]*np.array([.36, .33, .22])
    im = Image.fromarray((np.clip(c.px, 0, 1)*255).astype(np.uint8)); d = ImageDraw.Draw(im); q = (np.clip(col, 0, 1)*255).astype(int)
    for i in range(N):
        for j in range(N): d.polygon([(x[i, j], y[i, j]), (x[i, j+1], y[i, j+1]), (x[i+1, j+1], y[i+1, j+1]), (x[i+1, j], y[i+1, j])], fill=tuple(q[i, j]))
    c.fill((np.maximum(m, c.blur(m, .15)) > .4).astype(float), np.asarray(im, float)/255); return m
g1 = lambda t, a, b: np.exp(-((t-a)/b)**2)
def prof(v):                               # alin, kas cukuru, burun, dudaklar, cene
    nose = np.where(v < .02, g1(v, .02, .26), g1(v, .02, .075)); return 21*nose-5*g1(v, -.30, .10)+5*g1(v, -.56, .2)-4*g1(v, .16, .05)+7*g1(v, .245, .05)-1.5*g1(v, .30, .02)+6*g1(v, .36, .05)-5*g1(v, .46, .06)+9*g1(v, .62, .10)
def P(u, v):
    k = np.sqrt(np.clip(1-v*v, 1e-4, 1)); t = np.clip(u/k, 0, 1)
    half = 33+3*np.sin(v*2)-7*sm((v-.45)/.5); x = 122+u*half-6*sm((v+.2)/1.2)+t**2.2*prof(v)-3*np.sin(v*3)
    return x, 78+(v+1)*72+(1-u*u)*0-6*(1-sm((v+1)/.3))*0-(u*4)*(1-sm((v+1)/.5))+5*u*sm((v-.3)/.6)
def Nn(u, v):
    s = (v+1)/2; t = sm(s/.13); return .50*np.sin(u*2.9+.3+s*1.4)+.22*np.sin(s*9+u*2), -(1-t)*1.5-.10-.30*np.cos(s*6.0), .32+t*.72
mm = watch(P, Nn, .9, -.6, rot=.95)
kx, ky = 116, 74; c.solid(c.ellipse(kx, ky, 5, 4.4), GOLD, L, 3.4, bump=np.sin(c.X*3.2)*.25)
# ---- goz, yas ----
ex, ey = 131, 136
c.mul(np.clip(c.bump(ex, ey-1, 13, 7, 1), 0, 1)*mm, .72)
eye = c.poly([(ex-11, ey+1), (ex-5, ey-4.4), (ex+3, ey-5), (ex+10, ey-.5), (ex+3, ey+4), (ex-5, ey+4)], True); c.solid(eye, GOLD, L, 4); c.solid(c.ellipse(ex+3, ey-.6, 3.7, 4), [(0, "#120a04"), (.6, "#3d2510"), (1, "#c9a04c")], L, 3); c.fill(c.ellipse(ex+4.4, ey-2, 1, 1), "#fff8dc")
c.fill(c.stroke([(ex-13, ey+2, .8), (ex-5, ey-4.8, 2), (ex+3, ey-5.4, 2.1), (ex+11, ey-.6, .9)]), "#2a1808"); c.fill(c.stroke([(ex-11, ey+1.6, .6), (ex-4, ey+4.4, 1.1), (ex+4, ey+4.2, .9), (ex+10, ey, .5)]), "#4a2c10")
c.solid(c.stroke([(ex-14, ey-9, 1.4), (ex-3, ey-14.5, 4), (ex+9, ey-13, 3.6), (ex+17, ey-8, 1.6)]), GOLD, L, 2, bump=c.noise(.5, 1)*.8)
td = c.poly([(ex+1, ey+6), (ex+4.6, ey+15), (ex+4.2, ey+20), (ex+.6, ey+23), (ex-3.4, ey+20), (ex-3.2, ey+14.5)], True); c.mul(c.blur(c.shift(td, -2, 2), 1), .5); c.solid(td, [(0, "#3a2408"), (.45, "#b98a3c"), (.75, "#f4dc92"), (1, "#ffffff")], L, 4); c.fill(c.ellipse(ex+2, ey+14.6, .9, 2), "#ffffff", .9)
c.save("profiletime")
