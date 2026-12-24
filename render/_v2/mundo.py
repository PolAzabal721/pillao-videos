# Piezas de exterior, vehículos y retro (24-dic). Se carga después de decorados.py y sets.py.
def pixel(p, filas, pal, s=.2, d=.2, em=.9, pos=(0, 0, 0)):
    """Dibujo de cubos: filas de texto (una letra = un color; '.' = vacío). Centrado en X, apoyado en Z=0, mira a −Y."""
    v = vac(pos, p); n = len(filas)
    for f, l in enumerate(filas):
        c = 0
        while c < len(l):
            if l[c] in ". ": c += 1; continue
            k = c
            while k < len(l) and l[k] == l[c]: k += 1
            caja(((k - c) * s, d, s), (((c + k) / 2 - len(l) / 2) * s, 0, (n - f - .5) * s), mat(pal[l[c]], .6, 0, em), v, 0, seg=1); c = k
    return v
def hoyo(g, x0, x1, y0, y1, m, m2, prof=3.2, a=60, f0=-14, f1=50, gr=.4):
    """Suelo con un hoyo rectangular de verdad."""
    for q in (((x0 + a) , f1 - f0, (x0 - a) / 2, (f0 + f1) / 2), ((a - x1), f1 - f0, (x1 + a) / 2, (f0 + f1) / 2), (x1 - x0, y0 - f0, (x0 + x1) / 2, (y0 + f0) / 2), (x1 - x0, f1 - y1, (x0 + x1) / 2, (f1 + y1) / 2)): caja((q[0], q[1], gr), (q[2], q[3], -gr / 2), m, g, 0)
    cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0; caja((w, .2, prof), (cx, y1 + .1, -prof / 2), m2, g, 0); caja((w, .2, prof), (cx, y0 - .1, -prof / 2), m2, g, 0); [caja((.2, h, prof), (x, cy, -prof / 2), m2, g, 0) for x in (x0 - .1, x1 + .1)]; caja((w, h, .2), (cx, cy, -prof), m2, g, 0)
def cactus(g, x, y, s=1.0, col="#3f9a5c"):
    v = vac((x, y, 0), g); v.scale = (s,) * 3; m = mat(col, .6); cil(.42, 3.4, (0, 0, 1.7), m, v, bev=.3)
    for sx, z, h in ((-1, 1.5, 1.3), (1, 2.0, 1.0)): cil(.25, .9, (sx * .6, 0, z), m, v, (0, 90, 0), bev=.2); cil(.25, h, (sx * 1.0, 0, z + h / 2 - .1), m, v, bev=.2)
    [bola(.12, (math.cos(k) * .3, -.3, 3.35), mat("#ff7ab0", .5), v) for k in (0, 1.6, 3)]; return v
def roca(g, x, y, s=1.0, col="#b0704a", z=0):
    v = vac((x, y, z), g, (0, 0, x * 47)); v.scale = (s,) * 3; caja((1.6, 1.3, 1.1), (0, 0, .4), mat(col, .85), v, .34, (6, -8, 0)); caja((1.0, .9, .8), (.7, -.3, .25), mat(col, .85), v, .26, (0, 14, 30)); return v
def mesa_d(g, x, y, w, h, col="#c8643c", col2="#e08a54"):   # montaña plana del desierto
    v = vac((x, y, 0), g); [caja((w * (1 - .1 * k), w * .5, h / 4), (0, 0, h / 8 + k * h / 4), mat(col if k % 2 else col2, .9), v, .3) for k in range(4)]; return v
def montana(g, x, y, r, h, col="#5a6a9a", nieve="#f4f8ff", v=7):
    q = vac((x, y, 0), g, (0, 0, x * 13)); cil(r, h, (0, 0, h / 2), mat(col, .9), q, r2=.05 * r, v=v, bev=0); nieve and cil(r * .36, h * .34, (0, 0, h * .835), mat(nieve, .7), q, r2=.05 * r, v=v, bev=0); return q
def pino(g, x, y, s=1.0, col="#2f7a52", nieve=None):
    v = vac((x, y, 0), g, (0, 0, x * 31)); v.scale = (s,) * 3; cil(.24, 1.2, (0, 0, .6), mat("#6b4530", .8), v)
    for k in range(4): cil(1.5 - .32 * k, 1.35, (0, 0, 1.5 + .85 * k), mat(col, .8), v, r2=.2, v=10, bev=.05); nieve and cil(1.0 - .24 * k, .5, (0, 0, 1.95 + .85 * k), mat(nieve, .8), v, r2=.2, v=10, bev=.05)
    return v
def nubes(g, lista, col="#ffffff", em=.25):   # [(x, y, z, tamaño)]
    o = []
    for x, y, z, s in lista: v = vac((x, y, z), g); v.scale = (s,) * 3; [bola(r, (a, 0, b), mat(col, .9, 0, em), v, (1, .7, .8)) for a, b, r in ((0, .2, .9), (-1, 0, .7), (1, 0, .75), (.5, .5, .6), (-1.7, -.1, .45), (1.8, -.1, .5))]; o.append(v)
    return o
def chorro(g, hacer, n, p0, p1, alto, vel, disp=.5, giro=4):   # cosas que salen de p0 y caen en p1 sin parar
    c = [(hacer(k), rn.random(), rn.uniform(-1, 1), rn.uniform(-1, 1), rn.uniform(.8, 1.2)) for k in range(n)]
    def f(t, t0=-9, t1=1e9):
        for o, q, a, b, v in c:
            u = (t * vel * v + q) % 1; na = t - u / (vel * v)
            if not (t0 <= na and t < t1): o.location = (0, 0, -60); continue
            o.location = (p0[0] + (p1[0] - p0[0]) * u + a * disp * u, p0[1] + (p1[1] - p0[1]) * u + b * disp * u, p0[2] + (p1[2] - p0[2]) * u + alto * 4 * u * (1 - u)); o.rotation_euler = (t * giro * v + q * 6, t * giro * .6 + a * 3, b * 3)
    return f
def rueda(p, pos, r=.8, w=.5): v = vac(pos, p); cil(r, w, (0, 0, 0), mat("#1c1c22", .8), v, (0, 90, 0), bev=.1); cil(r * .5, w + .04, (0, 0, 0), mat("#d8dbe4", .3, .5), v, (0, 90, 0)); return v
def volquete(g, pos, giro=0, col="#ffb52e", s=1.0):
    """Camión volquete, mira a −Y. f(ang) levanta la caja."""
    v = vac(pos, g, (0, 0, giro)); v.scale = (s,) * 3; caja((2.6, 6.4, .5), (0, 0, 1.1), mat("#2b2d3a", .5), v, .1); caja((2.8, 2.0, 2.4), (0, -2.4, 2.4), mat(col, .3), v, .25); caja((2.5, .1, 1.0), (0, -3.42, 2.8), mat("#8fd0f4", .08, .2, .2), v, .05); caja((2.9, .3, .4), (0, -3.5, 1.2), mat("#d8dbe4", .3, .6), v, .08); [bola(.22, (x, -3.55, 1.75), mat("#fff3c8", .2, 0, 4), v, (1, .4, 1)) for x in (-1, 1)]; [rueda(v, (x, y, .8)) for x in (-1.35, 1.35) for y in (-2.3, 1.0, 2.5)]
    b = vac((0, 3.0, 1.45), v); mb = mat("#c8772a", .5); caja((2.9, 4.4, .2), (0, -2.2, .1), mb, b, .05); [caja((.2, 4.4, 1.5), (x, -2.2, .85), mb, b, .05) for x in (-1.4, 1.4)]; caja((2.9, .2, 1.7), (0, -4.3, .9), mb, b, .05)
    def f(a): b.rotation_euler = (R(-a), 0, 0)
    f.v = v; f.b = b; return f
def excavadora(g, pos, giro=0, col="#ffc21f", s=1.0):
    """Mira a −Y. f(gira, brazo, codo, cuchara) en grados. f.cuch = vacío de la cuchara."""
    v = vac(pos, g, (0, 0, giro)); v.scale = (s,) * 3; n = mat("#1c1c22", .7); m = mat(col, .35); [caja((.8, 4.0, 1.0), (x, 0, .5), n, v, .4) for x in (-1.3, 1.3)]; [cil(.32, .86, (x, y, .5), mat("#6a6e7c", .4, .5), v, (0, 90, 0)) for x in (-1.3, 1.3) for y in (-1.4, -.5, .5, 1.4)]
    q = vac((0, 0, 1.2), v); caja((2.8, 3.2, 1.3), (0, .5, .7), m, q, .2); caja((1.3, 1.5, 1.7), (-.7, -.4, 2.0), m, q, .15); caja((1.1, .08, 1.1), (-.7, -1.17, 2.15), mat("#8fd0f4", .08, .2, .2), q, .04); caja((.08, 1.1, 1.1), (-1.36, -.4, 2.15), mat("#8fd0f4", .08, .2, .2), q, .04); cil(.12, .8, (.9, 1.4, 1.7), n, q)
    a = vac((.5, -.9, .9), q); caja((.5, 3.6, .6), (0, -1.7, 0), m, a, .1); c = vac((0, -3.4, 0), a); caja((.4, 2.6, .46), (0, -1.2, 0), m, c, .1); w = vac((0, -2.4, 0), c); mc = mat("#4a4e5c", .4, .5); caja((1.5, .16, 1.2), (0, .5, -.5), mc, w, .04); caja((1.5, 1.2, .16), (0, 0, -1.05), mc, w, .04); [caja((.12, 1.2, 1.2), (x, 0, -.5), mc, w, .04) for x in (-.72, .72)]; [caja((.18, .4, .14), (x, -.72, -1.02), mat("#d8dbe4", .3, .6), w, .03, (-14, 0, 0)) for x in (-.55, -.18, .18, .55)]
    def f(g_, x, y, z): q.rotation_euler = (0, 0, R(g_)); a.rotation_euler = (R(-x), 0, 0); c.rotation_euler = (R(y), 0, 0); w.rotation_euler = (R(z), 0, 0)
    f.v = v; f.cuch = w; return f
def hoguera(g, pos, s=1.0, e=500):
    v = vac(pos, g); v.scale = (s,) * 3; [cil(.13, 1.5, (0, 0, .2), mat("#5a3a28", .9), v, (76, 0, k * 60)) for k in range(3)]; [roca(v, math.cos(k * .785) * 1.05, math.sin(k * .785) * 1.05, .28, "#7a7486") for k in range(8)]
    fl = [(cil(.36 - .05 * (k % 3), 1.1, (0, 0, 0), mat(("#ff6a1f", "#ffb52e", "#ffe27a")[k % 3], .5, 0, (5, 7, 9)[k % 3]), v, r2=.02, v=8, bev=0), k) for k in range(9)]; l = luz("POINT", (0, -.2, 1.5), e, "#ff9a4a", .5, v)
    def f(t):
        for o, k in fl: u = (t * 1.7 + k * .37) % 1; a = k * 2.4; q = 1 - u; o.location = (math.cos(a) * .3 * q + .08 * math.sin(t * 9 + k), math.sin(a) * .3 * q, .35 + 1.2 * u); o.scale = (q * 1.1 + .02,) * 2 + (q * 1.2 + .15,); o.rotation_euler = (R(9 * math.sin(t * 8 + k)), R(9 * math.cos(t * 7 + k)), 0)
        l.data.energy = e * (1 + .16 * math.sin(t * 17) + .1 * math.sin(t * 29))
    f.v = v; return f
