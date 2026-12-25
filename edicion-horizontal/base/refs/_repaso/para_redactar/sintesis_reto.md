# Síntesis de reto: texto para `reto.md` (2026-12-25)

Para quien redacta en el Mac. Casi todo es de `base/refs/dinamicos/estilos/reto.md`; lo de otros archivos va en la parte D.
De dónde sale cada cosa: `_repaso/NOTAS_reto.md` (7 refs de 4 canales, y lucas-survivor de contraste).

- **Parte A** (63 cambios): valen ya. El código que nombran ya está.
- **Parte B** (3): describen algo que aún no existe. Pasa cada uno solo cuando su mejora esté en `_repaso/resultados/` como aplicada.
- **Parte C**: por decidir por Lucas. No se pasa como regla.
- **Parte D**: otros archivos.

Cada propuesta **sustituye** a la frase citada, que está al pie de la letra (solo cambian los saltos de línea). Comprobado aplicando la parte A
sobre una copia: `reto.md` pasaría de 38.298 a 39.905 bytes (+4,2 %; el tope es el 15 %). Las cinco decisiones de Lucas no cambian: en la 1
solo se corrige el número del ajuste que las cumple, y en la 5 se apunta lo medido. Donde pone «—», el dato es el recuento de la ficha.

Sin id G: es de un solo estilo. Ajustes de `reto.py` que ya han cambiado:

| Ajuste (`MUSICA_NIVELES`) | Antes | Ahora | Efecto medido |
|---|---|---|---|
| `BASE` | −19 | −13,5 | la música, a ≈ 10 dB bajo la voz (10,7 y 8,8 en dos vídeos); antes, a 16,2 y 14,3 |
| `SINVOZ` | −10 | −4,5 | a 5 dB de la voz cuando nadie habla; sigue 9 dB por encima de `BASE` |
| `SECCION` | −6 | −4 | igual que sin voz |
| `TRAILER` | −16 (el de la base) | −10 | la intro, un poco más alta que el resto; con −16 habría quedado más baja |

**La regla antigua, en una frase**: la música de reto se puso a −19 suponiendo que eso eran 10 dB bajo la voz, y eran 15.

## Parte A. Valen ya

### A1. Cabecera, estado

- **Hoy dice**: «**Estado**: analizado (7 referencias + 1 de contraste, 2026-11-24); decisiones de Lucas abajo. Faltan piezas del motor (ver «Decisiones»).»
- **Qué se ve ahora**: Las 8 vueltas a ver enteras y contadas plano a plano.
- **Regla propuesta** (sustituye a la cita): «**Estado**: analizado (7 referencias + 1 de contraste, 2026-11-24; vueltas a medir enteras el 2026-12-25: `../../_repaso/NOTAS_reto.md`, que manda sobre las fichas de la tabla); decisiones de Lucas abajo.»
- **Qué código la aplica**: ninguno.

### A2. Cabecera, tabla, cámara de lucas-survivor

- **Hoy dice**: «| carrera de obstáculos | 1 cámara 360 |»
- **Qué se ve ahora**: La mano tapa la lente (4:46.8–4:58.8), el horizonte se tumba 90° (5:01.57) y no hay palo en ninguna sombra. Casi seguro; los brutos lo aclararían.
- **Regla propuesta** (sustituye a la cita): «| carrera de obstáculos | 1 cámara de acción en la mano (casi seguro) |»
- **Qué código la aplica**: ninguno.

### A3. Qué NO se hereda, § 1, ritmo

- **Hoy dice**: «Reto: 20–34 cortes/min, mediana 27; plano mediano 1,4–2,2 s (ver Números).»
- **Qué se ve ahora**: 21,1 · 23,1 · 23,3 · 23,4 · 29,7 · 30,1 · ≈ 34.
- **Regla propuesta** (sustituye a la cita): «Reto: 21–34 cortes/min, mediana 23,4; plano mediano 1,5–2,2 s (ver Números).»
- **Qué código la aplica**: el ritmo sale del EDL; `CAMBIO_CADA` no cambia.

### A4. Qué NO se hereda, § 1, música

- **Hoy dice**: «Reto: 46–100 % (mediana 78 %) y 3,6–12 dB bajo la voz (mediana 9,1).»
- **Qué se ve ahora**: 51 · 52 · 80 · 81,6 · 82 · ≈ 93 · 100 %.
- **Regla propuesta** (sustituye a la cita): «Reto: 51–100 % (mediana 82 %) y 2,7–12 dB bajo la voz (mediana 8,9).»
- **Qué código la aplica**: `MUSICA_NIVELES` en `reto.py`.

### A5. Qué NO se hereda, § 2.2

- **Hoy dice**: «El cuerpo sí va a corte seco (≈ 97 % mrbeast-extremos; ≈ 95 % plex-7d). Pero el destello blanco de 4–8 f puntúa cada gráfico en 5 de 7: ≈ 30 en jjw-rhea, 43 en mrbeast-trap, 15 en 24 s en el sorteo de fezz-21. Regla: destello solo para entrar o salir de un gráfico, nunca en la acción (mrbeast-trap: 43 destellos, 0 en juego).»
- **Qué se ve ahora**: mrbeast-extremos, 92 %; jjw-diamond, 92,3; jjw-rhea, 94,1. Destellos: 41 en jjw-rhea y 46 en mrbeast-trap.
- **Regla propuesta** (sustituye a la cita): «El cuerpo sí va a corte seco (90–98 % en las 7). Pero el destello blanco puntúa cada gráfico en 5 de 7: 41 en jjw-rhea, 46 en mrbeast-trap, 15 en 24 s en el sorteo de fezz-21. Regla: destello solo para entrar o salir de un gráfico, un recuerdo o un sitio, nunca en la acción (mrbeast-trap: 46 destellos, 0 en juego).»
- **Qué código la aplica**: `DESTELLOS`, sin cambios.

### A6. Qué NO se hereda, § 2.3

