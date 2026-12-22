# Escenas del piloto (Half-Life 2). Se ejecuta dentro de _v2/motor.py. Medidas: un personaje mide ~3,8. La cámara mira hacia +Y.
rn = random.Random(7); FR = PLAN["frases"]; TT = [f["t0"] for f in FR]; FIN = PLAN["dur"]
def pal(i, n):   # momento en que se dice la palabra n (0…) de la frase i
    return TT[i] + FR[i]["w"][n][1]
def dentro(t, a, b): return a <= t < b
def ver(o, si):
    """Esconde moviéndolo lejos (hide_render lo gestiona el motor por decorado)."""
    if "y0" not in o: o["y0"] = o.location.z
    o.location.z = o["y0"] if si else -60
def cuarto(g, ancho, fondo, alto, suelo, pared, rep=(2, 2), zoc="#f1ead8"):
    me = plano(ancho, fondo, (0, 0, 0), suelo, g, (0, 0, 0)); caja((ancho, .3, alto), (0, fondo / 2 + .15, alto / 2), mat("#20233f"), g, 0)
    plano(ancho, alto, (0, fondo / 2 - .01, alto / 2), pared, g)
    for x in (-1, 1): plano(fondo, alto, (x * ancho / 2, 0, alto / 2), pared, g, (90, 0, -90 * x))
    caja((ancho, .12, .36), (0, fondo / 2 - .06, .18), mat(zoc, .5), g, .03); [caja((.12, fondo, .36), (x * (ancho / 2 - .06), 0, .18), mat(zoc, .5), g, .03) for x in (-1, 1)]
def ventana(g, x, y, z, w, h, img, em, marco="#f4efe2"):
    plano(w, h, (x, y, z), matimg(img, .4, em), g); m = mat(marco, .45)
    for dx in (-w / 2, 0, w / 2): caja((.16 if dx else .09, .22, h + .2), (x + dx, y - .08, z), m, g, .03)
    for dz in (-h / 2, h / 2): caja((w + .3, .26, .18), (x, y - .1, z + dz), m, g, .03)
    caja((w + .6, .5, .12), (x, y - .22, z - h / 2 - .1), m, g, .04)
def monitor(p, pos, imgs, giro=0, s=1.0, crt=True, em=1.7):
    """Monitor antiguo con varias pantallas posibles: devuelve {nombre: plano}."""
    v = vac(pos, p, (0, 0, giro)); v.scale = (s,) * 3; b = mat("#cfc6b0", .5) if crt else mat("#16171d", .35)
    caja((1.75, .5, 1.42), (0, .1, 1.0), b, v, .12)
    if crt: caja((1.3, .8, 1.05), (0, .62, 1.0), b, v, .2)
    caja((1.5, .06, 1.16), (0, -.14, 1.02), mat("#0c0d12", .3), v, .05); cil(.12, .3, (0, .3, .2), b, v); caja((.9, .7, .1), (0, .25, .05), b, v, .04); bola(.03, (.7, -.17, .4), mat("#4dff88", .3, 0, 6), v)
    return {n: plano(1.38, 1.035, (0, -.175 - .001 * k, 1.02), matimg(n, .3, em), v) for k, n in enumerate(imgs)}
def elige(ps, n):
    for k, o in ps.items():
        if "x0" not in o: o["x0"] = o.location.y
        o.location.y = o["x0"] if k == n else 5
def teclado(p, pos, giro=0):
    v = vac(pos, p, (0, 0, giro)); caja((1.2, .44, .07), (0, 0, 0), mat("#d9d2c0", .5), v, .03)
    for f in range(4):
        for c in range(12): caja((.075, .075, .05), (-.5 + c * .091, -.14 + f * .093, .05), mat("#fbf8ee" if (c + f) % 7 else "#ff8a5c", .5), v, .015, seg=1)
def telefono(p, pos): v = vac(pos, p); caja((.6, .5, .18), (0, 0, .1), mat("#c4303a", .25), v, .08); caja((.72, .18, .14), (0, .04, .28), mat("#c4303a", .25), v, .07); return v
def auricular(pj, color="#c4303a"):
    v = vac((.86, -.12, .56), pj.cab, (-22, 0, 0)); caja((.16, .17, .98), (.04, 0, 0), mat(color, .25), v, .07); [caja((.24, .26, .24), (-.03, 0, z), mat(color, .25), v, .09) for z in (-.44, .44)]; return v
def disco(p, pos, rot=(90, 0, 0), r=.42): v = vac(pos, p); cil(r, .035, (0, 0, 0), mat("#d8ecff", .08, 1), v, rot, bev=.01); cil(r * .3, .05, (0, 0, 0), mat("#ffd23f", .3, 0, 2.5), v, rot, bev=.01); return v
def lampara(p, pos, color="#ffb866", e=120): v = vac(pos, p); cil(.22, .06, (0, 0, .03), mat("#2b2d3a", .3), v); cil(.035, .8, (0, 0, .42), mat("#c9a24a", .2, 1), v, bev=0); cil(.42, .42, (0, 0, .95), mat("#ffd9a0", .6, 0, 2.2), v, r2=.24); luz("POINT", (0, 0, .75), e, color, .2, v); return v
def planta(p, pos, s=1):
    v = vac(pos, p); v.scale = (s,) * 3; cil(.36, .6, (0, 0, .3), mat("#d9734a", .6), v, r2=.44)
    for k in range(11): a = k * 2.4; caja((.22, .06, 1.0 + .3 * (k % 3)), (math.cos(a) * .26, math.sin(a) * .26, 1.0), mat(["#3f9d5a", "#58b86c", "#2f8049"][k % 3], .5), v, .03, (math.sin(a) * 32, -math.cos(a) * -32, 0))
def libros(p, pos, n=9, w=.16):
    x = 0
    for k in range(n): h = .5 + .25 * rn.random(); a = w * (.7 + .8 * rn.random()); caja((a, .46, h), (pos[0] + x, pos[1], pos[2] + h / 2), mat(rn.choice(["#e85d4a", "#f2b43c", "#3fa796", "#5b6ee1", "#efe6d2", "#a458b8", "#2d3250"]), .6), p, .02); x += a + .015
