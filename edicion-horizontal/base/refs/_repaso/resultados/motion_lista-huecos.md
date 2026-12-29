# lista-huecos — resultado (2026-12-24)

**Veredicto: SE QUEDA.**

## Para Lucas, en dos líneas
En las listas ya se ven todas las filas desde el principio, vacías y en gris, y cada una se llena cuando la dices. Antes salía una fila sola en
medio de la pantalla vacía, y todo se movía de sitio con cada fila nueva. Además, los logos de TikTok, Instagram y demás pueden ir dentro de su fila.

## Qué se ha cambiado y dónde
- `plantilla/estudio/src/comun/Motion.tsx` → `Lista`:
  - Con `huecos`, las filas están puestas desde el primer fotograma: contorno, casilla o número y una barra gris donde irá el texto.
  - Cada una se llena en 8 fotogramas, se teclea y se marca. No sube, y el bloque no se recentra.
  - Las cápsulas, el tecleado y el ✓ son los de antes.
- `plantilla/herramientas/montaje/motion_plan.py`:
  - `MOTION_LISTA_HUECOS` para todas las listas y `"huecos"` para una sola.
  - Con huecos, la fila entra 0,2 s antes de su palabra (antes 0,9).
  - **Nuevo**: una fila puede llevar logos, `{"txt": "Redes sociales", "logos": [{"img", "en"}]}`.
- `base/refs/estudio/estilos/motion.py`: `MOTION_LISTA_HUECOS = True`. En el código, el valor de serie es `False`, lo de antes.
- `plantilla/herramientas/montaje/timing_textos.py`: cuenta 0,2 s en vez de 0,9 en las listas con huecos. No estaba en la mejora, pero sin esto calculaba mal cuándo se lee cada fila.

