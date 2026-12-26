#!/usr/bin/env python3
"""Acabado: brillo, viñeta, subtítulos (sin pisarse), gancho y precio. Uso: python3 capa.py <carpeta> <fotogramas> <salida.mp4>"""
import json, os, sys, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
P, E, SAL = sys.argv[1:4]; PL = json.load(open(P + "/plan.json")); W, H, FPS = 1080, 1920, 30
FB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_bloques", "bricolage.woff2"); K = (18, 12, 26)
def fn(s, c={}): return c.setdefault(s, ImageFont.truetype(FB, s))
def back(x, k=1.9): x = max(0., min(1., x)); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
COL = {"N": (255, 214, 64), "P": (255, 214, 64), "H": (110, 255, 176), "J": (120, 208, 255), "L": (255, 158, 208), "M": (255, 176, 120), "K": (150, 235, 255), "G": (196, 170, 255), "R": (170, 235, 255)}
GR = []   # grupos de subtítulos: cada uno termina cuando empieza el siguiente
for f in PL["frases"]:
    cur = []
    for k, w in enumerate(f["w"]):
        cur.append((w[0], f["t0"] + w[1], f["t0"] + w[2], w[3])); s = " ".join(x[0] for x in cur)
        if len(s) > 13 or len(cur) == 3 or w[0][-1] in ".,:;?!…" or k == len(f["w"]) - 1: GR.append([f["v"], cur]); cur = []
for i, g in enumerate(GR): g += [g[1][0][1] - .03, min(GR[i + 1][1][0][1] - .03 if i + 1 < len(GR) else 1e9, g[1][-1][2] + .35)]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vin = 1 - .30 * np.clip((((xx / W - .5) / .78) ** 2 + ((yy / H - .5) / .78) ** 2), 0, 1) ** 1.5; vin = cv2.merge([vin] * 3)
_sy = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sub_y.json")   # {"v2-X": [[desde, hasta, altura]]}: subtítulos en otra altura cuando tapan un texto importante
SY = (json.load(open(_sy)) if os.path.exists(_sy) else {}).get(os.path.basename(P.rstrip("/")), [])
def subt(d, t):
    g = next((g for g in GR if g[2] <= t < g[3]), None)
    if not g: return
    v, ws, a, _ = g; k = .8 + .2 * back((t - a) / .14); tam = 96
    while sum(d.textlength(x[0], font=fn(tam)) for x in ws) + 26 * (len(ws) - 1) > 930: tam -= 4
    F = fn(int(tam * k)); an = [d.textlength(x[0], font=F) for x in ws]; x = W / 2 - (sum(an) + 26 * (len(ws) - 1)) / 2; y = 1390 if t < TP - .1 or PL["juego"].get("cierre") else 1446; y = next((q for a_, b_, q in SY if a_ <= t < b_), y)
    for (s, b, c, cl), w in zip(ws, an):
        on = b - .03 <= t; act = on and t < c + .06; dy = -8 * math.sin(max(0, min(1, (t - b) / .18)) * math.pi) if on else 0
        if cl and on: d.rounded_rectangle([x - 16, y - tam * .64 + dy, x + w + 16, y + tam * .6 + dy], 24, fill=(232, 40, 58), outline=K, width=6)
        d.text((x + w / 2, y + dy), s, font=F, anchor="mm", fill=(255, 255, 255) if (cl or not act) else COL.get(v, COL["N"]), stroke_width=0 if cl and on else 12, stroke_fill=K); x += w + 26
_gy = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gancho_y.json")   # {"v2-X": [altura de la primera línea, separación, tamaño máximo]}: cuando el texto del principio choca con un cartel de la escena
GY = (json.load(open(_gy)) if os.path.exists(_gy) else {}).get(os.path.basename(P.rstrip("/")), [250, 128, 116])
def partes(g):   # un gancho largo sin puntos suspensivos se parte en dos líneas parecidas (en una sola saldría diminuto)
    q = [x.strip() for x in g.replace("…", "…|").split("|")]
    if len([x for x in q if x]) == 1 and len(g) > 18 and " " in g:
        w = g.split(); k = min(range(1, len(w)), key=lambda k: max(len(" ".join(w[:k])), len(" ".join(w[k:]))) + 6 * (w[k - 1] in ("DE", "NO", "UNA", "UN", "QUE", "PARA", "SI", "SE", "Y", "LO", "LA", "EL", "EN", "SU", "CON"))); q = [" ".join(w[:k]), " ".join(w[k:])]
    return q
