# NOTAS — estilo motion (estudio): lo que se repite entre las 16 fichas

Borrador para quien escriba `estilos/motion.md` y `motion.py` (en el Mac). Todo sale de las 16 fichas JSON con
`video.estilo == "motion"`, del resumen `refs/estudio/_analisis/notas/resumen.md` y de los tres informes de `_herramientas/`.
Cada cifra lleva la ficha de la que sale. «≈» quiere decir estimado a ojo en la ficha. «pm» es apariciones por minuto. «f» son
fotogramas: a 25 fps salvo MP, CG-rajado y CG-carbos, que van a 30. **Nada de esto toca la base ni la skill global: es solo para el estilo motion.**

**Fichas y nombres cortos** (16):

| Tag | Creador | Vídeo | Duración |
|---|---|---|---|
| AS-canal | Adrián Sáenz | «He creado un canal de YouTube solo con Claude» | 31:47 |
| AS-drop | Adrián Sáenz | «Trata el dropshipping como un videojuego» | 22:10 |
| AS-claude4 | Adrián Sáenz | «Qué es Claude (explicado en 4 minutos)» | 4:33 |
| AS-youtube | Adrián Sáenz | «Claude acaba de cambiar YouTube para siempre» | 25:00 |
| AS-gta | Adrián Sáenz | «La gente se está haciendo millonaria con GTA 6» | 27:24 |
| AT-nichos | Aleix Treso | «10 nuevos nichos faceless que ya desmonetizan» | 13:09 |
| AT-10cosas | Aleix Treso | «Las 10 cosas que nunca debes hacer después de subir» | 15:47 |
| ARN-15nichos | Arnas St | «YouTube Is Demonetizing These 15 Faceless Niches» | 16:04 |
| CB-stickman | Caffeinated Blogger | «Make Viral Stickman Shorts…» | 11:33 |
| CG-4anos | camposgym | «4 años entrenando en 10 minutos» | 14:16 |
| CG-sano | camposgym | «Comer sano puede estar tapando tus abdominales» | 8:28 |
| CG-rajado | camposgym | «Cómo llegar rajado a Navidad (12 semanas)» | 11:11 |
| CG-carbos | camposgym | «Si no entiendes los carbohidratos…» | 13:54 |
| MP-threejs | Matt Penny | «Claude + Three.js = Premium 3D Motion Graphics» | 12:19 |
| VQ-niches | vidIQ | «The Faceless Niches I'd Start Today» | 9:52 |
| YA-gta | Yeray Artajo | «Así hago Shorts de GTA 6 con IA» | 7:07 |

---

## 1. Qué es el estilo, medido

Una persona que explica a cámara, y unos gráficos hechos a medida (tarjetas, capturas en panel, textos cinéticos, cifras,
listas) que la tapan, la encogen o se le ponen al lado. Todo entra con desenfoque y sin rebote, y una cámara virtual mantiene
en movimiento lo que no lo está. La proporción de presentador frente a gráfico varía mucho entre creadores.

### Presentador y ritmo por ficha

**Presencia del presentador**, en % del tiempo del vídeo:

| Ficha | Pantalla completa | Junto a gráfico (partida / tarjeta / PiP) | Recortado delante | Tapado por gráfico |
|---|---|---|---|---|
| AS-canal | ≈20 | 62 (pantalla partida + webcam) | ≈1 | ≈13 + páginas |
| AS-drop | 26,3 (solo) + 8,4 con gráfico | — | — | 65,3 |
| AS-claude4 | 37 (14,8 solo + 22,2 con gráfico encima) | — | M04, puntual | 63 |
| AS-youtube | ≈10,7 | ≈82 (tarjeta webcam) | — | ≈7,3 |
| AS-gta | 35,4 | 50,7 | solo intro y 25:47 | 13,9 |
| AT-nichos | 39 (el 62 % de ese tiempo, limpio) | 52 (tarjeta 420×600 delante de un panel) | 3,5 (desenfocado detrás) | 5,5 |
| AT-10cosas | 17,1 (el 82 % de ese tiempo, con texto) | 18,8 (tarjeta 620×1000) | — | 64,1 |
| ARN-15nichos | ≈26 solo + ≈17 con PiP arriba a la derecha | (incluido el PiP) | nunca | 57 (tablero gris 51) |
| CB-stickman | 6,4 (44,5 s, 10 planos) | — | — | ≈93 |
| CG-4anos | 67,3 | 7,2 (desenfocado detrás de una tarjeta) | — | 25,3 |
| CG-sano | 53,5 | 11,3 (calculadora) | — | 34,2 |
| CG-rajado | 60,2 limpio + 9,3 con algo encima | — | — | 30,4 |
| CG-carbos | 74,7 | 0 | — | 25,1 |
| MP-threejs | 27,0 | 59,1 (1290×727 + 474×727) | — | 13,8 |
| VQ-niches | 23,2 | — | 10,8 | 66 |
| YA-gta | ≈33 solo + 10 con texto pequeño | 19,5 junto al gráfico | 13,3 (PiP) | ≈24 |

Resumen de la presencia:
- **Presentador a pantalla completa:** del 6,4 % al 74,7 %, mediana ≈30 %.
- **Tapado por gráfico:** del 5,5 % al 93 %, mediana ≈28 %.
- **Junto a gráfico:** pasa en 11 de 16 fichas.
- **Recortado delante del gráfico:** solo en 6, y casi siempre de forma puntual. VQ es la excepción (10,8 %).

**Ritmo**, por ficha:

| Ficha | Cortes/min | Elemento nuevo cada (mediana / p90, s) | Máx. presentador solo (s) |
|---|---|---|---|
| AS-canal | 2,4 | 5,8 / 35,3 | 26,8 |
| AS-drop | 7,9 | 3,6 / 8,6 (gancho 1,08) | 24,4 |
| AS-claude4 | 1,32 (6,8 cambios de escena/min) | 2,24 / 5,6 | 17,5 (7,3 sin corte) |
| AS-youtube | 1,9 (4,5 con saltos de webcam) | ≈3,0 / 15 (gancho ≈1,5) | 31,5 |
| AS-gta | 2,2 | 5 / 14 | 72 (cierre; ≈29 antes) |
| AT-nichos | 4,4 (7,15 con saltos) | ≈2,5 / ≈6 | 11,0 |
| AT-10cosas | 5,0 | 1,0 / 1,5 | 4,5 |
| ARN-15nichos | ≈10,5 cambios de plano (1,12 jump cuts) | ≈2,5 / ≈6 | 28,5 |
| CB-stickman | 12,4 (+9,8 movimientos de cámara) | 1,0 / 2,7 | 3,5 |
| CG-4anos | 16,3 | 2,08 / 7,58 | 71,6 |
| CG-sano | 8,0 | 3,03 / 7,4 | 28,2 (14,9 sin nada) |
| CG-rajado | 6,3 (10,7 con cortes internos) | 2,4 / 8,94 | 39,5 |
| CG-carbos | 5,8 | 2,04 / 9,3 | 81,3 |
| MP-threejs | 2,9 | 1,2 / 6,2 (intro 0,7, cuerpo 3–15) | 50,4 |
| VQ-niches | 16,4 | 1,8 / 3,8 | 10,8 |
| YA-gta | 4,9 | 0,87 / 2,54 | 11,6 |

Resumen del ritmo:
- **Cortes:** de 1,3 a 16,4 por minuto, mediana ≈5,4.
- **Elemento nuevo:** cada 0,87 a 5,8 s de mediana; la mediana de las 16 fichas es ≈2,3 s.
- **Máximo de presentador solo:** de 3,5 a 81 s, mediana ≈27,5 s.

### Origen de lo que se ve

Qué parte del tiempo es gráfico hecho desde cero, captura real, o stock e IA:
- **AS-canal:** desde cero ≈8 %, pantalla ≈62 %, stock 2,7 %, vídeo IA ≈4 %.
- **AS-drop:** pixel art desde cero 25,5 %, grabaciones 38 %, IA o 3D 2,9 %, stock 1,1 %.
- **AS-claude4:** todo lo que no es presentador es gráfico propio (3D 70 s, interfaz recreada 57 s); 0 stock.
- **AS-youtube:** desde cero ≈20 %, pantalla ≈64 %, 0 stock.
- **AS-gta:** desde cero ≈14 % a pantalla completa, más capas encima del 35 %; grabación 50,7 %; stock ≈3 %; IA 1,7 %.
- **AT-nichos y AT-10cosas:** todo hecho desde cero, 0 stock. AT-nichos mete capturas reales (≈40 % del tiempo); AT-10cosas ninguna (≈83 % gráfico, ≈4 % miniaturas IA).
- **ARN-15nichos:** gráfico hecho ≈53 % sobre el tablero, con capturas reales de YouTube, X y webs dentro de las tarjetas; IA, 3D y b-roll ≈3,6 %; 0 stock.
- **CB-stickman:** ≈93 % collage de papel con capturas; los shorts de demo hechos con IA, ≈25–30 %; 0 stock.
- **camposgym:**
  - CG-4anos: desde cero 6,7 %, ilustración IA 5,8 %, fotos y clips propios o de clientes 19,5 %.
  - CG-sano: desde cero 18,3 %, IA 12,2 %, clips propios 14,3 %.
  - CG-rajado: desde cero 55 % de lo que no es presentador, clips 26 %, IA 15 %, b-roll 5 %.
  - CG-carbos: motion o 3D 83 s, IA 47 s, fotos 56 s, b-roll 16 s.
