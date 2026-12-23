# Un millón por no volver a jugar. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["tio"] = dict(ropa="#23262f", ropa2="#1a1c24", pant="#1a1c24", pelo="#c9ccd6", piel="#e6b894", zap="#101014", corbata="#c9a24a", barba="#c9ccd6", corte="lado", ancho=1.22)
TIPO["dani"] = dict(ropa="#8a5cf6", ropa2="#6d42d6", pant="#2b3350", pelo="#2b1c12", piel="#e8b48a", zap="#ffffff", corte="revuelto", capucha=1)
TIPO["danib"] = dict(ropa="#ffffff", ropa2="#ffd23f", pant="#ff7a3c", pelo="#2b1c12", piel="#e8b48a", zap="#ffd23f", corte="revuelto", gafas=1)
Z = [CORTE(i) for i in range(len(FR))]; PIS = kw(2, "piscina", -.2); COC = kw(2, "cochazo", -.15); PUL = kw(3, "tiemblan", -.35); SAL = kw(4, "sale", -.2); FAL = kw(5, "falta", -.2); MAL = kw(7, "maletín", -.2)

# ================= Q. La puerta de casa y el hombre del maletín =================
Q_ = hab(0, "#3f8f8a", "suelo_claro", 13, 10, 17, "#fff1dc", luces=dict(e=(520, 360, 300), c=("#ffe3bd", "#b4c8ff", "#ffd0a0"))); pared_y = 4.9; pQ = puerta(Q_, (0, 4.8, 0), 2.8, 5.2, "#c4523c", 0, "#ffffff"); fq = plano(2.8, 5.2, (0, 4.78, 2.6), matimg("noche", .6, 1.0), Q_); cuadro(Q_, (3.6, 4.86, 6.0), "c_nave", 1.5, 2.1); cuadro(Q_, (-3.6, 4.86, 6.2), "c_robot", 1.5, 2.1); planta(Q_, (4.6, 3.6, 0), 1.6); per_ = vac((-4.3, 3.6, 0), Q_); cil(.08, 5, (0, 0, 2.5), mat("#5a3420", .5), per_); [caja((.7, .1, .1), (0, 0, 4.7 - k * .3), mat("#5a3420", .5), per_, .03, (0, 0, k * 50)) for k in range(3)]; caja((.9, .5, 1.6), (.2, 0, 3.8), tela("#e0a030", .8, 12), per_, .16); caja((5, 2.6, .05), (0, 1.0, .03), tela("#d8604a", .9, 8), Q_, .01)
qJ = Pj("tio", Q_, (0, 2.0, 0), 0, 1.06); qJ.voz = "J"; qH = Pj("dani", Q_, (-1.4, -.9, 0), 0); qH.voz = "H"; mq = maletin(Q_, (0, .55, 2.05), .95); con = vac((0, -.36, .1), qH.mano["i"]); caja((1.0, .04, 1.3), (0, .02, 0), mat("#ffffff", .5), con, .01); plano(.96, 1.26, (0, -.01, 0), matimg("x_contrato", .5), con); bol = vac((0, -.3, 0), qH.mano["d"], (-30, 0, 0)); cil(.05, .7, (0, 0, .1), mat("#2f6bff", .3), bol); man = mando(Q_, (0, 0, -60), (90, 0, 0), "#f2f3f7", 1.5); abQ = letrasAB(Q_, 2.1)
qJ.poses = [(-9, "ofrece", 0), (kw(0, "pero", -.1), "explica", .25), (Z[7], "ofrece", 0), (MAL, "explica", .25), (TQ, "cruza", 0)]; qJ.emos = [(-9, "pillo", 0), (Z[7], "pillo", 0)]; qJ.mira = [(-9, (0, 0), 0)]; qJ.parpadea = True
qH.poses = [(-9, "manos_arriba", 0), (Z[1] + .15, "saluda", .2), (Z[6], "pie", 0), (Z[7], "manos_arriba", 0), (TQ, "explica", 0)]; qH.emos = [(-9, "feliz", 0), (Z[1], "fijo", 0), (Z[6], "susto", 0), (TQ, "nervio", 0)]; qH.sitio = [(-9, (0, -.9, 0), 0), (Z[6], (-1.2, -1.4, 0), 0), (TQ, (0, -.7, 0), 0)]; qH.giros = [(-9, 0, 0), (Z[6], 172, 0), (TQ, 0, 0)]; qH.salta = [(Z[1] + .1, .5, .4), (Z[1] + .6, .5, .4)]; duda(qH)
def actQ(t):
    qJ.pon(t); qH.pon(t); a = t < Z[1]; b = Z[1] <= t < Z[2]; c = Z[6] <= t < TA; d = t >= TQ
    pQ(96 * su((t - Z[6] - .5) / .5) if c and t < Z[7] else 96 if (a or c or d) else 0); mq(100 * su((t - .15) / .5) if a else 100 if b else 0 if c else 100); mq.v.location = (0, .25, 1.45 - .75 * su((t - kw(0, 'pero', -.35)) / .35)) if a else (0, 0, -60) if b else (.9, .2, 1.2) if c and t >= Z[7] else (-1.35, -1.25, 1.35) if d else (0, 0, -60); mq.v.scale = (.95,) * 3 if not d else (.62,) * 3
    if d: mq.v.location.z = 1.2; man.location = (1.35, -1.4, 1.75 + .1 * math.sin(t * 2.4)); man.rotation_euler = (R(0), R(10 * math.sin(t * 1.7)), R(14 * math.sin(t * 1.3)))
    else: man.location.z = -60
    ver(con, b); ver(bol, b); qJ.raiz.location = (0, 2.0, 0) if a else (0, 3.0, 0) if not d else (0, 3.0, -60)
    if a: qH.raiz.location.z = -60
    if c and t < Z[6] + .5: qJ.raiz.location.z = -60
    if b: qJ.raiz.location.z = -60
    abQ(t, TQ, TQ + .16, 1e9, (-2.1, 2.2, 5.2), (2.1, 2.2, 5.2), TQ + .8)