def gancho(d, t):
    if t > 2.7 or not PL["gancho"]: return   # "gancho": "" en el guion = sin letrero al principio
    k = back((t + .1) / .3) if t < 2.4 else 1 - (t - 2.4) / .3
    if k <= .05: return
    for i, (s, c) in enumerate(zip(partes(PL["gancho"]), ((255, 255, 255), (255, 214, 64)))):
        tam = GY[2]
        while d.textlength(s, font=fn(tam)) > 940: tam -= 4
        d.text((W / 2, GY[0] + i * GY[1]), s, font=fn(max(8, int(tam * k))), anchor="mm", fill=c, stroke_width=int(16 * k), stroke_fill=K)
cx0 = W / 2; J = PL["juego"]; TP = PL["frases"][-1]["t0"] + .15
OP = PL.get("opciones"); TEAL, CORAL = (30, 200, 160), (255, 84, 92)
if OP:   # final «¿A o B?»: frases que empiezan por *A* y *B*, y la última es la pregunta
    IA = next(i for i, f in enumerate(PL["frases"]) if f["f"].startswith("*A*")); TA, TB, TQ = (PL["frases"][i]["t0"] - .05 for i in (IA, IA + 1, IA + 2)); FINV = PL["dur"]
def parte(d, s, F, w):
    ls, c = [], ""
    for p in s.split():
        if c and d.textlength(c + " " + p, font=F) > w: ls.append(c); c = p
        else: c = (c + " " + p).strip()
    return ls + [c]
def ficha(d, cx, cy, w, h, L, txt, col, k, tam):
    if k <= .04: return
    a, b = w / 2 * k, h / 2 * k; d.rounded_rectangle([cx - a, cy - b + 14, cx + a, cy + b + 14], 46 * k, fill=K); d.rounded_rectangle([cx - a, cy - b, cx + a, cy + b], 46 * k, fill=(255, 255, 255), outline=K, width=9)
    if k < .75: return
    if w > 700:
        r = 84; x = cx - a + 118; d.ellipse([x - r, cy - r, x + r, cy + r], fill=col, outline=K, width=8); d.text((x, cy - 4), L, font=fn(118), anchor="mm", fill=(255, 255, 255)); F = fn(tam); ls = parte(d, txt, F, w - 290); x0 = x + r + 36
        for i, l in enumerate(ls): d.text((x0, cy + (i - (len(ls) - 1) / 2) * tam * 1.02 - 4), l, font=F, anchor="lm", fill=(26, 18, 34))
    else:
        r = 66; y = cy - b + 22; d.ellipse([cx - r, y - r, cx + r, y + r], fill=col, outline=K, width=8); d.text((cx, y - 3), L, font=fn(92), anchor="mm", fill=(255, 255, 255)); F = fn(tam); ls = parte(d, txt, F, w - 96)
        for i, l in enumerate(ls): d.text((cx, cy + 34 + (i - (len(ls) - 1) / 2) * tam * 1.02), l, font=F, anchor="mm", fill=(26, 18, 34))
