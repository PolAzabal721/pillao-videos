# El boicot que nadie cumplió. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; PIL = kw(0, "pillaron", -.35); SIN = kw(1, "sin", -.2); BOI = kw(2, "boicot", -.2); APU = kw(3, "apuntan", -.15); MIL = kw(3, "miles", -.2); REG = kw(4, "regalado", -.35); SIL = kw(5, "silencio", -.3); MIR = kw(6, "mirar", -.2); M2 = TT[7] + FR[7]["w"][3][1] - .1; M3 = TT[7] + FR[7]["w"][6][1] - .1; CAP = kw(8, "captura", -.2); VIG = kw(9, "vigilando", -.25); DIS = kw(10, "disimula", -.2)
TIPO.update(ed=dict(ropa="#e8604a", ropa2="#ffffff", pant="#2b3350", pelo="#2b1c12", piel="#f2c79b", zap="#ffffff", corte="revuelto", capucha=1), luz_=dict(ropa="#4dba7a", ropa2="#2f8f5a", pant="#33406e", pelo="#b5532a", piel="#f4cfa8", zap="#ffffff", corte="coleta"), gus=dict(ropa="#3fa7ff", ropa2="#ffffff", pant="#26304f", pelo="#1b1b22", piel="#a86a44", zap="#ffd23f", corte="afro"), noa=dict(ropa="#ffd23f", ropa2="#e8a82a", pant="#4a3a6a", pelo="#1b1b22", piel="#e8b48a", zap="#ffffff", corte="melena"), max_=dict(ropa="#a458ff", ropa2="#ffffff", pant="#2b3350", pelo="#d2a14c", piel="#f4cfa8", zap="#ffffff", corte="lado", gafas2=1), inv=dict(ropa="#8a7a5a", ropa2="#6a5c42", pant="#4a4030", pelo="#5a3a22", piel="#e8b48a", zap="#2a1d18", gorra="#8a7a5a", corte="corto", barba="#5a3a22"), rep=dict(ropa="#7a4a2a", ropa2="#5a3420", pant="#5a3420", pelo="#2b1c12", piel="#c98a62", zap="#2a1d18", gorra="#7a4a2a", corte="corto"))
GE = ("ed", "luz_", "gus", "noa", "max_")
def pancarta(p, img, pos=(0, -.15, 0), rot=(-20, 0, 0), s=1.0): v = vac(pos, p, rot); v.scale = (s,) * 3; cil(.05, 2.6, (0, 0, .6), mat("#a5744a", .7), v); caja((1.9, .1, 1.25), (0, .02, 2.2), mat("#ffffff", .6), v, .04); plano(1.8, 1.18, (0, -.04, 2.2), matimg(img, .6, .25), v); return v
def servidor(p, pos, s=1.0, cara=True):   # torre de servidor con ojos y maletita
    v = vac(pos, p); v.scale = (s,) * 3; caja((1.3, 1.2, 2.5), (0, 0, 1.45), mat("#3a4266", .35, .2), v, .1); [caja((1.1, .06, .2), (0, -.61, .6 + .3 * k), mat("#232a48", .4), v, .03) for k in range(4)]; [bola(.04, (.42 - .14 * j, -.65, .6 + .3 * k), mat(("#4dff88", "#ffd23f")[(j + k) % 2], .3, 0, 5), v) for k in range(4) for j in range(2)]; o = ojos(v, .9, "#1a1c30", 16); o.v.location = (0, -.66, 2.2); pi = [vac((x * .35, 0, .3), v) for x in (-1, 1)]; [(caja((.24, .3, .4), (0, 0, -.12), mat("#232a48", .4), q, .06), caja((.3, .5, .16), (0, -.1, -.26), mat("#ff8a2f", .4), q, .05)) for q in pi]; ma = vac((.95, -.1, .9), v); caja((.5, .3, .44), (0, 0, -.2), mat("#c4523c", .5), ma, .06); caja((.24, .06, .1), (0, 0, .06), mat("#2b1c12", .5), ma, .02)
    def f(t, anda=0): o(t, 0, -.4, pos[0]); [setattr(q, "rotation_euler", (R(30 * anda * math.sin(t * 10 + i * math.pi)), 0, 0)) for i, q in enumerate(pi)]; v.rotation_euler = (0, R(5 * anda * math.sin(t * 10)), v.rotation_euler.z)
    f.v = v; return f

