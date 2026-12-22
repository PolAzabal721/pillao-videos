#!/usr/bin/env python3
"""Acabado: brillo, viñeta, subtítulos (sin pisarse), gancho y precio. Uso: python3 capa.py <carpeta> <fotogramas> <salida.mp4>"""
import json, os, sys, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
P, E, SAL = sys.argv[1:4]; PL = json.load(open(P + "/plan.json")); W, H, FPS = 1080, 1920, 30
FB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_bloques", "bricolage.woff2"); K = (18, 12, 26)
def fn(s, c={}): return c.setdefault(s, ImageFont.truetype(FB, s))
def back(x, k=1.9): x = max(0., min(1., x)); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
COL = {"N": (255, 214, 64), "P": (255, 214, 64), "H": (110, 255, 176), "J": (120, 208, 255)}
GR = []   # grupos de subtítulos: cada uno termina cuando empieza el siguiente
for f in PL["frases"]:
    cur = []
    for k, w in enumerate(f["w"]):
        cur.append((w[0], f["t0"] + w[1], f["t0"] + w[2], w[3])); s = " ".join(x[0] for x in cur)
        if len(s) > 13 or len(cur) == 3 or w[0][-1] in ".,:;?!…" or k == len(f["w"]) - 1: GR.append([f["v"], cur]); cur = []
for i, g in enumerate(GR): g += [g[1][0][1] - .03, min(GR[i + 1][1][0][1] - .03 if i + 1 < len(GR) else 1e9, g[1][-1][2] + .35)]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vin = 1 - .30 * np.clip((((xx / W - .5) / .78) ** 2 + ((yy / H - .5) / .78) ** 2), 0, 1) ** 1.5; vin = cv2.merge([vin] * 3)
def subt(d, t):
    g = next((g for g in GR if g[2] <= t < g[3]), None)
    if not g: return
    v, ws, a, _ = g; k = .8 + .2 * back((t - a) / .14); tam = 96
    while sum(d.textlength(x[0], font=fn(tam)) for x in ws) + 26 * (len(ws) - 1) > 930: tam -= 4
    F = fn(int(tam * k)); an = [d.textlength(x[0], font=F) for x in ws]; x = W / 2 - (sum(an) + 26 * (len(ws) - 1)) / 2; y = 1390 if t < TP - .1 or PL["juego"].get("cierre") else 1446
    for (s, b, c, cl), w in zip(ws, an):
        on = b - .03 <= t; act = on and t < c + .06; dy = -8 * math.sin(max(0, min(1, (t - b) / .18)) * math.pi) if on else 0
        if cl and on: d.rounded_rectangle([x - 16, y - tam * .64 + dy, x + w + 16, y + tam * .6 + dy], 24, fill=(232, 40, 58), outline=K, width=6)
        d.text((x + w / 2, y + dy), s, font=F, anchor="mm", fill=(255, 255, 255) if (cl or not act) else COL[v], stroke_width=0 if cl and on else 12, stroke_fill=K); x += w + 26
def gancho(d, t):
    if t > 2.7 or not PL["gancho"]: return   # "gancho": "" en el guion = sin letrero al principio
    k = back((t + .1) / .3) if t < 2.4 else 1 - (t - 2.4) / .3
    if k <= .05: return
    for i, (s, c) in enumerate(zip([q.strip() for q in PL["gancho"].replace("…", "…|").split("|")], ((255, 255, 255), (255, 214, 64)))):
        tam = 116
        while d.textlength(s, font=fn(tam)) > 940: tam -= 4
        d.text((W / 2, 250 + i * 128), s, font=fn(max(8, int(tam * k))), anchor="mm", fill=c, stroke_width=int(16 * k), stroke_fill=K)
cx0 = W / 2; J = PL["juego"]; TP = PL["frases"][-1]["t0"] + .15
def precio(d, t):
    u = t - TP
    if u < 0: return
    if J.get("cierre"):   # final de marca, sin precio: solo la web
        k = back((u - .5) / .4)
        if u > .5: s = J["cierre"]; w = d.textlength(s, font=fn(92)) / 2 + 48; d.rounded_rectangle([cx0 - w * k, 1600 - 78 * k, cx0 + w * k, 1600 + 78 * k], 44, fill=(255, 214, 64), outline=K, width=9); k > .8 and d.text((cx0, 1596), s, font=fn(92), anchor="mm", fill=(24, 16, 30))
        return
    k = back(u / .4); cx, cy = W / 2, 1236; a, b = 300 * k, 118 * k
    if k > .1:
        d.rounded_rectangle([cx - a, cy - b + 12, cx + a, cy + b + 12], 50, fill=K); d.rounded_rectangle([cx - a, cy - b, cx + a, cy + b], 50, fill=(255, 214, 64), outline=K, width=9); d.text((cx, cy - 4), J["precio"], font=fn(int(168 * max(.1, k))), anchor="mm", fill=(24, 16, 30))
    k = back((u - .35) / .35)
    if u > .35: s = f"en {J['tienda']} · visto el {J['fecha']}"; w = d.textlength(s, font=fn(44)) / 2 + 30; d.rounded_rectangle([cx - w * k, 1548 - 42 * k, cx + w * k, 1548 + 42 * k], 26, fill=(255, 255, 255), outline=K, width=6); k > .8 and d.text((cx, 1546), s, font=fn(44), anchor="mm", fill=(24, 16, 30))
    k = back((u - .7) / .35)
    if u > .7: s = "pillaojuegos.com"; w = d.textlength(s, font=fn(58)) / 2 + 38; d.rounded_rectangle([cx - w * k, 1650 - 50 * k, cx + w * k, 1650 + 50 * k], 30, fill=(24, 16, 30), outline=(255, 214, 64), width=6); k > .8 and d.text((cx, 1648), s, font=fn(58), anchor="mm", fill=(255, 214, 64))
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", SAL], stdin=subprocess.PIPE)
n = 0
for i in range(1, PL["frames"] + 1):
    r = f"{E}/{i:05d}.jpg"
    if not os.path.exists(r): raise SystemExit("falta " + r)
    im = cv2.imread(r)[:, :, ::-1]
    if im.shape[1] != W: im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
    q = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA); q = cv2.subtract(q, (205, 205, 205, 0)); gl = cv2.add(cv2.GaussianBlur(q, (0, 0), 7), cv2.GaussianBlur(q, (0, 0), 24)); gl = cv2.resize(gl, (W, H), interpolation=cv2.INTER_LINEAR)
    im = cv2.multiply(cv2.addWeighted(im, 1, gl, .7, 0), vin, dtype=cv2.CV_8U); I = Image.fromarray(im); d = ImageDraw.Draw(I); t = (i - 1) / FPS
    gancho(d, t); subt(d, t); precio(d, t); ff.stdin.write(I.tobytes()); n += 1
ff.stdin.close(); ff.wait(); print("capa", n, "fotogramas")
