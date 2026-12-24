# GTA: el fallo de la policía loca. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py", "lucha.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; LOC = kw(0, "volvió", -.3); ESC = kw(1, "un", -.1); ABU = kw(1, "aburrimiento", -.45); ACA = kw(2, "acabó", -.3); ROM = kw(3, "rompe", -.35); VIE = kw(4, "vienen", -.3); ATR = kw(5, "atravesar", -.35); HUI = kw(7, "huir", -.25); NOM = kw(10, "juego", -.15); GTA = kw(11, "grand", -.15)
TIPO.update(con=dict(ropa="#f2f2f2", ropa2="#d8d8e0", pant="#2a2f42", pelo="#1c1410", piel="#e0a878", zap="#15151b", corte="corto", barba="#1c1410"), jef=dict(ropa="#7a3a4a", ropa2="#5a2a38", pant="#2a2f42", pelo="#c9803a", piel="#f4cfa8", zap="#15151b", corbata="#3fae7a", corte="lado", barba="#c9803a", ancho=1.16), dev=dict(ropa="#3a8fd0", ropa2="#ffffff", pant="#2b3350", pelo="#d0642a", piel="#f4d3b0", zap="#ffffff", corte="revuelto", gafas2=1, capucha=1), chi=dict(ropa="#ffd23f", ropa2="#e8a020", pant="#5a3a8a", pelo="#3a1f14", piel="#c98a5e", zap="#ffffff", corte="coletas"))
def bloques(g, n, xs, cols, y0, paso, alto=(4, 9), luzv=2.2):   # edificios que pasan a los lados. f(t, vel)
    L = []
    for k in range(n):
        v = vac((0, 0, 0), g); L.append(v)
        for s_ in (-1, 1): h = rn.uniform(*alto); caja((3.4, paso - .5, h), (s_ * xs, 0, h / 2), mat(cols[(k * 2 + (s_ > 0)) % len(cols)], .7), v, .08); [caja((.08, .7, .8), (s_ * (xs - 1.72), a, z), mat("#fff0b8", .4, 0, luzv), v, .02, seg=1) for a in (-paso * .28, 0, paso * .28) for z in (1.7, 3.2, 4.7, 6.2) if z < h - .5]; caja((.16, .16, 3.0), (s_ * (xs - 2.4), paso * .4, 1.5), mat("#2b2f3a", .5), v, .03); bola(.2, (s_ * (xs - 2.4), paso * .4, 3.1), mat("#fff0b8", .3, 0, 8), v)
    def f(t, vel):
        for k, v in enumerate(L): v.location.y = y0 + ((k * paso + t * vel) % (n * paso))
    return f

# ================= A. Persecución de noche =================
A_ = vac((0, 0, 0)); fon(A_, "x_neon", em=1.0, y=60, w=150, h=130, z=44); caja((9.4, 90, .3), (0, 26, -.15), matimg("x_asfalto", .35, 0, False, (1, 10)), A_, 0); caja((60, 90, .2), (0, 26, -.22), mat("#3a2a50", .8), A_, 0); rA = [caja((.22, 1.7, .04), (0, 0, .02), mat("#ffe9b0", .4, 0, .8), A_, 0, seg=1) for _ in range(12)]; bA = bloques(A_, 9, 7.0, ("#6a3a9a", "#b0407a", "#3a4ab0", "#d8605a", "#4a2a7a"), -8, 6.4)
dA, dbA, hA = descap(A_, "#ff7a2e", "con"); pA_ = [Patrulla(A_, .92) for _ in range(4)]; hA.poses = [(-9, "sent_mando", 0), (LOC, "sent_arriba", .1)]; hA.emos = [(-9, "nervio", 0), (LOC, "susto", .08)]; chA = [bola(.06, (0, 0, -60), mat("#ffd98a", .2, 0, 10), A_) for _ in range(16)]; luz("AREA", (-4, -9, 6), 620, "#ffd0e0", 5, A_, (0, 0, 1.5)); luz("AREA", (6, -4, 7), 420, "#7f9cff", 5, A_, (0, 2, 1.5)); luz("AREA", (0, 10, 9), 700, "#ff80b0", 6, A_, (0, 0, 1))
def actA(t):
    bA(t, 24); hA.pon(t); w = 1.1 * math.sin(t * 3.4); dA.location = (w, 0, 0); dA.rotation_euler = (0, R(-5 * math.cos(t * 3.4)), R(-9 * math.cos(t * 3.4))); dbA.location.z = .06 * abs(math.sin(t * 15)); [setattr(o.location, "y", -9 + ((k * 4 + t * 24) % 48)) for k, o in enumerate(rA)]
    for k, q in enumerate(pA_):
        x = (-2.9, 2.9, -1.0, 1.4)[k]; y = (3.4, 4.6, 7.4, 10.5)[k]; u = su((t - LOC) / .35); y -= (2.6, 3.2, 3.6, 4.4)[k] * u; a = t * (4 + k * .7) + k * 2; z = max(0, (1.9 if k > 1 else .9) * math.sin(a * .9)) * (.35 + .65 * u); q.pon(t, (x + .8 * math.sin(a) * (1 - .5 * u) + (w * .6), y + .5 * math.cos(a * .7), z), 7 * math.sin(a), 1, (8 * math.cos(a * .9) * (z > 0), 14 * math.sin(a * .5) * u), (w - x) * .3, -.2)
    for i, o in enumerate(chA): v = (t * 4 + i * .618) % 1; o.location = (w + (-1.3, 1.3)[i % 2], 1.8 + 3 * v, .3 + (1.4 + math.sin(i * 1.7)) * v * (1 - v) * 3) if t > LOC else (0, 0, -60)
