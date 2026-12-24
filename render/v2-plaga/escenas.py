# La epidemia de la mascota. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; EPI = kw(0, "epidemia", -.25); JEF = kw(1, "jefe", -.2); PEG = kw(1, "pega", -.25); TEM = kw(2, "templo", -.2); LUE = kw(3, "luego", -.15); SAC = kw(4, "saca", -.2); VERD = kw(5, "por", -.1); ESQ = kw(6, "esqueletos", -.45); HUY = kw(7, "otros", -.15); CON = kw(7, "algunos", -.15); NAD = kw(9, "nadie", -.3); REI = kw(9, "reiniciar", -.25); CIE = kw(10, "científicos", -.2); CU, HU, CO = kw(11, "curas", -.1), kw(11, "huyes", -.1), kw(11, "contagias", -.15)
TIPO.update(caz=dict(ropa="#4a7a4a", ropa2="#c9a24a", pant="#5a4636", pelo="#b5532a", piel="#f4cfa8", zap="#4a3a2c", corte="revuelto"), maga=dict(ropa="#8a5cf6", ropa2="#ffd23f", pant="#4a3a8a", pelo="#2b1c12", piel="#f2c79b", zap="#4a3a2c", corte="melena"), cura=dict(ropa="#ffffff", ropa2="#ffd23f", pant="#d8dce6", pelo="#e0a83f", piel="#a86a44", zap="#c79a3a", corte="mono"), gue=dict(ropa="#8b8f9c", ropa2="#6a6e7c", pant="#4a4e5c", pelo="#2b1c12", piel="#d99e74", zap="#2b2d3a", barba="#2b1c12", corte="corto", ancho=1.15), malo=dict(ropa="#3a2a4a", ropa2="#8a2438", pant="#1c1628", pelo="#e6e8ee", piel="#c9b8d8", zap="#1c1628", corte="lado", capucha=1), ald1=dict(ropa="#d8804a", ropa2="#a85f30", pant="#5a4636", pelo="#6b3f22", piel="#f2c79b", zap="#4a3a2c", corte="lado"), ald2=dict(ropa="#4a8ab0", ropa2="#356a8a", pant="#4a3a5a", pelo="#d2a14c", piel="#f4cfa8", zap="#4a3a2c", corte="coletas"),
 gua=dict(ropa="#b0283c", ropa2="#8b8f9c", pant="#4a4e5c", pelo="#5a3a22", piel="#e8b48a", zap="#2b2d3a", barba="#5a3a22", corte="corto", gorra="#8b8f9c", ancho=1.2), cien=dict(ropa="#ffffff", ropa2="#e6e8ee", pant="#3a4a7a", pelo="#7a4524", piel="#f4cfa8", zap="#2b2d3a", corte="coleta", gafas2=1), cie2=dict(ropa="#ffffff", ropa2="#e6e8ee", pant="#33406e", pelo="#8b8f9c", piel="#c98a62", zap="#2b2d3a", barba="#8b8f9c", corte="lado", corbata="#3f8f6a"))
VE, VE2 = "#7fd43a", "#a8f04a"
class Bicho:   # mascota inventada: orejas grandes y cola. s.verde(si) la enferma
    def __init__(s, g, esc=1.0):
        s.v = vac((0, 0, -60), g); s.v.scale = (esc,) * 3; s.c = []; s.cs = []
        for col, col2 in (("#ff9a5a", "#ffe0c0"), (VE, "#dff8b0")):
            c = vac((0, 0, 0), s.v); a, b = mat(col, .55), mat(col2, .6); caja((1.0, 1.5, .95), (0, .3, .85), a, c, .32); caja((.8, .5, .6), (0, -.3, .7), b, c, .2); [caja((.3, .34, .6), (x, y, .3), a, c, .12) for x in (-.33, .33) for y in (-.2, .8)]; h = vac((0, -.55, 1.45), c); caja((1.3, 1.1, 1.05), (0, 0, .2), a, h, .34); caja((.6, .3, .4), (0, -.55, 0), b, h, .14); bola(.1, (0, -.72, .12), mat("#2b1c12", .3), h); [(caja((.34, .16, .95), (x * .5, .1, 1.0), a, h, .14, (0, x * 16, 0)), caja((.18, .1, .62), (x * .5, .01, 1.0), b, h, .08, (0, x * 16, 0))) for x in (-1, 1)]; o = ojos(h, .95, "#5a3420" if col != VE else "#3a5a1a", 0 if col != VE else -14); o.v.location = (0, -.56, .36); q = vac((0, 1.0, 1.1), c); caja((.34, .8, .34), (0, .3, .2), a, q, .14, (34, 0, 0)); bola(.26, (0, .72, .52), b, q); s.c.append((c, h, o, q))
        s.b = [bola(rn.uniform(.07, .17), (0, 0, -60), mat(VE2, .1, 0, 1.2), s.v) for _ in range(12)]
    def pon(s, t, pos, giro=0, verde=False, est=0, salta=0):
        s.v.location = (pos[0], pos[1], pos[2] + abs(math.sin(t * 7)) * salta); s.v.rotation_euler = (0, 0, R(giro))
        for i, (c, h, o, q) in enumerate(s.c):
            si = i == int(verde); c.location.z = 0 if si else -90
            if si: h.rotation_euler = (R(-22 * est + 5 * math.sin(t * 2.3)), R(5 * math.sin(t * 1.9)), 0); o(t, 0, 0, .4); q.rotation_euler = (0, 0, R(26 * math.sin(t * 8)))
        for i, o in enumerate(s.b): u = (t * .8 + i / 12) % 1; o.location = (.75 * math.sin(i * 2.4), .2 + .7 * math.cos(i * 1.7), .9 + 2.2 * u) if verde else (0, 0, -60); o.scale = (1.3 * (1 - u) + .05,) * 3
