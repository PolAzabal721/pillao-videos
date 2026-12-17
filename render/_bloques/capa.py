#!/usr/bin/env python3
"""Capa de encima para los vídeos de bloques: gancho, subtítulos (palabra clave en etiqueta roja), icono que salta y cierre.
Uso: python3 capa.py <carpeta_proyecto> <carpeta_fotogramas> <carpeta_salida>"""
import os, sys, json, math, re
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import texturas as TX
P, ENT, SAL = sys.argv[1:4]; os.makedirs(SAL, exist_ok=True)
PL = json.load(open(os.path.join(P, "plan.json"), encoding="utf8")); FPS = 30; W, H = 1080, 1920
FB = os.path.join(AQUI, "bricolage.woff2")
def fnt(s): return ImageFont.truetype(FB, s)
K = (20, 14, 10)

def eob(x):
    x = max(0., min(1., x)); c = 1.70158 * 1.3; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def trozos(w):
    out, cur = [], []
    for k, x in enumerate(w):
        cur.append(x); largo = len(" ".join(y[0] for y in cur)); fin = re.search(r"[.,:;!?»]$", x[0])
        if largo > 15 or len(cur) >= 3 or (fin and largo > 6) or k == len(w) - 1: out.append(cur); cur = []
    if cur: out.append(cur)
    return out
for f in PL["frases"]: f["tr"] = trozos(f["w"])

# icono de cada frase: la primera cosa de la escena (o el nombre de la escena)
import importlib.util
EMO = {}
src = open(os.path.join(AQUI, "motor.py"), encoding="utf8").read()
m = re.search(r"^EMO = (\{.*?\})\n", src, re.S | re.M); EMO = eval(m.group(1))
PERS = set(re.findall(r'^ "?([a-z]+)": dict|, "([a-z]+)": dict', src, re.M) and [])
TIP = set(x for x in re.findall(r'"([a-z]+)": dict\(', src))
def icono_de(e):
    nombres = []
    if e.startswith("c:"):
        resto = e[2:].partition("/")[2]
        for it in resto.split("+"):
            n = re.match(r"[a-z_]+", it); n = n.group(0) if n else ""
            if n and n not in TIP and n not in ("dice", "piensa"): nombres.append(n)
    else: nombres.append(e)
    return None if nombres else None  # si la escena ya tiene su cosa en 3D, no se repite encima
ICON = {}
for f in PL["frases"]:
    em = icono_de(f["e"])
    if em: ICON[f["e"]] = Image.open(TX.emoji(em)).convert("RGBA")

def texto_borde(d, xy, s, fn, fill="white", borde=11, ancla="mm"):
    d.text(xy, s, font=fn, fill=fill, anchor=ancla, stroke_width=borde, stroke_fill=K)

def subtitulos(im, d, f, lt):
    tr = f["tr"]; tz = next((c for c in tr if c[0][1] - .05 <= lt <= c[-1][2] + .2), None)
    if not tz:
        prev = [c for c in tr if c[0][1] <= lt]
        if not prev or lt > prev[-1][-1][2] + .5: return
        tz = prev[-1]
    ap = eob((lt - tz[0][1]) / .16); tam = int(84 * (.85 + .15 * ap)); fn = fnt(tam); esp = 26
    pal = [x[0] for x in tz]; anchos = [d.textlength(p, font=fn) for p in pal]
    pads = [34 if x[3] else 0 for x in tz]
    tot = sum(anchos) + sum(pads) + esp * (len(pal) - 1)
    lineas = [list(range(len(pal)))]
    if tot > 940 and len(pal) > 1: m_ = math.ceil(len(pal) / 2); lineas = [list(range(m_)), list(range(m_, len(pal)))]
    y0 = 1330
    for li, ln in enumerate(lineas):
        tw = sum(anchos[k] + pads[k] for k in ln) + esp * (len(ln) - 1); x = W / 2 - tw / 2; y = y0 + (li - (len(lineas) - 1) / 2) * tam * 1.25
        for k in ln:
            wd = tz[k]; activo = lt >= wd[1] - .03
            if wd[3]:
                d.rounded_rectangle([x, y - tam * .62, x + anchos[k] + pads[k], y + tam * .58], radius=int(tam * .32), fill=(232, 48, 52), outline=K, width=5)
                texto_borde(d, (x + (anchos[k] + pads[k]) / 2, y), wd[0], fn, "white" if activo else (255, 225, 225), 8)
            else:
                texto_borde(d, (x + anchos[k] / 2, y), wd[0], fn, "white" if activo else (215, 215, 215), 11)
            x += anchos[k] + pads[k] + esp

