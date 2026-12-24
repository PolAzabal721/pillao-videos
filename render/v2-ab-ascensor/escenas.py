# El botón nueve. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["hugo"] = dict(ropa="#f2b43c", ropa2="#c98f22", pant="#2b3350", pelo="#3b2416", piel="#f2c79b", zap="#ffffff", capucha=1, corte="revuelto")
TIPO["viejo"] = dict(ropa="#c9a65a", ropa2="#a5853f", pant="#4a4a58", pelo="#e4e6ee", piel="#e6b894", zap="#6b5a4a", capucha=1, corte="revuelto", barba="#e4e6ee", gafas2=1)
Z = [CORTE(i) for i in range(len(FR))]; BOT = kw(0, "botón", -.15); PUL = kw(1, "pulsa", .05); DIS = [("x_d5", -9), ("x_d6", kw(2, "seis", 0)), ("x_d7", kw(2, "siete", 0)), ("x_d8", kw(2, "ocho", 0)), ("x_d9", Z[3] - .35)]
CIE = Z[8]

# ================= A. Dentro del ascensor =================
A_ = vac((0, 0, 0)); me = matimg("x_metal", .32, 0, False, (2, 1)); caja((5.0, 5.4, .2), (0, 0, -.1), mat("#5b2230", .7), A_, .02); caja((4.7, 5.1, .04), (0, 0, .02), tela("#8a3448", .9, 8), A_, .01); plano(5.0, 7, (0, 2.5, 3.5), me, A_); [plano(5.2, 7, (x * 2.5, 0, 3.5), me, A_, (90, 0, -90 * x)) for x in (-1, 1)]; caja((5.0, 5.4, .2), (0, 0, 7.0), mat("#c9ced9", .4), A_, .02)
[caja((.05, .06, 6.8), (x, 2.46, 3.5), mat("#8a90a4", .3, .7), A_, .01) for x in (-1.25, 0, 1.25)]; caja((4.9, .12, .2), (0, 2.38, 2.0), mat("#e0b45a", .2, .8), A_, .05); [caja((.12, 5.0, .2), (x * 2.38, 0, 2.0), mat("#e0b45a", .2, .8), A_, .05) for x in (-1, 1)]; caja((5, .1, .4), (0, 2.42, .2), mat("#e0b45a", .25, .7), A_, .03)
lA = lampara_techo(A_, (0, -.2, 6.86), 260, "#fff0d8", .7); fr_ = [luz("AREA", (-2.0, -5.6, 5.0), 210, "#ffe3bd", 3, A_, (0, 0, 2.4)), luz("AREA", (2.6, -5.0, 4.2), 130, "#a9c0ff", 3, A_, (0, 0, 2.4))]
pa = vac((1.55, 2.36, 3.25), A_); caja((1.05, .12, 2.7), (0, 0, 0), mat("#d9dce6", .25, .6), pa, .06); caja((.7, .08, .46), (0, -.06, 1.02), mat("#120a0c", .3), pa, .03); dA = {n: plano(.6, .4, (0, -.105 - .001 * k, 1.02), matimg(n, .3, 2.4), pa) for k, (n, _) in enumerate(DIS)}
for k in range(5): x, z = (-.24 if k % 2 == 0 else .24), .52 - (k // 2) * .46; cil(.17, .08, (x, -.08, z), mat("#fff4dc", .3, 0, .5), pa, (90, 0, 0)); letra(str(k + 1), .22, mat("#2b2d3a", .5), pa, (x, -.13, z), .02, .01)
b9 = vac((0, -.08, -.92), pa); cil(.27, .1, (0, 0, 0), mat("#e01e34", .25, 0, .35), b9, (90, 0, 0)); cil(.33, .06, (0, .03, 0), mat("#e0b45a", .2, .9), b9, (90, 0, 0)); letra("9", .38, mat("#ffffff", .4, 0, 1.6), b9, (0, -.07, 0), .02, .01); l9 = luz("POINT", (0, -.5, 0), 22, "#ff3a4a", .15, b9)
aH = Pj("hugo", A_, (-.35, .3, 0), 0); aH.voz = "H"; pu = [caja((2.35, .14, 6.6), (0, -2.5, 3.3), matimg("x_metal", .3, 0, False, (1, 1)), A_, .02) for _ in range(2)]; mv = [plano(4.6, .5, (0, -2.2, z), mat("#fff6e0", .6, 0, 2.5), A_, (90, 0, 180)) for z in (0,)]
abA = letrasAB(A_, 1.7)
aH.poses = [(-9, "movil", 0), (BOT - .1, "manos_arriba", .18), (Z[1], "pie", .2), (PUL - .3, "toca_i", .18), (PUL + .5, "pie", .3), (Z[2], "cruza", 0), (DIS[2][1], "manos_arriba", .2), (Z[6], "susurra", 0), (Z[8], "explica", 0), (Z[8] + .7, "manos_arriba", .2), (TB, "toca_i", .15), (TB + .9, "pie", .3), (TQ, "explica", 0)]; aH.emos = [(-9, "normal", 0), (BOT - .1, "susto", .08), (Z[1], "pillo", .2), (Z[2], "nervio", .1), (DIS[2][1], "susto", .1), (Z[8], "nervio", 0), (TB, "nervio", 0), (TB + 1.4, "pena", .2), (TQ, "nervio", 0)]
aH.mira = [(-9, (.1, -.5), 0), (BOT - .1, (.9, .1), .15), (Z[2], (.8, .5), .2), (Z[6], (0, .1), 0), (Z[8], (-.7, 0), .2), (Z[8] + .8, (.7, 0), .2), (TB, (0, 0), 0), (TB + 1.4, (0, .1), .2)]; aH.giros = [(-9, 0, 0), (Z[1] - .1, 180, .25), (Z[2], 0, 0), (TB, 180, 0), (TB + 1.2, 0, .3), (TQ, 0, 0)]; aH.sitio = [(-9, (-.35, .3, 0), 0), (BOT - .02, (-1.3, .2, 0), 0), (Z[1], (.83, .82, 0), 0), (Z[2], (-.2, .2, 0), 0), (Z[6], (0, 0, 0), 0), (TB, (.83, .82, 0), 0), (TB + 1.2, (0, .3, 0), .3)]; aH.tiembla = [(DIS[1][1], Z[3], 1), (Z[6], Z[7], 1)]; duda(aH)
def actA(t):
    aH.pon(t); n = next(k for k, a in reversed(DIS) if t >= a) if t < Z[6] else "x_d9"; elige(dA, n); pz = .5 + .5 * math.sin(t * 7); l9.data.energy = 5 + 14 * pz if t < PUL else 26; b9.location.y = -.08 + (.05 if PUL <= t < PUL + .3 else 0)
    ap = 1 if t < Z[8] else 1 - .72 * su((t - Z[8] - .1) / 1.9) if t < TB else 1 - su((t - TB - .7) / 2.1) if t < TQ else .62 + .1 * math.sin((t - TQ) * 1.6); vis = t >= Z[8]
    for s_, o in zip((-1, 1), pu): o.location = (s_ * (1.2 + 2.35 * ap), -2.5, 3.3) if vis else (0, 0, -60)
    fl = 1 if not (DIS[1][1] < t < Z[3]) else (.35 if math.sin(t * 43) + math.sin(t * 29) > 1.0 else 1); lA.data.energy = 260 * fl; [setattr(l.data, "energy", e * (.45 + .55 * fl) * (.7 if t >= Z[6] else 1)) for l, e in zip(fr_, (210, 130))]
    mv[0].location.z = 7.4 - ((t * 2.2) % 1) * 8 if DIS[1][1] < t < Z[3] - .3 else -60; abA(t, TQ, TQ + .16, 1e9, (-1.35, 1.6, 5.0), (1.35, 1.6, 5.0), TQ + .8)
for _o in mv: _o.visible_camera = _o.visible_glossy = False   # solo ilumina al pasar: que no se vea por delante de la cara
DECORADOS["A"] = (A_, actA, ("#8f9ad8", .22))

# ================= R. El rellano, cuarenta años después =================
R_ = vac((200, 0, 0)); plano(12, 16, (0, 3, 0), matimg("x_suelo", .8, 0, False, (2, 2.6)), R_, (0, 0, 0)); plano(9, 9, (0, 8, 4.5), matimg("x_pared", .9), R_); [plano(16, 9, (x * 4.2, 3, 4.5), matimg("x_pared", .9, 0, False, (2, 1)), R_, (90, 0, -90 * x)) for x in (-1, 1)]; caja((9, 16, .3), (0, 3, 8.6), mat("#6a6254", .9), R_, 0); caja((9, .16, .5), (0, 7.9, .25), mat("#4a3a2a", .7), R_, .03)
pR = puerta(R_, (0, 7.85, 0), 2.6, 5.4, "#6b4a34", 0, "#8a7a62", "#ffe9a8"); caja((.9, .06, .56), (1.3, -.14, 4.5), mat("#8a6a2a", .4, .6), pR.hoja, .03); plano(.8, .48, (1.3, -.18, 4.5), matimg("x_3b", .4), pR.hoja); [telarana(R_, q, s_, g_) for q, s_, g_ in (((-4.1, 7.7, 8.4), 1.6, 0), ((4.1, 7.7, 8.4), 1.5, 90), ((-4.0, 4.0, 8.4), 1.2, 0))]
fel = vac((-2.9, 6.6, 0), R_); cil(.5, .9, (0, 0, .45), mat("#7a5a48", .8), fel, r2=.62); [caja((.1, .06, 1.5), (math.cos(k * 2.4) * .3, math.sin(k * 2.4) * .3, 1.3), mat("#6b5a3a", .9), fel, .02, (math.sin(k * 2.4) * 40, math.cos(k * 2.4) * 40, 0)) for k in range(9)]; [caja((.7, .5, .06), (2.6 + .3 * k, 5.6 - .5 * k, .04 + .05 * k), mat(c, .9), R_, .01, (0, 0, 20 + 30 * k)) for k, c in enumerate(("#c9bfa4", "#b0a488", "#d4cab0", "#a89a7c"))]
rV = Pj("viejo", R_, (0, 3.2, 0), 0, 1.0); rV.voz = "J"; rH = Pj("hugo", R_, (-1.1, -2, 0), 180); mR = polvo(R_, 45, (-3.6, 3.6), (-3, 7), (0, 7.5), .7, "#ffe9c0", .009); lp = luz("SPOT", (0, 9.5, 5.2), 0, "#ffdf90", .6, R_, (0, 1, 1.5), 60); l1 = luz("AREA", (-2.6, -4.4, 6.4), 620, "#dfe4ff", 3, R_, (0, 3, 2.4)); l2 = luz("AREA", (3.4, 1.0, 7.6), 640, "#ffd9a0", 2.4, R_, (0, 3.4, 2.4)); l3 = luz("AREA", (0, 7.2, 7.8), 420, "#a9b8e8", 2, R_, (0, 3, 2.4))
pR2 = [caja((2.6, .2, 8), (0, -3.2, 4), matimg("x_metal", .3), R_, .02) for _ in range(2)]; [caja((1.2, .5, 9), (x * 3.5, -3.5, 4.5), mat("#8a90a4", .35, .5), R_, .05) for x in (-1, 1)]; caja((8, .5, 1.6), (0, -3.5, 7.6), mat("#8a90a4", .35, .5), R_, .05)
cu_ = kw(5, "cuarenta", -.1)
rV.poses = [(-9, "pie", 0), (Z[5], "explica", .3), (Z[7], "saluda", .3), (Z[7] + 1.0, "ofrece", .3), (TA, "ofrece", 0), (TA + .8, "abraza", .3)]; rV.emos = [(-9, "serio", 0), (Z[5], "feliz", .3), (cu_, "triste", .3), (Z[7], "feliz", .2)]; rV.mira = [(-9, (0, 0), 0)]; rV.sitio = [(-9, (0, 3.2, 0), 0), (Z[7], (-.9, 3.4, 0), .5), (TA, (.75, 2.2, 0), 0)]; rV.giros = [(-9, 0, 0), (TA, -40, 0)]; rV.anda = [(Z[7], Z[7] + .5, 5)]
rH.sitio = [(-9, (-.6, -2.6, -60), 0), (TA, (-.7, -1.8, 0), 0), (TA + .05, (-.65, 1.6, 0), 1.3)]; rH.anda = [(TA, TA + 1.2, 5)]; rH.giros = [(-9, 180, 0), (TA + 1.0, 48, .4)]; rH.poses = [(-9, "pie", 0), (TA + 1.2, "ofrece", .3)]; rH.emos = [(-9, "susto", 0)]
def actR(t):
    rV.pon(t); rH.pon(t); mR(t); u = su((t - Z[3] - .15) / .9) if t < Z[8] else 1; [setattr(o, "location", (s_ * (1.3 + 2.5 * u), -3.2, 4)) for s_, o in zip((-1, 1), pR2)]
    if t < Z[4] - .05: rV.raiz.location.z = -60
    a = 78 * su((t - Z[7] - .3) / .8) if t < TA else 84; pR(a if t >= Z[7] else 0); lp.data.energy = 9 * a if t >= Z[7] else 0
DECORADOS["R"] = (R_, actR, ("#8f98b8", .5))

PLANOS = [
 (0, BOT, "A", cam((-1.2, -7.4, 3.6), (-.5, -6.4, 3.6), (0, .6, 3.3), (.1, .6, 3.3), 32, 34, 3)),
 (BOT, Z[1], "A", cam((.9, -1.6, 2.9), (1.4, -.4, 2.6), (1.5, 2.4, 2.8), (1.55, 2.4, 2.55), 30, 34, 2.4)),
 (Z[1], Z[2], "A", cam((2.35, -1.6, 3.7), (2.3, -.5, 3.4), (1.35, 2.2, 2.9), (1.5, 2.3, 2.6), 28, 32, 3)),
 (Z[2], DIS[2][1], "A", cam((1.2, -.9, 4.0), (1.4, -.2, 4.1), (1.55, 2.4, 4.0), (1.55, 2.4, 4.15), 32, 36, 2)),
 (DIS[2][1], Z[3], "A", cam((-.5, -5.0, 3.2), (-.3, -4.0, 3.2), (-.1, .3, 3.1), (-.15, .3, 3.15), 33, 36, 2)),
 (Z[3], Z[4], "R", cam((0, -8.6, 3.4), (0, -5.4, 3.5), (0, 4, 3.6), (0, 5, 3.6), 29, 29, 4)),
 (Z[4], Z[5], "R", cam((-1.4, -4.4, 3.3), (-.5, -3.2, 3.2), (0, 3.4, 3.2), (0, 3.4, 3.2), 31, 33, 2.8)),
 (Z[5], Z[6], "R", cam((.6, -1.6, 3.2), (.15, -.8, 3.1), (0, 3.2, 2.95), (0, 3.2, 3.0), 35, 38, 1.7)),
 (Z[6], Z[7], "A", cam((.3, -4.4, 2.9), (.05, -3.5, 2.95), (0, 0, 2.95), (0, 0, 3.0), 34, 38, 1.7)),
 (Z[7], Z[8], "R", cam((.9, -3.4, 3.4), (.4, -2.4, 3.4), (0, 4, 3.2), (0, 4.4, 3.3), 30, 32, 3)),
 (Z[8], TA, "A", cam((0, -9.4, 3.3), (0, -8.2, 3.3), (0, 0, 3.2), (0, 0, 3.2), 32, 33, 4)),
 (TA, TB, "R", cam((1.6, -5.4, 3.9), (.5, -4.0, 3.6), (0, 2.4, 3.3), (0, 2.6, 3.3), 30, 32, 3.4)),
 (TB, TQ, "A", cam((-1.5, -7.6, 4.0), (-.3, -7.2, 3.6), (.2, .8, 3.5), (0, .6, 3.4), 32, 33, 3.4)),
 (TQ, FIN + 9, "A", cam((.3, -7.0, 3.5), (0, -6.3, 3.4), (0, .4, 3.35), (0, .4, 3.35), 30, 31, 3)),
]
