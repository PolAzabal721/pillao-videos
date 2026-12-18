# «La portada que me tocó» (parte 1): escenas propias. Se ejecuta dentro de _bloques/motor.py (usa sus funciones).
# Personajes y juegos inventados (parodias de nombre); ningún personaje copia el aspecto de uno real.
from PIL import Image as _Im, ImageDraw as _Dr

# ---------- personajes de la serie ----------
TIPOS.update({
 "leo": dict(ropa="#3f9d48", pelo="#6b3a1e", pant="#6b4423"),
 "madre": dict(ropa="#c0607a", pelo="#4a2c18", melena=1, pant="#4a3b5c"),
 "nolan": dict(ropa="#f4f1ea", pelo="#f2c94c", pant="#2b2f3a", corbata="#d4a017"),
 "maestro": dict(ropa="#25306b", pelo="#3a3a3a", barba="#3a3a3a", pant="#1c2150"),
 "tuerto": dict(ropa="#5a3a1e", pelo="#1b1b1b", barba="#1b1b1b", pant="#2b2b2b"),
 "minero": dict(ropa="#f08a24", pelo="#3b2414", pant="#3d6fb6", s=.72),
 "fortachon": dict(ropa="#7a2e1f", pelo="#8b5a2b", barba="#8b5a2b", pant="#3b2a1a", s=1.45),
 "cerogrados": dict(ropa="#bfe9ff", pelo="#ffffff", pant="#8fd3ff", s=1.15),
 "forastero": dict(ropa="#a0522d", pelo="#5a3a1a", sombrero="#4a2c12", barba="#5a3a1a", pant="#3a2a1a"),
 "simio": dict(ropa="#8b5a2b", pelo="#6b4423", piel="#c69c6d", pant="#8b5a2b", s=.8),
 "rico": dict(ropa="#25306b", pelo="#1b1b1b", pant="#1c2150"),
})
ORO = mat("#ffc93c", .2, 1)
def extra(pj, que):
    c, b = pj["cuello"], pj["b"]
    if que == "mochila": caja((1.4, .6, 1.4), (0, -.75, 1.1), mat("#8b5a2b", .7), .2, pj["cad"])
    if que == "delantal": caja((1.7, .08, 1.9), (0, .53, .9), mat("#ffffff", .7), .05, pj["cad"])
    if que == "casco_minero":
        cilindro(.72, .4, (0, 0, 1.42), mat("#ffd23f", .35), .1, c); esfera(.16, (0, .66, 1.42), mat("#fffbe6", .2, emis=6), c)
    if que == "pico":
        h = caja((.14, .14, 2.0), (0, .9, -1.6), mat("#8a5a34", .6), .03, b["d"], (math.radians(90), 0, 0))
        caja((1.5, .2, .25), (0, 1.85, -1.6), mat("#9aa7b8", .3, .8), .05, b["d"])
    if que == "hacha":
        caja((.18, .18, 2.6), (0, .9, -1.6), mat("#6b4423", .6), .03, b["d"], (math.radians(90), 0, 0))
        for sg in (-1, 1): caja((.9, .14, 1.0), (sg * .5, 2.0, -1.6), mat("#c0c6cc", .2, .9), .08, b["d"])
    if que == "baston":
        cilindro(.08, 5, (0, .6, -1.0), mat("#1b1b1d", .3), 0, b["d"], (0, 0, 0)); esfera(.35, (0, .6, 1.6), mat("#5ce1ff", .1, emis=5), b["d"])
    if que == "parche": caja((.5, .08, .35), (.28, .64, .78), mat("#111111", .5), .05, c)
    if que == "chaleco": caja((2.06, 1.04, 1.7), (0, 0, 1.1), mat("#3b2a1a", .7), .06, pj["cad"])
    if que == "chaqueta":
        for sg in (-1, 1): caja((.12, .08, 1.8), (sg * .45, .53, 1.0), ORO, .02, pj["cad"])
    if que == "cuernos":
        cilindro(.7, .5, (0, 0, 1.4), mat("#7d7870", .3, .8), .15, c)
        for sg in (-1, 1): caja((.25, .25, .9), (sg * .85, 0, 1.65), mat("#f1ede2", .5), .1, c, (0, math.radians(-sg * 35), 0))
    if que == "hielo":
        cilindro(.72, .6, (0, 0, 1.45), mat("#dff6ff", .05), .15, c)
        for k in range(5): caja((.22, .22, .7), ((k - 2) * .28, 0, 1.95), mat("#9fe8ff", .05, emis=1.5), .05, c, (0, math.radians((k - 2) * 12), 0))
        for lado in ("i", "d"): esfera(.55, (0, 0, -1.65), mat("#9fe8ff", .05, emis=2), b[lado], 1)
    if que == "revolver":
        for lado in ("i", "d"): caja((.25, 1.0, .35), (0, .6, -1.75), mat("#2b2b2b", .3, .7), .05, b[lado])
    if que == "diamante":
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=.35, depth=.9, location=(0, 0, 2.2), rotation=(math.radians(180), 0, 0)); o = bpy.context.object
        o.data.materials.append(mat("#3dff6b", .1, emis=3)); o.parent = c
    if que == "corona_oro": cilindro(.62, .25, (0, 0, 1.38), ORO, .05, c)

def pj_(tipo, g, pos, extras=(), mira=0):
    p = personaje(tipo); p["raiz"].parent = g; p["raiz"].location = pos; p["raiz"].rotation_euler = (0, 0, math.radians(mira))
    for x in extras: extra(p, x)
    return p

def quieto(p, a, b, mod="", mira=0, idx=0):
    """Sin entrar andando: hace su gesto en el sitio."""
    R = p["raiz"]; L = R.location.copy(); kf(R, "location", [(a, tuple(L))])
    anima_persona(p, a, b, mod if mod != "anda" else "", 0, idx, mira) if False else None
    _gestos(p, a, b, mod, mira, idx)

