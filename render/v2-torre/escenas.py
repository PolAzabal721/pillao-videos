# El rascacielos por error. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; CRE = .3; DOS = kw(2, "dos", -.1) if False else TT[2] + FR[2]["w"][2][1] - .1; ENV = kw(2, "enviar", -.12); D12 = kw(3, "doscientos", -.2); PLA = kw(4, "nuevo", -.15); MAP = kw(5, "mapa", -.3); QUE = kw(6, "qué", -.15); SEG = kw(7, "segunda", -.25); ATE = kw(8, "aterrizan", -.35); FUI = kw(9, "eso", -.15); REV = kw(10, "revisa", -.2)
TIPO.update(est=dict(ropa="#3fa7ff", ropa2="#ffffff", pant="#3a4a7a", pelo="#d98a3a", piel="#f4cfa8", zap="#ffffff", corte="revuelto", cascos=0), pil=dict(ropa="#3a3f5e", ropa2="#ffd23f", pant="#2b2d3a", pelo="#4a2c1a", piel="#c98a62", zap="#101014", corte="melena", cascos=1), vec=dict(ropa="#f2b43c", ropa2="#c98a22", pant="#5a4636", pelo="#cfd2da", piel="#f2c79b", zap="#2a1d18", corte="lado", gafas2=1), vec2=dict(ropa="#e26d8f", ropa2="#b84d6c", pant="#4a3a6a", pelo="#8b8f9c", piel="#e8b48a", zap="#ffffff", corte="mono"))
CC = [("#fff0d8", "#c4523c"), ("#dff0ff", "#4a6fae"), ("#ffe0c8", "#8a5534"), ("#e8f6d8", "#3f8f6a"), ("#ffe8f0", "#a4486a")]
def torre(g, w=2.6, d=2.4, H=44):   # aguja de 212 pisos: tramos con ventanas. f(u) crece
    v = vac((0, 0, 0), g); mv = matimg("x_vent", .25, .14); q = []
    for k in range(7): z = vac((0, 0, 0), v); a = w * (1 - .045 * k); h = H / 7; caja((a - .03, d * (1 - .045 * k) - .03, h), (0, 0, h / 2), mat("#ced8ea", .4), z, .04); plano(a - .1, h - .1, (0, -d * (1 - .045 * k) / 2 - .005, h / 2), mv, z); [plano(d * (1 - .045 * k) - .1, h - .1, (s * (a / 2 + .005), 0, h / 2), mv, z, (90, 0, 90 * s)) for s in (-1, 1)]; q.append((z, h))
    pu = vac((0, 0, 0), v); cil(.9, 3.6, (0, 0, 1.8), mat("#e6ecf8", .3), pu, r2=.1); bola(.16, (0, 0, 3.8), mat("#ff3a3a", .2, 0, 8), pu)
    def f(u): z = 0; [(setattr(o, "location", (0, 0, z + h * u * i)), setattr(o, "scale", (1, 1, max(.001, u)))) for i, (o, h) in enumerate(q)]; pu.location = (0, 0, H * u); pu.scale = (max(.001, cl(u * 1.6)),) * 3
    f.v = v; return f

# ================= B. El barrio de casitas =================
B_ = vac((0, 0, 0)); fon(B_, "x_cielo", em=1.05, y=80, w=240, h=330, z=112); caja((160, 120, .4), (0, 40, -.2), matimg("x_cesped", .95, 0, False, (10, 8)), B_, 0); caja((160, 4.2, .1), (0, -1.6, .02), mat("#5a6072", .8), B_, 0); [caja((1.3, .16, .04), (x * 3, -1.6, .09), mat("#ffffff", .7), B_, 0) for x in range(-6, 7)]; nubes(B_, ((-13, 60, 40, 3), (12, 64, 30, 3.6), (4, 66, 52, 3)))
for f, y in enumerate((4.6, 12.5, 21, 30, 40)):
    for k in range(-3 - f, 4 + f):
        if f == 0 and k == 0: continue
        casita(B_, k * 5.6 + (f % 2) * 2, y, 1.0, *CC[(k * 2 + f) % 5]); (k + f) % 2 and arbol(B_, k * 5.6 + 2.8 + (f % 2) * 2, y - .8, .9, ("#58b86c", "#7ac75a", "#3f9d6a")[k % 3])
