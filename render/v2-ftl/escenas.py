# FTL: pidieron diez mil y les cayeron doscientos mil. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["uno"] = dict(ropa="#3f86e0", ropa2="#2f68b4", pant="#2b3350", pelo="#1e1a1c", piel="#f2c79b", zap="#ffffff", capucha=1, corte="revuelto")
TIPO["dos"] = dict(ropa="#e2574c", ropa2="#b9403a", pant="#3a3f4e", pelo="#6b4630", piel="#f4cfa8", zap="#20222c", corte="corto", barba="#6b4630", gafas2=1, ancho=1.12)
TIPO["cap"] = dict(ropa="#2b3f8f", ropa2="#1f2f6e", pant="#1a2040", pelo="#1e1a1c", piel="#f2c79b", zap="#15151b", corte="revuelto", corbata="#ffd23f")
TIPO["ofi"] = dict(ropa="#d8483c", ropa2="#b0372d", pant="#1a2040", pelo="#6b4630", piel="#f4cfa8", zap="#15151b", corte="corto", barba="#6b4630", gafas2=1, ancho=1.12)
TIPO["trip"] = dict(ropa="#ffc23f", ropa2="#d99a1e", pant="#1a2040", pelo="#7a3b1e", piel="#a86a44", zap="#15151b", corte="melena")
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15, T16, T17 = (CORTE(i) for i in range(1, 18))

