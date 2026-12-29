# Tres retoques que salen de releer todo lo cambiado (2026-12-26)

Para quien redacta en el Mac. He leído entero `git diff origin/main` de las reglas. No hay ninguna que mande hacer dos cosas distintas, ni ajustes sin regla, ni reglas sin código. Quedan tres frases que retocar.
Ninguna cambia cómo sale un vídeo, así que no llevan id G.

## 1. `base/refs/dinamicos/estilos/vlog.md`, Estructura, punto 6
- **Hoy dice**: «**El pico se sostiene**: plano largo y menos cortes (7 de 15, ver §2.5)»
- **Qué se ve ahora**: el § 2.5 dice 5 de 15 y nombra los cinco (rh-avispas, nil-restaurante, plex-coche, rh-hotel, plex-gane). La tabla de Diferencias también dice 5. El 7 es la cifra de antes, que se quedó sin cambiar.
- **Regla propuesta**: «**El pico se sostiene**: plano largo y menos cortes (5 de 15, ver §2.5)»
- **Qué código la aplica**: `TRANQUILO`, sin cambios.

## 2. `base/refs/dinamicos/CONTEXTO.md`, receta de cortes y zooms, punto 5
- **Hoy dice**: «Entra algo antes de su palabra (`RECURSO_ANTES`, G018); en una lista, clavado»
- **Qué se ve ahora**: el programa sí adelanta el primer plano de una lista (`paso3_plan.py`, `adelanto`). Los demás no se mueven. En las refs, los planos de una enumeración van de −1 a 6 fotogramas de su palabra (`yakutia`, `sumo`).
- **Regla propuesta**: «Entra algo antes de su palabra (`RECURSO_ANTES`, G018); en una lista solo se adelanta el primer plano, y los demás van clavados a su palabra»
- **Qué código la aplica**: `RECURSO_ANTES`. Para que el primero también vaya clavado, `{"adelanto": 0}` detrás de la lista.

## 3. `base/refs/dinamicos/estilos/vlog.md`, Textos y gráficos, «Nombres de persona»
- **Hoy dice**: «No cambia ningún corte ni zoom; píldora con el usuario pegada al pecho (nil-sagrada); retrato + nombre que se escribe…»
- **Qué se ve ahora**: la explicación de cómo se pide quedó metida en medio de la lista de formas. «Píldora» y «retrato» parecen parte de lo que hace `TRK`, y no lo son.
- **Regla propuesta**: «No cambia ningún corte ni zoom. Otras formas vistas, sin pieza hecha: píldora con el usuario pegada al pecho (nil-sagrada); retrato + nombre que se escribe…»
- **Qué código la aplica**: `TRK` con `{"cabeza": True}`, sin cambios.

## Sin tocar, para que lo sepas
- **Deshacer G017 no devuelve la música de antes en vlog y reto.** Sus niveles de partida también cambiaron (vlog, de −22 a −17; reto, de −19 a −13,5). Para volver del todo, el `BASE` de antes en `MUSICA_NIVELES`. Está escrito en `vlog.py` y `reto.py`, pero no en G017.
  Se puede añadir a G017: «En vlog y reto, además, `BASE` −22 y −19».
- **Los 16 `bNN.mp3` de los botones ya no los usa nadie** (3 MB, casi mudos). Ahora suena un clic en cada pulsación. No los he borrado: un plan viejo de gráficos todavía los cita.
