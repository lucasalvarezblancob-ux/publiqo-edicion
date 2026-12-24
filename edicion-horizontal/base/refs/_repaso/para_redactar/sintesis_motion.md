# Síntesis de motion: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. Todo es del archivo `base/refs/estudio/estilos/motion.md`; motion está aislado, así que nada va a la base ni lleva id G.
De dónde sale cada cosa: `_repaso/NOTAS_motion.md` (21 fichas, 9 canales). «Refs» son esas 21.

- **Parte A** (18 cambios): valen ya, no dependen de ningún código.
- **Parte B** (10 cambios): describen cómo saldrá el vídeo **después** de una mejora de `mejoras_motion.json`. Pasa cada uno solo cuando su resultado esté en
  `_repaso/resultados/` como aplicada; si se descarta, se queda el texto de hoy.
- **Parte C**: por decidir por Lucas. No se pasa como regla.

Cada propuesta **sustituye** a la frase citada, que está al pie de la letra (solo cambian los saltos de línea). Comprobado aplicándolas todas sobre una copia:
`motion.md` pasaría de 31.347 a 33.266 bytes con la parte A (+6,1 %) y a 33.892 con las dos (+8,1 %; el tope es el 15 %).
Donde una propuesta añade un punto o una viñeta («6. …», «- …»), va en su propia línea.

## Parte A. Valen ya

### A1. `motion.md`, cabecera

- **Hoy dice**: «**Estado**: analizado (16 refs, 2026-12-08/09, medidas a 1 fotograma en el Windows; con `motion.py` y `Motion.tsx`), probado»
- **Qué se ve ahora**: Se han vuelto a ver enteros los 16 vídeos y se han añadido 5 de Nate Gentile: 21 de 9 canales.
- **Regla propuesta** (sustituye a la cita): «**Estado**: analizado (21 refs de 9 canales, 2026-12-08/24, medidas a 1 fotograma en el Windows; con `motion.py` y `Motion.tsx`), probado»
- **Qué código la aplica**: ninguno.

### A2. `motion.md`, cabecera

- **Hoy dice**: «Sale de 16 fichas en `../<creador>/`: Adrián Sáenz ×5, camposgym ×4, Aleix Treso ×2, Arnas St, Caffeinated Blogger, vidIQ, Yeray Artajo y Matt Penny. Los hallazgos cruzados, con cada cifra y su ficha, están en `../NOTAS_motion.md`.»
- **Qué se ve ahora**: Igual que el anterior. Donde las dos notas no coinciden, vale la segunda pasada (medida a 1 fotograma sobre el vídeo entero).
- **Regla propuesta** (sustituye a la cita): «Sale de 21 fichas: Adrián Sáenz ×5, Nate Gentile ×5 (NG), camposgym ×4, Aleix Treso ×2, Arnas St, Caffeinated Blogger, vidIQ, Yeray Artajo y Matt Penny. Los hallazgos cruzados están en `../NOTAS_motion.md` (primera pasada) y `../../_repaso/NOTAS_motion.md` (segunda; manda si no coinciden).»
- **Qué código la aplica**: ninguno.

### A3. `motion.md`, § 2, título

- **Hoy dice**: «## 2. Cómo se anima (las reglas que comparten las 16)»
- **Qué se ve ahora**: Son 21.
- **Regla propuesta** (sustituye a la cita): «## 2. Cómo se anima (las reglas que comparten las refs)»
- **Qué código la aplica**: ninguno.

### A4. `motion.md`, § 2.4

- **Hoy dice**: «4. **Cada pieza entra en su palabra, y los retardos no son fijos**: en todas las tiras el «stagger» lo marca la voz.»
- **Qué se ve ahora**: Medido en 6 de 21 refs de 5 canales (`0uNJM6IGacI`, `rStytOzzLwo`, `R9HLtrNlRj4`, `RFyozYt443U`, `AdSRM63p9PA`, `Xibz3kAQ_Zo`): el corte cae en la primera palabra de la frase (≤ 4–10 f) y el objeto, el color o la marca, después, en la suya. Lo contrario se nota: `4FyQ-_3jDh4` 11:43,12 y `wiGnEnTsihc` 5:14, la cifra llega tarde.
- **Regla propuesta** (sustituye a la cita): «4. **Dos relojes: el corte o el bloque entra con la frase** (≤ 10 f de su primera palabra) **y cada pieza, en su palabra.** Los retardos no son fijos: el «stagger» lo marca la voz.»
- **Qué código la aplica**: nada nuevo: las anclas de `BLOQUES` y las de `en` / `texto_en` de `motion_plan.py`.

