#!/usr/bin/env bash
# para_edits.sh RENDER.mov SALIDA.mp4 [CUBO=edits-compensacion.cube | no]   (estándar desde 2026-12-13, subject6-gymshark)
# Convierte el render de Remotion en ProRes (render_por_tramos.sh … salida .mov) en el archivo que se importa a Edits:
#   · la compensación del magenta de Edits (herramientas/edits-compensacion.cube) calculada en 16 bits, y
#   · UNA sola codificación a H.264 8 bits pensada para conservar los degradados (crf 10 + tune grain).
# Por qué: el render en H.264 crf 15 y la compensación en 8 bits con otra codificación encima aplastaban el grano fino
# y dejaban la pared con franjas de color (medido: bandas 0,25 en el fotograma de Chrome → 0,50 tras x264 crf 15 → 1,2
# tras compensación + Edits). Con ProRes + este paso: 0,27–0,30.
# "no" como tercer argumento = sin compensación (ordenadores sin Edits: es el entregable).
# El audio se copia tal cual (sin recodificar si ya es AAC; el PCM del render por tramos pasa a AAC 320k).
set -euo pipefail
IN="$1"; OUT="$2"; CUBO="${3:-$(cd "$(dirname "$0")" && pwd)/edits-compensacion.cube}"
L=""; [ "$CUBO" != "no" ] && L="lut3d=${CUBO}:interp=tetrahedral,"
AC=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of default=nw=1:nk=1 "$IN" | head -1)
A=(-c:a aac -b:a 320k); [ "$AC" = "aac" ] && A=(-c:a copy); [ -z "$AC" ] && A=(-an)
ffmpeg -v error -y -i "$IN" \
  -vf "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=gbrp16le,${L}scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
  -c:v libx264 -crf 10 -tune grain -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
  "${A[@]}" -movflags +faststart "$OUT"
echo "$OUT"
