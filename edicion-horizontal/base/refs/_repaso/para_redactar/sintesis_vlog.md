# Síntesis de vlog: texto para `vlog.md` (2026-12-25)

Para quien redacta en el Mac. Casi todo es de `base/refs/dinamicos/estilos/vlog.md`; lo de otros archivos va en la parte D.
De dónde sale cada cosa: `_repaso/NOTAS_vlog.md` (15 fichas, 6 canales). «Refs» son esas 15.

- **Parte A** (62 cambios): valen ya, no dependen de ningún código.
- **Parte B** (6 cambios): describen cómo saldrá el vídeo **después** de una mejora de `mejoras_vlog.json`. Pasa cada uno solo cuando su resultado
  esté en `_repaso/resultados/` como aplicada; si se descarta, no se escribe.
- **Parte C**: por decidir por Lucas. No se pasa como regla.
- **Parte D**: avisos sobre otros archivos.

Cada propuesta **sustituye** a la frase citada, que está al pie de la letra (solo cambian los saltos de línea). Comprobado aplicando la parte A sobre una
copia: `vlog.md` pasaría de 53.007 a 54.006 bytes (+1,9 %; el tope es el 15 %). Las Decisiones de Lucas (1–5) no se tocan. De las
del Mac cambia solo la 10, que estaba «hasta calibrarlo».

## Parte A. Valen ya

### A1. Cabecera

- **Hoy dice**: «**Estado**: analizado (15 referencias nuevas, 2026-11-24); decisiones de Lucas en «Decisiones». Faltan piezas del motor.»
- **Qué se ve ahora**: Las 15 se han vuelto a ver enteras y contado plano a plano. Donde las fichas viejas (`-v2` incluidas) y las nuevas no coinciden, mandan las nuevas.
- **Regla propuesta** (sustituye a la cita): «**Estado**: analizado (15 referencias de 6 canales, 2026-11-24; vueltas a medir enteras el 2026-12-25: `../../_repaso/NOTAS_vlog.md` y `../../_repaso/fichas/vlog/`, que mandan sobre las fichas de la tabla); decisiones de Lucas en «Decisiones».»
- **Qué código la aplica**: ninguno.

### A2. Qué NO se hereda, §1

- **Hoy dice**: «Vlog: 12–29 cortes/min, mediana 22,4; plano mediano ≈ 2,0 s (ver Números). Ojo: los números de RH de §1 son del detector solo. Recontados con los jump cuts, rh-titanic pasa de 16,9 a 19,9 cortes/min y rh-avispas de 14,3 a 18,5 (sus fichas `-v2`).»
- **Qué se ve ahora**: Recuento plano a plano: de 15,1 (rh-avispas) a 37,2 (alessio-capri). rh-titanic, 673 planos; rh-avispas, 351.
- **Regla propuesta** (sustituye a la cita): «Vlog: 15–37 cortes/min, mediana 23,4; plano mediano 1,9 s (ver Números). Ojo: los números de RH de §1 son del detector solo. Contados con los jump cuts, rh-titanic pasa de 17,0 a 20,4 cortes/min y rh-avispas de 14,3 a 15,1.»
- **Qué código la aplica**: ninguno: el ritmo sale de los jump cuts del EDL.

### A3. Qué NO se hereda, §2.3

- **Hoy dice**: «Las otras 3 lo usan como sistema: vaivén ×1,26 (plex-viaje, 1,2/min), zoom lento sostenido (nil-f1, 21 % de los planos; plex-coche, 1 de cada 3 planos de monólogo). A decidir.»
- **Qué se ve ahora**: Ya está decidido por Lucas (Decisiones 1 y 2).
- **Regla propuesta** (sustituye a la cita): «Las otras 3 lo usan como sistema (plex-viaje, nil-f1 y plex-coche); aquí, solo lo que dicen las Decisiones 1 y 2.»
- **Qué código la aplica**: `VAIVENES` y `ZOOM_REMATE`, sin cambios.

### A4. Qué NO se hereda, §2.5

- **Hoy dice**: «**sí, 7 de 15** (al revés que en reto): luisito 49,8 s sin música (25:04.1–25:53.9), rh-avispas 57,5 s (2:16–3:13), nil-restaurante ≈ 10 s con la ostra (17:56.2–18:07.2), bycalitos planos de 13,3 s en el agua helada, plex-coche»
- **Qué se ve ahora**: Dos de los siete no eran planos largos: el de luisito son 13 trozos con 12 saltos y el de bycalitos lleva 6 saltos dentro. Lo que sí comparten es que el tramo va quieto (ver Dinamismo).
- **Regla propuesta** (sustituye a la cita): «**sí, 5 de 15** (al revés que en reto): rh-avispas 57,5 s (2:16–3:13), nil-restaurante ≈ 10 s con la ostra (17:56.2–18:07.2), plex-coche»
- **Qué código la aplica**: ninguno.

### A5. Qué NO se hereda, §5

- **Hoy dice**: «Punch-in ×1,15–1,3 → **solo con operador o trípode** (nil-f1 mediana ×1,17; rh-titanic ×1,22). Plex da golpes ×1,5–1,9.»
- **Qué se ve ahora**: En rh-titanic, 107 de 114 jump cuts van a la misma escala y sus 43 golpes son de ×1,74 de mediana. El ×1,22 no se sostiene.
- **Regla propuesta** (sustituye a la cita): «Punch-in ×1,15–1,3 → **solo nil-f1** (×1,16 al entrar, ×0,84 al salir). Las demás, o el mismo encuadre o un golpe de ×1,4–2.»
- **Qué código la aplica**: `ESCALAS` en `vlog.py`, sin cambios (Decisión 5; ver «Por decidir»).

### A6. Qué NO se hereda, añadido de seguimiento

- **Hoy dice**: «Foco o resalte en 3 de 15 (nil-sagrada 3 veces, 1,3–2,8 s, resto al ≈ 40 %; plex-coche foco circular, resto al 30 %, 8–10 f; nil-f1 franja con ding): coincide con `FOCOS`.»
- **Qué se ve ahora**: nil-sagrada 6 (3:47,1 · 3:48,9 · 3:51,2 · 4:31,3 · 6:48,8 · 7:06,0), rh-avispas 5 (0:04,47 · 5:57,12 · 8:16,36 · 17:18,50 · 17:57,88), rh-hotel 3 (0:00,30 · 2:57,91 · 12:42,63), plex-coche (3:20,20). Ninguno quita el color.
- **Regla propuesta** (sustituye a la cita): «Foco o resalte en 5 de 15 (nil-sagrada 6, rh-avispas 5, rh-hotel 3, plex-coche, nil-f1 franja): empieza 0–0,5 s después del corte, para que antes se vea el conjunto; el resto baja al 35–40 % de luz **sin perder el color** (`FOCOS` con `{"gris": 0}`).»
- **Qué código la aplica**: `foco.py`, sin cambios. Ojo: de serie `gris` vale 1 y deja el resto en blanco y negro; en vlog hay que pedir 0.

### A7. Qué NO se hereda, receta 2

- **Hoy dice**: «2 (frase fuerte ×1,6–1,75, 1–2/min) → **solo Plex** (1,6–2,2/min, mediana ×1,60–1,70). El resto, 0–0,5/min.»
- **Qué se ve ahora**: 11 de 15 dan golpes a una persona, mediana ×1,76. plex-viaje 130, plex-coche 117, plex-gane 69, rh-titanic 43, nil-restaurante 41, rh-hotel 29.
- **Regla propuesta** (sustituye a la cita): «2 (frase fuerte ×1,6–1,75, 1–2/min) → **11 de 15, y tanto a quien calla como a quien habla**: Plex 2,9–3,9/min a ×1,76–2; nil-restaurante, rh-titanic y rh-hotel 0,9–1,3/min; el resto, 0–0,6.»
- **Qué código la aplica**: `FUERTES` (solo sobre una frase).

### A8. Qué NO se hereda, recetas 4 y 5

