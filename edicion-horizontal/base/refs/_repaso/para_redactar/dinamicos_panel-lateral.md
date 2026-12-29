# Panel al lado de la cara: texto para `CONTEXTO.md`, `SKILL.md` y `preferencias.md` (2026-12-26)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/dinamicos_panel-lateral.md`. **Sustituye a B1 de `para_redactar/sintesis_dinamicos.md`.**

Alcance global, sin id G: `PANEL` funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `PANEL` en `plan.py` | no existía | vacía; solo si se pide | quitar la línea |
| `PANEL_ANCHO` en `ajustes.py` | no existía | 0,33 del ancho (vale de 0,2 a 0,45) | no afecta sin `PANEL` |
| `PANEL_ENTRA` en `ajustes.py` | no existía | 0,3 s | no afecta sin `PANEL` |

**La regla antigua, en una frase**: lo que se nombra va a pantalla completa (`BROLL`) y, mientras, no se ve a quien habla.

## 1. `base/refs/dinamicos/CONTEXTO.md`, Motion graphics, «Cuándo ponerlos»

- **Hoy dice**: «(foto en tarjeta), para situar»
- **Qué se ve ahora**: 7 de 15 refs, 4 canales: `YZ2VBs_L-yQ` 8:48,42 · `f7XyEQsj5ac` 11:30,27 · `H60gIOBl-PM` 10:50,73 · `25cCk0oNb5E` 17:39,10 · `8cKZWMFUVaM` 12:22,78 · `zViswHE1zTo` 6:14,21 · `SRY6LjNxD18` 3:51,56.
- **Regla propuesta** (sustituye a la cita): «(foto en tarjeta; `PANEL` al lado de la cara si importa cómo lo cuenta), para situar»
- **Qué código la aplica**: `paso3_plan.py` (`PANEL`).

## 2. `base/preferencias.md`, Planos de recurso (sobre la voz)

- **Hoy dice**: nada de enseñar la cosa y la cara a la vez. Va detrás de «Un recurso tiene que enseñar aquello de lo que se habla desde su primer fotograma».
- **Qué se ve ahora**: las mismas 7 refs. Columna del 22 al 42 % del ancho, 2–10,5 s; entra en 6–11 fotogramas y la imagen se corre para dejarle sitio.
- **Regla propuesta** (se añade):

  «- 2026-12-26 — **La cosa y la cara a la vez: `PANEL`.** Cuando la gracia o la emoción está en cómo lo cuenta (se ríen, señala, se emociona), lo que nombra va en una columna a un lado y él sigue a la vista.
    - Se escribe como un `BROLL`; una línea de `BROLL` vale tal cual: `(ancla, clip, segundo, duración, (None, cx, cy))`. Varios clips seguidos, con una lista.
    - 2–10 s, mudo. Si la cara no cabe entera o hay un rótulo ahí, `paso3_plan.py` no lo pone o se para, y dice por qué.
    - **Si la cara no añade nada, `BROLL`**: una mesa de comida o un paisaje lucen más a pantalla completa (casa-creadores, 19:57).
    - Lo ancho no cabe: se elige la parte que se ve con `cx, cy` y se mira en `hoja_recursos.py`. Un clip vertical cabe casi entero.»
- **Qué código la aplica**: `paso3_plan.py` (`PANEL`) y `paso4_render.py`.

## 3. `SKILL.md`, paso 4 (Plan → `plan.py`)

- **Hoy dice**: «nunca de la misma toma que la frase que tapan;»
- **Regla propuesta** (sustituye a la cita): «nunca de la misma toma que la frase que tapan; si importa ver la cosa Y la cara, la misma línea en `PANEL`: sale en una columna a un lado;»
- **Qué código la aplica**: `paso3_plan.py`.

## Por decidir (Lucas)

- **¿Con sonido al entrar?** Una ref de Plex le pone un barrido (`YZ2VBs_L-yQ` 8:48) y otra lo lleva mudo (`f7XyEQsj5ac` 11:30). Ahora va mudo. Yo lo dejaría así hasta que lo escuches.
- **¿Cuántas veces por vídeo?** Las refs no dan una cuota clara. Yo pondría de 1 a 3, solo donde la cara lo pida.
