# Nochebuena: el río entra en la oficina. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; RIO = .12; LLE = kw(0, "llevó", -.2); UNI = kw(1, "universo", -.3); ENE = kw(2, "nos", -.15); DES = kw(3, "desborda", -.3); ARR = kw(4, "arriba", -.15); MUE = kw(5, "adiós", -.2); NOC = kw(6, "cubre", -.45); NIH = kw(7, "ni", -.15); PAL = kw(8, "palos", -.25); ARL = kw(8, "arreglándolo", -.3); PLA = kw(9, "planetas", -.35); MOJ = kw(10, "mojarse", -.25)
G4 = [("ana", "#ff7a3c", "#7a3b1e", "melena", "#f4cfa8"), ("leo", "#3fa7ff", "#2b1c12", "revuelto", "#f2c79b"), ("raj", "#4dba7a", "#1b1b22", "corto", "#a86a44"), ("tom", "#a458ff", "#d2a14c", "lado", "#f4cfa8")]
for n, c, p, co, pi in G4: TIPO[n] = dict(ropa=c, ropa2="#ffffff", pant="#2b3350", pelo=p, piel=pi, zap="#ffffff", corte=co, **({"gafas2": 1} if n == "raj" else {}))
TIPO.update(seg=dict(ropa="#4a4f66", ropa2="#3a3f54", pant="#2b2d3a", pelo="#8b8f9c", piel="#e8b48a", zap="#ffd23f", corbata="#ffd23f", barba="#8b8f9c", corte="lado", ancho=1.18)); NOM = [q[0] for q in G4]; MA = mat("#2f8fb0", .06, 0, .16); MAS = mat("#dff6ff", .5, 0, .5)
def pc(g, s=1.0): v = vac((0, 0, -60), g); v.scale = (s,) * 3; caja((1.7, .16, 1.15), (0, 0, .3), mat("#1c1d26", .35), v, .06); plano(1.55, 1.0, (0, -.09, .3), matimg("x_univ", .3, 1.0), v); cil(.1, .4, (0, .05, -.42), mat("#1c1d26", .35), v); caja((.8, .5, .07), (0, .05, -.62), mat("#1c1d26", .35), v, .03); return v
def oficina(x0, noche=True):
    g = vac((x0, 0, 0)); cuarto(g, 13, 10, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), matimg("x_pared", .8, 0, False, (2, 3)), zoc="#c9d4e8"); tres(g, e=(420, 360, 300), c=("#ffd0a0", "#8fb0ff", "#a8c4ff")); ventana(g, -3.2, 4.8, 6.4, 3.2, 3.6, "x_tormenta", .9); ventana(g, 1.6, 4.8, 6.4, 3.2, 3.6, "x_tormenta", .9); [luz("AREA", (x, 4.2, 6.4), 60, "#9fb8ff", 2.6, g, (x, 0, 2)) for x in (-3.2, 1.6)]; return g
def salpicon(g, n=30, r=.12):   # f(t, t0, pos, tam)
    c = [(bola(rn.uniform(.5, 1.3) * r, (0, 0, -60), MAS, g), rn.random() * 6.28, rn.uniform(.4, 1.1), rn.uniform(.6, 1.2)) for _ in range(n)]
    def f(t, t0, pos, tam=2.0, dur=.8):
        k = (t - t0) / dur
        for o, a, v, z in c: o.location = (pos[0] + math.cos(a) * v * tam * k, pos[1] + math.sin(a) * v * tam * k, pos[2] + z * tam * 3.2 * k * (1 - k * .95)) if 0 <= k < 1 else (0, 0, -60)
    return f

