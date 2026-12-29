"""Hitchcock'un Spellbound (1945) filmi icin boyanan goz dolu dev perde uzerine: kivrimli kumasta her yone bakan gozler."""
import numpy as np
from scipy.ndimage import map_coordinates
from kit import Canvas, SS, curve, rgb
c = Canvas(288, 176, seed=21); L = np.array([-.52, -.62, .59]); L /= np.linalg.norm(L); rng = np.random.default_rng(8)

# ---- kumasin boyali zemini ----
c.vgrad(0, 176, [(0, "#0d1119"), (.4, "#1f2933"), (.72, "#3a444a"), (1, "#20262d")])
n = c.noise(16, 40); c.fill(np.clip((n-.5)*3, 0, 1), "#55605f", .35); c.fill(np.clip((.45-n)*3, 0, 1), "#07090e", .5)

BALL = [(0, "#1c1e25"), (.25, "#5e605f"), (.5, "#aaa596"), (.75, "#e6dfca"), (1, "#fffdf0")]
LID = [(0, "#241d1d"), (.35, "#6b584e"), (.62, "#ab9280"), (.85, "#ddc8b0"), (1, "#f8ecd8")]
IRIS = {"b": ("#1a100c", "#5a3a22", "#b98548"), "g": ("#10161c", "#39505c", "#93b0b4"), "o": ("#141510", "#4a4c30", "#a9a56c")}
def eye(x, y, R, gx, gy, kind, ir="b", rot=0, up=.45, lo=.62, lash=1):
    """kind: 'ball' ciplak goz yuvari, 'lid' kapakli ve kirpikli goz. gx, gy bakis yonu; rot derece."""
    a = np.radians(rot); ca, sa = np.cos(a), np.sin(a); P = lambda u, v: (x+R*(u*ca-v*sa), y+R*(u*sa+v*ca))
    m = c.ellipse(x, y, R, R); c.mul(c.blur(c.ellipse(x+R*.28, y+R*.34, R*1.12, R*1.08), R*.16)*(1-m), .28)
    dx, dy = (c.X-x)/R, (c.Y-y)/R; rr = np.hypot(dx, dy); zz = np.sqrt(np.clip(1-rr*rr, 0, 1)); l = np.clip((dx*L[0]+dy*L[1]+zz*L[2])*.62+.36, 0, 1)
    c.fill(m, c.ramp(l, BALL)); c.fill(m*np.clip((rr-.8)*4, 0, 1)*np.clip(dx*.6+dy*.8, 0, 1), "#7f98a0", .5)
    # damarlar
    if R > 11:
        for _ in range(9 if R > 20 else 5):
            t = rng.uniform(0, 6.28); q = [(x+R*np.cos(t+.10*k*rng.normal())*(.97-.13*k), y+R*np.sin(t+.10*k*rng.normal())*(.97-.13*k), .75-.14*k) for k in range(4)]; c.fill(c.stroke(q)*m, "#8f3c30", .5)
    # iris: kureye gore basilmis
    g = np.hypot(gx, gy); th = np.degrees(np.arctan2(gy, gx)) if g > .01 else 0; ix, iy = x+gx*R, y+gy*R; ri = R*.47; k = np.sqrt(max(1-g*g, .15)); d0, d1, d2 = IRIS[ir]
    im = c.ellipse(ix, iy, ri*k, ri, th)*m; b = np.radians(th); u = ((c.X-ix)*np.cos(b)+(c.Y-iy)*np.sin(b))/(ri*k); v = (-(c.X-ix)*np.sin(b)+(c.Y-iy)*np.cos(b))/ri; q = np.hypot(u, v); an = np.arctan2(v, u)
    f = np.clip(.25+.55*np.clip((u*-L[0]+v*-L[1])*.6+.35, 0, 1)+.13*np.sin(an*23+2*np.sin(an*7))+.12*np.sin(an*41), 0, 1)
    c.fill(im, c.ramp(f, [(0, d0), (.5, d1), (1, d2)])); c.fill(im*np.clip((q-.8)*5, 0, 1), d0, .85); c.fill(c.ellipse(ix, iy, ri*.46*k, ri*.46, th)*m, "#05060a")
    # kapaklar
    if kind == "lid":
        ts = np.linspace(-1.02, 1.02, 40); U = lambda s: -up*np.cos(s*np.pi/2)**.85 if abs(s) < 1 else 0.; D = lambda s: lo*np.cos(s*np.pi/2)**.95 if abs(s) < 1 else 0.
        big = [P(1.16*np.cos(t), 1.12*np.sin(t)) for t in np.linspace(0, 6.28, 60)]; op = c.poly([P(s*1.08, U(s)) for s in ts]+[P(s*1.08, D(s)) for s in ts[::-1]])
        sh = np.clip(c.blur(1-op, R*.09)*1.5, 0, 1)*op*np.clip(.75-((c.X-x)*-sa+(c.Y-y)*ca)/R, 0, 1); c.mul(sh, .38)
        lm = np.clip(c.poly(big)-op, 0, 1); uu, vv = ((c.X-x)*ca+(c.Y-y)*sa)/R, (-(c.X-x)*sa+(c.Y-y)*ca)/R; z = np.sqrt(np.clip(1.5-uu*uu-vv*vv, 0, 9))*R*.85
        z = z-c.blur(c.stroke([P(s*1.0, U(s)-.24-.1*np.cos(s*1.5))+(R*.05,) for s in ts]), R*.03)*R*.12-c.blur(c.stroke([P(s*.9, D(s)+.2)+(R*.04,) for s in ts]), R*.03)*R*.08
        c.solid(lm, LID, L, R*.10, bump=z); c.fill(c.stroke([P(s*1.08, D(s)+.02)+(R*.05,) for s in ts]), "#e6b9a0", .7); c.fill(c.stroke([P(s*1.08, U(s))+(R*(.03+.06*np.cos(s*1.5)),) for s in ts]), "#120c0d", .95)
        # orak gibi kirpikler
        if lash:
            nl = 11 if R > 15 else 8; S = np.zeros_like(c.X)
            for s in np.linspace(-.86, .9, nl):
                h = .62*(.72+.4*np.cos(s*1.3)); S = np.maximum(S, c.stroke([P(s*1.06, U(s))+(R*.085,), P(s*1.16+.05*s, U(s)-h*.45)+(R*.07,), P(s*1.42+.10*np.sign(s), U(s)-h*.86)+(R*.045,), P(s*1.72+.16*np.sign(s), U(s)-h*1.02)+(R*.012,)]))
            c.mul(c.blur(c.shift(S, R*.07, R*.09), R*.03), .55); c.fill(S, "#0b080a"); c.fill(c.shift(S, R*.02, R*.02)*(1-c.shift(S, -R*.02, -R*.02)), "#8d7a68", .5)
            for s in np.linspace(-.7, .8, nl-3): c.fill(c.stroke([P(s*1.05, D(s)+.02)+(R*.045,), P(s*1.2, D(s)+.17)+(R*.03,), P(s*1.42, D(s)+.25)+(R*.01,)]), "#0f0b0c", .9)
    vis = m if kind == "ball" else m*op
    c.fill(c.ellipse(ix-ri*.34, iy-ri*.36, ri*.17, ri*.22, 30)*vis, "#ffffff"); c.fill(c.blur(c.ellipse(ix+ri*.4, iy+ri*.42, ri*.24, ri*.13, -40), R*.02)*vis, "#cfd8d2", .45)

