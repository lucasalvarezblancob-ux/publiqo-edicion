# Música en su ventana: texto para `vlog.md` y `SKILL.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/vlog_musica-en-su-ventana.md`. **Sustituye a B6 y corrige A21 de `para_redactar/sintesis_vlog.md`.**

Sin id G: `{"db": n}` funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `{"db": n}` en una ventana de `VENTANAS` (`plan.py`) | no existía | solo si se pide | quitarlo de esa ventana |

**La regla antigua, en una frase**: los niveles de la música eran los mismos en todo el vídeo, y no se podía subir en un solo sitio.

## 1. `base/refs/dinamicos/estilos/vlog.md`, Decisiones, 9

- **Hoy dice**: «9. **Música por encima de la voz** solo en el clímax (2 de 15), como recurso puntual.»
- **Qué se ve ahora**: 5 de 15 refs, 3 canales. Las he vuelto a medir todas con la misma regla: el fondo (música y sonido del sitio) frente a la voz de alrededor.

  | Ref | Minuto | 1 s antes | Los primeros segundos |
  |---|---|---|---|
  | `K50kF-qmtIQ` | 28:46,25 | −25,9 dB | **+2,7** (sube 28 dB en ¼ s) |
  | `D_qSXDLKocE` | 13:23,5 | −18,3 | **+1,5** (por segundos, hasta +4) |
  | `U55U4bwly0M` | 14:17,60 | −37,9 | **+3,9** |
  | `4-VPvXju2qI` | 27:04,55 | −12,4 | **+2,8** |
  | `-20xkn9-zms` | 7:36,35 · 28:05,50 | −12,9 · ya crecía | **+11,5 · +10,6** |

  - **Con quien lo cuenta, baja; con los gritos, no**: en `D_qSXDLKocE` sigue arriba bajo «No lo intenta, ¿eh?» (13:28) y «clavado el aguijón» (13:41), y cae unos 15 dB al entrar la voz en off, «Como veis, estas avispas…» (13:31,0–13:35,0).
- **Regla propuesta** (sustituye a la cita):

  «9. **Música por encima de la voz** solo en el clímax (5 de 15), una o dos veces por vídeo: `("pista", a0, a1, {"seco": True, "db": 3})`.
    - **Los dB son respecto a la voz**, ya medidos: 3 = tres por encima (4 de 5 refs van de +1,5 a +4; alessio-vuelta, +11). `paso6_musica.py` escribe a cuánto ha quedado.
    - **Antes, 40–50 s sin música** (Estructura 6): si no ha callado, no se nota que vuelve. Dentro de ese rato tiene que oírse a la gente o el sitio.
    - **Entra en el fotograma del golpe** (el corcho, el salto, el corte), con `"seco"`: sin él, entra en medio segundo y pierde fuerza.
    - **Bajo lo que se cuenta** (piezas `T`) vuelve sola al nivel de siempre en ¼ s. **Bajo lo que se dice en un plano `V` no baja**: el programa escribe qué frases quedan debajo; si alguna tiene que entenderse, la ventana acaba antes.»
- **Qué código la aplica**: `paso6_musica.py` (`"db"` en `VENTANAS`).

## 2. El mismo archivo, Estructura 6 (corrige A21)

- **Hoy dice**: «En el pico, la música entra de golpe por encima de la voz (rh-avispas −2,3 dB, 13:23; rh-hotel −4 a −11 dB, 28:46) o no entra (luisito).»
- **Qué se ve ahora**: A21 propone +9 y +11 dB, que salen de las fichas. Medidas las dos con la misma regla que usa el programa, son +1,5 (hasta +4) y +2,7. Manda la medida.
- **Regla propuesta** (sustituye a la cita): «En el pico, la música entra de golpe por encima de la voz (rh-avispas +1,5 dB, 13:23, y baja 15 en cuanto habla la voz en off; rh-hotel +2,7 dB, 28:46; plex-gane +3,9 dB, 14:17) o no entra (luisito): Decisión 9.»
- **Qué código la aplica**: `paso6_musica.py` (`"db"` en `VENTANAS`).

## 3. El mismo archivo, «Piezas del motor que faltan»

- **Hoy dice**: «`HUECOS_MUSICA` / ventanas `{"seco": True}` (paso6_musica.py).»
- **Regla propuesta** (sustituye a la cita): «`HUECOS_MUSICA` / ventanas `{"seco": True}` y `{"db": 3}` (paso6_musica.py).»
- **Qué código la aplica**: ninguno, es la lista de lo que hay.

## 4. `SKILL.md`, paso 4 (Plan → `plan.py`)

- **Hoy dice**: «y música por ventanas (`PISTAS`, `VENTANAS`; pistas nuevas»
- **Regla propuesta** (sustituye a la cita): «y música por ventanas (`PISTAS`, `VENTANAS`; `{"seco": True, "db": 3}` en la del clímax: entra de golpe por encima de la voz, tras 40–50 s callada; pistas nuevas»
- **Qué código la aplica**: `paso6_musica.py`.

## Por decidir (Lucas)

- **¿Cuánto por encima?** He puesto +3 porque es lo que hacen 4 de las 5. alessio-vuelta va a +11. Nadie lo ha oído aún: para eso están los clips del resultado.