def nubeV(g, n=26, r=.4):   # nube de contagio que se expande por el suelo
    c = [(bola(rn.uniform(.5, 1.2) * r, (0, 0, -60), mat(VE2 if k % 2 else VE, .8, 0, .35), g), k * 2.4, rn.uniform(.5, 1), rn.uniform(.1, 1)) for k in range(n)]
    def f(t, t0, pos, tam=3, dur=1.0):
        k = (t - t0) / dur
        for o, a, v, z in c: q = out(k); o.location = (pos[0] + math.cos(a + k) * v * tam * q, pos[1] + math.sin(a + k) * v * tam * q, pos[2] + z * 1.0 * (.4 + q)) if 0 <= k < 1 else (0, 0, -60); o.scale = (max(.01, 1.4 * (1 - k)),) * 3
    return f
def burb(g, n=30): return [(bola(rn.uniform(.06, .16), (0, 0, -60), mat(VE2, .1, 0, 1.2), g), k) for k in range(n)]
def ponburb(bs, t, qs):   # burbujas de enfermo sobre los personajes
    for o, k in bs:
        if not qs: o.location = (0, 0, -60); continue
        q = qs[k % len(qs)].raiz.location; u = (t * .9 + k * .37) % 1; o.location = (q.x + .7 * math.sin(k * 2.4), q.y - .5 + .4 * math.cos(k * 1.3), q.z + 2.6 + 1.9 * u) if q.z > -5 else (0, 0, -60); o.scale = (1.3 * (1 - u) + .05,) * 3
def plaza(x0, cielo, amb=1.0):
    g = vac((x0, 0, 0)); fon(g, cielo, em=1.0, y=60, w=260, h=150, z=44); caja((60, 60, .4), (0, 16, -.2), matimg("x_adoq", .9, 0, False, (6, 6)), g, 0)
    for x, y, s, c, tj, gi, w in ((-7.0, 8.5, 1.05, "#f2e2c4", "#b0503a", 14, 3.8), (-3.2, 11.5, 1.1, "#e8cfa8", "#5a6a9a", 4, 3.4), (.8, 12.5, 1.25, "#f4e8d4", "#a8603a", 0, 3.8), (5.0, 11.2, 1.05, "#dcc8b0", "#4a7a6a", -6, 3.6), (8.4, 8.2, 1.1, "#f2dcb8", "#8a4a5a", -16, 3.8)): casona(g, x, y, s, c, tj, gi, w)
    fu = vac((0, 5.4, 0), g); cil(1.9, .8, (0, 0, .4), matimg("x_muro", .8), fu, v=24, bev=.1); cil(1.65, .1, (0, 0, .78), mat("#4fc0e8", .08, 0, .3), fu, v=24); cil(.34, 2.0, (0, 0, 1.4), matimg("x_muro", .8), fu, r2=.24); cil(.9, .3, (0, 0, 2.5), matimg("x_muro", .8), fu, r2=1.05); return g
def luces(g, k=1.0, c=("#fff0d2", "#bcd4ff", "#ffe6c0")): luz("AREA", (-7, -8, 11), 1400 * k, c[0], 6, g, (0, 1, 2)); luz("AREA", (8, -6, 7), 560 * k, c[1], 5, g, (0, 1, 2)); luz("AREA", (0, 13, 13), 1100 * k, c[2], 6, g, (0, 1, 2))

# ================= A. La plaza: el gancho y la ciudad =================
A_ = plaza(0, "x_dia"); luces(A_); bA = Bicho(A_, 1.0); nA = nubeV(A_, 30, .42); ge = [Pj(k, A_, (x, y, 0), g, .88) for k, x, y, g in (("ald1", -2.5, .6, 40), ("maga", 2.5, .5, -40), ("ald2", -1.6, 3.0, 20), ("gue", 1.7, 3.0, -20))]; eq = [esqueleto(A_, .95) for _ in ge]; hA = [humo(A_, 9, "#f4efdf", .22) for _ in ge]; bgA = burb(A_); cH = Pj("caz", A_, (-1.5, -.2, 0), 20, .95); cL = Pj("maga", A_, (1.6, -.1, 0), -24, .92); cL.voz = "L"; saco = vac((0, 0, -60), A_); caja((1.1, .8, 1.2), (0, 0, .6), tela("#8a5a34", .9, 10), saco, .3); cil(.34, .3, (0, 0, 1.25), tela("#8a5a34", .9, 10), saco, r2=.44); hS = humo(A_, 12, VE2, .22)
for i, q in enumerate(ge): d_ = EPI + .18 + .16 * i; q.poses = [(-9, "explica" if i % 2 else "pie", 0), (d_, "manos_arriba", .12)]; q.emos = [(-9, "feliz", 0), (d_, "susto", .08)]; q.mira = [(-9, (0, -.5), 0)]; q.tiembla = [(d_, d_ + .6, 1.6)]
cH.poses = [(-9, "agarra", 0), (SAC + .25, "ofrece", .2), (VERD, "pie", .2)]; cH.emos = [(-9, "feliz", 0), (VERD + .5, "nervio", .15)]; cH.mira = [(-9, (.7, -.6), 0)]; cL.poses = [(-9, "pie", 0), (SAC + .4, "manos_arriba", .2), (Z[5], "susurra", .2), (VERD + .3, "senala", .2)]; cL.emos = [(-9, "feliz", 0), (Z[5], "nervio", .1)]; cL.mira = [(-9, (-.6, -.7), 0)]
def actA(t):
    h = t < Z[1]; m = Z[4] <= t < Z[6]; [q.pon(t) for q in ge + [cH, cL]]
    if h:
        e = su((t - EPI + .3) / .28) * (t < EPI) ; b_ = -1.4 * su((t - EPI) / .1) * (1 - su((t - EPI - .2) / .3)); bA.pon(t, (0, -1.6, 0), 8 * math.sin(t * 2), t > .5, e + b_); nA(t, EPI, (0, -.8, .6), 3.6, 1.3); cH.raiz.location.z = cL.raiz.location.z = -60
        for i, (q, s_, f_) in enumerate(zip(ge, eq, hA)): d_ = EPI + .85 + .16 * i; f_(t, d_, (q.base.x, q.base.y, 1.8), 1.5, .6); v_ = t > d_; q.raiz.location.z = -60 if v_ else q.raiz.location.z; s_.location = (q.base.x, q.base.y - .1, .1 + .9 * abs(math.cos((t - d_) * 9)) * math.exp(-(t - d_) * 6)) if v_ else (0, 0, -60); s_.rotation_euler = (0, 0, q.raiz.rotation_euler.z)
        ponburb(bgA, t, ge if t > EPI + .1 else []); saco.location.z = -60; hS(t, -9, (0, 0, 0))
    else:
        for q in ge: q.raiz.location.z = -60
        for s_ in eq: s_.location.z = -60
        [f_(t, -9, (0, 0, 0)) for f_ in hA]; nA(t, -9, (0, 0, 0)); ponburb(bgA, t, []); u = back((t - SAC) / .4); saco.location = (.1, -.9, .04 * abs(math.sin(t * 22)) if t < SAC else 0); saco.rotation_euler = (0, R(5 * math.sin(t * 20)) if t < SAC else R(74 * su((t - SAC) / .3)), 0); bA.pon(t, (.2, -1.3 - .5 * u, 0), 6 * math.sin(t * 2), True, 0, .12) if t > SAC else bA.pon(t, (0, 0, -60)); hS(t, SAC, (.1, -1.0, .9), 1.8, .7)
