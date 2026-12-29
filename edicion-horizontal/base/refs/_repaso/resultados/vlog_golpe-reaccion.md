# golpe-reaccion — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
La cámara ya puede saltar de golpe a la cara de quien escucha, se ríe o se queda callado, y volver, aunque en ese momento nadie diga nada. Antes solo podía con quien hablaba.
Mira `antes_1_piscina.mp4` y `despues_1_piscina.mp4` (6,5 s, con su voz): un amigo se lo piensa en el borde mientras le gritan «¡dale, dale!», y ahora se le ve la cara.

## Qué se ha cambiado y dónde
En `plantilla/herramientas/montaje/`:
- `paso3_plan.py`: `REACCIONES = [(ancla, segundos, {"cx": …, "cy": …, "z": …})]`. Lo que va entre llaves es opcional.
  - Salta por corte a esa cara, a escala fija, y vuelve por corte a ×1,0. Sirve sobre cualquier plano principal, también en una pieza `V`.
  - ×1,65 si no se dice otra cosa (`Z_FUERTE`); ×1,8 como mucho. Contiene la cara todo el rato, con la misma regla que los demás golpes.
  - Con una sola cara, la encuentra. Con varias, dice dónde está cada una y se copia el punto.
  - Al final dice cuántas han quedado puestas y, de las que no, por qué.
- `plantilla_video/plan.py`: dos líneas que lo explican.

**Distinto de lo que pedía la mejora:**
- **No adivina quién calla.** El programa no sabe quién habla; elegir la cara más grande «que no hable» habría sido a suerte.
- **La escala de serie es ×1,65, no ×1,8**: `preferencias.md` dice «×1,6–1,7 solo en golpes cortos». Con ×1,8 hay que pedirlo.
- **El aviso de poca calidad salta por debajo de 720 líneas, no de 1.080.** Con 1.080 saltaba en 2 de los 4 golpes de la prueba, y los dos se ven limpios.
- `dinamica.py` no se toca: bastaba con usar lo que ya tenía.

El texto de la regla está en `para_redactar/vlog_golpe-reaccion.md` y sustituye a B1 de `sintesis_vlog.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 10–11 de 15 refs, 6 canales. He comprobado en sus fichas los siete casos que cita la mejora (no he vuelto a ver los vídeos): `U55U4bwly0M` 0:59,88 y 2:08,06 · `wB0DI4y5iv0` 1:39,60 · `D_qSXDLKocE` 1:49, 7:10 y 8:55 · `4-VPvXju2qI` 7:38,29 · `269pfqKCG6E` 10:01,27 · `USAb2UK3RBQ` 1:35 · `7qGh-XHnuwI` 19:13,58.

**2. Sale mejor: sí**, con sus brutos de `casa-creadores`, visto a 1080p y en fotogramas seguidos:

| | Minuto | Antes | Ahora |
|---|---|---|---|
| 1. Un amigo en el borde (pieza `V`, varias caras) | 16:14,6 | 12,5 s seguidos sin un corte; él, pequeño | ×1,8 durante 1,2 s: se le ve pensárselo. **La mejor** |
| 2. El entrenador se tapa la boca (pieza `V`, varias caras) | 3:48,7 | plano de los dos | ×1,65 durante 1,4 s. Mejora menos: Lucas queda cortado por el borde un momento |
| 3. Lucas escucha en el agua (pieza `T`, una cara) | 6:14,7 | ×1,15 | ×1,65 durante 1,2 s; se le ve atender |
| 4. Un amigo escucha la pregunta (pieza `T`) | 13:35,2 | ×1,0 | ×1,515 durante 0,9 s; al final el pelo roza el borde de arriba |

Medido en los vídeos acabados, fotograma a fotograma:

| | Entra y sale en | Cara vista | Se mueve el encuadre |
|---|---|---|---|
| 1 | 1 fotograma | 36 de 36 | 0,63 px de 1.280 |
| 2 | 1 fotograma | 41 de 41 | 1,11 px |
| 3 | 1 fotograma | 36 de 36 | 0,75 px |
| 4 | 1 fotograma | 27 de 27 | 0,51 px |

Lo que se mueve el encuadre incluye el error de medida: por construcción está fijo. No tiembla.

**3. No contradice nada: sí.**
- «Un punch-in contiene la cara durante TODO el plano» y «sin cara, sin cortes de escala» (`preferencias.md`): se cumplen. Si la cara no cabe, no se pone y lo dice.
- Entre dos golpes se vuelve a ×1,0 (G002): si va pegada a otro, no se pone.
- Motion: con el presentador en tarjeta o en pantalla partida, no actúa.

**4. Se deshace: sí.** Se quita de `REACCIONES` y sale lo de antes. Con la lista vacía, plan, gráficos y salida de `casa-creadores` y `reset-dopamina` son idénticos, byte a byte, a los de antes de tocar nada. Para quitar el código: `git checkout -- plantilla/herramientas/montaje/paso3_plan.py plantilla/herramientas/montaje/plantilla_video/plan.py`.

## Avisos falsos
- Sin reacciones no sale ninguno.
- Pocas líneas: 0 con los 81 brutos de `casa-creadores` (el peor caso deja 840). Con el límite de 1.080, a ×1,65 habría saltado con los 24 que están en 2,7K.
- «No se le sigue la cara»: solo salió con puntos que puse mal a propósito o a ojo.

## Otras comprobaciones
- 23 peticiones entre los dos vídeos: encima de un golpe, pegada a otro, tapada por un recurso, sobre un vaivén, sobre un rótulo con seguimiento, a mitad de un corte de escala, al final del plano, al abrir capítulo, sin cara, dos en la misma toma, con más escala de la permitida, fuera del vídeo… Todas hacen lo esperado o dicen el motivo.
- `ver.py` enseña lo mismo que el render (0,8 px de diferencia sobre 1.920).
- **Tiempo**: la primera vez, cada golpe tarda de 5 a 30 s en leer el bruto 4K. Se guarda en `trabajo/reacciones.json`, y después `paso3` tarda lo mismo que sin ellas (17 s frente a 16).

## Dudas
- **No oigo quién habla.** En la 2 suena «un par de tips importantes»; por la imagen lo dice Lucas, pero no lo puedo asegurar.
- No se ha probado cuántas aguanta un vídeo entero: solo cuatro, sueltas.
- Las refs llegan a ×3–4 porque graban con margen. Aquí el tope es ×1,8; subirlo lo decide Lucas.
- Encontrado de paso y **sin tocar**: si un recurso parte un plano que lleva vaivén, el trozo de después podría repetir el vaivén. Lo he visto leyendo el código, no en un vídeo.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\golpe-reaccion\`: los ocho clips (`antes_N_…` y `despues_N_…`), las hojas `h_1` a `h_4` (arriba antes, abajo después), `h_fotogramas_seguidos.jpg`, los planes de antes y después, y `programas\`.
- `out\golpe-reaccion`: el proyecto de la prueba (625 MB). Se puede borrar, con `estudio\src\videos\golpe-reaccion`.