def arbolnav(g, pos, s=1.0, nieve=None):
    v = vac(pos, g); v.scale = (s,) * 3; pino(v, 0, 0, 1.0, "#2f8a55", nieve); lu = []
    for k in range(34): z = 1.0 + 3.5 * k / 34; r = 1.5 * (1 - (z - .9) / 4.3) + .08; a = k * 2.0; lu.append((bola(.1, (math.cos(a) * r, math.sin(a) * r, z), mat(COLC[k % 7], .2, 0, 3.4), v), k))
    for k in range(5): caja((.3, .09, .72), (0, 0, 5.05), mat("#ffd23f", .2, .2, 2.2), v, .04, (0, k * 36, 0))
    def f(t):
        for o, k in lu: o.scale = (1.15 if int(t * 3 + k) % 3 else .55,) * 3
    f.v = v; return f
def camara_plana(z=4, d=20, f=35): return cam((0, -d, z), (0, -d, z), (0, 0, z), (0, 0, z), f, f, 16)
def casita(g, x, y, s=1.0, col="#fff0d8", tej="#c4523c", giro=0, pisos=2):
    v = vac((x, y, 0), g, (0, 0, giro)); v.scale = (s,) * 3; h = 1.5 * pisos; caja((3.0, 2.6, h), (0, 0, h / 2), mat(col, .7), v, .06)
    for sx in (-1, 1): caja((2.0, 3.0, .16), (sx * .82, 0, h + .52), mat(tej, .6), v, .04, (0, sx * 32, 0))
    caja((1.6, 2.5, .7), (0, 0, h + .2), mat(col, .7), v, .04); caja((.62, .1, 1.1), (0, -1.32, .56), mat("#4a6fae", .5), v, .04)
    for p in range(pisos): [caja((.56, .08, .62), (a, -1.31, .85 + 1.5 * p), mat("#bfe6ff", .1, .1, .5), v, .03) for a in ((-.95, .95) if p == 0 else (-.95, 0, .95))]
    return v
def avioneta(g, pos=(0, 0, -60), col="#ff6a3d", col2="#ffffff", s=1.0):
    """Avioneta de hélice, morro a −Y. f(t) gira la hélice."""
    v = vac(pos, g); v.scale = (s,) * 3; a, b, n = mat(col, .3), mat(col2, .35), mat("#2b2d3a", .4); caja((1.1, 3.0, 1.1), (0, .2, 0), b, v, .4); caja((1.12, .9, 1.12), (0, -1.4, 0), a, v, .4); caja((.5, 1.8, .5), (0, 2.3, .15), b, v, .2); caja((.8, 1.0, .55), (0, -.3, .62), mat("#8fd0f4", .06, .2, .25), v, .2); caja((6.4, 1.1, .16), (0, -.2, .28), a, v, .07); caja((2.2, .7, .12), (0, 2.9, .3), a, v, .05); caja((.12, .8, 1.1), (0, 2.9, .8), a, v, .05)
    [(cil(.26, .16, (x, -.5, -.95), n, v, (0, 90, 0)), caja((.08, .12, .6), (x * .8, -.5, -.6), n, v, .02)) for x in (-.7, .7)]; cil(.2, .3, (0, -1.95, 0), n, v, (90, 0, 0), r2=.05); h = vac((0, -2.0, 0), v); caja((2.3, .06, .2), (0, 0, 0), n, h, .03); caja((.2, .06, 2.3), (0, 0, 0), n, h, .03)
    def f(t): h.rotation_euler = (0, t * 31, 0)
    f.v = v; return f
def arbol(g, x, y, s=1.0, col="#58b86c"):
    v = vac((x, y, 0), g); v.scale = (s,) * 3; cil(.2, 1.4, (0, 0, .7), mat("#7a5236", .8), v); [bola(r, (a, b, c), mat(col, .8), v) for a, b, c, r in ((0, 0, 2.2, .95), (.6, .1, 1.8, .6), (-.6, 0, 1.85, .62), (.1, -.3, 2.7, .6))]; return v
def agua(g, w, h, m, nx=46, ny=46, pos=(0, 0)):   # superficie con olas de verdad. f(t, z, alto, vel)
    V = [(-w / 2 + w * i / nx, -h / 2 + h * j / ny, 0) for j in range(ny + 1) for i in range(nx + 1)]; F = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new("agua"); me.from_pydata(V, [], F); me.materials.append(m); o = enlaza(bpy.data.objects.new("agua", me), g, (pos[0], pos[1], -60), (0, 0, 0)); import numpy as _n; A = _n.array(V)
    for q in me.polygons: q.use_smooth = True
    def f(t, z, alto=.18, vel=2.4):
        o.location.z = z
        if z < -50: return
        x, y = A[:, 0], A[:, 1]; A[:, 2] = alto * (_n.sin(x * .9 + t * vel) + .6 * _n.sin(y * 1.3 - t * vel * 1.2 + x * .4) + .4 * _n.sin(x * 2.3 + y * 1.7 + t * vel * 1.7)); me.vertices.foreach_set("co", A.ravel()); me.update()
    f.o = o; f.z = lambda x, y, t, alto=.18, vel=2.4: alto * (math.sin(x * .9 + t * vel) + .6 * math.sin(y * 1.3 - t * vel * 1.2 + x * .4) + .4 * math.sin(x * 2.3 + y * 1.7 + t * vel * 1.7)); return f
def barca(g, pos=(0, 0, 0), s=1.0, col="#e8604a"):   # barca de remos, proa a −Y
    v = vac(pos, g); v.scale = (s,) * 3; m, m2 = mat(col, .5), mat("#fff0d8", .6); caja((2.6, 4.6, .24), (0, 0, .1), mat("#8a5a34", .7), v, .08); [caja((.22, 4.6, 1.0), (x * 1.32, 0, .5), m, v, .08, (0, x * 12, 0)) for x in (-1, 1)]; caja((2.7, .22, 1.0), (0, 2.3, .5), m, v, .08); [caja((1.7, .22, 1.05), (x * .68, -2.75, .55), m, v, .08, (0, 0, x * 34)) for x in (-1, 1)]; [caja((.26, 4.8, .14), (x * 1.44, 0, 1.0), m2, v, .05) for x in (-1, 1)]; [caja((2.6, .5, .14), (0, y, .62), mat("#8a5a34", .7), v, .04) for y in (-1.0, 1.0)]; return v
def cascada(g, x, y0, z0, w, alc, m, nx=12, ny=26):   # agua que entra de golpe por un hueco y cae hacia −Y. f(t, u, zs): u 0..1 = cuánto ha salido, zs = altura donde cae
    F = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]; me = bpy.data.meshes.new("cas"); me.from_pydata([(0, 0, 0)] * ((nx + 1) * (ny + 1)), [], F); me.materials.append(m); o = enlaza(bpy.data.objects.new("cas", me), g, (x, y0, 0), (0, 0, 0)); import numpy as _n
    for q in me.polygons: q.use_smooth = True
    i, j = _n.meshgrid(_n.arange(nx + 1) / nx, _n.arange(ny + 1) / ny)
    def f(t, u, zs=0):
        o.location.z = 0 if u > .01 else -60
        if u <= .01: return
        v = j * u; n = _n.sin(i * 9 + v * 8 - t * 19) * .13 + _n.sin(i * 17 - v * 13 + t * 27) * .08 + _n.sin(v * 21 - t * 31 + i * 4) * .09; X = (i - .5) * w * (1 + .55 * v) + n * .7; Y = -alc * v + n * .5; Z = z0 + 1.1 * _n.sin(i * math.pi) * (1 - .4 * v) - (z0 - zs + .3) * v ** 2.2 + n * 1.5 * (.3 + v)
        me.vertices.foreach_set("co", _n.stack([X, Y, Z], -1).ravel()); me.update()
    f.o = o; return f
def casona(g, x, y, s=1.0, col="#f2e2c4", tej="#b0503a", giro=0, w=3.6, h=4.6, luz_=1.6):   # casa medieval con entramado de madera
    v = vac((x, y, 0), g, (0, 0, giro)); v.scale = (s,) * 3; ma, vi = mat("#6a4026", .75), mat("#ffd98a", .4, 0, luz_); caja((w, 3.4, h), (0, 0, h / 2), mat(col, .85), v, .05); caja((w + .1, 3.5, 1.3), (0, 0, .65), mat("#9a8f9c", .9), v, .06)
    [caja((.2, .1, h - 1.3), (a, -1.74, 1.3 + (h - 1.3) / 2), ma, v, .03) for a in (-w / 2 + .1, -.02, w / 2 - .1)]; [caja((w, .1, .2), (0, -1.75, z), ma, v, .03) for z in (1.35, 1.3 + (h - 1.3) * .52, h - .1)]; [caja((.16, .1, 1.6), (a, -1.74, h - .95), ma, v, .03, (0, b, 0)) for a, b in ((-w * .27, 42), (w * .27, -42))]
    [caja((w * .66, 4.0, .22), (q * w * .29, 0, h + w * .27), mat(tej, .7), v, .06, (0, q * 47, 0)) for q in (-1, 1)]; [caja((w * k, 3.2, w * .14), (0, 0, h + w * (.07 + .13 * n)), mat(col, .85), v, .03) for n, k in enumerate((.86, .58, .3))]
    caja((.95, .14, 1.9), (-w * .22, -1.76, .95), mat("#5a3420", .7), v, .08); [(caja((.7, .1, .8), (a, -1.78, z), vi, v, .04), caja((.07, .12, .8), (a, -1.8, z), ma, v, .01), caja((.7, .12, .07), (a, -1.8, z), ma, v, .01)) for a, z in ((w * .24, 2.05), (-w * .24, h - 1.0), (w * .24, h - 1.0))]; return v
