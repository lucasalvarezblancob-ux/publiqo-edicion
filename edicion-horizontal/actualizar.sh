#!/usr/bin/env bash
# Trae la última versión del estándar sin tocar lo local.
#   actualizar.sh ["<carpeta de edición>"]   (por defecto, la carpeta actual)
set -uo pipefail
source "$(dirname "$0")/lib.sh"
DEST="${1:-${CLAUDE_PROJECT_DIR:-$PWD}}"; DEST="$(cd "$DEST" && pwd -P)"
[ -f "$DEST/personal/LEEME.md" ] || { echo "$DEST no es una carpeta de edición (falta personal/LEEME.md)."; exit 1; }

if [ -z "${EDICION_HORIZONTAL_SIN_PULL:-}" ] && git -C "$REPO_DIR" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "→ Skill (git pull de $GH_REPO)"
  git -C "$REPO_DIR" pull -q --ff-only --autostash origin main || echo "⚠️  No se pudo hacer pull (¿cambios locales en el repo de skills?). Sigo con lo que hay."
fi

# RAPIDO (actualización automática al abrir sesión): solo la plantilla; lo lento se deja para un actualizar.sh normal.
RAPIDO="${EDICION_HORIZONTAL_RAPIDO:-}"
if [ -z "$RAPIDO" ]; then
  echo "→ Referencias estándar"; bajar_refs || echo "⚠️  No se pudieron bajar todas las referencias."
  echo "→ Programas"; instalar_programas || echo "⚠️  Faltan programas (mira arriba)."
  echo "→ Skills de apoyo"; instalar_skills "$DEST"
  echo "→ Python y Remotion"; instalar_pesados "$DEST" || echo "⚠️  Revisa lo de arriba."
fi
enlazar_skill "$DEST" || true

