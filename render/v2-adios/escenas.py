# El juego que te pide borrar tu partida. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; BOR = kw(0, "borres", -.25); CRD = kw(1, "créditos", -.25); DIS = kw(1, "disparan", -.35); MUE = kw(2, "mueres", -.2); MU2 = kw(2, "morir", -.35); MEN = kw(3, "mensaje", -.3); AYU = kw(3, "ayudarte", -.5); EST = kw(4, "estamos", -.2); LLE = kw(5, "jugadores", -.4); PAR = kw(5, "parar", -.2); PRE = kw(6, "pregunta", -.3); COS = kw(7, "costará", -.3); NAV = kw(9, "nave", -.3); BO2 = kw(9, "borró", -.25); SI = TT[10] + FR[10]["w"][-1][1] - .1; ALG = kw(11, "alguien", -.2); SOL = kw(11, "solo", -.4)
CG = ("#ff7ab0", "#4fc3ff", "#ffd23f", "#7de07a", "#a458ff", "#ff8a2f", "#ff5a6a", "#7fe0d0")
TIPO.update(ella=dict(ropa="#e8e2d2", ropa2="#c4b89a", pant="#3a3a4a", pelo="#b5532a", piel="#f4cfa8", zap="#3a3a4a", corte="coleta"), otro=dict(ropa="#4f7ae8", ropa2="#ffffff", pant="#33406e", pelo="#1b1b22", piel="#a86a44", zap="#ffffff", corte="afro"))
for i, c in enumerate(CG): TIPO[f"p{i}"] = dict(ropa=c, ropa2="#ffffff", pant="#33406e", pelo=("#1b1b22", "#d2a14c", "#5a3a22", "#b5532a")[i % 4], piel=("#f2c79b", "#a86a44", "#e8b48a", "#c98a62")[i % 4], zap="#ffffff", corte=("corto", "melena", "afro", "revuelto")[i % 4])
def navecita(p, col="#ffffff", s=1.0, em=.5):   # flecha blanca inventada, mira a +Z
    v = vac((0, 0, -60), p); v.scale = (s,) * 3; m = mat(col, .35, 0, em); cil(.3, .9, (0, 0, .35), m, v, r2=.02, v=4); [caja((.16, .16, .62), (x * .3, 0, -.02), m, v, .04, (0, x * 26, 0)) for x in (-1, 1)]; bola(.14, (0, -.16, .16), mat("#7fe8ff", .1, 0, 3), v); bola(.13, (0, 0, -.34), mat("#ffb03f", .2, 0, 7), v, (1, 1, 1.8)); return v

