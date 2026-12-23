# El examen que ya estaba hecho. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["sofia"] = dict(ropa="#3fa7ff", ropa2="#2b83d4", pant="#34406e", pelo="#3a1f14", piel="#f2c79b", zap="#ff7ab0", corte="coleta", goma="#ff7ab0", pest=1)
TIPO["profe"] = dict(ropa="#6b5a4a", ropa2="#57483a", pant="#2f2a2a", pelo="#4a3a30", piel="#e6b894", zap="#5a2a18", corbata="#8f2f3a", corte="corto", ancho=1.15)
TIPO["alto"] = dict(ropa="#15131f", ropa2="#100e18", pant="#0f0d16", pelo="#08070c", piel="#14121c", zap="#6b2f1a", corbata="#8f1f2f", corte="corto", ancho=1.1, sin_rubor=1)
Z = [CORTE(i) for i in range(len(FR))]; YA = kw(0, "ya", -.12); ULT = kw(2, "última", -.2); DIE = kw(2, "diez", -.12); VAC = kw(4, "vacías", -.3); PARA = kw(6, "paran", 0); DEL = kw(6, "delante", -.1)
def pupitre(g, pos, papel=None):
    v = vac(pos, g); caja((2.3, 1.5, .14), (0, 0, 1.72), matimg("mesa", .3), v, .05); caja((2.1, 1.3, .34), (0, .02, 1.5), mat("#7fb0a8", .5), v, .05); [cil(.06, 1.4, (x, y, .7), mat("#c9ced9", .25, .8), v, bev=0) for x in (-1.0, 1.0) for y in (-.6, .6)]; return v
def silla_e(g, pos, c="#2f9c8a"):
    v = vac(pos, g); caja((1.3, 1.15, .16), (0, 0, 1.0), mat(c, .4), v, .07); caja((1.3, .14, .95), (0, .58, 1.98), mat(c, .4), v, .06); [cil(.05, 1.0, (x, y, .5), mat("#c9ced9", .25, .8), v, bev=0) for x in (-.55, .55) for y in (-.45, .5)]; [cil(.05, 1.4, (x, .6, 1.4), mat("#c9ced9", .25, .8), v, bev=0) for x in (-.5, .5)]; return v
def boli(g, pos, giro=0, c="#2f6bff"): v = vac(pos, g, (0, 90, giro)); cil(.05, .8, (0, 0, 0), mat(c, .3), v, bev=.01); cil(.05, .16, (0, 0, .47), mat("#ffffff", .3), v, r2=.01, bev=0); return v

