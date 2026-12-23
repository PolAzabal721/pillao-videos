exec(open(A + "/sonido_ab.py").read())
TIR = kw(0, "niño", -.05); DEN = kw(5, "chica", -.2); CIE = kw(7, "cierran", -.2)
EFECTOS = FINAL + cortes(Z[2], Z[3], Z[4]) + [(TIR, "sobre", .3), (Z[1] + .05, "golpe", .4), (Z[1] + .5, "latido", .5), (Z[3] + .1, "brillo", .3), (Z[4] + .2, "pagina", .4), (kw(4, "él"), "brillo", .4), (Z[5] - .2, "bus", .65), (DEN, "brillo", .45), (kw(6, "pierdes"), "golpe", .4), (kw(6, "pierdes") + .1, "silencio", .4), (Z[7], "reloj", .5), (CIE, "bus", .3), (TA + .3, "brillo", .45), (TB + 1.6, "magia", .4), (TB + 2.0, "triste", .3)]
AMBIENTES = [(0, TA, "lluvia", .3), (TB, D, "lluvia", .3)]
MUSICA = [(0, Z[1], "noche-1", .26), (Z[1], Z[4], "misterio-1", .24), (Z[4], Z[7], "calma-1", .3), (Z[7], TA, "tension-1", .28), (TA, TQ, "calma-1", .32), (TQ, D, "tension-1", .28)]
