"""Galatea of the Spheres (1952) uzerine: once isikli bir bas kurulur, sonra derine giden kurelere islenir."""
import os
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, gaussian_filter, zoom
from kit import Canvas, SS, rgb
c = Canvas(224, 272, seed=5); W, H = c.w, c.h
nrmz = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
KEY = nrmz(np.array([-.50, .52, .74]))

# ---- 1) bas: mesafe alani (x sag, y yukari, z bize) ----
def rot(yaw, pitch, roll):
    a, b, g = np.radians([yaw, pitch, roll])
    Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); Rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    return np.array([[np.cos(g), -np.sin(g), 0], [np.sin(g), np.cos(g), 0], [0, 0, 1]])@Ry@Rx
R = rot(-27, 13, 9); S = 78.; CX, CY = 119., 112.       # bir birim = S nokta
def ell(p, o, r):
    q = p-np.array(o); r = np.array(r); a = np.linalg.norm(q/r, axis=-1); b = np.linalg.norm(q/r**2, axis=-1); return a*(a-1)/np.maximum(b, 1e-6)
def cap(p, a, b, ra, rb):
    a, b = np.array(a), np.array(b); t = np.clip((p-a)@(b-a)/((b-a)@(b-a)), 0, 1); return np.linalg.norm(p-a-t[..., None]*(b-a), axis=-1)-(ra+(rb-ra)*t)
