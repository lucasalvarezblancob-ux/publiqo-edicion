# Tutorial: motion graphics 3D «premium» con Claude y Three.js (Matt Penny)

## 1. Cabecera

- **Vídeo:** «Claude + Three.js = Premium 3D Motion Graphics»
- **Canal:** Matt Penny | Applied AI
- **URL:** https://www.youtube.com/watch?v=CCUSpJkAfgU
- **Duración:** 12:19 (739,3 s), 1920×1080, 30 fps. Está en inglés.
- **Fecha de análisis:** 2026-12-08
- **Qué se miró:** la transcripción entera (whisper, ya calculada), las 13 hojas `min_*` (una celda cada 2 s), `cortes.json` y unos 60 fotogramas a 1080p sacados con ffmpeg, recortados y ampliados con PIL. Se miraron **fotograma a fotograma** los tres prompts, la barra de prompt de la intro, el esquema del render (3:56–4:10), las tarjetas de shaders, coste, «¿específico o abierto?» y la checklist, más un latigazo de cámara a 1/15 s (0:49.6–0:51.1). Las cinco demos se miraron a 0,5 s por celda. Los fotogramas están en `Horizontal/refs/estudio/_analisis/2026-10-15_claude-three-js-premium-3d-motion-graphics/detalle/tutorial/`.
- **Tiempos:** los mm:ss están medidos en los fotogramas extraídos y en los cortes. En este vídeo las hojas `min_*` van a tiempo (el corte del prompt 1 cae en 64,0 s, igual que en la hoja).
- **Aviso general:** el vídeo **no enseña la pantalla de trabajo**. No salen Claude Code, ni terminal, ni carpetas, ni código real. Todo lo que se ve son tarjetas gráficas hechas por él: los prompts maquetados en una tarjeta «THE PROMPT», un esquema del render y las demos terminadas. Lo técnico sale de lo que **pide en los prompts**, que es muy concreto.

---

## 2. El flujo paso a paso

| # | Paso | Qué hace / qué dice | mm:ss |
|---|---|---|---|
| 1 | **Elegir modelo** | «Lo más importante»: Opus 5.5. Dice que es mejor que cualquier modelo de OpenAI y que se nota frente a «Sonic 5.5» y «Astra 6» (así lo transcribe whisper). Tarjetas «MOST IMPORTANT · Choose the right model» y «FROM MY TESTING · Opus 5.5 · Best for 3D motion graphics». | 2:23–2:47 |
| 2 | **Escribir el prompt** | Un prompt largo y muy concreto: qué pasa en cada escena, cuándo (con segundos), el estilo, los materiales y el acabado. Lo único que pide sí o sí es Three.js y shaders. Tarjeta con pestañas «1 Be specific · 2 Each scene · 3 Timings · 4 Three.js». | 1:04–1:34 |
| 3 | **Claude escribe el código** | «Claude handles the code, Three.js handles the 3D effects.» Tarjeta «Claude · Writes the code · You describe it. Claude builds the scene» + «Three.js · Renders the 3D · Real lighting, materials and camera moves». | 0:23–0:31 |
| 4 | **Se pinta en un navegador oculto** | «…rendering that code in a browser that you can't see». En pantalla, una ventana con la URL **`localhost:5173 · headless`** y la etiqueta «Hidden». El puerto 5173 es el que usa por defecto el servidor de desarrollo de **Vite**; él no lo dice, se deduce de la URL. | 3:49–4:02 |
| 5 | **Captura fotograma a fotograma** | «…we're taking a screenshot of that browser basically 60 times a second». Contador que sube de 44 a **60 «SCREENSHOTS / SECOND»**. En los prompts: «Render it frame by frame to MP4 (**Playwright plus ffmpeg**), with every animation driven by a **time value t** so the output is deterministic». | 4:00–4:08 |
| 6 | **Coser el vídeo** | «Then all of those frames are put together to create our video.» Paso 4, «Stitch», con una tira de película. Según el prompt, con ffmpeg a MP4. | 4:06–4:10 |
| 7 | **Revisar antes del render completo** | Lo pide en todos los prompts: «check still frames from every scene before rendering the full clip». En los consejos lo llama «verification loop»: que compruebe solapes y texto demasiado pequeño. | 11:16–11:29 |

**¿Con qué herramienta?** No lo enseña. Todo apunta a **Claude Code** (u otro agente con terminal): el prompt le encarga a Claude lanzar Playwright y ffmpeg y mirar fotogramas sueltos, cosa que no se puede hacer en un chat sin ejecutar código, y la primera demo se titula «From idea to app with Claude Code». No habla de artifacts de claude.ai.

**¿Cómo lo previsualiza?** No lo cuenta. Lo único que se ve es la ventana `localhost:5173 · headless`, así que la página se sirve en local. Su forma de comprobar el resultado es que el propio Claude mire fotogramas fijos de cada escena antes del render.

**¿Cómo lo renderiza?** Con Three.js suelto en una página web, Playwright moviendo un Chromium sin ventana, una captura por fotograma con el tiempo `t` fijado por código (no en tiempo real) y ffmpeg uniendo las capturas en un MP4. No usa grabación de pantalla, ni CCapture, ni Remotion, ni HyperFrames. Lo dice él a las 3:31–3:40, con la tarjeta «~~HyperFrames~~ · ~~Remotion~~ · ✓ Same idea, own engine».

**¿Formato?** Pide **1920×1080 a 60 fps y 15 s** en las tres demos horizontales. La demo 2 es vertical (no se ve su prompt). Dice que se puede pedir vertical, cuadrado u horizontal (3:19–3:27). Su vídeo de YouTube va a 30 fps, así que lo que vemos está a la mitad de fotogramas.

**¿Cómo lo mete en el vídeo?** No lo explica. Lo que se ve:
- Las demos son **MP4 opacos, con su propio fondo**. No hay transparencia. En el montaje van dentro de una tarjeta redondeada de unos 1290×726 px (el 67 % del cuadro), a la izquierda, con la cámara de él en otra tarjeta a la derecha, todo sobre un fondo claro con cuadrícula.
- A las 8:31–8:36 dice que **todos los gráficos de este vídeo** (las tarjetas blancas, los contadores, la checklist) están hechos «con este proceso». No dice en qué editor los junta con su cámara.

