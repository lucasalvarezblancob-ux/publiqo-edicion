# Demo 3D «IRONMAN 70.3 MALLORCA»: vía B (Remotion + @remotion/three)

Composición de Remotion 4.0.539 (la misma versión que `horizontal/estudio`) con `@remotion/three` 4.0.539, `three` 0.187,
`@react-three/fiber` 9.8.2 y el `EffectComposer` de los addons de three. Proyecto aparte, sin tocar el estudio de Lucas.

- `nuestro.mp4`: 1920×1080, 30 fps, 450 fotogramas (15 s), H.264 CRF 20, yuv420p, bt709 (matriz, primarias y curva), sin audio.
- `hoja.jpg`: 10 fotogramas a 0,75 / 2,25 / 3,75 / … / 14,25 s (de izquierda a derecha y de arriba abajo).
- `trabajo/`: fotogramas de control (escenas, latigazos, prueba de vidrio) y `render.log`.
- `codigo/`: el proyecto (sin `node_modules`; `npm install` lo reinstala).

## Render

| | |
|---|---|
| Máquina | Apple M5, 24 GB |
| Comando | `npx remotion render Ironman703 ../nuestro.mp4 --gl=angle --concurrency=3` (el resto va en `remotion.config.ts`) |
| Tiempo total | **46,2 s** (bundle + 450 fotogramas + codificación) → **0,10 s por fotograma** |
| `--gl` | `angle` |
| UNMASKED_RENDERER | `ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)`, WebGL2 → **GPU**, no SwiftShader |
| Still suelto | ~0,45 s por fotograma con angle; con `swangle` (CPU, SwiftShader) ~4,8 s por fotograma |
| Determinismo | el mismo fotograma renderizado dos veces da el mismo PNG (MD5 idéntico) |

Prueba de backends con un panel de vidrio + bloom (`PruebaVidrio`): `angle` ✅ (GPU Metal), `swangle` ✅ (CPU, 10× más lento),
`angle-egl` ❌ y `vulkan` ❌ («Error creating WebGL context»).

## Lo que falló por el camino (importante para la skill)

1. **El navegador de Remotion no sirve en este Mac.** El `chrome-headless-shell` 157.0.8080 que descarga Remotion 4.0.539 no
   dispara nunca `requestAnimationFrame` (probado a mano con una página en blanco, con cualquier `--gl`). Resultado: hasta una
   composición vacía da timeout en «Waiting for root component to load». El headless shell 156 de Playwright
   (`~/Library/Caches/ms-playwright/chromium_headless_shell-1248`) y el Chrome normal sí van. Está fijado en
   `remotion.config.ts` con `Config.setBrowserExecutable` (variable `NAVEGADOR` para cambiarlo). **Muy probablemente es la
   misma causa del timeout de MapLibre en `estudio/`** (MapLibre también depende de rAF). Con ese navegador Remotion avisa de
   que no tiene la captura por memoria compartida y usa capturas codificadas: funciona igual.
2. **`@react-three/postprocessing` da el primer fotograma de cada pestaña en negro.** Crea el composer en un `useEffect` +
   `setState`, y el `advance()` que hace `ThreeCanvas` llega antes. Lo cambié por un posproceso propio (`src/demo/PostFX.tsx`)
   con el `EffectComposer` de three: se crea en `useMemo` y se pinta en un `useLayoutEffect` en cada fotograma, **sin
   `useFrame`**. Para que el render por defecto de R3F no pise el resultado, fuera de ese pase la escena queda invisible y
   `autoClear=false`. Cadena: render target HalfFloat con MSAA 4× → `RenderPass` → `UnrealBloomPass` (umbral 1,0) →
   `OutputPass` (tone mapping neutral + sRGB) → pase propio con desenfoque de movimiento del latigazo, aberración cromática,
   viñeta y grano (semilla = número de fotograma). Todo lo que entra en `pow()` va con clamp.

## Qué sigue el guion

- Cúpula `BackSide` con `ShaderMaterial` y manchas violeta, azul, verde azulado y un toque naranja; nada de rosa.
- Paneles: `ExtrudeGeometry` de rectángulo redondeado con bevel, `MeshPhysicalMaterial` con transmission 1, roughness 0,4,
  thickness, ior 1,5, dispersion y clearcoat, más un filo blanco fino. RoomEnvironment + PMREM, HemisphereLight y DirectionalLight.
