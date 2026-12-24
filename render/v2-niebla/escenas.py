# La niebla que tapaba. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; TAP = kw(0, "tapar", -.35); LAP = TT[0] + [w[1] for w in FR[0]["w"] if w[0].lower().startswith("la")][-1] - .2; UN = kw(1, "un", -.15); PLA = kw(1, "primera", -.2); NOH = kw(2, "no", -.25); APA = kw(3, "aparecen", -.2); GOL = kw(3, "golpe", -.25); ECH = kw(4, "niebla", -.3); PAS = kw(5, "pasa", -.2); ALG = kw(6, "hay", -.2); IMA = kw(7, "imaginas", -.35); ANO = kw(8, "años", -.15); DEJ = kw(8, "dejan", -.2); DEC = kw(9, "ve", -.2); NOV = kw(10, "no", -.3)
TIPO.update(prt=dict(ropa="#5a7a4a", ropa2="#c8d0b0", pant="#3a4a6a", pelo="#3a2418", piel="#e8bc90", zap="#2a1d18", corte="revuelto", capucha=1), nin=dict(ropa="#d86a5a", ropa2="#ffffff", pant="#3a3f5a", pelo="#1c1410", piel="#f0c8a0", zap="#ffffff", corte="melena"), jef=dict(ropa="#8a4a9a", ropa2="#6a3478", pant="#2a2f42", pelo="#1c1c24", piel="#f0c49a", zap="#15151b", corte="lado", gafas2=1, ancho=1.1), de1=dict(ropa="#3a8ac0", ropa2="#ffffff", pant="#2b3350", pelo="#1c1410", piel="#f2c79b", zap="#ffffff", corte="corto"), de2=dict(ropa="#e8a03a", ropa2="#ffffff", pant="#5a3a4a", pelo="#1c1410", piel="#f0c49a", zap="#ffffff", corte="mono"))
FA = ("x_f1", "x_f2", "x_f3", "x_f4")
def casaf(g, k, h=5.0, w=3.7): v = vac((0, 0, 0), g); caja((w, .16, h), (0, .09, h / 2), matimg("x_carton", .9), v, .02); plano(w, h, (0, 0, h / 2), matimg(FA[k % 4], .8), v); [caja((w * .62, .16, .24), (x * w * .24, .05, h + .42), mat("#6a4a4a", .7), v, .03, (0, x * 34, 0)) for x in (-1, 1)]; return v   # fachada de cartón
def tablon(v, x, h): caja((.16, 2.6, .16), (x, 1.15, h * .36), mat("#c89a64", .8), v, .02, (-48, 0, 0)); caja((.16, 2.0, .16), (x, 1.0, .1), mat("#c89a64", .8), v, .02)
def farola(g, x, y, on=True): v = vac((x, y, 0), g); cil(.08, 4.4, (0, 0, 2.2), mat("#2b2f3a", .5), v); cil(.05, .9, (.35 if x < 0 else -.35, 0, 4.3), mat("#2b2f3a", .5), v, (0, 90, 0)); bola(.2, (.75 if x < 0 else -.75, 0, 4.2), mat("#ffe0a0", .3, 0, 9 if on else .1), v); return v
def suelo_c(g, m=None): caja((6.4, 90, .3), (0, 26, -.15), m or matimg("x_asfalto", .6, 0, False, (1, 12)), g, 0); [caja((3.4, 90, .3), (x, 26, -.05), mat("#9aa0a8", .8), g, .02) for x in (-4.9, 4.9)]; [caja((.18, 1.5, .03), (0, -6 + 4 * k, .02), mat("#e8e4c8", .7), g, 0) for k in range(16)]

