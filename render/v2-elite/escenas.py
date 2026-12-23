# Elite: ocho galaxias en 22 KB. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["uno"] = dict(ropa="#d8483c", ropa2="#b0372d", pant="#2f3f6a", pelo="#5a3a22", piel="#f4cfa8", zap="#ffffff", corte="melena", capucha=1)
TIPO["dos"] = dict(ropa="#4a7f9f", ropa2="#38627c", pant="#4a3a2c", pelo="#c9862f", piel="#f2c79b", zap="#2a1d18", corte="afro", gafas2=1, ancho=1.1)
TIPO["edi"] = dict(ropa="#4a4f66", ropa2="#383c50", pant="#262a3a", pelo="#3a2a20", piel="#e8b48a", zap="#15151b", corbata="#ffd23f", barba="#3a2a20", corte="lado", ancho=1.3)
TIPO["pil"] = dict(ropa="#e9edf6", ropa2="#c4cbdc", pant="#d5dbe8", pelo="#5a3a22", piel="#f4cfa8", zap="#ff7a3c", corte="melena", capucha=1)
TIPO["pil2"] = dict(ropa="#ffb52e", ropa2="#d98f14", pant="#e0a02a", pelo="#c9862f", piel="#f2c79b", zap="#2b3350", corte="afro", gafas2=1, ancho=1.1)
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15 = (CORTE(i) for i in range(1, 16))
def ordena(p, pos, s=1, img=("x_nave",)):   # ordenador doméstico de los 80, inventado
    v = vac(pos, p); v.scale = (s,) * 3; caja((2.6, 1.5, .36), (0, 0, .18), mat("#e2d8bf", .5), v, .1); [caja((.17, .17, .12), (-1.0 + c * .2, -.5 + f * .2, .4), mat("#2b2d3a" if f else "#e2574c", .5), v, .03, seg=1) for c in range(11) for f in range(4)]; m = monitor(v, (0, 1.1, .1), list(img), 0, 1.25); return v, m
def galaxia(p, r=1.6, n=150, cols=("#ffb347", "#4fa8ff", "#ff5fc0", "#ffffff"), s=.05, sem=1):   # espiral de puntitos de luz
    v = vac((0, 0, 0), p); q = random.Random(sem); bola(r * .14, (0, 0, 0), mat("#ffe08a", .3, 0, 3), v, (1, 1, .6))
    for k in range(n): u = q.random() ** .7; a = u * 7.5 + 3.1416 * (k % 2) + q.gauss(0, .22); bola(s * q.choice((.7, 1, 1.5)), (math.cos(a) * r * u, math.sin(a) * r * u, q.gauss(0, .05) * r), mat(q.choice(cols), .3, 0, 1.5), v)
    return v
def planeta(p, tex, r=1.5, aro=None):
    v = vac((0, 0, 0), p); bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=r); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(matimg(tex, .7)); COL.objects.unlink(o) if o.name in COL.objects else None; COL.objects.link(o); o.parent = v
    if aro: cil(r * 1.75, .05, (0, 0, 0), mat(aro, .5), v, (18, 14, 0), v=64, bev=0)
    return v, o

