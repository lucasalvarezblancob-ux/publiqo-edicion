# Síntesis de documental: texto entero para `documental.md` (2026-12-24)

Para quien redacta en el Mac. Documental está aislado: nada va a la base ni lleva id G. De dónde sale cada cosa: `_repaso/NOTAS_documental.md`
(13 fichas, 9 canales). «Refs» son esas 13; los ids van por sus cuatro primeras letras, como allí.

- **Parte A**: el archivo entero, para poner **en lugar** del de hoy. Vale ya: no depende de ningún código nuevo. Está ordenado por cómo se monta, así que
  cambian los números de apartado. Pasa de 18.010 a 23.307 bytes (+29 %; el encargo lo permite por ser la primera versión).
- **Parte B**: cuatro sustituciones **sobre el texto nuevo**, una por mejora de `mejoras_documental.json`. Pasa cada una solo cuando su resultado esté en
  `_repaso/resultados/` como aplicada; si se descarta, se queda lo de la parte A.
- **Parte C**: otros archivos que citan este estilo.
- **Parte D**: qué ha cambiado y por qué, apartado por apartado, con lo que decía al pie de la letra.
- **Parte E**: por decidir por Lucas. No se pasa como regla.

Todas las frases de Lucas del archivo de hoy están en el nuevo, literales (comprobado). `documental.py` ya está al día (solo comentarios; ningún valor cambia) y cita los
apartados **nuevos**: hasta que se pase la parte A, sus «§» no casan.

## Parte A. `base/refs/estudio/estilos/documental.md`, entero

````markdown
# Estilo DOCUMENTAL (estudio): una persona hablando a cámara + mucho plano de recurso

Capa opcional, **aislada de la base**: solo se aplica si `out/<slug>/proyecto.py` lleva `ESTILO = "documental"` (o el
`perfil.md` del creador dice `Estilo por defecto: documental`). No cambia nada de `../../dinamicos/CONTEXTO.md`, ni de
`preferencias.md`, ni de otros vídeos (Lucas, 2026-12-01: «esto no tiene que afectar a la skill global… es un estilo de
edición muy, muy diferente a todo lo demás»). Los números del motor van en `documental.py` (al lado).

**Qué es**: documental o divulgativo: una persona quieta a cámara y mucho plano de recurso (stock y archivo propio).
**Estado**: analizado (13 refs, 2026-12-02 y 2026-12-24; con `documental.py`). Sin usar todavía en un vídeo de verdad: lo que
no funcione al montar el primero se corrige aquí.

El creador está **quieto, sentado en un sitio, hablando a cámara**, y encima va **muchísimo plano de recurso**: su propio
material de archivo y stock (Adobe Stock y Shutterstock si los tiene; si no, bancos gratis). Lucas: «de vez en cuando
tendrá que salir» (el creador) y «que los planos que se ponen a poder ser siempre sean vídeos, no fotos».

Sale de 13 vídeos de 9 canales, vistos plano a plano dos veces: AntsCanada ×2, Dr. Plants, Casual Geographic ×4, Bizarre
Beasts, Ze Frank (True Facts), Moth Light Media, BeyondTheBlue, BBC Earth y Free Documentary. Hallazgos cruzados en
`../NOTAS_documental.md` y, los de la segunda pasada, en `../../_repaso/NOTAS_documental.md` (manda si no coinciden). **Ninguno
tiene a alguien sentado a cámara todo el rato** y 8 son solo voz: lo de abajo adapta lo medido a ese caso. Donde pone «a
decidir», se pregunta al creador la primera vez y se apunta en su `preferencias.md`.

Va en el orden en que se monta: historia → buscar → quién sale → orden de los planos → cuándo entran → ritmo → acabado.

## 1. Primero, la historia

**Hay dos maneras de contar**, y de cuál se elige salen casi todas las cifras:

| | **Clase** (Casual Geographic, Ze Frank, Moth Light, Bizarre Beasts, BeyondTheBlue) | **Escena** (BBC, Free Documentary, AntsCanada, Dr. Plants) |
|---|---|---|
| Quién manda | la voz no para; la imagen es la prueba | la imagen; la voz le pone el pie |
| Ratos sin voz | casi ninguno | 17–68 % del vídeo |
| El plano corta con | la frase (62–80 % de los cortes) | lo que pasa dentro (8–26 % con la frase) |

**La nuestra es la clase, con una a tres escenas dentro**: ratos de 6–14 s en que la voz calla y se ve pasar algo (Casual
Geographic lo hace en 3 de 4 vídeos). Van como pieza `V(…)` del EDL, con su sonido (§ 8), donde más tensión hay.

**La ficha del vídeo**, antes de buscar nada (`trabajo/ficha_documental.md`; Lucas, 2026-12-03: «que se entienda todo el
contexto del vídeo para buscar los mejores vídeos y ponerlos en el momento concreto»). Se lee la transcripción montada ENTERA
y se escribe, corto:
- **De qué va y qué defiende**: el tema y la tesis o el giro, en dos líneas.
- **Dónde y cuándo**: el lugar (país, hábitat, interior o exterior) y la época de lo que se cuenta.
- **Lo que se nombra, en su forma exacta**: cada especie con su nombre científico, cada sitio, objeto o persona tal cual (la
  hormiga cortadora *Atta*, no «hormigas»). Es lo que se busca en los bancos; lo parecido no vale.
- **El tono de cada bloque**: serio, de asombro, de broma, triste. Decide el plano (uno de broma admite stock fuera de
  contexto; uno serio, nunca), el ritmo (§ 6) y la música (§ 9).
