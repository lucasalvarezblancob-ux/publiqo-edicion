# Planos que no aportan: texto para las reglas (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en `_repaso/resultados/planos.md`.

- **Parte A**: el encargo del registro visual, con el campo nuevo `aporta`.
- **Parte B**: `base/preferencias.md`, «Planos de recurso (sobre la voz)».
- **Parte C**: `SKILL.md`.
- **Parte D**: por decidir por Lucas. No se pasa como regla.

Nada lleva id G: los avisos no cambian cómo sale un vídeo (`video.json`, idéntico antes y después). Las citas están al pie de la letra (solo cambian los saltos de línea). «Casa» es `casa-creadores` y «reset», `reset-dopamina`.

## Parte A. `plantilla/herramientas/montaje/ENCARGO_REGISTRO_VISUAL.md`

El archivo entero, ya con los tres cambios, está en el ordenador de Windows: `refs/repaso/banco/pruebas/planos/ENCARGO_REGISTRO_VISUAL.md`. Con él se hicieron los 73 registros de la prueba (71 de casa y 2 de reset).

### A1. Ejemplo JSON

- **Hoy dice**: «"sujeto": "el creador", "camara": "trípode", "recurso": 0, "dice": "presenta la tortuga rusa", "mirada": "camara", "nota": ""}»
- **Qué se ve ahora**: el registro puntúa si el plano es claro y estable, no qué enseña. La pista vacía de casa (0049, segundo 1) es estable y no cuenta nada.
- **Regla propuesta** (sustituye a la cita): «"sujeto": "el creador", "camara": "trípode", "recurso": 0, "aporta": "habla", "dice": "presenta la tortuga rusa", "mirada": "camara", "nota": ""}»
- **Qué código la aplica**: `planos_vacios.py` y `descartes.py` leen `aporta`. Los registros viejos, sin el campo, siguen valiendo.

### A2. Campo `aporta` (viñeta nueva, justo antes de la de `dice`)

- **Hoy dice**: nada.
- **Qué se ve ahora**: 13 de 15 vlogs no tienen ni un detalle sin nombrar (`NOTAS_vlog.md`, línea 62). Sus planos flojos fallan casi siempre por lo mismo, «ni la voz nombra lo que se ve ni pasa nada» (`4-VPvXju2qI`, 11 flojos de 129): bycalitos `B2tHR9sf0ms` 24:13.88 (dice chuletas, se ven huevos) y 20:47.16 (dice vidrieras, se ve techo liso); Luisito `7qGh-XHnuwI` 26:29.45 (camellos y dátiles que no salen); Rubén Holgado `D_qSXDLKocE` 5:30.96 (habla de la avispa y solo se ven hojas).
- **Regla propuesta** (nueva):

```
- `aporta`: qué se lleva quien ve ese trozo en un móvil, **sin sonido y sin haber visto lo de antes**. No es lo mismo que
  `recurso`: un plano puede estar quieto y bien encuadrado y no contar nada. Un solo valor.
  Primero, la criba. **Si en 1 s no se reconoce a nadie ni nada, es `nada`**: pared, suelo, techo o cielo; la cámara girando o
  borrosa; una espalda, un brazo o el pelo que tapan el cuadro; a oscuras; una cara cortada (con los ojos y la boca
  dentro, vale, y un primer plano exagerado a propósito también);
  un sitio donde tendría que pasar algo y la gente sale tan pequeña (menos de 1/5 del alto) que no se ve qué hace. Estar de
  espaldas no basta: un grupo que anda hacia un sitio o alguien que entra en una casa se entiende, y es `accion`.
  Si pasa la criba, lo que más pese:
  - `gracia`: pasa algo que haría reír a quien no estuvo allí (una caída, alguien que se cuela en el plano). Una risa es `reaccion`;
  - `accion`: alguien hace algo y sin oírlo sabrías decir qué (golpea la bola, salta, cocina, anda hacia la mesa, posa);
  - `reaccion`: una cara que se ríe, se sorprende o escucha a otro. Quieta, esperando a que corten, es `nada`;
  - `habla`: lo que hay que ver es a quien habla. Vale con SU voz, nunca como recurso encima de otra;
  - `dato`: una cosa concreta que se reconoce de un vistazo (un plato, un objeto, un animal, un cartel, una pantalla);
  - `sitio`: el lugar ocupa más cuadro que la gente y se sabe cuál es (la fachada entera, la piscina, la habitación).
  Si dudas entre dos, el que buscaría el montador; el otro, en `nota`. Si dentro de un tramo cambia lo que aporta, son dos tramos.
  En `sujeto` y `que`, llama a las cosas por el nombre que usaría quien habla («casa», «piscina», «mesa»): con esas palabras se
  comprueba si la voz nombra lo que se ve.
```

