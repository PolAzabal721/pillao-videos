# El que arregló GTA Online desde su casa. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; EMP = kw(0, "empresa", -.4); SIE = kw(0, "siete", -.2); CAD = kw(1, "cada", -.1); SEI = kw(1, "seis", -.2); TRI = kw(3, "tripas", -.4); VER = kw(3, "ver", -.3); OTR = kw(5, "otra", -.2); SES = kw(6, "sesenta", -.2); VOL = kw(6, "volvía", -.2); DES = kw(7, "de", -.1); MEN = kw(7, "menos", -.3); MIR = kw(8, "mira", -.2); RAZ = kw(9, "razón", -.2); PAG = kw(10, "pagan", -.3); COC = kw(11, "coche", -.3); COS = kw(11, "cosa", -.2)
UNO = [TT[4] + w[1] - .12 for w in FR[4]["w"] if w[0].lower().strip("¡¿,.…*").startswith("uno")]; CUE = [TT[4] + w[1] - .08 for w in FR[4]["w"]]
TIPO.update(her=dict(ropa="#7fb8a8", ropa2="#ffffff", pant="#c8a0d8", pelo="#4a2c1a", piel="#f4cfa8", zap="#ff8ab0", corte="revuelto"), jef=dict(ropa="#2a3a6a", ropa2="#1d2a50", pant="#1d2236", pelo="#8b8f9c", piel="#e8b890", zap="#15151b", corbata="#e23b45", corte="lado", gafas2=1, ancho=1.14), tr1=dict(ropa="#3a4256", ropa2="#2a3040", pant="#1d2236", pelo="#1c1410", piel="#c98a5e", zap="#15151b", corbata="#5fc8d8", corte="corto"), tr2=dict(ropa="#4a4256", ropa2="#342e40", pant="#1d2236", pelo="#c8843a", piel="#f4d3b0", zap="#15151b", corbata="#ffd23f", corte="mono"), nin=dict(ropa="#ffffff", ropa2="#e0f4f4", pant="#ffffff", pelo="#b5532a", piel="#f6d2b0", zap="#5fc8d8", corte="mono"), arc=dict(ropa="#8a94b0", ropa2="#6a748f", pant="#3a4256", pelo="#5a5f6e", piel="#c8d4e8", zap="#23252f", corte="corto", gafas2=1, gorra="#6a748f"))
def rueda_c(g, r=2.4, n=10, tam=.42):   # ruedecita de carga gigante. f(t, vel)
    v = vac((0, 0, -60), g); L = [bola(tam * (.45 + .65 * k / n), (r * math.sin(k * 6.283 / n), 0, r * math.cos(k * 6.283 / n)), mat("#ffffff", .2, .02 * k, .5 + .25 * k), v) for k in range(n)]
    def f(a): v.rotation_euler = (0, a, 0)
    f.v = v; f.L = L; return f

