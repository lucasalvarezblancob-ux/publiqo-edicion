# Números del motor para el estilo «motion» (estudio: persona a cámara en plano fijo + motion graphics hechos desde cero).
# Mismos nombres que personal/<creador>/ajustes.py; solo se cargan con ESTILO = "motion" en proyecto.py, y el creador (y
# plan.py) siguen mandando por encima. Salen de las 16 fichas de ../<creador>/ con estilo motion (resumen en
# ../NOTAS_motion.md, 2026-12-08/09). Lo que no está aquí se queda como en la base. Reglas y método: motion.md (al lado).

# ---------- Preajuste (motion.md § 1; Lucas, 2026-12-09: tres preajustes, por defecto «cámara con bloques») ----------
# "camara"      camposgym ×4: presentador a pantalla completa el 53–75 %, bloques gráficos a pantalla completa con blur cut
# "pantalla"    Adrián Sáenz ×3, Matt Penny: presentador en tarjeta o pantalla partida el 50–82 % junto a capturas
# "explicador"  Aleix Treso, vidIQ, Yeray, Arnas: presentador tapado el 57–93 %, algo nuevo cada 0,9–2,5 s
# Se cambia por vídeo con MOTION_PREAJUSTE = "…" en plan.py. Los BLOQUES sin "modo" ni "tema" toman los del preajuste.
MOTION_PREAJUSTE = "camara"

# ---------- Transiciones presentador ↔ gráfico (motion_plan.py TRANS; a 30 fps, se escalan) ----------
# Lo medido ya está de serie en motion_plan.py; aquí solo lo que un creador quiera cambiar, p. ej. {"sale": 4}.
MOTION_TRANS = {}

# ---------- El presentador (dinamica.py / paso3_plan.py) ----------
# Cortes de escala ×1,20–1,30 con vuelta a ×1 (CG ×4, VQ; CG-4anos 7,22/min). Base: [1.0, 1.3, 1.0, 1.45, 1.0, 1.15, …].
# En «explicador» las refs van a ×1,04–1,07 (AT, ARN): ESCALAS = [1.0, 1.06, 1.0, 1.05] en plan.py (manda sobre esto).
ESCALAS = [1.0, 1.25, 1.0, 1.2, 1.0, 1.3, 1.0, 1.22]
# Punch-in de frase fuerte: dentro del rango de los cortes de escala de CG (nunca un ×1,65 de vlog). Base: 1.65.
Z_FUERTE = 1.3
# Deriva lenta de cada plano del presentador: «la cámara nunca se para», +0,4 a +2,5 %/s (AS-drop, AT-nichos, CG-4anos,
# CG-rajado, ARN +1,4–1,9 % en 4–6 s) → 1,2 %/s. Base: 0 (sin deriva). paso3_plan.py → CREEP.
CREEP = 0.012
# Un V que sigue al plano anterior (el aire que se deja tras una frase, mismo bruto y seguido) lo continúa: con deriva, el
# corte a ×1,0 de ese resto se veía como un bote de 12–15 f (reset-dopamina, 2026-12-09). Base: False.
V_CONTINUA = True
# La deriva es un zoom muy lento: con el zoom de la base (tamaño de 2 en 2 px, recorte en px enteros) la imagen tiembla en
# todos los planos (Lucas, 2026-12-09). Con ZOOM_FINO el zoom animado va con precisión de subpíxel. Base: False.
ZOOM_FINO = True

# ---------- Efectos de sonido (paso5_audio.py; motion.md § 6) ----------
# Lucas, 2026-12-09: densidad como las referencias (mediana ≈1,7/min, casi todo en el gancho y en transiciones).
# Las piezas m_* llevan sus sonidos en "sons" (motion_plan.py: capítulo whoosh + ding, sello whoosh + impacto, tecleo,
# cifra de dinero, whoosh en ≈40 % de las entradas de bloque). Los textos de la base que se usen aquí van mudos, como en
# las 16 fichas (palabra a palabra, píldora, zoom, resaltado: nada). Base: titulo impact, seccion whoosh, dato/golpe pop…
SFX = {"dato": None, "golpe": None, "trk": None, "mapa": None}

# ---------- Música (paso6_musica.py) ----------
# Voz − música 8–26 dB, mediana ≈18,7 (16 fichas). Calibración de reto.py/vlog.py: la base −24 suena ≈15,5 dB bajo la voz
# → −27 ≈ 18,5 dB bajo. Patrón por preajuste (motion.md § 7): «camara» = solo bajo los bloques (VENTANAS en ellos),
# «pantalla» = continua baja, «explicador» = solo en el gancho. SINVOZ y SECCION como la base. Base: -24.
MUSICA_NIVELES = {"BASE": -27.0}