def silla(p, pos, giro, c="#e23b45"):
    v = vac(pos, p, (0, 0, giro)); caja((1.2, 1.1, .22), (0, 0, 1.02), mat(c, .6), v, .1); caja((1.1, .24, 1.5), (0, .56, 1.86), mat(c, .6), v, .11); cil(.08, .8, (0, 0, .55), mat("#23252f", .3, .6), v); [caja((.6, .12, .1), (math.cos(k * 1.257) * .32, math.sin(k * 1.257) * .32, .12), mat("#23252f", .4), v, .04, (0, 0, k * 72)) for k in range(5)]; return v

DECORADOS = {}
# ================= A. Cuarto del hacker (noche) =================
A = vac((0, 0, 0)); cuarto(A, 11, 9, 11, matimg("suelo_osc", .4, 0, False, (2, 2)), matimg("papel", .75, 0, False, (3, 2)), zoc="#d9d3c4")
ventana(A, 2.7, 4.46, 4.3, 2.5, 2.9, "noche", 1.1)
gotas = [caja((.018, .018, .26), (1.5 + rn.random() * 2.4, 4.38, 3), mat("#cfe2ff", .1, 0, 1.2), A, 0) for _ in range(26)]; gz = [rn.random() for _ in gotas]
caja((4.6, 1.7, .16), (-1.6, 3.2, 1.72), matimg("mesa", .35), A, .05); [caja((.16, 1.5, 1.66), (x, 3.2, .83), mat("#2b2d3a", .4), A, .04) for x in (-3.75, .55)]; caja((1.1, 1.3, 1.3), (-3.1, 3.3, .85), mat("#8a5534", .5), A, .05); [caja((.9, .08, .34), (-3.1, 2.62, .5 + k * .42), mat("#a56a42", .5), A, .04) for k in range(3)]
mA1 = monitor(A, (-1.7, 3.35, 1.8), ["p_codigo", "p_acceso", "p_filtrado"] + [f"p_copia{k}" for k in range(11)]); mA2 = monitor(A, (-3.35, 3.2, 1.8), ["p_datos"], 26, .82); mA3 = monitor(A, (-.05, 3.2, 1.8), ["p_codigo"], -26, .82)
teclado(A, (-1.7, 2.65, 1.84)); lampara(A, (.42, 3.5, 1.8)); luzpan = luz("AREA", (-1.7, 2.9, 2.9), 60, "#57ffc0", 1.4, A, (-1.7, 0, 2.6))
for x, z, k in ((-4.3, 4.9, "c_nave"), (-2.75, 5.15, "c_robot")): plano(1.25, 1.75, (x, 4.45, z), matimg(k, .5), A, (90, 0, 0)); caja((1.37, .05, 1.87), (x, 4.48, z), mat("#15161f", .4), A, .02)
caja((3.0, .7, .1), (-.4, 4.15, 5.0), mat("#8a5534", .5), A, .03); libros(A, (-1.7, 4.15, 5.05), 8); cil(.2, .5, (.4, 4.15, 5.3), mat("#ffd23f", .25, 1), A, r2=.3); bola(.24, (.85, 4.1, 5.3), mat("#ff5d8f", .3), A)
caja((3.0, 4.2, .6), (3.7, .7, .55), mat("#5a3a26", .5), A, .08); caja((2.8, 4.0, .5), (3.7, .7, .98), mat("#f3eee2", .8), A, .2); caja((2.9, 2.7, .5), (3.7, .0, 1.12), mat("#e2574c", .85), A, .22); caja((1.7, .8, .4), (3.7, 2.2, 1.4), mat("#ffffff", .8), A, .18, (12, 0, 4)); caja((3.0, .2, 1.8), (3.7, 2.85, 1.2), mat("#5a3a26", .5), A, .08)
cil(2.0, .05, (-.7, .5, .03), mat("#e8b84a", .95), A, bev=.02, v=64); cil(1.5, .06, (-.7, .5, .035), mat("#d4574a", .95), A, bev=.02, v=64); cil(.9, .07, (-.7, .5, .04), mat("#f3ead2", .95), A, bev=.02, v=64)
silA = silla(A, (-1.7, 1.7, 0), 180)
for x, y, c in ((-3.9, 1.2, "#3fa7ff"), (-4.3, .7, "#ff5d5d"), (-3.6, .3, "#3fa7ff")): cil(.13, .38, (x, y, .2), mat(c, .25, .5), A)
caja((1.5, 1.5, .16), (-4.0, -.9, .1), mat("#c98f55", .8), A, .03, (0, 0, 18)); caja((.9, .5, .06), (-3.9, -.8, .22), mat("#e8b84a", .7), A, .03, (0, 0, 30))
tira = [caja((10.6, .07, .07), (0, 4.4, 6.95), mat("#a44bff", .3, 0, 9), A, 0)]
cam_l = luz("AREA", (-3.4, -4, 6.6), 340, "#c9cfff", 4, A, (-1, 2, 1.8)); luz("AREA", (4.6, -2.5, 6.4), 420, "#ffc49a", 3, A, (0, 2, 2)); luz("AREA", (2.7, 3.9, 4.6), 70, "#9db8ff", 2, A, (0, -1, 1))
polA = luz("AREA", (-5.0, -2.5, 4.6), 0, "#2a55ff", 2, A, (0, 1.5, 2.2)); polB = luz("AREA", (5.0, -2.5, 4.6), 0, "#ff2430", 2, A, (0, 1.5, 2.2))
hA = Pj("hacker", A, (-1.7, 1.45, 0), 180); hA.voz = "H"; discoA = disco(hA.mano["d"], (0, -.2, -.35)); telA = auricular(hA, "#e8e2d2")
p1 = Pj("poli", A, (-6.6, -1.6, 0), 60, 1.06); p2 = Pj("poli2", A, (6.6, -1.8, 0), -60, 1.0); linA = [caja((.16, .5, .16), (0, -.3, -.1), mat("#15161c", .3), q.mano["d"], .05) for q in (p1, p2)]; [cil(.12, .06, (0, -.6, -.1), mat("#fff6d8", .2, 0, 12), q.mano["d"], (90, 0, 0)) for q in (p1, p2)]
D13 = TT[12] + FR[12]["d"] - .9   # entrada de la policía
SENT = (-1.7, 1.75, -.02); DE_PIE = (-1.1, .2, 0)
hA.sitio = [(-9, DE_PIE, 0), (TT[0] + 1.55, SENT, 0), (TT[4] + 1.0, DE_PIE, .01), (TT[8] - .05, SENT, 0), (TT[10] - .02, (-2.2, .4, 0), 0), (TT[10] + .1, (.7, .5, 0), 1.7), (TT[10] + 2.3, (-1.0, .1, 0), 1.6), (D13 - 1.2, DE_PIE, 0)]
hA.giros = [(-9, 0, 0), (TT[0] + 1.55, 180, 0), (TT[4] + 1.0, 0, .01), (TT[8] - .05, 24, 0), (TT[10] - .02, 60, 0), (TT[10] + 1.6, -40, .4), (TT[10] + 3.6, 8, .4), (D13 - 1.2, 10, 0), (D13, 0, .2)]
hA.poses = [(-9, "manos_arriba", 0), (TT[0] + 1.55, "sentado", 0), (TT[0] + 2.0, "vigila_i", .28), (TT[0] + 3.0, "sentado", .3), (TT[2] - .1, "sentado", 0), (pal(2, 3) + .15, "vigila_d", .28), (pal(2, 5) - .1, "sentado", .1), (TT[4] + 1.0, "pie", 0), (TT[4] + 1.15, "triunfo", .3), (TT[8] - .05, "sentado", 0), (TT[8] + 1.1, "sent_explica", .3), (pal(8, 5) + .1, "sent_ofrece", .25), (TT[10] - .02, "movil", 0), (D13 - 1.2, "pie", 0), (D13 + .05, "manos_arriba", .22)]
hA.emos = [(-9, "susto", 0), (TT[0] + 1.55, "pillo", 0), (TT[2] + 1, "pillo", 0), (TT[4] + .9, "feliz", .1), (TT[8] - .05, "nervio", 0), (pal(8, 5), "feliz", .3), (TT[10] - .02, "feliz", 0), (D13 - 1.2, "feliz", 0), (D13, "susto", .1), (TT[13] - .1, "nervio", .3)]
hA.mira = [(-9, (0, 0), 0), (.5, (-1, .1), .15), (1.0, (1, .1), .15), (TT[8], (0, -.2), 0), (pal(8, 4), (.7, 0), .2), (pal(8, 5), (0, .1), .2), (TT[10], (0, .2), 0), (D13, (-1, 0), .12), (D13 + .5, (1, 0), .12), (TT[13], (0, .1), .2)]
hA.anda = [(TT[10] + .1, TT[10] + 1.8, 2.6), (TT[10] + 2.3, TT[10] + 3.9, 2.6)]; hA.salta = [(TT[4] + 1.25, .75, .42), (TT[4] + 1.75, .55, .38)]; hA.tiembla = [(-9, TT[0] + 1.5, 1.2), (D13, D13 + 2.4, 1.2)]
for q, x, g in ((p1, -2.95, 48), (p2, 1.35, -48)):
    q.sitio = [(-9, (x, -.3, 0), 0), (TT[0] + 1.55, (x * 3, -1.9, 0), 0), (D13 - .02, (x * 2.6, -1.6, 0), 0), (D13, (x, -.3, 0), .5)]; q.giros = [(-9, g + 90 * (1 if x < 0 else -1) * .55, 0)]; q.poses = [(-9, "apunta", 0)]; q.emos = [(-9, "enfado", 0), (TT[13] + 1.4, "serio", .2)]; q.anda = [(D13, D13 + .5, 4)]