# ================= P. El pisito: ahorros, petición y lluvia de dinero =================
P_ = hab(0, "#3f8f8a", "suelo_claro", zoc="#ffd23f"); ventana(P_, 3.9, 4.9, 5.2, 2.6, 3.2, "dia", 1.0); mesa(P_, (0, 2.0, 0), 5.0, 1.8); pM = monitor(P_, (0, 2.3, 1.86), ["x_ayuda"], 0, 1.15, False); planta(P_, (-5.4, 3.7, 0), 1.3); lampara(P_, (-2.1, 2.3, 1.86), e=80); [caja((1.5, .08, 2.0), (x, 4.94, 6.4), mat(c, .6), P_, .03) for x, c in ((-4.6, "#e85d4a"), (-2.6, "#ffd23f"))]; [caja((1.2, 1.0, .9), (x, y, z), mat("#b98a5a", .8), P_, .05, (0, 0, g)) for x, y, z, g in ((5.0, 1.8, .45, 10), (5.1, 1.9, 1.35, -8), (4.9, 3.2, .45, 4))]
hu = vac((1.7, 1.6, 1.86), P_, (0, 0, -30)); bola(.55, (0, 0, .62), mat("#ff8fb0", .25), hu, (1.25, 1, 1)); cil(.2, .2, (-.7, 0, .6), mat("#ff7aa0", .3), hu, (0, 90, 0)); [caja((.16, .16, .3), (x, y, .14), mat("#ff7aa0", .3), hu, .05) for x in (-.35, .35) for y in (-.25, .25)]; [caja((.16, .06, .2), (-.3, y, 1.1), mat("#ff7aa0", .3), hu, .03) for y in (-.25, .25)]; [bola(.07, (-.58, y, .82), mat("#15151b", .2), hu) for y in (-.25, .25)]
pH = Pj("uno", P_, (-1.4, .0, 0), 12); pJ = Pj("dos", P_, (1.4, .1, 0), -12, 1.04); pH.voz = "H"; pJ.voz = "J"; pi = letrero(P_, "x_pide", 3.4, 1.2); nu = [letrero(P_, f"x_n{k}", 3.9, 1.2, "#ffd23f") for k in range(6)]; ano = letrero(P_, "x_1ano", 1.8, 1.8); mon = lluvia(P_, lambda k: moneda(P_), 210, (-5, 5), (-3.4, 4), (0, 13), 9, 5); q = random.Random(2); mont = [(cil(.3, .09, (0, 0, 0), mat("#ffcb2e", .18, .85), P_, (q.uniform(-24, 24), q.uniform(-24, 24), 0), v=20), q.uniform(0, 6.28), q.random() ** .6, q.random()) for _ in range(330)]
DOS = kw(13, "doscientos", -.12); PASO = [T13 + .02, T13 + .75, kw(13, "veinte", -.05), (kw(13, "veinte") + kw(13, "cien")) / 2 + .1, kw(13, "cien", -.05), DOS]; PASO = [T13 + .02] + sorted(PASO[1:]); AHO = kw(6, "hasta", -.05); PID = kw(12, "diez", -.12)
pH.poses = [(-9, "triunfo", 0), (T6, "triunfo", 0), (AHO, "agarra", .3), (T12, "explica", 0), (PID, "senala", .2), (T13, "susurra", 0), (DOS, "triunfo", .15), (T14, "manos_arriba", 0), (T15, "pie", .3)]; pH.emos = [(-9, "feliz", 0), (T6, "feliz", 0), (AHO, "nervio", .2), (T12, "nervio", 0), (T13, "nervio", 0), (PASO[2], "susto", .1), (DOS, "feliz", .1), (T14, "susto", 0), (T15, "nervio", .2)]; pH.mira = [(-9, (0, .3), 0), (AHO, (.9, -.2), .2), (T12, (.4, .1), 0), (T13, (.3, .5), 0), (T14, (.7, 0), 0), (T15, (0, 0), .3)]
pJ.poses = [(-9, "triunfo", 0), (T6, "triunfo", 0), (AHO, "cruza", .3), (T12, "cruza", 0), (T13, "ofrece", 0), (DOS, "triunfo", .15), (T14, "manos_arriba", 0)]; pJ.emos = [(-9, "susto", 0), (T6, "feliz", 0), (AHO, "serio", .2), (T12, "serio", 0), (PASO[2], "susto", .1), (DOS, "feliz", .1), (T14, "nervio", 0)]; pJ.mira = [(-9, (0, .5), 0), (AHO, (.2, .0), .2), (T12, (-.5, 0), 0), (T13, (-.3, .5), 0), (T14, (-.6, 0), 0)]
pH.salta = [(.2 + k * .62, .6, .4) for k in range(7)] + [(T6 + .1, .5, .4), (T6 + .7, .5, .4)] + [(DOS + k * .62, .6, .4) for k in range(5)]; pJ.salta = [(.45 + k * .66, .5, .4) for k in range(6)] + [(T6 + .3, .5, .4), (T6 + .95, .5, .4)] + [(DOS + .2 + k * .66, .5, .4) for k in range(5)]
def actP(t):
    pH.pon(t); pJ.pon(t); g = t < T1; f = t >= T13; nive = 1 if g else .15 * cl((t - PASO[1]) / 1) + .3 * cl((t - PASO[2]) / 1.4) + .55 * cl((t - PASO[4]) / 1.6) if f and t < T14 else 1 if t >= T14 else 0; mon(t, g or PASO[1] < t < T14); ver(hu, T6 <= t < T12)
    h = 1.5 * nive
    for o, a, r, z in mont: R1 = (3.4 * r) * (.5 + .5 * nive); o.location = (math.cos(a) * R1 * 1.25, .3 + math.sin(a) * R1 * .8, max(.03, h * (1 - r) * z + .05)) if nive > .02 else (0, 0, -60)
    for p in (pH, pJ): p.raiz.location.z += .55 * nive
    n = 5 if g else next((k for k in range(5, -1, -1) if t >= PASO[k]), 0); si = g or T13 <= t < T14
    for k, o in enumerate(nu):
        if si and k == n: a = -1 if g else PASO[k]; pop(o, t, a, T1 if g else T14, (0, .3, 6.2), (1.0 + .04 * k) * (1.08 if k == 5 else 1), -4, k == 5 and not g)
        else: o.location.z = -60
    pop(pi, t, PID, T13, (0, .2, 5.9), 1.02, -4, True); pop(ano, t, kw(6, "un", -.1), T7, (0, .2, 6.0), 1.0, 5)
    hu.rotation_euler = (0, R(5 * math.sin(t * 9)), R(-30))
DECORADOS["P"] = (P_, actP, ("#c0ffe8", .36))

