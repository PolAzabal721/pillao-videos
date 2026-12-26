# Un millón de personas y un solo mando. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; MIL = kw(0, "millón", -.3); SOL = kw(0, "solo", -.3); ALG = kw(1, "alguien", -.15); PER = kw(1, "personaje", -.3); CHT = kw(1, "chat", -.35); HOR = kw(5, "horas", -.25); PAR = kw(5, "pared", -.35); MOC = kw(6, "mochila", -.35); SIE = kw(6, "siempre", -.15); FOS = kw(6, "fósil", -.4); DEC = kw(7, "decir", -.2); SUE = kw(8, "sueltan", -.25); DOC = kw(8, "doce", -.3); ESO = kw(9, "pulsado", -.2); IMP = kw(10, "imposible", -.3); DIE = kw(10, "dieciséis", -.35); PAS = kw(10, "pasan", -.55)
TIPO.update(rojo=dict(ropa="#ffb03a", ropa2="#ffffff", pant="#3a5ac8", pelo="#5a3420", piel="#f7d6b8", zap="#e23b45", corte="corto", gorra="#3fb56a"), sac=dict(ropa="#8a5cc8", ropa2="#ffd23f", pant="#8a5cc8", pelo="#1c1410", piel="#c98a62", zap="#5a3420", barba="#1c1410", corte="corto"), lla=dict(ropa="#5ac88c", ropa2="#ffffff", pant="#3a4a8a", pelo="#d8783a", piel="#f7d6b8", zap="#ffffff", corte="revuelto"))
CM = ("#e23b45", "#3a8ae8", "#ffb03a", "#3fb56a", "#a05cf0", "#ff7ac8", "#2fc0c0"); PM = ("#f2c79b", "#c98a62", "#f7d6b8", "#8a5a3a"); LM = ("#3a2418", "#1c1410", "#e0b04a", "#b5532a")
def gente(g, n, esc=1.0): return [Mini(g, CM[i % 7], PM[(i * 3) % 4], LM[(i * 5) % 4], esc, None if i % 4 else CM[(i + 3) % 7]) for i in range(n)]
def antena(q): v = vac((0, 0, 1.62), q.cab); cil(.05, .7, (0, 0, .3), mat("#c8ccd8", .3, .8), v); b = bola(.17, (0, 0, .75), mat("#ff3a4a", .3, 0, 4), v); return v
def mando_g(p, s=1.0): v = vac((0, 0, 0), p); v.scale = (s,) * 3; caja((2.6, .5, 1.25), (0, 0, 0), mat("#e8eaf2", .3), v, .24, seg=5); [caja(d, (-.7, -.3, 0), mat("#23263a", .4), v, .04) for d in ((.7, .14, .22), (.22, .14, .7))]; [cil(.17, .14, (.55 + .42 * k, -.3, -.12 + .24 * k), mat(c, .3, 0, .5), v, (90, 0, 0)) for k, c in ((0, "#e23b45"), (1, "#ffd23f"))]; [caja((.26, .1, .1), (-.12 + .32 * k, -.27, -.3), mat("#8a8f9e", .5), v, .03, (0, -24, 0)) for k in range(2)]; return v

# ================= A y K. La montaña de gente =================
A_ = vac((0, 0, 0)); fon(A_, "x_rayos", em=.9, y=34, w=130, h=130, z=30); caja((70, 50, .4), (0, 14, -.2), mat("#d85a44", .7), A_, 0); mdA = vac((0, 0, -60), A_); mando_g(mdA, .95); moA = gente(A_, 126, 1.02); cimA = cil(4.25, 6.0, (0, 3.2, 2.75), mat("#8a3448", .85), A_, r2=.12, bev=0); cimA.scale = (1, .84, 1); PMA = []
for i in range(126):   # espiral en la ladera de un cono
    f = 1 - math.sqrt(1 - (i + .5) / 126); h = 5.9 * f; r = 4.5 * (1 - f) + .28; a = i * 2.39996; PMA.append((r * math.cos(a), 3.2 + .82 * r * math.sin(a), h, a))