- **Lo que NO puede salir**: otra especie parecida, otro continente, otra época, algo que contradiga la tesis.
- **Las deudas**: qué se enseña o se promete pronto y en qué minuto se paga. Al menos una que abra en el primer minuto y se
  pague pasada la mitad (9 de 13 refs). Si se abre en el arranque, se puede pagar con el mismo plano, más largo o ya entero.
- **Las historias pequeñas**, cada una con sus cinco pasos: quién es y qué quiere → qué se lo impide → lo intenta y falla → se
  decide (aquí calla la voz, en una toma larga) → lo que costó, o un «pero…». Sin fallo no hay historia, hay un dato.
- **El «sí, pero…»**: la pega que va a pensar quien mira, dicha antes de que la piense.
- **Los ratos sin voz** (qué se ve en cada uno), **el último plano y la última frase**.

Todo sale de lo que el creador ha dicho: no se inventa nada. Si falta algo importante (no hay final, la deuda no se paga), se
le dice antes de montar, por si lo puede grabar.

**La estructura**:
1. **Arranque de 16–75 s**: lo mejor del vídeo y la pregunta, el avance del final o una historia corta. Más rápido que el
   cuerpo (×1,3–3,5 en 7 de 13), o lento si el plano ya sorprende solo.
2. **Título**: tarjeta corta de 3–6 s, o nada.
3. **Cuerpo en bloques**, de menos a más. Cada uno acaba en una pregunta o un «pero…» que abre el siguiente. El cambio se nota
   por la música (§ 9); la tarjeta negra de 1,5–3 s, solo para el salto grande (10 de 13 no llevan ninguna).
4. **Patrocinio** (si lo hay): 60–90 s hacia el 25–30 % del vídeo, a cámara. Entra por algo que se acaba de contar y deja una
   pregunta abierta para después.
5. **Cierre en círculo** (9 de 13): se vuelve al plano o a la frase del principio, con algo cambiado. Si se pide algo al que
   mira, **antes** del último regalo (una imagen, un dato), no después. La última frase, sola, sobre el plano más quieto.

## 2. Buscar el recurso

**De dónde sale, por orden:**
1. **El material del propio creador** (`personal/<creador>/recursos/`, `INDICE.md`): primero, siempre.
2. **Adobe Stock, si tiene la sesión iniciada en su Chrome** (Lucas, 2026-12-03: «Adobe primero, Shutterstock segundo y luego
   las otras… si tiene logueado Adobe, que mire Adobe; si tiene logueado Shutterstock, etc.»).
3. **Shutterstock, si tiene la sesión iniciada** (Lucas, 2026-12-01).
   Los dos con Claude in Chrome, como dice `base/recursos.md` § 5 bis: la prueba de qué bancos tienen sesión
   (`personal/bancos.md`), los pasos aprendidos y la ficha de cada clip. Solo se mira el banco con sesión iniciada; si no la
   hay, se salta al siguiente (Claude nunca inicia sesión). Si tiene los dos, se busca en los dos y se elige el mejor plano; a
   igual encaje, Adobe. Cada descarga se confirma antes con quien edita (licencias, créditos): nunca comprar créditos, cambiar
   de plan ni aceptar condiciones nuevas.
4. **Bancos gratis**, en este orden (uso comercial, sin obligación de citar): **Pexels → Pixabay → Coverr → Mixkit** (solo
   clips con su licencia libre; los de «Restricted License» no) **→ Unsplash** (casi todo fotos: última opción, y solo si no
   hay vídeo). **Fuera**: Videezy, Vecteezy y Vidsplay (obligan a citar) y Videvo salvo clip a clip con licencia libre.
5. Archivo con crédito (instituciones, artículos científicos, clips de YouTube) solo si quien edita lo trae o lo pide: crédito
   pequeño, siempre en el mismo sitio («Fuente | YouTube», «Apellido et al.»).

Todo clip bajado lleva su ficha en el `INDICE.md` del creador (banco, id, licencia, tramos útiles). El color del stock **no se
iguala** (8 de 13 no lo hacen); solo si el creador tiene un look propio (`LOOK`).

**Búsqueda exhaustiva** (Lucas, 2026-12-03: «la búsqueda de vídeos de stock y recursos tiene que ser exhaustiva, no vale con lo
primero que encuentres; también míralos y analízalos para tener un contexto del vídeo y que encaje mejor»):
- **Primero, el mapa de temas**: todo lo que se nombra y cuántas veces vuelve cada tema (la hormiga reina sale en 6 frases →
  hacen falta 6 planos distintos de reinas). Va en `trabajo/stock_candidatos.md`.
- En **todas** las fuentes de arriba que apliquen, no solo hasta la primera que dé algo.
- **Varias búsquedas por tema**: en inglés (los bancos indexan en inglés) y en el idioma del vídeo; nombre común y científico;
  la acción concreta («ant carrying leaf», no solo «ant»); y sinónimos. Se pasa de la primera página.
- **Un juego de planos, no un plano** (§ 4): el sitio, el animal entero, un detalle, alguien que mira y el gesto o el fallo.
- **5–8 candidatos por hueco** cuando los haya, de bancos distintos; en los temas que se repiten, tantos como veces salen más
  2–3 de reserva. **Un tercio de lo mejor se guarda para el último tercio**: ahí es donde a las refs se les acaba el material.

**Mirarlos antes de elegir** (nunca por la miniatura ni por el título):
- De cada candidato se mira la previa entera y se saca una **hoja de fotogramas** (`hoja_contactos.sh`): qué pasa en cada
  segundo, tamaño del sujeto, movimiento de cámara, luz, color, época, resolución y proporción, marcas de agua, y si algo
  contradice lo que se dice.
