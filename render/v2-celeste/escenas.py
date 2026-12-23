# Celeste: cuatro días y una montaña. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["ami1"] = dict(ropa="#23b5a6", ropa2="#178d81", pant="#2b3350", pelo="#3b2416", piel="#f2c79b", zap="#ffffff", capucha=1, corte="revuelto")
TIPO["ami2"] = dict(ropa="#e8a33c", ropa2="#c4832a", pant="#3a3f4e", pelo="#8a5a33", piel="#f4cfa8", zap="#20222c", corte="corto", barba="#8a5a33", ancho=1.14)
TIPO["esca"] = dict(ropa="#ffb52e", ropa2="#d98f14", pant="#3b2f6e", pelo="#23314f", piel="#f2c79b", zap="#e23b45", corte="melena", capucha=1)
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15, T16 = (CORTE(i) for i in range(1, 17))
ROC = ["#5d6bb0", "#6f7cc4", "#4e5a9a", "#8390d4"]
def monte(p, r, h, n=9, roc=ROC, nieve="#ffffff", s=.5, sem=3):   # montaña de bloques
    v = vac((0, 0, 0), p); q = random.Random(sem)
    for k in range(n):
        z = h * k / n; w = r * (1 - k / n) ** .85 + .12 * r; m = max(3, int(7 - k * .45))
        for j in range(m): a = j * 6.283 / m + k * .7; t = w * .62; dz = h / n * 1.25; caja((w * .95, w * .95, dz), (math.cos(a) * t * .7, math.sin(a) * t * .7, z + dz / 2 + q.uniform(-.1, .1) * dz), mat(nieve if k >= n - 3 or (k > n * .45 and q.random() < .34) else q.choice(roc), .75), v, s * .16, (0, 0, math.degrees(a) + q.uniform(-14, 14)), seg=2)
    return v
def pino(p, pos, s=1): v = vac(pos, p); v.scale = (s,) * 3; cil(.12, .5, (0, 0, .25), mat("#6b4428", .7), v); [(cil(.7 - k * .16, .8, (0, 0, .8 + k * .5), mat("#2f7d62", .7), v, r2=.06, bev=0, v=9), cil(.5 - k * .13, .3, (0, 0, 1.12 + k * .5), mat("#ffffff", .7), v, r2=.05, bev=0, v=9)) for k in range(3)]; return v
def consola(p):   # consola inventada, de pantalla diminuta
    v = vac((0, 0, 0), p); caja((2.6, .7, 3.6), (0, 0, 1.8), mat("#6fd9ff", .2, 0, .55), v, .3); caja((1.7, .1, 1.7), (0, -.34, 2.5), mat("#15203f", .3), v, .1); plano(1.2, 1.2, (0, -.4, 2.5), matimg("x_monte", .3, 1.6), v); caja((.8, .16, .24), (-.55, -.36, 1.0), mat("#ffffff", .3), v, .06); caja((.24, .16, .8), (-.55, -.36, 1.0), mat("#ffffff", .3), v, .06); [cil(.2, .16, (x, -.38, z), mat(c, .3, 0, .6), v, (90, 0, 0)) for x, z, c in ((.45, .85, "#ff5a7a"), (.85, 1.2, "#ffd23f"))]; return v

