# Hades: un juego se cuela en un premio de libros. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["dev"] = dict(ropa="#ff7a3c", ropa2="#d95f26", pant="#2b3350", pelo="#3b2416", piel="#e8b48a", zap="#ffffff", capucha=1, corte="revuelto")
TIPO["jurado"] = dict(ropa="#5a2f7d", ropa2="#472463", pant="#23202f", pelo="#d7d9e0", piel="#f2c79b", zap="#1a1420", corbata="#ffd23f", barba="#d7d9e0", gafas2=1, corte="lado", ancho=1.15)
TIPO["heroe"] = dict(ropa="#2f8fd6", ropa2="#1f6ba6", pant="#5b3a28", pelo="#e0a83f", piel="#f4cfa8", zap="#8a5534", corte="corto", capucha=1)
TIPO["portero"] = dict(ropa="#7a2136", ropa2="#5c1828", pant="#2a1420", pelo="#2b2333", piel="#b9c4e0", zap="#1a1018", corbata="#ffd23f", barba="#2b2333", corte="lado", ancho=1.35)
TIPO["vieja"] = dict(ropa="#3f7d6a", ropa2="#2f6152", pant="#22303a", pelo="#e6e6ee", piel="#a9d6c0", zap="#1a2018", gafas2=1, corte="melena")
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14 = (CORTE(i) for i in range(1, 15))
LIBC = ["#b5342f", "#2f6fb0", "#2f8f5b", "#c98a1e", "#7a4aa8", "#1f7d86", "#a8466f"]
def libro(p, pos, s=1.0, c="#b5342f", giro=0, emo=0):   # libro vivo, con cara y bracitos
    v = vac(pos, p, (0, 0, giro)); v.scale = (s,) * 3; b = vac((0, 0, 0), v); caja((1.7, .16, 2.3), (0, -.32, 1.3), mat(c, .45), b, .06); caja((1.7, .16, 2.3), (0, .32, 1.3), mat(c, .45), b, .06); caja((.18, .76, 2.3), (-.82, 0, 1.3), mat(c, .45), b, .07); caja((1.56, .5, 2.12), (.03, 0, 1.3), mat("#f6ecd2", .8), b, .02)
    [caja((1.72, .02, .1), (0, -.41, z), mat("#ffd23f", .25, .8), b, .01) for z in (.4, 2.22)]; e = ojos(b, 1.15, "#2a1a12", emo); e.v.location = (0, -.43, 1.6); caja((.36, .05, .08), (0, -.43, 1.12), mat("#2a1a12", .6), b, .03); [caja((.24, .4, .2), (x, -.1, .1), mat("#2a1a12", .5), v, .08) for x in (-.4, .4)]
    br = [vac((x * .86, -.1, 1.3), b) for x in (-1, 1)]; [caja((.18, .18, .7), (x * .14, 0, -.28), mat(c, .5), h, .08, (0, -x * 18, 0)) for x, h in zip((-1, 1), br)]
    return v, b, e, br
def mueve(L, t, i, brazos=0, mx=0, salto=0):
    v, b, e, br = L; k = abs(math.sin(t * 4.2 + i * 1.3)) if salto else 0; b.location.z = salto * k; b.rotation_euler = (0, R(4 * math.sin(t * 2.4 + i)), R(5 * math.sin(t * 1.7 + i))); e(t, mx, .1, i * .7)
    for x, h in zip((-1, 1), br): h.rotation_euler = (0, R(-x * (brazos + (14 * math.sin(t * 9 + i) if brazos > 60 else 0))), 0)
def trofeo(p, pos, s=1.0):
    v = vac(pos, p); v.scale = (s,) * 3; o = mat("#ffc62b", .15, 1); caja((.9, .9, .24), (0, 0, .12), mat("#2a1a2e", .3), v, .06); cil(.2, .5, (0, 0, .48), o, v, r2=.12); caja((.9, .22, 1.1), (0, 0, 1.25), o, v, .06); bola(.24, (0, 0, 2.05), o, v); return v

