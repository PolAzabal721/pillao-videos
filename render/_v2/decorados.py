# Piezas comunes a todos los vídeos v2 (se ejecuta dentro de motor.py desde escenas.py).
rn = random.Random(7); FR = PLAN["frases"]; TT = [f["t0"] for f in FR]; FIN = PLAN["dur"]
def pal(i, n):   # momento en que se dice la palabra n (0…) de la frase i
    return TT[i] + FR[i]["w"][n][1]
def dentro(t, a, b): return a <= t < b
def ver(o, si):
    """Esconde moviéndolo lejos (hide_render lo gestiona el motor por decorado)."""
    if "y0" not in o: o["y0"] = o.location.z
    o.location.z = o["y0"] if si else -60
def cuarto(g, ancho, fondo, alto, suelo, pared, rep=(2, 2), zoc="#f1ead8"):
    me = plano(ancho, fondo, (0, 0, 0), suelo, g, (0, 0, 0)); caja((ancho, .3, alto), (0, fondo / 2 + .15, alto / 2), mat("#20233f"), g, 0)
    plano(ancho, alto, (0, fondo / 2 - .01, alto / 2), pared, g)
    for x in (-1, 1): plano(fondo, alto, (x * ancho / 2, 0, alto / 2), pared, g, (90, 0, -90 * x))
    # Prolongación que solo ve la cámara (no da sombra ni cambia la luz): así nunca se ve dónde acaban el suelo o las paredes
    pro = [plano(ancho, fondo, (i * ancho, -j * fondo, -.004 * bool(i)), suelo, g, (0, 0, 0)) for j in (0, 1, 2) for i in (-1, 0, 1) if j]
    pro += [plano(ancho, alto, (0, fondo / 2 - .01, alto * 1.5), pared, g)] + [plano(fondo, alto, (x * ancho / 2, 0, alto * 1.5), pared, g, (90, 0, -90 * x)) for x in (-1, 1)]
    for o in pro: o.visible_diffuse = o.visible_glossy = o.visible_shadow = o.visible_transmission = False
    caja((ancho, .12, .36), (0, fondo / 2 - .06, .18), mat(zoc, .5), g, .03); [caja((.12, fondo, .36), (x * (ancho / 2 - .06), 0, .18), mat(zoc, .5), g, .03) for x in (-1, 1)]
def ventana(g, x, y, z, w, h, img, em, marco="#f4efe2"):
    plano(w, h, (x, y, z), matimg(img, .4, em), g); m = mat(marco, .45)
    for dx in (-w / 2, 0, w / 2): caja((.16 if dx else .09, .22, h + .2), (x + dx, y - .08, z), m, g, .03)
    for dz in (-h / 2, h / 2): caja((w + .3, .26, .18), (x, y - .1, z + dz), m, g, .03)
    caja((w + .6, .5, .12), (x, y - .22, z - h / 2 - .1), m, g, .04)
def monitor(p, pos, imgs, giro=0, s=1.0, crt=True, em=1.7):
    """Monitor antiguo con varias pantallas posibles: devuelve {nombre: plano}."""
    v = vac(pos, p, (0, 0, giro)); v.scale = (s,) * 3; b = mat("#cfc6b0", .5) if crt else mat("#16171d", .35)
    caja((1.75, .5, 1.42), (0, .1, 1.0), b, v, .12)
    if crt: caja((1.3, .8, 1.05), (0, .62, 1.0), b, v, .2)
    caja((1.5, .06, 1.16), (0, -.14, 1.02), mat("#0c0d12", .3), v, .05); cil(.12, .3, (0, .3, .2), b, v); caja((.9, .7, .1), (0, .25, .05), b, v, .04); bola(.03, (.7, -.17, .4), mat("#4dff88", .3, 0, 6), v)
    return {n: plano(1.38, 1.035, (0, -.175 - .001 * k, 1.02), matimg(n, .3, em), v) for k, n in enumerate(imgs)}
