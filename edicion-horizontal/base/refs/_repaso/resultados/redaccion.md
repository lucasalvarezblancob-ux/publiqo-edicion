# redaccion — resultado (2026-12-26)

**Veredicto: SE QUEDA, como borrador de Windows por repasar en el Mac.** Todo lo que había en `para_redactar/` (34 archivos) está en las reglas de la skill. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Las mejoras de estos días ya estaban en los programas, pero no en las instrucciones que lee Claude al editar: ahora sí, en todos los estilos y en la base.
Cada cambio que afecta a todos los vídeos se puede quitar a un solo creador con una orden, y lo he probado con los 19. **Falta que se repase en el Mac y que oigas la música.**

## Por qué lo ha escrito Windows
La redacción es del Mac, pero no ha subido nada: `git ls-remote --heads origin` no enseña `segunda-pasada-mac`, `REDACTADO.md` estaba vacío y lo último de `main` es del 17 de diciembre a las 23:07.
Son más de 12 horas, así que tocaba escribirlo aquí.

## Qué se ha cambiado y dónde

El detalle, línea a línea y con el archivo del que sale cada cosa, en `_repaso/REDACTADO.md`.

| Archivo | Tamaño antes → ahora | Qué lleva |
|---|---|---|
| `base/CAMBIOS_GLOBALES.md` | 10,4 → 15,2 KB | G013 a G019 |
| `base/preferencias.md` | 89,5 → 96,9 KB | recursos, música, letra mínima, `PANEL`, `ABRE`, réplicas sobre la cabeza |
| `SKILL.md` | 45,7 → 47,4 KB | pasos 3 a 7; `revisar_final.py` ya es obligatorio antes de entregar |
| `base/recursos.md`, `base/intros.md` | +2 % y +1 % | botones, giro de DJI, cartela de día, tráiler |
| `ENCARGO_REGISTRO_VISUAL.md` | — | el campo `aporta` |
| `dinamicos/CONTEXTO.md` | 22,3 → 25,2 KB | cifras contadas uno a uno y lo que añade la segunda pasada |
| `vlog.md` | 53,0 → 58,7 KB | síntesis y sus seis mejoras |
| `reto.md` | 38,3 → 42,7 KB | síntesis y sus tres mejoras |
| `motion.md` | 31,3 → 38,5 KB | síntesis y sus ocho mejoras |
| `documental.md` | 18,0 → 27,4 KB | reescrito entero, con sus cuatro mejoras |
| `LEEME.md` de estilos, `estudio/CONTEXTO.md`, `INTROS_corta_vs_explicativa.md` | poco | referencias y música |
| `vlog.py`, `reto.py` | — | un comentario cada uno; ningún número |

`motion.md` (+23 %) y `documental.md` (+52 %) pasan del 15 % que se pedía a las síntesis: además de la síntesis llevan ocho y cuatro mejoras, y el documental viejo se puso en duda entero.

**Cuando dos textos decían cosas distintas**, manda el más nuevo: las mejoras ganan a la síntesis, y `global.md` gana a `reto_musica-objetivo.md` y a `banco_documental.md` 1.4.
Cinco mejoras cambiaban la misma frase del paso 4 de `SKILL.md`: están las cinco juntas.

## Los cuatro filtros

1. **Respaldo.** No hay ninguna regla nueva mía: cada una trae sus referencias o la frase de Lucas en su `resultados/*.md`, y todos dicen SE QUEDA. Lo que era PROPUESTA (la voz que entra antes que su imagen, los bloques 3 y 4
   del banco documental) y los apartados «Por decidir» no se han escrito como regla. En G013 he quitado dos referencias que el recuento nuevo no sostiene; quedan cuatro vídeos de tres canales.
2. **Antes y después.** Aquí es texto, no vídeo: `refs/repaso/banco/pruebas/redaccion/antes/`, `despues/` y `cambios.diff`.
   - De 864 frases por pasar, 734 están al pie de la letra. Las otras 130 las he mirado en la lista (`cobertura.txt`): están con otras palabras, juntas con otra o sustituidas por una mejora posterior.
   - Ninguna frase de Lucas se ha perdido. Tampoco hay rutas rotas, tablas descuadradas ni párrafos repetidos.
3. **No contradice lo aprobado.** Las decisiones de Lucas siguen igual. Lo que choca con una regla suya se queda en pregunta: el color en los apartes, los saltos a la misma escala, los golpes de más de ×1,65.
4. **Se puede deshacer.** `deshacer_cambio.py` lee los 19 cambios. En una carpeta de prueba, con un creador inventado, los he deshecho y vuelto a poner uno a uno: escribe el valor de antes y, al volver, no deja nada.
   También he cargado el motor con los siete nuevos deshechos: lee los valores de antes. Si el creador ya tenía el suyo, lo respeta y lo dice. La salida, en `deshacer.txt`.

## Cada regla con su código, y al revés
- **De la regla al código**: todos los nombres y programas que citan los textos nuevos existen (`cruce.txt`).
- **Del código a la regla**: cinco ajustes no salían en ningún sitio (`PANEL_ANCHO`, `PANEL_ENTRA`, `MOMENTO_BORDES`, `SUENA_DB`, `ENTERO_LADOS`). Ya salen.
- **Se quedan sin regla** `BOTON_ESC` y `CAJAS`: son de antes de la segunda pasada y no los he tocado.
- En `vlog.py` y `reto.py`, el comentario de `MUSICA_OBJETIVO` decía «no cambia nada». Desde G017 sí cambia: corregido.

## Cómo se deshace
- Un cambio global, para un creador: `PY herramientas/montaje/deshacer_cambio.py <creador> G013` (a G019); con `--volver`, vuelve.
- La redacción entera: recuperar esos archivos de la revisión `550053e`, la última antes de esta unidad. El código no se mueve.

## Dudas, para el Mac o para Lucas
- **Los apartes sin color.** He escrito que se le proponen al creador la primera vez y que no se ponen solos hasta que diga que sí, porque la regla del color es suya. Falta su respuesta.
- **La música** (G017) está medida, no escuchada.
- **`documental.md`** es casi nuevo y solo se ha probado en trozos de 72–81 s. Es el que más conviene leer entero en el Mac.
- **`SKILL.md`, paso 4**, es ya una frase muy larga. Funciona, pero en el Mac se podría partir en una lista. No lo he hecho para que se vea bien qué ha cambiado.
