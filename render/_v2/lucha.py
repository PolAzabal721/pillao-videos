# Piezas de pelea (24-dic): posturas de espada, estelas, volteretas, vuelos por los aires, agua y armaduras. Se carga después de decorados.py y sets.py.
from mathutils import Matrix, Euler
POSE.update({
 "guardia": dict(bi=(56, 10, 44), bd=(30, 30, 96), pi=(20, 26), pd=(-14, 20), tr=(8, 0, 16), ca=(-4, 0, -12)),
 "taj_alto": dict(bi=(20, 50, 40), bd=(158, 18, 30), pi=(26, 20), pd=(-22, 14), tr=(-12, 0, -26), ca=(4, 0, 18)),
 "taj_baja": dict(bi=(-20, 40, 20), bd=(44, -34, 8), pi=(44, 40), pd=(-26, 22), tr=(24, 0, 34), ca=(-16, 0, -20)),
 "taj_abre": dict(bi=(74, 74, 8), bd=(74, 74, 8), pi=(30, 30), pd=(-20, 16), tr=(4, 0, 0), ca=(-6, 0, 0)),
 "bloquea": dict(bi=(112, -26, 40), bd=(112, -26, 40), pi=(30, 40), pd=(-24, 26), tr=(-10, 0, 0), ca=(-8, 0, 0)),
 "jarras": dict(bi=(-14, 52, 92), bd=(-14, 52, 92), tr=(-4, 0, 0), ca=(-6, 0, 0)),
 "hombro": dict(bi=(-14, 52, 92), bd=(66, 16, 128), tr=(-3, 0, 0), ca=(-4, 0, 6)),
 "bola": dict(bi=(70, -20, 90), bd=(70, -20, 90), pi=(112, 120), pd=(112, 120), tr=(34, 0, 0), ca=(30, 0, 0)),
 "volando": dict(bi=(150, 40, 30), bd=(120, 70, 20), pi=(-20, 50), pd=(40, 20), tr=(-16, 0, 0), ca=(-14, 0, 0)),
 "tumbado": dict(bi=(168, 62, 14), bd=(150, 74, 20), pi=(-6, 10), pd=(-10, 26), tr=(-6, 0, 0), ca=(-66, 0, 0)),
 "olla": dict(bi=(150, 6, 56), bd=(150, 6, 56), tr=(-4, 0, 0), ca=(-2, 0, 0)),
 "barre_i": dict(bi=(60, 40, 40), bd=(84, 80, 6), tr=(6, 0, -48), ca=(0, 0, 30)), "barre_d": dict(bi=(30, 40, 60), bd=(84, -46, 10), tr=(14, 0, 52), ca=(0, 0, -34)),
 "vencida": dict(bi=(30, 60, 20), bd=(30, 60, 20), pi=(70, 110), pd=(70, 110), tr=(18, 0, 0), ca=(24, 0, 0))})
POSE.update({"baston": dict(bi=(-14, 52, 92), bd=(30, 14, 60), tr=(-4, 0, 0), ca=(6, 0, 0)), "pecho": dict(bi=(2, 14, 20), bd=(44, -30, 116), tr=(-5, 0, -6), ca=(-6, 0, 4)), "coge_olla": dict(bi=(46, -14, 58), bd=(46, -14, 58), tr=(4, 0, 0), ca=(12, 0, 0)), "caida": dict(bi=(60, 80, 10), bd=(70, 74, 14), pi=(24, 10), pd=(6, 24), tr=(-10, 0, 0), ca=(-10, 0, 0))})
def suelas(q, m):   # suela de otro color (descalzo, botas…)
    def r(o): return [o] + [y for h in o.children for y in r(h)]
    for o in r(q.raiz):
        if o.type == "MESH" and o.data.materials and o.data.materials[0].name.startswith(("('#f3f1ea'", "('#c9ccd6'")): cambia(o, m)
def apunta(q, t, claves):   # muñeca: 0 = espada perpendicular al antebrazo; 80 = sigue la línea del brazo
    a = pista([(-9, 0, 0)] + claves, t)
    for v in q.esp: v.rotation_euler = (R(a), 0, 0)
def cambia(o, m): o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(m)
def luna(R0, ang, w, d, m, p=None, pos=(0, 0, 0), rot=(0, 0, 0), n=28, pun=.02):
    """Media luna sólida en el plano XZ: hojas de arma y estelas de los tajos."""
    k = ("luna", R0, ang, w, d, m.name)
    if k not in MALLA:
        V, F = [], []
        for i in range(n + 1):
            a = R(-ang / 2 + ang * i / n); q = max(pun, w * math.sin(math.pi * i / n) ** .8)
            for r, y in ((R0, -d / 2), (R0 - q, -d / 2), (R0 - q, d / 2), (R0, d / 2)): V.append((math.sin(a) * r, y, math.cos(a) * r))
        for i in range(n):
            b = i * 4
            for j in range(4): F.append((b + j, b + (j + 1) % 4, b + 4 + (j + 1) % 4, b + 4 + j))
        F += [(3, 2, 1, 0), (n * 4, n * 4 + 1, n * 4 + 2, n * 4 + 3)]; me = bpy.data.meshes.new("luna"); me.from_pydata(V, [], F); me.materials.append(m); me.update(); MALLA[k] = me
    return enlaza(bpy.data.objects.new("luna", MALLA[k]), p, pos, rot)
