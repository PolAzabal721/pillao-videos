# Payday 3. Se ejecuta dentro de _v2/motor.py.
exec(open(os.path.join(P, "..", "_v2", "decorados.py"), encoding="utf8").read())
B0 = dict(pant="#20232e", zap="#15151b", ropa2="#c9ccd6")
TIPO["l1"] = dict(B0, ropa="#e8e9ef", pelo="#2b1c12", piel="#f2c79b", corte="revuelto"); TIPO["l2"] = dict(B0, ropa="#e23b45", pelo="#c9862f", piel="#f4cfa8", corte="melena"); TIPO["l3"] = dict(B0, ropa="#3f7d5c", pelo="#1b1b22", piel="#a86a44", corte="corto", ancho=1.18)
CORTE = lambda i: TT[i] - .06
def antifaz(q):   # ropa de ladrón: antifaz, rayas y gorro
    m = mat("#15151b", .5); caja((1.4, .1, .5), (0, -.555, .82), m, q.cab, .05); [caja((.1, 1.1, .24), (x * .69, 0, .82), m, q.cab, .04) for x in (-1, 1)]; caja((1.5, 1.3, .5), (0, .03, 1.36), mat("#23252f", .8), q.cab, .22); caja((1.54, 1.34, .16), (0, .03, 1.16), mat("#343746", .8), q.cab, .07); an = q.k.get("ancho", 1)
    [caja((1.27 * an, .83, .13), (0, 0, z), m, q.tr, .03) for z in (.38, .68, .98)]
def bolsa(p, s=1): v = vac((0, 0, 0), p); v.scale = (s,) * 3; caja((1.1, .8, .9), (0, 0, 0), mat("#b98a4e", .8), v, .26); cil(.2, .3, (0, 0, .55), mat("#a3763d", .8), v, r2=.3); bola(.26, (0, -.36, .02), mat("#ffd23f", .3, .8), v, (1, .3, 1)); return v
def humo(p, n, c="#2b2e3a"): return [(bola(.34, (0, 0, 0), mat(c, .95), p), rn.uniform(-1, 1), rn.uniform(-.4, .4), rn.random()) for _ in range(n)]
def oro(p, x, y, z, r=0): return caja((.78, .36, .26), (x, y, z), mat("#ffc830", .22, .85), p, .05, (0, 0, r))
def puerta_boveda(p):
    v = vac((0, 0, 0), p); a = mat("#8f98ad", .3, .75); cil(2.7, .7, (0, 0, 0), a, v, (90, 0, 0), v=72, bev=.08); cil(2.25, .2, (0, -.42, 0), mat("#aab3c6", .25, .8), v, (90, 0, 0), v=72, bev=.05); [cil(.16, .24, (math.cos(k * .5236) * 2.45, -.42, math.sin(k * .5236) * 2.45), mat("#ffd23f", .25, .8), v, (90, 0, 0)) for k in range(12)]
    r = vac((0, -.75, 0), v); cil(.34, .5, (0, .1, 0), mat("#ffd23f", .25, .8), r, (90, 0, 0)); [(caja((.14, .14, 1.5), (math.sin(R(a_)) * .72, 0, math.cos(R(a_)) * .72), mat("#e6e9f2", .2, .9), r, .05, (0, a_, 0)), bola(.15, (math.sin(R(a_)) * 1.45, 0, math.cos(R(a_)) * 1.45), mat("#e23b45", .3), r)) for a_ in range(0, 360, 60)]
    return v, r

