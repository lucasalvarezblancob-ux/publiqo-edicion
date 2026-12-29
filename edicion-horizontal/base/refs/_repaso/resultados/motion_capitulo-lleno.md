# capitulo-lleno — resultado (2026-12-24)

**Veredicto: SE QUEDA.** Cumple los cuatro filtros.

## Para Lucas, en dos líneas
Los títulos de capítulo («2 · Ahora sí · EL PLAN») ahora llenan la pantalla y se leen en menos de medio segundo.
Antes salían pequeños en medio de un fondo casi vacío, y el título tardaba hasta segundo y medio en llegar.

## Qué se ha cambiado y dónde
- `plantilla/estudio/src/comun/Motion.tsx` → `CapituloLleno` (nuevo):
  - Número al 23,5 % del alto, etiqueta y título centrados. El título ocupa el 62 % del ancho, medido con la letra del creador.
  - Va en una línea si cabe; si no, en dos. Si no cabe en su zona, encoge todo a la vez.
  - El conjunto se acerca un 1 %/s sin irse del centro. Antes se iba hacia arriba y a la izquierda.
  - `Capitulo`, el de antes, sigue igual.
- `plantilla/herramientas/montaje/motion_plan.py`:
  - `MOTION_CAPITULO` para todos los capítulos y `"lleno"` para uno solo.
  - El título entra 8 fotogramas después del número. Un `titulo_en` en segundos sigue mandando.
  - El capítulo deja sitio a lo que sale a la vez arriba o abajo con su `"zona"` (la píldora de 1:24).
  - **Aviso nuevo**: un sello, rótulo, titular, CTA o palabra a palabra sin zona propia a la vez que un capítulo lleno.
- `base/refs/estudio/estilos/motion.py`: `MOTION_CAPITULO = "lleno"`. En el código, el valor de serie es `"medido"`, lo de antes.
- No estaban en la mejora, pero hacían falta:
  - `plantilla/estudio/src/comun/fuentes.ts` → `useLetra`: espera a que llegue la letra antes de medirla. Sin esto se medía otra letra y las líneas salían montadas.
  - `plantilla/estudio/src/comun/motion3d/Pieza3D.tsx`: se comparte su medidor de letra (`ancho`) y se añade `mayuscula`. El 3D no cambia.
  - `plantilla/herramientas/montaje/timing_textos.py`: ya no avisa de que el título de un capítulo lleno llega «antes» de su palabra, porque es a propósito.