def tajo(g, col="#9ff4ff", R0=2.2, ang=170, w=.42, em=7):
    """Estela de un tajo. f(t, t0, pos, rot, s, dur): barre girando sobre su eje y desaparece afinándose."""
    v = vac((0, 0, -60), g); a = vac((0, 0, 0), v); luna(R0, ang, w, .05, mat(col, .3, 0, em), a); luna(R0 - .1, ang * .8, w * .45, .07, mat("#ffffff", .3, 0, em * 1.4), a)
    def f(t, t0, pos, rot=(0, 0, 0), s=1.0, dur=.24, giro=130):
        u = (t - t0) / dur
        if not 0 <= u < 1: return False
        v.location = pos; v.rotation_euler = tuple(R(x) for x in rot); e = out(u); a.rotation_euler = (0, R(giro * (e - .5)), 0); k = s * (.72 + .36 * e); a.scale = (k, k * (1 - u), k * (1 if u < .55 else 1 - .25 * (u - .55) / .45)); return True
    def g_(t, golpes):
        if not any([f(t, *q) for q in golpes]): v.location = (0, 0, -60)
    return g_
def espada(p, L=2.3, col="#eef6ff", filo="#9ff4ff", puno="#2a2036"):
    """Espada larga: la hoja apunta a −Y de la mano (hacia arriba con el antebrazo levantado)."""
    v = vac((0, -.02, -.06), p); m = mat(col, .12, .95); caja((.1, .78, .13), (0, .06, 0), mat(puno, .6), v, .04); [caja((.12, .07, .15), (0, .3 - k * .16, 0), mat("#d8b04a", .3, .8), v, .02) for k in range(4)]; cil(.2, .06, (0, -.36, 0), mat("#d8b04a", .25, .9), v, (90, 0, 0)); q = vac((0, -.4, 0), v)
    for k in range(4): caja((.045, L / 4 + .03, .17 - .012 * k), (0, -L / 8, 0), m, q, .015); caja((.03, L / 4 + .02, .03), (0, -L / 8, -.085 + .006 * k), mat(filo, .3, 0, 1.6), q, .01); q = vac((0, -L / 4, 0), q, (3.2, 0, 0))
    caja((.04, .3, .1), (0, -.08, .01), m, q, .02, (12, 0, 0)); return v
def olla(p, col="#ff6a3d", s=1.0):
    """Olla de cocina esmaltada, puesta del revés como un casco. Devuelve el vacío para moverla."""
    v = vac((0, .02, 1.12), p); v.scale = (s,) * 3; m = mat(col, .18); n = mat("#231c30", .35); cil(1.0, .92, (0, 0, .46), m, v, v=48, bev=.12); cil(1.045, .1, (0, 0, .03), n, v, v=48, bev=.04); cil(.8, .07, (0, 0, .94), mat("#ffb08a", .25), v, v=48, bev=.03); cil(.52, .05, (0, 0, .975), m, v, v=40, bev=.02)
    for x in (-1, 1): caja((.3, .12, .12), (x * 1.12, .24, .52), n, v, .05); caja((.3, .12, .12), (x * 1.12, -.24, .52), n, v, .05); caja((.13, .6, .13), (x * 1.28, 0, .52), n, v, .06)
    [bola(.035, (math.cos(a) * 1.0, math.sin(a) * 1.0, z), mat("#ffe6d6", .4), v, (1, 1, 1)) for a, z in ((-2.3, .3), (-1.9, .7), (-1.3, .42), (-.8, .66), (-1.1, .2), (-2.6, .62), (-.5, .3), (-1.6, .2))]; return v
def desnuda(q, m, ropa, pant):
    """Quita la camiseta y los pantalones: piel en tronco, brazos y piernas; deja calzoncillos."""
    def r(o): return [o] + [y for h in o.children for y in r(h)]
    for o in r(q.raiz):
        if o.type == "MESH" and o.data.materials and o.data.materials[0].name.startswith(str(("tela", ropa))[:-1]): cambia(o, m)
    for l in ("i", "d"):
        for v in q.pi[l]: [cambia(o, m) for o in v.children if o.type == "MESH" and o.data.materials[0].name.startswith(str(("tela", pant))[:-1])]