- Se elige por **encaje con la frase**, por los planos de antes y de después, y por lo que ya se ha enseñado. Entre dos tomas
  gana **la que tiene un gesto dentro**, no la más bonita. El tramo sale de la hoja: empieza con el animal ya en cuadro y acaba
  antes de que se vaya.
- Las previas van a `trabajo/stock_previas/` en la calidad más baja que se pueda y **se borran al acabar el vídeo**. Lo de
  Adobe Stock y Shutterstock se descarga con la confirmación de siempre; su previa con marca de agua sirve para analizar, nunca
  para montar.
- `trabajo/stock_candidatos.md`, por hueco: minuto y frase, cada candidato (banco, id, enlace, qué se ve, tramo útil, por qué sí
  o por qué no) y el elegido.

**Cada clip, una sola vez en el vídeo** (Lucas, 2026-12-03: «a poder ser, que no se repitan vídeos de stock o planos durante el
vídeo: es mejor que haya variedad»). Tampoco otro tramo del mismo clip: si un tema vuelve, **otro clip**. Solo se repite si de
verdad no hay más, buscado en todas las fuentes y apuntado; entonces va en `REPETIR_CLIP_OK = [("clip", "por qué")]` en
`plan.py`, con otro tramo y si se puede otro encuadre, y se dice al entregar. Lo comprueba `paso3_plan.py` (`UN_CLIP_UNA_VEZ`: se
para con `MISMO CLIP`), pero **solo en los `BROLL`**: si un clip de archivo va como pieza `V(…)`, se vigila a mano. El arranque
puede repetir planos del cuerpo (sale de él), pero no repetirse a sí mismo. Quien presenta no cuenta: es el plano principal.

**Vídeo antes que foto.** Foto solo si no hay ningún vídeo de lo que se nombra, y como mucho ≈ 10 % del recurso.

**Si no existe la imagen de lo que se cuenta** (un caso, un ataque, algo extinguido; pasa en 10 de 13), por este orden:
1. **El sitio, la noche, el río o el animal quieto**, sin hacer creer que es el hecho.
2. **La fuente**: el artículo o el titular, con la frase subrayada.
3. **Un dibujo propio** entre dos planos reales, si es un mecanismo o una medida.
4. **Quien presenta lo cuenta a cámara**, 10–20 s.
Nunca otra especie, otro sitio ni otro suceso haciéndose pasar por el de verdad.

Al entregar, una línea: cuántos temas, cuántos candidatos mirados, de qué bancos y si se repitió algo (y por qué).

## 3. Quien presenta

**Por defecto, A.** B si el creador lo pide o graba con croma o fondo liso.

| | **A · a pantalla completa de vez en cuando** (Bizarre Beasts) | **B · recortado sobre el recurso** (Casual Geographic ×4) |
|---|---|---|
| Cuánto se le ve | 10–20 % del vídeo (ref. 14,5 %) | 26–35 % |
| Cada aparición | 5–12 s, mediana ≈ 9 s | mediana 4–6 s |
| Cada cuánto vuelve | cada 40–60 s (ref. 58 s) | cada 14–18 s |
| Encuadre | plano medio centrado, una cámara fija | abajo, **en el lado que deja libre el sujeto** (izquierda, 67–77 %), mirando al centro; el tamaño cambia con el plano |
| Zoom | ninguno; ×1,25 en seco **solo en la frase del giro** (2 en 15 min) | ninguno; cambia de lado sin corte al empezar otra idea |

- **Sale para**: la tesis, el giro, el desmentido, la pregunta que abre un bloque, la opinión en primera persona, los remates y
  **lo que no se puede enseñar**. El patrocinio, a cámara.
- **No sale para**: datos con nombre propio, presentar una especie o un lugar, cifras. Ahí va el recurso. Tampoco en el último
  plano: el vídeo acaba en el tema (las 5 refs con alguien a cámara).
- Entra con la primera palabra de una frase o con el plano ya empezado, y **se va con un corte**. Nunca a mitad de palabra.
- Sin jump cuts ni cambios de escala mientras habla (`ESCALAS = [1.0]`): el ritmo lo pone el recurso. Si la toma tiene un
  fallo, se tapa con recurso en vez de cortar a la vista. **Ojo**: si un capítulo empieza con su cara, el motor abre con un zoom
  hacia fuera de 0,5 s; hoy se evita empezando el bloque con un recurso.
- B sin croma: se recorta con `herramientas/recortar_persona.py` y se compone en Remotion. Probarlo primero en 10 s (banco de
  pruebas) y mirar el borde del pelo; si se ve mal, modelo A.

## 4. El orden de los planos dentro de una secuencia

Cada plano se elige por su frase **y por el de antes y el de después**. Antes de colocarlos, cada bloque se lee como una
secuencia y se elige qué pregunta contesta. Los ocho órdenes que se repiten en las refs:

| Para | Orden |
|---|---|
| Presentar | sitio → animal → detalle → prueba → vuelta al sitio |
| Explicar cómo funciona algo | esquema → la cosa de verdad → la escena entera |
| Dar intención | quien mira → lo que ve |
| Peligro | uno y otro alternados, cada vez más cortos (1,8 → 0,6 s); el golpe, abierto y largo |
| Que importe | lo intenta → falla → lo intenta → sale |
| Expectación | a trozos, y entero solo al final |
| Que se vea un cambio | el mismo encuadre antes y después, sin decirlo |
| Cerrar | de uno a muchos, o de muchos a ninguno |