# ================= O. El estudio enorme =================
O = vac((200, 0, 0)); caja((46, 60, .2), (0, 20, -.1), mat("#aab4cc", .5), O, 0); plano(60, 30, (0, 40, 14), matimg("dia", .4, .9), O); [caja((.5, .5, 26), (x * 6, 39.4, 13), mat("#5a6484", .5), O, .05) for x in range(-5, 6)]; [caja((60, .5, .5), (0, 39.4, z), mat("#5a6484", .5), O, .05) for z in (7, 14, 21)]; caja((46, 60, .3), (0, 20, 15.2), mat("#dfe5f4", .8), O, 0); [caja((1.0, 50, .12), (x, 18, 15), mat("#ffffff", .4, 0, 3), O, .02) for x in (-9, -3, 3, 9)]
kk = random.Random(3); tr = []
for f in range(6):
    for c in range(-3, 4):
        if f == 0 and abs(c) < 1: continue
        x, y = c * 4.1, 2.4 + f * 4.6; caja((3.7, .14, 2.2), (x, y + 1.2, 1.1), mat(COLC[(f + c) % 7], .7), O, .04); caja((3.1, 1.3, .14), (x, y, 1.6), mat("#f4efe2", .5), O, .04); caja((1.2, .12, .8), (x, y + .5, 2.25), mat("#15161c", .3), O, .04)
        if f < 4: p = Pj(("fan1", "fan2", "fan3", "fan4", "jefe")[(f * 3 + c) % 5], O, (x, y + 2.0, -.02), 0, .95); p.poses = [(-9, "sentado", 0)]; p.mira = [(-9, (kk.uniform(-.4, .4), -.2), 0)]; tr.append(p)
oH = Pj("uno", O, (-1.1, .3, 0), 10); oJ = Pj("dos", O, (1.15, .4, 0), -10, 1.04); oH.poses = [(-9, "movil", 0), (T1 + 1.6, "triste", .4)]; oJ.poses = [(-9, "cruza", 0)]; oH.emos = [(-9, "sueno", 0)]; oJ.emos = [(-9, "sueno", 0)]; oH.mira = [(-9, (.2, 0), 0), (T1 + 2.4, (.8, 0), .3)]; oJ.mira = [(-9, (-.2, 0), 0), (T1 + 2.6, (-.8, 0), .3)]; luz("AREA", (-8, -8, 12), 1700, "#fff0d8", 6, O, (0, 2, 2)); luz("AREA", (9, -6, 9), 800, "#a9c8ff", 6, O, (0, 2, 2)); luz("AREA", (0, 12, 14), 1500, "#ffffff", 12, O, (0, 12, 0))
def actO(t): oH.pon(t); oJ.pon(t); [p.pon(t) for p in tr]; [setattr(b[1], "rotation_euler", (R(-52 + 9 * math.sin(t * 24 + i * 2 + j)), 0, 0)) for i, p in enumerate(tr) for j, b in enumerate(p.b.values())]
DECORADOS["O"] = (O, actO, ("#dbe6ff", .5))

