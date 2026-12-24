#!/usr/bin/env python3
"""Tiempos (plan.json), volumen de la voz por fotograma (para la boca) y texturas. Uso: python3 preparar.py <carpeta>"""
import json, os, sys, subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = sys.argv[1]; AQ = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(P, "tex"); os.makedirs(T, exist_ok=True)
FB = os.path.join(AQ, "..", "_bloques", "bricolage.woff2"); FPS = 30
G = json.load(open(P + "/guion.json")); V = json.load(open(P + "/voz.json"))
PAUSA = {int(k): v for k, v in G.get("pausas", {}).items()}
SEM, FIL = G.get("semitonos", {}), G.get("filtro", {})
def TONO(v, k):   # "semitonos": {"G": 3} sube el tono de esa voz (niño, gato…); "filtro": {"R": "highpass=f=400,…"} la pasa por radio
    r = 2 ** (SEM.get(v, 0) / 12); return (f"asetrate={44100 * r:.0f},aresample=48000,atempo={k / r:.5f}" if r != 1 else f"atempo={k}") + ("," + FIL[v] if v in FIL else "")
def sin_aire(i, v, mx):   # "aire": .22 en el guion = ningún silencio dentro de una frase dura más de eso (se corta el sobrante y se recolocan las palabras)
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f"{P}/voz/{i:02d}.mp3", "-ac", "1", "-ar", "44100", "-f", "f32le", "-"]), np.float32); h = 441; n = len(x) // h; r = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)); ca = r < max(.0035, .035 * np.percentile(r, 95)); w0 = v["w"][0][1]; fin = v["w"][-1][2]; cor = []; k = 0
    while k < n:
        if not ca[k]: k += 1; continue
        j = k
        while j < n and ca[j]: j += 1
        a, b = k * .01, j * .01
        if a > w0 + .05 and b < fin and b - a > mx: cor.append((a + mx / 2, b - mx / 2))
        k = j
    if not cor: return f"{P}/voz/{i:02d}.mp3", v
    y, u, m = [], 0, 220
    for a, b in cor + [(len(x) / 44100, None)]:
        q = x[int(u * 44100):int(a * 44100)].copy(); q[-m:] *= np.linspace(1, 0, m); q[:m] *= np.linspace(0, 1, m); y.append(q); u = b
    os.makedirs(P + "/tex/voz", exist_ok=True); f_ = f"{P}/tex/voz/{i:02d}_c.wav"; import wave; o = wave.open(f_, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(44100); o.writeframes((np.concatenate(y).clip(-1, 1) * 32767).astype(np.int16).tobytes()); o.close()
    mv = lambda t: t - sum(min(max(0, t - a), b - a) for a, b in cor); return f_, dict(v, w=[[a, mv(b), mv(c)] for a, b, c in v["w"]])
t = G.get("inicio", .15); fr = []
for i, f in enumerate(G["frases"]):
    v = V[str(i)]; mp3 = f"{P}/voz/{i:02d}.mp3"
    if G.get("aire"): mp3, v = sin_aire(i, v, G["aire"])
    w0 = v["w"][0][1]; fin = v["w"][-1][2]; ini = max(0, w0 - .04)   # se recorta el silencio de los extremos
    k = G.get("ritmo", {}).get(f["v"], 1.0); d0 = fin - ini + .1; d = d0 / k; os.makedirs(P + "/tex/voz", exist_ok=True)   # ritmo: un poco más vivo sin cambiar el tono
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-t", f"{d0:.3f}", "-i", mp3, "-af", f"{TONO(f['v'], k)},afade=t=in:d=0.015,afade=t=out:st={d - .05:.3f}:d=0.05", "-ar", "48000", f"{P}/tex/voz/{i:02d}.wav"])
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f"{P}/tex/voz/{i:02d}.wav", "-ac", "1", "-ar", "24000", "-f", "f32le", "-"])
    x = np.frombuffer(raw, np.float32); n = int(d * FPS) + 1
    e = np.array([np.sqrt(np.mean(x[int(k / FPS * 24000):int((k + 1.3) / FPS * 24000)] ** 2) + 1e-9) if int(k / FPS * 24000) < len(x) else 0 for k in range(n)])
    e = np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1)
    claves, den = [], False   # palabra clave = la que va entre asteriscos, por posición (no por ser la misma palabra)
    for q in f["f"].split(): ab = q.startswith("*") or q.lstrip("¿¡\"'").startswith("*"); den = den or ab; claves.append(den); den = den and q.count("*") == (1 if ab else 0)
    fr.append({"i": i, "v": f["v"], "f": f["f"], "t0": round(t, 3), "ini": round(ini, 3), "d": round(d, 3), "env": [round(float(q), 2) for q in e],
               "w": [[a, round((b - ini) / k, 3), round((c - ini) / k, 3), claves[n_] if n_ < len(claves) else False] for n_, (a, b, c) in enumerate(v["w"])]})
    t += d + PAUSA.get(i, .16)
