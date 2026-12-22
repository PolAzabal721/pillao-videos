# Escenas del vídeo de los dos hermanos (Pol y Javi). Se ejecuta dentro de _v2/motor.py.
exec(open(os.path.join(P, "..", "_v2", "decorados.py"), encoding="utf8").read())
TIPO["pol"] = dict(ropa="#f2b632", ropa2="#d1952a", pant="#2b3350", pelo="#4a2f1e", piel="#f2c79b", zap="#ffffff", capucha=1, corte="revuelto")
TIPO["javi"] = dict(ropa="#2f86d6", ropa2="#2268ab", pant="#3a3f4e", pelo="#2b1c12", piel="#efbf92", zap="#e23b45", corte="lado")
POSE["mando"] = dict(bi=(40, -14, 50), bd=(40, -14, 50), pi=(88, 86), pd=(88, 86), tr=(6, 0, 0))
CORTE = lambda i: TT[i] - .06
def oculto(o, si):   # escalar a casi cero (para piezas que se mueven)
    o.scale = (1, 1, 1) if si else (.0001,) * 3
def globo(p, img, w, h, borde="#ffffff"):
    v = vac((0, 0, 0), p); caja((w + .16, .14, h + .16), (0, .08, 0), mat(borde, .4), v, .07); plano(w, h, (0, 0, 0), matimg(img, .4, .55), v); return v
def juego(p, k, s=1):
    v = vac((0, 0, 0), p); v.scale = (s,) * 3; caja((1.0, .2, 1.34), (0, 0, 0), mat("#16171d", .3), v, .05); plano(.92, 1.24, (0, -.104, 0), matimg(f"h_j{k}", .35, .15), v); return v

# ================= Z. Escenario: vacío al principio, lleno al final =================
Z = vac((0, 0, 0)); caja((30, 34, .3), (0, -6, -.15), mat("#2a2140", .5), Z, 0); caja((11, 5.2, .7), (0, 2.4, .35), matimg("suelo_claro", .3), Z, .06); caja((11.1, .2, .5), (0, -.2, .35), mat("#ffd23f", .3, .3), Z, .05)
for k in range(15): cil(.42, 11, (-6.3 + k * .9, 5.2 + .18 * (k % 2), 5.5), mat("#a81f3a" if k % 2 else "#c02a48", .8), Z, bev=0)
bz = vac((0, 4.5, 6.9), Z); bz.scale = (.74,) * 3; caja((8.4, .3, 2.1), (0, .14, 0), mat("#ffd23f", .35), bz, .12); plano(8.0, 1.8, (0, -.03, 0), matimg("h_banner", .4, .9), bz); bomb = [bola(.1, (-4.1 + k * .586, -.08, s * 1.0), mat("#fff0b0", .3, 0, 7), bz) for k in range(15) for s in (-1, 1)]
zP, zJ = Pj("pol", Z, (-1.15, 1.5, .7), 6), Pj("javi", Z, (1.15, 1.5, .7), -6); sillas = []
for f in range(4):
    for c in range(7):
        x, y = (c - 3) * 1.75, -3.6 - f * 2.0; v = vac((x, y, 0), Z); caja((1.2, .9, .2), (0, 0, .95), mat("#c43a52", .7), v, .08); caja((1.2, .2, 1.2), (0, -.5, 1.6), mat("#c43a52", .7), v, .09); caja((1.0, .7, .86), (0, 0, .43), mat("#241d38", .6), v, .05); sillas.append(v)
pub = [Pj(k, Z, (x, y, 0), 180, s) for k, x, y, s in (("fan1", -3.4, -3.5, .95), ("fan2", -1.75, -3.7, .92), ("fan3", 1.75, -3.6, .96), ("fan4", 3.4, -3.5, .93), ("fan2", -2.6, -6.4, .95), ("fan4", 0, -6.6, .92), ("fan1", 2.6, -6.4, .96))]
luz("AREA", (-5, -6, 9), 900, "#ffe2b8", 4, Z, (0, 1.5, 2.6)); luz("AREA", (6, -4, 7), 380, "#a88bff", 4, Z, (0, 1.5, 2.6)); focoz = luz("SPOT", (0, -5, 11), 1500, "#fff3d8", .5, Z, (0, 1.5, 2.6), 34); salaz = luz("AREA", (0, -9, 10), 60, "#8f9cff", 6, Z, (0, -6, 0))
logo = vac((0, -.9, 6), Z); caja((2.5, .5, 2.5), (0, 0, 0), mat("#ffd23f", .28, .1), logo, .34, seg=6); caja((2.62, .3, 2.62), (0, .06, 0), mat("#1d1600", .4), logo, .36, seg=6); plano(2.2, 2.2, (0, -.256, 0), matimg("h_euro", .4, 0, True), logo)
confz = [(caja((.16, .02, .24), (0, 0, 0), mat(rn.choice(["#ffd23f", "#ff5d8f", "#3fa7ff", "#4dd08a", "#a458ff"]), .5), Z, 0), rn.uniform(-5, 5), rn.uniform(-4, 2), rn.random(), rn.uniform(1.6, 3.2)) for _ in range(110)]
NAD = pal(0, 8) - .1; T17 = CORTE(17); LG = pal(17, 6) if len(FR[17]["w"]) > 6 else TT[17] + 1.2
zP.poses = [(-9, "triunfo", 0), (1.2, "explica", .3), (NAD - .3, "pie", .3), (T17, "triunfo", 0), (LG + 1.6, "explica", .3)]; zJ.poses = [(-9, "triunfo", 0), (1.0, "ofrece", .3), (NAD - .2, "pie", .3), (T17, "triunfo", 0), (LG + 1.2, "manos_arriba", .3), (LG + 2.2, "triunfo", .3)]
zP.emos = [(-9, "feliz", 0), (NAD + .2, "nervio", .2), (T17, "feliz", 0)]; zJ.emos = [(-9, "feliz", 0), (NAD + .5, "pena", .2), (T17, "feliz", 0)]; zP.mira = [(-9, (0, .1), 0), (NAD + .5, (1, 0), .2), (NAD + 1.0, (0, 0), .2), (T17, (0, .1), 0)]; zJ.mira = [(-9, (0, .1), 0), (NAD + .7, (-1, 0), .2), (T17, (0, .1), 0)]
zP.salta = [(.1, .5, .4), (.7, .4, .4)] + [(LG + .5 + k * .8, .5, .45) for k in range(6)]; zJ.salta = [(.3, .6, .4), (.9, .4, .4)] + [(LG + .3 + k * .7, .6, .45) for k in range(7)]
for i, q in enumerate(pub): q.poses = [(-9, "triunfo", 0)] + [(T17 + .5 + i * .11 + k * .8, n, .25) for k, n in enumerate(("manos_arriba", "triunfo", "explica", "triunfo", "manos_arriba", "triunfo"))]; q.emos = [(-9, "feliz", 0)]; q.salta = [(T17 + .2 + i * .13 + k * .68, .3, .42) for k in range(12)]
def actZ(t):
    fin = t >= T17 - .01; zP.pon(t); zJ.pon(t)
    for q in pub: q.pon(t)
    if not fin:
        for q in pub: q.raiz.location.z = -60
    k = t - LG; ver(bz, not (fin and k > -.25) and t >= NAD); salaz.data.energy = 900 if fin else 60; focoz.data.energy = 900 if fin else 1700; [setattr(b, "scale", (1.25 if (i + int(t * 6)) % 3 == 0 else .8,) * 3) for i, b in enumerate(bomb)]
    if fin and k > -.25: u = out((k + .25) / .3); logo.location.z = 10.5 - 3.4 * u + .1 * math.sin(max(0, k) * 2.2); logo.scale = (1.0,) * 3; logo.rotation_euler = (0, R(-7), R(360 * (1 - out(k / 1.0)) + 12 * math.sin(k * 1.6)))
    else: logo.location.z = -60
    for o, x, y, q, v in confz:
        kk = k - q * .5
        if fin and kk > 0: o.location = (x + .5 * math.sin(t * 2 + q * 9), y, 10 - ((kk * v) % 9.6)); o.rotation_euler = (t * 5 * v, t * 3 + q * 6, q * 6)
        else: o.location.z = -60