# ================= A. La gala =================
A = vac((0, 0, 0)); caja((22, 12, .5), (0, 2, -.25), matimg("suelo_osc", .25, 0, False, (3, 2)), A, .05); caja((22, .4, 18), (0, 8.2, 9), mat("#3a0f24", .9), A, 0); [cil(.42, 17, (x * .78, 7.6 + .3 * (x % 2), 8.6), mat("#a3182f" if x % 2 else "#86122a", .75), A, v=16, bev=0) for x in range(-13, 14)]; caja((22, 1.0, 1.6), (0, 6.9, 14.6), mat("#ffc62b", .3, .7), A, .2)
le = vac((0, 6.2, 8.2), A); caja((7.4, .3, 1.9), (0, .2, 0), mat("#ffc62b", .3, .8), le, .1); plano(7.0, 1.6, (0, 0, 0), matimg("x_libros", .4, .7), le); foco = [luz("SPOT", (x, -5, 15), 2600, c, .4, A, (x * .15, 1, 1.5), 26) for x, c in ((-7, "#ffe9b8"), (7, "#ffd0e6"))]
pub = [libro(A, (x, -5.2 + .5 * (k % 2), -2.1), 1.05, LIBC[k % 7], 180) for k, x in enumerate((-3.6, -1.75, 0, 1.75, 3.6))]
aH = Pj("dev", A, (0, 1.6, 0), 0); aJ = Pj("jurado", A, (-2.6, 1.8, 0), 14); aL = [libro(A, (x, 2.9, 0), 1.25, c, g) for x, c, g in ((-3.5, "#2f6fb0", 16), (3.4, "#2f8f5b", -16), (-1.9, "#7a4aa8", 8), (1.9, "#b5342f", -8))]
aT = trofeo(aH.mano["d"], (0, -.1, .1), .6); aT.rotation_euler = (R(180), 0, 0); man = vac((0, -.3, -.12), aH.mano["i"]); caja((.9, .24, .46), (0, 0, 0), mat("#23252f", .3), man, .12); [bola(.07, (x, -.13, .06), mat(c, .3, 0, 2), man) for x, c in ((.24, "#ff4d4d"), (.34, "#4dff88"), (-.28, "#3fa7ff"))]
sob = letrero(A, "x_gana", 3.0, 1.73, "#c79a3a"); fij = letrero(A, "x_fija", 3.6, 1.44); ju = juego(A, 3.5); cf = confeti(A, (-5, 5), (-3, 3), 110, 11); tres(A, (0, 1.5, 2.4), (700, 420, 520), ("#ffe3bd", "#ff9ac0", "#ffb060"), 1.3); GAN = kw(11, "hades"); ABR = kw(11, "abren"); FIJ = kw(13, "fija", -.15); LT = T14 + .25
aH.voz = "H"; aJ.voz = "J"; aH.poses = [(-9, "triunfo", 0), (T11, "susurra", 0), (GAN, "manos_arriba", .15), (GAN + .7, "triunfo", .25), (T12, "triunfo", 0)]; aH.emos = [(-9, "feliz", 0), (T11, "nervio", 0), (GAN, "susto", .05), (GAN + .6, "feliz", .15)]; aH.salta = [(.3 + k * .72, .55, .42) for k in range(6)] + [(GAN + .5 + k * .7, .6, .42) for k in range(12)]; aH.mira = [(-9, (0, .1), 0), (T11, (-.8, .1), 0), (GAN, (0, .1), 0)]
aH.sitio = [(-9, (0, 1.4, 0), 0), (T11, (1.9, 1.4, 0), 0)]; aJ.poses = [(-9, "manos_arriba", 0), (T11, "ofrece", 0), (GAN, "manos_arriba", .2), (T12, "explica", 0), (T13, "ofrece", 0), (FIJ, "golpe", .12)]; aJ.emos = [(-9, "susto", 0), (T11, "serio", 0), (GAN, "susto", .1), (T12, "pillo", .2), (T13, "feliz", 0)]; aJ.mira = [(-9, (.7, 0), 0), (T11, (.3, -.2), 0), (T12, (.6, .05), 0), (T13, (.2, .1), 0)]; aJ.sitio = [(-9, (-2.5, 1.7, 0), 0), (T11, (-.6, 1.6, 0), 0), (T12, (-.4, .8, 0), 0), (T13, (-1.4, 1.2, 0), 0)]; aJ.salta = [(FIJ - .1, .4, .3)]
def actA(t):
    aH.pon(t); aJ.pon(t); fin = t >= T14; g = GAN <= t < T13 or fin or t < T1; ver(aT, t < T1 or GAN + .6 <= t); ver(man, t < T1); [mueve(q, t, i, 150 if (GAN <= t < T13 or fin) else 10, 0, .35 if (GAN <= t or t < T1) else 0) for i, q in enumerate(pub)]; [mueve(q, t, i + 5, 150 if (GAN <= t) else 40, (.8 if i % 2 else -.8) * (-1 if i % 2 else 1) * .6, .5 if GAN <= t else .12) for i, q in enumerate(aL)]
    if T11 <= t < T12: aH.raiz.location.x += .0
    if T12 <= t < T14: aH.raiz.location.z = -60 if t < T13 else aH.raiz.location.z
    if fin: aJ.raiz.location.z = -60; aH.raiz.location.z = -60
    pop(sob, t, ABR + .5, T12, (-.2, -.4, 5.7), 1.0 if t < GAN else 1.2, -4); pop(fij, t, FIJ, T14, (.4, -.6, 5.6), 1.1, -6, True); ju(t, LT, 1e9, (0, -1.6, .1), 1.12); cf(t, GAN if t < T13 else LT, T12 + 2 if t < T13 else 1e9)
    for i, l in enumerate(foco): l.rotation_euler.y += 0; l.data.energy = 2600 * (.8 + .2 * math.sin(t * 6 + i * 3))