bc = casita(B_, 0, 4.6, 1.0, "#fff0d8", "#c4523c"); bt = torre(B_); bt.v.location = (0, 4.6, 0); hB = humo(B_, 22, "#e8dcc0", .7); v1 = Pj("vec", B_, (-1.9, .9, 0), 178, .9); v2 = Pj("vec2", B_, (1.8, .7, 0), 182, .88); s212 = letrero(B_, "x_212", 3.2, 1.53, "#1c182c"); sseg = letrero(B_, "x_seg", 3.6, 1.5, "#1c182c")
for q, dl in ((v1, 0), (v2, .12)): q.poses = [(-9, "saluda", 0), (CRE + .3 + dl, "manos_arriba", .15), (Z[7], "explica", 0), (SEG + dl, "casco", .2)]; q.emos = [(-9, "feliz", 0), (CRE + .3, "susto", .1)]; q.giros = [(-9, 12 if q is v1 else -12, 0), (CRE + .35 + dl, 172 if q is v1 else 188, .3)]; q.mira = [(-9, (0, 0), 0), (CRE + .5, (0, 1), .2)]; q.salta = [(CRE + .25 + dl, .7, .45)]
re_ = vac((0, 0, 0), B_); caja((9.2, .5, .08), (0, 0, 0), mat("#ffffff", .8), re_, 0)
def actB(t):
    v1.pon(t); v2.pon(t); u = (.42 * out((t - CRE) / .5) + .58 * back((t - kw(0, "creó", -.35)) / 1.1, .7)) if t < Z[1] else 1; fin = t >= Z[10]
    bt(max(.001, .03 + .97 * u) if t > CRE else .001); ver(bc, t < CRE + .12); hB(t, CRE, (0, 3.6, .8), 3.6, 1.2); pop(s212, t, kw(0, "rascacielos", -.1), Z[1], (0, -.4, 5.7), .95, -4, True); pop(sseg, t, SEG, Z[8], (0, 1.2, 6.5), .95, -4, True); re_.location.z = -60
DECORADOS["B"] = (B_, actB, ("#dff0ff", .5)); luz("AREA", (-10, -10, 16), 3000, "#fff0d2", 7, B_, (0, 4, 3)); luz("AREA", (10, -8, 9), 900, "#cfe0ff", 6, B_, (0, 4, 2)); luz("AREA", (0, -6, 26), 2600, "#fff4e0", 8, B_, (0, 6, 14))

# ================= H. El cuarto del estudiante =================
H_ = hab(200, "x", "suelo_claro") if False else vac((200, 0, 0)); cuarto(H_, 12, 9, 17, matimg("suelo_claro", .4, 0, False, (2, 2)), matimg("x_pared", .8, 0, False, (3, 4)), zoc="#8a94d0"); tres(H_, e=(420, 340, 260), c=("#ffd9a0", "#8f9cff", "#7fd0ff")); ventana(H_, 3.2, 4.3, 5.8, 2.8, 3.6, "noche", 1.1); cuadro(H_, (-3.6, 4.34, 6.4), "x_uni", 1.6, 2.2); mesa(H_, (0, -.3, 0), 5.0); caja((4.0, .9, .16), (-3.6, 4.0, 4.4), mat("#c98a4a", .5), H_, .04); libros(H_, (-5.2, 4.0, 4.5), 14); lampara(H_, (2.0, -.3, 1.85), "#ffb866", 90); silla(H_, (0, 1.15, 0), 0, "#4a5ae0")
mh = Pj("est", H_, (0, 1.1, .1), 0, 1.0); mh.voz = "H"; po = vac((-.1, -.7, 1.86), H_); caja((1.7, 1.1, .08), (0, 0, .04), mat("#c9ccd6", .3, .6), po, .04); ta = vac((0, -.52, .08), po, (0, 0, 0)); caja((1.7, .07, 1.15), (0, 0, .56), mat("#c9ccd6", .3, .6), ta, .04); ta.rotation_euler = (R(30), 0, 0); po.scale = (.78,) * 3; luz("AREA", (0, -.5, 2.7), 20, "#bfe0ff", .8, H_, (0, 1.4, 3.2)); taz = vac((-1.7, -.5, 1.86), H_); cil(.24, .42, (0, 0, .21), mat("#ff7a3c", .3), taz); vapor(H_, (-1.7, -.5, 2.4)) if False else None
mh.poses = [(-9, "sentado", 0), (kw(1, "apuntar", -.1), "escribe", .3), (Z[2], "sent_mano", 0), (ENV, "escribe", .15)]; mh.emos = [(-9, "normal", 0), (Z[1] + .5, "sueno", .3)]; mh.mira = [(-9, (0, -.6), 0), (Z[2] + .1, (.3, -.6), 0), (ENV + .35, (0, 0), .2)]
def actH(t): mh.pon(t)
DECORADOS["H"] = (H_, actH, ("#a8b0ff", .3))

