# panel-lateral — resultado (2026-12-26)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Cuando cuentas algo, ahora se puede enseñar a un lado mientras se te sigue viendo la cara en el resto de la pantalla. Antes había que elegir: o la cosa o la cara.
Mira `antes_2_ironman.mp4` y `despues_2_ironman.mp4` (6,6 s, con su voz): antes el nado os tapaba, y ahora se os ve reír a los dos mientras nadas al lado.

## Qué se ha cambiado y dónde
En `plantilla/herramientas/montaje/`:
- `paso3_plan.py`: `PANEL` en `plan.py`. **Se escribe igual que un `BROLL`**: una línea de `BROLL` se pasa a `PANEL` tal cual.
  - Una columna a todo el alto, un tercio del ancho. Entra deslizando en 0,3 s y se va en la mitad, o con el corte si ahí hay uno.
  - El plano principal se corre para que la cara quede centrada en el resto, quieto y a ×1,0. Con dos caras parecidas, caben las dos.
  - Va al lado contrario a la cara. Varios clips seguidos cambian por corte y el panel se queda.
  - Si no se puede poner, no se pone y dice por qué. `REPETIDO`, `MISMO CLIP`, `PISA` y `CHOQUE` cuentan también el panel.
  - Una palabra-golpe que cae dentro se centra sola en lo que queda libre.
- `dinamica.py` y `paso4_render.py`: el movimiento y el render, con ffmpeg. No usa Remotion.
- `comun.py`, `sdr.py`, `ver.py`, `hoja_recursos.py`, `hoja_textos.py` y `planos_vacios.py`: tienen en cuenta los clips del panel.
- `plantilla_video/plan.py`: cinco líneas que lo explican y la lista vacía.

**Distinto de lo que pedía la mejora:**
- **El orden al escribirlo.** Pedía `(ancla, segundos, clip, t…)`; va como `BROLL` para no tener que aprender dos formas.
- **Una foto se pasa antes a clip**, como para `BROLL`. No he probado ninguna.

## Los cuatro filtros

**1. Respaldo: sí.** 7 refs de 4 canales:
- Plex: `YZ2VBs_L-yQ` 8:48,42 y 10:48,63 · `f7XyEQsj5ac` 11:30,27 y 19:32,83 · `H60gIOBl-PM` 10:50,73 y 10:54,83.
- Lucas Valero: `25cCk0oNb5E` 17:39,10, 17:43,32 y 19:02,40.
- Rubén Holgado: `8cKZWMFUVaM` 12:22,78 y 12:36,92 · `zViswHE1zTo` 6:14,21 y 6:20,68.
- Paul Cuffaro: `SRY6LjNxD18` 3:51,56.

De la primera he visto los fotogramas seguidos. De las demás uso las medidas de sus fichas.

**2. Sale mejor: sí, donde importa la cara.** Con sus brutos de `casa-creadores`, visto a 1080p y en fotogramas seguidos:

| | Minuto | Antes (`BROLL`) | Ahora (`PANEL`) |
|---|---|---|---|
| 1. «la casa principal» (2,6 s) | 0:33,9 | la fachada entera, 2 s; él desaparece | **Mejor**: señala hacia la casa y la casa está ahí. Se ve menos fachada |
| 2. «prepararme el Ironman» (2,9 s) | 3:15,8 | el nado los tapa 2 s | **La mejor**: se ríen los dos mientras él nada al lado |
| 3. «Desayunaremos» (3,6 s, dos clips) | 19:57,3 | la mesa entera, 1,8 s | **Empate**: la comida luce más a pantalla completa y su cara no añade nada |

La 3 enseña cuándo no usarlo. Está escrito en la regla.

Medido en los vídeos acabados, fotograma a fotograma:

| | Cara vista | Cabeza entera en su hueco | Centro de la cara en el hueco (media) | Negro |
|---|---|---|---|---|
| 1 | 78 de 78 | 78 de 78 | 47 % | ninguno |
| 2 | 87 de 87 | 86 de 87 | 49 % | ninguno |
| 3 | 109 de 109 | 109 de 109 | 50 % | ninguno |