DECORADOS["A"] = (A, actA, ("#c08aff", .26))

# ================= L. La biblioteca =================
L = hab(200, "#4b2c23", "suelo_osc", 15, 11, 17, "#c79a3a", luces=dict(e=(640, 340, 260), c=("#ffd9a0", "#8fa6ff", "#ffb060")))
for s in range(5):
    z = .5 + s * 2.5; caja((14, 1.0, .2), (0, 4.9, z), mat("#7a4a2a", .5), L, .04)
    x = -6.8
    while x < 6.7: w = rn.uniform(.24, .5); h = rn.uniform(1.4, 2.1); caja((w, .8, h), (x + w / 2, 4.8, z + .1 + h / 2), mat(rn.choice(LIBC + ["#e8dcc0", "#2d3250"]), .6), L, .03, (0, rn.choice((0, 0, 0, 5)), 0), seg=1); x += w + .03
[caja((.3, 1.1, 12.8), (x, 4.9, 6.4), mat("#5c3620", .5), L, .05) for x in (-7, -2.4, 2.4, 7)]; cil(3.8, .05, (0, 0, .03), mat("#8a2136", .95), L, v=64); cil(3.2, .06, (0, 0, .035), mat("#c79a3a", .95), L, v=64); cil(2.9, .07, (0, 0, .04), mat("#8a2136", .95), L, v=64)
lb = [libro(L, (x, y, 0), s, c, g) for x, y, s, c, g in ((-2.5, .7, 1.25, "#2f6fb0", 14), (0, 1.3, 1.45, "#b5342f", 0), (2.5, .7, 1.25, "#2f8f5b", -14))]; ca = letrero(L, "x_1953", 1.9, 1.9); nh = letrero(L, "x_nh", 3.8, 1.4); lJ = Pj("jurado", L, (0, .1, 0), 0); lJ.voz = "J"; lT = trofeo(L, (0, -1.2, 0), .9)
mando = vac((0, 0, 0), L); caja((1.9, .5, 1.0), (0, 0, .9), mat("#2b2d3a", .3), mando, .24); [caja((.6, .5, .9), (x, 0, .5), mat("#2b2d3a", .3), mando, .22, (0, x * 14, 0)) for x in (-.8, .8)]; me = ojos(mando, .9); me.v.location = (0, -.3, 1.05); [bola(.09, (x, -.27, .62), mat(c, .3, 0, 2), mando) for x, c in ((.7, "#ff4d4d"), (.9, "#4dff88"), (-.8, "#3fa7ff"))]; NHA = kw(2, "ni", -.15); VID = kw(2, "videojuegos")
lJ.poses = [(-9, "cruza", 0), (T3 + 1.6, "senala", .25)]; lJ.emos = [(-9, "serio", 0), (T3 + 1.6, "enfado", .2)]; lJ.mira = [(-9, (0, 0), 0), (T3 + 1.5, (.2, -.1), .2)]
def actL(t):
    lJ.pon(t); lJ.raiz.location.z = 0 if t >= T3 else -60; [mueve(q, t, i, 130 if t < T2 else 25, (.6, 0, -.6)[i], .3 if t < T2 else .06) for i, q in enumerate(lb)]; ver(lT, t < T2); pop(ca, t, T1 + 2.6, T2, (2.1, -.6, 5.0), 1, 6)
    for i, q in enumerate(lb): q[0].location.x = (-2.5, 0, 2.5)[i] * (1 if t < T3 else 1.35)
    if T2 <= t: x = 5.5 - 5.2 * out((t - VID) / .5) if t < NHA else .3 + 6 * su((t - NHA - .12) / .45); mando.location = (x, -1.5, .1 + .3 * abs(math.sin(t * 9))) if VID < t < NHA + .7 else (0, 0, -60); mando.rotation_euler = (0, R(0 if t < NHA else 300 * su((t - NHA) / .6)), 0); me(t, -.6, 0)
    else: mando.location.z = -60
    pop(nh, t, NHA, T3, (0, -1.0, 4.9), .92, -7, True)
