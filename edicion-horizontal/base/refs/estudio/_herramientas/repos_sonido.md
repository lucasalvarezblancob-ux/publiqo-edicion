# Skill de diseño de sonido para Claude (Openverse + real-sfx + earshot): análisis del vídeo de Rodri González

- **Vídeo:** «Le doy a CLAUDE una SKILL de DISEÑO DE SONIDO para mis vídeos»
- **Canal:** Rodri González | Inteligencia Artificial
- **URL:** https://www.youtube.com/watch?v=MGrlCNlssE4
- **Duración:** 6:10 (370,3 s), 1920×1080, 60 fps. Mezcla a −14,0 LUFS integrados, pico −0,8 dBTP.
- **Fecha de análisis:** 2026-12-08
- **Qué se miró:** la transcripción entera, las hojas `min_00…06` e `intro_*`, `sfx.json` y `sfx_hoja_*`, y unos 60 fotogramas a 1080p
  sacados con ffmpeg, recortados y ampliados con PIL en cada momento en que sale un enlace, un repo, el prompt, Claude
  trabajando y la ficha de la skill. También tiras de fotogramas a 5 y 10 fps de las tres demos. Los espectrogramas son
  propios, hechos con librosa en tramos cortos: de la mezcla completa en la animación, porque ahí no hay voz, y de
  `stems/no_vocals.wav` más la mezcla en el reel y en el anuncio. Los niveles están medidos con numpy sobre la mezcla y los stems.
  Fotogramas y espectrogramas guardados en `Horizontal/refs/estudio/_analisis/2026-10-25_le-doy-a-claude-una-skill-de-diseno-de-sonido-para/detalle/`.
- **Ojo:** las demos se oyen a través de la grabación de pantalla, con el volumen de su Mac. Los dBFS absolutos de las
  demos no son los del archivo original. Las diferencias entre un efecto y otro, y entre efecto y voz dentro de una misma
  demo, sí valen.
- **Ojo 2:** `audio.json` marca «música» de 4:33 a 4:40. No es música: son los efectos de la animación. La música real de
  su propio montaje, en la intro y en el cierre, está muy baja y `audio.json` no la detecta (ver el apartado de su montaje).

---

## El flujo de la skill, paso a paso

1. **Los tres enlaces** (0:16–0:58). Un Google Doc, «AI SFX», con esto (leído a 1080p a las 0:30):
   - `Openverse API : https://api.openverse.org/v1/`
   - `Real SFX : https://github.com/Clipwing/skills/tree/edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e/skills/real-sfx`
   - `earshot : https://github.com/Leonxlnx/earshot`
2. **Su proyecto de partida** (1:41–1:50). Un repo `video-studio` abierto en VS Code con la extensión de Claude Code. Ya tenía
   un sistema de sonido propio: `ASSETS/REFERENCIAS-MOTION`, `ASSETS/SONIDOS`, `tools`, `sfx-map.json`, `ASSETS-LOCAL/rnnoise`,
   `CLIENTES/…`. Claude lo llama después «tu sistema de sonido (… `libreria.py`)». Rodri remite a un vídeo anterior suyo
   sobre «Vibe Editing».
3. **Pegar los enlaces y dictar el prompt** (2:18–2:47). Sesión «Nuevos vídeos de Rodri», modelo **Opus 5.5 Medium**,
   permisos en **Auto**. El prompt, literal, está más abajo.
4. **Claude investiga antes de instalar** (2:48–3:20). Su primer mensaje dice: «Antes de instalar nada, descargo los dos repos en
   carpetas aisladas y leo qué hacen. También compruebo la API de Openverse y miro tu sistema de sonid[o … tapado por la
   cámara …] `libreria.py`).» Luego un `Bash · Clone both skill repos into isolated folder` con
   `S=/private/tmp/claude-501/-Users-rodrigo-video-studio/147bfd74-f1e9-472f-80e7-c4c89c378516/scratchpad/sfx-src && rm -rf $S && mkdir -p $…`
   (el resto lo tapa la cámara).
5. **Unifica y aplica.** No se ve el trabajo. Corta a «después de un ratillo». Lo que se sabe sale de las pantallas de las 5:19:
   - Sobre el último vídeo, el reel «R21 – 15 HERRAMIENTAS DE IA GRATIS DE GOOGLE – NICK», hay versiones:
     `R21 – … NICK v3 SONIDO 4K HLG.mov`, la «primera versión con el motor nuevo», y `… v4 SONIDO 4K HLG.mov`, con «más efectos
     y algo más altos». También habla de una «v2 del sonido antiguo».
   - Sobre una animación, en la carpeta `EDITADOS/PRUEBA SONIDO`, están `ANIMACION – SIN SONIDO.mp4` y `ANIMACION – CON SONIDO.mp4`,
     esta «con los efectos de la versión que te gustó y el tecleo de iPhone «Typing on an iPhone»».
   - Sobre unos anuncios de un cliente: «Escala tu centro», el anuncio de María.
