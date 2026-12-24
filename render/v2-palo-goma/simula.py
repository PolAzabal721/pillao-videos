"""Stickman de goma: pulsa el botón, una pelota se le hunde en la cara, sale volando estirado, cae por la escalera, la pelota lo aplasta y otra se le clava en la coronilla. Guarda sim.npz (120 pasos por segundo)."""
import os, sys, math, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + "/../_v2/palo"); from cuerpo import *
VG = eval(os.environ.get('VG', '(2.37, -0.56, 2.59)')); VB = eval(os.environ.get('VB', '(14.95, 10.92)')); PR = os.environ.get('PRUEBA')
A = 2.6; HZ = 120; ESC = [(-9, -2.4, -1, .95, 2.4, A)] + [(.95 + .66 * k, -2.4, -1, .95 + .66 * (k + 1), 2.4, A - .52 * (k + 1)) for k in range(4)] + [(-12, -8, -1, 20, 8, 0), (16, -8, -1, 17, 8, 14), (-12, 3.1, -1, 20, 4, 14)]
PED = (-.62, -2.0, A, .22, -1.2, A + 1.12); CAJAS = ESC + [PED]; RB, RC = 1.15, .42
PEL = [dict(pos=(-8.4, -.44, A + RB + .1), r=RB, m=26, reb=.62, bl=.12, kb=2.2e-4), dict(pos=(5, 0, 30), r=RC, m=3.4, reb=.8, bl=.05, kb=2e-4)]
T_PUL, T_PEL, T_LEV, T_GAG, FINS = .95, 1.70, 4.3, 8.9, 10.9; XP, YP, HO = -.62, -.40, 1.60
def mez(a, b, u):
    f = lambda p, q: tuple(np.array(p, float) * (1 - u) + np.array(q, float) * u); return {k: ([(f(p[0], q[0]), p[1] * (1 - u) + q[1] * u) for p, q in zip(a[k], b[k])] if k == "pies" else a[k] * (1 - u) + b[k] * u if k == "giro" else f(a[k], b[k])) for k in b}
QU = lambda x, y, z, g=0, **k: dict(dict(raiz=(x, y, z + HO), giro=g, tr=(0, 0, 0), ca=(0, 0, 0), bi=(6, 12, 16), bd=(6, 12, 16), pies=[((x - .2 * math.cos(R(g)), y - .2 * math.sin(R(g)), z + .13), g - 8), ((x + .2 * math.cos(R(g)), y + .2 * math.sin(R(g)), z + .13), g + 8)]), **k)
BOT = (-.2, -1.6, A + 1.30)
C1 = [(-9, 0, QU(XP, YP, A, 6, tr=(-4, 0, 0), ca=(-2, 6, 0), bi=(30, 30, 92), bd=(30, 30, 92))), (.45, .22, QU(XP, YP, A, 10, raiz=(XP, YP + .05, A + HO + .05), tr=(-14, 0, -8), ca=(12, 0, 0), bi=(-20, 34, 20), bd=(60, 120, 40))), (.85, .1, QU(XP, YP, A, 10, raiz=(XP + .02, YP - .02, A + HO - .16), tr=(34, 4, 12), ca=(-14, 0, 0), bi=(-46, 30, 20), bd=None)), (1.2, .26, QU(XP, YP, A, 2, tr=(0, 0, 0), ca=(-3, -6, 0), bi=(30, 44, 78), bd=(30, 44, 78)))]
def objetivo(t, C):
    P0 = None
    for t0, d, q in C:
        if t < t0: break
        q = dict(q); mano = q["bd"] is None
        if mano: q["bd"] = (74, -6, 22)
        P0 = q if P0 is None or d <= 0 else mez(P0, q, su((t - t0) / d))
        if mano: P0["_m"] = su((t - t0) / d)
        else: P0.pop("_m", None)
    return P0
def arma(q):
    q = dict(q); m = q.pop("_m", None); X = pose(**q)
    if m is not None: Y = pose(**q, manos={"D": BOT}); X[I["brazoD"]:I["manoD"] + 1] = X[I["brazoD"]:I["manoD"] + 1] * (1 - m) + Y[I["brazoD"]:I["manoD"] + 1] * m
    return X
