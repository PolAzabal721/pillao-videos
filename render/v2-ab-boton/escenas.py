# Mil euros por pulsar, un recuerdo menos. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["bruno"] = dict(ropa="#3fae6a", ropa2="#2f8a52", pant="#2b3350", pelo="#5a3a22", piel="#f2c79b", zap="#ffffff", corte="lado", capucha=1)
TIPO["chica"] = dict(ropa="#ffd23f", ropa2="#e0b020", pant="#3f5fa8", pelo="#c9482a", piel="#f6cda6", zap="#ffffff", corte="melena", pest=1)
Z = [CORTE(i) for i in range(len(FR))]; GAN = kw(0, "ganas", -.45); OLV = kw(0, "olvidas", -.05); PU1 = kw(1, "pulsa", .0); NOS = kw(1, "sabe", -.3); DIEZ = kw(3, "diez", -.1); CIEN = kw(3, "cien", -.05); TRE = kw(3, "trescientas", -.05)
PULS = [GAN, PU1] + [DIEZ + k * .22 for k in range(int((Z[4] - DIEZ) / .22))]
def pulsado(t): return max([0] + [math.sin((t - q) / .2 * math.pi) for q in PULS if q <= t < q + .2] + ([1] if TA + .9 <= t < TB else []))

# ================= S. El salón y la pared de recuerdos =================
S_ = hab(0, "#d98a5f", "suelo_osc", 13, 10, 17, "#fff1dc", luces=dict(e=(540, 370, 300), c=("#ffe3bd", "#b9c8ff", "#ffb4c8")))
mk = vac((0, 4.8, 6.0), S_); FO = []
for k, (x, z, n, w) in enumerate(((0, .1, "x_f0", 1.7), (-2.15, .9, "x_f1", 1.3), (2.15, .8, "x_f2", 1.3), (-2.2, -.85, "x_f3", 1.3), (2.2, -.9, "x_f4", 1.3), (-3.9, .1, "x_f5", 1.25), (3.95, 0, "x_f3", 1.2))):
    v = vac((x, 0, z), mk, (0, (k * 37) % 7 - 3, 0)); caja((w + .24, .14, w + .24), (0, .05, 0), mat("#7a4a2a" if k % 2 else "#e0b45a", .4, .2), v, .05); a = plano(w, w, (0, -.03, 0), matimg(n, .4, .25), v); b = plano(w, w, (0, -.028, 0), matimg("x_vacia", .6, .12), v); FO.append((v, a, b))
