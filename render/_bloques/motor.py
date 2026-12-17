# Motor de bloques (Blender, Cycles): convierte el plan.json de una historia del lote 3 en una animación 3D de personajes de bloques.
# Uso: python3 motor.py <carpeta_proyecto>   (con DESDE/HASTA/SALIDA en el entorno renderiza esos fotogramas)
import bpy, math, os, sys, json, hashlib
from mathutils import Vector
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import texturas as TX
P = os.path.abspath(sys.argv[-1]); PLAN = json.load(open(os.path.join(P, "plan.json"), encoding="utf8"))
FPS = 30; T = TX.T + "/"
TX.caras()

def rnd(i):
    x = math.sin((PLAN["semilla"] + 1) * 12.9898 + i * 78.233) * 43758.5453; return x - math.floor(x)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = PLAN["frames"]
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = int(os.environ.get("RES", "67"))
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = int(os.environ.get("MUESTRAS", "14")); sc.cycles.use_denoising = True; sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = .03
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1; sc.cycles.transmission_bounces = 2; sc.cycles.transparent_max_bounces = 6
sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 93
sc.render.use_persistent_data = True

def col(h, a=1):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [a]
MATS = {}
def mat(h, rough=.45, metal=0, emis=0):
    k = (h, rough, metal, emis)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new("m" + h); b = m.node_tree.nodes["Principled BSDF"] if m.node_tree else None
    if b is None: m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col(h); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emis: b.inputs["Emission Color"].default_value = col(h); b.inputs["Emission Strength"].default_value = emis
    MATS[k] = m; return m
IMGM = {}
def mat_img(ruta, rough=.5, alfa=False, emis=0):
    k = (ruta, alfa, emis)
    if k in IMGM: return IMGM[k]
    m = bpy.data.materials.new("i" + os.path.basename(ruta)); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes["Principled BSDF"]; t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(ruta)
    t.interpolation = "Cubic"
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if alfa: nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    if emis: nt.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emis
    IMGM[k] = m; return m
def mat_patron(tipo, c1, c2, escala=4, rough=.6, emis=0):
    m = bpy.data.materials.new("p" + tipo); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); out = None
    if tipo == "cuadros":
        n = nt.nodes.new("ShaderNodeTexChecker"); n.inputs["Scale"].default_value = escala; n.inputs["Color1"].default_value = col(c1); n.inputs["Color2"].default_value = col(c2)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); out = n.outputs["Color"]
    elif tipo in ("rayas", "rayos"):
        n = nt.nodes.new("ShaderNodeTexWave"); n.wave_type = "BANDS" if tipo == "rayas" else "RINGS"; n.inputs["Scale"].default_value = escala
        if tipo == "rayas": n.bands_direction = "DIAGONAL"
        n.wave_profile = "SAW"
        r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "CONSTANT"; r.color_ramp.elements[0].color = col(c1); r.color_ramp.elements[1].position = .5; r.color_ramp.elements[1].color = col(c2)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); nt.links.new(n.outputs["Fac"], r.inputs["Fac"]); out = r.outputs["Color"]
    elif tipo == "puntos":
        n = nt.nodes.new("ShaderNodeTexVoronoi"); n.inputs["Scale"].default_value = escala; n.inputs["Randomness"].default_value = 0
        n.feature = "DISTANCE_TO_EDGE" if False else "F1"
        r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "CONSTANT"; r.color_ramp.elements[0].color = col(c2); r.color_ramp.elements[1].position = .28; r.color_ramp.elements[1].color = col(c1)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); nt.links.new(n.outputs["Distance"], r.inputs["Fac"]); out = r.outputs["Color"]
    elif tipo == "papel":
        n = nt.nodes.new("ShaderNodeTexBrick"); n.inputs["Scale"].default_value = escala; n.inputs["Color1"].default_value = col(c1); n.inputs["Color2"].default_value = col(c1)
        n.inputs["Mortar"].default_value = col(c2); n.inputs["Mortar Size"].default_value = .01; n.offset = 0; n.squash = 1
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); out = n.outputs["Color"]
    else:  # ruido (asfalto, arena, nieve, hierba, madera)
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = escala; n.inputs["Detail"].default_value = 6
        r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = col(c1); r.color_ramp.elements[1].color = col(c2)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); nt.links.new(n.outputs["Fac"], r.inputs["Fac"]); out = r.outputs["Color"]
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .12; nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(out, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if emis: nt.links.new(out, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emis
    return m

MALLAS = {}
def _nuevo(clave, crear, m, padre, pos, rot, esc=None):
    """Crea la malla una sola vez (con el biselado ya aplicado) y la reutiliza en todos los objetos iguales."""
    me = MALLAS.get(clave)
    if me is None:
        o = crear(); dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.materials.clear()
        if m: me.materials.append(m)
        bpy.data.objects.remove(o, do_unlink=True); MALLAS[clave] = me
    o = bpy.data.objects.new("o", me); bpy.context.collection.objects.link(o)
    o.parent = padre; o.location = pos; o.rotation_euler = rot
    if esc: o.scale = esc
    return o
def _fin(o, m, bev, seg=3):
    if bev:
        md = o.modifiers.new("b", "BEVEL"); md.width = bev; md.segments = seg; md.limit_method = "NONE"
    for p in o.data.polygons: p.use_smooth = True
    if bev: o.modifiers.new("wn", "WEIGHTED_NORMAL")
    return o
def caja(dim, pos, m, bev=.05, padre=None, rot=(0, 0, 0), seg=3):
    dim = tuple(round(x, 3) for x in dim); bev = min(bev, min(dim) / 2 - .001) if bev else 0
    def crear():
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = dim
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return _fin(o, None, bev, seg)
    return _nuevo(("caja", dim, round(bev, 3), seg, m.name if m else ""), crear, m, padre, pos, rot)
def cilindro(r, h, pos, m, bev=.04, padre=None, rot=(0, 0, 0), v=40):
    def crear():
        bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h); o = bpy.context.object
        if bev: md = o.modifiers.new("b", "BEVEL"); md.width = bev; md.segments = 3; md.limit_method = "ANGLE"
        [setattr(p, "use_smooth", True) for p in o.data.polygons]; return o
    return _nuevo(("cil", round(r, 3), round(h, 3), round(bev, 3), v, m.name), crear, m, padre, pos, rot)
def esfera(r, pos, m, padre=None, sub=2, esc=(1, 1, 1)):
    def crear():
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r); return bpy.context.object
    return _nuevo(("esf", round(r, 3), sub, m.name), crear, m, padre, pos, (0, 0, 0), esc)
def plano(w, h, pos, m, padre=None, rot=(math.radians(90), 0, math.radians(180))):
    def crear():
        bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (w, h, 1)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return o
    return _nuevo(("pla", round(w, 3), round(h, 3), m.name), crear, m, padre, pos, rot)
def vacio(pos=(0, 0, 0), padre=None, nombre="g"):
    o = bpy.data.objects.new(nombre, None); bpy.context.collection.objects.link(o); o.parent = padre; o.location = pos; return o
def luz_area(pos, energia, tam=6, color=(1, 1, 1), padre=None, rot=(0, 0, 0)):
    d = bpy.data.lights.new("a", "AREA"); d.energy = energia; d.size = tam; d.color = color
    o = bpy.data.objects.new("a", d); bpy.context.collection.objects.link(o); o.parent = padre; o.location = pos; o.rotation_euler = rot; return o
def luz_punto(pos, energia, color=(1, .85, .6), padre=None, r=.3):
    d = bpy.data.lights.new("p", "POINT"); d.energy = energia; d.color = color; d.shadow_soft_size = r
    o = bpy.data.objects.new("p", d); bpy.context.collection.objects.link(o); o.parent = padre; o.location = pos; return o
def mira_a(o, objetivo):
    d = Vector(objetivo) - o.matrix_world.translation; o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

# ---------------- mundo: cielo y sol (se cambian por escena con claves) ----------------
w = bpy.data.worlds.new("cielo"); sc.world = w; w.use_nodes = True; nt = w.node_tree
sky = nt.nodes.new("ShaderNodeTexSky"); sky.sky_type = "MULTIPLE_SCATTERING"
try: sky.sun_elevation = math.radians(40); sky.sun_rotation = math.radians(160)
except Exception: pass
mixw = nt.nodes.new("ShaderNodeMixRGB"); mixw.inputs["Color2"].default_value = col("#0b0f24")
nt.links.new(sky.outputs["Color"], mixw.inputs["Color1"]); nt.links.new(mixw.outputs["Color"], nt.nodes["Background"].inputs["Color"])
BG = nt.nodes["Background"].inputs["Strength"]; MIXW = mixw.inputs["Fac"]
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(-25))); SOL = bpy.context.object; SOL.data.angle = math.radians(3); SOL.data.color = (1, .95, .88)

