# El juego de los gusanos, de la clase al mundo. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; MIL = kw(0, "millones", -.35); PAS = kw(1, "pasar", -.2); ENG = kw(2, "engancha", -.25); PRO = kw(3, "prohibido", -.2); NOM = kw(4, "nombran", -.35); MAN = kw(4, "manda", -.1); COG = kw(6, "coge", -.2); FER = kw(6, "feria", -.3); OT1 = kw(7, "vale", -.1); OT2 = kw(7, "otra", -.1); PIE = kw(8, "pierde", -.3); REV = kw(9, "revista", -.3); CLA = kw(10, "clase", -.3)
TIPO.update(chi=dict(ropa="#ffb52e", ropa2="#e0901a", pant="#33406e", pelo="#8a5534", piel="#f4cfa8", zap="#ffffff", corte="revuelto", capucha=1), pro=dict(ropa="#7a5a9a", ropa2="#5a4078", pant="#3a3050", pelo="#8b8f9c", piel="#f2c79b", zap="#2a1d18", corte="melena", gafas2=1), dire=dict(ropa="#3a3f55", ropa2="#2a2f42", pant="#2a2f42", pelo="#5a5f6e", piel="#e8b48a", zap="#15151b", corbata="#e23b45", corte="lado", barba="#5a5f6e", ancho=1.15), sel=dict(ropa="#e8604a", ropa2="#c4442f", pant="#26304f", pelo="#1b1b22", piel="#c98a62", zap="#ffffff", corte="corto"), rev=dict(ropa="#23b5a6", ropa2="#178d81", pant="#5b3a28", pelo="#d2a14c", piel="#f4cfa8", zap="#2a1d18", corte="lado", gafas2=1), al1=dict(ropa="#4fc3ff", ropa2="#2f9fd8", pant="#33406e", pelo="#1b1b22", piel="#a86a44", zap="#ffffff", corte="afro"), al2=dict(ropa="#ff7ab0", ropa2="#d95a90", pant="#26304f", pelo="#b5532a", piel="#f4cfa8", zap="#ffd23f", corte="coleta"), al3=dict(ropa="#7fd06a", ropa2="#5fae4a", pant="#4a3a6a", pelo="#2b1c12", piel="#e8b48a", zap="#ffffff", corte="corto"))

# ================= A. En clase, el gusano dispara =================
A_ = hab(0, "#f2d8a8", "suelo_claro", 14, 11, 17, "#7a4a2a", luces=dict(e=(620, 400, 320), c=("#fff0d8", "#ffd9b0", "#b8d8ff"))); caja((8.6, .2, 4.9), (0, 5.3, 5.2), mat("#a56a3a", .6), A_, .08); plano(8.2, 4.6, (0, 5.18, 5.2), matimg("x_pizarra", .7, .15), A_); mesa(A_, (0, .6, 0), 4.6, 1.7, 1.9, "#7a4a2a"); pa = Pj("pro", A_, (-2.15, 1.75, 0), 24, 1.0); gu = Gusano(A_, "#ff9ab0", 1.0, "#e23b45"); bz = bazuca(A_, s=1.15); coh = cohete(A_, 1.2); bm = boom(A_, 34, .5); sp = letrero(A_, "x_pro", 3.8, 1.44, "#ffffff"); sm = letrero(A_, "x_mill", 4.0, 1.52, "#161828"); mo = lluvia(A_, lambda k: moneda(A_), 90, (-5, 5), (-3, 4), (0, 13), 7, 6); [silla(A_, (x, -3.0, 0), 180, c) for x, c in ((-3.2, "#4fc3ff"), (3.2, "#ff7ab0"))]; DIS_ = Z[0] + .8; pap = [caja((.5, .02, .7), (0, 0, -60), mat("#ffffff", .7), A_, .004, seg=1) for _ in range(16)]
pa.poses = [(-9, "senala", 0), (DIS_ + .15, "manos_arriba", .1), (MIL + .2, "casco", .2)]; pa.emos = [(-9, "enfado", 0), (DIS_ + .1, "susto", .08)]; pa.mira = [(-9, (.7, .1), 0), (MIL, (.3, .8), .2)]; pa.salta = [(DIS_ + .25, .8, .5)]
def actA(t):
    pa.pon(t); k = t - DIS_; rc = math.exp(-max(0, k) * 6) * (k > 0); gu.pon(t, (.9 + .5 * rc, .5, 1.95), 40 if k < .9 else 10, 1 + .15 * rc, "a3" if k < .8 else "risa", -.6 if k < .9 else 0, .3)
    bz.location = (.35 + .7 * rc, .1, 3.0 + .1 * math.sin(t * 6)); bz.rotation_euler = (R(-38), 0, R(188 + 14)); u = k / .28; coh.location = (.2 - .1 * u, .6 + 4.2 * u, 3.6 + 2.6 * u) if 0 <= u < 1 else (0, 0, -60); coh.rotation_euler = (R(-40), 0, R(180)); bm(t, DIS_ + .28, (0, 4.4, 6.2), 3.4, .8)
    pop(sp, t, .04, DIS_ + .28, (0, 3.6, 6.3), .95, -4, True); pop(sm, t, MIL, 1e9, (0, 1.4, 6.3), .95, -4, True); mo(t if t > MIL else -99) if t > MIL else [setattr(o, "location", (0, 0, -60)) for o in ()]
    for i, o in enumerate(pap): q = k - .28; o.location = (3 * math.sin(i * 2.4) * min(1, q * 2), 3.6 - 2.4 * abs(math.cos(i)), 6.4 + 1.5 * math.sin(i * 1.7) * min(1, q * 3) - 1.4 * q) if 0 <= q < 3 else (0, 0, -60); o.rotation_euler = (t * 3 + i, t * 2, i)
