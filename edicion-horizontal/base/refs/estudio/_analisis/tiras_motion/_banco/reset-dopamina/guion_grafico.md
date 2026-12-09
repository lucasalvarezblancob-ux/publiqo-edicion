# Guion gráfico — reset-dopamina (estilo MOTION, preajuste `camara`)

Método: motion.md § 8. Una línea por frase del montaje (EDL cerrado: 182,0 s, 5460 f a 30 fps), con la pieza que le toca o
«presentador». Fotogramas de la línea (`trabajo/linea.json`) = fotogramas del vídeo final. Cada pieza dice lo que dice la voz.
Marca: acento #E6EC52, Anton (titulares) + Montserrat 800 (textos), sin rosa; rótulos en mayúsculas, en el acento y sin caja.
Todo lo que va sobre el presentador, a la izquierda (`MOTION_LADO = "izq"`: armario de madera; a la derecha está la ventana).
Código del estilo: el del commit 82e6451 (pantalla partida 55/25, asentamiento en la línea del pelo, lista en cápsulas…).
«aire» = 0,3–0,5 s de su propia pausa tras la frase (seguido en el bruto), para que el texto se acabe de decir y se lea
antes del corte (`timing_textos.py`).

Estructura: gancho → título → el problema → 1 «algo importante» → 2 «el plan» → 3 «en su lugar» → 4 «la parte clave» → cierre.

