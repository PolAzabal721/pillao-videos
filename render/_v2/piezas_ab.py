# Piezas de los «¿A o B?» (23-dic). Se carga después de decorados.py y sets.py.
IA = next((i for i, f in enumerate(FR) if f["f"].startswith("*A*")), None)
if IA is not None: TA, TB, TQ = CORTE(IA), CORTE(IA + 1), CORTE(IA + 2)   # opción A, opción B y pregunta final
TE, CO_ = "#1ec8a0", "#ff545c"
_FU = None
def letra(txt, tam, m, p, pos=(0, 0, 0), prof=.22, bis=.05):   # letras en 3D con canto redondo, mirando a -Y
    global _FU
    if _FU is None: _FU = bpy.data.fonts.load(os.path.join(P, "..", "_v2", "bricolage.ttf"))
    c = bpy.data.curves.new("t", "FONT"); c.body = txt; c.font = _FU; c.size = tam; c.extrude = prof * tam * .5; c.bevel_depth = bis * tam * .5; c.bevel_resolution = 3; c.align_x = c.align_y = "CENTER"; o = bpy.data.objects.new("t", c); COL.objects.link(o)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m)
    for f in me.polygons: f.use_smooth = True
    return enlaza(bpy.data.objects.new("t", me), p, pos, (90, 0, 0))
def letrasAB(g, tam=2.6):   # A y B gigantes que caen y rebotan. f(t, tA, tB, fin, posA, posB, foco)
    v = [vac((0, 0, -60), g) for _ in "AB"]; [letra(L, tam, mat(c, .22, 0, .28), q) for L, c, q in zip("AB", (TE, CO_), v)]; lz = [luz("POINT", (0, -1.2, 0), 60, c, .6, q) for c, q in zip((TE, CO_), v)]
    def f(t, tA, tB, fin, pA, pB, foco=None):
        for i, (q, t0, p0) in enumerate(zip(v, (tA, tB), (pA, pB))):
            if not t0 <= t < fin: q.location = (0, 0, -60); continue
            k = t - t0; u = cl(k / .3); z = p0[2] + 7 * (1 - u * u) + (.5 * abs(math.sin((k - .3) * 9)) * math.exp(-(k - .3) * 5) if u >= 1 else 0); s = 1.0
            sq = 1 - .22 * math.exp(-(k - .3) * 9) * math.cos((k - .3) * 22) if u >= 1 else 1.08
            if foco: w = .5 + .5 * math.sin((t - foco) * 5.2 + i * math.pi); s = 1 + .10 * w * cl((t - foco) * 3)
            q.location = (p0[0], p0[1], z + .05 * math.sin(k * 2.4 + i)); q.scale = (s * (2 - sq), s, s * sq); q.rotation_euler = (0, R(3 * math.sin(k * 1.9 + i)), R((10 if i == 0 else -10) + 5 * math.sin(k * 1.5 + i)))
    return f
def duda(pj, t0=None, x=1.0):   # el protagonista mira a la A y a la B sin decidirse
    t0 = TQ if t0 is None else t0; pj.poses += [(t0, "explica", .2), (t0 + 1.0, "ofrece", .25), (t0 + 2.0, "explica", .25), (t0 + 3.0, "manos_arriba", .25)]; pj.emos += [(t0, "nervio", .12)]; pj.mira += [(t0, (-x, .25), .2)] + [(t0 + .75 + k * .75, ((x if k % 2 == 0 else -x), .25), .22) for k in range(7)]
def puerta(g, pos, w=2.2, h=4.4, col="#8a5534", giro=0, marco="#f1ead8", luzdetras=None):   # f(grados) abre; f.pomo gira el pomo
    v = vac(pos, g, (0, 0, giro)); m = mat(marco, .5); [caja((.24, .4, h + .2), (x * (w / 2 + .12), 0, h / 2 + .1), m, v, .04) for x in (-1, 1)]; caja((w + .5, .4, .24), (0, 0, h + .2), m, v, .04)
    if luzdetras: plano(w, h, (0, .14, h / 2), mat(luzdetras, .9, 0, 1.4), v)
    b = vac((-w / 2, 0, 0), v); caja((w, .16, h), (w / 2, 0, h / 2), mat(col, .5), b, .04); [caja((w * .66, .05, h * .36), (w / 2, -.09, z), mat(col, .35), b, .03) for z in (h * .27, h * .72)]; po = vac((w - .24, -.2, h * .46), b); bola(.12, (0, 0, 0), mat("#ffd23f", .15, .9), po); caja((.34, .07, .08), (-.1, -.06, 0), mat("#ffd23f", .15, .9), po, .03); caja((.2, .05, .4), (w - .24, -.1, h * .46), mat("#d9a830", .2, .9), b, .02)
    def f(a=0, pomo=0): b.rotation_euler = (0, 0, R(-a)); po.rotation_euler = (0, R(pomo), 0)
    f.v = v; f.hoja = b; return f
