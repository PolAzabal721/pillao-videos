# Un píxel de vida y quince golpes. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; QUI = kw(0, "quince", -.25); REVI = kw(1, "reventar", -.35); ROZ = kw(2, "rozan", -.35); ACA = kw(3, "acábalo", -.15); PAT = kw(4, "quince", -.2); PIER = kw(5, "pierdes", -.35); JUS = kw(6, "momento", -.2); NUM = [TT[7] + w[1] - .1 for w in FR[7]["w"]]; GAN = kw(9, "gana", -.3); GOL = kw(9, "golpea", -.15); JUGA = kw(10, "jugada", -.2); SUEL = kw(11, "sueltas", -.25)
POSE.update({"agotado": dict(bi=(30, 14, 30), bd=(44, -8, 40), pi=(26, 36), pd=(-6, 30), tr=(16, 0, 0), ca=(-10, 0, 6)), "patada": dict(bi=(-14, 52, 92), bd=(30, 30, 90), pi=(4, 10), pd=(96, 4), tr=(-26, 0, 0), ca=(16, 0, 0)), "patada_b": dict(bi=(30, 30, 90), bd=(-14, 52, 92), pi=(66, 4), pd=(6, 16), tr=(-16, 0, 0), ca=(8, 0, 0)), "patada_c": dict(bi=(-20, 60, 60), bd=(-20, 60, 60), pi=(10, 20), pd=(124, 0), tr=(-36, 0, 0), ca=(22, 0, 0)), "para": dict(bi=(88, -12, 6), bd=(20, 34, 96), pi=(24, 30), pd=(-16, 20), tr=(4, 0, 16), ca=(-4, 0, -10)), "para_b": dict(bi=(20, 34, 96), bd=(58, -10, 10), pi=(34, 44), pd=(-10, 34), tr=(14, 0, -16), ca=(-10, 0, 8)), "carga": dict(bi=(-30, 40, 80), bd=(-30, 40, 80), pi=(34, 50), pd=(-16, 40), tr=(16, 0, 0), ca=(-14, 0, 0)), "gancho": dict(bi=(-20, 30, 70), bd=(170, 6, 6), pi=(40, 70), pd=(-20, 10), tr=(-12, 0, 20), ca=(-16, 0, 0))})
TIPO.update(azu=dict(ropa="#3f7ae0", ropa2="#2f5fb8", pant="#e6eaf4", pelo="#1b1b22", piel="#e8b48a", zap="#e23b45", corte="revuelto"), ama=dict(ropa="#ffc21f", ropa2="#e0a010", pant="#5a2a8a", pelo="#8a3b1e", piel="#f2c79b", zap="#5a2a8a", corte="melena"), jug=dict(ropa="#2f3a55", ropa2="#1f2a42", pant="#3a3f55", pelo="#1b1b22", piel="#f2c79b", zap="#ffffff", corte="lado", capucha=1), riv=dict(ropa="#8a5cf6", ropa2="#6d42d6", pant="#2b3350", pelo="#5a3a22", piel="#c98a62", zap="#ffffff", corte="corto", gorra="#8a5cf6"), tu=dict(ropa="#ff8a4a", ropa2="#e06a2a", pant="#4a5a8a", pelo="#b5532a", piel="#f4cfa8", zap="#ffffff", corte="revuelto", capucha=1), gri=dict(ropa="#e23b45", ropa2="#b0283c", pant="#26304f", pelo="#2b1c12", piel="#a86a44", zap="#ffffff", corte="afro"))
def cinta(q, col="#e23b45"): caja((1.42, 1.26, .16), (0, 0, 1.0), mat(col, .5), q.cab, .06); [caja((.12, .5, .16), (.2 * x, .85, .92 + .08 * x), mat(col, .5), q.cab, .04, (20 * x, 0, 12 * x)) for x in (-1, 1)]
def barras(g, z=6.9, y=1.2, s=1.0):   # dos barras de vida de verdad. f(a, b, t)
    v = vac((0, y, z), g); v.scale = (s,) * 3; o = []
    for x, c in ((-1, "#ffd23f"), (1, "#5fe070")): caja((2.5, .2, .46), (x * 1.42, .08, 0), mat("#ffffff", .4), v, .08); caja((2.34, .16, .32), (x * 1.42, -.0, 0), mat("#3a1428", .5), v, .04); o.append(caja((2.3, .16, .28), (0, -.1, 0), mat(c if x > 0 else "#ff3a4a", .3, 0, 1.4), v, .02))
    bola(.34, (0, -.02, 0), mat("#ffb52e", .3, 0, .5), v, (1, .5, 1)); 
    def f(a, b, t=0): a, b = max(.012, a), max(.012, b); o[0].scale.x = a; o[0].location.x = -1.42 + 1.15 * (1 - a); o[1].scale.x = b; o[1].location.x = 1.42 - 1.15 * (1 - b); o[0].location.y = -.1 if a > .1 or math.sin(t * 22) > -.3 else .3
    f.v = v; return f
