# 04 · Palabra a palabra — banco frente a la referencia (2026-12-09)

**Nuestro:** `out/2026-12-09_motion-banco.mp4`, tres piezas `palabras`: lateral «sin hacks y sin hacer / NADA / EXTREMO.» f 121–198; lateral
«entrenando a tu cerebro para buscar PLACER INMEDIATO» f 673–793; centrada con marcador «Tu objetivo es volver a pensar con
claridad.» f 1884–1975. **Referencia:** `../../04-palabra-a-palabra/LEEME.md` (Aleix Treso, f 282–349).
**Cómo se ha medido:** sobre la capa renderizada (ProRes 4444 con alfa, 1080p), palabra a palabra, ajustando cada fotograma a la palabra en
reposo (opacidad, σ del desenfoque, escala y desplazamiento; error del ajuste ≤ 4 %). Comprobado en el vídeo final que cada palabra cambia en
los mismos fotogramas (125–128, 139–142, 142–145, 148–151, 162–165, 168–171; 685–688 … 758–761). Palabra hablada = transcripción
(`trabajo/linea.json`), como en la referencia. Scripts y salidas: `refs/estudio/_analisis/tiras/banco/04-palabra-a-palabra/`.
**Tiras:** `entrada.jpg` f 119–175 · `salida.jpg` f 191–202 · `acabado.jpg` f 180 · además `entrada_2.jpg` (f 671–765) y
`entrada_centrada.jpg` (f 1882–1955, con el marcador).

## Tabla

