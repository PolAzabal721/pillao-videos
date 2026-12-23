# El niño de la parada. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["marcos"] = dict(ropa="#3d62a8", ropa2="#2c4a84", pant="#2b2f42", pelo="#4a2c1a", piel="#f2c79b", zap="#5a3420", corte="revuelto")
TIPO["marcos2"] = dict(ropa="#7a8f5a", ropa2="#5f7044", pant="#2b2f42", pelo="#6b5446", piel="#eebf94", zap="#5a3420", corte="revuelto", barba="#6b5446")
TIPO["nino"] = dict(ropa="#ffd23f", ropa2="#e0b020", pant="#3a4a7a", pelo="#4a2c1a", piel="#f6cda6", zap="#e23b45", corte="revuelto", capucha=1)
TIPO["ella"] = dict(ropa="#d8486a", ropa2="#b03454", pant="#2b3350", pelo="#e0a83f", piel="#f6cda6", zap="#ffffff", corte="melena", pest=1)
Z = [CORTE(i) for i in range(len(FR))]; TIR = kw(0, "niño", -.05); LLE = Z[5]; DEN = kw(5, "chica", -.2); CIE = kw(7, "cierran", -.2)

# ================= D. La parada, de noche y lloviendo =================
D_ = vac((0, 0, 0)); caja((60, 9, .3), (0, 1.6, -.15), matimg("x_acera", .25, 0, False, (8, 1.2)), D_, 0); caja((60, 12, .3), (0, 11.6, -.4), mat("#1c1f33", .18), D_, 0); caja((60, .4, .4), (0, 6.1, -.14), mat("#8a8fa8", .5), D_, .05); fon(D_, "noche", em=.95, y=34, w=56, h=74, z=26); [caja((2.6, .3, .02), (x * 6, 11.6, -.24), mat("#c9cde0", .5), D_, 0) for x in range(-4, 5)]; caja((60, 10, .4), (0, 22, -.2), mat("#2a2e48", .8), D_, 0)
for k, x in enumerate((-15, -8.6, -2, 4.8, 11.6)): caja((6.2, 4, 9 + 3 * (k % 3)), (x, 24, 4.5 + 1.5 * (k % 3)), mat(("#3a3f6a", "#4a3a62", "#30466a")[k % 3], .8), D_, .1); [caja((.8, .1, 1.0), (x + a, 21.95, 2.4 + b * 2.1), mat("#ffd98a", .4, 0, 1.8 if rn.random() < .6 else .05), D_, .03) for a in (-1.9, 0, 1.9) for b in range(4)]
mar = vac((0, 2.2, 0), D_); [caja((.18, .18, 5.6), (x, y, 2.8), mat("#2f6fd0", .3, .4), mar, .04) for x in (-3.3, 3.3) for y in (0, 1.7)]; caja((7.4, 3.0, .22), (0, .5, 5.7), mat("#2f6fd0", .3, .4), mar, .08); caja((6.6, .1, .16), (0, .6, 5.52), mat("#e8f2ff", .4, 0, 5), mar, .03); cz = bpy.data.materials.new("cristal"); cz.use_nodes = True; _b = cz.node_tree.nodes["Principled BSDF"].inputs; _b["Base Color"].default_value = lin("#bfe0ff"); _b["Roughness"].default_value = .05; _b["Alpha"].default_value = .16
caja((6.4, .06, 3.6), (0, 1.75, 3.2), cz, mar, .01); caja((4.4, 1.0, .16), (0, 1.0, 1.1), mat("#c98a4a", .5), mar, .05); [caja((.14, .8, 1.0), (x, 1.0, .5), mat("#2b2d3a", .4), mar, .03) for x in (-1.7, 1.7)]; cir = vac((3.38, .85, 3.0), mar, (0, 0, -90)); caja((1.7, .2, 3.0), (0, .06, 0), mat("#2b2d3a", .3), cir, .05); plano(1.5, 2.1, (0, -.06, .1), matimg("x_circo", .4, .9), cir); pos_ = vac((-4.1, .4, 0), D_); cil(.09, 5.4, (0, 0, 2.7), mat("#d9dce6", .3, .6), pos_); caja((1.5, .16, 1.1), (0, 0, 5.2), mat("#ffffff", .4), pos_, .08); plano(1.3, .93, (0, -.09, 5.2), matimg("x_siete", .4, 1.0), pos_)
ch = [bola(1, (rn.uniform(-6, 6), rn.uniform(-4, 5), .006), mat("#5a6aa8", .03, .2), D_, (rn.uniform(.5, 1.2), rn.uniform(.3, .6), .004)) for _ in range(9)]; gota = caja((.012, .012, .5), (0, 0, -60), mat("#bfd4ff", .3, 0, 1.0), D_, 0); llu = lluvia(D_, lambda k: caja((.012, .012, .5), (0, 0, -60), mat("#bfd4ff", .3, 0, .9), D_, 0), 170, (-7, 7), (-5.5, 9), (0, 11), 17, 0, .5)
luz("AREA", (0, 1.8, 5.4), 330, "#e8f2ff", 3.4, D_, (0, .5, 0)); luz("AREA", (-4.6, -6.4, 6.0), 470, "#ffd9b0", 3.4, D_, (0, 0, 2.2)); luz("AREA", (5.0, -5.4, 4.6), 330, "#8fa8ff", 3.4, D_, (0, 0, 2.2)); luz("AREA", (0, 7.5, 8), 420, "#7f9cff", 4, D_, (0, 0, 2.4))
def autobus(g):   # autobús: el costado mira a -Y. f(abre 0-1)
    v = vac((0, 0, -60), g); r = mat("#e2483c", .25, .1); caja((15, 3.6, 1.7), (0, 1.8, 1.25), r, v, .22, seg=4); caja((15, 3.6, .9), (0, 1.8, 5.3), r, v, .3, seg=4); caja((14.8, .3, 3.0), (0, 3.4, 3.5), mat("#3a2a30", .7), v, .02); caja((15.02, .1, .3), (0, -.02, 1.9), mat("#ffe9c0", .4), v, .03); caja((14.4, 3.2, .06), (0, 1.8, 2.12), mat("#4a4f66", .7), v, .01); caja((14.4, 3.2, .08), (0, 1.8, 4.86), mat("#fff3d6", .4, 0, 1.8), v, .01)
    for x in (-7.3, -4.7, -1.05, 1.05, 4.0, 7.3): caja((.3, .24, 2.9), (x, .06, 3.5), r, v, .06)
    [cil(.85, .5, (x, .2, .75), mat("#14151c", .7), v, (90, 0, 0)) for x in (-5, 5)]; [cil(.42, .54, (x, .18, .75), mat("#c9ced9", .2, .8), v, (90, 0, 0)) for x in (-5, 5)]; caja((3.0, .16, .8), (4.2, -.06, 5.3), mat("#14151c", .3), v, .05); plano(2.8, .62, (4.2, -.15, 5.3), matimg("x_ruta", .3, 2.0), v); caja((1.9, .1, 4.4), (0, .1, 2.8), mat("#fff0cc", .5, 0, .8), v, 0); ho = [caja((.98, .12, 4.4), (x, -.06, 2.8), mat("#b8d4f0", .06, .1), v, .03) for x in (-.5, .5)]; [caja((1.02, .14, .14), (x, -.08, z), mat("#2b2d3a", .4), h, .03) for h in ho for x, z in ((0, 2.15), (0, -2.15), (0, -.4))]; [caja((1.0, .9, .3), (x, 1.9, 2.5), mat("#3f6fd0", .8), v, .1) for x in (-6, -3.4, 2.4, 5.6)]; [caja((1.0, .24, 1.3), (x, 2.4, 3.2), mat("#3f6fd0", .8), v, .1) for x in (-6, -3.4, 2.4, 5.6)]; lz = luz("AREA", (0, -.6, 4.6), 0, "#fff0cc", 2, v, (0, -4, 0))
    def f(ab): [setattr(h.location, "x", s_ * (.5 + .98 * ab)) for h, s_ in zip(ho, (-1, 1))]; lz.data.energy = 200 * ab
    f.v = v; return f