# ================= A. La estantería de recuerdos y la goma =================
A_ = vac((0, 0, 0)); cuarto(A_, 14, 9, 17, mat("#c8a070", .5), mat("#3a5a8a", .8), zoc="#ffffff"); tres(A_, e=(620, 440, 340), c=("#fff4e0", "#c0d8ff", "#ffc0d8")); [caja((6.6, 1.2, .2), (0, 3.4, z), mat("#ffffff", .5), A_, .05) for z in (2.2, 4.5, 6.8)]; [caja((.2, 1.2, 7.4), (x, 3.4, 3.7), mat("#ffffff", .5), A_, .05) for x in (-3.4, 3.4)]; rec = []
for k in range(6):
    v = vac((-1.7 + 3.4 * (k % 2), 2.9, (6.9, 4.6, 2.3)[k // 2]), A_); m = mat(CG[k], .35, 0, .05); caja((2.4, .12, 1.05), (0, 0, .1 + .55), mat("#ffffff", .5), v, .05); plano(2.3, .98, (0, -.08, .65), matimg(f"x_g{k}", .5, .25), v); bola(.24, (.92, -.1, 1.36), m, v); rec.append((v, tuple(v.location)))
goma = vac((0, 0, 0), A_); caja((1.7, 1.0, 1.5), (0, 0, 0), mat("#ff9ac0", .7), goma, .18); caja((1.74, 1.04, 1.7), (0, 0, 1.5), mat("#4f7ae8", .5), goma, .08); caja((1.76, 1.06, .3), (0, 0, 1.5), mat("#ffffff", .5), goma, .06); vir = [caja((.2, .07, .07), (0, 0, -60), mat("#ff9ac0", .8), A_, .02) for _ in range(46)]; aE = Pj("ella", A_, (-1.5, -.6, 0), 170, .92); sbo = letrero(A_, "x_borrar", 4.2, 1.39, "#ffffff"); TG = [.3 + (Z[1] - .7) * k / 6 for k in range(6)]
aE.poses = [(-9, "saluda", 0), (.35, "manos_arriba", .1), (BOR, "casco", .15)]; aE.emos = [(-9, "feliz", 0), (.3, "susto", .08)]; aE.giros = [(-9, 160, 0), (BOR, 14, .2)]
def actA(t):
    aE.pon(t); k = max(0, min(5.99, (t - TG[0]) / (TG[1] - TG[0]))) if t > TG[0] else 0; i = int(k); u = k - i; x, y, z = rec[i][1]; w = math.sin(t * 34); nx, _, nz = rec[min(5, i + 1)][1]; s = su((u - .75) / .25); goma.location = (x + (nx - x) * s + .7 * w * (u < .8), 2.0, (z + .75) + (nz - z) * s + .2 * abs(w)) if t > .12 else (x, 2.0, z + .75 + 5 * (1 - t / .12)); goma.rotation_euler = (R(-24), R(14 * w), 0)
    for j, (v, p_) in enumerate(rec): q = cl((t - TG[j]) / ((TG[1] - TG[0]) * .7)); v.scale = (max(.001, 1 - q), 1, max(.001, 1 - q * q)); v.location = (p_[0] + .05 * math.sin(t * 60) * (0 < q < 1), p_[1], p_[2])
    for j, o in enumerate(vir): a = (t * 1.9 + j * .618) % 1; o.location = (x + 1.2 * math.sin(j * 2.4), 1.9 - 1.0 * a, z + .5 + .6 * math.cos(j) - 4.5 * a * a) if t > .3 else (0, 0, -60); o.rotation_euler = (t * 8 + j, t * 6, j)
    pop(sbo, t, BOR, 1e9, (0, -.2, 5.7), .9, -4, True)
DECORADOS["A"] = (A_, actA, ("#d8e4ff", .36))

# ================= B. Los créditos disparan =================
B_ = vac((200, 0, 0)); fon(B_, "x_osc", em=1.0, y=16, w=80, h=70, z=8); lt = []; rr = random.Random(5)
for k in range(9): w1, w2 = rr.uniform(.9, 1.9), rr.uniform(.9, 1.9); v = vac((0, 0, 0), B_); [caja((w, .24, .34), (x * (w / 2 + .18), 0, 0), mat(c, .5, 0, .5), v, .1) for x, w, c in ((-1, w1, "#ffffff"), (1, w2, "#e8dcc0"))]; lt.append(v)
scr = letrero(B_, "x_cred", 3.4, 1.13, "#1a1c30"); nvB = navecita(B_, "#ffffff", 1.15); amg = [navecita(B_, CG[k], .95) for k in range(8)]; blB = [bola(.17, (0, 0, -60), mat(("#ff9a5a", "#c07aff")[k % 2], .3, 0, 3), B_) for k in range(110)]; exB = boom(B_, 26, .26); exM = boom(B_, 30, .24); smu = letrero(B_, "x_muere", 3.0, 1.1, "#ffffff"); aro = cil(1.0, .05, (0, 0, -60), mat("#7fe8ff", .2, 0, 2), B_, (90, 0, 0), v=40); tiB = [caja((.07, .07, .5), (0, 0, -60), mat("#7fe8ff", .3, 0, 6), B_, 0, seg=1) for _ in range(40)]; exL = [boom(B_, 14, .22) for _ in range(4)]; MUER = [MUE, MU2 - .75, MU2 + .05]; stB = lluvia(B_, lambda k: bola(rn.choice((.03, .05, .08)), (0, 0, 0), mat("#c8d0ff", .4, 0, 4), B_), 90, (-6, 6), (3, 9), (-6, 14), 5); vic = confeti(B_, n=60, y=(-1, 1)); destB = luz("POINT", (0, -2, 1.5), 0, "#ffb060", .5, B_)
def pos_n(t): return (1.5 * math.sin(t * 2.3) + .5 * math.sin(t * 5.1), .35 * math.sin(t * 3.1))
def actB(t):
    solo = t < Z[3]; tz_ = t if t < Z[4] else t; gana = Z[6] - .5; L = [q for q in MUER if q <= t]; m = L[-1] if L else -9; viva = not (solo and 0 <= t - m < .42); x, dz = pos_n(t); fin = t > gana
    nvB.location = (x, 0, 1.2 + dz) if viva else (0, 0, -60); nvB.rotation_euler = (0, R(16 * math.cos(t * 2.3)), 0); xm, zm = pos_n(m); exB(t, m, (xm, -.2, 1.3 + zm), 2.4, .55); destB.data.energy = 900 * math.exp(-max(0, t - m) * 6) * (0 <= t - m < 1)
    for k, v in enumerate(lt): z = 10.2 - ((t * .85 + k * 1.05) % 9.4); v.location = ((.3 * math.sin(t * 1.4 + k)), .2, max(3.4, z) if not fin else z + 9 * (t - gana)) if t > Z[1] + .9 or not solo else (0, 0, -60); v.scale = (1 + .06 * math.sin(t * 20 + k),) * 3
    dens = 34 if t < DIS else 70 if solo else 110
    for i, o in enumerate(blB):
        u = (t * (.42 if solo else .5) + i * .6180339) % 1; a = -math.pi / 2 + 1.15 * math.sin(i * 1.37 + t * .2); sx = 2.6 * math.sin(i * 2.4); px, pz = sx + 7.5 * u * math.cos(a), 7.4 - .5 * math.cos(i) + 8.0 * u * math.sin(a); vis = i < dens and (t > DIS - .1 or not solo) and not fin
        if vis and not solo and t > PAR and pz < 3.1 + .5 * math.cos(px * .8): vis = False
        o.location = (px, 0, pz) if vis else (0, 0, -60)
    for i, v in enumerate(amg): a = i / 8 * math.pi * 1.0; q = back((t - LLE - .09 * i) / .4); tx, tz2 = 2.9 * math.cos(a) * .95, 1.9 + 1.25 * math.sin(a); sx = 7 * (1 if i % 2 else -1); v.location = (sx + (tx + .2 * math.sin(t * 4 + i) - sx) * q, -.05, -1 + (tz2 + .12 * math.sin(t * 5 + i) + 1) * q + (14 * (t - gana - .1) ** 2 if t > gana + .1 else 0)) if q > 0 and not solo else (0, 0, -60); v.rotation_euler = (0, R(12 * math.sin(t * 4 + i)), 0)
    for i, o in enumerate(tiB): u = (t * 2.4 + i * .1) % 1; e = i % 9; bx = x if e == 8 else amg[e].location.x; bz = 1.6 if e == 8 else amg[e].location.z + .5; o.location = (bx, 0, bz + 8 * u) if ((not solo and t > LLE + .8) or (e == 8 and viva and (t > CRD or not solo))) and not fin and bz > 0 else (0, 0, -60)
    for j, f_ in enumerate(exL): f_(t, gana + .12 * j, ((-2, 1.6, -.6, 2.4)[j], 0, (6.4, 5.2, 7.4, 7.0)[j]), 2.4, .7)
    stB(t); vic(t, gana + .1); pop(scr, t, Z[1] + .1, DIS - .1, (0, -.4, 7.2), .95, -4, True); pop(smu, t, MU2 - .1, Z[3], (0, -.8, 4.4), .95, -5, True); aro.location = (0, 0, -60)
DECORADOS["B"] = (B_, actB, ("#a0a0d8", .34)); luz("AREA", (-5, -9, 8), 780, "#fff0e0", 5, B_, (0, 0, 4)); luz("AREA", (6, -7, 3), 380, "#a0a8ff", 5, B_, (0, 0, 4))

# ================= C. El mensaje, y la gente del mundo =================
C_ = vac((400, 0, 0)); fon(C_, "x_noche", em=1.0, y=40, w=130, h=100, z=26); caja((60, 40, .4), (0, 12, -.2), mat("#3a3a70", .5, .1), C_, 0); cH = Pj("ella", C_, (0, -.4, 0), 0, .95); rst = [caja((rn.uniform(.2, .6), rn.uniform(.2, .5), rn.uniform(.15, .4)), (rn.uniform(-2.6, 2.6), rn.uniform(-1.4, 1.6), .14), mat(rn.choice(("#ffffff", "#c8ccd8", "#7fe8ff")), .5), C_, .05, (rn.uniform(-30, 30), rn.uniform(-30, 30), rn.uniform(0, 180))) for _ in range(16)]; hum = vapor(C_, (1.4, .6, .2), 8, .5, 2.6, .5, .4); sob = vac((0, 0, -60), C_); caja((1.9, .14, 1.25), (0, 0, 0), mat("#ffffff", .5, 0, .5), sob, .05); [caja((1.1, .04, .06), (x * .44, -.09, .18), mat("#b8c0e0", .5), sob, 0, (0, x * 36, 0)) for x in (-1, 1)]; corazon(sob, .22, "#ff4a6a", .6).location = (0, -.16, -.12); lso = luz("POINT", (0, -1.0, 5), 0, "#a8d8ff", .5, C_); say = letrero(C_, "x_ayuda", 4.2, 1.6, "#ffffff"); mar = []
for i in range(8):
    a = math.radians(-14 + 208 * i / 7); v = vac((3.0 * math.cos(a) * .92, 1.8, 3.7 + 2.9 * math.sin(a)), C_); cil(.98, .12, (0, .1, 0), mat("#ffffff", .4, 0, .4), v, (90, 0, 0), v=36); cil(.88, .14, (0, .08, 0), mat(CG[(i + 3) % 8], .5, 0, .5), v, (90, 0, 0), v=36); q = Pj(f"p{i}", v, (0, -.02, -1.45), 0, .56); q.poses = [(-9, "saluda" if i % 2 else "triunfo", 0), (EST + .05 * i, "manos_arriba" if i % 2 else "saluda", .15)]; q.emos = [(-9, "feliz", 0)]; mar.append((v, q))
mar[3][1].voz = "L"; brC = [bola(.05, (rn.uniform(-5, 5), rn.uniform(-1, 5), rn.uniform(.5, 8)), mat("#a8e0ff", .3, 0, 6), C_) for _ in range(40)]
cH.poses = [(-9, "vencida", 0), (MEN + .2, "casco", .3), (AYU, "manos_arriba", .2), (EST, "triunfo", .2)]; cH.emos = [(-9, "pena", 0), (MEN + .1, "susto", .15), (Z[4], "feliz", .15)]; cH.mira = [(-9, (0, -.5), 0), (MEN, (0, .7), .2)]
def actC(t):
    cH.pon(t); hum(t); u = back((t - MEN + .1) / .7); sob.location = (0, -.1, 9 - 3.6 * u + .1 * math.sin(t * 3)) if t > MEN - .1 and t < AYU else (0, 0, -60); sob.rotation_euler = (0, R(6 * math.sin(t * 3)), 0); lso.data.energy = 300 * su((t - MEN) / .4); pop(say, t, AYU, Z[4] - .02, (0, -.2, 6.0), .95, -3, True)
    for i, (v, q) in enumerate(mar): s = back((t - Z[4] - .05 * i) / .25); v.scale = (max(.001, s),) * 3; q.pon(t)
DECORADOS["C"] = (C_, actC, ("#a8a8f0", .32)); luz("AREA", (-6, -8, 9), 620, "#ffe0d0", 5, C_, (0, 0, 2)); luz("AREA", (7, -6, 6), 400, "#8f9cff", 5, C_, (0, 0, 2)); luz("AREA", (0, 8, 9), 500, "#ff9ac0", 5, C_, (0, 0, 3))

# ================= D. La pregunta =================
D_ = vac((600, 0, 0)); fon(D_, "x_gris", em=.95, y=30, w=140, h=100, z=24); caja((60, 40, .4), (0, 12, -.2), matimg("x_suelo", .6, 0, False, (6, 4)), D_, 0); [caja((1.2, 1.2, 14), (x, y, 7), mat("#d8d0bc", .7), D_, .08) for x in (-6, 6) for y in (4, 9, 14)]; cub = vac((0, 3.6, 5.0), D_); caja((1.9, 1.7, 1.5), (0, 0, 0), mat("#4a4a5a", .4, .3), cub, .2); caja((1.5, .1, 1.0), (0, -.86, 0), mat("#14161f", .2), cub, .08); oD = ojos(cub, 1.1, "#e8a23f", 0); oD.v.location = (0, -.94, .05); [caja((.3, .3, .16), (x, 0, -.85), mat("#7fe8ff", .3, 0, 4), cub, .05) for x in (-.5, .5)]; cil(.05, .5, (0, 0, .95), mat("#4a4a5a", .4, .3), cub); bola(.13, (0, 0, 1.24), mat("#ff5a5a", .3, 0, 4), cub); D2 = Pj("ella", D_, (0, -.5, 0), 0, 1.0); D2.voz = "H"; bts = []
for x, n, c in ((-1.45, "x_nob", "#d62836"), (1.45, "x_si", "#3cb060")): v = vac((x, 1.4, 0), D_); caja((1.5, 1.0, 1.6), (0, 0, .8), mat("#e8e0cc", .6), v, .1); b = vac((0, 0, 1.6), v); cil(.56, .34, (0, 0, .12), mat(c, .25, 0, .3), b, v=32, bev=.08); s_ = plano(1.1, .86, (0, -.52, .85), matimg(n, .5, .2), v); bts.append(b)
std = letrero(D_, "x_todo", 3.2, 1.32, "#161828"); d3 = [vac((0, 0, -60), D_) for _ in range(6)]; [(caja((1.6, .08, .7), (0, .05, 0), mat("#ffffff", .5), v, .03), plano(1.54, .66, (0, 0, 0), matimg(f"x_g{k}", .5, .3), v)) for k, v in enumerate(d3)]; ondD = [bola(.06, (0, 0, -60), mat("#5fe090", .3, 0, 6), D_) for _ in range(30)]
D2.poses = [(-9, "pie", 0), (Z[8] - .03, "explica", .1), (Z[10] - .03, "pecho", 0), (SI - .15, "golpe", .1)]; D2.emos = [(-9, "nervio", 0), (Z[8], "susto", .08), (Z[10] - .03, "pena", 0), (SI - .1, "feliz", .15)]; D2.giros = [(-9, 180, 0), (Z[8] - .03, 0, 0), (Z[10] - .03, 0, 0), (SI - .3, 100, .15)]; D2.sitio = [(-9, (0, -.5, 0), 0), (Z[10] - .03, (.1, 1.3, 0), 0)]; D2.anda = [(Z[6], PRE, 5)]
cub["v"] = 1
def actD(t):
    D2.pon(t); cub.location = (0, 3.6 - (1.6 if Z[7] <= t < Z[8] else 0), (5.0 if t < Z[7] else 4.6) + .14 * math.sin(t * 2.2)); cub.rotation_euler = (R(8), R(4 * math.sin(t * 1.7)), 0); oD(t, 0, -.4, 0); pop(std, t, Z[8] + .05, Z[9], (0, 1.0, 6.0), .9, -4, True); k = t - SI; bts[1].location.z = 1.6 - .16 * (k > 0); bts[0].location.z = 1.6
    for i, v in enumerate(d3): a = t * 1.1 + i * 1.047; v.location = (2.5 * math.cos(a), 2.6 + 1.6 * math.sin(a), 6.7 + .2 * math.sin(t * 2 + i)) if COS - .1 < t < Z[8] - .02 else (0, 0, -60)
    for i, o in enumerate(ondD): u = k / .7; a = i * .2094; o.location = (1.45 + 2.2 * u * math.cos(a), 1.4 + 2.2 * u * math.sin(a), 2.0 + 1.2 * u) if 0 < u < 1 else (0, 0, -60)
DECORADOS["D"] = (D_, actD, ("#fff4e4", .46)); luz("AREA", (-6, -8, 10), 1000, "#fff4e4", 6, D_, (0, 1, 2)); luz("AREA", (7, -6, 6), 420, "#c0d0ff", 5, D_, (0, 1, 2)); luz("AREA", (0, 9, 11), 700, "#ffe8c0", 5, D_, (0, 1, 2))

# ================= E. Los que borraron la suya: luces que suben =================
E_ = vac((800, 0, 0)); fon(E_, "x_noche", em=1.0, y=60, w=200, h=150, z=40); caja((70, 60, .4), (0, 20, -.2), mat("#4a5a8a", .9), E_, 0); [montana(E_, *q) for q in ((-15, 46, 12, 10, "#4a4a80", "#8a8ac0"), (13, 48, 14, 13, "#3f4076", "#8a8ac0"))]; sE = [Pj(f"p{i}", E_, (-3.0 + 2.0 * (i % 4) + (.9 if i > 3 else 0), .2 + 1.9 * (i // 4), 0), 0, .84) for i in range(8)]; nvE = [navecita(E_, CG[i], .62, .7) for i in range(8)]; lE = [luz("POINT", (0, 0, -60), 34, CG[i], .3, E_) for i in range(8)]; far = [bola(.09, (0, 0, -60), mat("#ffe9b0", .3, 0, 7), E_) for _ in range(60)]; sdo = letrero(E_, "x_dono", 4.0, 1.32, "#ffffff")
for i, q in enumerate(sE): q.poses = [(-9, "ofrece", 0), (NAV + .1 * i, "saluda", .2)]; q.emos = [(-9, "feliz", 0)]; q.mira = [(-9, (0, -.2), 0), (NAV + .1 * i, (0, .8), .3)]
def actE(t):
    for i, (q, v, l) in enumerate(zip(sE, nvE, lE)): q.pon(t); k = max(0, t - NAV - .1 * i); x, y = q.base.x, q.base.y; v.location = (x + .45 + .2 * math.sin(t * 2 + i) * min(1, k), y - .75, 2.05 + .08 * math.sin(t * 4 + i) + 1.5 * k + .9 * k * k); l.location = (v.location.x, v.location.y - .3, v.location.z)
    for i, o in enumerate(far): u = (t * .09 + i * .618) % 1; o.location = (16 * math.sin(i * 2.4), 12 + 18 * ((i * .37) % 1), 20 * u) if t > BO2 - .6 else (0, 0, -60)
    pop(sdo, t, BO2, 1e9, (0, 2.6, 6.9), 1.05, -3, True)
DECORADOS["E"] = (E_, actE, ("#a0a0f0", .32)); luz("AREA", (-6, -8, 9), 680, "#ffd8c0", 5, E_, (0, 1, 2)); luz("AREA", (7, -6, 6), 420, "#8f9cff", 5, E_, (0, 1, 2)); luz("AREA", (0, 10, 9), 600, "#ff9ac0", 5, E_, (0, 1, 2))

# ================= F. Cierre: a los dos lados del mundo =================
F_ = vac((1000, 0, 0)); [caja((7, .3, 17), (x, 4.6, 8.5), mat(c, .8), F_, 0) for x, c in ((-3.5, "#5a4a8a"), (3.5, "#2f7a8a"))]; [caja((7, 14, .3), (x, 0, -.15), mat(c, .6), F_, 0) for x, c in ((-3.5, "#8a6a4a"), (3.5, "#a5845a"))]; caja((.24, 3.4, 17), (0, 3.0, 8.5), mat("#ffffff", .5), F_, .04); tres(F_, e=(520, 420, 320), c=("#ffe6d0", "#b0c8ff", "#ffc0d8")); f1 = Pj("ella", F_, (-1.75, -.1, 0), 12, .92); f2 = Pj("otro", F_, (1.75, -.1, 0), -12, .9); m1 = monitor(F_, (-2.2, 3.4, 5.2), ["x_vacia"], 0, 1.0, False, .9); m2 = monitor(F_, (2.2, 3.4, 5.2), ["x_ayu"], 0, 1.0, False, 1.3); [caja((2.4, 1.2, .16), (x, 3.7, 5.1), mat("#ffffff", .5), F_, .04) for x in (-2.2, 2.2)]; nF = navecita(F_, "#ffffff", .8, .8); est = [bola(.06, (0, 0, -60), mat("#ffe9b0", .3, 0, 7), F_) for _ in range(20)]; jF = juego(F_, 2.8); cF = confeti(F_, n=90)
f1.poses = [(-9, "pecho", 0), (SOL + .3, "saluda", .2)]; f1.emos = [(-9, "feliz", 0)]; f1.mira = [(-9, (0, 0), 0), (ALG, (.8, .4), .2)]; f2.poses = [(-9, "triste", 0), (ALG + .5, "manos_arriba", .2), (SOL + .2, "triunfo", .15)]; f2.emos = [(-9, "pena", 0), (ALG + .4, "susto", .1), (SOL, "feliz", .15)]; f2.salta = [(SOL + .2 + .5 * k, .5, .4) for k in range(3)]; f2.mira = [(-9, (0, -.4), 0), (ALG + .3, (-.4, .8), .15)]
def actF(t):
    f1.pon(t); f2.pon(t); u = su((t - ALG + .1) / .9); nF.location = (-1.6 + 3.3 * u, -.5, 4.3 + 1.5 * math.sin(u * math.pi) + .08 * math.sin(t * 4)) if t > ALG - .1 else (0, 0, -60); nF.rotation_euler = (0, R(60 * (1 - u) * (u > 0) + 0), 0)
    for i, o in enumerate(est): q = cl(u - .03 * i); o.location = (-1.6 + 3.3 * q + .1 * math.sin(i * 3), -.4, 4.3 + 1.5 * math.sin(q * math.pi) - .1 + .1 * math.cos(i * 2)) if 0 < u < 1 else (0, 0, -60)
    jF(t, SOL - .1, 1e9, (0, .3, .3), .95); cF(t, SOL + .2)
DECORADOS["F"] = (F_, actF, ("#e8e0ff", .36))

PLANOS = [
 (0, BOR - .1, "A", cam((1.0, -7.4, 4.2), (.4, -6.6, 4.3), (0, 2, 4.6), (0, 2, 4.4), 27, 28, 5)),
 (BOR - .1, Z[1], "A", cam((-.8, -8.4, 3.4), (-.3, -7.8, 3.5), (0, 1.4, 4.0), (0, 1.4, 4.1), 28, 29, 4)),
 (Z[1], Z[1] + 1.5, "B", cam((1.6, -6.6, .4), (.9, -6.8, .6), (0, 0, 2.3), (0, 0, 2.6), 28, 28, 5)),
 (Z[1] + 1.5, DIS, "B", cam((.6, -12.4, 4.0), (.2, -11.6, 4.0), (0, 0, 4.4), (0, 0, 4.4), 29, 30, 8)),
 (DIS, Z[2], "B", cam((-1.4, -10.0, .6), (-.6, -10.6, .8), (0, 0, 3.9), (0, 0, 4.0), 28, 28, 8)),
 (Z[2], MU2 - .8, "B", cam((.6, -8.0, 1.6), (.3, -7.4, 1.6), (0, 0, 2.7), (0, 0, 2.7), 28, 29, 6)),
 (MU2 - .8, Z[3], "B", cam((-.4, -10.8, 3.0), (0, -10.2, 3.0), (0, 0, 3.6), (0, 0, 3.6), 28, 29, 8)),
 (Z[3], AYU, "C", cam((1.2, -7.8, 2.4), (.5, -7.4, 2.6), (0, 0, 3.7), (0, 0, 4.0), 28, 29, 4)),
 (AYU, Z[4], "C", cam((-.8, -6.4, 2.6), (-.3, -6.0, 2.7), (0, 0, 4.0), (0, 0, 4.1), 28, 29, 4)),
 (Z[4], Z[5], "C", cam((.6, -9.6, 3.6), (.2, -8.8, 3.6), (0, 1, 4.0), (0, 1, 4.1), 28, 29, 5)),
 (Z[5], PAR - .1, "B", cam((-1.0, -11.0, 2.0), (-.3, -10.4, 2.2), (0, 0, 3.6), (0, 0, 3.6), 28, 29, 8)),
 (PAR - .1, Z[6] - .55, "B", cam((1.2, -9.0, 1.0), (.5, -8.6, 1.2), (0, 0, 3.3), (0, 0, 3.4), 27, 28, 7)),
 (Z[6] - .55, Z[6] + .75, "B", cam((0, -11.4, 3.2), (0, -12.2, 3.4), (0, 0, 4.2), (0, 0, 4.4), 28, 28, 8)),
 (Z[6] + .75, Z[7], "D", cam((1.0, -7.4, 3.0), (.4, -6.8, 3.0), (0, 1.4, 3.8), (0, 1.4, 4.0), 28, 29, 5)),
 (Z[7], COS - .1, "D", cam((-.9, -1.6, 4.3), (-.5, -1.0, 4.3), (0, 2, 4.7), (0, 2, 4.7), 25, 27, 3)),
 (COS - .1, Z[8], "D", cam((.8, -7.4, 3.4), (.3, -6.8, 3.4), (0, 2, 4.8), (0, 2, 4.9), 27, 28, 5)),
 (Z[8], Z[9], "D", cam((.4, -5.6, 3.1), (.2, -5.0, 3.1), (0, -.2, 3.6), (0, -.2, 3.6), 29, 31, 3)),
 (Z[9], NAV + .1, "E", cam((-1.4, -8.4, 3.0), (-.8, -8.0, 3.0), (-.4, 1, 3.4), (-.3, 1, 3.5), 28, 29, 5)),
 (NAV + .1, Z[10], "E", cam((1.0, -9.4, 2.4), (.3, -9.8, 2.6), (0, 1, 3.9), (0, 1, 4.3), 28, 28, 5)),
 (Z[10], SI - .25, "D", cam((-.5, -3.8, 3.3), (-.2, -3.0, 3.3), (.05, 1.3, 3.2), (.05, 1.3, 3.2), 30, 33, 2.4)),
 (SI - .25, Z[11], "D", cam((-.6, -5.4, 3.2), (-.2, -5.0, 3.2), (.7, 1.4, 2.8), (.8, 1.4, 2.8), 28, 29, 3)),
 (Z[11], kw(11, "en", -.1), "F", cam((-2.3, -6.0, 3.6), (-2.0, -5.4, 3.6), (-1.5, 0, 3.45), (-1.5, 0, 3.4), 28, 29, 4)),
 (kw(11, "en", -.1), SOL - .15, "F", cam((2.4, -6.4, 3.4), (1.8, -5.8, 3.4), (1.3, 0, 3.0), (1.2, 0, 3.0), 28, 29, 4)),
 (SOL - .15, FIN + 9, "F", cam((.4, -7.6, 3.0), (0, -7.1, 3.0), (0, 0, 3.0), (0, 0, 3.0), 29, 30, 4)),
]