### A5. `motion.md`, § 2.5

- **Hoy dice**: «5. **Nada se queda quieto, pero poco.** Las capturas derivan ≈0,45 %/s (`deriva`),»
- **Qué se ve ahora**: Fotogramas quietos: 21,5 % en `DBdC5Y5vNuo` y 48–83 % en los cinco de Nate Gentile; en `reset-dopamina` v2, el 4,2 %. En 6 de 21 refs (NG ×5, `DBdC5Y5vNuo`) el dibujo cambia cada 0,5–2 s mientras la frase tiene verbo y luego se queda 1–3 s quieto (`KFRyal9l72o` 10:37,10–10:45,68: 2,4 s quieto al final).
- **Regla propuesta** (sustituye a la cita): «5. **Se mueve con el verbo y luego se para 1–3 s**, para que se lea; quieto del todo no: las capturas derivan ≈0,45 %/s (`deriva`),»
- **Qué código la aplica**: nada nuevo: es cómo se reparten las anclas en el plan.

### A6. `motion.md`, § 2.5

- **Hoy dice**: «Al presentador se le acerca un 1,2 %/s (`CREEP`, de +0,4 a +2,5 %/s en las refs) y vuelve en cada corte.»
- **Qué se ve ahora**: 13 de 21 refs, 6 canales, no tienen deriva en la cara (camposgym ×4, medido 0 en 582,8 s de `4FyQ-_3jDh4`; Nate Gentile ×5; `CCUSpJkAfgU`, `DBdC5Y5vNuo`, `enk-QHmP6DY`, `rStytOzzLwo`). Donde la hay: +0,50 %/s (`R9HLtrNlRj4`), 0,44–0,97 (`_cL6dYjz5H0`), 0,1–0,55 (`2drvLH-3o0Q`). El dato viejo contaba a camposgym con deriva, y a 1 fotograma no la tiene; el valor no se toca porque Lucas aprobó la v2 con él (ver «Por decidir»).
- **Regla propuesta** (sustituye a la cita): «Al presentador se le acerca un 1,2 %/s (`CREEP`, aprobado en `reset-dopamina` v2; en las refs, 13 de 21 van quietas y el resto casi siempre a 0,1–1 %/s: § 11) y vuelve en cada corte.»
- **Qué código la aplica**: `CREEP` en `motion.py`, sin cambios.

### A7. `motion.md`, § 2.10

- **Hoy dice**: «resaltador 1,04 em del texto; palabra gigante 9–23; píldora CTA 6,5–13.»
- **Qué se ve ahora**: El texto más pequeño que se lee, en % de alto de mayúscula: 3,0 en `2drvLH-3o0Q` y `RFyozYt443U`, 3,1 en `0uNJM6IGacI` y `M_1IGXSQX_g`, 4,3 en `DBdC5Y5vNuo`, 4,5 en `M578pw7lrqY`, 4–6 en `AdSRM63p9PA` y `4FyQ-_3jDh4` (8 de 21, 5 canales). Lo que baja de ahí sale en las fichas como fallo suyo. En `reset-dopamina`, el sobretítulo de la lista de 1:32 mide ≈1,8 %.
- **Regla propuesta** (sustituye a la cita): «resaltador 1,04 em del texto; palabra gigante 9–23; píldora CTA 6,5–13. **Nada que haya que leer, por debajo del 3 %** (alto de mayúscula; 32 px a 1080p), tampoco un sobretítulo.»
- **Qué código la aplica**: hoy se cumple a mano (`tam`); con la mejora `letra-minima`, `MOTION_LETRA_MIN = 0.03`.

### A8. `motion.md`, § 3, modo `pantalla`