# ================= A. La clase, vista desde la pizarra =================
A_ = hab(0, "#e6d9b8", "suelo_claro", 14, 15, 17, "#7fb0a8", luces=dict(e=(0, 0, 0))); LZ = [luz("AREA", (-5.4, -5.8, 7.6), 640, "#ffe6c0", 4, A_, (0, 0, 2.4)), luz("AREA", (5.8, -4.6, 6.2), 400, "#b9d0ff", 4, A_, (0, 0, 2.4)), luz("AREA", (0, 5.6, 9), 620, "#fff0d2", 5, A_, (0, 2, 1.6))]
cuadro(A_, (-2.6, 7.36, 6.1), "x_mapa", 3.4, 2.3, "#8a5534"); ventana(A_, 3.4, 7.44, 6.0, 3.0, 3.2, "dia", 1.0); caja((5, .7, .16), (-2.8, 7.1, 3.6), mat("#c98f5a", .5), A_, .04); libros(A_, (-4.8, 7.1, 3.68), 18); [lampara_techo(A_, (x, 3, 9.6), 0) for x in (-3, 3)]
pupitre(A_, (0, -1.25, 0)); silla_e(A_, (0, .25, 0), "#e8604a"); pz = [(-3.0, 1.9), (3.0, 1.9), (-1.75, 4.9), (1.75, 4.9), (-4.9, 4.9), (4.9, 4.9)]; bols = []
for x, y in pz: pupitre(A_, (x, y - 1.35, 0)); silla_e(A_, (x, y + .15, 0)); plano(.8, 1.1, (x, y - 1.35, 1.80), mat("#fbf8ee", .7), A_, (0, 0, 180)); bols.append(boli(A_, (x + .62, y - 1.4, 1.84), 70))
al = [Pj(k, A_, (x, y, -.02), 0, .96) for k, (x, y) in zip(("fan1", "fan2", "fan3", "fan4", "fan2", "fan1"), pz)]; [(setattr(q, "poses", [(-9, "escribe", 0)]), setattr(q, "emos", [(-9, "serio", 0)]), setattr(q, "mira", [(-9, (0, -.9), 0)])) for q in al]
aS = Pj("sofia", A_, (0, .1, .0), 0); aS.voz = "L"; aP = Pj("profe", A_, (1.95, -.9, 0), 62, 1.04); hj = vac((0, -1.3, 1.815), A_); plano(1.0, 1.37, (0, 0, 0), matimg("x_ex", .6), hj, (0, 0, 180)); hj3 = vac((0, -1.3, -60), A_); plano(1.0, 1.37, (0, 0, 0), matimg("x_ex10a", .6), hj3, (0, 0, 180)); hj2 = vac((0, -1.3, -60), A_); plano(1.0, 1.37, (0, 0, 0), matimg("x_ex10", .6), hj2, (0, 0, 180)); bS = boli(A_, (.86, -1.2, 1.86), 60, "#ff7ab0"); goma = caja((.34, .2, .12), (-.85, -1.05, 1.86), mat("#ffffff", .6), A_, .04, (0, 0, 24))
ent = vac((0, 0, -60), A_); caja((.92, .02, 1.24), (0, 0, 0), mat("#fdfbf4", .6), ent, .005); plano(.9, 1.22, (0, .013, 0), matimg("x_ex10", .6), ent, (90, 0, 180)); man_ = vac((0, 0, -60), A_, (0, 0, 0)); cil(.26, 3.4, (.75, 0, 1.75), tela("#15131f", .8, 14), man_, (0, 24, 0)); caja((.5, .3, .5), (0, 0, .16), mat("#14121c", .5), man_, .12); [cil(.075, .8, (-.2 + .13 * k, -.02, -.3), mat("#14121c", .5), man_, (0, 6 * (1.5 - k), 0), r2=.09) for k in range(4)]; cil(.08, .55, (.32, -.12, .0), mat("#14121c", .5), man_, (0, -34, 0), r2=.07)
som = Pj("alto", A_, (0, -60, 0), 180, 1.5); abA = letrasAB(A_, 2.1); sh = luz("SPOT", (0, -7.5, 4.2), 0, "#ffffff", .4, A_, (0, 0, 2.6), 60)
aS.poses = [(-9, "sentado", 0), (YA - .7, "sent_explica", .3), (Z[1], "sent_explica", 0), (Z[4], "sentado", 0), (TA, "sent_mando", 0), (TA + .25, "sent_ofrece", .3), (TQ, "sentado", 0)]; aS.emos = [(-9, "feliz", 0), (YA - .7, "nervio", .2), (Z[1], "nervio", 0), (Z[4], "susto", 0), (DEL, "nervio", 0), (TA, "dormido", 0), (TQ, "nervio", 0)]; aS.mira = [(-9, (.6, .1), 0), (YA - .8, (0, -.7), .25), (Z[1], (0, -.2), 0), (Z[1] + 1.0, (.7, 0), .25), (Z[4], (0, -.6), 0), (Z[4] + .25, (.95, -.1), .22), (Z[4] + 1.0, (-.95, -.1), .22), (DEL, (0, -.8), 0), (TA, (0, -.4), 0), (TQ, (0, -.5), 0)]; aS.tiembla = [(DEL, TA, 1.6), (TA, TB, 1.1)]
duda(aS); aS.poses = [p if p[0] < TQ or p[1] not in ("explica", "ofrece", "manos_arriba") else (p[0], {"explica": "sent_explica", "ofrece": "sent_ofrece", "manos_arriba": "sent_arriba"}[p[1]], p[2]) for p in aS.poses]
aP.poses = [(-9, "ofrece", 0), (1.0, "pie", .35)]; aP.emos = [(-9, "serio", 0)]; aP.mira = [(-9, (-.2, -.5), 0)]
def actA(t):
    aS.pon(t); aP.pon(t); prof = t < YA; ojo = YA <= t < Z[1] or Z[2] <= t < Z[3]; va = t >= VAC; aP.raiz.location.z = 0 if prof else -80; aS.raiz.location.z += -80 if ojo else 0
    for q in al: q.pon(0); q.raiz.location.z += -80 if va else 0
    u = out((t - .25) / .55); hj.location = (1.0 * (1 - u), -1.3 + .1 * (1 - u), 1.815 + .8 * (1 - u) ** 2) if t < DIE else (0, 0, -60); hj3.location = (0, -1.3, 1.816) if DIE <= t < ULT else (0, 0, -60); hj2.location = (0, -1.3, 1.816) if t >= ULT and not TA <= t < TB else (0, 0, -60); hj.rotation_euler = (0, 0, R(24 * (1 - u)))
    for i, b in enumerate(bols): b.rotation_euler = (0, R(90), R(70 + (160 * cl((t - VAC) / 1.4) * (i % 2) if va else 0)))
    fr = Z[3] <= t < Z[4]; pa = 1 if t < Z[3] else .74 if not va else .5; par = .55 if VAC < t < VAC + .12 or VAC + .2 < t < VAC + .27 else 1
    for l, e, c in zip(LZ, (640, 400, 620), (("#ffe6c0", "#b9d0ff", "#fff0d2"), ("#bcd0f4", "#8fa0e8", "#a8c0f0"))[t >= Z[3]]): l.data.energy = e * pa * par * (.55 if l is LZ[2] and va else 1); l.data.color = lin(c)[:3]
    if TA <= t < TB: k = t - TA; ent.location = (.84 - .02 * math.sin(t * 31), -1.75, 2.85 + .05 * math.sin(t * 5)); ent.rotation_euler = (R(-8), R(3 * math.sin(t * 28)), 0); man_.location = (.95 + .8 * (1 - out(k / 1.1)), -1.85, 3.86 + 2.2 * (1 - out(k / 1.1)))
    else: ent.location = man_.location = (0, 0, -60)
    if Z[6] <= t < TA: w = cl((PARA + .1 - t) / (PARA + .1 - Z[6])); som.sitio = [(-9, (0, 0, 0), 0)]; som.pon(t); som.raiz.location = (0, -3.0 - 4.6 * w, 0) if t < DEL else (0, 0, -80); fa = (t - Z[6]) * 2.1 * math.pi; amp = 26 * (1 if w > .02 else 0); som.pi["i"][0].rotation_euler[0] = R(-amp * math.sin(fa)); som.pi["d"][0].rotation_euler[0] = R(amp * math.sin(fa)); som.pi["i"][1].rotation_euler[0] = R(amp * max(0, -math.sin(fa + 1.2))); som.pi["d"][1].rotation_euler[0] = R(amp * max(0, math.sin(fa + 1.2)))
    else: som.raiz.location = (0, 0, -80)
    abA(t, TQ, TQ + .16, 1e9, (-2.0, 2.0, 5.3), (2.0, 2.0, 5.3), TQ + .8)
