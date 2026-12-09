# PIEZAS — motion-banco (vídeo final `out/2026-12-09_motion-banco.mp4`, 2352 f, 30 fps, 1920×1080)

**Al día con la v2** (código eb7f05d, mismo EDL): todas las entradas y salidas se han vuelto a medir en las capas nuevas y
son las mismas que en la v1, salvo la SALIDA del sello (fila 10). Detalle y comparación en `V2.md`.

Fotogramas del VÍDEO FINAL, contando desde 0 (`select=eq(n\,F)` de ffmpeg); tiempos en mm:ss.ff (ff = fotogramas, 0–29).
- **Entra / Sale**: primer fotograma en que se ve la pieza y primer fotograma en que ya no está.
- **ENTRADA** `a → b`: `a` = primer fotograma en que cambia algo; `b` = primer fotograma ya quieta. **SALIDA** `c → d`: `c` = último
  fotograma quieta; `d` = primero sin ella. Para sacar tiras a 1 f: de `a − 2` a `b + 2` y de `c − 2` a `d + 2`.
- Medido en las capas renderizadas (`trabajo/medir_piezas.py` → `trabajo/medir_piezas.txt`: cambio de la capa fotograma a
  fotograma en la zona de cada pieza), y la capa cae en su fotograma en el vídeo final en las 14 transiciones probadas
  (`trabajo/medir_desfase.py`). Las transiciones de bloque, además, miradas en tiras a 1 f del final (`trabajo/final/tiras/`).
- Sonido: fotograma en que arranca, medido en `trabajo/fx.wav` (`trabajo/medir_fx.py`: los 12, desfase 0,0 ms).

