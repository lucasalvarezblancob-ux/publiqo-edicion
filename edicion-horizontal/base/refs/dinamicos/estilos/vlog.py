# Números del motor para el estilo «vlog» (y viaje, que es el mismo). Mismos nombres que personal/<creador>/ajustes.py.
# Solo lo medido en las 15 referencias de vlog.md (segunda pasada, 2026-12-25: recuento plano a plano; el detalle, en
# ../../_repaso/NOTAS_vlog.md): alessio-vuelta, alessio-capri, alessio-24h, nil-tomorrowland, nil-f1, nil-sagrada,
# nil-restaurante, bycalitos, luisito, rh-hotel, rh-titanic, rh-avispas, plex-viaje, plex-coche, plex-gane.
# Lo que no está aquí se queda como en la base. Medido y sin cambio (por eso no va):
#   Z_FUERTE   golpe ×1,76 de mediana entre las 11 que los dan (Plex ×1,76–2, rh-titanic ×1,74, rh-avispas ×2,
#              alessio-capri ×1,58, nil-sagrada y nil-restaurante ×1,39). La regla de calidad de la base no pasa de
#              ×1,7 con bruto 4K: subirlo es decisión de Lucas.                                          ≈ base 1.65
#   Z_SIN_CARA 1.0 (sin cara, sin zoom; solo las fotos fijas empujan +2,5–7,5 %/s)                        = base 1.0
#   CARA_Y     0,38 de mediana (plex-gane 0,30 · plex-coche 0,33 · plex-viaje 0,38 · rh-hotel 0,40 a ojo ·
#              nil-sagrada 0,43 del detector)                                                             = base 0.38
#   LUFS       mediana −15,6 (−20,9 a −11,8); 12 de 15 pasan de 0 dBTP; YouTube normaliza a −14          = base -14
#   MUSICA_NIVELES CIERRE: con voz, 11,4 dB bajo la voz de mediana (5,7–22); con BASE -17 el cierre sigue
#              al nivel del cuerpo (paso6 nunca baja de BASE)                                             = base -20
# No se pone (no coinciden o no se pudo medir):
#   MUSICA_NIVELES TRAILER: depende del tipo de intro. Corta y sin voz (alessio ×3): música a nivel de la voz o encima
#       (+1 a +10 dB). Explicativa con voz: ≈ 12 dB bajo la voz (nil-f1 10–19, nil-sagrada 9–12, bycalitos 10,9,
#       rh-hotel 13,2, rh-avispas 11). Base: -16 (≈ 13).
#   MUSICA_NIVELES MAPA: sin subida en 4 de 5 con mapa y música (nil-f1, nil-sagrada, luisito, bycalitos 11 dB bajo la
#       voz); nil-restaurante sin música. Base: -19; con BASE -17 deja de subir en los mapas, que es lo medido (paso6
#       nunca baja de BASE).
#   MUSICA_HUECO_MAX, VOZ_DISFRAZ_TONO: sin dato en las fichas.
# Viaje frente a día a día (11 frente a 3): voz − música 13,2 frente a 9,5 dB. No es bastante para otro archivo.

# ---------- Ritmo y zooms (dinamica.py) ----------
# Vuelta a ×1,0 entre cada golpe en todas las que los dan (2 excepciones en ≈ 470 golpes): por eso aquí no se encadenan
# dos escalas. Lo que hacen las refs entre golpes es un jump cut a la MISMA escala (rh-titanic 107 de 114, alessio-24h
# 467 de 552); el salto suave como sistema queda solo en nil-f1 (×1,16 al entrar y ×0,84 al salir, máx. ×1,32). Se
# mantiene porque lo decidió Lucas (vlog.md, decisión 5); si se quiere como las refs, ESCALAS = [1.0] en ajustes.py o
# en el plan. Los golpes son Z_FUERTE, no escalas.
# Base: [1.0, 1.3, 1.0, 1.45, 1.0, 1.15, 1.0, 1.35, 1.0, 1.5, 1.0, 1.25].
ESCALAS = [1.0, 1.2, 1.0, 1.3, 1.0, 1.15, 1.0, 1.25]

# Plano mediano real 1,9 s (1,5–3,0) y 23,4 cortes/min (15–37): ese ritmo sale de los jump cuts del EDL, no de este
# número. Bajarlo solo añadiría saltos suaves, que es justo lo que las refs no hacen. Base: (2.48, 4.48).
CAMBIO_CADA = (2.2, 5.0)

# ---------- Efectos de sonido (paso5_audio.py) ----------
# golpe: mudos casi siempre (plex-gane 62 de 69, plex-coche 111 de 117, rh-avispas 11 de 11); los que suenan son un
#        impacto grave de chiste, puesto a mano.
# trk: etiquetas pegadas al sujeto mudas en 2 de 3 (nil-sagrada, rh-titanic).
# titulo: título o cabecera con impacto en 0 de 9 que la tienen; sin efecto (vlog.md, decisión 11).
# dato no se toca: el dinero suena en 7 de 7 que rotulan precios (caja o ding, −5 a −13 dB bajo la voz) y los datos que
#        no son dinero van mudos en 5 y con pop o ding en 4. Para el dinero, en estudio/public/sonidos hay
#        caja-registradora.mp3, caja-registradora-larga.mp3 y ding.mp3: se piden con `snd`.
# seccion, mapa, suscribe no se tocan: sin un sonido común.
SFX = {"golpe": None, "trk": None, "titulo": None}

# ---------- Música (paso6_musica.py) ----------
# Las fichas miden voz − música; el motor usa dB sobre la pista normalizada. Calibración MEDIDA en dos vídeos nuestros
# (lo que imprime paso6 al acabar): con BASE −22 la música quedó 18,9 dB bajo la voz en casa-creadores v2 y 19,3 en
# reset-dopamina, que hubo que subir a −19,5. O sea, dB bajo la voz ≈ −BASE − 3 (antes se suponía −8,5).
# BASE: voz − música 12,5 dB de mediana con las 15 y 13,7 con las 11 en español → −17 deja ≈ 14, lo que buscaba la
#       decisión 10. Hasta el 2026-12-25 valía −22 (≈ 19 dB: más baja que en las 15). Para volver: -22.0.
# SINVOZ: sin voz la música va a nivel de la voz de mediana (−7 a +10; por encima en Plex, alessio-vuelta y
#       nil-sagrada). −8,5 la deja ≈ 5,5 dB por debajo: dentro de lo medido y 8,5 más alta que bajo la voz. Base: -13.
MUSICA_NIVELES = {"BASE": -17.0, "SINVOZ": -8.5}
# A cuántos dB de la voz tiene que quedar (manda: paso6 corrige los niveles hasta quedar ahí, G017). 13,7 con las 11 en español (decisión 10).
MUSICA_OBJETIVO = (-13, -15)