| # | f (mm:ss) | Frase | Pieza | Dónde | Entra en | Sonido |
|---|---|---|---|---|---|---|
| **GANCHO** | | | | | | |
| 1 | 0–203 (0:00–0:06,8) | Voy a enseñarte a cómo **resetear tu mente en 24 horas**, | `cifra` 0 → 24, sobretítulo «Resetear tu mente en», unidad «HORAS» | sobre el presentador, izquierda | entra en «resetear» (f 34) y clava el 24 en «24» (f 58); «HORAS» en «horas» (f 75) | — |
|   |   | sin app raras, **sin hacks y sin hacer nada extremo.** (+aire 0,5 s) | `palabras` lateral (clave «NADA EXTREMO» en su línea) | junto a la cabeza, izquierda | cada palabra 3 f antes de sonar (f 118…171); se va con el desenfoque del título (f 197) | — |
| **TÍTULO** | | | | | | |
| 2 | 203–266 (0:06,8–0:08,9) | (sin voz, 2,1 s) | BLOQUE `pantalla` (blur cut) + `slam` «RESET DE / DOPAMINA» (blanco) + `slam` «24 HORAS» (acento) | lienzo oscuro, pantalla entera | el primero con el corte (f 203); «24 HORAS» 9 f después (f 212) | whoosh + golpe grave en el corte (f 203/206); música a nivel de título |
| **EL PROBLEMA** | | | | | | |
| 3 | 266–465 (0:08,9–0:15,5) | Hoy vamos a hablar de algo que seguramente | presentador (vuelve del título: asentamiento ×1,245 → 1 en 76 f) | — | — | — |
|   |   | **te está afectando más de lo que crees, la sobreestimulación constante.** (+aire 0,4 s) | `rotulo` en dos niveles: «Te está afectando más de lo que crees» + «SOBREESTIMULACIÓN / CONSTANTE» | junto a la cabeza, izquierda | nivel 1 en «te está» (f 324); nivel 2 en «sobreestimulación» (f 398); se va con el corte (f 465) | — |
| 4 | 465–676 (0:15,5–0:22,5) | **Redes sociales, comida basura, notificaciones, vídeos cortos, series, videojuegos...** (+aire 0,33 s) | `pildoras` ×6 (oscuras macizas), una por estímulo | sobre el presentador, izquierda, hasta y 72 % (las manos) | cada una en su palabra (f 467, 499, 529, 566, 607, 632) | — |
| 5 | 676–915 (0:22,5–0:30,5) | vivimos rodeados de estímulos rápidos que están | presentador | — | — | — |
|   |   | **entrenando a tu cerebro para buscar placer inmediato** todo el tiempo. | `palabras` lateral (clave «PLACER INMEDIATO») | junto a la cabeza, izquierda | palabra a palabra (f 770…861) | — |
| 6 | 915–1004 (0:30,5–0:33,5) | Y el problema no es solo que te distraigas, | presentador (respira) | — | — | — |
| 7 | 1004–1281 (0:33,5–0:42,7) | **El problema** es que eso **te quita enfoque. Te roba motivación.** Y hace que cada vez **le cueste más disfrutar** de las cosas simples. | BLOQUE `partida` (él se desliza a la derecha en 31 f; reparto «mitad») + `titular` «EL PROBLEMA» + `iconos` ×3 con rótulo: diana «Te quita enfoque», batería baja «Te roba motivación», cara seria «Te cuesta más disfrutar» | tarjeta gráfica a la izquierda (38 %), él a la derecha | titular cuando él ya ha pasado (f 1037); cada icono en su frase (f 1059, 1097, 1185); él vuelve mientras dice «de las cosas simples» y los tapa | pop en cada icono; música de bloque |
| 8 | 1281–1408 (0:42,7–0:46,9) | **Por eso hoy te voy a enseñar a cómo hacer un reset de dopamina** de 24 horas. | `rotulo`: «Por eso hoy te voy a enseñar a hacer un» + «RESET DE / DOPAMINA» | junto a la cabeza, izquierda | nivel 1 en «Por eso» (f 1284); nivel 2 en «reset» (f 1344) | — |
| 9 | 1408–1515 (0:46,9–0:50,5) | No para cambiar tu vida mágicamente en un día, **porque eso no existe.** | presentador; golpe de escala (`FUERTES`) en «porque eso no existe» | — | — | — |
| 10 | 1515–1730 (0:50,5–0:57,7) | sino para recuperar **claridad mental**, volver a **sentir el control** y empezar a **salir del piloto automático.** (+aire 0,5 s) | `pildoras` ×3 | sobre el presentador, izquierda | cada una en su palabra (f 1548, 1589, 1652) | — |
| **1 · ALGO IMPORTANTE** | | | | | | |
| 11 | 1730–1932 (0:57,7–1:04,4) | **Primero, algo importante,** | BLOQUE `pantalla` (blur cut) + `capitulo` «1 · Primero · ALGO / IMPORTANTE» | lienzo oscuro, pantalla entera | corte en «Primero» (f 1730); número a corte + 27 f; título tras el número | whoosh en el corte + golpe seco 5 f antes del número |
|   |   | no puedes dejar de producir **dopamina**. | `captura` real de Wikipedia «Dopamina» (marco navegador): zoom al primer párrafo y marcador sobre «dopamina» | mismo bloque, panel al 92 % del alto | entra 0,3 s después de «no» (f 1798: el título del capítulo se lee hasta ahí); zoom 3 f después (f 1801); marcador en «dopamina» (f 1830) | — |
|   |   | Eso es **imposible**. lo que sí puedes hacer es | `sello` «IMPOSIBLE» que cae sobre la captura (relleno oscuro) | abajo a la derecha del panel | en «imposible» (f 1883), hasta el corte de vuelta (f 1932) | whoosh + impacto al caer |
| 12 | 1932–2067 (1:04,4–1:08,9) | **dejar de bombardear a tu cerebro con placer fácil e inmediato.** (+aire 0,4 s) | presentador (vuelve con asentamiento) + `rotulo`: «Dejar de bombardear a tu cerebro con» + «PLACER FÁCIL / E INMEDIATO» | junto a la cabeza, izquierda | nivel 1 con el corte de vuelta, en «dejar» (f 1932); nivel 2 en «placer» (f 2008) | — |
| 13 | 2067–2315 (1:08,9–1:17,2) | Y cuando haces eso, durante un tiempo, **tu mente empieza a estabilizarse.** | `palabras` lateral (clave «ESTABILIZARSE») | junto a la cabeza, izquierda | palabra a palabra (f 2137…2172) | — |
|   |   | Empieza a disfrutar más de lo que antes sabía a poco. | presentador (respira) | — | — | — |
| 14 | 2315–2475 (1:17,2–1:22,5) | **Vuelves a tolerar el aburrimiento y ahí es donde recuperas el poder.** (+aire 0,6 s) | `rotulo`: «Vuelves a tolerar el aburrimiento» + «RECUPERAS / EL PODER» | junto a la cabeza, izquierda | nivel 1 en «Vuelves» (f 2317); nivel 2 en «recuperas» (f 2423) | — |
| **2 · EL PLAN** | | | | | | |
| 15 | 2475–2592 (1:22,5–1:26,4) | **Ahora sí, vamos con el plan. Durante 24 horas** | BLOQUE `pantalla` + `capitulo` «2 · Ahora sí · EL PLAN» + `pildoras` «Durante 24 horas» (activa) | lienzo oscuro; la píldora, abajo al centro | corte de toma en «Ahora» (f 2475); número en «vamos» (corte + 27 f, f 2502); título en «el plan» (f 2518); la píldora, 4 f antes de «Durante» (f 2532) | whoosh en el corte + golpe seco 5 f antes del número; whoosh en el corte de salida |
| 16 | 2592–2744 (1:26,4–1:31,5) | elimina todo lo que te da **gratificación instantánea sin esfuerzo real.** | presentador (vuelve en «elimina», con asentamiento) + `palabras` lateral (clave «GRATIFICACIÓN», en la primera línea: «INSTANTÁNEA» debajo de otra línea la tocaba con la tilde) | junto a la cabeza, izquierda | palabra a palabra (f 2647…2731) | — |
| 17 | 2744–3157 (1:31,5–1:45,2) | **Fuera redes sociales**, fuera **TikTok, Instagram, YouTube Shorts, Facebook**, lo que sea. Fuera **comida ultraprocesada** y **azúcares**. Fuera **videojuegos**, fuera **Netflix** y **entretenimiento pasivo**. (+aire 0,4 s) | BLOQUE `pantalla` + `lista` «FUERA · 24 HORAS» de 6 filas en cápsula + `iconos` de las apps que nombra (TikTok, Instagram, Shorts, Facebook, Netflix), sin rótulo | lista a la izquierda del lienzo; logos a la derecha | la primera fila llega subiendo con el corte (f 2744); las demás 0,9 s antes de su palabra (f 2945, 2986, 3019, 3055, 3076); cada logo en su palabra (f 2795, 2821, 2851, 2908, 3082) | whoosh + golpe grave en el corte; música de bloque |
| 18 | 3157–3326 (1:45,2–1:50,9) | Tu objetivo no es entretenerte. | presentador (vuelve del bloque, asentamiento) | — | — | — |
|   |   | **Tu objetivo es volver a pensar con claridad.** (+aire 0,5 s) | `palabras` centradas abajo, con rotulador en «claridad» | abajo al centro, como un subtítulo | palabra a palabra (f 3228…3291) | — |
| **3 · EN SU LUGAR** | | | | | | |
| 19 | 3326–3406 (1:50,9–1:53,5) | **¿Y qué haces en lugar de todo** lo que estás quitando? | BLOQUE `pantalla` + `capitulo` «3 · ¿Y qué haces · EN SU LUGAR?» | lienzo oscuro | corte en «¿Y» (f 3326) | whoosh + golpe seco; whoosh en el corte de salida |
| 20 | 3406–3670 (1:53,5–2:02,3) | **Lee, escribe a mano, haz una lista** de lo que quieres mejorar en tu vida. **Sale a caminar sin móvil, Entrena** si puedes **sin música.** Quédate contigo mismo. | BLOQUE `tarjeta` (él, en tarjeta alta a la izquierda; entra desenfocado desde el capítulo) + `lista` con casillas «EN SU LUGAR»: Lee · Escribe a mano · Haz una lista · Camina sin móvil · Entrena sin música | lista a la derecha de su tarjeta | las dos primeras con el corte (f 3406); las demás 0,9 s antes de su palabra (f 3428, 3514, 3557); vuelve por corte = cambio de bruto (f 3670) | música de bloque |
| 21 | 3670–3830 (2:02,3–2:07,7) | Y te voy a ser sincero, sí, **al principio puede ser incómodo, pero ahí está parte del valor.** | `rotulo`: «Al principio puede ser incómodo, pero ahí está» + «PARTE / DEL VALOR» | junto a la cabeza, izquierda | nivel 1 en «al principio» (f 3715); nivel 2 en «parte» (f 3797) | — |
| 22 | 3830–4012 (2:07,7–2:13,7) | También puedes meditar o simplemente | presentador (sigue sin corte de toma: en el bruto va seguido) | — | — | — |
|   |   | **sentarte en silencio sin hacer nada** de nada. | `palabras` lateral (clave «SILENCIO») | junto a la cabeza, izquierda | palabra a palabra (f 3908…3988) | — |
| 23 | 4012–4121 (2:13,7–2:17,4) | **La idea es simple, quitar ruido** para que vuelva la dirección. | `rotulo`: «La idea es simple:» + «QUITAR / RUIDO» | junto a la cabeza, izquierda | nivel 1 en «La idea» (f 4015); nivel 2 en «quitar» (f 4046) | — |
| **4 · LA PARTE CLAVE** | | | | | | |
| 24 | 4121–4211 (2:17,4–2:20,4) | **Y ahí está la parte clave.** No sirve de nada | BLOQUE `pantalla` + `capitulo` «4 · Y ahí está · LA PARTE / CLAVE» | lienzo oscuro | corte en «Y ahí» (f 4121) | whoosh + golpe seco; whoosh en el corte de salida |
| 25 | 4211–4320 (2:20,4–2:24,0) | pasar 24 horas aislado y luego volver a lo mismo. | presentador (vuelve en «pasar», asentamiento; respira) | — | — | — |
| 26 | 4320–4730 (2:24,0–2:37,7) | **Cuando termines, pregúntate. ¿Qué me da energía? ¿Qué me la quita? ¿Qué consumo por hábito? ¿Qué necesito limitar?** | BLOQUE `tarjeta` + `titular` ×2 (sobretítulo «Cuando termines» y «PREGÚNTATE», en dos piezas para que la tilde de la Ú no toque el sobretítulo) + 4 burbujas de `tecleo`, una por pregunta, apiladas | a la derecha de su tarjeta | sobretítulo con el corte (f 4323) y «PREGÚNTATE» en su palabra (f 4345); cada burbuja 6 f antes de su «¿Qué» y tecleada mientras la dice (f 4364, 4408, 4437, 4476); se van juntas en f 4538 | whoosh suave al encogerse; teclado en cada burbuja |
|   |   | Y empieza a hacer **cambios reales. Reduce redes, mejora tu alimentación. Bloquea tiempo sin interrupciones.** (+aire 0,4 s) | `lista` numerada «CAMBIOS REALES»: Reduce redes · Mejora tu alimentación · Tiempo sin interrupciones | mismo bloque, a la derecha de su tarjeta | título en «cambios reales» (f 4544); filas 0,9 s antes de su palabra (f 4554, 4587, 4633); corte de vuelta en f 4730 | música de bloque |
| **CIERRE** | | | | | | |
| 27 | 4730–4805 (2:37,7–2:40,2) | **Consume menos, crea más.** (+aire 0,5 s) | `rotulo`: «Consume menos,» + «CREA MÁS» | junto a la cabeza, izquierda | nivel 1 en «Consume» (f 4733); nivel 2 en «crea» (f 4768) | — |
| 28 | 4805–4907 (2:40,2–2:43,6) | **Tu cerebro no está roto, solo está saturado.** | `palabras` lateral (clave «SATURADO»; a tamaño 0,047 para dejar ≈ 215 px de aire hasta la cara) | junto a la cabeza, izquierda | palabra a palabra (f 4805…4888) | — |
| 29 | 4907–5043 (2:43,6–2:48,1) | A veces **no necesitas añadir más cosas, necesitas quitar.** (+aire 0,6 s) | `rotulo`: «No necesitas añadir más cosas,» + «NECESITAS / QUITAR» | junto a la cabeza, izquierda | nivel 1 en «no necesitas» (f 4928); nivel 2 en «necesitas quitar» (f 4985) | — |
| 30 | 5043–5203 (2:48,1–2:53,4) | **Haz este reset, observa cómo te sientes y úsalo como punto de partida.** (+0,4 s bajo el lienzo) | BLOQUE `pantalla` + `diagrama` de 3 nodos: Haz este reset → Observa cómo te sientes → Úsalo como punto de partida | lienzo oscuro, pantalla entera | corte en «Haz» (f 5043); nodos en su palabra (f 5046, 5080, 5132) | música de cierre |
| 31 | 5203–5385 (2:53,4–2:59,5) | Si lo pruebas **dime en comentarios qué es lo que más te ha costado dejar** y cómo te has sentido después. | presentador (vuelve con asentamiento) + `cta` «Dime en comentarios: ¿qué te ha costado más dejar?» | abajo al centro | en «dime» (f 5222), hasta el corte (f 5385) | — (no pide suscribirse: sin botón) |
| 32 | 5385–5460 (2:59,5–3:02,0) | Nos vemos en el siguiente vídeo. (+1 s mirando a cámara) | presentador | — | — | la música acaba con su final |

## Piezas del catálogo: cuáles y por qué no las otras

- Usadas (14 tipos): `cifra` ×1, `palabras` ×7 (6 laterales + 1 centrada con rotulador), `slam` ×2, `rotulo` ×8, `pildoras` ×3,
  `titular` ×3, `iconos` ×2, `capitulo` ×4, `captura` ×1, `sello` ×1, `lista` ×3, `tecleo` ×4, `diagrama` ×1, `cta` ×1.
  Bloques: `pantalla` ×7, `partida` ×1, `tarjeta` ×2.
- Nunca la misma pieza tres veces seguidas: rótulo y palabras se alternan con píldoras, bloques y respiros.
- No usadas: `comparacion` y `barras` (no hay dos opciones ni datos que comparar: sería inventar), `clip` (no hay vídeo de
  apoyo; stock no), `gris` (modo de otro preajuste).
- Capturas: solo la de Wikipedia «Dopamina» (página pública, 2026-12-09). Las apps que nombra van como logos, no como
  capturas (una captura de TikTok o Instagram enseñaría contenido y caras de terceros).
