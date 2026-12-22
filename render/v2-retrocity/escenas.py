# Retro City Rampage DX. Se ejecuta dentro de _v2/motor.py.
exec(open(os.path.join(P, "..", "_v2", "decorados.py"), encoding="utf8").read())
TIPO["prog"] = dict(ropa="#e2574c", ropa2="#b9403a", pant="#2b3350", pelo="#c9862f", piel="#f4cfa8", zap="#ffffff", capucha=1, corte="revuelto")
TIPO["amigo"] = dict(ropa="#3f8f8a", ropa2="#2f6d6a", pant="#3a3f4e", pelo="#5b4636", piel="#d99e74", zap="#20222c", corte="corto", barba="#5b4636", ancho=1.15)
CORTE = lambda i: TT[i] - .06; T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15 = (CORTE(i) for i in range(1, 16))
def coche(p, c, s=1.0):
    v = vac((0, 0, 0), p); v.scale = (s,) * 3; caja((2.4, 1.2, .5), (0, 0, .5), mat(c, .25), v, .14); caja((1.3, 1.06, .5), (-.1, 0, .94), mat("#1d2340", .15), v, .14); caja((1.1, 1.1, .1), (-.1, 0, 1.2), mat(c, .25), v, .04); [cil(.27, .2, (x, y, .27), mat("#15151b", .6), v, (90, 0, 0)) for x in (-.75, .75) for y in (-.56, .56)]; [bola(.1, (1.2, y, .55), mat("#fff3c0", .2, 0, 5), v) for y in (-.35, .35)]; return v
def casa(p, x, y, w, d, h, c, n=3):
    v = vac((x, y, 0), p); caja((w, d, h), (0, 0, h / 2), mat(c, .6), v, .06); caja((w + .16, d + .16, .16), (0, 0, h), mat("#fff3da", .5), v, .04); r = int(h / .8)
    [caja((w / n * .55, .05, .42), ((k - (n - 1) / 2) * w / n, -d / 2 - .01, .6 + f * .78), mat("#ffe9a8" if (k * 3 + f * 5) % 4 else "#5b6a94", .3, 0, 1.2 if (k * 3 + f * 5) % 4 else 0), v, .02, seg=1) for k in range(n) for f in range(r)]; return v
COLC = ["#e85d4a", "#3fa7ff", "#ffc23f", "#4dba7a", "#a458ff", "#ff7ab0", "#23b5a6"]
def consola(p):   # consola inventada, gris y granate, con ranura arriba
    v = vac((0, 0, 0), p); caja((4.6, 3.4, 1.2), (0, 0, .6), mat("#d8d5cd", .4), v, .14); caja((4.62, 3.42, .22), (0, 0, .5), mat("#5a5860", .5), v, .05); caja((2.8, 1.4, .08), (0, .3, 1.2), mat("#2b2a32", .5), v, .03); [caja((.5, .1, .24), (x, -1.72, .85), mat("#b0283a", .4), v, .04) for x in (-1.7, -1.05)]; [cil(.22, .1, (x, -1.72, .42), mat("#24232b", .4), v, (90, 0, 0)) for x in (.9, 1.6)]; bola(.07, (-2.0, -1.74, .4), mat("#ff4d4d", .3, 0, 6), v); return v