DECORADOS["A"] = (A_, actA, ("#8a70d0", .3))

# ================= B. La carrera más lenta de Escocia =================
B_ = vac((200, 0, 0)); fon(B_, "x_prado", em=1.0, y=60, w=170, h=120, z=30); caja((80, 60, .4), (0, 18, -.2), matimg("x_cesped", .95, 0, False, (6, 5)), B_, 0); [bola(r, (x, y, -r * .62), matimg("x_cesped", .95, 0, False, (3, 3)), B_, (1.5, 1, 1)) for x, y, r in ((-12, 26, 9), (3, 32, 11), (16, 28, 10))]; caja((80, 4.6, .1), (0, .8, .03), mat("#8a8f9c", .85), B_, 0); [caja((1.5, .16, .02), (-12 + 3.4 * k, .8, .1), mat("#ffffff", .8), B_, 0) for k in range(8)]; nubes(B_, [(-6, 28, 13, 1.3), (5, 30, 15, 1.6)])
ov = []
for x, y, gi in ((-4.4, 5.2, 20), (4.0, 5.8, -160), (1.2, 7.4, 30)): v = vac((x, y, 0), B_, (0, 0, gi)); [bola(.42, (.5 * math.cos(a), .32 * math.sin(a), .95 + .12 * (k % 2)), mat("#f6f4ee", .9), v) for k, a in enumerate([j * .785 for j in range(8)])]; bola(.5, (0, 0, 1.05), mat("#f6f4ee", .9), v); h = vac((.95, 0, 1.1), v); caja((.5, .36, .4), (0, 0, 0), mat("#2a2228", .6), h, .12); [bola(.06, (.18, a, .1), mat("#ffffff", .2), h) for a in (-.14, .14)]; [cil(.07, .6, (a, b, .3), mat("#2a2228", .6), v) for a in (-.36, .36) for b in (-.2, .2)]; ov.append(h)
gB = vac((0, .8, .06), B_, (0, 0, 90)); dB_, dbB, hB = descap(gB, "#ff7a2e", "con", .92); pB_ = Patrulla(B_, .95, emo=-10); caB = caracol(B_, .95); s95 = letrero(B_, "x_1995", 2.5, 1.18, "#161828"); sEs = letrero(B_, "x_escocia", 3.3, 1.09, "#ffffff"); sZz = letrero(B_, "x_zzz", 2.9, 1.2, "#161828"); hB.emos = [(-9, "dormido", 0)]; hB.poses = [(-9, "sent_mando", 0)]
def actB(t):
    hB.pon(t); k = t - Z[1]; dB_.location = (0, -(-1.2 + .22 * k), 0); pB_.pon(t, (-5.9 + .22 * k, .8, .06), 90, 0); caB.location = (-3.4 + 1.35 * k, -1.25, .1); caB.scale = (.95 * (1 + .12 * math.sin(t * 7)), .95, .95 * (1 - .07 * math.sin(t * 7))); [setattr(h, "rotation_euler", (0, R(26 * max(0, math.sin(t * 1.7 + i))), 0)) for i, h in enumerate(ov)]
    pop(s95, t, Z[1] + .05, ESC - .05, (0, 2.6, 6.0), 1.0, -4, True); pop(sEs, t, ESC, ABU - .1, (0, 2.6, 6.0), 1.0, 4, True); pop(sZz, t, ABU + .05, 1e9, (.2, 2.6, 6.2), 1.0, -5, True)
DECORADOS["B"] = (B_, actB, ("#dff0ff", .44)); luz("AREA", (-7, -8, 11), 1150, "#fff4e0", 6, B_, (0, 1, 1)); luz("AREA", (8, -6, 7), 480, "#c8dcff", 5, B_, (0, 1, 1)); luz("AREA", (0, 12, 13), 700, "#ffffff", 6, B_, (0, 1, 1))