- **Hoy dice**: «(CG lo usa en unas vueltas sí y en otras no)»
- **Qué se ve ahora**: `Xibz3kAQ_Zo` asienta 13 de 29 vueltas (×1,18, 42 f) y `4FyQ-_3jDh4` 16 de 47 (×1,20); `wiGnEnTsihc`, 13 de 23. Los 76 f desde ×1,245 siguen dentro de lo medido.
- **Regla propuesta** (sustituye a la cita): «(CG lo usa en una de cada dos o tres vueltas)»
- **Qué código la aplica**: `"asienta": False`, como hoy.

### A9. `motion.md`, § 3, última viñeta de presentador solo

- **Hoy dice**: «(mediana de las refs: ≈27 s; CG llega a 70–80 s en el cuerpo, AT a 4,5 s).»
- **Qué se ve ahora**: Qué hace volver a la cara, visto en 8 de 21 refs de 3 canales (Nate Gentile ×5, `0uNJM6IGacI`, `R9HLtrNlRj4`, `eSKtElOffVU`): resumir, preguntar, poner un «pero», opinar o vender. Entre pasos, nunca a mitad de uno (`TnTu1QWaWc0` 3:41,83 · 8:34,77 · 9:04,80; `eqPQc0Y5HKE` 9:52,8 · 30:17,4).
- **Regla propuesta** (sustituye a la cita): «(mediana de las refs: ≈27 s; CG llega a 70–80 s en el cuerpo, AT a 4,5 s). **Vuelve a cuadro entero para preguntar, opinar, poner un «pero» o vender**, entre pasos y nunca a mitad de uno.»
- **Qué código la aplica**: ninguno: dónde acaba cada `BLOQUE`.

### A10. `motion.md`, § 5, fila `captura`

- **Hoy dice**: «`marco`: panel, navegador o móvil;»
- **Qué se ve ahora**: El código no tiene marco de móvil: `Motion.tsx` solo dibuja panel y navegador. No es una medida, es un error del texto.
- **Regla propuesta** (sustituye a la cita): «`marco`: panel o navegador (el de móvil no está hecho);»
- **Qué código la aplica**: `Motion.tsx` → `Captura`.

### A11. `motion.md`, § 7

- **Hoy dice**: «- **pantalla**: continua y baja, 19–26 dB (AS), con huecos en los cambios de bloque.»
- **Qué se ve ahora**: `2drvLH-3o0Q` 18–21 dB, `R9HLtrNlRj4` 17,5–19,4, `eSKtElOffVU` ≈17 en la intro y ≈20 después, `DBdC5Y5vNuo` 22, `_cL6dYjz5H0` 21–29.
- **Regla propuesta** (sustituye a la cita): «- **pantalla**: continua y baja, 17–26 dB (AS), con huecos en los cambios de bloque.»
- **Qué código la aplica**: `VENTANAS` y `MUSICA_NIVELES`, sin cambios.

### A12. `motion.md`, § 7

- **Hoy dice**: «- **explicador**: solo en el gancho, 7–10 dB bajo la voz (AT, MP); el cuerpo, seco. Sin música también vale (CB, ARN) si el creador lo prefiere.»
- **Qué se ve ahora**: Se confirma en AT (`0uNJM6IGacI` 9,5 dB, `M578pw7lrqY` 7,1–8,8). Corrige tres datos: MP va a 19,5 dB (`CCUSpJkAfgU`), vidIQ suena el 37 % del vídeo (`rStytOzzLwo`) y Arnas sí lleva cama, a ≈20 dB y entera (`SJtwj_OwU-A`).
- **Regla propuesta** (sustituye a la cita): «- **explicador**: solo en el gancho, 7–10 dB bajo la voz (AT); el cuerpo, seco. También vale una cama continua a ≈20 dB (ARN) o sin música (CB) si el creador lo prefiere. En los tres, como en la base, la música **se calla 2–20 s en la idea difícil** y vuelve en la palabra que la resuelve (12 de 21 refs).»
- **Qué código la aplica**: `VENTANAS` en `plan.py`. La regla ya está en `CONTEXTO.md` («se quita a propósito en momentos serios, chistes y explicaciones»); aquí solo se dice cuánto y cuándo vuelve.

### A13. `motion.md`, § 8.1

