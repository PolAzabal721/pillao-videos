#!/usr/bin/env python3
"""Lote 3 (Pillao Juegos): lee guiones/semanaN.md y precios.json y escribe un proyecto por vídeo en render/l3-<id>/
(datos.js, index.html, render.sh, portadas.txt) y textos/semanaN.md con el texto de publicación de cada vídeo.
Uso: python3 render/_lote3/generar.py <ruta a precios.json> [semana ...]"""
import json, os, re, sys, glob

AQUI = os.path.dirname(os.path.abspath(__file__)); RENDER = os.path.dirname(AQUI)
PRECIOS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RENDER, "..", "..", "gamecheaper", "precios.json")
SEMANAS = sys.argv[2:] or [re.search(r"semana(\d+)", f).group(1) for f in sorted(glob.glob(os.path.join(AQUI, "guiones", "semana*.md")))]
d = json.load(open(PRECIOS)); J = {x["id"]: x for x in d["juegos"]}; T = {t["id"]: t["nombre"] for t in d.get("tiendas", [])}
T.update({"itad-gog": "GOG", "itad-epicgamestore": "Epic Games Store", "itad-greenmangaming": "Green Man Gaming", "itad-humblestore": "Humble", "loaded": "Loaded", "cjs": "CJS CD Keys", "eshop": "la eShop de Nintendo", "xbox": "la tienda de Xbox", "psstore": "PlayStation Store"})
FUERA = {"ebay", "wallapop", "cex", "gameseminuevos", "amazonsegunda", "alcampo"}
STEAM = "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/"

def eur_voz(v):
    e, c = int(v), round((v - int(v)) * 100)
    return f"{e} euros" if c == 0 else f"{e} con {c:02d}" if c < 10 else f"{e} con {c}"
def eur(v): return f"{v:.2f}".replace(".", ",") + " €"

def mejor(j, plat=None):
    o = [x for x in j["ofertas"] if x.get("precio") and x.get("stock", True) is not False and x["tienda"] not in FUERA]
    if plat:
        op = [x for x in o if (x.get("plataforma") or "").lower().startswith(plat.lower())]
        o = op or o
    o.sort(key=lambda x: x["precio"])
    while len(o) > 1 and o[0]["precio"] < .45 * next((x["precio"] for x in o[1:] if x["tienda"] != o[0]["tienda"]), o[0]["precio"]): o.pop(0)
    return o[0] if o else None

def portada(j):
    for v in [j.get("cov"), j.get("img")]:
        if not v: continue
        if v.startswith("s:"): return STEAM + v[2:].split("/")[0] + "/library_600x900.jpg"
        if v.startswith("sc:"):
            r = v[3:]
            if "library" in r: return STEAM + r
            return STEAM + r.split("/")[0] + "/library_600x900.jpg"
        if v.startswith("http"): return v
    return ""

FRASE_H = ["Y si te ha picado: hoy lo tienes a {p} en {t}.", "Por cierto, ahora mismo está a {p} en {t}.", "¿Te apetece? Hoy está a {p} en {t}.",
           "Hoy lo tienes a {p} en {t}.", "Si te lo quieres pillar, está a {p} en {t}.", "Y está a {p} en {t}, por si acaso."]

def leer(sem):
    s = open(os.path.join(AQUI, "guiones", f"semana{sem}.md")).read(); vids = []
    for b in re.split(r"\n## ", s)[1:]:
        L = b.split("\n"); cab = [x.strip() for x in L[0].split("|")]
        v = dict(id=cab[0], tipo=cab[1], juegos=cab[2].split(","), plat=cab[3] if len(cab) > 3 else "", frases=[], gancho="", texto="")
        for x in L[1:]:
            if x.startswith("gancho:"): v["gancho"] = x[7:].strip()
            elif x.startswith("texto:"): v["texto"] = x[6:].strip()
            elif x.startswith("- "):
                esc, fr = [y.strip() for y in x[2:].split("|", 1)]; v["frases"].append(dict(e=esc, f=fr))
        vids.append(v)
    return vids

HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:"Inter";font-weight:600;src:url(fuentes/Inter-SemiBold.otf)}@font-face{font-family:"Inter";font-weight:700;src:url(fuentes/Inter-Bold.otf)}
@font-face{font-family:"Inter";font-weight:800;src:url(fuentes/Inter-ExtraBold.otf)}@font-face{font-family:"Inter Display";font-weight:900;src:url(fuentes/InterDisplay-Black.otf)}
@font-face{font-family:"DejaVu Sans Mono";font-weight:700;src:url(fuentes/DejaVuSansMono-Bold.ttf)}
html,body{margin:0;background:#000;width:1080px;height:1920px;overflow:hidden}canvas{display:block}</style></head>
<body><canvas id="c" width="1080" height="1920"></canvas>
<div style="position:absolute;left:-99px;font:900 10px 'Inter Display'">.<span style="font:800 10px Inter">.</span><span style="font:700 10px 'DejaVu Sans Mono'">.</span></div>
<script src="datos.js"></script><script src="voz.js"></script><script src="motor.js"></script><script src="escenas.js"></script><script src="comp.js"></script><script src="montaje.js"></script></body></html>"""

PROPIOS = {'valve': 'Valve', 'windows': 'Windows', 'gta': 'GTA', 'nes': 'NES', 'popopo': 'Popopo', 'flash': 'Flash', 'bafta': 'BAFTA', 'urss': 'URSS', 'mac': 'Mac',
           'congreso': 'Congreso', 'puck-man': 'Puck-Man', 'nasa': 'NASA', 'half-life': 'Half-Life', 'pete': 'Pete', 'x': 'X'}
def frase_gancho(g):
    out = []
    for w in g.lower().split(" "):
        core = w.strip("¿?¡!.,:…"); out.append(w.replace(core, PROPIOS[core]) if core in PROPIOS else w)
    s = " ".join(out); return re.sub(r"^([¿¡…]*)(\w)", lambda m: m.group(1) + m.group(2).upper(), s)
try:
    sys.path.insert(0, AQUI); from reparto import R as REPARTO
except Exception: REPARTO = {}
def textoPublicacion(v, js):
    g = (REPARTO.get(v["id"], (None,))[0]) or v["gancho"]
    if v["tipo"] == "ab":
        tit = " o ".join(j["titulo"] for j in js)
        return (f"{frase_gancho(g)} 👀\n\n{tit}: ¿cuál eliges? Te leo en comentarios 👇\n\n"
                "📚 Más historias y curiosidades de videojuegos en pillaojuegos.com\n\n#videojuegos #gaming #gamer #aob #queprefieres #fyp #parati")
    limpio = [re.sub(r"\*", "", f["f"]) for f in v["frases"]]
    return (f"{frase_gancho(g)} 🤯\n\n{' '.join(limpio[:3])}\n\n{limpio[-1]}\n\n¿Lo sabías? Cuéntamelo en los comentarios 👇\n\n"
            "📚 Más historias y curiosidades de videojuegos en pillaojuegos.com\n\n#videojuegos #historiasgaming #curiosidades #gaming #gamer #fyp #parati")

for sem in SEMANAS:
    textos = [f"# Semana {sem}: textos para TikTok e Instagram\n"]
    for k, v in enumerate(leer(sem)):
        js = []
        for jid in v["juegos"]:
            j = J.get(jid.strip())
            if not j: print("FALTA JUEGO", v["id"], jid); continue
            o = mejor(j, v["plat"] or None)
            if not o: print("SIN PRECIO", v["id"], jid); continue
            js.append(dict(id=j["id"], titulo=j["titulo"], precio=eur(o["precio"]), voz=eur_voz(o["precio"]), tienda=T.get(o["tienda"], o["tienda"]), plat=o.get("plataforma", ""), img_url=portada(j), url=o.get("url", "")))
        if not js: continue
        frases = list(v["frases"])
        if v["tipo"] == "ab":
            fr = f"Por cierto: {js[0]['titulo']} está hoy a {js[0]['voz']}" + (f", y {js[1]['titulo']} a {js[1]['voz']}." if len(js) > 1 else ".")
        else:
            fr = FRASE_H[(k * 5 + int(sem)) % len(FRASE_H)].format(p=js[0]["voz"], t=js[0]["tienda"])
        pass  # sin frase de precio (Pol no quiere promoción en los vídeos)
        for i, j in enumerate(js): j["img"] = f"portada{i}.jpg"
        slug = "l3-" + v["id"]; carp = os.path.join(RENDER, slug); os.makedirs(carp, exist_ok=True)
        datos = dict(id=v["id"], tipo=v["tipo"], gancho=v["gancho"], frases=frases, juegos=[{x: j[x] for x in ("titulo", "precio", "tienda", "plat", "img")} for j in js])
        open(os.path.join(carp, "datos.js"), "w").write("window.DATOS = " + json.dumps(datos, ensure_ascii=False, indent=1) + ";\n")
        if not os.path.exists(os.path.join(carp, "voz.js")): open(os.path.join(carp, "voz.js"), "w").write("// sin voz todavía\n")
        open(os.path.join(carp, "index.html"), "w").write(HTML)
        open(os.path.join(carp, "portadas.txt"), "w").write("\n".join(j["img_url"] for j in js) + "\n")
        open(os.path.join(carp, "render.sh"), "w").write("#!/bin/bash\nset -eu\nbash ../_lote3/grabar.sh " + slug + "\n")
        textos.append(f"\n## {v['id']}.mp4\n\n```\n{textoPublicacion(v, js)}\n```\n")
        print(slug, "·", " | ".join(f"{j['titulo']} {j['precio']} {j['tienda']}" for j in js), "·", sum(len(re.sub(r'\*', '', f['f'])) for f in frases), "caracteres")
    os.makedirs(os.path.join(AQUI, "textos"), exist_ok=True)
    open(os.path.join(AQUI, "textos", f"semana{sem}.md"), "w").write("".join(textos))
