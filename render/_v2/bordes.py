"""Revisa que no se vea el final del decorado: lanza rayos desde la cámara por los cuatro bordes de la imagen y avisa donde no dan en nada.
Uso: python3 render/_v2/bordes.py <carpeta> [cada cuántos fotogramas] (DESDE y HASTA en el entorno: solo esos fotogramas). Sale una línea por plano con fallo: decorado, segundos, borde y porcentaje de rayos al vacío.
Abajo siempre es un fallo (falta suelo), salvo en decorados flotando. Arriba y a los lados solo se avisa si unos rayos dan y otros no (se ve el canto de una pared)."""
import os, sys, collections
A = os.path.dirname(os.path.abspath(__file__)); P0 = sys.argv[1]; K = int(sys.argv[2]) if len(sys.argv) > 2 else 6
s = open(A + "/motor.py", encoding="utf8").read(); i = s.rindex("\nfor fr in frs:"); sys.argv = ["motor.py", "--", P0, "1,"]; os.environ.setdefault("SALIDA", "/tmp/bordes_" + os.path.basename(P0.rstrip("/")))
g = {"__name__": "__main__", "__file__": A + "/motor.py"}; exec(compile(s[:i], A + "/motor.py", "exec"), g)
bpy, Vector, sc, CAM, monta, PLANOS, PLAN = (g[k] for k in ("bpy", "Vector", "sc", "CAM", "monta", "PLANOS", "PLAN")); N = 9
R = {"abajo": [(k / (N - 1) - .5, -.5) for k in range(N)], "arriba": [(k / (N - 1) - .5, .5) for k in range(N)], "izquierda": [(-.5, k / (N - 1) - .5) for k in range(N)], "derecha": [(.5, k / (N - 1) - .5) for k in range(N)]}
F = collections.OrderedDict()
for fr in range(int(os.environ.get("DESDE", 1)), min(PLAN["frames"], int(os.environ.get("HASTA", 10 ** 6))) + 1, K):
    monta(fr); dg = bpy.context.evaluated_depsgraph_get(); dg.update(); t = (fr - 1) / 30; n = next((j for j, p in enumerate(PLANOS) if p[0] <= t < p[1]), len(PLANOS) - 1)
    M = CAM.matrix_world.copy() if False else CAM.evaluated_get(dg).matrix_world; o = M.translation; q = M.to_quaternion(); f = CAM.data.lens / 36
    for b, L in R.items():
        v = [not sc.ray_cast(dg, o + (q @ Vector((x * 1080 / 1920 / f, y / f, -1))) * .05, (q @ Vector((x * 1080 / 1920 / f, y / f, -1))).normalized(), distance=2900)[0] for x, y in L]
        if b == "abajo" and any(v) or b != "abajo" and any(v) and not all(v): F.setdefault((n, b), []).append((t, sum(v) / N))
for (n, b), L in F.items(): print(f"{os.path.basename(P0.rstrip('/'))} {PLANOS[n][2]:>4} {b:9} {L[0][0]:5.1f}-{L[-1][0]:5.1f} s (fotogramas {round(L[0][0] * 30) + 1}-{round(L[-1][0] * 30) + 1}) {len(L)} veces  hasta {max(x[1] for x in L) * 100:.0f} %", flush=True)
print(os.path.basename(P0.rstrip("/")), "revisado", flush=True)
