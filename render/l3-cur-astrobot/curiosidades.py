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


# ---------- visuales para explicar (en vez del clip, o encima) ----------
ROJO = (226, 74, 58)
def panel(im, cx, cy, w, h, fondo_=CREMA, rot=0, s=1.0):
    pa = Image.new("RGBA", (w, h), fondo_ + (255,)); return pa
def pegar(im, capa, cx, cy, rot=0, s=1.0):
    if s != 1: capa = capa.resize((max(1, int(capa.width * s)), max(1, int(capa.height * s))), Image.BILINEAR)
    if rot: capa = capa.rotate(rot, resample=Image.BICUBIC, expand=True)
    sombra = Image.new("RGBA", capa.size, (0, 0, 0, 0)); sombra.putalpha(capa.getchannel("A").point(lambda v: v // 2)); sombra = sombra.filter(ImageFilter.GaussianBlur(16))
    im.alpha_composite(sombra, (int(cx - capa.width / 2 + 10), int(cy - capa.height / 2 + 20))); im.alpha_composite(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)))
def carta(txt, sub, colfondo, tinta, w=400, h=540):
    c = Image.new("RGBA", (w, h), colfondo + (255,)); d = ImageDraw.Draw(c)
    d.rectangle([14, 14, w - 15, h - 15], outline=tinta, width=3)
    fn = SERIF(120 if len(txt) <= 4 else 96); d.text((w / 2, h / 2 - 20), txt, font=fn, fill=tinta, anchor="mm")
    d.text((w / 2, h - 70), sub, font=MONO(24), fill=tinta, anchor="mm"); return c
