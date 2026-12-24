# Por qué los marcianos corren más. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; COR = kw(0, "corren", -.3); NAD = kw(0, "nadie", -.2); SOL = kw(1, "solo", -.4); UNH = kw(1, "un", -.1); CIN = kw(2, "cincuenta", -.2); PUE = kw(3, "puedo", -.35); PAS = kw(4, "pasitos", -.35); UNO = kw(4, "uno", -.2); TUM = kw(5, "tumbas", -.35); QUI = kw(5, "quitas", -.35); LIG = kw(6, "ligera", -.35); VAN = kw(7, "van", -.1); ULT = kw(7, "último", -.3); VUE = kw(7, "vuela", -.3); NO_ = kw(9, "no", -.12); DIF = kw(10, "difíciles", -.45)
TIPO.update(nin=dict(ropa="#ff8a3a", ropa2="#ffffff", pant="#2f3a70", pelo="#1c1410", piel="#f2c79b", zap="#ffffff", corte="coletas"), cre=dict(ropa="#5a7ac8", ropa2="#ffffff", pant="#3a3f50", pelo="#14141c", piel="#f0c49a", zap="#15151b", corte="lado", gafas2=1))
CM = ("#8af05a", "#5fe0ff", "#ff7ac8", "#ffd23f", "#c08aff")
def canon(g, s=1.0): v = vac((0, 0, -60), g); v.scale = (s,) * 3; caja((2.2, 1.4, .8), (0, 0, .5), mat("#e8ecf4", .3, .2), v, .2); cil(.42, .7, (0, 0, 1.2), mat("#3a8ae8", .3), v); cil(.17, 1.0, (0, 0, 1.9), mat("#c8ccd8", .2, .8), v); [cil(.3, 1.5, (x, 0, .3), mat("#23283c", .7), v, (90, 0, 0)) for x in (-.8, 0, .8)]; return v