- **Hoy dice**: «Nada inventado: cada pieza dice lo que dice la voz.»
- **Qué se ve ahora**: 5 de 21 refs de 2 canales lo hacen siempre (`KFRyal9l72o`, `bXOd_ISz0qw`, `RFyozYt443U`, `eqPQc0Y5HKE`, `SJtwj_OwU-A`) y en otras 4 no hay letra sobre la cara (`4FyQ-_3jDh4`, 98,9 % del tiempo de cara; `Xibz3kAQ_Zo`, `wiGnEnTsihc`, `TnTu1QWaWc0`): el texto nombra, da una cifra o un estado.
- **Regla propuesta** (sustituye a la cita): «Nada inventado, y **sin escribir la frase entera**: la pieza nombra, cuenta o dice en qué estado está algo. Las palabras tal cual, solo las que lo merecen (`palabras`).»
- **Qué código la aplica**: ninguno: se decide en el guion gráfico.

### A14. `motion.md`, § 8.4

- **Hoy dice**: «4. **Una pieza a la vez** en cada zona. Lo que se va antes de que entre lo siguiente sale con blur-fade; dentro de un bloque, las piezas se suceden en la misma zona o se reparten (`zona` a mano).»
- **Qué se ve ahora**: En 9 de 21 refs de 4 canales, dentro de una idea el lienzo no se vacía: algo se queda o una pieza se convierte en la siguiente, con 3–12 f de solape (Nate Gentile ×5; `Xibz3kAQ_Zo`, `wiGnEnTsihc`; `2drvLH-3o0Q`; `M578pw7lrqY`). Pueden convivir diez cosas si solo una está encendida (`bXOd_ISz0qw` 34:22,43 · `RFyozYt443U` 7:38,3 · `eSKtElOffVU` 9:55,4). Sigue en pie «Dos gráficos NUNCA se pisan».
- **Regla propuesta** (sustituye a la cita): «4. **Una idea a la vez, con un solo acento encendido.** Mientras dura la idea, algo se queda en pantalla y lo siguiente sale de ahí o entra al lado (`zona` a mano; dos piezas nunca comparten zona a la vez). El lienzo solo se vacía al cambiar de idea; lo que se va, con blur-fade.»
- **Qué código la aplica**: `motion_plan.py` ya para el render si dos piezas se pisan en la misma zona.

### A15. `motion.md`, § 8, punto nuevo después del 5

- **Hoy dice**: «5. Se enseña el guion gráfico a quien edita si es el primer vídeo motion del creador.»
- **Qué se ve ahora**: Los cinco vídeos de Nate Gentile, y en parte `_cL6dYjz5H0` (el medidor, 16:57,44) y `2drvLH-3o0Q`. Objeto que vuelve: la cuadrícula de `KFRyal9l72o` (26:09 → 30:44, 11 visitas), la pizza de `RFyozYt443U` (6:11 → 16:07), la tabla de `TnTu1QWaWc0` (9:30 → 17:50), el traductor de `eqPQc0Y5HKE` (30:36,6 → 37:00,4). El nombre al final: `TnTu1QWaWc0` 5:57,73, tras 67 s. Una sola duración para todo llega hasta 14 s tarde: `eqPQc0Y5HKE` 42:39. Chocaría con «que salga mi cara también, aparte de las animaciones y los gráficos», así que se adapta: va al lado de su cara.
- **Regla propuesta** (sustituye a la cita): «5. Se enseña el guion gráfico a quien edita si es el primer vídeo motion del creador. 6. **Explicar un mecanismo** (NG): **un objeto por tema que vuelve como se quedó** y al que le pasa una sola cosa nueva. Orden: el objeto o la vara de medir, ya puestos en el corte → la meta, vacía o en gris → lo que entra, cada cosa en su palabra → la línea que los une → el nombre técnico, cuando ya se ha entendido → 1–3 s quieto. Lo que ya no toca baja al 20–50 % de luz; no se quita. Cada fase, con su ancla. Detrás, la prueba real (captura o clip). Va en `tarjeta` o `partida`, con su cara al lado, no a pantalla completa como en la ref. Hoy se monta con `diagrama`, `iconos` y `PROPIOS`.»
- **Qué código la aplica**: ninguno nuevo; la pieza `esquema` está en `mejoras_motion.json` sin aplicar.

### A16. `motion.md`, § 9

