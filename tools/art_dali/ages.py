"""Old Age, Adolescence, Infancy (The Three Ages) (1940) uzerine: yikik duvarin bosluklarinda uc bas."""
import numpy as np
from scipy.ndimage import distance_transform_edt
from kit import Canvas, SS, curve
c = Canvas(288, 212, seed=11); L = (-.62, -.5, .6); X, Y = c.X, c.Y
sm = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
sd = lambda m: (distance_transform_edt(m > .5)-distance_transform_edt(m <= .5))/SS      # ici arti
mir = lambda cx, h: [(cx+a, b) for a, b in h]+[(cx-a, b) for a, b in h[::-1] if a]
def relief(m, z, k=1.0):                                          # yuzun kabartmasi manzaraya isik golge olur
    v = c.light(z, L)-L[2]/np.linalg.norm(L); f = np.clip(1+k*v, .22, 1.42)[..., None]
    warm = np.where(f < 1, np.array([1, .93, .84])**((1-f)*2.2), 1.0); a = m[..., None]; c.px = np.clip(c.px*(1-a)+c.px*f*warm*a, 0, 1)

# ---- yesil gok, uzak kiyi, koy, kum ----
SKY = [(0, "#48664f"), (.35, "#7f9a70"), (.7, "#c5c78f"), (1, "#f2e2b0")]
c.vgrad(0, 92, SKY); cl = c.noise(2.4, 24); c.fill(np.clip((cl-.57)*3.2, 0, 1)*np.clip(1-Y/80, 0, 1), "#e9e3b4", .5)
c.vgrad(92, 112, [(0, "#cfd0a0"), (.5, "#a9bb9d"), (1, "#c9c99c")])
SAND = [(0, "#6b4a2e"), (.3, "#a67d52"), (.55, "#d3b080"), (.8, "#efd8a9"), (1, "#fcefce")]
sand = c.poly(list(curve([(0, 110), (50, 112), (110, 107), (180, 108), (240, 113), (288, 109)]))+[(288, 212), (0, 212)])
v = c.light(c.noise(7, 34)*7+c.noise(2.4, 13)*1.4, (-.55, -.5, .65)); c.fill(sand, c.ramp(np.clip(v*.95+.02, 0, 1), SAND))

# ---- ORTA: ergen. gok = alin, evler = goz, sutnine = burun, etegi = dudak, kum = yanak ----
MX = 142
mface = c.poly(mir(MX, [(0, 20), (24, 24), (40, 42), (45, 68), (44, 96), (39, 122), (28, 146), (14, 160), (0, 164)]), True)
def scene(face, cx, y0, eye, half, tr):                          # gok (alin), tepeler (kas), koy (goz alti), kum (yanak)
    f = c.blur(face, .7); c.vgrad(y0, eye, [(0, "#7f9c74"), (.35, "#b9c292"), (.7, "#e6d9a6"), (1, "#f6e2b2")], f)
    c.fill(f*np.clip((c.noise(1.8, 13)-.55)*4, 0, 1)*(Y < eye-8), "#fbf0cd", .75)
    d = abs(X-cx)/half; crest = eye-3+c.noise(9, 3)*2.4-9.5*np.exp(-((d-.45)/.27)**2)
    hill = f*np.clip((Y-crest)*SS*.6+.5, 0, 1); vv = c.light(c.noise(2, 3)*5+c.noise(1, 1.3)*1.4, L)
    c.fill(hill, c.ramp(np.clip(vv, 0, 1), [(0, "#7d6248"), (.5, "#bd9a6e"), (.8, "#dcc091"), (1, "#f3dfb0")]), .9)
    sea = f*np.clip((Y-eye-2.5)*2, 0, 1); c.fill(sea, "#8fb0a4", .95); c.fill(sea*np.clip((c.noise(.5, 7)-.55)*7, 0, 1), "#eef0d2", .7)
    beach = f*np.clip((Y-(eye+7.5+2.6*np.cos(d*4.2)+c.noise(9, 4)))*2.4, 0, 1); vv = c.light(c.noise(3, 15)*2+c.noise(1, 6)*.5, L)
    c.fill(np.clip(c.shift(beach, 0, -1)-beach, 0, 1), "#fffbe6", .9); c.fill(beach, c.ramp(np.clip(vv, 0, 1), [(0, "#a87c52"), (.45, "#dcb988"), (.62, "#edd09f"), (1, "#fff0ca")]))
    return hill
