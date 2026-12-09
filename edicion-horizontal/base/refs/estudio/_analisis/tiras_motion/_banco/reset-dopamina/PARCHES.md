# PARCHES — reset-dopamina (2026-12-09)

Parches mínimos en las copias LOCALES de la carpeta de edición (la skill no se toca). Original de cada archivo en
`out/reset-dopamina/trabajo/originales/`. El código del estilo es el del commit 82e6451 (puesto al día por la coordinación
a media tarea); el parche 2 se volvió a aplicar encima de esa versión. Los parches 5 y 6 salieron de mirar el primer mp4
fotograma a fotograma.

## 1. `herramientas/montaje/dinamica.py` — un V que continúa el plano anterior daba un bote de 12–15 f

- **Traza** (paso3_plan.py, antes del parche): `planos de menos de 0,5 s: [(4910, 12)]` y, en `trabajo/video.json`,
  `4615+60 z1.25 rampa [crea] | 4675+15 z1.0 [aire2] | 4690+102 z1.2 rampa [saturado]`.
- **Causa**: en `planos_de_voz()` toda pieza que no es T (un `V`) va como plano nuevo a ×1,0 y sin deriva. Un `V` que es
  la continuación exacta de la frase anterior (su pausa: mismo bruto, `in` = `in + n` del plano anterior, seguido en el
  montaje) no es un plano nuevo: saltaba de ×1,25 a ×1,0 durante 15 f y reiniciaba la deriva (bote visible).
- **Antes → después**:
  ```python
  if p["k"] != "T" or id(p) in sin_escala:
      vid.append({**base, "in": p["in"], "n": p["n"], "o": p["o"], "z0": 1.0, "z1": 1.0}); continue
  ```
  →
  ```python
  if p["k"] != "T" or id(p) in sin_escala:
      u = vid[-1] if vid else None
      if p["k"] == "V" and u and not u["b"] and u["clip"] == p["clip"] and u["speed"] == p["speed"] == 1.0 and u["in"] + u["n"] == p["in"] and u["o"] + u["n"] == p["o"]:
          u["n"] += p["n"]; continue          # el plano anterior sigue (el aire tras una frase)
      vid.append({**base, "in": p["in"], "n": p["n"], "o": p["o"], "z0": 1.0, "z1": 1.0}); continue
  ```
- **Alcance**: solo cambia un `V` pegado (en el bruto y en el montaje) al plano anterior del mismo bruto a velocidad 1. Los
  demás `V` (acción, fondo de título, ráfagas) van como antes. Original: `trabajo/originales/dinamica.py`.

## 2. `herramientas/montaje/motion_plan.py` — la palabra a palabra se metía en el bloque siguiente

- **Traza** (capas.json, antes del parche): `3152 3243 m_palabras {… "centro": true}` con el bloque siguiente
  `3226 3312 m_base` / `3232 3312 m_lienzo`: la frase seguía 11 f sobre el lienzo del capítulo 3 (y paso3 había dicho
  `AVISO MOTION: «palabras» en 105.1 s seguía 0.1 s dentro del bloque siguiente: se recorta a su entrada`).
- **Causa**: una pieza sobre el presentador se recorta a la entrada del bloque siguiente, pero después la pieza `palabras`
  alarga su final a «última palabra + 0,5 s» (`it["f1"] = max(...)`) sin volver a mirar ese límite. En la versión 82e6451
  sigue igual (solo se salta el alargue si ya lleva `sin_salida`), y el «se va con el corte» de paso3 solo actúa si el
  exceso es ≤ 0,4 s, y deja la pieza sobre los 6 f de desenfoque.
- **Antes → después** (sobre 82e6451):
  ```python
  if not it.get("sin_salida"): it["f1"] = max(it["f1"], int(round(L.palabras[i1]["o1"])) + F(0.5))
  ```
  →
  ```python
  if not it.get("sin_salida"): it["f1"] = max(it["f1"], int(round(L.palabras[i1]["o1"])) + F(0.5))
  if not b:      # sobre el presentador: el alargue de lectura no puede meterla en el bloque siguiente
      sig = min((b_["ini"] for b_ in bloques if b_["ini"] > f0), default=None)
      if sig is not None: it["f1"] = min(it["f1"], sig)
  ```
- Originales: `trabajo/originales/motion_plan.py` (82e6451, sin parche) y `motion_plan_antes_de_82e6451.py` (la versión
  anterior, sin parche). La copia local con el parche viejo que guardó la actualización está en
  `herramientas/.respaldo_local/2026-12-09_122939/`.

## 3. No es código: transcripción rehecha por segmentos

- **Traza**: `paso0` (Whisper con VAD) se saltaba las repeticiones y daba tiempos corridos («pero@27.18-34.72»,
  «24@96.84»…); `frases.py` y `paso1_alinear.py` no encontraban varias frases.
