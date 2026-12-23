# El reflejo que avisa. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["vera"] = dict(ropa="#ff9ac0", ropa2="#e8709e", pant="#ff9ac0", pelo="#7a3b1e", piel="#f6cda6", zap="#ffffff", corte="coletas", pest=1)
TIPO["mama"] = dict(ropa="#4a8f7a", ropa2="#36705f", pant="#33406e", pelo="#7a3b1e", piel="#f0c49c", zap="#5a3420", corte="melena", pest=1, sin_rubor=1)
Z = [CORTE(i) for i in range(len(FR))]; PAR = kw(0, "para", -.1); LEV = kw(1, "levanta", 0); NOO = kw(1, "no", -.15); VAH = kw(3, "vaho", -.1); ESC = kw(3, "escribe", .2); GOL = kw(5, "golpea", -.1); ESA = kw(6, "esa", -.3)
def cepillo(q): v = vac((0, -.24, -.12), q.mano["d"]); caja((.07, .75, .07), (0, -.1, 0), mat("#4fc3ff", .3), v, .025); caja((.1, .24, .12), (0, -.44, .06), mat("#ffffff", .6), v, .02); return v
def espuma(q): return [bola(.1 + .03 * (k % 2), ((k - 1.5) * .12, -.66, .30 + .04 * (k % 2)), mat("#ffffff", .5), q.cab) for k in range(4)]

