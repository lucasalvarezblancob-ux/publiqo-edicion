# cartela-dia-legible — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Solo cambia los vídeos que piden la cartela; hoy no la lleva ninguno. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
La pantalla negra de «Día siguiente» lleva ahora la letra casi el doble de grande: en el móvil se lee, y antes costaba.
Mira `movil_400px_izq_ANTES_der_DESPUES.png` (a la izquierda antes, a la derecha después) y los clips `antes_1_dia2.mp4` y `despues_1_dia2.mp4`.

## Qué se ha cambiado y dónde
- `plantilla/herramientas/montaje/paso3_plan.py`: ajuste nuevo `CARTELA_DIA_ALTO = 0.04` (G016). Antes era un 0,022 fijo dentro del gráfico, sin nombre.
- Ahí mismo, algo que la mejora no pedía: desde 40 letras la frase baja de tamaño para caber en una línea, nunca a menos que antes. El `alto` puesto a mano en un plan manda.
- `plantilla/estudio/src/comun/Intro.tsx`: solo un comentario. Su 0,022 se queda para los planes viejos.

El texto de la regla está en `para_redactar/vlog_cartela-dia-legible.md`.

## Los cuatro filtros

**1. Respaldo: sí, 5 refs de 3 canales.** He vuelto a mirar las cinco en el vídeo original:

| Ref | Minuto | Texto | Alto de la letra |
|---|---|---|---|
| `USAb2UK3RBQ` | 5:45,9 · 15:27,6 · 21:22,7 | «Next day» ×2 y «Two days later», sobre negro | 3,6 % en las tres |
| `-20xkn9-zms` | 10:12 | «2 weeks later», sobre negro | 4,1 % |
| `4-VPvXju2qI` | 3:14 | «DÍA 1», sobre imagen | ≈ 12,5 % |
| `U55U4bwly0M` | 8:17,3 | «DÍA DEL COMBATE», sobre imagen | ≈ 10,5 % |
| `D_qSXDLKocE` | 11:21,4 | «DÍA 2», sobre imagen | ≈ 26 % |

Las dos primeras, medidas a 1080p; las otras tres, a ojo sobre un fotograma reducido. La ficha vieja de `USAb2UK3RBQ` decía 2,2 %: de ahí venía nuestro número, y estaba mal.

**2. Sale mejor: sí**, en los dos cambios de día de verdad de `casa-creadores`, visto a tamaño real, a 400 px de ancho y en fotogramas seguidos:

| | Minuto en el banco | Ancho que ocupa, antes → ahora |
|---|---|---|
| 1. De la cena al sábado, «DÍA SIGUIENTE» | 10:36,2–10:39,0 | 13,0 → 23,6 % |
| 2. De la noche al domingo, «Al día siguiente» | 19:48,5–19:51,0 | 13,6 → 24,7 % |

- Solo cambian los 41 fotogramas con texto de cada clip. Los destellos y los planos de antes y después son idénticos.
- La letra sigue centrada y quieta: no hay temblor.

**3. No contradice nada aprobado: sí.** No hay nada escrito sobre el tamaño de esta cartela en `preferencias.md`, los estilos, las preferencias de Lucas y Reino Selva ni `REGISTRO.md`. Va en la línea de G014, la letra mínima de los textos secundarios.

**4. Se deshace: sí.** Con `CARTELA_DIA_ALTO = 0.022` en el `ajustes.py` del creador, el plan vuelve a pedir 0,022 en todas, y el fotograma de «DÍA SIGUIENTE» sale idéntico, byte a byte, al de antes. Para quitar el código, desde la carpeta de la skill:
`git checkout -- plantilla/herramientas/montaje/paso3_plan.py plantilla/estudio/src/comun/Intro.tsx`

## Otras comprobaciones
- **Los dos vídeos del banco** salen idénticos, byte a byte, en plan y gráficos.
- **Frases largas**, con cuatro letras (Montserrat, Inter Tight, Lexend y Unbounded): hasta 56 letras caben en una línea, con un 4 % de margen como poco. Con 82 letras en Unbounded se parte en dos, igual que antes: es demasiado texto para 1,4 s.
- `{"alto": 0.03}` en el plan se respeta, y los tiempos (`negro`, `flash_in`) también.
- El estudio pasa la comprobación de tipos sin errores.
- **Avisos falsos**: ninguno, no añade avisos.

## Dudas
- «Se lee en el móvil» está mirado en una imagen reducida a 400 px, no en un teléfono.
- La cartela de la prueba la he puesto yo: el vídeo entregado no la lleva y ahí tapa el final de la escena anterior. Sirve para ver la letra, no como propuesta de montaje.
- Las tres refs que ponen el día sobre imagen lo llevan mucho más grande. Para eso ya está el rótulo «DÍA N»; esta es la cartela pequeña sobre negro, la de Alessio.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\pruebas\cartela-dia\`:
- los cuatro clips (sin sonido), `movil_400px_izq_ANTES_der_DESPUES.png`, las tiras `tira_arriba_ANTES_abajo_DESPUES.jpg` y `tira_2_arriba_ANTES_abajo_DESPUES.jpg`, y `frases_largas.jpg`;
- `plan_antes\` y `plan_despues\`, `casos\` (de serie y con 0,022) y `programas\`, con el plan de la prueba.

El proyecto de prueba lo he borrado y el banco está como estaba, con el código nuevo ya copiado.
