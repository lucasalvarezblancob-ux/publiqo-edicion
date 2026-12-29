# fallos — resultado (2026-12-24)

**Veredicto: SE QUEDA**, los nueve arreglos. Tres cambian cómo sale un vídeo y llevan ajuste (G013, G014 y G015). El resto quita fallos o añade avisos.

## Para Lucas, en dos líneas
Los fallos que apuntaste en Casa de creadores están arreglados: los clips de DJI ya no salen girados, los botones de suscribirse suenan, los textos pequeños se leen en el móvil y la cámara también corta de escala cuando habláis en grupo.
Además, la edición avisa cuando una frase fuerte se queda sin golpe y ya no cierra por error un trabajo que iba bien.

## Fallo por fallo
«Casa» es `casa-creadores` y «reset» es `reset-dopamina`. Todos seguían en la skill nueva.

| Fallo | Qué se ha hecho | Prueba |
|---|---|---|
| Piezas V sin cortes de escala | Si se oye hablar más de 1,2 s en la pieza, lleva cortes como una T. `V_CHARLA`, G013 | Casa: de 85 a 93 planos con escala, de 19,0 a 19,4 cortes por minuto; solo cambian piezas V. Reset: ningún cambio |
| Textos secundarios ilegibles | Mínimo del 5,5 % del alto. `TEXTO_MIN`, G014 | Ocho parejas antes/ahora: se leen y el dato grande sigue mandando. Los que no caben agrandados se quedan como antes |
| La X de «eliminado» no sigue la cara (lo pasó la unidad `banco`) | Busca la cara en cada fotograma. `ELIMINADO_CARA`, G015 | Casa, 7:35: entraba 2,7 puntos a la derecha y 7,7 por debajo de su sitio; ahora entra en él |
| Botón `b02.mp3` mudo | Los 16 están mudos, no solo el 2. Suena un clic en cada pulsación; el 6 y el 10, que no pulsan, un pop | Botón 2 a ×1,25: clics en los fotogramas 125, 151 y 183, los que tocan |
| `FUERTES` sin golpe y sin aviso | `paso3_plan.py` dice cuáles se quedan sin golpe y por qué | Casa: 5 de 14 con golpe y 9 sin él, las mismas que la revisión. Reset: 1 de 1. Cero falsos |
| `comprobar_voz.py` con ratio inútil | Compara solo las T; HUECO y VOZ SIN TEXTO se cruzan con `linea.json` | Casa, 11:00–15:00: ratio de 0,809 a 0,905 y un HUECO falso menos. Reset: idéntico, 0,995 |
| `vigilante.py` cierra lo que usa la gráfica | Mira si el proceso trabaja en la gráfica y no cuenta `timeout` ni las consolas | Simulado: antes cerraba 5 procesos, 3 de ellos buenos; ahora solo los 2 colgados. `vigilante.py estado`, con render y transcripciones en marcha: ningún «posible colgado» |
| `render_vivo()` y `timeout` | Solo cuenta procesos de Python | Antes se veía a sí mismo; ahora no, y sigue viendo un render de verdad |
| Giro falso de DJI | `giro.py` (nuevo) lo comprueba con las caras y, si es falso, usa una copia sin recodificar | Los 7 clips de casa: falsos los 7. Dos clips con el giro de verdad: se respetan. iPhone: ni se mira. La copia da el mismo Log que el original. `paso0_preparar.py` entero con un clip corto (0078): ficha a 3840×2160 y hoja derecha |

### Otros fallos de los mismos documentos
- `tsc` fallaba en `Root.tsx` sin ningún vídeo: arreglado.
- ESTIRADA (`paso1_alinear.py`): el aviso explica ahora qué hacer. El corte sigue siendo a mano.
- Título de 4 s sin nada que suene: solo aviso, no se cambia. `vlog.py` lo deja mudo a propósito (0 de 9 refs llevan impacto).
- Tramos que cambian de color en `render_todo.py`: ya estaba corregido.
- `planos_vacios.py` y el house tour: es de la unidad `planos`.
- Log sin detectar en 64 de 81 clips: no comprobado entero. El `proyecto.py` de casa dice que la v4.40 ya los detecta todos.
- Los puntos 7–14 y 17 de `REVISION.md` son de ese vídeo, no de la skill.

### Encontrados por el camino y arreglados
- `caras.py` guardaba «sin caras» si la gráfica no abría el vídeo. Ahora lo repite con el procesador: 20 muestras donde salían 0.
- `CONTORNO = "sombras"` (deshacer G007) colgaba los gráficos: se llamaba a sí mismo sin fin.

