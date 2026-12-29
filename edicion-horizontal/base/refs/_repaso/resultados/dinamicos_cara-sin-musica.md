# cara-sin-musica — resultado (2026-12-26)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Cuando la cámara salta a la cara de alguien que se queda callado, la música puede callarse justo mientras se ve esa cara y volver de golpe con el plano siguiente.
Compara `antes_2_cava.mp4` y `despues_2_cava.mp4` (9 s, con sonido): «El momento de la verdad», y tú miras el corcho en silencio.

## Qué se ha cambiado y dónde
En `plantilla/herramientas/montaje/`:
- `paso3_plan.py`: cada golpe de `REACCIONES` admite `"musica": False`. Lo apunta en el plano y lo dice en el resumen («sin música»).
- `paso6_musica.py`: calla la música desde el fotograma en que entra la cara hasta el que sale, con 1 fotograma de rampa a cada lado, fuera de la cara.
  - Varias caras seguidas son un solo silencio.
  - Si junto a la cara queda menos de 1 s de música suelta (otro silencio cerca, o el borde de la ventana), también la quita y lo dice.
  - Escribe cuántos dB menos se oye. Avisa si no se nota, si quedan más de 1,5 s sin voz ni música o si la música vuelve ya apagándose.
- `plantilla_video/plan.py`: una línea que lo explica.

**Distinto de lo que pedía la mejora:**
- **El aviso de 1,5 s mide el silencio de verdad**, no lo que dura el golpe: si alguien habla mientras se ve la cara, no salta.
- **El aviso de «no se nota» es nuevo.** La primera cara que probé, la de la piscina, no mejoraba nada: con todos gritando, la música ya no se oía. Como no puedo oírlo, lo tiene que decir el programa.

El texto de la regla está en `para_redactar/dinamicos_cara-sin-musica.md` y sustituye a B2 de `sintesis_dinamicos.md`.

## Los cuatro filtros

**1. Respaldo: sí, 5 refs de 2 canales** (Rubén Holgado y Plex). He medido otra vez 10 caras en sus pistas separadas:

| Ref | Cara | Fondo antes → con la cara | Cuándo se calla | Cuándo vuelve |
|---|---|---|---|---|
| `IZlB9E1scL4` | 16:08,34 · 1,90 s | −39 → −75 dB | en el corte (+2 fotogramas) | en el corte |
| `IZlB9E1scL4` | 16:20,72 · 2,10 s | −58 → −74 | ya estaba callada | en el corte |
| `IZlB9E1scL4` | 20:59,09 · 1,40 s | −45 → −56 | 0,3 s antes | en el corte |
| `IZlB9E1scL4` | 24:26,36 · 2,84 s | −45 → −51, con un ruido en medio | en el corte (+1) | 0,2 s antes de salir |
| `8cKZWMFUVaM` | 17:34,35 · 3,27 s, tres caras | −39 → −55 | en el corte (+2) | en el corte (+3) |
| `zViswHE1zTo` | 1:35,40 · 0,60 s | −38 → −62 | 0,4 s antes | en el corte |
| `zViswHE1zTo` | 9:07,02 · 2,40 s | −33 → −49 | en el corte (+2) | 0,4 s después |
| `YZ2VBs_L-yQ` | 0:32,75 · 0,67 s | −39 → −65 | 0,6 s antes | en el corte |
| `f7XyEQsj5ac` | 2:00,33 · 1,00 s | −30 → −60 | en el corte (+2) | 3 s después |
| `f7XyEQsj5ac` | 14:16,07 · 1,03 s | −38 → −64 | 0,7 s antes | 0,8 s después |

- En 5 cae en el propio corte y en 6 vuelve en el de salida. Es lo que hace la opción.
- `25cCk0oNb5E` 21:36,90 (tercer canal) la quita en el blanco y negro de después de la cara. No lo cuento.

**2. Sale mejor: sí donde el sitio está tranquilo.** Con sus brutos de `casa-creadores`, los dos con el mismo golpe de zoom:

| | Minuto | Lo que se oye con la cara, antes → ahora | |
|---|---|---|---|
| 2. Lucas mira el corcho | 15:06,53 · 1,30 s | −24 → −40 dB (16 menos) | **La buena**: silencio entre «el momento de la verdad» y «cuidado, no me revientes» |
| 1. «¿Tenéis hambre, chicas?» | 12:22,67 · 1,10 s | −17,9 → −19,3; en medio, hasta 12 menos | Se nota: la de las gafas aprieta los labios y no contesta |
| 3. Un amigo en el borde | 16:14,63 · 1,20 s | 0,2 dB menos | **No se nota**: todos gritan. El programa ahora lo avisa |

- La música vale exactamente cero en todos los fotogramas de la cara y vuelve en el primero de después. En los bordes no hay chasquido: el salto entre muestras es menor que el de la propia canción.
- Fuera de las caras, la música es idéntica muestra a muestra.
- En el sonido final, el resto del vídeo no cambia (0,00 dB). Solo el segundo de después del cava sube 1,3 dB, por la normalización, que ya hacía eso.
- La imagen es la misma. Vista a 1080p y en fotogramas seguidos: el corte y el silencio caen en el mismo fotograma.

**3. No contradice nada aprobado: sí.** Lucas pidió que ningún plano sin voz se quede sin música, por un plano andando que parecía un fallo. Aquí se pide a mano, dura
alrededor de 1 s, queda el sonido del sitio y pasado 1,5 s avisa. La skill ya quita la música antes de un remate (G005) y en los apartes.

**4. Se deshace: sí.** Se quita `"musica": False` y sale lo de antes. Sin la opción, `musica.wav`, el sonido final y los mensajes de `casa-creadores` son idénticos a los del código anterior, también con
un aparte, un vacío y un hueco puestos. El plan y los gráficos de `casa-creadores` y `reset-dopamina`, byte a byte. Para quitar el código, desde la carpeta de la skill:
`git checkout -- plantilla/herramientas/montaje/{paso3_plan,paso6_musica,plantilla_video/plan}.py`

## Avisos falsos
Sin la opción no sale ni una línea nueva. Con ella, en las 3 caras saltó uno y era verdad (la piscina).

## Casos raros probados
| Caso | Qué hace |
|---|---|
| Tres caras seguidas | un solo silencio de 3 s |
| Dos con 0,6 s entre medias | se unen, y avisa: 1,9 s sin voz ni música |
| A 0,5 s de un hueco de remate, de un aparte o del principio de la ventana | quita el trocito suelto |
| A 0,7 s de acabar la ventana | quita el trocito |
| A 2 s de acabar | la música vuelve, y avisa de que vuelve apagándose |
| Donde no hay música | lo dice y no toca nada |
| Un recurso tapa la cara entera | no hay golpe ni silencio |
| Un recurso tapa media cara | se calla solo lo que se ve; con menos de medio segundo, nada |
| 2,4 s sin voz | se calla y avisa |
| En el primer y en el último segundo del vídeo | bien |

## Dudas
- **Nadie lo ha oído.** Está todo medido; que lo escuche Lucas.
- **La ventana de las chicas la alargué 9 s**, igual en el antes y en el después: acababa 0,7 s después de la cara y no se habría oído volver la música.
- **En la mitad de las refs la música se va un poco antes de la cara** (0,3–0,7 s). Para eso sigue `HUECOS_MUSICA`; no lo he metido aquí.
- `reset-dopamina` no se ha probado con música: solo su plan y sus gráficos.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\pruebas\cara-sin-musica\`:
- `antes_N_…` y `despues_N_…`: los seis clips con sonido. `imagen_N.mp4`: sin él.
- `h_1.jpg` a `h_3.jpg`: los fotogramas de alrededor de cada corte.
- `refs_medidas.txt`, `medidas.txt`, `oido.txt`, `casos.txt`, `salida_antes.txt`, `salida_despues.txt` y `programas\`, con los planes de la prueba.

Los proyectos de prueba los he borrado (unos 6 GB). El banco queda con el código nuevo.
