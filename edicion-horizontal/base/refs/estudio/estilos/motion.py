# Números del motor para el estilo «motion» (estudio: persona a cámara en plano fijo + motion graphics hechos desde cero).
# Mismos nombres que personal/<creador>/ajustes.py; solo se cargan con ESTILO = "motion" en proyecto.py, y el creador (y
# plan.py) siguen mandando por encima. Salen de 16 fichas (../NOTAS_motion.md, 2026-12-08/09) y se han vuelto a medir a 1
# fotograma con 21 (las 16 y Nate Gentile ×5: ../../_repaso/NOTAS_motion.md, 2026-12-24): NINGÚN valor cambia; lo que se confirma
# o no va dicho en cada uno. Lo que no está aquí se queda como en la base. Reglas y método: motion.md (al lado).

# ---------- Preajuste (motion.md § 1; Lucas, 2026-12-09: tres preajustes, por defecto «cámara con bloques») ----------
# "camara"      camposgym ×4: presentador a pantalla completa el 53–75 %, bloques gráficos a pantalla completa con blur cut
# "pantalla"    Adrián Sáenz ×3, Matt Penny: presentador en tarjeta o pantalla partida el 50–82 % junto a capturas
# "explicador"  Aleix Treso, vidIQ, Yeray, Arnas: presentador tapado el 57–93 %, algo nuevo cada 0,9–2,5 s
# Nate Gentile no es un cuarto preajuste: sus esquemas van en un bloque "tarjeta" o "partida" de cualquiera de los tres.
# Se cambia por vídeo con MOTION_PREAJUSTE = "…" en plan.py. Los BLOQUES sin "modo" ni "tema" toman los del preajuste.
MOTION_PREAJUSTE = "camara"

# ---------- Transiciones presentador ↔ gráfico (motion_plan.py TRANS; a 30 fps, se escalan) ----------
# Lo medido ya está de serie en motion_plan.py; aquí solo lo que un creador quiera cambiar, p. ej. {"sale": 4}.
# 2026-12-24: confirmados el corte con desenfoque (salida 4–6 f, entrada 8–12; CG ×4), el asentamiento (42–82 f, ×1,18–1,25) y el
# encogido (13 f, AT).
# «vacia»: cuando él vuelve deslizándose (partida) o creciendo (tarjeta con "vuelta": "crece"), la zona gráfica se apaga en 7 f
# antes de que su tarjeta la pise (Matt Penny, Aleix, Adrián; motion_plan.py). Antes, 0: la tapaba encendida (reset-dopamina 0:42).
MOTION_TRANS = {"vacia": 7}

# ---------- Listas (motion_plan.py → "huecos"; Motion.tsx → Lista) ----------
# True: todas las filas en su sitio y vacías desde el primer fotograma; cada una se llena 0,2 s antes de su palabra y nada se recoloca
# (Matt Penny 0:36, Adrián 2:11 y 5:16, Nate Gentile 34:43, Caffeinated 1:48). Por pieza, "huecos": False para una lista que se
# descubre paso a paso. Antes, False: subían de una en una, 0,9 s antes, y el bloque se recentraba con cada una (reset-dopamina 1:32: 6 s con una sola fila).
MOTION_LISTA_HUECOS = True

# ---------- Capítulos (motion_plan.py → "lleno"; Motion.tsx → CapituloLleno) ----------
# "lleno": número y título centrados y llenando el cuadro (el título, al 62 % del ancho), y el título 8 f después del número, sin esperar a su
# palabra (camposgym 2:40, Nate Gentile 5:19, Yeray 1:03, Aleix 4:00). El número sigue pegado al corte, como se aprobó. Por pieza, "lleno": False.
# Antes, "medido": número al 14 % del alto y título al 8 %, que llegaba en su palabra (reset-dopamina 1:22: 1,4 s después del corte, en el 14 % del ancho).
MOTION_CAPITULO = "lleno"

# ---------- Diagramas (motion_plan.py → "pista"; Motion.tsx → DiagramaCadena) ----------
# False: ninguna raya sale antes que su caja, y lo que hay va siempre centrado y grande: el grupo se aparta para hacer sitio a la siguiente (Adrián
# 23:32, camposgym 1:20). Por pieza, "pista": True. Antes, True: las rayas grises de todas las cajas se veían desde el principio, solas (reset-dopamina 2:48).
MOTION_DIAGRAMA_PISTA = False

# ---------- Cifras (motion_plan.py → cuenta_cifra; Motion.tsx → Cifra) ----------
# "llega": el último dígito sale 3 f después de empezar a decir el número, y para eso la pieza entra antes o espera en el 0 (camposgym 0:17, Aleix 0:01 y 10:09, Matt
# Penny 6:23, Adrián 2:28, Nate Gentile 18:41). El número se busca en la voz; si va con letras («mil»), "llega_en": ancla. Por pieza, "llega": False.
# Antes, "sale": empezaba a contar en su ancla y tardaba 24 f (motion-banco 0:01,9: el «24» salía 15 f después de empezar a decirlo).
MOTION_CIFRA = "llega"

