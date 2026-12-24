"""Prueba del muñeco de palo: anda, ve el botón, lo pulsa, una pelota se lo lleva escaleras abajo, se levanta y le cae otra en la cabeza. Guarda sim.npz (120 pasos por segundo)."""
import os, sys, math, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + "/../_v2/palo"); from cuerpo import *
VG = eval(os.environ.get('VG', '(0.86, -0.9, 1.25)')); A = 2.6; HZ = 120; ESC = [(-9, -2.4, -1, .95, 2.4, A)] + [(.95 + .66 * k, -2.4, -1, .95 + .66 * (k + 1), 2.4, A - .52 * (k + 1)) for k in range(4)] + [(-12, -8, -1, 20, 8, 0), (16, -8, -1, 17, 8, 14), (-12, 3.1, -1, 20, 4, 14)]
PED = (-.62, -2.0, A, .22, -1.2, A + 1.12); CAJAS = ESC + [PED]
PEL = [dict(pos=(-8.4, -.36, A + 1.35), vel=(0, 0, 0), r=1.35, m=40, reb=.62), dict(pos=(5, 0, 12), r=.36, m=1.6, reb=.75)]
T_AND, T_MIRA, T_PUL, T_PEL, T_LEV, T_GAG, FINS = 2.5, 2.9, 5.05, 5.75, 9.4, 13.3, 15.0
XP = -.62; YP = -.40; V0 = 1.92; S = 1.62; X0 = XP - V0 * T_AND; HO = 1.60
def andar(t):
    d = V0 * t; ph = d / S; x = X0 + d; pies = []
    for k, off in ((0, .25), (1, .75)):
        ps = ph - off; n = math.floor(ps); f = ps - n; E = su((f - .5) / .5); al = .34 * math.sin(math.pi * min(1, max(0, (f - .5) / .5))) if f > .5 else 0; px = X0 + S * (off + n + .25 + E); y = YP + (-1 if k == 0 else 1) * .13; pies.append(((px, y, A + .13 + al), 90))
    z = HO + .02 + .07 * math.cos(4 * math.pi * ph + 1.2); w = math.sin(2 * math.pi * (ph - .1)); return dict(raiz=(x, YP, A + z), giro=90, tr=(9 + 2 * math.cos(4 * math.pi * ph), 5 * w, 10 * w), ca=(-6, -4 * w, -44 - 8 * w), bi=(38 * w, 12, 34 + 20 * max(0, w)), bd=(-38 * w, 12, 34 + 20 * max(0, -w)), pies=pies)
def mez(a, b, u):
    f = lambda p, q: tuple(np.array(p, float) * (1 - u) + np.array(q, float) * u); return {k: ([(f(p[0], q[0]), p[1] * (1 - u) + q[1] * u) for p, q in zip(a[k], b[k])] if k == "pies" else a[k] * (1 - u) + b[k] * u if k == "giro" else f(a[k], b[k])) for k in b}
QU = lambda x, y, z, g=0, **k: dict(dict(raiz=(x, y, z + HO), giro=g, tr=(0, 0, 0), ca=(0, 0, 0), bi=(6, 12, 16), bd=(6, 12, 16), pies=[((x - .2 * math.cos(R(g)), y - .2 * math.sin(R(g)), z + .13), g - 8), ((x + .2 * math.cos(R(g)), y + .2 * math.sin(R(g)), z + .13), g + 8)]), **k)
BOT = (-.2, -1.6, A + 1.30)
def claves(xf=None, yf=None):
    c = [(2.5, .35, QU(XP, YP, A, 40, ca=(4, 0, 0))), (2.95, .45, QU(XP, YP, A, 14, raiz=(XP - .06, YP + .16, A + HO - .12), tr=(52, 0, 4), ca=(-6, 12, 0), bi=(-24, 26, 30), bd=(-24, 26, 30))), (3.6, .3, QU(XP, YP, A, 14, raiz=(XP - .06, YP + .16, A + HO - .12), tr=(50, 5, 8), ca=(-10, -16, 6), bi=(-24, 26, 30), bd=(-24, 26, 30))),
         (4.15, .32, QU(XP, YP, A, 6, tr=(-4, 0, 0), ca=(-2, 6, 0), bi=(30, 30, 92), bd=(30, 30, 92))), (4.65, .22, QU(XP, YP, A, 10, raiz=(XP, YP + .05, A + HO + .05), tr=(-14, 0, -8), ca=(12, 0, 0), bi=(-20, 34, 20), bd=(60, 120, 40))), (4.98, .1, QU(XP, YP, A, 10, raiz=(XP + .02, YP - .02, A + HO - .16), tr=(34, 4, 12), ca=(-14, 0, 0), bi=(-46, 30, 20), bd=None)),
         (5.3, .3, QU(XP, YP, A, 6, tr=(0, 0, 0), ca=(-2, -8, 0), bi=(30, 44, 78), bd=(30, 44, 78))), (5.75, .16, QU(XP, YP, A, -30, tr=(-10, 0, -20), ca=(-4, 0, -30), bi=(20, 120, 40), bd=(20, 120, 40)))]
    return c