def _mon(g=mo):   # escondidas antes de tiempo
    return g
DECORADOS["A"] = (A_, actA, ("#ffe6c8", .38))

# ================= B. La calculadora gigante =================
B_ = vac((200, 0, 0)); fon(B_, "x_teal", em=.9, y=40, w=130, h=100, z=30); caja((60, 40, .4), (0, 12, -.2), mat("#2a8a90", .6), B_, 0); ca = vac((0, 1.2, 0), B_, (-14, 0, 0)); caja((6.6, 1.3, 10.6), (0, .6, 5.3), mat("#2b2f45", .4), ca, .4); caja((5.7, .16, 3.0), (0, -.06, 8.4), mat("#14161f", .3), ca, .1); plano(5.4, 2.7, (0, -.16, 8.4), matimg("x_lcd", .4, .5), ca); px = mat("#22301c", .6); terr = [caja((.3, .04, .3 + .3 * int(1.6 + 1.5 * math.sin(k * .7))), (-2.55 + .3 * k, -.2, 7.2 + .15 * int(1.6 + 1.5 * math.sin(k * .7))), px, ca, 0, seg=1) for k in range(18)]; tq = [[caja((.5, .04, .2), (x, -.2, z), px, ca, 0, seg=1), caja((.2, .04, .2), (x, -.2, z + .2), px, ca, 0, seg=1)] for x, z in ((-2.2, 8.35), (2.1, 7.95))]; bal = [caja((.14, .04, .14), (0, 0, -60), px, ca, 0, seg=1) for _ in range(7)]; exp_ = [caja((.16, .04, .16), (0, 0, -60), px, ca, 0, seg=1) for _ in range(9)]; tec = []
for f_ in range(4):
    for c_ in range(4): v = vac((-2.1 + 1.4 * c_, -.05, 5.7 - 1.32 * f_), ca); caja((1.14, .5, 1.02), (0, 0, 0), mat("#ff8a2f" if c_ == 3 else "#e6eaf4", .35), v, .14); letra(("7", "8", "9", "+", "4", "5", "6", "−", "1", "2", "3", "×", "0", ".", "=", "÷")[f_ * 4 + c_], .62, mat("#ffffff" if c_ == 3 else "#2b2f45", .4), v, (0, -.3, -.22), .06); tec.append(v)
cB = Pj("chi", B_, (0, -1.5, 0), 150, .86); PAR = [Z[1] + .35 + .55 * k for k in range(6)]
cB.poses = [(-9, "pie", 0)] + [(q - .08, ("golpe", "golpe_arriba")[k % 2], .08) for k, q in enumerate(PAR)] + [(PAS + .4, "triunfo", .2)]; cB.emos = [(-9, "feliz", 0)]; cB.salta = [(q - .2, .6, .3) for q in PAR]; cB.sitio = [(-9, (-1.8, -1.6, 0), 0)] + [(q - .2, ((-1.4, .4, 1.6, -.2, -1.6, .3)[k], -1.6, 0), .25) for k, q in enumerate(PAR)]; cB.giros = [(-9, 165, 0), (PAS + .35, 10, .25)]
def actB(t):
    cB.pon(t); k = t - Z[1]
    for i, v in enumerate(tec): d_ = max([math.exp(-abs(t - q) * 14) for j, q in enumerate(PAR) if (12, 10, 11, 9, 8, 13)[j] == i] or [0]); v.location.y = -.05 + .22 * d_
    u = (k * .9) % 1.15; s = 1 if int(k * .9 / 1.15) % 2 == 0 else -1
    for i, o in enumerate(bal): q = u - .035 * i; o.location = (s * (-2.1 + 4.2 * q), -.22, 8.5 + 2.9 * q * (1 - q) - .3 * q) if 0 < q < 1 and i % 2 == 0 else (0, 0, -60)
    for i, o in enumerate(exp_): q = (u - 1) / .15; o.location = (s * 2.1 + .6 * q * math.cos(i * .7), -.23, 8.2 + .6 * q * math.sin(i * .7)) if q > 0 else (0, 0, -60)
DECORADOS["B"] = (B_, actB, ("#c8f0e8", .4)); luz("AREA", (-7, -8, 10), 1100, "#fff0d2", 6, B_, (0, 1, 4)); luz("AREA", (8, -6, 7), 480, "#ff9ad0", 5, B_, (0, 1, 4)); luz("AREA", (0, 9, 13), 700, "#fff4e0", 5, B_, (0, 1, 5))