DECORADOS["A"] = (A_, actA, ("#cfd8f0", .3))

# ================= F. La pizarra =================
F_ = hab(400, "#c9bfa4", "suelo_claro", 14, 12, 19, "#7fb0a8", luces=dict(e=(330, 260, 150), c=("#c0d4ff", "#8f9ff0", "#a8b8ff"))); caja((8.4, .2, 4.4), (0, 5.86, 4.4), mat("#8a5534", .5), F_, .08); plano(8.0, 4.05, (0, 5.74, 4.4), matimg("x_piz", .7), F_); caja((8.0, .4, .14), (0, 5.6, 2.2), mat("#a5744a", .5), F_, .04); [caja((.4, .1, .1), (x, 5.5, 2.33), mat("#ffffff", .8), F_, .03) for x in (-2, -1.2, 1.7)]
re = vac((0, 5.7, 8.4), F_); cil(1.3, .3, (0, .1, 0), mat("#2b2d3a", .35), re, (90, 0, 0), v=48); plano(2.3, 2.3, (0, -.07, 0), matimg("x_reloj", .4, .12, True), re); cil(1.17, .02, (0, -.055, 0), mat("#fcfaf2", .5), re, (90, 0, 0), v=48, bev=0); ag = [vac((0, y, 0), re) for y in (-.11, -.14, -.17)]; caja((.13, .04, .62), (0, 0, .25), mat("#22242e", .4), ag[0], .02); caja((.09, .04, .92), (0, 0, .38), mat("#22242e", .4), ag[1], .02); caja((.035, .03, 1.05), (0, 0, .36), mat("#e2304a", .4), ag[2], .01); cil(.09, .1, (0, -.17, 0), mat("#e2304a", .4), re, (90, 0, 0))
fP = Pj("profe", F_, (0, 3.6, 0), 180, 1.1); fP.poses = [(-9, "pie", 0)]; pupitre(F_, (0, -3.4, 0)); hf = plano(1.0, 1.37, (0, -3.4, 1.82), matimg("x_ex10", .6), F_, (0, 0, 180)); fA = Pj("alto", F_, (0, -1.5, 0), 0, 1.62); fA.poses = [(-9, "pie", 0)]; fA.emos = [(-9, "fijo", 0)]; fA.parpadea = False; fA.mira = [(-9, (0, -.9), 0)]; con_ = luz("AREA", (0, 3.5, 9.5), 0, "#8fb0ff", 4, F_, (0, -1.5, 4)); lF = [o for o in F_.children if o.type == "LIGHT" and o is not con_]; eF = [o.data.energy for o in lF]
def actF(t):
    a = t < TB; fP.pon(t); fP.raiz.location.z = 0 if a else -80; fA.pon(t); fA.raiz.location.z = -80 if a else 0; con_.data.energy = 0 if a else 1300; s = math.floor(t * 1.0 + .2); k = back(((t + .2) % 1) / .16); ag[2].rotation_euler = (0, R((s - 1 + k) * 6 - 60), 0); ag[1].rotation_euler = (0, R(348), 0); ag[0].rotation_euler = (0, R(328), 0); [setattr(o.data, "energy", e * (1 if a else .16)) for o, e in zip(lF, eF)]