# ================= A. La puerta que no se abre =================
A_ = vac((0, 0, 0)); fon(A_, "x_costa", em=1.0, y=60, w=170, h=130, z=34); caja((60, 60, .3), (0, 14, -.15), matimg("x_asfalto", .6, 0, False, (6, 6)), A_, 0); [caja((5, 2.4, 9), (x, 6, 4.5), mat("#4a5078", .5), A_, .1) for x in (-6.4, 6.4)]; caja((18, 2.4, 2.2), (0, 6, 9.6), mat("#4a5078", .5), A_, .1); [caja((.3, .1, 8.6), (x, 4.75, 4.4), mat("#ffd23f", .4, 0, .4), A_, .03) for x in (-4.1, 4.1)]; pzA = [vac((x * 3.9, 5.4, 0), A_) for x in (-1, 1)]; [caja((3.9, .4, 8.4), (-x * 1.95, 0, 4.2), mat("#2f3558", .35, .3), v, .06) for x, v in zip((-1, 1), pzA)]; plano(9, 9, (0, 7.4, 4.5), mat("#fff2c0", .5, 0, 2.2), A_); ruA = rueda_c(A_, 2.2); tA = [Pj(k, A_, (0, 0, 0), 180, .86) for k in ("jef", "tr1", "tr2")]; hA = Pj("her", A_, (0, -.6, 0), 180, .92); maz = []; s7 = letrero(A_, "x_7", 3.2, 1.05, "#ffffff"); desA = vac((0, 0, 0), hA.mano["d"]); cil(.09, .5, (0, 0, -.25), mat("#ff8a3a", .4), desA); cil(.045, .7, (0, 0, -.8), mat("#d8dce8", .2, .9), desA); coA = confeti(A_, n=80, y=(-3, 4)); hmA = humo(A_, 24, "#ffffff", .3)
for q in tA: v = vac((0, 0, 0), q.mano["d"]); cil(.07, 1.4, (0, 0, -.7), mat("#a5643a", .6), v); caja((.8, .4, .44), (0, 0, -1.4), mat("#8a8f9e", .4, .5), v, .06); maz.append(v)
for i, q in enumerate(tA): q.sitio = [(-9, ((-2.0, 0, 2.1)[i], 1.7 + .3 * (i == 1), 0), 0)]; q.poses = [(-9, "saluda", 0)] + [(.12 * i + .42 * k, ("golpe", "golpe_arriba")[k % 2], .14) for k in range(4)] + [(1.35 + .1 * i, "volando" if i != 1 else "manos_arriba", .1)]; q.emos = [(-9, "enfado", 0), (1.35, "susto", .08)]
hA.sitio = [(-9, (.3, -6.5, 0), 0), (EMP - .3, (.35, .6, 0), .7)]; hA.anda = [(EMP - 1.0, EMP - .25, 5)]; hA.poses = [(-9, "pie", 0), (EMP - .2, "toca", .15), (SIE, "saluda", .15)]; hA.emos = [(-9, "pillo", 0), (SIE, "feliz", .1)]; hA.giros = [(-9, 180, 0), (SIE - .1, 20, .2)]
TOQ = EMP + .12
def actA(t):
    [q.pon(t) for q in tA]; hA.pon(t); k = t - TOQ; ruA.v.location = (0, 4.6, 4.7) if k < 0 else (0, 0, -60); ruA(-t * 5); [setattr(v, "rotation_euler", (0, 0, R(sg * 112 * out(k / .5)) if k > 0 else R(1.5 * sg * math.sin(t * 40) * (t < 1.4)))) for v, sg in zip(pzA, (-1, 1))]
    for i, q in enumerate(tA):
        u = (t - 1.35 - .1 * i) / .8
        if u > 0: s_ = (-1, 0, 1)[i]; q.raiz.location = (q.raiz.location.x + s_ * 1.6 * min(u, 1), q.raiz.location.y - 1.6 * min(u, 1) * (1 + abs(s_)), max(0, 5.4 * u * (1 - u)) if u < 1 else 0); q.raiz.rotation_euler = (R(-70 * su(u) if u < 1.0 else -86), 0, R(180 + 40 * s_))
    hmA(t, TOQ, (0, 4.2, 4.6), 3.6, .8); coA(t, TOQ + .1); pop(s7, t, SIE, 1e9, (0, 1.4, 7.6), .95, -5, True)
DECORADOS["A"] = (A_, actA, ("#f0d8e8", .36)); luz("AREA", (-7, -9, 10), 1150, "#fff0e0", 6, A_, (0, 1, 2)); luz("AREA", (8, -6, 7), 480, "#c0d0ff", 5, A_, (0, 1, 2))

# ================= B. La sala de espera =================
B_ = hab(200, "#7a5ac8", "suelo_claro", 14, 10, 17, "#ffd23f", luces=dict(e=(600, 440, 320), c=("#fff0e0", "#a0b8ff", "#ff9ad0"))); sofa(B_, (0, 1.2, 0), 0, "#ff8a5a", 5.4); tvB = tele(B_, (0, 4.6, 6.2), ["x_c1", "x_c2"], 4.4, 0, 1.3, False); fB = [Pj(k, B_, (x, .95, .32), 0, .92) for k, x in (("tr1", -1.85), ("fan2", .0), ("fan3", 1.85))]; esB = esqueleto(B_, .8); s6B = letrero(B_, "x_6", 2.9, 1.35, "#ffffff", .8); tlB = telarana(B_, (2.55, .2, 3.6), .9); rlB = vac((-4.0, 4.7, 6.4), B_); cil(1.0, .16, (0, 0, 0), mat("#ffffff", .4), rlB, (90, 0, 0)); cil(1.1, .1, (0, .04, 0), mat("#22263c", .4), rlB, (90, 0, 0)); agB = [vac((0, -.12, 0), rlB) for _ in range(2)]; [caja((.09, .05, l), (0, 0, l / 2), mat("#22263c", .4), v, .02) for v, l in zip(agB, (.8, .55))]; piB = [bola(.09, (rn.uniform(-3, 3), rn.uniform(-1.6, .4), .06), mat("#ffe0a0", .8), B_) for _ in range(26)]
for i, q in enumerate(fB): q.poses = [(-9, ("sent_mando", "sentado", "sent_movil")[i], 0), (SEI, "sent_triste2", .25)]; q.emos = [(-9, ("serio", "sueno", "serio")[i], 0), (SEI + .1 * i, "dormido", .2)]
POSE["sent_triste2"] = dict(bi=(20, 6, 20), bd=(20, 6, 20), pi=(88, 86), pd=(88, 86), tr=(-8, 0, 0), ca=(-26, 8, 0))
def actB(t):
    [q.pon(t) for q in fB]; pon_tele(tvB, "x_c1" if t < SEI else "x_c2"); k = t - Z[1]; [setattr(v, "rotation_euler", (0, k * a, 0)) for v, a in zip(agB, (9, .8))]; tlB.location.z = 3.6 if t > SEI else -60; esB.location = (3.5, -1.0, 0) if t > SEI + .15 else (0, 0, -60); fB[2].raiz.location.z = fB[2].raiz.location.z; pop(s6B, t, SEI, 1e9, (0, .2, 5.4), .95, -4, True)