DECORADOS["L"] = (L, actL, ("#ffcf9a", .3))

# ================= G. Los gigantes y el pequeño =================
Gz = vac((400, 0, 0)); fon(Gz, col="#5a4fe0", em=.55); caja((40, 26, .4), (0, 6, -.2), mat("#8f7dff", .5), Gz, 0); [cil(r, .3, (0, 3.4, z), mat(c, .5), Gz, v=64) for r, z, c in ((6.4, .1, "#ffd23f"), (5.8, .3, "#7a4aa8"))]; [caja((.5, .5, 17), (x, 12, 8), mat("#ffd23f", .4, .3), Gz, .1) for x in (-7, -3.5, 3.5, 7)]
pu = vac((0, 9.5, 0), Gz); caja((6.6, .5, 11), (0, .3, 5.5), mat("#2a1a4e", .5), pu, .1); caja((5.4, .2, 9.6), (0, 0, 4.8), mat("#fff3c8", .4, 0, 2.2), pu, .05); hj = [caja((2.7, .3, 9.6), (x, -.25, 4.8), mat("#1f7d5c", .45), vac((s * 2.7, 0, 0), pu), .06) for x, s in ((1.35, -1), (-1.35, 1))]; lj = vac((0, -.7, 11.6), pu); caja((5.6, .3, 1.7), (0, .2, 0), mat("#ffffff", .4), lj, .1); plano(5.3, 1.53, (0, 0, 0), matimg("x_juegos", .4, .8), lj)
gi = [Pj(k, Gz, (x, 5.0, .4), g, 2.0) for k, x, g in (("fan3", -3.7, 14), ("fan1", 0, 0), ("fan4", 3.7, -14))]; pe = Pj("dev", Gz, (0, .6, .0), 0, .82); ca2 = letrero(Gz, "x_2021", 1.8, 1.8); tres(Gz, (0, 4, 4), (1900, 1100, 900), ("#fff0d2", "#a9b8ff", "#ff9ad0"), 1.7); PEQ = kw(5, "uno", -.15)
[q.__setattr__("poses", [(-9, "enfado", 0), (T5, ("triunfo", "cruza", "triunfo")[i], 0), (PEQ, "cruza", .3)]) for i, q in enumerate(gi)]; [q.__setattr__("emos", [(-9, "feliz", 0), (T5, "enfado", 0), (PEQ, "pillo", .2)]) for q in gi]; [q.__setattr__("mira", [(-9, (0, 0), 0), (PEQ + .2, ((.5, -1.4), (0, -1.6), (-.5, -1.4))[i], .25)]) for i, q in enumerate(gi)]
[q.__setattr__("sitio", [(-9, (q.base.x * .55, 9.6, .4), 0), (T4 + 1.7, tuple(q.base), 1.7)]) for q in gi]; [q.__setattr__("anda", [(T4 + 1.6, T4 + 3.4, 2.6)]) for q in gi]; [q.salta.extend([(T5 + .1 + i * .3, .5, .4)]) for i, q in enumerate(gi)]; pe.poses = [(-9, "pie", 0), (PEQ + .9, "ofrece", .3)]; pe.emos = [(-9, "nervio", 0), (PEQ + .9, "feliz", .2)]; pe.sitio = [(-9, (4.6, -.6, .0), 0), (PEQ, (0, -.6, 0), .9)]; pe.anda = [(PEQ, PEQ + .95, 5)]; pe.giros = [(-9, -70, 0), (PEQ + .85, 0, .2)]; pe.mira = [(-9, (0, .3), 0)]
def actG(t):
    [q.pon(t) for q in gi]; pe.pon(t); a = 105 * out((t - T4 - .9) / .9); hj[0].parent.rotation_euler = (0, 0, R(-a)); hj[1].parent.rotation_euler = (0, 0, R(a)); pop(ca2, t, T4 + .1, T5, (2.5, -1.4, 6.4), 1.05, 7)
    if t < T4 + 1.4: [setattr(q.raiz.location, "z", -60) for q in gi]
    if t < PEQ - .02: pe.raiz.location.z = -60