def actA(t):
    silA.rotation_euler.z = R(24 if dentro(t, TT[8] - .06, TT[10] - .03) else -30 if t >= TT[10] - .03 else 180)
    for q in (hA, p1, p2): q.pon(t)
    for o, z in zip(gotas, gz): o.location.z = 5.6 - ((t * 1.5 + z) % 1) * 2.7
    ra = t < TT[0] + 1.55 or t >= D13 - .05; polA.data.energy = 520 * (math.sin(t * 9) > 0) * ra; polB.data.energy = 520 * (math.sin(t * 9) <= 0) * ra; cam_l.data.energy = 330 if ra else 640
    elige(mA1, "p_acceso" if dentro(t, pal(2, 5) - .1, TT[3]) else f"p_copia{int(cl((t - TT[4]) / 1.0) * 10)}" if dentro(t, TT[4] - .2, TT[5]) else "p_codigo")
    luzpan.data.energy = 60 + 8 * math.sin(t * 7) + (90 if dentro(t, pal(2, 5) - .1, TT[3]) else 0); ver(discoA, dentro(t, TT[4] + 1.0, TT[5]) or t < 0); ver(telA, dentro(t, TT[10] - .05, TT[11]))
    if dentro(t, TT[0] + 1.55, TT[4]) or dentro(t, TT[8] - .1, TT[8] + 1): b = hA.b; [e.__setattr__("rotation_euler", (R(-52 + 9 * math.sin(t * 24 + k * 2)), 0, 0)) for k, (h, e, x) in enumerate(b.values())] if t < TT[4] else None
DECORADOS["A"] = (A, actA, ("#2b3570", .32))

# ================= B. La red de Valve por dentro: pasillo de servidores =================
Bz = vac((200, 0, 0)); caja((9, 34, .3), (0, 9, -.15), mat("#0d1430", .12, .3), Bz, 0); caja((9, 34, .3), (0, 9, 6.6), mat("#0a0f26", .6), Bz, 0); leds = []
for k in range(8):
    for x in (-1, 1):
        y = k * 2.1 - .5; caja((1.4, 1.9, 5.4), (x * 2.9, y, 2.7), mat("#1b2350", .35, .3), Bz, .06); caja((.06, 1.66, 5.0), (x * 2.18, y, 2.7), mat("#080c1e", .3), Bz, .02)
        for f in range(9):
            for c in range(4): leds.append((caja((.05, .16, .09), (x * 2.13, y - .54 + c * .36, .7 + f * .5), mat(["#35e0ff", "#4dff9d", "#ffb52e", "#ff4f7b"][(k * 3 + f + c) % 4], .3, 0, 7), Bz, .01, seg=1), rn.random() * 6))
    caja((.12, .16, .08), (0, k * 2.1 - .5, 6.4), mat("#35e0ff", .3, 0, 8), Bz, 0); caja((3.2, .1, .06), (0, k * 2.1 - 1.4, 6.42), mat("#35a0ff", .3, 0, 9), Bz, 0)