- **MP-threejs:** todo gráfico hecho por código; 0 stock y 0 IA.
- **VQ-niches:** del 77 % sin presentador: capturas ≈40 %, clips de canales ≈25 %, stock ≈10 %, memes ≈2 %, desde cero ≈23 %.
- **YA-gta:** desde cero ≈70 % de lo que no es presentador, capturas 13,3 %, demo 12 %, 0 stock.

**Conclusión:** el stock es casi cero (como mucho un 10 %, en VQ). El material es gráfico propio más capturas reales metidas en panel. La IA va
solo para ilustraciones (CG) o demos.

### Tres familias dentro del mismo estilo

Sirven para elegir parámetros por vídeo:
1. **Pantalla y maqueta** (AS-canal, AS-youtube, AS-gta, MP, en parte AT-nichos). El presentador va en una tarjeta o en pantalla partida el 50–82 % del tiempo, junto a capturas o
   paneles. Cortes 1,9–2,9/min, un elemento cada 3–6 s, música continua baja.
2. **Explicador gráfico denso** (AT-10cosas, CB, VQ, YA, AS-drop, ARN). El presentador está tapado el 57–93 % del tiempo y entra algo nuevo cada 0,9–2,5 s.
   El presentador no pasa más de 3,5–28 s solo.
3. **Cámara con bloques gráficos** (CG ×4). El presentador está a pantalla completa el 53–75 % del tiempo, con cortes de escala (×1,2–1,3) y blur cuts.
   Los gráficos van en bloques, con música solo debajo, y hay tramos de 40–80 s de presentador solo.

---

## 2. Lo que se repite entre fichas (reglas con números)

1. **La entrada por defecto es un blur-in sin rebote.**
   - **Receta:** opacidad 0 (o 0,2–0,4) → 1, desenfoque 6–20 px → 0, escala 0,92–0,95 → 1 (o 1,02–1,05 → 1 si cae desde arriba), con ease-out (expo o cúbica).
   - **Duración medida en las fichas:** mediana **6 f** (P25–P75: 4–9 f, n = 161 entradas). La salida, también 6 f de mediana (5–10 f, n = 80).
   - **Es la entrada por defecto en 12 de 16 fichas:** AS ×5, AT ×2, ARN, CG-4anos, CG-sano, CG-rajado y YA.
   - **Excepciones:**
     - CB deja caer papel (3–7 f con giro).
     - MP pasa de vidrio esmerilado a sólido en 6 f.
     - VQ va casi todo por corte.
     - CG-carbos solo desenfoca en el corte.
2. **El rebote es la excepción.** Hay spring con sobrepaso en 30 de 387 entradas (≈8 %, sin contar ARN).
   - **Dónde aparece:** sobre todo en CB (11 de 35: sellos +8 %, botones +10–12 %), AT-10cosas (5 de 34) y AS-youtube (4 de 29, check +10 %).
   - **Dónde no aparece nunca:** AS-canal, AS-drop, AS-claude4, AS-gta, MP y ARN (`spring({damping:200})`).
   - **Dónde se admite:** solo en iconos e insignias (+4–35 %, CG) y en sellos.
3. **La salida es un blur-fade sin moverse**, de 4–8 f ease-in con desenfoque 10–20, o la pieza se va con el corte. Ejemplos: AT-nichos A30 (1,75/min), MP A05 (1,3/min),
   AS-claude4 (salidas de 12–16 f con desenfoque 16).
4. **Cada pieza entra en su palabra.**
   - **Mediana de todas las entradas:** 0 ms (P25 −150 ms, n = 281).
   - **Palabra a palabra:** 0 ±1 f (ARN A17 −80 ms, AT-10cosas M04 −100 ms, YA A08 2 f).
   - **Rótulos:** −60 a −480 ms (AT-nichos, AS-gta).
   - **Listas:** −0,8 a −1,1 s, para que la fila esté puesta al decirla (AS-claude4).
   - **Contadores:** arrancan entre −100 y −1000 ms y llegan a la cifra cuando se dice (AS-canal, AT-nichos).
   - **CB:** −130 ms de mediana (de −640 a +180).
5. **La transición entre presentador y gráfico siempre pasa por el desenfoque o por un color, casi nunca es un corte seco.** Tres variantes:
   - **Blur cut (CG):** sale en 3–6 f ease-in (desenfoque 0 → 10–30) y entra en 4–10 f ease-out expo (24–56 → 0); 4,3–6,5/min.
   - **Disolución con desenfoque (AS):** 10–23 f, desenfoque 25–40.
   - **Lavado a gris (ARN):** subtítulo fuera en 3 f, gris en 7 f `inOut(quad)` y 2 f vacías; vuelta en 3 + 2–4 + 9 f; 5,3/min sumando ida, vuelta y cambio de escena.

   VQ y MP son los únicos que van sobre todo por corte seco.
6. **La cámara virtual no para.** Ningún gráfico ni captura se queda quieto:
   - **Deriva:** 1–3 %/s (AT-10cosas, CB 2,5 %/s), ARN 1,00 → 1,06 en 5,4 s, VQ +24 % en 7,4 s, ilustraciones CG con ease-out largo.
   - **Zoom a la zona que se nombra:** ×1,5–1,7 en 15–16 f ease-in-out. AT-nichos A19 lo hace 4,72 veces por minuto, CB A17 9,79.
7. **Al presentador se le mueve con zoom lento y con cortes de escala, nunca con sonido.**
   - **Creep:** +0,4 a +2,5 %/s (AS-drop, AT-nichos A33 a 2,36/min, CG-4anos, CG-rajado, ARN +1,4–1,9 % en 4–6 s).
   - **Corte de escala:** ×1,20–1,30 en CG y VQ (CG-4anos 7,22/min); ×1,04–1,07 en AT y ARN.
   - **Vuelta del gráfico con asentamiento:** ×1,06–1,14 → 1 en 40–42 f ease-out expo (CG-sano S20 1,42/min, CG-carbos T02 0,93/min).
8. **La densidad cae después del gancho:**
   - AS-drop: 41 elementos en el primer minuto, luego uno cada ≈4,5 s.
   - AS-youtube: gancho de 80 s a ≈1,5 s por elemento.
   - CG-carbos: 30–43 s de gráfico por minuto en los 3 primeros minutos; 0–10 s/min desde el minuto 6.
   - CG-4anos: intro con un gráfico cada 5,4 s, cuerpo cada 30 s.
   - MP: intro a 0,7 s, cuerpo a 3–15 s.
   - Los SFX hacen lo mismo:
     - MP: 21,5/min en la intro y 0 después.
     - CG-4anos: 22 de 35 antes del 2:01.
     - AS-drop: 5,8/min en los primeros 2:15, 0,72/min de media.
9. **Un acento sobre neutro.** La palabra clave va en el color de acento y lo demás en negro, blanco o gris:
   - **Acentos:** AT rojo #ff3a2f, ARN azul #0062e3, MP morado #7E49F5, CG azul royal #2535c4, YA azul #2C6CFC.
   - **Lo que no se nombra baja:** al 40 % de opacidad con desenfoque 4 (ARN A37 y A20) o a gris #B5B4B7 (AS-youtube A20).
10. **La letra es una grotesca de 600–800 con tracking negativo** (de −1 a −5 %): Inter Tight, SF Pro, Montserrat o Figtree en 13 de 16 fichas.
    - **Condensada (Anton):** solo en los titulares de CG.
    - **Serif:** solo en CB (Fraunces 900 Italic).
    - **Pixel:** solo en AS-drop.
11. **Las cajas llevan radio de 10–40 px y sombra suave o borde de 1 px, no las dos cosas.**
    - **Borde fino:** AS (1 px blanco al 15–20 %).
    - **Sombra sin borde:** AT, ARN, MP (sombra lila ≈40 px).
    - **Borde con resplandor:** solo VQ (1–3 px morado).