- Paralaje: 26 esferas, anillos e icosaedros de vidrio transparente con dispersión y 90 orbes lima con bloom, colocados con
  `random(semilla)` y rechazados si caen cerca del camino de la cámara, del cono cámara→panel o de los paneles.
- Tubo lima por una `CatmullRomCurve3` que se dibuja con la historia, con la cabeza más brillante (shader con `uProgreso`).
- Cámara: función pura `camara(t)` (deriva orbital lenta dentro de cada escena, latigazo de 9 fotogramas con
  `Easing.inOut(Easing.exp)` y un pequeño arco y giro, y plano general final). La misma función proyecta las cifras HTML sobre
  los paneles, así 3D y texto cuadran siempre.
- Escenas y tiempos del guion: 1,9 KM con ondas senoidales lima tenue; 90 KM con altimetría que se dibuja con la cabeza
  brillante; 21,1 KM con anillo de progreso; 113 KM con 280 confetis instanciados (lima, blanco y azul) con gravedad y
  rozamiento; cierre con velo, «IRONMAN 70.3» en Anton lima, «MALLORCA · 8 MAYO 2027» en Montserrat 800 y píldora de vidrio
  (HTML con `backdrop-filter`) «Mi primer medio Ironman».
- Paneles con entrada con overshoot (`spring`), flotación y giro leve. Texto en HTML por encima del `ThreeCanvas`; Anton y
  Montserrat 800 cargadas con `@remotion/fonts` desde `public/fonts` (woff2 de @fontsource), sin internet.

## Qué no salió como el guion (o quedó peor)

- **Primer fotograma vacío**: en el fotograma 0 todavía no hay panel ni título (entran a 0,05–0,15 s); arranca con el fondo y los orbes.
- **Desenfoque del latigazo con escalones**: son 12 muestras en pantalla, así que en los fotogramas más rápidos se ven los
  bordes de los paneles repetidos en vez de un barrido continuo.
- **Escena 4 sin «PASO 04»**: el guion no da rótulo para la meta; puse «TOTAL» / «META» en el mismo estilo.
- **La estela del tubo se atenúa lejos de la cabeza** (42 % de brillo) para que no cruce detrás de los títulos; en el plano
  general vuelve al 100 %. Aun así, en CORRER se ve el tramo que viene de BICI a la izquierda, por debajo del título.
- **El confeti blanco y el lima rozan el umbral del bloom** en el estallido y se ven algunos destellos.
- **Un anillo de vidrio con dispersión** bajo el panel de META saca un borde verdoso al pasar cerca de la cabeza del tubo.
- **Las cifras no van dentro del vidrio**: son HTML pegadas por proyección (giran un poco con el panel, pero no se deforman en
  perspectiva). En el plano general se apagan para no competir con el título.
- La UI de los paneles no es una textura de canvas como en el tutorial: los gráficos son 3D (tubos y toros con shader) y el texto, HTML.

## Cómo se usaría en la skill

- Un componente por pieza en `estudio/src/comun/` con tres capas: `escena.ts` (funciones puras de `t`: cámara, poses, curvas,
  cifras), `Mundo.tsx` (3D) y `Textos.tsx` (HTML con las fuentes de marca), más `PostFX.tsx` reutilizable. Las cifras, textos y
  nombres de escena salen como props, así que se cambia con datos de cada vídeo y se ve en el Studio.
- Render: `--gl=angle` y concurrencia 3 en Mac; **el navegador por defecto de Remotion 4.0.539 hay que cambiarlo** en este
  Mac (o actualizar Remotion y volver a probar rAF). En Windows con la RTX 4060, `--gl=angle` (Direct3D) y comprobar el
  UNMASKED_RENDERER en el log.
- Verificación: `node render-still.mjs Ironman703 45,150,261,348,426 ../trabajo/s.jpg` saca los stills con el log del
  navegador (sale el renderer) en ~0,5 s cada uno.
- Para insertarlo en el montaje como B-roll opaco a pantalla completa, tal cual; con alfa habría que probar bloom y tone mapping sobre transparente.
