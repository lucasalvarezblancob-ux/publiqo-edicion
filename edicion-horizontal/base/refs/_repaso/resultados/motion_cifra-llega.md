# cifra-llega — resultado (2026-12-24)

**Veredicto: SE QUEDA.** Cumple los cuatro filtros. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Las cifras que cuentan acaban ahora justo cuando dices el número: en «resetear tu mente en 24 horas», el 24 sale al decir «24», no antes ni después.
De paso se ha arreglado un fallo: las cifras grandes se quedaban cortas (1.000 acababa en 999, y 100.000 € en 99.902 €). Ningún vídeo tuyo lo tiene.

## Qué se ha cambiado y dónde
- `plantilla/herramientas/montaje/motion_plan.py`:
  - `numero_dicho` (nuevo) busca el número en la voz, en los 3 s que siguen al ancla.
  - `cuenta_cifra` (nuevo) calcula cuándo entra la pieza para que el último dígito salga 3 f después de empezar a decirlo.
  - Si no hay sitio (entra con el corte de su bloque, releva a otra pieza o él aún vuelve), cuenta en lo que quede, nunca en menos de 12 f.
  - Si la pieza entra mucho antes que su número, espera en el 0 unos 10 f y alarga la cuenta, hasta 75 f.
  - La caja registradora suena con el último dígito.
  - `CIFRA`: los números. En una pieza, `"llega_en": ancla` dice a mano cuándo se dice el número, y `"llega": False` la deja como antes.
  - **Aviso nuevo**: si la voz no trae el número escrito con cifras («mil»), lo dice y la cifra se queda como antes.
- `plantilla/estudio/src/comun/Motion.tsx` → `Cifra`: la espera (`cuenta_en`) y el último paso de la cuenta.
- `base/refs/estudio/estilos/motion.py`: `MOTION_CIFRA = "llega"`. En el código, el valor de serie es `"sale"`, lo de antes.

**Distinto de lo que pedía la mejora:**
- La cifra no acaba en su ancla, sino en **su número**. En `reset-dopamina` el ancla es «resetear»: acabando ahí, el 24 habría salido 24 f antes de decirlo, peor que ahora.
- Se cuenta el último dígito, no el final de la curva: con 24, el dígito sale en el fotograma 15 de los 24.
- **El arreglo de los números grandes no estaba en la mejora.** La curva no llegaba al 100 %, y toda cifra de más de 512 pasos acababa mal: 1.000 → 999, 675 → 674, 99,9 % → 99,8 %. Se aplica también con `"sale"`, porque enseñaba un dato falso.

El texto de la regla está en `para_redactar/motion_cifra-llega.md` y sustituye a B9 de `sintesis_motion.md`.

## Los cuatro filtros

**1. Respaldo: sí.** 5 refs de 5 canales, con 7 cuentas vueltas a mirar. La palabra es la de su transcripción (±0,1 s); los fotogramas, a 30 fps.

| Ref | Canal | Cifra | Entra antes de la palabra | Último dígito, desde que empieza la palabra |
|---|---|---|---|---|
| `4FyQ-_3jDh4` 0:17,08 | camposgym | 100 % | 41 f | +5 f |
| `0uNJM6IGacI` 0:01,70 | Aleix Treso | 30 | 10 f | +5 f |
| `0uNJM6IGacI` 4:13,40 | Aleix Treso | 100.000 | 19 f, 10 de ellos quieta en 0 | +17 f |
| `0uNJM6IGacI` 10:09,30 | Aleix Treso | 99,9 % | 3 f, y 10 quieta en 0 | +41 f |
| `CCUSpJkAfgU` 6:23,60 | Matt Penny | 74 ¢ | 11 f | +7 f |
| `eSKtElOffVU` 2:28,9 | Adrián Sáenz | 675 | ≈82 f | 0 a +3 f |
| `KFRyal9l72o` 18:38,7 | Nate Gentile | 4 días | ≈85 f | 0 a +3 f |

- En las siete, el último dígito sale **mientras** se dice el número, nunca después. Las dos más tardías son números largos de decir.
- La mejora ponía «40» en Nate Gentile: es «4 días».
- En contra, según las fichas (no los he vuelto a mirar): `enk-QHmP6DY` y `R9HLtrNlRj4` arrancan antes pero acaban después.

**2. Sale mejor: sí**, con el gancho de `reset-dopamina`, sus brutos y a 1 fotograma:

| Caso | Último dígito antes | Ahora |
|---|---|---|
| La cifra anclada en «24», como pide hoy la regla (así iba `motion-banco`) | +15 f, casi al acabar la palabra | **+3 f** |
| El plan de Lucas, anclada en «resetear» | −9 f: salía sin haberlo dicho | **+3 f** |

- En el primer caso se nota. En el plan de Lucas el cambio es pequeño, porque su ancla ya estaba puesta a mano para eso; a cambio, el 0 se queda quieto 10 f al entrar, como en Aleix.
- En movimiento: con la cifra ya puesta, su centro se mueve 0,3 px como mucho (0,4 antes). No tiembla.
- Números grandes, pintados con la pieza de verdad: 1.000, 99,9 %, 675 y 100.000 € acaban bien; antes, los cuatro mal.

**3. No contradice nada: sí.** Lucas no ha dicho nada del ritmo de las cifras. El plan de la v2 que aprobó dice que el 24 se clava en «24», que es lo que hace ahora. «HORAS» sigue en su palabra.

**4. Se deshace: sí.** Con `MOTION_CIFRA = "sale"`, `capas.json` de `reset-dopamina` sale idéntico byte a byte al de antes del cambio, con los mismos avisos. `casa-creadores` sale idéntico con el ajuste puesto (no usa motion). Lo único que no vuelve atrás es el arreglo de los números grandes.

## Avisos falsos
Ninguno: 0 avisos nuevos en los dos vídeos del banco. Pero `reset-dopamina` solo tiene una cifra, así que **apenas está probado con vídeos de verdad**.

## Otras comprobaciones
- Qué cambia en el plan de `reset-dopamina`: la cifra y nada más (61 piezas).
- 21 casos montados a mano, a 25, 30 y 60 fps, todos bien (`casos.py`): «1.800» partido en dos por la transcripción, decimales, cuenta atrás, «mil», entrar con el corte, relevar a otra pieza, tarjeta y pantalla partida.
- La cuenta de fotogramas, contra la función de Remotion: 60 curvas, 0 se van más de 1 f (`curva.js`).
- `timing_textos.py`: 61 textos, 0 avisos. `tsc`: sin errores. Los cuatro estilos cargan.
- Los demás contadores (`Intro.tsx`, `Juego.tsx` y las escenas 3D) usan otra curva y no tienen el fallo de los números grandes.

## Dónde está el antes y el después
En `refs/repaso/banco/pruebas/motion_cifra-llega/`:
- **`antes_y_ahora_anclada_en_24.mp4`** (el que más se nota) y **`antes_y_ahora_plan_de_lucas.mp4`**: arriba antes (franja roja), abajo ahora (verde), con voz; después, a cámara lenta.
- `tira_…_arriba_ANTES_abajo_AHORA.jpg`: lo mismo, fotograma a fotograma, con la distancia a la palabra.
- `numeros_grandes_arriba_ANTES_abajo_AHORA.jpg` y `AHORA_tamano_real.jpg`.
- Clips sueltos, planes y lo que los rehace: `hacer_clips.sh`, `tira.py`, `casos.py`, `curva.js`.

## Cómo se deshace
- Para una cifra: `"llega": False`. Para un creador: `MOTION_CIFRA = "sale"` en su `ajustes.py`. Para todos: lo mismo en `estilos/motion.py`.
- Entero: `git checkout -- <los tres archivos>`. Si se quita, conviene dejar el último paso de la cuenta en `Motion.tsx`.

## Dudas y lo que falta
- **Un número tras una pausa puede salir antes de tiempo.** La voz no alinea las cifras: su tiempo es el final de la palabra anterior. Se arregla con `NUMEROS` en `proyecto.py` (`{"24": "veinticuatro"}`), o con `"llega_en"`.
- Si la primera palabra tras el corte es un número grande, llega unos 11 f tarde (antes, nunca llegaba a su número). Mejor empezar el bloque un poco antes.
- La unidad sigue saliendo 9 f después. En las refs casi siempre está ya puesta: queda «Por decidir».
- La cifra de las escenas `3d` sigue empezando a contar cuando llega la cámara, no acaba en su palabra. No era de esta mejora.
- No se ha probado en un render completo, ni el sonido de la caja registradora: su fotograma está comprobado en el plan, no en el audio.