# ================= J. La mesa de juegos =================
Jz = hab(400, "#8a4a3a", "suelo_osc", zoc="#ffd23f", luces=dict(e=(620, 340, 260), c=("#ffd09a", "#9fa8ff", "#ff9a70"))); ventana(Jz, -3.8, 4.9, 5.2, 2.6, 3.2, "noche", 1.2); mesa(Jz, (0, .2, 0), 4.8, 2.4); plano(2.6, 1.9, (0, .1, 1.87), matimg("x_tab", .5), Jz, (0, 0, 0)); luz("POINT", (0, .1, 6.2), 260, "#ffd9a0", .4, Jz); cil(1.0, .7, (0, .1, 6.9), mat("#ffb52e", .5), Jz, r2=.3); cil(.03, 9, (0, .1, 11), mat("#22242c", .5), Jz, bev=0); caja((3.6, .6, .1), (2.8, 4.65, 5.0), mat("#8a5534", .5), Jz, .03); [caja((1.3, .5, .34), (2.0 + .2 * (k % 2), 4.6, 5.2 + k * .35), mat(COLC[k], .5), Jz, .04) for k in range(5)]
fic = [cil(.13, .34, (x, y, 2.05), mat(c, .35), Jz, r2=.06) for x, y, c in ((-.8, -.3, "#e23b45"), (.5, .4, "#3fa7ff"), (.9, -.5, "#ffd23f"), (-.3, .5, "#4dba7a"))]; dad = [(caja((.3, .3, .3), (0, 0, 0), mat("#ffffff", .3), Jz, .06), s) for s in (-1, 1)]; jH = Pj("uno", Jz, (-1.45, 2.3, .15), 14); jJ = Pj("dos", Jz, (1.5, 2.3, .15), -14, 1.04); jH.voz = "H"; jJ.voz = "J"; TRA = kw(5, "trabajo", -.12); nvi = vac((0, .1, 3.6), Jz); nmi, fmi = nave(nvi); nmi.scale = (.34,) * 3; nub = humo(Jz, 14, "#ffffff", .2)
jH.poses = [(-9, "explica", 0), (T3, "susurra", 0), (T5, "golpe_arriba", .1), (TRA, "golpe", .1), (TRA + .5, "triunfo", .2)]; jH.emos = [(-9, "feliz", 0), (T3, "pillo", 0), (T5, "enfado", 0), (TRA + .4, "feliz", .1)]; jH.mira = [(-9, (.2, -.5), 0), (kw(2, "sueñan"), (.3, .7), .2), (T3, (.8, 0), 0), (T5, (0, .1), 0)]; jJ.poses = [(-9, "ofrece", 0), (T3, "cruza", 0), (TRA + .1, "manos_arriba", .12)]; jJ.emos = [(-9, "feliz", 0), (T3, "serio", 0), (T4, "nervio", 0), (TRA + .1, "susto", .08)]; jJ.mira = [(-9, (-.2, -.5), 0), (kw(2, "sueñan"), (-.3, .7), .2), (T3, (-.8, 0), 0), (T4, (-.3, -.4), 0), (TRA, (-.8, 0), .1)]
def actJ(t):
    jH.pon(t); jJ.pon(t); k = t - T2 - .2; g = 0 < t - TRA < .5; b = .5 * abs(math.sin((t - TRA) * 6.3)) if g else 0
    for o, s in dad: u = cl(k / .9); o.location = (s * .4 + (1 - u) * 1.6, -.6 + (1 - u) * -1.4, 2.02 + 1.4 * abs(math.cos(u * 7.8)) * (1 - u) + b); o.rotation_euler = ((1 - u) * 14 + b * 5, (1 - u) * 11, s * .5)
    for i, o in enumerate(fic): o.location.z = 2.05 + b * (.7 + .3 * i)
    s = kw(2, "sueñan"); a = s < t < T3; nvi.location = (.9 * math.sin((t - s) * 1.9), .1 + .5 * math.cos((t - s) * 1.9), 4.7 + .15 * math.sin(t * 4)) if a else (0, 0, -60); nvi.rotation_euler = (0, R(14 * math.sin(t * 2)), R(90 + (t - s) * 109)); nvi.scale = (max(.01, back((t - s) / .3)),) * 3; nub(t, s, (0, .1, 4.6), .9, .5)
DECORADOS["J"] = (Jz, actJ, ("#ffc9a0", .3))