# ================= A. Ocho galaxias entran en el ordenador =================
A = vac((0, 0, 0)); fon(A, "x_esp", em=1.0, y=40); caja((60, 60, .3), (0, 10, -.15), mat("#1a2048", .25, .4), A, 0); cil(2.7, 1.2, (0, .4, .6), mat("#3a4a9a", .3, .4), A, v=48); cil(2.8, .1, (0, .4, 1.22), mat("#6fe3ff", .2, 0, 4), A, v=48); aO, aM = ordena(A, (0, 0, 1.25), 1.25); gal = [galaxia(A, 1.35, 70, cols=(c, "#ffffff", c), s=.055, sem=k) for k, c in enumerate(("#ff8a2a", "#3fa0ff", "#ff4fb8", "#3fe88a", "#ffd02a", "#8f5fff", "#ff5a4a", "#2fe0d0"))]
aH = Pj("uno", A, (-2.9, -.3, 0), 22, .95); aJ = Pj("dos", A, (2.9, -.2, 0), -22, .95); fo = letrero(A, "x_foto", 2.4, 1.12, "#c9ced9"); kb = letrero(A, "x_kb", 2.4, 1.12, "#59ff9a"); tres(A, (0, 0, 2.6), (560, 520, 500), ("#ffe0c0", "#7fb0ff", "#c08aff"), 1.1); luz("POINT", (0, -.6, 4.4), 120, "#8fffc0", .4, A); MEN = kw(0, "menos", -.1)
aH.poses = [(-9, "manos_arriba", 0), (MEN, "explica", .2)]; aJ.poses = [(-9, "manos_arriba", 0)]; aH.emos = [(-9, "susto", 0), (MEN + .4, "feliz", .2)]; aJ.emos = [(-9, "susto", 0)]; aH.mira = [(-9, (.6, .6), 0)]; aJ.mira = [(-9, (-.6, .6), 0)]; aH.salta = [(MEN + k * .6, .4, .38) for k in range(4)]
def actA(t):
    aH.pon(t); aJ.pon(t)
    for k, g in enumerate(gal):
        e = .45 + k * .29; u = su((t - e) / .55); a = t * 1.1 + k * .785; R1 = 3.3 * (1 - u); x, z = math.cos(a) * R1, 6.4 + math.sin(a) * 1.7 * (1 - u) - 2.9 * u; g.location = (x, 1.6 - 1.9 * u, z); g.scale = (max(.001, .62 * (1 - u) ** .8),) * 3; g.rotation_euler = (R(62), R(18 * math.sin(k)), t * 3 + k)
        if u >= 1: g.location.z = -60
    b = max((max(0, 1 - abs(t - (.45 + k * .29 + .55)) / .12) for k in range(8)), default=0); aO.scale = (1.25 + .09 * b, 1.25, 1.25 - .07 * b); pop(fo, t, MEN + .1, T1, (-1.5, .0, 6.1), .95, 5); pop(kb, t, MEN + .45, T1, (1.4, -.2, 6.6), .95, -5)
DECORADOS["A"] = (A, actA, ("#7f9cff", .3))

