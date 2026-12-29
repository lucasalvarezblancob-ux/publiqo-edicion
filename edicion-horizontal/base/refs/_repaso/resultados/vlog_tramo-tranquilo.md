# tramo-tranquilo — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
En los momentos serios (un discurso, una despedida) la cámara ya puede dejar de acercarse y alejarse: se marca el trozo y va quieto entero.
Mira `antes_1_discurso.mp4` y `despues_1_discurso.mp4` (18 s, con su voz): el discurso de la cena tenía seis saltos de zoom y ahora no tiene ninguno.

## Qué se ha cambiado y dónde
En `plantilla/herramientas/montaje/`:
- `paso3_plan.py`: `TRANQUILO = [(ancla de inicio, ancla de fin)]`. Dentro del tramo:
  - quien habla va a ×1,0, sin cortes de escala, sin zoom al abrir capítulo y sin la deriva de motion;
  - lo que se pida ahí (frase fuerte, reacción, vaivén, entrada animada, zoom al remate, detalle) se quita y se dice en la salida;
  - la cifra junto a la cara (`DATOS`) se queda, abajo al centro y sin acercarse, y se avisa;
  - un recurso largo no hace su corte de escala. El que lleva su zoom escrito en `BROLL` lo conserva.
  - Al final dice cuánto dura el tramo y cuántos cortes quedan a la vista.
- `plantilla_video/plan.py`: una línea que lo explica.

**Distinto de lo que pedía la mejora:**
- **No usa el «fijo» de motion.** Ese no gasta turno en el reparto de escalas, así que habría cambiado los planos de después del tramo. Se quita el zoom con las escalas ya repartidas, y fuera sale lo mismo.
- **El tramo se estira hasta el corte más cercano** (0,8 s como mucho). Con la primera versión, un tramo que acababa a mitad de plano dejaba un trocito suelto de 18 fotogramas; ampliado, se habría visto como un parpadeo.
- `dinamica.py` no se toca.

El texto de la regla está en `para_redactar/vlog_tramo-tranquilo.md` y sustituye a A24 y B3 de `sintesis_vlog.md`.

## Los cuatro filtros

**1. Respaldo: sí, 3 refs claras de 3 canales.** Comprobado en sus fichas; no he vuelto a ver los vídeos.
- Claras: `U55U4bwly0M` 14:48,52–20:46,55 · `D_qSXDLKocE` de 8:57 al final · `7qGh-XHnuwI` 25:31,52–26:21,35.
- Más flojas de lo que decía la mejora: en `1nMiJwTiXcg` explica un sitio, no cuenta nada serio; en `4-VPvXju2qI` es un plano de 4,7 s del barco, sin nadie hablando.
- En `U55U4bwly0M` no hay golpes sobre él, pero sí dos sobre sus amigos.

**2. Sale mejor: sí**, con sus brutos de `casa-creadores`, visto a 1080p y en fotogramas seguidos:

| | Minuto | Cambios de escala, antes → ahora | Qué se ve |
|---|---|---|---|
| 1. Discurso de la cena | 10:16,8–10:38,4 | 6 → 0 | **La buena.** Quien graba se va acercando a la mesa, y los saltos lo cortaban a cada rato. Ahora se ve entero |
| 2. «Se acaba esta aventura» | 19:50,7–20:03,2 | 2 → 0 | Se nota poco: es un comentario ligero, y el plano más cerrado de antes tampoco molestaba |

Medido en los vídeos acabados, fotograma a fotograma:
- Saltos de escala: en el 1, de 6 a 0. En el 2, el clip empieza ya dentro del primer plano ampliado, así que ahí se ve uno, y ahora ninguno.
- En los puntos donde antes había un salto y no hay corte del bruto, ahora no se nota nada.
- Donde el antes ya iba a ×1,0, la imagen es la misma (46–49 dB).
- Los dos cortes seguidos del final del discurso (10:34,8 y 10:36,0) quedan a la vista. Mirados cada 4 fotogramas: él casi no se mueve de sitio; lo que salta es la gente de delante.

**3. No contradice nada: sí.** «Dinamismo con juego de escala» (2026-11-11) sigue mandando en todo lo demás: esto solo actúa donde se marca. Va con «quitar la música en el momento serio», que ya estaba.

**4. Se deshace: sí.** Se quita `TRANQUILO` y sale lo de antes. Con la lista vacía, plan, gráficos y salida de `casa-creadores` y `reset-dopamina` son idénticos, byte a byte, a los de antes de tocar nada. Para quitar el código: `git checkout -- plantilla/herramientas/montaje/paso3_plan.py plantilla/herramientas/montaje/plantilla_video/plan.py`.

## Avisos falsos
Ninguno: sin `TRANQUILO` no sale una línea nueva, y con él solo se dice lo que se ha quitado y el resumen.

## Otras comprobaciones
- 10 tramos distintos en `casa-creadores`, cada plan comparado con el de antes, los 41.944 fotogramas uno a uno: todo lo que se puede pedir metido dentro, principio y final a mitad de plano, un capítulo que se abre dentro, dos tramos pegados, una cifra, el vídeo entero (158 cambios de escala → 0)…
  - Dentro no queda ningún zoom, y fuera no cambia ni un fotograma, salvo donde la prueba pedía además una reacción.
  - Una reacción que empieza antes y se metería en el tramo acaba donde empieza lo serio.
  - Con las dos anclas al revés, se para y lo dice.
- **Motion** (`reset-dopamina`): también quita la deriva. Dos rótulos se ensanchan un poco, porque se ajustan al hueco que deja la cara.

## Dudas
- **No he visto pintada la cifra que baja al centro** ni los dos rótulos de motion: solo están comprobados en el plan.
- El programa no sabe qué es serio: lo marca quien edita.
- No hay en el banco un momento triste de verdad; el discurso es lo más parecido.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\tramo-tranquilo\`: los cuatro clips con voz, las hojas `h_1_discurso.jpg`, `h_1_saltos_seguidos.jpg` y `h_2_domingo.jpg` (arriba antes, abajo después), los planes `plan_antes`, `plan_despues` y `plan_vacio`, `casos\` y `programas\`.
- `out\tramo-tranquilo`, `out\tramo-tranquilo-casos` y `out\tramo-tranquilo-reset`: los proyectos de la prueba (320 MB). Se pueden borrar, con sus carpetas en `estudio\src\videos\`.