def _gestos(p, a, b, mod, mira=0, idx=0):
    R = p["raiz"]; L = R.location.copy()
    caramap = {"salta": "feliz", "baila": "feliz", "saluda": "feliz", "miedo": "susto", "sorpresa": "susto", "triste": "triste", "ko": "ko", "rie": "feliz", "chulo": "chula", "serio": "seria", "golpe": "chula", "señala": "chula"}
    if p["caras"]: cara(p, [(a, caramap.get(mod, "normal"))])
    pasos = max(2, int((b - a) / .1))
    for k in range(pasos + 1):
        tt = a + k * (b - a) / pasos; u = tt - a; z = L.z
        bi = (0, 0, -6); bd = (0, 0, 6); pi = pd = (0, 0, 0); cu = (0, 0, math.sin(u * 1.3 + idx) * 6); cad = (0, 0, 0); rot = (0, 0, mira)
        if mod == "salta": z += abs(math.sin(u * 5.2)) * 1.4; bi = (-150, 0, -25); bd = (-150, 0, 25)
        elif mod == "baila": ph = math.sin(u * 7); z += abs(ph) * .3; bi = (-90 + ph * 60, 0, -20); bd = (-90 - ph * 60, 0, 20); rot = (0, 0, mira + ph * 15)
        elif mod == "saluda": bd = (-175, 0, 15 + math.sin(u * 9) * 22)
        elif mod == "miedo": rot = (0, 0, mira + math.sin(u * 45) * 2.5); bi = (-150, 0, -35); bd = (-150, 0, 35); cad = (-6, 0, 0)
        elif mod == "sorpresa": e = min(1, u / .25); bi = (-155 * e, 0, -25 * e); bd = (-155 * e, 0, 25 * e)
        elif mod == "triste": cu = (14, 0, 0); cad = (8, 0, 0)
        elif mod == "rie": cad = (-8 + math.sin(u * 14) * 4, 0, 0); bi = (-20, 0, -20); bd = (-20, 0, 20); cu = (-12, 0, math.sin(u * 14) * 5)
        elif mod == "chulo": bi = (0, 0, -30); bd = (-60, 0, 40); cu = (-8, 0, 10)
        elif mod == "señala": bd = (-90, 0, 0); bi = (0, 0, -6)
        elif mod == "golpe":
            ph = (u % 1.0); bd = (-90 - 80 * math.sin(min(1, ph / .3) * math.pi), 0, 10); bi = (-60, 0, -10); cad = (5 * math.sin(ph * math.pi), 0, 0)
        elif mod == "construye":
            ph = math.sin(u * 8); bd = (-70 + ph * 50, 0, 8); bi = (-40, 0, -8)
        elif mod == "levanta": bi = (-170, 0, -10); bd = (-170, 0, 10)
        else:
            g_ = math.sin(u * 2.1 + idx * 1.7); bd = (-35 - 30 * max(0, g_), 0, 10); bi = (-10 - 25 * max(0, -g_), 0, -8)
        kf(R, "location", [(tt, (L.x, L.y, z))]); kr(R, [(tt, rot)])
        kr(p["b"]["i"], [(tt, bi)]); kr(p["b"]["d"], [(tt, bd)]); kr(p["p"]["i"], [(tt, pi)]); kr(p["p"]["d"], [(tt, pd)])
        kr(p["cuello"], [(tt, cu)]); kr(p["cad"], [(tt, cad)])

def anda(p, a, b, x0, x1, mira=0, idx=0):
    """Anda de x0 a x1 (vectores) entre a y b."""
    R = p["raiz"]; kf(R, "location", [(a, x0), (b, x1)])
    d = Vector(x1) - Vector(x0); ang = math.degrees(math.atan2(-d.x, d.y)) if d.length > .1 else mira
    kr(R, [(a, (0, 0, ang)), (b, (0, 0, ang))])
    n = max(2, int((b - a) / .14))
    for k in range(n + 1):
        tt = a + k * (b - a) / n; s_ = 35 * (1 if k % 2 else -1) * (0 if k == n else 1)
        kr(p["p"]["i"], [(tt, (s_, 0, 0))]); kr(p["p"]["d"], [(tt, (-s_, 0, 0))]); kr(p["b"]["i"], [(tt, (-s_ * .8, 0, -5))]); kr(p["b"]["d"], [(tt, (s_ * .8, 0, 5))])

def pop(o, t, s=1.0, d=.3):
    kf(o, "scale", [(t - .01, (.001,) * 3), (t, (.001,) * 3), (t + d, (s * 1.12,) * 3), (t + d + .12, (s,) * 3)])
def flash(pos, g, t, energia=4000, color=(.4, .9, 1), dur=.5):
    l = luz_punto(pos, 0, color, g, .5); l.data.keyframe_insert("energy", frame=F(t) - 1); l.data.energy = energia * .3; l.data.keyframe_insert("energy", frame=F(t) + 2)
    l.data.energy = 0; l.data.keyframe_insert("energy", frame=F(t + dur))
    return l

# ---------- portadas (dibujo inventado + título parodia) ----------
def portada_tex(nombre, titulo, fondo, dibujo):
    ruta = T + f"portada_{nombre}.png"
    im = _Im.new("RGB", (600, 840), fondo); d = _Dr.Draw(im)
    if dibujo == "bloques":
        for k in range(6):
            for j in range(3):
                x, y = 60 + k * 82, 470 + j * 82 - (k % 2) * 30; d.rectangle([x, y, x + 78, y + 78], fill=(93, 160, 60) if j == 0 else (134, 96, 58), outline=(40, 30, 20), width=4)
        d.rectangle([250, 330, 340, 440], fill=(240, 140, 40), outline=(40, 30, 20), width=5); d.rectangle([258, 270, 332, 335], fill=(255, 210, 63), outline=(40, 30, 20), width=5)
    elif dibujo == "hacha":
        d.polygon([(300, 260), (330, 700), (270, 700)], fill=(90, 60, 40)); d.pieslice([140, 240, 300, 420], 90, 270, fill=(200, 205, 210)); d.pieslice([300, 240, 460, 420], 270, 90, fill=(200, 205, 210))
        for k in range(12): d.line([(300, 330), (300 + math.cos(k) * 260, 330 + math.sin(k) * 260)], fill=(255, 120, 40), width=6)
    elif dibujo == "diamante":
        d.polygon([(300, 220), (420, 380), (300, 640), (180, 380)], fill=(61, 255, 107), outline=(20, 90, 40), width=8); d.rectangle([60, 660, 540, 760], fill=(250, 240, 220))
    elif dibujo == "patinete":
        d.ellipse([150, 560, 260, 670], fill=(30, 30, 30)); d.ellipse([360, 560, 470, 670], fill=(30, 30, 30)); d.line([(200, 600), (420, 600)], fill=(255, 80, 80), width=26); d.line([(420, 600), (380, 330)], fill=(255, 80, 80), width=20); d.line([(340, 330), (430, 330)], fill=(40, 40, 40), width=18)
    elif dibujo == "dragon":
        d.polygon([(120, 600), (300, 260), (480, 600)], fill=(200, 50, 60)); d.polygon([(300, 380), (80, 300), (200, 480)], fill=(240, 120, 60)); d.polygon([(300, 380), (520, 300), (400, 480)], fill=(240, 120, 60))
    elif dibujo == "robot":
        d.rectangle([200, 300, 400, 640], fill=(150, 165, 185), outline=(40, 50, 60), width=8); d.rectangle([240, 340, 360, 420], fill=(80, 230, 255))
    else:
        d.ellipse([170, 330, 430, 590], fill=(255, 210, 63))
    d.rectangle([0, 0, 600, 200], fill=(20, 16, 12)); fn = TX.f(78 if len(titulo) < 12 else 56)
    lines = titulo.split("\n"); [d.text((300, 100 + (i - (len(lines) - 1) / 2) * 70), l, font=fn, fill=(255, 210, 63), anchor="mm") for i, l in enumerate(lines)]
    im.save(ruta); return ruta