def chispa(g, n=10):   # destello de parada: aro y rayos. f(t, t0, pos)
    m = mat("#dff4ff", .3, 0, 9); bpy.ops.mesh.primitive_torus_add(major_radius=.5, minor_radius=.028); a = bpy.context.object; a.data.materials.append(m); a.parent = g; ry_ = [caja((.05, .05, .5), (0, 0, -60), m, g, 0, seg=1) for _ in range(n)]
    def f(t, t0, pos, tam=1.0):
        k = (t - t0) / .2; si = 0 <= k < 1; a.location = pos if si else (0, 0, -60); a.scale = (tam * (.5 + 1.6 * k),) * 3; a.rotation_euler = (R(90), 0, 0)
        for i, o in enumerate(ry_): q = i / n * 6.28 + .3; d_ = tam * (.4 + 1.3 * out(max(0, k))); o.location = (pos[0] + d_ * math.cos(q), pos[1] - .1, pos[2] + d_ * math.sin(q)) if si else (0, 0, -60); o.rotation_euler = (0, R(90) - q, 0); o.scale = (1, 1, max(.05, 1 - k))
    return f

# ================= A. La azotea: dentro del combate =================
A_ = vac((0, 0, 0)); fon(A_, "x_tarde", em=1.0, y=40, w=90, h=104, z=30); caja((60, 34, .4), (0, 8, -.2), matimg("x_azotea", .85, 0, False, (6, 4)), A_, 0); caja((60, 1.0, 1.6), (0, 9.4, .8), mat("#6a3a6a", .8), A_, .1); dep = vac((-4.8, 7.6, 0), A_); [cil(.12, 3.4, (x, y, 1.7), mat("#5a3420", .7), dep) for x in (-1, 1) for y in (-.8, .8)]; cil(1.7, 3.0, (0, 0, 4.9), mat("#a5643a", .7), dep, v=20); cil(1.9, 1.2, (0, 0, 7.0), mat("#7a4a5a", .7), dep, r2=.1, v=20); [caja((1.6, 1.4, 1.3), (x, 7.6, .65), mat("#8a7a9a", .6, .3), A_, .1) for x in (3.4, 5.6)]; [cil(.06, 5, (x, 9.4, 2.5), mat("#3a2a4a", .6), A_) for x in (1.2, 6.8)]; cue = [bola(.12, (1.2 + 5.6 * k / 9, 9.2, 4.9 - .8 * math.sin(k / 9 * math.pi)), mat(("#ffd23f", "#ff7ab0", "#7fe0ff")[k % 3], .3, 0, 5), A_) for k in range(10)]
az = Pj("azu", A_, (-1.5, 0, 0), 90, 1.0); am = Pj("ama", A_, (1.5, 0, 0), -90, 1.0); cinta(az); cinta(am, "#ffffff"); bA = barras(A_, 6.9, .4, .92); chA = [chispa(A_) for _ in range(3)]; s15 = letrero(A_, "x_quince", 3.4, 1.28, "#ffffff"); sko = letrero(A_, "x_ko", 3.4, 2.04, "#ffffff"); aur = [caja((.05, .05, .9), (0, 0, -60), mat("#ffd23f", .3, 0, 3), A_, 0, seg=1) for _ in range(22)]; suo = [bola(.07, (0, 0, -60), mat("#bfe8ff", .1, 0, 1.5), A_, (.7, .7, 1.3)) for _ in range(5)]; lr = luz("POINT", (1.5, -1.4, 2.6), 0, "#ffd060", .4, A_); huA = humo(A_, 14, "#ffffff", .26); pasA = [(-1.5, 0, 0), (1.5, 0, 0)]
N1 = [PAT + (Z[5] - PAT) * (.05 + .95 * k / 9) for k in range(9)]; n0, n1 = NUM[0], NUM[-1]; HIT = [n0, NUM[1]] + [NUM[1] + (NUM[2] - NUM[1]) * q / 3 for q in (1, 2, 3)] + [NUM[2] + (NUM[3] - NUM[2]) * q / 5 for q in (1, 2, 3, 4, 5)] + [NUM[3] + (NUM[4] - NUM[3]) * q / 3 for q in (1, 2, 3)] + [NUM[5], NUM[6]]; H0 = [QUI + .1 + .16 * k for k in range(9)]
pk = ("patada", "patada_b", "patada_c"); am.poses = [(-9, "patada_b", 0), (.22, "patada_c", .08), (.6, "guardia", .2), (QUI - .2, "carga", .15)] + [(q - .07, pk[k % 3], .06) for k, q in enumerate(H0)] + [(Z[4], "carga", .1)] + [(q - .07, pk[k % 3], .06) for k, q in enumerate(N1)] + [(Z[7] - .3, "carga", 0)] + [(q - .07, pk[k % 3], .06) for k, q in enumerate(HIT)] + [(HIT[-1] + .3, "guardia", .2), (GOL, "caida", .1), (GAN + .05, "volando", .1)]
am.emos = [(-9, "enfado", 0), (HIT[-1] + .25, "susto", .1)]; az.poses = [(-9, "guardia", 0), (.3, "caida", .07), (.85, "agotado", .2), (QUI - .1, "guardia", .15)] + [(Z[4] - .2, "guardia", 0)] + [(q - .06, ("para", "para_b")[k % 2], .05) for k, q in enumerate(HIT)] + [(HIT[-1] + .35, "guardia", .2), (Z[9], "bola", .12), (GOL - .1, "patada", .1), (GAN - .15, "carga", .1), (GAN + .02, "gancho", .08)]; az.emos = [(-9, "enfado", 0), (.3, "susto", .05), (.95, "nervio", .1), (Z[7] - .2, "serio", .1), (HIT[-1] + .3, "pillo", .1), (Z[9], "enfado", .1)]
az.giros = [(-9, 90, 0), (.9, 40, .1), (QUI - .15, 90, .1), (Z[4], 90, 0)]; am.giros = [(-9, -90, 0), (Z[4] - .02, -40, 0), (PAT - .12, -90, .1)]; az.sitio = [(-9, (-.75, 0, 0), 0), (.3, (-1.5, 0, 0), .2), (GOL - .25, (-.35, 0, 0), .2), (GAN, (.5, 0, 0), .12)]; az.salta = [(Z[9] + .02, 2.4, max(.4, GOL - Z[9] - .02)), (GAN + .02, 1.7, .7)]; am.sitio = [(-9, (1.5, 0, 0), 0)] + [(Z[9] - .1, (1.5, 0, 0), 0), (GAN + .05, (4.2, 1.5, .3), .6)]; am.salta = [(GAN + .05, 3.0, .6)]
CTX = {n: letra(n, 1.7, mat("#ffd23f" if n != "15" else "#ff4a5a", .35, 0, .12), A_, (0, 0, -60), .35) for n in ("1", "2", "5", "10", "13", "14", "15")}
def actA(t):
    az.pon(t); am.pon(t); bA(.42 - .41 * su((t - .3) / .35), .62 if t < Z[9] else .62 * (1 - su((t - GOL) / .15) * .4) * (1 - su((t - GAN) / .2)), t); az.raiz.location.x += .03 * math.sin(t * 40) * (.95 < t < QUI); pop(s15, t, QUI + .1, Z[1], (0, -.6, 5.3), .9, -4, True); pop(sko, t, GAN + .18, 1e9, (0, -.6, 5.1), .95, -5, True); huA(t, GAN + .55, (4, 1.2, .3), 2.0)
    ev = H0 + N1 + HIT
    for j, f_ in enumerate(chA):
        L = [q for i, q in enumerate(ev) if i % 3 == j and q <= t] or ([.3] if j == 0 else []); q = L[-1] if L else -99; i = ev.index(q) if q in ev else 2; par = q >= Z[7] - .2 or q < Z[1]; f_(t, q if par or q >= Z[4] else -99, (-.55 + .1 * math.sin(i * 2), -.3, (2.35, 1.6, 3.0)[i % 3]), 1.0 if q < n1 - .05 else 2.0)
    if t >= Z[7] - .2: d_ = min([abs(t - q) for q in HIT]); az.raiz.location.x -= .16 * math.exp(-d_ * 16)
    ca_ = (QUI - .3 <= t < Z[1]) or (Z[4] <= t < Z[8]); lr.data.energy = 130 * ca_ * (1 + .3 * math.sin(t * 30))
    for i, o in enumerate(aur): u = (t * 2.2 + i * .618) % 1; o.location = (1.5 + .95 * math.cos(i * 2.4), .95 * math.sin(i * 2.4) * .6, 4.6 * u) if ca_ else (0, 0, -60)
    for i, o in enumerate(suo): u = (t * 1.6 + i * .2) % 1; o.location = (-1.5 + (.9 if i % 2 else -.9) * (.7 + .5 * u), -.6, 3.6 + .6 * u - 1.6 * u * u) if t < QUI or Z[7] - .2 < t < HIT[-1] else (0, 0, -60)
    act = None
    for n, q in zip(("1", "2", "5", "10", "13", "14", "15"), NUM):
        if q <= t < Z[8]: act = (n, q)
    for n, o in CTX.items(): s_ = back((t - act[1]) / .14) * (1.35 if n == "15" else 1) if act and act[0] == n else 0; o.location = (0, -.6, 4.75) if s_ > 0 else (0, 0, -60); o.scale = (max(.01, s_),) * 3
