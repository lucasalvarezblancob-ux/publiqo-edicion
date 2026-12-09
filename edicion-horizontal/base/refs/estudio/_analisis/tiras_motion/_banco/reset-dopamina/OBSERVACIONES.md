# OBSERVACIONES — reset-dopamina (2026-12-09)

Vídeo final: `out/2026-12-09_reset-dopamina.mp4` · 3:02,0 (5460 f) · 2560×1440 · 30 fps · H.264 bt709 limitado · AAC 48 kHz
estéreo · −14,0 LUFS (LRA 3,1 LU, pico real −1,5 dBFS) · 181 MB (≈ 8 Mb/s).
Todo lo de abajo está medido en ESE archivo, a tamaño real (px de 2560×1440). Los recortes y hojas están en
`trabajo/final/` y los guiones que los sacan en `trabajo/aux/` (`asiento.py`, `rotulos.py`, `regla.py`, `sonidos.py`,
`dinamismo.py`, `piezas.py`).

## 1. Lo que pidió mirar la coordinación (82e6451), con fotograma y px

### 1.1 Punto fijo del asentamiento respecto a la línea del pelo

Tal como venía el código, el punto fijo NO caía en el pelo: se medía la cara en el arranque del bloque (el plano que queda
debajo del lienzo), no en el plano de vuelta. En la vuelta del título (f 266) quedaba en (1492, 276) px con la cabeza en
x ≈ 1280 y el pelo en y ≈ 420: 212 px a un lado y ≈ 145 px por encima, fuera de la cabeza (≈ 52 px de deriva lateral de
la cara mientras se asentaba). Parche local 5 (`PARCHES.md`). Después del parche (`trabajo/final/asiento_A.jpg` y `_B.jpg`,
tres fotogramas por vuelta: +3, +17 y +75):

| Vuelta | Fotogramas | Punto fijo (px) | Coronilla (y) | Dónde cae |
|---|---|---|---|---|
| título → «Hoy vamos a hablar» | 266–342 | (1298, 423) | ≈ 365 | eje de la cara (± 15 px), 58 px bajo la coronilla: nacimiento del pelo |
| captura → «dejar de bombardear» | 1932–2008 | (1272, 429) | ≈ 381 | eje de la cara, 48 px bajo la coronilla |
| capítulo 2 → «elimina» | 2592–2668 | (1283, 426) | ≈ 378 | eje de la cara, 48 px bajo la coronilla |
| lista FUERA → «Tu objetivo» | 3157–3233 | (1295, 439) | ≈ 381 | eje de la cara, 58 px bajo la coronilla |
| capítulo 4 → «pasar 24 horas» | 4211–4287 | (1357, 454) | ≈ 399 | eje de la cara, 55 px bajo la coronilla |
| diagrama → «Si lo pruebas» | 5203–5279 | (1359, 458) | ≈ 413 | eje de la cara, 45 px bajo la coronilla |

Lleva el pelo rapado: la línea del pelo está 40–55 px por debajo de la coronilla a este tamaño, así que el punto queda
sobre ella con ± 15 px. En los tres fotogramas de cada vuelta la cabeza no se desplaza: crece y encoge alrededor del punto.
El plano que se asienta va a ×1,0 fijo (sin deriva) y la vuelta entra desenfocada (20 px → 0 en 16 f).
La fórmula (centro de la cara − 0,61 × su ancho) depende del ancho que da el detector en ese instante: de una vuelta a otra
se mueve ± 10 px respecto a la coronilla. No se nota.

### 1.2 Ancho del rótulo junto a la oreja

Borde derecho del texto (el más ancho de los dos niveles) y borde de la cara a la altura del texto
(`trabajo/final/rotulos_0…3.jpg`, con regla cada 100 px):

