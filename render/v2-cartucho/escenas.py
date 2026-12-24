# Los cartuchos enterrados en el desierto. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; ENT = kw(0, "enterró", -.2); NAV = kw(1, "navidad", -.25); POZ = kw(4, "caes", -.1); SUB = kw(4, "subes", -.05); VUE = kw(4, "vuelves", -.05); VER_ = kw(6, "vertedero", -.35); CEM = kw(6, "cemento", -.45); EXC = kw(8, "alguien", -.15); AQU = kw(9, "están", -.1); APL = kw(10, "aplastados", -.1); PALA = kw(11, "pala", -.35)
TIPO.update(prog=dict(ropa="#e8853a", ropa2="#f5e3c0", pant="#5a4636", pelo="#6b3f22", piel="#f2c79b", zap="#f2efe6", corte="afro", gafas2=1), jef=dict(ropa="#7a3f6a", ropa2="#5e2f52", pant="#3a2a3f", pelo="#8b8f9c", piel="#e8b48a", zap="#2a1d18", corbata="#ffc23f", barba="#8b8f9c", corte="lado", ancho=1.2),
 nina=dict(ropa="#ff7ab0", ropa2="#d95a90", pant="#4a5fb0", pelo="#7a4524", piel="#f4cfa8", zap="#ffffff", corte="coletas"), mama=dict(ropa="#3fa796", ropa2="#2f8272", pant="#33406e", pelo="#4a2c1a", piel="#f2c79b", zap="#2a1d18", corte="melena"), dep=dict(ropa="#d8323c", ropa2="#ffffff", pant="#23262f", pelo="#2b1c12", piel="#c98a62", zap="#101014", corte="corto"),
 obr=dict(ropa="#ff8a2f", ropa2="#d96a1a", pant="#33406e", pelo="#2b1c12", piel="#d99e74", zap="#5a3a28", gorra="#ffd23f", corte="corto"), arq=dict(ropa="#d8c08a", ropa2="#b89e68", pant="#7a6444", pelo="#8a4a24", piel="#f2c79b", zap="#5a3a28", gorra="#b08a50", corte="corto"), abu=dict(ropa="#5b6ee1", ropa2="#4252b8", pant="#3a2a3f", pelo="#e6e8ee", piel="#e6b894", zap="#2a1d18", barba="#e6e8ee", corte="lado"))
def cart(g, viejo=False, s=1.0):   # cartucho inventado
    v = vac((0, 0, -60), g); v.scale = (s,) * 3; m = mat("#6a5444" if viejo else "#1d1a22", .8 if viejo else .4); caja((1.0, .22, 1.1), (0, 0, 0), m, v, .06); caja((.7, .16, .2), (0, 0, -.62), m, v, .03); plano(.84, .59, (0, -.115, .14), matimg("x_etiqv" if viejo else "x_etiq", .6, .15), v); return v