# ---------------- personajes ----------------
TIPOS = {
 "hombre": dict(ropa="#4f7cff", pelo="#3b2414", pant="#2c3550"), "mujer": dict(ropa="#ff5d8f", pelo="#6b3a1e", melena=1, pant="#3b3b46"),
 "chico": dict(ropa="#2ec27e", pelo="#1b1b1b", s=.85, pant="#2c3550"), "nina": dict(ropa="#ffb020", pelo="#a0522d", melena=1, s=.78, pant="#5a4fcf"),
 "policia": dict(ropa="#203a8f", pelo="#1b1b1b", gorra="#16285e", pant="#16285e"), "hacker": dict(ropa="#2b2b36", pelo="#111111", capucha="#3a3a4a", gafas=1),
 "cientifico": dict(ropa="#f4f4f4", pelo="#bbbbbb", gafas=1, bata=1), "vikingo": dict(ropa="#8b5a2b", pelo="#e3a04a", casco=1, barba="#e3a04a"),
 "astronauta": dict(ropa="#e8e8e8", pelo="#e8e8e8", escafandra=1, pant="#e8e8e8"), "pirata": dict(ropa="#9b2226", pelo="#1b1b1b", sombrero="#1b1b1b", barba="#2b1b10"),
 "samurai": dict(ropa="#7a1f2b", pelo="#111111", mono=1), "chef": dict(ropa="#ffffff", pelo="#3b2414", gorro=1), "cocinero": dict(ropa="#ffffff", pelo="#111111", gorro=1),
 "granjero": dict(ropa="#3d6fb6", pelo="#a0522d", sombrero="#d9b45a"), "ninja": dict(ropa="#1c1c28", pelo="#1c1c28", panuelo=1, pant="#1c1c28"),
 "robot": dict(robot=1, ropa="#9aa7b8", pant="#7d8899"), "zombi": dict(ropa="#5c6b3b", piel="#9bc48f", pelo="#2b2b1b", pant="#3b3a2a"),
 "abogado": dict(ropa="#2b2f3a", pelo="#777777", corbata="#c0392b", pant="#2b2f3a"), "jefe": dict(ropa="#1f2633", pelo="#555555", corbata="#ffd23f", pant="#1f2633"),
 "gamer": dict(ropa="#7b2ff7", pelo="#2b1b10", cascos=1), "abuelo": dict(ropa="#8d6e63", pelo="#ececec", gafas=1, barba="#ececec", pant="#5d4037"),
 "rey": dict(ropa="#6a1b9a", pelo="#8d5524", corona=1, barba="#8d5524"), "buzo": dict(ropa="#ffb020", pelo="#ffb020", escafandra=1, pant="#ffb020"),
 "payaso": dict(ropa="#e63946", pelo="#ff8c00", nariz=1, pant="#ffd23f"), "doctor": dict(ropa="#e9f5ff", pelo="#2b1b10", bata=1), "preso": dict(ropa="#ff8c1a", pelo="#3b2414", pant="#ff8c1a"),
 "artista": dict(ropa="#118ab2", pelo="#1b1b1b", boina=1), "cowboy": dict(ropa="#a0522d", pelo="#5a3a1a", sombrero="#7b4a1e", barba="#5a3a1a"),
 "turista": dict(ropa="#ffd23f", pelo="#c68642", camara=1), "fantasma": dict(fantasma=1), "esqueleto": dict(esqueleto=1),
}
ROPAS = ["#4f7cff", "#2ec27e", "#ff5d8f", "#ffb020", "#9b5de5", "#00b4d8", "#e63946", "#6c757d"]
PIEL = "#f5c936"
CARAS = ["normal", "susto", "feliz", "chula", "triste", "ko", "seria"]

