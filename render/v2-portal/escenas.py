# Portal: un trabajo de clase acaba en contrato. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["alu"] = dict(ropa="#ff8a3c", ropa2="#d96b26", pant="#2b3350", pelo="#3b2416", piel="#f2c79b", zap="#ffffff", capucha=1, corte="revuelto")
TIPO["al2"] = dict(ropa="#7a5cf0", ropa2="#5f44c8", pant="#26304f", pelo="#c9562f", piel="#f4cfa8", zap="#ffffff", corte="melena")
TIPO["al3"] = dict(ropa="#2fae7a", ropa2="#238a60", pant="#3a3f4e", pelo="#1b1b22", piel="#a86a44", zap="#ffd23f", corte="afro", gafas2=1)
TIPO["al4"] = dict(ropa="#e8c33c", ropa2="#c4a02a", pant="#5b3a28", pelo="#e0a83f", piel="#f4cfa8", zap="#e9e9ee", corte="lado")
TIPO["al5"] = dict(ropa="#3f86e0", ropa2="#2f68b4", pant="#2b3350", pelo="#2b1c12", piel="#e8b48a", zap="#ffffff", corte="corto", gorra="#e23b45")
TIPO["al6"] = dict(ropa="#f25c8a", ropa2="#cf3f6c", pant="#26304f", pelo="#7a3b1e", piel="#f2c79b", zap="#ffffff", corte="melena")
TIPO["al7"] = dict(ropa="#5a6484", ropa2="#454e6a", pant="#22263a", pelo="#8a5a33", piel="#f4cfa8", zap="#ff7a3c", corte="revuelto", barba="#8a5a33", capucha=1)
TIPO["boss"] = dict(ropa="#2f4f7f", ropa2="#243f66", pant="#3a3f4e", pelo="#c9ccd6", piel="#f0bd96", zap="#2a1d18", barba="#c9ccd6", corte="lado", gafas2=1, ancho=1.42)
SIETE = ["alu", "al2", "al3", "al4", "al5", "al6", "al7"]
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15 = (CORTE(i) for i in range(1, 16))
VE, RO = "#2fe88a", "#ff3fb0"
def agujero(p, pos, col, rot=0, w=1.5, h=2.3):   # agujero ovalado en la pared, con borde de luz
    v = vac(pos, p, (0, 0, rot)); bola(1, (0, 0, 0), mat(col, .2, 0, 3.2), v, (w, .10, h)); bola(1, (0, -.05, 0), mat("#0c0a1e", .9), v, (w * .84, .10, h * .88)); bola(1, (0, -.11, 0), mat(col, .3, 0, .5), v, (w * .62, .07, h * .66)); bola(1, (0, -.15, 0), mat("#120e2c", .9), v, (w * .46, .06, h * .5)); luz("POINT", (0, -1.2, 0), 130, col, .5, v); ch = [bola(.07, (0, 0, 0), mat(col, .3, 0, 6), v) for _ in range(12)]
    def f(t, u=1): v.scale = (max(.001, u),) * 3; [setattr(b, "location", (math.cos(t * 3 + k * .524) * w * 1.12, -.12, math.sin(t * 3 + k * .524) * h * 1.08)) for k, b in enumerate(ch)]
    f.v = v; return f

