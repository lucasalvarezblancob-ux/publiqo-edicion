# Encargo: volver a ver UN vídeo de referencia, con todo el detalle

Eres montador de vídeo profesional. Este vídeo ya se estudió una vez, pero a 1 fotograma cada 2 s fuera de la intro. Ahora tienes
**todos los planos** y, a 1 fotograma, todos los textos y gráficos que se mueven. Hay que entender **por qué** el montador ha tomado
cada decisión, no solo cuánto mide. No juzgues la calidad de imagen.

## Qué tienes (carpeta del análisis)
- `repaso/planos_NN.jpg`: 3 fotogramas (10, 50, 90 %) de cada plano, con número, tiempo y duración. `repaso/planos.json`: duración,
  zoom medido (`escala`, `pct_s`, `tiron_1s`; fíate solo si `fiable` > 0,6 y no hay un gráfico moviéndose) y
  `mismo_encuadre_escala` (punch-in o punch-out por corte: 1,25 = se acerca un 25 %).
- `repaso/textos_NN.jpg` (entrada «E» y salida «S» de cada texto, a 1 fotograma; el +N es el fotograma) y `repaso/textos.json`
  (TODOS los textos: tamaño, sitio, cuándo entran y salen y cuánto tardan). `fijo: false` = está en la escena (un cartel), no en el montaje.
  El lector se equivoca con letras raras: manda lo que se ve.
- `repaso/trans_NN.jpg`: transiciones. En motion, `repaso/mov_NNN.jpg` (cada tramo en que se mueve un gráfico, a 1 fotograma) y
  `repaso/medio_NN.jpg` (todo a 2 por segundo).
- `repaso/musica.json` (género, ánimo, BPM: pista aproximada), `audio.json` (tramos, voz − música), `sfx.json` + `sfx_hoja_*.jpg`,
  `transcripcion.txt` y `.json` (cada palabra con su tiempo), `hojas/` (las de siempre), `repaso/resumen.json` (qué se ha quitado por repetido).
- La ficha vieja, y para lo que haga falta más grande: `refs/estudio/_analisis/scripts/tira.py tira|acabado VIDEO …` (salida a
  `<análisis>/detalle/`), `medir_zoom.py`, `fuente_rotulo.py`.

## Cómo se hace
1. Lee la transcripción de tu tramo y el estilo del grupo (`base/refs/dinamicos/estilos/<grupo>.md` o `base/refs/estudio/estilos/<grupo>.md`;
   en `dinamicos`, `base/refs/dinamicos/CONTEXTO.md`). Después la ficha vieja. Así sabes qué dice ya la skill.
2. Mira **todas** tus hojas. En cada plano pregúntate: ¿qué se está diciendo?, ¿qué enseña?, ¿por qué está aquí?, ¿qué pasaría sin él?
3. Lo que no se entienda en la hoja, sácalo más grande. Cada tipo de texto o animación distinto, al menos una vez a tamaño grande.

## Qué hay que sacar (claves de la ficha, todo con tiempos y números)
- `video` (id, título, canal, grupo, duración, hojas vistas) y `contexto`: de qué va, qué promete, a quién le habla, y cómo cada parte sirve a eso.
- `planos`: reparto por **función** (`habla`, `sitio`, `accion`, `reaccion`, `detalle_nombrado`, `dato`, `gracia`, `respiro`, `transicion`): nº, %
  del tiempo y duración mediana de cada una; qué palabra dispara el recurso y con cuántos fotogramas de adelanto; cómo se elige entre varias
  tomas de lo mismo (si se ve); cuántas veces repiten un plano y por qué.
- `planos_vacios`: **censo completo** de planos de suelo, pared, techo, pasillo, cielo, espaldas o sin sujeto: tiempo, duración, qué se dice
  encima y por qué se admite (o si es un fallo suyo). Si no hay ninguno, dilo: también es un dato. Es lo que más le preocupa a Lucas.
- `humor`: cada momento gracioso: qué pasa, cuánto se deja antes y después del remate, cómo se subraya (zoom, silencio, texto, repetición, sonido) y qué se
  deja aunque el plano sea feo.
- `letras`: por tipo: para qué, fuente (y parecidas libres), peso, mayúsculas, color, caja o sombra, alto en % del cuadro, sitio, entrada y salida
  (fotogramas, curva, qué cambia), adelanto o retraso frente a la palabra, cuánto dura, cuántas por minuto. **¿Va alguna detrás de la persona?**: cuándo,
  con qué plano, cuánto tapa, cuánto dura. Qué frases NO llevan texto.
- `zooms`: por tipo: escala, duración, curva, centro, qué lo dispara, cada cuánto, y cuándo se quedan quietos.
- `transiciones`: tipo, fotogramas, sonido, dónde sí y dónde corte seco.
- `musica`: por tramo: género, ánimo, energía, BPM, nivel frente a la voz; en qué momento entra, cambia y **calla**, y qué se consigue con eso. Efectos: solo los confirmados.
- `lo_que_no_hacemos`: [{que, donde, por_que_funciona, la_skill_hoy, esfuerzo}] — cosas de este vídeo que la skill no hace, no sabe o hace peor. **Obligatorio
  pensarlo a fondo**: Lucas ha pedido que lo que él no ha visto también salga. Compruébalo en la skill antes de decir que falta (busca en `base/` y en `plantilla/`).
- `confirma`, `corrige`, `nuevo`: frente a la ficha vieja y al estilo. En `corrige`, el valor de antes, el de ahora y dónde se ve.
- `reglas`: 5–12 reglas aplicables («cuando X, haz Y, con el número Z»), cada una con ≥ 2 ejemplos con tiempo. `dudas`.

**Solo en motion, además** (es donde más margen hay):
- `composicion`: por escena tipo: cuánto del lienzo se llena (% aproximado), dónde está el peso, márgenes, alineaciones, tamaño de lo principal y de lo
  secundario (% del alto; lo mínimo que usan), cuántos niveles de lectura, qué hay de fondo (rejilla, brillo, textura), qué hace que se vea «caro».
- `encadenado`: cómo se pasa de una pieza a otra sin que el lienzo se quede vacío: qué se solapa, qué permanece, cuántos fotogramas hay sin nada, qué se mueve
  mientras se habla, cómo entra y sale el presentador sin tapar nada.
- `catalogo`: cada tipo de pieza: [{nombre, para_que, linea_de_tiempo a 1 fotograma, curva, tamano_pct, colores, sonido, ejemplos, ya_existe_en_Motion_tsx: si/no/parecida, diferencia}].
- `frente_al_nuestro`: compara con nuestro `out/2026-12-09_reset-dopamina_v2.mp4` (saca fotogramas a `<análisis>/detalle/`; ya se ve lienzo casi vacío en 1:22 y 2:24,
  rótulos diminutos en 1:36 y un icono tapado en 0:42): qué hace este vídeo en la misma situación. Concreto y medible.

## Partes
Si el vídeo va por partes, en la tuya guarda en `parte_NN.json` las mismas claves, solo de tu tramo, con números que se puedan sumar (nº de planos,
segundos) y no solo porcentajes. Quien haga la última lee todas y escribe la ficha final: suma, no hace medias de medias, y quita lo repetido.
