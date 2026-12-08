# Repos de GitHub para animar vídeo con Claude: análisis del top 10 de Benjamín Cordero

- **Vídeo:** «Probé 100+ repos de Github para editar videos. Este es mi TOP 10»
- **Canal:** Benjamín Cordero (263 k suscriptores, según su propia captura de YouTube a las 6:38)
- **URL:** https://www.youtube.com/watch?v=n1gtF-TAv0s
- **Duración:** 10:55 (654,97 s), 1920×1080, 30 fps
- **Fecha de análisis:** 2026-12-08
- **Qué se miró:** la transcripción entera (whisper, ya calculada), las 11 hojas `min_*` (una celda cada 2 s), `cortes.json`, y unos 90 fotogramas a 1080p con ffmpeg, recortados y ampliados con PIL en cada momento en que sale un repo, una web de GitHub, un comando, un prompt o una demo. Los fotogramas están en `Horizontal/refs/estudio/_analisis/2026-11-13_probe-100-repos-de-github-para-editar-videos-este/detalle/`.
- **Ojo con los tiempos:** las hojas `min_*` van entre 1 y 2 s por detrás del vídeo real. Todos los mm:ss de este documento están **medidos en los fotogramas extraídos y en los cortes**, no leídos de las hojas.
- **Cómo funciona la prueba:** le dio a los 10 repos el mismo encargo, un tramo de 6 a 10 s de un explainer, «Cómo funciona una GPU». El guion lo escribió Claude (`claude -p --model claude-fable-5-2`), cada repo lo ejecutó Opus en su carpeta (`claude -p --model claude-opus-5-5 · pruebas/06-huashu-motion`) y la voz es suya, clonada con ElevenLabs a través de Higgsfield. Un **MARCADOR** fijo abajo («tiempo de render · costo en GPU arrendada») va llenando una casilla por repo. El montaje final de los 10 tramos va de 8:04 a 9:25.

## Su top 10, en orden

Cada puesto abre con un cartel «N. /nombre» y la URL de GitHub debajo.

| # | Repo (tal como se lee en pantalla) | Cartel | Marcador (máquina · render · coste) |
|---|---|---|---|
| 1 | mcp-for-blender («Blender MCP») | 0:58 | Mac · 1:09:40 · US$3,33 |
| 2 | **lemo-opuscar** | 1:41 | Mac · 42 s · US$0 |
| 3 | **claude-animated-shorts** («anim.-shorts») | 2:00 | Mac · 25 s · US$0 |
| 4 | **pixelfx** | 2:54 | Mac · 11 s · US$0 |
| 5 | react-three-rapier («rapier») | ~3:14 | Mac · 3:20 · US$0 |
| 6 | **huashu-motion** | 3:35 | Mac · 28 s · US$0 |
| 7 | Wan2.2 («Wan 2.2 · modelo abierto»; compara con LTX-Video) | 5:45 | GPU · 12:17 · US$0,86 |
| 8 | **rea-video** | 6:20 | Mac · 11 s · US$0 |
| 9 | **HyperFrames** | 6:51 | Mac · 21 s · US$0 |
| 10 | **earshot** (sonido; él dice que es «el adicional», pero lleva el número 10) | 7:10 | Mac · 57 s · US$0 |
| extra | **OpenMontage** y **video-shotcraft** (los nombra para el montaje final; sin cartel) | 9:32 / 9:34 | sin medir |

El marcador completo se lee a las 7:16 (`detalle/f_0436.png`).

---

## 2. lemo-opuscar

