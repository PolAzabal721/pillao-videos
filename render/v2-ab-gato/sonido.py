exec(open(A + "/sonido_ab.py").read())
EFECTOS = FINAL + cortes(Z[1], Z[4], Z[6]) + [(Z[1] - .45, "latido", .5), (Z[1] - .05, "golpe", .4), (Z[2], "sobre", .3), (Z[3] - .05, "maullido", .7), (Z[4], "brillo", .3), (Z[5] + .1, "ding", .35), (kw(5, "solo"), "golpe", .5), (kw(6, "no"), "latido", .5), (Z[7], "silencio", .4), (kw(7, "parpadea"), "latido", .55), (kw(7, "tocado"), "golpe", .4), (Z[8] - .05, "latido", .6), (TA + .4, "copas", .2), (TB + .5, "maullido", .5)]
AMBIENTES = [(0, Z[4], "noche", .3)]
MUSICA = [(0, Z[4], "misterio-1", .26), (Z[4], kw(5, "solo"), "alegre-2", .24), (kw(5, "solo"), Z[7], "misterio-2", .26), (Z[7], TA, "tension-1", .28), (TA, TB, "misterio-2", .28), (TB, TQ, "alegre-1", .24), (TQ, D, "tension-1", .3)]
