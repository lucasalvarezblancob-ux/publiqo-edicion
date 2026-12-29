# Síntesis de dinámicos: texto para `CONTEXTO.md` (2026-12-26)

Para quien redacta en el Mac. Todo es de `base/refs/dinamicos/CONTEXTO.md`, menos la parte D.
De dónde sale cada cosa: `_repaso/NOTAS_dinamicos.md` (15 vídeos de 6 canales y 3 mapas). «Refs» son esos 15. Nombres cortos, en su primera tabla.

- **Parte A** (32 cambios): valen ya. Ninguno depende de código ni cambia cómo sale un vídeo, así que no hay entrada nueva en `CAMBIOS_GLOBALES.md`.
- **Parte B** (4 cambios): describen piezas de `mejoras_dinamicos.json`. Cada uno se pasa solo si su resultado está en `_repaso/resultados/` como aplicado.
- **Parte C**: por decidir por Lucas. No se pasa como regla.
- **Parte D**: avisos sobre otros archivos.

Cada propuesta **sustituye** a la cita, que está al pie de la letra (solo cambian los saltos de línea). Comprobado sobre una copia: con la parte A,
`CONTEXTO.md` pasa de 22.302 a 24.523 bytes (+10,0 %); con A y B, a 24.811 (+11,3 %). El tope es el 15 %.
No se tocan las frases de Lucas ni el objetivo de ritmo (punto 9 de la receta). La receta 7 y la primera regla de G006 no están aquí porque ya las
cambian `vlog_aparte.md` y `reto_fuera-de-momento.md`: no se pisan.

## Parte A. Valen ya

### A1. Cabecera

- **Hoy dice**: «Análisis del 2026-11-11 sobre 9 vídeos (4 h 40 min): 5 de **Rubén Holgado** y 4 de **Paul Cuffaro**.»
- **Qué se ve ahora**: Se han vuelto a ver enteras 18: 15 vídeos de 6 canales y 3 mapas. Avispas y Titanic se midieron en el grupo vlog.
- **Regla propuesta** (sustituye a la cita): «Análisis del 2026-11-11 sobre 9 vídeos (4 h 40 min): 5 de **Rubén Holgado** y 4 de **Paul Cuffaro**. Vueltos a medir enteros, con Plex, Xokas, Grefg, Valero y los mapas, el 2026-12-26: `../_repaso/NOTAS_dinamicos.md` y `../_repaso/fichas/dinamicos/`, que mandan sobre las fichas de aquí.»
- **Qué código la aplica**: ninguno: es documentación.

### A2. Cabecera, Fiabilidad

- **Hoy dice**: «**Fiabilidad**: cortes, niveles de música/voz y transcripción están medidos con herramienta. Proporción de b-roll, voz en off y número de punch-ins salen de muestreo (un minuto de cada tres) o recuento a ojo. Los efectos de sonido NO se han escuchado: están deducidos de picos de audio + imagen (cifra orientativa).»
- **Qué se ve ahora**: Cortes, golpes de zoom, función de cada plano y efectos se han contado uno a uno. La voz en off y el % de b-roll no se han vuelto a medir.
- **Regla propuesta** (sustituye a la cita): «**Fiabilidad**: cortes, golpes de zoom y efectos, contados uno a uno; niveles y transcripción, con herramienta. La proporción de b-roll y de voz en off sigue siendo de muestreo (un minuto de cada tres). Nadie ha ESCUCHADO la música ni los efectos: son pistas medidas.»
- **Qué código la aplica**: ninguno: es documentación.

### A3. § 1, aviso

- **Hoy dice**:

```markdown
> **Ojo (estudio de estilos, 2026-11-24)**: los cortes/min de esta tabla son del detector solo y son MÍNIMOS: con los
> jump cuts contados a ojo salen un 15–35 % más (RH Titanic 16,9 → 19,9/min). Las fichas nuevas dan las dos cifras.
```
- **Qué se ve ahora**: 9 de 9 con los saltos contados: entre un 5 % (sumo) y un 22 % (koi) más que el detector.
- **Regla propuesta** (sustituye a la cita):

```markdown
> **Ojo**: cortes contados uno a uno, con los saltos dentro de la toma. Salen entre un 5 y un 22 % más que con el detector, que con mucho barrido de cámara se pasa (Plex día 1: 22 en vez de 19).
> Con *, del detector.
```
- **Qué código la aplica**: ninguno: es documentación.

### A4. § 1, tabla

- **Hoy dice**:

