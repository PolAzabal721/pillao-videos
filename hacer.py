# Foto de un modelo -> modelo 3D con color (GLB), con TRELLIS.2 (Microsoft, MIT) dentro de ComfyUI, sin tarjeta gráfica
# uso: python hacer.py <foto.png con el fondo quitado> <nombre> <resolución 1024> <peso del programa> [segundos máximos]
import json, os, sys, time, urllib.request, urllib.error
foto, nombre, res, peso = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
tope = int(sys.argv[5]) if len(sys.argv) > 5 else 20000


def k(m, p, n, l, s, sem, sch):
    return {"class_type": "KSampler", "inputs": {"model": [m, 0], "positive": p, "negative": n, "latent_image": l, "seed": sem, "steps": 12, "cfg": s, "sampler_name": "euler", "scheduler": sch, "denoise": 1}}


def nodo(tipo, **e):
    return {"class_type": tipo, "inputs": e}


P = {
    "m": nodo("UNETLoader", unet_name=peso, weight_dtype="default"),
    "cv": nodo("CLIPVisionLoader", clip_name="dino_v3_vit_l.safetensors"),
    "vf": nodo("VAELoader", vae_name="trellis_2_shape_vae_bf16.safetensors"),
    "vt": nodo("VAELoader", vae_name="trellis_2_texture_vae_bf16.safetensors"),
    "im": nodo("LoadImage", image=foto),
    "ma": nodo("InvertMask", mask=["im", 1]),
    "re": nodo("ImageCropToMask", images=["im", 0], masks=["ma", 0], width=1024, height=1024, pad_factor=1.0, grow_mask=0, background="#000000"),
    "co": nodo("Trellis2Conditioning", clip_vision_model=["cv", 0], image=["re", 0]),
    # 1. estructura
    "o1": nodo("CFGOverride", model=["m", 0], cfg=1, start_percent=0.667, end_percent=1),
    "r1": nodo("RescaleCFG", model=["o1", 0], multiplier=0.7),
    "s1": nodo("ModelSamplingSD3", model=["r1", 0], shift=5),
    "l1": nodo("EmptyTrellis2LatentStructure", batch_size=1),
    "k1": k("s1", ["co", 0], ["co", 1], ["l1", 0], 7.5, 56, "normal"),
    "e1": nodo("VaeDecodeStructureTrellis2", samples=["k1", 0], vae=["vf", 0], resolution="32"),
    # 2. forma
    "o2": nodo("CFGOverride", model=["m", 0], cfg=1, start_percent=0.769, end_percent=1),
    "r2": nodo("RescaleCFG", model=["o2", 0], multiplier=0.5),
    "f1": nodo("Trellis2ShapeStage", positive=["co", 0], negative=["co", 1], voxel=["e1", 0]),
    "k2": k("r2", ["f1", 0], ["f1", 1], ["f1", 2], 7.5, 42, "normal"),
    "f2": nodo("Trellis2UpsampleStage", positive=["f1", 0], negative=["f1", 1], shape_latent=["k2", 0], vae=["vf", 0], target_resolution=res),
    "k3": k("r2", ["f2", 0], ["f2", 1], ["f2", 2], 7.5, 42, "simple"),
    "d3": nodo("VaeDecodeShapeTrellis", samples=["k3", 0], vae=["vf", 0]),
    # 3. color
    "t1": nodo("Trellis2TextureStage", positive=["f2", 0], negative=["f2", 1], shape_latent=["k3", 0]),
    "k4": k("m", ["t1", 0], ["t1", 1], ["t1", 2], 1, 43, "normal"),
    "d4": nodo("VaeDecodeTextureTrellis", samples=["k4", 0], vae=["vt", 0], shape_subdivides=["d3", 1]),
    "q": nodo("DecimateMesh", mesh=["d3", 0], target_face_count=900000, placement_mode="midpoint"),
    "p": nodo("PaintMesh", mesh=["q", 0], voxel_colors=["d4", 0]),
    "g": nodo("SaveGLB", mesh=["p", 0], filename_prefix=nombre),
}
if res == 512:  # vía rápida: sin la segunda pasada de forma
    for x in ("f2", "k3"):
        del P[x]
    P["d3"]["inputs"]["samples"] = ["k2", 0]
    P["t1"] = nodo("Trellis2TextureStage", positive=["f1", 0], negative=["f1", 1], shape_latent=["k2", 0])
for x in ("k1", "k2", "k3", "k4"):  # otra forma si la primera sale mal
    if x in P:
        P[x]["inputs"]["seed"] += int(os.environ.get("SEMILLA") or 0)
U = "http://127.0.0.1:8188"


def pide(r, d=None):
    q = urllib.request.Request(U + r, json.dumps(d).encode() if d else None, {"content-type": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=600))


for _ in range(120):
    try:
        pide("/system_stats")
        break
    except Exception:
        time.sleep(3)
try:
    i = pide("/prompt", {"prompt": P})["prompt_id"]
except urllib.error.HTTPError as e:
    print(e.read().decode()[:4000])
    sys.exit(1)
t = time.time()
while time.time() - t < tope:
    time.sleep(15)
    try:
        h = pide("/history/" + i).get(i)
    except Exception as e:
        print("sin respuesta:", repr(e)[:200])
        sys.exit(1)
    if h:
        s = h["status"]
        print(s["status_str"], round((time.time() - t) / 60, 1), "min")
        if s["status_str"] != "success":
            print(json.dumps(s)[:5000])
            sys.exit(1)
        sys.exit(0)
print("no ha dado tiempo")
sys.exit(1)
