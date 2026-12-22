# Kirby Air Riders. Se ejecuta dentro de _v2/motor.py. Pilotos y naves inventados: del juego real solo sale la carátula.
exec(open(os.path.join(P, "..", "_v2", "decorados.py"), encoding="utf8").read())
TIPO["dire"] = dict(ropa="#3f9d6a", ropa2="#2f7d53", pant="#2b3350", pelo="#b5532a", piel="#f4cfa8", zap="#e9e9ee", corte="revuelto", capucha=1); TIPO["crit"] = dict(ropa="#7a5a8c", ropa2="#5f4570", pant="#33303e", pelo="#6b4a32", piel="#eab98f", zap="#2a2430", corte="lado", gafas2=1, barba="#6b4a32"); TIPO["pil1"] = dict(ropa="#ff7a3c", ropa2="#d95f26", pant="#2b3350", pelo="#2b1c12", piel="#f2c79b", zap="#ffffff", corte="corto"); TIPO["pil2"] = dict(TIPO["pil1"], ropa="#23b5a6", piel="#a86a44"); TIPO["pil3"] = dict(TIPO["pil1"], ropa="#8a5cf6", piel="#f4cfa8")
CORTE = lambda i: TT[i] - .06; T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15 = (CORTE(i) for i in range(1, 16)); TR = pal(0, 6) - .12; VU = pal(0, 7) - .08
def nave(p, c, s=1.0):   # trineo volador inventado
    v = vac((0, 0, 0), p); v.scale = (s,) * 3; caja((1.5, 3.2, .4), (0, 0, 0), mat(c, .22, .2), v, .18); caja((1.0, 1.2, .3), (0, -1.8, .02), mat("#ffffff", .25), v, .14); caja((3.4, .9, .14), (0, .8, 0), mat("#ffffff", .25), v, .06); [caja((.14, 1.0, .8), (x, 1.0, .34), mat(c, .22, .2), v, .05) for x in (-1.6, 1.6)]; [cil(.3, .5, (x, 1.7, 0), mat("#2b2f45", .3, .6), v, (90, 0, 0)) for x in (-.45, .45)]; [cil(.24, 1.5, (x, 2.5, 0), mat("#7fe9ff", .3, 0, 5), v, (-90, 0, 0), r2=.02) for x in (-.45, .45)]; return v
def casco(q, c): caja((1.5, 1.34, .62), (0, .04, 1.3), mat(c, .25), q.cab, .24); caja((1.3, .16, .2), (0, -.66, 1.18), mat("#15161c", .1), q.cab, .07)
def nube(p, x, y, z, s): v = vac((x, y, z), p); [bola(1, (a, b, c), mat("#ffffff", .9), v, (r, r, r * .8)) for a, b, c, r in ((0, 0, 0, 1.1), (1.1, .1, -.15, .8), (-1.1, 0, -.1, .85), (.5, -.3, .5, .7), (-.5, .2, .5, .75))]; v.scale = (s,) * 3; return v