DECORADOS["A"] = (A_, actA, ("#dfe8ff", .4))

# ================= B. El templo del jefe =================
B_ = vac((200, 0, 0)); cuarto(B_, 15, 13, 17, matimg("x_templo", .9, 0, False, (3, 3)), matimg("x_templo", .9, 0, False, (2, 2)), zoc="#3a4a34"); [(cil(.8, 14, (x, y, 7), matimg("x_templo", .9), B_, v=12), caja((2, 2, .6), (x, y, .3), mat("#5a6a48", .9), B_, .08)) for x in (-5.4, 5.4) for y in (4.2, -1.2)]; [(cil(.34, .5, (x, 1.6, 2.2), mat("#c79a3a", .3, .8), B_, r2=.5), luz("POINT", (x, 1.4, 3.0), 170, VE2, .4, B_)) for x in (-4.2, 4.2)]; ll = [bola(.24, (x, 1.6, 2.7), mat(VE2, .4, 0, 5), B_) for x in (-4.2, 4.2) for _ in range(5)]
je = vac((0, 3.2, 0), B_); mj, mj2, dor = mat("#3f7a8a", .5), mat("#a83a5a", .5), mat("#d8b04a", .3, .8); [caja((3.0 - .24 * k, 2.4 - .2 * k, 1.0), (0, 0, .5 + .85 * k), mj if k % 2 else mj2, je, .3, (0, 0, 9 * math.sin(k * 1.3))) for k in range(4)]; jc = vac((0, -.3, 3.9), je); caja((3.4, 2.2, 2.6), (0, 0, 1.2), mj, jc, .5); caja((2.6, .4, 1.1), (0, -1.05, .5), dor, jc, .16); [caja((.24, .3, .6), (-1.0 + .4 * k, -1.2, .1), mat("#fff6e0", .4), jc, .08) for k in range(6)]; [(caja((.8, .24, .5), (x * .78, -1.08, 1.75), mat("#1a1420", .4), jc, .1, (0, x * -12, 0)), bola(.17, (x * .78, -1.24, 1.75), mat("#ffe24a", .2, 0, 5), jc)) for x in (-1, 1)]; [caja((.3, .2, 1.7), (math.sin(R(a)) * 1.9, .3, 2.3 + math.cos(R(a)) * 1.2), mat(c, .5), jc, .1, (0, a, 0)) for a, c in zip(range(-72, 73, 24), ("#e23b45", "#ffb03f", "#4dba7a", "#ffd23f", "#4dba7a", "#ffb03f", "#e23b45"))]; jb = [vac((x * 2.1, -.4, 3.1), je) for x in (-1, 1)]; [(caja((.7, .7, 2.0), (0, 0, -.8), mj, q, .24), caja((.8, .8, .3), (0, 0, -1.5), dor, q, .1), caja((.9, .9, .8), (0, -.1, -2.0), mj, q, .3)) for q in jb]
bh = [Pj(k, B_, (x, y, 0), g, .84) for k, x, y, g in (("caz", -1.9, -1.0, 168), ("maga", 1.9, -.9, -168), ("gue", 0, -.3, 180), ("cura", -3.2, .4, 150))]; nB = nubeV(B_, 34, .5); bB = burb(B_, 40); s05 = letrero(B_, "x_2005", 2.7, 1.16, "#1c1628"); ssg = letrero(B_, "x_seguro", 2.9, 1.45, "#ffffff"); bBi = Bicho(B_, .62); esp_ = [caja((.12, .1, 1.7), (0, -.3, -.9), mat("#d8e6f4", .15, .9), q.mano["d"], .03, (-80, 0, 0)) for q in (bh[2],)]
for i, q in enumerate(bh): q.poses = [(-9, "manos_arriba" if i % 2 else "enfado", 0), (PEG + .1 * i, "golpe_arriba", .15), (Z[2], "explica", 0)]; q.tiembla = [(JEF + 1.0, Z[2], .7)]; q.giros = [(-9, q.giro, 0), (PEG, (30, -30, 0, 50)[i], .25), (Z[2], q.giro, 0)]; q.emos = [(-9, "susto", 0)]
def actB(t):
    [q.pon(t) for q in bh]; k = t - JEF; a = su(k / .4); jc.rotation_euler = (R(-12 * math.sin(t * 1.7) * .4), R(4 * math.sin(t * 1.3)), R(6 * math.sin(t * .9))); [setattr(q, "rotation_euler", (R(-(40 + 100 * a + 9 * math.sin(t * 5 + i))), 0, R((-1, 1)[i] * 14))) for i, q in enumerate(jb)]; je.location.z = .1 * math.sin(t * 2)
    nB(t, JEF + .45, (0, .6, .6), 5.0, 1.8) if t < Z[2] else nB(t, -9, (0, 0, 0)); ponburb(bB, t, (bh[:1] if t < PEG else bh) if t > JEF + .9 else []); pop(s05, t, Z[1] + .1, JEF, (0, -.4, 6.7), .9, -4, True); pop(ssg, t, TEM, Z[3], (0, -.6, 6.4), .95, -4, True); bBi.pon(t, (.9, -2.2, 0), 160, t > PEG, 0, .1)
    for i, o in enumerate(ll): u = (t * 1.6 + i * .21) % 1; o.location.z = 2.4 + .9 * u; o.scale = (1.1 - u,) * 3