for x in (-1.72, 1.72): caja((.06, 17, .05), (x, 6.6, .03), mat("#35e0ff", .3, 0, 8), Bz, 0)
YP = 14.6; caja((9, .5, 6.8), (0, YP + .5, 3.3), mat("#141b40", .4), Bz, 0); caja((3.9, .5, 5.0), (0, YP + .3, 2.5), mat("#ffd23f", .3, .2), Bz, .1); plano(3.2, 4.5, (0, YP + .02, 2.3), mat("#fff1c2", .3, 0, 9), Bz)
hojas = [caja((1.66, .24, 4.6), (x * .82, YP - .1, 2.3), mat("#2c3a86", .3, .4), Bz, .06) for x in (-1, 1)]; cand = vac((0, YP - .3, 2.5), Bz); caja((.9, .24, .74), (0, 0, 0), mat("#ffd23f", .25, .7), cand, .12); [caja((.12, .14, .5), (x, 0, .5), mat("#d9dde8", .2, 1), cand, .05) for x in (-.26, .26)]; caja((.64, .14, .14), (0, 0, .74), mat("#d9dde8", .2, 1), cand, .06)
luzB = luz("AREA", (0, YP - .8, 2.6), 0, "#ffdf94", 3, Bz, (0, 0, 2)); luz("AREA", (0, -3.5, 5.6), 160, "#7fa8ff", 3, Bz, (0, 4, 2)); luz("AREA", (0, 4, 6.2), 220, "#5c8bff", 4, Bz, (0, 4.2, 0)); luz("AREA", (2, 4.4, 5), 130, "#ff8be0", 2, Bz, (0, 7.4, 2))
hB = Pj("hacker", Bz, (0, 7.4, 0), 180); hB.voz = "H"; AB = pal(2, 6); T3 = TT[3]
hB.sitio = [(-9, (0, 5.4, 0), 0), (AB - .5, (0, 7.6, 0), 1.6), (T3 - .02, (0, 8.6, 0), 0)]; hB.giros = [(-9, 180, 0), (T3 - .02, 14, 0)]; hB.anda = [(AB - .5, AB + 1.1, 2.4)]
hB.poses = [(-9, "pie", 0), (AB + 1.1, "explica", .3), (T3 - .02, "susurra", 0)]; hB.emos = [(-9, "pillo", 0), (T3 - .02, "pillo", 0)]; hB.mira = [(-9, (0, 0), 0), (T3, (-.8, .1), 0), (T3 + .55, (.8, .1), .2), (T3 + 1.0, (0, 0), .2)]
def actB(t):
    hB.pon(t); u = su((t - AB) / .9); [setattr(h.location, "x", x * (.82 + 1.62 * u)) for h, x in zip(hojas, (-1, 1))]; cand.location.z = 2.5 - 9 * max(0, t - AB + .1) ** 2; cand.rotation_euler = (0, R(-70 * cl(t - AB)), 0)
    luzB.data.energy = 1500 * u; [setattr(o.scale, "x", 1 if math.sin(t * 5 + f * 3) > -.4 else .02) for o, f in leds]
DECORADOS["B"] = (Bz, actB, ("#16205a", .22))

# ================= E. Todo internet: muro de pantallas =================
E = vac((400, 0, 0)); caja((60, 40, .3), (0, 8, -3.4), mat("#0b1030", .1, .3), E, 0); pant = []
for f in range(7):
    for c in range(9):
        x = (c - 4) * 2.15; z = f * 1.62 - .9; y = 7 - .07 * x * x; v = vac((x, y, z), E, (0, 0, -x * 5.2)); caja((1.95, .3, 1.42), (0, .12, 0), mat("#1a2050", .35), v, .1)
        a = plano(1.76, 1.24, (0, -.045, 0), matimg("p_datos", .3, .8), v); b = plano(1.76, 1.24, (0, -.05, 0), matimg("p_filtrado", .3, 1.5), v); pant.append((v, a, b, ((x) ** 2 + (z - 3.6) ** 2) ** .5))
vol = [(disco(E, (0, 0, 3), (90, 0, 0), .5), rn.random() * 6.28, .7 + rn.random(), rn.random()) for _ in range(34)]; dG = disco(E, (0, 1, 3.6), (90, 0, 0), 1.15)
luz("AREA", (0, -5, 9), 700, "#a9b8ff", 6, E, (0, 5, 3)); rojo = luz("AREA", (0, -2, 1), 0, "#ff3040", 6, E, (0, 7, 4)); T5 = TT[5]; I5 = pal(5, 5) - .1
def actE(t):
    r = max(0, (t - T5 - .75)) * 6.2
    for v, a, b, d in pant: on = r > d; b.location.y = -.05 if on else .4; k = cl((r - d) / 1.3); s = 1 + .14 * math.sin(k * math.pi) if on else 1; v.scale = (s, 1, s)
    rojo.data.energy = 900 * cl(r / 8); u = back((t - T5) / .45); dG.scale = (u,) * 3; dG.rotation_euler = (R(14 * math.sin(t * 2)), 0, (t - T5) * 4.2); dG.location.z = 3.6 + .12 * math.sin(t * 4)
    for o, a, v, q in vol: k = max(0, t - T5 - .7 - q * 1.1); o.location = (math.cos(a) * k * 5.4 * v, 1 - k * 2.6 * v, 3.6 + math.sin(a) * k * 5.4 * v); o.scale = (min(1, k * 4) + .001,) * 3; o.rotation_euler = (t * 3 * v, t * 4, a)
DECORADOS["E"] = (E, actE, ("#1a2266", .3))

