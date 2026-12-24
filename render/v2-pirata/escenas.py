# El juego que se vengó de los piratas. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "mundo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
Z = [CORTE(i) for i in range(len(FR))]; VEN = kw(0, "vengó", -.35); MON = kw(1, "montas", -.2); VND = kw(1, "vendes", -.2); SUB = kw(2, "suben", -.3); TRA = kw(2, "trampa", -.35); TOM = kw(3, "toma", -.15); LLE = kw(4, "llega", -.2); NAD = kw(5, "nadie", -.2); BAJ = kw(6, "baja", -.1); ARU = kw(6, "arruinas", -.4); FOR = kw(7, "foro", -.25); PIR = kw(8, "piratean", -.2); LOP = kw(9, "piratearon", -.3); ENT = kw(10, "entera", -.35)
PIEL = "#f2c79b"
TIPO.update(pir=dict(ropa="#c4303a", ropa2="#ffffff", pant="#2b2d3a", pelo="#2b1c12", piel="#e8b48a", zap="#1c1628", barba="#2b1c12", corte="revuelto", ancho=1.15), pir2=dict(ropa="#3f7f8a", ropa2="#ffffff", pant="#4a3a5a", pelo="#b5532a", piel="#f4cfa8", zap="#1c1628", corte="melena"), pir3=dict(ropa="#8a5cf6", ropa2="#ffd23f", pant="#3a2f4a", pelo="#1b1b22", piel="#a86a44", zap="#1c1628", corte="mono"), h1=dict(ropa="#ffb03f", ropa2="#ffffff", pant="#33406e", pelo="#d2a14c", piel="#f4cfa8", zap="#ffffff", corte="lado", gafas2=1), h2=dict(ropa="#4dba7a", ropa2="#ffffff", pant="#33406e", pelo="#d2a14c", piel="#f4cfa8", zap="#ffffff", corte="revuelto"), emp=dict(ropa="#3fa7ff", ropa2="#ffffff", pant="#2b3350", pelo="#7a3b1e", piel="#f2c79b", zap="#ffffff", corte="coleta"))
def pirata(q, col="#1c1628"):   # pañuelo o sombrero y parche
    n = mat(col, .5); caja((2.1, 1.0, .24), (0, .05, 1.42), n, q.cab, .1, (-8, 0, 0)); caja((1.3, .9, .7), (0, .1, 1.72), n, q.cab, .2); caja((1.9, .16, .6), (0, -.46, 1.66), n, q.cab, .08, (-12, 0, 0)); pixel(q.cab, [".aaa.", "a.a.a", "aaaaa", ".a.a."], {"a": "#f4efdf"}, .1, .06, .5, (0, -.58, 1.46)); caja((.42, .06, .4), (.29, -.73, .8), mat("#14121c", .5), q.cab, .1); cil(.028, 1.36, (0, -.66, 1.06), mat("#14121c", .5), q.cab, (0, 74, 0), bev=0); return q
def panuelo(q, col): m = mat(col, .6); caja((1.5, 1.34, .5), (0, .04, 1.2), m, q.cab, .2); [bola(.09, (x, -.62, 1.22), mat("#ffffff", .5), q.cab) for x in (-.5, 0, .5)]; caja((.42, .06, .4), (.29, -.73, .8), mat("#14121c", .5), q.cab, .1); return q
def cajaj(p, pos=(0, 0, -60), s=1.0, cara=False):   # caja del juego inventado; con cara cuando se venga
    v = vac(pos, p); v.scale = (s,) * 3; caja((1.5, .5, 2.0), (0, 0, 1.0), mat("#4a3aa8", .4), v, .08); plano(1.38, 1.86, (0, -.256, 1.0), matimg("x_juego", .4, .3), v); o = None
    if cara: o = ojos(v, 1.25, "#1a1030", -30); o.v.location = (0, -.34, 1.42); bo = vac((0, -.27, .72), v); caja((.9, .1, .44), (0, 0, 0), mat("#1a1030", .5), bo, .1); [caja((.14, .08, .18), (-.32 + .16 * k, -.04, .13 if k % 2 else -.12), mat("#ffffff", .3), bo, .02, (0, 45, 0)) for k in range(5)]; v["b"] = 1; return v, o, bo
    return v
def loro(p, pos, s=1.0):
    v = vac(pos, p); v.scale = (s,) * 3; caja((.5, .5, .8), (0, 0, .4), mat("#3fb65a", .5), v, .2); caja((.54, .54, .5), (0, -.04, .95), mat("#e23b45", .5), v, .2); cil(.13, .3, (0, -.36, .9), mat("#ffc21f", .4), v, (100, 0, 0), r2=.02); [bola(.09, (x * .16, -.28, 1.04), mat("#ffffff", .2), v) for x in (-1, 1)]; [bola(.045, (x * .16, -.36, 1.04), mat("#14121c", .2), v) for x in (-1, 1)]; al = [vac((x * .26, 0, .62), v) for x in (-1, 1)]; [caja((.12, .4, .6), (0, 0, -.22), mat("#2f6bff", .5), q, .05) for q in al]; caja((.24, .1, .7), (0, .28, -.05), mat("#2f6bff", .5), v, .04, (24, 0, 0))
    def f(t, vuela=0): [setattr(q, "rotation_euler", (0, R(x * (8 + (70 * abs(math.sin(t * 16)) if vuela else 6 * abs(math.sin(t * 3))))), 0)) for q, x in zip(al, (-1, 1))]
    f.v = v; return f

