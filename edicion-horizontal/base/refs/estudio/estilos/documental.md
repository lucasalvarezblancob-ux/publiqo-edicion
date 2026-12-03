# Estilo DOCUMENTAL (estudio): una persona hablando a cámara + mucho plano de recurso

Capa opcional, **aislada de la base**: solo se aplica si `out/<slug>/proyecto.py` lleva `ESTILO = "documental"` (o el
`perfil.md` del creador dice `Estilo por defecto: documental`). No cambia nada de `../../dinamicos/CONTEXTO.md`, ni de
`preferencias.md`, ni de otros vídeos (Lucas, 2026-12-01: «esto no tiene que afectar a la skill global… es un estilo de
edición muy, muy diferente a todo lo demás»). Los números del motor van en `documental.py` (al lado).

**Qué es**: documental o divulgativo: una persona quieta a cámara y mucho plano de recurso (stock y archivo propio).
**Estado**: analizado (13 refs, 2026-12-02; con `documental.py`).

El creador está **quieto, sentado en un sitio, hablando a cámara**, y encima va
**muchísimo plano de recurso**: su propio material de archivo y stock (Adobe Stock y Shutterstock si los tiene; si no, bancos gratis).
Lucas: «de vez en cuando tendrá que salir» (el creador) y «que los planos que se ponen a poder ser siempre sean
vídeos, no fotos».

Sale de 13 referencias analizadas fotograma a fotograma (2026-12-01/02; fichas en `../<creador>/`, hallazgos cruzados
en `../NOTAS_documental.md`): AntsCanada ×2, Dr. Plants, Casual Geographic ×4, Bizarre Beasts, Ze Frank (True Facts),
Moth Light Media, BeyondTheBlue, BBC Earth y Free Documentary. **Ninguna tiene a alguien sentado a cámara todo el rato**:
lo de abajo adapta lo medido a ese caso. Donde pone «a decidir», se pregunta al creador la primera vez y se apunta en
su `preferencias.md`.

## 1. El presentador: cuándo sale y cuánto

Dos modelos medidos. **Por defecto, A** (no hace falta nada especial al grabar). B si el creador lo pide o graba con
croma o fondo liso.

| | **A · a pantalla completa de vez en cuando** (Bizarre Beasts) | **B · recortado en una esquina** (Casual Geographic ×4) |
|---|---|---|
| Cuánto se le ve | 10–20 % del vídeo (ref. 14,5 %) | 27–35 % |
| Cada aparición | 5–12 s, mediana ≈ 9 s | 4–6 s, mediana ≈ 5 s |
| Cada cuánto vuelve | cada 40–60 s (ref. 58 s) | cada 14–18 s |
| Encuadre | plano medio centrado, una cámara fija | tamaño fijo (la cara ≈ 0,11 del alto), abajo a la izquierda el 75–85 %, **espejado para mirar al centro**; el recurso sigue corriendo detrás, nunca a pantalla completa |
| Zoom | ninguno; un punch-in ×1,25 **solo en la frase del giro** (2 en 15 min) | ninguno |

- **Sale para**: chistes y remates, opinión en primera persona, la tesis o el giro, la pregunta que abre un bloque, el
  arranque de cada bloque o capítulo, emoción fuerte, y **lo que no se puede enseñar** (no hay plano: lo cuenta a
  cámara 10–20 s). El patrocinio, a cámara.
- **No sale para**: datos con nombre propio, presentar una especie o un lugar, cifras. Ahí va el recurso.
- **Entra en la primera palabra de una frase** y se va en la primera de la siguiente o con el corte del recurso de
  detrás (89–97 % en B). Nunca entra ni sale a mitad de palabra.
- Sin jump cuts ni cambios de escala mientras habla (ESCALAS = [1.0] en `documental.py`): el ritmo lo pone el recurso,
  no el zoom. Si la toma tiene un fallo, se tapa con recurso en vez de cortar a la vista.
- B sin croma: la persona se recorta con `herramientas/recortar_persona.py` (rembg) y se compone en Remotion. Probarlo
  primero en 10 s (banco de pruebas) y mirar el borde del pelo; si se ve mal, modelo A.