| # | Pieza (lo que dice) | Tipo | Entra | Sale | Palabra ancla (f en que suena) | ENTRADA (cambia → quieta) | SALIDA (última quieta → primera sin) | Sonido |
|---|---|---|---|---|---|---|---|---|
| 1 | «RESETEAR TU MENTE EN / 24 / HORAS» | `cifra` (sobre el presentador) | 59 (00:01.29) | 121 (00:04.01) | «24» f 58; «horas» f 75 | 59 → 80. Dígitos: aparecen 59–64 y cuentan 0 → 24 hasta f 73; «HORAS» 76 → 80 | 115 → 121 (se funde 116–120) | — |
| 2 | «sin hacks y sin hacer / NADA EXTREMO» | `palabras` lateral (sobre el presentador) | 121 (00:04.01) | 198 (00:06.18) | «sin» f 121, hacks 128, y 142, sin 145, hacer 151, nada 165, extremo 171 | 121 → 171. «sin» ya puesta en f 121 (a corte); cada palabra aparece 3 f antes de sonar y queda quieta al sonar: hacks 125 → 128, y 139 → 142, sin 142 → 145, hacer 148 → 151, NADA 162 → 165, EXTREMO 168 → 171 | 193 → 198 (194–197) | — |
| 3 | «Te está afectando más de lo que crees / SOBREESTIMULACIÓN CONSTANTE» | `rotulo` de dos niveles (sobre el presentador) | 247 (00:08.07) | 375 (00:12.15) | «te» f 246; «sobreestimulación» f 320 | nivel 1: 247 → 252; nivel 2: 321 → 324 | 369 → 375 (370–374) | — |
| 4 | Redes sociales · Comida basura · Notificaciones · Vídeos cortos · Series · Videojuegos | `pildoras` ×6 (sobre el presentador) | 378 (00:12.18) | 575 (00:19.05) | redes f 377, comida 409, notificaciones 439, vídeos 476, series 517, videojuegos 542 | 378 → 547. Cada píldora 5 f, un fotograma después de su palabra: 378 → 382, 410 → 414, 440 → 444, 477 → 481, 518 → 522, 543 → 547 | 569 → 575 (570–574) | — |
| 5 | «entrenando a tu cerebro para buscar / PLACER INMEDIATO» | `palabras` lateral (sobre el presentador) | 673 (00:22.13) | 793 (00:26.13) | entrenando f 673, a 688, tu 690, cerebro 693, para 714, buscar 740, placer 752, inmediato 761 | 673 → 761. «entrenando» ya puesta en f 673; a 685 → 688, tu 687 → 690, cerebro 690 → 693, para 711 → 714, buscar 737 → 740, PLACER 749 → 752, INMEDIATO 758 → 761 | 788 → 793 (789–792) | — |
| 6 | BLOQUE 1 · capítulo | bloque `pantalla` (blur cut) | 811 (00:27.01) | 874 (00:29.04) | «Primero» f 817 (el corte) | 811 → 827. El presentador se desenfoca 811 → 816 (hasta 10 px); CORTE en 817 al lienzo; el cuadro entero enfoca 817 → 826 (nítido en 827) | 868 → 874. Lienzo y capítulo se desenfocan 869 → 873; CORTE en 874 (al bloque 2, sin volver al presentador a pantalla completa) | — |
| 7 | «1 / Primero / ALGO IMPORTANTE» | `capitulo` (en el bloque 1) | 827 (00:27.17) | 874 (00:29.04) | «Primero» f 817; «algo» f 836 | 827 → 840. Número 827 (inclinado, se endereza hasta 840); etiqueta «Primero» 832 → 837; título 836 → 840. De 817 a 826 el lienzo está vacío | 868 → 874 (con el bloque: desenfoque 869–873 y corte) | whoosh f 812; ding f 822 (5 f antes del número) |
| 8 | BLOQUE 2 · tarjeta | bloque `tarjeta` (máscara alta a la izquierda) | 874 (00:29.04) | 1017 (00:33.27) | «no» f 874 | 874 → 888. En 874, presentador a pantalla completa (viene de corte); la máscara se cierra 875 → 888 (el 92 % en 879) | 1016 → 1017: CORTE seco al presentador a pantalla completa | — (whoosh quitado a mano) |
| 9 | Wikipedia «Dopamina» | `captura` con marco de navegador (en el bloque 2) | 875 (00:29.05) | 1017 (00:33.27) | «no» f 874; «dejar» f 886 (zoom); «dopamina» f 915 (marcador) | fundido 875 → 884; zoom al primer párrafo 886 → 914; marcador sobre «La dopamina» 915 → 928. Después deriva sin parar (0,45 %/s) | 1016 → 1017 (se va con el corte) | — |
| 10 | «IMPOSIBLE» | `sello` (en el bloque 2) | 969 (00:32.09) | 1017 (00:33.27) | «imposible» f 968 | 969 → 971 (cae en 3 f) | 1016 → 1017 (aguanta nítido hasta el corte de 1017; en la v1 se fundía 1012–1016) | whoosh f 960; impacto f 971 |
| 11 | «Dejar de bombardear a tu cerebro con / PLACER FÁCIL E INMEDIATO» | `rotulo` de dos niveles (sobre el presentador) | 1018 (00:33.28) | 1140 (00:38.00) | «dejar» f 1017 (= corte de vuelta); «placer» f 1092 | nivel 1: 1018 → 1023; nivel 2: 1093 → 1096 | 1134 → 1140 (1135–1139) | — |
| 12 | BLOQUE 3 · lista | bloque `pantalla` (blur cut + asentamiento) | 1406 (00:46.26) | 1886 (01:02.26) | «Fuera» f 1412 (el corte) | 1406 → 1422. El presentador se desenfoca 1406 → 1411; CORTE en 1412; el cuadro entero enfoca 1412 → 1421 | 1804 → 1886. Lienzo y piezas se desenfocan 1805 → 1809; CORTE en 1810 al presentador a ×1,245 y desenfocado; enfoca 1810 → 1820; asentamiento ×1,245 → 1 de 1810 a 1886 (90 % en 1850) | whoosh f 1412; golpe grave f 1415 |
| 13 | «FUERA»: Redes sociales · Comida ultraprocesada · Azúcares · Videojuegos · Netflix · Entretenimiento pasivo | `lista` (en el bloque 3) | 1412 (00:47.02) | 1810 (01:00.10) | redes f 1421, comida 1637, azúcares 1678, videojuegos 1711, Netflix 1747, entretenimiento 1768 | 1412 → 1778. Cada fila sube 26 f, 0,9 s antes de su palabra: 1412 → 1438 (con el corte), 1610 → 1636, 1651 → 1677, 1684 → 1710, 1720 → 1746, 1741 → 1767; el bloque se recentra hasta 1778 | 1804 → 1810 (con el bloque) | — |
| 14 | TikTok · Instagram · YouTube Shorts · Facebook | `pildoras` ×4 (en el bloque 3) | 1461 (00:48.21) | 1810 (01:00.10) | TikTok f 1460, Instagram 1486, YouTube 1516, Facebook 1573 | 1461 → 1578. 1461 → 1465, 1487 → 1491, 1517 → 1521, 1574 → 1578 | 1804 → 1810 (con el bloque) | — |
| 15 | «Tu objetivo es volver a pensar con claridad» | `palabras` centradas abajo, con marcador (sobre el presentador) | 1884 (01:02.24) | 1975 (01:05.25) | Tu f 1884, objetivo 1888, es 1910, volver 1916, a 1926, pensar 1928, con 1939, claridad 1944 | 1884 → 1951. «Tu» ya puesta en 1884; objetivo 1885 → 1888, es 1907 → 1910, volver 1913 → 1916, a 1923 → 1926, pensar 1925 → 1928, con 1936 → 1939, claridad 1941 → 1944; el marcador barre 1941 → 1951 | 1970 → 1975 (1971–1974) | — |
| 16 | «¿Y qué haces en lugar de todo?» | `tecleo`, burbuja de chat (sobre el presentador) | 1967 (01:05.17) | 2034 (01:07.24) | «¿Y» f 1966 | burbuja vacía 1967 → 1972; teclea 1975 → 2015 (30 letras a 22,2 car./s) | 2027 → 2034 (2028–2033) | teclado f 1973–2014 |
| 17 | BLOQUE 4 · pantalla partida | bloque `partida` (presentador a la derecha) | 2035 (01:07.25) | 2287 (01:16.07) | «Lee» f 2047 (va por la mitad del deslizamiento) | 2035 → 2066. El presentador se desliza a su tarjeta (se nota desde ≈ 2037) | 2255 → 2287. Vuelve deslizándose 2256 → 2286; en 2287 ya no hay capa | — |
| 18 | Lee · Escribe a mano · Haz una lista · Caminar sin móvil · Entrena sin música | `iconos` ×5 (en el bloque 4) | 2047 (01:08.07) | 2255 (01:15.05) | Lee f 2047, escribe 2064, haz 2093, sale 2179, entrena 2221 | 2047 → 2249. Cada icono nace en su palabra y rebota 28 f: 2047 → 2075, 2064 → 2092, 2093 → 2121, 2179 → 2207, 2221 → 2249; el rótulo de cada uno, 6 f después | 2249 → 2255 (2250–2254) | pop f 2047, 2064, 2093, 2179, 2221 |
| 19 | «Quédate contigo mismo» | `cta` (sobre el presentador) | 2288 (01:16.08) | 2352 (01:18.12) | «quédate» f 2274 (entra 13 f después, al acabar la vuelta del bloque 4) | 2288 → 2293 | 2346 → fin del vídeo (se funde 2347–2351; el vídeo acaba en 2351) | — |