# ================= A. El juramento… y la manta =================
A_ = vac((0, 0, 0)); cuarto(A_, 14, 11, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), mat("#3a4a8a", .8), zoc="#ffd23f"); tres(A_, e=(520, 380, 320), c=("#ffe0b0", "#a8b8ff", "#ffb0c0")); [caja((3.2, .2, 9), (x, 5.2, 7), tela("#b0283c", .9, 6), A_, .1) for x in (-4.6, 4.6)]; sj = letrero(A_, "x_juro", 3.6, 1.44, "#ffd23f"); sp = letrero(A_, "x_pilla", 3.8, 1.44, "#ffffff"); po = ((-2.5, .9), (-1.3, -.1), (0, -.7), (1.3, -.1), (2.5, .9)); aj = [Pj(k, A_, (x, y, 0), -x * 6, .9) for k, (x, y) in zip(GE, po)]; man = [mando(q.tr, (0, -.98, .52), (-24, 0, 0), c, .92) for q, c in zip(aj, ("#f2f3f7", "#2b2d3a", "#ff7a3c", "#4fc3ff", "#ffd23f"))]; flA = luz("AREA", (0, -7, 6), 0, "#ffffff", 5, A_, (0, 0, 2)); mt = vac((0, 0, 0), A_); mm = tela("#7a5ae0", .9, 8); mtp = [(bola(1.5, (x, y, 1.7), mm, mt, (1.0, .95, 1.25))) for x, y in po]; caja((7.4, 3.6, 1.4), (0, .3, .7), mm, mt, .5); lm = [luz("POINT", (x, y - 1.3, 2.2), 70, "#7fd0ff", .4, A_) for x, y in po[1:4]]
for i, q in enumerate(aj): q.poses = [(-9, "mano_i" if False else "saluda", 0), (PIL - .02, "mando", 0), (PIL + .45 + .05 * i, "manos_arriba" if i % 2 else "mando", .15)]; q.emos = [(-9, "serio", 0), (PIL - .02, "feliz", 0), (PIL + .4, "susto", .08)]; q.salta = [(.12 + .1 * (i % 3), .45, .32), (.85 + .06 * i, .35, .3)]; q.mira = [(-9, (0, .2), 0), (PIL - .02, (0, -.5), 0), (PIL + .42, (0, 0), .06)]
TAP = kw(0, "jugar", .22)
def actA(t):
    [q.pon(t) for q in aj]; [setattr(o.v if hasattr(o, "v") else o, "hide_viewport", False) for o in ()]; k = t - PIL; b = TAP <= t < PIL + .02
    for o in man: o.location.z = .52 if t >= PIL - .02 else -60
    mt.location = (0, 0, 0) if b else ((0, 2.0 * k, 14 * k + 2 * k * k) if t >= PIL and k < 1.2 else (0, 0, -60)); mt.rotation_euler = (R(-60 * k) if k > 0 else 0, 0, 0); mt.scale = (1 + .012 * math.sin(t * 31), 1, 1 + .02 * math.sin(t * 23)); [setattr(l.data, "energy", 90 * (1 + .5 * math.sin(t * 17 + i)) if b else 0) for i, l in enumerate(lm)]
    if b: [setattr(q.raiz.location, "z", -60) for q in aj]
    pop(sj, t, .12 if t >= .74 else 9e8, TAP, (0, 1.4, 6.0), .95, -3, True); pop(sp, t, PIL + .3, 1e9, (0, 1.4, 6.1), .95, -4, True); flA.data.energy = 9000 * math.exp(-max(0, k - .38) * 9) if k > .38 else 0
DECORADOS["A"] = (A_, actA, ("#b8c0ff", .32))

# ================= B. Echan a los servidores =================
B_ = vac((200, 0, 0)); fon(B_, "x_dia", em=1.0, y=50, w=180, h=120, z=36); caja((60, 40, .4), (0, 12, -.2), matimg("x_acera", .9, 0, False, (5, 4)), B_, 0); caja((13, 4, 12), (0, 7.4, 6), mat("#4a5a9a", .7), B_, .1); [caja((1.9, .1, 1.7), (x, 5.36, z), mat("#bfe0ff", .1, .1, .5), B_, .04) for x in (-4.6, 4.6) for z in (2.4, 5.4, 8.4)]; pB = puerta(B_, (0, 5.2, 0), 2.6, 4.4, "#e8a23f", 0, "#ffffff"); caja((2.6, .1, 4.4), (0, 5.36, 2.2), mat("#ffe0a0", .5, 0, .8), B_, 0); s9 = letrero(B_, "x_2009", 2.8, 1.2, "#161828"); ss = letrero(B_, "x_sinserv", 4.8, 1.44, "#ffffff"); sv = [servidor(B_, (0, 0, 0), .9) for _ in range(6)]; bo_ = vac((0, 4.4, 2.2), B_); caja((.55, 1.2, .6), (0, .3, 0), mat("#2b2d3a", .4), bo_, .2); caja((.6, .4, 1.0), (0, -.2, .3), mat("#2b2d3a", .4), bo_, .18)
def actB(t):
    k = t - Z[1]; pB(100 * su(k / .25))
    for i, f_ in enumerate(sv): u = k - .3 - .75 * i; f_(t, 1 if u > .35 else 0); s = cl(u / .35); sd = (-1, 1)[i % 2]; f_.v.location = (0, 0, -60) if u < 0 else (sd * (.7 + .22 * i) * s + sd * .55 * max(0, u - .35), 4.4 - 3.6 * s - 1.0 * max(0, u - .35), 1.6 * 4 * s * (1 - s) * .8); f_.v.rotation_euler = (R(-24 * math.sin(s * math.pi)), f_.v.rotation_euler.y, R(sd * 26 * s))
    j = (k - .3) % .75; bo_.location.y = 6.4 - 2.6 * math.exp(-((j - .02) / .09) ** 2) if k > .2 and k < 4.5 else 9; pop(s9, t, Z[1] + .1, SIN, (0, 2.4, 6.6), .95, -4, True); pop(ss, t, SIN, 1e9, (0, 2.4, 6.6), .95, -4, True)