def cara_curva(padre, k, z=.68, nombre_tex=None):
    m = mat_img(T + f"cara_{nombre_tex or k}.png", .45, alfa=True)
    def crear():
        bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object
        o.scale = (1.05, 1.05, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.subdivide(number_cuts=10); bpy.ops.object.mode_set(mode="OBJECT")
        for v in o.data.vertices:
            x, y = v.co.x, v.co.y; a = x / .627; v.co.x = .627 * math.sin(a); v.co.z = y; v.co.y = .627 * math.cos(a)
        [setattr(p, "use_smooth", True) for p in o.data.polygons]; return o
    return _nuevo(("cara", m.name), crear, m, padre, (0, .002, z), (0, 0, 0))

def personaje(tipo, var=0):
    Tp = dict(TIPOS.get(tipo, TIPOS["hombre"]))
    if var and tipo in ("hombre", "mujer", "chico", "nina"): Tp["ropa"] = ROPAS[var % len(ROPAS)]
    s = Tp.get("s", 1); piel = Tp.get("piel", PIEL)
    if Tp.get("robot"): piel = "#b8c2d0"
    if Tp.get("esqueleto"): piel = "#f1ede2"; Tp["ropa"] = "#f1ede2"; Tp["pant"] = "#f1ede2"
    if Tp.get("fantasma"): piel = "#f4f7ff"; Tp["ropa"] = "#f4f7ff"; Tp["pant"] = "#f4f7ff"
    ropa = mat(Tp["ropa"], .5); pmat = mat(Tp.get("pant", "#2c3550"), .6); pm = mat(Tp.get("pelo", "#3b2414"), .55); mp = mat(piel, .4 if not Tp.get("robot") else .25, .5 if Tp.get("robot") else 0)
    raiz = vacio(nombre="pj_" + tipo); escala = vacio(padre=raiz); escala.scale = (s, s, s)
    cad = vacio((0, 0, 2.0), escala)
    caja((2.0, 1.0, 2.0), (0, 0, 1.0), ropa, .08, cad)
    if Tp.get("bata"): caja((2.08, 1.06, 2.3), (0, -.01, .9), mat("#ffffff", .5), .08, cad)
    if Tp.get("corbata"): caja((.3, .08, 1.1), (0, .53, 1.25), mat(Tp["corbata"], .4), .04, cad)
    if Tp.get("capucha"): caja((1.5, .6, .7), (0, -.55, 1.85), mat(Tp["capucha"], .6), .2, cad)
    cuello = vacio((0, 0, 2.0), cad)
    if Tp.get("robot"):
        caja((1.3, 1.2, 1.2), (0, 0, .66), mp, .14, cuello); plano(.95, .8, (0, .605, .7), mat_img(T + "cara_robot.png", .3, alfa=True, emis=1.5), cuello)
        cilindro(.05, .5, (0, 0, 1.45), mat("#555555"), 0, cuello); esfera(.12, (0, 0, 1.72), mat("#ff4d4d", .3, emis=3), cuello)
        caras = {}
    else:
        cilindro(.62, 1.2, (0, 0, .68), mp, .17, cuello, v=48)
        caras = {k: cara_curva(cuello, k) for k in CARAS}
        pelo = Tp.get("pelo")
        if Tp.get("esqueleto") or Tp.get("fantasma") or Tp.get("escafandra") or Tp.get("casco") or Tp.get("mono"): pass
        elif Tp.get("melena"):
            caja((1.42, 1.42, .45), (0, -.04, 1.3), pm, .16, cuello); caja((1.44, .55, 1.4), (0, -.5, .72), pm, .18, cuello)
        else:
            caja((1.38, 1.38, .42), (0, -.04, 1.3), pm, .16, cuello); caja((1.38, .35, .85), (0, -.55, .95), pm, .14, cuello)
            caja((1.3, .42, .3), (0, .42, 1.25), pm, .12, cuello)
        if Tp.get("mono"): caja((1.3, 1.3, .3), (0, -.05, 1.33), pm, .12, cuello); esfera(.25, (0, -.25, 1.6), pm, cuello)
        if Tp.get("barba"): caja((1.18, .3, .5), (0, .55, .28), mat(Tp["barba"], .6), .14, cuello)
        if Tp.get("gafas"):
            for x in (-.28, .28): cilindro(.2, .06, (x, .66, .76), mat("#1b1b1b", .3), .01, cuello, rot=(math.radians(90), 0, 0), v=24)
        if Tp.get("gorra"): cilindro(.7, .35, (0, 0, 1.42), mat(Tp["gorra"], .5), .06, cuello); caja((1.2, .7, .08), (0, .7, 1.3), mat(Tp["gorra"], .5), .03, cuello)
        if Tp.get("sombrero"): cilindro(1.05, .1, (0, 0, 1.36), mat(Tp["sombrero"], .6), .03, cuello); cilindro(.66, .55, (0, 0, 1.64), mat(Tp["sombrero"], .6), .06, cuello)
        if Tp.get("gorro"): cilindro(.62, .9, (0, 0, 1.75), mat("#ffffff", .7), .2, cuello)
        if Tp.get("boina"): cilindro(.75, .2, (0, -.05, 1.38), mat("#c0392b", .7), .09, cuello, rot=(0, math.radians(10), 0))
        if Tp.get("corona"):
            for k in range(6):
                a = k / 6 * math.tau; caja((.28, .28, .45), (math.cos(a) * .48, math.sin(a) * .48, 1.5), mat("#ffc93c", .25, 1), .05, cuello)
            cilindro(.62, .2, (0, 0, 1.36), mat("#ffc93c", .25, 1), .05, cuello)
        if Tp.get("casco"):
            cilindro(.7, .55, (0, 0, 1.4), mat("#9aa7b8", .3, .8), .15, cuello)
            for sg in (-1, 1): caja((.25, .25, .8), (sg * .85, 0, 1.6), mat("#f1ede2", .5), .1, cuello, rot=(0, math.radians(-sg * 30), 0))
        if Tp.get("escafandra"): esfera(1.0, (0, 0, .75), mat("#bfe6ff", .05), cuello, 3).data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Alpha"].__setattr__("default_value", .25)
        if Tp.get("panuelo"): caja((1.3, .2, .5), (0, .58, .35), mat("#1c1c28", .6), .1, cuello)
        if Tp.get("nariz"): esfera(.18, (0, .66, .62), mat("#ff2d2d", .3), cuello)
        if Tp.get("cascos"): cilindro(.75, .14, (0, 0, 1.0), mat("#111111", .4), .05, cuello, rot=(0, math.radians(90), 0))
    brazos = {}
    for lado, sg in (("i", -1), ("d", 1)):
        h = vacio((sg * 1.5, 0, 1.75), cad)
        caja((1.0, 1.0, 1.55), (0, 0, -.62), ropa if not Tp.get("bata") else mat("#ffffff", .5), .08, h)
        caja((.96, .96, .55), (0, 0, -1.62), mp, .12, h)
        brazos[lado] = h
    if Tp.get("camara"): caja((.8, .5, .55), (0, .7, -1.3), mat("#222222", .3), .08, brazos["d"])
    piernas = {}
    for lado, sg in (("i", -1), ("d", 1)):
        p = vacio((sg * .5, 0, 0), cad)
        caja((.98, 1.0, 1.75), (0, 0, -.88), pmat, .08, p); caja((1.0, 1.15, .3), (0, .06, -1.85), mat("#22232a", .4), .08, p)
        piernas[lado] = p
    return dict(raiz=raiz, cad=cad, cuello=cuello, caras=caras, b=brazos, p=piernas, s=s, tipo=tipo)

# ---------------- animación ----------------
def F(t): return int(round(t * FPS)) + 1
def kf(o, prop, claves, interp=None):
    for t, v in claves:
        setattr(o, prop, v); o.keyframe_insert(prop, frame=F(t))
def kr(o, claves): kf(o, "rotation_euler", [(t, tuple(math.radians(a) for a in v)) for t, v in claves])
VIS = []  # (objeto, f0, f1) se ocultan fuera de su escena
def cara(P_, claves):
    for t, k in claves:
        for n, o in P_["caras"].items():
            o.hide_render = (n != k); o.keyframe_insert("hide_render", frame=F(t))

def anima_persona(P_, t0, t1, mod, desde, idx, mira=0):
    """Entra andando desde un lado y hace su gesto hasta t1."""
    R = P_["raiz"]; L = R.location.copy(); dur = t1 - t0
    ent = .8 if mod != "ko" else 0
    x0 = L.x + desde * 7
    giro_ent = -90 * desde
    if ent:
        kf(R, "location", [(t0, (x0, L.y, L.z)), (t0 + ent, tuple(L))]); kr(R, [(t0, (0, 0, giro_ent)), (t0 + ent - .15, (0, 0, giro_ent * .6)), (t0 + ent + .15, (0, 0, mira))])
        n = 6
        for k in range(n + 1):
            tt = t0 + k * ent / n; a = 35 * (1 if k % 2 else -1) * (0 if k == n else 1)
            kr(P_["p"]["i"], [(tt, (a, 0, 0))]); kr(P_["p"]["d"], [(tt, (-a, 0, 0))])
            kr(P_["b"]["i"], [(tt, (-a * .8, 0, -5))]); kr(P_["b"]["d"], [(tt, (a * .8, 0, 5))])
    else:
        kf(R, "location", [(t0, tuple(L))])
    ta = t0 + ent; f0 = mod or "habla"
    caramap = {"salta": "feliz", "baila": "feliz", "saluda": "feliz", "miedo": "susto", "sorpresa": "susto", "triste": "triste", "ko": "ko", "habla": "normal"}
    cara(P_, [(t0, "normal"), (ta, caramap.get(f0, "normal"))] if P_["caras"] else [])
    if f0 == "ko":
        kr(R, [(t0, (-88, 0, mira))]); kf(R, "location", [(t0, (L.x, L.y + 2.0, L.z + .55))]); return
    pasos = max(2, int((t1 - ta) / .1))
    for k in range(pasos + 1):
        tt = ta + k * (t1 - ta) / pasos; u = tt - ta; z = L.z
        bi = (0, 0, -6); bd = (0, 0, 6); pi = (0, 0, 0); pd = (0, 0, 0); cu = (0, 0, math.sin(u * 1.3 + idx) * 6); cad = (0, 0, 0); rot = (0, 0, mira)
        if f0 == "salta":
            z += abs(math.sin(u * 5.2)) * 1.5; bi = (-150, 0, -25); bd = (-150, 0, 25); pi = (-20 * abs(math.sin(u * 5.2)), 0, 0); pd = pi
        elif f0 == "baila":
            ph = math.sin(u * 7); z += abs(math.sin(u * 7)) * .35; bi = (-90 + ph * 60, 0, -20); bd = (-90 - ph * 60, 0, 20); rot = (0, 0, mira + ph * 18); pi = (ph * 25, 0, 0); pd = (-ph * 25, 0, 0); cu = (0, 0, ph * 10)
        elif f0 == "saluda":
            bd = (-175, 0, 15 + math.sin(u * 9) * 22); bi = (0, 0, -6)
        elif f0 == "miedo":
            tb = math.sin(u * 45) * 2.5; rot = (0, 0, mira + tb); bi = (-150, 0, -35); bd = (-150, 0, 35); cad = (-6, 0, 0)
        elif f0 == "sorpresa":
            e = min(1, u / .25); bi = (-155 * e, 0, -25 * e); bd = (-155 * e, 0, 25 * e); cad = (-5 * e, 0, 0)
        elif f0 == "triste":
            cu = (14, 0, 0); cad = (8, 0, 0); bi = (8, 0, -4); bd = (8, 0, 4)
        else:  # habla: gestos de manos suaves
            g = math.sin(u * 2.1 + idx * 1.7); g2 = math.sin(u * 1.6 + idx)
            bd = (-35 - 30 * max(0, g), 0, 10 + 8 * g2); bi = (-10 - 25 * max(0, -g), 0, -8 - 6 * g2)
        kf(R, "location", [(tt, (L.x, L.y, z))]); kr(R, [(tt, rot)])
        kr(P_["b"]["i"], [(tt, bi)]); kr(P_["b"]["d"], [(tt, bd)]); kr(P_["p"]["i"], [(tt, pi)]); kr(P_["p"]["d"], [(tt, pd)])
        kr(P_["cuello"], [(tt, cu)]); kr(P_["cad"], [(tt, cad)])

# ---------------- cosas (3D sencillas o pegatinas) ----------------
EMO = {"dinero": "💶", "pila_oro": "💰", "trofeo": "🏆", "dado": "🎲", "claqueta": "🎬", "telefono": "📱", "corazon": "❤️", "sello": "✅", "libro": "📖", "estrella": "⭐",
 "sobre": "✉️", "brote": "🌱", "interrogacion": "❓", "exclamacion": "❗", "coche": "🚗", "grafica": "📈", "globo": "🎈", "cohete": "🚀", "calavera": "💀", "reloj": "⏰",
 "pizarra": "📋", "ventana_error": "⚠️", "microfono": "🎤", "ganso": "🪿", "gato": "🐈", "gema": "💎", "engranaje": "⚙️", "medalla": "🏅", "arcade": "🕹️", "espada": "⚔️",
 "bicho": "🐛", "tele": "📺", "bombilla": "💡", "maleta": "🧳", "camara": "📷", "tarta": "🎂", "avion": "✈️", "perro": "🐕", "pizza": "🍕", "fuego": "🔥", "llave": "🔑",
 "martillo": "🔨", "hacha": "🪓", "guitarra": "🎸", "escudo": "🛡️", "huevo": "🥚", "nube_lluvia": "🌧️", "ovni": "🛸", "pasaporte": "🛂", "pico": "⛏️", "planta": "🪴",
 "regadera": "🚿", "zapatilla": "👟", "barco": "⛵", "camion": "🚚", "boli": "🖊️", "carta": "🃏", "carta_poker": "🃏", "olla": "🍲", "jaula": "🔒", "rejas": "🔒",
 "policia_coche": "🚓", "cama": "🛏️", "consola": "🎮", "ordenador": "💻", "portatil": "💻", "caja": "📦", "cajas": "📦", "submarino_fondo": "🐠", "ascensor_botones": "🛗",
 "dados": "🎲", "monedas": "🪙", "lupa": "🔍", "corona": "👑", "isla": "🏝️", "planeta": "🪐", "zombis": "🧟", "secreto": "🤫", "chat_movil": "💬", "chat_radio": "📻",
 "glitch": "👾", "revelado": "✨", "ladron": "🦹", "herramientas": "🛠️", "balanza": "⚖️", "banco": "🏦", "servidores": "🖥️", "disquete": "💾", "laboratorio": "🧪",
 "juzgado": "⚖️", "dibujo_infantil": "🖍️", "espacio": "🌌", "fogata": "🔥", "nieve": "❄️", "titular": "📰", "calendario": "📅", "contador": "🔢", "caminos": "🔀",
 "ficha": "🪪", "reloj_arena": "⏳", "teclado": "⌨️", "cable": "🔌", "maquina_tiempo": "⏱️", "paleta_color": "🎨", "velocimetro": "🏎️", "volcan": "🌋", "estadio": "🏟️",
 "huella": "👆", "trofeo_": "🏆", "cartas": "🃏", "submarino": "🐟", "casco": "⛑️", "consola_portatil": "🎮", "consola_retro": "🕹️", "consola_nueva": "🎮", "grafica_baja": "📉",
 "grafica_sube": "📈", "burbuja": "🫧", "ordenador_viejo": "🖥️", "pantalla_error": "⚠️", "llamas": "🔥", "estudio_lejano": "🏢", "rascacielos": "🏙️", "ciudad_crece": "🏗️"}
PEGA = []  # pegatinas que miran a la cámara

def _lineas(s):
    if len(s) <= 13 or " " not in s: return [s]
    pal = s.split(); mejor = None
    for k in range(1, len(pal)):
        a_, b_ = " ".join(pal[:k]), " ".join(pal[k:]); d = max(len(a_), len(b_))
        if mejor is None or d < mejor[0]: mejor = (d, [a_, b_])
    return mejor[1]
def cosa(n, x_txt, padre, grande=1.0):
    g = vacio(padre=padre); s = grande
    if n == "cartel":
        caja((3.6, .25, 2.2), (0, 0, 3.0), mat("#7a4a28", .7), .06, g); cilindro(.12, 2.0, (0, -.15, 1.0), mat("#5a3a1e", .7), .02, g)
        plano(3.3, 1.9, (0, .14, 3.0), mat_img(TX.texto_img(f"cartel_{abs(hash(x_txt))}.png", _lineas((x_txt or "¡OJO!").replace("_", " ")), 1024, 600, (255, 248, 230)), .6), g)
    elif n in ("ordenador", "portatil"):
        caja((2.2, 1.2, 1.0), (0, 0, .5), mat("#8a5a34", .6), .05, g)  # mesa
        caja((1.9, .14, 1.25), (0, -.1, 1.75), mat("#22252e", .3), .05, g)
        pant = x_txt.replace("_", " ") if x_txt else ""
        plano(1.7, 1.05, (0, -.02, 1.75), mat_img(TX.texto_img(f"pant_{abs(hash(pant))}.png", pant or "▶", 800, 500, (40, 120, 230), (255, 255, 255)), .3, emis=1.2) if pant else mat("#3d8bfd", .2, emis=1.2), g)
        caja((1.6, .6, .06), (0, .35, 1.03), mat("#d9dce3", .4), .02, g)
    elif n == "consola":
        caja((1.8, 1.0, .5), (0, 0, .25), mat("#1d1f27", .3), .1, g); caja((.9, .5, .25), (0, .6, .62), mat("#ffffff", .35), .1, g)
    elif n in ("dinero", "pila_oro", "monedas"):
        for k in range(9):
            a = k * 2.4; r = .3 + .25 * (k % 3)
            for j in range(3 + k % 3): cilindro(.4, .12, (math.cos(a) * r * 1.6, math.sin(a) * r, .06 + j * .13), mat("#ffc93c", .2, 1), .02, g, v=24)
    elif n in ("caja", "cajas"):
        for k in range(1 if n == "caja" else 3):
            caja((1.4, 1.4, 1.2), ((k - (0 if n == "caja" else 1)) * .9, 0, .6 + (1.2 if k == 1 and n == "cajas" else 0)), mat("#c68b4e", .7), .06, g)
    elif n == "tele":
        caja((2.6, .3, 1.6), (0, 0, 1.6), mat("#15161a", .25), .06, g); caja((2.0, .8, .8), (0, 0, .4), mat("#6b4a2e", .6), .06, g)
        plano(2.4, 1.4, (0, .16, 1.6), mat("#4fb3ff", .2, emis=1.5), g)
    else:
        e = EMO.get(n, "⭐"); ruta = TX.emoji(e)
        p = plano(2.7, 2.7, (0, 0, 2.3), mat_img(ruta, .5, alfa=True), g); PEGA.append(p); s *= 1.0
        if x_txt:
            plano(2.6, .9, (0, .05, 3.1), mat_img(TX.texto_img(f"chapa_{abs(hash(x_txt))}.png", x_txt.replace("_", " "), 900, 300, (255, 210, 63), radio=80), .5, alfa=True), g)
    g.scale = (s, s, s); return g

# ---------------- lugares ----------------
PAL_PLANO = {"plano_cuadros": ("cuadros", "#ff6b6b", "#ffd166"), "plano_rayos": ("rayos", "#ffd23f", "#ffb020"), "plano_papel": ("papel", "#fff6e0", "#b9c7e8"),
 "plano_neon": ("neon", "#1a1033", "#ff3df0"), "plano_puntos": ("puntos", "#4f7cff", "#7aa0ff"), "plano_rayas": ("rayas", "#2ec27e", "#5fe0a0"),
 "plano_cielo": ("cielo", "#8fd3ff", "#ffffff"), "plano_fuego": ("fuego", "#ff5a1f", "#ffb020"), "plano_espacio": ("espacio", "#0b0f24", "#ffffff")}
OTRAS_PAL = [("cuadros", "#9b5de5", "#c7a6ff"), ("rayas", "#00b4d8", "#7ee0f2"), ("puntos", "#ff5d8f", "#ffa3c0"), ("rayos", "#2ec27e", "#ffd23f")]
EXTERIOR = {"plaza", "callejon", "azotea", "feria", "jardin", "granja", "campo_futbol", "pantanal", "playa", "desierto", "bosque_noche", "cima", "nieve_pueblo", "castillo",
            "luna", "cubierta", "templo", "plano_cielo"}
NOCHE = {"bosque_noche", "luna", "callejon"}

def suelo_y_luces_estudio(g, c1, c2, tipo, ancho=34):
    if tipo == "neon":
        caja((ancho, 24, .4), (0, -4, -.2), mat("#120a24", .35), 0, g); caja((ancho, .4, 22), (0, -12, 11), mat("#160d2e", .5), 0, g)
        for k in range(-3, 4):
            caja((.25, .3, 18), (k * 4.2, -11.7, 10), mat(["#ff3df0", "#3dd6ff", "#ffd23f"][k % 3], .3, emis=6), .05, g)
        caja((ancho, .3, .25), (0, -11.6, .5), mat("#3dd6ff", .3, emis=5), 0, g)
        luz_area((0, 6, 12), 2500, 12, (1, .8, 1), g, (math.radians(-40), 0, 0)); return
    if tipo == "espacio":
        caja((ancho, 24, .4), (0, -4, -.2), mat("#2a2e3f", .8), 0, g)
        for k in range(60):
            esfera(.06 + .06 * rnd(k), ((rnd(k * 3) - .5) * 60, -30 - rnd(k * 5) * 10, rnd(k * 7) * 40), mat("#ffffff", .5, emis=12), g, 1)
        esfera(5, (12, -40, 22), mat("#ff9f43", .6), g, 3); luz_area((0, 6, 12), 1800, 12, (.85, .9, 1), g, (math.radians(-40), 0, 0)); return
    if tipo == "cielo":
        caja((80, 60, .4), (0, -10, -.2), mat_patron("ruido", "#59b94a", "#6fcf5a", 8, .8), 0, g)
        for k in range(6):
            x = (rnd(k) - .5) * 50; z = 14 + rnd(k + 9) * 10
            for dx, dz, ww in ((0, 0, 7), (3, 1.3, 5), (-3, 1, 5)): caja((ww, 3, 2), (x + dx, -35, z + dz), mat("#ffffff", .9), .7, g)
        return
    if tipo == "fuego":
        caja((ancho, 24, .4), (0, -4, -.2), mat("#3a1a10", .6), 0, g); caja((ancho, .4, 22), (0, -12, 11), mat_patron("ruido", "#ff5a1f", "#ffd23f", 2, .6, emis=1.2), 0, g)
        luz_area((0, 6, 12), 2200, 12, (1, .75, .55), g, (math.radians(-40), 0, 0)); return
    # estudio con fondo de patrón: suelo y pared curvos
    m = mat_patron(tipo, c1, c2, {"cuadros": .9, "rayas": 1.2, "rayos": 1.6, "puntos": 1.4, "papel": 1.2}.get(tipo, 1), .55)
    caja((ancho, 24, .4), (0, -4, -.2), m, 0, g); caja((ancho, .4, 26), (0, -12, 13), m, 0, g)
    luz_area((0, 6, 12), 2000, 14, (1, .97, .92), g, (math.radians(-40), 0, 0)); luz_area((-10, 0, 6), 500, 6, (.9, .95, 1), g, (0, math.radians(-70), 0))

def edificio(g, x, y, ancho, alto, color, rot=0):
    e = vacio((x, y, 0), g); e.rotation_euler = (0, 0, rot)
    caja((ancho, 5, alto), (0, 0, alto / 2), mat(color, .75), .08, e)
    vid = mat("#9fc7e0", .08)
    for p in range(max(1, int((alto - 3.5) / 2.6))):
        n = max(1, int(ancho / 2.3))
        for k in range(n):
            xx = -ancho / 2 + ancho * (k + .5) / n
            caja((1.25, .12, 1.45), (xx, 2.53, 4.6 + p * 2.6), mat("#f1efe8", .5), .02, e); caja((1.05, .1, 1.25), (xx, 2.56, 4.6 + p * 2.6), vid, .01, e)
    caja((ancho + .3, 5.3, .35), (0, 0, alto), mat("#e9e6de", .6), .05, e)
def arbol(g, x, y, s=1, hoja="#3f9d48", pino=False):
    caja((.4 * s, .4 * s, 2.2 * s), (x, y, 1.1 * s), mat("#7a5232", .8), .04, g)
    if pino:
        for k, ww in enumerate((2.6, 1.9, 1.2)): caja((ww * s, ww * s, .9 * s), (x, y, (2.3 + k * .9) * s), mat(hoja, .7), .1, g)
    else: esfera(1.35 * s, (x, y, 2.9 * s), mat(hoja, .65), g, 1, (1, 1, 1.12))

def cuarto(g, pared, suelo, suelo2="#000000", tipo_suelo="ruido", luz=(1, .95, .85), energia=1600, ventana=True):
    caja((30, 22, .4), (0, -4, -.2), mat_patron(tipo_suelo, suelo, suelo2 if suelo2 != "#000000" else suelo, 3 if tipo_suelo == "cuadros" else 6, .55), 0, g)
    caja((30, .5, 14), (0, -9, 7), mat(pared, .85), 0, g); caja((.5, 22, 14), (-12, -2, 7), mat(pared, .85), 0, g); caja((.5, 22, 14), (12, -2, 7), mat(pared, .85), 0, g)
    caja((30, .6, .5), (0, -8.6, .25), mat("#f1efe8", .5), .03, g)
    if ventana:
        for x in (-6, 6):
            caja((3.6, .3, 3.2), (x, -8.7, 6.5), mat("#f1efe8", .5), .04, g); plano(3.2, 2.8, (x, -8.5, 6.5), mat("#cfe8ff", .2, emis=2.2), g)
    luz_area((0, 7, 11), energia, 12, luz, g, (math.radians(-45), 0, 0)); luz_area((0, -4, 13), energia * .35, 10, luz, g, (0, 0, 0))

def mesa(g, x, y, color="#8a5a34", ordenador=True):
    caja((3.0, 1.6, .2), (x, y, 1.9), mat(color, .55), .04, g)
    for dx in (-1.3, 1.3): caja((.2, 1.4, 1.8), (x + dx, y, .9), mat("#4a4f5c", .4), .03, g)
    if ordenador:
        caja((1.5, .1, 1.0), (x, y - .4, 2.65), mat("#1d1f27", .3), .04, g); plano(1.35, .85, (x, y - .34, 2.65), mat("#4fb3ff", .25, emis=1.3), g)

def lugar(nombre, g):
    """Monta el decorado en el grupo g (origen en el suelo, la cámara mira hacia -Y). Devuelve el tipo de luz del sitio."""
    n = nombre
    if n.startswith("plano_") or n not in LUGARES:
        tipo, c1, c2 = PAL_PLANO.get(n, OTRAS_PAL[int(rnd(len(n)) * 4)]); suelo_y_luces_estudio(g, c1, c2, tipo)
        return "espacio" if tipo == "espacio" else ("exterior" if tipo == "cielo" else "interior")
    return LUGARES[n](g)

def L_oficina(g, jefe=False):
    cuarto(g, "#dfe6ee", "#9aa3ad", tipo_suelo="ruido")
    for x in (-8, 8): mesa(g, x, -5)
    if jefe: caja((6, 2, 1.0), (0, -6.5, .5), mat("#6b4a2e", .5), .06, g)
    for x in (-10.5, 10.5): caja((1, 1, 1.2), (x, -7.5, .6), mat("#c0703a", .6), .1, g); esfera(.9, (x, -7.5, 1.8), mat("#3f9d48", .6), g, 1)
    return "interior"
def L_salon(g):
    cuarto(g, "#f2e2c4", "#b07a4a", tipo_suelo="ruido")
    caja((7, 2.2, 1.2), (0, -7.2, .6), mat("#4f7cff", .7), .25, g); caja((7, .8, 1.8), (0, -8.2, 1.4), mat("#4f7cff", .7), .25, g)
    caja((5, .3, 2.8), (-7.5, -8.4, 4.5), mat("#15161a", .25), .05, g); plano(4.6, 2.5, (-7.5, -8.2, 4.5), mat("#4fb3ff", .2, emis=1.6), g)
    caja((6, 4, .06), (0, -3, .04), mat("#c0392b", .9), .02, g); return "interior"
def L_aula(g):
    cuarto(g, "#fff3d6", "#c69c6d"); caja((10, .2, 4), (0, -8.6, 5.5), mat("#2f4f3a", .8), .04, g)
    for x in (-8, 8): mesa(g, x, -4.5, "#c69c6d", False)
    return "interior"
def L_hospital(g):
    cuarto(g, "#e3f5f1", "#d9e7e5", "#c8dcda", "cuadros")
    for x in (-8, 8): caja((3, 5, 1.2), (x, -6, 1.2), mat("#ffffff", .6), .2, g); caja((3, 1.2, .6), (x, -8, 2.0), mat("#9fd3ff", .6), .2, g)
    caja((.5, .5, 4), (10.8, -6, 2), mat("#c0c6cc", .3, .8), .1, g); return "interior"
def L_taller(g):
    cuarto(g, "#7d8a99", "#55595f", ventana=False, energia=1800)
    caja((8, 2, 2), (0, -7.5, 1), mat("#8a5a34", .6), .05, g)
    for k in range(4): cilindro(.8, .5, (-9 + k * .2, -6, .25 + k * .5), mat("#1b1b1d", .7), .05, g)
    caja((6, .2, 4), (0, -8.6, 5), mat("#c69c6d", .7), .02, g); return "interior"
def L_sotano(g):
    cuarto(g, "#56606b", "#3b4148", ventana=False, energia=500, luz=(1, .8, .55))
    for k in range(3): cilindro(.25, 30, (0, -8.2, 10 - k * .8), mat("#8a8f96", .3, .8), .02, g, rot=(0, math.radians(90), 0))
    for x in (-9, 8): caja((2, 2, 2), (x, -6.5, 1), mat("#c68b4e", .7), .06, g)
    luz_punto((0, -3, 9), 900, (1, .75, .45), g); esfera(.3, (0, -3, 9.4), mat("#ffd9a0", .2, emis=15), g); return "interior"
def L_cocina(g, bar=False):
    cuarto(g, "#fbe9d0", "#ffffff", "#2b2b36", "cuadros")
    caja((22, 2, 2.2), (0, -7.6, 1.1), mat("#c0392b" if bar else "#e8e8e8", .4), .06, g); caja((22, 2.2, .2), (0, -7.6, 2.3), mat("#f1efe8", .3), .03, g)
    if bar:
        for x in (-6, -2, 2, 6): cilindro(.6, .2, (x, -5, 2.0), mat("#2b2b36", .4), .05, g); cilindro(.12, 2, (x, -5, 1.0), mat("#9aa7b8", .3, .8), .02, g)
    return "interior"
def L_recreativos(g):
    cuarto(g, "#1a1033", "#120a24", "#2a1a4a", "cuadros", (1, .7, 1), 900, False)
    for k, x in enumerate((-9, -5.5, 5.5, 9)):
        caja((2.4, 2, 4.6), (x, -7, 2.3), mat(["#e63946", "#4f7cff", "#2ec27e", "#ffb020"][k], .4), .1, g)
        plano(1.9, 1.5, (x, -5.95, 3.4), mat(["#ff3df0", "#3dd6ff", "#ffd23f", "#7CFF6B"][k], .2, emis=4), g)
    caja((30, .3, .3), (0, -8.6, 9), mat("#ff3df0", .3, emis=6), 0, g); return "interior"
def L_tienda(g):
    cuarto(g, "#2f3446", "#d7d2c8", ventana=False)
    for x in (-8.5, 8.5):
        for z in (1.5, 3.5, 5.5):
            caja((5, 1.6, .2), (x, -7.8, z), mat("#f1efe8", .5), .03, g)
            for k in range(5): caja((.7, .9, 1.2), (x - 2 + k, -7.8, z + .7), mat(ROPAS[(k + int(z)) % 8], .4), .06, g)
    caja((6, 1.6, 2.2), (0, -6, 1.1), mat("#ffd23f", .4), .08, g); return "interior"
def L_escenario(g, rodaje=False):
    cuarto(g, "#2a1a2e", "#4a2c1c", ventana=False, energia=700, luz=(1, .85, .7))
    caja((22, 10, 1.0), (0, -5, .5), mat("#6b3a1e", .5), .05, g)
    for x in (-11, 11): caja((3, 1, 13), (x, -8, 6.5), mat("#a4161a", .8), .3, g)
    caja((30, 1, 3), (0, -8, 12.5), mat("#a4161a", .8), .3, g)
    for x in (-5, 5): luz_area((x, 2, 10), 900, 2, (1, .9, .75), g, (math.radians(-50), 0, 0))
    if rodaje:
        caja((1.2, 1.6, 1), (9, 2, 4), mat("#1b1b1d", .3), .1, g); cilindro(.08, 4, (9, 2, 2), mat("#555555", .3), 0, g)
    return "interior"
def L_museo(g):
    cuarto(g, "#efe8dc", "#d6c8b0", "#bfae90", "cuadros")
    for x in (-8, 8): caja((2, 2, 2.2), (x, -6.5, 1.1), mat("#ffffff", .5), .05, g); esfera(.8, (x, -6.5, 2.9), mat("#ffc93c", .2, 1), g, 2)
    for x in (-4, 4): caja((3, .2, 2.4), (x, -8.6, 5.5), mat("#c68b4e", .6), .05, g)
    return "interior"
def L_carcel(g):
    cuarto(g, "#8a8f96", "#6b7079", ventana=False, energia=1000)
    for k in range(-14, 15): cilindro(.12, 12, (k * .9, -6, 6), mat("#3a3f47", .3, .9), 0, g)
    return "interior"
def L_metro(g):
    cuarto(g, "#d9e2ea", "#c9ced6", ventana=False)
    caja((26, 3, 4.2), (0, -7.5, 2.4), mat("#e8e8e8", .3, .3), .5, g)
    for x in range(-10, 12, 4): plano(2.6, 1.6, (x, -5.95, 3.2), mat("#9fd3ff", .1, emis=1), g)
    caja((26, .2, .5), (0, -5.95, 1.3), mat("#e63946", .4), .02, g); return "interior"
def L_aeropuerto(g):
    cuarto(g, "#eef2f6", "#c9ced6", "#b0b8c2", "cuadros"); caja((10, 2, 2), (0, -7, 1), mat("#4f7cff", .4), .1, g)
    caja((8, .3, 2.4), (0, -8.6, 6), mat("#1b1b1d", .3), .05, g); plano(7.5, 2, (0, -8.4, 6), mat("#ffd23f", .3, emis=2), g); return "interior"
def L_ascensor(g):
    caja((14, 14, .4), (0, -4, -.2), mat("#8a8f96", .3, .8), 0, g); caja((14, .5, 14), (0, -6, 7), mat("#c0c6cc", .25, .9), 0, g)
    for x in (-7, 7): caja((.5, 14, 14), (x, -2, 7), mat("#c0c6cc", .25, .9), 0, g)
    luz_area((0, 0, 11), 1400, 6, (1, .95, .9), g); return "interior"
def L_cabana(g):
    cuarto(g, "#8b5a2b", "#6b4423", energia=900, luz=(1, .85, .6))
    for z in range(0, 13, 1): caja((30, .55, .5), (0, -8.7, z + .25), mat("#7a4a28" if z % 2 else "#8b5a2b", .8), .2, g)
    caja((4, 1.5, 3), (0, -7.8, 1.5), mat("#6b7079", .8), .1, g); luz_punto((0, -6.8, 1.0), 400, (1, .55, .2), g); return "interior"
def L_templo(g):
    caja((40, 30, .4), (0, -6, -.2), mat("#d6c8b0", .7), 0, g)
    for x in (-9, -4.5, 4.5, 9): cilindro(.9, 12, (x, -7, 6), mat("#efe8dc", .6), .1, g)
    caja((24, 4, 1.2), (0, -7, 12.4), mat("#efe8dc", .6), .1, g); return "exterior"
def L_ciudad(g, noche=False):
    caja((60, 40, .2), (0, -4, -.1), mat_patron("ruido", "#6a6866", "#7d7a76", 6, .9), 0, g)
    caja((60, 6, .3), (0, -6, .05), mat_patron("papel", "#c9c6bd", "#9a9a96", 2.5, .8), .02, g)
    for k, (x, a, h, c) in enumerate([(-14, 8, 12, "#d9c9a8"), (-5, 9, 15, "#b7c4cf"), (5, 8, 11, "#e4b8a0"), (14, 9, 14, "#c9d2c0")]): edificio(g, x, -11.5, a, h, c)
    for x in (-8, 8): arbol(g, x, -4, 1.1)
    if noche:
        luz_area((0, 9, 10), 1300, 10, (.75, .8, 1), g, (math.radians(-45), 0, 0))
        for x in (-6, 6): cilindro(.12, 5, (x, -3.5, 2.5), mat("#2b2f38", .4, .6), 0, g); luz_punto((x, -3.3, 5.2), 600, (1, .8, .5), g)
    return "noche" if noche else "exterior"
def L_naturaleza(g, sueloA, sueloB, cosas="arboles", noche=False):
    caja((90, 70, .4), (0, -14, -.2), mat_patron("ruido", sueloA, sueloB, 5, .85), 0, g)
    if cosas in ("arboles", "pinos"):
        for k in range(10): arbol(g, (rnd(k) - .5) * 40 + (6 if k % 2 else -6), -6 - rnd(k + 3) * 22, 1 + rnd(k + 7) * .6, "#2f7d3a" if noche else "#3f9d48", cosas == "pinos")
    if cosas == "playa":
        caja((90, 40, .3), (0, -36, .02), mat("#2aa7d6", .05), 0, g)
        for x in (-9, 10): cilindro(.3, 6, (x, -6, 3), mat("#8a5a34", .7), .05, g, rot=(0, math.radians(8), 0)); esfera(1.6, (x + .4, -6, 6.2), mat("#3f9d48", .6), g, 1, (1.4, 1.4, .5))
    if cosas == "desierto":
        for k in range(5): caja((.8, .8, 3 + rnd(k) * 2), ((rnd(k) - .5) * 30, -8 - rnd(k + 1) * 14, 1.8), mat("#3f9d48", .6), .3, g)
        for k in range(4): esfera(3 + rnd(k) * 3, ((rnd(k + 5) - .5) * 50, -30, -1), mat("#e0b97a", .8), g, 2, (2, 1, .6))
    if cosas == "nieve":
        for k in range(4): caja((4, 4, 3), ((k - 1.5) * 8, -12, 1.5), mat(["#c0392b", "#8b5a2b", "#3d6fb6", "#6b4423"][k], .7), .1, g); caja((4.4, 4.4, .8), ((k - 1.5) * 8, -12, 3.4), mat("#ffffff", .8), .3, g)
        for k in range(3): bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=10, depth=14, location=((k - 1) * 22, -45, 6)); o = bpy.context.object; o.data.materials.append(mat("#e8eef5", .8)); o.parent = g
    if cosas == "cima":
        for k in range(4): bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=12, depth=16, location=((k - 1.5) * 20, -40, 4)); o = bpy.context.object; o.data.materials.append(mat("#8a8f96", .8)); o.parent = g
    if cosas == "castillo":
        caja((30, 3, 9), (0, -10, 4.5), mat_patron("papel", "#a7a29a", "#7d7870", 1.8, .85), .05, g)
        for x in (-13, 13): caja((5, 5, 14), (x, -10, 7), mat("#9a958d", .85), .1, g)
        for k in range(-7, 8): caja((1.2, 3, 1.2), (k * 2, -10, 9.6), mat("#9a958d", .85), .05, g)
    if cosas == "feria":
        for k, x in enumerate((-10, 0, 10)): bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=4, depth=4, location=(x, -10, 6)); o = bpy.context.object; o.data.materials.append(mat(["#e63946", "#4f7cff", "#ffb020"][k], .5)); o.parent = g; caja((7, 7, 4), (x, -10, 2), mat("#ffffff", .6), .1, g)
    if cosas == "luna":
        luz_area((0, 9, 10), 1200, 10, (.9, .9, 1), g, (math.radians(-45), 0, 0))
        for k in range(8): cilindro(1 + rnd(k) * 2, .3, ((rnd(k) - .5) * 30, -4 - rnd(k + 2) * 16, .05), mat("#77797f", .9), .2, g)
        esfera(4, (14, -50, 18), mat("#3d8bfd", .5), g, 3)
    if cosas == "granja":
        caja((8, 6, 5), (-8, -12, 2.5), mat("#b5302a", .7), .1, g); bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=6, depth=3, location=(-8, -12, 6.5), rotation=(0, 0, math.radians(45))); o = bpy.context.object; o.data.materials.append(mat("#5a3a1e", .7)); o.parent = g
        for k in range(-6, 7): caja((.2, .2, 1.4), (k * 2, -5, .7), mat("#c69c6d", .8), .03, g)
    if cosas == "futbol":
        for k in range(-6, 7): caja((90, 3, .05), (0, -6 + k * 6, .02), mat("#6fcf5a" if k % 2 else "#59b94a", .8), 0, g)
        caja((8, .3, .3), (0, -14, 3), mat("#ffffff", .4), .05, g)
        for x in (-4, 4): caja((.3, .3, 3), (x, -14, 1.5), mat("#ffffff", .4), .05, g)
    if cosas == "cubierta":
        caja((26, 18, .5), (0, -4, .2), mat_patron("papel", "#8b5a2b", "#5a3a1e", 1.5, .7), .05, g); caja((90, 60, .2), (0, -30, -.4), mat("#1d6fa5", .05), 0, g)
        cilindro(.4, 16, (0, -9, 8), mat("#6b4423", .6), .05, g); caja((10, .2, 7), (0, -9, 10), mat("#f4f0e6", .8), .05, g)
    if cosas == "pantano":
        caja((90, 40, .2), (0, -30, .02), mat("#3c5a3a", .1), 0, g)
    if noche:
        esfera(2.5, (-14, -60, 26), mat("#fffbe6", .3, emis=8), g, 3)
        luz_area((0, 9, 10), 1500, 10, (.7, .8, 1), g, (math.radians(-45), 0, 0)); luz_area((6, -2, 6), 500, 4, (1, .7, .4), g, (0, math.radians(70), 0))
    return "noche" if noche else "exterior"