# ================= G. Meter la ciudad en la consola =================
G_ = vac((0, 0, 0)); cuarto(G_, 14, 11, 11, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#3a4f9a", .8), zoc="#ffd23f"); cil(3.8, .06, (0, 0, .03), mat("#ffd23f", .9), G_, v=64); con = consola(G_); con.scale = (1.0,) * 3; con.location = (0, .6, 0); [caja((1.6, .08, 2.2), (x, 5.44, 6.2), mat(c, .5), G_, .03) for x, c in ((-4, "#e85d4a"), (4, "#4dba7a"))]
mini = vac((0, 0, 0), G_); caja((3.0, 1.5, .24), (0, 0, 0), mat("#4a4f66", .7), mini, .05); [setattr(casa(mini, -1.15 + k * .57, .28 * (-1) ** k, .5, .55, 1.0 + .5 * ((k * 7) % 3), COLC[k], 2), "scale", (1, 1, 1)) for k in range(5)]; mc = [coche(mini, c, .22) for c in ("#e23b45", "#ffd23f")]
gH = Pj("prog", G_, (0, .7, 3.9), 0); gH.voz = None; luz("AREA", (-5, -6, 8), 820, "#ffe6c6", 4, G_, (0, .5, 2.6)); luz("AREA", (6, -4, 7), 460, "#9fb6ff", 4, G_, (0, .5, 2.6)); luz("AREA", (0, 4.6, 9), 320, "#ff9ad0", 4, G_, (0, 0, 2))
gH.poses = [(-9, "golpe", 0), (TT[0] + 2.2, "enfado", .3)] ; gH.emos = [(-9, "enfado", 0), (TT[0] + 3.0, "nervio", .3)]; gH.sitio = [(-9, (0, 1.6, 0), 0)]; gH.mira = [(-9, (0, -.5), 0)]
def actG(t):
    k = (t * 1.6) % 1; h = abs(math.sin(k * math.pi)); gH.sitio = [(-9, (0, .75, 3.1 + .75 * h), 0)]; gH.poses = [(-9, "triunfo" if k < .5 else "manos_arriba", 0)]; gH.pon(t); q = 2.15 - min(.75, t * .16) - .12 * (h < .25); mini.location = (.0, .75, q); mini.scale = (1 + .12 * (h < .25), 1, 1 - .16 * (h < .25)); con.scale = (1 + .02 * (h < .25), 1, 1 - .04 * (h < .25))
    for j, c in enumerate(mc): a = t * 2.2 + j * 3.1; c.location = (1.3 * math.cos(a), -.6, .12); c.rotation_euler = (0, 0, 0 if math.sin(a) < 0 else R(180))
DECORADOS["G"] = (G_, actG, ("#cfd6ff", .34))

# ================= C. La ciudad del caos (2002) =================
Cz = vac((200, 0, 0)); caja((60, 7, .3), (0, 0, -.15), mat("#454a5e", .8), Cz, 0); [caja((60, 3, .4), (0, y, -.1), mat("#c9b9a6", .7), Cz, 0) for y in (5, -5)]; caja((60, 40, .1), (0, 24, -.1), mat("#7f86a0", .8), Cz, 0); [caja((1.2, .16, .04), (x * 2.6, 0, .02), mat("#ffe07a", .6), Cz, 0) for x in range(-9, 10)]; plano(70, 50, (0, 34, 16), matimg("dia", .6, .9), Cz)
[casa(Cz, -13 + k * 3.7, 8.6 + (k % 2), 3.2, 3, 5.5 + (k * 5) % 6, COLC[k % 7]) for k in range(8)]; [casa(Cz, -14 + k * 4.2, 14.5, 3.8, 3, 11 + (k * 7) % 6, COLC[(k + 3) % 7]) for k in range(8)]; car = [(coche(Cz, c, 1.15), y, v, o) for c, y, v, o in (("#e23b45", -1.6, 9, 0), ("#ffd23f", 1.7, -7, 2), ("#3fa7ff", -1.7, 7.4, 9), ("#4dba7a", 1.6, -8.6, 11), ("#a458ff", -1.5, 8.2, 17))]; [(cil(.09, 3.4, (x, 3.7, 1.7), mat("#23283f", .4), Cz), bola(.3, (x, 3.7, 3.5), mat("#fff0c0", .3, 0, 3), Cz)) for x in (-6, 0, 6)]
gen = [Pj(k, Cz, (x, y, .1), g, .85) for k, x, y, g in (("fan1", -2.3, -3.9, 20), ("fan2", 2.2, -3.8, -20), ("fan3", -.6, 3.9, 0), ("fan4", 3.0, 4.0, 0))]; agua = [(bola(.14, (0, 0, 0), mat("#bfe8ff", .1, 0, .4), Cz), rn.random(), rn.random() * 6.28) for _ in range(40)]; cil(.28, .8, (-3.6, 3.7, .5), mat("#e23b45", .4), Cz); ca2 = vac((0, 3.0, 6.6), Cz); caja((1.9, .16, 1.9), (0, .1, 0), mat("#ffffff", .5), ca2, .08); plano(1.8, 1.8, (0, 0, 0), matimg("x_2002", .5, .3), ca2)
luz("AREA", (-9, -11, 14), 2600, "#fff0d2", 6, Cz, (0, 1, 2)); luz("AREA", (10, -7, 9), 1000, "#a9d0ff", 6, Cz, (0, 1, 2))
for i, q in enumerate(gen): q.poses = [(-9, ("manos_arriba", "triunfo", "manos_arriba", "manos_arriba")[i], 0)]; q.emos = [(-9, ("susto", "feliz", "susto", "nervio")[i], 0)]; q.salta = [(T1 + k * .6 + i * .13, .5, .4) for k in range(9)]; q.sitio = [(-9, tuple(q.base), 0), (T1, tuple(q.base), 0), (T1 + 1.2, (q.base.x + (4 if i > 1 else 0), q.base.y, .1), 3)]; q.giros = [(-9, q.giro if i < 2 else 80, 0)]; q.anda = [(T1, T2, 4)] if i > 1 else []
def actC(t):
    [q.pon(t) for q in gen]; ca2.rotation_euler = (0, R(5 * math.sin(t * 3)), R(8 * math.sin(t * 2)))
    for o, y, v, d in car: x = ((t - T1) * v + d * (1 if v > 0 else -1)) % 26 * 1.0; x = x - 13; o.location = (x, y + .25 * math.sin(t * 4 + d), .08 * abs(math.sin(t * 9 + d))); o.rotation_euler = (0, R(-3 * math.sin(t * 8 + d)), R((0 if v > 0 else 180) + 9 * math.sin(t * 5 + d)))
    for o, q, a in agua: u = (t * 1.1 + q) % 1; o.location = (-3.6 + math.cos(a) * u * 1.4, 3.7 + math.sin(a) * u * .8, .9 + 5.2 * u - 5.4 * u * u)
DECORADOS["C"] = (Cz, actC, ("#cfe6ff", .5))

# ================= K. El cuarto: la idea y el amigo =================
K = vac((400, 0, 0)); cuarto(K, 13, 10, 11, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#7a4a86", .8), zoc="#ffe6c4"); ventana(K, 3.8, 4.9, 4.8, 2.6, 3.0, "dia", 1.0); caja((4.6, 1.4, .16), (-2.6, 3.4, 1.6), matimg("mesa", .3), K, .05); [caja((.16, 1.3, 1.6), (x, 3.4, .8), mat("#2b2d3a", .4), K, .04) for x in (-4.7, -.5)]; mk = monitor(K, (-2.6, 3.6, 1.68), ["x_ciudad"], 0, 1.1); planta(K, (5.6, 3.6, 0), 1.3); caja((3.4, .6, .1), (-2.6, 4.65, 5.4), mat("#8a5534", .5), K, .03); libros(K, (-4.0, 4.6, 5.45), 10)
cil(3.2, .05, (0, .2, .03), mat("#e8b84a", .95), K, v=64); cil(2.6, .06, (0, .2, .035), mat("#5b6ee1", .95), K, v=64); kH = Pj("prog", K, (-1.25, .4, 0), 12); kA = Pj("amigo", K, (1.35, .5, 0), -14, 1.04); kH.voz = "H"; kA.voz = "J"; mk2 = consola(kH.mano["d"]); mk2.scale = (.26,) * 3; mk2.location = (0, -.35, -.2); mk2.rotation_euler = (R(50), 0, 0)
bom = vac((-1.25, .3, 5.0), K); bola(.42, (0, 0, .2), mat("#ffe27a", .2, 0, 4), bom); cil(.2, .3, (0, 0, -.3), mat("#c9ced9", .3, .7), bom); lb = luz("POINT", (-1.25, -.2, 4.8), 0, "#ffe27a", .4, K); dq = vac((0, -.3, -.2), kH.mano["d"]); caja((1.0, .07, 1.0), (0, 0, 0), mat("#23252f", .4), dq, .04); plano(.72, .45, (0, -.045, -.2), matimg("x_disq", .5, .3), dq); caja((.5, .08, .3), (0, -.005, .33), mat("#c9ced9", .25, .8), dq, .02)
luz("AREA", (-5, -5, 7.2), 640, "#ffe3bd", 4, K, (0, 1, 2.4)); luz("AREA", (5.6, -4, 6.4), 400, "#a9c0ff", 3.4, K, (0, 1, 2.4)); luz("AREA", (0, 4.2, 8.4), 220, "#ff9ad0", 3, K, (0, 0, 2))
kH.poses = [(-9, "susurra", 0), (T2 + .5, "ofrece", .3), (T3, "ofrece", 0), (T4, "triunfo", 0), (T9, "triunfo", 0), (T10, "explica", 0), (T12, "ofrece", 0), (T13, "triunfo", 0)]; kH.emos = [(-9, "pillo", 0), (T2 + .6, "feliz", .2), (T4, "feliz", 0), (T9, "feliz", 0), (T10, "pillo", 0), (T12, "feliz", 0)]; kH.mira = [(-9, (0, .1), 0), (T2 + .5, (0, .4), .2), (T3, (.8, 0), 0), (T4, (0, .1), 0), (T9, (.7, 0), 0), (T10, (0, 0), 0), (T10 + .3, (.8, 0), .15), (T12, (.7, 0), 0), (T13, (0, .1), 0)]; kH.salta = [(T4 + .02, .8, .5), (T4 + .6, .5, .4), (T13 + .02, .9, .5), (T13 + .6, .6, .4)]
kA.poses = [(-9, "cruza", 0), (T4, "manos_arriba", .3), (T9, "explica", 0), (T12, "explica", 0), (T13, "triste", .3)]; kA.emos = [(-9, "serio", 0), (T4 + .1, "susto", .1), (T9, "serio", 0), (T12, "nervio", 0), (T13, "sueno", .2)]; kA.mira = [(-9, (-.6, 0), 0), (T3, (0, .05), 0), (T4, (-.8, .1), 0), (T9, (-.7, 0), 0), (T12, (-.5, -.2), 0)]; se = vac((1.35, -.6, 5.2), K); caja((2.7, .12, 1.2), (0, .07, 0), mat("#ffffff", .4), se, .08); plano(2.55, 1.08, (0, 0, 0), matimg("x_no", .4, .5), se)
def actK(t):
    kH.pon(t); kA.pon(t); ver(mk2, dentro(t, T2, T4)); ver(dq, t >= T12); i = dentro(t, T2 + .4, T3); u = back((t - T2 - .4) / .3); bom.location.z = 4.75 + .08 * math.sin(t * 5) if i else -60; bom.scale = (max(.01, u),) * 3; lb.data.energy = 160 * cl(u) if i else 0
    s = dentro(t, T3 + .3, T4); se.location.z = 4.95 if s else -60; se.scale = (1.9 - 1.1 * out((t - T3 - .3) / .16),) * 3; se.rotation_euler = (0, R(-6), 0)
DECORADOS["K"] = (K, actK, ("#c8b6ff", .34))

# ================= W. El taller: fabricarse el cacharro =================
Wz = vac((600, 0, 0)); cuarto(Wz, 13, 9, 11, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#2f5a5e", .8), zoc="#ffb52e"); caja((6.4, 1.8, .2), (0, .7, 1.76), matimg("mesa", .3), Wz, .06); [caja((.2, 1.6, 1.7), (x, .7, .85), mat("#23252f", .4), Wz, .04) for x in (-2.9, 2.9)]; caja((7.4, .12, 3.0), (0, 4.4, 5.0), mat("#8a5534", .6), Wz, .04)
for k in range(9): x = -3.2 + k * .8; caja((.12, .1, 1.0), (x, 4.24, 5.4), mat("#8f98ad", .3, .8), Wz, .03, (0, (k * 37) % 24 - 12, 0)); caja((.22, .16, .5), (x, 4.24, 4.8), mat(COLC[k % 7], .4), Wz, .06, (0, (k * 37) % 24 - 12, 0))
cac = vac((-.5, .5, 1.88), Wz); caja((1.7, 1.0, .12), (0, 0, .06), mat("#1f7a4d", .4), cac, .03); [caja((.3, .22, .12), (-.55 + (k % 4) * .36, -.2 + (k // 4) * .4, .17), mat("#15161c", .4), cac, .02) for k in range(8)]; le = [bola(.05, (-.7 + k * .2, -.42, .16), mat(["#ff4d4d", "#4dff88", "#ffd23f"][k % 3], .3, 0, 7), cac) for k in range(8)]; [caja((.05, .05, .9), (.9 + .12 * k, .1 * k, .3), mat(COLC[k], .5), cac, .02, (0, 62, 14 * k)) for k in range(5)]; con3 = consola(Wz); con3.scale = (.4,) * 3; con3.location = (1.75, .7, 1.86)
mw = monitor(Wz, (-2.35, 1.0, 1.86), ["x_ciudad", "x_dir", "x_carga"], 24, .95); wH = Pj("prog", Wz, (0, 2.2, 0), 0); wH.voz = "H"; sol = vac((0, -.3, -.2), wH.mano["d"]); cil(.07, .6, (0, 0, 0), mat("#ffb52e", .4), sol, (70, 0, 0)); cil(.025, .5, (0, -.45, -.18), mat("#e6e9f2", .2, .9), sol, (70, 0, 0)); chi = [(bola(.05, (0, 0, 0), mat("#ffe27a", .2, 0, 12), Wz), rn.uniform(-1, 1), rn.random(), rn.uniform(.5, 1.2)) for _ in range(34)]; lch = luz("POINT", (-.4, .2, 2.5), 0, "#9fd8ff", .1, Wz)
for sx in (-1, 1): caja((.66, .1, .5), (sx * .33, -.7, .8), mat("#15161c", .15), wH.cab, .1) if 0 else None
dg = vac((0, -.6, 0), Wz); caja((2.6, .18, 2.6), (0, 0, 0), mat("#2a4fd0", .35), dg, .1); plano(1.9, 1.18, (0, -.1, -.5), matimg("x_disq", .5, .25), dg); caja((1.3, .2, .8), (0, -.01, .86), mat("#d0d5e0", .25, .8), dg, .05); caja((.3, .22, .56), (.24, -.01, .86), mat("#2a4fd0", .4), dg, .03); D11 = pal(11, len(FR[11]["w"]) - 2) - .1
luz("AREA", (-4.6, -4.8, 7), 620, "#ffd9a0", 4, Wz, (0, 1.4, 2.4)); luz("AREA", (5.4, -3.6, 6), 380, "#8fd8ff", 3.4, Wz, (0, 1.4, 2.4)); luz("AREA", (0, 3.8, 8.2), 260, "#ffb060", 3, Wz, (0, 0, 2)); FAB = pal(5, 4) - .1; CAC = pal(5, len(FR[5]["w"]) - 2) - .1
wH.poses = [(-9, "explica", 0), (FAB, "golpe", .25), (CAC, "triunfo", .25), (T11, "teclea", 0), (D11, "triunfo", .2)]; wH.emos = [(-9, "nervio", 0), (FAB, "enfado", .2), (CAC, "feliz", .15), (T11, "pillo", 0), (D11, "feliz", .1)]; wH.mira = [(-9, (0, .1), 0), (T5 + .4, (-1, 0), .2), (T5 + .9, (1, 0), .2), (FAB, (-.2, -.7), .2), (CAC, (0, .1), .2), (T11, (-.5, -.3), 0), (D11, (0, .1), .15)]; wH.salta = [(CAC + .1, .5, .4), (D11 + .1, .5, .4)]
def actW(t):
    wH.pon(t); f = dentro(t, FAB, CAC); ver(sol, dentro(t, FAB, T6)); lch.data.energy = 260 * f * (math.sin(t * 47) > -.2); on = t > CAC; [setattr(o, "scale", (1.3 if math.sin(t * 9 + k) > 0 else .5,) * 3) if on else setattr(o, "scale", (.4,) * 3) for k, o in enumerate(le)]; ver(cac, t < T11); cac.location.x = -.5
    for o, vx, q, v in chi: u = (t * 1.9 + q) % 1; o.location = (-.4 + vx * u * 1.6, .1, 2.2 + 3.0 * v * u - 4.4 * u * u) if f else (0, 0, -60)
    elige(mw, "x_carga" if t >= D11 + .5 else "x_dir" if t >= T11 else "x_ciudad" if on else "x_dir"); u = back((t - D11) / .35)
    if t >= D11: dg.location = (.75, -1.6, 4.9 + .1 * math.sin(t * 3)); dg.scale = (max(.01, u),) * 3; dg.rotation_euler = (0, R(-8), R(360 * (1 - out((t - D11) / .8)) + 10 * math.sin(t * 2)))
    else: dg.location.z = -60
DECORADOS["W"] = (Wz, actW, ("#bfe6e0", .3))

# ================= X. La ciudad de píxeles =================
X = vac((800, 0, 0)); caja((50, 60, .3), (0, 14, -.15), mat("#3d4256", .8), X, 0); [caja((1.0, .3, .05), (0, -10 + k * 2.2, .03), mat("#ffe07a", .6), X, 0) if 0 else caja((.3, 1.0, .05), (0, -10 + k * 2.2, .03), mat("#ffe07a", .6), X, 0) for k in range(20)]; plano(70, 46, (0, 40, 16), mat("#3a2f8c", .9, 0, .7), X); solx = [caja((1.2, .3, 1.2), (x * 1.2, 38, 13 + z * 1.2), mat("#ffb03f" if z > 0 else "#ff6f7a", .3, 0, 2.4), X, 0) for x in range(-5, 6) for z in range(-5, 6) if x * x + z * z < 29]; edi = []
def voxel(x, y, w, h, c):
    v = vac((x, y, 0), X); d = .8; m1, m2 = mat(c, .55), mat("#ffe9a8", .3, 0, 1.6)
    for a in range(w):
        for z in range(h): caja((d * .97, d * .97, d * .97), ((a - (w - 1) / 2) * d, 0, d * (z + .5)), m1, v, .05, seg=1); (caja((d * .5, .06, d * .5), ((a - (w - 1) / 2) * d, -d / 2 - .01, d * (z + .5)), m2, v, .01, seg=1) if (a * 3 + z * 5 + w) % 3 else None)
    edi.append((v, abs(x) * .05 + y * .035)); return v
[voxel(s * (4.0 + .3 * (k % 2)), -3 + k * 3.4, 3 + k % 2, 5 + (k * 5 + (s > 0) * 3) % 6, COLC[(k * 2 + (s > 0)) % 7]) for k in range(7) for s in (-1, 1)]
def cochepix(c): v = vac((0, 0, 0), X); [caja((.38, .38, .38), ((x - 1) * .4, (y - 2) * .4, .3 + z * .4), mat("#1d2340" if z and y in (0, 3) else c, .4), v, .03, seg=1) for x in range(3) for y in range(5) for z in range(2) if z == 0 or 0 < y < 4]; [caja((.2, .3, .3), (x * .68, y * .5, .2), mat("#15151b", .6), v, .03) for x in (-1, 1) for y in (-1, 1)]; return v
cpx = [(cochepix(c), x, v, o) for c, x, v, o in (("#e23b45", 1.2, 6, 0), ("#ffd23f", -1.2, -5, 6), ("#3fa7ff", 1.3, 5.2, 11), ("#4dba7a", -1.3, -6, 15))]; xH = Pj("prog", X, (0, -3.4, 0), 0); fx = [Pj(k, X, (x, y, 0), g, .92) for k, x, y, g in (("fan1", -2.3, -2.6, 16), ("fan4", 2.3, -2.6, -16))]
ti = vac((0, 3.0, 6.4), X); caja((5.4, .4, 4.1), (0, .22, 0), mat("#15161c", .3), ti, .14); plano(5.1, 3.82, (0, 0, 0), matimg("x_titulo", .3, 1.0), ti); caj = vac((0, -4.6, 0), X); caja((2.9, .4, 2.9), (0, 0, 2.6), mat("#16171d", .25), caj, .1); plano(2.72, 2.72, (0, -.206, 2.6), matimg(P + "/portada0.jpg", .3, .12), caj); conf = [(caja((.2, .2, .2), (0, 0, 0), mat(rn.choice(COLC), .5), X, .02, seg=1), rn.uniform(-4.5, 4.5), rn.uniform(-6, 1), rn.random(), rn.uniform(1.6, 3.2)) for _ in range(90)]
luz("AREA", (-7, -13, 11), 2000, "#ffe0c0", 6, X, (0, 0, 2)); luz("AREA", (8, -9, 8), 1000, "#a9a0ff", 6, X, (0, 0, 2)); luz("AREA", (0, 8, 14), 900, "#ff9ad0", 8, X, (0, 4, 0)); LJ = pal(8, len(FR[8]["w"]) - 3) - .15; LT = T15 + .3
xH.poses = [(-9, "triunfo", 0), (T14, "explica", 0), (T14 + 1.6, "triunfo", .3), (T15, "triunfo", 0)]; xH.emos = [(-9, "feliz", 0)]; xH.salta = [(T8 + .4 + k * .75, .5, .42) for k in range(8)] + [(T14 + 1.7 + k * .7, .5, .42) for k in range(12)]; xH.sitio = [(-9, (0, -3.0, 0), 0), (T14, (0, -3.0, 0), 0), (T15, (0, 1.0, 0), 0)]
for i, q in enumerate(fx): q.poses = [(-9, "triunfo", 0)] + [(T14 + .5 + i * .2 + k * .8, n, .25) for k, n in enumerate(("manos_arriba", "triunfo", "manos_arriba", "triunfo", "manos_arriba", "triunfo"))]; q.emos = [(-9, "feliz", 0)]; q.salta = [(T14 + .3 + i * .2 + k * .7, .6, .44) for k in range(12)]
def actX(t):
    xH.pon(t); [q.pon(t) for q in fx]; a = t < T8 - .01; [setattr(q.raiz.location, "z", -60) for q in fx if t < T14]
    if a: xH.raiz.location.z = -60
    if t >= T15: xH.raiz.location.z = -60
    for v, d in edi: u = back((t - T6 - .1 - d) / .4) if a else 1; v.scale = (1, 1, max(.001, u))
    ti.location.z = 6.6 + .1 * math.sin(t * 3) if a and t > T6 + .35 else -60; ti.scale = (max(.01, back((t - T6 - .35) / .35)),) * 3
    for o, x, v, d in cpx: y = ((t * v + d) % 30) - 7; o.location = (x * 1.5, y + (3 if t >= T8 else 0), .05 * abs(math.sin(t * 12 + d))); o.rotation_euler = (0, 0, R(5 * math.sin(t * 6 + d)))
    if t >= T8: [setattr(o.location, "z", -60) for o, x, v, d in cpx if o.location.y < -1.5]
    ju = dentro(t, LJ, T9) or t >= LT; k = t - (LT if t >= LT else LJ)
    if ju: caj.location = (0 if t >= LT else 0, -5.2, (.1 if t >= LT else 1.9) + .1 * math.sin(k * 2.4)); caj.scale = (max(.001, back(k / .5)) * (1 if t >= LT else .8),) * 3; caj.rotation_euler = (0, 0, R(360 * (1 - out(k / .9)) + 9 * math.sin(k * 1.7)))
    else: caj.location.z = -60
    for o, x, y, q, v in conf:
        kk = k - q * .5
        if ju and kk > 0: o.location = (x + .5 * math.sin(t * 2 + q * 9), y, 9.5 - ((kk * v) % 9.5)); o.rotation_euler = (t * 5 * v, t * 3 + q * 6, q * 6)
        else: o.location.z = -60
DECORADOS["X"] = (X, actX, ("#8f7dff", .34))

# ================= O. De día y de noche, años =================
O = vac((1000, 0, 0)); cuarto(O, 13, 10, 11, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#4a6fa5", .8)); vd = plano(5.6, 3.4, (0, 4.86, 5.2), matimg("dia", .4, 1.0), O); vn = plano(5.6, 3.4, (0, 4.85, 5.2), matimg("noche", .4, 1.1), O); [caja((.16, .22, 3.6), (x, 4.78, 5.2), mat("#f4efe2", .45), O, .03) for x in (-2.8, 0, 2.8)]; [caja((5.9, .26, .18), (0, 4.76, z), mat("#f4efe2", .45), O, .03) for z in (3.5, 6.9)]
caja((4.4, 1.7, .18), (0, 1.0, 1.76), matimg("mesa", .3), O, .06); [caja((.18, 1.5, 1.7), (x, 1.0, .85), mat("#23252f", .4), O, .04) for x in (-2.0, 2.0)]; mo = monitor(O, (-1.55, 1.3, 1.86), ["p_codigo"], 150, .8); con5 = consola(O); con5.scale = (.3,) * 3; con5.location = (1.35, .9, 1.86); tec5 = teclado(O, (0, .7, 1.9)); lam = lampara(O, (1.95, 1.5, 1.86), e=90); oH = Pj("prog", O, (0, 2.4, -.02), 0); sO = silla(O, (0, 2.6, 0), 0, "#5b6ee1"); com = [Pj(k, O, (x, 2.9, 0), g, .97) for k, x, g in (("fan3", -3.4, 20), ("fan2", 3.4, -20))]; corb = caja((.2, .06, .8), (0, -.44, .7), mat("#2f86d6", .4), oH.tr, .03); vas = [vac((-2.0 + .35 * (k % 3) * .9 + .1, .5 + .35 * (k // 3), 1.86), O) for k in range(6)]; [cil(.13, .3, (0, 0, .15), mat("#e85d4a", .3), v) for v in vas]
so_ = luz("AREA", (-4.6, -5, 7.4), 700, "#ffe9cf", 4, O, (0, 1.6, 2.4)); re = luz("AREA", (5.4, -3.6, 6.2), 360, "#9fc0ff", 3.4, O, (0, 1.6, 2.4)); an = [plano(1.5, 1.5, (-4.6, 4.86, 5.8), matimg(f"x_a{k}", .6, .3), O) for k in range(6)]; caja((1.6, .06, 1.6), (-4.6, 4.92, 5.8), mat("#15161c", .4), O, .03); N1 = pal(7, 7) - .1; N2 = pal(7, 12) - .1 if len(FR[7]["w"]) > 12 else T7 + 3
oH.poses = [(-9, "sentado", 0)]; oH.emos = [(-9, "serio", 0), (N1, "feliz", .1), (N2 + .6, "sueno", .3)]; oH.mira = [(-9, (0, -.2), 0)]; [q.__setattr__("poses", [(-9, "movil", 0), (T7 + .6, "explica", .3)]) for q in com]
def actO(t):
    d = t < N1 or (t >= N2 and int((t - N2) * 4.2) % 2 == 0); oH.pon(t); [q.pon(t) for q in com]; [setattr(q.raiz.location, "z", 0 if d else -60) for q in com]; vd.location.y = 4.84 if d else 9; so_.data.energy = 720 if d else 150; re.data.energy = 360 if d else 420; re.data.color = lin("#9fc0ff" if d else "#5a6fff")[:3]; ver(corb, d); ver(con5, not d); n = 0 if t < N2 else min(5, 1 + int((t - N2) * 2.1)); [setattr(o.location, "y", 4.86 if k == n else 9) for k, o in enumerate(an)]; [ver(v, k < n + 1 and not d or k < n) for k, v in enumerate(vas)]
    [setattr(b[1], "rotation_euler", (R(-52 + 9 * math.sin(t * 25 + k * 2)), 0, 0)) for k, b in enumerate(oH.b.values())]
DECORADOS["O"] = (O, actO, ("#8fa6e0", .26))

FIN5 = CAC
PLANOS = [
 (0, TT[0] + 2.0, "G", cam((-.8, -9.6, 5.2), (-.2, -8.0, 4.9), (0, .7, 3.6), (0, .7, 3.7), 32, 33, 3)),
 (TT[0] + 2.0, T1, "G", cam((3.0, -7.6, 5.0), (1.8, -7.0, 4.8), (0, .7, 4.0), (0, .7, 4.1), 31, 32, 3)),
 (T1, T1 + (T2 - T1) * .5, "C", cam((-5.0, -11.0, 3.6), (-1.5, -11.4, 3.8), (-1.6, 1, 3.2), (0, 1, 3.4), 30, 30, 5)),
 (T1 + (T2 - T1) * .5, T2, "C", cam((3.0, -13.0, 9.0), (1.0, -14.4, 11.0), (0, 2, 2.6), (0, 3, 2.6), 30, 29, 6)),
 (T2, T3, "K", cam((-.6, -4.4, 3.2), (-1.0, -3.4, 3.2), (-1.2, .4, 3.0), (-1.2, .4, 3.15), 34, 36, 2.2)),
 (T3, T4, "K", cam((1.0, -5.8, 3.4), (1.25, -5.1, 3.5), (1.35, .4, 3.45), (1.35, .4, 3.5), 33, 34, 2.6)),
 (T4, T5, "K", cam((0, -7.6, 2.4), (0, -6.8, 2.7), (0, .4, 2.9), (0, .4, 2.9), 32, 33, 3)),
 (T5, FAB, "W", cam((-.8, -6.4, 3.4), (-.2, -5.4, 3.4), (0, 1.6, 2.9), (0, 1.6, 3.0), 32, 33, 3)),
 (FAB, CAC, "W", cam((-1.8, -3.6, 3.9), (-1.2, -2.9, 3.7), (-.3, 1.2, 2.5), (-.3, 1.2, 2.6), 34, 36, 2.2)),
 (CAC, T6, "W", cam((.9, -4.8, 2.9), (.2, -4.2, 3.0), (-.1, 1.6, 2.8), (-.1, 1.6, 2.9), 33, 35, 2.4)),
 (T6, T7, "X", cam((0, -11.5, 2.4), (0, -9.0, 5.0), (0, 4, 5.6), (0, 6, 4.8), 29, 30, 7)),
 (T7, N1, "O", cam((-.9, -7.0, 3.6), (-.3, -6.2, 3.5), (0, 2, 3.4), (0, 2, 3.5), 32, 33, 3.5)),
 (N1, N2, "O", cam((1.0, -4.8, 3.3), (.5, -4.0, 3.3), (0, 2, 2.9), (0, 2, 2.95), 33, 35, 2.4)),
 (N2, T8, "O", cam((-1.0, -6.6, 3.8), (-1.2, -7.2, 3.9), (-1.0, 2, 3.6), (-1.1, 2, 3.7), 31, 31, 4)),
 (T8, LJ, "X", cam((-1.0, -8.6, 2.5), (0, -7.8, 2.8), (0, -3, 2.9), (0, -3, 3.0), 33, 34, 3)),
 (LJ, T9, "X", cam((0, -12.6, 3.6), (0, -11.6, 3.8), (0, -4, 3.9), (0, -4, 4.0), 32, 33, 4)),
 (T9, T10, "K", cam((.9, -5.4, 3.1), (1.0, -4.8, 3.1), (.6, .4, 2.9), (.7, .4, 2.95), 33, 34, 2.6)),
 (T10, T11, "K", cam((-1.0, -3.8, 3.0), (-1.15, -3.0, 3.05), (-1.2, .3, 2.95), (-1.2, .3, 3.0), 36, 38, 1.8)),
 (T11, D11, "W", cam((1.4, -4.4, 3.6), (.6, -4.0, 3.5), (-1.0, 1.4, 2.9), (-1.0, 1.4, 2.95), 32, 33, 2.8)),
 (D11, T12, "W", cam((0, -9.0, 3.8), (0, -8.2, 4.0), (0, .4, 3.9), (.1, .4, 4.0), 32, 33, 4)),
 (T12, T13, "K", cam((.5, -5.6, 3.1), (.6, -5.0, 3.1), (.4, .4, 2.9), (.5, .4, 2.9), 33, 34, 2.6)),
 (T13, T14, "K", cam((-.6, -6.2, 2.3), (-.8, -5.4, 2.6), (-.7, .4, 3.1), (-.8, .4, 3.1), 32, 33, 2.8)),
 (T14, T15, "X", cam((-.8, -10.4, 2.4), (.2, -9.4, 3.0), (0, -3, 2.9), (0, -3, 3.0), 32, 33, 4)),
 (T15, FIN + 9, "X", cam((0, -14.6, 2.9), (0, -13.4, 3.2), (0, -4, 3.3), (0, -4, 3.3), 32, 33, 4, out)),
]