DECORADOS["B"] = (B_, actB, ("#dfe8ff", .42)); luz("AREA", (-7, -8, 10), 1250, "#fff0d2", 6, B_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#bcd4ff", 5, B_, (0, 1, 2)); luz("AREA", (0, 2, 13), 700, "#fff4e0", 5, B_, (0, 2, 2))

# ================= C. La manifestación =================
C_ = vac((400, 0, 0)); fon(C_, "dia", em=1.0, y=46, w=120, h=130, z=34); caja((60, 40, .4), (0, 12, -.2), mat("#5a6072", .85), C_, 0); [caja((1.0, 5, .04), (x * 1.9, 3, .02), mat("#f2f4fa", .7), C_, 0) for x in range(-5, 6)]; [arbol(C_, x, 11, 1.7) for x in (-6, 6.2)]; tb = vac((0, -.4, 0), C_); caja((2.6, 1.8, .8), (0, 0, .4), mat("#e8a23f", .5), tb, .1); cH = Pj("ed", C_, (0, -.4, .8), 0, 1.0); cH.voz = "H"; mg = vac((0, -.3, .05), cH.mano["d"], (-66, 0, 0)); cil(.14, .9, (0, 0, .5), mat("#ff7a3c", .3), mg, r2=.55); mu = []
for i, (k, x, y, im) in enumerate((("luz_", -2.5, 1.9, "p_no"), ("gus", 2.5, 1.9, "p_boi"), ("noa", -3.6, 3.2, "p_nunca"), ("max_", 3.6, 3.2, "p_ser"), ("fan3", -1.5, 3.0, "p_boi"), ("fan1", 1.5, 3.0, "p_no"), ("fan2", 0, 4.2, "p_nunca"))): q = Pj(k, C_, (x, y, 0), -x * 5, .88); pancarta(q.mano["d"], im, pos=(0, -.12, -.1), rot=(0, 180, 0)); q.poses = [(-9, "mano_i", 0)]; q.poses = [(-9, "saluda", 0)] + [(Z[2] + .1 * i + .4 * j, ("triunfo", "saluda")[j % 2], .18) for j in range(14)]; q.emos = [(-9, "enfado", 0)]; q.salta = [(Z[2] + .2 + .1 * i + .6 * j, .35, .38) for j in range(9)]; mu.append(q)
cH.poses = [(-9, "susurra", 0), (BOI, "golpe_arriba", .15), (BOI + .5, "enfado", .15), (BOI + .8, "golpe_arriba", .15)]; cH.emos = [(-9, "enfado", 0)]; cH.salta = [(BOI + .05, .5, .4)]
def actC(t): cH.pon(t); [q.pon(t) for q in mu]; mg.location.z = .05 if t < BOI else -60
DECORADOS["C"] = (C_, actC, ("#e8eeff", .42)); luz("AREA", (-7, -8, 10), 1250, "#fff0d2", 6, C_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#ffd0b0", 5, C_, (0, 1, 2)); luz("AREA", (0, 11, 12), 900, "#fff4e0", 6, C_, (0, 1, 2))

# ================= D. La mesa de firmas =================
D_ = hab(600, "#c8784a", "suelo_claro", 14, 11, 17, "#fff0d8", luces=dict(e=(480, 360, 300), c=("#fff0d8", "#ffd0b0", "#b8d0ff"))); mesa(D_, (0, .2, 0), 4.6, 1.5); rol = []
for k in range(26): rol.append(caja((1.5, .34, .03), (0, 0, 0), mat("#fff6e0", .7), D_, .01))
cu = vac((0, 5.2, 6.4), D_); caja((5.0, .3, 2.2), (0, .2, 0), mat("#16181f", .3), cu, .1); cn = {n: plano(4.7, 1.88, (0, 0, 0), matimg(n, .3, 1.2), cu) for n in ("x_m1000", "x_m5000", "x_m20000")}; dM = Pj("max_", D_, (0, 1.7, .1), 0, .95); col = [Pj(GE[i % 4], D_, (0, 0, 0), 90, .84) for i in range(7)]; fir = [caja((.5 + .2 * (k % 3), .03, .05), (0, 0, 0), mat(COLC[k % 7], .5), rol[k], 0) for k in range(26)]; [setattr(o, "location", (0, -.02, .03)) for o in fir]
dM.poses = [(-9, "sent_explica", 0)]; dM.emos = [(-9, "feliz", 0), (MIL, "susto", .1)]
for q in col: q.anda = [(-9, 1e6, 4)]; q.emos = [(-9, "enfado", 0)]; q.poses = [(-9, "senala", 0)]
def actD(t):
    dM.pon(t); [q.pon(t) for q in col]; k = t - Z[3]; elige(cn, "x_m1000" if t < APU else "x_m5000" if t < MIL else "x_m20000"); cu.scale = (1 + .12 * math.exp(-max(0, t - MIL) * 6) * (t > MIL),) * 3
    for i, q in enumerate(col): u = (k * .5 + i / 7) % 1; q.raiz.location.x = -6.5 + 13 * u; q.raiz.location.y = 3.5 - .3 * (i % 2)
    L = k * 6.5
    for i, o in enumerate(rol):
        d_ = L - i * .34
        if d_ < 0: o.location = (0, 0, -60); continue
        if d_ < .9: o.location = (0, .3 - d_, 1.86); o.rotation_euler = (0, 0, 0)
        elif d_ < 2.5: o.location = (0, -.62, 1.86 - (d_ - .9)); o.rotation_euler = (R(90), 0, 0)
        else: o.location = (0, -.62 - (d_ - 2.5), .06 + .05 * abs(math.sin(i))); o.rotation_euler = (R(8 * math.sin(i * 1.3 + t * 3)), 0, 0)
DECORADOS["D"] = (D_, actD, ("#ffe8d0", .36))

# ================= E. Ni regalado =================
E_ = vac((800, 0, 0)); cuarto(E_, 12, 9, 17, matimg("suelo_osc", .4, 0, False, (2, 2)), matimg("x_pared", .8, 0, False, (3, 3)), zoc="#ffd0f0"); tres(E_, e=(460, 340, 300), c=("#ffe0c0", "#d0b8ff", "#ffc0e0")); pE = puerta(E_, (1.6, 4.3, 0), 2.6, 4.6, "#ff9ad0", 0, "#ffffff"); caja((2.6, .1, 4.6), (1.6, 4.46, 2.3), mat("#ffe8c0", .5, 0, .9), E_, 0); planta(E_, (-4.4, 3.4, 0), 1.5); cuadro(E_, (-2.6, 4.36, 6.2), "p_boi", 1.9, 1.3); eR = Pj("rep", E_, (1.7, 1.5, 0), -20, 1.0); eL = Pj("luz_", E_, (-.7, -1.0, 0), 0, 1.0); eL.voz = "L"; reg = vac((0, 0, 0), E_); caja((1.4, 1.2, 1.1), (0, 0, .55), mat("#e23b45", .4), reg, .08); caja((1.5, 1.3, .24), (0, 0, 1.18), mat("#e23b45", .4), reg, .06); [caja(d_, (0, 0, .62), mat("#ffd23f", .3), reg, .03) for d_ in ((.3, 1.34, 1.34), (1.54, .3, 1.34))]; [bola(.26, (x * .3, 0, 1.46), mat("#ffd23f", .3), reg, (1.3, .6, .8)) for x in (-1, 1)]
eL.poses = [(-9, "cruza", 0), (REG, "toca", .12), (REG + .5, "cruza", .25)]; eL.emos = [(-9, "enfado", 0), (REG + .5, "serio", .1)]; eL.giros = [(-9, 0, 0), (REG - .1, 50, .15), (REG + .5, 0, .2)]; eL.mira = [(-9, (.7, 0), 0), (REG + .5, (0, 0), .15)]; eR.poses = [(-9, "abraza", 0), (REG + .1, "manos_arriba", .15)]; eR.emos = [(-9, "feliz", 0), (REG + .1, "susto", .1)]
def actE(t): eL.pon(t); eR.pon(t); pE(96); s = t - REG - .1; reg.location = (1.35, .3, 1.7 + .04 * math.sin(t * 4)) if s < 0 else (1.35 + 4.4 * s, .3 + 1.4 * s, max(0, 1.7 + 2 * s - 6 * s * s)); reg.rotation_euler = (0, 0, R(-20)) if s < 0 else (R(-90 * s), R(200 * s), 0)
DECORADOS["E"] = (E_, actE, ("#f0d8ff", .34))

# ================= F. La sede, vacía =================
F_ = vac((1000, 0, 0)); fon(F_, "x_noche", em=1.0, y=50, w=200, h=130, z=40); caja((60, 40, .4), (0, 12, -.2), mat("#6a5a7a", .9), F_, 0); [caja((5, 3, h), (x, 13, h / 2), mat(c, .8), F_, .1) for x, h, c in ((-8, 9, "#3a3560"), (-2.6, 7, "#4a3f72"), (3, 8.4, "#3a4a72"), (8.4, 10, "#443a68"))]; [caja((.7, .1, .9), (x, 11.46, z), mat("#ffd98a", .4, 0, 1.6), F_, .03) for x in (-9, -7.4, -3, 2.4, 4, 8.6) for z in (3, 5.6)]; cil(.12, 5.4, (-2.9, 2.0, 2.7), mat("#23252f", .4, .5), F_); bola(.42, (-2.9, 1.7, 5.5), mat("#ffe0a0", .3, 0, 6), F_); luz("SPOT", (-2.9, 1.4, 5.6), 1600, "#ffd9a0", .3, F_, (-.4, .4, 0), 80); [(pancarta(F_, im, p_, r_, .95)) for im, p_, r_ in (("p_boi", (-1.8, 1.0, .12), (-88, 0, 24)), ("p_nunca", (1.9, 1.6, .15), (-88, 0, -30)), ("p_no", (.6, 3.4, .1), (-88, 0, 8)))]; tb2 = caja((2.6, 1.8, .8), (0, 2.6, .4), mat("#e8a23f", .5), F_, .1); est = vac((0, 0, .7), F_); [cil(.03, 1.5, (0, 0, 0), mat("#c8a868", .8), est, (k * 37, k * 53, k * 71), bev=0) for k in range(26)]; gri = vac((1.0, -1.6, 0), F_); caja((.3, .7, .26), (0, 0, .3), mat("#5aa84a", .5), gri, .1); bola(.2, (0, -.42, .4), mat("#5aa84a", .5), gri); [bola(.08, (x * .12, -.55, .48), mat("#ffffff", .2), gri) for x in (-1, 1)]; [bola(.04, (x * .12, -.62, .48), mat("#14121c", .2), gri) for x in (-1, 1)]; [caja((.06, .06, .6), (x * .22, .2, .34), mat("#4a8f3a", .5), gri, .02, (30, 0, 0)) for x in (-1, 1)]; [cil(.012, .5, (x * .1, -.5, .8), mat("#4a8f3a", .5), gri, (-20, x * 14, 0), bev=0) for x in (-1, 1)]; se = letrero(F_, "x_estreno", 4.0, 1.36, "#161828")
def actF(t): k = t - Z[5]; est.location = (-5 + 3.4 * k, .4 + .3 * math.sin(k * 2), .72 + .6 * abs(math.sin(k * 3.4))); est.rotation_euler = (0, k * 4.4, 0); gri.location.z = .22 * abs(math.sin(t * 5)) if t > SIL else 0; pop(se, t, Z[5] + .1, SIL, (0, 2.2, 6.0), .95, -4, True)
DECORADOS["F"] = (F_, actF, ("#7f80d0", .28)); luz("AREA", (6, -6, 7), 380, "#8f9cff", 5, F_, (0, 0, 1)); luz("AREA", (-4, -8, 6), 260, "#ffd0b0", 5, F_, (0, 0, 1))

# ================= G. El investigador y la lista =================
G_ = hab(1200, "#2f3a2f", "suelo_osc", 13, 10, 17, "#8a7a4a", noche=True, luces=dict(e=(400, 320, 280), c=("#ffd9a0", "#8fb0ff", "#ffc060"))); li = vac((0, 4.6, 5.0), G_); caja((5.3, .3, 7.6), (0, .2, 0), mat("#16181f", .3), li, .1); pli = plano(5.0, 7.22, (0, 0, 0), matimg("x_lista", .3, .95), li); sjq = letrero(G_, "x_jug", 4.6, 1.26, "#ffd23f"); gJ = Pj("inv", G_, (-.6, .4, 0), 160, 1.0); lu = vac((0, -.3, .1), gJ.mano["d"]); bpy.ops.mesh.primitive_torus_add(major_radius=.5, minor_radius=.08); to_ = bpy.context.object; to_.data.materials.append(mat("#c79a3a", .2, 1)); to_.parent = lu; to_.location = (0, -.3, .3); to_.rotation_euler = (R(60), 0, 0); cil(.07, .7, (0, -.1, -.3), mat("#5a3420", .5), lu); foc = luz("SPOT", (-1.4, -3.4, 4.4), 1500, "#fff0c0", .2, G_, (0, 4.6, 6.4), 24); lp = lampara_techo(G_, (0, 1, 10.6), 200) if False else None
gJ.poses = [(-9, "agarra", 0), (MIR, "senala", .2)]; gJ.emos = [(-9, "serio", 0), (MIR + .6, "susto", .15)]; gJ.giros = [(-9, 160, 0), (Z[7] - .7, 20, .3)]; gJ.mira = [(-9, (0, .5), 0), (Z[7] - .6, (0, 0), .15)]
def actG(t): gJ.pon(t); pop(sjq, t, MIR, 1e9, (0, 1.4, 8.4), .9, -3, True); a = Vector((.9 * math.sin(t * 1.4), 4.6, 5.6 + 1.6 * math.cos(t * 1.1))) - Vector((-1.4, -3.4, 4.4)); foc.rotation_euler = a.to_track_quat("-Z", "Y").to_euler()
DECORADOS["G"] = (G_, actG, ("#a8b890", .22))

# ================= J. Lee la lista en voz alta =================
J_ = vac((1400, 0, 0)); cuarto(J_, 13, 10, 17, mat("#efe6d2", .5), mat("#8a3a4a", .8), zoc="#ffd23f"); tres(J_, e=(540, 380, 300), c=("#fff0d8", "#ffc0c8", "#ffe0a0")); [cil(.5, 17, (x, 4.2, 8.5), mat("#f4ecd8", .5), J_, v=20) for x in (-5, 5)]; at = vac((0, -.4, 0), J_); caja((2.6, 1.2, 2.3), (0, 0, 1.15), mat("#7a4a2a", .5), at, .1); caja((2.9, 1.5, .18), (0, 0, 2.36), mat("#a5744a", .4), at, .05); jJ = Pj("inv", J_, (0, .9, .7), 0, 1.0); jJ.voz = "J"; hoja = [caja((1.3, .03, .5), (0, 0, 0), mat("#fff6e0", .7), J_, .01) for _ in range(22)]; ty = [plano(1.1, .42, (0, -.02, 0), matimg("x_lista", .6, .2), o) for o in hoja]; acu = [Pj(k, J_, (x, y, 0), g, .84) for k, x, y, g in (("luz_", -2.6, -1.2, 150), ("gus", 2.6, -1.2, -150), ("noa", -3.4, 1.4, 60), ("max_", 3.4, 1.4, -60))]; gol = vac((0, 0, 0), jJ.mano["d"])
jJ.poses = [(-9, "ofrece", 0)] + [(q, p_, .15) for q, p_ in ((Z[7] + .1, "ofrece"), (M2, "explica"), (M3, "senala"))]; jJ.emos = [(-9, "serio", 0), (M3, "enfado", .1)]; jJ.mira = [(-9, (-.2, -.6), 0), (M2, (0, -.6), .1), (M3, (0, 0), .1)]
for i, q in enumerate(acu): q.poses = [(-9, "apenado", 0), (M2 + .1 * i, "manos_arriba" if i % 2 else "casco", .2)]; q.emos = [(-9, "nervio", 0), (M3, "susto", .1)]; q.mira = [(-9, (0, .3), 0)]; q.giros = [(-9, q.giro, 0), (M3 + .05 * i, 10 if q.base.x < 0 else -10, .25)]
def actJ(t):
    jJ.pon(t); [q.pon(t) for q in acu]; L = 1.2 + 3.4 * (t - Z[7])
    for i, o in enumerate(hoja):
        d_ = i * .5
        if d_ > L: o.location = (0, 0, -60); continue
        z = 3.5 - d_
        if z > .1: o.location = (-1.0 + .05 * math.sin(t * 3 + i * .6), -1.2 - .04 * i, z); o.rotation_euler = (R(4 * math.sin(t * 3 + i)), 0, 0)
        else: o.location = (-1.0 + .1 * math.sin(i), -1.4 - (d_ - 3.4), .06); o.rotation_euler = (R(-90 + 6 * math.sin(i)), 0, 0)
DECORADOS["J"] = (J_, actJ, ("#ffe0d0", .36))

# ================= W. La captura da la vuelta al mundo =================
W_ = vac((1600, 0, 0)); fon(W_, None, "#1c2470", .5, y=40, w=260); estrellas(W_, 150, 24, (-6, 30), (18, 34), 4); im_ = mat("#3f8fe0", .5, 0, .12); glo = vac((0, 2, 4.0), W_); mundo(2.2, (0, 0, 0), im_, glo); [bola(rn.uniform(.5, 1.0), tuple(Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))) * 1.75), mat("#5fbf6a", .7), glo, (1, 1, .8)) for a, b in ((0, .3), (.7, -.4), (1.9, .5), (2.8, 0), (3.6, .7), (4.4, -.3), (5.3, .4))]; fot = []
for k in range(9): v = vac((0, 0, -60), W_); caja((1.15, .08, 1.62), (0, .05, 0), mat("#ffffff", .5), v, .04); plano(1.05, 1.5, (0, 0, 0), matimg("x_lista", .5, .7), v); fot.append(v)
ri = [bola(.16, (0, 0, -60), mat("#ffd23f", .3, 0, .4), W_) for _ in range(18)]; jaj = [letra("JA", .6, mat(c, .4, 0, .4), W_, (0, 0, -60)) for c in ("#ffd23f", "#ff7ab0", "#7fe0ff", "#ffd23f", "#9fe870")]
def actW(t):
    glo.rotation_euler = (R(14), 0, t * .9); k = t - Z[8]
    for i, v in enumerate(fot): u = back((t - CAP - .07 * i) / .35) if i else back(k / .3); a = -t * 1.5 + i * .698; v.location = (math.cos(a) * 3.3, 2 + math.sin(a) * 3.3, 4.0 + .8 * math.sin(a * 2 + 1)) if u > 0 and t > CAP - .1 else ((0, -1.4, 4.0) if i == 0 else (0, 0, -60)); v.scale = (max(.01, u) * (1.7 if i == 0 and t < CAP - .1 else 1),) * 3; v.rotation_euler = (0, R(8 * math.sin(t * 2 + i)), 0)
    for i, o in enumerate(jaj): u = ((t - CAP) * .9 - i * .2) % 1.2; o.location = ((-2.0, 2.0, -1.2, 1.5, .2)[i], -1.4, 5.6 + 1.6 * u) if t > CAP + .2 * i and u < 1 else (0, 0, -60); o.scale = (max(.01, math.sin(min(1, u) * math.pi)),) * 3