DECORADOS["Q"] = (Q_, actQ, ("#ffe0c0", .34))

# ================= L. Lujo: piscina y cochazo =================
L_ = vac((200, 0, 0)); fon(L_, "dia", em=1.05, y=46, w=80, h=100, z=30); caja((60, 50, .3), (0, 12, -.15), mat("#f0dcb8", .7), L_, 0); caja((9, 7, .12), (0, 2.4, .02), mat("#ffffff", .3), L_, .04); ag = caja((8.2, 6.2, .1), (0, 2.4, .05), mat("#35c4ea", .05, 0, .28), L_, .02); vill = vac((0, 13, 0), L_); caja((15, 5, 4.4), (0, 2, 2.2), mat("#ffffff", .5), vill, .1); caja((9, 5, 3.6), (2.5, 2.4, 6.2), mat("#ffffff", .5), vill, .1); [caja((3.2, .2, 2.6), (x, -.55, 2.2), mat("#8fd0f4", .06, .1, .15), vill, .04) for x in (-5, -1.4, 2.2, 5.8)]; [caja((3.4, .2, 2.0), (x, -.15, 6.2), mat("#8fd0f4", .06, .1, .15), vill, .04) for x in (.6, 4.6)]
def palmera(x, y, s=1.0): v = vac((x, y, 0), L_); v.scale = (s,) * 3; [cil(.26 - .02 * k, .9, (.05 * k * k * .3, 0, .45 + .8 * k), mat("#a5744a", .8), v, (0, 4 * k, 0)) for k in range(7)]; [caja((.5, 2.8, .1), (.55 + math.sin(R(a)) * 1.1, math.cos(R(a)) * 1.1, 5.6), tela("#3f9d5a", .8, 6), v, .04, (-24 * 1, 0, -a)) for a in range(0, 360, 51)]
palmera(-5.6, 8); palmera(6.0, 9, 1.1); flo = vac((0, 2.0, .3), L_); [bola(.42, (math.cos(k * .6) * 1.35, math.sin(k * .6) * 1.35, 0), mat("#ff7ab0" if k % 2 else "#ffffff", .25), flo) for k in range(11)]; [cil(.2, .5, (0, 1.4 - .12 * k, .4 + .42 * k), mat("#ff7ab0", .25), flo, (14, 0, 0)) for k in range(4)]; bola(.36, (0, .8, 2.1), mat("#ff7ab0", .25), flo); cil(.13, .4, (0, .45, 2.05), mat("#ffb03f", .3), flo, (90, 0, 0), r2=.05)
lH = Pj("danib", L_, (0, 1.7, -.1), 0, .92); lC = coche(L_, (0, 0, -60), "#ffb52e", 26, 1.1); lH2 = Pj("danib", L_, (0, 0, -60), 0, .95); s1 = letrero(L_, "x_sem1", 2.4, 1.13, "#30a0d8"); bL = lluvia(L_, lambda k: billete(L_), 34, (-4.4, 4.4), (-2, 6), (0, 9), 2.6, 3.6); luz("AREA", (-7, -9, 11), 1900, "#fff0d2", 6, L_, (0, 1, 2)); luz("AREA", (8, -7, 7), 900, "#bfe0ff", 6, L_, (0, 1, 2)); luz("AREA", (0, 9, 12), 1200, "#fff0c0", 6, L_, (0, 4, 1))
vas = vac((0, -.3, -.1), lH.mano["d"]); cil(.16, .4, (0, 0, .1), mat("#ff8a3c", .1), vas, r2=.22); cil(.02, .7, (.06, 0, .4), mat("#ffffff", .4), vas, (0, 14, 0), bev=0); cil(.2, .03, (.16, 0, .42), mat("#ffd23f", .4), vas, (90, 0, 0))
lH.poses = [(-9, "sent_mano", 0), (PIS + .7, "sent_explica", .3)]; lH.emos = [(-9, "feliz", 0)]; lH2.poses = [(-9, "saluda", 0), (COC + .5, "triunfo", .25)]; lH2.emos = [(-9, "feliz", 0)]
def actL(t):
    p = t < COC; lH.pon(t); lH2.pon(t); bL(t); z = .12 * math.sin(t * 2.2); flo.location.z = (.3 + z) if p else -60; lH.raiz.location = (.0, 1.7, -.55 + z) if p else (0, 0, -60); lH.raiz.rotation_euler = (0, R(4 * math.sin(t * 1.6)), R(10 * math.sin(t * .8))); flo.rotation_euler = (0, R(4 * math.sin(t * 1.6)), R(10 * math.sin(t * .8)))
    k = out((t - COC + .1) / .8); lC.location = (1.0 + 7 * (1 - k), -.4 + 4 * (1 - k), 0) if not p else (0, 0, -60); lH2.raiz.location.x = -1.75; lH2.raiz.location.y = -.6; lH2.raiz.location.z += 60 if not p else 0; pop(s1, t, Z[2] + .08, COC - .05, (0, 1.4, 5.3), .9, -5)
