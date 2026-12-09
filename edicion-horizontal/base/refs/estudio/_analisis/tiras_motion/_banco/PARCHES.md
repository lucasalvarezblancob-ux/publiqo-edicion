# PARCHES — motion-banco (2026-12-09)

Cambios hechos en las copias LOCALES del código porque algo fallaba. Original de cada archivo tocado en
`out/motion-banco/trabajo/originales/`. Nada tocado en `.claude/skills/` ni en `~/Projects/`.

## P1 · `herramientas/comparar_color.sh` — no encuentra sus propias capturas en Git Bash (Windows)
- **Qué fallaba** (al comprobar el color tras `sdr.py`, con la carpeta temporal de serie de Git Bash):
  ```
  $ bash ../../herramientas/comparar_color.sh ../../bruto/motion-banco/IMG_5102.MOV trabajo/sdr/IMG_5102/282_997.mp4 "12" 9.4
    File "C:\Users\Lucas\Desktop\Horizontal\herramientas\.venv\Lib\site-packages\PIL\Image.py", line 3654, in open
      fp = builtins.open(filename, "rb")
  FileNotFoundError: [Errno 2] No such file or directory: '/c/Users/Lucas/AppData/Local/Temp/comparar_color/bruto_12.png'
  ```
- **Causa**: `OUT="${TMPDIR:-/tmp}/comparar_color"` queda en forma POSIX (`/c/Users/…`; `$TMPDIR` de Git Bash). mpv sí escribe
  las capturas (Git Bash convierte la ruta en sus argumentos), pero la ruta va también DENTRO del código de `python -c "…"`,
  donde Git Bash no convierte nada, y Python de Windows no entiende `/c/…`. No es del estilo motion: le pasa a cualquier
  vídeo con bruto HDR en Windows.
- **Cambio** (línea 15):
  - antes: `OUT="${TMPDIR:-/tmp}/comparar_color"; mkdir -p "$OUT"`
  - después: `OUT="${TMPDIR:-/tmp}/comparar_color"; mkdir -p "$OUT"; command -v cygpath >/dev/null 2>&1 && OUT="$(cygpath -m "$OUT")"`
  (en macOS/Linux no hay `cygpath` y no cambia nada). Finales de línea CRLF conservados como en el original.
- **Comprobado**: `t=12 media +0.7 … OK`, `t=180 +0.7 OK`, `t=210 +0.6 OK`, `t=253 +0.7 OK` (copia SDR − bruto, niveles 0–255).

> **Nota (10:24)**: a mitad de sesión el coordinador puso al día el código del estilo (commit 0854e86 del Mac):
> `motion_plan.py`, `paso4_render.py`, `Motion.tsx`, `Graficos.tsx` y `motion.md`. Los parches P2 y P3 van sobre ESA versión;
> sus originales (los del commit 0854e86) están en `trabajo/originales/Motion.tsx` y `trabajo/originales/Graficos.tsx`.
> Todo lo medido antes de las 10:24 se tiró y se rehízo.

## P2 · `estudio/src/comun/Graficos.tsx` — el presentador de TODOS los bloques salía congelado (último fotograma del limpio)
- **Qué fallaba**: dentro de un bloque (`tarjeta`, `partida`, y la vuelta con asentamiento de `pantalla`) el presentador no se
  movía ni decía lo que suena: era una foto fija, la del ÚLTIMO fotograma de su tramo limpio. No hay traza (Remotion no da
  error): se ve en `ver.py` y se mide. Medida, tarjeta en f 890 (recorte de la cara de `trabajo/still/v890.jpg` contra el
  limpio, `cv2.matchTemplate` TM_SQDIFF_NORMED, 0 = idéntico):
  ```
  antes del parche:  v890 tarjeta vs limpio t000 fotograma 890  → 0.101     (no es ese)
                     v890 tarjeta vs limpio t000 fotograma 1139 → 0.0006    (es el último del tramo)
  después:           v890 tarjeta vs limpio t000 fotograma 890  → 0.0007
                     v890 tarjeta vs limpio t000 fotograma 1139 → 0.0976
  ```
  En la pantalla partida se veía a ojo: manos juntas y quieto de f 2055 a f 2286, y en f 2287 (ya sin capa) salta a
  manos abiertas.