DECORADOS["A"] = (A_, actA, ("#ffb8b0", .4)); luz("AREA", (-6, -8, 9), 950, "#ffe0b8", 5, A_, (0, 0, 2)); luz("AREA", (8, -6, 6), 520, "#c08aff", 5, A_, (0, 0, 2)); luz("AREA", (0, 8, 9), 1000, "#ff8a60", 6, A_, (0, 0, 2))

# ================= B. California: la sala a reventar =================
B_ = vac((200, 0, 0)); fon(B_, "x_playa", em=1.0, y=50, w=170, h=130, z=34); caja((60, 44, .4), (0, 14, -.2), mat("#f0d8a0", .9), B_, 0); caja((60, 5, .1), (0, -1.6, .02), mat("#5a6072", .8), B_, 0)
def palmera(g, x, y, s=1.0):
    v = vac((x, y, 0), g, (0, 0, x * 20)); v.scale = (s,) * 3; [cil(.24 - .015 * k, .72, (.03 * k * k, 0, .35 + .66 * k), mat(("#a5744a", "#8f6238")[k % 2], .8), v, (0, 3 * k, 0), bev=.04) for k in range(8)]; h = vac((1.5, 0, 5.6), v); hj = [vac((0, 0, 0), h, (0, 0, 51 * k)) for k in range(7)]; [caja((.55, .9, .08), (0, -.5 - .72 * j, .22 - .2 * j * j), mat(("#3f9f5a", "#58b86c")[k % 2], .7), q, .03, (18 + 22 * j, 0, 0)) for k, q in enumerate(hj) for j in range(3)]; [bola(.2, (.25 * math.cos(a), .25 * math.sin(a), -.2), mat("#6a3f20", .6), h) for a in (0, 2, 4)]
    def f(t): h.rotation_euler = (R(4 * math.sin(t * 1.7 + x)), R(4 * math.sin(t * 1.3 + x)), 0)
    return f