El texto de la regla está en `para_redactar/motion_lista-huecos.md` y sustituye a B3 y B4 de `sintesis_motion.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 6 refs de 4 canales, vueltas a mirar.

| Ref | Canal | Qué hace |
|---|---|---|
| `CCUSpJkAfgU` 0:36,7 | Matt Penny | Cinco filas con número y barra gris; el texto llega 0,10–0,19 s antes de su palabra |
| `eSKtElOffVU` 2:11,4 | Adrián Sáenz | Tres cápsulas con número y barra gris; el icono entra dentro de su fila, 0,36 s antes |
| `R9HLtrNlRj4` 5:16,6 | Adrián Sáenz | Tres pistas vacías, ≈1 s antes de llenarse una |
| `TnTu1QWaWc0` 19:14,25 | Nate Gentile | Ocho casillas discontinuas desde el corte |
| `KFRyal9l72o` 34:43,05 | Nate Gentile | Tres cajas discontinuas del ancho de su texto; 0,05–0,11 s antes |
| `M_1IGXSQX_g` 1:48,3 | Caffeinated Blogger | Cuatro cajas discontinuas; se llenan 0,09–0,22 s antes |

Dos citas de la mejora no son huecos: en `2drvLH-3o0Q` 5:45 las filas salen ya escritas y se marcan después, y `wiGnEnTsihc` 3:35 no enseña
huecos, solo filas que no se recolocan. El respaldo aguanta sin ellas. La barra gris no venía en la mejora: es lo que hacen Matt Penny y Adrián.

**2. Sale mejor: sí**, a tamaño real y a 1 fotograma, con `reset-dopamina`:

| | Antes | Ahora |
|---|---|---|
| Lista de 1:32: recorrido del título (sobre 1080 px de alto) | 296 px | 0 (0,3 de ruido al medir) |
| Lista de 1:32: fotogramas en que se mueve | 136 de 393 | 0 |
| Zona del gráfico con algo, al empezar | 16 % | 78 % |
| Zona del gráfico con algo, de media | 34 % | 77 % |
| Lista de 2:31: recorrido / fotogramas en que se mueve | 128 px / 52 | 0 / 0 |
| Lista de 2:31: zona con algo, al empezar | 7 % | 39 % |
| Tamaño de letra de la lista de 1:32 | 4,6 % | 5,2 % (al no haber logos arriba) |

La mejora pedía 0 px de movimiento y ≥ 10 % de la pantalla ocupada desde el corte: se cumplen los dos. «Zona del gráfico» es lo que queda a la
derecha de su tarjeta. El «ahora» de 1:32 lleva los logos en su fila, y eso **cambia el plan** (una copia en `plan_con_logos_en_su_fila.py`). Con el
plan tal como está también mejora: los huecos salen y la lista no se mueve, pero la hilera de logos de arriba se sigue recolocando. Eso está visto en 23 fotogramas, no medido.

**3. No contradice nada: sí.** Lucas aprobó «lista en cápsulas» y «logos de marca a color» (v2, 2026-12-09), y las dos cosas siguen igual. El
hueco ya estaba apuntado como pega en `OBSERVACIONES.md` («mucho lienzo vacío […] la lista se recoloca cada vez que entra una fila»).

**4. Se deshace: sí.** Con `MOTION_LISTA_HUECOS = False` en el `ajustes.py` del creador:
- `capas.json` y `video.json` salen idénticos byte a byte a los de antes del cambio;
- 17 fotogramas de las tres listas, con el código viejo y el nuevo: 17 de 17 idénticos.

## Otras comprobaciones
- Tema claro, tema gris y lista sobre el presentador (sin cápsula): renderizados y mirados con un plan de prueba. Salieron tres fallos míos, ya corregidos:
  la barra tachaba el texto unos fotogramas, los huecos casi no se veían en gris, y las casillas vacías quedaban apagadas sobre la madera.
- `"huecos": False` en una sola lista: esa vuelve a los 0,9 s y las demás no cambian.
- `timing_textos.py`: 61 textos, 0 avisos. No se ha añadido ningún aviso nuevo.
- `casa-creadores`: plan idéntico byte a byte al que dejó la unidad `fallos` (no usa listas de motion).
- `tsc`: sin errores. Los cuatro estilos cargan. El banco queda con su plan y sus ajustes de siempre.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/motion_lista-huecos/`:
- **`antes_y_ahora_1.31.mp4`**: arriba antes, abajo ahora, con su voz. Es el que hay que ver.
- `arriba_ANTES_abajo_AHORA.jpg`: cuatro momentos de ese vídeo.
- Clips sueltos: `AHORA_1.31-1.45.mp4`, `AHORA_1.53-1.55.mp4`, `AHORA_2.31-2.36.mp4`. El antes de los tres es el vídeo entregado, `out/2026-12-09_reset-dopamina_v2.mp4`.
- A 1 y 2 fotogramas: `tira_AHORA_entrada.jpg` y `tira_AHORA_una_fila.jpg`.
- `solo_huecos_sin_tocar_el_plan_1.31.jpg`, `tema_claro.jpg`, `otros_casos.jpg` y `sobre_el_presentador.jpg`.
- Planes: `plan_despues/` y `plan_con_valor_de_antes/`. El medidor: `mide_ahora.py`.

## Cómo se deshace
- Para una lista: `"huecos": False` en la pieza. Para un creador: `MOTION_LISTA_HUECOS = False` en su `ajustes.py`. Para todos: lo mismo en `estilos/motion.py`.
- Entero: `git checkout -- <los cuatro archivos>`.

## Dudas y lo que falta
- Si una lista tiene que guardar la sorpresa de cuántas cosas vienen, hay que acordarse de poner `"huecos": False`. No hay aviso.
- La fila más larga, con sus logos, manda en el ancho y no se parte. Con 4 logos cabe a 5,2 %; con más, hay que mirarlo.
- Los logos en su fila los pone quien escribe el plan: los vídeos ya hechos no cambian solos.
- No se ha probado una lista en `partida` ni en `pantalla`, ni en `motion-banco`, ni el render completo.
- La lista «Fuera» sigue con ✓ en lo que hay que quitar: es la mejora `lista-quitar`, y aquí no se ha tocado.