12. **La mayoría de las piezas no suenan.**
    - **Sin sonido:** blur-in de texto, píldoras, contadores (salvo dinero), zooms, cortes de escala y resaltados (AS-claude4, AS-gta, AT-nichos, el cuerpo de MP, ARN, CB «1 de cada 8 entradas»).
    - **Con sonido:** transiciones, capítulos, sellos, contadores de dinero, tecleo y cascadas (ver §5).
    - **Cuántos:** mediana ≈1,7 SFX/min (0 en ARN, 6,27 en AT-10cosas).
13. **La música va baja y por ventanas.**
    - **Nivel:** voz menos música de 8 a 26 dB, mediana ≈18,7 dB.
    - **Patrones** (§5): continua baja, solo bajo gráficos, solo en el gancho, o nada (CB, ARN).
14. **Tamaños** (en % del alto de pantalla):
    - Texto palabra a palabra y subtítulo: 3,3–5,6 %.
    - Rótulo clave: 12–21 %.
    - Palabra gigante: 9–23 % (hasta 36 % sola, CG-rajado C04).
    - Píldora CTA: 6,5–13 %.
    - Capturas en panel: 60–98 %.
    - Tarjeta de clip vertical: 79–93 %.

---

## 3. Kits por creador

### Adrián Sáenz (5 fichas)

**Paleta:** cambia en cada vídeo.
- AS-canal: dorado #925a00 sobre oscuro #151619, trazo rojo #fd3638.
- AS-drop, en pixel:
  - Colores: amarillo #FEF54D/#F0BF4D, marino #101834/#0D1230, borde dorado #EFBF4E, rojo #E8434A, verde #5ABB5A.
  - Cajas: sombra dura de 4–6 px y radio 0.
- AS-claude4: coral de Claude #d97655, píldora oscura #1c1e20 con borde #94959a, escenas blancas #fbfbfb → #e5e5e5.
- AS-youtube:
  - Base #0B0A0D con maqueta granate #4F031A → #0A0305.
  - Texto activo #F2F2F5 e inactivo #B5B4B7.
  - Dinero en verde #8BF7AD → #2EB35A, rojo #FA574C, azul IA #79C0FD, producto en degradado #E83B67 → #9C56E4.
- AS-gta: degradado de firma violeta #7e33a5 → magenta #e74e93 → naranja #ee783d.
  - Fondos: pantalla partida #0c0205 con resplandor #4c0821; escenas #0e0a1d con resplandor #6f2a5f.
  - Resalte #fc7e42.

**Letra:** Inter Tight o SF Pro de 600–800. La cabecera del nombre va en una condensada heavy (Anton, Druk o Tusker), y AS-drop usa pixel (Press Start 2P, Pixelify Sans, Silkscreen).

**Cajas:**
- AS-youtube: tarjeta #1B1A1D con radio 12–18 y borde de 1 px #949293. La maqueta mide 1415×804 y la webcam 443×804, con radio 17.
- AS-gta: tarjeta de vidrio con radio 22, borde de 1 px blanco al 15–20 % y sombra `0 8 24 rgba(0,0,0,.35)`.

**Sonidos de firma:** casi ninguno. Solo la cabecera lleva riser + impacto + ding (AS-claude4 M12, AS-drop D16, AS-youtube A17).

**Tres piezas de firma (salen en las 5 fichas):**
1. Blur-in de 5–15 f sin rebote.
2. Captura en tarjeta redondeada con borde fino; en 3 de 5 fichas, pantalla partida con webcam.
3. Corte a negro + golpe + cabecera con el nombre como separador, más cifra que cuenta.

### Aleix Treso (2 fichas)

**Paleta:**
- Un solo acento rojo: #ff3a2f (AT-nichos) y #fe3d1c (AT-10cosas).
- Negro #0a0a0a/#020103 y grises #6c6c70/#807f82.
- Fondo #e6e5ea → #f3f2f5 en AT-nichos; #fafafa → #eeeeee con rejilla de puntos en AT-10cosas.

**Letra:** Inter Tight 700/800 (de SF Pro Display por el dibujo), en tipo frase, tracking −1/−2 %. Cifras en itálica heavy (AT-nichos).

**Cajas:** panel blanco con radio 20–24 (tarjeta del presentador con radio 30 en AT-10cosas) y sombra suave. Sin borde, sin resplandor y sin grano.

**Sonidos de firma:**
- Whoosh suave al encoger al presentador y en los whips (−12,7 a −23 dB bajo la voz).
- Whoosh + ding en la tarjeta de puesto (ding a −4,3 dB).
- Whoosh + impacto en los sellos (−1,65 dB).

**Tres piezas de firma:**
1. El presentador se encoge a tarjeta en 4–5 f expo-out (AT-nichos A09, AT-10cosas M01).
2. Texto palabra a palabra con blur-in de 3 f.
3. Caja de palabra clave con acento rojo en dos niveles (AT-nichos A02).

Además, AT-10cosas tiene el camino 3D de capítulos (M08) y los sellos girados (M21).

### Arnas St (1 ficha)

**Paleta:**
- Tablero gris cálido #d9d7d3 → #afafaa en las esquinas, con viñeta radial y grano.
- Gancho en marrón oscuro #4a1e0e/#28130c/#0f0a09 con resplandor naranja.
- Texto #0c0a08 y gris secundario #a7a7a7.
- Clave en azul #0062e3 (barras #2f89fe).
- Resaltador amarillo #f8d509 y contorno #ffd900.
- Verde para «cobra» #1d933c y gris para «no» #8e8e8e.
- Subtítulo blanco #ffffff con lo pendiente en gris #5f5d60.

**Letra:** Montserrat 600 en todo; las cifras grandes, en 700–800 (por confirmar).

**Cajas:**
- Tarjetas blancas o #16171c con radio 10–20, sin borde y con sombra gris suave.
- PiP con marco #18171c de ≈8 px y radio ≈24.
- Pastillas con radio completo.

**Sonidos de firma:** ninguno. No hay ni música ni SFX; solo voz seca.

**Tres piezas de firma:**
1. Lavado a gris del presentador en 7 f + 2–3 f vacías (A01–A03, 5,3/min en total).
2. Resaltador amarillo que barre la frase en 6 f `inOut(quad)` (A15, 12,13/min; el 27,9 % de los fotogramas tiene amarillo).
3. Lista de 15 al estilo YouTube Studio: la fila se expande a tarjeta en 12 f y las demás bajan al 40 % (A18, A20, A37).

### Caffeinated Blogger (1 ficha)

**Paleta:**
- Mesa de papel #e3d7c6 con viñeta a #bfb29b.
- Tarjeta #faf8f4 y cinta #ebdfc3.
- Rojo #cf342f, texto #1a1816, rotulador azul #2f4fb0, fluorescente #f3dc6b, panel oscuro #1c1a18.

**Letra:**
- Titulares en Fraunces 900 Italic (SOFT 100, WONK 1).
- Etiquetas en grotesca 700 de versalitas.
- Manuscrita tipo Caveat Brush o Kalam.
- Roboto para la interfaz.

**Cajas:** radio 2–4, sombra `0 6px 16px rgba(0,0,0,.2–.25)`.

**Sonidos de firma:** whoosh suave de vez en cuando, ding en los resultados de la IA y tecleo.

**Tres piezas de firma:**
1. Hoja de captura con cinta que cae (A05, 8,41/min).
2. Cámara virtual sobre la mesa (A17, 9,79/min).
3. Etiqueta de papel con flecha (A03, 2,08/min), más círculos, notas y checks dibujados a mano (A06).

### camposgym (4 fichas)

**Paleta:**
- Azul radial #2633A5/#26349f → #0F1735/#0b122a con grano o semitono y una cuadrícula de 175 px.
- Azul royal #2535c4 y lavanda #8195e7.
- Texto gris metálico #cecfd0/#E4E4E4.
- Los colores cálidos, solo en las fotos reales.

**Letra:** Anton en los titulares (+0,67–0,78; podría ser una de pago); Inter Tight o Helvetica de 300/800 con tracking −3/−5 %.

**Cajas e iconos:**
- Tarjetas de foto con radio 24–40 y píldoras con radio 28–48.
- Iconos 3D de vidrio o arcilla en lavanda.
- Ilustraciones IA en dos azules con semitono y la cara del creador.

**Sonidos de firma:**
- Boom + whoosh al entrar un gráfico (+5 dB, CG-sano).
- Clic por palabra (CG-4anos).
- Ticks en los contadores.
- Pops en las cascadas de iconos.