6. **Guardarla y publicarla** (5:17–5:36). Último prompt, literal: «Vale. ahora guarda esta skill y crea ficha en archivo.syncralabs.es
   (rodri-recursos) para compartirla con mi comunidad». Resultado: la página **archivo.syncralabs.es/r/skill-diseno-sonido**.
   La ficha dice, literal:
   - Etiquetas: SKILL · ZIP · CLAUDE CODE · OPENVERSE
   - «Skill: diseño de sonido para vídeos»
   - «Claude pone los efectos de sonido de tus reels y animaciones en el fotograma exacto, los mezcla y te dice si están bien.»
   - «Skill + motor de mezcla, ZIP listo para instalar» · botón «Descargar skill ↓»
   - «Qué incluye»:
     - «**Efectos con licencia.** Busca y baja sonidos de Openverse solo con licencias que te dejan usarlos en tus vídeos (CC0 y
       CC BY), y te prepara los créditos para la descripción.»
     - «**Cada sonido en su sitio.** Le pasas lo que aparece en pantalla y en qué segundo. Coloca cada efecto por el momento en
       que se oye y no por donde empieza el archivo.» La última línea sale cortada por abajo, pero se lee.
   - La web lleva arriba «AI Operator ← Biblioteca … Biblioteca · Newsletter · Ver programa · Salir». Parece una zona con sesión
     iniciada de su comunidad (ver Dudas).

**Cómo se instala, según el vídeo (literal):** «os voy a dejar todo esto completo en una skill única para que simplemente tengáis que
copiar un único enlace, pasárselo a Cloud y que desde ya lo podáis implementar» (1:32). Y luego: «os voy a dejar por aquí abajo en la
descripción esta skill de diseño de sonido para vuestros vídeos para que simplemente la podáis descargar» (5:24). No enseña ningún
comando de instalación. La instalación la hace Claude a partir de los enlaces.

**Tiempo y coste:** no dice ni un tiempo ni un precio. Lo que se ve:
- Opus 5.5 Medium.
- El aviso «Idle 9h 14m. The prompt cache has likely expired, so your next message will re-cache about 716k tokens.» La sesión ya
  llevaba unos 716 k tokens de contexto.
- Uso de la cuenta: «Session (5hr)» del 12 % (2:28) al 24 % (5:19), y «Weekly (7 day)» del 78 % al 80 %. Había otra sesión activa
  («Active · 2»), así que no todo es de esta tarea.

---

## Cada repo o herramienta

### Openverse (API)

- **URL:** `https://api.openverse.org/v1/`. En Google (0:34–0:50) sale «Openverse: Openly Licensed Images, Audio and More — Search over
  800 million free and openly licensed images, photos, audio, and other media types for reuse and remixing.» y la entrada
  «Openverse API — Openverse is a search engine for openly-licensed media.»
- **Qué hace, según él:** «una página libre de derechos en las que tenemos distintas imágenes, audios, efectos de sonido y todo para
  utilizar en diseños, y lo que pasa es que Openverse tiene una API. Entonces vamos a utilizar esta API y vamos a dársela a Claude
  para que pueda coger los mejores efectos de sonido, imágenes, etc.» (0:24–0:57).
- **Demo:** ninguna propia. No se ve la web de Openverse ni la documentación de la API, solo el resultado de Google.
- **CPU o GPU:** no aplica, es una API web. **Coste:** no se dice.
- **Licencias:** la ficha de la skill unificada filtra **CC0 y CC BY** y «te prepara los créditos para la descripción».
- **Lo malo:** no cuenta nada.

### real-sfx (Clipwing/skills)

- **URL:** `github.com/Clipwing/skills/tree/edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e/skills/real-sfx`. Es una carpeta dentro del repo
  `Clipwing/skills` (rama/commit `edbefcb`), leída a las 1:02.
- **Qué hay en pantalla:** el repo tiene `.github`, `packages`, `scripts`, `site`, `skills/` y, dentro, `hyperframes-to-after-effects` y `real-sfx`.
  `real-sfx/` contiene `evals/`, `references/`, `scripts/`, `tests/`, `vendor/`, `README.md`, `SKILL.md`, `config.example.json` y `config.json`.
  Todo es del mismo commit, «feat: add real-sfx skill», de **lstparrot**, «4 days ago». Abajo asoma el título del README,
  «real-sfx», pero no su contenido.
