import numpy as np
S = np.load(P + "/sim.npz"); GO = float(S["golpe"]); T_PUL, T_PEL, T_LEV, T_GAG, T_FIN = [float(q) for q in S["t"]]; LS, LV = S["ls"], S["lv"]; VV = [0.]
for a, b, v in zip(LS, LS[1:], LV): VV.append(VV[-1] + (b - a) / v)
def vid(s): k = max(i for i in range(len(LS)) if s >= LS[i] or i == 0); return float(VV[k] + (s - LS[k]) / LV[k])
H = S["h"]; N = S["x"].shape[1] - 2; ult = 0; CH = []
for i in range(int((GO + .45) * 120), int(T_LEV * 120)):
    m = float(H[i, :N, 0].max())
    if m > 4.5 and i / 120 - ult > .13: ult = i / 120; CH.append((ult, m))
EFECTOS = [(vid(.55), "whoosh", .3), (vid(T_PUL) - .02, "boton", .9), (vid(1.15), "maquina", .2), (vid(GO) - .5, "whoosh2", .4), (vid(GO), "golpe", .7), (vid(GO) + .02, "boing", .8), (vid(GO) + .55, "agujero", .5), (vid(GO + .16), "boing", .55), (vid(GO + .42), "whoosh2", .3)] + [(vid(a), ("boing", "golpemesa", "piezas")[k % 3], min(.7, .2 + m * .035)) for k, (a, m) in enumerate(CH)] + [(vid(GO + 1.6), "brillo", .4), (vid(T_LEV) + .45, "whoosh", .3), (vid(T_LEV) + .68, "boing", .7)] + [(vid(T_LEV + 1.25 + k * .17), "agujero", .22) for k in range(5)] + [(vid(T_GAG) - .55, "caida8", .4), (vid(T_GAG), "boing", 1.0), (vid(T_GAG) + .03, "golpe", .35), (vid(T_GAG) + .6, "agujero", .4), (vid(T_GAG + .33), "boing", .5), (vid(T_GAG + .36), "brillo", .35), (vid(T_GAG) + 2.0, "fallo", .3)]
AMBIENTES = []
MUSICA = [(0, vid(GO) - .02, "alegre-1", .32), (vid(GO) + .05, vid(GO + .42), "calma-1", .45), (vid(GO + .45), vid(T_LEV) + .4, "lofi-2", .3), (vid(T_LEV) + .5, D, "alegre-2", .3)]
