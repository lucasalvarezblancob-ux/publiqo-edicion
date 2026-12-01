# Entrega y guardado de un guion

> Estándar de `guionaje-reels`.

## 1. Cómo se entrega

**Solo el guion, frase a frase, una por línea.** Sin nombres de bloque, sin columnas de texto en pantalla ni de
plano, sin tablas, sin ganchos alternativos ni notas alrededor (Lucas, 2026-12-01: "simplemente el guion por frases y
ya está"). Un título corto encima, como mucho.

```
## <Título corto>

<frase 1>
<frase 2>
…
```

- La estructura (`estructura.md`), los planos y el texto en pantalla se piensan igual al escribir —cada frase tiene que
  poder enseñarse—, pero **no se entregan**. Si los pide ("¿qué grabo?", "dame los planos", "ganchos alternativos",
  "versión con tabla"), se dan aparte.
- Si falta un dato suyo, va dentro de la frase: `[confirmar: horas de cardio a la semana]`.
- Si pide varias versiones, una lista de frases por versión, separadas por su título.

## 2. Dónde se guarda

Al entregarlo (o al aprobarlo, si lo está revisando), guárdalo igual que se entrega (solo las frases) en la carpeta de guiones del creador (`perfil.md` →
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