# ================= A. La sala de los agujeros =================
A = vac((0, 0, 0)); plano(24, 16, (0, 0, 0), matimg("x_losa2", .35, 0, False, (3, 2)), A, (0, 0, 0)); plano(24, 18, (0, 5, 9), matimg("x_losa", .5, 0, False, (3, 2.25)), A); [plano(16, 18, (x, 0, 9), matimg("x_losa", .5, 0, False, (2, 2.25)), A, (90, 0, -90 * (1 if x > 0 else -1))) for x in (-8, 8)]; [caja((24, .1, .3), (0, 4.94, z), mat("#ffd23f", .4, 0, 1.4), A, .03) for z in (.2, 9.6)]; p1 = agujero(A, (-1.85, 4.85, 2.45), VE, 0, 1.35); p2 = agujero(A, (1.85, 4.85, 2.45), RO, 0, 1.35); p3 = agujero(A, (0, 4.85, 8.6), RO, 0, 1.9, 1.5); tres(A, (0, 1.5, 2.4), (760, 520, 420), ("#ffe6c8", "#8fb0ff", "#b07aff"), 1.2)
aH = Pj("alu", A, (-2.5, 0, 0), 0); aS = [Pj(k, A, (x, y, 0), g, .92) for k, x, y, g in (("al2", -3.1, .6, 14), ("al3", 3.1, .7, -14), ("al4", -1.9, 2.4, 6), ("al6", 1.9, 2.4, -6))]; aB = Pj("boss", A, (0, 1.2, 0), 0, 1.05); aH.voz = "H"; co = letrero(A, "x_contr", 3.7, 1.36, "#ffffff"); nt = letrero(A, "x_nota", 1.9, 1.9, "#c9ced9"); aj = juego(A, 3.6); ac = confeti(A, (-4.6, 4.6), (-5, 2), 100, 11); CON = kw(0, "contratados", -.2); ENT = kw(2, "entras", -.05); SAL = kw(2, "sales", -.2); LT = T15 + .25; ph = humo(A, 12, "#b8ffd8", .2, 1.2); ph2 = humo(A, 12, "#ffb0e0", .2, 1.2); fiesta(aS, 0, T1, .7); fiesta(aS, T15, FIN + 3, .75)
def actA(t):
    aH.voz = "H" if t >= T14 else None; b = t < T1; c = T2 <= t < T3; d = t >= T14
    if b: aH.poses = [(-9, "ofrece", 0), (CON, "triunfo", .15)]; aH.emos = [(-9, "nervio", 0), (CON, "feliz", .1)]; aH.sitio = [(-9, (0, -.6, 0), 0)]; aH.giros = [(-9, 0, 0)]; aH.anda = []; aH.salta = [(CON + k * .6, .6, .4) for k in range(4)]; aH.mira = [(-9, (.0, .1), 0)]
    elif c:
        aH.poses = [(-9, "explica", 0), (ENT, "pie", .1), (SAL + .3, "triunfo", .2)]; aH.emos = [(-9, "pillo", 0), (SAL, "feliz", .1)]; aH.giros = [(-9, 10, 0), (ENT - .1, 180, .25), (ENT + .75, 0, 0)]; aH.sitio = [(-9, (-1.7, .6, 0), 0), (ENT, (-1.85, 5.4, .3), .7), (ENT + .72, (1.85, 5.4, .3), 0), (SAL, (1.6, .0, 0), .6)]; aH.anda = [(ENT, ENT + .7, 5), (SAL, SAL + .6, 5)]; aH.salta = [(SAL + .8, .5, .4)]; aH.mira = [(-9, (.2, .1), 0)]
    elif d: aH.poses = [(-9, "explica", 0), (T15, "triunfo", 0)]; aH.emos = [(-9, "nervio", 0), (T15, "feliz", 0)]; aH.sitio = [(-9, (0, .2, 0), 0), (T15, (-2.0, .1, -60), 0)]; aH.giros = [(-9, 0, 0)]; aH.anda = []; aH.salta = []; aH.mira = [(-9, (.6, .3), 0), (T14 + 1.2, (0, 0), .2)]
    aH.pon(t); [q.pon(t) for q in aS]; aB.pon(t); aB.raiz.location.z = -60
    if not (b or t >= T15): [setattr(q.raiz.location, "z", -60) for q in aS]
    if c and ENT + .66 < t < SAL: aH.raiz.location.z = -60
    f = t >= T15; ap = back((t - T2 - .2) / .4) if c else 1; p1(t, ap); p2(t, back((t - T2 - .7) / .4) if c else 1); p3(t, 1 if f or b else 0); ph(t, ENT + .6 if c else -9, (-1.85, 4.4, 2.0), 1.4, .5); ph2(t, SAL if c else -9, (1.85, 4.0, 2.0), 1.4, .5); pop(co, t, CON, T1, (0, .4, 6.2), 1.05, -5, True); pop(nt, t, T14 + .55, T15, (1.45, 1.6, 5.2), .72, 8)
    if f:   # la caja cae del agujero de arriba
        aj(t, LT, 1e9, (0, -1.6, .1), 1.05); u = cl((t - LT) / .55); aj.v.location.z = .1 + 7.0 * (1 - u * u) + (.5 * abs(math.sin((t - LT - .55) * 6)) * math.exp(-(t - LT - .55) * 3.5) if u >= 1 else 0); aj.v.location.y = 3.6 - 5.2 * u; aj.v.scale = (1.05,) * 3
    else: aj(t, 1, 0, (0, 0, 0))
    ac(t, CON if b else LT, T1 if b else 1e9)
DECORADOS["A"] = (A, actA, ("#c0ccff", .42))