| Pieza | Fotograma | Texto llega a x | Cara / oreja en x | Aire |
|---|---|---|---|---|
| palabras «sin hacks… NADA EXTREMO» | 183 | 966 | ≈ 1150 | ≈ 185 px |
| rótulo «SOBREESTIMULACIÓN / CONSTANTE» (tam 0,074) | 420 | 983 | ≈ 1135 | ≈ 150 px (el mínimo; paso3 lo limita a ≥ 148) |
| palabras «PLACER INMEDIATO» | 873 | 724 | ≈ 1155 | ≈ 430 px |
| rótulo «RESET DE / DOPAMINA» | 1366 | 887 (nivel 1) | ≈ 1130 | ≈ 245 px |
| rótulo «PLACER FÁCIL / E INMEDIATO» | 2030 | 944 (nivel 1) | ≈ 1105 | ≈ 160 px |
| palabras «ESTABILIZARSE» | 2184 | 939 (línea blanca) | ≈ 1135 | ≈ 195 px |
| rótulo «RECUPERAS / EL PODER» | 2445 | 853 | ≈ 1160 | ≈ 305 px |
| palabras «GRATIFICACIÓN» | 2730 | 924 | ≈ 1150 | ≈ 225 px |
| rótulo «PARTE / DEL VALOR» | 3819 | 864 | ≈ 1195 | ≈ 330 px |
| palabras «SILENCIO» | 4000 | 725 | ≈ 1140 | ≈ 415 px |
| rótulo «QUITAR / RUIDO» | 4068 | 803 | ≈ 1180 | ≈ 375 px |
| rótulo «CREA MÁS» | 4790 | 793 | ≈ 1130 | ≈ 340 px |
| palabras «SATURADO» | 4899 | 965 | ≈ 1180 | ≈ 215 px (era 112 px a tamaño 0,053: bajado a 0,047) |
| rótulo «NECESITAS / QUITAR» | 5007 | 880 | ≈ 1225 | ≈ 345 px |

No he usado `"caja": "clara"`: sobre el armario de madera el acento y el blanco se leen sin caja (mirado en los 14).
Ninguno pisa la cara ni la capucha. El más justo es SOBREESTIMULACIÓN (17 letras en una línea): si se quiere más aire,
partirlo en «SOBRE- / ESTIMULACIÓN» no es opción; habría que bajar `tam` a 0,066.

### 1.3 Encuadre de la cara en tarjeta y partida

| Bloque | Fotograma | Caja (px) | Cabeza (x) | Centro cara vs. centro caja | Coronilla / ojos / barbilla (y) | Ojos en la caja |
|---|---|---|---|---|---|---|
| partida «EL PROBLEMA» (reparto mitad, él a la derecha) | 1150 | x 1280–2363, y 144–1296 | 1700–1925 | 11 px a la izquierda | 378 / 503 / 665 | al 31 % del alto; 234 px de aire sobre la cabeza |
| tarjeta «En su lugar» | 3550 | x 93–919, y 55–1388 | 425–660 | 34 px a la derecha (4 % del ancho) | 395 / 530 / 700 | al 36 %; 340 px de aire arriba |
| tarjeta «PREGÚNTATE / Cambios reales» | 4450 | x 93–919, y 55–1388 | 380–640 | ± 5 px | 400 / 535 / 720 | al 36 %; 345 px de aire arriba |

En las dos tarjetas la cara queda centrada pero algo baja (un cuarto de la caja es aire por encima de la cabeza): es el
plano a ×1,0 deslizado, sin recorte vertical; las manos entran en cuadro, que aquí compensa. En la partida, bien.
Recortes: `trabajo/final/partida_1150.jpg`, `tarjeta_3550.jpg`, `tarjeta_4450.jpg`.

### 1.4 Piezas que no casan con su referencia o que he tenido que apañar

- **Titular con sobretítulo** (`titular` con `arriba` + `texto`): la tilde de la Ú de «PREGÚNTATE» tocaba el sobretítulo
  «CUANDO TERMINES» (f 4350). Apañado en el plan con dos `titular` (y 0,07 y 0,15): ahora hay ≈ 50 px entre los dos.
  El componente no deja aire para mayúsculas con tilde.
- **Palabras con clave grande** (`palabras`): una clave en mayúsculas con tilde DEBAJO de otra línea la toca
  («gratificación / INSTANTÁNEA», f 2700: la tilde de la Á se metía en la «n» de arriba; interlineado 0,98 y margen
  0,12 × tam). Apañado en el plan poniendo la clave en la primera línea («GRATIFICACIÓN / instantánea sin esfuerzo real»).
  En el `rotulo` no pasa (hay ≈ 55 px entre niveles: mirado en SOBREESTIMULACIÓN, PLACER FÁCIL y CREA MÁS).
