# contador-que-salta — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Cuando se recorta una prueba larga (flexiones, por ejemplo), ahora puede haber un número en la esquina que cuenta y que salta de golpe donde se ha cortado: se entiende que falta un trozo y cuánto.
Mira `antes_duelo.mp4` y `despues_duelo.mp4` (10 s, con sonido): en el primer corte pasa de 5 a 15 y en el segundo, de 23 a 28. Son las flexiones de verdad, contadas en el bruto.

## Qué se ha cambiado y dónde
En `plantilla/`:
- `herramientas/montaje/paso3_plan.py`: en `MARCADORES`, donde iba un número ahora cabe también una lista `[(ancla, valor), …]`.
  - Es una sola pieza, quieta en su esquina. Empieza en 0 (`"desde"`) y cambia de golpe en cada ancla; a menos de 0,2 s (6 fotogramas) de un corte, cambia en el corte.
  - `"meta": n`: al pasar de n, la cifra sale en amarillo.
  - Debajo del contador, todo va a ×1,0: se van los cortes de escala automáticos. Los golpes pedidos a mano se respetan.
  - Para, y dice por qué, si un ancla va fuera de orden o cae cuando el contador ya se ha ido. Avisa si el salto cae en un cambio de tamaño de la misma toma.
- `herramientas/montaje/paso5_audio.py`: un clic a la mitad de volumen donde se salta números.
- `estudio/src/comun/Juego.tsx`, `Marcador`: pinta la lista. El diseño de MrBeast no se toca. Con etiqueta, el bloque reserva el ancho de su cifra más ancha, para que al pasar de 9 a 10 la etiqueta no se mueva.
- `herramientas/montaje/comun.py`: el sitio que ocupa se calcula con la cifra más larga.

**Distinto de lo que pedía la mejora:**
- **El clic suena solo donde se salta números, no en cada cambio.** El duelo cambia 32 veces en 31 s: habría sido un metrónomo. Así suena 4.
- **Si dos cifras caen en el mismo corte, manda la última.** La otra duraría cero fotogramas.
- **El ×1,0 vale también para los recursos largos** (no se parten) y para la deriva lenta del estilo motion.
- **La meta es «pasar de», no «llegar a»**, como en la referencia: 13 en amarillo con meta 12. Para que se encienda al llegar, se pone una menos.

