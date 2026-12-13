#!/usr/bin/env bash
# Proxy 1440×2560 30 fps SDR con los COLORES DEL BRUTO.
# Los brutos del iPhone vienen en HDR (HLG, BT.2020, 10 bits, Dolby Vision). Se pasan a SDR en UN paso, desde el bruto:
#   · Mac: el tone mapping de Apple (VideoToolbox) dentro de ffmpeg, filtro scale_vt: el mismo motor con el que el
#     iPhone, Fotos y QuickTime enseñan ese vídeo en una pantalla SDR. Después, en el mismo paso y en 16 bits,
#     herramientas/apple-sdr-igualar.cube lo deja como el bruto se ve EN HDR en la pantalla del creador: sube los
#     medios que Apple baja (pared 0,64 → 0,73 de código; el bruto, 0,72–0,76), devuelve a lo claro el color que
#     Apple le quita (pared crema que salía gris lila) y quita la saturación de más de las sombras (labios +10 %,
#     ropa oscura +16 %). Lo que en el bruto pasa del blanco normal (ropa blanca, sol) queda comprimido, no quemado.
#     Medido, ver cubo_igualar_apple.py. Sin archivo intermedio: el bruto se decodifica en 10 bits y solo se
#     codifica una vez (x264 crf 14). Vale el ffmpeg normal de brew.
#   · Windows/Linux (no hay VideoToolbox): ffmpeg + libplacebo (GPU, Vulkan), el motor de mpv
#     (Windows: `winget install -e --id Gyan.FFmpeg`). Medido en Mac contra el bruto en HDR (2026-12-13): mismo brillo
#     medio que la conversión de Apple sola (medios al 85 % del bruto en HDR), pero la pared sale menos cálida
#     (B/G +14 %) y la piel y las sombras más oscuras (cara ×0,78). Si el creador compara con su iPhone y lo nota,
#     convierte los brutos en un Mac.
#   ⚠️ NO uses zscale+tonemap (mobius salió ~20 niveles más claro y más cálido) ni `setparams=…bt709` sin convertir
#   (imagen lavada y piel quemada).
# Uso: herramientas/proxy.sh BRUTO.MOV SALIDA.mp4 [ANCHO=1440]      (bruto 4K → ANCHO=2160)
#      INI=12.5 DUR=8 herramientas/proxy.sh …   → solo esa ventana del bruto (segundos), para brutos largos.
#      REDONDEO=near …   → fps=30 con el redondeo de ffmpeg por defecto (solo para calcar los fotogramas de un proxy antiguo).
# Salida 1440×2560 por defecto (los zooms/punch-in del montaje no pierden nitidez); en Remotion el <Video> va a 100%×100%.
# ⛔ DESDE 2026-12-13 (subject6-gymshark, 3.ª corrección; Lucas: «sigo viendo demasiado oscuro») YA NO SE USAN
#   avconvert (8 bits a 11 Mb/s en 4K: una codificación de más), hdr-pantalla.cube ni las LUT por bruto (lut_quicktime.py, lut_hdr.py): todas se calibraban contra capturas de
#   QuickTime, y una captura normal de un vídeo HDR en una pantalla XDR sale OSCURECIDA (macOS encoge el HDR para que
#   quepa en una imagen SDR). Medido con captura HDR real, mismo fotograma (código de pantalla, 1,0 = blanco normal):
#   pared 0,76 en el bruto · 0,44 en el export igualado a la captura · 0,64 con la conversión de Apple sin nada encima
#   · 0,73 con apple-sdr-igualar.cube (4.ª corrección, mismo día: Lucas seguía viendo «bastantes diferencias»).
#   Ver preferencias → COLOR.
# Comprobación de color: herramientas/captura_hdr.sh (visor propio + captura HDR) y comparar_hdr.py, bruto vs proxy;
# nunca una captura normal de QuickTime de un bruto HDR, y nunca un fotograma suelto de ffmpeg.
# fps=30:round=up: con un bruto a 60 fps elige siempre el fotograma par (con round=near depende del redondeo).
set -euo pipefail
IN="$1"; OUT="$2"; ANCHO="${3:-1440}"; ALTO=$(( ANCHO * 16 / 9 ))
CROMA="$(cd "$(dirname "$0")" && pwd)/apple-sdr-igualar.cube"; FPS="fps=30:round=${REDONDEO:-up}"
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
    [[ -f "$CROMA" ]] || { echo "ERROR: falta $CROMA (herramientas/cubo_igualar_apple.py lo genera)" >&2; exit 1; }
    VF="scale_vt=${TAM}:color_matrix=bt709:color_primaries=bt709:color_transfer=bt709,hwdownload,format=p010le,${GIRO}${FPS},scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=gbrp16le,lut3d=file=${CROMA}:interp=tetrahedral,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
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
echo "$OUT ($TR → $TR_OUT)"