DECORADOS["B"] = (B_, actB, ("#e8dcff", .36))

# ================= C. En la ducha =================
C_ = vac((400, 0, 0)); cuarto(C_, 11, 8, 16, matimg("x_bano", .2, 0, False, (3, 2)), matimg("x_bano", .2, 0, False, (3, 5)), zoc="#ffffff"); tres(C_, e=(560, 420, 320), c=("#ffffff", "#c0f0ff", "#ffd0e8")); caja((3.6, 3.0, .4), (0, .6, .2), mat("#ffffff", .2), C_, .12); cil(.07, 6.4, (1.3, 2.4, 3.6), mat("#d8dce8", .15, .9), C_); cil(.07, 1.8, (.6, 1.7, 6.8), mat("#d8dce8", .15, .9), C_, (0, 90, 40)); cil(.62, .16, (0, .9, 6.6), mat("#d8dce8", .15, .9), C_, r2=.3); agC = lluvia(C_, lambda k: caja((.025, .025, .5), (0, 0, -60), mat("#c8f0ff", .1, 0, .7), C_, 0, seg=1), 70, (-.55, .55), (.4, 1.4), (.4, 6.4), 11); nC = Pj("nin", C_, (0, .3, .4), 0, 1.0); nC.voz = "L"; goC = [bola(.24, (.62 * math.sin(a) * (1 if k < 9 else .55), .02 + .5 * math.cos(a) * (1 if k < 9 else .55), 1.5 + (.0 if k < 9 else .24)), mat("#ffffff", .7), nC.cab) for k, a in enumerate([j * .7 for j in range(15)])]; caja((1.42, .98, 1.7), (0, 0, .42), mat("#ff9ac0", .8), nC.tr, .2); ptC = vac((-1.6, -1.4, .5), C_); bola(.42, (0, 0, .3), mat("#ffd23f", .35), ptC, (1.25, 1, .8)); bola(.28, (-.3, 0, .78), mat("#ffd23f", .35), ptC); caja((.26, .2, .08), (-.62, 0, .74), mat("#ff8a3a", .4), ptC, .03); bola(.05, (-.44, -.2, .86), mat("#15151b", .2), ptC); buC = [bola(rn.uniform(.08, .24), (0, 0, -60), mat("#f0fbff", .05), C_) for _ in range(20)]; vpC = vapor(C_, (0, .5, 1), 9, 1.4, 5, .4, 1.2)
nC.poses = [(-9, "casco", 0), (Z[2] + .5, "manos_arriba", .2)]; nC.emos = [(-9, "feliz", 0)]; nC.mira = [(-9, (.3, .2), 0)]
def actC(t):
    nC.pon(t); agC(t); vpC(t); ptC.rotation_euler = (R(6 * math.sin(t * 3)), R(5 * math.sin(t * 2.2)), 0)
    for i, o in enumerate(buC): u = (t * .5 + i * .618) % 1; o.location = (2.2 * math.sin(i * 2.4) + .3 * math.sin(t * 2 + i), -.6 + 1.2 * math.cos(i * 1.7), .4 + 5 * u)
DECORADOS["C"] = (C_, actC, ("#e8fbff", .42))