PORT = {"cubo": ("CUBOCRAFT", (120, 190, 240), "bloques"), "guar": ("GOD OF\nGÜAR", (60, 20, 20), "hacha"), "simios": ("LOS SIMIOS", (60, 150, 230), "diamante"),
        "patinetes": ("GRAN ROBO DE\nPATINETES", (240, 200, 60), "patinete"), "drago": ("DRAGOLAND", (40, 30, 60), "dragon"), "mega": ("MEGABOT 3000", (30, 40, 70), "robot"),
        "rally": ("TURBO RALLY", (230, 80, 40), "x")}
def portada(clave, g, pos, s=1.0, rot=0):
    t_, f_, d_ = PORT[clave]; gp = vacio(pos, g); gp.rotation_euler = (0, 0, math.radians(rot)); gp.scale = (s, s, s)
    caja((2.3, .25, 3.1), (0, 0, 0), mat("#1b1b1d", .3), .05, gp); plano(2.15, 2.95, (0, .13, 0), mat_img(portada_tex(clave, t_, f_, d_), .35, emis=.35), gp)
    return gp
def etiqueta(texto, colfondo, g, pos, t, s=1.0):
    ruta = TX.texto_img(f"etq_{texto}.png", texto, 900, 300, colfondo, (255, 255, 255), borde=(20, 14, 10), radio=60)
    o = plano(3.2, 1.07, pos, mat_img(ruta, .4, alfa=True, emis=.6), g); pop(o, t, s); return o

# ---------- público de bloques (barato: sin cara salvo la fila de delante) ----------
def publico(g, n, centro, radio, ang0, ang1, filas=3, alto=0, mira=None):
    cols = ["#e63946", "#4f7cff", "#2ec27e", "#ffb020", "#9b5de5", "#00b4d8", "#ff5d8f", "#f4f1ea", "#25306b"]; pel = ["#3b2414", "#1b1b1b", "#a0522d", "#e3a04a", "#6b3a1e"]
    for f_ in range(filas):
        for k in range(n):
            u = (k + .5 * (f_ % 2)) / n; a_ = math.radians(ang0 + (ang1 - ang0) * u); r = radio + f_ * 2.2
            x, y = centro[0] + math.cos(a_) * r, centro[1] + math.sin(a_) * r; z = alto + f_ * 1.3
            gg = vacio((x, y, z), g); ang = math.atan2(centro[1] - y, centro[0] - x) - math.pi / 2; gg.rotation_euler = (0, 0, ang)
            c_ = cols[int(rnd(k * 7 + f_ * 3) * len(cols))]
            caja((1.6, .9, 1.7), (0, 0, 2.4), mat(c_, .5), .08, gg); caja((1.6, .9, 1.4), (0, 0, .9), mat("#2c3550", .6), .08, gg)
            cilindro(.55, 1.05, (0, 0, 3.85), mat(PIEL, .4), .14, gg, v=20); caja((1.2, 1.2, .4), (0, -.05, 4.45), mat(pel[int(rnd(k * 3 + f_) * 5)], .55), .12, gg)
            for sg in (-1, 1):
                h = caja((.7, .7, 1.5), (sg * 1.15, 0, 2.4), mat(c_, .5), .08, gg)
                if rnd(k + f_ * 11) > .6: h.rotation_euler = (math.radians(-160), 0, 0); h.location.z = 3.6
            if f_ == 0 and k % 2 == 0:
                o = cara_curva(gg, "feliz" if rnd(k) > .4 else "normal", 3.85 - 0, "feliz" if rnd(k) > .4 else "normal"); o.scale = (.9, .9, .9); o.location.z = 3.85

def publico_salta(g_obj, a, b): pass

# ---------- decorados ----------
def suelo_hierba(g, tam=160):
    caja((tam, tam, .4), (0, -20, -.2), mat_patron("ruido", "#4fae3f", "#69c64f", 6, .8), 0, g)
def castillo(g, cx=0, cy=-30, s=1.0):
    gc = vacio((cx, cy, 0), g); gc.scale = (s, s, s)
    blanco = mat("#f2efe6", .5); azul = mat("#2f5fd0", .3); doro = mat("#ffc93c", .25, 1)
    caja((30, 22, 12), (0, -4, 6), mat_patron("papel", "#f2efe6", "#d9d3c4", .9, .55), .2, gc)
    for x, y, r, h in [(-15, 7, 2.6, 18), (15, 7, 2.6, 18), (-15, -15, 2.6, 18), (15, -15, 2.6, 18), (-7, 8, 1.8, 15), (7, 8, 1.8, 15), (0, -4, 4.5, 24), (-9, -10, 2.2, 21), (9, -10, 2.2, 21)]:
        cilindro(r, h, (x, y, h / 2), blanco, .2, gc, v=24)
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r * 1.2, depth=r * 2.4, location=(x, y, h + r * 1.2)); o = bpy.context.object; o.data.materials.append(azul); o.parent = gc
        esfera(.35, (x, y, h + r * 2.4 + .3), doro, gc, 1)
    for x in range(-12, 13, 3): caja((1.2, 1.2, 1.2), (x, 7.2, 12.6), blanco, .08, gc)
    caja((6, .5, 7), (0, 7.1, 3.5), mat("#6b4423", .6), .1, gc)
    for x in (-5, 5): caja((2.2, .2, 5), (x, 7.25, 8), mat("#c0392b", .7), .05, gc); caja((2.2, .22, 1), (x, 7.27, 10), doro, .03, gc)
    esfera(5.0, (0, -4, 24), azul, gc, 3, (1, 1, .7))
