# Llaman a la puerta en el espacio. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["alba"] = dict(ropa="#eef1f6", ropa2="#ff8a3c", pant="#eef1f6", pelo="#c9482a", piel="#f6cda6", zap="#ff8a3c", corte="coleta", pest=1, goma="#4fc3ff")
TIPO["albac"] = dict(ropa="#4fa8d8", ropa2="#3a86b4", pant="#33406e", pelo="#c9482a", piel="#f6cda6", zap="#ffffff", corte="coleta", pest=1, goma="#ffd23f")
TIPO["ctrl"] = dict(ropa="#f3f4f8", ropa2="#d9dce6", pant="#2a2f42", pelo="#6b6f7c", piel="#e8b48a", zap="#2a1d18", corbata="#2f6bff", barba="#6b6f7c", corte="lado", ancho=1.18)
Z = [CORTE(i) for i in range(len(FR))]; LLA = kw(0, "llaman", -.25); TRA = kw(1, "fuera", -.2); NOM = kw(1, "nombre", -.5); VOL = kw(5, "volviste", -.15); ABA = kw(5, "hace", -.05)
def chapa(w, h, pos, p, rot=(90, 0, 0), n=3.0): return plano(w, h, pos, matimg("x_chapa", .35, 0, False, (w / n / 2, h / n / 2)), p, rot)
def golpes(t): return next((k for k in (LLA, LLA + .42, LLA + .84) if k <= t < k + .22), None)