- **Qué código la aplica**: `juzgar()` y `nombra()` en `planos_vacios.py`.

### A3. `mejores_recursos`

- **Hoy dice**: «`mejores_recursos`: los mejores tramos para usar como plano de recurso, con inicio y final EXACTOS en los que el sujeto»
- **Regla propuesta** (sustituye a la cita): «`mejores_recursos`: los mejores tramos para usar como plano de recurso (nunca uno con `aporta: nada`), con inicio y final EXACTOS en los que el sujeto»
- **Qué código la aplica**: ninguno; es para quien hace el registro.

## Parte B. `base/preferencias.md`, «Planos de recurso (sobre la voz)»

### B1. Qué se comprueba antes de poner un recurso (regla nueva)

- **Hoy dice**: la regla del 2026-11-11, «Un recurso tiene que enseñar aquello de lo que se habla desde su primer fotograma.» Se queda; esta dice cómo se comprueba.
- **Qué se ve ahora**: los recursos que fallan en las refs fallan por una de dos cosas. **No enseñan lo que se dice**, en 4 vlogs de 3 canales: bycalitos `B2tHR9sf0ms` 24:13.88 y 20:47.16; Luisito `7qGh-XHnuwI` 26:29.45 y 32:00.55; Rubén Holgado `4-VPvXju2qI` 25:17.95 (dice «de pie» y se ve gente sentada) y `D_qSXDLKocE` 5:30.96. **Ya habían salido**, en 3 vlogs de 3 canales y 2 documentales: Rubén, el mismo 25:17.95; Nil `gFMeKTmc4Kg` 9:01.64 (repite 6:43.34); bycalitos 7:00.16 (la mesa); `rAUxjX23euE` desde 13:31 (9 de 10 planos) y `_wBlfJuC9SM` 20:34 (8 en 35 s). Cuando falta imagen, Plex pone una cara escuchando (`wB0DI4y5iv0`).
- **Regla propuesta** (nueva, detrás de la del 2026-11-11):

  «2026-12-25 — **Antes de poner un recurso, cuatro preguntas**, mirando ese trozo exacto con `tira.py` (no basta con la ficha):
  1. **¿Qué enseña en su primer segundo, sin sonido?** Si no se sabe decir, no vale (`aporta: nada`).
  2. **¿Es lo que se nombra en ese momento?** La cosa (`dato`) o alguien haciéndola (`accion`). Un `sitio`, solo si la voz lo nombra o se acaba de llegar a él.
  3. **¿Ha salido ya algo que se vea igual?** Otro segundo del mismo clip cuenta como repetido. En el cuerpo, una vez; el tráiler puede adelantar un plano del cuerpo.
  4. **¿Es mejor que la cara que tapa?** Si no enseña lo que se nombra, no se tapa.
  Se busca en este orden: lo que se nombra (`dato`, `accion`) → la cara de quien escucha (`reaccion`) → un plano bonito del sitio (`sitio`, nota 3). Nunca un `nada`, ni alguien hablando (`habla`) debajo de la voz de otro. Excepción: la imagen que lleva la contraria a la voz **a propósito**, como chiste (dice «no paraban con el móvil, yo no» y sale él con el móvil). Por qué: en casa-creadores v1 la revisión encontró un muro sobre «la casa principal», la pista vacía sobre «nos vamos a jugar a tenis» y la misma natación tres veces. (vídeo: casa-creadores)»

