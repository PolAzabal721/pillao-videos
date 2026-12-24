# La abeja que tiraba el carro. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; CAR = kw(0, "cargarse", -.2); PRE = kw(1, "preso", -.2); TIE = kw(2, "tiembla", -.1); DIS = kw(2, "disparado", -.12); NAD = kw(3, "tocado", -.2); PIE = kw(4, "piedras", -.25); CIE = kw(5, "cientos", -.2); PUN = kw(5, "puntito", -.2); ABE = kw(6, "abeja", -.15); POC = kw(7, "pociones", -.3); ARR = kw(7, "arregló", -.2); IND = kw(7, "indestructibles", -.2); APA = kw(8, "aparta", -.2); GAN = kw(8, "gana", -.12); RES = kw(9, "respeto", -.15); NAA = kw(10, "nada", -.2)
TIPO.update(preso=dict(ropa="#a89a86", ropa2="#8a7c68", pant="#6a5a48", pelo="#5a3a22", piel="#f2c79b", zap="#4a3a2c", corte="revuelto"), presa=dict(ropa="#8aa06a", ropa2="#6c8250", pant="#6a5a48", pelo="#d2a14c", piel="#f4cfa8", zap="#4a3a2c", corte="melena"), coch=dict(ropa="#5a6a8a", ropa2="#8a5a34", pant="#4a3a2c", pelo="#8a4a24", piel="#e8b48a", zap="#2a1d18", barba="#8a4a24", corte="corto", gorra="#8b8f9c", ancho=1.15),
 dev=dict(ropa="#e8604a", ropa2="#c4442f", pant="#2b3350", pelo="#2b1c12", piel="#e8b48a", zap="#ffffff", corte="lado", capucha=1), deva=dict(ropa="#3fb6a8", ropa2="#2f8f84", pant="#33406e", pelo="#7a3b1e", piel="#f4cfa8", zap="#ffffff", corte="coleta", gafas2=1), jef=dict(ropa="#f3f4f8", ropa2="#d9dce6", pant="#2a2f42", pelo="#8b8f9c", piel="#c98a62", zap="#2a1d18", corbata="#3f8f6a", barba="#8b8f9c", corte="lado", ancho=1.2))
def abeja(g, s=1.0):   # mira a −Y. f(t, pos, giro)
    v = vac((0, 0, -60), g); v.scale = (s,) * 3; a, n = mat("#ffc21f", .35), mat("#241a20", .5); bola(.8, (0, .3, 0), a, v, (1, 1.25, .95)); [cil(.79 - .08 * k * k, .2, (0, .1 + .5 * k, 0), n, v, (90, 0, 0), v=36, bev=.05) for k in range(3)]; bola(.62, (0, -.75, .12), a, v); cil(.12, .4, (0, 1.4, 0), n, v, (-90, 0, 0), r2=.01)
    o = ojos(v, 1.05, "#241a20"); o.v.location = (0, -1.26, .25); [(cil(.03, .5, (x * .2, -1.0, .8), n, v, (-24, x * 14, 0), bev=0), bola(.08, (x * .27, -1.1, 1.05), n, v)) for x in (-1, 1)]; al = [vac((x * .3, .1, .7), v) for x in (-1, 1)]; [bola(.5, (x * .55, .1, .15), mat("#e8f6ff", .1, 0, .5), q, (1.2, .7, .12)) for q, x in zip(al, (-1, 1))]; bo = plano(.36, .36, (0, -1.36, -.08), matimg("boca_cerrada", .6, 0, True), v)
    def f(t, pos, giro=0, incl=0): v.location = (pos[0], pos[1], pos[2] + .1 * math.sin(t * 5)); v.rotation_euler = (R(incl), R(4 * math.sin(t * 3)), R(giro)); [setattr(q, "rotation_euler", (0, R(x * 38 * math.sin(t * 97)), 0)) for q, x in zip(al, (-1, 1))]; o(t, 0, 0, .3)
    f.v = v; f.o = o; return f
