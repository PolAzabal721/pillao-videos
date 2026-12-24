# Minas o niños. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "lucha.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; ELI = kw(0, "arma", -.3); SAL = kw(0, "salvar", -.3); PLN = kw(1, "galaxia", -.2); HOS = kw(2, "otro", -.3); PRE = kw(2, "premio", -.55); FIJ = kw(3, "fijo", -.15); MAP = kw(4, "miran", -.2); TOD = kw(5, "todos", -.15); LIB = kw(6, "libre", -.25); ONC = kw(7, "cuatro", -.2); NOS = kw(8, "nos", -.15); VDD = kw(9, "verdad", -.3); QUE = kw(10, "quedaron", -.25); CONT = kw(10, "contentos", -.3)
AZ, NA = "#2f5fd0", "#ff8a2f"
TIPO.update(sol=dict(ropa="#2f3f78", ropa2="#ff8a2f", pant="#26305a", pelo="#2b1c12", piel="#f2c79b", zap="#1c2038", corte="corto"), sol2=dict(ropa="#2f3f78", ropa2="#ff8a2f", pant="#26305a", pelo="#b5532a", piel="#a86a44", zap="#1c2038", corte="coleta"), jef=dict(ropa="#3f8f6a", ropa2="#2f6f52", pant="#2a2f42", pelo="#d2a14c", piel="#f4cfa8", zap="#ffffff", barba="#d2a14c", corte="lado", ancho=1.15), ayu=dict(ropa="#f2b43c", ropa2="#c98a22", pant="#33406e", pelo="#2b1c12", piel="#c98a62", zap="#ffffff", corte="mono", gafas2=1),
 n1=dict(ropa="#e8f4ff", ropa2="#c4dcf0", pant="#e8f4ff", pelo="#7a4524", piel="#f4cfa8", zap="#ff7ab0", corte="coletas"), n2=dict(ropa="#e8f4ff", ropa2="#c4dcf0", pant="#e8f4ff", pelo="#2b1c12", piel="#a86a44", zap="#4dba7a", corte="afro"), n3=dict(ropa="#e8f4ff", ropa2="#c4dcf0", pant="#e8f4ff", pelo="#d2a14c", piel="#f2c79b", zap="#3fa7ff", corte="revuelto"), n4=dict(ropa="#e8f4ff", ropa2="#c4dcf0", pant="#e8f4ff", pelo="#b5532a", piel="#f4cfa8", zap="#ffd23f", corte="melena"), doc=dict(ropa="#7fd8c8", ropa2="#ffffff", pant="#7fd8c8", pelo="#4a2c1a", piel="#e8b48a", zap="#ffffff", corte="mono"))
NI = ("n1", "n2", "n3", "n4")
def armadura(q, abierto=True):   # soldado espacial inventado: casco redondo con visera subida, hombreras y mochila
    a, n, g_ = mat("#e6eaf4", .3, .2), mat(NA, .35), mat("#26305a", .4); caja((1.4, .5, .8), (0, -.26, .86), a, q.tr, .14); caja((.5, .1, .3), (0, -.54, .92), n, q.tr, .05); caja((1.0, .5, 1.1), (0, .55, .7), g_, q.tr, .14); [bola(.36, (x * .82, 0, 1.12), a, q.tr, (1, 1, .8)) for x in (-1, 1)]; h = vac((0, .02, .75), q.cab); caja((1.62, 1.1, 1.0), (0, .22, .42), a, h, .4, seg=5); [caja((.2, 1.1, 1.0), (x * .76, .1, .0), a, h, .09) for x in (-1, 1)]; caja((1.5, .3, .5), (0, .66, -.3), a, h, .14); caja((1.4, .3, .34), (0, -.42, .74), mat("#3a4a8a", .08, .3), h, .12, (-28, 0, 0)); [cil(.16, .16, (x * .88, 0, .1), n, h, (0, 90, 0)) for x in (-1, 1)]; cil(.03, .7, (.74, .4, .9), g_, h); bola(.08, (.74, .4, 1.26), mat(NA, .3, 0, 3), h); return q
def mina(p, pos=(0, 0, 0), s=1.0):   # mina antitanque inventada
    v = vac(pos, p); v.scale = (s,) * 3; m = mat("#4a6a4a", .4, .3); cil(1.0, .4, (0, 0, .2), m, v, v=36, bev=.1); cil(.62, .16, (0, 0, .46), mat("#2b3a2b", .4, .3), v, v=30); cil(.24, .16, (0, 0, .58), mat("#ff3a3a", .2, 0, 3.5), v); [caja((.3, .3, .2), (math.cos(k * 1.047) * .92, math.sin(k * 1.047) * .92, .3), mat("#ffd23f", .4), v, .05, (0, 0, k * 60)) for k in range(6)]; return v
def capsula(g, s=1.0):   # cápsula de descenso
    v = vac((0, 0, -60), g); v.scale = (s,) * 3; a = mat("#e6eaf4", .3, .3); cil(.85, 2.6, (0, 0, 1.5), a, v, v=24, bev=.2); cil(.85, 1.0, (0, 0, 3.2), mat(NA, .35), v, r2=.2, v=24); cil(.4, .5, (0, 0, .05), mat("#2b2d3a", .4), v, r2=.7); caja((.8, .1, 1.5), (0, -.84, 1.6), mat("#2f5fd0", .2, .2), v, .1); [caja((.14, .7, .8), (math.cos(k * 2.094) * .95, math.sin(k * 2.094) * .95, .6), mat("#26305a", .4), v, .05, (0, 0, k * 120 + 90)) for k in range(3)]; fu = bola(.6, (0, 0, -.4), mat("#ffb03f", .2, 0, 7), v, (1, 1, 1.8)); return v, fu
