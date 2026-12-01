# NOTAS — estilo documental (estudio): lo que se repite entre las 13 fichas

Borrador de hallazgos transversales para quien escriba `estilos/documental.md` y `documental.py` (lo escribe la sesión
del Mac). Sale de las 13 fichas de esta carpeta (Windows, 2026-12-01/02). Los números son de las fichas; donde pone «≈»
es estimación a ojo de la ficha. Nada de esto toca la base.

## 1. Las variantes que hay de verdad (Lucas esperaba «persona sentada hablando a cámara»)

| Variante | Vídeos | Presentador en imagen |
|---|---|---|
| **Presentador a cámara en set** | Bizarre Beasts (Hank Green, **de pie**) | 14,5 % del contenido, 13 apariciones de 9,2 s, vuelve cada 58 s |
| **Recorte de croma en una esquina, encima del recurso** | Casual Geographic ×4 | 26,8–34,6 %, 54–88 apariciones de 4,0–5,8 s, vuelve cada 14–18 s, nunca a pantalla completa |
| **Voz en off + manos / silueta / webcam mínima** | AntsCanada ×2, Dr. Plants, BeyondTheBlue | 0,4–10,2 % (espalda, silueta, manos; BeyondTheBlue: 2 planos de webcam, 5,7 s) |
| **Voz en off pura** | Ze Frank (True Facts), Moth Light Media | 0 % |
| **Documental de TV sin presentador** | BBC Earth, Free Documentary | 0 %; la voz calla gran parte del tiempo (BBC: suena el 32 %; Free Documentary: el 47 %) |

Ninguno de los 13 tiene a la persona **sentada hablando a cámara todo el rato** con recurso encima. El más cercano es
Bizarre Beasts (y está de pie). Para el caso de Lucas («de vez en cuando tendrá que salir»), lo medido apunta a dos
modelos copiables:
- **Modelo A, «a pantalla completa de vez en cuando»** (Bizarre Beasts): 10–15 % del tiempo, apariciones de ~9 s, una
  cámara fija, sin jump cuts; punch-in ×1,25 solo en la frase del giro (2 en 15 min).
- **Modelo B, «recortado en la esquina»** (Casual Geographic): 27–35 %, apariciones de ~4–6 s, cada ~15 s, abajo a la
  izquierda el 73–84 % (espejado para mirar al centro), tamaño fijo (cara ≈0,11 del alto), entra al empezar una frase
  y sale con el corte del fondo (89–97 %). Necesita grabar con croma.

## 2. Cuándo vuelve el presentador (coincide en todos los que lo tienen)
- **Sí**: chistes y remates, opinión en primera persona, la tesis o el giro, preguntas que abren bloque, inicio de bloque
  o capítulo, emoción fuerte, y lo que **no se puede enseñar** (Casual Geographic cuenta el gore a cámara 10–20 s;
  Bizarre Beasts sale «cuando no hay nada concreto que enseñar»).
- **No**: datos con nombre propio, la presentación de especies, las cifras. El CTA y el patrocinio, según el canal
  (Casual Geographic sí sale en el patrocinio; Bizarre Beasts no).
- Entra en la primera palabra de una frase y sale en la primera de la siguiente o con el corte del recurso.

## 3. Ritmo del recurso: tres familias

| Familia | Cortes/min | s/plano (mediana) | Vídeos |
|---|---|---|---|
| Rápido «YouTube explicativo» | 22–31 | 1,6–2,1 | Dr. Plants (31), BeyondTheBlue (22,7) |
| Medio | 12–16 | 2,9–4,0 | Casual Geographic (14–16), AntsCanada (13–14,5), BBC Earth (12,4), Free Documentary (16,1) |
| Lento «se sostiene el plano» | 7–9 | 6,5–7,7 | Ze Frank (7,2), Moth Light (7,9), Bizarre Beasts (8,6) |

- El **cold open** siempre va más rápido que el cuerpo (Casual Geographic 24–48/min frente a 14–16).
- Los planos de más de 10 s casi siempre son **gráficos** (BeyondTheBlue: todos) o **plano general del desenlace** (BBC).
- Los dos documentales de TV hacen lo contrario en la acción:
  - BBC: en las persecuciones de animales grandes **no** se acelera el corte (planos de 13–30 s de seguimiento); solo
    las peleas pequeñas van a 1–2 s.
  - Free Documentary: calma a 10–14 cortes/min, acción a 21–46 (la pelea de macacos, mediana 0,92 s).
  - Los dos cierran el pico con un plano general quieto de 6–22 s.
- **Aviso técnico**: el `cortes.json` precalculado se queda corto en todos los documentales (agua oscura, NOAA, clips
  dentro de marcos y carruseles, planos del mismo color): faltaban de 30 a 140 cortes. Recontar con umbral 3–5 y mirar.