luz("AREA", (-6, -9, 10), 1700, "#fff0d8", 6, A_, (0, 2, 3)); luz("AREA", (8, -6, 7), 800, "#ffc0b0", 5, A_, (0, 2, 3)); luz("AREA", (0, 10, 13), 900, "#ffe080", 6, A_, (0, 3, 4)); sMi = letrero(A_, "x_millon", 4.6, 1.38, "#161828"); rjK = Pj("rojo", A_, (0, 0, 0), 0, .95); rjK.voz = None; coR = vac((0, 0, 1.75), rjK.cab); cil(.85, .4, (0, 0, .1), mat("#ffd23f", .2, .9), coR); [cil(.15, .42, (.74 * math.cos(a), .74 * math.sin(a), .45), mat("#ffd23f", .2, .9), coR, r2=.01) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.24)]; sIm = letrero(A_, "x_imp", 4.4, 1.32, "#ffffff"); s16 = letrero(A_, "x_16", 4.4, 1.61, "#161828"); cfK = confeti(A_, n=110, y=(-5, 2), z=13); fuK = [[bola(.09, (0, 0, -60), mat(c, .3, 0, 8), A_) for _ in range(18)] for c in ("#ffd23f", "#5fe0ff", "#ff7ac8")]; fsK = vac((0, 0, -60), A_); fosil(fsK, .75); bsK = [Bicho(A_, CM[i], i % 6, .8) for i in range(4)]
rjK.poses = [(-9, "casco", 0), (DIE, "manos_arriba", .15), (PAS, "triunfo", .15)]; rjK.emos = [(-9, "nervio", 0), (DIE, "feliz", .15)]
def actA(t):
    fin = t >= Z[10] - .02; W = .08 * math.sin(t * 7); rjK.pon(t); z0 = 6.15
    for i, (m_, (x, y, h, a)) in enumerate(zip(moA, PMA)):
        gi = math.degrees(a) + 90 if not fin else 10 * math.sin(i * 3); T0 = -.7 + .007 * i; k = back(cl((t - T0) / .25)) if not fin else 1; tr = .16 * abs(math.sin(t * (9 if not fin else 6) + i * 1.7)); re = .35 * math.sin(t * 3 + i) if not fin else 0; m_.pon(t, (x + .12 * math.sin(t * 5 + i * 2), y, max(0, h - .28 + tr + .1 * re)), gi, .8, k, 160 + 20 * math.sin(t * 8 + i) if (fin and t > DIE) or not fin or i % 3 == 0 else 20, i)
    if not fin: s_ = 1 + .3 * math.exp(-max(0, t - SOL) * 5) * (t > SOL); mdA.location = (.5 * math.sin(t * 4.5), 2.4, z0 + .55 + .25 * math.sin(t * 6.4)); mdA.rotation_euler = (R(12 * math.sin(t * 5)), R(20 * math.sin(t * 5.7)), 0); mdA.scale = (s_,) * 3; rjK.raiz.location = (0, 0, -60); fsK.location = (0, 0, -60); [b.pon(t, (0, 0, -60)) for b in bsK]
    else: mdA.location = (0, 0, -60); rjK.raiz.location = (0, 2.6, z0 - .35 + (.5 * abs(math.sin((t - DIE) * 6)) if t > DIE else 0)); [b.pon(t, ((-3.2, 3.2, -1.9, 1.9)[i], -.6 - .2 * i, 0), 0, .7 if t > DIE else .1, 1, i) for i, b in enumerate(bsK)]; fsK.location = (0, -1.0, 1.2 + .15 * math.sin(t * 4)) if t > DIE else (0, 0, -60); fsK.rotation_euler = (0, t * 1.2, 0)
    coR.scale = (max(.001, back(cl((t - PAS) / .25))),) * 3 if t > PAS else (.001,) * 3
    for j, L in enumerate(fuK):
        for e in range(1): T0 = DIE + .25 + .55 * j; per = 1.65; k = (t - T0) % per if t > T0 and fin else -1; C = ((-3.0, 3.0, 0)[j], 7, (10.2, 9.4, 12.2)[j])
        for i, o in enumerate(L): b_ = i * .349; u = k / 1.0; o.location = (C[0] + 2.4 * out(u) * math.cos(b_), C[1], C[2] + 2.4 * out(u) * math.sin(b_) - .9 * u * u) if 0 < u < 1 else (0, 0, -60); o.scale = (max(.05, 1.5 * (1 - u)),) * 3 if u > 0 else (1,) * 3
    pop(sMi, t, MIL if t >= MIL + .099 else 9e8, SOL - .12, (0, -.6, 9.4), 1.1, -4, True); pop(sIm, t, IMP, DIE - .1, (0, 2.0, 10.7), .62, -4, True); pop(s16, t, DIE, 1e9, (0, -.6, 10.6), 1.1, 4, True); cfK(t, PAS)
DECORADOS["A"] = (A_, actA, ("#ffd8b8", .36))