# ================= C. El despacho del jefe =================
C_ = hab(400, "#3f7a6a", "suelo_osc", 13, 9, 17, "#ffe0a0", luces=dict(e=(540, 400, 300), c=("#ffe6c8", "#b0c8ff", "#ffc890"))); mesa(C_, (0, .6, 0), 4.6, 1.7, 1.66, "#5a3420"); jC = Pj("jef", C_, (0, 2.1, .1), 0, 1.05); jC.voz = "J"; cuadro(C_, (-3.4, 4.36, 6.2), "x_pant1", 2.3, 1.7); cuadro(C_, (3.4, 4.36, 6.4), "x_escocia", 2.4, .8); planta(C_, (-4.8, 3.2, 0), 1.7); lampara(C_, (1.75, .7, 1.75)); libros(C_, (-2.0, .8, 1.75), 5); seC = letrero(C_, "x_acabo", 3.7, 1.14, "#ffffff"); se_ = vac((0, 0, -60), C_); se_.scale = (.6,) * 3; cil(.16, .7, (0, 0, .75), mat("#8a4a2a", .4), se_); bola(.24, (0, 0, 1.15), mat("#8a4a2a", .4), se_); caja((1.2, .8, .36), (0, 0, .2), mat("#2b2f3a", .4), se_, .08); hoC = [caja((1.1, .8, .04), (.0, .35, 1.78 + .045 * k), mat("#ffffff", .8), C_, .01, (0, 0, 5 * math.sin(k * 3))) for k in range(5)]
jC.poses = [(-9, "sent_explica", 0), (ACA - .3, "sent_arriba", .15), (ACA, "golpe", .07)]; jC.emos = [(-9, "sueno", 0), (ACA - .3, "enfado", .1)]
def actC(t): jC.pon(t); k = t - ACA; se_.location = (0, -.05, 1.98 + (2.0 * (1 - su((k + .1) / .1)) if k < 0 else 0)) if k > -.45 else (0, 0, -60); pop(seC, t, ACA + .06, 1e9, (0, 1.2, 6.6), .95, -5, True)
DECORADOS["C"] = (C_, actC, ("#ffeed0", .34))

# ================= D. Dentro de la máquina =================
D_ = vac((600, 0, 0)); caja((30, .4, 26), (0, 6, 8), mat("#1d2440", .7), D_, 0); caja((30, 20, .4), (0, 0, -.2), mat("#2a3358", .4), D_, 0); tres(D_, e=(620, 460, 420), c=("#ffd8b0", "#6fa0ff", "#ff70a0"))
def engr(x, y, z, r, n, col): v = vac((x, y, z), D_); cil(r, .5, (0, 0, 0), mat(col, .3, .7), v, (90, 0, 0)); cil(r * .35, .6, (0, 0, 0), mat("#1d2440", .5), v, (90, 0, 0)); [caja((r * .3, .5, r * .34), (math.sin(k * 6.283 / n) * r * 1.08, 0, math.cos(k * 6.283 / n) * r * 1.08), mat(col, .3, .7), v, .05, (0, 360 * k / n, 0)) for k in range(n)]; return v
en = [(engr(-2.9, 3.6, 5.4, 1.9, 12, "#ffb52e"), 1), (engr(.45, 3.6, 6.9, 1.45, 10, "#5fc8d8"), -1.3), (engr(3.4, 3.6, 5.2, 1.8, 12, "#e86a5a"), 1.05), (engr(-3.2, 3.8, 9.6, 1.6, 10, "#8a7ae0"), -1.2), (engr(3.1, 3.8, 9.4, 1.7, 11, "#6fcf8a"), -1.1)]; tor = vac((0, 0, -60), D_); cil(.2, .8, (0, 0, 0), mat("#d8dce8", .2, .9), tor, (90, 0, 0)); cil(.42, .24, (0, -.45, 0), mat("#d8dce8", .2, .9), tor, (90, 0, 0), v=6); pD = Patrulla(D_, 1.0, emo=-4); pD2 = Patrulla(D_, 1.0, emo=30); sF = letrero(D_, "x_fallo", 3.0, 1.1, "#ffffff"); chD = [bola(.07, (0, 0, -60), mat("#ffd98a", .2, 0, 10), D_) for _ in range(18)]; hmD = humo(D_, 16, "#c8d0e8", .28); lzD = luz("POINT", (0, -1, 5), 0, "#ff3040", 1.0, D_)
def actD(t):
    k = t - ROM; [setattr(v, "rotation_euler", (0, a * (t * 1.6 if k < 0 else ROM * 1.6 + .18 * math.sin(k * 40)), 0)) for v, a in en]; en[1][0].location = (.45, 3.6 - (3.0 * k if 0 < k < .5 else 1.5 * (k > 0)), max(1.5, 6.9 - 14 * k * k)) if k > 0 else (.45, 3.6, 6.9)
    u = (t - ROM + .55) / .7; tor.location = (.45 + 2.0 * u, 3 - 5.5 * u, 6.9 + 3 * u - 6 * u * u) if 0 < u < 1 else (.45, 3.2, 6.9) if u <= 0 else (0, 0, -60); tor.rotation_euler = (9 * max(0, u), 3 * u, 0)
    if k < .3: pD.pon(t, (0, .4, 0), 0, .15); pD2.pon(t, (0, 0, -60))
    else: pD.pon(t, (0, 0, -60)); pD2.pon(t, (.12 * math.sin(t * 50), .4 - 1.4 * su((k - .5) / .3), .5 * max(0, math.sin(min(1, (k - .3) / .3) * math.pi))), 0, 1.6)
    hmD(t, ROM + .28, (0, 0, 1.4), 2.6); pop(sF, t, ROM + .05, 1e9, (0, 2.6, 8.9), 1.0, -6, True); lzD.data.energy = 700 * (k > 0) * (.5 + .5 * math.sin(t * 18))
    for i, o in enumerate(chD): v = (t * 3 + i * .618) % 1; o.location = (.4 + 2.4 * math.sin(i * 2.4) * v, 2.4 - 1.5 * v, 6.0 + 2 * v - 6 * v * v) if 0 < k < 1.2 else (0, 0, -60)