- **Nombre / URL:** `lemo-opuscar`, en **github.com/lemomo-ai/lemo-opuscar**. Puesto 2. El overlay dice ★ 14.793 y la página «Star 15.3k». Insignia **CPU**.
- **Qué hace (About, literal):** «A toolbox of film styles made in code for Claude Code: 99 ready to use, and your own. Each style is a style prompt plus a demo film made entirely in code by Claude Opus 5.5, with no video model. By Lemomo.» Topics: agent-skills, ai-agents, ai-short-film, ai-video, animation, canvas, claude, claude-code, claude-code-plugin, claude-code-skill, creative-coding, ffmpeg, filmmaking, motion-graphics, opus-5-5, prompt-library, text-to-speech, **threejs**, video-production, **webgl**. Carpetas y archivos: `.claude-plugin`, `core`, `plugin`, `styleboard`, `styles`, `tools`, `AGENTS.md`, `CLAUDE.md`, `DIRECTOR.md`, `MY-STYLES.md`. Hay web (lemomo-ai.github.io/lemo-opuscar/). En el README, «The styles» (New · 2026-10-29) enseña Memphis Diorama, Transit Map, Chalkboard, Isometric Picture Book, Printed Long Take, Circuit Board y Desktop Flythrough.
- **Lo que dice él:** «casi 100 estilos de animación hechos con código: papel recortado, anime de los 80, tinta, isométrico». Se lo encargó en papel recortado: el chef y los ayudantes.
- **Demo:** de **1:47 a 1:56** (y de 8:16 a 8:25 en el montaje final). Es una escena 3D de papel recortado: un chef de cartón emplata en una barra de cocina con comandas colgadas, con el cartel «CPU: de a uno». La cámara sube y abre a unas gradas con cientos de ayudantes de papel, con el cartel «GPU: todos juntos», y al final cae un montón de verduras de papel. Son ilustraciones y metáforas, no texto ni gráficos.
- **CPU o GPU:** CPU según el overlay y según lo que dice. Algunos estilos llevan three.js o WebGL (lo dicen los topics).
- **Tiempo y coste:** 42 s en su Mac M5 Max. US$0.
- **Instalación y uso:** el método general del vídeo (ver «Cómo instala» al final). Uso: «simplemente le nombras el estilo y listo».
- **Lo malo:** no dice nada malo. Es su recomendación si solo pruebas uno.
- **Qué nos cubriría:** escenas ilustradas o metáforas explicativas («así funciona X»), cartelas con un estilo visual marcado. **No** sirve para textos cinéticos, listas, cifras ni mockups de pantalla.

## 3. claude-animated-shorts

- **Nombre / URL:** `claude-animated-shorts`, en **github.com/mromidev/claude-animated-shorts**. Puesto 3. ★ 2.763 que sube a 2.900 en el overlay, y «2.9k» en la página. Insignia **GPU · WebGL**.
- **Qué hace (About, literal):** «Free Claude skill: viral animated story shorts (2D characters in a 3D world) with three.js + Remotion». README: «It makes 55-70 s vertical animated story shorts: 2D characters in a colourful 3D world, with ink outlines, a painted town, lens blur, gliding cameras, a march score and sound effects. Everything is rendered with three.js inside Remotion on your own PC, with no AI video generator.» Archivos: `references/`, `templates/` (`templates/bridge/`), `SKILL.md`, `README.md`. TypeScript 70,9 %, Python 28,7 %.
- **Demo:** de **2:05 a 2:18** (y de 8:25 a 8:33 en el montaje final). Un monigote 2D con gorra roja pinta de azul un panel de una pared blanca enorme en perspectiva. La cámara se aleja y descubre cientos de ventanas, cada una con su monigote pintando a la vez, y los paneles forman un mural pixelado de cielo, nubes, montañas y pradera. Son personajes 2D en un mundo 3D por código, con cámara que se desliza.
- **CPU o GPU:** «usa GPU, sí, porque el mundo 3D se dibuja con WebGL, pero ojo, tu Mac también tiene GPU».
- **Tiempo y coste:** 25 s en su Mac. US$0.
- **Lo malo:** nada. Lo pinta como algo para «reels de historias» verticales.
- **Qué nos cubriría:** casi nada de nuestro estilo, porque es vertical y de historias con personajes. Lo interesante es que **corre dentro de Remotion** (three.js en Remotion), así que su `SKILL.md` sirve de ejemplo si algún día queremos 3D ligero en nuestras capas.

## 4. pixelfx

- **Nombre / URL:** `pixelfx`, en **github.com/patch-gg/pixelfx**. Puesto 4. ★ 6.935 en el overlay, «6.9k stars» en la página. Insignia **CPU**.
- **Qué hace:** los commits dicen «pixelfx: 299 code-driven pixel art effects and a Claude Co[de skill]». En el About se lee «…Code skill to make your own.» Web: patch-gg.github.io/pixelfx/. Topics: agent-skills, animation, canvas, claude-code-plugin, gamedev, pixel-art, sprite-sheet, vfx. MIT. JavaScript 99,6 %. La galería web filtra «all 244» en estas categorías: moves 12, fire 12, explosions 12, water 12, ice 10, lightning 11, sci-fi 12, melee 12, impacts 11, projectiles 13, spawn & death 10, arcane 12, holy 10, shadow 12, status 13, nature 13, weather 12, **ui 12**, pickups 11, **transitions 10**, critters 13.
- **Lo que dice él:** «244 efectos de pixel art hechos en código: fuego, rayos, explosiones, auroras… corre liviano, dentro de la CPU».
- **Demo:** de **3:00 a 3:08**. Primero la galería de efectos (fire: Brazier, Campfire, Candle, Fire breath, Fire tornado, Fireball, Flamethrower, Spirit flame, Torch, Fire ring, Meteor, Flame pillar), hacia las 3:00–3:02. Después una rejilla de celdas oscuras que se encienden en azul una a una, de izquierda a derecha («de a uno»), y se llena de puntos. Termina en un paisaje pixel art con atardecer y el título pixelado «EN PARALELO», hacia las 3:07. En el montaje final (8:33–8:40) sale además un rayo eléctrico sobre la rejilla. Todo es 2D pixel art.
- **CPU o GPU:** CPU.
- **Tiempo y coste:** 11 s en su Mac. US$0.
- **Lo malo:** nada.
- **Qué nos cubriría:** poco. Efectos puntuales de chispa, rayo o explosión pixelados, y las categorías «transitions» y «ui» si un vídeo tiene estética de videojuego. No es nuestro estilo de base.