scene(mface, MX, 18, 87, 44, 1)
B = lambda x, y, rx, ry, h, a=0: c.bump(x, y, rx, ry, h, a)
z = 34*np.sqrt(np.clip(1-((X-MX)/50)**2, 0, 1))+B(MX, 148, 13, 9, 5)
for q in (-1, 1): z = z+B(MX+q*20, 74, 15, 5, 2.6)-B(MX+q*19, 84, 13, 7, 4.5)+B(MX+q*25, 108, 13, 13, 4)-B(MX+q*20, 134, 5, 9, 2)
z = z-B(MX, 142, 14, 3, 2)+B(MX, 90, 6, 18, 3)
relief(mface, z, .85)

# ---- SOL: bebek. kucuk, yuvarlak ----
IX = 48
iface = c.poly(mir(IX, [(0, 80), (19, 84), (32, 99), (35, 120), (38, 140), (31, 156), (15, 166), (0, 168)]), True)
scene(iface, IX, 78, 129, 35, .4)
z = 28*np.sqrt(np.clip(1-((X-IX)/42)**2, 0, 1))+B(IX, 161, 9, 5, 3.4)-B(IX, 128, 6, 5, 1.2)
for q in (-1, 1): z = z+B(IX+q*22, 145, 12, 10, 6)-B(IX+q*15, 126, 10, 6, 2.6)
relief(iface, z, .75)
for q in (-1, 1): c.fill(c.blur(c.ellipse(IX+q*23, 146, 9, 7), 4), "#d98a62", .35)

# ---- goz evleri: tonozlu ak ev, ortasinda karanlik kemerli kapi ----
def eye(x, y, w, h, r, q, brow):
    P = lambda *p: [(x+q*a*w, y+b*h) for a, b in p]
    roof = P((-1.2, .1), (-.75, -.72), (-.1, -1.1), (.5, -.92), (1.25, -.1)); g = y+h*.95
    c.fill(c.blur(c.ellipse(x+1, g+.6, w*1.15, 1.7), .7), "#5e3c24", .7)
    m = c.poly(list(curve(roof))+P((1.12, .55), (.72, .95), (-.72, .95), (-1.05, .55))); c.fill(m, "#fbf2d8"); c.fill(m*np.clip(((X-x)/w-.35)*3, 0, 1), "#c4a884", .75)
    d = np.maximum(c.ellipse(x, y-.05*h, r, r), c.poly([(x-r, y-.05*h), (x+r, y-.05*h), (x+r, g), (x-r, g)]))*m                # kemerli kapi
    c.fill(d, "#8a5a38"); k = r*.76; c.fill(np.maximum(c.ellipse(x, y, k, k), c.poly([(x-k, y), (x+k, y), (x+k, g), (x-k, g)]))*m, "#150c09")
    c.fill(c.poly([(x-r*.55, y-r*.5), (x-r*.1, y-r*.5), (x-r*.1, y-r*.02), (x-r*.55, y-r*.02)]), "#ffe9a8")
    for a in (-.74, .74): c.fill(c.poly([(x+a*w-.8, y-.6), (x+a*w+.8, y-.6), (x+a*w+.8, y+2), (x+a*w-.8, y+2)])*m, "#4a3324")     # pencere
    c.fill(c.blur(c.shift(c.stroke([(a, b, 1.6) for a, b in roof]), .3, 1), .4)*m, "#4a3222", .6)
    for ox in (-.42, .5): c.fill(c.poly([(x+ox*w-.9, y-h*1.75), (x+ox*w+.9, y-h*1.75), (x+ox*w+.9, y-h*.8), (x+ox*w-.9, y-h*.8)])*(ox*q > 0), "#e9d3a8")   # baca
    c.solid(c.stroke([(a, b, t) for (a, b), t in zip(roof, (1.2, 2.5, 3, 2.7, 1.2))]), [(0, "#3a1a10"), (.5, "#7a3a24"), (1, "#c98058")], L, 1.6, bump=.35*np.sin(X*3.2))      # kiremit cati = goz kapagi
    ts = [(x+q*w*t+c.rng.normal(0, .25), y-h*(2.05+.55*np.cos((t-.1)*1.5))+c.rng.normal(0, .5), c.rng.uniform(1.5, 2.1)*(1.12-.4*abs(t))) for t in np.linspace(-.95, 1.3, 13)]    # tepedeki agaclar = kas
    for dx, cc in ((0, "#2b2a16"), (-.5, "#66643a")): c.fill(np.maximum.reduce([c.ellipse(a+dx, b+dx, t*(.9+dx), t*(1.25+dx)) for a, b, t in ts]), cc, brow)