DECORADOS["B"] = (B_, actB, ("#a8d88a", .26)); luz("AREA", (-5, -8, 9), 620, "#ffe6b8", 5, B_, (0, 1, 2)); luz("AREA", (6, -6, 6), 380, "#8fd8ff", 5, B_, (0, 1, 2)); luz("AREA", (0, 5.6, 9), 560, VE2, 5, B_, (0, 0, 2))

# ================= C. La puerta del templo: guarda a la mascota =================
C_ = vac((400, 0, 0)); fon(C_, "x_plaga", em=.95, y=50, w=180, h=120, z=36); caja((60, 50, .4), (0, 14, -.2), mat("#4a6a3a", .95), C_, 0); [caja((9 - 1.6 * k, 7, 1.4), (0, 11, .7 + 1.4 * k), matimg("x_templo", .9), C_, .08) for k in range(5)]; caja((2.6, .4, 3.6), (0, 7.4, 1.8), mat("#0c140c", .9), C_, .1); [caja((.7, .6, 4.0), (x, 7.3, 2.0), mat("#6a7a50", .9), C_, .1) for x in (-1.7, 1.7)]; caja((4.6, .7, .7), (0, 7.3, 4.2), mat("#6a7a50", .9), C_, .1); [arbol(C_, x, y, s, c) for x, y, s, c in ((-5.4, 6, 1.5, "#3a7a3a"), (5.6, 5, 1.6, "#4a8a3a"), (-7, 11, 2, "#2f6a34"), (7.5, 12, 2, "#3a7a3a"))]; cC = Pj("caz", C_, (-1.0, -.6, 0), 22, 1.0); cC.voz = "H"; bC = Bicho(C_, .85); bg_ = vac((1.0, -.9, 0), C_); caja((1.3, 1.0, 1.4), (0, 0, .7), tela("#8a5a34", .9, 10), bg_, .34); cil(.5, .22, (0, 0, 1.45), tela("#6a4026", .9, 10), bg_, r2=.6); caja((1.1, .1, .16), (0, -.52, .9), mat("#c79a3a", .3, .7), bg_, .03)
cC.poses = [(-9, "agarra", 0), (LUE, "saluda", .2)]; cC.emos = [(-9, "feliz", 0), (LUE, "pillo", .1)]; cC.mira = [(-9, (.6, -.7), 0), (LUE, (.2, 0), .15)]
def actC(t):
    cC.pon(t); u = cl((t - Z[3] - .35) / max(.3, LUE - Z[3] - .35)); x = .2 + .8 * su(u); z = 2.4 * 4 * u * (1 - u) * .8 + 1.1 * u; bC.pon(t, (x, -1.5 + .6 * u, z), -10, True, 0, .1 if u == 0 else 0); bC.v.scale = (.85 * (1 - .45 * u),) * 3
    if u >= 1: bC.v.location = (1.0, -.9, .85 + .1 * math.sin(t * 5))
    bg_.scale = (1 + .06 * math.sin(t * 24) * (u >= 1), 1, 1 - .1 * math.exp(-max(0, t - LUE) * 7) * (u >= 1))
DECORADOS["C"] = (C_, actC, ("#cfe0a8", .36)); luces(C_, 1.1, ("#fff0c8", "#a8d8ff", "#d8f09a"))

# ================= E. La ciudad llena de esqueletos =================
E_ = plaza(600, "x_plaga"); luces(E_, .75, ("#fff0b8", "#a8c8ff", "#c8f07a")); eE = [esqueleto(E_, .8) for _ in range(26)]; pe = []; nE = nubeV(E_, 40, .5); eg = [Pj(k, E_, (0, 0, 0), 0, .8) for k in ("ald1", "ald2", "gue", "maga")]; hE = [humo(E_, 7, "#f4efdf", .2) for _ in eg]
for k in range(26): a = k * 2.4; r = 1.3 + .75 * math.sqrt(k) * 1.15; pe.append((math.cos(a) * r, .6 + math.sin(a) * r * .8 + (3.2 if -1.2 < math.sin(a) * r * .8 - 4.2 < 1.6 and abs(math.cos(a) * r) < 2.2 else 0), rn.uniform(-50, 50), Z[6] + .25 + .055 * k))
for i, q in enumerate(eg): x, y = ((-3.4, -1.6), (3.3, -1.2), (-2.2, 2.4), (2.6, 2.6))[i]; q.sitio = [(-9, (x * 1.6, y, 0), 0), (Z[6], (x * .45, y * .6, 0), 1.1)]; q.anda = [(Z[6], Z[6] + 1.1, 4)]; q.poses = [(-9, "manos_arriba", 0)]; q.emos = [(-9, "susto", 0)]; q.giros = [(-9, 50 if x > 0 else -50, 0)]
def actE(t):
    nE(t, Z[6] + .2, (0, .5, .5), 6, 2.6)
    for i, (q, f_) in enumerate(zip(eg, hE)): q.pon(t); d_ = Z[6] + 1.1 + .12 * i; p_ = q.raiz.location.copy(); f_(t, d_, (p_.x, p_.y, 1.6), 1.4, .6); q.raiz.location.z = -60 if t > d_ else q.raiz.location.z
    for o, (x, y, g, t0) in zip(eE, pe): k = t - t0; o.location = (x, y, 3.0 * max(0, 1 - k / .22) ** 2 * (k < .22) + .25 * abs(math.sin(k * 12)) * math.exp(-k * 6)) if k > 0 else (0, 0, -60); o.rotation_euler = (0, 0, R(g))