# ================= B. El juego y el chat =================
B_ = vac((200, 0, 0)); fon(B_, "x_dia", em=1.0, y=50, w=160, h=115, z=30); caja((80, 60, .4), (0, 20, -.2), matimg("x_ced", .85, 0, False, (10, 8)), B_, 0); [arbol(B_, x, y, s) for x, y, s in ((-8, 11, 1.6), (-5.0, 14, 1.4), (0, 15, 1.3), (8.4, 12, 1.5))]; casita(B_, -4.6, 12, 1.1, "#fff0d8", "#c4523c"); rB = Pj("rojo", B_, (-1.2, 0, 0), 0, .95); rB.voz = None; anB = antena(rB); chB = vac((2.2, 2.4, 0), B_, (0, 0, -14)); caja((3.6, .4, 5.7), (0, .25, 3.4), mat("#23263a", .4), chB, .12); plano(3.35, 5.26, (0, .03, 3.4), matimg("x_chat", .5, 1.0), chB); [caja((.3, .3, .8), (x, .25, .4), mat("#23263a", .4), chB, .04) for x in (-1.2, 1.2)]; msB = [tecla(B_, d, CT_, .46, (0, 0, -60)) for d, CT_ in (("izq", "#ffb03a"), ("aba", "#3a8ae8"), ("arr", "#e23b45"), ("der", "#3fb56a"), ("A", "#ff5a9a"), ("B", "#a05cf0")) * 3]; s14 = letrero(B_, "x_2014", 2.8, 1.32, "#161828"); grB = [Pj(k, B_, (0, 0, 0), 0, 1.0) for k in ("lla", "sac", "fan3")]; [setattr(q, "voz", v) for q, v in zip(grB, "LHJ")]; mgB = [vac((0, 0, 0), q.mano["d"]) for q in grB]; [(cil(.13, .4, (0, -.2, 0), mat("#22222a", .4), v, (90, 0, 0)), cil(.18, .9, (0, -.8, 0), mat(c, .4), v, (90, 0, 0), r2=.6)) for v, c in zip(mgB, ("#ffd23f", "#e23b45", "#3a8ae8"))]; flB = [tecla(B_, d, c, 1.5, (0, 0, -60)) for d, c in (("izq", "#ffb03a"), ("aba", "#3a8ae8"), ("arr", "#e23b45"))]; hoB = caja((2.2, 2.2, .05), (0, 0, -60), mat("#1a2a1a", .9), B_, .02); poB = humo(B_, 12, "#f0ffe8", .26); tres(B_, a=(0, 1, 3), e=(1300, 620, 620), c=("#fff4e0", "#b0d8ff", "#fff0c0"), k=1.15)
rB.poses = [(-9, "pie", 0), (PER, "manos_arriba", .12), (PER + .4, "senala", .1), (PER + .75, "corre", .1), (PER + 1.05, "casco", .1), (CHT, "manos_arriba", .1), (Z[2] - .02, "volando", 0), (Z[3] - .02, "manos_arriba", 0), (Z[4] - .02, "super" if "super" in POSE else "triunfo", 0)]; rB.emos = [(-9, "normal", 0), (PER, "susto", .1)]; rB.giros = [(-9, 0, 0), (PER, 60, .1), (PER + .4, -60, .1), (PER + .75, 160, .1), (PER + 1.05, 0, .1), (CHT, 40, .1), (CHT + .3, -40, .1), (Z[2] - .02, -60, 0), (Z[3] - .02, 0, 0)]
for q in grB: q.poses = [(-9, "susurra", 0)]; q.emos = [(-9, "enfado", 0)]; q.tiembla = [(Z[2], Z[5], .03)]
def actB(t):
    rB.pon(t); i1 = t < Z[2] - .02; j = -1 if i1 else 0 if t < Z[3] - .02 else 1 if t < Z[4] - .02 else 2; chB.location.z = 0 if i1 else -60
    for i, v in enumerate(msB): u = ((t - PER) * 1.1 + i / 18) % 1; A, B = Vector((2.0 + .8 * math.sin(i * 2.4), 1.8, 2.0 + 3.6 * ((i * .618) % 1))), Vector((-1.2, -.1, 5.0)); p = A.lerp(B, u); v.location = (p.x, p.y - .6 * math.sin(u * 3.14), p.z + 1.2 * math.sin(u * 3.14)) if i1 and t > PER else (0, 0, -60); v.scale = (.46 * (1 - .6 * u),) * 3
    for k, (q, f_) in enumerate(zip(grB, flB)): q.pon(t); q.raiz.location = (1.45, -1.6, 0) if k == j else (0, 0, -60); q.raiz.rotation_euler = (0, 0, R(-38)); w = 1 + .1 * math.sin(t * 24); T0 = Z[2 + k]; f_.location = (.9, .8, 6.0) if k == j else (0, 0, -60); f_.scale = (1.35 * w * max(.01, back(cl((t - T0 - .05) / .15))),) * 3
    if j >= 0: T0 = Z[2 + j] + .3; k = max(0, t - T0); d = [(-1.35 * out(cl(k / .5)), .5 * abs(math.sin(k * 9)) * math.exp(-2 * k)), (0, -3.4 * out(cl(k / .4))), (0, 5.5 * out(cl(k / .5)))][j]; rB.raiz.location = (-1.1 + d[0], .2, d[1]); poB(t, T0, (-1.1, -.2, .4), 1.6, .5); hoB.location = (-1.1, .2, .02) if j == 1 else (0, 0, -60)
    else: poB(t, 1e8, (0, 0, 0)); hoB.location = (0, 0, -60); rB.raiz.location = (-1.2 + (.18 * math.sin(t * 23) if t > PER else 0), 0, .22 * abs(math.sin(t * 11)) * (t > PER))
    anB.scale = (1, 1, 1 + .15 * math.sin(t * 30) * (t > PER)); pop(s14, t, Z[1] + .05, PER - .1, (-.4, .6, 7.2), .95, -4, True)
