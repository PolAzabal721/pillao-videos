# Monster Hunter Wilds. Se ejecuta dentro de _v2/motor.py.
exec(open(os.path.join(P, "..", "_v2", "decorados.py"), encoding="utf8").read())
TIPO["caz"] = dict(ropa="#8a5a34", ropa2="#6d4526", pant="#4a3a2c", pelo="#b5532a", piel="#f2c79b", zap="#3a2a1e", corte="revuelto"); TIPO["caz2"] = dict(ropa="#4f7a52", ropa2="#3b5e3e", pant="#4a3a2c", pelo="#1b1b22", piel="#a86a44", zap="#3a2a1e", corte="melena"); TIPO["caz3"] = dict(ropa="#5b6e9c", ropa2="#44557c", pant="#3a3a44", pelo="#e0a83f", piel="#f4cfa8", zap="#2a2a30", corte="lado")
CORTE = lambda i: TT[i] - .06; T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15 = (CORTE(i) for i in range(1, 16))
def armadura(q):
    h, c = mat("#efe3c4", .5), mat("#5a3a22", .7); caja((1.34, .9, .2), (0, 0, .24), c, q.tr, .05); caja((.9, .14, .6), (0, -.42, .78), h, q.tr, .1)
    for l, x in (("i", -1), ("d", 1)): caja((.6, .6, .3), (0, 0, .06), h, q.b[l][0], .12); cil(.09, .34, (x * .24, 0, .26), h, q.b[l][0], (0, x * 30, 0), r2=.01)
def espada(p, s=1): v = vac((0, 0, 0), p); v.scale = (s,) * 3; caja((.62, .16, 2.9), (0, 0, 1.9), mat("#c9d3e6", .22, .8), v, .06); caja((.2, .2, 2.7), (0, 0, 1.8), mat("#8fa0c0", .3, .8), v, .04); caja((1.2, .3, .24), (0, 0, .42), mat("#e2a93a", .3, .7), v, .08); cil(.1, .8, (0, 0, 0), mat("#5a3a22", .7), v); return v
def fiera(p):   # bestia inventada: rechoncha, con cuernos y púas
    v = vac((0, 0, 0), p); a, b, h = mat("#a5483c", .6), mat("#f0c48a", .6), mat("#f3e6c6", .45); bola(2.2, (0, 0, 2.5), a, v, (1.1, 1.0, .95)); bola(1.75, (0, -.75, 2.0), b, v, (1, .9, .85)); ca = vac((0, -1.7, 3.9), v); bola(1.35, (0, 0, 0), a, ca, (1.15, 1, .9)); bola(.95, (0, -.75, -.4), b, ca, (1.2, .9, .7))
    for x in (-1, 1):
        cil(.32, 1.5, (x * 1.15, .1, 1.0), h, ca, (0, x * 32, 0), r2=.02); cil(.2, .8, (x * 1.75, .1, 1.75), h, ca, (0, x * -10, 0), r2=.01) if 0 else None; bola(.3, (x * .55, -1.0, .35), mat("#fff6cf", .2), ca, (1, .5, 1.1)); bola(.14, (x * .52, -1.14, .33), mat("#1a0c0c", .1), ca); caja((.7, .2, .18), (x * .55, -1.1, .74), mat("#5e211b", .7), ca, .06, (0, x * -22, 0)); bola(.09, (x * .22, -1.55, -.1), mat("#5e211b", .5), ca); cil(.62, 1.7, (x * 1.15, -.5, .8), a, v, bev=.1); [cil(.12, .3, (x * 1.15 + d, -1.1, .14), h, v, (70, 0, 0), r2=.02) for d in (-.3, 0, .3)]; cil(.62, 1.6, (x * 1.3, 1.0, .8), a, v, bev=.1)
    man = vac((0, -.7, -.72), ca); caja((1.5, .9, .26), (0, -.2, -.2), a, man, .12); [cil(.1, .3, (-.55 + k * .22, -.58, .02), h, man, r2=.02) for k in range(6)]; [cil(.12, .32, (-.5 + k * .33, -1.42, -.62), h, ca, (180, 0, 0), r2=.02) for k in range(4)]; [cil(.3, .9, (0, .3 + k * .62, 4.7 - k * .42), h, v, (-20 - k * 14, 0, 0), r2=.02) for k in range(4)]; return v, ca, man
