# Motor de bloques v2 (Blender 5.3, Cycles). Todo se calcula por fotograma con funciones del tiempo (sin claves): así se puede renderizar por trozos.
# Uso: blender -b -P motor.py -- <carpeta> <fotogramas: 1-90 ó 5,60,200>   Entorno: RES (%), MUESTRAS, SALIDA
import bpy, math, os, sys, json, random
from mathutils import Vector
ARG = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
P = os.path.abspath(ARG[0]); PLAN = json.load(open(P + "/plan.json", encoding="utf8")); FPS = 30; T = P + "/tex/"
R = math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; C = sc.cycles
sc.render.engine = "CYCLES"; C.device = "CPU"; C.samples = int(os.environ.get("MUESTRAS", "10")); C.use_adaptive_sampling = True; C.adaptive_threshold = .04
C.use_denoising = True; C.denoiser = "OPENIMAGEDENOISE"; C.use_light_tree = False; C.max_bounces = 3; C.diffuse_bounces = 1; C.glossy_bounces = 2; C.transparent_max_bounces = 16; C.caustics_reflective = C.caustics_refractive = False
C.sample_clamp_indirect = 4
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = int(os.environ.get("RES", "75")); sc.render.use_persistent_data = True
sc.view_settings.view_transform = "Khronos PBR Neutral"; sc.view_settings.exposure = 0; sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 95
W = bpy.data.worlds.new("w"); sc.world = W; W.use_nodes = True; BG = W.node_tree.nodes["Background"].inputs

# ---------- utilidades ----------
def lin(h, a=1):
    h = h.lstrip("#"); return tuple((lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (a,)
def cl(x, a=0., b=1.): return max(a, min(b, x))
def su(x): x = cl(x); return x * x * (3 - 2 * x)
def out(x): x = cl(x); return 1 - (1 - x) ** 3
def back(x, k=1.9): x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def muelle(u):
    """Llega rápido, se pasa un poco y se asienta (como un muelle). Arranca suave."""
    if u <= 0: return 0
    if u >= 2.4: return 1
    return 1 - math.exp(-5.2 * u) * (math.cos(7.5 * u) + .693 * math.sin(7.5 * u))
def mz(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b)) if isinstance(a, (tuple, list)) else a + (b - a) * u
def pista(claves, t, ease=su):
    """claves: [(tiempo, valor, duración de la transición)]. Devuelve el valor en t."""
    v = claves[0][1]
    for t0, val, d in claves[1:]:
        if t < t0: break
        v = val if d <= 0 else mz(v, val, ease((t - t0) / d))
    return v
M = {}
def mat(h, rough=.42, metal=0, emis=0):
    k = (h, rough, metal, emis)
    if k in M: return M[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"].inputs
    b["Base Color"].default_value = lin(h); b["Roughness"].default_value = rough; b["Metallic"].default_value = metal
    if emis: b["Emission Color"].default_value = lin(h); b["Emission Strength"].default_value = emis
    M[k] = m; return m
def tela(h, rough=.75, esc=26, fuerza=.22):
    """Ropa: trama fina en relieve y borde suave de tejido."""
    k = ("tela", h, rough, esc)
    if k in M: return M[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = lin(h); b.inputs["Roughness"].default_value = rough
    b.inputs["Sheen Weight"].default_value = .35; b.inputs["Sheen Roughness"].default_value = .4; b.inputs["Sheen Tint"].default_value = tuple(min(1, c * 1.5 + .12) for c in lin(h)[:3]) + (1,)
    c = nt.nodes.new("ShaderNodeTexCoord"); w = [nt.nodes.new("ShaderNodeTexWave") for _ in range(2)]; mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MULTIPLY"; bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = fuerza; bu.inputs["Distance"].default_value = .012
    for q, d in zip(w, ("Z", "DIAGONAL")): q.bands_direction = d; q.inputs["Scale"].default_value = esc; q.inputs["Distortion"].default_value = .6; nt.links.new(c.outputs["Object"], q.inputs["Vector"])
    nt.links.new(w[0].outputs["Fac"], mx.inputs[0]); nt.links.new(w[1].outputs["Fac"], mx.inputs[1]); nt.links.new(mx.outputs[0], bu.inputs["Height"]); nt.links.new(bu.outputs["Normal"], b.inputs["Normal"]); M[k] = m; return m
def matimg(f, rough=.5, emis=0, alfa=False, rep=None):
    k = (f, rough, emis, alfa, rep)
    if k in M: return M[k]
    m = bpy.data.materials.new(f); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; i = nt.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(f if os.path.isabs(f) else T + f + ".png", check_existing=True)
    if rep:
        c = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (rep[0], rep[1], 1); nt.links.new(c.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], i.inputs["Vector"])
    b.inputs["Roughness"].default_value = rough
    if emis: nt.links.new(i.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emis
    if emis >= .7: b.inputs["Base Color"].default_value = (0, 0, 0, 1)
    else: nt.links.new(i.outputs["Color"], b.inputs["Base Color"])
    if alfa: nt.links.new(i.outputs["Alpha"], b.inputs["Alpha"])
    M[k] = m; return m
COL = sc.collection
def enlaza(o, padre, pos, rot): COL.objects.link(o); o.parent = padre; o.location = pos; o.rotation_euler = tuple(R(a) for a in rot); return o
MALLA = {}
def caja(dim, pos, m, p=None, bev=.06, rot=(0, 0, 0), seg=3):
    k = ("c", dim, bev, m.name)
    if k not in MALLA:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=dim, verts=bm.verts)
        b = min(bev, min(dim) * .49)
        if b > 0: bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=b, segments=seg, profile=.5, affect="EDGES")
        me = bpy.data.meshes.new("c"); bm.to_mesh(me); bm.free(); me.materials.append(m)
        for f in me.polygons: f.use_smooth = True
        MALLA[k] = me
    return enlaza(bpy.data.objects.new("c", MALLA[k]), p, pos, rot)
def cil(r, h, pos, m, p=None, rot=(0, 0, 0), r2=None, v=32, bev=.03):
    k = ("l", r, h, r2, v, m.name, bev)
    if k not in MALLA:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else r2, depth=h)
        if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > 1], offset=min(bev, h * .4, r * .4), segments=3, profile=.5, affect="EDGES")
        me = bpy.data.meshes.new("l"); bm.to_mesh(me); bm.free(); me.materials.append(m)
        for f in me.polygons: f.use_smooth = True
        MALLA[k] = me
    return enlaza(bpy.data.objects.new("l", MALLA[k]), p, pos, rot)
