# Números del motor para el estilo «documental» (estudio: una persona quieta a cámara + mucho recurso).
# Mismos nombres que personal/<creador>/ajustes.py; solo se cargan con ESTILO = "documental" en proyecto.py, y el
# creador sigue mandando por encima. De 13 vídeos de 9 canales: medidos el 2026-12-02 (../NOTAS_documental.md) y otra vez,
# plano a plano, el 2026-12-24 (../../_repaso/NOTAS_documental.md, que manda si no coinciden). En la segunda pasada los
# valores se confirman; cambian los porqués y se añaden dos: ABRE_SECCION y RECURSO_PARTE. Aún no se ha usado en un vídeo real.
# Lo que no está aquí se queda como en la base. Medido y sin cambio (por eso no va):
#   LUFS  las refs van de −15,9 a −24,7 (mediana ≈ −19,5) porque no remasterizan; YouTube normaliza a −14  = base -14
#   CONTADOR_CAPITULOS  0 de 13 lo usan                                                                    = base False

# ---------- Zoom sobre quien habla (dinamica.py) ----------
# Bizarre Beasts (el único con presentador a pantalla completa): una cámara fija, 0 jump cuts y 0 cambios de escala fuera
# de los dos giros. Casual Geographic ×4 lo lleva recortado y tampoco le hace zoom (su tamaño sí cambia de un plano a otro,
# hasta ×1,5 en un vídeo). El ritmo lo pone el recurso. Vale también para la charla de las piezas V (V_CHARLA no hace falta).
# Base: [1.0, 1.3, 1.0, 1.45, 1.0, 1.15, 1.0, 1.35, 1.0, 1.5, 1.0, 1.25].
ESCALAS = [1.0]
# ESCALAS no apaga el zoom hacia fuera con que el motor abre cada capítulo si se le ve la cara (hasta ×1,4 → ×1,0 en 0,48 s):
# en Bizarre Beasts, 13 apariciones y ninguno; en Casual Geographic ×4, 260 y tampoco. 1.0 = ninguno. Base: 1.4.
ABRE_SECCION = 1.0
# Bizarre Beasts: 2 punch-in ×1,25 en 15 min, en seco y los dos en la frase del giro (6:08,83 y 8:08,12). Base: 1.65.
Z_FUERTE = 1.25

# ---------- La cifra y el término (paso3_plan.py → GOLPES; Graficos.tsx → Golpe) ----------
# True: lo que se pide en GOLPES sale blanco, al 6 % del alto, quieto y sin contorno negro, con una sombra suave (documental.md § 11: letra sans, sin caja,
# 0,03–0,06 del alto). En la prueba A/B (2026-12-24) ni el contador amarillo ni la letra con contorno convencían: parecían un vlog. Decidido el 2026-12-28.
# En uno suelto, {"limpio": False}. Base: False (grande, en el color de acento, con contorno y creciendo).
GOLPES_LIMPIOS = True

# ---------- Efectos de sonido (paso5_audio.py) ----------
# Aquí solo van los efectos de MONTAJE, y se quedan en cero: ninguna de las 13 los pone en los cortes corrientes. La que
# tiene alguno tiene uno, siempre el mismo y con un significado (el golpe de cada palabra grande en Dr. Plants, el reloj de
# arena de Bizarre Beasts): si un creador tiene el suyo, va en su ajustes.py. El sonido de LO QUE SE VE (agua, un mordisco)
# es otra cosa, lo llevan 8 de 13 y no depende de esto: documental.md § 8. Base: titulo impact, seccion whoosh, mapa click,
# suscribe pop, dinero caja.
SFX = {"titulo": None, "seccion": None, "mapa": None, "dato": None, "golpe": None, "trk": None, "dinero": None}

# ---------- Música (paso6_musica.py) ----------
# Las fichas miden distancia voz − música; el motor usa dB sobre la pista normalizada, y a cuánto queda depende de la voz: con la de
# Lucas, −21,5 no daba los 13 dB que se buscan sino 17 (2026-12-25). Ahora manda MUSICA_OBJETIVO y paso6 corrige los niveles solo (G017).
# BASE: ≈ 13 dB bajo la voz. Casual Geographic 11–16, BBC 11, Free Documentary 9–10, AntsCanada y
#       Bizarre Beasts de 12 para abajo; Ze Frank y Moth Light, sin música bajo la voz. Fuera de la cuenta: Dr. Plants (≈ 5,
#       con la voz grabada muy baja). El número es el centro; lo que cuenta es dónde se quita (documental.md § 9). Base: -24.
# SINVOZ: al callar la voz sube 8–18 dB en 1–2 s, hasta quedar a su altura (AntsCanada ×2, BBC; más en Casual Geographic; Free
#       Documentary, 4–8) → −9. Base: -13.
# SECCION: tarjeta de capítulo sin voz, si la hay (10 de 13 cambian de bloque sin tarjeta): como SINVOZ. Base: -15.
MUSICA_NIVELES = {"BASE": -21.5, "SINVOZ": -9.0, "SECCION": -9.0}
# A cuántos dB de la voz tiene que quedar: los ≈ 13 de arriba, ±1. Base: (-14, -17).
MUSICA_OBJETIVO = (-12, -14)

# ---------- El recurso, entero (paso3_plan.py) ----------
# El motor parte solo todo recurso de ≥ 3,2 s (×1,0 → ×1,25 a la mitad): aquí serían la mitad de los planos (mediana 2,9–4 s).
# BBC, 313 planos de ≥ 3,2 s y ninguno partido; en 11 de 13 refs, 8 cortes de escala o menos en todo el vídeo. AntsCanada, 81 y
# 25, pero con motivo (el detalle que se nombra, la acción que sigue), a ×1,4–1,5 y con vuelta. 0 = nunca solo; se pide en el
# BROLL: (None, cx, cy) a mitad del plano, o la lista con la misma toma en dos trozos, para cortar donde toca. Base: 3.2.
RECURSO_PARTE = 0

# ---------- Variedad del recurso (paso3_plan.py) ----------
# Lucas, 2026-12-03: «que no se repitan vídeos de stock o planos durante el vídeo… si encuentras suficientes, no repitas
# el mismo vídeo, mira de poner otro». Cada clip de recurso sale una vez en el cuerpo (ni otro tramo del mismo clip):
# si no, paso3 se para con MISMO CLIP; lo inevitable va en REPETIR_CLIP_OK de plan.py. Base: False (solo REPETIDO, el
# mismo tramo). Ver documental.md § 2. Solo mira los BROLL: un clip de archivo puesto como pieza V (una escena sin voz)
# no lo cuenta, y hay que vigilarlo a mano.
UN_CLIP_UNA_VEZ = True
# El recurso entra al inicio de la frase que lo nombra: paso3 avisa (no para) de los que entran a mitad de frase o
# demasiado pronto, y da el % al inicio de frase. Con voz seguida, 62–80 % en las refs; en un documental de escenas, donde
# la voz calla y el corte va con lo que pasa, 8–26 % y está bien: ahí el aviso no manda. documental.md § 5. Base: False.
AVISO_ENTRADA = True