# ================= C. La isla de los gusanos (dentro del juego) =================
C_ = vac((400, 0, 0)); fon(C_, "x_isla", em=1.0, y=46, w=160, h=130, z=34); aC = agua(C_, 60, 40, mat("#3a4ab0", .15, .1), 40, 40, (0, 8)); tie = [mat("#8a5a3a", .9), mat("#7ac04a", .8)]; [(bola(r_, (x, 1.4, z), tie[0], C_, (1, .7, .9)), bola(r_ * .98, (x, 1.36, z + .2), tie[1], C_, (.98, .7, .84))) for x, z, r_ in ((-3.4, .4, 2.2), (-1.2, -.4, 2.0), (1.2, -.3, 1.9), (3.4, .6, 2.1), (5.4, -.2, 1.9), (-5.6, -.2, 1.9))]; g1 = Gusano(C_, "#ff9ab0", .92, "#e23b45"); g2 = Gusano(C_, "#ffc09a", .92, "#3f7ae0"); b1 = bazuca(C_, s=.95); cC = [cohete(C_, 1.0) for _ in range(2)]; bC = boom(C_, 30, .42); est = estrellas(C_, 40, 20, (12, 28), (24, 30), 3); sil2 = [caja((.5, .3, .36), (0, 0, -60), mat("#5a3a22", .9), C_, .08) for _ in range(12)]; T1 = Z[2] + .45
def actC(t):
    aC(t, -.6, .16, 2.2); k = t - T1; rc = math.exp(-max(0, k) * 6) * (k > 0); g1.pon(t, (-2.9 - .3 * rc, .2, 2.0), 50, 1, "a3" if k < .5 else "risa", .7, .2); b1.location = (-2.2 - .5 * rc, -.2, 3.1); b1.rotation_euler = (R(-32), 0, R(90)); u = k / .75; co_ = cC[0]
    co_.location = (-1.6 + 4.6 * u, -.2, 3.6 + 5.6 * u * (1 - u) - .6 * u) if 0 <= u < 1 else (0, 0, -60); co_.rotation_euler = (R(-50 + 100 * cl(u)), 0, R(90)); h = k - .75; bC(t, T1 + .75, (3.0, -.1, 3.0), 2.6, .7)
    g2.pon(t, (2.9 + (0 if h < 0 else 2.2 * h), .2, 2.1 if h < 0 else 2.1 + 9 * h - 7 * h * h), -50, 1, "o" if u > .1 else "cerrada", -.7, .4); g2.v.rotation_euler = (0, 0 if h < 0 else 9 * h, R(-50))
    for i, o in enumerate(sil2): o.location = (3.0 + 3.2 * h * math.cos(i * .53), -.4 - h, 2.6 + (4 + 2 * math.sin(i)) * h * 1.4 - 8 * h * h) if 0 <= h < 1.3 else (0, 0, -60); o.rotation_euler = (h * 6 + i, h * 4, i)
DECORADOS["C"] = (C_, actC, ("#ffd0c0", .4)); luz("AREA", (-7, -8, 10), 1150, "#ffe6c0", 6, C_, (0, 1, 2)); luz("AREA", (8, -6, 5), 520, "#b08aff", 5, C_, (0, 1, 2)); luz("AREA", (0, 11, 9), 900, "#ff9a80", 6, C_, (0, 1, 2))

# ================= D. El pasillo del instituto =================
D_ = vac((600, 0, 0)); cuarto(D_, 14, 11, 17, matimg("suelo_claro", .3, 0, False, (3, 3)), mat("#e6ecd8", .8), zoc="#3f80c4"); tres(D_, e=(560, 420, 300), c=("#fff4e0", "#c0d8ff", "#ffd0a0")); plano(13.6, 6.0, (0, 5.3, 3.1), matimg("x_taquilla", .4, .1, False, (2, 1)), D_); mesa(D_, (0, .5, 0), 2.6, 1.4, 1.5); mD = monitor(D_, (0, .4, 1.52), ["x_juego"], 0, 1.15); mon_g = vac((0, 0, 0), D_); cua = [Pj(n, D_, (x, y, 0), g, .86) for n, x, y, g in (("chi", -1.75, -.1, 60), ("al1", 1.75, -.1, -60), ("al2", -2.9, 1.4, 60), ("al3", 2.9, 1.4, -60), ("fan2", -1.2, 2.2, 30), ("fan1", 1.2, 2.2, -30), ("fan4", -3.8, 3.2, 50), ("fan3", 3.8, 3.2, -50))]; dD = Pj("dire", D_, (0, -.6, 0), 0, 1.05); dD.voz = "A"; spD = letrero(D_, "x_pro", 4.0, 1.52, "#ffffff"); cin = [caja((8.4, .06, .34), (0, -.95, z), mat("#ffd23f", .5, 0, .3), D_, .02, (0, g, 0)) for z, g in ((2.3, 12), (3.0, -14))]
fiesta(cua, ENG, Z[3], .55, .5)
for i, q in enumerate(cua): q.emos = [(-9, "feliz", 0), (Z[3] + .1, "susto", .08), (PRO, "pena", .1)]; q.poses += [(Z[3] + .05 * i, "pie", .12), (PRO + .1, "triste", .25)]; q.giros = [(-9, q.giro, 0), (Z[3] + .05, q.giro * .4, .15)]
dD.poses = [(-9, "jarras", 0), (PRO, "cruza", .14)]; dD.emos = [(-9, "enfado", 0)]; dD.sitio = [(-9, (5, -1.0, 0), 0), (Z[3], (0, -1.3, 0), .28)]; dD.salta = [(PRO - .15, .5, .3)]
def actD(t):
    [q.pon(t) for q in cua]; dD.pon(t); pop(spD, t, PRO, 1e9, (0, 1.6, 6.6), 1.0, -4, True)
    for i, o in enumerate(cin): s = out((t - PRO - .08 * i) / .2); o.location = ((-9 + 9 * s) * (1, -1)[i], .2, (2.2, 3.2)[i]) if t > PRO + .08 * i else (0, 0, -60)
