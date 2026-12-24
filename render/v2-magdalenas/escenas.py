# Las 402 magdalenas. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; CUA = kw(0, "cuatrocientas", -.2); COL3 = kw(1, "colores", -.45); YA = kw(2, "ya", -.15); MUC = kw(3, "mucho", -.15); IDE = kw(3, "idea", -.35); AZU = kw(4, "azúcar", -.3); ROJ = kw(5, "rojas", -.1); EST = kw(5, "estudio", -.4); SAB = kw(6, "saben", -.2); PIL = kw(7, "pillado", -.3); REG = kw(8, "regalan", -.2); GRA = kw(9, "gratis", -.2); LAR = kw(9, "largo", -.5); FUN = kw(10, "funciona", -.2); REC = kw(10, "receta", -.3)
RVA = ("#e2303e", "#3fbf62", "#3f7ae8")
TIPO.update(des=dict(ropa="#5a8ae8", ropa2="#ffffff", pant="#2b3350", pelo="#3a2a1c", piel="#f0c8a0", zap="#ffffff", corte="corto", barba="#3a2a1c", capucha=1), jug=dict(ropa="#e8a23f", ropa2="#c4822a", pant="#33406e", pelo="#1b1b22", piel="#c98a62", zap="#ffffff", corte="afro"), rep=dict(ropa="#ff7ab0", ropa2="#ffffff", pant="#5a3a6a", pelo="#b5532a", piel="#f4cfa8", zap="#ffffff", corte="coleta"), astro=dict(ropa="#3a3f55", ropa2="#e23b45", pant="#2b2f42", pelo="#5a3a22", piel="#e8b48a", zap="#1a1c24", corte="corto"))
def delantal(q): caja((.98, .1, 1.1), (0, -.42, .5), mat("#ffffff", .7), q.tr, .06); caja((.5, .08, .3), (0, -.48, .34), mat("#ffb0c8", .7), q.tr, .05)
def gorro(q): cil(.62, .4, (0, .02, 1.42), mat("#ffffff", .7), q.cab, v=20); [bola(.4, (.36 * math.cos(a), .02 + .36 * math.sin(a), 1.76), mat("#ffffff", .7), q.cab) for a in (0, 1.26, 2.5, 3.8, 5.0)]

# ================= A. La oficina: la avalancha =================
A_ = hab(0, "#3f8f9a", "suelo_claro", 14, 11, 17, "#ffffff", luces=dict(e=(620, 440, 320), c=("#fff4e0", "#c0d8ff", "#ffd0c0"))); pA = puerta(A_, (0, 5.2, 0), 3.0, 5.2, "#ffd23f", 0, "#ffffff"); caja((3.0, .1, 5.2), (0, 5.36, 2.6), mat("#fff0d0", .5, 0, 1.2), A_, 0); aD = Pj("des", A_, (0, .4, 0), 0, 1.0); aD.voz = "J"; NMA = 170; mgA = [magdalena(A_, RVA[k % 3], rn.uniform(.62, .84), (0, 0, -60)) for k in range(NMA)]; s402 = letrero(A_, "x_402", 3.0, 1.34, "#161828"); [planta(A_, (x, 4.0, 0), 1.5) for x in (-4.8, 4.8)]; PMA = []
for k in range(NMA): x = rn.uniform(-3.8, 3.8); y = rn.uniform(-2.4, 4.4); d_ = math.hypot(x, y - 1.2); PMA.append((x, y, max(0, (2.05 - .42 * d_) * rn.uniform(.1, 1.0)), .3 + 1.5 * rn.random() ** 1.3, rn.uniform(-50, 50), rn.uniform(-50, 50), rn.uniform(0, 360)))
nat = [bola(.2, (x, -.6, z), mat(c, .5), aD.cab, (1.2, .5, .9)) for x, z, c in ((-.4, 1.1, RVA[0]), (.42, .3, RVA[2]), (-.5, .35, RVA[1]))]; mgC = magdalena(aD.cab, RVA[0], .8, (.1, 0, 1.36))
aD.poses = [(-9, "saluda", 0), (.3, "manos_arriba", .1), (.8, "volando", .1), (1.5, "manos_arriba", .2), (Z[7] - .02, "explica", 0), (PIL, "ofrece", .15)]; aD.emos = [(-9, "feliz", 0), (.25, "susto", .08), (Z[7] - .02, "pena", 0)]; aD.giros = [(-9, 160, 0), (.45, 20, .2), (Z[7] - .02, 0, 0)]
def actA(t):
    aD.pon(t); pA(100 * su((t - .22) / .12)); i7 = t >= Z[7] - .05; aD.raiz.location.z = (1.5 * math.sin(cl((t - .6) / .8) * math.pi) + .55 * su((t - 1.0) / .5)) if not i7 else .45; [setattr(o.location, "z", (z if i7 else -60)) for o, z in zip(nat, (1.1, .3, .35))]; mgC.location.z = 1.36 if i7 else -60
    for o, (x, y, z, t0, a, b, c) in zip(mgA, PMA):
        u = (t - t0) / .75 if not i7 else 9
        if u < 0: o.location = (0, 0, -60); continue
        q = min(1, u); o.location = (x * q, 5.0 + (y - 5.0) * q, z * q + 2.2 * (1 - q) + 5.0 * q * (1 - q)); o.rotation_euler = (R(a + 500 * (1 - q)), R(b + 300 * (1 - q)), R(c)); 
        if i7 and math.hypot(x, y + 1.5) < 1.5: o.location = (0, 0, -60)
    pop(s402, t, CUA, Z[1], (0, 1.6, 6.0), .95, -5, True)
