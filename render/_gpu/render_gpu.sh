#!/usr/bin/env bash
# Renderiza uno o varios trozos de un vídeo 3D en una máquina con gráfica Nvidia (Lightning, Colab, Kaggle).
#   bash render/_gpu/render_gpu.sh PROYECTO PARTE        (PARTE = 2  o  1,3)
# Los ajustes (total de trozos, muestras, tamaño, versión de Blender y tiempos de la voz) salen de la publicación
# «gpu-PROYECTO» que crea el flujo «Vídeo 3D en gráfica» (paso «preparar»): así todos los trozos casan.
# Deja un parte-<id>-<n>.zip por trozo en $SALIDA_GPU (por defecto, ./salida-gpu).
set -euo pipefail
P="${1:?Falta el proyecto}"; PARTES="${2:?Falta el número de trozo}"
[[ "$P" =~ ^[a-z0-9][a-z0-9_-]*$ ]] || { echo "Proyecto no válido"; exit 1; }
[[ "$PARTES" =~ ^[0-9]+(,[0-9]+)*$ ]] || { echo "Trozo no válido"; exit 1; }
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"; D="$RAIZ/render/$P"
OUT="${SALIDA_GPU:-$PWD/salida-gpu}"; mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
[ -d "$D" ] || { echo "No existe render/$P"; exit 1; }
BASE="https://github.com/${REPO_GPU:-PolAzabal721/pillao-videos}/releases/download/gpu-$P"

# 1) Ajustes del trabajo. Con TRABAJO_DIR (Kaggle y pruebas) se leen de esa carpeta
T="${TRABAJO_DIR:-}"
if [ -z "$T" ]; then
  T="$(mktemp -d)"
  for f in trabajo.json tramos.json; do curl -fsSL "$BASE/$f" -o "$T/$f" || { echo "No encuentro $f: lanza antes el paso «preparar» del flujo"; exit 1; }; done
fi
cp "$T/tramos.json" "$D/tramos.json"
lee() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]])' "$T/trabajo.json" "$1"; }
ID=$(lee id); TOTAL=$(lee total); export MUESTRAS=$(lee muestras) RES=$(lee res)
N=$(python3 -c 'import json,sys; print(round(json.load(open(sys.argv[1]))["dur"]*24))' "$D/tramos.json")

# 2) Blender (la misma versión en todos los trozos)
B="${BLENDER:-}"
if [ -z "$B" ]; then
  URL=$(lee blender); DIR="${BLENDER_DIR:-$HOME/.cache/pillao-blender}/$(basename "$URL" .tar.xz)"; B="$DIR/blender"
  if [ ! -x "$B" ]; then
    SUDO=""; [ "$(id -u)" = 0 ] || SUDO="sudo"
    $SUDO apt-get update -qq && $SUDO apt-get install -y -qq libgl1 libegl1 libxi6 libxrender1 libxkbcommon0 libsm6 libxfixes3 libxxf86vm1 libxext6 zip >/dev/null || echo "Aviso: no se han podido instalar las librerías"
    mkdir -p "$DIR" && curl -fsSL "$URL" | tar -xJ -C "$DIR" --strip-components=1
  fi
fi

# 3) La escena: la propia del proyecto o la biblioteca común (proyectos con escena.json)
if [ -f "$D/escena3d.py" ]; then export ESCENA_PY="$D/escena3d.py"; else export ESCENA_PY="$RAIZ/render/_comun/escena3d_lib.py"; [ -f "$D/escena.json" ] || { echo "$P no tiene escena 3D"; exit 1; }; fi

for I in ${PARTES//,/ }; do
  [ "$I" -ge 1 ] && [ "$I" -le "$TOTAL" ] || { echo "El trozo $I no existe (hay $TOTAL)"; exit 1; }
  S=$(( N * (I - 1) / TOTAL + 1 )); E=$(( N * I / TOTAL ))
  FR="$(mktemp -d)"
  echo "Trozo $I/$TOTAL: fotogramas $S-$E de $N"
  (cd "$D" && "$B" -b -noaudio --python-exit-code 1 -P "$RAIZ/render/_gpu/lanzar.py" -- "$D/tramos.json" "$FR/f_####" "$S" "$E")
  HAY=$(find "$FR" -name 'f_*.jpg' | wc -l)
  [ "$HAY" -eq $(( E - S + 1 )) ] || { echo "Faltan fotogramas: $HAY de $(( E - S + 1 ))"; exit 1; }
  rm -f "$OUT/parte-$ID-$I.zip"
  python3 -c 'import sys,zipfile,glob,os; z=zipfile.ZipFile(sys.argv[1],"w"); [z.write(f,os.path.basename(f)) for f in sorted(glob.glob(sys.argv[2]+"/f_*.jpg"))]' "$OUT/parte-$ID-$I.zip" "$FR"
  rm -rf "$FR"
  echo "Listo: $OUT/parte-$ID-$I.zip"
done