# ================= N. Dentro de la nave, con la escotilla al fondo =================
N_ = vac((0, 0, 0)); chapa(11, 14, (0, 0, 0), N_, (0, 0, 0)); chapa(11, 13, (0, 5, 6.5), N_); [chapa(14, 13, (x * 4.6, 0, 6.5), N_, (90, 0, -90 * x)) for x in (-1, 1)]; caja((11, 14, .3), (0, 0, 10.6), mat("#aab2c6", .5), N_, 0)
[(caja((.5, .7, 10.6), (x * 4.3, y, 5.3), mat("#8d97b2", .35, .3), N_, .12), caja((.12, .74, 9.4), (x * 4.02, y, 5.3), mat("#4fd0ff", .3, 0, 3), N_, .03)) for x in (-1, 1) for y in (4.6, 1.2)]
esc = vac((0, 4.75, 3.5), N_); cil(2.35, .5, (0, 0, 0), mat("#6d7690", .3, .5), esc, (90, 0, 0), v=48); hoj = vac((-1.9, -.3, 0), esc); d0 = (1.9, 0, 0); cil(1.95, .34, d0, mat("#c9d0e0", .28, .4), hoj, (90, 0, 0), v=48); cil(.86, .4, (1.9, -.02, .55), mat("#ffb52e", .3, .3), hoj, (90, 0, 0), v=40); cil(.7, .42, (1.9, -.03, .55), mat("#0a1230", .08, 0, .25), hoj, (90, 0, 0), v=40); [caja((2.6, .1, .3), (1.9, -.2, -1.0), mat("#ff8a3c", .4), hoj, .04)]; rue = vac((1.9, -.42, -.75), hoj); [caja((1.1, .1, .12), (0, 0, 0), mat("#e0483c", .3, .3), rue, .04, (0, a, 0)) for a in (0, 60, 120)]; [cil(.12, .3, (1.9 + 1.62 * math.cos(k * .785), -.12, 1.62 * math.sin(k * .785)), mat("#7f89a6", .3, .6), hoj, (90, 0, 0)) for k in range(8)]
neg = cil(1.93, .1, (0, -.24, 0), mat("#050818", .9), esc, (90, 0, 0), v=48); est = [bola(rn.choice((.02, .035)), (rn.uniform(-1.3, 1.3), -.32, rn.uniform(-1.3, 1.3)), mat("#ffffff", .3, 0, 5), esc) for _ in range(26)]
rojo = [bola(.2, (x, 4.5, 6.7), mat("#ff3040", .2, 0, 4), N_) for x in (-2.9, 2.9)]; lro = [luz("POINT", (x, 3.9, 6.7), 0, "#ff3040", .3, N_) for x in (-2.9, 2.9)]
con = vac((-2.9, 1.2, 0), N_); caja((2.4, 1.3, 2.0), (0, 0, 1.0), mat("#59627e", .4, .2), con, .12); caja((2.3, .7, .9), (0, -.3, 2.2), mat("#434b64", .4, .2), con, .1, (-24, 0, 0)); [bola(.075, (-.9 + k * .26, -.68, 2.22 + .16 * (k % 2)), mat(("#ff5a5a", "#ffd23f", "#4dff9a", "#4fc3ff")[k % 4], .3, 0, 2.6), con) for k in range(8)]; mo1 = vac((-2.9, 2.3, 4.1), N_, (0, 0, 14)); caja((2.6, .2, 2.0), (0, .12, 0), mat("#16181f", .3), mo1, .08); sc1 = {n: plano(2.3, 1.7, (0, -.01 - .002 * k, 0), matimg(n, .3, 1.5), mo1) for k, n in enumerate(("x_p1", "x_cam"))}
co2 = vac((3.1, 1.6, 0), N_); caja((2.0, 1.4, 1.7), (0, 0, .85), mat("#59627e", .4, .2), co2, .12); plano(1.5, .85, (0, -.55, 2.3), matimg("x_p2", .3, 1.3), co2, (72, 0, 0)); caja((1.7, .16, 1.0), (0, -.46, 2.3), mat("#16181f", .3), co2, .05, (-18, 0, 0))
nA = Pj("alba", N_, (.2, -.6, 0), 0); nA.voz = "L"; traje(nA, "x_alba"); nR = Pj("alba", N_, (0, 4.2, 0), 0); casco(nR, nombre="x_alba"); abN = letrasAB(N_, 2.1); taza = vac((0, -.26, -.14), nA.mano["d"]); cil(.17, .34, (0, 0, .05), mat("#ffd23f", .3), taza); [bola(.1, (.05 * k, -.2 - .1 * k, .4 + .16 * k), mat("#6b3a1c", .1), taza, (1, 1, .8)) for k in range(3)]
lN = [luz("AREA", (-3.6, -5.6, 7.2), 520, "#ffe6cc", 3.4, N_, (0, .5, 2.6)), luz("AREA", (4.0, -4.8, 5.6), 330, "#9fc0ff", 3.2, N_, (0, .5, 2.6)), luz("AREA", (0, 3.0, 9.8), 330, "#bcd8ff", 3, N_, (0, 1, 2))]
nA.poses = [(-9, "movil", 0), (LLA + .06, "manos_arriba", .15), (Z[1], "pulsa", 0), (Z[3], "manos_arriba", 0), (Z[3] + .5, "susurra", .3), (Z[4], "movil", 0), (Z[6], "ofrece", 0), (Z[6] + .9, "manos_arriba", .25), (TA, "pie", 0), (TA + .5, "abraza", .3), (TQ, "explica", 0)]
nA.emos = [(-9, "feliz", 0), (LLA + .06, "susto", .08), (Z[1], "nervio", 0), (Z[3], "susto", 0), (Z[4], "nervio", 0), (Z[6], "susto", 0), (Z[6] + .9, "pena", .3), (TA, "nervio", 0), (TQ, "nervio", 0)]
nA.giros = [(-9, 0, 0), (LLA + .3, 165, .35), (Z[1], -62, 0), (Z[3], 0, 0), (Z[4], 20, 0), (Z[6], 0, 0), (TA, 140, 0), (TQ, 0, 0)]; nA.mira = [(-9, (.1, -.2), 0), (LLA + .06, (.3, .3), .1), (Z[1], (-.1, .5), 0), (Z[3], (-.4, .4), 0), (Z[4], (0, .2), 0), (Z[6], (.2, -.7), 0), (Z[6] + .9, (0, .1), .3), (TA, (0, 0), 0)]; nA.sitio = [(-9, (.2, -.6, 0), 0), (Z[1], (-1.7, .2, 0), 0), (Z[3], (0, -.4, 0), 0), (Z[4], (-.3, -.6, 0), 0), (Z[6], (0, -.4, 0), 0), (TA, (-1.5, 1.4, 0), 0), (TQ, (0, -.4, 0), 0)]; nA.tiembla = [(Z[6], TA, 1)]; duda(nA)
nR.poses = [(-9, "manos_arriba", 0), (TA + .9, "abraza", .4)]; nR.emos = [(-9, "pena", 0), (TA + .8, "feliz", .3)]; nR.sitio = [(-9, (0, 4.5, 1.1), 0), (TA + .45, (.7, 1.9, 0), 1.0)]; nR.anda = [(TA + .5, TA + 1.4, 4)]; nR.giros = [(-9, 0, 0), (TA + 1.2, -34, .3)]
def actN(t):
    nA.pon(t); nR.pon(t); k = golpes(t); ab = 0 if not TA <= t < TB else 105 * su((t - TA - .05) / .5); hoj.rotation_euler = (0, 0, R(-ab)); hoj.location.y = -.3 - (.09 * math.sin((t - k) / .22 * math.pi) if k is not None else 0); rue.rotation_euler = (0, R(220 * su((t - TA + .1) / .4) if TA <= t < TB else 0), 0); ver(taza, t < LLA + .25); nR.raiz.location.z += 0 if TA <= t < TB else -60
    if LLA + .25 > t > LLA: taza.location.z = -.14
    al = t > LLA; q = max(0, math.sin(t * 6.5)) if al else 0; [setattr(l.data, "energy", 160 * q) for l in lro]; [setattr(o, "scale", (.6 + .5 * q,) * 3) for o in rojo]; elige(sc1, "x_cam" if t > Z[1] - .1 else "x_p1"); [setattr(l.data, "energy", e * (1 if t < LLA else .72)) for l, e in zip(lN, (520, 330, 330))]; abN(t, TQ, TQ + .16, 1e9, (-2.05, 2.2, 5.3), (2.05, 2.2, 5.3), TQ + .8)