LUGARES = {
 "oficina_abierta": lambda g: L_oficina(g), "despacho": lambda g: L_oficina(g, True), "oficina": lambda g: L_oficina(g), "salon": L_salon, "aula": L_aula, "hospital": L_hospital,
 "taller": L_taller, "garaje": L_taller, "sotano": L_sotano, "cocina": lambda g: L_cocina(g), "bar": lambda g: L_cocina(g, True), "recreativos": L_recreativos, "tienda": L_tienda,
 "escenario": lambda g: L_escenario(g), "rodaje": lambda g: L_escenario(g, True), "museo": L_museo, "carcel": L_carcel, "aduana": L_aeropuerto, "aeropuerto": L_aeropuerto,
 "metro": L_metro, "ascensor": L_ascensor, "cabana": L_cabana, "templo": L_templo,
 "plaza": lambda g: L_ciudad(g), "azotea": lambda g: L_ciudad(g), "callejon": lambda g: L_ciudad(g, True),
 "jardin": lambda g: L_naturaleza(g, "#59b94a", "#6fcf5a"), "granja": lambda g: L_naturaleza(g, "#59b94a", "#7fbf4a", "granja"), "campo_futbol": lambda g: L_naturaleza(g, "#59b94a", "#6fcf5a", "futbol"),
 "pantanal": lambda g: L_naturaleza(g, "#4a6b3a", "#5f7f45", "pantano"), "playa": lambda g: L_naturaleza(g, "#f0d9a0", "#e6c98a", "playa"), "desierto": lambda g: L_naturaleza(g, "#e8c07a", "#d9a95f", "desierto"),
 "bosque_noche": lambda g: L_naturaleza(g, "#2b4a2a", "#355a32", "pinos", True), "cima": lambda g: L_naturaleza(g, "#f2f5f8", "#dfe6ee", "cima"), "nieve_pueblo": lambda g: L_naturaleza(g, "#f2f5f8", "#e3eaf2", "nieve"),
 "castillo": lambda g: L_naturaleza(g, "#59b94a", "#6fcf5a", "castillo"), "luna": lambda g: (L_naturaleza(g, "#a5a7ad", "#8e9096", "luna"), "espacio")[1], "feria": lambda g: L_naturaleza(g, "#59b94a", "#6fcf5a", "feria"),
 "cubierta": lambda g: L_naturaleza(g, "#1d6fa5", "#1d6fa5", "cubierta"),
}