- **Causa**: `Base` (y `Clip`) pintan `<OffthreadVideo startFrom={it.desde}>`, con `desde` = fotograma del limpio en que
  EMPIEZA la pieza (`fuentes_base` de motion_plan.py). `OffthreadVideo` suma a `startFrom` el fotograma de su secuencia,
  pero `CapasBase` pinta las piezas motion sin `<Sequence>`: el fotograma es el ABSOLUTO del vídeo. Pide el fotograma
  `desde + F` en vez de `desde + (F − f0)` (tarjeta: 874 + 874 = 1748 de un archivo de 1140) y Remotion se queda en el último.
  Le pasa igual a la pieza `clip` (no usada aquí).
- **Cambio** (línea 236):
  - antes: `if (TIPOS_MOTION.has(it.t)) return <PiezaMotion key={k} f={f} dur={dur} it={it} />;`
  - después: `if (TIPOS_MOTION.has(it.t)) return <Sequence key={k} from={it.f0} durationInFrames={dur} layout="none"><PiezaMotion f={f} dur={dur} it={it} /></Sequence>;`
  (`Sequence` ya estaba importado; `layout="none"` no añade ninguna caja; las piezas siguen usando `f`, no `useCurrentFrame`).
- **Comprobado**: la medida de arriba; a ojo en `ver.py` 890, 1820, 2100, 2270 (gesticula y cambia de un fotograma a otro); y
  en el VÍDEO FINAL, el recorte de la tarjeta contra el limpio de f − 3 a f + 3 da el mínimo en su fotograma:
  f 930 → 0,00055 (929: 0,0022; 931: 0,0021); f 1000 → 0,00057 (999: 0,022; 1001: 0,016). La sincronía de labios con la voz
  no se ha medido aparte: sale de que limpio, montaje y audio comparten fotograma.

## P3 · `estudio/src/comun/Motion.tsx` (`Base`) — en el blur cut se veía un marco nítido alrededor del plano desenfocado
- **Qué fallaba**: en los 6 f en que el presentador se desenfoca antes del corte (bloque `pantalla`), la capa no era opaca
  en los bordes y debajo asomaba el montaje nítido. Alfa de la capa (`trabajo/still/s816.png`, a media resolución; 255 = opaco):
  ```
  f 814: fila central, x = 0, 1, 2, 5, 10 px → 150, 192, 222, 253, 255 ; esquina 88
  f 816: fila central, x = 0, 1, 2, 5, 10 px → 137, 157, 176, 220, 251 ; esquina 74
  ```
  A 1080p: en el borde, un 46 % del plano nítido, que se va en ≈20 px (el doble en la vuelta si el bloque lleva
  `"asienta": False`: con asentamiento el plano va a ×1,245 y el borde cae fuera del cuadro).
- **Causa**: `filter: blur()` de CSS sobre el plano a cuadro entero mezcla el borde con transparente.
- **Cambio** (dentro de `Base`; solo cuando la caja es el cuadro entero, la tarjeta no cambia):
  - antes: ``const filtro = [c.blur > 0.05 ? `blur(${(c.blur * u).toFixed(2)}px)` : "", …]``
  - después: el desenfoque a cuadro entero va por un filtro SVG propio de la pieza (`url(#mbase<f0>)`):
    `<feGaussianBlur stdDeviation edgeMode="duplicate"/>` + `<feFuncA type="discrete" tableValues="1 1"/>` (alfa a 1; el color
    sale renormalizado), con región 0/0/100 %/100 % y `colorInterpolationFilters="sRGB"`. 3 líneas (diff en el propio archivo
    contra `trabajo/originales/Motion.tsx`).
- **Comprobado**: `s816.png` y `s1811.png` salen opacas enteras (PNG sin canal alfa); el desenfoque es el mismo (diferencia
  media con el limpio desenfocado a σ 10 px: 0,78 niveles de 255, igual en el borde, 0,75) y el color no se mueve
  (media BGR 83,7/107,5/136,1 frente a 83,0/107,3/135,0 del limpio).

## Encontrado y NO parcheado (para decidir en el Mac)
- `timing_textos.py --todo` dice «0 textos, 0 con aviso»: no conoce las piezas `m_*`. En el estilo motion la comprobación de
  «cada texto en su palabra» no existe; aquí se ha hecho a mano con `trabajo/linea.json`, `ver.py` y PIEZAS.md.