# ================= A y F. El campo de batalla =================
A_ = vac((0, 0, 0)); fon(A_, "x_noche", em=.95, y=60, w=170, h=130, z=36); estrellas(A_, 70, 24, (12, 34), (50, 56)); caja((60, 60, .4), (0, 16, -.2), mat("#4a2f8a", .5), A_, 0); [caja((60, .06, .02), (0, -4 + 2.4 * k, .01), mat("#8a6af0", .4, 0, 1.2), A_, 0) for k in range(14)]; [caja((.06, 60, .02), (-12 + 2.4 * k, 16, .01), mat("#8a6af0", .4, 0, 1.2), A_, 0) for k in range(11)]; mzA = [Marciano(A_, CM[(i // 5) % 5], 1.12) for i in range(25)]; nA = Pj("nin", A_, (-1.15, -2.0, 0), 180, .92); nA.voz = None; caA = canon(A_, .8); lsA = [caja((.12, .12, 1.0), (0, 0, -60), mat("#fff0a0", .2, 0, 14), A_, 0, seg=1) for _ in range(5)]; hmA = [humo(A_, 12, c, .26, 2) for c in CM]; luz("AREA", (-5, -9, 8), 760, "#ffe0f0", 5, A_, (0, 0, 2)); luz("AREA", (7, -5, 6), 480, "#80a8ff", 5, A_, (0, 2, 2)); luz("AREA", (0, 10, 10), 700, "#c080ff", 6, A_, (0, 2, 0)); ufA = Marciano(A_, "#ff5a7a", 1.25); esA = [bola(.09, (0, 0, -60), mat("#ff9ab0", .2, 0, 7), A_) for _ in range(26)]; sU = letrero(A_, "x_uno", 4.4, 1.45, "#ffffff"); lgA = luz("POINT", (0, 0, 3), 0, "#fff0a0", .4, A_)
nA.poses = [(-9, "senala", 0), (COR + .2, "manos_arriba", .12), (Z[7] - .02, "apunta", 0), (ULT, "manos_arriba", .1), (Z[8] - .02, "corre", 0)]; nA.emos = [(-9, "enfado", 0), (COR + .2, "susto", .1), (Z[7] - .02, "pillo", 0), (ULT, "susto", .1)]; nA.giros = [(-9, 180, 0), (COR + .15, 24, .2), (Z[7] - .02, 180, 0), (ULT, 30, .2), (Z[8] - .02, 0, 0)]; nA.anda = [(Z[8] - .02, Z[9], 7)]
MUER = [(.06 + .42 * k, i) for k, i in enumerate((2, 8, 4, 11, 0, 7, 13, 3, 9))]
def actA(t):
    nA.pon(t); i7 = t >= Z[7] - .02; i8 = t >= Z[8] - .02; vivos = {}; lgA.data.energy = 0
    if not i7:
        for T0, i in MUER: vivos[i] = T0
        n = sum(t > T0 for T0, _ in MUER); fase = .8 * t + sum(max(0, t - T0) * .34 for T0, _ in MUER); des = 2.2 * math.sin(fase * 1.15)
        for i, q in enumerate(mzA):
            c, f = i % 5, i // 5; T0 = vivos.get(i, 1e9); q.pon(t, (-3.4 + 1.7 * c + des, 4.6 + 1.9 * f - .5 * fase, .75 * f + 1.0 + .35 * abs(math.sin(fase * 5 + c))), fase * 3 + c, 0, 1) if t < T0 + .05 else q.pon(t, (0, 0, -60))
        caA.location = (1.7, -.4, 0); caA.rotation_euler = (R(-24), 0, 0)
        for k, (T0, i) in enumerate(MUER[:9]):
            o = lsA[k % 5]; u = (t - T0 + .2) / .25; c, f = i % 5, i // 5
            if 0 < u < 1.05: B = Vector((-3.4 + 1.7 * c + des, 4.6 + 1.9 * f - .5 * fase, .75 * f + 1.7)); A = Vector((1.7, -1.0, 2.3)); d = B - A; o.location = A + d * u; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); lgA.location = o.location; lgA.data.energy = 260
            elif all(not (0 < (t - T1 + .2) / .25 < 1.05) for q_, (T1, _) in enumerate(MUER) if q_ % 5 == k % 5): o.location = (0, 0, -60)
        ks = [k for k, (T0, _) in enumerate(MUER) if t > T0]
        for j, h in enumerate(hmA):
            z_ = [k for k in ks if k % 5 == j]
            if z_: T0, i = MUER[z_[-1]]; c, f = i % 5, i // 5; h(t, T0, (-3.4 + 1.7 * c + des, 4.2 + 1.9 * f - .5 * fase, .75 * f + 1.7), 2.0, .5)
            else: h(t, 1e8, (0, 0, 0))
        ufA.pon(t, (0, 0, -60)); sU.location.z = -60; [setattr(o.location, "z", -60) for o in esA]; return
    [setattr(o.location, "z", -60) for o in lsA]; [h(t, 1e8, (0, 0, 0)) for h in hmA]; quedan = 10 if t < VAN else 5 if t < ULT else 0; fase = (t - Z[7]) * (1.6 if t < VAN else 3.4)
    for i, q in enumerate(mzA): c, f = i % 5, i // 5; q.pon(t, (-3.2 + 1.6 * c + 2.4 * math.sin(fase * 1.4 + f), 5.5 + 1.9 * f - .5 * fase, .8 + .6 * f + .4 * abs(math.sin(fase * 5 + c))), fase * 3 + c) if i < quedan else q.pon(t, (0, 0, -60))
    caA.location = (1.7, -.4, 0) if not i8 else (0, 0, -60); k = t - ULT; r_ = 2 + 9 * su((t - VUE) / .5)
    if i8: a = t * 9; p = (2.0 * math.sin(a), -1.7 + 1.5 * math.cos(a), 3.2 + .7 * math.sin(a * .6)); nA.raiz.location.x = .5 * math.sin(t * 6); nA.raiz.location.y = -1.6
    else: a = t * r_ * .75; p = (2.5 * math.sin(a), .6 + 1.4 * math.cos(a * .8), 3.9 + .8 * math.sin(a * 1.6))
    ufA.pon(t, p if k > 0 else (0, 0, -60), t * 9, 0, 1.0, 20 * math.sin(a))
    for i, o in enumerate(esA):
        b = a - .05 * (i + 1) * (1 if i8 else r_ / 9); q_ = (2.0 * math.sin(b), -1.7 + 1.5 * math.cos(b), 3.8 + .7 * math.sin(b * .6)) if i8 else (2.5 * math.sin(b), .6 + 1.4 * math.cos(b * .8), 4.5 + .8 * math.sin(b * 1.6)); o.location = q_ if t > VUE else (0, 0, -60); o.scale = (max(.1, 1 - i / 26),) * 3
    pop(sU, t, ULT, Z[8] - .03, (0, 2.6, 6.9), .95, -4, True)
DECORADOS["A"] = (A_, actA, ("#8a70e0", .3))

# ================= B y G. El taller de Japón =================
B_ = vac((200, 0, 0)); cuarto(B_, 13, 9, 15, matimg("x_tatami", .8, 0, False, (3, 2)), mat("#e8dcc0", .85), zoc="#7a5030"); tres(B_, e=(420, 320, 280), c=("#ffd8a0", "#8fa8ff", "#ff9ac0")); caja((6.4, .2, 6.6), (0, 4.4, 4.2), mat("#7a5030", .6), B_, .04); plano(6.0, 6.2, (0, 4.27, 4.2), matimg("x_japon", .5, .9), B_); [caja((.18, .16, 6.4), (x, 4.2, 4.2), mat("#7a5030", .6), B_, .02) for x in (-3, 0, 3)]; [plano(3.0, 7.4, (x, 4.24, 3.7), matimg("x_shoji", .8, .25), B_) for x in (-4.9, 4.9)]; mesa(B_, (0, -.2, 0), 4.6, 1.6, 1.62, "#5a3420"); lnB = vac((-2.4, .6, 8.2), B_); bola(.75, (0, 0, 0), mat("#ffb070", .7, 0, 2.6), lnB, (1, 1, 1.15)); cil(.3, .1, (0, 0, .85), mat("#23182e"), lnB); lnB2 = luz("POINT", (-2.4, .4, 7.4), 200, "#ffb070", .5, B_); cB = Pj("cre", B_, (0, 1.4, .1), 0, 1.0); cB.voz = "J"; plB = vac((0, -.35, 1.74), B_); caja((1.7, 1.1, .1), (0, 0, 0), mat("#2a8a5a", .5), plB, .02); [caja((.3, .22, .14), (-.6 + .4 * (k % 4), -.3 + .3 * (k // 4), .1), mat("#16171d", .4), plB, .02) for k in range(12)]; soB = vac((0, 0, 0), cB.mano["d"]); cil(.07, .6, (0, 0, -.4), mat("#ffb03a", .4), soB); cil(.03, .4, (0, 0, -.9), mat("#d8dce8", .2, .9), soB); chB = [bola(.05, (0, 0, -60), mat("#ffe08a", .2, 0, 10), B_) for _ in range(20)]; mqB = Maquina(B_, .98); s78 = letrero(B_, "x_1978", 2.6, 1.23, "#161828"); sSo = letrero(B_, "x_solo", 2.9, 1.06, "#ffffff"); s55 = letrero(B_, "x_55", 3.5, 1.34, "#161828"); sAs = letrero(B_, "x_asi", 3.0, .99, "#ffffff")
cB.poses = [(-9, "come", 0), (Z[2] - .02, "sent_explica", 0), (CIN, "sent_arriba", .15), (Z[9] - .02, "ofrece", 0), (NO_ + .1, "jarras", .2)]; cB.emos = [(-9, "serio", 0), (Z[2] - .02, "feliz", 0), (Z[9] - .02, "serio", 0), (NO_ + .3, "pillo", .15)]; cB.sitio = [(-9, (0, 1.4, .1), 0), (Z[9] - .02, (-1.4, -.6, 0), 0)]; cB.giros = [(-9, 0, 0), (Z[9] - .02, 50, 0), (NO_ + .1, 0, .2)]
mzB = [Marciano(B_, CM[i % 5], .5) for i in range(16)]; mesB = [o for o in B_.children if abs(o.location.x) < .01 and abs(o.location.y + .2) < .01 and abs(o.location.z) < .01]
def actB(t):
    i9 = t >= Z[9] - .02; cB.pon(t); [q.pon(t, ((-2.05 + .59 * i, -.62, 1.62 + .22 * abs(math.sin(t * 8 + i))) if i < 8 else (-2.7 + .77 * (i - 8), 3.9, 1.5 + .85 * (i % 2) + .3 * abs(math.sin(t * 8 + i)))), t * 5 + i, 0, back(cl((t - CIN - .1 * (i % 8) - .12 * (i // 8)) / .22))) if Z[2] < t < Z[3] and t > CIN + .1 * (i % 8) + .12 * (i // 8) else q.pon(t, (0, 0, -60)) for i, q in enumerate(mzB)]; [setattr(o.location, "z", -60 if i9 else 0) for o in mesB]; plB.location.z = 1.74 if not i9 else -60; lnB.rotation_euler = (0, R(5 * math.sin(t * 1.7)), 0)
    for i, o in enumerate(chB): v = (t * 2.6 + i * .618) % 1; o.location = (.3 + 1.0 * math.sin(i * 2.4) * v, -.4 - .5 * v, 1.95 + 1.3 * v - 2.2 * v * v) if t < Z[2] and math.sin(t * 7) > -.3 else (0, 0, -60)
    if i9: mqB.pon(t, (1.35, .5, 0), -16, 0, (10, 14, 20), (10, 14, 20), "recta" if t < NO_ else "risa", 0, 9, -.8, 0)
    else: mqB.pon(t, (0, 0, -60))
    pop(s78, t, Z[1] + .05, UNH, (0, .6, 6.6), .95, -4, True); pop(sSo, t, SOL, Z[2] - .03, (0, .8, 5.9), .72, 4, True); pop(s55, t, CIN, Z[3] - .03, (0, .6, 6.5), .95, -4, True); pop(sAs, t, NO_ + .3, 1e9, (0, .6, 6.7), .95, 4, True)
DECORADOS["B"] = (B_, actB, ("#d8b0d0", .28))

# ================= C. La máquina ahogada =================
C_ = vac((400, 0, 0)); fon(C_, None, "#1f7a6a", .75, y=30, w=150, h=120, z=30); caja((60, 40, .4), (0, 12, -.2), mat("#2a9a84", .6), C_, 0); mqC = Maquina(C_, 1.0); bdC = vac((0, 0, 0), C_); caja((4.6, 3.0, .16), (0, 0, 0), mat("#a5643a", .5), bdC, .06); mzC = [Marciano(bdC, CM[i % 5], .5) for i in range(55)]; filC = [Marciano(C_, CM[i % 5], .8) for i in range(7)]; suC = [bola(.08, (0, 0, -60), mat("#bfeaff", .1, 0, 1.0), C_) for _ in range(12)]; sUf = letrero(C_, "x_ufa", 3.2, 1.17, "#161828"); pesC = [vac((0, 0, -60), C_) for _ in range(5)]; [(cil(.85, .34, (0, 0, 0), mat("#3a3f50", .4, .5), v, (90, 0, 0)), cil(.3, .4, (0, 0, 0), mat("#c8ccd8", .3, .7), v, (90, 0, 0)), letra("11", .5, mat("#ffffff", .4), v, (0, -.2, .0))) for v in pesC]; hmC = humo(C_, 18, "#d8fff0", .3); flC = [corazon(C_, .22, c) for c in ("#ff7ac8", "#ffd23f", "#5fe0ff") * 4]; luz("AREA", (-6, -8, 9), 1000, "#fff4e0", 5, C_, (0, 0, 2)); luz("AREA", (7, -6, 6), 480, "#a0d8ff", 5, C_, (0, 0, 2)); luz("AREA", (0, 9, 10), 650, "#c0ffe0", 5, C_, (0, 0, 2)); pfC = [luz("SPOT", (x, -3, 9), 0, c, .3, C_, (0, 0, 1), 40) for x, c in ((-3, "#ff7ac8"), (3, "#ffd23f"))]
_fl = [c.v if hasattr(c, "v") else c for c in flC]; CAEP = [Z[5] + .5, TUM - .05, TUM + .45, QUI - .05, QUI + .35]
def actC(t):
    i3 = t < Z[4] - .02; i4 = Z[4] - .02 <= t < Z[5] - .02; i5 = Z[5] - .02 <= t < Z[6] - .02; i6 = t >= Z[6] - .02; tm = .05 * math.sin(t * 47)
    if i3:
        ap = .92 - .05 * abs(math.sin(t * 5)); mqC.pon(t, (tm, 0, 0), 0, .25, (6, 158, 6), (6, 158, 6), "o" if t > PUE else "recta", 0, 7, 0, .8, True, ap); bdC.location = (tm * 2, 0, 4.72 * ap + .06); bdC.rotation_euler = (R(3 * math.sin(t * 9)), R(5 * math.sin(t * 7)), 0)
        for i, q in enumerate(mzC): f = i // 20; c = i - 20 * f; q.pon(t, (-1.95 + .98 * (c % 5) + .2 * f, -1.05 + .7 * (c // 5), .08 + .52 * f + .06 * abs(math.sin(t * 9 + i))), t * 3 + i)
    else: bdC.location = (0, 0, -60)
    for i, o in enumerate(suC): u = (t * 1.8 + i / 12) % 1; o.location = ((-1) ** i * (1.0 + 1.0 * u), -.8, 3.4 + 1.2 * u - 2.4 * u * u) if i3 or i4 or (i5 and t < TUM) else (0, 0, -60)
    if i4:
        ciclo = .34 if t < PAS else .26; k = t - Z[4]; n = int(k / ciclo); u = (k / ciclo) % 1; act_ = n % 7; mx = -3.3 + 1.1 * act_ + 1.1 * su(u); [setattr(o.location, "x", o.location.x + mx - .2) for o in suC]; [setattr(o.location, "y", 1.2) for o in suC]; mqC.pon(t, (mx - .2, 1.5, 0), 0, .8, (62, 0, 10), (62, 0, 10), "recta", 12, 10, 0, -.8)
        for i, q in enumerate(filC): vuelta = n // 7 + (1 if i < act_ else 0); q.pon(t, (-3.3 + 1.1 * i + .16 * vuelta + (.16 * su(u) if i == act_ else 0), -.5, .3 * math.sin(u * math.pi) * (i == act_)), u if i == act_ else 0)
    else: [q.pon(t, (0, 0, -60)) for q in filC]
    n5 = sum(t > T0 for T0 in CAEP)
    for j, v in enumerate(pesC):
        T0 = CAEP[j]; k = t - T0
        if not i5: v.location = (0, 0, -60); continue
        lad = -1 if j % 2 else 1; z0 = 4.7 + .42 * (4 - j); v.rotation_euler = (R(90), 0, 0) if k < 0 else (R(90 - 90 * su(k / .4)), R(lad * 300 * min(k, .8)), 0); v.location = (tm, 0, z0 * (.9 + .02 * n5)) if k < 0 else (lad * 4.6 * min(k, .9), -.8 * min(k, .9), max(.85, z0 + 2.2 * k - 9.8 * k * k))
    if i5: ap = .82 + .045 * n5; mqC.pon(t, (tm * (5 - n5) / 5, 0, 0), 0, 0, (6, 158 if n5 < 5 else 120, 6), (6, 158 if n5 < 5 else 120, 6), "recta" if n5 < 3 else "risa", 0, 9, 0, .8 if n5 < 4 else 0, False, ap)
    [setattr(l.data, "energy", 1300 * i6 * (.5 + .5 * abs(math.sin(t * 7 + i * 1.5)))) for i, l in enumerate(pfC)]
    if i6: k = t - Z[6]; gi = 360 * su((t - LIG) / .6); mqC.pon(t, (.7 * math.sin(k * 5), 0, 1.1 * abs(math.sin(k * 6.3))), gi, 1, (10, 120 + 30 * math.sin(k * 12), 10), (10, 120 - 30 * math.sin(k * 12), 10), "risa", 0, 12, 0, 0, True, 1.0 + .06 * math.sin(k * 12.6))
    for i, o in enumerate(_fl): u = (t * .8 + i * .618) % 1; o.location = (3.0 * math.sin(i * i * 1.37), 1.0, .5 + 5.5 * u) if i6 else (0, 0, -60)
    pop(sUf, t, UNO, Z[5] - .03, (0, .8, 6.2), .95, -4, True); hmC(t, 1e8, (0, 0, 0)) if t < CAEP[0] else hmC(t, max(T0 for T0 in CAEP if t > T0) + .45, ((4.0 if n5 % 2 else -4.0), -.6, .3), 1.8, .5)
DECORADOS["C"] = (C_, actC, ("#c0f0e0", .38))

# ================= K. Los recreativos =================
K_ = hab(600, "#5a2a8a", "suelo_osc", 13, 9, 17, "#5fe0ff", luces=dict(e=(560, 420, 340), c=("#ffe8f8", "#7fb0ff", "#ff80d0"))); mqK = [Maquina(K_, .95, c) for c in ("#3a8ae8", "#ffb03a")]; jK = juego(K_, 2.7); kP = Pj("cre", K_, (-2.3, -.2, 0), 14, .92); kN = Pj("nin", K_, (2.3, -.1, 0), -14, .86); maK = Marciano(K_, "#ff5a7a", .8); cK = confeti(K_, n=70, cols=list(CM)); sD = letrero(K_, "x_dif", 4.0, 1.32, "#161828"); [cil(.05, 12, (0, 4.3, z), mat(c, .3, 0, 5), K_, (0, 90, 0), bev=0) for z, c in ((9.4, "#ff5ab0"), (9.8, "#5fe0ff"))]
kP.poses = [(-9, "ofrece", 0), (DIF, "manos_arriba", .15)]; kN.poses = [(-9, "saluda", 0), (DIF, "triunfo", .15)]; kP.emos = kN.emos = [(-9, "feliz", 0)]
def actK(t):
    kP.pon(t); kN.pon(t); jK(t, Z[10] + .12, 1e9, (0, .2, .25), .92); [q.pon(t, (x, 3.4, 0), g_, .4, (10, 20 + 90 * (math.sin(t * 7 + i) > 0), 20), (10, 20 + 90 * (math.sin(t * 7 + i) < 0), 20), "risa") for i, (q, x, g_) in enumerate(zip(mqK, (-4.4, 4.4), (16, -16)))]; k = t - Z[10] - .55; v = 4.6 + 2.2 * (t > DIF); h = abs(math.sin(k * v)); maK.pon(t, (.75 * math.sin(k * 1.9), .2, 3.0 + (1.0 + .5 * (t > DIF)) * h) if k > 0 else (0, 0, -60), t * 6, 25 * math.sin(k * 3)); pop(sD, t, DIF, 1e9, (0, 1.8, 6.9), .95, -4, True); cK(t, DIF + .4)
DECORADOS["K"] = (K_, actK, ("#d0b0ff", .32))

PLANOS = [
 (0, COR - .1, "A", cam((-.4, -8.4, 4.9), (.1, -7.8, 4.7), (0, 3, 3.0), (0, 3, 3.0), 23, 24, 8)),
 (COR - .1, NAD - .06, "A", cam((1.8, -7.0, 1.6), (1.2, -6.6, 1.8), (0, 2, 3.0), (0, 2, 3.1), 21, 21, 7)),
 (NAD - .06, Z[1], "A", cam((.6, -7.0, 3.6), (.2, -6.5, 3.6), (-.1, 0, 3.1), (-.1, 0, 3.1), 22, 23, 6)),
 (Z[1], UNH - .06, "B", cam((1.2, -7.0, 4.2), (.6, -6.4, 4.1), (0, 1, 4.0), (0, 1, 4.1), 24, 25, 6)),
 (UNH - .06, Z[2], "B", cam((-1.0, -4.8, 4.4), (-.4, -4.2, 4.3), (0, .6, 3.6), (0, .6, 3.7), 24, 25, 4)),
 (Z[2], Z[3], "B", cam((.8, -5.8, 3.6), (.3, -5.2, 3.6), (0, 1, 3.9), (0, 1, 4.0), 24, 25, 5)),
 (Z[3], PUE - .1, "C", cam((-1.0, -8.6, 2.4), (-.4, -8.0, 2.5), (0, 0, 3.7), (0, 0, 3.7), 23, 24, 6)),
 (PUE - .1, Z[4], "C", cam((.8, -5.8, 2.6), (.3, -5.2, 2.7), (0, 0, 3.2), (0, 0, 3.3), 23, 24, 4)),
 (Z[4], PAS - .1, "C", cam((1.4, -9.0, 3.4), (.6, -8.4, 3.3), (0, 0, 3.0), (0, 0, 3.0), 24, 25, 6)),
 (PAS - .1, Z[5], "C", cam((-2.8, -5.8, 1.5), (-1.6, -5.6, 1.5), (-.4, 0, 2.2), (.4, 0, 2.2), 23, 23, 4)),
 (Z[5], TUM - .1, "C", cam((1.0, -9.0, 2.2), (.5, -8.6, 2.3), (0, 0, 3.6), (0, 0, 3.6), 23, 24, 6)),
 (TUM - .1, Z[6], "C", cam((-1.4, -8.0, 1.6), (-.7, -8.4, 1.9), (0, 0, 3.1), (0, 0, 3.1), 23, 23, 6)),
 (Z[6], Z[7], "C", cam((.4, -8.0, 2.4), (.1, -7.4, 2.5), (0, 0, 2.7), (0, 0, 2.7), 24, 25, 5)),
 (Z[7], VAN - .06, "A", cam((.4, -7.6, 4.4), (.6, -7.2, 4.3), (.2, 3, 2.9), (.2, 3, 2.9), 22, 23, 7)),
 (VAN - .06, ULT - .06, "A", cam((3.0, -4.4, 1.5), (2.4, -3.6, 1.5), (.8, 4, 2.6), (.6, 4, 2.6), 21, 21, 7)),
 (ULT - .06, Z[8], "A", cam((.4, -8.8, 2.8), (.1, -8.4, 2.9), (0, 1, 3.9), (0, 1, 3.9), 23, 23, 7)),
 (Z[8], Z[9], "A", cam((.4, -8.4, 2.4), (.1, -8.0, 2.5), (0, 0, 3.0), (0, 0, 3.0), 24, 25, 6)),
 (Z[9], NO_ - .06, "B", cam((-.4, -6.8, 3.2), (-.2, -6.0, 3.2), (0, 0, 3.1), (0, 0, 3.1), 24, 25, 5)),
 (NO_ - .06, Z[10], "B", cam((.9, -7.0, 2.8), (.3, -6.6, 2.9), (0, 0, 3.7), (0, 0, 3.8), 24, 24, 5)),
 (Z[10], DIF - .1, "K", cam((.5, -9.2, 2.9), (.2, -8.8, 2.9), (0, 0, 3.1), (0, 0, 3.1), 27, 28, 5)),
 (DIF - .1, FIN + 9, "K", cam((-.6, -9.8, 2.9), (0, -9.4, 3.0), (0, 0, 3.7), (0, 0, 3.7), 26, 27, 6)),
]