## 6. huashu-motion

- **Nombre / URL:** `huashu-motion`, en **github.com/alchaincyf/huashu-motion**. Puesto 6. ★ 2.642 en el overlay, 2.6k en la página. Insignia **CPU**.
- **Qué hace (About, literal):** «让你的agent一键直出商业级产品宣传片：会作曲，能指着画面改。Commercial-grade launch films by your coding agent — point at the frame to change it.» Topics: agent-skills, animation, claude-code, claude-code-skills, claude-skills, codex, explainer-video, **gsap**, huashu-skills, launch-video, motion-graphics, skills, video. MIT. Carpetas: `cli`, `docs`, `examples`, `fonts`, `runtime`, `site`, `skills/huashu-motion`, `studio`, `templates`, `test`. Último release v0.4.0, con el commit «v0.4.0: punch-up path, contact sheets, and four engine fa[…]», y otro commit «Depth: OM.space 3D camera, Three.js studio helpers, ui-s[…]». También publica en npm: «ci: publish to npm from a version tag».
- **Lo que dice él:** «hace estos films de lanzamiento, de esos como de producto, con su música propia, pero lo bueno no es eso: le señalas al cuadro que no te gusta y te cambia solamente eso, no te tiene que rehacer todo el vídeo». «Es lo más parecido a trabajar con un editor de verdad cuando le estás dando notas, va y vuelve y corrige.»
- **Demo:** de **3:39 a 3:47** (y de 8:47 a 8:56 en el montaje final). Es un explainer plano en vectorial, con fondo azul petróleo oscuro, bloques turquesa, acento rojo y títulos en fuente pixel o mono. Primero un sprite tipo invasor sobre plataformas con un píxel rojo en el centro («Videojuegos»). El píxel rojo viaja a un fotograma de una tira de cine («Cine»), luego a un nodo de una red de puntos y líneas («Cine · 3D · IA»), y acaba en una rejilla de 4 paneles: Videojuegos, Cine, 3D (un cubo en wireframe) e IA (un grafo). Es una transición de «objeto que viaja» entre escenas y una lista de 4 ámbitos.
- **Prompt (en pantalla de 3:47 a 3:50, `claude -p --model claude-opus-5-5 · pruebas/06-huashu-motion`), literal hasta donde se corta:**
  > Vas a producir el tramo 06 de un explainer de 10 tramos, «Cómo funciona una GPU», usando un solo repo: huashu-m…
  > Tu carpeta de trabajo es esta (pruebas/06-huashu-motion/). El repo ya está instalado aquí. No escribas ni insta…
  > El tramo
  > Narración (ya grabada, no la cambies):
  > > Las GPU nacieron para los videojuegos. Después se vio que el cine, el 3D y la inteligencia artificial piden l…
  > Audio de la voz: ./voz.wav
  > Duración exacta del audio: 11.520 segundos

  Le siguen pasos de Bash (`ls .claude/skills`, `cat voz.palabras.json | head -80`, `rm -rf ~/.huashu-motion && python3 - <<'E' p='render.sh'…`, `export OM_HOME="$HERE/.om-home" OM_SAMPLES="$HERE/.om-home/samples"`) y un comentario del agente: «Leyendo el flujo de huashu-motion (SKILL, director, ritmo); sigo con sonido, contrato y las partituras de ejemplo antes de armar el proyecto.» Luego: «Queda una arista larga cruzando la «A» de «IA» en 16:9. Filtro también las aristas que atraviesan la zona del texto.» Pie: «Repetición del log real (broll/06-huashu-motion.jsonl) · **130 min de reloj** comprimidos en 15 s».