# ================= C. Despacho del jefe (día) =================
O = vac((600, 0, 0)); cuarto(O, 13, 10, 11, matimg("suelo_claro", .35, 0, False, (2, 2)), mat("#3f8f8a", .8)); caja((13, .1, 2.2), (0, 4.93, 1.3), mat("#2f6d6a", .6), O, .02)
ventana(O, 0, 4.9, 4.4, 6.4, 3.4, "dia", 1.1)
for x in (-5.2, 5.2): caja((2.0, .8, 5.4), (x, 4.4, 2.7), mat("#8a5534", .45), O, .05); [(caja((1.8, .5, .1), (x, 4.05, .7 + k * 1.25), mat("#b87a4c", .5), O, .02), libros(O, (x - .75, 4.05, .76 + k * 1.25), 7)) for k in range(4)]
mesaC = vac((0, 1.3, 0), O); caja((4.8, 1.9, .2), (0, 0, 1.8), matimg("mesa", .25), mesaC, .06); caja((4.3, .2, 1.6), (0, -.7, .9), mat("#7a4428", .45), mesaC, .05); [caja((.3, 1.6, 1.7), (x, 0, .87), mat("#7a4428", .45), mesaC, .05) for x in (-2.15, 2.15)]; caja((1.5, .04, .5), (0, -.82, 1.1), mat("#ffd23f", .25, .8), mesaC, .02)
mC = monitor(O, (2.05, 1.75, 1.9), ["p_datos"], 146, .85, False); teclado(O, (1.0, 1.9, 1.95), 165); telC = telefono(O, (-1.7, 1.2, 1.9)); taza = vac((-.9, .85, 1.9), O); cil(.17, .32, (0, 0, .16), mat("#ff8a3c", .3), taza); lampara(O, (-2.2, 1.95, 1.9), e=40)
papeles = [(caja((.62, .82, .012), (-.5 + rn.random() * 1.6, .7 + rn.random() * .9, 1.92 + k * .012), mat("#ffffff" if k % 3 else "#fff0b8", .7), O, 0, (0, 0, rn.random() * 60)), rn.random() * 2 - 1, rn.random(), rn.random()) for k in range(16)]; pz = [tuple(o.location) for o, *_ in papeles]
planta(O, (-3.5, 3.7, 0), 1.25); planta(O, (3.5, 3.7, 0), 1.1); cil(3.0, .05, (0, .2, .03), mat("#d8a13c", .95), O, v=64); cil(2.5, .06, (0, .2, .035), mat("#24505c", .95), O, v=64); caja((2.3, .1, 1.5), (-5.0 + 8.6, 4.86, 0), mat("#fff", .5), O, .02) if False else None
sol = luz("AREA", (0, 4.4, 5.2), 420, "#fff0d0", 4, O, (0, -2, 1)); luz("AREA", (-4.4, -4.6, 6.6), 520, "#ffe9cf", 4, O, (0, 1.6, 2.4)); luz("AREA", (5, -3.4, 5.6), 260, "#9fd6ff", 3, O, (0, 1.8, 2.6))
jC = Pj("jefe", O, (0, 2.75, 0), 0, 1.08); jC.voz = "J"; telCm = auricular(jC); hC = Pj("hacker", O, (-1.5, -1.0, 0), 160); cv = vac((0, -.2, -.3), hC.mano["d"]); caja((.95, .03, 1.2), (0, 0, 0), mat("#ffffff", .6), cv, 0); [caja((.7, .04, .07), (0, -.01, .3 - k * .2), mat("#5b6ee1", .6), cv, 0) for k in range(4)]
ag = [Pj("agente", O, (3.9, .9, 0), -16, 1.02), Pj("agente2", O, (5.4, 1.5, 0), -22, .98)]; T6, T7, T9, T11, T12 = TT[6], TT[7], TT[9], TT[11], TT[12]
gra = vac((4.6, -.35, 0), O); caja((2.7, .9, .14), (0, 0, 1.55), mat("#3a3d4c", .4), gra, .04); [caja((.12, .8, 1.5), (x, 0, .75), mat("#23252f", .4), gra, .03) for x in (-1.2, 1.2)]; caja((1.7, .3, 1.15), (0, .1, 2.22), mat("#9aa0b4", .3, .6), gra, .08); bob = [cil(.4, .1, (x, -.1, 2.35), mat("#1b1c24", .3), gra, (90, 0, 0)) for x in (-.42, .42)]; [caja((.1, .13, .3), (0, 0, z), mat("#e9e9ee", .3), b, .02) for b in bob for z in ()]
for b in bob: [caja((.1, .24, .11), (math.cos(k * 2.094) * .22, math.sin(k * 2.094) * .22, .03), mat("#f2f2f5", .3), b, .03, (0, 0, k * 120 + 90)) for k in range(3)]
cfbi = vac((4.6, -.62, 1.02), O); plano(1.7, .78, (0, -.1, 0), matimg("c_fbi", .4, .35), cfbi); caja((1.84, .1, .9), (0, 0, 0), mat("#ffd23f", .3, .6), cfbi, .03); foco = luz("SPOT", (4.6, -2.8, 6.8), 0, "#fff2d6", .4, O, (4.6, .9, 2), 60); G6 = T6 + .28
jC.poses = [(-9, "manos_arriba", 0), (T6 - .02, "golpe_arriba", 0), (T6 + .14, "golpe", .12), (T6 + .7, "enfado", .3), (T7 - .02, "enfado", 0), (pal(7, 6), "senala", .2), (T9 - .05, "movil", 0), (T11, "movil", 0), (T12, "ofrece", .25)]
jC.emos = [(-9, "susto", 0), (T6 - .02, "enfado", 0), (T7, "enfado", 0), (T7 + .8, "serio", .2), (pal(7, 6), "susto", .15), (T9 - .05, "feliz", 0), (T9 + FR[9]["d"] - .5, "pillo", .2), (T11, "pillo", 0), (T12, "pillo", 0)]
jC.mira = [(-9, (-.6, -.2), 0), (T6, (0, 0), 0), (T7 + .5, (1, -.3), .2), (T9, (0, .1), 0), (T11, (0, 0), 0), (T11 + .9, (1, 0), .3)]; jC.tiembla = [(T6 + .1, T6 + 1.2, 1.6)]
hC.poses = [(-9, "ofrece", 0)]; hC.emos = [(-9, "feliz", 0)]; hC.salta = [(TT[0] + 4.1, .35, .35)]
for q in ag: q.poses = [(-9, "casco", 0)]; q.emos = [(-9, "serio", 0), (T11 + 2.0, "pillo", .3)]; q.mira = [(-9, (-.4, 0), 0), (T11 + 2.0, (0, .1), .3)]
bil = vac((0, -.25, -.4), jC.mano["d"]); caja((1.15, .04, .6), (0, 0, 0), mat("#ffffff", .4), bil, .02); caja((1.15, .05, .16), (0, 0, .22), mat("#2f7dff", .4), bil, .01); caja((.5, .055, .08), (-.2, 0, -.05), mat("#e23b45", .4), bil, .02)
def actC(t):
    jC.pon(t); f = dentro(t, T11 - .1, T12 + 3); [ver(q.raiz, True) for q in ()]; hC.pon(t); [q.pon(t) for q in ag]
    if not t < TT[1]: hC.raiz.location.z = -60
    if not f:
        for q in ag: q.raiz.location.z = -60
        gra.location.z = cfbi.location.z = -60
    else: gra.location.z = 0; cfbi.location.z = 1.02
    ver(telCm, dentro(t, T9 - .1, T12)); ver(bil, t >= T12); ver(telC, not dentro(t, T9 - .1, T12)); foco.data.energy = 900 * su((t - T11 - .9) / .5); [setattr(b, "rotation_euler", (R(90), R(t * 200), 0)) for b in bob]
    k = max(0, t - G6)
    for (o, vx, q, r), (x, y, z) in zip(papeles, pz):
        if dentro(t, G6, G6 + 2): kk = min(k, .5 + q * .7); o.location = (x + (vx + (.6 if vx > 0 else -.6)) * 1.5 * kk, y + .1 * kk, max(z, z + 4.6 * (.6 + r) * kk - 4.9 * kk * kk)); o.rotation_euler = (vx * 5 * kk, q * 6 * kk, r * 5 * kk)
        else: o.location = (x, y, z); o.rotation_euler = (0, 0, r)
    taza.location.z = 1.9 + max(0, .9 * math.sin(cl(k / .4) * math.pi)) * .5 * (t < G6 + .5); mesaC.location.z = -.05 * math.sin(cl(k / .16) * math.pi) * (k > 0)