# ================= C. El cuarto de los estudiantes =================
Cz = hab(200, "#7a5a34", "suelo_osc", zoc="#ffb52e", luces=dict(e=(620, 380, 260), c=("#ffd9a0", "#9fc0ff", "#ff9a70"))); ventana(Cz, 3.9, 4.9, 5.2, 2.6, 3.2, "noche", 1.2); mesa(Cz, (0, 1.6, 0), 5.0, 2.4); cO, cM = ordena(Cz, (0, 1.2, 1.86), .85, ("x_nave", "x_lleno", "x_form")); plano(1.8, 2.5, (-4.2, 4.9, 6.2), matimg("c_nave", .6), Cz); plano(1.6, 2.2, (-1.9, 4.9, 6.6), matimg("c_robot", .6), Cz); caja((3.4, .6, .1), (.8, 4.65, 7.4), mat("#8a5534", .5), Cz, .03); libros(Cz, (-.7, 4.6, 7.45), 13); lampara(Cz, (-2.0, 1.9, 1.86), e=90); cil(3.2, .05, (0, -.6, .03), mat("#b5342f", .95), Cz, v=64); cil(2.6, .06, (0, -.6, .035), mat("#e8a33c", .95), Cz, v=64)
cH = Pj("uno", Cz, (-1.5, -.5, 0), 14); cJ = Pj("dos", Cz, (1.5, -.4, 0), -14, 1.02); cH.voz = "H"; cJ.voz = "J"; can = letrero(Cz, "x_80", 1.8, 1.8); mpl = [planeta(Cz, f"t_{k}", .42)[0] for k in range(5)]; UNI = kw(2, "universo", -.1); NAD = kw(2, "casi", -.15); chC = humo(Cz, 14, "#c9f5d8", .22)
cH.poses = [(-9, "explica", 0), (T2, "agarra", 0), (NAD, "manos_arriba", .15), (T3, "explica", 0), (T5, "cruza", 0)]; cH.emos = [(-9, "feliz", 0), (NAD, "susto", .1), (T3, "nervio", 0), (T5, "pena", 0)]; cH.mira = [(-9, (.7, 0), 0), (T2, (.3, .7), 0), (NAD, (.5, .2), .15), (T3, (.8, 0), 0), (T5, (0, .05), 0)]; cJ.poses = [(-9, "ofrece", 0), (T2, "manos_arriba", 0), (NAD, "cruza", .3), (T4, "explica", 0)]; cJ.emos = [(-9, "feliz", 0), (NAD, "nervio", .1), (T4, "serio", 0)]; cJ.mira = [(-9, (-.6, 0), 0), (T2, (-.3, .7), 0), (NAD, (-.5, .2), .15), (T4, (-.7, 0), 0)]; cH.salta = [(T1 + 1.4, .4, .4), (T2 + .3, .4, .4)]; cJ.salta = [(T1 + 1.7, .4, .4)]
def actC(t):
    cH.pon(t); cJ.pon(t); elige(cM, "x_nave" if t < NAD else "x_lleno"); pop(can, t, T1 + .05, T1 + 2.6, (0, .6, 6.3), 1.0, 5); r = max(0, t - NAD)
    for k, p in enumerate(mpl):
        i = T2 + .15 + k * .2; a = t * 1.2 + k * 1.257
        if not i <= t < T3: p.location = (0, 0, -60); continue
        u = back((t - i) / .3); b = out(r / .5); w = max(0, r - .12 * k)
        if r <= .12 * k: p.location = (1.9 * math.cos(a), .4 + .7 * math.sin(a), 5.6 + .5 * math.sin(a * 1.3))
        else: p.location = ((-1) ** k * (1 + .5 * k) * w * 1.6, .2 - 1.6 * w, max(.42, 5.0 + 3.0 * w - 13 * w * w))
        p.scale = (max(.01, u),) * 3; p.rotation_euler = (0, 0, t * 2 + k)
    chC(t, NAD + .02, (0, .2, 4.0), 1.2, .6)
DECORADOS["C"] = (Cz, actC, ("#ffcf9a", .3))