def carro(g, pos=(0, 0, 0), s=1.0):   # carro de madera, avanza hacia −Y. f(ang) gira las ruedas
    v = vac(pos, g); v.scale = (s,) * 3; m, m2, h = mat("#9a6238", .7), mat("#7a4a2a", .75), mat("#6a6e7c", .4, .6); caja((3.0, 5.0, .22), (0, 0, 1.3), m, v, .05); [caja((.16, 5.0, .34), (x, 0, 1.75 + .5 * k), m if k else m2, v, .05) for x in (-1.45, 1.45) for k in range(2)]; [caja((.2, .2, 1.4), (x, y, 1.95), m2, v, .05) for x in (-1.45, 1.45) for y in (-2.3, 0, 2.3)]; [caja((.7, 4.0, .16), (x, .2, 1.9), m2, v, .05) for x in (-1.0, 1.0)]; caja((2.9, .16, .9), (0, 2.42, 1.95), m, v, .05); ru = []
    for x in (-1.72, 1.72):
        for y in (-1.6, 1.6): q = vac((x, y, .95), v); [caja((.18, .42, .2), (0, math.cos(R(a)) * .85, math.sin(R(a)) * .85), m2, q, .04, (a + 90, 0, 0)) for a in range(0, 360, 24)]; [caja((.12, 1.6, .12), (0, 0, 0), m, q, .03, (a, 0, 0)) for a in (0, 45, 90, 135)]; cil(.2, .34, (0, 0, 0), h, q, (0, 90, 0)); ru.append(q)
    [caja((.14, 2.8, .14), (x, -3.8, 1.2), m2, v, .04) for x in (-.8, .8)]
    def f(a): [setattr(q, "rotation_euler", (R(a), 0, 0)) for q in ru]
    f.v = v; return f
def caballo(p, pos, col="#8a5a34"):   # f(t, v) trote
    v = vac(pos, p); m, n = mat(col, .6), mat("#2b1c12", .7); caja((1.1, 2.5, 1.2), (0, 0, 2.1), m, v, .35); k = vac((0, -1.1, 2.6), v); caja((.7, .8, 1.5), (0, -.2, .5), m, k, .25, (28, 0, 0)); caja((.62, 1.3, .7), (0, -.9, 1.15), m, k, .25, (14, 0, 0)); [caja((.16, .14, .4), (x, -.45, 1.7), m, k, .05) for x in (-.2, .2)]; caja((.2, .5, 1.5), (0, .28, .75), n, k, .08, (24, 0, 0)); [bola(.1, (x, -.95, 1.35), mat("#0c0a0c", .1), k) for x in (-.31, .31)]; co = vac((0, 1.3, 2.5), v); caja((.26, .3, 1.4), (0, .15, -.6), n, co, .1); pa = []
    for x in (-.35, .35):
        for y in (-.85, .85): q = vac((x, y, 1.7), v); caja((.34, .38, 1.6), (0, 0, -.8), m, q, .12); caja((.38, .44, .24), (0, 0, -1.55), n, q, .06); pa.append(q)
    def f(t, vel=1): [setattr(q, "rotation_euler", (R(26 * vel * math.sin(t * 9 + (i in (1, 2)) * math.pi)), 0, 0)) for i, q in enumerate(pa)]; k.rotation_euler = (R(5 * vel * math.sin(t * 9)), 0, 0); co.rotation_euler = (R(-18 + 8 * math.sin(t * 4)), 0, 0); v.location.z = pos[2] + .08 * vel * abs(math.sin(t * 9))
    f.v = v; return f
def bosque(x0, cielo="x_manana", n=13):   # camino de tierra entre pinos que corren hacia atrás
    g = vac((x0, 0, 0)); fon(g, cielo, em=1.0, y=75, w=460, h=360, z=130); caja((160, 130, .4), (0, 40, -.22), matimg("x_hierba", .95, 0, False, (10, 8)), g, 0); caja((5.6, 130, .06), (0, 40, 0), matimg("x_camino", .95, 0, False, (1, 14)), g, 0); [montana(g, x, 66, r, h, "#7f93bc") for x, r, h in ((-26, 20, 30), (4, 24, 38), (30, 20, 28))]; pi = []
    for k in range(n * 2): sx = -1 if k % 2 else 1; pi.append((pino(g, 0, 0, rn.uniform(.95, 1.45), ("#2f7a52", "#3a8a5c", "#286a4c")[k % 3], "#eef4ff" if k % 4 == 0 else None), sx * rn.uniform(4.6, 8.4), k * 4.2))
    ro = [(roca(g, 0, 0, rn.uniform(.4, .8), "#8b8f9c"), sx * rn.uniform(3.3, 4.0), k * 9.0 + 3) for k, sx in enumerate((-1, 1, -1, 1, 1, -1))]; L = n * 8.4
    def f(av, corta=-99):
        for o, x, y in pi: y1 = (y + av) % L - 26; o.location = (x, y1, 0 if y1 > corta else -60)
        for o, x, y in ro: o.location = (x, (y + av) % 54 - 16, 0)
    f.g = g; luz("AREA", (-7, -8, 11), 1500, "#fff0d2", 6, g, (0, 1, 2)); luz("AREA", (8, -6, 7), 600, "#bcd4ff", 5, g, (0, 1, 2)); luz("AREA", (0, 12, 13), 1300, "#ffe6c0", 6, g, (0, 1, 2)); return f