# ================= A. El cuarto de los dos amigos =================
A = hab(0, "#3f5f9a", "suelo_claro", zoc="#ffd23f"); ventana(A, 4.0, 4.9, 5.2, 2.6, 3.2, "dia", 1.0); mesa(A, (0, 1.9, 0), 5.2, 1.7); aM = monitor(A, (-1.5, 2.2, 1.86), ["x_pant", "x_hecho"], 14, .95, False); teclado(A, (-1.3, 1.5, 1.9), 10); lampara(A, (2.2, 2.3, 1.86), e=90); planta(A, (-5.4, 3.7, 0), 1.3); cil(3.3, .05, (0, .2, .03), mat("#e85d4a", .95), A, v=64); cil(2.7, .06, (0, .2, .035), mat("#ffe6c4", .95), A, v=64); [caja((1.4, .08, 1.9), (x, 4.94, 6.6), mat(c, .6), A, .03) for x, c in ((-4.4, "#ff7ab0"), (-2.6, "#ffd23f"))]; caja((3.6, .6, .1), (-3.4, 4.65, 4.6), mat("#8a5534", .5), A, .03); libros(A, (-4.9, 4.6, 4.65), 14)
aH = Pj("ami1", A, (-1.3, .0, 0), 14); aJ = Pj("ami2", A, (1.35, .1, 0), -14, 1.05); aH.voz = "H"; aJ.voz = "J"; ca = letrero(A, "x_2015", 1.8, 1.8); c4 = letrero(A, "x_4d", 3.3, 1.54, "#ffd23f"); mini = monte(A, 1.5, 3.4, 8, s=.3); mini.location = (.3, 1.6, 1.8); np_ = [pino(mini, (math.cos(a) * 1.45, math.sin(a) * 1.0 - .2, .2), .3) for a in (3.5, 4.3, 5.2, 5.9)]; band = vac((0, 0, 3.7), mini); cil(.03, .8, (0, 0, .3), mat("#5c3620", .5), band, bev=0); caja((.5, .04, .3), (.27, 0, .52), mat("#e23b45", .5), band, .02); hum = humo(A, 16, "#ffffff", .34); esc0 = Pj("esca", A, (.3, .9, 5.6), 0, .3); CU = kw(1, "cuatro", -.15); MA = kw(6, "muy", -.1)
aH.poses = [(-9, "manos_arriba", 0), (T1, "explica", 0), (CU, "triunfo", .25), (T3, "explica", 0), (T5, "cruza", 0)]; aH.emos = [(-9, "susto", 0), (T1, "feliz", 0), (T3, "feliz", 0), (T5, "nervio", 0), (T6, "serio", 0)]; aH.mira = [(-9, (.5, .3), 0), (T1, (.7, 0), 0), (CU, (0, .1), .15), (T3, (.8, 0), 0), (T5, (.5, 0), 0)]; aH.salta = [(.5, .5, .4), (1.3, .5, .4), (2.1, .5, .4), (CU, .5, .4)]
aJ.poses = [(-9, "manos_arriba", 0), (T1, "cruza", 0), (CU, "triunfo", .25), (T3, "cruza", 0), (MA, "triunfo", .3)]; aJ.emos = [(-9, "susto", 0), (T1, "serio", 0), (CU, "feliz", .1), (T3, "serio", 0), (MA, "serio", .1)]; aJ.mira = [(-9, (-.5, .3), 0), (T1, (-.7, 0), 0), (CU, (0, .1), .15), (T3, (-.6, 0), 0), (T4, (0, 0), 0), (MA, (0, .9), .3)]; aJ.salta = [(.8, .5, .4), (1.7, .5, .4), (CU + .1, .5, .4)]
aH.sitio = [(-9, (-2.3, .3, 0), 0), (T1, (-1.3, 0, 0), 0)]; aJ.sitio = [(-9, (2.3, .3, 0), 0), (T1, (1.35, .1, 0), 0)]; esc0.poses = [(-9, "triunfo", 0)]; esc0.emos = [(-9, "feliz", 0)]
def actA(t):
    aH.pon(t); aJ.pon(t); esc0.pon(t); g = t < T1; elige(aM, "x_pant"); u = back((t - .1) / .9, 1.3) if g else 0; ver(mini, g); mini.scale = (1 + .25 * u, 1 + .25 * u, max(.05, 1.25 * u)); esc0.raiz.location = (.3, 1.6, 1.8 + 3.75 * 1.25 * max(.05, u) + .35 * abs(math.sin(t * 5))) if g else (0, 0, -60); hum(t, .12, (.3, 1.0, 2.0), 2.4, .8); pop(ca, t, T1 + .05, CU, (0, -.2, 5.6), 1.05, 4); pop(c4, t, CU, T2, (0, -.4, 5.5), 1.05, -5, True)
DECORADOS["A"] = (A, actA, ("#bcd0ff", .36))