**Tres piezas de firma:**
1. Blur cut (4,3–6,5/min en las 4 fichas).
2. Tarjeta de clip vertical sobre su propio fondo desenfocado (CG-sano S07, CG-rajado C03, CG-carbos T08).
3. Ilustración IA con cámara virtual, más la palabra gigante oscura detrás de un objeto (CG-rajado C04, CG-sano S04/S12).

### Matt Penny (1 ficha)

**Paleta:** lienzo #FBFAFD con rejilla de 48 px (líneas #E8E7EA), morado #7E49F5, tinta #0B0A18, gris #525061 y degradado #743CE5 → #9D7AFB.

**Letra:**
- Inter Tight 800 o Satoshi.
- Sobretítulo (eyebrow) en 600, mayúsculas, +0,15 em.
- Monoespaciada para el código.

**Cajas:** tarjetas blancas sin borde, radio 24/28/36, con sombra lila suave de ≈40 px.

**Sonidos de firma:** pop y swish solo en la intro; el cuerpo va sin efectos.

**Tres piezas de firma:**
1. Vidrio esmerilado → sólido en 6 f.
2. Pantalla partida 1290×727 + 474×727 sobre el lienzo con rejilla.
3. Objeto 3D morado que flota y gira (A21), más el título de escena con sobretítulo (A20).

### vidIQ (1 ficha)

**Paleta:** negro #000000, marco MCP #121131 con borde brillante #3f3988, lila #9790da, azul vidIQ #2073ff y degradado #2a75ef → #1fc8f1.

**Letra:** Figtree 600 o Inter 600.

**Cajas:** radio 16–24, borde morado de 1–3 px con resplandor.

**Sonido de firma:** ping brillante en las tarjetas de nicho (+1 a +6 dB sobre la voz).

**Tres piezas de firma:**
1. Tarjeta de nicho con paginación 1–6 (V01).
2. Captura real con resalte de selección (V06).
3. Punch-in seco ×1,31 (V24), más el presentador recortado (V09).

### Yeray Artajo (1 ficha)

**Paleta:**
- Tinta #0C1414.
- Azul #2C6CFC/#5C8CFC, naranja #F47C24, verde #3CDC84, rojo #FC5C4C, amarillo #FCD41C.
- Cortinilla #2C64F4 y lienzo #F4F4F4 → #DCDCE4.

**Letra:** Inter o Inter Tight Black, tracking −3 %; monoespaciada gris a 0,3 em.

**Cajas:**
- Píldoras con radio 999, #14141C al 80–85 %.
- Tarjetas con radio 8–12 y sombra `0 10px 30px rgba(0,0,0,.10)`.
- PiP con radio 12 y borde de 3 px.

**Sonidos de firma:**
- Whoosh en la cortinilla (+5 dB).
- Golpe de ruido ancho en el B/N (+13 dB).
- Tecleo (4 de 4 textos tecleados), pops y caja registradora.

**Tres piezas de firma:**
1. Lienzo claro con rejilla en perspectiva.
2. Cortinilla azul + tarjeta de PASO (A12 + A13).
3. Reencuadre lateral + título (A11), más el golpe en B/N (A10).

---

## 4. Catálogo unificado

**Cómo se ordena:** por frecuencia, que es la suma de pm de todas las entradas del tipo más el número de vídeos en que sale.

**Cómo leer cada tipo:**
- **«v / c»:** vídeos y creadores en que sale.
- **Etiqueta:** IMPRESCINDIBLE, útil o nicho.
- **Referencia:** el mejor tramo para cortar como `referencia.mp4`.

### 1. Corte con desenfoque presentador ↔ gráfico (blur cut, disolución o lavado)

**Frecuencia:** 10 v / 4 c · Σ ≈33,8 pm · **IMPRESCINDIBLE**

**Consenso:**
- Salida en 3–6 f ease-in (desenfoque 0 → 10–30 px) y entrada en 4–10 f ease-out expo (24–56 → 0). El corte va en el pico del desenfoque.
- Sin escala, o como mucho 1,05 → 1.
- Adelanto de −80 a 0 ms: corta en la primera palabra de la frase.

**Sonido:** casi nunca. Whoosh en ≈40 % (CG-sano, CG-carbos) y en 3 de 91 en CG-4anos.

**Variantes:**
- **Blur cut seco (CG):** CG-4anos A01 3+4 f (6,38/min); CG-sano S01 5+9 f (6,49/min); CG-rajado C29 entrada 10 f, desenfoque 24 (5,54/min); CG-carbos T01 6+10 f, desenfoque 10–30/56 (4,32/min).
- **Disolución con desenfoque (AS):** AS-drop D04 10/14 f, 25 px; AS-claude4 M06 a blanco, 22 f, 40 px (1,98/min); AS-gta A15 y AS-canal S18, 20–23 f.
- **Corte a blanco + entrada en 3 f con desenfoque 8 y escala 1,05 → 1:** AT-10cosas M02 (2,6/min).
- **Lavado a gris (ARN):** A01 gris en 7 f `inOut(quad)` + 2 f vacías; A02 vuelta en 3 + 2–4 + 9 f `out(cubic)`; A03 cambio de escena: 5 f de salida con desenfoque 6, 3 f de gris y entra B. En total 5,3/min, sin sonido.

**Referencias:** CG-sano S01 00:09.90–00:10.40 · ARN A03 12:54.20–12:55.20 · AS-claude4 M06 00:17.40–00:18.50.

### 2. Cámara virtual sobre gráfico o captura (zoom a zona, deriva, zoom-out)

**Frecuencia:** 14 v / 8 c · Σ ≈23,7 pm · **IMPRESCINDIBLE**

**Consenso:**
- Zoom a la zona que se nombra de ×1,5–1,7 (rango 1,1–2,5) en 15–16 f ease-in-out.
- Entre zooms, deriva lineal de 1–3 %/s.
- Zoom-out que revela, ×0,45 en 14 f.

**Sonido:** ninguno.

**Variantes:**
- AT-nichos A19: 4,72/min.
- AS-gta A21: 16 f. AS-youtube A28: 15 f. AS-canal S02: 33 f.
- CB A17: ×1,10 en 9–15 f ease-out, 9,79/min.
- YA A32: zoom-out ×0,45 en 14 f; además, captura a ×2,7 en 11 s.
- VQ: empuje de +24 % en 7,4 s.
- ARN A07: 1,00 → 1,06 lineal en 5,4 s hacia la cifra.
- MP demos: latigazo expo de ≈0,3 s entre escenas.

**Referencias:** AT-nichos A19 01:44.60–01:46.30 · CB A17 00:14.00–00:14.50.

### 3. Captura en panel (redondeada, con borde fino o sombra)

**Frecuencia:** 14 v / 8 c · Σ ≈20,1 pm · **IMPRESCINDIBLE**

**Consenso:**
- Captura real dentro de un panel blanco u oscuro, con radio 10–24, y borde de 1 px o sombra suave.
- Entra en 3–5 f ease-out: escala 0,85–0,95 → 1 y desenfoque 6–10 → 0.
- Después, empuje lento o zoom a zona (n.º 2).
- Ocupa el 60–98 % del alto.

**Sonido:** ninguno (CB, a veces, whoosh).

**Variantes:**
- AT-nichos A18: 5 f.
- CB A05: hoja con cinta que cae en 3–4 f, escala 1,15 → 1 y giro 4° → 0,5° (8,41/min).
- ARN:
  - A07, la captura: escala 0,85 → 1 con desenfoque 10 en 5 f, `spring({damping:200})` + zoom 1 → 1,06.
  - A08: una segunda ventana entra por un lado y atenúa la primera.
- VQ V04: marco al 83 % del alto (4,05/min).
- AS-youtube: tarjeta #1B1A1D con borde de 1 px. AS-gta: vidrio con radio 22.

**Referencias:** CB A05 00:11.00–00:13.50 · AT-nichos A18 01:43.20–01:47.00 · ARN A07 01:10.70–01:17.70.

### 4. Texto palabra a palabra con blur-in (frase o subtítulo)

**Frecuencia:** 12 v / 8 c · Σ ≈16,9 pm · **IMPRESCINDIBLE**

**Consenso:**
- Cada palabra entra con opacidad 0 (o 0,3) → 1 y desenfoque 6–8 → 0 en 2–3 f ease-out, con 0 ±1 f de adelanto.
- La clave va en el acento.
- La frase entera sale con un blur-fade de 5–6 f (desenfoque 10–14).
- Tamaño: línea al 3,3–5,6 %, palabra grande al 9–23 %.

**Sonido:** ninguno, salvo el clic por palabra de CG-4anos.