# ================= A. La oficina: entra el agua =================
A_ = oficina(0); aA = agua(A_, 13, 15, MA, 46, 60, (0, -2.4)); mA = [vac((x, 1.4, 0), A_) for x in (-2.4, 2.0)]; [mesa(q, (0, 0, 0), 3.2, 1.5) for q in mA]; pA = [pc(A_) for _ in range(4)]; anA = arbolnav(A_, (4.6, 3.4, 0), .95); sil = [silla(A_, (0, 0, 0), 0, c) for c in ("#e8604a", "#ffd23f")]; cho = [bola(rn.uniform(.06, .17), (0, 0, -60), MAS, A_) for k in range(80)]; cas = [cascada(A_, x, 4.75, 6.0, 2.7, 5.2, MA) for x in (-3.2, 1.6)]; sA = salpicon(A_, 40, .14); pa_ = [caja((.5, .02, .7), (0, 0, -60), mat("#ffffff", .7), A_, .004, seg=1) for _ in range(22)]; gA = [Pj(n, A_, (0, 0, -60), 0, .92) for n in NOM]; gA[0].voz = "L"
gA[0].poses = [(-9, "manos_arriba", 0), (ARR, "golpe_arriba", .15)] + [(ARR + .3 + .35 * k, ("manos_arriba", "golpe_arriba")[k % 2], .16) for k in range(6)]; gA[0].emos = [(-9, "susto", 0)]
for i, q in enumerate(gA[1:3]): q.poses = [(-9, "abraza", 0), (ARR + .1 * i, "olla" if "olla" in POSE else "golpe_arriba", .2)]; q.emos = [(-9, "susto", 0)]
luz("POINT", (3.6, 2.2, 3.4), 160, "#ffb870", .5, A_)
def actA(t):
    h = t < Z[1]; L = Z[4] <= t < Z[5]; k = t - RIO; z = (-60 if k < 0 else 3.2 * su(k / 2.8)) if h else 1.0 + .45 * (t - Z[4]); aA(t, z, .16 if h else .12, 4 if h else 3); zz = max(0, z)
    for i, q in enumerate(mA): q.location = (q.location.x, 1.4, max(0, zz - 1.0) + .1 * math.sin(t * 2 + i)) if h else (q.location.x, 1.4, 0); q.rotation_euler = (R(5 * math.sin(t * 2 + i)) if zz > 1.2 and h else 0, R(7 * math.sin(t * 1.7 + i * 2)) if zz > 1.2 and h else 0, 0)
    for i, o in enumerate(pA):
        x = (-2.9, -1.7, 1.5, 2.7)[i]; f_ = h and zz > 1.6; o.location = (x + (.6 * math.sin(t * 1.3 + i) if f_ else 0), (1.3 if not f_ else 1.3 - 1.6 * cl((zz - 1.6))), 2.45 + max(0, zz - 1.5) * 1.0 + (.12 * math.sin(t * 3 + i) if f_ else 0)); o.rotation_euler = (R(16 * math.sin(t * 2 + i)) if f_ else 0, R(24 * math.sin(t * 1.6 + i * 2)) if f_ else 0, R(20 * math.sin(t + i)) if f_ else 0)
        if L and i in (1, 2): o.location = (0, 0, -60)
    anA(t); anA.v.location.z = max(0, zz - .8); anA.v.rotation_euler = (0, R(-10 * cl(zz) * (1 + .4 * math.sin(t * 2))), 0)
    for i, q in enumerate(sil): q.location = ((-3.6, 3.6)[i], -.8 - .4 * i, max(0, zz - .5)); q.rotation_euler = (R(30 * cl(zz - .3) * math.sin(t * 1.4 + i)), R(40 * cl(zz - .3)), t * .5 * cl(zz))
    [f_(t + i, out(k / .35) if h and k > 0 else 0, max(0, z)) for i, f_ in enumerate(cas)]
    for i, o in enumerate(cho):
        w = (-3.2, 1.6)[i % 2]; u = ((t * 1.7 + i * .618) % 1)
        if not (h and k > -.05): o.location = (0, 0, -60); continue
        o.location = (w + 1.2 * math.sin(i * 2.3) * (1 + .5 * u), 4.6 - 5.4 * u, 6.9 + 1.0 * math.cos(i * 1.7) - (6.6 - zz) * u * u); o.scale = (.75 + .4 * u,) * 3
    sA(t, RIO + .1, (0, 2.4, 2), 3.4, 1.0)
    for i, o in enumerate(pa_): u = (t * .5 + i / 22) % 1; o.location = (4.4 * math.sin(i * 2.1), 1.5 * math.cos(i * 1.3) - .5, zz + .1 + .1 * math.sin(t * 3 + i)) if h and zz > .2 else (0, 0, -60); o.rotation_euler = (R(90 + 8 * math.sin(t * 2 + i)), 0, i)
    for i, q in enumerate(gA):
        q.pon(t)
        if not L or i == 3: q.raiz.location = (0, 0, -60); continue
        q.raiz.location.x, q.raiz.location.y = ((0, -.9), (-1.75, .7), (1.75, .8))[i]; q.raiz.location.z = (0, 0, 0)[i]
    if L:
        for i, o in ((1, pA[1]), (2, pA[2])): q = gA[i]; o.location = (q.raiz.location.x, q.raiz.location.y - .1, 3.0 + 1.35 * su((t - ARR - .1 * i) / .3) + .05 * math.sin(t * 9 + i)); o.rotation_euler = (0, R(6 * math.sin(t * 8 + i)), 0)
DECORADOS["A"] = (A_, actA, ("#a8bcff", .32))

# ================= B. El escenario: enseñan el juego =================
B_ = vac((200, 0, 0)); fon(B_, None, "#140c34", .5, y=26, w=160); caja((40, 30, .3), (0, 4, -1.25), mat("#1c1440", .4), B_, 0); caja((11, 5.4, 2.2), (0, 5.2, -.1), mat("#2a1f5e", .3), B_, .08); caja((11.1, .1, .14), (0, 2.46, .96), mat("#ff5fa8", .3, 0, 5), B_, .03); pB = vac((0, 7.9, 6.2), B_); caja((10.4, .3, 6.8), (0, .2, 0), mat("#0c0a18", .3), pB, .1); plano(10, 6.4, (0, 0, 0), matimg("x_univ", .3, 1.35), pB); gB = [Pj(n, B_, (x, 5.0 + abs(x) * .1, 1.0), 0, .86) for n, x in zip(NOM, (-2.55, -.85, .85, 2.55))]; fiesta(gB, UNI, Z[2] + 1, .62, .45); pub = [Pj(("fan1", "fan2", "fan3", "fan4", "fan2", "fan1", "fan3")[k], B_, (x, y, -1.1), 180, .82) for k, (x, y) in enumerate(((-3.2, -.6), (-1.1, -.9), (1.1, -.6), (3.2, -.9), (-2.2, .9), (0, .8), (2.2, .9)))]; fiesta(pub, Z[1] + .3, Z[2] + 1, .58, .4); fo = [luz("SPOT", (x, 0, 11), 1500, c, .3, B_, (x * .4, 5, 2), 24) for x, c in ((-4, "#ff9ad0"), (0, "#fff0c8"), (4, "#7fd0ff"))]; cB = confeti(B_, (-5, 5), (-1, 5), 90, 10); plB = []
for k, (n, r) in enumerate((("x_p1", .7), ("x_p2", .5), ("x_p3", .6), ("x_p4", .42), ("x_p5", .55))): v = vac((0, 0, -60), B_); mundo(r, (0, 0, 0), matimg(n, .5, .5), v); plB.append(v)
for q in gB: q.poses[:0] = [(-9, "saluda", 0)]; q.emos[:0] = [(-9, "feliz", 0)]
def actB(t):
    [q.pon(t) for q in gB + pub]; cB(t, UNI + .1); [setattr(o, "rotation_euler", (R(12 * math.sin(t * 1.6 + i)), o.rotation_euler[1], o.rotation_euler[2])) for i, o in enumerate(())]
    for i, v in enumerate(plB): u = back((t - UNI - .07 * i) / .6); a = t * .8 + i * 1.257; v.location = (math.cos(a) * 3.3, 4.4 + math.sin(a) * 1.5, 5.6 + .7 * math.sin(i * 2)) if u > 0 else (0, 0, -60); v.scale = (max(.01, u),) * 3; v.rotation_euler = (R(20), 0, t)