ORD = [4, 5, 1, 3, 2, 6, 0]; CUA = [NOS, DIEZ + .15, DIEZ + .5, CIEN, CIEN + .4, TRE - .1, TRE + .35]
ma = vac((0, -1.2, 0), S_); caja((3.6, 1.7, .2), (0, 0, 1.12), matimg("mesa", .3), ma, .07); [cil(.1, 1.1, (x, y, .55), mat("#5a3420", .5), ma) for x in (-1.5, 1.5) for y in (-.6, .6)]; bo = boton(S_, (.34, -1.2, 1.22), .92); sofa(S_, (0, 2.6, 0), 0, "#4a6fd0", 4.4); lampara(S_, (-4.9, 3.2, 0), "#ffb866", 90); planta(S_, (5.0, 3.6, 0), 1.6)
pS = puerta(S_, (5.0, 4.8, -40), 2.2, 4.6, "#8a5534"); sB = Pj("bruno", S_, (-.36, .2, 0), 0); sB.voz = "H"; sC = Pj("chica", S_, (2.7, .3, 0), -24, .97); sC.voz = "L"; m1 = letrero(S_, "x_mil", 2.0, .73, "#ffffff"); nota = letrero(S_, "x_nota", 2.3, 1.79, "#e8d79a", .5); abS = letrasAB(S_, 2.1)
bi = lluvia(S_, lambda k: billete(S_), 90, (-4.6, 4.6), (-3.4, 4), (0, 10), 5.2, 4.5); mon = [fajo(S_, (rn.choice((-1, 1)) * rn.uniform(1.6, 4.8), rn.uniform(-.6, 3.6), 0), (0, 0, rn.uniform(0, 180)), rn.uniform(.9, 1.3)) for _ in range(120)]; [m.__setitem__("k", i) for i, m in enumerate(mon)]
for i, m in enumerate(mon): m["h"] = .12 + .23 * (i // 26) * max(0, 1 - abs(abs(m.location.x) - 3.2) / 2.6)
sal = [billete(S_) for _ in range(10)]
sB.poses = [(-9, "pie", 0), (GAN - .3, "pulsa", .18), (GAN + .35, "manos_arriba", .2), (OLV + .1, "explica", .3), (PU1 - .3, "pulsa", .18), (PU1 + .4, "pie", .3), (NOS + .1, "explica", .2), (Z[2], "saluda", .2), (Z[2] + .8, "cruza", .3), (Z[3], "pulsa", .15), (Z[4], "triunfo", 0), (Z[4] + 1.2, "pie", .3), (Z[6], "explica", .2), (Z[7], "ofrece", 0), (TA, "manos_arriba", 0), (TA + .65, "pulsa", .16), (TQ, "explica", 0)]
sB.emos = [(-9, "pillo", 0), (GAN + .1, "feliz", .1), (OLV + .1, "nervio", .2), (PU1, "feliz", .1), (NOS + .1, "nervio", .15), (Z[2], "pillo", .1), (Z[3], "feliz", 0), (TRE, "fijo", .2), (Z[4], "feliz", 0), (Z[4] + 1.2, "normal", .2), (Z[6], "nervio", .1), (Z[7], "susto", 0), (TA, "nervio", 0), (TQ, "nervio", 0)]
sB.mira = [(-9, (0, -.7), 0), (GAN + .3, (0, .4), .15), (OLV + .1, (-.5, .5), .2), (PU1 - .3, (0, -.7), .15), (NOS + .1, (.7, .6), .2), (Z[2], (0, 0), .1), (Z[3], (0, -.6), 0), (Z[4], (0, .3), 0), (Z[4] + 1.2, (.9, 0), .2), (Z[6], (.9, 0), 0), (Z[7], (0, -.5), 0), (TA, (0, -.6), 0)]; sB.salta = [(TRE + .2 + k * .5, .3, .3) for k in range(1)] + [(Z[4] + .1, .5, .4), (Z[4] + .65, .5, .4)]; sB.giros = [(-9, 0, 0), (Z[4] + 1.2, 26, .3), (Z[7], 0, 0), (TQ, 0, 0)]; duda(sB)
ENT = kw(4, "entra", -.35); sC.sitio = [(-9, (6.2, .8, 0), 0), (ENT, (2.0, .2, 0), 1.0)]; sC.anda = [(ENT, ENT + .95, 5)]; sC.giros = [(-9, -80, 0), (ENT + .9, -30, .3)]; sC.poses = [(-9, "pie", 0), (Z[5], "ofrece", .3), (Z[6] + 1.0, "susurra", .3), (Z[6] + 1.7, "apenado", .5)]; sC.emos = [(-9, "feliz", 0), (Z[6] + .55, "susto", .1), (Z[6] + 1.3, "pena", .4)]; sC.mira = [(-9, (-.3, 0), 0), (Z[6] + 1.7, (0, -.6), .5)]
def actS(t):
    POSE["pulsa"]["bd"] = (96 - 22 * pulsado(t), -4, 6); bo.lz.data.energy = 6 + 16 * pulsado(t)
    sB.pon(t); sC.pon(t); bo(pulsado(t)); bo.lz.data.energy = 6 + 16 * pulsado(t); fin = t >= Z[4]; bi(t, CIEN - .2 <= t < Z[5] or TA + .9 <= t < TB); nm = 0 if t < DIEZ else 120 * su((t - DIEZ) / (Z[4] - DIEZ)); [setattr(m.location, "z", (m["h"] if m["k"] < nm else -60)) for m in mon]
    for (v, a, b), q in zip([FO[i] for i in ORD], CUA):
        on = t < q or (TA + 1.0 < t < TB and math.sin(t * 23 + q) > 0); a.location.y = -.03 if on else .2; u = cl((t - q) / .3); v.scale = (1 + .14 * math.sin(u * math.pi),) * 3 if 0 < u < 1 else (1, 1, 1)
    for i, o in enumerate(sal):
        q = max([p for p in PULS if p <= t] or [-9]); k = t - q - .03 * i
        if 0 < k < .9: a = (i % 5) * .5 + .9; a = a if i % 2 else -a; o.location = (.34 + a * (.55 + k * 1.3), -.9 + .5 * k, 2.0 + (6.5 + i % 3) * k - 9 * k * k); o.rotation_euler = (t * 9 + i, t * 7, i)
        else: o.location.z = -60
    pop(m1, t, GAN + .08, OLV - .05, (0, .9, 5.3), 1.0, -5, True) if t < Z[1] else pop(m1, t, PU1 + .1, NOS - .1, (0, .9, 5.3), 1.0, 4, True); pop(nota, t, Z[7] + .35, TA, (0, -1.9, 3.0), .9, -3)
    abS(t, TQ, TQ + .16, 1e9, (-2.05, 2.0, 5.25), (2.05, 2.0, 5.25), TQ + .8); [setattr(q.raiz.location, "z", q.raiz.location.z - (60 if (t < ENT or t >= Z[7]) else 0)) for q in (sC,)]
DECORADOS["S"] = (S_, actS, ("#ffd9c0", .34))

# ================= O. Conocerla otra vez: un banco al atardecer =================
O_ = vac((200, 0, 0)); fon(O_, "x_ocaso", em=1.0, y=44, w=60, h=80, z=24); caja((60, 50, .3), (0, 14, -.15), mat("#8a9a5a", .85), O_, 0); caja((60, 3.6, .06), (0, -1.2, .02), mat("#d9b48a", .8), O_, 0)
ba = vac((0, 1.6, 0), O_); [caja((5.2, .32, .12), (0, -.36 + .36 * k, 1.05), mat("#a5653a", .5), ba, .04) for k in range(3)]; [caja((5.2, .1, .3), (0, .56, 1.5 + .38 * k), mat("#a5653a", .5), ba, .04) for k in range(3)]; [caja((.14, 1.2, 1.1), (x, .1, .5), mat("#2b2d3a", .4, .5), ba, .04) for x in (-2.2, 2.2)]
[(cil(.36, 3, (x, y, 1.5), mat("#6b4428", .7), O_), bola(2.0, (x, y, 4.6), tela("#c96a3a", .9, 3), O_), bola(1.4, (x + 1.1, y - .4, 3.8), tela("#e08a45", .9, 3), O_)) for x, y in ((-6.6, 6), (6.8, 7.5), (-9, 13), (9, 14))]; hj = lluvia(O_, lambda k: caja((.2, .02, .16), (0, 0, -60), mat(rn.choice(("#e8703a", "#ffb03f", "#d9482f")), .6), O_, .008, seg=1), 34, (-5, 5), (-4, 4), (0, 8), 1.3, 2.4, 1.6)
oB = Pj("bruno", O_, (-1.05, 1.0, .1), 16); oC = Pj("chica", O_, (1.05, 1.0, .1), -16, .97); et = vac((0, -.46, .9), oB.tr); caja((.86, .04, .5), (0, 0, 0), mat("#ffffff", .5), et, .02); plano(.8, .46, (0, -.03, 0), matimg("x_hola", .5), et)
oB.poses = [(-9, "sent_ofrece", 0), (TB + .9, "sent_mano", .3)]; oB.emos = [(-9, "nervio", 0), (TB + .8, "feliz", .3)]; oB.mira = [(-9, (.8, 0), 0)]; oC.poses = [(-9, "sentado", 0), (TB + 1.1, "sent_explica", .3)]; oC.emos = [(-9, "normal", 0), (TB + 1.0, "feliz", .3)]; oC.mira = [(-9, (-.8, 0), 0)]; cor = [corazon(O_, .26) for _ in range(5)]
def actO(t):
    oB.pon(t); oC.pon(t); hj(t)
    for i, o in enumerate(cor): u = (t - TB - 1.2 - i * .22) / 1.5; o.location = ((i - 2) * .3 + .15 * math.sin(t * 4 + i), .6, 3.6 + 2.0 * u) if 0 < u < 1 else (0, 0, -60); o.scale = (max(.01, math.sin(cl(u) * math.pi)),) * 3
DECORADOS["O"] = (O_, actO, ("#ffc09a", .5)); luz("AREA", (-6, -8, 8), 1000, "#ffd8b0", 5, O_, (0, 1, 2.4)); luz("AREA", (7, -5, 6), 420, "#c8a8ff", 5, O_, (0, 1, 2.4)); luz("AREA", (0, 9, 7), 1300, "#ff9a5a", 5, O_, (0, 1, 2.6))

PLANOS = [
 (0, GAN - .1, "S", cam((1.6, -5.0, 3.9), (1.0, -4.2, 3.4), (0, -.5, 2.5), (0, -.6, 2.35), 31, 33, 2.4)),
 (GAN - .1, OLV, "S", cam((-.6, -6.6, 3.7), (-.2, -7.4, 3.9), (0, .2, 3.4), (0, .4, 3.7), 32, 31, 3)),
 (OLV, Z[1], "S", cam((.5, -5.4, 3.7), (.2, -4.8, 3.9), (-.1, 1.4, 3.7), (-.1, 2.4, 4.3), 31, 31, 3.4)),
 (Z[1], NOS - .05, "S", cam((-1.7, -4.6, 3.6), (-1.1, -4.0, 3.3), (-.1, -.5, 2.5), (-.1, -.5, 2.45), 31, 33, 2.4)),
 (NOS - .05, Z[2], "S", cam((.6, -.6, 5.0), (1.2, .4, 5.1), (2.0, 4.8, 5.1), (2.15, 4.8, 5.1), 32, 34, 3)),
 (Z[2], Z[3], "S", cam((-.4, -3.6, 3.3), (-.1, -2.9, 3.2), (0, .5, 3.05), (0, .5, 3.1), 33, 36, 1.8)),
 (Z[3], CIEN, "S", cam((1.7, -4.6, 3.0), (1.2, -4.0, 2.9), (0, -.6, 2.4), (0, -.6, 2.4), 31, 33, 2.4)),
 (CIEN, TRE, "S", cam((1.0, -6.4, 4.8), (.4, -6.0, 4.9), (0, 2.4, 4.6), (0, 2.6, 4.8), 31, 31, 4)),
 (TRE, Z[4], "S", cam((0, -4.8, 3.3), (-.2, -3.4, 3.2), (-.2, .2, 2.9), (-.3, .2, 3.0), 32, 35, 2)),
 (Z[4], ENT - .1, "S", cam((-1.0, -8.8, 4.2), (-.4, -8.0, 4.0), (0, .8, 3.3), (0, .8, 3.3), 31, 32, 4)),
 (ENT - .1, Z[5], "S", cam((-.4, -7.6, 3.6), (.4, -7.0, 3.5), (1.0, .6, 3.0), (1.1, .5, 3.0), 31, 32, 3.4)),
 (Z[5], Z[6], "S", cam((1.4, -4.2, 3.2), (1.6, -3.4, 3.1), (2.0, .2, 2.95), (2.0, .2, 3.0), 33, 36, 1.8)),
 (Z[6], Z[6] + 1.0, "S", cam((-.3, -3.9, 3.3), (-.1, -3.2, 3.2), (.05, .45, 3.0), (.05, .45, 3.05), 33, 36, 1.8)),
 (Z[6] + 1.0, Z[7], "S", cam((1.5, -4.4, 3.1), (1.6, -3.8, 3.0), (1.95, .2, 2.95), (1.95, .2, 2.9), 34, 37, 1.7)),
 (Z[7], TA, "S", cam((.4, -6.0, 3.8), (.1, -5.2, 3.6), (0, -1.0, 2.95), (0, -1.2, 2.95), 32, 33, 3)),
 (TA, TB, "S", cam((-1.6, -5.4, 3.8), (-.8, -4.8, 3.8), (0, .4, 3.3), (0, .8, 3.6), 30, 31, 3)),
 (TB, TQ, "O", cam((-1.4, -7.4, 3.4), (-.3, -6.6, 3.3), (0, 1.2, 3.1), (0, 1.2, 3.2), 31, 32, 3)),
 (TQ, FIN + 9, "S", cam((.3, -8.0, 3.9), (0, -7.2, 3.7), (0, .4, 3.3), (0, .4, 3.3), 31, 32, 3.4)),
]