**Variantes:**
- AT-nichos A01: 8,06/min.
- AT-10cosas M04: 3 f, −100 ms.
- YA A08: 2 f.
- ARN A17: 3 f, desenfoque 6, clave #0062e3, −80 ms (0,68/min). Además, subtítulo karaoke continuo A14: lo dicho en blanco, lo pendiente en gris #5f5d60, 3–8 palabras por línea, cambio de línea con fundido de 2–3 f.
- CG: golpe de 0 f por palabra, sin desenfoque (C06, C13, T05/T18).

**Referencias:** AT-nichos A01 00:16.20–00:17.40 · ARN A17 05:19.50–05:21.40.

### 5. Corte de escala del presentador (jump cut con punch-in/out)

**Frecuencia:** 8 v / 5 c · Σ ≈17,1 pm · **IMPRESCINDIBLE**

**Consenso:**
- Golpe de 0 f, nunca con sonido.
- ×1,20–1,30 (familia CG/VQ) o micro ×1,04–1,07 (AT, ARN).
- Al empezar frase nueva o en la frase de conclusión.

**Variantes:**
- CG-4anos A02: 1,00 ↔ 1,30 (1,22–1,45), 7,22/min.
- VQ V24: ×1,31 (1,23–1,46), 1,42/min, en la conclusión.
- CG-carbos T04: ×1,21 / ×0,757, 0,86/min.
- CG-rajado C30: corte seco con el mismo encuadre, 2,95/min.
- AT-nichos A32: ×1,04–1,07, 2,74/min.
- ARN A35: ±2–4 %, 1,12/min (2,6/min del tiempo con presentador; uno cada 76 palabras).
- AS-drop D38: solo uno, ×1,076.

**Referencias:** CG-4anos A02 01:03.05–01:07.10 · VQ V24 05:00.70–05:07.40.

### 6. Tarjeta de clip o foto (vertical sobre su fondo desenfocado, o PiP sobre el presentador)

**Frecuencia:** 11 v / 6 c · Σ ≈13,4 pm · **IMPRESCINDIBLE**

**Consenso:**
- Tarjeta con radio 24–30 sobre el mismo clip desenfocado (desenfoque 50, brillo 0,45), o PiP arriba a la derecha.
- Entra en 4–7 f ease-out: desenfoque 8 → 0, sube ≈20 px.

**Sonido:** ninguno.

**Variantes:**
- CG-sano S07: 540×960, radio 24, 2,36/min.
- CG-rajado C03: 1,52/min. CG-carbos T08: 1,15/min.
- CB A02: cae en 7 f girando de +9° a −2° (4,6/min).
- ARN A13: PiP de 643 px de ancho en (1207, 118), marco #18171c de 8 px con radio 24; entra en 4 f con desenfoque 8 y sale en 4 f (1,24/min).
- YA: PiP con radio 12 y borde de 3 px (13,3 % del tiempo).

**Referencias:** CG-sano S07 00:28.60–00:37.80 · ARN A13 01:41.20–01:48.00.

### 7. Resalte (marcador, selección, foco con el resto atenuado)

**Frecuencia:** 7 v / 6 c · Σ ≈17,0 pm (12,1 son de ARN) · **IMPRESCINDIBLE si hay capturas con texto**

**Consenso:**
- **Marcador:** barrido de izquierda a derecha por tramos de frase, en 3–6 f (`scaleX` con origen a la izquierda, ease-in-out), de −160 a 0 ms de su palabra.
- **Foco:** lo demás baja al 40 %, se oscurece al 0,8 o se desenfoca 4–14 px, en 3–10 f.

**Sonido:** ninguno.

**Variantes:**
- ARN A15: #f8d509, 6 f (12,13/min). ARN A37: atenuación 1 → 0,4 en 3 f lineal (1,18/min).
- CB A11: amarillo, 3 f por tramo (0,95/min).
- VQ V06: selección de 7–12 f por línea (1,52/min).
- YA A15: golpe de 0 f.
- AS-gta A22: caja naranja con resplandor, 5 f (0,47/min).
- AS-canal S05: oscurece el resto en 10/20 f.
- CG-4anos A33: desatura al presentador en 27 f.

**Referencias:** ARN A15 01:31.20–01:34.50 · VQ V06 01:13.25–01:16.80.

### 8. Rótulo de palabra clave junto a la cabeza (dos niveles, caja o tarjeta)

**Frecuencia:** 10 v / 7 c · Σ 12,8 pm · **IMPRESCINDIBLE**

**Consenso:**
- Entra en 3–8 f ease-out con desenfoque 6–18 y escala 0,94–1,02 → 1; sale en 6 f.
- Mide el 12–21 % del alto.
- Adelanto de −60 a −480 ms.

**Sonido:** ninguno.

**Variantes:**
- AT-nichos A02: caja de dos niveles, 3 f de entrada, 6 f de salida, al 20,6 % (2,81/min).
- AS-gta A12: tarjeta de vidrio, 8 f, desenfoque 18, 0,94 → 1, al 12 % (1,2/min).
- MP A19: tarjeta-píldora, 6 f, desenfoque 12.
- CB A03: etiqueta de papel + flecha, 7 f (2,08/min).
- YA A11: título lateral con reencuadre 1,20–1,30 en 12–15 f.

**Referencia:** AT-nichos A02 03:28.10–03:31.20.

### 9. Icono, baldosa o insignia que nace

**Frecuencia:** 10 v / 5 c · Σ 10,5 pm · **IMPRESCINDIBLE**

**Hay dos familias:**
- **Blur-in sin rebote:** AS-claude4 M02 (escala 0,46 → 1, desenfoque 18, 10–35 f, 2,2/min); YA A05 (6 f, 0,35 → 1, desenfoque 10).
- **Spring con sobrepaso del 4 al 35 %:**
  - CG-carbos T13: +8 % en 6 f (1,29/min).
  - CG-sano: S08 +11 % en 12 f; S03 +35 %.
  - CB A24: 10–12 % en 9 f.
  - AT M11: 15 %.

**Sonido:** pop por icono en CG-carbos y AT; los demás, sin sonido.

**Referencias:** AS-claude4 M02 00:01.60–00:03.40 · CG-carbos T13 06:32.80–06:37.80.

### 10. Texto tecleado o interfaz recreada (chat, prompt, comentario)

**Frecuencia:** 16 v / 8 c · Σ ≈4,1 pm · **IMPRESCINDIBLE** (es el único tipo que sale en todas las fichas)

**Consenso:**
- La caja entra con un blur-in de 5–11 f y luego el texto se escribe en lineal.
- Velocidades (caracteres/s):
  - 7,5 CG-carbos, 15 CB, 18 ARN, 22 AS-gta, 25 AS-drop.
  - 21–40 AS-claude4, 11–60 CG-rajado.
  - 30 en AT y en el prompt de MP; 80 en el código de MP.

**Sonido:** teclado en YA (4 de 4) y CB; los demás, sin sonido.

**Referencias:** VQ V04 00:23.55–00:36.05 · YA A22 02:02.80–02:11.50.

### 11. Lista que se construye fila a fila

**Frecuencia:** 13 v / 8 c · Σ ≈6,7 pm · **IMPRESCINDIBLE**

**Consenso:**
- Cada fila entra en 3–6 f ease-out con desenfoque, cuando se dice (adelanto de −0,8 a −1,1 s en AS-claude4); el escalonado va de 4 a 28 f.
- Las filas anteriores pasan a gris o al 40 %.

**Variantes:**
- AS-youtube A20: lista grande en Inter 800 al 11 % del alto; las líneas anteriores, en #B5B4B7.
- MP A34: checklist con filas de ≈4 %.
- ARN:
  - A18: la primera vez entra en 3D, `rotateX` ≈65° → 0 en 60 f.
  - A20: la fila se expande a tarjeta en 12 f `inOut(cubic)` y las demás bajan a 0,4 con desenfoque 4.

**Sonido:** pop por fila en AT-10cosas, YA y CG-carbos; sin sonido en los demás.

**Referencias:** AS-youtube A20 2:02.30–2:16.00 · ARN A20 01:06.40–01:11.20 · MP A34 10:33.30–10:34.00.

### 12. Rejilla, muro o collage de miniaturas en cascada

**Frecuencia:** 13 v / 7 c · Σ ≈4,3 pm · útil

**Consenso:**
- Cada pieza entra en 3–12 f ease-out, escalonadas de 1 a 6 f.
- En los muros grandes, ola diagonal.

**Variantes:**
- YA A07: ≈90 miniaturas en 36 f + contador «N VÍDEOS».
- ARN A24: mosaico de 64 en ola diagonal + «N of 64».
- MP A03: rejilla 2×2, 10 f, escalonado de 2 f.
- AT-10cosas M20: 3 f, escalonado de 6 f.
- YA A28: insignias con spring del 15 %.

**Sonido:** pops opcionales.

**Referencia:** YA A07 00:13.30–00:15.40.