W = Mundo(arma(objetivo(0, C1)), CAJAS, PEL, HZ); W.roz[:N] = .35; out, hits = [], []; levanta = golpe_t = None; rag = np.zeros(N)
OM = np.full(N, 34.); OM[[I[n] for n in NOM if n.startswith("buf")]] = 0; OM[[I[n + l] for l in "ID" for n in ("brazo", "codo", "ante", "mano")]] = 26; OM[[I[n] for n in ("nariz", "oreja")]] = 30; OM[[I[n + l] for l in "ID" for n in ("pie", "punta")]] = 60; ROD = [I[n + l] for l in "ID" for n in ("muslo", "rodilla", "espin")]
TOPES = [k for k in []] or [k for k, c in enumerate(W.ci) if {tuple(c)} & {(I['rodillaI'], I['rodillaD']), (I['pieI'], I['pieD'])}]; PR_ = W.pr.copy(); FIN = T_LEV if PR else FINS; W.ck[TOPES] = 0
for i in range(int(FIN * HZ)):
    t = i / HZ
    if t >= T_PEL - .62 and N in W.quietas: W.quietas.discard(N); W.x[N] = PEL[0]["pos"]; W.p[N] = W.x[N] - np.array([VB[0], 0, VB[1]]) * W.h
    if t > 1.45 and len(W.b) > len(ESC): W.b = np.array(ESC, float)
    if golpe_t is None:
        q = objetivo(t, C1); f = OM.copy(); f[ROD] *= 1.7
        if (np.linalg.norm(W.x[:N] - W.x[N], axis=1) < RAD + RB + .02)[RAD > 0].any(): golpe_t = t; W.p[:N] -= np.array(VG) * W.h; W.elastico(1); PR or print("golpe", round(t, 2), "pelota", np.round(W.x[N], 2), "cabeza", np.round(W.x[I["cabeza"]], 2))
    if golpe_t is not None and levanta is None: f = OM * max(0, 1 - (t - golpe_t) / .10)
    if levanta is None and golpe_t is not None and t >= T_LEV:
        c = W.x[I["pelvis"]].copy(); L = levanta = (min(6.4, max(4.6, c[0])), min(.6, max(-.6, c[1] - .2))); print("se levanta en", np.round(c, 2), "cabeza", np.round(W.x[I["cabeza"]], 2)); q0 = lambda **k: QU(L[0], L[1], 0, 0, **k); SAC = [(T_LEV + 1.25 + .085 * k, .08, q0(ca=(2, 0, 34 * (-1) ** k), bi=(20, 34, 40), bd=(20, 34, 40))) for k in range(9)]
        C2 = [(T_LEV, 0, q0(raiz=(L[0], L[1] + .3, .5), tr=(38, 0, 0), ca=(10, 0, 0), bi=(50, 20, 20), bd=(50, 20, 20))), (T_LEV + .5, .16, q0(raiz=(L[0], L[1] + .12, .95), tr=(46, 0, 0), ca=(-20, 0, 0), bi=(-30, 40, 10), bd=(-30, 40, 10))), (T_LEV + .72, .13, q0(raiz=(L[0], L[1], HO + .12), tr=(-12, 0, 0), ca=(4, 0, 0), bi=(20, 150, 10), bd=(20, 150, 10)))] + SAC + [(T_LEV + 2.1, .2, q0(tr=(-3, 0, 0), ca=(-6, 0, 0), bi=(34, 46, 70), bd=(34, 46, 70))), (T_LEV + 2.6, .16, q0(tr=(2, 5, -8), ca=(2, -6, -8), bi=(8, 12, 20), bd=(46, 20, 30))), (T_LEV + 3.0, .22, q0(tr=(-3, 0, 0), ca=(-6, 0, 0), bi=(34, 46, 70), bd=(34, 46, 70))), (T_LEV + 3.45, .3, q0(ca=(-3, 0, 0), bi=(-14, 24, 30), bd=(-14, 24, 30)))]
    if levanta is not None:
        q = objetivo(t, C2); f = OM * min(1, .12 + ((t - T_LEV) / .75) ** 2); j = t >= T_LEV + 1.4; W.elastico(max(.35, 1 - (t - T_LEV) / 1.1)); W.ck[TOPES] = 1 if j else 0; W.pr = PR_ if j else PR_[(PR_ >= N).any(1)]; f = f.copy(); f[ROD] *= 1.7
        if N + 1 in W.quietas and t >= T_GAG - .62: W.quietas.discard(N + 1); W.x[N + 1] = [L[0] + .03, L[1] - .02, 4.05 + RC + .5 * 23 * .62 ** 2]; W.p[N + 1] = W.x[N + 1]
        if T_GAG <= t < T_GAG + .6: f = f * (.25 + .75 * (t - T_GAG) / .6)
    x, h = W.avanza(arma(q), f); out.append(x); hits.append(h)
