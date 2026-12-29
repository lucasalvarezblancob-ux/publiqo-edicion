# Estilo DOCUMENTAL (estudio): una persona hablando a cámara + mucho plano de recurso

Capa opcional, **aislada de la base**: solo se aplica si `out/<slug>/proyecto.py` lleva `ESTILO = "documental"` (o el
`perfil.md` del creador dice `Estilo por defecto: documental`). No cambia nada de `../../dinamicos/CONTEXTO.md`, ni de
`preferencias.md`, ni de otros vídeos (Lucas, 2026-12-01: «esto no tiene que afectar a la skill global… es un estilo de
edición muy, muy diferente a todo lo demás»). Los números del motor van en `documental.py` (al lado).

**Qué es**: documental o divulgativo: una persona quieta a cámara y mucho plano de recurso (stock y archivo propio).
**Estado**: analizado (13 refs, 2026-12-02 y 2026-12-24; con `documental.py`). Entre las reglas de antes y estas, se quedan
estas (2026-12-28, decidido por Claude con permiso de Lucas). Sin usar todavía en un vídeo de verdad: solo una prueba de
72–81 s en local (`../../_repaso/resultados/banco_documental.md`). Lo que no funcione al montar el primero se corrige aquí.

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

**La nuestra es la clase, con una a tres escenas dentro**: ratos en que la voz calla y se ve pasar algo (Casual Geographic lo
hace en 3 de 4 vídeos, de 6 a 14 s). **Aquí, de 4 a 7 s y como mucho uno por bloque**, con algo que pase dentro; si no pasa
nada, 2 s (2026-12-28, decidido por Claude con permiso de Lucas). Van como pieza `V(…)` del EDL, con su sonido (§ 8), donde
más tensión hay.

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
   cuerpo (×1,3–3,5 en 7 de 13), o lento si el plano ya sorprende solo. Si salta el aviso «tráiler: 1,5–2,5 s por plano», es
   el de los vlogs: aquí no cuenta. Y si en el arranque hay voz, `NIVELES = {"TRAILER": …}` al nivel de `BASE`: de serie la
   música va ahí más alta.
2. **Título**: tarjeta corta de 3–6 s, o nada.
3. **Cuerpo en bloques**, de menos a más. Cada uno acaba en una pregunta o un «pero…» que abre el siguiente. El cambio se nota
   por la música (§ 9); la tarjeta negra de 1,5–3 s, solo para el salto grande (10 de 13 no llevan ninguna).
4. **Patrocinio** (si lo hay): 60–90 s hacia el 25–30 % del vídeo, a cámara. Entra por algo que se acaba de contar y deja una
   pregunta abierta para después.