## Los cuatro filtros

| | G013 `V_CHARLA` | G014 `TEXTO_MIN` | G015 `ELIMINADO_CARA` |
|---|---|---|---|
| 1. Respaldo | 7 refs de 5 canales (`rh-titanic`, `plex-gane`, `plex-coche`, `jjw-diamond`, `elxokas` ×2, `bycalitos`) | 8 canales, entre el 2,8 y el 5 % de letra a la vista; la skill, 1,5–2 % | Lucas, 2026-11-24: «trackea el cuerpo»; `mrbeast-trap` y `fezz-21`, pegada a la persona |
| 2. Sale mejor | Sí: 15:04–15:21, se acerca cuando hablan y se abre cuando uno se agacha | Sí, a tamaño real | Sí, en movimiento; se nota sobre todo al entrar |
| 3. No contradice nada | Sigue mandando «sin cara, sin cortes de escala». En motion, a 0 | Ningún tamaño escrito lo contradice; motion no usa esas piezas | Misma altura de siempre, sobre cara y pecho |
| 4. Se deshace | Sí | Sí | Sí |

Los otros seis son arreglos de fallos o avisos: no cambian ninguna regla y no llevan ajuste G.
**Prueba de deshacer**: con los tres ajustes en su valor de antes, `video.json` sale igual al del punto de partida en los dos vídeos. En `capas.json` solo se añaden dos datos internos que no se ven (`texto_min` y `clics`). `tsc`, sin errores.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/fallos/`:
- Escala: `v_charla_ANTES_15.04.mp4` y `v_charla_AHORA_15.04.mp4`.
- Textos: `textos_antes_ahora.jpg`; las ocho parejas, en `img/textos/` (izquierda antes, derecha ahora).
- X: `x_AHORA_7.34.mp4` y `x_eliminado_arriba_ANTES_abajo_AHORA.jpg`. El clip de antes es `../banco/casa_eliminado_7.34-7.37.mp4`.
- Giro: `giro_paso0_hoja.jpg`, `giro_dji_7_clips.jpg`, `giro_7_clips.txt` y `giro_de_verdad.txt`.
- Botones: `botones_sonido.txt` e `img/botones/`. Voz: `voz/`. Planes: `base/` (antes) y `despues/`.

## Sin comprobar
- **El sonido no lo ha oído nadie.** Está medido que los clics suenan y cuándo, no si gustan.
- `comprobar_voz.py` en casa entera: solo 4 de los 23 minutos, por tiempo. En ese trozo el ratio (0,905) sigue por debajo del 0,97 que pide la regla.
- `vigilante.py` cerrando procesos de verdad: solo simulado, porque había otro Claude trabajando.
- El render completo de los dos vídeos.
- La detección del giro sin caras: el 0077 no tiene ninguna. Acertó, pero avisa de que hay que mirarlo.

## Dudas para Lucas
- Botones 3 («SUBSCRIBETE») y 15 (rótulos al revés): propongo no usarlos. A otros diez les falta la tilde: ¿se rehacen?
- Los 16 `.mp3` mudos ya no se usan: ¿se borran?
- Título sin música: ¿un golpe suave?

## Cómo se deshace
- **Los tres que cambian el vídeo**: `V_CHARLA = 0`, `TEXTO_MIN = 0` o `ELIMINADO_CARA = False` en el `ajustes.py` del creador.
- **Los clics de los botones**: `SFX = {"boton": None}` en el mismo archivo, y vuelven a estar mudos. El pop del 6 y del 10 se quita en el plan, con `{"snd": None}` en su entrada de `BOTONES`.
- **El giro de un clip**: `GIROS = {"nombre": True}` en su `proyecto.py`, y se respeta el de los metadatos.
- **Todo**: `git checkout -- <archivo>` y borrar `montaje/giro.py`. Archivos: en `plantilla/herramientas/`, `caras.py` y `boton_idioma.py`; en su `montaje/`, `comun.py`, `dinamica.py`, `paso0_preparar.py`, `paso1_alinear.py`, `paso3_plan.py`, `paso5_audio.py`, `comprobar_voz.py`, `vigilante.py` y `vigilar_render.py`; en `plantilla/estudio/`, `src/Root.tsx`, `src/comun/Graficos.tsx` y `public/botones/b01–b16.json`; y `base/refs/estudio/estilos/motion.py`.