dur = round(t + G.get("cola", 1.6), 2)
if G.get("muestra"): dur = min(dur, G["muestra"])   # "muestra": 19 en el guion = solo los primeros 19 s (para enseñar un trozo)
json.dump({"id": G["id"], "gancho": G["gancho"], "juego": G["juego"], "opciones": G.get("opciones"), "dur": dur, "frames": int(dur * FPS), "frases": fr}, open(P + "/plan.json", "w"), ensure_ascii=False)
print("duración", dur, "s;", " ".join(f"{q['i']}:{q['t0']}" for q in fr))

def fn(s): return ImageFont.truetype(FB, s)
S = 512; NEG = (58, 20, 22, 255)
def boca(nombre, dib):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); dib(ImageDraw.Draw(im)); im.resize((256, 256), Image.LANCZOS).save(f"{T}/boca_{nombre}.png")
def abierta(w, h, dientes=True, leng=True):
    def d(D):
        im = Image.new("L", (S, S), 0); ImageDraw.Draw(im).ellipse([256 - w, 256 - h, 256 + w, 256 + h], fill=255)
        c = Image.new("RGBA", (S, S), NEG); q = ImageDraw.Draw(c)
        if leng: q.ellipse([256 - w * .7, 256 + h * .25, 256 + w * .7, 256 + h * 1.6], fill=(226, 92, 96, 255))
        if dientes: q.rounded_rectangle([256 - w * .72, 256 - h * 1.1, 256 + w * .72, 256 - h * .5], 14, fill=(255, 255, 255, 255))
        D._image.paste(c, (0, 0), im)
    return d
boca("cerrada", lambda D: D.arc([166, 170, 346, 300], 25, 155, fill=NEG, width=20))
boca("recta", lambda D: D.line([186, 262, 326, 262], fill=NEG, width=20, joint="curve"))
boca("triste", lambda D: D.arc([176, 250, 336, 370], 205, 335, fill=NEG, width=20))
boca("a1", abierta(70, 28, False)); boca("a2", abierta(88, 56)); boca("a3", abierta(100, 92)); boca("o", abierta(52, 62, False))
def risa(D):
    im = Image.new("L", (S, S), 0); ImageDraw.Draw(im).chord([126, 60, 386, 390], 5, 175, fill=255)
    c = Image.new("RGBA", (S, S), NEG); q = ImageDraw.Draw(c); q.rounded_rectangle([150, 200, 362, 268], 20, fill=(255, 255, 255, 255)); q.ellipse([176, 320, 336, 460], fill=(226, 92, 96, 255)); D._image.paste(c, (0, 0), im)
boca("risa", risa)
def dientes(D):
    D.rounded_rectangle([150, 206, 362, 312], 50, fill=(255, 255, 255, 255), outline=NEG, width=18); D.line([156, 260, 356, 260], fill=NEG, width=9)
    for x in (204, 256, 308): D.line([x, 214, x, 304], fill=NEG, width=8)
boca("apretada", dientes)
q = np.hypot(*np.mgrid[-1:1:256j, -1:1:256j]); a = (np.clip(1 - q, 0, 1) ** 1.3 * 120).astype(np.uint8); Image.merge("RGBA", [Image.new("L", (256, 256), c) for c in (255, 92, 96)] + [Image.fromarray((a * .8).astype(np.uint8))]).save(T + "/rubor.png")
Image.merge("RGBA", [Image.new("L", (256, 256), 255)] * 3 + [Image.fromarray((np.clip(1 - q, 0, 1) ** 1.6 * 150).astype(np.uint8))]).save(T + "/nube.png")