def sofa(g, pos, giro=0, c="#3a6fd8", w=3.6):
    v = vac(pos, g, (0, 0, giro)); m = tela(c, .8, 14); caja((w, 1.5, .62), (0, 0, .62), m, v, .2); caja((w, .5, 1.5), (0, .72, 1.35), m, v, .2); [caja((.5, 1.6, 1.15), (x * (w / 2 + .12), 0, .8), m, v, .18) for x in (-1, 1)]; [caja((w / 2 - .06, 1.2, .3), (x * w / 4, -.1, 1.0), m, v, .13) for x in (-1, 1)]; [cil(.09, .32, (x * (w / 2 - .1), y, .16), mat("#5a3420", .4), v) for x in (-1, 1) for y in (-.5, .6)]; return v
def tele(g, pos, imgs, w=4.2, giro=0, em=1.5, mueble=True):
    h = w * .5625; v = vac(pos, g, (0, 0, giro)); caja((w + .2, .16, h + .2), (0, .1, 0), mat("#101117", .25), v, .05); d = {n: plano(w, h, (0, -.0 - .002 * k, 0), matimg(n, .25, em), v) for k, n in enumerate(imgs)}
    if mueble: caja((w * 1.1, 1.0, .9), (0, .1, -h / 2 - .75), mat("#6b4428", .5), v, .06); caja((.7, .4, .12), (0, .1, -h / 2 - .2), mat("#101117", .3), v, .03)
    d["v"] = v; return d
def pon_tele(d, n): elige({k: o for k, o in d.items() if k != "v"}, n)
def mando(p, pos, rot=(0, 0, 0), c="#f2f3f7", s=1.0):
    v = vac(pos, p, rot); v.scale = (s,) * 3; m = mat(c, .35); caja((.86, .34, .3), (0, 0, 0), m, v, .12); [caja((.28, .36, .44), (x * .36, .02, -.12), m, v, .12, (0, x * -14, 0)) for x in (-1, 1)]; [bola(.075, (x, -.17, .02), mat("#2b2d3a", .4), v) for x in (-.13, .13)]; caja((.2, .05, .06), (-.3, -.17, .08), mat("#2b2d3a", .4), v, .02); caja((.06, .05, .2), (-.3, -.17, .08), mat("#2b2d3a", .4), v, .02); [bola(.035, (.3 + a * .07, -.17, .08 + b * .07), mat(c2, .3, 0, 1.2), v) for a, b, c2 in ((1, 0, "#ff5a5a"), (-1, 0, "#4fa8ff"), (0, 1, "#ffd23f"), (0, -1, "#4dd98a"))]; return v
def fajo(p, pos, rot=(0, 0, 0), s=1.0):
    v = vac(pos, p, rot); v.scale = (s,) * 3; caja((.8, .42, .2), (0, 0, 0), mat("#5fbf7a", .7), v, .02); caja((.18, .43, .21), (0, 0, 0), mat("#fff4d6", .6), v, .01); return v
def billete(g): return caja((.56, .28, .014), (0, 0, -60), mat("#6fce8a", .65), g, .004, seg=1)
def maletin(g, pos, s=1.0):   # f(grados) lo abre; lleno de fajos
    v = vac(pos, g); v.scale = (s,) * 3; m = mat("#2b2320", .35); caja((2.0, 1.3, .36), (0, 0, .18), m, v, .07); [fajo(v, (x * .62 - .62, y * .44 - .22, .42), (0, 0, 90 * 0)) for x in range(3) for y in range(2)]; b = vac((0, .62, .36), v); caja((2.0, 1.3, .16), (0, -.62, .08), m, b, .06); caja((.6, .1, .14), (0, -1.33, .06), mat("#d9a830", .2, .9), b, .04); [caja((.16, .06, .16), (x, -1.29, -.02), mat("#d9a830", .2, .9), b, .02) for x in (-.6, .6)]; lz = luz("POINT", (0, -.1, 1.1), 0, "#ffe08a", .4, v)
    def f(a): b.rotation_euler = (R(-a), 0, 0); lz.data.energy = 60 * cl(a / 80)
    f.v = v; return f
