# diagrama-sin-rayas — resultado (2026-12-24)

**Veredicto: SE QUEDA.** Pasa los cuatro filtros. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
En el esquema de «Haz este reset → Observa cómo te sientes → …» ya no salen rayas sueltas antes que las cajas: cada raya aparece con su caja.
Además, las cajas son más grandes y van siempre en el centro. Antes la primera salía arrinconada a la izquierda.

## Qué se ha cambiado y dónde
- `plantilla/estudio/src/comun/Motion.tsx` → `DiagramaCadena` (nuevo):
  - No hay pista gris. Cada raya se traza en 8 fotogramas desde que entra la caja a la que llega.
  - Lo que hay va centrado. En los 23 fotogramas anteriores a cada caja, el grupo se aparta y encoge para hacerle sitio.
  - Cajas iguales de alto, con la letra más grande que quepa.
  - En una zona estrecha (`tarjeta`, `partida`) o con cinco cajas, van en columna.
  - `Diagrama`, el de antes, sigue igual.
- `plantilla/herramientas/montaje/motion_plan.py`:
  - `MOTION_DIAGRAMA_PISTA` para todos los diagramas y `"pista"` para uno solo.
  - Si el diagrama abre su bloque, la primera caja ya está puesta en el corte (antes, 3 fotogramas de lienzo vacío).
- `base/refs/estudio/estilos/motion.py`: `MOTION_DIAGRAMA_PISTA = False`. En el código, el valor de serie es `True`, lo de antes.

El texto de la regla está en `para_redactar/motion_diagrama-sin-rayas.md` y sustituye a B8 de `sintesis_motion.md`.

**Distinto de lo que pedía la mejora:**
- Las cajas llegan al 0,32 del ancho con una o dos en pantalla, no a 0,27. Con 0,27 y dos cajas, la ocupación era del 7 % y la propia mejora pide ≥ 10 %.
- La columna no estaba. Hacía falta: el diagrama de antes mide lo mismo en cualquier zona, y en un bloque `tarjeta` tres cajas ocupaban el 76 % del ancho donde solo hay libre un 56 %.

## Los cuatro filtros

**1. Respaldo: sí.** 3 refs de 2 canales para la raya, y 2 de 2 canales para que el grupo se aparte. Vueltas a mirar en el vídeo original.

| Ref | Canal | Qué hace |
|---|---|---|
| `DBdC5Y5vNuo` 1:07,5 | Adrián Sáenz | Los dos iconos puestos; la raya nace en medio y crece |
| `eSKtElOffVU` 23:32 | Adrián Sáenz | El grupo se aparta en 19 f (a 25 fps) y encoge ×0,95; ya quieto, entran a la vez la caja y su raya, en 3 f |
| `eqPQc0Y5HKE` 12:16 | Nate Gentile | Procesador, programa y, ≈0,5 s después, la línea. No estaba citada en la mejora |
| `4FyQ-_3jDh4` 1:20,4 | camposgym | El primer círculo se aparta; la raya sale de él y el segundo nace en su punta, 10 f después |

`4FyQ` respalda que el grupo se aparte, pero no que la raya espere a la caja: ahí va 10 fotogramas por delante. `_cL6dYjz5H0` 21:39, que la
mejora también cita, es otra cosa: siete nodos puestos desde el principio. El respaldo aguanta sin las dos.

**2. El después es mejor: sí.** `reset-dopamina` 2:48,1–2:53,4 (160 fotogramas a 1920×1080, medidos uno a uno en los dos clips y mirados en movimiento).

| | Antes | Ahora |
|---|---|---|
| Fotogramas con una raya sin caja a algún lado | 91 | 0 (ver nota) |
| Casillas ocupadas con una / dos / tres cajas | 5 / 6 / 12 % | 4 / 13 / 15 % |
| Fotogramas con menos del 10 % ocupado | 91 | 48 (37 de ellos, con una sola caja) |
| Fotogramas sin nada que leer | 8 | 0 |
| Margen a izquierda y derecha con una caja | 14 y 68 % | 35 y 37 % |
| Margen a izquierda y derecha con dos cajas | 14 y 41 % | 17 y 17 % |
| Altura de la mayúscula | 3,0 % | 4,7 % con una o dos cajas, ≈3,6 % con tres |

