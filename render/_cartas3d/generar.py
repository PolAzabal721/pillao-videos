#!/usr/bin/env python3
"""Historias de Pillao Cartas en 3D (lote c3): escribe render/<id>/ (datos.js, index.html, voz.js) y textos.md con la descripción de cada vídeo.
Uso: python3 render/_cartas3d/generar.py"""
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RENDER = os.path.dirname(AQUI)
sys.path.insert(0, AQUI); from guiones import V
HTML = open(os.path.join(AQUI, "plantilla.html")).read()
textos = ["# Historias de Pillao Cartas (lote c3): textos para TikTok, Instagram y YouTube\n"]
total = 0
for v in V:
    carp = os.path.join(RENDER, v["id"]); os.makedirs(carp, exist_ok=True)
    datos = dict(id=v["id"], escenario=v["escenario"], prota=v["prota"], otros=v["otros"], props=v["props"], frases=v["frases"], url="pillaocartas.com")
    open(os.path.join(carp, "datos.js"), "w").write("window.DATOS = " + json.dumps(datos, ensure_ascii=False, indent=1) + ";\n")
    if not os.path.exists(os.path.join(carp, "voz.js")): open(os.path.join(carp, "voz.js"), "w").write("// sin voz todavía\n")
    open(os.path.join(carp, "index.html"), "w").write(HTML)
    limpio = [re.sub(r"\*", "", f["f"]) for f in v["frases"]]; n = sum(len(x) for x in limpio); total += n
    txt = (f"{v['gancho']} 🤯\n\n{' '.join(limpio[1:3])}\n\n¿Te lo esperabas? Cuéntamelo en los comentarios 👇\n\n"
           f"🃏 Compara precios de sobres y cajas en pillaocartas.com\n\n{v['hashtags']} #juegosdecartas #tcg #fyp #parati")
    textos.append(f"\n## {v['id']}.mp4\n\n```\n{txt}\n```\n")
    print(v["id"], v["escenario"], len(v["frases"]), "frases ·", n, "caracteres")
open(os.path.join(AQUI, "textos.md"), "w").write("".join(textos))
print("TOTAL caracteres de voz:", total)