# ================= P. La pantalla: se cuela el doce =================
P_ = vac((400, 0, 0)); fon(P_, None, "#1a2050", .3); caja((9.4, .5, 7.2), (0, .3, 4.2), mat("#16181f", .3), P_, .2); pm = {n: plano(8.8, 6.6, (0, -.02 - .001 * k, 4.2), matimg(n, .3, 1.25), P_) for k, n in enumerate(("x_m0", "x_m2", "x_m212"))}; te = vac((0, -3.0, .5), P_, (18, 0, 0)); caja((6.4, 2.4, .3), (0, 0, 0), mat("#d8dbe4", .4), te, .12); tk = []
for k, (s_, x, y) in enumerate((("1", -1.6, 0), ("2", 0, 0), ("3", 1.6, 0))): o = vac((x, y, .3), te); caja((1.3, 1.3, .5), (0, 0, 0), mat("#ffffff" if s_ != "2" else "#ffd23f", .4), o, .14); letra(s_, .8, mat("#1c182c", .5), o, (0, 0, .28)).rotation_euler = (0, 0, 0); tk.append(o)
de = vac((0, 0, -60), P_); [caja((.62, 1.7, .62), (0, .75, 0), mat("#f4cfa8", .45), de, .26)]; caja((.5, .1, .4), (0, .0, .26), mat("#ffe6d8", .4), de, .05); cur = vac((0, 0, -60), P_); caja((.5, .1, .8), (0, 0, 0), mat("#ffffff", .3, 0, .6), cur, .05, (0, 24, 0)); luz("AREA", (-4, -8, 9), 700, "#ffe6c8", 5, P_, (0, -2, 2)); luz("AREA", (5, -7, 6), 420, "#9fb0ff", 5, P_, (0, -2, 2))
GOL = [D12 + .02, D12 + .3, D12 + .52]
def actP(t):
    a = t < Z[3]; elige(pm, ("x_m0" if t < DOS + .4 else "x_m2") if a else "x_m212" if t > GOL[2] else "x_m2"); gs = [(DOS + .35, 1)] if a else [(GOL[0], 0), (GOL[2], 1)]
    for k, o in enumerate(tk): o.location.z = .3 - .22 * max([math.exp(-((t - g_) / .07) ** 2) for g_, q in gs if q == k] or [0])
    g_, q = min(gs, key=lambda x: abs(t - x[0])); x = (-1.6, 0, 1.6)[q]; h = 1.0 * min(1, abs(t - g_) / .22); de.location = (x, -3.15, 1.5 + h) if (not a or t < ENV - .2) else (0, 0, -60); de.rotation_euler = (R(-52), 0, 0)
DECORADOS["P"] = (P_, actP, ("#8fa0ff", .4))