# ================= B. De espaldas, delante del espejo =================
B_ = vac((0, 0, 0)); az = matimg("x_azul", .22, 0, False, (3, 3)); plano(12, 9, (0, -2.6, 0), matimg("x_suelo", .3, 0, False, (3, 2)), B_, (0, 0, 0)); pared_hueco(B_, 1.7, -1.75, 1.75, 2.25, 5.9, 12, 12, mat("#7fcac4", .4)); [plano(b - a, d - c, ((a + b) / 2, 1.54, (c + d) / 2), az, B_) for a, b, c, d in ((-6, -1.75, 0, 12), (1.75, 6, 0, 12), (-1.75, 1.75, 0, 2.25), (-1.75, 1.75, 5.9, 12))]
[caja(dm, ps, mat("#e0b45a", .2, .9), B_, .05) for dm, ps in (((3.8, .16, .16), (0, 1.48, 2.2)), ((3.8, .16, .16), (0, 1.48, 5.95)), ((.16, .16, 3.8), (-1.82, 1.48, 4.08)), ((.16, .16, 3.8), (1.82, 1.48, 4.08)))]; [(bola(.17, (x, 1.36, z), mat("#fff0c8", .3, 0, 6), B_)) for x in (-2.15, 2.15) for z in (2.8, 3.65, 4.5, 5.35)]
lav = vac((0, .75, 0), B_); caja((3.4, 1.5, .34), (0, 0, 1.75), mat("#ffffff", .15), lav, .14); cil(.62, .1, (0, -.05, 1.93), mat("#dfe6f2", .1), lav); caja((.5, .5, 1.6), (0, .1, .8), mat("#ffffff", .2), lav, .12); cil(.06, .5, (0, .5, 2.15), mat("#d9dce6", .1, .9), lav); caja((.1, .5, .1), (0, .3, 2.4), mat("#d9dce6", .1, .9), lav, .04); cil(.17, .5, (1.25, .1, 2.15), mat("#ffd23f", .2), lav); cil(.14, .6, (-1.3, .1, 2.2), mat("#ff7ab0", .3), lav)
bV = Pj("vera", B_, (0, -1.5, 0), 180); cepB = cepillo(bV)
# el otro lado del cristal
plano(12, 9, (0, 6.2, 0), matimg("x_suelo", .3, 0, False, (3, 2)), B_, (0, 0, 0)); fo = plano(12, 12, (0, 9.4, 6), matimg("x_azul", .25, 0, False, (3, 3)), B_); pB = puerta(B_, (2.2, 9.3, 0), 2.4, 5.0, "#e8c99a", 0, "#ffffff"); [plano(9, 12, (x * 4.6, 5.5, 6), az, B_, (90, 0, -90 * x)) for x in (-1, 1)]
bR = Pj("vera", B_, (0, 4.9, 0), 0); cepR = cepillo(bR); esR = espuma(bR); cristal = plano(3.5, 3.65, (0, 1.68, 4.08), M["x_cr"] if "x_cr" in M else mat("#cfeaff", .05), B_)
_m = bpy.data.materials.new("x_cr"); _m.use_nodes = True; _b = _m.node_tree.nodes["Principled BSDF"].inputs; _b["Base Color"].default_value = lin("#bfe6ff"); _b["Roughness"].default_value = .03; _b["Alpha"].default_value = .07; cristal.data.materials.clear(); cristal.data.materials.append(_m)
va1 = vaho(B_, "NO|SALGAS", (0, 1.62, 5.0), .47); va2 = vaho(B_, "ESA NO|ES MAMÁ", (0, 1.62, 5.0), .43)
luz("AREA", (-3.6, -5.4, 6.8), 420, "#ffe3c4", 3, B_, (0, 0, 2.6)); luz("AREA", (3.8, -4.4, 6.0), 240, "#b8c8ff", 3, B_, (0, 0, 2.6)); lR = [luz("AREA", (-1.4, 2.3, 6.6), 330, "#ffe9cc", 1.6, B_, (0, 5, 2.8)), luz("AREA", (1.6, 2.3, 5.4), 170, "#c4d4ff", 1.6, B_, (0, 5, 2.8)), luz("AREA", (0, 8.6, 8.4), 260, "#ffd0e4", 2, B_, (0, 5, 2.6))]
def cepilla(t, q, hasta): return -9 <= t < hasta
bV.poses = [(-9, "cepillo", 0), (LEV, "saluda", .25), (Z[3], "pie", 0), (GOL + .1, "manos_arriba", .15), (Z[6], "susurra", .2), (TB, "toca", .5)]; bV.mira = [(-9, (0, 0), 0)]; bV.giros = [(-9, 180, 0), (Z[5], 80, .3), (GOL + .08, 180, .22)]; bV.sitio = [(-9, (0, -1.5, 0), 0), (TB, (0, -.6, 0), .5)]
bR.poses = [(-9, "cepillo", 0), (PAR, "pie", .25), (LEV, "pie", 0), (VAH - .3, "susurra", .25), (ESC - .1, "toca", .15), (Z[5], "pie", 0), (GOL - .05, "manos_arriba", .12), (GOL + .12, "golpe", .1), (GOL + .34, "manos_arriba", .1), (GOL + .5, "golpe", .1), (Z[6], "toca", .15), (TB, "toca", .5)]; bR.emos = [(-9, "normal", 0), (PAR, "serio", .2), (Z[1], "serio", 0), (VAH - .3, "nervio", .2), (Z[5], "susto", 0), (Z[6], "susto", 0), (TB, "pena", .3)]
bR.mira = [(-9, (0, -.3), 0), (PAR, (0, .1), .15), (ESC, (0, .3), .2), (Z[5], (0, 0), 0), (TB, (0, 0), 0)]; bR.sitio = [(-9, (0, 4.9, 0), 0), (Z[3], (0, 3.6, 0), .4), (TB, (0, 3.35, 0), .3)]
def actB(t):
    if t < PAR: k = 14 * math.sin(t * 22); POSE["cepillo"]["bd"] = (52 + k * .3, -8 + k * .5, 122)
    bV.pon(t); bR.pon(t); ver(cepB, t < LEV); ver(cepR, t < LEV); [ver(o, t < Z[3]) for o in esR]
    if NOO <= t < Z[2]: bR.cu.rotation_euler = (0, 0, R(24 * math.sin((t - NOO) * 9) * min(1, (t - NOO) / .15)))
    va1(t, ESC, .12, Z[5] + .02) if t < Z[6] - .1 else va1(-1, 0); va2(t, ESA, .10, Z[7]) if t >= Z[6] - .1 else va2(-9, 0)
    for k in range(2):
        if GOL + .12 + .38 * k <= t < GOL + .2 + .38 * k: B_.location.x = .05 * math.sin(t * 90); break
    else: B_.location.x = 0
    if ESC <= t < Z[4] or Z[6] <= t < Z[7]: bV.raiz.location.z = -60   # punto de vista de Vera
DECORADOS["B"] = (B_, actB, ("#bfe4ff", .34))

