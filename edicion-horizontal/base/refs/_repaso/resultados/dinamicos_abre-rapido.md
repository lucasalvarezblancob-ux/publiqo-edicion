# abre-rapido — resultado (2026-12-26)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Ahora un plano puede empezar pegado a una cara o a una cosa y abrirse en medio segundo hasta enseñar quién más está o dónde.
Compara `antes_4_oyer.mp4` y `despues_4_oyer.mp4` (4 s): antes la cámara saltaba de su cara al plano general; ahora se abre y aparecen los tres que le miran.

## Qué se ha cambiado y dónde
En `plantilla/herramientas/montaje/`:
- `paso3_plan.py`: `ABRE = [(ancla, {"z": 1.6, "cx": 0.5, "cy": 0.4, "f": 18})]` en `plan.py`. Todo lo que va entre llaves es opcional.
  - **En un corte a otra toma**, el plano nace cerrado en ese punto. Sin `cx`, `cy` busca la cara; si hay varias, dice dónde está cada una.
  - **Detrás de un golpe** (`REACCIONES`, `FUERTES` o un corte de escala de ×1,2 o más), sale del mismo encuadre y no se ve ningún salto.
  - Vale con quien habla, en una pieza `V` y en un recurso de `BROLL`. Al final lista las puestas y las que no, con su porqué.
- `dinamica.py`: la curva de la apertura, y una función, `escala`, que dice a qué tamaño está un plano en cada fotograma.
- `ver.py`, `hoja_textos.py`, `hoja_seguimiento.py` y `hoja_recursos.py`: usan esa función en vez de su copia de la cuenta.
- `plantilla_video/plan.py`: tres líneas de ejemplo.

**Distinto de lo que pedía la mejora:**
- **Arranca suave, no solo frena.** Pedía «con frenada». Medidas fotograma a fotograma, ninguna de las 6 refs arranca de golpe. Con la frenada de siempre, el 16 % del camino se iba en el
  primer fotograma y lo de cerca no se llegaba a ver.
- **Dura 0,6 s de serie, no 12 fotogramas.** En las refs va de 0,4 a 1,2 s. Se admite de 0,33 a 1,2 s.
- **Un arreglo para el estilo motion.** El plano de antes de abrir se queda sin su deriva lenta; con ella, la apertura empezaba con un saltito de ×1,33 a ×1,30.

El texto de las reglas está en `para_redactar/dinamicos_abre-rapido.md` y sustituye a B4 de `sintesis_dinamicos.md`.

## Los cuatro filtros

**1. Respaldo: sí, 6 refs de 6 canales** (4 dinámicos y 2 de reto). Medidas otra vez en el vídeo original:

| Ref | Minuto | Escala | Tarda | Qué descubre |
|---|---|---|---|---|
| `t_Y973V_XiA` (Xokas) | 21:51,60 | ×1,47 → ×1 | 0,56 s | de la cara a la taza y el bar; acababa de cerrarse |
| `H60gIOBl-PM` (Plex) | 1:26,07 | ×2,2 → ×1 | 0,8 s | de la sonrisa a la calle; nace cerrado en un corte |
| `25cCk0oNb5E` (Lucas Valero) | 21:38,42 | ×1,74 → ×1 | 1,0 s | del que se ríe a los otros dos; detrás de un golpe de 0,56 s |
| `zViswHE1zTo` (Rubén Holgado) | 0:00,00 | ×1,18 → ×1 | 0,4 s | poco: es más energía que descubrir |
| `11WwqobM_RE` (Jesse James West) | 13:59,44 | ×2 → ×1 | 0,47 s | aparece el que está a su lado; en un corte |
| `gTKS8SAwUzE` (MrBeast) | 5:19,0 | ×7,5 → ×1 | 1,2 s | están al borde de un cañón |

**2. Sale mejor: sí en los cuatro sitios, mucho en dos.** Mismos segundos de `casa-creadores`, mirados en foto y en fotogramas seguidos:

| Sitio | De qué a qué | Cuánto gana |
|---|---|---|
| 16:15,8 | de la cara de Oyer, tras un golpe, a los tres que le miran | mucho: antes era un salto |
| 14:46,3 | de la botella de cava a los dos que se la juegan | mucho: se entiende por qué compiten |
| 10:36,0 | del que habla a toda la mesa con los móviles | algo: además disimula un corte entre dos planos casi iguales |
| 6:47,4 | de la sandía a la merienda | algo: la cámara ya se movía y se nota menos |

