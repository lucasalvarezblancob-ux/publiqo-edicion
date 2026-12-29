# Aviso de lienzo casi vacío: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está puesto y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_aviso-lienzo-vacio.md`. Motion está aislado: no va a la base ni lleva id G. **No cambia cómo sale ningún vídeo**: solo avisa.

**Sustituye a B10 de `para_redactar/sintesis_motion.md`**, que se escribió antes de aplicar la mejora. Cambian tres cosas:
- son dos comprobaciones, no una: la del plan sale sola en `paso3_plan.py`; la de los gráficos pintados se pide con `ver.py --lienzo`;
- el medidor avisa a partir de 1,5 s, no de 1 s;
- hay una forma de callarlo: `"vacio_ok": True` en el bloque.

Todo es de `base/refs/estudio/estilos/motion.md`. Los números están en `motion_plan.py` → `LIENZO`.

## 1. § 8, «Comprobar antes de renderizar»

- **Hoy dice**: «- Los sonidos, en `trabajo/fx.wav`: cada uno en su fotograma.»
- **Qué se ve ahora**: tiempo con menos del 10 % de las casillas ocupadas (16 × 9, diferencia de luz > 40 a 320 × 180).
  - En 8 refs de 3 canales, del 0,2 al 2,7 % del vídeo (`NOTAS_motion.md` § 3). En `reset-dopamina` v2, el 7,7 %, vuelto a medir a 1 fotograma, y nada lo decía.
  - Los tramos de más de 1 s de `reset-dopamina` v2: 0:57,7 (70 f), 1:22,5 (72 f), 1:50,9 (73 f), 2:17,4 (31 y 56 f) y 2:48,1 (89 f). En 2:24,0, 1,5 s con solo un título.
  - Fallos de las refs, como los que caza el aviso: `eqPQc0Y5HKE` 15:56,63 (386 f al 5 %) y `2drvLH-3o0Q` 20:57,48 (26 f sin nada al lado de su tarjeta).
  - Por qué 1,5 s y no 1: `Xibz3kAQ_Zo` 6:32,93 deja un icono solo en el centro 1,3 s (40 f al 5 %) y se ve bien. Los nuestros que se ven vacíos duran de 1,9 s en adelante.
- **Regla propuesta** (sustituye a la cita):

  «- Los sonidos, en `trabajo/fx.wav`: cada uno en su fotograma.
  - **Que ningún lienzo se quede casi vacío.** `paso3_plan.py` dice `AVISO LIENZO` si un bloque pasa más de 1 s con solo un título, más de 6 s sin nada nuevo, o se queda sin nada: entre dos
    piezas, o más de 10 fotogramas al entrar o al salir. Después, `ver.py --lienzo` (≈1 min, sin renderizar) pinta los gráficos en pequeño y avisa de lo que está puesto pero es pequeño: menos del 10 %
    del lienzo ocupado durante más de 1,5 s. Se arregla, en este orden: agrandar lo que hay, adelantar lo que viene, empezar el bloque más tarde (él sigue a pantalla completa) o
    acortarlo. Si es a propósito, `"vacio_ok": True` en el bloque.»
- **Qué código la aplica**: `motion_plan.py` → `LIENZO`, `zonas_lienzo`, `lienzo_vacio` (lo llama `paso3_plan.py` al final); `ver.py --lienzo [desde hasta]`.

## 2. § 8, punto 4 del guion gráfico

- **Hoy dice**: «Lo que se va antes de que entre lo siguiente sale con blur-fade; dentro de un bloque, las piezas se suceden en la misma zona o se reparten (`zona` a mano).»
- **Qué se ve ahora**: en `reset-dopamina` 2:31,3 las preguntas se van 4 fotogramas antes de que entre la lista y el lienzo parpadea a negro. En 9 de 21 refs, dentro de una idea no se vacía (`sintesis_motion.md`, línea 111).
- **Regla propuesta**: si se aplica el texto de `sintesis_motion.md` para este punto, añadirle solo esta frase: «Una pieza dura **hasta el fotograma en que entra la siguiente**: ni un hueco a propósito (`AVISO LIENZO`).»
- **Qué código la aplica**: `motion_plan.py` → `lienzo_vacio`.

## Para saber (no lleva regla)

- `Graficos.tsx` (base): dos piezas del mismo tipo que entran en el mismo fotograma ya no comparten identificador; antes, una se quedaba pintada al irse. Es un fallo arreglado: no cambia ningún vídeo hecho y no lleva id G.
- Por decidir: nada. Lo que se haga con cada aviso lo decide quien edita.