DECORADOS["D"] = (D_, actD, ("#e8f0ff", .4))

# ================= E. La revista gigante =================
E_ = vac((800, 0, 0)); fon(E_, None, "#5a2a6a", .35, y=30, w=220, h=160); caja((60, 40, .4), (0, 12, -.2), mat("#7a3a86", .6), E_, 0); rv = vac((0, 3.6, 0), E_, (-8, 0, 0)); caja((5.9, .5, 8.1), (0, .3, 4.15), mat("#fff6e4", .7), rv, .05); plano(5.7, 7.86, (0, 0, 4.15), matimg("x_premios", .6, .3), rv); tpv = vac((-2.95, -.06, 4.15), rv); caja((5.9, .08, 8.1), (2.95, 0, 0), mat("#f05a3c", .5), tpv, .02); plano(5.7, 7.86, (2.95, -.06, 0), matimg("x_tapa", .5, .3), tpv); cE = Pj("chi", E_, (0, -.6, 0), 180, .9); cE.voz = "H"; sob = vac((0, 0, -60), E_); caja((1.4, .1, .95), (0, 0, 0), mat("#ffffff", .6), sob, .03); [caja((.82, .03, .04), (x * .32, -.07, .14), mat("#c8ccd8", .6), sob, 0, (0, x * 38, 0)) for x in (-1, 1)]; cil(.12, .05, (0, -.07, -.06), mat("#e23b45", .4), sob, (90, 0, 0)); lnE = luz("SPOT", (0, -4, 7), 1400, "#fff0c0", .4, E_, (0, 3.4, 6.6), 26)
cE.poses = [(-9, "tira", 0), (MAN + .5, "pie", .2), (NOM - .4, "agarra", .2), (NOM + .3, "casco", .2), (Z[5] + .02, "explica", .2)]; cE.emos = [(-9, "feliz", 0), (NOM, "susto", .1), (Z[5], "pena", .1)]; cE.giros = [(-9, 170, 0), (Z[5] - .02, 0, .02)]; cE.mira = [(-9, (0, .6), 0), (Z[5], (0, .1), .1)]
def actE(t):
    cE.pon(t); u = (t - MAN) / .6; sob.location = (.5 - .5 * u, -1.0 + 3.8 * u, 2.4 + 2.6 * u + 1.6 * u * (1 - u)) if t < MAN + .6 and u > 0 else ((.5, -1.0, 2.4) if t <= MAN else (0, 0, -60)); sob.rotation_euler = (0, u * 9 if u > 0 else 0, 0); a = su((t - MAN - .75) / .5); tpv.rotation_euler = (0, 0, R(-150 * a)); v = cl((t - MAN - 1.3) / max(.4, NOM - MAN - 1.1)); lnE.rotation_euler = (Vector((0, 3.4, 6.7 - 5.6 * v)) - Vector((0, -4, 7))).to_track_quat("-Z", "Y").to_euler()
DECORADOS["E"] = (E_, actE, ("#e0b8ff", .34)); luz("AREA", (-6, -8, 9), 720, "#ffe0c8", 5, E_, (0, 1, 3)); luz("AREA", (7, -6, 6), 420, "#c08aff", 5, E_, (0, 1, 3)); luz("AREA", (0, 9, 11), 700, "#ff9ad0", 5, E_, (0, 0, 3))