DECORADOS["C"] = (O, actC, ("#bfe0ff", .38))

# ================= H. Calle con la cola de fans / final =================
H = vac((800, 0, 0)); caja((40, 9, .3), (0, 0, -.15), mat("#c9b9a6", .7), H, 0); caja((40, 5, .24), (0, -7, -.2), mat("#4a4f66", .8), H, 0); [caja((.05, 9, .32), (x * 2.2, 0, -.148), mat("#a99884", .8), H, 0) for x in range(-8, 9)]
plano(26, 34, (0, 17, 12), matimg("dia", .6, 1.0), H)
caja((9.4, 2.4, 8.4), (0, 5.4, 4.2), mat("#e85d4a", .7), H, .1); caja((9.8, 2.7, .5), (0, 5.3, 8.4), mat("#fff3da", .5), H, .1); caja((7.6, .2, 3.8), (0, 4.18, 2.0), mat("#20254a", .3), H, .06); esc = plano(7.2, 3.4, (0, 4.05, 2.0), mat("#ffdf9a", .3, 0, 1.1), H)
for k in range(8): caja((1.02, 1.7, .16), (-3.6 + k * 1.03, 3.5, 4.35), mat("#ffffff" if k % 2 else "#2f7dff", .6), H, .05, (-24, 0, 0))
let = vac((0, 4.0, 6.2), H); caja((6.6, .3, 1.7), (0, .1, 0), mat("#20254a", .4), let, .2); plano(6.0, 1.3, (0, -.07, 0), matimg("c_tienda", .4, 1.6), let)
for k in range(5): caja((.9, .4, 1.25), (-2.8 + k * 1.4, 3.7, .9), mat(["#ffd23f", "#3fa7ff", "#ff5d8f", "#4dd08a", "#a458ff"][k], .4), H, .05, (0, 0, (k - 2) * 6)); caja((1.0, .6, .3), (-2.8 + k * 1.4, 3.7, .15), mat("#fff3da", .5), H, .05)
for x in (-6.2, 6.2): cil(.09, 6, (x, 1.8, 3), mat("#23283f", .4), H); bola(.36, (x, 1.8, 6.1), mat("#fff0c0", .3, 0, 5), H); planta(H, (x * .86, 3.2, 0), 1.3)
luz("AREA", (-7, -9, 12), 1700, "#fff0d2", 5, H, (0, 1, 2)); luz("AREA", (8, -5, 7), 700, "#9fc6ff", 5, H, (0, 1, 2)); luz("AREA", (0, 3.4, 4.4), 260, "#ffd890", 4, H, (0, -3, 1))
cale = vac((0, 1.2, 7.7), H); cale.scale = (1.5,) * 3; caja((1.9, .16, 1.9), (0, .1, 0), mat("#ffffff", .5), cale, .08); plano(1.8, 1.8, (0, .0, 0), matimg("c_2003", .5), cale); T1, T15 = TT[1], TT[15]
fans = [Pj(k, H, (x, y, 0), g, s) for k, x, y, g, s in (("fan1", -2.7, .9, 12, 1), ("fan2", -1.0, .2, 6, .94), ("fan3", .9, .3, -6, 1.02), ("fan4", 2.6, .9, -12, .92))]
caj = vac((0, -2.0, 0), H); caja((2.5, .4, 3.6), (0, 0, 2.6), mat("#16171d", .25), caj, .1); plano(2.32, 3.42, (0, -.206, 2.6), matimg(P + "/portada0.jpg", .3, .12), caj); LT = pal(15, 2)
conf = [(caja((.16, .02, .24), (0, 0, 0), mat(rn.choice(["#ffd23f", "#ff5d8f", "#3fa7ff", "#4dd08a", "#a458ff"]), .5), H, 0), rn.uniform(-5, 5), rn.uniform(-3, 2), rn.random(), rn.uniform(1.6, 3.2)) for _ in range(90)]
hJ = Pj("hacker", H, (-9, 1.6, 0), 0); cel = vac((0, 2.55, 0), H); 
for i, q in enumerate(fans):
    q.poses = [(-9, "pie", 0)] + [(T1 + .2 + i * .13 + k * .9, n, .3) for k, n in enumerate(("triunfo", "explica", "triunfo", "manos_arriba", "triunfo"))] + [(T15 - .05, "triste", 0), (LT + .1 + i * .06, "triunfo", .25)]; q.emos = [(-9, "feliz", 0), (T15 - .05, "pena", 0), (LT, "susto", .1), (LT + .7, "feliz", .2)]
    q.salta = [(T1 + .4 + i * .17 + k * .74, .7, .5) for k in range(5)] + [(LT + .4 + i * .13 + k * .72, .8, .5) for k in range(14)]; q.mira = [(-9, (-(i - 1.5) * .4, .5), 0), (T15 - .05, (-(i - 1.5) * .3, .1), 0)]