O = np.array(out); H = np.array(hits); IC = I["cabeza"]
if PR:
    b = int(golpe_t * HZ); z = int((golpe_t + 1.6) * HZ); cr = float(np.clip((O[z:, I["nariz"]] - O[z:, IC]) @ np.array([.15, -1.8, .35]), -1, .8).mean()); on = H[b:, IC, 0] > 2.2; nu = int((on[1:] & ~on[:-1]).sum()); apl = float(H[z:, IC, 0].max()); k0 = int((golpe_t + .05) * HZ); k1 = int((golpe_t + .36) * HZ); ck = float(np.clip((O[k0:k1, I["nariz"]] - O[k0:k1, IC]) @ np.array([.1, -2., 0]), -1, 1).mean()); print("P", nu, "K", round(ck, 2), "C", round(cr, 2), "A", round(apl, 2), "M", round(float(H[b:b + 60, IC, 0].max()), 2), np.round(O[-1][0], 2), np.round(O[-1][N], 2)); sys.exit()
# segunda pasada: la cabeza y las pelotas como gelatina
RH = .62; Rh = marco_cabeza(O); Rp = [rueda(O[:, N], RB), rueda(O[:, N + 1], RC)]; G = [Gelatina(W.lib, RH, (1.03, 1, 1), wg=42, ze=.10, wl=270, kp=4200), Gelatina(W.lib, RB, wg=40, ze=.16, wl=160, kp=2200), Gelatina(W.lib, RC, wg=60, ze=.2, wl=220, kp=4000)]; D = [[], [], []]
for i in range(len(O)):
    a = max(0, i - 1); c = [O[:, IC], O[:, N], O[:, N + 1]]; Rs = [Rh, Rp[0], Rp[1]]; rr = [RH, RB, RC]; Bx = np.array(CAJAS if i / HZ < 1.45 else ESC, float)
    for k in range(3):
        es = []
        for j in range(3):
            if j == k: continue
            de = lambda q: max(0, rr[j] + rr[k] - np.linalg.norm(c[j][q] - c[k][q])); parte = .8 if k == 0 else .2 if j == 0 else .5; dl = de(i)
            if dl > 0 or de(a) > 0: es.append((c[j][a], c[j][i], rr[j] - (1 - parte) * dl))   # la cabeza se lleva casi todo el hundimiento
        D[k].append(G[k].paso(c[k][a], c[k][i], Rs[k][a], Rs[k][i], Bx, es))
D = [np.array(q) for q in D]; print("hundido máx. cabeza", round(float(np.linalg.norm(D[0], axis=2).max()), 2), "pelota", round(float(np.linalg.norm(D[1], axis=2).max()), 2), "NaN", any(np.isnan(q).any() for q in D))
LS = [0, golpe_t - .02, golpe_t + .11, golpe_t + .42, golpe_t + 1.55, T_GAG - .02, T_GAG + .30]; LV = [1, .11, .3, .6, 1, .25, 1]   # cámara lenta: desde qué momento y a qué velocidad
np.savez_compressed(AQ + "/sim.npz", ls=np.array(LS), lv=np.array(LV), x=O.astype(np.float32), h=H.astype(np.float32), golpe=golpe_t, hz=HZ, pel=np.array([RB, RC]), cajas=np.array(CAJAS), levanta=np.array(levanta), t=np.array([T_PUL, T_PEL, T_LEV, T_GAG, FINS]), g0=np.round(D[0], 3).astype(np.float16), g1=np.round(D[1], 3).astype(np.float16), g2=np.round(D[2], 3).astype(np.float16), r1=Rp[0].astype(np.float32), r2=Rp[1].astype(np.float32)); print("pasos", len(O))