- **Hoy dice**: «- Mapas de satélite, botones de juego, destellos: solo si el vídeo lo pide.»
- **Qué se ve ahora**: En 19 de 21 refs de 7 canales la gracia va sin subrayar; las excepciones son `enk-QHmP6DY` (blanco y negro, 4 veces) y `rStytOzzLwo` (memes). Cómo se hace: `RFyozYt443U` 2:32, `M578pw7lrqY` 3:17, `_cL6dYjz5H0` 2:48, `AdSRM63p9PA` 1:35, `wiGnEnTsihc` 2:50, `eqPQc0Y5HKE` 12:47. En `TnTu1QWaWc0`, 0 chistes en lo más difícil y 7 en los 71 s siguientes.
- **Regla propuesta** (sustituye a la cita): «- Mapas de satélite, botones de juego, destellos: solo si el vídeo lo pide. - Insertos-chiste, apartes en blanco y negro y zooms de remate: aquí la gracia no se subraya. Es la frase tomada al pie de la letra en el dibujo, justo después de lo más difícil.»
- **Qué código la aplica**: ninguno.

### A17. `motion.md`, § 11

- **Hoy dice**: «- **Presentador recortado delante del gráfico** (tipo 22, VQ 10,8 %): hay matte con `detras.py` (rembg), sin probar en este estilo.»
- **Qué se ve ahora**: 7 de 21 refs, 3 canales (`0uNJM6IGacI` 0:01,70; `2drvLH-3o0Q` 0:00–0:46; `DBdC5Y5vNuo` 0:14,4; `R9HLtrNlRj4`; `_cL6dYjz5H0` 0:48,80; `eSKtElOffVU`; `rStytOzzLwo` 2:20,5). Casi siempre en el gancho y tapando ≤ 30 %. En vidIQ es el 15 % del vídeo, no el 10,8.
- **Regla propuesta** (sustituye a la cita): «- **Presentador recortado delante del gráfico** (tipo 22; 7 de 21 refs, casi siempre en el gancho y tapando ≤ 30 %): hay matte con `detras.py` (rembg), sin probar en este estilo.»
- **Qué código la aplica**: ninguno.

### A18. `motion.md`, § 11, última viñeta

- **Hoy dice**: «- Cuánto aguanta el presentador solo en el cuerpo, en el preajuste `camara`, con los brutos de cada creador.»
- **Qué se ve ahora**: Las nueve dudas de gusto de la parte C de este archivo. En la skill basta con decir dónde están.
- **Regla propuesta** (sustituye a la cita): «- Cuánto aguanta el presentador solo en el cuerpo, en el preajuste `camara`, con los brutos de cada creador. - **De la segunda pasada** (cara quieta o con deriva, rojo para lo malo, menos tarjetas de capítulo, cara limpia al opinar, cierre): `../../_repaso/para_redactar/sintesis_motion.md`, parte C.»
- **Qué código la aplica**: ninguno.

## Parte B. Van con su mejora

### B1. `motion.md`, § 3, modo `partida`

*Solo si la mejora `partida-vacia-antes` está aplicada.*

- **Hoy dice**: «y a la vuelta las piezas no se funden: el presentador las tapa al volver.»
- **Qué se ve ahora**: 19 de 21 fichas señalan el mismo fallo en `reset-dopamina` 0:41,95–0:42,3: la tarjeta tapa los tres iconos encendidos. Vacían antes `eSKtElOffVU` 22:10,3 · 24:01,2 (≈7 f), `_cL6dYjz5H0` 16:57,44 (7 f), `DBdC5Y5vNuo` 0:14,4 y `0uNJM6IGacI` 7:55,7 (9–12 f). Cortan `R9HLtrNlRj4` (15 de 15), `CCUSpJkAfgU` y `2drvLH-3o0Q` 2:25,28.
- **Regla propuesta** (sustituye a la cita): «y a la vuelta **la zona se vacía en 7 f**, antes de que la tarjeta la pise (`MOTION_TRANS["vacia"]`; tarda ≈9 f en cruzar el hueco). `"vuelta": "corte"` vuelve en seco.»
- **Qué código la aplica**: `motion_plan.py` + `Motion.tsx`; ajuste `MOTION_TRANS["vacia"]`: antes 0 (las tapaba), ahora 7.

