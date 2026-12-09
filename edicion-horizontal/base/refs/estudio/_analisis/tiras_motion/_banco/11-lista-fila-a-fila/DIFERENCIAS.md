# 11 · Lista fila a fila — banco frente a la referencia (2026-12-09)

**Nuestro:** `out/2026-12-09_motion-banco.mp4`, pieza `lista` dentro de un bloque a pantalla (lienzo oscuro), f 1412–1810 (`tam` 0,058; por defecto 0,07): título «FUERA» y
6 filas (Redes sociales, Comida ultraprocesada, …) con topo lima; a su derecha, 4 píldoras. Filas en f 1412, 1610, 1651, 1684, 1720 y 1741.
**Referencia:** `../../11-lista-fila-a-fila/LEEME.md` (Adrián Sáenz M25, **25 fps**; los fotogramas de la ref se dan en segundos cuando hace falta).
**Cómo se ha medido:** sobre el vídeo final (el lienzo es casi plano): resta del fondo, banda de tinta de cada fila por fotograma (posición,
opacidad por masa de tinta, σ por anchura de borde). Las curvas, sobre la fila 2 (f 1610), comprobadas iguales en las filas 3, 4 y 6.
Scripts y salidas: `refs/estudio/_analisis/tiras/banco/11-lista-fila-a-fila/` (`medida3.txt` es la buena).
**Tiras:** `entrada.jpg` f 1608–1692 (filas 2 y 3, con el recentrado) · `entrada_fila1.jpg` f 1410–1442 (fila 1, con el corte desenfocado
del bloque) · `salida.jpg` f 1802–1814 · `acabado.jpg` f 1795.

## Tabla

| Valor | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Fila nueva: subida propia (lo que le falta, px) | en total ≈100 px en pantalla (0,75 × su alto de 134 px) | respecto a su hueco: +1 f 51,2 · +3 43,3 · +5 32,1 · +7 20,9 · +10 12,0 · +14 6,0 · +20 2,0 · +24 0 (0,75 × su alto de 69 px) | la curva sí; el recorrido, ver abajo |
| Fila nueva: opacidad | 50 % a 0,20 s, 90 % a ≈0,47 s | +2 f 0,08 · +3 0,19 · +4 0,34 · +5 0,48 · +6 0,60 · +8 0,73 · +10 0,81 · +12 0,88 · +14 0,91 · +17 0,96 · +23 1,00 (50 % a 0,17 s, 90 % a 0,45 s) | sí |
| Fila nueva: desenfoque σ (px) | grande al nacer y cae con la subida (25 px a su tamaño) | ≈10 (+3/+4) · 8,75 (+5) · 7,25 · 6,25 · 5,5 · 4,75 · 4,0 (+10) · 3,0 (+12) · 2,5 (+14) · 1,5 (+18) · 1,0 (+20) · 0,25 (+24); el código lo escala por tamaño (`tam` 0,058 en el plan: 25 × 0,058/0,124 = 11,7 nominal) | sí (a escala) |
| Fotogramas hasta quedar quieta | ≈22 f a 25 fps = 0,88 s | 26 f a 30 fps = 0,87 s | sí |
| Escala | 1 | 1 (sin escala) | sí |
| Bloque al entrar una fila | sube 81 px (medio paso de 162 px) en ≈1,2 s | sube 47 px (medio paso de 93,5 px) en 37 f: +5 −5 · +7 −11 · +8 −16 · +10 −24 · +12 −30 · +14 −34 · +18 −40 · +22 −43 · +30 −45 · +37 −47 | sí (a escala) |
| **Recorrido en pantalla de cada fila** | igual en todas: ≈100 px (fila 1: 100 propios; filas 2+: 81 del bloque + ≈18 propios) | **fila 1: 51,7 px; filas 2 a 6: 51,2 propios + 47 del bloque ≈ 98 px** | **no**: la fila 1 recorre la mitad que las demás; las demás, 1,42 × su alto (ref 0,75 ×) |
| Filas anteriores se atenúan | no | no: fila 1 con luminancia 244–245 y nitidez constante de f 1620 a f 1795 | sí |
| Filas anteriores se mueven | sí, con el bloque | sí: fila 1 en y 542 → 497 → 450 → 404 → 357 → 310 | sí |
| Adelanto de la fila respecto a su palabra | 0,44–1,12 s (11–28 f a 25 fps), no fijo | filas 2–6: 27 f = 0,9 s fijos (1610/1637,4 · 1651/1678,4 · 1684/1711,0 · 1720/1746,8 · 1741/1768,4): quieta justo al sonar | sí |
| **Fila 1 respecto a su palabra** | entra antes de sonar | nace en f 1412 (corte del bloque, f 1409–1412 desenfocado), «redes» suena en f 1420,8 → solo 9 f de adelanto: nítida en f 1436–1438, **15–17 f después** de empezar la palabra | **no** |
| Separación mínima entre filas | la que marca la voz | filas 5 y 6 a 21 f: la 5 aún sube (le faltan 5 f) y el bloque aún no ha acabado (37 f) cuando nace la 6 | casi (se ve seguido, sin salto) |
| Paso entre filas | 162 px (15 % del alto) | 93,5 px (8,7 %): centros en y 341,8 · 435,2 · 528,6 · 621,7 · 710,2 · 805,7 | no (ver forma) |
| Forma de la fila | cápsula oscura 648×134 px (12,4 %) con degradado y sombra, sobre blanco; círculo con check dibujado | texto suelto con topo lima Ø14 px (x 247–261), sin cápsula ni check (`check` existe, no se usa en el banco) | **no** |
| Texto de la fila | mayúscula ≈48 px (4,4 %); se escribe letra a letra (25 car./s) | mayúscula 44–46 px (4,1–4,3 %), asta 13 px, #F1F1F3; aparece entero | tamaño sí; el tecleo no |
| Título | no tiene | «FUERA», 18 px de alto (1,7 %), lima, x 249–358, y 249–267 | añadido nuestro (pequeño) |
| Ancho y sitio del bloque | centrado en el cuadro | x 247–1058, y 249–837 (6 filas); centrado en su zona (x 115–1190, eje 652) | distinto (comparte lienzo con las píldoras) |
| Fondo | blanco | lienzo #0E0F14 (esquina) a #17191A (centro) | a propósito (tema oscuro) |
| Salida | toda la escena hace scroll hacia arriba (σ 1 → 8 px en 10 f) | con el bloque: desenfoque f 1805–1809 y corte en f 1810, sin movimiento | no comparable (la da el bloque) |
| Sonido | ninguno | ninguno en las filas (whoosh del bloque en f 1412 y golpe grave en f 1415) | sí |
| Fuente | Inter | Montserrat 800 | a propósito |