DECORADOS["A"] = (A_, actA, ("#e0f4f8", .4))

# ================= B. Los tres rayos de colores =================
B_ = vac((200, 0, 0)); fon(B_, "x_esp", em=1.0, y=50, w=200, h=140, z=34); caja((7, 26, .5), (0, 6, -.25), matimg("x_metal", .4, .3, False, (2, 6)), B_, .1); [caja((.2, 26, .1), (x, 6, .06), mat("#ffd23f", .4, 0, 2), B_, .02) for x in (-3.4, 3.4)]; cam_ = []; [(cil(1.15, .5, (x, 5.4, .25), mat("#3a3f5a", .3, .5), B_, v=30, bev=.06), cil(.95, .1, (x, 5.4, .54), mat(c, .3, 0, 5), B_, v=30)) for x, c in zip((-2.5, 0, 2.5), RVA)]; ray = [cil(.62, 16, (x, 5.4, 8.5), mat(c, .4, 0, 3.0), B_, v=24, bev=0) for x, c in zip((-2.5, 0, 2.5), RVA)]; lrB = [luz("POINT", (x, 4.2, 2.6), 260, c, .4, B_) for x, c in zip((-2.5, 0, 2.5), RVA)]; bJ = Pj("jug", B_, (0, -.6, 0), 0, .98); bJ.voz = "L"; flc = [vac((0, 0, -60), B_) for _ in range(14)]
for k, v in enumerate(flc): c = mat(COLC[k % 7], .4, 0, 1.2); caja((.5, 1.1, .1), (0, 0, 0), c, v, .03); [caja((.2, .8, .1), (x * .3, -.3, 0), c, v, .03, (0, 0, x * 45)) for x in (-1, 1)]
sta = letrero(B_, "x_tres", 3.7, 1.22, "#ffffff"); [bola(1.6, (-9, 34, 16), mat("#e8a060", .7, 0, .3), B_), bola(.9, (8, 30, 20), mat("#8fd0ff", .7, 0, .4), B_)]
bJ.poses = [(-9, "pie", 0), (COL3, "casco", .2), (Z[2], "explica", .1), (YA, "ofrece", .12)]; bJ.emos = [(-9, "serio", 0), (Z[2], "nervio", .1), (YA, "enfado", .1)]; bJ.giros = [(-9, 180, 0), (Z[2] - .05, 0, 0)]; bJ.anda = [(Z[1], COL3, 6)]; bJ.sitio = [(-9, (0, -3.6, 0), 0), (Z[1] + .02, (0, -.4, 0), max(.6, COL3 - Z[1]))]
def actB(t):
    bJ.pon(t); k = t - COL3
    for i, (o, l) in enumerate(zip(ray, lrB)): a = su((k - .12 * i) / .15); o.scale = (a * (1 + .06 * math.sin(t * 22 + i)) + .001, a * (1 + .06 * math.sin(t * 22 + i)) + .001, 1); l.data.energy = 300 * a
    for i, v in enumerate(flc): u = ((t - Z[1]) * .55 + i / 14) % 1; v.location = ((-2.6, -1.5, 1.5, 2.6)[i % 4] * (1 - .25 * u), -4 + 11 * u, 2.2 + 1.5 * math.sin(i * 1.7) + u) if t < COL3 + .1 else (0, 0, -60); v.rotation_euler = (0, 0, R(180 + 40 * math.sin(i * 2.2)))
    pop(sta, t, YA, 1e9, (0, 1.4, 6.2), .95, -4, True)