# ================= C. El camino del principio =================
fC = bosque(0); C_ = fC.g; cv = carro(C_); cab = caballo(cv.v, (0, -5.2, 0)); a1 = Pj("preso", cv.v, (-.95, .9, .95), 62, .88); a2 = Pj("presa", cv.v, (.95, .2, .95), -62, .88); a3 = Pj("coch", cv.v, (0, -1.9, 1.1), 0, .88); aB = abeja(C_, .3); hC = humo(C_, 14, "#c8ae8c", .28); est_ = [cil(.05, 2.6, (0, 0, -60), mat("#ffffff", .4, 0, 1.6), C_, bev=0) for _ in range(10)]; gro = abeja(C_, 1.25)
for q in (a1, a2): q.poses = [(-9, "sentado", 0), (TIE, "sent_arriba", .15)]; q.emos = [(-9, "pena", 0), (TIE, "susto", .1)]; q.mira = [(-9, (0, 0), 0)]; [caja((.5, .44, .2), (0, 0, -.62), mat("#c9a878", .9), q.b[l][1], .06) for l in ("i", "d")]
a1.giros = [(-9, 62, 0), (PRE, 24, .3), (TIE, 40, .2)]; a2.giros = [(-9, -62, 0), (TIE, -40, .2)]; a3.poses = [(-9, "sentado", 0), (TIE, "sent_arriba", .15)]; a3.emos = [(-9, "serio", 0), (TIE, "susto", .1)]
def actC(t):
    h = t < Z[1]; b = Z[2] <= t < Z[3]; vu = max(0, t - DIS) if b else max(0, t - CAR) if h else 0; av = (t if not vu else (DIS if b else CAR)) * 7; fC(-av, -99 if h else -1.5); cv(av * 60); tb = (cl((t - TIE) / .3) if b and not vu else 0) + (.7 if h and not vu else 0); [q.pon(t) for q in (a1, a2, a3)]
    z = min(26, 20 * vu * vu + 3 * vu) if vu else .05 * abs(math.sin(t * 13)) + .16 * tb * abs(math.sin(t * 41)); cv.v.location = (0, 0, z); cv.v.rotation_euler = (R(-34 * out(vu / .4) + 2.5 * tb * math.sin(t * 47)), R(3 * tb * math.sin(t * 39) + 60 * vu * vu), R(1.5 * math.sin(t * 2) + 40 * vu)); cab(t, 1.5 if vu else 1)
    if PRE <= t < Z[2]: a3.raiz.location.z = -60
    hC(t, (DIS if b else CAR) + .02, (0, -1, .3), 2.8, .8) if (b or h) else hC(t, -99, (0, 0, 0))
    gro(t, (.55 + .15 * math.sin(t * 2), -8.9, 3.3 + .1 * math.sin(t * 3)), 8 * math.sin(t * 2)) if h else gro(t, (0, 0, -60))
    aB(t, (-1.9 + .4 * math.sin(t * 2.2), -4.0, 3.0), 90) if b and not vu else aB(t, (0, 0, -60))
    for i, o in enumerate(est_): o.location = (2.0 * math.sin(i * 2.4), 1.2 * math.cos(i * 1.7), z - 2.2 - (i * .7) % 3) if vu else (0, 0, -60)
DECORADOS["C"] = (C_, actC, ("#dfe8ff", .44))

# ================= E. Arriba, en la estratosfera =================
E_ = vac((200, 0, 0)); fon(E_, "x_estrato", em=1.1, y=60, w=130, h=150, z=20); en = nubes(E_, tuple((rn.uniform(-14, 14), rn.uniform(8, 30), 0, rn.uniform(1.6, 3)) for _ in range(9))); ec = carro(E_, (0, 0, 0)); ek = caballo(ec.v, (0, -5.2, 0)); e1 = Pj("preso", ec.v, (-.95, .9, .95), 40, .88); e2 = Pj("presa", ec.v, (.95, .2, .95), -40, .88); e3 = Pj("coch", ec.v, (0, -1.9, 1.1), 0, .88); lu_ = vac((9, 40, 34), E_); bola(4.4, (0, 0, 0), mat("#f2ecd8", .8, 0, .5), lu_); [bola(r, (x, -4.0, z), mat("#d8d0b8", .8, 0, .3), lu_, (1, .3, 1)) for x, z, r in ((-1.2, 1, .8), (1.4, -.6, .6), (.2, -1.8, .5))]
for q in (e1, e2, e3): q.poses = [(-9, "sent_arriba", 0)]; q.emos = [(-9, "susto", 0)]
def actE(t):
    k = t - DIS; [q.pon(t) for q in (e1, e2, e3)]; ek(t, 1.6); ec(k * 900); ec.v.location = (0, 0, 2.2 + .5 * math.sin(t * 3)); ec.v.rotation_euler = (R(-24 + 10 * math.sin(t * 2.2)), R(18 * math.sin(t * 1.7)), R(-38 + 60 * k))
    for i, o in enumerate(en): o.location.z = 26 - ((k * 26 + i * 6.1) % 52)