DECORADOS["B"] = (B_, actB, ("#e0f4ff", .42))

# ================= C. La pared =================
C_ = vac((400, 0, 0)); fC = [fon(C_, n, em=.95, y=50, w=160, h=115, z=30) for n in ("x_dia", "x_tarde", "x_noche")]; caja((80, 60, .4), (0, 20, -.2), matimg("x_ced", .85, 0, False, (10, 8)), C_, 0); muC = vac((1.55, 1.2, 0), C_); caja((1.4, 5.0, 6.0), (.7, 0, 3.0), matimg("x_muro", .85), muC, .06); [caja((1.7, .8, .6), (.7, -2.0 + 1.0 * k, 6.25), mat("#b8b0a8", .8), muC, .05) for k in range(5)]; rC = Pj("rojo", C_, (0, 0, 0), 80, .98); rC.voz = None; antena(rC); baC = vac((0, -.7, .1), rC.cab); [bola(r, p, mat("#e8e4dc", .85), baC, (1, .7, 1.2)) for r, p in ((.34, (0, 0, -.1)), (.3, (-.32, .05, .05)), (.3, (.32, .05, .05)), (.3, (0, .02, -.5)), (.2, (0, .02, -.85)))]; niC = vac((0, 0, 1.55), rC.cab); cil(.6, .3, (0, 0, .1), mat("#8a5a34", .9), niC, r2=.75); [bola(.18, (.24 * math.cos(a), .24 * math.sin(a), .34), mat("#f4f0e0", .5), niC, (1, 1, 1.25)) for a in (0, 2.1, 4.2)]; esC = [bola(.12, (0, 0, -60), mat("#ffd23f", .3, 0, 4), C_) for _ in range(6)]; siC = vac((0, 0, -60), C_); [siC, bola(.7, (0, 0, 0), mat("#ffe070", .4, 0, 4), siC)]; luC = vac((0, 0, -60), C_); bola(.6, (0, 0, 0), mat("#f0f0dc", .4, 0, 2), luC); sHo = letrero(C_, "x_horas", 3.4, 1.4, "#ffffff"); teC = telarana(C_, (.9, -.6, 4.4), .8); caC = caracol(C_, .42, "#e88a5a") if False else None; L_C = [luz("AREA", (-6, -8, 9), 1300, "#fff0d8", 6, C_, (0, 1, 2)), luz("AREA", (7, -7, 6), 600, "#b0c8ff", 5, C_, (0, 1, 2)), luz("AREA", (0, 9, 10), 600, "#ffe0b0", 5, C_, (0, 1, 2))]
rC.poses = [(-9, "pie", 0)]; rC.emos = [(-9, "normal", 0), (HOR, "sueno", .2), (PAR, "pena", .2)]; rC.anda = [(Z[5] - .1, Z[6], 6)]; PG = .52
def actC(t):
    k = (t - Z[5]) / PG; n = int(max(0, k)); u = k - n; x = -.75 + 1.05 * (u / .45) ** 1.6 if u < .45 else .3 - 1.05 * out((u - .45) / .4); gol = math.exp(-((u - .47) / .06) ** 2); rC.pon(t); rC.raiz.location = (x, -.4, .1 * gol); rC.raiz.rotation_euler = (0, R(-9 * gol), R(62)); muC.rotation_euler = (0, R(.8 * gol), 0)
    dia = ((t - Z[5]) * .95) % 1; f_ = 0 if dia < .4 else 1 if dia < .55 else 2 if dia < .9 else 1; [setattr(o.location, "z", 30 if j == f_ else -300) for j, o in enumerate(fC)]; L_C[0].data.energy = (1300, 900, 420)[f_]; L_C[0].data.color = lin(("#fff0d8", "#ffb080", "#90a0ff")[f_])[:3]; a = 3.14159 * dia / .5; siC.location = (-5.5 * math.cos(a), 14, 7 + 5.5 * math.sin(a)) if dia < .5 else (0, 0, -60); b = 3.14159 * (dia - .5) / .5; luC.location = (-5.5 * math.cos(b), 14, 7 + 5.5 * math.sin(b)) if dia >= .5 else (0, 0, -60)
    baC.scale = (max(.001, su((t - HOR - .2) / .8)),) * 3; niC.scale = (max(.001, back(cl((t - HOR - .75) / .25))),) * 3; teC.location.z = 4.4 if t > HOR + .5 else -60
    for i, o in enumerate(esC): v = u - .45; b_ = i * 1.047; o.location = (.95 + .2 - 1.6 * v * 1.2 * abs(math.cos(b_)), -1.0 - .4 * v, 3.3 + 2.0 * v * math.sin(b_) * 1.4) if 0 < v < .5 else (0, 0, -60)
    pop(sHo, t, HOR, Z[6] - .03, (-1.0, .4, 6.6), .9, -4, True)