- **Qué hace, según él:** «este repositorio en GitHub que lo que tiene aquí son distintos efectos de sonido. Es una skill para dársela a
  Claude. […] En este caso la capacidad de implementar efectos de sonido reales en nuestras ediciones.» (0:57–1:20).
- **Demo:** ninguna propia. **CPU/GPU, coste y licencia:** no se dicen. **Lo malo:** nada.

### earshot (Leonxlnx/earshot)

- **URL:** `github.com/Leonxlnx/earshot` (leído a las 1:24). Public. Watch 6 · Fork 171 · Star 2.8k. Rama `main`, 6 branches, 3 tags,
  40 commits, último commit «release: 0.4.0» de Leonxlnx y claude, «591fa3e · 3 days ago».
- **About:** se ve «Ears for coding agents: let AI hear[…] review and make sound. CPU-onl[…] open source.» (la cámara tapa los finales).
  Entero, según el análisis de Benjamín Cordero (`repos_animacion.md` § 10): «Ears for coding agents: let AI hear, review and make sound.
  CPU-only, open source.» Topics: ai-agents, audio, claude-code, mcp, sound-design. **MIT license.** Release «earshot 0.4.0: the
  sound o…» (Latest). Carpetas: `docs`, `earshot`, `eval` («eval: the replication benchmark»), `skills`, `tests`. Archivos:
  `.gitattributes`, `.gitignore`, `CHANGELOG.md`, `LICENSE` y `README.md`, más `pyproject.toml`, que indica que es Python.
- **Qué hace, según él:** «otro repositorio de GitHub que hace exactamente lo mismo y ante una serie de skills va a darle a Claude la
  habilidad de meter esto en nuestras ediciones» (1:20).
- **Demo:** ninguna propia en este vídeo.
- **CPU o GPU:** **CPU-only**, según el About.
- **Coste, tiempo:** no se dicen aquí. En el vídeo de Benjamín: 57 s en Mac, US$0.
- **Licencia:** el código es MIT. Las licencias de los sonidos no se dicen.

### La skill unificada «diseño de sonido para vídeos» (la de Rodri)

- **Qué hace (ficha):** pone los efectos «en el fotograma exacto, los mezcla y te dice si están bien»; Openverse con CC0/CC BY y
  créditos; colocación por el momento audible del sonido; «Skill + motor de mezcla».
- **Entradas que pide:** «Le pasas lo que aparece en pantalla y en qué segundo», es decir, una lista de eventos visuales con su tiempo.
- **Demos:** las tres de abajo (reel 3:22–4:07, animación 4:12–4:42, anuncio 4:52–5:12).
- **CPU/GPU, coste:** no se dicen. **Lo malo, según él:** «Obviamente aquí cosillas que mejorar todavía, se podría mejorar incluso más,
  esto ya os lo voy a dejar a vosotros» (4:43). Del primer intento propio dice «ya tiene algunos efectos de sonido, vale, pero
  tampoco es nada del otro mundo» (3:40).

---

## El prompt (≈2:26), literal

Mientras lo dice (2:25–2:46), en la caja solo están los tres enlaces. El texto aparece de golpe, dictado con el micro de la caja, entre
**2:46,9 y 2:47,0**. Se lee entero en el fotograma de las **2:47,40** (fotograma 10044 a 60 fps): `detalle/f_0247_prompt.png` y el recorte
`detalle/c_0247_prompt_texto.png`. Se envía a las ~2:47,5. Es la caja completa, sin scroll:

```
Openverse API : https://api.openverse.org/v1/

Real SFX :
https://github.com/Clipwing/skills/tree/edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e/skills/real-sfx

earshot : https://github.com/Leonxlnx/earshot

Como sabes, ahora mismo el diseño de efecto de sonido de nuestro Claude bastante malo y lo que quiero es que instales cada una de estas skills, las unifiques, incluyendo el uso de la API de Openverse, para crear una skill unificada de diseño de sonido y que implementes en nuestro último vídeo esta skill.
```

Se lee todo; no hay partes ilegibles. «de nuestro Claude bastante malo», sin «es», está así en pantalla. Modelo: Opus 5.5 (Medium).

---

## Antes y después

Hay tres demos. La que de verdad es antes/después, el mismo material sin y con sonido, es la **animación**. El reel compara su
versión vieja con la de la skill. El anuncio solo tiene el «después».

### 1. La animación (la demo principal)

Es una animación UI vertical, sobre fondo crema, de una IA que agenda una cita. Termina con «listo.».

