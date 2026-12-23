# Común a los «¿A o B?»: desde sonido.py → exec(open(A + "/sonido_ab.py").read()). Da kw(), Z[], TA/TB/TQ y FINAL (golpes de A y B, cuenta atrás y tecleo del comentario).
F = PL["frases"]; Z = [t - .06 for t in TT]; IA = next(i for i, f in enumerate(F) if f["f"].startswith("*A*")); TA, TB, TQ = Z[IA], Z[IA + 1], Z[IA + 2]
def kw(i, s, dt=-.1): return next(TT[i] + w[1] + dt for w in F[i]["w"] if w[0].lower().strip("¿¡*\"'.,…").startswith(s))
FINAL = [(TA - .12, "whoosh2", .3), (TA + .12, "golpe", .5), (TB - .12, "whoosh2", .3), (TB + .12, "golpe", .5), (TQ - .1, "whoosh", .25), (TQ + .3, "golpe", .3), (TQ + .46, "golpe", .3), (TQ + .6, "teclas", .3)] + [(TQ + 1.0 + k, "latido", .4) for k in range(int(D - TQ - 1))] + [(D - 1.1, "ding", .35)]
def cortes(*ts, v=.13): return [(t - .1, ("whoosh", "whoosh2")[k % 2], v) for k, t in enumerate(ts)]
