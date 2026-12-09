# 18 · Encogido a tarjeta — referencia frente a nuestro vídeo

Nuestro: `out/2026-12-09_motion-banco.mp4`, bloque `tarjeta`: la máscara se cierra en f 875–888 (f 874 = pantalla completa, 1 f después del corte desde el capítulo); vuelta por corte en f 1016→1017.
Tiras: `entrada.jpg` (f 872–892), `salida.jpg` (f 1014–1019), `acabado.jpg` (f 930).

| Qué | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Duración | 14 f (quieta en +13) | 14 f (f 875 → 888; píxel exacto en +13/+15) | sí |
| Caja por fotograma (ancho×alto) | 1426×1050 · 1104×1030 · 912×1018 · 797×1011 · 727×1007 · 684×1004 · 657×1003 · 640 · 630 · 625 · 622 · 621 · 620 | 1411×1048 · 1102×1030 · 914×1018 · 799×1010 · 729×1006 · 686×1002 · 660×1002 · 643 · 634 · 628 · 625 · 623 · 620 | sí (≤ 4 px salvo el primero: 15 px) |
| Avance del ancho (curva) | 0,38 · 0,63 · 0,78 · 0,86 · 0,92 · 0,95 · 0,97 · 0,985 · 0,99 | 0,391 · 0,629 · 0,773 · 0,862 · 0,916 · 0,949 · 0,969 · 0,982 · 0,989 | sí |
| Caja final | (70, 41) 620×1000 | (70, 41) 619×1000 (x 70–688, y 41–1040) | sí |
| ¿Escala el vídeo? | no: se cierra la máscara y el vídeo se desliza (−580 px) | no: ×1,00; se desliza −223 · −361 · −445 · −496 · −528 · −547 · −558 · −565 · −570 · −572 · −574 · −575 · −576 px; dy 0 | sí (4 px menos de recorrido) |
| Radio | ≈ 30 px | ≈ 28 px por ajuste (código 30,2) | sí |
| Borde / sombra | ninguno | ninguno (fondo junto a la tarjeta plano #101116) | sí |
| Desenfoque de movimiento | no | no | sí |
| Qué entra con ella | panel blanco desde +0, por detrás de la tarjeta, desenfocado y creciendo; filas en +6/+9/+12/+15 (stagger 3 f) | el panel de la captura funde lineal f 875→884 ya en su sitio (sin crecer, sin desenfoque, sin stagger) | no |
| Hueco tarjeta–panel | 91 px | 90 px (689 → 779) | sí |
| Vuelta | corte seco | corte seco f 1016→1017 | sí |
| Sonido | whoosh desde −5 f, pico en el corte, se apaga en +8 | ninguno (el plan lo quita: `"whoosh": False`) | no |
| Fondo | blanco roto #F7F5F6 con trama de puntos | oscuro #0E0F14 | no cuenta (tema) |
| Cara dentro de la tarjeta | 193×249 px (31 % del ancho); izq. 231, der. 196, frente a 217 px del borde, barbilla a 533 del inferior; aire sobre el pelo 134 px; centro vertical 34 % | f 890: 165×231 px (27 %); izq. 228, der. 226, frente a 253, barbilla a 516; aire sobre la coronilla 243 px; centro vertical 37 % | casi: cara 15 % más pequeña y 110 px más de aire arriba |

## Qué cambiar en el código

- `out/motion-banco/plan.py`, bloque `tarjeta`: `"whoosh": False` → quitarlo (el código por defecto ya pone `whoosh-short` 0,16 en −5 f, que es donde lo lleva la referencia).
- `estudio/src/comun/Motion.tsx`, `Captura` (cuando entra con un bloque `tarjeta`): fundido lineal de 10 f en su sitio → entrada desde +0 por detrás de la tarjeta con desenfoque que se enfoca y escala creciente, y el contenido por filas con 3 f de stagger (+6/+9/+12/+15).
- `estudio/src/comun/Motion.tsx`, `Base` (encuadre en tarjeta): para igualar el aire de la referencia (134 px sobre el pelo, cara = 31 % del ancho), escalar el vídeo dentro de la tarjeta ×1,15 con el ancla en la cara: hoy ×1,00 → cara 27 % y 243 px de aire.

## Sobre el bruto

- ¿La tarjeta enseña la cara? Sí, entera y centrada: f 890 cara x 298–463, y 294–525 dentro de la caja 70–689 × 41–1041 (228 px a la izquierda, 226 a la derecha, +1 px de centro). f 930: 229 / 214 / frente a 258 / barbilla a 518. f 1016: 217 / 223 / 261 / 517.
- Cortes de escala del montaje dentro de la tarjeta: f 946 (→ ×1,2: cara 189×270, izq. 220, der. 210, frente a 236, aire 220 px; 30–32 % del ancho) y f 991 (vuelve a ×1,0). No cortan la cabeza; con ×1,2 el encuadre se parece más al de la referencia que con ×1,0.
- ¿Se sale algo? No. El sello funde f 1012–1016 antes del corte; esto y los cortes de escala dentro de la tarjeta (f 946, f 991) ya están resueltos en el código nuevo, según el coordinador.
- Acabado a tamaño real (esquinas ×4): borde limpio, sin filo ni halo; las cuatro esquinas con el mismo radio. Junto a la esquina inferior no hay sombra (como la referencia).

## No comprobado

- El whoosh de la referencia (nivel y forma): lo tomo de su LEEME; en el nuestro no hay sonido que medir.
- La entrada del panel de la referencia (×0,6/f, desenfoque) no la he vuelto a medir: está en su LEEME y en su tira.