- **Sin sonido:** de 4:16,2 a 4:24,0. Su voz («…sin ningún tipo de efecto de sonido») sigue hasta las 4:18,8. Desde ahí hasta las 4:24,6
  solo queda el ruido de sala, a −48 dBFS RMS. **Ningún efecto**, confirmado en el espectrograma (`detalle/esp_anim_sin.png`).
- **Con sonido:** de 4:33,8 a 4:41,0 (7,2 s). Su voz acaba a las 4:33,4 y vuelve a las 4:42,0 («¿Vale?»). En medio no hay voz, ni música,
  ni ambiente: los efectos van solos, con silencio digital entre algunos.
  Espectrogramas: `detalle/esp_anim_con.png` (todo), `esp_anim_con_a.png`, `esp_anim_con_b.png`, `esp_ticks_toggle.png` y `esp_golpe_ding.png` (zooms).
  Fotogramas: `anim_con_10fps_4m33.png`.

Niveles: «pico» es el pico de muestra y «RMS50» el máximo RMS en 50 ms, los dos en dBFS de la mezcla. Como referencia, la voz de
Rodri justo antes y después da una mediana de −15,9 / −16,9 dBFS (RMS en 0,4 s). Fotograma a 60 fps.

| # | Evento visual (lo que se ve) | Sonido (lo que hay en el espectrograma) | Tipo | mm:ss.ff (fotograma) | Pico / RMS50 | vs. voz |
|---|---|---|---|---|---|---|
| 1 | Aparece un punto negro en el centro (4:33,90) | raya vertical finísima de arriba abajo con una resonancia hacia 800 Hz, 60 ms | **pop** | 4:33.87 (16432) | −4,2 / −14,5 | ≈ voz |
| 2 | El punto se estira hasta ser la barra de búsqueda (4:34,30–4:34,50) | mancha ancha de ruido que **sube** de −38 a −20 dB, de 4:33,95 a ~4:34,45, y se queda debajo como cola | **whoosh que sube** (mini riser) hacia la barra | 4:33.95 → 4:34.45 (16437) | −5,2 / −14,0 | ≈ voz |
| 3 | Se escribe «agenda una cita» letra a letra (4:34,60–4:35,80) | unos 15 clics seguidos, cada uno una raya vertical con un tono hacia 1,5–2 kHz; uno por tecla | **teclado** de iPhone («Typing on an iPhone») | 4:34.60 → 4:35.87 (16476–16552) | −1,6 / −14,0 | ≈ voz |
| 4 | Se pulsa enviar y la barra se desvanece (4:35,80–4:36,10) | golpe más mancha ancha en 300 Hz–1 kHz que se apaga en 0,4 s | **whoosh corto** de salida | 4:35.88 → 4:36.27 (16553) | −9,7 / −15,6 | ≈ voz |
| 5 | Crece la tarjeta «nueva cita» y entran en cascada sus 3 campos (4:36,20–4:36,90) | **ráfaga de unos 9 ticks** regulares, cada ~0,06 s (≈16/s), con un tono hacia 1,1–1,5 kHz que sube un poco | **ticks en ráfaga**, uno por elemento (CLAP lo llamó «boing») | 4:36.34 → 4:36.87 (16580–16612) | −6,3 / −14,7 | ≈ voz |
| 6 | El interruptor «recordatorio» pasa a ON (4:37,20–4:37,30) | 3–4 transitorios seguidos que suben de 300 Hz a 4 kHz, 0,2 s | **click** de interruptor | 4:37.17 (16630) | −2,2 / −14,0 | ≈ voz |
| — | El anillo de progreso va del 0 % al 100 % (4:37,40–4:38,50) | **silencio digital** | — | 4:37.4–4:38.4 | — | — |
| 7 | El anillo llega al 100 % y se rellena de azul (4:38,50–4:38,80) | grave de 60–200 Hz que **crece** de −45 a −12 dB en 0,4 s y se corta | **golpe grave que crece** (bass swell, «boom») | 4:38.44 → 4:38.88 (16706) | −10,3 / −14,5 | ≈ voz |
| 8 | Aparece el check ✓ (4:38,80–4:39,00) | **rayas horizontales** en ~1,3, 2,7, 4 y 5,5 kHz y por encima de 8 kHz, en dos golpes (4:38,79 y 4:38,93), que se apagan hasta las ~4:40,5 | **ding** de éxito, dos notas | 4:38.79 y 4:38.93 (16727 / 16736) | −5,3 / −16,0 | ≈ voz |
| 9 | La tarjeta encoge hasta quedarse en un punto (4:39,30–4:39,60) | mancha ancha hasta más de 10 kHz, con cuerpo en 200–300 Hz, que se apaga en ~0,6 s | **whoosh** | 4:39.40 → 4:40.0 (16764) | −9,8 / −12,8 | ≈ voz |
| 10 | El punto baja y rebota (4:40,20) | raya vertical con un abanico de armónicos que **bajan** (700 → 300 Hz) | **pop que cae** (bloop) | 4:40.22 (16813) | −3,1 / −13,5 | ≈ voz |
| 11 | El punto se apaga (4:40,80–4:40,90) y entra «listo.» (4:41,00) | raya vertical más un grave de ~200 Hz que se apaga en 0,25 s. **Es el más fuerte.** | **pop / golpe final** | 4:40.73 (16844) | −2,6 / **−7,5** | ~+7 dB sobre el resto |