# ================= C. Dentro del ordenador: la consola que no existe =================
C_ = vac((200, 0, 0)); fon(C_, col="#101a4a", em=.6); caja((40, 40, .3), (0, 10, -.15), mat("#0f5a4a", .35, .3), C_, 0); [caja((.12, rn.uniform(4, 14), .06), (x * 1.1, rn.uniform(-2, 12), .03), mat("#59ffb0", .3, 0, 1.8), C_, 0) for x in range(-12, 13)]; [caja((rn.uniform(3, 8), .12, .06), (rn.uniform(-9, 9), -3 + k * 1.9, .03), mat("#59ffb0", .3, 0, 1.8), C_, 0) for k in range(9)]
for x, y, w, h in ((-5, 5, 3, 3), (5, 6, 3, 4), (-6.5, 11, 4, 7), (0, 13, 5, 8), (7, 12, 4, 6), (-4.6, 0, 1.6, 1.2), (4.8, 1, 1.8, 1.6)): caja((w, 2.4, h), (x, y, h / 2), mat("#20253c", .35), C_, .12); [caja((w * .7, .06, .16), (x, y - 1.22, h * (.3 + .2 * k)), mat(("#59ffb0", "#ffd23f", "#ff5a9a")[k], .3, 0, 3), C_, .02) for k in range(3)]
pul = [(bola(.13, (0, 0, 0), mat("#eafff4", .2, 0, 14), C_), rn.randint(-6, 6) * 1.1, rn.random(), rn.uniform(5, 9)) for _ in range(16)]; con = consola(C_); cil(2.1, .3, (0, 0, .15), mat("#2a3560", .3, .5), C_, v=48); cil(2.2, .08, (0, 0, .3), mat("#6fd9ff", .2, 0, 4), C_, v=48); con.location = (0, 0, 1.0); cH = Pj("ami1", C_, (-2.4, -.7, 0), 24, .9); nx = letrero(C_, "x_noex", 3.2, 1.17); tres(C_, (0, 0, 2.4), (520, 520, 420), ("#c8f0ff", "#ff7ac8", "#59ffb0"), 1.1); NX = kw(2, "existe", -.35); PUF = kw(2, "mentira", -.1)
cH.poses = [(-9, "ofrece", 0), (PUF + .3, "agarra", .2), (PUF + 1.5, "manos_arriba", .2)]; cH.emos = [(-9, "feliz", 0), (PUF + .3, "susto", .1)]; cH.mira = [(-9, (.7, .1), 0)]; cH.sitio = [(-9, (-2.5, -.7, 0), 0), (PUF + .2, (-1.7, -.9, 0), .4)]
def actC(t):
    cH.pon(t); con.location.z = .7 + .14 * math.sin(t * 2.4); f = t > PUF and math.sin(t * 40) > .1 and (t - PUF) % 1.1 < .5; con.scale = (1.05 if f else 1, 1, 1); con.rotation_euler = (0, 0, R(14 * math.sin(t * 1.4))); con.location.x = .35 * f; pop(nx, t, NX, PUF, (.3, -1.7, 5.7), 1.02, -6, True)
    for o, x, q, v in pul: o.location = (x, 22 - ((t * v + q * 26) % 26), .16)
DECORADOS["C"] = (C_, actC, ("#7fb0ff", .3))

# ================= M. La montaña de píxeles: día uno, dos, tres =================
M_ = vac((400, 0, 0)); fon(M_, "x_noche", em=1.0); fl = random.Random(8); BLQ = ["#4e5a9a", "#5d6bb0", "#6f7cc4"]
def bloque(x, z, n=1, y=0, c=None):
    for k in range(n): caja((.98, 2.2, .98), (x + k, y, z), mat(c or fl.choice(BLQ), .7), M_, .07, seg=2); caja((.98, 2.22, .26), (x + k, y - .01, z + .42), mat("#ffffff", .7), M_, .09, seg=2)