# ================= V. La puerta del banco =================
V = vac((0, 0, 0)); caja((40, 26, .3), (0, -4, -.15), mat("#4b5270", .7), V, 0); [caja((.05, 26, .32), (x * 2.2, -4, -.148), mat("#3c4260", .8), V, 0) for x in range(-8, 9)]; plano(44, 50, (0, 14, 14), matimg("noche", .6, 1.0), V)
[caja((5.2, 3, 10), (x * 5.6, 4.6, 5), mat("#d9cdb8", .6), V, .1) for x in (-1, 1)]; caja((16.4, 3, 3.8), (0, 4.6, 8.1), mat("#d9cdb8", .6), V, .1); caja((16.8, 3.6, .6), (0, 4.5, 10.1), mat("#f1e8d6", .5), V, .1); caja((6.2, .4, 6.3), (0, 5.0, 3.1), mat("#2b3150", .5), V, 0)
[(cil(.42, 6.0, (x, 2.75, 3.2), mat("#f4ecdc", .4), V, v=40), caja((1.2, 1.2, .3), (x, 2.75, .3), mat("#f4ecdc", .5), V, .05), caja((1.2, 1.2, .3), (x, 2.75, 6.25), mat("#f4ecdc", .5), V, .05)) for x in (-5.4, -3.5, 3.5, 5.4)]; caja((6.0, .24, 1.35), (0, 2.98, 7.3), mat("#ffd23f", .3, .4), V, .1); plano(5.7, 1.16, (0, 2.84, 7.3), matimg("y_banco", .4, .95), V)
hueco = plano(5.2, 5.4, (0, 4.75, 3.0), mat("#ffd98a", .3, 0, 5), V); pv, rueda = puerta_boveda(V); far = [vac((x, 2.3, 5.2), V) for x in (-3.5, 3.5)]; [(cil(.2, .5, (0, 0, 0), mat("#23283f", .4), l), bola(.24, (0, -.05, -.3), mat("#fff0c0", .3, 0, 7), l)) for l in far]
luz("AREA", (-6, -8, 9), 1000, "#ffd9a8", 5, V, (0, 1, 2.5)); luz("AREA", (7, -7, 8), 800, "#8fa8ff", 5, V, (0, 1, 2.5)); azul = luz("AREA", (-5, -1.5, 5), 0, "#2a55ff", 2, V, (0, 1, 2)); rojo = luz("AREA", (5, -1.5, 5), 0, "#ff2430", 2, V, (0, 1, 2)); dor = luz("AREA", (0, 3.6, 3.2), 0, "#ffd070", 3, V, (0, -3, 2)); ala = caja((.7, .5, .5), (0, 2.8, 8.4), mat("#e23b45", .3, 0, 3), V, .1)
L = [Pj(k, V, (x, y, 0), g) for k, x, y, g in (("l1", 0, 0, 0), ("l2", -1.75, .3, 0), ("l3", 1.8, .3, 0))]; [antifaz(q) for q in L]; L[0].voz = "H"; bol = [bolsa(q.mano["i"], .62) for q in L[1:]]; [o.__setattr__("location", (0, -.1, -.65)) for o in bol]
mas = [Pj(["fan1", "fan2", "fan3", "fan4", "l1", "l2"][k % 6], V, (-4.6 + (k % 5) * 2.3, -3.4 - (k // 5) * 2.0, 0), 180, .92 + .06 * (k % 3)) for k in range(15)]
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14 = (CORTE(i) for i in range(1, 15)); FU = pal(0, len(FR[0]["w"]) - 2) - .1; CLO = T4 + .55; AB = pal(13, 2)
def s3(q, i): return {0: (0, 180), 1: (-1.75, 200), 2: (1.8, 160)}[i]
for i, q in enumerate(L):
    x = (0, -1.75, 1.8)[i]; q.sitio = [(-9, (x, -.2 + .3 * (i > 0), 0), 0), (T3, (x * .9, 1.0 - .9 * (i > 0), 0), 0), (T6, (x, 0 - 40 * (i > 0), 0), 0), (T13, (x, .2, 0), 0), (AB + .5, (x * .5, 4.0, 0), 1.6)]
    q.giros = [(-9, (0, 22, -22)[i], 0), (FU, (0, 60, -60)[i], .25), (T3, (0, 28, -28)[i], 0), (T4, 180, .01), (T4 + 1.0, (150, 200, 160)[i], .2), (T6, 0, 0), (T13, 180, 0)]; q.poses = [(-9, ("triunfo", "explica", "ofrece")[i], 0), (FU, "manos_arriba", .2), (T3, ("susurra", "vigilad", "vigilad")[i] if 0 else ("susurra", "cruza", "cruza")[i], 0), (T3 + 1.2, ("senala", "cruza", "cruza")[i], .3), (T4, ("apunta", "apunta", "apunta")[i], 0), (CLO + .3, "manos_arriba", .25), (T6, "manos_arriba", 0), (T6 + .7, "explica", .3), (T13, "pie", 0), (AB, "triunfo", .25)]
    q.emos = [(-9, "pillo", 0), (FU, "susto", .1), (T3, "pillo", 0), (T4, "enfado", 0), (CLO + .3, "susto", .1), (T6, "enfado", 0), (T13, "nervio", 0), (AB, "feliz", .1)]; q.mira = [(-9, (0, .1), 0), (FU, (-1, .2), .15), (FU + .4, (1, .2), .15), (T3, (0, .1), 0), (T4, (0, .2), 0)]; q.salta = [(FU, .5, .35), (T6 + .1, .4, .35), (AB + .1 + i * .1, .7, .45)]; q.anda = [(AB + .6, AB + 2.2, 3.2)]; q.tiembla = [(T4, CLO + .2, 1.4)]
for k, q in enumerate(mas): q.poses = [(-9, "triunfo", 0)] + [(T2 + .3 + k * .09 + j * .8, n, .25) for j, n in enumerate(("manos_arriba", "triunfo", "explica", "triunfo", "manos_arriba", "triunfo"))]; q.emos = [(-9, "feliz", 0)]; q.sitio = [(-9, (q.base.x * 1.3, q.base.y - 9, 0), 0), (T2 + .1 + k * .1, tuple(q.base), 1.6)]; q.anda = [(T2, T2 + 1.8 + k * .1, 3.6)]; q.salta = [(T2 + 2.0 + k * .07 + j * .62, .55, .42) for j in range(7)]
def actV(t):
    [q.pon(t) for q in L]; gen = dentro(t, T2, T3); [q.pon(t) for q in mas]
    for q in mas: q.raiz.location.z = q.raiz.location.z if gen else -60
    if gen: [setattr(q.raiz.location, "z", -60) for q in L]
    [ver(b, not dentro(t, T3, T5)) for b in bol]; a = su((t - AB) / .9) if t >= T13 else 0; pv.location = (0 - 0 * a, 3.55, 3.0); pv.rotation_euler = (0, 0, 0); pv.location.x = -4.9 * a; pv.rotation_euler.y = R(-150 * a); rueda.rotation_euler = (0, R(70 * math.sin(max(0, t - T4) * 9) * math.exp(-1.2 * max(0, t - CLO)) if dentro(t, T4, T5) else 260 * su((t - T13) / max(.2, AB - T13)) if t >= T13 else 0), 0)
    hueco.location.y = 4.75 if a > .02 else 9; dor.data.energy = 1600 * a; e = 620 * (dentro(t, FU, T1) or dentro(t, CLO + .3, T5)); azul.data.energy = e * (math.sin(t * 13) > 0); rojo.data.energy = e * (math.sin(t * 13) <= 0); ala.scale = (1.3 if e and math.sin(t * 20) > 0 else 1,) * 3
DECORADOS["V"] = (V, actV, ("#36408a", .36))

# ================= I. Dentro: la cámara del oro (contexto y final) =================
I = vac((200, 0, 0)); cuarto(I, 12, 10, 11, mat("#5b647e", .22, .4), mat("#7b869f", .35, .5), zoc="#ffd23f"); [caja((1.36, .22, .86), (x * 1.5, 4.86, .9 + z * 1.02), mat("#a8b2c8", .3, .7), I, .05) for x in range(-3, 4) for z in range(7)]; [bola(.09, (x * 1.5 + .4, 4.7, .9 + z * 1.02), mat("#ffd23f", .25, .8), I) for x in range(-3, 4) for z in range(7)]
for sx in (-1, 1):
    for z in range(5):
        for c in range(5 - z): oro(I, sx * 3.9 + (c - (4 - z) / 2) * .84, 2.6, .15 + z * .28); oro(I, sx * 3.9 + (c - (4 - z) / 2) * .84, 3.0, .15 + z * .28)
bols = [bolsa(I, .9) for _ in range(6)]; [setattr(b, "location", p) for b, p in zip(bols, ((-2.6, 1.2, .45), (2.7, 1.0, .45), (-3.6, .4, .45), (3.7, .2, .45), (-1.9, 3.4, .45), (2.0, 3.5, .45)))]
luz("AREA", (-4.4, -4.6, 7), 760, "#fff0cc", 4, I, (0, 1, 2.4)); luz("AREA", (5, -3, 6), 460, "#9fc0ff", 3, I, (0, 1, 2.4)); luz("AREA", (0, 3.8, 8), 420, "#ffd070", 4, I, (0, 0, 1))
J3 = [Pj(k, I, (x, y, 0), g) for k, x, y, g in (("l1", 0, 1.2, 0), ("l2", -2.0, .6, 14), ("l3", 2.0, .6, -14))]; [antifaz(q) for q in J3]; bil = [(caja((.62, .02, .3), (0, 0, 0), mat("#6cc08a", .7), I, 0), rn.uniform(-4, 4), rn.uniform(-2.5, 3), rn.random(), rn.uniform(1.4, 2.8)) for _ in range(80)]; caj = vac((0, -1.9, 0), I); caja((2.5, .4, 3.6), (0, 0, 2.6), mat("#16171d", .25), caj, .1); plano(2.32, 3.42, (0, -.206, 2.6), matimg(P + "/portada0.jpg", .3, .12), caj); LT = T14 + .25
for i, q in enumerate(J3): q.poses = [(-9, "triunfo", 0), (T1 + .7 + i * .2, "manos_arriba", .25), (T1 + 1.5, "triunfo", .25), (T14, "triunfo", 0), (T14 + 1.2 + i * .2, "manos_arriba", .3), (T14 + 2.2, "triunfo", .3)]; q.emos = [(-9, "feliz", 0)]; q.salta = [(T1 + .2 + i * .15 + k * .7, .6, .45) for k in range(5)] + [(T14 + .3 + i * .15 + k * .7, .6, .45) for k in range(8)]
def actI(t):
    fin = t >= T14 - .01
    for i, q in enumerate(J3): q.sitio = [(-9, ((0, 1.2, 0), (-2.0, .6, 0), (2.0, .6, 0))[i] if not fin else ((0, 2.6, 0), (-2.35, .4, 0), (2.35, .4, 0))[i], 0)]; q.pon(t)
    if fin: J3[0].raiz.location.z = -60
    k = t - LT
    if fin and k > 0: u = back(k / .5); caj.location.z = .12 + .1 * math.sin(k * 2.4); caj.scale = (max(.001, u),) * 3; caj.rotation_euler = (0, 0, R(360 * (1 - out(k / .9)) + 9 * math.sin(k * 1.7)))
    else: caj.location.z = -60
    for o, x, y, q, v in bil: o.location = (x + .6 * math.sin(t * 2 + q * 9), y, 9.4 - ((t * v + q * 9.4) % 9.4)); o.rotation_euler = (t * 3 * v, math.sin(t * 2 + q * 6), q * 6 + t)
DECORADOS["I"] = (I, actI, ("#ffe6b0", .3))

# ================= S. Los servidores echando humo =================
S_ = vac((400, 0, 0)); caja((14, 30, .3), (0, 8, -.15), mat("#141a33", .15, .3), S_, 0); caja((14, .3, 9), (0, 9, 4.5), mat("#1d2444", .6), S_, 0); led = []
for k in range(4):
    for x in (-1, 1):
        y = 1.0 + k * 2.1; caja((1.6, 1.9, 5.2), (x * 2.9, y, 2.6), mat("#27305e", .35, .3), S_, .07); [led.append((caja((.05, .2, .1), (x * 2.07, y - .5 + c * .34, .8 + f * .52), mat("#ff3b4a" if (f + c + k) % 3 else "#ffb52e", .3, 0, 7), S_, .01, seg=1), rn.random() * 6)) for f in range(8) for c in range(4)]
hum = [(o, x * 2.2 + sx, y + 4, q) for sx in (-2.8, 2.8) for o, x, y, q in humo(S_, 34)]; pe = vac((0, 4.6, 5.7), S_); caja((4.2, .3, 2.5), (0, .16, 0), mat("#15161c", .3), pe, .12); pe1 = plano(3.9, 2.2, (0, 0, 0), matimg("y_sinser", .3, 1.2), pe); luzS = luz("AREA", (0, 2, 8), 700, "#ff4a50", 4, S_, (0, 2, 1)); luz("AREA", (-3, -5, 6), 500, "#9fb0ff", 4, S_, (0, 2, 2)); luz("AREA", (4, -4, 6), 360, "#ffc08a", 3, S_, (0, 1, 2))
tec = Pj("fan3", S_, (0, 1.6, 0), 0); ext = vac((0, -.3, -.2), tec.mano["d"]); cil(.24, .9, (0, 0, 0), mat("#e23b45", .3), ext); cil(.07, .3, (0, 0, .55), mat("#15161c", .3), ext); caja((.5, .1, .1), (0, -.2, .6), mat("#15161c", .4), ext, .03); tec.poses = [(-9, "apunta", 0), (T5 + 1.4, "manos_arriba", .3)]; tec.emos = [(-9, "nervio", 0), (T5 + 1.4, "susto", .2)]; tec.giros = [(-9, 60, 0), (T5 + .7, -60, .3), (T5 + 1.4, 0, .2)]; tec.tiembla = [(-9, 1e9, 1)]; tec.salta = [(T5 + 1.45, .5, .35)]
def actS(t):
    tec.pon(t); luzS.data.energy = 700 + 500 * math.sin(t * 12); pe.rotation_euler = (0, R(3 * math.sin(t * 17)), 0); [setattr(o.scale, "x", 1 if math.sin(t * 13 + f * 3) > 0 else .05) for o, f in led]
    for o, x, y, q in hum: u = (t * .7 + q) % 1; o.location = (x + .9 * math.sin(q * 47) + .3 * math.sin(q * 20 + t), y - 1.5 + q * 2, 4.9 + u * 3.2 + .3 * math.sin(q * 31)); o.scale = (.35 + 1.1 * u, .35 + 1.1 * u, .3 + .8 * u)
DECORADOS["S"] = (S_, actS, ("#3a2050", .3))

# ================= D. En casa: buscar partida… error =================
D_ = vac((600, 0, 0)); cuarto(D_, 12, 9, 11, matimg("suelo_osc", .4, 0, False, (2, 2)), matimg("papel", .75, 0, False, (3, 2)), zoc="#d9d3c4"); caja((3.4, 1.9, 1.0), (0, 2.0, .6), mat("#4a7bd0", .8), D_, .22); caja((3.4, .7, 2.2), (0, 2.9, 1.6), mat("#4a7bd0", .8), D_, .25); [caja((.7, 2.0, 1.6), (x, 2.0, .9), mat("#3d69b5", .8), D_, .24) for x in (-1.9, 1.9)]
ventana(D_, -3.4, 4.4, 5.2, 2.3, 2.8, "noche", 1.1); lampara(D_, (3.7, 2.8, 1.2), e=110); cil(.5, 1.2, (3.7, 2.8, .6), mat("#8a5534", .5), D_); cale = [plano(1.5, 1.5, (2.9, 4.4, 5.6), matimg(f"y_d{k}", .6, .3), D_) for k in range(1, 8)]; tv = vac((0, -2.0, 0), D_)
tvb = vac((-1.0, 3.9, 6.6), D_); caja((5.0, .24, 2.9), (0, .14, 0), mat("#15161c", .3), tvb, .1); bus = [plano(4.7, 2.64, (0, 0, 0), matimg(f"y_busca{k}", .3, 1.1), tvb) for k in range(4)]; err = plano(4.7, 2.64, (0, -.01, 0), matimg("y_error", .3, 1.3), tvb); sol_ = plano(4.7, 2.64, (0, -.01, 0), matimg("y_solo", .3, 1.1), tvb); wif = plano(4.7, 2.64, (0, -.02, 0), matimg("y_wifi", .3, 1.2), tvb)
luz("AREA", (-4.4, -4.6, 6.8), 420, "#ffcf9a", 4, D_, (0, 1.6, 1.8)); lt = luz("AREA", (0, -2.8, 2.4), 200, "#7fb0ff", 2, D_, (0, 1.6, 2.4)); luz("AREA", (4.8, 1.0, 6), 220, "#c59aff", 3, D_, (0, 1.6, 2)); dH = Pj("hacker", D_, (0, 1.5, -.05), 0); TIPO["hacker"]; pizza = [caja((1.2, 1.2, .14), (-2.9 + .1 * k, -.2, .1 + k * .15), mat("#c98f55", .8), D_, .03, (0, 0, k * 13)) for k in range(6)]; mando = vac((0, -1.0, .56), dH.tr); caja((.9, .2, .4), (0, 0, 0), mat("#f4f4f8", .3), mando, .12); [caja((.26, .24, .44), (x, 0, -.14), mat("#f4f4f8", .3), mando, .1, (0, x * 30, 0)) for x in (-.38, .38)]
POSE["mando"] = dict(bi=(40, -14, 50), bd=(40, -14, 50), pi=(88, 86), pd=(88, 86), tr=(6, 0, 0)); W7 = FR[7]["w"]; E1, E2 = [TT[7] + w[1] - .05 for w in W7 if w[3] or w[0].lower().startswith("error")][:2]; B2 = pal(7, 5) - .1; PI = TT[12] + [w for w in FR[12]["w"] if w[0].lower().startswith("internet")][0][1] - .1
dH.poses = [(-9, "mando", 0), (E1, "sent_explica", .2), (B2, "mando", .2), (E2, "sent_movil", .2), (T12, "mando", 0), (PI, "sent_explica", .2)]; dH.emos = [(-9, "feliz", 0), (E1, "susto", .1), (B2, "nervio", .2), (E2, "pena", .15), (T12, "feliz", 0), (PI, "enfado", .15)]; dH.mira = [(-9, (0, .1), 0)]
def actD(t):
    dH.pon(t); oculto_ = dentro(t, T12, T12 + 99); d = 1 + min(6, int(cl((t - T7) / max(1, T8 - T7)) * 7)) if not oculto_ else 7
    for k, o in enumerate(cale): o.location.y = 4.4 if k + 1 == d and not oculto_ else 9
    e = dentro(t, E1, B2) or dentro(t, E2, T8 + .1); k = int(t * 5) % 4; [setattr(o.location, "y", 0 if (j == k and not e and not oculto_) else 9) for j, o in enumerate(bus)]; err.location.y = -.01 if e else 9; sol_.location.y = -.01 if oculto_ and t < PI else 9; wif.location.y = -.02 if oculto_ and t >= PI else 9; lt.data.color = lin("#ff5560" if e else "#ffb050" if oculto_ and t >= PI else "#7fb0ff")[:3]
    for k, o in enumerate(pizza): ver(o, oculto_ or (t - T7) > k * .55)
    ver(mando, not (dentro(t, E1, B2) or t >= E2 and t < T12 or t >= PI))
DECORADOS["D"] = (D_, actD, ("#38407c", .32))

# ================= O. El jefe: perdón y a la calle =================
O = vac((800, 0, 0)); cuarto(O, 13, 10, 11, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#3d5a8c", .8)); T10 = T10; at = vac((0, 0, 0), O); caja((2.2, 1.0, 2.0), (0, 0, 1.0), matimg("mesa", .35), at, .08); caja((2.5, 1.3, .16), (0, 0, 2.05), mat("#8f5a36", .3), at, .05); caja((2.0, .06, .6), (0, -.54, 1.3), mat("#ffffff", .4), at, .02); plano(1.9, .55, (0, -.58, 1.3), matimg("y_perdon", .5, .3), at); [(cil(.03, .7, (x, -.3, 2.4), mat("#23252f", .3), at, (16, 0, 0), bev=0), bola(.13, (x, -.42, 2.74), mat("#23252f", .5), at)) for x in (-.5, 0, .5)]
fl = [luz("POINT", (x, -5, 3.4), 0, "#ffffff", .3, O) for x in (-3, 3)]; per = [Pj(k, O, (x, -3.6, 0), 180, .95) for k, x in (("fan1", -2.5), ("fan4", 2.5))]; [q.__setattr__("poses", [(-9, "apunta", 0)]) for q in per]; [caja((.7, .5, .5), (0, -.3, -.1), mat("#15161c", .3), q.mano["d"], .08) for q in per]
pu = vac((3.6, 4.7, 0), O); caja((3.2, .3, 5.6), (0, .1, 2.8), mat("#f4efe2", .5), pu, .05); caja((2.7, .3, 5.2), (0, -.02, 2.6), mat("#8a5534", .4), pu, .05); bola(.14, (-1.0, -.25, 2.5), mat("#ffd23f", .25, .8), pu); caja((2.6, .16, .95), (0, -.05, 6.3), mat("#ffffff", .4), pu, .05); plano(2.45, .85, (0, -.15, 6.3), matimg("y_fuera", .4, 1.1), pu); ventana(O, -3.4, 4.9, 4.4, 4.0, 3.4, "dia", 1.0); planta(O, (-5.6, 3.8, 0), 1.3)
luz("AREA", (-4.4, -4.6, 6.8), 620, "#ffe9cf", 4, O, (0, 1.6, 2.4)); luz("AREA", (5.4, -3.4, 5.8), 330, "#9fd6ff", 3, O, (0, 1.4, 2.4)); je = Pj("jefe", O, (0, 1.0, 0), 0, 1.06); je.voz = "J"; cb = vac((0, -1.05, .3), je.tr); caja((1.5, 1.0, .9), (0, 0, 0), mat("#c98f55", .7), cb, .04); caja((.16, .5, .6), (.3, 0, .6), mat("#3fa7ff", .4), cb, .04, (0, 14, 0)); planta(cb, (-.3, 0, .2), .5)
je.poses = [(-9, "triste", 0), (T8 + .3, "explica", .3), (T10, "ofrece", 0), (T11, "ofrece", 0)]; POSE["caja"] = dict(bi=(38, 4, 46), bd=(38, 4, 46)); je.poses[2:] = [(T10, "caja", 0)]; je.emos = [(-9, "nervio", 0), (T10, "pena", 0), (T11 + .5, "pillo", .3)]; je.mira = [(-9, (0, -.2), 0), (T8 + .5, (.7, 0), .2), (T8 + 1.0, (-.7, 0), .2), (T10, (0, -.3), 0), (T11, (0, .1), .2)]; je.sitio = [(-9, (0, 1.0, 0), 0), (T10, (-2.8, .8, 0), 0), (T10 + .1, (1.6, 1.0, 0), 2.6), (T11, (.6, .2, 0), 0)]; je.giros = [(-9, 0, 0), (T10, 58, 0), (T11, 4, 0)]; je.anda = [(T10 + .1, T10 + 2.7, 2.2)]; je.salta = [(T11 + .1, .25, .3)]
def actO(t):
    je.pon(t); pr = t < T9; ver(at, pr); ver(cb, not pr); [q.pon(t) for q in per]; [setattr(q.raiz.location, "z", 0 if pr else -60) for q in per]; [setattr(l.data, "energy", 900 if pr and math.sin(t * 9 + k * 2.4) > .86 else 0) for k, l in enumerate(fl)]; ver(pu, True)
DECORADOS["O"] = (O, actO, ("#bfe0ff", .34))

# ================= P. El viejo lleno, el nuevo vacío =================
P_ = vac((1000, 0, 0)); caja((50, 50, .3), (0, 6, -.15), mat("#79c46a", .8), P_, 0); plano(50, 40, (0, 20, 13), matimg("dia", .6, .95), P_)
def isla(x, c, img): v = vac((x, 2, 0), P_); cil(3.5, .7, (0, 0, .35), mat(c, .5), v, v=64, bev=.1); caja((3.6, .3, 1.8), (0, 2.6, 5.4), mat("#ffffff", .4), v, .1); plano(3.4, 1.62, (0, 2.42, 5.4), matimg(img, .4, .9), v); [cil(.1, 5, (a, 2.65, 2.5), mat("#ffffff", .4), v) for a in (-1.3, 1.3)]; return v
isla(-3.9, "#ffd23f", "y_viejo"); isla(3.9, "#a9b0c4", "y_nuevo"); vi = [Pj(["fan1", "fan2", "fan3", "fan4", "l1", "l2", "l3"][k % 7], P_, (-3.9 + math.cos(k * 2.4) * .75 * k ** .5, 1.8 + math.sin(k * 2.4) * .75 * k ** .5, .7), 180 * 0 + (k * 37) % 50 - 25, .72) for k in range(13)]; so = Pj("hacker", P_, (3.9, 1.4, .7), 0, .8); VN = pal(9, len(FR[9]["w"]) - 5) - .1; planti = bola(.55, (0, 0, 0), mat("#c9a062", .95), P_)
for k, q in enumerate(vi): q.poses = [(-9, "triunfo", 0)] + [(T9 + k * .1 + j * .8, n, .25) for j, n in enumerate(("manos_arriba", "triunfo", "explica", "triunfo", "manos_arriba", "triunfo", "triunfo", "explica"))]; q.emos = [(-9, "feliz", 0)]; q.salta = [(T9 + k * .09 + j * .64, .55, .42) for j in range(12)]
so.poses = [(-9, "pie", 0), (VN + 1.0, "triste", .4)]; so.emos = [(-9, "nervio", 0), (VN + 1.0, "pena", .3)]; so.mira = [(-9, (0, 0), 0), (VN + .2, (-1, 0), .25), (VN + .7, (1, 0), .25)]; luz("AREA", (-8, -10, 13), 2000, "#fff0d2", 6, P_, (0, 1, 2)); luz("AREA", (9, -7, 9), 900, "#a9d0ff", 6, P_, (0, 1, 2))
def actP(t): [q.pon(t) for q in vi]; so.pon(t); u = (t - VN) * 1.5; planti.location = (7.5 - u * 1.6, -.9, .5 + abs(math.sin(u * 2.4)) * .5); planti.rotation_euler = (0, -u * 3, 0)
DECORADOS["P"] = (P_, actP, ("#cfe6ff", .5))

m5 = TT[5] + FR[5]["d"] * .55
PLANOS = [
 (0, FU, "V", cam((-.6, -9.6, 2.6), (.1, -7.8, 2.9), (0, .5, 2.9), (0, .5, 3.0), 32, 34, 3)),
 (FU, T1, "V", cam((.8, -6.2, 3.2), (.2, -7.4, 3.0), (0, .4, 2.7), (0, .5, 2.8), 34, 33, 3)),
 (T1, T2, "I", cam((.8, -8.6, 2.2), (-.2, -7.4, 3.0), (0, 1, 2.8), (0, 1, 2.8), 32, 33, 3)),
 (T2, TT[2] + FR[2]["d"] * .5, "V", cam((-4.0, -15.0, 6.5), (-1.5, -14.2, 7.2), (0, -1, 3.2), (0, 0, 3.4), 30, 30, 6)),
 (TT[2] + FR[2]["d"] * .5, T3, "V", cam((1.4, -12.6, 6.6), (0, -14.2, 8.0), (0, 0, 3.4), (0, 0, 3.6), 32, 30, 6)),
 (T3, T4, "V", cam((.9, -4.6, 2.9), (.3, -3.3, 2.9), (0, .8, 2.6), (0, .8, 2.75), 34, 38, 2)),
 (T4, T5, "V", cam((-2.4, -6.4, 4.4), (-1.4, -5.0, 4.0), (0, 2.6, 2.8), (0, 2.6, 2.9), 31, 32, 3)),
 (T5, m5, "S", cam((-.5, -5.2, 3.0), (0, -4.0, 3.2), (0, 2, 3.0), (0, 2, 3.2), 31, 32, 3)),
 (m5, T6, "S", cam((.8, -2.8, 2.2), (.2, -2.2, 2.5), (0, 3, 3.7), (0, 4, 3.8), 32, 32, 3)),
 (T6, T7, "V", cam((.5, -4.4, 2.7), (.1, -3.4, 2.8), (0, 0, 2.7), (0, 0, 2.8), 36, 39, 2)),
 (T7, B2, "D", cam((-.6, -7.6, 2.9), (-.2, -6.8, 3.1), (-.3, 2, 3.9), (-.3, 2, 4.0), 31, 32, 4)),
 (B2, E2, "D", cam((1.3, -3.6, 3.0), (.8, -2.9, 2.9), (0, 1.4, 2.6), (0, 1.4, 2.65), 36, 38, 2)),
 (E2, T8, "D", cam((-.3, -7.0, 3.1), (-.3, -7.9, 3.2), (-.3, 2, 4.0), (-.3, 2, 4.0), 32, 31, 4)),
 (T8, TT[8] + FR[8]["d"] * .5, "O", cam((-.6, -8.6, 3.6), (0, -7.4, 3.4), (0, .8, 2.7), (0, .8, 2.7), 32, 33, 3)),
 (TT[8] + FR[8]["d"] * .5, T9, "O", cam((.6, -3.4, 3.3), (.3, -2.7, 3.3), (0, .9, 3.0), (0, .9, 3.05), 38, 40, 2)),
 (T9, VN, "P", cam((-5.0, -9.4, 3.8), (-3.4, -8.4, 3.6), (-3.9, 2, 3.0), (-3.8, 2, 3.1), 31, 32, 5)),
 (VN, T10, "P", cam((1.4, -8.8, 3.4), (3.7, -7.0, 3.0), (2.6, 2, 3.0), (3.9, 1.6, 2.9), 31, 33, 4, out)),
 (T10, T11, "O", cam((-2.4, -8.0, 3.2), (.4, -7.4, 3.2), (-1.6, 1, 3.0), (1.6, 1.4, 3.3), 32, 32, 4)),
 (T11, T12, "O", cam((.9, -4.2, 3.2), (.7, -3.2, 3.2), (.6, .2, 2.8), (.6, .2, 2.9), 36, 38, 2)),
 (T12, PI, "D", cam((.4, -7.8, 3.0), (-.2, -6.9, 3.1), (-.3, 2, 3.9), (-.3, 2, 4.0), 31, 32, 4)),
 (PI, T13, "D", cam((-.9, -7.0, 2.7), (-.5, -6.4, 2.8), (-.3, 2, 4.0), (-.3, 2, 4.0), 32, 33, 4)),
 (T13, T14, "V", cam((-.4, -8.4, 2.3), (0, -6.6, 2.8), (0, 2, 2.9), (0, 3, 2.9), 32, 32, 4)),
 (T14, FIN + 9, "I", cam((0, -11.0, 2.8), (0, -9.8, 3.0), (0, 0, 3.2), (0, -.6, 3.1), 31, 32, 4, out)),
]
