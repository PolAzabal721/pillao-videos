#!/usr/bin/env python3
"""Plan de un vídeo de bloques a partir de un proyecto del lote 3 (datos.js + voz.js), con los mismos tiempos que el lote 3.
Uso: python3 plan.py ../l3-s1-01  → escribe plan.json y t0.json en esa carpeta."""
import json, re, sys, os, hashlib
P = sys.argv[1]
def js(ruta):
    s = open(ruta, encoding="utf8").read(); return json.loads(s.split("=", 1)[1].strip().rstrip(";"))
D = js(os.path.join(P, "datos.js")); V = js(os.path.join(P, "voz.js")) if os.path.exists(os.path.join(P, "voz.js")) else {"frases": []}
fr = [f for f in D["frases"]]
for i, v in enumerate(V.get("frases", [])):
    if i < len(fr): fr[i]["d"] = v["d"]; fr[i]["w"] = v["w"]
fr = [f for f in fr if f["e"] != "precio"]
t = 0.35; FPS = 30
for f in fr:
    limpio = f["f"].replace("*", "")
    if not f.get("d"): f["d"] = max(1.6, len(limpio) / 14.5)
    f["t0"] = f.get("t0", t); t = f["t0"] + f["d"] + f.get("pausa", .28)
    claves = set(x.lower().strip('.,:;!?¿¡«»"') for m in re.findall(r"\*([^*]+)\*", f["f"]) for x in m.split())
    if not f.get("w"):
        pal = limpio.split(); tot = sum(len(w) + 1 for w in pal); acc = 0; f["w"] = []
        for w in pal: a = acc / tot * f["d"]; acc += len(w) + 1; f["w"].append([w, a, acc / tot * f["d"]])
    for w in f["w"]: w.append(w[0].lower().strip('.,:;!?¿¡«»"') in claves)
DUR = (int((t + 1.9) * 30) + 1) / 30
FIN = t  # desde aquí, cierre con portada y precio
semilla = int(hashlib.md5(D["id"].encode()).hexdigest(), 16) % 10007
plan = {"id": D["id"], "gancho": D.get("gancho", ""), "juegos": D.get("juegos", []), "dur": DUR, "fin": FIN, "semilla": semilla,
        "frames": int(round(DUR * FPS)), "frases": [{"e": f["e"], "f": f["f"], "t0": f["t0"], "d": f["d"], "w": f["w"], "sfx": f.get("sfx", "")} for f in fr]}
json.dump(plan, open(os.path.join(P, "plan.json"), "w"), ensure_ascii=False, indent=1)
json.dump([{"e": f.get("sfx") or f["e"].split("/")[0].replace("c:", ""), "t0": f["t0"]} for f in fr], open(os.path.join(P, "t0.json"), "w"))
print(D["id"], "frases", len(fr), "duración", round(DUR, 2), "s", plan["frames"], "fotogramas")