def elige(ps, n):
    for k, o in ps.items():
        if "x0" not in o: o["x0"] = o.location.y
        o.location.y = o["x0"] if k == n else 5
def teclado(p, pos, giro=0):
    v = vac(pos, p, (0, 0, giro)); caja((1.2, .44, .07), (0, 0, 0), mat("#d9d2c0", .5), v, .03)
    for f in range(4):
        for c in range(12): caja((.075, .075, .05), (-.5 + c * .091, -.14 + f * .093, .05), mat("#fbf8ee" if (c + f) % 7 else "#ff8a5c", .5), v, .015, seg=1)
def telefono(p, pos): v = vac(pos, p); caja((.6, .5, .18), (0, 0, .1), mat("#c4303a", .25), v, .08); caja((.72, .18, .14), (0, .04, .28), mat("#c4303a", .25), v, .07); return v
def auricular(pj, color="#c4303a"):
    v = vac((.86, -.12, .56), pj.cab, (-22, 0, 0)); caja((.16, .17, .98), (.04, 0, 0), mat(color, .25), v, .07); [caja((.24, .26, .24), (-.03, 0, z), mat(color, .25), v, .09) for z in (-.44, .44)]; return v
def disco(p, pos, rot=(90, 0, 0), r=.42): v = vac(pos, p); cil(r, .035, (0, 0, 0), mat("#d8ecff", .08, 1), v, rot, bev=.01); cil(r * .3, .05, (0, 0, 0), mat("#ffd23f", .3, 0, 2.5), v, rot, bev=.01); return v
def lampara(p, pos, color="#ffb866", e=120): v = vac(pos, p); cil(.22, .06, (0, 0, .03), mat("#2b2d3a", .3), v); cil(.035, .8, (0, 0, .42), mat("#c9a24a", .2, 1), v, bev=0); cil(.42, .42, (0, 0, .95), mat("#ffd9a0", .6, 0, 2.2), v, r2=.24); luz("POINT", (0, 0, .75), e, color, .2, v); return v
def planta(p, pos, s=1):
    v = vac(pos, p); v.scale = (s,) * 3; cil(.36, .6, (0, 0, .3), mat("#d9734a", .6), v, r2=.44)
    for k in range(11): a = k * 2.4; caja((.22, .06, 1.0 + .3 * (k % 3)), (math.cos(a) * .26, math.sin(a) * .26, 1.0), mat(["#3f9d5a", "#58b86c", "#2f8049"][k % 3], .5), v, .03, (math.sin(a) * 32, -math.cos(a) * -32, 0))
def libros(p, pos, n=9, w=.16):
    x = 0
    for k in range(n): h = .5 + .25 * rn.random(); a = w * (.7 + .8 * rn.random()); caja((a, .46, h), (pos[0] + x, pos[1], pos[2] + h / 2), mat(rn.choice(["#e85d4a", "#f2b43c", "#3fa796", "#5b6ee1", "#efe6d2", "#a458b8", "#2d3250"]), .6), p, .02); x += a + .015
def silla(p, pos, giro, c="#e23b45"):
    v = vac(pos, p, (0, 0, giro)); caja((1.2, 1.1, .22), (0, 0, 1.02), mat(c, .6), v, .1); caja((1.1, .24, 1.5), (0, .56, 1.86), mat(c, .6), v, .11); cil(.08, .8, (0, 0, .55), mat("#23252f", .3, .6), v); [caja((.6, .12, .1), (math.cos(k * 1.257) * .32, math.sin(k * 1.257) * .32, .12), mat("#23252f", .4), v, .04, (0, 0, k * 72)) for k in range(5)]; return v

DECORADOS = {}
def cam(p0, p1, m0, m1, l0, l1=None, fs=2.4, ease=su): return lambda u, t: (mz(p0, p1, ease(u)), mz(m0, m1, ease(u)), mz(float(l0), float(l1 or l0), ease(u)), (Vector(mz(m0, m1, ease(u))) - Vector(mz(p0, p1, ease(u)))).length, fs)
