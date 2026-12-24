# letra-minima — resultado (2026-12-24)

**Veredicto: SE QUEDA.** Pasa los cuatro filtros. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Los textos pequeños de los gráficos («Fuera · 24 horas», «Cuando termines», las etiquetas, la frase del final) ahora se leen en el móvil: algunos son casi el doble de grandes.
Lo grande no cambia de tamaño y nada te tapa la cara ni las manos. Si un texto no cabe a buen tamaño, el programa avisa para acortarlo.

## Qué se ha cambiado y dónde
- `plantilla/herramientas/montaje/motion_plan.py` → `letra_minima` (nuevo): calcula el tamaño que da un 3 % de mayúscula con la letra del creador, mira cuánto cabe y avisa (`AVISO LETRA`) si se queda por debajo del 2,7 %.
- `plantilla/herramientas/montaje/comun.py` → `alto_mayuscula` (nuevo): cuánto mide una mayúscula en cada letra.
- `plantilla/estudio/src/comun/Motion.tsx` → `cuerpo`, `chico` y `sobre` (nuevos): pintan ese mínimo; lo que ya iba más grande no se toca.
  - Los sobretítulos crecen hacia arriba: lo de debajo no se mueve. Si son largos, antes de partirse juntan un poco las letras.
  - En las píldoras crece la letra, no la píldora.
  - Entre los pies de dos iconos seguidos queda siempre un hueco.
- `base/refs/estudio/estilos/motion.py`: `MOTION_LETRA_MIN = 0.03`. En el código, el valor de serie es `0`, lo de antes.

El texto de la regla está en `para_redactar/motion_letra-minima.md` y sustituye a A7 de `sintesis_motion.md`.

**Distinto de lo que pedía la mejora:** alcanza también a píldoras, pies de icono, rótulos, comparaciones, barras y texto tecleado. El título dice «nada que haya que leer», y en ese mismo
vídeo las píldoras y los pies iban al 2 %. Sin tocar: las piezas 3D, la dirección web de `captura` y las filas de las listas (de estas solo avisa).

## Los cuatro filtros

**1. Respaldo: sí.** Lo más pequeño que ponen para leer, medido otra vez en el vídeo original:

| Ref | Canal | Mayúscula |
|---|---|---|
| `M578pw7lrqY` 5:43,97 | Aleix Treso | 3,1 % («En su lugar», un sobretítulo) |
| `0uNJM6IGacI` 7:15,2 | Aleix Treso | 3,6 % (fila de lista) |
| `rStytOzzLwo` 0:36,6 y 6:10,5 | vidIQ | 3,0 % y 2,7 % |
| `RFyozYt443U` 13:56 | Nate Gentile | 2,9 % los títulos; lo que va al 2,1 % no se lee |

- Tres canales entre el 2,7 y el 3,6 %. Seis fichas apuntan como fallo de la ref lo que baja de ahí (`CCUSpJkAfgU`, `wiGnEnTsihc`, `DBdC5Y5vNuo`, `M_1IGXSQX_g`, `RFyozYt443U`, `M578pw7lrqY`).
- **Dos citas de la mejora no valen**: `4FyQ-_3jDh4` 1:20,4 no tiene ninguna letra, y `M578pw7lrqY` no llega al 4,5 % que se le daba. El respaldo aguanta sin ellas.

**2. El después es mejor: sí.** `reset-dopamina`, montado con sus brutos y medido en píxeles a 1920×1080:

| Momento | Antes | Ahora |
|---|---|---|
| 1:32, «Fuera · 24 horas» | 17 px (1,6 %) | 34 px (3,1 %) |
| 2:24, «Cuando termines» | 21 px (1,9 %) | 33 px (3,1 %) |
| 2:31, «Cambios reales» | 19 px (1,8 %) | 33 px (3,1 %) |
| 0:21, píldoras | 23 px (2,1 %) | 31 px (2,9 %) |
| 0:38, pies de los iconos | 21 px (1,9 %) | 26 px (2,4 %): no cabe más |