def torre(p, s=1):   # el ordenador, con cara de bestia
    v = vac((0, 0, 0), p); v.scale = (s,) * 3; n = mat("#1c1f2c", .35); caja((1.7, 2.0, 3.0), (0, 0, 1.75), n, v, .16); vt = vac((0, -1.02, 1.0), v); cil(.56, .08, (0, 0, 0), mat("#ff5a2a", .3, 0, 1.6), vt, (90, 0, 0), v=48); [caja((.22, .1, .5), (math.cos(k * 1.047) * .27, -.05, math.sin(k * 1.047) * .27), mat("#2b2f40", .4), vt, .04, (0, -k * 60 + 60, 0)) for k in range(6)]; ojos = []
    for x in (-1, 1): o = vac((x * .4, -1.0, 2.6), v); bola(.27, (0, 0, 0), mat("#fff2c4", .2, 0, .6), o, (1, .5, 1.05)); bola(.13, (0, -.12, 0), mat("#c01818", .1), o); caja((.62, .16, .15), (0, -.12, .28), mat("#0c0d14", .5), o, .05, (0, x * -24, 0)); ojos.append(o); cil(.2, .9, (x * .62, 0, 3.6), mat("#ff5a2a", .35), v, (0, x * 20, 0), r2=.02); caja((.5, .7, .3), (x * .55, -.2, .14), mat("#ff5a2a", .4), v, .1)
    boc = vac((0, -1.02, 1.92), v); caja((1.3, .1, .4), (0, 0, 0), mat("#3a0c0c", .5), boc, .06); [cil(.09, .22, (-.5 + k * .2, -.06, .1 if k % 2 else -.1), mat("#f6f2e4", .3), boc, (180 if k % 2 else 0, 0, 0), r2=.01) for k in range(6)]; return v, vt, ojos, boc
def humo(p, n): return [(bola(.3, (0, 0, 0), mat("#4a4e5e", .95), p), rn.random(), rn.random() * 6.28) for _ in range(n)]
def echa(hs, t, base, si, k=1.0):
    for o, q, a in hs: u = (t * .8 + q) % 1; o.location = (base[0] + math.cos(a + t) * .5 * u * k, base[1] + math.sin(a) * .4 * u, base[2] + 2.6 * u * k) if si else (0, 0, -60); o.scale = (.3 + 1.2 * u * k,) * 3