```markdown
| RH Yakutia | 26:12 | 14,5 | 4,1 | 2,6 | 1,0–9,2 | 8 % | 21 % | 75 % | 16,9 dB |
| RH Avispas | 23:13 | 14,3 | 4,2 | 3,1 | 1,4–7,8 | 5 % | 26 % | 76 % | 13,6 dB |
| RH Sumo | 21:30 | 16,2 | 3,7 | 2,5 | 0,9–7,2 | 13 % | 21 % | 80 % | 9,9 dB |
| RH Titanic Amazonas | 32:58 | 16,9 | 3,5 | 2,3 | 0,9–8,0 | 11 % | 18 % | 75 % | 11,7 dB |
| RH Mejor trabajo | 25:11 | 14,2 | 4,2 | 3,0 | 1,3–9,0 | 6 % | 26 % | 67 % | 12,4 dB |
| PC Got home (farm) | 32:03 | 6,9 | 8,7 | 5,5 | 1,6–19,1 | 6 % | 54 % | 78 % | 18,4 dB |
| PC Koi | 33:58 | 7,6 | 7,9 | 5,6 | 1,9–16,6 | 2 % | 56 % | 68 % | 13,8 dB |
| PC Mystery egg | 32:59 | 6,8 | 8,8 | 4,8 | 1,4–20,6 | 5 % | 48 % | 76 % | 17,6 dB |
| PC Grouper | 51:15 | 6,8 | 8,8 | 4,3 | 1,2–23,7 | 7 % | 45 % | 72 % | 15,5 dB |
```
- **Qué se ve ahora**: Planos reales: 459 · 351 · 366 · 673 · 408 · 249 · 316 · 265 · 391.
- **Regla propuesta** (sustituye a la cita):

```markdown
| RH Yakutia | 26:12 | 17,5 | 3,4 | 2,3 | 1,0–6,7 | 9 % | 17 % | 75 % | 16,9 dB |
| RH Avispas | 23:13 | 15,1 | 4,0 | 3,0 | 1,3–7,3 | 5 % | 23 % | 77 % | 13,6 dB |
| RH Sumo | 21:30 | 17,0 | 3,5 | 2,4 | 0,9–6,5 | 12 % | 19 % | 80 % | 9,9 dB |
| RH Titanic Amazonas | 32:58 | 20,4 | 2,9 | 2,2 | 0,9–8,0* | 13 % | 13 % | 76 % | 11,7 dB |
| RH Mejor trabajo | 25:11 | 16,2 | 3,7 | 3,0* | 1,3–9,0* | 6 %* | 26 %* | 63 % | 12,4 dB |
| PC Got home (farm) | 32:03 | 7,7 | 7,7 | 5,0 | 1,5–17,5 | 7 % | 51 % | 78 % | 17,7 dB |
| PC Koi | 33:58 | 9,3 | 6,5 | 4,9 | 1,7–13,5 | 2 % | 50 % | 69 % | 15,2 dB |
| PC Mystery egg | 32:59 | 8,0 | 7,5 | 4,8 | 1,4–15,6 | 5 % | 49 % | 71 % | 17,6 dB |
| PC Grouper | 51:15 | 7,6 | 7,9 | 4,0 | 1,4–19,5 | 5 % | 43 % | 72 % | 15 dB |
```
- **Qué código la aplica**: ninguno: es documentación.

### A5. § 2.3

- **Hoy dice**: «3. **Sin zoom animado sobre quien habla.** Trípode = escala 1,00. El dinamismo viene de cambiar de plano, de la cámara en mano y, en RH, de saltos de escala por corte.»
- **Qué se ve ahora**: Zoom lento sobre quien habla: 0 de 15. El salto dentro de la toma va a la vista y a la misma escala en 11 de 15 vídeos de 4 canales (yakutia, más de 60 frente a 23 golpes; koi, 59; d10, 111).
- **Regla propuesta** (sustituye a la cita): «3. **Sin zoom animado sobre quien habla** (0 de 15). Trípode = escala 1,00. El dinamismo viene de cambiar de plano, de la cámara en mano, del salto dentro de la toma (a la vista y a la misma escala) y, en RH, de golpes por corte a quien calla o contesta.»
- **Qué código la aplica**: ninguno nuevo. Nuestro reparto de escalas no cambia: ver «Por decidir» 3.

### A6. § 2.4