DECORADOS["N"] = (N_, actN, ("#8fa8e8", .3))

# ================= X. Fuera, en el espacio =================
X_ = vac((200, 0, 0)); fon(X_, col="#04061a", em=1, y=60, w=200, h=200, z=10); ee = estrellas(X_, 260, 34, (-22, 36), (30, 56), 6); tie = mundo(15, (13, 44, -6), matimg("x_tierra", .7, .35), X_); tie.rotation_euler = (R(20), R(-14), R(40)); atm = mundo(15.35, (13, 44.7, -6), mat("#5fb0ff", .9, 0, .9), X_)
cas = vac((0, 3.2, 0), X_); cil(7, 26, (0, 5.4, 3), matimg("x_chapa", .35, 0, False, (6, 4)), cas, (0, 90, 0), v=64); e2 = vac((0, -1.75, 3.4), cas); cil(2.3, .5, (0, 0, 0), mat("#6d7690", .3, .5), e2, (90, 0, 0), v=48); cil(1.95, .5, (0, -.12, 0), mat("#c9d0e0", .28, .4), e2, (90, 0, 0), v=48); cil(.8, .56, (0, -.16, .5), mat("#ffb52e", .3, .3), e2, (90, 0, 0), v=40); cil(.64, .6, (0, -.17, .5), mat("#ffe9b0", .3, 0, 1.6), e2, (90, 0, 0), v=40); [caja((.5, .2, 9), (x, -1.2, 3), mat("#ff8a3c", .4), cas, .06) for x in (-4.4, 4.4)]
xR = Pj("alba", X_, (0, -1.0, 1.4), 0); casco(xR, nombre="x_alba"); xR.voz = "R"; o2 = vac((1.35, -1.75, 3.0), X_); caja((1.2, .12, 1.9), (0, .1, 0), mat("#10131c", .3), o2, .08); letra("O2", .42, mat("#8fe8ff", .4, 0, 1.6), o2, (0, 0, .62), .02, .01); caja((.62, .06, 1.02), (0, 0, -.2), mat("#2b3148", .5), o2, .05); niv = caja((.5, .08, 1.0), (0, -.03, -.2), mat("#ff4050", .3, 0, 1.8), o2, .03)
xR.poses = [(-9, "flota", 0), (NOM, "saluda", .3), (Z[2], "explica", 0), (Z[2] + 1.6, "manos_arriba", .3), (Z[7], "flota", 0), (Z[7] + 1.0, "triste", .7)]; xR.emos = [(-9, "nervio", 0), (Z[2], "pena", 0), (Z[7], "pena", 0), (Z[7] + 1.0, "sueno", .6)]; xR.giros = [(-9, 172, 0), (TRA + .1, 172, 0), (TRA + .55, 0, .5)]; xR.mira = [(-9, (0, 0), 0)]; xR.sitio = [(-9, (0, -.2, 1.5), 0), (Z[2], (0, -1.0, 1.4), 0)]
nv, fu = nave(X_, "#e9e9ef", "#ff8a3c"); nv.scale = (1.05,) * 3; xM = Pj("alba", X_, (0, -1, 0), 0, .62); casco(xM); xM.poses = [(-9, "triste", 0), (TB, "saluda", .3)]; xM.emos = [(-9, "pena", 0)]; est2 = [caja((.05, 5, .05), (rn.uniform(-9, 9), rn.uniform(4, 24), rn.uniform(-4, 14)), mat("#bfe0ff", .3, 0, 4), X_, 0) for _ in range(34)]
luz("AREA", (-7, -8, 9), 1500, "#fff0dc", 4, X_, (0, 0, 3)); luz("AREA", (6, -6, 3), 620, "#7fb0ff", 4, X_, (0, 0, 3)); luz("AREA", (3, 3, 10), 700, "#9fd0ff", 3, X_, (0, 0, 3))
def actX(t):
    b = TB <= t < TQ; xR.pon(t); fl = .16 * math.sin(t * 1.3); xR.raiz.location.z += fl; xR.raiz.rotation_euler = (R(5 * math.sin(t * .9)), R(6 * math.sin(t * .7)), xR.raiz.rotation_euler[2]); xM.pon(t); ver(o2, Z[7] <= t < TA)
    if Z[7] <= t < TA: u = cl((t - Z[7]) / (TA - Z[7])); niv.scale = (1, 1, max(.03, .4 * (1 - u))); niv.location.z = -.7 + .5 * max(.03, .4 * (1 - u)); o2.location.z = 3.0 + .05 * math.sin(t * 2); xR.raiz.location.x = -.62
    cas.location.z = -80 if b else 0; [setattr(o, "hide_render", not b) for o in est2 + hijos_(nv) + hijos_(xM.raiz)]; 
    if b: k = t - TB; xR.raiz.location.z = -80; nv.location = (.3 + .5 * k, 2.5 - .8 * k, 3.6 + .75 * k); nv.rotation_euler = (R(-12), R(10 + 4 * math.sin(t * 3)), R(24)); xM.raiz.location = (-1.7 - .1 * k, 3.6 + 1.6 * k, 1.6 - .1 * k); xM.raiz.rotation_euler = (R(8 * math.sin(t)), R(16 * math.sin(t * .8)), 0); [setattr(o, "scale", (1, 2.4 + .9 * math.sin(t * 40 + i), 1)) for i, o in enumerate(fu)]; [setattr(o.location, "y", o["y1"] + 14 - ((t * 26 + i * 3) % 40)) for i, o in enumerate(est2)]