### B2. `motion.md`, § 3, viñeta de las piezas de un bloque

*Solo si la mejora `partida-vacia-antes` está aplicada.*

- **Hoy dice**: «(con el corte, o tapada por el presentador que crece o vuelve): sin fundido propio y sin lienzo vacío.»
- **Qué se ve ahora**: Lo mismo.
- **Regla propuesta** (sustituye a la cita): «(con el corte; si él crece o vuelve deslizándose, vaciándose justo antes): sin lienzo vacío.»
- **Qué código la aplica**: `sin_salida` de `motion_plan.py`, que en la partida deja de valer.

### B3. `motion.md`, § 2.4, listas

*Solo si la mejora `lista-huecos` está aplicada.*

- **Hoy dice**: «- listas: de −0,4 a −1,1 s, para que la fila esté puesta al decirla (`motion_plan.py` adelanta 0,9 s cada `en`);»
- **Qué se ve ahora**: Sin huecos se confirma (`DBdC5Y5vNuo` 1,0 s; `wiGnEnTsihc` 0,6–1,2). Con el hueco puesto basta mucho menos: 3–6 f en `CCUSpJkAfgU`, 0,25–0,4 s en `eSKtElOffVU`.
- **Regla propuesta** (sustituye a la cita): «- listas: con los huecos puestos, 0,2 s antes; sin huecos, de −0,4 a −1,1 s (`motion_plan.py`: 0,9 s);»
- **Qué código la aplica**: `motion_plan.py`, el adelanto de `en`.

### B4. `motion.md`, § 5, fila `lista`

*Solo si la mejora `lista-huecos` está aplicada.*

- **Hoy dice**: «se construye fila a fila, cada una subiendo; el bloque se recentra (tira 11)»
- **Qué se ve ahora**: 11 de 21 refs, 7 canales, ponen el sitio antes que el contenido: `CCUSpJkAfgU` 0:36,10 · `eSKtElOffVU` 2:11,5 · `R9HLtrNlRj4` 5:16,6 · `TnTu1QWaWc0` 19:14,60 · `KFRyal9l72o` 34:43,05 · `M_1IGXSQX_g` 1:48,20 · `2drvLH-3o0Q` 5:45,4. `eSKtElOffVU` pone el matiz: huecos cuando se ANUNCIA cuántas cosas vienen; si el proceso se descubre, no.
- **Regla propuesta** (sustituye a la cita): «todas las filas reservadas desde el corte, en gris, y cada una se llena en su palabra sin que nada se mueva (`MOTION_LISTA_HUECOS`); `"huecos": False` si se descubre paso a paso: ahí sube fila a fila y se recentra (tira 11)»
- **Qué código la aplica**: `Motion.tsx` → `Lista`; ajuste `MOTION_LISTA_HUECOS`: antes `False`, ahora `True`.

### B5. `motion.md`, § 5, fila `lista`, datos

*Solo si la mejora `lista-quitar` está aplicada.*

- **Hoy dice**: «`check`, `numeros`, `titulo`, `atenuar` (0,4), `tecleado: False` |»
- **Qué se ve ahora**: 7 de 21 refs, 5 canales, usan ✕ o tachado para lo que se quita y ✓ solo para lo bueno: `0uNJM6IGacI` 7:14,63 · `M578pw7lrqY` 5:43,97 · `CCUSpJkAfgU` 0:19,20 · `RFyozYt443U` 4:15,5 · `AdSRM63p9PA` 4:49,90 · `bXOd_ISz0qw` 38:02,60 · `eqPQc0Y5HKE` 10:49,6. En `reset-dopamina` 1:32, cada cosa que hay que QUITAR lleva un ✓.
- **Regla propuesta** (sustituye a la cita): «`check`, `signo` (`"no"` → ✕ en gris y fila al 55–60 %: **lo que se quita nunca lleva ✓**), `numeros`, `titulo`, `atenuar` (0,4), `tecleado: False` |»
- **Qué código la aplica**: `Motion.tsx` → `Lista` e `Iconos`; opción por pieza, sin ajuste.

### B6. `motion.md`, § 2.10, capítulo

*Solo si la mejora `capitulo-lleno` está aplicada.*