# ================= G. El planeta entero en una caja =================
G_ = vac((600, 0, 0)); fon(G_, None, "#141a48", .5, y=50); estrellas(G_, 170, 26, (-6, 30), (20, 40), 5); cj = vac((0, .4, 0), G_); mc = mat("#ff7a3c", .4); caja((5.0, 4.0, .3), (0, 0, .15), mc, cj, .05); [caja(d_, p_, mc, cj, .05) for d_, p_ in (((5, .3, 2.4), (0, 2, 1.3)), ((5, .3, 2.4), (0, -2, 1.3)), ((.3, 4, 2.4), (-2.5, 0, 1.3)), ((.3, 4, 2.4), (2.5, 0, 1.3)))]; [caja((2.4, 4.1, .16), (s * 3.5, 0, 2.5), mc, cj, .04, (0, s * 28, 0)) for s in (-1, 1)]; caja((26, 20, .3), (0, 3, -.16), mat("#2a3078", .5), G_, 0)
gm = vac((0, .4, 4.4), G_); mundo(2.3, (0, 0, 0), matimg("x_tierra", .6, .1), gm); ed = []
for k in range(26):
    a, b = k * 2.4, math.asin(-.72 + 1.44 * (k + .5) / 26); d_ = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); o = vac(tuple(d_ * 2.26), gm); o.rotation_euler = d_.to_track_quat("Z", "Y").to_euler(); q = vac((0, 0, 0), o); h = .3 + .14 * (k % 4); caja((.26, .26, h), (0, 0, h / 2), mat(CC[k % 5][0], .5), q, .03); caja((.3, .3, .1), (0, 0, h + .04), mat(CC[k % 5][1], .5), q, .03); ed.append((q, k))
av = [avioneta(G_, (0, 0, -60), c, "#ffffff", .3) for c in ("#ff6a3d", "#ffd23f", "#4fd0ff")]; hilo = [cil(.03, 1, (0, 0, -60), mat("#ffd23f", .3, 0, 3), G_, bev=0) for _ in range(10)]; pap = vac((0, 0, -60), G_); caja((2.7, .1, 2.05), (0, .06, 0), mat("#ffffff", .5), pap, .05); plano(2.6, 1.95, (0, 0, 0), matimg("x_m212", .4, .7), pap); luz("AREA", (-6, -7, 9), 900, "#fff0d8", 5, G_, (0, 0, 4)); luz("AREA", (6, -6, 5), 500, "#7f9cff", 5, G_, (0, 0, 4)); luz("AREA", (0, 7, 9), 700, "#c89aff", 5, G_, (0, 0, 4))
def actG(t):
    u = back((t - PLA) / .6); gm.scale = (max(.01, .2 + .8 * u),) * 3; gm.location.z = 1.6 + 3.1 * cl(u, 0, 1.2) + .1 * math.sin(t * 2); gm.rotation_euler = (R(16), 0, t * .8)
    for q, k in ed: q.scale = (1, 1, max(.001, back((t - Z[5] - .03 * k) / .35)))
    for i, f_ in enumerate(av): a = -t * 1.3 + i * 2.1; f_(t); f_.v.location = (math.cos(a) * 3.0, .4 + math.sin(a) * 3.0, 4.6 + .9 * math.sin(i * 2)) if t > PLA + .3 else (0, 0, -60); f_.v.rotation_euler = (0, R(-14), a + math.pi)
    k = t - MAP; cj.rotation_euler = (R(2.4 * math.sin(t * 41)), R(2.4 * math.sin(t * 37)), 0) if t < PLA else (0, 0, 0); pap.location = (.75, -2.6 - .4 * out(k / .3), 5.9 + .06 * math.sin(t * 3)) if k > 0 else (0, 0, -60); pap.scale = (max(.01, back(k / .3)),) * 3; pap.rotation_euler = (0, R(5), R(-7))
DECORADOS["G"] = (G_, actG, ("#8f9cff", .36))

