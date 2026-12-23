exec(open(A + "/sonido_ab.py").read())
YA = kw(0, "ya", -.12); ULT = kw(2, "última", -.2); DIE = kw(2, "diez", -.12); VAC = kw(4, "vacías", -.3); DEL = kw(6, "delante", -.1); NOL = kw(2, "no", -.1)
EFECTOS = FINAL + cortes(Z[1], Z[2]) + [(.25, "pagina", .5), (YA, "golpe", .4), (DIE, "sello", .55), (ULT, "whoosh2", .2), (NOL, "golpe", .5), (NOL + .1, "silencio", .45), (Z[4], "latido", .45), (Z[4] + .8, "latido", .5), (VAC, "golpe", .6), (VAC + .05, "encender", .3), (Z[5] - .05, "campana", .3), (Z[6] - .15, "pasos", .95), (DEL, "latido", .6), (DEL + .8, "latido", .65), (DEL + 1.5, "latido", .7), (TA + .5, "pagina", .5), (TB + .2, "subida", .4), (TB + 1.4, "golpe", .5)]
AMBIENTES = [(0, YA, "oficina", .16), (Z[3], TA, "tictac", .5), (TQ, D, "tictac", .4)]
MUSICA = [(0, YA, "lofi-1", .22), (YA, Z[3], "misterio-1", .26), (Z[4], Z[6], "misterio-2", .24), (Z[6], D, "tension-1", .3)]