# ================= F. La fórmula inventa planetas =================
F_ = vac((400, 0, 0)); fon(F_, "x_esp", em=1.1, y=60, w=150, h=140, z=8); luz("AREA", (-9, -9, 12), 2300, "#ffe6c8", 5, F_, (0, 4, 2)); luz("AREA", (10, -4, 6), 1500, "#6f9aff", 5, F_, (0, 4, 2)); luz("AREA", (0, 14, 12), 1500, "#b07aff", 7, F_, (0, 2, 1)); fn_, ff = nave(F_, "#e9e9ef", "#2fb58a"); pls = [planeta(F_, f"t_{k}", r, a) for k, r, a in ((0, 1.7, None), (1, 1.5, "#ffe6a0"), (2, 1.9, None), (3, 1.6, "#ff9ad0"), (4, 1.8, None))]; ros = [letrero(F_, f"x_pl{k}", 2.4, .79, "#6fe3ff") for k in range(5)]; hf = humo(F_, 18, "#bff6ff", .4, 1.5); form = vac((0, 0, 0), F_); caja((3.6, .3, 2.8), (0, .2, 0), mat("#cfc6b0", .5), form, .16); plano(3.2, 2.4, (0, 0, 0), matimg("x_form", .3, 1.4), form); n48 = letrero(F_, "x_2048", 3.3, 1.21, "#ffd23f"); est = [(caja((.05, 1.8, .05), (0, 0, 0), mat("#dff0ff", .2, 0, 8), F_, 0), rn.uniform(-9, 9), rn.uniform(-7, 11), rn.random()) for _ in range(60)]
FO = kw(6, "fórmula", -.15); INV = kw(6, "inventa", -.1); APA = [INV, INV + .8, INV + 1.55, T7 + .05, T7 + .5]; POSP = [(-2.3, 6, 5.6), (2.5, 8, 2.0), (-2.0, 9, .4), (2.4, 7, 6.4), (-2.6, 6.5, 3.6)]; NOM = kw(7, "nombre"); MIL = kw(7, "dos", -.1); alien = [Pj(k, F_, (0, 0, -60), 0, .36) for k in ("fan3", "fan4")]
def actF(t):
    k = t - T6; fn_.location = (.9 * math.sin(k * 1.4), .4, 2.5 + .35 * math.sin(k * 2.1)); fn_.rotation_euler = (R(12), R(-22 * math.cos(k * 1.4)), R(180 - 14 * math.cos(k * 1.4))); fn_.scale = (.62,) * 3
    for b in ff: b.scale.y = 2.4 + .8 * math.sin(t * 40)
    for i, ((v, o), a, p) in enumerate(zip(pls, APA, POSP)):
        s = t >= T7; vi = t >= a; v.location = (p[0], p[1] - (0 if s else min(2.5, (t - a) * .8)), p[2]) if vi else (0, 0, -60); v.scale = (max(.01, back((t - a) / .35)),) * 3; o.rotation_euler = (R(12), 0, t * .8 + i); q = max(NOM, a + .2) + i * .13 if s else 0; pop(ros[i], t, q if s else 1, T8 if s else 0, (p[0], p[1] - 2.6, p[2] - 1.5), .9, 0)
    ul = max([(a, i) for i, a in enumerate(APA) if a <= t] or [(-9, 0)]); hf(t, ul[0], (POSP[ul[1]][0], POSP[ul[1]][1] - 1.5, POSP[ul[1]][2]), 2.6, .5); pop(form, t, FO, INV + 1.2, (0, -.6, 5.2), .92, -4); pop(n48, t, MIL, NOM + .1, (0, -.6, 5.6), 1.0, -5, True)
    for j, (o, x, z, q) in enumerate(est): o.location = (x, -8 + ((t * 30 + q * 44) % 44) + 8, z) if t < T7 else (0, 0, -60)
DECORADOS["F"] = (F_, actF, ("#8f9cff", .32))

# ================= L. El planeta de la palabrota =================
L_ = vac((600, 0, 0)); fon(L_, "x_esp", em=1.1, y=60, w=150, h=140, z=8); bp, bo = planeta(L_, "t_2", 9.0); bp.location = (0, 1.5, -8.9); luz("AREA", (-7, -8, 10), 1500, "#ffe0c0", 5, L_, (0, 0, 2)); luz("AREA", (8, -5, 6), 900, "#7fa8ff", 5, L_, (0, 0, 2)); luz("AREA", (0, 7, 9), 900, "#ff8ad0", 5, L_, (0, 0, 1)); lH = Pj("pil", L_, (-1.7, -.4, -.26), 14, .95); lJ = Pj("pil2", L_, (1.7, -.4, -.26), -14, .97); lJ.voz = "J"; ros2 = vac((0, 1.2, 0), L_); [cil(.12, 4.6, (x, 0, 2.0), mat("#c9ced9", .3, .8), ros2) for x in (-1.3, 1.3)]; caja((4.0, .3, 1.9), (0, 0, 4.7), mat("#ffffff", .4), ros2, .1); plano(3.7, 1.64, (0, -.17, 4.7), matimg("x_palab", .4, .7), ros2); PAL = kw(8, "palabrota", -.35); ban = [cil(.05, 1.2, (x, 2.4, .7), mat("#ffd23f", .3, .8), L_) for x in (-3.4, 3.4)]; aspi = vac((0, 0, 0), L_); lg = galaxia(L_, 1.9, 150, cols=("#ff4fb8", "#ffd0f0", "#8f5fff"), s=.06, sem=5); FUE = kw(9, "fuera", -.15)
lH.poses = [(-9, "pie", 0), (PAL, "manos_arriba", .12), (T9, "manos_arriba", 0)]; lH.emos = [(-9, "feliz", 0), (PAL, "susto", .05)]; lH.mira = [(-9, (0, .1), 0), (PAL + .3, (.5, .5), .15), (T9, (.6, .5), 0)]; lJ.poses = [(-9, "cruza", 0), (PAL, "manos_arriba", .12), (T9, "cruza", 0), (FUE, "senala", .1)]; lJ.emos = [(-9, "serio", 0), (PAL, "susto", .05), (T9, "serio", 0), (FUE, "enfado", .1)]; lJ.mira = [(-9, (0, .1), 0), (PAL + .3, (-.5, .5), .15), (T9, (-.1, .1), 0)]; lH.salta = [(PAL, .5, .4)]; lJ.salta = [(PAL + .05, .5, .4)]
def actL(t):
    lH.pon(t); lJ.pon(t); bo.rotation_euler = (R(20), 0, t * .1); u = out((t - PAL) / .22); ros2.location.z = -.1 - 6.4 * (1 - u) if t < T9 else -60; ros2.rotation_euler = (0, R(3 * math.sin(t * 5)), 0); g = t >= T9; w = su((t - FUE - .1) / .5)
    lg.location = (-.9 + 3 * w, 2.4 + 20 * w, 5.8 + 12 * w) if g else (0, 0, -60); lg.scale = (max(.001, 1.2 * (1 - w)),) * 3; lg.rotation_euler = (R(60), R(12), t * 2 + 16 * w)
