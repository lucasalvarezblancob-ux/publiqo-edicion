# Nombre de una persona sobre su cabeza: texto para `vlog.md`, `preferencias.md` y `SKILL.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/vlog_nombre-en-cabeza.md`. **Sustituye a B5 de `para_redactar/sintesis_vlog.md`.**

Sin id G: sin la opción, los `TRK` salen como antes.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `{"cabeza": True}` al final de un `TRK` | no existía | el nombre va sobre la cabeza, sin flecha | quitar la opción: sale la flecha |

**La regla antigua, en una frase**: el estilo pedía el nombre sobre la cabeza, pero el motor solo sabía ponerlo a un lado y con flecha.

## 1. `base/refs/dinamicos/estilos/vlog.md`, Textos, «Nombres de persona»

- **Hoy dice**: «etiqueta pequeña (≈ 4 % de letra) sobre la cabeza solo en la primera aparición (rh-titanic, 4);»
- **Qué se ve ahora**: 4 de 15 refs, 2 canales, mirado otra vez en el vídeo: `4-VPvXju2qI` 2:28,35 · 5:58,52 · 7:31,18; `K50kF-qmtIQ` 3:35,42 ·
  4:30,67; `D_qSXDLKocE` 1:15,8; `wB0DI4y5iv0` 5:40,70. Dura 1,3–3,2 s (una llega a 7,1) y en tres de ellas se va con el corte.
  `1nMiJwTiXcg` 1:43,33 no cuenta aquí: son píldoras en el pecho.
- **Regla propuesta** (sustituye a la cita):

  «etiqueta pequeña (≈ 4 % de letra) sobre la cabeza, sin flecha ni caja, que la sigue 1–3 s y se va con el corte, solo en la primera
  aparición (RH ×3, plex-viaje): `TRK` con `{"cabeza": True}`. Solo nombres que se dicen en el vídeo o que da el creador. Si la cabeza toca
  el borde de arriba, el nombre va al lado; si tampoco cabe, o puede parecer el de otra persona, no se pone y `paso3_plan.py` lo dice. No
  cambia ningún corte ni zoom;»
- **Qué código la aplica**: `paso3_plan.py` (`seguir_cabeza`, `nombre`) y `Nombre` en `Graficos.tsx`. El aviso, `AVISO NOMBRE`.

## 2. El mismo archivo, «Añadido de seguimiento (tracking)»

- **Hoy dice**: «nombre sobre la cabeza en la primera aparición (rh-titanic, 4), texto 3D anclado al edificio (bycalitos), franja de color»
- **Regla propuesta** (sustituye a la cita): «nombre sobre la cabeza en la primera aparición (RH ×3, plex-viaje), texto 3D anclado al
  edificio (bycalitos), franja de color»
- **Qué código la aplica**: ninguno, es el recuento.

## 3. El mismo archivo, «Piezas del motor que faltan»

- **Hoy dice**: «`VAIVENES` y `ZOOM_REMATE` (dinamica.py), `VACIOS` y» (o lo que haya quedado tras `vlog_golpe-reaccion.md`, § 3)
- **Regla propuesta**: añadir a esa lista «`TRK` con `{"cabeza": True}` (paso3_plan.py, 2026-12-25)».
- **Qué código la aplica**: ninguno, es la lista de lo que hay.

## 4. `base/preferencias.md`, viñeta «Cuando el creador nombra varias cosas que se ven…» (≈ 512)

- **Hoy dice**: «Lo mismo con un animal o personaje que se presenta y está en plano: su nombre con
  flecha (y su apodo si el creador tiene uno: `personal/<creador>/preferencias.md`).»
- **Regla propuesta** (se añade detrás de la cita; la flecha para cosas y animales no cambia):

  «A una **persona** que se presenta en un vlog, el nombre sobre la cabeza y sin flecha (`{"cabeza": True}`; `vlog.md`, Textos). La caja, la
  de su cara en el `t0` exacto, con `rejilla.py`.»
- **Qué código la aplica**: `paso3_plan.py`.

## 5. `SKILL.md`, paso 4 (Plan → `plan.py`)

- **Hoy dice**: «(`TRK`: el nombre de lo que se presenta o se enumera, con flecha, en su palabra;»
- **Regla propuesta** (sustituye a la cita): «(`TRK`: el nombre de lo que se presenta o se enumera, con flecha, en su palabra; el de una
  persona, sobre su cabeza y sin flecha, con `{"cabeza": True}`;»
- **Qué código la aplica**: `paso3_plan.py`.

## 6. `SKILL.md`, `hoja_seguimiento.py`

- **Hoy dice**: «su plano (`principal`, o el recurso que toca si va sobre recurso) y el punto rojo **encima del sujeto**.»
- **Regla propuesta** (se añade detrás de la cita): «Con un nombre sobre la cabeza, el recuadro amarillo es el nombre: en los 8, junto a la
  cara de quien se llama así. Un nombre en otra persona es peor que ninguno: ante la duda, se quita.»
- **Qué código la aplica**: `hoja_seguimiento.py`.