# ================= A. El barco pirata =================
A_ = vac((0, 0, 0)); fon(A_, "x_mar", em=1.0, y=70, w=260, h=170, z=46); aA = agua(A_, 90, 90, mat("#2f8fd0", .06, 0, .18), 60, 60, (0, 24)); nubes(A_, ((-12, 60, 26, 3), (11, 62, 34, 3.4))); bc = vac((0, 0, 0), A_); md = matimg("x_madera", .7, 0, False, (1, 1)); caja((8.6, 9, .3), (0, 2.4, 0), md, bc, .05); [caja((.4, 9, 1.0), (x, 2.4, .5), mat("#7a4a2a", .7), bc, .1) for x in (-4.3, 4.3)]; caja((8.9, .4, 1.0), (0, 6.9, .5), mat("#7a4a2a", .7), bc, .1); caja((8.8, 9.2, 3), (0, 2.4, -1.7), mat("#6a3a22", .7), bc, .4); cil(.3, 15, (0, 5.0, 7.5), mat("#8a5a34", .7), bc); cil(.14, 7.6, (0, 4.9, 10.2), mat("#8a5a34", .7), bc, (0, 90, 0)); ve = [caja((7.0 - .1 * abs(k - 3), .12, .82), (0, 4.7 - .5 * math.sin(k / 6 * math.pi), 5.0 + .8 * k), tela("#f4ecd8" if k % 2 else "#c4303a", .9, 8), bc, .03) for k in range(7)]; ban = plano(2.7, 1.86, (0, 4.5, 12.4), matimg("x_tib", .7, .15), bc)
pA = [pirata(Pj("pir", bc, (-1.9, .4, .15), 40, .98)), panuelo(Pj("pir2", bc, (1.95, .5, .15), -40, .94), "#ffd23f"), panuelo(Pj("pir3", bc, (0, 3.0, .15), 0, .96), "#e23b45")]; cof = vac((0, -.2, .15), bc); caja((2.4, 1.6, 1.1), (0, 0, .55), mat("#8a5530", .6), cof, .08); [caja((.2, 1.66, 1.14), (x, 0, .55), mat("#d8b04a", .3, .8), cof, .04) for x in (-.9, .9)]; tap = vac((0, .8, 1.1), cof); caja((2.4, 1.6, .5), (0, -.8, .2), mat("#8a5530", .6), tap, .2); [caja((.2, 1.66, .56), (x, -.8, .2), mat("#d8b04a", .3, .8), tap, .1) for x in (-.9, .9)]; jA, oA, boA = cajaj(bc, cara=True); jA0 = cajaj(bc); lA = loro(bc, (-3.4, 1.8, 1.0), 1.0); est = [caja((.1, .1, .6), (0, 0, -60), mat("#fff3b0", .3, 0, 7), bc, .02) for _ in range(12)]
for i, q in enumerate(pA): q.poses = [(-9, "manos_arriba" if i != 1 else "explica", 0), (VEN + .15, "manos_arriba", .1), (VEN + .5, "triunfo", .15)]; q.emos = [(-9, "feliz", 0), (VEN + .1, "susto", .08)]; q.mira = [(-9, (0, -.6), 0)]; q.salta = [(VEN + .12 + .06 * i, .7, .4)]; q.sitio = [(-9, tuple(q.base), 0), (VEN + .15, (q.base.x * 1.5, q.base.y + (.8 if i < 2 else 1.4), .15), .35)]
def actA(t):
    [q.pon(t) for q in pA]; aA(t, -1.6, .3, 2.2); s = t - VEN; bc.location = (0, 0, .16 * math.sin(t * 1.7)); bc.rotation_euler = (R(2.4 * math.sin(t * 1.4)), R(3.4 * math.sin(t * 1.1) + (6 * math.sin(s * 18) * math.exp(-s * 4) if s > 0 else 0)), 0); tap.rotation_euler = (R(-104 * back((t - .1) / .4)), 0, 0); k = back((t - .35) / .4)
    jA0.location = (0, -.2, .5 + 1.7 * k + .08 * math.sin(t * 3)) if s < 0 and t > .3 else (0, 0, -60); jA0.rotation_euler = (0, 0, R(360 * (1 - out((t - .35) / .8)) + 10 * math.sin(t * 2)))
    if s >= 0: g_ = 1 + .55 * back(s / .3); jA.location = (0, -.4, 1.7 + .1 * math.sin(t * 5)); jA.scale = (g_,) * 3; jA.rotation_euler = (R(8 * math.sin(s * 9) * math.exp(-s * 2)), 0, R(10 * math.sin(t * 5))); boA.scale = (1, 1, .5 + .9 * abs(math.sin(t * 13))); oA(t, .6 * math.sin(t * 4), 0)
    else: jA.location = (0, 0, -60)
    for i, o in enumerate(est): q = i * .524; o.location = (math.cos(q) * (1.4 + 2.6 * out(s / .4)), -.3, 3.0 + math.sin(q) * (1.4 + 2.6 * out(s / .4))) if 0 < s < .4 else (0, 0, -60); o.rotation_euler = (0, -q + math.pi / 2, 0)
    lA(t, s > 0); lA.v.location = (-3.4 - 1.4 * max(0, s), 1.8, 1.0 + 2.6 * max(0, s)); [setattr(o, "location", (o.location.x, 4.7 - (.5 + .12 * math.sin(t * 2.4)) * math.sin(k_ / 6 * math.pi), o.location.z)) for k_, o in enumerate(ve)]