# ================= F. Tres puertas y Londres =================
F_ = hab(1000, "#d8a86a", "suelo_osc", 15, 10, 17, "#ffffff"); pF = [puerta(F_, (x, 4.6, 0), 2.3, 4.5, c, 0, "#fff6e4") for x, c in ((-3.5, "#3a6fd8"), (0, "#2f8f5a"), (3.5, "#c4523c"))]; [caja((2.2, .1, 4.4), (x, 4.75, 2.2), mat("#3a2a20", .8), F_, 0) for x in (-3.5, 0, 3.5)]; sF = [letrero(F_, "x_no", 1.7, 1.28, "#ffffff") for _ in range(3)]; cF = Pj("chi", F_, (0, .4, 0), 180, .92); qF = (COG - Z[6]) / 3; dqf = lambda p_: (caja((1.25, .16, 1.25), (0, 0, 0), mat("#2b4bd0", .35), p_, .05), caja((.6, .18, .42), (.05, 0, .4), mat("#c8ccd8", .2, .8), p_, .02), caja((.9, .18, .5), (0, 0, -.3), mat("#ffffff", .6), p_, .02)); hf = vac((0, -.5, .4), cF.tr); dqf(hf)
cF.poses = [(-9, "abraza", 0)]; cF.emos = [(-9, "nervio", 0), (Z[6] + .3, "pena", .15)]; cF.sitio = [(-9, (-3.5, 1.4, 0), 0)] + [(Z[6] + qF * k - .15, ((-3.5, 0, 3.5)[k], 1.4, 0), .2) for k in (1, 2)]; cF.salta = [(Z[6] + qF * k + .12, .3, .25) for k in range(3)]
def actF(t):
    cF.pon(t)
    for k in range(3): a = Z[6] + qF * k; pF[k](70 * (1 - su((t - a - .05) / .12)) if t > a - .3 else 70); pop(sF[k], t, a + .14, 1e9, ((-3.5, 0, 3.5)[k], 4.0, 5.6), .95, (-6, 5, -4)[k], True)
DECORADOS["F"] = (F_, actF, ("#ffe0c0", .36))
G_ = vac((1200, 0, 0)); fon(G_, "x_ciudad", em=.9, y=40, w=90, h=60, z=24); fon(G_, "x_londres", em=.9, y=60, w=200, h=140, z=40); caja((70, 40, .4), (0, 12, -.2), mat("#8a90a0", .7), G_, 0); [caja((1.4, .5, .04), (-9 + 3 * k, -2.0, .02), mat("#ffffff", .7), G_, 0) for k in range(8)]; to = vac((3.6, 12, 0), G_); caja((2.4, 2.4, 13), (0, 0, 6.5), mat("#c8a868", .7), to, .1); caja((2.9, 2.9, 2.9), (0, 0, 13.4), mat("#d8b878", .7), to, .1); cil(1.15, .1, (0, -1.5, 13.4), mat("#ffffff", .4, 0, .6), to, (90, 0, 0)); [caja((.1, .06, .9), (0, -1.6, 13.4 + .35), mat("#1a1c30", .4), to, .01), caja((.6, .06, .1), (.25, -1.6, 13.4), mat("#1a1c30", .4), to, .01)]; cil(1.6, 3.2, (0, 0, 16.4), mat("#4a6a5a", .5), to, r2=.05, v=4); bus = vac((-9, 3.4, 0), G_); caja((5.6, 1.9, 4.2), (0, 0, 2.5), mat("#d8262f", .3), bus, .25); [caja((.95, .06, .95), (-2.0 + 1.3 * k, -.97, z), mat("#bfe0ff", .1, .1, .4), bus, .05) for k in range(4) for z in (1.9, 3.7)]; [rueda(bus, (x, -.9, .55), .55, .3).__setattr__("rotation_euler", (0, 0, R(90))) for x in (-1.8, 1.8)]; cG = Pj("chi", G_, (0, -.6, 0), 70, 1.0); hg = vac((0, -.5, .4), cG.tr); dqf(hg); sFe = letrero(G_, "x_feria", 4.4, 1.28, "#ffd23f"); llG = lluvia(G_, lambda k: caja((.015, .015, .5), (0, 0, 0), mat("#e8f0ff", .4, 0, .5), G_, 0, seg=1), 110, (-7, 7), (-4, 6), (0, 12), 13)
cG.poses = [(-9, "abraza", 0), (FER + .15, "senala" if False else "abraza", .2)]; cG.emos = [(-9, "serio", 0), (FER, "feliz", .1)]; cG.anda = [(COG, FER, 5.5)]; cG.sitio = [(-9, (-3.2, -.6, 0), 0), (COG + .02, (0, -.6, 0), max(.4, FER - COG - .05))]; cG.giros = [(-9, 80, 0), (FER, 8, .25)]
def actG(t): cG.pon(t); bus.location.x = -11 + 6.5 * (t - COG); llG(t); pop(sFe, t, FER, 1e9, (0, 1.4, 6.6), .95, -3, True)
DECORADOS["G"] = (G_, actG, ("#d8e0f0", .5)); luz("AREA", (-7, -8, 10), 900, "#f0f4ff", 6, G_, (0, 1, 2)); luz("AREA", (8, -6, 7), 480, "#ffd8b0", 5, G_, (0, 1, 2)); luz("AREA", (0, 9, 12), 600, "#e8f0ff", 5, G_, (0, 1, 3))

