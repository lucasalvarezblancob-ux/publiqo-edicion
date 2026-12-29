# Fallos de la skill: texto para las reglas (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en `_repaso/resultados/fallos.md`.

- **Parte A**: tres cambios que cambian cómo sale un vídeo. Van a `base/CAMBIOS_GLOBALES.md` como G013, G014 y G015.
- **Parte B**: arreglos que no cambian ninguna regla de estilo. No llevan id G.
- **Parte C**: por decidir por Lucas. No se pasa como regla.

Las citas están al pie de la letra (solo cambian los saltos de línea). «casa» es `casa-creadores` y «reset» es `reset-dopamina`, los dos vídeos del banco.

## Parte A. Para `CAMBIOS_GLOBALES.md`

### A1. G013: cortes de escala también en las piezas V donde se habla

- **Archivo y §**: `base/preferencias.md`, «Ritmo, cortes y zooms», regla del 2026-11-11 «Dinamismo con juego de escala».
- **Hoy dice**: «Lo hace `dinamica.py`; lo elegido a mano va en `FUERTES` y `ENTRADAS` de `plan.py`;»
- **Qué se ve ahora**: las referencias también cortan de escala en charla de grupo y diálogo suelto. 7 refs de 5 canales: `rh-titanic` (min 10 y 23, ×1,22, 3–5 por minuto), `plex-gane` (2:08, ×1,84; 7:23), `plex-coche` (6:13, 7:13), `jjw-diamond` (7:42, 12:10), `elxokas` (santuario y café) y `bycalitos` (×1,04–1,09). La skill dejaba enteras a ×1,0 todas las V: en casa, 12,8 cortes por minuto antes de pasar V a T a mano.
- **Regla propuesta** (sustituye a la cita): «Lo hace `dinamica.py`, en las piezas T y en las V donde se oye hablar más de 1,2 s por pieza (`V_CHARLA`, G013); la acción sin charla se queda a ×1,0. Lo elegido a mano va en `FUERTES` y `ENTRADAS` de `plan.py`;»
- **Qué código la aplica**: `V_CHARLA` en `montaje/dinamica.py`; las palabras se las pasa `paso3_plan.py`. En `motion.py` va a 0: motion está aislado y no cambia. No toca «Sin cara en el plano, sin cortes de escala»: sigue mandando `Z_SIN_CARA`.
- **Ajuste**: `V_CHARLA`, antes 0, ahora 1.2.

```json
{"id": "G013", "fecha": "2026-12-24", "tipo": "ajuste", "nombre": "V_CHARLA", "antes": 0, "ahora": 1.2,
 "regla_antes": "Las piezas V (acción y charla sin texto) no llevaban cortes de escala: se quedaban a ×1,0 de principio a fin, aunque alguien hablara a cámara."}
```

### A2. G014: letra mínima en los textos secundarios

- **Archivo y §**: `base/preferencias.md`, «Marca y estilo» (regla nueva). No hay ninguna frase que sustituir.
- **Hoy dice**: nada en la base. Solo `base/refs/dinamicos/estilos/vlog.md`, línea 406: «con letra del 1,9 % del alto es ilegible en móvil: copiar el movimiento, no el» [tamaño].
- **Qué se ve ahora**: alto de letra de los textos secundarios en 8 canales: alessio 3,7–4,2 %, bycalitos 3,8–4,4 %, jjw 3,5–4,5 %, lucas-alvarez 3,3 %, rh 3,5–5 %, plex 3,7–4 %, fezz 4,2–5 %, luisito 2,8–3,7 %. La skill los ponía al 1,5–2 %. La revisión de casa v1 los dio por ilegibles, y en la v2 se agrandaron a mano a 0,056–0,062.
- **Regla propuesta** (nueva): «**Ningún texto secundario por debajo del 5,5 % del alto de cuerpo** (≈ 4 % de letra a la vista): la línea de arriba y la de abajo del título, el subtítulo de una sección, la frase pequeña de un dato y la de un rótulo con flecha. Se tiene que leer en el móvil. Si es tan larga que no cabe, se queda en el tamaño que quepa: mejor acortarla.»
- **Qué código la aplica**: `TEXTO_MIN` en `montaje/comun.py` (`letra_peq()`, `caja_texto()`) y `usarTextoMin` en `estudio/src/comun/Graficos.tsx`.
- **Ajuste**: `TEXTO_MIN`, antes 0, ahora 0.055.

