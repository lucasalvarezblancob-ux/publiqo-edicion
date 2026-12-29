# Estilo MOTION (estudio): persona a cámara en plano fijo + motion graphics hechos desde cero

Capa opcional, **aislada de la base**: solo se aplica si `out/<slug>/proyecto.py` lleva `ESTILO = "motion"` (o el
`perfil.md` del creador dice `Estilo por defecto: motion`). No cambia `../../dinamicos/CONTEXTO.md`, ni `preferencias.md`,
ni otros vídeos. Lucas, 2026-12-08: «esto se usará solo para los vídeos de estudio. No hace falta que aprendas cosas para
la skill global». Los números del motor van en `motion.py`; las piezas, en `estudio/src/comun/Motion.tsx`; el paso del plan
a piezas, en `herramientas/montaje/motion_plan.py`.

**Qué es**: alguien explica algo a cámara en un plano fijo de estudio y, sobre lo que dice, entran gráficos hechos a medida:
textos cinéticos, capturas en panel, listas, cifras, iconos, tarjetas, diagramas. Los gráficos tapan al presentador, lo
encogen a una tarjeta o se le ponen al lado. Todo entra con desenfoque y sin rebote, y una cámara virtual mueve lo que no se
mueve solo.
**Estado**: analizado (21 refs de 9 canales, 2026-12-08/24, medidas a 1 fotograma en el Windows; con `motion.py` y
`Motion.tsx`), probado pieza a pieza con bruto real (banco) y **aprobado por Lucas en un vídeo completo**
(`reset-dopamina` v2, 2026-12-09; § 10). Publicado en vf1.1.

Sale de 21 fichas: Adrián Sáenz ×5, Nate Gentile ×5 (NG), camposgym ×4, Aleix Treso ×2, Arnas St, Caffeinated Blogger,
vidIQ, Yeray Artajo y Matt Penny. Los hallazgos cruzados están en `../NOTAS_motion.md` (primera pasada) y
`../../_repaso/NOTAS_motion.md` (segunda; manda si no coinciden). Las herramientas (repos de animación, de sonido y el
tutorial de Three.js) están en `../_herramientas/`. Las abreviaturas (CG, AT, AS, ARN, MP, VQ, YA, CB) son las de NOTAS
§ 0.

## 1. Tres preajustes (Lucas, 2026-12-09: «3 preajustes»; por defecto «cámara con bloques»)

Se elige uno por vídeo con `MOTION_PREAJUSTE = "camara" | "pantalla" | "explicador"` en `plan.py`. Si no se pone, va
`camara`. El preajuste decide el `modo` y el `tema` de los `BLOQUES` que no los lleven, la música y la densidad.

| | **camara** (CG ×4) — por defecto | **pantalla** (AS ×3, MP) | **explicador** (AT, VQ, YA, ARN) |
|---|---|---|---|
| Presentador a pantalla completa | 53–75 % | 10–35 % | 6–39 % |
| Junto al gráfico | casi nunca | 50–82 % (tarjeta o partida) | 19–52 % (encogido a tarjeta) |
| Cómo se aparta | **blur cut** (modo `pantalla`) | **pantalla partida**, disolución con desenfoque (modo `partida`) | **se encoge a tarjeta** en 5 f (modo `tarjeta`); ARN: **lavado a gris** (modo `gris`) |
| Lienzo (`tema`) | `oscuro` | `oscuro` (AS) o `claro` (MP) | `claro` (AT, YA) o `gris` (ARN) |
| Elemento nuevo cada | 2–3 s en bloque; bloques cada 30–80 s en el cuerpo | 3–6 s | 0,9–2,5 s |
| Cortes de escala | ×1,20–1,30 (`ESCALAS` de `motion.py`) | pocos (1,9–2,9 cortes/min) | ×1,04–1,07: `ESCALAS = [1.0, 1.06, 1.0, 1.05]` en `plan.py` |
| Música | solo bajo los bloques | continua y baja | solo en el gancho |
| SFX | whoosh en ≈40 % de las entradas de bloque | casi ninguno | tarjetas de capítulo, sellos, cascadas (≈3/min) |

Lo que no cambia entre preajustes es la forma de animar (§ 2), la sincronía con la voz (§ 2.4) y lo que suena (§ 6).

## 2. Cómo se anima (las reglas que comparten las refs)

**Medido a 1 fotograma sobre los originales** (14 tiras, 2026-12-09: `../_analisis/tiras_motion/<efecto>/LEEME.md`, con
la tabla de cada curva; las imágenes de las tiras pesan 29 MB y se quedan en la rama `estudio-motion-tiras`). Las tiras corrigen a las fichas, que medían a ojo: casi todas las entradas eran más largas, sin
escala y con menos desenfoque de lo apuntado. Si un número de aquí y el de una ficha no coinciden, vale el de la tira.

1. **Entrada de un texto = ≈6 f exponenciales, sin escala y sin rebote.** Lo que falta se multiplica ×0,55 en cada
   fotograma: opacidad 0,46 → 1, desenfoque 4–8 px → 0 y **sube ≈10 px** (18 la cifra). **Se ve desde su primer fotograma**, con
   todo el desenfoque y toda la subida (con opacidad 0 en el primero, todo iba 1 f tarde y a la mitad: banco 2026-12-09).
   `Motion.tsx` → `entrada()`.
   Excepciones medidas: la palabra a palabra entra ya **opaca** (solo desenfoque 6 px, ×1,05 y 15 px desde el margen, 3
   f); la captura, con un **fundido lineal de 10 f** sin desenfoque; la fila de lista **sin huecos** sube 0,75 de su
   alto con desenfoque 25 → 0 y tarda ≈26 f; **con huecos** (lo de serie) no se mueve: se llena en 8 f.