- **CPU o GPU:** CPU («es algo secuencial»).
- **Tiempo y coste:** render de 28 s en su Mac y US$0. **Pero la sesión del agente duró 130 min de reloj** según el pie del log.
- **Lo malo:** él no dice nada malo. El pie del log enseña que montar 11,5 s le costó más de dos horas de agente, y además le parchearon el `render.sh`.
- **Qué nos cubriría:** transiciones de «elemento que viaja» entre escenas, listas o rejillas de conceptos con iconos simples, y sobre todo el flujo de corrección por fotograma. Usa GSAP, igual que HyperFrames.

## 8. rea-video

- **Nombre / URL:** `rea-video`, en **github.com/JuneYaooo/rea-video**. Puesto 8. ★ 6.966 en el overlay, «7k» en la página. Insignia **CPU**.
- **Qué hace (About, literal):** «Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻。» Web: www.reavideo.ai. Topics: agent-skills, ai-video, aigc-detection, claude-code, codex, ffmpeg, prompt-engineering, **remotion**, reverse-engineering, short-video, shot-detection, subtitles, video-analysis, video-breakdown, video-editing, video-generation, vlm. Apache-2.0. Carpetas: `.claude-plugin`, `docs`, `eval`, `i18n`, `rea_video`, `scripts`, `skills/rea-video`, `tests`, más `AGENTS.md` y `CLAUDE.md`. Release v0.1.0.
- **Lo que dice él:** «uno de mis favoritos y de los que más uso… se usa para aprender: le pasas cualquier vídeo, filmado, hecho con IA o en código, y te lo desarma plano a plano. Qué cámara, qué ritmo, qué transición, y te dice cómo rehacerlo.» Es la versión para vídeo de REA (Reverse Engineer Anything), al que dedicó otro vídeo: «github/reverse-engineer ★ 145k estrellas», en pantalla de 6:37 a 6:44. «Este tramo lo hizo desarmando un explainer de referencia y rehaciéndolo con nuestro tema.»
- **Demo:** de **6:25 a 6:51**, en dos partes.
  - De 6:25 a 6:37, el desglose: un panel «REFERENCIA» con un explainer ajeno (diagrama «Multi-Core CPU» con Control Unit, ALU, Cache y Memory) etiquetado «FILMADO». Pasa por una caja «rea-video» y sale una línea de tiempo con 3 miniaturas (0:00, 0:08, 0:32) y tarjetas «CÁMARA Fija», «RITMO 13 s por plano» y «TRANSICIÓN Corte seco». Este gráfico lo hizo Benjamín para explicar la salida; no es salida del repo.
  - De 6:44 a 6:51, el remake con su tema: una CPU de 4 núcleos (unidad de control magenta, ALUs verdes, caché naranja) contra la GPU como rejilla verde de cientos de celdas. Se resalta un núcleo con contorno blanco, una línea punteada lleva de una celda de la GPU a un cuadrado verde ampliado y aparece el texto «No es más lista» en una caja de borde morado discontinuo. Después, «Miles de núcleos» sobre la rejilla verde a pantalla completa. Es un diagrama plano con zoom a un detalle y rótulo.
- **CPU o GPU:** CPU.
- **Tiempo y coste:** «En CPU se demoró 11 segundos». US$0.
- **Lo malo:** nada.
- **Qué nos cubriría:** no hace gráficos, sino que **analiza referencias** y saca la receta. Para replicar piezas de las referencias de motion (cámara, ritmo, transición por plano) es lo más directo. El remake de la demo es justo un diagrama explicativo de nuestro estilo.

## 9. HyperFrames