**Qué cambia:** sin sonido, 7,8 s con solo el ruido de sala («le falta algo, como que no está completa. No transmite absolutamente
nada»). Con sonido hay **11 eventos en 7,2 s (≈ 90 por minuto) más ~15 teclas**. Cada cambio de forma lleva su sonido. Solo el
llenado del anillo queda en silencio, justo antes del golpe y el ding. «Y como vemos pues ya está muchísimo mejor» (4:42).

### 2. El reel «15 herramientas de IA gratis de Google» (versión vieja vs. versión de la skill)

Es un reel vertical con su voz, cortes a tarjetas («1/5 Pomelli», capturas, «3/5», «+10») y textos grandes.

- **Antes**, su versión «trasteando un poquillo»: de 3:32,7 a 3:40,9 (8,2 s). En `no_vocals` solo hay **1 efecto**, un **whoosh** en la
  transición de la tarjeta Pomelli a la captura oscura: 3:39.30–3:40.10, con forma de mancha ancha que sube y cae, grave en 100 Hz,
  pico −12,1 / RMS50 −22,6 dBFS. Es ~6 dB bajo la voz del reel (mediana −16,2). Lo que suena a las 3:41,3 y 3:41,5 son clics de su
  ratón al pausar. Unos **7 efectos por minuto**. `detalle/esp_reel_antes_nv.png`, `reel_antes_fr.png`.
- **Después**, con la skill: de 3:49,4 a 4:07,2 (17,8 s), el mismo arranque desplazado 16,7 s. Es v3 o v4, no se sabe cuál (ver Dudas).
  Ficheros: `detalle/esp_reel_despues_nv1/2.png`, `esp_reel_despues_mix_zoom.png`, `esp_reel_despues_mix_4m01.png` y `reel_despues_fr.png`.

| Evento visual | Sonido | Tipo | mm:ss.ff | Pico / RMS50 (no_vocals) | vs. voz (mediana ≈ −16,5) |
|---|---|---|---|---|---|
| Corte de su cara a la tarjeta «1/5 Pomelli» (3:54,0) | ráfaga aguda, 5–12 kHz, de 0,15 s | **transición aguda** (shimmer/whoosh corto) | 3:54.00 | −13,1 / −31,2 | ~−15 dB |
| Tarjeta Pomelli, a mitad (3:55,6) | raya vertical fina | **click** | 3:55.58 | −24,5 / −40,7 | ~−24 dB |
| Transición de Pomelli a la captura oscura (3:56,0) | rayas en diagonal que **bajan** de 8 kHz a 1 kHz (en la mezcla; demucs lo mandó a «vocals») | **whoosh que baja** | 3:55.90 → 3:56.40 | sin medir (en el stem sale a −57) | — |
| Paso de la lista de herramientas a «3/5» (4:02,9) | dos barridos que se cruzan en X, entre 1 y 3 kHz (en la mezcla) | **whoosh** | 4:02.40 → 4:02.76 | sin medir (en el stem sale a −63) | — |
| Entran los 5 botones «+10» (4:03,7) | ráfaga de transitorios agudos con un tono en ~600–700 Hz, de 0,5 s | **pops en ráfaga** | 4:03.75 → 4:04.25 | −10,2 / **−20,3** | ~−4 dB |
| Corte a su cara con «comenta GOOGLE» (4:05,3) | raya vertical fina | **click** | 4:05.45 | −20,7 / −38,2 | ~−21 dB |

**Qué cambia:** se pasa de 1 efecto a **unos 6 en 17,8 s (≈ 20 por minuto)**: transiciones con whoosh y entradas de elementos con
pops. La voz sigue mandando: los efectos van de 4 a 24 dB por debajo. Rodri: «ya ha metido muchos más efectos de sonido en distintas
partes del vídeo… y la verdad que queda bastante mejor» (4:07). Los iconos que salen alrededor de su cabeza a las 3:49,7 **no**
llevan pop, ni en la versión vieja ni en la nueva.