def gancho(im, d, t):
    g = PL.get("gancho") or ""
    if not g or t > 2.9: return
    ent = eob(t / .3); sal = 1 - max(0, min(1, (t - 2.45) / .45))
    if sal <= 0: return
    tam = int(118 * (.6 + .4 * ent)); fn = fnt(tam); pal = g.split(); lin = []; cur = ""
    for p in pal:
        pr = (cur + " " + p).strip()
        if d.textlength(pr, font=fn) > 930 and cur: lin.append(cur); cur = p
        else: cur = pr
    lin.append(cur)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    for i, l in enumerate(lin):
        y = 420 + (i - (len(lin) - 1) / 2) * tam * 1.08
        dc.text((W / 2, y), l, font=fn, fill=(255, 210, 63) if i % 2 == 0 else (255, 255, 255), anchor="mm", stroke_width=16, stroke_fill=K)
    if sal < 1: capa.putalpha(capa.getchannel("A").point(lambda v: int(v * sal)))
    im.alpha_composite(capa)

def icono(im, f, lt):
    ic = ICON.get(f["e"])
    if ic is None or lt > f["d"] + .2: return
    s = eob((lt - .1) / .3)
    if s <= .02: return
    sz = int(200 * s); i2 = ic.resize((sz, sz), Image.LANCZOS).rotate(math.sin(lt * 4) * 7, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(i2, (int(W / 2 - i2.width / 2), int(1185 - i2.height / 2)))

def cierre(im, d, t):
    a = PL["fin"]
    if t < a or not PL.get("juegos"): return
    J = (PL.get("juegos") or [{}])[0]; u = t - a
    k = eob(u / .35); fn = fnt(70)
    if k > .05:
        txt = "pillaojuegos.com"; w_ = d.textlength(txt, font=fn) + 80
        cx, cy = W / 2, 1600; ww, hh = w_ * k, 130 * k
        d.rounded_rectangle([cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2], radius=34, fill=(255, 210, 63), outline=K, width=7)
        if k > .8: d.text((cx, cy), txt, font=fn, fill=K, anchor="mm")
    k2 = eob((u - .25) / .35)
    if k2 > .05 and J.get("tienda"):
        f2 = fnt(56); txt = f"en {J['tienda']}"; w2 = d.textlength(txt, font=f2) + 60
        d.rounded_rectangle([W / 2 - w2 / 2 * k2, 1440 - 50 * k2, W / 2 + w2 / 2 * k2, 1440 + 50 * k2], radius=26, fill=(232, 48, 52), outline=K, width=6)
        if k2 > .8: d.text((W / 2, 1440), txt, font=f2, fill="white", anchor="mm", stroke_width=3, stroke_fill=K)
    k3 = eob((u - .1) / .35)
    if k3 > .05:
        f3 = fnt(int(96 * k3)); texto_borde(d, (W / 2, 330), "¿Lo quieres más barato?", f3, (255, 210, 63), 14)

arch = sorted(x for x in os.listdir(ENT) if x.endswith(".jpg"))
for nombre in arch:
    n = int(nombre.split(".")[0]); t = (n - 1) / FPS
    im = Image.open(os.path.join(ENT, nombre)).convert("RGBA")
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for f in PL["frases"]:
        if f["t0"] - .05 <= t < f["t0"] + f["d"] + .6 and (t < PL["fin"] or not PL.get("juegos")):
            lt = t - f["t0"]; icono(im, f, lt); d = ImageDraw.Draw(im); subtitulos(im, d, f, lt)
    gancho(im, d, t); d = ImageDraw.Draw(im); cierre(im, d, t)
    im.convert("RGB").save(os.path.join(SAL, nombre), quality=92)
print("capa:", len(arch), "fotogramas")