# ================= A. La niebla se abre como un telón =================
A_ = vac((0, 0, 0)); fon(A_, "x_gris", em=1.0, y=44, w=140, h=110, z=24); suelo_c(A_); csA = [casaf(A_, k, 5.2) for k in range(8)]
for k, v in enumerate(csA): s_ = -1 if k % 2 else 1; v.location = (s_ * 4.7, 1.0 + 3.6 * (k // 2), .1); v.rotation_euler = (0, 0, R(-s_ * 62)); tablon(v, -1.2, 5.2); tablon(v, 1.2, 5.2)
[farola(A_, x, y) for x, y in ((-2.9, .4), (2.9, 6))]; brA = brumas(A_, [1.8 + 1.5 * k for k in range(10)], "#b8c0cc"); nbA = niebla(A_, 12, (-6, 6), (-1.5, 3), (0, 1.0), 5); nA = Pj("nin", A_, (.55, -1.6, 0), 10, .92); liA = vac((0, 0, 0), nA.mano["d"]); cil(.1, .5, (0, -.05, -.35), mat("#ffd23f", .4), liA); luA = luz("SPOT", (0, -.2, -.6), 500, "#ffe8b0", .1, liA, None, 40); moA = vac((0, 0, -60), A_); caja((2.6, 1.6, 4.4), (0, 0, 2.6), mat("#23252f", .9), moA, .5); [cil(.3, 3.2, (x * 1.7, -.2, 2.6), mat("#23252f", .9), moA, (0, x * 24, 0)) for x in (-1, 1)]; [bola(.2, (x, -.86, 3.9), mat("#fff0a0", .2, 0, 8), moA) for x in (-.42, .42)]; teA = [caja((.5, .22, 13), (0, 0, -60), mat("#a02838" if k % 2 else "#8a2030", .8), A_, .12) for k in range(18)]; cuA = cil(.1, 14, (0, -3.0, 7.4), mat("#ffd23f", .3, .7), A_, (0, 90, 0)); luz("AREA", (-5, -9, 7), 520, "#e8f0ff", 6, A_, (0, 0, 2)); luz("AREA", (6, -6, 6), 300, "#ffd8b0", 5, A_, (0, 0, 2)); focA = luz("AREA", (0, -3, 10), 0, "#fff0d0", 5, A_, (0, 3, 1))
nA.poses = [(-9, "manos_arriba", 0), (1.5, "ofrece", .3), (TAP, "casco", .15)]; nA.emos = [(-9, "susto", 0), (1.6, "nervio", .2), (TAP, "sueno", .15)]; nA.giros = [(-9, 170, 0), (.7, 20, .25), (TAP - .1, 160, .25), (TAP + .6, 30, .2)]; nA.salta = [(.3, .5, .35)]
def actA(t):
    nA.pon(t); nbA(t); d = 1 - su((t - LAP - .05) / .7); brA(d, .28); k = cl((t + .1) / .55); moA.location = (-2.15, 9 - 7.4 * out(k) + 9 * su((t - .9) / .7), .2) if t < 1.7 else (0, 0, -60); moA.rotation_euler = (R(6 * math.sin(t * 9)), R(5 * math.sin(t * 7)), 0); focA.data.energy = 1500 * (1 - d); u = su((t - LAP - .02) / .75)
    for i, o in enumerate(teA): o.location = (0, 0, -60)
    [setattr(o.location, "z", (o.location.z if d > .5 else -60)) for o in ()]
DECORADOS["A"] = (A_, actA, ("#a8b0c0", .4))

# ================= B. Una maqueta encima de la consola =================
B_ = hab(200, "#4a6a8a", "suelo_osc", 13, 9, 17, "#ffd23f", luces=dict(e=(580, 420, 320), c=("#fff0dc", "#a8c8ff", "#ffb890"))); mesa(B_, (0, .2, 0), 5.0, 2.2, 1.4, "#5a4030"); coB_ = vac((0, -.1, 1.5), B_); caja((3.4, 2.0, .56), (0, 0, .28), mat("#c4c8d0", .35), coB_, .12); cil(.78, .1, (-.3, 0, .6), mat("#d8dce4", .3), coB_, v=40); [cil(.17, .1, (x, -.7, .58), mat(c, .4), coB_) for x, c in ((1.0, "#8a90a0"), (1.4, "#e23b45"))]; [caja((.44, .06, .2), (x, -1.0, .24), mat("#3a3f4e", .4), coB_, .02) for x in (-.9, .1)]; cjB = []
for i, (x, y, k, s_) in enumerate(((-1.1, .5, 0, .24), (-.3, .6, 1, .28), (.5, .55, 2, .25), (1.2, .5, 3, .22), (-1.0, -.35, 2, .2), (.75, -.3, 0, .2), (-.2, -.4, 3, .18), (1.3, -.25, 1, .17))): v = casaf(coB_, k, 5.0); v.location = (x, y, .6); caja((3.6, 2.6, 4.9), (0, 1.4, 2.45), matimg("x_carton", .9), v, .05); cjB.append((v, s_))
gB = [Pj(k, B_, (x, y, 0), g_, .92) for k, x, y, g_ in (("prt", -2.2, 1.6, 40), ("jef", 0, 2.4, 0), ("de2", 2.2, 1.6, -40))]; s98 = letrero(B_, "x_98", 2.6, 1.23, "#161828"); suB = [bola(.08, (0, 0, -60), mat("#bfeaff", .1, 0, .8), B_) for _ in range(8)]; eyB = ojos(coB_, .7, "#8a90a0"); eyB.v.location = (0, -1.03, .3); cuadro(B_, (-3.4, 4.36, 6.2), "x_f1", 1.4, 1.8); cuadro(B_, (3.4, 4.36, 6.2), "x_f3", 1.4, 1.8); planta(B_, (4.8, 3.2, 0), 1.5)
gB[0].poses = [(-9, "ofrece", 0), (UN + .4, "saluda", .15), (UN + 1.0, "ofrece", .15)]; gB[1].poses = [(-9, "explica", 0)]; gB[2].poses = [(-9, "saluda", 0), (UN + .7, "ofrece", .15), (UN + 1.4, "saluda", .15)]; [setattr(q, "emos", [(-9, "feliz", 0), (PLA + .3, "nervio", .2)]) for q in gB]
def actB(t):
    [q.pon(t) for q in gB]; w = .05 * math.sin(t * 34) * (t > PLA); coB_.location = (w, -.1, 1.5); coB_.rotation_euler = (0, R(20 * w), 0); eyB(t, 0, .6)
    for i, (v, s_) in enumerate(cjB): k = t - UN - .22 * i; b = back(k / .25) if k > 0 else 0; v.location.z = .6 + 2.6 * max(0, 1 - k / .22) ** 2 if k > 0 else -60; v.scale = (s_ * max(.01, b),) * 3
    for i, o in enumerate(suB): u = (t * 1.6 + i / 8) % 1; o.location = ((-1) ** i * (1.8 + .8 * u), -1.0, 2.0 + 1.1 * u - 2.0 * u * u) if t > PLA else (0, 0, -60)
    pop(s98, t, Z[1] + .05, UN - .06, (0, 1.2, 6.5), .95, -4, True)
DECORADOS["B"] = (B_, actB, ("#e8f0ff", .34))

# ================= C. La calle que se acaba =================
C_ = vac((400, 0, 0)); fon(C_, "x_vacio", em=1.0, y=70, w=190, h=160, z=10); caC = vac((0, 0, 0), C_); caja((6.4, 11, .3), (0, 1.5, -.15), matimg("x_asfalto", .6, 0, False, (1, 2)), caC, 0); [caja((3.4, 11, .3), (x, 1.5, -.05), mat("#9aa0a8", .8), caC, .02) for x in (-4.9, 4.9)]; [caja((.18, 1.5, .03), (0, -2 + 3 * k, .02), mat("#e8e4c8", .7), caC, 0) for k in range(3)]; tzC = []
for k in range(9): v = vac((0, 7.6 + 2.6 * (k // 2), 0), C_); caja((6.4 if k % 2 == 0 else .1, 2.5, .3), (0, 0, -.15), matimg("x_asfalto", .6, 0, False, (1, .4)), v, .02); tzC.append(v)
csC = [casaf(C_, k, 5.2) for k in range(10)]; frC = [farola(C_, -2.9, -1.6), farola(C_, 2.9, 3.4)]; hC = Pj("prt", C_, (0, -1.2, 0), 180, .95); hC.voz = "H"; snC = letrero(C_, "x_nohay", 3.7, 1.11, "#ffffff"); sgC = letrero(C_, "x_golpe", 2.8, 1.03, "#161828"); hmC = [humo(C_, 9, "#ffffff", .3) for _ in range(6)]; brC = brumas(C_, [3.0 + 1.5 * k for k in range(10)], "#b8c0cc"); nbC = niebla(C_, 14, (-6, 6), (-1.5, 4), (0, 1.2), 5); luz("AREA", (-6, -8, 9), 1000, "#fff0e0", 6, C_, (0, 1, 2)); luz("AREA", (7, -6, 7), 500, "#c0d0ff", 5, C_, (0, 1, 2)); pdC = [Pj(k, C_, (x, y, 0), g_, .9) for k, x, y, g_ in (("jef", -1.6, -.6, 20), ("de2", 1.6, -.6, -20))]
hC.poses = [(-9, "casco", 0), (NOH, "senala", .15), (Z[3], "pie", 0), (APA + .1, "manos_arriba", .12), (Z[5] - .02, "triunfo", 0), (PAS, "casco", .2)]; hC.emos = [(-9, "nervio", 0), (NOH, "susto", .1), (Z[5] - .02, "feliz", 0), (PAS + .1, "nervio", .15)]; hC.giros = [(-9, 180, 0), (NOH - .5, 24, .25), (Z[3] - .02, 180, 0), (APA + .15, 40, .2), (GOL, -40, .2), (Z[5] - .02, 0, 0), (PAS + .2, 150, .3)]; hC.salta = [(APA + .12, .45, .3), (GOL + .1, .6, .35)]
for q in pdC: q.poses = [(-9, "triunfo", 0), (PAS, "pie", .2)]; q.emos = [(-9, "feliz", 0), (PAS, "nervio", .15)]; q.giros = [(-9, q.giro, 0), (PAS + .3, q.giro + (120 if q.giro > 0 else -120), .3)]
APS = [APA + .0, APA + .2, APA + .4, GOL - .05, GOL + .12, GOL + .3]
def actC(t):
    hC.pon(t); i3 = Z[3] - .02 <= t < Z[5] - .02; i5 = t >= Z[5] - .02; [(q.pon(t), setattr(q.raiz.location, "z", 0 if i5 else -60)) for q in pdC]; nbC(t) if i5 else [setattr(o.location, "z", o.location.z) for o in ()]
    for k, v in enumerate(csC):
        s_ = -1 if k % 2 else 1; v.rotation_euler = (0, 0, R(-s_ * 62)); y = 1.0 + 3.6 * (k // 2); fijo = k < 4
        if fijo or i5: v.location = (s_ * 4.7, y, .1); v.scale = (1, 1, 1); continue
        j = k - 4; q = t - APS[j] if i3 else -1; b = back(q / .22) if q > 0 else 0; v.location = (s_ * (4.7 - .3 * (j // 2)), y, .1) if b else (0, 0, -60); v.scale = (max(.01, b),) * 3
    for k, v in enumerate(tzC): v.location.z = 0 if i5 or (i3 and t > APA - .1 + .16 * k) else -60
    [h(t, APS[j], ((1 if j % 2 == 0 else -1) * 4.2, 8 + 3.6 * (j // 2), 1.4), 2.6, .6) for j, h in enumerate(hmC)] if i3 else [h(t, 1e8, (0, 0, 0)) for h in hmC]; pop(snC, t, NOH, Z[3] - .03, (0, 1.6, 6.0), .95, -4, True); pop(sgC, t, APA, Z[5] - .05, (0, 1.6, 6.3), .95 + .14 * math.sin(t * 20) * (t < GOL + .5), 5, True); brC(su((t - Z[5] - .15) / 1.0) if i5 else 0, .3)
    if not i5: [setattr(o.location, "z", -60) for o in nbL]
nbL = [o for o in C_.children if o.type == "MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith("nube")]
DECORADOS["C"] = (C_, actC, ("#8a98b8", .36))

# ================= D. La máquina de niebla =================
D_ = hab(600, "#c86a4a", "suelo_claro", 13, 9, 17, "#ffe0a0", luces=dict(e=(560, 420, 320), c=("#fff0dc", "#b0c0ff", "#ffc090"))); jD = Pj("jef", D_, (-.9, .6, 0), 14, 1.05); jD.voz = "J"; maD = vac((1.5, .1, 0), D_); caja((1.7, 2.0, 1.3), (0, 0, .95), mat("#23283c", .35), maD, .16); cil(.4, .8, (-.2, -1.2, 1.0), mat("#c8ccd8", .2, .8), maD, (90, 0, 0), r2=.55); caja((.8, .1, .5), (.2, -.98, 1.85), mat("#23283c", .4), maD, .04); boD = cil(.2, .16, (0, -.3, 1.68), mat("#ff3a4a", .3, 0, 1.5), maD); [cil(.24, .2, (x, y, .22), mat("#15151b", .7), maD, (0, 90, 0)) for x in (-.8, .8) for y in (-.6, .6)]; nvD = [bola(rn.uniform(.3, .6), (0, 0, -60), mat("#eef2f8", .95), D_) for _ in range(44)]; snD = letrero(D_, "x_niebla", 3.3, 1.09, "#161828"); cuadro(D_, (-3.2, 4.36, 6.0), "x_f2", 1.5, 1.9); pzD = vac((3.4, 4.2, 5.6), D_); planta(D_, (-4.7, 3.0, 0), 1.5)
jD.poses = [(-9, "casco", 0), (ECH - .25, "pulsa", .12), (ECH + .35, "explica", .2)]; jD.emos = [(-9, "serio", 0), (ECH, "pillo", .12)]; jD.giros = [(-9, 6, 0), (ECH - .3, 48, .15), (ECH + .4, 10, .2)]
def actD(t):
    jD.pon(t); k = t - ECH; maD.location.x = 1.5 + .03 * math.sin(t * 40) * (k > 0); pop(snD, t, ECH, 1e9, (0, 1.0, 6.4), .95, -4, True)
    for i, o in enumerate(nvD): q = k - .035 * i; a = (i * i * 1.37) % 6.28; o.location = (1.3 + (1.6 * math.cos(a) - .9) * out(q / 1.6) * 1.6, -1.6 - 1.6 * abs(math.sin(a)) * out(q / 1.2) + .3, .8 + (1.2 + 1.2 * math.sin(i * 1.7)) * out(q / 1.8)) if q > 0 else (0, 0, -60); o.scale = (.3 + 1.0 * su(q / 1.0),) * 3
DECORADOS["D"] = (D_, actD, ("#ffe8dc", .36))

# ================= E. Sola en la niebla =================
E_ = vac((800, 0, 0)); fon(E_, None, "#5a6474", .55, y=44, w=140, h=110, z=24); suelo_c(E_, matimg("x_asfalto", .35, 0, False, (1, 12))); csE = [casaf(E_, k, 5.4) for k in range(6)]
for k, v in enumerate(csE): s_ = -1 if k % 2 else 1; v.location = (s_ * 4.8, 1.0 + 3.6 * (k // 2), .1); v.rotation_euler = (0, 0, R(-s_ * 62))
farola(E_, -2.8, 1.8); lfE = luz("POINT", (-2.05, 1.4, 4.0), 260, "#ffe0a0", .3, E_); brE = brumas(E_, [1.2 + 1.1 * k for k in range(11)], "#6a7484"); nbE = niebla(E_, 16, (-6, 6), (-2.4, 3), (0, 1.4), 5.5); nE = Pj("nin", E_, (0, -1.4, 0), 0, .98); nE.voz = "L"; liE = vac((0, 0, 0), nE.mano["d"]); cil(.1, .5, (0, -.05, -.35), mat("#ffd23f", .4), liE); bola(.1, (0, -.05, -.62), mat("#fff4d0", .2, 0, 12), liE); spE = luz("SPOT", (0, -.1, -.66), 900, "#ffe8b8", .06, liE, None, 46); raE = vac((0, 0, 0), nE.mano["i"]); caja((.5, .24, .6), (0, -.12, -.36), mat("#8a3a30", .4), raE, .06); cil(.16, .06, (0, -.26, -.4), mat("#23252f", .6), raE, (90, 0, 0)); cil(.015, .7, (.18, -.1, .2), mat("#c8ccd8", .2, .9), raE, bev=0); lrE = bola(.05, (-.16, -.26, -.16), mat("#ff4040", .2, 0, 9), raE); sbE = []
for i, (x, y, s_) in enumerate(((-1.9, 5.2, 1.2), (2.2, 6.2, 1.5), (.3, 8.0, 2.3))): v = vac((0, 0, -60), E_); v.scale = (s_,) * 3; m_s = mat("#14161e", .95); caja((1.3, .9, 2.4), (0, 0, 1.9), m_s, v, .4); bola(.62, (0, -.05, 3.4), m_s, v, (1, .9, 1.1)); [cil(.16, 2.3, (q * .95, 0, 1.8), m_s, v, (0, q * 12, 0)) for q in (-1, 1)]; [cil(.2, 1.0, (q * .32, 0, .5), m_s, v) for q in (-1, 1)]; sbE.append((v, x, y))
ojE = []
for i in range(13): v = vac((0, 0, -60), E_); [bola(.1, (x, 0, 0), mat("#ffe070", .2, 0, 10), v, (1, .4, 1.3)) for x in (-.17, .17)]; ojE.append(v)
luz("AREA", (-4, -7, 6), 210, "#a8c0ff", 5, E_, (0, -1, 2)); luz("AREA", (5, -6, 4), 120, "#ffb0a0", 5, E_, (0, -1, 2)); manE = vac((0, 0, -60), E_)
nE.poses = [(-9, "sola", 0), (IMA + .1, "sola2", .15)]; POSE["sola"] = dict(bi=(56, 6, 70), bd=(60, 12, 20), tr=(6, 0, 0), ca=(-4, 0, 0)); POSE["sola2"] = dict(bi=(70, 30, 100), bd=(70, 20, 40), tr=(-8, 0, 0), ca=(-8, 0, 0)); nE.emos = [(-9, "nervio", 0), (IMA, "susto", .1)]; nE.giros = [(-9, -24, 0), (Z[6] + .7, 26, .25), (ALG, -10, .2), (Z[7] - .02, 180, 0), (IMA + .35, 20, .2)]; nE.mira = [(-9, (-.6, 0), 0), (Z[6] + .6, (.8, 0), .2)]; nE.tiembla = [(IMA, Z[8], 3)]
def actE(t):
    nE.pon(t); nbE(t); i7 = t >= Z[7] - .02; brE(1, .24 if not i7 else .19); lfE.data.energy = 260 * (0 if math.sin(t * 23) * math.sin(t * 7.3) > .55 else 1); lrE.scale = (1.6 if int(t * (3 if not i7 else 8)) % 2 else .4,) * 3
    for i, (v, x, y) in enumerate(sbE): k = t - IMA + .5 - .22 * i; v.location = (x, y - (1.6 + .5 * i) * out(k / 1.4), -.2 + .3 * math.sin(t * 1.7 + i)) if i7 and k > 0 else (0, 0, -60); v.rotation_euler = (0, R(6 * math.sin(t * 2.3 + i * 2)), 0)
    for i, v in enumerate(ojE): k = t - IMA - .05 * i; x = (-3.3, 3.2, -1.3, 1.6, -2.4, 2.6, .2, -3.0, 3.4, -.6, 1.0, -1.9, 2.0)[i]; v.location = (x, 1.0 + .12 * (i % 4), (2.0, 2.6, 4.4, 5.0, 3.4, 3.7, 5.8, 5.2, 4.9, 6.7, 6.4, 6.2, 6.0)[i]) if i7 and k > 0 else (0, 0, -60); v.scale = (1, 1, .08 if (t * 1.3 + i * .37) % 1 < .07 else 1); v.rotation_euler = (0, R(10 * math.sin(i * 3)), 0)
DECORADOS["E"] = (E_, actE, ("#5a6880", .3))

# ================= F. La versión nueva, sin niebla =================
F_ = vac((1000, 0, 0)); fon(F_, "x_dia", em=1.0, y=60, w=170, h=120, z=34); caja((70, 60, .3), (0, 20, -.2), mat("#c89a64", .9), F_, 0); suelo_c(F_); csF = [casaf(F_, k, 5.2) for k in range(8)]
for k, v in enumerate(csF): s_ = -1 if k % 2 else 1; v.location = (s_ * 4.2, .6 + 3.6 * (k // 2), .1); v.rotation_euler = (0, 0, R(-s_ * (28 if k < 2 else 40) + (180 if k in (2, 3, 6) else 0))); tablon(v, -1.2, 5.2); tablon(v, 1.2, 5.2)
soF = vac((3.4, 30, 15), F_); bola(2.2, (0, 0, 0), mat("#fff0a0", .4, 0, 4), soF); taF = vac((0, 3.8, 0), F_); caja((4.0, .2, 5.6), (0, 0, 2.8), matimg("x_carton", .9), taF, .03); plano(3.9, 5.4, (0, -.12, 2.8), matimg("x_f3", .8), taF); hF = Pj("prt", F_, (-.2, -1.0, 0), 0, .96); hF.voz = "H"; obF = [Pj(k, F_, (x, y, z), g_, .82) for k, x, y, z, g_ in (("fan1", -2.7, 1.6, 0, 40), ("fan3", 2.8, 2.6, 0, -40), ("fan2", 0, 0, -60, 0))]; esF = vac((-3.6, 1.9, 0), F_); [caja((.12, .12, 4.2), (x, 0, 2.1), mat("#ffc21f", .5), esF, .02) for x in (-.4, .4)]; [caja((.8, .1, .08), (0, 0, .5 + .5 * k), mat("#ffc21f", .5), esF, .01) for k in range(8)]; cbF = vac((2.0, 1.4, 0), F_); cil(.34, .6, (0, 0, .3), mat("#c8ccd8", .3, .7), cbF, r2=.4); cil(.36, .05, (0, 0, .6), mat("#8a5ad8", .3), cbF); snF = letrero(F_, "x_nueva", 3.7, 1.11, "#161828"); sdF = letrero(F_, "x_deco", 3.6, 1.08, "#ffffff"); atF = letrero(F_, "x_atrezo", 1.5, .64, "#ffffff"); hmF = humo(F_, 22, "#e8d8b8", .34); luz("AREA", (-7, -8, 11), 1150, "#fff4e0", 6, F_, (0, 1, 2)); luz("AREA", (8, -6, 7), 480, "#c8dcff", 5, F_, (0, 1, 2)); luz("AREA", (0, 6, 13), 700, "#ffffff", 6, F_, (0, 1, 1)); brF = brumas(F_, [2.4 + 1.5 * k for k in range(9)], "#c4ccd8"); CAI = DEC + .35
hF.poses = [(-9, "ofrece", 0), (DEJ, "casco", .15), (Z[9], "senala", .12), (CAI + .1, "manos_arriba", .1)]; hF.emos = [(-9, "feliz", 0), (DEJ + .2, "nervio", .15), (Z[9], "enfado", .1), (CAI, "susto", .08)]; hF.giros = [(-9, 170, 0), (ANO, 20, .25), (DEJ, 160, .25), (Z[9] - .05, 24, .2), (CAI + .1, -10, .1)]; hF.salta = [(CAI + .12, .5, .35)]; obF[0].poses = [(-9 + .4 * k, ("saluda", "ofrece")[k % 2], .2) for k in range(120)]; obF[1].poses = [(-9, "come", 0)]; POSE["comep"] = dict(bi=(42, 4, 52), bd=(62, -14, 112)); obF[1].poses = [(-9, "comep", 0)]; [setattr(q, "emos", [(-9, "feliz", 0), (CAI, "susto", .1)]) for q in obF]
def actF(t):
    hF.pon(t); [q.pon(t) for q in obF]; obF[2].raiz.location.z = -60; brF(1 - su((t - DEJ - .05) / .8), .26); k = t - CAI; a = -88 * cl(k / .42) ** 2.2 + (3 * math.exp(-5 * (k - .42)) * math.sin((k - .42) * 22) if k > .42 else 0); taF.rotation_euler = (R(-a) if False else R(-a * -1), 0, 0); hmF(t, CAI + .4, (0, 0, .3), 4.4, 1.0); taF.rotation_euler = (R(-a * -1 if False else a * -1), 0, 0); pop(snF, t, ANO, DEJ - .05, (0, 1.4, 6.6), .95, -4, True); pop(sdF, t, DEC - .1, 1e9, (0, 1.4, 6.9), .95, 4, True); atF.location = (2.9, 1.9, 2.4) if t > DEJ + .5 else (0, 0, -60)
DECORADOS["F"] = (F_, actF, ("#e4f0ff", .42))

# ================= K. Cierre: lo que no se ve =================
K_ = vac((1200, 0, 0)); fon(K_, None, "#4a5262", .5, y=40, w=140, h=110, z=24); caja((60, 60, .3), (0, 16, -.15), matimg("x_asfalto", .4, 0, False, (6, 6)), K_, 0); brK = brumas(K_, [2.4 + .9 * k for k in range(9)], "#5a6474"); nbK = niebla(K_, 16, (-6, 6), (-2.6, 1.8), (0, 1.0), 5); jK = juego(K_, 2.9); kP = Pj("prt", K_, (-1.7, -.1, 0), 14, .93); kN = Pj("nin", K_, (1.7, .0, 0), -14, .92); giK = vac((0, 0, -60), K_); m_g = mat("#1a1d28", .9); caja((5.4, 2.4, 6.0), (0, 0, 3.4), m_g, giK, 1.0, seg=6); [bola(.44, (x, -1.25, 4.9), mat("#ffe070", .2, 0, 7), giK, (1, .4, 1.25)) for x in (-1.0, 1.0)]; [bola(.17, (x, -1.5, 4.85), mat("#0c0a0c", .2), giK, (1, .4, 1.3)) for x in (-1.0, 1.0)]; [caja((.42, .2, .5), (-1.5 + .6 * k, -1.24, 3.2 + .1 * (k % 2)), mat("#f4f0e0", .5), giK, .1, (0, 45, 0)) for k in range(6)]; brz = [vac((x * 2.7, -.7, 4.0), giK) for x in (-1, 1)]; [(cil(.4, 2.4, (0, -1.0, -.6), m_g, v, (60, 0, 0)), bola(.62, (0, -2.1, -1.2), m_g, v)) for v in brz]; lK = [luz("AREA", (-5, -8, 7), 560, "#c8d8ff", 5, K_, (0, 0, 2)), luz("AREA", (6, -6, 5), 300, "#ffd0a0", 5, K_, (0, 0, 2))]; TOC = NOV + .75
kP.poses = [(-9, "ofrece", 0), (TOC + .3, "manos_arriba", .1)]; kP.emos = [(-9, "feliz", 0), (TOC, "nervio", .12), (TOC + .3, "susto", .08)]; kN.poses = [(-9, "saluda", 0), (TOC + .35, "casco", .1)]; kN.emos = [(-9, "feliz", 0), (TOC + .1, "nervio", .1), (TOC + .35, "susto", .08)]; kP.mira = [(-9, (0, 0), 0), (TOC, (.8, .8), .15)]; kN.mira = [(-9, (0, 0), 0), (TOC, (-.8, .8), .15)]; kP.salta = [(TOC + .32, .5, .35)]; kN.salta = [(TOC + .38, .45, .35)]
def actK(t):
    kP.pon(t); kN.pon(t); nbK(t); jK(t, Z[10] + .12, 1e9, (0, .3, .25), .95); u = su((t - NOV - .1) / 1.0); giK.location = (0, 9.5 - 5.6 * u, -.6 + .2 * math.sin(t * 2)) if t > NOV - .1 else (0, 0, -60); brK(1, .24); [setattr(v, "rotation_euler", (R(-30 + 40 * su((t - TOC + .3) / .4) + 5 * math.sin(t * 3)), 0, 0)) for v in brz]
DECORADOS["K"] = (K_, actK, ("#6a7890", .34))

PLANOS = [
 (0, 1.45, "A", cam((.2, -7.4, 1.9), (-.1, -6.8, 2.0), (-.6, 1, 2.9), (-.5, 1, 2.9), 23, 24, 6)),
 (1.45, LAP - .08, "A", cam((-1.0, -5.8, 2.7), (-.6, -5.2, 2.7), (.1, 0, 2.7), (.1, 0, 2.7), 26, 27, 4)),
 (LAP - .08, Z[1], "A", cam((.6, -8.6, 3.2), (.2, -9.4, 3.8), (0, 3, 2.8), (0, 3, 2.9), 23, 22, 8)),
 (Z[1], UN - .06, "B", cam((1.2, -6.8, 4.6), (.6, -6.2, 4.4), (0, 1, 3.8), (0, 1, 3.9), 25, 26, 5)),
 (UN - .06, PLA - .1, "B", cam((-1.0, -4.8, 4.0), (-.4, -4.2, 3.9), (0, .2, 2.7), (0, .2, 2.7), 24, 26, 4)),
 (PLA - .1, Z[2], "B", cam((.9, -4.6, 2.6), (.4, -4.0, 2.5), (0, 0, 2.3), (0, 0, 2.4), 24, 25, 4)),
 (Z[2], NOH - .08, "C", cam((1.4, -5.4, 3.4), (.9, -5.0, 3.3), (0, 4, 2.7), (0, 4, 2.7), 22, 22, 6)),
 (NOH - .08, Z[3], "C", cam((-1.2, -6.6, 2.4), (-.6, -6.0, 2.5), (0, 1, 3.1), (0, 1, 3.2), 23, 24, 6)),
 (Z[3], APA - .08, "C", cam((.4, -6.8, 4.6), (.2, -6.4, 4.4), (0, 5, 2.4), (0, 5, 2.4), 21, 21, 7)),
 (APA - .08, Z[4], "C", cam((-.8, -7.4, 2.2), (-.2, -8.2, 2.6), (0, 4, 3.3), (0, 4, 3.4), 21, 20, 8)),
 (Z[4], Z[5], "D", cam((.8, -7.0, 3.2), (.3, -6.4, 3.1), (0, 0, 3.1), (.1, 0, 3.2), 25, 26, 5)),
 (Z[5], PAS - .08, "C", cam((1.0, -7.8, 2.6), (.4, -7.2, 2.6), (0, 0, 3.0), (0, 0, 3.0), 24, 25, 5)),
 (PAS - .08, Z[6], "C", cam((-1.4, -5.8, 2.0), (-.8, -5.2, 2.1), (0, 0, 2.8), (0, 0, 2.8), 23, 24, 4)),
 (Z[6], Z[7], "E", cam((-.8, -5.6, 3.0), (-.3, -4.8, 3.0), (0, -1, 2.8), (0, -1, 2.9), 25, 27, 3.4)),
 (Z[7], IMA - .1, "E", cam((.6, -6.6, 3.8), (.3, -6.0, 3.7), (0, 2, 2.9), (0, 2, 3.0), 23, 24, 5)),
 (IMA - .1, Z[8], "E", cam((-.8, -7.6, 1.8), (-.3, -8.0, 2.1), (0, 0, 3.6), (0, 0, 3.7), 23, 23, 5)),
 (Z[8], ANO - .08, "F", cam((1.2, -7.4, 2.4), (.6, -7.0, 2.5), (0, 1, 3.0), (0, 1, 3.1), 24, 25, 6)),
 (ANO - .08, DEJ - .1, "F", cam((-.9, -6.2, 2.6), (-.5, -5.6, 2.7), (0, 0, 3.5), (0, 0, 3.6), 24, 25, 5)),
 (DEJ - .1, Z[9], "F", cam((.4, -8.4, 4.4), (.1, -9.2, 4.8), (0, 3, 2.7), (0, 3, 2.8), 22, 21, 9)),
 (Z[9], Z[10], "F", cam((.9, -7.8, 2.8), (.4, -8.4, 3.0), (0, 0, 3.4), (0, 0, 3.6), 24, 23, 6)),
 (Z[10], NOV - .1, "K", cam((.5, -7.6, 2.9), (.2, -7.2, 2.9), (0, 0, 3.0), (0, 0, 3.0), 29, 30, 4)),
 (NOV - .1, FIN + 9, "K", cam((-.4, -8.6, 2.4), (0, -8.0, 2.6), (0, 0, 3.5), (0, 0, 3.4), 26, 27, 5)),
]