def objetivo(t, cl_):
    if t < T_AND: return andar(t)
    P0 = andar(T_AND)
    for t0, d, q in cl_:
        if t < t0: break
        q = dict(q); mano = q["bd"] is None
        if mano: q["bd"] = (74, -6, 22)
        P0 = mez(P0, q, su((t - t0) / d)) if d > 0 else q
        if mano: P0["_m"] = su((t - t0) / d)
        else: P0.pop("_m", None)
    return P0
def arma(q):
    q = dict(q); m = q.pop("_m", None); X = pose(**q)
    if m is not None: Y = pose(**q, manos={"D": BOT}); X[I["brazoD"]:I["manoD"] + 1] = X[I["brazoD"]:I["manoD"] + 1] * (1 - m) + Y[I["brazoD"]:I["manoD"] + 1] * m
    return X
C1 = claves(); X = arma(objetivo(0, C1)); W = Mundo(X, CAJAS, PEL, HZ); W.roz[:N] = .3; out, hits, tg = [], [], []; levanta = None; golpe_t = None; OM = np.full(N, 34.); OM[[I[n] for n in NOM if n.startswith("buf")]] = 0; OM[[I[n + l] for l in "ID" for n in ("brazo", "codo", "ante", "mano")]] = 26; OM[[I[n] for n in ("nariz", "oreja")]] = 30
TOPES = [k for k, c in enumerate(W.ci) if {tuple(c)} & {(I['rodillaI'], I['rodillaD']), (I['pieI'], I['pieD'])}]; PR_ = W.pr.copy(); ROD = [I[n + l] for l in 'ID' for n in ('muslo', 'rodilla', 'espin')]
PIE = [I[n + l] for l in "ID" for n in ("pie", "punta")]; OM[PIE] = 60; rag = np.zeros(N)
if os.environ.get('PRUEBA'): FINS = T_LEV
for i in range(int(FINS * HZ)):
    t = i / HZ
    if t >= T_PEL - .55 and 29 >= 0 and (N) in W.quietas: W.quietas.discard(N); W.p[N] = W.x[N] - np.array([float(os.environ.get('VB', '11.0')), 0, 2.2]) * W.h
    if t > 5.5 and len(W.b) > len(ESC): W.b = np.array(ESC, float)   # el botón se esconde en el suelo
    if golpe_t is None: q = objetivo(t, C1); f = OM
    if golpe_t is None and (np.linalg.norm(W.x[:N] - W.x[N], axis=1) < RAD + 1.35 + .05)[RAD > 0].any(): golpe_t = t; print("golpe", round(t, 2)); W.p[:N] -= np.array(VG) * W.h * np.linspace(1.0, 1.0, N)[:, None]
    if golpe_t is not None and levanta is None: f = OM * max(0, 1 - (t - golpe_t) / .05) if t < golpe_t + .05 else rag
    if levanta is None and golpe_t is not None and t >= T_LEV:
        c = W.x[I["pelvis"]].copy(); cb = W.x[I["cabeza"]].copy(); levanta = (min(6.4, max(4.6, c[0])), min(.6, max(-.6, c[1] - .2))); print("se levanta en", np.round(c, 2), "cabeza", np.round(cb, 2)); L = levanta; W.quietas.discard(N + 1) if False else None
        BASE = QU(L[0], L[1], 0, 0); C2 = [(T_LEV, 0, QU(L[0], L[1], 0, 0, raiz=(L[0], L[1] + .3, .5), tr=(38, 0, 0), ca=(10, 0, 0), bi=(50, 20, 20), bd=(50, 20, 20))), (T_LEV + .55, .16, QU(L[0], L[1], 0, 0, raiz=(L[0], L[1] + .12, .95), tr=(46, 0, 0), ca=(-20, 0, 0), bi=(-30, 40, 10), bd=(-30, 40, 10))), (T_LEV + .78, .14, QU(L[0], L[1], 0, 0, raiz=(L[0], L[1], HO + .1), tr=(-12, 0, 0), ca=(4, 0, 0), bi=(20, 150, 10), bd=(20, 150, 10))), (T_LEV + 1.15, .3, BASE),
            (T_LEV + 1.45, .22, QU(L[0], L[1], 0, 0, tr=(-4, -4, 6), ca=(-4, 8, 10), bi=(8, 12, 20), bd=(40, 40, 120))), (T_LEV + 1.8, .16, QU(L[0], L[1], 0, 0, tr=(2, 5, -8), ca=(2, -6, -8), bi=(8, 12, 20), bd=(46, 20, 30))), (T_LEV + 2.15, .22, QU(L[0], L[1], 0, 0, tr=(-3, 0, 0), ca=(-6, 0, 0), bi=(34, 46, 70), bd=(34, 46, 70))), (T_LEV + 2.6, .2, QU(L[0], L[1], 0, 0, tr=(0, -5, 6), ca=(0, 9, 6), bi=(34, 40, 90), bd=(34, 40, 90))), (T_LEV + 3.05, .3, QU(L[0], L[1], 0, 0, tr=(0, 0, 0), ca=(-3, 0, 0), bi=(-14, 24, 30), bd=(-14, 24, 30))), (T_GAG + .6, .4, QU(L[0], L[1], 0, 0, tr=(4, 0, 0), ca=(4, 0, 0), bi=(6, 10, 12), bd=(6, 10, 12)))]
    if levanta is not None:
        q = None
        for t0, d, p_ in C2:
            if t < t0: break
            q = p_ if q is None or d <= 0 else mez(q, p_, su((t - t0) / d))
        f = OM * min(1, .12 + ((t - T_LEV) / .75) ** 2); W.ck[TOPES] = 0 if t < T_LEV + 1.4 else 1; W.pr = PR_ if t >= T_LEV + 1.4 else PR_[(PR_ >= N).any(1)]; f = f.copy(); f[ROD] = f[ROD] * 1.7   # al levantarse, que no se enrede consigo mismo
        if t < T_LEV + .55: f = f.copy(); f[[I["cabeza"], I["cuello"], I["nariz"], I["oreja"]]] *= 1.6
        if N + 1 in W.quietas and t >= T_GAG - .62: W.quietas.discard(N + 1); W.x[N + 1] = [L[0] + .10, L[1] - .04, 4.55 + .5 * 23 * .62 ** 2]; W.p[N + 1] = W.x[N + 1]
        if T_GAG <= t < T_GAG + .5: f = f.copy(); f *= .35 + .65 * (t - T_GAG) / .5
    x, h = W.avanza(arma(q), f); out.append(x.astype(np.float32)); hits.append(h.astype(np.float32)); tg.append(f[0] if golpe_t is not None else 34)
