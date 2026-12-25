# Contador que salta: texto para `reto.md` y `SKILL.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/reto_contador-que-salta.md`. **Sustituye a B1 de `para_redactar/sintesis_reto.md`** y corrige la última línea de su A26.

Sin id G: funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| Lista en `MARCADORES` (`plan.py`) | no existía: un número por pieza | solo si se pide | quitarla, o poner un número suelto |
| `"meta"` en un marcador | no existía | solo si se pide | quitarla |

**La regla antigua, en una frase**: cada marcador enseñaba un solo número, y para contar una serie había que encadenar uno por salto, con su duración hecha a mano.

## 1. `base/refs/dinamicos/estilos/reto.md`, Progreso, «Se mueve de verdad»

- **Hoy dice** (tras A26): «se ve que falta un trozo y nadie se siente engañado. Donde hay contador, no hay zoom.»
- **Qué se ve ahora**: 4 de 7 refs, 3 canales.
  - fezz-21 (`k17LT9yvbYk`): 2:57.97, 5 → 15 · 4:01.53, 16 → 29 · 7:05.68, 12 → 25 · 9:35.28, 8 → 13. Escala medida, ×1,000 en toda la serie. Entra en 0 antes de la primera repetición y sigue puesto sobre los insertos.
  - jjw-diamond (`aSV2zd-qch0`): 5:14.95, 10 → 390, con el contador quieto encima y sin zoom.
  - jjw-rhea (`11WwqobM_RE`): 29:19.1–29:30.6: 0, 1, salto, 10, 11, 12 y 13; el 13, en amarillo, porque la meta eran 12.
  - mrbeast-trap (`3RmOvxilbPM`): desde 0:49.34, la cifra cambia en 1 fotograma y siempre mide lo mismo.
- **Regla propuesta** (se añade detrás de la cita):

  «**Cómo se pide**: una sola pieza con su lista, `MARCADORES = [(ancla, segundos, [(ancla, 1), (ancla, 2), (ancla, 15)], {"etiqueta": "flexiones"})]`.
    - Empieza en 0 (`"desde"`) y entra antes de la primera repetición. Se queda hasta que acaba la serie, también encima de los recursos.
    - **Los números son los de verdad.** Se cuentan en el bruto o se cogen de la voz; el de detrás del corte incluye lo que se ha quitado. Si no se pueden contar, no hay contador.
    - A menos de 0,2 s de un corte, la cifra cambia en el corte. Si dos caen en el mismo, manda la última.
    - Debajo, todo a ×1,0 sin pedirlo. Un golpe pedido a mano se respeta; si cae justo en un salto, `paso3_plan.py` avisa.
    - `"meta": 12` pone en amarillo lo que pasa de 12. Para que se encienda al llegar, una menos.
    - Suena un clic flojo solo donde se salta números. En las refs va mudo: `"snd": ["click", 0]`.
    - Esquina sin luz: el blanco sobre una ventana o un cielo no se lee (`"esquina": "sd"`).»
- **Qué código la aplica**: `paso3_plan.py` (`MARCADORES`), `Marcador` en `Juego.tsx` y `paso5_audio.py` (el clic).

## 2. El mismo archivo, A26 de `sintesis_reto.md`

- **Hoy dice** (el texto propuesto): «**Qué código la aplica**: `MARCADORES`, uno por salto (ver B1).»
- **Regla propuesta** (sustituye a la cita): «**Qué código la aplica**: `MARCADORES` con una lista de valores.»

## 3. El mismo archivo, «Construidas en v4.24»

- **Hoy dice**: «> **Construidas en v4.24** (se piden en el `plan.py`, ver la cabecera de `paso3_plan.py`): `DESTELLOS`, `MARCADORES`,»
- **Regla propuesta** (sustituye a la cita): «> **Construidas en v4.24** (se piden en el `plan.py`, ver la cabecera de `paso3_plan.py`): `DESTELLOS`, `MARCADORES` (con una lista, el contador que salta; 2026-12-25),»
- **Qué código la aplica**: ninguno, es la lista de lo que hay.

## Por decidir (Lucas)

- **¿Clic en el salto, o mudo?** The Fezz no lleva ningún efecto en toda la serie y Jesse James West tampoco. Lo he dejado puesto y flojo porque en el banco del
  24 de noviembre preguntaste «¿no van con efectos de sonido?». Yo lo dejaría así: solo suena en los saltos (4 en los 31 s del duelo de prueba). Está medido, no escuchado: se oye en `despues_duelo.mp4`, en 1,8 s y 8,3 s.