DECORADOS["B"] = (B_, actB, ("#8a70e8", .3)); luz("AREA", (0, -7, 9), 420, "#c8b0ff", 6, B_, (0, 1, 1)); luz("AREA", (-7, 1, 6), 500, "#ffd0b0", 4, B_, (0, 5, 2.4))

# ================= C. La calle nevada: se van de vacaciones =================
C_ = vac((400, 0, 0)); fon(C_, "x_nieve", em=1.0, y=44, w=140, h=110, z=34); caja((90, 60, .4), (0, 16, -.2), mat("#e6eeff", .8), C_, 0); caja((14, 4, 13), (0, 7.4, 6.5), matimg("x_ladrillo", .9, 0, False, (3, 3)), C_, 0); caja((14.6, 4.6, .5), (0, 7.4, 13.1), mat("#eef4ff", .8), C_, .2); pu = puerta(C_, (0, 5.3, .1), 2.6, 4.8, "#2f6f5a", 0, "#ffe9c8", None); caja((2.5, .1, 4.7), (0, 5.45, 2.4), mat("#ffcf8a", .5, 0, 1.3), C_, 0); [ventana(C_, x, 5.36, 4.2, 2.6, 2.8, "noche", .2) for x in (-4.3, 4.3)]; [plano(2.5, 2.7, (x, 5.3, 4.2), mat("#ffd08a", .5, 0, 1.1), C_) for x in (-4.3, 4.3)]; [ventana(C_, x, 5.28, 4.2, 2.6, 2.8, "noche", .2) for x in ()]; ro = letrero(C_, "x_cerrado", 3.6, 1.44, "#ffffff"); ro.location = (0, 5.1, 6.6); ang = arbolnav(C_, (-3.4, 2.2, 0), .9, "#eef4ff"); [(cil(.1, 5.2, (x, 1.6, 2.6), mat("#23252f", .4, .5), C_), bola(.42, (x, 1.6, 5.4), mat("#ffe0a0", .3, 0, 5), C_), luz("POINT", (x, 1.2, 5.2), 260, "#ffcf90", .4, C_)) for x in (4.4,)]; [bola(.09, (-5.6 + .42 * k, 5.05, 7.7 - .5 * math.sin(k / 27 * math.pi * 3) ** 2), mat(COLC[k % 7], .2, 0, 4), C_) for k in range(28)]
cH = Pj("leo", C_, (0, 3.4, 0), 0, 1.0); cH.voz = "H"; cg = [Pj(n, C_, (x, y, 0), gi, .92) for n, x, y, gi in (("ana", -2.0, .8, 30), ("raj", 1.9, .9, -30), ("tom", 3.0, -.4, -50))]; bu = [caja((.95, .5, .28), (0, -.16, -.02), tela(c, .9, 14), q.cu, .12) for q, c in zip([cH] + cg, ("#e23b45", "#ffd23f", "#e23b45", "#4dba7a"))]; ni = lluvia(C_, lambda k: bola(rn.uniform(.03, .08), (0, 0, 0), mat("#ffffff", .8, 0, .6), C_), 130, (-6, 6), (-4.5, 4), (0, 12), 1.5)
for q in cg: q.poses = [(-9, "pie", 0), (ENE, "saluda", .2)]; q.emos = [(-9, "feliz", 0)]
cH.poses = [(-9, "saluda", 0), (ENE, "triunfo", .2)]; cH.emos = [(-9, "feliz", 0)]; cH.salta = [(ENE + .05, .5, .45)]; cH.sitio = [(-9, (0, 2.6, 0), 0), (Z[2] + .1, (0, .6, 0), .8)]; cH.anda = [(Z[2] + .1, Z[2] + .9, 3.4)]
def actC(t): [q.pon(t) for q in [cH] + cg]; ni(t); ang(t); pu(86 * (1 - su((t - Z[2] - .5) / .5)))
DECORADOS["C"] = (C_, actC, ("#8a98e8", .34)); luz("AREA", (-6, -8, 8), 520, "#ffd9b0", 5, C_, (0, 1, 2)); luz("AREA", (7, -6, 6), 320, "#8fa8ff", 5, C_, (0, 1, 2)); luz("AREA", (0, 4.6, 9), 260, "#ffcf90", 4, C_, (0, 0, 1))