# ================= D. Abre las tripas =================
D_ = hab(600, "#c8a45a", "suelo_osc", 13, 9, 17, "#6b4428", luces=dict(e=(480, 340, 300), c=("#ffe6c0", "#9fb8ff", "#ffb080"))); toD = vac((.9, 1.9, 0), D_); caja((3.6, 2.4, 5.4), (0, 0, 2.7), mat("#23283c", .3, .2), toD, .16); caja((3.2, .1, 4.9), (0, -1.2, 2.7), mat("#0c1020", .6), toD, .02); plano(3.0, 4.7, (0, -1.27, 2.7), mat("#7fe0ff", .5, 0, 1.0), toD); tpD = vac((1.72, -1.34, 0), toD); caja((3.44, .16, 5.2), (-1.72, 0, 2.7), mat("#3a4468", .3, .2), tpD, .06); [cil(.09, .08, (-1.72 + x, -.1, 2.7 + z), mat("#d8dce8", .2, .9), tpD, (90, 0, 0)) for x in (-1.5, 1.5) for z in (-2.35, 2.35)]; seno = letrero(D_, "x_no", 2.4, .88, "#ffffff"); seno.parent = tpD; seno.location = (-1.72, -.22, 3.7); hD = Pj("her", D_, (-1.9, -.2, 0), 150, .95); lzD = luz("POINT", (.9, -.4, 2.6), 0, "#7fe0ff", .8, D_); paD = vac((0, 0, 0), hD.mano["d"]); cil(.07, 2.0, (0, 0, -.7), mat("#d8574a", .4, .4), paD); piD = [caja((.2, .2, .2), (0, 0, -60), mat(c, .4, 0, 1.2), D_, .04) for c in ("#7fe0ff", "#ffd23f", "#ff8ab0", "#8af0a0") * 6]
hD.poses = [(-9, "casco", 0), (Z[3] + .5, "apunta", .15), (TRI, "golpe", .12), (TRI + .35, "manos_arriba", .15), (VER, "susurra", .2)]; hD.emos = [(-9, "enfado", 0), (TRI + .3, "susto", .1), (VER, "nervio", .15)]; hD.giros = [(-9, 60, 0), (Z[3] + .45, 128, .2), (VER, 140, .2)]; hD.sitio = [(-9, (-1.9, -.6, 0), 0), (VER, (-.8, -.75, 0), .4)]
def actD(t):
    hD.pon(t); k = t - TRI - .1; tpD.rotation_euler = (0, 0, R(128 * out(k / .5) if k > 0 else .8 * math.sin(t * 40) * (t > Z[3] + .6))); lzD.data.energy = 420 * cl(k / .3); [setattr(o, "location", (.9 + 3 * math.sin(i * 2.4) * u, .4 - 3.2 * u, 2.6 + 3.4 * u * abs(math.sin(i * 1.3)) - 4 * u * u) if 0 < (u := (k - .03 * (i % 5)) / 1.0) < 1 else (0, 0, -60)) for i, o in enumerate(piD)]
DECORADOS["D"] = (D_, actD, ("#ffe8c8", .28))

# ================= E. El contador que siempre vuelve a empezar =================
E_ = vac((800, 0, 0)); fon(E_, "x_dentro", em=.8, y=80, w=160, h=130, z=34); caja((40, 90, .3), (0, 30, -.15), mat("#27365e", .25), E_, 0); esE = []
for s_ in (-1, 1):
    for z in (0, 2.0, 4.0, 6.0): caja((1.8, 60, .14), (s_ * 4.6, 25, z + .1), mat("#4a5a8a", .4), E_, .02)
    for k in range(16): caja((1.9, .16, 8.2), (s_ * 4.6, -4.4 + 3.8 * k, 4.1), mat("#3a4a78", .4), E_, .02)
bxC = ("#ff8a5a", "#ffd23f", "#5fc8d8", "#8af0a0", "#c89af0", "#ff8ab0"); [caja((rn.uniform(.9, 1.3), rn.uniform(.7, 1.0), rn.uniform(.7, 1.3)), (s_ * 4.5, -3.8 + .98 * k, z + .75), mat(bxC[(k * 3 + int(z)) % 6], .6), E_, .06, seg=1) for s_ in (-1, 1) for z in (0, 2.0, 4.0, 6.0) for k in range(30 if z < 5 else 24)]; filE = [caja((1.1, .9, .95), (-2.4 + 1.62 * k, 1.9, .5), mat(bxC[k % 6], .5), E_, .1) for k in range(5)]; [letra(str(k + 1), .7, mat("#ffffff", .4, 0, .5), o, (0, -.5, 0)) for k, o in enumerate(filE)]; aE = Pj("arc", E_, (-2.4, .4, 0), 0, .95); aE.voz = "J"; hE = Pj("her", E_, (2.0, -1.3, 0), -150, .92); hE.voz = "H"; s63 = letrero(E_, "x_63", 3.4, 1.02, "#161828"); svE = letrero(E_, "x_vez", 3.5, 1.05, "#ffffff"); lgE = [luz("AREA", (0, y, 9.5), 420, "#c0d8ff", 3, E_, (0, y, 0)) for y in (0, 8, 18)]; luz("AREA", (-4, -8, 6), 480, "#fff0e0", 5, E_, (0, 1, 2)); luz("AREA", (5, -6, 5), 260, "#9fb0ff", 5, E_, (0, 1, 2)); cgE = vac((0, 0, -60), E_); caja((1.0, .8, .9), (0, 0, 0), mat("#ff8ab0", .5), cgE, .1); suE = [bola(.06, (0, 0, -60), mat("#bfeaff", .1, 0, 1), E_) for _ in range(6)]
XS = [-2.4 + 1.62 * k for k in range(5)]; seq = []; n_ = 0
for w, tc in zip(FR[4]["w"], CUE):
    s_ = w[0].lower().strip("¡¿,.…*")
    n_ = 0 if s_ == "uno" else n_ + 1; seq.append((tc, n_))
