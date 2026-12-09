# 17 · Tarjeta de capítulo — referencia frente a nuestro vídeo

Nuestro: vídeo del banco (copia medida: `Desktop\pruebas-skill\motion-banco\nuestro_v1.mp4`), pieza `capitulo` en el bloque 1: f 811–874 (corte f 817, número f 827, etiqueta f 832, título f 836–840, sale por corte en f 874).
Sonido medido en `trabajo/fx.wav` (RMS por fotograma).
Tiras: `entrada.jpg` (f 809–844), `salida.jpg` (f 866–876), `acabado.jpg` (f 860).

| Qué | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Orden | corte → 4 f quieto → paneo de la trama (42 f, 994 px) → número → etiqueta → título en su palabra | desenfoque f 811–816 → corte f 817 → lienzo vacío 10 f → número → etiqueta → título en su palabra | casi (falta el paneo) |
| Número: cuándo | corte + 27 f | corte + 10 f (f 827) | no (17 f antes; el tema oscuro no tiene trama ni paneo) |
| Paneo / empuje ×1,33 / desenfoque de movimiento | sí | no | no |
| Número: opacidad | 0,54 · 0,80 · 0,92 · 0,97 · 1 | 0,55 · 0,81 · 0,92 · 0,98 · 1,00 | sí |
| Número: escala | ×1,19 · 1,06 · 1,02 · 1,00 | ×1,186 · 1,062 · 1,021 · 1,000 | sí |
| Número: sesgo (°) | 6,6 · 5,6 · 4,3 · 3,7 · 3,1 · 2,6 · 1,9 · 1,6 · 1,2 · 0,9 · 0,7 · 0,4 · 0,2 · 0 | 6,6 · 5,6 · 4,3 · 3,7 · 3,1 · 2,4 · 1,9 · 1,6 · 1,1 · 0,9 · 0,7 · 0,5 · 0,5 · 0,0 (a la derecha, base fija en y 483) | sí |
| Número: tamaño | 88×154 px = 14,3 % del alto | 70×194 px = 18,0 % (x 748–817, y 290–483) | no (+26 %) |
| Número: color / fuente | acento de la referencia | #E4EB51, Anton | no cuenta (a propósito) |
| Etiqueta: cuándo | número + 4 f | número + 5 f (f 832; el primer fotograma de la entrada es opacidad 0) | casi (1 f) |
| Etiqueta: opacidad | 0,3 · 0,6 · 0,75 · 0,8 · 0,9 · 0,95 · 1 (6–7 f) | 0,47 · 0,71 · 0,85 · 0,95 · 0,98 · 1,00 (f 832→837) | sí |
| Etiqueta: subida | ≈ 5 px | ≈ 3 px | sí |
| Etiqueta: tamaño | 248×40 px, ascendente 40 px = 3,7 % (cuerpo ≈ 55 px) | 221×44 px = 4,07 % (cuerpo 55 px, Montserrat 600) | sí |
| Etiqueta: color | #7C7B80 | #8E8F95 | casi (tema oscuro) |
| Hueco número → etiqueta | 53 px | 42 px | no (−11 px) |
| Título: cuándo | en su palabra | en su palabra («algo», f 836) | sí |
| Título: opacidad | 0,53 · 0,83 · 0,94 · 0,98 | 0,54 · 0,84 · 0,95 · 0,98 · 1,00 (f 836→840) | sí |
| Título: subida | ≈ 7 px | 6,5 → 4,9 → 2,0 → 0 px | sí |
| Título: tamaño | una línea en minúsculas, 447×85 px, alto de x 47 px = 4,4 %, cuerpo ≈ 8 % | dos líneas en mayúsculas de 84 px = 7,78 % cada una (x 749–1170), Anton 92 px | casi (cuerpo igual; mayúsculas y Anton a propósito) |
| Hueco número → título | 122 px | 120 px | sí |
| Alineación izquierda | número, etiqueta y título en la misma vertical | número x 748 · etiqueta x 755 · título x 749 | no: la etiqueta va 6–7 px a la derecha |
| Reposo | deriva de cámara (−0,5, −1,3) px/f: ≈ 62 px hacia arriba hasta el corte | completamente quieto f 840–868 (diferencia 0,007) | no |
| Tiempo en pantalla | número 68 f; las tres capas juntas 19 f | número 47 f (f 827–873); las tres juntas 28 f | casi |
| Salida | corte seco, sin desenfoque | el gráfico se desenfoca f 869–873 (hasta 8 px) y corte en f 874 | no (es la salida del blur cut, ver `01`) |
| Whoosh | empieza en corte − 5, pico en corte − 1/0, acaba en corte + 2 | empieza f 812 (corte − 5), pico f 814 (corte − 3, −18,6 dBFS), acaba f 819–821 | casi (pico 2–3 f antes) |
| Golpe del número | 5 f ANTES del número (corte + 22), transitorio ancho de ≈ 2 f | «ding» en f 822 = número − 5; −21/−19 dBFS (≈ 5 dB bajo la voz), resuena ≈ 20 f (−37 dBFS en f 840) | cuándo sí; carácter no (campana larga frente a golpe seco) |
| Whoosh de salida | otro whoosh con pico en el corte de salida | ninguno | no |
| Fondo | #FBFBFB con trama de puntos | oscuro sin trama: centro #252520, esquinas #0E0F14 | no cuenta (tema) |