def ceremonia(g, gradas=True):
    """Salón redondo: suelo dorado con anillo que brilla, plataforma central, vidrieras y gradas con público."""
    caja((70, 70, .4), (0, -10, -.2), mat_patron("rayos", "#f3d27a", "#e2b65a", .9, .4), 0, g)
    cilindro(4.2, .8, (0, -2, .4), mat("#e8e2d2", .35), .1, g, v=64); cilindro(4.4, .12, (0, -2, .85), mat("#5ce1ff", .2, emis=4), .02, g, v=64)
    cilindro(1.0, 1.4, (0, -2, 1.5), mat("#ffc93c", .2, 1), .1, g, v=32)
    caja((60, 1, 22), (0, -22, 11), mat("#efe2c4", .6), 0, g)
    for k, x in enumerate((-18, -9, 0, 9, 18)):
        caja((5, .6, 9), (x, -21.4, 11), mat("#c9a86a", .5), .3, g); plano(4, 7.6, (x, -21.0, 11), mat(["#3d6cff", "#ff3df0", "#ffd23f", "#3dd6ff", "#7CFF6B"][k], .2, emis=2.2), g)
        caja((3, .3, 6), (x + 4.5, -21.3, 6), mat("#b5302a" if k % 2 else "#25306b", .7), .05, g)
    for x in (-24, -13, 13, 24): cilindro(1.2, 22, (x, -18, 11), mat("#efe2c4", .5), .1, g, v=24)
    if gradas:
        for f_ in range(3):
            r = 11.2 + f_ * 2.2
            for k in range(16):
                an = math.radians(190 + 160 * (k + .5) / 16); x, y = math.cos(an) * r, -2 + math.sin(an) * r
                caja((2 * math.pi * r * 160 / 360 / 16 + .2, 2.2, .8 + f_ * 1.3), (x, y, (.8 + f_ * 1.3) / 2), mat("#8a5a34", .6), .06, g, (0, 0, an + math.pi / 2))
        publico(g, 16, (0, -2), 11.2, 190, 350, 3, .8)
    luz_area((0, 14, 18), 5000, 16, (1, .95, .85), g, (math.radians(-40), 0, 0)); luz_area((0, -2, 16), 1500, 6, (.6, .9, 1), g)
def casa(g):
    caja((30, 22, .4), (0, -4, -.2), mat_patron("papel", "#a0703f", "#7a522c", .8, .6), 0, g)
    for z in range(0, 13): caja((30, .55, .5), (0, -9, z + .25), mat("#c08a52" if z % 2 else "#b07a44", .8), .15, g)
    for x in (-12, 12): caja((.5, 22, 13), (x, -2, 6.5), mat("#b07a44", .8), 0, g)
    caja((3.8, .3, 3.4), (-6, -8.8, 6.5), mat("#f1efe8", .5), .05, g); plano(3.4, 3, (-6, -8.6, 6.5), mat("#cfe8ff", .2, emis=2.4), g)
    caja((8, .4, .3), (5, -8.6, 7), mat("#6b4423", .6), .05, g)
    for k in range(5): caja((.6, .6, .8), (2 + k * 1.3, -8.6, 7.6), mat(["#c0392b", "#2f5fd0", "#ffd23f", "#2ec27e", "#9b5de5"][k], .4), .1, g)
    caja((6, 3, .3), (0, -3.2, 2.2), mat("#8a5a34", .55), .05, g)
    for x in (-2.6, 2.6):
        for y in (-4.4, -2): caja((.3, .3, 2.1), (x, y, 1.05), mat("#6b4423", .6), .03, g)
    caja((6, 4.5, .06), (0, 1, .04), mat("#b5302a", .9), .02, g)
    luz_area((0, 8, 11), 1500, 10, (1, .85, .65), g, (math.radians(-45), 0, 0)); luz_punto((0, -3, 7), 600, (1, .75, .45), g)
def monedas_mesa(g, pos, n=12):
    for k in range(n): cilindro(.32, .1, (pos[0] + (rnd(k) - .5) * 3, pos[1] + (rnd(k + 9) - .5) * 1.6, pos[2] + .05 + (k % 3) * .1), ORO, .02, g, v=20)
def pueblo(g):
    suelo_hierba(g)
    def casita(x, y, c, s=1):
        gc = vacio((x, y, 0), g); gc.scale = (s, s, s)
        caja((9, 7, 6), (0, 0, 3), mat(c, .7), .1, gc); caja((.6, 7.4, 6.2), (-4.5, 0, 3.1), mat("#7a4a28", .6), .05, gc); caja((.6, 7.4, 6.2), (4.5, 0, 3.1), mat("#7a4a28", .6), .05, gc)
        for k in range(6): caja((11, 1.4 + 0, .5), (0, 3.6 - k * 1.3, 6.4 + k * .55), mat("#f08a24" if k % 2 else "#e07a1a", .6), .15, gc)
        for k in range(6): caja((11, 1.4, .5), (0, -3.6 + k * 1.3, 6.4 + k * .55), mat("#f08a24" if k % 2 else "#e07a1a", .6), .15, gc)
        caja((1.8, .3, 3), (1.5, 3.55, 1.5), mat("#6b4423", .6), .05, gc); caja((1.6, .3, 1.6), (-2.2, 3.55, 3.2), mat("#cfe8ff", .2, emis=1), .05, gc)
        return gc
    c1 = casita(0, -6, "#f2e2c4"); casita(-15, -14, "#e8d5b5", .9); casita(15, -16, "#f2e2c4", .9)
    for x, y in ((-9, -2), (9, -3), (-20, -25), (22, -28), (0, -30)): arbol(g, x, y, 1.3)
    for k in range(5): cilindro(.9, .15, (-1 + (k % 2) * 1.2, 2 + k * 1.6, .08), mat("#b0aaa0", .8), .2, g, v=12)
    return c1
def jaula(g):
    caja((50, 50, .4), (0, -6, -.2), mat_patron("ruido", "#2b2b30", "#3a3a40", 5, .8), 0, g)
    caja((50, .5, 20), (0, -20, 10), mat_patron("papel", "#3a2f2a", "#2a221e", .9, .8), 0, g)
    caja((14, 14, .6), (0, -4, .3), mat("#5a4a3a", .6), .05, g)
    for k in range(-7, 8):
        for (x, y) in ((k, -11),): cilindro(.07, 7, (x, y, 3.5), mat("#8a8f96", .3, .9), 0, g, v=8)
        for (x, y) in ((-7, k - 4), (7, k - 4)):
            if y > -1: continue
            cilindro(.07, 7, (x, y, 3.5), mat("#8a8f96", .3, .9), 0, g, v=8)
    for z in (2.5, 5, 7):
        for (x, y, r) in ((0, -11, 90),): cilindro(.08, 14, (x, y, z), mat("#8a8f96", .3, .9), 0, g, rot=(0, math.radians(90), 0), v=8)
    for x in (-5, 0, 5):
        luz_punto((x, -4, 9), 700, (1, .35, .25), g); esfera(.3, (x, -4, 9.3), mat("#ff5a3a", .2, emis=12), g)
    luz_area((0, 10, 10), 1200, 8, (1, .85, .75), g, (math.radians(-45), 0, 0))
    publico(g, 14, (0, -4), 10.5, 195, 345, 2, 0)

def V(x, y, z): return (x, y, z)