# ================= N. El puente de mando =================
N_ = vac((600, 0, 0)); caja((14, 11, .3), (0, 0, -.15), mat("#3a4470", .35, .3), N_, 0); fon(N_, "x_esp", em=1.1, y=40); [caja((.5, 12, 14), (x, 0, 7), mat("#46528a", .4, .2), N_, .1) for x in (-6.6, 6.6)]; caja((14, .6, 2.4), (0, 5.2, 1.2), mat("#46528a", .4, .2), N_, .14); caja((14, .8, 6), (0, 5.2, 11.4), mat("#46528a", .4, .2), N_, .14); [caja((.5, .7, 7), (x, 5.1, 5.4), mat("#5a68a8", .4, .3), N_, .12, (0, r, 0)) for x, r in ((-5.6, 14), (5.6, -14), (0, 0))]; [caja((13, .1, .16), (0, 4.86, z), mat("#6fe3ff", .2, 0, 5), N_, .02) for z in (2.2, 8.7)]
[(caja((3.4, 1.4, 1.5), (x, 3.6, .75), mat("#2b3560", .35, .2), N_, .16), plano(2.4, .9, (x, 2.86, 1.2), matimg("p_datos", .3, 1.2), N_)) for x in (-3.9, 3.9)]; ps = [plano(3.0, 2.25, (x, 4.7, 5.6), matimg(n, .3, 1.3), N_) for x in (3.2,) for n in ("x_mapa", "x_mapam")]; caja((3.2, .14, 2.45), (3.2, 4.8, 5.6), mat("#15161c", .3), N_, .08); sill = vac((0, 1.5, 0), N_); caja((1.8, 1.4, .5), (0, 0, .9), mat("#7a2136", .5), sill, .16); caja((1.8, .4, 3.0), (0, .7, 2.2), mat("#7a2136", .5), sill, .16); [caja((.4, 1.4, .3), (x, -.1, 1.7), mat("#ffc62b", .3, .7), sill, .1) for x in (-1.05, 1.05)]; cil(.5, .8, (0, 0, .4), mat("#23252f", .3, .6), sill); cil(1.9, .2, (0, 1.4, .1), mat("#5a68a8", .4, .3), N_, v=48)
nH = Pj("cap", N_, (0, 1.35, .1), 0); nJ = Pj("ofi", N_, (2.9, .5, 0), -20, 1.04); nH.voz = "H"; nJ.voz = "J"; nT = Pj("trip", N_, (-3.4, 2.0, 0), 160, .95); ale = letrero(N_, "x_alerta", 3.4, 1.06, "#ff5a5a"); rj = luz("AREA", (0, 0, 9), 0, "#ff2a3a", 8, N_, (0, 1, 0)); bl = tres(N_, (0, 1, 2.4), (520, 560, 420), ("#ffe6c8", "#6fa8ff", "#8a7bff")); chN = [(bola(.05, (0, 0, 0), mat("#ffe27a", .2, 0, 12), N_), rn.uniform(-1, 1), rn.random(), rn.uniform(.5, 1.2)) for _ in range(30)]; MAN = kw(7, "mandas", -.12); MAL = kw(7, "todo", -.05); tray = vac((0, 0, -60), N_)
nH.poses = [(-9, "sentado", 0), (MAN, "sent_ofrece", .2), (MAL, "sent_explica", .2), (T9, "sent_ofrece", 0), (T11, "triunfo", 0)]; nH.emos = [(-9, "pillo", 0), (MAN, "feliz", .1), (MAL + .3, "susto", .1), (T9, "enfado", 0), (T11, "enfado", 0)]; nH.mira = [(-9, (0, .05), 0), (MAL + .3, (.6, .2), .2), (T9, (0, .1), 0)]; nJ.poses = [(-9, "cruza", 0), (MAL, "manos_arriba", .2), (T8, "manos_arriba", 0), (T10, "susurra", 0)]; nJ.emos = [(-9, "serio", 0), (MAL, "susto", .1)]; nJ.mira = [(-9, (-.5, 0), 0), (T8, (-.5, .1), 0)]; nT.poses = [(-9, "teclea", 0)]; nT.anda = []
nH.sitio = [(-9, (0, 1.35, .1), 0), (T11, (0, .2, 0), 0)]; nJ.sitio = [(-9, (2.9, .5, 0), 0), (T8, (1.5, -.6, 0), 0), (T9, (3.6, 1.2, 0), 0)]; nJ.salta = [(T8 + .1 + k * .5, .3, .34) for k in range(5)]; nH.salta = [(T11, .5, .35)]
def actN(t):
    [q.pon(t) for q in (nH, nJ, nT)]; a = t >= MAL; pu = .5 + .5 * math.sin((t - MAL) * 9); rj.data.energy = 1500 * pu if a else 0; [setattr(l.data, "energy", e * (.35 if a else 1)) for l, e in zip(bl, (520, 560, 420))]; ps[0].location.y = 4.7 if not a else 9; ps[1].location.y = 4.7 if a else 9; pop(ale, t, MAL, T8, (-1.5, 2.4, 6.5), .9, -4, True)
    for o, vx, q, v in chN: u = (t * 1.7 + q) % 1; o.location = (-3.4 + vx * u * 1.8, 2.6, 1.9 + 3.0 * v * u - 4.6 * u * u) if a else (0, 0, -60)
    if a: k = .06 * math.sin(t * 47) * (1 if (t - MAL) % 1.3 < .5 else .1); sill.rotation_euler = (0, R(k * 30), 0)
DECORADOS["N"] = (N_, actN, ("#7f8cff", .28))