2. **Rebote solo en iconos y sellos.** El icono crece lineal al 100 % en 8 f, se pasa un 4,6 %, rebota al −1,4 % y queda
   quieto a los ≈27 f. Nunca en texto ni en paneles.
3. **Salida = 6 f de opacidad lineal** con el texto desenfocándose (→ 10 px), sin moverse. **O la pieza se va con el
   corte**, que es lo más frecuente: dentro de un bloque que vuelve por corte, la pieza dura hasta el corte (`sin_salida`,
   lo pone `motion_plan.py`).
4. **Dos relojes: el corte o el bloque entra con la frase** (≤ 10 f de su primera palabra) **y cada pieza, en su
   palabra.** Los retardos no son fijos: el «stagger» lo marca la voz.
   - palabra a palabra: cada palabra **3 f antes** de sonar (mediana; 2–6 f);
   - rótulos: el nivel pequeño al empezar la frase y la palabra clave **en su palabra** (`"texto_en": ancla`);
   - listas: con los huecos puestos, 0,2 s antes; sin huecos, de −0,4 a −1,1 s (`motion_plan.py`: 0,9 s);
   - cifras: **el último dígito sale cuando se dice el número** (3 f después de empezar a decirlo; `MOTION_CIFRA`). Para
     eso la pieza entra antes que su ancla, o espera en el 0 unos 10 f y cuenta más despacio. Si entra con el corte de
     su bloque y no hay sitio, cuenta en lo que quede (mínimo 12 f);
   - iconos: en su palabra (`en`); título de capítulo: 8 f después de su número, sin esperar a que se diga (`titulo_en`
     en segundos, si hay que retrasarlo a propósito).
5. **Se mueve con el verbo y luego se para 1–3 s**, para que se lea; quieto del todo no: las capturas derivan ≈0,45 %/s
   (`deriva`), y la cámara virtual se acerca a la zona que se nombra en **28 f ease-in-out cúbico** (×1 → ×1,79 en el
   ejemplo; `zooms` de la captura). Al presentador se le acerca un 0,6 %/s (`CREEP`; en las refs, 13 de 21 van
   quietas y el resto casi siempre a 0,1–1 %/s) y vuelve en cada corte. Hasta el 2026-12-28 era el doble, como en
   `reset-dopamina` v2: `CREEP = 0.012` en `ajustes.py` o `plan.py` lo devuelve. El aire que se deja
   tras una frase (`V` pegado a su plano) **continúa ese plano**, sin corte a ×1 (`V_CONTINUA` en `motion.py`; si no, un
   bote de 12–15 f).
6. **Un acento sobre neutro.** La palabra clave en el acento (el de la marca del creador) y lo demás en blanco, negro o
   gris. En una lista, el acento es para lo que sí; lo que no va en neutro y apagado (`signo`). Sin rojo. En la lista
   medida lo ya dicho NO se atenúa (`"atenuar": 0.4` lo baja, como en otras refs).
7. **Letra: grotesca de 600–800 con tracking negativo** (−1 a −5 %) para el texto; condensada para titulares (Anton en CG).
   En Motion.tsx, `F_TXT` (textos) y `F_ANCHA` (titulares) de la marca del creador.
8. **Cajas: radio 10–40 px y o sombra suave o borde de 1 px, nunca las dos cosas** (temas de `Motion.tsx`).
9. **La densidad cae después del gancho.** En el primer minuto, un elemento cada 0,7–1,5 s; en el cuerpo, cada 3–15 s
   (MP), o bloques cada 30 s (CG-4anos). Igual con los SFX: casi todos en el gancho.
10. **Tamaños** (% del alto; medidos en las tiras): palabra a palabra 5,3 la línea pequeña y 8,9 la palabra clave (×1,87
    en mayúsculas condensadas; ×2,2 en minúsculas); rótulo 4,4 y 9,3 (10,5 con la letra condensada); dígitos de la cifra
    ≈21; capítulo: número 23,5, etiqueta 3,7 y el título del **62 % del ancho**, entre 13 y 34 % del alto
    (`MOTION_CAPITULO`; `"medido"`: 14, 3,7 y 8, tira 17); burbuja de tecleo 7,6; disco de icono ≈20,5; captura en panel
    81,5; tarjeta de clip vertical 88,9; resaltador 1,04 em del texto; palabra gigante 9–23; píldora CTA 6,5–13. **Nada
    que haya que leer, por debajo del 3 %** (alto de mayúscula: 32 px a 1080p; `MOTION_LETRA_MIN`): sobretítulos,
    píldoras, pies de icono, CTA, etiquetas. Lo hace el código. Si no cabe, sale lo más grande que quepa y paso3 dice
    `AVISO LETRA`: se arregla con menos palabras, menos cosas o más zona. `"letra_min": 0` en una pieza lo quita.

## 3. El presentador y los bloques (`BLOQUES` en plan.py)

Un **bloque** es un tramo en que el gráfico manda y el presentador se aparta. Mientras dura, el presentador sale del
**montaje limpio** (`paso4_render.py` lo saca solo antes de las capas: `trabajo/limpio/tNNN.mp4`) y Remotion lo mueve.

```python
BLOQUES = [(("IMG_0001", "la clave es la proteína", 0), 6.5),                       # modo y tema del preajuste
           (("IMG_0001", "fíjate en esta web", 0), 9, {"modo": "partida", "lado": "der", "tema": "claro"})]
```