- **Dos planos seguidos cambian de tamaño o de sitio** (general → detalle). Dos medios seguidos de lo mismo se notan.
- **La dirección se mantiene**: si corre hacia la derecha, en el siguiente también.
- **La forma ayuda a pasar**: de la espada del pez a la espada del cráneo.
- **El nombre raro va al final**, cuando ya se ha entendido qué es.
- Con una sola toma buena, se parte en dos tamaños y **el corte cae en la palabra** que lo pide.

## 5. Cuándo entra cada plano (la regla más estable de las 13)

- **El plano de lo que se nombra entra ANTES de la palabra, siempre** (79–94 % de las medidas), y **el corte cae al inicio de la
  frase** que la contiene (62–80 % con voz seguida). Si la frase es larga y nombra dos cosas, el segundo corte va en el artículo
  de la segunda («el…», «la…»), ~0,15 s antes del nombre.
- **Dos relojes**: el plano entra con la frase; la flecha, el rótulo o la pieza que sale encima, con su palabra (±0,3 s).
- **En una lista, un plano por nombre**, cortando 4–20 fotogramas antes de cada uno.
- **Encaje literal** con lo que dice en el 70–90 % de los planos: la especie, el sitio, el objeto exactos. El resto, ambiente del
  mismo tema; nunca algo que contradiga lo que se dice.
- Cuando en el plano pasa algo (el animal salta, algo se rompe), la **imagen va primero y la voz reacciona 0,2–0,8 s después**.
- **Tarde, solo a propósito**: una revelación se dice y luego se ve.
- **Lo comprueba `paso3_plan.py`** (`AVISO_ENTRADA`): avisa de cada recurso que entra a mitad de frase o demasiado pronto y da el
  % al inicio de frase (con voz seguida, 62–80 % en las refs). Es aviso, no para.

## 6. Ritmo: lo pone la frase

**De media, 12–16 planos por minuto y 2,9–4 s por plano** (Casual Geographic, AntsCanada, BBC, Free Documentary). Más rápido
(1,6–2,1 s: Dr. Plants, BeyondTheBlue) o más lento (6,5–7,7 s: Ze Frank, Moth Light, Bizarre Beasts), a decidir con el creador. Pero
dentro del vídeo cambia con lo que hace la voz:

| La voz | Planos por minuto | Cada plano |
|---|---|---|
| Enumera | 19–32 | 0,7–2 s, uno por cosa |
| Explica | 11–16 | 3–4,5 s |
| Cuenta un caso o algo grave | 8–11 | 5–12 s |
| Habla de una muerte o una pérdida | 5–6 | 6–12 s |
| Calla, y hay pelea o caza | hasta 62 | 0,3–2 s |

- **Largo, corto, largo**: se presenta con calma, se acelera hacia el golpe y **el momento fuerte se queda en una toma larga**.
  Se acelera lo de antes, no lo que importa.
- **Más de 10 s, solo si pasa algo dentro**: el animal hace algo entero, alguien recorre un sitio, un dibujo cambia, o es el
  plano del desenlace.
- El remate de un chiste va **sobre un plano sostenido**: el corte llega con la frase siguiente.
- **Un recurso de 3,2 s o más, el motor lo parte solo** (×1,0 → ×1,25) y aquí no se quiere (en 11 de 13 refs, 8 cortes así o
  menos en todo el vídeo). Se le pone zoom 1: `(ancla, clip, segundo, duración, (1.0, 1920, 1080))`.

## 7. Fotos y planos quietos

- La foto va **quieta** si es la prueba, el remate o si algo se mueve encima (una flecha, quien presenta). El motor aún no sabe
  mover un recurso despacio sin que tiemble.
- Una foto no entra como recurso: se pasa antes a clip (`ffmpeg -loop 1 -i foto.jpg -t 8 …`).
- **Clips verticales o 4:3** (móvil, redes, archivo): enteros, con los lados desenfocados del propio clip (Casual Geographic, en
  los cuatro). El motor los recorta al centro, así que se hace antes una copia `_h`:
  `ffmpeg -i in.mp4 -filter_complex "[0:v]scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,gblur=60,eq=brightness=-0.08[f];[0:v]scale=-2:2160[c];[f][c]overlay=(W-w)/2:0,format=yuv420p" -c:v libx264 -crf 16 -c:a copy in_h.mp4`
- **Un dibujo propio** se monta con la frase: primero el escenario vacío, después una pieza por palabra, y al final 1,5 s quieto
  para leerlo.
- A un vídeo con cámara o animal en movimiento no se le añade zoom nunca.

## 8. Sonido: el de lo que se ve, sí; el de montaje, no

- **Efectos de montaje** (whoosh, pop, golpe en el corte): ninguno en cortes, zooms ni rótulos (`SFX` vacío en `documental.py`). Si
  el creador tiene uno suyo, siempre el mismo y para una sola cosa.
- **Lo que se ve, se oye**: el agua, el mordisco, las aves (8 de 13 refs). Entra y sale **con el corte**. Un recurso puesto encima
  de la voz sale mudo, así que lo que merezca oírse va en un rato sin voz: pieza `V(…)` con su sonido, 8–10 dB por debajo de la voz.
- **Si ese sonido es bueno, se queda solo**: ahí no se pone ventana de música, y con `vol` ≥ 0,5 el motor no lo cuenta como hueco
  (Lucas, en los vlogs: «huecos con el sonido del lugar»). Si es viento o ruido, música y el clip mudo.
- Un golpe de susto, como mucho, tras 2 s de silencio.

## 9. Música: más baja, y saber dónde se quita

- **≈ 13 dB bajo la voz**, en `documental.py`. Al callar la voz sube sola hasta su altura (`SINVOZ`).
- **Se quita 1–3 s antes** de la pregunta, del desmentido, del giro o del remate, y vuelve con la frase siguiente (6 de 9
  canales): `HUECOS_MUSICA = [(ancla, segundos)]`.