# ================= E. La revista: el tres =================
E = vac((0, 0, 0)); cuarto(E, 13, 10, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#8c4a5a", .8), zoc="#ffe6c4"); caja((4.8, 1.8, .2), (0, .6, 1.8), matimg("mesa", .3), E, .06); caja((4.4, .16, 1.6), (0, -.1, .95), mat("#6d3f28", .5), E, .05); hoj = vac((0, .3, 1.93), E); caja((1.6, 1.2, .05), (0, 0, 0), mat("#f6f0e2", .7), hoj, .01); lampara(E, (-1.9, 1.0, 1.9), e=70)
for k in range(5): plano(1.4, 1.92, (-4.4 + k * 2.2, 4.95, 5.6), matimg("k_revista", .6, .2), E, (90, 0, 0)); caja((1.54, .05, 2.06), (-4.4 + k * 2.2, 4.98, 5.6), mat("#2a2430", .4), E, .02)
[caja((.9, 1.2, .1), (1.75, .6, 1.95 + k * .1), mat(["#e85d4a", "#f2b43c", "#5b6ee1"][k % 3], .5), E, .02, (0, 0, (k * 29) % 14 - 7)) for k in range(8)]; eC = Pj("crit", E, (0, 2.0, 0), 0, 1.02); eC.voz = "J"; sel = vac((0, -.15, -.35), eC.mano["d"]); cil(.3, .28, (0, 0, -.2), mat("#d62230", .4), sel); cil(.12, .5, (0, 0, .12), mat("#8a5534", .5), sel); gt = vac((0, 0, 0), E); caja((3.4, .2, 2.4), (0, .12, 0), mat("#ffffff", .4), gt, .1); plano(3.2, 2.2, (0, 0, 0), matimg("k_tres", .4, .35), gt)
luz("AREA", (-5, -5, 7.4), 660, "#ffe0ba", 4, E, (0, 1, 2.4)); luz("AREA", (5.6, -4, 6.4), 400, "#a9b8ff", 3.4, E, (0, 1, 2.4)); luz("AREA", (0, 4.2, 9), 240, "#ff9ab0", 3, E, (0, 0, 2)); TR8 = pal(8, 1) - .1; SIG = pal(8, 4) - .1
eC.poses = [(-9, "explica", 0), (TR - .35, "golpe_arriba", .2), (TR, "golpe", .1), (T8, "golpe_arriba", 0), (TR8, "golpe", .1), (SIG, "ofrece", .25)]; eC.emos = [(-9, "serio", 0), (TR + .3, "sueno", .2), (T8, "sueno", 0)]; eC.mira = [(-9, (0, -.5), 0), (TR + .4, (0, .05), .2), (T8, (0, -.4), 0), (TR8 + .3, (0, .05), .2)]
def actE(t):
    eC.pon(t); ver(sel, t < TR + .3 or dentro(t, T8, SIG)); b = TR if t < T8 else TR8; k = t - b
    if k > 0: u = min(1, k / .16); gt.location = (.0, -1.5, 5.1); gt.scale = (2.6 - 1.6 * u,) * 3; gt.rotation_euler = (0, R(-7 + 3 * math.sin(k * 20) * math.exp(-5 * k)), 0)
    else: gt.location.z = -60
    if t >= SIG: gt.location.x = -9 * su((t - SIG) / .5)
DECORADOS["E"] = (E, actE, ("#ffd0c0", .3))

# ================= S. Carreras por el cielo =================
S_ = vac((200, 0, 0)); plano(170, 130, (0, 75, 20), mat("#6fc0ff", .9, 0, .8), S_); bola(5, (-14, 70, 26), mat("#fff3b8", .4, 0, 2), S_); nub = [(nube(S_, rn.choice([-1, 1]) * rn.uniform(5, 13) if k % 3 else rn.choice([-7, 7]), 0, rn.uniform(-5, 7) if k % 3 else rn.uniform(-1, 4), rn.uniform(.7, 1.6)), rn.uniform(0, 60)) for k in range(22)]; aros = [vac((0, 0, 0), S_) for _ in range(5)]
for k, v in enumerate(aros): [caja((.62, .5, .7), (math.cos(R(a)) * 5.2, 0, math.sin(R(a)) * 5.2), mat(["#ff5d8f", "#ffd23f", "#4dd08a", "#3fa7ff", "#a458ff"][k], .3, 0, 1.2), v, .16, (0, -a, 0)) for a in range(0, 360, 12)]
pi3 = [caja((5.6, 1.9, .3), (0, 0, -1.7), mat("#fff3da" if k % 2 else "#ff8a5c", .5), S_, .08) for k in range(26)]; nv = [(nave(S_, c, .95), Pj(tp, S_, (0, 0, 0), 0, .92), x, y, z, o) for c, tp, x, y, z, o in (("#e23b45", "pil1", 0, -1.2, 1.0, 0), ("#23b5a6", "pil2", -2.6, 1.6, 2.2, 2), ("#8a5cf6", "pil3", 2.5, 2.2, .5, 4))]; [casco(q, c) for (n, q, *_), c in zip(nv, ("#ffd23f", "#ffffff", "#ff7ab0"))]; [setattr(q, "poses", [(-9, "surf", 0)]) for _, q, *_ in nv]; POSE["surf"] = dict(bi=(20, 74, 14), bd=(20, 74, 14), tr=(10, 0, 0), pi=(24, 34), pd=(-8, 26)); [setattr(q, "emos", [(-9, "feliz", 0)]) for _, q, *_ in nv]
caj = vac((0, -4.6, 0), S_); caja((2.8, .4, 3.7), (0, 0, 2.6), mat("#c9202c", .25), caj, .1); plano(2.6, 3.5, (0, -.206, 2.6), matimg(P + "/caratula.jpg", .3, .12), caj); conf = [(caja((.16, .02, .24), (0, 0, 0), mat(rn.choice(["#ffd23f", "#ff5d8f", "#3fa7ff", "#4dd08a", "#a458ff"]), .5), S_, 0), rn.uniform(-5, 5), rn.uniform(-5, 2), rn.random(), rn.uniform(1.6, 3.2)) for _ in range(100)]; ann = [vac((0, 5.0, 6.8), S_) for _ in range(2)]; [(caja((2.3, .2, 2.3), (0, .12, 0), mat("#ffffff", .4), v, .1), plano(2.15, 2.15, (0, 0, 0), matimg(n, .4, .5), v)) for v, n in zip(ann, ("k_a0", "k_a6"))]
luz("AREA", (-8, -12, 12), 2300, "#fff0d2", 6, S_, (0, 0, 2)); luz("AREA", (9, -9, 6), 1100, "#a9d8ff", 6, S_, (0, 0, 2)); LT = T15 + .15
def actS(t):
    fin = t >= T15 - .01; vel = 26
    for v, o in nub: v.location.y = 62 - ((t * vel * .7 + o) % 70)
    for k, v in enumerate(aros): v.location = (0, 60 - ((t * vel + k * 15) % 75), 2.4); v.rotation_euler = (0, R(t * 60 + k * 40), 0); v.location.z = 2.4 if v.location.y > -6.5 else -60
    for k, o in enumerate(pi3): o.location.y = 42 - ((t * vel + k * 2.0) % 52); o.location.z = -1.7 + .5 * math.sin(o.location.y * .2 + t * 2)
    for n, q, x, y, z, o in nv:
        X = x * (1.25 if fin else 1) + .7 * math.sin(t * 1.7 + o); Z = z + .45 * math.sin(t * 2.6 + o); Y = y + (1.6 if not fin else 2) * math.sin(t * 1.1 + o); gi = 28 * math.cos(t * 1.7 + o); n.location = (X, Y, Z); n.rotation_euler = (R(4 * math.sin(t * 3 + o)), R(gi), R(-gi * .3)); q.sitio = [(-9, (X + math.sin(R(gi)) * .3, Y, Z + .22), 0)]; q.pon(t); q.raiz.rotation_euler = (0, R(gi), R(-gi * .3))
    if fin: nv[0][0].location.z = nv[0][1].raiz.location.z = -60
    a = dentro(t, T1, T2); [ver(v, s) for v, s in zip(ann, (a, dentro(t, T14, T15)))]; [setattr(v, "rotation_euler", (0, R(5 * math.sin(t * 3)), R(8 * math.sin(t * 2)))) for v in ann]; k = t - LT
    if k > 0: caj.location.z = -.2 + .1 * math.sin(k * 2.4); caj.scale = (max(.001, back(k / .5)),) * 3; caj.rotation_euler = (0, 0, R(360 * (1 - out(k / .9)) + 9 * math.sin(k * 1.7)))
    else: caj.location.z = -60
    for o, x, y, q, v in conf:
        kk = k - q * .5
        if kk > 0: o.location = (x + .5 * math.sin(t * 2 + q * 9), y, 9.5 - ((kk * v) % 11.5)); o.rotation_euler = (t * 5 * v, t * 3 + q * 6, q * 6)
        else: o.location.z = -60
DECORADOS["S"] = (S_, actS, ("#cfeaff", .5))

# ================= A. El archivo: al cajón =================
A = vac((400, 0, 0)); cuarto(A, 13, 10, 17, matimg("suelo_osc", .35, 0, False, (2, 2)), mat("#2c3a52", .8), zoc="#c79a3a")
for x in range(-3, 4):
    for z in range(6):
        if (x, z) != (0, 2): caja((1.6, .3, 1.16), (x * 1.72, 4.2, .75 + z * 1.24), mat("#8a5a36", .5), A, .06); caja((.6, .12, .14), (x * 1.72, 4.0, .75 + z * 1.24), mat("#d6a53a", .25, .9), A, .04); caja((.7, .04, .3), (x * 1.72, 4.04, 1.05 + z * 1.24), mat("#f6f0e2", .6), A, .01)
caj2 = vac((0, 4.2, 3.23), A); caja((1.6, .3, 1.16), (0, 0, 0), mat("#a56a42", .5), caj2, .06); caja((.6, .12, .14), (0, -.2, 0), mat("#d6a53a", .25, .9), caj2, .04); caja((1.4, 1.9, .1), (0, 1.0, -.5), mat("#6d4526", .6), caj2, .02); [caja((.1, 1.9, .9), (x, 1.0, -.1), mat("#6d4526", .6), caj2, .02) for x in (-.7, .7)]
def jueg(p, s=1): v = vac((0, 0, 0), p); v.scale = (s,) * 3; caja((1.0, .22, 1.34), (0, 0, 0), mat("#16171d", .3), v, .05); plano(.92, 1.24, (0, -.116, 0), matimg("k_juego", .35, .25), v); return v
jA = jueg(A, .95); aO = Pj("fan3", A, (-1.6, 1.2, 0), 150); let = [vac((0, 0, 0), A) for _ in range(2)]; [(caja((3.5, .16, 1.1), (0, .1, 0), mat("#ffffff", .4), v, .08), plano(3.35, .97, (0, 0, 0), matimg(n, .4, .4), v)) for v, n in zip(let, ("k_retraso", "k_cancel"))]; tela = [caja((.02, .02, 1.6), (.9 + .1 * k, 3.95, 4.0), mat("#dfe6f2", .8), A, 0, (0, -20 + 13 * k, 0)) for k in range(5)]; pol = [(bola(.05, (0, 0, 0), mat("#ffe9b0", .5, 0, 3), A), rn.uniform(-2, 2), rn.uniform(-1.6, .4), rn.random()) for _ in range(50)]; lz = luz("AREA", (0, 5.2, 3.4), 0, "#ffd070", 1, A, (0, -2, 3))
luz("AREA", (-5, -5, 8), 560, "#ffd2a0", 4, A, (0, 2, 2.6)); luz("AREA", (5.6, -4, 7), 420, "#8fa8ff", 3.4, A, (0, 2, 2.6)); CA, CJ = pal(2, 2) - .1, pal(2, 6) - .1; RE = pal(3, 2) - .1
aO.poses = [(-9, "ofrece", 0), (CJ, "agarra", .3), (T3, "triunfo", 0)]; aO.emos = [(-9, "pena", 0), (T3, "feliz", 0)]; aO.giros = [(-9, 40, 0), (CJ - .3, 160, .4), (T3, 168, 0), (RE + .3, 12, .4)]; aO.sitio = [(-9, (-1.6, 1.2, 0), 0), (T3, (-1.5, 1.6, 0), 0)]; aO.mira = [(-9, (0, -.3), 0)]
def actA(t):
    aO.pon(t); ab = su((t - CJ + .5) / .3) - su((t - CJ - .55) / .15) if t < T3 else su((t - RE + .3) / .4); caj2.location.y = 4.2 - 1.5 * ab
    if t < T3: u = su((t - CJ + .1) / .5); jA.location = (mz(0, 0, u), mz(.4, 3.6, u), mz(3.2, 3.3, u) + .9 * math.sin(u * math.pi)); jA.rotation_euler = (R(-60 * u), 0, R(20 * math.sin(t * 2) * (1 - u))); ver(jA, True); jA.location.z = -60 if t > CJ + .75 else jA.location.z
    else: u = out((t - RE) / .7); jA.location = (0, mz(3.0, .6, u), mz(3.0, 3.6, u) + .1 * math.sin(t * 4)) if t > RE else (0, 0, -60); jA.rotation_euler = (0, 0, R(360 * u + 12 * math.sin(t * 2)))
    for v, a, b, g in zip(let, (T2 + .2, CA), (CA, CJ - .1), (-6, 7)): on = dentro(t, a, b); v.location = (0, -.9, 5.3) if on else (0, 0, -60); v.scale = (2.3 - 1.4 * out((t - a) / .16),) * 3; v.rotation_euler = (0, R(g), 0)
    for o in tela: ver(o, t >= T3 and t < RE)
    lz.data.energy = 700 * ab if t >= T3 else 0
    for o, x, y, q in pol: u = (t * .4 + q) % 1; o.location = (x, 2.4 + y, 2 + 4 * u) if t >= RE - .2 else (0, 0, -60)
DECORADOS["A"] = (A, actA, ("#7088b8", .3))

# ================= T. El estudio atascado y los tres meses y medio =================
Tz = vac((600, 0, 0)); cuarto(Tz, 14, 10, 17, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#3f7f8a", .8), zoc="#ffd23f"); piz = vac((-1.0, 4.7, 5.4), Tz); caja((5.4, .2, 3.5), (0, .12, 0), mat("#c9ced9", .3, .5), piz, .08); pz1 = plano(5.1, 3.26, (0, 0, 0), matimg("k_idea", .5, .3), piz); pz2 = plano(5.1, 3.26, (0, -.01, 0), matimg("k_hecho", .5, .4), piz); caja((5.6, 1.8, .2), (0, .8, 1.8), matimg("mesa", .3), Tz, .06); [caja((.2, 1.6, 1.7), (x, .8, .88), mat("#23252f", .4), Tz, .04) for x in (-2.6, 2.6)]; mT = [monitor(Tz, (x, 1.2, 1.9), ["p_codigo"], g, .8, False) for x, g in ((-2.1, 146), (2.1, 214))]
bola_p = [(bola(.17, (rn.uniform(-3.4, 3.4), rn.uniform(-2.2, -.2), .17), mat("#f6f0e2", .8), Tz)) for _ in range(26)]; tD = Pj("dire", Tz, (0, 2.4, 0), 0); tD.voz = "H"; tJ = Pj("jefe", Tz, (0, -.7, 0), 0, 1.04); tJ.voz = "J"; eq = [Pj(k, Tz, (x, y, 0), g, .96) for k, x, y, g in (("fan1", -2.0, 2.5, 16), ("fan4", 2.0, 2.5, -16), ("fan2", -3.7, .4, 34))]; jT = jueg(Tz, 1.5)
hoT = [(caja((.6, .02, .8), (0, 0, 0), mat("#ffffff" if k % 3 else "#fff0b8", .7), Tz, 0), rn.random(), rn.uniform(-1, 1), rn.random() * 6) for k in range(30)]; cal = [vac((3.4, 4.7, 5.6), Tz) for _ in range(4)]; [(caja((2.3, .14, 2.3), (0, .08, 0), mat("#23252f", .4), v, .06), plano(2.15, 2.15, (0, 0, 0), matimg(f"k_m{k}", .5, .4), v)) for k, v in enumerate(cal)]
luz("AREA", (-5.4, -5.4, 7.6), 760, "#ffe6c8", 4, Tz, (0, 1.4, 2.4)); luz("AREA", (6, -4, 6.6), 460, "#9fd0ff", 3.4, Tz, (0, 1.4, 2.4)); luz("AREA", (0, 4.2, 9), 260, "#ffd070", 4, Tz, (0, 0, 2)); ENT = T5; MED = pal(5, 3) - .1; ACA = pal(6, 2) - .05; ME = [pal(6, 3), pal(6, 4), pal(6, 5), pal(6, 7)]
tJ.poses = [(-9, "explica", 0), (T4, "manos_arriba", 0), (T4 + .8, "explica", .3)]; tJ.emos = [(-9, "nervio", 0), (T4, "enfado", 0), (T4 + .8, "pena", .3)]; tJ.mira = [(-9, (0, 0), 0), (T4 + .3, (-1, 0), .2), (T4 + .8, (1, 0), .2)]
tD.poses = [(-9, "cruza", 0), (MED, "senala", .2), (T6, "teclea", 0), (ACA, "triunfo", .15)]; tD.emos = [(-9, "pillo", 0), (T6, "enfado", 0), (ACA, "feliz", .1)]; tD.mira = [(-9, (0, .05), 0), (T6, (0, -.5), 0), (ACA, (0, .1), .1)]; tD.salta = [(ACA + .05 + k * .6, .5, .4) for k in range(5)]
for i, q in enumerate(eq): q.poses = [(-9, ("triste", "movil", "triste")[i], 0), (T6, "teclea", 0), (ACA, "triunfo", .15)]; q.emos = [(-9, "sueno" if i != 1 else "pena", 0), (T5, "susto", 0), (T6, "enfado", 0), (ACA, "feliz", .1)]; q.salta = [(ACA + .1 + i * .12 + k * .62, .5, .42) for k in range(5)]
def actT(t):
    [q.pon(t) for q in [tD, tJ] + eq]; a = t < T5; tD.raiz.location.z = tD.raiz.location.z if not a else -60; tJ.raiz.location.z = tJ.raiz.location.z if a else -60
    if dentro(t, T5, T6): tD.raiz.location.y = -.8
    m = dentro(t, T6, ACA); [setattr(b[1], "rotation_euler", (R(-52 + 14 * math.sin(t * 34 + k * 2 + i)), 0, 0)) for i, q in enumerate([tD] + eq) if m for k, b in enumerate(q.b.values())]; ver(pz1, t < ACA); ver(pz2, t >= ACA)
    for k, v in enumerate(cal): v.location.y = 4.7 if t >= T6 and (max([-1] + [i for i, w in enumerate(ME) if t >= w - .1]) == k or k == 0 and t < ME[0] - .1) else 12
    for o, q, x, a_ in hoT: u = (t * 1.6 + q) % 1; an_ = a_ + u * 6; o.location = (math.cos(an_) * (2 + u), 1.4 + math.sin(an_) * 1.4, 2 + 5 * u) if dentro(t, T6, T7) and not t > ACA + .6 else (0, 0, -60); o.rotation_euler = (u * 9, an_, u * 5)
    jT.location = (0, -.6, 3.6 + .1 * math.sin(t * 4)) if False else (0, 0, -60); jT.location.z = -60; jT.scale = (max(.01, 1.5 * back((t - ACA - .1) / .3)),) * 3; jT.rotation_euler = (0, 0, R(18 * math.sin(t * 3)))
DECORADOS["T"] = (Tz, actT, ("#bfe6f0", .32))

# ================= V. A la venta… y el batacazo =================
V = vac((800, 0, 0)); cuarto(V, 14, 10, 17, matimg("suelo_claro", .3, 0, False, (2, 2)), mat("#5b6ee1", .7), zoc="#ffd23f"); [caja((11, .9, .14), (0, 4.2, 1.5 + f * 2.0), mat("#fff3da", .4), V, .04) for f in range(3)]; [setattr(jueg(V, 1.0), "location", (-4.8 + k * 1.2, 4.1, 2.28 + f * 2.0)) for k in range(9) for f in range(3)]; cil(1.5, 1.3, (0, .8, .65), mat("#fff3da", .35), V, v=48); cil(1.6, .14, (0, .8, 1.32), mat("#ffd23f", .3, .4), V, v=48); jV = jueg(V, 1.8); an3 = vac((-2.6, 3.0, 7.6), V); caja((2.1, .16, 2.1), (0, .1, 0), mat("#ffffff", .4), an3, .08); plano(1.95, 1.95, (0, 0, 0), matimg("k_a1", .4, .5), an3)
rev = vac((0, 0, 0), V); caja((3.6, .3, 4.9), (0, .17, 0), mat("#ffffff", .5), rev, .08); plano(3.4, 4.66, (0, 0, 0), matimg("k_revista", .5, .3), rev); vD = Pj("dire", V, (-2.3, -.2, 0), 20, .95); vv = [Pj(k, V, (x, y, 0), g, .92) for k, x, y, g in (("fan2", 2.3, -.1, -20), ("fan3", 3.3, 1.3, -30))]; tro = [(caja((.3, .2, .26), (0, 0, 0), mat(rn.choice(["#5a50d2", "#16171d", "#ffaa3c"]), .4), V, .03), rn.uniform(-1, 1), rn.uniform(-1, .3), rn.uniform(.5, 1.2)) for _ in range(34)]; REV = pal(7, 8) - .1; DES = pal(7, 11) - .12
luz("AREA", (-5.4, -5.4, 7.6), 800, "#ffe6c8", 4, V, (0, 1, 2.4)); luz("AREA", (6, -4, 6.6), 480, "#b0b8ff", 3.4, V, (0, 1, 2.4)); vD.poses = [(-9, "triunfo", 0), (REV, "ofrece", .2), (DES, "manos_arriba", .12)]; vD.emos = [(-9, "feliz", 0), (REV, "nervio", .2), (DES, "susto", .1)]; vD.mira = [(-9, (.3, .1), 0), (REV, (.4, 1), .2)]; vD.salta = [(T7 + .3 + k * .7, .4, .4) for k in range(3)] + [(DES, .7, .4)]
for i, q in enumerate(vv): q.poses = [(-9, "triunfo", 0), (DES, "manos_arriba", .12)]; q.emos = [(-9, "feliz", 0), (DES, "susto", .1)]; q.salta = [(T7 + .2 + i * .2 + k * .7, .5, .42) for k in range(3)] + [(DES + .02, .6, .4)]
def actV(t):
    vD.pon(t); [q.pon(t) for q in vv]; k = t - DES; jV.location = (0, .7, 2.65 + .06 * math.sin(t * 4)) if k < 0 else (0, 0, -60); jV.rotation_euler = (0, 0, R(14 * math.sin(t * 1.8))); an3.rotation_euler = (0, R(5 * math.sin(t * 3)), 0)
    if t > REV: z = 8.4 + .12 * math.sin(t * 9) if k < -.16 else max(3.8, 8.4 - 4.6 * ((k + .16) / .16) ** 2); rev.location = (0, .3, z); rev.rotation_euler = (0, R((-4 if k < 0 else 5) + 3 * math.sin(k * 22) * math.exp(-5 * max(0, k)) * (k > 0)), 0)
    else: rev.location.z = -60
    for o, vx, vy, q in tro: o.location = (vx * 4 * k, .2 + vy * 2.4 * k, max(.15, 1.8 + 5 * q * k - 6 * k * k)) if k > 0 else (0, 0, -60); o.rotation_euler = (vx * 9 * min(k, 1.2), q * 9 * min(k, 1.2), 0)
DECORADOS["V"] = (V, actV, ("#cfd6ff", .32))

# ================= C. Los que no lo soltaban =================
Cz = vac((1000, 0, 0)); cuarto(Cz, 14, 9, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#7a4a86", .8), zoc="#ffe6c4"); cil(3.9, .05, (0, 0, .03), mat("#23b5a6", .95), Cz, v=64); caja((7.6, 1.9, 1.0), (0, 2.6, .6), mat("#f0a03c", .8), Cz, .22); caja((7.6, .7, 2.2), (0, 3.5, 1.6), mat("#f0a03c", .8), Cz, .25); [caja((.8, 2.0, 1.6), (x, 2.6, .9), mat("#d98a2c", .8), Cz, .25) for x in (-3.9, 3.9)]; ventana(Cz, -4.4, 4.4, 5.8, 2.4, 2.8, "noche", 1.1); tl = luz("AREA", (0, -3.2, 1.9), 80, "#8fd0ff", 2.4, Cz, (0, 1.4, 2.2))
cc = [Pj(k, Cz, (x, 2.0, -.05), g, .9) for k, x, g in (("fan1", -2.55, 10), ("fan2", -.85, 4), ("fan3", .85, -4), ("fan4", 2.55, -10))]; POSE["mando"] = dict(bi=(40, -14, 50), bd=(40, -14, 50), pi=(88, 86), pd=(88, 86), tr=(6, 0, 0)); mn = []
for q, c in zip(cc, ("#6a5acd", "#ff8a3c", "#4dba7a", "#e23b45")): v = vac((0, -1.0, .56), q.tr); caja((.9, .2, .36), (0, 0, 0), mat(c, .3), v, .12); [caja((.26, .24, .44), (x, 0, -.14), mat(c, .3), v, .1, (0, x * 30, 0)) for x in (-.38, .38)]; mn.append(v)
ps = [vac((0, -.75, 3.55 + .5 * (i % 2)), q.raiz, (0, 0, 0)) for i, q in enumerate(cc)]; [(caja((1.9, .1, 1.2), (0, 0, .9), mat("#ffffff", .5), v, .05), plano(1.8, 1.08, (0, -.06, .9), matimg("k_otro", .5, .3), v), cil(.05, 1.6, (0, .06, -.4), mat("#c98f55", .6), v)) for v in ps]; can = [vac((3.0, 4.3, 6.6), Cz) for _ in range(5)]; [(caja((2.1, .14, 2.1), (0, .08, 0), mat("#23252f", .4), v, .06), plano(1.95, 1.95, (0, 0, 0), matimg(f"k_a{k + 1}", .5, .4), v)) for k, v in enumerate(can)]
luz("AREA", (-5, -5, 7.6), 520, "#ffd2a8", 4, Cz, (0, 1.4, 2.2)); luz("AREA", (6, -4, 6.6), 400, "#c0a0ff", 3.4, Cz, (0, 1.4, 2.2)); NOS = pal(9, 7) - .1; PID = pal(10, 4) - .1
for i, q in enumerate(cc): q.poses = [(-9, "mando", 0), (PID, "triunfo", .25)]; q.emos = [(-9, ("enfado", "feliz", "nervio", "feliz")[i], 0), (PID, "feliz", .2)]; q.mira = [(-9, ((.1, -.1, .1, -.1)[i], -.1), 0)]; q.sitio = [(-9, (q.base.x, 2.0, -.05), 0), (PID, (q.base.x * .92, .7 - .9 * (i in (1, 2)), 0), .3)]; q.salta = [(PID + .3 + i * .14 + k * .66, .5, .42) for k in range(6)]
def actC(t):
    [q.pon(t) for q in cc]; tl.data.energy = 80 + 34 * math.sin(t * 9) * math.sin(t * 4.3); j = t < PID; [ver(m, j) for m in mn]; [ver(p_, not j) for p_ in ps]
    if j: [setattr(q.tr.rotation_euler, "y", R(9 * math.sin(t * 4.4))) for q in cc]
    n = 0 if t < T10 else min(4, int(cl((t - T10) / (PID - T10 + .5)) * 5)); [setattr(v.location, "y", 4.3 if k == n else 12) for k, v in enumerate(can)]
DECORADOS["C"] = (Cz, actC, ("#c8a8e8", .3))

# ================= P. La llamada =================
Pz = vac((1200, 0, 0)); cuarto(Pz, 13, 10, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#2f4a6e", .8), zoc="#ffb52e"); caja((4.6, 1.8, .2), (0, .6, 1.8), matimg("mesa", .3), Pz, .06); [caja((.2, 1.6, 1.7), (x, .6, .88), mat("#23252f", .4), Pz, .04) for x in (-2.1, 2.1)]; ventana(Pz, 3.6, 4.9, 5.2, 2.6, 3.2, "noche", 1.1); lampara(Pz, (-1.8, 1.1, 1.9), e=100); tel = telefono(Pz, (.9, .3, 1.9)); tel.scale = (1.7,) * 3; cil(.17, .04, (0, -.26, .13), mat("#fff3da", .4), tel, (90, 0, 0)); cil(.07, .05, (0, -.27, .13), mat("#c4303a", .3), tel, (90, 0, 0)); pD = Pj("dire", Pz, (-.5, 2.1, 0), 0); pD.voz = "H"; au = auricular(pD); planta(Pz, (-5.2, 3.6, 0), 1.3); [setattr(jueg(Pz, .8), "location", (-3.6 + k * .7, 4.7, 5.6)) for k in range(4)]; caja((3.4, .6, .1), (-2.6, 4.65, 5.0), mat("#8a5534", .5), Pz, .03); on = [cil(.0 + .5, .02, (0, 0, 0), mat("#ffd23f", .4, 0, 4), Pz) for _ in range(0)]
luz("AREA", (-5, -5, 7.4), 600, "#ffd9b0", 4, Pz, (0, 1.4, 2.4)); luz("AREA", (5.6, -4, 6.4), 420, "#8fb0ff", 3.4, Pz, (0, 1.4, 2.4)); lT = luz("POINT", (.9, -.4, 3.0), 0, "#ff5040", .3, Pz); SO = pal(11, 4) - .1
pD.poses = [(-9, "cruza", 0), (SO + .1, "manos_arriba", .15), (T13, "movil", 0)]; pD.emos = [(-9, "sueno", 0), (SO, "susto", .1), (T13, "susto", 0), (T13 + 1.0, "feliz", .3)]; pD.mira = [(-9, (0, -.2), 0), (SO + .2, (.7, -.5), .15), (T13, (0, .1), 0)]; pD.salta = [(SO + .05, .5, .35), (T13 + .1, .3, .3)]
def actP(t):
    pD.pon(t); v0 = t < T1; s = t >= SO and t < T13 or v0; k = 1.7 + (.18 * abs(math.sin(t * 20)) if s else 0); tel.scale = (k,) * 3; tel.rotation_euler = (0, R(9 * math.sin(t * 46)) if s else 0, 0); tel.location.z = 1.9 + (.22 * abs(math.sin(t * 13)) if s else 0); lT.data.energy = 170 * s * (.5 + .5 * math.sin(t * 24)); ver(au, t >= T13)
    if v0: pD.raiz.location.z = 0
DECORADOS["P"] = (Pz, actP, ("#8fa8e0", .3))

# ================= J. El despacho del que llama =================
Jz = vac((1400, 0, 0)); cuarto(Jz, 13, 10, 17, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#b8404c", .75), zoc="#fff3da"); ventana(Jz, -3.0, 4.9, 5.0, 4.0, 3.4, "dia", 1.0); caja((5.0, 1.8, .2), (0, .4, 1.8), matimg("mesa", .3), Jz, .06); caja((4.6, .16, 1.6), (0, -.3, .95), mat("#6d3f28", .5), Jz, .05); jJ = Pj("jefe", Jz, (0, 1.8, 0), 0, 1.06); jJ.voz = "J"; auricular(jJ, "#23252f"); mnv = nave(Jz, "#e23b45", .3); mnv.location = (1.6, .3, 2.6); cil(.05, .6, (1.6, .3, 2.2), mat("#c9ced9", .3, .8), Jz); planta(Jz, (4.6, 3.6, 0), 1.3); luz("AREA", (-5, -5, 7.4), 760, "#ffe9cf", 4, Jz, (0, 1.4, 2.4)); luz("AREA", (5.6, -4, 6.4), 420, "#9fd6ff", 3.4, Jz, (0, 1.4, 2.4)); TU = pal(12, 4) - .1
jJ.poses = [(-9, "movil", 0)]; jJ.emos = [(-9, "feliz", 0), (TU, "pillo", .2)]; jJ.mira = [(-9, (0, .1), 0)]
def actJ(t): jJ.pon(t); mnv.rotation_euler = (R(8 * math.sin(t * 2)), 0, t * 1.4)
DECORADOS["J"] = (Jz, actJ, ("#ffd6d0", .32))

PLANOS = [
 (0, TR - .5, "E", cam((-.9, -7.6, 3.4), (-.3, -6.2, 3.5), (0, 1.4, 3.0), (0, 1.4, 3.1), 32, 34, 3)),
 (TR - .5, VU, "E", cam((.3, -8.4, 3.9), (0, -7.9, 3.9), (0, .6, 3.9), (0, .6, 4.0), 32, 33, 4)),
 (VU, T1, "P", cam((2.4, -6.2, 3.5), (1.4, -4.8, 3.3), (.2, 1.0, 2.8), (.5, .9, 2.7), 32, 35, 2.8)),
 (T1, T2, "S", cam((2.6, -10.6, 3.2), (-1.4, -10.0, 4.2), (0, 0, 2.7), (0, .5, 3.0), 30, 31, 5)),
 (T2, CJ - .3, "A", cam((-.8, -8.4, 3.4), (-.2, -7.4, 3.6), (-.3, 1.4, 3.4), (-.2, 1.4, 3.6), 31, 32, 3)),
 (CJ - .3, T3, "A", cam((1.6, -4.6, 4.6), (.7, -3.2, 4.2), (-.2, 3.2, 3.2), (-.1, 3.6, 3.2), 32, 34, 3)),
 (T3, pal(3, 4) - .1, "A", cam((.8, -6.4, 3.6), (.2, -5.8, 3.6), (-.3, 2, 3.2), (-.4, 1.8, 3.2), 32, 33, 3)),
 (pal(3, 4) - .1, T4, "T", cam((-1.0, -8.6, 3.8), (-.2, -7.8, 3.8), (-.2, 1.6, 3.6), (-.2, 1.6, 3.7), 31, 32, 4)),
 (T4, T5, "T", cam((.4, -5.8, 3.0), (.1, -4.8, 3.1), (0, -.6, 2.9), (0, -.6, 3.0), 34, 36, 2.4)),
 (T5, T6, "T", cam((.6, -5.4, 2.6), (.1, -4.0, 2.8), (0, -.8, 2.8), (0, -.8, 2.95), 34, 38, 2)),
 (T6, T7, "T", cam((-.4, -8.4, 3.8), (.2, -7.6, 4.0), (.2, 1.4, 3.9), (.2, 1.4, 4.1), 31, 32, 4)),
 (T7, REV, "V", cam((-1.6, -8.2, 3.0), (-.4, -7.6, 3.4), (-.2, .8, 3.4), (0, .8, 3.6), 31, 32, 3.5)),
 (REV, T8, "V", cam((.6, -9.6, 3.0), (0, -9.0, 3.3), (0, .4, 3.8), (0, .4, 3.7), 31, 32, 4)),
 (T8, T9, "E", cam((.5, -7.4, 3.9), (.1, -6.6, 3.9), (0, 1.0, 3.7), (0, 1.0, 3.8), 32, 33, 3.5)),
 (T9, NOS, "C", cam((-2.6, -7.8, 2.7), (1.2, -7.6, 2.8), (-1.0, 1.8, 2.6), (.6, 1.8, 2.6), 32, 32, 3)),
 (NOS, T10, "C", cam((.3, -4.6, 2.6), (.1, -3.8, 2.6), (0, 1.8, 2.5), (0, 1.8, 2.55), 33, 35, 2.2)),
 (T10, PID, "C", cam((1.4, -9.0, 3.8), (1.2, -8.4, 3.9), (1.0, 2, 4.0), (1.0, 2, 4.0), 31, 32, 4)),
 (PID, T11, "C", cam((0, -9.6, 2.8), (0, -8.6, 3.2), (0, .4, 3.4), (0, .4, 3.5), 31, 32, 3.5)),
 (T11, SO, "P", cam((-1.2, -6.4, 3.6), (-.6, -5.6, 3.5), (-.3, 1.6, 2.9), (-.2, 1.6, 2.9), 32, 34, 2.8)),
 (SO, T12, "P", cam((1.9, -5.2, 2.6), (1.4, -4.6, 2.7), (.4, .9, 2.8), (.4, .9, 2.8), 32, 33, 2.8)),
 (T12, T13, "J", cam((-.7, -5.4, 3.3), (-.2, -4.4, 3.4), (.1, 1.5, 3.0), (.1, 1.5, 3.1), 33, 35, 2.4)),
 (T13, T14, "P", cam((-1.0, -4.2, 3.2), (-.7, -3.3, 3.2), (-.5, 1.9, 2.9), (-.5, 1.9, 3.0), 34, 37, 2.2)),
 (T14, T14 + (T15 - T14) * .5, "S", cam((-3.4, -9.0, 5.0), (-.6, -10.4, 3.6), (0, 0, 2.6), (0, 0, 2.9), 30, 31, 5)),
 (T14 + (T15 - T14) * .5, T15, "S", cam((2.2, -9.4, 1.0), (.6, -8.8, 1.9), (0, -1, 2.9), (0, -1, 3.0), 32, 33, 4)),
 (T15, FIN + 9, "S", cam((0, -15.0, 2.9), (0, -13.6, 3.2), (0, -4, 3.0), (0, -4, 3.0), 32, 34, 4, out)),
]