# ================= D. El río, de noche =================
D_ = vac((600, 0, 0)); fon(D_, "x_tormenta", em=.95, y=60, w=170, h=130, z=38); caja((60, 40, 3.2), (0, 27, .2), mat("#3a5a52", .9), D_, .2); [caja((3.4, 3, h), (x, 11, 1.6 + h / 2), matimg("x_ladrillo", .9, 0, False, (1, 1.6)), D_, .05) for x, h in ((-8.4, 6), (-4.2, 5), (0, 5.6), (4.2, 7), (8.4, 5.2))]; [(caja((3.8, 3.4, .3), (x, 11, 1.75 + h), mat("#2b3050", .7), D_, .08), [plano(.8, 1.0, (x + a, 9.48, 3.4 + 1.8 * b), mat("#ffcf80", .4, 0, 2.0), D_) for a in (-.8, .8) for b in range(2)]) for x, h in ((-8.4, 6), (-4.2, 5), (0, 5.6), (4.2, 7), (8.4, 5.2))]; muro = [caja((2.0, 1.0, 1.6), (-10 + 2.05 * k, 7.6, 1.4), mat("#7a86a8", .8), D_, .12) for k in range(11)]; aD = agua(D_, 40, 26, MA, 60, 44, (0, -4)); llu = lluvia(D_, lambda k: caja((.02, .02, .7), (0, 0, 0), mat("#cfe0ff", .4, 0, .8), D_, 0, seg=1), 170, (-7, 7), (-9, 6), (0, 13), 15); tro = [bola(rn.uniform(.2, .46), (0, 0, -60), MAS, D_) for _ in range(46)]; ra = luz("AREA", (4, 20, 24), 0, "#dfe8ff", 9, D_, (0, 6, 2)); tr_ = [cil(.3, 3, (0, 0, 0), mat("#6b4530", .9), D_, (0, 90, 0)) for _ in range(3)]; bc_ = barca(D_, (0, 0, -60), .55); ry = pixel(D_, ["..rr", ".rr.", "rrrr", "..rr", ".rr.", ".r..", "r..."], {"r": "#fff6c8"}, .9, .2, 9, (0, 0, -60))
def actD(t):
    k = t - Z[3]; u = su(k / max(.4, DES - Z[3])); z = -.6 + 2.2 * u + 1.1 * su((t - DES) / .5); aD(t, z, .34, 3.4); llu(t); fl = max(math.exp(-max(0, t - q) * 7) * (t >= q) for q in (Z[3] + .25, Z[3] + .42, DES + .1)); ra.data.energy = 60 + 5200 * fl; BG[1].default_value = .3 + .9 * fl; ry.location = ((-3.4, 40, 13) if t < DES else (4.0, 40, 12)) if fl > .3 else (0, 0, -60)
    for i, o in enumerate(tro): q = (t * 1.5 + i * .618) % 1; o.location = (9 * math.sin(i * 2.37), 6.9 + 3.4 * q, z + .5 + 2.2 * q * (1 - q) * 2) if t > DES - .1 else (0, 0, -60)
    for i, o in enumerate(tr_): x = ((t * 3.2 + i * 5.3) % 22) - 11; o.location = (x, (.5, 3.2, -2.4)[i], z + aD.z(x, 0, t, .34, 3.4) + .1); o.rotation_euler = (0, R(90 + 9 * math.sin(t * 3 + i)), R(16 * math.sin(t + i)))
DECORADOS["D"] = (D_, actD, ("#7f90d0", .3)); luz("AREA", (-7, -8, 12), 900, "#a8bcff", 7, D_, (0, 3, 1)); luz("AREA", (8, 2, 9), 500, "#8fa0ff", 6, D_, (0, 3, 1)); [luz("POINT", (x, 8.6, 3.4), 120, "#ffb860", .5, D_) for x in (-4.2, 0, 4.2)]

# ================= U. Todo bajo el agua =================
U_ = vac((800, 0, 0)); cuarto(U_, 14, 10, 17, mat("#1f5f7a", .8), mat("#2f86a0", .85), zoc="#5fb8cc"); ventana(U_, -3.2, 4.8, 6.4, 3.2, 3.6, "x_tormenta", .5, "#8fd4e0"); obj = []
def fl(o, *q): obj.append((o,) + q)
fl(mesa(U_, (0, 0, 0), 3.0, 1.4), -1.6, 1.8, 3.4, 1); fl(silla(U_, (0, 0, 0), 0, "#e8604a"), 2.4, .8, 4.6, 2); fl(silla(U_, (0, 0, 0), 0, "#ffd23f"), -3.2, .4, 5.8, 3); [fl(pc(U_, 1.0), x, y, z, s) for x, y, z, s in ((-.9, -.4, 2.9, 4), (1.7, -.9, 3.0, 5), (.6, 1.4, 5.9, 6))]; vpl = vac((0, 0, 0), U_); planta(vpl, (0, 0, 0), 1.1); fl(vpl, 3.4, 2.4, 2.0, 7); tz = vac((0, 0, 0), U_); cil(.3, .5, (0, 0, 0), mat("#ff7a3c", .3), tz); fl(tz, -2.2, -1.2, 4.2, 8); [fl(caja((.6, .02, .8), (0, 0, 0), mat("#ffffff", .7, 0, .15), U_, .004, seg=1), 3.8 * math.sin(k * 2.1), 1.5 * math.cos(k * 1.7), 1.6 + (k * .83) % 5.4, 9 + k) for k in range(16)]
def pez(col): v = vac((0, 0, -60), U_); bola(.42, (0, 0, 0), mat(col, .3), v, (1.35, .5, .9)); co = vac((.5, 0, 0), v); caja((.5, .08, .62), (.2, 0, 0), mat("#ffffff", .3), co, .04, (0, 45, 0)); [(bola(.13, (-.3, y * .17, .12), mat("#ffffff", .1), v), bola(.07, (-.36, y * .22, .12), mat("#0c0a0c", .1), v)) for y in (-1, 1)]; return v, co
pz = [pez(c) for c in ("#ff8a2f", "#ffd23f", "#ff5f8a")]; bub = [bola(rn.uniform(.05, .17), (0, 0, -60), mat("#e8fbff", .05, 0, .8), U_) for _ in range(60)]; ray_ = [caja((.7, .1, 15), (x, 3.6, 8), mat("#9fe8f4", .9, 0, .35), U_, 0, (0, 14, 0)) for x in ()]; luz("AREA", (0, -1, 15), 1500, "#9ff0ff", 7, U_, (0, 0, 0)); luz("AREA", (-5, -7, 6), 500, "#bff4ff", 5, U_, (0, 0, 3)); luz("AREA", (6, -5, 4), 260, "#4fa8ff", 5, U_, (0, 0, 3))
def actU(t):
    for i, (o, x, y, z, s) in enumerate(obj): o.location = (x + .35 * math.sin(t * .8 + s), y + .2 * math.cos(t * .7 + s), z + .3 * math.sin(t * 1.1 + s * 2)); o.rotation_euler = (R(22 * math.sin(t * .7 + s)), R(26 * math.sin(t * .6 + s * 2)), s + t * .25)
    for i in (3, 4): obj[i][0].rotation_euler = (R(-8), R(16 * math.sin(t * .9 + i)), R(12 * math.sin(t * .7 + i)))
    for i, (v, c) in enumerate(pz): x = 4.8 - ((t - Z[5]) * (2.0 + .3 * i) + i * 1.6) % 10; v.location = (x, -1.6 + .7 * i, (4.3, 3.6, 5.3)[i] + .2 * math.sin(t * 3 + i)); c.rotation_euler = (0, 0, R(34 * math.sin(t * 14 + i)))
    for i, o in enumerate(bub): u = (t * .35 + i * .618) % 1; o.location = (4.6 * math.sin(i * 2.4) + .15 * math.sin(t * 4 + i), 2.6 * math.cos(i * 1.7), 9 * u)
