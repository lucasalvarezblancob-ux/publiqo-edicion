# partida-vacia-antes — resultado (2026-12-24)

**Veredicto: SE QUEDA.**

El intento 1 hizo el cambio, pero guardó este archivo con otro nombre (`partida-vacia-antes.md`) y el sistema no lo encontró. El intento 2 lo ha
renombrado, ha repetido las pruebas principales y ha corregido un fallo pequeño. Al final se dice qué se ha repetido y qué no.

## Para Lucas, en dos líneas
En Reset de dopamina, en el 0:42, al volver tú a pantalla completa pasabas por encima de los iconos encendidos y los cortabas por la mitad.
Ahora los iconos se apagan justo antes de que llegues, y tú creces sobre el fondo limpio.

## Qué se ha cambiado y dónde
- `plantilla/herramientas/montaje/motion_plan.py`: calcula en qué fotograma su tarjeta, al volver, entra en la zona del gráfico (`_pisa()`). Las piezas y el panel acaban ahí y se apagan en los 7 fotogramas de antes. Vale para `partida` y para `tarjeta` con `"vuelta": "crece"`.
- `plantilla/estudio/src/comun/Motion.tsx`: pinta ese apagado (opacidad y desenfoque) igual en cualquier pieza y en el panel.
- `base/refs/estudio/estilos/motion.py`: `MOTION_TRANS = {"vacia": 7}`. En el código, el valor de serie es 0, lo de antes.
- **Nuevo**: `partida` admite `"vuelta": "corte"`, que vuelve en seco con las piezas puestas.
- **Corregido en el intento 2** (`motion_plan.py`): en `tarjeta` con `"vuelta": "crece"`, una pieza que entraba en los últimos fotogramas del bloque quedaba con el final antes que el principio (p. ej. 478–473) y no salía. Ahora dura al menos 1 fotograma, y el aviso de abajo lo dice.
- **Aviso nuevo** en `paso3_plan.py`: lo último que entra se ve menos de 1 s antes de apagarse (0,5 s en palabra a palabra).

