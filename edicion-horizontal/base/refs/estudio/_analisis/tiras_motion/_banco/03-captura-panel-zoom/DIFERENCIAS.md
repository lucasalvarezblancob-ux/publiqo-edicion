# 03 · Captura en panel con zoom — referencia frente a nuestro vídeo

Nuestro: vídeo del banco (copia medida: `Desktop\pruebas-skill\motion-banco\nuestro_v1.mp4`), pieza `captura` dentro del bloque `tarjeta`: fundido f 875–884, zoom f 886–914, sale por corte en f 1017.
Escala del zoom por registro (ECC) de la captura contra f 885, fotograma a fotograma.
Tiras: `entrada.jpg` (f 873–888), `zoom.jpg` (f 884–918), `salida.jpg` (f 1014–1021), `acabado.jpg` (f 885), `acabado_zoom.jpg` (f 940).

| Qué | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Fundido de entrada | 0,04 · 0,15 · 0,26 · 0,38 · 0,49 · 0,58 · 0,69 · 0,80 · 0,91 · 0,99 (10 f, lineal, +0,11/f) | 0,10 · 0,20 · 0,30 · 0,40 · 0,50 · 0,60 · 0,70 · 0,80 · 0,90 · 1,00 (f 875→884, lineal) | sí |
| Qué funde | solo el contenido: el panel ya estaba | el panel entero con su barra | casi |
| Escala / desplazamiento / desenfoque en la entrada | ninguno | ninguno | sí |
| Zoom: duración y curva | 28 f, in-out cúbica simétrica | 28 f (f 886→914), in-out cúbica simétrica (mitad en +14: 0,495; máx. +4,6 %/f); avance igual que la referencia ±0,02 | sí |
| Zoom: cantidad | ×1,00 → ×1,784 | ×1,00 → ×1,462 | no (−18 %) |
| Zoom: escala por fotograma | — | 0,999 · 0,9985 · 0,9991 · 1,0007 · 1,0037 · 1,0089 · 1,0165 · 1,0272 · 1,0415 · 1,0599 · 1,0827 · 1,1107 · 1,1442 · 1,1838 · 1,2300 · 1,2761 · 1,3158 · 1,3493 · 1,3772 · 1,4000 · 1,4185 · 1,4327 · 1,4434 · 1,4511 · 1,4562 · 1,4593 · 1,4610 · 1,4616 · 1,4617 | — |
| Arranque del zoom | limpio | la escala cae −0,10/−0,15 % en f 886–887 antes de subir (la deriva acumulada ×1,0018 se pone a cero al empezar el zoom) | no (salto de ≈ 1 px) |
| Punto fijo del zoom | uno solo: (593, 268) = 20,6 % / 26,4 % del panel | se mueve: de y ≈ 415 a y 363 (52 px) durante el zoom; al acabar (776, 363) = borde izquierdo de la página, 18 % de su alto | no |
| Deriva tras el zoom | ≈ 0,45 %/s | ×1,0023 (f 930) → ×1,0151 (f 1016) = 0,44 %/s | sí |
| Tamaño del panel | 1640×880 px = 85,4 % × 81,5 % | 1013×682 px = 52,8 % × 63,1 % (x 779–1791, y 199–880): comparte pantalla con la tarjeta | no |
| Radio | ≈ 24 px | ≈ 21,5 px por ajuste (código 23,8) | sí |
| Borde | ninguno | contorno de 1 px ≈ #333439–#41413E en los 4 lados | no |
| Sombra | `0 20px 60px` negro 10 %, se pierde a ≈ 75 px | no medible sobre el lienzo oscuro (−2…−6 niveles bajo el panel) | no comprobable |
| Marco de navegador | ninguno: la página blanca recortada por el panel | barra de 49 px #1A191C con semáforo (#F96154 / #FFBB2D / #27C53A) y píldora de URL #29282D | no (decisión del plan: `"marco": "navegador"`) |
| Hueco con la tarjeta | 91 px | 90 px | sí |
| Fondo | gris #E7E6EB con viñeta | oscuro: esquinas #0E0F14, sobre el panel #17181A | no cuenta (tema) |
| Salida | la tarjeta del presentador crece a pantalla completa en 10 f (in-out cuadrática) y el contenido se desenfoca | corte seco f 1016→1017 con todo el bloque | no |
| Sonido | ninguno | ninguno | sí |

## Qué cambiar en el código

- `estudio/src/comun/Motion.tsx`, `Captura`: el reloj de la deriva (`tDer`) se reinicia al empezar cada zoom → que la deriva siga acumulada (sumarla a la escala de partida del zoom) para quitar el salto de −0,15 % en f 886–887.
- `estudio/src/comun/Motion.tsx`, `Captura`: origen y traslación se interpolan por separado → un solo `transform-origin` fijo en el punto de interés durante todo el zoom (la referencia: un único punto, 20,6 % / 26,4 %).
- `estudio/src/comun/Motion.tsx`, `Captura`: `aire ?? 0.82` → `1.0` para llegar a ×1,78 con esta zona (0,82 × 1,784 = ×1,462, justo lo medido).
- `estudio/src/comun/Motion.tsx`, `Captura` (tema oscuro): contorno `1px rgba(255,255,255,.16)` → sin contorno, como la referencia; sombra `0 8px 24px rgba(0,0,0,.35)` → `0 20px 60px rgba(0,0,0,.10)` (en oscuro no se ve ninguna de las dos).
- `out/motion-banco/plan.py`, bloque `tarjeta`: salida por corte → `"vuelta": "crece"` (ya existe en el código: `crece` = 10 f), que es la salida de la referencia. `"marco": "navegador"` → sin marco si se quiere tal cual la referencia.

## Sobre el bruto

- ¿Se lee? Antes del zoom el cuerpo del artículo tiene ≈ 12 px de alto de ascendente (1,1 % del alto de pantalla) y ≈ 27 px entre líneas: no se lee a tamaño de móvil. Tras el zoom: 17 px de ascendente (1,6 %), 39 px entre líneas; «La dopamina» mide 142×22 px: se lee justo. Con ×1,78 serían ≈ 21 px (1,9 %).
- ¿Tapa la cara? No: el panel empieza en x 779 y la tarjeta acaba en x 689 (90 px de hueco).
- ¿Se sale? Tras el zoom la página queda recortada por el panel a la derecha (la ficha lateral asoma cortada en x ≈ 1745–1791: se ven una caja amarilla y dos «H» a medias). En la referencia el recorte cae sobre miniaturas enteras.
- Acabado a tamaño real (barra ×2, esquinas ×5): semáforo y URL nítidos; el contorno de 1 px es continuo; la esquina superior izquierda de la página blanca toca la barra sin escalón. Sin defectos de píxel.

## No comprobado

- La sombra del panel: sobre lienzo oscuro no se distingue del degradado del fondo.
- La cantidad de zoom que daría `aire = 1.0` está calculada, no renderizada.
- El tamaño del texto antes del zoom está deducido de la escala (17 px / 1,46), no medido aparte.
