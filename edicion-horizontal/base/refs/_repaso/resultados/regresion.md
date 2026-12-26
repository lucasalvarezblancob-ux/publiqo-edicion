# regresion — resultado (2026-12-26)

**Veredicto: SE QUEDA todo lo cambiado en la segunda pasada. No se ha roto nada.** Con cada cambio en su valor de antes, los dos vídeos del banco se montan igual que en `banco/antes/`.
Con los cambios puestos salen 38 y 54 diferencias, y todas tienen explicación. Solo he retocado un mensaje de `paso3_plan.py`. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Las mejoras que cambian tus vídeos se pueden quitar, y entonces los dos de prueba se montan como antes: lo he comprobado plano a plano y comparando 383 fotogramas de los gráficos.
Los cuatro estilos funcionan. **Falta que oigas la música: nadie la ha escuchado todavía.**

## Qué se ha comprobado

| Prueba | Resultado |
|---|---|
| `banco/antes/` sin tocar (`SUMAS.txt`) | bien |
| Los dos vídeos con todo a su valor de antes | mismo montaje: ni un plano, zoom, posición o duración distinto |
| Los gráficos de esos dos montajes, dibujados con el código de `main` y con el nuevo | 383 fotogramas: 371 idénticos y 12 con diferencias que no se ven |
| Los dos vídeos con los cambios puestos | 38 y 54 diferencias, explicadas abajo |
| `deshacer_cambio.py lucasalvarez G013` … `G019` | los siete escriben su valor de antes |
| Estilos `reto`, `vlog`, `documental`, `motion`, y también `viaje`, `entreno` y sin estilo | cargan todos |
| Compilar `estudio/` | `tsc` sin errores, con vídeos y sin ellos; Remotion lo empaqueta en 22 s |
| Los 23 proyectos de prueba de las otras unidades | 19 se montan; los otros 4 paran como deben (abajo) |

## Con todo a su valor de antes

Deshechos G013 a G019 y puestos en `ajustes.py` los valores viejos de motion: `MOTION_TRANS = {"vacia": 0}`, `MOTION_LISTA_HUECOS = False`, `MOTION_CAPITULO = "medido"`,
`MOTION_DIAGRAMA_PISTA = True`, `MOTION_CIFRA = "sale"`, `MOTION_LETRA_MIN = 0`.

Quedan 9 y 13 diferencias, y ninguna mueve la imagen:
- **Datos nuevos que valen lo mismo que antes**: `texto_min: 0`, y `sale: 2` en el título, que es irse 2 fotogramas antes, como hacía.
- **`clics` en el botón de suscribir**: los fotogramas en que se pulsa. Solo es para el sonido.
- **Avisos nuevos en pantalla**: `AVISO LIENZO` y «frases fuertes». No cambian el vídeo.

**Comprobado en la imagen**, no solo en los números: 383 fotogramas repartidos por los gráficos de los dos vídeos (entrada, medio y salida de cada pieza), a 960×540. 371 salen idénticos. En los otros 12 cambian como mucho 904 píxeles de 518.400, y el que más cambia lo hace en 17 niveles de 255: no se ve.
He dibujado siete de esos 12 otra vez con el código de antes: en cinco ya sale la misma diferencia consigo mismo; en dos no (2 niveles de 255). Los otros cinco no los he repetido.

Los cambios de `documental` no entran en esta prueba, porque ninguno de los dos vídeos lo usa. Los comprobó cada unidad en su proyecto.

## Con los cambios puestos: por qué cambia cada cosa

**`reset-dopamina` (motion): 38. Ningún plano ni zoom cambia; solo los gráficos.**

| Qué cambia | Dónde | Por qué |
|---|---|---|
| Letra mínima del 3 % | en casi todas las piezas | `MOTION_LETRA_MIN` |
| Los capítulos llenan el cuadro y el título llega antes | 0:57, 1:22, 1:50, 2:17 | `MOTION_CAPITULO` |
| Las listas enseñan sus huecos desde el principio, y cada fila entra 0,7 s más tarde, más cerca de su palabra | 1:31, 1:53, 2:31 | `MOTION_LISTA_HUECOS` |
| La cifra llega cuando se dice | 0:01,13 | `MOTION_CIFRA` |
| Los gráficos se apagan antes de que él vuelva a crecer | 0:33–0:42 | `MOTION_TRANS["vacia"]` |
| La raya del esquema nace con su caja | 2:48 | `MOTION_DIAGRAMA_PISTA` |
| `texto_min` en la marca | — | G014 |
| 6 líneas de aviso: dos letras pequeñas (35,3 s y 51,6 s), dos lienzos casi vacíos (144,0 y 151,3 s) y dos resúmenes | — | avisos nuevos |

