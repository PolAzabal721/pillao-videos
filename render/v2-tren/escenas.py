# El tren que eras tú. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; PEROT = kw(0, "pero", -.15); EXI = kw(0, "existe", -.35); TRE = kw(1, "trenes", -.25); RUE = kw(1, "ruedas", -.35); UN = kw(2, "tren", -.25); GEN = kw(4, "gente", -.3); PON = kw(5, "pone", -.35); PAR = kw(6, "parpadea", -.2); BRA = kw(6, "brazo", -.55); GUA = kw(6, "guante", -.3); ERE = kw(7, "eres", -.2); SEIS = kw(9, "seis", -.25); MIR = kw(10, "mires", -.35)
TIPO.update(pro=dict(ropa="#c4884a", ropa2="#8a5a2a", pant="#4a4030", pelo="#3a2a1c", piel="#e8b48a", zap="#2a1d18", corte="revuelto", capucha=1), jef=dict(ropa="#5a4a8a", ropa2="#463a70", pant="#2a2f42", pelo="#5a5f6e", piel="#f0c8a0", zap="#15151b", corbata="#ffd23f", corte="lado", barba="#5a5f6e", ancho=1.18), dev=dict(ropa="#3fae7a", ropa2="#ffffff", pant="#2b3350", pelo="#b5532a", piel="#f4cfa8", zap="#ffffff", corte="revuelto", gafas2=1), pas=dict(ropa="#e86a4a", ropa2="#c4502f", pant="#33406e", pelo="#d2a14c", piel="#f2c79b", zap="#2a1d18", corte="melena", gorra="#e86a4a"))
def vias(g, x0, x1, y, z=0, paso=.9): [caja((x1 - x0, .12, .14), ((x0 + x1) / 2, y + a, z + .16), mat("#b8bcc8", .25, .8), g, .02) for a in (-.75, .75)]; [caja((.3, 2.3, .1), (x0 + paso * k, y, z + .05), mat("#5a4030", .8), g, .02) for k in range(int((x1 - x0) / paso) + 1)]

# ================= A. El andén: un tren con piernas =================
A_ = vac((0, 0, 0)); caja((40, 7, .5), (0, -1.6, -.25), mat("#8a8f9e", .5), A_, 0); caja((40, .5, .06), (0, 1.5, .02), mat("#ffd23f", .5, 0, .1), A_, 0); caja((40, 6, .3), (0, 4.8, -1.2), matimg("x_roca", .95, 0, False, (8, 2)), A_, 0); caja((40, .4, 14), (0, 7.6, 5.5), matimg("x_azulejo", .25, .06, False, (8, 3)), A_, 0); caja((40, .42, .9), (0, 7.55, 4.9), mat("#1e3c78", .4), A_, .02); [caja((.9, .9, 12), (x, 1.0, 5), mat("#d8dce0", .4), A_, .12) for x in (-9, 9)]; caja((40, 12, .3), (0, 2, 11.5), mat("#4a5068", .8), A_, 0); [(caja((3.4, .5, .2), (x, 0, 11.2), mat("#fff6e0", .3, 0, 6), A_, .05), luz("AREA", (x, 0, 10.8), 480, "#fff0d8", 3, A_, (x, 1, 0))) for x in (-6, 0, 6)]; vias(A_, -20, 20, 4.2, -1.05); vA = Vagon(A_, 1.12, patas=True); aP = Pj("pro", A_, (-2.0, -.4, 0), 150, .9); aB = Pj("pas", A_, (2.15, -.6, 0), -160, .84); s3 = letrero(A_, "x_anden", 2.9, .76, "#ffffff"); sne = letrero(A_, "x_noexiste", 3.9, 1.29, "#ffffff"); chsA = [bola(.07, (0, 0, -60), mat("#ffd98a", .2, 0, 9), A_) for _ in range(20)]; luz("AREA", (-5, -8, 6), 380, "#ffe0c0", 5, A_, (0, 1, 2)); luz("AREA", (6, -7, 5), 240, "#a0c0ff", 5, A_, (0, 1, 2)); LLA = .95; SUBE = PEROT - .1
aP.poses = [(-9, "saluda", 0), (.4, "pie", .15), (SUBE + .1, "manos_arriba", .12), (EXI + .2, "casco", .2)]; aP.emos = [(-9, "feliz", 0), (SUBE + .05, "susto", .08)]; aP.giros = [(-9, 160, 0), (EXI + .1, 20, .2)]; aB.poses = [(-9, "pie", 0), (SUBE + .2, "manos_arriba", .12)]; aB.emos = [(-9, "feliz", 0), (SUBE + .1, "susto", .08)]; aP.salta = aB.salta = [(SUBE + .12, .5, .35)]; aB.giros = [(-9, -160, 0), (EXI + .15, -20, .2)]
def actA(t):
    aP.pon(t); aB.pon(t); u = out(t / LLA); x = -7.4 + 7.4 * u if t < LLA else 0; q = su((t - SUBE) / .3); k = max(0, t - EXI - .25); vA.pon(t, (x + (.6 * math.sin(t * 9) if t > SUBE + .3 and k == 0 else 0) + 9 * k * k, 4.2, -.95), 0, 1 if t < LLA or t > SUBE + .25 else 0, .75 - .75 * su((t - LLA) / .2) + 1.5 * q, 18); pop(sne, t, EXI, 1e9, (0, 0, 7.4), .95, -4, True)
    for i, o in enumerate(chsA): v = (t * 3 + i * .618) % 1; o.location = (x + (-1.8, 1.8)[i % 2] - .4 * math.sin(i * 2.4) - 1.8 * v, 3.3 + .3 * math.sin(i), -.85 + (1.2 + .8 * math.sin(i * 1.7)) * v * (1 - v) * 2) if .35 < t < LLA else (0, 0, -60)
