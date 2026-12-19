#!/bin/bash
# Graba una historia 3D (desde render/<proyecto>). Deja $SALIDA/<proyecto>.mp4
set -eu
P="$1"; SALIDA="${SALIDA:-salida}"; mkdir -p "$SALIDA"
PUERTO="${PUERTO:-8744}"; python3 -m http.server "$PUERTO" --directory .. >/dev/null 2>&1 & SRV=$!; sleep 1
PROYECTO="$P" PUERTO="$PUERTO" NODE_PATH="${NODE_PATH:-$GITHUB_WORKSPACE/node_modules}" node ../_cartas3d/grabar3d.mjs
kill $SRV || true
if ls voz/*.mp3 >/dev/null 2>&1; then python3 ../_cartas3d/mezclar3d.py video.mp4 "$SALIDA/$P.mp4"; else cp video.mp4 "$SALIDA/$P.mp4"; fi
rm -f video.mp4