def boton(g, pos, s=1.0):   # caja con botón rojo. f(u) u=0..1 pulsado
    v = vac(pos, g); v.scale = (s,) * 3; caja((1.3, 1.1, .5), (0, 0, .25), mat("#2b2d3a", .35), v, .1); [caja((1.34, .1, .1), (0, y, .12), mat("#ffd23f", .4), v, .03) for y in (-.52, .52)]; cil(.46, .12, (0, 0, .55), mat("#d9dce6", .2, .8), v); b = cil(.36, .3, (0, 0, .7), mat("#ff2f3f", .2, 0, .7), v, bev=.1); lz = luz("POINT", (0, 0, 1.3), 25, "#ff4a4a", .3, v)
    def f(u=0): b.location.z = .7 - .16 * u; lz.data.energy = 25 + 120 * u
    f.v = v; f.lz = lz; return f
class Gato:
    """Gato de bloques, sentado, mirando a -Y. .voz, .gestos [(t0, t1, 'no'|'si')], .mira, .sitio, .giros, .emos (abierto|entrecerrado)."""
    def __init__(s, p, pos=(0, 0, 0), giro=0, esc=1.0, c="#ff9a3c", c2="#fff1dc", c3="#d9732a"):
        s.raiz = vac(pos, p, (0, 0, giro)); s.e = esc; m, b, r = tela(c, .8, 30), tela(c2, .8, 30), tela(c3, .8, 30); s.sitio = [(-9, tuple(pos), 0)]; s.giros = [(-9, giro, 0)]; s.voz = None; s.gestos = []; s.mira = [(-9, (0, 0), 0)]; s.ojo = [(-9, 1.0, 0)]; s.salta = []
        s.cu = vac((0, 0, 0), s.raiz); caja((.95, 1.0, 1.15), (0, .1, .62), m, s.cu, .3, seg=5); caja((.62, .2, .8), (0, -.38, .58), b, s.cu, .1)
        [caja((.34, .4, .7), (x * .28, -.42, .36), m, s.cu, .12) for x in (-1, 1)]; [caja((.38, .5, .2), (x * .28, -.5, .1), b, s.cu, .08) for x in (-1, 1)]; [caja((.4, .8, .42), (x * .46, .1, .24), m, s.cu, .15) for x in (-1, 1)]
        s.cab = vac((0, -.1, 1.2), s.cu); caja((1.3, 1.05, 1.0), (0, 0, .44), m, s.cab, .3, seg=5); caja((.62, .2, .42), (0, -.5, .24), b, s.cab, .1); bola(.075, (0, -.63, .38), mat("#ff7a8a", .3), s.cab, (1.3, .8, .9))
        s.or_ = []
        for x in (-1, 1): o = vac((x * .42, .05, .86), s.cab, (0, x * 14, 0)); cil(.3, .52, (0, 0, .16), m, o, r2=.05, v=4, rot=(0, 0, 45)); cil(.18, .36, (0, -.12, .12), mat("#ff9fb0", .6), o, r2=.03, v=4, rot=(0, 0, 45)); s.or_.append(o); [cil(.012, .62, (x * .52, -.52, .26 + k * .07), mat("#ffffff", .5), s.cab, (0, 90 + x * (k * 9 - 6), 0), bev=0) for k in range(3)]
        for x, z in ((-.18, .93), (0, .95), (.18, .93)): caja((.11, .5, .08), (x, -.16, z), r, s.cab, .03)
        s.oj = []
        for x in (-1, 1): o = vac((x * .32, -.5, .56), s.cab); bola(.2, (0, 0, 0), mat("#d8f06a", .12, 0, .25), o, (.95, .4, 1.05)); q = vac((0, -.06, 0), o); bola(.15, (0, 0, 0), mat("#0c0a0c", .1), q, (.42, .4, 1)); bola(.035, (-.04, -.06, .06), mat("#ffffff", .1, 0, 1.5), q, (1, .4, 1)); pa = vac((0, 0, 0), o); pa.scale = (1, .75, 1.1); s.oj.append((o, q, media(.21, m, pa)))
        s.boc = {k: plano(.42, .42, (0, -.615, .16), matimg("boca_" + k, .6, 0, True), s.cab) for k in ("cerrada", "a1", "a2", "a3")}
        s.cola = []; q = s.cu
        for k in range(7): v = vac((0, .62 if k == 0 else 0, .2 if k == 0 else .26), q, (-60 if k == 0 else 0, 0, 0)); bola(.17 - k * .008, (0, 0, .1), m if k < 5 else b, v, (1, 1, 1.35)); s.cola.append(v); q = v
        s.f = pos[0] * .7 + 1.3
    def pon(s, t):
        x, y, z = pista(s.sitio, t); sq = 1
        for a, h, d in s.salta:
            if a <= t <= a + d: u = (t - a) / d; z += h * 4 * u * (1 - u); sq = 1 + .08 * math.sin(u * math.pi)
            elif a + d < t < a + d + .2: sq = 1 - .12 * math.sin((t - a - d) / .2 * math.pi)
        s.raiz.location = (x, y, z); s.raiz.rotation_euler = (0, 0, R(pista(s.giros, t, muelle))); s.raiz.scale = (s.e * (2 - sq) ** .5, s.e * (2 - sq) ** .5, s.e * sq); br = math.sin(t * 2 + s.f); s.cu.scale = (1, 1 + .012 * br, 1 + .012 * br)
        env, hab = voz(s.voz, t); mx, my = pista(s.mira, t, muelle); rz = mx * 24; rx = -my * 14 - 6 * env; ry = 3 * math.sin(t * 1.1)
        for a, b, g in s.gestos:
            if a <= t < b: k = min(1, (t - a) / .15, (b - t) / .15); rz += (30 * math.sin((t - a) * 8.5) * k if g == "no" else 0); rx += (14 * math.sin((t - a) * 9) * k if g == "si" else 0)
        s.cab.rotation_euler = (R(rx), R(ry), R(rz)); per = 3.1; bt = (t + s.f) % per; cie = max(0, 1 - abs(bt - .1) / .09) if bt < .2 else 0; L = max(cl(1 - pista(s.ojo, t)), cie)
        for o, q, pa in s.oj: q.location = (mx * .06, -.06, my * .05); pa.rotation_euler = (R(-78 + 156 * L), 0, 0)
        for i, o in enumerate(s.or_): j = max(0, math.sin(t * 1.3 + i * 2.2 + s.f)) ** 14; o.rotation_euler = (R(-14 * j), R((-14 if i == 0 else 14) + 10 * j), 0)
        for k, v in enumerate(s.cola): v.rotation_euler = (R(-60 if k == 0 else 16), R(14 * math.sin(t * 2.2 - k * .55)), 0)
        b = "cerrada" if not hab or env < .2 else "a1" if env < .46 else "a2" if env < .8 else "a3"
        for n, o in s.boc.items(): o.hide_render = n != b