DECORADOS["U"] = (U_, actU, ("#5fd0e8", .5))

# ================= G. El del seguro =================
G_ = hab(1000, "#c9b48a", "suelo_claro", 12, 9, 17, "#8a6a3a", luces=dict(e=(480, 340, 280), c=("#fff0d0", "#b8d0ff", "#ffe0a0"))); mesa(G_, (0, .2, 0), 4.4, 1.6, 1.76, "#6a4a2a"); [caja((1.1, .8, 1.7 + .2 * k), (-4.6 + 1.2 * k, 3.7, 1.0), mat("#7a86a8", .4, .3), G_, .05) for k in range(3)]; gJ = Pj("seg", G_, (0, 1.6, .12), 0, 1.0); gJ.voz = "J"; gq = [Pj(n, G_, (x, -1.7, 0), gi, .86) for n, x, gi in (("ana", -1.6, 158), ("leo", 1.6, -158))]; sno = letrero(G_, "x_no", 3.6, 2.0, "#d62836"); ch = agua(G_, 12, 9, MA, 40, 30); goG = [bola(.07, (0, 0, -60), MAS, G_) for _ in range(18)]; pap = caja((1.1, .02, .8), (.9, .1, 1.86), mat("#ffffff", .6), G_, .004); bot = vac((0, -.25, 0), gJ.mano["d"], (-40, 0, 0)); cil(.05, .7, (0, 0, .1), mat("#2f4a8a", .3), bot); pat = vac((0, 0, 0), G_); bola(.5, (0, 0, .3), mat("#ffd23f", .3), pat, (1, 1.3, .8)); bola(.32, (0, -.5, .85), mat("#ffd23f", .3), pat); cil(.13, .26, (0, -.86, .8), mat("#ff8a2f", .3), pat, (90, 0, 0), r2=.04); [bola(.06, (x, -.74, .96), mat("#0c0a0c", .1), pat) for x in (-.14, .14)]
gJ.poses = [(-9, "sent_explica", 0), (NOC, "sent_ofrece", .2)]; gJ.emos = [(-9, "nervio", 0)]; gJ.mira = [(-9, (.6, -.4), 0), (NOC, (0, .1), .2)]
for q in gq: q.poses = [(-9, "cruza", 0), (NOC + .2, "manos_arriba", .2)]; q.emos = [(-9, "pena", 0), (NOC + .2, "enfado", .1)]
def actG(t):
    [q.pon(t) for q in [gJ] + gq]; ch(t, .42, .05, 2.4); pop(sno, t, NOC, 1e9, (0, 1.2, 6.2), .95, -4, True); pat.location = (-3.6 + .8 * (t - Z[6]), -2.2, .5 + .05 * math.sin(t * 4)); pat.rotation_euler = (0, R(6 * math.sin(t * 3)), R(60))
    for i, o in enumerate(goG): u = (t * 1.6 + i / 18) % 1; q = gq[i % 2].raiz.location; o.location = (q.x + .6 * math.sin(i * 2.3), q.y + .3 * math.cos(i * 1.9), 2.3 - 1.9 * u * u)
DECORADOS["G"] = (G_, actG, ("#ffe8c0", .36))