- **Hoy dice**: «4. **Música de cama casi continua** (67–80 % del vídeo), 12–18 dB bajo la voz;»
- **Qué se ve ahora**: RH, 63–80 %; PC, 69–78 %. En los otros: Plex, 18–30 %; Xokas, 10 y 17 %; Grefg, 60 %; Valero, 54 %.
- **Regla propuesta** (sustituye a la cita): «4. **Música de cama casi continua** (63–80 % del vídeo; Plex y Xokas, 10–30 %, a ráfagas), 12–18 dB bajo la voz;»
- **Qué código la aplica**: ninguno. El 30–40 % de Lucas (abajo) no se toca: queda entre los dos grupos.

### A7. § 2.5

- **Hoy dice**: «se sostienen en plano largo (20–85 s).»
- **Qué se ve ahora**: yakutia 17:32.89, 118,95 s sin un corte; café, 114,5 s; egg 12:08.66, 102,7 s; valero 15:24.10, 77 s; farm 7:37.9, 75 s; sumo 17:50.37, 57,9 s. En ninguno hay un golpe de zoom.
- **Regla propuesta** (sustituye a la cita): «se sostienen en plano largo (35–119 s) y quietos: ni golpes ni saltos de escala.»
- **Qué código la aplica**: `TRANQUILO` en `plan.py`.

### A8. § 2.8

- **Hoy dice**: «8. Efectos de sonido escasos fuera de intro y gráficos (estimación: < 1/min PC; 3–5/min RH, pegados a gráficos).»
- **Qué se ve ahora**: Contados: yakutia 44 (1,7/min), sumo 16, mejor-trabajo 14; grouper 5, farm 4, egg 1, koi 0. Mudos 22 de 23 golpes en yakutia, 50 de 51 en d1, 43 de 43 en d4 y 61 de 61 en d10.
- **Regla propuesta** (sustituye a la cita): «8. Efectos de sonido escasos: 0–0,1/min PC y 0,6–1,7/min RH, siempre de algo que se ve (capa, reloj, casilla, barrido). El mismo hecho, el mismo sonido. Los golpes de zoom, los subtítulos y los focos, mudos.»
- **Qué código la aplica**: `SFX` en `paso5_audio.py`, sin cambios.

### A9. § 3, Ritmo

- **Hoy dice**: «**Ritmo**: 3,5–4,2 s/plano (mediana 2,3–3,1). Gancho 1,2–1,7 s/plano; cuerpo 3–6 s; montajes 2,2–3,1 s; reflexión final 1,5–2,1 s; clímax en plano largo (57 s avispa en el brazo; 124 s baño helado; 58 s combate).»
- **Qué se ve ahora**: Media de 2,9 (titanic) a 4,0 s (avispas); mediana de 2,2 a 3,0. El baño tiene dos cortes antes (17:30.38 y 17:32.89).
- **Regla propuesta** (sustituye a la cita): «**Ritmo**: 2,9–4,0 s/plano (mediana 2,2–3,0). Gancho 1,2–1,7 s/plano; cuerpo 3–6 s; montajes 2,2–3,1 s; reflexión final 1,5–2,1 s; clímax en plano largo (57 s avispa en el brazo; 119 s baño helado; 58 s combate).»
- **Qué código la aplica**: ninguno: es documentación.

### A10. § 3, marcador

- **Hoy dice**: «mapa de niveles (8 apariciones de 1,8–4,6 s),»
- **Qué se ve ahora**: yakutia: 11 veces; faltaban 2:15.50, 12:47.07 y 16:44.44.
- **Regla propuesta** (sustituye a la cita): «mapa de niveles (11 apariciones de 1,2–4,6 s),»
- **Qué código la aplica**: `LISTAS` y `BARRAS`, sin cambios.

### A11. § 3, Zooms

- **Hoy dice**: «**Punch-in por corte** en tres escalas: ×1,5 énfasis (1,2–1,4 s y vuelve), ×2 remate con texto, ×2,5+ para el chiste.»
- **Qué se ve ahora**: yakutia 23 golpes (0,9/min), sumo 24 (1,1), mejor-trabajo 13 (0,5). Desde 10:47, 7 de los 9 de yakutia van a caras calladas.
- **Regla propuesta** (sustituye a la cita): «**Punch-in por corte**, 0,5–1,1 por minuto y mudo: ×1,5 para seguir hablando (1,2–1,4 s y vuelve); ×2–2,5 o más casi siempre a una cara que calla o contesta.»
- **Qué código la aplica**: `FUERTES` y `REACCIONES`; el tope sigue en ×1,8.

### A12. § 4, Ritmo