[bloque(x, -.5) for x in range(-9, -2)]; [bloque(x, -1.5) for x in range(-9, -2)]; bloque(.3, 1.1, 2); bloque(3.6, 2.7, 2); bloque(-1.6, 4.3, 1); bloque(6.2, -.5, 5); [bloque(x, z) for x in range(6, 11) for z in (.5, 1.5, 2.5, 3.5) if x > 5 + z * .5]; [caja((9, 1, 16 - abs(k) * 2.4), (k * 5, 12 + abs(k), 5 - abs(k)), mat("#4a4f9a" if k % 2 else "#565cae", .8), M_, .4, (0, 45, 0)) for k in range(-3, 4)]; [cil(.16, .5, (-2.3 + k * .42, 0, -1.6), mat("#d8e4ff", .2, .6), M_, r2=.01, bev=0) for k in range(20)]
mE = Pj("esca", M_, (-5, 0, 0), 60, .52); mJ = Pj("ami2", M_, (-5, 0, 0), 60, .52); mk = [letrero(M_, f"x_d{k}", 2.6, 1.03, "#ffd23f") for k in range(1, 5)]; nM = lluvia(M_, lambda k: caja((.1, .1, .1), (0, 0, 0), mat("#ffffff", .8, 0, .6), M_, .01, seg=1), 90, (-9, 9), (-3, 6), (-2, 10), 1.6); tres(M_, (0, 0, 2), (900, 620, 620), ("#ffe0c0", "#8fa0ff", "#ff8ad0"), 1.2); pM = humo(M_, 14, "#ffffff", .26); D2 = kw(7, "dos", -.42); D3 = kw(7, "tres", -.42); mE.emos = [(-9, "feliz", 0)]
def vuelo(p, t, t0, caida, dr=1.5):   # carrerilla, salto y (si toca) caída. Coloca al personaje a mano
    k = t - t0; q = p.raiz
    if k < .55: x, z, r = -5.6 + 4.0 * k, .02 + .1 * abs(math.sin(k * 20)), 0
    else:
        u = (k - .55) / .62; x, z = -3.4 + 4.2 * min(u, 1), .0 + 1.62 * u + 1.6 * 4 * u * (1 - u) * .5 if u < 1 else 1.62; r = 0
        if caida and u > .55: w = (u - .55) * .62; x = -1.09 + w * (.6 if caida == 1 else 1.9); z = 1.68 + 1.2 * w - 9.5 * w * w; r = 420 * w * (1 if caida == 1 else 2.2)
        elif u >= 1: x = .8
    q.location = (x, -.2, max(z, -3.6)); q.rotation_euler = (0, R(r), R(62 if not (u >= 1 if k >= .55 else False) else 10)); return k
def actM(t):
    y = t >= T15; p = mJ if y else mE; o = mE if y else mJ; o.raiz.location.z = -60; b, c, n = (T15, 1, 1) if y else (T7, 0, 0) if t < D2 else (D2, 1, 1) if t < D3 else (D3, 2, 2); p.poses = [(-9, "pie", 0), (b, "pie", 0), (b + .55, "triunfo", .1)] + ([(b + .92, "manos_arriba", .08)] if c else []); p.anda = [(b, b + .55, 7)]; p.emos = [(-9, "feliz", 0), (b + .55, "feliz", .1)] + ([(b + .92, "susto", .06)] if c == 1 else [(b + .92, "feliz", .06)] if c else [])
    p.salta = [(b + 1.35 + k * .5, .5, .4) for k in range(3)] if not c else []; p.pon(t); zz = p.raiz.location.z; vuelo(p, t, b, c)
    if not c and t > b + 1.3: p.raiz.location.z = 1.62 + zz
    [pop(q, t, b + .02, (T8 if not y else T16) if i == n else 0, (-.2, -1.6, 6.3), 1.15, -4) if i == n else pop(q, t, 1, 0, (0, 0, 0)) for i, q in enumerate(mk)]; pM(t, b + 1.62 if c else -9, (-.6 if c == 1 else .3, -.6, -1.2), 1.3, .5); nM(t)
DECORADOS["M"] = (M_, actM, ("#8f8cff", .36))