# ================= F. El pasillo en llamas y la compuerta =================
F_ = vac((800, 0, 0)); caja((7.4, 34, .3), (0, 10, -.15), mat("#3a4470", .35, .3), F_, 0); [caja((.4, 34, 8), (x, 10, 4), mat("#4a5694", .4, .2), F_, .05) for x in (-3.8, 3.8)]; caja((8, 34, .4), (0, 10, 7.6), mat("#3a4470", .4, .2), F_, 0); [(caja((.6, .7, 8), (x * 3.5, y, 4), mat("#5f6db4", .4, .3), F_, .1), caja((.1, 2.4, .2), (x * 3.55, y + 2.0, 5.6), mat("#ff5a5a", .2, 0, 6), F_, .02)) for x in (-1, 1) for y in (-1, 4, 9)]; fon(F_, "x_esp", em=1.1, y=40, z=4); marco = [caja((7.4, .8, 1.2), (0, 11.4, 7.0), mat("#ffc62b", .4), F_, .1)]; pt = [caja((3.7, .5, 7), (0, 11.4, 3.5), mat("#c9ced9", .3, .5), F_, .1) for _ in (0, 1)]; [[caja((.5, .06, 1.4), (x, -.27, z), mat("#e23b45", .5), p, .02, (0, 36, 0)) for x in (-1.2, 0, 1.2) for z in (-2, 0, 2)] for p in pt]
lla = [(cil(.5, 1.7, (0, 0, 0), mat(c, .4, 0, e), F_, r2=.04, bev=0, v=12), x, y, s, rn.random() * 6) for x, y, s in [(rn.uniform(-3.1, 3.1), rn.uniform(2.4, 9.6), rn.uniform(.7, 1.6)) for _ in range(24)] for c, e in ((rn.choice((("#ff4a0e", 1.3), ("#ff9a1f", 1.3), ("#ff6a14", 1.3))),))]; lfu = luz("POINT", (0, 3.4, 2.5), 900, "#ff7a2a", 1, F_); fJ = Pj("ofi", F_, (1.0, -.6, 0), -10, 1.02); fT = Pj("trip", F_, (-1.6, -.2, 0), 14, .95); fJ.voz = "J"; ext = vac((0, -.3, -.2), fT.mano["d"]); cil(.17, .7, (0, 0, 0), mat("#e23b45", .3), ext); tres(F_, (0, 0, 2.4), (380, 320, 100), ("#ffd9b0", "#7fa8ff", "#ff7a5a"), .62); vol = [(caja((.4, .3, .3), (0, 0, 0), mat(rn.choice(COLC), .5), F_, .05), rn.uniform(-2.6, 2.6), rn.random(), rn.uniform(1, 5)) for _ in range(22)]; AIR = T11 + .22
fJ.poses = [(-9, "manos_arriba", 0), (T10, "explica", 0), (AIR, "manos_arriba", .1)]; fJ.emos = [(-9, "susto", 0)]; fJ.mira = [(-9, (0, .1), 0), (T10, (-.3, .1), 0)]; fT.poses = [(-9, "golpe", 0), (T10, "manos_arriba", 0)]; fT.emos = [(-9, "nervio", 0), (AIR, "susto", 0)]; fT.giros = [(-9, 160, 0), (T10, 14, 0)]; fJ.tiembla = [(T8, T12, 2)]; fT.tiembla = [(T8, T12, 2)]
def actF(t):
    a = out((t - AIR) / .4) if t >= T11 else 0; v = 1 - su((t - AIR - .1) / .7) if t >= T11 else 1; fJ.pon(t); fT.pon(t); [setattr(p.location, "x", s * (1.86 + 3.4 * a)) for p, s in zip(pt, (-1, 1))]
    for o, x, y, s, f in lla: h = s * v * (1 + .25 * math.sin(t * 14 + f)); o.scale = (max(.01, s * v), max(.01, s * v), max(.01, h)); o.location = (x + .1 * math.sin(t * 9 + f), y + 3 * a, .85 * h); o.rotation_euler = (R(-40 * a), R(8 * math.sin(t * 8 + f)), 0)
    lfu.data.energy = (900 + 300 * math.sin(t * 19)) * v
    for o, x, q, z in vol: u = ((t - AIR) * 1.6 + q) % 1; o.location = (x * (1 - .3 * u), -4 + 26 * u, z) if a > .1 else (0, 0, -60); o.rotation_euler = (t * 9 + q * 6, t * 7, q * 5)
    if a:   # el aire tira de ellos hacia el espacio
        k = t - AIR
        for p, x, s in ((fJ, 1.0, 1), (fT, -1.6, -1)): p.raiz.location = (x + .2 * math.sin(t * 6 + s), -.6 + .8 * k, .5 + .5 * min(1, k * 2) + .14 * math.sin(t * 8 + s)); p.raiz.rotation_euler = (R(-34 * min(1, k * 2.4)), R(8 * math.sin(t * 7 + s)), R(10 * s * -1))
DECORADOS["F"] = (F_, actF, ("#ff9a7a", .24))

