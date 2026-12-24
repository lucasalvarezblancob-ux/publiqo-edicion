# El capítulo llena la pantalla: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_capitulo-lleno.md`. Motion está aislado: no va a la base ni lleva id G.

**Sustituye a B6 y B7 de `para_redactar/sintesis_motion.md`.** Se escribieron antes de aplicar la mejora. Cambia lo principal: el título no
tiene un alto fijo del 13–15 %, sino el **ancho** (62 % del cuadro). Con alto fijo, «EL PLAN» se quedaba en el 25 % del ancho.

Todo es de `base/refs/estudio/estilos/motion.md`. El ajuste es el mismo en los cuatro puntos: `MOTION_CAPITULO`, antes `"medido"`, ahora
`"lleno"`, en `estilos/motion.py`. En `motion_plan.py` el valor de serie sigue siendo `"medido"`.

## 1. § 2.10, tamaños

- **Hoy dice**: «número de capítulo ≈14, su etiqueta 3,7 y / su título ≈8;»
- **Qué se ve ahora**: 5 de 6 refs, de 5 canales, llenan con el propio texto o con lo que va junto a él:
  - `AdSRM63p9PA` 2:40,5: «EL MAYOR ERROR», 56 × 50 % del cuadro, centrado.
  - `KFRyal9l72o` 5:19,55: «Iluminación», 87 % del ancho, en una línea.
  - `enk-QHmP6DY` 1:03,2: «PASO / 1 / CLAUDE CODE + TU CARPETA», apilado y centrado, 65 % del ancho (en 2:24, con un título más corto, 38 %).
  - `0uNJM6IGacI` 4:00,9: número del 29 % del alto con el título al lado; el conjunto, ≈51 % del ancho.
  - `rStytOzzLwo` 6:11,7: título y tres imágenes, 82 × 54 %.
  - `M578pw7lrqY` 0:54,4 **explica el fallo**: ahí el texto es tan pequeño como el nuestro (número ≈14 %, título tarde) y lo que llena es el mapa. La tira 17 copió el texto sin el mapa.
- **Regla propuesta** (sustituye a la cita): «capítulo: número 23,5, etiqueta 3,7 y el título del **62 % del ancho**, entre 13 y 34 % del alto (`"medido"`: 14, 3,7 y 8, los de la tira 17, donde lo que llena es el mapa de al lado);»
- **Qué código la aplica**: `Motion.tsx` → `CapituloLleno` (`LLENO`).

## 2. § 2.4, cuándo entra el título

- **Hoy dice**: «- iconos y título de capítulo: en su palabra (`en`, `"titulo_en": ancla`).»
- **Qué se ve ahora**: a 1 fotograma, el título empieza a verse poco después del número y no espera a que se diga:
  - `0uNJM6IGacI`: 4:00,9, a los 5 f; 7:18,6 y 10:58,0, a los 7 f. Según su ficha lo enseña 2–7 s antes de decirlo.
  - `enk-QHmP6DY`: 1:03,2 y 2:24,3, a los 3 f.
  - `AdSRM63p9PA` 2:40,5: palabra a palabra; la última, a los 10 f de la primera.
  - En contra, `M578pw7lrqY` 0:54,4 lo trae en su palabra, con el mapa ya llenando el cuadro.
- **Regla propuesta** (sustituye a la cita): «- iconos: en su palabra (`en`); título de capítulo: 8 f después de su número, sin esperar a que se diga (`titulo_en` en segundos, si hay que retrasarlo a propósito).»
- **Qué código la aplica**: `motion_plan.py` (`lleno`).

## 3. § 5, fila `capitulo`, qué hace

- **Hoy dice**: «número grande, etiqueta y título apilados sobre el lienzo, que hace un paneo;»
- **Qué se ve ahora**: lo de los puntos 1 y 2.
- **Regla propuesta** (sustituye a la cita): «número, etiqueta y título apilados y **centrados, llenando el cuadro** (`MOTION_CAPITULO`), sobre el lienzo, que hace un paneo;»
- Y al final de la celda, **hoy dice**: «El conjunto deriva hasta el corte de salida». **Regla propuesta**: «El conjunto se acerca un 1 %/s hasta el corte de salida, sin irse del centro. `"lleno": False` en la pieza vuelve al tamaño de la tira 17: solo si al lado va algo que llene»
- **Qué código la aplica**: `Motion.tsx` → `CapituloLleno`; `motion_plan.py` (`lleno`, y la zona que deja a lo que sale a la vez).

El resto de la celda (rejilla, 27 f, número a los 4 f del corte) no cambia: es lo que Lucas aprobó.

## 4. § 5, fila `capitulo`, datos

- **Hoy dice**: «`n`, `arriba` (etiqueta), `titulo`, `titulo_en` (ancla), `de` (puntos n de total), `num_en`, `linea`, `sal`, `deriva: False`»
- **Regla propuesta** (sustituye a la cita): «`n`, `arriba` (etiqueta), `titulo` (va en una línea si cabe; el «|» solo dice por dónde partirlo si no cabe), `lleno`, `titulo_en` (en segundos), `de` (puntos n de total), `num_en`, `linea`, `sal`, `deriva: False`, `tam` y `tam_titulo` (mandan sobre el ajuste automático)»
- **Cuidado que hay que dejar escrito**:
  - Una píldora u otra pieza arriba o abajo a la vez necesita su `"zona"`: el capítulo encoge para dejarle sitio. Sin `"zona"`, `paso3_plan.py` avisa.
  - Títulos cortos y concretos: con Anton, a partir de unas 22 letras salen en dos líneas (antes con una letra ancha).
  - Solo dentro de un bloque. Sobre el presentador sigue como estaba.

## Por decidir (no se pasa como regla)

- **Capítulo sobre un clip oscurecido y desenfocado**, en vez de sobre el lienzo (Nate Gentile, `KFRyal9l72o`, 10 veces). Es de un solo canal y pide elegir el clip.
- **Número a la izquierda y título a la derecha** (Aleix, `0uNJM6IGacI`). Es otra composición que también llena; de un solo canal.