DECORADOS["Z"] = (Z, actZ, ("#3a2f6a", .32))

# ================= A. El cuarto donde hacen la web =================
A = vac((200, 0, 0)); cuarto(A, 14, 10, 11, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#345a86", .8), zoc="#efe6d2"); ventana(A, 4.6, 4.9, 4.6, 2.6, 3.0, "noche", 1.1)
nea = vac((-2.2, 4.8, 6.3), A); caja((4.0, .2, 1.3), (0, .08, 0), mat("#ffd23f", .3, 0, 1.2), nea, .1); plano(3.8, 1.1, (0, -.04, 0), matimg("h_neon", .3, 1.5), nea)
caja((4.4, 1.7, .18), (-2.2, 1.2, 1.76), matimg("mesa", .3), A, .06); [caja((.18, 1.5, 1.7), (x, 1.2, .85), mat("#23252f", .4), A, .04) for x in (-4.2, -.2)]
port = vac((-2.2, .95, 1.87), A); port.scale = (.82,) * 3; caja((1.5, 1.0, .07), (0, .3, 0), mat("#c9ced9", .3, .5), port, .03); tapa = vac((0, -.2, 0), port, (-14, 0, 0)); caja((1.5, .06, .74), (0, 0, .38), mat("#c9ced9", .3, .5), tapa, .03); cil(.1, .02, (0, -.04, .42), mat("#ffd23f", .3, 0, 2), tapa, (90, 0, 0)); luzp = luz("AREA", (-2.2, 1.35, 2.4), 7, "#bfe3ff", .8, A, (-2.2, 2.6, 3.0))
monitor(A, (-3.75, 1.5, 1.85), ["p_codigo"], 150, .72, False); taza = vac((-.75, 1.0, 1.86), A); cil(.16, .3, (0, 0, .15), mat("#e85d4a", .3), taza); lampara(A, (-.45, 1.65, 1.86), e=60); silA = silla(A, (-2.2, 2.75, 0), 0, "#5b6ee1")
caja((2.6, .6, .1), (1.4, 4.65, 5.4), mat("#8a5534", .5), A, .03); [setattr(juego(A, k, .66), "location", (.45 + k * .5, 4.55, 5.9)) for k in range(5)]; planta(A, (6.0, 3.9, 0), 1.2); planta(A, (-6.1, 3.8, 0), 1.3)
cil(2.4, .05, (2.7, .8, .03), mat("#e2574c", .95), A, v=64); cil(1.9, .06, (2.7, .8, .035), mat("#ffe6c4", .95), A, v=64)
aro = vac((5.0, 1.3, 0), A); cil(.06, 3.6, (0, 0, 1.8), mat("#20222c", .3), aro, bev=0); [bola(.085, (math.cos(k * .2618) * .8, 0, 4.2 + math.sin(k * .2618) * .8), mat("#fff4df", .3, 0, 9), aro) for k in range(24)]; [caja((.1, .9, .08), (0, .3, .1), mat("#20222c", .3), vac((0, 0, 0), aro, (0, 0, k * 120)), .02) for k in range(3)]
rack = vac((-.35, 2.9, 0), A); caja((1.5, 1.3, 4.4), (.75, 0, 2.2), mat("#20253c", .35, .3), rack, .08); [caja((1.26, .05, .34), (.75, -.66, .6 + k * .46), mat("#0c1020", .3), rack, .03) for k in range(8)]; led = [caja((.09, .05, .09), (.3 + c * .2, -.7, .6 + k * .46), mat(["#4dff9d", "#35e0ff", "#ffb52e"][(k + c) % 3], .3, 0, 7), rack, .01, seg=1) for k in range(8) for c in range(4)]
erro = [globo(A, n, 1.5, 1.05, b) for n, b in (("h_error", "#ffffff"), ("h_caida", "#ffffff"), ("h_error", "#ffd23f"), ("h_caida", "#e23b45"), ("h_error", "#ffffff"))]; EP = [(-3.9, 2.0, 4.6), (-.6, 2.2, 4.9), (-4.0, 1.9, 3.15), (-.45, 2.0, 3.35), (-2.2, 2.6, 5.6)]
torre = [caja((.95, 1.2, .08), (-3.5 + .05 * rn.uniform(-1, 1), .85, 1.9 + k * .085), mat(["#ffffff", "#fff0b8", "#dfe9ff"][k % 3], .7), A, .01, (0, 0, rn.uniform(-9, 9))) for k in range(19)] ; torre2 = [caja((.95, 1.2, .08), (-.9, .85, 1.9 + k * .085), mat(["#ffffff", "#ffd9d0", "#dfe9ff"][k % 3], .7), A, .01, (0, 0, rn.uniform(-9, 9))) for k in range(14)]
luz("AREA", (-5, -5, 7.4), 560, "#ffe3bd", 4, A, (-1, 2, 2.4)); luz("AREA", (6, -4, 6.6), 420, "#a9c0ff", 3.4, A, (1.5, 1.5, 2.4)); luz("AREA", (0, 4.4, 8.2), 220, "#ff9ad0", 3, A, (0, 0, 2)); luz("AREA", (4.6, -.2, 4.4), 130, "#fff4df", 1.4, A, (2.7, 1.2, 2.9))
aP, aJ = Pj("pol", A, (-2.2, 2.55, -.02), 0), Pj("javi", A, (2.7, 1.0, .05), 0); aP.voz = "P"; aJ.voz = "J"; mov = vac((0, -.24, -.12), aJ.mano["d"]); caja((.42, .08, .8), (0, 0, 0), mat("#15161c", .2), mov, .06); plano(.36, .72, (0, .05, 0), matimg("h_movil", .3, 1.2), mov, (90, 0, 180))
T1, T2, T5, T7, T8, T9, T10 = (CORTE(i) for i in (1, 2, 5, 7, 8, 9, 10)); W7 = FR[7]["w"]; FAL = pal(7, 6) - .1; CAI = TT[7] + FR[7]["w"][-3][1] - .1; YO = pal(9, 7) - .15; HER = pal(1, 5) - .1
aP.sitio = [(-9, (-2.2, 2.55, -.02), 0), (CAI, (-1.15, 2.1, 0), 0), (T8, (-2.2, 2.55, -.02), 0)]; aP.giros = [(-9, 0, 0), (CAI, -38, 0), (T8, 0, 0)]
aP.poses = [(-9, "sentado", 0), (T1 + .15, "sent_explica", .25), (pal(1, 3), "sent_ofrece", .25), (T5, "sentado", 0), (T7, "sentado", 0), (FAL, "sent_explica", .15), (CAI, "golpe_arriba", 0), (T8, "sentado", 0), (T10, "sentado", 0)]
aP.emos = [(-9, "feliz", 0), (T5, "pillo", 0), (T7, "feliz", 0), (FAL, "nervio", .15), (CAI, "susto", 0), (T8, "sueno", 0), (T10 + .7, "serio", .3)]; aP.mira = [(-9, (0, .1), 0), (HER - .2, (1, 0), .25), (T5, (0, -.4), 0), (T5 + 1.2, (0, .1), .2), (T7, (0, -.2), 0), (FAL, (-1, .5), .12), (FAL + .4, (1, .5), .12), (FAL + .8, (-1, .2), .12), (CAI, (0, 0), 0), (T8, (0, -.3), 0), (YO + .7, (0, .1), .3), (T10, (-.8, 0), 0), (T10 + .5, (.8, 0), .25), (T10 + 1.0, (0, .05), .25)]; aP.tiembla = [(FAL, CAI, .8), (CAI, T8, 1.6)]
aJ.poses = [(-9, "pie", 0), (HER, "triunfo", .2), (HER + .45, "explica", .2), (HER + .9, "triunfo", .2), (T2, "ofrece", 0), (T2 + .1, "triunfo", .25), (T8, "movil", 0), (pal(8, 4), "senala", .25)]; aJ.emos = [(-9, "feliz", 0), (T8, "pillo", 0), (pal(8, 4), "feliz", .2)]; aJ.mira = [(-9, (0, .1), 0), (T8, (0, .1), 0)]; aJ.salta = [(HER + .1, .4, .36), (HER + .6, .4, .36), (HER + 1.1, .4, .36), (T2 + .15, .45, .4)]
def actA(t):
    aP.pon(t); aJ.pon(t); hab = dentro(t, T8, T9); ver(mov, hab); ver(aro, not dentro(t, T1, HER)); caj_ = dentro(t, CAI, T8); ver(silA, not caj_)
    if caj_: aJ.raiz.location.z = -60
    a = 30 - 5 * math.sin((t - CAI) * 7) if caj_ else 0; rack.location = (1.55, 2.5, 0) if caj_ else (0.4, 3.6, 0); rack.rotation_euler = (0, R(-a), 0); [setattr(o.scale, "x", 1 if math.sin(t * 6 + k * 2.1) > -.3 else .05) for k, o in enumerate(led)]
    for k, (v, p) in enumerate(zip(erro, EP)):
        u = back((t - FAL - k * .16) / .22)
        if dentro(t, FAL + k * .16, CAI): v.location = (p[0], p[1], p[2] + .06 * math.sin(t * 9 + k)); v.scale = (u,) * 3; v.rotation_euler = (0, R(6 * math.sin(k * 2.6)), 0)
        else: v.location.z = -60
    lio = dentro(t, YO - .3, T10 + 9) and t >= T9
    for k, o in enumerate(torre + torre2): kk = k if k < 19 else k - 19; q = t - YO - kk * .035; ver(o, lio and q > 0); o.location.z = o["y0"] + max(0, 1.2 * (1 - q / .12)) if lio and q > 0 else -60
    if dentro(t, T5, T5 + 9) or dentro(t, T7, FAL) or dentro(t, T9, T10): [setattr(b[1], "rotation_euler", (R(-52 + 9 * math.sin(t * 25 + k * 2)), 0, 0)) for k, b in enumerate(aP.b.values())]
DECORADOS["A"] = (A, actA, ("#4a5aa0", .34))

# ================= K. De pequeños, en el salón =================
Kz = vac((400, 0, 0)); cuarto(Kz, 13, 9, 11, matimg("suelo_osc", .4, 0, False, (2, 2)), matimg("papel", .75, 0, False, (3, 2)), zoc="#d9d3c4"); cil(3.6, .05, (0, .2, .03), mat("#2f8f86", .95), Kz, v=64); cil(3.0, .06, (0, .2, .035), mat("#f0b04a", .95), Kz, v=64)
caja((6.6, 1.9, 1.0), (0, 2.8, .6), mat("#e2574c", .8), Kz, .22); caja((6.6, .7, 2.0), (0, 3.7, 1.6), mat("#e2574c", .8), Kz, .25); [caja((.8, 2.0, 1.6), (x, 2.8, .9), mat("#cf4a40", .8), Kz, .25) for x in (-3.4, 3.4)]; [caja((1.2, .4, 1.1), (x, 2.7, 1.6), mat(c, .8), Kz, .2, (-14, z, 0)) for x, c, z in ((-2.3, "#ffd23f", 8), (2.3, "#3fa7ff", -8))]
ventana(Kz, -3.6, 4.4, 5.0, 2.4, 2.8, "noche", 1.1); caja((3.4, .6, .1), (2.4, 4.15, 5.2), mat("#8a5534", .5), Kz, .03); libros(Kz, (1.0, 4.1, 5.25), 9); lampara(Kz, (4.9, 2.9, 1.2), e=110); cil(.5, 1.2, (4.9, 2.9, .6), mat("#8a5534", .5), Kz)
for x, y, c in ((-3.0, -.6, "#ffd23f"), (2.9, -.7, "#ff5d8f"), (3.4, .1, "#4dd08a")): caja((.7, .5, .12), (x, y, .1), mat(c, .5), Kz, .03, (0, 0, x * 20))
luz("AREA", (-4.4, -4.6, 6.8), 420, "#ffcf9a", 4.01, Kz, (0, .6, 1.6)); tele = luz("AREA", (0, -3.4, 1.6), 170, "#7fd0ff", 2.4, Kz, (0, .8, 1.8)); luz("AREA", (4.8, 2.2, 5.6), 200, "#ffb27a", 2, Kz, (0, .8, 1.8))
kP, kJ = Pj("pol", Kz, (-1.0, .7, -.62), 5, .64), Pj("javi", Kz, (1.0, .7, -.62), -5, .58)
for q, c in ((kP, "#f4f4f8"), (kJ, "#b9a4ff")):
    m = vac((0, -.3, .1), q.tr); q.mando = v = vac((0, -1.0, .56), q.tr); caja((.9, .2, .4), (0, 0, 0), mat(c, .3), v, .12); [caja((.26, .24, .44), (x, 0, -.14), mat(c, .3), v, .1, (0, x * 30, 0)) for x in (-.38, .38)]; [bola(.05, (.26 + math.cos(a) * .09, -.12, .06 + math.sin(a) * .09), mat(k, .3, 0, 2), v) for a, k in ((0, "#ff5d5d"), (1.57, "#4dd08a"), (3.14, "#3fa7ff"), (4.71, "#ffd23f"))]
T3 = CORTE(3); GA = T3 + 1.7
for q in (kP, kJ): q.poses = [(-9, "mando", 0)]
kP.emos = [(-9, "apretada" if 0 else "enfado", 0), (GA, "feliz", .15)]; kJ.emos = [(-9, "nervio", 0), (GA, "susto", .15), (GA + .7, "pena", .2)]; kP.poses += [(GA, "triunfo", .2)]; kJ.poses += [(GA + .2, "sent_explica", .2)]; kP.mira = [(-9, (.2, -.2), 0), (GA, (0, .2), .1), (GA + .7, (1, 0), .2)]; kJ.mira = [(-9, (-.2, -.2), 0), (GA + .2, (-1, .1), .2)]; kP.sitio = [(-9, (-1.0, .7, -.62), 0), (GA, (-1.0, .2, 0), .15)]; kP.salta = [(GA + .1 + k * .5, .5, .4) for k in range(5)]; kP.tiembla = kJ.tiembla = [(T3, GA, .9)]
def actK(t):
    kP.pon(t); kJ.pon(t); tele.data.energy = 160 + 60 * math.sin(t * 11) * math.sin(t * 5.3)
    for q in (kP, kJ):
        if t < GA or q is kJ: q.tr.rotation_euler.y = R(7 * math.sin(t * 6 + q.sem))
    oculto(kP.mando, t < GA)
DECORADOS["K"] = (Kz, actK, ("#38407c", .3))

# ================= T. El precio que duele =================
Tz = vac((600, 0, 0)); cuarto(Tz, 13, 9, 11, matimg("suelo_claro", .3, 0, False, (2, 2)), mat("#5b3f8c", .7), zoc="#ffd23f")
for f in range(3):
    caja((11, .9, .14), (0, 3.9, 1.5 + f * 2.0), mat("#fff3da", .4), Tz, .04); caja((11, .06, .16), (0, 3.44, 1.5 + f * 2.0), mat("#ffd23f", .3, 0, 1.5), Tz, .02); [setattr(juego(Tz, (k * 2 + f) % 6, 1.0), "location", (-4.8 + k * 1.2, 3.8, 2.28 + f * 2.0)) for k in range(9)]
ped = vac((1.2, .9, 0), Tz); cil(.85, 1.7, (0, 0, .85), mat("#fff3da", .35), ped, v=48); cil(.95, .14, (0, 0, 1.72), mat("#ffd23f", .3, .4), ped, v=48); jt = juego(Tz, 2, 1.25); et = globo(Tz, "h_79", 2.6, 1.66, "#ffffff"); tP = Pj("pol", Tz, (-1.35, .5, 0), 24); T4 = CORTE(4); OJ = pal(4, 9) - .1
luz("AREA", (-5, -5, 7.4), 640, "#ffe6c6", 4, Tz, (0, 1, 2.4)); luz("AREA", (5.5, -3.4, 6), 380, "#9fb6ff", 3, Tz, (0, 1, 2.4)); luz("SPOT", (1.5, -2.4, 7.8), 600, "#fff1d0", .4, Tz, (1.5, .9, 2.4), 40); rojoT = luz("AREA", (1.4, -2.0, 5.4), 0, "#ff3040", 2, Tz, (-1.2, .5, 2.8))
QU = pal(4, 5) - .1; tP.sitio = [(-9, (-1.9, .1, 0), 0), (QU, (-1.2, .5, 0), .8)]; tP.giros = [(-9, 60, 0), (QU, 28, .8), (OJ + .1, 6, .3)]; tP.anda = [(QU, QU + .9, 3)]; tP.poses = [(-9, "manos_arriba", 0), (QU + .5, "ofrece", .3), (OJ, "manos_arriba", .12), (OJ + 1.3, "triste", .4)]; tP.emos = [(-9, "feliz", 0), (OJ, "susto", .1), (OJ + 1.3, "pena", .3)]; tP.mira = [(-9, (.6, .1), 0), (OJ + .5, (0, .05), .2)]; tP.salta = [(OJ + .02, .5, .36)]
def actT(t):
    tP.pon(t); jt.location = (1.2, .8, 2.75 + .1 * math.sin(t * 3)); jt.rotation_euler = (0, 0, R(-14 + 18 * math.sin(t * 1.4))); k = t - OJ
    if k > -.16: u = min(1, (k + .16) / .16); et.location = (.35, -.35, 8 - 3.55 * u * u + .35 * abs(math.sin(k * 14)) * math.exp(-5 * max(0, k))); et.rotation_euler = (0, R(-7), 0); et.scale = (1.1,) * 3
    else: et.location.z = -60
    rojoT.data.energy = 150 * (k > 0) * (.6 + .4 * math.sin(t * 16))
DECORADOS["T"] = (Tz, actT, ("#c8b6ff", .3))

# ================= W. La web por dentro: la pantalla y las cuarenta tiendas =================
Wz = vac((800, 0, 0)); caja((60, 60, .3), (0, 10, -.15), mat("#7fd3ff", .5), Wz, 0); plano(70, 40, (0, 36, 14), matimg("dia", .6, .9), Wz); tien = []
for f in range(5):
    for c in range(8):
        x, y = (c - 3.5) * 2.5, 1.5 + f * 2.8; v = vac((x, y, 0), Wz); co = ["#e85d4a", "#3fa7ff", "#a458ff", "#ff8a3c", "#ff5d8f", "#23b5a6"][(c * 3 + f * 2) % 6]; caja((1.8, 1.5, 1.7), (0, 0, .85), mat(co, .6), v, .1); caja((1.3, .06, .8), (0, -.76, .62), mat("#ffeeb8", .3, 0, 1.0), v, .03); [caja((.31, .55, .1), (-.78 + k * .31, -.92, 1.45), mat("#ffffff" if k % 2 else co, .6), v, .03, (-22, 0, 0)) for k in range(6)]
        e = globo(v, f"h_p{(c + f * 3) % 8}", 1.35, .77); e.location = (0, -.4, 2.35); tien.append((v, e, c, f))
GAN = next(q for q in tien if q[2] == 4 and q[3] == 0); ve = globo(GAN[0], "h_menos", 1.9, 1.2, "#ffd23f")
wP = Pj("pol", Wz, (-1.6, -2.2, 0), 170, .9); wJ = Pj("javi", Wz, (1.4, -2.2, 0), 190, .9); pan = vac((0, -8, 0), Wz); caja((6.6, .4, 4.9), (0, .24, 4.6), mat("#15161c", .3), pan, .2); plano(6.2, 4.44, (0, 0, 4.6), matimg("h_web", .3, .85), pan); caja((.7, .4, 2.4), (0, .3, 1.2), mat("#23252f", .3), pan, .08); dedo = vac((1.6, -8.3, 3), Wz); plano(1.1, 1.1, (0, 0, 0), matimg("h_cursor", .4, .6, True), dedo)
tres = [globo(Wz, n, 1.9, 2.55, "#ffffff") for n in ("h_nuevo", "h_digital", "h_segunda")]; T5b = pal(5, 5) - .1; BA = TT[5] + FR[5]["w"][-2][1] - .25; T6 = CORTE(6); NU = pal(6, 6) - .08; W6 = [pal(6, 6), pal(6, 7), pal(6, 10)]
luz("AREA", (-10, -12, 16), 3300, "#fff0d2", 8, Wz, (0, 3, 0)); luz("AREA", (12, -6, 10), 1700, "#a9d0ff", 7, Wz, (0, 3, 1))
wP.poses = [(-9, "pie", 0), (T6 + .3, "explica", .3), (T6 + 1.2, "manos_arriba", .3)]; wJ.poses = [(-9, "ofrece", 0), (T6 + .7, "triunfo", .3)]; wP.sitio = [(-9, (-1.6, -2.2, 0), 0), (NU, (-1.55, -3.6, 0), 0)]; wJ.sitio = [(-9, (1.4, -2.2, 0), 0), (NU, (1.55, -3.6, 0), 0)]; wP.giros = [(-9, 170, 0), (NU, 14, 0)]; wJ.giros = [(-9, 190, 0), (NU, -14, 0)]; wP.emos = wJ.emos = [(-9, "feliz", 0)]; wJ.salta = [(NU + .4 + k * .7, .4, .4) for k in range(5)]
LU = pal(5, 9) - .2 if len(FR[5]["w"]) > 9 else BA
def actW(t):
    en = t < T6 - .01; ver(pan, dentro(t, T5b, LU)); ver(dedo, dentro(t, T5b, LU)); u = su((t - T5b - .2) / .9); dedo.location.x = 2.2 - 1.0 * u; dedo.location.z = (1.4 + 1.95 * (1 - u) + (-.25 * math.sin(cl((t - T5b - 1.1) / .2) * math.pi))) if dentro(t, T5b, LU) else -60
    [q.pon(t) for q in (wP, wJ)]; [setattr(q.raiz.location, "z", -60) for q in (wP, wJ) if en]
    for v, e, c, f in tien:
        d = (abs(c - 3.5) + f) * .09; k = back((t - (LU - .1 if en else T6 - .5) - d) / .3); v.scale = (max(.001, k),) * 3; v.location.z = 0 if not dentro(t, NU, NU + 9) or f > 0 else 0; g = (v is GAN[0]) and t > BA; e.scale = (.0001,) * 3 if v is GAN[0] and (t > BA) else (1, 1, 1); e.location.z = 2.35 + .06 * math.sin(t * 4 + c + f)
    g = back((t - BA) / .3); ve.scale = (max(.0001, g),) * 3; ve.location = (0, -.6, 2.7 + .1 * math.sin(t * 5))
    for k, (v, w) in enumerate(zip(tres, W6)): u = back((t - w + .1) / .28); on = t >= w - .1 and not en; v.location = ((k - 1) * 1.78, -5.2, 4.75 + .12 * math.sin(t * 3 + k)) if on else (0, 0, -60); v.scale = (max(.001, u * .8),) * 3; v.rotation_euler = (0, 0, R((k - 1) * -8))
DECORADOS["W"] = (Wz, actW, ("#cfeaff", .55))

# ================= M. Javi y las redes: la plaza =================
Mz = vac((1000, 0, 0)); caja((44, 22, .3), (0, 2, -.15), mat("#d9c7b0", .7), Mz, 0); [caja((.05, 22, .32), (x * 2.4, 2, -.148), mat("#bda98f", .8), Mz, 0) for x in range(-8, 9)]; plano(34, 40, (0, 17, 13), matimg("dia", .6, 1.0), Mz)
for x, c, h in ((-6.4, "#e85d4a", 8), (6.4, "#3f8f8a", 9), (-10.8, "#ffd23f", 7), (10.8, "#a458b8", 8)): caja((4, 3, h), (x, 7.5, h / 2), mat(c, .7), Mz, .1); [caja((.8, .1, 1.1), (x + a, 5.96, 2.4 + b * 1.9), mat("#fff1c8", .3, 0, .8), Mz, .04) for a in (-1.1, 0, 1.1) for b in range(3)]
peana = vac((0, 1.4, 0), Mz); cil(2.0, .5, (0, 0, .25), mat("#ffd23f", .35), peana, v=64); cil(1.6, .4, (0, 0, .65), mat("#ffffff", .4), peana, v=64); planta(Mz, (-5.6, 3.4, 0), 1.4); planta(Mz, (5.6, 3.4, 0), 1.4)
movG = vac((0, 5.2, 0), Mz); caja((3.9, .5, 6.9), (0, .3, 4.3), mat("#15161c", .25), movG, .3); plano(3.6, 6.45, (0, .03, 4.3), matimg("h_movil", .3, .9), movG)
mJ = Pj("javi", Mz, (0, 1.2, .85), 0, 1.08); mJ.voz = "J"; mP = Pj("pol", Mz, (3.9, -30, 0), 0); meg = vac((0, -.3, -.2), mJ.mano["d"]); cil(.42, .9, (0, -.45, 0), mat("#ffffff", .3), meg, (90, 0, 0), r2=.14); cil(.44, .1, (0, -.9, 0), mat("#e23b45", .3), meg, (90, 0, 0)); gente = [Pj(k, Mz, (x, y, 0), g, s) for k, x, y, g, s in (("fan1", -3.0, -.6, 28, .92), ("fan4", 3.0, -.6, -28, .9), ("fan3", -4.4, 1.0, 40, .95), ("fan2", 4.4, 1.0, -40, .93))]; mg = []
for i, q in enumerate(gente): j = juego(q.mano["d"], i + 1, .8); j.location = (0, -.3, -.3); mg.append(j)
def corazon(p): v = vac((0, 0, 0), p); m = mat("#ff3d6e", .3); [bola(.38, (x, 0, .24), m, v, (1, .5, 1)) for x in (-.27, .27)]; caja((.72, .3, .72), (0, 0, .0), m, v, .06, (0, 45, 0)); return v
def pulgar(p): v = vac((0, 0, 0), p); m = mat("#3fa7ff", .3); caja((.8, .3, .66), (0, 0, 0), m, v, .1); caja((.28, .3, .72), (-.16, 0, .52), m, v, .1, (0, 14, 0)); caja((.26, .34, .76), (.6, 0, -.02), mat("#ffffff", .3), v, .06); return v
def bocad(p): v = vac((0, 0, 0), p); caja((1.1, .28, .76), (0, 0, 0), mat("#ffffff", .3), v, .16); caja((.3, .26, .3), (-.24, 0, -.42), mat("#ffffff", .3), v, .05, (0, 45, 0)); [bola(.08, (x, -.16, 0), mat("#23252f", .3), v) for x in (-.26, 0, .26)]; return v
ico = [((corazon, pulgar, bocad)[k % 3](Mz), rn.uniform(-3.9, 3.9), rn.uniform(-.8, 2.8), rn.random(), rn.uniform(1.5, 2.6), rn.uniform(.6, 1.0)) for k in range(26)]; T13, T15, T16 = CORTE(13), CORTE(15), CORTE(16); PED = pal(13, 4) if len(FR[13]["w"]) > 4 else T13
grandes = [f(Mz) for f in (pulgar, bocad, corazon)]; W15 = [pal(15, 2) - .1, pal(15, 4) - .1, pal(15, 5) - .1]
luz("AREA", (-7, -9, 12), 1900, "#fff0d2", 5, Mz, (0, 1, 2)); luz("AREA", (8, -6, 8), 800, "#9fc6ff", 5, Mz, (0, 1, 2))
mJ.poses = [(-9, "movil", 0), (T13, "explica", 0), (T15, "movil", 0), (W15[0], "triunfo", .2), (W15[1], "explica", .2), (W15[2], "triunfo", .2)]; mJ.emos = [(-9, "feliz", 0)]; mJ.salta = [(T9 + .3 + k * .7, .35, .4) for k in range(3)] + [(w, .6, .4) for w in W15] + [(W15[2] + .7 + k * .6, .5, .4) for k in range(4)]
for i, q in enumerate(gente): q.poses = [(-9, "movil" if i % 2 else "ofrece", 0), (T13, "ofrece", 0), (T13 + .8 + i * .2, "triunfo", .3), (T15, "triunfo", 0)] + [(T15 + .4 + i * .15 + k * .8, n, .25) for k, n in enumerate(("manos_arriba", "triunfo", "manos_arriba", "triunfo"))]; q.emos = [(-9, "feliz", 0)]; q.salta = [(T13 + .5 + i * .2 + k * .9, .4, .42) for k in range(5)] + [(T15 + .3 + i * .15 + k * .7, .5, .44) for k in range(8)]
def actM(t):
    a13 = dentro(t, T13, T15 - .3); mJ.pon(t); [q.pon(t) for q in gente]; ver(meg, not a13); [ver(j, a13) for j in mg]
    if a13:
        mJ.raiz.location.z = -60
        for q, x, y in zip(gente, (-1.15, 1.15, -3.2, 3.2), (-.2, -.2, 1.4, 1.4)): q.raiz.location.x = x; q.raiz.location.y = y; q.raiz.rotation_euler.z = R(-x * 4)
    b = T9 if t < T10 else T15
    for o, x, y, q, v, s in ico:
        k = (t - b - q * 1.3) * v
        if k > 0 and not a13: z = (k * 1.5) % 9; o.location = (x + .4 * math.sin(t * 2 + q * 9), y + (2.2 if abs(x) < 1.6 else 0), z + .4); o.scale = (s * min(1, z * 1.4) + .001,) * 3; o.rotation_euler = (0, R(14 * math.sin(t * 3 + q * 7)), R(20 * math.sin(t * 2 + q * 5)))
        else: o.location.z = -60
    for k, (o, w) in enumerate(zip(grandes, W15)): u = back((t - w) / .28); on = t >= w and t < T16; o.location = ((-1.75, 1.8, 0)[k], -.9, (4.9, 5.3, 6.6)[k] + .12 * math.sin(t * 4 + k)) if on else (0, 0, -60); o.scale = (max(.001, 1.5 * u),) * 3; o.rotation_euler = (0, R((-8, 8, 0)[k]), R(12 * math.sin(t * 3 + k)))
DECORADOS["M"] = (Mz, actM, ("#cfe6ff", .5))

# ================= Q. La azotea, de noche =================
Qz = vac((1200, 0, 0)); plano(46, 58, (0, 24, 10), matimg("noche", .6, 1.0), Qz); caja((16, 5, 1.0), (0, 1.6, .0), mat("#a8583c", .8), Qz, .06); caja((16, .7, .24), (0, -.7, .6), mat("#d9c7b0", .6), Qz, .06)
for x in (-6, 5.4): caja((1.6, 1.6, 2.8), (x, 3.4, 1.9), mat("#7a4030", .8), Qz, .06); caja((1.9, 1.9, .24), (x, 3.4, 3.35), mat("#d9c7b0", .6), Qz, .05)
bomQ = [bola(.11, (-7 + k * .82, 2.9 - .0 * k, 6.0 - .9 * math.sin((k % 6) / 6 * math.pi)), mat("#ffd98a", .3, 0, 8), Qz) for k in range(18)]; planta(Qz, (-3.6, 2.6, .5), 1.0); planta(Qz, (3.5, 2.8, .5), 1.1); ciu = [caja((rn.uniform(1.6, 2.6), 2, h), (-14 + k * 2.4, 13 + rn.uniform(0, 4), h / 2 - 7), mat("#1b2050", .6), Qz, .05) for k, h in enumerate([rn.uniform(5, 10) for _ in range(13)])]
qP, qJ = Pj("pol", Qz, (-1.05, .35, -.28), 8), Pj("javi", Qz, (1.05, .35, -.28), -8, .98); qP.voz = "P"; T11, T12, T14 = CORTE(11), CORTE(12), CORTE(14)
hu = vac((0, -.72, .72), Qz); caja((.86, .5, .62), (0, 0, .45), mat("#ff8fb0", .35), hu, .24, seg=5); caja((.3, .16, .22), (0, -.28, .45), mat("#ff6f9a", .35), hu, .07); [caja((.12, .12, .22), (x, y, .1), mat("#ff6f9a", .4), hu, .04) for x in (-.26, .26) for y in (-.14, .14)]; [bola(.05, (x, -.25, .62), mat("#20141a", .2), hu) for x in (-.17, .17)]; [caja((.18, .08, .18), (x, -.05, .8), mat("#ff6f9a", .4), hu, .04, (0, x * 60, 0)) for x in (-.26, .26)]; mon = cil(.16, .05, (0, 0, 0), mat("#ffd23f", .2, 1), Qz, (90, 0, 0))
luz("AREA", (-5, -6, 6.6), 800, "#ffd2a0", 4, Qz, (0, .5, 2.6)); luz("AREA", (6, -4, 6), 480, "#8fa8ff", 4, Qz, (0, .5, 2.6)); luz("AREA", (0, 5, 7), 420, "#ffb870", 4, Qz, (0, .5, 3)); NO = pal(12, 4) - .1
qP.poses = [(-9, "sentado", 0), (T11, "sent_explica", 0), (T12, "sent_explica", 0), (NO, "sentado", .3), (T14, "sent_ofrece", 0), (T16, "sent_explica", 0)]; qJ.poses = [(-9, "sentado", 0), (T12 + .1, "sent_ofrece", .3), (NO + .2, "sentado", .3), (T16 + 1.4, "sent_explica", .3)]
qP.emos = [(-9, "feliz", 0), (T11, "serio", 0), (T12, "pillo", 0), (NO, "feliz", .2), (T14, "normal", 0), (T14 + 1.2, "feliz", .3), (T16, "feliz", 0)]; qJ.emos = [(-9, "feliz", 0), (T11, "normal", 0), (T12, "feliz", 0), (NO, "pena", .2), (T14, "feliz", 0)]; qP.mira = [(-9, (0, 0), 0), (T11, (.9, .1), 0), (T11 + 1.4, (0, .2), .4), (T12, (.4, -.7), 0), (NO, (0, .1), .25), (T14, (0, .1), 0), (T16 + 1.6, (.9, 0), .3), (T16 + 2.5, (0, .1), .3)]; qJ.mira = [(-9, (-.9, .1), 0), (T11 + 1.6, (0, .3), .4), (T12, (-.4, -.7), 0), (NO + .3, (-.8, .1), .3), (T14, (0, .1), 0), (T16 + 1.6, (-.9, 0), .3), (T16 + 2.5, (0, .1), .3)]
def actQ(t):
    qP.pon(t); qJ.pon(t); [setattr(b, "scale", (1 + .18 * math.sin(t * 3 + k * 1.3),) * 3) for k, b in enumerate(bomQ)]; h = dentro(t, T12, T13); ver(hu, h); hu.rotation_euler = (R(10 * math.sin(t * 16)) * (t < NO), 0, R(8 * math.sin(t * 13)) * (t < NO)); k = t - NO
    if h and k > 0: mon.location = (.3 * min(k, .8), -1.05, max(.8, 1.4 + 1.8 * k - 5 * k * k)); mon.rotation_euler = (R(90 * (k < .6)) + (k * 14 if k < .6 else 0), 0, 0)
    else: mon.location.z = -60
    for q in (qP, qJ): [setattr(s_[1], "rotation_euler", (R(78 + 9 * math.sin(t * 2.2 + i * 1.7 + q.sem)), 0, 0)) for i, s_ in enumerate(q.pi.values())]
DECORADOS["Q"] = (Qz, actQ, ("#2f3a86", .34))

PLANOS = [
 (0, NAD, "Z", cam((-.3, -7.4, 3.6), (.2, -5.9, 3.7), (0, 1.5, 3.4), (0, 1.5, 3.5), 34, 36, 3)),
 (NAD, T1, "Z", cam((.6, -10.6, 4.6), (0, -16.5, 6.0), (0, 0, 3.0), (0, -1, 3.2), 32, 28, 6, out)),
 (T1, HER, "A", cam((-1.3, -3.0, 3.3), (-1.7, -2.1, 3.25), (-2.2, 2.4, 2.85), (-2.2, 2.4, 2.95), 36, 40, 2)),
 (HER, T2, "A", cam((-1.2, -7.2, 3.3), (1.8, -5.6, 3.1), (-.6, 1.8, 2.7), (2.5, 1.2, 2.7), 32, 34, 3, out)),
 (T2, T3, "A", cam((2.5, -3.6, 2.8), (2.7, -2.7, 2.95), (2.7, 1, 3.0), (2.7, 1, 3.05), 38, 40, 2)),
 (T3, GA - .05, "K", cam((.8, -6.4, 1.7), (.1, -5.3, 1.7), (0, .6, 1.4), (0, .6, 1.45), 31, 32, 2.6)),
 (GA - .05, T4, "K", cam((-1.6, -6.4, 1.3), (-.9, -7.2, 1.6), (-.1, .5, 1.75), (0, .5, 1.75), 34, 34, 3)),
 (T4, OJ - .2, "T", cam((-1.2, -8.6, 3.0), (-.3, -7.6, 3.0), (-.3, .9, 2.7), (0, .8, 2.8), 32, 33, 3)),
 (OJ - .2, OJ + .95, "T", cam((.2, -7.4, 2.9), (0, -7.0, 3.1), (0, .4, 3.3), (0, .4, 3.4), 33, 34, 3.5)),
 (OJ + .95, T5, "T", cam((-.7, -5.0, 2.5), (-.9, -4.2, 2.5), (-1.2, .5, 2.75), (-1.2, .5, 2.7), 36, 38, 2)),
 (T5, T5b, "A", cam((-3.4, -3.4, 3.6), (-2.7, -2.4, 3.4), (-2.2, 2.2, 2.7), (-2.2, 2.3, 2.75), 34, 36, 2.2)),
 (T5b, LU, "W", cam((-.5, -21.0, 4.9), (.2, -20.2, 4.6), (0, -8, 4.5), (0, -8, 4.4), 34, 35, 4)),
 (LU, T6, "W", cam((-2.5, -9.5, 8.5), (.6, -4.6, 4.8), (0, 5, 1.0), (1.0, 2.2, 2.3), 32, 34, 4)),
 (T6, NU, "W", cam((0, -8.6, 4.2), (0, -11.4, 7.6), (0, 2, 2.6), (0, 4, 1.8), 30, 28, 6)),
 (NU, T7, "W", cam((-.5, -14.6, 3.9), (.3, -13.4, 4.0), (0, -4.6, 3.9), (0, -4.6, 4.0), 34, 35, 4)),
 (T7, FAL, "A", cam((-1.2, -3.0, 3.4), (-1.6, -2.4, 3.3), (-2.2, 2.4, 2.75), (-2.2, 2.4, 2.8), 34, 36, 2.2)),
 (FAL, CAI, "A", cam((-2.6, -4.4, 3.2), (-2.3, -3.6, 3.3), (-2.2, 2.4, 3.6), (-2.2, 2.4, 3.6), 33, 34, 2.8)),
 (CAI, T8, "A", cam((-.3, -5.4, 2.7), (-.4, -4.5, 2.8), (-.1, 2.3, 2.7), (-.3, 2.3, 2.7), 33, 35, 2.6)),
 (T8, T9, "A", cam((3.4, -3.8, 3.1), (3.1, -3.1, 3.1), (2.85, 1, 2.75), (2.85, 1, 2.8), 37, 38, 2)),
 (T9, YO, "M", cam((-1.0, -9.8, 2.2), (.4, -8.6, 2.8), (0, 1.5, 3.9), (0, 1.5, 4.0), 33, 34, 4)),
 (YO, T10, "A", cam((-2.2, -5.0, 3.5), (-2.2, -4.0, 3.4), (-2.2, 2.2, 2.9), (-2.2, 2.2, 2.9), 33, 34, 2.6)),
 (T10, T11, "A", cam((-2.2, -2.3, 3.2), (-2.2, -1.5, 3.15), (-2.2, 2.5, 3.0), (-2.2, 2.5, 3.0), 40, 44, 1.8)),
 (T11, TT[11] + FR[11]["d"] * .52, "Q", cam((-3.6, -9.6, 3.6), (-2.2, -8.8, 3.4), (0, 1, 3.0), (0, 1, 3.0), 32, 33, 4)),
 (TT[11] + FR[11]["d"] * .52, T12, "Q", cam((1.8, -6.4, 2.6), (1.2, -6.0, 2.7), (0, .4, 2.7), (0, .4, 2.75), 34, 34, 2.6)),
 (T12, T13, "Q", cam((.5, -6.8, 3.1), (0, -6.1, 3.0), (0, .2, 2.4), (0, .3, 2.5), 33, 34, 3)),
 (T13, TT[13] + FR[13]["d"] * .55, "Q", cam((-2.9, -3.6, 2.8), (-2.2, -3.4, 2.9), (-.6, .4, 2.75), (-.6, .4, 2.8), 34, 35, 2.2)),
 (TT[13] + FR[13]["d"] * .55, T14, "M", cam((1.4, -8.2, 2.3), (.2, -7.2, 2.6), (0, .4, 2.6), (0, .4, 2.7), 33, 34, 3)),
 (T14, T15, "Q", cam((-.9, -4.2, 2.9), (-1.0, -3.0, 2.95), (-1.05, .3, 2.75), (-1.05, .3, 2.85), 38, 40, 1.8)),
 (T15, T16, "M", cam((0, -8.0, 2.4), (0, -9.4, 3.0), (0, 1, 4.0), (0, 1, 4.4), 33, 34, 4)),
 (T16, TT[16] + FR[16]["d"] * .5, "Q", cam((-.2, -4.4, 2.8), (-.5, -3.6, 2.85), (-.7, .3, 2.7), (-.8, .3, 2.75), 36, 38, 2)),
 (TT[16] + FR[16]["d"] * .5, T17, "Q", cam((.3, -7.2, 3.0), (0, -6.4, 2.9), (0, .4, 2.7), (0, .4, 2.75), 33, 34, 2.8)),
 (T17, LG - .3, "Z", cam((-1.0, -14.5, 5.8), (-.2, -11.0, 4.8), (0, 0, 3.4), (0, .5, 3.6), 30, 32, 5)),
 (LG - .3, FIN + 9, "Z", cam((.4, -10.4, 5.6), (0, -9.4, 5.3), (0, .4, 4.75), (0, .4, 4.85), 31, 32, 5, out)),
]