DECORADOS["G"] = (Gz, actG, ("#b8a9ff", .4))

# ================= I. El inframundo =================
I = vac((600, 0, 0)); fon(I, col="#3a0a1e", em=.5); lava = caja((60, 60, .2), (0, 14, -1.2), mat("#ff5a1e", .5, 0, 2.6), I, 0); [caja((rn.uniform(3, 6), rn.uniform(3, 6), 1.2), (x, y, -.62), mat("#3b2436", .8), I, .25, (0, 0, rn.uniform(-20, 20))) for x in range(-12, 13, 5) for y in (10, 16, 22)]; caja((9.6, 9.6, 1.4), (0, .6, -.7), mat("#4d3048", .75), I, .3); [caja((1.5, 1.5, .06), (x * 1.7, y * 1.7 + .6, .02), mat("#5e3c58" if (x + y) % 2 else "#432a40", .7), I, .04, seg=1) for x in range(-2, 3) for y in range(-2, 3)]
for x in (-4.6, 4.6):
    for y in (4.4, 9.5): cil(.7, 13, (x * (1 + .2 * (y > 5)), y, 5.6), mat("#6b4766", .7), I, v=10, bev=0); caja((1.9, 1.9, .5), (x * (1 + .2 * (y > 5)), y, .2), mat("#7d5678", .7), I, .1)
bur = [(bola(.3, (0, 0, 0), mat("#ffb03f", .3, 0, 5), I), rn.uniform(-8, 8), rn.uniform(5, 16), rn.random(), rn.uniform(.4, 1)) for _ in range(26)]; chs = [(bola(.05, (0, 0, 0), mat("#ffc36b", .3, 0, 10), I), rn.uniform(-6, 6), rn.uniform(-3, 8), rn.random()) for _ in range(60)]
iH = Pj("heroe", I, (-1.7, -.3, 0), 30); esp = vac((0, -.2, -.1), iH.mano["d"], (90, 0, 0)); caja((.22, .1, 1.9), (0, 0, 1.0), mat("#d9e4f2", .15, .9), esp, .04); caja((.7, .16, .16), (0, 0, .1), mat("#ffc62b", .2, .9), esp, .05)
bic = vac((2.0, 1.4, 0), I, (0, 0, -24)); caja((3.0, 2.4, 2.7), (0, 0, 1.75), mat("#7d1f4a", .6), bic, .7, seg=5); [cil(.26, 1.2, (x * 1.0, -.1, 3.5), mat("#ffe6c4", .4), bic, (0, x * 26, 0), r2=.02, bev=0) for x in (-1, 1)]; be = ojos(bic, 1.8, "#2a0a18", 26); be.v.location = (0, -1.2, 2.2); caja((1.5, .2, .5), (0, -1.16, 1.15), mat("#2a0a18", .6), bic, .16); [caja((.22, .16, .3), (-.5 + k * .34, -1.26, 1.3), mat("#fff6e0", .3), bic, .06) for k in range(4)]; [caja((.8, .9, .6), (x, -.3, .3), mat("#5c1535", .6), bic, .22) for x in (-.8, .8)]; bbr = [vac((x * 1.6, -.4, 2.2), bic) for x in (-1, 1)]; [caja((.7, .7, 1.7), (0, -.1, -.6), mat("#7d1f4a", .6), h, .28) for h in bbr]
pf = humo(I, 18, "#e8b8ff", .42, .3); inl = [letrero(I, f"x_in{k}", 3.4, .91, "#ff9a5e") for k in range(3)]; tres(I, (0, .6, 2), (560, 620, 760), ("#ffb27a", "#a45cff", "#ff5a1e"), 1.1); luz("AREA", (0, 7, .6), 900, "#ff6a2a", 7, I, (0, 0, 3)); ML = T6 + (T7 - T6) * .42; GO = [T6 + .95, ML + .45, ML + 1.15, ML + 1.8]
iH.poses = [(-9, "apunta", 0)] + [z for g in GO for z in ((g - .5, "golpe_arriba", .15), (g - .16, "golpe", .1))] ; iH.emos = [(-9, "enfado", 0)] + [z for g in GO for z in ((g - .5, "enfado", 0), (g - .04, "susto", .04))]; iH.mira = [(-9, (.5, .3), 0)]
def actI(t):
    iH.pon(t); k = next((i for i in range(len(GO)) if t < GO[i] + .32), len(GO) - 1); g = GO[k]; hit = g < t; ver(iH.raiz, True)
    if hit: iH.raiz.location.z = -60
    pf(t, max([q for q in GO if q <= t] or [-9]), (-1.6, -.4, 1.8), 1.7, .5); w = su((t - g + .42) / .3) - su((t - g - .02) / .25); bbr[1].rotation_euler = (R(-150 * w), 0, 0); bbr[0].rotation_euler = (R(-20 - 90 * w), 0, 0); bic.rotation_euler = (R(-6 + 20 * w), 0, R(-34 - 10 * w)); bic.location = (2.0 - .7 * w, 1.4 - .6 * w, .08 * abs(math.sin(t * 5))); be(t, -.7, -.3)
    n = 0 if t < GO[0] + .32 else 1 if t < GO[2] else 2; [pop(o, t, (T6, GO[0] + .32, GO[2])[i], (GO[0] + .32, GO[2], T7)[i], (0, -1.4, 5.4), 1.05, -4) for i, o in enumerate(inl)]
    for o, x, y, q, v in bur: u = (t * v + q) % 1; o.location = (x, y, -1.3 + .5 * math.sin(u * math.pi)); o.scale = (max(.01, math.sin(u * math.pi)) * 1.4,) * 3
    for o, x, y, q in chs: u = (t * .35 + q) % 1; o.location = (x + math.sin(t * 2 + q * 9) * .4, y, -1 + 9 * u)