## 2. El recurso: ritmo

Tres familias, todas válidas. **Por defecto, la media** (a decidir con el creador; se apunta en su `preferencias.md`):

| Familia | Plano (mediana) | Cortes/min | Referencias |
|---|---|---|---|
| Rápido | 1,6–2,1 s | 22–31 | Dr. Plants, BeyondTheBlue |
| **Medio (defecto)** | **2,9–4,0 s** | **12–16** | Casual Geographic, AntsCanada, BBC Earth, Free Documentary |
| Lento | 6,5–7,7 s | 7–9 | Ze Frank, Moth Light, Bizarre Beasts |

- El **cold open va más rápido** que el cuerpo (Casual Geographic 24–48 cortes/min frente a 14–16): ×1,5–2 el ritmo del
  cuerpo.
- Un plano de más de 10 s solo si es un **gráfico** (mapa, comparación) o el **plano general del desenlace** (6–22 s quieto).
- En la acción de animales grandes no se acelera: se sigue en plano largo (BBC, 13–30 s). Las peleas pequeñas, sí, a 1–2 s.
- Los chistes de voz van **sobre un plano sostenido**: el corte llega con la frase siguiente, no en el remate (Ze Frank).

## 3. El recurso: cuándo entra (la regla más estable de las 13)

- **El plano de lo que se nombra entra ANTES de la palabra, siempre**: medianas de −140 ms a −2,3 s en las 13; casi
  nunca tarde (0–2 de cada 15–30 medidas).
- **El corte cae al inicio de la frase** que contiene esa palabra (Ze Frank 88 % a ±0,3 s del inicio; Casual Geographic
  67 % a ±0,2 s del inicio de la cláusula). Si la palabra va a mitad de frase, el corte se adelanta al inicio de la frase.
  Si la frase es larga y nombra dos cosas, el segundo corte va en el artículo de la segunda («el…», «la…»), ~0,15 s antes
  del nombre.
- **Encaje literal** con lo que dice en el 70–85 % de los planos (es lo que se pide en el registro visual y en el stock:
  la especie, el sitio, el objeto exactos). El resto, ambiente del mismo tema; nunca algo que contradiga lo que se dice.
- **Lo comprueba `paso3_plan.py`** (`AVISO_ENTRADA = True` en `documental.py`): avisa de cada recurso que entra a
  mitad de frase (más de 0,3 s después de su inicio) o demasiado pronto, y da el % al inicio de frase (refs: 67–88 %).
  Es aviso, no para: lo que se deja así es a propósito (el segundo nombre de una frase larga, un gag).
- Cuando en el plano pasa algo (el animal salta, algo se rompe), la **imagen va primero y la voz reacciona 0,5–0,7 s
  después**: no se pega el clímax del plano encima de la palabra.

## 4. Vídeo antes que foto

- Vídeo 85–100 %. **Foto solo si no hay ningún vídeo** de lo que se nombra, y como mucho ≈ 10 % del recurso.
- Foto con **Ken Burns lentísimo**: +0,3 a +0,9 % por segundo (×1,02–1,05 en 5–8 s), nunca el empuje rápido de los
  vlogs. Alternativas medidas: foto quieta con flechas o círculos blancos señalando (Ze Frank); foto dentro de un marco
  que se mueve ±4–6 %; foto enmarcada que entra deslizando desde abajo en 0,5 s.
- Clips verticales (móvil, redes): a 16:9 con los laterales del mismo clip desenfocados, y con la cuenta de origen
  rotulada pequeña (Casual Geographic: 7,5–28 % de sus planos).

## 5. De dónde sale el recurso (orden de búsqueda)

1. **El material del propio creador** (`personal/<creador>/recursos/`, `INDICE.md`): primero, siempre.
2. **Adobe Stock, si tiene la sesión iniciada en su Chrome** (Lucas, 2026-12-03: «Adobe primero, Shutterstock segundo
   y luego las otras… si tiene logueado Adobe, que mire Adobe; si tiene logueado Shutterstock, etc.»).