- El fotograma que falta en la 2 se pasa un 1 % del hueco. En ese vídeo el detector ve a ratos una tercera cara; no he mirado si es por eso.
- **No tiembla.** Con el panel quieto, la imagen se aparta de su sitio 0,17 px de 1.280 en la 1 y 0,66 en la 3. En la 2 llega a 1,1 px, y es sobre todo la cámara en mano: el bruto y el vídeo se leen con medio fotograma de diferencia.

**3. No contradice nada: sí.** He buscado en `preferencias.md`, los estilos, `CONTEXTO.md`, los dos creadores y `REGISTRO.md`.
- «Nada tapa la cara ni el sujeto»: si la cara no cabe entera, no se pone.
- «Un recurso enseña aquello de lo que se habla desde su primer fotograma»: vale igual. Se mira en `hoja_recursos.py`, que lo enseña con el cuadro entero.
- Motion: con el presentador en tarjeta o en pantalla partida, no actúa.

**4. Se deshace: sí.** Se quita de `PANEL` y sale lo de antes. Con la lista vacía, en `casa-creadores` y `reset-dopamina`:
- Plan, gráficos y avisos de `paso3`: idénticos a los de antes de tocar nada.
- Las 116 órdenes de render de los dos vídeos: idénticas con el código de antes y con el de ahora.
- `ver.py`: el mismo archivo, byte a byte, en los tres fotogramas probados.

Para quitar el código, antes del commit: `git checkout --` sobre los diez archivos de arriba.

## Avisos falsos
- Sin paneles no sale ningún aviso nuevo en ninguno de los dos vídeos: 0.
- Con paneles, casi 40 peticiones raras: encima de un recurso, de un golpe, de una cifra o de una X, sin cara, con dos caras, con un trozo difuminado, muy corto, mal escrito… Todas hacen lo esperado o dicen el motivo.

## Fallos míos que han sacado las pruebas, ya arreglados
- El último fotograma salía con una franja negra. No se veía en las hojas; lo encontró la medida.
- `paso3` se caía si el plano venía ampliado y se cortaba donde entra el panel.
- **Las letras de motion no se comprobaban** y el panel podía quedar debajo. Ahora se para con `PISA`.

## Otras comprobaciones
- Un clip vertical en el panel cabe casi entero: queda muy bien.
- Funciona en motion (`reset-dopamina`, bruto HDR de iPhone), mirado con `ver.py` y sin renderizar.
- Salir con el corte: renderizado y mirado, limpio.
- `rehacer.py`: al cambiar un panel, rehace solo su tramo.
- **Tiempo**: la primera vez, `paso3` tardó 37 s con tres paneles, porque mira las caras en el bruto. Lo guarda y después tarda 6 s.

## Dudas
- **No lo he visto en un vídeo entero**: solo tres, sueltos. En las refs sale pocas veces.
- Va mudo y sin efecto al entrar. Una ref de Plex le pone un barrido de sonido; no lo he puesto porque Claude no oye.
- Lo ancho no cabe en un tercio. Hay que elegir qué parte se ve, con `(zoom, cx, cy)`.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\panel-lateral\`: los seis clips, las hojas `hoja_1` a `hoja_3` (arriba antes, abajo después), las tiras `entra_…`, `cambia_…` y `sale_…`, `plan_antes\`, `plan_vacio\`, `casos\` y `programas\`.
- `out\panel-lateral`: el proyecto de la prueba. Marca 2,3 GB, pero casi todo son enlaces a los brutos revelados de `casa-creadores`. Se puede borrar, con `estudio\src\videos\panel-lateral`.
- Para volver a renderizarlo hay que añadir `PanelLateralCapas` a `estudio\src\Root.tsx`; lo he dejado como estaba.
