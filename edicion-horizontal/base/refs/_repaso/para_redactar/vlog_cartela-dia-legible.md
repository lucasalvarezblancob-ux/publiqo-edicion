# Cartela de cambio de día: texto para `vlog.md`, `intros.md` y `CAMBIOS_GLOBALES.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/vlog_cartela-dia-legible.md`. **Sustituye a B4 de `para_redactar/sintesis_vlog.md`.** Es de la base: G016.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `CARTELA_DIA_ALTO` | 0.022 (fijo, sin nombre) | 0.04 | `CARTELA_DIA_ALTO = 0.022` en `personal/<creador>/ajustes.py` |

**La regla antigua, en una frase**: el texto de la cartela de cambio de día (`CARTELAS_DIA`) iba al 2,2 % del alto del cuadro.

## 1. `base/refs/dinamicos/estilos/vlog.md`, Paso del tiempo, «Salto de día con cartela»

- **Hoy dice**: «Cartela de 53 f: 7 f de blanco → 39 f de negro con el texto al 4,1 % → 3 f de blanco;»
- **Qué se ve ahora**: 5 de 5 refs con cartela de día, 3 canales.
  - Medidas otra vez en el vídeo original (alto de la primera letra, a 1080p): `USAb2UK3RBQ` 5:45,9 · 15:27,6 · 21:22,7, las tres 3,6 %; `-20xkn9-zms` 10:12, 4,1 %.
  - Medidas a ojo sobre un fotograma reducido: `4-VPvXju2qI` 3:14 («DÍA 1», ≈ 12,5 %) · `U55U4bwly0M` 8:17,3 (≈ 10,5 %) · `D_qSXDLKocE` 11:21,4 (≈ 26 %). Cuadran con la síntesis. Van sobre imagen, no sobre negro.
  - La nuestra salía al 2,2 %.
- **Regla propuesta** (sustituye a la cita): «Cartela de 53–55 f: 7 f de blanco → 39 f de negro con el texto al 4 % (`CARTELA_DIA_ALTO`) → 3 f de blanco. Corta, de 1 a 4 palabras: solo está a la vista 1,4 s. Desde 40 letras el programa la encoge para que quepa en una línea; mejor acortarla;»
- **Qué código la aplica**: `paso3_plan.py` (`CARTELAS_DIA`), que se lo pasa a `CartelaDia` en `Intro.tsx`. Un `{"alto": 0.03}` puesto en el plan manda sobre el ajuste.

## 2. `base/intros.md`, «Kit de intros»

- **Hoy dice**: «`CARTELAS_DIA` (destello → negro con texto → destello)»
- **Regla propuesta** (sustituye a la cita): «`CARTELAS_DIA` (destello → negro con el texto al 4 % del alto → destello)»
- **Qué código la aplica**: el mismo.

## 3. `base/CAMBIOS_GLOBALES.md`, G016

```json
{"id": "G016", "fecha": "2026-12-25", "tipo": "ajuste", "nombre": "CARTELA_DIA_ALTO", "antes": 0.022, "ahora": 0.04,
 "regla_antes": "El texto de la cartela de cambio de día (CARTELAS_DIA) iba al 2,2 % del alto del cuadro."}
```