Medido en los vídeos acabados:
- **No tiembla**: 0,01 px de 3840 entre fotogramas seguidos. Con la forma que ya había, 1,4.
- **Hace lo pedido**: la escala se aparta como mucho un 0,2 %.
- **Acaba exactamente a ×1,0**: con una imagen quieta, el último fotograma es idéntico al plano sin zoom.
- **Lo de cerca nace centrado**: la botella y la cara, sí. La sandía, al 41 % del ancho, porque está cerca del borde. Si queda muy a un lado, avisa.
- **Detrás de un golpe no hay salto**: el cambio entre fotogramas pasa de 46 (el corte de antes) a 12, lo mismo que dentro del golpe.

**3. No contradice nada aprobado: sí.** Son «pocos zooms animados», ninguno lento, con tope en ×1,8 (su regla deja pasar de ×2 solo para un detalle). «La cámara no tiembla» está medido.
En `REGISTRO.md` y en `personal/` no hay nada en contra.

**4. Se deshace: sí.** Sin `ABRE`, `casa-creadores` y `reset-dopamina` dan el mismo plan, los mismos gráficos y los mismos avisos, idénticos byte a byte.
`REACCIONES` comparte ahora la forma de elegir la cara: con cuatro golpes de prueba, el código viejo y el nuevo dan lo mismo.
En un vídeo, se borra su línea de `ABRE`. Para quitar el código, desde la carpeta de la skill:
`git checkout -- plantilla/herramientas/montaje/{paso3_plan,dinamica,ver,hoja_recursos,hoja_textos,hoja_seguimiento}.py plantilla/herramientas/montaje/plantilla_video/plan.py`

## Avisos falsos
Ninguno: cero en los dos vídeos del banco, que no usan `ABRE`. En las pruebas, el único aviso tenía razón.

## Casos raros probados
| Caso | Qué hace |
|---|---|
| A mitad de una toma a ×1,0 | no la pone: sería cerrar de un salto para volver a abrir |
| En mitad de un golpe, o a un fotograma de su final | abre desde ahí; en el segundo caso, se ajusta al corte |
| Donde empieza un golpe | no la pone: «ánclala donde acaba» |
| Otro golpe menos de 1 s después | no la pone |
| Toma de 0,8 s | no la pone: no da tiempo a ver lo que se abre |
| Varias caras y no se dice cuál | no la pone y da el sitio de las cinco |
| Cara grande | cierra menos (×1,37) |
| Sobre un recurso | la pone; si el recurso lleva su propio zoom, no |
| Tramo tranquilo, un fail o una X encima | no la pone y dice por qué |
| Principio de capítulo | la pone en lugar de la que va sola |
| Un nombre sobre la cabeza mientras se abre | la sigue bien, mirado en 8 fotogramas |
| Estilo motion, en tarjeta o pantalla partida | no la pone |
| Algo mal escrito | se para y explica cómo se escribe |

## Dudas
- **Dónde ponerla es criterio.** El programa comprueba que cabe, no si al abrir se descubre algo. Si alrededor no hay nada, es un zoom de adorno.
- **Cuántas por vídeo**: no he montado un vídeo entero con ellas. Propongo de 2 a 4.
- **La apertura de capítulo sigue como estaba** (×1,4, con la frenada de siempre). Esta curva le iría mejor, pero cambiaría todos los vídeos: queda en «Por decidir».
- **Sin desenfoque de movimiento.** Se ve en Jesse James West y en MrBeast. Aquí no lo he echado en falta, pero no lo he probado.
- Con `DETRAS` (texto detrás de la persona) y `FOCOS` no se ha renderizado. Con `DETRAS` encima, no la pone. Con `FOCOS` no hay aviso: si coinciden, hay que mirarlo.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\pruebas\abre-rapido\`:
- **Antes y después**, con la voz: `antes_1_cava.mp4`, `antes_2_mesa.mp4`, `antes_3_sandia.mp4`, `antes_4_oyer.mp4` y sus `despues_…`.
- **Fotogramas**: `h_1.jpg` a `h_4.jpg` (arriba antes, abajo después) y `seguidos_1.jpg` a `seguidos_4.jpg`.
- **Referencias**: `referencias.jpg`, y en `refs\` la escala de cada una fotograma a fotograma.
- **Medidas**: `medidas.txt`. **Para repetirlo**: `programas\`, `casos\` y `salida_despues.txt`.

Los proyectos de prueba los he borrado. El banco está como estaba, con el código nuevo ya copiado.