def bola(r, pos, m, p=None, esc=(1, 1, 1)):
    k = ("b", r, m.name)
    if k not in MALLA:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=r); me = bpy.data.meshes.new("b"); bm.to_mesh(me); bm.free(); me.materials.append(m)
        for f in me.polygons: f.use_smooth = True
        MALLA[k] = me
    o = enlaza(bpy.data.objects.new("b", MALLA[k]), p, pos, (0, 0, 0)); o.scale = esc; return o
def media(r, m, p, rot=0):
    """Media esfera (párpado): cubre la mitad de arriba; se gira en X para cerrar."""
    k = ("m", r, m.name)
    if k not in MALLA:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=r); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context="VERTS"); me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free(); me.materials.append(m)
        for f in me.polygons: f.use_smooth = True
        MALLA[k] = me
    return enlaza(bpy.data.objects.new("m", MALLA[k]), p, (0, 0, 0), (rot, 0, 0))
def plano(w, h, pos, m, p=None, rot=(90, 0, 0)):
    """Plano con la imagen derecha, mirando a -Y (hacia la cámara)."""
    me = bpy.data.meshes.new("p"); me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    me.materials.append(m); return enlaza(bpy.data.objects.new("p", me), p, pos, rot)
def vac(pos=(0, 0, 0), p=None, rot=(0, 0, 0)): return enlaza(bpy.data.objects.new("v", None), p, pos, rot)
def luz(tipo, pos, e, color="#ffffff", tam=2, p=None, a=None, cono=60, disp=0):
    d = bpy.data.lights.new("z", tipo); d.energy = e; d.color = lin(color)[:3]
    if tipo == "AREA": d.size = tam
    else: d.shadow_soft_size = tam
    if tipo == "SPOT": d.spot_size = R(cono); d.spot_blend = .6
    o = enlaza(bpy.data.objects.new("z", d), p, pos, (0, 0, 0))
    o.visible_camera = False   # que la lámpara no salga como una mancha
    if a: o.rotation_euler = (Vector(a) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    return o

# ---------- personajes ----------
EMO = {  # altura de ceja, giro de ceja (+ enfado, - pena), apertura del ojo, tamaño de pupila, boca en reposo
 "normal": (0, 0, 1, 1, "cerrada"), "feliz": (.06, -6, .92, 1.1, "risa"), "susto": (.17, -14, 1.28, .62, "o"), "enfado": (-.09, 24, .8, .85, "apretada"), "pillo": (-.03, 14, .62, 1, "cerrada"),
 "pena": (.05, -22, .9, 1.1, "triste"), "serio": (-.04, 8, .82, 1, "recta"), "nervio": (.11, -18, 1.1, .8, "apretada"), "sueno": (.02, -4, .5, 1, "recta"), "dormido": (-.02, -6, -.2, 1, "cerrada"), "fijo": (.10, -4, 1.12, .72, "risa"), "triste": (.03, -20, .8, 1.15, "triste")}
POSE = {
 "come": dict(bi=(42, 4, 52), bd=(62, -14, 112), pi=(88, 86), pd=(88, 86), tr=(8, 0, 0), ca=(6, 0, 0)), "sent_arriba": dict(bi=(14, 118, 62), bd=(14, 118, 62), pi=(88, 86), pd=(88, 86), tr=(-4, 0, 0), ca=(-4, 0, 0)), "sent_mando": dict(bi=(38, -10, 66), bd=(38, -10, 66), pi=(88, 86), pd=(88, 86), tr=(6, 0, 0)), "mando": dict(bi=(38, -10, 66), bd=(38, -10, 66), tr=(6, 0, 0)), "corre": dict(bi=(20, 10, 80), bd=(20, 10, 80), tr=(14, 0, 0), ca=(-8, 0, 0)), "pulsa": dict(bi=(8, 12, 30), bd=(58, -4, 26), tr=(14, 0, 0), ca=(6, 0, 0)), "saluda": dict(bi=(8, 12, 20), bd=(10, 150, 30), ca=(0, 5, 0)), "cepillo": dict(bi=(8, 10, 20), bd=(52, -8, 122), ca=(0, 4, 0)), "super": dict(bi=(-16, 12, 12), bd=(168, 2, 4), pi=(-4, 8), pd=(-12, 18), ca=(-44, 0, 0)), "apenado": dict(bi=(8, 3, 6), bd=(8, 3, 6), tr=(4, 0, 0), ca=(5, 0, 0)), "toca_i": dict(bi=(86, -2, 8), bd=(6, 10, 16), ca=(-4, 0, 0)), "toca": dict(bi=(6, 10, 16), bd=(84, -4, 14), ca=(-4, 0, 0)), "vuela": dict(bi=(70, 6, 10), bd=(70, 6, 10), pi=(-24, 20), pd=(-34, 30), tr=(34, 0, 0), ca=(-34, 0, 0)), "escribe": dict(bi=(40, 10, 50), bd=(50, -6, 60), pi=(88, 86), pd=(88, 86), tr=(12, 0, 0), ca=(16, 0, 0)), "mano_i": dict(bi=(12, 150, 20), bd=(8, 10, 20)), "sent_mano": dict(bi=(38, -10, 66), bd=(12, 150, 20), pi=(88, 86), pd=(88, 86)), "tira": dict(bi=(8, 10, 20), bd=(60, 10, 20), ca=(-14, 0, 0)), "abraza": dict(bi=(56, -20, 60), bd=(56, -20, 60), tr=(6, 0, 0)), "flota": dict(bi=(20, 60, 40), bd=(26, 50, 50), pi=(20, 40), pd=(-6, 24)),  # brazo: (adelante, afuera, codo) izq/der · tronco (x,y,z) · cabeza (x,y,z) · pierna (adelante, rodilla) izq/der · baja
 "pie": dict(bi=(4, 8, 14), bd=(4, 8, 14)), "manos_arriba": dict(bi=(14, 118, 62), bd=(14, 118, 62), tr=(-4, 0, 0), ca=(-4, 0, 0)), "enfado": dict(bi=(30, 26, 80), bd=(30, 26, 80), tr=(9, 0, 0), ca=(-4, 0, 0)),
 "golpe_arriba": dict(bi=(30, 140, 20), bd=(30, 140, 20), tr=(-12, 0, 0)), "golpe": dict(bi=(66, 6, 18), bd=(66, 6, 18), tr=(20, 0, 0), ca=(-14, 0, 0)),
 "teclea": dict(bi=(42, 4, 52), bd=(42, 4, 52), tr=(8, 0, 0), ca=(-2, 0, 0)), "senala": dict(bi=(6, 10, 20), bd=(88, 8, 4)), "movil": dict(bi=(8, 12, 40), bd=(24, 52, 138), ca=(0, 7, 0)), "vigila_i": dict(bi=(42, 4, 52), bd=(42, 4, 52), pi=(88, 86), pd=(88, 86), tr=(4, 0, 12), ca=(-2, 0, 52)), "vigila_d": dict(bi=(42, 4, 52), bd=(42, 4, 52), pi=(88, 86), pd=(88, 86), tr=(4, 0, -12), ca=(-2, 0, -50)),
 "explica": dict(bi=(38, 34, 66), bd=(46, 44, 128)), "ofrece": dict(bi=(8, 12, 30), bd=(62, 8, 34)), "triunfo": dict(bi=(16, 150, 6), bd=(16, 150, 6), tr=(-6, 0, 0)), "sentado": dict(bi=(42, 4, 52), bd=(42, 4, 52), pi=(88, 86), pd=(88, 86), tr=(6, 0, 0)),
 "sent_explica": dict(bi=(38, 34, 66), bd=(46, 44, 128), pi=(88, 86), pd=(88, 86)), "sent_ofrece": dict(bi=(8, 12, 30), bd=(62, 8, 34), pi=(88, 86), pd=(88, 86)),
 "sent_movil": dict(bi=(38, 24, 70), bd=(46, 44, 128), pi=(88, 86), pd=(88, 86), ca=(0, 6, 0)), "triste": dict(bi=(10, 2, 6), bd=(10, 2, 6), tr=(12, 0, 0), ca=(20, 0, 0)), "esposado": dict(bi=(-38, -14, 20), bd=(-38, -14, 20), ca=(10, 0, 0), tr=(6, 0, 0)),
 "cruza": dict(bi=(48, -22, 98), bd=(40, -20, 104)), "apunta": dict(bi=(80, -14, 10), bd=(80, -14, 10), tr=(6, 0, 0)), "agarra": dict(bi=(60, 20, 30), bd=(20, 40, 60)), "susurra": dict(bi=(10, 6, 20), bd=(64, -8, 122), tr=(16, 0, 0), ca=(-10, 0, 0)), "casco": dict(bi=(46, 60, 128), bd=(30, 6, 50))}
CERO = dict(bi=(4, 8, 14), bd=(4, 8, 14), tr=(0, 0, 0), ca=(0, 0, 0), pi=(0, 0), pd=(0, 0))
TIPO = {
 "hacker": dict(ropa="#3f7d5c", ropa2="#2f6148", pant="#2b3350", pelo="#5a3a22", piel="#f2c79b", zap="#e9e9ee", capucha=1, corte="revuelto"),
 "jefe": dict(ropa="#f3f4f8", ropa2="#d9dce6", pant="#2a2f42", pelo="#8b8f9c", piel="#e8b48a", zap="#2a1d18", corbata="#d8323c", barba="#8b8f9c", corte="lado", ancho=1.22),
 "poli": dict(ropa="#1f3f86", ropa2="#17306a", pant="#141d3a", pelo="#2b1c12", piel="#d99e74", zap="#15151b", gorra="#17306a", chaleco="#10162c", corte="corto"),
 "poli2": dict(ropa="#1f3f86", ropa2="#17306a", pant="#141d3a", pelo="#d2a14c", piel="#f4cfa8", zap="#15151b", gorra="#17306a", chaleco="#10162c", corte="corto"),
 "agente": dict(ropa="#23262f", ropa2="#1a1c24", pant="#1a1c24", pelo="#20150f", piel="#c98a62", zap="#101014", corbata="#101018", gafas=1, cascos=1, corte="corto"),
 "agente2": dict(ropa="#23262f", ropa2="#1a1c24", pant="#1a1c24", pelo="#b5532a", piel="#f4cfa8", zap="#101014", corbata="#101018", cascos=1, corte="melena"),
 "jueza": dict(ropa="#1b1b22", ropa2="#1b1b22", pant="#1b1b22", pelo="#cfd2da", piel="#e8b48a", zap="#101014", corbata="#ffffff", gafas2=1, corte="melena"),
 "fan1": dict(ropa="#ff7a3c", ropa2="#d95f26", pant="#33406e", pelo="#2b1c12", piel="#a86a44", zap="#ffffff", corte="afro"), "fan2": dict(ropa="#8a5cf6", ropa2="#6d42d6", pant="#2b3350", pelo="#e0a83f", piel="#f4cfa8", zap="#ffd23f", corte="melena"),
 "fan3": dict(ropa="#23b5a6", ropa2="#178d81", pant="#5b3a28", pelo="#1b1b22", piel="#e8b48a", zap="#e9e9ee", corte="lado", gorra="#e23b45"), "fan4": dict(ropa="#f25c8a", ropa2="#cf3f6c", pant="#26304f", pelo="#7a3b1e", piel="#f2c79b", zap="#ffffff", corte="melena")}
BOCAS = ["cerrada", "recta", "triste", "a1", "a2", "a3", "o", "risa", "apretada"]
class Pj:
    def __init__(s, tipo, p, pos=(0, 0, 0), giro=0, esc=1.0):
        k = TIPO[tipo]; s.k = k; s.tipo = tipo; s.raiz = vac(pos, p, (0, 0, giro)); s.base = Vector(pos); s.giro = giro; s.raiz.scale = (esc,) * 3; an = k.get("ancho", 1.0)
        ropa, r2, pan = (tela(k[q], .72, e) for q, e in (("ropa", 24), ("ropa2", 24), ("pant", 34))); pel, piel, zap = (mat(k[q], r) for q, r in (("pelo", .5), ("piel", .42), ("zap", .35)))
        s.cad = vac((0, 0, 1.12), s.raiz); s.tr = vac((0, 0, 0), s.cad)
        caja((1.12 * an, .72, .34), (0, 0, .06), pan, s.cad, .13); caja((1.24 * an, .8, 1.14), (0, 0, .7), ropa, s.tr, .2, seg=4)
        if k.get("capucha"):
            caja((1.0, .46, .5), (0, .42, 1.16), r2, s.tr, .2); caja((.74, .1, .4), (0, -.4, .42), r2, s.tr, .05)
            for x in (-.14, .14): cil(.022, .42, (x, -.42, .98), mat("#ffffff", .6), s.tr, bev=0)
        if k.get("corbata"): caja((.2, .06, .7), (0, -.42, .72), mat(k["corbata"], .4), s.tr, .03); caja((.24, .08, .16), (0, -.42, 1.14), mat(k["corbata"], .4), s.tr, .04)
        if k.get("corbata") and tipo.startswith("agente"):
            for x in (-1, 1): caja((.3, .05, .8), (x * .24, -.4, .8), mat("#f3f4f8", .6), s.tr, .02, (0, x * 16, 0))
        if k.get("chaleco"): caja((1.32, .9, .84), (0, 0, .68), mat(k["chaleco"], .7), s.tr, .14); plano(.78, .26, (0, -.456, .86), matimg("c_policia", .6), s.tr); [caja((.24, .12, .26), (x, -.48, .5), mat("#0b0f1e", .7), s.tr, .04) for x in (-.36, 0, .36)]
        s.cu = vac((0, 0, 1.24), s.tr); s.cab = vac((0, 0, 0), s.cu); s.pv = vac((0, 0, .75), s.cab); s.pz = vac((0, 0, -.75), s.pv); s.pla = []
        cil(.2, .2, (0, 0, .0), piel, s.cu, bev=0); caja((1.36, 1.2, 1.24), (0, 0, .7), piel, s.cab, .34, seg=6)
        for x in (-1, 1): bola(.17, (x * .7, .02, .66), piel, s.cab, (.6, .8, 1.1))
        bola(.085, (0, -.64, .6), piel, s.cab, (1, .9, .85))
        s.pelo(k.get("corte"), pel); s.ojos = []; s.cej = []; s.par = []; s.papa = piel
        if not k.get("barba") and not k.get("sin_rubor"): [plano(.40, .30, (x * .43, -.613, .50), matimg("rubor", .7, 0, True), s.cab) for x in (-1, 1)]
        for x in (-1, 1):
            o = vac((x * .29, -.575, .8), s.cab); bola(.215, (0, 0, 0), mat("#ffffff", .15), o, (.92, .3, 1.12)); q = vac((0, -.06, 0), o)
            bola(.115, (0, 0, 0), mat("#4a2c1a" if tipo != "poli2" else "#2f6fb0", .15), q, (1, .3, 1.1)); bola(.072, (0, -.022, 0), mat("#0c0a0c", .1), q, (1, .3, 1.1)); bola(.03, (-.04, -.05, .05), mat("#ffffff", .1, 0, 1.5), q, (1, .3, 1)); s.ojos.append((o, q))
            pa = vac((0, 0, 0), o); pa.scale = (.97, .60, 1.17); pb = vac((0, 0, 0), o); pb.scale = (.97, .58, 1.15); s.par.append((media(.218, piel, pa), media(.218, piel, pb, 180)))
            c = vac((x * .29, -.61, 1.1), s.cab); caja((.36, .09, .1), (0, 0, 0), mat(k["pelo"] if k["pelo"] not in ("#cfd2da",) else "#8b8f9c", .6), c, .045); s.cej.append((c, x))
        s.boc = {b: plano(.62, .62, (0, -.615, .37), matimg("boca_" + b, .6, 0, True), s.cab) for b in BOCAS}
        if k.get("barba"): caja((.62, .14, .15), (0, -.6, .52), mat(k["barba"], .7), s.cab, .07)
        if k.get("gorra"): g = mat(k["gorra"], .55); caja((1.42, 1.28, .36), (0, .02, 1.3), g, s.cab, .16); caja((1.1, .5, .08), (0, -.74, 1.18), g, s.cab, .04, (10, 0, 0))
        if k.get("gorra") and "poli" in tipo: bola(.12, (0, -.63, 1.34), mat("#ffd23f", .25, 1), s.cab, (1, .3, 1.1))
        if k.get("pest"): [caja((.11, .05, .035), (x * (.29 + d), -.66, .8 + h), mat("#1a0f12", .5), s.cab, .012, (0, x * g, 0)) for x in (-1, 1) for d, h, g in ((.19, .17, -34), (.22, .08, -14))]
        if k.get("gafas"): [caja((.5, .07, .34), (x * .29, -.72, .82), mat("#0b0b10", .08), s.cab, .1) for x in (-1, 1)]; caja((.2, .05, .06), (0, -.72, .88), mat("#0b0b10", .2), s.cab, .02)
        if k.get("gafas2"):
            for x in (-1, 1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.25, minor_radius=.025, major_segments=32, minor_segments=8); o = bpy.context.object; o.data.materials.append(mat("#c79a3a", .2, 1)); o.parent = s.cab; o.location = (x * .29, -.7, .8); o.rotation_euler = (R(90), 0, 0)
        if k.get("cascos"):
            for x in (-1, 1): cil(.24, .16, (x * .78, 0, .72), mat("#0c0d12", .3), s.cab, (0, 90, 0)); cil(.17, .18, (x * .8, 0, .72), mat("#ff4d4d", .4, 0, .6), s.cab, (0, 90, 0))
            for a in range(-80, 81, 16): caja((.12, .16, .26), (math.sin(R(a)) * .8, 0, .72 + math.cos(R(a)) * .76), mat("#0c0d12", .3), s.cab, .04, (0, a + 90, 0))
        s.b = {}; s.pi = {}; s.mano = {}
        for l, x in (("i", -1), ("d", 1)):
            h = vac((x * .72 * an, 0, 1.06), s.tr); caja((.42, .44, .74), (0, 0, -.27), ropa, h, .17); e = vac((0, 0, -.6), h); caja((.38, .4, .64), (0, 0, -.23), ropa if tipo != "jefe" else r2, e, .15); caja((.42, .44, .12), (0, 0, -.5), r2, e, .05)
            ma = vac((0, 0, -.64), e); caja((.36, .4, .36), (0, 0, -.04), piel, ma, .15); caja((.13, .16, .24), (-x * .2, -.1, .02), piel, ma, .06, (0, x * 22, 0)); s.b[l] = (h, e, x); s.mano[l] = ma
            q = vac((x * .29 * an, 0, 0), s.cad); caja((.48, .52, .64), (0, 0, -.26), pan, q, .16); n = vac((0, 0, -.52), q); caja((.44, .48, .56), (0, 0, -.22), pan, n, .14); caja((.48, .78, .24), (0, -.13, -.46), zap, n, .11); caja((.51, .82, .09), (0, -.13, -.575), mat("#f3f1ea" if k["zap"].lower() not in ("#ffffff", "#e9e9ee") else "#c9ccd6", .6), n, .035); s.pi[l] = (q, n)
        s.poses = [(-9, "pie", 0)]; s.emos = [(-9, "normal", 0)]; s.mira = [(-9, (0, 0), 0)]; s.sitio = [(-9, tuple(pos), 0)]; s.giros = [(-9, giro, 0)]; s.voz = None; s.anda = []; s.salta = []; s.tiembla = []; s.parpadea = True; s.sem = len(COL.objects) * .37
    def pelo(s, c, m):
        if c in ("revuelto", "lado", "corto", "melena"):
            caja((1.44, 1.2, .44), (0, .07, 1.22), m, s.pz, .2); caja((1.42, .5, .9), (0, .42, .86), m, s.pz, .2)
        if c == "revuelto": [caja((.4, .4, .34), (x, y, 1.42 + z), m, s.pz, .12, (a, b, g)) for x, y, z, a, b, g in ((-.46, -.3, 0, 20, -14, 20), (-.12, -.42, .06, 26, 6, -14), (.26, -.38, .02, 22, 16, 24), (.5, -.1, 0, 0, 26, 0), (-.2, .1, .1, -10, 0, 30), (.2, .3, .06, -20, 8, 0))]; [caja((.34, .22, .3), (x, -.56, 1.2), m, s.pz, .09, (12, b, 0)) for x, b in ((-.42, 14), (-.1, -8), (.24, 12))]
        if c == "lado": caja((1.3, .42, .3), (.04, -.44, 1.34), m, s.pz, .14, (8, 8, 0))
        if c == "melena": [s.pla.append((lambda v: (caja((.3, .8, 1.3), (0, 0, -.56), m, v, .14), v)[1])(vac((x * .68, .16, 1.12), s.pz))) for x in (-1, 1)]; caja((1.36, .3, .28), (0, -.5, 1.26), m, s.pz, .12, (10, 0, 0))
        if c == "mono": caja((1.42, 1.2, .44), (0, .07, 1.22), m, s.pz, .2); caja((1.42, .5, .9), (0, .42, .86), m, s.pz, .2); bola(.42, (0, .22, 1.62), m, s.pz); caja((1.3, .34, .26), (0, -.46, 1.3), m, s.pz, .12, (12, 0, 0)); [bola(.2, (x * .66, -.28, 1.06), m, s.pz) for x in (-1, 1)]
        if c in ("coleta", "coletas"):
            caja((1.44, 1.2, .44), (0, .07, 1.22), m, s.pz, .2); caja((1.42, .5, .9), (0, .42, .86), m, s.pz, .2); [caja((.52, .3, .34), (x, -.52, 1.2 + z), m, s.pz, .12, (12, a, 0)) for x, z, a in ((-.46, -.03, 16), (-.05, .03, -6), (.38, 0, -14))]; [caja((.2, .5, .7), (x * .7, -.2, .82), m, s.pz, .09) for x in (-1, 1)]
            for x, y, z in ((-.86, .15, 1.06), (.86, .15, 1.06)) if c == "coletas" else ((0, .66, 1.2),): v = vac((x, y, z), s.pz); s.pla.append(v); g_ = 1 if x > 0 else -1 if x < 0 else 0; caja((.4, .42, 1.15), (g_ * .16, .04, -.52), m, v, .17, (0, -g_ * 12, 0)); cil(.15, .16, (g_ * .02, 0, .02), mat(s.k.get("goma", "#ffd23f"), .4), v, (0, 70, 0) if g_ else (60, 0, 0))
        if c == "afro": [bola(.42, (math.sin(a) * .5, .12 + math.cos(a) * .38, 1.24 + .12 * (i % 2)), m, s.pz) for i, a in enumerate([k * .785 for k in range(8)])]; bola(.6, (0, .1, 1.42), m, s.pz)
    def _pose(s, t):
        P0 = {k: CERO[k] for k in CERO}
        for t0, n, d in s.poses:
            if t < t0 - .1: break
            Q = dict(CERO, **POSE[n])
            if t < t0:   # anticipación: un pelín hacia el lado contrario
                if d > 0: u = -.06 * math.sin((t - t0 + .1) / .1 * math.pi); P0 = {k: mz(P0[k], Q[k], u) for k in CERO}
                break
            u = 1 if d <= 0 else muelle((t - t0) / d); P0 = {k: mz(P0[k], Q[k], u) for k in CERO}
        return P0
    def _cabeza(s, t, P, env, hab, tb):
        f = s.sem; ca = P["ca"]; mx, my = pista(s.mira, t, muelle); cx = cz = 0
        if hab: cx = -5 * env + 2.5 * math.sin(t * 5.1); cz = 5 * math.sin(t * 1.9 + f)
        for a, b, v in s.anda:
            if a <= t <= b: cz += 4 * math.sin((t - a) * v * math.pi)
        return ca[0] + cx + math.sin(t * 2.1 + f) * .8 - my * 9, ca[1] + math.sin(t * 1.3 + f) * 1.4 - mx * 2.5, ca[2] + cz + mx * 17 + tb
    def pon(s, t):
        """Coloca todo el personaje en el tiempo t. Brazos, manos, cabeza y pelo llegan un poco después que el tronco (inercia)."""
        P0, P1, P2 = s._pose(t), s._pose(t - .035), s._pose(t - .075)
        E = EMO["normal"]
        for t0, n, d in s.emos:
            if t < t0: break
            u = 1 if d <= 0 else muelle((t - t0) / d); E = tuple(mz(a, b, u) for a, b in zip(E[:4], EMO[n][:4])) + (EMO[n][4],)
        emo = next((n for t0, n, d in reversed(s.emos) if t >= t0), "normal")
        env, hab = voz(s.voz, t); f = s.sem; br = math.sin(t * 2.1 + f)
        x, y, z = pista(s.sitio, t); g = pista(s.giros, t, muelle); pi, pd = P0["pi"], P0["pd"]
        bi, bd = [P1["bi"][0], P1["bi"][1], P2["bi"][2]], [P1["bd"][0], P1["bd"][1], P2["bd"][2]]; sq = 1; tw = lx = ly = 0; hc = 0
        # peso: al desplazarse, el tronco se inclina hacia donde va y los brazos se quedan atrás
        x1, y1, _ = pista(s.sitio, t - .06); vx, vy = (x - x1) / .06, (y - y1) / .06; w0 = R(g); de = vy * -math.cos(w0) + vx * math.sin(w0); la = vx * math.cos(w0) + vy * math.sin(w0)
        if abs(de) + abs(la) < 40: lx += cl(de * 1.5, -10, 12); ly += cl(la * 1.3, -8, 8); q = cl(de * 3.2, -24, 24); bi[0] -= q; bd[0] -= q
        for a, b, v in s.anda:   # andar: (desde, hasta, pasos por segundo)
            if a <= t <= b:
                k = min(1, (t - a) / .12, (b - t) / .12); fa = (t - a) * v * math.pi; w = math.sin(fa); w2 = math.sin(fa + 1.2); w3 = math.sin(fa - .5)
                pi = (pi[0] + 34 * w * k, pi[1] + 40 * max(0, -w2) * k); pd = (pd[0] - 34 * w * k, pd[1] + 40 * max(0, w2) * k); z += abs(math.cos(fa)) * .1 * k; bi[0] -= 30 * w3 * k; bd[0] += 30 * w3 * k; bi[2] += 10 * max(0, -w3) * k; bd[2] += 10 * max(0, w3) * k; tw += 7 * w * k; hc += 3.5 * w * k; lx += 2 * k
        for a, h, d in s.salta:
            if a - .14 <= t < a: u = su((t - a + .14) / .14); sq = 1 - .13 * u; bi[0] -= 22 * u; bd[0] -= 22 * u
            elif a <= t <= a + d: u = (t - a) / d; z += h * 4 * u * (1 - u); sq = 1 + .07 * math.sin(u * math.pi); pi = (pi[0] + 14 * math.sin(u * math.pi), pi[1] + 26 * math.sin(u * math.pi)); pd = (pd[0] - 8 * math.sin(u * math.pi), pd[1] + 18 * math.sin(u * math.pi))
            elif a + d < t < a + d + .34: u = (t - a - d) / .34; sq = 1 - .13 * math.exp(-3 * u) * math.cos(u * 6.5) * min(1, u / .12)
        tb = sum(v * math.sin(t * 71 + f) for a, b, v in s.tiembla if a <= t <= b)
        s.raiz.location = (x + tb * .01, y, z); s.raiz.rotation_euler = (0, 0, R(g)); e0 = s.raiz.scale.x if not hasattr(s, "e0") else s.e0; s.e0 = e0; s.raiz.scale = (e0 * (2 - sq) ** .5, e0 * (2 - sq) ** .5, e0 * sq)
        if hab: ge = math.sin(t * 3.3 + f); g2 = math.sin(t * 2.3 + f * 2); bi[0] += 9 * ge + 4 * env; bi[2] += 9 * g2; bd[2] += 5 * ge + 5 * env
        bi[1] += 1.5 * br; bd[1] += 1.5 * br; tr = P0["tr"]; pc = .9 * math.sin(t * .8 + f)   # respira y cambia el peso de pierna
        s.cad.rotation_euler = (0, R(pc), R(hc)); s.tr.rotation_euler = (R(tr[0] + br * .9 + lx), R(tr[1] + ly - pc * 1.6), R(tr[2] + tb * .5 - tw)); s.tr.scale = (1, 1 + br * .012, 1 + br * .008)
        c0 = s._cabeza(t, P1, env, hab, tb); s.cu.rotation_euler = (R(c0[0] - lx * .5), R(c0[1] - ly * .5), R(c0[2] + tw * .6))
        e1, h1 = voz(s.voz, t - .06); c1 = s._cabeza(t - .06, s._pose(t - .095), e1, h1, tb); dr = [cl((b - a) * .5, -5, 5) for a, b in zip(c0, c1)]   # el pelo va detrás de la cabeza
        s.pv.rotation_euler = (R(dr[0] * .6), R(dr[1] * .6), R(dr[2] * .5))
        for v in s.pla: v.rotation_euler = (R(cl(dr[0] * 2.4 - de * 1.2, -16, 16)), R(cl(dr[1] * 2 + dr[2] * 1.6 + la * .8 + br * .5, -10, 10)), 0)
        for l, b in (("i", bi), ("d", bd)):
            h, e, sx = s.b[l]; h.rotation_euler = (R(-b[0]), R(-b[1] * sx - br * .8 * sx), 0); e.rotation_euler = (R(-b[2]), 0, 0)
        for l, q in (("i", pi), ("d", pd)): s.pi[l][0].rotation_euler = (R(-q[0]), 0, 0); s.pi[l][1].rotation_euler = (R(q[1]), 0, 0)
        # párpados: cierran de verdad (suben con la risa por abajo); parpadeo doble de vez en cuando
        per = 2.6 + (f % 1.7); n = int((t + f) // per); bt = (t + f) % per; cie = max(0, 1 - abs(bt - .09) / .085) if bt < .19 else 0
        if n % 4 == 2 and .24 < bt < .43: cie = max(0, 1 - abs(bt - .33) / .085)
        cie *= s.parpadea; ap = E[2]; L = max(cl((1 - ap) * .86), cie); B = max({"feliz": .3, "pillo": .2, "sueno": .12, "enfado": .16}.get(emo, 0), cie * .28)
        # micromovimientos de los ojos
        mx, my = pista(s.mira, t, muelle); j = int((t + f) * 1.4); mx += .10 * (((j * 37) % 11) / 5 - 1); my += .06 * (((j * 53) % 7) / 3 - 1)
        for (o, q), (pa, pb) in zip(s.ojos, s.par):
            o.scale = (1, 1, max(1 - (1 - min(1, ap)) * .25, ap)); q.location = (cl(mx, -1.1, 1.1) * .085, -.06, cl(my, -1.1, 1.1) * .08); q.scale = (E[3],) * 3
            pa.rotation_euler = (R(-74 + 152 * L), 0, 0); pb.rotation_euler = (R(180 + 78 - 90 * B), 0, 0)
        tope = 1.07 if s.k.get("gorra") else 9   # con gorra, las cejas no se suben a la visera
        for c, sx in s.cej: c.location = (sx * .29, -.61, min(tope, 1.13 + E[0] + (.05 * env if hab else 0) - .05 * cie)); c.rotation_euler = (0, R(-E[1] * sx), 0)
        b = E[4]
        if hab: b = "a3" if env > .78 else "a2" if env > .46 else "a1" if env > .2 else ("o" if E[4] == "o" else "cerrada" if E[4] in ("risa", "cerrada") else "recta")
        for n, o in s.boc.items(): o.hide_render = n != b
def voz(v, t):
    """(volumen 0-1, ¿habla?) de la voz v en t."""
    if v:
        for f in PLAN["frases"]:
            if f["v"] == v and f["t0"] <= t < f["t0"] + f["d"]: return f["env"][min(len(f["env"]) - 1, int((t - f["t0"]) * FPS))], True
    return 0, False

exec(open(P + "/escenas.py", encoding="utf8").read())   # define DECORADOS (grupo → actualiza(t)) y PLANOS [(t0, t1, decorado, cámara)]

CAM = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); COL.objects.link(CAM); sc.camera = CAM; CAM.data.sensor_fit = "VERTICAL"; CAM.data.sensor_height = 36; CAM.data.dof.use_dof = True; CAM.data.clip_end = 3000
def hijos(o): return [o] + [y for h in o.children for y in hijos(h)]
LISTA = {n: [o for o in hijos(g) if o.type in ("MESH", "LIGHT")] for n, (g, _, _) in DECORADOS.items()}
def monta(fr):
    t = (fr - 1) / FPS; pl = next((p for p in PLANOS if p[0] <= t < p[1]), PLANOS[-1])
    for n, os_ in LISTA.items():
        for o in os_: o.hide_render = n != pl[2]
    g, act, amb = DECORADOS[pl[2]]; BG[0].default_value = lin(amb[0]); BG[1].default_value = amb[1]; act(t)
    u = (t - pl[0]) / max(.01, pl[1] - pl[0]); c = pl[3](u, t); CAM.location = g.location + Vector(c[0]); d = Vector(c[1]) - Vector(c[0]); CAM.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); CAM.data.lens = c[2]
    CAM.data.dof.focus_distance = c[3] if len(c) > 3 else d.length; CAM.data.dof.aperture_fstop = c[4] if len(c) > 4 else 2.0