- **Hoy dice**: «Golpe animado con frenada en 2 de 7 (jjw-diamond 1,3/min; jjw-rhea 1,2/min).»
- **Qué se ve ahora**: jjw-diamond, 27 animados y solo 6 son golpes; jjw-rhea, 34, y más de la mitad abren el plano.
- **Regla propuesta** (sustituye a la cita): «Zoom animado en 2 de 7 (jjw-diamond 1,3/min; jjw-rhea 1,1/min).»
- **Qué código la aplica**: ninguno.

### A7. Qué NO se hereda, § 2.5

- **Hoy dice**: «Solo Plex sostiene tomas largas (plex-30d 9:29.87, 34 s; plex-7d ≈ 25 s).»
- **Qué se ve ahora**: La de 34 s lleva 3 saltos (9:42.32, 9:47.15, 9:51.12). Sin un corte: 17,85 s en plex-30d y 14,3 en plex-7d (12:02.96).
- **Regla propuesta** (sustituye a la cita): «Las tomas largas llegan a 14–18 s sin un corte (Plex ×2; jjw-rhea 27:46.36, con un mapa que cambia cada 2,3 s). **Lo que es la prueba no se corta**: las últimas repeticiones, 6–10 s (fezz-21 4:31.90, 9:49.92); la jugada decisiva, 4,3 s sin voz (mrbeast-trap 30:00.80).»
- **Qué código la aplica**: ninguno: es cómo se elige la toma en el EDL.

### A8. Qué NO se hereda, § 2.8

- **Hoy dice**: «0–1,45/min (mediana 0,85) frente a 3–5/min.»
- **Qué se ve ahora**: 0 · 0,7 · 0,8 · 1,3 · 1,5 · 1,7 · 2,1.
- **Regla propuesta** (sustituye a la cita): «0–2,1/min (mediana 1,3) frente a 3–5/min.»
- **Qué código la aplica**: ninguno.

### A9. Qué NO se hereda, § 3, voz en off

- **Hoy dice**: «7 de 7 tienen voz en off; 2,3–19 % donde se midió (fezz-21 2,3; plex-7d 11,6; plex-30d ≈ 19; jjw-rhea ≈ 19).»
- **Qué se ve ahora**: jjw-diamond 28,2 % (36 en la primera mitad, 21 en la segunda); jjw-rhea 20,3.
- **Regla propuesta** (sustituye a la cita): «7 de 7 tienen voz en off; 2,3–28 % donde se midió (fezz-21 2,3; plex-7d 11,6; plex-30d ≈ 19; jjw-rhea 20; jjw-diamond 28, y baja en la segunda mitad).»
- **Qué código la aplica**: ninguno.

### A10. Qué NO se hereda, receta 5

- **Hoy dice**: «(plex-30d 2:11.05–2:18.20, +6,5 %/s; jjw-diamond, +12,5 %/s bajo voz en off). Ver A decidir.»
- **Qué se ve ahora**: Ya está decidido.
- **Regla propuesta** (sustituye a la cita): «(plex-30d 2:11.05–2:18.20, +6,5 %/s; jjw-diamond, +12,5 %/s bajo voz en off): Decisión 3.»
- **Qué código la aplica**: `ZOOM_REMATE`, sin cambios.

### A11. Qué NO se hereda, receta 9

- **Hoy dice**: «→ **sube**: 20–34 cortes/min, mediana 27, sin contar cortes de escala.»
- **Qué se ve ahora**: Recuento nuevo; los golpes por corte van dentro.
- **Regla propuesta** (sustituye a la cita): «→ **igual**: 21–34 cortes/min, mediana 23,4, con los golpes por corte dentro.»
- **Qué código la aplica**: ninguno.

### A12. Qué NO se hereda, `ramon` v2, sin voz ni música

- **Hoy dice**: «**sí**: 7 de 7 (jjw-rhea lo cumple sin excepción). Matiz: 4 de 7 dejan un vacío de 1,4–4 s sin voz ni música justo antes del golpe (ver Sonido). A decidir.»
- **Qué se ve ahora**: jjw-rhea tiene 14 ratos sin voz ni música: 6:28.7 (2,1 s), 6:52.0 (2,6), 9:19.6 (2,9)…
- **Regla propuesta** (sustituye a la cita): «**sí, salvo pegado a un golpe o a una espera**: 4 de 7 dejan un vacío de 1,4–4 s justo antes del golpe (ver Sonido) y jjw-rhea, 14 de 0,6–2,9 s. Decisión 2.»
- **Qué código la aplica**: `VACIOS`, sin cambios.

### A13. Números, la tabla: Cortes/min (estimado real)

- **Hoy dice**: «| Cortes/min (estimado real) | 21 | 20,4 | 27 | 31,7 | 24,3 | 34,0 | 28,9 | **27** (20–34) | RH 14–17; receta 22–27 cambios |»
- **Qué se ve ahora**: Contados plano a plano (mrbeast-trap y fezz-21, con una parte estimada).
- **Regla propuesta** (sustituye a la cita): «| Cortes/min (contados) | 21,1 | 23,3 | 23,1 | 29,7 | 23,4 | ≈ 34 | 30,1 | **23,4** (21–34) | RH 14–17; receta 22–27 cambios |»
- **Qué código la aplica**: ninguno.

### A14. Números, la tabla: Plano mediano (s)

- **Hoy dice**: «| Plano mediano (s) | 2,2 | ≈ 2,0 | 2,17* | ≈ 1,6 | ≈ 2,0 | ≈ 1,4 | 1,5* | **2,0** (1,4–2,2) | RH 2,3–3,1; receta 2,2 |»
- **Regla propuesta** (sustituye a la cita): «| Plano mediano (s) | 2,1 | 1,97 | 2,17* | 1,67 | 2,14 | 1,57* | 1,5 | **2,0** (1,5–2,2) | RH 2,3–3,1; receta 2,2 |»
- **Qué código la aplica**: ninguno.

### A15. Números, la tabla: Planos < 1 s (%)

- **Hoy dice**: «| Planos < 1 s (%) | 17 | 18–22 | 8* | 16* | 7* | 17* | 26–29 | **≈ 17** | RH 5–13; receta ≈ 10 |»
- **Regla propuesta** (sustituye a la cita): «| Planos < 1 s (%) | 18 | 19 | 8,5* | 17 | 7,7 | 17* | 25,5 | **17** | RH 5–13; receta ≈ 10 |»
- **Qué código la aplica**: ninguno.