DECORADOS["L"] = (L_, actL, ("#b0a0ff", .34))

# ================= O. La gran compañía dice que no =================
O = hab(800, "#38456e", "suelo_osc", 14, 10.6, 17, "#c79a3a"); ventana(O, 0, 5.1, 6.2, 6.0, 4.6, "dia", 1.0); caja((4.6, 2.0, 1.8), (0, 1.0, .9), mat("#6b4428", .4), O, .12); caja((4.9, 2.2, .2), (0, 1.0, 1.86), mat("#8a5a34", .3), O, .06); caja((3.4, .12, .9), (0, -.06, 1.0), mat("#c79a3a", .3, .8), O, .05); plano(3.2, .8, (0, -.14, 1.0), matimg("x_cia", .4, .4), O); oE = Pj("edi", O, (0, 2.9, .1), 0, 1.1); silla(O, (0, 3.2, 0), 0, "#7a2136"); oH = Pj("uno", O, (-2.4, -1.1, 0), 150, .95); oJ = Pj("dos", O, (2.4, -1.0, 0), 205, .95); [cil(.06, 1.3, (x, 4.7, .65), mat("#c79a3a", .3, .8), O) for x in (-5.4, 5.4)]; planta(O, (-5.6, 3.4, 0), 1.6); planta(O, (5.6, 3.4, 0), 1.6); no = letrero(O, "x_no", 3.0, 1.27); dsk = vac((0, -.2, -.2), oH.mano["d"]); caja((.9, .1, .9), (0, 0, 0), mat("#23252f", .4), dsk, .04); NO = kw(10, "no", -.15)
sel = vac((1.1, .3, 0), O); cil(.3, .9, (0, 0, .7), mat("#8a5534", .4), sel); caja((1.0, .6, .3), (0, 0, .15), mat("#c4303a", .4), sel, .06)
oE.poses = [(-9, "sentado", 0), (T10 + 1.2, "sent_explica", .3), (NO, "golpe", .1)]; oE.emos = [(-9, "serio", 0), (NO, "enfado", .1)]; oE.mira = [(-9, (-.3, -.1), 0), (T10 + 1.0, (.3, -.1), .3), (NO, (0, 0), .1)]; oH.poses = [(-9, "ofrece", 0), (NO, "triste", .3)]; oJ.poses = [(-9, "explica", 0), (NO, "triste", .3)]; oH.emos = [(-9, "feliz", 0), (NO, "pena", .1)]; oJ.emos = [(-9, "feliz", 0), (NO, "pena", .1)]; oH.giros = [(-9, 150, 0), (NO + .3, 20, .35)]; oJ.giros = [(-9, 205, 0), (NO + .45, -16, .35)]
def actO(t): [q.pon(t) for q in (oE, oH, oJ)]; k = t - NO; sel.location = (1.0, .3, 1.96 + 1.6 * (1 - out((k + .12) / .12)) if k > -.12 else 1.96); pop(no, t, NO, T11, (0, .2, 5.6), 1.15, -8, True)
DECORADOS["O"] = (O, actO, ("#b9c8ff", .34))