| Modo | Qué hace (medido) |
|---|---|
| `pantalla` | **Blur cut** (CG, tiras 01 y 31), igual en los dos sentidos: **6 f** de desenfoque del plano que se va (0 → 10 px, acelerando) + **corte seco** + enfoque del que entra: el gráfico, 16 px → 0 en **10 f** (lo que queda ×0,68 por fotograma); el presentador en la vuelta, 20 px → 0 más despacio (×0,75 por fotograma: a +8 f aún quedan 2 px). Sin fundido, sin escala. El gráfico entra desenfocado con el corte, **el cuadro entero** (lienzo y piezas), y se desenfoca antes del corte de vuelta. La vuelta lleva el **asentamiento**: desde el corte, el presentador va de ×1,245 a ×1 en **76 f** (90 % en 40 f, sin pasarse), con el punto fijo en la **línea del pelo** (centro de la cara − 0,61 × su ancho) y sobre un plano a ×1,0 (el montaje no cambia de escala mientras dura); `"asienta": False` lo quita (CG lo usa en una de cada dos o tres vueltas). Golpe grave + whoosh en ≈40 % de las entradas, **3 f después del corte**; la vuelta, muda (`"whoosh": True/False`). **Ningún corte del montaje en los 6 f anteriores al corte del bloque** (paso3 avisa: el bloque se cuelga del principio de la frase o de una palabra posterior). |
| `tarjeta` | El presentador **se encoge a una tarjeta** (AT M01, tira 18): **13 f** ease-out expo (el 92 % en 5 f). Se cierra una máscara y el plano se desliza para dejar la cara centrada; mientras se cierra, el plano se acerca ×1,15 y sube hasta dejar 134 px (a 1080p) de aire sobre la cabeza: así la cara ocupa lo que en la referencia (a ×1 quedaba baja y pequeña, con un cuarto de la tarjeta vacío por arriba: banco y `reset-dopamina`, 2026-12-09; `"acerca": 1` en el bloque lo quita, otro número lo cambia). Sin desenfoque, sin sombra y sin borde; radio ≈30 px. De serie, tarjeta alta a la izquierda (32 % del ancho, 93 % del alto; `"lado": "der"` la pasa al otro lado, `caja` [x0, y0, x1, y1] la cambia: si es más baja que el plano, el vídeo se reduce lo justo). El gráfico entra **a la vez, por detrás** de la tarjeta. **La vuelta es un corte seco** (`"vuelta": "crece"` → crece en 10 f ease-in-out, como AT-nichos, con la zona gráfica ya apagada, igual que en `partida`). Whoosh suave con el pico en el corte. |
| `partida` | **Pantalla partida** (AS A23, tira 18b): todo se mueve **a la vez** con una sola ease-in-out cúbica de **31 f**. El presentador **se desliza** a su tarjeta, siempre opaco y nítido (nunca se disuelve ni se desenfoca), y pasa **por encima** de lo que aparece. Tarjetas del 80 % del alto, hueco del 4 %, radio ≈18 px y filo de 1 px. Empieza 0,4 s antes del ancla y vuelve igual. Sin sonido. **Reparto de serie, el medido: presentador 55 % del ancho y tarjeta gráfica 25 %** (estrecha: un clip vertical, iconos, una cifra); `"reparto": "mitad"` deja 38 % al gráfico para lo ancho (lista, captura), y `caja` lo fija a mano. La zona gráfica es una **tarjeta** (mismo radio y filo; `"panel": False` la quita; con captura, clip o comparación no se dibuja). **Nada nace mientras el presentador aún le pasa por encima** (la primera pieza espera ≈22 f) y a la vuelta **la zona gráfica se apaga en 7 f** (piezas y panel, opacidad y desenfoque) y acaba justo cuando su tarjeta la va a pisar: él nunca crece por encima de algo encendido (`MOTION_TRANS["vacia"]`; 0 = las tapa). `"vuelta": "corte"` vuelve en seco, con las piezas puestas hasta el corte. |
| `gris` | **Lavado a gris** (ARN): el presentador se funde al gris del tablero en 8–10 f y los gráficos van encima. Sin `tema`, usa el tablero `gris`. |

- Las piezas de `MOTION` que caen dentro de un bloque toman su `tema` y su **zona libre** (la pantalla entera, o lo que
  deja la tarjeta). Si una pieza sigue después del final del bloque, se recorta y paso3 avisa. Una pieza que llega al
  final de su bloque **se va con él**: con el corte, sin fundido propio; si él crece o vuelve deslizándose, apagándose
  justo antes de que la pise. Lo último que entra tiene que verse al menos 1 s antes de apagarse: paso3 avisa si no
  llega.
- **Un bloque pegado a la vuelta de un bloque `pantalla`** (menos de 16 f después): el presentador entra desenfocado, como
  en cualquier vuelta, y enfoca mientras se encoge o se desliza (antes entraba nítido de golpe).
- **Sobre el presentador, las piezas van con los cortes del montaje**: si hay un corte hasta 0,4 s antes de su final, se
  van con ese corte, sin fundido (paso3 lo hace solo). El rótulo se queda a ≥ 148 px de la oreja: paso3 limita su ancho
  y avisa si la palabra clave no cabe (otra más corta o partida con «|»). Las píldoras no bajan del 72 % del alto (las
  manos). Para llegar al 3 % **crece la letra dentro de la píldora**, no la píldora, y sobre el presentador nunca sale
  una fila más.
- **Fuera de los bloques** las piezas van **sobre el presentador**: texto blanco con sombra, al lado contrario de la cara.
  El lado automático solo mira la cara: si ese lado tiene un fondo claro o recargado (una ventana), `MOTION_LADO = "izq"`
  (o `"der"`) en `plan.py` lo fija para todo el vídeo. Con el plano fijo basta mirarlo una vez con `ver.py`.