def esqueleto(g, s=1.0):   # montón de huesos con calavera, sentado en el suelo
    v = vac((0, 0, -60), g); v.scale = (s,) * 3; b, n = mat("#f4efdf", .5), mat("#1a1420", .8); caja((1.1, 1.0, .95), (0, 0, 1.45), b, v, .26); caja((.7, .7, .3), (0, -.08, .95), b, v, .1); [bola(.19, (x, -.46, 1.5), n, v, (1, .5, 1.1)) for x in (-.25, .25)]; caja((.12, .1, .14), (0, -.5, 1.22), n, v, .03); [caja((.05, .06, .2), (x, -.44, .98), n, v, .01) for x in (-.16, 0, .16)]; [caja((.95 - .1 * k, .5, .11), (0, .1, .72 - .2 * k), b, v, .05) for k in range(3)]; cil(.08, .8, (0, .25, .45), b, v)
    for x, r_ in ((-.8, 24), (.8, -30)): c = vac((x, -.3, .12), v, (90, 0, r_)); cil(.08, 1.0, (0, 0, 0), b, c); [bola(.13, (a, 0, z), b, c) for z in (-.5, .5) for a in (-.07, .07)]
    return v
class Gusano:   # gusano inventado: anillos blandos, ojos grandes y boca. pon(t, pos, giro, alza)
    def __init__(s, g, col="#ff9ab0", esc=1.0, vend=None):
        s.v = vac((0, 0, -60), g); s.v.scale = (esc,) * 3; m, m2 = mat(col, .45), mat("#ffd8e0", .5); s.an = [bola(.42 - .03 * k, (0, 0, 0), m, s.v, (1, 1, .9)) for k in range(5)]; s.cab = vac((0, 0, 0), s.v); bola(.5, (0, 0, 0), m, s.cab); bola(.3, (0, -.3, -.12), m2, s.cab, (1.1, .7, .7)); s.o = ojos(s.cab, 1.0, "#7a3b4a", 0); s.o.v.location = (0, -.4, .2); s.bo = {n: plano(.46, .46, (0, -.54, -.12), matimg("boca_" + n, .6, 0, True), s.cab) for n in ("cerrada", "risa", "a3", "o")}
        if vend: cil(.52, .2, (0, 0, .28), mat(vend, .5), s.cab); [caja((.12, .3, .34), (.46, .3, .2 - .1 * k), mat(vend, .5), s.cab, .04, (30, 30 * (k + 1), 0)) for k in range(2)]
    def pon(s, t, pos, giro=0, alza=1.0, boca="cerrada", mx=0, my=0):
        s.v.location = pos; s.v.rotation_euler = (0, 0, R(giro)); w = .07 * math.sin(t * 6)
        for k, o in enumerate(s.an): u = k / 4; o.location = (.05 * math.sin(t * 6 + k), .95 * u ** 1.3, .38 + 1.0 * alza * (1 - u) ** 2 + .03 * math.sin(t * 7 + k))
        s.cab.location = (w, -.12, 1.72 * alza + .38 * (1 - alza) + .04 * math.sin(t * 7)); s.cab.rotation_euler = (R(4 * math.sin(t * 3)), R(5 * math.sin(t * 4)), 0); s.o(t, mx, my, pos[0]); [setattr(o, "hide_render", n != boca) for n, o in s.bo.items()]
def bazuca(p, pos=(0, 0, 0), rot=(0, 0, 0), s=1.0, col="#5a7a4a"): v = vac(pos, p, rot); v.scale = (s,) * 3; cil(.16, 1.8, (0, 0, 0), mat(col, .4, .2), v, (90, 0, 0)); cil(.24, .3, (0, -.95, 0), mat(col, .4, .2), v, (90, 0, 0), r2=.17); cil(.17, .3, (0, .95, 0), mat("#3a4a34", .4), v, (90, 0, 0), r2=.24); caja((.1, .16, .3), (0, -.2, -.24), mat("#2b2d3a", .4), v, .03); caja((.08, .3, .14), (.14, -.1, .16), mat("#2b2d3a", .4), v, .03); return v
def cohete(g, s=1.0): v = vac((0, 0, -60), g); v.scale = (s,) * 3; cil(.17, .7, (0, 0, 0), mat("#e6eaf4", .3, .3), v, (90, 0, 0)); cil(.17, .34, (0, -.5, 0), mat("#e23b45", .3), v, (90, 0, 0), r2=.01); [caja((.04, .3, .3), (math.cos(a) * .2, .3, math.sin(a) * .2), mat("#e23b45", .4), v, .01, (0, -math.degrees(a) + 90, 0)) for a in (.8, 2.4, 3.9, 5.5)]; bola(.16, (0, .5, 0), mat("#ffb03f", .2, 0, 7), v, (1, 1.8, 1)); return v
def boom(g, n=22, r=.3):   # explosión de bolas. f(t, t0, pos, tam)
    c = [(bola(rn.uniform(.5, 1.3) * r, (0, 0, -60), mat(("#ffd23f", "#ff8a2f", "#ffffff", "#ff5a3a", "#6a6270")[k % 5], .5, 0, (5, 4, 6, 3, 0)[k % 5]), g), Vector((rn.gauss(0, 1), rn.gauss(0, 1), rn.gauss(0, 1) + .3)).normalized(), rn.uniform(.4, 1)) for k in range(n)]
    def f(t, t0, pos, tam=2.0, dur=.6):
        k = (t - t0) / dur
        for o, d, v in c: q = out(k); o.location = tuple(Vector(pos) + d * v * tam * q) if 0 <= k < 1 else (0, 0, -60); o.scale = (max(.01, 1.7 * (1 - k)) if 0 <= k < 1 else .01,) * 3
    return f
FORMAS = {"L": ((0, 0), (0, 1), (0, 2), (1, 0)), "U": ((0, 0), (0, 1), (1, 0), (2, 0), (2, 1)), "P": ((0, 0), (0, 1), (1, 0), (1, 1), (0, 2)), "+": ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2)), "I": ((0, 0), (1, 0), (2, 0)), "o": ((0, 0), (1, 0), (0, 1)), "W": ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2))}
def pieza(p, forma, col, s=.8, pos=(0, 0, 0), cara=False, em=.08):   # pieza de cubos de gominola (formas propias), centrada
    v = vac(pos, p); c = FORMAS[forma]; cx, cz = sum(a for a, _ in c) / len(c), sum(b for _, b in c) / len(c); m = mat(col, .25, 0, em)
    for a, b in c: caja((s * .96, s * .96, s * .96), ((a - cx) * s, 0, (b - cz) * s), m, v, s * .16, seg=4)
    if cara: o = ojos(v, s * .9, "#1a1c30", 14); o.v.location = (0, -s * .52, 0); v["cara"] = 1
    return v
def tarta(p, pos=(0, 0, 0), r=1.0, trozo=(0, 55), col="#ffb0c8", col2="#7a4a2a", solo=False):   # tarta con velas de nata a la que le falta un trozo (o solo el trozo). Ángulos en grados
    v = vac(pos, p); a0, a1 = trozo if solo else (trozo[1], trozo[0] + 360); n = max(3, int((a1 - a0) / 12)); h = r * .62
    for z0, z1, c, k in ((0, h * .45, col2, 1.0), (h * .45, h * .58, "#fff4e0", 1.01), (h * .58, h, col2, 1.0), (h, h * 1.16, col, 1.05)):
        V = [(0, 0, z0), (0, 0, z1)]; F = []
        for i in range(n + 1): a = math.radians(a0 + (a1 - a0) * i / n); V += [(k * r * math.cos(a), k * r * math.sin(a), z0), (k * r * math.cos(a), k * r * math.sin(a), z1)]
        for i in range(n): b = 2 + 2 * i; F += [(b, b + 2, b + 3, b + 1), (0, b + 2, b), (1, b + 1, b + 3)]
        F += [(0, 2, 3, 1), (1, 3 + 2 * n, 2 + 2 * n, 0)]; me = bpy.data.meshes.new("tarta"); me.from_pydata(V, [], F); me.materials.append(mat(c, .6)); enlaza(bpy.data.objects.new("tarta", me), v, (0, 0, 0), (0, 0, 0))
    m = max(1, int((a1 - a0) / 40)); [bola(r * .12, (r * .78 * math.cos(math.radians(a0 + (a1 - a0) * (i + .5) / m)), r * .78 * math.sin(math.radians(a0 + (a1 - a0) * (i + .5) / m)), h * 1.24), mat("#ffffff" if i % 2 else "#e23b45", .4), v) for i in range(m)]
    return v
def saquito(p, pos=(0, 0, 0), s=1.0, col="#a5643a"):   # bolsa de monedas atada con cuerda
    v = vac(pos, p); v.scale = (s,) * 3; m = tela(col, .9, 10); bola(.46, (0, 0, .4), m, v, (1, .9, .9)); cil(.2, .22, (0, 0, .84), m, v, r2=.32); cil(.21, .08, (0, 0, .74), mat("#ffd23f", .5), v); [cil(.13, .03, (.12 * x, -.02, .98), mat("#ffcb2e", .18, .85), v, (70, 20 * x, 0)) for x in (-1, 0, 1)]; return v
class Vagon:   # vagón de metro inventado, a lo largo de X (morro a +X). patas=True le salen piernas. pon(t, pos, giro, corre)
    def __init__(s, g, esc=1.0, col="#3fb5a8", franja="#ffd23f", patas=True, L=5.6, cara=False):
        s.v = vac((0, 0, -60), g); s.v.scale = (esc,) * 3; s.c = vac((0, 0, 1.0), s.v); m = mat(col, .35, .2); caja((L, 2.3, 2.5), (0, 0, 1.35), m, s.c, .3, seg=4); caja((L + .04, 2.34, .3), (0, 0, .75), mat(franja, .4), s.c, .06); caja((L - .5, 1.7, .2), (0, 0, 2.66), mat("#e6eaf4", .4, .3), s.c, .08); n = int(L / 1.15)
        for y in (-1, 1): [caja((.8, .06, .85), (-L / 2 + .75 + 1.12 * k, y * 1.15, 1.75), mat("#ffeeb0", .2, 0, 1.5), s.c, .06) for k in range(n)]
        caja((.06, 1.7, .95), (L / 2 + .01, 0, 1.75), mat("#bfe8ff", .1, .1, .8), s.c, .05); [bola(.19, (L / 2 + .02, y * .8, .72), mat("#fff6d0", .2, 0, 8), s.c, (.5, 1, 1)) for y in (-1, 1)]; caja((L - .3, 1.9, .3), (0, 0, .02), mat("#2b2f3a", .5, .3), s.c, .08); s.p = []; s.r = []
        if cara: s.o = ojos(s.c, 1.2, "#1a1c30", 16); s.o.v.location = (L / 2 + .06, 0, 1.8); s.o.v.rotation_euler = (0, 0, R(90))
        for x in ((-L * .32, L * .32) if patas else ()):
            for y in (-.45, .45): q = vac((x, y, .95), s.v); cil(.17, .5, (0, 0, -.25), mat("#33406e", .7), q); k = vac((0, 0, -.5), q); cil(.16, .4, (0, 0, -.16), mat("#33406e", .7), k); caja((.52, .3, .24), (.1, 0, -.38), mat("#ffffff", .4), k, .09); s.p.append((q, k, (x > 0) != (y > 0)))
        if not patas: s.r = [cil(.34, .2, (x, y, .42), mat("#1c1c22", .5, .3), s.v, (90, 0, 0)) for x in (-L * .34, -L * .2, L * .2, L * .34) for y in (-.8, .8)]
    def pon(s, t, pos, giro=0, corre=0.0, alza=0.0, vel=16):
        s.v.location = pos; s.v.rotation_euler = (0, 0, R(giro)); s.c.location.z = 1.0 - .28 * (not s.p) + alza + .09 * abs(math.sin(t * vel)) * corre; s.c.rotation_euler = (R(1.6 * math.sin(t * vel)) * corre, 0, 0)
        for q, k, a in s.p: w = math.sin(t * vel + (math.pi if a else 0)); q.location.z = .95 + alza; q.scale = (1, 1, 1 + alza / .95); q.rotation_euler = (0, R(-46 * w) * corre, 0); k.rotation_euler = (0, R(52 * max(0, -w) + 10) * corre, 0)