def peluche(p, pos, s=1.0, c="#c98a4a"): v = vac(pos, p); v.scale = (s,) * 3; m, m2 = tela(c, .9, 12), tela("#f2dcb8", .9, 12); caja((.6, .46, .6), (0, 0, .3), m, v, .2); caja((.62, .52, .54), (0, -.03, .8), m, v, .22); [bola(.13, (x * .27, 0, 1.08), m, v) for x in (-1, 1)]; caja((.26, .12, .2), (0, -.28, .72), m2, v, .08); [bola(.045, (x * .13, -.29, .88), mat("#1a1420", .2), v) for x in (-1, 1)]; [caja((.2, .24, .34), (x * .36, -.08, .36), m, v, .09, (0, x * 30, 0)) for x in (-1, 1)]; return v
def oficina(x0): g = vac((x0, 0, 0)); cuarto(g, 13, 10, 17, matimg("suelo_claro", .4, 0, False, (2, 2)), matimg("x_pared", .8, 0, False, (2, 2)), zoc="#ffd23f"); tres(g, e=(460, 340, 300), c=("#ffe0b0", "#a8d8ff", "#ffc890")); return g

# ================= A. La elección: dos plataformas =================
A_ = vac((0, 0, 0)); fon(A_, "x_gal", em=1.1, y=50, w=120, h=150, z=30); caja((50, 40, .3), (0, 8, -.15), mat("#1c2250", .25, .2), A_, 0); plt = [vac((x, 1.6, 0), A_) for x in (-1.6, 1.6)]; [cil(1.25, .34, (0, 0, .53), mat("#e6eaf4", .3, .2), v, v=40, bev=.08) for v in plt]; [cil(1.28, .1, (0, 0, .66), mat(c, .3, 0, 2.6), v, v=40) for v, c in zip(plt, ("#ff5a3a", "#4fe0ff"))]; bal = caja((3.4, .4, .26), (0, 1.6, 1.3), mat("#8f9ac8", .3, .5), A_, .08); cil(.5, 1.3, (0, 1.6, .62), mat("#5a66a0", .3, .4), A_, r2=.2); expA = boom(A_, 14, .16); mA = mina(A_, (0, 0, 0), .95); sp = [luz("SPOT", (x, .6, 9.5), 2200, c, .3, A_, (x, 2, 1), 26) for x, c in ((-2.1, "#ffb8a0"), (2.1, "#c8f4ff"))]; aS = armadura(Pj("sol", A_, (0, 3.3, 0), 0, 1.05)); aN = [Pj(k, A_, (x, y, .72), 0, .52) for k, x, y in (("n1", 1.05, 1.6), ("n2", 2.15, 1.6), ("n3", 1.6, 1.05))]; pA = peluche(aN[2].tr, (0, -.72, .1), 1.2); ra_ = [caja((.08, .08, .6), (0, 0, -60), mat("#ffe27a", .3, 0, 6), A_, .02) for _ in range(10)]; coA = [corazon(A_, .16) for _ in range(5)]
aS.poses = [(-9, "pie", 0), (.5, "explica", .25)]; aS.giros = [(-9, 0, 0), (ELI, 24, .25), (SAL - .1, -24, .25), (Z[1] - .7, 0, .3)]; aS.mira = [(-9, (0, 0), 0), (ELI, (-.9, -.5), .2), (SAL - .1, (.9, -.5), .2), (Z[1] - .7, (0, .1), .15)]; aS.emos = [(-9, "nervio", 0)]; aN[2].poses = [(-9, "abraza", 0)]
for i, q in enumerate(aN[:2]): q.poses = [(-9, "saluda", 0)] + [(.4 + .4 * k + .1 * i, ("manos_arriba", "saluda")[k % 2], .2) for k in range(9)]
for q in aN: q.emos = [(-9, "feliz", 0)]
def actA(t):
    aS.pon(t); [q.pon(t) for q in aN]; h = -.62 * su((t - .34) / .12) + 1.24 * su((t - SAL - .12) / .14) + .05 * math.sin(t * 16) * (math.exp(-max(0, t - .46) * 5) * (t > .46) + math.exp(-max(0, t - SAL - .26) * 5) * (t > SAL + .26)); plt[0].location.z = .7 + h; plt[1].location.z = .7 - h; bal.rotation_euler = (0, R(-20 * h), 0); fl = max(0, 1 - t / .36); up = max(0, math.sin(cl((t - SAL - .14) / .6) * math.pi)) * 1.2
    for q in aN: q.raiz.location.z += .7 - h + .8 * math.sin(cl((t - .36) / .5) * math.pi) + .7 * math.sin(cl((t - SAL + .3) / .42) * math.pi)
    expA(t, .36, (-1.6, .9, 1.0), 1.4, .5); mA.location = (-1.6, 1.5, 2.2 + h + 8 * fl * fl + up + .05 * math.sin(t * 2)); mA.rotation_euler = (R(64), 0, 0); mA.rotation_euler = (R(62 + 6 * math.sin(t)), R(8 * math.sin(t * 1.7)), t * .9 if False else 0)
    for i, o in enumerate(ra_): q = i * .628 + t * .8; o.location = (-1.6 + math.cos(q) * 1.4, 1.8, mA.location.z + .2 + math.sin(q) * 1.5); o.rotation_euler = (0, -q + math.pi / 2, 0)
    for i, o in enumerate(coA): u = (t * .5 + i / 5) % 1; o.location = (1.6 + .9 * math.sin(i * 2.4), .8, 2.9 - h + 2.2 * u); o.scale = (max(.01, math.sin(u * math.pi)),) * 3