- **En tarjeta y en pantalla partida el montaje se queda a ×1,0**: sin cortes de escala ni deriva mientras el presentador
  está en su caja (dentro de ella un corte de escala es un salto de tamaño; en las refs va a ×1). Lo hace `paso3_plan.py`
  solo; el plano que pisa el principio del bloque también va entero a ×1,0.
- **Palabra a palabra sin la puntuación de la transcripción**: fuera el punto y la coma finales; la palabra clave, sin
  ningún signo.
- **Comprobar antes de renderizar**: `timing_textos.py` conoce las piezas motion (cada rótulo, fila, icono o título desde
  su fotograma); `paso4_render.py limpio` saca solo el montaje limpio de los bloques, para mirar con `ver.py` antes de
  las capas. Si cambia el EDL o el plan, `rehacer.py` borra también el limpio de los tramos que cambian.
- El presentador a pantalla completa nunca pasa más de lo que marca el preajuste sin que entre algo (mediana de las
  refs: ≈27 s; CG llega a 70–80 s en el cuerpo, AT a 4,5 s). **Vuelve a cuadro entero para preguntar, opinar, poner un
  «pero» o vender**, entre pasos y nunca a mitad de uno.
- Cortes de escala, `FUERTES` y `ENTRADAS` siguen funcionando como en la base, con los números de `motion.py`.

**Correcciones de Lucas al primer vídeo (`reset-dopamina`, 2026-12-09):**

- 2026-12-09 — Un bloque largo en el que sigue hablando lleva **su cara en pantalla junto al gráfico** (`tarjeta` o `partida`), no pantalla completa. La pantalla completa sin él es para golpes cortos (título, capítulo, una captura, una cifra); `paso3_plan.py` avisa si un bloque `pantalla` pasa de 8 s (`"sin_cara": True` si es a propósito). Por qué: «en el minuto sobre el 1.32 que digo durante 24 horas fuera TikTok, etcétera, que salga mi cara también, aparte de las animaciones y los gráficos». Por qué falló: la lista se montó como bloque `pantalla` de 13,8 s porque el preajuste «cámara» pone ese modo de serie y nadie miró cuánto duraba. (vídeo: reset-dopamina)
- 2026-12-09 — **La cámara no tiembla.** La deriva lenta del presentador (`CREEP`) va con `ZOOM_FINO` (zoom con precisión de subpíxel alrededor de la cara). Por qué: «durante todo el vídeo la cámara tiembla […] no tiene que temblar la cámara». Por qué falló: la deriva se hizo con el zoom animado de la base (tamaño de 2 en 2 px y recorte en px enteros), pensado para zooms rápidos; a +1,2 %/s el ancho, el alto y la posición saltaban en fotogramas distintos (medido: saltos de 0 a 2,6 px por fotograma donde tocaban 0,03–0,4; con `ZOOM_FINO`, desvío ≤ 0,08 px). Se dio por bueno mirando fotogramas sueltos, donde un temblor no se ve: **todo movimiento lento se mide entre fotogramas seguidos** (desplazamiento por fotograma) antes de darlo por bueno. (vídeo: reset-dopamina)
- 2026-12-09 — **Los logos de marca van a color**, el logo oficial (TikTok, Instagram, YouTube…), nunca teñidos de blanco ni del acento; si el logo es oscuro, sobre disco blanco (`"fondo": "#fff"`). Los iconos genéricos de línea sí van en el acento. Por qué: «cuando pones los logos de TikTok, Instagram y tal, que sean a color como los logos normales, no en blanco y negro». Por qué falló: se usó una colección de logos de un solo trazo (Simple Icons) pintada de blanco para que casara con el lienzo. (vídeo: reset-dopamina)

## 4. Lienzo, color y letra

- **Temas** (`tema` en el bloque o la pieza):
  - `oscuro`: CG y AS. Casi negro con un brillo radial del acento y grano.
  - `claro`: MP, AT y YA. #FBFAFD con rejilla de 48 px, tarjetas blancas con sombra lila suave y sin borde.
  - `gris`: ARN. Tablero gris cálido con viñeta y grano.

  `tema_extra` cambia cualquier color de un tema para un vídeo.
- **El acento es el de la marca del creador** (`marca.json`), nunca el de la referencia. Para Lucas, #E6EC52, Anton para
  titulares y Montserrat 800 para textos, sin rosa. El azul de CG, el rojo de AT y el morado de MP son de ellos: no se copian.
- Las letras de las refs que no son libres (SF Pro, Druk, Pricedown) no se usan: Inter Tight, Anton o la del creador.

## 5. Las piezas (`MOTION` en plan.py → `Motion.tsx`)

`MOTION = [(ancla, segundos, "tipo", {datos})]`. Dentro de los datos, un tiempo es un número (segundos desde que entra la
pieza) o un **ancla** (esa palabra). `"antes": s` adelanta la entrada; `"mudo": True` la deja sin sonido. Número del
catálogo de NOTAS § 4 entre paréntesis. **Imprescindibles** (salen en casi todas las refs) en negrita.

