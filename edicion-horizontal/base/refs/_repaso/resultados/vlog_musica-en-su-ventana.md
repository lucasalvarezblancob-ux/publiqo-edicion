# musica-en-su-ventana — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Solo cambia los vídeos que lo piden; hoy no lo pide ninguno. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
En el mejor momento del vídeo, la música puede callarse antes y volver de golpe por encima de las voces, sin subirla en todo lo demás.
Escucha `corto_antes.mp4` y `corto_despues.mp4` (25 s, con sonido): es cuando descorcháis el cava en el vídeo de la casa.

## Qué se ha cambiado y dónde
En `plantilla/herramientas/montaje/`:
- `paso6_musica.py`: una ventana de música admite `{"db": 3}`, 3 dB por encima de la voz; con `-3`, por debajo.
  - Mide la voz de alrededor y ese trozo de canción, y escribe a cuánto ha quedado.
  - Mientras alguien cuenta algo, vuelve al nivel de siempre en un cuarto de segundo, y ya está abajo cuando empieza la palabra.
  - Si en toda la ventana no hay 1,5 s sin alguien contando algo, no sube y lo dice.
- `plantilla_video/plan.py`: dos líneas de ejemplo.

**Distinto de lo que pedía la mejora:** los gritos del directo no bajan la música. El plan era bajarla con cualquier voz, pero en el cava habría
subido y bajado con cada «¡uy, uy, uy!». En las avispas de Rubén Holgado pasa lo mismo que hago yo: sigue arriba con lo que se grita (13:28 y
13:41) y cae unos 15 dB cuando entra quien lo cuenta (13:31). A cambio, el programa escribe qué frases del directo quedan debajo.

El texto de la regla está en `para_redactar/vlog_musica-en-su-ventana.md`.

## Los cuatro filtros

**1. Respaldo: sí, 5 refs de 3 canales.** Las he vuelto a medir en sus pistas separadas, todas con la misma regla:

| Ref | Minuto | Justo antes | Al entrar, respecto a la voz |
|---|---|---|---|
| `K50kF-qmtIQ` | 28:46,25 | −25,9 dB | +2,7 dB |
| `D_qSXDLKocE` | 13:23,5 | −18,3 | +1,5 (hasta +4) |
| `U55U4bwly0M` | 14:17,60 | −37,9 | +3,9 |
| `4-VPvXju2qI` | 27:04,55 | −12,4 | +2,8 |
| `-20xkn9-zms` | 7:36,35 | −12,9 | +11,5 |

Las fichas daban +11 y +9 a las dos primeras. Con la misma regla para todas salen +2,7 y +1,5, y por eso el ejemplo lleva 3.

**2. Sale mejor: sí en lo que se puede medir; falta que lo oiga Lucas.** Probado con sus brutos de `casa-creadores`, en el duelo de flexiones y el cava:

| | Antes | Callada, sin subirla | **Callada y con +3** |
|---|---|---|---|
| Música en los 47 s de antes | sonando, 7 dB bajo la voz | callada | callada |
| Música desde el corcho (15:22,0) | 6,5 dB bajo la voz | 6,9 bajo la voz | **3,0 por encima** |
| Lo que sube el sonido final en el corcho | 3,5 dB | 5,5 dB | **8,4 dB** |

- Pide +3 y queda a +3,0, medido con otro programa que no usa nada del paso 6.
- La música entra en el fotograma en que suena el corcho. En la imagen salta unos 2 fotogramas antes: van juntos.
- El sonido final queda en −13,9 LUFS y su pico en −1,3 dB, como antes.
- Subir esa ventana no cambia el resto: fuera de ella, 0,3 dB como mucho, menos un segundo justo después (15:37), que sale 2,5 dB más bajo.
  No es la mejora: la normalización sube sola lo flojo, y tras un rato fuerte tarda un poco más.