# ================= C. La clase: siete estudiantes =================
C_ = hab(200, "#e0a35a", "suelo_claro", 15, 12, 17, "#7a4a2a"); caja((8.4, .2, 3.8), (0, 5.8, 5.6), mat("#8a5534", .5), C_, .06); plano(8.0, 3.4, (0, 5.68, 5.6), mat("#23594a", .8), C_); plano(4.4, 1.54, (0, 5.66, 6.3), matimg("x_proy", .8), C_); [ventana(C_, x, 5.9, 5.4, 2.0, 3.2, "dia", 1.0) for x in (-5.9, 5.9)]; cs = []
for i, (k, x, y) in enumerate(zip(SIETE, (0, -2.4, 2.4, -1.35, 1.35, -3.5, 3.5), (-1.2, -.6, -.6, 1.7, 1.7, 1.9, 1.9))): q = Pj(k, C_, (x, y, 0 if i < 3 else .35), -x * 5, .96 if i < 3 else 1.0); q.poses = [(-9, ("teclea", "explica", "cruza", "manos_arriba", "triunfo", "pie", "movil")[i], 0), (T1 + 2.4 + i * .13, ("triunfo", "manos_arriba")[i % 2], .25)]; q.emos = [(-9, "feliz", 0)]; q.mira = [(-9, (-x * .2, -.1), 0), (T1 + 2.4, (0, .1), .2)]; q.salta = [(T1 + 2.4 + i * .13 + k2 * .75, .45, .4) for k2 in range(5)]; cs.append(q)
caja((7.6, 1.6, .7), (0, 2.0, .0), mat("#8a5534", .6), C_, .08); port = vac((0, -2.1, 0), C_); mesa(port, (0, 0, 0), 2.6, 1.1, 1.3); caja((1.4, .9, .08), (0, 0, 1.44), mat("#2b2d3a", .3), port, .03); sc2 = vac((0, -.45, 1.46), port, (-16, 0, 0)); caja((1.4, .08, 1.0), (0, 0, .5), mat("#2b2d3a", .3), sc2, .04); c05 = letrero(C_, "x_2005", 1.8, 1.8)
def actC(t): [q.pon(t) for q in cs]; pop(c05, t, T1 + .05, T1 + 1.6, (0, -.8, 5.6), 1.0, 5)
DECORADOS["C"] = (C_, actC, ("#ffe0b0", .4))

