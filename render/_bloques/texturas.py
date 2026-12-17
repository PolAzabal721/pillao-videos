# Texturas comunes del motor de bloques: caras, pegatinas de emoji, bocadillos y carteles. Se generan en tex/ (junto a este archivo).
import os, sys, functools
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(AQUI, "tex"); os.makedirs(T, exist_ok=True)
B = os.path.join(AQUI, "bricolage.woff2")
EMOJI_F = next((p for p in ["/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "/usr/share/fonts/noto/NotoColorEmoji.ttf"] if os.path.exists(p)), None)
K = (25, 18, 10, 255)
def f(s): return ImageFont.truetype(B, s)

def caras():
    def cara(nombre, cejas, ojos, boca):
        ruta = os.path.join(T, f"cara_{nombre}.png")
        if os.path.exists(ruta): return
        im = Image.new("RGBA", (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for x in (176, 336):
            if ojos == "abiertos": d.ellipse([x-22, 190, x+22, 262], fill=K); d.ellipse([x-8, 202, x+6, 218], fill="white")
            elif ojos == "feliz": d.arc([x-30, 200, x+30, 260], 200, 340, fill=K, width=16)
            elif ojos == "x": d.line([x-22, 200, x+22, 250], fill=K, width=14); d.line([x+22, 200, x-22, 250], fill=K, width=14)
            elif ojos == "triste": d.ellipse([x-16, 210, x+16, 254], fill=K); d.ellipse([x-5, 218, x+5, 228], fill="white")
            else: d.ellipse([x-18, 200, x+18, 252], fill=K); d.ellipse([x-6, 208, x+5, 220], fill="white")
        for x, sg in ((176, -1), (336, 1)):
            if cejas == "arriba": d.arc([x-36, 128, x+36, 170], 200, 340, fill=K, width=13)
            elif cejas == "enfado": d.line([x-34, (150 if sg < 0 else 172), x+34, (172 if sg < 0 else 150)], fill=K, width=14)
            elif cejas == "triste": d.line([x-34, (172 if sg < 0 else 150), x+34, (150 if sg < 0 else 172)], fill=K, width=12)
            elif cejas == "ninguna": pass
            else: d.line([x-32, 165, x+32, 160], fill=K, width=13)
        if boca == "sonrisa": d.arc([170, 280, 342, 390], 20, 160, fill=K, width=16)
        elif boca == "o": d.ellipse([218, 300, 294, 396], fill=K); d.ellipse([232, 350, 280, 390], fill=(200, 70, 70, 255))
        elif boca == "risa":
            d.chord([160, 270, 352, 420], 0, 180, fill=K); d.rectangle([190, 345, 322, 368], fill="white"); d.chord([215, 370, 297, 418], 180, 360, fill=(220, 80, 80, 255))
        elif boca == "chulo": d.arc([190, 300, 340, 370], 10, 150, fill=K, width=15)
        elif boca == "triste": d.arc([180, 340, 332, 430], 200, 340, fill=K, width=15)
        elif boca == "recta": d.line([200, 350, 312, 350], fill=K, width=14)
        im.save(ruta)
    cara("normal", "normal", "normal", "sonrisa"); cara("susto", "arriba", "abiertos", "o"); cara("feliz", "arriba", "feliz", "risa")
    cara("chula", "enfado", "normal", "chulo"); cara("triste", "triste", "triste", "triste"); cara("ko", "ninguna", "x", "o"); cara("seria", "normal", "normal", "recta")
    # cara de robot (pantalla)
    ruta = os.path.join(T, "cara_robot.png")
    if not os.path.exists(ruta):
        im = Image.new("RGBA", (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([60, 130, 452, 420], 50, fill=(20, 26, 36, 255))
        for x in (190, 322): d.rounded_rectangle([x-36, 200, x+36, 280], 16, fill=(80, 230, 255, 255))
        d.rounded_rectangle([200, 330, 312, 352], 10, fill=(80, 230, 255, 255)); im.save(ruta)

@functools.lru_cache(None)
def emoji(e):
    """Pegatina con borde blanco (como las del vídeo de referencia)."""
    nombre = "emo_" + "_".join(f"{ord(c):x}" for c in e) + ".png"; ruta = os.path.join(T, nombre)
    if os.path.exists(ruta): return ruta
    im = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if EMOJI_F:
        fe = ImageFont.truetype(EMOJI_F, 109); d.text((100, 100), e, font=fe, embedded_color=True, anchor="mm")
    else:
        d.ellipse([20, 20, 180, 180], fill=(255, 210, 63, 255))
    im = im.resize((400, 400), Image.LANCZOS)
    # borde blanco de pegatina
    a = im.getchannel("A"); from PIL import ImageFilter
    borde = a.filter(ImageFilter.MaxFilter(25)).point(lambda v: 255 if v > 40 else 0)
    fondo = Image.new("RGBA", im.size, (255, 255, 255, 0)); fondo.putalpha(borde)
    blanco = Image.new("RGBA", im.size, (255, 255, 255, 255)); fondo = Image.composite(blanco, fondo, borde)
    out = Image.new("RGBA", (440, 440), (0, 0, 0, 0)); out.alpha_composite(fondo, (20, 20)); out.alpha_composite(im, (20, 20))
    out.save(ruta); return ruta

def texto_img(nombre, lineas, w=1024, h=512, fondo=(255, 210, 63), col=(25, 18, 10), tam=None, borde=None, radio=0):
    ruta = os.path.join(T, nombre)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if fondo: d.rounded_rectangle([0, 0, w-1, h-1], radio, fill=fondo + (255,) if len(fondo) == 3 else fondo)
    if isinstance(lineas, str): lineas = [lineas]
    tam = tam or int(h * .62 / max(1, len(lineas)))
    while True:
        fn = f(tam); anchos = [d.textlength(l, font=fn) for l in lineas]
        if max(anchos) <= w * .9 or tam < 20: break
        tam -= 4
    for i, l in enumerate(lineas):
        y = h / 2 + (i - (len(lineas) - 1) / 2) * tam * 1.08
        if borde: d.text((w/2, y), l, font=fn, fill=col, anchor="mm", stroke_width=max(2, tam // 10), stroke_fill=borde)
        else: d.text((w/2, y), l, font=fn, fill=col, anchor="mm")
    im.save(ruta); return ruta

def bocadillo(nombre, texto, piensa=False):
    ruta = os.path.join(T, nombre); W, H = 900, 520
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if piensa:
        d.ellipse([20, 20, W-20, H-140], fill="white", outline=K, width=12)
        d.ellipse([W/2-70, H-130, W/2-10, H-80], fill="white", outline=K, width=10); d.ellipse([W/2-110, H-70, W/2-80, H-40], fill="white", outline=K, width=8)
    else:
        d.rounded_rectangle([20, 20, W-20, H-140], 90, fill="white", outline=K, width=12)
        d.polygon([(W/2-60, H-150), (W/2+40, H-150), (W/2-90, H-20)], fill="white"); d.line([(W/2-60, H-140), (W/2-90, H-20), (W/2+40, H-140)], fill=K, width=12)
    palabras = texto.split(); lin = []; cur = ""; fn = f(84)
    for p in palabras:
        pr = (cur + " " + p).strip()
        if d.textlength(pr, font=fn) > W - 140 and cur: lin.append(cur); cur = p
        else: cur = pr
    lin.append(cur); tam = 84 if len(lin) <= 3 else 64; fn = f(tam)
    for i, l in enumerate(lin[:4]):
        d.text((W/2, (H-140)/2 + 10 + (i - (min(4, len(lin)) - 1) / 2) * tam * 1.08), l, font=fn, fill=K, anchor="mm")
    im.save(ruta); return ruta

if __name__ == "__main__":
    caras(); print("caras listas", len(os.listdir(T)))