# ================= V. La barca-oficina: ni hablar =================
V_ = vac((1200, 0, 0)); fon(V_, "dia", em=1.0, y=56, w=140, h=120, z=30); aV = agua(V_, 60, 60, MA, 60, 60, (0, 14)); [caja((4.4, 4, h), (x, y, h / 2 - .6), matimg("x_ladrillo", .9, 0, False, (1, 1.6)), V_, .05) for x, y, h in ((-7, 12, 8), (7.4, 11, 9), (-8.4, 20, 10), (8.8, 20, 8), (0, 28, 9))]; [plano(1, 1.3, (x + a, y - 2.03, z), mat("#bfe6ff", .1, .1, .5), V_) for x, y in ((-7, 12), (7.4, 11)) for a in (-1.1, 1.1) for z in (2.6, 5.2)]; bV = barca(V_, (0, 0, 0), 1.18); gV = [Pj(n, bV, (x, y, .1), 0, .72) for n, x, y in (("ana", -.62, -.55, ), ("leo", .62, -.55), ("raj", -.62, 1.15), ("tom", .62, 1.15))]; lap = []
for q in gV: v = vac((0, -.95, .35), q.tr); caja((.95, .62, .05), (0, 0, 0), mat("#c9ccd6", .3, .5), v, .02); caja((.95, .05, .62), (0, -.36, .3), mat("#c9ccd6", .3, .5), v, .02, (16, 0, 0)); lap.append(v); q.poses = [(-9, "sentado", 0), (NIH, "sent_arriba", .16), (NIH + .7, "sentado", .3)]; q.emos = [(-9, "serio", 0), (NIH, "feliz", .1)]
mic = []
for k, (x, c) in enumerate(((-2.7, "#ff5f5f"), (-2.2, "#ffd23f"), (2.2, "#4fd0ff"), (2.7, "#ff7ab0"), (-1.7, "#ffffff"), (1.75, "#4dba7a"))): v = vac((x, -3.4, 0), V_); cil(.07, 1.9, (0, 0, 0), mat("#2b2d3a", .4), v, (0, 90 if x < 0 else -90, 0)); s_ = 1 if x < 0 else -1; bola(.26, (s_ * 1.0, 0, 0), mat("#3a3f4e", .8), v); cil(.2, .3, (s_ * .7, 0, 0), mat(c, .4), v, (0, 90, 0)); mic.append((v, s_, k))
sR = letrero(V_, "x_retraso", 3.5, 1.4, "#1c1c30"); sN = letrero(V_, "x_nihablar", 3.8, 1.6, "#1c1c30"); sV = salpicon(V_, 26, .12)
def actV(t):
    [q.pon(t) for q in gV]; aV(t, 0, .16, 2.4); bV.location = (0, 1.4, .1 + .1 * math.sin(t * 2.4)); bV.rotation_euler = (R(3.5 * math.sin(t * 2)), R(4 * math.sin(t * 1.6)), R(5 * math.sin(t * .9)))
    for v, s_, k in mic: u = back((t - Z[7] - .08 * k) / .4); w = su((t - NIH) / .3); v.location = (s_ * -(4.6 - 2.3 * u + 2.6 * w), -2.0 - .3 * (k % 3), 2.2 + .5 * (k % 3) + .06 * math.sin(t * 5 + k)); v.rotation_euler = (0, R(-12 * s_), 0)
    pop(sR, t, Z[7] + .25, NIH - .05, (0, .2, 6.3), .95, 4, False); pop(sN, t, NIH, Z[8], (0, .2, 6.3), .95, -4, True); sV(t, NIH + .1, (0, -1.6, .2), 2.6)
