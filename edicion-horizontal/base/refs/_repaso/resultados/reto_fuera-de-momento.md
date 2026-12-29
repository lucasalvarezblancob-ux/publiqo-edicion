# fuera-de-momento — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Cuando se cuela un plano que no es de ese momento, ahora puede llevar escrito MÁS ADELANTE o ANTES arriba a la izquierda, mientras dura, y así nadie cree que está pasando ahora.
Mira `antes_cava.mp4` y `despues_cava.mp4` (9 s, con la voz): se oye «la sacaremos en un rato» y se ve saltar el corcho. Sin la palabra parece que la botella ya se ha abierto, porque el plano siguiente es la misma piscina con los mismos dos.

## Qué se ha cambiado y dónde
En `plantilla/`:
- `herramientas/montaje/paso3_plan.py`: al final de un recurso de `BROLL` cabe `{"momento": "luego"}` o `{"momento": "antes"}`.
  - Escribe MÁS ADELANTE / ANTES en español y COMING UP / EARLIER en inglés, de corte a corte. Dos planos seguidos con la misma palabra comparten una sola.
  - En una lista de planos va detrás de la lista y vale para todos.
  - Avisa si dura menos de 0,8 s, si pasa de 2,5 s contestando a una pregunta, si se adelanta algo que luego no sale y si un «antes» sale después.
- `estudio/src/comun/Juego.tsx`: la pieza nueva, `Momento`. Blanca, con la letra y los márgenes del marcador, quieta. El marcador se esconde mientras dura.
- `herramientas/montaje/comun.py`: el sitio que ocupa, para que salten los avisos de textos que se pisan y salga en `hoja_textos.py`.
- `herramientas/montaje/paso5_audio.py`: el contador no hace clic mientras está escondido. La palabra es muda.
- `herramientas/montaje/timing_textos.py`: no la compara con la voz, porque va con el plano.
- `herramientas/montaje/plantilla_video/plan.py`: dos líneas que explican cómo se pide.

`hoja_textos.py` estaba en la lista de la mejora y no ha hecho falta tocarlo.

**Distinto de lo que pedía la mejora:**
- **Los bordes no se oscurecen.** La viñeta está en la lista de lo que no se toca sin pedirlo (`base/preferencias.md:17`). Está hecho y apagado: `MOMENTO_BORDES = 0.45` en su `ajustes.py` lo enciende.
- **El marcador se quita solo.** Va en la misma esquina, y su número es de ahora. En las refs hacen lo mismo en los 4 sitios donde lo miré.
- **`"texto"` cambia la palabra** («AYER», otro idioma). Si el vídeo no está en español ni en inglés, se para y lo pide.
- **Repetir un trozo sigue pidiendo `REPETIR_OK`.** Mi primera versión lo permitía sola; la quité, porque «repites el mismo clip dos veces» es una corrección suya.

