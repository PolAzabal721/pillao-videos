#!/usr/bin/env python3
"""Sonido: voces, ambiente por escena, efectos en su momento y música que baja al hablar. Dura exactamente lo que el vídeo. Uso: mezcla.py <carpeta> video.mp4 salida.mp4"""
import json, os, sys, subprocess, glob
P, V, S = sys.argv[1:4]; PL = json.load(open(P + "/plan.json")); A = os.path.dirname(os.path.abspath(__file__)); TT = [f["t0"] for f in PL["frases"]]; D = PL["dur"]
pal = lambda i, n: TT[i] + PL["frases"][i]["w"][n][1]; ns = dict(TT=TT, pal=pal, D=D, PL=PL, A=A, P=P); exec(open(P + "/sonido.py").read(), ns)
def ruta(n): return next(q for q in (f"{P}/son/{n}.mp3", f"{A}/son/{n}.mp3", f"{A}/../_comun/sfx2/{n}.mp3", f"{A}/../_lote3/musica/{n}.mp3", *sorted(glob.glob(f"{A}/../v2-*/son/{n}.mp3"))) if os.path.exists(q))
arg, fil, voz, fx, mus = [], [], [], [], []; n = 0
def mete(f, cad, l, *ex):
    global n
    arg.extend([*ex, "-i", f]); fil.append(f"[{n}]aformat=sample_rates=48000:channel_layouts=stereo,{cad},asetpts=N/SR/TB[a{n}]"); l.append(f"[a{n}]"); n += 1
for f in PL["frases"]: mete(f"{P}/tex/voz/{f['i']:02d}.wav", f"loudnorm=I=-16:TP=-2,aresample=48000,adelay={int(f['t0'] * 1000)}:all=1", voz)
for t, nom, v in ns["EFECTOS"]: mete(ruta(nom), f"volume={v},adelay={int(max(0, t) * 1000)}:all=1", fx)
for a, b, nom, v in ns["AMBIENTES"]: mete(ruta(nom), f"atrim=0:{b - a:.3f},volume={v},afade=t=in:d=0.2,afade=t=out:st={max(0, b - a - .25):.3f}:d=0.25,adelay={int(a * 1000)}:all=1", fx, "-stream_loop", "-1")
for a, b, nom, v in ns["MUSICA"]: mete(ruta(nom), f"atrim=0:{b - a:.3f},volume={v},afade=t=in:d=0.4,afade=t=out:st={max(0, b - a - .7):.3f}:d=0.7,adelay={int(a * 1000)}:all=1", mus, "-stream_loop", "-1")
sil = f"apad=whole_dur={D},atrim=0:{D}"
fil += [f"{''.join(voz)}amix=inputs={len(voz)}:normalize=0,{sil},acompressor=threshold=-20dB:ratio=2.5:attack=6:release=120,asplit=3[v][k1][k2]", f"{''.join(mus)}amix=inputs={len(mus)}:normalize=0,{sil}[m0]", f"{''.join(fx)}amix=inputs={len(fx)}:normalize=0,{sil}[f0]",
 "[m0][k1]sidechaincompress=threshold=0.03:ratio=7:attack=25:release=350[m]", "[f0][k2]sidechaincompress=threshold=0.06:ratio=2.5:attack=10:release=180[f]", f"[v][m][f]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,{sil}[o]"]
subprocess.check_call(["ffmpeg", "-v", "error", "-y", *arg, "-i", V, "-filter_complex", ";".join(fil), "-map", f"{n}:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "224k", "-movflags", "+faststart", S]); print("mezcla:", len(voz), "voces,", len(fx), "efectos,", len(mus), "músicas")
# Segunda pasada: si el conjunto ha quedado por debajo de -14,6 LUFS (efectos con mucho pico), se sube con limitador hasta -14,2.
import re
def _lufs(f): r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr; return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
_i = _lufs(S)
if _i < -14.6:
    _t = S + ".sube.mp4"; subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", S, "-c:v", "copy", "-af", f"volume={-14.0 - _i:.2f}dB,alimiter=limit=0.82:attack=4:release=60:level=false,aresample=48000", "-c:a", "aac", "-b:a", "224k", "-movflags", "+faststart", _t]); os.replace(_t, S); print("volumen:", _i, "->", _lufs(S))