DECORADOS["E"] = (E_, actE, ("#a8c4ff", .4)); luz("AREA", (-6, -8, 8), 1100, "#fff0d8", 5, E_, (0, 0, 2)); luz("AREA", (6, -5, 3), 600, "#8fb0ff", 5, E_, (0, 0, 2)); luz("AREA", (0, 8, 9), 900, "#ffffff", 5, E_, (0, 0, 2))

# ================= O. El estudio =================
O_ = vac((400, 0, 0)); cuarto(O_, 13, 10, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), matimg("x_pared", .8, 0, False, (3, 4)), zoc="#c9a24a"); tres(O_, e=(430, 330, 260), c=("#ffd9a0", "#9fb0ff", "#ff9ad0")); [caja((3.0, .12, .12), (x, 4.9, 8.2), mat("#ffd9a0", .4, 0, 4), O_, .04) for x in (-3, 3)]; mo = [monitor(O_, (x, 1.3, 1.76), ["x_carro", "x_error", "x_p1", "x_p87", "x_p243", "x_p312", "x_punto", "x_ok"], g, s, False, 1.3) for x, g, s in ((-2.0, 16, 1.25), (0, 0, 1.5), (2.0, -16, 1.25))]; mesa(O_, (0, 1.2, 0), 6.6, 1.8); teclado(O_, (0, .55, 1.84)); [cil(.22, .5, (x, .7, 2.05), mat(c, .3), O_) for x, c in ((-1.1, "#ffd23f"), (1.2, "#4fd0ff"), (1.7, "#ff7ab0"), (-1.55, "#4dba7a"), (2.15, "#ffd23f"))]
oH = Pj("dev", O_, (0, -1.2, 0), 0, 1.0); oH.voz = "H"; oL = Pj("deva", O_, (1.7, -.9, 0), -20, .96); oL.voz = "L"; oJ = Pj("jef", O_, (-1.7, -.9, 0), 0, 1.05); oJ.voz = "J"
oH.poses = [(-9, "casco", 0), (Z[3], "manos_arriba", .15), (NAD, "explica", .2), (Z[5], "casco", 0), (PUN, "pie", .2), (Z[6], "triste", 0), (Z[9], "saluda", 0)]; oH.emos = [(-9, "susto", 0), (Z[5], "sueno", 0), (PUN, "susto", .15), (Z[9], "serio", 0)]; oH.giros = [(-9, 0, 0), (Z[5], 20, 0), (PUN, 150, .3), (Z[9], 0, 0)]; oH.sitio = [(-9, (0, -1.2, 0), 0), (Z[5], (-1.4, -1.0, 0), 0), (Z[9], (.15, -.2, 0), 0)]
oL.poses = [(-9, "cruza", 0), (Z[5], "sentado" if False else "casco", 0), (PUN, "senala", .2), (Z[6], "susurra", 0), (Z[9], "saluda", 0)]; oL.emos = [(-9, "nervio", 0), (Z[5], "sueno", 0), (PUN, "susto", .15), (Z[6], "susto", 0), (Z[9], "serio", 0)]; oL.giros = [(-9, -20, 0), (PUN, 172, .3), (Z[6], 6, 0), (Z[9], 0, 0)]; oL.sitio = [(-9, (1.7, -.9, 0), 0), (Z[5], (1.4, -1.0, 0), 0), (Z[6], (0, -1.0, 0), 0), (Z[9], (1.75, -.3, 0), 0)]; oL.mira = [(-9, (0, 0), 0), (Z[6], (.2, .1), 0)]
oJ.poses = [(-9, "cruza", 0), (Z[9], "explica", 0), (RES, "senala", .2)]; oJ.emos = [(-9, "serio", 0)]; oJ.sitio = [(-9, (-1.7, -.9, 0), 0), (Z[9], (-1.2, -1.2, 0), 0)]; oJ.giros = [(-9, 0, 0)]
def actO(t):
    [q.pon(t) for q in (oH, oL, oJ)]
    if t < Z[9]: oJ.raiz.location.z = -60
    if Z[6] <= t < Z[7]: oH.raiz.location.z = -60
    n = ("x_p1", "x_p87", "x_p243", "x_p312")[min(3, int(max(0, t - Z[5]) / max(.1, PUN - Z[5]) * 4.2))]; im = "x_error" if t < Z[5] else n if t < PUN else "x_punto" if t < Z[9] else "x_ok"; [elige(m, im if k == 1 or im == "x_error" else ("x_carro" if im != "x_ok" else im)) for k, m in enumerate(mo)]