# ---------- Letra mínima (motion_plan.py → letra_minima; Motion.tsx → cuerpo, sobre) ----------
# Nada que haya que leer con la mayúscula por debajo del 3 % del alto (32 px a 1080p): sobretítulos, píldoras, pies de icono, CTA… Es lo más pequeño
# que usan Aleix (5:44: 3,1), vidIQ (3,0) y Nate Gentile (2,9); por debajo, sus fichas lo apuntan como fallo. Si no cabe, sale lo más grande que quepa y paso3
# avisa. Por pieza, "letra_min": 0. Antes, 0: iban en proporción al texto grande, al 1,6–2,5 % (reset-dopamina 1:32 y 2:24).
MOTION_LETRA_MIN = 0.03

# ---------- El presentador (dinamica.py / paso3_plan.py) ----------
# Cortes de escala ×1,20–1,30 con vuelta a ×1 (CG ×4, VQ; CG-4anos 7,22/min). 2026-12-24: CG ×1,18–1,25; Nate Gentile, medianas ×1,19 y ×1,26. Base: [1.0, 1.3, 1.0, 1.45, 1.0, 1.15, …].
# En «explicador» las refs van a ×1,04–1,07 (AT, ARN): ESCALAS = [1.0, 1.06, 1.0, 1.05] en plan.py (manda sobre esto).
ESCALAS = [1.0, 1.25, 1.0, 1.2, 1.0, 1.3, 1.0, 1.22]
# Punch-in de frase fuerte: dentro del rango de los cortes de escala de CG (nunca un ×1,65 de vlog). Base: 1.65.
Z_FUERTE = 1.3
# Deriva lenta de cada plano del presentador, 0,6 %/s. Base: 0 (sin deriva). paso3_plan.py → CREEP.
# 2026-12-24: medida a 1 f, NO es lo común: 13 de 21 refs tienen la cara quieta (CG ×4 incluidos) y las demás van casi siempre a
# 0,1–1 %/s. 2026-12-28: a la mitad (Lucas dejó decidirlo). reset-dopamina v2, la que aprobó, iba a 0.012: ese valor en ajustes.py o en
# plan.py lo devuelve.
CREEP = 0.006
# Un V que sigue al plano anterior (el aire que se deja tras una frase, mismo bruto y seguido) lo continúa: con deriva, el
# corte a ×1,0 de ese resto se veía como un bote de 12–15 f (reset-dopamina, 2026-12-09). Base: False.
V_CONTINUA = True
V_CHARLA = 0                                   # sin cortes de escala dentro de las piezas V (G013 es para los vlogs): aquí la V continúa el plano
# La deriva es un zoom muy lento: con el zoom de la base (tamaño de 2 en 2 px, recorte en px enteros) la imagen tiembla en
# todos los planos (Lucas, 2026-12-09). Con ZOOM_FINO el zoom animado va con precisión de subpíxel. Base: False.
ZOOM_FINO = True

# ---------- Efectos de sonido (paso5_audio.py; motion.md § 6) ----------
# Lucas, 2026-12-09: densidad como las referencias (mediana ≈1,7/min, casi todo en el gancho y en transiciones).
# Las piezas m_* llevan sus sonidos en "sons" (motion_plan.py: capítulo whoosh + ding, sello whoosh + impacto, tecleo,
# cifra de dinero, whoosh en ≈40 % de las entradas de bloque). Los textos de la base que se usen aquí van mudos, como en
# las fichas (palabra a palabra, píldora, zoom, resaltado: nada; 2026-12-24: mediana ≈2/min, y 0–0,4 en Nate Gentile). Base: titulo impact, seccion whoosh, dato/golpe pop…
SFX = {"dato": None, "golpe": None, "trk": None, "mapa": None}

# ---------- Música (paso6_musica.py) ----------
# Voz − música 8–26 dB, mediana ≈18,7 (16 fichas; 2026-12-24: 14–24 en la mayoría, 7–11 donde solo suena a ratos). Con la voz de Lucas, −27 no da
# 18,5 dB sino 23,5 (2026-12-25): por eso manda MUSICA_OBJETIVO y paso6 corrige los niveles solo (G017). Patrón por preajuste (motion.md § 7): «camara» = solo bajo los bloques (VENTANAS en ellos),
# «pantalla» = continua baja, «explicador» = solo en el gancho. SINVOZ y SECCION como la base. Base: -24.
MUSICA_NIVELES = {"BASE": -27.0}
# A cuántos dB de la voz tiene que quedar: reset-dopamina v2, la que aprobó Lucas, está a 16,5; entre lo que miden las refs de «camara» (10–17)
# y la mediana de todas (18,7). Con la cama continua de «pantalla» (17–26), MUSICA_OBJETIVO = (-17, -26) en plan.py. Base: (-14, -17).
MUSICA_OBJETIVO = (-15, -18)