if os.environ.get('PRUEBA'):
    O = np.array(out); H_ = np.array(hits); a = int(golpe_t * HZ); v = O[a:, I["cuello"]] - O[a:, I["pelvis"]]; an = np.unwrap(np.arctan2(v[:, 0], v[:, 2])); gi = abs(an[-1] - an[0]) + .4 * np.abs(np.diff(an)).sum(); hh = H_[a:, :, 0]; ch = sum(int(((hh[1:, k] > 3) & (hh[:-1, k] <= 3)).sum()) for k in range(N) if RAD[k] > .1); esc = int(((hh[:, [I["pelvis"], I["cabeza"], I["lomo"], I["pecho"]]] > 2.5) & (O[a:, [I["pelvis"], I["cabeza"], I["lomo"], I["pecho"]], 2] > .8)).any(1).sum()); b_ = int((golpe_t + 1.5) * HZ); ca_ = float(np.clip(((O[b_:, I["nariz"]] - O[b_:, I["cabeza"]]) @ np.array([.15, -1.8, .35])), -1, .8).mean()); dp = np.linalg.norm(O[b_:, N] - O[b_:, I["cabeza"]], axis=1).min(); print("P", round(gi, 2), ch, esc, "C", round(ca_, 2), round(float(dp), 2), np.round(O[-1][I["pelvis"]], 2), np.round(O[-1][N], 2)); sys.exit()
np.savez_compressed(AQ + "/sim.npz", x=np.array(out), h=np.array(hits), golpe=golpe_t or 0, hz=HZ, pel=np.array([q["r"] for q in PEL]), cajas=np.array(CAJAS), levanta=np.array(levanta if levanta else (0, 0)), t=np.array([T_AND, T_MIRA, T_PUL, T_PEL, T_LEV, T_GAG, FINS]))
print("pasos", len(out), "pelvis final", np.round(out[-1][0], 2), "NaN", bool(np.isnan(np.array(out)).any()))