```json
{"id": "G014", "fecha": "2026-12-24", "tipo": "ajuste", "nombre": "TEXTO_MIN", "antes": 0, "ahora": 0.055,
 "regla_antes": "Los textos secundarios (líneas del título, subtítulo de sección, frase pequeña de un dato o de un rótulo) salían en proporción al texto grande, sin mínimo: al 1,5–2 % del alto."}
```

### A3. G015: la X de «eliminado» sigue la cara

- **Archivo y §**: `base/CAMBIOS_GLOBALES.md`; en las reglas no hace falta tocar nada.
- **Hoy dice**: nada sobre cómo sigue la cara.
- **Qué se ve ahora**: la X va, a propósito, sobre la cara y el pecho (12 % del alto por debajo del centro de la cara). En casa, 7:35, entraba 2,7 puntos a la derecha y 7,7 por debajo de ese sitio y tardaba casi 2 s en llegar, porque partía de la posición mediana de la cara. En las refs va pegada a la persona (`mrbeast-trap` 0:50, `fezz-21` 2:18; `reto.md`, líneas 89 y 195), y Lucas lo dijo de la suya el 2026-11-24: «trackea el cuerpo».
- **Regla propuesta**: solo la entrada de `CAMBIOS_GLOBALES.md`.
- **Qué código la aplica**: `cara_fotogramas()` y `ELIMINADO_CARA` en `montaje/paso3_plan.py`. Busca la cara en cada fotograma; si la ve en menos del 60 %, vuelve al método de antes.
- **Ajuste**: `ELIMINADO_CARA`, antes `False`, ahora `True`.

```json
{"id": "G015", "fecha": "2026-12-24", "tipo": "ajuste", "nombre": "ELIMINADO_CARA", "antes": false, "ahora": true,
 "regla_antes": "La X de «eliminado» partía de la posición mediana de la cara en el plano y seguía la imagen desde ahí: si la persona se movía, entraba descolocada y tardaba en llegar a su sitio."}
```

## Parte B. Arreglos, sin id G

### B1. `base/recursos.md`, § 9, primera línea

- **Hoy dice**: «(+ `.json` con sus medidas y `.mp3` con su sonido: clic y campanilla)»
- **Qué se ve ahora**: los 16 `.mp3` de los botones están mudos (−91 dB). Nunca han sonado.
- **Regla propuesta** (sustituye a la cita): «(+ `.json` con sus medidas y los fotogramas en que se pulsa cada botón, `clics`)»
- **Qué código la aplica**: `momentos()` de `montaje/paso5_audio.py`.

### B2. `base/recursos.md`, § 9, opciones

- **Hoy dice**: «Dura lo que dura la animación y suena su propio sonido (0,35). Opciones: `vel` (velocidad; el sonido se acelera igual, sin cambiar de tono),»
- **Qué se ve ahora**: medido en el botón 2 a ×1,25: los clics suenan en los fotogramas 125, 151 y 183, los que tocan.
- **Regla propuesta** (sustituye a la cita): «Dura lo que dura la animación y suena un clic cada vez que el cursor pulsa (`SFX["boton"]`; `None` lo deja mudo). El 6 y el 10, que no pulsan nada, llevan un pop al entrar. Opciones: `vel` (velocidad; los clics se mueven con ella),»
- **Qué código la aplica**: `SFX["boton"]` en `paso5_audio.py` y `BOTONES` en `paso3_plan.py`.

### B3. `base/recursos.md`, § 9, tabla, filas 3 y 15

- **Hoy dice**: «Botón rosa «DALE ME GUSTA» con pulgar que pasa a «COMPARTE» con flecha» y «Tira gris: me gusta / no me gusta, «SUSCRÍBETE» rojo que pasa a gris, campana»
- **Qué se ve ahora**: vistos enteros. El 3 acaba en «SUBSCRIBETE», mal escrito. El 15 los tiene al revés: «SUSCRITO» en rojo que pasa a «SUSCRIBETE» en gris.
- **Regla propuesta** (se añade al final de cada fila): en la 3, «**no usar: pone «SUBSCRIBETE»**»; en la 15, «**no usar: los rótulos van al revés**».
- **Qué código la aplica**: ninguno.