def actH(t):
    fin = t >= T15 - .1
    for i, q in enumerate(fans):
        if fin: q.sitio = [(-9, ((-3.1, -1.9, 1.9, 3.1)[i], (1.7, .3, .3, 1.7)[i], 0), 0)]
        q.pon(t)
    ver(cale, not fin); cale.location.x = 0; cale.rotation_euler = (0, R(5 * math.sin(t * 3)), R(6 * math.sin(t * 2))); u = back((t - LT) / .5); k = max(0, t - LT)
    if fin and k > 0: caj.location.z = 0; caj.scale = (u,) * 3; caj.rotation_euler = (0, 0, R(360 * (1 - out(k / .9)) + 9 * math.sin(k * 1.7))); caj.location.z = .12 + .1 * math.sin(k * 2.4)
    else: caj.location.z = -60
    for o, x, y, q, v in conf:
        kk = k - q * .5
        if fin and kk > 0: o.location = (x + .5 * math.sin(t * 2 + q * 9), y, 9.5 - ((kk * v) % 9.5)); o.rotation_euler = (t * 5 * v, t * 3 + q * 6, q * 6)
        else: o.location.z = -60
DECORADOS["H"] = (H, actH, ("#cfe6ff", .5))

# ================= J. Juzgado =================
Jz = vac((1000, 0, 0)); cuarto(Jz, 12, 9, 11, matimg("suelo_osc", .3, 0, False, (2, 2)), mat("#7a4a2c", .5), zoc="#5a331d"); [caja((.5, .3, 7), (x, 4.3, 3.6), mat("#8f5a36", .45), Jz, .08) for x in (-4.4, -2.6, 2.6, 4.4)]
caja((5.6, 1.7, 3.0), (0, 2.6, 1.5), matimg("mesa", .35), Jz, .1); caja((6.0, 2.0, .24), (0, 2.6, 3.05), mat("#8f5a36", .3), Jz, .07); [caja((1.5, .1, 1.8), (x, 1.72, 1.4), mat("#9c6640", .4), Jz, .05) for x in (-1.75, 0, 1.75)]
bal = vac((0, 4.28, 6.2), Jz); cil(1.0, .1, (0, 0, 0), mat("#d6a53a", .25, 1), bal, (90, 0, 0), v=48); caja((.08, .1, 1.1), (0, -.1, 0), mat("#fff3da", .4), bal, .03); caja((1.1, .1, .08), (0, -.1, .4), mat("#fff3da", .4), bal, .03); [cil(.22, .1, (x, -.1, -.05), mat("#fff3da", .4), bal, (90, 0, 0)) for x in (-.5, .5)]
ju = Pj("jueza", Jz, (0, 3.5, 1.9), 0, 1.0); hJz = Pj("hacker", Jz, (-1.15, -.9, 0), 14); pJ = Pj("poli", Jz, (1.5, -.5, 0), -14, 1.05); maz = vac((0, -.1, -.1), ju.mano["d"]); cil(.05, .9, (0, -.45, 0), mat("#a8683c", .4), maz, (90, 0, 0)); cil(.2, .56, (0, -.9, 0), mat("#a8683c", .4), maz); T14 = TT[14]
luz("AREA", (-4, -4.6, 7), 620, "#ffe0b4", 4, Jz, (0, 1, 2)); luz("AREA", (5, -2, 6.5), 260, "#a9c4ff", 3, Jz, (0, 1, 2)); luz("SPOT", (0, -1.4, 7.8), 700, "#fff1d0", .5, Jz, (0, 3.4, 3.4), 70); K1, K2 = T14 + .25, T14 + .62; NO = pal(14, 7) + .1
ju.poses = [(-9, "explica", 0)] + [q for k in (K1, K2) for q in ((k - .2, "golpe_arriba", .12), (k - .02, "golpe", .07))] + [(K2 + .5, "explica", .3)]; ju.emos = [(-9, "serio", 0), (NO - .3, "pillo", .2)]; ju.mira = [(-9, (-.3, -.7), 0)]
hJz.poses = [(-9, "esposado", 0), (NO + .05, "triste", .3)]; hJz.emos = [(-9, "nervio", 0), (pal(14, 5), "feliz", .2), (NO, "pena", .2)]; hJz.mira = [(-9, (0, .3), 0), (NO + .3, (0, -.4), .3)]; hJz.salta = [(K1, .25, .2)]; pJ.poses = [(-9, "cruza", 0)]; pJ.emos = [(-9, "serio", 0), (NO, "pillo", .2)]; pJ.mira = [(-9, (0, 0), 0), (NO, (-1, -.1), .25)]
se1 = vac((0, -2.2, 4.4), Jz); caja((3.5, .1, 1.5), (0, .06, 0), mat("#1e160e", .5), se1, .1); plano(3.36, 1.4, (0, 0, 0), matimg("c_libre", .5, .25), se1); se2 = vac((0, -2.3, 4.4), Jz); caja((2.7, .1, 1.5), (0, .06, 0), mat("#ffffff", .5), se2, .1); plano(2.54, 1.36, (0, 0, 0), matimg("c_no", .5, .3), se2); CO = pal(14, 4)
def actJ(t):
    [q.pon(t) for q in (ju, hJz, pJ)]
    for s, a, b, g in ((se1, CO, NO - .06, -6), (se2, NO, 1e9, 8)):
        if dentro(t, a, b): k = (t - a) / .16; s.location.z = 5.35; s.scale = (2.4 - 1.4 * out(k),) * 3; s.rotation_euler = (0, R(g), 0)
        else: s.location.z = -60