# Escenas fijas del lote 3 → lugar + cosas (mismo idioma que «c:»)
FIJAS = {"calendario": "plano_papel/hombre:sorpresa+calendario:grande", "reloj": "plano_cuadros/hombre+reloj:grande", "monedas": "plano_rayos/hombre:salta+pila_oro:grande",
 "reloj_arena": "plano_papel/hombre+reloj_arena:grande", "caminos": "plano_puntos/hombre:sorpresa+caminos:grande", "isla": "playa/hombre:saluda+isla", "contador": "plano_neon/hombre:sorpresa+contador:grande",
 "zombis": "bosque_noche/zombi+zombi+hombre:miedo", "ficha": "plano_papel/hombre+ficha:grande", "planeta": "plano_espacio/astronauta:saluda+planeta:grande", "rascacielos": "plaza/hombre:sorpresa+rascacielos",
 "chat_radio": "salon/hombre+chat_radio:grande", "glitch": "plano_neon/robot:miedo+glitch:grande", "secreto": "sotano/hombre:sorpresa+secreto:grande", "planeta_alien": "luna/astronauta+ovni:grande",
 "revelado": "plano_rayos/hombre:sorpresa+revelado:grande", "trofeo": "escenario/hombre:salta+trofeo", "lupa": "despacho/hombre+lupa:grande", "ladron": "callejon/ladron+policia:sorpresa",
 "herramientas": "taller/hombre+herramientas:grande", "sello": "plano_papel/jefe+sello:grande", "balanza": "plano_cuadros/abogado+balanza:grande", "ciudad_crece": "plaza/hombre:sorpresa+ciudad_crece:grande",
 "consola_portatil": "salon/chico:salta+consola_portatil:grande", "corona": "castillo/rey:saluda+corona:grande", "banco": "plaza/hombre+banco:grande", "servidores": "sotano/hacker+servidores:grande",
 "grafica_baja": "despacho/jefe:triste+grafica_baja:grande", "consola_retro": "salon/abuelo+consola_retro:grande", "disquete": "plano_papel/hombre+disquete:grande", "laboratorio": "hospital/cientifico+laboratorio:grande",
 "juzgado": "plano_cuadros/abogado+juzgado:grande", "dibujo_infantil": "plano_papel/nina:salta+dibujo_infantil:grande", "chat_movil": "plano_puntos/hombre+chat_movil:grande", "espacio": "plano_espacio/astronauta:saluda",
 "fogata": "bosque_noche/hombre+fogata", "ciudad_noche": "callejon/hombre+estrella", "nieve": "nieve_pueblo/hombre:salta+nieve", "titular": "plano_papel/hombre:sorpresa+titular:grande",
 "oficina_noche": "oficina_abierta/hombre+ordenador", "dados": "plano_cuadros/hombre+dados:grande", "ordenador_viejo": "salon/abuelo+ordenador_viejo:grande", "teclado": "oficina_abierta/hacker+teclado:grande",
 "submarino": "plano_espacio/buzo+submarino:grande", "ciudad_sumergida": "plano_espacio/buzo:sorpresa+submarino", "casco": "plano_rayas/hombre+casco:grande", "estudio_lejano": "plaza/hombre+estudio_lejano:grande",
 "casa_noche": "callejon/hombre+bombilla", "cartas": "plano_cuadros/hombre+cartas:grande", "campo": "jardin/granjero:saluda", "cable": "taller/hombre:sorpresa+cable:grande", "pantalla_error": "oficina_abierta/hombre:miedo+pantalla_error:grande",
 "maquina_tiempo": "plano_neon/cientifico:sorpresa+maquina_tiempo:grande", "ciudad_pixel": "plaza/robot+glitch", "llanura": "jardin/vikingo:saluda", "burbuja": "plano_puntos/hombre:sorpresa+burbuja:grande",
 "grafica_sube": "despacho/jefe:salta+grafica_sube:grande", "garaje": "taller/hombre+ordenador", "consola_nueva": "salon/chico:salta+consola:grande", "cueva": "sotano/hombre:miedo+calavera",
 "estadio": "campo_futbol/hombre:salta+estadio", "oficina": "oficina_abierta/hombre+portatil", "llamas": "plano_fuego/hombre:miedo+llamas:grande", "pasillo_oscuro": "sotano/hombre:miedo+bombilla",
 "volcan": "desierto/hombre:miedo+volcan:grande", "velocimetro": "plaza/hombre+velocimetro:grande", "aldea_japonesa": "templo/samurai:saluda", "sofa": "salon/hombre", "paleta_color": "plano_papel/artista+paleta_color:grande",
 "huella": "plano_neon/hombre+huella:grande", "portada": "plano_rayos/hombre:saluda+estrella"}