DECORADOS["A"] = (A_, actA, ("#8f90f0", .32)); luz("AREA", (-5, -8, 7), 520, "#ffe6c8", 5, A_, (0, 0, 2)); luz("AREA", (6, -6, 5), 360, "#90b0ff", 5, A_, (0, 0, 2))

# ================= B. La mesa de guerra =================
B_ = vac((200, 0, 0)); cuarto(B_, 15, 12, 17, mat("#1c2444", .3), mat("#222c58", .6), zoc=NA); [caja((2.4, .1, 5.5), (x, 5.9, 6), mat("#0c1230", .1), B_, .05) for x in (-4.6, 0, 4.6)]; [bola(.06, (rn.uniform(-6, 6), 5.8, rn.uniform(3.4, 8.6)), mat("#ffffff", .3, 0, 5), B_) for _ in range(60)]; cil(2.5, .9, (0, 1.0, 1.2), mat("#2b3568", .3, .3), B_, v=48, bev=.1); cil(2.1, .1, (0, 1.0, 1.66), mat("#4fe0ff", .3, 0, 2.6), B_, v=48); cil(.9, 1.0, (0, 1.0, .5), mat("#26305a", .4), B_); gal = vac((0, 1.0, 3.6), B_); [bola(rn.uniform(.02, .05), (math.cos(a) * r, math.sin(a) * r, rn.uniform(-.1, .1)), mat(rn.choice(("#ffffff", "#ffd0f0", "#a8d8ff", "#ffe8a0")), .3, 0, 6), gal) for k in range(230) for r in (.3 + 2.1 * (k / 230) ** .7,) for a in (k * .13 + (k % 3) * 2.094,)]; pl = []
for x, n in ((-1.35, "x_p1"), (1.35, "x_p2")): v = vac((0, 0, -60), B_); mundo(.85, (0, 0, 0), matimg(n, .5, .35), v); pl.append(v)
bS = [armadura(Pj(k, B_, (x, y, 0), g, .84)) for k, x, y, g in (("sol", -2.9, -.6, 130), ("sol2", 2.9, -.6, -130), ("sol2", -2.4, 3.0, 40), ("sol", 2.4, 3.0, -40))]; s24 = letrero(B_, "x_2024", 2.7, 1.16, "#1c2444")
for i, q in enumerate(bS): q.poses = [(-9, ("cruza", "explica", "cruza", "senala")[i], 0)]; q.emos = [(-9, "serio", 0), (PLN + .3, "susto", .1)]; q.mira = [(-9, (0, .3), 0)]
def actB(t):
    [q.pon(t) for q in bS]; k = t - PLN; gal.rotation_euler = (R(28), 0, t * .5); gal.location.z = 3.7; gal.scale = (max(.01, 1 - .45 * su(k / .5)),) * 3 if t < Z[2] else (.5,) * 3; pop(s24, t, Z[1] + .1, PLN, (0, .2, 6.6), .95, -4, True)
    for i, v in enumerate(pl): u = back((t - kw(1, "dos", -.2) if False else (t - PLN - .25 - .25 * i)) / .4); v.location = ((-1.0, 1.0)[i], .2, 3.7 + .1 * math.sin(t * 2 + i)) if u > 0 else (0, 0, -60); v.scale = (max(.01, .86 * u),) * 3; v.rotation_euler = (R(16), 0, t * 1.2)
DECORADOS["B"] = (B_, actB, ("#7f90e8", .32)); luz("POINT", (0, .4, 2.6), 260, "#6fe4ff", 1.0, B_); luz("AREA", (-5, -8, 8), 480, "#ffe0c0", 5, B_, (0, 1, 2)); luz("AREA", (6, -6, 6), 320, "#ff9a5a", 5, B_, (0, 1, 2))

# ================= C. Planeta uno: las minas =================
C_ = vac((400, 0, 0)); fon(C_, "x_rojo", em=1.0, y=56, w=140, h=130, z=34); caja((90, 70, .4), (0, 22, -.2), matimg("x_s1", .95, 0, False, (5, 4)), C_, 0); [montana(C_, x, 44, r, h, "#7a3040", None, 6) for x, r, h in ((-14, 12, 16), (4, 15, 22), (18, 12, 14))]; [roca(C_, *q, "#9a4a3a") for q in ((-4.6, 4.6, 1.3), (4.8, 3.6, 1.1), (-6, 9, 2))]; cj = vac((0, 2.2, 0), C_); mc = mat("#3f5a4a", .5); [caja(d_, p_, mc, cj, .06) for d_, p_ in (((4.4, .2, 1.8), (0, -1.4, .9)), ((4.4, .2, 1.8), (0, 1.4, .9)), ((.2, 2.8, 1.8), (-2.2, 0, .9)), ((.2, 2.8, 1.8), (2.2, 0, .9)), ((4.4, 2.8, .2), (0, 0, .1)))]; tap = vac((0, 1.4, 1.8), cj); caja((4.5, 2.9, .24), (0, -1.45, .1), mc, tap, .06); [caja((.4, .24, 1.9), (x, -1.42, .9), mat(NA, .4), cj, .04) for x in (-1.6, 1.6)]; [mina(cj, (x, y, .9), .62) for x in (-1.3, 0, 1.3) for y in (-.6, .6)]; mv = [mina(C_, (0, 0, -60), .8) for _ in range(7)]; hC = humo(C_, 12, "#d88a5a", .24)
def actC(t):
    k = t - Z[2]; tap.rotation_euler = (R(112 * back((k - .1) / .35)), 0, 0); hC(t, Z[2] + .15, (0, .6, 1.6), 2.2, .7)
    for i, v in enumerate(mv): s = k - .3 - .1 * i; x = (i - 3) * .95; v.location = (x * min(1, s * 2.4), 1.6 - .7 * min(1, s * 2) , 2.0 + 4.6 * min(s, 1.0) - 1.9 * min(s, 1.0) ** 2 + .12 * math.sin(t * 3 + i)) if s > 0 else (0, 0, -60); v.rotation_euler = (R(66), 0, 0); v.location.z -= .35 * abs(i - 3) if s > 0 else 0