### A16. Números, la tabla: Cambios de escala sobre la persona /min

- **Hoy dice**: «| Cambios de escala sobre la persona /min | 3,5 | 2,1 | ≈ 3 | ≈ 3 | ≈ 1,7 (por corte) | 0 | 0,4 (por corte) | — | cada 2,5–4,5 s |»
- **Qué se ve ahora**: Golpes contados uno a uno: 45, 48, 40 + 27, 33 + 34, 12 + 9, 5 y 22.
- **Regla propuesta** (sustituye a la cita): «| Cambios de escala sobre la persona /min | 4,1 | 3,6 | 1,9 + 1,3 animados | 1,0 + 1,1 animados | 0,5 + 0,4 animados | 0,2 | 1,2 | — | cada 2,5–4,5 s |»
- **Qué código la aplica**: ninguno.

### A17. Números, la tabla: Música (% del vídeo)

- **Hoy dice**: «| Música (% del vídeo) | 46 | 52 | 80–85 | 78 | 93 | 100 | 75–82 | **78** (46–100) | 36 (ramon v2) |»
- **Regla propuesta** (sustituye a la cita): «| Música (% del vídeo) | 51 | 52 | 80 | 82 | ≈ 93 | 100 | 82 | **82** (51–100) | 36 (ramon v2) |»
- **Qué código la aplica**: ninguno.

### A18. Números, la tabla: Voz − música (dB)

- **Hoy dice**: «| Voz − música (dB) | 12,0 | 11,1 | 7,9 | 11,9 | 9,1 | 3,6 | 5,8 | **9,1** (3,6–12,0) | 14–17 (ramon v2) |»
- **Qué se ve ahora**: plex-30d y fezz-21 no se han vuelto a medir.
- **Regla propuesta** (sustituye a la cita): «| Voz − música (dB) | 12,0 | 10,5 | 7,7 | 11,8 | 8,9 | 2,7 | 5,8 | **8,9** (2,7–12,0) | 14–17 (ramon v2) |»
- **Qué código la aplica**: ninguno.

### A19. Números, la tabla: SFX confirmados /min

- **Hoy dice**: «| SFX confirmados /min | 0 | 1,2 | 0,85 | 0,81 | 0,6 | 1,0 | 1,45 | **0,85** (0–1,45) | un efecto por gráfico |»
- **Qué se ve ahora**: jjw-rhea, 67 con un molde de su campanilla.
- **Regla propuesta** (sustituye a la cita): «| SFX confirmados /min | 0 | 1,5 | 0,8 | 2,1 | 0,7 | 1,3 | 1,7 | **1,3** (0–2,1) | un efecto por gráfico |»
- **Qué código la aplica**: ninguno.

### A20. Números, nota de la tabla

- **Hoy dice**: «\* Dato del detector; el real es algo menor (el detector pierde 12–35 % de los cortes en estas fichas).»
- **Regla propuesta** (sustituye a la cita): «\* Dato del detector.»
- **Qué código la aplica**: ninguno.

### A21. Números, de qué depende: cámaras

- **Hoy dice**: «(20–21 cortes/min). Con 2–10 cámaras sale del cambio de cámara (24–34/min) y casi no hay zoom digital.»
- **Qué se ve ahora**: Plex 21,1 y 23,3; las demás, 23,1–34.
- **Regla propuesta** (sustituye a la cita): «(21–23 cortes/min). Con 2–10 cámaras sale del cambio de cámara (23–34/min) y hay menos zoom digital.»
- **Qué código la aplica**: ninguno.

### A22. Estructura, 4

- **Hoy dice**: «Las pruebas se alargan según queda menos gente (mrbeast-trap: 19 s → 2,6 → 4,5 → 6 → 11 min).»
- **Qué se ve ahora**: fezz-21 hace lo contrario.
- **Regla propuesta** (sustituye a la cita): «Según queda menos gente se alargan (mrbeast-trap: 19 s → 2,6 → 4,5 → 6 → 11 min) o se acortan (fezz-21: 10 min → 106, 60, 45 y 49 s): no hay regla.»
- **Qué código la aplica**: ninguno.

### A23. Estructura, 7, clímax

- **Hoy dice**: «**Clímax limpio.** 3 de 7 quitan gráficos nuevos y subtítulos en el pico (jjw-diamond 19:08–19:39.6, solo queda el contador; fezz-21 sin gráficos los últimos 92 s; mrbeast-extremos retira el marcador al 77 %, 18:03–18:09).»
- **Qué se ve ahora**: Sin una letra nueva: mrbeast-extremos 84 s (21:20.91–22:45.40), jjw-rhea 28 s (19:41–20:09), jjw-diamond 39 s (19:03.7–19:42.9, solo el contador).
- **Regla propuesta** (sustituye a la cita): «**Clímax limpio: del arranque del pico al resultado, ni una letra nueva**; solo sigue el contador, si es la prueba. 4 de 7: jjw-diamond 39 s (19:03.7), fezz-21 los últimos 92, mrbeast-extremos 84 (21:20.91; el marcador lo retira ya al 77 %, 18:03) y jjw-rhea 28 (19:41).»
- **Qué código la aplica**: ninguno: se mira en `hoja_textos.py`.

### A24. Progreso, lo dispara una frase

- **Hoy dice**: «(mrbeast-extremos; fezz-21 0,03–0,12 s después de la palabra, 5:20.08 → 5:20.2).»
- **Qué se ve ahora**: mrbeast-extremos 13:40.52 y 13:42.15; fezz-21, 8 de 8.
- **Regla propuesta** (sustituye a la cita): «(mrbeast-extremos; fezz-21 0,03–0,12 s después de la palabra, 5:20.08 → 5:20.2), y un poco antes se corta a quien tiene esa cifra (2 f en fezz-21, 9–10 en mrbeast-extremos).»
- **Qué código la aplica**: ninguno.

### A25. Progreso, se mueve de verdad

