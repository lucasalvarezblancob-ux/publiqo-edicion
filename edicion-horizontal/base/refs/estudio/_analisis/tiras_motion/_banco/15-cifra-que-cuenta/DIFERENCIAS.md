# 15 · Cifra que cuenta — banco frente a la referencia (2026-12-09)

**Nuestro:** `out/2026-12-09_motion-banco.mp4`, pieza `cifra` sobre el presentador, f 58–121: sobretítulo «RESETEAR TU MENTE EN», «24»
contando desde 0 y etiqueta «HORAS». **Referencia:** `../../15-cifra-que-cuenta/LEEME.md` (cuenta 0 → N en 24 f con `Math.round` de
`Easing.out(Easing.exp)`, a pantalla completa sobre una rejilla desenfocada).
**Cómo se ha medido:** capa renderizada con alfa (1080p): el valor se lee en cada fotograma; opacidad, σ y subida por ajuste al reposo de los
dígitos (caja de reposo x 307–567), del sobretítulo y de la etiqueta por separado. Scripts y salidas:
`refs/estudio/_analisis/tiras/banco/15-cifra-que-cuenta/`.
**Tiras:** `entrada.jpg` f 57–84 · `salida.jpg` f 113–125 · `acabado.jpg` f 100.

## Tabla

| Valor | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Valor por fotograma | curva `round(N·(1 − 2^(−10·t/24)))`; el primer fotograma visible enseña «0» | f 58: 0 (invisible) · f 59–73: 1, 7, 11, 14, 17, 19, 20, 21, 22, 22, 23, 23, 23, 23, 24 = la misma curva con N = 24 | sí la curva; el «0» no se llega a ver |
| Duración de la cuenta | 24 f nominales | 24 f nominales; el 24 queda fijo en f 73 (15 f, por el redondeo) | sí |
| Dígitos: opacidad al aparecer | 0,42 · 0,69 · 0,83 · 0,91 · 0,96 · 0,96 · 0,98 | 0 (f 58) · 0,47 · 0,72 · 0,86 · 0,94 · 0,98 · 1,00 (f 59–64) | sí, pero 1 f tarde |
| Dígitos: desenfoque σ (px) | 8 · 4 · 1,5 · 1 · 0 | 4,4 · 2,3 · 1,3 · 0,8 · 0 | **no**: la mitad |
| Dígitos: subida (px) | +18 · +7 · +5 · +4 · +1 · 0 | +9,7 · +5,1 · +2,6 · +1,1 · +0,4 · 0 | **no**: la mitad en el primer fotograma |
| Dígitos: escala | 1 | 1,000 | sí |
| Ancho al cambiar de dígito | cambia (no tabular) | cambia (Anton no tiene cifras tabulares aunque el código las pide) | sí |
| Alto de los dígitos | 230 px (21,3 % del alto) | 241 px (22,3 %), y 399–640; «24» mide 260 px de ancho (x 307–567) | casi (+5 %) |
| Estilo de los dígitos | cursiva ≈9°, rojo #FF3A2F | redonda (Anton), lima #E6EC52 | a propósito (letra y acento) |
| Etiqueta: cuándo | 9 f después de acabar la cuenta | visible f 76, en su palabra («horas» suena en f 75,0; `etiqueta_en` f 75), 3 f después del 24 | a propósito (anclada a la voz) |
| Etiqueta: opacidad | 0,30 · 0,70 · 0,92 · 0,98 · 1 | 0,47 · 0,74 · 0,88 · 0,96 · 1,00 (f 76–80) | sí |
| Etiqueta: desenfoque σ (px) | 8 · 4 · 2 · 1 · 0 | 4,2 · 2,1 · 1,0 · 0 | **no**: la mitad |
| Etiqueta: subida (px) | +9 · +5 · +2 · +1 · 0 | +5 · +2 · +1 · 0 | **no**: la mitad |
| Etiqueta: tamaño | cuerpo ≈60 px (5,5 %), minúsculas | cuerpo 54 px (5,0 %), MAYÚSCULAS de 40 px (3,7 %), blanco #FFFFFF | casi (−10 %) |
| **Hueco dígitos → etiqueta** (base a tope) | 111 px | 57 px | **no** (la mitad) |
| Sobretítulo | no tiene | «RESETEAR TU MENTE EN», 28 px de alto (2,6 %), lima, tracking 0,15 em, y 340–368; entra como los dígitos (σ 4,3, +5 px) | añadido nuestro |
| Centrado de las tres líneas | todo al eje del cuadro (x 958) | eje de la zona x 432; sobretítulo x 429, dígitos x 437, etiqueta x 434 | casi: 8 px entre la línea de arriba y los dígitos |
| Posición | centro del cuadro (x 958, y 451), a pantalla completa | sobre el presentador, a la izquierda: x 133–725, y 340–737 | distinto uso (pieza corta sobre el bruto) |
| Salida | con la escena: barrido de 4 f | fundido propio f 116–120: 0,84 · 0,67 · 0,50 · 0,33 · 0,17, σ 0,2 → 6,8, sin movimiento; f 121 sin pieza (y en f 121 entra ya la pieza `palabras`) | no comparable (sin escena propia) |
| Sombra / caja | ninguna (fondo propio) | sombra de texto, sin caja | hace falta sobre el bruto |
| Sonido | sin confirmar (no se ve tic) | ninguno | sí |
| Fuente | — | Anton + Montserrat 700 | a propósito |

