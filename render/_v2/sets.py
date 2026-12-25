# Piezas grandes reutilizables (23-dic). Se carga después de decorados.py: exec(open(os.path.join(P,"..","_v2","sets.py")).read())
COLC = ["#e85d4a", "#3fa7ff", "#ffc23f", "#4dba7a", "#a458ff", "#ff7ab0", "#23b5a6"]
CORTE = lambda i: TT[i] - .06
def kw(i, s, dt=-.1):
    """Momento en que se dice, en la frase i, la palabra que empieza por s."""
    for w in FR[i]["w"]:
        if w[0].lower().strip("¿¡*\"'.,…").startswith(s.lower()): return TT[i] + w[1] + dt
    raise ValueError((i, s, [w[0] for w in FR[i]["w"]]))
def solo_cam(*os_):   # prolongaciones de paredes y suelos: las ve la cámara, pero no dan sombra ni cambian la luz
    for o in os_: o.visible_diffuse = o.visible_glossy = o.visible_shadow = o.visible_transmission = False
def fon(g, img=None, col=None, em=.9, y=34, w=120, h=110, z=16):   # fondo enorme (cielo, espacio…). Detrás lleva otro cinco veces mayor que repite el borde: nunca se ve dónde acaba
    o = plano(w, h, (0, y, z), matimg(img, .6, em) if img else mat(col, .9, 0, em), g)
    if img:
        k = ("borde", img, em)
        if k not in M:
            m = M[k] = matimg(img, .6, em).copy(); [setattr(n, "extension", "EXTEND") for n in m.node_tree.nodes if n.type == "TEX_IMAGE"]
        b = plano(w * 5, h * 5, (0, 0, -.4), M[k], o, (0, 0, 0))
        for l in b.data.uv_layers[0].data: l.uv = ((l.uv[0] - .5) * 5 + .5, (l.uv[1] - .5) * 5 + .5)
    else: b = plano(w * 5, h * 5, (0, 0, -.4), mat(col, .9, 0, em), o, (0, 0, 0))
    solo_cam(b); return o
def tres(g, a=(0, 1, 2.4), e=(640, 400, 260), c=("#ffe3bd", "#a9c0ff", "#ff9ad0"), k=1.0):   # luz principal, relleno y contraluz
    return [luz("AREA", (-5 * k, -5.4 * k, 7.4 * k), e[0], c[0], 4 * k, g, a), luz("AREA", (5.6 * k, -4.4 * k, 6.2 * k), e[1], c[1], 3.6 * k, g, a), luz("AREA", (0, 4.4 * k, 8.6 * k), e[2], c[2], 3.4 * k, g, (0, 0, 2))]
def hab(x0, pared, suelo="suelo_osc", an=13, fo=10, al=17, zoc="#ffe6c4", noche=False, luces=None):   # habitación completa
    g = vac((x0, 0, 0)); cuarto(g, an, fo, al, matimg(suelo, .4, 0, False, (2, 2)), mat(pared, .8), zoc=zoc)
    tres(g, **(luces or (dict(e=(430, 330, 240), c=("#ffc98a", "#7f8cff", "#b07aff")) if noche else {}))); return g
def mesa(g, pos, w=4.4, d=1.6, h=1.76, pata="#23252f"):
    v = vac(pos, g); caja((w, d, .18), (0, 0, h), matimg("mesa", .3), v, .06); [caja((.18, d - .2, h - .06), (x, 0, h / 2 - .03), mat(pata, .4), v, .04) for x in (-w / 2 + .25, w / 2 - .25)]; return v
def letrero(g, img, w, h, fondo="#ffffff", em=.4):   # cartel que aparece: usar pop(o, t, t0, t1, pos)
    v = vac((0, 0, -60), g); caja((w + .16, .14, h + .16), (0, .08, 0), mat(fondo, .4), v, .08); plano(w, h, (0, 0, 0), matimg(img, .5, em), v); return v
def pop(o, t, t0, t1, pos, s=1.0, giro=-5, golpe=False):
    if not t0 <= t < t1: o.location = (0, 0, -60); return
    k = t - t0; o.location = (pos[0], pos[1], pos[2] + .07 * math.sin(k * 3)); u = 2 - out(k / .16) if golpe else max(.01, back(k / .32)); o.scale = (s * u,) * 3; o.rotation_euler = (0, R(giro + 2 * math.sin(k * 2.2)), R(6 * math.sin(k * 1.7)))
def juego(g, alto=3.2):   # caja del juego con su carátula real. Devuelve fun(t, t0, t1, pos, s)
    a, b = bpy.data.images.load(P + "/portada0.jpg", check_existing=True).size; h = alto if b >= a else alto * .8; w = h * a / b; v = vac((0, 0, -60), g); caja((w + .16, .4, h + .16), (0, 0, h / 2 + .1), mat("#16171d", .25), v, .08); plano(w, h, (0, -.206, h / 2 + .1), matimg(P + "/portada0.jpg", .3, .14), v)
    def f(t, t0, t1, pos, s=1.0):
        if not t0 <= t < t1: v.location = (0, 0, -60); return
        k = t - t0; v.location = (pos[0], pos[1], pos[2] + .1 * math.sin(k * 2.4)); v.scale = (s * max(.001, back(k / .5)),) * 3; v.rotation_euler = (0, 0, R(360 * (1 - out(k / .9)) + 9 * math.sin(k * 1.7)))
    f.v = v; return f
