# guionaje-reels

Skill de Claude Code para escribir guiones de reels (Instagram, TikTok, Shorts) para cualquier creador y nicho:
ideas con gancho, guion completo con plano por frase, análisis y adaptación de virales, y aprendizaje de cada
corrección.

## Instalar
- **Publiqo** (`publiqo-agency/skills`): `ln -s ../../Projects/skills/guionaje-reels ~/.claude/skills/guionaje-reels`.
- **Publiqo Edición**: se instala y se actualiza sola (`sincronizar.sh` la enlaza en `~/.claude/skills`).

Para analizar vídeos hacen falta `yt-dlp`, `ffmpeg` y `whisper-cli` (en Mac: `brew install yt-dlp ffmpeg
whisper-cpp`). El modelo de Whisper (`ggml-small.bin`, ~470 MB) se busca en las carpetas de edición y, si no está, se
baja la primera vez a `~/.cache/guionaje/`.

## Datos locales
`~/Documents/Guionaje/` (o `$GUIONAJE_DIR`): un perfil por creador en `creadores/<slug>/` (copia de
`plantilla-creador/`), sus guiones y registro, las referencias que analices en modo local y la caché de vídeos. No se
publica nunca.

## Uso
"Carga el contexto de <creador>" · "dame ideas de reels" · "escríbeme un reel sobre…" · "adapta este reel: <link>" ·
"analiza estos vídeos". Detalle en `SKILL.md`.

El estándar solo lo cambia su autor (`AUTORES`); el original está en `publiqo-agency/skills` y se copia solo a
`publiqo-edicion`.
