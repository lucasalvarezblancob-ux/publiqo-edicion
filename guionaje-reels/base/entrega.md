# Entrega y guardado de un guion

> Estándar de `guionaje-reels`.

## 1. Cómo se entrega

En la conversación, en este orden:

```
## <Título corto> — <formato> · ~<N> s · <P> palabras

**Idea:** <una frase>.  **Objetivo:** <alcance | seguidores | guardados | venta/código | comunidad>.

**Gancho**
- Voz: "<literal>"
- Texto en pantalla: <2 líneas>
- Visual (fotograma 0): <qué se ve>
- Alternativas (para pruebas): "<gancho B>" · "<gancho C>"

| Bloque | t | Voz | Texto en pantalla | Plano / qué se ve |
|---|---|---|---|---|
| Scroll stopper | 0–1,5 s | … | … | … (en mitad de una acción) |
| Premisa | 1,5–3 s | … | … | … |
| Necesidad | 3–8 s | … | … | … (prueba en pantalla) |
| Valor 1 | … | … | … | … |
| Re-gancho | … | "…" | … | … |
| Valor 2 / 3 | … | … | … | … |
| Cierre | … | … | … | … |
| CTA | … | … | … | … |

**Cierre:** <remate> · CTA: <uno o ninguno>

**Para grabar:** lista de tomas que hacen falta (las que ya tiene en recursos, marcadas).
**A confirmar:** [datos marcados con [confirmar] y la pregunta].
```

- Los bloques son los de `estructura.md` (los nombres pueden cambiar según el formato, p. ej. "Duda 1", "Nº 9"). `t` es
  aproximado (palabras ÷ ritmo de su voz). Marca el momento del drop de la música si lo hay (justo al acabar el gancho). Sin voz (texto + música), la columna Voz se quita y `t` va por planos.
- Si va a decirlo a cámara o grabar la voz, añade al final **"Para leer"**: el texto de la voz solo, en bloques de una
  frase por línea, sin tablas (para el teleprompter o la nota de voz).
- Si ha pedido varias versiones, una tabla por versión y una línea diciendo qué cambia y cuál elegirías.

## 2. Dónde se guarda

Al entregarlo (o al aprobarlo, si lo está revisando), guárdalo en la carpeta de guiones del creador (`perfil.md` →
"Carpeta de guiones"; por defecto `$GUIONAJE_DIR/creadores/<slug>/guiones/`) como `AAAA-MM-DD_<slug>.md` con el mismo
contenido, y apunta una línea en su `REGISTRO.md`:

`| AAAA-MM-DD | <slug> | <formato> | "<gancho literal>" | <estado: propuesto / aprobado / grabado / publicado> |`

Si luego se graba o se publica y te lo dicen, actualiza el estado (y, si lo dan, las visitas: así se aprende qué
fórmulas le funcionan).

## 3. Para edicion-reels

Si el guion se va a editar con `edicion-reels`:
- Voz en off: `estudio/src/videos/<slug>/guion.json` con `{"text": "<voz entera, una sola cadena>"}` (lo lee
  `scripts/voz.mjs` si la voz es IA). Con la voz del creador, el guion le sirve para grabar la nota de voz.
- El gancho de texto, los textos en pantalla y la columna de planos pasan tal cual al montaje (cada frase cae sobre el
  plano que la ilustra; los recursos se eligen con el `recursos/INDICE.md` de su carpeta de edición).
- El `<slug>` es el mismo en los dos sitios (en el idioma del vídeo).