DECORADOS["A"] = (A_, actA, ("#d8ecff", .46)); luz("AREA", (-7, -8, 11), 1350, "#fff0d2", 6, A_, (0, 1, 2)); luz("AREA", (8, -6, 7), 540, "#a8d8ff", 5, A_, (0, 1, 2)); luz("AREA", (0, 14, 14), 900, "#fff4e0", 6, A_, (0, 1, 3))

# ================= B. Los hermanos y su maqueta =================
B_ = vac((200, 0, 0)); cuarto(B_, 13, 10, 17, matimg("suelo_claro", .4, 0, False, (2, 2)), matimg("x_pared", .8, 0, False, (2, 2)), zoc="#ffb03f"); tres(B_, e=(480, 360, 300), c=("#ffe0b0", "#b8f0d8", "#ffd0a0")); ventana(B_, -3.4, 4.8, 6.2, 2.8, 3.4, "dia", 1.0); cuadro(B_, (3.4, 4.86, 6.4), "c_robot", 1.7, 2.3); mesa(B_, (0, .4, 0), 5.6, 2.6, 1.7); bH1 = Pj("h1", B_, (-1.75, -1.5, 0), 36, .92); bH2 = Pj("h2", B_, (1.75, -1.5, 0), -36, .88); mq = vac((0, .4, 1.8), B_); caja((3.9, 2.1, .14), (0, 0, .07), mat("#e6eaf4", .5), mq, .03); par = [vac((0, 1.0, .1), mq), vac((-1.9, 0, .1), mq), vac((1.9, 0, .1), mq)]; caja((3.9, .12, 1.7), (0, 0, .85), mat("#ffb03f", .6), par[0], .03); [caja((.12, 2.1, 1.7), (0, 0, .85), mat("#4dba7a", .6), q, .03) for q in par[1:]]; le = letrero(par[0], "x_tienda", 2.6, .87, "#ffffff"); le.location = (0, -.1, 1.25); mt = []
for k, x in enumerate((-1.2, 0, 1.2)): v = vac((x, .1, .14), mq); v.scale = (.34,) * 3; mesa(v, (0, 0, 0), 2.6, 1.3); monitor(v, (0, .1, 1.76), ["x_sube"], 0, 1.0, False, 1.4); mt.append(v)
mp = [Pj(k, mq, (x, -.42, .14), 180, .28) for k, x in (("emp", -1.2), ("h2", 0), ("fan3", 1.2))]; cb = [cajaj(mq, s=.22) for _ in range(8)]; mb = [cil(.12, .03, (0, 0, -60), mat("#ffcb2e", .18, .85), mq, v=16) for _ in range(10)]
bH1.poses = [(-9, "explica", 0), (MON, "toca", .2), (VND + .3, "triunfo", .2)]; bH2.poses = [(-9, "cruza", 0), (MON + .2, "toca_i", .2), (VND + .4, "manos_arriba", .2)]
for q in (bH1, bH2): q.emos = [(-9, "feliz", 0)]; q.mira = [(-9, (0, -.3), 0)]
for q in mp: q.poses = [(-9, "teclea", 0)]
def actB(t):
    bH1.pon(t); bH2.pon(t); [q.pon(t) for q in mp]
    for i, q in enumerate(par): u = back((t - MON - .1 * i) / .3); q.scale = (1, 1, max(.01, u)); q.location.z = .1 if t > MON + .1 * i else -60
    for i, (v, q) in enumerate(zip(mt, mp)): u = back((t - MON - .4 - .1 * i) / .3); v.scale = (max(.001, .34 * u),) * 3; q.raiz.location.z = .14 if t > MON + .5 + .1 * i else -60
    for i, o in enumerate(cb): u = ((t - VND) * .9 - i / 8); o.location = (-1.9 + 5.4 * (u % 1), -.95, .3 + .9 * math.sin((u % 1) * math.pi)) if u > 0 else (0, 0, -60); o.rotation_euler = (0, 0, t * 5 + i)
    for i, o in enumerate(mb): u = ((t - VND) * 1.1 - i / 10); o.location = (1.9 * math.sin(i * 2.4), .3, .5 + 2.4 * (u % 1)) if u > 0 else (0, 0, -60); o.rotation_euler = (R(90), t * 7 + i, 0)
DECORADOS["B"] = (B_, actB, ("#e8f8e8", .36))

# ================= C. El mercado pirata, de noche =================
C_ = vac((400, 0, 0)); fon(C_, "x_noche", em=1.0, y=50, w=200, h=130, z=40); caja((60, 50, .4), (0, 14, -.2), mat("#5a4a6a", .85), C_, 0); ag2 = agua(C_, 60, 24, mat("#1f3f78", .06, 0, .1), 40, 20, (0, 30)); pu = vac((0, 2.6, 0), C_); caja((6.4, 1.6, 1.9), (0, 0, .95), mat("#7a4a2a", .7), pu, .08); caja((6.8, 1.9, .16), (0, 0, 1.98), mat("#a5744a", .6), pu, .04); [cil(.12, 5.4, (x, .7, 2.7), mat("#6a3a22", .7), pu) for x in (-3.2, 3.2)]; [caja((.98, 2.8, .14), (-3.1 + 1.03 * k, .1, 5.5), tela("#c4303a" if k % 2 else "#f4ecd8", .8, 8), pu, .04, (16, 0, 0)) for k in range(7)]; sm = letrero(pu, "x_merc", 4.4, 1.32, "#ffd23f"); sm.location = (0, -.6, 6.8); lf = [(bola(.24, (x, -1.0, 4.7), mat("#ffc860", .3, 0, 5), pu), luz("POINT", (x, -1.3, 4.5), 200, "#ffb050", .4, pu)) for x in (-2.4, 2.4)]; [cajaj(pu, (x, .1, 2.06), .5) for x in (-2.6, -1.8, 1.8, 2.6)]; vend = panuelo(Pj("pir3", C_, (-.2, 4.0, .5), 0, .92), "#4dba7a")
def cepo(p): v = vac((0, 0, 0), p); m = mat("#b9bcc6", .25, .9); q = []
def trampa(p):   # cepo dentro del paquete. f(u) lo abre/cierra
    v = vac((0, 0, 0), p); m = mat("#b9bcc6", .25, .9); cil(1.0, .1, (0, 0, .05), m, v, v=28); qs = []
    for s in (-1, 1):
        a = vac((0, 0, .1), v); [caja((.16, .14, .5), (math.sin(R(b)) * .95, s * math.cos(R(b)) * .95 * .9, .2), m, a, .02) for b in range(-75, 76, 25)]; [caja((.44, .14, .14), (math.sin(R(b)) * .95, s * math.cos(R(b)) * .95 * .9, 0), m, a, .04, (0, 0, -s * b)) for b in range(-75, 76, 25)]; qs.append((a, s))
    def f(u): [setattr(a, "rotation_euler", (R(s * 82 * u), 0, 0)) for a, s in qs]
    f.v = v; return f
