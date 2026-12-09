# OBSERVACIONES — motion-banco (estilo MOTION con un presentador real, 2026-12-09)

Diseño y comportamiento, no fallos de código (esos, en PARCHES.md). Fotogramas del vídeo final
(`out/2026-12-09_motion-banco.mp4`, desde 0); px a 1920×1080. Medidas: `trabajo/medir_texto_cara.py`, `trabajo/medir_bloques.py`
(cara = caja de YuNet: de la frente a la barbilla y de pómulo a pómulo; la oreja sobresale ≈ 12 px por cada lado) y
`trabajo/medir_piezas.txt`. Hojas del final en `trabajo/final/hoja1–4.jpg`; tiras a 1 f en `trabajo/final/tiras/`.

> **Esto es la v1** (código 0854e86 + P1–P3). Con el código de eb7f05d (v2, ver `V2.md`) ya no pasan: los cortes de escala
> dentro de tarjeta y partida (A1, A2), el sello que se iba antes del corte (C3), el punto de «EXTREMO.» y «claridad.» (C4)
> y el lado forzado pieza a pieza (B1: ahora `MOTION_LADO`). Las medidas de A1–A4 de la v2 están en `V2.md` y `trabajo/v2/`;
> el asentamiento (A3) cambia: ahora va sobre un plano a ×1,22 (`V2.md` § h). Lo demás sigue igual.

## A · Lo que pidió medir el coordinador

### A1 · La cara dentro de la tarjeta (`tarjeta`, de serie: alta a la izquierda) — f 874–1016
- Caja medida: x 70–689, y 41–1041 (619×1000 px; 32,2 % del ancho y 92,6 % del alto). Radio ≈ 30 px, sin borde ni sombra.
- La cara queda CENTRADA a lo ancho: su centro, a +1, +8, +3 y −2 px del centro de la caja (f 890, 930, 975, 1010).
- En vertical, el centro de la cara cae al 37 % de la caja; la coronilla, en y ≈ 284–294 → 243–253 px de aire por arriba
  (24–25 % de la caja); bajo la barbilla quedan ≈ 516 px (pecho y manos). Se ve cara, sudadera y manos: bien.
- Tamaño: cara de 165–176 px de ancho (27–28 % de la caja) con el plano a ×1,0. El plano sigue a ×1: es máscara, no escala
  (misma cara que a pantalla completa: 164–169 px).
- **Los cortes de escala del montaje siguen dentro de la tarjeta**: en f 946 el plano salta a ×1,2 (cara 190 px, 31 % de la
  caja; el aire sobre la cabeza baja a 217 px) y en f 991 vuelve a ×1,0. Dentro de una tarjeta el salto se lee como un
  tirón, no como un corte. Propuesta: sin cortes de escala (ni CREEP) mientras dura un bloque `tarjeta` o `partida`.

### A2 · La cara dentro de la pantalla partida (`partida`) — f 2035–2286
- Caja usada (a mano, ver B6): x 1267–1772, y 108–972 (505×864 px). Filo claro de 1 px, radio ≈ 18 px.
- El vídeo baja a ×0,864 (la caja es más baja que el plano). Cara centrada a lo ancho: −0, +2, −10 y +6 px del centro de
  la caja (f 2070, 2100, 2180, 2240). Centro de la cara al 33–35 % de la caja; coronilla a 146–193 px del borde de arriba
  (17–22 %); bajo la barbilla, 447–478 px.
- Tamaño de la cara: 140–145 px de ancho (28–29 % de la caja) a ×1,0; 171 px a ×1,2 y 191 px (38 %) a ×1,3.
- **Cuatro cortes de escala dentro del bloque**: f 2044 (→ ×1,2, EN PLENO deslizamiento, que va de 2035 a 2066), 2091
  (→ ×1,0), 2177 (→ ×1,3) y 2219 (→ ×1,0). El de 2044 se nota: el presentador crece mientras se desliza.
- El deslizamiento (31 f, una sola curva) y la vuelta (2256–2286) salen limpios; el presentador pasa nítido y por encima.

