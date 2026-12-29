# Golpe a la cara que calla: texto para `vlog.md` y `SKILL.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/vlog_golpe-reaccion.md`. **Sustituye a B1 de `para_redactar/sintesis_vlog.md`** y completa su A26.

Sin id G: `REACCIONES` funciona en cualquier estilo, pero sin pedirla no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `REACCIONES` en `plan.py` | no existía | vacía; solo si se pide | quitar la línea |

**La regla antigua, en una frase**: el golpe de zoom solo iba sobre una frase, y la cara callada se hacía a mano con un `BROLL` del mismo instante.

## 1. `base/refs/dinamicos/estilos/vlog.md`, Dinamismo, a quién va el golpe

- **Hoy dice**: nada de cómo se pide. Va detrás de la viñeta «El golpe va a la cara que calla…» (A26).
- **Qué se ve ahora**: 10–11 de 15 refs, 6 canales: `U55U4bwly0M` 0:59,88 · `wB0DI4y5iv0` 1:39,60 · `D_qSXDLKocE` 1:49 · `4-VPvXju2qI` 7:38,29 · `269pfqKCG6E` 10:01,27.
- **Regla propuesta** (se añade):

  «- **Cómo se pide**: `REACCIONES = [(ancla, segundos)]` en `plan.py`, también en una pieza `V`. 0,5–1,6 s, mudo, a ×1,65 y vuelta a ×1,0.
    - Con varias caras, `paso3_plan.py` dice dónde está cada una; se copia el punto: `(ancla, 1.2, {"cx": 1884, "cy": 681})`.
    - Se elige en el registro visual (`aporta: reaccion`), donde la cara sea pequeña y el gesto se pierda en el plano general. Si ya es grande o la cámara se le echa encima, no cabe y lo dice.
    - Se mira con `ver.py` al principio y al final: que no quede media cara de otro en el borde.
    - `"z"` llega a ×1,8. Nunca pegado a otro golpe ni en un momento serio.»
- **Qué código la aplica**: `paso3_plan.py` (`REACCIONES`).

## 2. El mismo archivo, A26 de `sintesis_vlog.md`

- **Hoy dice** (el texto propuesto en A26): «Al ×3, solo chiste o susto y con bruto que lo aguante (rh-hotel, 1 cada 2 min).»
- **Regla propuesta** (sustituye a la cita): «En las refs llega a ×3 en el chiste o el susto (rh-hotel, 1 cada 2 min); nuestro motor se para en ×1,8.»
- **Por qué**: escrito como estaba, pide algo que el motor no da. Su «Qué código la aplica» pasa a ser `REACCIONES`.

## 3. El mismo archivo, «Piezas del motor que faltan»

- **Hoy dice**: «`VAIVENES` y `ZOOM_REMATE` (dinamica.py), `VACIOS` y»
- **Regla propuesta** (sustituye a la cita): «`VAIVENES` y `ZOOM_REMATE` (dinamica.py), `REACCIONES` (paso3_plan.py, 2026-12-25), `VACIOS` y»
- **Qué código la aplica**: ninguno, es la lista de lo que hay.

## 4. `SKILL.md`, paso 4 (Plan → `plan.py`)

- **Hoy dice**: «frases fuertes y zooms (`FUERTES`, `ENTRADAS`), cifras (`DATOS`)»
- **Regla propuesta** (sustituye a la cita): «frases fuertes y zooms (`FUERTES`, `ENTRADAS`; `REACCIONES`: golpe a la cara que calla, sin frase), cifras (`DATOS`)»
- **Qué código la aplica**: `paso3_plan.py`.

## Por decidir (Lucas)

- **¿Más de ×1,8?** Las refs llegan a ×3–4 en el chiste. Su regla dice «más de ×2 solo para un detalle que lo merezca», así que no se ha subido. Yo lo dejaría así: a ×1,8 el gesto ya se lee.