pl = [palmera(B_, x, y, s) for x, y, s in ((-4.6, 3.0, 1.15), (4.7, 4.0, 1.25), (-7, 10, 1.4), (7.4, 11, 1.4))]; ed = vac((0, 5.6, 0), B_); caja((7.6, 4, 6.4), (0, 0, 3.2), mat("#ff8a6a", .7), ed, .3); caja((8.0, 4.4, .5), (0, 0, 6.5), mat("#ffffff", .6), ed, .12); pub = []; vn = [(x, z) for x in (-2.6, 0, 2.6) for z in (1.7, 4.4)]
for i, (x, z) in enumerate(vn):
    if (x, z) == (0, 1.7): caja((2.2, .1, 3.0), (0, -2.02, 1.5), mat("#2b1f3a", .5), ed, .04)
    else: caja((1.9, .1, 1.7), (x, -2.02, z), mat("#2b1f3a", .5), ed, .04)
for i, (x, z, n) in enumerate(((-2.6, 1.0, "fan1"), (2.6, 1.0, "fan2"), (-2.6, 3.7, "fan3"), (0, 3.7, "gri"), (2.6, 3.7, "fan4"), (-.55, 0, "riv"), (.6, 0, "fan1"))): q = Pj(n, ed, (x, -2.45, z - 1.5 if z else 0), 0, .62); q.emos = [(-9, "feliz", 0)]; pub.append(q)
fiesta(pub, Z[1] + .1, Z[2], .5, .35); s04 = letrero(B_, "x_2004", 2.8, 1.2, "#161828"); sto = letrero(B_, "x_torneo", 4.4, 1.12, "#ffd23f"); cfB = confeti(B_, n=70); vol = [Pj(n, B_, (0, 0, -60), 0, .72) for n in ("fan4", "gri")]
for q in vol: q.poses = [(-9, "volando", 0)]; q.emos = [(-9, "feliz", 0)]
def actB(t):
    [f_(t) for f_ in pl]; [q.pon(t) for q in pub]; b = .05 * abs(math.sin(t * 8)) + .1 * math.exp(-max(0, t - REVI) * 3) * (t > REVI); ed.scale = (1 + b, 1 + b * .6, 1 + b * .5); pop(s04, t, Z[1] + .08, REVI, (0, 1.2, 8.3), .95, -4, True); pop(sto, t, REVI, 1e9, (0, 1.2, 8.3), .92, 3, True); cfB(t, REVI)
    for i, q in enumerate(vol): q.pon(t); k = t - REVI - .15 * i; q.raiz.location = ((-1, 1)[i] * (.6 + 2.6 * k), 3.4 - 3.4 * k, max(0, 1 + 6.4 * k - 7 * k * k)) if k > 0 else (0, 0, -60); q.raiz.rotation_euler = (R(-200 * min(1, k)), 0, R((40, -40)[i]))
DECORADOS["B"] = (B_, actB, ("#e8f4ff", .42)); luz("AREA", (-7, -8, 11), 1250, "#fff0d2", 6, B_, (0, 1, 3)); luz("AREA", (8, -6, 7), 520, "#bcd4ff", 5, B_, (0, 1, 3)); luz("AREA", (0, 12, 13), 900, "#fff4e0", 6, B_, (0, 1, 3))

# ================= C. Las dos vidas, en grande =================
C_ = vac((400, 0, 0)); fon(C_, None, "#1f7a8a", .5, y=30, w=220, h=160); caja((60, 40, .4), (0, 12, -.2), mat("#2a94a4", .6), C_, 0); caja((2.3, 1.6, 4.0), (1.5, 1.0, 2.0), mat("#5fe070", .35, 0, .25), C_, .2); caja((2.3, 1.6, .16), (1.5, 1.0, 4.04), mat("#a8f8b0", .35, 0, .3), C_, .05); caja((.62, .62, .62), (-1.35, .2, .31), mat("#ff2a3a", .3, 0, .35), C_, .06); c1 = Pj("riv", C_, (1.5, 1.0, 3.72), 0, .74); c2 = Pj("jug", C_, (-1.35, .2, .62), 0, .86); plu = vac((0, 0, -60), C_); [caja((.09 + .2 * math.sin(k / 6 * math.pi), .02, .16), (.02 * k, 0, .15 * k), mat("#ffffff", .7), plu, .02, (0, 6 * k, 0)) for k in range(7)]; sro = letrero(C_, "x_rozar", 3.8, 1.25, "#ffffff"); [bola(.1, (rn.uniform(-6, 6), rn.uniform(4, 9), rn.uniform(1, 10)), mat("#7fe0e8", .4, 0, 1), C_) for _ in range(40)]
c1.poses = [(-9, "sent_explica", 0), (Z[2] + .7, "sent_arriba", .3)]; c1.emos = [(-9, "feliz", 0)]; c2.poses = [(-9, "flota", 0), (ROZ, "abraza", .15)]; c2.emos = [(-9, "nervio", 0), (ROZ, "susto", .1)]; c2.mira = [(-9, (.5, .4), 0), (ROZ - .1, (.2, .7), .2)]
def actC(t): c1.pon(t); c2.pon(t); c2.raiz.rotation_euler = (0, R(7 * math.sin(t * 5)), c2.raiz.rotation_euler.z); k = t - Z[2] - .5; plu.location = (-1.35 + .8 * math.sin(k * 2.4), -.5, 6.6 - 1.25 * k); plu.rotation_euler = (0, R(60 + 30 * math.sin(k * 2.4)), 0); pop(sro, t, ROZ, 1e9, (-.75, -.2, 6.1), .74, -4, True)
DECORADOS["C"] = (C_, actC, ("#b8f0f4", .4)); luz("AREA", (-6, -8, 9), 1000, "#fff0d8", 5, C_, (0, 1, 2)); luz("AREA", (7, -6, 6), 480, "#8fb8ff", 5, C_, (0, 1, 2)); luz("AREA", (0, 9, 10), 700, "#a0ffd0", 5, C_, (0, 1, 2))