DECORADOS["C"] = (C_, actC, ("#ff9a80", .36)); luz("AREA", (-6, -8, 9), 1200, "#ffd8a8", 5, C_, (0, 1, 2)); luz("AREA", (7, -6, 6), 520, "#ff8f7a", 5, C_, (0, 1, 2)); luz("AREA", (0, 11, 10), 1000, "#ffb060", 6, C_, (0, 1, 2))

# ================= H. Planeta dos: el hospital infantil =================
def hospital(x0):
    g = vac((x0, 0, 0)); fon(g, "x_azul", em=1.0, y=60, w=170, h=140, z=38); caja((90, 70, .4), (0, 22, -.2), matimg("x_s2", .95, 0, False, (5, 4)), g, 0); b = mat("#f2f4fa", .6); caja((11, 5, 7.4), (0, 9.4, 3.7), b, g, .12); caja((4.6, 5.4, 9.6), (0, 9.4, 4.8), b, g, .12); caja((11.3, 5.2, .4), (0, 9.4, 7.5), mat("#7fd8c8", .5), g, .08); caja((2.0, .12, 2.0), (0, 6.62, 8.0), mat("#ffffff", .5), g, .06); plano(1.8, 1.8, (0, 6.54, 8.0), matimg("x_cruz", .4, .7), g); caja((2.5, .2, 3.2), (0, 6.66, 1.6), mat("#8fd8ff", .1, .1, .5), g, .08); caja((3.4, 1.4, .24), (0, 6.2, 3.5), mat("#ff8fb0", .5), g, .08)
    for x in (-4.2, 4.2):
        for z in (2.3, 5.3): caja((1.9, .16, 1.8), (x, 6.9, z), mat("#ffe6a8", .3, 0, 1.0), g, .06); caja((.1, .2, 1.8), (x, 6.82, z), b, g, .02)
    [montana(g, x, 48, r, h, "#5a7a9a") for x, r, h in ((-16, 13, 20), (16, 15, 24))]; [roca(g, *q, "#8a94a4") for q in ((-6.4, 2.6, 1.2), (6.6, 3.4, 1.5))]; luz("AREA", (-7, -8, 10), 1350, "#fff0d2", 6, g, (0, 2, 2)); luz("AREA", (8, -6, 7), 560, "#a8c8ff", 5, g, (0, 2, 2)); luz("AREA", (0, 14, 14), 1000, "#ffe0b0", 6, g, (0, 2, 2)); return g
H_ = hospital(600); hN = [Pj(k, H_, (x, y, 0), g, .58) for k, x, y, g in (("n1", -1.5, 1.4, 10), ("n3", -.5, 1.0, 0), ("n2", .5, 1.0, 0), ("n4", 1.5, 1.4, -10))]; hD = Pj("doc", H_, (0, 2.7, 0), 0, .95); pH = peluche(hN[1].tr, (0, -.72, .1), 1.2); ssp = letrero(H_, "x_sinp", 3.3, 1.32, "#d62836"); bom = [bola(rn.uniform(.3, .7), (0, 0, -60), mat("#ffb03f", .4, 0, 4), H_) for _ in range(8)]
hN[1].poses = [(-9, "abraza", 0)]; hD.poses = [(-9, "abraza", 0)]; hD.emos = [(-9, "nervio", 0)]; hD.mira = [(-9, (.6, .6), 0)]
for i, q in enumerate(hN): q.emos = [(-9, "triste", 0)]; q.mira = [(-9, (0, .5), 0)]; q.poses += [(HOS + .5 + .2 * i, "saluda" if i != 1 else "abraza", .2)]
def actH(t):
    [q.pon(t) for q in hN + [hD]]; pop(ssp, t, PRE, Z[3], (0, 1.0, 5.6), .95, -4, True)
    for i, o in enumerate(bom): u = (t * 1.1 + i / 8) % 1; o.location = (-13 + i * 3.8, 40, 5 + 2.4 * math.sin(i * 2)); o.scale = (max(.01, 2.6 * math.sin(u * math.pi)) if i % 2 else .01,) * 3
DECORADOS["H"] = (H_, actH, ("#cfe0ff", .4))

