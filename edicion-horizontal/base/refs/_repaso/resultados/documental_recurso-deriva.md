# recurso-deriva — resultado (2026-12-25)

**Veredicto: SE QUEDA.** No cambia ningún vídeo si no se pide. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Una foto, o un plano grabado con trípode, ya no se queda congelada: puede acercarse o alejarse muy despacio, sin temblar. Solo donde yo lo pida, nunca sola.
Mira `antes_1.mp4` y `despues_1.mp4` (9 s): primero el grupo del salón, que se abre, y luego la foto, que se acerca a quien graba con el móvil.

## Qué se ha cambiado y dónde
Todo en `plantilla/herramientas/montaje/`:
- `paso3_plan.py`: un recurso de `BROLL`, o un plano de una lista, puede acabar en `{"deriva": "dentro"}` o `{"deriva": "fuera"}`.
  - Recorrido según lo que dura (`DERIVA`): ×1,04 hasta 2,5 s, ×1,05 hasta 3,5 s y ×1,06 si es más largo. Recto y sin frenada.
  - Va hacia el punto de `(zoom, cx, cy)`, o al centro. Ese recurso no se parte por la mitad.
  - Mal pedida (otra palabra, para toda la lista, en un `@sync`), se para y dice por qué.
- `dinamica.py`: el zoom lento y recto usa siempre el filtro fino, el de `ZOOM_FINO`, también hacia fuera.
- `hoja_recursos.py`: la hoja enseña la escala real de cada fotograma y salen dos `AVISO DERIVA`: si la cámara ya se mueve y si la imagen es más pequeña que el vídeo.
- `plantilla_video/plan.py`: dos líneas que lo explican.

**Distinto de lo que pedía la mejora:**
- El punto no es un campo nuevo: se usa el `(zoom, cx, cy)` que ya existía.
- El tope ×1,08 no se programa, porque la tabla llega a ×1,06. Quien suba `DERIVA` puede pasarse.
- Los avisos van en `hoja_recursos.py`, que es obligatorio antes de renderizar. En `paso3` añadirían de 5 a 30 s por recurso, cada vez.
- `documental.py` no se toca: `DERIVA` lleva su valor en la base y sin pedirla no hace nada.