def casco(pj, col="#eef1f6", nombre=None):   # traje de astronauta: casco abierto por delante con visera, mochila y panel
    c = vac((0, 0, .72), pj.cab); m = mat(col, .3); caja((1.98, .5, 1.9), (0, .62, 0), m, c, .24, seg=5); [caja((.26, 1.5, 1.86), (x * .9, 0, 0), m, c, .12) for x in (-1, 1)]; caja((1.9, 1.5, .26), (0, 0, .88), m, c, .12); caja((1.9, 1.5, .24), (0, 0, -.8), m, c, .11)
    for a, b, d in (((1.9, .14, .2), (0, -.76, .84), 0), ((1.9, .14, .2), (0, -.76, -.76), 0), ((.2, .14, 1.7), (-.88, -.76, .04), 0), ((.2, .14, 1.7), (.88, -.76, .04), 0)): caja(a, b, mat("#ff8a3c", .35), c, .06)
    k = "visera"
    if k not in M: v = bpy.data.materials.new(k); v.use_nodes = True; b = v.node_tree.nodes["Principled BSDF"].inputs; b["Base Color"].default_value = lin("#9fd8ff"); b["Roughness"].default_value = .04; b["Alpha"].default_value = .10; M[k] = v
    caja((1.6, .03, 1.5), (0, -.80, .04), M[k], c, .01); [cil(.1, .3, (x * 1.06, .1, .3), mat("#ff8a3c", .3), c, (0, 90, 0)) for x in (-1, 1)]
    caja((1.3, .6, 1.4), (0, .68, .72), m, pj.tr, .16); traje(pj, nombre); return c