# ================= F. Lo cuelgan gratis / medio millón / final =================
F_ = vac((600, 0, 0)); fon(F_, "x_alba", em=1.0); caja((60, 40, .5), (0, 10, -.25), mat("#f4f8ff", .8), F_, .1); mf = [monte(F_, r, h, 9, ["#6f8ad0", "#5f79c0", "#86a0e0"], sem=k) for k, (r, h) in enumerate(((7, 15), (5.5, 10), (6, 11)))]; [setattr(m, "location", p) for m, p in zip(mf, ((0, 19, -.3), (-10, 16, -.3), (10.5, 17, -.3)))]; [pino(F_, (x, y, 0), s) for x, y, s in ((-5.2, 3.6, 1.7), (5.3, 3.2, 1.9), (-6.6, 6, 2.2), (6.9, 6.5, 2.2), (-3.6, 7.4, 1.7), (3.8, 7.8, 1.7))]
fg = grupo(F_, [("fan1", -2.7, .4, 18), ("fan2", 2.7, .5, -18), ("fan3", -1.5, 2.3, 8), ("fan4", 1.5, 2.3, -8)]); fE = Pj("esca", F_, (0, -.4, 0), 0); gr = letrero(F_, "x_gratis", 3.5, 1.28, "#ffffff"); me = letrero(F_, "x_medio", 4.1, 1.23, "#ffd23f"); fj = juego(F_, 3.6); fc = confeti(F_, (-4.6, 4.6), (-5, 1), 100, 11); nF = lluvia(F_, lambda k: bola(.05, (0, 0, 0), mat("#ffffff", .8, 0, .5), F_), 90, (-8, 8), (-5, 9), (0, 11), 1.1); luz("AREA", (-8, -9, 11), 1500, "#ffe0b8", 6, F_, (0, 1, 2)); luz("AREA", (8, -7, 8), 800, "#a9c0ff", 6, F_, (0, 1, 2)); luz("AREA", (0, 6, 12), 900, "#ff9ab8", 6, F_, (0, 0, 2)); GRA = kw(8, "gratis", -.15); MED = kw(13, "medio", -.15); LT = T16 + .25
fiesta(fg, T8, T9, .7); fiesta(fg, T13, T14, .7); fiesta(fg, T16, FIN + 2, .75); fiesta([fE], T13, T14, .66, .7)
def actF(t):
    [q.pon(t) for q in fg]; fE.pon(t); ver(fE.raiz, True)
    if not T13 <= t < T14: fE.raiz.location.z = -60
    pop(gr, t, GRA, T9, (0, -.3, 5.6), 1.05, -5, True); pop(me, t, MED, T14, (0, .4, 6.0), 1.05, -4, True); fj(t, LT, 1e9, (0, -1.6, .1), 1.05); fc(t, GRA if t < T9 else MED if t < T14 else LT, T9 if t < T9 else T14 if t < T14 else 1e9); nF(t)
DECORADOS["F"] = (F_, actF, ("#cfe0ff", .42))

# ================= N. De noche: ¿y si la hacemos más grande? =================
N_ = hab(800, "#33306e", "suelo_osc", zoc="#7a6ac0", luces=dict(e=(620, 430, 300), c=("#ffc98a", "#7f8cff", "#b07aff"))); ventana(N_, 3.6, 4.9, 5.2, 2.8, 3.4, "noche", 1.2); mesa(N_, (0, 1.2, 0), 4.6, 1.7); nMo = monitor(N_, (-1.35, 1.4, 1.86), ["x_pant"], 150, .85, False); luz("POINT", (-.9, 1.9, 3.1), 90, "#8fa6ff", .3, N_); lampara(N_, (1.8, 1.5, 1.86), e=70); nH = Pj("ami1", N_, (-.4, 2.6, -.02), 0); silla(N_, (-.4, 2.85, 0), 0, "#5b6ee1"); nJ = Pj("ami2", N_, (1.9, 3.0, 0), -18, 1.05); nH.voz = "H"; no2 = letrero(N_, "x_2a", 3.3, 1.54); n4 = letrero(N_, "x_4d", 3.3, 1.54, "#ffd23f"); AN = kw(11, "dos", -.12)
hojas = [(caja((.8, .02, .9), (0, 0, 0), mat("#ffffff", .7), N_, 0), rn.uniform(-3, 3), rn.random(), rn.uniform(-1, 3)) for _ in range(16)]; mint = monte(N_, 1.1, 2.6, 8, s=.3, sem=6); mint.location = (.5, .9, 1.85)
nH.poses = [(-9, "sentado", 0), (T10, "sent_explica", 0), (T11, "sentado", 0)]; nH.emos = [(-9, "serio", 0), (T9 + 1.6, "pillo", .3), (T10, "pillo", 0), (T11, "nervio", 0), (AN + .6, "sueno", .3)]; nH.mira = [(-9, (-.9, -.1), 0), (T10, (.0, .05), 0), (T11, (0, -.2), 0)]; nJ.poses = [(-9, "movil", 0), (T10, "cruza", 0), (T11, "manos_arriba", .2)]; nJ.emos = [(-9, "sueno", 0), (T10, "susto", .1), (T11, "nervio", 0)]; nJ.mira = [(-9, (-.6, -.1), 0)]
def actN(t):
    nH.pon(t); nJ.pon(t); k = t >= T11; pop(n4, t, T11 + .05, AN, (0, -.6, 5.7), 1.0, 4); pop(no2, t, AN, T12, (.2, -.6, 5.6), 1.0, -5, True); ver(mint, k); u = back((t - AN) / .6); mint.scale = (.3 + .9 * u, .3 + .9 * u, .25 + 1.0 * u)
    for o, x, q, y in hojas: u = (t * .7 + q) % 1; o.location = (x + math.sin(t * 2 + q * 8) * .7, y, 6.5 - 6.4 * u) if k else (0, 0, -60); o.rotation_euler = (t * 3 + q * 9, t * 2, q * 6)
    if k: [setattr(b[1], "rotation_euler", (R(-52 + 9 * math.sin(t * 26 + i * 2)), 0, 0)) for i, b in enumerate(nH.b.values())]