## Qué cambiar en el código (solo lo que no coincide)
1. **Desenfoque y subida a la mitad, 1 f tarde** — `estudio/src/comun/Motion.tsx`, `entrada()`: `p = decae(f)` vale 0 en el fotograma 0, así
   que el primer fotograma no se ve y en el primero visible (opacidad 0,46) ya solo queda el 54 % de `b0` y `dy`. Valor actual:
   `o: p, blur: (1 − p)·b0, y: (1 − p)·dy` → pedir `o = decae(f + 1)`, y `blur`, `y` con `1 − decae(f)`. Con eso los dígitos
   (`vida(…, 6, 8, 1, 18)`) dan 0,46 · 0,72 · 0,86 · 0,94, σ 8 · 4,3 · 2,2 · 1,1 y +18 · +9,7 · +5 · +2,5 desde f 58, y el primer fotograma
   enseña «0» como la referencia. La etiqueta (`entrada(…, 5, 8, 1, 9)`): σ 8 · 4,2 · 2,1 y +9 · +4,7 · +2,3.
2. **Hueco de la etiqueta** — `Cifra`: `marginTop: tam * 0.1` (57 px de base a tope) → `tam * 0.32` (≈116 px, lo de la ref a nuestra escala).
3. **Tamaño de la etiqueta** — `Cifra`: `fontSize: tam * 0.2` (54 px) → `tam * 0.22` (60 px).
4. **Alto de los dígitos** — `Cifra`: `tam ?? 0.25` da 22,3 % de tinta → `0.24` para el 21,3 % de la ref (motion.md dice ≈21).
5. **Centrado** — `Cifra`: el tracking mueve los centros: el sobretítulo (`letterSpacing: "0.15em"`) queda 3 px a la izquierda del eje y los
   dígitos (`"-0.02em"`) 5 px a la derecha. Compensar con `paddingLeft: "0.15em"` en el sobretítulo y `paddingRight: "0.02em"` en los dígitos.

## Sobre el bruto
- ¿Tapa la cara? No. Hueco a la oreja: 96 px en f 62 y 90 px en f 70 (plano a ×1,25, sobretítulo hasta x 725); 158 px en f 100 (tras el
  corte a ×1,0 de f 87).
- ¿Se lee? Sí: lima de 241 px sobre la madera; la etiqueta blanca de 40 px también.
- ¿Se sale? No: x 133–725, y 340–737 (37 % del alto), a la altura de la cara (y 271–550).
- Acabado al 100 % y ×2 (f 100): bordes limpios, sombra sin corte; único defecto, los 3–8 px de descentrado entre líneas (punto 5).

## No comprobado
- La variante a pantalla completa (en bloque) y con prefijo/sufijo o decimales. El sonido solo en fx.wav (sin señal en f 58–121).
- El instante real de «horas» en el audio (transcripción, ±1–2 f).
