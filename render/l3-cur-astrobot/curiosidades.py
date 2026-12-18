#!/usr/bin/env python3
"""Vídeo de curiosidades estilo «Explicando videojuegos»: fondo oscuro con greca, título serif crema/dorado, clip enmarcado con etiqueta
y subtítulos palabra a palabra. Uso: python3 curiosidades.py <proyecto con datos.js y voz.js> <clip.mp4> <salida_fotogramas>"""
import sys, os, json, math, re
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); FS = os.path.join(AQ, "node_modules/@fontsource")
P, CLIP, SAL = sys.argv[1:4]; os.makedirs(SAL, exist_ok=True)
W, H, FPS = 1080, 1920, 30
def F(n, s): return ImageFont.truetype(os.path.join(FS, n), s)
SERIF = lambda s: F("playfair-display/files/playfair-display-latin-900-normal.woff2", s)
MONO = lambda s: F("space-mono/files/space-mono-latin-400-normal.woff2", s)
MONOB = lambda s: F("space-mono/files/space-mono-latin-700-normal.woff2", s)
SANS = lambda s: F("inter/files/inter-latin-800-normal.woff2", s)
CREMA, ORO, FONDO, TINTA = (240, 228, 205), (232, 176, 74), (20, 13, 10), (24, 16, 12)

def js(r): return json.loads(open(r, encoding="utf8").read().split("=", 1)[1].strip().rstrip(";"))
D = js(os.path.join(P, "datos.js")); V = js(os.path.join(P, "voz.js")) if os.path.exists(os.path.join(P, "voz.js")) else {"frases": []}
ESC = json.load(open(os.path.join(P, "escenas.json"), encoding="utf8"))
fr = D["frases"]; t = .4
for i, f in enumerate(fr):
    v = V["frases"][i] if i < len(V.get("frases", [])) else None
    limpio = f["f"].replace("*", "")
    f["d"] = v["d"] if v else max(1.6, len(limpio) / 14.5)
    if v: f["w"] = v["w"]
    else:
        pal = limpio.split(); tot = sum(len(x) + 1 for x in pal); acc = 0; f["w"] = []
        for x in pal: a = acc / tot * f["d"]; acc += len(x) + 1; f["w"].append([x, a, acc / tot * f["d"]])
    claves = set(x.lower().strip('.,:;!?¿¡…') for m in re.findall(r"\*([^*]+)\*", f["f"]) for x in m.split())
    for w_ in f["w"]: w_.append(w_[0].lower().strip('.,:;!?¿¡…') in claves)
    f["t0"] = t; t += f["d"] + .22
FIN = t; DUR = FIN + 1.8; N = int(DUR * FPS)
SFX = ["revelado", "dados", "titular", "consola_nueva", "cohete", "herramientas", "trofeo", "monedas", "chat_movil"]
json.dump([{"e": SFX[i % len(SFX)], "t0": f["t0"]} for i, f in enumerate(fr)], open(os.path.join(P, "t0.json"), "w"))

def eo(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def eob(x): x = max(0., min(1., x)); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# fondo con greca (una vez)
fondo = Image.new("RGB", (W, H), FONDO); d = ImageDraw.Draw(fondo); col = (33, 21, 14)
paso = 150
for y0 in range(-paso, H + paso, paso):
    for x0 in range(-paso, W + paso, paso):
        p = [(x0, y0 + 120), (x0, y0), (x0 + 120, y0), (x0 + 120, y0 + 90), (x0 + 30, y0 + 90), (x0 + 30, y0 + 30), (x0 + 90, y0 + 30), (x0 + 90, y0 + 60), (x0 + 60, y0 + 60)]
        d.line(p, fill=col, width=7, joint="curve")
vig = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(vig); dv.ellipse([-300, -200, W + 300, H + 200], fill=255); vig = vig.filter(ImageFilter.GaussianBlur(220))
fondo = Image.composite(fondo, Image.new("RGB", (W, H), (10, 6, 5)), vig).convert("RGBA")

cap = cv2.VideoCapture(CLIP); SFPS = cap.get(cv2.CAP_PROP_FPS) or 60
CACHE = {}
def clip_frame(tsrc):
    k = int(tsrc * SFPS)
    if k in CACHE: return CACHE[k]
    cap.set(cv2.CAP_PROP_POS_FRAMES, k); ok, im = cap.read()
    if not ok: return CACHE.get(max(CACHE) if CACHE else 0)
    if len(CACHE) > 8: CACHE.clear()
    CACHE[k] = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)); return CACHE[k]

def chip(dr, xy, texto, fn, fondo_=CREMA, tinta=TINTA, pad=(16, 8)):
    w = dr.textlength(texto, font=fn); x, y = xy
    dr.rectangle([x, y, x + w + pad[0] * 2, y + fn.size + pad[1] * 2], fill=fondo_); dr.text((x + pad[0], y + pad[1] - 2), texto, font=fn, fill=tinta)
    return w + pad[0] * 2

def trozos(ws):
    out, cur = [], []
    for k, x in enumerate(ws):
        cur.append(x); largo = len(" ".join(y[0] for y in cur))
        if largo > 16 or len(cur) >= 3 or re.search(r"[.,:;!?…]$", x[0]) or k == len(ws) - 1: out.append(cur); cur = []
    return out