DECORADOS["L"] = (L_, actL, ("#d8f0ff", .5))

# ================= B. La butaca: los pulgares solos =================
B_ = hab(400, "#5a2f52", "suelo_osc", 12, 9, 17, "#e0b45a", noche=True); [caja((.16, .1, 9), (x, 4.4, 6.0), mat("#e0b45a", .2, .8), B_, .03) for x in (-5.4, -2.8, 2.8, 5.4)]; cuadro(B_, (0, 4.4, 7.0), "x_contrato", 1.7, 2.2, "#ffd23f"); bt = vac((0, 1.0, 0), B_); m_ = tela("#b8860f", .8, 12); caja((2.5, 1.7, .7), (0, 0, .7), m_, bt, .22); caja((2.5, .6, 2.9), (0, .8, 1.9), m_, bt, .24); [caja((.55, 1.8, 1.4), (x * 1.4, 0, .9), m_, bt, .2) for x in (-1, 1)]; lampara(B_, (3.6, 2.2, 0), "#ffb866", 130); [fajo(B_, (-3.4 + .5 * (k % 3), 1.8 + .4 * (k // 3 % 2), .12 + .21 * (k // 6)), (0, 0, 12 * k), 1.0) for k in range(30)]
bH = Pj("dani", B_, (0, .7, .08), 0); bH.poses = [(-9, "sent_mando", 0)]; bH.emos = [(-9, "nervio", 0), (PUL + 1.0, "pena", .3)]; bH.mira = [(-9, (0, -.7), 0), (PUL + 1.0, (0, .1), .3)]; bH.tiembla = [(Z[3], Z[4], 1.2)]; pul = [caja((.16, .3, .18), (x * .06, -.24, .12), bH.papa, bH.mano[l], .07) for l, x in (("i", 1), ("d", -1))]; s3 = letrero(B_, "x_sem3", 2.4, 1.13, "#d63c3c"); on = [cil(.012, .3, (0, 0, -60), mat("#ffffff", .4, 0, 2.5), B_, bev=0) for _ in range(8)]
def actB(t):
    bH.pon(t)
    for i, q in enumerate(pul): q.rotation_euler = (R(20 + 26 * math.sin(t * 38 + i * 2)), R(18 * math.sin(t * 31 + i)), 0)
    pop(s3, t, Z[3] + .08, PUL, (0, .4, 5.2), .9, 5); k = int(t * 12) % 2
    for i, o in enumerate(on): x = (-1, 1)[i % 2]; o.location = (x * (.98 + .06 * k), -.75, 2.25 + (i // 2) * .13) if t > PUL else (0, 0, -60); o.rotation_euler = (0, R(70 + 14 * (i // 2)) * x, 0); o.scale = (1, 1, .5 + .5 * k)
DECORADOS["B"] = (B_, actB, ("#a888ff", .28))

# ================= G. El cartel del juego, en la calle =================
G_ = vac((600, 0, 0)); fon(G_, "noche", em=1.0, y=40, w=70, h=94, z=30); caja((70, 50, .3), (0, 10, -.15), mat("#3a3f5e", .4), G_, 0); [caja((7, 6, 15), (x, 15, 7.5), mat(c, .8), G_, .1) for x, c in ((-9.5, "#4a3f72"), (9.5, "#3a4a72"))]; [caja((.9, .1, 1.2), (x + a, 11.95, 2.4 + 2.2 * b), mat("#ffd98a", .4, 0, 1.7), G_, .03) for x in (-9.5, 9.5) for a in (-2, 0, 2) for b in range(6)]; pan = vac((0, 9.5, 7.4), G_); caja((11.2, .6, 7.4), (0, .34, 0), mat("#16181f", .3), pan, .12); plano(10.8, 6.95, (0, 0, 0), matimg("x_juego", .3, 1.25), pan); [cil(.24, 7, (x, .5, -6), mat("#2b2d3a", .4, .5), pan) for x in (-3.6, 3.6)]; ya = vac((0, 8.9, 3.0), G_); caja((7.4, .2, 1.95), (0, .12, 0), mat("#ffffff", .4), ya, .08); plano(7.1, 1.84, (0, 0, 0), matimg("x_ya", .4, .8), ya)
gen = [Pj(k, G_, (x, y, 0), 180 + g, .9) for k, x, y, g in (("fan1", -3.4, 4.2, 10), ("fan2", -1.7, 5.0, 4), ("fan3", 1.8, 5.0, -4), ("fan4", 3.5, 4.2, -10), ("poli2", 0, 5.8, 0))]; fiesta(gen, 0, 99, .7); gH = Pj("dani", G_, (0, -.4, 0), 0); gH.poses = [(-9, "manos_arriba", 0), (SAL + 1.6, "apenado", .5)]; gH.emos = [(-9, "susto", 0), (SAL + 1.6, "pena", .3)]; gH.giros = [(-9, 180, 0), (SAL + .9, 0, .4)]; gH.mira = [(-9, (0, .5), 0), (SAL + 1.6, (0, -.2), .4)]; cG = confeti(G_, (-6, 6), (0, 8), 90, 11); s100 = letrero(G_, "x_dia100", 2.6, 1.23, "#ffffff")
def actG(t): [q.pon(t) for q in gen + [gH]]; cG(t, Z[4] - 1); pop(s100, t, Z[4] + .06, SAL + .75, (0, -1.4, 6.35), .8, -4, True); pan.scale = (1 + .012 * math.sin(t * 5),) * 3
DECORADOS["G"] = (G_, actG, ("#7f88e8", .34)); luz("AREA", (-6, -7, 8), 640, "#ffd9b0", 5, G_, (0, 0, 2.4)); luz("AREA", (6, -6, 6), 420, "#8f9cff", 5, G_, (0, 0, 2.4)); luz("AREA", (0, 8.4, 7), 900, "#c89aff", 7, G_, (0, 2, 2))

# ================= A. El sofá de los amigos: falta uno =================
A_ = hab(800, "#2f4f8f", "suelo_osc", 13, 10, 17, "#ff8a5c", luces=dict(e=(420, 330, 260), c=("#c8e4ff", "#ff9ad0", "#7fb0ff"))); [caja((.14, .1, 7), (x, 4.86, 6.2), mat(c, .3, 0, 4), A_, .04) for x, c in ((-5.2, "#ff4fa0"), (5.2, "#4fd0ff"))]; cuadro(A_, (-2.6, 4.86, 6.8), "c_nave", 1.7, 2.3); cuadro(A_, (2.6, 4.86, 6.8), "c_robot", 1.7, 2.3); sofa(A_, (0, 1.6, 0), 0, "#e8604a", 6.6); fo_ = luz("SPOT", (0, -.6, 8.4), 0, "#ffe9b0", .3, A_, (0, .9, 1.2), 26); tl = luz("AREA", (0, -5.6, 2.6), 300, "#7fd0ff", 3.4, A_, (0, 1, 2.2))
ams = [Pj(k, A_, (x, 1.2, .16), -x * 3, .95) for k, x in (("fan1", -2.55), ("fan2", -1.3), ("fan3", 1.3), ("fan4", 2.55))]; aH = Pj("dani", A_, (0, 1.2, -60), 0, .98); md = [mando(q.tr, (0, -.98, .52), (-24, 0, 0), c, .92) for q, c in zip(ams + [aH], ("#f2f3f7", "#2b2d3a", "#ff7a3c", "#4fc3ff", "#ffd23f"))]
for i, q in enumerate(ams): q.poses = [(-9, "sent_mando", 0)] + [(Z[5] + .7 * k + i * .2, ("sent_arriba", "sent_mando")[k % 2], .2) for k in range(3)] + [(FAL + i * .06, "sent_mando", .2)] + [(TB + .5 + .5 * k + i * .1, ("sent_arriba", "sent_mando")[k % 2], .2) for k in range(6)]; q.emos = [(-9, "feliz", 0), (FAL + .15 + i * .05, "pena", .2), (TB, "feliz", 0)]; q.mira = [(-9, (0, 0), 0), (FAL + .1 + i * .05, (-1 if q.base.x > 0 else 1, -.2), .2), (TB, (0, 0), 0)]; q.salta = [(TB + .5 + k * .55 + i * .12, .3, .35) for k in range(5)]
aH.poses = [(-9, "sent_mando", 0), (TB + .6, "sent_arriba", .2), (TB + 1.2, "sent_mando", .2)]; aH.emos = [(-9, "feliz", 0)]; aH.salta = [(TB + .5 + k * .55, .4, .38) for k in range(5)]; hu = vac((0, 0, 0), A_); md2 = mando(A_, (0, 1.0, 1.45), (-70, 0, 0), "#ffd23f", 1.2)
def actA(t): [q.pon(t) for q in ams + [aH]]; b = t >= TB; aH.raiz.location.z = (.16 + (aH.raiz.location.z + 60) - 0) if b else -60; md2.location.z = -60 if b else 1.45; fo_.data.energy = 900 * su((t - FAL) / .3) if not b else 0; tl.data.energy = 300 + 60 * math.sin(t * 13) + 40 * math.sin(t * 29)
DECORADOS["A"] = (A_, actA, ("#8fa8ff", .3))

# ================= T. Solo con el millón =================
T_ = hab(1000, "#4a4f66", "suelo_osc", 13, 10, 17, "#e0b45a", luces=dict(e=(360, 330, 260), c=("#fff0c8", "#a9b8e8", "#ffd98a"))); mt = [fajo(T_, (0, 0, 0), (0, 0, rn.uniform(-20, 20)), 1.5) for _ in range(190)]; k_ = 0
for nivel in range(8):
    n = 9 - nivel
    for q in range(3 * n):
        if k_ < len(mt): mt[k_].location = (rn.uniform(-1, 1) * n * .34, 1.6 + rn.uniform(-1, 1) * n * .2, .16 + .3 * nivel); k_ += 1
tH = Pj("danib", T_, (0, 1.2, 1.55), 0, .92); tH.poses = [(-9, "sent_arriba", 0), (TA + 1.1, "sentado", .6)]; tH.emos = [(-9, "feliz", 0), (TA + 1.1, "pena", .4)]; tH.mira = [(-9, (0, .1), 0), (TA + 1.2, (0, -.3), .4)]; bT = lluvia(T_, lambda k: billete(T_), 50, (-4, 4), (-3, 4), (0, 10), 3.0, 3.4)
def actT(t): tH.pon(t); bT(t)
DECORADOS["T"] = (T_, actT, ("#ffe8b8", .3))

PLANOS = [
 (0, kw(0, "pero", -.1), "Q", cam((.9, -5.2, 4.2), (.4, -4.2, 4.0), (0, 1.4, 3.1), (0, 1.6, 3.1), 32, 33, 3)),
 (kw(0, "pero", -.1), Z[1], "Q", cam((-.5, -2.0, 3.8), (-.1, -1.3, 3.6), (0, 2.0, 3.3), (0, 2.0, 3.35), 33, 36, 2)),
 (Z[1], Z[2], "Q", cam((.7, -5.6, 3.2), (.2, -4.9, 3.2), (0, -.9, 3.1), (0, -.9, 3.2), 32, 34, 2)),
 (Z[2], COC, "L", cam((-1.6, -8.4, 4.4), (-.6, -7.4, 4.0), (0, 2, 3.0), (0, 2, 3.0), 31, 32, 4)),
 (COC, Z[3], "L", cam((-1.0, -8.6, 2.8), (-.4, -7.8, 2.9), (-.3, 0, 2.8), (-.4, 0, 2.8), 30, 31, 4)),
 (Z[3], PUL, "B", cam((.9, -7.0, 3.8), (.4, -6.2, 3.6), (0, .7, 3.1), (0, .7, 3.0), 32, 33, 3)),
 (PUL, Z[4], "B", cam((.3, -3.6, 3.7), (0, -2.8, 3.5), (0, 0, 2.6), (0, 0, 2.6), 33, 36, 2)),
 (Z[4], SAL + .75, "G", cam((-1.0, -9.4, 2.6), (-.3, -8.4, 2.6), (0, 3, 4.6), (0, 4, 5.0), 27, 28, 5)),
 (SAL + .75, Z[5], "G", cam((.6, -5.4, 3.0), (.1, -4.4, 2.9), (0, 0, 3.1), (0, 0, 3.0), 32, 34, 2.4)),
 (Z[5], FAL, "A", cam((-1.4, -7.4, 3.8), (-.6, -6.6, 3.6), (0, 1.2, 2.9), (0, 1.2, 2.9), 29, 30, 4)),
 (FAL, Z[6], "A", cam((.2, -4.8, 4.2), (0, -3.6, 4.0), (0, 1.1, 2.5), (0, 1.1, 2.4), 31, 33, 3)),
 (Z[6], Z[7], "Q", cam((-.4, -6.6, 3.6), (.0, -5.8, 3.6), (.1, 3, 3.1), (.2, 3, 3.1), 31, 32, 3.4)),
 (Z[7], TA, "Q", cam((1.4, -2.6, 3.7), (.8, -1.8, 3.6), (.1, 2.8, 3.0), (.1, 2.8, 3.1), 32, 34, 2.4)),
 (TA, TB, "T", cam((1.2, -6.8, 5.0), (.3, -6.6, 5.2), (0, 1.2, 4.0), (0, 1.2, 4.1), 31, 30, 3)),
 (TB, TQ, "A", cam((-1.6, -7.2, 3.6), (-.3, -6.6, 3.5), (0, 1.2, 3.1), (0, 1.2, 3.1), 29, 30, 4)),
 (TQ, FIN + 9, "Q", cam((.3, -7.6, 3.6), (0, -6.9, 3.5), (0, .4, 3.3), (0, .4, 3.3), 30, 31, 3.4)),
]