DECORADOS["V"] = (V_, actV, ("#d8ecff", .46)); luz("AREA", (-7, -8, 10), 1300, "#fff0d2", 6, V_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#bcd8ff", 5, V_, (0, 1, 2)); luz("AREA", (0, 14, 12), 1000, "#fff4e0", 6, V_, (0, 1, 2))

# ================= R. El taller: llueven palos y lo arreglan =================
R_ = vac((1400, 0, 0)); fon(R_, None, "#5a3a7a", .45, y=24, w=160); caja((40, 30, .3), (0, 4, -.15), mat("#4a3068", .5), R_, 0); [caja((.4, .4, 14), (x, 7, 7), mat("#ffd23f", .4), R_, .05) for x in (-5.8, 5.8)]; caja((12, .4, .4), (0, 7, 9.6), mat("#ffd23f", .4), R_, .05); nv = vac((0, 3.0, 2.7), R_); nn, nf = nave(nv, "#e9e9ef", "#ff7a3c"); nn.scale = (1.5,) * 3; pal = [(cil(.09, 1.6, (0, 0, -60), mat("#a5744a", .8), R_), rn.uniform(-4, 4), rn.uniform(-1.5, 5), rn.random()) for _ in range(44)]; gR = [Pj(n, R_, (x, y, 0), g, .86) for n, x, y, g in (("ana", -1.9, -.3, 40), ("leo", 1.9, -.3, -40), ("raj", -3.3, 2.0, 80), ("tom", 3.3, 2.0, -80))]; par_ = vac((0, 0, 0), R_); [caja((1.55, .1, 1.7), (math.sin(R(a)) * .9, 0, 0), mat(c, .5), par_, .03, (0, 0, 0)) for a, c in ()]; umb = []
for q, c in zip(gR, ("#e23b45", "#3fa7ff", "#ffd23f", "#4dba7a")): v = vac((0, 0, 0), q.raiz); cil(1.35, .75, (0, 0, 4.75), mat(c, .5), v, r2=.05, v=8, bev=.03); cil(.04, 2.3, (0, 0, 3.7), mat("#2b2d3a", .4), v); umb.append(v)
her = [];
for q in gR: v = vac((0, -.2, 0), q.mano["d"], (-70, 0, 0)); cil(.06, .9, (0, 0, .2), mat("#8a5a34", .6), v); caja((.5, .26, .26), (0, 0, .7), mat("#c9ccd6", .3, .7), v, .05); her.append(v)
chi = [bola(.05, (0, 0, -60), mat("#ffe27a", .3, 0, 8), R_) for _ in range(40)]; sG = letrero(R_, "x_gratis", 2.8, 1.25, "#ffffff"); par = [caja((.7, .06, .7), p_, mat(c, .5), nn, .03, r_) for p_, c, r_ in (((.2, -.8, .5), "#ffd23f", (30, 0, 10)), ((-.35, .5, .4), "#4fd0ff", (12, 8, -14)))]
for i, q in enumerate(gR): q.poses = [(-9, "mano_i", 0), (ARL, "golpe_arriba", .2)] + [(ARL + .2 + .32 * k + .06 * i, ("golpe", "golpe_arriba")[k % 2], .14) for k in range(9)]; q.emos = [(-9, "nervio", 0), (ARL, "serio", 0)]
def actR(t):
    [q.pon(t) for q in gR]; f = t >= ARL
    for o, x, y, q in pal: u = (t * 1.6 + q) % 1; o.location = (x, y, 11 - 11.4 * u) if PAL - .15 < t < ARL + .1 else ((x * 1.1, y - 1.2, .1) if f and q > .5 else (0, 0, -60)); o.rotation_euler = (t * 7 + q * 9, q * 5 + t * 3, q * 6) if t < ARL + .1 else (R(90), 0, q * 6)
    [setattr(v, "location", (0, 0, 0 if not f else -60)) for v in umb]; [setattr(v, "location", (0, -.2, 0 if f else -60)) for v in her]; nv.location.z = 2.7 + .08 * math.sin(t * 2) + (1.5 * su((t - ARL) / .8) if f else 0); nv.rotation_euler = (0, R(12 * (1 - su((t - ARL) / 1.0))), R(18 * math.sin(t * .8))); [setattr(q, "scale", (1, 1, 1) if f and t > ARL + .4 + .4 * i else (.01,) * 3) for i, q in enumerate(par)]
    for i, o in enumerate(chi): u = (t * 2.4 + i * .37) % 1; s_ = -1 if i % 2 else 1; o.location = (s_ * (1.2 + .8 * u * math.sin(i)), 1.6 - .8 * u, 2.6 + 1.4 * u - 2.2 * u * u) if f else (0, 0, -60)
    pop(sG, t, kw(8, "gratis", -.15), 1e9, (0, 1.0, 6.4), 1.0, -4, True); [setattr(o, "scale", (1, 1.6 + math.sin(t * 30 + i), 1)) for i, o in enumerate(nf)]
DECORADOS["R"] = (R_, actR, ("#b898ff", .36)); luz("AREA", (-6, -7, 9), 900, "#ffe0b8", 5, R_, (0, 1, 2)); luz("AREA", (7, -6, 6), 520, "#8fb0ff", 5, R_, (0, 1, 2)); luz("AREA", (0, 8, 10), 900, "#ff9ad0", 6, R_, (0, 1, 2))

# ================= P. Trillones de planetas =================
P_ = vac((1600, 0, 0)); fon(P_, "x_cosmos", em=1.1, y=60, w=150, h=120, z=16); tie = vac((0, 2, -6.6), P_); mundo(7, (0, 0, 0), matimg("x_p2", .8, .06), tie); TIPO["ast"] = dict(ropa="#eef1f6", ropa2="#ff7a3c", pant="#d8dce6", pelo="#2b1c12", piel="#f2c79b", zap="#ff7a3c", corte="revuelto"); pH = Pj("ast", P_, (0, 1.4, .36), 0, .95); casco(pH, "#eef1f6"); pls = []
for k in range(26): r = rn.uniform(.6, 2.1); a = k * 2.4; d_ = 7 + 1.3 * k; v = vac((0, 0, -60), P_); mundo(r, (0, 0, 0), matimg("x_p%d" % (1 + k % 5), .6, .3), v); k % 4 == 0 and caja((r * 3.6, r * 3.6, .05), (0, 0, 0), mat("#ffe2a8", .5, 0, .5), v, 0) and None; pls.append((v, math.cos(a) * (1.5 + d_ * .30), 9 + d_ * .7, 5.6 + math.sin(a) * (1.5 + d_ * .22), k))
for v, *_ in pls:
    for o in list(v.children):
        if o.type == "MESH" and o.dimensions.z < .2 and len(o.data.vertices) < 60: bpy.data.objects.remove(o)
[(cil(.06, 1.1, (x, y, z), mat("#ff5fa8", .5), P_), bola(.32, (x, y, z + .6), mat("#ffb0d8", .4, 0, .4), P_)) for x, y, z in ((-2.6, 2.0, .1), (2.5, 1.6, .15), (3.1, 2.8, -.2), (-1.9, 3.0, .3))]; nP = vac((0, 0, -60), P_); n2, nf2 = nave(nP); n2.scale = (.8,) * 3
pH.poses = [(-9, "saluda", 0), (PLA, "triunfo", .2)]; pH.emos = [(-9, "feliz", 0)]; pH.salta = [(PLA + .1 + .7 * k, .8, .6) for k in range(4)]; pH.giros = [(-9, 0, 0)]
def actP(t):
    pH.pon(t); k = t - Z[9]
    for v, x, y, z, i in pls: u = back((k - .05 * i) / .5); v.location = (x, y, z + .15 * math.sin(t * 1.3 + i)) if u > 0 else (0, 0, -60); v.scale = (max(.01, u),) * 3; v.rotation_euler = (R(18), R(10), t * .6 + i)
    nP.location = (-7 + 4.5 * k, 8, 8.4 - .6 * k); nP.rotation_euler = (0, R(-16), R(80)); tie.rotation_euler = (0, 0, t * .05)
DECORADOS["P"] = (P_, actP, ("#ffb0d0", .42)); luz("AREA", (-6, -7, 8), 950, "#ffe0c0", 5, P_, (0, 1, 2)); luz("AREA", (6, -5, 4), 520, "#b090ff", 5, P_, (0, 1, 2)); luz("AREA", (0, 9, 9), 900, "#ff9ad0", 6, P_, (0, 1, 2))

# ================= F. Cierre: con flotador, por si acaso =================
F_ = oficina(1800); aF = agua(F_, 13, 10, MA, 40, 30); jF = juego(F_, 3.0); cF = confeti(F_, n=110); an2 = arbolnav(F_, (4.6, 3.4, 0), .95); f1 = Pj("leo", F_, (-1.95, -.2, 0), 12, .92); f2 = Pj("ana", F_, (1.95, -.2, 0), -12, .9); cu = vac((0, 0, -60), F_); cil(.62, .95, (0, 0, 0), mat("#3fa7ff", .35), cu, r2=.8, v=28); wF = [bola(rn.uniform(.12, .3), (0, 0, -60), MA if k % 3 else MAS, F_) for k in range(46)]; sF = salpicon(F_, 26, .11)
def flot(q, c):
    for k in range(12): a = k * math.pi / 6; bola(.34, (math.cos(a) * .95, math.sin(a) * .85, 1.25), mat(c if k % 2 else "#ffffff", .25), q.raiz)
flot(f1, "#ff5f5f"); flot(f2, "#ffd23f"); fiesta([f1, f2], Z[10] + .4, MOJ - .1, .8, .35); f1.emos += [(MOJ + .35, "susto", .1), (MOJ + 1.1, "feliz", .2)]; f1.poses += [(MOJ + .3, "manos_arriba", .15), (MOJ + 1.1, "triunfo", .2)]; f2.emos += [(MOJ + .4, "pillo", .1)]; f2.poses += [(MOJ + .4, "senala", .2)]
def actF(t):
    f1.pon(t); f2.pon(t); an2(t); aF(t, .3, .05, 2.4); jF(t, Z[10] + .3, 1e9, (0, .4, .45), 1.0); cF(t, Z[10] + .45); s = t - MOJ; cu.location = (-1.95, -.2, 6.4 + .05 * math.sin(t * 3)) if t > Z[10] + .2 else (0, 0, -60); cu.rotation_euler = (0, R(150 * back(s / .35)) if s > 0 else R(5 * math.sin(t * 3)), 0)
    for i, o in enumerate(wF): u = (s - .22 - i * .012) / .42; o.location = (-1.95 + .5 * math.sin(i * 2.3), -.3 + .4 * math.cos(i * 1.7), 6.0 - 5.4 * u * u) if 0 < u < 1 else (0, 0, -60)
    sF(t, MOJ + .42, (-1.95, -.5, 3.3), 1.6)
DECORADOS["F"] = (F_, actF, ("#ffe0c8", .34)); luz("AREA", (-5, -8, 7), 700, "#ffe6c8", 5, F_, (0, 0, 2))

PLANOS = [
 (0, LLE - .1, "A", cam((1.6, -8.8, 4.6), (.9, -7.8, 4.7), (1.2, 1.6, 3.7), (1.1, 1.6, 3.8), 28, 29, 4)),
 (LLE - .1, Z[1], "A", cam((-3.0, -5.4, 4.9), (-2.0, -4.6, 5.0), (1.9, 1.0, 3.7), (2.3, 1.0, 4.0), 27, 29, 3)),
 (Z[1], UNI, "B", cam((-1.4, -7.6, 4.0), (-.5, -6.4, 4.2), (0, 5, 4.0), (0, 5, 4.2), 28, 30, 5)),
 (UNI, Z[2], "B", cam((1.0, -4.4, 4.6), (.3, -5.4, 4.8), (0, 5.4, 4.6), (0, 5.4, 4.9), 29, 28, 5)),
 (Z[2], Z[3], "C", cam((1.0, -7.6, 3.4), (.4, -6.4, 3.4), (0, 2, 3.6), (0, 1.2, 3.4), 30, 32, 3)),
 (Z[3], DES, "D", cam((-3.0, -9.0, 5.8), (-1.6, -8.4, 5.4), (0, 8, 4.4), (0, 8, 4.2), 27, 28, 6)),
 (DES, Z[4], "D", cam((1.6, -4.4, 5.2), (1.0, -4.0, 5.0), (.4, 9, 3.6), (.3, 9, 3.9), 27, 28, 6)),
 (Z[4], Z[5], "A", cam((-.6, -7.8, 4.7), (0, -6.9, 4.6), (0, .4, 3.5), (0, .4, 3.7), 30, 31, 3)),
 (Z[5], MUE, "U", cam((-.8, -7.6, 4.4), (-.2, -6.8, 4.2), (0, 0, 4.0), (0, 0, 4.0), 30, 31, 4)),
 (MUE, Z[6], "U", cam((1.0, -6.2, 5.0), (.6, -5.0, 3.6), (.3, 0, 4.0), (.3, 0, 3.7), 29, 31, 3)),
 (Z[6], Z[7], "G", cam((.5, -7.4, 4.2), (.1, -6.4, 4.0), (0, .8, 3.7), (0, .8, 3.8), 30, 31, 3.4)),
 (Z[7], NIH, "V", cam((2.4, -7.4, 4.4), (1.4, -7.0, 4.2), (0, .6, 2.9), (0, .6, 3.1), 29, 30, 4)),
 (NIH, Z[8], "V", cam((-.6, -6.4, 3.8), (-.1, -7.4, 4.2), (0, .6, 3.2), (0, .6, 3.4), 30, 29, 4)),
 (Z[8], ARL, "R", cam((-1.0, -8.0, 4.0), (-.3, -7.4, 3.8), (0, 1.6, 3.6), (0, 1.6, 3.6), 28, 29, 4)),
 (ARL, Z[9], "R", cam((2.4, -6.8, 3.4), (1.4, -6.4, 3.4), (0, 1.6, 3.5), (0, 1.6, 3.7), 29, 29, 4)),
 (Z[9], Z[10], "P", cam((-.6, -7.0, 3.6), (0, -8.4, 4.0), (0, 2, 3.6), (0, 2, 4.4), 30, 27, 6)),
 (Z[10], FIN + 9, "F", cam((.4, -7.6, 3.3), (0, -7.0, 3.2), (0, 0, 3.0), (0, 0, 2.95), 31, 32, 3.4)),
]