3. **Shutterstock, si tiene la sesión iniciada** (Lucas, 2026-12-01).
   Los dos con Claude in Chrome, como dice `base/recursos.md` § 5 bis: la prueba de qué bancos tienen sesión
   (`personal/bancos.md`), los pasos aprendidos y la ficha de cada clip. Solo se mira el banco con sesión iniciada; si
   no la hay, se salta al siguiente (Claude nunca inicia sesión). Si tiene los dos, se busca en los dos y se elige el
   mejor plano; a igual encaje, Adobe. Cada descarga se confirma antes con quien edita (licencias, créditos): nunca
   comprar créditos, cambiar de plan ni aceptar condiciones nuevas.
4. **Bancos gratis**, en este orden (uso comercial, sin obligación de citar; bien valorados en las comparativas de 2026):
   **Pexels → Pixabay → Coverr → Mixkit** (solo clips con su licencia libre; los de «Restricted License» no) **→
   Unsplash** (casi todo fotos: última opción, y solo si no hay vídeo).
   **Fuera**: Videezy, Vecteezy y Vidsplay (obligan a citar) y Videvo salvo clip a clip con licencia libre.
5. Archivo con crédito (instituciones, artículos científicos, clips de YouTube) solo si quien edita lo trae o lo pide:
   crédito pequeño arriba a la derecha («Fuente | YouTube», «Apellido et al.»).

Todo clip bajado lleva su ficha en el `INDICE.md` del creador (banco, id, licencia, tramos útiles), para reutilizarlo.
El color del stock **no se iguala** (8 de 13 no lo hacen); solo si el creador tiene un look propio (`LOOK`).

## 5 bis. Búsqueda exhaustiva y cada clip una sola vez (Lucas, 2026-12-03)

Lucas: «la búsqueda de vídeos de stock y recursos tiene que ser exhaustiva, no vale con lo primero que encuentres;
también míralos y analízalos para tener un contexto del vídeo y que encaje mejor» y «a poder ser, que no se repitan
vídeos de stock o planos durante el vídeo: es mejor que haya variedad». Antes la base pedía 2–3 candidatos por hueco
(`base/recursos.md` § 5 bis) y solo prohibía repetir el MISMO tramo de un clip; en este estilo eso no basta.

**Antes de buscar nada, la ficha del vídeo** (`trabajo/ficha_documental.md`, Lucas, 2026-12-03: «que se entienda todo
el contexto del vídeo para buscar los mejores vídeos y ponerlos en el momento concreto»). Se lee la transcripción montada
ENTERA y se escribe, corto:
- **De qué va y qué defiende**: el tema y la tesis o el giro, en dos líneas.
- **Dónde y cuándo**: el lugar (país, hábitat, interior o exterior) y la época de lo que se cuenta.
- **Lo que se nombra, en su forma exacta**: cada especie con su nombre científico, cada sitio, objeto o persona tal
  cual (la hormiga cortadora *Atta*, no «hormigas»). Es lo que se busca en los bancos; lo parecido no vale (§ 3).
- **El tono de cada bloque**: serio, de asombro, de broma, triste. Decide el plano (uno de broma admite stock fuera de
  contexto; uno serio, nunca) y si va con música (§ 7).
- **Lo que NO puede salir**: otra especie parecida, otro continente, otra época, algo que contradiga la tesis.
Toda búsqueda y toda elección de plano se comprueban contra esta ficha. En las refs, el 64–85 % de los planos
enseñan justo lo que se nombra y el resto es ambiente del mismo tema, nunca algo que lo contradiga: sin saber de qué
va el vídeo entero no se llega a eso.

**Después, el mapa de temas.** Con el guion o la transcripción ya montada, una lista de TODO lo que se nombra
y cuántas veces vuelve cada tema a lo largo del vídeo (la hormiga reina sale en 6 frases → hacen falta 6 planos
distintos de reinas). Va en `trabajo/stock_candidatos.md` y marca cuánto hay que encontrar de cada cosa.