El texto de la regla está en `para_redactar/motion_partida-vacia-antes.md` y sustituye a B1 y B2 de `sintesis_motion.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 5 refs de 3 canales, miradas a 1 fotograma. Las tres que vacían del todo antes de que él ocupe el sitio son `CCUS`, `eSKt` y `_cL6` (2 canales): con esas ya se cumple.

| Ref | Canal | Qué hace |
|---|---|---|
| `CCUSpJkAfgU` 5:31,53 | Matt Penny | Quita el gráfico de un fotograma al siguiente, **sin fundido**, y crece 13 f sobre el lienzo vacío. Es el caso más parecido al nuestro; el fundido de 7 f sale de Adrián |
| `0uNJM6IGacI` 7:55,4 y 9:27,2 | Aleix Treso | Rótulo, recuadro y subtítulo se apagan antes de que él crezca. **La captura se queda** y él la pisa, desenfocada: respalda solo a medias |
| `eSKtElOffVU` 22:10,2 y 24:01,0 | Adrián Sáenz | El dibujo se desenfoca en 7–10 f y después aparece él |
| `_cL6dYjz5H0` 17:05,6 | Adrián Sáenz | El medidor se funde en 10 f y quedan 5 f limpios antes del corte |
| `DBdC5Y5vNuo` 0:14,4 | Adrián Sáenz | La tarjeta se desenfoca mientras se mueve la cámara: a la vez, no antes |

Dos citas de la mejora no eran exactas: `_cL6` 16:57,44 es el principio de esa escena, no el final; y `0uNJ` 7:55,7 no vacía el panel, solo sus letras. El respaldo aguanta sin ellas gracias a `CCUS`, que la mejora no citaba.

**2. Sale mejor: sí**, con el bloque de `reset-dopamina`, a tamaño real y a 1 fotograma:

| | Antes | Ahora |
|---|---|---|
| Fotogramas con una pieza o el panel cortados por la tarjeta | 13 (0:41,93–0:42,33) | 0 |
| Fotogramas sin gráfico antes de que él entre en la zona | – | 0 |
| Tiempo del tercer icono encendido | 2,5 s hasta que lo pisa | 2,2 s hasta que empieza a apagarse |

La mejora pedía «como mucho 3 f sin nada en la zona». Antes de que él entre son 0. Mientras él cruza, el fondo se ve vacío unos 12 fotogramas, cada vez más pequeño, como en Matt Penny. Su lado de la imagen no cambia.

**3. No contradice nada: sí.** Lucas aprobó la v2 entera el 2026-12-09, con esta vuelta dentro, pero nunca habló de ella. La frase «el presentador las tapa al volver» salió de medir una referencia, no de él. Su cara sigue junto al gráfico, que es lo que pidió.

**4. Se deshace: sí.** Con `vacia` a 0, puesto en el `ajustes.py` del creador:
- `capas.json` y `video.json` salen idénticos byte a byte;
- los fotogramas 1254 y 1261, con el código viejo y el nuevo, dan el mismo PNG.

## Otras comprobaciones
- `"vuelta": "corte"`, `"vuelta": "crece"` y una captura dentro de la partida: renderizados y mirados, sin nada cortado. Los tres con el plan del banco cambiado a propósito y ya devuelto.
- `_pisa()` con 7 cajas (los dos lados, reparto a la mitad, tarjeta baja) a 25, 30 y 60 fps: siempre cabe el apagado.
- El aviso: 0 falsos en `reset-dopamina` y en `motion-banco`; salta al acortar el bloque 1,6 s.
- `timing_textos.py`: 61 textos, 0 avisos. `tsc`: sin errores.
- `casa-creadores`: plan idéntico al que dejó la unidad `fallos`.

## Qué se ha repetido en el intento 2 y qué no
- **Repetido**, con el código ya corregido:
  - `reset-dopamina` con `vacia` a 7 y a 0: planes idénticos byte a byte a los guardados, así que los clips siguen valiendo.
  - Clip DESHECHO frente a ANTES: 48,0 dB de media y 46,9 de mínimo (lo mismo, salvo la compresión del vídeo).
  - `casa-creadores`: idéntico byte a byte a lo que dejó `fallos`. Las 37 diferencias con `banco/antes/` son de aquella unidad.
  - Tipos del proyecto entero (`tsc --skipLibCheck`): sin errores. `timing_textos.py`: 61 textos, 0 avisos.
  - 6 bloques montados a mano a 25, 30 y 60 fps, con `vacia` a 0 y a 7: 3 casos mal antes de corregir, 0 después.
  - Mirado otra vez: las tiras de antes, ahora, corte y crece; dos fotogramas a tamaño real; y `CCUS` 5:31, `0uNJ` 7:55, `eSKt` 22:10 y `_cL6` 17:05.
- **No repetido** (viene del intento 1): los avisos en `motion-banco`, `_pisa()` con 7 cajas, los PNG sueltos, la prueba con captura, y las refs `DBdC`, `0uNJ` 9:27 y `eSKt` 24:01.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/partida-vacia-antes/`:
- **`antes_y_ahora.mp4`**: arriba antes, abajo ahora; a velocidad normal y luego a cámara lenta. Es el que hay que ver.
- `izquierda_ANTES_derecha_AHORA.jpg`; a 1 fotograma, `tira_ANTES.jpg` y `tira_AHORA.jpg`.
- Clips sueltos: `ANTES_0.41-0.43.mp4`, `AHORA_0.41.5-0.42.5.mp4`, `DESHECHO_0.41.67-0.42.1.mp4`.
- Las otras vueltas: `VUELTA_CORTE_0.41.43.mp4`, `TARJETA_CRECE_2.01.67.mp4` y `CAPTURA_0.41.67.mp4`, con sus tiras.
- Planes: `plan_antes/`, `plan_con_valor_de_antes/` y `plan_despues/`.

## Cómo se deshace
- Para un creador: `MOTION_TRANS = {"vacia": 0}` en su `ajustes.py`. Para todos: lo mismo en `estilos/motion.py`.
- Entero: `git checkout -- <los tres archivos>`.

## Dudas y lo que falta
- Solo hay **una** partida en un vídeo entregado de Lucas; la otra está en `motion-banco`, que es de prueba. El resto son montadas.
- Si otro bloque empieza justo mientras él vuelve, el panel puede empezar a apagarse unos fotogramas y sus piezas no. Es raro y no se ha tocado.
- No se ha probado una escena 3D dentro de una partida (paso3 ya la desaconseja) ni el render completo.
- **Por decidir**: dejar las capturas puestas y desenfocadas mientras él las tapa, como Aleix, o empujar el panel con su tarjeta, como Adrián. Cada una es de un solo canal: no se ha hecho.
