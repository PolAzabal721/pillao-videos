# La criatura que se coló. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; SIN = kw(0, "sin", -.2); ACA = kw(1, "acabado", -.35); CABE = kw(1, "cabe", -.35); NAD = kw(2, "nada", -.25); BOR = kw(3, "borrar", -.25); HUE = kw(3, "huequito", -.35); TRE = kw(3, "trescientos", -.2); CAB = kw(4, "cabe", -.25); CUE = kw(5, "cuelan", -.35); NUM = kw(5, "ciento", -.25); PER = kw(6, "pero", -.15); APA = kw(6, "aparece", -.45); NOE = kw(7, "existe", -.5); GRA = kw(8, "gracioso", -.35); SOR = kw(9, "sortean", -.2); SET = kw(9, "setenta", -.3); NOP = kw(10, "no", -.2)
TIPO.update(pro=dict(ropa="#3a8a9a", ropa2="#ffffff", pant="#3a3f50", pelo="#14141c", piel="#f0c49a", zap="#ffffff", corte="revuelto"), pr2=dict(ropa="#e8a03a", ropa2="#ffffff", pant="#4a4a7a", pelo="#3a2418", piel="#f4cfa8", zap="#e23b45", corte="mono", gafas2=1), jef=dict(ropa="#8a3a5a", ropa2="#6a2a44", pant="#2a2a3a", pelo="#6a6e7c", piel="#e8b890", zap="#15151b", corbata="#ffd23f", corte="lado", ancho=1.18), nin=dict(ropa="#3a7ae8", ropa2="#ffffff", pant="#e23b45", pelo="#5a3420", piel="#f7d6b8", zap="#ffffff", corte="revuelto"), ma2=dict(ropa="#3fb56a", ropa2="#ffffff", pant="#ffd23f", pelo="#1c1410", piel="#a86a44", zap="#ffffff", corte="afro"))
CB = ("#ff8a5a", "#5aa8f0", "#ffd23f", "#aa78e6", "#5ac88c", "#f06ea0", "#8296aa", "#f0a03c")
def antifaz(q): caja((1.66, .06, .36), (0, -.87, .82), mat("#16171d", .5), q.cab, .04) if False else None
def linterna(q): v = vac((0, 0, 0), q.mano["d"]); cil(.1, .6, (0, 0, -.3), mat("#e23b45", .3), v); cil(.2, .2, (0, 0, -.68), mat("#fff6c0", .2, 0, 6), v, r2=.12)