- Al partir la ventana del duelo en dos, la misma canción entra en otro punto cuando vuelve a salir (22:22). Eso ya pasaba al partir cualquiera.
- La imagen es la misma en las tres versiones: solo cambia el sonido.

**3. No contradice nada aprobado: sí.** «Música solo cuando toca» y «ningún plano sin voz se queda sin música» siguen igual. Los 47 s callados
llevan el sonido del sitio y a la gente hablando. En `preferencias.md`, `personal/` y `REGISTRO.md` no hay nada en contra.

**4. Se deshace: sí.** Se quita `"db"` de esa ventana. Sin él, `casa-creadores` y `reset-dopamina` dan la misma música y la misma mezcla, byte a
byte, y los mismos mensajes. Para quitar el código, desde la carpeta de la skill:
`git checkout -- plantilla/herramientas/montaje/paso6_musica.py plantilla/herramientas/montaje/plantilla_video/plan.py`

## Avisos falsos
Ninguno: sin `"db"` no sale una línea nueva. El aviso nuevo («ahí no pasan 1,5 s sin voz») salió en las dos ventanas preparadas para eso.

## Casos raros probados
| Caso | Qué hace |
|---|---|
| Primero directo y luego alguien contando | arriba en lo primero; en lo segundo, igual que siempre (0,07 dB de diferencia como mucho) |
| Alguien contando todo el rato | no sube y avisa |
| `-20` | baja en vez de subir |
| En la intro, con un silencio de remate dentro | el silencio se respeta |
| Con un aparte dentro | sigue callada en el aparte |
| Hasta el final del vídeo, subiendo 15 dB | la mezcla llega a +0,8 dB y acaba en −1,4: no se recorta (normalizados solo los últimos 68 s) |
| Las demás ventanas | idénticas |

## Dudas
- **Nadie lo ha oído.** Todo está medido. Lo que decide Lucas es si +3 le gusta o si se pasa.
- **Usarlo mucho lo estropea.** Es para una o dos veces por vídeo, y el programa no lo limita: lo dice la regla.
- **Lo que se dice en un plano del directo queda debajo de la música.** Si tiene que entenderse, la ventana acaba antes. En la prueba la corté en
  15:35,9 por eso: justo después alguien se despide a cámara.
- **La voz de alrededor** son las frases contadas a menos de 30 s. En el cava solo hay 4 s, y a gritos, así que usa la media de todo el vídeo. Con
  esas voces cercanas, la música quedaría igualada con ellas, no por encima.
- **En las referencias no se puede separar** la música del sonido del sitio: las cifras son de los dos juntos.
- **Que la música crezca 15 s hasta el golpe** (alessio-vuelta, 27:50,8) no está hecho: es otra opción, y solo la he visto en una referencia.
- **Para otra unidad**: la normalización final (`paso5_audio.py`) dice que aplica la misma ganancia a todo, pero cuando el directo ya llega al tope
  no lo hace: en este vídeo sube lo flojo hasta 4 dB. Ya era así y no lo he tocado.
- `comparar.py` no lo he pasado: mira los planos y los gráficos, y este cambio no los toca.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\pruebas\musica-en-su-ventana\`:
- `corto_antes.mp4`, `corto_callada_sin_subir.mp4` y `corto_despues.mp4`: de 15:12 a 15:37.
- `antes.mp4`, `callada_sin_subir.mp4` y `despues.mp4`: 75 s, para oír también el silencio de antes.
- `refs_medidas.txt`, `medidas.txt`, `casos.txt`, `salida_despues.txt`, `salida_casos.txt` y `programas\` (con el plan de la prueba, `plan_despues.py`).

Los proyectos de prueba los he borrado (9,6 GB) y el banco está como estaba, con el código nuevo ya copiado. Solo
cambia un archivo a medias que ya había en `casa-creadores/trabajo/sdr/` (`132_392.mp4.tmp`): ahora está entero. No lo usa nadie.
