# El genio en prácticas y el medio deseo. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["leo"] = dict(ropa="#ff5f57", ropa2="#d8403c", pant="#2b3a6e", pelo="#2b1c12", piel="#c98a5e", zap="#ffffff", corte="corto", gorra="#2f7bff")
TIPO["genio"] = dict(ropa="#ffffff", ropa2="#e3e6f2", pant="#5a35c8", pelo="#ff8a3c", piel="#a78bff", zap="#5a35c8", corbata="#ffb52e", corte="revuelto", gafas2=1, sin_rubor=1)
Z = [CORTE(i) for i in range(len(FR))]; SAL = kw(0, "sale", -.12); PER = kw(0, "pero", -.12); SOL = kw(1, "solo", -.1); PAL = kw(4, "palmo", -.42); NAD = kw(6, "cuando", -.15); TUR = kw(7, "turno", -.1); ELI = kw(7, "tienes", -.12)
def lamp(p, pos, s=1.0):   # lámpara de latón inventada, con pitorro y asa
    v = vac(pos, p); v.scale = (s,) * 3; m = mat("#e8a92a", .16, .95); m2 = mat("#2fb7a0", .25, .3); cil(.34, .12, (0, 0, .06), m, v, r2=.24); bola(.5, (0, 0, .42), m, v, (1.15, .85, .62)); cil(.5, .08, (0, 0, .46), m2, v, r2=.5, bev=.03); cil(.3, .16, (0, 0, .76), m, v, r2=.12); bola(.09, (0, 0, .9), m2, v)
    [bola(.17 - k * .014, (.5 + k * .115, 0, .40 + .055 * k + .012 * k * k), m, v) for k in range(6)]; [bola(.07, (-.62 - .22 * math.sin(R(a)), 0, .46 + .24 * math.cos(R(a))), m, v) for a in range(0, 181, 15)]; return v
def estela(p, n=26, c="#ffd98a", r=.06): return [(bola(rn.choice((r * .6, r, r * 1.4)), (0, 0, -60), mat(rn.choice((c, "#c9a8ff", "#ffffff")), .3, 0, 5), p), rn.random(), rn.uniform(-1, 1), rn.uniform(-1, 1)) for _ in range(n)]