## 4. Imagen contra la palabra (el número más estable de todos)
- **El plano de lo que se nombra entra ANTES de la palabra, en los 13**: mediana entre −140 ms y −1,9 s.
  - En la palabra o justo antes (−140 a −310 ms): Casual Geographic (−140/−185/−240/−170), AntsCanada S7 (−310).
  - Al empezar la frase que la contiene (−0,65 a −1,9 s): Dr. Plants (−0,65), BeyondTheBlue (−0,685), Ze Frank
    (−0,71), AntsCanada S8 (−1,45), Bizarre Beasts (−1,3), BBC (−1,7), Moth Light (−1,9), Free Documentary (−2,3).
  - Regla práctica: **el corte cae al inicio de la frase** (Ze Frank: 88 % a ±300 ms del inicio; Casual Geographic
    Amazon: 67 % a ±0,2 s del inicio de la cláusula, frente al 14 % por azar). Si la palabra va a mitad de frase, el
    corte se adelanta al inicio de la frase.
  - Casi nunca llega tarde (0–2 de cada 15–30 medidas).
- Encaje **literal** con lo que dice: 64–85 % (Moth Light 64 %, Casual Geographic 70 %, el resto 80–85 %).
- Ze Frank: los chistes de voz van **sobre plano sostenido**; el corte llega con la frase siguiente, no en el remate.
  Cuando el animal hace algo, la imagen va primero y la voz reacciona 500–680 ms después.

## 5. Vídeo frente a foto (Lucas: «vídeo siempre que se pueda»)
- Vídeo: 60–100 %. Fotos: 0 % (AntsCanada, Dr. Plants, BBC, Free Documentary) · 3–8 % (BeyondTheBlue, Casual Geographic) · 13–18 %
  (Casual Geographic Amazon, Ze Frank, Moth Light, Bizarre Beasts).
- **Ken Burns, cuando lo hay, es lentísimo**: +0,2 a +0,9 %/s (Casual Geographic), ×1,006–1,04 en 5–11 s (Moth Light).
  La excepción es BeyondTheBlue: 1,0→1,08–1,20 en 3–4 s (4–6 %/s).
- **Alternativas al Ken Burns**: foto quieta con flechas blancas y círculos (Ze Frank); foto quieta dentro de un marco
  que se mueve ±4–6 % (Bizarre Beasts); foto enmarcada que entra deslizando desde abajo en 0,5 s (Moth Light).

## 6. De dónde sale el recurso
- **Material propio** domina en los creadores-criadores (AntsCanada 77–83 %, Dr. Plants 100 %). Los divulgadores no
  tienen nada propio salvo **gráficos** (BeyondTheBlue 28 %, Moth Light 20 %, Casual Geographic 8–18 %, Bizarre Beasts 15 %).
- **Stock**: casi nunca se puede identificar la biblioteca (sin marcas de agua). Solo dos lo declaran en los créditos:
  Bizarre Beasts (Getty/iStock, 46 %) y Ze Frank (iStock, Pond5, Envato, 34 %).
- **Archivo con crédito en pantalla** es muy común: científico/institucional (NOAA, Schmidt Ocean, laboratorios con
  «Apellido et al.» arriba a la derecha), clips de YouTube con «Canal | YouTube», noticias de TV con su logo.
- **Clips verticales de móvil** con laterales del mismo clip desenfocado: Casual Geographic (7,5–28 %).
- Recursos de **humor**: stock fuera de contexto (BeyondTheBlue 3 %), memes, El Rey León, censura pixelada como gag.
- Color: **no se iguala** el stock al resto (Casual Geographic, AntsCanada S7); BeyondTheBlue sí pone un grado frío y
  viñeta a todo.

## 7. Transiciones
- **Corte seco el 96–99 %** en todos. Lo que no es corte seco es puntuación: fundido a negro antes de un capítulo o un
  salto de tiempo, negro de censura cómico (Ze Frank 1,5 s), círculo de 1 s entre historias (BBC), papel rasgado con
  purpurina (Bizarre Beasts, su firma), glitch de TV (Casual Geographic), destellos de luz de color de 0,4–1,2 s entre
  historias (Free Documentary).
- **Mapas**: solo dos lo usan. Free Documentary: 5 mapas de satélite 3D de 6–12 s, con el país resaltado y un acercamiento
  ×1,3 → ×23. Moth Light: mapa plano dentro de su estilo de gráficos.
- **Negro + silencio de 0,5–3 s como golpe**: AntsCanada S7 (2,1 y 3 s), Casual Geographic (2,2 s), BeyondTheBlue
  (0,55 s tras el título).

## 8. Música: más baja y con más huecos que en los dinámicos
- Bajo la voz: **−10 a −19 dB** (mediana de las fichas ≈ −13 dB); AntsCanada S8 y Dr. Plants hasta −30/−35 dB.
  Moth Light: **ninguna** bajo la voz; Ze Frank: solo en el bloque de Patreon y los créditos.