### 3. El anuncio de María («Escala tu centro»), solo con sonido

De 5:03,0 a 5:12,6 (9,6 s), con su voz. Ficheros: `detalle/esp_anuncio.png` (arriba `no_vocals`, abajo la mezcla) y `anuncio_fr.png`.

| Evento visual | Sonido | Tipo | mm:ss.ff | Pico / RMS50 (no_vocals) | vs. voz (≈ −16) |
|---|---|---|---|---|---|
| Panel de cristal «Facturación»: suben las barras (5:04,6) | pop con tono en ~2 kHz y luego 4 pops agudos seguidos | **pop + pops en ráfaga** | 5:04.53 → 5:04.85 | −13,0 / −26,8 | ~−11 dB |
| Entran la etiqueta «MES RÉCORD» y el texto «su mes RÉCORD» (5:05,4) | raya vertical ancha, de 500 Hz a 10 kHz | **pop/click** de texto | 5:05.37 | −9,5 / −24,6 | ~−9 dB |
| El contador sube de 3.774 € a 33.863 € («45.000 euros») (5:05,8–5:06,2) | rayas horizontales en ~2,1 y 5 kHz con ruido mecánico, 0,45 s | **caja registradora** (cha-ching; ding con ruido) | 5:05.83 → 5:06.28 | −11,4 / −26,4 | ~−10 dB |
| Iconos en la tarjeta «María» (5:07,8) | pop agudo pequeño | **pop** | 5:07.90 | −23,4 / −43,5 | ~−27 dB |
| Entra el texto «APARATOLOGÍA» (5:08,2) | pop agudo pequeño | **pop** | 5:08.27 | −24,4 / −43,4 | ~−27 dB |
| Entra el texto «DIFERENCIARÍA» (5:10,2–5:10,6) | raya vertical de 1 a 8 kHz | **pop** de texto | 5:10.30 | −15,6 / −32,6 | ~−16 dB |
| Panel «Beneficio»: entran las barras (5:11,0–5:11,6) | ráfaga de unos 6 pulsos regulares, de 1 a 8 kHz | **pops en ráfaga** | 5:11.10 → 5:11.57 | −9,6 / −24,6 | ~−8 dB |

Unos **10 eventos en 9,6 s (≈ 60 por minuto)**. Rodri: «como veis pues ya las animaciones tienen efectos de sonido y demás».

### Aparte: el montaje del propio vídeo de Rodri (no lo hizo la skill)

- **Intro (0:00–0:16):** cama musical de acordes sostenidos que cambian cada ~3,5 s (0:03,5, 0:07,3, 0:10,9, 0:15,2), a −35/−40 dBFS
  RMS, unos **20 dB bajo la voz**. Un **golpe grave** (sub, 30–80 Hz) a las ~0:15,6, en el corte a la grabación de pantalla.
  `detalle/esp_intro_nv.png`.
- **Gráfico del cierre «Páginas web · Repositorios · Otras skills»** (5:48–5:51): un **golpe grave** al entrar el gráfico (5:48,05) y otro a
  las 5:51,65, sobre la misma cama baja. Las tres tarjetas entran sin pop propio que se vea. `detalle/esp_outro_grafico_nv.png`.

---

## Niveles y reglas que se deducen

**Qué evento lleva qué sonido** (sale de la animación y se confirma en el reel y el anuncio):

| Evento visual | Sonido que pone la skill |
|---|---|
| Aparece un elemento pequeño (punto, icono, etiqueta, texto que entra) | **pop**: raya fina, 30–60 ms |
| Un elemento cambia de forma o crece hacia su sitio (punto → barra) | **whoosh que sube**, de 0,4–0,5 s, **empezando antes** de que acabe el movimiento |
| Texto que se escribe letra a letra | **teclado**: un clic por letra, en el fotograma de cada letra |
| Algo sale, se envía o encoge (barra que se va, tarjeta que se cierra) | **whoosh** corto, de 0,4–0,6 s, que se apaga |
| Varios elementos en cascada (campos, barras de gráfica, botones) | **ráfaga de ticks/pops**, uno por elemento, ~15/s |
| Interruptor, botón | **click** de 2–4 transitorios |
| Se completa algo (100 %, se rellena) | **golpe grave que crece**, de 0,4 s, en el instante del relleno |
| Éxito / check ✓ | **ding** de dos notas, con cola larga (~1,5 s) |
| Cifra de dinero que sube | **caja registradora** |
| Corte o transición entre tarjetas en un reel con voz | **whoosh** (agudo o que baja) |
| Cierre, el último gesto antes del texto final | **pop/golpe**, el más fuerte de la pieza (+6/+7 dB sobre el resto) |
| Barras de progreso que se llenan | **nada** (silencio) |