### B4. `SKILL.md`, § 2, paso de la voz, y `base/preferencias.md`, «Se corta por el texto»

- **Hoy dice**: en `SKILL.md`, «`comprobar_voz.py` (ratio ≥ 0,97 y ninguna palabra comida o repetida en un corte;»; en `preferencias.md`, «Después `comprobar_voz.py`: ratio ≥ 0,97 y ninguna palabra comida o repetida en un borde.»
- **Qué se ve ahora**: en casa, 11:00–15:00, el ratio pasa de 0,809 a 0,905 y desaparece un HUECO falso. En reset no cambia nada (0,995).
- **Regla propuesta** (se añade detrás de cada cita): «el ratio compara solo las piezas T; de las V dice cuántas palabras se oyen, y no cuentan como fallo»
- **Qué código la aplica**: `montaje/comprobar_voz.py`.

### B5. `base/preferencias.md`, regla del vigilante (2026-11-17)

- **Hoy dice**: «cierra lo que lleve 10 min vivo sin gastar CPU (Remotion, esbuild, ffmpeg, un paso de `herramientas/` colgado) con todo lo que cuelga de él,»
- **Qué se ve ahora**: cerraba `comprobar_voz.py` mientras transcribía con la gráfica.
- **Regla propuesta** (sustituye a la cita): «cierra lo que lleve 10 min vivo sin gastar CPU ni trabajar en la gráfica (Remotion, esbuild, ffmpeg, un paso de `herramientas/` colgado) con todo lo que cuelga de él; `timeout` y las consolas que solo envuelven otra orden no cuentan;»
- **Qué código la aplica**: `en_grafica()` y `ENVOLTORIO` en `montaje/vigilante.py`.

### B6. `base/recursos.md`, § 3, técnica con `ffprobe`

- **Hoy dice**: «- Técnica con `ffprobe`: duración, resolución, fps, giro y **HDR o SDR**»
- **Qué se ve ahora**: 7 clips de DJI de casa dicen que están girados (−90 o −180) y están bien grabados.
- **Regla propuesta** (frase nueva al final de esa viñeta): «**El giro de los metadatos de DJI no es de fiar**: `paso0_preparar.py` lo comprueba con las caras y, si es falso, usa una copia sin recodificar (`trabajo/giro/`). Si avisa de «sin caras que lo confirmen», mira `trabajo/giro/hoja.jpg`; a mano, `GIROS = {"clip": True}` en `proyecto.py` (True = girado de verdad, False = falso). El de iPhone sí es bueno y no se toca.»
- **Qué código la aplica**: `montaje/giro.py` (nuevo), llamado desde `paso0_preparar.py`; `bruto()` en `comun.py`.

### B7. `SKILL.md`, § 2, paso 4, frases fuertes

- **Hoy dice**: «frases fuertes y zooms (`FUERTES`, `ENTRADAS`)»
- **Qué se ve ahora**: en casa, 9 de 14 frases fuertes se quedaban sin golpe y nadie avisaba.
- **Regla propuesta** (sustituye a la cita): «frases fuertes y zooms (`FUERTES`, `ENTRADAS`; `paso3_plan.py` dice cuáles se quedan SIN GOLPE y por qué: elige otra frase o dale el remate con un `GOLPE`)»
- **Qué código la aplica**: el aviso de `montaje/paso3_plan.py`.

## Parte C. Por decidir por Lucas

- **El título, mudo.** En casa v1 el título pasó 4 s sin voz, música ni efecto. `vlog.py` lo deja mudo a propósito: 0 de 9 refs llevan impacto ahí. No se cambia; ahora `paso5_audio.py` avisa y en `TITULO` se puede pedir `"snd"`. Decidir: ¿un golpe suave cuando no haya música?
- **Botones con faltas.** Sin tilde: 5, 6, 8, 9, 10, 11, 12, 13, 14 y 16. Decidir: ¿se rehacen, o se usan solo los que están bien escritos?
- **Los 16 `.mp3` mudos.** Ya no se usan. Decidir: ¿se borran de `estudio/public/botones/`?