- Presencia: 39–80 % del tiempo. Se **quita** en los remates, en lo delicado o triste y en bloques enteros (3–4 min sin
  música en Casual Geographic Scariest, BeyondTheBlue, Bizarre Beasts).
- **Sube a nivel de la voz solo sin voz**: cold open (BeyondTheBlue: −0,4 dB de diferencia), huecos, créditos.
- LUFS de la mezcla: −15,9 a −24,7. Mediana ≈ −19,5; los de TV, a nivel de emisión (BBC −21,7, Free Documentary −23,2,
  sin remasterizar para YouTube). Todos más bajos que el −14 de los dinámicos.
- Free Documentary: música de biblioteca el 72 % del tiempo, 6,8 dB bajo la voz, con 149 s y 56 s sin música. Arco:
  tráiler fuerte en el cold open → tema de la serie en el título → camas bajas → sube en los picos → tema en el resumen.
- BBC: partitura orquestal que sube mientras calla la voz y cae a casi silencio en la caza; el fondo baja ~7,8 dB
  cuando habla el narrador.

## 9. Efectos de sonido: casi ninguno
- 0–4 confirmados por vídeo (0,1–0,3/min). Los que hay son del propio contenido (trueno, cristal, chirrido de orca en
  la palabra «squeaks») o de interfaz (campana, botón de suscribir, el jingle de las tarjetas «TRIGGER WARNING»).
- Ningún whoosh ni pop en los textos, salvo el whoosh de las cortinillas del logo de Bizarre Beasts.

## 10. Textos: pocos, solo lo que no se ve
- 0,6–2,2 por minuto; BBC, 0.
- Lo que se rotula: **nombres** (especie, lugar, término), capítulos en tarjeta negra (AntsCanada, Casual Geographic),
  «DAY N» grande (Dr. Plants: 0,20–0,29 del alto, palabra a palabra con la voz), comentarios pequeños del editor en
  una esquina, y cifras en caja (Casual Geographic «2643 PSI», BeyondTheBlue en lima/rojo).
- **Las cifras dichas casi nunca se rotulan** (Bizarre Beasts, Moth Light, AntsCanada: ninguna).
- Sin subtítulos en los 13.
- Entrada: en su palabra (−0,1 a −0,15 s) o ~0,5–0,7 s después de decirla (AntsCanada, Ze Frank).
- Tipografías: sans geométrica/grotesca (Inter, DM Sans, Archivo 800, Montserrat 800, Helvetica/Arial Bold). Efectos
  de máquina de escribir (0,1 s por letra, con cursor) en Casual Geographic; fuente pixelada en Casual Geographic Amazon.

## 11. Estructura
- **Cold open de 30–75 s** en casi todos, más rápido que el cuerpo: fábula (AntsCanada), avance del final (Dr. Plants:
  el tanque roto), lo mejor del vídeo + pregunta, resumen narrado de todo (Moth Light, 34 s).
- **Título**: tarjeta corta (2,8–6 s) o nada (Casual Geographic: ninguno; Ze Frank: un aviso de 1,2 s).
- **Cuerpo**: bloques o capítulos (tarjetas negras, «DAY N», historias de 3–8 min en BBC) que acaban en cliffhanger.
- **Vídeos largos (40–48 min)**: historias de 3–8 min con la misma bisagra entre ellas (BBC: círculo + la voz nombra la
  especie a +1,4 s; Free Documentary: cada historia acaba en un «But…» que presenta al siguiente animal, 41 en total),
  orden de menos a más con la historia más dramática al final, y resumen de 45 s con un plano de cada animal.
- **Cierre**: círculo con el principio (AntsCanada «Dia-Thomas», Moth Light repite la frase del inicio, Dr. Plants
  repite el plano del avance); CTA blando o ninguno; muchos sin «suscríbete».
- Patrocinio: 60–90 s, hacia el 25–30 % del vídeo (Casual Geographic 5:13, Bizarre Beasts 3:26).

## 12. Preguntas abiertas para Lucas
1. ¿Se va a grabar **sentado a pantalla completa** (modelo A) o con **croma en una esquina** (modelo B)? Cambia la
   duración de cada aparición (~9 s frente a ~5 s) y cuánto sale (10–15 % frente a 27–35 %).
2. ¿Qué ritmo de recurso: rápido (≈2 s/plano), medio (≈3,5 s) o lento (≈7 s)? Las tres familias funcionan.
3. ¿Música baja con huecos (lo documental, −13 dB) o como en sus vlogs?
4. Ningún vídeo nos dice cómo busca cada creador el stock; el orden de bibliotecas lo marca Lucas.
5. Claude no oye: géneros y tempos de la música están sin confirmar en las 13 fichas.
