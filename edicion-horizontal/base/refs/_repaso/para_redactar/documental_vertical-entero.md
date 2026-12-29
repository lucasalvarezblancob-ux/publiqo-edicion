# Un vídeo de móvil sale entero: texto para `documental.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/documental_vertical-entero.md`. **Sustituye a B5 de `para_redactar/sintesis_documental.md`.** La cita del punto 1 es de la parte A de ese
archivo, no del `documental.md` de hoy.

Documental está aislado: no lleva id G. `{"entero": True}` funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `{"entero": True}`, al final de un recurso de `BROLL` | no existía | solo si se pide | quitarlo de ese recurso |
| `ENTERO_LADOS`: desenfoque (parte del alto) y luz de los lados | no existía | `(0.03, 0.8)` | no hace falta: sin pedirlo no actúa |

`ENTERO_LADOS` se puede cambiar en `ajustes.py` del creador o en el estilo: luz 1 = la del clip; 0 = lados negros.
**La regla antigua, en una frase**: todo recurso que no era 16:9 se recortaba al centro.

## 1. `documental.md` § 7, tercer punto

- **Hoy dice**: «- **Clips verticales o 4:3** (móvil, redes, archivo): enteros, con los lados desenfocados del propio clip (Casual Geographic, en los cuatro). El motor los recorta al centro, así que se hace antes una copia `_h`: `ffmpeg -i in.mp4 -filter_complex …`» (con la orden entera detrás: se quita también).
- **Qué se ve ahora**: 5 de 5 refs miradas no recortan (2 canales).
  - Casual Geographic, sobre su desenfoque: `5JCOqYdS9PY` 3:34 (68 planos según la ficha), `JmPv79OiIug` 2:48 (61), `qc5nK6_9VBs` 17:56 (22) y `ALs7qzmTrgo` 17:50.
  - Ze Frank, `1UAPjmFD6Go` 5:37: un 4:3 con los lados negros.
  - Medido en 7 fotogramas de Casual Geographic: desenfoque del 1,5 al 7 % del alto. En 5, los lados llevan la luz del clip; en 2, ×0,55. Se ha puesto ×0,8 por criterio, no por mayoría.
- **Regla propuesta** (sustituye a la cita):

  «- **Clips verticales o 4:3** (móvil, redes, archivo): enteros, con los lados desenfocados del propio clip: `(ancla, clip, segundo, duración, {"entero": True})`. En una lista, dentro de cada plano. Sin pedirlo, el motor los recorta al centro, y de un vertical queda menos de un tercio.
    - Si el sujeto cabe en una franja, llena más una copia `_h` recortada a su altura (`preferencias.md`, § Lecciones técnicas).
    - Va sin zoom. Si está quieto, se puede juntar: `{"entero": True, "deriva": "dentro"}`.
    - Encima no van un rótulo con flecha (`TRK`), un resalte (`FOCOS`) ni un texto por detrás de la persona (`DETRAS`): el programa se para y lo dice.»
- **Qué código la aplica**: `paso3_plan.py` (`entera`), `dinamica.py` (`al_lienzo`, `ENTERO_LADOS`); `hoja_recursos.py`, `ver.py` y `hoja_textos.py` lo enseñan igual que el render.

## 2. `base/recursos.md` § 5 bis, «Shutterstock vídeo, lo aprendido», punto «Archivos»

- **Hoy dice**: «El render recorta al centro a 16:9 lo que no lo es (`hoja_recursos.py` avisa con `AVISO PROPORCIÓN`); un vertical, mejor como copia `_h` recortada a mano a la altura del sujeto (preferencias → Lecciones técnicas).»
- **Qué se ve ahora**: sigue siendo verdad; solo falta decir que existe la otra salida.
- **Regla propuesta** (se añade detrás): «Si hay que verlo todo, `{"entero": True}` al final de su `BROLL`: sale completo, sobre sí mismo desenfocado.»
- **Qué código la aplica**: el mismo. No cambia ningún vídeo, así que no lleva id G.

## 3. `base/preferencias.md` § Lecciones técnicas, 2026-11-19, «Recursos de stock que no son 16:9»

- **No se toca.** La copia `_h` sigue siendo la primera opción cuando el sujeto cabe en una franja.

## Por decidir (Lucas)

- **La luz de los lados.** Ahora, algo más oscuros que el clip (×0,8). En la mayoría de lo medido van con la misma luz (×1). Yo lo dejaría en ×0,8, porque el ojo se va antes al clip. Las cuatro opciones, en `refs/repaso/banco/pruebas/vertical-entero/aspecto_de_los_lados.jpg`.
