# La música se calla con la cara muda: texto para `CONTEXTO.md`, `preferencias.md`, `vlog.md` y `SKILL.md` (2026-12-26)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/dinamicos_cara-sin-musica.md`. **Sustituye a B2 de `para_redactar/sintesis_dinamicos.md`** y completa `vlog_golpe-reaccion.md`.

Alcance global, sin id G: funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `"musica"` en cada golpe de `REACCIONES` (`plan.py`) | no existía: la música seguía | `True` si no se dice nada; `False` la calla con la cara | quitar `"musica": False` |

**La regla antigua, en una frase**: el golpe a la cara que calla no tocaba la música; para callarla había que añadir un `HUECOS_MUSICA` y contar los segundos.

## 1. `base/refs/dinamicos/CONTEXTO.md`, «Lo que añade la segunda pasada» (texto de la parte A de `sintesis_dinamicos.md`)

- **Hoy dice**: «`HUECOS_MUSICA` y ventanas `{"seco": True}`.»
- **Qué se ve ahora**: 5 de 15 refs, 2 canales. En 10 caras mudas medidas en sus pistas separadas no queda música debajo; 5 veces cae en el propio corte (0–2 fotogramas) y 6 vuelve en el de salida:
  `IZlB9E1scL4` 16:08,34 · 16:20,72 · 20:59,09 · 24:26,36; `8cKZWMFUVaM` 17:34,35; `zViswHE1zTo` 1:35,40 · 9:07,02; `YZ2VBs_L-yQ` 0:32,75; `f7XyEQsj5ac` 2:00,33 · 14:16,07.
- **Regla propuesta** (sustituye a la cita): «`HUECOS_MUSICA`, ventanas `{"seco": True}` y, con la cara muda, `{"musica": False}` en `REACCIONES`.»
- **Qué código la aplica**: `paso3_plan.py` y `paso6_musica.py`.

## 2. `base/refs/dinamicos/estilos/vlog.md`, Dinamismo, «Cómo se pide» el golpe a la cara que calla (texto de `vlog_golpe-reaccion.md` § 1)

- **Hoy dice** (texto propuesto allí): «`"z"` llega a ×1,8. Nunca pegado a otro golpe ni en un momento serio.»
- **Qué se ve ahora**: lo de § 1. En nuestra prueba, con el sitio tranquilo se oyen 16 dB menos (casa-creadores 15:06,5); con todos gritando, 0,2 (16:14,6).
- **Regla propuesta** (se añade detrás, como otra viñeta del mismo grupo):

  «- **Que la música calle con ella**: `{"musica": False}`, de corte a corte. Para quien no contesta a una pregunta o se queda mirando.
    - Solo donde el sitio esté tranquilo: si hay gente gritando no se nota, y `paso6_musica.py` lo dice.
    - Alrededor de 1 s. Pasado 1,5 s sin voz ni música avisa, porque parece un fallo.
    - Tiene que haber música antes y después: si la ventana acaba ahí mismo, se alarga.
    - Si la música tiene que irse antes de la cara, `HUECOS_MUSICA`.»
- **Qué código la aplica**: `paso6_musica.py`.

## 3. `base/preferencias.md`, Audio, «Ningún plano sin voz se queda sin música»

- **Hoy dice**: «Pasaba en dos cambios de capítulo. (vídeo: 1311)»
- **Regla propuesta** (se añade detrás, en la misma viñeta): «Excepción, siempre pedida: la cara que calla con `{"musica": False}`, de alrededor de 1 s y con el sonido del sitio.»
- **Por qué**: sin decirlo, las dos reglas parecen contradecirse.
- **Qué código la aplica**: `paso6_musica.py`, que no rellena ese hueco.

## 4. `SKILL.md`, paso 4 (texto de `vlog_golpe-reaccion.md` § 4)

- **Hoy dice** (texto propuesto allí): «`REACCIONES`: golpe a la cara que calla, sin frase»
- **Regla propuesta** (sustituye a la cita): «`REACCIONES`: golpe a la cara que calla, sin frase; con `{"musica": False}`, también calla la música»
- **Qué código la aplica**: `paso3_plan.py` y `paso6_musica.py`.

## Por decidir (Lucas)

- **¿Cuántas por vídeo?** Las refs no dan una cuota: yakutia lo hace al menos 4 veces en 26 minutos. Yo pondría de 1 a 3, y solo si la cara tiene gracia sola.
- **¿Más de 1,5 s?** Rubén llega a 2–3 s de silencio. Yo me quedaría en 1,5 s, por lo que dijiste de los planos sin música, y haría más larga solo la mejor del vídeo.