# ================= D. El desierto al atardecer: el camión y el hoyo =================
D_ = vac((0, 0, 0)); fon(D_, "x_tarde", em=1.0, y=62, w=210, h=147, z=36); hoyo(D_, -2.6, 2.6, -1.0, 3.4, matimg("x_arena", .95, 0, False, (3, 3)), matimg("x_tierra", .95), 3.4); mesa_d(D_, -17, 40, 18, 11); mesa_d(D_, 16, 46, 22, 15, "#b8543c", "#d87a50"); [cactus(D_, *q) for q in ((-6.4, 9, 1.0), (6.8, 12, 1.3), (9.5, 7, .8))]; [roca(D_, *q) for q in ((-4.4, 4.6, .7), (4.6, -1.8, .6), (5.2, 5.6, 1.0))]
cam_ = volquete(D_, (-.2, 8.6, 0), 180, "#ffb52e", 1.05); bD = chorro(D_, lambda k: cart(D_, False, .62), 46, (-.2, 4.9, 4.2), (0, 1.2, -1.6), .5, 1.35, 1.5, 5); mon = [cart(D_, False, .62) for _ in range(120)]
for k, o in enumerate(mon): o.location = (rn.uniform(-2.3, 2.3), rn.uniform(-.7, 3.1), rn.uniform(-1.5, -.55)); o.rotation_euler = (rn.random() * 6, rn.random() * 6, rn.random() * 6)
ob1 = Pj("obr", D_, (-3.3, -.6, 0), 40, .95); ob2 = Pj("obr", D_, (3.35, .3, 0), -50, .95); mang = vac((0, 0, 0), D_); ce = [bola(.36, (0, 0, -60), mat("#b9bcc6", .35), D_, (1, 1, 1.5)) for _ in range(26)]; los = caja((5.1, 4.3, .5), (0, 1.2, -60), mat("#b9bcc6", .7), D_, .1); cub = vac((3.0, 4.4, 5.4), D_); cil(.75, 2.2, (0, 0, 0), mat("#d8dbe4", .4, .3), cub, (0, 118, 25), r2=.5); hD = humo(D_, 12, "#e8b88a", .24)
pal_ = []
for q, s_ in ((ob1, 1), (ob2, -1)): v = vac((0, -.1, -.1), q.mano["d"], (-60, 0, 0)); cil(.05, 2.2, (0, 0, .2), mat("#8a5a34", .6), v); caja((.5, .08, .6), (0, 0, -1.1), mat("#8b8f9c", .3, .8), v, .06); pal_.append(v)
ob1.poses = [(-9, "manos_arriba", 0)] + [(k * .5, ("golpe", "agarra")[k % 2], .3) for k in range(1, 7)] + [(Z[6], "manos_arriba", 0), (CEM, "senala", .2)]; ob2.poses = [(-9, "agarra", 0)] + [(k * .5 + .2, ("agarra", "golpe")[k % 2], .3) for k in range(1, 7)] + [(Z[6], "explica", 0), (CEM + .4, "triunfo", .2)]; ob1.emos = [(-9, "feliz", 0)]; ob2.emos = [(-9, "serio", 0), (CEM, "feliz", 0)]
def actD(t):
    b = t >= Z[6]; ob1.pon(t); ob2.pon(t); cam_(52 if t < ENT + 1 or b else 52); bD(t, -9, CEM if b else 1e9); c = su((t - CEM) / 1.0) if b else 0; los.location.z = -2.2 + 1.75 * c if c > 0 else -60; cub.location.z = 5.4 if t > CEM - .1 and b else -60; hD(t, ENT + .1, (0, 1.6, -.6), 2.4, .8) if not b else None
    for k, o in enumerate(ce):
        if not (b and t > CEM): o.location.z = -60; continue
        u = (t * 1.5 + k / 26) % 1; q_ = .8 + .35 * math.sin(k * 2.3); o.location = (2.4 - 2.0 * u, 3.9 - 2.4 * u, 4.9 - 5.6 * u * u); o.scale = (q_, q_, 1.4)
    for v in pal_: v.location.z = -.1 if not b else -60
DECORADOS["D"] = (D_, actD, ("#ffcfa0", .42)); luz("AREA", (-7, -8, 9), 1500, "#ffd0a0", 5, D_, (0, 1, 1)); luz("AREA", (8, -6, 7), 700, "#b0a0ff", 5, D_, (0, 1, 1)); luz("AREA", (4, 14, 12), 1500, "#ff9a5a", 6, D_, (0, 0, 2)); luz("POINT", (0, 1, .6), 60, "#ffb080", .5, D_)

