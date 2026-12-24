# La consola que ya tenía su partida. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
TIPO["nico"] = dict(ropa="#ffb52e", ropa2="#d98f14", pant="#2f3f7a", pelo="#3a2416", piel="#f2c79b", zap="#ffffff", corte="revuelto", capucha=1)
TIPO["vende"] = dict(ropa="#7a5a8f", ropa2="#5f4470", pant="#33343f", pelo="#d9dbe2", piel="#e8b48a", zap="#4a3420", corte="mono", gafas2=1, pest=1)
Z = [CORTE(i) for i in range(len(FR))]; DEN = kw(0, "dentro", -.2); CAS = kw(3, "casa", -.35); CUA = kw(3, "cuarto", -.35); MUN = kw(5, "muñeco", -.35); PUE = kw(6, "puerta", -.35); ABR = kw(6, "abre", -.1); FOTO = os.environ.get("FOTO")
def consola(p, pos, s=1.0, rot=(0, 0, 0)):
    v = vac(pos, p, rot); v.scale = (s,) * 3; caja((1.5, 1.05, .3), (0, 0, .15), mat("#d9d3c4", .45), v, .07); caja((1.5, .5, .1), (0, .16, .33), mat("#7b6bb8", .4), v, .04); caja((.7, .08, .06), (0, .16, .39), mat("#15151b", .5), v, .02); caja((.62, .1, .3), (0, .16, .5), mat("#2b2d3a", .5), v, .03); caja((1.3, .04, .16), (0, -.52, .15), mat("#2b2d3a", .4), v, .02); [caja((.2, .05, .1), (x, -.55, .15), mat("#0c0d12", .4), v, .02) for x in (.2, .48)]; bola(.04, (-.5, -.55, .15), mat("#ff4a4a", .3, 0, 5), v); return v

def tubo(g, pos, imgs, w):   # tele antigua de tubo sobre un mueble alto, con la consola debajo
    h = w * .75; v = vac(pos, g); m = mat("#8a6a4a", .45); caja((w + .9, 1.0, h + .8), (0, .55, 0), m, v, .22); caja((w + .3, .2, h + .3), (0, .02, 0), mat("#1a1b22", .3), v, .12); d = {n: plano(w, h, (0, -.09 - .002 * k, 0), matimg(n, .25, 1.05), v) for k, n in enumerate(imgs)}; [cil(.13, .16, (w / 2 + .3, -.02, z), mat("#d9d3c4", .3), v, (90, 0, 0)) for z in (1.2, .75)]; [cil(.03, 2.0, (x * .5, .6, h / 2 + 1.2), mat("#c9ced9", .2, .9), v, (0, x * 28, 0), bev=0) for x in (-1, 1)]
    b = -h / 2 - .4; caja((w + 1.4, 1.5, .2), (0, .3, b - .1), mat("#6b4428", .5), v, .05); caja((w + 1.1, 1.2, pos[2] + b - .2), (0, .4, b - .2 - (pos[2] + b - .2) / 2), mat("#5a3822", .55), v, .05); d["v"] = v; return d