- **Nombre / URL:** `hyperframes`, en **github.com/heygen-com/hyperframes**. Puesto 9. ★ 82.701 en el overlay, «82.8k» en la página. Es el que más estrellas tiene de la lista. Insignia **CPU**.
- **Qué hace (About, literal):** «Write HTML. Render video. Built for agents.» Web: hyperframes.heygen.com. Topics: ai, ai-agents, animation, claude-code, ffmpeg, framework, **gsap**, html, **html-to-video**, mcp, motion-graphics, **puppeteer**, rendering, typescript, video-editor. Apache-2.0. Carpetas: `.agents/skills`, `.claude-plugin`, `.claude`, `.codex-plugin`, `.cursor-plugin`, `examples`, `packages`, `registry`, `skills`, `releases`. Release v0.9.34 (618 releases, 7.043 commits, 7.7k forks).
- **Lo que dice él:** «Escribes el vídeo como una página web y sale un MP4. Está hecho para que un agente lo pueda usar solo. Estos dos gráficos, por ejemplo, los [hice] con HyperFrames en 10 segundos cada uno.»
- **Demo:** de **6:58 a 7:09** (y de 9:12 a 9:19 en el montaje final).
  - De 6:58 a 7:03, una tarjeta crema dividida en dos. A la izquierda, «En fila:» con 5 barras rojas que aparecen en secuencia con «+ → − → × → ÷ → =» y debajo «CPU» en rojo gigante. A la derecha, «En paralelo:» con una rejilla de casillas «×» que se rellena en azul, con «GPU» gigante. Es tipografía grande con elementos que entran escalonados.
  - De 7:03 a ~7:05, una tarjeta oscura con «1920 × 1080» y «= 2.073.600 píxeles» en verde lima: **la cifra cuenta hacia arriba** (a las 7:04 se lee «1.966.380»). Lleva el crédito «hecho con HyperFrames · heygen-com/hyperframes».
  - De ~7:05 a 7:09, dos tarjetas: «CPU · de a uno», donde un cuadrado se llena de abajo arriba, y «GPU · todos juntos», una rejilla de 16×12 que se enciende entera. Lleva el mismo crédito.
  - Las tarjetas «CPU · de a uno / GPU · todos juntos» y la lista «3D, luces, modelos de video → GPU / HTML, papel, pixel art → tu computador» (con flechas que entran línea a línea) salen también en la explicación de 2:36 a 2:47, con el mismo estilo. Lo más probable es que también sean de HyperFrames.
- **CPU o GPU:** CPU (Chrome sin ventana con Puppeteer y ffmpeg).
- **Tiempo y coste:** 21 s en el marcador. Dice «10 segundos cada uno» por los dos gráficos. US$0.
- **Lo malo:** nada.
- **Qué nos cubriría:** casi todo nuestro estilo: textos cinéticos, listas que entran línea a línea, cifras que cuentan, tarjetas comparativas, rejillas y diagramas, y (por la web y el HTML) mockups de navegador o de pantalla. Las transiciones salen del registry. **Ya tenemos la skill `hyperframes` instalada** (más `hyperframes-cli` y `hyperframes-registry`, con unos 450 bloques). En su `~/.claude/skills` (10:10–10:16) Benjamín tiene hyperframes, hyperframes-animation, -audio, -cli, -core, -creative, -keyframes, -registry y -studio, además de **remotion-to-hyperframes**, motion-graphics, graphify y embedded-captions.

## 10. earshot (sonido)

- **Nombre / URL:** `earshot`, en **github.com/Leonxlnx/earshot** (ver Dudas sobre la «l»). Puesto 10. ★ 4.506 en el overlay, «4.5k» en la página. Insignia **CPU**. También sale en la intro, de 0:40 a 0:51.
- **Qué hace (About, literal):** «Ears for coding agents: let AI hear, review and make sound. CPU-only, open source.» Topics: ai-agents, audio, claude-code, **mcp**, sound-design. MIT. Python 99,9 %. Carpetas: `docs`, `earshot`, `eval`, `skills`, `tests`, más `pyproject.toml`. Release 0.4.1 («community…»). Hay CLI: el commit «cli: hold numpy / scipy's OpenBLAS to EARSHOT_THREAD…». README: «Ears for coding agents. Watch the 0.4 launch film (35 s): its sound effects are takes from the earshot bank placed with the launch kit, plus the one CC0 recording it shows being re-made, over a licensed music track. Play every sound in the bank on the…»
- **Lo que dice él:** «Es honestamente el que más uso de todos, sirve con cualquiera de los 9 anteriores… le da literalmente oídos: Claude ve tu vídeo, sí, pero no lo puede escuchar. Earshot lo escucha, te dice dónde le falta un sonido, dónde la música está muy fuerte, y le pone los efectos en código calzados con los cortes.» «Todos los repos anteriores, los efectos de sonido eran muy malos… se enfocaban tanto en el vídeo que dejaban muy de lado el sonido.» En la intro: «hace que Claude literalmente pueda escuchar, con una librería incluida con más de 200 efectos de sonido, completamente gratis y completamente open source.» Se lo aplicó a los 10 tramos.
- **Demo:**
  - De 7:15 a 7:24: un panel «VE», con un ojo y una hoja de contactos de 9 fotogramas, y debajo «EARSHOT», con unos cascos y la forma de onda verde que va recorriendo un cabezal. A las 7:22 marca «FALTA SONIDO» en un tramo de la onda, sobre la escena «GPU: todos juntos».
  - De 7:24 a 7:28 (y en la intro de 0:47 a 0:51, y de 9:19 a 9:23 en el montaje final): su **informe**, una imagen con filas «frames», «events» (etiquetas: «VOICE speech (AST 0.67)», «VOICE breath», «NOTE glockenspiel note», «FOLEY wooden block hit», «UI chat message pop», «UI notification ding», «VOICE short vocal sound», «VOICE spoken word», «NOTE celesta note»), «spectrogram (Hz, log)», «waveform (full height = -6 dBFS, peak -2.8 dBFS)», «loudness (LUFS)» con momentary y short-term, que marca -16.0, y «sync / beats».
  - De 7:41 a 7:50: los 9 tramos en rejilla, cada uno con su onda debajo, el sello «EARSHOT» y «**252** SONIDOS · OPEN SOURCE» con una lista de archivos del banco: `downlifter/sub_sink`, `downlifter/synth_fall`, `downlifter/tape`, `fit/key/thock`, `fit/land.light/finger…`, `fit/pop/lip_pop`.