# ================= O. La oficina de 1982 en Navidad =================
O_ = hab(200, "#d99a4e", "suelo_osc", 13, 10, 17, "#fff0d0"); [caja((.7, .06, 17), (x, 4.93, 8.5), mat("#c97f38", .8), O_, 0) for x in (-5.6, -3.4, -1.2, 1.0, 3.2, 5.4)]; ventana(O_, -3.2, 4.8, 6.0, 3.0, 3.6, "noche", 1.1); an = arbolnav(O_, (4.3, 3.2, 0), 1.0); mesa(O_, (-.9, .2, 0), 4.4); mo = monitor(O_, (-1.7, .3, 1.76), ["x_juego"], 0, 1.1); teclado(O_, (-1.6, -.45, 1.82)); cal = vac((1.4, 4.8, 6.0), O_); caja((2.5, .1, 2.95), (0, .06, 0), mat("#ffffff", .5), cal, .04); plano(2.4, 2.84, (0, 0, 0), matimg("x_cal", .5, .35), cal); s5 = letrero(O_, "x_5sem", 3.4, 1.6, "#d61e30")
oJ = Pj("jef", O_, (1.9, -.7, 0), 0, 1.06); oJ.voz = "J"; oH = Pj("prog", O_, (-1.1, -.9, 0), 0); oH.voz = "H"; re = vac((.1, -.1, -.1), oJ.mano["d"]); cil(.36, .12, (0, -.1, 0), mat("#ffd23f", .2, .7), re, (90, 0, 0)); plano(.5, .5, (0, -.17, 0), mat("#ffffff", .5), re)
oJ.poses = [(-9, "explica", 0), (NAV, "senala", .22), (Z[2], "saluda", .2), (Z[3], "jarras" if "jarras" in POSE else "cruza", .2)]; oJ.emos = [(-9, "feliz", 0), (Z[3], "pillo", 0)]; oJ.giros = [(-9, 30, 0), (Z[2], 14, .2), (Z[3], 40, 0)]; oJ.sitio = [(-9, (1.9, -.7, 0), 0), (NAV, (-.6, -1.0, -60), 0), (Z[2], (.3, -1.2, 0), 0), (Z[3], (2.0, -.4, 0), 0)]
oH.poses = [(-9, "pie", 0), (NAV + .1, "manos_arriba", .2), (Z[3], "manos_arriba", 0), (Z[3] + .7, "explica", .2)]; oH.emos = [(-9, "normal", 0), (NAV + .1, "feliz", .1), (Z[3], "susto", 0)]; oH.giros = [(-9, -34, 0), (Z[3], 0, 0)]; oH.sitio = [(-9, (-1.1, -.9, 0), 0), (Z[2], (-2.4, -.6, 0), 0), (Z[3], (0, -1.2, 0), 0)]; oH.salta = [(NAV + .15, .4, .4)]; oH.mira = [(-9, (.8, .1), 0), (Z[3], (.3, .1), 0), (Z[3] + .7, (0, .1), .1)]; oH.tiembla = [(Z[3], Z[4], 1.4)]
def actO(t): oJ.pon(t); oH.pon(t); an(t); pop(s5, t, kw(2, "semanas", -.25), Z[3], (.62, 1.0, 6.25), .84, -4, True); cal.rotation_euler = (0, R(5 * math.sin((t - NAV) * 9) * math.exp(-(t - NAV) * 2)) if t > NAV else 0, 0)
DECORADOS["O"] = (O_, actO, ("#ffd9a0", .34))

# ================= J. Dentro del juego: el muñeco y el pozo =================
J_ = vac((400, 0, 0)); V1, V2 = "#4fae4a", "#3f9640"; [caja((1.2, .6, 1.2), (-6 + 1.2 * a, .5, .6 + 1.2 * b), mat(V1 if (a + b) % 2 else V2, .7, 0, .5), J_, 0, seg=1) for a in range(11) for b in range(8) if not (4 <= a <= 6 and b >= 2)]; plano(40, 40, (0, 6, 12), mat("#3a6cf0", .9, 0, .55), J_); [caja((3.7, .3, 9.4), (0, .9, 7.0), mat("#16331c", .9, 0, .2), J_, 0) for _ in (0,)]
[caja((1.2, .8, 1.2), (x, .5, 9.6 + 1.2 * b + 0), mat(V1 if b % 2 else V2, .7, 0, .5), J_, 0, seg=1) for x in () for b in range(2)]
[pixel(J_, ["..bbb..", ".bbbbb.", "bbbbbbb"], {"b": "#ffffff"}, .3, .2, .9, (x, 4, z)) for x, z in ((-3.4, 13.4), (2.8, 14.6), (.4, 16.2))]; [pixel(J_, [".a.", "aca", ".a.", ".v."], {"a": "#ffd23f", "c": "#ff7a3c", "v": "#2f7a3a"}, .22, .2, .8, (x, .3, 9.6)) for x in (-3.4, -4.6, 3.3, 4.7)]
MU = ["..oooo..", ".oooooo.", ".obooboo"[:8], ".oooooo.", "..oooo..", ".rrrrrr.", "orrrrrro", "..rrrr..", "..a..a..", ".aa..aa."]; mu = pixel(J_, MU, {"o": "#ffcf5a", "b": "#1a1420", "r": "#e23b45", "a": "#4a2c6a"}, .3, .5, .85); som = caja((2.2, .3, .1), (0, -.2, -60), mat("#16331c", .9), J_, 0); es = [pixel(J_, [".s", "ss", "s."], {"s": "#ffe27a"}, .2, .2, 2.5, (0, 0, -60)) for _ in range(5)]; hJ = [caja((.4, .4, .4), (0, 0, -60), mat("#e8f7d8", .8, 0, .7), J_, 0, seg=1) for _ in range(10)]
ALT, FON = 9.6, 2.4
caja((16, .6, 6), (0, .5, -3.0), mat(V2, .7, 0, .5), J_, 0)
def actJ(t):
    e = lambda q: math.floor(q * 12) / 12; k = e(t); x, z, r = -3.6, ALT, 0
    if k < POZ: u = cl((k - Z[4]) / max(.2, POZ - Z[4])); x = -3.8 + 3.3 * u; z = ALT + .3 * (int(k * 8) % 2)
    elif k < SUB: u = (k - POZ) / .32; x = -.3 + .3 * cl(u); z = max(FON, ALT - 7.2 * u * u) if u < 1 else FON; r = 0
    elif k < VUE: u = cl((k - SUB) / max(.3, VUE - SUB - .28)); x = .2 + .3 * math.sin(k * 24) * (u < 1) + 2.2 * cl((u - .9) / .1); z = FON + (ALT - FON) * su(u)
    else: u = (k - VUE) / .34; x = 2.3 - 2.1 * cl(u * 1.4); z = max(FON, ALT + 1.6 * u - 8.8 * u * u) if u < 1 else FON; r = -90 * cl(u)
    x, z = round(x / .15) * .15, round(z / .15) * .15; mu.location = (x, -.1, z + (.3 if r else 0)); mu.rotation_euler = (0, R(r), 0); mu.scale = (1 if int(k * 6) % 2 or t > VUE + .4 else -1, 1, 1)
    for a, b in ((POZ + .32, 0), (VUE + .34, 1)):
        for i, o in enumerate(hJ[b * 5:b * 5 + 5]): u = (k - a) / .4; o.location = ((i - 2) * (.5 + 1.2 * u), -.5, FON + .2 + 1.4 * u * (1 - u) * (3 - abs(i - 2))) if 0 <= u < 1 else (0, 0, -60)
    for i, o in enumerate(es): a = k * 4 + i * 1.257; o.location = (x + math.cos(a) * 1.3, -.4 + .5 * math.sin(a), FON + 3.1) if t > VUE + .45 else (0, 0, -60)
