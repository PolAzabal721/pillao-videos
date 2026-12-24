#!/usr/bin/env python3
"""Catálogo de vídeos para el panel de Pillao (pillaojuegos.com/videos.html, «Del repositorio»).

Norma de Pol: cada vídeo tiene su TXT, con el mismo nombre y al lado (v2-ftl.mp4 + v2-ftl.txt):

    TÍTULO: Pidieron 10.000 $ y les dieron 200.000 🤯

    DESCRIPCIÓN:
    …el texto entero, con sus etiquetas…

Qué hace (flujo «Catálogo de vídeos», cada hora):
  1. Mira todos los MP4 de las publicaciones y de la carpeta cola/ de la rama buffer-cola.
  2. Si a un vídeo le falta su TXT en la publicación y está en textos/, lo pone al lado.
  3. Lee cada TXT, saca miniatura, duración y medidas (solo de los vídeos nuevos o cambiados) y lo guarda
     todo en la rama «catalogo»: catalogo.json y mini/<nombre>.jpg.
Si algo falla con un vídeo, se queda lo que había de ese vídeo. Si no sale ninguno, no se toca nada.
"""
import json, os, re, subprocess, sys, urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "PolAzabal721/pillao-videos")
SAL = sys.argv[1]                       # carpeta con la rama «catalogo»
FUERA = re.compile(r"prueba|piloto|palo")  # publicaciones de pruebas: no salen en el panel
CRUDO = f"https://raw.githubusercontent.com/{REPO}/"


def api(ruta):
    return json.loads(subprocess.run(["gh", "api", "--paginate", "--slurp", ruta], check=True, capture_output=True, text=True).stdout)


def bajar(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode("utf-8-sig")


def leer_txt(t):
    m = re.match(r"\s*T[ÍI]TULO:\s*(.+?)\s*\n+\s*DESCRIPCI[ÓO]N:\s*\n(.*)\Z", t, re.S | re.I)
    if not m:
        raise ValueError("no empieza por TÍTULO: y DESCRIPCIÓN:")
    return m[1].strip(), m[2].strip()


def lote(tag):
    return "¿A o B?" if tag.startswith("v2-ab") else "Bloques v2" if tag.startswith("v2-") else "Antiguos"


def mirar(url, destino):
    """Miniatura, duración y medidas sin bajar el vídeo entero."""
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", url], check=True, capture_output=True, text=True, timeout=180).stdout)
    tmp = destino + ".nueva.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.2", "-i", url, "-frames:v", "1", "-vf", "scale=180:320:force_original_aspect_ratio=increase,crop=180:320", "-q:v", "5", tmp], check=True, timeout=180)
    os.replace(tmp, destino)
    return round(float(d["format"]["duration"]), 1), d["streams"][0]["width"], d["streams"][0]["height"]


def main():
    fich = os.path.join(SAL, "catalogo.json")
    antes = {v["k"]: v for v in json.load(open(fich))["videos"]} if os.path.exists(fich) else {}
    os.makedirs(os.path.join(SAL, "mini"), exist_ok=True)
    videos, avisos = {}, []
    pubs = [r for p in api(f"repos/{REPO}/releases?per_page=100") for r in p if not r["draft"] and not FUERA.search(r["tag_name"])]
    for r in sorted(pubs, key=lambda r: r["created_at"], reverse=True):
        activos = {a["name"]: a for a in r["assets"] if a["state"] == "uploaded"}
        for n, a in sorted(activos.items()):
            k = n[:-4]
            if not n.endswith(".mp4") or not re.fullmatch(r"[a-z0-9-]+", k) or k in videos:
                continue
            txt = activos.get(k + ".txt")
            local = os.path.join("textos", k + ".txt")
            if not txt and os.path.exists(local):
                if not os.environ.get("SIN_SUBIR"):
                    subprocess.run(["gh", "release", "upload", r["tag_name"], local, "-R", REPO, "--clobber"], check=True)
                    print("TXT puesto junto a", n)
                texto = open(local, encoding="utf-8").read()
            else:
                texto = bajar(txt["browser_download_url"] + "?v=" + txt["updated_at"]) if txt else None
            videos[k] = dict(k=k, lote=lote(r["tag_name"]), url=a["browser_download_url"], tam=a["size"], sello=a["updated_at"], creado=a["updated_at"], texto=texto)
    arbol = api(f"repos/{REPO}/git/trees/buffer-cola?recursive=1")[0]["tree"]
    rutas = {x["path"]: x for x in arbol}
    for p, x in sorted(rutas.items()):
        m = re.fullmatch(r"cola/([a-z0-9-]+)\.mp4", p)
        if m and m[1] not in videos:
            t = f"cola/{m[1]}.txt"
            videos[m[1]] = dict(k=m[1], lote="Antiguos", url=CRUDO + "buffer-cola/" + p, tam=x.get("size", 0), sello=x["sha"], creado="", texto=bajar(CRUDO + "buffer-cola/" + t) if t in rutas else None)
    if not videos:
        sys.exit("No ha salido ningún vídeo: no se toca el catálogo")
    sal, textos = [], {}
    for k, v in videos.items():
        a, texto = antes.get(k), v.pop("texto")
        v["titulo"] = v["texto"] = ""
        if texto is None:
            avisos.append(f"{k}: le falta su TXT")
        else:
            try:
                v["titulo"], v["texto"] = leer_txt(texto)
                if v["texto"] in textos:
                    avisos.append(f"{k}: tiene la misma descripción que {textos[v['texto']]}")
                textos[v["texto"]] = k
            except ValueError as e:
                avisos.append(f"{k}: el TXT {e}")
                if a:
                    v["titulo"], v["texto"] = a["titulo"], a["texto"]
        mini = os.path.join(SAL, "mini", k + ".jpg")
        if a and a.get("sello") == v["sello"] and os.path.exists(mini) and a.get("dur"):
            v.update(dur=a["dur"], ancho=a["ancho"], alto=a["alto"])
        else:
            try:
                v["dur"], v["ancho"], v["alto"] = mirar(v["url"], mini)
            except Exception as e:
                avisos.append(f"{k}: no se ha podido sacar la miniatura ({type(e).__name__})")
                v.update(dur=(a or {}).get("dur"), ancho=(a or {}).get("ancho"), alto=(a or {}).get("alto"))
        sal.append(v)
    json.dump({"videos": sal, "avisos": avisos}, open(fich, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for m in os.listdir(os.path.join(SAL, "mini")):
        if m[:-4] not in videos:
            os.remove(os.path.join(SAL, "mini", m))
    print(len(sal), "vídeos,", sum(1 for v in sal if v["texto"]), "con su TXT")
    for a in avisos:
        print("::warning::" + a)


main()