for q in (-1, 1): eye(MX+q*19.5, 86, 11, 4.9, 4.5, q, .95); eye(IX+q*15, 127, 8.4, 5.2, 4.7, q, .38)
def house(x, y, w, h):
    c.fill(c.poly([(x, y), (x+w*.6, y), (x+w*.6, y-h), (x, y-h)]), "#fbf0d2"); c.fill(c.poly([(x+w*.6, y), (x+w, y), (x+w, y-h), (x+w*.6, y-h)]), "#b08a62")
    c.fill(c.poly([(x-.4, y-h), (x+w*.3, y-h-1.5), (x+w*.7, y-h-1.5), (x+w+.4, y-h)]), "#a4583a"); c.fill(c.poly([(x+w*.22, y-h*.35), (x+w*.38, y-h*.35), (x+w*.38, y-h*.7), (x+w*.22, y-h*.7)]), "#3a2418")
for x, y, w, h in ((101, 88, 4, 3.4), (105, 81, 3.4, 2.6), (117, 80, 3, 2.4), (176, 82, 3.6, 3), (180, 89, 4, 3.8), (164, 80, 3, 2.4)): house(x, y, w, h)

# ---- sutnine arkadan (burun), yaninda cocuk (burnun golgeli yani), kirmizi etek (dudaklar) ----
RED = [(0, "#5a1c14"), (.4, "#a5452f"), (.7, "#d57a54"), (1, "#f5bb8c")]
c.fill(c.blur(c.ellipse(MX+1, 142.5, 15, 2.6), 1.6), "#6b3f24", .6)
up = c.poly([(MX-19, 134), (MX-11, 130), (MX-4, 127.6), (MX, 128.8), (MX+4, 127.6), (MX+11, 130), (MX+19, 134), (MX+9, 135.4), (MX, 134.6), (MX-9, 135.4)], True)
lo = c.poly([(MX-18, 134), (MX-9, 135.2), (MX, 134.8), (MX+9, 135.2), (MX+18, 134), (MX+11, 140), (MX, 142.6), (MX-11, 140)], True)
fold = .8*np.sin(X*1.25+np.sin(Y*.5))
c.solid(up, RED, L, 4, bump=fold*.7); c.mul(up, .82); c.solid(lo, RED, L, 5, bump=fold*.5+B(MX-3, 138, 8, 2, 1.2))
c.fill(c.stroke([(MX-19, 134, .5), (MX-9, 135.4, 1.3), (MX, 134.6, 1.1), (MX+9, 135.4, 1.3), (MX+19, 134, .5)]), "#36100d")
WHITE = [(0, "#8d6a4c"), (.35, "#c9a67c"), (.62, "#f0d9ae"), (1, "#fffaea")]
c.fill(c.blur(c.ellipse(MX+1, 122.5, 13, 3.2), 1.3), "#5e3820", .8)
c.solid(c.poly([(MX-4.6, 119), (MX+4.6, 119), (MX+6, 129.4), (MX, 131), (MX-6, 129.4)], True), WHITE, L, 2.4)           # onluk bagi
BLUE = [(0, "#4b5a5c"), (.35, "#8ea3a0"), (.62, "#dcdcc4"), (1, "#fffdf0")]
body = c.poly([(MX-2.6, 97), (MX+2.6, 97), (MX+6.6, 101), (MX+9, 108), (MX+12, 116), (MX+10.6, 121.4), (MX+4, 122.4), (MX, 124.2), (MX-4, 122.4), (MX-10.6, 121.4), (MX-12, 116), (MX-9, 108), (MX-6.6, 101)], True)
c.fill(c.blur(c.shift(body, 2.4, 1), 1.4), "#7a4c30", .6); c.solid(body, BLUE, L, 5, bump=B(MX-8.6, 116.5, 3, 4.6, 2.4)+B(MX+8.6, 116.5, 3, 4.6, 2.4)+B(MX, 113, 4.4, 9, 2.6))
for q in (-1, 1): c.fill(c.stroke([(MX+q*5, 104, .6), (MX+q*6, 111, 1.1), (MX+q*4.6, 120, .8)]), "#5c5a50", .7); c.fill(c.stroke([(MX-q*4.6, 100, 1.1), (MX, 109, 1.2), (MX+q*4.6, 117.4, 1)]), "#42687c", .9)
c.solid(c.stroke([(MX-5, 119.6, 1.6), (MX, 120.8, 2), (MX+5, 119.6, 1.6)]), [(0, "#33566a"), (1, "#7fa3ae")], L, 1)
c.fill(c.ellipse(MX, 97.4, 2.4, 2), "#a8683f")
c.solid(c.ellipse(MX, 92.4, 4.5, 4.9), WHITE, L, 4); c.solid(c.poly([(MX-2.6, 94.6), (MX+2.6, 94.6), (MX+1.6, 99.6), (MX-1.6, 99.6)]), WHITE, L, 1.6); c.fill(c.stroke([(MX-3.8, 94.4, .6), (MX, 95.6, .9), (MX+3.8, 94.4, .6)]), "#7a5a40", .8)       # bas ortusu
by = MX+10.4                                                       # cocuk
c.fill(c.blur(c.ellipse(by+3, 123.6, 5, 1.2), .6), "#5e3820", .7)
for a in (-1, 1): c.solid(c.stroke([(by+a, 118, 1.6), (by+a*1.1, 123, 1.3)], smooth=False), [(0, "#7a4a30"), (1, "#e7b588")], L, 1)
c.solid(c.poly([(by-2.2, 108.6), (by+2, 108.6), (by+3, 114), (by+2.6, 119), (by-2.6, 119), (by-2.8, 114)], True), [(0, "#26343c"), (.6, "#55707a"), (1, "#a9bdb8")], L, 2.4)
c.solid(c.ellipse(by, 105.6, 2.3, 2.6), [(0, "#24130c"), (.7, "#5a3420"), (1, "#a87448")], L, 2)

