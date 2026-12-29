# Ningún texto por debajo del 3 % del alto: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_letra-minima.md`. Motion está aislado: no va a la base ni lleva id G. (La base tiene lo suyo, `TEXTO_MIN`, G014: otras piezas y otro número.)

**Sustituye a A7 de `para_redactar/sintesis_motion.md`**, que se escribió antes de aplicar la mejora. Cambian dos cosas:
- la regla ya la aplica el código y avisa si no cabe;
- los números de las refs. Vueltas a medir, `M578pw7lrqY` baja a ≈3 % (A7 decía 4,5) y `4FyQ-_3jDh4` 1:20,4 no tiene ninguna letra.

Todo es de `base/refs/estudio/estilos/motion.md`. **Ajuste**: `MOTION_LETRA_MIN` en `estilos/motion.py`; antes `0`, ahora `0.03`. Con 0 sale lo de antes.
**La regla antigua, en una frase**: los textos secundarios iban en proporción al texto grande, sin mínimo, y salían al 1,6–2,5 % del alto.

## 1. § 2.10, tamaños

- **Hoy dice**: «resaltador 1,04 em del texto; palabra gigante 9–23; píldora CTA 6,5–13.»
- **Qué se ve ahora**: la letra más pequeña que ponen, en % de alto de mayúscula. Medido otra vez en el vídeo original:
  - `M578pw7lrqY` 5:43,97: ≈3,0, y es un sobretítulo («En su lugar», sobre «sigue subiendo vídeos»).
  - `0uNJM6IGacI` 7:15,2: ≈3,6, la fila de su lista (su ficha da 3,1 como mínimo del vídeo).
  - `rStytOzzLwo` 0:36,6 y 6:10,5: 3,0 («No Face») y 2,7 («The closing window»).
  - `RFyozYt443U` 13:56: 2,9 el título de cada caja; los ejemplos, al 2,1, no se leen.
  - De las fichas, sin volver a medir: 3,0 en `2drvLH-3o0Q`, 3,1 en `M_1IGXSQX_g`, 4,0 en `AdSRM63p9PA`, 4,3 en `DBdC5Y5vNuo`.
  - Por debajo, las fichas lo apuntan como fallo suyo: `CCUSpJkAfgU` (1,7–2,3), `wiGnEnTsihc` (2,8, «se lee mal»), `DBdC5Y5vNuo` (≈2), `M_1IGXSQX_g` (1,8).
  - En `reset-dopamina`: 1,6 el sobretítulo de la lista de 1:32, 2,0 el de 2:24, 2,1 las píldoras, 1,9 el pie de los iconos y 2,5 la frase de 2:54.
- **Regla propuesta** (sustituye a la cita): «resaltador 1,04 em del texto; palabra gigante 9–23; píldora CTA 6,5–13. **Nada que haya que leer, por debajo del 3 %** (alto de mayúscula: 32 px a 1080p;
  `MOTION_LETRA_MIN`): sobretítulos, píldoras, pies de icono, CTA, etiquetas. Lo hace el código. Si no cabe, sale lo más grande que quepa y paso3 dice `AVISO LETRA`: se arregla con menos
  palabras, menos cosas o más zona. `"letra_min": 0` en una pieza lo quita.»
- **Qué código la aplica**: `motion_plan.py` → `letra_minima` (mide con la letra del creador, ve lo que cabe y avisa); `Motion.tsx` → `cuerpo`, `chico` y `sobre`.

## 2. § 5, fila `cta`

- **Hoy dice**: «píldora del 10 % del alto (a 8 % la letra medía 21 px a 1440p) |»
- **Qué se ve ahora**: con la píldora al 10 %, la letra seguía al 2,5 %.
- **Regla propuesta** (sustituye a la cita): «píldora del 10 % del alto, con la letra al 3 %. En una línea caben unas 60 letras |»
- **Qué código la aplica**: el mismo.

## 3. § 5, fila `iconos`, para qué

- **Hoy dice**: «discos con icono que nacen de un punto, cada uno en su palabra, y la fila se recentra (tira 09; aquí sí rebota) |»
- **Qué se ve ahora**: en `reset-dopamina` 0:41, «Te cuesta más disfrutar» en media pantalla sale al 2,4 % aunque se agrande todo lo que cabe.
- **Regla propuesta** (sustituye a la cita): «discos con icono que nacen de un punto, cada uno en su palabra, y la fila se recentra (tira 09; aquí sí rebota). **Pie de una o dos palabras cortas** («Sin enfoque»,
  no «Te quita enfoque»): en una pantalla partida con tres iconos, una frase no llega al 3 % |»
- **Qué código la aplica**: ninguno; es cómo se escribe el plan. `AVISO LETRA` lo recuerda.

## 4. § 3, última frase de la viñeta «Sobre el presentador»

- **Hoy dice**: «Las píldoras no bajan del 72 % del alto (las manos).»
- **Qué se ve ahora**: al agrandar las de `reset-dopamina` 0:15 salía una sexta fila que, dentro de ese 72 %, tapaba los dedos en 0:21.
- **Regla propuesta** (sustituye a la cita): «Las píldoras no bajan del 72 % del alto (las manos). Para llegar al 3 % **crece la letra dentro de la píldora**, no la píldora, y sobre el presentador nunca sale una fila más.»
- **Qué código la aplica**: `motion_plan.py` → `letra_minima` (rama `pildoras`) y `Motion.tsx` → `Pildoras`.

## Por decidir (no se pasa como regla)

- **La dirección de la web en el marco de navegador** (`captura`, `url`) sigue al 1 %: es decorado, no hay que leerla. Si un día importa, mejor en un sobretítulo.