- **Hoy dice**: «**Ritmo**: 7,9–8,8 s/plano (mediana 4,3–5,6); la mitad de los planos pasa de 5 s; tomas habladas de 40–85 s.»
- **Qué se ve ahora**: La toma más larga: koi 35,5 s, farm 42,1, grouper 58,1, egg 102,7. egg: 22 cortes/min en tráiler y venta, 6,8 en la historia. grouper: 10,7 hasta la tienda, 6,0 después.
- **Regla propuesta** (sustituye a la cita): «**Ritmo**: 6,5–7,9 s/plano (mediana 4,0–5,0); la mitad de los planos pasa de 5 s; pasar de 40 s en una toma es raro. Dos ritmos por vídeo: rápido en tráiler y venta, 6–7 cortes/min en la historia.»
- **Qué código la aplica**: ninguno: es documentación.

### A13. § 4, tráiler

- **Hoy dice**: «- **Tráiler en frío 22–27 s**: 10–11 planos del vídeo en orden cronológico, **con su frase y sonido originales**, sin locución. Música desde el s 1–3, que **se apaga 2–3 veces** para dejar una frase limpia. El último plano es el más largo (6 s) y remata con frase gancho»
- **Qué se ve ahora**: Huecos de música: farm 1–2, koi 3, egg 3, grouper 5. grouper lo monta desordenado (18:05–28:10) y su plano más largo es otro (0:11.51).
- **Regla propuesta** (sustituye a la cita): «- **Tráiler en frío 22–27 s**: 10–11 planos del vídeo, casi siempre en orden, **con su frase y sonido originales**, sin locución. Música desde el s 1–3, que **se apaga de 1 a 5 veces** para dejar una frase limpia y vuelve en un corte. El último plano suele ser el más largo y remata con frase gancho»
- **Qué código la aplica**: `HUECOS_MUSICA`; `intros.md`, tráiler en directo (parte D).

### A14. § 4, fecha

- **Hoy dice**: «- **Cartela de fecha** blanca sobre negro (fuente ancha ultranegra), 1,4–1,5 s latiendo 3 veces con la música + ~1 s de negro en silencio»
- **Qué se ve ahora**: koi 0:23.16: 55 → 72 → 46 → 66 → 55 % del ancho. Igual en egg 0:23.96 y grouper 0:26.99. Negro: 0,7–1,7 s.
- **Regla propuesta** (sustituye a la cita): «- **Cartela de fecha** blanca sobre negro (fuente ancha ultranegra), 1,3–1,5 s en cinco tamaños que saltan con la música + 0,7–1,7 s de negro en silencio»
- **Qué código la aplica**: ninguno: a Lucas no le gusta el texto a escalones.

### A15. § 4, recursos

- **Hoy dice**: «corte en la acción (mano suelta el pez → cámara sumergida, 6 veces);»
- **Qué se ve ahora**: koi 17:51.34, 18:24.57, 19:04.98 y 19:52.99.
- **Regla propuesta** (sustituye a la cita): «corte en la acción (la mano suelta el pez → otra cámara, aún fuera, que entra en el agua sin cortar; koi, 6 planos);»
- **Qué código la aplica**: ninguno: es documentación.

### A16. § 4, elipsis

- **Hoy dice**: «elipsis por corte seco al paso ya hecho (construcción de 9 min en tiempo real, sin timelapse).»
- **Qué se ve ahora**: farm 22:05.06 (10 s), grouper 4:00.01, 12:06.23 y 40:47.48, egg 1:31.59 (1 s).
- **Regla propuesta** (sustituye a la cita): «elipsis por corte seco al paso ya hecho; el time-lapse, corto y contado (farm 22:05, 10 s; grouper, 3).»
- **Qué código la aplica**: ninguno: es documentación.

### A17. § 5, ritmo

- **Hoy dice**: «- Ritmo objetivo: 3,5–5 s/plano de media; intro 1,2–2 s; clímax en plano largo.»
- **Qué se ve ahora**: Es la propuesta anterior a `ramon` v1. Lucas la vio poco dinámica y el objetivo de ahora está más abajo (receta, punto 9): hoy el archivo dice dos cosas distintas.
- **Regla propuesta** (sustituye a la cita): «- Ritmo objetivo: el punto 9 de la receta de abajo (lo fijó `ramon` v1); intro 1,2–2 s/plano; clímax en plano largo.»
- **Qué código la aplica**: `dinamica.py`, sin cambios.

### A18. § 5, zooms