DECORADOS["A"] = (A_, actA, ("#d0dcf0", .3))

# ================= B. El yermo: nada con ruedas =================
B_ = vac((200, 0, 0)); fon(B_, "x_yermo", em=1.0, y=40, w=100, h=100, z=26); caja((60, 40, .4), (0, 12, -.2), matimg("x_tierra", .95, 0, False, (6, 4)), B_, 0); caja((60, 5.4, .06), (0, 1.0, .03), mat("#6a6458", .9), B_, 0); [caja((1.6, .2, .02), (-10 + 3.4 * k, 1.0, .07), mat("#e8d8a0", .8), B_, 0) for k in range(7)]; [roca(B_, x, y, s, "#a89468") for x, y, s in ((-5.4, 5.6, 1.2), (5.6, 6.4, 1.5), (2.8, 8, 1.0))]; cil(.1, 5.2, (-3.9, 3.6, 2.6), mat("#6a5a40", .8), B_, (0, 9, 0)); coB = vac((0, 1.0, 0), B_); cB = coche(coB, (0, 0, .0), "#e2604a", 90, 1.0); ru = [vac((0, 0, -60), B_) for _ in range(4)]; [(cil(.44, .34, (0, 0, 0), mat("#1c1c22", .8), v, (90, 0, 0), bev=.08), cil(.22, .38, (0, 0, 0), mat("#c8ccd8", .3, .7), v, (90, 0, 0))) for v in ru]; vB = Vagon(B_, .78, "#5a8ac8", patas=False, L=5.0); bP = Pj("dev", B_, (-1.9, -1.0, 0), 30, .86); srB = letrero(B_, "x_ruedas", 3.9, 1.29, "#ffffff"); hmB = humo(B_, 16, "#d8c89a", .26); hmB2 = humo(B_, 16, "#d8c89a", .3)
bP.poses = [(-9, "senala", 0), (Z[1] + .9, "manos_arriba", .1), (TRE, "senala", .15), (RUE - .1, "casco", .15)]; bP.emos = [(-9, "feliz", 0), (Z[1] + .8, "susto", .1), (RUE, "pena", .15)]
def actB(t):
    bP.pon(t); k = t - Z[1]; C1 = .8; x = -6 + 6.4 * out(k / C1); g = max(0, k - C1); z = -.42 * su(g / .12); fue = t > TRE - .15; w = max(0, t - TRE + .15); coB.location = (x + 14 * w * w, 1.0 + 2 * w, z) if w < 1.2 else (0, 0, -60); hmB(t, Z[1] + C1 + .05, (.4, .4, .3), 2.2)
    for i, v in enumerate(ru): a = (i % 2) * 2 - 1; v.location = (x + a * 1.05 + a * 3.4 * g, 1.0 - .8 + 1.6 * (i // 2) - (.6 * g if i < 2 else 0), .44 + abs(math.sin(g * 7)) * .8 * max(0, 1 - g)) if g < 1.4 and k > 0 else (0, 0, -60); v.rotation_euler = (0, -(x * 2.2 + a * 8 * g), 0)
    q = t - TRE; vB.pon(t, (0, 1.4, 8.5 - 40 * q * q if q < .45 else 0), 0, 0) if q > 0 else vB.pon(t, (0, 0, -60)); vB.v.location.z = max(0, 8.5 - 42 * q * q) if q > 0 else -60; vB.c.rotation_euler = (0, R(-7 * su((q - .45) / .1)), 0); hmB2(t, TRE + .45, (0, .4, .3), 3.6)
    if q > .45: [setattr(o, "location", (o.location.x, o.location.y - .02, .42)) for o in vB.r]
    pop(srB, t, RUE, 1e9, (0, 0, 6.2), .95, 4, True)
DECORADOS["B"] = (B_, actB, ("#fff0c8", .42)); luz("AREA", (-7, -8, 10), 1150, "#ffeec0", 6, B_, (0, 1, 2)); luz("AREA", (8, -6, 7), 480, "#c0d0e0", 5, B_, (0, 1, 2)); luz("AREA", (0, 10, 12), 800, "#ffe0a0", 6, B_, (0, 1, 2))

# ================= C. El jefe y su maqueta =================
C_ = hab(400, "#8a3a4a", "suelo_osc", 13, 9, 17, "#ffd23f", luces=dict(e=(520, 380, 300), c=("#ffe0c0", "#c0b0ff", "#ffc080"))); mesa(C_, (0, .2, 0), 4.8, 1.8, 1.6, "#4a2a1a"); jC = Pj("jef", C_, (0, 1.7, .15), 0, 1.05); jC.voz = "J"; mvC = Vagon(C_, .26, "#e8604a", patas=False); [caja((.05, .5, .04), (-2 + .25 * k, -.2, 1.63), mat("#5a4030", .8), C_, .01) for k in range(17)]; [caja((4.3, .04, .05), (0, -.2 + y, 1.68), mat("#c8ccd8", .3, .8), C_, .01) for y in (-.17, .17)]; cuadro(C_, (-3.0, 4.36, 6.0), "x_plano", 2.4, 1.6); planta(C_, (4.4, 3.2, 0), 1.6); [caja((.3, .5, 1.0 + .2 * (k % 3)), (3.0 + .34 * k, 3.9, 5.6), mat(COLC[k % 7], .6), C_, .03) for k in range(5)]; caja((2.2, .8, .12), (3.7, 4.0, 5.0), mat("#5a3420", .6), C_, .03)
jC.poses = [(-9, "sent_explica", 0), (UN, "golpe", .1), (UN + .25, "sent_explica", .2)]; jC.emos = [(-9, "serio", 0), (UN, "enfado", .1)]
def actC(t): jC.pon(t); mvC.pon(t, (-1.6 + 1.5 * (t - Z[2]), -.2, 1.62 + .5 * max(0, math.sin(min(1, max(0, (t - UN - .06) / .3)) * math.pi))), 0, 0)
DECORADOS["C"] = (C_, actC, ("#ffd8d0", .34))

# ================= D. El taller del desesperado =================
D_ = vac((600, 0, 0)); cuarto(D_, 13, 9, 17, mat("#4a5a6a", .6), mat("#2f7a8a", .8), zoc="#ffb52e"); tres(D_, e=(560, 420, 300), c=("#fff0d8", "#a0d0ff", "#ffd0a0")); caja((5.4, .2, 3.6), (0, 4.3, 5.8), mat("#a5643a", .6), D_, .06); plano(5.1, 3.28, (0, 4.17, 5.8), matimg("x_plano", .6, .25), D_); mesa(D_, (2.6, 1.6, 0), 2.6, 1.4, 1.6); [caja((.8, .06, 1.0), (rn.uniform(-3.6, 3.4), rn.uniform(-1.6, 3), .04 + .01 * k), mat("#ffffff", .8), D_, .01, (90, 0, 0)) for k in range(0)]; bpl = [bola(rn.uniform(.16, .28), (rn.uniform(-3.6, 3.8), rn.uniform(-1.4, 3.2), .2), mat("#f4f6fa", .8), D_, (1, .9, .85)) for _ in range(22)]; dD = Pj("dev", D_, (0, .3, 0), 0, 1.0); dD.voz = "H"; vg_ = Vagon(D_, .34, patas=False); bmb = vac((0, 0, -60), D_); bola(.42, (0, 0, 0), mat("#ffe27a", .2, 0, 3.5), bmb); cil(.2, .3, (0, 0, -.48), mat("#8a8f9e", .3, .7), bmb); lbD = luz("POINT", (0, -.6, 5.4), 0, "#ffe27a", .4, D_); lnz = [bola(.2, (0, 0, -60), mat("#f4f6fa", .8), D_) for _ in range(4)]
dD.poses = [(-9, "casco", 0), (Z[3] + .5, "manos_arriba", .15), (Z[3] + 1.2, "casco", .2), (Z[5] - .02, "explica", 0), (PON - .1, "olla", .15)]; dD.emos = [(-9, "nervio", 0), (Z[3] + 1.0, "pena", .15), (Z[5] - .02, "pillo", 0), (PON, "feliz", .1)]; dD.giros = [(-9, 0, 0), (Z[3] + .5, 20, .2), (Z[3] + 1.2, -14, .2), (Z[5] - .02, 0, 0)]
def actD(t):
    dD.pon(t); i5 = t >= Z[5] - .05; b = back((t - Z[5] - .05) / .25) if i5 else 0; bmb.location = (1.35, .3, 4.5) if b > 0 and t < PON - .1 else (0, 0, -60); bmb.scale = (max(.01, b),) * 3; lbD.data.energy = 220 * (b > 0)
    vg_.pon(t, (0, .25, 3.62 - .1 + .9 * max(0, 1 - (t - PON + .1) / .2)) if t > PON - .1 else (0, 0, -60), 0, 0); vg_.v.scale = (.42,) * 3
    for i, o in enumerate(lnz): u = (t - Z[3] - .3 - .35 * i) / .6; o.location = ((-1) ** i * 3.2 * u, .3 - 1.5 * u, 2.4 + 3.0 * u - 4.4 * u * u) if 0 < u < 1 else (0, 0, -60)
DECORADOS["D"] = (D_, actD, ("#d0f0f8", .38))

# ================= E. La calle llena de gente =================
E_ = vac((800, 0, 0)); fon(E_, "x_ciudad", em=1.0, y=50, w=170, h=120, z=34); caja((60, 40, .4), (0, 12, -.2), mat("#8a8f9e", .85), E_, 0); caja((60, 5, .06), (0, -.2, .02), mat("#5a5f6e", .85), E_, 0); [caja((.8, 4.4, .03), (-7 + 1.75 * k, -.2, .06), mat("#ffffff", .7), E_, 0) for k in range(9)]; [(caja((3.8, 3, h), (x, 9, h / 2), mat(c, .8), E_, .08), [caja((.8, .1, 1.0), (x + a, 7.46, z), mat("#fff0c0", .4, 0, .6), E_, .03) for a in (-1.1, 0, 1.1) for z in (2.2, 4.2, 6.2) if z < h - .6]) for x, h, c in ((-8.2, 8, "#e8a070"), (-4.1, 10, "#7fb0d8"), (0, 7.6, "#f0d08a"), (4.1, 9.4, "#d88a90"), (8.2, 8.4, "#9fc89a"))]; ge = [Pj(k, E_, (0, 0, 0), 0, .86) for k in ("fan1", "pas", "fan2", "jef", "fan3", "fan4", "pro", "fan1", "fan2", "fan3")]; sge = letrero(E_, "x_idea", 3.6, 1.32, "#161828")
for i, q in enumerate(ge): q.giros = [(-9, 90 if i % 2 else -90, 0)]; q.anda = [(-9, 1e6, 4.6 + .3 * (i % 3))]; q.emos = [(-9, "feliz", 0)]; q.poses = [(-9, "corre" if i in (4, 7) else "pie", 0)]
def actE(t):
    for i, q in enumerate(ge): q.pon(t); u = (t * .22 * (1 + .12 * (i % 3)) + i * .37) % 1; q.raiz.location.x = (-7 + 14 * u) * (1 if i % 2 else -1); q.raiz.location.y = -1.6 + .75 * (i % 5)
    pop(sge, t, GEN, 1e9, (0, 1.0, 6.3), .95, -4, True)
DECORADOS["E"] = (E_, actE, ("#e8f0ff", .42)); luz("AREA", (-7, -8, 11), 1250, "#fff0d2", 6, E_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#bcd4ff", 5, E_, (0, 1, 2)); luz("AREA", (0, 3, 13), 600, "#fff4e0", 5, E_, (0, 0, 2))

# ================= F. El vagón se pone como un guante =================
F_ = vac((1000, 0, 0)); fon(F_, "x_naranja", em=.95, y=30, w=170, h=120, z=30); caja((60, 40, .4), (0, 12, -.2), mat("#ffb870", .6), F_, 0); fP = Pj("pro", F_, (-1.25, 0, 0), 14, 1.0); vF = Vagon(F_, .46, L=5.0, patas=False); chF = [caja((.07, .07, .8), (0, 0, -60), mat("#ffffff", .3, 0, 6), F_, 0, seg=1) for _ in range(12)]; neg = caja((14, .1, 14), (0, -3.6, -60), mat("#05060c", .9), F_, 0); fV = Vagon(F_, .9, L=5.0, patas=False)
POSE["guante"] = dict(bi=(-14, 52, 92), bd=(8, 92, 4), tr=(0, -6, 0), ca=(0, -4, 0)); fP.poses = [(-9, "saluda", 0), (Z[6] + .55, "toca", .2), (PAR + .02, "manos_arriba", .08), (PAR + .5, "ofrece", .2), (BRA + .15, "guante", .12)]; fP.emos = [(-9, "feliz", 0), (PAR, "nervio", .1), (BRA + .2, "susto", .08), (GUA + .25, "feliz", .15)]; fP.mira = [(-9, (0, 0), 0), (BRA, (.9, .1), .15), (GUA + .3, (0, 0), .2)]
def actF(t):
    fP.pon(t); k = t - BRA; bpy.context.view_layer.update(); m_ = F_.matrix_world.inverted() @ fP.mano["d"].matrix_world.translation; ent = su(k / .22); bal = 6 * math.sin((t - BRA) * 5) * (k > .3); vF.pon(t, (m_.x + .85 + 6 * (1 - ent), m_.y, m_.z - .86), 0, 0) if k > -.1 else vF.pon(t, (0, 0, -60)); vF.c.rotation_euler = (0, R(bal * .3), 0); [setattr(o.location, "z", -60) for o in vF.r]; q = t - PAR; neg.location.z = 4 if (0 < q < .09 or .17 < q < .27 or .33 < q < .38) else -60; fV.pon(t, (.9 + 5.5 * (1 - out((t - Z[6]) / .4)), 2.0, 0) if t < PAR + .17 else (0, 0, -60))
    for i, o in enumerate(chF): a = i * .5236; u = (k - .2) / .3; d_ = .8 + 1.6 * out(u); o.location = (m_.x + .4 + d_ * math.cos(a) * .8, m_.y - .9, m_.z + .2 + d_ * math.sin(a)) if 0 < u < 1 else (0, 0, -60); o.rotation_euler = (0, R(90) - a, 0); o.scale = (1, 1, max(.05, 1 - u))
DECORADOS["F"] = (F_, actF, ("#ffe8c8", .42)); luz("AREA", (-6, -8, 9), 1050, "#fff0d8", 5, F_, (0, 0, 2)); luz("AREA", (7, -6, 6), 480, "#c0b0ff", 5, F_, (0, 0, 2)); luz("AREA", (0, 9, 10), 800, "#ffffff", 5, F_, (0, 0, 2))

# ================= G. El túnel: el tren eres tú =================
G_ = vac((1200, 0, 0)); mR = matimg("x_roca", .95, 0, False, (3, 1)); caja((8, 60, .4), (0, 22, -.2), mR, G_, 0); arc = [vac((0, -6 + 3.0 * k, 0), G_) for k in range(16)]
for v in arc: [caja((1.7, 2.9, .5), (4.2 * math.cos(a), 0, .6 + 5.0 * math.sin(a)), mR, v, .06, (0, 90 - math.degrees(a), 0)) for a in [j * math.pi / 10 for j in range(11)]]; bola(.16, (-3.5, -1.2, 3.6), mat("#ffc060", .3, 0, 9), v); bola(.16, (3.5, -1.2, 3.6), mat("#ffc060", .3, 0, 9), v)
tv = [caja((2.6, .32, .12), (0, 0, .06), mat("#5a4030", .8), G_, .03) for _ in range(40)]; [caja((.13, 60, .16), (x, 20, .18), mat("#b8bcc8", .25, .8), G_, .02) for x in (-.8, .8)]; gP = Pj("pro", G_, (0, 0, .1), 0, .92); gV = vac((0, 0, 0), G_); gW = Vagon(gV, .66, L=5.0, patas=False); ser = letrero(G_, "x_erestu", 3.4, 1.12, "#161828"); lgG = [luz("POINT", (x, -1.5, 3.4), 240, "#ffb060", .4, G_) for x in (-2.8, 2.8)]; luz("AREA", (0, -7, 5), 520, "#c0d0ff", 4, G_, (0, 0, 2)); pvG = [caja((.03, 1.4, .03), (0, 0, -60), mat("#ffffff", .3, 0, 4), G_, 0, seg=1) for _ in range(18)]
gP.poses = [(-9, "guante", 0)]; gP.emos = [(-9, "susto", 0), (ERE + .3, "feliz", .2)]; gP.anda = [(-9, 1e6, 15)]
def actG(t):
    gP.pon(t); s = (t * 13) % 3.0; [setattr(v.location, "y", -9 + 3.0 * k + s) for k, v in enumerate(arc)]; [setattr(o.location, "y", -8 + .9 * k + (t * 13) % .9) for k, o in enumerate(tv)]; bpy.context.view_layer.update(); m_ = G_.matrix_world.inverted() @ gP.mano["d"].matrix_world.translation; gV.location = (m_.x + .5, m_.y - .1, m_.z - .95); gW.pon(t, (0, 0, 0), -90, .0); [setattr(o.location, "z", -60) for o in gW.r]; [setattr(l.data, "energy", 240 * (.5 + abs(math.sin(t * 13 / 3 * math.pi)))) for l in lgG]; pop(ser, t, ERE, 1e9, (0, -1.6, 4.45), .6, -4, True)
    for i, o in enumerate(pvG): u = (t * 2.2 + i * .618) % 1; o.location = (3.0 * math.sin(i * 2.4), 14 - 20 * u, 1 + 3.6 * abs(math.cos(i * 1.3)))
DECORADOS["G"] = (G_, actG, ("#8f90c0", .2))

# ================= H. Dentro del vagón: qué suave =================
H_ = vac((1400, 0, 0)); caja((12, 5.4, .3), (0, 0, -.15), mat("#5a6078", .5), H_, 0); caja((12, .3, 3.0), (0, 2.6, 1.5), mat("#dfe6e4", .4), H_, .05); caja((12, .3, 2.6), (0, 2.6, 7.6), mat("#dfe6e4", .4), H_, .05); [caja((.7, .32, 3.4), (-5.6 + 2.8 * k, 2.6, 4.6), mat("#dfe6e4", .4), H_, .1) for k in range(5)]; caja((12, 5.4, .3), (0, 0, 8.6), mat("#c8d0ce", .5), H_, 0); [caja((2.6, .3, .1), (x, -.4, 8.4), mat("#fff6e0", .3, 0, 5), H_, .03) for x in (-3.2, 0, 3.2)]; caja((40, .2, 8), (0, 5.4, 4.6), mat("#141626", .9), H_, 0); fug = [caja((1.8, .1, .16), (0, 5.2, 0), mat(("#ffc060", "#ffffff", "#7fd0ff")[k % 3], .3, 0, 5), H_, .03) for k in range(9)]; caja((8.4, 1.3, .5), (0, 1.8, 1.05), mat("#3fb5a8", .6), H_, .15); caja((8.4, .4, 1.7), (0, 2.35, 2.0), mat("#3fb5a8", .6), H_, .15); cil(.06, 12, (0, -.2, 6.6), mat("#ffd23f", .3, .5), H_, (0, 90, 0)); asa = [vac((-3.6 + 1.2 * k, -.2, 6.6), H_) for k in range(7)]; [(caja((.1, .04, .8), (0, 0, -.4), mat("#2b2f3a", .6), v, .01), caja((.5, .08, .12), (0, 0, -.85), mat("#ffffff", .4), v, .04)) for v in asa]; hP = Pj("pas", H_, (.2, 1.4, .35), 0, 1.0); hP.voz = "L"; hP2 = Pj("fan1", H_, (-2.0, 1.5, .35), 10, .95); hP3 = Pj("fan2", H_, (2.4, 1.5, .35), -8, .95); luz("AREA", (0, -4, 7.6), 560, "#fff0d8", 4, H_, (0, 1.4, 2)); luz("AREA", (-4, -6, 4), 240, "#c0d8ff", 4, H_, (0, 1, 2))
for q, e in ((hP, "feliz"), (hP2, "dormido"), (hP3, "feliz")): q.poses = [(-9, "sentado", 0)]; q.emos = [(-9, e, 0)]
hP.poses = [(-9, "sent_explica", 0)]
def actH(t):
    [q.pon(t) for q in (hP, hP2, hP3)]; [setattr(v, "rotation_euler", (0, R(9 * math.sin(t * 4 + i * .3)), 0)) for i, v in enumerate(asa)]; [setattr(q.raiz.location, "z", q.raiz.location.z + .05 * abs(math.sin(t * 16))) for q in (hP, hP2, hP3)]
    for i, o in enumerate(fug): u = (t * 1.5 + i / 9) % 1; o.location = (9 - 18 * u, 5.2, 3.6 + 2.2 * ((i * .618) % 1))
DECORADOS["H"] = (H_, actH, ("#d8e8f0", .3))

# ================= I. Arriba la calle, abajo el secreto =================
I_ = vac((1600, 0, 0)); fon(I_, "x_ciudad", em=1.0, y=50, w=170, h=90, z=48); caja((60, 8, 1.0), (0, 2, 4.9), mat("#8a8f9e", .8), I_, 0); caja((60, .5, 1.02), (0, -2.0, 4.9), mat("#6a6f7e", .8), I_, 0); caja((60, .4, 6), (0, 5.4, 1.4), matimg("x_roca", .95, 0, False, (8, 1)), I_, 0); caja((60, 8, .6), (0, 2, -1.2), matimg("x_roca", .95, 0, False, (8, 1)), I_, 0); caja((60, .6, 6), (0, -2.0, -4.4), matimg("x_roca", .95, 0, False, (8, 1)), I_, 0); vias(I_, -14, 14, 1.0, -.95); [bola(.18, (-9 + 3 * k, 5.0, 3.4), mat("#ffc060", .3, 0, 8), I_) for k in range(7)]; [luz("POINT", (x, 0, 3.4), 160, "#ffc080", .4, I_) for x in (-4, 0, 4)]; vI = Vagon(I_, .86, patas=True); gi = [Pj(k, I_, (0, 0, 5.4), 0, .72) for k in ("fan1", "jef", "fan2", "fan4", "fan3", "pas")]; [arbol(vac((0, 0, 5.4), I_), x, 4.4, .9) for x in (-3.2, 3.4)]; s6 = letrero(I_, "x_6", 3.0, 1.1, "#161828")
for i, q in enumerate(gi): q.giros = [(-9, 90 if i % 2 else -90, 0)]; q.anda = [(-9, 1e6, 5)]; q.emos = [(-9, "feliz", 0)]; q.poses = [(-9, "movil" if i in (0, 3) else "pie", 0)]
def actI(t):
    for i, q in enumerate(gi): q.pon(t); u = (t * .24 + i * .29) % 1; q.raiz.location = ((-6 + 12 * u) * (1 if i % 2 else -1), -.6 + .8 * (i % 3), 5.4)
    vI.pon(t, (-7.5 + ((t - Z[9]) * 6.4) % 15, 1.0, -.86), 0, 1, .75, 20); pop(s6, t, SEIS, 1e9, (0, -1.6, 9.8), .95, -4, True)
DECORADOS["I"] = (I_, actI, ("#e0e8f4", .34)); luz("AREA", (-7, -8, 15), 1000, "#fff0d2", 6, I_, (0, 1, 6)); luz("AREA", (6, -8, 3), 320, "#a0b8ff", 5, I_, (0, 1, 1))

# ================= K. Cierre: no mires debajo =================
K_ = hab(1800, "#e8b84a", "suelo_claro", 13, 9, 17, "#ffffff", luces=dict(e=(600, 440, 320), c=("#fff4e0", "#c0d8ff", "#ffd0a0"))); cuadro(K_, (-3.0, 4.36, 6.0), "x_plano", 2.3, 1.5); planta(K_, (4.4, 3.2, 0), 1.6); jK = juego(K_, 2.8); cK = confeti(K_, n=80); kP = Pj("pro", K_, (-1.65, -.1, 0), 14, .92); kD = Pj("dev", K_, (1.75, .2, 0), -14, .9); pk_ = []
for x in (-.5, .5): q = vac((x, 0, 1.0), K_); cil(.15, .5, (0, 0, -.25), mat("#33406e", .7), q); k = vac((0, 0, -.5), q); cil(.14, .4, (0, 0, -.16), mat("#33406e", .7), k); caja((.3, .52, .24), (0, -.1, -.38), mat("#ffffff", .4), k, .09); pk_.append((q, k))
kP.poses = [(-9, "saluda", 0), (MIR - .1, "vencida", .2), (MIR + .7, "manos_arriba", .12)]; kP.emos = [(-9, "feliz", 0), (MIR + .5, "susto", .1)]; kP.giros = [(-9, 14, 0), (MIR - .1, 60, .2), (MIR + .7, 20, .15)]; kP.salta = [(MIR + .7, .5, .35)]; kD.poses = [(-9, "jarras", 0), (MIR, "susurra", .2)]; kD.emos = [(-9, "feliz", 0), (MIR, "pillo", .15)]
def actK(t):
    kP.pon(t); kD.pon(t); q = su((t - MIR - .3) / .25); ba = q * (.12 * abs(math.sin(t * 13))); jK(t, Z[10] + .12, 1e9, (0, .6, .3 + 1.0 * q + ba), .95); cK(t, Z[10] + .4)
    for i, (v, k) in enumerate(pk_): w = math.sin(t * 13 + i * math.pi); v.location = ((-.5, .5)[i], .6, 1.42 + ba if q > .05 else -60); v.scale = (1, 1, max(.05, 1.42 * q)); v.rotation_euler = (R(26 * w), 0, 0); k.rotation_euler = (R(-30 * max(0, w)), 0, 0)
DECORADOS["K"] = (K_, actK, ("#fff0d0", .42))

PLANOS = [
 (0, LLA, "A", cam((-2.4, .5, .6), (-.4, .5, .7), (-2.6, 5, 2.0), (.3, 5, 2.0), 13, 13, 4)),
 (LLA, SUBE, "A", cam((1.0, -7.4, 3.2), (.4, -6.8, 3.0), (0, 2, 3.4), (0, 2, 3.3), 27, 28, 5)),
 (SUBE, Z[1], "A", cam((-.5, -8.4, 1.5), (-.1, -8.8, 1.8), (0, 2, 3.4), (0, 2, 3.7), 27, 27, 5)),
 (Z[1], TRE - .1, "B", cam((1.2, -8.2, 3.0), (.5, -7.6, 2.8), (0, 1, 2.9), (0, 1, 2.8), 28, 29, 5)),
 (TRE - .1, Z[2], "B", cam((-1.2, -8.8, 3.2), (-.4, -8.4, 3.2), (0, 1, 3.6), (0, 1, 3.7), 28, 29, 5)),
 (Z[2], Z[3], "C", cam((.6, -5.8, 3.7), (.2, -4.9, 3.6), (0, .8, 3.3), (0, .8, 3.3), 29, 32, 3)),
 (Z[3], Z[4], "D", cam((-1.0, -7.6, 3.8), (-.3, -6.6, 3.7), (0, 1, 3.8), (0, 1, 3.7), 28, 30, 4)),
 (Z[4], GEN - .1, "E", cam((1.4, -9.0, 5.2), (.6, -8.4, 4.8), (0, 1, 3.3), (0, 1, 3.4), 28, 29, 5)),
 (GEN - .1, Z[5], "E", cam((-.8, -7.4, 2.4), (-.3, -7.0, 2.4), (0, .6, 3.7), (0, .6, 3.8), 28, 29, 4)),
 (Z[5], Z[6], "D", cam((.5, -5.2, 3.6), (.2, -4.6, 3.6), (0, .3, 3.6), (0, .3, 3.7), 29, 31, 2.8)),
 (Z[6], BRA - .1, "F", cam((-.4, -6.8, 3.0), (-.4, -6.2, 3.0), (-1.0, 0, 3.2), (-.9, 0, 3.2), 29, 30, 3)),
 (BRA - .1, Z[7], "F", cam((.8, -8.4, 2.8), (.4, -7.8, 2.8), (-.05, 0, 3.0), (-.05, 0, 3.0), 27, 28, 4)),
 (Z[7], ERE - .1, "G", cam((-1.4, -5.6, 3.6), (-.9, -5.2, 3.2), (.3, 2, 2.6), (.3, 2, 2.6), 26, 27, 4)),
 (ERE - .1, Z[8], "G", cam((.6, -6.6, 1.6), (.2, -6.0, 1.8), (.3, 1, 3.0), (.2, 1, 3.0), 26, 27, 4)),
 (Z[8], Z[9], "H", cam((.4, -4.2, 3.9), (.3, -3.4, 3.8), (.1, 1.4, 3.5), (.15, 1.4, 3.5), 28, 30, 3)),
 (Z[9], Z[10], "I", cam((.6, -13.6, 5.4), (.1, -12.6, 5.4), (0, 1, 4.9), (0, 1, 5.0), 28, 29, 8)),
 (Z[10], MIR - .1, "K", cam((.5, -7.4, 3.0), (.2, -7.0, 2.95), (0, 0, 2.95), (0, 0, 2.95), 30, 31, 4)),
 (MIR - .1, FIN + 9, "K", cam((-.3, -7.4, 2.3), (0, -7.0, 2.4), (0, 0, 2.95), (0, 0, 2.95), 30, 31, 4)),
]