DECORADOS["W"] = (W_, actW, ("#9fa8ff", .36)); luz("AREA", (-6, -8, 9), 1000, "#fff0d8", 5, W_, (0, 1, 4)); luz("AREA", (7, -6, 5), 480, "#8fb0ff", 5, W_, (0, 1, 4)); luz("AREA", (0, 9, 9), 700, "#ff9ad0", 5, W_, (0, 1, 4))

# ================= S. Escondido en el arbusto =================
S_ = vac((1800, 0, 0)); fon(S_, "x_selva", em=1.0, y=46, w=170, h=120, z=34); caja((60, 40, .4), (0, 12, -.2), matimg("x_hierba", .95, 0, False, (5, 4)), S_, 0); [arbol(S_, *q) for q in ((-5.2, 7, 2.0, "#4a7a3a"), (5.4, 6, 1.9, "#5a8a3a"), (-7.6, 12, 2.4, "#3f6a34"), (2.0, 13, 2.2, "#4a7a3a"), (8, 13, 2.4, "#3f6a34"))]; sH = Pj("ed", S_, (0, .3, -1.0), 0, 1.0); sH.voz = "H"; cs = mat("#5a6a3a", .7); caja((1.66, 1.42, .86), (0, .04, 1.5), cs, sH.cab, .38, seg=5); caja((1.76, 1.6, .14), (0, -.02, 1.16), cs, sH.cab, .06); [caja((.4, .1, .24), (.5 * math.sin(k * 1.4), -.3 + .1 * (k % 2), 1.9 + .06 * (k % 3)), mat(("#6fa84a", "#4a7a3a")[k % 2], .7), sH.cab, .04, (20 * math.sin(k), 40 * math.cos(k * 2), 0)) for k in range(9)]; [caja((.34, .05, .1), (x * .36, -.7, .52), mat("#2f3a22", .6), sH.cab, .02, (0, x * 10, 0)) for x in (-1, 1)]; ar = [bola(rn.uniform(.55, .95), (x, y, z), mat(rn.choice(("#4f8a3f", "#5f9f4a", "#3f7a38")), .85), S_) for x, y, z in ((-2.3, -.6, .5), (-1.4, -1.0, .6), (-.4, -1.1, .4), (.6, -1.1, .5), (1.5, -1.0, .6), (2.4, -.6, .5), (-1.9, .3, 1.1), (1.9, .3, 1.1), (-2.7, .5, 1.2), (2.7, .5, 1.2), (0, -1.2, .2))]; pr_ = vac((0, 0, -60), S_); caja((1.7, .2, 1.1), (0, .1, 0), mat("#16181f", .3), pr_, .08); plano(1.55, .96, (0, -.02, 0), matimg("x_tiro", .3, 1.0), pr_); mdS = mando(sH.tr, (0, -.98, .62), (-24, 0, 0), "#2b2d3a", .92)
sH.poses = [(-9, "mando", 0), (VIG - .3, "manos_arriba", .2), (VIG + .3, "saluda", .25)]; sH.emos = [(-9, "nervio", 0), (VIG + .2, "serio", .1)]; sH.mira = [(-9, (.8, 0), 0), (VIG - .4, (-.8, 0), .2), (VIG, (0, 0), .15)]; sH.sitio = [(-9, (0, .3, -1.6), 0), (Z[9] + .05, (0, .3, -.6), .35)]
def actS(t): sH.pon(t); mdS.location.z = .62 if t < VIG - .3 else -60; [setattr(o, "scale", (1 + .05 * math.sin(t * 9 + i),) * 3) for i, o in enumerate(ar)]
DECORADOS["S"] = (S_, actS, ("#e0f0c8", .42)); luz("AREA", (-6, -8, 9), 1050, "#fff0d0", 5, S_, (0, 0, 2)); luz("AREA", (7, -6, 6), 480, "#d0ffb0", 5, S_, (0, 0, 2)); luz("AREA", (0, 9, 11), 900, "#fff0c0", 6, S_, (0, 0, 2))

