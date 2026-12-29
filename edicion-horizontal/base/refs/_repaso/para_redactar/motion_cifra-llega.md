# La cifra acaba de contar cuando se dice: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_cifra-llega.md`. Motion está aislado: no va a la base ni lleva id G.

**Sustituye a B9 de `para_redactar/sintesis_motion.md`.** Cambia lo principal: la cifra no acaba en su ancla, sino en **su número**, que el
programa busca en la voz. El ancla solo dice desde cuándo puede verse.

Todo es de `base/refs/estudio/estilos/motion.md`. El ajuste es `MOTION_CIFRA`, antes `"sale"`, ahora `"llega"`, en `estilos/motion.py`. En
`motion_plan.py` el valor de serie sigue siendo `"sale"`.

## 1. § 2.4, cifras

- **Hoy dice**: «- cifras: cuentan en 24 f desde su ancla y la unidad llega 9 f después de acabar;»
- **Qué se ve ahora**: 7 de 7 cuentas miradas a 1 fotograma, de 5 refs y 5 canales, enseñan el último dígito mientras se dice el número (f a 30 fps desde que empieza la palabra):
  - `4FyQ-_3jDh4` 0:17,08: «100 %», +5; entra 41 f antes.
  - `0uNJM6IGacI` 0:01,70: «30», +5; entra 10 f antes. 4:13,40: «100.000», +17, y 10:09,30: «99,9 %», +41; las dos esperan 10 f en 0.
  - `CCUSpJkAfgU` 6:23,60: «74 ¢», +7; entra 11 f antes.
  - `eSKtElOffVU` 2:28,9: «675», de 0 a +3; cuenta desde ≈82 f antes.
  - `KFRyal9l72o` 18:38,7: «4 días» (no «40», como decía la mejora), de 0 a +3.
  - En contra, según sus fichas: `enk-QHmP6DY` 0:28,67 y `R9HLtrNlRj4` 5:19,24 arrancan antes pero acaban después.
- **Regla propuesta** (sustituye a la cita): «- cifras: **el último dígito sale cuando se dice el número** (3 f después de empezar a decirlo; `MOTION_CIFRA`). Para eso la pieza entra antes que su ancla, o espera en el 0 unos 10 f y cuenta más despacio. Si entra con el corte de su bloque y no hay sitio, cuenta en lo que quede (mínimo 12 f). La unidad, 9 f después, o en su palabra con `etiqueta_en`;»
- **Qué código la aplica**: `motion_plan.py` → `numero_dicho`, `cuenta_cifra`, `CIFRA`; `Motion.tsx` → `Cifra`.

## 2. § 5, fila `cifra`

- **Hoy dice** (qué hace): «cuenta hasta la cifra en 24 f con ease-out expo; la unidad llega 9 f después (tira 15)»
- **Regla propuesta** (sustituye a la cita): «cuenta hasta la cifra en 24 f con ease-out expo y **llega a ella cuando se dice** (§ 2.4); la unidad, 9 f después (tira 15)»
- **Hoy dice** (datos): «`hasta`, `desde`, `prefijo`, `sufijo`, `dec`, `etiqueta`, `arriba`, `dur_f`, `etiqueta_en`; con € o $, caja registradora»
- **Regla propuesta** (sustituye a la cita): «`hasta`, `desde`, `prefijo`, `sufijo`, `dec`, `etiqueta`, `arriba`, `dur_f`, `etiqueta_en`, `llega_en` (ancla: cuándo se dice el número, si la voz lo trae con letras), `llega: False` (cuenta desde su ancla); con € o $, caja registradora en el último dígito»
- **Cuidado que hay que dejar escrito**:
  - El ancla es la palabra del número, o una de hasta 3 s antes. Más lejos, o si la voz dice «mil» y no «1.000», `paso3_plan.py` avisa y la cifra se queda como antes: se arregla con `llega_en`.
  - Un número tras una pausa sale antes de tiempo, porque la voz no alinea las cifras: se escribe en `NUMEROS` de `proyecto.py` (`{"24": "veinticuatro"}`) y se repite el paso 1.
  - En un número grande que es lo primero tras el corte, el bloque empieza un poco antes.

## Por decidir (no se pasa como regla)

- **La unidad, puesta desde el principio.** En 6 de las 7 cuentas la unidad ya se ve antes de que acabe la cuenta («0 días», «0,0 %», «al mes»). La nuestra sale 9 f después, como en la tira 15. Yo no lo cambiaría de serie: en `reset-dopamina` va en su palabra y queda bien. Pieza a pieza ya se puede con `"etiqueta_en": 0`.
- **La cifra en una tarjeta sobre la captura** (Aleix, `0uNJM6IGacI` 4:13). De un solo canal, y es otra pieza.