- **Fuera entera en lo delicado** (una muerte, un caso real) y bajo la última frase.
- **De 1 a 4 s sin música y una pista nueva = capítulo**, con voz encima: un plano sin voz lleva música o su propio sonido.
- Cambia por bloque o por tono, no cada pocos segundos. Biblioteca del creador (Shutterstock primero); ambiental, orquestal suave
  o electrónica tranquila; nada de trap ni canciones con letra bajo la voz.
- Mezcla final a −14 LUFS como siempre.

## 10. Transiciones

- **Corte seco** en casi todos los cambios (84–99 % en 12 de 13). Nada de whooshes, zooms de transición ni deslizamientos entre planos.
- Las pocas que haya, **cada una con un solo significado en todo el vídeo**: el negro, que pasa el tiempo o cambia el tono; el
  negro con 0,5–3 s de silencio, el golpe antes de una revelación; una señal propia, que empieza otra historia, si el creador
  la tiene.
- Mapas: el mapa de satélite animado de la skill vale (Free Documentary usa 5, de 6–12 s, con el país resaltado).

## 11. Textos: pocos, solo lo que no se ve

- 0–2,8 por minuto en las refs; aquí, **0,5–2**. Se rotulan **nombres** (especie, lugar, término técnico) una vez, abajo a la
  izquierda, a 0,03–0,06 del alto. El término que sostiene la explicación, más grande y centrado.
- **La cifra solo se escribe si es el argumento o se compara con otra**; las dos, con el mismo formato y en el mismo sitio.
- **Sin subtítulos palabra a palabra** (0 de 13), salvo que el creador los tenga en su `preferencias.md`. Tampoco texto detrás de
  la persona (0 de 13) ni contador «1/7».
- Entran en su palabra o hasta 1 s después, y se quedan 3–4,4 s; pueden cruzar el corte si el plano siguiente enseña lo mismo.
- Letra sans geométrica o grotesca en negrita (la del creador), sin caja.

## 12. Humor

La voz cuenta el chiste y **la imagen sigue seria** (12 de 13; de 0,2 a 2 por minuto). Cuatro maneras, todas sin zoom ni golpe:
el animal contesta (el gesto cae en la palabra, o la voz lo comenta 0,2–0,8 s después) · se quita la música 1–2 s en el remate ·
el chiste va escrito, pequeño y mudo, mientras la voz sigue a lo suyo · una pausa de 0,5–1,6 s antes de la palabra que lo cambia
todo. **Nunca en lo duro.**

## 13. Planos que sobran

- Un plano sin sujeto (cielo, agua, hierba, noche) vale si contesta a una de estas: ¿dónde estamos?, ¿quién viene? (llega en
  menos de 2,4 s), ¿quién se acaba de ir? (menos de 1,7 s), ¿qué está cambiando?, ¿la frase habla de esa ausencia? Si no, fuera.
- Y con algo que se mueva; nunca más de 10 s sin ver al protagonista ni dos seguidos.
- Lo que falla de verdad es el recorte: el clip empieza antes de que llegue el animal o sigue cuando ya se ha ido.
- Paredes, techos y pasillos, ninguno (0 en las 13).

## Qué NO se hereda de la base dinámica

- Los cambios de escala cada 2,5–4,5 s y los golpes de zoom sobre quien habla (aquí, `ESCALAS = [1.0]`; `Z_FUERTE` ×1,25 solo en
  el giro), y el corte de escala a la mitad de un recurso largo.
- Jump cuts a la vista mientras habla.
- Efectos de sonido en textos, zooms y cortes.
- Música continua bajo todo el vídeo.
- Rótulos de cifras y subtítulos palabra a palabra.
- La intro con tráiler y título largo de los vlogs: aquí es arranque + tarjeta corta.

La marca, los recursos y las reglas del creador siguen mandando sobre este estilo (`personal/<creador>/`).

## Para el registro visual de los brutos

El bruto es casi todo una toma larga a cámara. Lo útil: dónde **no** habla a cámara (lee, duda, repite: se tapa con recurso),
dónde se ríe o hace un gesto que vale para un remate (ahí sale él), y la lista de **todo lo que nombra** con su minuto, para
buscar el recurso exacto de cada cosa (§ 2). Del archivo del creador: qué clips traen sonido limpio de lo que se ve (§ 8).

## Aviso para analizar más referencias de este tipo

El `cortes.json` precalculado se queda corto en documentales (agua oscura, clips dentro de marcos, planos del mismo color):
faltaban 30–140 cortes por vídeo. Recontar con umbral 3–5 y comprobar mirando.

## Por decidir con el primer creador que lo use

1. Modelo A o B (§ 3).
2. Ritmo medio, rápido o lento (§ 6).
3. Si la música va tan baja (−13 dB) o como en sus vlogs.
4. Si tiene cuenta de Adobe Stock o Shutterstock y qué cubre (§ 2; lo dice `personal/bancos.md`).
5. Si tiene una señal propia para cambiar de historia (§ 10).
Claude no oye: los géneros de la música de las refs están sin confirmar.
````

## Parte B. Cuando se aplique cada mejora

### B1. § 8

*Solo si la mejora `recurso-suena` está aplicada.*

