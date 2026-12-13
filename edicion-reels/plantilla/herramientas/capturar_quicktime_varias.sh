#!/usr/bin/env bash
# ⚠️ 2026-12-13: una captura normal de un bruto HDR sale OSCURECIDA en una pantalla XDR: NO vale como referencia de color.
# Para eso, herramientas/captura_hdr.sh (ventana propia + captura HDR, no usa QuickTime). Esto sigue valiendo para vídeos SDR.
# Varias capturas de QuickTime de un mismo vídeo abriéndolo una sola vez (como capturar_quicktime.sh, pero en lote).
# Uso: herramientas/capturar_quicktime_varias.sh ARCHIVO PREFIJO T1 T2 …  → PREFIJO_T1.png, PREFIJO_T2.png…
# Para lut_quicktime.py: bruto → DIR/qb, proxy-base → DIR/qp (mismos T). Toma la pantalla unos segundos (avísalo).
# Si una captura sale gris plano o con otra ventana encima, repítela. Antes de la primera hace una de descarte.
F="$1"; P="$2"; shift 2
H="$(cd "$(dirname "$0")" && pwd)"
open -a "QuickTime Player"; sleep 2
osascript <<OSA
tell application "QuickTime Player"
  activate
  close every document saving no
  open POSIX file "$F"
  delay 8
  set bounds of front window to {100, 60, 640, 1020}
end tell
OSA
W=$($H/ventanas | grep "QuickTime" | head -1 | cut -d' ' -f1)
# Captura de descarte: la primera tras abrir el vídeo sale con los controles y la barra de título de QuickTime encima
# de la imagen (tardan en esconderse), y una medida de color hecha con ella sale falseada.
D="$(mktemp -t qtdescarte)"
osascript -e 'tell application "QuickTime Player" to activate' -e "tell application \"QuickTime Player\" to set current time of front document to ${1:-0}"
$H/raton move 1400 850 >/dev/null 2>&1
sleep 2.5
screencapture -x -o -l $W "$D.png"; rm -f "$D" "$D.png"
for T in "$@"; do
  osascript -e 'tell application "QuickTime Player" to activate' -e "tell application \"QuickTime Player\" to set current time of front document to $T"
  $H/raton move 1400 850 >/dev/null 2>&1
  sleep 2.5
  screencapture -x -o -l $W "${P}_${T}.png"
done
osascript -e 'tell application "QuickTime Player" to close every document saving no'