# ================= V. Vera de cara, con la puerta detrás =================
V_ = vac((200, 0, 0)); plano(12, 14, (0, 0, 0), matimg("x_suelo", .3, 0, False, (3, 3.5)), V_, (0, 0, 0)); pared_hueco(V_, 4.7, -.3, 2.1, 0, 5.0, 12, 13, mat("#7fcac4", .4)); [plano(b - a, d - c, ((a + b) / 2, 4.54, (c + d) / 2), matimg("x_azul", .22, 0, False, ((b - a) / 4, (d - c) / 4)), V_) for a, b, c, d in ((-6, -.3, 0, 13), (2.1, 6, 0, 13), (-.3, 2.1, 5.0, 13))]; [plano(14, 13, (x * 4.8, 0, 6.5), az, V_, (90, 0, -90 * x)) for x in (-1, 1)]
pV = puerta(V_, (.9, 4.5, 0), 2.4, 5.0, "#e8c99a", 0, "#ffffff"); plano(8, 9, (.9, 9.0, 4), mat("#0d0a18", .9), V_); [plano(4.5, 9, (.9 + x * 2.0, 6.8, 4), mat("#1a1430", .9), V_, (90, 0, -90 * x)) for x in (-1, 1)]; caja((4, 4.6, .1), (.9, 6.9, .0), mat("#2a2040", .8), V_, 0)
ducha = vac((-3.2, 3.2, 0), V_); caja((2.6, 2.4, 1.3), (0, 0, .65), mat("#ffffff", .15), ducha, .2); cil(.05, 3.4, (0, -1.0, 7.4), mat("#d9dce6", .1, .9), ducha, (0, 90, 0)); [caja((.36, .08, 5.6), (-1.1 + k * .3, -1.0 + .07 * (k % 2), 4.5), tela("#ffd23f" if k % 2 else "#fff1c4", .8, 12), ducha, .035) for k in range(5)]; caja((1.5, .06, .9), (3.5, 4.5, 4.2), mat("#ffffff", .3), V_, .05); [caja((1.2, .12, 1.5), (3.5, 4.38, 3.2), tela("#ff7ab0", .9, 10), V_, .06)]
vV = Pj("vera", V_, (-.6, -.6, 0), 0); vV.voz = "L"; mM = Pj("mama", V_, (.9, 6.0, 0), 0, 1.06); mM.parpadea = False; mM.voz = "M"; rend = plano(2.3, .12, (.9, 4.3, .06), mat("#ffd98a", .5, 0, 3), V_); somb = [caja((.34, .06, .1), (.9 + x * .4, 4.24, .06), mat("#120c10", .9), V_, .02) for x in (-1, 1)]; cepV = cepillo(vV); abV = letrasAB(V_, 2.1)
lV = [luz("AREA", (-3.4, -5.6, 6.6), 470, "#ffe6cc", 3.4, V_, (0, 0, 2.6)), luz("AREA", (4.0, -4.6, 5.6), 280, "#b4c6ff", 3.2, V_, (0, 0, 2.6)), luz("AREA", (0, 3.6, 8.6), 300, "#ffd0e4", 2.6, V_, (0, 0, 2.6))]; lM = luz("SPOT", (.9, 5.0, .4), 0, "#ff9a7a", .3, V_, (.9, 6.1, 3.4), 70)
GIR = kw(8, "empieza", -.1)
vV.poses = [(-9, "saluda", 0), (Z[2] + .5, "explica", .3), (Z[4], "pie", 0), (Z[4] + .3, "manos_arriba", .2), (Z[7], "susurra", .2), (Z[8], "manos_arriba", .2), (TA, "pie", 0), (TA + .5, "ofrece", .2), (TA + 1.3, "manos_arriba", .15), (TQ, "explica", 0)]; vV.emos = [(-9, "nervio", 0), (Z[4], "normal", 0), (Z[4] + .3, "feliz", .2), (Z[7], "susto", 0), (TA, "nervio", 0), (TA + 1.2, "susto", .1), (TQ, "nervio", 0)]
vV.mira = [(-9, (0, .1), 0), (Z[4] + .25, (.9, .2), .2), (Z[7], (0, 0), 0), (Z[8], (.9, .1), .2), (TA, (.3, 0), 0)]; vV.giros = [(-9, 0, 0), (Z[4] + .3, 40, .3), (Z[7], 0, 0), (Z[8], 30, .3), (TA, 150, 0), (TQ, 0, 0)]; vV.sitio = [(-9, (-.6, -.6, 0), 0), (TA, (-1.5, 1.2, 0), 0), (TQ, (0, -.4, 0), 0)]; duda(vV)
mM.poses = [(-9, "pie", 0), (TA, "saluda", 0), (TA + 1.0, "ofrece", .5)]; mM.emos = [(-9, "fijo", 0)]; mM.mira = [(-9, (-.3, -.1), 0)]
def actV(t):
    vV.pon(t); ver(cepV, Z[2] <= t < Z[3]); mM.pon(t); ab = 0; po = 0
    if Z[8] <= t < TA: po = 40 * math.sin((t - GIR) * 5) if t > GIR else 0
    if TA <= t < TB: ab = 100 * su((t - TA - .25) / .8)
    if t >= TQ: ab = 26 + 3 * math.sin(t * 1.4)
    pV(ab, po); mM.raiz.location.z += 0 if TA <= t < TB or t >= TQ else -60; lM.data.energy = (260 if TA <= t < TB else 120 if t >= TQ else 0); rend.location.z = .06 if t < TA else -60; [setattr(o.location, "z", .06 if Z[4] - .1 < t < TA else -60) for o in somb]
    k = 1 - .45 * su((t - Z[7]) / .5) if Z[7] <= t < TQ else .72 if t >= TQ else 1; [setattr(l.data, "energy", e * k) for l, e in zip(lV, (470, 280, 300))]; abV(t, TQ, TQ + .16, 1e9, (-2.0, 2.4, 5.2), (2.0, 2.4, 5.2), TQ + .8)
