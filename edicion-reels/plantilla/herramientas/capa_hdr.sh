#!/usr/bin/env bash
# Pasada de Remotion para el montaje en HDR (estándar desde 2026-12-13): la composición se renderiza SIN los brutos.
# Uso (desde la carpeta de edición):  herramientas/capa_hdr.sh <Composicion> <DIR> [entrada.ts]
#   → DIR/capa.mov    lo que va encima de la imagen (textos, subtítulos, sombras, destellos), ProRes 4444 con transparencia
#   → DIR/plan.jsonl  por cada fotograma, qué fotograma de qué proxy tocaba y dónde caía (lo escribe <Bruto>, comun/Bruto.tsx)
#   → DIR/audio.wav   el audio de la composición
# Después: herramientas/montar_hdr.py DIR  (pone la imagen de los brutos debajo de la capa).
# ESCALA=2 por defecto (composición 1080×1920 → 2160×3840).
set -euo pipefail
COMP="$1"; DIR="$2"; ENT="${3:-}"
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$DIR"; DIR="$(cd "$DIR" && pwd)"
case "$ENT" in ""|/*) ;; *) ENT="$PWD/$ENT" ;; esac
cd "$RAIZ/estudio"
A=(); [ -n "$ENT" ] && A=("$ENT")
SOLO_AUDIO=1 npx remotion render ${A[@]+"${A[@]}"} "$COMP" "$DIR/audio.wav" --codec=wav --log=error
if ! SIN_CRF=1 REMOTION_SOLO_CAPA=1 npx remotion render ${A[@]+"${A[@]}"} "$COMP" "$DIR/capa.mov" --codec=prores --prores-profile=4444 \
     --pixel-format=yuva444p10le --image-format=png --scale="${ESCALA:-2}" --muted --log=verbose > "$DIR/capa.log" 2>&1; then
  tail -30 "$DIR/capa.log" >&2; exit 1
fi
grep -o 'PLANHDR {.*}' "$DIR/capa.log" | sed 's/^PLANHDR //' > "$DIR/plan.jsonl" || true
N=$(wc -l < "$DIR/plan.jsonl" | tr -d ' ')
[ "$N" -gt 0 ] || { echo "ERROR: la composición no ha escrito ningún bruto. Los brutos van con <Bruto> (comun/Bruto.tsx), no con <Video>." >&2; exit 1; }
rm -f "$DIR/capa.log"
echo "$DIR: capa.mov, audio.wav y plan.jsonl ($N líneas)"