- **Arreglo**: `trabajo/aux/segs.py` (segmentos de voz por energía + Whisper por segmento, en CPU: con CUDA un script
  suelto falla con `Library cublas64_12.dll is not found`) y `trabajo/aux/meter_segs.py`, que reescribe
  `bruto/reset-dopamina-analisis/transcripcion/IMG_5102.w.json` (zonas 53–123 s y 229,8–256 s) e `IMG_5103.w.json`
  (entero). Originales en `trabajo/originales/IMG_510x.w.json`.

## 4. No es código: captura con Chrome sin cabeza

- **Traza**: `chrome.exe --headless=new --screenshot=…` no escribía el archivo; con registro:
  `ssl_client_socket_impl.cc:949 handshake failed; returned -1, SSL error code 1, net_error -101` →
  `Page load failed: net::ERR_CONNECTION_RESET`.
- **Arreglo**: el `chrome-headless-shell` de Remotion con
  `--disable-features=PostQuantumKyber,UseMLKEM,EncryptedClientHello` (la red corta el saludo TLS con el intercambio de
  claves poscuántico). Captura: `estudio/public/reset-dopamina/dopamina.png` (800×520 CSS a ×3,2 = 2560×1664).

## 5. `herramientas/montaje/motion_plan.py` — el punto fijo del asentamiento se medía en el plano equivocado

- **Traza** (medido a tamaño real en el primer mp4, `trabajo/aux/asiento.py`, recortes en `trabajo/final/asiento_*.jpg`):
  vuelta del título, f 266–342: `capas.json` daba el punto fijo en (1492, 276) px (`cx 0.583`, `aye 0.192`) y la cabeza
  está en x ≈ 1280 con la línea del pelo en y ≈ 420: el punto caía 212 px a la derecha y ≈ 145 px por encima del pelo,
  fuera de la cabeza. Con ×1,245 → ×1,0 eso son ≈ 52 px de deriva lateral de la cara mientras se asienta. En las otras
  vueltas el error era menor (hasta 87 px en x y 35–55 px en y).
- **Causa**: `items_motion()` toma la cara con `cara_en(f0 + 2)`, el ARRANQUE del bloque. En modo `pantalla` ese plano es
  el que queda debajo del lienzo (en el título, el fondo sin voz de otro momento del bruto); el asentamiento ocurre sobre
  el plano de VUELTA (`f0 + D`), que es otra toma con la cara en otro sitio.
- **Antes → después** (sobre 82e6451 + parche 2):
  ```python
  cara = cara_en(f0 + 2)
  ```
  →
  ```python
  cara = cara_en(f0 + D + 2) if modo == "pantalla" and o.get("asienta", True) else cara_en(f0 + 2)
  ```
- **Alcance**: solo los bloques `pantalla` que vuelven con asentamiento; `tarjeta`, `partida` y `gris` siguen midiendo
  la cara en su arranque (es la que centran en su caja). Original: `trabajo/originales/motion_plan_antes_del_parche_3.py`.
  Medidas de después en `OBSERVACIONES.md`.

## 6. `herramientas/montaje/paso4_render.py` — el último fotograma de cada capa se quedaba sin gráfico

- **Traza** (primer mp4, fotogramas exactos en `trabajo/final/finales_rango.jpg`): en los cinco rangos que acaban en un
  corte de toma, el fotograma anterior al corte sale SIN capa: f 675 (píldoras), f 1407 y f 2066 (rótulos), f 4906
  (palabras) y, el que se ve, f 3669: un fotograma del presentador a pantalla completa entre la tarjeta con la lista y
  el plano siguiente. Las capas están enteras (`c2317.mov`: 1353 fotogramas = 3670 − 2317).
- **Causa**: desde 82e6451 la capa va 0,3 fotogramas adelantada (`setpts=PTS-STARTPTS+({a - T0}-0.3)/FPS/TB`). Con
  `overlay … eof_action=pass`, ffmpeg (framesync) da la capa por terminada 1 tick después del tiempo de su último
  fotograma; como ese tiempo queda ahora 0,3 f ANTES del último fotograma del montaje que le toca, ese fotograma ya
  pasa sin capa.
- **Antes → después**:
  ```python
  overlay=enable='between(n,{a - T0},{b - T0 - 1})':eof_action=pass[b{k + 1}]
  ```
  →
  ```python
  overlay=enable='between(n,{a - T0},{b - T0 - 1})':eof_action=repeat[b{k + 1}]
  ```
  (`repeat` mantiene el último fotograma de la capa y `enable` la apaga al acabar el rango.)
- **Alcance**: solo la superposición de las capas gráficas; la de `detras` (persona por encima) tiene el mismo patrón y
  no se ha tocado (este vídeo no la usa). Original: `trabajo/originales/paso4_render.py`. Comprobado después en los mismos
  fotogramas (ver `OBSERVACIONES.md`).