### 13. Diagrama de nodos, conectores, órbita o pipeline

**Frecuencia:** 14 v / 8 c · Σ ≈3,2 pm · útil

**Consenso:**
- Nodos con blur-in o pop de 5–10 f.
- Conectores trazados (trim-path) en 5–16 f, lineales o ease-in-out.
- Escalonado de 2–4 f.

**Variantes:**
- AS-claude4 M09: línea con etiqueta que crece desde el centro en 8 f (0,66/min).
- AS-youtube A31: conectores de 10 f.
- YA A06: ramas curvas.
- CB A25: collage-mapa con foco (0,78/min).
- ARN A26: árbol con conectores azules.

**Sonido:** ninguno.

**Referencias:** AS-claude4 M09 00:25.20–00:26.80 · YA A06 00:11.40–00:13.30.

### 14. Píldora o chip de texto (agenda, estado, etiqueta)

**Frecuencia:** 10 v / 5 c · Σ ≈7,0 pm · útil

**Consenso:**
- Entra en 3–8 f ease-out con desenfoque 6–20 y escala 0,92–0,95 → 1; sale en 4–14 f.
- Radio completo.
- Mide el ≈4,5 % del alto sobre el presentador (AT-nichos A14).

**Variantes:** ARN A33 y A32 (pastillas de etiqueta y la línea de meses que se enciende en azul).

**Referencias:** AS-claude4 M10 00:32.40–00:39.00 · AT-nichos A14 00:35.40–00:38.50.

### 15. Cifra que cuenta

**Frecuencia:** 12 v / 7 c · Σ ≈4,5 pm · **IMPRESCINDIBLE**

**Consenso:**
- Ease-out fuerte (expo, quint o `Easing.out(Easing.quad)` en ARN) en 10–71 f, mediana ≈30 f.
- Entra con desenfoque 4–10.
- Arranca de −100 a −1000 ms antes de decir la cifra.

**Sonido:** opcional. Ticks en CG-4anos A06, CG-rajado C05 y AS-youtube; caja registradora si es dinero (YA A09).

**Variantes:** ARN tiene 7 contadores, de 12 a 50 f (por ejemplo, A11: 0,0M → 15,1M en 50 f).

**Referencias:** AT-nichos A05 00:13.30–00:16.10 · MP A01 00:00.00–00:02.50 · ARN A11 00:13.30–00:17.00.

### 16. Trazo dibujado (flecha, círculo, recuadro, tachado, check)

**Frecuencia:** 7 v / 5 c · Σ 9,1 pm · útil

**Consenso:** escritura lineal (`stroke-dashoffset`) en 3–10 f.

**Variantes:**
- AT-nichos A20: recuadro de 6 f (2,43/min).
- CB A06: círculo de 6 f (1,82/min).
- AS-canal S03: flecha de 10 f de entrada, 50 f quieta y 8 f de salida.

**Sonido:** ninguno.

**Referencia:** CB A06 00:15.10–00:15.40.

### 17. Tarjeta o cortinilla de capítulo

**Frecuencia:** 8 v / 6 c · Σ ≈6,0 pm · útil (**IMPRESCINDIBLE en vídeos de lista o ranking**)

**Consenso:**
- Número grande (≈14 % del alto) + etiqueta.
- Entra en 3–5 f ease-out con desenfoque 12; la línea, en 3 f.

**Sonido:** whoosh, más ding o golpe.

**Variantes:**
- YA: cortinilla de 5 + 5–7 f + tarjeta de PASO.
- VQ V01: paginación 1–6.
- AT-nichos A17: tarjeta de 67 f.
- AT-10cosas M09.
- ARN A19: «Problem N».

**Referencias:** YA A12 + A13 01:03.10–01:05.40 · AT-10cosas M09 00:55.20–00:57.60.

### 18. Pantalla partida o presentador encogido a tarjeta (maqueta)

**Frecuencia:** 8 v / 4 c · Σ 5,1 pm · útil (**IMPRESCINDIBLE en la familia «pantalla»**)

**Variantes:**
- AT-nichos A09: encoge en 5 f expo-out a 420×600 en (34, 176), con panel de 1640×880 y radio 24; vuelve a crecer en 8 f (1,52/min).
- AT-10cosas M01: 4 f, a 620×1000 con radio 30.
- AS-gta A20: 25 f ease-in-out. AS-canal S01: 34 f.
- MP: corte seco a 1290 + 474 px.
- AS-youtube: 1415×804 + webcam 443×804.

**Sonido:** whoosh suave (AT).

**Referencia:** AT-10cosas M01 01:41.80–01:43.00.

### 19. Barras, gráfica o medidor que se llena

**Frecuencia:** 10 v / 6 c · Σ ≈3,1 pm · útil

**Consenso:**
- Relleno de 20–36 f ease-out (AS-youtube A29 lineal de 3,5 s).
- Agujas: ease-out de 12 f (AT-10cosas M24) o spring del 10 % (CG-carbos T22).
- Check con spring del 10 % (AS-youtube A30).

**Sonido:** ninguno, salvo los ticks de CG-rajado C05.

**Referencias:** AS-youtube A30 5:46.96–5:47.84 · ARN A30 desde 10:31.04 (contador de 27 f).

### 20. Escena u objeto 3D protagonista

**Frecuencia:** 8 v / 5 c · Σ ≈4,7 pm · útil/nicho (depende de §6, Three.js)

**Variantes:**
- MP:
  - A21: objeto que flota y gira; entra en 4–8 f.
  - A22: esferas de vidrio, 8 f cada una.
  - A30: losas que caen en 6 f, escalonadas a 9 f.
- AT-10cosas M08: camino 3D de capítulos, paneos de 8–12 f (1,08/min).
- AS-claude4 M08: escena render (1,1/min).
- CG-carbos T12: esponja con aplastamiento del 15 %.
- ARN A29: ciudad nocturna.

**Referencias:** MP A21 04:13.33–04:18.20 · AT-10cosas M08 00:54.30–00:57.60.

### 21. Zoom lento continuo del presentador (creep)

**Frecuencia:** 7 v / 4 c · Σ ≈4,9 pm · útil

**Consenso:** lineal, de +0,4 a +2,5 %/s, en todo el plano.

**Variantes:**
- AT-nichos A33: 1,0 → 1,058 en 150 f (2,36/min).
- CG-rajado C31: ×1,148 en 120 f.
- ARN A36: +1,4–1,9 % en 4–6 s.

**Sonido:** ninguno.

**Referencia:** AT-nichos A33 01:15.00–01:25.00.

### 22. Presentador recortado delante del gráfico, o texto detrás de él

**Frecuencia:** 8 v / 3 c · Σ 3,0 pm · útil (necesita matte)

**Variantes:**
- VQ V09: recortado al ≈0,37 de escala, por corte (1,62/min).
- AS-drop D01: título pixel detrás, 17 f.
- AS-claude4 M04: tarjeta detrás, 18 f.
- CG-rajado C04: palabra gigante oscura detrás, 7 f (0,36/min).

**Sonido:** ninguno.

**Referencias:** VQ V09 00:39.10–00:54.55 · CG-rajado C04 00:23.21–00:30.00.

### 23. Ilustración IA monocroma con cámara virtual

**Frecuencia:** 5 v / 2 c · Σ ≈4,7 pm · nicho (CG)

**Consenso:**
- Entra con desenfoque 56 → 0 en 10 f.
- Cámara con ease-out fuerte (el 60 % del recorrido en el primer tercio) o lineal, durante 45–230 f.

**Referencia:** CG-4anos A07 09:11.18–09:17.03.

### 24. Antes/después y comparación A vs B

**Frecuencia:** 8 v / 5 c · Σ 1,3 pm · útil

**Consenso:**
- Entra en 4–12 f ease-out.
- Las piezas se separan con un ease-in-out de 8–10 f.

**Sonido:** whoosh o ticks en CG-4anos; los demás, sin sonido.

**Referencias:** CG-4anos A13 01:07.10–01:12.02 · MP A06 00:10.20–00:13.40.

### 25. Píldora CTA «enlace en la descripción», abajo al centro

**Frecuencia:** 8 v / 4 c · Σ 0,94 pm · útil

**Consenso:** entra en 4–9 f con desenfoque 10–14; mide el 6,5–13 % del alto.

**Referencia:** AS-claude4 M31 04:18.50–04:28.10.

### 26. Reencuadre animado del presentador (deja sitio al texto)

**Frecuencia:** 3 v / 3 c · Σ 5,9 pm · útil

**Variantes:**
- CG-sano S19: ×1,00 ↔ 1,20 en 26 f ease-in-out cúbica, −80 ms (2,72/min).
- AS-claude4 M01: asentamiento 1,095 → 1 en 25–50 f (2,86/min).