DECORADOS["C"] = (C_, actC, ("#d8e8ff", .34))

# ================= D. La mochila y el altar =================
D_ = vac((600, 0, 0)); fon(D_, None, "#3fb5a8", .8, y=34, w=150, h=120, z=30); caja((70, 50, .4), (0, 14, -.2), mat("#4ac4b4", .7), D_, 0); mcD = vac((0, .4, 0), D_); caja((2.6, 1.6, 2.9), (0, 0, 1.5), mat("#e8604a", .7), mcD, .45, seg=5); caja((1.9, .5, 1.3), (0, -.9, 1.0), mat("#c84a38", .7), mcD, .22, seg=4); caja((.5, .1, .3), (0, -1.18, 1.4), mat("#ffd23f", .3, .7), mcD, .05); tpD = vac((0, .7, 2.85), mcD); caja((2.5, 1.7, .4), (0, -.75, .1), mat("#c84a38", .7), tpD, .2, seg=4); [caja((.3, .3, 2.4), (x, .9, 1.5), mat("#8a3426", .7), mcD, .1) for x in (-.8, .8)]; ojD = ojos(mcD, 1.5, "#3a1410"); ojD.v.location = (0, -.86, 2.35); fsD = vac((0, 0, -60), D_); fosil(fsD, .95); rD = Pj("rojo", D_, (-2.6, .2, 0), 40, .92); rD.voz = None; antena(rD); coD = [vac((0, 0, -60), D_) for _ in range(12)]
for i, v in enumerate(coD): (caja((.5, .3, .6), (0, 0, 0), mat(CM[i % 7], .4), v, .1) if i % 3 == 0 else bola(.3, (0, 0, 0), mat(CM[i % 7], .3), v) if i % 3 == 1 else cil(.2, .7, (0, 0, 0), mat(CM[i % 7], .3), v))
hmD = humo(D_, 14, "#e8fff8", .26); sOt = letrero(D_, "x_otra", 4.2, 1.39, "#161828"); raD = [caja((.16, .06, 2.0), (0, 0, -60), mat("#ffe070", .4, 0, 3), D_, .02) for _ in range(12)]; tres(D_, a=(0, 0, 2), e=(1100, 560, 560), c=("#fff4e0", "#b0e8ff", "#fff0a0"), k=1.1)
rD.poses = [(-9, "toca", 0), (MOC, "manos_arriba", .12), (SIE, "casco", .15), (FOS, "manos_arriba", .15)]; rD.emos = [(-9, "normal", 0), (MOC, "susto", .1), (SIE, "nervio", .1), (FOS, "enfado", .15)]
SA_ = [MOC + .1, SIE - .05, SIE + .5, FOS]
def actD(t):
    rD.pon(t); s = [T for T in SA_ if t >= T]; T = s[-1] if s else -9; n = len(s); k = t - T; ult = n == 4; ab = 0 if not s else su(k / .1) if ult else su(k / .1) * (1 - su((k - .38) / .1)); tpD.rotation_euler = (R(-105 * ab), 0, 0); p = math.exp(-((k - .02) / .07) ** 2); mcD.scale = (1 + .1 * p, 1 + .1 * p, 1 - .14 * p); ojD(t, 0, .8 if ab > .5 else 0)
    if not s: fsD.location = (0, 0, -60)
    elif ult: fsD.location = (0, .1, 1.8 + 3.1 * back(cl(k / .3))); fsD.rotation_euler = (0, 0, R(360 * (1 - out(cl(k / .6))) + 14 * math.sin(t * 3))); fsD.scale = (1.3,) * 3
    else: fsD.location = (0, .1, 1.6 + 3.4 * 4 * (k / .46) * (1 - k / .46)) if k < .46 else (0, 0, -60); fsD.rotation_euler = (0, 0, k * 7); fsD.scale = (1,) * 3
    for i, v in enumerate(coD): k0 = t - SA_[0] - .02 * i; a = i * .52 + .2; vx = 4.4 * math.cos(a) * (1 if i % 2 else -1); z = 2.8 + (4.6 + 4.2 * ((i * .618) % 1)) * k0 - 8 * k0 * k0; v.location = (vx * k0, -1.2 * k0 - .3, z) if k0 > 0 and z > .2 and n == 1 else (0, 0, -60); v.rotation_euler = (k0 * 7, k0 * 5, i)
    for i, o in enumerate(raD): a = i * .5236 + t * .6; o.location = (2.3 * math.cos(a), .9, 4.9 + 2.3 * math.sin(a)) if ult and k > .2 else (0, 0, -60); o.rotation_euler = (0, R(90) - a, 0)
    hmD(t, T if s else 1e8, (0, -.6, 3.0), 1.7, .45); pop(sOt, t, SIE + .1, Z[7] - .03, (0, -.4, 7.9), .95, -4, True)