**`casa-creadores` (vlog): 54.**

| Qué cambia | Dónde | Por qué |
|---|---|---|
| 5 de 13 recursos entran entre 5 y 14 fotogramas antes. El plano de delante se acorta lo mismo | 0:08,97 · 0:33,70 · 0:41,17 · 3:15,37 · 12:25,47 | G018 |
| Un resto de 35 fotogramas delante de un recurso se junta con el plano anterior | 3:14,67 | G018 |
| Cortes de escala donde se habla en una pieza de acción | 5:49 · 12:49–13:00 · 14:53–15:21 · 15:45 | G013 |
| La X de «eliminado» sale sobre la cara | 7:34,83 | G015 |
| El botón de suscribir hace clic en cada pulsación | 22:58,83 | arreglo: su sonido era casi mudo |
| `texto_min` en la marca | — | G014 |
| El resumen y los avisos: de 443 a 452 planos, de 19,0 a 19,4 cortes por minuto, y 9 frases fuertes sin golpe con su motivo | — | consecuencia de lo de arriba |

G016, G017 y G019 no salen en ninguna de las dos listas: estos vídeos no llevan cartela de día, la música se ajusta en otro paso y lo del título está en el dibujo, no en los números del montaje.

## Los estilos

- Los dos vídeos, montados con cada estilo. Todos acaban bien menos uno: `documental` sobre `casa-creadores` **se para con `MISMO CLIP`**, y es lo que tiene que hacer. Ese vlog repite clips y el documental no lo permite. Sin ese freno, acaba.
- `viaje` coge los números de `vlog`, y `entreno` va como sin estilo, que es lo que dice `LEEME.md`.

## Los proyectos de prueba de las otras unidades

Los he vuelto a montar con la skill de hoy, por si una mejora posterior estropeaba una anterior.
- **12 cambian el montaje.** En 10, quitando G018 sale exactamente lo que dejó su unidad. `vertical-entero-antes` también sale igual si se le pone la variable de su prueba (`SIN_ENTERO=1`).
- El que falta, `recurso-deriva-casos`, no se puede comparar: su último montaje lo dejó un programa de prueba con otro plan. `recurso-deriva`, su gemelo con el plan de verdad, sale idéntico.
- **4 se paran, y está bien**: `momento-caso1`, `2` y `3` necesitan una variable (`CASO`). He probado una en cada uno y paran con un mensaje claro. `tramo-tranquilo-casos` se quedó con un error puesto a propósito.
- Los he dejado como estaban.

## Lo que sale de releerlo todo

He leído entero `git diff origin/main`, código y reglas, y he cruzado los dos con un programa.
- **Ninguna regla manda dos cosas distintas.** Todo lo que citan las reglas existe en el código, y ningún ajuste nuevo se queda sin regla. No hay apartados citados que no existan.
- **Repetido**: solo los resúmenes de `SKILL.md` sobre `preferencias.md`, que son a propósito.
- **Código, cambiado**: `paso3_plan.py`, línea 800. Al avisar de un trozo repetido decía «el recurso» aunque fuera un panel.
- **Reglas, sin tocar**: tres frases que retocar, en `para_redactar/regresion.md`. Un «7 de 15» que ya es 5 de 15, una frase que no cuenta bien qué hace el programa con las listas y otra mal ordenada. Los `.md` los redacta el Mac.

## Los cuatro filtros

1. **Respaldo.** Esta unidad no añade reglas. El respaldo de cada cambio está en el resultado de su unidad.
2. **Antes y después.** Las tablas de arriba. El movimiento de cada mejora lo miró su unidad; aquí he comparado montajes y fotogramas sueltos, no vídeo en marcha.
3. **No contradice lo aprobado.** Con los valores de antes, `reset-dopamina` v2, el que aprobó Lucas, se monta igual y se dibuja igual a la vista.
4. **Se puede deshacer.** Probado con los dos vídeos.