DECORADOS["J"] = (J_, actJ, ("#c8ffd0", .7)); luz("AREA", (0, -12, 10), 700, "#ffffff", 8, J_, (0, 0, 6))

# ================= T. La tienda: la montaña de devoluciones =================
T_ = hab(600, "x", "suelo_claro", 13, 10, 17, "#ffffff") if False else vac((600, 0, 0)); cuarto(T_, 13, 10, 17, matimg("suelo_claro", .4, 0, False, (2, 2)), matimg("x_papel", .8, 0, False, (3, 3)), zoc="#3f7fae"); tres(T_, e=(560, 380, 300), c=("#fff0d8", "#bcd4ff", "#ffd0b0"))
for f in range(3): caja((12, 1.0, .16), (0, 4.3, 4.0 + 2.6 * f), mat("#c98a4a", .5), T_, .04); [caja((.75, .3, 1.1), (-5.4 + .95 * k, 4.2, 4.65 + 2.6 * f), mat(COLC[(k * 3 + f) % 7], .5), T_, .04) for k in range(12)]
sd = letrero(T_, "x_dev", 4.6, 1.25, "#d61e30"); sd.location = (0, 2.4, 6.7); caja((6.4, 1.4, 2.1), (0, .9, 1.05), mat("#3f7fae", .5), T_, .1); caja((6.7, 1.7, .16), (0, .85, 2.2), mat("#fff4e0", .3), T_, .05); mt = [cart(T_, False, .85) for _ in range(70)]
for k, o in enumerate(mt): n_ = k // 14; o.location = (rn.uniform(-1, 1) * (3.0 - .45 * n_), .9 + rn.uniform(-.4, .5), 2.6 + .5 * n_ + rn.uniform(-.1, .1)); o["z"] = o.location.z; o.rotation_euler = (R(rn.uniform(60, 110)), rn.random() * 6, rn.random() * 6)
tD = Pj("dep", T_, (0, 2.1, .5), 0, 1.0); tN = Pj("nina", T_, (.55, -1.5, 0), 12, .72); tN.voz = "L"; tM = Pj("mama", T_, (-1.25, -1.0, 0), -14, .98); cn = cart(tN.tr, False, .8); cn.location = (0, -.86, .55); cn.rotation_euler = (R(-8), 0, 0)
tN.poses = [(-9, "abraza", 0)]; tN.emos = [(-9, "triste", 0)]; tN.mira = [(-9, (-.9, .7), 0), (kw(5, "devolver", -.1), (0, .1), .2)]; tM.poses = [(-9, "apenado", 0), (kw(5, "devolver", .2), "explica", .2)]; tM.emos = [(-9, "pena", 0)]; tM.mira = [(-9, (.8, -.6), 0)]; tD.poses = [(-9, "manos_arriba", 0)]; tD.emos = [(-9, "susto", 0)]; cae = [cart(T_, False, .85) for _ in range(8)]
def actT(t):
    tD.pon(t); tN.pon(t); tM.pon(t)
    for k, o in enumerate(cae): u = ((t - Z[5]) * 1.5 + k / 8) % 1; o.location = ((-1) ** k * (1.2 + .25 * k), .7, 8.4 - 5.4 * u); o.rotation_euler = (t * 5 + k, t * 3, k)