DECORADOS["O"] = (O_, actO, ("#b8a8ff", .3))

# ================= T. El taller: miran ruedas y piedras =================
T_ = vac((600, 0, 0)); fon(T_, None, "#2f7f9a", .5, y=30); caja((60, 50, .3), (0, 10, -.15), mat("#3f96b0", .6), T_, 0); [caja((.05, 50, .02), (x * 2, 10, .02), mat("#8fd8ea", .5, 0, .6), T_, 0) for x in range(-9, 10)]; [caja((40, .05, .02), (0, y * 2, .02), mat("#8fd8ea", .5, 0, .6), T_, 0) for y in range(-4, 13)]; tc = carro(T_, (0, 1.4, 1.3)); t1 = Pj("dev", T_, (-2.6, -.6, 0), 70, .92); t2 = Pj("deva", T_, (2.5, -.8, 0), -70, .9); lup = vac((0, -.3, .1), t1.mano["d"]); bpy.ops.mesh.primitive_torus_add(major_radius=.5, minor_radius=.08); to_ = bpy.context.object; to_.data.materials.append(mat("#c79a3a", .2, 1)); to_.parent = lup; to_.location = (0, -.3, .3); to_.rotation_euler = (R(60), 0, 0); cil(.07, .7, (0, -.1, -.3), mat("#5a3420", .5), lup); rk = [roca(T_, x, -2.6, .62, "#9aa0b0") for x in (-1.1, 0, 1.1)]; no = [letra("X", .9, mat("#ff4a4a", .3, 0, 1.4), T_, (0, 0, -60)) for _ in range(3)]
t1.poses = [(-9, "agarra", 0), (PIE, "agarra", 0)]; t2.poses = [(-9, "escribe", 0), (PIE, "senala", .2)]; t1.emos = t2.emos = [(-9, "serio", 0)]; t1.giros = [(-9, 70, 0), (PIE, 24, .3)]; t1.mira = [(-9, (0, -.4), 0), (PIE, (.3, -.8), .2)]; t2.giros = [(-9, -70, 0), (PIE, -24, .3)]; t2.mira = [(-9, (0, -.4), 0), (PIE, (-.3, -.8), .2)]
def actT(t): t1.pon(t); t2.pon(t); tc(t * 160 if t < PIE else 0); tc.v.location.z = 1.3 + .05 * math.sin(t * 2); [setattr(o, "location", (x, -3.1, (1.45 + .06 * math.sin(t * 6 + i)) if t > PIE + .12 * i + .1 else -60)) for i, (o, x) in enumerate(zip(no, (-1.1, 0, 1.1)))]; [setattr(o, "rotation_euler", (0, 0, t * .8 + i)) for i, o in enumerate(rk)]
DECORADOS["T"] = (T_, actT, ("#cfeeff", .44)); luz("AREA", (-6, -7, 9), 1000, "#fff0d8", 5, T_, (0, 0, 2)); luz("AREA", (6, -6, 6), 500, "#9fd8ff", 5, T_, (0, 0, 2)); luz("AREA", (0, 8, 9), 700, "#ffffff", 5, T_, (0, 0, 2))