DECORADOS["E"] = (E_, actE, ("#d0e0a0", .36))

# ================= F. Curar / huir / contagiar (tres rincones) =================
F1 = hab(800, "#e8d8b8", "suelo_claro", 11, 9, 17, "#c79a3a", luces=dict(e=(480, 340, 280), c=("#fff0d0", "#c8f0d0", "#ffe0a0"))); [caja((5, .06, .8), (0, 4.4, 8 - 2.2 * k), mat("#d8c49a", .8), F1, 0) for k in range(3)]; [(caja((2.0, 3.0, .5), (x, 1.6, .7), mat("#ffffff", .8), F1, .16), caja((2.1, .3, 1.6), (x, 3.0, 1.0), mat("#8a5a34", .7), F1, .06), caja((1.4, .8, .34), (x, 2.4, 1.05), mat("#f4f8ff", .8), F1, .14)) for x in (-2.4, 2.4)]; f1c = Pj("cura", F1, (0, -.6, 0), 0, 1.0); f1e = [Pj(k, F1, (x, 1.7, 1.05), 0, .8) for k, x in (("ald1", -2.4), ("ald2", 2.4))]; bF1 = burb(F1, 24); osta = [bola(.09, (0, 0, -60), mat("#fff3b0", .2, 0, 6), F1) for _ in range(26)]; pot = vac((0, -.3, .1), f1c.mano["d"], (-60, 0, 0)); cil(.24, .4, (0, 0, 0), mat("#ffd23f", .1, 0, 1.0), pot); cil(.1, .24, (0, 0, .3), mat("#ffffff", .2), pot)
f1c.poses = [(-9, "golpe_arriba", 0), (Z[7] + .5, "ofrece", .25)]; f1c.emos = [(-9, "feliz", 0)]
for q in f1e: q.poses = [(-9, "sentado", 0), (Z[7] + .8, "sent_arriba", .2)]; q.emos = [(-9, "pena", 0), (Z[7] + .8, "feliz", .1)]
def actF1(t):
    [q.pon(t) for q in [f1c] + f1e]; ponburb(bF1, t, f1e if t < Z[7] + .7 else [])
    for i, o in enumerate(osta): u = (t * 1.1 + i * .37) % 1; o.location = (3.0 * math.sin(i * 2.4) * (.3 + u), .6 + 1.2 * math.cos(i * 1.7), 1.2 + 3.4 * u); o.scale = (1.3 * (1 - u),) * 3