- **La parte A dice**: «Un recurso puesto encima de la voz sale mudo, así que lo que merezca oírse va en un rato sin voz: pieza `V(…)` con su sonido, 8–10 dB por debajo de la voz.»
- **Qué se ve**: En 8 de 13 (6 canales) se oye lo que se ve; con la voz encima, `5JCO` 9:25,2 y 8:16 (≈12–13 dB por debajo). Las demás: `M3oT` 1:57,6 · `7tZR` 1:57,72 · `vZnM` 6:29,24 · `wPWi` 6:23,96 · `_wBl` 2:01,97 (probable).
- **Regla propuesta** (sustituye a la cita): «En un rato sin voz, pieza `V(…)` con su sonido, 8–10 dB por debajo de la voz. Encima de la voz, `SUENA = [(ancla, dB)]` en `plan.py`, ≈ 12 dB por debajo: solo los recursos que lo merezcan, y nunca un clip en el que hable alguien.»
- **Qué código la aplica**: `paso3_plan.py` y `paso5_audio.py`; sin `SUENA`, como ahora.

### B2. § 6, último punto

*Solo si la mejora `sin-zoom-automatico` está aplicada.*

- **La parte A dice**: «- **Un recurso de 3,2 s o más, el motor lo parte solo** (×1,0 → ×1,25) y aquí no se quiere (en 11 de 13 refs, 8 cortes así o menos en todo el vídeo). Se le pone zoom 1: `(ancla, clip, segundo, duración, (1.0, 1920, 1080))`.»
- **Qué se ve**: BBC, 0 en 538 planos; Ze Frank, Moth Light y Bizarre Beasts, 0; Free Documentary, 8 en 784; BeyondTheBlue, 3 en 486; Dr. Plants, 3 en 409. AntsCanada, 81 y 25, siempre en la palabra.
- **Regla propuesta** (sustituye a la cita): «- **Un recurso no se parte solo** (`RECURSO_PARTE = 0` en `documental.py`; en 11 de 13 refs, 8 cortes así o menos en todo el vídeo). Si la frase pide acercarse, `(None, cx, cy)` lo cierra a ×1,25 sobre el sujeto a mitad del plano.»
- **Qué código la aplica**: `RECURSO_PARTE`: antes 3.2 (sigue en los demás estilos), aquí 0.

### B3. § 3

*Solo si la mejora `sin-zoom-automatico` está aplicada.*

- **La parte A dice**: «**Ojo**: si un capítulo empieza con su cara, el motor abre con un zoom hacia fuera de 0,5 s; hoy se evita empezando el bloque con un recurso.»
- **Qué se ve**: `uWal`, el único con alguien a pantalla completa: 13 apariciones y ningún zoom fuera de los dos giros.
- **Regla propuesta** (sustituye a la cita): «Tampoco al abrir capítulo (`ABRE_SECCION = 1.0`).»
- **Qué código la aplica**: `ABRE_SECCION`: antes 1.4 (sigue en los demás estilos), aquí 1.0.

### B4. § 7, primer punto

*Solo si la mejora `recurso-deriva` está aplicada.*

- **La parte A dice**: «- La foto va **quieta** si es la prueba, el remate o si algo se mueve encima (una flecha, quien presenta). El motor aún no sabe mover un recurso despacio sin que tiemble.»
- **Qué se ve**: Medido en `5JCO` (73 fotos, ×1,059 de mediana, de 1,1 a 8 s), AntsCanada (105 de 126 y 91 de 108 tomas fijas, ×1,042), `rAUx` (×1,02–1,09), `JmPv` (1,29 %/s en los cortos, 0,73 en los largos). BeyondTheBlue y Dr. Plants van más rápido.
- **Regla propuesta** (sustituye a la cita): «- **Una foto o un plano de trípode se mueven despacio**: `{"deriva": "dentro"}` o `"fuera"` en su `BROLL`. El recorrido total es siempre parecido, ×1,04–1,08, dure lo que dure, en línea recta y sin frenada. **Dentro** es mirar a uno o una amenaza; **fuera**, el grupo, la despedida, el alivio o la pérdida. **Quieta** si es la prueba, el remate o si algo se mueve encima (una flecha, quien presenta).»
- **Qué código la aplica**: `paso3_plan.py` y `dinamica.py` (filtro fino, también hacia fuera). Sin `deriva`, quieto, como ahora.

### B5. § 7, tercer punto

*Solo si la mejora `vertical-entero` está aplicada.*

- **La parte A dice**: «- **Clips verticales o 4:3** (móvil, redes, archivo): enteros, con los lados desenfocados del propio clip (Casual Geographic, en los cuatro). El motor los recorta al centro, así que se hace antes una copia `_h`: `ffmpeg -i in.mp4 -filter_complex "[0:v]scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,gblur=60,eq=brightness=-0.08[f];[0:v]scale=-2:2160[c];[f][c]overlay=(W-w)/2:0,format=yuv420p" -c:v libx264 -crf 16 -c:a copy in_h.mp4`»
- **Qué se ve**: Casual Geographic en los cuatro: `5JCO` 68 planos, `JmPv` 61, `qc5n` 22, `ALs7` 0:02,46. `1UAP` 5:36,46: un 4:3 entero, con los lados negros.
- **Regla propuesta** (sustituye a la cita): «- **Clips verticales o 4:3** (móvil, redes, archivo): enteros, con los lados desenfocados del propio clip: `{"entero": True}` en su `BROLL`. Sin eso, el motor los recorta al centro.»
- **Qué código la aplica**: `dinamica.py`, `paso4_render.py`, `hoja_recursos.py`. Sin la opción, recorte al centro, como ahora.

## Parte C. Otros archivos