# ---- ag oran kadin (bebegin agzi) ----
c.fill(c.blur(c.ellipse(IX, 158, 11, 2), 1), "#7a4428", .5)
c.fill(c.blur(c.ellipse(IX+3, 147, 7, 4), 1.4), "#8a5a38", .5)
wm = c.poly([(IX-1.8, 141.4), (IX+1.8, 141.4), (IX+4.6, 144), (IX+5.6, 149), (IX+3, 151.5), (IX-3, 151.5), (IX-5.6, 149), (IX-4.6, 144)], True); c.solid(wm, BLUE, L, 3.4, bump=B(IX, 147, 2, 4, 1.4))
for q in (-1, 1): c.solid(c.stroke([(IX+q*4.4, 145, 1.7), (IX+q*5, 148.4, 1.5), (IX+q*1.6, 150, 1.3)]), [(0, "#7a4a30"), (1, "#f3c394")], L, 1)
c.solid(c.ellipse(IX, 138, 3, 3.5), WHITE, L, 3); c.solid(c.ellipse(IX, 139.2, 1.9, 2.1), [(0, "#7a4a30"), (1, "#f3c394")], L, 1.6); c.fill(c.ellipse(IX-.7, 139, .4, .4)+c.ellipse(IX+.8, 139, .4, .4), "#3a2014")
lip = c.poly([(IX-12, 151), (IX-6, 149.6), (IX-2, 149.2), (IX, 150), (IX+2, 149.2), (IX+6, 149.6), (IX+12, 151), (IX+7, 156), (IX, 158), (IX-7, 156)], True)
c.solid(lip, [(0, "#7a2c20"), (.4, "#bd5c42"), (.7, "#e59072"), (1, "#fccaa4")], L, 3.6, bump=fold*.25)
c.fill(c.stroke([(IX-12.4, 150.8, .5), (IX-5, 153, 1), (IX, 152.6, .9), (IX+5, 153, 1), (IX+12.4, 150.8, .5)]), "#541a14")
net = c.poly([(IX-10, 154), (IX, 157), (IX+10, 154), (IX+16, 160), (IX+6, 164), (IX-7, 163.4), (IX-16, 161)], True)
c.fill(net*(1-lip)*np.maximum(np.sin((X+Y)*2.0) > .7, np.sin((X-Y)*2.0) > .7), "#5e3d26", .6); c.fill(c.stroke([(IX-16, 161, .6), (IX-7, 163.6, .8), (IX+6, 164, .8), (IX+16, 160, .6)]), "#5e3d26", .6)