def un(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b+(a-b)*h-k*h*(1-h)
def cut(a, b, k): return -un(-a, b, k)
def face(q):
    m = q.copy(); m[..., 0] = abs(m[..., 0])
    d = un(ell(q, (0, .36, -.12), (.74, .80, .88)), ell(q, (0, -.16, .10), (.60, .90, .70)), .15)
    d = un(d, ell(q, (0, -.90, .46), (.19, .15, .17)), .26)
    d = un(d, ell(m, (.35, -.17, .47), (.22, .20, .22)), .16)
    d = cut(d, ell(m, (.27, .03, .93), (.19, .11, .20)), .14)
    d = un(d, ell(m, (.27, .19, .635), (.22, .055, .10)), .11)
    d = un(d, ell(m, (.275, .005, .575), (.165, .125, .165)), .035)
    d = un(d, cap(q, (0, .17, .72), (0, -.25, .93), .050, .078), .09)
    d = un(d, ell(m, (.085, -.275, .86), (.055, .048, .075)), .045)
    d = un(d, ell(q, (0, -.53, .62), (.25, .20, .17)), .12)
    d = un(d, ell(m, (.055, -.487, .79), (.135, .046, .062)), .03)
    d = un(d, ell(q, (0, -.585, .785), (.145, .058, .068)), .025)
    return d
def hairwave(q):
    a = np.arctan2(q[..., 0]-.12, q[..., 1]+.25); r = np.hypot(q[..., 0], q[..., 1]+.1)
    return a*2.6+1.5*np.sin(r*7.5+1.2*np.sign(a))*np.clip(r-.3, 0, .8)
def hair(q):
    d = ell(q, (0, .42, -.16), (.90, .86, .98))
    for s in (-1, 1):
        d = un(d, ell(q, (.76*s, -.18, -.08), (.27, .72, .52)), .16); d = un(d, ell(q, (.74*s, -.84, -.16), (.30, .42, .42)), .14)
    d = cut(d, ell(q, (.02, -.20, .95), (.66, .98, .98)), .05)
    return d
def body(p):
    d = cap(p, (.0, -.55, -.35), (.06, -1.6, -.42), .33, .37)
    for s in (-1, 1): d = un(d, cap(p, (.06+.12*s, -1.50, -.44), (.06+1.02*s, -1.98, -.5), .25, .33), .34)
    return un(d, ell(p, (.06, -2.45, -.5), (1.15, .85, .5)), .2)
def scene(p):
    q = p@R                                                     # dunya -> bas
    return np.stack([face(q), body(p), hair(q)-.026*np.sin(hairwave(q)*6)], -1)
K = 2; gy, gx = np.mgrid[0:H*K, 0:W*K]/K
P = np.stack([(gx-CX)/S, (CY-gy)/S, np.full(gx.shape, 1.7)], -1).reshape(-1, 3)
live = np.arange(len(P))
for i in range(70):
    d = scene(P[live]).min(-1); P[live, 2] -= d*.8; live = live[(d > .002) & (P[live, 2] > -1.6)]
    if not len(live): break
ok = P[:, 2] > -1.5; p = P[ok]; dd = scene(p); who = dd.argmin(-1); e = .004
f = lambda v: scene(v).min(-1)
n = nrmz(np.stack([f(p+np.eye(3)[i]*e)-f(p-np.eye(3)[i]*e) for i in range(3)], -1))
sh = np.ones(len(p)); t = .05                                    # yumusak golge
for i in range(16): d = f(p+KEY*t); sh = np.minimum(sh, np.clip(6*d/t+.45, 0, 1)); t += .065
ao = np.clip(1-1.5*sum((h-f(p+n*h))*w for h, w in ((.07, 1.4), (.18, .7))), .25, 1)
q = p@R; mx = abs(q[:, 0]); y = q[:, 1]
SKIN, HAIR = [(0, "#4a2620"), (.25, "#8f5642"), (.5, "#d09a78"), (.75, "#efc49c"), (1, "#fde4c6")], [(0, "#321a14"), (.28, "#70401f"), (.5, "#b0743a"), (.76, "#e2ae62"), (1, "#ffe6a4")]
v = np.clip(n@KEY, 0, 1)*sh*.74+(.24+.06*n[:, 1]+.13*np.clip(n[:, 2], 0, 1)+.07*np.clip(n[:, 0], 0, 1))*ao
col = c.ramp(np.clip(v*.94, 0, 1), SKIN); g = who == 2
nk = (who == 1)*np.exp(-np.clip(face(q)-.02, 0, 9)/.22); col *= 1-nk[:, None]*np.array([.58, .66, .62])   # cene altinda golge
hw = hairwave(q); col[g] = c.ramp(np.clip(v*.95+.13*np.sin(hw*6)+.08*np.sin(hw*21)+.05*np.sin(hw*47), 0, 1), HAIR)[g]
def tint(m, k, a):
    global col; m = np.clip(m, 0, 1)*(who == 0)*a; col = col*(1-m[:, None])+col*rgb(k)*m[:, None]*1.0
fr = q[:, 2] > .3
lipm = (mx < .21)*np.clip((1-(mx/.21)**2-((y+.538)/.10)**2)*5, 0, 1)*fr; tint(lipm, "#e0483f", .95)
tint(np.exp(-((y+.533+.02*np.cos(mx*18))/.011)**2)*(mx < .20)*fr, "#4a1418", .95)
tint(np.exp(-((mx-.40)/.17)**2-((y+.26)/.15)**2)*fr, "#f0a088", .5)
br = .245-.55*np.clip(mx-.30, 0, 1)**1.2-.10*(mx-.28)**2; tint(np.exp(-((y-br)/(.026-.022*np.clip((mx-.2)/.3, 0, 1)))**2)*(mx > .11)*(mx < .50)*fr, "#4a2616", .9)
ly = -.062-.036*np.sqrt(np.clip(1-((mx-.275)/.18)**2, 0, 1)); tint(np.exp(-((y-ly)/.020)**2)*(abs(mx-.285) < .185)*fr, "#1c0a08", 1)
tint(np.exp(-((y-ly+.035)/.03)**2)*(abs(mx-.30) < .19)*fr*((mx*160 % 5) < 2.4), "#2c120c", .75)
tint(np.exp(-((mx-.075)/.035)**2-((y+.325)/.022)**2)*fr, "#4a1c16", .9)
tint(np.exp(-((q[:, 0]-.115-.12*np.clip(-y, 0, .3))/.05)**2)*np.clip((.2-y)*6, 0, 1)*np.clip((y+.36)*9, 0, 1)*fr, "#a8644c", .6)
tint(np.exp(-((mx-.275)/.15)**2-((y-.115)/.045)**2)*fr, "#a8624e", .55)
tint(np.exp(-((y+.665)/.03)**2-(mx/.12)**2)*fr, "#a8644c", .6)
tint(np.exp(-((y-.085)/.018)**2)*(abs(mx-.275) < .16)*fr, "#8a4a38", .6)
head = np.zeros((H*K*W*K, 3)); mask = np.zeros(H*K*W*K); kind = np.full(H*K*W*K, -1); head[ok] = col; mask[ok] = 1; kind[ok] = who
head, mask, kind = head.reshape(H*K, W*K, 3), mask.reshape(H*K, W*K), kind.reshape(H*K, W*K)
if os.environ.get("BAS"): Image.fromarray((np.clip(head+(1-mask[..., None])*.6, 0, 1)*255).astype(np.uint8)).save(os.environ["BAS"]); raise SystemExit

# ---- 2) gok ve deniz ----
HZ = 196; one = np.ones_like(c.X)
c.vgrad(0, HZ, [(0, "#1f4f8c"), (.35, "#3f82b8"), (.7, "#86b9cf"), (.93, "#d3e2d2"), (1, "#eee6c2")])
c.vgrad(HZ, H+1, [(0, "#8fc0c0"), (.05, "#4f97a8"), (.4, "#2b6c88"), (1, "#123a58")])
c.fill((c.Y > HZ)*np.clip((c.noise(.5, 12)-.58)*4, 0, 1), "#bfe0d8", .4)

# ---- 3) kafes: halkalar VX, VY noktasina dogru kuculur ----
VX, VY = 152., 112.; N = 68
full = lambda a, o=1: np.clip(zoom(a, (2, 2)+(1,)*(a.ndim-2), order=o), 0, 1)
T, M = full(head), full(mask); F = full(((kind == 0) & (mask > .5)).astype(float)); G = full((kind == 2).astype(float))
ix = distance_transform_edt(M < .97, return_distances=False, return_indices=True); T = np.where(M[..., None] > .97, T, gaussian_filter(T[ix[0], ix[1]], (4, 4, 0)))
DE = distance_transform_edt(M > .5)/SS                          # kenara uzaklik: disa dogru kureler dagilir
# aralardan bas silueti, golgede ve maviye donuk gorunur
c.fill(c.blur(M, 1.2)*np.clip((250-c.Y)/50, 0, 1), T*np.where(F[..., None] > .5, .52, .30)*np.array([.95, 1, 1.15])+np.array([.03, .10, .20]), .84*c.blur(np.where((G > .02) | (M < .5), .80*np.clip((DE-5)/16, 0, 1), 1.), .8))
at = lambda A, x, y: A[int(np.clip(y*SS, 0, c.H-1)), int(np.clip(x*SS, 0, c.W-1))]
def ball(x, y, r, dim=1., base=None):
    x0, x1, y0, y1 = [int(v) for v in (max((x-r*1.7)*SS, 0), min((x+r*1.7)*SS+2, c.W), max((y-r*1.7)*SS, 0), min((y+r*1.7)*SS+2, c.H))]
    if x1 <= x0 or y1 <= y0: return
    sl = np.s_[y0:y1, x0:x1]; X, Y = c.X[sl], c.Y[sl]; u, v = (X-x)/r, (Y-y)/r; rr = np.hypot(u, v)
    s = np.clip(1.25-np.hypot(u-.28, v-.34), 0, 1)**1.5*.55; c.px[sl] *= 1-(s*(rr > .9))[..., None]*np.array([1, .9, .7])  # arkaya dusen golge
    m = np.clip((1-rr)*r*SS+.5, 0, 1)[..., None]; z = np.sqrt(np.clip(1-rr**2, 0, 1)); l = -.50*u-.52*v+.69*z
    if base is None:
        k = .92+.16*rr**2; iy = np.clip((y+(Y-y)*k)*SS, 0, c.H-1).astype(int); ix = np.clip((x+(X-x)*k)*SS, 0, c.W-1).astype(int); t = T[iy, ix]
    else: t = np.broadcast_to(base, X.shape+(3,))
    sh = np.clip(.52+.62*np.clip(l, 0, 1), 0, 1.1)[..., None]
    out = t*sh+(1-np.clip(sh, 0, 1))*np.array([.05, .10, .20])+np.clip(rr-.72, 0, 1)[..., None]*np.clip(u+v, 0, 1)[..., None]*np.array([.25, .55, .8])*.9
    out = out+(np.clip(l, 0, 1)**26*.42)[..., None]
    c.px[sl] = c.px[sl]*(1-m)+np.clip(out*dim, 0, 1)*m
SKY = [rgb(k) for k in ("#5fa3cf", "#8cc4dc", "#3b79b4", "#d8e6e0", "#c99a58", "#7fb7c4")]; SEA = [rgb(k) for k in ("#3f8f9c", "#6fb8b0", "#2a6688", "#b9a468", "#87c0c8")]
ratio = 1-2*np.pi*1.06/N; rings = [330*ratio**k for k in range(60) if 330*ratio**k > 1.2][::-1]
for layer in (0, 1):
    for j, w in enumerate(rings):
        if layer == 0: w *= ratio**.5
        for i in range(N):
            a = (i+.5*(layer == 0))*2*np.pi/N; ca, sa = np.cos(a), np.sin(a); g = (abs(ca)**3+abs(sa)**3)**(-1/3)
            x, y = VX+w*g*ca, VY+w*g*sa; sp = w*g*2*np.pi/N
            if not (-20 < x < W+20 and -20 < y < H+20): continue
            r = sp*(.455 if layer else .33); inside = at(M, np.clip(x, 0, W-1), np.clip(y, 0, H-1)) > .5; h = c.rng.random(2)
            fade = np.clip((y-222)/60, 0, 1)
            if inside and at(G, np.clip(x, 0, W-1), np.clip(y, 0, H-1)) > .5:
                loose = np.clip(1-at(DE, x, y)/22, 0, 1)*np.clip((abs(x-VX)+abs(y-VY))/60-.3, 0, 1); r *= 1-.30*loose*h[1]; x += (h[1]-.4)*7*loose**2; y += (h[0]-.6)*5*loose**2
                if h[0] < .20*loose: continue
            if inside and h[0] > fade*.75: ball(x, y, r*(1-.25*fade), 1 if layer else .62)
            elif h[0] < (.62 if layer else .4):
                P0 = SKY if y < HZ else SEA; b = P0[int(h[1]*len(P0))]; ball(x, y, r*(.45+.40*h[1]), .97 if layer else .75, b)
c.save("galatea", colors=128)