## Cómo se deshace

- **Un cambio de todos los vídeos**: `herramientas/montaje/deshacer_cambio.py <creador> G013` (a G019). Con `--volver`, vuelve.
- **Los de motion**: los seis valores de arriba, en `personal/<creador>/ajustes.py`.
- **La música de vlog y reto necesita un paso más.** Quitar G017 no devuelve su nivel de antes: también hay que poner `MUSICA_NIVELES = {"BASE": -22.0}` en vlog, o `{"BASE": -19.0, "SINVOZ": -10.0, "SECCION": -6.0}` en reto.
- **Lo de esta unidad** (antes del commit): `git checkout -- plantilla/herramientas/montaje/paso3_plan.py`, desde `edicion-horizontal/`.

## Un tropiezo mío

Al dibujar los fotogramas, mi programa se descargó un navegador de Remotion (120 MB) en `C:\Users\Lucas\node_modules\.remotion`, fuera de donde me toca escribir.
Lo paré, comprobé que en esa carpeta no había nada de antes y la borré. Repetí la prueba con el navegador que ya tenía `estudio/`.

## Dudas

- **La música y los efectos**: ni oídos ni vueltos a medir aquí. Para la música vale lo que midió `global.md`.
- **Los 16 `bNN.mp3` de los botones** ya no los usa el programa (3 MB). No los he borrado, porque los planes de gráficos viejos todavía los citan.
- **No he exportado ningún vídeo entero**: el encargo pedía el montaje, los estilos y compilar.

## Dónde está