# ================= F. La feria de empleo =================
F_ = vac((400, 0, 0)); caja((50, 50, .3), (0, 10, -.15), mat("#b0483f", .85), F_, 0); fon(F_, col="#5a6fb8", em=.7, y=26, w=90, h=60, z=14); [caja((.6, .6, 20), (x, 18, 10), mat("#e9edf6", .6), F_, .06) for x in (-10, -3.4, 3.4, 10)]; [caja((60, .5, .7), (0, 12, z), mat("#c9d2ea", .5), F_, .05) for z in (13, 15)]; lt = vac((0, 4.8, 8.6), F_); caja((8.6, .3, 1.7), (0, .2, 0), mat("#ffd23f", .4), lt, .1); plano(8.2, 1.42, (0, 0, 0), matimg("x_feria", .4, .6), lt); [cil(.05, 6, (x, 0, 3.6), mat("#23252f", .4), lt, bev=0) for x in (-3.6, 3.6)]
for k, x in enumerate((-7.4, -3.7, 3.7, 7.4)): caja((3.2, 1.2, 1.9), (x, 7, .95), mat(COLC[k], .5), F_, .1); caja((3.2, .2, 4.2), (x, 8, 2.8), mat(COLC[(k + 3) % 7], .6), F_, .08)
fex = grupo(F_, [("fan1", -5.6, 4.6, 40), ("fan2", -3.4, 5.0, -30), ("jefe", 5.4, 4.6, -30), ("fan3", 3.4, 5.2, 30), ("fan4", 7.4, 5.0, 10)]); [q.anda.append((0, 99, 1.4)) for q in fex]; mesa(F_, (0, .9, 0), 4.0, 1.4); fM = monitor(F_, (.2, 1.2, 1.86), ["x_juego"], 0, 1.35, False); fV = Pj("boss", F_, (-1.5, -.5, 0), 34, .98); TIPO["val"] = dict(ropa="#3d4a5c", ropa2="#2f3a48", pant="#22283a", pelo="#5b4636", piel="#e8b48a", zap="#15151b", barba="#5b4636", corte="corto", ancho=1.2, corbata="#ffb52e"); fJ = Pj("val", F_, (1.5, -.6, 0), -20, 1.02); fV.raiz.location.z = -60; fs = [Pj("alu", F_, (-1.6, -.4, 0), 18), Pj("al2", F_, (-2.9, .9, 0), 24, .95), Pj("al3", F_, (2.9, 1.2, 0), -20, .95)]; fJ.voz = "J"; tar = vac((0, -.35, -.2), fJ.mano["d"]); caja((.7, .05, .44), (0, 0, 0), mat("#ffffff", .5), tar, .02); caja((.4, .02, .08), (0, -.03, .06), mat("#ffb52e", .5), tar, 0); VAL = kw(3, "valve", -.1)
fJ.poses = [(-9, "teclea", 0), (VAL, "manos_arriba", .2), (T4, "ofrece", 0)]; fJ.emos = [(-9, "serio", 0), (VAL, "susto", .1), (T4, "feliz", 0)]; fJ.giros = [(-9, 172, 0), (VAL - .1, -22, .3)]; fJ.mira = [(-9, (-.4, 0), 0)]; fs[0].poses = [(-9, "explica", 0), (VAL + .3, "triunfo", .2), (T4, "manos_arriba", 0)]; fs[0].emos = [(-9, "nervio", 0), (VAL + .3, "feliz", .1), (T4, "susto", 0)]; fs[0].mira = [(-9, (.8, .0), 0)]; [q.__setattr__("poses", [(-9, "cruza", 0), (T4 + .2, "triunfo", .2)]) for q in fs[1:]]; [q.__setattr__("emos", [(-9, "nervio", 0), (VAL + .3, "feliz", .1)]) for q in fs[1:]]
def actF(t): [q.pon(t) for q in fs + fex + [fJ]]; fV.raiz.location.z = -60; ver(tar, t >= T4); [setattr(q.raiz.location, "x", q.base.x + .6 * math.sin(t * .7 + i * 2)) for i, q in enumerate(fex)]
DECORADOS["F"] = (F_, actF, ("#ffd9d0", .42)); luz("AREA", (-8, -8, 12), 1500, "#fff0d8", 6, F_, (0, 1, 2)); luz("AREA", (9, -6, 9), 800, "#a9c8ff", 6, F_, (0, 1, 2)); luz("AREA", (0, 10, 13), 1300, "#ffffff", 9, F_, (0, 8, 0))

