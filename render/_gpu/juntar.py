#!/usr/bin/env python3
"""Descomprime los trozos en fr/ y comprueba que están todos los fotogramas.  juntar.py CARPETA_ZIPS CARPETA_TRABAJO CARPETA_FR"""
import glob, json, os, sys, zipfile, re

zips, trabajo, fr = sys.argv[1:4]
t = json.load(open(os.path.join(trabajo, "trabajo.json")))
N = round(json.load(open(os.path.join(trabajo, "tramos.json")))["dur"] * 24)
os.makedirs(fr, exist_ok=True)
for z in sorted(glob.glob(os.path.join(zips, f"parte-{t['id']}-*.zip"))):
    with zipfile.ZipFile(z) as f:
        for n in f.namelist():
            if re.fullmatch(r"f_\d{4}\.jpg", n): f.extract(n, fr)
faltan = [i for i in range(1, N + 1) if not os.path.exists(os.path.join(fr, f"f_{i:04d}.jpg"))]
if faltan:
    trozos = [str(i) for i in range(1, t["total"] + 1) if any(N * (i - 1) // t["total"] < x <= N * i // t["total"] for x in faltan)]
    sys.exit(f"Faltan {len(faltan)} de {N} fotogramas. Sube los trozos {', '.join(trozos)} y vuelve a lanzar «montar»")
print(f"Están los {N} fotogramas")