# ================= E. El estudio: la apuesta y el mapa =================
E_ = oficina(800); pan = vac((0, 4.7, 5.9), E_); caja((7.0, .3, 4.7), (0, .2, 0), mat("#16181f", .3), pan, .1); pm = {n: plano(6.7, 4.3, (0, 0, 0), matimg(n, .3, 1.2), pan) for n in ("x_m0", "x_m1", "x_m2", "x_m3")}; mesa(E_, (0, .9, 0), 5.6, 1.4, 1.5, "#7a5a3a"); [caja((.9, .7, .5), (x, .8, 1.78), mat(c, .5), E_, .06) for x, c in ((-1.9, "#e8604a"), (1.9, "#3fa7ff"))]; bo = vac((0, .7, 1.52), E_); cil(.5, .8, (0, 0, .4), mat("#bfe8ff", .05, 0, .15), bo); [moneda(bo) for _ in ()]; mon = [cil(.2, .06, (rn.uniform(-.25, .25), rn.uniform(-.25, .25), .1 + .06 * k), mat("#ffcb2e", .18, .85), bo, (rn.uniform(-14, 14), rn.uniform(-14, 14), 0), v=20) for k in range(9)]; planta(E_, (5.0, 3.6, 0), 1.5); eJ = Pj("jef", E_, (-1.15, -.9, 0), 14, 1.0); eJ.voz = "J"; eA = Pj("ayu", E_, (1.35, -.9, 0), -16, .92); cae = cil(.24, .07, (0, 0, -60), mat("#ffcb2e", .18, .85), E_, v=20); sfi = letrero(E_, "x_fijo", 2.2, 1.07, "#ffffff"); lag = [bola(.07, (0, 0, -60), mat("#9fe0ff", .05, 0, .6), E_) for _ in range(6)]
eJ.poses = [(-9, "cruza", 0), (Z[3], "explica", 0), (FIJ, "senala", .2), (Z[4], "cruza", 0), (MAP + .1, "casco", .2), (Z[8], "pecho", 0), (NOS, "explica", .25)]; eJ.emos = [(-9, "pillo", 0), (MAP + .1, "susto", .1), (Z[8], "pena", 0), (NOS, "feliz", .2)]; eJ.giros = [(-9, 14, 0), (Z[4], 170, 0), (Z[8], 10, 0)]; eJ.mira = [(-9, (.3, 0), 0), (Z[4], (0, .5), 0), (Z[8], (0, 0), 0)]
eA.poses = [(-9, "cruza", 0), (Z[4], "cruza", 0), (MAP + .3, "manos_arriba", .2), (Z[8], "apenado", 0), (NOS + .2, "triunfo", .2)]; eA.emos = [(-9, "pillo", 0), (MAP + .3, "susto", .1), (Z[8], "pena", 0), (NOS + .2, "feliz", .2)]; eA.giros = [(-9, -16, 0), (Z[4], 190, 0), (Z[8], -14, 0)]; eA.mira = [(-9, (-.5, 0), 0), (Z[4], (0, .5), 0), (Z[8], (-.3, 0), 0)]
def actE(t):
    eJ.pon(t); eA.pon(t); n = "x_m0" if t < MAP else "x_m1" if t < MAP + .35 else "x_m2" if t < MAP + .7 else "x_m3"; elige(pm, n); pop(sfi, t, FIJ, Z[4], (-.9, .6, 5.6), .95, -5, True); k = (t - Z[3] - .5) / .5; cae.location = (-.2 + .2 * k, .5 + .2 * k, 4.4 - 2.2 * k * k) if 0 < k < 1 else (0, 0, -60); cae.rotation_euler = (t * 13, t * 9, 0)
    for i, o in enumerate(lag): u = (t * .8 + i / 6) % 1; q = eJ.cab.matrix_world.translation - E_.location; o.location = (q.x + (.32 if i % 2 else -.26), q.y - .68, q.z + .66 - .7 * u) if t >= Z[8] else (0, 0, -60); o.scale = (.8, .5, 1.1)
DECORADOS["E"] = (E_, actE, ("#c8f0e0", .34))

# ================= G. La nave: todos a las cápsulas =================
G_ = vac((1000, 0, 0)); cuarto(G_, 16, 16, 17, mat("#26305a", .35, .1), mat("#2f3f78", .5), zoc="#ffd23f"); [caja((.16, .1, 9), (x, 7.9, 6), mat("#ff8a2f", .3, 0, 5), G_, .03) for x in (-6, 6)]; caja((9, .2, 6), (0, 7.8, 7.2), mat("#0c1230", .1), G_, .1); pg = vac((0, 7.5, 7.2), G_); mundo(2.4, (0, .8, -.4), matimg("x_p2", .5, .5), pg); cg = [capsula(G_, 1.12) for _ in range(4)]; [setattr(c[0], "location", ((-5.0, -2.4, 2.4, 5.0)[i], (3.4, 5.0, 5.0, 3.4)[i], 0)) for i, c in enumerate(cg)]; gH = armadura(Pj("sol", G_, (0, -1.2, 0), 0, 1.02)); gH.voz = "H"; gs = [armadura(Pj(("sol2", "sol")[i % 2], G_, (0, 0, 0), 0, .82)) for i in range(6)]; al = [cil(.3, .3, (x, 3, 10.4), mat("#ff3a3a", .3, 0, 7), G_) for x in (-4, 4)]; la = luz("POINT", (0, 1, 9), 0, "#ff4a3a", 1, G_)
gH.poses = [(-9, "golpe_arriba", 0), (TOD, "senala", .15), (TOD + .5, "golpe_arriba", .2)]; gH.emos = [(-9, "enfado", 0)]; gH.salta = [(TOD + .05, .5, .4)]
for i, q in enumerate(gs): q.poses = [(-9, "corre", 0)]; q.anda = [(-9, 1e6, 5)]; q.emos = [(-9, "serio", 0)]; q.giros = [(-9, -100 if i % 2 else 100, 0)]
def actG(t):
    gH.pon(t); [q.pon(t) for q in gs]; k = t - Z[5]
    for i, q in enumerate(gs): u = (k * .55 + i / 6) % 1; s_ = 1 if i % 2 else -1; q.raiz.location.x = s_ * (7.5 - 7.0 * u); q.raiz.location.y = 1.4 + (i % 3) * 1.1
    la.data.energy = 500 * (.5 + .5 * math.sin(t * 9)); [setattr(o, "rotation_euler", (0, 0, t * 6)) for o in al]; [setattr(c[1], "scale", (.01,) * 3) for c in cg]; pg.rotation_euler = (0, 0, t * .1)
