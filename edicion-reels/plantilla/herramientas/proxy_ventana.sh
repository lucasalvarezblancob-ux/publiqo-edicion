#!/bin/bash
# proxy 4K de una VENTANA del bruto: la misma conversión que herramientas/proxy.sh (que es quien la hace), solo de INI a INI+DUR.
# uso: herramientas/proxy_ventana.sh N INI DUR SLUG   (N = número del IMG_N.MOV de bruto/; salida en estudio/public/SLUG/N.mp4)
set -euo pipefail
cd "$(dirname "$0")/.."
IN=bruto/IMG_$1.MOV; SLUG=${4:?falta SLUG}; mkdir -p estudio/public/$SLUG; OUT=estudio/public/$SLUG/$1.mp4
[ -f "$OUT" ] && exit 0
INI=$2 DUR=$3 herramientas/proxy.sh "$IN" "$OUT.tmp.mp4" 2160 >/dev/null
mv "$OUT.tmp.mp4" "$OUT"; mv "$OUT.tmp.mp4.json" "$OUT.json"; echo "$OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")"