- **Capítulo**: el lienzo está vacío desde el corte hasta que entra el número (corte + 27 f = 0,9 s; f 1730–1757,
  2475–2502, 3326–3353, 4121–4148). Es el diseño de 82e6451 y suena el whoosh, pero en el capítulo 3 (2,7 s en total)
  el título «EN SU LUGAR?» solo está entero ≈ 1,5 s. Se lee; es lo más justo del vídeo.
- **Partida**: el panel de la izquierda está vacío desde que él se aparta (f 1010) hasta el titular (f 1037); a la vuelta
  él pasa por encima de las piezas (f 1259–1269), como marca el código.
- **Lista en cápsulas** (bloque FUERA): empieza con una sola cápsula y mucho lienzo vacío (f 2744–2945, 6,7 s, con los
  logos entrando a la derecha desde f 2795); la lista se recoloca cada vez que entra una fila. Lo llenan los logos
  de TikTok, Instagram, Shorts, Facebook (y Netflix al final), cada uno en su palabra.
- **CTA**: sin `tam` el texto medía ≈ 21 px de alto de letra; puesto `"tam": 0.1` (≈ 27 px de x, píldora de x 433 a 2113).
- **Tecleo**: a `tam` 0,036 las preguntas quedaban pequeñas junto a la tarjeta; a 0,046 la x mide ≈ 38 px (f 4450).
- **Captura** (Wikipedia «Dopamina»): con el zoom el texto mide ≈ 37 px de x; el marcador cae sobre «dopamina»
  (f 1830) y el sello «IMPOSIBLE» lleva relleno oscuro (se lee sobre la página blanca, f 1890).
- **Diagrama**: entra sin ningún sonido (bloque `pantalla` con `whoosh: False` y la pieza no tiene sonido propio).

## 2. Fallos de código encontrados mirando el mp4 (parcheados en local; ver PARCHES.md)

1. `dinamica.py`: un V que continúa el plano anterior daba un bote de escala de 12–15 f (parche 1).
2. `motion_plan.py`: la palabra a palabra se metía en el bloque siguiente (parche 2, vuelto a aplicar sobre 82e6451).
3. `motion_plan.py`: punto fijo del asentamiento medido en el plano equivocado (parche 5; § 1.1).
4. `paso4_render.py`: **el último fotograma de cada capa se quedaba sin gráfico** (parche 6). En el primer mp4: f 675,
   1407, 2066 y 4906 (el texto se iba 1 f antes del corte) y f 3669 (1 fotograma del presentador a pantalla completa
   entre la tarjeta y el plano siguiente). Viene del adelanto de 0,3 f de la capa de 82e6451 con `eof_action=pass`.
   Comprobado después en los mismos fotogramas (`trabajo/final/finales_rango_v2.jpg`, `t3_v3.jpg`): ya no pasa.
   Afecta a cualquier vídeo con capas que acaben en un corte: conviene llevarlo a la skill (y lo mismo en `detras`).

## 3. Avisos que quedan, y por qué

- `timing_textos.py`: 61 textos, 7 con aviso, todos de diseño:
  - 4 × «COLA: se va 6 fotogramas antes del corte»: píldoras «Claridad mental…» (f 1724), rótulos «RECUPERAS EL PODER»
    (f 2469), «La idea es simple: QUITAR RUIDO» (f 4115) y «NECESITAS QUITAR» (f 5037). Van sobre el presentador y el
    corte siguiente es un blur cut: se van con el inicio del desenfoque (6 f), no encima de él. El texto ya está dicho
    y leído (por eso los «aire» de 0,5–0,6 s en el EDL).
  - 3 × «ANTES»: filas de lista que suben 0,5–0,7 s antes de su palabra («Haz una lista», «Camina sin móvil», «Tiempo
    sin interrupciones»): la cápsula sube antes y el texto se teclea; es la forma de la pieza.
- `paso3_plan.py`: 4 × «AVISO MOTION: … seguía 0,2 s dentro del bloque siguiente: se recorta a su entrada» (píldoras
  51,6 s; rótulos 77,2 s, 133,8 s y 164,3 s): es el recorte de arriba, hecho.