- **Hoy dice**: «el único que lo usa como sistema es plex-viaje (vaivén). Ver Dinamismo. - 5 (nada de zoom lento sostenido) → **13 de 15 sí**; nil-f1 y plex-coche no. A decidir.»
- **Qué se ve ahora**: Decidido (Decisión 2).
- **Regla propuesta** (sustituye a la cita): «el único que lo usa como sistema es plex-viaje (vaivén). Ver Dinamismo.
  - 5 (nada de zoom lento sostenido) → **13 de 15 sí** (Decisión 2).»
- **Qué código la aplica**: `ZOOM_REMATE`, sin cambios.

### A9. Qué NO se hereda, receta 7

- **Hoy dice**: «→ **más en Plex**: apartes cada 2,5 min (plex-coche 12, plex-viaje 13) o cada 4 min (plex-gane 6). En el resto, 0–1.»
- **Qué se ve ahora**: plex-viaje 41, plex-coche 13, plex-gane 11, luisito 3 tandas (8:48,13 · 19:13,58 · 29:15,83), nil-sagrada 1 (6:07,80).
- **Regla propuesta** (sustituye a la cita): «→ **más en Plex** (plex-viaje 41, plex-coche 13, plex-gane 11); luisito 3 y nil-sagrada 1. Cómo son, en Dinamismo. Para nosotros, el tope de la base: 2–3 por vídeo.»
- **Qué código la aplica**: hoy, solo `FALLOS`, que satura la voz (ver B2).

### A10. Qué NO se hereda, `ramon` v2, huecos sin voz

- **Hoy dice**: «(nil-restaurante 12 de 15 huecos ≥ 2 s; plex-coche el trayecto en 3,66 s con su directo, 5:50.17; luisito la carretera, 26:21.4–26:23.6; nil-tomorrowland el festival). A decidir.»
- **Qué se ve ahora**: En luisito 26:21,4 hay voz y música. En nil-restaurante, 30 silencios de 2 s o más y solo 4 llegan a 4 s (el mayor, 5,5 s): el tope de Lucas está bien puesto.
- **Regla propuesta** (sustituye a la cita): «(nil-restaurante: 30 silencios de ≥ 2 s y solo 4 de ≥ 4 s; plex-coche el trayecto en 3,66 s con su directo, 5:50.17; nil-tomorrowland el festival). Decisión 3.»
- **Qué código la aplica**: `VACIOS`, sin cambios.

### A11. Qué NO se hereda, `ramon` v2, texto que crece

- **Hoy dice**: «solo rh-titanic deriva las tarjetas +2–6 %/s. A decidir.»
- **Qué se ve ahora**: Decidido (Decisión 4).
- **Regla propuesta** (sustituye a la cita): «solo rh-titanic deriva las tarjetas +2–6 %/s. Decisión 4: quieto.»
- **Qué código la aplica**: ninguno.

### A12. Qué NO se hereda, `ramon` v2, el recurso y su palabra

- **Hoy dice**: «recurso que enseña lo que se dice → **sí** («mira X» → plano de X a ± 3 f, nil-sagrada).»
- **Qué se ve ahora**: Adelanto mediano del plano a su palabra: nil-sagrada 12–18 f (181 casos), rh-avispas 19–21 (82), rh-titanic 16 (72), rh-hotel 9–19 (56), alessio-capri 17 (45), bycalitos 6,5 (42), alessio-24h 23 (22), luisito 0,65 s (91). Son 8 vídeos de 5 canales. Lo de ±3 f vale para el texto, no para el plano.
- **Regla propuesta** (sustituye a la cita): «recurso que enseña lo que se dice → **sí, y llega antes que su palabra** (7–23 f, 8 vídeos): el corte cae al empezar la frase o en la pausa y la cosa se nombra ≈ ½ s después. **Al revés si es el chiste, la prueba o el remate**: 5–60 f después de la palabra.»
- **Qué código la aplica**: las anclas de `BROLL` en `plan.py` (basta anclar al principio de la frase).

### A13. Números, primera nota

- **Hoy dice**: «\* Dato del detector, sin los jump cuts: el real es menor (el detector pierde el 15–35 % de los cortes en selfie).»
- **Qué se ve ahora**: Las 15 tienen ya recuento real, salvo nil-f1 y plex-coche, que llevan parte estimada.
- **Regla propuesta** (sustituye a la cita): «\* Con parte estimada: el detector daba 19,4 en las dos y pierde saltos en la misma cara (plex-coche, unos 150).»
- **Qué código la aplica**: ninguno.

### A14. Números, segunda nota

- **Hoy dice**: «\** Antes de entrar al recinto; luego manda la música del festival. \*** Música audible; debajo hay una cama casi inaudible.»
- **Qué se ve ahora**: Con el recuento de todo el vídeo ya no hacen falta esas dos llamadas en la tabla.
- **Regla propuesta** (sustituye a la cita): «\** Dato de la primera pasada, sin volver a medir.»
- **Qué código la aplica**: ninguno.

### A15. Números, de qué depende: cámara

- **Hoy dice**: «Selfie en mano con gran angular (alessio ×3, luisito, bycalitos, nil-tomorrowland): jump cut a la misma escala y sin zoom digital. Operador o trípode (nil-f1, rh-titanic): salto de escala por corte ×1,1–1,35 que tapa el jump cut. Plex (operador + selfie): golpe grande ×1,5–1,9.»
- **Qué se ve ahora**: El jump cut a la misma escala es de 11 vídeos y 6 canales, con selfie y con trípode (rh-titanic 107 de 114, alessio-24h 467 de 552, alessio-capri 298, nil-restaurante, plex-coche). alessio-capri, bycalitos y luisito sí tienen algún golpe: 10, 6 y 3.
- **Regla propuesta** (sustituye a la cita): «Selfie en mano con gran angular (alessio ×3, luisito, bycalitos, nil-tomorrowland): jump cut a la misma escala y casi ningún zoom (0–0,45/min). Trípode u operador (RH, nil-restaurante, Plex): el mismo jump cut a la vista y, además, golpes grandes, más cuanta más gente hay en cuadro. Solo nil-f1 tapa el salto con ×1,1–1,3.»
- **Qué código la aplica**: ninguno.

### A16. Números, de qué depende: 360

- **Hoy dice**: «**Cámara 360: ninguna referencia.** Con 360 se pueden hacer por reencuadre los dos encuadres de bycalitos y el giro a POV de luisito (deducción, sin medir).»
- **Qué se ve ahora**: plex-viaje lleva dos tramos con cámara 360: 0:42,43–1:13,53 y 2:50,00–3:26,07.
- **Regla propuesta** (sustituye a la cita): «**Cámara 360: una referencia**, plex-viaje (0:42.43–1:13.53 y 2:50.00–3:26.07). Con 360 se pueden hacer por reencuadre los dos encuadres de bycalitos y el giro a POV de luisito (deducción, sin medir).»
- **Qué código la aplica**: ninguno.

### A17. Números, de qué depende: creador

- **Hoy dice**: «Alessio 12–27 cortes/min y música alta (7–9,5 dB bajo la voz); Nil 17–29 y cama baja (15 dB); Plex 20–27 con golpes; RH 16–20 con voz en off; luisito 20; bycalitos 25.»
- **Qué se ve ahora**: Recuento nuevo.
- **Regla propuesta** (sustituye a la cita): «Alessio 23–37 cortes/min y música alta (7–9,5 dB bajo la voz); Nil 17–31 y cama baja (15 dB); Plex 21–24 con golpes; RH 15–20 con voz en off; luisito 19; bycalitos 27.»
- **Qué código la aplica**: ninguno.

### A18. Números, viaje frente a día a día

- **Hoy dice**: «- Cortes/min: 24,9 frente a 21. Música: 51 % frente a 34 %. Voz − música: 13,2 frente a 9,5 dB.»
- **Qué se ve ahora**: Medianas con los números nuevos (11 y 3 vídeos). La diferencia de ritmo casi desaparece, lo que da más razón a no separar el archivo.
- **Regla propuesta** (sustituye a la cita): «- Cortes/min: 23,4 frente a 24. Música: 50 % frente a 37 %. Voz − música: 13,2 frente a 9,5 dB.»
- **Qué código la aplica**: ninguno.

### A19. Estructura, 5