- **Qué código la aplica**: `planos_vacios.py` avisa de lo que se cuela (`RECURSO`, `NO NOMBRA`, `SE PARECE`). «Nunca `habla` debajo de otra voz» es criterio nuestro: ni lo mide nada ni lo han contado las fichas. La excepción del chiste sale de Alessio, `T6ECYggBsA4` 3:31.87 y 9:43.53 y `USAb2UK3RBQ` 11:35.90.

### B2. «Paredes»: cómo se comprueba

- **Hoy dice**: «Después de `paso3_plan.py`, **`planos_vacios.py`**: lista los planos principales sin cara que el registro visual describe así, con lo que se dice encima, y hace `trabajo/vacios.jpg`. Cada uno se decide mirando la hoja:»
- **Qué se ve ahora**: se saltaba todos los recursos y daba por bueno lo que tuviera una cara, aunque fuera borrosa. En el montaje de prueba con los fallos de la v1, de los seis casos solo cazaba el barrido.
- **Regla propuesta** (sustituye a la cita): «Después de `paso3_plan.py`, **`planos_vacios.py`**: revisa los planos principales **y los recursos**, con lo que se dice encima, y hace `trabajo/vacios.jpg` (`--sin-hoja`: solo la lista, en segundos, para repasar después de corregir). Avisa de `NADA` (no se ve nada mientras suena la voz), `SOBRA` (la cara se va antes del corte o tarda en llegar: se recorta), `RECURSO` (no enseña nada, o es flojo), `NO NOMBRA` (un sitio del que no se habla), `SE PARECE` (la misma imagen otra vez) y `SIN MIRAR` (clips sin registro visual). Uno de cada cuatro avisos es falso: se decide mirando la hoja:»
- **Qué código la aplica**: `montaje/planos_vacios.py`.

### B3. «Paredes»: qué se pone si no hay imagen de lo que se dice

- **Hoy dice**: «si no hay nada de eso, un plano bonito del sitio;»
- **Qué se ve ahora**: Plex tiene 126 planos de gente escuchando en un solo vídeo y los usa cuando falta imagen (`wB0DI4y5iv0`; `NOTAS_vlog.md`, líneas 72 y 110). Bycalitos, «si no se tiene, se vuelve a la cara» (`B2tHR9sf0ms`). Los sitios bonitos los dejan para cuando nadie habla, con la música arriba (bycalitos y `gFMeKTmc4Kg`).
- **Regla propuesta** (sustituye a la cita): «si no hay nada de eso, la cara de quien escucha o un plano bonito del sitio;»
- **Qué código la aplica**: ninguno. `NO NOMBRA` no avisa de un sitio con nota 3.

### B4. «Paredes»: lo que se deja a propósito

- **Hoy dice**: «Lo que se deje a propósito (él trabajando de espaldas: hay acción) se apunta en `VACIOS_OK` de `plan.py`.»
- **Qué se ve ahora**: en casa, 6 de los avisos caen en el recorrido por la casa, donde enseñar un pasillo es el tema. Y si se añade algo al principio del montaje, el minuto apuntado deja de valer.
- **Regla propuesta** (sustituye a la cita): «Lo que se deje a propósito (él trabajando de espaldas: hay acción; algo gracioso; enseñar la casa) se apunta en `VACIOS_OK` de `plan.py`, **siempre con su motivo** (sin motivo no cuenta): por minuto, `{"4:34": "por qué"}`; por trozo de bruto, `{(clip, segundo): "por qué"}`, que aguanta aunque cambie el montaje; o de un ancla a otra, `{("@tour", "@tour_fin"): "enseña la casa"}`, cuando el sitio es el tema. Ni así vale un plano a oscuras, borroso o con la cámara pegada al cuerpo.»
- **Qué código la aplica**: `VACIOS_OK` en `planos_vacios.py`; la línea ya está en `plantilla_video/plan.py`.