DECORADOS["T"] = (T_, actT, ("#fff0dc", .42))

# ================= F. La hoguera: la leyenda =================
F_ = vac((800, 0, 0)); fon(F_, "x_noche", em=1.15, y=52, w=74, h=98.6, z=37); caja((120, 70, .4), (0, 20, -.2), mat("#6a4a78", .95), F_, 0); mesa_d(F_, -15, 34, 14, 7, "#3a2a5a", "#4a3670"); mesa_d(F_, 15, 38, 18, 9, "#352654", "#453066"); cactus(F_, -5.4, 6, 1.1, "#2a5a58"); cactus(F_, 5.8, 8, 1.4, "#2a5a58"); fg = hoguera(F_, (0, .3, 0), 1.05, 900); [cil(.45, 2.4, (x, y, .4), mat("#5a3a28", .9), F_, (90, 0, a)) for x, y, a in ((-2.6, .9, 60), (2.6, .9, -60))]
fA = Pj("abu", F_, (0, 2.4, 0), 0, .98); f1 = Pj("fan1", F_, (-2.3, 1.0, 0), 62, .8); f2 = Pj("nina", F_, (2.25, .9, 0), -62, .72); lin_ = vac((0, -.2, .05), fA.mano["d"]); fA.poses = [(-9, "explica", 0), (kw(7, "leyenda", -.5), "golpe_arriba", .3)]; fA.emos = [(-9, "fijo", 0), (kw(7, "leyenda", -.5), "susto", .1)]; f1.poses = [(-9, "sentado", 0), (kw(7, "leyenda", -.1), "sent_arriba", .15)]; f2.poses = [(-9, "sentado", 0), (kw(7, "leyenda", -.05), "sent_arriba", .15)]
for q in (f1, f2): q.sitio = [(-9, (q.base.x, q.base.y, -.32), 0)]; q.emos = [(-9, "nervio", 0), (kw(7, "leyenda", -.1), "susto", .1)]; q.mira = [(-9, (.2, .3), 0)]
luz("SPOT", (0, -.2, 1.0), 260, "#ffb070", .2, F_, (0, 2.4, 3.6), 60); luz("AREA", (-5, -6, 7), 260, "#7f8cff", 5, F_, (0, 1, 2)); luz("AREA", (4, 8, 8), 380, "#8f7cff", 5, F_, (0, 1, 2))
def actF(t): [q.pon(t) for q in (fA, f1, f2)]; fg(t)
DECORADOS["F"] = (F_, actF, ("#6a6ad0", .26))