- **Hoy dice**: «- Zooms suaves: lento 1–3 %/s en fijos, paisajes y rótulos; punch-in por corte ×1,15–1,3 (más suave que el ×1,5 de RH).»
- **Qué se ve ahora**: Lo mismo: la receta de abajo ya dice ×1,6–1,75 para la frase fuerte.
- **Regla propuesta** (sustituye a la cita): «- Zoom lento de 1–3 %/s solo en fijos, paisajes y rótulos; los golpes, los de la receta de abajo.»
- **Qué código la aplica**: `dinamica.py`, sin cambios.

### A19. Seguimiento (2026-11-11)

- **Hoy dice**: «Solo en el gancho y en presentaciones de personaje (etiquetas con nombre 4:06–4:14).»
- **Qué se ve ahora**: mejor-trabajo: 6 nombres en letra de píxeles, de 0:54.25 a 9:51.83. sumo: 2:29.32, 5:36.70 y 10:20.32.
- **Regla propuesta** (sustituye a la cita): «En el gancho y la primera vez que sale cada persona o animal.»
- **Qué código la aplica**: `TRK` con `{"cabeza": True}`.

### A20. Dinamismo, entrada

- **Hoy dice**: «Los días 10 y 16 de Plex están precalculados pero sin ficha.»
- **Qué se ve ahora**: Ya la tienen (`f7XyEQsj5ac` y `hL1PE7EzghM`).
- **Regla propuesta** (sustituye a la cita): «Fichas nuevas de todos, y de los días 10 y 16 de Plex, en `../_repaso/fichas/dinamicos/`.»
- **Qué código la aplica**: ninguno: es documentación.

### A21. Cifras por referencia, tabla

- **Hoy dice**:

```markdown
| Plex día 1 | 1,82 s | 25 % | 22 | cortes, punch de golpe, insertos-chiste, ráfagas 1,1/min |
| Plex día 4 | 2,07 s | 21 % | ~20 | lo mismo; todo zoom en 1 fotograma; 17 insertos de 0,15–0,6 s |
| TheGrefg Tailandia | 2,79 s | 9 % | ~13 | punch de golpe alterno x1,0 ↔ x1,2–1,4; fotos y mapa |
| Xokas santuario | 7,0 s | 3 % | 6,5 | **zooms animados dentro del plano: 10,7/min** |
| Xokas café | 4,04 s | 2 % | 7,1 | punch por corte x1,5 (1 de cada 4 cortes); zooms animados solo en el monólogo |
| Lucas Valero zoo | 4,24 s | 12 % | 9,3 | gancho de ráfaga, mapa de ruta, sistema de rótulos (casi sin zooms) |
```
- **Qué se ve ahora**: d1: 148 barridos contados como cortes. d4: 89 saltos sin ver. Xokas santuario: 203 zooms del objetivo y 10 recortes de montaje. Café: 25 golpes, no 41.
- **Regla propuesta** (sustituye a la cita):

```markdown
| Plex día 1 | 2,41 s | 14 % | 19,0 | 51 golpes (2,1/min, x2,05), la frase que vuelve, insertos-chiste |
| Plex día 4 | 1,78 s | 23 % | 26,8 | 43 golpes (2,9/min, x2,1), 26 a otra persona; saltos en la toma |
| Plex día 10 | 2,28 s | 13 % | 21,4 | 61 golpes (3,0/min, x2,25), a racimos en los diálogos |
| Plex día 16 | 1,75 s | 26 % | 27,2 | 69 golpes (4,6/min, x2,0), 40 a otra persona |
| TheGrefg Tailandia | 2,82 s | 9 % | 16,7 | 48 golpes (2,5/min, x1,34), casi todos en la mitad ligera |
| Xokas santuario | 5,82 s | 3 % | 7,7 | **el objetivo de su cámara: 10,2/min**; de montaje, 10 recortes |
| Xokas café | 4,08 s | 2 % | 7,4 | 25 golpes (1,1/min, x1,5); 12 zooms animados, juntos en 44 s |
| Lucas Valero zoo | 3,48 s | 13 % | 11,5 | gancho de ráfaga, mapa de ruta, rótulos y notas; 4 golpes |
```
- **Qué código la aplica**: ninguno: es documentación.

### A22. Receta 1

- **Hoy dice**: «(Plex x1,13–1,27 en jump cuts, Grefg x1,2–1,4).»
- **Qué se ve ahora**: En Plex los saltos de la toma van entre ×0,90 y ×1,08: 111 en d10, 89 en d4.
- **Regla propuesta** (sustituye a la cita): «(Grefg x1,2–1,4; Plex, Rubén y Paul saltan a la misma escala).»
- **Qué código la aplica**: `ESCALAS` en `dinamica.py`, sin cambios.