| Valor | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Opacidad de cada palabra al aparecer | ≈1 desde el fotograma 0 (0,95–1,04), sin fundido | 1,00–1,01 desde el fotograma 0 | sí |
| Desenfoque σ (px), fotogramas 0 · 1 · 2 · 3 | 6 · 2,5 · 1–1,5 · ≤ 0,5 | 6,3 · 2,5 · 1,1 · 0 (iguales en las 13 palabras medidas) | sí |
| Escala, fotogramas 0 · 1 · 2 · 3 | 1,04–1,06 · 1,02–1,04 · 1,00–1,02 · 1 | 1,050 · 1,031 · 1,011 · 1,000 | sí |
| Desplazamiento lateral (px, hacia el margen) | 13–19 · 6–9 · 2–4 · 1 · 0 (exacta en +4 f) | 14,5–15,2 · 6,5–7,4 · 2,5–3,4 · 0 (exacta en +3 f) | sí (1 px de cola menos) |
| Desplazamiento vertical | 3 px abajo en el fotograma 0 | +3,0…+3,5 · +1,4…+1,8 · 0 | sí |
| Duración / curva | 3 f, ease-out sin rebote (×≈0,4 por f) | 3 f, sin rebote (×0,45–0,47 por f) | sí |
| Las anteriores se mueven | no | no (diferencia con el reposo 0,000) | sí |
| Adelanto respecto a la palabra hablada | 2–6 f (5,6 · 4,2 · 2,4 · 3,0 · 2,8 · 2,2 · 3,0), mediana 3 f | 3 f fijos: hacks 125 (suena 127,9), y 139 (142,3), sin 142 (145,3), hacer 148 (151,3), NADA 162 (164,6), EXTREMO. 168 (171,2) → 2,6–3,3 f | sí |
| Stagger | lo marca la voz (5 · 15 · 6 · 8 · 6 · 7 f) | lo marca la voz (4 · 14 · 3 · 6 · 14 · 6 f) | sí |
| **Primera palabra de la pieza** | entra con su blur-in, 5,6 f antes de sonar (f 283, voz f 288,6) | **aparece ya puesta, a corte, sin blur-in**: «sin» f 121 (suena 120,7), «entrenando» f 673, «Tu» f 1884 | **no** |
| Línea pequeña: altura de x / ascendente / cuerpo | 30 px (2,8 %) / 42–44 px / ≈57 px (5,3 %) | 33 px (3,1 %) / 43 px / 57,2 px (5,3 %) | sí |
| Línea pequeña: asta (peso) | 8 px (≈600) | 12 px (Montserrat 800) | letra a propósito; peso +50 % |
| Interlínea de la línea pequeña | 58 px | 63 px (y 182 → 245 → 308) | casi (+5 px) |
| Palabra clave: cuerpo | ≈128 px (11,9 %), ×2,2 | 126 px (11,7 %), ×2,2 | sí |
| **Palabra clave: tinta** | minúsculas: ascendente 96 px (8,9 %), altura de x 67 px (6,2 %), asta 22 px | MAYÚSCULAS (Anton): alto de letra 112–115 px (10,4–10,6 %), asta 25–26 px | **no**: +18 % sobre el ascendente y +70 % sobre la altura de x |
| Palabra clave: líneas | una («casi todas», 570 px de ancho) | dos: «NADA / EXTREMO.» (722 px en una línea > 691 px de ancho útil), «PLACER / INMEDIATO» (851 px) | no |
| Base de la clave bajo la base pequeña | 122 px | 134–135 px (289 → 423; 352 → 487) | casi (+12 px) |
| Alto del bloque | 210 px (y 298–508) | 306 px (y 242–548) y 428 px (y 183–611) | no (más alto: 2 líneas de clave) |
| Posición | x 113 (5,9 %), alineado a la izquierda; centro y ≈ 403 (37 %) | x 114–115 (5,9 %); centro y 395–397 (37 %) | sí |
| Distancia a la cabeza | ≈125 px del pelo | 144 px a la oreja (f 175, ×1,0), 133 px (f 192, tras el corte a ×1,2); pieza 2: 269 px (f 765) y 265 px (f 786, ×1,25) | sí (pieza 2 queda más lejos) |
| Color | #040000 y clave #FF3C1C | #FFFFFF y clave #E6EC52 | a propósito |
| Caja / sombra / contorno | ninguno | sin caja; **sombra de texto** `0 2px 14px rgba(0,0,0,.55)` (llega a 10–12 px de la tinta, alfa máx. ≈ 0,37) | no (aquí hace falta: blanco sobre madera) |
| Tracking de la clave | −1 a −2 % (Inter Tight) | −1 % con Anton: huecos de 1–2 px y letras fundidas («NADA» es un solo tramo de tinta; «EXTREMO.»: 1 · 1 · 3 · 1 px) | no (ver acabado) |
| Salida | **con el corte** (f 348 → 349), sin animación | no hay corte al final: el corte de escala cae en f 188 (y f 784) y la pieza sigue 10 f (9 f) y se funde | **no** |
| Salida animada (cuando no hay corte): opacidad | 0,55 · 0,27 · 0,14 · 0,05 · 0,02 (5 f) | 0,55 · 0,27 · 0,14 · 0,05 (f 194–197; f 198 ya sin pieza) | sí |
| Salida animada: desenfoque σ | 5 → 8–12 px | 6 · 7 · 7,75 · ≈7 px | sí |
| Salida animada: subida | ≈10 · 17 · 19 px (frena) | 3,9 · 7,2 · 10,8 · 14,9 px (lineal, 3,8 px/f) | **no** |
| Sonido | ninguno | ninguno (fx.wav sin señal en f 121–198, 673–793 y 1884–1966) | sí |
| Fuente | Inter Tight 600 / 800 | Montserrat 800 + Anton | a propósito |

**Variante centrada con marcador** (f 1884–1975; no está en la tira 04, se anota lo medido): una línea de 1158×53 px en x 383–1541,
y 840–893 (centro y 80 %); cuerpo 51,8 px (4,8 %), altura de x 30 px (2,8 %). Cada palabra entra igual (σ 6,2 · 2,5 · 1,1 · 0; escala
1,05 · 1,03 · 1,01; sin desplazamiento lateral; +3,7 · +1,8 · +1,0 px abajo), 3 f antes de sonar: objetivo 1885, es 1907, volver 1913, a 1923,
pensar 1925, con 1936, claridad. 1941. El marcador barre de f 1942 a f 1954: 20 · 40 · 55 · 68 · 78 · 85 · 91 · 95 · 97 · 99 · 99 · 100 % del
ancho (241 px, x 1300–1541, y 841–891). Salida 0,55 · 0,27 · 0,14 · 0,05 (f 1971–1974).

