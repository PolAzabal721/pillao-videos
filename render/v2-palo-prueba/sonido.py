import numpy as np
S = np.load(P + "/sim.npz"); GO = float(S["golpe"]); T_AND, T_MIRA, T_PUL, T_PEL, T_LEV, T_GAG, T_FIN = [float(q) for q in S["t"]]; LEN = [(0, .45, 1.0), (GO - .39, GO + .06, .42), (GO - .39 + .85 / .42, GO + .91, 1.0)]
def vid(s): v, s0, k = next(q for q in reversed(LEN) if s >= q[1] or q is LEN[0]); return v + (s - s0) / k
H = S["h"]; X = S["x"]; N = X.shape[1] - 2; ult = 0; CH = []   # choques de verdad: suenan justo cuando toca y según lo fuerte que es
for i in range(int((GO + .1) * 120), int((T_LEV) * 120)):
    m = float(H[i, :N, 0].max())
    if m > 5 and i / 120 - ult > .11: ult = i / 120; CH.append((ult, m))
EFECTOS = [(vid(.02 + k * .422), "tecla", .22) for k in range(1, 6)] + [(vid(2.95), "boing", .3), (vid(4.65), "whoosh", .3), (vid(T_PUL) - .02, "boton", .9), (vid(5.2), "maquina", .22), (vid(GO) - .75, "whoosh2", .35), (vid(GO), "golpe", .8), (vid(GO) + .02, "boing", .7)] + [(vid(a), ("golpemesa", "piezas", "golpe")[k % 3], min(.75, .16 + m * .035)) for k, (a, m) in enumerate(CH)] + [(vid(T_LEV - 1.35), "boing", .55), (vid(T_LEV - 1.9), "brillo", .4), (vid(T_LEV - .6), "brillo", .3), (vid(T_LEV) + .5, "whoosh", .3), (vid(T_LEV) + .72, "boing", .6), (vid(T_GAG) - .55, "caida8", .35), (vid(T_GAG) + .03, "boing", .9), (vid(T_GAG) + .05, "golpe", .35), (vid(T_GAG) + .3, "brillo", .35), (vid(T_GAG) + 1.2, "fallo", .3)]
AMBIENTES = [(vid(GO) - .9, vid(GO), "carrera", .18)]
MUSICA = [(0, vid(GO) - .05, "alegre-1", .34), (vid(GO), vid(GO + .95), "calma-1", .45), (vid(GO + 1.0), vid(T_LEV) + .3, "lofi-2", .3), (vid(T_LEV) + .5, D, "alegre-2", .3)]