DECORADOS["G"] = (G_, actG, ("#a8a8ff", .32)); luz("AREA", (-5, -8, 9), 700, "#ffe6c8", 5, G_, (0, 0, 2)); luz("AREA", (6, -6, 6), 420, "#8fb0ff", 5, G_, (0, 0, 2))

# ================= D. Caen del cielo =================
D_ = hospital(1200); cd = [capsula(D_, .62) for _ in range(26)]; pd_ = [(rn.uniform(-5.4, 5.4), rn.uniform(1.4, 5.6), .06 * k + rn.uniform(0, .1)) for k in range(26)]; est = [caja((.06, .06, 5), (0, 0, -60), mat("#ffd890", .3, 0, 4), D_, 0, seg=1) for _ in range(26)]; hDs = [humo(D_, 6, "#c8d0dc", .2) for _ in range(8)]; dS = [armadura(Pj(("sol", "sol2")[i % 2], D_, (x, y, 0), g, .84)) for i, (x, y, g) in enumerate(((-2.0, -.6, 10), (0, -1.2, 0), (2.0, -.6, -10)))]; ba = vac((3.4, 3.0, 0), D_); cil(.09, 7, (0, 0, 3.5), mat("#d8dbe4", .3, .6), ba); te = [caja((.36, .06, 1.7), (.3 + .34 * k, 0, 6.0), mat(NA if k < 4 else "#ffd23f", .6), ba, .02) for k in range(8)]; sli = letrero(D_, "x_libre", 3.3, 1.21, "#ffffff"); cD = confeti(D_, n=80)
for i, q in enumerate(dS): q.poses = [(-9, "manos_arriba", 0), (Z[6] + 1.2, "hombro", .2), (LIB, "triunfo", .2)]; q.emos = [(-9, "serio", 0), (LIB, "feliz", .1)]; q.salta = [(LIB + .05 * i + .55 * k, .6, .45) for k in range(4)]
def actD(t):
    k = t - Z[6]; [q.pon(t) for q in dS]
    for i, q in enumerate(dS): f_ = k - .5 - .12 * i; q.raiz.location.z = -60 if f_ < 0 else q.raiz.location.z
    for i, ((v, fu), (x, y, d_), e) in enumerate(zip(cd, pd_, est)): s = (k - d_ * 1.1) / .55; z = 26 * max(0, 1 - s); v.location = (x + .25 * z, y + .1 * z, z - .1) if s > 0 else (0, 0, -60); v.rotation_euler = (0, R(12 if z > 0 else 5 * math.sin(i)), 0); fu.scale = (1, 1, 1.6 + .5 * math.sin(t * 40 + i)) if z > .3 else (.01,) * 3; e.location = (x + .25 * (z + 5), y + .1 * z, z + 4.6) if s > 0 and z > .3 else (0, 0, -60); e.rotation_euler = (0, R(12), 0)
    for i, f_ in enumerate(hDs): x, y, d_ = pd_[i * 3]; f_(t, Z[6] + d_ * 1.1 + .55, (x, y, .3), 1.4, .6)
    ba.location.z = -7 + 7 * back((t - LIB + .2) / .5); [setattr(o, "location", (.3 + .34 * j, .22 * math.sin(t * 7 - j * .7), 6.0 + .06 * math.sin(t * 5 - j))) for j, o in enumerate(te)]; pop(sli, t, LIB, 1e9, (-.6, .4, 6.0), .95, -4, True); cD(t, LIB)
DECORADOS["D"] = (D_, actD, ("#cfe0ff", .4))

# ================= N. Los niños salvados =================
N_ = hospital(1400); nS = armadura(Pj("sol", N_, (0, .2, 0), 0, 1.0)); nq = [Pj(NI[i % 4], N_, (x, y, 0), g, .56) for i, (x, y, g) in enumerate(((-1.5, -1.0, 24), (1.5, -1.0, -24), (-2.6, .8, 20), (2.6, .8, -20), (-1.4, 2.4, 8), (1.4, 2.4, -8), (-3.0, 3.2, 10), (3.0, 3.2, -10)))]; nu = Pj("n1", N_, (0, 0, 0), 0, .56); s43 = letrero(N_, "x_4311", 3.5, 1.54, "#1c2444"); cN = [corazon(N_, .2) for _ in range(12)]; glo = [(bola(.42, (0, 0, -60), mat(COLC[k % 7], .2), N_, (1, 1, 1.2)), cil(.012, 1.6, (0, 0, -60), mat("#ffffff", .5), N_, bev=0)) for k in range(8)]
nS.poses = [(-9, "olla", 0)]; nS.emos = [(-9, "feliz", 0)]; nu.poses = [(-9, "sent_arriba", 0)]; nu.emos = [(-9, "feliz", 0)]; fiesta(nq, Z[7], Z[8] + 1, .55, .5)
def actN(t):
    nS.pon(t); [q.pon(t) for q in nq]; nu.pon(t); nu.raiz.location = (0, .25, 4.0 + .08 * math.sin(t * 6)); pop(s43, t, ONC, 1e9, (0, 1.6, 7.7), .98, -4, True)
    for i, o in enumerate(cN): u = (t * .55 + i / 12) % 1; o.location = (3.2 * math.sin(i * 2.4), -.6 + 1.5 * math.cos(i), 1.6 + 5 * u); o.scale = (max(.01, math.sin(u * math.pi)),) * 3
    for i, (a, b) in enumerate(glo): p_ = nq[i].raiz.location; a.location = (p_.x + .5, p_.y, p_.z * .4 + 3.6 + .15 * math.sin(t * 2 + i)); b.location = (p_.x + .5, p_.y, p_.z * .4 + 2.4)
