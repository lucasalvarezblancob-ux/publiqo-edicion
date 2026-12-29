# Tramo tranquilo: texto para `vlog.md` y `SKILL.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/vlog_tramo-tranquilo.md`. **Sustituye a A24 y a B3 de `para_redactar/sintesis_vlog.md`.**

Sin id G: `TRANQUILO` funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `TRANQUILO` en `plan.py` | no existía | vacío; solo si se pide | quitar la línea |

**La regla antigua, en una frase**: quien habla a cámara cambiaba de escala cada 2,5–4,5 s siempre, también en lo serio.

## 1. `base/refs/dinamicos/estilos/vlog.md`, Dinamismo, monólogo (línea 255)

- **Hoy dice**: «- **Monólogo o reflexión: toma más larga**, un salto cada 5–6 s (alessio-vuelta, hasta 23 s sin cortar), sin música ni texto.»
- **Qué se ve ahora**:
  - Claros, 3 refs de 3 canales: `U55U4bwly0M` 14:48,52–20:46,55 (ni un golpe **sobre él**) · `D_qSXDLKocE` de 8:57 al final (ni un golpe por corte) · `7qGh-XHnuwI` 25:31,52–26:21,35 (el taxista: 13 trozos, 12 saltos, sin zoom).
  - Apoyan, pero no son lo mismo: `1nMiJwTiXcg` 8:54–12:57 (explica el sitio, no cuenta nada triste) y `4-VPvXju2qI` 22:15,40 (el barco solo, 4,7 s; no habla nadie).
  - alessio-vuelta: un salto cada 3,8–4,0 s con trípode y cada 12,35 en la playa (el más largo, 26,13 s).
- **Regla propuesta** (sustituye a la cita):

  «- **Lo serio va quieto**: una pérdida, una despedida, un discurso, alguien que cuenta algo que le duele. Un salto cada 4–12 s a la misma escala, sin golpes, dure lo que dure (plex-gane, 5:58 sin un golpe sobre él; luisito, el taxista, 25:31).
    - **Se pide** con `TRANQUILO = [(ancla de inicio, ancla de fin)]` en `plan.py`: de la primera frase seria a la primera que ya no lo es. Dentro, quien habla va a ×1,0; lo que se pida ahí (`FUERTES`, `REACCIONES`, `VAIVENES`…) se quita y `paso3_plan.py` lo dice.
    - **Solo lo serio de verdad**, no una explicación larga: fuera de ahí manda el juego de escala. Si el vídeo no tiene un momento así, no se pone.
    - La música y los textos no los toca: se quitan aparte (`VENTANAS`, `GOLPES`).
    - Los cortes quedan a la vista. `paso3_plan.py` dice cuántos hay; si van a menos de 2 s uno de otro, se miran en movimiento y, si molestan, se tapa uno con un recurso.»
- **Qué código la aplica**: `paso3_plan.py` (`TRANQUILO`).

## 2. El mismo archivo, «Piezas del motor que faltan»

- **Hoy dice**: «`VAIVENES` y `ZOOM_REMATE` (dinamica.py), `VACIOS` y» (`vlog_golpe-reaccion.md` § 3 mete ahí `REACCIONES`)
- **Regla propuesta** (sustituye a la cita, con las dos): «`VAIVENES` y `ZOOM_REMATE` (dinamica.py), `REACCIONES` y `TRANQUILO` (paso3_plan.py, 2026-12-25), `VACIOS` y»
- **Qué código la aplica**: ninguno, es la lista de lo que hay.

## 3. `SKILL.md`, paso 4 (Plan → `plan.py`)

- **Hoy dice**: «frases fuertes y zooms (`FUERTES`, `ENTRADAS`), cifras (`DATOS`)» (`vlog_golpe-reaccion.md` § 4 cambia la misma frase)
- **Regla propuesta** (sustituye a la cita, con las dos): «frases fuertes y zooms (`FUERTES`, `ENTRADAS`; `REACCIONES`: golpe a la cara que calla, sin frase; `TRANQUILO`: el momento serio, sin zooms), cifras (`DATOS`)»
- **Qué código la aplica**: `paso3_plan.py`.

## 4. Para corregir en `sintesis_vlog.md` si se usa en otro sitio

`NOTAS_vlog.md` dice «sin golpes ni cambios de escala durante minutos». Mirado en las fichas, no es exacto en dos:
- `U55U4bwly0M`: ningún golpe sobre él, pero dos sobre los amigos (16:23,93 a ×1,64 y 17:56,98 a ×1,45) y un ×1,34 en 19:31,24.
- `D_qSXDLKocE`: ningún golpe por corte, pero sí zooms de la propia cámara a objetos y dos reencuadres (18:38,82 a ×1,21 y 18:57,54 a ×1,27).

## Por decidir (Lucas)

- **¿Golpes a los amigos en un momento tenso?** Plex los da en el combate, aunque sobre él no. Hoy el tramo los quita todos. Yo lo dejaría así: donde se quiera uno, el tramo se parte en dos.