El texto de la regla está en `para_redactar/reto_fuera-de-momento.md` y sustituye a B2 de `sintesis_reto.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 4 refs de 2 canales:
- Jesse James West, `aSV2zd-qch0`: COMING UP en 0:50,25 · 1:37,76 · 1:44,60 · 4:15,79 · 5:30,03; EARLIER en 2:09,20 · 6:50,81 · 9:50,99.
- Jesse James West, `11WwqobM_RE`: COMING UP en 0:52,92 · 3:55,60 · 15:30,66 · 16:39,77 · 17:08,89; EARLIER en 20:55,85 · 25:55,02.
- MrBeast, `gTKS8SAwUzE`: COMING UP en 1:26,35.
- MrBeast, `3RmOvxilbPM`: COMING UP en 0:09,31; EARLIER en 12:46,93 · 15:30 · 16:01,56 · 18:18,16 · 19:59,10.
- Medida en 6 de esas etiquetas: siempre arriba a la izquierda, a un 1,7–3,2 % del lado, con la mayúscula del 4,9–5,8 % del alto. La nuestra: 2 % y 5,6 %.

**2. Sale mejor: sí**, con los brutos de `casa-creadores`, visto a tamaño real, a 320 px de ancho (móvil) y en los fotogramas de cada corte:

| | Minuto | Antes | Ahora |
|---|---|---|---|
| Cava (0057), «luego» | 14:07,9 | el corcho salta y el plano siguiente es la misma piscina con los mismos dos: parece la misma escena | se sabe que eso llega luego. **La mejor** |
| Actividades (0022, 0056, 0060), «luego» | 2:01,2 | tres juegos seguidos y después el grupo en la casa: parece que ya han jugado | una sola palabra para los tres: es un avance |
| Juego de la silla (0023), «antes» | 7:54,2 | mismo jardín y misma luz que la charla: no se sabe si es de ahora | se ve que es un recuerdo |
| Flexiones (0056), «antes» | 17:39,5 | ya se entendía: está de noche en casa y salta a la piscina con sol | mejora poco |

Medido en los vídeos acabados, antes contra después:

| | Cava | Actividades | Silla | Flexiones |
|---|---|---|---|---|
| Fotogramas pedidos | 146–203 | 96–207 | 110–169 | 120–165 |
| Fotogramas con la palabra | 146–203 | 96–207 | 110–169 | 120–165 |
| Parpadea | no | no | no | no |
| Cambio fuera de la palabra (de 255, de media) | 0,73 | 0,77 | 1,19 | 0,36 |

- Lo de fuera es ruido de comprimir (césped y agua): en cava y silla, donde lo comprobé, el brillo medio no se mueve.
- No tapa ninguna cara y se lee también sobre el cielo.

**3. No contradice nada: sí, con una lectura mía.** Buscado en `base/preferencias.md`, `reto.md`, `vlog.md`, `personal/*/preferencias.md` y `out/REGISTRO.md`.
- El color y los bordes no se tocan, no se repite nada sin pedirlo y dos textos no se pisan.
- «Ningún texto de relleno»: esta palabra dice algo que no se ve en la imagen.
- **La lectura mía**: su regla de los rótulos pide Anton y lima, y esta va en blanco y Montserrat. La trato como una marca de juego, igual que el marcador. Está en «Por decidir» de `para_redactar`.

**4. Se deshace: sí.** Se quita `{"momento": …}` y sale lo de antes. Para quitar el código, desde `edicion-horizontal/`: `git checkout -- plantilla/herramientas/montaje/{paso3_plan,comun,paso5_audio,timing_textos,plantilla_video/plan}.py plantilla/estudio/src/comun/Juego.tsx`.
- Sin pedirlo: plan, gráficos y salida de `casa-creadores` y `reset-dopamina`, idénticos byte a byte a los de antes de tocar nada.

## Avisos falsos
- Sin la opción, ninguno en los dos vídeos. Con las 4 marcas de la prueba, tampoco.
- Uno que puede salir sin razón: si lo que se adelanta llega después **con otra toma**, avisa igual, porque solo mira el nombre del clip. El propio aviso lo dice.

## Otras comprobaciones
- 16 casos raros (`casos\`): valor mal escrito, dentro de una lista, en un `@sync`, en francés sin palabra, dos seguidos, medio tapado por otro recurso, con deriva, demasiado corto… Todos hacen lo esperado o dicen el motivo.
- Contador debajo (`despues_contador.mp4`, `h_contador.jpg`): 10 → ANTES → 26. Se va y vuelve en el fotograma del corte. Los números de ese clip son de prueba, no están contados.
- `tsc`: sin errores. `timing_textos.py`: 0 avisos.

## Dudas
- **Nadie ha oído los clips.** Llevan solo la voz del montaje, sin música ni efectos, y no he comprobado de oído que la frase y el plano cuadren.
- **En las refs la palabra nunca va sola**: oscurecen los bordes en los adelantos y apagan el color en los recuerdos. Aquí se entiende solo con la palabra, pero es más discreto. Para comparar: `decidir_bordes_cava.mp4` y `h_bordes.jpg`; en esa escena, que ya es oscura, los bordes apenas se notan.
- **La cabeza de quien está a la izquierda cae cerca de la palabra** en un plano cerrado. Pasó en el primer encuadre del cava: hubo que abrirlo. Ninguna herramienta avisa de eso; se ve en `hoja_textos.py`.
- **No busca los huecos.** Quien monta tiene que darse cuenta de que la voz nombra algo que está grabado en otro momento.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\fuera-de-momento\`: los clips `antes_*.mp4` y `despues_*.mp4` de las 4 escenas, `despues_contador.mp4` y `decidir_bordes_cava.mp4`; las hojas `h_*.jpg`; los planes de antes y después; `casos\` y `programas\`.
- `out\fuera-de-momento`: el proyecto de la prueba (1,2 GB). Se puede borrar, con `out\momento-caso1`, `2` y `3` y sus carpetas de `estudio\src\videos\`.
- Para volver a renderizarlo hay que añadir su composición (`MomentoCapas`) a `estudio\src\Root.tsx`: la quité al acabar y el archivo está como antes.
