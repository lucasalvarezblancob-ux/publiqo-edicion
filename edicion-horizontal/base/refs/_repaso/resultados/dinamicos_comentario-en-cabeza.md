# comentario-en-cabeza — resultado (2026-12-26)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Cuando alguien se queda callado y su cara lo dice todo, ahora se puede escribir encima de su cabeza lo que estaría pensando («mentira», «no sé yo...»), y el texto le sigue y se va con el corte.
Compara `antes_1_chicas.mp4` y `despues_1_chicas.mp4` (3 s): preguntas si tienen hambre y contestan dos sin abrir la boca. Las frases son mías, solo de prueba.

## Qué se ha cambiado y dónde
En `plantilla/`:
- `herramientas/montaje/paso3_plan.py`: un `TRK` admite `{"cabeza": True, "dice": True}`. Sigue la cara igual que el nombre, con estas diferencias:
  - Vive en un solo plano. Si empieza o acaba pegada a un corte, se ajusta a él.
  - Se admite desde 0,5 s; el nombre sigue pidiendo 0,8.
  - No salta «solo la primera vez». Avisa si pasa de 3 palabras y no se pone en un tramo tranquilo.
  - Al final salen todas en una lista, con su minuto, como «PROPUESTAS que aprueba el creador».
- `herramientas/montaje/comun.py`: cuánto ocupa la réplica, para los avisos de siempre (se sale, se pisan).
- `estudio/src/comun/Graficos.tsx`: `Nombre` la pinta en blanco, con la letra de las notas y contorno, sin caja y sin rebote al entrar.
- `herramientas/montaje/plantilla_video/plan.py`: dos líneas de ejemplo.

**Distinto de lo que pedía la mejora:**
- **La letra es más grande que la de una nota**: hasta el 8 % del alto, frente al 4,6 %. En las 7 de Rubén que he medido, la mediana es 10,8 %, y duran medio segundo.
- **Un aviso nuevo**: lo que duraba demasiado poco desaparecía sin decir nada, también los nombres. Ahora lo dice.

El texto de las reglas está en `para_redactar/dinamicos_comentario-en-cabeza.md` y sustituye a B3 de `sintesis_dinamicos.md`.

## Los cuatro filtros

**1. Respaldo: sí, 4 refs de 2 canales con el texto sobre la cabeza.** Las he vuelto a mirar en el vídeo original:

| Ref | Minuto | Qué se ve |
|---|---|---|
| `zViswHE1zTo` (Rubén Holgado) | 8:02,98 «en serio?» · 8:03,58 «nope» | 0,60 y 0,57 s, cada una junto al pelo de su cara; entran y salen con el corte |
| `IZlB9E1scL4` (Rubén Holgado) | 1:23,72 «yo no» · 3:55,7 «no lo pilló :(» · 9:00,1 «le gustó :)» · 21:48,07 «jeje» · 22:38,26 «?» | sobre el gorro o el pelo, siguiéndole; de 0,47 a 1,3 s o más |
| `8cKZWMFUVaM` (Rubén Holgado) | 11:08,87 «rip oídos» | sobre su cabeza, 1,07 s; entra y sale con el corte |
| `wB0DI4y5iv0` (Plex, tanda de vlog) | 5:40,70 «IMPOSTOR» | sobre la cabeza de quien va callado, 4,8 s |

Las dos de Plex que citaba la mejora no van sobre la cabeza, así que no las cuento:
- `hL1PE7EzghM` 9:29,20, «NPC»: sigue a la persona, pero en la barbilla.
- `H60gIOBl-PM` 12:16,37, «holaa»: en el cuello. Puede ser un subtítulo de lo que dice; no lo puedo oír.

**2. Sale mejor: sí en dos de los tres sitios; en el tercero, poco.** Mismos segundos y mismos golpes de zoom de `casa-creadores`. Antes, el texto es una nota abajo; ahora va sobre la cabeza.

| Sitio | Réplica | Qué cambia |
|---|---|---|
| 12:22,7, «¿Tenéis hambre, chicas?» | «un poquito» (1,1 s) y «mentira» (0,7 s), en dos caras | la mejor: abajo no se sabe quién contesta; arriba, sí |
| 16:14,6, en el borde de la piscina | «no sé yo...» (1,2 s) | muy clara. La nota de antes seguía medio segundo en el plano siguiente |
| 15:06,5, el corcho | «a ver...» (1,3 s) | plano general con dos juntos: se sabe de quién es, pero gana menos |

Medido en el vídeo ya acabado, en píxeles de 3840 por fotograma:

| Réplica | Se mueve respecto a la cara, x / y | Pintada en |
|---|---|---|
| «un poquito» | 1,7 / 3,2 | 33 de 33 fotogramas |
| «mentira» | 8,4 / 1,3 | 22 de 22 |
| «no sé yo...» | 1,6 / 1,4 | 36 de 36 |
| «a ver...» | 0,7 / 0,8 | 39 de 39 |

- Ninguna toca una cara. Se leen en un fotograma parado y no queda nada antes ni después de su plano.
- «mentira» se separa más al final, cuando la cámara barre rápido: el texto va un fotograma por detrás. Viene de un fallo anterior, en Dudas.

**3. No contradice nada aprobado: sí.** Cumple «blanco en minúsculas = comentario del editor», «nada tapa la cara», «sin cajas ni pastillas» y la letra mínima (G014). Como las notas del editor, son propuestas que aprueba el creador. En `REGISTRO.md` y en `personal/` no hay nada en contra.

**4. Se deshace: sí.** Sin la opción sale lo de antes:
- `casa-creadores` y `reset-dopamina` dan el mismo plan, los mismos gráficos y los mismos avisos, idénticos byte a byte.
- Ninguno lleva nombres, así que he comparado aparte los tres de verdad de `casa-creadores`: también idénticos.

En un vídeo, se borra su línea de `TRK`. Para quitar el código, desde la carpeta de la skill:
`git checkout -- plantilla/herramientas/montaje/{paso3_plan,comun}.py plantilla/herramientas/montaje/plantilla_video/plan.py plantilla/estudio/src/comun/Graficos.tsx`

## Avisos falsos
Ninguno: cero en los dos vídeos del banco, que no usan réplicas, y en las pruebas todos los que salieron tenían razón.

## Casos raros probados
| Caso | Qué hace |
|---|---|
| Sigue más allá del final del golpe | se queda en su plano |
| Empieza a 3 fotogramas del corte, o acaba a 6 | se ajusta al corte |
| Dura 0,4 s | no la pone y lo dice |
| Más de 3 palabras | la pone y avisa |
| La misma réplica en dos personas | las pone, sin aviso |
| Tramo tranquilo | no la pone y lo dice |
| Un recurso tapa el principio | pone solo lo que se ve y avisa |
| Sobre un recurso | la coloca bien |
| Vaivén en ese plano | no la pone y avisa |
| Nombre y réplica a la vez en la misma persona | se para: se pisan |
| `dice` sin `cabeza`, o con texto pequeño | se para y explica cómo se escribe |

El estudio pasa la comprobación de tipos sin errores.

## Dudas
- **El texto lo inventa quien edita.** Es poner palabras en boca de alguien: nunca una burla ni en un momento serio, y el creador lo aprueba siempre. El programa lo recuerda, pero no puede juzgarlo.
- **Cuántas por vídeo**: Rubén pone 5 en 26 minutos. No he montado un vídeo entero con ellas; propongo de 2 a 4.
- **Fallo anterior, sin tocar: algunos planos enseñan un fotograma de más adelante.**
  - `comun.fuente()` redondea el segundo del bruto a 3 decimales. Cuando toca redondear hacia arriba (4,566667 → 4,567), ffmpeg se salta ese fotograma.
  - Calculo que pasa en unos 129 de los 457 planos de `casa-creadores`. Afecta en un fotograma a todo lo que va pegado a la imagen y puede que a los labios de la otra cámara.
  - Se arregla con más decimales. No lo hago aquí porque movería la imagen de cualquier vídeo: es un encargo aparte.
- Solo está probado con la letra de `casa-creadores` (Montserrat). El ancho se mide con la de cada creador, pero no he renderizado otra.
- La primera pasada tarda más, 75 s en vez de 36 con estas cuatro, porque busca las caras en el bruto. Luego queda guardado.
- En la hoja de seguimiento, los acentos de la etiqueta salen como «??». Ya pasaba y no afecta al vídeo.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\pruebas\comentario-en-cabeza\`:
- **Antes y después**, con la voz: `antes_1_chicas.mp4`, `antes_2_oyer.mp4`, `antes_3_corcho.mp4` y sus `despues_…`.
- **Fotogramas**: `h_1.jpg`, `h_2.jpg` y `h_3.jpg` (arriba antes, abajo después), `seguidos_1.jpg`, `seguidos_2.jpg` y `hoja_seguimiento_1.jpg` a `_4.jpg`.
- **Medidas**: `medidas.txt` y `redondeo_fuente.txt`. **Para repetirlo**: `programas\`, `casos\`, `salida_antes.txt` y `salida_despues.txt`.
- `refs\`: tiras de las referencias; se quedan solo ahí.

Los proyectos de prueba los he borrado y el banco está como estaba, con el código nuevo ya copiado. Solo queda de más una letra que la propia
herramienta se bajó para medir el ancho (`herramientas/.fuentes/Montserrat-600.woff2`).