aE.sitio = [(-9, (XS[0] - .1, .55, 0), 0)] + [(tc, (XS[n] - .1, .55, 0), .16) for tc, n in seq] + [(SES - .1, (XS[0], .55, 0), .3)] + [(SES + .35 + .3 * k, (XS[(1, 2, 3, 0, 1, 2, 0, 1, 2, 3)[k % 10]], .55, 0), .14) for k in range(12)]; aE.poses = [(-9, "ofrece", 0)] + [(tc, ("toca", "ofrece")[i % 2], .1) for i, (tc, n) in enumerate(seq)] + [(OTR, "explica", .15), (SES, "ofrece", .1)] + [(SES + .35 + .3 * k, ("toca", "ofrece")[k % 2], .1) for k in range(12)]; aE.emos = [(-9, "serio", 0), (UNO[-1], "sueno", .1), (OTR, "nervio", .15)]; aE.giros = [(-9, 28, 0), (Z[5], 60, .2), (Z[6], 20, .15)]; aE.salta = [(tc - .06, .22, .16) for tc, n in seq]
hE.poses = [(-9, "casco", 0), (OTR - .1, "manos_arriba", .12), (Z[6] + .3, "casco", .2)]; hE.emos = [(-9, "nervio", 0), (Z[5], "susto", .1)]; hE.giros = [(-9, -40, 0)]
def actE(t):
    aE.pon(t); hE.pon(t); hE.raiz.location.z = 0 if Z[5] - .02 <= t < VOL - .1 else -60; i6 = t >= Z[6]; act_ = [n for tc, n in seq if t >= tc]; n = act_[-1] if act_ and t < Z[5] else -1
    for k, o in enumerate(filE): b = .22 * math.exp(-8 * max(0, t - [tc for tc, q in seq if t >= tc][-1])) if k == n else 0; o.scale = (1 + b, 1 + b, 1 + b); o.location.z = .5 + b
    pop(svE, t, OTR, Z[6] - .02, (-.6, 1.9, 6.0), .95, -5, True); pop(s63, t, SES, 1e9, (0, 1.9, 6.4), .95, 4, True)
    for i, o in enumerate(suE): u = (t * 2.2 + i / 6) % 1; o.location = (aE.raiz.location.x + (-1) ** i * (.6 + .7 * u), .3, 3.6 + 1.2 * u - 2 * u * u) if t > UNO[-1] else (0, 0, -60)
DECORADOS["E"] = (E_, actE, ("#8fa8e0", .24))

# ================= F. La cinta a toda velocidad =================
F_ = vac((1000, 0, 0)); fon(F_, None, "#ff7a5a", .9, y=30, w=150, h=120, z=30); caja((60, 40, .4), (0, 12, -.2), mat("#ff9a78", .6), F_, 0); caja((22, 1.9, .3), (0, 1.4, 1.7), mat("#2b3048", .4), F_, .08); [cil(.24, 1.8, (-10 + 1.0 * k, 1.4, 1.5), mat("#8a90a8", .3, .7), F_, (90, 0, 0)) for k in range(21)]; [caja((.3, 1.6, 1.5), (x, 1.4, .75), mat("#4a5078", .5), F_, .05) for x in (-4, 0, 4)]; cjF = [caja((1.0, .9, .95), (0, 0, -60), mat(bxC[k % 6], .5), F_, .1) for k in range(16)]; aF = Pj("arc", F_, (1.6, 3.2, 0), 0, .95); hF = Pj("her", F_, (-1.7, -.7, 0), 24, .95); s6F = letrero(F_, "x_6", 3.4, 1.59, "#ffffff", .8); s2F = letrero(F_, "x_2", 3.4, 1.59, "#ffffff", .8); lnF = [caja((2.6, .04, .05), (0, 0, -60), mat("#ffffff", .3, 0, 3), F_, 0, seg=1) for _ in range(24)]; cnF = confeti(F_, n=60); boF = boton(F_, (-.4, -1.0, 0), 1.0); caja((1.4, 1.2, 1.3), (-.4, -1.0, .55), mat("#4a5078", .5), F_, .08); boF.v.location.z = 1.2; luz("AREA", (-6, -8, 9), 950, "#fff4e0", 5, F_, (0, 0, 2)); luz("AREA", (7, -6, 6), 460, "#b0c0ff", 5, F_, (0, 0, 2)); luz("AREA", (0, 9, 10), 600, "#ffffff", 5, F_, (0, 0, 2)); PUL = Z[7] + .55
hF.poses = [(-9, "ofrece", 0), (PUL - .12, "pulsa", .12), (MEN, "triunfo", .15)]; hF.emos = [(-9, "pillo", 0), (MEN, "feliz", .1)]; aF.poses = [(-9, "casco", 0), (PUL + .2, "manos_arriba", .15)]; aF.emos = [(-9, "pena", 0), (PUL + .2, "susto", .1), (MEN, "feliz", .15)]; hF.salta = [(MEN + .1, .5, .4)]
def actF(t):
    hF.pon(t); aF.pon(t); k = t - PUL; boF(su(k / .08) * (1 - .4 * su((k - .2) / .2))); d_ = 1.0 * (t - Z[7]) if k < 0 else 1.0 * (PUL - Z[7]) + 3 * k + 13 * k * k / (1 + .5 * k)
    for i, o in enumerate(cjF): x = ((i * 1.4 + d_) % 22.4) - 11.2; o.location = (x, 1.4, 2.36 + .05 * abs(math.sin(t * 20 + i)) * (k > 0)); o.rotation_euler = (0, R(-9 * (k > .1)), 0)
    for i, o in enumerate(lnF): u = (t * (2.6 + .7 * math.sin(i)) + i * .618) % 1; o.location = (-9 + 18 * u, 2.6 - 3 * ((i * .37) % 1), 1.4 + 4.6 * ((i * .618) % 1)) if k > .25 else (0, 0, -60)
    s6F.location = (0, .6, 6.2 + .06 * math.sin(t * 3)) if t < MEN else (0, 0, -60); s6F.scale = (.9,) * 3; s6F.rotation_euler = (0, R(5 * math.sin(t * 38) * (k > 0)), 0); pop(s2F, t, MEN, 1e9, (0, .6, 6.2), .95, -4, True); cnF(t, MEN)
