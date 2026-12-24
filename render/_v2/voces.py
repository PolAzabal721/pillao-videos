#!/usr/bin/env python3
"""Voces y sonidos (ElevenLabs) de un vídeo v2. Uso: python3 voces.py <carpeta>. Lo que ya existe no se vuelve a pedir (no gasta)."""
import json, os, sys, re, base64, time, subprocess, urllib.request, urllib.error
P = sys.argv[1]; K = os.environ["ELEVENLABS_API_KEY"]; B = "https://api.elevenlabs.io"
ID = {"N": "Nh2zY9kknu6z4pZy6FhD", "H": "HMCmDsbKeaSZp5LMOYKR", "J": "5egO01tkUjEzu7xSSE8M"}
AJ = {"N": (.42, .3), "H": (.35, .45), "J": (.38, .4)}
def pide(ruta, cuerpo):
    for n in range(8):
        r = urllib.request.Request(B + ruta, json.dumps(cuerpo).encode(), {"xi-api-key": K, "content-type": "application/json"})
        try: return urllib.request.urlopen(r, timeout=120).read()
        except urllib.error.HTTPError as e:
            t = e.read().decode()[:200]; print("aviso", e.code, t)
            if e.code == 429 or e.code >= 500: time.sleep(6); continue
            return None
os.makedirs(P + "/voz", exist_ok=True); os.makedirs(P + "/son", exist_ok=True)
G = json.load(open(P + "/guion.json")); ID.update(G.get("voces", {}))   # "voces" del guion: otras voces para este vídeo
out = json.load(open(P + "/voz.json")) if os.path.exists(P + "/voz.json") else {}
for i, f in enumerate(G["frases"]):
    clave = f["v"] + "|" + f["tono"] + "|" + f["f"]; mp3 = f"{P}/voz/{i:02d}.mp3"
    if os.path.exists(mp3) and out.get(str(i), {}).get("clave") == clave: continue
    limpio = f["f"].replace("*", ""); d = None
    for m in ("eleven_v4", "eleven_v3", "eleven_multilingual_v2"):
        txt = (f["tono"] + " " + limpio).strip() if m != "eleven_multilingual_v2" else limpio
        est, sty = AJ.get(f["v"], (.4, .4)); est = min((0, .5, 1), key=lambda x: abs(x - est)) if m == "eleven_v3" else est
        r = pide(f"/v1/text-to-speech/{ID[f['v']]}/with-timestamps?output_format=mp3_44100_128", {"text": txt, "model_id": m, "language_code": "es", "voice_settings": {"stability": est, "similarity_boost": .8, "style": sty, "use_speaker_boost": True}})
        if r: d = json.loads(r); break
    if not d: raise SystemExit("sin voz en " + str(i))
    open(mp3, "wb").write(base64.b64decode(d["audio_base64"])); a = d.get("alignment") or d["normalized_alignment"]
    ws, cur, t0, corch = [], "", None, False
    for c, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if c == "[": corch = True
        if not corch:
            if c.isspace():
                if cur: ws.append([cur, round(t0, 3), round(t1, 3)]); cur = ""
            else:
                if not cur: t0 = s
                cur += c; t1 = e
        if c == "]": corch = False
    if cur: ws.append([cur, round(t0, 3), round(t1, 3)])
    try: from mutagen.mp3 import MP3; dur = MP3(mp3).info.length   # sin ffmpeg: instalarlo atascaba el flujo (24-dic)
    except ImportError: dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]))
    out[str(i)] = {"clave": clave, "d": round(dur, 3), "w": ws, "modelo": m}; print("@@", i, m, round(dur, 2), limpio)
    json.dump(out, open(P + "/voz.json", "w"), ensure_ascii=False)
SON = json.load(open(P + "/sonidos.json")) if os.path.exists(P + "/sonidos.json") else {}
for n, (txt, seg) in SON.items():
    f = f"{P}/son/{n}.mp3"
    if os.path.exists(f): continue
    r = pide("/v1/sound-generation?output_format=mp3_44100_128", {"text": txt, "duration_seconds": seg, "prompt_influence": .5})
    if r: open(f, "wb").write(r); print("@@ sonido", n)
s = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/v1/user/subscription", headers={"xi-api-key": K})).read()); print("@@ usados", s["character_count"], "de", s["character_limit"])