def heroe(g, pos=(0, 0, 0), giro=0, esc=1.0, con_olla=True, armas=True, armadura=False):
    """El de la olla: calzoncillos con lunares, descalzo, dos espadas. armadura=True le añade casco, peto, hombreras y botas (q.arm) para quitárselos."""
    TIPO["olla"] = dict(ropa="#f0c096", ropa2="#f0c096", pant="#fdfdfd", pelo="#4a2d1a", piel="#f2c79b", zap="#f2c79b", corte="corto"); q = Pj("olla", g, pos, giro, esc); pi = mat("#f2c79b", .5); desnuda(q, pi, "#f0c096", "#fdfdfd"); suelas(q, mat("#e0ab80", .6)); ro = mat("#ff4d5e", .5); bl = tela("#fdfdfd", .72, 34)
    caja((1.2, .78, .12), (0, 0, .24), ro, q.cad, .04); [bola(.06, (x, -.365, z), ro, q.cad, (1, .25, 1)) for x, z in ((-.42, .12), (-.14, .02), (.14, .13), (.42, .02), (-.3, -.06), (.3, -.07))]
    for l in ("i", "d"): caja((.55, .59, .3), (0, 0, -.12), bl, q.pi[l][0], .1); caja((.57, .61, .06), (0, 0, -.26), ro, q.pi[l][0], .02)
    bola(.035, (0, -.40, .38), mat("#c98a62", .6), q.tr, (1, .4, 1)); [caja((.34, .03, .03), (x * .24, -.405, .80), mat("#d9a679", .6), q.tr, .012, (0, x * 8, 0)) for x in (-1, 1)]
    q.olla = olla(q.cab) if con_olla else None; q.esp = [espada(q.mano["i"], filo="#ffd27a"), espada(q.mano["d"])] if armas else []; q.arm = {}
    if armadura:
        me, me2, az = mat("#8c9ab8", .28, .85), mat("#5d6a8c", .3, .85), mat("#3f6fe0", .5); a = vac((0, 0, 0), q.cab); caja((1.6, 1.42, .56), (0, .02, 1.28), me, a, .2); [caja((.2, 1.2, .9), (x * .76, .08, .72), me, a, .08) for x in (-1, 1)]; caja((1.5, .2, 1.1), (0, .68, .78), me, a, .08); caja((.2, .1, .5), (0, -.7, 1.02), me2, a, .04); [caja((.16, .5, .34 - .03 * k), (0, .5 - .3 * k, 1.74 + .1 * math.sin(k)), az, a, .07) for k in range(4)]; q.arm["casco"] = a
        b = vac((0, 0, 0), q.tr); caja((1.4, .98, 1.0), (0, 0, .74), me, b, .2); caja((.5, .1, .6), (0, -.5, .76), me2, b, .05, (0, 45, 0)); caja((1.44, 1.02, .14), (0, 0, .26), me2, b, .05); q.arm["peto"] = b; q.arm["br"] = vac((0, 0, 0), q.tr)
        for l in ("i", "d"): c = vac((0, 0, 0), q.b[l][0]); caja((.62, .64, .4), (0, 0, .02), me, c, .16); q.arm["h" + l] = c; c = vac((0, 0, 0), q.pi[l][1]); caja((.6, .66, .5), (0, -.02, -.22), me, c, .12); caja((.6, .94, .3), (0, -.13, -.45), me2, c, .1); q.arm["b" + l] = c; c = vac((0, 0, 0), q.pi[l][0]); caja((.62, .68, .5), (0, 0, -.24), me2, c, .14); q.arm["m" + l] = c
        q.arm.pop("br")
    return q
def viste(q, piezas):   # deja puestas solo esas piezas de armadura
    for k, v in q.arm.items(): v.scale = (1, 1, 1) if k in piezas else (.0001,) * 3
def gira(q, rot, c=1.7):
    """Gira el muñeco entero (grados XYZ) sobre un punto a la altura c en vez de sobre los pies. Llamar después de pon()."""
    e = q.raiz.scale.x; M_ = Euler([R(a) for a in rot], "XYZ").to_matrix() @ q.raiz.rotation_euler.to_matrix(); ce = Vector((0, 0, c * e)); q.raiz.location = Vector(q.raiz.location) + ce - M_ @ ce; q.raiz.rotation_euler = M_.to_euler()
def voltereta(q, t, t0, d, eje=1, n=1, alto=.55):   # rueda por el suelo hacia delante (eje 0 = X, 1 = Y)
    u = (t - t0) / d
    if not 0 <= u < 1: return
    e = su(u); r = [0, 0, 0]; r[eje] = 360 * n * e; gira(q, r, 1.35); q.raiz.location.z -= alto * math.sin(math.pi * min(1, u * 1.15)) if u < .87 else 0