- Los tres momentos que pedía la mejora pasan de 32 px.
- En movimiento: mirados fotogramas seguidos de los cinco clips. La letra ya puesta no se mueve (menos de 0,1 px por fotograma).
- Mirarlo en movimiento sirvió: con la primera versión, las píldoras ganaban una fila y la última tapaba los dedos en 0:21. Corregido; ahora el bloque mide lo mismo de alto que antes.
- De las 12 piezas que van sobre Lucas y llevan el mínimo, 7 quedan igual, 4 crecen solo a los lados o hacia arriba y una baja 10 px (el rótulo de 0:10).
- **Nada fuera de su zona, con dos matices.** La lista de 1:32 ya acababa 15 px por debajo de la suya y sigue igual. «Cuando termines» empieza 13 px por encima de la zona del bloque (antes, 2 px): su
  altura está puesta a mano en el plan, y sigue a 73 px del borde de la pantalla.

**3. No contradice nada: sí.** Ni las preferencias de Lucas ni el registro dicen nada de estos tamaños. Siguen igual sus letras, sus colores, los textos y los tiempos. La regla de que las píldoras no
bajen hasta las manos se respeta. El vídeo aprobado (`reset-dopamina` v2) no se ha tocado.

**4. Se deshace: sí.** Con `MOTION_LETRA_MIN = 0`:
- `capas.json` y `video.json` de los dos vídeos salen idénticos byte a byte a los de antes;
- 48 fotogramas de piezas, código viejo y nuevo: 45 idénticos. Los otros 3 cambian 1 nivel de 255 en uno o dos puntos, y el código viejo contra sí mismo da lo mismo: es ruido de la gráfica.

## El aviso nuevo: falsos que da
- `reset-dopamina`: 2 avisos, los dos ciertos: pies de los iconos (0:35, 2,4 %) y píldoras de 0:51 (2,6 %, por «Salir del piloto automático»).
- `casa-creadores`: 0; no usa motion, y su plan sale idéntico.
- Plan de `motion-banco` (leído, sin tocarlo): 0.
- 18 casos a mano con dos letras: 5 avisos, todos en casos hechos para que no cupieran.

## Otras comprobaciones
- `motion-banco`: sus 9 piezas con texto pequeño, pintadas antes y ahora sobre fondo liso. De ahí salió el hueco entre pies de icono, que casi se tocaban.
- `timing_textos.py`: 61 textos, 0 avisos. `tsc`: sin errores. `documental` y `motion`, los dos estilos con `.py` en `refs/estudio/estilos`, cargan.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/motion_letra-minima/`:
- **`antes_y_ahora.mp4`**: arriba antes, abajo ahora, cinco momentos (15 s, sin sonido). Es el que hay que ver.
- `arriba_ANTES_abajo_AHORA.jpg`: los mismos cinco, quietos. `clips/`: cada uno suelto, a 1920×1080.
- `reset_12_momentos_ANTES.jpg` y `reset_12_momentos_AHORA.jpg`, `motion-banco_ANTES_y_AHORA_por_parejas.jpg`, `otros_casos_AHORA_Montserrat_e_InterTight.jpg`.
- Planes: `plan_antes/`, `plan_con_valor_de_antes/` y `plan_despues/`. Medidores: `mide.py` y `quieto.py`.

## Cómo se deshace
- Para una pieza: `"letra_min": 0`. Para un creador: `MOTION_LETRA_MIN = 0` en su `ajustes.py`. Para todos: lo mismo en `estilos/motion.py`.
- Entero: `git checkout -- <los cuatro archivos>`.

## Dudas y lo que falta
- **Dos sitios de `reset-dopamina` siguen por debajo del 3 %** (los dos avisos). Se arreglan en el plan con menos palabras: «Sin enfoque» en vez de «Te quita enfoque», «Sin piloto automático». No se ha tocado el plan.
- Las píldoras de 0:15 se quedan al 2,9 %, y «Series» pasa a la fila de «Videojuegos». No avisa porque está a un paso del 3 %.
- «Te cuesta más disfrutar» sale en tres líneas (antes, dos) y la fila de iconos sube unos 30 px.
- La frase del final (2:54) es 206 px más ancha; cabe con margen.
- El diagrama antiguo (`"pista": True`) deja que una palabra larga como «Entrenamiento» se salga de su caja. Ya pasaba y no se ha tocado: el de ahora no lo hace.
- `2drvLH-3o0Q` (Adrián) entra solo por su ficha: el fotograma que miré no enseñaba ese texto.
- Los clips de listas, titular e iconos se montaron antes de los dos últimos retoques (píldoras y hueco entre pies). Su plan y sus piezas salen iguales con el código final; el de las píldoras sí está rehecho.
- No se ha hecho un render completo.