def magdalena(p, col="#e23b45", s=1.0, pos=(0, 0, 0), papel="#f3ead8", cara=False):   # magdalena con nata en espiral y guinda
    v = vac(pos, p); v.scale = (s,) * 3; cil(.3, .42, (0, 0, .21), mat(papel, .7), v, r2=.42, v=18, bev=.02); m = mat(col, .45); [bola(r_, (.03 * math.sin(k * 2), .03 * math.cos(k * 2), z), m, v, (1, 1, .62)) for k, (r_, z) in enumerate(((.47, .5), (.37, .68), (.25, .84)))]; bola(.1, (0, 0, 1.02), mat("#ffffff", .3), v)
    if cara: o = ojos(v, .55, "#1a1c30", 10); o.v.location = (0, -.4, .3)
    return v
def muro(g, pos, nx, nz, m, b=(.92, .42, .46)):   # muro de ladrillos que se puede reventar. f(t, t0, dir, v)
    L = [(caja((b[0] - .04, b[1], b[2] - .04), (0, 0, -60), m if not isinstance(m, (list, tuple)) else m[(i + j) % len(m)], g, .04, seg=2), pos[0] + (i - (nx - 1) / 2 + (.25 if j % 2 else -.25)) * b[0], pos[2] + (j + .5) * b[2], rn.uniform(-1, 1), rn.uniform(.5, 1.3), rn.uniform(-1, 1)) for j in range(nz) for i in range(nx)]
    zc = pos[2] + nz * b[2] * .4
    def f(t, t0=1e9, d=(0, -1), v=7.0, suelo=.2, si=True):
        k = t - t0
        for o, x, z, a, w, c in L:
            if not si: o.location = (0, 0, -60); continue
            if k <= 0: o.location = (x, pos[1], z); o.rotation_euler = (0, 0, 0); continue
            h = z + (2.2 + 4.0 * w + .8 * (z - zc)) * k - 9.8 * k * k; par = min(k, 1.1); o.location = (x + ((x - pos[0]) * 1.1 + 2.0 * a + d[0] * v * w) * par, pos[1] + (d[1] * v * w + 1.5 * c) * par, max(suelo, h)); r = min(k, 1.0); o.rotation_euler = (9 * a * r, 8 * c * r, 7 * w * r)
    f.L = L; return f
class Patrulla:   # coche de policía inventado con cara. pon(t, pos, giro, bote, loca)
    def __init__(s, g, esc=1.0, col="#2d56c8", emo=16):
        s.v = vac((0, 0, -60), g); s.v.scale = (esc,) * 3; s.c = vac((0, 0, 0), s.v); coche(s.c, (0, 0, 0), "#f4f6fa"); [caja((.06, 1.9, .52), (x * 1.1, .2, .86), mat(col, .3, .1), s.c, .02) for x in (-1, 1)]; caja((2.0, 1.1, .06), (0, -1.55, 1.26), mat(col, .3, .1), s.c, .03)
        s.o = ojos(s.c, 1.75, "#1a2036", emo); s.o.v.location = (0, -.78, 1.58); caja((1.3, .34, .1), (0, .4, 2.04), mat("#1c1f2b", .3), s.c, .03); s.r = [caja((.52, .3, .24), (x * .32, .4, 2.2), mat(c, .2, 0, 7), s.c, .09) for x, c in ((-1, "#ff2f3f"), (1, "#2f6fff"))]; s.l = luz("POINT", (0, .2, 2.9), 90, "#ff5060", .3, s.c); s.l2 = luz("POINT", (0, .2, 2.9), 0, "#4f80ff", .3, s.c)
        [caja((.2, .1, .22), (-.63 + .21 * k, -2.36, .62 + .03 * (k % 2)), mat("#ffffff", .3), s.c, .04, (0, 45, 0)) for k in range(7)]
    def pon(s, t, pos, giro=0, bote=1.0, incl=(0, 0), mx=0, my=0):
        q = int(t * 7) % 2; s.v.location = pos; s.v.rotation_euler = (R(incl[0]), R(incl[1]), R(giro)); s.c.location.z = .12 * bote * abs(math.sin(t * 17 + pos[0])); s.c.rotation_euler = (R(2.5 * bote * math.sin(t * 13)), R(3 * bote * math.sin(t * 11 + 1)), 0); s.o(t, mx, my, pos[0]); s.l.data.energy = 90 * q; s.l2.data.energy = 110 * (1 - q); s.r[0].scale = (1, 1, 1.15 if q else .8); s.r[1].scale = (1, 1, .8 if q else 1.15)
def descap(p, col="#ff7a2e", pj=None, esc=.92):   # descapotable mirando a −Y con su conductor (Pj ya creado o tipo). Devuelve (v, pj)
    v = vac((0, 0, -60), p); b = vac((0, 0, 0), v); m = mat(col, .16, .2); caja((2.3, 1.75, .82), (0, -1.62, .9), m, b, .24, seg=5); caja((2.3, 1.2, .82), (0, 1.75, .9), m, b, .24, seg=5); [caja((.26, 3.4, .8), (x * 1.02, .1, .9), m, b, .1) for x in (-1, 1)]; caja((1.9, 2.4, .2), (0, .2, .5), mat("#2a1c18", .6), b, .05); caja((1.7, .3, 1.0), (0, 1.0, 1.4), mat("#f0e2c8", .6), b, .12); caja((1.8, .05, .56), (0, -.86, 1.52), mat("#bfe8ff", .05, .3), b, .02, (-24, 0, 0)); caja((2.34, .2, .24), (0, -2.5, .66), mat("#d9dce6", .15, .9), b, .06); [caja((.46, .12, .22), (a, -2.5, 1.0), mat("#fff6d8", .2, 0, 3), b, .05) for a in (-.75, .75)]
    [(cil(.46, .3, (a, c, .46), mat("#12131a", .7), v, (0, 90, 0)), cil(.24, .32, (a, c, .46), mat("#d9dce6", .15, .9), v, (0, 90, 0))) for a in (-1.08, 1.08) for c in (-1.55, 1.6)]
    if isinstance(pj, str): pj = Pj(pj, b, (0, .55, -.42), 0, esc); pj.poses = [(-9, "sent_mando", 0)]
    return v, b, pj
def caracol(p, s=1.0, col="#e0a050", col2="#f3d9a8"):   # caracol inventado, mira a +X. f(t)
    v = vac((0, 0, -60), p); v.scale = (s,) * 3; caja((1.7, .5, .3), (0, 0, .16), mat(col2, .5), v, .14); bola(.3, (.8, 0, .5), mat(col2, .5), v, (1, .9, 1)); [(cil(.04, .4, (.86, y, .86), mat(col2, .5), v, (0, 12, 0)), bola(.1, (.92, y, 1.08), mat("#ffffff", .15), v), bola(.055, (1.0, y - .02, 1.08), mat("#0c0a0c", .1), v)) for y in (-.13, .13)]; [cil(.62 - .13 * k, .5 + .06 * k, (-.18, 0, .82), mat(col if k % 2 == 0 else "#c07a34", .4), v, (90, 0, 0), bev=.08) for k in range(4)]; return v
class Cerdo:   # cerdo inventado. pie=True: el mal hecho, de pie, con cuatro patitas y sin brazos. pon(t, pos, giro, paso, incl)
    def __init__(s, g, esc=1.0, pie=False, col="#ff9fb4", col2="#f47f98"):
        m, n = mat(col, .55), mat(col2, .5); s.pie = pie; s.v = vac((0, 0, -60), g); s.v.scale = (esc,) * 3; s.c = vac((0, 0, 0), s.v); A, L, H = (1.25, 1.05, 2.3) if pie else (1.35, 2.2, 1.2); caja((A, L, H), (0, 0, .62 + H / 2), m, s.c, .34, seg=6)
        s.h = vac((0, -.1 if pie else -1.15, .62 + H + (.45 if pie else -.25)), s.c); caja((1.25, 1.05, 1.1), (0, 0, .1), m, s.h, .32, seg=6); caja((.56, .3, .4), (0, -.6, -.08), n, s.h, .14); [bola(.06, (x, -.76, -.06), mat("#8a3a50", .6), s.h, (.8, .4, 1.3)) for x in (-.12, .12)]; [caja((.34, .14, .42), (x * .46, -.1, .72), n, s.h, .1, (-24, x * 16, 0)) for x in (-1, 1)]
        s.o = ojos(s.h, .95, col2); s.o.v.location = (0, -.54, .3); s.p = [vac((x * A * .28, y * L * .3, .66), s.c) for y in (-1, 1) for x in (-1, 1)]; [(caja((.36, .36, .62), (0, 0, -.32), m, v, .1), caja((.38, .38, .16), (0, 0, -.58), mat("#8a3a50", .5), v, .05)) for v in s.p]; [bola(.09, (.1 * math.cos(k * 1.3), L / 2 + .06 + .07 * k, .62 + H * (.3 if pie else .7) + .1 * math.sin(k * 1.3)), n, s.c) for k in range(5)]
    def pon(s, t, pos, giro=0, paso=0.0, incl=0, mx=0, my=0, vel=12, cab=0, inf=1.0):
        s.v.location = pos; s.v.rotation_euler = (R(incl), 0, R(giro)); w = t * vel; s.c.location.z = .09 * paso * abs(math.sin(w)); s.c.rotation_euler = (0, R(4 * paso * math.sin(w)), 0); s.c.scale = (inf * (1 + .012 * math.sin(t * 3)),) * 2 + (2 - inf if inf < 1 else 1 + (inf - 1) * .5,); [setattr(v, "rotation_euler", (R(30 * paso * math.sin(w + (0, math.pi, math.pi, 0)[i])), 0, 0)) for i, v in enumerate(s.p)]; s.h.rotation_euler = (R(3 * math.sin(t * 2.3)), R(4 * math.sin(t * 1.7)), R(cab)); s.o(t, mx, my, pos[0])
