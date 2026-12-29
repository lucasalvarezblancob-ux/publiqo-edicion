# En el diagrama, la raya nunca sale antes que su caja: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_diagrama-sin-rayas.md`. Motion está aislado: no va a la base ni lleva id G.

**Sustituye a B8 de `para_redactar/sintesis_motion.md`**, que se escribió antes de aplicar la mejora. Lo que cambia: además de la raya, el
grupo va centrado y se aparta para hacer sitio, y en una zona estrecha las cajas van en columna.

Todo es de `base/refs/estudio/estilos/motion.md`, § 5, fila `diagrama`. El ajuste es `MOTION_DIAGRAMA_PISTA`: antes `True`, ahora `False`, en
`estilos/motion.py`. En `motion_plan.py` el valor de serie sigue siendo `True`.

## 1. Qué hace

- **Hoy dice**: «nodos en cadena con conectores que se trazan»
- **Qué se ve ahora** (vuelto a mirar, a 1 fotograma o cada 8):
  - La raya sale con las dos cajas ya puestas, o a la vez que la segunda. 3 de 4 refs, 2 canales: `DBdC5Y5vNuo` 1:07,5 (nace en medio de los dos
    iconos y crece hacia ellos) · `eSKtElOffVU` 23:32 (la caja nueva y su raya, a la vez, en 3 f) · `eqPQc0Y5HKE` 12:16 (CPU, programa y, ≈0,5 s después, la línea).
  - `4FyQ-_3jDh4` 1:20,4 lo hace **al revés, pero encadenado**: la raya sale del primer círculo y el segundo nace en su punta, 10 f después. Nunca hay una raya suelta.
  - El grupo se recoloca con cada caja: `eSKtElOffVU` 23:32 (se aparta en 19 f a 25 fps y encoge ×0,95; la caja nueva entra cuando ya está quieto) y `4FyQ` 1:20.
  - Con las cajas puestas desde el principio, `_cL6dYjz5H0` 21:39: siete nodos con su camino, y lo que cambia es cuál se enciende.
- **Regla propuesta** (sustituye a la cita): «cajas en cadena. **Cada raya nace con la caja a la que llega, nunca antes** (`MOTION_DIAGRAMA_PISTA`). Lo que hay
  va siempre centrado: antes de cada caja nueva el grupo se aparta y encoge en 23 f para hacerle sitio, y la caja entra en su palabra. Si abre el
  bloque, la primera ya está puesta en el corte. En fila si la letra llega al 3 % del alto; si no (`tarjeta`, `partida`, cinco cajas o más), en columna.
  `"pista": True` en la pieza vuelve a lo de antes»
- **Qué código la aplica**: `Motion.tsx` → `DiagramaCadena` (`CADENA`); `motion_plan.py` (`pista`, y la primera caja en el corte).

## 2. Datos

- **Hoy dice**: «`nodos`, `en`»
- **Regla propuesta** (sustituye a la cita): «`nodos` (de 2 a 4, de una a cuatro palabras cada uno), `en`, `pista`»
- **Por qué de 2 a 4**: con cinco nombres cortos se va a columna y se lee; con cinco largos la letra ya no llega al 3 %. Para eso está la `lista`.

## 3. Relación con las listas

La `lista` enseña los huecos vacíos desde el corte y no se mueve; el `diagrama` se mueve y no enseña huecos. No es un descuido: en una lista se
anuncia cuántas cosas vienen, y en una cadena cada paso sale del anterior. Si el texto de `lista` queda como regla general («nada se recoloca»), hay que decir
que es de las listas.

## Por decidir (no se pasa como regla)

- **Que algo recorra la raya** (una luz) **o se encienda la caja que se nombra**: Adrián 23:27 y `_cL6` 21:39. Es de un solo canal, y encender lo que se nombra ya es la mejora `estados-iconos`.
- **Logos o imágenes dentro de las cajas**: Adrián 23:26 y camposgym 1:20. Hoy solo llevan texto. Llenaría más que la letra, pero es una pieza nueva.