# ================= E. 2014: la excavadora =================
E_ = vac((1000, 0, 0)); fon(E_, "x_dia", em=1.0, y=62, w=210, h=147, z=36); hoyo(E_, -2.4, 2.4, .2, 4.0, matimg("x_arena", .95, 0, False, (3, 3)), matimg("x_tierra", .95), 2.6); mesa_d(E_, 15, 44, 20, 13); mesa_d(E_, -19, 48, 16, 9, "#b8543c", "#d87a50"); nubes(E_, ((-9, 40, 27, 2.2), (8, 44, 33, 2.6))); [cactus(E_, *q) for q in ((6.6, 13, 1.1), (-8.2, 14, 1.4))]
ex = excavadora(E_, (0, 9.2, 0), 0, "#ffc21f", 1.15); eB = [cart(E_, True, .6) for _ in range(14)]; tie = [bola(rn.uniform(.1, .26), (0, 0, -60), matimg("x_tierra", .95), E_) for _ in range(26)]; hE = humo(E_, 14, "#dcae7c", .26); s14 = letrero(E_, "x_dos", 2.7, 1.0, "#1e1628"); eg = [Pj(k, E_, (x, y, 0), g_, .82) for k, x, y, g_ in (("fan1", -4.0, 1.6, 140), ("fan2", -3.5, 3.6, 120), ("fan3", 3.7, 3.4, -120), ("mama", 4.1, 1.4, -140))]; fiesta(eg, EXC + 1.0, EXC + 5, .7)
eH = Pj("arq", E_, (0, -1.4, 0), 0, 1.0); eH.voz = "H"; cm = cart(E_, True, .95); br_ = [bola(.05, (0, 0, -60), mat("#fff3c8", .2, 0, 6), E_) for _ in range(12)]
eH.poses = [(-9, "agarra", 0), (Z[9], "explica", 0), (AQU, "ofrece", .25)]; eH.emos = [(-9, "susto", 0), (AQU, "feliz", .15)]; eH.mira = [(-9, (.7, -.5), 0), (AQU, (0, 0), .15)]
def actE(t):
    a = Z[8] <= t < Z[9]; k = t - EXC; u = su(k / .7); w = su((k - .7) / .7); z9 = t >= Z[9] and t < Z[10]; eH.pon(t); [q.pon(t) for q in eg]; pop(s14, t, Z[8] + .12, EXC + .2, (0, -.4, 6.2), .9, -4, True)
    ex(0, 34 - 60 * u + 72 * w, 64 - 34 * u + 6 * w, 20 + 50 * u - 20 * w - 60 * su((k - 1.45) / .3)); hE(t, EXC + .55, (0, 2.2, 0), 2.6, 1.0)
    if t < Z[9]: eH.raiz.location.z = -60
    bpy.context.view_layer.update(); m = ex.cuch.matrix_world.translation - E_.location
    for i, o in enumerate(eB + tie):
        j = i * 1.7; s = k - 1.4 - .03 * i
        if a and k > .6 and s < 0: o.location = (m.x + .55 * math.sin(j * 3) * 1.1, m.y + .4 * math.cos(j * 2), m.z - .5 + .25 * (i % 4)); o["p"] = tuple(o.location)
        elif a and s >= 0: o.location = (.55 * math.sin(j * 3) * (1.6 + s * 2.2), 2.4 - s * 1.6 + math.cos(j * 2), max(-2.2, 6.0 + 1.0 * s - 7 * s * s)); o.rotation_euler = (s * 6 + j, s * 4, j)
        else: o.location = (0, 0, -60)
    cm.location = (.78, -2.28, 2.35 + .5 * back((t - AQU + .1) / .3) + .03 * math.sin(t * 3)) if z9 and t > AQU - .1 else (0, 0, -60); cm.rotation_euler = (R(-6), 0, R(-10 + 6 * math.sin(t * 2)))
    if z9: ex.v.location.z = -60
    else: ex.v.location.z = 0
    for i, o in enumerate(br_): s = t - AQU; q = i * .52; o.location = (.78 + math.cos(q) * (.5 + 1.1 * out(s / .6)), -2.0, 2.85 + math.sin(q) * (.5 + 1.1 * out(s / .6))) if z9 and 0 < s < .7 else (0, 0, -60)
DECORADOS["E"] = (E_, actE, ("#dff0ff", .46)); luz("AREA", (-7, -8, 10), 1500, "#fff0d2", 5, E_, (0, 1, 2)); luz("AREA", (8, -6, 7), 600, "#cfe0ff", 5, E_, (0, 1, 2)); luz("AREA", (0, 12, 12), 1300, "#fff0c8", 6, E_, (0, 2, 2))