bu = autobus(D_); dL = Pj("ella", bu.v, (2.55, 1.2, 1.75), 0, .82); dL.poses = [(-9, "pie", 0), (DEN + .5, "saluda", .4)]; dL.emos = [(-9, "feliz", 0)]; dL.mira = [(-9, (-.6, -.2), 0)]
dM = Pj("marcos", D_, (.55, .3, 0), 0); dM.voz = "H"; dN = Pj("nino", D_, (-1.15, -.1, 0), 24, .66); dN.voz = "K"; abD = letrasAB(D_, 2.1); bri = [bola(.05, (0, 0, -60), mat(rn.choice(("#fff3b0", "#ffd23f", "#bfe4ff")), .3, 0, 5), D_) for _ in range(60)]
fo = vac((0, -.36, -.1), dN.mano["d"]); caja((.95, .05, 1.15), (0, .02, .3), mat("#ffffff", .5), fo, .02); plano(.82, .82, (0, -.01, .38), matimg(P + "/foto.jpg", .5, .25) if os.path.exists(P + "/foto.jpg") else matimg("x_foto0"), fo)
foG = vac((0, 0, -60), D_); caja((2.5, .08, 3.0), (0, .05, 0), mat("#ffffff", .5), foG, .03); plano(2.2, 2.2, (0, 0, .24), matimg(P + "/foto.jpg", .5, .45) if os.path.exists(P + "/foto.jpg") else matimg("x_foto0"), foG); [caja((.3, .3, .34), (x, -.12, -1.3), mat("#f6cda6", .42), foG, .12) for x in (-.7, .7)]
dM.poses = [(-9, "movil", 0), (TIR + .5, "pie", .25), (Z[2], "explica", .2), (Z[3], "cruza", 0), (Z[5] + .3, "manos_arriba", .25), (Z[7], "explica", 0), (Z[7] + .8, "ofrece", .25), (TB, "ofrece", 0), (TB + 1.6, "apenado", .5), (TQ, "explica", 0)]; dM.emos = [(-9, "normal", 0), (TIR + .5, "nervio", .2), (Z[3], "nervio", 0), (Z[5] + .3, "susto", .1), (Z[7], "nervio", 0), (TB, "pena", 0), (TQ, "nervio", 0)]
dM.mira = [(-9, (.1, -.4), 0), (TIR + .4, (-.9, -.7), .2), (Z[5] + .25, (.3, .4), .2), (Z[7], (.7, .2), 0), (Z[7] + .8, (-.8, -.6), .25), (TB, (-.8, -.6), 0), (TQ, (0, 0), 0)]; dM.giros = [(-9, 0, 0), (TIR + .4, -28, .3), (Z[5], 150, 0), (Z[7], 30, 0), (TB, -36, 0), (TQ, 0, 0)]; duda(dM)
dN.poses = [(-9, "pie", 0), (TIR + .15, "tira", .2), (Z[1], "explica", .2), (Z[3], "apenado", 0), (Z[4], "ofrece", 0), (Z[6], "explica", 0), (Z[6] + 1.8, "apenado", .4), (TB, "saluda", 0), (TQ, "pie", 0)]; dN.emos = [(-9, "nervio", 0), (Z[3], "triste", 0), (Z[4], "nervio", 0), (Z[6], "pena", 0), (TB, "feliz", 0), (TB + .9, "triste", .4), (TQ, "pena", 0)]; dN.mira = [(-9, (.3, .8), 0), (Z[3], (0, .5), 0), (Z[3] + .5, (0, .7), .2), (Z[6], (.2, .6), 0), (TB, (.3, .7), 0)]; dN.sitio = [(-9, (-3.4, .2, 0), 0), (.2, (-1.0, -.1, 0), 1.2), (TQ, (-1.25, -.2, 0), 0)]; dN.anda = [(.2, 1.35, 6)]; dN.giros = [(-9, 60, 0), (Z[1], 24, 0), (Z[6], 14, 0), (TB, 24, 0)]
def actD(t):
    dM.pon(t); dN.pon(t); dL.pon(t); llu(t); x = pista([(-9, 26, 0), (LLE - .1, 1.2, 1.7)], t, out); bu.v.location = (x, 5.6, -.2 + .02 * math.sin(t * 30)) if LLE - .1 < t < TA or t >= TQ else (0, 0, -80); bu(su((t - LLE - 1.8) / .5) * (1 - .85 * su((t - CIE) / 1.3)) if t < TA else .8 + .15 * math.sin((t - TQ) * 3))
    ver(fo, Z[4] - .1 < t < Z[5] and False); foG.location = (0, -2.6, 3.2) if Z[4] <= t < Z[5] else (0, 0, -60); foG.rotation_euler = (R(-4), R(-4 + 2 * math.sin(t * 1.7)), R(5 * math.sin(t * 1.3)))
    if Z[4] <= t < Z[5]: dM.raiz.location.z = -60; dN.raiz.location.z = -60
    b = TB <= t < TQ; u = cl((t - TB - .7) / 1.5) if b else 0   # el niño se deshace en luces
    if b: q = 1 - su(u); dN.raiz.scale = (max(.001, .66 * q ** .5),) * 2 + (max(.001, .66 * (1 + .25 * u) * q ** .3),); dN.raiz.location.z += .8 * u; 
    for i, o in enumerate(bri):
        k = (t - TB - .5 - .022 * i) / 1.3; h = (i * 37 % 26) / 10; a = i * 2.4
        if b and 0 < k < 1: o.location = (-1.0 + math.cos(a) * (.25 + .9 * k), -.1 + math.sin(a) * (.25 + .6 * k), h + 2.6 * k * k + .3 * k); o.scale = (1.6 * (1 - k),) * 3
        else: o.location.z = -60
    abD(t, TQ, TQ + .16, 1e9, (-2.15, 1.7, 5.0), (2.15, 1.7, 5.0), TQ + .8)
    mar.location.z = -60 if t >= TQ or DEN <= t < Z[6] else 0; pos_.location.z = -60 if DEN <= t < Z[6] else 0