# ================= C. La cabina =================
C_ = vac((800, 0, 0)); fon(C_, "x_cielo", em=1.05, y=60, w=110, h=147, z=36); cs = vac((0, 0, 0), C_); caja((120, 80, .4), (0, 40, -9), matimg("x_cesped", .95, 0, False, (8, 6)), cs, 0); ct = torre(cs, 3.2, 3.0, 34); ct.v.location = (.2, 34, -9); ct(1); [casita(cs, x, y, 1.1, *CC[(x + y) % 5]).__setattr__("location", (x, y, -8.8)) for x, y in ((-11, 26), (-6, 30), (6, 27), (12, 31), (-14, 38), (9, 40), (-8, 44))]; nu = nubes(C_, ((-9, 40, 14, 2), (10, 46, 18, 2.4), (-14, 50, 24, 2.6)))
caja((9.4, 12, .3), (0, 0, -1.2), mat("#343a56", .6), C_, 0); caja((1.7, .5, 2.4), (-.05, -.95, .6), mat("#7a3f2f", .7), C_, .2) if False else None; pn = vac((0, 0, 0), C_); mn = mat("#2b2f45", .5); caja((9, 1.4, 1.5), (0, 3.0, 1.0), mn, pn, .2); [(cil(.42, .1, (x, 2.24, 1.25), mat("#0c0d12", .3), pn, (90, 0, 0)), cil(.36, .12, (x, 2.22, 1.25), mat(c, .4, 0, .7), pn, (90, 0, 0)), caja((.05, .04, .3), (x, 2.12, 1.32), mat("#ffffff", .3, 0, 2), pn, .01, (0, x * 60, 0))) for x, c in ((-2.4, "#2f8f6a"), (-1.4, "#3a5ab0"), (1.4, "#a8402f"), (2.4, "#2f8f6a"))]; [caja((.24, .3, 7), (x, 3.0, 4.2), mn, pn, .08, (0, x * 3.4, 0)) for x in (-3.4, 3.4)]; caja((.16, .3, 6), (0, 3.0, 4.6), mn, pn, .06); caja((9, .4, .5), (0, 3.0, 7.2), mn, pn, .1); vol = vac((-.2, 1.9, 1.5), C_); caja((1.4, .16, .24), (0, 0, 0), mat("#16181f", .5), vol, .08); [caja((.24, .2, .6), (x, 0, .2), mat("#16181f", .5), vol, .08) for x in (-.7, .7)]
cp = Pj("pil", C_, (0, .2, -1.0), 180, 1.0); cp.voz = "L"; cp.poses = [(-9, "teclea", 0), (QUE, "senala", .2)]; cp.emos = [(-9, "normal", 0), (kw(6, "control", 0), "susto", .15)]; cp.giros = [(-9, 180, 0), (Z[6] + .06, 24, 0), (QUE - .1, 158, .3)]; cp.mira = [(-9, (0, 0), 0)]; mic = caja((.4, .06, .06), (.5, -.72, .42), mat("#0c0d12", .4), cp.cab, .02, (0, 0, -20)); luz("AREA", (-4, -5, 5), 500, "#ffe6c8", 4, C_, (0, 0, 2.4)); luz("AREA", (0, 8, 9), 900, "#dff0ff", 6, C_, (0, 0, 2.4)); luz("AREA", (5, -3, 4), 260, "#9fc4ff", 4, C_, (0, 0, 2.4))
def actC(t): cp.pon(t); cs.rotation_euler = (0, R(3 * math.sin(t * 1.3)), 0); cs.location.y = -3.2 * (t - Z[6]); vol.rotation_euler = (0, R(12 * math.sin(t * 1.9)), 0)
DECORADOS["C"] = (C_, actC, ("#cfe4ff", .4))

