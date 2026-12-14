# Se ejecuta DENTRO de Blender: lanza la escena de siempre, pero activando la gráfica justo antes de renderizar.
# Así no hay que tocar ningún escena3d.py. Sin gráfica se para con error (PERMITIR_CPU=1 solo para pruebas).
#   blender -b --python-exit-code 1 -P lanzar.py -- tramos.json salida/f_#### INICIO FIN     (ESCENA_PY = script de la escena)
import bpy, os, sys

def _usar_gpu():
    sc = bpy.context.scene
    pr = bpy.context.preferences.addons["cycles"].preferences
    # CUDA por defecto: está en los tres servicios, así todos los trozos salen con el mismo motor
    for tipo in (os.environ.get("TIPO_GPU", "CUDA"), "OPTIX"):
        try:
            pr.compute_device_type = tipo; pr.get_devices()
        except Exception as e:
            print(tipo, e); continue
        gpus = [d for d in pr.devices if d.type == tipo]
        if gpus:
            for d in pr.devices: d.use = d.type == tipo
            sc.cycles.device = "GPU"
            try: sc.cycles.denoising_use_gpu = True
            except Exception as e: print("denoise:", e)
            print("GPU:", tipo, [d.name for d in gpus], flush=True)
            return
    if os.environ.get("PERMITIR_CPU") != "1":
        raise RuntimeError("No hay gráfica Nvidia: activa la GPU del servicio antes de renderizar")
    print("SIN GPU: renderizando con CPU (prueba)", flush=True)

ruta = os.path.abspath(os.environ["ESCENA_PY"])
codigo = open(ruta, encoding="utf-8").read()
MARCA = "bpy.ops.render.render("
if MARCA not in codigo:
    raise RuntimeError("No encuentro el render en " + ruta)
codigo = codigo.replace(MARCA, "_usar_gpu(); " + MARCA)
exec(compile(codigo, ruta, "exec"), {"__name__": "__main__", "__file__": ruta, "_usar_gpu": _usar_gpu})