# ---------- escenas ----------
def e_aereo(g, a, b, i):
    suelo_hierba(g, 700); castillo(g, 0, -20, 1.2)
    publico(g, 22, (0, 14), 9, 0, 360, 2, 0)
    for k in range(18): arbol(g, (rnd(k) - .5) * 120, -60 - rnd(k + 4) * 40 + (60 if k % 3 == 0 else 0), 1.6 + rnd(k) * .8)
    return dict(luz="exterior", p0=V(-30, 55, 38), p1=V(-12, 42, 20), f0=V(0, -8, 10), f1=V(0, -4, 7), lente=24)

def _ceremonia_base(g): ceremonia(g)
def e_ceremonia_salen(g, a, b, i):
    ceremonia(g); m = pj_("maestro", g, (5, -2, .8), ("baston",), -30); quieto(m, a, b, "", -30)
    p = portada("drago", g, (0, -2, 3.2)); kf(p, "rotation_euler", [(a, (0, 0, 0)), (a + .8, (0, 0, math.radians(180))), (b, (0, 0, math.radians(360)))])
    kf(p, "location", [(a, (0, -2, 3.2)), (a + 1.2, (0, -2, 4.8))]); flash((0, -2, 5), g, a + 1.4, 6000)
    TX_ = cosa("estrella", "", g, 1.2); TX_.location = (0, -1, 5); pop(TX_, a + 1.4, 1.2)
    return dict(luz="interior", p0=V(0, 14, 5), p1=V(0, 10.5, 4.6), f0=V(0, -2, 4), f1=V(0, -2, 4.2))
def e_ceremonia_otros(g, a, b, i):
    ceremonia(g); d_ = (b - a) / 3
    for k, (cl, emo, tip) in enumerate((("drago", "🐉", ""), ("mega", "🤖", "robot"), ("rally", "🏎️", ""))):
        x = (k - 1) * 4.2; ch = pj_("chico" if k != 1 else "mujer", g, (x - 1.2, 1.5, 0), (), 0); quieto(ch, a, b, "sorpresa" if k == 0 else "salta", 0, k)
        p = portada(cl, g, (x + .9, 2.2, 1.8), .7); pop(p, a + k * d_, .7)
        if tip:
            r_ = pj_(tip, g, (x + .9, 3.2, 0), (), 0); pop(r_["raiz"], a + k * d_ + .35, .8); quieto(r_, a + k * d_ + .35, b, "baila", 0, k)
        else:
            s_ = cosa(emo == "🐉" and "drago_" or "coche", "", g, 1.3)
            s_.location = (x + .9, 3.2, 0); pop(s_, a + k * d_ + .35, 1.3); flash((x + .9, 3.4, 3), g, a + k * d_ + .35, 2500, (1, .7, .4))
    EMO["drago_"] = "🐉"
    return dict(luz="interior", p0=V(-1, 19, 4.6), p1=V(1, 17.5, 4.4), f0=V(0, 1.5, 3), f1=V(0, 1.5, 3.1))
EMO["drago_"] = "🐉"
def e_ceremonia_patinete(g, a, b, i):
    ceremonia(g, False); m = pj_("maestro", g, (2.5, 0, .8), ("baston",), -10); quieto(m, a, b, "sorpresa", -10)
    pat = vacio((2.5, .8, .8), g); caja((2.6, .7, .2), (0, 0, .35), mat("#e63946", .4), .08, pat); cilindro(.12, 3, (1.2, 0, 1.8), mat("#9aa7b8", .3, .8), 0, pat)
    for x in (-1.1, 1.1): cilindro(.3, .2, (x, 0, .2), mat("#1b1b1d", .5), .05, pat, rot=(0, math.radians(90), math.radians(90)))
    t1 = a + (b - a) * .45
    kf(pat, "location", [(a, (2.5, .8, .8)), (t1, (2.5, .8, .8)), (t1 + .6, (-1, 1.5, .8)), (b, (-14, 2, .8))])
    la = pj_("chico", g, (-4, 1.5, .8), (), 0); extra(la, "parche")
    kf(la["raiz"], "location", [(a, (-4, 1.5, .8)), (t1, (1.2, 1.2, .8)), (t1 + .6, (-1, 1.5, 1.6)), (b, (-14, 2, 1.6))])
    kr(la["raiz"], [(a, (0, 0, -90)), (t1, (0, 0, -90)), (t1 + .3, (0, 0, 90))])
    cara(la, [(a, "chula"), (t1, "feliz")]); kr(la["b"]["d"], [(a, (-160, 0, 20))]); kr(la["b"]["i"], [(a, (-40, 0, -10))])
    p = portada("patinetes", g, (-6, -1, 3.0), .9)
    return dict(luz="interior", p0=V(0, 15, 4.4), p1=V(-2.5, 14, 4.2), f0=V(0, 0, 3), f1=V(-2.5, 0, 3))

def e_casa_madre(g, a, b, i):
    casa(g); monedas_mesa(g, (0, -3.2, 2.35), 6)
    m = pj_("madre", g, (-1.6, -.5, 0), ("delantal",), 10); quieto(m, a, b, "", 10)
    s = pj_("simio", g, (3.2, -1.0, 0), ("diamante",), -20); quieto(s, a, b, "baila", -20, 1)
    po = portada("simios", g, (-6, -8.4, 3.2), .8)
    esc = caja((.2, .2, 3), (0, .5, -1.6), mat("#c69c6d", .6), .02, s["b"]["d"])
    return dict(luz="interior", p0=V(1, 13, 4.6), p1=V(.5, 11.5, 4.4), f0=V(.5, -2, 3), f1=V(.5, -2, 3.1))
def e_casa_ahorros(g, a, b, i):
    casa(g); monedas_mesa(g, (0, -3.2, 2.35), 3)
    m = pj_("madre", g, (-1.2, -.6, 0), ("delantal",), 30); quieto(m, a, b, "triste" if False else "", 30)
    l = pj_("leo", g, (2.2, .5, 0), ("mochila",), -35); quieto(l, a, b, "sorpresa", -35, 1)
    cara(m, [(a, "normal"), (a + (b - a) * .55, "feliz")])
    co = cosa("corazon", "", g, .8); co.location = (.5, 0, 4.5); pop(co, a + (b - a) * .6, .8)
    return dict(luz="interior", p0=V(0, 11, 4.2), p1=V(.4, 9.5, 4.0), f0=V(.4, -1, 3.4), f1=V(.4, -1, 3.5))