def traje(pj, nombre=None):   # panel de luces y nombre en el pecho
    caja((.8, .1, .44), (0, -.43, .52), mat("#c9ced9", .4), pj.tr, .05); [bola(.06, (x, -.5, .6), mat(h, .3, 0, 3), pj.tr) for x, h in ((-.25, "#ff5a5a"), (-.08, "#ffd23f"), (.09, "#4dff9a"))]; caja((.18, .05, .08), (.26, -.49, .58), mat("#2b2d3a", .4), pj.tr, .02)
    if nombre: caja((.8, .06, .26), (0, -.43, .98), mat("#ffffff", .5), pj.tr, .03); plano(.74, .2, (0, -.465, .98), matimg(nombre, .5), pj.tr)
def mundo(r, pos, m, p):   # esfera con la textura bien puesta
    import bmesh
    bm = bmesh.new(); bm.loops.layers.uv.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=40, radius=r, calc_uvs=True); me = bpy.data.meshes.new("mu"); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for f in me.polygons: f.use_smooth = True
    return enlaza(bpy.data.objects.new("mu", me), p, pos, (0, 0, 0))
def polvo(g, n=40, x=(-4, 4), y=(-5, 3), z=(0, 7), em=1.6, col="#ffe9c0", r=.018):   # motas flotando en la luz
    c = [(bola(rn.choice((r, r * 1.5)), (0, 0, 0), mat(col, .5, 0, em), g), rn.uniform(*x), rn.uniform(*y), rn.uniform(*z), rn.random() * 6.28) for _ in range(n)]
    def f(t):
        for o, a, b, h, q in c: o.location = (a + .4 * math.sin(t * .5 + q), b + .3 * math.cos(t * .4 + q * 2), z[0] + (h - z[0] + t * .12) % (z[1] - z[0]))
    return f
def telarana(g, pos, s=1.0, giro=0): v = vac(pos, g, (0, giro, 0)); v.scale = (s,) * 3; m = mat("#d9dde8", .8, 0, .15); [cil(.012, 1.6, (math.sin(R(a)) * .8, 0, -math.cos(R(a)) * .8), m, v, (0, -a, 0), bev=0) for a in (4, 26, 45, 64, 86)]; [cil(.009, d * .39, (math.sin(R(a)) * d * .98, 0, -math.cos(R(a)) * d * .98), m, v, (0, 90 - a, 0), bev=0) for d in (.4, .75, 1.1, 1.4) for a in (15, 35.5, 54.5, 75)]; return v
def pantalon(q, si): pass
def vapor(g, pos, n=7, w=.5, alto=1.6, vel=.35, ancho=.3):   # humo suave que sube (comida, té…)
    c = [(plano(w, w, (0, 0, -60), matimg("nube", .9, 0, True), g), rn.random(), rn.uniform(-1, 1)) for _ in range(n)]
    def f(t, si=True):
        for o, q, a in c:
            if not si: o.location.z = -60; continue
            u = (t * vel + q) % 1; k = math.sin(u * math.pi); o.location = (pos[0] + a * ancho * (.4 + u) + .08 * math.sin(t * 2 + q * 9), pos[1] + a * .1, pos[2] + alto * u); o.scale = (max(.01, k * (.6 + u)),) * 3
    return f
def niebla(g, n=9, x=(-6, 6), y=(0, 4), z=(0, 1.4), w=5):   # bancos de niebla baja
    c = [(plano(w, w * .5, (0, 0, 0), matimg("nube", .9, 0, True), g), rn.uniform(*x), rn.uniform(*y), rn.uniform(*z), rn.random() * 6.28) for _ in range(n)]
    def f(t): [setattr(o, "location", (a + 1.2 * math.sin(t * .25 + q), b, h)) for o, a, b, h, q in c]
    return f
def plato(g, pos, guiso="#7a4524", s=1.0):
    v = vac(pos, g); v.scale = (s,) * 3; cil(.62, .07, (0, 0, .04), mat("#ffffff", .2), v, bev=.03); cil(.5, .1, (0, 0, .1), mat("#e8edf6", .2), v, r2=.56); cil(.47, .06, (0, 0, .14), mat(guiso, .25), v, bev=.02); [bola(.045, (math.cos(k * 2.4) * .4 * (k / 22) ** .5, math.sin(k * 2.4) * .4 * (k / 22) ** .5, .175), mat(["#8e5a2e", "#6b3a1c", "#ff8a3c"][k % 7 == 0 and 2 or k % 2], .3), v, (1, 1, .6)) for k in range(22)]; return v