# ================= P. El rincón de las pociones =================
P_ = hab(800, "#4a5a3a", "suelo_osc", 12, 9, 17, "#8a5a34", noche=True, luces=dict(e=(300, 240, 260), c=("#ffd9a8", "#ffc890", "#c89aff"))); [caja((9, .8, .18), (0, 4.0, 4.6 + 2.3 * f), mat("#7a4a2a", .7), P_, .05) for f in range(2)]; [(cil(.26, .6, (-3.8 + .72 * k, 3.9, 5.05 + 2.3 * (k % 2)), mat(COLC[k % 7], .1, 0, .7), P_), cil(.1, .24, (-3.8 + .72 * k, 3.9, 5.45 + 2.3 * (k % 2)), mat("#c98a4a", .8), P_)) for k in range(12)]; cuadro(P_, (3.6, 4.35, 6.0), "x_receta", 1.7, 2.3); cal = vac((0, .6, 0), P_); cil(1.35, 1.6, (0, 0, 1.0), mat("#2b2d3a", .4, .5), cal, r2=1.5, v=40, bev=.2); cil(1.3, .1, (0, 0, 1.72), mat("#8a5cf6", .15, 0, 1.4), cal, v=40); bur = [bola(.2, (0, 0, -60), mat("#b48cff", .15, 0, 1.6), P_) for _ in range(12)]; [cil(.12, .8, (math.cos(a) * 1.0, .6 + math.sin(a) * 1.0, .2), mat("#2b2d3a", .4, .5), P_) for a in (0, 2.1, 4.2)]
pB = abeja(P_, .75); pH = Pj("dev", P_, (-1.9, -.9, 0), 40, .95); pin = [caja((.12, .12, .5), (0, -.36, .2), mat("#ffd23f", .4), pH.mano["d"], .03, (-60, 0, 0))]; esc = [bola(1.35, (0, 0, -60), mat("#ffe27a", .1, 0, .25), P_)]; chi = [caja((.1, .1, .5), (0, 0, -60), mat("#fff3c0", .3, 0, 6), P_, .03) for _ in range(12)]; mar = vac((0, 0, -60), P_); cil(.09, 1.9, (0, 0, .6), mat("#8a5a34", .6), mar); caja((.9, .5, .5), (0, 0, 1.55), mat("#8b8f9c", .3, .8), mar, .1)
pH.poses = [(-9, "toca", 0), (ARR, "golpe_arriba", .2), (IND - .15, "golpe", .12)]; pH.emos = [(-9, "nervio", 0), (IND + .1, "susto", .1)]; pH.mira = [(-9, (.3, .1), 0)]
def actP(t):
    pH.pon(t); s = t - IND; x = .55 + (.9 * out((t - Z[7]) / .3) * max(0, 1 - (t - Z[7]) / 1.6) if t < ARR else 0); pB(t, (x, -.6, 3.7), -14 + 10 * math.sin(t * 2)); g_ = 1 if s > 0 else 0; pB.v.scale = (.75 * (1 + .16 * math.exp(-max(0, s) * 5) * math.sin(s * 30) * g_),) * 3
    u = (t - ARR) / .25; b = t > ARR; a = 0 if not b else 70 * out(u) if t < IND - .12 else 70 - 118 * out((t - IND + .12) / .12) + (46 * out(s / .3) if g_ else 0); mar.location = (-1.0, -1.1, 3.1) if b else (0, 0, -60); mar.rotation_euler = (0, R(-a + 20), 0)
    for i, o in enumerate(chi): q = i * .524; o.location = (.2 + math.cos(q) * (.5 + 2.6 * out(s / .4)), -1.3, 4.0 + math.sin(q) * (.5 + 2.6 * out(s / .4))) if 0 < s < .4 else (0, 0, -60); o.rotation_euler = (0, -q + math.pi / 2, 0)
    for i, o in enumerate(bur): u = (t * .7 + i / 12) % 1; o.location = (math.sin(i * 2.4) * .9, .6 + math.cos(i * 1.9) * .7, 1.75 + 1.5 * u); o.scale = (1.2 * (1 - u) + .05,) * 3
DECORADOS["P"] = (P_, actP, ("#e0c8a8", .28)); luz("POINT", (0, .3, 2.4), 90, "#a47cff", .5, P_)

# ================= R. El ring: carro contra abeja =================
R_ = vac((1000, 0, 0)); fon(R_, None, "#241a40", .35, y=40, w=300); caja((40, 40, .3), (0, 8, -1.6), mat("#1c1630", .8), R_, 0); caja((10.5, 11, 1.4), (0, 2.2, -.7), mat("#3a5ae0", .5), R_, .1); caja((9.8, 10.2, .06), (0, 2.2, .02), mat("#f2ead8", .7), R_, .02); [caja((.4, .4, 3.2), (x, y, 1.6), mat("#e23b45" if x < 0 else "#3fa7ff", .4), R_, .1) for x in (-4.9, 4.9) for y in (7.2,)]; [caja((9.8, .1, .1), (0, 7.2, z), mat(c, .5), R_, .04) for z, c in ((1.1, "#e23b45"), (1.9, "#ffffff"), (2.7, "#3fa7ff"))]; pub = [Pj(k, R_, (x, y, z), 0, .85) for k, x, y, z in (("fan1", -3.6, 10, -.6), ("fan2", -1.8, 10.4, -.6), ("fan3", 0, 10, -.6), ("fan4", 1.8, 10.4, -.6), ("dev", 3.6, 10, -.6), ("presa", -2.7, 12.4, .6), ("coch", -.9, 12.6, .6), ("deva", .9, 12.4, .6), ("jef", 2.7, 12.6, .6))]; fiesta(pub, Z[8], Z[9] + 1, .6, .5); [luz("SPOT", (x, -1, 11), 2600, c, .3, R_, (x * .1, 1.5, 1), 40) for x, c in ((-4, "#ffe0b0"), (4, "#cfe0ff"))]
rc = carro(R_, (0, 5, 0), .8); rk_ = caballo(rc.v, (0, -5.2, 0)); rB = abeja(R_, .85); svs = letrero(R_, "x_vs", 4.0, 1.32, "#1c1628"); sko = letrero(R_, "x_ko", 3.0, 1.55, "#1c1628"); cR = confeti(R_, n=90); gu = [bola(.34, (x * .75, -.95, -.35), mat("#e23b45", .3), rB.v) for x in (-1, 1)]; er = [caja((.1, .1, .6), (0, 0, -60), mat("#fff3c0", .3, 0, 6), R_, .03) for _ in range(12)]
def actR(t):
    [q.pon(t) for q in pub]; k = t - Z[8]; rk_(t, 1.4 if t < GAN else .3); s = t - GAN; ch = [math.exp(-max(0, t - g_) * 6) * (t > g_) for g_ in (APA, )]
    y = 7.4 - 1.9 * out(k / .5) + (1.0 * out((t - APA) / .25) if APA < t < GAN - .25 else 0) - (1.6 * su((t - GAN + .25) / .25) if t > GAN - .25 else 0); rc.v.location = (0, y, 0) if s < 0 else (2.4 * s, y + 3 * s, 14 * s - 7.5 * s * s if s < 1.6 else -60); rc.v.rotation_euler = (0, 0, 0) if s < 0 else (R(-260 * s), R(140 * s), 0); rc(k * 500 if s < 0 else 0)
    rB(t, (0, -.9 - (.25 * math.sin(s * 12) * math.exp(-s * 4) if s > 0 else 0), 2.6), 180 if s < .5 else 180 + 180 * su((s - .5) / .35)); pop(svs, t, Z[8] + .1, APA, (0, -.2, 6.0), .92, -4, True); pop(sko, t, GAN + .05, 1e9, (0, 1.6, 6.0), 1.0, -5, True); cR(t, GAN + .1)
    for i, o in enumerate(er): q = i * .524; o.location = (math.cos(q) * (.6 + 3 * out(s / .4)), .6, 2.6 + math.sin(q) * (.6 + 3 * out(s / .4))) if 0 < s < .4 else (0, 0, -60); o.rotation_euler = (0, -q + math.pi / 2, 0)