- **Hoy dice**: «**Se mueve de verdad**: la barra crece en pantalla (mrbeast-extremos), el corazón pierde»
- **Qué se ve ahora**: En los 13 marcadores de mrbeast-extremos la barra entra ya con su largo. Crece una vez.
- **Regla propuesta** (sustituye a la cita): «**Se mueve de verdad, y solo lo que es noticia**: con varios equipos, filas fijas y encendida solo la que se nombra (5–6 f; las demás, al 50 %); la barra crece una vez, cuando alguien adelanta (mrbeast-extremos 13:38, 17:19.0); el corazón pierde»
- **Qué código la aplica**: a mano, con `PROPIOS`; `BARRAS` lleva una sola.

### A26. Progreso, el contador

- **Hoy dice**: «el contador salta en la elipsis (jjw-diamond 735 → 1.152 en 16 s, 5:36–5:52; fezz-21 3 → 21 en un corte, 5:32.5).»
- **Qué se ve ahora**: fezz-21, 22 saltos: 2:57.97 (5 → 15), 4:01.53 (16 → 29), 7:05.68 (12 → 25). jjw-diamond 5:14.95 (10 → 390). jjw-rhea 29:21.83 (1 → 10).
- **Regla propuesta** (sustituye a la cita): «el contador salta en el corte, dentro de la misma toma y sin cambiar de tamaño (fezz-21, 22 veces: 4:01.53, 16 → 29; jjw-diamond 5:14.95, 10 → 390): se ve que falta un trozo y nadie se siente engañado. Donde hay contador, no hay zoom.»
- **Qué código la aplica**: `MARCADORES`, uno por salto (ver B1).

### A27. Progreso, dos piezas a la vez

- **Hoy dice**: «**Nunca dos piezas de juego a la vez** (jjw-diamond, jjw-rhea, dichas en su ficha).»
- **Qué se ve ahora**: jjw-diamond tiene el contador el 32 % del vídeo y lo aparta cuando entra otra pieza.
- **Regla propuesta** (sustituye a la cita): «**Dos piezas de juego a la vez como mucho, y en esquinas distintas** (jjw-diamond aparta el contador cuando entra otra).»
- **Qué código la aplica**: la esquina de cada pieza, en `plan.py`.

### A28. Sonido, cuánto se quita la música

- **Hoy dice**: «Cantidad: 0,4–2,3 cortes por minuto (plex-7d 0,37; fezz-21 0,39 + 4 tramos de prueba de 12–30 s; mrbeast-trap 0,68; plex-30d 0,73; jjw-diamond 1,1 de ≥ 2 s; jjw-rhea 1,7; mrbeast-extremos 2,3 de ≥ 1 s).»
- **Qué se ve ahora**: mrbeast-trap 11, plex-30d 5, plex-7d 7, fezz-21 9, jjw-diamond 28, mrbeast-extremos 35, jjw-rhea 139.
- **Regla propuesta** (sustituye a la cita): «Cantidad: 0,4–4,3 cortes por minuto (Plex ×2, mrbeast-trap y fezz-21 ≈ 0,5; jjw-diamond 1,3; mrbeast-extremos 1,5, de 1,7 s de mediana; jjw-rhea 4,3). **Calla debajo de la broma entera**, no solo en el remate (jjw-rhea 26:34.0, 9,3 s).»
- **Qué código la aplica**: `HUECOS_MUSICA` y ventanas `{"seco": True}`.

### A29. Sonido, subidas

