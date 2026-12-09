# INFORME — banco de pruebas del estilo MOTION con bruto real (Windows, 2026-12-09)

Bruto: `IMG_5102.MOV` (iPhone, 2816×1584, 60 fps, HDR HLG, español, plano fijo; Lucas a cámara). Vídeo de prueba
`motion-banco`: 78,4 s (2352 f), 1920×1080, 30 fps, sin música, −14,0 LUFS, preajuste `camara`.
- **v1** = código 0854e86 + parches P1–P3 → `Desktop\pruebas-skill\motion-banco\nuestro_v1.mp4`. **Las tiras y las
  DIFERENCIAS de cada pieza están medidas sobre la v1.**
- **v2** = código eb7f05d (+ P4), mismo EDL y mismo plan salvo `MOTION_LADO = "izq"` → `…\motion-banco\nuestro.mp4`.
  `hoja.jpg` es de la v2. Lo que cambia de v1 a v2 está en `V2.md` (aquí, § 3 y § 4).

En esta carpeta: `hoja.jpg` (un fotograma por pieza), `<efecto>/{entrada.jpg, salida.jpg, acabado.jpg, DIFERENCIAS.md}`
(mismo formato que las tiras de referencia de `../<efecto>/`, para ponerlas al lado; algunas con tiras extra), `_otras/`
(píldoras, sello y cta: sin referencia), `PIEZAS.md` (fotograma de entrada y salida de cada pieza), `plan_py.md` (el
plan.py tal cual), `OBSERVACIONES.md`, `PARCHES.md` (P1–P4 con traza y causa) y `V2.md` (con la salida literal de
`timing_textos.py`). En el Windows, `Desktop\pruebas-skill\<efecto>\{referencia.mp4, nuestro.mp4, lado-a-lado.mp4, README.md}`.

## 1. Veredicto por pieza (referencia → nuestro; solo lo que NO coincide; el detalle y «qué cambiar», en cada DIFERENCIAS.md)

