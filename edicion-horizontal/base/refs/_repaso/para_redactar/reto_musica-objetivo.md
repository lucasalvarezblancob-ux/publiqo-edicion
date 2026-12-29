# El objetivo de la música: texto para `reto.md`, `vlog.md`, `motion.md`, `LEEME.md` y `SKILL.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/reto_musica-objetivo.md`. **Sustituye a B3 de `para_redactar/sintesis_reto.md`.**

Sin id G: es un mensaje, no cambia cómo sale ningún vídeo.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `MUSICA_OBJETIVO` (`<estilo>.py`, `ajustes.py` o `plan.py`) | no existía: siempre «de -14 a -17» | reto (−9, −12), vlog y viaje (−13, −15); sin él, (−14, −17) | quitar la línea del estilo |

**La regla antigua, en una frase**: el programa daba por buena la música entre 14 y 17 dB bajo la voz en todos los estilos, aunque el estilo pidiera otra cosa.

## 1. `base/refs/dinamicos/estilos/reto.md`, Decisiones, 5

- **Hoy dice** (tras A51 de `sintesis_reto.md`): «falta que Lucas lo oiga.»
- **Qué se ve ahora**: Lucas decidió «~10 dB bajo la voz» (2026-11-24) y salían 16,2 en `reset-dopamina`. Las refs habladas: plex-30d (`kLwVAYDdMeI`), 10–11; jjw-rhea (`11WwqobM_RE`), 11,8; mrbeast-extremos (`gTKS8SAwUzE`, 1:03–6:23), 8,9.
- **Regla propuesta** (se añade detrás): «El objetivo del estilo es de 9 a 12 (`MUSICA_OBJETIVO` en `reto.py`): `paso6_musica.py` escribe a cuántos dB ha quedado y avisa si se aparta más de 2.»
- **Qué código la aplica**: `paso6_musica.py` y `reto.py`.

## 2. `base/refs/dinamicos/estilos/vlog.md`, Decisiones, 10

- **Hoy dice** (tras `sintesis_vlog.md`): «10. `MUSICA_NIVELES` BASE **−17** (≈ 14 dB bajo la voz; las 11 en español, 13,7). Calibrado el 2026-12-25: con −22 quedaba a 19.»
- **Qué se ve ahora**: con −17, 14,6 dB en `casa-creadores` y 14,2 en `reset-dopamina`; con −22, 18,9 y 19,0.
- **Regla propuesta** (se añade detrás): «El objetivo es de 13 a 15 (`MUSICA_OBJETIVO` en `vlog.py`), y `paso6_musica.py` avisa si se aparta más de 2.»
- **Qué código la aplica**: `paso6_musica.py` y `vlog.py`. Vale también para viaje.

## 3. `SKILL.md`, paso 6 (Render híbrido)

- **Hoy dice**: «si hay música, `paso6_musica.py` (rellena solo los planos sin voz que quedaban sin música: `puente: …`)»
- **Regla propuesta** (sustituye a la cita): «si hay música, `paso6_musica.py` (rellena solo los planos sin voz que quedaban sin música: `puente: …`; si sale `AVISO: la música queda baja` o `alta`, se pone en `NIVELES` del `plan.py` el `BASE` que dice y se repite)»
- **Qué código la aplica**: `paso6_musica.py`.

## 4. `base/refs/dinamicos/estilos/LEEME.md`, «Números del motor»

- **Hoy dice**: «Los diccionarios (SFX, MUSICA_NIVELES) se suman: el creador solo pisa las claves que pone.»
- **Regla propuesta** (se añade detrás): «`MUSICA_OBJETIVO` (a cuántos dB de la voz se quiere la música) no cambia el sonido: es con lo que compara `paso6_musica.py`. Quien cambie `BASE` en un estilo cambia también el objetivo. Si el creador pone su propio `BASE`, el del estilo deja de valer: cuenta el suyo o, si no lo pone, de −14 a −17.»
- **Qué código la aplica**: `comun.py` y `paso6_musica.py`.

## 5. `base/refs/estudio/estilos/motion.md`, § 7 (solo motion)

- **Hoy dice**: «- **pantalla**: continua y baja, 19–26 dB (AS), con huecos en los cambios de bloque.» y «- **explicador**: solo en el gancho, 7–10 dB bajo la voz (AT, MP); el cuerpo, seco.»
- **Qué se ve ahora**: motion no lleva objetivo propio, porque pide uno distinto en cada preajuste. El de siempre (14–17) vale para `camara` (10–17): el vídeo aprobado queda a 16,6 y no avisa. En `pantalla` avisaría sin razón.
- **Regla propuesta** (una línea detrás de las tres): «En `pantalla`, `MUSICA_OBJETIVO = (-19, -26)` en el `plan.py`; si no, `paso6_musica.py` pide subirla. En `explicador` no hace falta: lo de antes de la marca `cuerpo` no entra en esa medida.»
- **Qué código la aplica**: `paso6_musica.py`.

## Por decidir (Lucas)

- **Reino Selva**: su música va a propósito a 16–18 dB. Hoy se compara con el de siempre (14–17, con 2 de margen) y no debería avisar. Lo exacto sería `MUSICA_OBJETIVO = (-16, -18)` en su `ajustes.py`; no lo he tocado porque es su carpeta.