# ================= M. El mercadillo =================
M_ = vac((0, 0, 0)); fon(M_, "dia", em=1.0, y=34, w=66, h=86, z=26); caja((60, 44, .3), (0, 8, -.15), mat("#c9b79a", .85), M_, 0); pu = vac((0, 2.2, 0), M_); caja((6.6, 1.9, .16), (0, 0, 1.86), tela("#d64a5a", .8, 14), pu, .05); caja((6.6, .08, 1.5), (0, -.93, 1.14), tela("#d64a5a", .8, 14), pu, .03); [cil(.08, 6.6, (x, y, 3.3), mat("#e9e4d6", .5), pu) for x in (-3.2, 3.2) for y in (-.8, 1.0)]
for k in range(10): caja((.68, 2.9, .12), (-3.06 + k * .68, -.1, 6.7), tela("#ffffff" if k % 2 else "#e8504a", .8, 14), pu, .04, (12, 0, 0)); caja((.68, .1, .5), (-3.06 + k * .68, -1.52, 6.2), tela("#ffffff" if k % 2 else "#e8504a", .8, 14), pu, .04)
caja((3.9, .1, 1.05), (0, .95, 5.5), mat("#ffffff", .5), pu, .04); plano(3.7, .95, (0, .88, 5.5), matimg("x_usado", .5, .35), pu)
monitor(pu, (-2.4, .3, 1.94), ["p_codigo"], 12, .7); lampara(pu, (2.7, .4, 1.94), e=0); libros(pu, (1.3, .4, 1.94), 6, .15); disco(pu, (-1.35, -.2, 2.36), (80, 0, 0), .42); disco(pu, (-1.1, .1, 2.36), (80, 0, 10), .42); telefono(pu, (2.0, -.45, 1.94)); planta(pu, (-3.0, -.4, 1.94), .5); [caja((.5, .5, .5), (x, -.3, 2.2), mat(c, .5), pu, .08, (0, 0, g)) for x, c, g in ((-1.9, "#4fc3ff", 12),)]
for j, y in enumerate((9, 12)):
    for k in range(-1, 2): q = vac((k * 7 + 3 * j, y, 0), M_); caja((4, 2, 2), (0, 0, 1), mat(("#4fa8d8", "#58b86c", "#f2b43c")[(k + j) % 3], .7), q, .06); caja((4.6, 2.6, .3), (0, 0, 5.2), mat(("#ffffff", "#ffd23f", "#ff7ab0")[(k + j) % 3], .7), q, .06, (8, 0, 0)); [cil(.07, 5, (x, 0, 2.6), mat("#e9e4d6", .5), q, bev=0) for x in (-2, 2)]
[caja((.34, .04, .4), (-6 + k * .62, 5.0, 8.4 - .7 * math.sin(k / 19 * math.pi)), mat(COLC[k % 7], .6), M_, .02, (0, 45, 0)) for k in range(20)]
mV = Pj("vende", M_, (1.45, 3.9, .75), 0, .95); mV.poses = [(-9, "explica", 0)]; mV.emos = [(-9, "feliz", 0)]; mV.mira = [(-9, (-.5, 0), 0)]; mN = Pj("nico", M_, (-.75, -.7, 0), 0); mN.poses = [(-9, "ofrece", 0)]; mN.emos = [(-9, "feliz", 0)]; mN.mira = [(-9, (.35, -.35), 0), (.9, (0, .05), .25)]; mN.salta = [(.75, .3, .36)]
mc = vac((.55, -1.75, 2.3), M_); consola(mc, (0, 0, 0), 1.12, (24, 0, -14)); et = vac((.1, -.62, .1), mc); cil(.012, .5, (0, 0, -.1), mat("#ffffff", .6), et, bev=0); q_ = vac((0, 0, -.62), et); caja((1.02, .05, .66), (0, .03, 0), mat("#ffffff", .5), q_, .05); plano(.96, .6, (0, -.005, 0), matimg("x_10", .5, .4), q_)
def actM(t): mV.pon(t); mN.pon(t); mc.location.z = 2.12 + .05 * math.sin(t * 2.4) + (.55 * math.sin(cl((t - .75) / .4) * math.pi)); mc.rotation_euler = (0, 0, R(8 * math.sin(t * 1.4))); et.rotation_euler = (0, R(12 * math.sin(t * 3.6)), 0)
DECORADOS["M"] = (M_, actM, ("#ffe9c8", .42)); luz("AREA", (-5, -8, 9), 1150, "#fff0d2", 5, M_, (0, 0, 2.4)); luz("AREA", (6, -7, 6), 560, "#ffd9b0", 5, M_, (0, 0, 2.4)); luz("AREA", (0, 5.4, 9), 500, "#ffe6c0", 4, M_, (0, 1, 2.4))

# ================= R. El cuarto, visto desde la tele (la puerta queda detrás) =================
def deco(g, atras): # misma habitación en los dos sentidos
    caja((5.4, 3.4, .06), (0, atras * 1.6, .03), tela("#5a4a9a", .9, 8), g, .02)