# ================= M. El museo =================
M_ = hab(1200, "#27304f", "suelo_osc", 14, 10, 17, "#c79a3a", noche=True, luces=dict(e=(420, 300, 320), c=("#ffe0b0", "#8f9cff", "#c89aff"))); [cil(.34, 17, (x, 4.2, 8.5), mat("#d8cfe0", .4), M_) for x in (-5.4, 5.4)]; [(caja((2.2, .3, 7.4), (x, 4.7, 5.6), mat("#8a2438", .8), M_, .1)) for x in (-3.0, 3.0)]
caja((2.3, 2.0, 2.2), (0, .8, 1.1), mat("#efe6d2", .5), M_, .08); caja((2.5, 2.2, .16), (0, .8, 2.24), mat("#c79a3a", .25, .9), M_, .04); vm = cart(M_, True, 1.35); [caja((.07, .07, 2.6), (x * 1.1, .8 + y * .95, 3.6), mat("#c79a3a", .25, .9), M_, .02) for x in (-1, 1) for y in (-1, 1)]; [caja((2.27, .07, .07), (0, .8 + y * .95, 4.9), mat("#c79a3a", .25, .9), M_, .02) for y in (-1, 1)]; luz("SPOT", (0, -1.6, 9.5), 2400, "#fff0c8", .25, M_, (0, .8, 3.0), 26); s13 = letrero(M_, "x_1300", 2.9, 1.35, "#1e1628")
m1 = Pj("nina", M_, (-1.75, -1.5, 0), 150, .74); m2 = Pj("abu", M_, (1.8, -1.4, 0), -150, .96); m1.poses = [(-9, "manos_arriba", 0), (APL, "senala", .2)]; m2.poses = [(-9, "cruza", 0), (APL + .5, "casco", .2)]; 
pv = [bola(.018, (0, 0, -60), mat("#ffe9c0", .3, 0, 2), M_) for _ in range(40)]
def actM(t): m1.pon(t); m2.pon(t); vm.location = (0, .8, 3.45 + .07 * math.sin(t * 2)); vm.rotation_euler = (R(-6), 0, R(26 * math.sin(t * 1.1) + 360 * out((t - APL) / 1.6) * (t > APL))); pop(s13, t, Z[10] + .06, APL, (0, -.2, 6.1), .92, -4, True); [setattr(o, "location", (1.6 * math.sin(i * 2.1 + t * .2), .4 + math.cos(i * 3.3), 2.6 + (i * .37 + t * .22) % 4.5)) for i, o in enumerate(pv)]
DECORADOS["M"] = (M_, actM, ("#8f8cd8", .22))

# ================= C. Cierre: el juego sale de la arena =================
C_ = vac((1400, 0, 0)); fon(C_, "x_tarde", em=1.0, y=62, w=210, h=147, z=36); caja((120, 70, .4), (0, 20, -.2), matimg("x_arena", .95, 0, False, (3, 3)), C_, 0); mesa_d(C_, 14, 40, 18, 12); mesa_d(C_, -20, 46, 18, 9, "#b8543c", "#d87a50"); [cactus(C_, *q) for q in ((-5.6, 8, 1.2), (5.9, 9, 1.0))]; bola(2.5, (0, .8, -.3), matimg("x_arena", .95), C_, (1.35, .8, .32)); jC = juego(C_, 3.0); cC = confeti(C_, n=110); cH = Pj("arq", C_, (-1.95, -.2, 0), 12, .92); cN = Pj("nina", C_, (1.95, -.3, 0), -12, .74); pC = vac((0, 0, -60), C_); cil(.06, 2.4, (0, 0, 1.0), mat("#8a5a34", .6), pC); caja((.56, .08, .7), (0, 0, -.4), mat("#8b8f9c", .3, .8), pC, .06); hC = humo(C_, 16, "#e8b07c", .26)
cH.poses = [(-9, "agarra", 0), (Z[11] + .5, "manos_arriba", .2), (PALA, "senala", .15), (PALA + .5, "triunfo", .2)]; cH.emos = [(-9, "serio", 0), (Z[11] + .4, "feliz", .1)]; cN.emos = [(-9, "susto", 0), (Z[11] + .5, "feliz", .1)]; cN.poses = [(-9, "pie", 0), (Z[11] + .5, "triunfo", .2)]; fiesta([cN], Z[11] + 1.2, FIN + 1, .8, .35); fiesta([cH], PALA + .9, FIN + 1, .9, .3)
def actC(t):
    cH.pon(t); cN.pon(t); k = t - Z[11] - .28; jC(t, Z[11] + .28, 1e9, (0, .5, .35), 1.02); cC(t, Z[11] + .5); hC(t, Z[11] + .28, (0, .3, .3), 2.6, .9); s = t - PALA
    if s < 0: pC.location = (-1.1, -.7, 1.2); pC.rotation_euler = (0, R(10), 0)
    else: pC.location = (-1.1 - 5.2 * s, .4 + 5 * s, 1.2 + 9 * s - 7 * s * s); pC.rotation_euler = (s * 8, s * 5, 0)
