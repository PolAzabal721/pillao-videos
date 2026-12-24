# Stickman de goma (se hunde, se estira y tiembla). Se ejecuta dentro de _v2/motor.py.
for _f in ("decorados.py", "sets.py", "piezas_ab.py", "palo/palo.py"): exec(open(os.path.join(P, "..", "_v2", _f), encoding="utf8").read())
SIM = {k: v for k, v in np.load(P + "/sim.npz").items()}; T_PUL, T_PEL, T_LEV, T_GAG, T_FIN = [float(q) for q in SIM["t"]]; GO = float(SIM["golpe"]); LX, LY = [float(q) for q in SIM["levanta"]]; A = 2.6; LS, LV = SIM["ls"], SIM["lv"]; VV = [0.]
for a, b, v in zip(LS, LS[1:], LV): VV.append(VV[-1] + (b - a) / v)
def sim(t): k = max(i for i in range(len(LS)) if t >= VV[i] or i == 0); return float(LS[k] + (t - VV[k]) * LV[k])
def vid(s): k = max(i for i in range(len(LS)) if s >= LS[i] or i == 0); return float(VV[k] + (s - LS[k]) / LV[k])
G_ = vac((0, 0, 0)); PA = "#f7a92c"; plano(46, 20, (3, 3.08, 10), mat(PA, .85), G_); caja((46, .16, .5), (3, 3.0, .25), mat("#fff1dc", .5), G_, .04); plano(46, 14, (3, -4, 0), matimg("suelo_claro", .35, 0, False, (6, 2)), G_, (0, 0, 0))
for k, (x, z, n, w, h) in enumerate(((-4.6, 7.4, "c_nave", 1.9, 2.6), (-2.0, 7.7, "c_robot", 1.7, 2.3), (6.9, 5.4, "c_nave", 1.7, 2.4), (9.4, 5.6, "c_robot", 1.7, 2.4), (3.4, 6.6, "x_nop", 2.5, 1.17))): cuadro(G_, (x, 2.98, z), n, w, h, "#ffffff" if k != 4 else "#e8304a")
ES = SIM["cajas"][:5]; mB = mat("#3f6fd8", .55); mC = tela("#e8504a", .9, 10, .4); caja((9.95 - .0, 4.8, A), (-9 + 9.95 / 2, 0, A / 2), mB, G_, .05); caja((9.99, 2.5, .05), (-9 + 9.99 / 2, 0, A + .012), mC, G_, .02); caja((10.0, 4.86, .2), (-9 + 5.0, 0, A - .14), mat("#fff1dc", .5), G_, .05)
for q in ES[1:]:
    x0, _, _, x1, _, z = q; caja((x1 - x0 + .01, 4.8, z), ((x0 + x1) / 2, 0, z / 2), mB, G_, .04); caja((x1 - x0 + .06, 4.86, .12), ((x0 + x1) / 2 + .03, 0, z - .07), mat("#fff1dc", .5), G_, .04); caja((x1 - x0 + .02, 2.5, .04), ((x0 + x1) / 2, 0, z + .01), mC, G_, .015); caja((.05, 2.5, .52), (x1 + .055, 0, z - .24), mC, G_, .015)
[planta(G_, (x, 1.9, z), 1.3) for x, z in ((-7.6, A), (8.8, 0))]
ped = vac((-.2, -1.6, A), G_); caja((.84, .8, .62), (0, 0, .31), mat("#fff1dc", .45), ped, .06); caja((.9, .86, .1), (0, 0, .05), mat("#2b2d3a", .4), ped, .03); bt = boton(ped, (0, 0, .62), .66)
luz("AREA", (-5, -8, 10.5), 1150, "#fff0d8", 5, G_, (0, 0, 3.4)); luz("AREA", (8, -8, 8.5), 760, "#ffe0c0", 5, G_, (4, 0, 1.8)); luz("AREA", (3, 2.4, 11), 780, "#cfe0ff", 6, G_, (2, -1, 2)); luz("AREA", (1, -11, 3), 120, "#ffffff", 6, G_, (2, 0, 2))
st = Palo(G_, SIM, True); st.voz = "H"; NP = CU.N; RP = [float(q) for q in SIM["pel"]]
PEL = [PelotaBlanda(G_, r, c1) for r, c1 in zip(RP, ("#ff7a2f", "#3fc4ff"))]
Vg, Vl, Vk, Vf = vid(GO), vid(T_LEV), vid(T_GAG), vid(T_FIN); TV = vid(T_LEV + 2.1)
st.emos = [(-9, "feliz", 0), (vid(.8), "enfado", .1), (vid(1.12), "feliz", .15), (Vg - .16, "normal", .06), (Vg + .10, "susto", .5), (vid(GO + .6), "susto", .1), (vid(GO + 1.7), "normal", .1), (Vl + 1.1, "nervio", .15), (Vl + 2.15, "enfado", .2), (Vk + .05, "susto", .3), (vid(T_GAG + .9), "serio", .2)]
st.mira = [(-9, (0, 0), 0), (vid(.7), (.2, -.8), .1), (vid(1.12), (0, 0), .12), (Vg - .14, (-1, .1), .06), (vid(GO + .4), (.3, .2), .2), (Vl, (0, 0), 0), (Vk - .3, (0, .9), .1), (vid(T_GAG + .9), (0, 0), .2)]
st.dedos = [(-9, .5, .5, 0), (vid(.5), .7, .9, 1), (vid(1.2), .15, .15, 0), (Vg, 0, 0, 0), (vid(GO + 1.6), .3, .3, 0), (Vl + .7, .05, .05, 0), (Vl + 1.2, .3, .3, 0), (Vl + 3.4, .7, .7, 0), (Vk, 0, 0, 0)]; st.mareo = [(vid(GO + 1.5), Vl + 1.15), (vid(T_GAG + .36), vid(T_GAG + .95))]
H = SIM["h"]; GOL = []
for i in range(int((GO + .3) * 120), int(T_LEV * 120)):
    for n in ("cabeza", "pelvis", "pecho", "manoI", "manoD", "pieI", "pieD", "rodillaD"):
        if H[i, CU.I[n], 0] > (3.2 if n == "cabeza" else 6.5) and all(abs(i / 120 - a) > .2 for a, _, _ in GOL): p = SIM["x"][i, CU.I[n]] + H[i, CU.I[n], 1:] * CU.RAD[CU.I[n]]; GOL.append((i / 120, tuple(float(v) for v in p), float(H[i, CU.I[n], 0])))