**Búsqueda exhaustiva, no lo primero que salga:**
- En **todas** las fuentes del orden de § 5 que apliquen, no solo hasta la primera que dé algo: su librería,
  Adobe Stock y Shutterstock (los que tengan sesión), Pexels, Pixabay, Coverr y Mixkit (Unsplash solo para fotos, y
  solo si no hay vídeo).
- **Varias búsquedas por tema**: en inglés (los bancos indexan en inglés) y en el idioma del vídeo; nombre común y
  científico; la acción concreta que se dice («ant carrying leaf», no solo «ant»); plano general, detalle y macro; y
  sinónimos. Se pasa de la primera página de resultados.
- **5–8 candidatos por hueco** cuando los haya (no 2–3), de bancos distintos, y en los temas que se repiten tantos
  como veces sale el tema más 2–3 de reserva.

**Mirarlos y analizarlos antes de elegir** (nunca por la miniatura ni por el título):
- De cada candidato se mira la previa entera y se saca una **hoja de fotogramas** (`hoja_contactos.sh`): qué pasa en
  cada segundo, encuadre y tamaño del sujeto, movimiento de cámara, luz, color, época, resolución y proporción, marcas
  de agua o texto incrustado, y si algo contradice lo que se dice (otra especie, otro país, otra época).
- Se elige por **encaje con la frase** (lo exacto que se nombra, § 3) y **con el contexto del vídeo**: los planos de
  antes y de después (continuidad de luz, tono y época), el bloque en que está (tono serio o de broma) y lo que ya se
  ha enseñado. El tramo exacto sale de la hoja: el gesto que ilustra la palabra, no el arranque del clip.
- Las previas para analizar van a `trabajo/stock_previas/` en la calidad más baja que se pueda (en los bancos gratis,
  SD o 720p) y **se borran al acabar el vídeo**. Lo de Adobe Stock y Shutterstock se sigue descargando con la
  confirmación de siempre (§ 5); su previa con marca de agua sirve para analizar, nunca para montar.
- `trabajo/stock_candidatos.md`, por hueco: minuto y frase, cada candidato (banco, id, enlace, qué se ve, tramo útil,
  por qué sí o por qué no) y el elegido. Así se ve que la búsqueda fue completa y quedan alternativas para no repetir.

**Cada clip, una sola vez en el vídeo.** En el cuerpo, cada clip de recurso (stock, archivo del creador o bruto que va
de recurso) sale **una vez**: tampoco otro tramo del mismo clip. Si un tema vuelve, cada vez **otro clip**. Solo se
repite si de verdad no hay más: buscado en todas las fuentes y apuntado en `stock_candidatos.md`. Entonces va en
`REPETIR_CLIP_OK = [("clip", "por qué")]` en `plan.py`, con otro tramo y si se puede otro encuadre (zoom al detalle), y
se dice al entregar. Lo comprueba `paso3_plan.py` (`UN_CLIP_UNA_VEZ = True` en `documental.py`: se para con
`MISMO CLIP`). Un plano largo partido en dos seguidos (corte de escala) cuenta como uno. El tráiler o cold open puede
repetir planos del cuerpo (sale de él), pero no repetirse a sí mismo. El presentador no cuenta: es el plano principal.

Al entregar, una línea: cuántos temas, cuántos candidatos mirados, de qué bancos y si se repitió algo (y por qué).

## 6. Transiciones

- **Corte seco en el 96–99 %** de los cambios. Nada de whooshes, zooms de transición ni deslizamientos entre planos.
- Puntuación (pocas por vídeo): **fundido a negro** antes de un capítulo o un salto de tiempo; **negro + silencio de
  0,5–3 s** como golpe antes de una revelación; una transición propia entre bloques largos si el creador la tiene (BBC:
  círculo de 1 s; Bizarre Beasts: papel rasgado).
- Mapas: el mapa de satélite animado de la skill vale (Free Documentary usa 5, de 6–12 s, con el país resaltado).

## 7. Música: más baja y con huecos

- **≈ 13 dB bajo la voz** (rango de las refs −10 a −19 dB), en `documental.py`. Suena el **50–80 % del tiempo**, no todo.
- **Se quita** en los remates de los chistes, en lo delicado o triste y en bloques enteros (3–4 min sin música en tres
  de las refs). El silencio también narra.