DECORADOS["F"] = (F_, actF, ("#ffe0d4", .4))

# ================= G. La sala de juntas =================
G_ = hab(1200, "#2f4a7a", "suelo_osc", 14, 11, 17, "#c8d4f0", luces=dict(e=(460, 340, 300), c=("#e8f0ff", "#90a8ff", "#c0d0ff"))); caja((4.4, 6.0, .22), (0, .8, 1.75), mat("#3a2418", .25), G_, .1); [caja((.4, 4.6, 1.7), (x, .8, .85), mat("#23160e", .4), G_, .05) for x in (-1.3, 1.3)]; paG = letrero(G_, "x_informe", 4.4, 3.3, "#1d2236", 1.0); paG.location = (0, 5.2, 6.0); jG = Pj("jef", G_, (0, 4.2, .2), 0, 1.05); jG.voz = "J"; gG = [Pj(k, G_, (x, y, .15), -90 if x > 0 else 90, .92) for k, x, y in (("tr1", -2.9, 1.9), ("tr2", 2.9, 1.9), ("agente2", -2.9, -.3), ("fan4", 2.9, -.3))]; srG = letrero(G_, "x_razon", 3.7, 1.11, "#ffffff"); [caja((.6, .8, .03), (x, y, 1.9), mat("#ffffff", .8), G_, .01) for x in (-1.5, 1.5) for y in (1.9, -.3)]; [silla(G_, (x * 1.05, y, -.1), -90 if x > 0 else 90, "#23283c") for x, y in ((-2.9, 1.9), (2.9, 1.9), (-2.9, -.3), (2.9, -.3))]
jG.poses = [(-9, "casco", 0), (RAZ, "explica", .15)]; jG.emos = [(-9, "serio", 0), (Z[9], "nervio", .1), (RAZ, "pena", .15)]
for i, q in enumerate(gG): q.poses = [(-9, "sentado", 0), (RAZ + .15 + .06 * i, "sent_arriba", .15)]; q.emos = [(-9, "serio", 0), (MIR + .1 * i, "susto", .12)]; q.giros = [(-9, q.giro, 0), (MIR + .08 * i, q.giro * 2.0, .2), (Z[9] + .2, q.giro * .9, .2)]
def actG(t): jG.pon(t); [q.pon(t) for q in gG]; pop(srG, t, RAZ, 1e9, (0, 3.4, 6.35), .74, -4, True); paG.location.z = 6.0 if t < RAZ else -60
DECORADOS["G"] = (G_, actG, ("#b8ccf8", .28))