- `Sello` no respeta `sin_salida`: usa `salida(f, dur, u).o` siempre, así que dentro de un bloque que vuelve por corte se
  funde 6 f ANTES del corte mientras la captura aguanta (f 1011–1016; motion.md § 2.3 dice que la pieza dura hasta el corte).
- `paso4_render.limpio()`: (1) es reanudable y en Windows COPIA a `estudio/public/<slug>/limpio` sin pisar lo que haya: si
  cambia el EDL o el plan, se queda el limpio viejo aunque se borre `trabajo/limpio` (hay que borrar también la copia de
  `public/`); (2) no hay orden para sacar solo el limpio, y `ver.py` lo necesita antes de `capas` (aquí:
  `python -c "import sys; sys.argv=['paso4_render.py']; import paso4_render as p; p.limpio()"`).
- `Palabras` pinta la palabra tal como viene de la transcripción, con su puntuación: la clave a ×2,2 sale «EXTREMO.» con punto.

---

# v2 (código eb7f05d, 2026-12-09)

P1, P2 y P3 ya vienen en la plantilla. De «Encontrado y NO parcheado» quedan resueltos por el Mac y comprobados aquí (V2.md):
`timing_textos.py` conoce las piezas `m_*`; `Sello` respeta `sin_salida`; `paso4_render.py limpio` existe y la copia de
`estudio/public/<slug>/limpio` se rehace; `Palabras` sin punto final. Originales de esta pasada en `trabajo/originales_v2/`.

## P4 · `herramientas/montaje/timing_textos.py` — falso «ANTES» en la etiqueta de `cifra`
- **Traza** (literal, `timing_textos.py --todo`):
  ```
  [m_cifra] 0:01.93–0:04.03 (2.1 s) f58  «HORAS»
     voz:    a(-1.1) cómo(-1.0) resetear(-0.8) tu(-0.4) mente(-0.3) en(-0.0) ▶ 24(+0.0) horas,(+0.6) sin(+1.0) app(+1.4) raras,(+1.6) sin(+2.1) ■ hacks(+2.3) y(+2.8)
     ⚠ ANTES: «horas,» suena 0.6 s después de que se lea el texto
  ```
- **Causa**: `_motion()` mira la etiqueta de `m_cifra` desde el f0 de la pieza; el item lleva `etiqueta_en: 17` (la etiqueta
  entra en f 75, en «horas»; medido en la capa: 76 → 80) y no se usaba. Las demás piezas sí usan su `texto_en` / `titulo_en`.
- **Antes → después** (línea 70):
  ```python
  elif t == "m_cifra": pon(it.get("etiqueta") or it.get("arriba"))
  elif t == "m_cifra": pon(it.get("etiqueta") or it.get("arriba"), it.get("etiqueta_en", 0) if it.get("etiqueta") else 0)
  ```
- **Comprobado**: `[m_cifra] 0:02.50–0:04.03 (1.5 s) f75 «HORAS» … horas,(-0.0) ▶`, sin aviso; «30 textos, 21 con aviso» (antes 22).
  Salidas en `trabajo/timing_textos_v2.txt` (sin parche) y `trabajo/timing_textos_v2_con_P4.txt`.

## Encontrado y NO parcheado en la v2
- `timing_textos.py`, PEGADO entre piezas del MISMO bloque: 24 avisos «coincide con» entre las 4 píldoras y las 6 filas de la
  lista (van juntas a propósito, cada una en su zona), y 1 «entra 0.00 s después de «IMPOSIBLE»» entre el sello (dentro de la
  tarjeta, se va con su corte) y el rótulo que entra con ese corte sobre el presentador. Falsos los 25.
- `timing_textos.py`, COLA: una pieza `pildoras` da el mismo aviso una vez por píldora (6 veces «se va 1 fotogramas antes del corte»).
- `paso3_plan.py` + `fijos_motion`: al fijar a ×1,0 la tarjeta y la partida se desplaza la alternancia de escalas del resto,
  y el plano de la vuelta con ASENTAMIENTO (1810–1908) queda a ×1,22 con un corte a ×1,0 22 f después de asentarse. No es un
  fallo (nada se rompe; la cabeza no se corta), pero el asentamiento debería acabar en el encuadre natural: propuesta, que
  ese plano sea «fijo» también (V2.md § h).
- `paso4_render.py capas`: 169 s (v1: 161 s). El cambio «el presentador tapado no pide fotogramas» no se nota en el tiempo
  en este equipo; no he medido cuántos fotogramas pide.