def confeti(g, x=(-4.5, 4.5), y=(-6, 1), n=90, z=9.5, cols=COLC, d=(.2, .02, .14)):
    c = [(caja(d, (0, 0, 0), mat(rn.choice(cols), .5), g, .008, seg=1), rn.uniform(*x), rn.uniform(*y), rn.random(), rn.uniform(1.6, 3.2)) for _ in range(n)]
    def f(t, t0, t1=1e9):
        for o, a, b, q, v in c:
            k = t - t0 - q * .5
            if 0 < k and t < t1: o.location = (a + .5 * math.sin(t * 2 + q * 9), b, z - ((k * v) % z)); o.rotation_euler = (t * 5 * v, t * 3 + q * 6, q * 6)
            else: o.location.z = -60
    return f
def lluvia(g, hacer, n, x, y, z, vel, giro=0, vx=0):   # partículas que caen sin parar (nieve, monedas…)
    c = [(hacer(k), rn.uniform(*x), rn.uniform(*y), rn.random(), rn.uniform(.7, 1.3), rn.random() * 6.28) for k in range(n)]
    def f(t, si=True):
        for o, a, b, q, v, h in c:
            if not si: o.location.z = -60; continue
            u = (t * vel * v / (z[1] - z[0]) + q) % 1; o.location = (a + .3 * math.sin(t * 1.4 + h) + vx * u, b, z[1] - (z[1] - z[0]) * u)
            if giro: o.rotation_euler = (t * giro * v + h, t * giro * .7 + h, h)
    return f
def humo(g, n=14, col="#ffffff", r=.3, em=0):   # nube de «puf». fun(t, t0, pos, tam)
    c = [(bola(r, (0, 0, 0), mat(col, .9, 0, em), g), k * 2.399, rn.uniform(.5, 1), rn.uniform(-.3, 1)) for k in range(n)]
    def f(t, t0, pos, tam=1.6, dur=.7):
        k = (t - t0) / dur
        for o, a, v, z in c:
            if not 0 <= k < 1: o.location.z = -60; continue
            q = out(k); o.location = (pos[0] + math.cos(a) * v * tam * q, pos[1] + math.sin(a) * v * tam * .6 * q, pos[2] + z * tam * q); o.scale = (max(.01, (1.3 * (1 - k))),) * 3
    return f
def estrellas(g, n=220, R0=30, z=(-10, 34), y=(14, 44), em=5): return [bola(rn.choice((.05, .08, .13)), (rn.uniform(-R0, R0), rn.uniform(*y), rn.uniform(*z)), mat(rn.choice(("#ffffff", "#cfe0ff", "#ffe9b8")), .3, 0, em), g) for _ in range(n)]
def ojos(p, s=1.0, col="#15151b", emo=0):   # cara para objetos: dos ojos con cejas
    v = vac((0, 0, 0), p); v.scale = (s,) * 3; c = []
    for x in (-1, 1): o = vac((x * .28, 0, 0), v); bola(.2, (0, 0, 0), mat("#ffffff", .15), o, (.9, .35, 1.1)); q = bola(.1, (0, -.07, 0), mat("#0c0a0c", .1), o, (1, .4, 1.1)); c.append((o, q)); caja((.32, .09, .09), (x * .28, -.02, .3), mat(col, .6), v, .04, (0, x * emo, 0))
    def f(t, mx=0, my=0, f0=0):
        ab = .1 if (t + f0) % 2.9 < .13 else 1
        for o, q in c: o.scale = (1, 1, ab); q.location = (mx * .07, -.07, my * .07)
    f.v = v; return f
def grupo(g, lista, esc=.95):   # [(tipo, x, y, giro)]
    return [Pj(k, g, (x, y, 0), gi, esc) for k, x, y, gi in lista]
def fiesta(qs, t0, t1, cada=.75, h=.5, poses=("triunfo", "manos_arriba")):   # que celebren sin parar entre t0 y t1
    for i, q in enumerate(qs):
        n = int((t1 - t0) / cada) + 1; q.poses += [(t0 + i * .11 + k * cada, poses[(k + i) % 2], .25) for k in range(n)]; q.emos.append((t0, "feliz", .1)); q.salta += [(t0 + i * .17 + k * cada, h, .42) for k in range(n)]
def nave(p, col="#e9e9ef", col2="#ff7a3c"):   # nave inventada, mira a -Y
    v = vac((0, 0, 0), p); caja((1.1, 3.0, .7), (0, 0, 0), mat(col, .3, .2), v, .28); caja((.8, 1.2, .6), (0, -1.5, .02), mat(col2, .3), v, .26); bola(.42, (0, -.7, .34), mat("#7fd8ff", .08, .2, .5), v, (1, 1.5, .7)); [caja((1.7, 1.2, .16), (x * 1.2, .6, -.08), mat(col2, .35), v, .07, (0, x * 10, x * -18)) for x in (-1, 1)]; [caja((.34, 1.5, .34), (x * 1.95, .5, -.2), mat(col, .3, .3), v, .12) for x in (-1, 1)]; fu = [bola(.22, (x * 1.95, 1.4, -.2), mat("#4fd0ff", .2, 0, 4), v, (1, 2.4, 1)) for x in (-1, 1)] + [bola(.32, (0, 1.7, 0), mat("#4fd0ff", .2, 0, 4), v, (1, 2.6, 1))]
    return v, fu
def moneda(g): return cil(.3, .09, (0, 0, -60), mat("#ffcb2e", .18, .85), g, v=24)