**Referencias:** CG-sano S19 02:13.30–02:14.60 · AS-claude4 M01 00:00.00–00:02.00.

### 27. Máscara o cortinilla (blob, light leak, iris, glitch, «página que se acerca»)

**Frecuencia:** 7 v / 5 c · Σ 1,65 pm · nicho

**Consenso:** 7–13 f, ease-in o ease-in-out.

**Referencias:** AS-gta A05 00:20.05–00:21.05 · MP A04 00:10.10–00:11.00.

### 28. Móvil (maqueta 2D o 3D) que sube junto al presentador

**Frecuencia:** 7 v / 4 c · Σ 0,9 pm · nicho

**Consenso:** sube en 6–26 f ease-out (expo) con desenfoque 10–30.

**Referencias:** AT-10cosas M17 03:14.50–03:15.00 · AS-claude4 M27 03:22.50–03:24.80.

### 29. Fundido a negro o a blanco, destello

**Frecuencia:** 6 v / 5 c · Σ ≈1,7 pm · nicho

**Variantes:**
- AT-nichos A29: fundido a blanco de 4 f lineal (0,84/min).
- CG-carbos T25: negro de 3 f.
- ARN A04: disolución a oscuro, solo en el gancho.

**Referencia:** AT-nichos A29.

### 30. Whip (paneo rápido con desenfoque de movimiento)

**Frecuencia:** 5 v / 4 c · Σ 2,7 pm · útil

**Consenso:** 4–6 f ease-in-out con desenfoque de movimiento.

**Sonido:** whoosh.

**Referencia:** AT-nichos A28 00:12.30–00:12.80.

### 31. Vuelta al presentador desde el desenfoque, con asentamiento

**Frecuencia:** 4 v / 2 c · Σ 3,6 pm · útil

**Consenso:**
- Enfoca en 7–15 f desde un desenfoque de 20–56.
- Escala ×1,06–1,14 → 1 en 40–42 f ease-out expo.

**Sonido:** whoosh en 6 de 13 (CG-carbos).

**Referencias:** CG-carbos T02 03:30.90–03:32.60 · CG-sano S20 02:31.77–02:33.40.

### 32. Ecuación o suma que se construye

**Frecuencia:** 6 v / 4 c · Σ 1,4 pm · útil

**Consenso:** cada término entra con un blur-in de 4–6 f y la fila se recentra en 6 f ease-in-out.

**Referencias:** AS-gta A35 19:43.20–19:50.10 · CB A09 00:21.40–00:33.10.

### 33. Palabra o cifra gigante sola (slam)

**Frecuencia:** 6 v / 4 c · Σ 1,4 pm · útil

**Consenso:** escala 1,35–3 → 1 en 4–5 f ease-in, o un blur-in de 5–7 f.

**Referencias:** CB A04 00:08.25–00:09.40 · AT-10cosas M37 14:52.90–14:53.40.

### 34. Sello girado de veredicto

**Frecuencia:** 4 v / 4 c · Σ 2,55 pm · nicho

**Consenso:** escala 1,5–1,6 → 1 en 2–5 f, girado −8°.

**Sonido:** whoosh + impacto.

**Referencia:** AT-10cosas M21 02:41.10–02:41.60.

### 35. Botón de suscribirse o like replicado

**Frecuencia:** 5 v / 4 c · Σ 0,8 pm · nicho

**Referencia:** YA A23 02:18.00–02:23.30.

### 36. Título de escena con sobretítulo (eyebrow)

**Frecuencia:** 3 v / 3 c · Σ 2,7 pm · útil

**Referencias:** MP A20 10:21.50–10:23.00 · YA A17 01:39.70–01:42.10.

### 37. Morph (icono → píldora, píldora → tarjeta)

**Frecuencia:** 5 v / 2 c · Σ 0,6 pm · nicho

**Consenso:** 5–9 f ease-in-out.

**Referencia:** AS-youtube A18 ≈1:31.9 (f2297).

### 38. Salida con blur-fade + corte

**Frecuencia:** 2 v / 2 c · Σ 3,1 pm · útil (es la salida estándar, ver §2.3)

**Referencia:** AT-nichos A30 01:09.40–01:10.00.

### 39. Cabecera con el nombre tras corte a negro

**Frecuencia:** 4 v / 1 c · nicho (es de marca de AS)

**Referencia:** AS-claude4 M12 ≈00:41.

### 40. Escena en pixel art

**Frecuencia:** 2 v · nicho

**Referencia:** AS-drop D21 02:25.10–02:32.30.

### 41. Deslizamiento vertical entre escenas

**Frecuencia:** 3 v · nicho

**Referencia:** AS-claude4 M26 ≈3:21.6.

### 42. Golpe en B/N con punch-in

**Frecuencia:** 2 v · nicho

**Sonido:** golpe de ruido ancho, +13 dB sobre la voz.

**Referencia:** YA A10 01:56.50–01:58.20.

---

## 5. Sonido

### Qué evento lleva qué efecto

En las columnas, el nivel frente a la voz de nuestras fichas y lo que dice `repos_sonido.md` (la skill de Rodri González).

| Evento | SFX | Nivel frente a la voz (fichas) | Según `repos_sonido.md` | Frecuencia en las fichas |
|---|---|---|---|---|
| Blur cut / entrada de gráfico a pantalla completa | whoosh (+ boom en CG-sano) | −4 dB (CG-carbos), +5 boom + whoosh (CG-sano) | transición: 6–10 dB bajo | ≈40 % de los cortes en CG-sano y CG-carbos; 3 de 91 en CG-4anos |
| Encoger al presentador, whip, cortinilla | whoosh corto | mediana −8,75 (AT-10cosas); whips −12,7; encogido −23 (AT-nichos); cortinilla +5 (YA); −17 (CB) | whoosh de 0,4–0,6 s que empieza 0,3–0,5 s antes | en casi todos los encogidos de AT; en las cortinillas de YA |
| Tarjeta de capítulo o puesto | whoosh + ding o golpe | ding −4,3 (AT-nichos); ping +1 a +6 (VQ) | ding de dos notas con cola de ≈1,5 s | whoosh en 10 de 10 y golpe en 8 de 10 (AT-10cosas) |
| Sello | whoosh + impacto | −1,65 (AT-10cosas) | acento final 6–7 dB por encima del resto | todos los sellos de AT |
| Ítems en cascada (lista, iconos, rejilla) | un pop por ítem | −14,9 (AT-10cosas) | pops de texto ~16 dB bajo; ráfaga de ~15/s | AT-10cosas, YA, CG-carbos |
| Texto tecleado | teclado | — | un clic por letra, 21–27 dB bajo | YA 4 de 4; CB |
| Contador | ticks; caja registradora si es dinero | tick −20,5 (AS-claude4) | caja registradora 4–11 dB bajo | ticks en CG-4anos, CG-rajado, AS-youtube; caja en YA y AS-youtube |
| Golpe en B/N | golpe de ruido ancho | +13 (YA) | — | 4 en YA |
| Cabecera o corte a negro | riser + impacto + ding | impacto +4/+5 (AS-claude4) | golpe grave que crece al completar | 1–2 por vídeo en AS |
| Clic de cursor o botón | click | −20 aprox. | click de 2–4 transitorios, ~20 bajo | CB, AS-youtube |
| Palabra a palabra, píldora, zoom, cámara virtual, corte de escala, resaltado, blur-in | **nada** | — | sobre la cara, «casi nada»; barras de progreso, silencio | en las 16 fichas |

### Cuántos efectos y dónde

**Efectos por minuto:**
- Del vídeo entero:
  - Sin efectos: ARN 0.
  - Muy pocos (0,09–0,72): AS-canal 0,09 · AS-gta 0,33 · AS-drop 0,72.
  - Entre 1,2 y 2,4: CG-rajado 1,25 · MP 1,54 · VQ 1,62 · CG-carbos 1,65 · AS-claude4 1,76 · AS-youtube 1,96 · CG-sano 2,24 · CB 2,25 · CG-4anos 2,38.
  - Más de 3: YA 3,2 · AT-nichos 3,27 · AT-10cosas 6,27.
- **Mediana ≈1,7/min.**

**Contraste con la skill de Rodri:** su receta da ≈20/min en un reel hablado y 60–90/min en animación sin voz. Las referencias motion
ponen **10 veces menos**, y casi todo en el gancho (MP 21,5/min en la intro y 0 después; CG-4anos 22 de 35 antes del 2:01). De su receta vale
la tabla de evento → efecto, no la densidad.

### Música

