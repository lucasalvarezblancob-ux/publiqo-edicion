#!/usr/bin/env bash
# Varias capturas de QuickTime de un mismo vídeo abriéndolo una sola vez (como capturar_quicktime.sh, pero en lote).
# Uso: herramientas/capturar_quicktime_varias.sh ARCHIVO PREFIJO T1 T2 …  → PREFIJO_T1.png, PREFIJO_T2.png…
# Para lut_quicktime.py: bruto → DIR/qb, proxy-base → DIR/qp (mismos T). Toma la pantalla unos segundos (avísalo).
# Si una captura sale gris plano o con otra ventana encima, repítela.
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
for T in "$@"; do
  osascript -e 'tell application "QuickTime Player" to activate' -e "tell application \"QuickTime Player\" to set current time of front document to $T"
  $H/raton move 1400 850 >/dev/null 2>&1
  sleep 2.5
  screencapture -x -o -l $W "${P}_${T}.png"
done
osascript -e 'tell application "QuickTime Player" to close every document saving no'