def parse(spec):
    if not spec.startswith("c:"): spec = FIJAS.get(spec, "plano_cuadros/hombre+" + spec)
    else: spec = spec[2:]
    lug, _, resto = spec.partition("/"); items = []
    for s in [x for x in resto.split("+") if x]:
        import re
        m = re.match(r"^(dice|piensa)[:=](.*)$", s)
        if m: items.append(dict(n=m.group(1), mod="", x=m.group(2))); continue
        m = re.match(r"^([a-z_]+)(?::([a-z]+))?(?:=(.*))?$", s) or re.match(r"^([a-z_]+)", s)
        items.append(dict(n=m.group(1), mod=(m.group(2) if m.lastindex and m.lastindex >= 2 else "") or "", x=(m.group(3) if m.lastindex and m.lastindex >= 3 else "") or ""))
    return lug, items

# ---------------- montaje de cada frase ----------------
CAM = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); bpy.context.collection.objects.link(CAM); sc.camera = CAM
CAM.data.lens = 28; CAM.data.sensor_fit = "VERTICAL"; CAM.data.clip_end = 400
FOCO = vacio(nombre="foco"); c = CAM.constraints.new("TRACK_TO"); c.target = FOCO; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
LUZ_TIPO = {"exterior": (4.2, .22, 0.0), "noche": (1.3, .35, .7), "interior": (0.0, .12, .4), "espacio": (1.6, .03, 1.0)}