El texto de la regla está en `para_redactar/documental_recurso-deriva.md` y sustituye a B4 de `sintesis_documental.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 10 de 13 refs, 6 canales, según las fichas (no lo he vuelto a medir). Las seis de la mejora: `7tZRasU_hYQ` 4:23,06, `5JCOqYdS9PY` 12:48,52, `_wBlfJuC9SM` 15:34,93, `M3oT3-4sSOY` 11:44,03, `uWallOyZvn0` 5:04,67 y `rAUxjX23euE` 8:11,04.

**2. Sale mejor: sí.** Con su voz y sus brutos, a 2560×1440:

| | Antes | Ahora |
|---|---|---|
| Foto, hacia quien graba con el móvil | congelada | se acerca ×1,06 |
| Grupo del salón (`0073`, trípode) | congelado | se abre, de ×1,378 a ×1,3 |
| Piscina (`0013`, trípode) | casi quieta, con alguien nadando | se acerca ×1,06; **la mejora es pequeña**, porque ya pasa algo |

Lisura, siguiendo puntos fotograma a fotograma. El límite pedido era apartarse 0,3 px de la recta:

| Caso | Se aparta | Recorrido (pedido) |
|---|---|---|
| Foto, dentro | 0,03 px | ×1,0596 (1,0595) |
| Foto, fuera | 0,03 px | ×0,9435 (0,9439) |
| Foto, dentro, en el MP4 acabado | 0,04 px | ×1,0595 |
| **La misma foto con el filtro viejo** | **1,55 px** | ×1,0593 |
| Trípode, grupo: quieto → fuera | 0,54 → 0,56 px | ×0,9440 |
| Trípode, grupo, en el MP4: quieto → fuera | 0,82 → 0,60 px | ×0,9443 |
| Trípode, piscina: quieta → dentro | 0,32 → 0,46 px | ×1,0595 |

- **En trípode no se cumple el 0,3 tal cual**: el plano quieto, sin tocar, ya mide de 0,32 a 0,82 px (la toma y el error de medida). El movimiento añade, como mucho, 0,14. En las fotos, donde solo se mueve el zoom, sobra margen.
- La foto pierde un 7 % de nitidez al final del recorrido, frente a ampliar el original. Al 200 % no se aprecia.

**3. No contradice nada: sí.**
- «Nada de zoom lento sostenido» (`preferencias.md`, § Ritmo) está en la regla de quien habla a cámara. Esto es solo para recursos, y `documental.md` § 4 ya pedía «Ken Burns lentísimo».
- «Durante todo el vídeo la cámara tiembla» (Lucas, `reset-dopamina`): por eso va siempre con el filtro que no tiembla.

**4. Se deshace: sí.** Se quita `{"deriva": …}` del recurso y sale lo de antes. Comprobado con el código viejo contra el nuevo, sin pedirla, en `reset-dopamina`, `casa-creadores` y la prueba documental A: salida, plan, gráficos y filtros de imagen, idénticos byte a byte. El recorrido se cambia con `DERIVA`, en `ajustes.py` del creador.

## Avisos falsos
Sin `deriva` no sale ninguno. Pidiéndola para **todos** los recursos (nadie lo haría):

| | Recursos | «Ahí la cámara ya se mueve» |
|---|---|---|
| `casa-creadores` | 13 | 13 |
| Prueba documental, versión B | 20 | 19 |

- El que no avisa, `0073`, está quieto de verdad. Mirados a ojo los tres más justos de la versión B: la cámara se mueve. Ningún falso visto, pero no los he mirado todos.
- Nueve trozos quietos de D360: ningún aviso (como mucho, 1,0 %; avisa desde 2 %).
- **Con cámara en mano casi nunca se podrá usar.** Sirve para fotos, trípode, láminas y documentos.

## Otras comprobaciones
- 22 casos con `paso3`, todos bien (`casos.py`): duraciones, punto, zoom fijo, listas, otro estilo, junto a `SUENA`, cortada por un `FALLO` o por otro recurso, y seis formas mal pedidas.
- `ver.py` enseña el mismo encuadre que el render: 1,1 px de diferencia como mucho, a media resolución.
- `hoja_recursos.py` avisa de una foto de 1280×722 y de un plano en movimiento, y no de la piscina.

## Dudas
- La orden de `sintesis_documental.md` para pasar una foto a clip la oscurece 2 niveles de 255. La nueva no (0,04 como mucho) y va en el texto para el Mac. **La foto de `antes_1` y `despues_1` está hecha con la vieja**: igual en los dos, no afecta a la comparación.
- Una foto de 4000×2256 tardó 29 s en pasar a clip y llegó a ocupar unos 3,4 GB de memoria: de una en una.
- No se ha probado en un documental entero. Si se pone en muchos planos seguidos, puede cansar.
- `ZOOM_REMATE` hacia fuera sigue con el filtro que tiembla. Hoy no lo usa nadie y no era de este encargo.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\recurso-deriva\`: `antes_1.mp4` y `despues_1.mp4` (grupo y foto), `antes_2.mp4` y `despues_2.mp4` (piscina), las hojas `h_1_…` y `h_2_…` (arriba antes, abajo después) y los programas con que se ha medido.
- `out\recurso-deriva` y `out\recurso-deriva-casos`: los proyectos de la prueba (760 MB). Se pueden borrar, con `estudio\src\videos\recurso-deriva`.
- La comprobación reescribió el plan de `out\documental-prueba\A`. Está rehecho con los ajustes de antes (vuelve a tener sus 4 recursos partidos); su MP4 no se ha tocado.