# ================= D. En casa: el jugador y la bestia de debajo de la mesa =================
D_ = vac((0, 0, 0)); cuarto(D_, 13, 10, 11, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#37437e", .8), zoc="#ff7a3c"); ventana(D_, -4.0, 4.9, 5.0, 2.4, 3.0, "noche", 1.1); tira = [caja((12.6, .07, .07), (0, 4.8, 7.4), mat("#ff5aa8", .3, 0, 8), D_, 0)]; caja((4.4, 1.7, .2), (-.6, 1.0, 1.9), matimg("mesa", .3), D_, .06); [caja((.2, 1.5, 1.8), (x, 1.0, .9), mat("#23252f", .4), D_, .04) for x in (-2.6,)]
mo = vac((-2.05, 1.35, 1.98), D_, (0, 0, 34)); cil(.4, .06, (0, 0, .03), mat("#15161c", .3), mo); caja((.16, .12, .7), (0, .05, .4), mat("#15161c", .3), mo, .03); caja((2.1, .14, 1.4), (0, 0, 1.25), mat("#15161c", .3), mo, .06); pan = {n: plano(1.94, 1.26, (0, -.08 - .001 * k, 1.25), matimg(n, .3, 1.2), mo) for k, n in enumerate(("m_juego", "m_fps", "m_cierre", "m_bajo", "m_60"))}; teclado(D_, (-.4, .55, 2.03)); planta(D_, (5.6, 3.9, 0), 1.2); caja((3.0, .6, .1), (3.2, 4.65, 5.4), mat("#8a5534", .5), D_, .03); libros(D_, (1.9, 4.6, 5.45), 9)
dH = Pj("hacker", D_, (-.4, 2.3, -.02), 0); dH.voz = "H"; TIPO["hacker"]; silD = silla(D_, (-.4, 2.5, 0), 0, "#e23b45"); to, vt, oj, boc = torre(D_, .62); to.location = (1.05, .7, 0); hD = humo(D_, 16); lf = luz("POINT", (1.05, -.7, .8), 60, "#ff6a30", .3, D_); luz("AREA", (-4.8, -5, 7.2), 520, "#ffd9b0", 4, D_, (-.3, 1.6, 2.2)); luz("AREA", (5.4, -4, 6.4), 380, "#8fa8ff", 3.4, D_, (0, 1.4, 2.2)); luz("AREA", (0, 4.4, 8), 260, "#ff6ac0", 3, D_, (0, 0, 2)); lm = luz("AREA", (-1.6, .6, 3.3), 26, "#a8dcff", 1, D_, (-.4, 2.2, 3))
BT = pal(6, len(FR[6]["w"]) - 2) - .15; BA, LV, RZ = pal(12, 3) - .1, pal(12, 6) - .1, pal(12, len(FR[12]["w"]) - 1) - .15; cep = vac((0, -.3, -.2), dH.mano["d"]); cil(.06, 1.2, (0, -.4, 0), mat("#e2a93a", .5), cep, (90, 0, 0)); caja((.5, .3, .4), (0, -1.0, 0), mat("#ffffff", .8), cep, .1)
dH.sitio = [(-9, (-.4, 2.3, -.02), 0), (T9, (-.4, 2.3, -.02), 0), (LV, (2.6, -.5, 0), 0), (RZ, (-.6, -1.3, 0), 0), (T13, (-.4, 2.3, -.02), 0)]; dH.giros = [(-9, 0, 0), (LV, -62, 0), (RZ, 32, 0), (T13, 0, 0)]
dH.poses = [(-9, "sentado", 0), (T6, "sentado", 0), (BT, "sent_explica", .15), (T7, "sentado", 0), (T7 + .4, "sent_explica", .3), (T9, "golpe_arriba", 0), (T12, "sentado", 0), (LV, "golpe", 0), (RZ, "ruega", 0), (T13, "triunfo", 0)]; POSE["ruega"] = dict(bi=(74, -20, 62), bd=(74, -20, 62), tr=(8, 0, 0), ca=(6, 0, 0)); POSE["golpe_arriba"]
dH.emos = [(-9, "feliz", 0), (TT[0] + 1.6, "nervio", .2), (T6, "normal", 0), (BT, "susto", .1), (T7, "nervio", 0), (T9, "susto", 0), (T12, "pena", 0), (LV, "enfado", 0), (RZ, "nervio", 0), (T13, "feliz", 0)]; dH.mira = [(-9, (-.6, -.1), 0), (TT[0] + 1.6, (.9, -.7), .2), (T6, (-.6, 0), 0), (BT, (.9, -.7), .15), (T7, (0, .1), 0), (T9, (0, .1), 0), (T12, (-.7, -.1), 0), (LV, (.2, -.5), 0), (RZ, (.4, .3), 0), (T13, (0, .1), 0)]; dH.salta = [(BT, .3, .3), (T9 + .05, .5, .4), (T13 + .05, .5, .4), (T13 + .6, .5, .4)]; dH.tiembla = [(BT, T7, 1.4), (T9, T10, 1.8), (RZ, T13, 1)]
def actD(t0):
    t = T7 + math.floor((t0 - T7) * 3.2) / 3.2 if dentro(t0, T7, T8) else t0   # va a tirones de verdad
    dH.pon(t); [setattr(b[1], "rotation_euler", (R(-52 + 9 * math.sin(t * 25 + k * 2)), 0, 0)) for k, b in enumerate(dH.b.values())] if dentro(t, T12, LV) or t < 1.2 else None
    ver(silD, not dentro(t0, LV, T13)); ver(cep, dentro(t0, LV, RZ)); en = 1 if dentro(t0, BT, T7) or t0 < T1 else .5 if dentro(t0, T9, T10) else .25; cr = 1 + .55 * out((t0 - BT) / .3) if dentro(t0, BT, T7) else 1.0; to.scale = (.62 * cr * (1 + .03 * math.sin(t * 20) * en),) * 3; to.location = (1.05 + .35 * (cr - 1), .7 - 1.5 * (cr - 1), 0); to.rotation_euler = (0, R(3 * math.sin(t * 17) * en), R(8 * math.sin(t * 5) * en)); vt.rotation_euler = (0, t * (18 if t0 < LV else 6), 0)
    boc.scale = (1, 1, 1 + .7 * abs(math.sin(t * 7)) * en); [setattr(o, "scale", (1, 1, .3 if t0 >= T13 else 1)) for o in oj]; lf.data.energy = 60 + 160 * en * (.5 + .5 * math.sin(t * 18)); echa(hD, t, (1.05, .7, 2.2), dentro(t0, T7, LV), 1.4 if dentro(t0, T9, T10) else .7)
    n = "m_juego" if t0 < T7 else "m_fps" if t0 < T9 - .01 else "m_cierre" if t0 < T10 else "m_bajo" if dentro(t0, BA, T13) else "m_60" if t0 >= T13 else "m_fps"; [setattr(o.location, "y", -.08 - .001 * k if m == n else .3) for k, (m, o) in enumerate(pan.items())]
DECORADOS["D"] = (D_, actD, ("#4a4a96", .3))

# ================= M. Las llanuras: cazadores y bestia =================
Mz = vac((200, 0, 0)); caja((90, 90, .3), (0, 20, -.15), mat("#d8a758", .9), Mz, 0); plano(150, 110, (0, 60, 40), mat("#ffb765", .9, 0, .85), Mz); bola(5, (9, 56, 17), mat("#fff0b8", .4, 0, 2.4), Mz); [bola(6, (x, y, -3.2), mat(c, .9), Mz, (2.2, 1, .8)) for x, y, c in ((-16, 34, "#b9743f"), (14, 38, "#a86538"), (0, 44, "#94552f"), (-26, 44, "#94552f"))]; [(caja((2.4 + k % 3, 2.2, 3 + (k * 3) % 5), (sx * (8 + 2.4 * k), 14 + 3 * k, 1.2), mat("#b0653c", .85), Mz, .5, (0, 0, k * 23))) for k in range(4) for sx in (-1, 1)]
hie = [caja((.07, .05, .5 + .5 * rn.random()), (x, y, .3), mat(rn.choice(["#e9c46a", "#c9973f", "#8fae4e"]), .8), Mz, .01, (rn.uniform(-14, 14), rn.uniform(-18, 18), 0), seg=1) for x, y in ((rn.uniform(-9, 9), rn.uniform(-5, 12)) for _ in range(420)) if not (abs(x) < 2.4 and y < -1)]
fi, fc, fm = fiera(Mz); cz = [Pj(k, Mz, (x, y, 0), g) for k, x, y, g in (("caz", 0, -1.2, 0), ("caz2", -2.0, -.4, 14), ("caz3", 2.0, -.4, -14))]; [armadura(q) for q in cz]; cz[0].voz = "H"; es = [espada(q.mano["d"], .8) for q in cz]; [setattr(e, "rotation_euler", (R(80), 0, 0)) for e in es]; mas = [Pj(("caz", "caz2", "caz3", "fan1", "fan2", "fan3")[k % 6], Mz, (-5.6 + (k % 6) * 2.25, 1.2 + (k // 6) * 2.3, 0), rn.uniform(-14, 14), .9) for k in range(18)]
caF = vac((0, 3.4, 6.6), Mz); caja((2.6, .16, 2.6), (0, .1, 0), mat("#ffffff", .5), caF, .08); plano(2.45, 2.45, (0, 0, 0), matimg("m_feb", .5, .3), caF); caj = vac((0, -3.4, 0), Mz); caja((2.5, .4, 3.6), (0, 0, 2.6), mat("#16171d", .25), caj, .1); plano(2.32, 3.42, (0, -.206, 2.6), matimg(P + "/portada0.jpg", .3, .12), caj); conf = [(caja((.16, .02, .24), (0, 0, 0), mat(rn.choice(["#ffd23f", "#ff5d8f", "#3fa7ff", "#4dd08a", "#a458ff"]), .5), Mz, 0), rn.uniform(-5, 5), rn.uniform(-5, 2), rn.random(), rn.uniform(1.6, 3.2)) for _ in range(90)]
luz("AREA", (-9, -11, 12), 2400, "#ffe0ae", 6, Mz, (0, 0, 2)); luz("AREA", (9, -8, 8), 900, "#a9b8ff", 6, Mz, (0, 0, 2)); luz("AREA", (6, 12, 10), 1500, "#ffb060", 6, Mz, (0, 0, 3)); LS, AR, YA = TT[5], pal(5, 2), pal(5, 4) - .1; LT = T15 + .3; W5 = FR[5]["w"]
cz[0].poses = [(-9, "triunfo", 0), (T5, "senala", 0), (AR, "cruza", .2), (YA, "golpe_arriba", .15), (T14, "apunta", 0), (T14 + 1.0, "golpe_arriba", .2), (T14 + 1.3, "golpe", .12), (T14 + 2.0, "golpe_arriba", .2), (T14 + 2.3, "golpe", .12)]
for i, q in enumerate(cz): q.emos = [(-9, "feliz", 0), (T5, "pillo", 0), (YA, "enfado", .1), (T14, "enfado", 0), (T15, "feliz", 0)]; q.poses += [(T1, "triunfo", 0), (T5, "cruza", 0), (YA, "triunfo", .2), (T14, "apunta", 0), (T14 + 1.1 + i * .2, "golpe_arriba", .2), (T14 + 1.5 + i * .2, "golpe", .12)] if i else []; q.poses += [(T15, "triunfo", 0)]; q.salta = [(T1 + .4 + i * .2 + k * .8, .5, .42) for k in range(4)] + [(YA + .05 + i * .1, .6, .42)] + [(T14 + .9 + i * .2 + k * 1.0, .9, .5) for k in range(3)] + [(T15 + .6 + i * .2 + k * .7, .6, .44) for k in range(9)]
for k, q in enumerate(mas): q.poses = [(-9, "triunfo", 0)] + [(T4 + .2 + k * .06 + j * .7, n, .25) for j, n in enumerate(("manos_arriba", "triunfo", "manos_arriba", "triunfo", "triunfo"))]; q.emos = [(-9, "feliz", 0)]; q.salta = [(T4 + .1 + k * .07 + j * .62, .6, .44) for j in range(8)]
def actM(t):
    [q.pon(t) for q in cz + mas]; g = dentro(t, T4, T5); f = t >= T14
    for q in mas: q.raiz.location.z = q.raiz.location.z if g else -60
    if t >= T15:
        for q, x in zip(cz, (0, -2.5, 2.5)): q.raiz.location.x = x; q.raiz.location.y = -1.6
        cz[0].raiz.location.z = -60
    if dentro(t, T14, T15): [setattr(q.raiz, "rotation_euler", (0, 0, R(180 + a))) for q, a in zip(cz, (0, 24, -24))]; [setattr(q.raiz.location, "y", -3.4) for q in cz]
    ver(caF, dentro(t, T1, T2)); caF.rotation_euler = (0, R(5 * math.sin(t * 3)), R(7 * math.sin(t * 2))); caF.scale = (max(.01, back((t - T1 - .2) / .35)),) * 3
    fi.location = (0, 5.2 if not f else 3.0, 0) if dentro(t, YA - .1, T6) or f else (0, 0, -60); fi.scale = (1.25,) * 3 if f and t < T15 else (1.75,) * 3; h = abs(math.sin(t * 5)); fi.location.z += .15 * h if fi.location.z > -1 else 0; fi.location.y = 9 if t >= T15 else fi.location.y; ro = 1 if dentro(t, T14, T15) or dentro(t, YA, T6) else .3; fc.rotation_euler = (R(-10 * ro + 8 * math.sin(t * 4)), 0, R(10 * math.sin(t * 2.6))); fm.rotation_euler = (R(8 + 22 * ro * abs(math.sin(t * 5))), 0, 0)
    k = t - LT
    if k > 0: caj.location.z = .1 + .1 * math.sin(k * 2.4); caj.scale = (max(.001, back(k / .5)),) * 3; caj.rotation_euler = (0, 0, R(360 * (1 - out(k / .9)) + 9 * math.sin(k * 1.7)))
    else: caj.location.z = -60
    for o, x, y, q, v in conf:
        kk = k - q * .5
        if kk > 0: o.location = (x + .5 * math.sin(t * 2 + q * 9), y, 9.5 - ((kk * v) % 9.5)); o.rotation_euler = (t * 5 * v, t * 3 + q * 6, q * 6)
        else: o.location.z = -60
DECORADOS["M"] = (Mz, actM, ("#ffd9a8", .42))

# ================= O. La fiesta de la oficina =================
O = vac((400, 0, 0)); cuarto(O, 14, 10, 17, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#3f7f8a", .8)); ma = vac((0, 4.7, 6.7), O); caja((7.0, .24, 1.9), (0, .1, 0), mat("#15161c", .3), ma, .1); num = [plano(6.7, 1.7, (0, -.04, 0), matimg(f"m_n{k}", .4, 1.3), ma) for k in range(9)]; caj2 = [(caja((.8, .5, 1.0), (0, 0, 0), mat(["#e2a93a", "#c98635", "#a5483c", "#5b6e9c"][k % 4], .5), O, .04), k) for k in range(64)]; ven = ventana(O, -5.0, 4.9, 3.8, 2.6, 3.0, "dia", 1.0)
oJ = Pj("jefe", O, (0, -.6, 0), 0, 1.05); oJ.voz = "J"; ofi = [Pj(k, O, (x, y, 0), g) for k, x, y, g in (("fan2", -2.1, .1, 18), ("fan3", 2.1, .1, -18))]; [(caja((.24, .24, .5), (0, -.12, -.3), mat("#ffe9a8", .1, 0, .3), q.mano["d"], .05), cil(.03, .3, (0, -.12, -.62), mat("#e6e9f2", .1), q.mano["d"], bev=0)) for q in [oJ] + ofi]; col = [(bola(.11, (0, 0, 0), mat("#fff0b0", .1, 0, 1), O), rn.uniform(-1, 1), rn.random()) for _ in range(26)]
luz("AREA", (-5, -5.4, 7.4), 760, "#ffe9cf", 4, O, (0, .5, 2.4)); luz("AREA", (6, -4, 6.4), 420, "#9fd6ff", 3.4, O, (0, .5, 2.4)); luz("AREA", (0, 4, 8.6), 300, "#ffd070", 4, O, (0, 0, 2)); oJ.poses = [(-9, "triunfo", 0), (T3 + .05, "ofrece", 0), (T3 + .3, "triunfo", .2), (pal(3, 2), "explica", .3)]; oJ.emos = [(-9, "feliz", 0)]; oJ.salta = [(T3 + .3, .4, .4), (T3 + .85, .4, .4)]; [q.__setattr__("poses", [(-9, "triunfo", 0)]) for q in ofi]; [q.__setattr__("emos", [(-9, "feliz", 0)]) for q in ofi]; [q.__setattr__("salta", [(T2 + .3 + i * .3 + k * .8, .5, .42) for k in range(12)]) for i, q in enumerate(ofi)]
def actO(t):
    oJ.pon(t); [q.pon(t) for q in ofi]; n = min(8, int(cl((t - T2 - .1) / 1.4) * 8.01)) if t < T3 else 8; [setattr(o.location, "y", -.04 if k == n else 6) for k, o in enumerate(num)]
    for o, k in caj2: c, f = k % 8, k // 8; x = (-1 if c < 4 else 1) * (3.0 + .9 * (c % 4)); u = cl((t - T2 - .15 - k * .022) / .3); o.location = (x, 3.2, .52 + f * 1.03 + 7 * (1 - u) ** 2) if u > 0 else (0, 0, -60)
    for o, vx, q in col: u = ((t - T3) * 1.3 + q) % 1; o.location = (vx * 2.6 * u, -1.0, 4.6 + 2.6 * u - 3.4 * u * u) if t >= T3 + .25 else (0, 0, -60)
DECORADOS["O"] = (O, actO, ("#cfe6ff", .34))

# ================= R. Las notas por los suelos =================
Rz = vac((600, 0, 0)); caja((40, 30, .3), (0, 4, -.15), mat("#4a2a5e", .6), Rz, 0); caja((40, .3, 20), (0, 9, 8), mat("#5e2f6e", .8), Rz, 0); pul = []
for k in range(26): v = vac((0, 0, 0), Rz); m = mat("#e23b45" if k % 4 else "#ff7a3c", .35); caja((.9, .34, .74), (0, 0, 0), m, v, .1); caja((.3, .34, .8), (-.18, 0, -.58), m, v, .1, (0, -14, 0)); caja((.28, .38, .84), (.66, 0, .02), mat("#ffffff", .3), v, .06); pul.append((v, rn.uniform(-3.6, 3.6), rn.uniform(-1.6, 4), rn.random(), rn.uniform(-40, 40)))
fle = vac((0, 5.0, 0), Rz); PTS = [(-4.2, 7.4), (-2.6, 6.2), (-1.4, 6.7), (.2, 3.9), (1.3, 4.3), (3.2, 1.2)]
for (a, b), (c, d) in zip(PTS, PTS[1:]): L_ = math.hypot(c - a, d - b); caja((L_ + .3, .3, .42), ((a + c) / 2, 0, (b + d) / 2), mat("#ffd23f", .3, 0, .7), fle, .1, (0, -math.degrees(math.atan2(d - b, c - a)), 0))
cil(.75, 1.2, (3.6, 0, .62), mat("#ffd23f", .3, 0, .7), fle, (0, 137, 0), r2=.02); neg = [vac((x, y, 0), Rz) for x, y in ((-1.9, .8), (1.9, 1.2), (0, 2.0))]; [(caja((2.5, .14, 1.7), (0, .08, 0), mat("#ffffff", .4), v, .08), plano(2.35, 1.56, (0, 0, 0), matimg("m_malo", .4, .5), v)) for v in neg]; rJ = Pj("jefe", Rz, (0, -1.6, 0), 0, .95); rJ.poses = [(-9, "manos_arriba", 0)]; rJ.emos = [(-9, "susto", 0)]; rJ.mira = [(-9, (-.6, .5), 0), (T8 + 3, (.6, .5), .3)]; rJ.tiembla = [(-9, 1e9, 1.4)]; luz("AREA", (-6, -8, 9), 1100, "#ffd9c0", 5, Rz, (0, 1, 2.5)); luz("AREA", (7, -6, 7), 700, "#a98fff", 5, Rz, (0, 1, 2.5)); NT = pal(8, 6) - .2
def actR(t):
    rJ.pon(t); u = cl((t - NT) / 1.0); fle.scale = (max(.01, u), 1, 1); fle.location.x = -4.2 * (1 - u)
    for v, x, y, q, a in pul: k = max(0, t - NT - q * 1.6); z = max(.5 + .2 * q, 11 - 9 * k * k); v.location = (x, y, z) if k > 0 else (0, 0, -60); v.rotation_euler = (0, R(a * min(1, k) + (180 * (1 - min(1, k * 1.2)))), R(a))
    for i, v in enumerate(neg): k = t - NT - .2 - i * .35; v.location.z = (max(5.0 + .9 * (i == 2), 10 - 26 * k * k) + .1 * math.sin(t * 5 + i)) if k > 0 else -60; v.rotation_euler = (0, R((-7, 8, 2)[i]), 0)
DECORADOS["R"] = (Rz, actR, ("#a070c0", .32))

# ================= W. Domar a la bestia a base de parches =================
Wz = vac((800, 0, 0)); cuarto(Wz, 15, 11, 12, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#2f5a5e", .8), zoc="#ffb52e"); caja((8, .12, 3), (0, 5.4, 7.0), mat("#8a5534", .6), Wz, .04); [caja((.14, .1, 1.1), (-3.4 + k * .85, 5.24, 7.2), mat("#8f98ad", .3, .8), Wz, .03, (0, (k * 37) % 24 - 12, 0)) for k in range(9)]; tw, vw, ow, bw = torre(Wz, 1.5); tw.location = (0, 2.2, 0); par = [plano(1.15, .75, (x, -1.05 + .0 * k, z), matimg("m_parche", .6, .15), tw, (90, r, 0)) for k, (x, z, r) in enumerate(((-.45, 3.0, 12), (.5, 2.2, -14), (-.5, 1.3, 20), (.42, .7, -8), (0, 2.85, 4)))]
wJ = Pj("jefe", Wz, (-2.0, -.9, 0), 30, .95); wJ.voz = "J"; ay = [Pj(k, Wz, (x, y, 0), g, .92) for k, x, y, g in (("fan1", 2.4, -.4, 200), ("fan4", 3.4, 1.0, 230))]; cil(.09, 6, (-3.2, 2.0, 2.9), mat("#c98f55", .7), Wz, (0, 8, 0)); cil(.09, 6, (-2.5, 2.0, 2.9), mat("#c98f55", .7), Wz, (0, 8, 0)); [cil(.06, .8, (-3.2 + k * .07, 2.0, .6 + k * .7), mat("#c98f55", .7), Wz, (0, 90, 0)) for k in range(8)]; mar = vac((0, -.2, -.2), ay[0].mano["d"]); cil(.06, 1.0, (0, -.4, 0), mat("#a8683c", .5), mar, (90, 0, 0)); caja((.6, .34, .34), (0, -.9, 0), mat("#8f98ad", .3, .8), mar, .06); hW = humo(Wz, 14)
luz("AREA", (-5.4, -5.6, 8), 860, "#ffd9a0", 5, Wz, (0, 1, 2.6)); luz("AREA", (6.4, -4, 7), 560, "#8fd8ff", 4, Wz, (0, 1, 2.6)); luz("AREA", (0, 4.6, 9.6), 340, "#ffb060", 4, Wz, (0, 0, 2)); w11 = [TT[11], pal(11, 3), pal(11, 5)]
wJ.poses = [(-9, "senala", 0), (T11, "explica", 0)] + [(w, n, .15) for w, n in zip(w11, ("ofrece", "explica", "manos_arriba"))]; wJ.emos = [(-9, "serio", 0), (T11, "nervio", 0), (w11[2], "susto", .1)]; wJ.mira = [(-9, (.6, .4), 0), (T11, (0, .1), 0), (w11[1], (.8, .3), .15), (w11[2], (-.6, .1), .15)]; wJ.giros = [(-9, 150, 0), (T11, 8, 0)]; wJ.salta = [(w + .02, .3, .3) for w in w11]
ay[0].poses = [(-9, "golpe_arriba", 0)] + [(T10 + k * .5, n, .12) for k in range(12) for n in (("golpe_arriba", "golpe")[k % 2],)]; ay[1].poses = [(-9, "apunta", 0)]; [q.__setattr__("emos", [(-9, "nervio", 0)]) for q in ay]
def actW(t):
    wJ.pon(t); [q.pon(t) for q in ay]; vw.rotation_euler = (0, t * 11, 0); a = max(.3, 1 - (t - T10) / 5); tw.rotation_euler = (0, R(3.5 * math.sin(t * 15) * a), R(6 * math.sin(t * 3))); bw.scale = (1, 1, 1 + .9 * a * abs(math.sin(t * 6))); echa(hW, t, (0, 2.4, 5.4), True, 1.2 * a)
    for k, o in enumerate(par): on = t > T10 + .5 + k * .62; o.location.y = -1.06 - .012 * k if on else 0; o.scale = ((1.7 - .7 * out((t - T10 - .5 - k * .62) / .15)) if on else .01,) * 3
DECORADOS["W"] = (Wz, actW, ("#bfe6e0", .32))

PLANOS = [
 (0, TT[0] + 1.75, "D", cam((-1.6, -8.4, 3.4), (-.6, -7.2, 3.2), (-.4, 1.8, 2.9), (0, 1.8, 2.7), 32, 33, 3)),
 (TT[0] + 1.75, T1, "D", cam((1.5, -5.6, 1.6), (1.2, -3.8, 1.5), (1.05, .7, 1.5), (1.05, .7, 1.4), 34, 37, 2.2)),
 (T1, T2, "M", cam((-1.6, -10.4, 2.0), (.6, -9.2, 2.8), (0, 0, 3.4), (0, 0, 3.6), 31, 32, 5)),
 (T2, T3, "O", cam((.6, -10.0, 3.0), (0, -8.8, 3.6), (0, 2, 4.0), (0, 2, 4.3), 30, 31, 4)),
 (T3, T4, "O", cam((-.6, -5.6, 2.7), (-.1, -4.9, 2.9), (0, -.4, 3.0), (0, -.4, 3.1), 33, 35, 2.4)),
 (T4, T5, "M", cam((-3.0, -8.4, 5.6), (1.5, -9.6, 7.2), (0, 2, 2.4), (0, 3, 2.2), 30, 30, 6)),
 (T5, YA, "M", cam((1.0, -6.0, 2.4), (.3, -5.0, 2.8), (0, -1.1, 2.7), (0, -1.1, 2.8), 34, 36, 2.2)),
 (YA, T6, "M", cam((.4, -9.4, 1.8), (0, -8.4, 2.2), (0, 1, 3.4), (0, 1, 3.5), 32, 32, 4)),
 (T6, BT, "D", cam((-2.2, -5.4, 3.5), (-1.4, -4.8, 3.4), (-.6, 2, 2.9), (-.5, 2, 2.9), 33, 34, 2.6)),
 (BT, T7, "D", cam((1.2, -7.4, 1.5), (1.2, -6.4, 1.6), (.7, .6, 2.1), (.8, .4, 2.0), 32, 34, 2.8)),
 (T7, T8, "D", cam((-1.5, -3.9, 3.2), (-1.3, -3.2, 3.2), (-.8, 2.2, 3.0), (-.8, 2.2, 3.05), 34, 36, 2.2)),
 (T8, NT, "D", cam((1.8, -4.8, 3.9), (.6, -4.4, 3.7), (-1.0, 1.4, 2.8), (-1.2, 1.4, 2.9), 32, 33, 2.8)),
 (NT, T9, "R", cam((-.6, -10.6, 2.9), (.2, -9.4, 3.2), (0, 1, 3.6), (0, 1, 3.6), 31, 32, 5)),
 (T9, T10, "D", cam((.9, -6.2, 2.6), (.6, -5.4, 2.8), (.3, 1.2, 2.8), (.3, 1.2, 2.9), 32, 34, 2.6)),
 (T10, T11, "W", cam((-1.4, -10.6, 3.2), (.4, -9.4, 3.8), (0, 1.4, 3.5), (0, 1.4, 3.7), 31, 32, 4)),
 (T11, T12, "W", cam((-1.3, -6.0, 2.9), (-1.6, -5.0, 3.0), (-1.5, -.4, 2.8), (-1.7, -.6, 2.85), 33, 36, 2.4)),
 (T12, LV, "D", cam((-.6, -4.6, 3.6), (-1.0, -4.0, 3.5), (-1.1, 1.8, 2.9), (-1.2, 1.8, 2.9), 33, 34, 2.4)),
 (LV, RZ, "D", cam((1.6, -7.4, 2.3), (1.8, -6.7, 2.4), (1.8, 0, 2.1), (1.8, 0, 2.15), 33, 34, 2.6)),
 (RZ, T13, "D", cam((.9, -7.0, 2.6), (.7, -6.4, 2.6), (.2, -.6, 2.3), (.2, -.6, 2.35), 33, 34, 2.6)),
 (T13, T14, "D", cam((-1.4, -4.8, 3.2), (-1.1, -4.2, 3.3), (-.8, 2, 3.2), (-.8, 2, 3.25), 33, 34, 2.4)),
 (T14, T15, "M", cam((-2.6, -11.6, 3.2), (1.6, -10.4, 3.8), (0, 0, 3.8), (0, .4, 4.0), 31, 32, 5)),
 (T15, FIN + 9, "M", cam((0, -13.8, 2.8), (0, -12.4, 3.1), (0, -2, 3.3), (0, -2.4, 3.2), 32, 34, 4, out)),
]