def hijos_(o): return [q for h in [o] + list(o.children_recursive) for q in [h] if q.type in ("MESH", "LIGHT")]
for _o in est2: _o["y1"] = _o.location.y
DECORADOS["X"] = (X_, actX, ("#4a5aa8", .16))

# ================= H. La base, en la Tierra =================
H_ = hab(400, "#22345e", "suelo_osc", 13, 10, 17, "#ffb52e", luces=dict(e=(470, 360, 300), c=("#ffe0b8", "#7fb0ff", "#8fd0ff"))); [(caja((3.5, .2, 2.1), (x, 4.86, z), mat("#10131c", .3), H_, .06), plano(3.3, 1.86, (x, 4.74, z), matimg(n, .3, 1.2), H_)) for x, z, n in ((-3.7, 5.9, "x_p1"), (0, 5.9, "x_p2"), (3.7, 5.9, "x_p1"))]; caja((7, .16, 1.4), (0, 4.8, 8.0), mat("#12204a", .4), H_, .06); plano(6.7, 1.3, (0, 4.7, 8.0), matimg("x_base", .4, .7), H_); mesa(H_, (0, -1.3, 0), 6.4, 1.6, 1.7); [monitor(H_, (x, -1.0, 1.78), ["x_p2"], gi, .8, False) for x, gi in ((-2.3, 24), (2.4, -24))]; mi = vac((.0, -1.7, 1.79), H_); cil(.22, .08, (0, 0, .04), mat("#2b2d3a", .3), mi); cil(.03, .7, (0, .0, .4), mat("#2b2d3a", .3), mi); bola(.13, (0, -.02, .8), mat("#ff5a5a", .5), mi)
hJ = Pj("ctrl", H_, (-.5, .6, .1), 0); hJ.voz = "J"; auricular(hJ, "#2b2d3a"); hA = Pj("albac", H_, (1.55, 2.4, 0), 0); ta2 = vac((0, -.26, -.14), hA.mano["d"]); cil(.18, .36, (0, 0, .05), mat("#ffffff", .3), ta2); vh = vapor(H_, (2.0, 1.2, 3.7), 5, .5, .8); fe = letrero(H_, "x_hace", 2.0, 1.2, "#d6283c")
hJ.poses = [(-9, "sent_explica", 0), (VOL, "sent_mano", .25), (ABA, "sent_explica", .25)]; hJ.emos = [(-9, "nervio", 0), (VOL, "serio", .2)]; hJ.mira = [(-9, (0, 0), 0), (VOL, (.95, .1), .2), (ABA + .5, (0, 0), .25)]; hA.poses = [(-9, "movil", 0), (VOL + .35, "saluda", .3)]; hA.emos = [(-9, "feliz", 0)]; hA.mira = [(-9, (-.2, 0), 0)]
def actH(t): hJ.pon(t); hA.pon(t); vh(t, t >= VOL - .3); hA.raiz.location.z += 0 if t >= VOL - .25 else -60; pop(fe, t, ABA, Z[6], (-.7, .6, 5.65), .8, -6, True)
DECORADOS["H"] = (H_, actH, ("#8fb0ff", .32))

