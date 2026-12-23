exec(open(A + "/sonido_ab.py").read())
LLA = kw(0, "llaman", -.25); TRA = kw(1, "fuera", -.2); NOM = kw(1, "nombre", -.5); VOL = kw(5, "volviste", -.15); ABA = kw(5, "hace", -.05)
EFECTOS = FINAL + cortes(Z[3], Z[7]) + [(LLA, "toctoc", .95), (LLA + .75, "latido", .5), (Z[1], "encender", .35), (Z[1] + .3, "tecla", .4), (TRA, "golpe", .4), (NOM, "golpe", .5), (Z[2] - .15, "radio", .4), (Z[3], "latido", .6), (Z[4], "telefono", .3), (Z[5] - .2, "radio", .4), (VOL, "golpe", .4), (ABA, "golpe", .55), (ABA + .1, "silencio", .45), (Z[6], "latido", .6), (Z[7] + .1, "fallo", .35), (Z[7] + .9, "aire", .4), (TA + .3, "puerta", .4), (TA + .4, "aire", .35), (TB + .1, "cohete", .5)]
AMBIENTES = [(0, Z[5], "nave", .3), (LLA + .75, Z[2], "alarmanave", .12), (Z[5], Z[6], "oficina", .18), (Z[6], D, "nave", .3)]
MUSICA = [(0, LLA, "synth-2", .22), (LLA, Z[3], "misterio-1", .28), (Z[3], Z[6], "tension-1", .26), (Z[6], TA, "misterio-2", .28), (TA, TQ, "tension-1", .3), (TQ, D, "tension-1", .32)]