DECORADOS["R"] = (R_, actR, ("#8f80d8", .3)); luz("AREA", (-5, -8, 7), 700, "#ffe6c8", 5, R_, (0, 0, 2)); luz("AREA", (6, -7, 5), 420, "#a0a8ff", 5, R_, (0, 0, 2))

# ================= F. Cierre: el carro llega entero =================
F_ = vac((1200, 0, 0)); fon(F_, "x_manana", em=1.0, y=75, w=260, h=190, z=52); caja((160, 130, .4), (0, 40, -.22), matimg("x_hierba", .95, 0, False, (10, 8)), F_, 0); caja((6.4, 130, .06), (0, 40, 0), matimg("x_camino", .95, 0, False, (1, 14)), F_, 0); [montana(F_, x, 66, r, h, "#7f93bc") for x, r, h in ((-24, 20, 30), (8, 24, 36))]; [pino(F_, x, y, s, "#2f7a52") for x, y, s in ((-6.2, 7, 1.2), (6.4, 6, 1.1), (-8, 13, 1.5), (8.4, 14, 1.4), (-5.6, 20, 1.3), (6, 22, 1.4))]; fcv = carro(F_, (0, 9, 0), .9); fk = caballo(fcv.v, (0, -5.2, 0)); jF = juego(F_, 3.0); cF = confeti(F_, n=110); fB = abeja(F_, .5); f1 = Pj("preso", F_, (-1.95, -.2, 0), 12, .92); f2 = Pj("deva", F_, (1.95, -.2, 0), -12, .9); fco = Pj("coch", fcv.v, (0, -1.9, 1.1), 0, .88); fco.poses = [(-9, "sent_arriba", 0)]; fco.emos = [(-9, "feliz", 0)]; fiesta([f1], Z[10] + .4, FIN + 1, .8, .35); fiesta([f2], Z[10] + .6, FIN + 1, .85, .35); cor = vac((0, -.75, .62), fB.v); cil(.3, .3, (0, 0, .15), mat("#ffd23f", .2, .7), cor, v=8); [cil(.08, .26, (math.cos(a) * .26, math.sin(a) * .26, .38), mat("#ffd23f", .2, .7), cor, r2=.01) for a in range(0, 6)]
def actF(t): [q.pon(t) for q in (f1, f2, fco)]; k = t - Z[10]; fcv.v.location = (0, 22 - 10.5 * out(k / 1.6), 0); fcv(-k * 90); fk(t, max(.1, 1 - k / 1.6)); jF(t, Z[10] + .3, 1e9, (0, .4, .3), 1.02); cF(t, Z[10] + .45); a = t * 2.0; s = su((t - NAA) / .5); fB(t, (1.6 * math.cos(a) * (1 - s), (1.6 * math.sin(a) + .4) * (1 - s) - .9 * s, 4.7 + .3 * s), math.degrees(a) * (1 - s) + 360 * round(math.degrees(a) / 360) * s if False else 14 * math.sin(t * 2))
DECORADOS["F"] = (F_, actF, ("#dfe8ff", .46)); luz("AREA", (-7, -8, 11), 1500, "#fff0d2", 6, F_, (0, 1, 2)); luz("AREA", (8, -6, 7), 600, "#bcd4ff", 5, F_, (0, 1, 2)); luz("AREA", (0, 12, 13), 1200, "#ffe6c0", 6, F_, (0, 1, 2))

