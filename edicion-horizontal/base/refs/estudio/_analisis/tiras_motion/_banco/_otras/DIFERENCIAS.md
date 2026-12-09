# Píldoras, sello y CTA — acabado a tamaño real y sobre el bruto (2026-12-09)

Piezas del banco **sin tira de referencia**: no hay tabla frente a un original. Se mira el acabado al 100 % y ×2 en
`out/2026-12-09_motion-banco.mp4`, lo que tapan y su tamaño frente a `estilos/motion.md` (§ 2: «píldora CTA 6,5–13 % del alto»; regla 8:
«cajas: radio 10–40 px y o sombra suave o borde de 1 px, nunca las dos cosas»). Medidas en px a 1080p; scripts y salidas en
`refs/estudio/_analisis/tiras/banco/_otras/`.
**Imágenes:** `acabado_pildoras.jpg` (f 560, sobre el presentador) · `acabado_pildoras_lista.jpg` (f 1795, en el bloque de la lista) ·
`acabado_sello.jpg` (f 1000) · `acabado_cta.jpg` (f 2330).

## Tabla

| Pieza | Valor | Lo que dice motion.md / el código | Nuestro (medido) | ¿Bien? |
|---|---|---|---|---|
| `pildoras` sobre el presentador (f 378–575) | alto | píldora 6,5–13 % | 77–78 px (7,2 %); texto de cuerpo 35 px (3,2 %), tinta de 26–28 px | sí |
| | forma | radio 10–40 px; sombra o borde, no los dos | cápsula (radio ≈ 39 px), maciza #13131A, sin borde ni sombra; texto #F0F1F3 | sí |
| | márgenes | — | 34–37 px a cada lado; 23–25 px arriba y 26–27 px abajo (el texto queda 1–2 px alto) | sí |
| | alineación | centradas en su zona | 5 filas con el mismo eje x 432 (±0,5 px); 17 px entre filas y entre las dos de la fila 4 | sí |
| | conjunto | — | x 176–688, y 247–704: 512×457 px (42 % del alto) | grande |
| | cara | al lado contrario | 186–218 px de hueco a la cara | sí |
| | qué tapa | — | nada; la última («Videojuegos», y 626–704, visible f 543–573) queda pegada a la mano que levanta: las yemas llegan al borde inferior de la píldora (0–5 px) de f 546 a f 566 | casi (la roza) |
| `pildoras` en el bloque (f 1461–1810) | alto | píldora 6,5–13 % | 78 px (7,2 %); texto 26–28 px de tinta | sí |
| | forma | sombra o borde, no los dos | vidrio #2F3132–#343634 sobre lienzo #191B1C, borde de 1 px #3D3F3F–#444643, sin sombra; texto #ECECEE | sí |
| | alineación | centradas en su zona (x 1229–1805, eje 1517) | 3 filas con eje x 1517 (±0,5 px); y 406–674, centro y 540 | sí |
| | lectura | — | texto claro sobre vidrio oscuro: se lee; la píldora se despega poco del lienzo (1,3:1), la dibuja el borde | sí |
| `sello` (f 969–1017) | tamaño | `tam` 0,08 (cuerpo 86 px) | caja girada 478×236 px (≈458×174 px sin girar, 16 % del alto), centro (1517, 324) = (0,79, 0,30) | sí |
| | giro y borde | −8°; borde 0,008 × alto = 8,6 px, radio 15 px | −8,0°; borde de 7 px; color #E4EB56 | sí |
| | entrada | cae en 3 f (escala 1,55 → 1) | entero y quieto desde f 971 (f 969–970 cayendo, casi transparente) | sí |
| | **lectura** | — | va sobre una captura de página blanca: el 92 % de su tinta cae sobre #FFFFFF → contraste **1,28:1** (sobre la barra oscura del navegador, 13,6:1) | **no** |
| | qué tapa | — | la barra del navegador y una zona en blanco con dos filetes; ningún texto de la captura | sí |
| | **salida** | el plan pide «hasta el corte de vuelta» | se funde 5 f (f 1012–1016, opacidad lineal) y en f 1015–1016 apenas se ve sobre el blanco; el corte llega en f 1017 | **no** |
| `cta` (f 2288–2352) | alto | píldora CTA 6,5–13 % | 86 px (8,0 %); texto de cuerpo 31 px (2,9 %), tinta 393×30 px | sí |
| | sitio | abajo al centro | x 689–1231 (542 px), centro x 960,0; y 918–1004; margen inferior 76 px (7,0 %) | sí |
| | forma | sombra o borde, no los dos | cápsula, relleno #0E0E12 al 88 %, borde de 1 px más claro, sin sombra | sí |
| | interior | — | punto lima 28×29 px #E6EC52 a 49 px del borde izquierdo; 23 px del punto al texto; 49 px del texto al borde derecho; centro del punto y 961,5 frente a 961,0 de la píldora | sí |
| | texto en altura | — | 30 px arriba y 26 px abajo de la tinta (4 px alto por la tilde de «Quédate») | sí |
| | qué tapa | — | las manos entrelazadas del presentador (se ven a través del 12 % de transparencia); 408 px por debajo de la barbilla | sí |
| | lectura | — | #F2F2F5 sobre #0E0E12: se lee; es el texto más pequeño junto con la burbuja (2,9 % de cuerpo) | sí |