- **CPU o GPU:** CPU («CPU-only»).
- **Tiempo y coste:** 57 s en su Mac. US$0.
- **Lo malo:** nada. Lo malo, según él, es el sonido de los demás repos.
- **Qué nos cubriría:** **sonido**: whoosh, pop, clics y downlifters colocados en los cortes, la revisión de qué plano se queda sin sonido, el volumen de la música (LUFS) y un informe visual para revisar la mezcla.

## Extras para el montaje: OpenMontage y video-shotcraft (9:32–9:37)

Él lo resume así: «Si quieres hacer el montaje después de todos los vídeos, puedes hacerlo directamente en Claude Code e ir refinándolo, o puedes usar este, por ejemplo, que es OpenMontage, que tiene 80 mil estrellas, o este video-shotcraft, que también es bueno, pero veo que no se actualizan hace harto tiempo, así que yo prefiero hacerlos directamente en Claude Code.»

### OpenMontage
- **URL:** **github.com/OpenMontageInc/OpenMontage**. Sale de 9:32 a ~9:34. Star 80k, 10.8k forks, **AGPL-3.0**.
- **About (literal):** «World's first open-source, agentic video production system. 12 production pipelines, 100+ tools, 700+ agent skill and production-knowledge files. Turn your AI coding assistant into a full video production studio.» Web: www.openmontage.video. Topics: agent, agentic-ai, ai, claude, copilot, cursor, elevenlabs, ffmpeg, flux, image-generation, open-source, openai, python, **remotion**, stable-diffusion, text-to-speech, text-to-video, video-generation, video-production. Carpetas: `.agents/skills`, `.claude`, `backlot`, `ink-theater`, `pipeline_defs`, **`remotion-composer`**, `schemas`, `skills`, `styles`. El último commit es de hace 4 días (añade el proveedor Pika).
- **Demo:** ninguna, solo la página.
- **CPU o GPU:** el montaje por Remotion y ffmpeg va en CPU. Gran parte del sistema tira de generación con IA (flux, stable-diffusion, text-to-video, Pika), que necesita API o GPU.
- **Lo malo:** «no se actualizan hace harto tiempo» (la captura lo contradice: commits de hace días).
- **Qué nos cubriría:** el montaje entero, que ya resuelve nuestra skill. Como mucho, mirar `remotion-composer` y `styles`.

### video-shotcraft
- **URL:** **github.com/Vincentwei1021/video-shotcraft**. Sale de ~9:34 a 9:36. Star 19k, Apache-2.0.
- **About (literal):** «AI video skill for Claude Code & Codex — cinematic, editable product promos with **Remotion**: 124 shot recipe cards, 150 motion previews, beat sync, sound design, Motion Workbench & JianYing (CapCut CN) export.» Web: vincentwei1021.github.io/video-sh… Topics: agent-skills, ai-agents, ai-video, claude-code, claude-code-skills, claude-skills, codex, motion-design, motion-graphics, product-video, promo-video, remotion, video-generation, video-production. Carpetas: `.claude-plugin`, `agents`, `assets`, `demos`, `gallery`, `jianying-export`, `publish`, `references`, `shot-polish`, `template`, `videos/readme-workflow`, `workbench`. Commit: «Source project SFX from Freesound and acknowledge vibe…». Último commit de «yesterday».
- **Demo:** ninguna.
- **CPU o GPU:** Remotion, así que CPU.
- **Lo malo:** el mismo comentario de que no se actualiza (también contradicho por la captura).
- **Qué nos cubriría:** recetas de plano y de movimiento **ya en Remotion**: transiciones, product promos, beat sync y sonido. Es la fuente más directa para sacar componentes a nuestro `estudio/`.