---

## 3. Los prompts que salen en pantalla, copiados literales

Salen maquetados por él en una tarjeta blanca «✦ THE PROMPT», con algunas frases en negrita. Aquí va el texto, sin las negritas. El guion de los rangos de tiempo («0–3s») es tipográfico en la tarjeta y no se distingue si es – o —. Todo se lee entero: no hay [ilegible].

### Prompt 1: demo 1, «From idea to app with Claude Code», estilo vidrio (1:04.0–1:17.4)

Vuelve ampliado de 1:26.8 a 1:30.4 con «in Three.js» resaltado y la pestaña «4 Use Three.js». En 1:12–1:17 resalta, por pestañas: «Be specific» (15-second, 1920×1080, 60fps / Accent colour #ff8a4c / "Build me a habit tracker with streaks." / counter counts up to 12), «Each scene» (los nombres Describe it, Plan it, Build it, Ship it, Reveal) y «Timings» (los rangos 0–3s, 3–6s…).

> Make a 15-second, 1920×1080, 60fps motion-graphics explainer in Three.js, glassmorphism style, titled "From idea to app with Claude Code". Render it frame by frame to MP4 (Playwright plus ffmpeg), with every animation driven by a time value t so the output is deterministic.
>
> World: a dark space lit by a big dome with soft violet, orange, blue and pink gradient blobs. Panels are frosted glass (MeshPhysicalMaterial with transmission and roughness around 0.4, rounded extruded slabs). Each panel has a canvas texture on its face, redrawn every frame for the UI: a white border and white text in SF Pro. Accent colour #ff8a4c.
>
> The camera flies through 4 scenes placed at different 3D positions. It drifts slowly within each scene and whips quickly between them (expo ease). Each scene has a big label: "STEP 0X" in orange above a large white word.
>
> 1. Describe it (0–3s): a glass chat bar types "Build me a habit tracker with streaks." with a blinking cursor. The send button lights up, then a reply bubble shows typing dots followed by "On it. Here's the plan."
> 2. Plan it (3–6s): a stack of glass cards in depth. Five tasks slide in, then tick off one by one with an animated checkmark and strikethrough.
> 3. Build it (6–9.5s): a dark glass code editor with window dots and tabs types out a short React component with syntax colours. Six glass file-name tiles orbit it in 3D. It ends with a green "✓ 12 tests passed" badge.
> 4. Ship it (10–12.5s): a glass phone swings in showing the finished habit app. The streak counter counts up to 12, habits check off, a bar chart grows, and a burst of instanced confetti falls under gravity.
> 5. Reveal (12.5–15s): the camera pulls back to a wide shot showing every scene. A dark scrim fades in, then "ONE CONVERSATION / Idea → App" and a small glass pill reading "Built with Claude Code" animate in, fixed to the camera.
>
> Throughout: a glowing tube along a CatmullRom curve connects all the scenes and draws on as the story moves forward, with a bright head. Scatter clear glass spheres, rings and icosahedrons with dispersion plus small glowing orbs for parallax, and keep them away from the camera path.
>
> Finish: HDR render target with MSAA, subtle bloom (bright highlights only), neutral tone mapping, and a final pass with slight chromatic aberration, vignette and film grain. Keep all text inside the frame and clearly readable, and check still frames from every scene before rendering the full clip.

### Prompt 2: demo 3, «How RAG works • clay demo» (5:57.8–6:02.3)

> Make a 15-second, 1920×1080, 60fps explainer video in Three.js titled "How RAG works" (retrieval-augmented generation). Render it frame by frame to MP4 with Playwright and ffmpeg, with every animation driven by a time value t so the output is deterministic.
>
> Style: soft, light, premium clay. Set it in an off-white studio made with a backdrop dome using a custom GLSL gradient shader, and a floor that combines a ShadowMaterial with a dotted-grid shader that fades out with distance. Light it with a HemisphereLight, a key DirectionalLight casting soft VSM shadows, a cool fill light, and a RoomEnvironment reflection map. Every object uses a clay material: MeshPhysicalMaterial with sheen, extended through onBeforeCompile with a soft rim light and a noise-based dissolve that has glowing indigo edges, so objects materialise in and melt away. Pastel colours (peach, sky, butter, mint) with one indigo accent (#4f46e5).
>
> On-screen text is a 2D canvas drawn every frame and layered over the 3D render in a separate pass after tone mapping: dark SF Pro headlines, monospace labels, step chips at top right (Embed / Search / Generate), and a soft light scrim behind the text. Labels for 3D objects are pinned by projecting their 3D positions to screen space.
>
> Story, with a perspective camera easing between keyframed positions and look-at targets, plus a slight drift:
>
> 1. Intro: "How RAG works." A fan of 12 document cards (an InstancedMesh of RoundedBoxGeometry with a canvas texture of text lines) dissolves in.
> 2. Embed: the cards tumble along arcs into a 3D "meaning space" and dissolve into points. 220 clay spheres drawn as one InstancedMesh, with per-instance colour and per-instance dissolve timing, pop in with an overshoot. They form four labelled clusters (Billing, Account, Shipping, Product) placed with Gaussian scatter, framed by LineSegments corner brackets. The camera orbits to show the depth.
> 3. Search: "How do I reset my password?" types into a search bar and becomes an indigo query sphere. A see-through search bubble made with a fresnel shader and moving rings expands around it. The 3 nearest points (found by 3D distance) turn indigo and grow, and TubeGeometry links along Bezier curves, with a flowing-dash shader, draw out to them.
> 4. Generate: the matches turn into snippet cards that fly along Bezier arcs into a clay "Language model" orb with two spinning torus rings. The orb pulses and an answer card rises out of it and turns to face the camera, typing its answer on a canvas texture redrawn every frame, with citation chips [1] and [2].
> 5. Close: "Answers grounded in your own documents."
>
> Finish with a post-processing chain: a half-float HDR render target with 4× MSAA, UnrealBloomPass with a very high threshold (only the dissolve edges glow), neutral tone mapping, and a custom final shader pass for light film grain, a soft vignette and very slight chromatic aberration. Clamp any shader value that goes into pow() so it can't produce NaN. Keep all text readable and away from the 3D objects, and check still frames from every scene before rendering the full clip.

### Prompt 3: demo 5, «How the internet sends a message • globe demo» (9:43.5–9:48.1)

> Make a 15-second, 1920×1080, 60fps explainer video in Three.js titled "How the internet sends a message", in a holographic sci-fi style. Render it frame by frame to MP4 with Playwright and ffmpeg, with every animation driven by a time value t so the output is deterministic.
>
> Style: a deep navy void (#01040b) with a star field made of Points, a glowing cyan globe and amber (#ffb547) accents. On-screen text is a 2D canvas drawn every frame and layered over the 3D render after tone mapping: corner brackets, a mono top rail with a ticking timecode, and SF Pro headlines with a cyan glow.
>
> The globe:
>
> • Continents made of about 30,000 glowing dots. Load real land shapes from the world-atlas package (land-110m) with topojson-client, draw them onto a hidden canvas to make a land mask, then place Fibonacci-sphere points only where the mask is land.
> • Render the dots as Points with a custom shader: round, fading on the far side of the globe, and revealed by a scanning sweep across longitude.
> • An ocean sphere with a custom shader: a dark core, a fresnel rim glow, and a latitude/longitude grid every 15° drawn with fract() and fwidth().
> • An atmosphere shell: a larger back-facing sphere with additive blending and a fresnel falloff, so it glows around the edge.
>
> Story, with the camera orbiting the globe using keyframed latitude, longitude and distance, plus a sideways look-at shift so the globe sits to the right of the text:
>
> 1. Title: "How the internet sends a message." The globe fades in and the dots scan on.
> 2. Split: the camera swoops to London. An "OUTGOING MESSAGE" card reading "Hey! Dinner at 8?" breaks into three numbered chunks, which fly into London's screen position (projected from 3D) and become glowing 3D packet cubes.
> 3. Route: each packet flies a different real route: London→Frankfurt→Singapore→Tokyo, London→New York→San Francisco→Tokyo, and London→Moscow→Beijing→Tokyo. Hops follow great-circle arcs made from slerp between city vectors, lifted in proportion to distance, and built as TubeGeometry with a shader that draws the trail on behind the packet with a bright head. Hop durations are proportional to arc length, so the packets arrive out of order. Router rings, oriented to the surface normal, pulse with additive blending when a packet passes through. Packet tags and city labels are pinned by projecting 3D positions to screen space and hidden when on the far side of the globe. A router log fills in with each hop.
> 4. Reassemble: at Tokyo the packets land in arrival order, slide into the correct order, and the card shows "✓ DELIVERED".
> 5. Close: a wide orbit shot with all the routes glowing: "Broken up. Sent separately. Rebuilt in milliseconds."
>
> Finish with a post-processing chain: a half-float HDR render target with 4× MSAA, UnrealBloomPass, ACES tone mapping, and a final shader pass for animated scan lines, a rolling bright band, film grain, vignette and slight chromatic aberration. Keep all text readable and away from the globe, and check still frames from every scene before rendering the full clip.

### Prompts cortos y frases en pantalla

- **0:28–0:32**, barra de chat con la etiqueta «YOUR ONLY JOB», que se escribe sola: «Make a sleek 3D explainer about how RAG works».
- **5:04–5:08**, debajo de las tarjetas Reflections / Particles / Glows, en monoespaciada: «Use shaders as well where appropriate».
- **10:12–10:22**, tarjeta «OPEN TO IDEAS? · Keep it relaxed. · ✦ With a smart model like Opus 5.5»: «"Come up with three ideas in text. I'll pick one."» (la columna de al lado es «WANT SOMETHING EXACT? · Be really specific.»).
- **10:30–11:26**, «ALWAYS INCLUDE · The prompt checklist.»: «01 Use Three.js + shaders · 02 "Make it professional and sleek" · 03 "Your showreel for a dream job" · 04 3D camera moves + moving elements · 05 Run a verification loop». Los puntos van saliendo de uno en uno: 01 a las 10:30, 02 a las 10:34, 03 a las 10:44, 04 a las 11:00 y 05 a las 11:16.

**En total:** 3 prompts largos literales y 3 prompts cortos (la barra de RAG, «Use shaders…» y «Come up with three ideas…»), más la checklist. **No enseña** el prompt de la demo 2 (metal líquido) ni el de la demo 4 (red neuronal).

---

## 4. Código, librerías y repos

**No se enseña ningún código real, ni repo, ni versión, ni estructura de archivos.** Lo único con forma de código:

- **0:23–0:31**, tarjeta «Writes the code» (es una ilustración, no su proyecto):
  ```js
  const mesh = new Mesh(
    new IcosahedronGeometry(1, 0),
    glassMaterial
  );
  scene.add(mesh);
  ```
  (Se escribe letra a letra; completo a las 0:28.2.)
- **0:55–0:57**, dentro de la demo 1, el editor de vidrio con las pestañas `App.tsx` y `habits.ts`. Es **contenido de la demo**, no su código:
  ```tsx
  export function HabitTracker() {
    const [habits, setHabits] = useHabits();
    const streak = countStreak(habits);

    return (
      <Screen title="Today">
        <Streak days={streak} />
        <HabitList items={habits} />
      </Screen>
    );
  }
  ```

**Lo que piden los prompts, por nombre** (son nombres de Three.js, de sus addons y de GLSL; vienen de los prompts, no de un código que se vea):

| Área | Lo que pide (literal) | Dónde está en Three.js (nuestro, no lo dice él) |
|---|---|---|
| Motor | «in Three.js» | `three` (npm). Él no dice si va por CDN o npm, pero el `localhost:5173` sugiere un proyecto Vite con npm. |
| Render a vídeo | «Playwright plus ffmpeg», «time value t», «deterministic» | Playwright (Node o Python) + ffmpeg |
| Vidrio | «MeshPhysicalMaterial with transmission and roughness around 0.4, rounded extruded slabs», «clear glass spheres, rings and icosahedrons with dispersion» | `MeshPhysicalMaterial` (`transmission`, `roughness`, `dispersion`, `thickness`, `ior`), `ExtrudeGeometry` con forma redondeada |
| Arcilla | «MeshPhysicalMaterial with sheen, extended through onBeforeCompile with a soft rim light and a noise-based dissolve that has glowing indigo edges» | `sheen`, `material.onBeforeCompile` |
| UI sobre paneles | «canvas texture on its face, redrawn every frame» | `CanvasTexture` + `needsUpdate = true` en cada fotograma |
| Texto | «a 2D canvas drawn every frame and layered over the 3D render in a separate pass after tone mapping», «pinned by projecting their 3D positions to screen space» | canvas 2D encima del WebGL; `Vector3.project(camera)` |
| Fondo | «big dome with soft violet, orange, blue and pink gradient blobs», «backdrop dome using a custom GLSL gradient shader», «star field made of Points» | esfera grande con `side: BackSide` + `ShaderMaterial`; `Points` |
| Suelo | «ShadowMaterial with a dotted-grid shader that fades out with distance» | `ShadowMaterial` + plano con shader |
| Luces | «HemisphereLight, a key DirectionalLight casting soft VSM shadows, a cool fill light, and a RoomEnvironment reflection map» | `HemisphereLight`, `DirectionalLight`, `renderer.shadowMap.type = VSMShadowMap`, `RoomEnvironment` + `PMREMGenerator` (addons) |
| Instancias | «InstancedMesh of RoundedBoxGeometry», «220 clay spheres drawn as one InstancedMesh, with per-instance colour and per-instance dissolve timing», «instanced confetti» | `InstancedMesh`, `setColorAt`, atributo por instancia; `RoundedBoxGeometry` (addons) |
| Líneas y tubos | «glowing tube along a CatmullRom curve», «TubeGeometry links along Bezier curves, with a flowing-dash shader», «LineSegments corner brackets» | `CatmullRomCurve3`, `QuadraticBezierCurve3`/`CubicBezierCurve3`, `TubeGeometry`, `LineSegments` |
| Globo | «world-atlas package (land-110m) with topojson-client», «Fibonacci-sphere points», «fract() and fwidth()», «back-facing sphere with additive blending and a fresnel falloff», «slerp between city vectors» | npm `world-atlas` + `topojson-client`; `AdditiveBlending`, `BackSide`; GLSL `fract`/`fwidth` |
| Posproceso | «HDR render target with MSAA», «half-float HDR render target with 4× MSAA», «UnrealBloomPass with a very high threshold», «subtle bloom (bright highlights only)», «neutral tone mapping» / «ACES tone mapping», «custom final shader pass for light film grain, a soft vignette and very slight chromatic aberration», «animated scan lines, a rolling bright band» | `EffectComposer` con `WebGLRenderTarget({ type: HalfFloatType, samples: 4 })`, `RenderPass`, `UnrealBloomPass`, `OutputPass` (aplica `NeutralToneMapping`/`ACESFilmicToneMapping`), `ShaderPass` propio |
| Robustez | «Clamp any shader value that goes into pow() so it can't produce NaN» | `pow(max(x, 0.0), k)` en GLSL |

**No pide profundidad de campo (DoF/bokeh) en ningún prompt.** El desenfoque que se ve detrás de los paneles es el de la transmisión con rugosidad del vidrio, no un DoF.

**Postprocesado que se repite en los tres prompts:** buffer HDR de medio float con MSAA → bloom solo en lo más brillante → tone mapping (neutral o ACES) → pase final con grano, viñeta y aberración cromática leve (más líneas de escaneo en el estilo holográfico). Y el texto **después** del tone mapping, en una capa 2D aparte.

---

## 5. Cada resultado que enseña

Se ven otra vez en miniatura en la intro (0:02–0:08 y 0:34–0:36). Su fondo blanco con cuadrícula y las tarjetas son el montaje de él, no parte de las demos.

### Demo 1: «Idea → App», vidrio (0:47.2–1:02.9; es un bucle de unos 15 s que vuelve a empezar a las 1:02.2)
- **Fondo:** espacio oscuro con manchas de degradado violeta, naranja, azul y rosa. Esquinas rojizas, centro violeta, abajo azul.
- **Materiales:** paneles de vidrio esmerilado con bordes redondeados y grosor (se ve el canto). La UI es textura de canvas: barra de chat, tarjetas de tareas, editor de código, móvil. Esferas, anillos e icosaedros de vidrio transparente con reflejos, y orbes brillantes pequeños.
- **Cámara:** cuatro escenas en distintos puntos del espacio. Dentro de cada una, deriva lenta. Entre ellas, **latigazo** con easing exponencial: en el paso Describe→Plan la cámara está quieta hasta 0:50.33 y llega a 0:50.60, unos **0,25–0,3 s (8 fotogramas a 30 fps)**, con desenfoque de movimiento. Luego «Plan it» entra con un fundido de 0,1–0,2 s. Hay latigazos en 0:50.4, 0:53.7 y 0:56.7. Al final, **pull-back a plano general** (1:00.2) que enseña las cuatro escenas unidas por el tubo.
- **Hilo conductor:** un tubo brillante naranja-melocotón sigue una curva y va avanzando con una cabeza que brilla (con bloom). Une las escenas.
- **Tipografía:** «STEP 01» en naranja espaciado sobre «Describe it» en blanco grande, sin serifa (tipo SF Pro). No es texto 3D extruido: va sobre planos del mundo (se inclina con la cámara). Al final, «ONE CONVERSATION» naranja, «Idea → App» enorme y la píldora «Built with Claude Code», fijos a la cámara.
- **Partículas:** puntitos y burbujas de vidrio repartidos a varias profundidades, para dar paralaje; confeti instanciado en «Ship it».

### Demo 2: «EXAMPLE 02 · LIQUID METAL», «How an LLM writes», vertical 9:16 (2:51.0–3:30.1, en bucle)
- **Fondo:** degradado de estudio gris grafito, más claro arriba.
- **Materiales:** esferas de **metal líquido** negro cromado con reflejos de estudio en dos colores, naranja a un lado y azul al otro (rim lights), y **reflejo en el suelo** debajo de cada objeto («reflections in the bottom part», 2:57). Barras 3D metálicas para las probabilidades y la palabra «mat» en **3D extruida metálica** al final.
- **Historia:** el texto «PROMPT The cat sat on the▌» con cursor lima. Tokenize: cinco esferas con etiquetas «The #464 · cat #3797 · sat #3332 · on #319 · the #262». Attention: arcos de luz amarillo-lima entre esferas con pesos (0.08, 0.46…). Predict: barras «mat 61 %→62 %, floor 20 %→21 %, sofa 7 %→9 %» con un anillo lima en la ganadora. Repeat: «mat» en 3D.
- **Tipografía:** etiquetas monoespaciadas pequeñas («HOW AN LLM WRITES», «A 15-SECOND EXPLAINER») y titulares sin serifa grandes; acento lima; guiones de progreso abajo.
- **Lo que critica él (3:03–3:15):** «some of the text is a little bit too small» y que la explicación de cómo funcionan los LLM se podría mejorar con un prompt mejor. Lo visual, «still pretty good».

### Demo 3: «How RAG works», arcilla pastel (5:39.0–5:57.8)
- **Fondo:** estudio blanco roto con cúpula en degradado; suelo de rejilla de puntos que se desvanece; **sombras suaves (VSM)** bajo las nubes de esferas.
- **Materiales:** arcilla mate con sheen y borde de luz suave; los objetos **aparecen y se deshacen con disolución por ruido y bordes índigo brillantes** (es lo único que tiene bloom). Burbuja de búsqueda translúcida con fresnel y anillos. Orbe índigo de «Language model» con dos aros.
- **Cámara:** easing entre posiciones fijadas y deriva leve; órbita para enseñar la profundidad en «Embed».
- **Historia:** abanico de 12 documentos → caen en arco → nubes de esferas pastel de cuatro colores (Billing, Account, Shipping, Product) → la pregunta «How do I reset my password?» se vuelve una esfera, la burbuja la rodea y los 3 vecinos se iluminan → tarjetas al orbe → tarjeta de respuesta «Go to Settings → Security, then tap "Reset password". A reset link arrives by email.» → «Answers grounded in your own documents.»
- **Tipografía/UI:** «HOW RAG WORKS» monoespaciada arriba a la izquierda, chips «EMBED · SEARCH · GENERATE» arriba a la derecha (el activo, índigo relleno), número «01» índigo monoespaciado sobre titular negro grande «Embed» y subtítulo gris («Every document becomes a point. Similar meaning, nearby points.»). Etiquetas en píldoras blancas pegadas a los objetos 3D.
- Es la que usa para el coste: **37.000 tokens** (6:12–6:46).

### Demo 4: «How a neural network learns», papel y semitono (7:51.5–8:21)
- **Fondo:** papel crema con textura; impresión **bitono azul y rosa con trama de semitono** (estilo risografía). Cabecera «HOW A NEURAL NETWORK LEARNS» monoespaciada con regla azul y «NO. 04» en rosa.
- **3D:** red neuronal de esferas y conexiones con trama de puntos; **paisaje de pérdida 3D** con curvas de nivel rosas y azules; una bola rosa que baja dejando un rastro de puntos y un valor («0.33»); recuadro «LOSS / STEP» con la curva que cae.
- **Historia:** «AN EXPLAINER IN FOUR STEPS · How a network learns.» → «01 Guess» (entrada: un gato; salida: dog 61 % / cat 38 %, con una ✗) → «02 Measure the error» → «03 Step downhill» («Follow the slope (the gradient) and nudge every weight.») → «04 Repeat» («Millions of small steps later, the answer is right.», cat 97 % ✓, «Learning is just rolling downhill.»).
- **Cámara:** giro lento alrededor de la superficie; entre escenas, fundidos y cambios de encuadre.
- **Tipografía:** números grandes rosas «01», titulares azules gruesos sin serifa, monoespaciada para las etiquetas.

### Demo 5: «How the internet sends a message», globo holográfico (9:28.1–9:43.5)
- **Fondo:** azul marino casi negro con estrellas; esquinas con corchetes; barra superior monoespaciada «NETWORKING 101 // HOW THE INTERNET SENDS A MESSAGE» y un contador de tiempo «T+07.117s · STEP 02/03» que corre.
- **Globo:** continentes de **puntos** que brillan, océano oscuro con **brillo de borde fresnel** y retícula de latitud y longitud, y halo de atmósfera aditivo.
- **Cámara:** órbita alrededor del globo; el globo va a la derecha y el texto a la izquierda. «Swoop» a Londres (9:30.5–9:32), seguimiento de las rutas y plano abierto orbitando al final.
- **Luz y partículas:** paquetes como cubos que brillan en ámbar con mucho bloom; estelas en tubos que se dibujan detrás de cada paquete; anillos que laten en los routers. «ROUTER LOG: #1 LDN → FRA 8ms · #3 LDN → MOW 19ms · #2 LDN → NYC 37ms».
- **Tipografía:** sin serifa con brillo cian («Broken up. Sent separately. / Rebuilt in milliseconds.»), números «02 //» ámbar y monoespaciada.
- Lo pone como ejemplo de que Claude «se sabe» el globo: los continentes están bien.

### Qué lo hace «premium» frente a un gráfico plano (detalles que se pueden pedir)

Lo resume él en «Before flat 2D → After real 3D + shaders» (0:10–0:14): el mismo «STEP 03 Build it» en plano morado frente al editor de vidrio flotando en 3D. Lo que marca la diferencia, sacado de lo que se ve y de lo que pide:

1. **La cámara viaja por un espacio 3D de verdad**: las escenas están en sitios distintos, con deriva lenta dentro y latigazo expo de unos 0,3 s entre ellas, y un plano general al final que enseña el mapa entero. Lo dice él a las 2:03–2:22: «not just a slideshow».
2. **Los elementos también se mueven** dentro de la escena (orbitan, giran, caen), no solo la cámara (10:58–11:12).
3. **Materiales físicos**: vidrio con transmisión, rugosidad 0,4, dispersión y grosor; metal con reflejos de dos colores; arcilla con sheen y borde de luz.
4. **Iluminación de estudio**: cúpula en degradado como luz y fondo, mapa de entorno (`RoomEnvironment`) para los reflejos y sombras suaves VSM.
5. **Paralaje**: objetos y orbes repartidos a varias profundidades, **lejos del camino de la cámara**.
6. **Un hilo conductor** (tubo brillante o estelas) que se dibuja a medida que avanza la historia.
7. **Aparición con estilo**: disolución con bordes que brillan, «pop in with an overshoot», escritura letra a letra con cursor y check animado con tachado.
8. **Acabado de cine**: HDR, bloom **solo** en lo más brillante (umbral alto), tone mapping neutral o ACES, y grano, viñeta y aberración cromática **leves**.
9. **Texto nítido**: en una capa 2D por encima, después del tone mapping, con etiquetas pegadas a los objetos 3D por proyección. Un color de acento con su hex.
10. **Un estilo con nombre** («glassmorphism», «premium clay», «liquid metal», «holographic sci-fi», papel/semitono) y una paleta cerrada.

---

## 6. ¿@remotion/three o Three.js suelto?

**Three.js suelto.** Lo dice (3:31–3:40: «we are using either hyperframes or remotion. And this is using neither, but it's using a very, very similar process») y lo pide en cada prompt: página web con Three.js, Playwright para capturar fotograma a fotograma y ffmpeg para coser, con **toda la animación en función de un tiempo `t`** para que sea determinista. Es la misma idea que Remotion (el fotograma N siempre sale igual), pero hecha a mano por Claude en cada vídeo.

**Tiempo de render y máquina:** **no lo dice.** Tampoco dice si el Chromium sin ventana usaba la GPU o el WebGL por software. Lo único es la tarjeta «Shaders · Effects drawn by your GPU» (4:42–5:08) y la frase «shaders use the GPU of your computer» (4:53). Coste: 37.000 tokens para el RAG de 15 s; a «$20 per million · Opus 5.5» son **74 ¢** con precio de API y **≈5 ¢** con suscripción de Claude, «400 videos a week on the cheapest plan» (6:12–6:46). Frente a Seedance 2.5 (10 ¢/s × 15 s = 1,50 $ y otra vez 1,50 $ en cada cambio): «30× cheaper» (7:00–7:50).

**¿Hace falta GPU potente?** Él no lo dice. Lo que sabemos nosotros: WebGL funciona sin GPU con el render por software de Chromium (SwiftShader), pero estas escenas cargan mucho (vidrio con transmisión, que repinta la escena; HDR de medio float con MSAA 4×; bloom; sombras VSM; 30.000 puntos). En CPU van a ir **muy lentas**, aunque deberían salir. **Con GPU van fluidas.** Lucas tiene una **NVIDIA RTX 4060 Laptop**, así que hay que renderizar con la GPU, no con software.

**Cómo se pasaría a nuestro Remotion (`estudio/`):**

1. **Paquetes:** `npx remotion add @remotion/three` (instala `@remotion/three` en la misma versión que Remotion, que es 4.0.539, junto con `three` y `@react-three/fiber`). Para el posproceso, `@react-three/postprocessing` o el `EffectComposer` de los addons de three. `estudio/` ya tiene **`world-atlas` y `topojson-client`**, justo lo que pide el globo.
2. **Su `t` es nuestro `useCurrentFrame()`:** `const t = useCurrentFrame() / fps`. Con `t` se calculan la cámara, las apariciones, los contadores y los uniforms de los shaders. **Prohibido `useFrame()` de R3F, `Clock` y `Math.random()`** (regla de la skill `remotion-markup/3d.md`). Lo aleatorio, con `random(semilla)` de Remotion. Si algo se anima solo (grano, ruido), se le pasa un uniform que dependa del frame y se comprueba que dos renders del mismo frame salen idénticos.
3. **Lienzo:** `<ThreeCanvas width={width} height={height}>` (los dos props son obligatorios), con luces explícitas. Las `<Sequence>` que vayan dentro del lienzo, con `layout="none"`.
4. **Cámara:** una función pura `camara(t)` con las posiciones y los puntos de mira de cada escena, que interpola con `Easing.inOut(Easing.exp)` en los latigazos y suma una deriva lenta. Se usa también para proyectar las etiquetas, así el 3D y la capa 2D cuadran siempre.
5. **Texto:** en vez de su canvas 2D «después del tone mapping», React/HTML normal en un `AbsoluteFill` **por encima** del `ThreeCanvas`, con nuestras fuentes de `src/comun/marca.ts`. Así queda nítido y no le afectan ni el bloom ni el tone mapping, que es lo que él busca.
6. **Texturas de canvas para la UI de los paneles:** dibujar el canvas en función del frame y poner `texture.needsUpdate = true` en ese mismo render.
7. **Render:** nuestro `paso4_render.py` y `ver.py` ya pasan **`--gl=angle`** en Windows (ANGLE sobre Direct3D, es decir, con la GPU). Las opciones de Remotion 4.0.539 son `swangle`, `angle`, `egl`, `swiftshader`, `vulkan` y `angle-egl`; `swiftshader`/`swangle` son por software (CPU), para cuando no hay GPU. Con WebGL pesado, **baja la `--concurrency`** (2–3): cada pestaña abre su contexto WebGL y tenemos 16 GB.
8. **Transparencia:** si va como capa sobre el vídeo, `remotion.capas.config.ts` saca ProRes 4444 con alfa, pero hay que pedir `gl={{ alpha: true }}`, sin `scene.background`, y comprobar que el bloom y el tone mapping no ensucian el alfa. **Lo fácil y lo que hace él: piezas a pantalla completa y opacas**, como inserto o B-roll.
9. **FPS:** él pinta a 60. Nosotros, al FPS del vídeo (`FPS` de `comun.py`, 25 por defecto), para que encaje sin conversión.

**Riesgo conocido en nuestro estudio:** en `src/comun/MapaSatelite.tsx` está apuntado que MapLibre (también WebGL) «no cargó en render (timeout de delayRender)». Antes de construir una pieza grande, **probar un cubo con vidrio y bloom en `remotion still --gl=angle`** y en un render corto.

---

## 7. Lo que recomienda y lo que avisa que sale mal

| mm:ss | Qué dice |
|---|---|
| 1:09–1:24 | **Sé muy específico**: qué pasa en cada escena, cuándo y con qué tiempos. «You've got to be really specific with your inputs.» |
| 1:24–1:34 | **Pídele Three.js** de forma explícita: es lo que permite el 3D. |
| 1:34–2:03 | **Estilo glassmorphism** (vidrio esmerilado que deja ver partículas y elementos detrás): es de lo que más «premium» da. |
| 2:03–2:22 | **Que la cámara vuele** entre las partes; si no, «it's just a slideshow». |
| 2:22–2:47 | **Lo más importante es el modelo**: Opus 5.5 es el mejor para esto; con modelos menores se nota la diferencia. |
| 3:03–3:15 | Aviso por su demo 2: **texto demasiado pequeño** y una explicación mejorable. Hay que pulir el prompt. |
| 3:19–3:27 | Se puede pedir vertical, cuadrado u horizontal. |
| 4:39–5:08 | **Pide shaders** («use shaders as well where appropriate»): reflejos, brillos y partículas. Con un modelo listo, él decide dónde. |
| 6:44–6:57 | Con ChatGPT u otro también funciona, pero «you just won't get quite the same effects» y hará falta un prompt mejor. |
| 7:26–7:51 | Frente a un modelo de vídeo, **cada cambio cuesta céntimos**; con Seedance pagas el clip entero otra vez. |
| 9:46–10:22 | **¿Específico o abierto?** Si quieres algo exacto, sé muy específico. Si estás abierto y usas un modelo listo, puedes ir relajado: «come up with a really good idea» o «Come up with three ideas in text. I'll pick one.». También vale para gráficos 3D encima de un vídeo ya grabado. |
| 10:22–10:32 | Pongas lo que pongas, **siempre**: Three.js y shaders. |
| 10:32–10:37 | «Make it look professional and sleek» funciona de verdad. |
| 10:37–10:58 | Truco raro que le funciona: «pretend like this is your application to a motion graphics job role that you really want. Create a fantastic showreel.» (en pantalla, «"Your showreel for a dream job"»). |
| 10:58–11:12 | **Cámara 3D + elementos que se mueven dentro de las escenas**: «unlocks like a new sort of like quality level». |
| 11:12–11:29 | **Bucle de verificación**: que revise solapes, texto demasiado pequeño y fallos antes de darlo por bueno. En los prompts: «check still frames from every scene before rendering the full clip», «Keep all text inside the frame and clearly readable», «away from the 3D objects». |
| (prompt 2) | Fallo técnico que previene: «Clamp any shader value that goes into pow() so it can't produce NaN» (un `pow` con base negativa da NaN y salen píxeles negros o blancos). |
| (prompts) | «keep them away from the camera path»: que los objetos decorativos no se crucen con la cámara. |

---

## 8. Receta para nosotros

### Dos caminos

**A. Tal cual él (para probar ya, una pieza suelta).** Claude Code en una carpeta de trabajo del vídeo (`out/<slug>/trabajo/3d/`), con el prompt tal cual: página Three.js (Vite), Playwright que fija `t` y captura fotograma a fotograma, y ffmpeg a MP4. Sus prompts están escritos para esto y salen a la primera. El MP4 entra en el montaje como un plano más (B-roll o inserto a pantalla completa). Antes hay que comprobar si Playwright está instalado; si no, pedir permiso a Lucas para instalarlo. **Para que use la GPU** en Windows, pedir que Chromium arranque con `--use-angle=d3d11` (o `--use-gl=angle`) y que compruebe con `renderer.getContext().getParameter(UNMASKED_RENDERER)` que pone NVIDIA y no SwiftShader.

**B. Dentro de `estudio/` (para piezas que se reutilizan con datos de cada vídeo).** Componente en `estudio/src/comun/` (o en `src/personal/<creador>/` si es de un solo creador), con `@remotion/three`, `t = frame / fps`, cámara pura, texto en HTML encima, y render con `--gl=angle` y concurrencia baja. Ventaja: entra en nuestro `paso4_render.py`, cambia con props (ciudades, cifras, nombres) y se ve en el Studio.

Empezar por **A** para aprender qué sale y portar a **B** las que valgan para repetirse.

### Plantilla de prompt (en español, con su estructura)

> Hazme un motion graphic de **[N] segundos, [1920×1080], [25] fps**, en **Three.js**, estilo **[vidrio esmerilado / arcilla premium / metal líquido / holográfico sci‑fi / papel semitono]**, titulado «[TÍTULO]».
> **[Camino A]** Renderízalo fotograma a fotograma a MP4 (Playwright + ffmpeg), con **toda la animación en función de un tiempo t** para que salga determinista. **[Camino B]** Hazlo como composición de Remotion en `estudio/` con `@remotion/three` y `<ThreeCanvas>`; toda la animación sale de `useCurrentFrame()` (nada de `useFrame`, `Clock` ni `Math.random`; lo aleatorio, con `random(semilla)`).
>
> **Mundo:** [fondo: cúpula con degradado/manchas de color X, Y, Z | estudio blanco roto con cúpula de shader GLSL y suelo `ShadowMaterial` + rejilla de puntos que se desvanece]. Luz: `HemisphereLight`, una `DirectionalLight` principal con sombras suaves VSM, un relleno frío y `RoomEnvironment` para los reflejos. Materiales: [vidrio: `MeshPhysicalMaterial` con transmission, roughness ≈ 0,4, dispersión, losas extruidas redondeadas | arcilla: `MeshPhysicalMaterial` con sheen + `onBeforeCompile` con luz de borde suave y disolución por ruido con bordes [color] brillantes]. Paleta: [colores] con un solo acento **[#hex]**.
>
> **Texto:** [Camino A: canvas 2D encima del render, después del tone mapping | Camino B: HTML encima del `ThreeCanvas`] con titulares en [fuente de marca], etiquetas en monoespaciada y un velo suave detrás del texto. Las etiquetas de los objetos 3D se pegan proyectando su posición 3D a pantalla y se esconden si quedan detrás. Todo el texto dentro del cuadro, **grande y legible**, y lejos de los objetos 3D.
>
> **Cámara:** las [4] escenas están en posiciones 3D distintas. Dentro de cada una la cámara **deriva despacio**; entre ellas **da un latigazo rápido (easing expo, ~0,3 s)**. Al final se aleja a un **plano general** que enseña todas las escenas. Los elementos **también se mueven** dentro de cada escena (orbitan, giran, caen, aparecen con overshoot).
>
> **Escenas** (cada una con «PASO 0X» en [acento] sobre una palabra grande):
> 1. [Nombre] (0–[x] s): [qué aparece, qué se escribe, qué se mueve, qué número cuenta].
> 2. [Nombre] ([x]–[y] s): …
> 3. …
> 4. Cierre ([y]–[N] s): [frase final], fija a la cámara.
>
> **Durante todo el clip:** un tubo brillante por una curva CatmullRom une las escenas y se va dibujando con la historia, con la cabeza más brillante. Reparte [esferas/anillos/icosaedros de vidrio con dispersión] y orbes pequeños brillantes para el paralaje, **lejos del camino de la cámara**.
>
> **Acabado:** buffer HDR de medio float con MSAA 4×, bloom **solo en lo más brillante** (umbral alto), tone mapping [neutral | ACES] y un pase final con grano de película suave, viñeta suave y aberración cromática muy leve. Haz clamp de todo lo que entre en `pow()` para que no salga NaN. Usa shaders donde convenga.
>
> Que quede **profesional y elegante**: imagina que es el showreel con el que te juegas el trabajo de motion graphics de tus sueños.
>
> **Verificación antes del render completo:** saca un fotograma fijo de cada escena ([Camino B]: `npx remotion still … --gl=angle`), míralos y corrige solapes, texto pequeño o cortado, objetos que tapan el texto y fotogramas negros o NaN. Solo entonces renderiza el clip entero.

Si no hay idea cerrada: «Propónme **tres ideas en texto** para un gráfico 3D de [tema] en este estilo; yo elijo una y luego me la haces con el formato de arriba».

### 5 piezas premium para probar primero

1. **Globo holográfico de ruta de viaje** (su prompt 3 adaptado): continentes de puntos, el viaje del vídeo como arcos de círculo máximo con estela y cabeza brillante, ciudades con etiqueta proyectada, contador de km y horas. Para viajes. Ya tenemos `world-atlas` y `topojson-client` en `estudio/`.
2. **Tarjetas de vidrio con cifras**: dos o tres paneles de vidrio esmerilado con una textura de canvas (precio, distancia, tiempo, récord) flotando sobre una cúpula de color, con un contador que sube y la cámara derivando. Para los rótulos de datos de un vlog o un reto.
3. **«En este vídeo» con vuelo de cámara**: los 3–4 capítulos como escenas 3D unidas por el tubo brillante, con latigazo entre ellas y un plano general final con el título. Para la intro o el tráiler.
4. **Marcador de reto en metal líquido** (como su demo 2): barras metálicas con reflejo en el suelo y luces de borde naranja y azul que crecen hasta el resultado, y la cifra final en 3D extruida. Para retos y días de entreno.
5. **Explicador en arcilla pastel** (como su demo 3): objetos que aparecen con disolución de bordes brillantes, nubes de esferas agrupadas con etiquetas y una burbuja fresnel que señala la respuesta. Para explicar un proceso en 15 s, o una ficha de especie en Reino Selva.

---

## 9. Dudas

- **Herramienta exacta:** no se ve si usa Claude Code, la API u otro agente. Por lo que pide (Playwright, ffmpeg, mirar fotogramas), tiene que ser un agente con terminal; lo más probable es Claude Code.
- **Tiempo de render y máquina:** no lo dice. Tampoco si el Chromium sin ventana pintaba con GPU o con SwiftShader. Habrá que medirlo nosotros con la RTX 4060.
- **Proyecto y versiones:** no enseña la estructura de archivos ni la versión de three.js. Lo de Vite sale solo de la URL `localhost:5173` del esquema, que además puede ser una ilustración.
- **Prompts que faltan:** no enseña los de la demo 2 (metal líquido, vertical) ni la demo 4 (red neuronal en semitono). Lo de esas dos sale solo de mirarlas.
- **Montaje:** no explica en qué editor junta las demos con su cámara, ni si las tarjetas con la cara también salen del código. Dice (8:31) que todos los gráficos del vídeo usan «este proceso», pero no lo enseña.
- **Coste:** multiplica 37.000 tokens por el precio de salida, así que es de suponer que son tokens de salida; no dice cuántos de entrada ni cuántas iteraciones. El «≈5 ¢ con suscripción» y los «400 vídeos a la semana» son cálculos suyos que no explica (el contador pasa por 264 antes de quedarse en 400).
- **Nombres de modelos:** whisper transcribe «Sonic 5.5» y «Astra 6». Lo primero es probablemente Sonnet 5.5; lo segundo no se sabe. En pantalla solo sale «Opus 5.5».
- **WebGL en nuestro Remotion:** MapLibre no llegó a cargar en render en `estudio/` (timeout de delayRender, apuntado en `MapaSatelite.tsx`). Antes de apostar por el camino B hay que probar que `@remotion/three` con transmisión y bloom renderiza bien con `--gl=angle`.
- **Transparencia:** sus demos son opacas. No sabemos qué tal quedan el bloom y el tone mapping con alfa en nuestras capas ProRes 4444; hasta probarlo, mejor piezas a pantalla completa.