# ================= A. De noche, con el saco =================
A_ = vac((0, 0, 0)); fon(A_, "x_noche", em=.95, y=50, w=160, h=120, z=30); estrellas(A_, 60, 24, (12, 36), (40, 46)); caja((80, 60, .3), (0, 20, -.15), mat("#3a4468", .8), A_, 0); crA = cartucho_g(A_, 1.55, img="x_etiq", pos=(1.6, 5.2, 0)); puA = puerta(A_, (-1.0, 4.3, 0), 1.5, 2.9, "#5a606e", 0, "#7a808e", "#ffd890"); puA.v.location = (-1.0, 4.42, 0); d1A = Pj("pro", A_, (0, 0, 0), 60, .92); d2A = Pj("pr2", A_, (0, 0, 0), 60, .92); d1A.voz = d2A.voz = None; saA = vac((0, 0, -60), A_); SA = tela("#b88a5a", .9, 20); bola(.95, (0, 0, .85), SA, saA, (1.15, 1, .95)); cil(.32, .5, (0, 0, 1.85), SA, saA, r2=.5); cil(.36, .1, (0, 0, 1.68), mat("#e23b45", .5), saA); coA = Colado(saA, .82); hzA = [luz("SPOT", (x, -5, 13), 3000, "#fff0c0", .4, A_, (0, 0, 0), 26) for x in (-6, 6)]; ciA = [cil(1.7, .02, (0, 0, -60), mat("#fff2b8", .9, 0, .55), A_, bev=0) for _ in hzA]; luz("AREA", (-6, -9, 9), 1500, "#a0b0f0", 6, A_, (0, 1, 2)); luz("AREA", (7, -7, 6), 950, "#ffd0b0", 5, A_, (0, 1, 2)); luz("AREA", (0, 3, 12), 520, "#c0c8ff", 6, A_, (0, 3, 2)); sSh = letrero(A_, "x_ssh", 2.8, 1.32, "#ffffff"); luP = luz("POINT", (-1.0, 3.4, 1.8), 0, "#ffd890", .4, A_)
for q in (d1A, d2A): q.anda = [(-1, SIN + .4, 5)]; q.emos = [(-9, "nervio", 0), (SIN, "pillo", .2)]
d1A.poses = [(-9, "ofrece", 0), (SIN + .5, "susurra", .2)]; d2A.poses = [(-9, "ofrece", 0), (SIN + .5, "manos_arriba", .2)]
def actA(t):
    u = cl(t / (SIN + .4)); pas = int(u * 6) + su(((u * 6) % 1) / .6); x = -4.4 + 3.6 * min(pas, 6) / 6; y = .2 + 1.6 * u; [q.pon(t) for q in (d1A, d2A)]; b = .3 * abs(math.sin(u * 6 * math.pi)); d1A.raiz.location = (x + 1.45, y, b * .5); d2A.raiz.location = (x - 1.45, y - .1, b * .5); gi = 70 if u < 1 else 20; d1A.raiz.rotation_euler = (0, 0, R(gi)); d2A.raiz.rotation_euler = (0, 0, R(gi)); saA.location = (x, y - .5, .55 + b); saA.rotation_euler = (0, R(9 * math.sin(t * 9)), 0); saA.scale = (1 + .06 * math.sin(t * 14), 1, 1 + .06 * math.cos(t * 14)); k = back(cl((t - .5) / .25)) * (1 if t < 1.5 or t > SIN + .3 else 0); coA.pon(t, (0, -.1, .7 + .85 * k), 0, 0, 1, 0, 8 * math.sin(t * 6), 1, math.sin(t * 4), 0); puA(100 * su((t - SIN) / .4)); luP.data.energy = 420 * su((t - SIN) / .4)
    for i, (l, c) in enumerate(zip(hzA, ciA)): P_ = (3.6 * math.sin(t * 1.7 + i * 2.6) + (2.6 if i else -2.4), 1.2 + 1.2 * math.cos(t * 1.3 + i), .03); c.location = P_; d = Vector(P_) - Vector(l.location); l.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    pop(sSh, t, SIN + .5, Z[1] - .03, (-1.0, .4, 6.6), .9, -5, True)
DECORADOS["A"] = (A_, actA, ("#8090d8", .38))

# ================= B. La estantería llena =================
B_ = vac((200, 0, 0)); cuarto(B_, 14, 9, 17, mat("#8a94a8", .5), mat("#5a6a8a", .85), zoc="#3a4460"); tres(B_, a=(0, 0, 3), e=(960, 560, 420), c=("#fff0d8", "#a8c0ff", "#ffb0d0"), k=1.1); EST = mat("#c8ccd8", .4, .2); NX, NZ = 5, 4; caja((8.0, 1.8, .2), (0, 3.2, .3), EST, B_, .03); [caja((8.0, 1.8, .14), (0, 3.2, .4 + 1.55 * k), EST, B_, .03) for k in range(NZ + 1)]; [caja((.14, 1.8, 6.3), (-3.95 + 1.58 * k, 3.2, 3.5), EST, B_, .03) for k in range(NX + 1)]; caja((8.0, .1, 6.3), (0, 4.1, 3.5), mat("#4a5670", .7), B_, 0); bcB = []
for i in range(NX * NZ):
    c, f = i % NX, i // NX; bcB.append((Bicho(B_, CB[(i * 3) % 8], i % 6, .98, ("#ffffff", "#fff0c0", "#e0f0ff")[i % 3]), (-3.16 + 1.58 * c, 2.7, .48 + 1.55 * f), i))
