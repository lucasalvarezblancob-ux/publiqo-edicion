# planos — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Son avisos y un campo nuevo en el registro visual: no cambian cómo sale un vídeo (`video.json` es idéntico) y no llevan ajuste G.

## Para Lucas, en dos líneas
Antes de darte un vídeo, la edición revisa ahora también las imágenes que van encima de tu voz: avisa si no enseñan nada, si no tienen que ver con lo que dices o si ya habían salido.
En Casa de creadores encuentra los seis planos malos de la primera versión; de cada cuatro avisos, uno sobra, así que hay que mirarlos antes de quitar nada.

## Qué se ha cambiado y dónde

| Archivo (en `plantilla/herramientas/montaje/`) | Cambio |
|---|---|
| `planos_vacios.py` | Revisa también los recursos, los planos con cara y los repetidos. Usa el campo `aporta`; si el registro no lo tiene, lo deduce de los campos de siempre |
| `descartes.py` | Lo gracioso sin usar sale aunque tenga nota baja; lo que no aporta nada ya no sale |
| `plantilla_video/plan.py` | Línea `VACIOS_OK`, con las formas de dejar algo a propósito |
| `ENCARGO_REGISTRO_VISUAL.md`, `base/preferencias.md` y `SKILL.md` | **Sin tocar.** El texto está en `_repaso/para_redactar/planos.md` |

**`aporta`** dice qué se lleva quien ve ese trozo sin sonido: `accion`, `reaccion`, `habla`, `dato`, `gracia`, `sitio` o `nada`.

Los avisos de `planos_vacios.py`:
- `NADA`: no se ve nada mientras suena la voz (pared, barrido, cámara pegada al cuerpo).
- `SOBRA`: la cara se va antes del corte o tarda en llegar. Se recorta.
- `RECURSO`: no enseña nada, o es flojo.
- `NO NOMBRA`: enseña un sitio del que no se habla. No avisa si el plano es bonito (nota 3).
- `SE PARECE`: el mismo clip, con la misma imagen, otra vez.
- `SIN MIRAR`: clips sin registro visual. Antes se los saltaba sin decirlo.

**Lo que se deja a propósito** va en `VACIOS_OK`, siempre con motivo: por minuto, por trozo de bruto o de un ancla a otra («enseña la casa»). Lo marcado como `gracia` no sale nunca.

## La prueba

El vídeo entregado ya no tiene los planos malos de la v1, así que se volvieron a poner en un proyecto aparte, `banco/out/planos-v1/`. Los minutos cambian respecto a los del encargo, que son de la v1.

| Plano del encargo | En la prueba | Antes | Ahora |
|---|---|---|---|
| Muro sobre «la casa principal» | 0:33.9 | no | `RECURSO` |
| Pista vacía | 12:38.9 | no | `RECURSO` |
| Media cara con pared | 16:43.9 | no | `SOBRA` |
| Barrido | 18:28.5 | sí | `NADA` |
| Natación ×3 | 0:10.4, 3:15.8 y 20:41.1 | no | `SE PARECE` |
| Mesa ×3 | 0:09.3, 0:09.9 y 20:00.2 | no | `SE PARECE` |

**Cuántos avisos sobran.** Las dos herramientas con el mismo registro visual y el mismo montaje. Los he juzgado yo, mirando los fotogramas:

| `planos-v1` | Avisos | Con razón | Discutibles | Falsos |
|---|---|---|---|---|
| Antes | 27 | 10 (37 %) | 3 | 14 |
| Ahora | 34 | 21 (62 %) | 5 | 8 (24 %) |