# ================= S. La sala llena y el jefe =================
S_ = hab(600, "#2f4a6e", "suelo_osc", 16, 13, 17, "#ffb52e", luces=dict(e=(720, 480, 320), c=("#ffe0b8", "#8fb8ff", "#ffb060"), k=1.15)); caja((6.2, .3, 4.2), (0, 6.3, 6.4), mat("#15161c", .4), S_, .1); sP = [plano(5.8, 3.8, (0, 6.12 - .01 * k, 6.4), matimg(n, .4, 1.1), S_) for k, n in enumerate(("x_juego", "x_pausa"))]; sH = [Pj(k, S_, (x, y, 0), g, .94) for k, x, y, g in (("alu", 0, 2.6, 0), ("al2", -1.9, 3.4, 8), ("al3", 1.9, 3.4, -8), ("al5", -3.5, 3.9, 14), ("al4", 3.5, 3.9, -14))]; sH[0].voz = "H"; sB = Pj("boss", S_, (0, -2.0, 0), 180, 1.05); sB.voz = "J"
sofa = vac((0, -2.3, 0), S_); caja((3.4, 1.5, .7), (0, 0, .7), mat("#7a2f45", .7), sofa, .2); caja((3.4, .5, 1.5), (0, -.8, 1.3), mat("#7a2f45", .7), sofa, .2); [caja((.5, 1.6, 1.2), (x, 0, .9), mat("#8a3a52", .7), sofa, .18) for x in (-1.75, 1.75)]
pb = [Pj(k, S_, (x, y, 0), g, .96) for k, x, y, g in (("jefe", -1.95, -1.5, 165), ("fan1", -2.7, .5, 135), ("fan2", 1.95, -1.5, 195), ("fan3", 2.7, .5, 225), ("fan4", -3.9, 1.6, 120), ("val", 3.9, 1.6, 240))]; rel = letrero(S_, "x_15", 2.4, 1.03, "#2b2d3a"); PAR = kw(7, "para", -.35); JEF = kw(5, "hasta", -.05)
for i, q in enumerate(pb): q.sitio = [(-9, (q.base.x * 1.2 + math.copysign(4, q.base.x), q.base.y, 0), 0), (T5 + .15 + i * .22, tuple(q.base), .8)]; q.anda = [(T5 + .15 + i * .22, T5 + 1.0 + i * .22, 4.5)]; q.poses = [(-9, "pie", 0), (T5 + 1.2 + i * .2, ("cruza", "movil", "cruza", "ofrece", "movil", "cruza")[i], .3)]; q.emos = [(-9, "serio", 0)]
sB.sitio = [(-9, (0, -5.6, 0), 0), (JEF, (0, -2.4, 0), 1.2), (T6, (0, -2.0, .12), 0)]; sB.anda = [(JEF, JEF + 1.15, 3)]; sB.poses = [(-9, "pie", 0), (T6, "sentado", 0), (PAR, "sent_ofrece", .12), (T8, "sent_explica", 0), (T10, "sent_ofrece", .2)]; sB.emos = [(-9, "serio", 0), (T10, "feliz", .3)]; sB.mira = [(-9, (0, .1), 0)]
sH[0].poses = [(-9, "pie", 0), (T6, "explica", 0), (PAR, "manos_arriba", .1), (T9, "susurra", 0), (T10, "manos_arriba", .15)]; [q.__setattr__("poses", [(-9, ("cruza", "movil")[i % 2], 0), (PAR, "manos_arriba", .12)]) for i, q in enumerate(sH[1:])]; [q.__setattr__("emos", [(-9, "nervio", 0), (PAR, "susto", .06), (T9, "nervio", 0), (T10 + .3, "susto", .1)]) for q in sH]; sH[0].mira = [(-9, (0, .1), 0), (T5 + .8, (-.8, .1), .2), (T5 + 1.8, (.8, .1), .2), (T6, (0, .0), 0)]; [q.tiembla.append((T5, T10, 1)) for q in sH]
rw = vac((0, -6.4, 0), S_); caja((16, .3, 17), (0, 0, 8.5), mat("#35557f", .8), rw, 0); caja((2.6, .1, 5), (0, .2, 2.5), mat("#8a5534", .5), rw, .05); caja((16, .1, .4), (0, .2, .2), mat("#ffb52e", .5), rw, .03); [caja((1.6, .08, 2.0), (x, .2, 5.4), mat(c, .6), rw, .03) for x, c in ((-3.4, "#e85d4a"), (3.4, "#ffd23f"))]; lr = [luz("AREA", (-3.6, 4.4, 6.6), 1, "#ffe0b8", 3.4, S_, (0, -2, 2.4)), luz("AREA", (4.6, 3.4, 5.4), 1, "#8fb8ff", 3, S_, (0, -2, 2.4))]
def actS(t):
    rv = JEF <= t < T6 or T8 <= t < T9 or t >= T10; ver(rw, rv); [setattr(l.data, "energy", e if rv else 0) for l, e in zip(lr, (430, 240))]
    [q.pon(t) for q in sH + pb + [sB]]; sB.raiz.location.z += -60 if t < JEF else 0; ver(sofa, t >= T6); sP[0].location.y = 6.12 if t < PAR else 9; sP[1].location.y = 6.1 if t >= PAR else 9; pop(rel, t, T7 + .1, PAR + .1, (0, 3.6, 5.0), 1.0, 4)
    if T8 <= t: sB.raiz.rotation_euler = (0, 0, R(180))
DECORADOS["S"] = (S_, actS, ("#a9c0ff", .36))