DECORADOS["D"] = (D_, actD, ("#5a70c0", .3))

# ================= E. De día: ya no te paran, te atraviesan =================
E_ = vac((800, 0, 0)); fon(E_, "x_tarde", em=1.0, y=60, w=170, h=130, z=40); caja((60, 90, .3), (0, 26, -.15), matimg("x_asfalto", .5, 0, False, (6, 9)), E_, 0); bE = bloques(E_, 7, 8.4, ("#f0a878", "#f6d08a", "#8ac8c0", "#e88a80"), -8, 8.0, (4, 8), .4); rE = [caja((.24, 1.9, .04), (0, 0, .02), mat("#ffffff", .6), E_, 0, seg=1) for _ in range(12)]; dE, dbE, hE = descap(E_, "#ff7a2e", "con", .96); hE.voz = "H"; pE = [Patrulla(E_, 1.0, emo=26) for _ in range(3)]; spE = vac((0, 0, -60), E_); cil(.09, 2.6, (0, 0, 1.3), mat("#c8ccd8", .3, .7), spE); cil(.85, .1, (0, 0, 3.0), mat("#d62836", .4), spE, (90, 22.5, 0), v=8, bev=.02); plano(.95, .95, (0, -.07, 3.0), matimg("x_stop", .5, .2), spE); mE = [muro(E_, (0, y, 0), 9, 6, (mat("#c8553d", .8), mat("#b84a34", .8), mat("#d8674a", .8))) for y in (4.2,)]; hmE = humo(E_, 18, "#f0dcc0", .34); luz("AREA", (-6, -9, 8), 1050, "#fff0d0", 5, E_, (0, 0, 1.6)); luz("AREA", (7, -6, 6), 520, "#ffc0a0", 5, E_, (0, 0, 1.6)); luz("AREA", (0, 9, 10), 700, "#ffe0a0", 6, E_, (0, 0, 1.6))
hE.poses = [(-9, "sent_mando", 0), (VIE, "sent_arriba", .1)]; hE.emos = [(-9, "susto", 0)]; hE.giros = [(-9, 0, 0), (VIE, 150, .18), (VIE + .8, 0, .2)]; hE.tiembla = [(Z[4], Z[5], 3)]
def actE(t):
    hE.pon(t); i5 = t >= Z[5] - .03; [setattr(o.location, "y", -9 + ((k * 4 + (0 if i5 else t * 22)) % 48)) for k, o in enumerate(rE)]; bE(0 if i5 else t, 20)
    if not i5:
        q = (t - Z[4]) * 1.9; g_ = (q % 1); lado = 1 if int(q) % 2 else -1; em = .55 * math.exp(-5 * g_) * lado; dE.location = (em, 0, 0); dE.rotation_euler = (0, R(12 * em), R(16 * em)); dbE.location.z = .07 * abs(math.sin(t * 17)); ac = 1.3 * (1 - abs(2 * ((q + .5) % 1) - 1)) ** 2
        pE[0].pon(t, (-3.5 + (1.0 * ac if lado > 0 or g_ < .15 else 0), 1.0, 0), -8, 1.2, (0, 8), 1, 0); pE[1].pon(t, (3.5 - (1.0 * ac if lado < 0 or g_ < .15 else 0), 1.3, 0), 8, 1.2, (0, -8), -1, 0); pE[2].pon(t, (.4 * math.sin(t * 5), 6.2 - 1.6 * su((t - VIE) / .5), 1.1 * abs(math.sin(t * 4.2))), 4 * math.sin(t * 6), 1.2, (6 * math.sin(t * 4), 0)); mE[0](t, 1e9, si=False)
    else:
        dE.location = (0, 0, -60); k = t - ATR; ks = t - Z[5] - .55; an = t < ATR - .12; spE.location = ((.2 - 1.6 * min(1, max(0, ks)), .5 - 7 * min(1, max(0, ks)), 3.4 * max(0, math.sin(min(1, max(0, ks) / .8) * math.pi))) if an else (0, 0, -60)); spE.rotation_euler = (R(70 * min(1, max(0, ks) * 3)) + 6 * max(0, ks), 3 * max(0, ks), 0)
        for j, (q, x, d_) in enumerate(((pE[0], -2.2, .1), (pE[1], 2.3, .32), (pE[2], .1, .0))): u = t - ATR - d_ + .28; y_ = 12 - 26 * max(0, u) if u > 0 else 12; q.pon(t, (x, y_, .7 * max(0, math.sin(min(1, max(0, u - .2) / .6) * math.pi)) + .75 * max(0, -y_ - 1.0)), 6 * (1 - j), 1.4, (-5 - 3 * max(0, -y_ - 1.0) * (y_ < -1), 0)) if not an else q.pon(t, ((0, 2.5, .4)[j], 9.5 - 14 * (ks + .55 - (0, .6, 1.15)[j]) if ks + .55 > (0, .6, 1.15)[j] else 9.5, 0), (0, 5, -4)[j], 1.3)
        mE[0](t, ATR + .02, (0, -1), 7.5, si=not an); hmE(t, ATR + .02, (0, 3.0, 1.4), 4.2, 1.0)
