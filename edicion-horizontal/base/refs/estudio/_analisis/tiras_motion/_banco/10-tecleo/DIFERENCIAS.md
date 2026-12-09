# 10 · Texto tecleado — banco frente a la referencia (2026-12-09)

**Nuestro:** `out/2026-12-09_motion-banco.mp4`, pieza `tecleo` sobre el presentador, f 1966–2034: burbuja blanca a la izquierda de la cabeza
que escribe «¿Y qué haces en lugar de todo?» (30 caracteres). **Referencia:** `../../10-tecleo/LEEME.md` (Yeray Artajo A22, 30 fps,
«Instálame FFmpeg y HyperFrames», 30 caracteres, f 3687–3940).
**Cómo se ha medido:** capa renderizada con alfa (1080p): caja de la burbuja, alfa del relleno y de la sombra, borde difuso y cursor en cada
fotograma; el número de caracteres sale del ancho de la burbuja (crece a saltos). Sonido en `trabajo/fx.wav` y en la mezcla final.
Scripts y salidas: `refs/estudio/_analisis/tiras/banco/10-tecleo/` y `_sueltas/sonido.txt`.
**Tiras:** `entrada.jpg` f 1965–2019 · `salida.jpg` f 2025–2038 · `acabado.jpg` f 2020.

## Tabla

| Valor | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Entrada: opacidad | 0,17 · 0,54 · 0,74 · 0,86 · 0,93 · 0,97 (6 f) | 0 (f 1966) · 0,46 · 0,72 · 0,86 · 0,93 · 0,97 · 0,99 (f 1967–1972) | casi: falta el primer fotograma tenue (1 f tarde) |
| Entrada: subida | ≈14 px | +8,0 · +4,1 · +2,0 · +1,0 · +0,3 · 0 px (en lo que se ve) | **no**: 8 px visibles de 14 |
| Entrada: desenfoque σ | sí, cae en 6 f | 6,5 · 3,4 · 1,7 · 0,9 · 0,6 · 0,3 px (nominal 12) | casi (mitad visible) |
| Entrada: escala | sin escala medible | 1 | sí |
| Burbuja vacía | 57 px de ancho; primera letra 8 f después del primer rastro | 60 px; cursor desde f 1969; primera letra f 1975 = 8 f después de f 1967 | sí |
| Caracteres por fotograma (k = 0 en la 1.ª letra) | 1,1,2,3,4,4,5,6,7,7,8,9,10,10,11,12,13,13,14,15,15,16,17,18,18,19,20,21,21,22,23,24,24,25,26,27,27,28,29,30 (40 f) | 1,1,2,3,3,4,5,6,6,7,8,9,9,10,11,12,12,13,14,15,15,16,17,18,18,19,20,20,21,22,23,23,24,25,26,26,27,28,29,29,30 (41 f, f 1975–2015) | casi: mismo ritmo, 1 carácter por detrás en 9 de 40 fotogramas y acaba 1 f más tarde |
| Ritmo | fijo, 22,2 car./s (45 ms por carácter) | fijo, 22,2 car./s (`floor(k·0,74) + 1`) | sí |
| Cada letra | entera, sin fundido | entera | sí |
| Burbuja al escribir | crece a saltos, borde izquierdo fijo | crece a saltos; borde izquierdo fijo en x 134 | sí |
| Cursor | barra de 2–3 px, azul, no parpadea, a 2–3 px del texto | 2×29 px, #3F68DA, no parpadea (f 1969–2030), a 5 px de la tinta y 27 px del borde derecho | casi (+2 px de hueco) |
| Burbuja en reposo | 585×82 px (7,6 % del alto) | 580×82 px (7,59 %): x 134–714, y 302–384 | sí |
| Radio | ≈22–23 px, con la esquina inferior derecha de ≈6 px | 23 · 23 · 23 y 6 px abajo a la derecha (medido 18/18/18/4 por filas) | sí |
| Relleno / borde | blanco opaco, sin borde | #FDFDFD, alfa 1, sin borde | sí |
| Sombra | 26 % bajo el borde, se pierde a ≈55 px; 13 % a los lados; 5 % arriba | 20 % (+1 px) · 17 % (+5) · 14 % (+10) · 7 % (+20) · 3 % (+30) · 0 a ≈ +45 px; 12 % a los lados; 6 % arriba | casi (algo más corta y suave) |
| Texto | negro, mayúscula ≈23 px | Montserrat 600, mayúscula 23 px (2,1 %), altura de x 17 px, #060709; empieza a 31 px del borde izquierdo | sí |
| Salida: opacidad | 0,98 · 0,92 · 0,82 · 0,68 · 0,48 · 0,20 · 0 (7 f, acelera: ≈1 − q²) | 0,86 · 0,72 · 0,57 · 0,43 · 0,28 · 0,14 (f 2028–2033; f 2034 sin pieza): **lineal** | **no** |
| Salida: desenfoque σ | crece al final | 0,4 · 0,9 · 1,9 · 3,3 · 5,2 · 7,5 px | sí |
| Salida: movimiento | ninguno | ninguno | sí |
| Respuesta | burbuja oscura 411×82 px con check verde, 39 px debajo, 5 s después | no existe en el código | no (no se pide en el banco) |
| Posición | arriba a la derecha: x 64 %, y 300–381 | arriba a la izquierda (lado contrario de la cara): x 134 (7 %), y 302–384 | a propósito (lado), y sí |
| Distancia a la cabeza | — | 184 px a la oreja en f 2020; 178 px en f 2030 | — |
| Sonido | teclado: clics sueltos, no uno por carácter, desde 2 f antes de la 1.ª letra | teclado en fx.wav de f 1973,67 a f 2013,76 (1,3 f antes de la 1.ª letra; acaba 1,2 f antes de la última); 15 clics fuertes separados 0,75–6,25 f; pico −27,6 dBFS, RMS −53,7 dBFS (la mezcla, RMS −15,9 dBFS) | sí en el tiempo; nivel muy bajo (ver abajo) |
| Fuente | Inter | Montserrat 600 | a propósito |