DECORADOS["B"] = (B_, actB, ("#a898f0", .3)); luz("AREA", (-6, -8, 9), 760, "#ffe6d0", 5, B_, (0, 0, 2)); luz("AREA", (7, -6, 6), 380, "#8f9cff", 5, B_, (0, 0, 2))

# ================= C. La fachada: seis pisos gritando =================
C_ = vac((400, 0, 0)); fon(C_, None, "#1a1a44", .5, y=30, w=220, h=170); caja((13, 2, 18), (0, 5, 8.6), mat("#8a4a5a", .8), C_, .1); vC = [(x, z) for z in (.9, 4.9, 8.9) for x in (-2.35, 2.35)]; qC = []
for i, (x, z) in enumerate(vC): caja((3.6, .3, 3.2), (x, 3.95, z + 1.5), mat("#fff0d8", .6), C_, .05); caja((3.2, .1, 2.8), (x, 3.86, z + 1.5), mat(("#ffb060", "#7fb0ff", "#ff90a0", "#a0e0a0", "#c0a0ff", "#ffe080")[i], .6, 0, .9), C_, 0); caja((3.8, 1.1, .24), (x, 3.4, z - .12), mat("#f3ead8", .6), C_, .05); [cil(.04, .9, (x - 1.7 + .42 * k, 2.94, z + .4), mat("#2b2d3a", .4, .5), C_) for k in range(9)]; caja((3.7, .1, .1), (x, 2.94, z + .86), mat("#2b2d3a", .4, .5), C_, .02); q = Pj(("fan1", "fan2", "rep", "fan3", "jug", "fan4")[i], C_, (x, 3.4, z), 0, .82); q.poses = [(-9, "enfado", 0)] + [(Z[3] + .1 * i + .32 * k, ("golpe_arriba", "manos_arriba", "enfado")[(k + i) % 3], .1) for k in range(int((IDE - Z[3]) / .32))] + ([(IDE, "pie", .2)] if i != 2 else [(IDE, "senala", .12), (IDE + .25, "triunfo", .12)]); q.emos = [(-9, "enfado", 0), (IDE, "feliz" if i == 2 else "serio", .15)]; q.salta = [(Z[3] + .1 * i + .5 * k, .3, .3) for k in range(int((IDE - Z[3]) / .5))]; qC.append(q)
rayo = [letra(c, .8, mat("#ff4a5a", .4, 0, .5), C_, (0, 0, -60)) for c in ("¡NO!", "¡EH!", "¡GRR!", "¡BUU!", "¡NO!", "¡AAH!")]; bmC = vac((0, 0, -60), C_); bola(.42, (0, 0, 0), mat("#ffe27a", .2, 0, 3), bmC); cil(.2, .3, (0, 0, -.46), mat("#8a8f9e", .3, .7), bmC); lC = luz("SPOT", (-1, -5, 9), 0, "#fff0c0", .3, C_, (-2.35, 3.4, 6.6), 26)
def actC(t):
    [q.pon(t) for q in qC]
    for i, (o, (x, z)) in enumerate(zip(rayo, vC)): u = (t * 1.3 + i * .37) % 1; o.location = (x + .2, 2.2, z + 3.0 + .7 * u) if t < IDE - .05 else (0, 0, -60); o.scale = (max(.01, math.sin(u * math.pi)) * (1.25 if t > MUC else 1),) * 3
    b = back((t - IDE) / .25); bmC.location = (-2.35, 2.6, 8.35) if b > 0 else (0, 0, -60); bmC.scale = (max(.01, b),) * 3; lC.data.energy = 2600 * (t > IDE)
DECORADOS["C"] = (C_, actC, ("#a0a0f0", .3)); luz("AREA", (-6, -9, 12), 900, "#ffd0c0", 6, C_, (0, 3, 6)); luz("AREA", (7, -7, 6), 420, "#a08aff", 5, C_, (0, 3, 5))

