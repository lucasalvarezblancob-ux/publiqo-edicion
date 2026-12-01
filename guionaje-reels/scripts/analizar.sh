#!/usr/bin/env bash
# Baja (o toma) un reel y lo deja listo para analizar su guion y estructura.
#   analizar.sh <link de Instagram/TikTok/YouTube | archivo de vídeo> [carpeta]
# Por defecto: ${GUIONAJE_DIR:-~/Documents/Guionaje}/videos/<id>/ con
#   video.mp4 · info.json (autor, likes, comentarios, descripción; visitas y seguidores suelen venir vacíos)
#   transcripcion.txt · palabras.json (tiempos por palabra) · cortes.txt (instante de cada corte)
#   gancho.jpg (3 primeros s, cada 0,25 s, de izquierda a derecha y de arriba abajo) · hoja.jpg (1 fotograma por s)
#   datos.json (duración, planos, s/plano, palabras, palabras/s, likes, comentarios…)
# Si la carpeta ya tiene video.mp4, no se vuelve a bajar.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
SRC="${1:?Uso: analizar.sh <link|archivo> [carpeta]}"
BASE="${GUIONAJE_DIR:-$HOME/Documents/Guionaje}/videos"
for c in ffmpeg ffprobe python3; do command -v $c >/dev/null || { echo "Falta $c."; exit 1; }; done

if [ -f "$SRC" ]; then
  ID="$(basename "$SRC")"; ID="${ID%.*}"; ID="$(printf '%s' "$ID" | tr -c 'A-Za-z0-9_-' '_')"
  OUT="${2:-$BASE/$ID}"; mkdir -p "$OUT"
  [ -e "$OUT/video.mp4" ] || ln -s "$(cd "$(dirname "$SRC")" && pwd -P)/$(basename "$SRC")" "$OUT/video.mp4"
else
  command -v yt-dlp >/dev/null || { echo "Falta yt-dlp (Mac: brew install yt-dlp)."; exit 1; }
  ID="$(yt-dlp --no-warnings --print id "$SRC" 2>/dev/null </dev/null | head -1)"
  [ -n "$ID" ] || { echo "yt-dlp no puede leer $SRC (¿privado o pide inicio de sesión?). Pásame el vídeo descargado."; exit 1; }
  OUT="${2:-$BASE/$ID}"; mkdir -p "$OUT"
  if [ ! -s "$OUT/video.mp4" ]; then
    yt-dlp -q --no-warnings -f "bv*+ba/b" --merge-output-format mp4 --write-info-json -o "$OUT/video.%(ext)s" "$SRC" </dev/null
    [ -f "$OUT/video.info.json" ] && mv "$OUT/video.info.json" "$OUT/info.json"
  fi
fi
V="$OUT/video.mp4"
DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")"

# Cortes (cambio de plano)
ffmpeg -nostdin -hide_banner -nostats -i "$V" -vf "scale=180:-2,select='gt(scene,0.25)',showinfo" -an -f null - 2>&1 |
  sed -n 's/.*pts_time:\([0-9.]*\).*/\1/p' > "$OUT/cortes.txt"

# Hojas de contactos
ffmpeg -nostdin -v error -y -t 3 -i "$V" -vf "fps=4,scale=240:-2,tile=6x2:padding=4:color=white" -frames:v 1 "$OUT/gancho.jpg"
FILAS="$(python3 -c "import math;print(max(1,math.ceil(float('$DUR')/8)))")"
ffmpeg -nostdin -v error -y -i "$V" -vf "fps=1,scale=180:-2,tile=8x$FILAS:padding=4:color=white" -frames:v 1 "$OUT/hoja.jpg"

# Voz
bash "$DIR/transcribir.sh" "$V" "$OUT/palabras" >/dev/null
mv "$OUT/palabras.txt" "$OUT/transcripcion.txt"

python3 -I - "$OUT" "$DUR" "$SRC" <<'PY'
import json, os, sys
out, dur, src = sys.argv[1], float(sys.argv[2]), sys.argv[3]
cortes = [float(x) for x in open(os.path.join(out, "cortes.txt")).read().split()]
palabras = json.load(open(os.path.join(out, "palabras.json"), encoding="utf-8"))
info = {}
p = os.path.join(out, "info.json")
if os.path.exists(p):
    info = json.load(open(p, encoding="utf-8"))
habla = (palabras[-1]["fin"] - palabras[0]["ini"]) if palabras else 0
d = {
    "id": info.get("id") or os.path.basename(out), "url": info.get("webpage_url") or (src if "://" in src else None),
    "creador": info.get("channel") or info.get("uploader_id") or info.get("uploader"),
    "seguidores": info.get("channel_follower_count"), "visitas": info.get("view_count"),
    "likes": info.get("like_count"), "comentarios": info.get("comment_count"),
    "caption": info.get("description"), "duracion_s": round(dur, 2),
    "planos": len(cortes) + 1, "s_por_plano": round(dur / (len(cortes) + 1), 2),
    "palabras": len(palabras), "palabras_s": round(len(palabras) / habla, 2) if habla > 1 else 0,
}
json.dump(d, open(os.path.join(out, "datos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(d, ensure_ascii=False))
PY
echo "Listo: $OUT"