- **Hoy dice**: «(mrbeast-trap 11 de 11 cañonazos de la final;»
- **Qué se ve ahora**: Los disparos son 18, con subida clara antes de 7.
- **Regla propuesta** (sustituye a la cita): «(mrbeast-trap, 7 de los 18 disparos de la final;»
- **Qué código la aplica**: ninguno.

### A30. Sonido, cantidad de efectos

- **Hoy dice**: «**SFX: 0,85/min de mediana** (0–1,45).»
- **Regla propuesta** (sustituye a la cita): «**SFX: 1,3/min de mediana** (0–2,1).»
- **Qué código la aplica**: ninguno.

### A31. Sonido, la consecuencia

- **Hoy dice**: «casilla marcada = ding bajo (jjw-rhea, 12 de 26 efectos, −11 a −22 dB respecto a la voz, 4:58.15)»
- **Qué se ve ahora**: 33 campanillas: 27 de casilla, 5 de tabla y 1 de tarjeta.
- **Regla propuesta** (sustituye a la cita): «casilla marcada = ding bajo (jjw-rhea, 27 veces, y el mismo al caer la nota en la tabla; −11 a −22 dB respecto a la voz, 4:58.15)»
- **Qué código la aplica**: ninguno.

### A32. Sonido, zooms mudos

- **Hoy dice**: «(plex ×2: 0 efectos en 38 + 28 golpes; fezz-21 y mrbeast ×2: 0; jjw-rhea: 1, el zoom de entrada de personaje, 15:42.1; jjw-diamond: 2 reacciones, 2:38.05 y 14:29.90).»
- **Qué se ve ahora**: Suenan los que presentan o descubren (jjw-rhea 15:42.1, 21:02.0, 24:48.62, 30:23.2…) y el agarre de fezz-21 (14:22.11).
- **Regla propuesta** (sustituye a la cita): «(plex ×2: 0 efectos en 45 + 48 golpes; mrbeast ×2: 0). Suenan los que presentan o descubren a alguien (jjw-rhea, 6 con soplido), 2 reacciones de jjw-diamond (2:38.05 y 14:29.90) y 5 golpes graves en fezz-21, cuando la fuerza no se ve (14:22.11).»
- **Qué código la aplica**: ninguno.

### A33. Sonido, voz y música

- **Hoy dice**: «**Voz − música 9,1 dB de mediana** (rango y causas en Números). Para un vídeo hablado como los de Lucas, 9–12 dB (las 5 referencias sin público ni narrador gritando: mediana 11,1).»
- **Regla propuesta** (sustituye a la cita): «**Voz − música 8,9 dB de mediana** (rango y causas en Números). Para un vídeo hablado como los de Lucas, 9–12 dB (las 5 referencias sin público ni narrador gritando: mediana 10,5).»
- **Qué código la aplica**: `MUSICA_NIVELES` en `reto.py`.

### A34. Escalas, por corte o por cámara

- **Hoy dice**: «mrbeast-trap: 0 punch en 220 s contados, 6–10 cámaras.»
- **Qué se ve ahora**: 6:58.55, 6:59.69, 7:00.99, 13:35.65 y 16:39.10.
- **Regla propuesta** (sustituye a la cita): «mrbeast-trap: 5 golpes en 30 minutos, 6–10 cámaras.»
- **Qué código la aplica**: ninguno.

### A35. Escalas, fezz-21

- **Hoy dice**: «fezz-21: 0,28 zooms/min, 4 de 5 en la intro; el énfasis es un corte a ×1,6–1,9 sostenido 2–3,2 s (14:22.1, 17:04.02).»
- **Qué se ve ahora**: 22 cortes a ×1,4 o más.
- **Regla propuesta** (sustituye a la cita): «fezz-21: 22 cortes a ×1,4 o más (mediana ×1,55), 10 de ellos en los 54 s de la prueba en la que menos se ve (14:22.11–15:15.58).»
- **Qué código la aplica**: ninguno.

### A36. Escalas, con una cámara

- **Hoy dice**: «plex-7d 2,1/min, mediana ×2,0 (×1,23–3,3); plex-30d 3,5/min (30 por corte + 8 animados), golpes ×2,1–3,0.»
- **Qué se ve ahora**: 48 y 45 golpes contados.
- **Regla propuesta** (sustituye a la cita): «plex-7d 3,6/min, mediana ×2,1; plex-30d 4,1/min, mediana ×2,3; fijos los 45 de esta (escala clavada hasta el corte).»
- **Qué código la aplica**: `FUERTES` y `REACCIONES` (hasta ×1,8).

### A37. Escalas, el zoom animado

- **Hoy dice**: «**Golpe animado con frenada** (jjw ×2): rampa de 6–15 f (jjw-diamond) o 9–18 f con desenfoque (jjw-rhea), meseta de 1–2,5 s y salida por corte. jjw-diamond ×1,18–1,65 (mediana ×1,29), 1,3/min; jjw-rhea ×1,57–2,15, 1,2/min, en reacciones y entradas de personaje.»
- **Qué se ve ahora**: jjw-diamond, 6 golpes animados frente a 40 por corte (×2,00). jjw-rhea, 34: 16 entran y 18 salen, y uno solo vuelve atrás.
- **Regla propuesta** (sustituye a la cita): «**El zoom animado enseña otra cosa, no subraya una frase**: 12–20 f con frenada, ×1,5–3,4, uno por minuto (jjw-rhea). Más de la mitad ABREN: nacen en una cosa y descubren quién está (13:59.44, 19:32.40, 30:23.15). En jjw-diamond manda el corte (40, a ×2,0) y los animados son 6.»
- **Qué código la aplica**: `ENTRADAS` solo cierra; abrir, solo al empezar capítulo (`ABRE_SECCION`).

### A38. Escalas, el golpe antes del remate

- **Hoy dice**: «**El punch puede entrar 0,7–0,8 s antes del remate**, en la pausa (plex-30d 4:01.94, 5:43.14).»
- **Qué se ve ahora**: mrbeast-trap 13:35.65 (×1,66) y 16:39.10 (×2,1).
- **Regla propuesta** (sustituye a la cita): «**El punch puede entrar en el silencio de antes**: 0,7–0,8 s antes del remate (plex-30d 4:01.94, 5:43.14) o entre la pregunta y la respuesta, y llega justo antes de la primera palabra (mrbeast-trap 13:35.65, 16:39.10).»
- **Qué código la aplica**: `REACCIONES`, con el ancla en la pausa.

### A39. Escalas, Z_FUERTE

- **Hoy dice**: «**Z_FUERTE: mediana ×1,6** (plex-7d 2,0; plex-30d 2,3; jjw-diamond 1,65 máx.; jjw-rhea 1,6; fezz-21 1,6 por corte). Coincide con el ×1,65 de la base: no se cambia.»
- **Qué se ve ahora**: 2,27 · 2,08 · 2,00 · 1,55.
- **Regla propuesta** (sustituye a la cita): «**Z_FUERTE**: las refs golpean a ×2 de mediana (plex-30d 2,3; plex-7d 2,1; jjw-diamond 2,0; fezz-21 1,55). Se queda el ×1,65 de la base por nitidez.»
- **Qué código la aplica**: `Z_FUERTE`, sin cambios.

### A40. Textos, cuántos

- **Hoy dice**: «0,45–2,4/min (plex-30d 0,45; mrbeast-trap 0,8; jjw-rhea 1,1; mrbeast-extremos 1,4; jjw-diamond 2; plex-7d 2,4). Sumando paneles e interfaz, 1,1–4/min.»
- **Qué se ve ahora**: Contando también las piezas de juego.
- **Regla propuesta** (sustituye a la cita): «0,6–3,8/min con las piezas de juego dentro (plex-30d 0,6; mrbeast-extremos 1,0; mrbeast-trap 1,4; plex-7d 2,4; jjw-rhea 3,2; jjw-diamond 3,8).»
- **Qué código la aplica**: ninguno.

### A41. Textos, cartela de prueba

- **Hoy dice**: «jjw-rhea carrusel 3,0–4,1)»
- **Qué se ve ahora**: 0:18.32–25:49.31, seis.
- **Regla propuesta** (sustituye a la cita): «jjw-rhea carrusel 3,0–5,7)»
- **Qué código la aplica**: ninguno.

### A42. Diferencias con la base: Cortes/min

- **Hoy dice**: «| Cortes/min | RH 14–17; receta 22–27 cambios | 27; 20–34; 7 de 7 por encima de RH |»
- **Regla propuesta** (sustituye a la cita): «| Cortes/min | RH 14–17; receta 22–27 cambios | 23,4; 21–34; 7 de 7 por encima de RH |»
- **Qué código la aplica**: ninguno.

### A43. Diferencias con la base: Plano mediano

