exec(open(A + "/sonido_ab.py").read())
BOT = kw(0, "botón", -.15); PUL = kw(1, "pulsa", .05); D1, D2, D3 = kw(2, "seis", 0), kw(2, "siete", 0), kw(2, "ocho", 0)
EFECTOS = FINAL + cortes(Z[4], Z[5], Z[6], Z[7]) + [(BOT, "golpe", .5), (BOT + .05, "latido", .5), (PUL, "tecla", .7), (PUL + .05, "encender", .4), (D1, "ding", .3), (D2, "ding", .34), (D3, "ding", .38), (Z[3] - .35, "campana", .7), (Z[3] + .1, "puerta", .3), (Z[4] + .2, "latido", .4), (Z[5] - .1, "golpe", .35), (kw(5, "cuarenta"), "latido", .6), (Z[7] + .5, "puerta", .22), (Z[8], "encender", .3), (Z[8] + .2, "ascensor", .4), (TA + .4, "brillo", .3), (TB + .3, "campana", .3)]
AMBIENTES = [(0, Z[3], "ascensor", .16), (PUL, Z[3], "ascensor", .34), (Z[3], TA, "silencio", .3)]
MUSICA = [(0, BOT, "lofi-1", .24), (BOT, Z[3], "misterio-1", .26), (Z[3], Z[8], "misterio-2", .28), (Z[8], D, "tension-1", .3)]