- Nota: el medidor marca 2 fotogramas de AHORA (157 y 158). Mirados, son falsos: es la letra desenfocada del corte de salida, con las tres cajas puestas.
- Los márgenes son hasta la letra, no hasta la caja. Los de ANTES con una y dos cajas salen de la prueba sin montar: en el clip, el medidor toma la raya gris por letra.
- En movimiento: quieto no se mueve nada (0,00 px) y, cuando el grupo encoge, la letra no da saltitos en vertical (0,2 px como mucho).
- `AHORA_diagrama.mp4` se montó justo antes del último retoque: un giro contrario de 0,035° en la raya, que le quita un escalón de 1 px. Ese
  retoque está mirado en 10 fotogramas sueltos a tamaño real, en fila y en columna, pero no en el clip.

**3. No contradice nada: sí.** Lucas aprobó `reset-dopamina` v2 con este diagrama dentro, pero ni sus preferencias ni el registro dicen nada de él.
Siguen igual su letra, su color, el fondo, los textos y la palabra en la que entra cada caja. Parece chocar con `lista-huecos` («nada se recoloca»), y no choca: las
listas anuncian cuántas cosas vienen; en una cadena, cada paso sale del anterior, y así lo hacen las refs.

**4. Se deshace: sí.** Con `MOTION_DIAGRAMA_PISTA = True` en el `ajustes.py` del creador:
- `capas.json`, `video.json` y la salida de `paso3` salen idénticos byte a byte a los de antes del cambio;
- 8 fotogramas del diagrama, con el código viejo y el nuevo: 8 de 8 idénticos.

## Otras comprobaciones
- Qué cambia en el plan de `reset-dopamina`: el diagrama y nada más (61 piezas). `casa-creadores`: idéntico byte a byte.
- Doce casos montados a mano y mirados (`otros_casos.jpg`): de 1 a 5 cajas, bloques `tarjeta` y `partida` (con las dos anchuras), temas claro y gris,
  acento oscuro, la letra de serie, palabras largas y sobre el presentador. Nada se sale ni se pisa.
- `timing_textos.py`: 61 textos, 0 avisos. No se ha añadido ningún aviso nuevo.
- `tsc`: sin errores. Los cuatro estilos cargan.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/motion_diagrama-sin-rayas/`:
- **`antes_y_ahora.mp4`**: arriba antes, abajo ahora, con su voz (6 s). Es el que hay que ver.
- `arriba_ANTES_abajo_AHORA.jpg`: seis momentos de ese vídeo.
- Clips sueltos: `ANTES_diagrama.mp4` (cortado del vídeo entregado) y `AHORA_diagrama.mp4` (montaje completo del banco).
- `otros_casos.jpg`.
- Planes: `plan_antes/`, `plan_con_valor_de_antes/` y `plan_despues/`. El medidor: `mide.py`, con sus salidas en `medidas_ANTES.txt` y `medidas_AHORA.txt`.

## Cómo se deshace
- Para un diagrama: `"pista": True` en la pieza. Para un creador: `MOTION_DIAGRAMA_PISTA = True` en su `ajustes.py`. Para todos: lo mismo en `estilos/motion.py`.
- Entero: `git checkout -- <los tres archivos>`.

## Dudas y lo que falta
- **Encoge más que en las refs**: al entrar la tercera caja el grupo pasa a ×0,77; en Adrián, a ×0,95. Es a propósito, para que con una o dos cajas no se vea vacío. Si a Lucas
  le parece mucho, se baja `esc` en `CADENA` (1,3 → 1,1), pero entonces con dos cajas se vuelve a quedar por debajo del 10 %.
- **Con una sola caja la pantalla sigue bastante vacía** (1,2 s en este vídeo): una caja con tres palabras no da para más. Lo arreglaría un icono dentro, que está en «Por decidir».
- Sobre el presentador, sin bloque, las cajas son casi transparentes. Ya pasaba antes y no se ha tocado: el diagrama está pensado para ir en un bloque.
- **Para quien revise los capítulos**: el giro de 0,01° que `CapituloLleno` usa para que la letra no vaya a saltitos aquí no hacía nada, y hubo que subirlo a 0,035°. Allí se midió y funcionaba; no se ha tocado.
- El diagrama sigue sin ningún sonido, como antes. Claude no oye.
- No se ha probado en `motion-banco` ni en un render completo.