def e_nolan_llega(g, a, b, i):
    ceremonia(g)
    for k in range(6): caja((14 - k * 1.2, 2, .5), (0, -9 - k * 1.6, .25 + k * .5), mat("#b5302a", .8), .05, g)
    n = pj_("nolan", g, (0, 6, 0), ("chaqueta",), 0)
    anda(n, a, a + (b - a) * .6, (0, 8, 0), (0, 2, .8)); _gestos(n, a + (b - a) * .6, b, "chulo", 0, 0)
    cara(n, [(a, "chula")])
    p = portada("guar", g, (0, 1, 0), .6); p.parent = n["b"]["d"]; p.location = (0, .9, -2.2); p.rotation_euler = (math.radians(90), 0, math.radians(180))
    e_ = etiqueta("LEGENDARIA", (212, 160, 23), g, (0, 1.8, 8.8), a + (b - a) * .62, 1.1)
    return dict(luz="interior", p0=V(0, 15, 3.2), p1=V(0, 11, 4.2), f0=V(0, 2, 4), f1=V(0, 2, 4.6))
def e_nolan_fortachon(g, a, b, i):
    ceremonia(g)
    n = pj_("nolan", g, (-4.2, 2.5, 0), ("chaqueta",), 25); quieto(n, a, b, "chulo", 25)
    f_ = pj_("fortachon", g, (1.0, -2, .8), ("cuernos", "hacha"), -10)
    pop(f_["raiz"], a + .15, 1.0); flash((1, -2, 6), g, a + .15, 9000, (1, .8, .4), .8)
    tg = a + (b - a) * .55
    _gestos(f_, a, tg, "chulo", -10); _gestos(f_, tg, b, "golpe", -10)
    # el escenario se parte: trozos que saltan
    for k in range(8):
        tr = caja((1.6, 1.6, .6), ((k % 4 - 1.5) * 1.8, -2 + (k // 4 - .5) * 2, .5), mat("#e8e2d2", .4), .08, g)
        ang = k * .8; kf(tr, "location", [(tg + .25, tuple(tr.location)), (tg + .9, (tr.location.x * 2.2, tr.location.y + 2, 3 + rnd(k) * 3)), (b, (tr.location.x * 3.0, tr.location.y + 3, .3))])
        kf(tr, "rotation_euler", [(tg + .25, (0, 0, 0)), (b, (rnd(k) * 6, rnd(k + 1) * 6, 0))])
    flash((1, -1, 1.5), g, tg + .25, 7000, (1, .6, .3), .4)
    for k in range(4):
        ra = caja((.15, .15, 7), ((k - 1.5) * 3, -6, 8), mat("#9fe8ff", .1, emis=12), 0, g, (0, math.radians(15 * (k - 1.5)), 0))
        kf(ra, "scale", [(a, (0, 0, 0)), (a + .1 + k * .07, (1, 1, 1)), (a + .35 + k * .07, (0, 0, 0))])
    return dict(luz="interior", p0=V(0, 22, 5), p1=V(-1, 19, 4.6), f0=V(0, -1, 4.5), f1=V(0, -1, 4.2))

def e_leo_turno(g, a, b, i):
    ceremonia(g)
    l = pj_("leo", g, (0, 2.5, 0), ("mochila",), 0); quieto(l, a, b, "", 0)
    cara(l, [(a, "seria"), (a + (b - a) * .6, "susto")])
    p = portada("cubo", g, (0, 1, 0), .6); p.parent = l["b"]["d"]; p.location = (0, .9, -2.2); p.rotation_euler = (math.radians(90), 0, math.radians(180))
    kr(l["b"]["d"], [(a, (-60, 0, 10)), (a + (b - a) * .55, (-95, 0, 0))])
    flash((0, 4, 4), g, a + (b - a) * .6, 5000, (.5, 1, .6), .8)
    return dict(luz="interior", p0=V(0, 9.5, 4.3), p1=V(0, 8.2, 4.5), f0=V(0, 2.5, 4.2), f1=V(0, 2.5, 4.4))
def e_bit_sale(g, a, b, i):
    ceremonia(g)
    bt = pj_("minero", g, (0, 1.5, .8), ("casco_minero", "pico"), 0); pop(bt["raiz"], a + .1, 1.0); flash((0, 1.5, 3), g, a + .1, 6000, (.5, 1, .6), .6)
    t1 = a + (b - a) * .35; t2 = a + (b - a) * .62
    bl = caja((1, 1, 1), (1.3, 2.3, 1.3), mat_patron("ruido", "#7a5232", "#5d9a3c", 3, .7), .06, g); pop(bl, t1, 1.0)
    _gestos(bt, a, t1, "construye", 0); kf(bt["raiz"], "location", [(t1 + .2, (0, 1.5, .8)), (t2 - .1, (1.0, 2.6, .8))])
    kf(bt["raiz"], "rotation_euler", [(t2, (0, 0, math.radians(-50))), (t2 + .4, (math.radians(85), 0, math.radians(-50)))])
    kf(bt["raiz"], "location", [(t2 + .4, (1.6, 3.3, .9))]); cara(bt, [(a, "feliz"), (t2, "susto"), (t2 + .4, "ko")])
    est = cosa("estrella", "", g, .6); est.location = (2.3, 3.5, 2.2); pop(est, t2 + .45, .6)
    return dict(luz="interior", p0=V(0, 10, 3.0), p1=V(.6, 8.5, 2.6), f0=V(.6, 2, 1.8), f1=V(.9, 2.3, 1.5))
def e_risas(g, a, b, i):
    ceremonia(g)
    l = pj_("leo", g, (-1.5, 3, 0), ("mochila",), 20); quieto(l, a, b, "triste", 20)
    bt = pj_("minero", g, (1.4, 3.5, 0), ("casco_minero", "pico"), -15); quieto(bt, a, b, "triste", -15, 1)
    etiqueta("COMÚN", (130, 135, 145), g, (0, 3.8, 6.2), a + .1, 1.0)
    n = pj_("nolan", g, (-6, -1, .8), ("chaqueta",), 30); quieto(n, a + (b - a) * .4, b, "rie", 30, 2)
    return dict(luz="interior", p0=V(0, 13, 4.2), p1=V(-.8, 11.5, 4.0), f0=V(-.5, 2, 3.4), f1=V(-.8, 2, 3.4))

def e_familia_tejado(g, a, b, i):
    c1 = pueblo(g)
    l = pj_("leo", g, (-2.5, 2.5, 0), ("mochila",), 15); quieto(l, a, b, "saluda", 15)
    bt = pj_("minero", g, (1, -4, 8.9), ("casco_minero", "pico"), 0); _gestos(bt, a, b, "construye", 0)
    for k in range(6):
        bl = caja((1.2, 1.2, 1.2), (-3 + k * 1.2, -3.2, 9.4), mat_patron("ruido", "#7a5232", "#5d9a3c", 3, .7), .06, g); pop(bl, a + .5 + k * (b - a - 1) / 6, 1.0)
    return dict(luz="exterior", p0=V(0, 18, 6), p1=V(1, 16, 7), f0=V(0, -3, 5.5), f1=V(0, -3, 6.5))
def e_familia_cartas(g, a, b, i):
    casa(g)
    cama = vacio((-7.5, -5, 0), g)
    for k in range(6): caja((1.3, 1.3, 1.3), ((k % 3) * 1.3, (k // 3) * 1.3, .65), mat_patron("ruido", "#7a5232", "#5d9a3c", 3, .7), .06, cama)
    caja((3.6, 2.4, .4), (1.3, .65, 1.5), mat("#ffffff", .8), .15, cama)
    bt = pj_("minero", g, (-1.6, -.8, 0), ("casco_minero",), 40); quieto(bt, a, b, "", 40)
    s = pj_("simio", g, (1.8, -1.0, 0), ("diamante",), -40); quieto(s, a, b, "rie", -40, 1)
    ca = cosa("carta", "", g, .7); ca.location = (0, -3.2, 2.6); pop(ca, a + .3, .7)
    co = cosa("corazon", "", g, .8); co.location = (0, -1, 6); pop(co, a + (b - a) * .65, .8)
    l = pj_("leo", g, (5.5, 1.5, 0), ("mochila",), -30); quieto(l, a, b, "baila" if False else "", -30, 2); cara(l, [(a, "feliz")])
    return dict(luz="interior", p0=V(0, 13, 4.6), p1=V(-.5, 11.5, 4.4), f0=V(0, -2, 2.8), f1=V(-.5, -2, 2.9))

def e_sotano(g, a, b, i):
    jaula(g)
    n = pj_("nolan", g, (-2, 6, 0), ("chaqueta",), 0); anda(n, a, a + 1.4, (-2, 10, 0), (-2, 5, 0)); _gestos(n, a + 1.4, b, "señala", 15)
    l = pj_("leo", g, (2, 6, 0), ("mochila",), 0); anda(l, a, a + 1.4, (2, 10, 0), (2, 5.5, 0)); _gestos(l, a + 1.4, b, "miedo", -10, 1)
    bt = pj_("minero", g, (3.6, 6.5, 0), ("casco_minero", "pico"), 0); anda(bt, a, a + 1.4, (3.6, 10.5, 0), (3.6, 6, 0)); _gestos(bt, a + 1.4, b, "miedo", -10, 2)
    return dict(luz="noche", p0=V(0, 18, 5), p1=V(0, 15, 4.6), f0=V(0, 0, 3), f1=V(0, 2, 3))
def e_tuerto(g, a, b, i):
    jaula(g)
    t_ = pj_("tuerto", g, (-4.5, 0, .6), ("parche", "chaleco"), 20); quieto(t_, a, b, "chulo", 20)
    fo = pj_("forastero", g, (-1, -1.5, .6), ("revolver",), 5); d_ = (b - a) / 3; quieto(fo, a, a + d_, "", 5, 1)
    _gestos(fo, a + d_, a + 2 * d_, "levanta", 5, 1); _gestos(fo, a + 2 * d_, b, "", 5, 1)
    flash((-1, 0, 5), g, a + d_ + .2, 3000, (1, .8, .4), .2); flash((-1, 0, 5), g, a + d_ + .5, 3000, (1, .8, .4), .2)
    c0 = pj_("cerogrados", g, (3.6, -2.5, .6), ("hielo",), -15); quieto(c0, a, b, "chulo", -15, 2)
    for k in range(10):
        cr = caja((.4, .4, .9 + rnd(k)), (3.6 + (rnd(k) - .5) * 4, -1 + (rnd(k + 3) - .5) * 2, .9), mat("#9fe8ff", .05, emis=2.5), .05, g, (0, math.radians((rnd(k) - .5) * 40), 0))
        pop(cr, a + 2 * d_ + k * .05, 1.0)
    flash((3.6, -1, 3), g, a + 2 * d_, 5000, (.5, .9, 1), .6)
    return dict(luz="noche", p0=V(-3, 15, 4.6), p1=V(2, 14, 4.4), f0=V(-2.5, -1, 3.6), f1=V(2.5, -1, 3.6))
def e_reto(g, a, b, i):
    jaula(g)
    n = pj_("nolan", g, (-2.6, 1, .6), ("chaqueta",), 35); quieto(n, a, b, "señala", 35)
    f_ = pj_("fortachon", g, (-5, -3, .6), ("cuernos", "hacha"), 20); quieto(f_, a, b, "chulo", 20, 1)
    l = pj_("leo", g, (2.8, 1.2, .6), ("mochila",), -35); quieto(l, a, b, "", -35, 2); cara(l, [(a, "seria"), (a + (b - a) * .7, "susto")])
    bt = pj_("minero", g, (4.6, 1.8, .6), ("casco_minero", "pico"), -35); quieto(bt, a, b, "miedo", -35, 3)
    ca = cosa("cartel", "¿LA CASA O LA PORTADA?", g, .8); ca.location = (0, -7, .6); pop(ca, a + .3, .8)
    return dict(luz="noche", p0=V(0, 16, 5), p1=V(0, 14, 4.8), f0=V(0, -1, 3.6), f1=V(0, -1, 3.8))
def e_pelea(g, a, b, i):
    jaula(g)
    f_ = pj_("fortachon", g, (-3.5, -4, .6), ("cuernos", "hacha"), 50); _gestos(f_, a, b, "golpe", 50)
    bt = pj_("minero", g, (3.5, -3, .6), ("casco_minero", "pico"), -60); _gestos(bt, a, b, "construye", -60, 1)
    for k in range(9):
        x, z = 1.2 + (k % 3) * 0, .9 + (k // 3) * 1.2; y = -4.6 + (k % 3) * 1.2
        bl = caja((1.2, 1.2, 1.2), (x, y, z), mat_patron("ruido", "#8a8f96", "#6b7079", 3, .7), .06, g); tk = a + .2 + k * .25; pop(bl, tk, 1.0)
        if k < 6:
            tb = a + (b - a) * .55 + k * .18
            kf(bl, "location", [(tb, (x, y, z)), (tb + .7, (x + 6 + rnd(k) * 3, y + 4, z + 3 + rnd(k) * 3)), (tb + 1.2, (x + 9, y + 6, .6))])
            kf(bl, "rotation_euler", [(tb, (0, 0, 0)), (tb + 1.2, (rnd(k) * 8, rnd(k + 1) * 8, 0))])
    for k in range(3): flash((0, -3, 3), g, a + (b - a) * .55 + k * .35, 3500, (1, .7, .5), .2)
    return dict(luz="noche", p0=V(0, 15, 4.4), p1=V(2, 12, 3.8), f0=V(0, -3.5, 3.2), f1=V(1, -3.5, 3))
def e_medio_pixel(g, a, b, i):
    jaula(g)
    bt = pj_("minero", g, (0, 1, .6), ("casco_minero", "pico"), 0); _gestos(bt, a, b, "triste", 0); cara(bt, [(a, "triste")])
    kf(bt["raiz"], "rotation_euler", [(a, (math.radians(12), 0, 0))])
    barra = vacio((0, 1.4, 6.6), g); caja((3.2, .2, .5), (0, -.05, 0), mat("#1b1b1d", .4), .05, barra)
    vida = caja((3.0, .2, .36), (0, .05, 0), mat("#2ec27e", .3, emis=2), .03, barra)
    kf(vida, "scale", [(a, (1, 1, 1)), (a + (b - a) * .6, (.04, 1, 1))]); kf(vida, "location", [(a, (0, .05, 0)), (a + (b - a) * .6, (-1.44, .05, 0))])
    return dict(luz="noche", p0=V(0, 8.5, 3.4), p1=V(0, 7, 3.2), f0=V(0, 1, 3.2), f1=V(0, 1, 3.3))
def e_brilla(g, a, b, i):
    jaula(g)
    bt = pj_("minero", g, (0, 0, .6), ("casco_minero", "pico"), 0); _gestos(bt, a, a + 1.2, "triste", 0); _gestos(bt, a + 1.2, b, "levanta", 0); cara(bt, [(a, "triste"), (a + 1.3, "chula")])
    kf(bt["raiz"], "location", [(a + 1.2, (0, 0, .6)), (b, (0, 0, 2.4))])
    for k in range(3):
        an = cilindro(1.6 + k * .9, .1, (0, 0, .8 + k * 1.8), mat("#7CFF6B", .2, emis=8), .02, g, v=48); pop(an, a + 1.0 + k * .25, 1.0)
        kf(an, "rotation_euler", [(a, (0, 0, 0)), (b, (0, 0, math.radians(360 * (1 if k % 2 else -1))))])
    flash((0, 1.5, 3), g, a + 1.0, 9000, (.5, 1, .6), 1.5)
    ban = cosa("cartel", "MODO CREATIVO DESBLOQUEADO", g, 1.0); ban.location = (0, -2, 3.5); pop(ban, a + 1.6, 1.0)
    return dict(luz="noche", p0=V(0, 13, 4.2), p1=V(0, 10, 5.0), f0=V(0, 0, 3.6), f1=V(0, 0, 4.4))
def e_ab(g, a, b, i):
    jaula(g)
    bt = pj_("minero", g, (0, 1, .6), ("casco_minero", "pico"), 0); _gestos(bt, a, b, "", 0); cara(bt, [(a, "chula")])
    for k, (letra, texto, col_, emo, x) in enumerate((("A", "FORTALEZA", (46, 160, 90), "🏰", 3.0), ("B", "TÚNEL Y A CORRER", (60, 110, 230), "💰", -3.0))):
        sg = vacio((x, 0, 0), g); ruta = TX.texto_img(f"ab_{letra}.png", [letra, texto], 700, 700, col_, (255, 255, 255), borde=(20, 14, 10), radio=70)
        caja((2.7, .3, 2.7), (0, -.2, 5.2), mat("#1b1b1d", .3), .1, sg); plano(2.5, 2.5, (0, -.03, 5.2), mat_img(ruta, .4, emis=.5), sg)
        cilindro(.15, 3.6, (0, -.2, 1.8), mat("#6b4423", .6), .02, sg); pop(sg, a + .2 + k * .6, 1.0)
        e_ = cosa("fortaleza_" if k == 0 else "pila_oro", "", g, .9); e_.location = (x, .8, 0); pop(e_, a + .5 + k * .6, .9)
    return dict(luz="noche", p0=V(0, 17, 4.6), p1=V(0, 15.5, 4.6), f0=V(0, 0, 4), f1=V(0, 0, 4.1))
EMO["fortaleza_"] = "🏰"
def e_comenta(g, a, b, i):
    pueblo(g)
    l = pj_("leo", g, (-3.2, 3, 0), ("mochila",), 10); quieto(l, a, b, "saluda", 10)
    bt = pj_("minero", g, (0, 3.5, 0), ("casco_minero", "pico"), 0); quieto(bt, a, b, "salta", 0, 1)
    m = pj_("madre", g, (3.2, 2.5, 0), ("delantal",), -10); quieto(m, a, b, "saluda", -10, 2)
    s = pj_("simio", g, (5.6, 3.2, 0), ("diamante",), -20); quieto(s, a, b, "baila", -20, 3)
    for k, letra in enumerate(("A", "B")):
        o = plano(2.4, 2.4, ((.5 - k) * 4, 4, 8.5), mat_img(TX.texto_img(f"letra_{letra}.png", letra, 500, 500, (232, 48, 52) if k == 0 else (60, 110, 230), (255, 255, 255), borde=(20, 14, 10), radio=120), .4, alfa=True), g)
        pop(o, a + .3 + k * .3, 1.0)
    return dict(luz="exterior", p0=V(1, 19, 5.5), p1=V(1, 17, 5.2), f0=V(1, 2, 4.2), f1=V(1, 2, 4.4))

ESCENAS.update({"aereo": e_aereo, "ceremonia_salen": e_ceremonia_salen, "ceremonia_otros": e_ceremonia_otros, "ceremonia_patinete": e_ceremonia_patinete,
 "casa_madre": e_casa_madre, "casa_ahorros": e_casa_ahorros, "nolan_llega": e_nolan_llega, "nolan_fortachon": e_nolan_fortachon, "leo_turno": e_leo_turno,
 "bit_sale": e_bit_sale, "risas": e_risas, "familia_tejado": e_familia_tejado, "familia_cartas": e_familia_cartas, "sotano": e_sotano, "tuerto": e_tuerto,
 "reto": e_reto, "pelea": e_pelea, "medio_pixel": e_medio_pixel, "brilla": e_brilla, "ab": e_ab, "comenta": e_comenta})

# Segundas partes con otra voz: misma escena, otro plano
def e_casa_ahorros2(g, a, b, i):
    r = e_casa_ahorros(g, a, b, i); return dict(r, p0=V(-1.2, 7, 4.4), p1=V(-1.2, 6.2, 4.3), f0=V(-1.2, -.6, 4.2), f1=V(-1.2, -.6, 4.3))
def e_reto2(g, a, b, i):
    r = e_reto(g, a, b, i); return dict(r, p0=V(-2.6, 9, 4.6), p1=V(-2.6, 7.8, 4.5), f0=V(-2.6, 1, 4.2), f1=V(-2.6, 1, 4.3))
def e_tuerto2(g, a, b, i):
    r = e_tuerto(g, a, b, i); return dict(r, p0=V(-4.5, 8.5, 4.6), p1=V(-4.5, 7.6, 4.5), f0=V(-4.5, 0, 4.4), f1=V(-4.5, 0, 4.5))
ESCENAS.update({"casa_ahorros2": e_casa_ahorros2, "reto2": e_reto2, "tuerto2": e_tuerto2})
