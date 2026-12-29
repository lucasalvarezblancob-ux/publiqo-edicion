# Números del motor para el estilo «reto». Mismos nombres que personal/<creador>/ajustes.py.
# Solo lo medido en las 7 referencias de reto.md (segunda pasada, 2026-12-25: recuento plano a plano; el detalle, en
# ../../_repaso/NOTAS_reto.md): plex-30d, plex-7d, jjw-diamond, jjw-rhea, mrbeast-extremos, mrbeast-trap, fezz-21.
# lucas-survivor no cuenta: es de contraste. Lo que no está aquí se queda como en la base. Medido y sin cambio (por eso no va):
#   Z_FUERTE   el golpe por corte va a ×2 de mediana (plex-30d 2,27 · plex-7d 2,08 · jjw-diamond 2,00 · fezz-21 1,55). La
#              regla de calidad de la base no pasa de ×1,7 con bruto 4K: subirlo es decisión de Lucas.        ≈ base 1.65
#   Z_SIN_CARA 1.0 (los golpes van a una cara; a un objeto, con su centro escrito en BROLL)                  = base 1.0
#   LUFS       mediana −13,2 (−15,8 a −6,7); YouTube normaliza a −14                                        = base -14
#   MUSICA_NIVELES MAPA y CIERRE: las referencias no coinciden (mapa −12,9 a +2,7 dB; cierre con música en 4 de 7).
#              Con BASE -13.5 no bajan de ahí: paso6 nunca pone un mapa o un cierre por debajo de BASE.
# No se pudo medir: CARA_Y.

# ---------- Ritmo y zooms (dinamica.py) ----------
# Vuelta a ×1,0 entre dos golpes en todas las que los dan (las dos de Plex, 93 golpes; jjw-diamond, 22 vueltas contadas).
# Con una cámara (Plex): 3,6–4,1 golpes/min, todos por corte y a escala fija. Son los valores de la base, topados a ×1,5
# por el bruto 4K e intercalados con 1,0.
# Base: [1.0, 1.3, 1.0, 1.45, 1.0, 1.15, 1.0, 1.35, 1.0, 1.5, 1.0, 1.25].
ESCALAS = [1.0, 1.3, 1.0, 1.5, 1.0, 1.2, 1.0, 1.45, 1.0, 1.25]

# Plano mediano real 2,0 s (1,5–2,2) y 23,4 cortes/min (21–34). Con una cámara, 2,0–2,1 s: este rango lo da. La primera
# pasada decía 27 cortes/min; el número no cambia porque el plano mediano ha salido igual. Base: (2.48, 4.48).
CAMBIO_CADA = (1.7, 3.2)

# ---------- Efectos de sonido (paso5_audio.py) ----------
# dato: cifras, contadores y marcadores entran mudos en 5 de 7 (jjw-diamond, jjw-rhea, mrbeast-extremos,
#       mrbeast-trap, fezz-21); el sonido va en la consecuencia (casilla, vida, plaza), que se pone a mano con "snd".
#       Base: ("pop", 0.2).
# golpe: textos de énfasis y golpes de zoom, mudos (93 de 93 en Plex). Suenan los que presentan o descubren a alguien
#       (jjw-rhea, 6 con soplido) y los 5 del agarre de fezz-21: a mano. Base: ("whoosh-short", 0.16).
# trk: rótulos y etiquetas pegados al sujeto mudos en las 3 que los tienen (jjw-rhea, mrbeast-trap, mrbeast-extremos).
#       Base: ("pop", 0.25).
# seccion: cartela o cambio de bloque con impacto en 3 de 5 que suenan (jjw-diamond +1,7 dB, mrbeast-trap +5,4,
#       fezz-21 +8,7 respecto a la voz); jjw-rhea soplido, plex-7d jingle. Ganancia sin medir: la del «titulo» de la
#       base. A decidir. Base: ("whoosh-short", 0.22).
SFX = {"dato": None, "golpe": None, "trk": None, "seccion": ("impact-bass-1", 0.30)}

# ---------- Música (paso6_musica.py) ----------
# Las fichas miden voz − música; el motor usa dB sobre la pista normalizada. Calibración MEDIDA el 2026-12-25 con paso6
# en vídeos nuestros: dB bajo la voz ≈ −BASE − 3 (de −2,8 a −4,7 según la voz y la canción; antes se suponía −8,5).
#   BASE −19   → 16,2 dB bajo la voz (reset-dopamina) y 14,3 (prueba documental): 5 más bajo que la decisión 1 de Lucas.
#   BASE −13,5 → 10,7 y 8,8.
# BASE: Lucas, 2026-11-24: «~10 dB bajo la voz». Las 7 dan 8,9 de mediana (2,7–12) y 10,5 sin mrbeast-trap ni fezz-21, que
#       llevan gritos en la pista. → −13,5. Hasta el 2026-12-25, −19. Para volver: {"BASE": -19.0, "SINVOZ": -10.0, "SECCION": -6.0}
# TRAILER: la intro, 6,5 dB bajo la voz (jjw-diamond 3,8 · fezz-21 5,9 · mrbeast-extremos 6,5 · plex-7d 7,6 · jjw-rhea 10,5)
#       → −10 (medido: 9,4 y 7,8, algo más baja). Antes no iba (base -16): con el BASE nuevo, la intro habría sonado más baja que el resto.
# SINVOZ: sin voz, 1,5 dB bajo la voz de mediana (−5,2 a +1) → −4,5: los mismos 9 dB por encima de BASE que antes
#       (medido: 5,3, en el borde de abajo de las refs). Base: -13.
# SECCION: en la cartela la música sube 8–13 dB sobre la de debajo de la voz (jjw-rhea, 6 carruseles) → −4. No se sube más
#       porque, si alguien habla encima del rótulo, lo taparía. Base: -15.
# Nadie lo ha oído aún: son medidas.
MUSICA_NIVELES = {"BASE": -13.5, "TRAILER": -10.0, "SINVOZ": -4.5, "SECCION": -4.0}
# A cuántos dB de la voz tiene que quedar (manda: paso6 corrige los niveles hasta quedar ahí, G017). «~10 dB bajo la voz», Lucas; 9–12 en un vídeo
# hablado (plex-30d 10–11 · jjw-rhea 11,8 · mrbeast-extremos 8,9).
MUSICA_OBJETIVO = (-9, -12)