El texto de la regla está en `para_redactar/motion_capitulo-lleno.md` y sustituye a B6 y B7 de `sintesis_motion.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 5 refs de 5 canales, vueltas a mirar; las entradas de Aleix, Yeray y camposgym, a 1 fotograma.

| Ref | Canal | Qué llena | Título tras el número |
|---|---|---|---|
| `AdSRM63p9PA` 2:40,5 | camposgym | «EL MAYOR ERROR», 56 × 50 % del cuadro | última palabra, 10 f después de la primera |
| `KFRyal9l72o` 5:19,55 | Nate Gentile | «Iluminación», 87 % del ancho | no lleva número |
| `enk-QHmP6DY` 1:03,2 | Yeray Artajo | número y título apilados, 65 % del ancho | 3 f |
| `0uNJM6IGacI` 4:00,9 | Aleix Treso | número del 29 % del alto y título al lado, ≈51 % del ancho | 5–7 f |
| `rStytOzzLwo` 6:11,7 | vidIQ | título y tres imágenes, 82 × 54 % | ya puesto en el tramo mirado |

`M578pw7lrqY` 0:54,4 (Aleix), que la mejora también cita, **no respalda el tamaño del texto**: ahí el número y el título son como los nuestros
de antes, y lo que llena es el mapa. De ese capítulo se copió nuestra pieza, sin el mapa. Y Yeray no siempre llena: en 2:24 su título ocupa el 38 %.

**2. Sale mejor: sí**, con los cuatro capítulos de `reset-dopamina`. Medido en los clips a 1920 × 1080:

| Capítulo | Caja a los 14 f, antes → ahora | Casillas ocupadas a los 14 f | Título puesto a los |
|---|---|---|---|
| 1 · ALGO IMPORTANTE (0:57,7) | 12 × 23 % → 62 × 50 % | 3 % → 18 % | 22 f → 13 f |
| 2 · EL PLAN (1:22,5) | 12 × 23 % → 57 × 64 % | 5 % → 32 % | 44 f → 13 f |
| 3 · EN SU LUGAR? (1:50,9) | 19 × 24 % → 62 × 55 % | 5 % → 19 % | 22 f → 13 f |
| 4 · LA PARTE CLAVE (2:17,4) | 14 × 23 % → 62 × 53 % | 5 % → 19 % | 32 f → 13 f |

- La mejora pedía ≥ 10 % de casillas antes de 14 f y nada fuera del 5 % de margen. Se cumplen: el margen más pequeño es del 7,9 % (arriba, en el 2).
- Los márgenes izquierdo y derecho son iguales (18,4 y 18,4 en el 4). Antes, 39,8 y 44,0.
- **Distinto de lo que pedía la mejora**: el título no va al 13–15 % del alto, sino al 62 % del ancho. Con alto fijo, «EL PLAN» se quedaba en ≈25 % del ancho y no llegaba al 55 % que pide la propia mejora. Ahora mide del 14 al 31 % del alto, según lo largo que sea.
- En movimiento: los bordes de las letras grandes se apartan 0,2 px como mucho de un acercamiento perfecto (uno solo, en una curva, 0,5). No tiembla.

**3. No contradice nada: sí.** Lo aprobado en la v2 es que el número vaya pegado al corte, sin el segundo de fondo vacío: sigue a los 4 f, con su
golpe. Del tamaño y de cuándo llega el título, Lucas no ha dicho nada. La letra y los colores son los suyos.

**4. Se deshace: sí.** Con `MOTION_CAPITULO = "medido"`:
- `capas.json` y `video.json` salen idénticos byte a byte a los de antes del cambio, en los dos vídeos del banco;
- 8 fotogramas de los cuatro capítulos, con el código viejo y el nuevo: 8 de 8 idénticos (`deshecho_8_fotogramas.txt`).

## Otras comprobaciones
- Qué cambia en el plan de `reset-dopamina`: los cuatro capítulos y nada más (61 piezas). `casa-creadores`: idéntico byte a byte.
- Nueve casos montados a mano, renderizados y mirados: tema claro y gris, título largo en dos líneas, tildes y Ñ, bloque `tarjeta` y `partida`,
  minúsculas, sin título y título de dos letras. Seis de ellos, también con la letra ancha de serie. Nada se sale ni se pisa.
- Quince casos de la lógica del plan (25, 30 y 60 fps, `lleno: False`, segundos a mano, sobre el presentador, pieza encima y debajo, sello a la vez): bien.
- El aviso nuevo: 0 en `reset-dopamina`; salta con un sello a la vez y no con uno que entra después. `casa-creadores` no usa capítulos de motion.
- `timing_textos.py`: 61 textos, 0 avisos.
- Los cuatro estilos cargan.
- La etiqueta («Y ahí está») iba a saltitos de hasta 0,8 px, porque el navegador cuadra la letra pequeña a píxeles enteros. Con un giro de 0,01°,
  que no se ve, el salto vertical baja de 0,77 a 0,009 px (30 fotogramas del capítulo 4).
- Últimos retoques, también renderizados: etiqueta más oscura en el tema gris, capítulo sin título centrado y tildes (`otros_casos_ultimos.jpg`).
- `tsc` con el código definitivo: sin errores.
- **Ojo con los clips**: `AHORA_cap2.mp4` lleva el código definitivo. Los `AHORA` 1, 3 y 4 son de antes del arreglo de la etiqueta, así que en ellos
  aún da esos saltitos. Todo lo demás es igual. No se repitieron porque el equipo estaba a tope y un clip tardaba más de 20 minutos.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/motion_capitulo-lleno/`:
- **`antes_y_ahora.mp4`**: los cuatro capítulos seguidos, arriba antes y abajo ahora, con su voz (13 s). Es el que hay que ver.
- `arriba_ANTES_abajo_AHORA.jpg`: los cuatro a los 14 fotogramas (filas 1 y 2) y casi al final (filas 3 y 4).
- Clips sueltos: `ANTES_cap1.mp4` a `ANTES_cap4.mp4` (cortados del vídeo entregado) y `AHORA_cap1.mp4` a `AHORA_cap4.mp4`.
- `otros_casos.jpg`, `otros_casos_letra_ancha.jpg` y `otros_casos_ultimos.jpg`.
- Planes: `plan_antes/`, `plan_con_valor_de_antes/` y `plan_despues/`. El medidor: `mide.py`.

## Cómo se deshace
- Para un capítulo: `"lleno": False` en la pieza. Para un creador: `MOTION_CAPITULO = "medido"` en su `ajustes.py`. Para todos: lo mismo en `estilos/motion.py`.
- Entero: `git checkout -- <los seis archivos>`.

## Dudas y lo que falta
- El título se lee antes de que lo diga (en 1:22, un segundo antes). Las refs lo hacen así; si alguno tiene que ser sorpresa, `"titulo_en"` en segundos.
- Un título de dos o tres letras no llega al 55 % del ancho: lo para el tope del 34 % del alto («FE», 18 %).
- En `partida` la zona es estrecha (25 % del ancho) y un título largo queda pequeño. Mejor un bloque `pantalla`.
- **Posible fallo en la pieza `3d`, sin comprobar**: también mide la letra y no espera a que llegue. Puede salirle mal el primer fotograma de cada navegador. No se ha tocado: no es de esta mejora.
- No se ha probado `motion-banco` ni el render completo. Claude no oye: el golpe y el whoosh están en los mismos fotogramas que antes, según el plan.
