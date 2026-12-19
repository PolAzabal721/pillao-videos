#!/usr/bin/env python3
"""Sonido de las historias de Pillao Cartas en 3D: voz de Marcos en su sitio, música que baja cuando habla y efectos suaves sincronizados.
Uso (en la carpeta del proyecto): python3 ../_cartas3d/mezclar3d.py video.mp4 salida.mp4"""
import json, os, subprocess, sys, glob, hashlib
v, sal = sys.argv[1], sys.argv[2]; AQUI = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(AQUI, "..", "_comun", "sfx2"); MUS = os.path.join(AQUI, "..", "_lote3", "musica")
t0 = json.load(open("t0.json")); voces = sorted(glob.glob("voz/*.mp3"))[:len(t0)]; txt = open("datos.js").read().lower()
sem = int(hashlib.md5(os.path.basename(os.getcwd()).encode()).hexdigest(), 16)
if any(x in txt for x in ["tormenta", "falsa", "pelea", "prohib", "noche"]): grupo = ["misterio-1", "tension-1", "noche-1", "m-misterio"]
elif any(x in txt for x in ["millones", "subasta", "récord", "campeona"]): grupo = ["epica-1", "epica-2", "aventura-1", "m-epica"]
else: grupo = ["lofi-1", "lofi-2", "calma-1", "alegre-1", "alegre-2", "m-fantasia", "m-juguete"]
m = grupo[sem % len(grupo)]; musica = os.path.join(SFX, m + ".mp3") if m.startswith("m-") else os.path.join(MUS, m + ".mp3")
SON = {"sobre": ("sobre", .5), "monedas": ("monedas", .45), "cartas": ("cartas", .45), "aplausos": ("aplausos", .35), "brillo": ("brillo", .4), "subida": ("subida", .3), "pop": ("ding", .22)}
ef = [(0.0, "whoosh", .35)]
for i, f in enumerate(t0):
    if i: ef.append((max(0, f["t0"] - .1), "whoosh" if i % 2 else "whoosh2", .22))
    s = SON.get(f.get("e") or "")
    if s: ef.append((f["t0"] + (.55 if s[0] == "sobre" else .15), s[0], s[1]))
args = ["ffmpeg", "-v", "error", "-y", "-i", v]; fil = []; n = 1; vz = []
for i, a in enumerate(voces):
    args += ["-i", a]; fil.append(f"[{n}]adelay={int(t0[i]['t0'] * 1000)}:all=1,volume=1.0[v{i}]"); vz.append(f"[v{i}]"); n += 1
fil.append("".join(vz) + f"amix=inputs={len(vz)}:normalize=0,asplit=2[voz][voz2]")
args += ["-stream_loop", "-1", "-i", musica]; fil.append(f"[{n}]volume=0.22,afade=t=in:d=1[mus0]"); n += 1
fil.append("[mus0][voz2]sidechaincompress=threshold=0.03:ratio=10:attack=15:release=350[mus]")
se = []
for k, (t, nom, vol) in enumerate(ef):
    p = os.path.join(SFX, nom + ".mp3")
    if not os.path.exists(p): continue
    args += ["-i", p]; fil.append(f"[{n}]adelay={int(t * 1000)}:all=1,volume={vol}[s{k}]"); se.append(f"[s{k}]"); n += 1
fil.append("[voz][mus]" + "".join(se) + f"amix=inputs={2 + len(se)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip()
subprocess.run(args + ["-filter_complex", ";".join(fil), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", dur, "-movflags", "+faststart", sal], check=True)
print("música:", m, "· efectos:", len(se))