R_ = hab(300, "#33508a", "suelo_osc", 11, 9, 17, "#e9e2cf", luces=dict(e=(330, 150, 240), c=("#ffcf9e", "#8f9cff", "#ffb27a"))); pR = puerta(R_, (1.75, 4.34, 0), 2.3, 5.0, "#a85a3a", 0, "#efe8d8", "#05060d"); deco(R_, -1); sofa(R_, (0, .9, 0), 0, "#d8504a", 4.2); cuadro(R_, (-2.3, 4.4, 5.6), "c_robot", 1.6, 2.2); lz_ = lampara(R_, (-3.9, 2.6, 0), "#ffb866", 170); libros(R_, (-3.4, 4.0, 3.6), 9); caja((2.4, .6, .12), (-2.7, 4.05, 3.54), mat("#e9e2cf", .5), R_, .03)
tv = [luz("AREA", (0, -5.4, 2.8), 170, "#cfe2ff", 3.4, R_, (0, .6, 2.6))]; oR = [bola(.2, (1.75 + x, 4.36, 3.7), mat("#e9ff5a", .2, 0, 4), R_, (1, .3, 1.15)) for x in (-.3, .3)] + [bola(.09, (1.75 + x, 4.30, 3.68), mat("#0b0c10", .3), R_, (.55, .3, 1.3)) for x in (-.3, .3)]; lO = luz("POINT", (1.6, 3.7, 3.4), 0, "#9dff6a", .4, R_)
rN = Pj("nico", R_, (0, .55, .12), 0); rN.voz = "H"; mR = mando(rN.tr, (0, -.98, .52), (-24, 0, 0), "#d9d3c4", .95); bw = vac((0, 0, 0), R_); pal_ = [(bola(rn.choice((.06, .08)), (0, 0, 0), mat("#fff3cf", .7), R_, (1, .8, .9)), rn.uniform(-2.0, 2.0), rn.uniform(-1.3, .5), rn.uniform(2.0, 5.6), rn.uniform(0, 6)) for _ in range(46)]
mo = vac((0, 0, -60), R_); cil(.3, 2.4, (1.7, .2, .25), mat("#3a2a66", .5), mo, (0, 78, 0)); caja((.62, .34, .56), (.5, 0, 0), mat("#3a2a66", .5), mo, .14); [cil(.085, .72, (-.02 - .1 * (k == 1), 0, .24 - .16 * k), mat("#3a2a66", .5), mo, (0, 90 + 6 * (k - 1.5), 0), r2=.035) for k in range(4)]
pa3 = vac((0, 0, -60), R_); [letra("PAUSA", .58, mat("#ffffff", .3, 0, .9), pa3, (.3, 0, 0), .16)]; [caja((.16, .16, .52), (x - 1.05, 0, 0), mat("#7fd8ff", .3, 0, 1.2), pa3, .04) for x in (-.13, .13)]; abR = letrasAB(R_, 2.1)
rN.poses = [(-9, "sent_mando", 0), (Z[5] + .45, "sent_mando", 0), (kw(5, "levanta"), "saluda", .4), (Z[6], "sent_mando", 0), (Z[7] + .02, "sent_arriba", .14), (TA, "sent_mando", 0), (TB, "sent_arriba", 0), (TQ, "sent_mando", 0)]
rN.emos = [(-9, "nervio", 0), (Z[1], "susto", .1), (Z[2], "nervio", .1), (Z[5], "nervio", 0), (Z[6], "susto", 0), (TA, "nervio", 0), (TB, "susto", 0)]; rN.mira = [(-9, (0, 0), 0), (Z[7] + .5, (.9, 0), .3), (Z[7] + 1.0, (0, 0), .2), (TA, (0, 0), 0)]; rN.giros = [(-9, 0, 0), (TA, 0, 0), (TA + .35, 168, .55), (TB, 0, 0)]; rN.tiembla = [(Z[7], TA, 1.4)]
duda(rN); rN.poses = [p if not (p[0] >= TQ and p[1] in ("explica", "ofrece", "manos_arriba")) else (p[0], "sent_mando", p[2]) for p in rN.poses]
def actR(t):
    b = TB <= t < TQ; tt = TB + .02 if b else t; rN.parpadea = not b; rN.pon(tt); a = TA <= t < TB; q = t >= TQ
    pR(0 if t < Z[7] else 16 * su((t - Z[7]) / 1.2) if t < TA else 100 if (a or b) else 34); vis = a or b or q; [setattr(o.location, "z", (3.7 if i < 2 else 3.68) + (0 if vis else -60) + (.03 * math.sin(tt * 3) if a else 0)) for i, o in enumerate(oR)]
    if q: [setattr(o.location, "x", 2.35 + (-.24 if i % 2 == 0 else .24)) for i, o in enumerate(oR)]
    pe = (.12 if (t % 3.4) < .12 else 1) if vis and not b else 1; [setattr(o, "scale", (1, .3, (1.15 if i < 2 else 1.3) * pe)) for i, o in enumerate(oR)]; lO.data.energy = 70 if a or b else 30 if q else 0
    mR.location.z = .52 if not (Z[7] <= t < TA or b or kw(5, "levanta") <= t < Z[6]) else -60
    for o, x, y, z, f in pal_:
        if Z[7] <= t < TA: k = t - Z[7] - .05; o.location = (x * cl(k * 2.4), y, 1.6 + (z - 1.0) * 1.5 * cl(k * 2.2) - 5.2 * max(0, k - .3) ** 2) if k > 0 else (0, 0, -60)
        elif b: o.location = (x, y, z)
        else: o.location = (0, 0, -60)
        o.rotation_euler = (f, f * 2, 0)
    mo.scale = (1.25,) * 3; mo.location = (1.42, .7, 2.72) if b else (0, 0, -60); pa3.location = (.1, -.6, 4.62 + .04 * math.sin(t * 2)) if b else (0, 0, -60)
    e = 1 + .16 * math.sin(tt * 11) * math.sin(tt * 4.7); tv[0].data.energy = 190 * e; abR(t, TQ, TQ + .16, 1e9, (-1.9, 2.0, 5.3), (1.9, 2.0, 5.3), TQ + .8)
