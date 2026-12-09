# 31 · Vuelta con asentamiento — referencia frente a nuestro vídeo

Nuestro: `out/2026-12-09_motion-banco.mp4`, vuelta del bloque 3: la lista se desenfoca f 1804–1809, corte en f 1810, asentamiento hasta f 1886.
Escala y desplazamiento por registro (ECC) del vídeo final contra el montaje limpio, fotograma a fotograma.
Tiras: `entrada.jpg` (f 1802–1890), `salida.jpg` (f 1866–1890: el final del asentamiento; la «salida» de la referencia es su siguiente blur cut a gráfico 19 s después, que en el nuestro es la pantalla partida de f 2035, ver `18b`), `acabado.jpg` (f 1890).

| Qué | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Escala en el corte | ×1,245 | ×1,2463 | sí |
| Duración | 76 f | 76 f (×1,0002 en f 1886) | sí |
| Curva (bezier .16,.14,0,.97) | tabla de la referencia | +1 1,2420 · +2 1,2368 · +3 1,2302 · +4 1,2215 · +5 1,2105 · +6 1,1976 · +7 1,1839 · +8 1,1707 · +9 1,1584 · +10 1,1473 · +12 1,1283 · +14 1,1128 · +16 1,0998 · +18 1,0888 · +20 1,0792 · +25 1,0599 · +30 1,0453 · +35 1,0340 · +40 1,0251 · +45 1,0181 · +50 1,0126 · +55 1,0083 · +60 1,0050 · +65 1,0026 · +70 1,0010 · +76 1,0002 | sí (desvío ≤ 0,0007; +0,0013 en el corte) |
| Rebote | no | no | sí |
| Punto fijo | 50 % / 16 % = (960, 175) px | 50,6 % / 24,6 % = (972–973, 265–266) px | no: 91 px más abajo |
| Bajada del centro del cuadro | +90 px en el corte · 84 (+3) · 67 (+7) · 50 (+11) · 34 (+17) · 19 (+27) · 10 (+38) · 5 (+48) | +67,1 · 63,1 · 50,4 · 37,7 · 25,8 · 14,7 · 7,8 · 4,0 px; dx −3,5 px → 0 | no (25 % menos de recorrido, por el punto fijo) |
| Desenfoque del presentador (σ px) | 20 · 12 · 9 · 6,5 · 4,75 · 3,75 · 3 · 2,25 · 2 → nítido en +9 | 25,0 · 16,75 · 11,25 · 7,5 · 5,0 · 3,0 · 2,0 · 1,25 · 0,75 · 0,5 · 0,5 | casi: +5 px en el corte y cola más rápida (nítido en +7/+8) |
| Desenfoque del gráfico que se va | 0,5 · 1,5 · 2,5 · 4 · 5 · 8 | 0 · 0,75 · 2,0 · 3,5 · 5,75 · 8,0 (f 1804→1809) | sí |
| Corte | seco, sin mezcla | seco (f 1809 100 % lista, f 1810 100 % presentador) | sí |
| Sonido | ninguno | ninguno | sí |
| Punto fijo respecto al pelo | cae en la línea del pelo / tope de la caja de la cara: ≈ 125 px POR DEBAJO del tope del pelo rizado (cara − 0,61 × ancho de cara) | cae en el fondo, 34 px POR ENCIMA de la coronilla en el corte y 21–22 px por encima al acabar (cara − 0,94 × ancho de cara) | no |

## Qué cambiar en el código

- `estudio/src/comun/Motion.tsx`, `Base`: `aye = cara_y − cara_w·16/9` (aquí 0,247) → `aye = cara_y − cara_w·0,61·16/9` (aquí ≈ 0,165; con la cara de la referencia da su 16 %): el punto fijo en la línea del pelo, no por encima de la cabeza.
- `estudio/src/comun/Motion.tsx`, `Base`: el `filter: blur()` va en el mismo `div` que `scale(esc)` → 20 px × 1,245 = 25 px en pantalla. Poner el filtro en un contenedor por fuera de la escala, o dividir el radio por `esc` (`blur_vuelve / esc`).
- `estudio/src/comun/Motion.tsx`, `desenfoqueCorte` (entrada): `16·0,68^k` normalizado a 0 en 10 f → para la vuelta, caída ≈ ×0,75 por fotograma sin forzar el 0 en +10 (la referencia aún tiene 2 px en +8).

## Sobre el bruto

- ¿Corta la cabeza al empezar? No. En el corte (×1,246) la coronilla está en y ≈ 308 y la cara en y 326–584; quedan ≈ 308 px de aire arriba. La ventana visible del plano es x 192–1733, y 53–919.
- La coronilla se mueve poco: y 308 (f 1810) · 306 (1815) · 304 (1820) · 301 (1825) · 299 (1830) · 294 (1840) · 292 (1850) · 287 (1860) · 288 (1886): 20 px en total. La cabeza «se asienta» casi sin bajar, y lo que se mueve es el cuerpo y el fondo; en la referencia la cabeza baja con el cuadro porque el punto fijo está dentro del pelo.
- Con el punto fijo de la referencia (16 % → y 175 con esta cara ≈ y 178) la cabeza tampoco se cortaría: la coronilla quedaría en y ≈ 331 en el corte.
- Las palabras («Tu…») entran en f 1884, con la escala ya en ×1,0002: no chocan con el asentamiento.
- Acabado a tamaño real: sin bordes negros en ningún fotograma (el plano ampliado cubre el cuadro: mínimo ×1,0002).

## No comprobado

- El tope del pelo de la referencia (y ≈ 45–50) lo estimo sobre su `acabado.jpg`; su cara, con YuNet (x 895–1083, y 177–403).
- El desenfoque nuestro en el corte está ajustado contra el limpio escalado: ±1 px por encima de 15 px.