PLANOS = [
 (0, CAR, "C", cam((2.6, -15.4, 4.4), (1.8, -14.0, 4.2), (.1, -6, 3.5), (.1, -6, 3.6), 31, 33, 4)),
 (CAR, Z[1], "C", lambda u, t: cam((2.0, -14.8, 2.4), (1.6, -15.2, 2.0), (0, -1, 3.4 + min(12, 14 * max(0, t - CAR - .1) ** 1.3)), (0, -1, 3.6 + min(12, 14 * max(0, t - CAR - .1) ** 1.3)), 26, 25, 5)(u, t)),
 (Z[1], PRE, "C", cam((-7.8, -9.5, 4.6), (-6.4, -9.0, 4.2), (0, -1.6, 2.4), (0, -1.4, 2.5), 28, 30, 4)),
 (PRE, Z[2], "C", cam((.5, -4.6, 4.6), (.1, -3.9, 4.4), (-.25, .8, 3.1), (-.35, .8, 3.15), 30, 32, 2.6)),
 (Z[2], DIS + .3, "C", lambda u, t: cam((5.2, -10.0, 3.0), (4.4, -9.4, 2.8), (0, -1.6, 2.6 + 26 * max(0, t - DIS)), (0, -1.6, 2.6 + 26 * max(0, t - DIS)), 28, 29, 4)(u, t)),
 (DIS + .3, Z[3], "E", cam((1.6, -13.5, 3.4), (.4, -12.2, 3.0), (0, 0, 3.4), (0, 0, 3.4), 30, 31, 5)),
 (Z[3], Z[4], "O", cam((.8, -5.6, 3.7), (.2, -4.8, 3.6), (0, -.8, 3.2), (0, -.8, 3.1), 31, 34, 2.4)),
 (Z[4], PIE, "T", cam((1.0, -7.0, 3.4), (.2, -6.0, 3.1), (-1.5, .2, 2.5), (-1.7, .0, 2.4), 30, 32, 3)),
 (PIE, Z[5], "T", cam((.9, -8.4, 4.4), (.3, -7.2, 4.0), (0, -1.2, 1.7), (0, -1.2, 1.6), 30, 31, 3)),
 (Z[5], PUN, "O", cam((-.4, -6.8, 4.0), (0, -5.8, 3.8), (0, .4, 3.4), (0, .4, 3.4), 30, 31, 3)),
 (PUN, Z[6], "O", cam((.1, -3.6, 3.9), (.4, -1.3, 3.6), (.1, 1.2, 3.4), (.55, 1.2, 3.6), 30, 34, 2.4)),
 (Z[6], Z[7], "O", cam((-1.0, -5.6, 3.5), (-.5, -4.8, 3.4), (.1, -1.0, 3.1), (.1, -1.0, 3.05), 33, 36, 2)),
 (Z[7], ARR, "P", cam((1.4, -6.6, 4.4), (.9, -6.0, 4.2), (-.2, 0, 3.4), (-.2, 0, 3.4), 30, 31, 3)),
 (ARR, Z[8], "P", cam((-.9, -6.0, 3.8), (.2, -5.2, 3.7), (-.2, -.6, 3.4), (.1, -.6, 3.5), 31, 34, 2.8)),
 (Z[8], APA, "R", cam((-7.4, -5.8, 3.4), (-6.6, -5.4, 3.2), (.2, 2.0, 3.2), (.2, 1.8, 3.2), 28, 29, 4)),
 (APA, Z[9], "R", lambda u, t: cam((-6.0, -5.6, 2.8), (-4.8, -6.0, 2.6), (.1, 1.0, 3.0), (.3, 1.4, 3.6), 29, 27, 4)(u, t)),
 (Z[9], Z[10], "O", cam((.8, -7.4, 3.8), (.1, -6.5, 3.7), (-.1, -.6, 3.3), (-.3, -.6, 3.25), 31, 33, 2.8)),
 (Z[10], NAA, "F", cam((.6, -8.2, 3.0), (.2, -7.4, 2.9), (0, 1, 3.4), (0, 1, 3.2), 29, 31, 4)),
 (NAA, FIN + 9, "F", cam((.2, -7.2, 2.9), (0, -6.8, 2.9), (0, 0, 2.9), (0, 0, 2.85), 31, 32, 3.4)),
]