DECORADOS["I"] = (I, actI, ("#ff7a9a", .24))

# ================= H. La casa, a la que siempre vuelves =================
Hz = hab(800, "#35264f", "suelo_osc", 14, 10.6, 17, "#c79a3a", luces=dict(e=(560, 420, 300), c=("#ffb880", "#8a7bff", "#ff7ac0"))); caja((4.6, .8, 5.2), (0, 4.9, 2.6), mat("#5a4a70", .6), Hz, .14); caja((3.0, .5, 3.0), (0, 4.62, 1.7), mat("#120a1c", .9), Hz, .1); caja((5.2, 1.0, .4), (0, 4.8, 5.3), mat("#c79a3a", .3, .7), Hz, .08); fue = [(cil(.34, 1.5, (0, 0, 0), mat(c, .4, 0, 2.2), Hz, r2=.03, bev=0), x) for x, c in ((-.8, "#ff7a1e"), (-.3, "#ffb03f"), (.2, "#ff5a1e"), (.7, "#ffb03f"), (0, "#ffe27a"))]; lf = luz("POINT", (0, 3.6, 1.8), 200, "#ff8a3a", .5, Hz)
[(cil(.5, 12, (x, 4.7, 6), mat("#5a4a80", .5), Hz, v=12, bev=0), caja((1.5, 1.2, .5), (x, 4.7, .3), mat("#c79a3a", .3, .7), Hz, .1)) for x in (-4.6, 4.6)]; cil(3.4, .05, (0, .2, .03), mat("#7a2150", .95), Hz, v=64); cil(2.9, .06, (0, .2, .035), mat("#c79a3a", .95), Hz, v=64); cil(2.7, .07, (0, .2, .04), mat("#7a2150", .95), Hz, v=64); [lampara(Hz, (x, 4.2, 5.5), "#9f7bff", 60) for x in (-1.9, 1.9)]
hH = Pj("heroe", Hz, (-1.35, .1, 0), 16); hP = Pj("portero", Hz, (1.35, .3, 0), -14, 1.06); hV = Pj("vieja", Hz, (-3.1, 1.2, 0), 26, .95); hG = libro(Hz, (3.4, 1.4, 0), 1.0, "#7a4aa8", -24); hH.voz = "H"; hP.voz = "J"; hpf = humo(Hz, 18, "#e8b8ff", .42, .3); CON = kw(9, "todos")
hH.poses = [(-9, "triste", 0), (T8 + .1, "cruza", .25), (T9, "triste", 0), (T9 + .9, "explica", .3)]; hH.emos = [(-9, "sueno", 0), (T8, "enfado", .1), (T9, "pena", 0), (T9 + 1, "susto", .15), (CON + .9, "feliz", .3)]; hH.mira = [(-9, (0, -.4), 0), (T8, (.0, 0), 0), (T9 + .8, (.7, .1), .2), (CON + .5, (-.7, .1), .25), (CON + 1.5, (.6, .1), .25)]
hP.poses = [(-9, "cruza", 0), (T9, "explica", 0)]; hP.emos = [(-9, "pillo", 0), (T9, "feliz", 0)]; hP.mira = [(-9, (-.6, 0), 0), (T8, (-.7, 0), 0)]; hV.poses = [(-9, "pie", 0), (CON, "susurra", .3), (CON + 1.2, "explica", .3)]; hV.emos = [(-9, "feliz", 0)]; hV.mira = [(-9, (.6, 0), 0)]; hH.sitio = [(-9, (-1.35, .1, 0), 0), (T9, (-.2, -.2, 0), 0)]; hP.sitio = [(-9, (1.35, .3, 0), 0), (T9, (2.0, .8, 0), 0)]; hV.sitio = [(-9, (-3.4, 1.4, 0), 0), (T9, (-2.6, .8, 0), 0), (CON, (-1.9, .5, 0), .4)]; hP.salta = [(CON + .5, .2, .3)]
def actH(t):
    [q.pon(t) for q in (hH, hP, hV)]; mueve(hG, t, 2, 120 if t > CON else 20, -.7, .25); hpf(t, T9 + .5 if t >= T9 else T7 - .12, (-.2 if t >= T9 else -1.35, -.4, 1.8), 1.8, .6)
    if T9 <= t < T9 + .55: hH.raiz.location.z = -60
    for i, (o, x) in enumerate(fue): h = 1 + .3 * math.sin(t * 13 + i * 2); o.location = (x, 4.4, .3 + .75 * h); o.scale = (1, 1, h)
    lf.data.energy = 220 + 60 * math.sin(t * 17) * math.sin(t * 7)