# ================= H. El cheque =================
H_ = vac((1400, 0, 0)); fon(H_, "x_dia", em=1.0, y=60, w=170, h=120, z=30); caja((60, 40, .4), (0, 12, -.2), mat("#8fd08a", .9), H_, 0); caja((3.0, 14, .06), (0, -2, .03), mat("#e8d8b8", .9), H_, 0); casita(H_, 0, 6.4, 1.7, "#fff0d8", "#d8674a"); [arbol(H_, x, y, 1.5) for x, y in ((-5.8, 7), (6.0, 6.4))]; valla = [caja((.2, .14, 1.0), (x * (1.9 + .6 * k), 2.6, .5), mat("#ffffff", .6), H_, .04) for x in (-1, 1) for k in range(8)]; [caja((4.8, .1, .16), (x * 4.1, 2.6, .7), mat("#ffffff", .6), H_, .03) for x in (-1, 1)]; hH = Pj("her", H_, (-.2, -.2, 0), 0, 1.0); chH = vac((0, 0, -60), H_); caja((5.0, .2, 2.5), (0, .1, 0), mat("#287850", .5), chH, .05); plano(4.8, 2.28, (0, -.01, 0), matimg("x_cheque", .5, .1), chH); biH = lluvia(H_, lambda k: billete(H_), 60, (-4.5, 4.5), (-3.5, 3), (0, 10), 4, 5); hmH = humo(H_, 16, "#e8e0c8", .3); luz("AREA", (-7, -8, 11), 1150, "#fff4e0", 6, H_, (0, 1, 1)); luz("AREA", (8, -6, 7), 480, "#c8dcff", 5, H_, (0, 1, 1)); CAE = PAG + .1
hH.poses = [(-9, "saluda", 0), (CAE - .35, "manos_arriba", .12), (CAE + .5, "triunfo", .2)]; hH.emos = [(-9, "feliz", 0), (CAE - .35, "susto", .1), (CAE + .5, "feliz", .12)]; hH.salta = [(CAE + .02, .5, .35)]; hH.sitio = [(-9, (0, -.2, 0), 0), (CAE - .1, (-2.35, -.6, 0), .2)]
def actH(t): hH.pon(t); u = (t - CAE + .3) / .3; chH.location = (.85, .2, 1.4 + 8 * (1 - min(1, u) ** 2)) if u > 0 else (0, 0, -60); chH.rotation_euler = (R(-6), R(4 * math.exp(-4 * max(0, t - CAE)) * math.sin(t * 22)), 0); hmH(t, CAE, (0, -.2, .3), 3.6); biH(t, t > CAE + .1)
DECORADOS["H"] = (H_, actH, ("#e4f2ff", .44))

# ================= K. Cierre: el coche en doble fila =================
K_ = vac((1600, 0, 0)); fon(K_, "x_costa", em=1.0, y=60, w=170, h=130, z=34); caja((60, 60, .3), (0, 16, -.15), matimg("x_asfalto", .6, 0, False, (6, 6)), K_, 0); caja((60, 3.0, .24), (0, -.4, .02), mat("#d8d0c8", .8), K_, .04); [(caja((3.4, 3, h), (x, 11, h / 2), mat(c, .8), K_, .08), [caja((.8, .1, 1.0), (x + a, 9.46, z), mat("#fff0c0", .4, 0, .6), K_, .03) for a in (-.9, .9) for z in (2.2, 4.2) if z < h - .6]) for x, h, c in ((-7.4, 6.4, "#ff9a8a"), (-3.7, 5.0, "#8ad0d8"), (0, 5.8, "#ffd08a"), (3.7, 5.2, "#c8a0e8"), (7.4, 6.6, "#8ae0a8"))]; jK = juego(K_, 2.7); kP = Pj("her", K_, (-1.7, -.6, .14), 14, .92); kN = Pj("jef", K_, (1.75, -.4, .14), -14, .92); cvK = vac((0, 5.4, 0), K_); coche(cvK, (0, 0, 0), "#e23b8a", 90, 1.0); cbK = cil(.05, 14, (0, 5.4, 9.2), mat("#23252f", .5), K_); gnK = caja((1.4, .5, .5), (0, 5.4, 2.4), mat("#ffc21f", .4), K_, .08); cfK = confeti(K_, n=60); luz("AREA", (-7, -9, 10), 1100, "#fff0e0", 6, K_, (0, 0, 2)); luz("AREA", (8, -6, 7), 480, "#c0d0ff", 5, K_, (0, 0, 2))
kP.poses = [(-9, "ofrece", 0), (COC + .3, "manos_arriba", .15), (COS, "explica", .15)]; kP.emos = [(-9, "feliz", 0), (COC + .3, "susto", .1), (COS, "pillo", .15)]; kP.giros = [(-9, 14, 0), (COC + .25, 150, .2), (COS - .2, 14, .2)]; kN.poses = [(-9, "jarras", 0), (COC + .2, "senala", .15)]; kN.emos = [(-9, "feliz", 0), (COC + .2, "nervio", .1)]; kN.giros = [(-9, -14, 0), (COC + .2, 160, .2), (COS, -14, .2)]
def actK(t): kP.pon(t); kN.pon(t); jK(t, Z[11] + .12, 1e9, (0, .3, .3), .92); k = t - COC - .1; u = su((k - .25) / 1.4); z = 9.5 * u; cvK.location = (2.6 - 2.4 * 0, 5.4, z); cvK.rotation_euler = (0, R(9 * math.sin(k * 5) * u), R(10 * u)); g_ = z + 2.3 + 6 * (1 - su((k + .35) / .5)); gnK.location = (2.6, 5.4, g_); cbK.location = (2.6, 5.4, g_ + 7.1); cfK(t, COS)
DECORADOS["K"] = (K_, actK, ("#f4e0f0", .42))