def hijos(o): return [o] + [y for h in o.children for y in hijos(h)]
def mfant(col="#8fd8ff", a=.32, em=1.1):   # material de fantasma: se ve a través
    n = f"fant{col}{a}{em}"; m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); m.use_nodes = True; T_ = m.node_tree; T_.nodes.clear(); s = T_.nodes.new("ShaderNodeOutputMaterial"); x = T_.nodes.new("ShaderNodeMixShader"); tr = T_.nodes.new("ShaderNodeBsdfTransparent"); e = T_.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = lin(col); e.inputs[1].default_value = em; lw = T_.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .42; mr = T_.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value = a * .55; mr.inputs[4].default_value = min(1, a * 2.6)
    T_.links.new(lw.outputs[1], mr.inputs[0]); T_.links.new(mr.outputs[0], x.inputs[0]); T_.links.new(tr.outputs[0], x.inputs[1]); T_.links.new(e.outputs[0], x.inputs[2]); T_.links.new(x.outputs[0], s.inputs[0]); return m
def hazfant(v, m, menos=()):   # vuelve fantasma todo lo que cuelga de v (menos los materiales cuyo nombre empiece por…)
    for o in hijos(v):
        if o.type == "MESH" and not any((o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(q)) for q in menos): o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(m)
CHA = ("#e23b45", "#3a8ae8", "#ffd23f", "#4fc47a", "#f4f6fa", "#ff8a3a")
def chapa(p, col="#e23b45", s=1.0, pos=(0, 0, 0), rot=(0, 0, 0)):   # chapa de botella, cara a +Z
    v = vac(pos, p, rot); v.scale = (s,) * 3; cil(.3, .11, (0, 0, 0), mat(col, .25, .5), v, r2=.25, v=22, bev=.02); [caja((.05, .07, .1), (.3 * math.cos(k * .3307), .3 * math.sin(k * .3307), -.02), mat(col, .25, .5), v, .012, (0, 0, k * 18.95), seg=1) for k in range(19)]; cil(.17, .02, (0, 0, .06), mat("#ffffff" if col != "#f4f6fa" else "#e23b45", .4), v, v=18, bev=.004); return v
def chapita(p, col): return cil(.17, .07, (0, 0, -60), mat(col, .3, .5), p, r2=.14, v=12, bev=.01)   # barata, para montones
def botella(p, pos=(0, 0, 0), s=1.0, col="#c8503a", liq=True, tapon=True): v = vac(pos, p); v.scale = (s,) * 3; cil(.24, .7, (0, 0, .35), mat(col, .08, .1), v, bev=.06); cil(.24, .26, (0, 0, .82), mat(col, .08, .1), v, r2=.1); cil(.09, .3, (0, 0, 1.08), mat(col, .08, .1), v); caja((.02, .02, .02), (0, 0, .2), mat("#ffffff"), v, 0, seg=1); cil(.245, .26, (0, 0, .4), mat("#fff4e0", .5), v, bev=.01); tapon and cil(.12, .07, (0, 0, 1.25), mat("#ffd23f", .25, .5), v, r2=.1, v=16, bev=.01); return v
def brumas(g, ys, col="#b8c0cc", w=90, h=50, z=16):   # niebla de verdad: láminas que tapan cada vez más con la distancia. f(densidad 0..1)
    m = bpy.data.materials.new("bruma"); m.use_nodes = True; T_ = m.node_tree; T_.nodes.clear(); s = T_.nodes.new("ShaderNodeOutputMaterial"); x = T_.nodes.new("ShaderNodeMixShader"); tr = T_.nodes.new("ShaderNodeBsdfTransparent"); e = T_.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = lin(col); e.inputs[1].default_value = 1.0; T_.links.new(tr.outputs[0], x.inputs[1]); T_.links.new(e.outputs[0], x.inputs[2]); T_.links.new(x.outputs[0], s.inputs[0]); L = [plano(w, h, (0, y, z), m, g) for y in ys]
    def f(d=1.0, a=.3, luz_=1.0):
        x.inputs[0].default_value = a * d; e.inputs[1].default_value = luz_
        for o, y in zip(L, ys): o.location.y = y if d > .01 else 400
    f.L = L; return f
def autobus(g, col="#f2f4f8", franja="#3a8ae8", s=1.0):   # autobús inventado, morro a −Y. Devuelve (v, cuerpo, ruedas)
    v = vac((0, 0, -60), g); v.scale = (s,) * 3; b = vac((0, 0, 0), v); m = mat(col, .25, .1); caja((2.7, 8.0, 2.7), (0, 0, 2.1), m, b, .3, seg=5); caja((2.74, 7.7, .4), (0, 0, 1.35), mat(franja, .3), b, .06); caja((2.76, 6.6, .95), (0, .4, 2.55), mat("#16203a", .06, .1), b, .08); caja((2.3, .16, 1.25), (0, -3.96, 2.45), mat("#16203a", .06, .1), b, .12); caja((1.5, .1, .34), (0, -3.99, 3.25), mat("#ffb03a", .3, 0, 1.8), b, .04); [caja((.5, .12, .3), (x * .9, -4.0, 1.15), mat("#fff6d8", .2, 0, 4), b, .08) for x in (-1, 1)]; caja((2.5, .3, .3), (0, -3.95, .78), mat("#8a90a4", .3, .6), b, .08); ru = [vac((x * 1.2, y, .5), v) for x in (-1, 1) for y in (-2.5, 2.4)]; [(cil(.52, .34, (0, 0, 0), mat("#14151c", .8), q, (0, 90, 0), bev=.06), cil(.26, .37, (0, 0, 0), mat("#c8ccd8", .3, .7), q, (0, 90, 0)), caja((.38, .1, .4), (0, 0, 0), mat("#8a90a4", .3, .6), q, .02)) for q in ru]; return v, b, ru
class Marciano:   # marcianito de gelatina inventado (cubo blando, un ojo y antenas). pon(t, pos, paso, giro, s)
    def __init__(s, g, col="#8af05a", esc=1.0):
        m = mat(col, .25, 0, .25); s.e = esc; s.v = vac((0, 0, -60), g); s.c = vac((0, 0, 0), s.v); caja((1.0, .8, .86), (0, 0, .62), m, s.c, .26, seg=4); bola(.27, (0, -.36, .7), mat("#ffffff", .1), s.c, (1, .5, 1)); s.q = bola(.13, (0, -.49, .7), mat("#0c0a0c", .1), s.c, (1, .4, 1)); [(cil(.035, .34, (x * .26, 0, 1.18), m, s.c, (0, x * 18, 0), bev=0, v=8), bola(.09, (x * .32, 0, 1.36), mat("#ffd23f", .3, 0, 2), s.c)) for x in (-1, 1)]; s.p = [caja((.2, .3, .26), (x, 0, .12), m, s.c, .08, seg=2) for x in (-.32, 0, .32)]
    def pon(s, t, pos, paso=0.0, giro=0, k=1.0, incl=0, my=0):
        s.v.location = pos; s.v.scale = (s.e * k,) * 3; s.v.rotation_euler = (R(incl), 0, R(giro)); w = math.sin(paso * math.pi); s.c.scale = (1 + .08 * w, 1, 1 - .08 * w); s.c.rotation_euler = (0, R(9 * w), 0); [setattr(o.location, "z", .12 + .1 * max(0, math.sin(paso * math.pi + i * 1.6))) for i, o in enumerate(s.p)]; s.q.location.x = .08 * math.sin(t * 1.9 + pos[0]); s.q.location.z = .7 + .07 * my
class Maquina:   # ordenador recreativo inventado con cara, brazos y piernas. pon(t, pos, giro, paso, brazos, emo, incl)
    def __init__(s, g, esc=1.0, col="#e8574a"):
        s.v = vac((0, 0, -60), g); s.v.scale = (esc,) * 3; s.c = vac((0, 0, 0), s.v); m, n = mat(col, .35), mat("#23283c", .4); caja((1.9, 1.3, 2.7), (0, 0, 2.1), m, s.c, .22, seg=5); caja((1.55, .12, 1.25), (0, -.64, 2.65), n, s.c, .12); caja((1.4, .05, 1.1), (0, -.69, 2.65), mat("#1c4a3a", .2, 0, .5), s.c, .1); s.o = ojos(s.c, 1.25, "#0c1a14"); s.o.v.location = (0, -.78, 2.78); s.b = {k: caja(d, (0, -.76, 2.3), mat("#0c1a14", .5), s.c, .04) for k, d in (("recta", (.4, .04, .07)), ("o", (.22, .04, .26)), ("risa", (.52, .04, .2)))}
        caja((1.7, .6, .2), (0, -.8, 1.72), n, s.c, .06, (14, 0, 0)); bola(.12, (-.45, -.95, 1.98), mat("#ff4a5a", .3), s.c); cil(.035, .3, (-.45, -.93, 1.82), mat("#c8ccd8", .2, .8), s.c); [cil(.09, .08, (x, -.98, 1.82), mat(c, .3, 0, 1), s.c) for x, c in ((.15, "#ffd23f"), (.45, "#5fc8ff"))]; s.a = {}; s.p = {}
        for l, x in (("i", -1), ("d", 1)): h = vac((x * 1.0, 0, 2.6), s.c); cil(.15, .95, (0, 0, -.42), n, h); e = vac((0, 0, -.9), h); cil(.14, .8, (0, 0, -.36), n, e); bola(.24, (0, 0, -.8), mat("#ffffff", .5), e); s.a[l] = (h, e, x); q = vac((x * .5, 0, .85), s.c); cil(.17, .75, (0, 0, -.3), n, q); caja((.42, .7, .24), (0, -.12, -.72), mat("#ffffff", .4), q, .09); s.p[l] = q
    def pon(s, t, pos, giro=0, paso=0.0, bi=(10, 10, 10), bd=(10, 10, 10), emo="recta", incl=0, vel=9, mx=0, my=0, habla=False, aplasta=1.0):
        w = t * vel; s.v.location = pos; s.v.rotation_euler = (0, 0, R(giro)); s.c.location.z = .1 * paso * abs(math.sin(w)); s.c.rotation_euler = (R(incl), R(4 * paso * math.sin(w)), 0); s.c.scale = (2 - aplasta, 1, aplasta); s.o(t, mx, my, 0); b = emo
        if habla and int(t * 9) % 2: b = "o"
        for k, o in s.b.items(): o.location.y = -.76 if k == b else .2
        for l, A in (("i", bi), ("d", bd)): h, e, x = s.a[l]; h.rotation_euler = (R(-A[0]), R(-A[1] * x), 0); e.rotation_euler = (R(-A[2]), 0, 0)
        s.p["i"].rotation_euler = (R(32 * paso * math.sin(w)), 0, 0); s.p["d"].rotation_euler = (R(-32 * paso * math.sin(w)), 0, 0)