| Pieza | Veredicto | Coincide | NO coincide (con número) |
|---|---|---|---|
| `01-blur-cut` | casi | saliente 0,5 · 1,25 · 2,5 · 4,5 · 7 · 10 px + corte seco; entrante 15,75 → 0,5 px en 10 f | corte de TOMA dentro de los 6 f de desenfoque (f 815, f 1409); bloque 1: lienzo vacío 10 f tras el corte; en f 874 (bloque → bloque) el presentador entra nítido y encoge al fotograma siguiente; whoosh de la ida 2–3 dB bajo la voz (ref. +0,2 dB) |
| `31-vuelta-asentamiento` | casi | ×1,2463 → ×1,0002 en 76 f, desvío ≤ 0,0013 sobre la tabla, sin rebote | punto fijo 50,6 % / 24,6 % (y 266 px) en vez de 50 % / 16 %: cae 34 px POR ENCIMA de la coronilla (ref.: ≈125 px por debajo del tope del pelo); el cuadro baja 67 px en vez de 90; desenfoque en el corte 25 px en vez de 20 (el filtro va dentro de la escala) y cola más rápida. No corta la cabeza (308 px de aire en el corte) |
| `18-encogido-tarjeta` | coincide (transición) | 14 f, caja a ≤ 4 px por fotograma, final (70, 41) 619×1000 (ref. 620×1000), máscara sin escalar, radio 28, vuelta por corte | el panel funde en su sitio (ref.: entra por detrás, filas a +6, +9, +12, +15 f); cara al 27 % de la tarjeta con 243 px de aire arriba (ref. 31 % y 134 px) |
| `18b-pantalla-partida` | casi | in-out cúbica de 31 f, alto 80 %, filo 1 px, radio ≈15 (ref. 18), presentador nítido y por encima | **reparto en espejo**: presentador 26,4 % y gráfico 54,3 % del ancho (ref. 55,2 % / 25,4 %), y el lado gráfico no es tarjeta; la tarjeta tapa el primer icono 4 f (f 2047–2050); codo de escala del vídeo en +14 f (×1,000 y luego 2 %/f hasta ×0,864) |
| `17-tarjeta-capitulo` | casi | opacidad, escala y sesgo del número (6,6° → 0 en 14 f); título en su palabra; golpe 5 f antes del número | número en corte + 10 f (ref. + 27), sin paneo ni deriva del lienzo; número 18,0 % del alto (ref. 14,3 %); hueco a la etiqueta 42 px (ref. 53); etiqueta 6–7 px a la derecha; «ding» de ≈20 f (ref. golpe de ≈2 f); pico del whoosh 3 f antes del corte |
| `03-captura-panel-zoom` | casi | fundido lineal 10 f; zoom in-out cúbico 28 f; deriva 0,44 %/s; radio | zoom ×1,46 (ref. ×1,78), con salto de −0,15 % al arrancar y punto fijo que se mueve 52 px; panel 52,8 % × 63,1 % con barra de navegador y contorno de 1 px (ref. 85,4 % × 81,5 %, sin marco); sale por corte (ref.: la tarjeta crece 10 f); el texto queda en 17 px tras el zoom |
| `07-resaltador` | coincide (captura) · casi (palabras) | ease-out cúbica 0,42 s, alto 52 px = 4,81 %, detrás del texto | en `palabras`: la sombra del texto ensucia el lima (#E4EA51 → #C7CA48); la palabra entra 1 f en lima (f 1941) y queda oscura sin resalte 5–7 f; se va en 1–2 f (ref. 7–8 f) |
| `04-palabra-a-palabra` | casi | 3 f, σ 6,3 · 2,5 · 1,1 · 0, escala 1,05 → 1, 15 px, opaca, 3 f antes de sonar | la PRIMERA palabra aparece ya puesta (f 121, 673, 1884; ref.: animada 5,6 f antes); se funde en f 194–197 tras el corte de f 188 (ref.: se va con el corte); clave en Anton 10,5 % del alto (ref. 8,9 %), partida en 2 líneas y con letras a 1–2 px; con marcador, el texto se oscurece ≈7 f antes de la franja |
| `08-rotulo-palabra-clave` | **no** | opacidades | **sin caja** (ref.: blanca 528×225, radio 20, crece con el nivel 2); nivel 2: σ 2,9 · 0,8 y +2,8 px en 2–3 f (ref. σ 10 · 8 · 4 · 2 · 1 y +9 px); nivel 1: σ 2,1 y +5 px (ref. 4 y +9), 1 f tarde; a 71–78 px de la oreja (ref. 148); hueco entre niveles 20–24 px (ref. 37); la tilde de «FÁCIL» a 2 px de la línea de arriba |
| `15-cifra-que-cuenta` | casi | curva de la cuenta (1, 7, 11, 14, 17, 19, 20, 21, 22, 22, 23, 23, 23, 23, 24) | dígitos con σ 4,4 y +9,7 px (ref. 8 y +18), 1 f tarde: el «0» no se ve; etiqueta a 57 px (ref. 111); las tres líneas no comparten eje (x 429 / 437 / 434) |
| `11-lista-fila-a-fila` | casi (movimiento) · no (forma) | fila quieta en 26 f; las anteriores no se atenúan; el bloque sube medio paso | fila 1 recorre 51,7 px (las demás 98; ref. ≈100) y nace 9 f antes de su palabra (las demás 27 f); es texto con topo y paso de 93,5 px (ref.: cápsulas 648×134 con check, paso 162) |
| `09-iconos-que-nacen` | coincide (animación) | 100 % en +8 f, pico 104,6 % en +11, mínimo 98,7 % en +18, quieto en +28; pop en cada uno (−23,2 dBFS) | discos 15,3 % del alto (ref. 20,5 %; `tam` 0,15 en el plan), casi del color del lienzo y con sombra Y borde a la vez; quedan 31 f de lienzo vacío a la salida (f 2255–2286) |
| `10-tecleo` | casi | burbuja 580×82, radios 23/6, cursor fijo, 22,2 car./s | un carácter por detrás en 9 de 40 f y dura 1 f más (`floor(k·0,74)+1` frente a `floor(k·0,7407+1,148)`); salida lineal (ref. acelera: 0,98 · 0,92 · 0,82 · 0,68 · 0,48 · 0,20); la entrada sube 8 px visibles de 14; teclado con pico a −27,6 dBFS |
| `06-tarjeta-clip-vertical` | sin probar | — | el banco no lleva pieza `clip` (no hay clip vertical en este bruto) |
| `pildoras`, `cta` (sin ref.) | bien | 78 px (7,2 %), ejes a ±0,5 px; cta 542×86 (8,0 %), centrada en x 960,0 | la última píldora roza la mano en f 546–566 |
| `sello` (sin ref.) | **no** | cae en 3 f, impacto en su fotograma | lima sobre la captura blanca: contraste 1,28:1, no se lee; (v1: se fundía 5 f antes del corte; v2: arreglado) |

**Causa común de varios «1 f tarde»**: `entrada()` de Motion.tsx da opacidad 0 en su fotograma 0, así que todo lo que la usa
se ve desde `f0 + 1` y con ≈54 % del desenfoque y de la subida que mide la referencia en su primer fotograma visible
(cifra, rótulo, píldoras, cta). Detalle en `15-cifra-que-cuenta/DIFERENCIAS.md` y `08-rotulo-palabra-clave/DIFERENCIAS.md`.

## 2. Lo que pediste mirar con un presentador real
- **Pantalla partida, ¿el gráfico entra a la vez o cuando el presentador ya está en su sitio?** En la referencia
  (AS-youtube A23, `../18b-…/LEEME.md`), todo a la vez con una sola in-out cúbica de 31 f; el presentador se desliza,
  nítido y opaco, y solo se disuelve lo de detrás. En lo nuestro (v1 y v2) la geometría ya es esa; lo que falla es que
  la primera pieza del bloque (icono «Lee», anclado a f 2047) nace bajo la tarjeta que aún se desliza y no se ve hasta
  f 2051, ya al 56 % de su escala.
- **Cara dentro de la tarjeta** (v2): 160–177 px de ancho, centrada a −4…+1 px, coronilla a 258–261 px del borde de
  arriba (la referencia deja 134 px: aquí sobra aire arriba). **Dentro de la partida** (caja a mano de 505×864 porque en
  la de serie no caben 5 iconos): cara 139–144 px, centrada a +3…+8 px, coronilla a 192–196 px.
- **Punto fijo del asentamiento**: y = 266–267 px, por encima de la coronilla (34 px en v1); no corta la cabeza, pero no
  es el tope del pelo de la referencia (véase la fila 31).
- **Palabras y rótulo junto a la cabeza**: ninguna pieza tapa la cara. Lo más justo: 73 px entre el rótulo
  «SOBREESTIMULACIÓN» y la cara, y eso bajando `tam` a 0,085; el final de «…CIÓN» pisa 66 px de pared clara. Con
  `MOTION_LADO = "izq"` todos los textos caen sobre la madera (a la derecha hay una ventana: fondo claro).

## 3. v2 (eb7f05d): lo que preguntaste
- **¿Quieto de tamaño dentro de tarjeta y partida?** SÍ. Escala del fondo entre el fotograma anterior y el del corte
  (SIFT + RANSAC): f 946 ×1,1431 → **×1,0002**; 991 ×0,8110 → ×0,9974; 2044 ×1,1547 → **×1,0002**; 2091 ×0,8101 →
  ×0,9868; 2177 ×1,2471 → ×0,9875; 2219 ×0,7354 → ×0,9946. Los que no dan ×1,000 exacto son cortes de toma (cambia la
  postura); midiendo solo el fondo: 991 ×1,0011, 2091 ×1,0001, 2177 ×1,0024 (2219 sin puntos bastantes).
- **Efecto lateral**: al fijar esos tramos se desplaza la alternancia de escalas del resto. El plano de la vuelta de la
  lista (1810–1908) va ahora a ×1,22: el asentamiento se hace sobre un plano ya ampliado y 22 f después de asentarse
  corta a ×1,0 (asienta y enseguida se aleja). Propuesta: que el plano del asentamiento sea también «fijo». Cortes de
  escala nuevos en f 1017 (justo en el corte de vuelta de la tarjeta), 1113, 2287 y 2307.
- **Sello**: aguanta hasta el corte de f 1017. **Palabras**: «EXTREMO» y «claridad» sin punto. **MOTION_LADO**: funciona.
- **Capas**: 169 s (v1: 161 s); no se nota el ahorro del presentador tapado.
- **`timing_textos.py --todo`**: 30 textos, 22 con aviso, 41 avisos (1 ANTES, 7 CORTO, 6 COLA, 27 PEGADO). Salida literal en `V2.md` § b.
  - Reales que se ven (4 CORTO): píldora «Videojuegos», rótulo «PLACER FÁCIL E INMEDIATO», tecleo (la pregunta completa
    está 0,4 s) e icono «Entrena sin música» (se va con «música» aún sonando).
  - Reales leves (2 CORTO): «SOBREESTIMULACIÓN CONSTANTE» y la última fila de la lista (se van con la última sílaba).
  - Real pero repetido (6 COLA): es el mismo fotograma, una vez por píldora.
  - **Falsos (29)**: el ANTES de «HORAS» (no miraba `etiqueta_en`; **P4**, parcheado); el CORTO del capítulo (en el límite,
    0,1 s, se lee); los **27 PEGADO**: 24 entre lista y píldoras del MISMO bloque, 1 entre sello y rótulo tras el corte y
    2 del relevo rótulo → píldoras.

## 4. Fallos de código (traza y causa en `PARCHES.md`)
- **P1** `herramientas/comparar_color.sh`: ruta temporal POSIX en Git Bash (`cygpath -m`). Mezclado en eb7f05d.
- **P2** `Graficos.tsx`: piezas motion sin `<Sequence>` → `OffthreadVideo` pedía `desde + F` absoluto → presentador
  CONGELADO en tarjeta, partida y asentamiento. Mezclado.
- **P3** `Motion.tsx` (`Base`): `blur()` de CSS a cuadro entero con el borde medio transparente. Mezclado.
- **P4** `herramientas/montaje/timing_textos.py`: la etiqueta de `m_cifra` entra en su `etiqueta_en` (falso ANTES).
  En `origin/estudio-motion-win`.
- Sin parchear: los PEGADO falsos dentro de un mismo bloque; la COLA repetida por elemento; el asentamiento sobre un
  plano a ×1,22 (§ 3).

## 5. No comprobado
- Nadie ha VISTO el vídeo reproducido ni OÍDO el audio: todo son fotogramas y medidas (sonidos en `fx.wav`, desfase 0,0 ms
  en los 12; niveles contra el RMS de la mezcla). La sincronía de labios no está medida aparte.
- Variantes que el banco no usa: `clip`, caja del rótulo, `check` de lista, lado derecho, burbuja de tecleo en dos líneas,
  `comparacion`, `diagrama`, `barras`, `titular`, `slam`, modo `gris`.
- Los emoji de los iconos salen con la fuente de Windows; en el Mac serán otros dibujos.
- Los valores de «Qué cambiar en el código» de cada DIFERENCIAS.md están calculados, no renderizados.
- Parte de los valores de referencia (sonidos, paneo, radios) sale de sus LEEME, sin volver a medir; tres tiras nuestras
  (`18b` salida, `07` salida, `03` entrada) tienen sus números medidos pero no se miraron enteras; los lado a lado de
  `07` pueden ir 1 f desfasados.
- Las tiras y DIFERENCIAS son de la v1: en la v2 cambian el sello, la puntuación de `palabras` y la escala del presentador
  dentro de los bloques (medido en `V2.md`), no las animaciones.