# ================= K. El aparcamiento, de noche =================
K = vac((800, 0, 0)); caja((60, 60, .3), (0, 14, -.15), mat("#3a3f5e", .8), K, 0); fon(K, "noche", em=1.0, y=40, w=70, h=94, z=34); [caja((.16, 5, .02), (x * 3.4 + 1.7, 5, .01), mat("#e9edf6", .6), K, 0) for x in range(-5, 5)]; [(cil(.1, 8, (x, 3.6, 4), mat("#23283f", .4), K), caja((1.4, .5, .2), (x, 3.2, 8), mat("#23283f", .4), K, .05), caja((1.2, .4, .06), (x, 3.2, 7.88), mat("#ffe6a0", .3, 0, 7), K, .02), luz("SPOT", (x, 3.0, 7.7), 1500, "#ffd9a0", .3, K, (x * .5, -.4, 0), 80)) for x in (-4.2, 4.2)]
def coche(x, y, c, g=0): v = vac((x, y, 0), K, (0, 0, g)); caja((1.9, 3.8, .8), (0, 0, .72), mat(c, .25), v, .2); caja((1.6, 2.0, .7), (0, .2, 1.4), mat("#141a30", .1), v, .2); caja((1.5, 1.7, .1), (0, .2, 1.77), mat(c, .25), v, .04); [cil(.36, .24, (a, b, .36), mat("#12131a", .6), v, (0, 90, 0)) for a in (-.9, .9) for b in (-1.2, 1.2)]; [bola(.15, (a, -1.9, .75), mat("#fff0c0", .2, 0, 3), v, (1, .5, 1)) for a in (-.6, .6)]
[coche(x, 5.6, c) for x, c in ((-6.8, "#d8483c"), (-3.4, "#3f86e0"), (3.4, "#e8c33c"), (6.8, "#7a5cf0"))]; ks = []
for i, (k, x, y) in enumerate(zip(SIETE, (0, -1.7, 1.7, -3.2, 3.2, -1.0, 1.0), (-.9, -.5, -.5, .3, .3, 1.4, 1.4))): q = Pj(k, K, (x, y, 0), 0, .95); q.emos = [(-9, "susto", 0)]; q.poses = [(-9, "pie", 0)]; ks.append(q)
CK = kw(11, "sin", -.1); [q.__setattr__("mira", [(-9, (0, 0), 0), (CK + i * .12, ((-1) ** i * .9, 0), .2), (CK + 1.0 + i * .1, (0, 0), .2)]) for i, q in enumerate(ks)]; pap = [(caja((.5, .02, .36), (0, 0, 0), mat("#ffffff", .7), K, 0), rn.uniform(-5, 5), rn.random()) for _ in range(5)]
def actK(t):
    [q.pon(t) for q in ks]
    for i, (o, x, u0) in enumerate(pap): u = (t * .22 + u0) % 1; o.location = (-7 + 14 * u, -1.5 + i * .6, .3 + .5 * abs(math.sin(t * 2.4 + i))); o.rotation_euler = (t * 3 + i, t * 2, i)
DECORADOS["K"] = (K, actK, ("#7f88d8", .3)); luz("AREA", (-6, -9, 8), 620, "#ffd9b0", 5, K, (0, 0, 2.4)); luz("AREA", (7, -7, 6), 460, "#7f9cff", 5, K, (0, 0, 2.4))