c1 = Pj("h1", C_, (-1.35, -.9, 0), 150, .95); c2 = Pj("h2", C_, (1.45, -.9, 0), -150, .92); [(caja((1.5, 1.3, .5), (0, .06, .82), mat("#14121c", .5), q.cab, .12), [bola(.24, (x * .29, -.6, .82), mat("#ffffff", .15), q.cab, (.9, .3, 1.0)) for x in ()]) for q in ()]; an = [caja((1.42, .1, .46), (0, -.62, .8), mat("#14121c", .5), q.cab, .16) for q in ()]; gor = [caja((1.5, 1.34, .6), (0, .04, 1.24), tela("#1c1a2a", .9, 14), q.cab, .22) for q in (c1, c2)]; paq = vac((0, .4, 2.1), C_); cajaj(paq, (0, 0, 0), .9); tr_ = vac((0, 0, -60), C_); caja((2.7, 2.7, 1.0), (0, 0, .5), mat("#4a3aa8", .4), tr_, .1); tt = trampa(tr_); tt.v.location = (0, 0, 1.05); tt.v.scale = (1.15,) * 3
c1.poses = [(-9, "susurra", 0), (SUB, "toca", .2), (TRA - .2, "susurra", .2)]; c2.poses = [(-9, "susurra", 0), (SUB + .1, "toca_i", .2), (TRA - .2, "explica", .2)]
for q, g in ((c1, -28), (c2, 28)): q.emos = [(-9, "pillo", 0)]; q.giros = [(-9, g + (0), 0), (SUB, 150 if q is c1 else -150, .25), (TRA - .25, -10 if q is c2 else 10, .3)]; q.mira = [(-9, (.7 if q is c1 else -.7, 0), 0), (TRA - .2, (0, 0), .2)]
vend.poses = [(-9, "sentado", 0)]; vend.emos = [(-9, "dormido", 0)]; vend.parpadea = False
def actC(t):
    [q.pon(t) for q in (c1, c2, vend)]; ag2(t, -.6, .14, 1.6); u = su((t - SUB - .15) / .4); paq.location = (0, -.9 + 3.3 * u, 2.2 + .9 * math.sin(u * math.pi) - .15 * u) if t < TRA - .1 else (0, 2.4, 2.06); s = t - TRA; tr_.location = (0, -2.4, .8 + .06 * math.sin(t * 4)) if s > -.05 else (0, 0, -60); tr_.scale = (max(.01, .62 * back((s + .05) / .25)),) * 3; tr_.rotation_euler = (R(24), 0, R(10 * math.sin(t * 2))); tt(back((s - .5) / .12) if s > .5 else 0)
DECORADOS["C"] = (C_, actC, ("#7f80d8", .3)); luz("AREA", (-5, -8, 7), 460, "#ffcfa0", 4, C_, (0, 0, 2)); luz("AREA", (6, -6, 6), 340, "#8f9cff", 5, C_, (0, 0, 2))

# ================= D. El pirata en casa =================
D_ = hab(600, "#6a3f5a", "suelo_osc", 12, 9, 17, "#ffd23f", luces=dict(e=(420, 320, 280), c=("#ffd9a0", "#a8b8ff", "#ff9ad0"))); caja((4.2, .1, 2.9), (0, 4.42, 6.4), mat("#3a2a1a", .6), D_, .06); plano(4.0, 2.75, (0, 4.35, 6.4), matimg("x_tib", .7, .1), D_); mesa(D_, (0, -.2, 0), 4.0, 1.4); dp = vac((-.0, -.5, 1.86), D_); dp.scale = (.8,) * 3; caja((1.7, 1.1, .08), (0, 0, .04), mat("#c9ccd6", .3, .6), dp, .04); dt_ = vac((0, -.52, .08), dp, (34, 0, 0)); caja((1.7, .07, 1.15), (0, 0, .56), mat("#c9ccd6", .3, .6), dt_, .04); pixel(dt_, [".aaa.", "a.a.a", "aaaaa", ".a.a."], {"a": "#e23b45"}, .1, .04, .6, (0, -.06, .36)); silla(D_, (0, 1.2, 0), 0, "#ffd23f"); dH = panuelo(Pj("pir", D_, (0, 1.15, .1), 0, 1.0), "#1c1628"); dH.voz = "H"; ld = loro(D_, (2.1, 0, 1.86), 1.0); sg = letrero(D_, "x_gratis", 2.9, 1.52, "#ffffff"); cD = confeti(D_, n=70)
dH.poses = [(-9, "sent_mano", 0), (TOM, "sent_arriba", .15)]; dH.emos = [(-9, "feliz", 0)]; dH.salta = [(TOM + .05, .4, .4)]
def actD(t): dH.pon(t); ld(t, t > TOM); ld.v.location.z = 1.86 + (.5 * abs(math.sin((t - TOM) * 6)) if t > TOM else 0); pop(sg, t, Z[3] + .06, 1e9, (0, 1.6, 5.7), .95, -5, True); cD(t, TOM)
DECORADOS["D"] = (D_, actD, ("#ffb8d0", .32))