En `Desktop\Horizontal\refs\repaso\banco\pruebas\regresion\`:
- `valores_de_antes/` y `con_cambios/`: el montaje de los dos vídeos en cada caso.
- `estilos/`: lo que escribe el programa con cada estilo.
- `proyectos/`: los de las otras unidades, antes y ahora.
- `imagenes_comparadas.txt` e `imagenes/`: la comparación de los gráficos y dos parejas de muestra.
- `ajustes_valores_de_antes.py`: los ajustes con todo deshecho.
- `comparar_final.txt`: las 38 y 54 diferencias, una a una. `programas/`: con lo que se hicieron las pruebas.

El banco queda al día, con los cambios puestos y los ajustes de siempre.

## `git diff --stat origin/main`

En total: 226 files changed, 308551 insertions(+), 1196 deletions(-). De ahí, en `base/refs/_repaso/` (fichas, notas y resultados): 157 files changed, 305119 insertions(+). El resto:

```
 edicion-horizontal/SKILL.md                                                   |  28 +--
 edicion-horizontal/base/CAMBIOS_GLOBALES.md                                   |  64 ++++++
 edicion-horizontal/base/intros.md                                             |  24 +-
 edicion-horizontal/base/preferencias.md                                       | 197 +++++++++++-----
 edicion-horizontal/base/recursos.md                                           |  34 +--
 edicion-horizontal/base/refs/dinamicos/CONTEXTO.md                            | 198 +++++++++-------
 edicion-horizontal/base/refs/dinamicos/estilos/INTROS_corta_vs_explicativa.md |   2 +-
 edicion-horizontal/base/refs/dinamicos/estilos/LEEME.md                       |  13 +-
 edicion-horizontal/base/refs/dinamicos/estilos/reto.md                        | 257 ++++++++++++---------
 edicion-horizontal/base/refs/dinamicos/estilos/reto.py                        |  61 ++---
 edicion-horizontal/base/refs/dinamicos/estilos/vlog.md                        | 407 +++++++++++++++++++--------------
 edicion-horizontal/base/refs/dinamicos/estilos/vlog.py                        |  81 +++----
 edicion-horizontal/base/refs/estudio/CONTEXTO.md                              |   7 +-
 edicion-horizontal/base/refs/estudio/estilos/documental.md                    | 486 ++++++++++++++++++++++++---------------
 edicion-horizontal/base/refs/estudio/estilos/documental.py                    |  54 +++--
 edicion-horizontal/base/refs/estudio/estilos/motion.md                        | 145 +++++++-----
 edicion-horizontal/base/refs/estudio/estilos/motion.py                        |  58 ++++-
 edicion-horizontal/plantilla/estudio/public/botones/b01.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b02.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b03.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b04.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b05.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b06.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b07.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b08.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b09.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b10.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b11.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b12.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b13.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b14.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b15.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/public/botones/b16.json                  |   2 +-
 edicion-horizontal/plantilla/estudio/src/Root.tsx                             |   1 +
 edicion-horizontal/plantilla/estudio/src/comun/Graficos.tsx                   |  52 +++--
 edicion-horizontal/plantilla/estudio/src/comun/Intro.tsx                      |   1 +
 edicion-horizontal/plantilla/estudio/src/comun/Juego.tsx                      |  28 ++-
 edicion-horizontal/plantilla/estudio/src/comun/Motion.tsx                     | 244 ++++++++++++++++----
 edicion-horizontal/plantilla/estudio/src/comun/fuentes.ts                     |  22 +-
 edicion-horizontal/plantilla/estudio/src/comun/motion3d/Pieza3D.tsx           |   7 +-
 edicion-horizontal/plantilla/herramientas/boton_idioma.py                     |   2 +-
 edicion-horizontal/plantilla/herramientas/caras.py                            |  10 +-
 edicion-horizontal/plantilla/herramientas/montaje/ENCARGO_REGISTRO_VISUAL.md  |  21 +-
 edicion-horizontal/plantilla/herramientas/montaje/comprobar_voz.py            |  21 +-
 edicion-horizontal/plantilla/herramientas/montaje/comun.py                    |  71 +++++-
 edicion-horizontal/plantilla/herramientas/montaje/descartes.py                |   5 +-
 edicion-horizontal/plantilla/herramientas/montaje/detras.py                   |   1 +
 edicion-horizontal/plantilla/herramientas/montaje/dinamica.py                 | 146 +++++++++---
 edicion-horizontal/plantilla/herramientas/montaje/foco.py                     |   1 +
 edicion-horizontal/plantilla/herramientas/montaje/giro.py                     |  78 +++++++
 edicion-horizontal/plantilla/herramientas/montaje/hoja_recursos.py            |  68 ++++--
 edicion-horizontal/plantilla/herramientas/montaje/hoja_seguimiento.py         |  17 +-
 edicion-horizontal/plantilla/herramientas/montaje/hoja_textos.py              |  10 +-
 edicion-horizontal/plantilla/herramientas/montaje/motion_plan.py              | 242 ++++++++++++++++++--
 edicion-horizontal/plantilla/herramientas/montaje/paso0_preparar.py           |   5 +-
 edicion-horizontal/plantilla/herramientas/montaje/paso1_alinear.py            |   4 +-
 edicion-horizontal/plantilla/herramientas/montaje/paso3_plan.py               | 674 ++++++++++++++++++++++++++++++++++++++++++++++++------
 edicion-horizontal/plantilla/herramientas/montaje/paso4_render.py             |  17 +-
 edicion-horizontal/plantilla/herramientas/montaje/paso5_audio.py              |  80 ++++++-
 edicion-horizontal/plantilla/herramientas/montaje/paso6_musica.py             | 167 +++++++++++---
 edicion-horizontal/plantilla/herramientas/montaje/planos_vacios.py            | 257 ++++++++++++++++-----
 edicion-horizontal/plantilla/herramientas/montaje/plantilla_video/plan.py     |  33 +++
 edicion-horizontal/plantilla/herramientas/montaje/revisar_final.py            |  73 ++++++
 edicion-horizontal/plantilla/herramientas/montaje/sdr.py                      |   6 +-
 edicion-horizontal/plantilla/herramientas/montaje/timing_textos.py            |  11 +-
 edicion-horizontal/plantilla/herramientas/montaje/ver.py                      |  57 ++++-
 edicion-horizontal/plantilla/herramientas/montaje/vigilante.py                |  29 ++-
 edicion-horizontal/plantilla/herramientas/montaje/vigilar_render.py           |   6 +-
 edicion-horizontal/plantilla/personal/_plantilla/ajustes.py                   |  13 ++
 69 files changed, 3432 insertions(+), 1196 deletions(-)
```

Cuenta lo que ya sigue git. Los dos archivos nuevos de esta unidad (este y `para_redactar/regresion.md`) no salen hasta el commit.