DECORADOS["N"] = (N_, actN, ("#dfe8ff", .42))

# ================= K. El cheque, en el mundo real =================
K_ = vac((1600, 0, 0)); fon(K_, "dia", em=1.0, y=50, w=130, h=130, z=34); caja((70, 50, .4), (0, 16, -.2), mat("#8fbf7a", .9), K_, 0); caja((70, 5, .1), (0, 5.2, .02), mat("#5a6072", .8), K_, 0); fur = vac((0, 5.4, 0), K_); caja((7.0, 2.6, 3.4), (.4, 0, 2.3), mat("#ffffff", .35), fur, .3); caja((2.0, 2.5, 2.2), (-3.9, 0, 1.7), mat("#ffffff", .35), fur, .3); caja((1.2, 2.55, 1.0), (-4.1, 0, 2.3), mat("#8fd0f4", .08, .2, .2), fur, .1); caja((7.1, 2.64, .5), (.4, 0, 1.5), mat("#e23b45", .4), fur, .06); plano(1.6, 1.6, (1.8, -1.32, 2.9), matimg("x_cruz", .5), fur); [rueda(fur, (x, y, .75), .75, .4).__setattr__("rotation_euler", (0, 0, R(90))) for x in (-3.2, 2.4) for y in (-1.2, 1.2)]; che = vac((0, 0, 0), K_); caja((4.7, .1, 2.25), (0, .06, 0), mat("#ffffff", .5), che, .04); plano(4.6, 2.15, (0, 0, 0), matimg("x_cheque", .5, .3), che); kJ = Pj("jef", K_, (-1.7, .3, 0), 8, .98); kD = Pj("doc", K_, (1.75, .3, 0), -8, .95); kN = [Pj(k, K_, (x, y, 0), g, .56) for k, x, y, g in (("n3", -.6, 1.9, 0), ("n2", .6, 1.9, 0))]; cK = confeti(K_, n=90); [arbol(K_, *q) for q in ((-6.4, 9, 1.5), (6.8, 10, 1.7), (3.4, 12, 1.4))]
kJ.poses = [(-9, "abraza", 0)]; kD.poses = [(-9, "abraza", 0)]; kJ.emos = kD.emos = [(-9, "feliz", 0)]; fiesta(kN, Z[9], Z[10] + 1, .55, .5)
for q in kN: q.raiz.location.z = 1
def actK(t): kJ.pon(t); kD.pon(t); [q.pon(t) for q in kN]; [setattr(q.raiz.location, "z", q.raiz.location.z + 1.1) for q in kN]; che.scale = (.86,) * 3; che.location = (0, -.62, 1.3 + .05 * math.sin(t * 3)); che.rotation_euler = (R(-4), R(1.5 * math.sin(t * 2)), 0); cK(t, VDD)
DECORADOS["K"] = (K_, actK, ("#dff0ff", .46)); luz("AREA", (-7, -8, 10), 1250, "#fff0d2", 6, K_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#cfe0ff", 5, K_, (0, 1, 2)); luz("AREA", (0, 12, 12), 900, "#fff4e0", 6, K_, (0, 1, 2))

# ================= F. Cierre: sin minas, con dibujo =================
F_ = vac((1800, 0, 0)); fon(F_, "x_gal", em=1.1, y=50, w=120, h=150, z=30); caja((60, 50, .4), (0, 14, -.2), matimg("x_s2", .9, 0, False, (4, 3)), F_, 0); pf = vac((5.5, 38, 13), F_); mundo(6, (0, 0, 0), matimg("x_p2", .6, .25), pf); jF = juego(F_, 3.0); cF = confeti(F_, n=110); f1 = armadura(Pj("sol", F_, (-1.95, -.1, 0), 12, .92)); f2 = Pj("n1", F_, (1.8, -.3, 0), -12, .66); dib = vac((0, -.85, .72), f1.tr); caja((1.15, .03, .92), (0, .02, 0), mat("#ffffff", .7), dib, .01); plano(1.12, .9, (0, 0, 0), matimg("x_dibujo", .6, .25), dib); mF = mina(F_, (0, 0, -60), .8); peluche(f2.tr, (.0, -.72, .1), 1.2)
f1.poses = [(-9, "manos_arriba", 0), (QUE, "abraza", .25)]; f1.emos = [(-9, "nervio", 0), (CONT - .3, "feliz", .15)]; f1.mira = [(-9, (.6, .5), 0), (QUE, (.4, -.3), .2), (CONT, (0, 0), .2)]; f2.poses = [(-9, "abraza", 0)]; f2.emos = [(-9, "feliz", 0)]; f2.salta = [(CONT + .55 * k, .45, .42) for k in range(8)]
def actF(t):
    f1.pon(t); f2.pon(t); s = t - QUE; jF(t, Z[10] + .35, 1e9, (0, .5, .3), 1.0); cF(t, CONT); pf.rotation_euler = (R(12), 0, t * .1); dib.location.z = .72 if s > .2 else -60; mF.location = (0, -1.2, 4.9 + .1 * math.sin(t * 3)) if s < 0 else (4.5 * s, -1.2 + 2 * s, 4.9 + 5 * s - 3 * s * s) if s < 2 else (0, 0, -60); mF.rotation_euler = (R(64), 0, 0) if s < 0 else (s * 7, s * 5, 0)
DECORADOS["F"] = (F_, actF, ("#a8a8f8", .36)); luz("AREA", (-6, -8, 8), 900, "#ffe6c8", 5, F_, (0, 0, 2)); luz("AREA", (7, -6, 6), 480, "#8fb0ff", 5, F_, (0, 0, 2)); luz("AREA", (0, 9, 9), 800, "#ff9a5a", 6, F_, (0, 0, 2))

PLANOS = [
 (0, ELI, "A", cam((1.0, -8.0, 3.6), (.3, -7.4, 3.6), (0, 1.8, 3.4), (0, 1.8, 3.4), 28, 29, 4)),
 (ELI, SAL - .1, "A", cam((-1.4, -5.0, 3.0), (-1.6, -4.2, 3.0), (-1.1, 1.8, 2.7), (-1.1, 1.8, 2.8), 28, 30, 3)),
 (SAL - .1, SAL + .75, "A", cam((-.6, -7.8, 3.3), (-.2, -7.4, 3.3), (0, 1.8, 3.4), (0, 1.8, 3.4), 28, 29, 4)),
 (SAL + .75, Z[1], "A", cam((1.0, -4.8, 2.5), (1.4, -4.0, 2.5), (1.3, 1.6, 2.5), (1.4, 1.6, 2.5), 28, 30, 3)),
 (Z[1], PLN + .1, "B", cam((-2.0, -8.6, 5.4), (-1.0, -7.8, 5.2), (0, 1.0, 3.9), (0, 1.0, 3.8), 28, 29, 4)),
 (PLN + .1, Z[2], "B", cam((.6, -5.6, 4.6), (.1, -5.0, 4.4), (0, .8, 3.6), (0, .8, 3.6), 29, 31, 3)),
 (Z[2], HOS, "C", cam((1.4, -7.4, 4.0), (.5, -6.6, 3.8), (0, 1.8, 3.2), (0, 1.8, 3.4), 29, 30, 4)),
 (HOS, PRE - .05, "H", cam((-1.6, -8.4, 3.2), (-.7, -7.2, 3.0), (0, 4, 4.0), (0, 3, 3.4), 27, 29, 5)),
 (PRE - .05, Z[3], "H", cam((.7, -5.4, 2.6), (.2, -4.6, 2.5), (0, 1.0, 3.0), (0, 1.0, 3.1), 30, 31, 3)),
 (Z[3], Z[4], "E", cam((.8, -6.6, 3.8), (.2, -5.8, 3.7), (-.1, -.2, 3.5), (-.3, -.2, 3.5), 31, 33, 2.8)),
 (Z[4], MAP, "E", cam((-.8, -7.4, 3.8), (-.3, -6.8, 3.8), (.1, 2, 4.2), (.1, 2, 4.4), 29, 30, 3.4)),
 (MAP, Z[5], "E", cam((.1, -5.4, 4.4), (.1, -3.2, 5.0), (0, 4.6, 5.3), (0, 4.6, 5.5), 29, 31, 4)),
 (Z[5], Z[6], "G", cam((.8, -6.4, 2.8), (.2, -5.4, 2.7), (0, 0, 3.4), (0, 0, 3.4), 29, 31, 3)),
 (Z[6], LIB - .1, "D", cam((-2.4, -8.8, 1.8), (-1.2, -8.2, 1.7), (0, 3, 6.2), (0, 3, 4.6), 26, 27, 5)),
 (LIB - .1, Z[7], "D", cam((1.0, -7.4, 3.0), (.3, -6.6, 2.9), (.2, 0, 3.6), (.2, 0, 3.6), 29, 31, 3.4)),
 (Z[7], Z[8], "N", cam((-1.0, -8.2, 3.2), (-.2, -7.2, 3.2), (0, .6, 4.4), (0, .6, 4.4), 28, 30, 4)),
 (Z[8], Z[9], "E", cam((-.5, -5.0, 3.6), (-.9, -4.2, 3.5), (-.6, -.7, 3.1), (-.9, -.7, 3.1), 32, 34, 2.2)),
 (Z[9], VDD - .5, "K", cam((1.0, -7.6, 3.2), (.2, -6.8, 3.0), (0, .4, 2.9), (0, .4, 2.8), 29, 30, 3.4)),
 (VDD - .5, Z[10], "K", cam((-.8, -5.0, 3.7), (-.3, -4.2, 3.7), (0, 1.4, 3.4), (0, 1.4, 3.4), 29, 31, 3)),
 (Z[10], FIN + 9, "F", cam((.4, -7.4, 3.0), (0, -6.9, 2.9), (0, 0, 2.85), (0, 0, 2.8), 31, 32, 3.4)),
]