def vuelo(q, t, t0, d, p0, p1, alto=3.0, vueltas=(1.25, 0, 0), desliza=1.0, c=1.7):
    """Sale despedido de p0, da vueltas y aterriza boca abajo en p1 mirando a cámara; luego resbala. Llamar después de pon()."""
    e = q.raiz.scale.x; u = cl((t - t0) / d); p = mz(p0, p1, u); q.raiz.location = (p[0], p[1], p[2] + 4 * alto * u * (1 - u)); q.raiz.rotation_euler = (0, 0, 0)
    if u < 1: gira(q, [360 * v * u for v in vueltas], c); return
    k = t - t0 - d; s = desliza * out(k / .5); b = .30 * abs(math.sin(k * 11)) * math.exp(-k * 7); q.raiz.rotation_euler = (R(90 + 5 * math.exp(-k * 5) * math.sin(k * 22)), 0, R(4 * math.exp(-k * 4) * math.sin(k * 15))); q.raiz.location = (p1[0], p1[1] - s + c * e * .9, p1[2] + .46 * e + b)
def ondas(g, n=5, col="#ffffff"):   # anillos en el agua
    L = []
    for _ in range(n): bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.02, major_segments=56, minor_segments=6); o = bpy.context.object; o.data.materials.append(mat(col, .3, 0, .9)); [c.objects.unlink(o) for c in o.users_collection]; COL.objects.link(o); o.parent = g; L.append(o)
    def f(t, pisadas, tam=2.4, dur=.9):
        for o in L: o.location = (0, 0, -60)
        for o, (t0, x, y) in zip(L, [p for p in pisadas if 0 <= t - p[0] < dur][-n:]): u = (t - t0) / dur; s = .15 + tam * out(u); o.location = (x, y, .02); o.scale = (s, s, max(.05, 1 - u))
    return f
def salpica(g, n=46, col="#dff2ff", r=.09):   # gotas en parábola
    L = [(bola(r, (0, 0, -60), mat(col, .1, 0, .7), g), rn.uniform(0, 6.283), rn.uniform(.35, 1), rn.uniform(.55, 1.1), rn.uniform(.6, 1.7)) for _ in range(n)]
    def f(t, golpes, dur=1.0):   # golpes: (t0, pos, tam)
        a = next(((t - q[0], q) for q in reversed(golpes) if 0 <= t - q[0] < dur), None)
        for o, h, v, w, s in L:
            if not a: o.location.z = -60; continue
            k, (_, p, m) = a; z = p[2] + 6.4 * w * m ** .5 * k - 9 * k * k; o.location = (p[0] + math.cos(h) * v * m * 2.2 * k, p[1] + math.sin(h) * v * m * 2.2 * k, z if z > 0 else -60); o.scale = (s,) * 3
    return f
def soldado(g, pos=(0, 0, 0), giro=0, col="#3f6fe0", s=1.0, arma=True):   # figurante con armadura (barato: para multitudes)
    v = vac(pos, g, (0, 0, giro)); v.scale = (s,) * 3; me, os_ = mat("#8c9ab8", .3, .8), mat("#1a1626", .5); caja((1.2, .8, 1.15), (0, 0, 1.75), me, v, .2); caja((1.24, .84, .4), (0, 0, 1.22), mat(col, .7), v, .1); [caja((.44, .5, 1.0), (x, 0, .5), os_, v, .12) for x in (-.3, .3)]; caja((1.2, 1.1, 1.1), (0, 0, 2.95), me, v, .32); caja((.86, .1, .2), (0, -.54, 2.98), os_, v, .05); [bola(.07, (x, -.6, 2.98), mat("#ffe9a0", .3, 0, 5), v) for x in (-.2, .2)]; caja((.16, .9, .4), (0, .1, 3.6), mat(col, .6), v, .08); br = []
    for x in (-1, 1): b = vac((x * .76, 0, 2.2), v); caja((.38, .42, 1.1), (0, 0, -.45), me, b, .14); br.append(b)
    if arma: caja((.08, .08, 2.0), (0, -.1, -1.9), mat("#eef6ff", .15, .9), br[1], .02)
    return v, br
def anima_sold(t, L, modo="celebra"):   # L: [(v, br, pos, fase)]
    for v, br, p, f in L:
        if modo == "celebra": k = abs(math.sin(t * 5.2 + f)); v.location = (p[0], p[1], p[2] + .5 * k); br[0].rotation_euler = (R(-160 - 18 * k), R(12), 0); br[1].rotation_euler = (R(-165 + 14 * k), R(-10), 0)
        else: k = math.sin(t * 14 + f); v.location = (p[0], p[1], p[2] + .14 * abs(k)); br[0].rotation_euler = (R(40 * k), 0, 0); br[1].rotation_euler = (R(-120 + 12 * k), 0, 0); v.rotation_euler.y = R(5 * k)