# ================= D. La cocina: con azúcar =================
D_ = hab(600, "#ffd0a0", "suelo_claro", 13, 9, 17, "#ffffff", luces=dict(e=(620, 440, 320), c=("#fff4e0", "#ffc8d8", "#fff0c0"))); caja((13, .2, 4.2), (0, 4.4, 4.0), matimg("x_azul", .3, .05, False, (4, 1.3)), D_, 0); caja((13, 1.4, 1.7), (0, 3.7, .85), mat("#e86a7a", .5), D_, .06); caja((13, 1.5, .16), (0, 3.7, 1.78), mat("#ffffff", .3), D_, .04); hrn = vac((3.2, 3.0, 0), D_); caja((2.2, .1, 1.3), (0, 0, .85), mat("#2b2d3a", .3), hrn, .06); caja((1.7, .06, .8), (0, -.06, .85), mat("#ffb050", .3, 0, 2.0), hrn, .04); [caja((2.8, 1.0, 1.9), (x, 3.9, 7.4), mat("#ffffff", .5), D_, .08) for x in (-3.4, 3.4)]; mesa(D_, (0, -.2, 0), 4.6, 1.3, 1.5, "#ffffff"); bol = cil(.5, .5, (-1.5, -.2, 1.8), mat("#8fd0f4", .3), D_, r2=.72, v=24); dR = Pj("rep", D_, (0, 1.2, .1), 0, 1.0); dR.voz = "H"; delantal(dR); gorro(dR); mng = vac((0, -.32, .02), dR.mano["d"], (150, 0, 0)); cil(.05, .9, (0, 0, .45), mat("#ffffff", .6), mng, r2=.32); [magdalena(D_, "#fff0e0", .8, (.4 + .72 * k, -.3, 1.52)) for k in range(3)]; cre = [magdalena(D_, RVA[k], .8, (.4 + .72 * k, -.3, -60)) for k in range(3)]; azc = lluvia(D_, lambda k: caja((.06, .03, .03), (0, 0, 0), mat(COLC[k % 7], .5), D_, 0, seg=1), 60, (-2.5, 2.5), (-1.2, .8), (1.6, 7), 3.2, 8)
dR.poses = [(-9, "sent_explica" if False else "explica", 0), (AZU, "saluda", .15)]; dR.emos = [(-9, "pillo", 0), (AZU, "feliz", .12)]
def actD(t): dR.pon(t); [setattr(o.location, "z", 1.525 if t > AZU + .1 * k else -60) for k, o in enumerate(cre)]; [setattr(o, "scale", (max(.01, .84 * back((t - AZU - .1 * k) / .2)),) * 3) for k, o in enumerate(cre)]; azc(t if t > AZU else 0) if t > AZU else None
DECORADOS["D"] = (D_, actD, ("#fff0e8", .42))