escenas = [(f["e"], f["t0"], f["t0"] + f["d"] + .28) for f in PLAN["frases"]]
if PLAN.get("juegos"): escenas.append(("__final", PLAN["fin"], PLAN["dur"] + .1))
else: escenas[-1] = (escenas[-1][0], escenas[-1][1], PLAN["dur"] + .1)
# escenas propias del proyecto (render/<proyecto>/escenas.py): ESCENAS[nombre](g, a, b, i) → dict(luz, p0, p1, f0, f1)
ESCENAS = {}
if os.path.exists(os.path.join(P, "escenas.py")): exec(open(os.path.join(P, "escenas.py"), encoding="utf8").read())
for i, (e, a, b) in enumerate(escenas):
    if i == 0: a = 0
    if i + 1 < len(escenas): b = escenas[i + 1][1]
    ox = i * 220
    g = vacio((ox, 0, 0), nombre=f"esc{i}")
    if e in ESCENAS:
        r = ESCENAS[e](g, a, b, i); sol_e, bg, mixf = LUZ_TIPO[r.get("luz", "exterior")]
        SOL.data.energy = sol_e; SOL.data.keyframe_insert("energy", frame=F(a)); SOL.data.color = (.6, .7, 1) if r.get("luz") == "noche" else (1, .95, .88); SOL.data.keyframe_insert("color", frame=F(a))
        BG.default_value = bg; BG.keyframe_insert("default_value", frame=F(a)); MIXW.default_value = mixf; MIXW.keyframe_insert("default_value", frame=F(a))
        for o_, v0, v1 in ((CAM, r["p0"], r["p1"]), (FOCO, r["f0"], r["f1"])):
            o_.location = Vector(v0) + Vector((ox, 0, 0)); o_.keyframe_insert("location", frame=F(a))
            o_.location = Vector(v1) + Vector((ox, 0, 0)); o_.keyframe_insert("location", frame=max(F(a) + 1, F(b) - 1))
        if r.get("lente"): CAM.data.lens = r["lente"]; CAM.data.keyframe_insert("lens", frame=F(a))
        else: CAM.data.lens = 28; CAM.data.keyframe_insert("lens", frame=F(a))
        continue
    if e == "__final":
        tipo = "rayos"; suelo_y_luces_estudio(g, "#ffd23f", "#ffb020", "rayos"); luzt = "interior"
        items = [dict(n="hombre", mod="saluda", x="")]; FINAL_X = -2.0
    else:
        lug, items = parse(e); luzt = lugar(lug, g)
    # sol y cielo para esta escena
    sol_e, bg, mixf = LUZ_TIPO[luzt]
    for prop, val in ((SOL.data, ("energy", sol_e)),):
        pass
    SOL.data.energy = sol_e; SOL.data.keyframe_insert("energy", frame=F(a)); SOL.data.color = (.6, .7, 1) if luzt == "noche" else (1, .95, .88); SOL.data.keyframe_insert("color", frame=F(a)); BG.default_value = bg; BG.keyframe_insert("default_value", frame=F(a)); MIXW.default_value = mixf; MIXW.keyframe_insert("default_value", frame=F(a))
    personas = [it for it in items if it["n"] in TIPOS]; cosas = [it for it in items if it["n"] not in TIPOS and it["n"] not in ("dice", "piensa")]
    fijos = [it for it in items if it["n"] not in ("dice", "piensa")]
    nf = max(1, len(fijos)); sep = 3.0; xs = [(k - (nf - 1) / 2) * sep for k in range(nf)]
    primera = None
    for k, it in enumerate(fijos):
        x = xs[k]; desde = -1 if x < 0 else 1
        if it["n"] in TIPOS:
            pj = personaje(it["n"], var=(i * 3 + k) if it["n"] in ("hombre", "mujer", "chico", "nina") and k > 0 else 0)
            if e == "__final": x = -2.0
            pj["raiz"].parent = g; pj["raiz"].location = (x, 0, 0)
            mira = -12 * (x / sep) if nf > 1 else 0
            anima_persona(pj, a, b, it["mod"], desde if x != 0 else (1 if rnd(i) > .5 else -1), k, mira)
            if primera is None: primera = (pj, x)
            if it["x"]: plano(2.8, .9, (x, .2, 6.7 * pj["s"]), mat_img(TX.texto_img(f"chapa_{abs(hash(it['x']))}.png", it["x"].replace("_", " "), 900, 300, (255, 210, 63), radio=80), .5, alfa=True), g)
        else:
            gs = 1.45 if it["mod"] == "grande" else .7 if it["mod"] == "peque" else 1.0
            o = cosa(it["n"], it["x"], g, gs); o.location = (x, .4, 0)
            # entra con un salto de escala (o cae desde arriba)
            if it["mod"] == "cae": kf(o, "location", [(a + .1 * k, (x, .4, 14)), (a + .1 * k + .5, (x, .4, 0)), (a + .1 * k + .62, (x, .4, .5)), (a + .1 * k + .75, (x, .4, 0))])
            else: kf(o, "scale", [(a + .12 * k, (.01, .01, .01)), (a + .12 * k + .3, (gs * 1.12,) * 3), (a + .12 * k + .45, (gs,) * 3)])
            # flota un poco
            kf(o, "rotation_euler", [(a, (0, 0, math.radians(-8))), (b, (0, 0, math.radians(8)))])
    for it in items:
        if it["n"] in ("dice", "piensa"):
            hx = primera[1] if primera else 0; hs = primera[0]["s"] if primera else .55
            b_ = plano(4.2, 2.43, (hx + (1.6 if hx <= 0 else -1.6), .3, 7.6 * hs), mat_img(TX.bocadillo(f"boca_{abs(hash(it['x']))}.png", it["x"].replace("_", " "), it["n"] == "piensa"), .5, alfa=True), g)
            kf(b_, "scale", [(a + .5, (.01, .01, .01)), (a + .75, (1.1, 1.1, 1.1)), (a + .9, (1, 1, 1))])
    if e == "__final":
        # caja del juego con su portada y bloque de precio
        J = (PLAN.get("juegos") or [{}])[0]; por = os.path.join(P, J.get("img", "portada0.jpg"))
        gj = vacio((1.7, 1.2, 0), g)
        caja((2.6, .45, 3.4), (0, 0, 3.4), mat("#1b1b1d", .3), .08, gj)
        if os.path.exists(por): plano(2.45, 3.25, (0, .235, 3.4), mat_img(por, .35), gj)
        else: plano(2.45, 3.25, (0, .235, 3.4), mat_img(TX.texto_img("titulo_final.png", J.get("titulo", "Pillao"), 700, 900, (40, 40, 60), (255, 255, 255)), .4), gj)
        caja((3.2, .8, 1.2), (0, .2, 1.0), mat("#e63946", .35), .12, gj)
        plano(3.0, 1.1, (0, .61, 1.0), mat_img(TX.texto_img("precio_final.png", J.get("precio", ""), 900, 330, None, (255, 255, 255)), .4, alfa=True), gj)
        kf(gj, "rotation_euler", [(a, (0, 0, math.radians(-25))), (a + .5, (0, 0, math.radians(8))), (b, (0, 0, math.radians(-6)))])
        kf(gj, "scale", [(a, (.01, .01, .01)), (a + .35, (1.1, 1.1, 1.1)), (a + .5, (1, 1, 1))])
        pass
    # cámara: se acerca despacio durante la frase; corte al cambiar
    medio = (nf - 1) * sep / 2 + 1.7
    dist = max(11.5, (medio + .7) / .241)
    lado = (rnd(i * 5) - .5) * 1.6
    mov = ["acerca", "aleja", "lado", "sube"][int(rnd(i * 11) * 4)]
    p0 = Vector((ox + lado, dist, 4.2)); p1 = Vector((ox + lado * .4, dist - 1.6, 4.0))
    if mov == "aleja": p0, p1 = p1, p0
    if mov == "lado": p0 = Vector((ox - 1.4, dist - .6, 4.2)); p1 = Vector((ox + 1.4, dist - 1.2, 4.1))
    if mov == "sube": p0 = Vector((ox + lado, dist - 1, 2.8)); p1 = Vector((ox + lado, dist - 1.8, 5.0))
    if e == "__final": p0 = Vector((ox, 17, 4.2)); p1 = Vector((ox, 15.5, 4.0))
    f0 = Vector((ox, 0, 3.0)); f1 = Vector((ox, 0, 3.1))
    for o_, v0, v1 in ((CAM, p0, p1), (FOCO, f0, f1)):
        o_.location = v0; o_.keyframe_insert("location", frame=F(a))
        o_.location = v1; o_.keyframe_insert("location", frame=max(F(a) + 1, F(b) - 1))