# ================= S. El espacio: el clásico y el final =================
S_ = vac((1000, 0, 0)); fon(S_, "x_esp", em=1.15, y=60, w=150, h=140, z=6); sn, sf = nave(S_); pla = bola(6.5, (-8.5, 36, 14), mat("#e0803a", .7), S_); bola(9.4, (-8.5, 36, 14), mat("#ffd9a0", .6, 0, .3), S_, (1, 1, .045)).rotation_euler = (R(14), R(-18), 0); bola(2.0, (9, 30, 20), mat("#7fa8ff", .7), S_); ast = [(bola(rn.uniform(.3, .8), (0, 0, 0), mat("#7a6f86", .9), S_, (1, .8, .7)), rn.uniform(-9, 9), rn.uniform(-6, 9), rn.random()) for _ in range(16)]; [setattr(o.location, "x", (1 if x > 0 else -1) * (abs(x) + 3)) for o, x, z, q in ast]; plat = vac((0, 0, 0), S_); cil(5.2, .5, (0, 1, -.25), mat("#46528a", .35, .3), plat, v=64); cil(5.35, .12, (0, 1, -.1), mat("#6fe3ff", .2, 0, 5), plat, v=64); sg = [Pj(k, plat, (x, y, 0), g, .95) for k, x, y, g in (("cap", -2.7, .3, 18), ("ofi", 2.75, .4, -18), ("trip", -1.7, 2.3, 8), ("fan3", 1.7, 2.3, -8))]
sj = juego(S_, 3.6); sc_ = confeti(S_, (-4.6, 4.6), (-5, 2), 100, 11); s12 = letrero(S_, "x_2012", 1.8, 1.8); luz("AREA", (-8, -10, 10), 1900, "#ffe6c8", 5, S_, (0, 0, 2)); luz("AREA", (9, -6, 6), 1300, "#6f9aff", 5, S_, (0, 0, 2)); luz("AREA", (0, 8, 10), 1500, "#b07aff", 6, S_, (0, 0, 1)); LT = T17 + .2; fiesta(sg, T16, FIN + 3, .75); est = [(caja((.05, 2.2, .05), (0, 0, 0), mat("#dff0ff", .2, 0, 8), S_, 0), rn.uniform(-9, 9), rn.uniform(-7, 11), rn.random()) for _ in range(60)]; [q.__setattr__("e0", .95) for q in sg]
def actS(t):
    [q.pon(t) for q in sg]; f = t >= T17; ver(plat, f); k = t - T16; sn.location = (-.2 + 1.0 * math.sin(k * 1.3), 1 + .4 * math.sin(k * 2), 2.4 + .4 * math.sin(k * 1.8)) if not f else (4.4, 14 - .8 * (t - T17), 9.4 + .3 * math.sin(t)); sn.rotation_euler = (R(-8 + 4 * math.sin(k * 1.7)), R(20 * math.sin(k * 1.3 + .6)), R(14 * math.cos(k * 1.3))) if not f else (0, R(-12), R(24)); sn.scale = (1.0,) * 3 if not f else (.9,) * 3
    for b in sf: b.scale.y = 2.4 + .8 * math.sin(t * 40)
    for o, x, z, q in ast: y = 30 - ((t * 9 + q * 44) % 44); o.location = ((1 if x > 0 else -1) * (abs(x) * .7 + 3.6), y, z) if not f else (0, 0, -60); o.rotation_euler = (t * 1.4 + q, t + q * 5, 0)
    for o, x, z, q in est: o.location = (x, 34 - ((t * 34 + q * 32) % 32), z) if not f else (0, 0, -60)
    pop(s12, t, T16 + .25, T17, (1.6, 0, 5.9), 1.0, 5); sj(t, LT, 1e9, (0, -1.5, .05), 1.05); sc_(t, LT)
DECORADOS["S"] = (S_, actS, ("#8f8cff", .3))

