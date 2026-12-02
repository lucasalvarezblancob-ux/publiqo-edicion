"""Dónde está la skill edicion-horizontal desde una carpeta de edición (para leer base/: estilos, CAMBIOS_GLOBALES…).

Lo normal es <carpeta>/.claude/skills/edicion-horizontal (enlace que deja instalar.sh). Si falta o el enlace está roto
(carpeta copiada de otro ordenador, skill instalada global…), se prueba, por este orden: $EDICION_HORIZONTAL_SKILL,
las carpetas de arriba, ~/.claude/skills/edicion-horizontal, ~/Projects/publiqo-edicion/edicion-horizontal y la caché
de plugins de Claude Code. Sin esto la ventana de arranque no veía ningún estilo (solo «Como siempre»; Reino, 2026-12-02)."""
import glob, os

NOMBRE = "edicion-horizontal"


def _vale(d):
    return bool(d) and os.path.isfile(os.path.join(d, "SKILL.md")) and os.path.isdir(os.path.join(d, "base", "refs"))


def candidatas(raiz):
    raiz = os.path.abspath(raiz); casa = os.path.expanduser("~")
    out = [os.environ.get("EDICION_HORIZONTAL_SKILL", "")]
    d = raiz
    while True:
        out.append(os.path.join(d, ".claude", "skills", NOMBRE))
        p = os.path.dirname(d)
        if p == d: break
        d = p
    out += [os.path.join(casa, ".claude", "skills", NOMBRE), os.path.join(casa, "Projects", "publiqo-edicion", NOMBRE)]
    out += sorted(glob.glob(os.path.join(casa, ".claude", "plugins", "*", "*", "*", "skills", NOMBRE)) +
                  glob.glob(os.path.join(casa, ".claude", "plugins", "*", "*", "skills", NOMBRE)))
    return out


def skill(raiz):
    """Carpeta de la skill, o None si no está en ningún sitio."""
    return next((os.path.realpath(d) for d in candidatas(raiz) if _vale(d)), None)