# ================= E. Dentro del juego: tu estudio, arriba y abajo =================
E_ = vac((800, 0, 0)); cuarto(E_, 13, 10, 17, mat("#e8e0f8", .5), mat("#8f7cf0", .8), zoc="#ffffff"); tres(E_, e=(540, 400, 300), c=("#fff0e0", "#d0c8ff", "#ffd0f0")); pg = vac((0, 4.6, 6.2), E_); caja((5.6, .3, 4.3), (0, .2, 0), mat("#16181f", .3), pg, .1); gp = {n: plano(5.3, 3.95, (0, 0, 0), matimg(n, .3, 1.2), pg) for n in ("x_sube", "x_baja")}; et = []
for k, x in enumerate((-3.1, 0, 3.1)): v = vac((x, 2.4, 0), E_); mesa(v, (0, 0, 0), 2.3, 1.2); monitor(v, (0, .15, 1.76), ["x_juego"], 0, .95, False, 1.2); et.append(v)
eq = [Pj(k, E_, (x, 1.2, 0), 180, .82) for k, x in (("h2", -3.1), ("fan2", 0), ("fan1", 3.1))]; eH = Pj("pir", E_, (-.9, -.8, 0), 0, 1.0); panuelo(eH, "#1c1628"); eL = Pj("emp", E_, (1.25, -.7, 0), -14, .95); eL.voz = "L"; bE = lluvia(E_, lambda k: moneda(E_), 40, (-5, 5), (-1, 4), (0, 11), 4.5, 4); sa = letrero(E_, "x_aviso", 3.7, 2.08, "#1c1628"); sir = vac((0, 3.6, 9.2), E_); cil(.4, .5, (0, 0, 0), mat("#ff3a3a", .3, 0, 6), sir); lsi = luz("POINT", (0, 1.6, 8.6), 0, "#ff3a3a", .6, E_)
eH.poses = [(-9, "triunfo", 0), (LLE + .1, "pie", .2), (NAD, "manos_arriba", .2)]; eH.emos = [(-9, "feliz", 0), (LLE + .15, "susto", .1)]; eH.mira = [(-9, (0, 0), 0), (Z[5], (.8, 0), .15), (NAD + .2, (0, 0), .15)]; eH.salta = [(Z[4] + .2 + .55 * k, .4, .4) for k in range(3)]
eL.poses = [(-9, "triunfo", 0), (LLE, "manos_arriba", .15), (Z[5], "explica", .2), (NAD, "ofrece", .2)]; eL.emos = [(-9, "feliz", 0), (LLE, "nervio", .1)]; eL.mira = [(-9, (0, 0), 0), (Z[5], (-.7, 0), .15), (NAD, (0, 0), .2)]
for q in eq: q.poses = [(-9, "teclea", 0), (LLE + .1, "manos_arriba", .2)]
def actE(t): [q.pon(t) for q in eq + [eH, eL]]; bE(t, t < LLE); elige(gp, "x_sube" if t < LLE + .3 else "x_baja"); pop(sa, t, LLE, Z[5], (0, -.2, 6.1), .92, -4, True); lsi.data.energy = 500 * max(0, math.sin(t * 9)) if t > LLE else 0; sir.location.z = 9.2 if t > LLE else -60
DECORADOS["E"] = (E_, actE, ("#e8dcff", .36))

# ================= R. La ruina: el suelo se hunde =================
R_ = vac((1000, 0, 0)); fon(R_, None, "#3a1c3a", .4, y=30, w=200); los = []
for a in range(-4, 5):
    for b in range(-1, 5): los.append((caja((1.3, 1.3, .3), (0, 0, 0), mat("#d8cff0" if (a + b) % 2 else "#a89ae0", .5), R_, .05), a * 1.34, b * 1.34, rn.random()))
