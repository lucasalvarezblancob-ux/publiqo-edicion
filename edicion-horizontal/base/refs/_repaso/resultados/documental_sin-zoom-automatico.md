# sin-zoom-automatico — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Solo cambia el estilo documental; en los demás sale lo mismo que antes. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
En los documentales, los planos de recurso salen enteros: ya no pegan un salto de zoom a la mitad. Y cuando un capítulo empieza contigo, la imagen empieza quieta en vez de encogerse.
Mira `antes.mp4` y `despues.mp4` (14 s, sin sonido): fíjate en el chico del portátil, en la mesa del desayuno y en cómo apareces tú.

## Qué se ha cambiado y dónde
- `paso3_plan.py`: `RECURSO_PARTE`, los segundos desde los que un recurso se parte solo. De serie 3.2, como hasta ahora; 0 = nunca.
- `dinamica.py`: `ABRE_SECCION`, la escala del zoom hacia fuera con que abre un capítulo. De serie 1.4, como hasta ahora; 1.0 = ninguno.
- `documental.py`: los pone a 0 y a 1.0, con su porqué.
- `paso3_plan.py`, textos: las citas pasan a § 2 y § 5 y el porcentaje del aviso de entrada a «con voz seguida, 62–80 %». El comentario decía 88 % para Ze Frank; vuelto a medir es 79.

**Añadido a lo que pedía la mejora:** la lista «planos > 5 s (¿falta un recurso o un corte de escala?)» cuenta en documental solo los recursos de más de 10 s. Con los recursos enteros habría pedido justo el corte que se acaba
de quitar: en seis de las refs hay de 57 a 103 planos de más de 5 s.

**Corregido:** las notas decían que AntsCanada corta de escala «siempre en la palabra». Su ficha da cuatro motivos, y así va en la regla.

El texto está en `para_redactar/documental_sin-zoom-automatico.md` y sustituye a B2 y B3 de `sintesis_documental.md`.

## Los cuatro filtros

**1. Respaldo: sí.** Según las fichas; no he vuelto a medir los vídeos.
- **Recurso entero**: 11 de 13 refs, de 8 canales, con 8 cortes de escala o menos en todo el vídeo. BBC tiene 313 planos de 3,2 s o más y no parte ninguno. Las otras dos son de AntsCanada (81 y 25), con motivo cada uno.
- **Capítulo quieto**: 5 refs de 2 canales. Bizarre Beasts, 13 apariciones y ningún zoom al entrar; Casual Geographic ×4, 260 apariciones y ninguno, aunque ahí sale recortado sobre el recurso.
- La prueba de `banco_documental` ya lo apuntaba: la versión A tenía cuatro saltos y ninguno ayudaba.

**2. Sale mejor: sí.** La versión A de la prueba documental, con sus frases y sus planos y un capítulo puesto donde empieza él a cámara. De 0:22,3 a 0:36,0, mirado a tamaño real y fotograma a fotograma:

| | Antes | Ahora |
|---|---|---|
| Portátil (`0069`, 4,3 s) | En 0:24,63 salta ×1,29 y corta la cara del chico de la derecha | Entero: la cámara se acerca sola y él mira |
| Desayuno (`0084`, 4,9 s) | En 0:29,27 salta ×1,28 y la mesa se sale por abajo | Entero: se ven la mesa, los móviles y la gente |
| Capítulo (0:31,63) | Empieza a ×1,40 y se encoge hasta ×1,00 en 14 f, mientras llega el título | Quieto desde el primer fotograma |
| Recursos partidos en toda la pieza | 4: tres solos y uno pedido | 1, el pedido |

- En los dos sitios del salto, el cambio de tamaño de un fotograma al siguiente no pasa ahora de ×1,02, y es la cámara en mano.
- Ningún recurso se hace largo sin el salto: en los dos pasa algo dentro.

**3. No contradice nada: sí.** La frase suya que hay sobre esto es de un vlog («el zoom a lo mejor un poco más centrado en la tortuga»): el corte hacia el sujeto sigue igual en los demás estilos, y en documental cuando se
pide. Reino Selva prefiere las bases, y las bases no cambian.

**4. Se deshace: sí.** `RECURSO_PARTE = 3.2` y `ABRE_SECCION = 1.4`. Comprobado, código viejo contra nuevo:
- `casa-creadores` (vlog) y `reset-dopamina` (motion): plan, gráficos y avisos idénticos;
- la prueba documental con los valores de antes: plan y gráficos idénticos, con sus cuatro cortes y su zoom de apertura. Solo cambia la frase del aviso;
- la misma pieza puesta en estilo vlog: todo idéntico.

`comparar.py` seguirá sin decir IGUAL por las mejoras anteriores; por eso he comparado con el código de justo antes.

## Otras comprobaciones
- 14 casos, todos bien (`casos.py`): entero, pedido con `(None, cx, cy)`, demasiado corto para partirse, zoom fijo, lista, la misma toma en dos trozos, con sonido (`SUENA`), otros valores de los dos ajustes y un vaivén
  al abrir capítulo, que antes se saltaba.
- La versión B, que ya esquivaba el corte a mano, sale igual: ese truco sigue valiendo y ya no hace falta.

## Dudas
- **Los clips son mudos.** No cambia nada del sonido.
- **`(None, cx, cy)` en un recurso de menos de 3,2 s no hace nada y no avisa.** Ya pasaba. Está dicho en la regla.
- Un recurso flojo se notará más. No lo arregla este cambio: es elegir otro plano.
- Con `ABRE_SECCION = 1.0` en un estilo con cortes de escala, el capítulo abre con la escala que toque en la rotación. En documental siempre es ×1,0.
- Falta verlo en un documental entero.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\sin-zoom-automatico\`: `antes.mp4` y `despues.mp4`; `h_todo_AB.jpg` (arriba antes, abajo ahora); los fotogramas seguidos (`h_rec1_*`, `h_rec2_*`, `h_cap_*`); las medidas y los programas.
- `out\sin-zoom-automatico`: el proyecto de la prueba. Se puede borrar.
