# Prueba del muñeco de palo con física. Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "palo/palo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
SIM = np.load(P + "/sim.npz"); T_AND, T_MIRA, T_PUL, T_PEL, T_LEV, T_GAG, T_FIN = SIM["t"]; GO = float(SIM["golpe"]); LX, LY = SIM["levanta"]; A = 2.6
LEN = [(0, .45, 1.0), (GO + .06 - .45, GO + .06, .42), (GO + .06 - .45 + .85 / .42, GO + .91, 1.0)]   # (vídeo, simulación, velocidad): cámara lenta en el golpe
def sim(t): v, s, k = next(q for q in reversed(LEN) if t >= q[0] or q is LEN[0]); return s + (t - v) * k
def vid(s): v, s0, k = next(q for q in reversed(LEN) if s >= q[1] or q is LEN[0]); return v + (s - s0) / k
G_ = vac((0, 0, 0)); PA = "#f7a92c"; plano(46, 20, (3, 3.08, 10), mat(PA, .85), G_); caja((46, .16, .5), (3, 3.0, .25), mat("#fff1dc", .5), G_, .04); plano(46, 14, (3, -4, 0), matimg("suelo_claro", .35, 0, False, (6, 2)), G_, (0, 0, 0))
for k, (x, z, n, w, h) in enumerate(((-4.6, 7.4, "c_nave", 1.9, 2.6), (-2.0, 7.7, "c_robot", 1.7, 2.3), (6.9, 5.4, "c_nave", 1.7, 2.4), (9.4, 5.6, "c_robot", 1.7, 2.4), (3.4, 6.6, "x_nop", 2.5, 1.17))): cuadro(G_, (x, 2.98, z), n, w, h, "#ffffff" if k != 4 else "#e8304a")
ES = SIM["cajas"][:5]; mB = mat("#3f6fd8", .55); mC = tela("#e8504a", .9, 10, .4); caja((9.95 - .0, 4.8, A), (-9 + 9.95 / 2, 0, A / 2), mB, G_, .05); caja((9.99, 2.5, .05), (-9 + 9.99 / 2, 0, A + .012), mC, G_, .02); caja((10.0, 4.86, .2), (-9 + 5.0, 0, A - .14), mat("#fff1dc", .5), G_, .05)
for q in ES[1:]:
    x0, _, _, x1, _, z = q; caja((x1 - x0 + .01, 4.8, z), ((x0 + x1) / 2, 0, z / 2), mB, G_, .04); caja((x1 - x0 + .06, 4.86, .12), ((x0 + x1) / 2 + .03, 0, z - .07), mat("#fff1dc", .5), G_, .04); caja((x1 - x0 + .02, 2.5, .04), ((x0 + x1) / 2, 0, z + .01), mC, G_, .015); caja((.05, 2.5, .52), (x1 + .055, 0, z - .24), mC, G_, .015)
[planta(G_, (x, 1.9, z), 1.3) for x, z in ((-7.6, A), (8.8, 0))]
ped = vac((-.2, -1.6, A), G_); caja((.84, .8, .62), (0, 0, .31), mat("#fff1dc", .45), ped, .06); caja((.9, .86, .1), (0, 0, .05), mat("#2b2d3a", .4), ped, .03); bt = boton(ped, (0, 0, .62), .66)
luz("AREA", (-5, -8, 10.5), 1150, "#fff0d8", 5, G_, (0, 0, 3.4)); luz("AREA", (8, -8, 8.5), 760, "#ffe0c0", 5, G_, (4, 0, 1.8)); luz("AREA", (3, 2.4, 11), 780, "#cfe0ff", 6, G_, (2, -1, 2)); luz("AREA", (1, -11, 3), 120, "#ffffff", 6, G_, (2, 0, 2))
st = Palo(G_, SIM); st.voz = "H"; pg = pelota(G_, 1.35); pc = pelota(G_, .36, "#3fc4ff"); NP = CU.N
Vp, Vl, Vg, Vg2, Vf = vid(T_PUL), vid(T_LEV), vid(GO), vid(T_GAG), vid(T_FIN)
st.emos = [(-9, "feliz", 0), (vid(2.5), "normal", .15), (vid(3.0), "pillo", .2), (vid(4.1), "feliz", .15), (vid(4.85), "enfado", .1), (vid(5.25), "normal", .15), (Vg - .22, "susto", .08), (vid(GO + 1.3), "normal", .1), (Vl, "normal", .2), (Vl + 1.15, "nervio", .15), (Vl + 1.9, "enfado", .2), (vid(T_GAG + .12), "susto", .05), (vid(T_GAG + .75), "serio", .2)]
st.mira = [(-9, (0, 0), 0), (.5, (.2, -.2), .2), (vid(2.6), (.3, -.6), .2), (vid(4.1), (0, 0), .2), (vid(4.8), (.2, -.8), .1), (vid(5.3), (.7, .2), .15), (Vg - .25, (-1, 0), .06), (Vl, (0, 0), 0), (Vl + 1.2, (.6, .2), .2), (Vl + 1.9, (0, 0), .2), (vid(T_GAG + .1), (0, .9), .06), (vid(T_GAG + .7), (0, 0), .2)]
st.dedos = [(-9, .55, .55, 0), (vid(2.9), .3, .3, 0), (vid(4.6), .7, .9, 1), (vid(5.3), .15, .15, 0), (Vg, .0, .0, 0), (vid(GO + 1.4), .3, .3, 0), (Vl + .7, .05, .05, 0), (Vl + 1.4, .2, .2, 0), (Vl + 2.1, .6, .6, 0), (Vl + 3, .8, .8, 0), (vid(T_GAG + .1), 0, 0, 0)]
st.mareo = [(vid(GO + 1.25), Vl + 1.05), (vid(T_GAG + .22), vid(T_GAG + .7))]
H = SIM["h"]; GOL = []   # golpes fuertes: nube de polvo donde toca
for i in range(int((GO + .1) * 120), len(H)):
    for n in ("cabeza", "pelvis", "pecho", "manoI", "manoD", "pieI", "pieD", "rodillaD"):
        if H[i, CU.I[n], 0] > 6.5 and all(abs(i / 120 - a) > .16 for a, _, _ in GOL): p = SIM["x"][i, CU.I[n]] + H[i, CU.I[n], 1:] * CU.RAD[CU.I[n]]; GOL.append((i / 120, tuple(float(v) for v in p), float(H[i, CU.I[n], 0])))