| Tipo | Para qué | Datos principales |
|---|---|---|
| **`palabras`** (4) | la frase que se dice, palabra a palabra, en un bloque junto a la cabeza; la palabra clave, en su línea y al 8,9 % del alto (tira 04); la pieza empieza 3 f antes de la primera palabra para que también haga su entrada | el ancla ES la frase (sus palabras son el texto); `clave` (palabras grandes en el acento), `lado`, `y`, `tam`, `por_linea`, `adelanto` (3 f); `centro: True` → una línea centrada abajo, como un subtítulo; `resalte: "marcador"` |
| **`rotulo`** (8) | palabra clave junto a la cabeza, en dos niveles (tira 08) | `arriba` (el principio de la frase, pequeño), `texto` (la palabra clave, «\|» parte línea), `texto_en` (ancla de la palabra clave), `caja`: ninguna, oscura, clara (la de la ref: blanca, crece 4 f al llegar la palabra clave) o vidrio; `lado`, `y`, `acento`, `ancho` |
| **`lista`** (11) | todas las filas en su sitio desde el primer fotograma, vacías (contorno, casilla o número y una barra donde irá el texto, en gris), y cada una se llena en su palabra **sin que nada se mueva** (`MOTION_LISTA_HUECOS`). `"huecos": False` si la gracia es no saber cuántas vienen: ahí sube fila a fila y el bloque se recentra (tira 11) | `filas` (texto, o `{"txt", "logos": [{"img", "en"}]}`: **los logos de lo que se nombra van dentro de su fila**, a la derecha y a color, cada uno en su palabra; sin `en`, con su fila; la fila más larga, con sus logos, manda en el ancho de todas y no se parte: se mira con `ver.py`), `en` (un ancla por fila: entra 0,2 s antes, o 0,9 sin huecos), `huecos`, `forma`: `capsula` (de serie sobre el lienzo: cápsula con casilla y texto tecleado, como la ref) o `texto` (de serie sobre el presentador), `check`, `signo`, `numeros`, `titulo`, `atenuar` (0,4), `tecleado: False`. **Lo que se quita, falla o no vale nunca lleva ✓: `"signo": "no"`**, en la pieza o en una fila (`{"txt": "Móvil en la cama", "signo": "no"}`), pone una ✕ en la tinta del tema y, cuando la fila ya está escrita, la apaga al 58 %. En una lista mezclada, las demás filas siguen con su ✓. Los logos de la fila no se apagan |
| **`cifra`** (15) | cuenta hasta la cifra en 24 f con ease-out expo y **llega a ella cuando se dice** (§ 2.4); la unidad, 9 f después (tira 15) | `hasta`, `desde`, `prefijo`, `sufijo`, `dec`, `etiqueta`, `arriba`, `dur_f`, `etiqueta_en`, `llega_en` (ancla: cuándo se dice el número, si la voz lo trae con letras), `llega: False` (cuenta desde su ancla); con € o $, caja registradora en el último dígito. El ancla es la palabra del número, o una de hasta 3 s antes: más lejos, o si la voz dice «mil» y no «1.000», paso3 avisa y se arregla con `llega_en`. Un número tras una pausa sale antes de tiempo: se escribe en `NUMEROS` de `proyecto.py` (`{"24": "veinticuatro"}`) y se repite el paso 1 |
| **`captura`** (3+2+7+16) | captura real en panel (fundido de 10 f) con cámara virtual, zoom a la zona en 28 f y resaltes (tiras 03 y 07) | `img` (en `estudio/public/`), `marco`: panel o navegador (el de móvil no está hecho); `url`, `alto`, `zooms` [[t, [x0,y0,x1,y1] o None]] (la zona llena el panel; `aire` < 1 deja margen), `marcas` [[t, caja, "marcador"/"recuadro"/"foco"/"flecha"]], `deriva` |
| **`clip`** (6) | vídeo vertical u horizontal en tarjeta (88,9 % del alto, sin borde ni sombra) sobre su propio fondo muy desenfocado y oscurecido (tira 06); sin entrada propia: va en un bloque `pantalla`. O PiP (ARN) | `src` (en `estudio/public/`), `pip`, `alto`, `desde` |
| **`iconos`** (9) | discos con icono que nacen de un punto, cada uno en su palabra, y la fila se recentra (tira 09; aquí sí rebota). **Pie de una o dos palabras cortas** («Sin enfoque», no «Te quita enfoque»): en una pantalla partida con tres iconos, una frase no llega al 3 % | `iconos` [{img o emoji, txt}], `en`, `tam` (de serie, el mayor que cabe en su zona, hasta 20,5 %), `rebote` (0 = blur-in), `forma`: disco o baldosa; `baldosa: False`, `pops`; logos de marca **a color**: `fondo` (color del disco) y `ocupa` (parte del disco que llena la imagen), por icono o en la pieza; `"signo": "no"`, por icono o en la pieza: una ✕ lo cruza a los 12 f y el disco se apaga, sin perder su color |
| **`tecleo`** (10) | burbuja de chat que crece mientras se escribe a 22,2 car./s, con cursor fijo (tira 10); con `ancho`, campo de prompt con botón | `texto`, `cps`, `empieza`, `x`, `y`, `ancho`, `mono`, `boton`, `caja` |
| **`capitulo`** (17) | número, etiqueta y título apilados y **centrados, llenando el cuadro** (`MOTION_CAPITULO`), sobre el lienzo, que hace un paneo; **con rejilla** (tema claro) el número llega 27 f después del corte, mientras panea, como en la tira 17; **sin rejilla** (oscuro, gris) el paneo no se ve y esos 27 f eran 0,9 s de pantalla vacía: el número llega a los 4 f del corte, con el golpe (`reset-dopamina`, 2026-12-09). El conjunto se acerca un 1 %/s hasta el corte de salida, sin irse del centro. `"lleno": False` en la pieza vuelve al tamaño de la tira 17: solo si al lado va algo que llene | `n`, `arriba` (etiqueta), `titulo` (corto: va en una línea si cabe; a partir de unas 22 letras con Anton, en dos, y el «\|» dice por dónde partirlo), `lleno`, `titulo_en` (en segundos), `de` (puntos n de total), `num_en`, `linea`, `sal`, `deriva: False`, `tam` y `tam_titulo` (mandan sobre el ajuste automático). Otra pieza arriba o abajo a la vez necesita su `"zona"`: el capítulo encoge para dejarle sitio (sin ella, paso3 avisa). Solo llena dentro de un bloque; sobre el presentador, como la tira 17 |
| `slam` (33) | palabra o cifra gigante sola (sin tira: números de la ficha) | `texto`, `tam`, `s0` |
| `sello` (34) | veredicto girado que cae; sobre una captura o un lienzo claro lleva relleno oscuro (el acento claro no se lee ahí) | `texto`, `color`, `giro`, `x`, `y`, `relleno` |
| `pildoras` (14) | chips de etiqueta o estado | `pildoras`, `en`, `activa` |
| `cta` (25) | «enlace en la descripción», abajo al centro; píldora del 10 % del alto, con la letra al 3 %. En una línea caben unas 60 letras | `texto`, `tam` |
| `comparacion` (24) | A vs B; la ganadora con el acento | `a`/`b` {titulo, valor, nota}, `gana`, `gana_en` |
| `diagrama` (13) | cajas en cadena. **Cada raya nace con la caja a la que llega, nunca antes** (`MOTION_DIAGRAMA_PISTA`). Lo que hay va siempre centrado: antes de cada caja nueva el grupo se aparta y encoge en 23 f para hacerle sitio, y la caja entra en su palabra (al revés que la `lista`, que anuncia cuántas vienen y no se mueve). Si abre el bloque, la primera ya está puesta en el corte. En fila si la letra llega al 3 % del alto; si no (`tarjeta`, `partida`, cinco cajas o más), en columna. `"pista": True` en la pieza vuelve a lo de antes | `nodos` (de 2 a 4, de una a cuatro palabras cada uno), `en`, `pista` |
| `barras` (19) | barras que se llenan | `barras` [{txt, valor, etiqueta}], `en` |
| `titular` (36) | título de escena con sobretítulo | `texto`, `arriba`, `clave` |
| `3d` (20) | escena 3D: paneles de vidrio con un gráfico que se dibuja (ondas, línea, anillo, barra) y una cifra que cuenta; la cámara llega a cada panel EN su palabra con un latigazo de 9 f (whoosh); cierre opcional alejándose a un plano general con título, y confeti. Va **sobre el lienzo del bloque** (transparente, con las tarjetas y colores de su tema: cristal ahumado y líneas del acento que brillan en el oscuro; tarjetas blancas con sombra suave y líneas en tinta en el claro y el gris), dentro de un bloque `tarjeta` (él sigue en su tarjeta y la escena se encaja en la zona libre) o `pantalla`; fuera de bloque lleva su propio lienzo y avisa, igual que con más de 8 s sin su cara | `escenas` [{etiqueta, titulo, cifra (número o texto), unidad, decimales, grafico, valor (0–1, lo que se llena)}], `en` (un ancla por escena desde la segunda), `cierre` {titulo, sub, pildora}, `cierre_en`, `confeti`, `confeti_en`, `sin_cara`; `fondo: "escena"` → el fondo de la demo (opaco, cúpula de color con orbes y esferas de vidrio) |

