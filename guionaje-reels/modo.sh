#!/usr/bin/env bash
# Imprime "autor" (puede cambiar el estándar de guionaje-reels: su cuenta de GitHub está en AUTORES) o "local".
# En la copia pública (publiqo-edicion) siempre "local": el estándar se cambia en el original (publiqo-agency/skills).
SKILL="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
case "$(git -C "$SKILL/.." remote get-url origin 2>/dev/null)" in *publiqo-edicion*) echo local; exit 0;; esac
login="$(gh api user -q .login 2>/dev/null | tr -d '\r' || true)"
if [ -n "$login" ] && tr -d '\r' < "$SKILL/AUTORES" | grep -qx "$login"; then echo autor; else echo local; fi
