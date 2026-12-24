# La olla (Elden Ring): un jugador en calzoncillos y con una olla en la cabeza ayuda a miles. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10 = (CORTE(i) for i in range(1, 11))
OLL, MIL = kw(0, "olla", -.35), kw(0, "salvó", -.1)
TIPO["jefa"] = dict(ropa="#2a2346", ropa2="#4a3d86", pant="#1b1730", pelo="#e6ecff", piel="#a9a2d6", zap="#14101f", corte="melena", ancho=1.12, sin_rubor=1)

# ================= la jefa: gigante de armadura negra, corona de cuernos y guadaña =================
def jefa(g, pos, giro, esc=2.25):
    q = Pj("jefa", g, pos, giro, esc); ne, vi, or_ = mat("#1c1830", .25, .8), mat("#8a6bff", .3, 0, 2.6), mat("#c9a24a", .25, .9)
    caja((1.5, .96, .7), (0, 0, .98), ne, q.tr, .18); caja((1.02, .12, .5), (0, -.46, .5), ne, q.tr, .06); bola(.17, (0, -.5, 1.0), vi, q.tr, (1, .5, 1)); caja((1.44, .98, .16), (0, 0, .2), or_, q.tr, .05)
    for x in (-1, 1): bola(.52, (x * .98, 0, 1.24), ne, q.tr, (1, 1, .8)); [cil(.13, .7, (x * (1.12 + .16 * k), 0, 1.6 - .16 * k), or_, q.tr, (0, x * (26 + 24 * k), 0), r2=.01, bev=0) for k in range(3)]
    caja((1.5, 1.32, .22), (0, 0, 1.2), ne, q.cab, .08); [cil(.14, 1.0 - .16 * abs(k), (k * .3, -.1 + .1 * abs(k), 1.78 - .07 * abs(k)), or_ if k % 2 else ne, q.cab, (0, k * 13, 0), r2=.01, bev=0) for k in range(-2, 3)]; bola(.13, (0, -.68, 1.22), vi, q.cab, (1, .5, 1.2))
    suelas(q, or_)
    for (o, p) in q.ojos:   # ojos negros con el iris encendido
        [cambia(b, mat("#120d24", .2)) for b in o.children if b.type == "MESH"]; [cambia(b, mat("#120d24", .2)) for b in p.children]; bola(.135, (0, -.035, 0), mat("#c46bff", .3, 0, 5), p, (.8, .3, 1.2)); bola(.05, (0, -.075, 0), mat("#ffffff", .3, 0, 7), p, (.7, .3, 1.5))
    [caja((.1, .06, .5), (x * .5, -.605, .42), mat("#6a3aa6", .6), q.cab, .02, (0, x * 14, 0)) for x in (-1, 1)]
    fal = [caja((.52, .12, 1.0), (x * .36, -.38, -.42), tela("#4a3d86"), q.cad, .05) for x in (-1, 0, 1)]
    q.capa = []
    for x in range(-2, 3):
        v = vac((x * .3, .46, 1.2), q.tr); f = []
        for k in range(5): caja((.34, .07, .62), (0, 0, -.28), tela("#5a2f8f" if (x + k) % 2 else "#6a3aa6"), v, .03); f.append(v); v = vac((0, 0, -.56), v)
        q.capa.append((x, f))
    w = vac((0, 0, -.06), q.mano["d"]); cil(.06, 4.4, (0, -.5, 0), mat("#2a2036", .4), w, (90, 0, 0), bev=0); [cil(.085, .14, (0, y, 0), or_, w, (90, 0, 0)) for y in (1.0, -.4, -2.5)]; luna(1.7, 120, .62, .09, mat("#dfe6ff", .12, .95), w, (0, -1.3, .75), (0, -90, 0)); luna(1.72, 116, .1, .11, vi, w, (0, -1.3, .75), (0, -90, 0)); q.arma = w
    return q
def ondea(q, t, v=1.0):   # la capa
    for x, f in q.capa:
        for k, o in enumerate(f): o.rotation_euler = (R((7 if k else 16) + 9 * v * math.sin(t * 4.2 - k * .9 + x * .5)), 0, R(4 * math.sin(t * 2.6 - k * .7 + x)))

# ================= A. El lago de las manos de piedra =================
A = vac((0, 0, 0)); fon(A, "x_ocaso", em=1.05, y=62, w=280, h=280, z=30); caja((170, 130, .3), (0, 10, -.15), mat("#41476f", .07, .1), A, 0); mar = matimg("x_marmol", .8)
def mano_piedra(x, y, s, g, inc=0):
    v = vac((x, y, -1.2 * s), A, (inc, 0, g)); v.scale = (s,) * 3; m = mat("#8f7fa6", .85); m2 = mat("#74678e", .85); caja((2.6, 1.1, 3.4), (0, 0, 1.7), m, v, .3); caja((2.2, 1.0, 1.6), (0, 0, -.6), m2, v, .3)
    for k, (fx, l, a) in enumerate(((-1.0, 1.5, -7), (-.34, 1.9, -2), (.34, 1.75, 3), (1.0, 1.3, 9))): b = vac((fx, 0, 3.3), v, (-8 - 7 * k, a, 0)); caja((.6, .8, l), (0, 0, l / 2), m, b, .2); c = vac((0, 0, l - .05), b, (-34 - 9 * k, 0, 0)); (k != 1) and caja((.56, .74, l * .75), (0, 0, l * .36), m, c, .2)
    b = vac((-1.3, -.1, 1.6), v, (-12, -52, 0)); caja((.62, .8, 1.5), (0, 0, .7), m, b, .2)