DECORADOS["V"] = (V_, actV, ("#bfe4ff", .3))

PLANOS = [
 (0, PAR, "B", cam((2.6, -6.2, 4.4), (2.1, -5.0, 4.2), (0, 1.5, 3.5), (0, 2.4, 3.5), 31, 33, 4)),
 (PAR, Z[1], "B", cam((.2, -.7, 3.6), (.05, .2, 3.5), (0, 4.9, 3.0), (0, 4.9, 3.05), 32, 35, 2.2)),
 (Z[1], NOO, "B", cam((-2.4, -5.8, 4.2), (-2.0, -5.0, 4.1), (.1, 1.6, 3.6), (.1, 2.2, 3.6), 31, 32, 4)),
 (NOO, Z[2], "B", cam((.3, -.4, 3.4), (0, .3, 3.4), (0, 4.9, 3.05), (0, 4.9, 3.1), 34, 37, 2)),
 (Z[2], Z[3], "V", cam((-.1, -5.6, 3.1), (-.4, -4.7, 3.1), (-.5, -.6, 3.0), (-.55, -.6, 3.05), 34, 37, 1.9)),
 (Z[3], ESC, "B", cam((.4, -.6, 3.5), (.1, -.1, 3.6), (0, 3.6, 3.3), (0, 3.6, 3.4), 31, 32, 2.6)),
 (ESC, Z[4], "B", cam((.1, -3.3, 3.8), (0, -2.7, 3.85), (0, 2.2, 3.9), (0, 2.2, 3.95), 30, 31, 6)),
 (Z[4], Z[5], "V", cam((-1.2, -6.8, 3.4), (-.4, -6.2, 3.4), (.2, .6, 3.0), (.2, .6, 3.0), 31, 32, 3.4)),
 (Z[5], GOL, "B", cam((-2.6, -5.6, 3.9), (-2.2, -5.2, 3.9), (0, .4, 3.3), (0, .8, 3.3), 31, 32, 4)),
 (GOL, Z[6], "B", cam((.2, -1.0, 3.5), (0, -.5, 3.5), (0, 3.6, 3.2), (0, 3.6, 3.2), 29, 31, 2.6)),
 (Z[6], Z[7], "B", cam((-.2, -3.0, 3.8), (0, -2.4, 3.85), (0, 2.2, 3.9), (0, 2.2, 3.95), 30, 31, 6)),
 (Z[7], Z[8], "V", cam((.5, -5.2, 3.2), (.1, -4.3, 3.1), (-.3, -.4, 3.0), (-.35, -.4, 3.05), 32, 35, 2)),
 (Z[8], TA, "V", cam((.8, .6, 3.0), (1.3, 2.0, 2.7), (1.5, 4.4, 2.5), (1.75, 4.4, 2.35), 33, 38, 2)),
 (TA, TB, "V", cam((.6, -5.2, 3.8), (.7, -3.2, 3.6), (.2, 4.0, 3.2), (.5, 4.6, 3.3), 31, 34, 3.6)),
 (TB, TQ, "B", cam((3.0, -4.4, 3.7), (2.4, -3.4, 3.6), (0, 1.5, 3.2), (0, 1.8, 3.2), 31, 32, 4)),
 (TQ, FIN + 9, "V", cam((.3, -7.8, 3.7), (0, -7.0, 3.6), (0, .4, 3.35), (0, .4, 3.35), 31, 32, 3.4)),
]
