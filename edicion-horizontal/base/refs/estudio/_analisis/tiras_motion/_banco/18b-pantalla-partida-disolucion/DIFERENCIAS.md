# 18b · Pantalla partida — referencia frente a nuestro vídeo

Nuestro: `out/2026-12-09_motion-banco.mp4`, bloque `partida`: ida f 2035–2066, vuelta f 2255–2287 (30 fps, 1920×1080).
Medido fotograma a fotograma sobre el vídeo final y contra el montaje limpio (`trabajo/limpio/t001.mp4`, mismo fotograma sin gráficos).
Tiras: `entrada.jpg` (f 2033–2070), `salida.jpg` (f 2253–2291), `acabado.jpg` (f 2150).

| Qué | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Duración de la ida | 31 f | 31 f (f 2035 → 2066; primer píxel visible en +4, quieto en +30) | sí |
| Duración de la vuelta | 32 f | 31–32 f (f 2255 → 2286; primer píxel en +3, pantalla completa en +29…+31) | sí |
| Curva del borde | in-out cúbica; pico 69 px/f = 3,0× la media | in-out cúbica (±1 px sobre la fórmula); pico 118 px/f en +15/+16 = 2,9× la media | sí |
| Borde izquierdo por fotograma (ida, x en px) | recorrido 742 px | +4 10 · +6 36 · +8 86 · +10 170 · +12 294 · +14 466 · +15 574 · +16 692 · +17 800 · +18 892 · +20 1040 · +22 1142 · +24 1208 · +26 1246 · +28 1262 · +30 1266 | curva sí; recorrido no (1266 px: parte de pantalla completa) |
| De dónde parte | el presentador YA era tarjeta (443×804 en x 1454, y 138) y crece a 1059×864 | de pantalla completa (1920×1080) a tarjeta 506×864 | no (otro punto de partida: en la referencia la tarjeta crece, en la nuestra el plano encoge) |
| Reparto del ancho | margen 7,7 % · gráfico 25,4 % (487 px) · hueco 4,0 % · presentador 55,2 % (1059 px) · margen 7,8 % | margen 7,7 % · zona gráfica 54,3 % (x 148–1190) · hueco 4,0 % (77 px) · presentador 26,4 % (506 px) · margen 7,7 % (148 px) | no: proporciones en espejo (presentador 26 % frente a 55 %). Viene del plan (`"caja": [0.66, 0.10, 0.923, 0.90]`) |
| Alto de las tarjetas | 80 % (864 px, y 108–972) | 80,0 % (864 px, y 108–971) | sí |
| Radio | ≈ 18 px | ≈ 15 px por ajuste (código 18) | sí (±3 px) |
| Filo | 1 px claro ≈ blanco 55 % | 1 px claro en los 4 lados (izq. #ADA49B, der. #B7997E, arriba #D4BEB4, abajo #BBA29F) | sí |
| Escala del vídeo dentro | 0,93 → 1,00 continua con el alto (cover) | ×1,000 hasta +14 y luego 0,980 · 0,964 · 0,944 · 0,928 · 0,916 · 0,904 · 0,892 · 0,884 · 0,880 · 0,876 · 0,872 · 0,868 · 0,864 (+27) | casi: hay un codo en +14/+15 (el vídeo no escala y de golpe empieza a 2 %/f) |
| Nitidez del presentador | nítido, sin desenfoque de movimiento | nítido (laplaciana 0,7–1,2 frente al limpio, sin caída en el pico de velocidad); siempre opaco | sí |
| ¿Por encima? | las dos tarjetas nunca se cruzan (hueco mínimo 77 px) | la tarjeta pasa POR ENCIMA del primer icono: «Lee» nace en f 2047 en x ≈ 658 con el borde en x 294; tapado f 2047–2050 (4 f), cortado en f 2051 (borde en x 692), visible entero desde f 2052 | no |
| Tarjeta del gráfico | tarjeta propia de 487×864 con su filo y su radio | no hay tarjeta: iconos sueltos sobre el lienzo | no |
| Fondo | degradado radial granate | lienzo oscuro: esquinas #0E0F14, centro libre #36332F, hueco #1F211D | no cuenta (tema) |
| Sonido | ninguno | ninguno en la transición (el «pop» de f 2047 es del icono) | sí |
| Corte de montaje dentro | ninguno durante el deslizamiento | corte de escala del montaje en f 2044 (+9, borde en x 124): la cara pasa de 175×237 a 192×266 px (×1,10 medido; el EDL dice ×1,2) | no |
| Cara dentro de la tarjeta | 183×262 px en tarjeta de 1059×864: izq. 428, der. 448, frente a 153 px del borde, barbilla a 449; cara = 17 % del ancho | ×1,0 (f 2100/2150): cara 140–148 px = 28–29 %; izq. 181–186, der. 178–180, frente a 189–205, barbilla a 466–471, aire sobre la coronilla 181–192 px; centrada (+1…+3 px) | centrado sí; tamaño relativo no (tarjeta estrecha) |

## Qué cambiar en el código

- `herramientas/montaje/motion_plan.py`, `CAJA_PARTIDA`: `[0.50, 0.10, 0.923, 0.90]` → `[0.371, 0.10, 0.923, 0.90]` (presentador 55,2 % del ancho, como la referencia; con 0.50 se queda en 42,3 %). Y en `out/motion-banco/plan.py` quitar la `"caja": [0.66, …]` del bloque `partida` (o dejarla solo si se quiere el espejo a propósito).
- `estudio/src/comun/Motion.tsx`, `Base`: `sv = max(c.w, min(1, c.h*1.08))` → escala continua con el alto de la caja (`sv = c.h + (1 − c.h)·(1 − p)` o cover directo), sin el `min(1, …)` que deja el vídeo a ×1,000 hasta +14 y hace el codo.
- `herramientas/montaje/motion_plan.py`, `items_motion` (bloque `partida`): la primera pieza de la zona gráfica no puede nacer antes de `ida + parte` (31 f): hoy el icono 1 nace en +12 (f 2047) → mínimo +17 (f 2052, cuando el borde ya ha pasado) o al acabar (f 2066).
- Cortes de escala del montaje dentro del bloque (f 2044 en pleno deslizamiento, y f 2091, 2177, 2219): medidos en esta versión; según el coordinador ya están resueltos en el código nuevo, no hay que tocar nada más.
- Zona gráfica: en la referencia es una tarjeta (25,4 % × 80 %, radio 18, filo 1 px); en `Motion.tsx` la zona gráfica de `partida` no dibuja tarjeta → añadirla con `RADIO_PARTIDA` y el mismo filo.

## Sobre el bruto

- ¿Tapa la cara? No: la cara queda entera, centrada a +1…+3 px, con 178–186 px de aire a cada lado y 181–192 px sobre la coronilla.
- Cortes de escala dentro de la tarjeta: f 2044 (→ ×1,2: cara 171 px = 34 %, aire arriba 159 px), f 2091 (→ ×1,0), f 2177 (→ ×1,3: cara 186–191 px = 37–38 % de la tarjeta, aire 146 px, 146–150 px a cada lado), f 2219 (→ ×1,0). Ninguno corta la cabeza, pero con ×1,3 la cara ocupa más de un tercio de una tarjeta de 506 px y los saltos se notan dentro de la tarjeta.
- ¿Se lee? Los tres iconos con su rótulo se leen (zona x 148–1190), pero ocupan solo el centro de una zona de 1042 px: queda vacío a izquierda y derecha.
- ¿Se sale? No. Resto en f 2033: un rastro de la burbuja de tecleo (pieza anterior, sale f 2028–2033) arriba a la izquierda, 2 f antes de empezar.
- Acabado a tamaño real (esquinas ×5): filo de 1 px continuo, sin dientes; radio regular en las 4 esquinas; sin halo.

## No comprobado

- El radio y el filo de la referencia vienen de su LEEME (no los he vuelto a medir sobre su vídeo).
- La escala del corte de f 2044 la mido por la cara (YuNet): ±3 %.