def lienzo(w, h, c): im = Image.new("RGB", (w, h), c); return im, ImageDraw.Draw(im)
def centro(d, x, y, s, tam, col, **k): d.text((x, y), s, font=fn(tam), fill=col, anchor="mm", **k)
random.seed(4)
# pantallas
im, d = lienzo(960, 720, (6, 16, 14))
for k in range(26):
    y = 24 + k * 26; x = 26 + 22 * random.choice([0, 1, 1, 2, 3]); 
    while x < 860:
        w = random.randint(24, 130); d.rounded_rectangle([x, y, x + w, y + 11], 5, fill=random.choice([(60, 230, 150), (35, 150, 105), (130, 255, 200), (255, 210, 63)])); x += w + 14
        if random.random() < .35: break
im.save(T + "/p_codigo.png")
im, d = lienzo(960, 720, (7, 20, 17)); centro(d, 480, 300, "ACCESO", 150, (90, 255, 170)); centro(d, 480, 460, "PERMITIDO", 118, (90, 255, 170)); d.rounded_rectangle([60, 90, 900, 630], 40, outline=(90, 255, 170), width=12); im.save(T + "/p_acceso.png")
for k in range(11):
    im, d = lienzo(960, 720, (10, 18, 34)); centro(d, 480, 200, "COPIANDO", 120, (255, 255, 255)); d.rounded_rectangle([90, 330, 870, 450], 40, outline=(255, 255, 255), width=10)
    if k: d.rounded_rectangle([110, 350, 110 + 74 * k, 430], 28, fill=(255, 210, 63))
    centro(d, 480, 560, f"{k * 10} %", 130, (255, 210, 63)); im.save(f"{T}/p_copia{k}.png")
im, d = lienzo(960, 720, (236, 241, 250)); d.rectangle([0, 0, 960, 110], fill=(66, 98, 230)); centro(d, 480, 56, "CORREO NUEVO", 64, (255, 255, 255))
for k, s in enumerate(["Hola… soy el del robo.", "Perdón.", "¿Tenéis trabajo?"]): d.text((70, 200 + k * 140), s, font=fn(76), fill=(24, 28, 44))
im.save(T + "/p_correo.png")
im, d = lienzo(960, 720, (190, 24, 34)); centro(d, 480, 250, "¡FILTRADO!", 150, (255, 255, 255)); centro(d, 480, 460, "EN TODO INTERNET", 84, (255, 225, 130)); im.save(T + "/p_filtrado.png")
im, d = lienzo(960, 720, (18, 30, 62))
for k in range(5): d.rounded_rectangle([60, 120 + k * 112, 60 + random.randint(420, 820), 170 + k * 112], 20, fill=random.choice([(90, 140, 255), (60, 90, 190), (255, 210, 63)]))
im.save(T + "/p_datos.png")
# cuadros y carteles (todo inventado)
def cartel(nombre, w, h, c, lin, col, tam, extra=None):
    im, d = lienzo(w, h, c)
    if extra: extra(d)
    for k, s in enumerate(lin): centro(d, w / 2, h / 2 + (k - (len(lin) - 1) / 2) * tam * 1.05, s, tam, col)
    im.save(f"{T}/{nombre}.png")