def opciones(d, t):
    if TA <= t < TQ:
        i = t >= TB; u = t - (TB if i else TA); f = (TQ if i else TB) - t; k = min(back(u / .28), 1 if f > .12 else max(0, f / .12)); ficha(d, W / 2, 268, 960, 250, "AB"[i], OP["ab"[i]], (TEAL, CORAL)[i], k, 76)
    elif t >= TQ:
        for i in (0, 1): u = t - TQ - .1 * i; p = 1 + .035 * max(0, math.sin((t - TQ) * 5.2 + i * math.pi)) * (t > TQ + .5); ficha(d, W / 2 + (i * 2 - 1) * 254, 330, 484, 270, "AB"[i], OP["ab"[i]], (TEAL, CORAL)[i], back(u / .3) * p, 58)
        k = back((t - TQ - .15) / .3)
        if k > .3: d.ellipse([W / 2 - 44 * k, 330 - 44 * k, W / 2 + 44 * k, 330 + 44 * k], fill=(255, 214, 64), outline=K, width=8); k > .8 and d.text((W / 2, 326), "o", font=fn(64), anchor="mm", fill=K)
        u = t - TQ - .55; k = back(u / .35)   # caja de comentario que se escribe sola
        if u > 0:
            w = 760 / 2 * k; y = 1580; d.rounded_rectangle([W / 2 - w, y - 58 * k + 10, W / 2 + w, y + 58 * k + 10], 58, fill=K); d.rounded_rectangle([W / 2 - w, y - 58 * k, W / 2 + w, y + 58 * k], 58, fill=(255, 255, 255), outline=K, width=8)
            if k > .85:
                q = int(u / .85) % 2; e = (u % .85) / .85; d.ellipse([W / 2 - 350, y - 36, W / 2 - 278, y + 36], fill=(214, 206, 226)); d.ellipse([W / 2 - 328, y - 24, W / 2 - 300, y + 4], fill=(150, 140, 170)); d.pieslice([W / 2 - 340, y + 2, W / 2 - 288, y + 54], 180, 360, fill=(150, 140, 170))
                if e < .16: d.text((W / 2 - 250, y - 4), "Comenta…", font=fn(54), anchor="lm", fill=(160, 152, 172))
                else: d.text((W / 2 - 250, y - 6), "AB"[q], font=fn(int(84 * back((e - .16) / .25))) if e > .18 else fn(20), anchor="lm", fill=(TEAL, CORAL)[q])
                d.ellipse([W / 2 + 278, y - 38, W / 2 + 354, y + 38], fill=(TEAL, CORAL)[q]); d.polygon([(W / 2 + 302, y - 18), (W / 2 + 338, y), (W / 2 + 302, y + 18)], fill=(255, 255, 255))
        if t > TQ + 1.1: d.text((W / 2, 1688), J.get("cierre", "pillaojuegos.com"), font=fn(40), anchor="mm", fill=(255, 255, 255), stroke_width=6, stroke_fill=K)   # marca, discreta
_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), "precio_y.json")   # altura del precio en los vídeos donde el sitio normal (1236) tapa el nombre del juego
PY = int(os.environ.get("PRECIO_Y") or (json.load(open(_py)) if os.path.exists(_py) else {}).get(os.path.basename(P.rstrip("/")), 1236))
def precio(d, t):
    if OP: return opciones(d, t)
    u = t - TP
    if u < 0: return
    if J.get("nada"): return   # "juego": {"nada": 1} = sin cierre
    if J.get("cierre"):   # final de marca, sin precio: solo la web
        k = back((u - .5) / .4)
        if u > .5: s = J["cierre"]; w = d.textlength(s, font=fn(92)) / 2 + 48; d.rounded_rectangle([cx0 - w * k, 1600 - 78 * k, cx0 + w * k, 1600 + 78 * k], 44, fill=(255, 214, 64), outline=K, width=9); k > .8 and d.text((cx0, 1596), s, font=fn(92), anchor="mm", fill=(24, 16, 30))
        return
    k = back(u / .4); cx, cy = W / 2, PY; a, b = 300 * k, 118 * k
    if k > .1:
        d.rounded_rectangle([cx - a, cy - b + 12, cx + a, cy + b + 12], 50, fill=K); d.rounded_rectangle([cx - a, cy - b, cx + a, cy + b], 50, fill=(255, 214, 64), outline=K, width=9); d.text((cx, cy - 4), J["precio"], font=fn(int(168 * max(.1, k))), anchor="mm", fill=(24, 16, 30))
    k = back((u - .35) / .35)
    if u > .35: s = f"en {J['tienda']} · visto el {J['fecha']}"; w = d.textlength(s, font=fn(44)) / 2 + 30; d.rounded_rectangle([cx - w * k, 1548 - 42 * k, cx + w * k, 1548 + 42 * k], 26, fill=(255, 255, 255), outline=K, width=6); k > .8 and d.text((cx, 1546), s, font=fn(44), anchor="mm", fill=(24, 16, 30))
    k = back((u - .7) / .35)
    if u > .7: s = "pillaojuegos.com"; w = d.textlength(s, font=fn(58)) / 2 + 38; d.rounded_rectangle([cx - w * k, 1650 - 50 * k, cx + w * k, 1650 + 50 * k], 30, fill=(24, 16, 30), outline=(255, 214, 64), width=6); k > .8 and d.text((cx, 1648), s, font=fn(58), anchor="mm", fill=(255, 214, 64))
