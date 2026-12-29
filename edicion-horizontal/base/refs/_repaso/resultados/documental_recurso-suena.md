# recurso-suena — resultado (2026-12-24)

**Veredicto: SE QUEDA**, a falta de que Lucas lo oiga: Claude no oye, y aquí todo está medido. No cambia ningún vídeo si no se pide. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Cuando pongo un plano encima de tu voz, ahora puede oírse lo que se ve: los pasos, el agua. Va bajito, entra y sale con el plano, y tu voz queda igual.
Escucha `antes.mp4` y `despues.mp4` (9 s) y dime si los pasos y el agua están bien de volumen. Si en ese plano habla alguien, no lo pongo y aviso.

## Qué se ha cambiado y dónde
- `paso3_plan.py`: `SUENA = [(ancla, dB, "por qué vale")]` en `plan.py` marca el recurso de `BROLL` que lleva **esa misma ancla**. Solo hace falta el ancla. Si ahí no empieza ningún recurso, se para y lo dice.
- `paso5_audio.py` → `lo_que_se_ve`: coge el sonido de su clip desde el mismo segundo que la imagen y lo mezcla de corte a corte, con 2 f de fundido.
  - Volumen: −12 dB respecto a la voz de ese momento, o −9 si nadie habla (`SUENA_DB`). Un golpe suelto se queda, como mucho, 6 dB por encima de eso.
  - **No lo pone, y avisa**, si el clip no tiene pista, si está casi mudo (menos de −50 dB), si ahí habla alguien o si es la misma toma que ya suena en la voz.
- `plantilla_video/plan.py`: `SUENA = []`, con su explicación.

**Distinto de lo que pedía la mejora:**
- **La transcripción no basta para saber si alguien habla**: se salta a la gente del fondo. De 33 recursos del banco dejaba pasar 8 con aviso del detector de voz, y en 6 todo apunta a que hay gente hablando. Por eso se usa también ese detector, que ya venía instalado.
- **Tercer dato, «por qué vale»**: se salta ese aviso cuando una persona ha escuchado el clip y le parece bien. Sin él, un aviso equivocado no tendría salida.
- **La misma toma que la voz**, u otra cámara en el mismo instante: sonaría dos veces, así que no se pone.
- En una lista de planos suenan todos, cada uno con su clip.

El texto de la regla está en `para_redactar/documental_recurso-suena.md` y sustituye a B1 de `sintesis_documental.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 6 refs de 6 canales, según las fichas, y lo que Lucas pidió en `alimentacion` («está muteado el audio, yo pondría como pone el agua»). He vuelto a medir 5 momentos de 4 refs, separando la voz del resto:

| Ref | Momento | Lo que no es voz, respecto a la voz |
|---|---|---|
| `5JCOqYdS9PY` | 9:25,2, barca | −12 a −16 dB |
| `5JCOqYdS9PY` | 8:16, archivo | −12 a −15 dB |
| `7tZRasU_hYQ` | 2:00,4, olas | −10 a −13 dB; sube en el corte de entrada y cae ≈15 dB en el de salida |
| `M3oT3-4sSOY` | 1:57,6, gotas | −7 a −10 dB |
| `vZnMcN1fz_4` | 6:29,2, bajo el agua | −5 a −9 dB |

Esa medida lleva dentro la música, así que el sonido del plano va algo más bajo. El −12 cae en medio de lo que hacen.

**2. Sale mejor: sí en lo que se puede medir; falta el oído de Lucas.** 9 s con su voz, él andando y el nadador:

| | Pasos (`0094`) | Agua (`0014`) |
|---|---|---|
| Antes | mudo | mudo |
| Ahora, respecto a la voz | −14,2 dB | −12,6 dB |
| Los 0,4 s más fuertes | −6,0 dB | −6,8 dB |
| Desfase con la imagen | 0 ms | 0 ms |

- Los pasos quedan 1,2 dB por debajo de los 11–13 que pedía la prueba: llevan pisadas fuertes y manda el tope de los golpes. El programa lo dice.
- Entra y sale a menos de 0,1 f del corte. No hay chasquido: el salto en los bordes es 100 veces menor que dentro.
- **La voz es la misma**, muestra a muestra, antes de ajustar el volumen final. Después cambia unas 0,01 dB.
- Que son pasos y agua lo dice un clasificador de sonidos (pasos, 0,99) y lo que se ve; en el agua duda entre pasos y agua (0,52 y 0,43).

**3. No contradice nada: sí.** Va con dos reglas suyas: «un gesto que se hace callado se enseña […] con su sonido» y «nunca huecos mudos». Los efectos de montaje siguen a cero en documental.
En Reino Selva, la voz de quien graba va siempre disfrazada: el aviso evita que se cuele por aquí.

**4. Se deshace: sí.** Se quita `SUENA` del `plan.py` y sale lo de antes. Comprobado, código viejo contra nuevo y sin `SUENA`:
- `paso3`: plan, gráficos y avisos idénticos byte a byte en `reset-dopamina` y `casa-creadores`;
- `paso5`: la mezcla idéntica en `casa-creadores` (23 min) y en la prueba documental, y en esta también el audio final.

## Avisos falsos
Sin `SUENA` no sale ninguno. Pidiendo sonido para **todos** los recursos (nadie lo haría):

| | Recursos | Suenan | «Ahí habla alguien» |
|---|---|---|---|
| `casa-creadores` | 13 | 2 | 11 |
| Prueba documental, versión B | 20 | 3 | 17 |

- De los 28 avisos, 1 parece falso (el agua de `0014`, 88 s) y 2 son dudosos (`0049`, que puede ser música del gimnasio, y `0063`, 21 s). Contrastado con otra transcripción sin filtro y con el clasificador.
- `reset-dopamina` no tiene recursos.
- **En un archivo tipo vlog casi todo lleva gente hablando.** Esto sirve sobre todo para naturaleza, animales, agua y objetos.

## Otras comprobaciones
- 20 casos con clips de mentira, todos bien (`casos.py`): sin pista, casi mudo, clip que se acaba antes, final del vídeo, otra cámara, golpe suelto, recurso partido por el corte de escala.
- `paso3` con lista de planos, sin dB, con motivo y con un ancla sin recurso.

## Dudas
- **No distingue la música que ya suena en el clip** (un gimnasio, un bar). Tiene derechos y chocaría con la nuestra: hay que escucharlo. Va escrito en la regla.
- Un clip muy flojo se sube: `0077` (viento y pájaros, según el clasificador) sube 14 dB y puede traer soplido. El programa dice cuánto lo sube.
- En una pausa de la voz de más de 1 s, `paso6_musica.py` sigue alargando la música. Para dejar un sonido solo, lo suyo es una pieza `V(…)`, como hasta ahora.
- No se ha probado con música debajo ni en un documental entero.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\recurso-suena\antes.mp4` y `despues.mp4`; al lado, los programas con que se ha medido.
- `out\recurso-suena`: el proyecto de la prueba (120 MB). Se puede borrar, con `estudio\src\videos\recurso-suena`.
