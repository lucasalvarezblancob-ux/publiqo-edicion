# 09 · Iconos que nacen — banco frente a la referencia (2026-12-09)

**Nuestro:** `out/2026-12-09_motion-banco.mp4`, pieza `iconos` en bloque de pantalla partida (presentador en tarjeta a la derecha, lienzo
oscuro a la izquierda), f 2047–2255, `tam` 0,15: 5 discos con emoji y rótulo (Lee · Escribe a mano · Haz una lista · Caminar sin móvil ·
Entrena sin música) que nacen en f 2047, 2064, 2093, 2179 y 2221. **Referencia:** `../../09-iconos-que-nacen/LEEME.md` (f 11788 en adelante;
animada a 24 fps dentro de un vídeo a 30).
**Cómo se ha medido:** sobre el vídeo final, resta del lienzo: diámetro del disco al 50 % del borde (horizontal y vertical) fotograma a
fotograma en los iconos 2, 3 y 4 (el 1 nace tapado y el 5 toca el borde del recorte); centro de la fila para el recentrado; sonido en
`trabajo/fx.wav` y en la mezcla final. Scripts y salidas: `refs/estudio/_analisis/tiras/banco/09-iconos-que-nacen/` y `_sueltas/sonido.txt`.
**Tiras:** `entrada.jpg` f 2045–2125 (iconos 1 a 3) · `salida.jpg` f 2247–2259 · `acabado.jpg` f 2249.

## Tabla

