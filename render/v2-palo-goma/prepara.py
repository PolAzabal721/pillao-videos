# plan.json de la prueba: reutiliza una frase ya grabada («¡Bah! ¡Ni falta que hace!») y las texturas comunes.
import json, os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); B = A + "/../v2-ab-boton"; Q = json.load(open(B + "/plan.json", encoding="utf8")); f = dict(next(x for x in Q["frases"] if x["f"].startswith("¡Bah!"))); T0 = float(sys.argv[1]); dur = float(sys.argv[2])
os.makedirs(A + "/tex/voz", exist_ok=True); [shutil.copy(B + "/tex/" + n, A + "/tex/" + n) for n in os.listdir(B + "/tex") if n.endswith(".png")]; shutil.copy(B + f"/tex/voz/{f['i']:02d}.wav", A + "/tex/voz/00.wav"); f.update(i=0, t0=T0, v="H")
src = open(A + "/../_v2/preparar.py", encoding="utf8").read(); ns = {"T": A + "/tex", "P": A}
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ini = src.index("def fn(s)"); cab = src[src.index("FB ="):src.index("\n", src.index("FB ="))] if "FB =" in src else ""; print(cab)
env = dict(Image=Image, ImageDraw=ImageDraw, ImageFont=ImageFont, ImageFilter=ImageFilter, math=math, random=random, np=np, os=os, T=A + "/tex", P=A, AQ=os.path.dirname(A) + "/_v2"); exec(cab, env)
for n in ("def fn(s)", "def lienzo(", "def centro("): i = src.index(n); exec(src[i:src.index("\n", i)], env)
i = src.index("def cartel("); exec(src[i:src.index('.png")', i) + 6], env); exec(open(A + "/texturas.py", encoding="utf8").read(), env)
json.dump(dict(Q, dur=dur, frames=int(dur * 30), frases=[f], gancho="STICKMAN DE GOMA… SE HUNDE Y SE ESTIRA", opciones=None, juego={"nada": 1}), open(A + "/plan.json", "w", encoding="utf8"), ensure_ascii=False)
print("plan", dur, f["f"], f["d"])
