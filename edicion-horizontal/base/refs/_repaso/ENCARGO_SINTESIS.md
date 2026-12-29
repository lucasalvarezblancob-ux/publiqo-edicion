# Encargo: sacar las conclusiones de un grupo y mejorar su estilo

Lee **todas** las fichas nuevas del grupo (`fichas/<grupo>/*.json`), el estilo actual (`.md` y `.py`; en `dinamicos`, `CONTEXTO.md`), `base/CAMBIOS_GLOBALES.md`, y de
`base/preferencias.md` lo que toque. Un vídeo apartado o visto a medias pesa menos: dilo.

1. **`_repaso/NOTAS_<grupo>.md`**: qué tienen en común (con cuántos vídeos y de cuántos canales), en qué se diferencian y por qué, y una tabla «qué decía la
   skill → qué se ve ahora → dónde». Apartados fijos: función de los planos, planos vacíos, humor, letras (y detrás de la persona), zooms, transiciones, música, lo que no hacemos.
2. **Texto para el Mac: `_repaso/para_redactar/sintesis_<grupo>.md`** (formato de `NORMAS.md`) con los cambios de `<estilo>.md` (en `dinamicos`, `CONTEXTO.md`): solo lo que cambie, con
   números. En un `<estilo>.md` va solo lo que difiere de `CONTEXTO.md`. El `<estilo>.py` sí lo cambias tú. Lo que se corrige **se sustituye**, no se acumula. Nada que Lucas haya aprobado o corregido a mano se toca: sus frases entre comillas mandan sobre cualquier referencia. El `.md` no debe crecer más de un 15 % (en **documental**, sí: es una primera versión; propón el texto entero, ordenado por cómo se monta, y quita lo que no se sostenga).
   Un valor del `.py` solo cambia si la medida nueva es más fiable que la vieja, y explicas el efecto que tendrá.
3. **`_repaso/mejoras_<grupo>.json`**: lista [{id (corto, sin espacios), titulo, que, por_que, refs (≥ 3 vídeos de ≥ 2 canales con tiempo, o la frase de Lucas), archivos,
   alcance (estilo | global), riesgo, prueba (qué antes/después lo demuestra), aplicar (true/false), motivo_si_no}], de más a menos valor.
   `aplicar: true` solo si cumple los cuatro filtros de `ENCARGO_MEJORA.md` y se puede probar aquí. Como mucho 8 con `true` (3–5 buenas valen más). Lo dudoso o de gusto,
   `false`: lo decidirá Lucas. En motion, empieza por lienzo vacío, tamaños y piezas tapadas. En documental, por la historia, el orden de los planos dentro de cada secuencia, el sonido de los planos y cómo se anima lo quieto. Si no hay nada que aplicar, lista vacía: no se inventa trabajo.