- **Hoy dice**: «(rh-hotel, batería agotada, 20:45.1)»
- **Qué se ve ahora**: Es un fallo de imagen de 1,6 s y 2,93 s de negro con la pila (20:44,24–20:48,81), no 0,7 s.
- **Regla propuesta** (sustituye a la cita): «(rh-hotel, batería agotada: 1,6 s de fallo de imagen y 2,9 s de negro con la pila, 20:44.24)»
- **Qué código la aplica**: ninguno.

### A20. Estructura, 6: la música antes del clímax

- **Hoy dice**: «**quitando la música 30–56 s antes, con voz** (4 de 15: rh-avispas 44 s, 12:39–13:23; rh-hotel ≈ 50 s; luisito 56 s, 24:08–25:04; alessio-vuelta 45 s antes de 7:36.35)»
- **Qué se ve ahora**: rh-avispas 47 s (12:36–13:23), rh-hotel 50 s (hasta 28:46,25), alessio-vuelta 45,5 s, nil-tomorrowland 45 s y luisito 3 min 10 s (23:11–26:21): 5 vídeos de 4 canales.
- **Regla propuesta** (sustituye a la cita): «**quitando la música 45–50 s antes, con voz** (5 de 15: rh-avispas 12:36–13:23; rh-hotel; nil-tomorrowland; alessio-vuelta antes de 7:36.35; luisito, 3 min, 23:11–26:21)»
- **Qué código la aplica**: una ventana de `VENTANAS` que acaba ahí con `{"seco": True}`.

### A21. Estructura, 6: la música en el pico

- **Hoy dice**: «En el pico, la música entra de golpe por encima de la voz (rh-avispas −2,3 dB, 13:23; rh-hotel −4 a −11 dB, 28:46) o no entra (luisito).»
- **Qué se ve ahora**: rh-avispas, 9 dB por encima en 13:23,5–13:31 y 20 menos mientras entra la voz en off; rh-hotel, 11 dB por encima (sube 28 dB en ¼ s).
- **Regla propuesta** (sustituye a la cita): «En el pico, la música entra de golpe por encima de la voz (rh-avispas +9 dB, 13:23, y baja 20 en cuanto habla la voz en off; rh-hotel +11 dB, 28:46) o no entra (luisito).»
- **Qué código la aplica**: hoy no se puede subir una sola ventana (ver B6).

### A22. Estructura, 6: el pico

- **Hoy dice**: «plex-gane 0–1 punch/min en la emoción real.»
- **Qué se ve ahora**: Ninguno sobre él durante 5 min 58 s (14:48,52–20:46,55).
- **Regla propuesta** (sustituye a la cita): «plex-gane, ni un golpe sobre él en 5:58, 14:48.52–20:46.55.»
- **Qué código la aplica**: ninguno.

### A23. Estructura, 8

- **Hoy dice**: «(rh-titanic 52 s sobre 34 planos de 1,4 s, 31:50.3)»
- **Qué se ve ahora**: La voz dura 52 s y el repaso son 32 planos en 45,1 s (31:52,64–32:37,76).
- **Regla propuesta** (sustituye a la cita): «(rh-titanic: 32 planos en 45 s, mediana 1,4 s, 31:52.64)»
- **Qué código la aplica**: ninguno.

### A24. Dinamismo, monólogo

- **Hoy dice**: «- **Monólogo o reflexión: toma más larga**, un salto cada 5–6 s (alessio-vuelta, hasta 23 s sin cortar), sin música ni texto.»
- **Qué se ve ahora**: alessio-vuelta: un salto cada 3,8–4,0 s con trípode y cada 12,35 en la playa (el más largo, 26,13 s). Tramos sin golpes ni cambios de escala: plex-gane 14:48,52–20:46,55 · rh-avispas desde 8:55 · nil-sagrada 8:54–12:57 · luisito 25:31–26:21 · rh-titanic, la pérdida del barco (22:15,40). Son 5 vídeos de 4 canales, más los monólogos de alessio-capri y alessio-vuelta.
- **Regla propuesta** (sustituye a la cita): «- **Monólogo, reflexión o momento serio: quieto.** Un salto cada 4–12 s a la misma escala, sin golpes, sin música y sin texto, dure lo que dure (plex-gane 5:58, rh-avispas de 8:55 al final, nil-sagrada 4:03).»
- **Qué código la aplica**: hoy el motor alterna escalas siempre; a mano, `ESCALAS` no se puede cambiar por tramo (ver B3).

### A25. Dinamismo, vuelta a ×1,0

- **Hoy dice**: «- **Siempre se vuelve a ×1,0 entre dos golpes**: 9 de 9 con punch. Nunca se encadenan dos escalas pequeñas (plex-gane: 13 cambios de ×1,04–1,20 frente a 61 jump cuts y 44 golpes; «o mismo encuadre o golpe grande»).»
- **Qué se ve ahora**: Dos excepciones en ≈ 470 golpes: nil-restaurante 27:28,45→27:31,78 y plex-gane 2:59→3:01.
- **Regla propuesta** (sustituye a la cita): «- **Siempre se vuelve a ×1,0 entre dos golpes** (2 excepciones en ≈ 470). Nunca se encadenan dos escalas pequeñas: «o mismo encuadre o golpe grande».»
- **Qué código la aplica**: `ESCALAS_VUELTA`, sin cambios.

### A26. Dinamismo, a quién va el golpe

- **Hoy dice**: «- **El golpe va en la primera palabra del remate o en la reacción**, también sobre quien escucha (plex-gane 2:08.06 ×1,84 sobre los tres amigos). Puede ir de golpe al ×3 para el chiste, ≈ 1 cada 5–6 min (rh-hotel 3:27.25 ×3,13; plex-coche ×2–4 con impacto, 1 cada 5 min, 7:00–7:25).»
- **Qué se ve ahora**: 10–11 vídeos de 6 canales cortan a la cara que calla o reacciona. plex-gane, 45 de 69 golpes no van sobre Plex; plex-viaje, 44 de 130 son reacciones; rh-avispas, tres de ×3 con la boca cerrada (1:49 · 7:10 · 8:55); nil-restaurante, 8 bocados sin voz. rh-hotel, 15 de ×3 o más en 31 min.
- **Regla propuesta** (sustituye a la cita): «- **El golpe va a la cara que calla, escucha o reacciona, tanto como al remate**: 0,5–1,6 s, en el corte y mudo (plex-gane 2:08.06 sobre los tres amigos; rh-avispas 7:10 con la boca cerrada; nil-restaurante, el bocado). Al ×3, solo chiste o susto y con bruto que lo aguante (rh-hotel, 1 cada 2 min).»
- **Qué código la aplica**: `FUERTES` pide una frase; la cara callada, hoy, con un `BROLL` del mismo instante y `(zoom, cx, cy)` (ver B1).

### A27. Dinamismo, reparto de los golpes

- **Hoy dice**: «- **Los golpes se gastan al principio**: plex-gane 3,7/min en los 6 primeros minutos, 1,8 en 6–12, ≤ 1 después; plex-viaje el triple en los 3 primeros minutos. En la emoción real, 0–1/min.»
- **Qué se ve ahora**: Solo se cumple en plex-gane (5,2 → 2,7 → 1,9 por minuto). plex-viaje va de 3,7 a 4,1 y nil-restaurante sube en la mesa: 2,03 por minuto frente a 0,73 de pie.
- **Regla propuesta** (sustituye a la cita): «- **Los golpes se gastan donde el encuadre no cambia** (gente sentada: nil-restaurante, 2,0/min en la mesa y 0,7 de pie), no al principio. En la emoción real, ninguno.»
- **Qué código la aplica**: ninguno.

### A28. Dinamismo, zoom animado

- **Hoy dice**: «Ninguna con rebote. A decidir.»
- **Qué se ve ahora**: Decidido (1 y 2).
- **Regla propuesta** (sustituye a la cita): «Ninguna con rebote. Decisiones 1 y 2.»
- **Qué código la aplica**: ninguno.

### A29. Dinamismo, ráfagas