# ================= H. Cierre =================
H_ = vac((2000, 0, 0)); fon(H_, "x_dia", em=1.0, y=50, w=180, h=120, z=36); caja((60, 40, .4), (0, 12, -.2), matimg("x_acera", .9, 0, False, (5, 4)), H_, 0); [arbol(H_, *q) for q in ((-5.8, 8, 1.6), (6, 9, 1.8), (-2, 12, 1.5), (3, 13, 1.7))]; jH = juego(H_, 3.0); cH2 = confeti(H_, n=110); h1 = Pj("ed", H_, (-1.95, -.2, 0), 12, .92); h2 = Pj("luz_", H_, (1.95, -.2, 0), -12, .9); pn = [pancarta(H_, im, (0, 0, -60), (0, 0, 0), .8) for im in ("p_boi", "p_nunca")]
for q, x in ((h1, 1), (h2, -1)): q.poses = [(-9, "abraza", 0), (DIS, "pie", .15), (DIS + .5, "cruza", .2)]; q.emos = [(-9, "feliz", 0), (DIS, "nervio", .1), (DIS + .8, "pillo", .1)]; q.mira = [(-9, (.8 * x, -.1), 0), (DIS, (-.9 * x, .7), .15)]; q.salta = [(Z[10] + .5 + .6 * k, .3, .4) for k in range(2)]
def actH(t):
    h1.pon(t); h2.pon(t); jH(t, Z[10] + .15, 1e9, (0, .5, .3), 1.0); cH2(t, Z[10] + .4); s = back((t - DIS) / .3)
    for v, x in zip(pn, (-1, 1)): v.location = (x * 2.05, -.95, .1 + .3 * s) if t > DIS else (0, 0, -60); v.rotation_euler = (0, R(-x * 8 * s), 0)
