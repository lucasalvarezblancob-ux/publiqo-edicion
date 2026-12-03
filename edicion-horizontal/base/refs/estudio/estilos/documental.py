# Números del motor para el estilo «documental» (estudio: una persona quieta a cámara + mucho recurso).
# Mismos nombres que personal/<creador>/ajustes.py; solo se cargan con ESTILO = "documental" en proyecto.py, y el
# creador sigue mandando por encima. De las 13 fichas de ../<creador>/ (resumen en ../NOTAS_documental.md, 2026-12-02).
# Lo que no está aquí se queda como en la base. Medido y sin cambio (por eso no va):
#   LUFS  las refs van de −15,9 a −24,7 (mediana ≈ −19,5) porque no remasterizan; YouTube normaliza a −14  = base -14
#   CONTADOR_CAPITULOS  0 de 13 lo usan                                                                    = base False

# ---------- Zoom sobre quien habla (dinamica.py) ----------
# Bizarre Beasts (el único con presentador a pantalla completa): una cámara fija, 0 jump cuts, 0 cambios de escala;
# Casual Geographic ×4: el recorte de la esquina siempre al mismo tamaño (cara ≈ 0,11 del alto). El ritmo lo pone el
# recurso, no el zoom. Base: [1.0, 1.3, 1.0, 1.45, 1.0, 1.15, 1.0, 1.35, 1.0, 1.5, 1.0, 1.25].
ESCALAS = [1.0]
# Bizarre Beasts: 2 punch-in ×1,25 en 15 min, los dos en la frase del giro. Base: 1.65.
Z_FUERTE = 1.25

# ---------- Efectos de sonido (paso5_audio.py) ----------
# 0–4 confirmados por vídeo (0,1–0,3/min), casi todos del propio contenido; ningún whoosh ni pop en textos, cortes o
# zooms en 12 de 13 (solo Bizarre Beasts, un whoosh en las cortinillas del logo). Base: titulo impact, seccion whoosh,
# mapa click, suscribe pop, dinero caja.
SFX = {"titulo": None, "seccion": None, "mapa": None, "dato": None, "golpe": None, "trk": None, "dinero": None}

# ---------- Música (paso6_musica.py) ----------
# Las fichas miden distancia voz − música; el motor usa dB sobre la pista normalizada. Calibración de reto.py/vlog.py:
# la voz queda en ≈ −8,5 (la base −24 suena ≈ 15,5 dB bajo la voz). Comprobar en el primer render.
# BASE: −10 a −19 dB bajo la voz (mediana de las fichas ≈ −13; AntsCanada S8 y Dr. Plants −30/−35; Moth Light sin
#       música bajo la voz) → −8,5 − 13 = −21,5. Base: -24.
# SINVOZ: solo sin voz sube a su nivel (BeyondTheBlue cold open −0,4 dB; BBC sube mientras calla el narrador) → −9.
#       Base: -13.
# SECCION: tarjeta de capítulo en negro, sin voz: como SINVOZ. Base: -15.
MUSICA_NIVELES = {"BASE": -21.5, "SINVOZ": -9.0, "SECCION": -9.0}

# ---------- Variedad del recurso (paso3_plan.py) ----------
# Lucas, 2026-12-03: «que no se repitan vídeos de stock o planos durante el vídeo… si encuentras suficientes, no repitas
# el mismo vídeo, mira de poner otro». Cada clip de recurso sale una vez en el cuerpo (ni otro tramo del mismo clip):
# si no, paso3 se para con MISMO CLIP; lo inevitable va en REPETIR_CLIP_OK de plan.py. Base: False (solo REPETIDO, el
# mismo tramo). Ver documental.md § 5 bis.
UN_CLIP_UNA_VEZ = True
# El recurso entra al inicio de la frase que lo nombra: paso3 avisa (no para) de los que entran a mitad de frase o
# demasiado pronto, y da el % al inicio de frase (refs 67–88 %). documental.md § 3. Base: False.
AVISO_ENTRADA = True