DECORADOS["N"] = (N_, actN, ("#7f7ad8", .3))

# ================= E. La escalada: la tormenta y la cima =================
E_ = vac((1000, 0, 0)); fon(E_, "x_torm", em=.9); ft = plano(120, 110, (0, 33.5, 16), matimg("x_alba", .6, 1.0), E_); q = random.Random(4)
for z in range(-3, 13):
    for x in range(-7, 8): y = 2.0 + q.uniform(-.35, .35) + (.12 * z) ** 2; caja((1.25, 2.4, 1.05), (x * 1.18 + .5 * (z % 2), y, z * 1.0), mat(q.choice(ROC), .75), E_, .12, (q.uniform(-6, 6), q.uniform(-6, 6), q.uniform(-8, 8)), seg=2); (caja((1.2, 1.6, .22), (x * 1.18 + .5 * (z % 2), y - .55, z + .55), mat("#ffffff", .8), E_, .09, seg=2) if q.random() < .4 else None)
top = vac((0, 0, 0), E_); caja((5.4, 4.0, 1.2), (0, 3.2, 12.6), mat("#6f7cc4", .75), top, .3); caja((5.6, 4.2, .5), (0, 3.2, 13.2), mat("#ffffff", .8), top, .22); eE = Pj("esca", E_, (0, .4, 2), 180, .95); pic = [vac((0, -.2, -.1), eE.mano[l], (90, 0, 0)) for l in "id"]; [(cil(.05, .9, (0, 0, .35), mat("#e23b45", .4), p, bev=0), caja((.08, .6, .1), (0, -.1, .78), mat("#dfe6f2", .2, .9), p, .02)) for p in pic]; nE = lluvia(E_, lambda k: bola(.06, (0, 0, 0), mat("#ffffff", .8, 0, .7), E_), 160, (-3, 11), (-6, 1), (-4, 18), 7, vx=-7); tres(E_, (0, 1, 4), (900, 700, 500), ("#ffd9b0", "#8fb0ff", "#c08aff"), 1.3); ltop = luz("AREA", (-4, -5, 18), 0, "#ffd9a0", 4, E_, (0, 2, 14)); RE = kw(12, "rendirse", -.55)
eE.emos = [(-9, "nervio", 0), (RE, "feliz", .2)]
def actE(t):
    k = t - T12; c = t >= RE
    if c: eE.poses = [(-9, "triunfo", 0)]; eE.sitio = [(-9, (0, 1.9, 13.4), 0)]; eE.giros = [(-9, 0, 0)]; eE.salta = [(RE + .1 + i * .6, .45, .4) for i in range(6)]
    else: eE.poses = [(-9, "manos_arriba", 0)]; eE.giros = [(-9, 168, 0)]; eE.sitio = [(-9, (.0, .25, 1.6 + k * .75), 0)]; eE.salta = []
    eE.pon(t)
    if not c:
        s = math.sin(k * 5)
        for l, a in (("i", s), ("d", -s)): h, e, sx = eE.b[l]; h.rotation_euler = (R(-150 - 24 * a), R(38 * sx), 0); e.rotation_euler = (R(-22 + 20 * a), 0, 0)
        for l, a in (("i", -s), ("d", s)): eE.pi[l][0].rotation_euler = (R(-38 - 26 * a), 0, 0); eE.pi[l][1].rotation_euler = (R(60 + 26 * a), 0, 0)
    ft.location.y = 33.5 if c else -200; ltop.data.energy = 900 if c else 0; nE(t, not c); [ver(p, not c) for p in pic]