DECORADOS["H"] = (H_, actH, ("#dfe8ff", .44)); luz("AREA", (-7, -8, 10), 1250, "#fff0d2", 6, H_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#bcd4ff", 5, H_, (0, 1, 2)); luz("AREA", (0, 11, 12), 900, "#fff4e0", 6, H_, (0, 1, 2))

PLANOS = [
 (0, .75, "A", cam((.9, -4.6, 2.2), (.6, -4.0, 2.3), (0, -.6, 3.0), (0, -.6, 3.1), 26, 28, 3)),
 (.75, TAP, "A", cam((-.8, -7.8, 3.2), (-.3, -7.2, 3.2), (0, .4, 3.6), (0, .4, 3.6), 28, 29, 4)),
 (TAP, Z[1], "A", cam((-.8, -8.2, 3.6), (0, -7.4, 3.5), (0, .4, 3.4), (0, .4, 3.6), 28, 29, 4)),
 (Z[1], SIN, "B", cam((1.6, -7.4, 3.0), (.7, -6.8, 3.0), (0, 2, 3.7), (0, 2, 3.7), 28, 30, 4)),
 (SIN, Z[2], "B", cam((-1.2, -8.6, 3.0), (-.5, -9.4, 3.2), (0, 1.4, 3.6), (0, 1.4, 3.8), 28, 28, 4)),
 (Z[2], Z[3], "C", cam((.9, -7.2, 3.0), (.2, -6.2, 3.0), (0, .6, 4.0), (0, .4, 4.0), 29, 31, 3.4)),
 (Z[3], Z[4], "D", cam((-1.4, -7.8, 4.2), (-.3, -8.4, 4.4), (0, .8, 3.9), (0, .8, 3.8), 29, 29, 4)),
 (Z[4], Z[5], "E", cam((.4, -6.6, 3.5), (0, -5.6, 3.4), (.1, 0, 3.1), (-.15, 0, 3.1), 31, 32, 3)),
 (Z[5], SIL, "F", cam((-1.8, -8.4, 3.4), (-.9, -7.8, 3.2), (0, 2, 3.6), (0, 2, 3.5), 28, 29, 5)),
 (SIL, Z[6], "F", cam((1.9, -4.6, 1.3), (1.5, -4.0, 1.2), (.7, -.8, .9), (.8, -1.0, .85), 30, 33, 2.4)),
 (Z[6], MIR, "G", cam((1.8, -5.6, 3.4), (1.2, -5.0, 3.4), (-.3, 1.4, 3.5), (-.3, 1.6, 3.6), 30, 31, 3)),
 (MIR, Z[7] - .75, "G", cam((.4, -6.4, 4.4), (.2, -3.6, 5.0), (0, 4.4, 5.8), (0, 4.6, 5.8), 28, 30, 4)),
 (Z[7] - .75, Z[7], "G", cam((-.4, -4.4, 3.5), (-.5, -3.8, 3.4), (-.6, .4, 3.1), (-.6, .4, 3.1), 33, 35, 2.2)),
 (Z[7], M3, "J", cam((.9, -7.0, 3.6), (.3, -6.4, 3.6), (0, 0, 3.5), (0, 0, 3.4), 30, 31, 3.4)),
 (M3, Z[8], "J", cam((.5, -4.4, 4.1), (.3, -3.4, 4.0), (0, .8, 3.9), (0, .8, 3.9), 32, 35, 2.4)),
 (Z[8], Z[9], "W", cam((-.8, -8.2, 4.6), (0, -8.8, 4.8), (0, 1, 4.2), (0, 1, 4.4), 29, 29, 4)),
 (Z[9], Z[10], "S", cam((.7, -5.8, 2.7), (.2, -4.9, 2.6), (0, 0, 2.3), (0, 0, 2.3), 31, 34, 2.6)),
 (Z[10], FIN + 9, "H", cam((.4, -7.4, 3.0), (0, -6.9, 2.9), (0, 0, 2.9), (0, 0, 2.85), 31, 32, 3.4)),
]
