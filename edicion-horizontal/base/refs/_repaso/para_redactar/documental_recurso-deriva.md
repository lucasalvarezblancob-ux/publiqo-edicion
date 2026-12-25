# Lo quieto se mueve despacio: texto para `documental.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/documental_recurso-deriva.md`. **Sustituye a B4 de `para_redactar/sintesis_documental.md`.** Las citas son de la parte A de ese archivo,
no del `documental.md` de hoy.

Documental está aislado: no lleva id G. `{"deriva": …}` funciona en cualquier estilo, pero sin pedirla no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `{"deriva": "dentro"}` o `"fuera"`, al final de un recurso de `BROLL` | no existía | solo si se pide | quitarla de ese recurso |
| `DERIVA`: recorrido hasta 2,5 s, hasta 3,5 s y más largo | no existía | `(1.04, 1.05, 1.06)` | no hace falta: sin pedirla no actúa |

`DERIVA` se puede cambiar en `ajustes.py` del creador o en el estilo. El programa no pone tope: las refs llegan a ×1,08.
**La regla antigua, en una frase**: todo recurso iba quieto, y una foto se quedaba congelada.

## 1. § 7, primer punto

- **Hoy dice**: «- La foto va **quieta** si es la prueba, el remate o si algo se mueve encima (una flecha, quien presenta). El motor aún no sabe mover un recurso despacio sin que tiemble.»
- **Qué se ve ahora**: en 10 de 13 refs (6 canales) lo quieto se mueve, con un recorrido parecido dure lo que dure. De las fichas, sin volver a medir:
  - `5JCOqYdS9PY`: 73 de 88 fotos hacia dentro, ×1,059 de mediana, duren 1,1 u 8 s. En 12:48,52, hacia fuera: «full recovery».
  - `7tZRasU_hYQ` 4:23,06: 105 de 126 tomas fijas, ×1,042 de mediana.
  - `_wBlfJuC9SM` 15:34,93: 48 de 50 fotos y láminas, en línea recta y más rápido (1,5–5,4 %/s).
  - `M3oT3-4sSOY` 11:44,03: 55 planos de trípode; aquí, hacia fuera, la despedida.
  - `uWallOyZvn0` 5:04,67: hacia fuera, 0,55 %/s. `rAUxjX23euE` 8:11,04: 11 fotos, ×1,02–1,09.
- **Regla propuesta** (sustituye a la cita):

  «- **Una foto o un plano de trípode se mueve despacio**: `(ancla, clip, segundo, duración, {"deriva": "dentro"})`, o `"fuera"`. El recorrido lo pone el motor (×1,04–1,06 según dure), recto y sin frenada.
    - **Dentro**: mirar a uno, o una amenaza. **Fuera**: el grupo, la despedida, el alivio o la pérdida.
    - Hacia un punto, `(None, cx, cy)` delante: `(ancla, clip, segundo, duración, (None, cx, cy), {"deriva": "dentro"})`. En una lista, dentro de cada plano: `(clip, 14.2, 2.0, {"deriva": "fuera"})`.
    - **Quieta** si es la prueba, el remate o si algo se mueve encima (una flecha, quien presenta).
    - Si en el plano ya pasa algo (agua, alguien nadando), apenas se nota: no hace falta.
    - Si `hoja_recursos.py` da `AVISO DERIVA`, se quita, se busca un trozo quieto o una foto más grande.»
- **Qué código la aplica**: `paso3_plan.py` (`DERIVA`), `dinamica.py` (el zoom que no tiembla) y `hoja_recursos.py` (los avisos).

## 2. § 7, segundo punto

- **Hoy dice**: «- Una foto no entra como recurso: se pasa antes a clip (`ffmpeg -loop 1 -i foto.jpg -t 8 …`).»
- **Qué se ve ahora**: probado con una foto suya de 4000×2256. Sin decirle el color y el redondeo, el clip sale 2 niveles de 255 más oscuro; con la orden de abajo, igual que la foto.
- **Regla propuesta** (sustituye a la cita):

  «- Una foto no entra como recurso: se pasa antes a clip, **a su tamaño**, sin reducirla, y de una en una (unos 30 s y 3–4 GB de memoria con 4000×2256):
    `ffmpeg -loop 1 -framerate 30 -i foto.jpg -t 8 -vf "scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p" -c:v libx264 -preset veryfast -crf 14 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv foto.mp4`»
- **Qué código la aplica**: ninguno, es una orden a mano. Con un ancho o un alto impar, `libx264` no la acepta: se recorta 1 px antes.

## 3. § 7, último punto

- **Hoy dice**: «- A un vídeo con cámara o animal en movimiento no se le añade zoom nunca.»
- **Regla propuesta** (se añade detrás): «`hoja_recursos.py` lo avisa si se mueve la cámara; si lo que se mueve es el animal, no: hay que mirarlo.»
- **Qué código la aplica**: `hoja_recursos.py` (`camara`).

## Para que no parezca que se contradice

`base/preferencias.md` § Ritmo dice «Nada de zoom lento sostenido». Es la regla de quien habla a cámara y **no se toca**. Si se quiere dejar claro, basta una frase en § 7 de `documental.md`: «Esto es para recursos quietos; a quien habla, nunca.»

## Por decidir (Lucas)

Nada. No toca ninguna frase suya. Si el movimiento le parece poco o mucho, es un solo ajuste, `DERIVA`.