### A3 · El punto fijo del asentamiento (vuelta del bloque de la lista) — f 1810–1885
- Punto fijo que usa Motion.tsx: x 973 px (cx 0,507), y 267 px (`aye` 0,247 = 24,7 % del alto).
- La coronilla real (pelo rapado) está en y ≈ 288 px (26,7 %) con el plano ya a ×1 (f 1885–1886). **El punto fijo cae 21 px
  POR ENCIMA de la coronilla (2 % del alto): queda en el tope del pelo y NO corta la cabeza.**
- A ×1,245 (f 1810) el cuadro pierde 52 px por arriba, 160 por abajo y ≈ 190 por cada lado: la cabeza entra entera.
- Medida de la coronilla durante la vuelta: 306 px (f 1815), 304 (1820), 299 (1830), 294 (1840), 292 (1850), 291 (1870),
  288 (1885). Baja 18 px en 70 f (1,7 % del alto): más de los 5 px que da la cuenta (21 px × 0,245), porque él también se
  mueve al hablar. A ojo la cabeza «se queda» y lo que respira es el fondo: funciona.
- Con otra persona (pelo con volumen) `aye` = centro de la cara − ancho de la cara × 16/9 puede caer dentro del pelo: no
  corta nada, pero el tope del pelo subiría unos px durante la vuelta. Aquí, no.
- En f 1810–1812 el plano está a 20 px de desenfoque y no se puede medir la cara (YuNet no la ve hasta 1815).

### A4 · `palabras` y `rotulo` respecto a la cabeza (sobre el presentador)
Ninguna pieza tapa la cara en ningún fotograma mirado. Hueco entre el borde de la pieza y la caja de la cara:

| Pieza | f | Plano | Caja de la pieza (px) | Cara (x) | Hueco |
|---|---|---|---|---|---|
| `cifra` «24 HORAS» | 70 | ×1,25 | x 133–725, y 340–643 | 819–1022 | 94 px (4,9 % del ancho) |
| | 100 | ×1,0 | x 133–725, y 340–737 | 891–1055 | 166 px |
| `palabras` «NADA EXTREMO.» | 175 | ×1,0 | x 114–724, y 242–548 | 867–1034 | 143 px (7,5 %) |
| `rotulo` «SOBREESTIMULACIÓN» (tam 0,085) | 330–360 | ×1,0 | x 120–801, y 319–592 | 874–1050 | **73 px (3,8 %)**: el más justo; ≈ 60 px a la oreja |
| `pildoras` ×6 | 560 | ×1,0 | x 176–688, y 247–704 | 874–1043 | 186 px; la última roza la mano que levanta (y ≈ 700) |
| `palabras` «PLACER INMEDIATO» | 765 | ×1,0 | x 114–600, y 183–611 | 875–1047 | 275 px |
| | 786 | ×1,25 | igual | 863–1069 | 263 px |
| `rotulo` «PLACER FÁCIL» (tam de serie 0,105) | 1030 | ×1,0 | x 122–704, y 285–386 (solo nivel 1) | 884–1053 | 180 px |
| | 1100 | ×1,3 | x 122–704, y 285–624 | 835–1045 | 131 px (6,8 %) |
| `tecleo` | 2015 | ×1,0 | x 134–714, y 302–384 | 898–1065 | 184 px |
| `palabras` centradas | 1950 | ×1,25 | x 383–1536, y 840–893 | y 266–553 | 287 px POR DEBAJO de la barbilla (cruza pecho y manos) |
| `cta` | 2330 | ×1,0 | x 689–1231, y 918–1004 | y 316–539 | 379 px por debajo de la barbilla |

- El bloque lateral de `palabras` (margen 5,9 %, ancho 36 %) y el `rotulo` (margen 6,25 %, ancho máx. 42 %) caben al lado
  de una cara centrada (cx ≈ 0,50) solo si la línea grande no pasa de ≈ 680 px: «SOBREESTIMULACIÓN» (17 letras) obliga a
  bajar `tam` de 0,105 a 0,085 (681 px medidos). Con 0,105 serían ≈ 840 px (regla de tres): hasta x ≈ 960, encima de la
  cara (que empieza en x 874).