# ================= E. La cinta de la pastelería =================
E_ = vac((800, 0, 0)); cuarto(E_, 16, 11, 17, mat("#f3ead8", .4), mat("#c0a0e8", .8), zoc="#ffffff"); tres(E_, e=(640, 440, 340), c=("#fff4e0", "#c8c0ff", "#ffd0e0")); caja((16, 1.8, .3), (0, 1.0, 1.7), mat("#4a4e60", .4), E_, .1); [cil(.16, 1.9, (-7.6 + .5 * k, 1.0, 1.66), mat("#8a8f9e", .3, .6), E_, (90, 0, 0), v=12) for k in range(31)]; [caja((.3, 1.4, 1.6), (x, 1.0, .8), mat("#3a3f55", .4), E_, .05) for x in (-5, 0, 5)]; bqu = []
for x, c in zip((-2.6, 0, 2.6), RVA): v = vac((x, 1.0, 5.2), E_); caja((1.6, 1.6, 1.5), (0, 0, .9), mat(c, .35), v, .2); cil(.3, .7, (0, 0, -.1), mat("#e6eaf4", .2, .7), v, r2=.62); bqu.append(v)
caja((8, .7, .7), (0, 1.0, 7.3), mat("#8a8f9e", .3, .6), E_, .1); mE_ = [(magdalena(E_, "#fff0e0", .82), [magdalena(E_, c, .84) for c in RVA]) for _ in range(9)]; tar = vac((-1.9, -1.5, 0), E_); vid = bpy.data.materials.get("vidrio_t") or bpy.data.materials.new("vidrio_t"); vid.use_nodes = True; bs = next(n for n in vid.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs; bs["Alpha"].default_value = .2; bs["Roughness"].default_value = .05; o_ = cil(.85, 1.9, (0, 0, .95), mat("#ffffff", .1), tar, v=30); o_.data.materials.clear(); o_.data.materials.append(vid); cil(.88, .16, (0, 0, .08), mat("#ffffff", .3), tar, v=30); monE = [moneda(tar) for _ in range(34)]; s1k = letrero(E_, "x_1000", 3.2, 1.17, "#ffffff"); pas = Pj("rep", E_, (1.5, -1.0, 0), -10, .88); delantal(pas); gorro(pas)
pas.poses = [(-9, "manos_arriba", 0), (Z[5] + 1.0, "senala", .2), (EST, "triunfo", .15)]; pas.emos = [(-9, "feliz", 0)]; pas.salta = [(EST + .05, .5, .4)]
def actE(t):
    pas.pon(t); k = t - Z[5]
    for i, (b, cs) in enumerate(mE_):
        x = -8 + ((t * 2.6 + i * 1.78) % 16); c = i % 3; bx = (-2.6, 0, 2.6)[c]; hecho = x > bx; b.location = (x, .7, 1.86) if not hecho else (0, 0, -60)
        for j, q in enumerate(cs): q.location = (x, .7, 1.86) if hecho and j == c else (0, 0, -60); q.scale = (.84 * (1 + .25 * math.exp(-max(0, x - bx) * 4) * math.sin((x - bx) * 9)),) * 3
    for i, v in enumerate(bqu): d_ = min([abs((-8 + ((t * 2.6 + j * 1.78) % 16)) - (-2.6, 0, 2.6)[i]) for j in range(9) if j % 3 == i]); v.location.z = 5.0 - 1.3 * math.exp(-(d_ / .35) ** 2)
    for i, o in enumerate(monE): u = (k - .06 * i) / .35; o.location = (.45 * math.sin(i * 2.4) * .9, .45 * math.cos(i * 2.4) * .9, max(.2 + .045 * i, 6 - 6 * u)) if u > 0 else (0, 0, -60); o.rotation_euler = (R(12 * math.sin(i)), R(12 * math.cos(i * 3)), 0)
    pop(s1k, t, Z[5] + .3, EST, (-.9, -.8, 6.9) if False else (0, -.6, 7.0), .85, -4, True)
DECORADOS["E"] = (E_, actE, ("#f0e8ff", .4))

# ================= F. Tres gigantes que saben igual =================
F_ = vac((1000, 0, 0)); fon(F_, None, "#ffb0c8", .8, y=28, w=220, h=160); caja((60, 40, .4), (0, 12, -.2), mat("#ffc4d8", .6), F_, 0); gig = [magdalena(F_, c, 2.3, (x, 1.8, 0)) for x, c in zip((-2.25, 0, 2.25), RVA)]; mds = [bola(.62, (x + .1, .55, 2.05), mat("#ffc4d8", .6), F_) for x in ()]; fJ = Pj("jug", F_, (-2.6, -1.0, 0), 0, .84); sig = letrero(F_, "x_igual", 4.2, 1.26, "#ffffff"); mig = [bola(.09, (0, 0, -60), mat(RVA[k % 3], .6), F_) for k in range(18)]; tF = [Z[6] + .1 + (SAB - Z[6]) * k / 3 for k in range(3)]; chsp = [caja((.16, .05, .05), (rn.uniform(-6, 6), rn.uniform(5, 9), rn.uniform(1, 10)), mat(COLC[k % 7], .5, 0, .3), F_, 0, (0, rn.uniform(0, 180), 0), seg=1) for k in range(70)]
fJ.sitio = [(-9, (-1.95, -.7, 0), 0), (tF[1] - .15, (0, -.7, 0), .2), (tF[2] - .15, (1.95, -.7, 0), .2), (SAB - .1, (0, -1.1, 0), .22)]; fJ.poses = [(-9, "come", 0) if False else (-9, "abraza", 0)] + [x for q in tF for x in ((q, "agarra", .08), (q + .3, "abraza", .15))] + [(SAB, "explica", .12)]; fJ.emos = [(-9, "feliz", 0), (tF[0] + .3, "serio", .1), (SAB, "sueno", .15)]; fJ.salta = [(q - .15, .5, .25) for q in tF[1:]]; fJ.giros = [(-9, 170, 0), (tF[0] + .3, 20, .1), (tF[1] - .1, 170, .1), (tF[1] + .3, 0, .1), (tF[2] - .1, 170, .1), (tF[2] + .3, -20, .1), (SAB - .1, 0, .1)]
def actF(t):
    fJ.pon(t); pop(sig, t, SAB, 1e9, (0, 0, 6.2), .95, -4, True)
    for i, (o, q) in enumerate(zip(gig, tF)): k = t - q; o.scale = tuple(2.3 * (1 + s_ * .12 * math.exp(-max(0, k) * 6) * math.sin(k * 24) * (k > 0)) for s_ in (1, 1, -1)); o.rotation_euler = (0, 0, t * .4)
    for i, o in enumerate(mig): L = [q for q in tF if q <= t]; q = L[-1] if L else 99; u = (t - q) / .5; c = tF.index(q) if L else 0; o.location = ((-1.95, 0, 1.95)[c] + 1.4 * math.sin(i * 2.4) * u, -.4 - u * .8, 2.2 + 1.8 * u - 3.6 * u * u + .5 * math.cos(i)) if 0 < u < 1 and i % 3 == c else (0, 0, -60)
DECORADOS["F"] = (F_, actF, ("#ffe0ec", .44)); luz("AREA", (-6, -8, 9), 1100, "#fff4e0", 5, F_, (0, 0, 2)); luz("AREA", (7, -6, 6), 500, "#c0c0ff", 5, F_, (0, 0, 2)); luz("AREA", (0, 9, 10), 700, "#ffffff", 5, F_, (0, 0, 2))

# ================= G. El albergue =================
G_ = vac((1200, 0, 0)); cuarto(G_, 14, 10, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#b87a4a", .85), zoc="#5a3420"); tres(G_, e=(540, 340, 260), c=("#ffdcb0", "#c0b0ff", "#ffc890")); lit = []
for x in (-3.9, 3.9):
    for z in (.9, 4.0): caja((2.6, 2.2, .3), (x, 3.6, z), mat("#8a5a34", .6), G_, .05); caja((2.4, 2.0, .4), (x, 3.6, z + .3), tela(("#e8604a", "#4fc3ff", "#7de07a", "#ffd23f")[int(x > 0) * 2 + int(z > 2)], .9, 8), G_, .15); caja((.8, 1.4, .3), (x * 1.12, 3.6, z + .6), mat("#ffffff", .8), G_, .12)
    [cil(.12, 6.6, (x + a, 2.6, 3.3), mat("#6a4224", .6), G_) for a in (-1.2, 1.2)]
glG = [bola(.11, (-4 + .8 * k, 4.7, 7.7 - .5 * math.sin(k / 10 * math.pi)), mat(("#ffd23f", "#ff7ab0", "#7fe0ff", "#9fe870")[k % 4], .3, 0, 5), G_) for k in range(11)]; sal = letrero(G_, "x_alb", 3.2, .92, "#ffffff"); gD = Pj("des", G_, (-1.5, -.2, 0), 50, .96); jv = [Pj(n, G_, (x, y, 0), g, .82) for n, x, y, g in (("fan1", 1.1, -.2, -50), ("rep", 2.4, .7, -40), ("fan3", .4, 1.6, -20), ("jug", 1.7, 2.2, -30))]; cj = vac((0, -.95, .3), gD.tr); caja((1.7, 1.1, .5), (0, 0, 0), mat("#ffe0ec", .6), cj, .05); mgG = [magdalena(cj, RVA[k % 3], .5, (-.55 + .55 * (k % 3), -.25 + .5 * (k // 3), .16)) for k in range(6)]; mjv = [magdalena(q.mano["d"], RVA[i % 3], .66, (0, -.16, -.5)) for i, q in enumerate(jv)]
for v in mjv: v.rotation_euler = (R(-62), 0, 0)
gD.poses = [(-9, "abraza", 0)]; gD.emos = [(-9, "feliz", 0)]
for i, q in enumerate(jv): q.poses = [(-9, "manos_arriba", 0), (REG + .15 * i, "ofrece", .15), (REG + .6 + .1 * i, "triunfo" if i % 2 else "ofrece", .2)]; q.emos = [(-9, "feliz", 0)]; q.salta = [(REG + .2 + .15 * i + .5 * k, .4, .38) for k in range(4)]
def actG(t): gD.pon(t); [q.pon(t) for q in jv]; pop(sal, t, Z[8] + .1, 1e9, (0, 3.0, 6.4), .9, 2, False); [setattr(o, "scale", (.66 if t > REG + .15 * i else .001,) * 3) for i, o in enumerate(mjv)]
DECORADOS["G"] = (G_, actG, ("#ffe0c0", .32))

# ================= H. Cine de verano: la pantalla que crece =================
H_ = vac((1400, 0, 0)); fon(H_, "x_verano", em=1.0, y=60, w=200, h=140, z=40); caja((70, 60, .4), (0, 20, -.2), matimg("x_cesped", .95, 0, False, (6, 5)), H_, 0); pnt = vac((0, 9, 5.2), H_); mrc = caja((1, .3, 4.6), (0, .2, 0), mat("#ffffff", .5), pnt, .03); pan = plano(1, 4.2, (0, 0, 0), matimg("x_peli", .5, 1.3), pnt); [cil(.2, 5, (x, 9.4, 1.6), mat("#3a3050", .6), H_) for x in (-2, 2)]; ban_ = [(caja((3.4, .7, .2), (x, y, .55), mat("#a5643a", .7), H_, .04), [caja((.2, .6, .5), (x + a, y, .26), mat("#7a4424", .7), H_, .02) for a in (-1.4, 1.4)]) for x, y in ((-2.1, 1.2), (2.1, 1.2), (-2.1, 3.6), (2.1, 3.6))]; esp_ = [Pj(n, H_, (x, y, -.35), 180, .84) for n, x, y in (("jug", -2.8, 1.2), ("rep", -1.4, 1.2), ("fan1", 1.4, 1.2), ("fan2", 2.8, 1.2), ("fan3", -2.8, 3.6), ("fan4", -1.4, 3.6), ("des", 1.5, 3.6), ("fan1", 2.8, 3.6))]; blH = [bola(.13, (-6 + 1.1 * k, 7, 8.8 - .9 * math.sin(k / 11 * math.pi)), mat("#ffe9b0", .3, 0, 6), H_) for k in range(12)]; luzP = luz("AREA", (0, 8.4, 5), 420, "#a8c0ff", 5, H_, (0, 0, 1)); sgr = letrero(H_, "x_gratis", 2.8, 1.15, "#ffffff"); sla = letrero(H_, "x_largo", 4.0, 1.2, "#161828"); lcg = [bola(.06, (0, 0, -60), mat("#e8ff90", .3, 0, 9), H_) for _ in range(24)]
for i, q in enumerate(esp_): q.poses = [(-9, "sentado", 0), (LAR + .06 * i, "sent_arriba", .15)]; q.emos = [(-9, "feliz", 0)]
def actH(t):
    [q.pon(t) for q in esp_]; w = 4.6 + 7.2 * back((t - LAR) / .5) if t > LAR else 4.6; pan.scale.x = w; mrc.scale.x = w + .4; pop(sgr, t, GRA, LAR - .05, (0, 6.5, 8.3), 1.0, -4, True); pop(sla, t, LAR, 1e9, (0, 5.5, 8.4), .95, 4, True); luzP.data.energy = 420 * (1 + .2 * math.sin(t * 8))
    for i, o in enumerate(lcg): o.location = (5 * math.sin(i * 2.4 + t * .4), 1 + 5 * math.cos(i * 1.7), 1 + 1.6 * abs(math.sin(t * .7 + i)))
DECORADOS["H"] = (H_, actH, ("#a8a0f0", .3)); luz("AREA", (-6, -7, 8), 460, "#ffd0b0", 5, H_, (0, 2, 1)); luz("AREA", (7, -5, 6), 300, "#a08aff", 5, H_, (0, 2, 1))

# ================= K. Cierre: el pícnic =================
K_ = vac((1600, 0, 0)); fon(K_, "x_dia", em=1.0, y=50, w=180, h=120, z=36); caja((60, 44, .4), (0, 14, -.2), matimg("x_cesped", .95, 0, False, (6, 5)), K_, 0); caja((6.6, 4.4, .05), (0, .2, .03), matimg("x_mantel", .8), K_, .01); [arbol(K_, *q) for q in ((-5.6, 8, 1.9), (6, 9, 2.0), (-1.6, 13, 1.6), (3.2, 14, 1.8))]; jK = juego(K_, 3.0); cK = confeti(K_, n=80); k1 = Pj("rep", K_, (-1.8, .1, 0), 14, .9); delantal(k1); gorro(k1); k2 = Pj("jug", K_, (1.8, .1, 0), -14, .9); gK = [magdalena(K_, RVA[k % 3], .8, (x, y, .05), cara=True) for k, (x, y) in enumerate(((-1.0, -1.3), (0, -1.45), (1.0, -1.3)))]; mK = magdalena(k2.mano["d"], RVA[1], .7, (0, -.16, -.5)); mK.rotation_euler = (R(-62), 0, 0)
k1.poses = [(-9, "saluda", 0), (FUN, "triunfo", .15), (REC, "explica", .2)]; k1.emos = [(-9, "feliz", 0)]; k2.poses = [(-9, "ofrece", 0), (FUN, "come", .15), (REC, "ofrece", .2)]; k2.emos = [(-9, "feliz", 0)]; k1.salta = [(FUN + .05, .5, .4)]
def actK(t): k1.pon(t); k2.pon(t); jK(t, Z[10] + .15, 1e9, (0, .7, .3), .98); cK(t, FUN); [setattr(o.location, "z", .05 + .3 * abs(math.sin(t * 6 + i))) for i, o in enumerate(gK)]
DECORADOS["K"] = (K_, actK, ("#e8f4ff", .44)); luz("AREA", (-7, -8, 10), 1250, "#fff0d2", 6, K_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#bcd4ff", 5, K_, (0, 1, 2)); luz("AREA", (0, 11, 12), 900, "#fff4e0", 6, K_, (0, 1, 2))

PLANOS = [
 (0, CUA - .1, "A", cam((1.2, -7.8, 3.6), (.5, -7.2, 3.6), (0, 2, 3.0), (0, 1.6, 3.0), 27, 28, 5)),
 (CUA - .1, CUA + .95, "A", cam((-1.0, -8.0, 3.4), (-.6, -7.6, 3.5), (0, 1, 3.4), (0, 1, 3.5), 28, 29, 4)),
 (CUA + .95, Z[1], "A", cam((1.6, -5.2, 1.7), (1.0, -4.5, 1.9), (0, .4, 3.0), (0, .4, 3.1), 27, 28, 3.4)),
 (Z[1], kw(1, "tomando", -.2), "B", cam((1.0, -9.4, 4.6), (.6, -9.0, 4.4), (0, 1, 3.0), (0, 1, 3.2), 27, 28, 6)),
 (kw(1, "tomando", -.2), COL3 - .05, "B", cam((-3.4, -5.4, 2.0), (-2.8, -4.6, 2.2), (0, -.8, 2.7), (.2, 0, 2.8), 26, 27, 4)),
 (COL3 - .05, Z[2], "B", cam((0, -6.8, 2.2), (0, -7.4, 2.4), (0, 3, 4.4), (0, 3, 4.6), 26, 26, 5)),
 (Z[2], Z[3], "B", cam((.6, -5.8, 3.1), (.2, -5.0, 3.1), (0, 0, 3.6), (0, 0, 3.6), 29, 31, 3)),
 (Z[3], IDE - .05, "C", cam((1.6, -12.0, 7.4), (.6, -11.0, 6.8), (0, 3, 6.2), (0, 3, 6.2), 28, 29, 7)),
 (IDE - .05, Z[4], "C", cam((-1.4, -5.6, 7.0), (-1.7, -4.6, 7.0), (-2.2, 3, 7.0), (-2.25, 3, 7.0), 28, 30, 4)),
 (Z[4], Z[5], "D", cam((.6, -5.6, 3.5), (.2, -4.8, 3.5), (0, .6, 3.4), (0, .6, 3.5), 29, 31, 3)),
 (Z[5], ROJ - .1, "E", cam((-1.4, -8.4, 3.6), (-.8, -7.8, 3.5), (-.3, 0, 3.6), (-.3, 0, 3.6), 28, 29, 4)),
 (ROJ - .1, Z[6], "E", cam((1.6, -7.6, 3.4), (.4, -7.0, 3.3), (0, .8, 3.8), (0, .8, 3.8), 28, 29, 4)),
 (Z[6], SAB - .1, "F", cam((0, -9.0, 3.4), (0, -8.4, 3.4), (0, .6, 3.0), (0, .6, 3.0), 27, 28, 5)),
 (SAB - .1, Z[7], "F", cam((.6, -7.4, 2.8), (.2, -6.8, 2.8), (0, 0, 3.6), (0, 0, 3.6), 28, 29, 4)),
 (Z[7], Z[8], "A", cam((.5, -5.6, 3.2), (.2, -4.6, 3.3), (0, .4, 3.2), (0, .4, 3.3), 30, 33, 2.8)),
 (Z[8], REG, "G", cam((-1.2, -8.6, 4.0), (-.6, -8.0, 3.9), (0, 1, 3.7), (0, 1, 3.7), 28, 29, 5)),
 (REG, Z[9], "G", cam((1.0, -6.8, 3.0), (.6, -6.2, 3.0), (.4, .4, 3.0), (.5, .4, 3.0), 28, 30, 4)),
 (Z[9], LAR - .05, "H", cam((1.0, -7.4, 3.6), (.5, -6.8, 3.6), (0, 6, 4.8), (0, 6, 4.8), 28, 29, 6)),
 (LAR - .05, Z[10], "H", cam((-.6, -8.2, 3.4), (0, -9.4, 3.6), (0, 6, 5.0), (0, 6, 5.0), 26, 25, 6)),
 (Z[10], REC - .1, "K", cam((.5, -7.4, 3.0), (.2, -7.0, 2.95), (0, 0, 2.95), (0, 0, 2.95), 30, 31, 4)),
 (REC - .1, FIN + 9, "K", cam((-.4, -7.3, 2.8), (0, -6.9, 2.8), (0, 0, 2.9), (0, 0, 2.9), 30, 31, 4)),
]