## Qué cambiar en el código

- `estudio/src/comun/Motion.tsx`, `Capitulo`: `num_en` = 27 solo en el tema con trama (claro) y 10 en los demás → en el tema oscuro dar también algo que panear (trama tenue o el brillo del lienzo desplazándose 994 px en 42 f con el empuje ×1,33) y `num_en` = 27; hoy quedan 10 f de lienzo vacío y el número llega 17 f antes que en la referencia.
- `estudio/src/comun/Motion.tsx`, `Capitulo`: `tam` `0.2·H` → `0.159·H` (número de 154 px = 14,3 % del alto; hoy 194 px = 18,0 %).
- `estudio/src/comun/Motion.tsx`, `Capitulo`: `marginTop` de la etiqueta `0.036·H` → `0.046·H` (hueco 42 → 53 px) y bajar el del título lo mismo (`0.022·H` → `0.012·H`) para conservar los 120 px número → título.
- `estudio/src/comun/Motion.tsx`, `Capitulo`: la etiqueta (Montserrat) queda 6–7 px a la derecha del número y del título (Anton) → `marginLeft: −0.12em` en la etiqueta (≈ −6,5 px a 55 px), o compensar el número y el título.
- `estudio/src/comun/Motion.tsx`, `Capitulo`: etiqueta `etq = num + 4` con `entrada(f − etq, …)` cuyo primer fotograma es opacidad 0 → `etq = num + 3` para que se VEA en número + 4.
- `estudio/src/comun/Motion.tsx`, `Capitulo`: reposo quieto → deriva de (−0,5, −1,3) px/f del conjunto desde que entra el número hasta el corte.
- Sonido (`Capitulo`): `ding` 0,30 (campana de ≈ 20 f) → un golpe seco de ≈ 2 f (p. ej. `impact`/`hit` corto) en el mismo sitio (`num_en − 5`); `whoosh-short` en `−F(0.17)` → retrasarlo 2–3 f para que el pico caiga en el corte; añadir un whoosh con pico en el corte de salida.

## Sobre el bruto

- ¿Tapa la cara? No aplica: va a lienzo completo, sin presentador (f 817–873).
- ¿Se lee? Sí: número de 194 px, «Primero» de 44 px, título de 84 px por línea; el bloque está centrado (centro x 959, y 534) y ocupa x 748–1170, y 290–778. Las tres capas juntas están 28 f quietas: da tiempo.
- ¿Se sale? No. Margen inferior del título: 302 px.
- Acabado a tamaño real (×2 y ×4): el desalineado de la etiqueta (6–7 px a la derecha del «1» y de la «A») se ve a simple vista; las letras del título no se tocan (interlineado 9 px entre «ALGO» e «IMPORTANTE»); bordes limpios, sin halo.
- Lienzo vacío f 817–826: 10 f (0,33 s) de pantalla oscura sin nada tras el corte.

## No comprobado

- El paneo de la referencia (42 f, 994 px, empuje ×1,33) y sus sonidos vienen de su LEEME; no los he vuelto a medir.
- Los valores propuestos (`0.159·H`, márgenes, `−0.12em`) están calculados sobre las medidas, no renderizados.