# ================= Z. La azotea de noche =================
N_ = vac((0, 0, 0)); fon(N_, "noche", em=1.0, y=36, w=66, h=88, z=24); caja((20, 14, .3), (0, 1, -.15), mat("#6b5a86", .7), N_, 0); caja((20, .5, 1.3), (0, 5.2, .65), mat("#8a6aa8", .7), N_, .08); caja((20.4, .8, .16), (0, 5.2, 1.36), mat("#c9a8e0", .6), N_, .05); [cil(.05, 5.4, (x, 4.4, 2.7), mat("#3a3050", .5), N_, bev=0) for x in (-4.4, 4.4)]; bo = [(cil(.05, .14, (-4.4 + 8.8 * k / 14, 4.35, 5.3 - 1.0 * math.sin(k / 14 * math.pi)), mat("#2b2d3a", .4), N_, bev=0), bola(.13, (-4.4 + 8.8 * k / 14, 4.35, 5.16 - 1.0 * math.sin(k / 14 * math.pi)), mat(("#ffd98a", "#ff9ad0", "#8fd8ff")[k % 3], .3, 0, 5), N_)) for k in range(15)]
planta(N_, (-3.6, 3.8, 0), 1.2); planta(N_, (3.9, 3.6, 0), 1.0); ca_ = vac((2.4, 3.9, 0), N_); caja((1.5, 1.2, 1.5), (0, 0, .75), mat("#9aa3b8", .5), ca_, .1); cil(.5, .1, (0, -.62, .8), mat("#6d7690", .4), ca_, (90, 0, 0)); mt = vac((0, -1.75, 0), N_); caja((1.7, 1.1, .16), (0, 0, 1.1), matimg("mesa", .3), mt, .05); [caja((.12, .12, 1.1), (x, y, .55), mat("#5a3822", .5), mt, .03) for x in (-.7, .7) for y in (-.4, .4)]
luz("AREA", (-5, -6.4, 7.6), 640, "#ffd9b0", 4, N_, (0, 0, 2.6)); luz("AREA", (6, -5, 6), 420, "#8f9cff", 4, N_, (0, 0, 2.6)); luz("AREA", (0, 4.6, 9), 460, "#ff9ad0", 4, N_, (0, 0, 2.4))
nL = Pj("leo", N_, (0, -.2, 0), 0); nL.voz = "H"; la = lamp(N_, (0, -1.75, 1.2), 1.15); lg = luz("POINT", (.2, -1.9, 2.4), 0, "#c08aff", .4, N_); etq = vac((-.55, -.42, .3), la); cil(.01, .3, (0, 0, 0), mat("#ffffff", .5), etq, bev=0); caja((.62, .04, .4), (0, 0, -.34), mat("#ffffff", .5), etq, .04); plano(.58, .36, (0, -.025, -.34), matimg("x_1", .5, .4), etq); chi = estela(N_, 34)
nG = Pj("genio", N_, (0, 1.2, 1.5), 0, 1.0); nG.voz = "G"; [setattr(q, "scale", (.001,) * 3) for l in "id" for q in nG.pi[l][:1]]; pg = vac((.0, -.5, .52), nG.tr); caja((.86, .05, .58), (0, 0, 0), mat("#ffffff", .4), pg, .04); plano(.82, .54, (0, -.03, 0), matimg("x_placa", .5, .3), pg); caja((.1, .05, .16), (0, 0, .34), mat("#2b2d3a", .4), pg, .02); hu = [bola(.62 - .042 * k, (0, 0, -60), mat("#8b6cf0" if k % 2 else "#a78bff", .8, 0, .25), N_) for k in range(13)]
puf = humo(N_, 18, "#c9a8ff", .42, .5); va = letrero(N_, "x_vale", 2.7, 1.38, "#ffd23f"); fi = letrero(N_, "x_fin", 2.4, 1.12, "#ffffff"); abN = letrasAB(N_, 2.1); mal_ = vac((0, 0, -60), N_); caja((1.0, .4, .7), (0, 0, 0), mat("#8a5534", .5), mal_, .08); caja((.4, .1, .16), (0, 0, .42), mat("#5a3420", .5), mal_, .04); [caja((.1, .42, .72), (x, 0, 0), mat("#d9a830", .3, .8), mal_, .02) for x in (-.3, .3)]
nL.poses = [(-9, "come", 0), (SAL + .06, "manos_arriba", .2), (Z[2], "explica", 0), (kw(2, "quiero"), "mano_i", .3), (Z[5], "ofrece", 0), (Z[7], "pie", 0), (ELI, "explica", 0), (kw(7, "siempre", -.3), "manos_arriba", .25)]; nL.emos = [(-9, "normal", 0), (SAL, "susto", .1), (Z[2], "nervio", 0), (kw(2, "quiero"), "feliz", .2), (Z[5], "enfado", 0), (Z[7], "normal", 0), (ELI, "nervio", 0), (kw(7, "siempre", -.3), "susto", .15)]; nL.mira = [(-9, (0, -.6), 0), (SAL, (0, .8), .15), (Z[2], (0, 0), 0), (Z[7], (.5, .3), 0), (ELI, (0, 0), 0)]; duda(nL)
nG.poses = [(-9, "triunfo", 0), (PER, "saluda", .3), (Z[1], "manos_arriba", 0), (kw(1, "primer"), "explica", .3), (SOL, "ofrece", 0), (Z[3], "triunfo", .16), (Z[6], "triunfo", 0), (Z[6] + .7, "explica", .3), (Z[7], "movil", 0), (TUR + .1, "saluda", .3)]; nG.emos = [(-9, "feliz", 0), (PER, "nervio", .2), (Z[1], "feliz", 0), (SOL + .9, "nervio", .3), (Z[3], "feliz", 0), (Z[7], "susto", 0), (TUR + .1, "feliz", .2)]; nG.mira = [(-9, (0, 0), 0), (PER, (.6, 0), .3), (Z[1], (0, 0), 0), (SOL + .9, (-.7, .1), .2), (Z[3], (0, 0), 0), (Z[7], (-.6, -.2), 0), (TUR + .1, (0, 0), .2)]
def actN(t):
    nL.pon(t); fro = t < SAL; q = t >= TQ; G = SAL + .1 <= t < Z[2] or Z[3] <= t < Z[4] or Z[6] <= t < ELI
    if fro: nL.b["d"][0].rotation_euler[1] += R(12 * math.sin(t * 15)); la.rotation_euler = (0, R(4 * math.sin(t * 15)), R(3 * math.sin(t * 30)))
    else: la.rotation_euler = (0, 0, 0)
    solo = PER <= t < Z[2] or Z[3] <= t < Z[4] or Z[6] <= t < Z[7]; nL.raiz.location.z += -80 if solo else 0
    if fro: nL.raiz.location = (0, -.35, 0)
    elif SAL <= t < PER: nL.raiz.location = (-1.15, -.6, 0)
    elif Z[7] <= t < ELI: nL.raiz.location = (-1.25, -.7, 0)
    m = t < Z[2] or Z[3] <= t < Z[4] or Z[6] <= t < ELI; mt.location = (0 if fro else 1.0 if not solo else .2, -1.75 if fro else -.2, 0 if m else -80); la.location = (mt.location.x - .5 * (not fro), mt.location.y, 1.2 if m else -60); lg.location.x = la.location.x + .8; lg.data.energy = 14 + 160 * su((t - SAL + 1.4) / 1.4) if t < SAL + .5 else 60 if G else 0
    k = cl((t - SAL - .1) / .4) if t < Z[1] else 1; nG.pon(t); by = nG.raiz.location; x0 = 1.0 if not solo else .2; giro_ = 0
    if G:
        z = 1.35 + .14 * math.sin(t * 2.2); x = x0 + .10 * math.sin(t * 1.3); sal = back(k); u2 = cl((t - TUR - .55) / .45) if Z[7] <= t < ELI else 0; e = max(.01, sal * (1 - u2)); nG.raiz.location = (x, 1.0, .1 + (z + .1) * sal - 1.0 * u2); nG.raiz.scale = (e,) * 3; nG.raiz.rotation_euler = (0, R(3 * math.sin(t * 1.7)), nG.raiz.rotation_euler[2] + R(720 * u2 * u2)); a = Vector((la.location.x + 1.15 * 1.1, la.location.y, 1.2 + 1.15 * .95)); b = Vector((x, 1.0, nG.raiz.location.z + .74 * e))
        for i, o in enumerate(hu): w = i / 12; p_ = b.lerp(a, w); o.location = (p_.x + .34 * math.sin(w * 6.3 + t * 3) * math.sin(w * math.pi), p_.y, p_.z - .5 * math.sin(w * math.pi) * .6); o.scale = (max(.01, e * (1 + .05 * math.sin(t * 5 + i))),) * 3
    else: nG.raiz.location.z = -80; [setattr(o.location, "z", -60) for o in hu]
    for o, a, b, c in chi:
        u = (t * .8 + a) % 1; on = t < PER or Z[3] <= t < Z[4]; o.location = ((la.location.x + .9 + b * (.3 + 1.3 * u), la.location.y + c * .5, 1.9 + 2.6 * u) if Z[3] > t else (b * 2.6, c * 1.5, .6 + 5.6 * u)) if on else (0, 0, -60); o.scale = (max(.01, math.sin(u * math.pi)),) * 3
    puf(t, SAL if t < Z[3] else TUR + .75, (1.0, .6, 2.6) if t < Z[3] else (1.0, .6, 2.0), 2.2, .8); pop(va, t, SOL + .5, Z[2], (.3, .2, 6.75), .86, -6, True); pop(fi, t, TUR, ELI, (-.1, -.4, 5.75), .8, -5, True); mal_.location = (1.95, .4, nG.raiz.location.z + 1.2) if TUR > t >= Z[7] or (t >= Z[7] and t < TUR + .55) else (0, 0, -60)
    abN(t, TQ, TQ + .16, 1e9, (-2.05, 2.0, 5.3), (2.05, 2.0, 5.3), TQ + .8)