- En vertical las piezas laterales quedan a la altura de la cara (y 183–611 frente a cara y ≈ 290–520): al lado, no encima.

## B · Lo que he tenido que arreglar en el plan (y por qué)

- **B1 · El lado se elige solo por la x de la cara, no por el fondo** (f 673–793 y 1017–1140). Con la cara en cx 0,498
  (< 0,5) `palabras` y `rotulo` se fueron a la DERECHA, sobre la ventana: blanco y lima sobre blanco, no se leía
  (`ver.py` 700, 770, 1095 de la primera pasada). Con la cara en 0,507 van a la izquierda (madera). Arreglo: `"lado": "izq"` a
  mano. Propuesta: con la cara a ±3 % del centro, mantener el lado de la pieza anterior, o elegir el lado más oscuro.
- **B2 · Píldoras de vidrio sobre el presentador** (f 378–574): el fondo de serie (`rgba(255,255,255,.1)`) no se lee sobre
  la madera. Arreglo: `"tema": "claro"` en la pieza, que da la píldora oscura maciza. Sobre el presentador debería ser así
  de serie. También `zona` a mano, un 6 % más arriba, para no pisar la mano (f 560).
- **B3 · Sobretítulo del rótulo con viuda** (f 247–374): «Te está afectando más de lo que / crees». No hay forma de partir la
  línea de `arriba` («|» solo vale en `texto`); arreglo con espacios duros (` `). Propuesta: «|» también en `arriba`.
- **B4 · CTA tapado por el presentador de la pantalla partida** (f 2274–2286): el presentador va «encima» de todo mientras
  vuelve, así que un CTA en «quédate» (f 2274) quedaba detrás de la tarjeta que crece y aparecía de golpe en 2287.
  Arreglo: el bloque acaba en «música» (f 2255) y el CTA entra en 2287 (`"antes": -0.43`, 13 f después de su palabra).
  paso3 no avisa de esto (el CTA no está «dentro» del bloque: cae en su cola de vuelta).
- **B5 · Tecleo: solo cabe el principio de la frase** (f 1967–2033). «¿Y qué haces en lugar de todo lo que estás quitando?»
  (51 letras) a 22,2 car./s tarda 69 f + 9 de espera y la pantalla partida entra a los 69 f; y en una línea mide ≈ 975 px:
  taparía la cara. La burbuja no parte línea (`white-space: pre`) y, por código, con un salto de línea el texto quedaría
  pegado a los bordes (no tiene relleno vertical; no lo he probado). Va «¿Y qué haces en lugar de todo?» (30 letras,
  134–714 px), que acaba de escribirse en f 2015, poco después de que la voz diga «todo» (f 2003–2009). No es la frase
  entera: decidir si vale.
- **B6 · Pantalla partida de serie: no caben 5 iconos**. Con `CAJA_PARTIDA` de serie la zona del gráfico mide 735 px; cinco
  discos legibles (162 px + rótulo) necesitan ≈ 1010. Arreglo: `caja` [0.66, 0.10, 0.923, 0.90] (presentador más estrecho,
  505 px) → zona de 1042 px; la fila mide 146–1190 px, justa. Los iconos van en una sola fila, sin partir.
- **B7 · Zoom de la captura**: anclado en «dejar» (f 886) para que acabe (f 914) justo antes de «dopamina» (f 915, marcador).
  Anclado en «producir» el marcador barría con la cámara aún moviéndose.

## C · Diseño: cosas que se ven y no he tocado

- **C1 · 10 f de lienzo vacío al entrar el capítulo** (f 817–826): el número llega en 827 (`num_en` 10 en tema oscuro; 27 en
  claro, con paneo). En oscuro no hay rejilla ni paneo y esos 10 f son negro con brillo; la voz dice «Primero» en 817.