DECORADOS["H"] = (Hz, actH, ("#b39aff", .3))

# ================= B. El libro gigante: perder es pasar de página =================
B = hab(1000, "#6b2a3a", "suelo_osc", 18, 14, 19, "#c79a3a", luces=dict(e=(900, 520, 380), c=("#ffe0b0", "#a9a0ff", "#ffb060"), k=1.2)); mesa(B, (0, 2.6, -1.0), 13, 9, 1.8); bk = vac((0, 2.6, 3.0), B, (32, 0, 0)); caja((9.4, 7.2, .3), (0, 0, -.2), mat("#7a1f2e", .4), bk, .1); [caja((4.4, 6.5, .34), (x, 0, .05), mat("#efe2c0", .8), bk, .08) for x in (-2.25, 2.25)]; [plano(4.2, 6.2, (x, 0, .24), matimg(i, .7), bk, (0, 0, 0)) for x, i in ((-2.25, "x_p0"), (2.25, "x_p2"))]
hoja = vac((0, 0, .27), bk); plano(4.2, 6.2, (2.15, 0, .012), matimg("x_p1", .7), hoja, (0, 0, 0)); caja((4.2, 6.2, .02), (2.15, 0, 0), mat("#f6ecd2", .8), hoja, 0); plano(4.2, 6.2, (2.15, 0, -.014), matimg("x_p1", .7), hoja, (0, 180, 0)); bH = Pj("heroe", B, (1.9, -1.2, .82), 0, .6); PAS = kw(10, "pasar", -.05); bpf = humo(B, 14, "#e8b8ff", .3, .3); [libros(B, (x, 6.2, .8), 9, .3) for x in (-6, 3.2)]; lampara(B, (-5.4, 1.6, .85), "#ffb866", 220).scale = (2.2,) * 3
bH.poses = [(-9, "triste", 0), (PAS, "manos_arriba", .15), (PAS + .7, "triunfo", .2)]; bH.emos = [(-9, "pena", 0), (PAS, "susto", .1), (PAS + .7, "feliz", .1)]; bH.sitio = [(-9, (1.7, -1.3, .82), 0), (PAS, (-1.7, -1.3, .82), .75)]; bH.salta = [(PAS, 2.2, .75), (PAS + 1.1, .4, .35)]
def actB(t): bH.pon(t); u = su((t - PAS) / .75); hoja.rotation_euler = (0, R(-178 * u), 0); bpf(t, PAS + .72, (-1.7, -1.6, 1.2), 1.0, .4)
DECORADOS["B"] = (B, actB, ("#ffcf9a", .3))