hu = plano(50, 50, (0, 6, -9), mat("#1c0c24", .9), R_, (0, 0, 0)); rmu = [(mesa(R_, (0, 0, 0), 2.2, 1.1), -2.4, 2.2, .1), (silla(R_, (0, 0, 0), 20, "#3fa7ff"), 2.4, 1.8, .35), (cajaj(R_, s=.8), -2.9, 4.0, .2), (cajaj(R_, s=.8), 2.9, 4.2, .5)]; pr = vac((0, 5.4, 5.4), R_); caja((5.0, .3, 3.9), (0, .2, 0), mat("#16181f", .3), pr, .1); plano(4.7, 3.5, (0, 0, 0), matimg("x_baja", .3, 1.2), pr); rH = panuelo(Pj("pir", R_, (0, .2, .15), 0, 1.0), "#1c1628"); rm = [(cil(.26, .07, (0, 0, -60), mat("#ffcb2e", .18, .85), R_, v=20), rn.uniform(-2, 2), rn.uniform(-1, 1), rn.random()) for _ in range(46)]; per = vac((0, -2.4, 0), R_); [caja((7.4, .2, .56), (0, 0, 9 - .58 * k), mat("#b9bcc6" if k % 2 else "#a4a8b4", .35, .6), per, .06) for k in range(16)]; scr = letrero(R_, "x_cerr", 4.4, 1.85, "#ffffff"); tub = vac((0, 1.4, 9.4), R_); cil(1.5, 4, (0, 0, 2.2), mat("#3fb65a", .3), tub, r2=1.0); cil(1.75, .7, (0, 0, .1), mat("#2f8f45", .3), tub)
rH.poses = [(-9, "manos_arriba", 0), (BAJ + .2, "golpe_arriba", .2), (ARU - .3, "apenado", .3)]; rH.emos = [(-9, "susto", 0), (ARU - .3, "pena", .2)]; rH.mira = [(-9, (0, .8), 0), (ARU - .3, (0, -.2), .2)]
def actR(t):
    rH.pon(t); k = t - Z[6]
    for o, x, y, q in los: d_ = .6 + 2.4 * q; s = k - d_; ce = abs(x) < 1.6 and -1.4 < y < 1.6; z = -.15 if (s < 0 or ce) else -.15 - 6 * s * s; o.location = (x, y + .3, max(-30, z)); o.rotation_euler = (0, 0, 0) if (s < 0 or ce) else (s * 2 * (q - .5), s * 3 * (q - .4), 0)
    for o, x, y, q in rmu: s = k - .9 - 1.4 * q; o.location = (x, y, 0 if s < 0 else max(-30, -6 * s * s)); o.rotation_euler = (0, 0, 0) if s < 0 else (s * 2, s, 0)
    for o, x, y, q in rm: u = (k * .9 + q) % 1; r = 1 - u; a = q * 6.28 + u * 9; o.location = (math.cos(a) * (.5 + 2.2 * r * r) * (1 if u < .97 else 0), 1.4 + math.sin(a) * (.4 + 1.2 * r * r), .4 + 9 * u ** 1.4) if t < ARU else (0, 0, -60); o.rotation_euler = (t * 7 + q * 9, t * 5, 0)
    tub.rotation_euler = (0, R(4 * math.sin(t * 13)), 0); s = t - ARU; per.location.z = 11 * (1 - out(s / .28) ** 2) if s > -.02 else 11; pop(scr, t, ARU + .3, 1e9, (0, -2.7, 4.0), .92, -6, True)
DECORADOS["R"] = (R_, actR, ("#d8a8e8", .34)); luz("AREA", (-5, -8, 8), 760, "#ffd0c0", 5, R_, (0, 0, 2)); luz("AREA", (6, -6, 6), 420, "#a890ff", 5, R_, (0, 0, 2)); luz("AREA", (0, 8, 9), 600, "#ff6a6a", 5, R_, (0, 0, 2))

# ================= F. El foro de las quejas =================
F_ = vac((1200, 0, 0)); fon(F_, "x_mar", em=1.0, y=60, w=220, h=140, z=42); caja((70, 50, .4), (0, 14, -.2), mat("#d8cbb0", .85), F_, 0); [cil(.6, 9, (x, 9, 4.5), mat("#f4ecd8", .6), F_, v=18) for x in (-6, -3, 0, 3, 6)]; caja((15, 2.4, 1.0), (0, 9, 9.4), mat("#f4ecd8", .6), F_, .1); caja((17, 1, .7), (0, 9, 10.3), mat("#e0d4b8", .6), F_, .2); sF = letrero(F_, "x_foro", 5.0, 1.5, "#ffffff"); sF.location = (0, 7.4, 8.0); tar = vac((0, -.6, 0), F_); caja((2.4, 1.6, .7), (0, 0, .35), mat("#8a5a34", .6), tar, .08); fH = panuelo(Pj("pir", F_, (0, -.6, .7), 0, .95), "#1c1628"); fH.voz = "H"; meg = vac((0, -.3, .05), fH.mano["d"], (-60, 0, 0)); cil(.14, .9, (0, 0, .5), mat("#ff7a3c", .3), meg, r2=.5); fp = []
for i, (k, x, y, g) in enumerate((("pir2", -2.6, .8, 30), ("pir3", 2.6, .8, -30), ("pir", -3.4, 2.8, 24), ("pir2", 3.4, 2.8, -24), ("pir3", -1.6, 3.2, 10), ("pir", 1.6, 3.2, -10))): q = Pj(k, F_, (x, y, 0), g, .86); (pirata if i % 2 else (lambda z: panuelo(z, "#ffd23f")))(q); q.poses = [(-9, "golpe_arriba", 0)] + [(Z[7] + .3 * j + .1 * i, ("golpe_arriba", "enfado")[j % 2], .16) for j in range(16)]; q.emos = [(-9, "enfado", 0)]; fp.append(q)
boc = [(vac((0, 0, -60), F_), k) for k in range(9)]; [(caja((1.5, .16, .8), (0, 0, 0), mat(("#ffffff", "#ffe27a", "#ffb0b0")[k % 3], .5), v, .16), [caja((1.0 - .3 * j, .04, .12), (-.1 - .1 * j, -.1, .16 - .28 * j), mat("#4a4f66", .5), v, .02) for j in range(2)], caja((.3, .14, .3), (-.4, 0, -.42), mat(("#ffffff", "#ffe27a", "#ffb0b0")[k % 3], .5), v, .04, (0, 45, 0))) for v, k in boc]
fH.poses = [(-9, "golpe_arriba", 0), (Z[8], "susurra", 0), (PIR, "golpe_arriba", .15), (PIR + .4, "enfado", .15)]; fH.emos = [(-9, "enfado", 0)]; fH.tiembla = [(Z[8], Z[9], .8)]
def actF(t):
    fH.pon(t); [q.pon(t) for q in fp]; meg.location.z = .05 if t >= Z[8] and t < PIR else -60
    for v, k in boc: u = (t * .45 + k / 9) % 1; v.location = (3.4 * math.sin(k * 2.4), 1.0 + 1.6 * math.cos(k * 1.7), 3.6 + 3.8 * u); v.scale = (max(.01, math.sin(u * math.pi)) * .9,) * 3