a = ARG[1]
if a == "planos": k_ = [float(q) for q in os.environ.get("EN", ".6").split(",")]; a = ",".join(str(int((p[0] + (min(p[1], PLAN["dur"]) - p[0]) * k) * FPS) + 1) for p in PLANOS for k in k_) + ","   # un fotograma (o varios) de cada plano, para revisar
frs = [int(x) for x in a.split(",") if x] if "," in a or "-" not in a else list(range(int(a.split("-")[0]), min(PLAN["frames"], int(a.split("-")[1])) + 1))
S = os.environ.get("SALIDA", P + "/fot"); os.makedirs(S, exist_ok=True); import time; json.dump([[p[0], p[1], p[2]] for p in PLANOS], open(S + "/cortes.json", "w"))
if os.environ.get("GPU"):   # en el PC de Pol (RTX 3080): misma calidad, con la gráfica
    pr = bpy.context.preferences.addons["cycles"].preferences
    for d_ in ("OPTIX", "CUDA"):
        try:
            pr.compute_device_type = d_; pr.get_devices(); gp = [d for d in pr.devices if d.type == d_]
            if gp: [setattr(d, "use", d.type == d_) for d in pr.devices]; C.device = "GPU"; print("GPU", d_, [d.name for d in gp], flush=True); break
        except Exception as e: print(d_, e, flush=True)
for fr in frs:
    z = time.time(); monta(fr); sc.render.filepath = f"{S}/{fr:05d}.jpg"; bpy.ops.render.render(write_still=True); print("FOTO", fr, round(time.time() - z, 1), "s", flush=True)