cartel("c_nave", 600, 840, (28, 22, 66), ["NOVA", "RUSH"], (255, 210, 63), 150, lambda d: (d.ellipse([90, 470, 510, 890], fill=(255, 90, 120)), d.polygon([(300, 60), (380, 270), (220, 270)], fill=(120, 230, 255))))
cartel("c_robot", 600, 840, (240, 88, 60), ["BIP", "BOP"], (255, 246, 220), 170, lambda d: (d.rounded_rectangle([150, 520, 450, 780], 50, fill=(40, 40, 60)), d.ellipse([210, 600, 280, 670], fill=(120, 255, 230)), d.ellipse([320, 600, 390, 670], fill=(120, 255, 230))))
cartel("c_libre", 700, 300, (255, 210, 63), ["CONDICIONAL"], (30, 22, 14), 96)
cartel("c_fbi", 700, 320, (18, 34, 84), ["F B I"], (255, 210, 63), 210)
cartel("c_policia", 600, 200, (245, 245, 245), ["POLIZEI"], (20, 40, 110), 130)
cartel("c_robo", 900, 520, (250, 247, 238), ["¡ROBO!"], (210, 30, 40), 220, lambda d: [d.rounded_rectangle([60, 420 + k * 34, 840, 434 + k * 34], 6, fill=(190, 186, 176)) for k in range(2)])
cartel("c_se_busca", 560, 760, (243, 222, 176), ["¿QUIÉN", "HA SIDO?"], (70, 40, 20), 108, lambda d: (d.ellipse([190, 60, 370, 260], fill=(120, 100, 80)), d.pieslice([110, 210, 450, 560], 180, 360, fill=(120, 100, 80))) if False else None)
cartel("c_2003", 700, 700, (255, 255, 255), ["2003"], (30, 34, 50), 250, lambda d: (d.rectangle([0, 0, 700, 150], fill=(224, 48, 56))))
cartel("c_tienda", 1200, 260, (32, 37, 74), ["JUEGOS"], (255, 210, 63), 210)
cartel("c_no", 700, 380, (196, 30, 40), ["NO"], (255, 255, 255), 280)
# cielo nocturno, ciudad de día y de noche
def ciudad(nombre, a, b, ed, luz, lun):
    im = Image.new("RGB", (900, 1200)); px = np.linspace(0, 1, 1200)[:, None, None]; im = Image.fromarray((np.array(a) * (1 - px) + np.array(b) * px).repeat(900, 1).astype(np.uint8)); d = ImageDraw.Draw(im)
    if lun:
        for _ in range(90): x, y = random.random() * 900, random.random() * 600; r = random.random() * 3 + 1; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 240))
        d.ellipse([600, 120, 780, 300], fill=(255, 246, 214))
    for capa in range(3):
        x = -30
        while x < 900:
            w = random.randint(70, 150); h = random.randint(180, 520) - capa * 90; y = 1200 - h; c = tuple(int(q * (.7 + .22 * capa)) for q in ed); d.rectangle([x, y, x + w, 1200], fill=c)
            for wx in range(int(x) + 14, int(x + w) - 16, 26):
                for wy in range(y + 18, 1190, 34):
                    if random.random() < luz: d.rectangle([wx, wy, wx + 12, wy + 18], fill=(255, 220, 130) if lun else (225, 240, 255))
            x += w + 6
    im.save(f"{T}/{nombre}.png")
ciudad("noche", (12, 16, 48), (58, 50, 120), (24, 24, 58), .4, True); ciudad("dia", (96, 176, 246), (220, 240, 255), (120, 150, 190), .6, False)
# alfombra, madera, pared
def ruido(n, w, h, a, b, fx, fy, k=3):
    z = np.zeros((h, w))
    for o in range(k):
        q = np.random.RandomState(o + len(n)).rand(max(2, int(h / fy * 2 ** o)), max(2, int(w / fx * 2 ** o))); z += np.asarray(Image.fromarray((q * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255 / 2 ** o
    z = (z - z.min()) / np.ptp(z); return Image.fromarray((np.array(a) * (1 - z[..., None]) + np.array(b) * z[..., None]).astype(np.uint8))
def madera(n, a, b, tablas=6):
    im = ruido(n, 1024, 1024, a, b, 700, 14); d = ImageDraw.Draw(im); q = 1024 // tablas
    for k in range(tablas):
        d.line([0, k * q, 1024, k * q], fill=tuple(int(c * .45) for c in a), width=5); x = random.randint(100, 900); d.line([x, k * q, x, k * q + q], fill=tuple(int(c * .45) for c in a), width=5)
    im.save(f"{T}/{n}.png")
madera("suelo_osc", (74, 44, 32), (116, 72, 48)); madera("suelo_claro", (168, 116, 72), (206, 154, 104)); madera("mesa", (122, 72, 40), (160, 100, 58), 3)
im, d = lienzo(1024, 1024, (46, 52, 98))
for y in range(-1, 9):
    for x in range(-1, 9):
        cx, cy = x * 128 + (64 if y % 2 else 0) + 64, y * 128 + 64; d.regular_polygon((cx, cy, 15), 4, 0 if (x + y) % 3 else 45, fill=(72, 80, 140))
im.save(T + "/papel.png")
import urllib.request
por = P + "/portada0.jpg"
if G["juego"].get("img") and not (os.path.exists(por) and os.path.getsize(por) > 1000):   # tres intentos; nunca deja un archivo vacío
    for _i in range(3):
        try:
            _d = urllib.request.urlopen(urllib.request.Request(G["juego"]["img"], headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read(); open(por, "wb").write(_d); break
        except Exception as e: print("portada:", e); os.path.exists(por) and os.path.getsize(por) == 0 and os.remove(por); __import__("time").sleep(3 * (_i < 2))
print("texturas", len(os.listdir(T)))
if os.path.exists(P + "/texturas.py"): exec(open(P + "/texturas.py", encoding="utf8").read())   # texturas propias del vídeo