mano_piedra(-9.5, 15, 2.1, 14, 8); mano_piedra(10.5, 19, 2.6, -18, 4); mano_piedra(-17, 34, 3.4, 10); mano_piedra(3.5, 44, 3.0, -4)
[(cil(.9, h, (x, y, h / 2), mat("#8f7fa6", .85), A, (gx, gy, 0), v=10, bev=.08), cil(1.15, .5, (x, y, .2), mat("#74678e", .85), A, v=10)) for x, y, h, gx, gy in ((-5.6, 9, 5.5, 3, 4), (6.6, 10, 7.5, -4, -3), (13, 12, 4, 0, 6), (-13, 10, 3.6, 5, 0))]
aL = [luz("AREA", (-6, -8, 7.5), 760, "#ffd2a0", 5, A, (0, 1, 3)), luz("AREA", (7, -6, 6), 420, "#a08cff", 5, A, (0, 1, 3)), luz("AREA", (0, 13, 10), 1500, "#ff9a5c", 8, A, (0, 2, 3)), luz("AREA", (0, -3, 15), 2400, "#ffd9b0", 9, A, (0, 10, 1))]
bra = lluvia(A, lambda k: bola(rn.choice((.035, .05, .07)), (0, 0, 0), mat(rn.choice(("#ffd27a", "#ff9a5c", "#fff0c0")), .3, 0, 6), A), 46, (-7, 7), (-4, 12), (.1, 11), -1.1)
aH = heroe(A, (0, 0, 0)); aB = jefa(A, (2.6, 5, 0), -34); aT = tajo(A, "#9ff4ff"); aT2 = tajo(A, "#ffd27a"); aTb = tajo(A, "#a98cff", 3.4, 200, .8); aS = salpica(A); aO = ondas(A, 6)
aM = []   # la multitud a la que salvó
for i in range(81): f_ = i // 9; x_ = (i % 9 - 4) * 2.1 + (f_ % 2) * 1.0 + rn.uniform(-.3, .3); y_ = 4.5 + f_ * 2.6 + rn.uniform(-.4, .4); v_, b_ = soldado(A, (x_, y_, 0), -x_ * 2.5, COLC[i % 7], .92); aM.append((v_, b_, (x_, y_, 0), rn.uniform(0, 6)))
aV = []   # los que salen volando de un guadañazo
for i in range(7): v_, b_ = soldado(A, (0, 0, 0), 180, COLC[(i * 3) % 7], .95); aV.append((v_, b_, ((i % 4 - 1.5) * 1.25 + (.6 if i > 3 else 0), -3.4 - 1.5 * (i // 4), 0), i))
aA = [Pj(k, A, (x, 0, 0), g_, .95) for k, x, g_ in (("fan1", -2.5, 16), ("fan2", 2.5, -16))]
for q_ in aA: me_ = mat("#8c9ab8", .28, .85); caja((1.4, .98, 1.0), (0, 0, .74), me_, q_.tr, .2); caja((1.44, 1.02, .14), (0, 0, .26), mat("#5d6a8c", .3, .85), q_.tr, .05); [caja((.62, .64, .4), (0, 0, .02), me_, q_.b[l_][0], .16) for l_ in ("i", "d")]; espada(q_.mano["d"], 1.8)
a242 = letrero(A, "x_i242", 3.0, 1.73, "#2a2036"); aCo = confeti(A, (-4.5, 4.5), (-3, 4), 90, 11)
# --- tiempos de la pelea
G1, G2, G3 = .10, .62, 1.12   # gancho: guadañazo, salto y tajo
CLA = T1 + .62; RUN = kw(1, "deja", -.25); BAR = kw(1, "casi", -.28)
GOL = kw(3, "doscientos", .1); CAE = GOL + .98; DOS = kw(3, "ayudaron", -.25)
def esconde(L): [setattr(o.location, "z", -60) for o in L]
def actA(t):
    if t >= T7: return actA7(t)
    bra(t); g0 = t < T1; g1 = T1 <= t < T2; g3 = T3 <= t < T4; esconde([a242]); aCo(t, GOL + .5 if g3 else 1e9); cab = 0; mul = MIL <= t < T1
    ver(aA[0].raiz, False); esconde([v for v, _, _, _ in aM + aV]); esconde([q.raiz for q in aA]); gol, gol2, golb, sal, pis = [], [], [], [], []
    if g0:
        # tres golpes seguidos: esquiva por encima, voltereta y tajo cruzado
        aB.sitio = [(-9, (2.3, 4.6, 0), 0), (G3 + .1, (3.0, 6.4, 0), .3)]; aB.giros = [(-9, -30, 0)]; aB.poses = [(-9, "baston", 0), (G1 - .02, "barre_i", .10), (G2 - .1, "golpe_arriba", .2), (G2 + .22, "golpe", .1), (G3 + .1, "volando", .15)]; aB.emos = [(-9, "enfado", 0), (G3 + .1, "susto", .08)]
        aH.sitio = [(-9, (-1.35, .7, 0), 0), (G2, (-.35, 1.2, 0), .45), (G3, (-.1, 2.4, 0), .2), (OLL, (0, -1.4, 0), 0)]; aH.giros = [(-9, 48, 0), (G3 - .1, 150, .2), (OLL, 0, 0)]
        aH.poses = [(-9, "guardia", 0), (G1 - .02, "bola", .1), (G2 - .05, "bola", .1), (G3 - .12, "taj_alto", .12), (G3 + .02, "taj_baja", .09), (OLL, "jarras", 0), (OLL + .5, "hombro", .25), (MIL + .15, "triunfo", .2)]; aH.emos = [(-9, "enfado", 0), (OLL, "pillo", 0), (MIL + .15, "feliz", .12)]; aH.mira = [(-9, (.3, .3), 0), (OLL, (-.5, .1), 0), (OLL + .55, (.05, .05), .16)]; aH.salta = [(G1 + .02, 1.7, .5), (G3 + .02, .9, .3), (MIL + .45, .7, .42), (MIL + 1.1, .7, .42), (MIL + 1.75, .7, .42)]; aH.anda = []
        golb = [(G1 + .02, (.6, 1.6, 1.5), (78, 0, 20), 1.0, .3), (G2 + .22, (.6, 1.6, 2.6), (0, 0, 60), 1.0, .28)]; gol = [(G3 + .0, (.9, 3.6, 4.2), (10, 40, 10), 1.35, .26), (G3 + .16, (1.0, 3.6, 4.2), (10, -50, 10), 1.35, .26)]; gol2 = [(G3 + .08, (.9, 3.5, 3.8), (10, -30, 10), 1.2, .26)]; sal = [(G2 + .32, (.6, 1.4, 0), 1.3), (OLL + .02, (0, -1.0, 0), .3), (MIL + .85, (0, -1.4, 0), .7), (MIL + 1.5, (0, -1.4, 0), .7)]; pis = [(G1 + .5, -1.35, .7), (G2, -1.0, .9), (OLL, 0, -1.4), (MIL + .86, 0, -1.4), (MIL + 1.5, 0, -1.4), (MIL + 2.1, 0, -1.4)]
        cab = -14 * math.exp(-(t - OLL) * 5) * math.cos((t - OLL) * 20) if t > OLL else 0
    elif g1:
        aB.sitio = [(-9, (0, 5.5, 0), 0), (RUN, (0, 4.6, 0), .8)]; aB.giros = [(-9, 0, 0)]; aB.poses = [(-9, "golpe_arriba", 0), (CLA - .14, "baston", .16), (RUN, "barre_i", .3), (BAR, "barre_d", .16)]; aB.emos = [(-9, "serio", 0), (RUN, "enfado", .1), (BAR + .35, "pillo", .2)]; aB.mira = [(-9, (0, -.4), 0)]
        for v, b, p, i in aV:
            if t < RUN - .1: continue
            k = t - BAR - .05 - .025 * abs(p[0] + 2)
            if k < 0: anima_sold(t, [(v, b, (p[0], p[1] - .6 + 1.7 * cl((t - RUN) / (BAR - RUN)), 0), i)], "corre"); v.rotation_euler = (0, v.rotation_euler.y, R(180)); continue
            dx = 3.8 + .9 * (i % 3); z = 7.5 * k + (i % 3) * 1.2 * k - 8.5 * k * k; v.location = (p[0] + dx * k, p[1] + 1.1 - (2.0 + i % 4) * k, max(.45, z + .3)); v.rotation_euler = (k * (6 + i % 3), k * (4 - i % 5), k * 5)
        golb = [(BAR - .02, (0, -.6, 1.7), (84, 0, 0), 1.55, .34)]; sal = [(CLA, (2.0, 3.4, 0), 1.6), (BAR + .05, (.4, -2.0, 0), 1.8)]; esconde([aH.raiz]); pis = [(CLA, 2.0, 3.2), (CLA + .1, 2.0, 3.2)] + [(RUN + .15 * k, (k % 3 - 1) * 1.6, -3.4) for k in range(5)]
    elif g3:
        aB.sitio = [(-9, (.9, 5.4, 0), 0)]; aB.giros = [(-9, -8, 0)]; aB.poses = [(-9, "golpe_arriba", 0), (GOL + .05, "caida", .14)]; aB.emos = [(-9, "enfado", 0), (GOL + .05, "susto", .06)]
        aH.sitio = [(-9, (0, -1.2, 0), 0)]; aH.giros = [(-9, 0, 0)]; aH.salta = [(GOL + 1.1, .7, .42)] + [(DOS + .35 + k * .55, .6, .4) for k in range(5)]; aH.poses = [(-9, "taj_alto", 0), (GOL + .95, "triunfo", .2), (DOS, "abre2", 0), (DOS + .3, "triunfo", .2)]; aH.emos = [(-9, "enfado", 0), (GOL + .9, "feliz", .1), (DOS, "feliz", 0)]; aH.mira = [(-9, (0, .2), 0), (DOS, (-.9, .1), 0), (DOS + .45, (.9, .1), .2), (DOS + 1.0, (0, .1), .2)]; aH.anda = []
        for i, q in enumerate(aA): q.poses = [(-9, "manos_arriba", 0), (DOS + .2 + .15 * i, "triunfo", .2)]; q.emos = [(-9, "feliz", 0)]; q.mira = [(-9, (.8 - 1.6 * i, .1), 0), (DOS + 1.1, (0, .1), .2)]; q.salta = [(DOS + .5 + .2 * i + k * .6, .55, .4) for k in range(5)]
        gol = [(GOL - .06, (.4, 3.0, 4.6), (10, 30, 0), 1.6, .3)]; gol2 = [(GOL + .04, (.4, 3.0, 4.6), (10, -40, 0), 1.6, .3)]; sal = [(CAE, (.9, 11, 0), 3.4), (DOS + .9, (0, -1.2, 0), .7), (DOS + 1.45, (0, -1.2, 0), .7)]; pis = [(CAE, .9, 10), (CAE + .2, .9, 10), (DOS + .92, -2.5, 0), (DOS + 1.1, 2.5, 0)]; pop(a242, t, GOL + .35, DOS + .1, (0, .5, 7.7), 1.0, 5, True)
    aB.pon(t); aB.arma.rotation_euler = (0, R(96 * (1 - su((t - RUN + .1) / .3)) if g1 else 0), 0); ondea(aB, t, 1.4 if g0 else 1.0)
    if g3: u = cl((t - GOL - .12) / .95); gira(aB, (-87 * u * u * (1.15 - .15 * u), 0, 0), .1); aB.raiz.location.z -= .0; t >= DOS + .1 and setattr(aB.raiz.location, "z", aB.raiz.location.z)
    if mul: aB.raiz.location.z = -60
    if g1: pass
    else:
        aH.pon(t); aH.olla.scale = (.0001 if g3 else 1,) * 3; apunta(aH, t, [(OLL, 80, 0), (T1, 0, 0), (GOL + .95, 78, .2), (DOS, 0, 0), (DOS + .28, 78, .2)] if not (g0 and t < OLL) else []); aH.olla.rotation_euler = (R(cab * .4), R(cab + 2 * math.sin(t * 6)), 0)
        if g0:
            voltereta(aH, t, G1 + .04, .46, 1, 1, 0); voltereta(aH, t, G2 - .02, .44, 1, 1, .5)
        elif t < DOS:   # cae del cielo con las dos espadas
            u = cl((t - T3) / (GOL - T3)); aH.raiz.location = (.2, -2.0 + 5.4 * u, 7.6 - 3.4 * u * u - 2.6 * u) if t < GOL else (.2 - 1.9 * cl((t - GOL) / .5), 3.4 - 3.4 * cl((t - GOL) / .5), 1.6 * (1 - cl((t - GOL) / .5) ** 2)); aH.raiz.rotation_euler = (R(-18 if t < GOL else 0), 0, R(mz(168, 372, su((t - GOL - .72) / .38)))); sz_ = 4 * .7 * (lambda q: q * (1 - q))(cl((t - GOL - 1.1) / .42)); aH.raiz.location.z += sz_
    if g3 and t >= DOS: [q.pon(t) for q in aA]
    if mul: anima_sold(t, aM)
    aT(t, gol); aT2(t, gol2); aTb(t, golb); aS(t, sal); aO(t, pis)
POSE["abre2"] = dict(bi=(10, 80, 10), bd=(10, 80, 10))
TJ1, TJ2, SUE = kw(7, "tajo", -.08), kw(7, "otro", -.06), kw(7, "al", -.1)
def actA7(t):   # corre entre guadañazos, sube por el mango, dos tajos y la jefa cae hacia la cámara
    bra(t); esconde([a242]); esconde([v for v, _, _, _ in aM + aV]); esconde([q.raiz for q in aA]); aCo(t, SUE + .5)
    a = T7; e1, e2, e3 = a + .12, a + .5, a + .84
    aB.sitio = [(-9, (.2, 5.2, 0), 0)]; aB.giros = [(-9, 0, 0)]; aB.poses = [(-9, "barre_i", 0), (e1, "barre_d", .14), (e2, "barre_i", .14), (e3 - .12, "golpe_arriba", .12), (e3 + .1, "golpe", .1), (TJ1, "volando", .1), (TJ1 + .3, "caida", .15), (SUE, "vencida", .15)]; aB.emos = [(-9, "enfado", 0), (TJ1, "susto", .06), (SUE - .2, "sueno", .2)]; aB.mira = [(-9, (0, -.6), 0)]; aB.arma.rotation_euler = (0, 0, 0); aB.pon(t); ondea(aB, t, 1.6)
    u = cl((t - SUE) / .42); 
    if u > 0: gira(aB, (86 * u * u, 0, 0), .1); aB.raiz.location.y += 1.6 * u; aB.raiz.location.z += .5 * u
    aH.olla.scale = (1,) * 3; aH.anda = []; aH.salta = []; aH.mira = [(-9, (0, .3), 0)]; aH.emos = [(-9, "enfado", 0), (SUE, "pillo", .1)]
    aH.sitio = [(-9, (-2.2, -2.4, 0), 0), (e1, (1.3, -1.6, 0), .34), (e2, (-1.2, -.6, 0), .34), (e3, (0, 1.4, 0), .3)]; aH.giros = [(-9, 150, 0), (e2, 200, .15), (e3, 176, .15)]; aH.poses = [(-9, "corre", 0), (e1 - .02, "bola", .08), (e2 - .02, "bola", .08), (e2 + .34, "guardia", .08), (TJ1 - .14, "taj_alto", .12), (TJ1, "taj_baja", .08), (TJ2 - .1, "taj_alto", .1), (TJ2, "taj_abre", .08), (SUE - .1, "hombro", .2)]; aH.pon(t); voltereta(aH, t, e1, .34, 1, 1, .5); voltereta(aH, t, e2, .34, 1, -1, 0)
    if e2 <= t < e2 + .34: aH.raiz.location.z += 2.1 * 4 * (lambda q: q * (1 - q))((t - e2) / .34)
    if e3 <= t < TJ1: q = (t - e3) / (TJ1 - e3); aH.raiz.location = (0, .8 + 1.6 * q, 5.4 * su(q)); aH.raiz.rotation_euler = (0, 0, R(176 + 360 * su(q)))
    elif TJ1 <= t < SUE: q = (t - TJ1) / (SUE - TJ1); aH.raiz.location = (.5 * math.sin(q * 5), 2.4 - .4 * q, 5.4 + .5 * math.sin(q * math.pi)); aH.raiz.rotation_euler = (0, 0, R(176 + 720 * su(q)))
    elif t >= SUE: q = cl((t - SUE) / .4); aH.raiz.location = (-2.0 * q, 2.0 - 4.2 * q, 5.4 * (1 - q * q)); aH.raiz.rotation_euler = (0, 0, R(176 + 184 * su(q)))
    aH.olla.rotation_euler = (0, R(5 * math.sin(t * 14)), 0); apunta(aH, t, [(TJ2 + .5, 60, .2)])
    aTb(t, [(e1, (0, -.4, 1.6), (82, 0, 10), 1.6, .3), (e2, (0, .2, 1.0), (84, 0, 190), 1.6, .3), (e3 + .08, (0, 1.4, 3), (0, 0, 60), 1.2, .26)]); aT(t, [(TJ1, (.1, 2.2, 6.6), (8, 40, 0), 1.7, .28), (TJ2 + .05, (.1, 2.2, 6.4), (8, 80, 0), 1.9, .3)]); aT2(t, [(TJ1 + .1, (.1, 2.2, 6.6), (8, -40, 0), 1.5, .28), (TJ2, (.1, 2.2, 6.4), (8, -10, 0), 1.9, .3)])
    aS(t, [(e1 + .3, (1.3, -1.6, 0), .8), (e2 + .3, (-1.2, -.6, 0), .8), (e3 + .14, (0, 1.6, 0), 1.6), (SUE + .4, (.2, -1.6, 0), 3.0)]); aO(t, [(e1 + .3, 1.3, -1.6), (e2 + .32, -1.2, -.6), (SUE + .4, .2, -.6), (SUE + .5, .2, -1.6), (SUE + .4, -2.0, -2.2)], 4)
DECORADOS["A"] = (A, actA, ("#ffc9b8", .55))

# ================= P. La puerta: intento 10, 100, 200 =================
P_ = vac((200, 0, 0)); fon(P_, "x_aurora", em=1.0, y=60, w=230, h=230, z=30); plano(60, 60, (0, 4, 0), matimg("x_suelo", .55, 0, False, (7, 7)), P_, (0, 0, 0)); [caja((13 - 1.6 * k, 2.2, .45), (0, 6.6 + 1.1 * k, .22 + .42 * k), matimg("x_marmol", .7) if False else mat(c, .75), P_, .07) for k, c in enumerate(("#6f7f9c", "#7f90ae", "#8d9fbd"))]
[plano(16, 34, (x, 10.4, 17), matimg("x_muro", .8, 0, False, (3, 6)), P_) for x in (-12.4, 12.4)]; plano(9, 20, (0, 10.4, 24.6), matimg("x_muro", .8, 0, False, (2, 4)), P_); [caja((1.3, 1.6, 14.6), (x, 10.0, 7.3), mat("#4a5a80", .7), P_, .15) for x in (-4.9, 4.9)]; caja((11.6, 1.8, 1.4), (0, 9.9, 15.0), mat("#4a5a80", .7), P_, .15); [cil(.5, 1.7, (x, 9.6, 16.4), mat("#c9a24a", .3, .9), P_, r2=.02, bev=0) for x in (-4.9, 0, 4.9)]
br_ = plano(8.6, 13.4, (0, 11.4, 7.8), mat("#ff8a4a", .5, 0, 5), P_); lz = luz("AREA", (0, 11.0, 6), 1, "#ff9a5c", 6, P_, (0, -4, 1)); ho = []
for x in (-1, 1):
    b = vac((x * 4.25, 10.2, 1.2), P_); caja((4.2, .5, 13), (-x * 2.1, 0, 6.5), mat("#33284e", .45, .3), b, .1); [caja((3.9, .16, .34), (-x * 2.1, -.3, z), mat("#c9a24a", .3, .85), b, .05) for z in (1.0, 6.4, 11.8)]; [bola(.16, (-x * (.5 + 1.05 * k), -.36, z), mat("#e2bf6a", .25, .9), b) for k in range(4) for z in (1.0, 6.4, 11.8)]; luna(2.5, 172, .7, .2, mat("#c9a24a", .25, .9), b, (-x * 4.2, -.34, 6.4), (0, -x * 90, 0)); cil(.5, .16, (-x * 3.4, -.38, 4.2), mat("#e2bf6a", .25, .9), b, (90, 0, 0)); ho.append((b, x))
fu = []
for x in (-6.9, 6.9): cil(.22, 3.0, (x, 6.2, 1.5), mat("#2a2036", .5), P_); cil(.7, .6, (x, 6.2, 3.2), mat("#c9a24a", .3, .9), P_, r2=.95); fu.append(([bola(.55 - .1 * k, (x, 6.2, 3.7 + .45 * k), mat(("#3fd8ff", "#7ff0ff", "#d8fbff")[k], .4, 0, 5 + 3 * k), P_, (1, 1, 1.5)) for k in range(3)], luz("POINT", (x * .93, 5.3, 4.4), 520, "#6fe4ff", .5, P_), x))
[luz("AREA", (-6, -9, 8), 1050, "#ffe0c0", 5, P_, (0, 0, 2)), luz("AREA", (7, -7, 6), 560, "#9fc0ff", 5, P_, (0, 0, 2)), luz("AREA", (0, 5, 9), 500, "#8affea", 5, P_, (0, -1, 2))]
pH = heroe(P_, (0, 0, 0), con_olla=False, armas=False, armadura=True); pE = espada(pH.mano["d"], 2.0); pl = {n: letrero(P_, "x_i" + n, 3.0, 1.73, "#2a2036") for n in ("10", "100", "200")}; pol = humo(P_, 16, "#c9d2ea", .34); pst = estrellas(P_, 0) or [caja((.24, .07, .24), (0, 0, -60), mat("#ffd23f", .3, 0, 2.5), P_, .03, (0, 45, 0)) for _ in range(5)]
cas = vac((0, 0, -60), P_); me_ = mat("#8c9ab8", .28, .85); caja((1.6, 1.42, .56), (0, 0, .5), me_, cas, .2); [caja((.2, 1.2, .9), (x * .76, .06, 0), me_, cas, .08) for x in (-1, 1)]; caja((1.5, .2, 1.1), (0, .66, 0), me_, cas, .08); [caja((.16, .5, .32), (0, .5 - .3 * k, .96), mat("#3f6fe0", .5), cas, .07) for k in range(4)]; ptj = [caja((1.36, .22, 1.0), (0, 0, -60), me_, P_, .1), caja((.62, .6, .4), (0, 0, -60), me_, P_, .14), caja((.6, .9, .3), (0, 0, -60), me_, P_, .1), caja((.62, .6, .4), (0, 0, -60), me_, P_, .14)]
D1, D2, D3 = kw(2, "diez", -.05), kw(2, "cien", -.12), kw(2, "doscientas", -.12); FULL = ("casco", "peto", "hi", "hd", "bi", "bd", "mi", "md"); POL = kw(4, "ayudo", -.34)
pO = olla(P_); pO.location = (0, 0, -60)
def actP(t):
    if t < T5: [setattr(e, 'scale', (.001,) * 3) for e in pS]
    if t >= T5: return actP2(t)
    esconde([lia.raiz]); sen(t, 0)
    if t < T4: et = 0 if t < D1 else 1 if t < D2 else 2 if t < D3 else 3
    else: et = 4
    t0 = (T2, D1, D2, D3, T4)[et]; k = t - t0
    for i, (L, l, x) in enumerate(fu):
        for j, o in enumerate(L): w = 1 + .16 * math.sin(t * 13 + j * 2 + i) + .1 * math.sin(t * 23 + j); o.scale = (w, w, 1.5 * (2 - w) * 1.05); o.location.x = x + .08 * math.sin(t * 9 + j * 1.4 + i)
        l.data.energy = 520 * (1 + .22 * math.sin(t * 13 + i))
    ab = su((k - .0) / .5) if et == 0 else 1 - su((k - .22) / .35) if et < 4 else 0
    for b, x in ho: b.rotation_euler = (0, 0, R(-x * 78 * ab))
    lz.data.energy = 2600 * ab; ver(br_, True); esconde(pst); esconde([cas] + ptj); pO.location = (0, 0, -60); pH.anda = []; pH.salta = []; pH.tiembla = []; pE.scale = (1,) * 3
    if et == 0:   # entra tan chulo
        viste(pH, FULL); pH.sitio = [(-9, (0, .4, 0), 0), (T2 + .5, (0, 8.6, 1.2), D1 - T2 - .5)]; pH.giros = [(-9, 0, 0), (T2 + .42, 180, .25)]; pH.poses = [(-9, "hombro", 0), (T2 + .5, "taj_alto", .2)]; pH.emos = [(-9, "pillo", 0)]; pH.mira = [(-9, (.1, .1), 0)]; pH.anda = [(T2 + .55, D1 + 1, 6)]; pH.pon(t)
    elif et == 1:   # intento 10: sale volando y pierde el casco
        viste(pH, FULL[1:]); pH.poses = [(-9, "volando", 0), (t0 + .55, "tumbado", .12)]; pH.emos = [(-9, "susto", 0)]; pH.mira = [(-9, (0, .2), 0)]; pH.sitio = [(-9, (0, 0, 0), 0)]; pH.giros = [(-9, 0, 0)]; pH.pon(t); vuelo(pH, t, t0 - .12, .62, (0, 9.6, 2.0), (-.4, 1.2, 0), 1.5, (-1.25 + .5, .2, 0), .8); u = k + .1; cas.location = (1.0 + 1.1 * u, 8 - 9.5 * u, max(.75, 3.2 + 7.5 * u - 10 * u * u)); cas.rotation_euler = (u * 9, u * 5, u * 3) if cas.location.z > .76 else (R(100), 0, 1)
    elif et == 2:   # intento 100: se queda sin armadura
        viste(pH, ("bi", "bd", "mi", "md")); pH.poses = [(-9, "volando", 0), (t0 + .5, "tumbado", .12)]; pH.emos = [(-9, "susto", 0)]; pH.mira = [(-9, (.2, .2), 0)]; pH.sitio = [(-9, (0, 0, 0), 0)]; pH.giros = [(-9, 0, 0)]; pH.pon(t); vuelo(pH, t, t0 - .14, .56, (0, 9.6, 2.0), (.5, .6, 0), 1.8, (.75, .5, 1), .8)
        for i, o in enumerate(ptj): u = k + .1 - .03 * i; o.location = ((i - 1.5) * 2.0 * u + (i - 1.5) * .3, 8.5 - (9 + i % 2 * 2.5) * u, max(.2, 3 + (6.5 + i) * u - 10 * u * u)); o.rotation_euler = (u * (7 + i), u * (5 - i), u * 4) if o.location.z > .21 else (R(86), 0, i)
    elif et == 3:   # intento 200: en calzoncillos, cara al suelo delante de la cámara
        viste(pH, ()); pE.scale = (.001,) * 3; pH.poses = [(-9, "volando", 0), (t0 + .42, "tumbado", .12)]; pH.emos = [(-9, "susto", 0), (t0 + .75, "sueno", .15)]; pH.mira = [(-9, (0, .2), 0), (t0 + .9, (.7, .5), .3)]; pH.sitio = [(-9, (0, 0, 0), 0)]; pH.giros = [(-9, 0, 0)]; pH.pon(t); vuelo(pH, t, t0 - .14, .5, (0, 9.0, 2.0), (0, .0, 0), 1.7, (1.25, 0, 0), .9)
        if k > .55:
            for i, o in enumerate(pst): a = t * 4.4 + i * 1.257; o.location = (.95 * math.cos(a), -3.0 + .6 * math.sin(a), 2.0 + .12 * math.sin(a * 2)); o.rotation_euler = (0, R(45), a)
    else:   # se levanta, coge una olla y se la pone
        viste(pH, ()); pE.scale = (.001,) * 3; pH.sitio = [(-9, (0, 0, 0), 0)]; pH.giros = [(-9, 0, 0)]; pH.voz = "H"; pH.poses = [(-9, "coge_olla", 0), (POL - .3, "olla", .28), (POL + .3, "pecho", .2)]; pH.emos = [(-9, "serio", 0), (POL + .05, "pillo", .12)]; pH.mira = [(-9, (0, -.9), 0), (T4 + .5, (0, .15), .2), (POL - .3, (0, .7), .15), (POL + .1, (0, .05), .15)]; pH.pon(t)
        u = su((t - POL + .3) / .3); cz = pH.cab.matrix_world if False else None; bpy.context.view_layer.update(); hc = pH.cab.matrix_world.translation - P_.matrix_world.translation
        a = (pH.mano["i"].matrix_world.translation + pH.mano["d"].matrix_world.translation) / 2 - P_.matrix_world.translation + Vector((0, -.3, .42)); b = hc + Vector((0, .02, 1.12 + 1.1 * (1 - cl((t - POL) / .12)))); w = math.exp(-max(0, t - POL - .1) * 7) * math.cos(max(0, t - POL - .1) * 26) if t > POL + .1 else 0
        pO.location = tuple(a * (1 - u) + b * u); g_ = pH.cu.rotation_euler; pO.rotation_euler = (R(180 * (1 - u)) + g_.x * u, R(9 * w) + g_.y * u, g_.z * u)
    [pop(pl[n], t, a, b, p, s, g_, True) for n, a, b, p, s, g_ in (("10", D1 + .06, D2, (0, 3.4, 7.2), 1.0, -5), ("100", D2 + .06, D3, (0, 3.4, 7.2), 1.08, 5), ("200", D3 + .06, T3, (0, 2.6, 6.0), 1.0, -4))]
    pol(t, (D1 + .5, D2 + .42, D3 + .36)[et - 1] if 0 < et < 4 else -9, ((-.4, .2, .3), (.5, -.2, .3), (0, -1.0, .3))[et - 1] if 0 < et < 4 else (0, 0, 0), 2.0, .7)
TIPO["lia"] = dict(ropa="#3fb08a", ropa2="#2c8468", pant="#3a3557", pelo="#e2683a", piel="#f4cfa8", zap="#5d6a8c", corte="coleta", goma="#ffd23f")
lia = Pj("lia", P_, (1.5, -.6, 0), 0, .96); lia.voz = "L"; caja((1.4, .98, .96), (0, 0, .76), me_, lia.tr, .2); caja((1.44, 1.02, .14), (0, 0, .28), mat("#5d6a8c", .3, .85), lia.tr, .05); caja((.62, .64, .4), (0, 0, .02), me_, lia.b["d"][0], .16); [caja((.42, .06, .09), (x, -.505, z), mat("#fbe9c8", .8), lia.tr, .02, (0, g_, 0)) for x, z, g_ in ((-.3, .95, 40), (-.3, .95, -40))]; caja((.36, .05, .1), (.36, -.625, .5), mat("#fbe9c8", .8), lia.cab, .02, (0, 24, 0)); hum = humo(P_, 9, "#5c5570", .2)
def _sen():   # señal que brilla en el suelo: dos anillos y una olla dibujada
    v = vac((-.9, -.5, .03), P_); m = mat("#ffd86a", .3, 0, 6); r_ = []
    for a, b in ((1.5, .05), (1.2, .03)): bpy.ops.mesh.primitive_torus_add(major_radius=a, minor_radius=b, major_segments=64, minor_segments=6); o = bpy.context.object; [c.objects.unlink(o) for c in o.users_collection]; COL.objects.link(o); o.data.materials.append(m); o.parent = v; r_.append(o)
    caja((.9, .5, .03), (0, -.08, 0), m, v, .01); caja((1.15, .09, .03), (0, -.38, 0), m, v, .01); [caja((.16, .12, .03), (x * .56, .06, 0), m, v, .01) for x in (-1, 1)]; [caja((.05, .24, .03), (math.cos(a) * 1.35, math.sin(a) * 1.35, 0), m, v, .01, (0, 0, math.degrees(a) + 90)) for a in [k * .785 for k in range(8)]]; l = luz("POINT", (0, 0, .7), 1, "#ffd27a", .6, v); ch = [bola(.05, (0, 0, 0), mat("#fff0b0", .3, 0, 9), v) for _ in range(16)]
    def f(t, u): v.scale = (max(.001, u),) * 3; v.rotation_euler = (0, 0, t * .5); l.data.energy = 240 * u * (1 + .15 * math.sin(t * 9)); [setattr(o, "location", (math.cos(k * 2.4) * (1.1 + .3 * (k % 2)), math.sin(k * 2.4) * (1.1 + .3 * (k % 2)), ((t * .9 + k * .137) % 1) * 2.6)) for k, o in enumerate(ch)]
    return f
sen = _sen(); pS = [espada(pH.mano[l_], filo=c_) for l_, c_ in (("i", "#ffd27a"), ("d", "#9ff4ff"))]; EST = kw(5, "esta", -.1); QUI = kw(6, "quieta", -.12); DEJ = kw(6, "déjamela", -.15)
def actP2(t):
    for b, x in ho: b.rotation_euler = (0, 0, R(-x * 62 * su((t - DEJ - .5) / .6)))
    lz.data.energy = 2200 * su((t - DEJ - .5) / .6); esconde(pst); esconde([cas] + ptj + list(pl.values())); pol(t, -9, (0, 0, 0)); viste(pH, ()); pE.scale = (.001,) * 3; [setattr(e, "scale", (1, 1, 1)) for e in pS]; pH.anda = []; pH.salta = []
    for i, (L, l, x) in enumerate(fu): [setattr(o, "scale", (1 + .14 * math.sin(t * 13 + j * 2 + i),) * 2 + (1.6,)) for j, o in enumerate(L)]
    sen(t, back((t - T5 - .05) / .35) if t < DEJ + .3 else 1 - su((t - DEJ - .3) / .3))
    pH.sitio = [(-9, (-.9, -.5, -4.2), 0), (T5 + .32, (-.9, -.5, 0), .3), (DEJ + .55, (-.2, 9.6, 1.2), 1.7)]; pH.anda = [(DEJ + .55, DEJ + 2.4, 6)]; pH.salta = [(T5 + .5, .7, .36)]; pH.giros = [(-9, -10, 0), (T6, 24, .2), (DEJ + .35, 176, .25)]; pH.voz = "H"; pH.poses = [(-9, "triunfo", 0), (T5 + .95, "pecho", .2), (QUI, "ofrece", .16), (DEJ - .05, "taj_abre", .16), (DEJ + .5, "guardia", .2)]; pH.emos = [(-9, "feliz", 0), (T6, "pillo", .15)]; pH.mira = [(-9, (0, .1), 0), (T5 + 1.0, (.9, .1), .15), (DEJ, (0, .05), .15)]
    lia.sitio = [(-9, (4.6, -.2, 0), 0), (T5 - .1, (1.45, -.6, 0), .45)]; lia.anda = [(T5 - .1, T5 + .34, 5)]; lia.giros = [(-9, -70, 0), (T5 + .3, -30, .2), (DEJ + .7, 160, .3)]; lia.poses = [(-9, "corre", 0), (T5 + .34, "manos_arriba", .15), (EST - .05, "senala", .18), (T6 + .1, "pie", .2), (QUI, "manos_arriba", .14), (DEJ + .2, "pie", .25)]; lia.emos = [(-9, "nervio", 0), (T5 + .4, "susto", .08), (EST, "serio", .12), (QUI, "susto", .1)]; lia.mira = [(-9, (-.8, .1), 0), (EST + .25, (-.7, -.9), .15), (EST + .75, (-.7, .5), .15), (T6, (-.8, .1), .15)]
    pH.pon(t); lia.pon(t); apunta(pH, t, [(DEJ - .05, 60, .2), (DEJ + .5, 0, .2)]) if False else [setattr(e, "rotation_euler", (R(70 if t < T5 + .95 else 10 if t < DEJ else 40), 0, 0)) for e in pS]; pO.location = (0, 0, -60); hum(t, T5 + .3 + int(max(0, t - T5 - .3) / .8) * .8, (lia.raiz.location.x + .3, -.4, 3.5), .8, .8)
    bpy.context.view_layer.update(); pO.location = tuple(pH.cab.matrix_world @ Vector((0, .02, 1.12)) - P_.matrix_world.translation); e_ = pH.cab.matrix_world.to_euler(); pO.rotation_euler = e_
DECORADOS["P"] = (P_, actP, ("#8fb4e8", .55))


# ================= Q. La plaza del pueblo: mil victorias =================
def dorado(q, m):
    def r(o): return [o] + [y for h in o.children for y in r(h)]
    for o in r(q.raiz):
        if o.type == "MESH" and o not in q.boc.values(): cambia(o, m)
Q_ = vac((400, 0, 0)); fon(Q_, "x_pueblo", em=1.0, y=46, w=90, h=90, z=24); plano(70, 60, (0, 6, 0), matimg("x_adoq", .8, 0, False, (8, 7)), Q_, (0, 0, 0))
for i, (x, c, h, t_) in enumerate(((-9.4, "#ffb35c", 7.5, "#c8463a"), (-5.2, "#7fd0c4", 9.4, "#7a4a9c"), (5.4, "#ff8fa3", 9.0, "#3f6fb0"), (9.8, "#ffe08a", 7.0, "#c8463a"))):
    y = 11 + (i in (0, 3)) * -1.6; caja((4.0, 4, h), (x, y, h / 2), mat(c, .8), Q_, .15); [caja((4.6 - .9 * k, 4.6 - .9 * k, .7), (x, y, h + .3 + .62 * k), mat(t_, .7), Q_, .1) for k in range(4)]; [(caja((.9, .14, 1.2), (x + a, y - 2.02, z), mat("#5a3a52", .4), Q_, .04), caja((.7, .1, 1.0), (x + a, y - 2.06, z), mat("#ffe9a8", .3, 0, 1.6), Q_, .02), caja((1.1, .3, .16), (x + a, y - 2.12, z - .72), mat("#6fbf5c", .8), Q_, .06)) for a in (-1, 1) for z in (2.6, 5.4)]
for x in (-6.8, -2.3, 2.3, 6.8):
    for k in range(6): u = k / 5; caja((.5, .05, .55), (x - 2.0 + 4.0 * u, 6.4, 8.2 - 2.2 * 4 * u * (1 - u) * .5), mat(COLC[k % 7], .6), Q_, .02, (0, 45, 0))
cil(2.1, .5, (0, 1.6, .25), mat("#b9b2c8", .8), Q_, v=40, bev=.08); cil(1.5, 1.5, (0, 1.6, 1.2), mat("#d6d0e0", .75), Q_, v=40, bev=.08); est = heroe(Q_, (0, 1.6, 1.95), 0, 1.02); dorado(est, mat("#ffc53a", .2, .92)); est.poses = [(-9, "triunfo", 0)]; est.parpadea = False; tres(Q_, (0, .6, 3.2), (900, 520, 700), ("#ffe6c0", "#a9c8ff", "#ffd0a0"), 1.25)
qp = []
for i, (k_, x, y, c) in enumerate((("fan1", -3.0, -.9, "#3fa7ff"), ("fan2", 3.0, -.9, "#ffc23f"), ("fan3", -1.75, -2.5, "#4dba7a"), ("lia", 1.8, -2.5, "#ff6a3d"), ("fan4", -4.5, .7, "#a458ff"), ("jefe", 4.5, .8, "#e9eef8"))): q = Pj(k_, Q_, (x, y, 0), 180 if y < -2 else -x * 16, .88); olla(q.cab, c); qp.append(q)
cab_ = vac((3.1, 1.8, 0), Q_); [cil(.06, 3.4, (x, .1, 1.6), mat("#8a5a34", .6), cab_, (8, x * 6, 0), bev=0) for x in (-.7, .7)]; caja((2.0, .1, 2.3), (0, -.16, 2.6), mat("#ffffff", .6), cab_, .04); plano(1.84, 2.1, (0, -.22, 2.6), matimg("x_cuadro", .7), cab_); mil = letrero(Q_, "x_mil", 4.4, 1.9, "#2a2036"); con = confeti(Q_, (-5, 5), (-4, 5), 110, 12); VIC = kw(8, "mil", -.1); fiesta(qp, T8 + .15, T9 + .2, .62, .55)
def actQ(t):
    est.pon(T8); [setattr(e, "rotation_euler", (R(78), 0, 0)) for e in est.esp]; est.raiz.rotation_euler = (0, 0, R(18 * math.sin((t - T8) * 1.2))); est.raiz.scale = (1.02 * back((t - T8 + .1) / .4),) * 3
    [q.pon(t) for q in qp]; pop(mil, t, VIC, T9, (0, .2, 8.0), 1.0, -4, True); con(t, VIC)
DECORADOS["Q"] = (Q_, actQ, ("#ffe2c4", .55))
# ================= D. El regalo en la puerta de casa =================
D_ = vac((600, 0, 0)); fon(D_, "x_cielo", em=1.0, y=50, w=100, h=100, z=26); caja((70, 50, .3), (0, 8, -.15), mat("#6cc36a", .9), D_, 0); caja((3.4, 14, .1), (0, -1.6, .02), mat("#e8d6b4", .8), D_, .03); caja((15, .6, 12), (0, 6.4, 6), mat("#f4e3c8", .8), D_, .05); [caja((15.2, .3, .16), (0, 6.02, z), mat("#e3cda8", .8), D_, .03) for z in (2.6, 4.2, 5.8, 7.4, 9.0)]; caja((2.7, .3, 4.7), (0, 6.0, 2.35), mat("#ffffff", .6), D_, .06); dp = vac((-1.1, 5.85, .1), D_); caja((2.2, .16, 4.3), (1.1, 0, 2.15), mat("#2f8f9c", .5), dp, .06); bola(.13, (1.95, -.16, 2.1), mat("#ffd23f", .2, .9), dp); caja((3.6, 1.8, .3), (0, 5.4, 5.3), mat("#c8463a", .7), D_, .08)
for x in (-4.6, 4.6): caja((2.4, .2, 2.4), (x, 6.0, 4.4), mat("#ffffff", .6), D_, .05); caja((2.0, .1, 2.0), (x, 5.9, 4.4), mat("#8fd0ff", .1, 0, .4), D_, .02); caja((2.6, .7, .5), (x, 5.7, 2.9), mat("#9a5a38", .7), D_, .08); [bola(.3, (x - 1 + .4 * k, 5.6, 3.3 + .1 * (k % 2)), mat(COLC[(k * 2) % 7], .7), D_) for k in range(6)]
for x, s_ in ((-6.4, 1.3), (6.8, 1.6)): cil(.25 * s_, 2 * s_, (x, 2.6, s_), mat("#8a5a34", .8), D_); [bola(1.0 * s_, (x + a * s_, 2.6 + b, (2.6 + c) * s_), mat("#4fae5c", .85), D_) for a, b, c in ((-.5, 0, 0), (.5, .1, .1), (0, -.2, .7))]
bz = vac((3.0, .4, 0), D_); cil(.1, 2.0, (0, 0, 1), mat("#8a5a34", .7), bz); caja((.8, 1.2, .7), (0, 0, 2.2), mat("#3f6fe0", .4), bz, .2); caja((.08, .3, .5), (.46, .2, 2.6), mat("#ff4d4d", .4), bz, .03)
cj = vac((0, -.4, 0), D_); [caja(d, p_, mat("#c98f55", .8), cj, .03) for d, p_ in (((3.6, .12, 1.3), (0, -.74, .65)), ((3.6, .12, 1.3), (0, .74, .65)), ((.12, 1.6, 1.3), (-1.76, 0, .65)), ((.12, 1.6, 1.3), (1.76, 0, .65)), ((3.6, 1.6, .1), (0, 0, .05)))]; caja((3.7, .06, .3), (0, -.82, .65), mat("#ff4d5e", .5), cj, .02); tpa = vac((0, 0, 0), cj); caja((3.76, 1.76, .16), (0, 0, 0), mat("#d79c60", .8), tpa, .03); caja((3.8, .34, .2), (0, 0, .02), mat("#ff4d5e", .5), tpa, .02); [caja((.8, .3, .3), (x * .4, 0, .24), mat("#ff4d5e", .5), tpa, .12, (0, x * 28, 0)) for x in (-1, 1)]; lc = luz("POINT", (0, 0, 1.4), 1, "#ffe08a", .5, cj); ray = [caja((.12, .02, 5.5), (0, 0, 0), mat("#fff0b0", .4, 0, 3), cj, 0) for _ in range(0)]
dH = heroe(D_, (0, 1.3, 0), 0, 1.0, True, False); dE = vac((0, 0, -60), D_); _e = espada(dE, 4.6, "#f6fbff", "#ffd86a", "#7a1f2c"); _e.rotation_euler = (R(-90), 0, 0); dco = confeti(D_, (-4, 4), (-3, 3), 60, 10); ABR = kw(9, "regalo", -.05); ESP = kw(9, "espada", -.25); luz("AREA", (-7, -9, 11), 1500, "#fff0d2", 5, D_, (0, 0, 2)); luz("AREA", (8, -7, 7), 700, "#a9d0ff", 5, D_, (0, 0, 2)); dch = [bola(.06, (0, 0, -60), mat("#fff3b8", .3, 0, 8), D_) for _ in range(26)]
def actD(t):
    k = t - T9; cae = cl(k / .32); cj.location = (0, -.6, 6.5 * (1 - cae * cae)); s_ = 1 - .22 * math.exp(-max(0, k - .32) * 9) * math.cos(max(0, k - .32) * 24) if k > .32 else 1; cj.scale = (2 - s_, 2 - s_, s_); dp.rotation_euler = (0, 0, R(-100 * su((k - .35) / .3)))
    a = t - ABR; tpa.location = (0, 0, 1.38) if a < 0 else (2.6 * a, 1.2 * a, 1.38 + 9 * a - 9 * a * a); tpa.rotation_euler = (a * 5 if a > 0 else 0, a * 7 if a > 0 else 0, a * 3 if a > 0 else 0)
    if tpa.location.z < -.5: tpa.location.z = -60
    lc.data.energy = 170 * su(a / .2); u = su((t - ABR - .1) / .5); g_ = t >= ESP + .25
    dH.sitio = [(-9, (0, 5.0, .2), 0), (T9 + .55, (0, 1.4, 0), .5)]; dH.anda = [(T9 + .55, T9 + 1.0, 5)]; dH.poses = [(-9, "pie", 0), (T9 + 1.05, "coge_olla", .2), (ABR, "manos_arriba", .14), (ESP + .1, "olla", .2)]; dH.emos = [(-9, "feliz", 0), (ABR, "susto", .08), (ESP + .5, "feliz", .15)]; dH.mira = [(-9, (0, -.6), 0), (ABR + .15, (0, .7), .3)]; tam = [(ESP + .4, T10, 2.2)]; dH.tiembla = tam; dH.pon(t); dH.olla.rotation_euler = (0, R(3 * math.sin(t * 8) + (14 * math.sin((t - ABR) * 18) * math.exp(-(t - ABR) * 4) if a > 0 else 0)), 0)
    z = mz(.3, 5.2, u); w = R(8 * math.sin(t * 2)); dE.location = (0, -.6, z) if a > 0 else (0, 0, -60); dE.scale = (1.7, 1.7, 1.0); dE.rotation_euler = (0, 0, R(90) + t * 5 * (1 - u) + w * u)
    if g_: q = su((t - ESP - .25) / .25); dE.location = (0, mz(-.6, .75, q), mz(5.2, 4.35, q)); dE.rotation_euler = (0, R(-5 * q + 4 * math.sin(t * 9) * q), R(90) + w * (1 - q))
    for i, o in enumerate(dch): v = ((t * .8 + i * .0385) % 1); o.location = (math.cos(i * 2.4 + t) * (.5 + .9 * v), -.6 + math.sin(i * 2.4 + t) * .6, 1.2 + 6.5 * v) if a > 0 else (0, 0, -60)
    dco(t, ESP + .1)
DECORADOS["D"] = (D_, actD, ("#d8ecff", .55))
# ================= C. La cocina: la olla no va incluida =================
C_ = vac((800, 0, 0)); plano(20, 18, (0, 0, 0), matimg("x_baldosa", .35, 0, False, (3, 3)), C_, (0, 0, 0)); plano(18, 18, (0, 5, 9), mat("#ffd9a0", .8), C_); plano(18, 4.4, (0, 4.98, 5.2), matimg("x_azulejo", .25, 0, False, (4, 1)), C_); [plano(20, 18, (x, 0, 9), mat("#ffcf8c", .8), C_, (90, 0, -90 * (1 if x > 0 else -1))) for x in (-7.5, 7.5)]
caja((15, 2.2, 2.6), (0, 3.9, 1.3), mat("#3f8f8a", .6), C_, .08); caja((15.2, 2.4, .22), (0, 3.86, 2.7), mat("#f4ead8", .35), C_, .06); [(caja((1.7, .08, 2.0), (x, 2.78, 1.3), mat("#4fa9a2", .55), C_, .05), bola(.09, (x + .6, 2.68, 1.8), mat("#ffd23f", .2, .9), C_)) for x in (-5.6, -3.7, -1.85, 0, 1.85, 3.7, 5.6)]; caja((9, .9, .18), (0, 4.5, 8.3), mat("#a86a3c", .6), C_, .04)
for x, c, s_ in ((-3.4, "#3fa7ff", .8), (-1.1, "#ffc23f", .95), (1.4, "#4dba7a", .85), (3.6, "#ff7ab0", .75)): v = olla(C_, c, s_); v.location = (x, 4.45, 8.42)
for x, c in ((-5.4, "#e85d4a"), (-4.7, "#c9ced9"), (5.0, "#c9ced9"), (5.7, "#3fa7ff")): cil(.05, 1.6, (x, 4.8, 6.6), mat("#6a6478", .3, .8), C_, bev=0); cil(.36, .14, (x, 4.76, 5.7), mat(c, .3, .4), C_, (80, 0, 0))
caja((2.6, 1.6, .1), (-4.4, 3.8, 2.86), mat("#2a2a34", .3), C_, .04); vap = humo(C_, 8, "#ffffff", .22); po2 = olla(C_, "#c9ced9", .7); po2.location = (-4.4, 3.8, 3.6); po2.rotation_euler = (R(180), 0, 0)
cH = heroe(C_, (-1.95, -.2, 0), 12, .92, False, False); cL = Pj("lia", C_, (2.05, -.2, 0), -12, .9); pc = olla(C_); aj = juego(C_, 3.5); cc = confeti(C_, (-4.4, 4.4), (-4, 1), 110, 10); COG = kw(10, "olla", -.35); tres(C_, (0, 0, 2.6), (820, 480, 360), ("#ffe6c0", "#a9c8ff", "#ffb87a"), 1.15)
def actC(t):
    cH.poses = [(-9, "triunfo", 0), (COG - .1, "manos_arriba", .16), (COG + .55, "ofrece", .2)]; cH.emos = [(-9, "feliz", 0), (COG, "susto", .08), (COG + .8, "pena", .2)]; cH.mira = [(-9, (.2, .1), 0), (COG, (.5, .9), .12), (COG + .5, (.95, .3), .2)]; cH.salta = [(T10 + .15 + .6 * k, .45, .4) for k in range(2)]
    cL.poses = [(-9, "triunfo", 0), (COG - .3, "ofrece", .15), (COG + .1, "olla", .25), (COG + 1.0, "pecho", .25)]; cL.emos = [(-9, "feliz", 0), (COG, "pillo", .1)]; cL.mira = [(-9, (-.2, .1), 0), (COG - .3, (-.9, .3), .12), (COG + .5, (-.1, .1), .2)]; cL.salta = [(T10 + .4, .45, .4), (T10 + 1.0, .4, .4)]; cH.pon(t); cL.pon(t); bpy.context.view_layer.update()
    f = lambda q: q.cab.matrix_world @ Vector((0, .02, 1.12)) - C_.matrix_world.translation; a, b = f(cH), f(cL); u = su((t - COG) / .55); pc.location = tuple(a * (1 - u) + b * u + Vector((0, -.5 * math.sin(u * math.pi), 2.3 * math.sin(u * math.pi)))); pc.rotation_euler = (0, R(360 * u), 0); s_ = .92 - .02 * u; w = 1 - .16 * math.exp(-max(0, t - COG - .55) * 8) * math.cos(max(0, t - COG - .55) * 26) if t > COG + .55 else 1; pc.scale = (s_ * (2 - w), s_ * (2 - w), s_ * w)
    aj(t, T10 + .12, 1e9, (0, -1.0, .1), 1.0); cc(t, T10 + .3); vap(t, T10 + int((t - T10) / .7) * .7, (-4.4, 3.8, 4.4), .7, .9)
DECORADOS["C"] = (C_, actC, ("#ffe6c8", .5))

PLANOS = [
 (0, G2 - .02, "A", cam((-.7, -8.9, 1.5), (-.4, -8.3, 1.5), (.1, 2.4, 4.4), (.05, 2.4, 4.2), 26, 26, 5)),
 (G2 - .02, OLL, "A", cam((-2.8, -6.6, 1.5), (-1.9, -6.0, 1.7), (.0, 3, 3.9), (.6, 3.2, 3.9), 26, 26, 5)),
 (OLL, MIL, "A", cam((.7, -7.4, 3.2), (.15, -6.5, 3.35), (0, -1.4, 3.4), (0, -1.4, 3.5), 33, 35, 2.2, out)),
 (MIL, T1, "A", cam((0, -8.0, 3.2), (0, -11.0, 6.0), (0, 0, 3.6), (0, 3, 4.0), 29, 28, 7)),
 (T1, RUN - .1, "A", cam((-2.6, -3.4, .7), (-.6, -4.6, 2.0), (.2, 5.2, 2.0), (.5, 5.2, 6.3), 26, 26, 5, out)),
 (RUN - .1, BAR + .78, "A", cam((1.8, -12.6, 3.4), (.4, -11.8, 3.8), (0, 0, 4.4), (.6, 0, 4.5), 27, 28, 6)),
 (BAR + .78, T2, "A", cam((-1.0, -4.4, 5.4), (-.3, -3.0, 5.9), (.75, 4.4, 6.5), (.8, 4.4, 6.9), 30, 33, 2.8)),
 (T2, D1, "P", cam((.9, -5.6, 2.0), (0, -7.4, 2.9), (0, 2, 3.7), (0, 6, 4.6), 26, 26, 4.5)),
 (D1, D2, "P", cam((-1.8, -9.0, 2.9), (-.7, -7.6, 2.9), (0, 1.8, 3.4), (-.2, 0, 2.6), 27, 28, 4.5)),
 (D2, D3, "P", cam((3.0, -8.2, 1.8), (1.8, -7.4, 2.2), (.3, 1.6, 3.5), (.45, 0, 2.5), 26, 27, 4.5)),
 (D3, T3, "P", cam((0, -10.4, 2.2), (0, -8.2, 2.3), (0, 0, 2.7), (0, -2, 1.75), 28, 31, 3, out)),
 (T3, DOS, "A", cam((-2.4, -9.6, 2.4), (-.4, -10.8, 4.6), (.3, 3, 5.0), (.3, 4, 3.9), 26, 26, 6)),
 (DOS, T4, "A", cam((-.7, -8.6, 2.5), (0, -7.9, 2.7), (0, -.6, 3.1), (0, -.6, 3.2), 28, 29, 3.4)),
 (T4, T5, "P", cam((.55, -6.4, 2.9), (0, -5.3, 3.2), (0, 0, 3.2), (0, 0, 3.35), 32, 34, 2.2)),
 (T5, EST - .05, "P", cam((-.4, -8.2, 2.6), (.1, -7.4, 2.8), (.2, 0, 3.0), (.2, 0, 3.1), 30, 31, 3.4)),
 (EST - .05, T6, "P", cam((-.2, -5.6, 3.2), (.5, -4.7, 3.15), (1.3, -.4, 3.0), (1.35, -.4, 3.05), 33, 35, 2.0)),
 (T6, DEJ - .05, "P", cam((.8, -5.2, 3.1), (.2, -4.6, 3.2), (-.8, -.4, 3.3), (-.8, -.4, 3.4), 32, 34, 2.0)),
 (DEJ - .05, T7, "P", cam((1.0, -7.6, 1.5), (.4, -8.6, 2.2), (-.2, 1, 3.4), (0, 3, 4.0), 27, 27, 4)),
 (T7, TJ1 - .12, "A", cam((2.6, -9.6, 1.6), (-1.6, -9.0, 2.0), (0, 2, 4.0), (0, 2, 4.4), 26, 26, 5)),
 (TJ1 - .12, SUE - .05, "A", cam((-2.8, -5.6, 4.2), (-1.4, -6.2, 5.0), (0, 3, 6.0), (0, 3, 6.0), 27, 27, 5)),
 (SUE - .05, T8, "A", cam((.4, -11.0, 2.6), (-.4, -10.2, 2.2), (-.6, 0, 3.6), (-.9, 0, 2.7), 27, 29, 5, out)),
 (T8, VIC, "Q", cam((-2.2, -9.4, 2.0), (-.6, -10.4, 3.0), (0, 1, 3.6), (0, 1, 4.4), 28, 27, 5)),
 (VIC, T9, "Q", cam((.8, -11.6, 3.4), (0, -12.4, 3.8), (0, 1, 4.8), (0, 1, 4.9), 27, 28, 6)),
 (T9, ABR + .05, "D", cam((1.2, -9.6, 3.0), (.3, -8.4, 3.2), (0, 0, 2.8), (0, 0, 2.7), 29, 30, 4)),
 (ABR + .05, T10, "D", cam((-.9, -8.4, 1.5), (0, -9.4, 2.4), (0, 0, 4.0), (0, 0, 4.5), 27, 27, 5)),
 (T10, FIN + 9, "C", cam((0, -11.4, 3.0), (0, -10.2, 3.1), (0, 0, 2.9), (0, 0, 2.95), 31, 32, 4, out)),
]