- **Hoy dice**: «(luisito 19 planos en 5,05 s que aceleran de 59 f a 5 f, 0:25.42)»
- **Qué se ve ahora**: Son 6 planos en 5,05 s; dos, recorridos acelerados.
- **Regla propuesta** (sustituye a la cita): «(luisito, 6 planos en 5,05 s, 0:25.42)»
- **Qué código la aplica**: ninguno.

### A30. Dinamismo, apartes

- **Hoy dice**: «- **Apartes y gags de edición** (5 de 15): aparte B/N o de color de 0,5–4,2 s con golpe grave sobre silencio y la música cortada en seco (plex-coche 12, mediana 55 f; plex-viaje 13; plex-gane 6, ninguno en el clímax);»
- **Qué se ve ahora**: plex-viaje 41 (mediana 34 f), plex-coche 13 (66 f; queda el 14–50 % del color; el mismo golpe grave en 8), plex-gane 11 (0,7–4,2 s, 80–86 % menos color, ninguno en el clímax), luisito 3 tandas en blanco y negro con la voz intacta, nil-sagrada 1. Son 5 vídeos de 3 canales.
- **Regla propuesta** (sustituye a la cita): «- **Apartes y gags de edición** (5 de 15). El aparte es un comentario del editor y son tres cosas a la vez: color fuera (blanco y negro, o ≈ 20 %), un golpe grave y la música cortada en seco; **la voz no se toca**. 0,6–2,5 s, 2–22 f después de la frase, y el color vuelve de golpe con lo siguiente. Un color, un sentido, un sonido. Nunca en el clímax;»
- **Qué código la aplica**: hoy no hay: `FALLOS` satura la voz y deja la música (ver B2).

### A31. Sonido, silencio antes del remate

- **Hoy dice**: «**Antes del clímax, 30–56 s** (4 de 15, ver Estructura 6).»
- **Qué se ve ahora**: rh-hotel lo hace al revés cuatro veces: la música se para EN el golpe y vuelve 18–35 s después (13:22,03 · 24:38,04 · 25:40,07 · 27:12,36).
- **Regla propuesta** (sustituye a la cita): «**Antes del clímax, 45–50 s** (5 de 15, ver Estructura 6). La otra forma: la música se para **en** el golpe y vuelve 18–35 s después (rh-hotel ×4).»
- **Qué código la aplica**: `HUECOS_MUSICA`; la otra forma, acabando ahí una ventana con `{"seco": True}`.

### A32. Sonido, qué va mudo

- **Hoy dice**: «zooms y punch-in en las 9 que los tienen (plex-gane 44 de 44)»
- **Qué se ve ahora**: plex-gane 62 de 69 y plex-coche 111 de 117; rh-avispas 11 de 11. Los que suenan son impactos de chiste.
- **Regla propuesta** (sustituye a la cita): «zooms y punch-in (plex-gane 62 de 69, plex-coche 111 de 117; los que suenan son el impacto de un chiste)»
- **Qué código la aplica**: `SFX["golpe"] = None` en `vlog.py`, sin cambios.

### A33. Sonido, el aparte

- **Hoy dice**: «(Plex ×3: 13 de 13 efectos en plex-viaje son de apartes)»
- **Qué se ve ahora**: plex-viaje lleva 49 efectos, 1,5 por minuto: apartes, golpes graves y bromas.
- **Regla propuesta** (sustituye a la cita): «(Plex ×3)»
- **Qué código la aplica**: ninguno.

### A34. Sonido, uno por función

- **Hoy dice**: «- **Un sonido por función y siempre el mismo** (5 de 15):»
- **Qué se ve ahora**: 10 vídeos de 5 canales: golpe grave ×10 (plex-viaje), impacto ×6 y grave ×8 (plex-coche), impacto ×6 (plex-gane), soplo ×8 (alessio-capri), «ding» ×5 (rh-titanic), «ding» ×4 (nil-restaurante), campanilla ×3 (rh-hotel).
- **Regla propuesta** (sustituye a la cita): «- **Un sonido por función y siempre el mismo** (10 de 15):»
- **Qué código la aplica**: ninguno.

### A35. Textos, cantidad

- **Hoy dice**: «Ver A decidir (el % con texto como objetivo).»
- **Qué se ve ahora**: Decidido (8).
- **Regla propuesta** (sustituye a la cita): «No es objetivo (Decisión 8).»
- **Qué código la aplica**: ninguno.

### A36. Textos, en su palabra

- **Hoy dice**: «nil-sagrada ± 3 f; alessio-24h»
- **Qué se ve ahora**: nil-sagrada: los retratos con nombre, 0 a −7 f; el resto de gráficos, 12–18 f antes, como un recurso.
- **Regla propuesta** (sustituye a la cita): «nil-sagrada los nombres 0–7 f antes; alessio-24h»
- **Qué código la aplica**: ninguno.

### A37. Textos, cruzar cortes

- **Hoy dice**: «en 6 de 15 (alessio ×3, 1,7–2,3 s sobre jump cuts; nil-tomorrowland la tarjeta de datos sobre 3 cortes; nil-restaurante la cartela de pase sobre 1–2; rh-titanic la barra de viaje). Choca con «sale con el corte»: A decidir.»
- **Qué se ve ahora**: alessio-24h 18 de 29, alessio-capri 6 de 9, nil-restaurante 25 de 26 (hasta 3 cortes), rh-titanic también DÍA 3 y DÍA 5.
- **Regla propuesta** (sustituye a la cita): «en 6 de 15 (alessio ×3, 1,7–2,3 s sobre jump cuts; nil-restaurante 25 de 26 cartelas, hasta 3 cortes; nil-tomorrowland y rh-titanic). Decisión 6.»
- **Qué código la aplica**: ninguno.

### A38. Textos, foto de lo que no está

- **Hoy dice**: «foto a pantalla completa 12–31 f que encoge a tarjeta (nil-sagrada ≈ 23)»
- **Qué se ve ahora**: No encoge: corte, 2–3 f de fondo y la tarjeta se enfoca en 5–6 f.
- **Regla propuesta** (sustituye a la cita): «foto a pantalla completa 12–31 f y corte a tarjeta, que se enfoca en 5–6 f (nil-sagrada ≈ 23)»
- **Qué código la aplica**: ninguno.

### A39. Textos, vídeos pasados

- **Hoy dice**: «luisito 9 veces en 36 min, con doble clic»
- **Qué se ve ahora**: Son 5 tandas de vídeo viejo; las otras 4 son fotos o una nota sobre el mismo papel.
- **Regla propuesta** (sustituye a la cita): «luisito 5 veces en 36 min, con doble clic»
- **Qué código la aplica**: ninguno.

### A40. Textos, material fuera de su sitio

- **Hoy dice**: «- **Material fuera de su sitio, marcado** (6 de 15): look de recuerdo con aberración cromática y viñeta (bycalitos), media saturación con un swell 5–10 f antes del corte (plex-coche),»
- **Qué se ve ahora**: Se añaden nil-restaurante (20 planos entre 2:39 y 8:32: bordes desenfocados y colores separados) y rh-hotel (8:23,70, blanco y negro). bycalitos, 32 planos entre 23:24 y 25:06.
- **Regla propuesta** (sustituye a la cita): «- **Material de otro momento, marcado** (7 de 15): franjas y menos brillo (bycalitos), bordes desenfocados (nil-restaurante), blanco y negro (rh-hotel), media saturación con un swell 5–10 f antes del corte (plex-coche),»
- **Qué código la aplica**: ninguno por plano todavía (propuesta `recuerdo`, sin aplicar).

### A41. Textos, color de los subtítulos