nub = [(humo(G_, 9, "#fff6e4", .15, .15), vid(a), p, m) for a, p, m in GOL[:12]]; print("golpes", [(round(a, 2), round(m, 1)) for a, _, m in GOL])
rot = np.zeros((len(H), 2, 3, 3)); 
for j, r in enumerate(SIM["pel"]):   # las pelotas ruedan según lo que avanzan
    B = np.eye(3); X_ = SIM["x"][:, NP + j]
    for i in range(len(H)):
        d = X_[i] - X_[i - 1] if i else np.zeros(3); ej = np.array([-d[1], d[0], 0]); a = np.linalg.norm(ej) / r
        if 1e-6 < a < .5: B = np.array(Matrix.Rotation(a, 3, Vector(ej)).to_3x3()) @ B
        rot[i, j] = B
def act(t):
    s = sim(t); st.pon(s, t); u = 1 if T_PUL - .02 < s < T_PUL + .3 else 0; bt(u); ped.location.z = A - 1.5 * su((s - 5.18) / .3); i = min(len(H) - 1, int(s * 120))
    for j, o in enumerate((pg, pc)): c = float(st.en(st.C, s)[NP + j]); n = nrm(st.en(st.Nn, s)[NP + j]); S = np.eye(3) * (1 + .10 * c) - np.outer(n, n) * .26 * c; M = np.eye(4); M[:3, :3] = S @ rot[i, j]; M[:3, 3] = st.en(st.X, s)[NP + j] - (np.array([0, 0, 90]) if j == 1 and s < T_GAG - .62 else 0); o.matrix_basis = Matrix(M.tolist())
    for f, a, p, m in nub: f(t, a, p, .5 + m * .05, .5)
DECORADOS["G"] = (G_, act, ("#ffe9cc", .30))
def seg(t, n="pelvis", d=.12): return sum(st.en(st.X, sim(t + k * d))[CU.I[n]] for k in (-1, 0, 1)) / 3
C_AND = lambda u, t: (lambda p: ((p[0] + 1.1, -10.2, 4.9), (p[0] + .35, 0, 4.75), 33, 10.0, 5))(seg(t))
C_CAE = lambda u, t: (lambda p: ((p[0] + 1.0, -9.6, 1.2 + p[2] * .62), (p[0] + .35, 0, .5 + p[2] * .82), 30, 9.6, 6))(seg(t, d=.25))
z1, z2, z3, z4 = vid(2.55), vid(4.5), vid(GO - .28), vid(GO + 1.02)
PLANOS = [(0, z1, "G", C_AND), (z1, z2, "G", cam((.9, -7.6, 5.2), (.5, -6.6, 5.0), (-.35, -.4, 4.7), (-.35, -.5, 4.7), 31, 32, 4)), (z2, z3, "G", cam((1.6, -5.6, 5.6), (1.2, -5.2, 5.4), (-.4, -.7, 4.75), (-.4, -.6, 4.85), 30, 31, 4)), (z3, z4, "G", C_CAE),
 (z4, Vl, "G", cam((7.4, -7.4, 1.5), (6.6, -6.6, 1.35), (5.4, -1.0, 1.15), (5.7, -1.0, 1.0), 29, 30, 4)), (Vl, Vl + 1.2, "G", cam((LX + 1.1, -8.6, 2.6), (LX + .2, -8.0, 2.9), (LX + .75, LY, 1.7), (LX, LY, 2.6), 30, 30, 5)), (Vl + 1.2, vid(T_GAG - .35), "G", cam((LX + .4, -5.6, 3.7), (LX + .05, -4.9, 3.6), (LX, LY, 3.2), (LX, LY, 3.25), 31, 33, 3)), (vid(T_GAG - .35), Vf + 9, "G", cam((LX - .5, -6.4, 3.8), (LX - .2, -5.8, 3.7), (LX, LY, 3.45), (LX, LY, 3.4), 29, 30, 4))]