# ================= D. La grada grita =================
D_ = vac((600, 0, 0)); cuarto(D_, 18, 14, 17, mat("#3a1c2a", .7), mat("#5a1c30", .8), zoc="#ffd23f"); tres(D_, e=(620, 420, 420), c=("#ffe0c0", "#ff9a80", "#ff6a90")); [caja((14, 1.8, .7 * (k + 1)), (0, 1.0 + 1.8 * k, .35 * (k + 1)), mat(("#8a2a40", "#a0344c")[k % 2], .7), D_, .05) for k in range(3)]; gd = []
for i in range(12): f_, c_ = divmod(i, 4); q = Pj(("gri", "fan1", "fan2", "fan3", "fan4", "tu", "riv", "fan1", "fan3", "fan4", "gri", "fan2")[i], D_, (-3.3 + 2.2 * c_ + (.6 if f_ % 2 else 0), .9 + 1.8 * f_, .7 * (f_ + 1)), 0, .86); q.poses = [(-9, "manos_arriba", 0)] + [(Z[3] + .07 * (i % 5) + .3 * j, ("golpe_arriba", "manos_arriba", "senala")[(i + j) % 3], .1) for j in range(6)]; q.emos = [(-9, ("enfado", "feliz")[i % 3 == 0], 0)]; q.salta = [(Z[3] + .05 * i + .45 * j, .35, .35) for j in range(4)]; gd.append(q)
gd[1].voz = "L"; focD = [luz("SPOT", (x, -2, 12), 1600, c, .4, D_, (x * .3, 3, 0), 40) for x, c in ((-5, "#ffd060"), (5, "#ff80a0"))]
def actD(t): [q.pon(t) for q in gd]
DECORADOS["D"] = (D_, actD, ("#ffc0c0", .34))

# ================= E. El escudo no basta =================
E_ = vac((800, 0, 0)); fon(E_, None, "#e8a020", .75, y=30, w=220, h=160); caja((60, 40, .4), (0, 12, -.2), mat("#f0b040", .6), E_, 0); eJ = Pj("azu", E_, (-1.5, .2, 0), 90, 1.0); cinta(eJ); esc = vac((-.3, .2, 1.9), E_); cil(1.5, .24, (0, 0, 0), mat("#9aa4bc", .3, .6), esc, (0, 90, 0), v=40); cil(1.2, .3, (0, 0, 0), mat("#3f7ae0", .35), esc, (0, 90, 0), v=40); bola(.36, (.16, 0, 0), mat("#ffd23f", .3, .4), esc); bt = []
for k in range(3): v = vac((0, 0, -60), E_); caja((1.0, .62, .5), (0, 0, 0), mat("#5a2a8a", .4), v, .2); caja((.5, .6, 1.0), (.32, 0, .5), mat("#5a2a8a", .4), v, .18); caja((1.1, .68, .14), (0, 0, -.28), mat("#ffffff", .5), v, .05); caja((2.8, .34, .34), (2.0, 0, .62), mat("#8b8f9c", .3, .7), v, .1); bt.append(v)
got = [bola(.1, (0, 0, -60), mat("#ff3a4a", .2, 0, 1.4), E_, (.8, .8, 1.3)) for _ in range(14)]; bot = vac((-1.5, .2, 5.4), E_); cil(.62, 1.5, (0, 0, 0), mat("#dff4ff", .05, 0, .1), bot, v=24); cil(.3, .4, (0, 0, .95), mat("#c79a5a", .7), bot, v=20); liq = cil(.55, 1.4, (0, -.12, -.02), mat("#ff3a4a", .2, 0, 1.0), bot, v=24); snv = letrero(E_, "x_nov", 4.0, 1.36, "#ffffff"); chE = chispa(E_)
eJ.poses = [(-9, "bloquea", 0)]; eJ.emos = [(-9, "nervio", 0), (PIER, "pena", .1)]; GP = [Z[5] + .15 + .27 * k for k in range(14)]
def actE(t):
    eJ.pon(t); L = [q for q in GP if q <= t]; q = L[-1] if L else -9; r_ = math.exp(-(t - q) * 12); eJ.raiz.location.x = -1.5 - .22 * r_; esc.location.x = -.3 - .25 * r_; esc.rotation_euler = (0, R(-8 * r_), 0); chE(t, q, (.1, -.2, 1.9 + .5 * math.sin(len(L) * 2)), .9)
    for i, v in enumerate(bt): d_ = min([abs(t - p_) for j, p_ in enumerate(GP) if j % 3 == i] or [9]); v.location = (.55 + 2.6 * min(1, d_ / .3), .1, (1.0, 1.9, 2.7)[i])
    a = max(.05, 1 - (t - Z[5]) / max(1, Z[6] - Z[5]) * 1.1); liq.scale.z = a; liq.location.z = -.02 - .7 * (1 - a); [setattr(o, "location", (-1.5 + .3 * math.sin(i * 2), -.4, 4.6 - 2.4 * ((t * 1.4 + i / 14) % 1)) if i % 2 == 0 or t > PIER else (0, 0, -60)) for i, o in enumerate(got)]; pop(snv, t, Z[5] + .3, PIER, (.6, -.4, 7.4), .95, -4, True)
