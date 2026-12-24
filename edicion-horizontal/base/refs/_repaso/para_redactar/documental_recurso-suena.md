# Lo que se ve, se oye: texto para `documental.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/documental_recurso-suena.md`. **Sustituye a B1 de `para_redactar/sintesis_documental.md`.**

Documental está aislado: no lleva id G. `SUENA` funciona en cualquier estilo, pero sin pedirlo no cambia nada.
**Ajustes**: `SUENA` en `plan.py` (antes no existía; vacío, sale lo de antes) y `SUENA_DB` en `ajustes.py` del creador o en el estilo (de serie, `(-12, -9)`).
**La regla antigua, en una frase**: todo recurso puesto encima de la voz salía mudo.

## 1. `base/refs/estudio/estilos/documental.md` § 8, «Lo que se ve, se oye»

- **Hoy dice** (parte A de `sintesis_documental.md`): «Un recurso puesto encima de la voz sale mudo, así que lo que merezca oírse va en un rato sin voz: pieza `V(…)` con su sonido, 8–10 dB por debajo de la voz.»
- **Qué se ve ahora**: en 8 de 13 refs (6 canales) se oye lo que se ve. Con la voz encima, vuelto a medir; el número incluye la música que hubiera:
  - `5JCOqYdS9PY` 9:25,2 (barca), de 12 a 16 dB bajo la voz, y 8:16 (archivo), de 12 a 15.
  - `7tZRasU_hYQ` 2:00,4 (olas), de 10 a 13. Sube en el corte de entrada y cae ≈15 dB en el de salida.
  - `M3oT3-4sSOY` 1:57,6 (seis gotas), de 7 a 10.
  - `vZnMcN1fz_4` 6:29,2 (bajo el agua), de 5 a 9.
  - De las fichas, sin volver a medir: `wPWizlEtfKE` 6:23,96 y `_wBlfJuC9SM` 2:01,97 (probable).
- **Regla propuesta** (sustituye a la cita):

  «- En un rato sin voz, pieza `V(…)` con su sonido, 8–10 dB por debajo de la voz.
  - **Encima de la voz**, `SUENA = [(ancla,)]` en `plan.py`, con la misma ancla que su recurso en `BROLL`. Queda ≈ 12 dB por debajo; otro volumen, `(ancla, 15)`. Entra y sale con el corte.
  - Solo lo que merece oírse y se ve hacer: agua, pasos, un mordisco, una puerta. No todos los planos.
  - Si `paso5_audio.py` dice «ahí habla alguien», se busca otro trozo u otro clip. El tercer dato, `(ancla, None, "por qué vale")`, solo si **una persona** lo ha escuchado: Claude no oye.
  - Nunca un clip en el que suene música: tiene derechos y choca con la del vídeo. El programa **no** lo detecta.
  - Si el aviso dice que el clip sube 12 dB o más, puede ser soplido: se escucha antes de darlo por bueno.
  - Al entregar se dice qué planos suenan y en qué minuto, para que se oigan.»
- **Qué código la aplica**: `paso3_plan.py` (marca el recurso) y `paso5_audio.py` → `lo_que_se_ve` (lo mezcla, mide y avisa).

## 2. `base/preferencias.md`, el gesto callado (2026-11-17, `alimentacion`)

- **Hoy dice**: «o se enseña el gesto con zoom (`BROLL` del mismo instante con `(zoom, cx, cy)`, que sustituye al principal sin repetirlo) mientras empieza la frase de después.»
- **Regla propuesta** (se añade detrás): «Si el recurso es de otro instante u otro clip, su sonido se pide con `SUENA`; del mismo instante ya se oye con la voz, y ponerlo otra vez lo doblaría.»
- **Qué código la aplica**: `paso5_audio.py` no lo pone si es la misma toma en el mismo instante.
- Es la única línea fuera de documental. Si se prefiere no tocar la base, se puede dejar.

## 3. Reino Selva (`personal/reinoselva/preferencias.md`, no está en el repo)

Conviene una línea: «En `SUENA`, nunca un trozo en que hable quien graba: por ahí su voz saldría **sin disfrazar**.»

## Por decidir (Lucas)

- **Si −12 dB le suena bien.** Antes y después: `refs/repaso/banco/pruebas/recurso-suena/antes.mp4` y `despues.mp4`. Si lo quiere más bajo o más alto, es un solo número, `SUENA_DB`.
- **Si pueden oírse voces de otra gente** debajo de la suya. Hoy no se ponen. Es la misma pregunta que ya está en `banco_documental.md`.