## Qué cambiar en el código (solo lo que no coincide)
1. **Recorrido desigual** — `estudio/src/comun/Motion.tsx`, `Lista`: `dy = tabla(k, FILA_SUBE) * 0.75 * alto` se suma en las filas 2+ al
   desplazamiento del bloque (`baja`, medio `paso` = 47 px), así que recorren 98 px y la fila 1 solo 51,7 px. En la referencia todas recorren
   lo mismo y de ese recorrido el bloque pone 81 %. Pedir, para `i ≥ 1`: `dy = tabla(k, FILA_SUBE) * R − (paso / 2) * (1 − tabla(k, BLOQUE_SUBE))`
   y para `i = 0`: `dy = tabla(k, FILA_SUBE) * R`, con el mismo `R` en todas. `R = 0.75 * alto` (51,7 px) si se quiere la proporción de la
   ref; `R = 0.75 * alto + paso / 2` (98 px) si se quiere su recorrido en px (ref ≈100 px = 9,3 % del alto).
2. **Fila 1 tarde** — `herramientas/montaje/motion_plan.py` (línea del `rel(x, f0, 0.9 if tipo == "lista" else 0)`): la primera fila no puede
   adelantarse 0,9 s porque el bloque empieza en su palabra. Valor actual: bloque en f 1409, fila 1 en f 1412, palabra en f 1420,8 → pedir que
   un bloque con `lista` empiece 27 f antes de la primera palabra (f 1394) o, si no se puede, que la fila 1 entre ya puesta con el corte
   (`k` de la fila 1 = 26 en el primer fotograma).
3. **Forma de la fila** — `Lista`: la referencia es cápsula con check y texto tecleado; lo nuestro, texto con topo. Si se quiere igual:
   `check: true` en el plan y cápsula por fila (alto = 0,83 × paso; hoy no hay fondo de fila). No es un fallo de animación.
4. **Título pequeño** — `Lista`: `fontSize: tam * 0.42` da 18 px de alto de letra (1,7 %) → `tam * 0.5` (≈22 px, 2 %) como mínimo.

## Sobre el bruto
- Va sobre lienzo (bloque a pantalla), no sobre el presentador: no tapa cara. La lista ocupa x 247–1058 y las píldoras x 1285–1749: 227 px
  de hueco entre las dos; márgenes de 247 px a la izquierda y 171 px a la derecha (descompensado 76 px).
- ¿Se lee? Sí: #F1F1F3 sobre #111218; el topo lima de 14 px se ve; el título de 18 px se lee justo.
- ¿Se sale? No: con 6 filas el bloque llega a y 837 (borde inferior a 243 px).
- Acabado al 100 % y ×2 (f 1795): filas alineadas a la izquierda (primera letra en x 291–293 según la letra), topos centrados en su fila (±1 px), sin sombras
  cortadas. Sin defectos de borde.

## No comprobado
- `check`, `atenuar` y `pops` de la lista (no se usan en el banco); la lista sobre el presentador (`sobre: "presentador"`, tam 0,052).
- El desenfoque de los 2 primeros fotogramas de cada fila (opacidad < 0,1: no se puede medir; el código dice 11,7 px a este tamaño).
- El instante real de cada palabra (transcripción, ±1–2 f).