DECORADOS["D"] = (D_, actD, ("#5a6ac0", .3))

# ================= U. Dentro del autobús, con ella =================
U_ = vac((200, 0, 0)); plano(12, 10, (0, 1, 0), mat("#4a4f66", .5), U_, (0, 0, 0)); caja((14, .3, 2.6), (0, 3.4, 1.3), mat("#e2483c", .4), U_, .05); caja((14, .3, 2.2), (0, 3.4, 7.3), mat("#e2483c", .4), U_, .05); [caja((.5, .34, 4), (x, 3.4, 4.4), mat("#e2483c", .4), U_, .06) for x in (-5.4, -1.9, 1.9, 5.4)]; ci = plano(80, 40, (0, 9, 8), matimg("noche", .6, 1.1), U_); caja((14, 8, .3), (0, 0, 8.4), mat("#fff3d6", .5), U_, 0); [caja((5, .5, .12), (x, .8, 8.2), mat("#fff6e0", .4, 0, 5), U_, .04) for x in (-3, 3)]; [cil(.06, 8, (x, -.9, 4.2), mat("#ffd23f", .2, .6), U_) for x in (-2.7, 2.7)]
as_ = vac((0, 1.4, 0), U_); [(caja((1.9, 1.5, .5), (x, 0, .85), tela("#3f6fd0", .8, 12), as_, .2), caja((1.9, .5, 2.4), (x, .85, 2.0), tela("#3f6fd0", .8, 12), as_, .2)) for x in (-1.02, 1.02)]; uM = Pj("marcos", U_, (-.98, 1.1, .05), 10); uL = Pj("ella", U_, (.98, 1.1, .05), -10, .97); uL.poses = [(-9, "sent_explica", 0)]; uL.emos = [(-9, "feliz", 0)]; uL.mira = [(-9, (-.8, 0), 0)]; uM.poses = [(-9, "sentado", 0), (TA + .8, "sent_ofrece", .3)]; uM.emos = [(-9, "nervio", 0), (TA + .8, "feliz", .3)]; uM.mira = [(-9, (.8, 0), 0)]; hc = [corazon(U_, .2) for _ in range(5)]; gu = [bola(.03, (rn.uniform(-5, 5), 3.3, rn.uniform(2.8, 6)), mat("#d8e8ff", .05), U_, (1, .4, 1.5)) for _ in range(60)]
luz("AREA", (-3.6, -5, 6.8), 520, "#ffe6c0", 3.4, U_, (0, 1, 2.4)); luz("AREA", (4, -4, 5), 320, "#b8c8ff", 3, U_, (0, 1, 2.4)); luz("AREA", (0, 2.6, 7.8), 260, "#fff0d0", 3, U_, (0, 1, 2))
def actU(t):
    uM.pon(t); uL.pon(t); ci.location.x = 14 - (t * 7) % 28; U_.location.z = .02 * math.sin(t * 17)
    for i, o in enumerate(hc): u = (t - TA - .7 - i * .24) / 1.4; o.location = ((i - 2) * .26 + .1 * math.sin(t * 4 + i), .5, 3.9 + 1.5 * u) if 0 < u < 1 else (0, 0, -60); o.scale = (max(.01, math.sin(cl(u) * math.pi)),) * 3
