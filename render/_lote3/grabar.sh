#!/bin/bash
# Graba un vídeo del lote 3 (desde render/<proyecto>): portadas, fotogramas, sonido. Deja $SALIDA/<proyecto>.mp4
set -eu
P="$1"; SALIDA="${SALIDA:-salida}"; mkdir -p "$SALIDA"
cp ../_lote3/motor.js ../_lote3/escenas.js ../_lote3/comp.js ../_lote3/montaje.js . ; cp -r ../_comun/fuentes .
i=0; while read -r u; do [ -n "$u" ] && curl -fsSL --max-time 30 -A "Mozilla/5.0" "$u" -o "portada$i.jpg" || true; i=$((i+1)); done < portadas.txt
PUERTO="${PUERTO:-8744}"; python3 -m http.server "$PUERTO" --directory .. >/dev/null 2>&1 & SRV=$!; sleep 1
PROYECTO="$P" PUERTO="$PUERTO" NODE_PATH="${NODE_PATH:-$GITHUB_WORKSPACE/node_modules}" node ../_lote3/grabar.mjs
kill $SRV || true
if ls voz/*.mp3 >/dev/null 2>&1; then python3 ../_lote3/mezclar.py video.mp4 "$SALIDA/$P.mp4"; else cp video.mp4 "$SALIDA/$P.mp4"; fi
rm -f video.mp4