DECORADOS["E"] = (E_, actE, ("#ffe0b8", .42))

# ================= F. Toda la oficina quiere jugar =================
F_ = hab(1000, "#5a4a9a", "suelo_claro", 15, 11, 17, "#ffd23f", luces=dict(e=(640, 480, 340), c=("#fff0dc", "#a0b8ff", "#ff9ad0"))); mesa(F_, (0, 3.0, 0), 4.0, 1.5, 1.7, "#2b2f3a"); moF = monitor(F_, (0, 3.1, 1.78), ["x_pant2"], 0, 1.35); [mesa(F_, (x, 4.2, 0), 2.6, 1.3, 1.6) for x in (-5.4, 5.4)]; [monitor(F_, (x, 4.2, 1.68), ["x_pant2"], 0, .9) for x in (-5.4, 5.4)]; [lampara_techo(F_, (x, 0, 12.6), 200) for x in (-3.5, 3.5)]; planta(F_, (-6.6, 1.0, 0), 1.6); sH = letrero(F_, "x_huir", 3.3, 1.2, "#161828")
gF = [Pj(k, F_, (0, 0, 0), 0, .92) for k in ("chi", "dev", "fan1", "fan3", "fan2")]; gF[0].voz = "L"; mdF = mando(F_, (0, 0, -60), c="#f2f3f7", s=1.5); pF = Patrulla(F_, .62, emo=26); pF2 = Patrulla(F_, .62, emo=26)
for i, q in enumerate(gF): q.poses = [(-9, "tira", 0)] + [(Z[6] + .1 + .28 * k + .07 * i, ("tira", "agarra", "manos_arriba")[(k + i) % 3], .14) for k in range(7)] + [(Z[7] - .02, "corre", 0)]; q.emos = [(-9, ("feliz", "enfado", "feliz", "nervio", "feliz")[i], 0), (HUI, "susto", .1)]; q.giros = [(-9, (0, -60, 60, -110, 110)[i], 0)]; q.anda = [(Z[7] - .02, 1e6, 6.4)]
gF[0].poses = [(-9, "mando", 0), (Z[7] - .02, "corre", 0)]
def actF(t):
    [q.pon(t) for q in gF]; i7 = t >= Z[7] - .02; k = t - Z[6]
    if not i7:
        for i, q in enumerate(gF): b = ((0, -.7), (1.5, -.3), (-1.5, -.2), (1.9, .9), (-1.9, 1.0))[i]; q.raiz.location = (b[0] - .16 * b[0] * abs(math.sin(k * 6 + i)), b[1], .22 * abs(math.sin(k * 7 + i * 1.3)))
        mdF.location = (.45 * math.sin(k * 7), -1.35, 2.55 + .3 * abs(math.sin(k * 9))); mdF.rotation_euler = (0, R(24 * math.sin(k * 8)), 0); pF.pon(t, (0, 0, -60)); pF2.pon(t, (0, 0, -60)); sH.location.z = -60
    else:
        mdF.location = (0, 0, -60); s_ = (t - Z[7]) * 2.1
        for i, q in enumerate(gF): a = s_ - .62 * i - .5; q.raiz.location = (4.0 * math.cos(a), .2 + 2.5 * math.sin(a), .1 * abs(math.sin(t * 20 + i))); q.raiz.rotation_euler = (0, 0, math.atan2(2.5 * math.cos(a), -4.0 * math.sin(a)) + math.pi / 2)
        for j, q in enumerate((pF, pF2)): a = s_ - 3.85 - .75 * j; q.pon(t, (4.0 * math.cos(a), .2 + 2.5 * math.sin(a), .1), math.degrees(math.atan2(2.5 * math.cos(a), -4.0 * math.sin(a))) + 90, 1.3)
        pop(sH, t, HUI, 1e9, (0, 2.0, 7.2), 1.0, -5, True)