NOV = kw(2, "novelas"); GIG = T4 + (T5 - T4) * .5
PLANOS = [
 (0, TT[0] + 2.0, "A", cam((-.6, -9.4, 3.2), (0, -7.6, 3.4), (0, 1.4, 3.5), (0, 1.4, 3.6), 30, 32, 4)),
 (TT[0] + 2.0, T1, "A", cam((1.8, -4.6, 2.7), (.8, -4.0, 3.0), (0, 1.4, 3.1), (0, 1.4, 3.3), 32, 34, 2.4)),
 (T1, T1 + 2.6, "L", cam((-2.2, -9.4, 3.4), (-.6, -8.4, 3.4), (0, 1, 3.4), (0, 1, 3.3), 30, 31, 4)),
 (T1 + 2.6, T2, "L", cam((1.2, -8.2, 3.0), (1.6, -7.2, 3.3), (1.0, .6, 3.4), (1.2, .6, 3.6), 31, 32, 3)),
 (T2, VID, "L", cam((-3.4, -5.6, 2.4), (3.0, -5.4, 2.6), (-2.2, .7, 2.3), (2.0, .7, 2.3), 33, 33, 2.4)),
 (VID, T3, "L", cam((0, -8.6, 3.0), (0, -7.6, 3.2), (0, 0, 3.0), (0, 0, 3.3), 32, 33, 3)),
 (T3, T3 + 1.6, "L", cam((-.8, -5.4, 3.0), (-.3, -4.4, 3.1), (0, .1, 2.9), (0, .1, 3.05), 33, 35, 2)),
 (T3 + 1.6, T4, "L", cam((1.8, -4.6, 2.5), (1.4, -4.0, 2.6), (.1, .1, 2.8), (.1, .1, 2.9), 32, 34, 2.2)),
 (T4, T5, "G", cam((0, -10.0, 3.2), (0, -12.4, 4.0), (0, 6, 5.6), (0, 6, 5.4), 30, 28, 6)),
 (T5, PEQ, "G", cam((-4.0, -7.4, 1.4), (-1.0, -8.6, 1.6), (0, 4.6, 5.2), (0, 4.6, 5.2), 27, 28, 5)),
 (PEQ, T6, "G", cam((1.0, -9.6, 1.5), (.4, -8.0, 1.6), (.2, 0, 3.6), (0, 0, 3.3), 30, 31, 5)),
 (T6, ML, "I", cam((-1.2, -10.0, 4.2), (-.4, -8.8, 3.8), (.2, .6, 2.9), (.2, .6, 3.0), 31, 32, 4)),
 (ML, T7, "I", cam((3.0, -7.6, 2.4), (-1.6, -8.2, 2.8), (.0, .4, 3.0), (.2, .4, 3.0), 31, 31, 3.4)),
 (T7, T8, "H", cam((-.4, -6.8, 3.2), (.5, -5.8, 3.2), (.4, .2, 3.0), (.7, .2, 3.05), 33, 34, 2.6)),
 (T8, T9, "H", cam((-1.0, -4.6, 3.0), (-1.2, -3.7, 3.05), (-1.3, .1, 2.8), (-1.3, .1, 2.9), 34, 36, 2)),
 (T9, CON, "H", cam((.4, -8.4, 3.8), (.0, -7.4, 3.6), (0, .6, 2.9), (0, .6, 2.9), 31, 32, 3.4)),
 (CON, T10, "H", cam((-2.0, -5.6, 2.8), (1.6, -5.4, 2.9), (-.6, .4, 2.8), (.4, .4, 2.8), 32, 32, 2.6)),
 (T10, T11, "B", cam((-1.6, -10.6, 6.6), (0, -9.4, 6.9), (0, .8, 3.0), (0, .9, 3.2), 32, 33, 5)),
 (T11, ABR + .4, "A", cam((-.8, -8.8, 3.0), (.2, -7.8, 3.0), (.5, 1.5, 3.2), (.5, 1.5, 3.3), 32, 33, 3)),
 (ABR + .4, GAN, "A", cam((2.2, -3.0, 3.0), (2.0, -2.4, 3.1), (1.8, 1.4, 2.9), (1.8, 1.4, 3.0), 35, 38, 1.8)),
 (GAN, T12, "A", cam((0, -9.6, 3.4), (0, -11.0, 3.8), (.3, 1.4, 4.0), (.2, 1.4, 4.2), 31, 30, 5)),
 (T12, T13, "A", cam((.8, -4.8, 3.0), (.3, -3.9, 3.05), (-.4, .8, 2.85), (-.4, .8, 2.95), 33, 35, 2)),
 (T13, T14, "A", cam((-.8, -8.8, 2.8), (.2, -8.0, 3.2), (.2, 1, 3.6), (.2, 1, 3.8), 32, 33, 3.4)),
 (T14, FIN + 9, "A", cam((0, -13.8, 3.0), (0, -12.6, 3.3), (0, 1, 3.0), (0, 1, 3.0), 33, 34, 4, out)),
]
