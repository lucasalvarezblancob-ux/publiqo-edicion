#!/usr/bin/env bash
# ⛔ RETIRADA el 2026-12-13 (3.ª corrección de subject6-gymshark): se calibraba contra capturas normales de QuickTime, y la de
# un bruto HDR sale OSCURECIDA (el vídeo quedaba ~1,7 pasos más oscuro que el bruto). Ahora: proxy.sh (tone mapping de Apple en
# un paso) + captura_hdr.sh + comparar_hdr.py. Se conserva solo para rehacer un edit antiguo tal como salió. Ver preferencias → COLOR.
# fotograma_bruto.sh BRUTO.MOV SALIDA.png T   (2026-12-13, para lut_hdr.py)
# Saca del BRUTO HDR (HLG/PQ, 10 bits), con ffmpeg, el fotograma que QuickTime pinta al poner current time = T, SIN
# convertir el color: los valores R'G'B' del archivo (bt2020, rango completo) en PNG de 16 bits. Es el "fr_<t>.png" de
# lut_hdr.py. La imagen se ve lavada: es normal, es la entrada de la LUT, no una referencia de color.
set -euo pipefail
V="$1"; O="$2"; T="$3"
FPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of default=nw=1:nk=1 "$V" | head -1)
SS=$(python3 -c "import math,fractions; f=float(fractions.Fraction('$FPS')); k=math.floor($T*f+1e-6); print(f'{k/f+0.002:.4f}')")
ffmpeg -v error -y -ss "$SS" -i "$V" -frames:v 1 -vf "scale=in_color_matrix=bt2020:in_range=tv:out_range=pc,format=rgb48le" "$O"