def trozos(g, w, h, nx, nz, m, gr=.45, sem=5):   # pared de trozos irregulares que se cae. f(t, T0, fuerza). En vertical, apoyada en z=0, centrada en x
    q = random.Random(sem); v = vac((0, 0, 0), g); X = [[(i / nx - .5) * w + (q.uniform(-.3, .3) * w / nx if 0 < i < nx else 0) for i in range(nx + 1)] for _ in range(nz + 1)]; Zs = [[j / nz * h + (q.uniform(-.28, .28) * h / nz if 0 < j < nz else 0) for i in range(nx + 1)] for j in range(nz + 1)]; L = []
    for j in range(nz):
        for i in range(nx):
            P4 = [(X[a][b], Zs[a][b]) for a, b in ((j, i), (j, i + 1), (j + 1, i + 1), (j + 1, i))]; cx, cz = sum(p[0] for p in P4) / 4, sum(p[1] for p in P4) / 4; vs = [(p[0] - cx, y, p[1] - cz) for y in (-gr / 2, gr / 2) for p in P4]; me = bpy.data.meshes.new("tr"); me.from_pydata(vs, [], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); me.materials.append(m); u = me.uv_layers.new(); [setattr(u.data[l], "uv", ((me.vertices[me.loops[l].vertex_index].co.x + cx) / w + .5, (me.vertices[me.loops[l].vertex_index].co.z + cz) / h)) for l in range(len(me.loops))]; o = bpy.data.objects.new("tr", me); COL.objects.link(o); o.parent = v; o.location = (cx, 0, cz); L.append((o, cx, cz, q.uniform(-1, 1), q.uniform(-1, 1), q.random()))
    def f(t, T0, fz=1.0, hueco=0):
        for o, cx, cz, a, b, c in L:
            k = t - T0 - .12 * abs(cx) / w - .05 * c
            if k <= 0: o.location = (cx, 0, cz); o.rotation_euler = (0, 0, 0); continue
            vx, vy, vz = cx * 1.6 * fz + a, (-2.6 - 2.4 * c) * fz, (2.2 + 2.6 * b) * fz; te = (vz + math.sqrt(max(0, vz * vz + 2 * 14 * max(0, cz - .25)))) / 14; u = min(k, te); o.location = (cx + vx * u, vy * u, cz + vz * u - 7 * u * u); o.rotation_euler = (a * 4.5 * u, b * 3 * u, a * b * 4 * u)
    f.v = v; f.L = L; return f
def catedral(g, col="#e8dcc0", s=1.0, pos=(0, 0, 0), aguja=True):   # catedral gótica de bloques (fachada a −Y). f(t, T0, dur) la monta desde el cielo; f.v, f.L=[(vacío, destino)], f.tejado
    v = vac(pos, g); v.scale = (s,) * 3; m, m2, o_, te = mat(col, .75), mat("#d2c4a2", .8), mat("#2a2230", .9), mat("#5a6a80", .6); L = []
    def blo(d, p, *ex, mm=None):
        q = vac(p, v); caja(d, (0, 0, 0), mm or m, q, .05); [e(q) for e in ex]; L.append((q, Vector(p))); return q
    def portal(w, h, y): return lambda q: (caja((w, .1, h), (0, y, -.3), o_, q, 0), cil(w / 2, .1, (0, y, h / 2 - .3), o_, q, (90, 0, 0), bev=0), caja((w * .62, .1, h * .8), (0, y - .05, -.38), mat("#a5482f", .6), q, .02), [bola(.07, (w * .58 * math.cos(a), y - .06, h / 2 - .3 + w * .58 * math.sin(a)), m2, q) for a in (.2, .7, 1.2, 1.57, 1.94, 2.44, 2.94)])
    def arcos(n, w, h, y): return lambda q: [(caja((w, .1, h), ((k - (n - 1) / 2) * w * 1.6, y, -.05), o_, q, 0), cil(w / 2, .1, ((k - (n - 1) / 2) * w * 1.6, y, h / 2 - .05), o_, q, (90, 0, 0), bev=0)) for k in range(n)]
    for x in (-2.45, 2.45): blo((2.3, 2.4, 2.5), (x, 0, 1.25), portal(1.1, 1.5, -1.22))
    blo((2.6, 2.3, 2.5), (0, 0, 1.25), portal(1.35, 1.7, -1.17)); blo((7.2, 2.5, .35), (0, 0, 2.68), mm=m2); [blo((.36, .5, .62), (-3.2 + .8 * k, -.95, 3.16), lambda q: bola(.12, (0, -.2, .38), m2, q)) for k in range(9)]
    for x in (-2.45, 2.45): blo((2.3, 2.2, 2.6), (x, .1, 4.15), arcos(2, .5, 1.3, -1.12))
    ro = blo((2.6, 2.0, 2.6), (0, .1, 4.15)); cil(1.12, .12, (0, -1.02, 0), m2, ro, (90, 0, 0)); cil(.98, .14, (0, -1.05, 0), mat("#3a2a6a", .2, 0, .6), ro, (90, 0, 0)); [bola(.17, (.68 * math.cos(a * .5236), -1.12, .68 * math.sin(a * .5236)), mat(("#ff5a7a", "#5fc8ff", "#ffd23f")[a % 3], .2, 0, 2.2), ro, (1, .4, 1)) for a in range(12)]; [bola(.13, (.34 * math.cos(a * 1.047), -1.12, .34 * math.sin(a * 1.047)), mat(("#c08aff", "#7af0b0")[a % 2], .2, 0, 2.2), ro, (1, .4, 1)) for a in range(6)]; bola(.14, (0, -1.12, 0), mat("#ffffff", .2, 0, 2.5), ro, (1, .4, 1))
    blo((7.2, 2.4, .3), (0, 0, 5.6), mm=m2); [blo((.2, .3, 1.0), (-1.05 + .35 * k, -.7, 6.2), mm=m2) for k in range(7)]
    for x in (-2.45, 2.45): blo((2.2, 2.1, 1.5), (x, .1, 6.5), arcos(2, .52, .9, -1.07)); blo((2.1, 2.0, 1.4), (x, .1, 7.9), arcos(2, .5, .8, -1.02)); blo((2.4, 2.3, .28), (x, .1, 8.72), mm=m2); [blo((.3, .3, .5), (x + a * 1.0, .1 - .95, 9.05)) for a in (-1, 1)]
    blo((4.4, 7.5, 4.8), (0, 4.8, 2.4)); tj = vac((0, 4.8, 4.8), v); me = bpy.data.meshes.new("tj"); me.from_pydata([(-2.5, -3.8, 0), (2.5, -3.8, 0), (0, -3.8, 2.6), (-2.5, 3.8, 0), (2.5, 3.8, 0), (0, 3.8, 2.6)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]); me.materials.append(te); oj = bpy.data.objects.new("tj", me); COL.objects.link(oj); oj.parent = tj; L.append((tj, Vector((0, 4.8, 4.8)))); ag = None
    if aguja: ag = vac((0, 5.2, 7.2), v); cil(.55, 4.6, (0, 0, 2.3), te, ag, r2=.03); caja((.8, .8, .5), (0, 0, .1), te, ag, .05); L.append((ag, Vector((0, 5.2, 7.2))))
    n = len(L); od = sorted(range(n), key=lambda i: L[i][1].z + .35 * abs(L[i][1].x))
    def f(t, T0=-99, dur=2.5):
        for r_, i in enumerate(od):
            q, p = L[i]; k = (t - T0 - dur * r_ / n) / .32
            q.location = (0, 0, -90) if k < 0 else p + Vector((0, 0, 9 * (1 - min(1, k)) ** 2 - .12 * math.sin(min(1, max(0, k - 1)) * math.pi)))
    f.v = v; f.L = L; f.tejado = tj; f.aguja = ag; f.rosa = ro; return f
class Bocadillo:   # bocadillo de cómic con cara, piernas y brazos (una frase). pon(t, pos, giro, paso, emo, k, incl). malo=True lleva tirita y zigzag
    def __init__(s, g, col="#e8f4ff", malo=False, esc=1.0, txt=None):
        s.e = esc; s.v = vac((0, 0, -60), g); s.c = vac((0, 0, .55), s.v); m, n = mat(col, .35), mat("#1c1c28", .4); caja((1.75, .55, 1.2), (0, 0, .75), m, s.c, .27, seg=5); o = cil(.26, .5, (.52, 0, .02), m, s.c, (180, 0, 0), r2=.02); o.rotation_euler = (R(180), R(-24), 0); s.o = ojos(s.c, .82, "#15151b"); s.o.v.location = (0, -.33, .98); s.b = {k: (caja(d, (0, -.29, .5), n, s.c, .03) if k != "risa" else caja(d, (0, -.29, .48), n, s.c, .06)) for k, d in (("recta", (.3, .05, .06)), ("o", (.18, .05, .2)), ("risa", (.42, .05, .18)))}; s.p = []; s.a = []
        for x in (-.4, .3): q = vac((x, 0, .22), s.c); cil(.075, .5, (0, 0, -.24), n, q); caja((.24, .4, .16), (0, -.08, -.5), mat("#ffffff", .4) if not malo else mat("#ffd23f", .4), q, .06); s.p.append(q)
        for x in (-1, 1): q = vac((x * .86, 0, .75), s.c); cil(.065, .55, (0, 0, -.27), n, q); bola(.13, (0, 0, -.58), mat("#ffffff", .5), q); s.a.append((q, x))
        if malo: ti = vac((-.5, -.29, 1.16), s.c, (0, -28, 0)); caja((.56, .04, .2), (0, 0, 0), mat("#e8b48a", .7), ti, .02); caja((.2, .05, .2), (0, -.01, 0), mat("#f6d8b8", .7), ti, .01); [caja((.34, .06, .07), (.42 + .13 * k, -.28, .4 + .0 * k), n, s.c, .02, (0, 50 * (-1) ** k, 0)) for k in range(0)]
        if txt: letra(txt, .3, mat("#1c1c28", .4), s.c, (0, -.3, .5), .04)
    def pon(s, t, pos, giro=0, paso=0.0, emo="recta", k=1.0, incl=0, br=(14, 14), vel=11, mx=0, my=0, roll=0):
        w = t * vel; s.v.location = pos; s.v.scale = (max(.001, s.e * k),) * 3; s.v.rotation_euler = (0, 0, R(giro)); s.c.location.z = .55 + .09 * paso * abs(math.sin(w)); s.c.rotation_euler = (R(incl), R(roll + 5 * paso * math.sin(w)), 0); s.o(t, mx, my, 0); [setattr(o.location, "y", -.29 if q == emo else .1) for q, o in s.b.items()]; [setattr(q, "rotation_euler", (R(sg * 38 * paso * math.sin(w)), 0, 0)) for q, sg in zip(s.p, (1, -1))]; [setattr(q, "rotation_euler", (R(-sg * 30 * paso * math.sin(w)), R(-x * b), 0)) for (q, x), b, sg in zip(s.a, br, (1, -1))]