# ================= H. El puesto de la feria: otra, y otra más =================
H_ = vac((1400, 0, 0)); cuarto(H_, 14, 11, 17, mat("#3a2a5a", .4), mat("#241a44", .8), zoc="#ffd23f"); tres(H_, e=(520, 420, 420), c=("#ffe6d0", "#7f9cff", "#ff7ad0")); [caja((1.2, .1, 6.5), (-6 + 2.0 * k, 5.2, 9.6), mat(("#ff5a8a", "#ffd23f")[k % 2], .5, 0, .25), H_, .04) for k in range(7)]; mesa(H_, (0, .1, 0), 4.0, 1.5); mH = monitor(H_, (1.5, .1, 1.78), ["x_juego"], 118, .82); teclado(H_, (-.4, -.3, 1.78)); lH = Pj("sel", H_, (-.4, 1.45, .1), 8, .98); lH.voz = "L"; cH3 = Pj("chi", H_, (2.9, .5, 0), -40, .9); vas = [cil(.18, .44, (-1.6 - .02 * (k % 2), .1, 2.0 + .4 * k), mat(("#ffffff", "#ff8a2f")[k % 2], .5), H_, r2=.22) for k in range(6)]; rl = vac((-2.6, 5.0, 7.0), H_); cil(.95, .16, (0, 0, 0), mat("#ffffff", .4, 0, .25), rl, (90, 0, 0)); ag = [vac((0, -.14, 0), rl) for _ in range(2)]; caja((.1, .05, .5), (0, 0, .25), mat("#1a1c30", .4), ag[0], .01); caja((.07, .05, .76), (0, 0, .38), mat("#e23b45", .4), ag[1], .01); OM = TT[7] + FR[7]["w"][-2][1] - .15
lH.poses = [(-9, "sent_explica", 0), (Z[7] + .75, "escribe", .15)]; lH.emos = [(-9, "serio", 0), (OT1, "feliz", .1), (OM, "fijo", .1)]; lH.mira = [(-9, (.6, -.3), 0)]; cH3.poses = [(-9, "ofrece", 0), (OT2, "abraza", .2), (OM, "triunfo", .15)]; cH3.emos = [(-9, "nervio", 0), (OT2, "feliz", .15)]; cH3.salta = [(OM + .05, .5, .4)]
def actH(t):
    lH.pon(t); cH3.pon(t); q = 0 if t < OT1 else 1 + 1.6 * (t - OT1); ag[1].rotation_euler = (0, 6.28 * q * 1.4, 0); ag[0].rotation_euler = (0, 6.28 * q * .3 + 1, 0)
    for i, o in enumerate(vas): s = back((t - OT1 - .22 * i) / .15); o.scale = (max(.01, s),) * 3
DECORADOS["H"] = (H_, actH, ("#b8a8ff", .34))

# ================= I. Fichado… y sin teléfono =================
I_ = hab(1600, "#3f9a8a", "suelo_claro", 14, 11, 17, "#fff6e0", luces=dict(e=(600, 420, 300), c=("#fff4e0", "#b8d8ff", "#ffd0a0"))); mesa(I_, (0, 1.0, 0), 4.2, 1.6, 1.5); planta(I_, (4.6, 3.6, 0), 1.6); sfi = letrero(I_, "x_fich", 3.8, 1.44, "#161828"); snu = letrero(I_, "x_num", 4.0, 1.36, "#161828"); i1 = Pj("sel", I_, (-1.35, -.5, 0), 40, 1.0); i2 = Pj("chi", I_, (1.35, -.5, 0), -40, .94); cfi = confeti(I_, n=90); caj = [caja((1.2, .8, .8), (x, 4.4, .45 + .84 * z), mat(("#ffb52e", "#e8604a", "#4fc3ff")[(z + int(x)) % 3], .5), I_, .05) for x in (-4.4, -3.0) for z in range(3)]; hoj = [caja((.55, .02, .75), (0, 0, -60), mat(("#ffffff", "#ffe9a8")[k % 2], .7), I_, .004, seg=1) for k in range(34)]
i1.poses = [(-9, "ofrece", 0), (PIE - .15, "casco", .15), (PIE + .6, "agarra", .15), (PIE + 1.0, "manos_arriba", .15)]; i1.emos = [(-9, "feliz", 0), (PIE - .15, "susto", .08)]; i1.giros = [(-9, 55, 0), (PIE - .15, 0, .15)]; i1.mira = [(-9, (.4, 0), 0), (PIE, (-.8, -.4), .1), (PIE + .5, (.8, -.4), .1), (PIE + .95, (0, 0), .1)]; i1.sitio = [(-9, (-1.35, -.5, 0), 0), (PIE - .15, (0, -.4, 0), .25)]; i2.poses = [(-9, "ofrece", 0), (Z[8] + .5, "triunfo", .15)]; i2.emos = [(-9, "feliz", 0)]; i2.giros = [(-9, -55, 0)]; i2.salta = [(Z[8] + .5, .6, .4)]; i2.sitio = [(-9, (1.35, -.5, 0), 0), (Z[8] + 1.05, (8, -.5, 0), .5)]
def actI(t):
    i1.pon(t); i2.pon(t); cfi(t, Z[8] + .1) if t < PIE - .1 else cfi(t, 1e9); pop(sfi, t, Z[8] + .05, PIE - .25, (0, 1.6, 6.2), .95, -5, True); pop(snu, t, PIE + .2, 1e9, (0, 1.6, 6.3), .95, 4, True); k = t - PIE + .1
    for i, o in enumerate(hoj): u = (k * .8 + i * .07) % 1.2; o.location = (3.6 * math.sin(i * 2.1) * (.4 + u), .6 + 1.6 * math.cos(i * 1.7), 1.6 + 7 * u * (1.25 - u)) if k > .07 * i * .4 else (0, 0, -60); o.rotation_euler = (t * 3 + i, t * 2.3 + i, i)