## Qué cambiar en el código
1. **Sello ilegible sobre claro** — `herramientas/montaje/motion_plan.py` (o `plan.py` de cada vídeo): el sello sale en `ACENTO` (#E6EC52)
   aunque caiga sobre una captura blanca (1,28:1). Valor actual: `color` sin poner → pedir que, si el sello va sobre una captura o un tema
   claro, lleve `"color": "#D92B2B"` (rojo de veredicto, ≈4,8:1 sobre blanco) o tinta oscura `#0b0c10`; o, en `Sello` (`Motion.tsx`), un
   relleno oscuro al 85 % bajo el texto cuando el fondo es claro.
2. **Sello que no llega al corte** — `estudio/src/comun/Motion.tsx`, `Sello`: `opacity: Math.min(1, p * 1.5) * salida(f, dur, u).o` ignora
   `it.sin_salida` → `(it.sin_salida ? 1 : salida(f, dur, u).o)`; y en `motion_plan.py`, `sin_salida: True` cuando su final coincide con el
   corte de vuelta (aquí f 1017).
3. **Píldoras pegadas a la mano** — `out/motion-banco/plan.py` ya sube la zona a mano (`"zona": [0.05, 0.08, 0.40, 0.80]`) y aun así el
   conjunto de 6 llega a y 704 y las yemas lo tocan. De serie (`motion_plan.py`, zona sobre el presentador `[0.05, 0.1, cara − 0.14, 0.9]`)
   bajaría más. Pedir que la zona de `pildoras` sobre el presentador acabe en `y1 = 0.72` (el conjunto quedaría en y 204–661, a ≈40 px de
   las manos) o, con más de 4 píldoras, repartir en filas de dos.
4. **Entrada de píldoras y CTA** — usan `vida(…)` → `entrada()`: mismo primer fotograma invisible que el resto (ver
   `../08-rotulo-palabra-clave/DIFERENCIAS.md`, punto 2). No se ha medido aquí fotograma a fotograma.

## Sobre el bruto
- `pildoras` (presentador): no tapan la cara (186–218 px); la última roza la mano levantada (f 546–566); se leen bien sobre la madera. Se
  funden en f 569–573, antes del corte de f 576.
- `pildoras` (bloque): sobre lienzo; 227 px de hueco con la lista (lista hasta x 1058, píldoras desde x 1285).
- `sello`: sobre la captura, no sobre el presentador; no tapa texto, pero no contrasta.
- `cta`: sobre el pecho y las manos, lejos de la cara; no se sale (76 px al borde inferior, 689 px a cada lado).

## No comprobado
- La entrada y la salida fotograma a fotograma de las tres piezas (solo los fotogramas del sello: f 966–975 y f 1008–1017).
- El sonido del sello (whoosh + golpe, `motion_plan.py`) y que píldoras y CTA no llevan sonido.
- La píldora `activa` (en acento) y el CTA con otro texto; el sello con otro `color`.