DECORADOS["F1"] = (F1, actF1, ("#fff0d0", .4))
F2 = vac((1000, 0, 0)); fon(F2, "x_campo", em=1.05, y=60, w=200, h=120, z=30); caja((90, 80, .4), (0, 26, -.2), matimg("x_prado", .95, 0, False, (6, 6)), F2, 0); caja((3.6, 80, .06), (0, 26, 0), mat("#d8a868", .95), F2, 0); [montana(F2, x, 52, r, h, "#c88a6a", None) for x, r, h in ((-18, 16, 14), (6, 20, 18), (24, 14, 12))]; [arbol(F2, *q) for q in ((-5.6, 9, 1.4, "#8aa83a"), (5.8, 7, 1.3, "#a8b83a"), (-7, 17, 1.6, "#8aa83a"), (7.4, 18, 1.8, "#a8b83a"))]; f2q = [Pj(k, F2, (x, y, 0), 0, .9) for k, x, y in (("ald2", -1.2, -1.2), ("ald1", 1.2, -.4), ("maga", -1.6, 2.2), ("gue", 1.5, 3.2))]; mal = [vac((0, 0, -.4), q.mano["i"]) for q in f2q]; [(caja((.9, .36, .7), (0, 0, -.45), mat(c, .5), v, .08), caja((.4, .1, .1), (0, 0, 0), mat("#3a2a1a", .5), v, .03)) for v, c in zip(mal, ("#c4523c", "#3f7fae", "#e0a030", "#5a9a5a"))]; hF2 = [humo(F2, 7, "#e8c890", .2) for _ in f2q]
for i, q in enumerate(f2q): q.anda = [(-9, 1e6, 4.6)]; q.poses = [(-9, "corre", 0)]; q.emos = [(-9, "susto", 0)]
def actF2(t): [q.pon(t) for q in f2q]; [setattr(q.raiz.location, "y", q.base.y - 1.5 * (t - HUY)) for q in f2q]; [f_(t, HUY + ((t - HUY + .13 * i) // .4) * .4 - .13 * i, (q.base.x, q.base.y - 1.5 * (t - HUY) + .6, .1), .7, .4) for i, (f_, q) in enumerate(zip(hF2, f2q))]
DECORADOS["F2"] = (F2, actF2, ("#ffe0b8", .44)); luces(F2, .85, ("#ffe0a8", "#ffc0a0", "#fff0c0"))
F3 = vac((1200, 0, 0)); fon(F3, "x_plaga", em=.9, y=50, w=180, h=110, z=34); [casona(F3, x, 9 + abs(x) * .1, 1.0, "#d8c8a8", c, 0, 3.6) for x, c in ((-6.4, "#5a4a7a"), (-1.6, "#7a4a4a"), (3.2, "#4a6a5a"), (8, "#5a4a7a"))]; caja((60, 50, .4), (0, 14, -.2), matimg("x_adoq", .9, 0, False, (5, 5)), F3, 0); f3m = Pj("malo", F3, (0, -1.2, 0), 0, 1.0); f3b = [Pj(k, F3, (x, 3.4, 0), g, .84) for k, x, g in (("ald1", -2.0, 160), ("maga", 0, 180), ("ald2", 2.0, 200))]; bF3 = burb(F3, 30); nF3 = nubeV(F3, 26, .4); bch = Bicho(F3, .6); f3m.poses = [(-9, "susurra", 0), (CON + .75, "explica", .2)]; f3m.emos = [(-9, "pillo", 0)]; f3m.mira = [(-9, (.6, 0), 0), (CON + .7, (0, 0), .2)]
for q in f3b: q.poses = [(-9, "explica", 0), (CON + 1.1, "manos_arriba", .15)]
def actF3(t): f3m.pon(t); [q.pon(t) for q in f3b]; ponburb(bF3, t, [f3m] + (f3b if t > CON + 1.1 else [])); nF3(t, CON + .85, (0, 2.4, .6), 3.0, 1.2); u = su((t - CON - .6) / .5); bch.pon(t, (1.1 - .4 * u, -1.4 + 3.4 * u, 0), 180 * u, True, 0, .3)
DECORADOS["F3"] = (F3, actF3, ("#b0c890", .34)); luces(F3, .6, ("#ffe8c0", "#b890ff", "#c8f07a"))

# ================= G. La puerta de la muralla =================
G_ = vac((1400, 0, 0)); fon(G_, "x_dia", em=1.0, y=50, w=180, h=120, z=36); caja((60, 50, .4), (0, 14, -.2), matimg("x_adoq", .9, 0, False, (5, 5)), G_, 0); mm = matimg("x_muro", .9, 0, False, (2, 2)); [caja((7, 2.4, 9), (x, 5, 4.5), mm, G_, .05) for x in (-6.2, 6.2)]; caja((5.6, 2.4, 3.6), (0, 5, 7.2), mm, G_, .05); [caja((1.1, 2.6, 1.1), (-9 + 2 * k, 5, 9.5), mm, G_, .05) for k in range(10)]; rej = vac((0, 4.4, 0), G_); [caja((.18, .18, 5.6), (-2.4 + .6 * k, 0, 2.8), mat("#3a3f4e", .4, .6), rej, .04) for k in range(9)]; [caja((5.4, .16, .18), (0, 0, .7 + 1.3 * k), mat("#3a3f4e", .4, .6), rej, .04) for k in range(4)]; gJ = Pj("gua", G_, (0, -.6, 0), 0, 1.04); gJ.voz = "J"; scu = letrero(G_, "x_cuar", 4.4, 1.7, "#1a1420"); lan = vac((0, -.1, 0), gJ.mano["i"]); cil(.07, 5.0, (0, 0, .2), mat("#8a5a34", .6), lan); cil(.18, .6, (0, 0, 2.9), mat("#d8dbe4", .3, .8), lan, r2=.01)
esc_ = vac((3.4, 3.4, 0), G_, (-12, 0, 0)); [cil(.09, 9.4, (x, 0, 4.7), mat("#a5744a", .7), esc_) for x in (-.55, .55)]; [cil(.06, 1.2, (0, 0, .6 + .7 * k), mat("#a5744a", .7), esc_, (0, 90, 0)) for k in range(13)]; ge2 = [Pj(k, G_, (3.4, 3, 0), 180, .74) for k in ("ald1", "maga", "ald2", "gue")]; ge3 = [Pj(k, G_, (0, 0, 0), g, .8) for k, g in (("ald2", 70), ("ald1", 70), ("cura", 70))]
gJ.poses = [(-9, "golpe_arriba", 0), (Z[8] + .5, "senala", .2), (Z[9], "jarras" if "jarras" in POSE else "cruza", .2)]; gJ.emos = [(-9, "enfado", 0), (Z[9], "serio", 0)]; gJ.mira = [(-9, (0, 0), 0)]
for i, q in enumerate(ge2): q.poses = [(-9, "manos_arriba" if i % 2 else "golpe_arriba", 0)]; q.anda = [(-9, 1e6, 3.4)]
for i, q in enumerate(ge3): q.poses = [(-9, "susurra", 0)]; q.anda = [(-9, 1e6, 3.6)]; q.emos = [(-9, "pillo", 0)]
def actG(t):
    gJ.pon(t); [q.pon(t) for q in ge2 + ge3]; rej.location.z = 5.4 * (1 - out((t - Z[8]) / .3) ** 2) if t < Z[9] else 0; pop(scu, t, Z[8] + .06, 1e9, (0, 3.4, 7.0), 1.0, -4, True); b = t >= Z[9]
    for i, q in enumerate(ge2): u = ((t - Z[9]) * .34 + i * .25) % 1; q.raiz.location = (3.4, 2.9 + 1.7 * u, 8.4 * u) if b else (0, 0, -60)
    for i, q in enumerate(ge3): q.raiz.location = (-5.2 + 2.6 * (t - Z[9]) - 1.5 * i, 1.6, abs(math.sin(t * 9 + i)) * .1) if b else (0, 0, -60)
DECORADOS["G"] = (G_, actG, ("#dfe8ff", .42)); luces(G_)

# ================= H. La sala de máquinas: reiniciar el mundo =================
H_ = vac((1600, 0, 0)); cuarto(H_, 14, 11, 17, mat("#1c2444", .4), mat("#26305a", .7), zoc="#4fd0ff"); [(caja((1.6, 1.2, 6.4), (x, 4.4, 3.2), mat("#141a34", .4), H_, .08), [caja((.16, .06, .1), (x - .5 + .24 * (k % 5), 3.77, .8 + .5 * (k // 5)), mat(("#4dff88", "#4fd0ff", "#ffd23f")[k % 3], .3, 0, 5), H_, .01) for k in range(50)]) for x in (-5.6, -3.7, 3.7, 5.6)]; mu = vac((0, 2.2, 5.0), H_); mundo(1.7, (0, 0, 0), mat("#4f9ae8", .5, 0, .2), mu); mun = []
for k in range(24): a, b = k * 2.4, math.asin(-.8 + 1.6 * (k + .5) / 24); d_ = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); o = vac(tuple(d_ * 1.62), mu); o.rotation_euler = d_.to_track_quat("Z", "Y").to_euler(); g1 = bola(.42, (0, 0, 0), mat("#4dba7a", .7), o, (1.2, 1.1, .4)); g2 = bola(.43, (0, 0, 0), mat(VE2, .5, 0, 1.4), o, (1.2, 1.1, .42)); mun.append((g1, g2))
anl = [cil(2.4, .1, (0, 2.2, z), mat("#4fd0ff", .3, 0, 3), H_, v=48) for z in (2.6,)]; pal_ = vac((1.5, -.4, 0), H_); caja((1.4, 1.2, 1.6), (0, 0, .8), mat("#ffd23f", .4), pal_, .1); [caja((.3, 1.22, .5), (-.45 + .45 * k, 0, .6), mat("#1a1420", .5), pal_, 0, (0, 24, 0)) for k in range(3)]; pv_ = vac((0, 0, 1.6), pal_); cil(.09, 1.5, (0, 0, .7), mat("#d8dbe4", .3, .8), pv_); bola(.3, (0, 0, 1.5), mat("#e23b45", .2), pv_); hT = Pj("cien", H_, (-.2, -.6, 0), -30, .98); srei = letrero(H_, "x_reinicio", 3.8, 1.66, "#ffffff"); fla = bola(1.0, (0, 2.2, 5.0), mat("#ffffff", .3, 0, 9), H_)
hT.poses = [(-9, "agarra", 0), (REI, "golpe", .14)]; hT.emos = [(-9, "nervio", 0), (REI + .5, "feliz", .1)]
def actH(t):
    hT.pon(t); k = t - REI; pv_.rotation_euler = (0, R(-46 + 92 * back(k / .22, 1)), 0); mu.rotation_euler = (R(16), 0, t * .6 + (18 * out(k / 1.2) if k > 0 else 0)); pop(srei, t, REI + .05, 1e9, (0, .4, 8.1), .95, -4, True); w = k - .16; fla.scale = (max(.001, 2.6 * math.sin(cl(w / .5) * math.pi)),) * 3
    for a, b in mun: a.location.z = 0 if w > .22 else -.5; b.location.z = -.6 if w > .22 else 0
DECORADOS["H"] = (H_, actH, ("#6a8af0", .32)); luz("AREA", (-5, -7, 8), 480, "#ffe6c8", 5, H_, (0, 0, 2)); luz("AREA", (5, -6, 6), 380, "#7fd8ff", 5, H_, (0, 0, 2)); luz("POINT", (0, 0, 5.4), 240, "#a8e0ff", .8, H_)

# ================= L. El laboratorio de verdad =================
L_ = hab(1800, "#cfe6ea", "suelo_claro", 13, 10, 17, "#ffffff", luces=dict(e=(520, 400, 300), c=("#ffffff", "#cfe8ff", "#e0fff0"))); graf = vac((-1.7, 4.7, 5.6), L_); caja((4.3, .14, 3.0), (0, .08, 0), mat("#8b8f9c", .4), graf, .06); plano(4.1, 2.75, (0, 0, 0), matimg("x_graf", .4, .5), graf); tv = tele(L_, (3.3, 4.6, 5.7), ["x_ciudad"], 3.0, 0, 1.3, False); mesa(L_, (0, .5, 0), 5.6, 1.7, 1.8, "#d8dce6"); [(cil(.26, .7, (x, .3, 2.2), mat(c, .05, 0, .6), L_, r2=.12), cil(.1, .3, (x, .3, 2.68), mat("#e8f6ff", .05), L_)) for x, c in ((-2.1, VE), (-1.5, "#ff7ab0"), (2.0, "#4fd0ff"))]; mic = vac((.9, .3, 1.8), L_); caja((.7, .8, .14), (0, 0, .07), mat("#3a3f4e", .4), mic, .04); caja((.2, .24, 1.0), (0, .26, .55), mat("#e6e8ee", .4), mic, .05); cil(.14, .9, (0, -.02, .95), mat("#3a3f4e", .4), mic, (32, 0, 0)); l1 = Pj("cien", L_, (-1.35, -.7, 0), 16, .95); l2 = Pj("cie2", L_, (1.45, -.7, 0), -16, .98); hol = vac((0, -.9, 3.0), L_); bLi = Bicho(L_, .42)
l1.poses = [(-9, "explica", 0), (CIE + .3, "senala", .2)]; l2.poses = [(-9, "cruza", 0), (kw(10, "epidemias", -.1), "manos_arriba", .2)]; l1.emos = [(-9, "feliz", 0)]; l2.emos = [(-9, "susto", 0)]
def actL(t): l1.pon(t); l2.pon(t); pon_tele(tv, "x_ciudad"); bLi.pon(t, (0, .2, 1.86), 24 * math.sin(t * 1.3), True, 0, .06)
DECORADOS["L"] = (L_, actL, ("#e8f4ff", .42))

# ================= Q. ¿Y tú? =================
Q_ = plaza(2000, "x_dia"); luces(Q_); bQ = Bicho(Q_, 1.0); q1, q2, q3 = Pj("cura", Q_, (-1.75, 1.0, 0), 10, .9), Pj("ald1", Q_, (0, 1.7, 0), 0, .9), Pj("malo", Q_, (1.75, 1.0, 0), -10, .9); nQ = nubeV(Q_, 24, .36); bQb = burb(Q_, 20); osQ = [bola(.08, (0, 0, -60), mat("#fff3b0", .2, 0, 6), Q_) for _ in range(20)]
q1.poses = [(-9, "cruza", 0), (CU, "golpe_arriba", .15), (HU, "pie", .2)]; q2.poses = [(-9, "cruza", 0), (HU, "corre", .1), (CO, "manos_arriba", .2)]; q3.poses = [(-9, "cruza", 0), (CO, "explica", .15)]; q3.emos = [(-9, "pillo", 0)]; q1.emos = [(-9, "normal", 0), (CU, "feliz", .1)]; q2.emos = [(-9, "normal", 0), (HU, "susto", .1)]; q1.salta = [(CU, .7, .4)]; q2.anda = [(HU, CO, 6)]; q2.salta = [(HU, .5, .3)]; q3.salta = [(CO, .7, .4)]
for q in (q1, q2, q3): q.mira = [(-9, (0, -.3), 0)]
def actQ(t):
    [q.pon(t) for q in (q1, q2, q3)]; e = 0
    for g_ in (CO + .9, CO + 2.4): e += su((t - g_ + .3) / .28) * (t < g_) - 1.3 * su((t - g_) / .1) * (1 - su((t - g_ - .2) / .3)) * (t >= g_)
    bQ.pon(t, (0, -1.7, 0), 10 * math.sin(t * 1.6), True, e, .05); nQ(t, CO + .9, (0, -2.6, 1.0), 2.2, 1.0) if t < CO + 2.2 else nQ(t, CO + 2.4, (0, -2.6, 1.0), 2.2, 1.0); ponburb(bQb, t, [q3] if t > CO else [])
    for i, o in enumerate(osQ): u = (t * 1.3 + i * .37) % 1; o.location = (-1.75 + 1.0 * math.sin(i * 2.4), .6 + .5 * math.cos(i), 1.0 + 3.6 * u) if CU < t < HU + .3 else (0, 0, -60)
DECORADOS["Q"] = (Q_, actQ, ("#dfe8ff", .4))

PLANOS = [
 (0, EPI + .1, "A", cam((1.4, -7.4, 3.6), (.8, -6.0, 3.0), (0, .4, 2.6), (0, -.6, 2.3), 29, 31, 4)),
 (EPI + .1, Z[1], "A", cam((-.8, -8.2, 5.2), (-.2, -8.8, 5.6), (0, .8, 2.7), (0, .8, 2.7), 28, 28, 5)),
 (Z[1], JEF + .3, "B", cam((-1.6, -9.6, 3.0), (-.8, -8.6, 3.2), (0, 2.4, 4.3), (0, 2.4, 4.4), 28, 29, 5)),
 (JEF + .3, PEG, "B", cam((2.0, -4.6, 4.6), (1.3, -3.9, 4.5), (0, 3.0, 4.6), (0, 3.0, 4.8), 28, 29, 4)),
 (PEG, Z[2], "B", cam((.6, -8.4, 4.6), (.1, -7.4, 4.2), (0, -.4, 3.1), (0, -.4, 3.0), 29, 31, 4)),
 (Z[2], Z[3], "B", cam((-2.4, -9.2, 6.4), (-1.2, -8.8, 6.0), (0, 1.4, 3.8), (0, 1.4, 3.8), 28, 29, 5)),
 (Z[3], Z[4], "C", cam((1.2, -7.4, 3.4), (.5, -6.4, 3.2), (0, -.4, 2.9), (.1, -.4, 2.8), 31, 33, 3)),
 (Z[4], Z[5], "A", cam((1.6, -7.8, 3.6), (.8, -7.0, 3.4), (0, .4, 2.9), (0, .2, 2.8), 30, 32, 4)),
 (Z[5], Z[6], "A", cam((-.5, -7.6, 3.7), (.3, -6.8, 3.6), (.5, -.4, 2.8), (.7, -.4, 2.9), 31, 32, 3)),
 (Z[6], ESQ + .1, "E", cam((2.0, -9.4, 5.0), (1.2, -9.6, 6.6), (0, 1.2, 2.4), (0, 1.2, 2.0), 28, 28, 5)),
 (ESQ + .1, Z[7], "E", cam((-1.0, -9.8, 8.4), (-.2, -10.6, 9.6), (0, 1.6, 1.6), (0, 1.6, 1.4), 28, 27, 6)),
 (Z[7], HUY, "F1", cam((.8, -7.4, 3.8), (.3, -6.4, 3.6), (0, .4, 3.1), (0, .4, 3.0), 30, 32, 3)),
 (HUY, CON, "F2", cam((2.2, -8.6, 2.6), (1.4, -8.2, 2.6), (0, 0, 2.9), (0, -1, 2.9), 29, 30, 4)),
 (CON, Z[8], "F3", cam((-1.2, -6.2, 3.4), (-.5, -5.6, 3.3), (.2, .4, 2.9), (.2, .4, 2.9), 31, 32, 3)),
 (Z[8], Z[9], "G", cam((.9, -7.0, 2.8), (.3, -6.0, 2.8), (0, .6, 3.9), (0, .6, 4.0), 29, 31, 4)),
 (Z[9], REI - .1, "G", cam((-1.6, -9.0, 4.0), (-.4, -9.6, 4.6), (.4, 2.4, 4.0), (.9, 2.4, 4.8), 28, 28, 5)),
 (REI - .1, Z[10], "H", cam((-1.4, -8.4, 4.2), (-.4, -7.6, 4.4), (.2, .8, 4.2), (.1, .8, 4.6), 29, 30, 4)),
 (Z[10], kw(10, "entender", -.1), "L", cam((1.4, -8.2, 4.0), (.3, -7.0, 3.9), (.1, .8, 3.8), (.1, .8, 3.7), 30, 31, 4)),
 (kw(10, "entender", -.1), Z[11], "L", cam((.1, -5.0, 3.3), (.05, -2.6, 3.2), (0, 2.4, 3.0), (-.02, 2.4, 2.8), 30, 31, 4)),
 (Z[11], FIN + 9, "Q", cam((.6, -8.4, 3.6), (0, -7.6, 3.4), (0, .2, 2.9), (0, .2, 2.75), 30, 31, 4)),
]
