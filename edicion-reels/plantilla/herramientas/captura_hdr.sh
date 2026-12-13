#!/usr/bin/env bash
# Capturas de un vídeo tal como lo pinta ESTA pantalla, HDR incluido, sin usar QuickTime (Mac).
# Uso: herramientas/captura_hdr.sh ARCHIVO PREFIJO T1 [T2 …]
#   → PREFIJO_T.png  (8 bits, recortado al blanco normal: vale para comparar dos vídeos SDR entre sí)
#   → PREFIJO_T.npy  (float32 alto×ancho×3 en código de pantalla: 1.0 = blanco normal, > 1.0 = brillo HDR)
# Por qué existe (2026-12-13, subject6-gymshark): una captura normal (screencapture / capturar_quicktime*.sh) de un bruto
# HDR en una pantalla XDR sale OSCURECIDA; calibrar contra ella deja el edit ~1 paso más oscuro que el bruto que ve el
# creador. Para un bruto HDR, la referencia es el .npy de aquí. Para SDR vs SDR (proxy, render, export) valen los .png.
# No toca QuickTime: abre una ventana propia 6 s por instante (avísalo: tapa un trozo de pantalla). Varias sesiones a la vez no chocan.
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"
for b in visor_hdr capturar_hdr; do
  if [[ ! -x "$H/$b" || "$H/$b.swift" -nt "$H/$b" ]]; then swiftc -O -o "$H/$b" "$H/$b.swift"; fi
done
PY="$H/.venv/bin/python"; [[ -x "$PY" ]] || PY=python3
F="$1"; P="$2"; shift 2
for T in "$@"; do
  N="visor-$$-$T"
  { "$H/visor_hdr" "$F" "$T" "$N" 900 80 >/dev/null 2>&1 & } 2>/dev/null
  PID=$!; sleep 6
  "$H/capturar_hdr" "${P}_${T}.raw" "$N" >/dev/null 2>&1 || true
  { kill $PID; wait $PID; } 2>/dev/null || true
  "$PY" - "${P}_${T}" <<'PYEOF'
import sys, os, numpy as np, cv2
p = sys.argv[1]
if not os.path.exists(p + '.raw'): sys.exit(f'{p}: no se pudo capturar (¿permiso de grabación de pantalla?)')
w, h, fila, bpp, info = map(int, open(p + '.raw.txt').read().split())
a = np.fromfile(p + '.raw', dtype=np.float16)[:h * fila // 2].reshape(h, -1)[:, :w * 4].reshape(h, w, 4).astype(np.float32)[..., :3]
np.save(p + '.npy', a); cv2.imwrite(p + '.png', (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)[..., ::-1])
os.remove(p + '.raw'); os.remove(p + '.raw.txt')
print(f'{p}: {w}×{h} · máx {a.max():.2f} · {100 * (a.max(2) > 1.0).mean():.0f} % por encima del blanco normal')
PYEOF
done