### A23. Receta 2

- **Hoy dice**: «(Plex x1,6–2,0; Xokas x1,5–1,8)»
- **Qué se ve ahora**: Medianas: d1 ×2,05, d4 ×2,1, d10 ×2,25, d16 ×2,0; grefg ×1,34; café ×1,51; santuario ×1,79. d10: 12–16/min en cuatro diálogos y ninguno de 10:01 a 14:16.
- **Regla propuesta** (sustituye a la cita): «(Plex x2,0–2,25; Xokas x1,5–1,8; a racimos en los diálogos y ninguno en lo que se explica)»
- **Qué código la aplica**: `Z_FUERTE` (×1,65), `REACCIONES` y `TRANQUILO`, sin cambios.

### A24. Receta 4, entrada

- **Hoy dice**: «(Xokas: x1,4 en 20 f a 60 fps)»
- **Qué se ve ahora**: santuario: ninguno animado en montaje. Solo en el café, 12 entre 21:41.04 y 22:25.36.
- **Regla propuesta** (sustituye a la cita): «(idea de Xokas, que lo hace con el objetivo)»
- **Qué código la aplica**: `ENTRADAS`, sin cambios.

### A25. Receta 5

- **Hoy dice**: «(ninguna de las seis referencias lo usa a cámara). El plano de recurso va fijo; si dura más de ~3 s, corte de escala a la mitad (x1,0 → x1,25).»
- **Qué se ve ahora**: 0 de 15. Adelanto del recurso: de 0,15 a 0,7 s de mediana en 10 vídeos de 4 canales; en una lista, de −1 a 6 f (yakutia, sumo); el chiste, 4–9 f después de la frase (valero 7:16.40, 8:51.18 y 13:31.78).
- **Regla propuesta** (sustituye a la cita): «(0 de 15 a cámara). El plano de recurso va fijo; si dura más de ~3 s, corte de escala a la mitad (x1,0 → x1,25). Entra algo antes de su palabra o encima; en una lista, clavado; si es un chiste, después de la última sílaba.»
- **Qué código la aplica**: el ancla de `BROLL`; `timing_textos.py` solo mira los textos.

### A26. Textos, palabra-golpe

- **Hoy dice**: «- **Palabra-golpe / subtítulo de énfasis** que crece a escalones x1 → x1,15 → x1,3 cada 8–9 f (Plex: x1 → x1,5 → x2 cada 15 f a 60 fps).»
- **Qué se ve ahora**: Plex da un salto (×1 → ×1,55, d1 12:23.45 y 23:14.30; ×1,3–1,4 en 8 palabras de d16), cuando la persona repite la palabra. Lucas ya dijo cómo crece: «se zumea a trozos, no es suave».
- **Regla propuesta** (sustituye a la cita): «- **Palabra-golpe / subtítulo de énfasis** que crece, continuo y suave (correcciones de Lucas, abajo), sobre todo cuando la persona repite la palabra (Plex).»
- **Qué código la aplica**: `Golpe` en `Graficos.tsx`, sin cambios.

### A27. Correcciones de `ramon` v2, texto que crece

- **Hoy dice**: «(Sustituye a la regla de «crece a escalones» de más arriba.)»
- **Qué se ve ahora**: La regla de arriba ya no dice eso.
- **Regla propuesta** (sustituye a la cita): «(Lo contrario de Plex, que salta.)»
- **Qué código la aplica**: ninguno. La frase de Lucas se queda igual.

### A28. Textos, lugar

- **Hoy dice**: «(Xokas, Grefg, Plex), 3–3,5 s,»
- **Qué se ve ahora**: santuario 0:00.75–0:03.77; grefg 0:07.37, 3,47 s. En Plex d1, sin píldora, 2,47 y 1,45 s.
- **Regla propuesta** (sustituye a la cita): «(Xokas y Grefg; Plex, sin píldora), 3–3,5 s,»
- **Qué código la aplica**: ninguno: es documentación.

### A29. Textos, subtítulos

- **Hoy dice**: «(Xokas: 0,85/min; Lucas Valero solo a las cuidadoras).»
- **Qué se ve ahora**: Santuario: 17 de 17 líneas son de quien no lleva micro. Valero lleva 284 (el 20 % del tiempo), sin criterio fijo. Cambio de color: sumo 7:48.84, d4 11:27.42.
- **Regla propuesta** (sustituye a la cita): «(Xokas: 0,95/min, todas de quien no lleva micro). Un color por persona: si otra repite la frase, el texto se queda y cambia de color.»
- **Qué código la aplica**: `SUBS` (texto y color).