# ---- SAG: yasli adam. kaya yamaci = egik bas, oluklar = sakal ----
OX, OY, T = 237, 98, np.radians(7); du, dv = X-OX, Y-OY
U, V = du*np.cos(T)+dv*np.sin(T), -du*np.sin(T)+dv*np.cos(T)      # bas ekseni
R = lambda P: [(OX+p[0]*np.cos(T)-p[1]*np.sin(T), OY+p[0]*np.sin(T)+p[1]*np.cos(T))+tuple(p[2:]) for p in P]
O = lambda u, w, ru, rw, h: h*np.exp(-((U-u)/ru)**2-((V-w)/rw)**2)
oface = c.poly(R([(0, -74), (18, -71), (32, -57), (37, -36), (36, -12), (40, 2), (37, 22), (38, 44), (31, 64), (24, 78), (23, 91), (0, 95), (-17, 91), (-20, 78), (-28, 64), (-34, 46), (-35, 22), (-39, 2), (-35, -12), (-36, -36), (-31, -57), (-17, -71)]), True)
oface = np.clip((sd(oface)+(c.noise(4)-.5)*4+(c.noise(1.2)-.5)*1.4)*SS*.6+.5, 0, 1)
beard = c.blur(oface*np.clip((V-(30-14*np.clip((abs(U)-12)/18, 0, 1)-26*np.clip((abs(U)-27)/6, 0, 1)))/5, 0, 1), 1.2)
beard = np.maximum(beard, c.blur(c.poly(R([(0, 27), (10, 26), (21, 33), (25, 42), (10, 37), (0, 35), (-10, 37), (-25, 42), (-21, 33), (-10, 26)]), True), 1))
fan = U/np.clip(1.15-V/150, .4, 2); wob = c.noise(9, 7)*7; gully = np.sin(fan*.55+wob*1.5)*1.3+np.sin(fan*1.25+wob*2.6+2)*.45+c.noise(8, 1.1)*3.2+c.noise(1.6, 2.4)*1.5
z = 26*np.sqrt(np.clip(1-(U/42)**2, 0, 1))+O(0, 12, 5, 17, 9)+O(0, 21, 8, 5.5, 5)-O(0, -8, 9, 4, 1.5)+c.noise(7, 8)*8+c.noise(2.6, 4.5)*2.2+c.noise(.8, 2.6)*.5
for q in (-1, 1): z = z+O(q*15, -8, 13, 4.5, 6)-O(q*15, 4, 10, 6, 7)+O(q*15, 5, 8, 4, 4.6)+O(q*22, 17, 9, 6, 4.5)-O(q*22, 31, 7, 8, 4)+O(q*8, 24, 3.4, 3, 2)
for w in (-26, -33, -40): d = V-w-2*np.cos(U/9)-1.5*np.sin(U/5+w); z = z-1.3*.8*np.exp(-(d/1.6)**2)*np.clip(1-abs(U)/27, 0, 1)
z = z*(1-beard)+(24*np.sqrt(np.clip(1-(U/44)**2, 0, 1))+gully+O(0, 60, 18, 22, 4))*beard+O(0, 45, 12, 5, 3)
ROCK = [(0, "#2e2018"), (.25, "#66492f"), (.5, "#a88056"), (.75, "#dcbb87"), (1, "#fbecc6")]; ICE = [(0, "#6e6353"), (.3, "#a29a82"), (.55, "#cfc8ac"), (.8, "#eee8d0"), (1, "#fffdf2")]
v = np.clip((c.light(z, L)*.5+.5-.2)/.8, 0, 1); col = c.ramp(v, ROCK)*(1-beard[..., None])+c.ramp(v, ICE)*beard[..., None]
oldman = lambda: c.fill(oface, col)
def oldface():
    oldman(); c.fill(oface*(1-beard)*np.clip((c.noise(1.6, 3)-.56)*6, 0, 1)*(V < -14), "#6f7343", .7)
    for a, b in ((-20, -40), (-14, -43), (9, -52), (15, -50), (23, -36)): house(*R([(a, b)])[0], 4.4, 3.6)
    for q in (-1, 1):
        c.fill(c.blur(c.stroke(R([(q*5, -2, 3), (q*13, -4.4, 4), (q*24, -1, 2.4)])), 1.4), "#2a1a12", .65)
        cr = c.poly(R([(q*4.6, 5.4), (q*9, 7.4), (q*14.5, 8.2), (q*20, 7.4), (q*26, 4), (q*21.5, 10.4), (q*14.5, 12.2), (q*8.5, 10)]), True)      # asagi bakan goz = kayadaki yarik
        c.fill(c.blur(cr, 1), "#3a2418", .7); c.fill(cr*np.clip(.62+c.noise(.9, 1.6)*.7, 0, 1), "#180d09")
        c.fill(c.blur(c.stroke(R([(q*7, 4, .8), (q*14, 5.6, 2), (q*21, 4, .8)])), .7), "#ecd0a0", .55)
        c.fill(c.blur(c.stroke(R([(q*8, 13, .6), (q*15, 15.6, 1.2), (q*22, 12.6, .6)])), .5), "#4a3020", .55)
        c.solid(c.stroke(R([(q*4, -7, 2), (q*12, -11.4, 3.8), (q*21, -9.4, 3.4), (q*28, -3, 1.4)])), ICE, L, 2, bump=c.noise(.8, .6)*1.6)     # ak kaslar
        c.fill(c.blur(c.ellipse(*R([(q*4.4, 26.5)])[0], 2.2, 1.1), .3), "#1d110c", .85)
    c.fill(c.blur(c.stroke(R([(-12, 39.5, .8), (-5, 40, 2.4), (5, 40, 2.4), (12, 39.5, .8)])), .4), "#2a1712", .9)
    c.solid(c.stroke(R([(-7, 42.6, 1.2), (0, 43.6, 2.4), (7, 42.6, 1.2)])), [(0, "#5a3222"), (1, "#d19a72")], L, 1.4)