## Cómo instala y usa los repos (vale para todos)

En pantalla, de 1:26 a 1:31 (con mcp-for-blender de ejemplo): copia la URL desde la barra del navegador (en pantalla salen las teclas ⌘ C), abre Claude Code (`~/repos · claude`, «Welcome to Claude Code!», `cwd: ~/repos`) y escribe:

> `> instálame este repo https://github.com/ahujasid/mcp-for-blender`
> `● Bash(git clone github.com/ahujasid/mcp-for-blender)`
> `· Instalando… (esc to interrupt)`

Lo dice así: «simplemente tienes que copiar el link del repositorio en GitHub, se lo pegas a Claude Code o a Codex o lo que sea, y le dices qué es lo que quieres. Eso es todo. Yo corrí los diez así, con Opus, cada uno en su carpeta.»

El guion de la prueba (de 7:51 a 7:58, `claude -p --model claude-fable-5-2 · 030`, «4 min de reloj comprimidos en 15 s»), literal hasta donde se corta:

> Eres el guionista del banco de pruebas 030. Lee BRIEF.md (en esta carpeta) y los README de cada repo en repos/ …
> Escribe DOS archivos:
> 1) brief/guion-tramos.md: el guion de un explainer de ~80 a 90 s, «Cómo funciona una GPU», partido en 10 tramos…
> - Texto de narración (lo que dirá la voz): entre 16 y 26 palabras, para que dure 6 a 10 s. La voz es una narrad…
> - Qué se ve (dirección visual concreta para ESE repo, aprovechando lo que el repo hace mejor; nada genérico tip…
> - Una o dos palabras clave para pantalla.
> Los 10 tramos tienen que leerse como UNA sola explicación continua (cada tramo empalma con el siguiente), con a…

Su regla: «si es 3D, luces o modelo de vídeo, tienes que usar una GPU… Si es HTML, papel o pixel art o código, tu computador basta». Y la advertencia final: «ninguno de estos por sí solo es la respuesta. Si todos usamos el mismo repositorio, en seis meses todos vamos a terminar con exactamente los mismos vídeos… partir con estas bases… al final terminé escribiendo mis propias skills.»

## Descartados (GPU / generación con IA / Blender)

mcp-for-blender / Blender MCP (0:58–1:39; sus renders salen también en 0:04–0:24, 2:28–2:35, 2:48–2:51 y 4:52–5:26) · react-three-rapier (3:14–3:31) · Wan 2.2 (5:45–6:20) · LTX-Video (6:13–6:20, comparado con Wan) · alquiler de GPU con Higgsfield o RunPod, que no es un repo (4:04–5:40).

## Mi opinión: cuál nos sirve para animaciones como las de las referencias motion

El objetivo es replicar en Remotion textos cinéticos, listas, cifras que cuentan, mockups de pantalla y de navegador, y transiciones con whoosh y pop. De los repos del vídeo, solo dos hacen eso o lo suenan. Los demás son estilos de ilustración o herramientas de análisis.

**Imprescindible**
1. **HyperFrames.** Es el único de la lista que hace *exactamente* nuestro tipo de pieza: cifras que cuentan, tarjetas comparativas, listas que entran línea a línea, tipografía grande con elementos escalonados y diagramas planos. Va en CPU, tarda unos 10 s por gráfico y es gratis. Como es HTML, un mockup de navegador o de pantalla es trivial. **Se combina con Remotion, no lo sustituye:** Remotion sigue siendo la capa de marca y las plantillas repetidas de `estudio/` (ya integradas en el render híbrido), y HyperFrames entra para piezas sueltas o para sacar bloques del registry (kinetic type, charts, transitions) y portarlos o renderizarlos como clip. Ya tenemos las skills `hyperframes`, `hyperframes-cli` y `hyperframes-registry`, así que el coste de probarlo es cero. Benjamín tiene una skill `remotion-to-hyperframes`, señal de que él va en sentido contrario (de Remotion a HyperFrames). Habrá que decidir cuál es el motor principal tras una prueba lado a lado.
2. **earshot.** Es la pieza que nos falta: whoosh y pop **colocados en los cortes**, aviso de «falta sonido», LUFS de la música y un informe visual para revisar. Es solo CPU, MIT, en Python, con CLI y skill. No compite con Remotion: trabaja sobre el vídeo o el audio ya montado.

**Útil**
3. **video-shotcraft.** Es Remotion puro, con 124 recetas de plano, 150 previews de movimiento, beat sync y sonido. Sirve como **cantera de componentes y transiciones** para `estudio/`, sin adoptar su flujo de product promo.
4. **rea-video.** Desmonta las referencias motion plano a plano (cámara, ritmo, transición) y dice cómo rehacerlas. Complementa nuestro análisis de refs (`hoja_contactos`, cortes) justo para el paso «copiar la pieza tal cual la referencia». No produce gráficos.
5. **huashu-motion.** Lo interesante son las ideas: el «elemento que viaja» entre escenas, las rejillas de conceptos y la corrección por fotograma. Es GSAP, como HyperFrames, así que se solapa. Además le costó 130 min de agente un tramo de 11,5 s. Para mirar sus `templates/` y nada más.

**No (para este estilo)**
6. **lemo-opuscar.** Es muy bueno para escenas ilustradas (papel, tinta, isométrico) y va en CPU, pero no hace texto cinético ni mockups. Como mucho, una metáfora ilustrada puntual.
7. **pixelfx.** Pixel art de videojuego. Solo si un vídeo pide esa estética («transitions» y «ui» tienen 10 y 12 efectos).
8. **claude-animated-shorts.** Vertical, con personajes y WebGL. Lo único aprovechable es el ejemplo de three.js dentro de Remotion.
9. **OpenMontage.** Es un sistema de producción completo que se solapa con nuestra skill, tira de generación con IA y tiene licencia AGPL-3.0. No.

**Qué probaría primero**
1. **earshot** sobre un vídeo ya terminado de `out/`: su informe y su colocación de efectos en los cortes, comparados con lo que pusimos a mano. Es lo que más mejora con menos trabajo.
2. **HyperFrames con la skill que ya está instalada**: tres piezas de referencia motion (una cifra que cuenta, una lista de 3 puntos con pop y un mockup de navegador), contra las mismas en Remotion. Mediría tiempo de render, aspecto y facilidad de que entren en la capa del render híbrido (fondo transparente o chroma).
3. **video-shotcraft**: leer sus recipe cards y sacar 3 o 4 transiciones de Remotion a `estudio/`.

## Dudas

- **Usuario de earshot:** en pantalla se lee «Leonxlnx», pero en esa fuente la «l» minúscula y la «I» mayúscula se confunden, así que podría ser «LeonxInx». Hay que comprobarlo antes de clonar.
- **pixelfx 244 o 299:** la voz y el filtro de la web dicen 244; los commits dicen «299 code-driven pixel art effects».
- **earshot «más de 200» o 252 sonidos:** la voz dice «más de 200»; la pantalla dice 252. La licencia de cada sonido no se lee: el README habla de «takes from the earshot bank» y de una grabación CC0, y video-shotcraft dice sacar sus SFX de Freesound.
- **«Estos dos gráficos los revisé con HyperFrames en 10 segundos cada uno»:** whisper dice «revisé»; por contexto será «hice». No está claro si las tarjetas «En fila / En paralelo» (6:58–7:03) y las de 2:36–2:47 también son de HyperFrames: solo las dos de 7:03–7:09 llevan el crédito «hecho con HyperFrames».
- **Marcador de HyperFrames:** dice 21 s, frente a «10 s cada uno» de la voz (puede ser la suma de los dos).
- **Estrellas:** el overlay y la página no coinciden en lemo-opuscar (14.793 contra 15.3k) ni en claude-animated-shorts (2.763/2.900 contra 2.9k). Serán fotos de días distintos.
- **OpenMontage y video-shotcraft:** dice que «no se actualizan hace harto tiempo», pero sus páginas enseñan commits de hace 4 días y de ayer.
- **Fondo transparente:** el vídeo no dice si HyperFrames ni huashu-motion exportan con canal alfa para superponer sobre la persona a cámara. Hay que mirarlo en la skill instalada.
- **lemo-opuscar «CPU»:** los topics incluyen threejs y webgl, así que algunos de sus 99 estilos podrían pedir GPU.
- **huashu-motion:** el prompt se corta en «huashu-m…» y «No escribas ni insta…». El resto del encargo no se lee.
- **react-three-rapier:** el cartel cae hacia las 3:14, pero no hay corte detectado ahí (fundido), así que el inicio es aproximado.