| Valor | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Escala +0 … +8 f (% del reposo) | 12 · 25 · 38 · 50 · (+5) 62 · 75 · 87 · (+8) 100: lineal en 8 f | 11,5 · 22,8 · 33,8 · 44,9 · 56,0 · 66,7 · 78,0 · 89,0 · 100,1 | sí (±5 puntos: la ref repite fotogramas por ir a 24 fps) |
| Pico (sobrepaso) | +4,5 % en +11 f | **104,6 % en +11 f** (+9 101,6 · +10 103,1 · +12 103,8 · +13 102,9 · +14 102,1 · +15 101,2 · +16 100,4) | sí |
| Rebote (mínimo) | −1,4 % en +17/+18 f | **98,7 % en +18 f** (+17 99,6 · +19 99,0 · +20 99,2 · +22 99,7) | sí |
| Segundo sobrepaso y reposo | 100,5 % en +25 f; quieto en ≈ +27 f | 100,5 % en +25 f; 100,0 % en +28 f | sí (1 f) |
| Opacidad al nacer | 1 desde el primer fotograma (sin fundido) | 1 desde g 0 | sí |
| Desenfoque / desplazamiento del disco | ninguno | ninguno | sí |
| Stagger | lo marca la voz | cada icono en su palabra: 2047 (suena 2046,8) · 2064 (2063,7) · 2093 (2093,4) · 2179 (2179,2) · 2221 (2221,3); huecos de 17 · 29 · 86 · 42 f | sí |
| **Primer icono** | se ve nacer desde el primer fotograma | **nace tapado**: de f 2047 a f 2050 queda debajo de la tarjeta del presentador, que aún se desliza a su sitio; se ve por primera vez en f 2051 ya al 56 % y limpio en f 2052 (67 %) | **no** |
| Recentrado de la fila al nacer otro | ≈146 px en ≈30 f, pico 12 px/f en +11 f | 106 px por icono en 30 f, empieza 3 f antes del nacimiento, pico ≈9,9 px/f en +12 f (centro del icono 1: x 653 → 547 → 441 → 335 → 229) | sí (a escala: medio paso) |
| Diámetro del disco | 20,5–21,2 % del alto | 165,3 px = **15,3 %** (`tam` 0,15 en el plan; el valor por defecto 0,205 da lo de la ref) | no por el plan (5 iconos en media pantalla) |
| Paso entre discos | constante | 217 · 218 · 217 · 223 px (nominal 1,31 × 165 = 217): el 5.º se va 6 px por el ancho de su rótulo | casi |
| Fila en reposo | centrada en el cuadro | x 147–1185 (zona x 148–1190), centros en x 229, 446, 664, 881, 1104; y 498 | sí (en su zona) |
| Rótulo bajo el disco | — | 2 líneas de 22–23 px de alto de letra (cuerpo 27,5 px = 2,5 %), y 600–656, #EEEFF0; aparece ≈7 f después de nacer el disco | añadido nuestro |
| Dibujo | iconos planos propios | emoji del sistema (Windows), 80×65 px = 48 % del disco | a propósito / ver no comprobado |
| Disco | lleno, con sombra, sobre fondo azul | #25262A sobre lienzo #17191A (contraste 1,2:1: el disco casi no se ve), **sombra y borde de 1 px a la vez** | no (motion.md § 2 regla 8: o sombra o borde) |
| Salida | toda la escena se desenfoca 4 f y corta | la fila se funde f 2250–2254 (0,84 · 0,66 · 0,49 · 0,28 · 0,12), f 2255 vacía; después la tarjeta del presentador vuelve f 2256–2286 sobre el lienzo vacío | no (31 f de lienzo vacío) |
| Sonido | un pop confirmado, −4,1 dB respecto a la voz | un pop por icono en fx.wav, en f +0,15 de cada nacimiento (2047,15 · 2064,15 · 2093,15 · 2179,15 · 2221,15), 1,2 f de largo, pico −23,2 dBFS = entre −1,5 y −7,5 dB respecto al RMS de la mezcla de alrededor (mediana −4,6) | sí |
| Color / fuente | — | sin acento (emoji a color, rótulos #EEEFF0); Montserrat 700 | a propósito |

## Qué cambiar en el código (solo lo que no coincide)
1. **El primer icono nace tapado** — `herramientas/montaje/motion_plan.py`: en un bloque `partida`/`tarjeta` la primera pieza puede empezar
   mientras el presentador aún se desliza. Valor actual: `en[0]` = f 2047 (su palabra) con la tarjeta llegando en f 2051–2052 → pedir
   `en[0] = max(en[0], f0 del bloque + fotogramas del deslizamiento)` (aquí f 2052), y su pop con él; o adelantar 5 f el deslizamiento.
2. **Sombra y borde a la vez** — `estudio/src/comun/Motion.tsx`, `Iconos`: `boxShadow: T.sombra` y `outline: 1px solid T.borde` juntos en el
   tema oscuro (`sombra: "0 8px 24px rgba(0,0,0,.35)"`, `borde: "rgba(255,255,255,.16)"`) → dejar solo el borde en tema oscuro (la sombra
   negra no se ve sobre #17191A) o solo la sombra en claro.
3. **Disco que no se despega del lienzo** — tema `oscuro`: `panel: "rgba(255,255,255,.07)"` da #25262A sobre #17191A → `rgba(255,255,255,.12)`
   (≈#313236) para que el disco se lea como forma.
4. **Lienzo vacío a la salida** — `Iconos` / `motion_plan.py`: la fila se funde en f 2250–2254 y la tarjeta tarda hasta f 2286 en volver.
   Pedir que la pieza dure hasta que la tarjeta empiece a crecer y se vaya con ella (`f1` = f 2256 + 6) o que la vuelta empiece en f 2250.
5. **Paso desigual** — `Iconos`: cada columna mide lo que su rótulo (`maxWidth: tam * 1.3`) → `width: tam * 1.3` fijo en la columna para que
   los pasos sean iguales (217 px).

## Sobre el bruto
- Va sobre lienzo, al lado de la tarjeta del presentador (borde izquierdo de la tarjeta en x 1267; cara en x 1442–1588): no tapa cara.
- El 5.º icono, recién nacido y antes de recentrarse (f 2229), llega a x ≈ 1261: a 6 px de la tarjeta. No la pisa, pero casi.
- ¿Se lee? Los emoji sí (80×65 px); los rótulos de 22–23 px (2,1 % del alto) se leen justo; los discos apenas se distinguen del lienzo.
- ¿Se sale? No: fila x 147–1185, y 415–656.
- Acabado al 100 % y ×2 (f 2249): discos redondos (diámetro horizontal = vertical ±1 px), rótulos centrados bajo su disco (±1 px), sin
  bordes dentados.

## No comprobado
- Cómo se ve el emoji en otro sistema (el render usa la fuente de emoji de Windows; en un Mac saldría el de Apple).
- El pop a oído en la mezcla final (medido en fx.wav y contra el RMS de la mezcla; bajo la voz no se separa). El pop de los demás iconos de la
  referencia está sin confirmar en su LEEME.
- La entrada de los rótulos (opacidad/desenfoque por fotograma): tapada por el disco que rebota; se da lo del código (`entrada(g − 6, u, 6, 6, 1, 6)`).
- La deriva de cámara de la referencia; la forma `baldosa`; iconos con imagen (`img`).