Lo que no está en la tabla (rejilla de miniaturas, ecuación, pixel art, máscaras, whips, morph) se hace como gráfico
propio del vídeo (`PROPIOS`), con las mismas reglas de § 2. Cantera: video-shotcraft (transiciones) y el registry de
HyperFrames (`../_herramientas/repos_animacion.md`). Antes de escribir un componente nuevo, la skill
`remotion-best-practices`.

**3D** (tipo 20: objeto o escena protagonista, tarjetas de vidrio «premium»): pieza **`3d`** de la tabla, hecha
**con Remotion + `@remotion/three`** (decisión de Lucas, 2026-12-09, tras ver una demo de 15 s de cada vía; la de
Three.js suelto con Playwright queda descartada). Por qué: es una pieza más del estudio (mismo flujo de capas), renderiza
3 veces más rápido (0,10 s por fotograma a 1080p con `--gl=angle`, por GPU) y los textos van en HTML, nítidos. Código en
`estudio/src/comun/motion3d/` (`escena.ts`: todo lo que se mueve, como función del fotograma; `Mundo.tsx`: lo 3D y el
posproceso; `Pieza3D.tsx`: títulos, cifras y cierre), sacado de la demo de `../_herramientas/demo_3d_remotion_three/`
(léela antes de tocarla): posproceso propio con el `EffectComposer` de three y sin `useFrame` (el de
`@react-three/postprocessing` saca en negro el primer fotograma) y la cámara como función pura del fotograma, que también
coloca las cifras HTML sobre los paneles. Pulido al darla de alta (2026-12-09): el desenfoque de los latigazos con 32
muestras y tramado (con 12 se veían escalones), el primer panel y el primer título ya entrando en el fotograma 0 (en la
demo salía vacío), el fondo sin el naranja que con el violeta daba granate (nada de rosa) y los títulos medidos con la
letra real del creador para que quepan (con una estimación por letras, «IRONMAN 70.3» se salía del cuadro). La GPU la
pide sola: `paso4_render.py` y `ver.py` pasan `--gl=angle` en los rangos con `3d` (en Windows, siempre). En el Mac de
Lucas no hizo falta fijar el navegador (`Config.setBrowserExecutable`) como en la demo: con el `chrome-headless-shell` de
Remotion 4.0.539 renderiza bien. **Fondo** (Lucas, 2026-12-09, al ver la pieza: «lo único que no me gusta es el fondo con las gotas… si te has fijado en
los otros vídeos, no ponen fondos así»): de serie la escena es transparente y se ve el lienzo del bloque, como el resto
de piezas; nada de cúpula de color, orbes ni esferas flotando. Por qué se coló: se copió la demo entera, que era una
pieza suelta con su propio decorado, sin mirar que en las referencias el 3D va sobre el mismo fondo que el resto del
vídeo. Con transparencia, el tone mapping y el sRGB van en el pase final sobre el color sin premultiplicar (hechos antes,
la sombra de las tarjetas salía como un halo violeta), sin aberración cromática (filo rosa en los bordes) y, en los temas
claros, sin bloom. La receta de escena sigue en
`../_herramientas/tutorial_threejs.md`.