# ================= E. La tienda y el segundo fichaje =================
E_ = vac((1000, 0, 0)); fon(E_, "dia", em=1.0, y=40, w=70, h=94, z=30); caja((60, 40, .3), (0, 8, -.15), mat("#7fae6a", .8), E_, 0); caja((9, 30, .1), (0, -4, .02), mat("#d9c9a6", .7), E_, 0); caja((13, 3, 9), (0, 9, 4.5), mat("#b5583f", .7), E_, .1); [caja((1.4, .2, 1.8), (x, 7.45, z), mat("#bfe0ff", .15, 0, .5), E_, .04) for x in (-5, -3, 3, 5) for z in (2.4, 5.6)]; caja((2.6, .3, 4.0), (0, 7.45, 2.0), mat("#5a3420", .5), E_, .06); caja((14, 3.6, .6), (0, 9, 9.2), mat("#e9dfc8", .6), E_, .1); es = vac((0, 7.2, 7.4), E_); caja((8, .3, 1.8), (0, .2, 0), mat("#ffffff", .4), es, .08); plano(7.6, 1.64, (0, 0, 0), matimg("x_esc", .4, .5), es); [pino_ for pino_ in ()]; [(cil(.3, 2.4, (x, 5, 1.2), mat("#6b4428", .7), E_), bola(1.6, (x, 5, 3.6), mat("#4f9a4a", .8), E_), bola(1.1, (x + .8, 4.6, 3.0), mat("#5fae58", .8), E_)) for x in (-7.4, 7.4)]
eV = Pj("val", E_, (0, -.9, 0), 0, 1.04); e2 = [Pj(k, E_, (x, y, 0), g, .94) for k, x, y, g in (("fan1", -1.9, .5, 10), ("fan2", 1.9, .5, -10), ("fan3", -3.2, 1.6, 14), ("fan4", 3.2, 1.6, -14))]; red = vac((0, -.3, -.2), eV.mano["d"]); cil(.05, 2.2, (0, -.8, .2), mat("#c79a3a", .4), red, (76, 0, 0)); bpy.ops.mesh.primitive_torus_add(major_radius=.7, minor_radius=.06); _o = bpy.context.object; _o.data.materials.append(mat("#ffd23f", .3, .6)); _o.parent = red; _o.location = (0, -2.4, .7); _o.rotation_euler = (R(76), 0, 0); pt2 = letrero(E_, "x_parte2", 3.3, 1.21, "#ffd23f"); FIC = kw(13, "ficharon", -.1); MIS = kw(13, "misma", -.1)
eV.poses = [(-9, "pie", 0), (FIC - .3, "golpe_arriba", .2), (FIC + .1, "golpe", .12), (MIS, "triunfo", .25)]; eV.emos = [(-9, "pillo", 0), (FIC + .1, "enfado", .1), (MIS, "feliz", .2)]; eV.sitio = [(-9, (4.8, -1.2, 0), 0), (FIC - 1.0, (.2, -1.0, 0), .9)]; eV.anda = [(FIC - 1.0, FIC - .1, 5)]; eV.giros = [(-9, -70, 0), (FIC - .15, 0, .2)]; [q.__setattr__("poses", [(-9, "movil", 0), (FIC + .1, "manos_arriba", .12), (MIS, "triunfo", .2)]) for q in e2]; [q.__setattr__("emos", [(-9, "feliz", 0), (FIC + .1, "susto", .08), (MIS, "feliz", .2)]) for q in e2]; [q.salta.extend([(MIS + i * .15 + k * .7, .45, .4) for k in range(5)]) for i, q in enumerate(e2)]
def actE(t): [q.pon(t) for q in e2 + [eV]]; pop(pt2, t, T13 + .1, FIC, (0, -.6, 5.1), .8, 5)
DECORADOS["E"] = (E_, actE, ("#d8ecff", .5)); luz("AREA", (-8, -10, 12), 1700, "#fff0d2", 6, E_, (0, 1, 2)); luz("AREA", (9, -7, 8), 800, "#a9d0ff", 6, E_, (0, 1, 2))

# ================= J. El juego ya hecho: cruzar una y otra vez =================
J_ = vac((1200, 0, 0)); plano(24, 18, (0, 0, 0), matimg("x_losa2", .3, 0, False, (3, 2)), J_, (0, 0, 0)); plano(24, 20, (0, 6, 10), matimg("x_losa", .5, 0, False, (3, 2.5)), J_); j1 = agujero(J_, (0, .4, .14), VE, 0, 1.8, 1.5); j1.v.rotation_euler = (R(-90), 0, 0); j2 = agujero(J_, (0, .4, 11.6), RO, 0, 1.8, 1.5); j2.v.rotation_euler = (R(90), 0, 0); jq = [Pj(k, J_, (0, .4, 0), 0, .8) for k in ("alu", "al2", "al3")]; [q.__setattr__("poses", [(-9, "triunfo", 0)]) for q in jq]; [q.__setattr__("emos", [(-9, e, 0)]) for q, e in zip(jq, ("feliz", "susto", "feliz"))]; tres(J_, (0, 1.5, 4), (900, 640, 520), ("#ffe6c8", "#8fb0ff", "#b07aff"), 1.35); jm = [Pj(k, J_, (x, y, 0), g, .92) for k, x, y, g in (("al4", -3.3, .3, 18), ("al6", 3.3, .4, -18))]; [q.__setattr__("mira", [(-9, (0, 1), 0)]) for q in jm]; fiesta(jm, T12, T13, .8)
def actJ(t):
    j1(t); j2(t); [q.pon(t) for q in jq + jm]
    for i, q in enumerate(jq): u = (t * .85 + i / 3) % 1; q.raiz.location = (.25 * math.sin(i * 2 + t), .4, 11.2 - 13.6 * u ** 1.25); q.raiz.rotation_euler = (R(14 * math.sin(t * 5 + i)), R(12 * math.sin(t * 4 + i * 2)), R(t * 90 + i * 120 if i == 1 else 20 * math.sin(t * 3 + i)))
DECORADOS["J"] = (J_, actJ, ("#c0ccff", .42))