# ================= B. El bombazo de 1984 =================
B = vac((1000, 0, 0)); fon(B, "dia", em=1.0, y=36, w=60, h=70, z=20); caja((60, 30, .3), (0, 4, -.15), mat("#c9b9a6", .7), B, 0); caja((12, 1, 9), (0, 5.4, 4.5), mat("#3f8f6a", .7), B, .1); caja((9.6, .4, 5), (0, 4.8, 2.7), mat("#fff0c8", .4, 0, 1.1), B, .05); [caja((.3, .5, 5.2), (x, 4.7, 2.7), mat("#f4efe2", .5), B, .04) for x in (-4.8, -1.6, 1.6, 4.8)]; caja((7.4, .5, 1.9), (0, 4.6, 7.6), mat("#20254a", .4), B, .14); plano(7.0, 1.5, (0, 4.33, 7.6), matimg("x_noved", .4, .7), B); [caja((1.5, 1.6, .16), (-5.25 + k * 1.5, 4.0, 5.9), mat("#e85d4a" if k % 2 else "#fff6e4", .6), B, .05, (24, 0, 0)) for k in range(8)]; bg = grupo(B, [("fan1", -3.0, .2, 14), ("fan2", 3.0, .3, -14), ("fan3", -1.9, 2.2, 8), ("fan4", 1.9, 2.2, -8), ("jefe", 0, 2.7, 0)]); bH = Pj("uno", B, (-1.0, -.7, 0), 6); bJ = Pj("dos", B, (1.05, -.7, 0), -6, 1.02); c84 = letrero(B, "x_84", 1.7, 1.7); bcf = confeti(B, (-4.6, 4.6), (-3, 3), 90, 10); caj = [vac((0, -.3, -.2), q.mano["d"]) for q in bg]; [(caja((.8, .16, 1.0), (0, 0, 0), mat("#15161c", .3), c, .04), caja((.7, .02, .7), (0, -.09, .06), mat("#ffd23f", .3, .4), c, .02)) for c in caj]; luz("AREA", (-8, -10, 12), 1700, "#fff0d2", 6, B, (0, 1, 2)); luz("AREA", (9, -7, 8), 800, "#a9d0ff", 6, B, (0, 1, 2)); BOM = kw(11, "bombazo", -.15); fiesta(bg + [bH, bJ], T11, T12, .7)
def actB(t): [q.pon(t) for q in bg + [bH, bJ]]; pop(c84, t, kw(11, "mil", -.05), BOM, (0, -.5, 5.05), .72, 5); bcf(t, BOM, T12)
DECORADOS["B"] = (B, actB, ("#cfe6ff", .5))