**Nivel:** voz menos música de 8 a 26 dB, mediana ≈18,7 dB. La sonoridad integrada va de −13,1 LUFS (MP) a −25,1 (AS-canal); el resto,
de −14 a −19,7. El montaje de Rodri, −14 LUFS.

**Cuatro patrones:**
- **Continua y baja:**
  - AS-canal, lo-fi, 18,8 dB.
  - AS-drop, 25,6 dB, el 65 % del tiempo.
  - AS-youtube, 19,6 dB, con huecos en los cambios de bloque.
  - AS-gta, 19,7 dB, el 84 %.
  - VQ, 22,5 dB, el 37 %.
  - YA, 21,2 dB, el 87 %.
- **Solo bajo los gráficos:**
  - CG-sano, 10,4 dB, el 20 % del tiempo.
  - CG-rajado, 10,4 dB, el 39 %.
  - AS-claude4, 22,3 dB, el 38 %.
  - CG-4anos, 8 dB en la intro y 18 en el cuerpo, ≈50 %.
  - CG-carbos, 17,1 dB, con 3 pistas y silencios antes de los momentos clave.
- **Solo en el gancho:**
  - AT-nichos, de 0:00 a 1:07, 9,5 dB bajo la voz.
  - AT-10cosas, en el gancho (7,1–8,8 dB) más golpes de 4–6 s en los capítulos.
  - MP, de 0 a 53 s, 18,5 dB.
- **Sin música:** CB y ARN (los 5 s que suenan en ARN son de un clip de ejemplo).

---

## 6. Herramientas: qué replica cada pieza

| Pieza | Herramienta | Por qué |
|---|---|---|
| Tipos 1–19, 21, 24–38 (2D: blur-in, tarjetas, capturas en panel, textos, listas, cifras, resaltes, maqueta, cámara virtual por `transform`, cortes de escala, reencuadres) | **Remotion** (`estudio/`) | Todo es `interpolate` y `Easing` con desenfoque, escala y opacidad. El presentador y las capturas son `<OffthreadVideo>` con transform. Ya es nuestra capa gráfica. |
| Piezas sueltas de texto cinético, listas que entran línea a línea, cifras que cuentan, tarjetas comparativas, rejillas, diagramas planos, maquetas de navegador | **HyperFrames** (`repos_animacion.md`: «el único que hace exactamente nuestro tipo de pieza», ≈10 s de render por gráfico, CPU, exporta con alfa en webm/mov/png) | Es una cantera: el registry tiene ≈450 bloques (kinetic type, charts, transitions, camera moves) y las skills `hyperframes`, `-cli` y `-registry` ya están instaladas. Se combina con Remotion, no lo sustituye. La ficha AS-youtube sospecha que sus gráficos salen de un sistema así (Three.js/HyperFrames + interfaz tipo Linear), y MP dice que todos los suyos están hechos por código. |
| Escena u objeto 3D (tipo 20: MP A21/A22/A30, AT-10cosas M08, AS-claude4 M08, CG-carbos T12, ARN A29), tarjetas de vidrio «premium», globo | **Three.js** según `tutorial_threejs.md` | **Camino A** (tal cual Matt Penny): página Three.js + Playwright fotograma a fotograma + ffmpeg, con la animación en función de `t`, para probar ya una pieza opaca a pantalla completa. **Camino B:** `@remotion/three` con `t = useCurrentFrame()/fps`, sin `useFrame`, `Clock` ni `Math.random`, render con `--gl=angle` y concurrencia de 2–3. Riesgo conocido: MapLibre dio timeout en el render de `estudio/`; antes hay que probar un cubo con vidrio y bloom en `remotion still`. |
| Colocación y revisión de SFX y LUFS (§5) | **earshot** (MIT, solo CPU, banco de 252 sonidos, informe con eventos, espectrograma y LUFS) | Como verificador del render, no para montar: avisa de «falta sonido» y de la música alta. Ojo, que no rellene de más: las referencias van a ≈1,7 SFX/min. |
| Pista de efectos | Receta de `repos_sonido.md` | Cada componente exporta su lista de eventos `{frame, tipo}` y la pista se genera con `<Audio>` en la misma línea de tiempo. Los transitorios caen en el fotograma del cambio; los whoosh, 0,3–0,5 s antes. Usa los 41 sonidos de serie de `estudio/public/sonidos/`. |
| Transiciones (whip, máscara, cortinilla, tipos 27 y 30) | **video-shotcraft** (`repos_animacion.md`: Remotion puro, 124 recetas, 150 previews) | Como cantera de componentes. |
| Desmontar una referencia plano a plano para el `referencia.mp4` | **rea-video** | Complementa las fichas; no produce gráficos. |
| Escena pixel (tipo 40, AS-drop) | pixelfx | Solo si un vídeo pide esa estética. |
| Collage de papel (estética CB) | lemo-opuscar, quizá | Hace papel, tinta e isométrico, pero no texto cinético. Sin probar. |

---

## 7. Dudas

### Abiertas que se repiten entre fichas

- **Fuentes sin confirmar:**
  - SF Pro (de Apple, no libre) frente a Inter Tight: AS-claude4, AT-nichos, AT-10cosas.
  - Anton frente a una condensada de pago: CG-rajado, CG-sano.
  - Montserrat 600 frente a Plus Jakarta Sans: ARN.
  - Satoshi frente a Inter Tight: MP.
  - Las fuentes pixel de AS-drop.
  - Fraunces y la manuscrita (Caveat Brush o Kalam) de CB.
- **SFX que no se separan de la música:**
  - AS-canal (charles cada 0,53 s), AS-gta y AS-youtube (los de AS-youtube no se separan del beat).
  - CG-rajado: cada bloque gráfico entra con el arranque de la música.
  - CG-4anos: los ticks coinciden con un hi-hat.
  - MP: sin nivel medido.

  Los niveles de §5 salen de pocos casos.
- **Medidas a ojo:** los px de desenfoque, los radios, los giros 3D y algunas escalas (AS-canal, CG-sano, CG-4anos, CG-carbos, YA).
- **Recuentos mínimos:**
  - CB, por censo a 1 s: pierde apariciones de menos de 1 s.
  - ARN: titulares, páginas y webs contados a mano.
  - AT-nichos: jump cuts por scdet.
- **Género de la música:** sin confirmar en AS-claude4, AS-gta, CG ×4 y CB. Claude no oye.
- **De dónde salen el 3D y la IA:**
  - Renders de AS-claude4 y la GBA y el mapa de AS-drop.
  - Iconos de arcilla de AT-10cosas e iconos de vidrio de CG-rajado (¿Iconscout, Spline?).
  - Ilustraciones IA de CG, con la cara del creador: herramienta desconocida.
  - ¿Los gráficos de MP son Three.js/HyperFrames o hay plantillas?
- **Marca, no se replica:**
  - Pricedown (AS-gta, YA).
  - La serif de Anthropic y el logo 3D «ADRIÁN SÁENZ» (AS).
  - YouTube Sans en las capturas (ARN).
  - Logos de marcas.
- **No imitar:** el marcador «Source: [link/name]» que VQ dejó sin rellenar en el render (03:18).

### Decisiones que son de Lucas

1. **¿Un kit por defecto o tres familias?**
   - Opción 1: un solo kit para el estilo (grotesca 600–800 + un acento + lienzo claro, blur-in de 6 f).
   - Opción 2: tres preajustes, «pantalla», «explicador denso» y «cámara con bloques» (§1).
2. **Rebote:** ¿prohibido por defecto y permitido solo en iconos y sellos (como en 13 de 16 fichas), o libre?
3. **Densidad de SFX:** ¿la de las referencias (≈1,7/min, casi todo en el gancho) o la de la skill de Rodri (≈20/min en reels hablados)?
4. **Música:** ¿continua baja (AS, VQ, YA), solo bajo los gráficos (CG) o solo en el gancho (AT, MP)? ¿Se admite «sin música» como en CB y ARN?
5. **Transición entre presentador y gráfico por defecto:** blur cut (CG), disolución con desenfoque (AS) o lavado a gris (ARN).
6. **3D:** ¿se invierte en `@remotion/three` con la RTX 4060 (camino B) o se queda en piezas sueltas opacas (camino A) más el 2D con HyperFrames?
7. **Fuentes:** ¿Inter Tight como sustituta de SF Pro? ¿Licencia de Anton o de la condensada que sea?
8. **Presentador recortado (tipo 22):** necesita matte. ¿Con qué herramienta, o se descarta?
9. **`referencia.mp4`:** ¿se cortan los tramos de §4 de los vídeos originales (las URLs están en cada ficha) y dónde se guardan?
10. **Subtítulo karaoke (ARN A14):** ¿forma parte del estilo motion, o los subtítulos se quedan fuera?
