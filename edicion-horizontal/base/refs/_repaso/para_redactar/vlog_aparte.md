# Aparte: texto para `vlog.md`, `CONTEXTO.md` y `SKILL.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/vlog_aparte.md`. **Sustituye a B2 de `para_redactar/sintesis_vlog.md`** y completa sus A9 y A30.

Sin id G: `APARTES` funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `APARTES` en `plan.py` | no existía | vacío; solo si se pide | quitar la línea |
| `SFX["aparte"]` | no existía | `("impact-bass-1", 0.1)`; solo suena si hay un aparte | `None` |

**La regla antigua, en una frase**: el aparte en blanco y negro estaba recomendado, pero solo se podía hacer con `FALLOS`, que estropea la voz y deja la música puesta.

## 1. `base/refs/dinamicos/estilos/vlog.md`, Dinamismo, apartes

- **Hoy dice**: «- **Apartes y gags de edición** (5 de 15): aparte B/N o de color de 0,5–4,2 s con golpe grave sobre silencio y la música cortada en seco (plex-coche 12, mediana 55 f; plex-viaje 13; plex-gane 6, ninguno en el clímax);» (A30 ya propone cambiarla; esto va detrás)
- **Qué se ve ahora**: 5 refs de 3 canales.
  - Medidas otra vez en el vídeo original (color que queda, duración): `wB0DI4y5iv0` 4:16,80 (43 %, 1,8 s) y 4:50,80 (18 %, 1,7 s) · `Jqn0KR3i-Ko` 10:07,74 (21 %, 1,8 s), 13:45,77 (23 %, 2,7 s) y 27:26,24 (14 %, 2,0 s) · `U55U4bwly0M` 7:23,43 (16 %, 0,7 s) · `7qGh-XHnuwI` 8:48,11 (0 %, 2,2 s).
  - Solo en su ficha, sin confirmar en el vídeo: `1nMiJwTiXcg` 6:07,80.
  - El color se va en un solo fotograma. El golpe es un grave de 45–150 Hz que queda de 4 a 14 dB por debajo de la voz (9 golpes medidos en 4 vídeos).
- **Regla propuesta** (se añade detrás de la viñeta de A30):

  «- **Cómo se pide un aparte**: `APARTES = [(ancla, segundos)]` en `plan.py`. En el mismo fotograma se va el color, cae el golpe y se calla la música; al acabar vuelven de golpe. La voz no se toca.
    - **Dónde**: justo después de la frase graciosa, sobre la risa, la cara o el silencio que deja; no encima de la frase. 0,5–2,5 s, 2–3 por vídeo. Nunca en el clímax ni en algo serio (dentro de `TRANQUILO` no se pone y lo dice).
    - **Variantes**: `{"look": "apagado"}` deja un 20 % del color; `{"snd": None}` quita el golpe. En un mismo vídeo, siempre el mismo look.
    - **El final, en un corte** si lo hay cerca: el color vuelve con el plano siguiente (`paso3_plan.py` lo pega solo a menos de medio segundo).
    - **Música**: si tras el aparte le quedan menos de 3 s a la ventana, vuelve ya apagándose; `paso6_musica.py` avisa, y se acaba la ventana donde empieza el aparte.
    - **No es `FALLOS`**: eso es para cuando algo se rompe de verdad (se cae la cámara), y ahí sí se estropea la voz.»
- **Qué código la aplica**: `paso3_plan.py` (`APARTES`), `dinamica.py` (`color`), `paso4_render.py`, `paso5_audio.py` (`SFX["aparte"]`) y `paso6_musica.py`.

## 2. El mismo archivo, A9 y A30 de `sintesis_vlog.md`: «Qué código la aplica»

- **Hoy dice** (A9): «hoy, solo `FALLOS`, que satura la voz (ver B2).» · (A30): «hoy no hay: `FALLOS` satura la voz y deja la música (ver B2).»
- **Regla propuesta** (sustituye a las dos): «`APARTES` (`paso3_plan.py`).»

## 3. El mismo archivo, «Piezas del motor que faltan»

- **Hoy dice**: «`VAIVENES` y `ZOOM_REMATE` (dinamica.py), `VACIOS` y» (`vlog_golpe-reaccion.md` § 3 y `vlog_tramo-tranquilo.md` § 2 cambian la misma frase)
- **Regla propuesta** (sustituye a la cita, con las tres): «`VAIVENES` y `ZOOM_REMATE` (dinamica.py), `REACCIONES`, `TRANQUILO` y `APARTES` (paso3_plan.py, 2026-12-25), `VACIOS` y»
- **Qué código la aplica**: ninguno, es la lista de lo que hay.

## 4. `base/refs/dinamicos/CONTEXTO.md`, receta 7 (línea 190)

- **Hoy dice**: «7. **Insertos-chiste** de 0,5–1,5 s (Plex) y **aparte en blanco y negro** de 1–2,5 s, 2–3 por vídeo como mucho (Xokas, Plex).»
- **Regla propuesta** (sustituye a la cita): «7. **Insertos-chiste** de 0,5–1,5 s (Plex) y **aparte en blanco y negro** de 0,5–2,5 s, 2–3 por vídeo como mucho (Xokas, Plex): `APARTES` en `plan.py`.»
- **Por qué 0,5**: el de `U55U4bwly0M` dura 0,7 s, y sobre una risa corta 1 s ya basta.
- **Qué código la aplica**: `paso3_plan.py`, que no pone los de menos de 0,5 s y avisa si hay más de 3.

## 5. `SKILL.md`, paso 4 (Plan → `plan.py`)

- **Hoy dice**: «fails (`FALLOS`: blanco y negro y voz saturada hasta que se recupera; preferencias → Audio),»
- **Regla propuesta** (sustituye a la cita): «fails (`FALLOS`: blanco y negro y voz saturada hasta que se recupera; preferencias → Audio), apartes (`APARTES`: tras algo gracioso, 0,5–2,5 s sin color ni música, con un golpe y la voz intacta),»
- **Qué código la aplica**: `paso3_plan.py`.

## 6. `base/preferencias.md`, regla fija del color (línea 16)

- **Hoy dice**: «**El color del bruto NO se toca nunca, salvo que el creador lo pida expresamente en ese vídeo.**»
- **Regla propuesta**: no se cambia la frase. Si Lucas decide que el aparte se puede usar sin preguntar (abajo), se añade detrás: «El blanco y negro de un fail (`FALLOS`) o de un aparte (`APARTES`) es un efecto de 2 s, no una corrección de color.»
- **Qué código la aplica**: ninguno. Sin `FALLOS`, `APARTES` ni `FOCO`, el color sale como estaba.

## Por decidir (Lucas)

- **¿Se pone en sus vídeos sin preguntarle?** Su regla dice que el color no se toca salvo que lo pida, y este efecto lo quita 1–2 s. Yo se lo propondría la primera vez, con el minuto, y si le gusta, 2–3 por vídeo sin preguntar. Hasta que conteste, no se pone solo.
- **¿Blanco y negro o casi sin color?** En las refs, luisito lo quita del todo y Plex deja entre un 14 y un 43 %. Yo dejaría blanco y negro: se entiende a la primera y es lo que ya usa en los fails.