El texto de la regla está en `para_redactar/reto_contador-que-salta.md` y sustituye a B1 de `sintesis_reto.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 4 refs de 3 canales:
- The Fezz, `k17LT9yvbYk`: 2:57,97 (5 → 15) · 4:01,53 (16 → 29) · 7:05,68 (12 → 25) · 9:35,28 (8 → 13). Escala medida en el corte: ×1,000.
- Jesse James West, `aSV2zd-qch0` 5:14,95 (10 → 390) · `11WwqobM_RE` 29:19,1–29:30,6 (el 13, en amarillo).
- MrBeast, `3RmOvxilbPM` 0:49,34: la cifra cambia en 1 fotograma.

**2. Sale mejor: sí**, con los brutos de `casa-creadores`, visto a tamaño real y en fotogramas seguidos:

| | Minuto | Antes | Ahora |
|---|---|---|---|
| Duelo de flexiones (0056) | 14:33,0–14:43,0 | dos cortes sobre la misma toma que parecen un tropiezo; no se sabe cuántas llevan | 5 → 15 y 23 → 28 en el corte. **La mejor** |
| Cocina (0045) | 11:53,0–12:00,0 | se oye contar, pero no se ve | del 6 al 10, cada una en su palabra; el 10, en amarillo. Mejora menos: aquí no hay saltos |

Medido en los vídeos acabados:

| | Duelo | Cocina |
|---|---|---|
| La cifra cambia en el fotograma del corte | 2 de 2 | no hay cortes |
| La etiqueta se mueve | 0 px | 0 px |
| Parpadea entre cambios | no | no |
| Cambia algo fuera de la esquina | no (0,93 de 255 de media: el ruido de comprimir) | no (0,55 de 255) |

- **Los números son de verdad.** Medí las bajadas del de delante en el bruto: la 20 sale en el segundo 19,0 y la voz dice «20» en el 18,8.
- **El bloqueo de escala se ha probado aparte**, porque estas dos escenas ya iban a ×1,0. En la charla de la piscina (3:08,8) la misma toma pasaba de ×1,0 a ×1,25 en el corte y ahora se queda en ×1,0: `h_escala.jpg`.

**3. No contradice nada: sí.** Buscado en `preferencias.md`, `reto.md`, `vlog.md`, `personal/*/preferencias.md` y `out/REGISTRO.md`.
- El diseño «tal cual» de MrBeast sigue igual. `reto.md` ya dice «donde hay contador, no hay zoom».
- El clic: en las refs va mudo, pero el 24 de noviembre Lucas preguntó «¿no van con efectos de sonido?». Va flojo y se quita con `"snd": ["click", 0]`.

**4. Se deshace: sí.** Se quita la lista y sale lo de antes. Para quitar el código: `git checkout -- plantilla/herramientas/montaje/paso3_plan.py plantilla/herramientas/montaje/comun.py plantilla/herramientas/montaje/paso5_audio.py plantilla/estudio/src/comun/Juego.tsx`.
- Sin contadores: plan, gráficos y salida de `casa-creadores` y `reset-dopamina`, idénticos byte a byte a los de antes de tocar nada.
- Con un número suelto: mismo plan, y pintado igual, 0 píxeles distintos en 4 marcadores y 3 momentos. La primera versión no lo cumplía (perdía la sombra de la cifra sobre el «$») y está corregida.

## Avisos falsos
- Sin lista no sale ninguno, en los dos vídeos.
- Con los dos contadores de la prueba, tampoco.
- El de cambio de tamaño solo salió donde puse a propósito el salto en la salida de un golpe de ×1,65.

## Otras comprobaciones
- Cuenta atrás (100 → 99 → 98), sin etiqueta, encima de un recurso, con un vaivén pedido, en motion y con un ancla imposible: todas hacen lo esperado o dicen el motivo.
- Sonido: en la pista de efectos hay clic en los 4 saltos del duelo y en ninguno de los otros 28 cambios. En la cocina, ninguno. Con `"snd": ["click", 0]` desaparece.
- En la mezcla final, el clic va a unos −40 dB y dura 0,15 s. En el primer salto del clip, lo que suena en la escena está de 6 a 14 dB por encima y lo tapa bastante; en el segundo está de 2 a 7 por debajo y se distingue.
- `tsc`: sin errores.

## Dudas
- **Nadie ha oído el clic.** Está medido, no escuchado. En `despues_duelo.mp4` cae en 1,8 s y 8,3 s; `antes_duelo.mp4` lleva la misma mezcla sin él. Si Lucas no lo nota o le molesta, lo más fácil es dejarlo mudo, como en las refs.
- **Contar es trabajo a mano.** La herramienta no cuenta repeticiones: se cogen de la voz o se miran en el bruto. `programas/cuenta.py` valió para el duelo, pero es de esa toma, no de la skill.
- El blanco no se lee sobre una ventana o un cielo. No avisa: por eso en la cocina va arriba a la derecha.
- Un contador largo son más segundos de gráficos que renderizar. No he medido cuánto alarga un vídeo entero.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\contador-que-salta\`: los cuatro clips, con sonido; las hojas `h_duelo.jpg`, `h_cocina.jpg` y `h_escala.jpg` (arriba antes, abajo después) y `h_corte.jpg` (fotogramas seguidos de los dos saltos); los planes de antes y después; `casos\` y `programas\`.
- `out\contador-que-salta`: el proyecto de la prueba (420 MB). Se puede borrar, con `out\contador-lista`, `contador-suelto`, `contador-motion` y sus carpetas de `estudio\src\videos\`.
- Para volver a renderizarlo hay que añadir su composición a `estudio\src\Root.tsx`: la quité al acabar y el archivo está como antes.
- En `out\casa-creadores\trabajo\` del banco quedan trozos revelados de 0045 y 0056 y dos fotogramas sueltos. No estorban.