CO = json.load(open(E + "/cortes.json")) if os.path.exists(E + "/cortes.json") else []
TR = [(int(round(b[0] * FPS)) + 1, i) for i, (a, b) in enumerate(zip(CO, CO[1:])) if a[2] != b[2]]   # primer fotograma de cada decorado nuevo
def transicion(im, i):
    """3 fotogramas antes y 3 después de cambiar de decorado: barrido lateral o acercamiento con desenfoque de movimiento."""
    for c, n in TR:
        k = i - c
        if -3 <= k <= 2:
            f = ((k + 4) / 4 if k < 0 else (3 - k) / 4) ** 1.6; m = n % 3; s = 1 if n % 2 else -1
            if m == 2:   # acercamiento
                z = 1 + (.34 * f if k < 0 else .22 * f); o = None
                for q in range(4): A = cv2.getRotationMatrix2D((W / 2, H * .46), 0, 1 + (z - 1) * (.55 + .15 * q)); r = cv2.warpAffine(im, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); o = r if o is None else cv2.addWeighted(o, q / (q + 1), r, 1 / (q + 1), 0)
                return o
            dx = s * f * (430 if k < 0 else -430); v = m == 1; A = np.float32([[1, 0, 0 if v else dx], [0, 1, dx * 1.2 if v else 0]]); r = cv2.warpAffine(im, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); b = int(170 * f) | 1; return cv2.blur(r, (1, b) if v else (b, 1))
    return im
xx = np.arange(256) / 255.; CUR = np.clip((xx + .045 * np.sin((xx - .5) * 2 * math.pi) * .9) * 255, 0, 255).astype(np.uint8)   # un punto más de contraste
RNG = np.random.default_rng(3); GRA = [cv2.merge([g] * 3) for g in (RNG.normal(0, 1.7, (H, W)).astype(np.int8).astype(np.int16) + 0 for _ in range(5))]   # grano finísimo: evita bandas en los degradados
SOLO = [int(x) for x in os.environ.get('SOLO', '').split(',') if x]   # solo unos fotogramas sueltos (revisión): los guarda como jpg en la carpeta de salida
ff = None if SOLO else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", SAL], stdin=subprocess.PIPE)
n = 0
for i in SOLO or range(1, PL["frames"] + 1):
    r = f"{E}/{i:05d}.jpg"
    if not os.path.exists(r): raise SystemExit("falta " + r)
    im = cv2.imread(r)[:, :, ::-1]
    if im.shape[1] != W: im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
    q = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA); q = cv2.subtract(q, (205, 205, 205, 0)); gl = cv2.add(cv2.GaussianBlur(q, (0, 0), 7), cv2.GaussianBlur(q, (0, 0), 24)); gl = cv2.resize(gl, (W, H), interpolation=cv2.INTER_LINEAR)
    im = cv2.multiply(cv2.addWeighted(im, 1, gl, .7, 0), vin, dtype=cv2.CV_8U); im = cv2.LUT(im, CUR); im = transicion(im, i); im = cv2.add(im.astype(np.int16), GRA[i % 5]); im = np.clip(im, 0, 255).astype(np.uint8); I = Image.fromarray(im); d = ImageDraw.Draw(I); t = (i - 1) / FPS
    gancho(d, t); subt(d, t); precio(d, t); n += 1; I.save(f"{SAL}/{i:05d}.jpg", quality=90) if SOLO else ff.stdin.write(I.tobytes())
ff and (ff.stdin.close(), ff.wait()); print("capa", n, "fotogramas")