## Notas
- Toda pieza con entrada exponencial (`entrada()` de Motion.tsx) es invisible en su primer fotograma (opacidad 0 en k = 0): se ve
  desde `f0 + 1`. Por eso la cifra (ancla 58) se ve desde 59, el rótulo (246) desde 247, las píldoras un fotograma después de
  su palabra, y el rótulo que entra con el corte de 1017 se ve desde 1018.
- La primera palabra de cada `palabras` no puede entrar 3 f antes (la pieza empieza en ella): aparece ya puesta, a corte.
- Cortes de escala del montaje DENTRO de los bloques: ninguno en la v2 (el montaje va a ×1,0 de 815 a 1017 y de 1964 a
  2287; medido en 946, 991, 2044, 2091, 2177 y 2219: sin salto, ×0,99–1,00; ver V2.md § a). En la v1 saltaba en esos seis fotogramas.
- Planos de la v2 (inicio, escala): 0 ×1,25 · 87 ×1,0 · 188 ×1,2 · 275 ×1,0 · 375 ×1,3 · 473 ×1,0 · 576 ×1,22 · 671 ×1,0 ·
  784 ×1,25 · 815 ×1,0 (hasta 1017) · 1017 ×1,2 · 1113 ×1,0 · 1140 ×1,3 · 1198 ×1,0 · 1276 ×1,22 · 1370 ×1,0 · 1409 ×1,25 ·
  1483 ×1,0 · 1571 ×1,2 · 1620 ×1,0 · 1701 ×1,3 · 1738 ×1,0 · 1810 ×1,22 · 1908 ×1,0 (hasta 2287) · 2287 ×1,2 · 2307 ×1,0.
- Cortes de escala bajo piezas sobre el presentador (v2): f 87 (cifra), 188 (fin de palabras 1), 275 (rótulo 1), 473
  (píldoras), 784 (palabras 2), 1113 (rótulo 2), 1908 (palabras 3), 2307 (cta). El asentamiento (1810–1886) va sobre un
  plano a ×1,22 y en 1908 corta a ×1,0.
- Rangos de capa (ProRes 4444): 58–198, 246–575, 673–793, 811–1140, 1406–2352. Fuera de ellos, montaje sin gráfico.