def frame(n):
    t = n / FPS; im = fondo.copy(); dr = ImageDraw.Draw(im)
    if t >= FIN:  # cierre
        u = t - FIN; k = eob(u / .4)
        fn = SERIF(int(120 * (.7 + .3 * k))); dr.text((W / 2, 860), "PILLAO", font=fn, fill=CREMA, anchor="mm"); dr.text((W / 2, 990), "JUEGOS.", font=fn, fill=ORO, anchor="mm")
        if u > .3: dr.text((W / 2, 1120), "pillaojuegos.com", font=SANS(46), fill=CREMA, anchor="mm")
        return im
    i = max(k for k, f in enumerate(fr) if f["t0"] - .22 <= t or k == 0); f = fr[i]; e = ESC[i]; lt = t - f["t0"]
    # clip
    a_ = eob((lt + .22) / .45); rot = e.get("giro", (-1.5 if i % 2 else 1.5)); cw = 960; chh = int(cw * 9 / 16)
    src = clip_frame(e["clip"] + max(0, lt + .22) * e.get("vel", 1.0))
    zoom = 1 + .06 * eo((lt + .22) / max(1, f["d"]))
    sw, sh = src.size; cx_, cy_ = e.get("centro", (.5, .5)); vw, vh = sw / zoom, sh / zoom
    x0 = min(max(0, sw * cx_ - vw / 2), sw - vw); y0 = min(max(0, sh * cy_ - vh / 2), sh - vh)
    c = src.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((cw, chh), Image.BILINEAR)
    marco = Image.new("RGBA", (cw + 24, chh + 24), CREMA + (255,)); marco.paste(c, (12, 12))
    s = .6 + .4 * a_
    marco = marco.resize((int(marco.width * s), int(marco.height * s)), Image.BILINEAR).rotate(rot * (1 - .5 * a_), resample=Image.BICUBIC, expand=True)
    sombra = Image.new("RGBA", marco.size, (0, 0, 0, 0)); sombra.putalpha(marco.getchannel("A").point(lambda v: v // 2)); sombra = sombra.filter(ImageFilter.GaussianBlur(18))
    py = 830
    im.alpha_composite(sombra, (int(W / 2 - marco.width / 2 + 10), int(py - marco.height / 2 + 22))); im.alpha_composite(marco, (int(W / 2 - marco.width / 2), int(py - marco.height / 2)))
    dr = ImageDraw.Draw(im)
    # etiqueta bajo el clip y nota
    if lt > .1: chip(dr, (90, py + chh / 2 + 40), e.get("etiqueta", "ASTRO BOT · TEAM ASOBI · PS5 · 2024"), MONO(24))
    if e.get("nota") and lt > .7:
        n1, n2 = e["nota"]; fn1, fn2 = MONO(20), MONOB(28); x, y = 110, py - chh / 2 + 30
        w_ = max(dr.textlength(n1, font=fn1), dr.textlength(n2, font=fn2)) + 32
        dr.rectangle([x, y, x + w_, y + 80], fill=(28, 18, 13)); dr.rectangle([x, y, x + 5, y + 80], fill=(230, 90, 60))
        dr.text((x + 18, y + 8), n1, font=fn1, fill=(230, 90, 60)); dr.text((x + 18, y + 34), n2, font=fn2, fill=CREMA)
    # antetítulo y título
    fk = MONO(27); k1 = e.get("ante", "EXPLICANDO VIDEOJUEGOS"); dr.text((90, 168), k1, font=fk, fill=CREMA)
    if e.get("ante2"): dr.text((90 + dr.textlength(k1 + " · ", font=fk), 168), e["ante2"], font=fk, fill=ORO); dr.text((90 + dr.textlength(k1, font=fk), 168), " · ", font=fk, fill=CREMA)
    for li, (txt, colr) in enumerate(((e["t1"], CREMA), (e["t2"], ORO))):
        k = eo((lt + .1 - li * .12) / .35)
        if k <= 0: continue
        fn = SERIF(118); y = 228 + li * 128 + (1 - k) * 40
        capa = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
        dc.text((94, 6), txt, font=fn, fill=(0, 0, 0, 170)); dc.text((88, 0), txt, font=fn, fill=colr + (255,))
        if k < 1: capa.putalpha(capa.getchannel("A").point(lambda v: int(v * k)))
        im.alpha_composite(capa, (0, int(y)))
    dr = ImageDraw.Draw(im)
    # subtítulos palabra a palabra
    tz = None
    for ch in trozos(f["w"]):
        if ch[0][1] - .06 <= lt: tz = ch
    if tz and lt <= tz[-1][2] + .5:
        fn = SANS(70); esp = 20; pal = [w_[0] for w_ in tz]; an = [dr.textlength(p, font=fn) for p in pal]
        x = W / 2 - (sum(an) + esp * (len(pal) - 1)) / 2; y = 1290
        for k, w_ in enumerate(tz):
            dicho = lt >= w_[1] - .02; col_ = ORO if (w_[3] or (dicho and lt < w_[2] + .05 and False)) else CREMA if dicho else (150, 140, 125)
            if w_[3] and not dicho: col_ = (170, 130, 70)
            dr.text((x, y), w_[0], font=fn, fill=col_, stroke_width=6, stroke_fill=(8, 5, 4)); x += an[k] + esp
    return im

for n in range(N):
    if os.environ.get("SOLO") and str(n) not in os.environ["SOLO"].split(","): continue
    frame(n).convert("RGB").save(os.path.join(SAL, f"{n:05d}.jpg"), quality=92)
print("fotogramas", N, "duración", round(DUR, 2))
