#!/usr/bin/env bash
# Proxy 1440×2560 30 fps SDR: la COPIA DE TRABAJO de un bruto para montar en Remotion.
# Desde 2026-12-13 (subject6-gymshark, 5.ª corrección) el color del proxy NO es el que se entrega cuando el bruto es
# HDR (iPhone, HLG): el vídeo se monta en HDR con la imagen sacada del bruto (capa_hdr.sh + montar_hdr.py) y el proxy
# solo sirve para ver y ajustar el montaje. Por eso ya no lleva cubo ni se comprueba contra el bruto.
#   · Bruto HDR en Mac: tone mapping de Apple (VideoToolbox, filtro scale_vt), el de una pantalla SDR. Sale algo más
#     oscuro en los medios y sin el brillo de los blancos: es normal, no es lo que se entrega.
#   · Bruto HDR en Windows/Linux: ffmpeg + libplacebo (Windows: `winget install -e --id Gyan.FFmpeg`).
#   · Bruto SDR (cámara bt709, descargas): solo se escala; aquí el proxy SÍ es la imagen que se entrega.
#   ⚠️ NO uses zscale+tonemap ni `setparams=…bt709` sin convertir (imagen lavada: no se puede montar mirando eso).
# Al lado deja SALIDA.mp4.json (bruto, ini, dur, redondeo): con eso montar_hdr.py encuentra el fotograma del bruto
# que corresponde a cada fotograma del proxy. Si mueves o renombras el bruto, corrige ese .json (o DIR/brutos.json).
# Uso: herramientas/proxy.sh BRUTO.MOV SALIDA.mp4 [ANCHO=1440]      (bruto 4K → ANCHO=2160)
#      INI=12.5 DUR=8 herramientas/proxy.sh …   → solo esa ventana del bruto (segundos), para brutos largos.
#      REDONDEO=near …   → fps=30 con el redondeo de ffmpeg por defecto (solo para calcar los fotogramas de un proxy antiguo).
# Salida 1440×2560 por defecto; en Remotion el bruto va con <Bruto> (comun/Bruto.tsx).
# fps=30:round=up: con un bruto a 60 fps elige siempre el fotograma par (con round=near depende del redondeo).
set -euo pipefail
IN="$1"; OUT="$2"; ANCHO="${3:-1440}"; ALTO=$(( ANCHO * 16 / 9 ))
FPS="fps=30:round=${REDONDEO:-up}"
if [[ -n "${4:-}" ]]; then echo "AVISO: el 4.º argumento (LUT por bruto) ya no se usa: el HDR se convierte sin LUT (ver cabecera)." >&2; fi
VF="scale=${ANCHO}:${ALTO},fps=30,format=yuv420p"
PRE=(); VENTANA=()
if [[ -n "${INI:-}" ]]; then VENTANA+=(-ss "$INI"); fi
if [[ -n "${DUR:-}" ]]; then VENTANA+=(-t "$DUR"); fi
# ojo: con csv=p=0 ffprobe 9 devuelve "arib-std-b67," (coma final) y la comparación fallaba → proxy en HLG sin convertir (2026-11-01)
TR=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of default=nw=1:nk=1 "$IN" | head -1 | tr -d ', \r')
if [[ "$TR" == "arib-std-b67" || "$TR" == "smpte2084" ]]; then
  # La lista de filtros se guarda UNA vez: con `ffmpeg -filters | grep -q` y pipefail, grep cierra la tubería al
  # encontrar la palabra, ffmpeg muere con SIGPIPE y la condición sale falsa a veces (7 de 110 llamadas, 2026-12-13).
  FILTROS="$(ffmpeg -hide_banner -filters 2>/dev/null || true)"
  if [[ "$(uname)" == "Darwin" ]] && grep -q scale_vt <<<"$FILTROS"; then
    # Los fotogramas van por la GPU sin girar: el giro del iPhone se lee aparte y se aplica después de bajarlos.
    ROT=$(ffprobe -v error -select_streams v:0 -show_entries stream_side_data=rotation -of default=nw=1:nk=1 "$IN" | head -1 | tr -d ', \r')
    case "${ROT:-0}" in
      -90|270)  GIRO="transpose=1,"; TAM="w=${ALTO}:h=${ANCHO}" ;;
      90|-270)  GIRO="transpose=2,"; TAM="w=${ALTO}:h=${ANCHO}" ;;
      180|-180) GIRO="hflip,vflip,"; TAM="w=${ANCHO}:h=${ALTO}" ;;
      *)        GIRO="";             TAM="w=${ANCHO}:h=${ALTO}" ;;
    esac
    PRE=(-hwaccel videotoolbox -hwaccel_output_format videotoolbox_vld -display_rotation 0)
    VF="scale_vt=${TAM}:color_matrix=bt709:color_primaries=bt709:color_transfer=bt709,hwdownload,format=p010le,${GIRO}${FPS},format=yuv420p"
  else
    if ! grep -q libplacebo <<<"$FILTROS"; then
      echo "ERROR: bruto HDR y este ffmpeg no tiene scale_vt (Mac) ni libplacebo. Windows: winget install -e --id Gyan.FFmpeg" >&2; exit 1
    fi
    PRE=(-init_hw_device vulkan)
    VF="libplacebo=w=${ANCHO}:h=${ALTO}:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p,${FPS}"
  fi
fi
ffmpeg -v error -y ${PRE[@]+"${PRE[@]}"} ${VENTANA[@]+"${VENTANA[@]}"} -i "$IN" -vf "$VF" -c:v libx264 -crf 14 -g 15 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart "$OUT"
# comprobación: el proxy tiene que salir en SDR bt709 (si sale HLG, Chrome/Remotion lo oscurece)
TR_OUT=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of default=nw=1:nk=1 "$OUT" | head -1 | tr -d ', \r')
if [[ "$TR_OUT" != "bt709" ]]; then echo "ERROR: el proxy ha salido con color_transfer=$TR_OUT (esperado bt709)" >&2; exit 1; fi
# de qué bruto sale este proxy (lo lee montar_hdr.py)
ABS="$(cd "$(dirname "$IN")" && pwd)/$(basename "$IN")"
python3 - "$ABS" "${INI:-0}" "${DUR:-}" "${REDONDEO:-up}" "$OUT.json" <<'PY'
import json, sys
b, ini, dur, red, sal = sys.argv[1:6]
json.dump({"bruto": b, "ini": float(ini), "dur": float(dur) if dur else None, "redondeo": red}, open(sal, "w"), ensure_ascii=False)
PY
echo "$OUT ($TR → $TR_OUT)"