- **Hoy dice**: «| Plano mediano | 2,2–3,1 s | 2,0 s; 1,4–2,2 |»
- **Regla propuesta** (sustituye a la cita): «| Plano mediano | 2,2–3,1 s | 2,0 s; 1,5–2,2 |»
- **Qué código la aplica**: ninguno.

### A44. Diferencias con la base: Música

- **Hoy dice**: «| Música | 36 % (ramon v2), 14–17 dB bajo la voz | 78 % (46–100); 9,1 dB (3,6–12) |»
- **Regla propuesta** (sustituye a la cita): «| Música | 36 % (ramon v2), 14–17 dB bajo la voz | 82 % (51–100); 8,9 dB (2,7–12) |»
- **Qué código la aplica**: ninguno.

### A45. Diferencias con la base: Silencio de música

- **Hoy dice**: «| Silencio de música | «se quita a propósito» | 0,4–2,3 cortes/min, vuelta con golpe en el corte (7 de 7) |»
- **Regla propuesta** (sustituye a la cita): «| Silencio de música | «se quita a propósito» | 0,4–4,3 cortes/min, vuelta con golpe en el corte (7 de 7) |»
- **Qué código la aplica**: ninguno.

### A46. Diferencias con la base: SFX

- **Hoy dice**: «| SFX | uno por gráfico al entrar | 0,85/min; en la consecuencia (4 de 7); piezas mudas al entrar (5 de 7) |»
- **Regla propuesta** (sustituye a la cita): «| SFX | uno por gráfico al entrar | 1,3/min; en la consecuencia (4 de 7); piezas mudas al entrar (5 de 7) |»
- **Qué código la aplica**: ninguno.

### A47. Diferencias con la base: Zoom sobre quien habla

- **Hoy dice**: «| Zoom sobre quien habla | corte de escala cada 2,5–4,5 s, golpe ×1,65 | zoom digital en 4 de 7 (Plex por corte, mediana ×2,0; jjw animado, ×1,3–1,6); 0 en 3 de 7 (multicámara) |»
- **Regla propuesta** (sustituye a la cita): «| Zoom sobre quien habla | corte de escala cada 2,5–4,5 s, golpe ×1,65 | golpe por corte, ×2,0 de mediana: 3,6–4,1/min con una cámara (Plex), 0,2–1,9 con varias |»
- **Qué código la aplica**: ninguno.

### A48. Dudas, cortes

- **Hoy dice**: «**Cortes**: todos los totales son estimaciones (detector + recuento a ojo de 3–5 min); márgenes de ± 25 a ± 50.»
- **Regla propuesta** (sustituye a la cita): «**Cortes**: contados; con una parte estimada en mrbeast-trap y fezz-21.»
- **Qué código la aplica**: ninguno.

### A49. Dudas, subtítulos ampliados

- **Hoy dice**: «**Subtítulos ampliados por el punch** en plex-30d (7:42.96): énfasis o descuido, no se sabe. No se copia.»
- **Qué se ve ahora**: La frase repetida sale más grande también en 3:09.7 y 9:18.1.
- **Regla propuesta** (sustituye a la cita): «**Subtítulos que crecen** en plex-30d (7:42.96, 3:09.7, 9:18.1): a propósito, al repetir la frase. No se copia sin que Lucas lo diga.»
- **Qué código la aplica**: ninguno.

### A50. Decisiones, 1 (solo el paréntesis: la decisión no cambia)

- **Hoy dice**: «~10 dB bajo la voz (`reto.py` → BASE −19)»
- **Qué se ve ahora**: Medido con `paso6_musica.py`: BASE −19 deja la música a 16,2 dB (`reset-dopamina`) y 14,3 (prueba documental). Con −13,5, a 10,7 y 8,8.
- **Regla propuesta** (sustituye a la cita): «~10 dB bajo la voz (`reto.py` → BASE −13,5; hasta el 2026-12-25, −19, que daba ≈ 15)»
- **Qué código la aplica**: `MUSICA_NIVELES` en `reto.py`.

### A51. Decisiones, 5

- **Hoy dice**: «5. **Calibración de `MUSICA_NIVELES`** y **ganancia del impacto de sección**: se comprueban en el banco de pruebas.»
- **Qué se ve ahora**: La calibración ya está medida; el impacto, no.
- **Regla propuesta** (sustituye a la cita): «5. **Calibración de `MUSICA_NIVELES`**: medida el 2026-12-25 (dB bajo la voz ≈ −BASE − 3); falta que Lucas lo oiga. La **ganancia del impacto de sección** se comprueba en el banco de pruebas.»
- **Qué código la aplica**: `reto.py`.

### A52. Decisiones, piezas que faltan

- **Hoy dice**: «**Piezas del motor que faltan para aplicar el estilo entero** (se construyen en el kit; mientras, se hace a mano con PROPIOS o se omite): corte de música en seco 1–3 s con vuelta en el corte (paso6_musica.py), marca de «vacío antes del golpe» en el plan, zoom lento hacia un remate, destello de 4–8 f, y piezas de juego en Remotion (contador fijo, barras, lista que se tacha, vidas, X de eliminado, tablero, índice de pruebas). El contador con frenada ya existe (`CONTADORES`).»
- **Qué se ve ahora**: Casi todas están hechas desde la v4.24 (el párrafo de después ya lo dice).
- **Regla propuesta** (sustituye a la cita): «**Piezas del motor que faltan** (a mano con `PROPIOS`, o se omiten): tablero, índice de pruebas y marcador de varias filas.»
- **Qué código la aplica**: ninguno.

### A53. Survivor, lo que hace bien

- **Hoy dice**: «reencuadre 360 de 4–10 f cuando cambia quien habla.»
- **Qué se ve ahora**: No es una 360: es el giro de la mano. El calambre, 14:37.03–15:01.27.
- **Regla propuesta** (sustituye a la cita): «el gag físico contado con la misma toma en dos tamaños (el calambre, 14:37.03–15:01.27); la música fuera en la decisión, la apuesta y el discurso.»
- **Qué código la aplica**: ninguno.

