#!/usr/bin/env bash
# SOLO AUTOR, en el ordenador de Lucas. Algunas skills de este repo tienen su ORIGINAL en publiqo-agency/skills
# (~/Projects/skills): allí se cambian y siguen igual que siempre. Este script copia una de ellas a este repo y la
# publica como versión nueva (solo esa carpeta); quien tenga Publiqo Edición la recibe sola al abrir Claude Code.
# Skills con espejo: las de ESPEJOS (abajo).
# No hace falta lanzarlo: lo lanza en segundo plano el hook post-commit de ~/Projects/skills en cada commit que toque
# una de ellas (log en .git/espejo.log; si falla, sale un aviso de macOS). A mano también vale (sin cambios no publica
# nada), por ejemplo tras hacer commits desde otro ordenador.
#   espejo.sh <skill> [<commit del original>]    copia y publica esa skill (por defecto, HEAD del original)
#   espejo.sh --todas [<commit>]                 todas las de ESPEJOS
#   espejo.sh --instalar-hook                    deja puesto el hook post-commit en el original
# edicion-reels: la copia no lleva los vídeos de base/refs (reels de otros creadores; ver bajar_refs en su lib.sh) y
# lleva .solo-carpeta (se usa desde su carpeta de edición), .solo-mac y .aviso-nueva (ver sincronizar.sh).
# guionaje-reels: tal cual (se enlaza global en ~/.claude/skills).
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
ORIGEN="${PUBLIQO_SKILLS:-$HOME/Projects/skills}"
ESPEJOS="edicion-reels guionaje-reels"
LOG="$REPO/.git/espejo.log"

if [ "${1:-}" = --instalar-hook ]; then
  hook="$(git -C "$ORIGEN" rev-parse --path-format=absolute --git-path hooks)/post-commit"
  if [ -e "$hook" ] && ! grep -q 'espejo' "$hook"; then
    echo "Ya hay un hook post-commit en $hook que no es este: añade a mano la llamada a $REPO/espejo.sh."; exit 1
  fi
  cat > "$hook" <<HOOK
#!/bin/sh
# Publiqo Edición: cada commit que toque una de estas skills ($ESPEJOS) se copia a la copia pública
# (lucasalvarezblancob-ux/publiqo-edicion) y se publica como versión nueva. Lo dejó puesto $REPO/espejo.sh --instalar-hook.
E="$REPO/espejo.sh"
[ -f "\$E" ] || exit 0
c="\$(git rev-parse HEAD)"
tocadas=""
for n in $ESPEJOS; do git diff-tree --no-commit-id --name-only -r HEAD | grep -q "^\$n/" && tocadas="\$tocadas \$n"; done
[ -n "\$tocadas" ] || exit 0
( for n in \$tocadas; do bash "\$E" "\$n" "\$c" || osascript -e "display notification \"No se pudo copiar \$n a publiqo-edicion. Mira $LOG\" with title \"Publiqo Edición\""; done ) >> "$LOG" 2>&1 </dev/null &
echo "\$tocadas: copiándose a publiqo-edicion en segundo plano (log: $LOG)"
HOOK
  chmod +x "$hook"; echo "✓ Hook puesto: $hook"; exit 0
fi

if [ "${1:-}" = --todas ]; then
  for n in $ESPEJOS; do bash "$0" "$n" "${2:-HEAD}"; done; exit 0
fi
N="${1:?Uso: espejo.sh <skill> [<commit>] | --todas | --instalar-hook}"
case " $ESPEJOS " in *" $N "*) ;; *) echo "$N no tiene espejo (ESPEJOS: $ESPEJOS)."; exit 1;; esac
COMMIT="$(git -C "$ORIGEN" rev-parse "${2:-HEAD}")"
git -C "$ORIGEN" cat-file -e "$COMMIT:$N" 2>/dev/null || { echo "El commit $COMMIT del original no tiene $N/."; exit 1; }

# Un espejo cada vez (dos commits seguidos lanzan dos)
cerrojo="$REPO/.git/espejo.lock"; t=0
until mkdir "$cerrojo" 2>/dev/null; do
  t=$((t + 1)); [ $t -lt 600 ] || { echo "Otro espejo lleva 10 min sin acabar ($cerrojo): bórralo si no hay ninguno en marcha."; exit 1; }
  sleep 1
done
tmp="$(mktemp -d)"
trap 'rmdir "$cerrojo" 2>/dev/null; rm -rf "$tmp"' EXIT

echo "── $(date '+%F %T') espejo de $N desde ${COMMIT:0:7}"
git -C "$ORIGEN" archive "$COMMIT" "$N" | tar -x -C "$tmp"
EXCL=(--exclude .DS_Store)
if [ "$N" = edicion-reels ]; then
  : > "$tmp/$N/.solo-carpeta"; : > "$tmp/$N/.solo-mac"; : > "$tmp/$N/.aviso-nueva"
  # los vídeos de referencia (no van en git) no se tocan
  EXCL+=(--exclude '/base/refs/**.mp4' --exclude '/base/refs/**.MP4' --exclude '/base/refs/**.mov'
         --exclude '/base/refs/**.MOV' --exclude '/base/refs/**.m4v' --exclude '/base/refs/**.mp3')
fi
# --delete deja la carpeta igual que el original
mkdir -p "$REPO/$N"
rsync -a --delete "${EXCL[@]}" "$tmp/$N/" "$REPO/$N/"

MSG="$(git -C "$ORIGEN" log -1 --format=%s "$COMMIT" -- "$N")"
case "$MSG" in "$N"*) ;; *) MSG="$N: $MSG";; esac
bash "$REPO/publicar.sh" --solo "$N" "$MSG"