DECORADOS["E"] = (E_, actE, ("#a9b8ff", .4))

# ================= S. La habitación secreta =================
S_ = hab(1200, "#2a2350", "suelo_osc", 11, 9, 15, "#4a3f80", luces=dict(e=(300, 380, 240), c=("#ff9ad0", "#5f7bff", "#59ffb0"))); mesa(S_, (0, 2.6, 0), 3.4, 1.8); sM = monitor(S_, (0, 2.7, 1.86), ["x_pant"], 0, 1.6); luz("AREA", (0, 1.4, 3.4), 160, "#8fb0ff", 1.6, S_, (0, -3, 2)); luz("POINT", (0, .8, 3.2), 120, "#8fb0ff", .5, S_); pu = vac((-2.4, -2.2, 0), S_); caja((.3, .3, 9), (0, 0, 4.5), mat("#5a4aa0", .6), pu, .08); hp = vac((.15, 0, 0), pu); caja((2.4, .2, 5.2), (1.2, 0, 2.6), mat("#7a5a3a", .5), hp, .08); bola(.12, (2.1, -.16, 2.5), mat("#ffd23f", .2, .9), hp); sE = Pj("esca", S_, (.1, -.6, 0), 200, .9); [caja((rn.uniform(.7, 1.3),) * 3, (x, y, .5), mat("#7a5a3a", .6), S_, .06, (0, 0, rn.uniform(-20, 20))) for x, y in ((-4.2, 3.4), (4.2, 3.2), (3.4, 2.2), (-3.4, 2.4))]; pol = [(bola(.03, (0, 0, 0), mat("#cfe0ff", .3, 0, 5), S_), rn.uniform(-3, 3), rn.uniform(-3, 3), rn.random()) for _ in range(40)]; ESC = kw(14, "escondido", -.1)
sE.poses = [(-9, "susurra", 0), (ESC, "manos_arriba", .2)]; sE.emos = [(-9, "susto", 0), (ESC, "feliz", .2)]; sE.giros = [(-9, 200, 0), (ESC, 24, .3)]; sE.mira = [(-9, (0, .1), 0)]; sE.sitio = [(-9, (1.4, -1.4, 0), 0), (T14 + .6, (.9, .5, 0), 1.2)]; sE.anda = [(T14 + .6, T14 + 1.8, 4)]; sE.salta = [(ESC + .1, .5, .4), (ESC + .7, .4, .4)]
def actS(t):
    sE.pon(t); hp.rotation_euler = (0, 0, R(-10 + 95 * out((t - T14) / .8)))
    for o, x, y, q in pol: o.location = (x + .5 * math.sin(t * .8 + q * 9), y, 1 + 5 * ((q + t * .05) % 1))
DECORADOS["S"] = (S_, actS, ("#6a5fd0", .22))