# ================= G. La galaxia gigante y el final =================
G_ = vac((1200, 0, 0)); fon(G_, "x_esp", em=1.0, y=70, w=170, h=160, z=8); gg = galaxia(G_, 15, 900, cols=("#ffab3f", "#4f9dff", "#ff5fc0", "#fff3d0"), s=.13, sem=9); gg.location = (0, 30, 12); gp = vac((0, 0, 0), G_); cil(5.2, .5, (0, 1, -.25), mat("#3a4a8a", .35, .3), gp, v=64); cil(5.35, .12, (0, 1, -.1), mat("#6fe3ff", .2, 0, 5), gp, v=64); gH = Pj("pil", G_, (-1.5, -.2, 0), 12); gJ = Pj("pil2", G_, (1.5, -.1, 0), -12, 1.02); gH.voz = "H"; gJ.voz = "J"; g2 = [Pj(k, G_, (x, y, 0), g, .92) for k, x, y, g in (("fan3", -1.9, 2.4, 8), ("fan2", 1.9, 2.4, -8))]; gn, gf = nave(G_, "#e9e9ef", "#2fb58a"); c14 = letrero(G_, "x_14", 1.6, 1.6); c400 = letrero(G_, "x_400", 4.4, 1.12, "#ffd23f"); gj = juego(G_, 3.6); gc = confeti(G_, (-4.6, 4.6), (-5, 2), 100, 11); luz("AREA", (-8, -10, 10), 1500, "#ffe6c8", 5, G_, (0, 0, 2)); luz("AREA", (9, -6, 6), 950, "#6f9aff", 5, G_, (0, 0, 2)); luz("AREA", (0, 8, 10), 1100, "#b07aff", 6, G_, (0, 0, 1)); CUA = kw(12, "cuatrocientos", -.15); LT = T15 + .2
gH.poses = [(-9, "pie", 0), (CUA, "manos_arriba", .2), (T13, "susurra", 0)]; gH.emos = [(-9, "feliz", 0), (CUA, "susto", .1), (T13, "pillo", 0), (T15, "feliz", 0)]; gH.mira = [(-9, (.1, .5), 0), (T13, (.8, 0), 0), (T15, (0, .1), 0)]; gJ.poses = [(-9, "pie", 0), (CUA, "manos_arriba", .2), (T13, "cruza", 0), (T14, "cruza", 0)]; gJ.emos = [(-9, "feliz", 0), (CUA, "susto", .1), (T13, "serio", 0), (T14 + .5, "nervio", .2), (T15, "feliz", 0)]; gJ.mira = [(-9, (-.1, .5), 0), (T13, (-.6, 0), 0), (T14, (0, .2), 0), (T14 + .7, (.7, .1), .2), (T15, (0, .1), 0)]
gH.sitio = [(-9, (-1.5, -.2, 0), 0), (T15, (-2.75, .3, 0), 0)]; gJ.sitio = [(-9, (1.5, -.1, 0), 0), (T15, (2.75, .3, 0), 0)]; fiesta([gH, gJ] + g2, T15, FIN + 3, .75)
def actG(t):
    [q.pon(t) for q in [gH, gJ] + g2]; gg.rotation_euler = (R(58), R(10), t * .35); gg.scale = (.35 + .65 * out((t - T12) / 1.6),) * 3; f = t >= T15
    if not f: [setattr(q.raiz.location, "z", -60) for q in g2]
    k = t - T12; gn.location = (-9 + 5.5 * k, 8, 6.6 + .4 * math.sin(k * 3)) if t < T13 else (0, 0, -60); gn.rotation_euler = (R(6), R(-20), R(90)); pop(c14, t, T12 + .1, CUA, (1.5, .6, 6.0), 1.0, 5); pop(c400, t, CUA, T13, (0, .3, 6.0), .95, -4, True); gj(t, LT, 1e9, (0, -1.5, .05), 1.05); gc(t, LT)
DECORADOS["G"] = (G_, actG, ("#8f9cff", .32))