PLANOS = [
 (0, 1.3, "A", cam((-1.6, -5.6, 1.8), (-.9, -6.2, 2.0), (0, 3, 3.4), (0, 3, 3.5), 24, 24, 6)),
 (1.3, EMP - .5, "A", cam((1.4, -7.8, 1.2), (.6, -8.4, 1.5), (0, 2, 3.1), (0, 2, 3.2), 24, 24, 6)),
 (EMP - .5, Z[1], "A", cam((-1.0, -7.2, 2.6), (-.3, -8.4, 2.6), (0, 1.6, 3.6), (0, 1.6, 3.8), 26, 25, 6)),
 (Z[1], SEI - .1, "B", cam((.9, -7.8, 3.8), (.3, -7.0, 3.7), (0, 1.5, 3.7), (0, 1.5, 3.7), 25, 26, 6)),
 (SEI - .1, Z[2], "B", cam((-1.0, -7.0, 2.4), (-.4, -6.4, 2.5), (.2, 1, 3.4), (.3, 1, 3.4), 24, 25, 5)),
 (Z[2], Z[3], "C", cam((.7, -5.6, 3.9), (.2, -4.8, 3.8), (0, .3, 3.5), (0, .3, 3.5), 26, 28, 3.4)),
 (Z[3], TRI - .1, "D", cam((-.6, -7.4, 3.2), (-.2, -6.8, 3.2), (-.3, 0, 3.0), (-.2, 0, 3.0), 26, 27, 5)),
 (TRI - .1, Z[4], "D", cam((-2.0, -7.6, 2.4), (-1.0, -6.4, 2.6), (.1, .5, 3.0), (.4, .5, 2.9), 24, 27, 5)),
 (Z[4], UNO[1] - .1, "E", cam((-1.8, -5.8, 2.7), (-1.0, -5.2, 2.7), (-1.0, 1, 2.5), (-.6, 1, 2.5), 25, 26, 4)),
 (UNO[1] - .1, UNO[-1] - .1, "E", cam((1.4, -6.6, 1.6), (1.0, -6.0, 1.7), (-.4, 1, 2.4), (.2, 1, 2.4), 24, 25, 5)),
 (UNO[-1] - .1, Z[5], "E", cam((-1.6, -4.4, 3.3), (-1.7, -3.8, 3.3), (-1.8, 1, 2.9), (-1.8, 1, 2.9), 26, 28, 3)),
 (Z[5], Z[6], "E", cam((2.0, -6.2, 3.1), (1.7, -5.4, 3.1), (.7, 0, 2.9), (.9, 0, 3.0), 25, 27, 4)),
 (Z[6], VOL - .1, "E", cam((0, -8.4, 5.6), (0, -9.4, 6.2), (0, 8, 3.2), (0, 9, 3.2), 22, 21, 9)),
 (VOL - .1, Z[7], "E", cam((-.8, -6.8, 2.2), (-.3, -6.4, 2.2), (-.2, 1, 3.3), (-.1, 1, 3.3), 24, 25, 5)),
 (Z[7], MEN - .1, "F", cam((1.4, -7.8, 3.2), (.5, -7.2, 3.1), (-.2, .5, 3.5), (0, .5, 3.6), 26, 26, 5)),
 (MEN - .1, Z[8], "F", cam((-1.0, -8.2, 2.4), (-.4, -7.8, 2.5), (0, .5, 3.7), (0, .5, 3.8), 25, 26, 5)),
 (Z[8], Z[9], "G", cam((1.2, -7.4, 5.0), (.5, -6.4, 4.8), (0, 2, 3.7), (0, 2, 3.9), 25, 26, 6)),
 (Z[9], Z[10], "G", cam((-.6, -2.2, 3.6), (-.2, -1.6, 3.7), (0, 4, 3.9), (0, 4, 4.1), 25, 27, 4)),
 (Z[10], CAE - .4, "H", cam((-1.0, -7.4, 2.4), (-.5, -7.0, 2.5), (0, 1, 3.0), (0, 1, 3.1), 27, 28, 5)),
 (CAE - .4, Z[11], "H", cam((1.0, -9.6, 1.8), (.3, -10.0, 2.2), (0, 0, 3.0), (0, 0, 3.0), 25, 25, 6)),
 (Z[11], COC - .1, "K", cam((.5, -7.8, 2.9), (.2, -7.4, 2.9), (0, 0, 3.0), (0, 0, 3.0), 28, 29, 4)),
 (COC - .1, FIN + 9, "K", cam((-.6, -8.4, 2.6), (0, -8.0, 2.7), (.2, 1, 3.5), (.1, 1, 3.4), 26, 27, 6)),
]