DECORADOS["C"] = (C_, actC, ("#ffcfa0", .44)); luz("AREA", (-6, -8, 9), 1150, "#ffe0b8", 5, C_, (0, 0, 2)); luz("AREA", (7, -7, 6), 620, "#c0b0ff", 5, C_, (0, 0, 2)); luz("AREA", (3, 10, 10), 1000, "#ff9a5a", 6, C_, (0, 0, 2))

PLANOS = [
 (0, ENT + .35, "D", cam((2.6, -6.6, 5.4), (1.2, -5.6, 5.0), (0, 2.6, 2.0), (0, 2.6, 2.2), 27, 28, 5)),
 (ENT + .35, Z[1], "D", cam((-2.4, -4.6, 2.2), (-1.4, -3.8, 2.4), (0, 2.2, 1.5), (0, 2.2, 1.7), 28, 30, 4)),
 (Z[1], NAV, "O", cam((-1.4, -8.6, 4.0), (-.6, -7.8, 3.8), (.4, 0, 3.5), (.4, 0, 3.5), 31, 32, 3.4)),
 (NAV, Z[2], "O", cam((1.6, -5.2, 4.6), (2.0, -4.2, 4.9), (2.4, 3.4, 4.6), (2.5, 3.4, 4.9), 28, 30, 3)),
 (Z[2], Z[3], "O", cam((-.6, -5.6, 3.5), (0, -4.9, 3.5), (.3, -1.0, 3.7), (.3, -1.0, 3.8), 33, 34, 2)),
 (Z[3], Z[4], "O", cam((.7, -4.9, 3.6), (.2, -4.1, 3.5), (0, -1.2, 3.1), (0, -1.2, 3.1), 33, 36, 2)),
 (Z[4], SUB, "J", cam((0, -17, 8.2), (0, -16, 7.6), (0, 0, 8.0), (0, 0, 7.4), 34, 34, 16)),
 (SUB, Z[5], "J", cam((0, -13.6, 6.6), (0, -13.0, 6.4), (0, 0, 6.4), (0, 0, 6.2), 32, 33, 16)),
 (Z[5], Z[6], "T", cam((.9, -7.4, 3.4), (.4, -6.4, 3.3), (-.1, -.6, 3.3), (0, -.6, 3.2), 31, 33, 3)),
 (Z[6], VER_, "D", cam((-6.4, -4.6, 5.6), (-5.0, -4.8, 5.0), (-.2, 4.5, 3.2), (0, 4.0, 2.8), 27, 28, 5)),
 (VER_, Z[7], "D", cam((.8, -5.0, 6.8), (.4, -4.4, 6.0), (.2, 1.6, .9), (.2, 1.6, .9), 28, 30, 4)),
 (Z[7], kw(7, "leyenda", -.55), "F", cam((-.6, -8.0, 2.6), (-.1, -6.8, 2.7), (0, 2, 4.3), (0, 2, 4.0), 29, 30, 4)),
 (kw(7, "leyenda", -.55), Z[8], "F", cam((.9, -3.6, 3.0), (.4, -2.6, 3.2), (0, 2.4, 3.7), (0, 2.4, 3.6), 32, 34, 2.4)),
 (Z[8], EXC + .35, "E", cam((-2.8, -7.6, 3.0), (-1.8, -7.0, 3.2), (0, 6, 3.9), (0, 6, 3.7), 28, 29, 5)),
 (EXC + .35, Z[9], "E", cam((2.6, -4.8, 3.0), (1.8, -5.4, 3.4), (0, 3.2, 2.5), (0, 3.2, 4.4), 28, 29, 4)),
 (Z[9], Z[10], "E", cam((.8, -5.6, 3.4), (.4, -4.8, 3.2), (.25, -1.6, 3.0), (.3, -1.6, 2.9), 33, 35, 2)),
 (Z[10], APL, "M", cam((-1.0, -8.6, 4.4), (-.4, -7.6, 4.2), (0, .8, 3.9), (0, .8, 3.8), 32, 33, 2.6)),
 (APL, Z[11], "M", cam((1.5, -3.6, 2.7), (-.9, -3.0, 3.0), (0, .8, 3.55), (0, .8, 3.6), 32, 35, 2.2)),
 (Z[11], FIN + 9, "C", cam((.4, -7.0, 2.7), (0, -6.6, 2.7), (0, 0, 2.55), (0, 0, 2.55), 32, 33, 3.4)),
]