DECORADOS["F"] = (F_, actF, ("#e8e0ff", .36))

# ================= G. ¿Lo arreglamos? Ni se te ocurra =================
G_ = vac((1200, 0, 0)); cuarto(G_, 14, 10, 17, mat("#6a7080", .5), mat("#e8944a", .8), zoc="#2b2f3a"); tres(G_, e=(600, 440, 320), c=("#fff0dc", "#b0c8ff", "#ffb080")); caja((6.0, .3, 6.4), (0, 4.8, 3.2), mat("#b8bcc8", .4, .4), G_, .05); [caja((5.9, .1, .12), (0, 4.6, .8 * k + .5), mat("#8a8f9e", .4, .4), G_, .02) for k in range(8)]; [caja((.5, .5, .9), (-5.4 + .7 * k, 3.6, .45), mat(c, .5), G_, .06) for k, c in enumerate(("#e23b45", "#3f6fe0"))]; [cil(.6, .4, (5.0, 3.6, .2 + .42 * k), mat("#1c1c22", .8), G_, bev=.1) for k in range(4)]; pG = Patrulla(G_, 1.0, emo=-14); jG = Pj("jef", G_, (-2.5, -.9, 0), 40, 1.02); jG.voz = "J"; hG = Pj("dev", G_, (1.75, -.2, 0), -40, .95); hG.voz = "H"; lla = vac((0, 0, 0), jG.mano["d"], (0, 0, 0)); caja((.22, .16, 2.0), (0, 0, -.9), mat("#c8ccd8", .25, .9), lla, .05); [caja((.2, .18, .5), (x, 0, -2.0), mat("#c8ccd8", .25, .9), lla, .05, (0, x * 60, 0)) for x in (-.24, .24)]
jG.poses = [(-9, "ofrece", 0), (Z[9] + .1, "vencida", .2)]; jG.emos = [(-9, "serio", 0), (Z[9] + .2, "susto", .1)]; hG.poses = [(-9, "pie", 0), (Z[9] - .05, "abraza", .15)]; hG.emos = [(-9, "nervio", 0), (Z[9], "enfado", .1)]; hG.sitio = [(-9, (3.4, .4, 0), 0), (Z[9] - .1, (-.5, -2.5, 0), .22)]; hG.giros = [(-9, -40, 0), (Z[9] - .1, 30, .2)]
def actG(t): jG.pon(t); hG.pon(t); pG.pon(t, (.9, .6, .0), -10, .4 if t < Z[9] else .1, (0, 0), -1, -.3)
DECORADOS["G"] = (G_, actG, ("#ffe8d0", .36))