DECORADOS["R"] = (R_, actR, ("#6f7fe0", .26))

# ================= K. El mismo cuarto, visto desde atrás =================
K_ = hab(700, "#33508a", "suelo_osc", 11, 10, 17, "#e9e2cf", luces=dict(e=(330, 170, 160), c=("#ffcf9e", "#8f9cff", "#ffb27a"))); deco(K_, .6); kS = sofa(K_, (0, -.2, 0), 180, "#d8504a", 4.2); kT = tubo(K_, (0, 4.0, 5.0), ["x_menu", "x_horas", "x_calle", "x_casa", "x_c0", "x_c1", "x_d0", "x_d1", "x_d2"], 4.9); kL = luz("AREA", (0, 3.4, 4.6), 300, "#8fd0ff", 3.6, K_, (0, -1, 2.4)); lampara(K_, (4.3, -1.2, 0), "#ffb866", 150); cuadro(K_, (-4.2, 4.86, 5.9), "c_nave", 1.5, 2.1); cuadro(K_, (4.2, 4.86, 5.9), "c_robot", 1.5, 2.1)
kN = Pj("nico", K_, (0, .15, .12), 180); kN.poses = [(-9, "sent_mando", 0), (kw(5, "levanta"), "saluda", .4), (Z[6], "sent_mando", 0)]; ki = Pj("nico", K_, (0, .15, -60), 180); mu_ = vac((0, 0, 0), K_); pared_hueco(mu_, -4.6, -1.3, 1.3, 0, 5.2, 12, 17, mat("#33508a", .8)); pK = puerta(mu_, (0, -4.66, 0), 2.6, 5.2, "#a85a3a", 0, "#efe8d8"); lk = luz("POINT", (0, -7.4, 5.5), 160, "#9fb0ff", .5, mu_)
def pant(t):
    if t < Z[1]: return "x_menu"
    if t < Z[3]: return "x_horas"
    if t < CAS: return "x_calle"
    if t < CUA: return "x_casa"
    if t < Z[5]: return "x_c0"
    if t < Z[6]: return "x_c1" if t > kw(5, "levanta") + .3 else "x_c0"
    return "x_d0" if t < ABR else "x_d1" if t < ABR + .45 else "x_d2"