PLANOS = [
 (0, CON, "A", cam((-.8, -6.6, 2.9), (-.1, -5.6, 3.0), (0, 0, 2.9), (0, 0, 3.0), 32, 33, 3)),
 (CON, T1, "A", cam((0, -8.2, 2.6), (.2, -9.4, 3.2), (0, .6, 3.5), (0, .6, 3.9), 31, 30, 4)),
 (T1, T1 + 1.7, "C", cam((-1.0, -9.6, 3.6), (0, -8.8, 3.6), (0, .4, 3.4), (0, .4, 3.5), 31, 32, 4)),
 (T1 + 1.7, T2, "C", cam((4.0, -8.4, 3.0), (-1.0, -9.4, 3.8), (.4, .6, 3.0), (0, .8, 3.6), 30, 30, 4)),
 (T2, ENT - .1, "A", cam((-.8, -8.0, 3.2), (-.2, -7.2, 3.2), (-.2, 2, 3.0), (-.1, 2, 3.0), 29, 30, 4)),
 (ENT - .1, T3, "A", cam((-1.2, -8.4, 2.6), (1.2, -7.4, 2.8), (-.4, 2.4, 2.8), (.6, 1.6, 2.7), 29, 30, 4)),
 (T3, VAL, "F", cam((-1.4, -8.6, 4.4), (-.4, -7.6, 4.2), (0, 1, 3.6), (0, 1, 3.7), 30, 31, 3.4)),
 (VAL, T4, "F", cam((1.0, -7.4, 2.6), (.3, -6.6, 2.8), (0, .2, 3.0), (0, .2, 3.1), 31, 32, 3)),
 (T4, T5, "F", cam((.6, -5.2, 3.1), (1.1, -4.4, 3.1), (1.4, -.6, 2.9), (1.45, -.6, 3.0), 33, 35, 2.2)),
 (T5, JEF, "S", cam((-.6, -7.2, 4.4), (.2, -6.0, 4.2), (0, 2, 3.4), (0, 2.4, 3.4), 27, 28, 4)),
 (JEF, T6, "S", cam((1.3, 2.4, 2.4), (.5, 2.0, 2.7), (0, -3.5, 3.1), (0, -2.4, 3.0), 29, 32, 3)),
 (T6, T7, "S", cam((-.6, -1.2, 3.1), (-.1, -.7, 3.1), (0, 2.6, 2.7), (0, 2.6, 2.75), 34, 36, 1.9)),
 (T7, PAR, "S", cam((-1.4, -8.6, 5.2), (-.4, -7.8, 5.0), (0, 1.6, 3.4), (0, 1.8, 3.5), 29, 30, 4)),
 (PAR, T8, "S", cam((.3, -.9, 3.3), (0, -.3, 3.3), (0, 2.8, 2.9), (0, 2.8, 3.0), 26, 27, 3)),
 (T8, T9, "S", cam((.8, 2.0, 3.0), (.2, 1.3, 2.9), (0, -2, 2.6), (0, -2, 2.65), 33, 35, 2)),
 (T9, T10, "S", cam((.3, -.9, 2.9), (.05, -.3, 2.9), (0, 2.6, 2.7), (0, 2.6, 2.75), 36, 38, 1.8)),
 (T10, T11, "S", cam((-.5, 1.9, 2.9), (-.1, 1.5, 2.85), (0, -2, 2.6), (0, -2, 2.65), 33, 35, 1.9)),
 (T11, CK, "K", cam((-1.6, -11.4, 3.0), (0, -9.6, 3.0), (0, 0, 3.0), (0, 0, 3.0), 30, 31, 4)),
 (CK, T12, "K", cam((.6, -6.6, 2.8), (0, -5.8, 2.9), (0, -.4, 2.7), (0, -.4, 2.75), 32, 33, 2.8)),
 (T12, T13, "J", cam((-1.6, -13.6, 4.4), (1.2, -12.8, 5.2), (0, .6, 5.6), (0, .6, 5.8), 27, 27, 5)),
 (T13, FIC - .1, "E", cam((-1.0, -10.4, 3.2), (0, -9.4, 3.3), (0, .6, 3.8), (0, .6, 3.8), 31, 32, 4)),
 (FIC - .1, T14, "E", cam((1.2, -8.4, 2.6), (.1, -9.2, 3.4), (0, .4, 3.0), (0, .6, 3.8), 31, 31, 4)),
 (T14, T15, "A", cam((-.8, -4.9, 3.1), (-.1, -4.2, 3.1), (.3, .2, 3.1), (.3, .2, 3.2), 32, 33, 2.4)),
 (T15, FIN + 9, "A", cam((0, -14.0, 3.0), (0, -12.8, 3.3), (0, 0, 3.0), (0, 0, 3.05), 33, 34, 4, out)),
]