- **C2 · Dos bloques pegados** (f 874): del capítulo se pasa por corte al presentador a pantalla completa UN fotograma (874)
  y enseguida se encoge (875–888). Se lee bien, pero el asentamiento del primer bloque no llega a verse (lo corta el segundo).
- **C3 · El sello se va antes que su bloque** (f 1012–1016; corte en 1017): ver PARCHES, «no parcheado».
- **C4 · La clave de `palabras` lleva la puntuación de la transcripción**: «EXTREMO.» con punto a ×2,2 (f 168–197);
  «claridad.» con el punto dentro del marcador (f 1944–1970).
- **C5 · Primer fotograma invisible**: toda pieza con `entrada()` tiene opacidad 0 en su f0 y se ve desde f0 + 1 (cifra 59,
  rótulos 247 y 1018, píldoras, burbuja 1967, CTA 2288). Si se quiere «en su palabra» exacto, la entrada debería empezar en k = 1.
- **C6 · Primera palabra de `palabras`**: no puede adelantarse 3 f (la pieza empieza en ella): sale puesta a corte (f 121,
  673, 1884), sin su entrada.
- **C7 · Iconos**: disco de vidrio (`rgba(255,255,255,.07)`) sobre lienzo oscuro: se ve poco el disco, bien el emoji
  (f 2240). El rótulo es 0,17 × `tam` y no se puede cambiar: con `tam` 0,15 queda en 27 px (2,5 % del alto), legible pero
  pequeño. Los emoji salen con la letra del sistema (aquí, Windows): en el Mac serán previsiblemente otros dibujos; para un vídeo de
  verdad, iconos en PNG (`img`).
- **C8 · Título de la lista** «FUERA»: 26 px con tracking (0,42 × `tam`), muy pequeño al lado de filas de 63 px (f 1500).
- **C9 · Píldoras de la lista**: nacen arriba a la derecha (f 1461) con la lista aún abajo a la izquierda (una fila): los
  dos grupos no comparten línea hasta que la lista crece (f 1700).
- **C10 · `palabras` centradas** (f 1884–1974): la línea está maquetada entera desde el principio y las palabras aparecen
  en su sitio, así que empieza descentrada («Tu objetivo» a la izquierda, f 1890). Cruza las manos (y 840–893).
- **C11 · Salidas**: todas las piezas sobre el presentador se funden en 5–6 f y acaban justo en un
  corte (198, 375, 575, 1140): ninguna «sale con el corte» de verdad; se van ≈ 0,2 s antes.
- **C12 · Cortes de escala bajo las piezas**: f 87 (cifra), 275 (rótulo 1), 473 (píldoras), 784 (palabras 2), 1069 (rótulo 2),
  1908 (palabras 3). La pieza no se mueve y la cara salta detrás: con ×1,25–1,3 el hueco baja de 166 a 94 px (cifra).
- **C13 · Sonido**: 12 efectos en 78 s (capítulo ×2, sello ×2, lista ×2, teclado, 5 pops) ≈ 5 momentos: más que los ≈ 3/min
  de motion.md § 6 porque el banco lleva todas las piezas que suenan. Los pops (−23 dBFS) y el teclado (−28 dBFS) casi no
  se oyen bajo la voz. Sonoridad del final: −14,0 LUFS, pico −1,5 dBFS.

## D · Contenido
- El bruto no tiene llamada a la acción: el `cta` lleva «Quédate contigo mismo», que es lo que dice.
- La captura es real (es.wikipedia.org/wiki/Dopamina, 2026-12-09), con el aviso de campaña de la cabecera quitado.
- La voz dice «sale a caminar sin móvil» (por «sal»): el icono dice «Caminar sin móvil».
- Tomas: de las tres de «lo que sí puedes hacer…» y de las de «fuera Netflix…» va la entera (Whisper se saltaba las
  repetidas: hubo que retranscribir ventanas pequeñas; `IMG_5102.w.json.antes` es la transcripción original).