# ================= H. La azotea: cambio de nombre =================
H_ = vac((1400, 0, 0)); fon(H_, "x_azotea", em=1.0, y=60, w=160, h=130, z=30); caja((26, 30, .5), (0, -4, -.25), mat("#6a5a78", .8), H_, 0); caja((26, .5, 1.0), (0, 8.5, .5), mat("#7f6c90", .7), H_, .05); [caja((.25, .25, 4.0), (x, 4.6, 2), mat("#2b2f3a", .5, .5), H_, .03) for x in (-3, 0, 3)]; [caja((6.6, .16, .16), (0, 4.7, z), mat("#2b2f3a", .5, .5), H_, .03) for z in (1.2, 2.6)]; vjo = letrero(H_, "x_viejo", 6.6, 1.68, "#a5977a"); nvo = letrero(H_, "x_nuevo", 6.4, 3.05, "#ffd23f", .9); fcH = [bola(.13, (0, 0, -60), mat("#fff0b8", .2, 0, 9), H_) for _ in range(26)]; pH = Patrulla(H_, 1.05, emo=26); mH = muro(H_, (0, 4.5, 4.4), 8, 4, (mat("#e2d6be", .8), mat("#cfc2a6", .8)), (.82, .16, .42)); hmH = humo(H_, 18, "#ffe0d0", .34); hP_ = Pj("dev", H_, (-2.2, -.4, 0), 24, .88); hJ_ = Pj("jef", H_, (2.25, -.2, 0), -24, .92); caja((2.4, 2.0, 2.6), (-7.4, 6.4, 1.3), mat("#8a7a9c", .7), H_, .06); cil(.9, 2.2, (6.6, 6.6, 2.6), mat("#a5643a", .7), H_); luz("AREA", (-6, -9, 9), 900, "#ffe0c8", 6, H_, (0, 2, 3)); luz("AREA", (7, -6, 7), 420, "#b0a0ff", 5, H_, (0, 2, 3)); luz("AREA", (0, 10, 9), 700, "#ff90a0", 6, H_, (0, 2, 3))
hP_.poses = [(-9, "senala", 0), (NOM, "manos_arriba", .1), (NOM + 1.0, "triunfo", .2)]; hJ_.poses = [(-9, "jarras", 0), (NOM, "casco", .1), (NOM + 1.0, "manos_arriba", .2)]; hP_.emos = hJ_.emos = [(-9, "feliz", 0), (NOM, "susto", .08), (NOM + .9, "feliz", .15)]
def actH(t):
    hP_.pon(t); hJ_.pon(t); k = t - NOM; vjo.location = (0, 4.4, 5.4) if k < 0 else (0, 0, -60); mH(t, NOM, (0, -.5), 6, si=k >= 0); pH.pon(t, (-9 + 20 * (k + .45), 4.4 - 1.0 * (k + .45), 3.6 + 3.2 * math.sin(cl((k + .45) / 1.0) * math.pi)) if -.45 < k < .75 else (0, 0, -60), 80, 1, (0, 0)); hmH(t, NOM, (0, 3.4, 5.4), 3.4, .9); b = back((k - .5) / .35) if k > .5 else 0; nvo.location = (0, 4.4, 5.9) if b else (0, 0, -60); nvo.scale = (max(.01, b),) * 3
    for i, o in enumerate(fcH): a = i / 26; p = a * 19.6; x, z = ((-3.4 + p, 1.65) if p < 6.8 else (3.4, 1.65 - (p - 6.8)) if p < 9.8 else (3.4 - (p - 9.8), -1.65) if p < 16.6 else (-3.4, -1.65 + (p - 16.6))); on = b and (int(t * 6) + i) % 3; o.location = (x, 4.15, 5.9 + z) if on else (0, 0, -60)
DECORADOS["H"] = (H_, actH, ("#d0b0e0", .34))

# ================= K. Cierre =================
K_ = vac((1600, 0, 0)); fon(K_, "x_tarde", em=1.0, y=50, w=150, h=120, z=36); caja((60, 60, .3), (0, 16, -.15), matimg("x_asfalto", .5, 0, False, (6, 6)), K_, 0); caja((60, .5, .3), (0, 4.4, .1), mat("#f0e2c8", .7), K_, .05); [(caja((3.6, 3, h), (x, 9, h / 2), mat(c, .8), K_, .08), [caja((.8, .1, 1.0), (x + a, 7.46, z), mat("#fff0c0", .4, 0, .6), K_, .03) for a in (-1, 1) for z in (2.2, 4.2) if z < h - .6]) for x, h, c in ((-7.6, 6, "#f0a878"), (-3.7, 5, "#8ac8c0"), (3.7, 5.4, "#e88a80"), (7.6, 6.4, "#f6d08a"))]; jK = juego(K_, 3.0); kP = Pj("con", K_, (-1.7, -.2, 0), 14, .92); kD = Pj("chi", K_, (1.75, .1, 0), -14, .88); pK = Patrulla(K_, .95, emo=20); cK = confeti(K_, n=70); luz("AREA", (-6, -9, 8), 1050, "#fff0d8", 5, K_, (0, 0, 2)); luz("AREA", (7, -6, 6), 480, "#ffc8a0", 5, K_, (0, 0, 2)); luz("AREA", (0, 8, 10), 650, "#ffe0a0", 6, K_, (0, 0, 2)); SUS = GTA + 1.1
kP.poses = [(-9, "ofrece", 0), (SUS, "manos_arriba", .1), (SUS + .35, "corre", .15)]; kP.emos = [(-9, "feliz", 0), (SUS, "susto", .08)]; kD.poses = [(-9, "manos_arriba", 0), (SUS + .1, "casco", .15)]; kD.emos = [(-9, "feliz", 0), (SUS + .1, "susto", .1)]; kP.salta = [(SUS, .6, .35)]; kP.giros = [(-9, 14, 0), (SUS + .1, -20, .15)]
def actK(t): kP.pon(t); kD.pon(t); jK(t, Z[11] + .15, 1e9, (0, .4, .25), .95); cK(t, GTA); u = su((t - SUS + .25) / .35); pK.pon(t, (.05, 9.5 - 6.4 * u, 1.75 * u * (t > SUS - .25)) if t > SUS - .25 else (0, 0, -60), 0, 1.2, (-8, 0), .8 * math.sin(t * 3), -.6)
DECORADOS["K"] = (K_, actK, ("#ffe4c0", .42))