### A30. Mapas

- **Hoy dice**: «Nada de mapa plano vectorial con fundidos.»
- **Qué se ve ahora**: § 11 de las notas: J23, mUA y aFf.
- **Regla propuesta** (sustituye a la cita): «Nada de mapa plano vectorial con fundidos. **Estos tiempos son los nuestros, los que aprobó Lucas.** En las refs el vuelo dura 0,6–2,4 s, el borde se dibuja en 2 de 3, el relleno tarda 0,9–1,2 s y la etiqueta no rebota en ninguna.»
- **Qué código la aplica**: `MapaSatelite.tsx`, sin cambios.

### A31. Mapas, otros usos

- **Hoy dice**: «(Lucas Valero, 7 veces, 2,2–2,6 s)»
- **Qué se ve ahora**: valero: 2,3–3,0 s; los 7 traen la música con ellos.
- **Regla propuesta** (sustituye a la cita): «(Lucas Valero, 7 veces, 2,3–3,0 s, y la música entra con él)»
- **Qué código la aplica**: ninguno: es documentación.

### A32. Al final del archivo

- **Hoy dice**: «- **Texto en el fotograma de su palabra, ±3 f** (11 de 15 lo miden): la regla de siempre, ahora con tolerancia fija.»
- **Qué se ve ahora**: Notas § 4, 5, 6, 7 y 9.
- **Regla propuesta** (se añade detrás de la cita, como apartado nuevo):

```markdown
## Lo que añade la segunda pasada (2026-12-26)
- **La música dice cuándo escuchar** (15 de 15): se calla para la respuesta, la cifra o la cara muda y vuelve en el corte. Antes de lo más grande calla más:
  18,5 s (grouper, revelación) o 90 s con voz (Plex día 1, el jeep). `HUECOS_MUSICA` y ventanas `{"seco": True}`.
- **Un plano sin cara vale** si la frase manda mirar eso, si una mano señala, si es una búsqueda que acaba en algo o si va sin voz, con música y menos de 4 s.
  Falla cuando alguien dice «mira» y no se ve, y en la cola de un giro de cámara. De 11 s en adelante, solo con nota o varios planos.
- **Las bromas, después de lo serio y no dentro** (valero: 0 en los elefantes y 3 en los 23 s siguientes).
- **Letras detrás de la persona: 0 de 15.** No sale de estas refs: es decisión de Lucas (G012) y sigue igual.
- **La reflexión final, con planos que no han salido** (sumo, 22 de 25; Grefg, 9 de 9).
```
- **Qué código la aplica**: `planos_vacios.py`, `HUECOS_MUSICA`, `TRANQUILO`, `DETRAS`.

## Parte B. Solo si se aplica su mejora

### B1. Motion graphics (`panel-lateral`)

- **Hoy dice**: «(foto en tarjeta), para situar»
- **Qué se ve ahora**: 7 de 15 vídeos, 4 canales. Vídeos y minutos, en `mejoras_dinamicos.json`.
- **Regla propuesta** (sustituye a la cita): «(foto en tarjeta; `PANEL` al lado de la cara si importa cómo lo cuenta), para situar»
- **Qué código la aplica**: `PANEL` en `paso3_plan.py`.

### B2. Lo que añade la segunda pasada (`cara-sin-musica`)

- **Hoy dice** (texto de la parte A): «`HUECOS_MUSICA` y ventanas `{"seco": True}`.»
- **Qué se ve ahora**: 5 de 15, 2 canales; con el plano del chiste, 2 más. Vídeos y minutos, en `mejoras_dinamicos.json`.
- **Regla propuesta** (sustituye a la cita): «`HUECOS_MUSICA`, ventanas `{"seco": True}` y, con la cara muda, `{"musica": False}` en `REACCIONES`.»
- **Qué código la aplica**: `paso3_plan.py` y `paso6_musica.py`.

### B3. Textos y títulos (`comentario-en-cabeza`)

- **Hoy dice**: «entre *asteriscos* = comentario del editor (Plex).»
- **Qué se ve ahora**: 5 de 15, 2 canales. Vídeos y minutos, en `mejoras_dinamicos.json`.
- **Regla propuesta** (sustituye a la cita): «entre *asteriscos* = comentario del editor (Plex); sobre la cabeza, lo que esa persona calla: `TRK` con `{"cabeza": True, "dice": True}`, que valida el creador.»
- **Qué código la aplica**: `TRK` en `paso3_plan.py`.