# las pegatinas miran siempre a la cámara
for p in PEGA:
    c = p.constraints.new("DAMPED_TRACK"); c.target = CAM; c.track_axis = "TRACK_Z"
# claves: cortes secos en luces, cielo y cámara; suaves dentro de la escena
def curvas(idb):
    ad = getattr(idb, "animation_data", None)
    if not ad or not ad.action: return []
    try: return list(ad.action.fcurves)
    except AttributeError:
        out = []
        for layer in ad.action.layers:
            for strip in layer.strips:
                for cb in strip.channelbags: out += list(cb.fcurves)
        return out
for idb in list(bpy.data.objects) + [SOL.data, w.node_tree, CAM.data]:
    for fc in curvas(idb):
        corte = idb in (CAM, FOCO, SOL.data, w.node_tree) or fc.data_path.startswith("hide")
        for k in fc.keyframe_points:
            if fc.data_path.startswith("hide") or idb in (SOL.data, w.node_tree, CAM.data): k.interpolation = "CONSTANT"
            elif idb in (CAM, FOCO): k.interpolation = "BEZIER"; k.easing = "AUTO"
            else: k.interpolation = "BEZIER"; k.handle_left_type = k.handle_right_type = "AUTO_CLAMPED"
# cámara: que no se deslice entre escenas (clave constante en el último fotograma de cada escena)
for fc in curvas(CAM) + curvas(FOCO):
    pts = fc.keyframe_points
    for j in range(1, len(pts), 2): pts[j].interpolation = "CONSTANT"

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(P, "bloques.blend"))
print("ESCENA OK", PLAN["id"], len(escenas), "escenas", PLAN["frames"], "fotogramas")
if os.environ.get("DESDE"):
    out = os.environ["SALIDA"]; os.makedirs(out, exist_ok=True)
    for fr in range(int(os.environ["DESDE"]), min(PLAN["frames"], int(os.environ["HASTA"])) + 1):
        sc.frame_set(fr); sc.render.filepath = os.path.join(out, f"{fr:05d}.jpg"); bpy.ops.render.render(write_still=True); print("fotograma", fr, flush=True)