def misil(p, col="#e8ecf4", col2="#e23b45", s=1.0, cara=True, pos=(0, 0, 0)):   # misil gordito de dibujos, de pie. f(t, mx, my) mueve los ojos; f.v; f.tapa y f.aletas para desmontarlo
    v = vac(pos, p); v.scale = (s,) * 3; m, n = mat(col, .3, .15), mat(col2, .35); cil(.72, 2.2, (0, 0, 1.6), m, v); cil(.74, .22, (0, 0, .85), n, v); cil(.74, .12, (0, 0, 2.5), n, v); tp = vac((0, 0, 2.72), v); [cil(r1, .22, (0, 0, .1 + .2 * k), n if k > 1 else m, tp, r2=r2, bev=0) for k, (r1, r2) in enumerate(((.7, .64), (.64, .52), (.52, .35), (.35, .1)))]; bola(.11, (0, 0, .84), n, tp); cil(.45, .3, (0, 0, .35), mat("#3a3f56", .4, .5), v, r2=.62); al = []
    for a in (0, 90, 180, 270): q = vac((0, 0, .7), v, (0, 0, a + 45)); caja((.75, .14, .9), (.85, 0, -.1), n, q, .06, (0, 28, 0)); al.append(q)
    o = ojos(v, 1.05, "#1c1c28"); o.v.location = (0, -.72, 1.95); cil(.16, .05, (0, -.72, 1.45), mat("#ffd23f", .4), v, (90, 0, 0)); [caja((.05, .06, .13), (.085 * math.cos(math.radians(a)), -.75, 1.45 + .085 * math.sin(math.radians(a))), mat("#1c1c28", .5), v, 0, (0, 90 - a, 0)) for a in (90, 210, 330)]
    if not cara: o.v.scale = (.001,) * 3
    def f(t, mx=0, my=0, f0=0): o(t, mx, my, f0)
    f.v = v; f.tapa = tp; f.aletas = al; return f
def contador(g, n=5, tam=1.5, col="#ffd23f", fondo="#1c2030"):   # marcador mecánico de n cifras. f(texto, pos, giros) ; f.v
    v = vac((0, 0, -60), g); L = []; an = tam * .95; caja((an * n + .5, .5, tam * 1.6), (0, .1, 0), mat("#3a4058", .4, .3), v, .15); m = mat(col, .3, 0, 1.4)
    for i in range(n):
        q = vac(((i - (n - 1) / 2) * an, -.2, 0), v); caja((an * .9, .2, tam * 1.3), (0, 0, 0), mat(fondo, .4), q, .06); caja((an * .9, .03, .04), (0, -.12, 0), mat("#0c0e16", .6), q, 0); L.append((q, {c: letra(c, tam, m, q, (0, 0, -60), .05) for c in "0123456789"}))
    def f(txt, pos, gir=None):
        v.location = pos; txt = str(txt).rjust(n)
        for i, ((q, D), c) in enumerate(zip(L, txt)): [setattr(o, "location", (0, -.13, 0) if k == c else (0, 0, -60)) for k, o in D.items()]; q.rotation_euler = (R((gir or [0] * n)[i]), 0, 0)
    f.v = v; f.L = L; return f
class Pompon:   # pájaro-pompón inventado: redondo, sin patas, con rizo y cara de pocos amigos. pon(t, pos, giro, k, incl, roll, bote)
    def __init__(s, g, col="#2fb8a8", pico="#ff9ac0", esc=1.0, sem=1):
        q = random.Random(sem); s.e = esc; s.v = vac((0, 0, -60), g); s.c = vac((0, 0, .8), s.v); m = tela(col, .95, 30, .5); bola(.74, (0, 0, 0), m, s.c)
        for i in range(46): a, b = i * 2.39996, math.acos(1 - 2 * (i + .5) / 46); r = .7; p = (r * math.sin(b) * math.cos(a), r * math.sin(b) * math.sin(a), r * math.cos(b)); (bola(.17 + .05 * q.random(), p, m, s.c) if not (p[1] < -.42 and -.35 < p[2] < .45) else None)
        for i, (x, z, r) in enumerate(((0, .82, .15), (.12, 1.0, .13), (.27, 1.08, .11), (.38, 1.0, .09))): bola(r, (x, 0, z), m, s.c)
        s.oj = []
        for x in (-1, 1): o = vac((x * .27, -.62, .16), s.c); bola(.23, (0, 0, 0), mat("#ffffff", .12), o, (1, .55, 1)); u = bola(.105, (0, -.1, -.02), mat("#14101a", .1), o, (1, .5, 1)); pa = caja((.5, .3, .22), (0, -.03, .19), m, o, .08, (0, x * 14, 0)); s.oj.append((o, u, pa, x))
        s.pk = [vac((0, -.72, -.12), s.c) for _ in (0, 1)]; [cil(.17, .34, (0, -.1, 0), mat(pico, .35), v, (90, 0, 0), r2=.03) for v in s.pk]; [setattr(v, "scale", (1.5, 1, .55)) for v in s.pk]; s.al = [bola(.27, (x * .8, .02, -.08), m, s.c, (.42, 1, .85)) for x in (-1, 1)]
    def pon(s, t, pos, giro=0, k=1.0, incl=0, roll=0, bote=0.0, habla=False, fase=0, mx=0, my=0, estira=1.0):
        w = abs(math.sin(t * 7 + fase)) * bote; s.v.location = pos; s.v.scale = (max(.001, s.e * k),) * 3; s.v.rotation_euler = (0, 0, R(giro)); s.c.location.z = .8 + .5 * w; s.c.rotation_euler = (R(incl), R(roll), 0); a = 1 - .16 * bote * (1 - min(1, w * 5)) * 1.0; s.c.scale = (1 / a, estira / a, a); ab = .25 if (t + fase) % 3.1 < .12 else 1; b = .16 * (int(t * 9) % 2) if habla else .02
        for o, u, pa, x in s.oj: u.location.x = .07 * mx; u.location.z = -.02 + .06 * my; o.scale = (1, 1, ab)
        s.pk[0].rotation_euler = (R(-30 * b * 3), 0, 0); s.pk[1].rotation_euler = (R(30 * b * 3), 0, 0); s.pk[0].location.z = -.12 + b * .3; s.pk[1].location.z = -.2 - b * .3; [setattr(q, "rotation_euler", (0, R(x * 40 * abs(math.sin(t * 12 + fase)) * (bote > .5)), 0)) for q, x in zip(s.al, (-1, 1))]
def casajuego(p, col, tam=(1.0, .28, 1.35), n=None):   # cajita de juego genérica
    v = vac((0, 0, -60), p); caja(tam, (0, 0, 0), mat(col, .4), v, .04); caja((tam[0] * .76, .02, tam[2] * .56), (0, -tam[1] / 2 - .005, .08), mat("#ffffff", .5), v, .01); n and letra(str(n), tam[2] * .4, mat("#22243a", .5), v, (0, -tam[1] / 2 - .03, .08), .04); return v
def carta(p, n="A", palo="c", s=1.0, pos=(0, 0, 0), rot=(0, 0, 0), dorso="#3a5ad8"):   # carta de baraja (mira a −Y), 1,5 x 2,1. palo: c corazones, d diamantes, t tréboles, p picas
    v = vac(pos, p, rot); v.scale = (s,) * 3; caja((1.5, .07, 2.1), (0, 0, 0), mat("#fbfaf4", .45), v, .03); caja((1.36, .02, 1.96), (0, .036, 0), mat(dorso, .5), v, .02); m = mat("#d8283a" if palo in "cd" else "#1c1c28", .4)
    def sim(e, x, z, gi=0):
        w = vac((x, -.045, z), v, (0, gi, 0)); w.scale = (e,) * 3
        if palo == "c": [bola(.24, (a * .2, 0, .14), m, w, (1, .12, 1)) for a in (-1, 1)]; o = caja((.42, .05, .42), (0, 0, -.06), m, w, .03, (0, 45, 0)); o.scale = (1.02, 1, 1.02)
        elif palo == "d": o = caja((.46, .05, .46), (0, 0, 0), m, w, .02, (0, 45, 0)); w.scale = (e * .85, e, e * 1.15)
        elif palo == "t": [bola(.2, (.22 * a, 0, b), m, w, (1, .12, 1)) for a, b in ((-1, -.04), (1, -.04), (0, .26))]; caja((.1, .05, .4), (0, 0, -.24), m, w, .01)
        else: [bola(.21, (a * .18, 0, -.08), m, w, (1, .12, 1)) for a in (-1, 1)]; caja((.38, .05, .38), (0, 0, .1), m, w, .02, (0, 45, 0)); caja((.09, .05, .34), (0, 0, -.28), m, w, .01)
    sim(1.15, 0, 0); [(letra(n, .42, m, v, (sg * -.52, -.05, sg * .76), .03), sim(.34, sg * -.52, sg * .42, 0 if sg > 0 else 180)) for sg in (1,)]; q = letra(n, .42, m, v, (.52, -.05, -.76), .03); q.rotation_euler = (0, R(180), 0); return v
def raton(p, pos=(0, 0, 0), s=1.0, col="#ece6d6", rot=(0, 0, 0)):   # ratón de ordenador de los 90, visto desde arriba (apoyado en z=0, cable hacia +Y)
    v = vac(pos, p, rot); v.scale = (s,) * 3; caja((.62, 1.0, .36), (0, 0, .2), mat(col, .45), v, .14, seg=5); [caja((.27, .38, .06), (x * .15, .27, .38), mat("#d4cdbb", .45), v, .03) for x in (-1, 1)]; return v
def flecha(p, s=1.0, col="#ffffff", pos=(0, 0, -60)):   # puntero de ordenador gigante, punta en el origen, mira a −Y
    v = vac(pos, p); v.scale = (s,) * 3; F = [(0, 0), (0, -1.6), (.37, -1.26), (.63, -1.86), (.9, -1.74), (.64, -1.16), (1.14, -1.14)]; n = len(F)
    for e, y0, y1, m in ((1.0, -.1, .1, mat(col, .35, 0, .25)), (1.12, -.06, .14, mat("#14141c", .5))): c = (.45, -1.0); P_ = [(c[0] + (x - c[0]) * e, c[1] + (z - c[1]) * e) for x, z in F]; me = bpy.data.meshes.new("fl"); me.from_pydata([(x, y, z) for y in (y0, y1) for x, z in P_], [], [(0, 1, 2), (0, 2, 5), (0, 5, 6), (2, 3, 4), (2, 4, 5), (n, n + 2, n + 1), (n, n + 5, n + 2), (n, n + 6, n + 5), (n + 2, n + 4, n + 3), (n + 2, n + 5, n + 4)] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]); me.materials.append(m); o = bpy.data.objects.new("fl", me); COL.objects.link(o); o.parent = v
    return v