PLANOS = [
 (0, MEN, "A", cam((-.6, -9.8, 3.6), (0, -8.8, 4.0), (0, .4, 4.2), (0, .4, 4.4), 30, 31, 4)),
 (MEN, T1, "A", cam((1.0, -9.4, 3.2), (.2, -8.6, 3.6), (0, .2, 4.3), (0, .2, 4.4), 31, 32, 3)),
 (T1, T1 + 2.6, "C", cam((-.8, -9.0, 3.6), (0, -7.8, 3.6), (0, .4, 3.7), (0, .4, 3.8), 31, 32, 3.4)),
 (T1 + 2.6, T2, "C", cam((.5, -3.0, 4.1), (0, -2.5, 3.9), (0, .9, 3.0), (0, .9, 3.0), 30, 32, 2.6)),
 (T2, NAD, "C", cam((.8, -8.2, 2.4), (.2, -7.4, 2.7), (0, .2, 3.8), (0, .2, 4.0), 31, 32, 3)),
 (NAD, T3, "C", cam((-.8, -8.4, 3.2), (0, -7.4, 3.3), (0, .2, 3.3), (0, .2, 3.2), 31, 32, 3)),
 (T3, T4, "C", cam((-.8, -5.0, 3.1), (-1.2, -4.1, 3.1), (-1.4, -.5, 2.95), (-1.45, -.5, 3.0), 34, 36, 2)),
 (T4, T5, "C", cam((1.2, -5.0, 3.1), (1.4, -4.4, 3.1), (1.5, -.4, 3.0), (1.5, -.4, 3.05), 34, 36, 2)),
 (T5, T6, "C", cam((-1.4, -4.2, 3.0), (-1.5, -3.6, 3.0), (-1.5, -.5, 2.8), (-1.5, -.5, 2.85), 35, 37, 1.8)),
 (T6, FO, "F", cam((-2.6, -8.4, 3.4), (-.6, -8.8, 3.6), (0, .6, 2.9), (0, .6, 3.2), 31, 31, 4)),
 (FO, INV + .55, "F", cam((.8, -8.4, 3.2), (.2, -8.8, 3.4), (0, .4, 3.8), (0, .4, 3.9), 32, 32, 4)),
 (INV + .55, T7, "F", cam((-1.6, -9.4, 2.4), (.8, -9.6, 3.0), (0, 2, 3.4), (0, 2, 3.4), 30, 30, 6)),
 (T7, T8, "F", cam((1.0, -10.6, 3.4), (-.4, -9.4, 3.6), (0, 3, 3.6), (0, 3, 3.6), 29, 30, 6)),
 (T8, PAL, "L", cam((-1.0, -9.6, 3.0), (-.2, -8.0, 2.9), (0, 0, 2.9), (0, 0, 3.0), 31, 33, 4)),
 (PAL, T9, "L", cam((.8, -9.2, 2.4), (.2, -8.2, 2.7), (0, .4, 3.5), (0, .4, 3.7), 31, 32, 4)),
 (T9, FUE, "L", cam((1.0, -5.6, 3.0), (1.3, -4.9, 3.0), (1.5, -.4, 2.95), (1.6, -.4, 3.0), 33, 35, 2.2)),
 (FUE, T10, "L", cam((-.2, -8.4, 2.8), (.2, -7.8, 3.2), (.4, .6, 3.5), (.4, .8, 4.0), 32, 32, 4)),
 (T10, NO, "O", cam((-1.4, -8.6, 4.4), (-.4, -7.6, 4.2), (0, 1.6, 2.9), (0, 1.8, 3.0), 31, 32, 3)),
 (NO, T11, "O", cam((.6, -9.4, 3.2), (.1, -8.4, 3.4), (0, .8, 3.5), (0, .8, 3.7), 31, 32, 3.4)),
 (T11, BOM, "B", cam((-1.2, -9.8, 3.0), (0, -9.0, 3.2), (0, 1, 3.7), (0, 1, 3.8), 31, 32, 4)),
 (BOM, T12, "B", cam((1.0, -7.4, 2.2), (0, -9.6, 3.6), (0, .6, 3.2), (0, 1, 3.8), 31, 30, 4)),
 (T12, CUA, "G", cam((-1.0, -8.0, 2.2), (0, -9.4, 2.6), (0, 4, 4.4), (0, 4, 4.6), 29, 28, 7)),
 (CUA, T13, "G", cam((.8, -8.8, 2.4), (.1, -8.0, 2.8), (0, .6, 3.8), (0, .6, 4.0), 31, 32, 5)),
 (T13, T14, "G", cam((-.9, -5.0, 3.0), (-1.2, -4.2, 3.05), (-1.4, -.2, 2.9), (-1.45, -.2, 2.95), 34, 36, 2)),
 (T14, T15, "G", cam((1.2, -5.0, 3.0), (1.4, -4.3, 3.05), (1.5, -.1, 2.95), (1.5, -.1, 3.0), 34, 36, 2)),
 (T15, FIN + 9, "G", cam((0, -13.8, 3.0), (0, -12.6, 3.3), (0, 0, 3.0), (0, 0, 3.05), 33, 34, 4, out)),
]