SUE = kw(2, "sueñan")
PLANOS = [
 (0, TT[0] + 2.1, "P", cam((-.6, -9.4, 3.6), (0, -8.2, 3.9), (0, .4, 3.9), (0, .4, 4.2), 31, 32, 4)),
 (TT[0] + 2.1, T1, "P", cam((2.2, -8.0, 2.2), (.8, -7.6, 2.6), (0, .2, 3.9), (0, .2, 4.1), 31, 32, 3)),
 (T1, T2, "O", cam((-.6, -6.4, 3.4), (.2, -9.6, 6.4), (0, 1.6, 3.2), (0, 6, 3.2), 30, 27, 5)),
 (T2, SUE, "J", cam((-.8, -5.8, 4.8), (.2, -5.2, 4.6), (0, .8, 2.7), (0, .9, 2.8), 32, 33, 3)),
 (SUE, T3, "J", cam((1.4, -5.8, 3.4), (.4, -5.4, 3.6), (0, 1.2, 3.7), (0, 1.2, 3.8), 32, 33, 3)),
 (T3, T4, "J", cam((-.6, -2.8, 3.3), (-1.0, -2.1, 3.3), (-1.3, 2.3, 3.0), (-1.35, 2.3, 3.0), 34, 36, 2)),
 (T4, T5, "J", cam((1.2, -2.6, 3.3), (1.4, -2.0, 3.3), (1.5, 2.3, 3.05), (1.5, 2.3, 3.1), 34, 36, 2)),
 (T5, T6, "J", cam((0, -5.4, 3.2), (0, -4.8, 3.3), (0, 1.8, 2.9), (0, 1.8, 3.0), 32, 33, 3)),
 (T6, AHO, "P", cam((-.8, -8.4, 2.8), (-.2, -7.6, 3.0), (0, .4, 3.5), (0, .4, 3.7), 32, 33, 3.4)),
 (AHO, T7, "P", cam((2.8, -3.8, 3.4), (2.4, -3.1, 3.3), (.6, 1.0, 2.8), (.8, 1.0, 2.75), 33, 35, 2.2)),
 (T7, MAN, "N", cam((-3.2, -7.2, 3.6), (-1.6, -6.6, 3.5), (0, 1.6, 3.0), (0, 1.6, 3.1), 31, 32, 3.4)),
 (MAN, MAL, "N", cam((.4, -4.4, 2.8), (.1, -3.8, 2.9), (0, 1.3, 2.9), (0, 1.3, 3.0), 33, 34, 2.2)),
 (MAL, T8, "N", cam((.8, -8.6, 3.6), (0, -7.6, 3.8), (-.1, 1.4, 3.7), (-.1, 1.4, 3.8), 30, 31, 3.4)),
 (T8, T8 + 1.1, "N", cam((.8, -5.8, 3.0), (1.2, -5.2, 3.1), (1.4, -.6, 2.95), (1.45, -.6, 3.0), 33, 35, 2.2)),
 (T8 + 1.1, T9, "F", cam((-.8, -7.4, 3.2), (.2, -6.4, 3.0), (0, 2, 2.6), (0, 2, 2.6), 29, 30, 4)),
 (T9, T10, "N", cam((-.4, -3.4, 2.7), (0, -2.7, 2.9), (0, 1.3, 2.9), (0, 1.3, 3.0), 34, 36, 2)),
 (T10, T11, "F", cam((1.4, -5.6, 3.0), (1.1, -4.9, 3.0), (.8, -.5, 2.85), (.9, -.5, 2.9), 33, 34, 2.2)),
 (T11, T12, "F", cam((0, -8.8, 3.2), (0, -7.4, 3.4), (0, 2, 2.9), (0, 2, 2.9), 29, 29, 5)),
 (T12, PID, "P", cam((-1.8, -5.4, 3.2), (-1.0, -4.8, 3.3), (0, 1.0, 3.0), (0, 1.0, 3.0), 32, 33, 2.6)),
 (PID, T13, "P", cam((.8, -8.4, 3.0), (.2, -7.6, 3.3), (0, .6, 3.6), (0, .6, 3.8), 32, 33, 3)),
 (T13, PASO[4], "P", cam((-.8, -9.0, 3.2), (.2, -8.2, 3.5), (0, .6, 3.8), (0, .6, 4.0), 32, 32, 4)),
 (PASO[4], T14, "P", cam((1.6, -8.0, 2.6), (0, -9.8, 4.6), (0, .6, 3.9), (0, .6, 4.1), 31, 30, 4)),
 (T14, T15, "P", cam((1.0, -4.8, 3.5), (1.2, -4.1, 3.5), (1.3, .1, 3.45), (1.35, .1, 3.5), 34, 36, 2)),
 (T15, T16, "P", cam((-1.0, -4.4, 3.5), (-1.2, -3.6, 3.5), (-1.35, 0, 3.35), (-1.35, 0, 3.4), 35, 37, 1.9)),
 (T16, T17, "S", cam((-4.6, -8.4, 4.4), (3.4, -9.4, 3.2), (0, .6, 2.9), (.3, .6, 3.2), 31, 30, 6)),
 (T17, FIN + 9, "S", cam((0, -13.8, 3.0), (0, -12.6, 3.3), (0, 0, 3.0), (0, 0, 3.05), 33, 34, 4, out)),
]