**Sincronía:** los transitorios (pop, click, tecla, ding) caen en el mismo fotograma que el cambio, con un margen de ±1–3 fotogramas
a 60 fps. Los whoosh empiezan entre 0,3 y 0,5 s antes de que la forma llegue a su sitio. El pop final va unos 0,27 s antes de «listo.»
(ver Dudas). Es lo que dice la ficha: «coloca cada efecto por el momento en que se oye y no por donde empieza el archivo».

**Niveles:**
- **Sin voz** (animación): todos los efectos van casi al mismo nivel, con RMS50 de −13 a −16 dBFS, a **la altura de la voz** del
  narrador (−16). Hay un único acento final, 6–7 dB por encima. Ni cama ni ambiente: entre efectos, silencio.
- **Con voz** (reel, anuncio):
  - Los efectos grandes (ráfagas de barras, caja registradora, «RÉCORD», «+10») van **4–11 dB bajo la voz**.
  - Los pops de texto, **~16 dB bajo** la voz.
  - Los clics y los pops pequeños, **21–27 dB bajo** la voz.
  - Medido sobre stems de demucs, que pueden quedarse con parte del efecto: tómalo como orientativo.
- La skill **normaliza los efectos entre sí**. Según Claude, la v4 del reel lleva «más efectos y algo más altos» que la v3, así
  que hubo al menos una vuelta para subirlos.

**Cuántos:**

| Tipo de pieza | Efectos por minuto |
|---|---|
| Animación UI sin voz | ≈ 90 (más las teclas) |
| Anuncio con gráficas | ≈ 60 |
| Reel hablado con tarjetas | ≈ 20 |
| Su versión vieja | ≈ 7 |

Cuanto más motion graphic, más densidad. Sobre la persona hablando, casi nada: los iconos alrededor de la cabeza no llevan sonido.

---

## Mi opinión: ¿nos sirve para las animaciones de las referencias motion?

**Sí, como receta. El ZIP, mejor no instalarlo a ciegas.**

1. **La receta de evento → sonido es exactamente la que nos falta para las piezas motion.** Whoosh en transiciones y cambios de forma,
   pop en cada texto o icono que entra, click en botones e interruptores, teclado letra a letra en textos que se escriben, ráfaga de
   ticks para listas y barras en cascada, ding y golpe grave al completar. Encaja con lo que ya tenemos en
   `estudio/public/sonidos/` (41 de serie: `whoosh*`, `pop*`, `click*`, `key-press`, `typing`, `riser`, `ding*`, `impact-bass-*`,
   `caja-registradora*`, `chime`, `sparkle`): no hace falta bajar nada para empezar.
   - **Densidad.** Su densidad (60–90 por minuto) solo vale **dentro de los gráficos** (intro, rótulos animados, cifras, mapas,
     listas). Sobre el habla, nuestra regla de base («un efecto suave pegado a cada gráfico, nunca en cada corte») sigue siendo
     la buena, y la confirma él mismo: sobre su cara apenas pone nada.
   - **Niveles para nuestros vídeos, con voz.** Ráfagas, transiciones y cifras, 6–10 dB bajo la voz. Pops de texto, ~15 dB bajo.
     Clics, ~20 dB bajo. En un gráfico sin voz, los efectos pueden subir a nivel de voz, con un acento final más alto.
   - **Riser en las barras de progreso.** Donde él deja silencio (el anillo del 0 al 100 %), en nuestras referencias pondría un
     **riser** corto que desemboque en el golpe y el ding. Él mismo dice que quedan «cosillas que mejorar».
2. **Con Remotion combina mejor que con la detección.** La skill pide «lo que aparece en pantalla y en qué segundo». En Remotion
   eso no hay que adivinarlo: cada `<Sequence from>`, cada `spring` y cada letra de un texto tecleado tiene su fotograma.
   - **Lista de eventos.** Lo limpio es que cada componente gráfico exporte su lista de eventos (`{frame, tipo}`): entra, sale,
     tecla, check, cifra.
   - **Pista de efectos.** Con esa lista se genera la pista de efectos con `<Audio>`/`<Sequence>`, o se pasa a nuestro `paso5_audio`.
     El efecto se coloca por su **golpe**, no por el inicio del archivo. Los nuestros ya están «recortados al golpe, sin silencio
     inicial», y los whoosh y risers se adelantan 0,3–0,5 s.
   - **Ventaja.** Así el sonido sale de la misma línea de tiempo que la animación y no se descuadra nunca.