- **Hoy dice**: «Color por hablante en 9 de 12: blanco el creador, amarillo el otro (nil-f1 #FED100, plex-coche #EEFD06, rh-hotel #F9F338).»
- **Qué se ve ahora**: rh-titanic da un color fijo a cada uno todo el vídeo (Ricardo #C3FF70, vendedoras #F5B000, Iván #FFA300, Rubén blanco); nil-tomorrowland, además, el nombre encima (verde #3DFFB0, amarillo #F0FF2A, lima los desconocidos).
- **Regla propuesta** (sustituye a la cita): «**Un color por persona, el mismo todo el vídeo** (9 de 12): blanco el creador y amarillo el otro si son dos (nil-f1 #FED100, plex-coche #EEFD06); si son más, uno para cada uno (rh-titanic, nil-tomorrowland).»
- **Qué código la aplica**: `SUBS = (ancla, dur, txt, color)`; en `plan.py`, una variable por persona.

### A42. En viajes, llegadas

- **Hoy dice**: «nil-tomorrowland 3 montajes de 24–27 s en el destino»
- **Qué se ve ahora**: Sin voz de verdad son dos: 14:01,93 (26 s) y 15:34,27 (24 s).
- **Regla propuesta** (sustituye a la cita): «nil-tomorrowland 2 montajes de 24–26 s en el destino»
- **Qué código la aplica**: ninguno.

### A43. En viajes, mapa en la llegada

- **Hoy dice**: «- Ninguna llegada lleva mapa (bycalitos y luisito lo dicen).»
- **Qué se ve ahora**: luisito sí: un mapa del país, de 4,33 s, en el saludo (0:37,72).
- **Regla propuesta** (sustituye a la cita): «- Mapa en la llegada: solo luisito, 4,3 s en el saludo (0:37.72).»
- **Qué código la aplica**: ninguno.

### A44. En viajes, mapas

- **Hoy dice**: «el trayecto (rh-hotel ×3; luisito 26:23.6). **Nunca en la llegada.**»
- **Qué se ve ahora**: Igual que el anterior.
- **Regla propuesta** (sustituye a la cita): «el trayecto (rh-hotel ×3; luisito 26:23.6). En la llegada, solo luisito.»
- **Qué código la aplica**: ninguno.

### A45. En viajes, rótulo de parada

- **Hoy dice**: «0,2 s después del corte, 2,4 s (nil-sagrada)»
- **Qué se ve ahora**: Dura 2,9–4,0 s y cruza el corte.
- **Regla propuesta** (sustituye a la cita): «0,2 s después del corte, 2,9–4,0 s, cruza el corte (nil-sagrada)»
- **Qué código la aplica**: ninguno.

### A46. En viajes, cartel colgante

- **Hoy dice**: «20 f de bajada + 110 f quieto + 20 f de subida, mudo,»
- **Qué se ve ahora**: Medido a 60 fps: 54/46/22, 43/84/21 y ≥ 32/90/23.
- **Regla propuesta** (sustituye a la cita): «≈ 0,8 s de bajada, 0,8–1,5 quieto y 0,4 de subida, mudo,»
- **Qué código la aplica**: ninguno.

### A47. En viajes, placa de precio

- **Hoy dice**: «placa que desliza en 3 f, 0,1–0,3 s antes de decirse,»
- **Qué se ve ahora**: Sale con el nombre de la habitación (0 a −9 f) y 6–52 f antes de la cifra.
- **Regla propuesta** (sustituye a la cita): «placa que desliza en 3 f con el nombre de la cosa, 6–52 f antes de la cifra,»
- **Qué código la aplica**: ninguno.

### A48. En viajes, total final

- **Hoy dice**: «- **Total final**: cifra grande en blanco con ding, sobre silencio (rh-avispas 22:51.0).»
- **Qué se ve ahora**: El total llega con música debajo y la campana suena 0,35 s después. Las partes no suman: 2.500 frente a 2.750 (y en plex-gane, 347.000 frente a 398.000).
- **Regla propuesta** (sustituye a la cita): «- **Total final**: cifra grande en blanco con campana 0,35 s después (rh-avispas 22:51.0). **Antes de entregar, sumar lo rotulado**: a rh-avispas y a plex-gane no les cuadra.»
- **Qué código la aplica**: ninguno: se comprueba al escribir el plan.

### A49. En viajes, captura de Google Maps

- **Hoy dice**: «2 capturas reales de Google Maps (rh-titanic)»
- **Qué se ve ahora**: Una captura como tarjeta (28:02,01) y 6 planos del mapa en el móvil (20:22–20:31).
- **Regla propuesta** (sustituye a la cita): «la captura o el móvil con Google Maps (rh-titanic 28:02.01 y 20:22)»
- **Qué código la aplica**: ninguno.

### A50. En viajes, DÍA N

- **Hoy dice**: «2–5 s, sobre un paisaje con zoom lento lineal de 2,2–3,3 %/s, tras un negro de cámara de 1–1,6 s o un respiro musical de 5–12 s (rh-titanic, 6 en 33 min; «DÍA 1 · SÁBADO» 3:12.9).»
- **Qué se ve ahora**: Duran 2,2–6,4 s y solo DÍA 2 sale de un negro (0,83 s).
- **Regla propuesta** (sustituye a la cita): «2,2–6,4 s, sobre un paisaje con zoom lento lineal de 2,2–3,3 %/s (rh-titanic, 6 en 33 min; «DÍA 1 · SÁBADO» 3:12.76).»
- **Qué código la aplica**: ninguno.

### A51. En viajes, cambio de día sin cartela

- **Hoy dice**: «la luz (plex-viaje: día → atardecer → noche).»
- **Qué se ve ahora**: rh-hotel hace lo mismo con la cámara fija: 28:11,02 y 16:59,55.
- **Regla propuesta** (sustituye a la cita): «la luz, con la cámara fija (rh-hotel 28:11.02; plex-viaje: día → atardecer → noche).»
- **Qué código la aplica**: ninguno.

### A52. En viajes, la mano en el objetivo

- **Hoy dice**: «rh-titanic 9:14.4 y 20:36.4;»
- **Qué se ve ahora**: Son tres: 9:13,5, 9:50,5 y 20:36,30.
- **Regla propuesta** (sustituye a la cita): «rh-titanic 9:13.5, 9:50.5 y 20:36.3;»
- **Qué código la aplica**: ninguno.

### A53. Decisiones, 10

- **Hoy dice**: «10. `MUSICA_NIVELES` BASE **−22** (13,7 dB bajo la voz, las 11 en español) hasta calibrarlo en el banco de pruebas.»
- **Qué se ve ahora**: Calibrado con los dos vídeos nuestros que tienen música. Con −22 quedó 18,9 dB bajo la voz en `casa-creadores` v2 (su `REVISION.md`: «algo baja») y 19,3 en `reset-dopamina`, que se subió a −19,5 antes de que Lucas lo aprobara. O sea, dB bajo la voz ≈ −BASE − 3. En las refs, 12,5 de mediana (13,7 las que van en español).
- **Regla propuesta** (sustituye a la cita): «10. `MUSICA_NIVELES` BASE **−17** (≈ 14 dB bajo la voz; las 11 en español, 13,7). Calibrado el 2026-12-25: con −22 quedaba a 19.»
- **Qué código la aplica**: `MUSICA_NIVELES` en `estilos/vlog.py`, ya cambiado (−22 → −17). **Efecto**: la música, 5 dB más alta bajo la voz en todos los vlogs. No toca lo que va sin voz (`SINVOZ`) ni el volumen final. Es de un solo estilo: sin G.

### A54. Diferencias con la base

- **Hoy dice**: «| Golpe de zoom | ×1,65, 1–2/min | ×1,6–1,7 solo en Plex (1,6–2,2/min); 0–0,5/min en el resto; siempre vuelta a ×1,0 (9 de 9) |»
- **Qué se ve ahora**: Igual que en Dinamismo.
- **Regla propuesta** (sustituye a la cita): «| Golpe de zoom | ×1,65, 1–2/min | ×1,76 de mediana (×1,16–2), 0,6/min (0–3,9; Plex 2,9–3,9); a quien calla tanto como a quien habla; siempre vuelta a ×1,0 |»
- **Qué código la aplica**: ninguno.

### A55. Dudas, cortes y plano mediano

- **Hoy dice**: «- **Cortes**: el detector pierde el 15–35 % en selfie (hasta el 43 % andando, nil-sagrada). Las cifras «reales» son estimaciones por recuento a ojo de 2–6 minutos (± 10–25 %). alessio-24h no tiene recuento: su 12,4 es un mínimo. - **Plano mediano**: en 6 fichas solo hay mediana del detector (marcadas con *); la real es menor.»
- **Qué se ve ahora**: Ya hay recuento completo en 13 de 15.
- **Regla propuesta** (sustituye a la cita): «- **Cortes**: contados plano a plano; nil-f1 y plex-coche llevan parte estimada. El detector solo pierde el 15–60 % en selfie (alessio-24h: 340 planos de 863).»
- **Qué código la aplica**: ninguno.

### A56. Dudas, música

- **Hoy dice**: «(nil-restaurante 19 % → 2,8 % real; plex-coche 53 % → ≈ 34 %; alessio-vuelta 63 % → ≈ 43 %)»
- **Qué se ve ahora**: Recontado con espectrograma.
- **Regla propuesta** (sustituye a la cita): «(nil-restaurante 19 % → 1,4 % real; plex-coche 53 % → ≈ 37 %; alessio-vuelta 63 % → 30,5 %)»
- **Qué código la aplica**: ninguno.

### A57. Dudas, zooms

- **Hoy dice**: «- **Zooms de Plex**: 40 vaivenes y 54 punch-in salen de un escaneo; con cámara en mano parte del vaivén puede ser movimiento real (solo 4 comprobados a fotograma). Los saltos ×1,5–1,8 de rh-avispas pueden ser segunda cámara.»
- **Qué se ve ahora**: Los golpes de las 15 están medidos por corte. Lo que no se distingue es si son recorte o segunda cámara.
- **Regla propuesta** (sustituye a la cita): «- **Zooms**: medidos en cada corte; no se distingue un recorte digital de una segunda cámara.»
- **Qué código la aplica**: ninguno.

### A58. Piezas del motor que faltan

- **Hoy dice**: «Mientras no estén, se hace a mano con PROPIOS o se omite: zoom de vaivén (8 f de entrada, 1,4 s, 8 f de salida); empujón acelerado hacia un rótulo (×1,75–1,9 en 12–48 f, ease-in); cartela de salto de día (flash + negro, 53 f); etiqueta pareada «sitio | hora» (también la pide `INTROS`); corte de música en seco con vuelta en el corte (= reto); sonidos de caja registradora y ding (en `estudio/public/sonidos/` hay `ping` y `chime`, no `caja`); barra de viaje con emojis; placa de precio con contador (el contador con frenada ya existe, `CONTADORES`); separador de zona temático (Remotion, por sitio).»
- **Qué se ve ahora**: Casi todo está hecho: `VAIVENES`, `CARTELAS_DIA`, `PARTIDAS`, `HUECOS_MUSICA`, `BARRAS` y `CONTADORES`; y en `sonidos/` están `caja-registradora.mp3`, `caja-registradora-larga.mp3` y `ding.mp3`.
- **Regla propuesta** (sustituye a la cita): «También están `CARTELAS_DIA`, `PARTIDAS` («sitio | hora») y `CONTADORES`; para el dinero, `caja-registradora.mp3` y `ding.mp3` en `estudio/public/sonidos/`. A mano, con PROPIOS, o se omite: empujón acelerado hacia un rótulo (×1,75–1,9 en 12–48 f, ease-in) y separador de zona temático (Remotion, por sitio).»
- **Qué código la aplica**: ninguno.

### A59. Números, la tabla

- **Hoy dice**: las 15 filas y la de la mediana, de `| alessio-vuelta | 22,4 (mín.) |…` a `| **mediana (rango)** |…`. La cabecera y la fila `base` se quedan.
- **Qué se ve ahora**: recuento plano a plano, golpes medidos en cada corte y música con espectrograma. No se han vuelto a medir la distancia voz − música, los LUFS ni la duración de la intro.
- **Regla propuesta** (sustituye a esas 16 filas):

| alessio-vuelta | 23,4 | 1,80 | 0 | 30,5 | 7,3 | 0,98 | −15,2 | corta 28,0 |
| alessio-capri | 37,2 | 1,6 | golpe ×1,58 (0,45/min) | 50** | 8,6 | 0,31 | −16,3 | corta 31,1 |
| alessio-24h | 31,6 | 1,47 | 0 (1 golpe ×1,20) | 16 | 9,5 | 0,44 | −17,7 | corta 17,7 (55 con la apertura) |
| nil-tomorrowland | 25,8 | 1,58 | 0 (2 golpes ×1,8 a objetos) | 14 | 6,1 (14 sin festival) | 0,48 | −16,0 | otra 52,5 |
| nil-f1 | 24,9* | 1,85 | salto ×1,16 (1,3/min) y ×0,84 (1,4/min) + zoom lento | 79 | 14,9 | 2,1 (0,7 en el cuerpo) | −12,8 | explicativa 39,7 |
| nil-sagrada | 30,5 | 1,73 | golpe ×1,39 (0,6/min) | 20 | 15,4 | 2,0 (1,2) | −20,9 | explicativa 103,3 |
| nil-restaurante | 16,8 | 2,64 | golpe ×1,39 (1,3/min; 2,0 en la mesa) | 1,4 | sin cama | 0,68 (0,14) | −17,8 | explicativa 41,6 |
| bycalitos | 26,8 | 1,84 | golpe ×1,24–2,67 (0,2/min) | 68** | 15,8 | 1,2 | −14,2 | explicativa 43,4 de gancho |
| luisito | 19,0 | 2,65 | 3 golpes ×1,66–2,30, en chistes | 48 | 17,4 | 0,52 | −13,3 | otra 69,6 |
| rh-hotel | 16,1 | 2,79 | golpe (0,9/min; la mitad, ×3 o más) | 50 | 17,1 | 0,16** | −15,7 | explicativa 44,4 |
| rh-titanic | 20,4 | 2,17 | golpe ×1,74 (1,3/min) | 76 | 11,4 | 0,36 | −19,0 | otra 31,0 |
| rh-avispas | 15,1 | 3,00 | golpe ×2,0 (0,5/min; ninguno desde 8:55) | 77 | 13,6 | 0,82 | −15,6 | explicativa 37,4 |
| plex-viaje | 20,7 | 1,93 | golpe ×2 (3,9/min) + vaivén ×1,26 | 52 | 11,0 | 1,5 | −12,6 | otra 42,2 |
| plex-coche | ≈ 24* | ≈ 2,0 | golpe ×1,76 (3,9/min) + zoom lento en monólogo | 37 | 13,7 | 0,90 | −13,5 | otra 59,3 |
| plex-gane | 22,7 | 2,05 | golpe ×1,87 (2,9/min) | 54 | 9,2 | 0,63 | −11,8 | otra 52,3 |
| **mediana (rango)** | **23,4** (15–37) | **1,9** (1,5–3,0) | 0,6 golpes/min (0–3,9), ×1,76 | **50** (1–79) | **12,5** (6–17) | **0,68** (0,16–2,1) | **−15,6** | **≈ 44** (18–157) |

- **Qué código la aplica**: ninguno, salvo la música (A53).

### A60. Dinamismo, «Tres maneras de cambiar la escala»

- **Hoy dice**: las tres filas `| Sin zoom digital |…`, `| Salto moderado por corte que tapa el jump cut |…` y `| Golpe grande por corte, breve |…`.
- **Qué se ve ahora**: rh-titanic y rh-avispas no saltan suave: dejan el jump cut a la vista y dan golpes. El salto moderado queda en un solo vídeo.
- **Regla propuesta** (sustituye a las tres filas):

| Mismo encuadre siempre, casi sin golpes | alessio ×3, luisito, bycalitos, nil-tomorrowland (6) | escala 1,00; 0–0,45 golpes/min, y solo para una cara o un chiste |
| Mismo encuadre y golpe grande por corte | Plex ×3, RH ×3, nil-restaurante, nil-sagrada (8) | ×1,4–2 (hasta ×4 en chistes), 0,5–3,9/min, 0,6–2,5 s, vuelta por corte |
| Salto moderado que tapa el jump cut | nil-f1 (1) | ×1,16 al entrar, ×0,84 al salir, 2,7/min |

- **Qué código la aplica**: `ESCALAS`, sin cambios (ver «Por decidir»).

### A61. Apartado nuevo al final de «Dinamismo», antes de «## Sonido»

- **Hoy dice**: nada sobre la función de los planos ni sobre el humor.
- **Qué se ve ahora**: porcentajes de las 15 fichas (NOTAS § 2, § 3 y § 4). «Detalle sin nombrar» es 0 en 13 de 15.
- **Regla propuesta** (se añade):

### Qué se ve y dónde está la gracia

- **O la cara, o lo que hace, o lo que nombra**: habla 53 % del tiempo, acción 12, detalle nombrado 8; reacción 3 (11–12 con grupo o mesa).
  Lo que se enseña es **justo** lo que se nombra, no otra cosa del mismo sitio (bycalitos 24:13.88 dice chuletas y enseña huevos).
- **Si no hay imagen de lo que se cuenta, una cara escuchando** (plex-viaje, 126 planos), nunca un sitio cualquiera.
- **El chiste es de montaje** (≈ 550 en las 15; 1,4/min): pie en serio → corte seco → cara que calla, ≤ 1 s. Sin explicarlo y casi siempre sin zoom,
  texto ni efecto. Si algo lo subraya es **quitar**: música fuera, plano quieto.

- **Qué código la aplica**: ninguno. Si la unidad `planos` cambia la regla general de planos vacíos, que aquí se queden solo los números de vlog.

### A62. Cifras sueltas

Mismo motivo que la tabla: recuento nuevo. Se cambia el literal de la izquierda por el de la derecha.

| Dónde | Hoy dice | Regla propuesta |
|---|---|---|
| §1, música | «(mediana 51 %, 3–77 %)» | «(mediana 50 %, 1–79 %)» |
| §2.6 | «plex-viaje 17 % (mucho inglés)» | «plex-viaje 13,6 % (mucho inglés)» |
| §2.8 | «0,16–2,1/min, mediana 0,48 (RH» | «0,16–2,1/min, mediana 0,68 (RH» |
| §3, ritmo | «no**: 1,3–3,8 s de plano mediano.» | «no**: 1,5–3,0 s de plano mediano.» |
| §5, ritmo | «→ **no**: ≈ 2,0 s de mediana.» | «→ **no**: 1,9 s de mediana.» |
| Receta 9 | «mediana 22,4 cortes/min (12–29).» | «mediana 23,4 cortes/min (15–37).» |
| `ramon` v2 | «**coincide**: mediana 51 % (3–77)» | «**coincide**: mediana 50 % (1–79)» |
| Estructura 5 | «rh-titanic (pierden el barco, 22:12)» | «rh-titanic (pierden el barco, 22:15.40)» |
| Sonido | «- **Música a ratos: 51 % de mediana** (3–77).» | «- **Música a ratos: 50 % de mediana** (1–79).» |
| Sonido, efectos | «- **SFX: 0,48/min de mediana** (0,16–2,1).» | «- **SFX: 0,68/min de mediana** (0,16–2,1).» |
| Textos | «1 % del vídeo con texto en plex-coche (15 textos en 29,8 min, 0,5/min)» | «1 % del vídeo con texto en plex-coche (17 textos en 29,8 min, 0,6/min)» |
| En viajes, píldora | «luisito 3:26.1, sale ya cambiado de ropa» | «luisito 3:25.7, sale ya cambiado de ropa» |
| Diferencias | «\| 22,4; 12–29 (contando jump cuts) \|» | «\| 23,4; 15–37 (contando jump cuts) \|» |
| Diferencias | «\| ≈ 2,0 s; 1,3–3,8 \|» | «\| 1,9 s; 1,5–3,0 \|» |
| Diferencias | «escala según cámara (0 zoom en 6 de 15) \|» | «el golpe grande, aparte \|» |
| Diferencias | «\| 51 % (3–77); 12,5 dB (6–17); sin voz, a nivel de la voz \|» | «\| 50 % (1–79); 12,5 dB (6–17); sin voz, a nivel de la voz \|» |
| Diferencias | «30–56 s antes del clímax (4 de 15) \|» | «45–50 s antes del clímax (5 de 15) \|» |
| Diferencias | «\| 0,48/min; suena lo que cuenta o suma; zooms mudos (9 de 9) \|» | «\| 0,68/min; suena lo que cuenta o suma; zooms casi siempre mudos \|» |
| Diferencias | «\| igual: plano largo (7 de 15) \|» | «\| igual: plano largo (5 de 15) y sin golpes ni saltos \|» |
| Diferencias | «satélite 3 de 15; ruta 4 de 15; nunca en la llegada \|» | «satélite 3 de 15; ruta 4 de 15; en la llegada, solo luisito \|» |
| Números, cabecera de la tabla | «\| zoom sobre quien habla \|» | «\| golpes y saltos de zoom \|» |
| Sonido, uno por función | «alessio-24h el mismo pop a ≈ −25 dBFS en todos los rótulos» | «alessio-24h el mismo clic en 53 de 57 palabras de rótulo» |
| §4, girar la cámara | «→ **sí, 4 de 15** (luisito 7:20, 11:02, 12:38;» | «→ **sí, 5 de 15** (alessio-capri 13 veces; luisito 7:20, 11:02, 12:38;» |
| En viajes, cámara rápida | «1 de 11 (nil-tomorrowland, 0,3–2,1 s dentro de la toma, 2,1/min, vídeo de 2022). El resto, 0.» | «suelta en 3 de 11 (nil-tomorrowland, 0,3–2,1 s dentro de la toma, vídeo de 2022; alessio-vuelta, 18 f en 25:47.33; luisito, en el título).» |
| En viajes, «X horas después» | «0 de 15 y 1 de 15.» | «0 de 15 y 4 de 15, sin rótulo.» |
| Dudas | «música 3 % (nil-restaurante) frente a 77 % (nil-f1)» | «música 1 % (nil-restaurante) frente a 79 % (nil-f1)» |

## Parte B. Solo si su mejora se aplica

El nombre final del ajuste es el que diga `_repaso/resultados/vlog_<id>.md`.

### B1. Dinamismo, a quién va el golpe (mejora `golpe-reaccion`)

- **Hoy dice**: nada de cómo se pide. Va detrás de la viñeta «El golpe va a la cara que calla…» de la parte A.
- **Qué se ve ahora**: 10–11 de 15 refs, 6 canales: `U55U4bwly0M` 0:59,88 · `wB0DI4y5iv0` 1:39,60 · `D_qSXDLKocE` 1:49 · `4-VPvXju2qI` 7:38,29 · `269pfqKCG6E` 10:01,27.
- **Regla propuesta** (se añade): «Se pide con `REACCIONES = [(ancla, segundos, {"z": 1.8})]`, también en una pieza `V`. 0,5–1,6 s, mudo, y nunca pegado a otro golpe.»
- **Qué código la aplica**: `paso3_plan.py` y `dinamica.py`. Vacío, sale lo de antes: sin G.

### B2. Dinamismo, apartes (mejora `aparte`)

- **Hoy dice**: nada de cómo se pide. Va detrás de la viñeta «Apartes y gags de edición» de la parte A.
- **Qué se ve ahora**: 5 de 15, 3 canales: `wB0DI4y5iv0` 4:16,80 · `Jqn0KR3i-Ko` 13:45,77 · `U55U4bwly0M` 7:23,43 · `7qGh-XHnuwI` 8:48,13 · `1nMiJwTiXcg` 6:07,80.
- **Regla propuesta** (se añade): «Se pide con `APARTES = [(ancla, segundos, {"look": "bn"})]` (o `"apagado"`). 2–3 por vídeo. `FALLOS` es otra cosa: para cuando algo se rompe de verdad, y ahí sí se estropea la voz.»
- **Qué código la aplica**: `paso3_plan.py`, `paso4_render.py`, `paso5_audio.py` y `paso6_musica.py`. Vacío, sale lo de antes: sin G.

### B3. Dinamismo, momento serio (mejora `tramo-tranquilo`)

- **Hoy dice**: nada de cómo se pide. Va detrás de la viñeta «Monólogo, reflexión o momento serio: quieto» de la parte A.
- **Qué se ve ahora**: 5 de 15, 4 canales: `U55U4bwly0M` 14:48,52 · `D_qSXDLKocE` 8:55 · `1nMiJwTiXcg` 8:54 · `7qGh-XHnuwI` 25:31 · `4-VPvXju2qI` 22:15,40.
- **Regla propuesta** (se añade): «Se marca con `TRANQUILO = [(ancla, ancla)]`: dentro, todo a ×1,0 y sin golpes.»
- **Qué código la aplica**: `paso3_plan.py` y `dinamica.py`. Vacío, sale lo de antes: sin G.

### B4. En viajes, cartela de salto de día (mejora `cartela-dia-legible`). De base: G016

- **Hoy dice**: «Cartela de 53 f: 7 f de blanco → 39 f de negro con el texto al 4,1 % → 3 f de blanco;»
- **Qué se ve ahora**: 3,5 % del alto en `USAb2UK3RBQ` (5:45,13 · 15:26,83 · 21:21,90), 4,1 en `-20xkn9-zms`, 8,1–13,1 en `4-VPvXju2qI`, ≈ 10 en `U55U4bwly0M` (8:16,03) y 26 en `D_qSXDLKocE` (11:20,58). La nuestra sale al 2,2: en el móvil no se lee.
- **Regla propuesta** (sustituye a la cita): «Cartela de 53–55 f: 7 f de blanco → 39 f de negro con el texto al 4 % (`CARTELA_DIA_ALTO`) → 3 f de blanco;»
- **Qué código la aplica**: `Intro.tsx` (`CartelaDia`) y `paso3_plan.py`.
- **Ajuste**: `CARTELA_DIA_ALTO`. **Antes**: 0.022. **Ahora**: 0.04. **Regla antigua, en una frase**: el texto de la cartela de cambio de día iba al 2,2 % del alto. Para `base/CAMBIOS_GLOBALES.md` (G013–G015 ya están cogidos en `fallos.md`):

```json
{"id": "G016", "fecha": "2026-12-25", "tipo": "ajuste", "nombre": "CARTELA_DIA_ALTO", "antes": 0.022, "ahora": 0.04,
 "regla_antes": "El texto de la cartela de cambio de día (CARTELAS_DIA) iba al 2,2 % del alto del cuadro."}
```

### B5. Textos, nombres de persona (mejora `nombre-en-cabeza`)

- **Hoy dice**: «etiqueta pequeña (≈ 4 % de letra) sobre la cabeza solo en la primera aparición (rh-titanic, 4);»
- **Qué se ve ahora**: 5 de 15, 3 canales: `4-VPvXju2qI` 2:28,35 · 3:44,99 · 5:58,52 · 7:31,18; `K50kF-qmtIQ` 3:35 y 4:30; `D_qSXDLKocE` 1:15,8; `wB0DI4y5iv0` 5:40; `1nMiJwTiXcg` 1:43,33.
- **Regla propuesta** (sustituye a la cita): «etiqueta pequeña (≈ 4 % de letra) sobre la cabeza, sin flecha, que la sigue 1–3 s y solo en la primera aparición (RH ×3, plex-viaje): `TRK` con `{"cabeza": True}`. Solo nombres que se dicen o que da el creador;»
- **Qué código la aplica**: `paso3_plan.py` y `Seguido` en `Graficos.tsx`. Sin la opción, sale lo de antes: sin G.

### B6. Decisiones, 9 (mejora `musica-en-su-ventana`)

- **Hoy dice**: «9. **Música por encima de la voz** solo en el clímax (2 de 15), como recurso puntual.»
- **Qué se ve ahora**: 5 de 15, 3 canales: `K50kF-qmtIQ` 28:46,25 (+11 dB) · `D_qSXDLKocE` 13:23,5 (+9) · `U55U4bwly0M` 14:17,60 (+4,6) · `4-VPvXju2qI` 27:04,55 (a nivel) · `-20xkn9-zms` 27:50,8 (crece 14,7 s).
- **Regla propuesta** (sustituye a la cita): «9. **Música por encima de la voz** solo en el clímax (5 de 15), como recurso puntual: `("pista", a0, a1, {"db": 3})`. En cuanto alguien habla, vuelve a su sitio.»
- **Qué código la aplica**: `paso6_musica.py`. Sin `db`, sale lo de antes: sin G.

## Parte C. Por decidir (Lucas)

Nada de esto se aplica ni se escribe como regla.

| | Hoy | Propuesta | Por qué decide él |
|---|---|---|---|
| **1. Saltos suaves entre golpes** | `ESCALAS` de ×1,0 a ×1,3 (Decisión 5) | Mismo encuadre siempre (`[1.0]`) y solo golpes de verdad | Lo hacen así 11 vídeos de 6 canales; el salto suave queda en nil-f1. Pero lo decidió él, y se nota: el vídeo va más quieto entre golpes |
| **2. Fuerza del golpe** | ×1,65 | ×1,75 | La mediana de las refs es ×1,76. Con 4K a 4K se pierde nitidez a partir de ×1,7 |
| **3. Volumen de la música** | Con el `.py` viejo, 19 dB bajo la voz | Ya puesto a ≈ 14 (A, Decisión 10) | Se ha medido, pero nadie lo ha oído. Si le molesta, `MUSICA_NIVELES = {"BASE": -19.5}` en su `ajustes.py`: es lo de `reset-dopamina` v2, que aprobó |
| **4. Conciertos y espectáculos** | Como mucho 4 s solo con el directo (Decisión 3) | Hasta 25 s si el directo es a lo que se ha ido | Solo lo hace nil-tomorrowland (24 y 26 s); en el resto su tope acierta. Ojo: la música de un concierto tiene derechos |
| **5. Subtitular las bromas** | Subtítulo solo a quien se oye mal | También el remate seco | Solo nil-f1 (15 de 16) |
| **6. Efecto en un corte, sin gráfico** | Los efectos van pegados a gráficos | Un soplo al cambiar de sitio sin rótulo, o un golpe en un chiste | Lo usan alessio-capri (8) y plex-coche (6). Se puede pasar de rosca y Claude no lo oye |

## Parte D. Otros archivos

**D1. `base/refs/dinamicos/estilos/INTROS_corta_vs_explicativa.md`, línea 78.**

- **Hoy dice**: «foto 12–31 f a pantalla completa en su palabra y encoge a tarjeta con marco y pie sobre un fondo negro texturado único»
- **Qué se ve ahora**: a 1 fotograma no encoge (`1nMiJwTiXcg`): corte, 2–3 f de fondo y la tarjeta se enfoca en 5–6 f.
- **Regla propuesta** (sustituye a la cita): «foto 12–31 f a pantalla completa en su palabra y corte a tarjeta con marco y pie, que se enfoca en 5–6 f, sobre un fondo negro texturado único»
- **Qué código la aplica**: ninguno.

**D2. G013 (`V_CHARLA`), en `para_redactar/fallos.md`.** Entre sus apoyos cita a rh-titanic con ×1,22 «3–5 por minuto» y a bycalitos con ×1,04–1,09. El recuento
nuevo no lo sostiene: rh-titanic deja el salto a la vista (107 de 114) y sus golpes son de ×1,74; bycalitos da 6 golpes en 26 min. El ajuste puede quedarse:
siguen en pie `plex-gane`, `plex-coche`, `jjw-diamond` y `elxokas` (3 canales), y hace en las piezas `V` lo mismo que ya se hace en las `T` (Decisión 5). Al redactarlo, quitar
esas dos citas y corregir el recuento. Si Lucas dice que sí a C1, `V_CHARLA` no hace falta en vlog.

**D3. La música de los otros estilos parte de la misma suposición equivocada.** Los comentarios de `reto.py`, `documental.py` y `motion.py` calculan con la voz a −8,5 dB de la pista.
Medido en dos vídeos nuestros, está a ≈ −3. Es una cuenta, no una medida en cada estilo:

| Estilo | `BASE` | Se creía | Sale a |
|---|---|---|---|
| motion | −27 | 18,5 dB bajo la voz | ≈ 24 (`reset-dopamina` tuvo que ponerse a −19,5 en su plan) |
| documental | −21,5 | 13 | ≈ 18,5 |
| reto | −19 | 10,5 | ≈ 16 |

No los he tocado: no son de esta unidad. Va en `mejoras_vlog.json` como `musica-calibrada`, sin aplicar, para la unidad `global`.