### B5. «Ningún trozo de bruto sale dos veces» (2026-11-17)

- **Hoy dice**: «lo repetido a propósito va en `REPETIR_OK`. El tráiler puede repetir planos del cuerpo (sale de él), pero no repetirse a sí mismo.»
- **Qué se ve ahora**: `paso3_plan.py` solo ve el mismo trozo. En casa v1 la natación salía en los segundos 84, 113 y 120 del mismo clip y parecía el mismo plano. Alessio no repite ningún plano en el cuerpo (`USAb2UK3RBQ`).
- **Regla propuesta** (se añade detrás de la cita): «**Otro segundo del mismo clip que se vea igual también es repetirlo**: `planos_vacios.py` lo dice como `SE PARECE` si sale dos veces en el cuerpo, dos en el tráiler o tres en total.»
- **Qué código la aplica**: `PARECIDO` y `PARECIDO_MISMO` en `planos_vacios.py`. Respeta `REPETIR_OK` y `REPETIR_CLIP_OK` (documental).

### B6. «Se eligen de `mejores_recursos` del registro»

- **Hoy dice**: «Se eligen de `mejores_recursos` del registro, **se miran** (`tira.py`)»
- **Regla propuesta** (sustituye a la cita): «Se eligen de `mejores_recursos` del registro por lo que aportan (`aporta`, las cuatro preguntas de arriba), **se miran** (`tira.py`)»
- **Qué código la aplica**: en cada recurso marcado, `planos_vacios.py` propone hasta tres `mejores_recursos` sin usar que nombran lo que se está diciendo.

## Parte C. `SKILL.md`, § 2

- **Hoy dice**: «`planos_vacios.py` → planos principales sin cara sobre pared, techo, barrido o la cámara pegada al cuerpo, con lo que se dice encima (`trabajo/vacios.jpg`): cada uno fuera del EDL, tapado con un recurso de lo que se habla o apuntado en `VACIOS_OK` (preferencias → Paredes).»
- **Regla propuesta** (sustituye a la cita): «`planos_vacios.py` → planos y recursos que no aportan (pared, barrido, cara que se va antes del corte, un sitio que no se nombra) y los que parecen repetidos, con lo que se dice encima (`trabajo/vacios.jpg`; `--sin-hoja`, solo la lista): cada uno se quita, se recorta, se tapa con un recurso de lo que se habla o se apunta en `VACIOS_OK` con su motivo (preferencias → Paredes). `SIN MIRAR` = falta el registro visual de ese clip.»
- **Qué código la aplica**: `montaje/planos_vacios.py`.
- **De paso**, sin tocar texto: `descartes.py` saca ahora lo gracioso que no se ha usado aunque tenga nota baja, y ya no saca lo que no aporta nada.

## Parte D. Por decidir por Lucas

- **Un latigazo de pared en la v2**, en 16:45: unos 0,3 s al acabar el plano de la mesa. La herramienta no lo ve por corto. Decidir: ¿se corrige si se vuelve a sacar el vídeo?
- **La natación de la v2 de Casa de creadores.** Sale en 3:15 y en 20:38, del mismo clip y casi igual. La v2 la cambió para que no se repitiera y a la vista sigue pareciendo la misma. Decidir: ¿se cambia la de 20:38?
- **La habitación y el baño del recorrido** (1:05 y 1:10–1:18): se ven casi negros. Decidir: ¿se aclaran, se tapan o se acortan?
- **Alguien callado mirando a cámara.** El registro lo da como `nada`, pero nadie ha fijado cuántos segundos se aguantan. Los agentes que hicieron la prueba proponen 3. Decidir: ¿3 segundos?