DECORADOS["U"] = (U_, actU, ("#ffe0c0", .36))

# ================= F. La foto (solo para sacar foto.jpg) =================
F_ = vac((400, 0, 0)); fon(F_, "dia", em=1.0, y=30, w=60, h=70, z=20); caja((40, 40, .3), (0, 8, -.15), mat("#79b45c", .85), F_, 0); [bola(2, (x, 9, 3), tela("#4f9a4a", .9, 3), F_) for x in (-4, 4.5)]; fM = Pj("marcos2", F_, (-.8, 0, 0), 8); fL = Pj("ella", F_, (.85, 0, 0), -8, .97); fM.poses = [(-9, "abraza", 0)]; fL.poses = [(-9, "saluda", 0)]; [q.emos.append((-8, "feliz", 0)) for q in (fM, fL)]; [setattr(q, "parpadea", False) for q in (fM, fL)]; luz("AREA", (-6, -8, 9), 1300, "#fff0d2", 5, F_, (0, 0, 2.4)); luz("AREA", (6, -6, 6), 600, "#c4d8ff", 5, F_, (0, 0, 2.4)); hf = corazon(F_, .5); 
def actF(t): fM.pon(t); fL.pon(t); hf.location = (0, 1, 4.7)
DECORADOS["F"] = (F_, actF, ("#d8ecff", .5))