## 6. Sonido (Lucas, 2026-12-09: «como las referencias»)

**La mayoría de las piezas no suenan.** La mediana es ≈1,7 SFX/min y casi todo cae en el gancho y en las transiciones. La
receta de la skill de sonido (≈20/min) **no** vale aquí: de ella vale la tabla de qué evento lleva qué efecto, no la
densidad. `motion_plan.py` pone esto solo, en `"sons"`, con el sonido de serie más parecido:

| Evento | Efecto (`estudio/public/sonidos/`) | Cuándo |
|---|---|---|
| Entrada de bloque `pantalla` | whoosh-short 0,42 + impact-bass-1 0,23 | ≈40 % de los bloques: el whoosh en el corte y el golpe grave 3 f después (tira 01). La vuelta, muda |
| Encogido a tarjeta | whoosh-short 0,16 | sube 5 f antes y tiene el pico en el corte (tira 18) |
| Pantalla partida, lavado a gris | **nada** | — (tira 18b) |
| Capítulo | whoosh-short 0,26 + golpe-videojuego 0,14 recortado a 3 f | whoosh con el pico en el corte (empieza 3 f antes); el golpe, **seco** (no una campana), **5 f antes** del número (corte + 22 f; tira 17); otro whoosh en el corte de salida |
| Sello | whoosh-short 0,22 + impact-bass-1 0,34 | el impacto al caer (3 f) |
| Slam | impact-bass-2 0,28 | al llegar |
| Iconos en cascada (y listas con `pops`) | pop 0,10 por ítem | en cada uno |
| Tecleo | typing 0,20 | empieza 2 f antes de la primera letra y dura lo que se escribe (tira 10) |
| Cifra de dinero | caja-registradora 0,22 | al acabar de contar (24 f) |
| Palabra a palabra, rótulo, píldora, zoom, deriva, corte de escala, resaltado, captura | **nada** | — |

Sin confirmar en las tiras (se oyen flojos o tapados por la voz; van como en las fichas): los pops de los iconos, el tic del
contador y el final del tecleo.

Si un vídeo se pasa de ≈3/min fuera del gancho, se quitan (`"mudo": True` o `"whoosh": False`). `"sons"` a mano manda:
`[[archivo, ganancia, fotograma desde su entrada, duración?]]`.

## 7. Música

Voz − música de 8 a 26 dB, mediana ≈18,7. El estilo pide de 15 a 18 (`MUSICA_OBJETIVO` en `motion.py`; el vídeo
aprobado, 16,6) y `paso6_musica.py` lo ajusta solo. Por preajuste, con `VENTANAS`:
- **camara**: solo bajo los bloques gráficos, 10–17 dB bajo la voz (CG). Ventanas = los bloques, sin `BASE` a mano.
- **pantalla**: continua y baja, 17–26 dB (AS), con huecos en los cambios de bloque. En el `plan.py`, `MUSICA_OBJETIVO =
  (-17, -26)`: si no, la sube a 15–18.
- **explicador**: solo en el gancho, 7–10 dB bajo la voz (AT); el cuerpo, seco. También vale una cama continua a ≈20 dB
  (ARN) o sin música (CB) si el creador lo prefiere. Lo de antes de la marca `cuerpo` no entra en esa medida: ahí no
  hace falta tocar el objetivo.

- 2026-12-28 — **En los tres, la música se calla una vez por vídeo, 2–6 s, en la frase más difícil o más importante**, aunque
  haya un gráfico, y vuelve en la palabra que la resuelve (12 de 21 refs; allí, de 2 a 20 s). No en un dato cualquiera. Se
  pide con `HUECOS_MUSICA = [(ancla de esa palabra, segundos)]`: calla los segundos de antes y vuelve en el corte siguiente; para
  que vuelva clavada en la palabra, se parte la ventana en `VENTANAS`. (Decidido por Claude con permiso de Lucas.)

## 8. Método: el guion gráfico

Antes del `plan.py`, con el EDL ya cerrado, se escribe `out/<slug>/guion_grafico.md`: **una línea por frase** de la
transcripción del montaje, con qué pieza le toca (o «presentador»).
1. **Qué pide cada frase**:
   - una cifra → `cifra`;
   - una enumeración → `lista`, o `capitulo` si estructura el vídeo; si son cosas que se quitan («fuera…», «nada de…»,
     «deja de…»), con `"signo": "no"`;
   - una web, app o herramienta que se nombra → `captura` con zoom a lo que se dice (la captura se hace o se pide al creador);
   - un concepto clave → `rotulo` o `palabras`;
   - un proceso → `diagrama`;
   - dos opciones → `comparacion`;
   - un veredicto → `sello` o `slam`;
   - algo que se ve mejor que se explica → `clip`.

   Nada inventado, y **sin escribir la frase entera**: la pieza nombra, cuenta o dice en qué estado está algo. Las
   palabras tal cual, solo las que lo merecen (`palabras`).