- **Hoy dice**: «número de capítulo ≈14, su etiqueta 3,7 y su título ≈8;»
- **Qué se ve ahora**: En 6 refs de 6 canales el capítulo llena: `0uNJM6IGacI` 4:00,93 (número ≈29 %), `M578pw7lrqY` 0:54,40 (90–97 × 70 % del cuadro), `AdSRM63p9PA` 2:40,50 (56 × 50), `KFRyal9l72o` 5:19,55 (82–87 % de ancho), `rStytOzzLwo` 6:11,7 (82 × 54), y `enk-QHmP6DY` 1:03,23 se lee a los 14 f. Los cuatro de `reset-dopamina` ocupan el 3–14 %.
- **Regla propuesta** (sustituye a la cita): «número de capítulo 22–25, su etiqueta 3,7 y su título 13–15 (≥ 55 % del ancho entre los dos; `"medido"`: 14 y 8, la tira 17);»
- **Qué código la aplica**: `Motion.tsx` → `Capitulo`; ajuste `MOTION_CAPITULO`: antes `"medido"`, ahora `"lleno"`.

### B7. `motion.md`, § 2.4, título de capítulo

*Solo si la mejora `capitulo-lleno` está aplicada.*

- **Hoy dice**: «- iconos y título de capítulo: en su palabra (`en`, `"titulo_en": ancla`).»
- **Qué se ve ahora**: `0uNJM6IGacI` enseña el título 2–7 s antes de decirlo, 10 de 10 veces; `enk-QHmP6DY`, a los 14 f. En `reset-dopamina` 1:22,5 el título llega ≈1,7 s después del corte.
- **Regla propuesta** (sustituye a la cita): «- iconos: en su palabra (`en`); título de capítulo: 8–10 f después de su número, sin esperar a que se diga.»
- **Qué código la aplica**: `Motion.tsx` → `Capitulo`, `motion_plan.py` (`titulo_en`).

### B8. `motion.md`, § 5, fila `diagrama`

*Solo si la mejora `diagrama-sin-rayas` está aplicada.*

- **Hoy dice**: «nodos en cadena con conectores que se trazan»
- **Qué se ve ahora**: Primero el nodo y luego su línea: `DBdC5Y5vNuo` 1:07,5 · `4FyQ-_3jDh4` 1:20,4 · `eSKtElOffVU` 23:26 · `_cL6dYjz5H0` 21:38,96. En `reset-dopamina` 2:48,0 las rayas grises salen antes que las cajas.
- **Regla propuesta** (sustituye a la cita): «nodos en cadena; cada conector nace con su nodo, nunca antes»
- **Qué código la aplica**: `Motion.tsx` → `Diagrama`; ajuste `MOTION_DIAGRAMA_PISTA`: antes `True` (pista gris desde el principio), ahora `False`.

### B9. `motion.md`, § 2.4, cifras

*Solo si la mejora `cifra-llega` está aplicada.*

- **Hoy dice**: «- cifras: cuentan en 24 f desde su ancla y la unidad llega 9 f después de acabar;»
- **Qué se ve ahora**: 5 refs de 5 canales acaban en la palabra: `4FyQ-_3jDh4` 0:17,08 (3 f después de «100») · `0uNJM6IGacI` 0:01,70 · `CCUSpJkAfgU` 6:23,60 · `KFRyal9l72o` 18:41,55 · `eSKtElOffVU` 2:28,9. En contra: `enk-QHmP6DY` 0:28,67 y `R9HLtrNlRj4` 5:19,24 arrancan antes pero acaban después.
- **Regla propuesta** (sustituye a la cita): «- cifras: cuentan en 24 f y **acaban en su ancla** (`MOTION_CIFRA`); la unidad llega 9 f después;»
- **Qué código la aplica**: `motion_plan.py`, `Motion.tsx` → `Cifra`; ajuste `MOTION_CIFRA`: antes `"sale"`, ahora `"llega"`.

### B10. `motion.md`, § 8, comprobar antes de renderizar

*Solo si la mejora `aviso-lienzo-vacio` está aplicada.*

