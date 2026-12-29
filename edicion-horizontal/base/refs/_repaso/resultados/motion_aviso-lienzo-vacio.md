# aviso-lienzo-vacio — resultado (2026-12-24)

**Veredicto: SE QUEDA.** Pasa los cuatro filtros. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Antes de montar el vídeo, el programa avisa de los momentos en que la pantalla de gráficos se queda casi vacía, como los capítulos de Reset de dopamina.
No cambia ningún vídeo por su cuenta. Haciendo caso a los dos avisos que quedaban, en el 2:24 se te ve a ti en vez de un fondo vacío, y en el 2:31 ya no hay un parpadeo.

## Qué se ha cambiado y dónde
- `plantilla/herramientas/montaje/motion_plan.py`:
  - `lienzo_vacio` (nuevo): sale solo al final de `paso3_plan.py`. Dice `AVISO LIENZO` si un bloque pasa más de 1 s con solo un título, más de 6 s sin nada nuevo, o se queda sin nada (entre dos piezas, o más de 10 fotogramas al entrar o al salir).
  - `LIENZO`: los números. `"vacio_ok": True` en un bloque lo calla.
- `plantilla/herramientas/montaje/ver.py` → `--lienzo` (nuevo): pinta los gráficos en pequeño, sin el presentador, y mide cuánto ocupan. Avisa si hay menos del 10 % de casillas durante más de 1,5 s. Tarda 40–45 s en los 10 bloques de `reset-dopamina`; con la máquina llena, más de 2 min.
- `plantilla/estudio/src/comun/Motion.tsx`: una condición para no pintar al presentador en esa medida.
- **No estaba en la mejora, pero hacía falta**: `plantilla/estudio/src/comun/Graficos.tsx`. Dos piezas del mismo tipo que entraban en el mismo fotograma compartían identificador, y una se quedaba pintada, parpadeando, después de irse. Salió al hacer caso al aviso de 2:24. Ningún vídeo hecho lo tiene.

El texto de la regla está en `para_redactar/motion_aviso-lienzo-vacio.md` y sustituye a B10 de `sintesis_motion.md`.

**Distinto de lo que pedía la mejora:**
- El medidor avisa a partir de 1,5 s, no de 1. Con 1 s saltaba en la primera caja del diagrama de 2:48 (1,3 s), y camposgym deja un icono solo ese mismo tiempo (`Xibz3kAQ_Zo` 6:32,9) y se ve bien.
- El hueco cuenta si se vacía el lienzo entero, sea de la duración que sea. Si en otra zona queda algo puesto, no avisa.

## Los cuatro filtros

**1. Respaldo: sí.** 8 refs de 3 canales pasan el 0,2–2,7 % del tiempo con menos del 10 % ocupado (`NOTAS_motion.md` § 3; ese porcentaje no lo he repetido). `reset-dopamina` v2, medido otra vez a 1 fotograma: 7,7 %.
De los momentos citados he vuelto a medir estos:

| Ref | Canal | Qué hay |
|---|---|---|
| `eqPQc0Y5HKE` 15:56,63 | Nate Gentile | Fallo suyo: 386 fotogramas al 5 % |
| `2drvLH-3o0Q` 20:57,48 | Adrián Sáenz | Fallo suyo: 26 fotogramas sin nada al lado de su tarjeta |
| `AdSRM63p9PA` 2:40,5 | camposgym | «EL MAYOR ERROR» llena en 15 fotogramas |
| `_cL6dYjz5H0` 16:30–17:30 | Adrián Sáenz | Ni un fotograma por debajo del 10 % |

Lo de «6 s sin nada nuevo» se apoya solo en las fichas (pantallas quietas de 9 a 25 s en `CCUSpJkAfgU` y `2drvLH-3o0Q`).

**2. Sale mejor: sí.** El aviso no toca la imagen, así que el antes y después es hacerle caso en los dos sitios de `reset-dopamina`, con sus brutos y a 1 fotograma:

| | Antes | Ahora |
|---|---|---|
| 2:24, lienzo con solo un título | 1,5 s | 0,6 s; mientras dice «Cuando termines» sale él a pantalla completa |
| 2:24, fotogramas con menos del 10 % ocupado | 17 | 0 |
| 2:31, fotogramas a cero entre las preguntas y la lista | 4 | 0 |
| 2:31, fotogramas con menos del 10 % ocupado | 7 | 3 |

La prueba que pedía la mejora, con el plan de la v2, se cumple: caza los seis tramos (0:57,7 · 1:22,5 · 1:50,9 · 2:17,4 · 2:24,0 · 2:48,1) y calla en 2:00 y en el gancho. El de 2:24 lo ve solo el aviso del plan, y el de 2:48, solo el medidor: hacen falta los dos.

**3. No contradice nada: sí.** No cambia ninguna imagen ni ningún tiempo. Los arreglos de 2:24 y 2:31 son una prueba en el banco: el plan de Lucas no se ha tocado.

**4. Se deshace: sí.** `capas.json` y `video.json` de los dos vídeos del banco salen idénticos byte a byte; en la salida de `paso3` solo hay tres líneas nuevas.
La clave de `Graficos.tsx` no cambia lo que ya salía bien: de 405 fotogramas pintados antes y después, 391 son idénticos. Los otros 14 cambian menos de un píxel en la captura y la píldora, y lo mismo pasa (17) pintando dos veces con el mismo código.

## Avisos falsos

| | Aviso del plan | Medidor |
|---|---|---|
| `reset-dopamina` v2 | 6, todos ciertos | 5, todos ciertos |
| `reset-dopamina` con la skill de hoy | 2, ciertos | 0 |
| `motion-banco` | 1, cierto | 2, ciertos |
| `casa-creadores` (no usa motion) | 0 | 0 |

Ninguno falso, pero **los números se ajustaron con estos mismos vídeos**: el próximo vídeo motion es la prueba de verdad.

## Otras comprobaciones
- 21 casos montados a mano, a 25, 30 y 60 fps: pantalla partida, tarjeta que crece, bloques seguidos, bloque sin piezas, gráfico propio, a propósito. Los 21 bien (`casos.py`).
- El medidor frente al vídeo entregado: en `reset-dopamina` v2 da los mismos tramos, con 0,2 s de diferencia como mucho. En `motion-banco` da 3–4 puntos más que el vídeo de diciembre; no es por pintar en pequeño (a tamaño real sale casi lo mismo), y no he averiguado la causa.
- `timing_textos.py` con el plan corregido: 61 textos, 0 avisos. `tsc`: sin errores. `ver.py` con un fotograma suelto: igual que siempre.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/motion_aviso-lienzo-vacio/`:
- **`antes_y_ahora.mp4`**: arriba antes (franja roja), abajo ahora (verde); a velocidad normal y luego a cámara lenta. 17 s, sin sonido.
- `tira_2.24_…jpg` y `tira_2.31_…jpg`: lo mismo, fotograma a fotograma.
- Clips sueltos, y `AHORA_2.30.9_con_el_fantasma.mp4`, que enseña el fallo de `Graficos.tsx`.
- `plan_haciendo_caso.py`: el plan con los dos arreglos. `plan_antes_sin_tocar/` y `plan_despues/`. Medidores: `mide_video.py` y `casos.py`.

## Cómo se deshace
- Para un bloque: `"vacio_ok": True`. Entero: `git checkout -- <los cinco archivos>`. Si se quita, conviene dejar el cambio de `Graficos.tsx`.

## Dudas y lo que falta
- **Los dos avisos de `reset-dopamina` siguen ahí** en su plan. Si se rehace el vídeo, `plan_haciendo_caso.py` ya los arregla.
- «6 s sin nada nuevo» no ha saltado en ningún vídeo real, solo en los casos a mano.
- El medidor no ve lo que se lee mal por falta de contraste, ni sabe si lo que hay es bonito: solo si hay algo.
- No se ha hecho un render completo.