### B4. Receta 4 (`abre-rapido`)

- **Hoy dice**: «Zoom-out de 12 f al abrir sección.»
- **Qué se ve ahora**: 4 de 15, 4 canales; más 2 de reto. Vídeos y minutos, en `mejoras_dinamicos.json`.
- **Regla propuesta** (sustituye a la cita): «Zoom-out de 12 f al abrir sección o, con `ABRE`, para descubrir lo que rodea a una cara o a una cosa.»
- **Qué código la aplica**: `ABRE` en `paso3_plan.py`.

## Parte C. Por decidir (Lucas)

Nada de esto se aplica ni se escribe como regla.

| | Antes (hoy) | Después | Por qué decide él |
|---|---|---|---|
| **1. La frase que vuelve** | «Ningún trozo de bruto sale dos veces»: `paso3` se para, salvo con `REPETIR_OK` | Se puede reponer la promesa de alguien, con su voz (0,7–2,3 s, más cerca o en gris), cuando pasa lo contrario. Dos o tres por vídeo | Lo hacen 5 vídeos de 3 canales; en Plex d1, ocho veces (8:04.40 … 22:10.03). Pero él corrigió dos repeticiones en alimentacion v1 |
| **2. Lo que se le pide al editor** | `preferencias.md`: las «instrucciones al cámara o al editor» no son recuperables | Se quedan si se cumplen o se contestan en pantalla: «¿Entro vídeo?» y entra (valero 13:31.78) | 5 vídeos de 3 canales. Es una regla escrita, y depende del humor de cada creador |
| **3. Saltos dentro de la toma** | Nunca dos planos seguidos de la misma toma con la misma escala | La misma escala, a la vista, y el golpe solo para quien calla o contesta | 11 de 15 lo hacen así, y 11 de 15 en vlog. Es su Decisión 5 de vlog: la misma pregunta que en `sintesis_vlog.md`, C1 |
| **4. Fuerza del golpe** | ×1,65, tope ×1,8 | ×2–2,25 en la cara que calla | Es la mediana de los 4 Plex y de los remates de Rubén. Con 4K a 4K quedan 1.080 o 960 líneas |
| **5. Apartes de color** | Gris, dos o tres por vídeo | Cada color con un sentido: gris, lo que se escapa; rojo, la barbaridad. Seis o más | valero lleva 7; Plex d16, 14 en 15 minutos. Choca con «el color no se toca» |
| **6. Barrido al cambiar de sitio** | Corte seco | Empuje de 0,3 s en el sentido en que andan, con soplido, y al revés al volver | 4 vídeos de 3 canales (café 7:17.08 y 9:33.32). Es gusto |
| **7. Foco corto** | En gris, 2–5 s, con fundido | Además, uno de golpe y casi negro, 0,6–1,7 s | 5 vídeos de 2 canales (yakutia, cinco). El de ahora lo pidió él |
| **8. Lo que es de otro día** | «Siempre marcado» | Basta con la frase que lo anuncia y un cambio de música en el corte | farm lo hace así 2 de 2 (11:12.27 y 22:49.94). Solo un canal |
| **9. La etiqueta del mapa** | Rebota a ×1,08, siempre a los 2,2 s | Sin rebote y cuando se dice el nombre | 0 de 3 la hacen rebotar. Pero el mapa le gustó tal como está |

## Parte D. Otros archivos

| Archivo | Hoy dice | Propuesta |
|---|---|---|
| `base/intros.md`, tráiler en directo | «apaga 2–3 veces para dejar una frase limpia; el último plano es el más largo y deja la sorpresa sin enseñar.» | «apaga de 1 a 5 veces para dejar una frase limpia y vuelve en un corte; el último plano suele ser el más largo y deja la sorpresa sin enseñar.» |
| `base/refs/dinamicos/estilos/vlog.md`, golpes de Plex | 1,6–2,2/min, mediana ×1,60–1,70 | No se cambia: es de sus vídeos de 2025–26. En la serie de 2023 son 2,1–4,6/min y ×2,0–2,25; si se cita a Plex, decir de qué año |
| `base/refs/dinamicos/estilos/vlog.md`, música | Mediana del 51 % | No se cambia. Plex 2023 va del 18 al 30 %: por eso el 30–40 % de Lucas no es poco |