### A54. Survivor, la tabla: Cortes/min

- **Hoy dice**: «| Cortes/min | 16,4 | 20–34 (mediana 27) |»
- **Qué se ve ahora**: 291 contados.
- **Regla propuesta** (sustituye a la cita): «| Cortes/min | 17,2 | 21–34 (mediana 23,4) |»
- **Qué código la aplica**: ninguno.

### A55. Survivor, la tabla: Cambios de escala o punch

- **Hoy dice**: «| Cambios de escala o punch sobre la persona | 0 | 1,2–3,5/min con 1 cámara o golpe animado (4 de 7) |»
- **Qué se ve ahora**: 14:37.03, 14:55.97 y 14:59.70.
- **Regla propuesta** (sustituye a la cita): «| Cambios de escala o punch sobre la persona | 3 en todo el vídeo, por corte (×2,2–2,8), en la misma escena | 3,6–4,1/min con 1 cámara |»
- **Qué código la aplica**: ninguno.

### A56. Survivor, la tabla: Planos de más de 15 s

- **Hoy dice**: «| Planos de más de 15 s sin cambio | 5 (110,6 s, 11 % del vídeo) | plano hablado más largo 2,6 s (mrbeast-trap); nadie habla solo a cámara más de 3 s seguidos (jjw-rhea) |»
- **Qué se ve ahora**: 0:13.57, 4:12.17, 10:03.30 y 13:21.87.
- **Regla propuesta** (sustituye a la cita): «| Planos de más de 15 s sin cambio | 4 (61 s, 6 % del vídeo) | la más larga sin un corte, 14–18 s, y una por vídeo (Plex ×2, jjw-rhea) |»
- **Qué código la aplica**: ninguno.

### A57. Survivor, la tabla: Voz en off

- **Hoy dice**: «| Voz en off | 0 % | 7 de 7 (2,3–19 %) |»
- **Regla propuesta** (sustituye a la cita): «| Voz en off | 0 % | 7 de 7 (2,3–28 %) |»
- **Qué código la aplica**: ninguno.

### A58. Survivor, la tabla: Voz − música

- **Hoy dice**: «| Voz − música | 6,0 dB; −3,9 a −0,9 en los minutos 13–15 (3 min 25 s con la música encima de la voz) | 9,1 dB de mediana (3,6–12); la música solo pasa a la voz en el paintball de mrbeast-trap, con narrador gritando |»
- **Qué se ve ahora**: 36 % del tiempo con voz en la primera mitad y 53 % en la segunda.
- **Regla propuesta** (sustituye a la cita): «| Voz − música | el 44 % del tiempo con voz, la música queda a menos de 3 dB o por encima | 8,9 dB de mediana (2,7–12) |»
- **Qué código la aplica**: ninguno.

### A59. Survivor, la tabla: Silencios de música

- **Hoy dice**: «| Silencios de música | 15 (71 s), casi todos huecos entre pistas | 0,4–2,3 cortes a propósito por minuto, con golpe al volver (7 de 7) |»
- **Qué se ve ahora**: Agua fría (4:42.5), decisión de los 10 km (5:16.5), apuesta (2:22.5), discurso (3:24.5), 11.ª prueba (8:20).
- **Regla propuesta** (sustituye a la cita): «| Silencios de música | los largos caen en su sitio y en dos la música vuelve de golpe; en la despedida, 20 s solo con voz | 0,4–4,3 cortes a propósito por minuto (7 de 7) |»
- **Qué código la aplica**: ninguno.

### A60. Survivor, la tabla: Subtítulos

- **Hoy dice**: «| Subtítulos | 79 s casi seguidos al final para tapar la mezcla; un solo color | puntuales (7 de 7); color por hablante (4 de 7) |»
- **Qué se ve ahora**: 52 líneas; 86 s de bloque en 14:16–15:40.
- **Regla propuesta** (sustituye a la cita): «| Subtítulos | 90 s, casi todos seguidos, para tapar la mezcla; un solo color | puntuales (7 de 7); color por hablante (4 de 7) |»
- **Qué código la aplica**: ninguno.

### A61. Survivor, la tabla: Pico (Mud Jump

- **Hoy dice**: «| Pico (Mud Jump, 14:13.6) | una toma de 8,8 s a velocidad real, sin preparación | espera de 3,6–9,6 s o 4–5 ángulos con cámara lenta (jjw-rhea 19:54.9) |»
- **Qué se ve ahora**: Un salto en 14:13.37.
- **Regla propuesta** (sustituye a la cita): «| Pico (Mud Jump, 14:13.4) | 4 s de dudas y risas, un salto y 5 s seguidos de caída y chapuzón: bien | espera de 3,6–9,6 s o 4–5 ángulos con cámara lenta (jjw-rhea 19:56.83) |»
- **Qué código la aplica**: ninguno.

### A62. Survivor, la tabla: Acabado

- **Hoy dice**: «| Acabado | 2 erratas («ALVAREZ», «PRUBAS»); botón de suscribir en inglés | — |»
- **Qué se ve ahora**: 5:23.57–5:44.50 y otros tres tramos.
- **Regla propuesta** (sustituye a la cita): «| Acabado | erratas («ALVAREZ», «PRUBAS», «VERTIGO»); botón de suscribir en inglés; 4 tramos (38 s) con marco negro; 1 de cada 5 fotogramas repetido (24 fps sacado a 30) | — |»
- **Qué código la aplica**: ninguno.

### A63. Apartado nuevo al final de «Escalas y zooms», antes de «## Textos y gráficos»

- **Hoy dice**: nada; `reto.md` no cuenta qué función tienen los planos ni cómo se monta un chiste.
- **Regla propuesta** (se añade):

### Qué se ve y dónde está la gracia