def actK(t):
    if FOTO:   # imágenes que salen en la tele: 1 quieto, 2 mano arriba, 3-5 la puerta de atrás
        n = int(round(t)); kN.poses = [(-9, "saluda" if n == 2 else "sent_mando", 0)]; kN.pon(1.0); pon_tele(kT, "x_calle"); mu_.location.z = 0 if n >= 3 else -80; pK({3: 0, 4: 34, 5: 96}.get(n, 0)); return
    kN.pon(t); sol = Z[1] <= t < Z[4] or Z[6] <= t < Z[7]; kS.location.z = -80 if sol else 0; kN.raiz.location.z += -80 if sol else 0; mu_.location.z = -80; pon_tele(kT, pant(t)); kL.data.energy = 320 * (1 + .12 * math.sin(t * 11) * math.sin(t * 4.7))
DECORADOS["K"] = (K_, actK, ("#6f7fe0", .26))

PLANOS = [
 (0, DEN, "M", cam((.9, -7.4, 3.5), (.4, -6.2, 3.4), (.05, -.4, 3.1), (.1, -.6, 3.0), 31, 33, 3.4)),
 (DEN, Z[1], "K", cam((.5, -7.4, 6.0), (.2, -5.0, 5.7), (0, 3, 4.4), (0, 4, 4.7), 29, 31, 6)),
 (Z[1], Z[1] + .95, "K", cam((.2, -3.6, 5.2), (0, -2.8, 5.1), (0, 4, 4.8), (0, 4, 4.9), 27, 28, 6)),
 (Z[1] + .95, Z[2], "R", cam((-.2, -3.2, 3.6), (0, -2.6, 3.5), (0, .5, 3.25), (0, .5, 3.25), 34, 37, 2)),
 (Z[2], Z[3], "R", cam((-1.3, -4.8, 3.3), (-.8, -4.2, 3.2), (0, .5, 2.9), (0, .5, 3.0), 32, 34, 2.4)),
 (Z[3], CAS, "K", cam((.3, -3.4, 5.2), (.1, -2.5, 5.1), (0, 4, 4.8), (0, 4, 4.9), 27, 28, 6)),
 (CAS, CUA, "K", cam((-.3, -3.2, 5.1), (-.1, -2.3, 5.1), (0, 4, 4.8), (0, 4, 4.9), 27, 28, 6)),
 (CUA, Z[4], "K", cam((.2, -3.0, 5.1), (0, -2.0, 5.1), (0, 4, 4.8), (0, 4, 4.9), 27, 28, 6)),
 (Z[4], Z[5], "K", cam((.6, -7.6, 6.2), (.2, -5.8, 5.9), (0, 3, 4.3), (0, 3.6, 4.5), 28, 30, 7)),
 (Z[5], MUN, "R", cam((.7, -4.8, 3.6), (.3, -4.2, 3.5), (.1, .5, 3.1), (.15, .5, 3.2), 32, 34, 2.4)),
 (MUN, Z[6], "K", cam((-.6, -7.2, 6.1), (-.2, -5.2, 5.8), (0, 3, 4.3), (0, 4, 4.6), 28, 30, 7)),
 (Z[6], Z[7], "K", cam((.3, -3.4, 5.2), (0, -1.4, 5.0), (0, 4, 4.8), (0, 4, 4.9), 27, 29, 6)),
 (Z[7], TA, "R", cam((-.5, -4.4, 3.4), (-.2, -3.5, 3.3), (.35, 1.4, 3.3), (.4, 1.6, 3.3), 31, 33, 3)),
 (TA, TB, "R", cam((.7, -5.2, 4.1), (1.15, -3.4, 3.9), (.75, 2, 3.2), (1.25, 3.4, 3.4), 30, 32, 6)),
 (TB, TQ, "R", cam((-.5, -5.6, 3.5), (.4, -5.2, 3.5), (.25, .8, 3.3), (.25, .8, 3.35), 30, 31, 5)),
 (TQ, FIN + 9, "R", cam((.3, -6.2, 3.7), (0, -5.6, 3.6), (0, .4, 3.4), (0, .4, 3.4), 28, 29, 3.4)),
]
if FOTO: PLANOS = [(0, 99, "K", lambda u, t: ((0, -8.6, 6.4), (0, 1.6, 3.9), 34, 9, 9) if t < 2.5 else ((0, -13.6, 3.3), (0, 0, 2.75), 36, 9, 9))]