nub = [(humo(G_, 9, "#fff6e4", .15, .15), vid(a), p, m) for a, p, m in GOL[:10]]
def act(t):
    s = sim(t); st.pon(s, t); bt(1 if T_PUL - .1 < s < T_PUL + .2 else 0); ped.location.z = A - 1.5 * su((s - 1.12) / .28); i = min(len(H) - 1, int(s * 120)); X = st.en(st.X, s)
    for j, o in enumerate(PEL): M = np.eye(4); M[:3, :3] = SIM[f"r{j + 1}"][i]; M[:3, 3] = X[NP + j] - (np.array([0, 0, 90]) if (j == 1 and s < T_GAG - .62) or (j == 0 and (s < 1.1 or t >= z3)) else 0); o.o.matrix_basis = Matrix(M.tolist()); o.pon(st.en(SIM[f"g{j + 1}"], s).astype(float))
    for f, a, p, m in nub: f(t, a, p, .6, .5)
DECORADOS["G"] = (G_, act, ("#ffe9cc", .30))
def seg(t, n="pelvis", d=.12): return sum(st.en(st.X, sim(t + k * d))[CU.I[n]] for k in (-1, 0, 1)) / 3
C_GOL = lambda u, t: (lambda h: ((-.75 + (h[0] + .69) * .75, -5.8 + .4 * u, 6.0), (-.95 + (h[0] + .69) * .80, -.4, 5.78 + (h[2] - 6.0) * .5), 31, 5.3, 3.2))(seg(t, "cabeza", .06))
C_CAE = lambda u, t: (lambda p: ((p[0] + .8, -8.8, 1.2 + p[2] * .62), (p[0] + .5, 0, .55 + p[2] * .80), 30, 8.8, 6))((seg(t, d=.25) + seg(t, "cabeza", .25)) / 2)
z1, z2, z3 = vid(1.14), vid(GO + .40), vid(GO + 1.55); hx, hy, hz_ = [float(q) for q in SIM["x"][int(T_LEV * 120) - 2][CU.I["cabeza"]]]
PLANOS = [(0, z1, "G", cam((1.5, -5.8, 5.6), (1.2, -5.3, 5.4), (-.4, -.7, 4.75), (-.4, -.6, 4.85), 30, 31, 4)), (z1, z2, "G", C_GOL), (z2, z3, "G", C_CAE), (z3, Vl, "G", cam((hx + 1.5, hy - 5.4, 1.5), (hx + 1.0, hy - 4.6, 1.2), (hx - .25, hy, .75), (hx - .15, hy, .7), 31, 32, 3)),
 (Vl, Vl + 1.12, "G", cam((LX + .3, -8.4, 2.7), (LX + .1, -8.0, 2.9), (LX - .3, LY, 1.9), (LX, LY, 2.6), 30, 30, 5)), (Vl + 1.12, vid(T_GAG - .5), "G", cam((LX + .3, -5.2, 3.7), (LX + .05, -4.7, 3.65), (LX, LY, 3.25), (LX, LY, 3.3), 31, 33, 3)), (vid(T_GAG - .5), Vf + 9, "G", cam((LX - .4, -5.6, 4.1), (LX - .1, -5.0, 4.0), (LX, LY, 3.75), (LX, LY, 3.6), 30, 31, 4))]