# ---- uzaktan yakina: once kucukler, sonra buyukler ----
far = [(14, 14, 7, .3, .1, "ball", "g"), (44, 9, 6, -.2, .3, "lid", "b"), (76, 13, 8, .1, .35, "ball", "b"), (112, 8, 6, .4, 0, "ball", "o"), (143, 14, 7.5, -.3, .2, "lid", "g"), (176, 8, 6, 0, .4, "ball", "b"), (207, 13, 8, .35, .15, "lid", "o"), (238, 8, 6, -.4, .1, "ball", "g"), (272, 14, 8, -.3, .3, "ball", "b"),
       (62, 32, 8, .4, -.1, "ball", "g"), (128, 31, 8.4, .1, -.3, "ball", "b"), (190, 31, 9, -.35, .2, "ball", "g"), (8, 98, 8, .4, -.2, "ball", "b"), (282, 104, 9, -.45, 0, "ball", "o"), (143, 168, 9, .1, -.45, "ball", "g"), (10, 164, 9, .3, -.3, "lid", "o"), (224, 122, 8, .3, .2, "ball", "b"), (100, 116, 8, -.4, .1, "ball", "o"), (174, 104, 7.4, .3, -.3, "ball", "o")]
for e in far: eye(*e[:7], rot=rng.uniform(-16, 16))
c.fill(np.ones_like(c.X), "#27313a", .34)
eye(28, 46, 15, .25, .12, "lid", "g", -10); eye(94, 45, 14, -.30, .22, "lid", "b", 8); eye(160, 50, 13, .1, .42, "ball", "b"); eye(222, 42, 16, -.12, .20, "lid", "b", -6); eye(268, 50, 13, -.42, -.1, "ball", "g")
eye(118, 146, 17, .32, -.24, "ball", "g"); eye(42, 140, 19, .34, .05, "ball", "b"); eye(262, 150, 20, -.36, -.18, "lid", "g", 10)
eye(66, 88, 24, .12, .05, "lid", "b", -5, .5, .66); eye(196, 142, 23, -.12, -.10, "lid", "o", 6, .42, .6); eye(144, 97, 19, -.38, .10, "ball", "b"); eye(236, 88, 27, -.22, .10, "lid", "b", 4, .52, .66)

# ---- boyali kumas kivrilir: once kaydir, sonra kivrim isigi ----
x = c.X[0]; w = np.cumsum(.75+.5*np.sin(x/19+.8*np.sin(x/41)))/SS; ph = x/9.2+1.5*np.sin(x/37+1)+.7*np.sin(x/13.5); fall = np.clip((c.Y+30)/150, .25, 1.1)
sway = 1.1*np.sin(c.Y/47+x/60); amp = (.75+.45*np.sin(x/53+2))*fall; dx = 1.7*amp*np.cos(ph+c.Y/210)+sway; dy = .9*amp*np.sin(ph+c.Y/210)
crd = [np.clip((c.Y+dy)*SS, 0, c.H-1), np.clip((c.X+dx)*SS, 0, c.W-1)]; c.px = np.stack([map_coordinates(c.px[..., i], crd, order=1) for i in range(3)], -1)
z = 3.4*amp*np.sin(ph+c.Y/210); l = c.light(z, (-.62, -.12, .62)); base = .62/np.linalg.norm([.62, .12, .62]); s = np.clip(l/base, 0, 1.5)
c.px = c.px*(.30+.72*s)[..., None]+np.clip(s-1.12, 0, 1)[..., None]*rgb("#c9c2a8")*.16
# ust ve kenarlar kararir
v = np.clip(1.08-((c.X-150)/200)**2*.62-((c.Y-92)/140)**2*.55, 0, 1); c.px = np.clip(c.px*v[..., None]*1.12, 0, 1)
c.save("spellbound")