- **Hacer y hablar, a medias** (29 % y 29 % del tiempo). El dato ocupa un 7 %, la gracia un 6 y el respiro, nada: descansa el tono, no un plano bonito.
- **Un plano sin nadie, 1–2 s.** Si pasa de 2, algo que leer o que se mueva; si la voz ya está en otra cosa, fuera. De 286 trozos así, flojean 22.
- **Al girar la cámara hacia algo, se corta el camino**: se entra cuando ya se ve (lucas-survivor 10:45.7, bien; 5:47.1, mal).
- **El chiste es de montaje**: se calla la música, se corta a quien calla o se contesta con un plano. Una o dos cosas por broma (2 por minuto).
- **La broma física, con una cámara y la misma toma**: aviso, provocación, golpe ampliado, general para ver la caída y cara (lucas-survivor 14:37.03).

- **Qué código la aplica**: `planos_vacios.py` avisa del plano que no aporta.

## Parte B. Solo si su mejora se aplica

### B1. Progreso, el contador (mejora `contador-que-salta`)

- **Hoy dice** (tras A26): «Donde hay contador, no hay zoom.»
- **Regla propuesta** (se añade detrás): «Se pide de una vez, un valor por salto: `MARCADORES = [(ancla, segundos, [(ancla, 5), (ancla, 16)], {…})]`; al pasar la meta, en amarillo (jjw-rhea 29:30.6).»
- **Qué código la aplica**: `paso3_plan.py` y `Marcador` en `Juego.tsx`.

### B2. Textos, material fuera de su sitio (mejora `fuera-de-momento`)

- **Hoy dice**: «**Material fuera de su sitio, siempre marcado** (4 de 7): «COMING UP:» con viñeta,»
- **Qué se ve ahora**: jjw-diamond 5 adelantos y 3 recuerdos; jjw-rhea 5 y 2; mrbeast-extremos 1:26.35; mrbeast-trap 0:09.31 y 12:46.93.
- **Regla propuesta** (se añade al final de esa viñeta): «Se pide en el propio recurso: `{"momento": "luego"}` o `"antes"`, que ponen la palabra en la esquina y oscurecen los bordes; el color no se toca. Si contesta a una pregunta, 1–2,5 s (jjw-rhea 16:39.77, 17:08.89, 20:55.85).»
- **Qué código la aplica**: `BROLL` en `paso3_plan.py`.

### B3. Decisiones, 5 (mejora `musica-objetivo`)

- **Hoy dice** (tras A51): «falta que Lucas lo oiga.»
- **Regla propuesta** (se añade detrás): «`paso6_musica.py` escribe a cuántos dB ha quedado y avisa si se aparta más de 2 de lo que pide el estilo.»
- **Qué código la aplica**: `paso6_musica.py`.

## Parte C. Por decidir (Lucas)

1. **¿La música, bien así?** Antes: ≈ 15 dB bajo la voz. Ahora: ≈ 10, que es lo que pediste. Nadie lo ha oído. Yo lo dejaría y lo escucharía en el primer reto.
2. **¿Golpes de más de ×1,65?** Antes: ×1,65, y ×1,8 a la cara que calla. En las refs, ×2 de mediana. Yo no lo subiría: pierde nitidez con 4K.
3. **¿Golpe ampliado a un cartel o a un cuerpo, hasta ×2,5?** Antes: a un objeto solo con el recorte escrito a mano. Es tu mejor gag de la Survivor (×2,2–2,8). Yo sí, solo en la broma física.
4. **¿Zoom lento también en una prueba tensa?** Antes: solo hacia un remate (tu decisión 3). mrbeast-trap empuja +2,9 %/s en 74 de 113 planos de una prueba. Yo lo dejaría como está.
5. **¿La etiqueta del contador más pequeña?** Antes: al 40 % de la cifra, «tal cual» como pediste. Medida otra vez, va al 24–30 %. Yo la bajaría al 30.
6. **¿Fundido corto para «más tarde»?** Antes: corte seco. jjw-diamond lo hace 27 veces con el contador quieto encima. Yo no: el número que salta ya lo dice.
7. **¿Destello con más cola?** Antes: 6 f. jjw-rhea tarda 12–13 en quedar limpio, con la mitad ya fuera a los 5. Tu decisión dice 4–8. Yo no lo tocaría.
8. **¿Temblor y golpe grave en el esfuerzo?** Antes: no existe. fezz-21 lo usa 5 veces en la misma prueba. Yo, como mucho una por vídeo.
9. **¿Entrada en espejo al cambiar de sitio?** La usas tú 20 veces en la Survivor y ninguna referencia. Si te gusta, se construye.

## Parte D. Otros archivos

### D1. `base/preferencias.md`, ritmo según las cámaras (líneas 419–430)

- **Hoy dice**: ver la cita de abajo, que copia los números viejos de `reto.md`.

  «Referencias: con 2–10 cámaras salen 24–34 cortes/min, frente a 20–21 con una (`estilos/reto.md`); en jjw-diamond cada corte es otra cámara.»
- **Qué se ve ahora**: con 2–10 cámaras, de 23,1 a 34; con una (Plex), 21,1 y 23,3. La regla de Lucas no cambia.
- **Regla propuesta** (sustituye a la cita): «Referencias: con 2–10 cámaras salen 23–34 cortes/min, frente a 21–23 con una (`estilos/reto.md`); en jjw-diamond casi cada corte es otra cámara.»
- **Qué código la aplica**: ninguno.

### D2. `base/refs/dinamicos/estilos/vlog.md`, frontera con reto

- **Hoy dice**: «lo contrario de `reto.md` (golpe en < 1 s o repetido desde 4–5 ángulos; 27 cortes/min).»
- **Regla propuesta** (sustituye a la cita): «lo contrario de `reto.md` (golpe en < 1 s o repetido desde 4–5 ángulos; 23 cortes/min).»
- **Qué código la aplica**: ninguno.

### D3. Para la unidad `global`

- `paso6_musica.py` acaba escribiendo «objetivo: de −14 a −17» en todos los estilos. En reto son 9–12 y en vlog, 14. Lo arregla `musica-objetivo`.
- `motion.py` supone todavía la calibración vieja («−27 ≈ 18,5 dB bajo»). Con la medida, −27 son unos 24. No lo he tocado.
- **Aviso antes de entregar**: 4 tramos de la Survivor llevan un marco negro de 5 px y 1 de cada 5 fotogramas está repetido. No lo hacía la skill, pero nada lo mira en el vídeo ya exportado.