PLANOS = [
 (0, LLA, "N", cam((-.9, -7.2, 3.6), (-.3, -6.2, 3.5), (.1, .4, 3.1), (.1, .4, 3.2), 32, 33, 3)),
 (LLA, LLA + .75, "N", cam((.2, .5, 3.9), (0, 1.0, 3.8), (0, 4.6, 3.7), (0, 4.6, 3.7), 27, 28, 3.4)),
 (LLA + .75, Z[1], "N", cam((1.8, -6.6, 3.4), (1.4, -6.0, 3.3), (.1, .6, 3.2), (.1, .6, 3.2), 31, 32, 3)),
 (Z[1], TRA, "N", cam((1.4, -3.6, 3.9), (.7, -2.8, 3.9), (-2.0, 1.4, 3.5), (-2.1, 1.6, 3.6), 30, 31, 3)),
 (TRA, NOM, "X", cam((2.2, -8.8, 4.6), (1.2, -7.4, 4.3), (0, 0, 3.9), (0, -.4, 3.8), 31, 32, 4)),
 (NOM, Z[2], "X", cam((.4, -5.4, 3.9), (.1, -4.4, 3.8), (0, -.6, 3.85), (0, -.6, 3.75), 33, 37, 2.6)),
 (Z[2], Z[3], "X", cam((-.7, -5.2, 4.2), (-.2, -4.3, 4.2), (0, -1, 4.15), (0, -1, 4.2), 33, 36, 2.2)),
 (Z[3], Z[4], "N", cam((.5, -4.6, 3.0), (.15, -3.8, 3.0), (0, -.4, 3.0), (0, -.4, 3.05), 34, 37, 1.7)),
 (Z[4], Z[5], "N", cam((-2.4, -5.4, 3.7), (-1.8, -5.0, 3.6), (-.3, -.2, 3.1), (-.3, -.2, 3.1), 31, 33, 2.4)),
 (Z[5], VOL, "H", cam((-.2, -5.4, 3.4), (-.4, -4.6, 3.3), (-.45, .6, 3.0), (-.5, .6, 3.05), 33, 35, 2.2)),
 (VOL, Z[6], "H", cam((.6, -7.4, 3.9), (.4, -6.6, 3.8), (.5, 1.2, 3.3), (.5, 1.2, 3.35), 31, 32, 4)),
 (Z[6], Z[7], "N", cam((-.4, -4.2, 3.4), (0, -3.2, 3.2), (0, -.4, 2.95), (0, -.4, 3.05), 33, 37, 1.7)),
 (Z[7], TA, "X", cam((.4, -8.4, 3.9), (.2, -7.4, 3.8), (.12, -1, 3.4), (.12, -1, 3.4), 32, 33, 3)),
 (TA, TB, "N", cam((2.2, -5.0, 4.0), (1.5, -4.0, 3.8), (-.2, 2.2, 3.3), (-.1, 2.0, 3.3), 30, 31, 3.4)),
 (TB, TQ, "X", cam((0, -11.6, 3.0), (.2, -11.0, 3.2), (.0, 2, 3.6), (.3, 2, 4.0), 30, 30, 5)),
 (TQ, FIN + 9, "N", cam((.3, -7.6, 3.6), (0, -6.9, 3.5), (0, .4, 3.4), (0, .4, 3.4), 30, 31, 3.4)),
]
