#!/usr/bin/env bash
# Transcribe un vídeo o audio con whisper.cpp (local), detectando el idioma.
#   transcribir.sh MEDIA SALIDA_SIN_EXTENSION
# Escribe SALIDA.txt (frases con tiempos) y SALIDA.json (tiempos por palabra: [{"w","ini","fin"}]).
# Modelo: $GUIONAJE_WHISPER_MODEL, ~/.cache/guionaje/ggml-small.bin, o el de una carpeta de edición
# (herramientas/modelos/ggml-small.bin); si no hay ninguno, se baja la primera vez (~470 MB).
set -euo pipefail
IN="${1:?Uso: transcribir.sh MEDIA SALIDA_SIN_EXTENSION}"; OUT="${2:?Falta la salida}"
command -v whisper-cli >/dev/null || { echo "Falta whisper-cli (Mac: brew install whisper-cpp)."; exit 1; }
command -v ffmpeg >/dev/null || { echo "Falta ffmpeg (Mac: brew install ffmpeg)."; exit 1; }

buscar_modelo() {
  local m
  for m in "${GUIONAJE_WHISPER_MODEL:-}" "$HOME/.cache/guionaje/ggml-small.bin" "$PWD/herramientas/modelos/ggml-small.bin" \
           "$HOME/Desktop/Reels/herramientas/modelos/ggml-small.bin"; do
    [ -n "$m" ] && [ -s "$m" ] && { echo "$m"; return; }
  done
  m="$(find "$HOME/Documents" "$HOME/Desktop" -maxdepth 5 -path '*herramientas/modelos/ggml-small.bin' -size +100M 2>/dev/null | head -1)"
  [ -n "$m" ] && { echo "$m"; return; }
  mkdir -p "$HOME/.cache/guionaje"; m="$HOME/.cache/guionaje/ggml-small.bin"
  echo "Bajando el modelo de Whisper (una sola vez, ~470 MB) a $m…" >&2
  curl -fL --progress-bar -o "$m.part" https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-small.bin && mv "$m.part" "$m"
  echo "$m"
}
MODEL="$(buscar_modelo)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
ffmpeg -nostdin -v error -y -i "$IN" -vn -ar 16000 -ac 1 "$TMP/a.wav"
whisper-cli -m "$MODEL" -l auto -f "$TMP/a.wav" -ml 1 -sow -ojf -of "$TMP/palabras" </dev/null >/dev/null 2>&1 || true
whisper-cli -m "$MODEL" -l auto -f "$TMP/a.wav" </dev/null 2>/dev/null | sed '/^$/d' > "$OUT.txt" || true
python3 -I - "$TMP/palabras.json" "$OUT.json" <<'PY'
import json, sys
src, dst = sys.argv[1], sys.argv[2]
try:
    d = json.load(open(src, encoding="utf-8", errors="replace"))
except Exception:
    json.dump([], open(dst, "w")); sys.exit(0)
out = []
for s in d.get("transcription", []):
    w = s.get("text", "").strip()
    if not w or (w.startswith("[") and w.endswith("]")):
        continue
    o = s.get("offsets", {})
    out.append({"w": w, "ini": round(o.get("from", 0) / 1000, 2), "fin": round(o.get("to", 0) / 1000, 2)})
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False)
PY
echo "Transcripción: $OUT.txt · palabras: $OUT.json"