5. **Cierre en círculo** (9 de 13): se vuelve al plano o a la frase del principio, con algo cambiado. Si se pide algo al que
   mira, **antes** del último regalo (una imagen, un dato), no después. La última frase, sola, sobre el plano más quieto; al
   acabar, la imagen aguanta **0,5–1 s** y se corta (7 refs, de 0,2 a 1,0 s). Si hay **otro clip del mismo sitio o del mismo
   sujeto con algo cambiado** (lleno → vacío, de día → de noche), ese: es lo que pide «a poder ser, que no se repitan» (§ 2).
   Se busca o se graba desde el principio. Si no lo hay, el mismo clip vale solo
   si al volver significa otra cosa, y va en `REPETIR_CLIP_OK` con el motivo «cierre».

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
vídeo: es mejor que haya variedad»). Tampoco otro tramo del mismo clip: si un tema vuelve, **otro clip**. Que falte
material no es motivo para repetir (`preferencias.md`, «Si falta material suyo»): se busca otro recurso y, si no aparece en
ninguna fuente, se queda quien habla a cámara. Se repite solo si al volver significa otra cosa; entonces va en
`REPETIR_CLIP_OK = [("clip", "por qué")]` en `plan.py`, y se dice al entregar. En un bruto propio lo que no se repite es la
escena, no el archivo: otro sitio u otro momento del mismo clip vale, con el motivo «otra escena». Lo comprueba `paso3_plan.py` (`UN_CLIP_UNA_VEZ`: se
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
  fallo, se tapa con recurso en vez de cortar a la vista. Tampoco al abrir capítulo (`ABRE_SECCION = 1.0`): empieza quieto.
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
- **En una lista, un plano por nombre**, cortando 4–20 fotogramas antes de cada uno. El motor acerca cada corte al que tenga a
  menos de 0,48 s, y en una enumeración rápida eso lo mueve de palabra: van todos en **una sola lista de `BROLL`, con la
  duración exacta de cada plano**, no uno por ancla.
- **Encaje literal** con lo que dice en el 70–90 % de los planos: la especie, el sitio, el objeto exactos. El resto, ambiente del
  mismo tema; nunca algo que contradiga lo que se dice.
- Cuando en el plano pasa algo (el animal salta, algo se rompe), la **imagen va primero y la voz reacciona 0,2–0,8 s después**.
- **Tarde, solo a propósito**: una revelación se dice y luego se ve.
- **Lo comprueba `paso3_plan.py`** (`AVISO_ENTRADA`): avisa de cada recurso que entra a mitad de frase o demasiado pronto y da
  el % al inicio de frase (con voz seguida, 62–80 % en las refs). Es aviso, no para. Solo mira el primer plano de cada lista:
  los demás se comprueban a mano.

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

- **Una frase de menos de 2 s no pide plano nuevo**: comparte el de la anterior o el de la siguiente (en las refs de voz
  seguida solo el 12–51 % lleva corte, contra el 64–78 % de las de 4 s o más en cinco de seis). Si quien habla va a golpes de
  1–3 s, se juntan de dos en dos. Excepción: la lista, que lleva un plano por nombre (§ 5).
- **Largo, corto, largo**: se presenta con calma, se acelera hacia el golpe y **el momento fuerte se queda en una toma
  larga**. Se acelera lo de antes, no lo que importa.
- **Más de 10 s, solo si pasa algo dentro**: el animal hace algo entero, alguien recorre un sitio, un dibujo cambia, o es el
  plano del desenlace.
- El remate de un chiste va **sobre un plano sostenido**: el corte llega con la frase siguiente.
- **Un recurso va entero, dure lo que dure** (`RECURSO_PARTE = 0`; en 11 de 13 refs, 8 cortes de escala o menos en todo el
  vídeo). Acercarse dentro de la misma toma es una decisión, con motivo: el detalle que se nombra, la acción que sigue o una
  reacción (AntsCanada, a ×1,4–1,5 y con vuelta). Se pide así:
  - donde toca, con la misma toma en dos trozos seguidos: `(ancla, [(clip, 14.2, 1.5), (clip, 15.7, 3.4, (1.4, cx, cy))])`;
  - a mitad del plano y a ×1,25, con `(None, cx, cy)`. Solo si dura 3,2 s o más.
- Un recurso flojo se nota más entero: se busca otro, no se arregla con un zoom.

## 7. Fotos y planos quietos

- **Una foto o un plano de trípode se mueve despacio**: `(ancla, clip, segundo, duración, {"deriva": "dentro"})`, o `"fuera"`.
  El recorrido lo pone el motor (×1,04–1,06 según dure), recto y sin frenada. Esto es para recursos quietos; a quien habla,
  nunca.
  - **Dentro**: mirar a uno, o una amenaza. **Fuera**: el grupo, la despedida, el alivio o la pérdida.
  - Hacia un punto, `(None, cx, cy)` delante: `(ancla, clip, segundo, duración, (None, cx, cy), {"deriva": "dentro"})`. En una
    lista, dentro de cada plano: `(clip, 14.2, 2.0, {"deriva": "fuera"})`.
  - **Quieta** si es la prueba, el remate o si algo se mueve encima (una flecha, quien presenta).
  - Si en el plano ya pasa algo (agua, alguien nadando), apenas se nota: no hace falta.
  - Si `hoja_recursos.py` da `AVISO DERIVA`, se quita, se busca un trozo quieto o una foto más grande.
- Una foto no entra como recurso: se pasa antes a clip, **a su tamaño**, sin reducirla, y de una en una (unos 30 s y 3–4 GB de
  memoria con 4000×2256):
  `ffmpeg -loop 1 -framerate 30 -i foto.jpg -t 8 -vf "scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p" -c:v libx264 -preset veryfast -crf 14 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv foto.mp4`
- **Clips verticales o 4:3** (móvil, redes, archivo): enteros, con los lados desenfocados del propio clip: `(ancla, clip,
  segundo, duración, {"entero": True})`. En una lista, dentro de cada plano. Sin pedirlo, el motor los recorta al centro, y de
  un vertical queda menos de un tercio.
  - Si el sujeto cabe en una franja, llena más una copia `_h` recortada a su altura (`preferencias.md`, § Lecciones técnicas).
  - Los lados, un poco más oscuros que el clip (`ENTERO_LADOS`: desenfoque y luz). Va sin zoom. Si está quieto, se puede
    juntar: `{"entero": True, "deriva": "dentro"}`.
  - Encima no van un rótulo con flecha (`TRK`), un resalte (`FOCOS`) ni un texto por detrás de la persona (`DETRAS`): el
    programa se para y lo dice.
- **Un dibujo propio** se monta con la frase: primero el escenario vacío, después una pieza por palabra, y al final 1,5 s quieto
  para leerlo.
- A un vídeo con cámara o animal en movimiento no se le añade zoom nunca. `hoja_recursos.py` lo avisa si se mueve la cámara;
  si lo que se mueve es el animal, no: hay que mirarlo.

## 8. Sonido: el de lo que se ve, sí; el de montaje, no

- **Efectos de montaje** (whoosh, pop, golpe en el corte): ninguno en cortes, zooms ni rótulos (`SFX` vacío en `documental.py`). Si
  el creador tiene uno suyo, siempre el mismo y para una sola cosa.
- **Lo que se ve, se oye**: el agua, el mordisco, las aves (8 de 13 refs). Entra y sale **con el corte**. De dos maneras:
  - En un rato sin voz, pieza `V(…)` con su sonido, 8–10 dB por debajo de la voz.
  - **Encima de la voz**, `SUENA = [(ancla,)]` en `plan.py`, con la misma ancla que su recurso en `BROLL`. Queda ≈ 12 dB por
    debajo (≈ 9 si nadie habla encima; `SUENA_DB`); otro volumen, `(ancla, 15)`. Solo lo que merece oírse y se ve hacer: agua,
    pasos, un mordisco, una puerta. No todos los planos.
  - Si `paso5_audio.py` dice «ahí habla alguien», se busca otro trozo u otro clip. El tercer dato, `(ancla, None, "por qué
    vale")`, solo si **una persona** lo ha escuchado: Claude no oye.
  - Nunca un clip en el que suene música: tiene derechos y choca con la del vídeo. El programa **no** lo detecta. Si el aviso
    dice que el clip sube 12 dB o más, puede ser soplido: se escucha antes de darlo por bueno.
  - Al entregar se dice qué planos suenan y en qué minuto, para que se oigan.
- **Si ese sonido es bueno, se queda solo**: ahí no se pone ventana de música, y con `vol` ≥ 0,5 el motor no lo cuenta como hueco
  (Lucas, en los vlogs: «huecos con el sonido del lugar»). Si es viento o ruido, música y el clip mudo.
- **Voces de otra gente**: sí, si vienen en el material del creador y dicen algo que cuenta la historia. Nunca de un clip de
  banco. Si se reconoce a alguien en primer plano, se avisa al entregar. (2026-12-28, decidido por Claude con permiso de Lucas.)
- Un golpe de susto, como mucho, tras 2 s de silencio.

## 9. Música: más baja, y saber dónde se quita

- **≈ 13 dB bajo la voz** (`MUSICA_OBJETIVO` en `documental.py`: de 12 a 14). `paso6_musica.py` lo mide y lo ajusta solo. Al
  callar la voz sube sola hasta su altura (`SINVOZ`).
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
  Va **blanca, pequeña (6 % del alto), quieta y sin contorno negro**, solo con una sombra suave: ni contador ni color de acento.
  Se pide en `GOLPES`, que aquí ya sale así (`GOLPES_LIMPIOS`; en uno suelto, `{"limpio": False}`). Por qué: con contorno y
  contador parecía un vlog. (2026-12-28, decidido por Claude con permiso de Lucas.)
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
- Paredes, techos y pasillos, ninguno (0 en las 13). Lo que `planos_vacios.py` avise y se deje a propósito, en `VACIOS_OK` con su motivo.

## Qué NO se hereda de la base dinámica

- Los cambios de escala cada 2,5–4,5 s y los golpes de zoom sobre quien habla (aquí, `ESCALAS = [1.0]`; `Z_FUERTE` ×1,25 solo
  en el giro), el zoom hacia fuera al abrir capítulo (`ABRE_SECCION`) y el corte de escala a la mitad de un recurso largo
  (`RECURSO_PARTE`).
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

1. Quien presenta, a pantalla completa o recortado (modelos A y B de § 3).
2. Ritmo medio, rápido o lento (§ 6).
3. Si la música va tan baja (−13 dB) o como en sus vlogs.
4. Si tiene cuenta de Adobe Stock o Shutterstock y qué cubre (§ 2; lo dice `personal/bancos.md`).
5. Si tiene una señal propia para cambiar de historia (§ 10).
Claude no oye: los géneros de la música de las refs están sin confirmar.