| Archivo | Hoy dice | Poner |
|---|---|---|
| `base/recursos.md`, «Cómo se usa» | «`refs/estudio/estilos/documental.md` § 5 bis» | «`refs/estudio/estilos/documental.md` § 2» |
| `base/refs/dinamicos/estilos/LEEME.md`, tabla | «(13 refs, 2026-12-02; con `documental.py`)» | «(13 refs, 2026-12-02 y 2026-12-24; con `documental.py`; sin usar aún en un vídeo)» |
| `base/refs/estudio/CONTEXTO.md` | «13 refs, 2026-12-02 → `estilos/documental.md`» | «13 refs, 2026-12-02 y 2026-12-24 → `estilos/documental.md`» |

`paso3_plan.py` también cita «§ 5 bis» y «§ 3»: es código y lo cambia la unidad de `sin-zoom-automatico`. Si esa mejora se descarta, que lo haga `regresion`.

## Parte D. Qué cambia y por qué

| Apartado (hoy → nuevo) | Hoy dice | Qué se ve ahora | Qué se propone | Código |
|---|---|---|---|---|
| Cabecera | «**Ninguna tiene a alguien sentado a cámara todo el rato**» | Se confirma, y hay más: 8 de 13 son solo voz. | Se dice. La persona sale porque lo pidió Lucas, no porque lo hagan las refs. | — |
| § 1 → § 3 | «tamaño fijo (la cara ≈ 0,11 del alto), abajo a la izquierda el 75–85 %» | El tamaño cambia hasta ×1,5 (`ALs7` 1:25 y 6:30); a la izquierda, 67–77 %; elige el lado que deja libre el sujeto y cambia de lado sin corte (`5JCO` 14–16 veces, `qc5n` 7, `JmPv` 5). | Tabla corregida. | Ninguno: el modelo B se monta a mano. |
| § 1 → § 3 | «**Entra en la primera palabra de una frase** y se va en la primera de la siguiente o con el corte» | Alrededor de la mitad entra con el plano ya empezado (`JmPv` 29 de 56, `qc5n` 27 de 55); sale con el corte 90 de 90, 57 de 59, 54 de 56 y 50 de 55. | Puede entrar a mitad de plano; se va con un corte. | — |
| § 2 → § 6 | «Tres familias, todas válidas.» | Se confirman, pero dentro de cada vídeo el ritmo va de 5 a 62 planos por minuto según lo que hace la voz (`5JCO` 0:11,6 · `uWal` 10:48 · `wPWi` 42:21,64). | La media se queda; se añade la tabla por tipo de frase. | Ninguno: es cómo se reparten los `BROLL`. |
| § 2 → § 1 | «El **cold open va más rápido** que el cuerpo» | 7 de 13. AntsCanada ×2, Moth Light, Bizarre Beasts y BeyondTheBlue abren igual o más lento. Dura de 16 a 75 s. | «Más rápido, o lento si el plano ya sorprende solo». | — |
| § 2 → § 6 | «Un plano de más de 10 s solo si es un **gráfico** (mapa, comparación) o el **plano general del desenlace**» | 11 de 13 lo rompen: `1UAP` 3:12,73 (24,5 s, el tubo estalla) · `_tnY` 13:03 (17,3 s) · `vZnM` 2:30 (24,4 s). | «Solo si pasa algo dentro». | `paso3_plan.py` ya lista los de más de 5 s. |
| § 3 → § 5 | «**El corte cae al inicio de la frase**» | Con voz seguida, 62–80 % (8 refs). Con voz que calla, 8–26 % (`vZnM` 17 de 205 frases, `wPWi` 17 %): ahí corta con lo que pasa. | La regla vale para la voz seguida, que es la nuestra. | `AVISO_ENTRADA`, sin cambios. |
| § 3 → § 5 | «la **imagen va primero y la voz reacciona 0,5–0,7 s» | 0,2–0,8 s (`1UAP`, `qc5n` 9:37, `wPWi` 30:03). | Número corregido. | — |
| § 4 → § 7 | «Foto con **Ken Burns lentísimo**: +0,3 a +0,9 % por segundo» | Lo fijo es el recorrido, no la velocidad (B4). Y el motor no lo hacía: `BROLL` lleva siempre `z0 == z1`. | Fuera hasta que exista; vuelve corregido con B4. | `recurso-deriva`. |
| § 4 → § 7 | «Clips verticales (móvil, redes): a 16:9 con los laterales del mismo clip desenfocados» | Se confirma en los cuatro de Casual Geographic, pero `RECORTE_169` los corta al centro. | Se da la orden para hacer la copia (probada en este equipo con un vídeo de prueba). | `vertical-entero`. |
| § 5 y § 5 bis → § 2 | «Archivo con crédito (instituciones, artículos científicos, clips de YouTube)» | Se queda todo lo de Lucas. Faltaba qué hacer cuando la imagen no existe (10 de 13: `JmPv` 15:02,78 · `5JCO` 12:20 · `wPWi` 31:24) y buscar un juego de planos, no un plano. El material se acaba en el último tercio (`rAUx` desde 13:31, 9 de 10 repetidos; `_wBl`, 8 en 35 s). | Dos apartados unidos y tres añadidos. | `UN_CLIP_UNA_VEZ`: solo mira `BROLL`, y ahora se dice. |
| § 6 → § 10 | «**Corte seco en el 96–99 %** de los cambios.» | De 84 a 99 % en 12 de 13 (Bizarre Beasts, 61). Lo que sí cumplen es que cada transición significa una cosa. | Número corregido; se añade la regla del significado único. «Nada de deslizamientos» se queda. | — |
| § 7 → § 9 | «Suena el **50–80 % del tiempo**, no todo.» | Va del 0 % (`rAUx`) al 92 % (`5JCO`): no dice nada. Se quita 1–3 s antes de la pregunta, el desmentido, el giro o el remate, en 6 canales (`uWal` 11 veces, `_wBl` 17:09, `JmPv` 14:03, `7tZR` 26:19, `M3oT` 11:19, `vZnM` 3:04). | Se cambia el porcentaje por el sitio exacto donde calla. | `HUECOS_MUSICA`, `MUSICA_NIVELES`: ya están. |
| § 8 | «0–4 por vídeo.» | Juntaba dos cosas. De montaje, casi cero. De lo que se ve, 8 de 13 (6 canales); y `5JCO` 3:37 deja 5,9 s solo con los gritos de las nutrias. | Se separan. | Pieza `V(…)` con `vol` ≥ 0,5; para la voz encima, `recurso-suena`. |
| § 9 → § 11 | «solo la cifra clave del vídeo, en caja con contador» | La que es el argumento o la que se compara: `_wBl` 2:59 y 3:02 · `qc5n` 7:24 · `5JCO` 11:59. Sin caja en casi todas. | Regla corregida. | — |
| § 9 → § 1 | «los **capítulos** en tarjeta negra de 1,5–3 s» | 10 de 13 cambian de bloque sin tarjeta. | Solo para el salto grande. | — |
| § 10 → § 1 | «**Cuerpo en bloques** (capítulos con tarjeta negra) que acaban en una pregunta o un «pero…»» | Es lo que más faltaba. Deudas que se abren y se pagan (9 de 13: `5JCO` 0:46,96 → 6:30,18 · `uWal` 1:14 → 6:08,83 · `7tZR` 0:42 → 25:52); historias con un fallo dentro (`vZnM`, `wPWi` 7:42,32, `M3oT` 9:58,77); ratos sin voz. | La historia va primero y entra en `ficha_documental.md`. | Ninguno: es criterio al escribir el EDL. |
| — → § 4 | (no decía nada) | 156 secuencias descritas; ocho órdenes se repiten en varios canales (NOTAS § 3, con sus minutos). | Apartado nuevo. | Ninguno. |
| — → § 12 | (casi nada) | 12 de 13 tienen humor y ninguna lo subraya con zoom ni golpe. | Apartado nuevo, corto. | `HUECOS_MUSICA`. |
| — → § 13 | (no decía nada) | Ni una pared o pasillo en las 13; lo que falla es el recorte (`qc5n` 15:21,80 · `rAUx` 12:39 y 13:18). | Apartado nuevo. Si la unidad `planos` cambia la regla general, que aquí quede solo lo propio: agua, cielo, hierba y noche. | `planos_vacios.py` aún se salta los recursos: lo lleva `planos`. |