- **Hoy dice**: «- Los sonidos, en `trabajo/fx.wav`: cada uno en su fotograma.»
- **Qué se ve ahora**: Menos del 10 % de casillas ocupadas: 0,2–2,7 % del tiempo en 8 refs de 3 canales; en `reset-dopamina`, 6,8–7,6 %, en seis tramos que nadie avisó.
- **Regla propuesta** (sustituye a la cita): «- Los sonidos, en `trabajo/fx.wav`: cada uno en su fotograma. - El aviso de lienzo casi vacío (`LIENZO` en `motion_plan.py` y `ver.py`): un tramo de más de 1 s con menos del 10 % del cuadro ocupado se llena, se agranda o se acorta.»
- **Qué código la aplica**: `motion_plan.py` y `ver.py`; solo avisa.

## Lo que se confirma y no se toca

Corte con desenfoque de 6 + 10 f (camposgym ×4: `wiGnEnTsihc` 44 de 44, `Xibz3kAQ_Zo` 55 de 57) · asentamiento de 76 f desde ×1,245 (medido: 42–82 f, ×1,18–1,25) ·
palabra a palabra 3 f antes (`0uNJM6IGacI`, `M578pw7lrqY`) · zoom de captura en 28 f (medido: 21–37) · encogido a tarjeta en 13 f · whoosh en ≈40 % de las entradas ·
música a −27 (≈18,5 dB bajo la voz) · y las tres correcciones de Lucas del 2026-12-09: su cara en los bloques largos, cámara sin temblor y logos a color.

En `motion.py` **no cambia ningún número**: ninguna medida nueva es más fiable que la de hoy y a la vez pide otro valor, salvo `CREEP`, que está aprobado. Solo se
han puesto al día los comentarios.

## Parte C. Por decidir (Lucas)

Nada de esto se aplica ni se escribe como regla. En cada una, lo que hay hoy, lo que se propone y por qué se le pregunta.

| | Hoy | Propuesta | Por qué decide él |
|---|---|---|---|
| **1. La cara se acerca sola** | `CREEP` 1,2 %/s en todos los planos | 0,5 %/s, o quieta en planos de menos de 4 s | 13 de 21 refs van quietas, pero la v2 aprobada lleva la deriva |
| **2. Tiempo sin su cara** | Aviso a los 8 s (`SIN_CARA_MAX`) | Dejarlo en 8 s, y los esquemas largos al lado de su cara | Nate Gentile pasa de 8 s en 82 de 105 ratos (`eqPQc0Y5HKE`), pero él pidió «que salga mi cara también» |
| **3. Rojo para lo malo** | Un solo acento; el ✕, en gris | Un rojo apagado solo para «falla» o «no» | Lo usan `0uNJM6IGacI`, `M578pw7lrqY`, `CCUSpJkAfgU`, `RFyozYt443U`, `eqPQc0Y5HKE`; rompe «un acento sobre neutro» |
| **4. Capítulos** | Tarjeta a pantalla completa, cuatro en 3 min | Que solo lleve tarjeta el cambio grande; el resto, una etiqueta fija arriba | `bXOd_ISz0qw` 13:45,97 y `AdSRM63p9PA` 9:35,13; choca con «sin pastillas ni cajas» |
| **5. Cara limpia al opinar** | Como mucho 4,7 s seguidos solo a cámara (v2) | De 5 a 25 s sin nada encima en la opinión y el cierre | `4FyQ-_3jDh4` (98,9 % de la cara sin letra), `AdSRM63p9PA` 6:10,33; baja el 80 % del vídeo con algo en pantalla |
| **6. Quitar la música en la idea clave** | Suena bajo los bloques | Silencio de 2–20 s en la frase que importa, aunque haya gráfico | 12 de 21 refs; aprobó «música bajo los bloques» y hay que oírlo |
| **7. Final** | Acaba a cámara | De 8 a 15 s de cierre para las tarjetas de YouTube | `wiGnEnTsihc` 8:20 (negro limpio) y Nate Gentile (20 s, demasiado) |
| **8. Cifra detrás de la cabeza en el gancho** | No se usa en motion | Una, tapando ≤ 30 % | 7 de 21 refs; tarda ≈25 min por cada 17 s en este equipo y hay que ver el recorte en movimiento |
| **9. Escala tope** | ×1,3 | ×1,5 en una frase por vídeo | Nate Gentile llega a ×1,51–1,64; la v2 se aprobó con ×1,3 |