DECORADOS["N"] = (N_, actN, ("#8f86e8", .34))

# ================= C. La calle: volando a un palmo =================
C_ = vac((300, 0, 0)); fon(C_, "dia", em=1.05, y=40, w=76, h=94, z=30); caja((90, 6.4, .3), (0, -.4, -.15), mat("#d9cfc0", .8), C_, 0); caja((90, .3, .34), (0, 2.9, .02), mat("#f2ede2", .6), C_, .04); caja((90, 14, .3), (0, 10, -.2), mat("#5a6078", .8), C_, 0); cs = vac((0, 0, 0), C_); los = [caja((.06, 6.3, .02), (x * 2.4, -.4, .005), mat("#b9ae9c", .8), cs, 0) for x in range(-14, 15)]
for k in range(-4, 5): h = 6 + (k * 37 % 5); q = vac((k * 6.6, 13, 0), cs); caja((5.8, 4, h), (0, 0, h / 2), mat(("#f2b48a", "#8fc7d8", "#f0d27a", "#c9a0d8", "#9fd0a0")[k % 5], .8), q, .1); [caja((1.0, .1, 1.3), (a, -2.02, 2.6 + b * 2.1), mat("#5f7fa8", .15), q, .04) for a in (-1.7, 0, 1.7) for b in range(int(h // 2.1) - 1)]; caja((5.2, .5, .5), (0, -2.2, 1.9), tela(("#e85d4a", "#3fa7ff", "#4dba7a")[k % 3], .8, 10), q, .08, (24, 0, 0))
fa = [vac((k * 7.2, 3.4, 0), cs) for k in range(-3, 4)]; [(cil(.09, 5.4, (0, 0, 2.7), mat("#2b3a4a", .4, .4), q), bola(.3, (0, 0, 5.5), mat("#fff1c8", .3, 0, 1.5), q)) for q in fa]
luz("AREA", (-6, -8, 9), 1250, "#fff0d2", 5, C_, (0, 0, 1.6)); luz("AREA", (7, -7, 6), 560, "#bfe0ff", 5, C_, (0, 0, 1.6)); luz("AREA", (0, 6, 9), 620, "#ffe6c0", 5, C_, (0, 0, 1.6))
cL = Pj("leo", C_, (0, 0, 0), 0); cL.poses = [(-9, "super", 0), (NAD, "triunfo", 0), (TA, "super", 0)]; cL.emos = [(-9, "feliz", 0), (PAL + .5, "serio", .3), (Z[6], "feliz", 0), (TA, "feliz", 0)]; cL.mira = [(-9, (0, .4), 0), (PAL + .6, (.9, -.1), .3), (Z[6], (0, 0), 0)]; som = cil(.9, .01, (0, 0, -60), mat("#8f8676", .9), C_, bev=0); est = [caja((.05, rn.uniform(1.4, 3), .05), (0, 0, -60), mat("#ffffff", .3, 0, 1.6), C_, 0) for _ in range(26)]; esq = [(rn.uniform(-2.8, 2.8), rn.uniform(-1, 3), rn.uniform(.8, 6), rn.random()) for _ in est]
car = vac((0, 0, -60), C_); bola(.34, (0, .25, .5), mat("#e0803c", .35), car, (.72, 1, 1)); [bola(.2 - k * .05, (.1 * (k > 0), .25 + .02 * k, .52 + .02 * k), mat("#a8542a" if k % 2 == 0 else "#ffb56a", .35), car, (1.3, 1, 1)) for k in range(3)]; caja((.34, 1.3, .2), (0, 0, .12), mat("#ffe08a", .4), car, .09); bola(.19, (0, -.62, .26), mat("#ffe08a", .4), car, (1, 1, 1.3)); [(cil(.025, .42, (x * .1, -.68, .62), mat("#ffe08a", .4), car, bev=0), bola(.1, (x * .1, -.7, .86), mat("#ffffff", .2), car), bola(.05, (x * .1, -.79, .86), mat("#15151b", .2), car)) for x in (-1, 1)]; ma_ = [caja((.03, .5, .03), (x, .9 + .3 * k, .3 + .2 * k), mat("#ffffff", .4, 0, 1), car, 0) for x in (-.3, .3) for k in range(2)]
gt = Gato(C_, (0, 0, -60), 0, .92); gt.ojo = [(-9, .55, 0)]; cm = letrero(C_, "x_palmo", 1.3, .55, "#ffffff"); reg = vac((0, 0, -60), C_); caja((.09, .09, .5), (0, 0, .25), mat("#ff4a5a", .4, 0, .4), reg, .02); [caja((.3, .09, .05), (0, 0, z), mat("#ff4a5a", .4, 0, .4), reg, .01) for z in (0, .5)]
pub = [Pj(k, C_, (x, y, 0), g, .92) for k, x, y, g in (("fan2", -1.75, .5, 48), ("fan3", 1.75, .5, -48), ("fan1", -1.3, 2.4, 20), ("fan4", 1.3, 2.4, -20))]; NOM = NAD + .62; VUE = kw(6, "mira", .02)
for i, q in enumerate(pub): q.poses = [(-9, ("senala", "saluda")[i % 2], 0), (NAD + .2, "pie", .25)]; q.emos = [(-9, "feliz", 0)]; q.giros = [(-9, q.giro, 0), (NAD + .22 + .05 * i, q.giro + (180 if q.giro < 0 else -180), .38)] + ([(VUE, q.giro, .3)] if i == 1 else [])
gp = humo(C_, 14, "#ffffff", .3, .3); gp2 = humo(C_, 14, "#ffffff", .3, .3); GY = 46
def actC(t):
    v = t < Z[5] or t >= TA; cL.pon(t); ini = Z[4] if t < Z[5] else TA; k = t - ini; av = k * (6 if t < PAL else 2.0) if v else 0; cs.location = (-(av * .72) % 7.2 - 3.6 if v else 0, 0, 0); hero = t < PAL
    for q in pub: q.pon(t); q.raiz.location.z += -80 if v else 0
    if v:
        z = 3.0 if hero else 1.02; bob = .10 * math.sin(t * 3.1); gi = 24 if hero else GY; f = Vector((math.sin(R(gi)), -math.cos(R(gi)), 0)); cL.raiz.rotation_euler = (R(58 if hero else 84), R(5 * math.sin(t * 2)), R(gi)); cL.raiz.location = Vector((0, 0, z + bob)) - f * (2.0 if not hero else 1.7); cL.cab.rotation_euler = (0, 0, 0)
        if not hero: cL.tr.rotation_euler[0] = R(4); cL.cu.rotation_euler[0] += R(-16)
        som.location = (0, 0, .012) if not hero else (0, 0, -60); som.scale = (1.5, .7, 1); som.rotation_euler = (0, 0, R(gi - 90))
        for o, (a, b, c, h) in zip(est, esq): u = (t * 2.2 + h) % 1; o.location = (a - f.x * (8 * u - 4), b + 1 - f.y * (8 * u - 4), c) if hero else (0, 0, -60); o.rotation_euler = (0, 0, R(gi))
        A = t >= TA; k2 = t - PAL; car.location = (-1.9 + 1.55 * k2 * .9, -1.7 - .45 * k2, 0) if not hero and not A else (0, 0, -60); car.rotation_euler = (0, 0, R(66)); car.scale = (1.15,) * 3
        gt.pon(t); gt.raiz.location = (-.25 * f.x, -.25 * f.y, 1.02 + bob + .46) if A else (0, 0, -60); gt.raiz.rotation_euler = (0, 0, R(gi - 14)); pop(cm, t, TA + .5, TB, (1.5, -1.2, 3.05), .85, 4); reg.location = (1.0, -1.35, 0) if A and t > TA + .4 else (0, 0, -60); reg.scale = (1.2,) * 3
    else:
        inv = NOM + .06 <= t < VUE + .22; cL.raiz.location = (0, -.2, -80 if inv else cL.raiz.location.z); [setattr(o.location, "z", -60) for o in (som, car, gt.raiz, cm, reg)]; [setattr(o.location, "z", -60) for o in est]; gp(t, NOM, (0, -.2, 2.2), 1.5, .6); gp2(t, VUE + .18, (0, -.2, 2.2), 1.5, .6)
    if v: gp(-1, 0, (0, 0, 0)); gp2(-1, 0, (0, 0, 0))
DECORADOS["C"] = (C_, actC, ("#dff0ff", .55))

# ================= B. En casa, invisible y sin que nadie lo vea =================
B_ = hab(700, "#d8607a", "suelo_claro", 12, 9, 17, "#fff1dc", luces=dict(e=(420, 330, 260), c=("#ffe0c0", "#b4a0ff", "#ffd0a0"))); sofa(B_, (0, 2.6, 0), 0, "#3a8fd8", 4.0); cuadro(B_, (-2.7, 4.36, 6.2), "c_robot", 1.5, 2.1); cuadro(B_, (2.7, 4.36, 6.2), "c_nave", 1.5, 2.1); planta(B_, (-3.9, 3.0, 0), 1.4); lampara(B_, (3.9, 3.0, 0), e=70); caja((4.6, 3.6, .05), (0, .2, .03), tela("#ffd98a", .9, 8), B_, .01)
bL = Pj("leo", B_, (0, 0, 0), 0); bL.poses = [(TB + .32 * k, ("triunfo", "manos_arriba", "mano_i", "saluda")[k % 4], .24) for k in range(9)]; bL.emos = [(-9, "feliz", 0)]; bL.salta = [(TB + .05 + .5 * k, .34, .4) for k in range(6)]; bL.giros = [(-9, 0, 0)]
_g = [o for o in bL.cab.children if o.data and o.data.materials and o.data.materials[0].name == str((TIPO["leo"]["gorra"], .55, 0, 0))]; gor = vac((0, 0, 0), bL.cab); bL_q = [o for o in bL.raiz.children_recursive if o.type == "MESH" and o not in _g and not (o.data.materials and o.data.materials[0] is bL.k.get("_z"))]; zz = [bL.pi[l][1].children[k] for l in "id" for k in (1, 2)]; gu = [bL.mano[l].children[k] for l in "id" for k in (0, 1)]
for o in bL_q:
    if o not in zz: o.scale = (.001,) * 3
notas = [(vac((0, 0, -60), B_), rn.random(), rn.uniform(-1, 1)) for _ in range(9)]; [(bola(.13, (0, 0, 0), mat(COLC[i % 7], .3, 0, .6), q[0], (1.2, .6, .9)), cil(.028, .6, (.13, 0, .3), mat(COLC[i % 7], .3, 0, .6), q[0], bev=0), caja((.24, .05, .1), (.23, 0, .56), mat(COLC[i % 7], .3, 0, .6), q[0], .02, (0, 24, 0))) for i, q in enumerate(notas)]
def actB(t):
    bL.pon(t); bL.raiz.location.x = .5 * math.sin((t - TB) * 4.2); bL.raiz.rotation_euler[2] += R(24 * math.sin((t - TB) * 4.2))
    for q, a, b in notas: u = (t * .55 + a) % 1; q.location = (b * 2.3 + .2 * math.sin(t * 3 + a * 9), .6, 1.2 + 4.0 * u); q.scale = (max(.01, 1.5 * math.sin(u * math.pi)),) * 3; q.rotation_euler = (0, R(16 * math.sin(t * 4 + a * 9)), 0)
DECORADOS["B"] = (B_, actB, ("#ffd9e4", .4))

PLANOS = [
 (0, SAL, "N", cam((.5, -5.9, 3.6), (.2, -4.6, 3.3), (0, -.7, 2.8), (.1, -.9, 2.5), 33, 35, 2.4)),
 (SAL, PER, "N", cam((.2, -8.2, 3.4), (0, -7.6, 3.6), (.05, 0, 3.4), (.05, 0, 3.7), 29, 30, 5)),
 (PER, Z[1], "N", cam((-.3, -3.4, 4.0), (.0, -2.6, 4.1), (.25, 1, 4.1), (.25, 1, 4.1), 33, 34, 3)),
 (Z[1], SOL, "N", cam((-.8, -4.2, 4.3), (-.3, -3.6, 4.4), (.2, 1, 4.35), (.2, 1, 4.4), 32, 34, 2.8)),
 (SOL, Z[2], "N", cam((.9, -6.2, 4.4), (.5, -5.6, 4.5), (.3, .8, 4.75), (.3, .8, 4.85), 32, 33, 4)),
 (Z[2], Z[3], "N", cam((.7, -5.0, 3.2), (.2, -4.2, 3.2), (0, -.2, 3.15), (0, -.2, 3.2), 33, 35, 2.2)),
 (Z[3], Z[4], "N", cam((0, -4.4, 3.8), (0, -3.4, 4.2), (.2, 1, 4.3), (.2, 1, 4.4), 28, 30, 3)),
 (Z[4], PAL, "C", cam((1.5, -7.0, 1.8), (1.1, -5.8, 1.9), (.1, -.6, 3.6), (.2, -.6, 3.7), 29, 31, 4)),
 (PAL, Z[5], "C", cam((-.3, -8.8, 2.0), (.2, -8.2, 1.9), (-.1, -.2, 1.6), (.1, -.2, 1.6), 30, 31, 6)),
 (Z[5], Z[6], "N", cam((-.6, -4.6, 3.3), (-.2, -4.0, 3.2), (0, -.2, 3.2), (0, -.2, 3.2), 33, 35, 2.2)),
 (Z[6], NAD, "N", cam((.8, -4.2, 4.4), (.4, -3.4, 4.4), (.2, 1, 4.35), (.2, 1, 4.4), 32, 34, 2.8)),
 (NAD, Z[7], "C", cam((.3, -8.4, 3.8), (0, -7.4, 3.6), (0, .6, 2.6), (0, .6, 2.6), 31, 32, 6)),
 (Z[7], ELI, "N", cam((-.4, -7.8, 3.6), (0, -7.2, 3.6), (0, .2, 3.5), (0, .2, 3.6), 30, 31, 4)),
 (ELI, TA, "N", cam((.4, -5.0, 3.4), (.05, -3.7, 3.3), (0, -.2, 3.15), (0, -.2, 3.2), 33, 36, 2.2)),
 (TA, TB, "C", cam((.8, -8.4, 2.5), (.3, -7.8, 2.3), (.2, -.2, 1.9), (.2, -.2, 1.9), 30, 31, 6)),
 (TB, TQ, "B", cam((-.6, -7.6, 3.4), (.3, -7.0, 3.3), (0, 0, 2.7), (0, 0, 2.7), 31, 32, 5)),
 (TQ, FIN + 9, "N", cam((.3, -7.6, 3.6), (0, -6.9, 3.5), (0, -.1, 3.4), (0, -.1, 3.4), 30, 31, 3.4)),
]