2. **Densidad por preajuste** (§ 1). En el gancho, el doble; en el cuerpo, se deja respirar al presentador.
3. **Bloques**: las piezas que necesitan la pantalla entera o un panel (captura, lista larga, diagrama, comparación) van
   dentro de un `BLOQUE`. Las cortas (rótulo, palabras, cifra, píldora) van sobre el presentador.
4. **Una idea a la vez, con un solo acento encendido.** Mientras dura la idea, algo se queda en pantalla y lo siguiente
   sale de ahí o entra al lado (`zona` a mano; dos piezas nunca comparten zona a la vez). Una pieza dura **hasta el
   fotograma en que entra la siguiente**: ni un hueco a propósito (`AVISO LIENZO`). El lienzo solo se vacía al cambiar
   de idea; lo que se va, con blur-fade.
5. Se enseña el guion gráfico a quien edita si es el primer vídeo motion del creador.
6. **Explicar un mecanismo** (NG): **un objeto por tema que vuelve como se quedó** y al que le pasa una sola cosa nueva.
   Orden: el objeto o la vara de medir, ya puestos en el corte → la meta, vacía o en gris → lo que entra, cada cosa en
   su palabra → la línea que los une → el nombre técnico, cuando ya se ha entendido → 1–3 s quieto. Lo que ya no toca
   baja al 20–50 % de luz; no se quita. Cada fase, con su ancla. Detrás, la prueba real (captura o clip). Va en
   `tarjeta` o `partida`, con su cara al lado, no a pantalla completa como en la ref. Hoy se monta con `diagrama`,
   `iconos` y `PROPIOS`.

**Comprobar antes de renderizar** (además de lo de siempre):
- `ver.py` en cada bloque: el fotograma en que entra, el del medio y el de la vuelta. Que nada tape la cara cuando la pieza
  va sobre el presentador, que la tarjeta del presentador enseñe la cara y que todo se lea.
- `remotion still` de cada tipo nuevo, sobre gris y sobre blanco, a tamaño real (banco de pruebas de SKILL.md).
- Los sonidos, en `trabajo/fx.wav`: cada uno en su fotograma.
- **Que ningún lienzo se quede casi vacío.** `paso3_plan.py` dice `AVISO LIENZO` si un bloque pasa más de 1 s con solo
  un título, más de 6 s sin nada nuevo, o se queda sin nada: entre dos piezas, o más de 10 fotogramas al entrar o al
  salir. Después, `ver.py --lienzo` (≈1 min, sin renderizar) pinta los gráficos en pequeño y avisa de lo que está puesto
  pero es pequeño: menos del 10 % del lienzo ocupado durante más de 1,5 s. Se arregla, en este orden: agrandar lo que
  hay, adelantar lo que viene, empezar el bloque más tarde (él sigue a pantalla completa) o acortarlo. Si es a
  propósito, `"vacio_ok": True` en el bloque.

## 9. Qué NO se hereda de la base dinámica

- Rótulos con flecha (`TRK`), golpes amarillos (`GOLPES`), datos junto a la cara (`DATOS`) y subtítulos (`SUBS`): aquí
  se usan las piezas de § 5. `palabras` las sustituye: no hay subtítulos completos, solo las frases que lo merecen.
- Los ×1,45–1,65 de vlog (`motion.py` baja los cortes de escala a ×1,2–1,3) y los pops en cada texto (aquí son mudos).
- Mapas de satélite, botones de juego, destellos: solo si el vídeo lo pide.
- Insertos-chiste, apartes en blanco y negro y zooms de remate: aquí la gracia no se subraya. Es la frase tomada al pie
  de la letra en el dibujo, justo después de lo más difícil.
- Packaging: títulos, miniaturas y descripción, como en la base (los estilos no tocan el paquete de YouTube).

## 10. Lo que funciona

- 2026-12-09 — **Primer vídeo aprobado** (`reset-dopamina` v2, 3:02, preajuste `camara`): «ya lo he revisado y me parece que está bien la V2». Iba con 41 piezas de 14 tipos en 10 bloques, 24,4 cortes/min, algo en pantalla el 80 % del tiempo y como mucho 4,7 s solo a cámara; las tres correcciones de § 3 aplicadas (cámara sin temblor, su cara en los bloques largos, logos a color). (vídeo: reset-dopamina)

- 2026-12-09 — **Pieza `3d` limpia, sobre el lienzo claro o gris**: tarjetas blancas con sombra suave, líneas en tinta, título grande en tinta arriba a la izquierda y la unidad en tinta sobre franja del acento («FOCO ×2», «−3 H / 3 H AL DÍA», cierre «RESET / 7 DÍAS»). Lucas, al ver la hoja: «me gusta bastante lo limpio que has hecho». Es la dirección para el 3D: el decorado sobra, manda el lienzo del vídeo. (banco)

## 11. Por decidir

- **3D**: pieza `3d` dada de alta (§ 5), probada en el banco (fotogramas sueltos y un render por la vía de las capas); falta verla en un vídeo real y que Lucas la apruebe.
- **Presentador recortado delante del gráfico** (tipo 22; 7 de 21 refs, casi siempre en el gancho y tapando ≤ 30 %): hay
  matte con `detras.py` (rembg), sin probar en este estilo.
- **Licencias de sonido**: 9 de los sonidos de serie no tienen una licencia clara. Hay sustitutos CC0 en Openverse y
  `earshot` como verificador (`../_herramientas/repos_sonido.md`). Se cambian solo con el OK de Lucas.
- Cuánto aguanta el presentador solo en el cuerpo, en el preajuste `camara`, con los brutos de cada creador.
- **De la segunda pasada** (rojo para lo malo, menos tarjetas de capítulo, cara limpia al
  opinar, cierre): `../../_repaso/para_redactar/sintesis_motion.md`, parte C.