- **Sube a nivel de la voz solo cuando no hay voz**: cold open sin voz, huecos, créditos.
- Cambia por bloque o por tono, no cada pocos segundos. Biblioteca del creador (Shutterstock primero); ambiental,
  orquestal suave o electrónica tranquila; nada de trap ni canciones con letra bajo la voz.
- Mezcla final a −14 LUFS como siempre (las refs van de −16 a −25 porque no remasterizan; YouTube normaliza igual).

## 8. Efectos de sonido: casi ninguno

- 0–4 por vídeo. Sin whoosh ni pop en textos, cortes ni zooms (`SFX` vacío en `documental.py`).
- Solo los del propio contenido (un trueno, un cristal) o uno de interfaz muy puntual (la campana del «suscríbete» si
  el creador la usa). Un golpe de susto, como mucho, tras 2 s de silencio.

## 9. Textos: pocos, solo lo que no se ve

- 0,5–2 por minuto (BBC: ninguno). Se rotulan **nombres** (especie, lugar, término técnico) abajo a la izquierda,
  pequeños (0,03–0,06 del alto), y los **capítulos** en tarjeta negra de 1,5–3 s.
- **Las cifras dichas casi nunca se rotulan**; solo la cifra clave del vídeo, en caja con contador.
- **Sin subtítulos palabra a palabra** (0 de 13), salvo que el creador los tenga en su `preferencias.md`.
- Entran en su palabra (−0,1 s) o 0,5 s después de decirla. Letra sans geométrica o grotesca en negrita (la del creador).
- Sin el contador «1/7» de capítulos (ya fuera de serie).

## 10. Estructura

1. **Cold open de 30–75 s**, más rápido que el cuerpo: lo mejor del vídeo + la pregunta, o el avance del final, o una
   historia corta. Música alta si va sin voz.
2. **Título**: tarjeta corta de 3–6 s, o nada.
3. **Cuerpo en bloques** (capítulos con tarjeta negra) que acaban en una pregunta o un «pero…» que abre el siguiente.
   Orden de menos a más: lo más fuerte, al final.
4. **Patrocinio** (si lo hay): 60–90 s hacia el 25–30 % del vídeo, a cámara.
5. **Cierre en círculo**: se vuelve a la frase o al plano del principio. CTA suave o ninguno.

## Qué NO se hereda de la base dinámica

- Los cambios de escala cada 2,5–4,5 s y los golpes de zoom sobre quien habla (aquí, ESCALAS = [1.0]; Z_FUERTE ×1,25
  solo en el giro).
- Jump cuts a la vista mientras habla.
- Efectos de sonido en textos, zooms y cortes.
- Música continua bajo todo el vídeo.
- Rótulos de cifras y subtítulos palabra a palabra.
- La intro con tráiler y título largo de los vlogs: aquí es cold open + tarjeta corta.

La marca, los recursos y las reglas del creador siguen mandando sobre este estilo (`personal/<creador>/`).

## Para el registro visual de los brutos

El bruto es casi todo una toma larga a cámara. Lo útil: dónde **no** habla a cámara (lee, duda, repite: se tapa con
recurso), dónde se ríe o hace un gesto que vale para un remate (ahí sale él), y la lista de **todo lo que nombra** con
su minuto, para buscar el recurso exacto de cada cosa (§ 3 y § 5).

## Aviso para analizar más referencias de este tipo

El `cortes.json` precalculado se queda corto en documentales (agua oscura, clips dentro de marcos, planos del mismo
color): faltaban 30–140 cortes por vídeo. Recontar con umbral 3–5 y comprobar mirando.

## Por decidir con el primer creador que lo use

1. Modelo A o B (§ 1).
2. Ritmo rápido, medio o lento (§ 2).
3. Si la música va tan baja (−13 dB) o como en sus vlogs.
4. Si tiene cuenta de Adobe Stock o Shutterstock y qué cubre (§ 5; lo dice `personal/bancos.md`).
Claude no oye: los géneros de la música de las refs están sin confirmar.
