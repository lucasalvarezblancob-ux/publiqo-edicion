# Fuera de momento: texto para `reto.md`, `CONTEXTO.md` y `vlog.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/reto_fuera-de-momento.md`. **Sustituye a B2 de `para_redactar/sintesis_reto.md`.**

Sin id G: funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `{"momento": "luego" \| "antes"}` al final de un recurso de `BROLL` (`plan.py`) | no existía | solo si se pide | quitarlo |
| `MOMENTO_BORDES` (`ajustes.py` del creador) | no existía | 0: los bordes no se oscurecen | dejarlo en 0 |

**La regla antigua, en una frase**: lo que no es de ese momento va siempre marcado, sin decir cómo y sin pieza que lo hiciera.

## 1. `base/refs/dinamicos/estilos/reto.md`, Textos

- **Hoy dice**: «- **Material fuera de su sitio, siempre marcado** (4 de 7): «COMING UP:» con viñeta, «EARLIER…» desaturado con la música
  cortada, archivo ajeno dentro de una página de YouTube (jjw ×2), recuerdo en B/N entre dos destellos (mrbeast ×2).»
- **Qué se ve ahora**: 4 de 7 refs, 2 canales.
  - jjw-diamond (`aSV2zd-qch0`): COMING UP en 0:50.25, 1:37.76, 1:44.60, 4:15.79 y 5:30.03; EARLIER en 2:09.20, 6:50.81 y 9:50.99.
  - jjw-rhea (`11WwqobM_RE`): COMING UP en 0:52.92, 3:55.60, 15:30.66, 16:39.77 y 17:08.89; EARLIER en 20:55.85 y 25:55.02.
  - mrbeast-extremos (`gTKS8SAwUzE`): COMING UP en 1:26.35. mrbeast-trap (`3RmOvxilbPM`): COMING UP en 0:09.31; EARLIER en 12:46.93, 15:30, 16:01.56, 18:18.16 y 19:59.10.
  - Medida en 6 etiquetas: arriba a la izquierda, a un 1,7–3,2 % del lado; mayúscula del 4,9–5,8 % del alto. Entra y sale con el corte.
  - El contador se quita mientras dura y vuelve después, mirado en 4 sitios: jjw-diamond 6:50 (1.355 → EARLIER → 1.355) y 5:30 (700 → COMING UP → 726);
    mrbeast-trap 15:30 y 16:01 (9 → EARLIER → 9).
- **Regla propuesta** (se añade al final de esa viñeta):

  «**Cómo se pide**: en el propio recurso, `(ancla, clip, segundo, duración, {"momento": "luego"})` o `"antes"`. Escribe MÁS ADELANTE o ANTES (COMING UP / EARLIER en
  inglés) arriba a la izquierda, de corte a corte y sin sonido.
    - **Cuándo**: la voz nombra algo que no se está viendo y que está grabado: «la sacaremos en un rato», «no he durado ni una ronda». Donde más falta hace es
      cuando el plano de después es del mismo sitio y con la misma gente: sin la palabra, parece la misma escena.
    - Si contesta a una pregunta, 1–2,5 s (jjw-rhea 16:39.77, 17:08.89 y 20:55.85). Para presentar lo que viene, 3–5 planos de 1 s en una lista, con una sola palabra
      para todos: el `{"momento": …}` va detrás de la lista.
    - Un adelanto no enseña quién gana ni cómo acaba, y lo que se adelanta tiene que llegar: si no, `paso3_plan.py` avisa.
    - Mejor otro trozo de esa escena que el que sale en su sitio. Si es el mismo, `REPETIR_OK`: la regla de no repetir sigue igual.
    - `"texto"` cambia la palabra («AYER», «EL PRIMER DÍA», otro idioma).
    - El marcador de juego se quita solo mientras dura: su número es de ahora.
    - Se mira en `hoja_textos.py`: en un plano cerrado, la cabeza de quien está a la izquierda cae justo debajo de la palabra. Se baja el encuadre o se abre.»
- **Qué código la aplica**: `BROLL` en `paso3_plan.py` y `Momento` en `Juego.tsx`.

## 2. `base/refs/dinamicos/CONTEXTO.md`, «Reglas del estudio de estilos (G006)»

- **Hoy dice**: «vídeo pasado del canal se distinguen (look de recuerdo, desaturado, etiqueta, o tarjeta de reproductor de YouTube).»
- **Qué se ve ahora**: lo del punto 1.
- **Regla propuesta** (se añade detrás de la cita): «La etiqueta ya está hecha: `{"momento": "luego"}` o `"antes"` al final del recurso de `BROLL` (`estilos/reto.md`, Textos).»
- **Qué código la aplica**: el mismo.

## 3. `base/refs/dinamicos/estilos/vlog.md`, Textos, material de otro momento (A40 de `sintesis_vlog.md`)

- **Hoy dice** (el texto propuesto): «**Qué código la aplica**: ninguno por plano todavía (propuesta `recuerdo`, sin aplicar).»
- **Regla propuesta** (sustituye a la cita): «**Qué código la aplica**: la palabra, `{"momento": "antes"}` en `BROLL`. El color apagado sigue sin hacerse (propuesta `recuerdo`).»

## 4. `base/refs/dinamicos/estilos/reto.md`, «Construidas en v4.24»

- **Hoy dice**: «> `HUECOS_MUSICA` / ventanas `{"seco": True}` (paso6_musica.py).»
- **Regla propuesta** (se añade detrás de la cita): «`{"momento": …}` en un recurso de `BROLL` (2026-12-25).»
- **Qué código la aplica**: ninguno, es la lista de lo que hay.

## Por decidir (Lucas)

- **¿Bordes oscuros además de la palabra?** Las referencias nunca ponen la palabra sola: oscurecen los bordes en los adelantos y apagan el color en los recuerdos. La viñeta está escrita en tu
  regla del color entre lo que no se toca sin pedirlo, así que he dejado solo la palabra. Antes/después: `despues_cava.mp4` y `decidir_bordes_cava.mp4` (en esa escena, que ya es oscura, apenas se nota). Se enciende con `MOMENTO_BORDES = 0.45` en
  tu `ajustes.py`.
- **¿La palabra en blanco o con tu letra?** Va en blanco y con la letra del marcador (Montserrat), porque es una marca de juego como él y en las referencias COMING UP va siempre en blanco.
  Tu regla de los rótulos pide Anton y lima. La he leído como la de los textos que cuentan algo, no la de esta marca; si la quieres también aquí, hay que cambiarlo en `Momento` (`Juego.tsx`)
  y en su caja (`comun.py`): no hay ajuste.