**Se confirma y se queda como estaba**: el modelo A entero, `ESCALAS = [1.0]`, `Z_FUERTE = 1.25`, la imagen antes que la palabra, ≈ 13 dB bajo la voz, `SINVOZ` −9, sin subtítulos,
el color del stock sin igualar, el orden de los bancos y cada clip una sola vez.

**Se quita por no sostenerse**: el corte seco «en el 96–99 %», el Ken Burns en %/s, el tiempo de música en %, la caja con contador, la tarjeta en cada capítulo y las
alternativas de foto en marco (dependen de un diseño que no existe).

## Parte E. Por decidir (Lucas)

Nada de esto se aplica ni se escribe como regla.

| | Hoy | Propuesta | Por qué decide él |
|---|---|---|---|
| **1. Cuánto sale quien presenta** | A pantalla completa, 10–20 % del vídeo | Lo mismo, o recortado sobre el recurso (26–35 %) | Lo recortado es de un solo canal y pide croma o fondo liso al grabar |
| **2. Repetir un plano a propósito** | Cada clip, una sola vez; el arranque puede adelantar planos | Permitir uno o dos más si significan algo: pagar una promesa, antes y después, cerrar | Es su regla. `5JCO`, `_tnY` y `rAUx` lo hacen con sentido; también se nota cuando es por falta de material |
| **3. Una foto aunque haya vídeo** | Foto solo si no hay ningún vídeo | También si es LA prueba: el animal concreto del que se habla, un documento, una especie extinguida | Pidió «a poder ser siempre vídeos»; `qc5n` 13:31,94 y `uWal` 0:52,38 enseñan al individuo real |
| **4. Encadenado para «pasó el tiempo»** | Solo cortes y negro | Un encadenado de 1,2–1,9 s, con ese único uso | De gusto: 5 en los dos vídeos de AntsCanada; hay que programarlo |
| **5. Empujón entre dos pruebas** | «Ni deslizamientos entre planos» | De 4 a 16 fotogramas, solo entre dos cosas que demuestran lo mismo | Es de un canal (`5JCO`, `qc5n`, `ALs7`) y se acerca a los vlogs |
| **6. Señal propia entre historias** | Opcional, si el creador la tiene | Hacer una para cada creador que use este estilo | Es marca: BBC lleva un anillo, Bizarre Beasts un reloj de arena |
| **7. Final más largo** | Despedida de ≤ 20 s (`base/intros.md`) | De 60 a 100 s en documental: petición, última imagen y avance del siguiente | `_tnY` 15:55–17:57 y `7tZR` 25:32–26:29; en la base mandan los 20 s |
| **8. Música** | ≈ 13 dB bajo la voz | Igual, o como en sus vlogs (≈ 15,5) | Hay que oírlo en un vídeo suyo |

**Lo que no se pudo comprobar**: Claude no oye (música y sonidos son pistas medidas); no hay ningún vídeo nuestro con este estilo para comparar; la función de cada plano se
puso a ojo. La primera prueba de verdad es la unidad `banco_documental`.