DECORADOS["D"] = (D_, actD, ("#d0fff4", .36))

# ================= E. El culto =================
E_ = vac((800, 0, 0)); fon(E_, "x_templo", em=.9, y=26, w=120, h=95, z=24); caja((60, 44, .4), (0, 10, -.2), mat("#4a3048", .6), E_, 0); [(cil(.6, 12, (x, y, 6), mat("#8a6a70", .7), E_), caja((1.6, 1.6, .5), (x, y, .25), mat("#a8848a", .6), E_, .06)) for x in (-5.2, 5.2) for y in (2.5, 6.5)]; [caja((5.2 - 1.3 * k, 2.8 - .6 * k, .5), (0, 4.6, .25 + .5 * k), mat("#a8848a", .6), E_, .06) for k in range(3)]; fsE = vac((0, 4.6, 3.6), E_); fosil(fsE, 1.35, "#ffcf7a"); luE = luz("POINT", (0, 3.0, 3.8), 900, "#ffd080", .6, E_); hzE = [caja((.2, .06, 2.6), (0, 0, 0), mat("#ffd870", .4, 0, 4), E_, .02) for _ in range(16)]; miE = gente(E_, 20, 1.05); hE = Pj("sac", E_, (0, .2, 0), 0, 1.0); hE.voz = "H"; cpE = vac((0, .3, 1.55), hE.cab); cil(.95, 1.5, (0, 0, .6), mat("#8a5cc8", .7), cpE, r2=.12); vaE = vac((0, 0, 0), hE.mano["d"]); cil(.06, 3.0, (0, 0, .2), mat("#a5743a", .6), vaE); fosil(vaE, .38, "#ffcf7a", (0, 0, 1.9)); veE = [(cil(.1, .5, (x, y, .25), mat("#fff4e0", .5), E_), bola(.1, (x, y, .62), mat("#ffc860", .3, 0, 9), E_, (1, 1, 1.7))) for x, y in ((-3.2, 1.2), (3.2, 1.2), (-2.6, 3.0), (2.6, 3.0), (-3.8, -.6), (3.8, -.6))]; luz("AREA", (-5, -8, 7), 1150, "#ffc8a0", 5, E_, (0, 0, 2)); luz("AREA", (5, -7, 6), 360, "#c0a0ff", 5, E_, (0, 0, 2))
hE.poses = [(-9, "manos_arriba", 0), (DEC, "susurra", .3)]; hE.emos = [(-9, "fijo", 0), (DEC, "pillo", .3)]
def actE(t):
    hE.pon(t); fsE.location.z = 3.7 + .18 * math.sin(t * 2.4); fsE.rotation_euler = (0, t * .7, 0); luE.data.energy = 900 + 260 * math.sin(t * 9); inc = 55 * (.5 + .5 * math.sin(t * 4.4))
    for i, m_ in enumerate(miE): x = -3.6 + 1.8 * (i % 5); y = 2.6 - 1.25 * (i // 5) if i < 10 else -1.2 - 1.1 * ((i - 10) // 5); m_.pon(t, (x + .3 * (i % 2), y, 0) if abs(x) > .9 else (0, 0, -60), 180, 0, 1, 170 - inc * 1.5, i, 0, 0)
    for i, m_ in enumerate(miE): m_.v.rotation_euler = (R(-inc * .75), 0, R(180))
    for i, o in enumerate(hzE): a = i * .3927 + t * .35; o.location = (3.0 * math.cos(a), 5.6, 3.7 + 3.0 * math.sin(a)); o.rotation_euler = (0, R(90) - a, 0); o.scale = (1, 1, 1 + .25 * math.sin(t * 6 + i))
DECORADOS["E"] = (E_, actE, ("#a07890", .26))

# ================= F. Los doce globos =================
F_ = vac((1000, 0, 0)); fon(F_, "x_tarde", em=1.0, y=60, w=220, h=200, z=56); nubes(F_, [(-9, 44, 20, 2.0), (8, 46, 25, 2.3), (-1, 48, 31, 1.8)], "#ffe0d8"); bola(18, (0, 14, -17.4), mat("#7ac070", .85), F_); rF = Pj("rojo", F_, (0, .4, .1), 0, .98); rF.voz = None; antena(rF); bcF = [Bicho(F_, CM[i % 7], i % 6, .72) for i in range(12)]; glF = [globo(F_, CM[(i + 3) % 7]) for i in range(12)]; sDo = letrero(F_, "x_doce", 4.4, 1.61, "#ffffff"); laF = [bola(.1, (0, 0, -60), mat("#9ae0ff", .1, 0, 1), F_) for _ in range(12)]; tres(F_, a=(0, 1, 4), e=(1200, 640, 700), c=("#fff0e0", "#c0b0ff", "#ffc0a0"), k=1.2); lF = Pj("lla", F_, (0, -1.4, .3), 0, 1.0); lF.voz = "L"; mnF = gente(F_, 8, 1.3)
rF.poses = [(-9, "manos_arriba", 0), (SUE + .1, "ofrece", .12), (DOC, "manos_arriba", .3)]; rF.emos = [(-9, "feliz", 0), (SUE + .1, "susto", .1), (DOC + .3, "pena", .3)]; lF.poses = [(-9, "casco", 0), (ESO, "manos_arriba", .2)]; lF.emos = [(-9, "triste", 0)]; lF.tiembla = [(Z[9], Z[10], .03)]
def actF(t):
    i9 = t >= Z[9] - .02; rF.pon(t); lF.pon(t); (rF if i9 else lF).raiz.location = (0, 0, -60)
    for i, (b, g_) in enumerate(zip(bcF, glF)):
        a = i * 2.39996; r = .9 + .19 * i; x, y, z = r * math.cos(a), 1.2 + .5 * math.sin(a), 5.0 + .22 * i + .5 * math.sin(a * 1.3); k = max(0, t - SUE - .05 * i); d = Vector((x, 0, .8)).normalized(); p = Vector((x * (1 + .5 * k) + .12 * math.sin(t * 2 + i), y + .5 * k, z + 1.15 * k + .5 * k * k + .1 * math.sin(t * 3 + i))); g_.location = p if not i9 or p.z < 40 else (0, 0, -60); g_.rotation_euler = (0, R(6 * math.sin(t * 2 + i)), 0); b.pon(t, (p.x, p.y, p.z - 3.2), 0, 0, 1, i, 8 * math.sin(t * 2.4 + i), 1, 0, -.5)
    for i, o in enumerate(laF): u = (t * 1.3 + i / 12) % 1; s = (-1) ** i; o.location = (s * (.3 + .9 * u), -2.45, 3.6 + .5 * u - 2.6 * u * u) if i9 else (0, 0, -60)
    for i, m_ in enumerate(mnF): m_.pon(t, ((-3.6 + 1.0 * i) if i < 3 else (1.7 + .95 * (i - 3)) if i < 6 else 60, .6 + .5 * (i % 2), .1), (60 if i % 2 else -60) * (1 if int(t * 3 + i) % 2 else -1), .3, 1, 85, i) if i9 else m_.pon(t, (0, 0, -60))
    pop(sDo, t, DOC, Z[9] - .03, (0, -.8, 7.6), .85, -4, True)
DECORADOS["F"] = (F_, actF, ("#ffd8d0", .38))

PLANOS = [
 (0, MIL + .1, "A", cam((1.4, -6.0, 7.4), (.6, -8.0, 7.2), (0, 2, 5.6), (0, 2, 5.3), 22, 22, 7)),
 (MIL + .1, SOL - .1, "A", cam((-1.8, -10.4, 3.6), (-.6, -11.4, 4.2), (0, 2, 4.9), (0, 2, 5.0), 21, 21, 10)),
 (SOL - .1, Z[1], "A", cam((-.8, -3.6, 7.4), (-.3, -2.6, 7.3), (0, 2.4, 6.9), (0, 2.4, 6.9), 23, 24, 4)),
 (Z[1], PER - .1, "B", cam((1.0, -9.6, 3.6), (.6, -8.8, 3.6), (.5, 0, 4.0), (.4, 0, 4.0), 22, 23, 8)),
 (PER - .1, Z[2], "B", cam((-2.4, -6.8, 2.8), (-1.8, -6.6, 3.0), (-.4, 0, 3.6), (-.2, 0, 3.7), 21, 22, 5)),
 (Z[2], Z[3], "B", cam((.6, -7.4, 3.0), (.2, -7.0, 3.0), (.1, 0, 3.8), (-.1, 0, 3.8), 21, 21, 5)),
 (Z[3], Z[4], "B", cam((.9, -7.0, 3.4), (.5, -6.6, 3.4), (.2, 0, 3.7), (.2, 0, 3.6), 21, 21, 5)),
 (Z[4], Z[5], "B", cam((.3, -7.6, 2.6), (0, -7.4, 2.6), (.1, 0, 3.9), (.1, 0, 4.4), 21, 21, 5)),
 (Z[5], HOR - .06, "C", cam((-1.6, -7.4, 3.0), (-1.0, -7.0, 3.0), (-.1, 0, 3.3), (0, 0, 3.3), 22, 23, 6)),
 (HOR - .06, Z[6], "C", cam((-.4, -5.8, 3.2), (-.2, -5.0, 3.2), (.1, 0, 3.7), (.2, 0, 3.7), 21, 22, 4)),
 (Z[6], SIE - .15, "D", cam((1.2, -8.6, 3.2), (.6, -8.0, 3.2), (0, 0, 3.5), (0, 0, 3.6), 22, 23, 6)),
 (SIE - .15, Z[7], "D", cam((-.8, -8.8, 3.4), (-.3, -8.2, 3.6), (0, 0, 4.2), (0, 0, 4.4), 22, 23, 6)),
 (Z[7], DEC - .05, "E", cam((.8, -9.2, 2.6), (.3, -7.8, 2.8), (0, 1, 3.7), (0, 1, 3.7), 21, 22, 7)),
 (DEC - .05, Z[8], "E", cam((-.4, -5.0, 3.2), (-.2, -4.2, 3.3), (0, 0, 3.6), (0, 0, 3.6), 22, 24, 3.5)),
 (Z[8], SUE - .1, "F", cam((1.0, -8.8, 2.8), (.5, -8.2, 2.9), (0, 0, 4.2), (0, 0, 4.2), 21, 22, 7)),
 (SUE - .1, Z[9], "F", cam((-.6, -9.6, 1.6), (-.3, -10.0, 1.6), (0, 0, 4.7), (0, 0, 6.2), 20, 20, 8)),
 (Z[9], Z[10], "F", cam((.5, -7.0, 3.0), (.2, -6.0, 3.2), (0, -1, 3.4), (0, -1, 3.5), 23, 24, 4)),
 (Z[10], DIE - .1, "A", cam((1.0, -5.0, 7.2), (.6, -5.6, 7.4), (0, 2, 7.6), (0, 2, 7.8), 22, 22, 6)),
 (DIE - .1, FIN + 9, "A", cam((-1.4, -12.2, 4.0), (0, -13.0, 4.8), (0, 2, 5.8), (0, 2, 6.1), 21, 21, 12)),
]