# ================= A. Arriba del todo, sobre las nubes =================
A_ = vac((1000, 0, 0)); fon(A_, "x_alto", em=1.05, y=70, w=120, h=160, z=30); na = nubes(A_, tuple((x, y, z, s) for x, y, z, s in ((-9, 14, -5, 3.4), (8, 18, -5.4, 4), (0, 26, -5, 5), (-16, 30, -4, 5), (16, 34, -4, 5), (-4, 6, -6.4, 3), (6, 4, -7, 3))), "#ffe9e2", .3); at = vac((0, 0, 0), A_); caja((6.2, 9.4, .5), (0, 2.4, -.25), mat("#8f9ab8", .6), at, .06); caja((5.8, 9.0, 24), (0, 2.4, -12.4), matimg("x_vent", .3, .14), at, 0); plano(5.8, 12, (0, -2.12, -6.5), matimg("x_vent", .3, .14), at); [caja((.3, 1.1, .03), (0, -1.4 + 1.9 * k, .02), mat("#ffffff", .6), at, 0) for k in range(5)]; [(caja((.12, .12, .8), (x, y, .4), mat("#c9ccd6", .4), at, .02), bola(.14, (x, y, .85), mat("#ff3a3a", .3, 0, 5), at)) for x in (-2.8, 2.8) for y in (-1.8, 2.4, 6.6)]
aa = avioneta(A_, (0, 0, 0), "#ff6a3d", "#ffffff", 1.0); ap = Pj("pil", A_, (0, 0, -60), 0, .9); hA = humo(A_, 12, "#ffffff", .3); gA = [Pj(k, A_, (x, y, 0), gi, .8) for k, x, y, gi in (("fan1", -2.2, .4, 24), ("fan3", 2.2, .6, -24))]; fiesta(gA, ATE + .5, Z[9] + 1, .6, .5); pi = letrero(A_, "x_212", 0.1, 0.1); sil = [silla(A_, (x, y - .1, -.55), 0, "#ffd23f") for x, y in ()]
def actA(t):
    [q.pon(t) for q in gA]; aa(t); u = cl((t - Z[8]) / max(.4, ATE + .45 - Z[8])); s = t - ATE - .45
    if u < 1: aa.v.location = (3.5 * (1 - u) ** 2 * math.cos(u * 3), 17 * (1 - out(u)) + 1.4, 1.2 + 6 * (1 - su(u))); aa.v.rotation_euler = (R(8 * (1 - u)), R(-26 * (1 - u) * math.sin(u * 6)), R(14 * (1 - u)))
    else: aa.v.location = (0, 1.4 - 1.0 * out(s / .7), 1.2 + .28 * abs(math.sin(s * 9)) * math.exp(-s * 3)); aa.v.rotation_euler = (R(7 * math.exp(-s * 4)), 0, 0)
    hA(t, ATE + .45, (0, 1.6, .3), 1.6, .8)
DECORADOS["A"] = (A_, actA, ("#ffd8d0", .42)); luz("AREA", (-6, -7, 7), 1000, "#ffd0b0", 5, A_, (0, 1, 1)); luz("AREA", (7, -5, 6), 520, "#a0b4ff", 5, A_, (0, 1, 1)); luz("AREA", (0, 10, 9), 900, "#ffb0a0", 5, A_, (0, 1, 1))

# ================= S. Lo ve en la tele de un bar =================
S_ = hab(1200, "#b8483f", "suelo_osc", 12, 9, 17, "#ffd9a0"); [caja((12, .06, 1.7), (0, 4.42, .85), mat("#7a2f2a", .6), S_, 0)]; ts = tele(S_, (0, 3.7, 5.6), ["x_tele"], 4.0, 0, 1.5, False); mesa(S_, (0, .2, 0), 3.4, 1.5, 1.7, "#7a4a30"); [(cil(.3, .5, (x, .1, 2.02), mat(c, .2), S_, r2=.36)) for x, c in ((-1.1, "#ffd23f"), (1.1, "#ff7a3c"))]; [luz("POINT", (x, 1.2, 7.4), 120, "#ffcf90", .4, S_) for x in (-3.4, 3.4)]; [cil(.6, .5, (x, 1.2, 7.7), mat("#ffd9a0", .5, 0, 1.6), S_, r2=.2) for x in (-3.4, 3.4)]
sh = Pj("est", S_, (0, -1.3, 0), 0, 1.0); sh.voz = "H"; s_a = Pj("fan2", S_, (-2.7, .9, 0), -40, .92); s_b = Pj("fan1", S_, (2.7, .9, 0), 40, .92)
for q in (s_a, s_b): q.poses = [(-9, "senala", 0), (Z[9] + .7, "manos_arriba", .2)]; q.emos = [(-9, "feliz", 0)]; q.giros = [(-9, 170 if q is s_a else 190, 0), (FUI + .3, 20 if q is s_a else -20, .3)]; q.mira = [(-9, (0, .8), 0), (FUI + .3, (.6 if q is s_a else -.6, 0), .2)]
sh.poses = [(-9, "casco", 0), (FUI, "manos_arriba" if False else "explica", .2)]; sh.emos = [(-9, "susto", 0), (FUI + .2, "nervio", .1)]; sh.giros = [(-9, 160, 0), (Z[9] + .1, 0, .3)]; sh.mira = [(-9, (0, .2), 0), (Z[9] + .5, (.8, 0), .15), (FUI, (0, 0), .15)]
def actS(t): [q.pon(t) for q in (sh, s_a, s_b)]; pon_tele(ts, "x_tele")
DECORADOS["S"] = (S_, actS, ("#ffb890", .32))