# ---- duvar: tugla orgusu, ustu yikik, uc bosluk ----
BW, BH = 9.4, 4.7; row = np.floor(Y/BH); bx = X/BW+(row % 2)*.5+.13*np.sin(row*2.3); colm = np.floor(bx)
rnd = c.rng.random((60, 40)); br = rnd[row.astype(int) % 60, colm.astype(int) % 40]; br2 = rnd[(row.astype(int)*7+3) % 60, (colm.astype(int)+11) % 40]
def ragged(s, k=2.6): return np.clip((s+(br-.5)*k+(c.noise(1.1)-.5)*1.4)*SS*.6+.5, 0, 1)
top = np.interp(X, [0, 14, 30, 60, 78, 86, 91, 97, 120, 150, 176, 188, 194, 199, 206, 264, 272, 280, 288], [66, 60, 66, 69, 62, 44, 24, 12, 7, 9, 7, 16, 34, 54, 70, 74, 60, 48, 52])
cxb = np.clip((colm+.5-(row % 2)*.5-.13*np.sin(row*2.3))*BW, 0, 288); wall = ((row+.5)*BH > np.interp(cxb, X[0], top[0])).astype(float)*np.clip((188-Y+(br-.5)*3)*SS*.5, 0, 1)
mneck = c.poly([(MX-17, 140), (MX+17, 140), (MX+18, 176), (MX+30, 190), (MX-30, 190), (MX-18, 176)]); ineck = c.poly([(IX-12, 150), (IX+12, 150), (IX+13, 178), (IX+24, 190), (IX-24, 190), (IX-13, 178)])
ohole = c.poly([(196, 40), (278, 40), (281, 100), (280, 140), (272, 166), (268, 190), (200, 190), (199, 166), (193, 140), (194, 100)])
mo, io = np.maximum(mface, mneck), np.maximum(iface, ineck); holes = np.maximum.reduce([mo, io, ohole])
for f, x, y, w in ((mface, MX, 176, 20), (iface, IX, 176, 14)):   # cenenin altindaki golge = boyun
    n = (mneck if x == MX else ineck)*(1-f); c.fill(n*(1-sm((Y-166)/24)*.75), "#6d4327", .85); c.fill(c.blur(f*(Y > 150)*(1-c.shift(f, 0, -1.4)), .5), "#5a3420", .5)