DECORADOS["F"] = (F_, actF, ("#8f9ce0", .24))

SI = lambda u: su(cl(u * 1.25))
PLANOS = [
 (0, YA, "A", cam((.9, -6.4, 4.3), (.4, -5.4, 4.0), (.3, -.2, 2.9), (.1, -.3, 2.8), 32, 34, 3.4)),
 (YA, Z[1], "A", cam((.12, -.1, 4.5), (.02, -.55, 4.2), (0, -1.28, 1.8), (0, -1.24, 1.8), 34, 37, 5)),
 (Z[1], Z[2], "A", cam((-.7, -4.2, 3.5), (-.2, -3.4, 3.4), (0, .1, 3.1), (0, .1, 3.15), 33, 36, 2)),
 (Z[2], ULT, "A", cam((-.1, -.4, 4.5), (0, -.7, 4.2), (0, -1.3, 1.8), (0, -1.3, 1.8), 34, 36, 5)),
 (ULT, Z[3], "A", cam((.05, -.35, 3.7), (.0, -.3, 2.9), (0, -.95, 1.8), (-.02, -.86, 1.8), 34, 37, 4, SI)),
 (Z[3], Z[4], "A", cam((-1.5, -7.0, 6.2), (-.5, -6.2, 6.0), (0, 1.6, 2.6), (0, 1.6, 2.6), 29, 30, 8)),
 (Z[4], VAC, "A", cam((.4, -3.6, 3.5), (0, -2.9, 3.4), (0, .1, 3.15), (0, .1, 3.15), 34, 37, 2)),
 (VAC, Z[5], "A", cam((-.5, -6.2, 6.0), (0, -7.4, 6.4), (0, 1.6, 2.6), (0, 1.6, 2.6), 30, 29, 8)),
 (Z[5], Z[6], "F", cam((-.7, -5.0, 4.2), (-.2, -3.2, 4.6), (0, 5, 5.3), (0, 5, 5.9), 29, 30, 7)),
 (Z[6], DEL, "A", cam((-3.4, -6.6, .75), (-3.0, -6.3, .8), (-.1, -2.2, 1.5), (0, -2.2, 1.5), 31, 32, 6)),
 (DEL, TA, "A", cam((.2, -4.4, 4.1), (0, -3.5, 3.9), (0, -.1, 2.9), (0, 0, 2.95), 33, 36, 2)),
 (TA, TB, "A", cam((-.7, -6.0, 3.5), (-.3, -5.4, 3.5), (.1, -.8, 3.1), (.1, -.8, 3.2), 33, 34, 3.4)),
 (TB, TQ, "F", cam((0, -5.6, 3.0), (0, -5.3, 2.6), (0, -2.4, 1.6), (0, -1.5, 5.3), 25, 25, 6, SI)),
 (TQ, FIN + 9, "A", cam((.3, -6.7, 3.9), (0, -6.1, 3.7), (0, .4, 3.35), (0, .4, 3.35), 28, 29, 3.4)),
]