DECORADOS["E"] = (E_, actE, ("#fff0c0", .42)); luz("AREA", (-6, -8, 9), 1000, "#fff0d8", 5, E_, (0, 0, 2)); luz("AREA", (7, -6, 6), 480, "#ffb0a0", 5, E_, (0, 0, 2)); luz("AREA", (0, 9, 10), 700, "#ffe0a0", 5, E_, (0, 0, 2))

# ================= F. La palanca gigante =================
F_ = vac((1000, 0, 0)); fon(F_, "x_noche", em=.8, y=36, w=160, h=130, z=30); caja((9, 6, 1.6), (0, 1.6, .8), mat("#d8262f", .3), F_, .3); caja((8.4, 5.4, .1), (0, 1.6, 1.62), mat("#1a1c2e", .35), F_, .04); caja((60, 40, .4), (0, 12, -.2), mat("#20204a", .6), F_, 0); pvt = vac((0, 1.4, 1.6), F_); cil(1.0, .2, (0, 1.4, 1.72), mat("#3a3f5a", .3, .5), F_, v=30); cil(.17, 3.4, (0, 0, 1.7), mat("#d8dce8", .15, .9), pvt); bola(.72, (0, 0, 3.7), mat("#e23b45", .15), pvt); [cil(.5, .3, (2.0 + .1 * (k % 3) + 1.15 * (k % 3) * .9, 1.9 - 1.3 * (k // 3), 1.8), mat(("#ffd23f", "#4fc3ff", "#5fe070", "#ff7ab0", "#ffffff", "#ff8a2f")[k], .25, 0, .3), F_, v=28) for k in range(6)]; fJ = Pj("jug", F_, (-1.35, 1.2, 1.66), 90, .8); bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=.07); aro = bpy.context.object; aro.data.materials.append(mat("#7fffd4", .3, 0, 5)); aro.parent = F_; aro.rotation_euler = (0, R(90), 0); pu_ = vac((0, 0, -60), F_); caja((1.0, .9, .9), (0, 0, 0), mat("#ffc21f", .4), pu_, .26); [caja((.24, .2, .3), (-.46, -.34 + .23 * k, .2), mat("#e0a010", .4), pu_, .07) for k in range(4)]; caja((1.8, .5, .5), (1.2, 0, 0), mat("#ffffff", .5), pu_, .14); TP = [Z[6] + .5 + .85 * k for k in range(8)]; chF = chispa(F_)
fJ.poses = [(-9, "abraza", 0)] + [x for q in TP for x in ((q - .1, "golpe", .08), (q + .2, "abraza", .2))]; fJ.emos = [(-9, "serio", 0)]
def actF(t):
    fJ.pon(t); d_ = min(TP, key=lambda q: abs(t - q)); k = t - d_; e = math.exp(-abs(k) * 9); pvt.rotation_euler = (0, R(24 * e), 0); fJ.raiz.location.x = -1.35 + .7 * e; nx = next((q for q in TP if q > t), TP[-1]); u = 1 - (nx - t) / .85; pu_.location = (5.2 - 3.0 * su(u), 1.4, 5.0) if u < 1 else (0, 0, -60); aro.location = (1.55, 1.4, 5.0); aro.scale = (1.9 - 1.1 * cl(u),) * 3; chF(t, d_ if k >= 0 else -9, (1.5, 1.0, 5.0), 1.4)
DECORADOS["F"] = (F_, actF, ("#a8b0ff", .34)); luz("AREA", (-6, -8, 9), 900, "#ffe6c8", 5, F_, (0, 1, 3)); luz("AREA", (7, -6, 6), 460, "#8f8aff", 5, F_, (0, 1, 3)); luz("AREA", (0, 9, 10), 800, "#ff80a0", 5, F_, (0, 1, 3)); luz("POINT", (1.5, .4, 5.0), 160, "#7fffd4", .4, F_)

# ================= G. «Me toca»: el jugador en su silla =================
G_ = vac((1200, 0, 0)); cuarto(G_, 14, 11, 17, mat("#1c2438", .6), mat("#16203a", .8), zoc="#4fc3ff"); tres(G_, e=(420, 420, 520), c=("#ffe6d0", "#4fc3ff", "#8a9cff")); [caja((.2, .1, 9), (x, 5.2, 6), mat("#4fc3ff", .3, 0, 3), G_, .02) for x in (-4.6, 4.6)]; caja((2.6, 1.2, .3), (0, -.55, 1.5), mat("#e6eaf4", .3), G_, .1); pg = vac((-.65, -.6, 1.66), G_); cil(.05, .5, (0, 0, .25), mat("#d8dce8", .15, .9), pg); bola(.17, (0, 0, .56), mat("#e23b45", .15), pg); [cil(.13, .1, (.15 + .32 * (k % 3), -.72 + .32 * (k // 3), 1.7), mat(("#ffd23f", "#4fc3ff", "#5fe070")[k % 3], .3, 0, .4), G_) for k in range(6)]; gJ = Pj("jug", G_, (0, .5, .1), 0, 1.0); gJ.voz = "H"; som = [Pj(n, G_, (x, 3.4, 0), 0, .95) for n, x in (("fan1", -2.8), ("fan3", 2.8), ("gri", -1.2), ("fan4", 1.3))]
gJ.poses = [(-9, "sentado", 0)]; gJ.emos = [(-9, "serio", 0), (Z[8] + .25, "pillo", .15)]; gJ.mira = [(-9, (0, -.4), 0), (Z[8] + .2, (0, 0), .12)]
for q in som: q.poses = [(-9, "casco", 0)]; q.emos = [(-9, "susto", 0)]
def actG(t): gJ.pon(t); [q.pon(t) for q in som]; pg.rotation_euler = (R(14 * math.sin(t * 9)), R(16 * math.cos(t * 7)), 0)
DECORADOS["G"] = (G_, actG, ("#90b8ff", .26))

# ================= H. El muro de teles, de noche =================
H_ = vac((1400, 0, 0)); fon(H_, "x_noche", em=1.0, y=50, w=180, h=130, z=36); caja((60, 40, .4), (0, 12, -.2), mat("#4a4468", .35), H_, 0); caja((13, 1.6, 11), (0, 5.4, 5.5), mat("#6a2f4a", .7), H_, .1); caja((9.4, .2, 7.4), (0, 4.6, 4.6), mat("#ffe0b0", .5, 0, .5), H_, .05); tvs = []
for f_ in range(4):
    for c_ in range(4): v = vac((-3.3 + 2.2 * c_, 4.2, 1.9 + 1.75 * f_), H_); caja((1.95, .7, 1.55), (0, 0, 0), mat(("#e6e0d0", "#2b2d3a", "#c4523c", "#3f80c4")[(f_ * 3 + c_) % 4], .4), v, .16); plano(1.55, 1.16, (0, -.37, 0), matimg("x_jugada", .3, 1.2), v); tvs.append(v)
caja((10, 2.2, .3), (0, 3.6, 9.0), mat("#ffd23f", .6), H_, .1, (18, 0, 0)); mir = [Pj(n, H_, (x, y, 0), g, e) for n, x, y, g, e in (("tu", -1.9, .4, 168, .82), ("fan2", 0, .8, 180, .86), ("gri", 1.9, .4, 192, .8), ("fan3", -3.4, 1.4, 160, .84), ("fan4", 3.4, 1.4, 200, .84))]
for i, q in enumerate(mir): q.poses = [(-9, "pie", 0), (Z[10] + .3 + .12 * i, "senala", .2), (JUGA + .06 * i, "triunfo", .15)]; q.emos = [(-9, "feliz", 0)]; q.salta = [(JUGA + .06 * i + .5 * j, .5, .4) for j in range(3)]
def actH(t): [q.pon(t) for q in mir]; [setattr(v, "scale", (1 + .06 * max(0, math.sin(t * 7 + i * .8)),) * 3) for i, v in enumerate(tvs)]
DECORADOS["H"] = (H_, actH, ("#a8a0f0", .34)); luz("AREA", (-6, -8, 8), 460, "#ffd9b0", 5, H_, (0, 1, 2)); luz("AREA", (7, -6, 6), 340, "#8f9cff", 5, H_, (0, 1, 2)); luz("AREA", (0, 3.4, 5), 380, "#ffe0a0", 5, H_, (0, -2, 1))

# ================= I. Cierre: tú, en el puf =================
I_ = hab(1600, "#e86a8a", "suelo_claro", 13, 9, 17, "#fff6e0", luces=dict(e=(600, 420, 300), c=("#fff0dc", "#ffc0d8", "#ffe0a0"))); ventana(I_, -3.6, 4.4, 5.6, 2.2, 2.8, "x_playa", 1.0); cuadro(I_, (3.7, 4.36, 5.8), "x_jugada", 2.0, 1.5); planta(I_, (4.4, 3.2, 0), 1.4); bola(1.25, (-1.45, .5, .55), mat("#8a5cf6", .8), I_, (1.15, 1.05, .62)); iJ = Pj("tu", I_, (-1.45, .1, .25), 14, .9); iM = mando(iJ.tr, (0, -.98, .5), (-24, 0, 0), "#f2f3f7", .92); iV = mando(I_, (0, 0, -60), (0, 0, 0), "#f2f3f7", 1.1); jI = juego(I_, 3.1); cI = confeti(I_, n=80); bI = barras(I_, 7.2, .6, .9)
iJ.poses = [(-9, "sent_mando", 0), (SUEL - .1, "sent_arriba", .1)]; iJ.emos = [(-9, "nervio", 0), (SUEL - .05, "susto", .08), (SUEL + .9, "pena", .2)]; iJ.mira = [(-9, (.3, .1), 0), (SUEL + .9, (0, 0), .2)]
def actI(t): iJ.pon(t); k = t - SUEL; iM.location.z = .5 if k < 0 else -60; iV.location = (-1.5 + .9 * k, -1.0 - 1.4 * k, max(.2, 2.4 + 6.4 * k - 7.5 * k * k)) if k > 0 else (0, 0, -60); iV.rotation_euler = (k * 9 if k < 1.05 else R(-90), k * 5 if k < 1.05 else 0, 0); bI(.012, 1, t); jI(t, Z[11] + .12, 1e9, (1.3, .3, .3), .92); cI(t, SUEL + .5)
DECORADOS["I"] = (I_, actI, ("#ffe0ec", .4))

q3 = lambda a, b, c: a <= b < c
PLANOS = [
 (0, 1.0, "A", cam((-.6, -7.4, 2.4), (-.2, -7.0, 2.6), (0, 0, 3.6), (0, 0, 3.6), 28, 29, 4)),
 (1.0, QUI - .15, "A", cam((-.4, -5.2, 2.5), (-.7, -4.5, 2.5), (-1.4, .1, 3.2), (-1.4, .1, 3.2), 27, 29, 2.6)),
 (QUI - .15, Z[1], "A", cam((.9, -8.4, 3.4), (.3, -7.6, 3.4), (0, .4, 3.6), (0, .4, 3.8), 28, 29, 4)),
 (Z[1], kw(1, "torneo", -.25), "B", cam((-3.0, -9.6, 2.2), (-1.8, -9.2, 2.4), (-1.2, 2, 4.9), (-.4, 2, 4.9), 25, 26, 5)),
 (kw(1, "torneo", -.25), REVI - .1, "B", cam((1.0, -5.0, 2.7), (.2, -4.4, 2.8), (.6, 3, 2.9), (-.2, 3, 3.0), 27, 28, 4)),
 (REVI - .1, Z[2], "B", cam((.8, -9.4, 3.2), (.3, -9.8, 3.4), (0, 2, 4.7), (0, 2, 4.8), 27, 27, 5)),
 (Z[2], ROZ, "C", cam((1.0, -8.4, 4.0), (.4, -7.8, 4.1), (0, .4, 3.9), (0, .4, 4.0), 28, 29, 4)),
 (ROZ, Z[3], "C", cam((-1.6, -6.2, 3.0), (-1.4, -5.4, 3.0), (-.8, .2, 3.5), (-.8, .2, 3.6), 28, 29, 3)),
 (Z[3], ACA, "D", cam((1.0, -5.8, 3.4), (.5, -5.2, 3.5), (0, 2, 3.6), (0, 2, 3.6), 29, 30, 4)),
 (ACA, Z[4], "D", cam((-1.6, -3.4, 3.4), (-1.2, -2.6, 3.4), (-1.0, 1.4, 3.1), (-1.0, 1.4, 3.1), 30, 33, 2.8)),
 (Z[4], PAT, "A", cam((-.1, -5.2, 2.5), (.4, -4.5, 2.6), (1.4, .1, 3.2), (1.45, .1, 3.3), 27, 28, 2.6)),
 (PAT, Z[5], "A", cam((-.9, -7.6, 2.2), (-.2, -6.8, 2.2), (.2, 0, 3.3), (.2, 0, 3.2), 28, 30, 4)),
 (Z[5], PIER, "E", cam((.8, -8.4, 3.0), (.3, -7.8, 3.0), (-.1, 0, 4.0), (-.1, 0, 4.0), 27, 28, 4)),
 (PIER, Z[6], "E", cam((-2.4, -5.2, 4.2), (-2.0, -4.6, 4.3), (-1.3, 0, 4.0), (-1.3, 0, 4.0), 29, 31, 3)),
 (Z[6], JUS, "F", cam((-1.8, -7.6, 4.0), (-.8, -7.2, 4.2), (.2, 1, 3.7), (.3, 1, 3.8), 28, 29, 4)),
 (JUS, Z[7], "F", cam((.2, -4.6, 5.0), (.4, -3.8, 5.0), (.7, 1.2, 4.7), (.8, 1.2, 4.7), 28, 30, 3)),
 (Z[7], NUM[2], "A", cam((-1.0, -7.2, 2.6), (-.7, -6.6, 2.6), (0, 0, 3.6), (0, 0, 3.6), 29, 30, 4)),
 (NUM[2], NUM[4], "A", cam((1.9, -6.0, 2.0), (1.5, -5.4, 2.1), (0, 0, 3.4), (0, 0, 3.5), 28, 30, 3.4)),
 (NUM[4], NUM[6], "A", cam((-2.6, -4.6, 3.6), (-2.3, -4.0, 3.7), (-.5, 0, 3.6), (-.4, 0, 3.7), 27, 29, 2.8)),
 (NUM[6], Z[8], "A", cam((.4, -7.0, 2.8), (.1, -5.6, 3.0), (0, 0, 3.9), (0, 0, 4.0), 29, 32, 4)),
 (Z[8], Z[9], "G", cam((.4, -5.0, 3.3), (.15, -3.7, 3.2), (0, .4, 3.0), (0, .4, 3.0), 32, 36, 2.2)),
 (Z[9], GAN, "A", cam((-.8, -8.4, 2.4), (-.2, -7.8, 2.6), (0, 0, 3.6), (0, 0, 3.4), 28, 29, 4)),
 (GAN, Z[10], "A", cam((1.2, -7.2, 1.7), (.6, -7.8, 1.8), (.4, 0, 3.7), (.3, 0, 3.9), 27, 27, 4)),
 (Z[10], JUGA, "H", cam((1.0, -9.0, 3.8), (.4, -8.4, 3.8), (0, 2, 4.4), (0, 2, 4.4), 28, 28, 5)),
 (JUGA, Z[11], "H", cam((-1.0, -7.0, 2.6), (-.4, -6.4, 2.6), (0, 2, 4.0), (0, 2, 4.0), 28, 29, 4)),
 (Z[11], SUEL - .1, "I", cam((.5, -7.6, 3.6), (.2, -7.0, 3.5), (0, 0, 3.5), (0, 0, 3.5), 29, 30, 4)),
 (SUEL - .1, FIN + 9, "I", cam((-.3, -7.4, 3.2), (0, -7.0, 3.1), (0, 0, 3.3), (0, 0, 3.2), 29, 30, 4)),
]