echo "→ Plantilla (herramientas, componentes, config)"
MAN="$DEST/$MANIFIESTO_REL"; mkdir -p "$(dirname "$MAN")"; touch "$MAN"; NUEVO="$(mktemp)"; tocados=(); respaldados=(); cambio_pkg=0; cambio_req=0
RESPALDO="$DEST/herramientas/.respaldo_local/$(date +%Y-%m-%d_%H%M%S)"
while IFS= read -r f; do
  nuevo="$(sha "$SKILL/plantilla/$f")"; d="$DEST/$f"
  viejo="$(limpia < "$MAN" | awk -v f="$f" 'substr($0,67)==f {print substr($0,1,64)}')"
  if [ ! -e "$d" ]; then
    # nuevo en la plantilla → se añade; si ya estaba en el manifiesto, lo borraste tú: no se repone
    if [ -z "$viejo" ]; then mkdir -p "$(dirname "$d")"; cp -p "$SKILL/plantilla/$f" "$d"; echo "  + $f"; viejo="$nuevo"; fi
  else
    local_h="$(sha "$d")"
    if [ "$local_h" = "$nuevo" ]; then viejo="$nuevo"                       # ya al día
    elif [ "$local_h" = "$viejo" ]; then                                    # sin tocar en local → se actualiza
      cp -p "$SKILL/plantilla/$f" "$d"; echo "  ↻ $f"; viejo="$nuevo"
      case "$f" in estudio/package*.json) cambio_pkg=1;; herramientas/requirements.txt) cambio_req=1;; esac
    elif [ "$nuevo" != "$viejo" ]; then                                     # cambiado en local y hay versión nueva
      case "$f" in
        herramientas/*|estudio/src/comun/*)
          # Código del MOTOR: lo de cada creador va en personal/ y ajustes.py, no aquí. Si se quedara la copia local, ese
          # equipo se perdería todas las mejoras sin enterarse (Windows de Lucas, 2026-11-24: 19 herramientas de las pruebas
          # del 13–15 nov paradas en la versión vieja). Se guarda la local y se pone la nueva.
          mkdir -p "$(dirname "$RESPALDO/$f")"; cp -p "$d" "$RESPALDO/$f"; cp -p "$SKILL/plantilla/$f" "$d"; viejo="$nuevo"; respaldados+=("$f")
          case "$f" in herramientas/requirements.txt) cambio_req=1;; esac ;;
        *) tocados+=("$f") ;;
      esac
    fi
  fi
  echo "${viejo:-$nuevo}  $f" >> "$NUEVO"
done < <(archivos_plantilla)
mv "$NUEVO" "$MAN"
# Root.tsx lleva los vídeos de cada uno y no se pisa: solo se le añade la línea sin la que tsc se queja cuando aún no hay ninguno.
ROOT="$DEST/estudio/src/Root.tsx"
if [ -f "$ROOT" ] && ! grep -q '^void Composition;' "$ROOT" && grep -q '^import { Composition } from "remotion";' "$ROOT"; then
  tmp="$(mktemp)"; awk '{print} /^import \{ Composition \} from "remotion";/ && !h {h=1; print "void Composition; // con ningún vídeo todavía, tsc paraba: «\047Composition\047 is declared but its value is never read»" (/\r$/ ? "\r" : "")}' "$ROOT" > "$tmp" &&
    cat "$tmp" > "$ROOT"; rm -f "$tmp"
fi
if [ -n "$RAPIDO" ] && [ $((cambio_pkg + cambio_req)) -gt 0 ]; then
  echo "  La versión nueva cambia dependencias (npm/pip): lanza bash .claude/skills/$NOMBRE/actualizar.sh antes de renderizar."
else
  [ $cambio_pkg = 1 ] && (cd "$DEST/estudio" && npm install --no-audit --no-fund -q)
  [ $cambio_req = 1 ] && "$(py_venv "$DEST")" -m pip install -q -r "$DEST/herramientas/requirements.txt"
fi
# package.json cambiado en local (p. ej. con los paquetes de los mapas) y la plantilla trae dependencias NUEVAS: se añaden
# las que falten, sin tocar lo demás. Sin esto se quedaba sin tocar, pero los componentes de serie sí se ponían al día e
# importaban paquetes que no estaban: el estudio no compilaba (Windows de Lucas, vf1.2, 2026-12-09: three y
# @remotion/three de la pieza 3d no se instalaron porque su package.json tenía maplibre-gl y topojson desde noviembre).
if printf '%s\n' ${tocados[@]+"${tocados[@]}"} | grep -qx 'estudio/package.json' && command -v node >/dev/null 2>&1; then
  faltan="$(node -e '
    const [t, l] = process.argv.slice(1).map((p) => JSON.parse(require("fs").readFileSync(p, "utf8")));
    const tiene = { ...(l.dependencies || {}), ...(l.devDependencies || {}) };
    for (const [k, dev] of [["dependencies", ""], ["devDependencies", "-D "]])
      for (const [n, v] of Object.entries(t[k] || {})) if (!(n in tiene)) console.log(dev + n + "@" + v.replace(/^[\^~]/, ""));
  ' "$SKILL/plantilla/estudio/package.json" "$DEST/estudio/package.json" 2>/dev/null)"
  if [ -n "$faltan" ]; then
    echo "  La plantilla trae dependencias nuevas que tu estudio/package.json (cambiado en local) no tiene:"; printf '    · %s\n' $faltan | sed 's/· -D/· (dev)/'
    if [ -n "$RAPIDO" ]; then
      echo "  ⚠️  Sin ellas el estudio no compila: lanza bash .claude/skills/$NOMBRE/actualizar.sh antes de renderizar."
    else
      d_=(); dd_=(); while read -r x; do case "$x" in "-D "*) dd_+=("${x#-D }");; ?*) d_+=("$x");; esac; done <<< "$faltan"
      ok_=1
      [ ${#d_[@]} -gt 0 ] && { (cd "$DEST/estudio" && npm install --no-audit --no-fund -q --save-exact "${d_[@]}") || ok_=0; }
      [ ${#dd_[@]} -gt 0 ] && { (cd "$DEST/estudio" && npm install --no-audit --no-fund -q --save-exact -D "${dd_[@]}") || ok_=0; }
      [ $ok_ = 1 ] && echo "  ✓ Añadidas (lo demás de tu package.json sigue igual)." || echo "  ⚠️  npm no pudo instalarlas: el estudio no compilará hasta que estén (mira arriba)."
    fi
  fi
fi
if [ ${#respaldados[@]} -gt 0 ]; then
  echo "⚠️  ${#respaldados[@]} archivo(s) del motor estaban cambiados en local y se quedaban sin las mejoras. Puesta la versión"
  echo "   nueva; tu copia está en ${RESPALDO#$DEST/}/ (lo de cada creador va en personal/ y ajustes.py):"
  printf '  · %s\n' "${respaldados[@]}"
fi
if [ ${#tocados[@]} -gt 0 ]; then
  echo "Hay versión nueva de estos archivos, pero los has cambiado en local y no los toco:"
  printf '  · %s\n' "${tocados[@]}"; echo "  (la versión estándar está en .claude/skills/$NOMBRE/plantilla/<ruta>: compárala y decide)"
fi
echo "✓ Al día. Lo tuyo (personal/ con tus recursos, refs/, out/, marca.ts, Root.tsx) no se ha tocado."
