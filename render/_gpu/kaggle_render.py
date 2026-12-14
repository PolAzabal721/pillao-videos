#!/usr/bin/env python3
"""Manda trozos a Kaggle (2 gráficas T4), espera y baja los zips. Lo usa el flujo «Vídeo 3D en gráfica».
  kaggle_render.py PROYECTO PARTES CARPETA_TRABAJO CARPETA_SALIDA
Necesita KAGGLE_USERNAME y (KAGGLE_KEY o KAGGLE_API_TOKEN) y el programa «kaggle»."""
import json, os, re, subprocess, sys, tempfile, time

REPO = os.environ.get("REPO_GPU", "PolAzabal721/pillao-videos")

KERNEL = '''import json, os, subprocess
d = json.loads(__DATOS__)
def sh(*a, **k): subprocess.run(a, check=True, **k)
os.makedirs("/tmp/trabajo", exist_ok=True)
for n, c in d["archivos"].items(): open("/tmp/trabajo/" + n, "w").write(c)
r = "/tmp/repo"
sh("git", "clone", "-q", "--filter=blob:none", "--no-checkout", "--depth", "1", "https://github.com/" + d["repo"] + ".git", r)
sh("git", "-C", r, "fetch", "-q", "--depth", "1", "origin", d["sha"])
sh("git", "-C", r, "sparse-checkout", "set", "--no-cone", "/render/_comun/", "/render/_gpu/", "/render/" + d["proyecto"] + "/")
sh("git", "-C", r, "checkout", "-q", d["sha"])
env = dict(os.environ, TRABAJO_DIR="/tmp/trabajo", SALIDA_GPU="/kaggle/working", BLENDER_DIR="/tmp/blender")
sh("bash", r + "/render/_gpu/render_gpu.sh", d["proyecto"], d["partes"], env=env)
'''

def crear(carpeta, usuario, proyecto, partes, trabajo):
    t = json.load(open(os.path.join(trabajo, "trabajo.json")))
    slug = f"pillao-render-{t['id']}"
    datos = {"repo": REPO, "sha": t["sha"], "proyecto": proyecto, "partes": partes,
             "archivos": {n: open(os.path.join(trabajo, n)).read() for n in ("trabajo.json", "tramos.json")}}
    open(os.path.join(carpeta, "render.py"), "w").write(KERNEL.replace("__DATOS__", repr(json.dumps(datos))))
    json.dump({"id": f"{usuario}/{slug}", "title": slug, "code_file": "render.py", "language": "python", "kernel_type": "script",
               "is_private": True, "enable_gpu": True, "enable_internet": True, "machine_shape": "NvidiaTeslaT4",
               "dataset_sources": [], "competition_sources": [], "kernel_sources": [], "model_sources": []},
              open(os.path.join(carpeta, "kernel-metadata.json"), "w"), indent=1)
    return f"{usuario}/{slug}", t["id"]

def kaggle(*a):
    r = subprocess.run(["kaggle", *a], capture_output=True, text=True)
    salida = r.stdout + r.stderr
    print(salida.strip(), flush=True)
    return r.returncode, salida

def main():
    proyecto, partes, trabajo, destino = sys.argv[1:5]
    usuario = os.environ.get("KAGGLE_USERNAME", "").strip().lower()
    if not usuario: sys.exit("Falta el secreto KAGGLE_USERNAME")
    with tempfile.TemporaryDirectory() as c:
        ref, ident = crear(c, usuario, proyecto, partes, trabajo)
        cod, sal = kaggle("kernels", "push", "-p", c)
        if cod or re.search(r"push error|invalid|unauthorized|forbidden", sal, re.I): sys.exit("Kaggle no ha aceptado el trabajo")
    fin = time.time() + 5 * 3600
    while time.time() < fin:
        time.sleep(60)
        _, sal = kaggle("kernels", "status", ref)
        m = re.search(r'status "?(?:KernelWorkerStatus\.)?([A-Za-z_]+)', sal)
        estado = m.group(1).lower() if m else ""
        if estado == "complete": break
        if estado in ("error", "cancel_acknowledged", "cancelacknowledged", "cancel_requested"):
            kaggle("kernels", "output", ref, "-p", destino)
            for f in os.listdir(destino):
                if f.endswith(".log"): print(open(os.path.join(destino, f)).read()[-4000:])
            sys.exit("El render ha fallado en Kaggle (mira el final del registro)")
    else:
        sys.exit("Kaggle tarda demasiado: míralo en kaggle.com y vuelve a lanzar «montar»")
    kaggle("kernels", "output", ref, "-p", destino)
    faltan = [i for i in partes.split(",") if not os.path.exists(os.path.join(destino, f"parte-{ident}-{i}.zip"))]
    if faltan: sys.exit("Kaggle no ha devuelto los trozos " + ", ".join(faltan))

if __name__ == "__main__": main()
