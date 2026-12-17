#!/usr/bin/env python3
"""Pone en el plan.json de cada proyecto el precio más barato de hoy (mismo criterio que el lote 3).
Uso: python3 precios.py <precios.json> <proyecto> [proyecto ...]"""
import json, sys, os, re, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); L3 = os.path.join(AQUI, "..", "_lote3")
sys.argv, args = [sys.argv[0], sys.argv[1], "0"], sys.argv[2:]
src = open(os.path.join(L3, "generar.py"), encoding="utf8").read()
exec(src[:src.index("FRASE_H")])  # carga J, T, mejor(), eur(), portada()
GUI = {}
for f in glob.glob(os.path.join(L3, "guiones", "semana*.md")):
    for m in re.finditer(r"^## (s\d-\d+) \| [^|]+\| ([^|]+)\| ?(.*)$", open(f, encoding="utf8").read(), re.M):
        GUI[m.group(1)] = ([s.strip() for s in m.group(2).split(",")], m.group(3).strip())
for p in args:
    pl = os.path.join(p, "plan.json"); PL = json.load(open(pl, encoding="utf8"))
    slugs, plat = GUI.get(PL["id"], ([], ""))
    nuevos = []
    for k, j in enumerate(PL.get("juegos", [])):
        jj = J.get(slugs[k]) if k < len(slugs) else None
        o = mejor(jj, plat if plat and plat.lower() != "varias" else None) if jj else None
        if o:
            antes = j.get("precio"); j["precio"] = eur(o["precio"]); j["tienda"] = T.get(o["tienda"], o["tienda"])
            print(PL["id"], j["titulo"], antes, "→", j["precio"], j["tienda"])
        else: print(PL["id"], j.get("titulo"), "sin precio nuevo, se queda", j.get("precio"))
        nuevos.append(j)
    PL["juegos"] = nuevos; json.dump(PL, open(pl, "w", encoding="utf8"), ensure_ascii=False, indent=1)
