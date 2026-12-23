exec(open(A + "/sonido_ab.py").read())
PAR = kw(0, "para", -.1); NOO = kw(1, "no", -.15); VAH = kw(3, "vaho", -.1); ESC = kw(3, "escribe", .2); GOL = kw(5, "golpea", -.1); ESA = kw(6, "esa", -.3); GIR = kw(8, "empieza", -.15)
EFECTOS = FINAL + cortes(Z[2], Z[4], Z[5]) + [(.1, "piezas", .12), (PAR, "golpe", .45), (PAR + .05, "silencio", .4), (NOO, "latido", .6), (VAH, "aire", .3), (ESC, "vaho", .55), (kw(3, "salgas", -.1), "golpe", .5), (Z[4] - .5, "toctoc", .4), (GOL, "cristal", .85), (GOL + .05, "golpe", .5), (Z[6], "vaho", .5), (ESA + .5, "golpe", .55), (Z[7] - .3, "toctoc", .35), (GIR, "pomo", .8), (GIR + .2, "latido", .5), (TA + .35, "crujido", .5), (TB + .35, "vaho", .3)]
AMBIENTES = [(0, PAR, "ventilador", .1)]
MUSICA = [(0, PAR, "lofi-1", .24), (PAR, Z[3], "misterio-1", .28), (Z[3], Z[7], "misterio-2", .3), (Z[7], D, "tension-1", .32)]