def vis_giro(im, v, lt, kt):
    # dos cartas: la izquierda se da la vuelta y pasa de A a B en el momento de la palabra clave
    u = (lt - kt + .2) / .5; e_ = max(0, min(1, u))
    a = carta(v["a"], v.get("sa", ""), CREMA, TINTA); b = carta(v["b"], v.get("sb", ""), ORO, TINTA)
    k = abs(math.cos(e_ * math.pi)); cara = a if e_ < .5 else b
    cw = max(2, int(cara.width * k)); c = cara.resize((cw, cara.height), Image.BILINEAR)
    ap = eob(lt / .4); pegar(im, c, W / 2, 830, -2 + 4 * e_, .6 + .4 * ap)
    if e_ >= 1 and v.get("sello"):
        se = Image.new("RGBA", (420, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(se); d.rectangle([4, 4, 416, 116], outline=ROJO, width=8); d.text((210, 60), v["sello"], font=MONOB(52), fill=ROJO, anchor="mm")
        pegar(im, se, W / 2 + 150, 1110, 12, eob((lt - kt - .35) / .25) * 1.0 + .001)
def vis_tacha(im, v, lt, kt):
    c = Image.new("RGBA", (900, 520), CREMA + (255,)); d = ImageDraw.Draw(c); d.rectangle([14, 14, 885, 505], outline=TINTA, width=3)
    d.text((450, 60), v.get("arriba", ""), font=MONO(26), fill=TINTA, anchor="mm")
    fn = SERIF(130); d.text((450, 200), v["a"], font=fn, fill=TINTA, anchor="mm")
    u = max(0, min(1, (lt - kt + .1) / .35)); wa = d.textlength(v["a"], font=fn)
    if u > 0: d.line([(450 - wa / 2 - 20, 205), (450 - wa / 2 - 20 + (wa + 40) * u, 195)], fill=ROJO, width=14)
    if lt > kt + .25:
        k = eob((lt - kt - .25) / .3); f2 = SERIF(int(150 * max(.2, k))); d.text((450, 390), v["b"], font=f2, fill=(190, 120, 20), anchor="mm")
    pegar(im, c, W / 2, 830, 1.5, .6 + .4 * eob(lt / .4))
def vis_tilde(im, v, lt, kt):
    c = Image.new("RGBA", (920, 520), CREMA + (255,)); d = ImageDraw.Draw(c); d.rectangle([14, 14, 905, 505], outline=TINTA, width=3)
    fn = SERIF(150)
    d.text((225, 250), v["a"], font=fn, fill=TINTA, anchor="mm"); d.text((225, 420), v.get("sa", ""), font=MONO(24), fill=TINTA, anchor="mm")
    k = eob((lt - kt + .3) / .35)
    if k > 0:
        d.text((695, 250), v["b"], font=fn, fill=(190, 120, 20), anchor="mm"); d.text((695, 420), v.get("sb", ""), font=MONO(24), fill=TINTA, anchor="mm")
        u = max(0, min(1, (lt - kt) / .5))
        if u > 0: d.arc([655, 95, 765, 185], -90, -90 + 360 * u, fill=ROJO, width=9)
    d.text((460, 250), "VS", font=MONOB(60), fill=ROJO, anchor="mm")
    pegar(im, c, W / 2, 830, -1.5, .6 + .4 * eob(lt / .4))
def vis_linea(im, v, lt, kt):
    c = Image.new("RGBA", (940, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    u = max(0, min(1, (lt - .2) / 1.4)); x0, x1, y = 90, 850, 220
    d.line([(x0, y), (x0 + (x1 - x0) * u, y)], fill=CREMA, width=8)
    for k_, (x, lab, sub) in enumerate(((x0, v["a"], v.get("sa", "")), (x1, v["b"], v.get("sb", "")))):
        if k_ == 1 and u < 1: continue
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=ORO if k_ else CREMA); d.text((x, y - 80), lab, font=SERIF(84), fill=ORO if k_ else CREMA, anchor="mm"); d.text((x, y + 70), sub, font=MONO(24), fill=CREMA, anchor="mm")
    px = x0 + (x1 - x0) * u; d.ellipse([px - 14, y - 14, px + 14, y + 14], fill=ORO)
    if lt > kt - .1:
        k = eob((lt - kt + .1) / .3); f = MONOB(int(40 * max(.2, k))); w_ = d.textlength(v["medio"], font=f)
        d.rectangle([470 - w_ / 2 - 16, y + 120, 470 + w_ / 2 + 16, y + 180], fill=ORO); d.text((470, y + 150), v["medio"], font=f, fill=TINTA, anchor="mm")
    pegar(im, c, W / 2, 830)
def vis_contador(im, v, lt, kt):
    u = eo((lt - kt + .5) / 1.2); val = v["hasta"] * u
    txt = (f"{val:.1f}".replace(".", ",")) if v.get("dec") else f"{int(round(val))}"
    c = Image.new("RGBA", (940, 520), CREMA + (255,)); d = ImageDraw.Draw(c); d.rectangle([14, 14, 925, 505], outline=TINTA, width=3)
    d.text((470, 230), txt, font=SERIF(250), fill=TINTA, anchor="mm"); d.text((470, 400), v["sub"], font=MONOB(34), fill=(190, 120, 20), anchor="mm")
    pegar(im, c, W / 2, 830, 1.5, .6 + .4 * eob(lt / .4))
def vis_podio(im, v, lt, kt):
    c = Image.new("RGBA", (940, 520), CREMA + (255,)); d = ImageDraw.Draw(c); d.rectangle([14, 14, 925, 505], outline=TINTA, width=3)
    d.text((470, 60), v.get("arriba", ""), font=MONO(24), fill=TINTA, anchor="mm")
    for k_, (nom, largo, colr) in enumerate(v["filas"]):
        u = eo((lt - .2 - k_ * .35) / .8); y = 150 + k_ * 160
        d.text((50, y), f"{k_ + 1}º", font=SERIF(70), fill=TINTA, anchor="lm")
        d.rectangle([150, y - 38, 150 + 720 * largo * u, y + 38], fill=tuple(colr))
        if u > .6: d.text((170, y), nom, font=MONOB(28), fill=TINTA if k_ else TINTA, anchor="lm")
    pegar(im, c, W / 2, 830, -1.2, .6 + .4 * eob(lt / .4))
def vis_iconos(im, v, lt, kt):
    c = Image.new("RGBA", (940, 520), CREMA + (255,)); d = ImageDraw.Draw(c); d.rectangle([14, 14, 925, 505], outline=TINTA, width=3)
    n = v["n"]; d.text((470, 60), v.get("arriba", ""), font=MONO(24), fill=TINTA, anchor="mm")
    for k_ in range(n):
        x = 130 + (k_ % 5) * 170; y = 190 + (k_ // 5) * 170; on = lt >= kt - .6 + k_ * .12
        d.rectangle([x - 60, y - 60, x + 60, y + 60], fill=ORO if on else (225, 212, 188), outline=TINTA, width=3)
        if on: d.text((x, y), str(k_ + 1), font=SERIF(64), fill=TINTA, anchor="mm")
    pegar(im, c, W / 2, 830, 1.2, .6 + .4 * eob(lt / .4))
VIS = {"giro": vis_giro, "tacha": vis_tacha, "tilde": vis_tilde, "linea": vis_linea, "contador": vis_contador, "podio": vis_podio, "iconos": vis_iconos}
def flecha(im, a, b, u):
    dr = ImageDraw.Draw(im); x0, y0 = a; x1, y1 = b; x1_ = x0 + (x1 - x0) * u; y1_ = y0 + (y1 - y0) * u
    for k in range(0, 40):
        if k % 2 == 0: continue
        t0, t1 = k / 40, (k + 1) / 40
        if t0 > u: break
        dr.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * min(t1, u), y0 + (y1 - y0) * min(t1, u))], fill=ORO, width=7)
    if u >= 1:
        ang = math.atan2(y1 - y0, x1 - x0)
        for s_ in (-1, 1): dr.line([(x1, y1), (x1 - 34 * math.cos(ang + s_ * .5), y1 - 34 * math.sin(ang + s_ * .5))], fill=ORO, width=8)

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
    kt = next((w_[1] for w_ in f["w"] if w_[3]), f["d"] * .4)
    if e.get("vis"):
        VIS[e["vis"]["tipo"]](im, e["vis"], lt, kt); dr = ImageDraw.Draw(im); return titulo_y_subs(im, dr, f, e, lt, i)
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
    if e.get("flecha") and lt > e["flecha"][2]:
        fa = e["flecha"]; flecha(im, (fa[0][0], fa[0][1]), (fa[1][0], fa[1][1]), min(1, (lt - fa[2]) / .5)); dr = ImageDraw.Draw(im)
    return titulo_y_subs(im, dr, f, e, lt, i)

def titulo_y_subs(im, dr, f, e, lt, i):
    # antetítulo y título
    fk = MONO(27); k1 = e.get("ante", "EXPLICANDO VIDEOJUEGOS"); dr.text((90, 168), k1, font=fk, fill=CREMA)
    if e.get("ante2"): dr.text((90 + dr.textlength(k1 + " · ", font=fk), 168), e["ante2"], font=fk, fill=ORO); dr.text((90 + dr.textlength(k1, font=fk), 168), " · ", font=fk, fill=CREMA)
    for li, (txt, colr) in enumerate(((e["t1"], CREMA), (e["t2"], ORO))):
        k = eo((lt + .1 - li * .12) / .35)
        if k <= 0: continue
        tam = 118
        while tam > 60 and ImageDraw.Draw(im).textlength(txt, font=SERIF(tam)) > W - 180: tam -= 6
        fn = SERIF(tam); y = 228 + li * 128 + (1 - k) * 40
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
    if e.get("spoiler") and lt < f["d"]:
        chip(dr, (W - 90 - 230, 485), "¡SPOILER!", MONOB(30), ROJO, (255, 255, 255))
    return im

for n in range(N):
    if os.environ.get("SOLO") and str(n) not in os.environ["SOLO"].split(","): continue
    frame(n).convert("RGB").save(os.path.join(SAL, f"{n:05d}.jpg"), quality=92)
print("fotogramas", N, "duración", round(DUR, 2))