PLANOS = [
 (0, LOC - .1, "A", cam((-2.0, -7.6, 1.5), (-1.2, -7.0, 1.7), (0, 1.5, 2.2), (0, 1.5, 2.4), 25, 26, 6)),
 (LOC - .1, Z[1], "A", cam((1.6, -5.6, 1.0), (.7, -6.6, 2.0), (0, 2, 2.3), (0, 2, 2.6), 21, 22, 5)),
 (Z[1], ESC - .08, "B", cam((1.6, -10.0, 3.6), (.8, -9.4, 3.4), (-.4, 1, 3.2), (-.4, 1, 3.2), 27, 27, 8)),
 (ESC - .08, ABU - .1, "B", cam((-3.6, -7.6, 1.8), (-2.2, -7.2, 1.7), (-1.6, 1, 2.6), (-.8, 1, 2.6), 26, 27, 6)),
 (ABU - .1, Z[2], "B", cam((3.0, -5.6, 3.0), (2.4, -4.8, 2.9), (.3, .8, 3.0), (.4, .8, 3.0), 26, 28, 4)),
 (Z[2], Z[3], "C", cam((.7, -6.6, 4.3), (.2, -5.6, 4.1), (0, 1.4, 4.2), (0, 1.4, 4.3), 27, 28, 4)),
 (Z[3], ROM - .1, "D", cam((-1.4, -8.6, 3.4), (-.5, -7.8, 3.8), (0, 2, 4.6), (.2, 2, 5.0), 26, 27, 6)),
 (ROM - .1, Z[4], "D", cam((1.0, -7.4, 1.6), (.2, -8.0, 2.0), (0, 1, 3.6), (0, 1, 3.8), 24, 24, 5)),
 (Z[4], VIE - .1, "E", cam((-1.4, -5.6, 3.5), (-.6, -5.0, 3.3), (0, .4, 2.5), (0, .4, 2.5), 25, 27, 4)),
 (VIE - .1, Z[5], "E", cam((2.6, -7.4, 5.2), (1.6, -6.8, 4.6), (0, 2, 1.9), (0, 2, 2.0), 25, 26, 6)),
 (Z[5], ATR - .12, "E", cam((-1.6, -7.0, 1.6), (-1.3, -6.6, 1.7), (0, 2, 2.4), (0, 2, 2.4), 25, 25, 6)),
 (ATR - .12, Z[6], "E", cam((1.0, -10.0, 1.0), (.6, -10.4, 1.3), (0, 2, 2.6), (0, 2, 2.9), 23, 23, 8)),
 (Z[6], Z[7], "F", cam((.7, -6.4, 3.4), (.2, -5.6, 3.3), (0, 0, 3.1), (0, 0, 3.1), 26, 28, 4)),
 (Z[7], HUI - .1, "F", cam((-1.6, -9.6, 7.6), (-.6, -9.0, 7.0), (0, .4, 2.0), (0, .4, 2.0), 23, 23, 8)),
 (HUI - .1, Z[8], "F", cam((1.4, -8.2, 2.2), (.4, -8.8, 2.4), (0, .4, 3.4), (0, .4, 3.6), 24, 24, 6)),
 (Z[8], Z[9], "G", cam((-.4, -8.4, 3.2), (-.7, -7.6, 3.2), (-.7, 0, 3.0), (-.9, 0, 3.0), 26, 27, 5)),
 (Z[9], Z[10], "G", cam((2.4, -8.6, 2.6), (1.9, -7.8, 2.6), (.5, -.6, 2.6), (.5, -.6, 2.6), 27, 28, 5)),
 (Z[10], NOM - .3, "H", cam((-1.4, -9.0, 2.0), (-.6, -8.6, 2.2), (0, 3, 3.9), (0, 3, 4.0), 25, 26, 8)),
 (NOM - .3, Z[11], "H", cam((1.6, -10.4, 1.4), (.4, -11.0, 1.8), (0, 3, 4.2), (0, 3, 4.6), 24, 24, 8)),
 (Z[11], SUS - .2, "K", cam((.5, -7.6, 2.8), (.2, -7.2, 2.8), (0, 0, 3.0), (0, 0, 3.0), 29, 30, 4)),
 (SUS - .2, FIN + 9, "K", cam((-.4, -7.8, 2.4), (0, -7.4, 2.5), (0, 0, 3.05), (0, 0, 3.05), 28, 29, 5)),
]