DECORADOS["F"] = (F_, actF, ("#fff0d8", .44)); luz("AREA", (-7, -8, 10), 1250, "#fff0d2", 6, F_, (0, 1, 2)); luz("AREA", (8, -6, 7), 520, "#bcd8ff", 5, F_, (0, 1, 2)); luz("AREA", (0, 5, 13), 800, "#fff4e0", 6, F_, (0, 1, 2))

# ================= G. La balanza: 214 contra 3.000 =================
G_ = vac((1400, 0, 0)); fon(G_, None, "#2f3f9a", .5, y=30, w=200); caja((60, 40, .4), (0, 10, -.2), mat("#3a4ab0", .5), G_, 0); cil(.34, 5.0, (0, 2, 2.5), mat("#d8b04a", .3, .8), G_); cil(1.4, .4, (0, 2, .2), mat("#d8b04a", .3, .8), G_); vig = vac((0, 2, 5.0), G_); caja((6.4, .3, .3), (0, 0, 0), mat("#d8b04a", .3, .8), vig, .08); bola(.4, (0, 0, .1), mat("#d8b04a", .2, .9), vig); pla = []
for s in (-1, 1): v = vac((0, 0, 0), G_); cil(1.5, .2, (0, 0, 0), mat("#d8b04a", .3, .8), v, v=36); [cil(.03, 2.4, (math.cos(a) * .7, math.sin(a) * .7, 1.2), mat("#e6eaf4", .3, .8), v, (math.degrees(-math.sin(a) * .62), math.degrees(math.cos(a) * -.62), 0), bev=0) for a in (.5, 2.6, 4.7)]; pla.append(v)
gb = [Pj(k, pla[0], (x, y, .1), 0, .5) for k, x, y in (("h1", -.4, -.3), ("emp", .5, -.2))]; gp_ = [];
for i in range(13): a = i * 2.4; r = .28 * math.sqrt(i); q = Pj(("pir", "pir2", "pir3")[i % 3], pla[1], (math.cos(a) * r, math.sin(a) * r * .9, .1 + .55 * (i // 7)), 0, .42); panuelo(q, ("#1c1628", "#ffd23f", "#e23b45")[i % 3]); gp_.append(q)
g1 = letrero(G_, "x_214", 1.9, .92, "#ffffff"); g2 = letrero(G_, "x_3000", 2.5, .94, "#ffffff"); fiesta(gb, Z[9], Z[10], .7, .3); fiesta(gp_, LOP + .5, Z[10] + 1, .5, .35)
def actG(t):
    [q.pon(t) for q in gb + gp_]; a = 13 * su((t - Z[9] - .1) / .3) - 32 * back((t - LOP - .3) / .5, 1.2); vig.rotation_euler = (0, R(-a), 0)
    for v, s in zip(pla, (-1, 1)): v.location = (s * 3.05 * math.cos(R(a)) * .62, 1.2, 5.0 + s * 3.05 * math.sin(R(a)) * .9 - 2.9); v.rotation_euler = (0, R(3 * math.sin(t * 3)), 0)
    for i, q in enumerate(gp_): u = (t - LOP - .03 * i) / .32; q.raiz.location.z = -60 if u < 0 else q.raiz.location.z + 8 * (1 - su(u))
    pop(g1, t, Z[9] + .15, 1e9, (-1.35, .6, 6.7), .9, -5, True); pop(g2, t, LOP + .35, 1e9, (1.25, .6, 5.9), .9, 5, True)
DECORADOS["G"] = (G_, actG, ("#b0b8ff", .36)); luz("AREA", (-6, -8, 9), 900, "#ffe6c8", 5, G_, (0, 1, 2)); luz("AREA", (7, -6, 6), 480, "#9fb0ff", 5, G_, (0, 1, 2)); luz("AREA", (0, 9, 10), 700, "#c89aff", 6, G_, (0, 1, 2))

# ================= H. Cierre: la caja te mira =================
H_ = vac((1600, 0, 0)); cuarto(H_, 13, 10, 17, matimg("x_madera", .5, 0, False, (2, 2)), mat("#2f7f78", .8), zoc="#ffd23f"); tres(H_, e=(520, 380, 300), c=("#ffe6c0", "#a8d8ff", "#ffd0a0")); [caja((11, .7, .16), (0, 4.5, z), mat("#8a5a34", .6), H_, .04) for z in (4.6, 7.2)]; [cajaj(H_, (-4.6 + 1.32 * k, 4.4, z), .62) for k in range(8) for z in (4.7, 7.3)]; jH = juego(H_, 3.0); cH = confeti(H_, n=110); hh = panuelo(Pj("pir", H_, (-1.95, -.2, 0), 12, .92), "#1c1628"); h2_ = Pj("h1", H_, (1.95, -.2, 0), -12, .92); oj = ojos(jH.v, 1.5, "#14121c", -26); oj.v.location = (0, -.2, 3.12); bil = billete(hh.mano["d"]); bil.location = (0, -.34, .1); bil.rotation_euler = (R(80), 0, 0); bil.scale = (1.5,) * 3
hh.poses = [(-9, "manos_arriba", 0), (Z[10] + .5, "ofrece", .2), (ENT, "manos_arriba", .15), (ENT + .8, "ofrece", .25)]; hh.emos = [(-9, "nervio", 0), (Z[10] + .5, "feliz", .1), (ENT, "susto", .08)]; hh.mira = [(-9, (.7, 0), 0)]; hh.salta = [(ENT + .05, .6, .42)]; h2_.poses = [(-9, "cruza", 0), (Z[10] + .5, "triunfo", .2), (ENT + .2, "cruza", .2)]; h2_.emos = [(-9, "pillo", 0)]; h2_.mira = [(-9, (0, 0), 0)]
def actH(t): hh.pon(t); h2_.pon(t); jH(t, Z[10] + .12, 1e9, (0, .4, .3), 1.0); cH(t, Z[10] + .3); s = t - ENT; oj.v.location.y = -.2 if s > 0 else 9; oj.v.scale = (1.5 * max(.01, back(s / .2)),) * 3; oj(t, -.9 + .9 * su((s - .9) / .3) if s > 0 else 0, 0)
DECORADOS["H"] = (H_, actH, ("#e8fff0", .36))

PLANOS = [
 (0, VEN + .05, "A", cam((2.0, -7.6, 4.6), (1.0, -6.4, 4.2), (0, 1.0, 3.1), (0, .4, 3.0), 28, 31, 4)),
 (VEN + .05, Z[1], "A", cam((-.8, -5.8, 3.4), (.2, -7.6, 3.8), (0, .4, 3.3), (0, .8, 3.4), 30, 29, 4)),
 (Z[1], MON, "B", cam((-1.0, -9.0, 4.4), (-.4, -8.2, 4.4), (0, 0, 3.4), (0, 0, 3.4), 30, 32, 4)),
 (MON, Z[2], "B", cam((1.0, -4.8, 4.8), (.4, -4.2, 4.5), (0, .4, 2.8), (0, .4, 2.7), 30, 33, 3)),
 (Z[2], SUB - .15, "C", cam((1.4, -7.8, 3.6), (.8, -7.2, 3.6), (0, 1.0, 3.5), (0, 1.0, 3.6), 29, 30, 4)),
 (SUB - .15, TRA - .1, "C", cam((-1.2, -5.4, 3.5), (-.6, -4.8, 3.7), (0, 1.4, 3.5), (0, 1.4, 3.7), 29, 31, 4)),
 (TRA - .1, Z[3], "C", cam((.3, -6.6, 4.2), (.0, -5.8, 4.0), (0, -1.2, 2.5), (0, -1.2, 2.4), 31, 33, 3)),
 (Z[3], Z[4], "D", cam((-.8, -5.6, 4.0), (-.2, -4.8, 3.9), (0, .8, 3.6), (0, .8, 3.7), 31, 32, 3)),
 (Z[4], LLE, "E", cam((-1.4, -8.2, 3.6), (-.4, -7.4, 3.6), (0, 1, 3.8), (0, 1, 3.8), 28, 30, 4)),
 (LLE, Z[5], "E", cam((.3, -8.6, 3.8), (0, -7.8, 3.8), (0, 1, 4.1), (0, 1, 4.1), 29, 30, 4)),
 (Z[5], NAD - .1, "E", cam((.5, -6.6, 3.5), (.9, -6.0, 3.4), (.75, -.6, 3.2), (.95, -.6, 3.15), 32, 34, 2.4)),
 (NAD - .1, Z[6], "E", cam((-1.6, -6.0, 3.4), (-1.2, -5.0, 3.4), (-.7, -.6, 3.3), (-.8, -.6, 3.3), 31, 34, 2.4)),
 (Z[6], ARU - .1, "R", cam((1.4, -7.8, 4.6), (.5, -8.6, 4.4), (0, 1.2, 3.6), (0, 1.2, 3.7), 28, 28, 5)),
 (ARU - .1, Z[7], "R", cam((-.4, -9.6, 3.6), (0, -9.0, 3.6), (0, 0, 3.6), (0, 0, 3.7), 29, 30, 5)),
 (Z[7], Z[8], "F", cam((-2.2, -8.6, 3.8), (-1.0, -8.0, 3.6), (0, 2, 4.4), (0, 2, 4.2), 27, 28, 5)),
 (Z[8], PIR - .6, "F", cam((.7, -5.8, 3.4), (.3, -5.2, 3.4), (0, -.6, 3.7), (0, -.6, 3.7), 31, 33, 2.6)),
 (PIR - .6, Z[9], "F", cam((-1.6, -7.6, 2.6), (-.8, -7.2, 2.7), (0, .6, 3.8), (0, .6, 3.9), 29, 30, 4)),
 (Z[9], LOP - .25, "G", cam((-1.8, -7.6, 3.6), (-1.2, -7.0, 3.6), (-.6, 1.4, 3.9), (-.5, 1.4, 3.9), 29, 30, 4)),
 (LOP - .25, Z[10], "G", cam((.9, -9.0, 4.2), (.4, -8.2, 4.2), (.1, 1.4, 4.1), (.2, 1.4, 4.1), 29, 30, 4)),
 (Z[10], FIN + 9, "H", cam((.4, -7.2, 3.1), (0, -6.8, 3.0), (0, 0, 2.95), (0, 0, 2.9), 31, 32, 3.4)),
]