DECORADOS["J"] = (Jz, actJ, ("#ffd9a8", .2))

# ================= Planos =================
def cam(p0, p1, m0, m1, l0, l1=None, fs=2.4, ease=su): return lambda u, t: (mz(p0, p1, ease(u)), mz(m0, m1, ease(u)), mz(float(l0), float(l1 or l0), ease(u)), None, fs)[:3] + ((Vector(mz(m0, m1, ease(u))) - Vector(mz(p0, p1, ease(u)))).length, fs)
PLANOS = [
 (0, TT[0] + 1.55, "A", cam((-.4, -9.6, 3.0), (-.7, -8.0, 2.9), (-.8, .6, 2.45), (-.85, .6, 2.5), 34, 36)),
 (TT[0] + 1.55, pal(0, 9) - .05, "A", cam((-4.9, 1.5, 3.5), (-4.3, 2.2, 3.4), (-1.75, 1.85, 2.85), (-1.75, 1.85, 2.9), 36, 38, 2)),
 (pal(0, 9) - .05, T1, "C", cam((1.6, -8.4, 3.4), (1.1, -7.2, 3.3), (-.5, 1, 2.6), (-.4, 1, 2.65), 32, 33, 3)),
 (T1, TT[2], "H", cam((-1.6, -12.5, 2.2), (.8, -10.8, 3.0), (0, .6, 3.0), (0, .6, 3.3), 34, 34, 4)),
 (TT[2], pal(2, 3), "A", cam((1.4, -7.4, 4.0), (.4, -5.2, 3.6), (-1.2, 2.6, 2.7), (-1.5, 2.8, 2.75), 30, 32, 3)),
 (pal(2, 3), pal(2, 5) - .12, "A", cam((1.7, 1.6, 3.4), (1.0, 2.2, 3.3), (-1.65, 1.9, 2.9), (-1.65, 1.9, 2.95), 36, 38, 2)),
 (pal(2, 5) - .12, T3, "B", cam((0, -3.6, 1.5), (0, 1.4, 2.5), (0, 9, 2.8), (0, 13, 2.6), 26, 30, 3)),
 (T3, TT[4], "B", cam((.5, 3.9, 2.7), (.25, 4.6, 2.75), (0, 8.4, 2.55), (0, 8.4, 2.6), 42, 44, 1.6)),
 (TT[4], TT[4] + 1.0, "A", cam((1.0, .5, 3.9), (.35, 1.25, 3.5), (-1.6, 3.1, 2.85), (-1.66, 3.1, 2.85), 38, 44, 2)),
 (TT[4] + 1.0, T5, "A", cam((-1.5, -6.2, 1.5), (-1.1, -4.8, 2.0), (-1.1, .6, 2.9), (-1.1, .6, 2.9), 32, 32, 2.4)),
 (T5, T6, "E", cam((0, -5.4, 3.5), (0, -9.5, 3.9), (0, 3, 3.6), (0, 6, 3.7), 36, 28, 5)),
 (T6, T7 - .02, "C", cam((-.5, -3.4, 2.7), (.15, -2.5, 3.0), (0, 2, 3.0), (0, 2.4, 3.35), 30, 38, 2.2, out)),
 (T7 - .02, TT[8] - .05, "C", cam((-3.3, -3.6, 3.6), (-2.3, -2.7, 3.5), (.3, 2.2, 2.75), (.5, 2.2, 2.8), 32, 36, 2.2)),
 (TT[8] - .05, pal(8, 5) - .1, "A", cam((-3.0, -2.6, 3.1), (-2.7, -1.8, 3.0), (-1.7, 1.7, 2.6), (-1.7, 1.7, 2.65), 40, 42, 1.8)),
 (pal(8, 5) - .1, T9 - .05, "A", cam((-1.15, -3.6, 2.2), (-1.35, -2.7, 2.5), (-1.7, 1.6, 2.55), (-1.7, 1.6, 2.7), 36, 40, 1.8)),
 (T9 - .05, TT[10] - .02, "C", cam((1.7, -3.6, 3.2), (.9, -2.6, 3.4), (0, 2.6, 3.1), (0, 2.6, 3.35), 36, 42, 1.8)),
 (TT[10] - .02, TT[10] + 2.2, "A", cam((-.4, -7.0, 3.2), (.2, -6.2, 3.1), (-.6, .5, 2.5), (0, .5, 2.5), 32, 32, 3)),
 (TT[10] + 2.2, T11, "A", cam((-.7, -4.2, 2.5), (-1.0, -3.2, 2.7), (-.4, .2, 2.7), (-1.0, .1, 2.8), 38, 42, 1.8)),
 (T11, T12, "C", cam((-.6, -4.6, 3.3), (4.4, -7.0, 2.6), (0, 2.4, 3.0), (4.5, .8, 1.75), 36, 34, 3, lambda u: su((u - .12) / .5))),
 (T12, D13 - .75, "C", cam((-1.9, -3.4, 3.0), (-1.2, -2.6, 3.0), (.3, 2.2, 2.9), (.35, 2.2, 2.9), 34, 36, 2.2)),
 (D13 - .75, TT[13] - .1, "A", cam((-.7, -9.4, 2.5), (-.8, -7.7, 2.6), (-.8, .6, 2.45), (-.8, .5, 2.5), 34, 36, 3)),
 (TT[13] - .1, T14 - .25, "A", cam((-1.0, -3.9, 2.8), (-1.08, -3.1, 2.85), (-1.1, .6, 2.75), (-1.1, .6, 2.8), 40, 44, 1.8)),
 (T14 - .25, CO - .1, "J", cam((.5, -8.4, 3.0), (.25, -6.6, 3.3), (.1, 1.5, 3.4), (0, 2.6, 4.0), 32, 34, 3)),
 (CO - .1, T15 - .1, "J", cam((-.2, -8.6, 3.3), (-.1, -7.6, 3.2), (0, -.8, 3.35), (0, -.8, 3.35), 36, 38, 3.5)),
 (T15 - .1, FIN + 9, "H", cam((0, -13.6, 2.6), (0, -11.4, 3.0), (0, 0, 3.3), (0, -.6, 3.1), 34, 36, 4, out)),
]