3. **Openverse sí lo usaría, para las licencias.** Varios de nuestros sonidos de serie son «publicado como efecto libre» sin licencia
   formal (`CREDITOS.md`). Buscar en la API de Openverse (`api.openverse.org/v1/`) filtrando **CC0 / CC BY** y apuntar el crédito para
   la descripción es justo lo que nos falta. Se haría con confirmación, como con la música: Claude propone y el creador baja.
4. **earshot merece una prueba aparte, como «oídos».** Es MIT y solo CPU, y lo que promete es exactamente nuestro hueco: Claude no oye.
   Nosotros ya lo suplimos con `escuchar_sfx.py` y espectrogramas. earshot añade un banco de ~250 sonidos (según el vídeo de Benjamín)
   y un informe de mezcla con LUFS, eventos y espectrograma. Lo probaría como verificador del render, no como sustituto del montaje.
5. **real-sfx y el ZIP de Rodri: no los conocemos por dentro.**
   - **real-sfx:** en el vídeo solo se ve su árbol de archivos. No se ve qué banco trae ni con qué licencia.
   - **El ZIP:** está en una web de su comunidad, aparentemente con sesión iniciada.
   - **Requisito antes de adoptar nada:** leer el `SKILL.md` y la licencia de los sonidos, como hacemos con cualquier recurso.

---

## Dudas

- **Qué versión del reel es el «después».** Rodri dice «este que nos ha hecho de nuevo con la skill». Claude tenía abiertas la v3
  («primera versión con el motor nuevo») y la v4 («más efectos y algo más altos»). Por cómo suena, bajo la voz y con pocos efectos,
  podría ser la v3, pero no se ve el nombre del archivo.
- **Dos whoosh del reel** (3:55,9 y 4:02,5) se ven en la mezcla, pero demucs los mandó a «vocals». Su tipo es claro (barridos en
  diagonal); su nivel no se pudo medir.
- **Pop de las 5:03,13** (al arrancar el anuncio, raya con tono en ~800 Hz, −32 RMS50): puede ser el clic de su ratón al darle a play.
  Está fuera de la tabla.
- **5:07,9 y 5:08,27:** dos pops muy débiles (−43 RMS50). Están casados con iconos y texto, pero podrían ser restos de la voz. Van a la
  tabla por la forma de raya fina; tómalos con cuidado.
- **El pop final de la animación (4:40,73)** cae 0,27 s antes de que entre «listo.». No se sabe si es para el punto que se apaga o es un
  adelanto intencionado del texto.
- **La ráfaga de ticks (4:36,34)**: por su forma (pulsos regulares a ~16/s con un tono que sube un poco) puede ser una carraca o una
  serie de pops de burbuja. CLAP dijo «boing».
- **El golpe grave (4:38,44)** **crece** en vez de apagarse, así que no es un «impacto» clásico. Lo he llamado golpe grave que crece
  (swell). Podría ser un riser grave muy corto.
- **El tecleo**: se ven unos 15 clics para 15 caracteres («agenda una cita»), pero no los he contado uno a uno contra cada fotograma.
- **earshot**: la cámara tapa el final del About. El texto completo lo he sacado del análisis de Benjamín Cordero, no de este vídeo.
- **real-sfx**: no se ve el README. «Efectos de sonido reales» solo lo dice Rodri; no sé si son grabaciones propias, un banco o una
  descarga.
- **Openverse**: no se enseña ni la documentación ni una búsqueda real con la API. Que filtra CC0/CC BY solo lo dice la ficha de la skill.
- **Tiempos y costes**: no se dice cuánto tardó Claude en unificar ni en aplicar. Lo único medible es el uso de la cuenta (sesión del 12 al
  24 %, semanal del 78 al 80 %), con otra sesión activa a la vez.
- **Niveles absolutos**: las demos se oyen por el altavoz de su grabación de pantalla, así que solo valen las diferencias. En el reel
  y el anuncio, además, los niveles salen de stems de demucs.
- **La web archivo.syncralabs.es**: el menú con «Salir» sugiere que la ficha está detrás de un inicio de sesión. No se sabe si el ZIP es
  de descarga libre.

- **real-sfx, resuelto (2026-12-08, mirado en el Mac):** el repo no tiene licencia, no busca ni descarga sonidos (trabaja sobre una biblioteca tuya) y necesita ffmpeg con drawtext y rubberband. No se sigue con él.