- `paso1_alinear.py`: «AVISO ESTIRADA: IMG_5102 27,61 s «notificaciones,» dura 1,1 s»: mirado, es la palabra larga
  y una pausa; se deja.
- `comprobar_voz.py`: 3 diferencias (2:14,9 «quitar» → «quita»; 2:16,6 una «a» de más; 2:23,4 «a» → «vera»), ratio
  0,995, 0 huecos. Son del reconocedor sobre frases enteras del bruto; no las he podido oír (ver § 6).

## 4. Dinamismo medido (`trabajo/aux/dinamismo.py`)

- 74 planos en 182 s: **24,4 cortes/min**; plano medio 2,46 s, máximo 4,4 s; 28 planos con cambio de escala, 7 de ellos
  fuertes según paso3 (incluido el golpe pedido en `FUERTES`: «porque eso no existe»).
- **79,9 % del tiempo con algo en pantalla** (pieza o bloque): 145,4 s. 38,0 % en lienzo, tarjeta o partida (10 bloques).
- **Máximo con el presentador solo: 4,7 s** (f 1408–1548, 0:46,9–0:51,6, con el golpe de escala dentro). Después 3,6 s
  (2:20,4), 3,3 s (1:13,9), 3,1 s (0:22,5 y 0:30,4). 5 huecos de más de 3 s; hueco medio 1,4 s.
- 41 piezas de 14 tipos; nunca la misma tres veces seguidas.

## 5. Sonido y música

- Efectos: 25, todos en su fotograma en `trabajo/fx.wav` y nada fuera de ellos (`trabajo/aux/sonidos.py`): whoosh +
  golpe grave en el título (f 203/206) y en la lista FUERA (f 2744/2747); whoosh + golpe seco en los 4 capítulos (pico
  del whoosh en el corte: f 1730, 2475, 3326, 4121) y whoosh de salida en tres; whoosh + impacto del sello (f 1886);
  3 pops de los iconos (f 1059, 1097, 1185); whoosh suave al encogerse a tarjeta (f 4315); teclado en las 4 preguntas.
- Música: una sola pista, `moments-of-hope_elliot-middleton_85bpm.wav` (de `personal/lucasalvarez/recursos/musica/`), en
  7 ventanas = 58 % del vídeo: 0:00–0:12 (gancho y título, a −8 dB en el título sin voz), 0:33–0:44 (partida),
  0:57–1:06 (capítulo 1 y captura), 1:22–1:47 (capítulo 2 y lista FUERA), 1:50–2:04 (capítulo 3 y tarjeta),
  2:17–2:38 (capítulo 4 y preguntas), 2:48–3:02 (diagrama, comentarios y final, con el final real de la canción).
  Medido donde suena con la voz: **16,8 dB por debajo de la voz** (con el −22 de motion.md § 7 quedaba a 19,3; subido
  a `BASE` −19,5 para entrar en el objetivo 14–17 de paso6). Ningún tramo sin voz se queda sin música.
- Suscribirse: no lo pide de voz → sin botón. Solo la pieza `cta` de comentarios (f 5222–5385).

## 6. Lo que NO he podido comprobar

- **No lo he oído.** Voz, efectos y música están medidos (niveles, posiciones, LUFS), no escuchados: si la pista casa
  con el tono, si algún corte de frase suena brusco, si el whoosh tapa una sílaba, y las 3 diferencias de § 3.
  La pista está elegida por la ficha del catálogo, no de oído.
- No lo he visto en movimiento: todo está mirado en fotogramas (hoja cada 3 s, tiras fotograma a fotograma en los
  cortes de bloque y recortes a tamaño real). El ritmo del asentamiento y de las entradas es el del código.
- La transcripción de los brutos se rehízo por segmentos (PARCHES.md § 3): los tiempos de palabra de las zonas
  rehechas vienen de Whisper por segmento; los textos entran en su palabra según esos tiempos.
- La captura de Wikipedia es de hoy (2026-12-09); no he comprobado la licencia de uso en vídeo (CC BY-SA: pide
  atribución; la URL va en el marco).
