# Lo que la cara calla, sobre su cabeza: texto para `CONTEXTO.md`, `preferencias.md` y `SKILL.md` (2026-12-26)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/dinamicos_comentario-en-cabeza.md`. **Sustituye a B3 de `para_redactar/sintesis_dinamicos.md`** y completa `vlog_nombre-en-cabeza.md`.

Alcance global, sin id G: funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `"dice": True`, junto a `"cabeza": True`, al final de un `TRK` | no existía | 1–3 palabras que esa persona calla, sobre su cabeza, desde 0,5 s | borrar esa línea de `TRK` |

**La regla antigua, en una frase**: lo que alguien callaba solo se podía escribir en una nota (`NOTAS`), abajo y sin decir de quién era.

## 1. `base/refs/dinamicos/CONTEXTO.md`, «Textos y títulos», «Color por función»

- **Hoy dice**: «blanco en minúsculas
  entre *asteriscos* = comentario del editor (Plex).»
- **Qué se ve ahora**: sobre la cabeza, 3 de 15 refs de dinámicos y 1 de vlog, 2 canales:
  - Rubén Holgado: `zViswHE1zTo` 8:02,98 y 8:03,58; `IZlB9E1scL4` 1:23,72 · 3:55,7 · 9:00,1 · 21:48,07 · 22:38,26; `8cKZWMFUVaM` 11:08,87.
  - Plex: `wB0DI4y5iv0` 5:40,70 (vlog).
  - Otras 2 de Plex lo pegan a la persona, pero en la barbilla o el cuello: `hL1PE7EzghM` 9:29,20 y `H60gIOBl-PM` 12:16,37.
- **Regla propuesta** (se añade detrás de la cita): «Lo que una persona calla va sobre su cabeza, en minúsculas y sin asteriscos (Rubén Holgado, Plex): `TRK` con `{"cabeza": True, "dice": True}`.»
- **Qué código la aplica**: `paso3_plan.py` y `Nombre` en `Graficos.tsx`.

## 2. `base/preferencias.md`, «Las notas del editor son propuestas» (≈ 525)

- **Hoy dice**: «Las **notas del editor** son propuestas: se le
  enseñan antes de darlas por buenas.»
- **Regla propuesta** (se añade detrás de la cita, como viñeta nueva):

  «- **Lo que la cara calla, sobre su cabeza** (`TRK` con `{"cabeza": True, "dice": True}`): «mentira», «no sé yo...». Para quien no contesta a una pregunta o pone una cara que ya lo dice todo.
    - De 1 a 3 palabras y de 0,5 a 1,5 s, dentro de un solo plano.
    - Mejor con un golpe de `REACCIONES` a la vez. En plano general se lee, pero gana menos.
    - Dos caras seguidas, cada una con la suya, montan un diálogo.
    - Es una propuesta, como las notas: `paso3_plan.py` las lista al final y el creador aprueba cada una.
    - Nunca una burla, ni en un momento serio, ni algo que la persona no firmaría.
    - Después, siempre, `hoja_seguimiento.py`: una réplica en la cabeza de otro es peor que ninguna.»
- **Por qué**: es poner palabras en boca de alguien. El programa comprueba el sitio y la duración, no si tiene gracia o molesta.
- **Qué código la aplica**: `paso3_plan.py`. Avisa con `AVISO RÉPLICA`. No la pone si dura menos de 0,5 s, si no cabe sin tapar una cara o si cae en un tramo tranquilo.

## 3. `base/preferencias.md`, «Color por función» (≈ 102)

- **Hoy dice**: «blanco en minúsculas entre *asteriscos* =
  comentario del editor.»
- **Regla propuesta** (sustituye a la cita): «blanco en minúsculas entre *asteriscos* = comentario del editor; sin asteriscos y sobre una cabeza = lo que esa persona calla.»
- **Qué código la aplica**: `Nombre` en `Graficos.tsx`.

## 4. `SKILL.md`, paso 4 (texto de `vlog_nombre-en-cabeza.md` § 5)

- **Hoy dice** (texto propuesto allí): «el de una
  persona, sobre su cabeza y sin flecha, con `{"cabeza": True}`;»
- **Regla propuesta** (se añade detrás de la cita): «lo que esa persona calla, igual y con `"dice": True`: propuesta que aprueba el creador;»
- **Qué código la aplica**: `paso3_plan.py`.

## Por decidir (Lucas)

- **¿Cuántas por vídeo?** Rubén pone 5 en 26 minutos (`IZlB9E1scL4`). Yo pondría de 2 a 4, y ninguna si no hay una cara que lo pida.
- **¿Un color por persona?** En `zViswHE1zTo`, una de las dos va en el color de esa persona y la otra en blanco. Yo las dejaría en blanco: aquí el color de acento es para datos y nombres.