def birrete(pj, col="#23283c"): v = vac((0, 0, 1.5), pj.cab); cil(.92, .4, (0, 0, .0), mat(col, .6), v); caja((2.3, 2.3, .12), (0, 0, .26), mat(col, .6), v, .02); bola(.1, (0, 0, .36), mat("#ffd23f", .4), v); cil(.03, .9, (.95, -.95, -.1), mat("#ffd23f", .4), v, bev=0); cil(.09, .3, (.95, -.95, -.6), mat("#ffd23f", .4), v); return v
def tecla(p, d, col="#e23b45", s=1.0, pos=(0, 0, 0), rot=(0, 0, 0), base="#2a2e40"):   # botón gigante de mando. d: arr, aba, izq, der, o una letra. Mira a −Y. Devuelve el vacío; .cara para hundirla
    v = vac(pos, p, rot); v.scale = (s,) * 3; caja((1.3, .3, 1.3), (0, .12, 0), mat(base, .4), v, .14, seg=4); c = vac((0, 0, 0), v); caja((1.08, .34, 1.08), (0, 0, 0), mat(col, .3), c, .16, seg=4); b = mat("#ffffff", .3, 0, .5)
    if d in ("arr", "aba", "izq", "der"): w = vac((0, -.18, 0), c, (0, dict(arr=0, der=90, aba=180, izq=-90)[d], 0)); me = bpy.data.meshes.new("tr"); F = [(-.36, .02), (.36, .02), (0, .42), (-.14, -.36), (.14, -.36), (.14, .04), (-.14, .04)]; n = 7; me.from_pydata([(x, y, z) for y in (-.05, .05) for x, z in F], [], [(0, 1, 2), (3, 4, 5, 6), (0, 2, 9, 7), (2, 1, 8, 9), (1, 0, 7, 8), (4, 3, 10, 11), (5, 4, 11, 12), (3, 6, 13, 10)]); me.materials.append(b); o = bpy.data.objects.new("tr", me); COL.objects.link(o); o.parent = w
    else: letra(d, .85, b, c, (0, -.18, -.02), .06)
    v["c"] = c.name; return v
def hunde(v, k): bpy.data.objects[v["c"]].location.y = .16 * k
class Mini:   # muñequito sencillo para multitudes (6 piezas). pon(t, pos, giro, paso, k, brazos)
    def __init__(s, g, col="#e23b45", piel="#f2c79b", pelo="#3a2418", esc=1.0, gorra=None):
        s.e = esc; s.v = vac((0, 0, -60), g); s.c = vac((0, 0, 0), s.v); m = mat(col, .5); caja((.5, .32, .5), (0, 0, .55), m, s.c, .08, seg=2); caja((.62, .56, .54), (0, 0, 1.1), mat(piel, .6), s.c, .12, seg=3); caja((.66, .6, .2), (0, .01, 1.34), mat(gorra or pelo, .6), s.c, .07, seg=2); gorra and caja((.5, .3, .06), (0, -.38, 1.27), mat(gorra, .6), s.c, .02, seg=1); [bola(.06, (x * .14, -.28, 1.12), mat("#14101a", .2), s.c, (1, .4, 1.3)) for x in (-1, 1)]; s.p = [caja((.18, .22, .32), (x * .13, 0, .15), mat("#2b3350", .6), s.c, .04, seg=1) for x in (-1, 1)]; s.a = []
        for x in (-1, 1): q = vac((x * .32, 0, .74), s.c); caja((.14, .16, .42), (0, 0, -.18), m, q, .05, seg=1); s.a.append((q, x))
    def pon(s, t, pos, giro=0, paso=0.0, k=1.0, br=0, fase=0, roll=0, incl=0, vel=10):
        w = t * vel + fase; s.v.location = pos; s.v.scale = (max(.001, s.e * k),) * 3; s.v.rotation_euler = (R(incl), R(roll), R(giro)); s.c.location.z = .09 * paso * abs(math.sin(w)); s.c.rotation_euler = (0, R(6 * paso * math.sin(w)), 0); [setattr(o.location, "y", sg * .16 * paso * math.sin(w)) for o, sg in zip(s.p, (1, -1))]; [setattr(q, "rotation_euler", (R(x * 30 * paso * math.sin(w)), R(-x * br), 0)) for q, x in s.a]
class Bicho:   # criaturita inventada (tipo 0-5: orejas, cuernos, antenas, cresta, púas, hoja). pon(t, pos, giro, bote, k, fase, roll, aplasta)
    def __init__(s, g, col="#ff8a5a", tipo=0, esc=1.0, c2="#ffffff"):
        s.e = esc; s.v = vac((0, 0, -60), g); s.c = vac((0, 0, .62), s.v); m, n = mat(col, .55), mat(c2, .55); bola(.6, (0, 0, 0), m, s.c, (1, .92, 1)); bola(.42, (0, -.24, -.12), n, s.c, (.95, .85, 1)); s.oj = []
        for x in (-1, 1): o = vac((x * .22, -.5, .14), s.c); bola(.15, (0, 0, 0), mat("#ffffff", .12), o, (.9, .5, 1.1)); u = bola(.08, (0, -.06, 0), mat("#14101a", .1), o, (1, .5, 1.1)); s.oj.append((o, u)); bola(.17, (x * .28, -.12, -.6), m, s.c, (1, 1.4, .6)); bola(.13, (x * .6, -.12, -.1), m, s.c, (.7, .8, 1.3))
        s.bo = caja((.2, .05, .06), (0, -.58, -.12), mat("#3a1a24", .5), s.c, .02, seg=2)
        if tipo == 0: [cil(.17, .5, (x * .34, 0, .62), m, s.c, (0, x * 22, 0), r2=.03) for x in (-1, 1)]
        elif tipo == 1: [cil(.1, .42, (x * .3, -.05, .62), n, s.c, (0, x * 30, 0), r2=.01) for x in (-1, 1)]
        elif tipo == 2: [(cil(.03, .45, (x * .2, 0, .72), m, s.c, (0, x * 20, 0), bev=0), bola(.1, (x * .28, 0, .95), n, s.c)) for x in (-1, 1)]
        elif tipo == 3: [cil(.16, .4, (0, -.1 + .18 * k, .66 - .08 * k), n, s.c, (-14 * k, 0, 0), r2=.02) for k in range(3)]
        elif tipo == 4: [cil(.12, .34, (.5 * math.sin(a), .1, .5 * math.cos(a) + .1), n, s.c, (0, math.degrees(a), 0), r2=.01) for a in (-1.2, -.6, 0, .6, 1.2)]
        else: [caja((.24, .06, .5), (x * .12, 0, .8), mat("#4ab05a", .6), s.c, .06, (0, x * 26, 0), seg=2) for x in (-1, 1)]
    def pon(s, t, pos, giro=0, bote=0.0, k=1.0, fase=0, roll=0, aplasta=1.0, mx=0, my=0, incl=0, vel=8):
        w = abs(math.sin(t * vel + fase)) * bote; s.v.location = pos; s.v.scale = (max(.001, s.e * k),) * 3; s.v.rotation_euler = (0, 0, R(giro)); s.c.location.z = .62 * aplasta + .4 * w; s.c.rotation_euler = (R(incl), R(roll), 0); s.c.scale = (2 - aplasta, 1, aplasta); ab = .12 if (t + fase) % 2.7 < .12 else 1
        for o, u in s.oj: o.scale = (1, 1, ab); u.location.x, u.location.z = .05 * mx, .05 * my
class Colado(Bicho):   # el polizón: verde lima, orejas caídas enormes, cola a rayas y un diente
    def __init__(s, g, esc=1.0):
        Bicho.__init__(s, g, "#b8e04a", 9, esc, "#f6f8d0"); m, n = mat("#b8e04a", .55), mat("#2a8a7a", .55); s.or_ = []
        for x in (-1, 1): q = vac((x * .42, 0, .42), s.c); bola(.24, (x * .3, 0, .02), m, q, (1.5, .5, .8)); bola(.26, (x * .72, 0, -.2), n, q, (.9, .5, 1.4)); s.or_.append((q, x))
        s.co = vac((0, .5, -.3), s.c); [bola(.2 - .012 * k, (.1 * k, .16 * k, .02 * k * k), n if k % 2 else m, s.co) for k in range(7)]; caja((.09, .04, .11), (.05, -.6, -.19), mat("#ffffff", .3), s.c, .02, seg=2); bola(.07, (0, -.6, .02), n, s.c)
    def pon(s, t, *a, **kw): Bicho.pon(s, t, *a, **kw); [setattr(q, "rotation_euler", (0, R(x * (8 + 16 * math.sin(t * 6))), 0)) for q, x in s.or_]; s.co.rotation_euler = (0, 0, R(24 * math.sin(t * 7)))
def cartucho_g(g, s=1.0, col="#9aa0ae", img=None, pos=(0, 0, 0)):   # cartucho gigante de pie, mira a −Y (4,6 x 5,2)
    v = vac(pos, g); v.scale = (s,) * 3; m, n = mat(col, .5), mat("#7a808e", .5); caja((4.6, .8, 5.0), (0, 0, 2.5), m, v, .16, seg=4); caja((3.4, .8, .5), (-.5, 0, 5.1), m, v, .1); [caja((4.7, .84, .07), (0, 0, 4.35 + .2 * k), n, v, .01) for k in range(3)]; caja((3.7, .06, 3.0), (0, -.41, 2.25), n, v, .06)
    if img: plano(3.5, 2.8, (0, -.46, 2.25), matimg(img, .5, .1), v)
    return v
def fosil(p, r=1.0, col="#d8b070", pos=(0, 0, 0)):   # amonites de piedra, en espiral, mirando a −Y
    v = vac(pos, p); m, n = mat(col, .8), mat("#a8804a", .85); N_ = 34
    for i in range(N_): a = i * .42; k = i / N_; q = r * (1.0 - .86 * k); e = r * (.36 - .27 * k); bola(e, (q * .74 * math.cos(a), 0, q * .74 * math.sin(a)), m if i % 2 else n, v, (1, .8, 1))
    bola(r * .07, (0, -.05, 0), n, v); return v
def globo(p, col): v = vac((0, 0, -60), p); bola(.55, (0, 0, 0), mat(col, .15), v, (1, 1, 1.18)); cil(.1, .14, (0, 0, -.68), mat(col, .3), v, r2=.02); cil(.012, 1.9, (0, 0, -1.65), mat("#ffffff", .6), v, v=5, bev=0); return v