def cuadro(g, pos, img, w=1.3, h=1.6, marco="#c79a3a", giro=0): v = vac(pos, g, (0, giro, 0)); caja((w + .22, .12, h + .22), (0, .04, 0), mat(marco, .35, .3), v, .05); plano(w, h, (0, -.03, 0), matimg(img, .5), v); return v
def vaho(g, txt, pos, tam=.5, col="#ffffff", em=1.2, sep=.86):   # letras que se escriben solas en el cristal. f(t, t0, cada)
    ls = []; lin_ = txt.split("|")
    for j, s in enumerate(lin_):
        for i, c in enumerate(s):
            if c != " ": ls.append((letra(c, tam, mat(col, .6, 0, em), g, (0, 0, -60), .03, .02), pos[0] + (i - (len(s) - 1) / 2) * tam * sep, pos[1], pos[2] - j * tam * 1.25, i * .7))
    nb = [plano(tam * 5.4, tam * 3.4, (0, 0, -60), matimg("nube", .9, 0, True), g) for _ in range(3)]
    def f(t, t0, cada=.13, fin=1e9):
        for k, (o, x, y, z, q) in enumerate(ls): u = (t - t0 - k * cada) / .14; o.location = (x, y, z + .02 * math.sin(q * 3)) if u > 0 and t < fin else (0, 0, -60); o.rotation_euler = (R(90), R(4 * math.sin(q * 5)), 0); o.scale = (max(.01, back(u)),) * 3
        for k, o in enumerate(nb): u = cl((t - t0 + .5) / .4); o.location = (pos[0] + (k - 1) * tam * 2.0, pos[1] + .05, pos[2] - (len(lin_) - 1) * tam * .6) if 0 < u and t < fin else (0, 0, -60); o.scale = (max(.01, u),) * 3
    return f
def pared_hueco(g, y, x0, x1, z0, z1, an, al, m, gr=.3):   # pared con un hueco rectangular (espejo, puerta de ascensor…)
    for a, b, c, d in ((-an / 2, x0, 0, al), (x1, an / 2, 0, al), (x0, x1, 0, z0), (x0, x1, z1, al)):
        if b - a > .01 and d - c > .01: caja((b - a, gr, d - c), ((a + b) / 2, y, (c + d) / 2), m, g, 0)
def lampara_techo(g, pos, e=300, col="#ffe6c0", r=.5): caja((r * 3, r * 1.6, .1), pos, mat(col, .4, 0, 5), g, .04); return luz("AREA", (pos[0], pos[1], pos[2] - .12), e, col, r * 2.4, g, (pos[0], pos[1], 0))
def corazon(g, s=.3, col="#ff4a6a", em=.4):
    v = vac((0, 0, -60), g); w = vac((0, 0, 0), v); w.scale = (s,) * 3; m = mat(col, .3, 0, em); caja((1, .6, 1), (0, 0, 0), m, w, .12, (0, 45, 0)); [cil(.5, .6, (x * .354, 0, .354), m, w, (90, 0, 0), bev=.12) for x in (-1, 1)]; return v
def coche(p, pos, c="#e23b45", giro=0, s=1.0):   # coche de bloques, mira a -Y
    v = vac(pos, p, (0, 0, giro)); v.scale = (s,) * 3; caja((2.2, 4.6, .8), (0, 0, .85), mat(c, .16, .2), v, .24, seg=5); caja((1.8, 2.2, .75), (0, .4, 1.55), mat("#141a30", .05), v, .24, seg=5); caja((1.7, 1.8, .1), (0, .45, 1.94), mat(c, .16, .2), v, .05); caja((2.24, .2, .24), (0, -2.24, .62), mat("#d9dce6", .15, .9), v, .06)
    [(cil(.46, .3, (a, b, .46), mat("#12131a", .7), v, (0, 90, 0)), cil(.24, .32, (a, b, .46), mat("#d9dce6", .15, .9), v, (0, 90, 0))) for a in (-1.05, 1.05) for b in (-1.45, 1.4)]; [caja((.46, .12, .2), (a, -2.29, .98), mat("#fff6d8", .2, 0, 3), v, .05) for a in (-.75, .75)]; return v