PLANOS = [
 (0, TIR, "D", cam((-1.4, -9.8, 3.6), (-.6, -8.6, 3.4), (0, .6, 3.1), (0, .5, 2.9), 30, 31, 3.4)),
 (TIR, Z[1], "D", cam((-1.6, -6.6, 2.9), (-1.0, -5.9, 2.7), (-.3, .1, 2.4), (-.3, .1, 2.4), 32, 33, 2.8)),
 (Z[1], Z[2], "D", cam((.4, -3.3, 2.7), (.0, -2.7, 2.6), (-1.0, -.1, 2.0), (-1.0, -.1, 2.0), 32, 36, 1.8)),
 (Z[2], Z[3], "D", cam((-.8, -3.9, 2.5), (-.5, -3.3, 2.5), (.5, .3, 3.0), (.5, .3, 3.05), 32, 35, 1.8)),
 (Z[3], Z[4], "D", cam((-.5, -3.0, 2.9), (-.8, -2.3, 2.7), (-1.0, -.1, 1.95), (-1.0, -.1, 2.0), 33, 38, 1.7)),
 (Z[4], Z[5], "D", cam((.3, -7.2, 3.3), (0, -6.3, 3.25), (0, -2.6, 3.2), (0, -2.6, 3.2), 34, 36, 2.8)),
 (Z[5], DEN, "D", cam((-2.4, -8.6, 3.4), (-1.4, -7.8, 3.4), (.4, 3, 3.3), (.4, 3, 3.3), 29, 30, 4)),
 (DEN, Z[6], "D", cam((2.4, -.6, 4.0), (3.3, 1.6, 4.0), (3.5, 6.6, 4.0), (3.7, 6.6, 4.1), 30, 34, 2.4)),
 (Z[6], Z[7], "D", cam((-.6, -3.4, 2.8), (-.9, -2.5, 2.6), (-1.0, -.1, 1.95), (-1.0, -.1, 2.0), 32, 37, 1.7)),
 (Z[7], TA, "D", cam((1.6, -8.4, 3.2), (1.0, -7.4, 3.2), (.3, 2.4, 3.1), (.3, 2.4, 3.1), 30, 31, 4)),
 (TA, TB, "U", cam((-1.0, -6.0, 3.6), (-.2, -5.2, 3.4), (0, 1.1, 3.2), (0, 1.1, 3.3), 31, 33, 2.8)),
 (TB, TQ, "D", cam((-.5, -5.6, 2.9), (-.7, -4.6, 2.9), (-.5, 0, 2.5), (-.6, 0, 2.7), 31, 32, 2.6)),
 (TQ, FIN + 9, "D", cam((.3, -7.8, 3.5), (0, -7.0, 3.4), (0, .4, 3.2), (0, .4, 3.2), 30, 31, 3)),
]
if os.environ.get("FOTO"): PLANOS = [(0, 99, "F", cam((0, -5.6, 3.1), (0, -5.6, 3.1), (0, 0, 3.0), (0, 0, 3.0), 34, 34, 5))]