HU = 7   # la casilla que queda libre
jB = Pj("jef", B_, (0, -.6, 0), 0, 1.0); jB.voz = "J"; ciB = [caja((8.6, .06, .42), (0, 2.2, 3.6), mat("#e23b45", .5), B_, .01, (0, a, 0)) for a in (24, -24)]; pB = Pj("pro", B_, (0, 0, 0), 0, .95); pB.voz = "H"; esB = vac((0, 0, 0), pB.mano["d"]); cil(.05, 2.2, (0, 0, -.4), mat("#a5643a", .6), esB); caja((.9, .3, .4), (0, 0, -1.6), mat("#ffd23f", .8), esB, .05); prB = [vac((0, 0, -60), B_) for _ in range(7)]; [((caja((.8, .6, .7), (0, 0, .35), mat("#a5743a", .7), v, .04), plano(.66, .44, (0, -.31, .36), matimg("x_test", .7), v)) if i % 2 else (cil(.34, .8, (0, 0, .45), mat("#ff7a2a", .5), v, r2=.05), caja((.8, .8, .1), (0, 0, .05), mat("#ff7a2a", .5), v, .02), cil(.24, .14, (0, 0, .48), mat("#ffffff", .5), v, r2=.19))) for i, v in enumerate(prB)]; coB = Colado(B_, .84); moB = vac((0, 0, 0), pB.tr); caja((1.3, .6, 1.4), (0, .72, .7), mat("#e8703a", .7), moB, .2); s96 = letrero(B_, "x_1996", 3.4, 1.43, "#161828"); sLl = letrero(B_, "x_lleno", 3.4, 1.25, "#ffffff"); s3B = letrero(B_, "x_300", 3.6, 1.08, "#161828"); s15 = letrero(B_, "x_151", 1.5, .71, "#ffd23f"); meB = vac((0, 0, -60), B_); caja((1.4, .05, .2), (0, 0, 0), mat("#ffd23f", .5), meB, .01); [caja((.03, .02, .12), (-.6 + .15 * k, -.03, .03), mat("#22222a", .5), meB, 0, seg=1) for k in range(9)]; hmB = humo(B_, 14, "#e8e8f0", .24); luH = luz("POINT", (0, 2.2, 0), 0, "#fff0a0", .3, B_)
jB.poses = [(-9, "explica", 0), (CABE, "jarras", .2), (Z[2] - .02, "senala", 0), (NAD, "jarras", .15)]; jB.emos = [(-9, "feliz", 0), (Z[2] - .02, "enfado", 0)]; pB.poses = [(-9, "ofrece", 0), (HUE, "manos_arriba", .15), (TRE, "senala", .2), (Z[4] - .02, "susurra", 0), (CAB, "senala", .2), (Z[5] - .02, "toca", 0), (CUE + .3, "manos_arriba", .15), (NUM, "triunfo", .15)]; pB.emos = [(-9, "normal", 0), (HUE, "susto", .1), (TRE, "pillo", .2), (Z[5] - .02, "nervio", 0), (CUE + .3, "feliz", .1)]; pB.giros = [(-9, 60, 0), (HUE, 150, .2), (TRE, 150, 0), (Z[4] - .02, 14, 0), (Z[5] - .02, 170, 0), (NUM, 10, .2)]; pB.sitio = [(-9, (-3.4, .6, 0), 0), (HUE, (-2.2, .7, 0), .3), (Z[4] - .02, (-1.4, -.4, 0), 0), (Z[5] - .02, (-1.35, 1.05, 0), 0), (NUM, (-2.1, .5, 0), .25)]
HP = Vector((-3.16 + 1.58 * (HU % NX), 2.7, .48 + 1.55 * (HU // NX)))
def actB(t):
    i1, i3, i4, i5 = t < Z[2] - .02, Z[3] - .02 <= t < Z[4] - .02, Z[4] - .02 <= t < Z[5] - .02, t >= Z[5] - .02; jB.pon(t); pB.pon(t); jB.raiz.location.z = jB.raiz.location.z if t < Z[3] - .02 else -60; esB.scale = (1, 1, 1) if i3 else (.001,) * 3; moB.scale = (1, 1, 1) if i4 else (.001,) * 3
    if t < Z[3] - .02: pB.raiz.location.z = -60
    for b, p, i in bcB:
        T0 = Z[1] - .1 + .045 * i; v = i == HU and t >= Z[3] - .02; b.pon(t, p if not v else (0, 0, -60), 0, .22 if not i5 else .3 * (t > NUM), back(cl((t - T0) / .2)) if i1 else 1, i * 1.7, 0, 1, .9 * math.sin(t * 1.4 + i) if t < Z[5] else -.5, 0)
    [setattr(o, "scale", (max(.001, su((t - CABE - .12 * j) / .18)) if t < Z[3] - .02 else .001, 1, 1)) for j, o in enumerate(ciB)]; ba = math.sin((t - BOR) * 9)
    for i, v in enumerate(prB):
        T0 = BOR + .05 + .1 * i; k = t - T0; a = i * 1.3; q0 = HP + Vector((-.5 + .17 * i, -.2 - .06 * i, .02 + .2 * (i % 3)))
        if not i3: v.location = (0, 0, -60); continue
        if k < 0: v.location = q0; v.scale = (.55,) * 3; v.rotation_euler = (0, R(12 * math.sin(i)), 0)
        else: v.location = (q0.x + (2.4 + .5 * i) * k, q0.y - 3.4 * k, max(.0, q0.z + 2.6 * k - 6.5 * k * k)) if k < 1.3 else (0, 0, -60); v.rotation_euler = (k * 6, k * 5, i); v.scale = (.55 + .25 * min(1, k),) * 3
    if i3: pB.mano["d"].rotation_euler = (0, 0, 0)
    pu = su((t - CUE + .1) / .3); luH.location = (HP.x, HP.y - .4, HP.z + .6); luH.data.energy = 90 * (i3 and t > HUE) + 60 * i4
    if i4: coB.pon(t, (-1.4, .25, 3.3 + .5 * back(cl((t - Z[4] - .25) / .25)) - .6), 14, .1, 1, 0, 8 * math.sin(t * 5), 1, .9, 0)
    elif i5: w = .05 * math.sin(t * 44) * (t < CUE); A = Vector((HP.x + .1, 1.0, HP.z - .1)); p = A.lerp(HP, pu); coB.pon(t, (p.x + w, p.y, p.z), 0, .3 * (t > NUM), 1, 0, 0, .82 + .18 * pu + .06 * math.sin(t * 30) * (t < CUE), 0, .5 if t < CUE else 0)
    else: coB.pon(t, (0, 0, -60))
    hmB(t, CUE + .1 if i5 else 1e8, (HP.x, HP.y - .8, HP.z + .6), 1.5, .5); meB.location = (HP.x, HP.y - .95, HP.z + .1) if TRE < t < Z[4] else (0, 0, -60); pop(s96, t, Z[1] + .05, CABE - .05, (0, .4, 7.4), .95, -4, True); pop(sLl, t, CABE, Z[2] - .03, (0, .4, 7.4), .95, 4, True); pop(s3B, t, TRE, Z[4] - .03, (-.45, .4, 5.0), .62, -4, True); pop(s15, t, NUM, Z[6] - .03, (HP.x, HP.y - 1.0, HP.z - .1), .95, 0, True)
DECORADOS["B"] = (B_, actB, ("#d0d8f0", .34))

# ================= E. La hierba alta =================
E_ = vac((400, 0, 0)); fon(E_, "x_dia", em=1.0, y=50, w=160, h=115, z=30); nubes(E_, [(-9, 40, 16, 1.8), (8, 42, 20, 2.0)]); caja((80, 60, .4), (0, 20, -.2), mat("#6cc466", .85), E_, 0); [arbol(E_, x, y, s) for x, y, s in ((-7, 10, 1.6), (7.4, 9, 1.5), (-3.4, 14, 1.3), (3.6, 15, 1.2))]; HB = [mat(c, .8) for c in ("#3f9a4c", "#4aac56", "#358a44")]; _g = random.Random(3); hiE = [cil(.13, 1.5 + .5 * _g.random(), (_g.uniform(-3.4, 3.4), _g.uniform(1.4, 4.0), .75), HB[i % 3], E_, (_g.uniform(-10, 10), _g.uniform(-12, 12), 0), r2=.01, v=5, bev=0) for i in range(150)]; hiR = [tuple(o.rotation_euler) for o in hiE]; nE = Pj("nin", E_, (-1.3, -.2, 0), 0, .92); nE.voz = "L"; n2E = Pj("ma2", E_, (1.9, -.1, 0), 0, .9); n2E.voz = None; cnE = vac((0, 0, 0), nE.mano["d"]); caja((.62, .2, 1.05), (0, -.16, .05), mat("#b8bcc8", .4), cnE, .08); caja((.46, .04, .42), (0, -.27, .28), mat("#9ac83a", .3, 0, .8), cnE, .03); coE = Colado(E_, 1.0); glE = [caja((.34, .34, .34), (0, 0, -60), mat(c, .4, 0, .9), E_, .02, seg=1) for c in ("#ff4ad8", "#3affe0", "#ffffff", "#16171d") * 9]; sNo = letrero(E_, "x_exi", 4.2, 1.39, "#ffffff"); exE = letra("!", 1.8, mat("#ffd23f", .3, 0, 1.4), E_, (0, 0, -60)); tres(E_, a=(0, 1, 2), e=(1300, 620, 620), c=("#fff4e0", "#b0d8ff", "#fff0c0"), k=1.15); bsE = [Bicho(E_, CB[i], i % 6, .7) for i in range(3)]
nE.poses = [(-9, "movil", 0), (PER + .5, "senala", .2), (APA, "manos_arriba", .12), (Z[7] - .02, "triunfo", 0)]; n2E.poses = [(-9, "senala", 0), (APA + .05, "manos_arriba", .12), (Z[7] - .02, "casco", 0)]; nE.emos = [(-9, "normal", 0), (PER + .4, "fijo", .1), (APA, "susto", .08), (Z[7] - .02, "feliz", 0)]; n2E.emos = [(-9, "feliz", 0), (APA + .05, "susto", .08)]; nE.giros = [(-9, 10, 0), (PER + .4, 150, .2), (APA + .15, 20, .25), (Z[7] - .02, 0, 0)]; n2E.giros = [(-9, -30, 0), (PER + .4, 200, .2), (APA + .2, -20, .25)]
def actE(t):
    nE.pon(t); n2E.pon(t); ag = 1 if PER < t < APA + .3 else .15; [setattr(o, "rotation_euler", (r[0] + .22 * ag * math.sin(t * 13 + i), r[1] + .3 * ag * math.sin(t * 15 + i * 1.7), 0)) for i, (o, r) in enumerate(zip(hiE, hiR))]; k = t - APA
    for i, o in enumerate(glE): u = (t * 3.4 + i * .37) % 1; o.location = (2.4 * math.sin(i * i * 1.37), 2.4 + math.cos(i * 2.1), .6 + 4.2 * ((i * .618) % 1)) if PER < t < APA + .35 and u < .45 else (0, 0, -60)
    for i, b in enumerate(bsE): b.pon(t, (-3.0 + 3.0 * i, 1.6 + .5 * (i % 2), .5), 0, .6, 1, i * 2) if t < PER else b.pon(t, (0, 0, -60))
    if t >= Z[7] - .02: b = abs(math.sin(t * 6)); coE.pon(t, (-1.3, -.15, 3.45 + .35 * b), 0, 0, 1, 0, 10 * math.sin(t * 6), .9 + .1 * b, 0, 0)
    elif k > 0: u = cl(k / .5); coE.pon(t, (.3, 2.2 - .9 * u, -.6 + 4.2 * u * (2 - u) * .55 + .35 * abs(math.sin((k - .5) * 7)) * (u >= 1)), 0, 0, 1.25, 0, 8 * math.sin(t * 6))
    else: coE.pon(t, (0, 0, -60))
    exE.location = (.3, 1.2, 5.6 + .2 * math.sin(t * 8)) if k > 0 and t < Z[7] - .02 else (0, 0, -60); pop(sNo, t, NOE, Z[8] - .03, (0, .8, 7.2), .95, -4, True)
DECORADOS["E"] = (E_, actE, ("#e0f4ff", .42))

# ================= F. ¿Quién ha sido? =================
F_ = hab(600, "#d8604a", "suelo_osc", 13, 9, 17, "#ffd23f", luces=dict(e=(820, 480, 380), c=("#fff0e0", "#b0c8ff", "#ffc0c0"))); jF = Pj("jef", F_, (-2.1, -.5, 0), 50, 1.08); jF.voz = "J"; qF = [Pj(k, F_, (x, y, 0), -20, .92) for k, x, y in (("pro", .5, .6), ("pr2", 2.0, .9), ("soc" if False else "fan3", 3.4, 1.2))]; [setattr(q, "voz", None) for q in qF]; coF = Colado(F_, .7); vpF = [bola(.2, (0, 0, -60), mat("#ffffff", .8), F_) for _ in range(14)]; ntF = [vac((0, 0, -60), F_) for _ in range(3)]; [(bola(.14, (0, 0, 0), mat("#ffffff", .3, 0, 1), v, (1.2, .5, .9)), caja((.05, .05, .6), (.14, 0, .3), mat("#ffffff", .3, 0, 1), v, .01)) for v in ntF]
jF.poses = [(-9, "golpe_arriba", 0), (Z[8] + .3, "senala", .12), (GRA, "golpe_arriba", .15), (GRA + .3, "golpe", .1)]; jF.emos = [(-9, "enfado", 0)]; jF.tiembla = [(Z[8], Z[9], .04)]
for i, q in enumerate(qF): q.poses = [(-9, ("jarras", "casco", "pie")[i], 0)]; q.emos = [(-9, "nervio", 0)]; q.mira = [(-9, (.9, .7), 0), (GRA, (-.9, 0), .15)]
def actF(t):
    jF.pon(t); [q.pon(t) for q in qF]; k = back(cl((t - GRA + .2) / .25)); coF.pon(t, (1.25, 1.5, 1.2 + 2.35 * k), 0, 0, 1, 0, 8 * math.sin(t * 5), 1, -1, 0)
    for i, o in enumerate(vpF): u = (t * 1.5 + i / 14) % 1; s = (-1) ** i; o.location = (-2.1 + s * (1.0 + 1.3 * u), -.4, 3.9 + 1.2 * u); o.scale = (max(.05, (.5 + 1.3 * u) * (1 - u)) * 1.6,) * 3
    for i, v in enumerate(ntF): u = (t * .9 + i / 3) % 1; v.location = (2.6 + .8 * u, .4, 3.8 + 1.8 * u); v.scale = (1.2,) * 3
DECORADOS["F"] = (F_, actF, ("#ffd8d0", .34))

# ================= G. El sorteo =================
G_ = hab(800, "#4a3ab8", "suelo_osc", 14, 10, 18, "#ffd23f", luces=dict(e=(900, 560, 480), c=("#fff0e0", "#a0b0ff", "#ffb0e0"))); boG = vac((0, 1.8, 3.9), G_); bola(2.3, (0, 0, 0), mfant("#bfe8ff", .14, .3), boG); [bola(.06, (2.32 * math.cos(a) * math.cos(b), 2.32 * math.sin(b), 2.32 * math.sin(a) * math.cos(b)), mat("#ffd23f", .3, .8), boG) for b in (-.5, .5) for a in [k * .16 for k in range(40)]]; [caja((.3, .5, 3.8), (x, 1.8, 1.9), mat("#ffd23f", .3, .7), G_, .06, (0, x * -4, 0)) for x in (-2.7, 2.7)]; caja((6.4, 1.6, .4), (0, 1.8, .2), mat("#ffd23f", .3, .7), G_, .08); coG = Colado(G_, 1.0)
def sobre(p, c): v = vac((0, 0, -60), p); caja((.8, .06, .52), (0, 0, 0), mat("#fbf6e6", .7), v, .02, seg=1); caja((.38, .02, .38), (0, -.035, .1), mat("#e8dfc4", .7), v, .01, (0, 45, 0), seg=1); bola(.07, (0, -.05, 0), mat(c, .4), v, (1, .4, 1)); return v
soG = [sobre(G_, ("#e23b45", "#3a8ae8", "#3fb56a")[i % 3]) for i in range(110)]; reG = vac((0, 0, -60), G_); caja((2.6, .12, 3.36), (0, .07, 0), mat("#fff0c0", .6), reG, .03); plano(2.5, 3.22, (0, 0, 0), matimg("x_rev", .5, .15), reG); s78 = letrero(G_, "x_78", 4.4, 1.45, "#161828"); jG = Pj("jef", G_, (-3.0, -.6, 0), 24, .96); jG.voz = None; pG = Pj("pro", G_, (3.0, -.6, 0), -24, .92); pG.voz = None; cfG = confeti(G_, n=60); _h = random.Random(5); SOG = [(_h.gauss(0, 1.9), _h.uniform(-2.2, 1.0), _h.uniform(0, 1), _h.uniform(0, 6)) for _ in soG]
jG.poses = [(-9, "ofrece", 0), (SET, "manos_arriba", .15)]; pG.poses = [(-9, "saluda", 0), (SET, "manos_arriba", .15)]; jG.emos = [(-9, "normal", 0), (SET, "susto", .1)]; pG.emos = [(-9, "feliz", 0), (SET, "susto", .1)]
def actG(t):
    jG.pon(t); pG.pon(t); boG.rotation_euler = (0, t * 2.2, 0); coG.pon(t, (.25 * math.sin(t * 3), 1.8, 3.2 + .5 * abs(math.sin(t * 5))), 0, 0, 1, 0, 20 * math.sin(t * 3)); k = t - SOR; reG.location = (0, -1.6, 4.0 + 7 * (1 - cl(k / .3)) ** 2) if k > 0 and t < SET - .15 else (0, 0, -60); reG.rotation_euler = (0, R(-5 + 4 * math.sin(t * 4)), R(360 * (1 - out(cl(k / .5)))))
    for i, (v, (x, y, z, a)) in enumerate(zip(soG, SOG)):
        if i < 16: b = t * 3.4 + i * .7; r = .6 + 1.2 * ((i * .37) % 1); v.location = (r * math.cos(b), 1.8 + .6 * math.sin(i * 2.1), 3.9 + r * math.sin(b)); v.rotation_euler = (b, b * .7, i); continue
        T0 = SET - .1 + .011 * i; k = t - T0; zf = .08 + max(0, 1.5 - .5 * abs(x)) * z
        if k < 0: v.location = (0, 0, -60); continue
        u = cl(k / .55); v.location = (x * 1.25, y - .9, zf + 9 * (1 - u) ** 1.6); v.rotation_euler = (R(90 * u) * (z > .3) + 7 * (1 - u), .3 * math.sin(a) + 5 * (1 - u), a)
    pop(s78, t, SET + .1, Z[10] - .03, (0, -.6, 7.4), .95, -4, True); cfG(t, SOR)
DECORADOS["G"] = (G_, actG, ("#c0b8ff", .32))

# ================= K. La flecha que no para de subir =================
K_ = vac((1000, 0, 0)); fon(K_, None, "#ff9a4a", .85, y=34, w=150, h=130, z=34); caja((70, 50, .4), (0, 14, -.2), mat("#f08838", .7), K_, 0); baK = [caja((1.15, 1.15, 1.0), (-2.9 + 1.45 * i, 2.6, 0), mat(CB[(i * 3) % 8], .4), K_, .06) for i in range(5)]; coK = Colado(K_, 1.15); ctK = [cartucho_g(K_, .26, ("#9aa0ae", "#e23b45", "#3a8ae8", "#3fb56a")[i % 4], None, (0, 0, -60)) for i in range(18)]; dK = [Pj(k, K_, (x, -.5, 0), g_, .92) for k, x, g_ in (("pro", -2.5, 14), ("nin", 0, 0), ("jef", 2.5, -14))]; [setattr(q, "voz", None) for q in dK]; sVe = letrero(K_, "x_venta", 4.4, 1.45, "#ffffff"); cfK = confeti(K_, n=80); bsK = [Bicho(K_, CB[i], i % 6, .72) for i in range(5)]; tres(K_, a=(0, 1, 3), e=(1200, 620, 620), c=("#fff4e0", "#ffd0a0", "#ffe0f0"), k=1.15)
for i, q in enumerate(dK): q.poses = [(-9, ("senala", "ofrece", "jarras")[i], 0), (NOP + .06 * i, ("triunfo", "manos_arriba", "triunfo")[i], .15)]; q.emos = [(-9, ("feliz", "normal", "serio")[i], 0), (NOP + .06 * i, "feliz", .1)]; q.salta = [(NOP + .15 + .5 * j + .1 * i, .6, .4) for j in range(5)]
def actK(t):
    [q.pon(t) for q in dK]; dK[1].raiz.location.z = dK[1].raiz.location.z if t > NOP - .12 else -60; HA = (1.0, 1.4, 1.5, 1.35, 1.45); su_ = su((t - NOP) / .8)
    for i, o in enumerate(baK): h = HA[i] * cl((t - Z[10] + .1 - .06 * i) / .2) + (1.2 + 1.25 * i) * su((t - NOP - .1 * i) / .35) + .12 * math.sin(t * 5 + i) * su_; h = max(.05, h); o.scale = (1, 1, h); o.location.z = h / 2
    p = min(4, max(0, (t - NOP - .15) / .22)); n = int(p); u = p - n; hz = lambda j: baK[min(4, j)].scale.z; x = -2.9 + 1.45 * p; z = hz(n) + (hz(n + 1) - hz(n)) * u + 1.0 * u * (1 - u) * 4 * .5; coK.pon(t, (x, 2.6, z), 0, .5 if p in (0, 4) else 0, 1, 0, 8 * math.sin(t * 6)); [b.pon(t, (-2.9 + 1.45 * i, 2.6, baK[i].scale.z), 0, .5, 1 if i != int(p + .5) else .001, i) for i, b in enumerate(bsK)]
    for i, v in enumerate(ctK): u = ((t - NOP) * .5 + i * .618) % 1; k = t - NOP - .04 * i; v.location = (-4.6 + 9.2 * ((i * .37) % 1), 5.0 + 1.5 * ((i * .73) % 1), 14 - 15 * u) if k > 0 else (0, 0, -60); v.rotation_euler = (t * 2 + i, t * 1.4 + i, 0)
    pop(sVe, t, NOP + .4, 1e9, (-1.5, -.2, 7.5), .78, -4, True); cfK(t, NOP + .3)
DECORADOS["K"] = (K_, actK, ("#ffe0c0", .38))

PLANOS = [
 (0, 1.7, "A", cam((-1.6, -8.4, 3.0), (-1.4, -7.4, 2.8), (-1.4, 0, 3.2), (-1.1, 0, 3.1), 22, 23, 6)),
 (1.7, SIN + .35, "A", cam((-1.8, -9.6, 2.2), (-1.0, -8.8, 2.4), (-.4, 1, 3.7), (-.4, 1, 3.7), 21, 22, 7)),
 (SIN + .35, Z[1], "A", cam((.6, -6.4, 2.8), (.2, -5.6, 2.9), (-.6, 1, 3.3), (-.6, 1, 3.4), 22, 23, 5)),
 (Z[1], CABE - .06, "B", cam((1.0, -8.8, 3.8), (.4, -8.0, 3.8), (0, 1, 4.0), (0, 1, 4.0), 22, 23, 7)),
 (CABE - .06, Z[2], "B", cam((-1.2, -9.4, 3.2), (-.5, -8.8, 3.4), (0, 1, 4.2), (0, 1, 4.2), 22, 22, 7)),
 (Z[2], Z[3], "B", cam((.7, -5.8, 3.0), (.3, -5.0, 3.1), (0, 0, 3.5), (0, 0, 3.5), 23, 25, 4)),
 (Z[3], HUE - .06, "B", cam((.2, -5.6, 3.0), (-.2, -5.2, 3.0), (-1.0, 1, 2.9), (-1.0, 1, 2.9), 21, 22, 5)),
 (HUE - .06, Z[4], "B", cam((.4, -4.2, 3.0), (0, -3.6, 3.0), (-.7, 2, 3.1), (-.6, 2, 3.1), 22, 23, 4)),
 (Z[4], Z[5], "B", cam((-.8, -5.4, 3.0), (-1.1, -4.8, 3.1), (-1.2, 0, 3.4), (-1.3, 0, 3.5), 22, 23, 4)),
 (Z[5], CUE - .15, "B", cam((1.2, -3.6, 3.0), (.8, -3.2, 2.9), (-.3, 2, 2.7), (-.3, 2, 2.7), 22, 23, 4)),
 (CUE - .15, Z[6], "B", cam((.6, -5.6, 3.0), (.1, -4.8, 3.0), (-.4, 2, 3.0), (-.4, 2, 3.0), 22, 23, 5)),
 (Z[6], PER + .1, "E", cam((-1.4, -8.6, 3.0), (-.8, -8.0, 3.0), (0, 1, 3.3), (0, 1, 3.3), 23, 24, 7)),
 (PER + .1, APA - .05, "E", cam((1.2, -6.4, 2.6), (.7, -5.8, 2.6), (.1, 1, 2.8), (.1, 1, 2.8), 21, 22, 6)),
 (APA - .05, Z[7], "E", cam((-.6, -8.2, 2.4), (-.2, -7.6, 2.5), (.2, 1, 3.6), (.2, 1, 3.6), 21, 22, 6)),
 (Z[7], Z[8], "E", cam((-.4, -7.4, 3.0), (-.8, -6.6, 3.2), (-.5, 0, 4.0), (-.8, 0, 4.1), 22, 23, 5)),
 (Z[8], GRA - .1, "F", cam((.2, -7.4, 3.0), (-.2, -6.8, 3.0), (.1, 0, 3.4), (-.1, 0, 3.4), 21, 22, 5)),
 (GRA - .1, Z[9], "F", cam((1.6, -6.4, 3.0), (1.4, -5.6, 3.0), (1.0, 0, 3.4), (1.1, 0, 3.4), 21, 22, 5)),
 (Z[9], SET - .15, "G", cam((-1.0, -9.6, 3.2), (-.4, -8.8, 3.4), (0, 0, 4.0), (0, 0, 4.1), 21, 22, 7)),
 (SET - .15, Z[10], "G", cam((1.0, -10.4, 3.0), (.4, -9.8, 3.4), (0, 0, 4.0), (0, 0, 4.0), 21, 22, 8)),
 (Z[10], NOP - .1, "K", cam((-.8, -9.0, 4.2), (-.4, -8.4, 4.0), (0, 1, 2.9), (0, 1, 2.9), 23, 24, 7)),
 (NOP - .1, FIN + 9, "K", cam((-1.0, -10.6, 2.6), (0, -11.4, 3.4), (0, 1, 4.4), (0, 1, 4.8), 21, 21, 9)),
]