# ================= F. Cierre: la torre se desinfla =================
F_ = vac((1400, 0, 0)); fon(F_, "x_cielo", em=1.05, y=80, w=200, h=230, z=66); caja((160, 120, .4), (0, 40, -.2), matimg("x_cesped", .95, 0, False, (10, 8)), F_, 0); nubes(F_, ((-12, 60, 34, 3), (11, 64, 42, 3.4)))
for f, y in enumerate((8, 16, 26)):
    for k in range(-2 - f, 3 + f): (f or k) and casita(F_, k * 5.8 + (f % 2) * 2, y, 1.0, *CC[(k * 3 + f) % 5])
ft = torre(F_); ft.v.location = (0, 8, 0); fc = casita(F_, 0, 8, 1.0, "#fff0d8", "#c4523c"); jF = juego(F_, 3.0); cF = confeti(F_, n=110); fh = Pj("est", F_, (-1.95, -.2, 0), 12, .92); fl = Pj("pil", F_, (1.95, -.2, 0), -12, .92); s2 = letrero(F_, "x_2", 2.3, 1.15, "#3cb060"); fa = avioneta(F_, (0, 0, -60), "#ffd23f", "#ffffff", .8)
fh.poses = [(-9, "apenado", 0), (Z[10] + .6, "triunfo", .2), (REV, "senala", .2)]; fh.emos = [(-9, "nervio", 0), (Z[10] + .6, "feliz", .1), (REV, "pillo", .1)]; fl.poses = [(-9, "cruza", 0), (Z[10] + .6, "triunfo", .2)]; fl.emos = [(-9, "pillo", 0), (Z[10] + .6, "feliz", .1)]; fiesta([fl], Z[10] + 1.0, FIN + 1, .8, .35); fiesta([fh], REV + .7, FIN + 1, .9, .3)
def actF(t):
    fh.pon(t); fl.pon(t); k = t - Z[10]; ft(max(.001, 1 - back(k / .8, .6))); ver(fc, k > .72); jF(t, Z[10] + .35, 1e9, (0, .4, .3), 1.02); cF(t, Z[10] + .5); pop(s2, t, Z[10] + .75, 1e9, (0, 5.2, 7.4), 1.0, -4, True); fa(t); fa.v.location = (-9 + 4.2 * k, 12, 10 + .5 * math.sin(t * 2)); fa.v.rotation_euler = (0, R(-10), R(90))
DECORADOS["F"] = (F_, actF, ("#dff0ff", .5)); luz("AREA", (-8, -9, 12), 1900, "#fff0d2", 6, F_, (0, 1, 2)); luz("AREA", (8, -7, 7), 700, "#cfe0ff", 5, F_, (0, 1, 2)); luz("AREA", (0, 12, 14), 1500, "#fff4e0", 6, F_, (0, 1, 2))

