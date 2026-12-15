#!/usr/bin/env python3
"""Mezcla el sonido de un vídeo del lote 3: voz de Marcos (voz/NN.mp3 en su t0), música de fondo que baja cuando habla, y efectos en los cortes.
Uso (en la carpeta del proyecto): python3 ../_lote3/mezclar.py video.mp4 salida.mp4"""
import json, os, subprocess, sys, glob, hashlib
v, sal = sys.argv[1], sys.argv[2]; AQUI = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(AQUI, "..", "_comun", "sfx2")
t0 = json.load(open("t0.json")); voces = sorted(glob.glob("voz/*.mp3"))[:len(t0)]; dat = open("datos.js").read()
sem = int(hashlib.md5(os.path.basename(os.getcwd()).encode()).hexdigest(), 16)
tipo = "ab" if '"tipo": "ab"' in dat else "historia"
txt = dat.lower()
if tipo == "ab": grupo = ["alegre-1", "alegre-2", "retro-1", "retro-2", "aventura-1", "m-juguete", "m-retro"]
elif any(x in txt for x in ["terror", "zombi", "robar", "noche", "oscur", "muert", "miedo", "submar"]): grupo = ["misterio-1", "misterio-2", "tension-1", "noche-1", "m-misterio"]
elif any(x in txt for x in ["premio", "record", "récord", "millones", "arras", "monstruo", "vikingo"]): grupo = ["epica-1", "epica-2", "aventura-1", "m-epica"]
else: grupo = ["synth-1", "synth-2", "lofi-1", "lofi-2", "calma-1", "noche-1", "m-synth", "m-fantasia", "retro-1"]
m = grupo[sem % len(grupo)]; musica = os.path.join(AQUI, "musica", m + ".mp3") if not m.startswith("m-") else os.path.join(SFX, m + ".mp3")
POR_ESCENA = {"sello": "golpe", "contador": "subida", "chat_movil": "tecla", "pantalla_error": "fallo", "glitch": "fallo", "trofeo": "aplausos", "reloj": "reloj", "reloj_arena": "reloj",
  "cohete": "cohete", "ordenador_viejo": "tecla", "teclado": "tecla", "monedas": "monedas", "cartas": "cartas", "rascacielos": "subida", "secreto": "brillo", "consola_nueva": "encender",
  "consola_retro": "encender", "caja_regalo": "brillo", "titular": "golpe", "grafica_sube": "subida", "grafica_baja": "fallo", "precio": "monedas", "revelado": "brillo", "corona": "brillo",
  "dados": "piezas", "juzgado": "golpe", "huella": "encendido", "ab": "golpe", "comparativa": "whoosh", "comparativa_b": "whoosh2", "maquina_tiempo": "subida", "puerta_magica": "brillo"}
ef = [(0.0, "golpe", .9)]
for i, f in enumerate(t0):
    if i: ef.append((max(0, f["t0"] - .12), "whoosh" if i % 2 else "whoosh2", .45))
    s = POR_ESCENA.get(f["e"]);
    if s: ef.append((f["t0"] + (.35 if f["e"] in ("sello",) else .1), s, .55))
args = ["ffmpeg", "-v", "error", "-y", "-i", v]; fil = []; n = 1
vz = []
for i, a in enumerate(voces):
    args += ["-i", a]; fil.append(f"[{n}]adelay={int(t0[i]['t0'] * 1000)}:all=1,volume=1.0[v{i}]"); vz.append(f"[v{i}]"); n += 1
fil.append("".join(vz) + f"amix=inputs={len(vz)}:normalize=0,asplit=2[voz][voz2]")
args += ["-stream_loop", "-1", "-i", musica]; fil.append(f"[{n}]volume=0.30,afade=t=in:d=1[mus0]"); im = n; n += 1
fil.append("[mus0][voz2]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=300[mus]")
se = []
for k, (t, nom, vol) in enumerate(ef):
    p = os.path.join(SFX, nom + ".mp3")
    if not os.path.exists(p): continue
    args += ["-i", p]; fil.append(f"[{n}]adelay={int(t * 1000)}:all=1,volume={vol * .55}[s{k}]"); se.append(f"[s{k}]"); n += 1
fil.append("[voz][mus]" + "".join(se) + f"amix=inputs={2 + len(se)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip()
subprocess.run(args + ["-filter_complex", ";".join(fil), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", dur, "-movflags", "+faststart", sal], check=True)
print("música:", m, "· efectos:", len(se))
