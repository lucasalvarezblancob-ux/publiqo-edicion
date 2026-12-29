# La pantalla partida se vacía antes de que él la pise: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_partida-vacia-antes.md`. Motion está aislado: no va a la base ni lleva id G.

**Sustituye a B1 y B2 de `para_redactar/sintesis_motion.md`**, que se escribieron antes de aplicar la mejora. Sus dos citas valen; cambian
la regla y las referencias, porque al volver a mirarlas a 1 fotograma dos no decían eso:

- `_cL6dYjz5H0` 16:57,44 es cuando **empieza** esa escena. El medidor se va en 17:05,6, en unos 10 f, y luego quedan 5 f limpios antes del corte.
- `0uNJM6IGacI` 7:55,7 **no vacía el panel**: la captura se queda, se desenfoca y él crece por encima. Lo que quita antes son sus letras y marcas.

## 1. `base/refs/estudio/estilos/motion.md`, § 3, fila `partida`

- **Hoy dice**: «y a la vuelta las piezas no se funden: el presentador las tapa al volver.»
- **Qué se ve ahora**: 5 refs de 3 canales quitan el gráfico antes de que él lo ocupe.
  - `CCUSpJkAfgU` 5:31,53: el gráfico desaparece de un fotograma al siguiente, sin fundido, justo cuando él empieza a crecer, y crece 13 f sobre el lienzo vacío.
  - `0uNJM6IGacI` 7:55,4 y 9:27,2: rótulo, recuadro y subtítulo se apagan en 5–7 f y ya no están 2–4 f antes de que él empiece a crecer.
  - `eSKtElOffVU` 22:10,2 y 24:01,0: el dibujo se desenfoca en 7–10 f y después aparece él.
  - `_cL6dYjz5H0` 17:05,6: unos 10 f de fundido antes del corte.
  - `DBdC5Y5vNuo` 0:14,4: la tarjeta se desenfoca mientras se mueve la cámara. Es a la vez, no antes.
  - Otra forma de no taparlo: el corte seco (`R9HLtrNlRj4`, 15 de 15 partidas; `CCUSpJkAfgU`, todas menos dos).
- **Regla propuesta** (sustituye a la cita): «y a la vuelta **la zona gráfica se apaga en 7 f** (piezas y panel, opacidad y desenfoque) y acaba justo cuando su tarjeta la va a pisar: él nunca crece por encima de algo encendido (`MOTION_TRANS["vacia"]`; 0 = las tapa). `"vuelta": "corte"` vuelve en seco, con las piezas puestas hasta el corte.»
- **Qué código la aplica**: `motion_plan.py` (`_pisa()` calcula el fotograma; `vacia` en las piezas y en el lienzo) y `Motion.tsx` (`PiezaMotion` y `Lienzo`).
- **Ajuste**: `MOTION_TRANS["vacia"]`, antes 0, ahora 7, en `estilos/motion.py`. En `motion_plan.py` el valor de serie sigue siendo 0.

## 2. `motion.md`, § 3, fila `tarjeta`

- **Hoy dice**: «(`"vuelta": "crece"` → crece en 10 f ease-in-out, como AT-nichos)»
- **Qué se ve ahora**: es el caso de `0uNJM6IGacI`: las letras se van antes de que él empiece a crecer.
- **Regla propuesta** (sustituye a la cita): «(`"vuelta": "crece"` → crece en 10 f ease-in-out, como AT-nichos, con la zona gráfica ya apagada, igual que en `partida`)»
- **Qué código la aplica**: el mismo.

## 3. `motion.md`, § 3, viñeta de las piezas de un bloque

- **Hoy dice**: «Una pieza que llega al final de su bloque **se va con él** (con el corte, o tapada por el presentador que crece o vuelve): sin fundido propio y sin lienzo vacío.»
- **Qué se ve ahora**: lo mismo que en 1.
- **Regla propuesta** (sustituye a la cita): «Una pieza que llega al final de su bloque **se va con él**: con el corte, sin fundido propio; si él crece o vuelve deslizándose, apagándose justo antes de que la pise. Lo último que entra tiene que verse al menos 1 s antes de apagarse: paso3 avisa si no llega.»
- **Qué código la aplica**: `motion_plan.py` (`sin_salida` y `vacia`; el aviso sale con las piezas que se apagan así).

## Por decidir (no se pasa como regla)

- **Capturas**: ahora se apagan como todo lo demás. Aleix las deja puestas y desenfocadas mientras crece encima (`0uNJM6IGacI` 7:55,7 y 9:27,7). Es de un solo canal y ninguna partida de Lucas lleva captura: no se ha hecho.
- **Empujar el panel** con el borde de su tarjeta, que es lo que hace Adrián en sus 15 partidas (`eSKtElOffVU` 3:08,44; 42–45 f a 25). También es de un solo canal.
