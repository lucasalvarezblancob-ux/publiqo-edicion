# vertical-entero — resultado (2026-12-25)

**Veredicto: SE QUEDA.** No cambia ningún vídeo si no se pide. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Un vídeo grabado con el móvil en vertical ya puede salir entero, con los lados rellenos con el mismo vídeo desenfocado. Antes se cortaba y se perdían dos tercios de la imagen.
Mira `antes.mp4` y `despues.mp4` (8 s): quien trepa a la ventana pasa de ser un pantalón y una pared a verse de la cabeza a los pies, con los que le empujan.

## Qué se ha cambiado y dónde
Todo en `plantilla/herramientas/montaje/`:
- `paso3_plan.py`: un recurso de `BROLL`, o un plano de una lista, puede acabar en `{"entero": True}`.
  - Va sin zoom y no se parte por la mitad. Se puede juntar con `{"deriva": …}`.
  - Si el clip ya es 16:9, lo dice y sale igual que sin pedirlo.
  - Mal pedido, se para y dice por qué: con zoom, para toda la lista, en un `@sync`, con un rótulo con flecha encima o mal escrito.
- `dinamica.py`: `al_lienzo` monta el clip sobre su propio desenfoque. `ENTERO_LADOS` = (desenfoque, luz de los lados) = `(0.03, 0.8)`.
- `hoja_recursos.py`, `ver.py` y `hoja_textos.py`: enseñan lo mismo que el render. `AVISO PROPORCIÓN` recuerda que existe la opción, y no sale si ya se ha pedido.
- `comun.py`: `medidas`, el tamaño de un clip con su giro. Estaba dentro de `hoja_recursos.py` y ahora lo usan los dos.
- `foco.py` y `detras.py`: se paran si se les pide algo sobre un recurso entero, porque no saldría bien.
- `plantilla_video/plan.py`: una línea que lo explica.

`paso4_render.py` estaba en la lista de la mejora y no ha hecho falta tocarlo.

## Los cuatro filtros

**1. Respaldo: sí.** 5 refs de 2 canales, y he mirado un fotograma o más de cada una:
- Casual Geographic, los cuatro vídeos: clip entero sobre su desenfoque. Según las fichas, 68 planos en `5JCOqYdS9PY`, 61 en `JmPv79OiIug` y 22 en `qc5nK6_9VBs`; en `ALs7qzmTrgo` lo hay en 0:03 y 17:50.
- Ze Frank, `1UAPjmFD6Go` 5:37: un 4:3 entero, con los lados negros.
- **Lo que respaldan los dos canales es no recortar.** El desenfoque es solo de Casual Geographic. Con `ENTERO_LADOS = (0.03, 0)` los lados salen negros, como en Ze Frank.

**2. Sale mejor: sí.** Con dos trozos de sus brutos recortados a 9:16 (1080×1920) y a 4:3 (1440×1080), a 2560×1440 y con su voz:

| | Antes | Ahora |
|---|---|---|
| Vertical, 3,7 s: uno trepa a una ventana | un pantalón, luego unas zapatillas, luego pared | la ventana, él entero y las manos que le empujan |
| 4:3, 3,3 s: dos junto a la piscina | la botella, cortada por abajo | la botella entera y las palmeras |
| Cuánto se amplía el vertical | ×2,37 | ×0,75: además se ve más nítido |

| Medida | Resultado |
|---|---|
| Deformación del clip | ninguna (×1,0000 de ancho y de alto) |
| Raya entre el clip y los lados | ninguna; el cambio es de una columna a la siguiente |
| Salto de luz de los lados entre fotogramas seguidos | 1,2 de 255 como mucho: no parpadea |
| Hoja y `ver.py` frente al render | mismo encuadre (0,14 px como mucho, con la imagen a 480 de ancho) |
| Un 16:9 con la opción puesta | el mismo plan y el mismo filtro que sin ella |
| Lo que tarda, a 1440p y a 4K | entre 0,87 y 1,19 veces lo de antes |

**3. No contradice nada: sí.** La copia `_h` recortada a mano (2026-11-19) sigue valiendo cuando el sujeto cabe en una franja, y el aviso la sigue proponiendo primero. En `personal/` y en `out/REGISTRO.md` no hay nada sobre verticales.

**4. Se deshace: sí.** Se quita `{"entero": True}` y vuelve el recorte. Con el código viejo y el nuevo, sin pedirlo, `reset-dopamina`, `casa-creadores` y la prueba documental B salen idénticos byte a byte (salida, plan, gráficos y filtros de imagen).

## Avisos falsos
No hay ningún aviso nuevo, solo cambia el texto de uno. En los dos vídeos del banco no sale ninguna vez: `casa-creadores` tiene 11 clips de recurso, todos 16:9, y `reset-dopamina`, ninguno.

## Otras comprobaciones
- 22 formas de pedirlo, bien y mal (`casos.py`): las 22, como tocaba.
- `tramo4.mp4`, cuatro casos seguidos: un vertical con marca de giro, como los del móvil; un entero con zoom lento (se aparta 0,31 px de la recta); un 16:9 con la opción; y el 4:3.
- Una matrícula tapada en la parte de abajo del vertical sale en su sitio (2 px como mucho, a media resolución).
- La primera versión del fondo teñía un poco de verde y hacía escalones en lo oscuro. Se hace a 10 bits: escalones cinco veces menores y sin tinte.

## Dudas
- **La luz de los lados, ×0,8, es criterio mío.** De 10 fotogramas medidos en Casual Geographic, 7 dan una medida fiable: en 5 los lados no se oscurecen y en 2 bajan a ×0,55. Con ×0,8 el clip destaca más. `aspecto_de_los_lados.jpg` compara cuatro opciones.
- Los clips de prueba son recortes de sus planos horizontales: en D360 no hay ninguno vertical. Falta verlo con un vídeo de móvil de verdad.
- **Fallo que ya estaba**: `tapar.py` (matrículas) y `foco.py` miden mal un clip con marca de giro, que es como graban los móviles. Creen que un 1080×1920 es 1920×1080 y el parche saldría mal. Se arreglaría usando `comun.medidas`. No era de este encargo y no lo he tocado; **hasta entonces, hay que mirar las matrículas de los verticales de móvil**.
- `hoja_recursos.py` tardó 6 min 29 s con 17 recursos, con otras dos cosas a la vez. Lo lento parece ser leer los brutos Log originales: `ver.py` saca dos enteros en 1,8 s.
- Poner la cifra en los lados, como en `ALs7qzmTrgo` 17:50, no se ha probado.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\vertical-entero\`: `antes.mp4`, `despues.mp4`, `h_antes_arriba_despues_abajo.jpg`, `aspecto_de_los_lados.jpg`, `tramo4.mp4` (el rectángulo rojo es la matrícula de prueba) y los programas con que se ha medido.
- `out\vertical-entero`, `out\vertical-entero-antes` y `out\vertical-entero-casos`: los proyectos de la prueba (420 MB). Se pueden borrar, con sus tres carpetas de `estudio\src\videos`.