c.fill(c.blur(c.shift(oface, 5, 2), 3)*(Y > 112)*ohole, "#6b4a30", .55); c.fill(c.blur(c.ellipse(OX-4, 190, 30, 4), 2), "#5e3c24", .75); oldface()
c.fill(oface*c.blur((Y > 183).astype(float), 3), "#d9bd8d", .7)
op = 1-ragged(-sd(holes)); W = wall*(1-op)
z = np.minimum(np.minimum(bx-colm, 1-(bx-colm))*BW, np.minimum(Y/BH-row, 1-(Y/BH-row))*BH); mort = np.clip(1-z/.75, 0, 1)
zz = np.clip(z, 0, 1.3)*1.1+br2*.8+c.noise(1.1)*.8+c.noise(14)*7
v = np.clip((c.light(zz, L)*.5+.5-.2)/.8, 0, 1); BR = [(0, "#24150e"), (.3, "#4f3120"), (.55, "#7e5235"), (.8, "#ae7c50"), (1, "#dcb383")]
cb = c.ramp(np.clip(v*.86-.09+(br-.5)*.2, 0, 1), BR)*(1-mort[..., None]*.42)
# duvarin kalinligi: solda ve ustte karanlik ic yuz
rev = np.clip(op*wall-c.shift(op, 2.6, 2.2), 0, 1)*(1-ohole)*(Y < 172); c.fill(c.blur(rev, .3), "#2b1a11", .92)
c.fill(c.blur(W, 1.6)*(1-W)*np.maximum(mface, iface), "#4a2c1a", .55)
c.fill(W, cb); edge = np.clip(W-c.shift(W, 1.1, 1.1), 0, 1); c.fill(edge, "#e2ba86", .5)
c.fill(W*np.clip((c.noise(8)-.6)*4, 0, 1), "#6a6a3e", .3)