- **Recorrido de la casa**, de 0:43 a 1:59: 12 avisos con la herramienta de antes y la primera versión del registro (los ~13 del encargo), 7 con el registro definitivo y **6 ahora**: 2 falsos, 1 discutible y 3 planos casi negros. Diciendo «enseña la casa» en `VACIOS_OK`, quedan 3. Parte de la mejora viene del registro, no de la herramienta.
- **Se dejan de avisar 12 cosas** de las de antes: 9 eran falsas, 1 discutible y 2 buenas, las dos de 1 s o menos (6:17.9 y 13:45.4).
- **Reset** (segundo vídeo del banco): 0 avisos. Antes, 2, los dos falsos.
- **Casa v2, la entregada**: 29 avisos. Entre los buenos, un móvil que tapa la cámara (10:53.7), un brazo (12:08.8) y la cara de Lucas en negro (20:16.5).
- **Registros viejos, sin `aporta`**: 27 avisos en `planos-v1` y 24 en la v2. Siguen saliendo los seis casos.
- **Sin ningún registro**: no falla; saca los repetidos y dice `SIN MIRAR`.
- **Documental** (`recurso-suena` y `recurso-deriva`): 0 avisos y ningún error. No tienen registro visual, así que solo se ha probado lo repetido.
- **`VACIOS_OK`**: las tres formas funcionan y, sin motivo, avisa y no cuenta.
- **`descartes.py`**: 5 momentos graciosos más en la lista y ninguno perdido.

## Los cuatro filtros

1. **Respaldo: sí.** Lucas lo corrigió por escrito dos veces: «Paredes» (2026-11-15) y «Ningún trozo de bruto sale dos veces» (2026-11-17). En las refs:
   - El recurso que falla no enseña lo que se dice en 4 vlogs de 3 canales: `B2tHR9sf0ms`, `7qGh-XHnuwI`, `4-VPvXju2qI` y `D_qSXDLKocE`.
   - 13 de 15 vlogs no tienen ni un detalle sin nombrar.
   - Repetir se nota como relleno en 3 vlogs de 3 canales y 2 documentales. Alessio no repite ningún plano en el cuerpo (`USAb2UK3RBQ`).
2. **Sale mejor: sí.** Cinco trozos de la v1 y su arreglo de la v2, a 1080p, con su voz y en movimiento: fachada en vez de muro, un golpe de tenis en vez de la pista vacía, la mesa comiendo en vez de casi toda la pared, sin barrido y sin mesa doble. Los arreglos ya los había hecho la v2; lo nuevo es que la herramienta los pide sola.
3. **No contradice nada: sí.** Revisados `preferencias.md`, los de `personal/` y `out/REGISTRO.md`. Un borrador chocaba con «si no hay nada de eso, un plano bonito del sitio» y se corrigió: esos planos no dan aviso.
4. **Se deshace: sí.** `git checkout` de los tres archivos. Como solo avisan, ningún vídeo cambia. Los registros con `aporta` valen también para la herramienta vieja.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/planos/`:
- **`antes.mp4` y `despues.mp4`** (22,5 s cada uno), y sus hojas `hoja_antes.jpg` y `hoja_despues.jpg`.
- `vacios_planos-v1.jpg`: la hoja que hace la herramienta con sus avisos.
- `perdidos.jpg`: los 12 avisos que ya no da.
- `salida_vieja_*.txt` y `salida_final_*.txt`: las listas de antes y de ahora. `salida_sincampo_*`, `salida_ok_*` y `salida_sinregistro_*`: las otras pruebas.
- `visual/` y `visual_reset/`: los 73 registros con `aporta`. `ENCARGO_REGISTRO_VISUAL.md`: el encargo con el que se hicieron.

## Lo que hay que saber
- **Está afinado con el mismo vídeo con el que se ha probado.** La definición de `aporta` y los segundos mínimos se ajustaron mirando casa-creadores. Reset es una persona sentada: casi no pone a prueba nada. En el próximo vlog hay que volver a contar los avisos falsos.
- **Los falsos que quedan** son casi todos del registro, no de la herramienta: un gesto de natación apuntado como `nada` (5:13.0), la broma del pantalón que debía ser `gracia` (21:27.3) o un barrido que sí llega a algo (18:39.9).
- **Lo que no ve**: un latigazo de menos de 0,35 s en un corte y clips distintos que se parecen (dos de la misma piscina). Se probó a apretar más los principios y finales: 4 avisos más, casi todos falsos, y seguía sin ver el latigazo. Descartado.
- **Un fallo que queda en la v2 entregada** y que no avisa: en 16:45, al acabar el plano de la mesa, el recurso termina con un torso delante y la toma siguiente empieza con unos 0,3 s de pared. Se arregla entrando medio segundo más tarde.
- **La hoja con fotos tarda**: 3 min con la máquina ocupada por otro trabajo. Abriendo cada bruto tres veces, como antes, eran 6,5 min con la misma carga; las imágenes salen idénticas. La lista sola (`--sin-hoja`), unos 5 s.