DECORADOS["I"] = (I_, actI, ("#d8fff0", .38))

# ================= J. Llamando a la revista =================
J_ = vac((1800, 0, 0)); [caja((7, .4, 17), (x, 5, 8.5), mat(c, .8), J_, 0) for x, c in ((-3.5, "#3f9a8a"), (3.5, "#f05a3c"))]; [caja((7, 14, .3), (x, 0, -.15), mat(c, .5), J_, 0) for x, c in ((-3.5, "#2f7a6e"), (3.5, "#c8442c"))]; caja((.3, 9, 17), (0, 5.0, 8.5), mat("#ffffff", .5), J_, .04); tres(J_, e=(600, 440, 300), c=("#fff4e0", "#c0d8ff", "#ffd0a0")); srv = letrero(J_, "x_revista", 2.7, .9, "#ffffff"); j1 = Pj("sel", J_, (-1.3, -.4, 0), 14, .9); j2 = Pj("rev", J_, (1.3, -.4, 0), -14, .9); [caja((.2, .24, .84), (0, -.1, .1), mat("#1a1c24", .3), q.mano["d"], .06) for q in (j1, j2)]; ond = [cil(.3, .03, (0, 0, -60), mat("#ffd23f", .4, 0, 1.2), J_, (90, 0, 0)) for _ in range(4)]; pil = [caja((1.1, .8, .12), (3.3, 2.6, .1 + .13 * k), mat(("#f05a3c", "#ffffff", "#ffd23f")[k % 3], .5), J_, .02, (0, 0, 7 * math.sin(k * 3))) for k in range(16)]
j1.poses = [(-9, "movil", 0)]; j1.emos = [(-9, "nervio", 0), (REV + .3, "pillo", .15)]; j1.mira = [(-9, (.6, 0), 0)]; j2.poses = [(-9, "movil", 0), (REV + .35, "susurra", .2)]; j2.emos = [(-9, "feliz", 0), (REV + .3, "susto", .1), (REV + .9, "pena", .2)]; j2.salta = [(REV + .3, .35, .25)]; j2.mira = [(-9, (0, 0), 0), (REV + .5, (.8, -.5), .15)]
def actJ(t):
    j1.pon(t); j2.pon(t); pop(srv, t, REV, 1e9, (1.9, 1.2, 5.7), .95, 4, True)
    for i, o in enumerate(ond): u = (t * 1.2 + i / 4) % 1; o.location = (-1.0 + 2.0 * u, -1.0, 3.2 + .9 * math.sin(u * math.pi)); o.scale = (.35 + .2 * math.sin(t * 9 + i),) * 3
DECORADOS["J"] = (J_, actJ, ("#fff0e0", .38))

# ================= K. Cierre: la isla con la caja =================
K_ = vac((2000, 0, 0)); fon(K_, "x_cielo", em=1.0, y=46, w=160, h=150, z=34); aK = agua(K_, 60, 40, mat("#2f9fd8", .12, .1), 40, 40, (0, 8)); bola(5.2, (0, 1.4, -4.4), mat("#8a5a3a", .9), K_, (1.25, .8, 1)); bola(5.2, (0, 1.36, -4.2), mat("#7ac04a", .8), K_, (1.22, .78, 1)); jK = juego(K_, 2.9); cK = confeti(K_, n=100); k1 = Gusano(K_, "#ff9ab0", .95, "#e23b45"); k2 = Gusano(K_, "#ffc09a", .95, "#3f7ae0"); bk = bazuca(K_, s=.9); kp = Pj("pro", K_, (0, 2.6, -3), 0, 1.05); nubes(K_, [(-6, 26, 13, 1.4), (6, 28, 16, 1.6), (0, 30, 20, 1.3)])
kp.poses = [(-9, "jarras", 0)]; kp.emos = [(-9, "enfado", 0)]; kp.sitio = [(-9, (0, 2.0, -5), 0), (CLA, (0, 1.9, 1.7), .3)]
def actK(t):
    aK(t, -.7, .16, 2.0); kp.pon(t); s = t > CLA + .1; j = .3 * abs(math.sin(t * 7)) if not s else 0; k1.pon(t, (-1.9, -.7, .5 + j), 25, 1 if not s else .55, "risa" if not s else "o", .2, 0 if not s else .8); k2.pon(t, (1.9, -.7, .5 + .3 * abs(math.cos(t * 7)) * (not s)), -25, 1 if not s else .55, "risa" if not s else "o", -.2, 0 if not s else .8); bk.location = (-1.2, -1.2, 1.7) if False else (0, 0, -60)
    jK(t, Z[10] + .12, 1e9, (0, .1, .95), .95); cK(t, Z[10] + .3)