## Qué cambiar en el código (solo lo que no coincide)
1. **Un carácter por detrás** — `estudio/src/comun/Motion.tsx`, `Tecleo`: `Math.floor(((f - desde) / fps) * (it.cps ?? 22.2)) + 1` →
   `Math.floor(((f - desde) / fps) * 22.22 + 1.148)` (la fórmula de la ref, `floor((f − 3693,45) / 1,35)`): mismos caracteres en los 40 f y
   termina en f 2014.
2. **Salida lineal** — `Tecleo`: `fuera(f, dur, u, it, 7)` usa `salida()` (opacidad `1 − q`). Pedir opacidad `1 − q²` en 7 f:
   0,98 · 0,92 · 0,82 · 0,67 · 0,49 · 0,27 · 0 (el desenfoque `q²·10` ya está bien).
3. **Primer fotograma invisible** — `Motion.tsx`, `entrada()`: `decae(0) = 0`, y en el primero visible (0,46) solo quedan 8 de los 14 px de
   subida y σ 6,5 de 12. Valor actual `o: p, blur: (1 − p)·b0, y: (1 − p)·dy` con `p = decae(f)` → `o = decae(f + 0.3)` da
   0,17 · 0,56 · 0,77 · 0,89 · 0,95 · 0,98 con subida 11,6 · 6,2 · 3,2 px (lo de la ref); o el arreglo general `o = decae(f + 1)` con
   `blur`, `y` desde `1 − decae(f)` (0,46 · 0,72 · 0,86 con +14 · +7,6 · +3,9 px).
4. **Hueco del cursor** — `Tecleo`: `marginLeft: 3 * u` (5 px medidos con el avance de la letra) → `1 * u`.
5. **Nivel del teclado** — `herramientas/montaje/motion_plan.py`: `["typing", 0.12, …]` deja el pico del teclado en −27,6 dBFS, 11,7 dB por
   debajo del RMS de la mezcla (−15,9 dBFS) y 4,4 dB por debajo de los pops (−23,2 dBFS): `0.12` → `0.20` (+4,4 dB) para igualarlo a los pops.

## Sobre el bruto
- ¿Tapa la cara? No: burbuja x 134–714, oreja en x 898 (f 2020) → 184 px; a la altura de la frente y los ojos (y 302–384; cara y 305–520).
- ¿Se lee? Sí: negro sobre blanco opaco, mayúscula de 23 px. Es la pieza más pequeña del banco (2,1 % del alto de letra).
- ¿Se sale? No. La burbuja crece hasta 580 px: llega a x 714 con 184 px de hueco a la cabeza.
- La pieza nace 2 f después de un corte de montaje (f 1964) y se va 10 f antes del siguiente (f 2044): no coincide con ninguno.
- Acabado al 100 % y ×2 (f 2020): esquinas limpias, texto centrado en altura a ojo (mayúsculas en y 338–361 dentro de una burbuja
  y 302–384), cursor a la altura del texto (y 330–359). Sin defectos de borde.

## No comprobado
- El teclado a oído en la mezcla final (bajo la voz no se separa; medido en fx.wav). El nivel del teclado de la referencia no está en su LEEME.
- La variante de campo de ancho fijo (`ancho`), la burbuja oscura y el lado derecho. La burbuja de respuesta no existe en el código.
- El instante real de «¿Y» en el audio (transcripción: f 1966,3).