# ---- ergenin saci: boslugun ustunden sarkan agac dallari ----
r = c.rng; leaves = []
for _ in range(1500):
    a = r.uniform(-2.0, 2.0); o = r.uniform(-7, 5)+4*np.sin(a*5+1)*.6; px = MX+(46-o)*np.sin(a*.80); py = 66-(48-o)*np.cos(a*.80)+max(0, abs(a)-1.4)*16
    if a > -.9 and a < .5: py += 5*np.cos((a+.2)*2.2)
    leaves.append((px, py, r.uniform(1, 2.1), r.uniform(.6, 1.2), r.uniform(0, 3.14)))
def lf(d, L_):
    for x, y, p, q, a in L_:
        t = np.linspace(0, 6.28, 9)[:-1]; d.polygon([((x+p*np.cos(s)*np.cos(a)-q*np.sin(s)*np.sin(a))*SS, (y+p*np.cos(s)*np.sin(a)+q*np.sin(s)*np.cos(a))*SS) for s in t], fill=255)
for k, (cc, al) in enumerate((("#1f1c10", 1), ("#3f3b20", .95), ("#6f6a38", .9), ("#a89c58", .8))):
    part = leaves[:[1500, 800, 380, 110][k]]; m = c._draw(lambda d: lf(d, [(x-.5*k, y-.5*k, p, q, a) for x, y, p, q, a in part]))
    if k == 0: c.fill(c.blur(c.shift(m, 1.6, 2.6), 1.6), "#5a4024", .5)
    c.fill(m, cc, al)
# bebegin perceminde bir tutam kuru ot
for i in range(26):
    a = r.uniform(-1, 1); x = IX+a*11; c.fill(c.stroke([(x, 79, .8), (x+a*2+1, 86, .7), (x+a*5+3, 91+r.uniform(-2, 3), .3)]), ("#7d6230", "#b08d48", "#d8b86a")[i % 3], .9)

# ---- on kum, duvar dibi, dokulen tuglalar ----
g = c.poly(list(curve([(0, 186), (40, 189), (90, 185), (142, 190), (190, 186), (240, 190), (288, 185)]))+[(288, 212), (0, 212)])
v = c.light(c.noise(5, 26)*7+c.noise(1.6, 8)*1.2, (-.55, -.5, .65)); c.fill(g, c.ramp(np.clip(v*.95-.04-.16*sm((Y-196)/20), 0, 1), SAND))
c.fill(c.blur(c.shift(W, 3, 5), 2)*g*(Y < 200), "#5a3a22", .6)
for i in range(46):
    k = r.choice([84, 98, 182, 196, 276, 6, 110, 174]); x = k+r.normal(0, 9); y = 187+abs(r.normal(0, 7)); s = 1.6+(y-186)*.13; a = r.uniform(-.5, .5)
    if y > 207: continue
    q = np.array([(-1.7, -.8), (1.5, -.9), (1.8, .8), (-1.5, .9)])*s; q = [(x+p[0]*np.cos(a)-p[1]*np.sin(a), y+p[0]*np.sin(a)+p[1]*np.cos(a)) for p in q]
    m = c.poly(q); c.fill(c.blur(c.shift(m, 1.4, 1), .6), "#4a2e1c", .6); c.solid(m, BR, L, 1.4, bump=c.noise(.8)*.5)
for i in range(40):
    x, y = OX-11+r.normal(0, 13), 188+abs(r.normal(0, 2.6)); t = r.uniform(.7, 1.9); c.fill(c.blur(c.ellipse(x+t*.8, y+t*.5, t*1.4, t*.6), .4), "#5a3a22", .6); c.solid(c.ellipse(x, y, t*1.2, t), ICE, L, 1.2)
c.mul(np.clip((Y-200)/14, 0, 1), .82)
c.save("ages")
