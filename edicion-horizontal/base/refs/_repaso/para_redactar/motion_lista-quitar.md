# Lo que se quita lleva ✕, nunca ✓: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_lista-quitar.md`. Motion está aislado: no va a la base ni lleva id G.

**Sustituye a B5 de `para_redactar/sintesis_motion.md`**, que se escribió antes de aplicar la mejora. Cambian tres cosas:
- la ✕ va en la tinta del tema, no en gris;
- vale también para `iconos`;
- las refs son 6 de 4 canales, no 7 de 5. `eqPQc0Y5HKE` 10:49,6 no tiene ninguna ✕: son líneas verdes y rojas con candados.

Todo es de `base/refs/estudio/estilos/motion.md`. Es una opción de cada pieza: no hay ajuste ni valor de antes, y sin `signo` sale lo de siempre.

## 1. § 5, fila `lista`, datos

- **Hoy dice**: «`check`, `numeros`, `titulo`, `atenuar` (0,4), `tecleado: False` |»
- **Qué se ve ahora**: 6 de 21 refs, 4 canales, marcan distinto lo que no. Vueltas a mirar:
  - `bXOd_ISz0qw` 38:04: ✓ en su acento para lo que sí; ✕ en gris, con la miniatura y el nombre apagados, para lo que no. Sin rojo.
  - `AdSRM63p9PA` 4:49,9: ✕ clara, sin rojo, sobre los cubiertos; el disco se apaga en ≈7 f.
  - `CCUSpJkAfgU` 3:37,15: la ✕ ocupa el sitio del icono y el nombre se apaga y se tacha. En 0:19,7, ✕ sobre el logo. En rojo.
  - `0uNJM6IGacI` 7:14,6: ✕ roja; en 8:32, su lista de cosas buenas lleva ✓.
  - `RFyozYt443U` 4:16,2: ✕ roja junto a «Leer».
  - `M578pw7lrqY` 5:44: tachado, sin ✕.
  - En `reset-dopamina` 1:32, cada cosa que hay que QUITAR lleva el mismo ✓ que «En su lugar».
- **Regla propuesta** (sustituye a la cita): «`check`, `signo`, `numeros`, `titulo`, `atenuar` (0,4), `tecleado: False`. **Lo que se quita, falla o no vale nunca lleva ✓: `"signo": "no"`**, en
  la pieza o en una fila (`{"txt": "Móvil en la cama", "signo": "no"}`), pone una ✕ en la tinta del tema y, cuando la fila ya está escrita, la apaga al 58 %. En una lista
  mezclada, las demás filas siguen con su ✓. Los logos de la fila no se apagan |»
- **Qué código la aplica**: `Motion.tsx` → `Lista` (`esNo`, `Aspa`, `NO_OP`); `motion_plan.py` lo lee por fila y para si `signo` no es `"no"` o `"si"`.

## 2. § 5, fila `iconos`, datos

- **Hoy dice**: «logos de marca **a color**: `fondo` (color del disco) y `ocupa` (parte del disco que llena la imagen), por icono o en la pieza |»
- **Qué se ve ahora**: `AdSRM63p9PA` 4:49,9 (la ✕ sale 7 f después del icono) y `CCUSpJkAfgU` 0:19,7 (sobre el logo de After Effects, que se oscurece).
- **Regla propuesta** (sustituye a la cita): «logos de marca **a color**: `fondo` (color del disco) y `ocupa` (parte del disco que llena la imagen), por icono o en la pieza;
  `"signo": "no"`, por icono o en la pieza: una ✕ lo cruza a los 12 f y el disco se apaga, sin perder su color |»
- **Qué código la aplica**: `Motion.tsx` → `Iconos`.

## 3. § 2.6, un acento sobre neutro

- **Hoy dice**: «La palabra clave en el acento (el de la marca del creador) y lo demás en blanco, negro o gris.»
- **Regla propuesta** (se añade detrás): «En una lista, el acento es para lo que sí; lo que no va en neutro y apagado (`signo`). Sin rojo.»
- **Qué código la aplica**: el mismo.

## 4. Cómo se escribe el guion gráfico

- **Hoy dice**: «- una enumeración → `lista`, o `capitulo` si estructura el vídeo;»
- **Regla propuesta** (sustituye a la cita): «- una enumeración → `lista`, o `capitulo` si estructura el vídeo; si son cosas que se quitan («fuera…», «nada de…», «deja de…»), con `"signo": "no"`;»
- **Por qué aquí**: ningún programa avisa si se olvida. El fallo de `reset-dopamina` fue de quien escribió el plan, y aquí es donde se decide.

## Por decidir (no se pasa como regla)

- **La ✕ en rojo**: 3 de los 4 canales la usan roja (`0uNJM6IGacI`, `CCUSpJkAfgU`, `RFyozYt443U`). Rompe «un acento sobre neutro», y ya está en la parte C.3 de `sintesis_motion.md`. Lo decide Lucas.
- **Tachar además el texto**: `CCUSpJkAfgU` 3:37 y `M578pw7lrqY` 5:44. Se lee peor, y con la ✕ y el apagado ya se entiende.