## Qué cambiar en el código (solo lo que no coincide)
1. **Primera palabra a corte** — `herramientas/montaje/motion_plan.py`, pieza `palabras`: hoy `f0` = fotograma en que suena la 1.ª palabra, así
   que en `Palabras` (`Motion.tsx`) `k = f − (fr − ad)` ya vale 3 en el primer fotograma. Valor actual: `f0 = ancla` → pedir
   `f0 = ancla − adelanto` (3 f) y sumar 3 a cada fotograma de `ws`. Así «sin» se vería desde f 118 con su blur-in (la ref, 5,6 f antes).
2. **Salida con el corte** — `motion_plan.py`: fuera de bloque nunca se pone `sin_salida`. Si hay un corte del montaje a ≤ 12 f del final de la
   pieza (aquí f 188 con fin en 198; f 784 con fin en 793), llevar `f1` a ese corte y `sin_salida: True`. Valor actual: fundido 194–197 → corte seco en 188.
3. **Subida de la salida** — `Motion.tsx`, `Palabras`: `q * 19 * u` (lineal en 5 f) → tabla `[[0,0],[1,10],[2,17],[3,19],[5,19]]`.
4. **Tamaño de la palabra clave** — `Palabras`: `grande = tam * (it.grande ?? 2.2)` con `F_ANCHA` en mayúsculas da 113 px de tinta (10,5 %);
   la ref, 96 px (8,9 %). `2.2` → `1.87` cuando va en mayúsculas («NADA EXTREMO.» pasaría de 722 a 614 px y cabría en una línea de 691 px).
5. **Letras que se tocan** — `Palabras`, línea grande: `letterSpacing: "-0.01em"` → `"0.01em"` (con Anton, 1–2 px de hueco a 1080p).
6. **Interlínea pequeña** — `Palabras`: `lineHeight: 1.1` (63 px) → `1.02` (58 px).
7. **Marcador** (variante centrada) — `Palabras`: `...(marca ? { color: "#0b0c10" } : …)` pone TODA la palabra en oscuro desde el 2.º
   fotograma, cuando la franja cubre el 20 %: en f 1942–1948 las letras que aún no tienen franja quedan oscuras sobre el plano (y en f 1941,
   en lima). Pedir: texto oscuro solo donde hay franja (segunda copia del texto recortada con `clip-path: inset(0 ${100 − 100·marca}% 0 0)`).
8. **Puntuación** — `Palabras` pinta «EXTREMO.» y «claridad.» con el punto (a ×2,2 y dentro del marcador): quitar `.,;:` finales de las claves.

## Sobre el bruto
- ¿Tapa la cara? No. Lateral 1: bloque x 114–724, oreja en x 868 → 144 px (133 px tras el corte de f 188). Lateral 2: x 114–600 → 269 px.
  Centrada: y 840–893, 287 px por debajo de la barbilla (y 553); cruza el pecho y las manos.
- ¿Se lee? Sí: blanco y lima sobre la madera del armario, con sombra. La centrada, blanco sobre sudadera marrón y manos: se lee.
- ¿Se sale? No: 114 px al borde izquierdo; el bloque más alto ocupa y 183–611 (39,6 % del alto), a la altura de la cara (y 293–512).
- Acabado al 100 % y ×2 (f 180, f 775, f 1950): bordes izquierdos alineados a 1 px (línea pequeña x 114, clave x 115); sombra limpia;
  defectos: letras de la clave pegadas (punto 5) y marcador (punto 7).

## No comprobado
- El instante real de cada palabra en el audio (se usa la transcripción, ±1–2 f); el lado derecho (`lado: "der"`); el sonido en la mezcla final
  (solo fx.wav); cómo queda la pieza con un fondo claro (aquí siempre madera o sudadera).