PLANOS = [
 (0, TT[0] + 2.0, "A", cam((-.6, -9.0, 3.4), (0, -7.8, 4.4), (0, 1.4, 3.4), (.1, 1.4, 4.3), 31, 31, 4)),
 (TT[0] + 2.0, T1, "A", cam((2.6, -6.6, 2.4), (1.2, -7.0, 2.6), (.1, 1.4, 4.2), (.1, 1.4, 4.4), 30, 30, 3)),
 (T1, CU, "A", cam((-.8, -8.2, 3.2), (-.2, -7.2, 3.3), (0, .3, 3.5), (0, .3, 3.6), 32, 33, 3)),
 (CU, T2, "A", cam((.8, -7.8, 2.6), (.2, -7.0, 2.9), (0, .3, 3.4), (0, .3, 3.6), 32, 33, 3)),
 (T2, NX, "C", cam((3.0, -8.4, 3.0), (1.0, -7.8, 3.0), (-.4, 0, 2.6), (-.3, 0, 2.7), 31, 32, 3)),
 (NX, PUF, "C", cam((0, -9.2, 3.0), (0, -8.4, 3.3), (0, -.4, 3.4), (0, -.4, 3.6), 32, 33, 3)),
 (PUF, T3, "C", cam((-3.4, -6.0, 3.4), (-2.4, -5.6, 3.3), (-.8, -.4, 2.8), (-.8, -.4, 2.9), 32, 33, 2.4)),
 (T3, T4, "A", cam((-.6, -5.0, 3.1), (-.9, -4.2, 3.1), (-1.2, 0, 2.9), (-1.2, 0, 2.95), 33, 35, 2)),
 (T4, T5, "A", cam((1.2, -5.0, 3.0), (1.3, -4.4, 3.0), (1.35, .1, 2.95), (1.35, .1, 3.0), 34, 35, 2)),
 (T5, T6, "A", cam((-1.2, -4.0, 3.0), (-1.25, -3.6, 3.0), (-1.3, 0, 2.9), (-1.3, 0, 2.95), 35, 36, 1.8)),
 (T6, T7, "A", cam((.6, -7.4, 2.2), (.4, -6.8, 2.2), (.3, .1, 3.0), (.3, .1, 3.2), 32, 33, 3)),
 (T7, D2, "M", cam((-2.4, -12.4, 3.2), (-1.0, -11.8, 3.2), (-1.4, 0, 2.7), (-.4, 0, 2.9), 31, 32, 5)),
 (D2, D3, "M", cam((-1.4, -10.8, 3.8), (-1.0, -10.4, 3.4), (-1.0, 0, 2.6), (-.8, 0, 2.4), 32, 32, 5)),
 (D3, T8, "M", cam((1.6, -11.4, 2.2), (.4, -11.0, 2.6), (-.6, 0, 2.7), (-.2, 0, 2.6), 31, 32, 5)),
 (T8, T9, "F", cam((-1.0, -9.4, 2.8), (.2, -8.6, 3.2), (0, 1, 3.4), (0, 1, 3.7), 31, 32, 4)),
 (T9, T10, "N", cam((-3.4, -4.6, 3.8), (-1.8, -4.0, 3.5), (-.6, 2.4, 2.9), (-.4, 2.5, 3.0), 32, 34, 2.4)),
 (T10, T11, "N", cam((.3, -2.6, 3.2), (.0, -1.9, 3.15), (-.1, 2.6, 2.75), (-.2, 2.6, 2.8), 34, 36, 1.9)),
 (T11, T12, "N", cam((.8, -7.4, 3.8), (.2, -6.6, 3.8), (.3, 1.6, 3.7), (.2, 1.6, 3.8), 31, 32, 3)),
 (T12, T12 + 2.1, "E", cam((-4.2, -7.4, 1.6), (-3.0, -6.6, 3.2), (.1, .8, 3.8), (.1, .8, 5.2), 31, 32, 3)),
 (T12 + 2.1, RE, "E", cam((3.0, -5.6, 7.2), (2.0, -5.2, 7.6), (.1, .8, 5.4), (.1, .8, 6.2), 32, 33, 2.6)),
 (RE, T13, "E", cam((-2.6, -6.2, 13.6), (-1.0, -8.4, 14.6), (0, 2, 15.4), (0, 2, 15.6), 31, 30, 4)),
 (T13, T14, "F", cam((1.6, -9.8, 2.4), (.2, -9.0, 3.2), (0, 1, 3.5), (0, 1, 3.8), 31, 32, 4)),
 (T14, ESC, "S", cam((-2.6, -8.4, 3.4), (-1.4, -6.8, 3.5), (.3, 1.4, 3.0), (.3, 1.6, 3.1), 31, 32, 3)),
 (ESC, T15, "S", cam((2.8, -5.6, 2.8), (1.8, -5.0, 3.0), (.7, 1.0, 2.8), (.6, 1.0, 2.9), 32, 33, 2.4)),
 (T15, T16, "M", cam((-2.0, -10.4, 3.4), (-1.2, -10.0, 3.0), (-1.4, 0, 2.7), (-.9, 0, 2.3), 32, 33, 5)),
 (T16, FIN + 9, "F", cam((0, -13.6, 2.9), (0, -12.4, 3.2), (0, 0, 3.0), (0, 0, 3.05), 33, 34, 4, out)),
]