DECORADOS["K"] = (K_, actK, ("#dff0ff", .44)); luz("AREA", (-7, -8, 10), 1250, "#fff0d2", 6, K_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#bcd4ff", 5, K_, (0, 1, 2)); luz("AREA", (0, 11, 12), 900, "#fff4e0", 6, K_, (0, 1, 2))

PLANOS = [
 (0, DIS_ + .5, "A", cam((1.3, -7.6, 3.6), (.6, -6.8, 3.7), (-.2, 1.4, 3.9), (-.2, 1.4, 4.1), 28, 29, 4)),
 (DIS_ + .5, Z[1], "A", cam((-1.0, -7.4, 3.4), (-.3, -8.0, 3.7), (-.2, 1.2, 3.8), (-.1, 1.2, 4.0), 28, 28, 4)),
 (Z[1], PAS, "B", cam((1.4, -11.4, 4.0), (.6, -10.4, 4.6), (0, 0, 5.2), (0, 0, 5.4), 28, 29, 5)),
 (PAS, Z[2], "B", cam((-.8, -7.0, 2.2), (-.4, -6.4, 2.2), (0, 0, 3.4), (0, 0, 3.4), 29, 30, 4)),
 (Z[2], ENG, "C", cam((.8, -10.4, 4.6), (0, -9.6, 4.6), (0, 0, 3.8), (.3, 0, 4.0), 27, 28, 5)),
 (ENG, Z[3], "D", cam((1.1, -7.0, 3.8), (.4, -6.2, 3.7), (0, .8, 3.2), (0, .8, 3.2), 29, 30, 4)),
 (Z[3], Z[4], "D", cam((-.5, -6.4, 3.0), (-.2, -5.4, 3.2), (0, 0, 3.4), (0, 0, 3.8), 29, 30, 3)),
 (Z[4], MAN + .7, "E", cam((1.7, -7.4, 3.6), (.9, -7.4, 3.8), (0, 1.8, 3.9), (0, 1.8, 4.2), 27, 28, 4)),
 (MAN + .7, NOM + .1, "E", cam((-.8, -7.0, 4.6), (-.3, -6.4, 4.2), (0, 3, 5.2), (0, 3, 4.4), 28, 30, 5)),
 (NOM + .1, Z[5], "E", cam((.5, -5.6, 2.9), (.3, -4.6, 2.9), (.05, -.2, 3.0), (.05, -.2, 3.0), 30, 32, 3)),
 (Z[5], Z[6], "E", cam((.4, -5.4, 3.1), (.2, -4.6, 3.1), (0, -.4, 2.9), (0, -.4, 2.9), 31, 33, 2.4)),
 *[(Z[6] + qF * k, Z[6] + qF * (k + 1), "F", cam((x + .8, -5.4, 3.6), (x + .5, -4.8, 3.6), (x, 3, 3.6), (x, 3, 3.6), 27, 28, 4)) for k, x in enumerate((-3.5, 0, 3.5))],
 (COG, FER, "G", cam((-1.6, -8.2, 2.8), (-.6, -8.0, 2.8), (-1.4, 2, 4.2), (.2, 2, 4.4), 27, 28, 4)),
 (FER, Z[7], "G", cam((.7, -7.0, 2.4), (.2, -6.4, 2.4), (.2, 1, 4.0), (.1, 1, 4.0), 27, 28, 4)),
 (Z[7], OM, "H", cam((-1.1, -7.0, 3.8), (-.4, -6.4, 3.7), (.3, .8, 3.5), (.3, .8, 3.5), 29, 30, 3.4)),
 (OM, Z[8], "H", cam((-.9, -4.6, 3.5), (-.7, -3.7, 3.5), (-.2, 1.2, 3.35), (-.25, 1.2, 3.4), 32, 34, 2.4)),
 (Z[8], PIE - .2, "I", cam((.8, -7.4, 3.2), (.2, -6.6, 3.2), (0, 0, 3.7), (0, 0, 3.8), 29, 30, 4)),
 (PIE - .2, Z[9], "I", cam((-.8, -6.8, 3.0), (-.2, -5.8, 3.0), (0, 0, 3.7), (0, 0, 3.8), 29, 30, 4)),
 (Z[9], REV + .2, "J", cam((-.6, -8.2, 3.2), (0, -7.4, 3.2), (0, 0, 3.4), (0, 0, 3.4), 28, 29, 4)),
 (REV + .2, Z[10], "J", cam((1.7, -5.4, 3.2), (1.6, -4.4, 3.2), (1.5, 0, 3.4), (1.5, 0, 3.4), 30, 32, 3)),
 (Z[10], CLA, "K", cam((.6, -8.2, 3.2), (.2, -7.6, 3.1), (0, 0, 2.6), (0, 0, 2.6), 29, 30, 4)),
 (CLA, FIN + 9, "K", cam((.2, -7.8, 3.1), (0, -7.2, 3.1), (0, 0, 2.8), (0, 0, 2.8), 29, 31, 4)),
]
