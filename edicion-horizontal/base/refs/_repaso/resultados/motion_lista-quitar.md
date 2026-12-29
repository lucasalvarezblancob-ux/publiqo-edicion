# lista-quitar — resultado (2026-12-24)

**Veredicto: SE QUEDA.** Pasa los cuatro filtros. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
En la lista «Fuera · 24 horas», cada cosa que hay que quitar lleva ahora una ✕ y se apaga cuando la has dicho. Antes llevaba el mismo ✓ amarillo
que «En su lugar», y sin leer parecían dos listas de cosas buenas.

## Qué se ha cambiado y dónde
- `plantilla/estudio/src/comun/Motion.tsx`:
  - `Lista` con `"signo": "no"`: la ✕ se dibuja en dos trazos donde iría el ✓, y la fila baja al 58 % cuando ya está escrita y han llegado sus logos. Vale para toda la lista o para una fila.
  - `Iconos` con `"signo": "no"`: la misma ✕ cruza el disco a los 12 fotogramas de salir, y el disco y su rótulo se apagan. Para toda la pieza o para un icono.
- `plantilla/herramientas/montaje/motion_plan.py`: lee el signo de cada fila y para si no es `"no"` o `"si"`.

No hay ajuste nuevo en `estilos/motion.py`: es una opción de cada pieza. El texto de la regla está en `para_redactar/motion_lista-quitar.md` y sustituye a B5 de `sintesis_motion.md`.

**Distinto de lo que pedía la mejora:**
- La ✕ va en la tinta del tema (blanca en oscuro, negra en claro), no en su gris. Probé las dos: en gris tenía un contraste de 3,7:1 y en pequeño se perdía; así, 11,7:1.
- Los logos de dentro de una fila no se apagan. Lucas pidió logos «a color como los logos normales».

## Los cuatro filtros

**1. Respaldo: sí.** 6 refs de 4 canales, vueltas a mirar en el vídeo original.

| Ref | Canal | Qué hace |
|---|---|---|
| `bXOd_ISz0qw` 38:04 | Nate Gentile | ✓ en su acento; ✕ en gris, con la miniatura y el nombre apagados. Sin rojo: es casi lo que se ha hecho |
| `AdSRM63p9PA` 4:49,9 | camposgym | ✕ clara, sin rojo, 7 fotogramas después del icono, en dos trazos seguidos; el disco se apaga en ≈7 |
| `CCUSpJkAfgU` 0:19,7 y 3:37,15 | Matt Penny | ✕ sobre un logo que se oscurece; ✕ en el sitio del icono, con el nombre apagado y tachado. En rojo |
| `0uNJM6IGacI` 7:14,6 y 8:32 | Aleix Treso | ✕ roja para lo malo, ✓ para su lista de cosas buenas |
| `RFyozYt443U` 4:16,2 | Nate Gentile | ✕ roja junto a «Leer» |
| `M578pw7lrqY` 5:44 | Aleix Treso | Tachado, sin ✕ |

`eqPQc0Y5HKE` 10:49,6, que añadía la síntesis, no vale: son líneas verdes y rojas con candados, sin ninguna ✕.

**2. Sale mejor: sí.** `reset-dopamina` 1:38,4–1:45,3, el mismo plan con solo `"signo": "no"` añadido a esa lista. Medido con la lista ya llena:

| | Fuera, antes | Fuera, ahora | En su lugar |
|---|---|---|---|
| Píxeles del acento en las filas (1920×1080) | 11.476 | 96 | 17.416 |
| Contraste del texto con su cápsula | 10,8:1 | 5,3:1 | 14,4:1 |
| Contraste de la casilla | 8,0:1 | 11,7:1 | 11,7:1 |

- A un cuarto de tamaño (480×270) y sin leer, ya no se confunden.
- El texto apagado sigue por encima de 4,5:1. Se apaga después de escribirse entero, no mientras se lee.
- En movimiento, mirado cada 2 fotogramas: nada salta ni cambia de sitio. Su cara es la misma en los dos clips (45,5 dB en el peor fotograma).

**3. No contradice nada: sí.** Lucas aprobó en la v2 la lista en cápsulas y los logos a color, y siguen igual. Esa v2 llevaba los ✓ en «Fuera», pero no hay nada escrito suyo
sobre ellos. No se ha usado rojo: rompe «un acento sobre neutro» y lo tiene que decidir él.

**4. Se deshace: sí.** Sin `signo` sale lo de antes:
- los planes de los dos vídeos del banco, idénticos byte a byte;
- 43 fotogramas con el código viejo y el nuevo (listas e iconos, con y sin huecos, tema oscuro y claro, y sobre el presentador): 43 de 43 idénticos.

## Otras comprobaciones
- Mirados con casos sueltos: tema claro y gris, lista mezclada (✓ y ✕), sin huecos, con números, con `atenuar`, sobre el presentador, y los iconos en disco, en baldosa y con logos.
- Salieron dos fallos míos, ya corregidos: con `atenuar` los dos apagados se sumaban y el texto casi desaparecía, y la ✕ blanca se perdía sobre los logos de disco blanco.
- `signo` mal escrito (`"NO"`, `"mal"`, `False`): para y dice qué poner.
- `timing_textos.py`: 61 textos, 0 avisos. `tsc`: sin errores. Los cuatro estilos cargan.
- El banco queda con su plan de siempre y las herramientas al día.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/motion_lista-quitar/`:
- **`antes_y_ahora.mp4`**: arriba antes, abajo ahora, con su voz. Es el que hay que ver.
- `arriba_ANTES_abajo_AHORA.jpg`: cuatro momentos de ese vídeo. Los clips sueltos: `ANTES_1.38-1.45.mp4` y `AHORA_1.38-1.45.mp4`.
- `a_un_cuarto_ANTES_AHORA_ensulugar.png`: las tres listas en pequeño.
- `seguido_cada_2_fotogramas.jpg` y `tira_una_fila_cada_2_fotogramas.jpg`: el movimiento.
- `otros_casos.jpg` y `tonos_de_la_equis_gris_ELEGIDA_blanca.png`: los demás temas y las tres ✕ que probé.
- Planes: `plan_antes/`, `plan_sin_signo/`, `plan_despues/` y `plan_con_signo.py`. Cómo se midió: `casos.py`, `mide.py` y `logica.py`.

## Cómo se deshace
- En un vídeo: quitar `"signo": "no"` de la pieza.
- Entero: `git checkout -- edicion-horizontal/plantilla/estudio/src/comun/Motion.tsx edicion-horizontal/plantilla/herramientas/montaje/motion_plan.py` desde la raíz del repo.

## Dudas y lo que falta
- **Hay que acordarse de ponerlo.** Ningún programa avisa si una lista de cosas que quitar va con ✓. Depende de que la regla quede en `motion.md`, y los vídeos ya hechos no cambian solos.
- En ese plan, los logos van en una hilera aparte, encima, y ahora son lo más vivo del cuadro. Quedan mejor dentro de su fila (mejora `lista-huecos`); visto en un caso suelto, no en un clip.
- Los iconos con ✕ solo están vistos en casos sueltos: ninguno de los dos vídeos del banco los usa.
- Sobre el presentador se ha probado con un fondo marrón liso, no con su imagen real detrás.
- No se ha lanzado el render completo.
