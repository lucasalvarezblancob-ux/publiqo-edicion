#!/usr/bin/env bash
# Publiqo Edición: pone al día el repo y enlaza en ~/.claude/skills cada skill que tenga (las nuevas también).
# Lo lanza un hook global al abrir Claude Code (lo deja puesto el instalador) y el hook de edicion-horizontal.
#   sincronizar.sh            como mucho cada 6 h mira GitHub (sin red ni espera si no toca)
#   sincronizar.sh --ya       mira ahora
# Nunca pisa cambios locales: si la copia tiene cambios sin publicar (el autor trabajando), solo avisa.
# Una skill con el archivo .solo-carpeta (edicion-horizontal, edicion-reels) no se enlaza global: se instala en su
# carpeta de trabajo. Si además tiene .aviso-nueva (edicion-reels, que llegó después), la primera vez que se ve se avisa
# una sola vez para que Claude ofrezca crear su carpeta (no se instala sola: baja cientos de MB). Con .solo-mac, solo en
# macOS. PUBLIQO_ED_SIN_AVISOS=1 la da por avisada (lo usa el instalador, que ya crea las carpetas).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"

# git no puede sustituir en Windows un script que se está ejecutando: este se ejecuta desde una copia temporal.
if [ -z "${PUBLIQO_ED_COPIA:-}" ]; then
  tmp="$(mktemp)"; cp "$REPO/sincronizar.sh" "$tmp"
  PUBLIQO_ED_COPIA="$tmp" PUBLIQO_ED_REPO="$REPO" exec bash "$tmp" "$@"
fi
REPO="$PUBLIQO_ED_REPO"; trap 'rm -f "$PUBLIQO_ED_COPIA"' EXIT
limpia() { tr -d '\r'; }
es_windows() { case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) return 0;; *) return 1;; esac; }

# 1. Versión nueva en GitHub (fast-forward; nada se pisa)
marca="$REPO/.git/ultima-sincronizacion"
ahora="$(date +%s)"; antes="$(cat "$marca" 2>/dev/null | limpia || true)"
if [ "${1:-}" = --ya ] || [ $((ahora - ${antes:-0})) -ge 21600 ]; then
  echo "$ahora" > "$marca"
  # --force: una etiqueta que cambió en GitHub se pone al día. Sin él, la vf1.0 bajada entre el 2 y el 8-12-2026 hacía
  # fallar la descarga entera, sin decirlo (Windows de Lucas, parado del 9 al 29). Si aun así fallan las etiquetas, la rama sola.
  baja() { git -C "$REPO" -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=15 fetch -q "$@" origin main 2>&1; }
  bien="$REPO/.git/ultima-descarga"; [ -e "$bien" ] || echo "$ahora" > "$bien"
  if err="$(baja --force --tags)" || err="$(baja --no-tags)"; then
    echo "$ahora" > "$bien"
    viejo="$(git -C "$REPO" rev-parse HEAD)"; nuevo="$(git -C "$REPO" rev-parse origin/main)"
    if [ "$viejo" != "$nuevo" ]; then
      if git -C "$REPO" merge-base --is-ancestor origin/main HEAD; then :          # vas por delante (autor sin publicar)
      elif ! git -C "$REPO" merge-base --is-ancestor HEAD origin/main; then
        echo "Publiqo Edición: hay versión nueva, pero esta copia tiene commits propios sin publicar (publicar.sh)."
      elif [ -n "$(git -C "$REPO" status --porcelain)" ]; then
        echo "Publiqo Edición: hay versión nueva, pero hay cambios sin publicar en el repo: no la actualizo sola (publicar.sh primero)."
      elif git -C "$REPO" merge -q --ff-only origin/main; then
        v="$(git -C "$REPO" describe --tags --abbrev=0 2>/dev/null | limpia)"
        echo "Publiqo Edición: actualizadas solas a ${v:-la última versión} ($(git -C "$REPO" rev-list --count "$viejo..HEAD") cambios). Novedades: git -C \"$REPO\" log --oneline ${viejo:0:7}..HEAD"
      else echo "Publiqo Edición: hay versión nueva, pero no se ha podido poner (git -C \"$REPO\" merge --ff-only origin/main dice por qué)."
      fi
    fi
  else      # un rato sin red no se avisa; una semana sin poder descargar, sí
    ult="$(limpia < "$bien")"; dias=$(((ahora - ${ult:-$ahora}) / 86400))
    [ $dias -lt 7 ] || echo "Publiqo Edición: lleva $dias días sin poder descargar versiones nuevas. Dice: $(printf '%s\n' "$err" | limpia | grep -m1 -E 'fatal|error|rejected' || printf '%s' "$err" | head -1)"
  fi
fi

# 2. Cada skill del repo, enlazada en ~/.claude/skills (solo las que falten)
mkdir -p "$HOME/.claude/skills"
for d in "$REPO"/*/; do
  d="${d%/}"; n="$(basename "$d")"
  [ -f "$d/SKILL.md" ] || continue
  if [ -e "$d/.solo-carpeta" ]; then
    aviso="$REPO/.git/avisada-$n"
    if [ -e "$d/.aviso-nueva" ] && [ ! -e "$aviso" ] && [ -f "$d/instalar.sh" ] && { [ ! -e "$d/.solo-mac" ] || [ "$(uname)" = Darwin ]; }; then
      [ -n "${PUBLIQO_ED_SIN_AVISOS:-}" ] || echo "Publiqo Edición: skill nueva «${n}» (se usa desde su carpeta de edición). Si no la tiene, ofrece crearla: bash \"$d/instalar.sh\" \"<carpeta>\" (mira $d/LEEME.md)."
      : > "$aviso"
    fi
    continue
  fi
  enlace="$HOME/.claude/skills/$n"
  [ -e "$enlace" ] && continue
  if es_windows; then cmd //c mklink //J "$(cygpath -w "$enlace")" "$(cygpath -w "$d")" >/dev/null || { echo "⚠️  No se pudo enlazar la skill $n"; continue; }
  else ln -s "$d" "$enlace"; fi
  echo "Publiqo Edición: skill nueva instalada → $n"
done
exit 0