PLANOS = [
 (0, kw(0, "creó", -.35), "B", cam((2.2, -7.2, 3.4), (1.4, -8.0, 2.8), (0, 3.4, 2.9), (0, 3.4, 5.4), 28, 26, 5)),
 (kw(0, "creó", -.35), Z[1], "B", cam((-1.6, -9.6, 2.0), (-.4, -10.8, 1.6), (0, 4.4, 5.6), (0, 4.4, 11.6), 25, 22, 6)),
 (Z[1], kw(1, "apuntar", -.15), "H", cam((-2.0, -6.6, 5.2), (-1.0, -5.6, 5.0), (0, .8, 3.1), (0, .8, 3.0), 31, 32, 3)),
 (kw(1, "apuntar", -.15), Z[2], "H", cam((3.0, -3.6, 3.7), (2.4, -2.9, 3.6), (0, .7, 2.7), (0, .7, 2.7), 31, 33, 2.4)),
 (Z[2], DOS + .1, "H", cam((1.6, -3.4, 3.9), (1.0, -2.9, 3.7), (0, .9, 3.0), (0, .9, 3.0), 33, 34, 2)),
 (DOS + .1, ENV, "P", cam((.4, -11.4, 5.2), (.8, -10.2, 5.0), (.2, 0, 3.4), (.8, 0, 3.5), 30, 32, 6)),
 (ENV, Z[3], "H", cam((-1.7, -3.7, 4.6), (-1.2, -3.2, 4.4), (0, .9, 3.0), (0, .9, 2.95), 33, 35, 2)),
 (Z[3], Z[4], "P", lambda u, t: cam((.5, -11.2, 5.2), (1.9, -7.4, 4.8), (.4, 0, 3.4), (1.9, 0, 4.1), 30, 33, 6)(cl((t - GOL[2] + .1) / .5), t)),
 (Z[4], Z[5], "G", cam((-1.4, -10.6, 5.6), (-.5, -9.2, 5.0), (0, .4, 3.6), (0, .4, 4.2), 30, 31, 4)),
 (Z[5], Z[6], "G", cam((1.4, -7.8, 5.6), (.5, -7.2, 5.4), (.2, .4, 4.7), (.4, .4, 4.9), 30, 31, 4)),
 (Z[6], QUE, "C", cam((-1.5, 4.6 - 9.4, 3.0), (-1.0, -4.2, 2.8), (0, .3, 2.0), (0, .3, 2.0), 30, 32, 3)),
 (QUE, Z[7], "C", cam((1.5, -5.4, 3.4), (.9, -4.6, 3.3), (0, 6, 2.6), (.1, 6, 3.0), 27, 28, 9)),
 (Z[7], SEG - .1, "B", cam((2.6, -4.6, 3.2), (1.8, -5.4, 2.6), (.2, 2.4, 3.0), (.1, 3.4, 4.6), 29, 27, 4)),
 (SEG - .1, Z[8], "B", cam((-1.4, -9.0, 2.2), (-.3, -10.2, 1.8), (0, 4.4, 5.4), (0, 4.4, 10.4), 25, 23, 6)),
 (Z[8], ATE + .25, "A", cam((-3.4, -6.6, 5.0), (-2.4, -6.0, 4.4), (0, 3.4, 2.6), (0, 2.6, 2.2), 27, 28, 5)),
 (ATE + .25, Z[9], "A", cam((2.6, -7.4, 4.4), (1.8, -8.2, 5.2), (0, 1.4, 1.5), (0, 1.4, 1.0), 28, 26, 5)),
 (Z[9], Z[10], "S", cam((.6, -6.6, 3.8), (.1, -5.4, 3.6), (0, .4, 3.8), (0, -.4, 3.4), 31, 34, 2.8)),
 (Z[10], REV, "F", cam((.5, -8.6, 2.8), (.2, -7.6, 2.8), (0, 2, 4.2), (0, 1, 3.4), 29, 31, 4)),
 (REV, FIN + 9, "F", cam((.2, -7.4, 2.8), (0, -6.8, 2.8), (0, 0, 2.7), (0, 0, 2.6), 32, 33, 3.4)),
]
