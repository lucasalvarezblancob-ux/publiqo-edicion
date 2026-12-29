"""Paso 3: de la línea de voz al plan de IMAGEN (trabajo/video.json) y de GRÁFICOS (estudio/src/videos/<slug>/capas.json).
Lee plan.py del vídeo (todo opcional; lo que no esté, no se pone):
  BROLL     planos de recurso sobre la voz           FUERTES   frases con punch-in de golpe x1,65
  TRK       rótulos anclados a un sujeto             ENTRADAS  zoom-in animado rápido (con frenada)
            con {"cabeza": True} al final, el NOMBRE de una persona sobre su cabeza, sin flecha: la sigue, entra de golpe y se va con el
            corte. 1–3 s, solo la primera vez que sale y solo si el nombre se dice en el vídeo o lo da el creador. Si encima no cabe o tapa
            otra cara, va al lado; si tampoco, no se pone y se dice. No cambia ningún corte ni zoom. Siempre, hoja_seguimiento.py
            con {"cabeza": True, "dice": True}, lo que esa persona CALLA («en serio?», «yo no»): 1–3 palabras en minúsculas, blancas y con la letra
            de NOTAS, 0,5–1,5 s, de corte a corte. Mejor con el golpe de REACCIONES a esa cara en el mismo sitio. Dos caras seguidas con dos
            réplicas son un diálogo. Pone palabras en boca de alguien: PROPUESTA que valida el creador, nunca una burla ni en un momento serio
  DETALLE   rótulos tras los que se cierra al sujeto  DATOS     cifra junto a la cara
  MAPAS     mapa a pantalla completa                 GOLPES    palabra-golpe grande abajo
  SUBS      subtítulos (solo donde se oye mal)       NOTAS     comentario del editor
  TITULO    título sobre la marca "titulo"           SUSCRIBE  (antiguo) botón dibujado; para suscribirse se usa BOTONES
  BOTONES   botones animados de la skill (suscríbete, me gusta, campana): [(ancla, nº, {x, y, esc, vel}?)]; SIEMPRE que se
            pide suscribirse, like o campana, y abajo en el CENTRO (de serie). Catálogo: base/recursos.md -> «Botones de
            YouTube». Llevan texto en español: si hay versión en el IDIOMA del vídeo (bNN_<idioma>.webm, la hace
            herramientas/boton_idioma.py) se coge sola. vel: 1.25 = un 25 % más rápido, para que quepa (los clics van con él).
            esc: tamaño (comun.BOTON_ESC, 0,34 de serie: un tercio del ancho)
  FALLOS    [(ancla_inicio, ancla_fin)]: un fail (se cae la cámara, se va la luz, se le cae algo): el tramo en BLANCO Y NEGRO
            y la voz algo saturada (paso5_audio.py), hasta que se recupera («¡hemos vuelto!»)
  APARTES   comentario del editor tras algo gracioso: [(ancla, segundos, {look: "bn" | "apagado", snd: [archivo, ganancia] | None}?)]:
            se va el color ("apagado": queda un 20 %), cae un golpe (SFX "aparte"; None = sin él) y se calla la música, los tres en el mismo
            fotograma; al acabar vuelven de golpe. La voz no se toca. 0,5–2,5 s, 2–3 por vídeo, nunca en el clímax ni en un momento serio
  SUENA     [(ancla, dB, "por qué vale")]: el recurso de BROLL de ESA misma ancla se oye, con el sonido de su clip, de corte a corte
            y dB por debajo de la voz (sin dB o None: −12 con voz encima, −9 si nadie habla). Lo mezcla paso5_audio.py, que no lo
            pone si ahí habla alguien; el 3.er elemento, solo si una persona lo ha escuchado y vale igual
  PANEL     lo que se nombra, en una columna al lado de la cara, que sigue hablando: se escribe como un BROLL, (ancla, clip, segundo, duración[, (zoom, cx, cy)][,
            {"lado": "izq" | "der", "ancho": 0.33, "cara": (cx, cy)}]) o con [(clip, segundo, duración[, (zoom, cx, cy)]), …] para varios clips seguidos: el panel se queda
            y cambian por corte. El plano se corre para que la cara quede centrada en el resto, a ×1,0. Entra deslizando y se va igual o con el corte; mudo; 2–10 s.
            Para cuando importa ver la cosa Y su cara; si no, BROLL. cx, cy del clip: lo que tiene que verse en la columna (de 0 a 1, o px del lienzo).
            Sin "lado", el contrario a la cara. "cara" elige una si hay varias. Si la cara no cabe entera en su hueco, no se pone y dice por qué
  REPETIR_OK [(clip, segundo)]: tramos del bruto que salen dos veces A PROPÓSITO (si no, paso3 se para: «REPETIDO»)
  REPETIR_CLIP_OK [(clip, "por qué")]: con UN_CLIP_UNA_VEZ (estilo documental), clips de recurso que salen más de una vez
            porque al volver significa otra cosa, o es otra escena de un bruto propio (si no, paso3 se para: «MISMO CLIP»)
  KIT DE INTROS (estudio/src/comun/Intro.tsx; base/intros.md → «Dos tipos de intro»):
  PARTIDAS  etiqueta partida «izq | der» (nombre, título, «lugar | hora»): [(ancla, segundos, "IZQ", "DER", {desfase, y, alto, color})]
  MAQUINA   lema a máquina, 1 letra/fotograma, sobre negro: [(ancla, "texto", {fijo: 25, cps: 1, fondo: "negro"|"ninguno"})]
  CONTADORES cifra que sube con frenada: [(ancla, segundos, hasta, {desde, sufijo, prefijo, dec, x, y, flecha, dur_f})]
  CARTELAS_DIA cambio de día: destello → negro con texto → destello: [(ancla, "Next day", {negro: 41, flash_in: 6, flash_out: 5, alto: 0.04})]
  OSCURECER fondo al 50 % bajo un rótulo o icono: [(ancla, segundos, {nivel: 0.5, fundido: 4})]
  DETRAS    la PERSONA por encima de los gráficos (texto por detrás de ella): [(ancla, segundos)]; luego detras.py y
            detras.py hoja. El golpe GRANDE de ese tramo ("alto") se coloca solo AL LADO de la persona (Nil OGT: tapa ≤ 15 %);
            con {"detras": "centro"} en el golpe, a todo el ancho y centrado detrás de la cabeza (Rubén Holgado, «SUBJECT 6»).
            Cuándo sí y cuándo no: base/preferencias.md → Marca y estilo → «Texto por detrás de la persona»
JUEGO Y RITMO (Juego.tsx / dinamica.py; estilos reto y vlog, pero valen en cualquier vídeo). Sin pedirlos, nada cambia:
  DESTELLOS  destello de paso: [(ancla, {f: 6, sube: 0, color: "white", nivel: 1})]   (vlog 2 f; misión: verde, sube 4, f 18)
  MARCADORES cifra fija en esquina: [(ancla, segundos, hasta, {desde, dur_f: 12 (0 = salto seco), etiqueta, esquina: "si"})]
            contador que SALTA, para recortar por dentro una prueba que se cuenta: en vez de `hasta`, una lista [(ancla, valor), …]. Es UNA pieza
            quieta en su esquina: empieza en `desde` (0) y cambia de golpe en cada ancla; a menos de 0,2 s de un corte, EN el corte. Debajo, todo
            a ×1,0, sin cortes de escala: si cambia el tamaño, parece otro plano y no un salto. Suena un clic flojo donde se salta números, no al contar
            de uno en uno ("snd": ["click", 0] = mudo)
            "meta": n → al pasar de n, la cifra en amarillo ("color_meta" lo cambia; también vale con un número suelto)
  BARRAS     progreso: [(ancla, segundos, {desde: 5, hasta: 90, dur_f: 65, izq: "Iquitos", der, y: 0.1})]
  LISTAS     tarjeta de Notas del iPhone (JJW): [(ancla, segundos, ["Tenis 🎾", ...], {titulo, hechas: [0], marca: {1: 40}, tachar, esquina: "ii", escala: 1})]; estilo "panel" = la antigua
  VIDAS      corazones: [(ancla, segundos, {total: 3, quedan: 3, pierde_en: 20, etiqueta: "RULES BROKEN"})]
  ELIMINADOS X roja: [(ancla, segundos, {x: 0.5, y: 0.5, tam: 0.42})]
  VAIVENES   zoom de vaivén sobre quien remata (Plex 2025): [(ancla, {z: 1.26, ent: 8, aguanta: 35, sal: 8})], ~1/min
  ZOOM_REMATE zoom lento hacia un remate: [(ancla_del_remate, segundos_antes, {vel: 0.04})] (+4 %/s; vuelve en el corte)
  REACCIONES golpe de zoom a la cara que CALLA (escucha, se ríe, se queda muda), sin frase y también en una pieza V: [(ancla, segundos,
            {cx, cy, z: 1.65, musica: True}?)]; 0,5–1,6 s, mudo, entra y sale por corte. cx, cy: esa cara, en px del lienzo o de 0 a 1; solo
            hacen falta si hay varias (si faltan, paso3 dice dónde está cada una). No en un momento serio. z, como mucho 1,8.
            "musica": False = la música se calla en seco en el fotograma en que entra y vuelve en el que sale (paso6_musica.py)
  ABRE       el plano nace CERRADO en una cara o una cosa y se abre a ×1,0 para descubrir lo que la rodea: [(ancla, {z: 1.6, cx, cy, f}?)].
            En un corte a otra toma; o detrás de un golpe que ya la tenía cerrada (REACCIONES, FUERTES): entonces sale de ese mismo encuadre y z, cx, cy
            sobran. cx, cy: lo que se ve de cerca, en px del lienzo o de 0 a 1; sin ellos, la cara, si solo hay una. f: fotogramas (0,6 s de serie; de 0,33
            a 1,2 s). z, como mucho 1,8. Para enseñar QUIÉN más está o DÓNDE: si alrededor no hay nada, no se pone. Vale en una pieza V y en un BROLL
  TRANQUILO  [(ancla_inicio, ancla_fin)]: lo serio (una pérdida, una despedida, un discurso) va QUIETO: dentro, quien habla a ×1,0, sin
            cortes de escala, deriva ni golpes; lo que se pida ahí (FUERTES, REACCIONES, VAIVENES…) se quita y se dice. Fuera, nada cambia.
            Un recurso no se parte; el que lleva su zoom escrito en BROLL lo conserva
  Lo que suena es el CAMBIO (casilla, vida, X): {"snd": ["ping", 0.25], "snd_en": 40} en la pieza (snd_en = fotogramas
  desde su entrada; el mismo que su `marca` o `pierde_en`).
  VACIOS     vacío antes del golpe, sin voz ni música (≤ 4 s; estilos reto/vlog): [(ancla_del_golpe, segundos)] (paso6_musica.py)
  BLOQUES, MOTION  estilo motion (estudio; motion_plan.py y base/refs/estudio/estilos/motion.md): bloques en que el gráfico
            manda y el presentador se aparta (blur cut, tarjeta, pantalla partida, lavado a gris) y piezas de Motion.tsx
  PROPIOS   gráficos PROPIOS del creador (su mascota, su logo…): [(ancla, segundos, "tipo", {datos})]; los pinta
            estudio/src/personal/<creador>/ y se documentan en personal/<creador>/recursos.md
Los cortes de escala los pone dinamica.py. Al final imprime el ritmo (mediana de plano, cortes/min) y los avisos."""
import json, os, re, subprocess, sys
import numpy as np, cv2
from comun import ALTO as AH, ANCHO as AW, AQUI, BOTON_ESC, CAPAS_JSON, CREADOR, ESTUDIO, F, FPS, IDIOMA, MARGEN, SINCRO, SLUG, TRABAJO, TRANSCRIPCIONES, Linea, ajuste, bruto, buscar, caja_nombre, caja_texto, cruce, de_panel, fuera, marca, medidas, palabras, texto_dicho
import plan      # después de comun: es quien mete la carpeta del vídeo en el path
from dinamica import CARA_MAX, CARA_Y, Caras, Z_FUERTE, avance, contener, encuadre, escala, planos_de_voz

g = lambda n, d: getattr(plan, n, d)
BROLL, TRK, DETALLE, MAPAS, SUBS = g("BROLL", []), g("TRK", []), set(g("DETALLE", ())), g("MAPAS", []), g("SUBS", [])
FUERTES, ENTRADAS, DATOS, GOLPES, NOTAS = g("FUERTES", []), g("ENTRADAS", []), g("DATOS", []), g("GOLPES", []), g("NOTAS", [])
TITULO, SUSCRIBE, BOTONES, PROPIOS = g("TITULO", None), g("SUSCRIBE", None), g("BOTONES", []), g("PROPIOS", [])
FALLOS, APARTES, REPETIR_OK, SUENA, PANEL = g("FALLOS", []), g("APARTES", []), g("REPETIR_OK", []), g("SUENA", []), g("PANEL", [])
PARTIDAS, MAQUINA, CONTADORES, CARTELAS_DIA, OSCURECER = g("PARTIDAS", []), g("MAQUINA", []), g("CONTADORES", []), g("CARTELAS_DIA", []), g("OSCURECER", [])
DESTELLOS, MARCADORES, BARRAS, LISTAS, VIDAS, ELIMINADOS = (g(k, []) for k in ("DESTELLOS", "MARCADORES", "BARRAS", "LISTAS", "VIDAS", "ELIMINADOS"))
VAIVENES, ZOOM_REMATE, REACCIONES, TRANQUILO, ABRE = g("VAIVENES", []), g("ZOOM_REMATE", []), g("REACCIONES", []), g("TRANQUILO", []), g("ABRE", [])
L = Linea(); P, W, M = L.piezas, L.palabras, L.marcas


ELIMINADO_CARA = ajuste("ELIMINADO_CARA", True)      # G015: la X sigue la cara mirándola en cada fotograma; False = como antes (parte de la mediana)
MOMENTO_BORDES = ajuste("MOMENTO_BORDES", 0)      # cuánto se oscurecen los bordes bajo MÁS ADELANTE / ANTES (0,45 = como en las refs). 0 = nada: la viñeta está en la lista de lo que no se toca sin pedirlo
CARTELA_DIA_ALTO = ajuste("CARTELA_DIA_ALTO", 0.04)   # G016: mayúsculas de la cartela de día (CARTELAS_DIA), en partes del alto; 0.022 = como antes (en el móvil no se leía)


def _leer(c, t0, t1, w=640):
    """Los fotogramas de [t0, t1) del bruto, a w px de ancho."""
    n = round((t1 - t0) * FPS); h = 2 * round(w * AH / AW / 2)
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t0}", "-i", bruto(c), "-frames:v", str(n), "-vf", f"fps={FPS},scale={w}:{h}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def _detectar(c, t0, t1, fr=None):
    """(k, [caras de cada fotograma de [t0, t1) del bruto]): lo que ve el detector a 640 px de ancho; k lo pasa a px del lienzo."""
    fr = _leer(c, t0, t1) if fr is None else fr; h, w = fr.shape[1:3]
    det = cv2.FaceDetectorYN.create(f"{os.path.dirname(AQUI)}/modelos/face_detection_yunet_2023mar.onnx", "", (w, h), 0.6, 0.3, 50)
    return AW / w, [[] if cs is None else cs for cs in (det.detect(im)[1] for im in fr)]


def cara_fotogramas(c, t0, t1, caja):
    """[x, y] de la cara en cada fotograma de [t0, t1) del bruto, en px del lienzo; None si se ve en menos del 60 %. `caja`: (x, y, medio
    ancho) de por dónde anda. seguir() arranca en esa mediana: con la cámara moviéndose, la X
    entraba 3 puntos a la derecha y 8 por debajo de su sitio y tardaba casi 2 s en llegar (casa-creadores 7:35, 2026-12-24)."""
    k, fr = _detectar(c, t0, t1); x, y, ancho = caja[0] / k, caja[1] / k, caja[2] * 2 / k; ve = {}
    for i, cs in enumerate(fr):
        for r in sorted(cs, key=lambda r: np.hypot(r[0] + r[2] / 2 - x, r[1] + r[3] / 2 - y))[:1]:
            if np.hypot(r[0] + r[2] / 2 - x, r[1] + r[3] / 2 - y) < (1.0 if ve else 3.0) * ancho * (1 + 0.2 * (i - max(ve, default=i))):      # más lejos es otra persona
                x, y, ancho = float(r[0] + r[2] / 2), float(r[1] + r[3] / 2), float(r[2]); ve[i] = (x * k, y * k)
    if len(ve) < 0.6 * max(len(fr), 1): return None
    q = sorted(ve); return [[float(np.interp(i, q, [ve[j][e] for j in q])) for e in (0, 1)] for i in range(len(fr))]


def caras_tramo(c, t0, t1):
    """Cada cara que se ve en [t0, t1) del bruto, mirándola en todos sus fotogramas: lo mismo que da Caras.en, de mayor a menor. Caras solo
    guarda la más grande de cada muestra, que suele ser la de quien habla."""
    k, fr = _detectar(c, t0, t1); hilos = []
    for i, cs in enumerate(fr):
        for r in cs:
            x, y, w = float(r[0] + r[2] / 2) * k, float(r[1] + r[3] / 2) * k, float(r[2]) * k
            h = min((h for h in hilos if h[-1][0] < i), key=lambda h: np.hypot(h[-1][1] - x, h[-1][2] - y), default=None)
            if h and np.hypot(h[-1][1] - x, h[-1][2] - y) < 0.8 * w * (1 + 0.1 * (i - h[-1][0])): h.append((i, x, y, w))      # más lejos es otra persona
            else: hilos.append([(i, x, y, w)])
    r = []
    for h in hilos:
        _, x, y, w = np.array(h).T
        r.append({"cx": float(np.median(x)), "cy": float(np.median(y)), "w": float(np.median(w)), "wmax": float(w.max()), "x0": float(x.min()), "x1": float(x.max()), "y0": float(y.min()), "y1": float(y.max()), "cob": len(h) / len(fr)})
    return sorted((c_ for c_ in r if c_["cob"] >= 0.6), key=lambda c_: -c_["w"])


def src2out(c, t):
    """Frame de salida (y pieza) en que se ve el segundo t del bruto c."""
    f = round(t * FPS)
    for p in P:
        if p["clip"] == c and p["speed"] == 1 and p["k"] == "T" and p["in"] <= f < p["out"]: return p["o"] + f - p["in"], p
    for p in P:
        if p["clip"] == c and p["speed"] == 1 and p["n"] > F(1.6) and p["in"] <= f < p["out"]: return p["o"] + f - p["in"], p
    raise SystemExit(f"{c} {t}s no está en el montaje")


_TRK_TAPADO = 0.0
# --legado: para retocar un vídeo YA ENTREGADO con una versión anterior de la skill. Las comprobaciones que se añadieron
# después (REPETIDO, PISA) avisan pero no paran, para poder corregir un detalle sin rehacer el vídeo entero. Lo que nunca
# se deja pasar: un texto que se sale del cuadro ni un rótulo con flecha sobre el plano equivocado. (planto-estanque,
# 2026-11-17: la v3.5 paraba en 46 REPETIDO y 3 PISA sobre un vídeo ya aprobado.)
LEGADO = "--legado" in sys.argv or os.environ.get("PLAN_LEGADO") == "1"
def parar(msg):
    if LEGADO: print("LEGADO (aviso, no para): " + msg)
    else: raise SystemExit(msg)


def _paso(a, b, x0, y0, x1, y1):
    """(cuánto se mueve lo que hay en esa caja del fotograma a al b, cuántos puntos lo dicen); (None, 0) si no se puede medir."""
    m = np.zeros(a.shape, np.uint8); m[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)] = 255
    p0 = cv2.goodFeaturesToTrack(a, 80, 0.01, 4, mask=m)
    if p0 is None: return None, 0
    p1, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p0, None, winSize=(31, 31), maxLevel=3)
    pb, stb, _ = cv2.calcOpticalFlowPyrLK(b, a, p1, None, winSize=(31, 31), maxLevel=3)
    ok = (st.ravel() == 1) & (stb.ravel() == 1) & (np.linalg.norm((pb - p0).reshape(-1, 2), axis=1) < 1.0)
    return (np.median((p1 - p0)[ok].reshape(-1, 2), axis=0), int(ok.sum())) if ok.sum() >= 4 else (None, 0)


def seguir(c, t0, t1, caja):
    """Seguimiento a 960 px de ancho; devuelve [x, y] por frame en px del lienzo.
    Lucas-Kanade (ida y vuelta: solo cuentan los puntos que vuelven a su sitio) + mediana, y una COMPROBACIÓN DE ASPECTO:
    el recorte del sujeto del primer fotograma se compara en cada frame con lo que hay en el punto. Si algo lo tapa (una
    mano que pasa, alguien que cruza) el punto se queda quieto en vez de irse con lo que tapa, y cuando el sujeto vuelve a
    verse se le busca alrededor y se recupera. Por qué (alimentacion, 2026-11-17): en «HIBISCUS» pasó un guante por
    delante de la flor y la flecha se fue con la mano hasta quedarse 150 px al lado, en una hoja."""
    global _TRK_TAPADO
    n = round((t1 - t0) * FPS); sw = 960; sh = 2 * round(sw * AH / AW / 2); k = AW / sw
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t0}", "-i", bruto(c), "-frames:v", str(n), "-vf", f"fps={FPS},scale={sw}:{sh}", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, sh, sw); cx, cy, r = [v / k for v in caja]; pos = [[cx, cy]]
    r = max(r, 10.0); R = int(round(r))
    def recorte(im, x, y, rr):
        x0, y0 = int(round(x)) - rr, int(round(y)) - rr
        if x0 < 0 or y0 < 0 or x0 + 2 * rr > sw or y0 + 2 * rr > sh: return None
        return im[y0:y0 + 2 * rr, x0:x0 + 2 * rr]
    def parecido(im, x, y):
        p = recorte(im, x, y, R)
        return -1.0 if p is None or ref is None else float(cv2.matchTemplate(p, ref, cv2.TM_CCOEFF_NORMED)[0, 0])
    ref = recorte(fr[0], cx, cy, R); tapado = 0
    for i in range(1, len(fr)):
        nx, ny = cx, cy; paso = 0.0; d, buenos = _paso(fr[i - 1], fr[i], cx - r, cy - r, cx + r, cy + r)
        if d is not None: nx, ny = cx + float(d[0]), cy + float(d[1]); paso = float(np.hypot(*d))
        # se acepta el paso si el sujeto se sigue pareciendo, o si es un paso pequeño y con muchos puntos de acuerdo (un
        # animal que come cambia de forma, pero no salta); lo que se rechaza es el salto de algo que pasa por delante
        if ref is None or parecido(fr[i], nx, ny) >= 0.45 or (buenos >= 8 and paso < 0.35 * r): cx, cy = nx, ny
        else:      # tapado o perdido: se busca el sujeto alrededor; si no aparece, el punto se queda donde estaba
            tapado += 1; S = int(3 * r)
            x0, y0 = max(0, int(cx) - S - R), max(0, int(cy) - S - R); x1, y1 = min(sw, int(cx) + S + R), min(sh, int(cy) + S + R)
            zona = fr[i][y0:y1, x0:x1]
            if zona.shape[0] > 2 * R and zona.shape[1] > 2 * R:
                res = cv2.matchTemplate(zona, ref, cv2.TM_CCOEFF_NORMED); _, sc, _, (bx, by) = cv2.minMaxLoc(res)
                if sc >= 0.6: cx, cy = x0 + bx + R, y0 + by + R
        pos.append([cx, cy])
    _TRK_TAPADO = tapado / max(len(fr) - 1, 1)
    pos = np.array(pos) * k
    q = np.ones(5) / 5; sm = np.stack([np.convolve(np.pad(pos[:, j], 2, mode="edge"), q, "valid") for j in (0, 1)], 1)
    return sm.round(1).tolist()


# ---- el nombre sobre la cabeza (TRK con {"cabeza": True}) ----
# En un vídeo de grupo no se sabe quién es quién (casa-creadores salió sin un solo nombre). Así lo hacen Rubén Holgado (3 vídeos) y Plex: sin
# flecha, centrado encima, pegado a la cabeza, 1–3 s (_repaso/NOTAS_vlog.md, 2026-12-25). seguir() no vale: sigue un punto, no sabe que la cara
# crece (si la cámara se acerca, el nombre acaba en la frente), y el detector solo tiembla de 1 a 6 px por fotograma.
_f_nom = f"{TRABAJO}/nombres.json"; _nombres = json.load(open(_f_nom)) if os.path.exists(_f_nom) else {}
def _suave(a, s=0.27 * FPS):      # media en campana; los extremos siguen en recta, para que al entrar y al irse no se quede atrás
    n = int(3 * s); q = np.exp(-0.5 * (np.arange(-n, n + 1) / s) ** 2)
    return np.convolve(np.pad(np.asarray(a, float), n, mode="reflect", reflect_type="odd"), q / q.sum(), "valid") if len(a) > 1 else np.asarray(a, float)


def seguir_cabeza(c, t0, t1, caja):
    """{"cara": [[x, y, ancho, alto] por fotograma], "otras": [[las demás caras]], "vista": parte en que se la ve, "hueco": s seguidos sin verla}.
    El detector dice dónde está y cómo es de grande; el movimiento de un fotograma al siguiente se mide dentro de su cara. Una cara que no está
    donde toca o es de otro tamaño es OTRA persona: no se coge. Sin cara (de espaldas, un animal), sigue la caja a tamaño fijo, con seguir()."""
    fr = _leer(c, t0, t1); k, cs = _detectar(c, t0, t1, fr); cs = [list(o) for o in cs]; g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in fr]; n = len(fr)
    x, y, w = caja[0] / k, caja[1] / k, 2 * caja[2] / k; h = 1.3 * w; cam = np.zeros(2); C = []; ve = {}; otras = []
    for i in range(n):
        if i:
            d, _ = _paso(g[i - 1], g[i], x - 0.45 * w, y - 0.5 * h, x + 0.45 * w, y + 0.5 * h)
            if d is not None: cam = cam + d; x += float(d[0]); y += float(d[1])
        C.append(cam); mia = min(cs[i], key=lambda r: np.hypot(r[0] + r[2] / 2 - x, r[1] + r[3] / 2 - y), default=None)
        if mia is not None and np.hypot(mia[0] + mia[2] / 2 - x, mia[1] + mia[3] / 2 - y) < 0.8 * w and (0.6 if ve else 0.4) < mia[2] / w < (1.7 if ve else 2.5):
            x, y, w, h = float(mia[0] + mia[2] / 2), float(mia[1] + mia[3] / 2), float(mia[2]), float(mia[3]); ve[i] = (x, y, w, h)
        else: mia = None
        otras.append([[round(float(v) * k) for v in (r[0], r[1], r[0] + r[2], r[1] + r[3])] for r in cs[i] if r is not mia])
    q = sorted(ve); vista = len(q) / max(n, 1); hueco = max((b - a - 1 for a, b in zip([-1] + q, q + [n])), default=n) / FPS
    if vista < 0.6: cara = [[px, py, 2 * caja[2], 2 * caja[2]] for px, py in seguir(c, t0, t1, caja)]
    else:
        C = np.array(C); col = [C[:, e] + _suave(np.interp(range(n), q, [ve[j][e] - C[j][e] for j in q])) for e in (0, 1)] + [_suave(np.interp(range(n), q, [ve[j][e] for j in q])) for e in (2, 3)]
        cara = (np.stack(col, 1) * k).round(1).tolist()
    return {"cara": cara, "otras": otras, "vista": vista, "hueco": hueco}


def nombre(c, t0, n, caja, txt, lado, enc, k0=0, dice=False):
    """{"pos": la cara, "en": el centro del nombre} por fotograma, en px de pantalla; None si no hay sitio, y dice por qué. enc: (zoom, x, y) del
    plano en cada fotograma, desde el k0 del tramo. Un solo sitio para todo el rato (que no salte): encima; si no, al lado pedido; si no, al otro.
    dice: es una réplica, no un nombre (la letra es otra)."""
    k = f"{c} {t0:.3f} {n} {caja}"
    if k not in _nombres: _nombres[k] = seguir_cabeza(c, t0, t0 + n / FPS, caja); json.dump(_nombres, open(_f_nom, "w"))      # leer el bruto 4K tarda: una vez
    s = _nombres[k]; C = np.array(s["cara"])[k0:k0 + len(enc)]; n = len(C); t0 += k0 / FPS; z, x0, y0 = np.array(enc, float)[:n].T
    X, Y, A, H = C.T * z - np.array([x0, y0, 0 * z, 0 * z]); otras = [[np.array(r) * e[0] - [e[1], e[2], e[1], e[2]] for r in o] for o, e in zip(s["otras"][k0:], enc)]
    m, a = np.array(caja_nombre(txt, dice)) / 2; aire = 0.02 * AH; aviso, que = ("AVISO RÉPLICA", "la réplica") if dice else ("AVISO NOMBRE", "el nombre")      # media caja del nombre
    sitios = {"encima": (np.clip(X, AW * MARGEN + m, AW * (1 - MARGEN) - m), np.maximum(Y - 0.75 * H - aire - a, 0.03 * AH + a))}      # 0,75: media cara y el pelo
    for l in ("izq", "der") if lado == "izq" else ("der", "izq"): sitios[l] = (X + (-1 if l == "izq" else 1) * (0.75 * A + aire + m), Y - 0.15 * H)
    def falla(i, cx, cy):
        aparte = lambda r: np.hypot(max(r[0] - cx - m, cx - m - r[2], 0), max(r[1] - cy - a, cy - a - r[3], 0))      # del nombre a esa cara; 0 = la pisa
        suya = aparte((X[i] - A[i] / 2, Y[i] - H[i] / 2, X[i] + A[i] / 2, Y[i] + H[i] / 2)); ajena = min(map(aparte, otras[i]), default=AW)
        if not (0 < X[i] < AW and 0 < Y[i] < AH) or cx - m < 0.02 * AW or cx + m > 0.98 * AW: return "se va del cuadro"
        return "no cabe" if not suya else "tapa otra cara" if not ajena else f"parece {que} del de al lado" if ajena < 1.5 * suya else None
    no = []; sitio = None
    for l, (cx, cy) in sitios.items():
        mal = [(i, p) for i, p in enumerate(map(falla, range(n), cx, cy)) if p]
        if len(mal) < 3: sitio = l; break      # uno o dos fotogramas sueltos son un fallo del detector, no una cara
        no.append(f"{l} {mal[0][1]} ({t0 + mal[0][0] / FPS:.2f}–{t0 + mal[-1][0] / FPS:.2f} s de {c[-6:]})")
    if not sitio: print(f"{aviso}: «{txt}» no se pone: {' · '.join(no)}. Déjalo solo mientras hay sitio o elige otro momento"); return None
    print(f"{que[3:]} {txt}: {sitio}" + (f" ({' · '.join(no)})" if no else "") + f"; cara vista el {s['vista'] * 100:.0f} %")
    if s["vista"] < 0.6: print(f"{aviso}: a «{txt}» no se le ve la cara: {que} sigue lo que había en la caja. Mira su trk_N.jpg (hoja_seguimiento.py)")
    elif s["hueco"] > 0.7: print(f"{aviso}: a «{txt}» se le pierde la cara {s['hueco']:.1f} s seguidos: mira su trk_N.jpg (hoja_seguimiento.py)")
    return {"pos": np.stack([X, Y], 1).round(1).tolist(), "en": np.stack([cx, cy], 1).round(1).tolist()}


items = []; esp = []; TRK_PRINCIPAL = []   # TRK de 7 campos: se comprueban DESPUÉS de pegar los BROLL
# ---- rótulos con seguimiento: (clip, t0, t1 del bruto, caja inicial [cx, cy, medio lado] en px del lienzo, grande, pequeño, lado) ----
# con {"cabeza": True} detrás de todo, el nombre sobre la cabeza: la caja es la de su cara (centro y medio ancho); «pequeño» no se usa
_trk = [(t[:-1], t[-1]) if isinstance(t[-1], dict) else (t, {}) for t in TRK]
for t, op in _trk:
    if set(op) - {"cabeza", "dice"} or op.get("dice") and not op.get("cabeza") or op.get("cabeza") and t[5]: raise SystemExit(f'TRK «{t[4]}»: las opciones son {{"cabeza": True}} (su nombre) y {{"cabeza": True, "dice": True}} (lo que calla), y con ellas solo va ese texto (el pequeño, "")')
    if op.get("dice") and len(re.findall(r"\w+", t[4])) > 3: print(f"AVISO RÉPLICA: «{t[4]}» tiene más de 3 palabras: en un segundo no se lee")
_dos = [t[4] for t, op in _trk if op.get("cabeza") and not op.get("dice")]
for x in sorted({x for x in _dos if _dos.count(x) > 1}): print(f"AVISO NOMBRE: «{x}» sale {_dos.count(x)} veces: solo va la primera vez que se ve a esa persona")
TRK_REC = [(*t, op) for t, op in _trk if len(t) == 8]; NOMBRES = []      # con ancla: van sobre un plano de RECURSO (se colocan después de BROLL)
for c, t0, t1, caja, grande, peq, lado, op in [(*t, op) for t, op in _trk if len(t) == 7]:
    o0, p = src2out(c, t0); o1, p1 = src2out(c, t1 - 0.04)
    assert p is p1, f"rótulo con seguimiento cruza un corte: {c} {t0}-{t1}"
    if op.get("cabeza"):
        n = round((t1 - t0) * FPS); fin = p["o"] + p["n"] - o0; n = fin if abs(fin - n) <= F(0.32) else n      # se va CON el corte, no unos fotogramas antes
        NOMBRES.append((o0, n, c, t0, caja, grande, lado, op.get("dice", False)))
        continue
    resto = (p["o"] + p["n"] - o1) / FPS; extra = min(2.6, resto - 0.4) if resto > 1.6 else 0     # zoom al detalle después del rótulo
    if grande not in DETALLE: extra = 0      # solo donde se ha comprobado a ojo que el seguimiento aguanta
    pos = seguir(c, t0, t1 + extra, caja); n = round((t1 - t0) * FPS)
    items.append({"t": "trk", "f0": o0, "f1": o0 + n, "pos": pos[:n], "grande": grande, "peq": peq, "lado": lado})
    esp.append({"tipo": "fijo", "z": 1.0, "f0": o0 - F(0.4), "f1": o0 + n})
    TRK_PRINCIPAL.append((items[-1], esp[-1], c, t0, caja))
    if extra:
        cx, cy = np.median(np.array(pos[n:]), axis=0); esp.append({"tipo": "detalle", "z": 1.6, "t": F(0.4), "f0": o0 + n, "f1": o0 + len(pos), "cx": float(cx), "cy": float(cy)})
    mov = np.ptp(np.array(pos), axis=0)
    print("seguimiento", grande, round(o0 / FPS, 1), "s; desplazamiento", mov.round(), "detalle", round(extra, 1), "s")
    if _TRK_TAPADO > 0.2: print(f"AVISO TRK: «{grande}»: el sujeto está tapado o no se reconoce el {_TRK_TAPADO * 100:.0f} % del tramo (el punto se queda quieto mientras): mira su trk_N.jpg")
    if max(mov) > 3 * max(caja[2], 40):      # un sujeto pequeño con la cámara casi quieta no se mueve 300 px: sigue al fondo
        print(f"AVISO TRK: el seguimiento de «{grande}» se mueve {max(mov):.0f} px (más de 3 veces el medio lado, {caja[2]}): puede haberse ido al fondo. Mira su trk_N.jpg (hoja_seguimiento.py)")

# ---- especiales: frase fuerte, entrada animada, dato ----
for c, fr, n in FUERTES:
    a, b = buscar(W, c, fr, n); f0 = int(W[a]["o0"]) - F(0.08); esp.append({"tipo": "fuerte", "z": Z_FUERTE, "f0": f0, "f1": max(int(round(W[b]["o1"])) + F(0.12), f0 + F(0.64))})
for c, fr, n, z in ENTRADAS:
    a, b = buscar(W, c, fr, n); f0 = int(W[a]["o0"]) - F(0.08); esp.append({"tipo": "entra", "z": z, "f0": f0, "f1": max(int(round(W[b]["o1"])) + F(0.12), f0 + F(1.6))})
for i, (an, grande, peq, d) in enumerate(DATOS):
    a, b = buscar(W, *an); f0 = int(W[a]["o0"]) - F(0.08)
    esp.append({"tipo": "dato", "z": 1.3, "ax": 0.3 if i % 2 == 0 else 0.7, "f0": f0, "f1": max(int(round(W[b]["o1"])) + F(0.12), f0 + F(d)), "grande": grande, "peq": peq})
orden = sorted(esp, key=lambda e: e["f0"])
for x, y in zip(orden, orden[1:]):
    if y["f0"] < x["f1"]: print("AVISO: especiales solapados", x["tipo"], x["f0"], x["f1"], y["tipo"], y["f0"]); x["f1"] = y["f0"]

# estilo motion: mientras el presentador va en tarjeta o en pantalla partida, el montaje se queda a ×1,0 (sin saltos dentro de su caja)
from motion_plan import fijos_motion
_FIJOS = fijos_motion(plan, L, F, FPS, ajuste)
esp += [{"tipo": "fijo", "z": 1.0, "f0": a, "f1": b, "motion": True} for a, b in _FIJOS]
_CARAS = Caras(TRABAJO)
vid = planos_de_voz(P, W, _CARAS, esp, L.secciones, oidas=lambda c: palabras(c) if os.path.exists(f"{TRANSCRIPCIONES}/{c}.w.json") else [])
for v in vid:      # y el plano que solo pisa un trozo del bloque (el deslizamiento empieza 0,4 s antes del ancla, en la frase anterior): entero a ×1,0
    if not v["b"] and any(a < v["o"] + v["n"] and b > v["o"] for a, b in _FIJOS) and ("esp" not in v or esp[v["esp"]].get("motion")):
        v.update(z0=1.0, z1=1.0, t=0, quieto=True)
def _plano(fr): return next((v for v in vid if v["o"] <= fr < v["o"] + v["n"]), None)
_mm = lambda f: f"{int(f / FPS // 60)}:{f / FPS % 60:04.1f}"
seguida = lambda x, y: x["clip"] == y["clip"] and x["speed"] == y["speed"] and abs(x["in"] + x["n"] * x["speed"] - y["in"]) <= 1      # la misma toma, sin salto
def cortar(f):   # parte el plano que contiene el frame f
    for i, v in enumerate(vid):
        if v["o"] < f < v["o"] + v["n"]:
            k = f - v["o"]; b = dict(v); b["in"] = v["in"] + round(k * v["speed"]); b["n"] = v["n"] - k; b["o"] = f
            if b.get("t"): b["z0"] = b["z1"]; b["t"] = 0; b.pop("abre", None)
            elif v["z0"] != v["z1"]: b["z0"] = v["z1"] = v["z0"] + (v["z1"] - v["z0"]) * k / v["n"]      # un recurso con deriva: cada trozo, su parte del camino
            v["n"] = k
            vid.insert(i + 1, b); return


# ---- tramo TRANQUILO: en lo serio la cámara deja de jugar ----
# El motor alterna escalas siempre, también cuando alguien cuenta algo que duele. En 4 refs de vlog de 4 canales, ahí no hay un golpe
# sobre quien habla, de 50 s a 14 min seguidos (_repaso/NOTAS_vlog.md § 6, 2026-12-25). Se quita DESPUÉS de repartir las escalas, y no con un especial «fijo»:
# el «fijo» no gasta turno en la rotación, y cambiaba los planos de fuera del tramo. Va antes que las reacciones, los vaivenes y los recursos.
_tranq = []; en_tranq = lambda f: any(a <= f < b for a, b in _tranq); quieto = lambda v: v.get("quieto") == "tranquilo"
for a0, a1 in TRANQUILO:
    f0, f1 = L.ancla(a0), L.ancla(a1); cs = [v["o"] for v in vid] + [L.total]
    # el tramo se estira hasta el corte de al lado: fuera no queda un trocito de menos de 0,8 s a otra escala, que se vería como un parpadeo
    f0, f1 = max((x for x in cs if f0 - F(0.8) <= x <= f0 + F(0.16)), default=f0), min((x for x in cs if f1 - F(0.16) <= x <= f1 + F(0.8)), default=f1)
    if f1 <= f0: raise SystemExit(f"TRANQUILO: el tramo que empieza en {f0 / FPS:.1f} s acaba en {f1 / FPS:.1f} s: revisa sus dos anclas")
    cortar(f0); cortar(f1); _tranq.append((f0, f1))
    for v in vid:
        if f0 <= v["o"] < f1: v.update(z0=1.0, z1=1.0, t=0, quieto=v.get("quieto") or "tranquilo")
for i, e in enumerate(esp):
    if e["tipo"] in ("entra", "detalle") and any(v.get("esp") == i and quieto(v) for v in vid): print(f"TRANQUILO: quitado el zoom de {'ENTRADAS' if e['tipo'] == 'entra' else 'DETALLE'} de {e['f0'] / FPS:.1f} s")


# ---- el contador que SALTA (MARCADORES con una lista): debajo, la toma no cambia de tamaño ----
# En 4 retos de 3 canales el número pasa de 5 a 15 en el fotograma del corte, sobre la misma toma y a la misma escala: se quita lo aburrido y se ve
# cuánto se ha quitado (_repaso/NOTAS_reto.md § 1, 2026-12-25). Aquí se van los cortes de escala automáticos; el golpe que se pide a mano se respeta.
_cuentan = [(L.ancla(a), L.ancla(a) + F(d)) for a, d, hasta, *_ in MARCADORES if isinstance(hasta, (list, tuple))]
bajo_contador = lambda f0, f1: any(a + F(0.2) < f1 and b - F(0.2) > f0 for a, b in _cuentan)      # por unos fotogramas no cuenta: se pegará al corte
for v in vid:
    if "esp" not in v and bajo_contador(v["o"], v["o"] + v["n"]): v.update(z0=1.0, z1=1.0, t=0)


# ---- golpe a la cara que CALLA (REACCIONES): a escala fija, de corte a corte, sobre lo que se ve en ese momento ----
# FUERTES pide una frase, y en una pieza V sin charla ni se mira. En 10–11 de las 15 refs de vlog (6 canales) el golpe va también a quien escucha
# o se queda mudo: 0,5–1,6 s y vuelta a ×1,0 (_repaso/NOTAS_vlog.md § 6, 2026-12-25). Va antes que los vaivenes y los recursos, que mandan sobre él.
_f_mir = f"{TRABAJO}/reacciones.json"; _miradas = json.load(open(_f_mir)) if (REACCIONES or PANEL or ABRE) and os.path.exists(_f_mir) else {}
def mirar(c, t, d):      # leer el bruto tarda de 5 a 30 s por golpe en 4K: lo mirado se guarda para la próxima vez
    q = f"{c} {t:.3f} {d:.3f}"
    if q not in _miradas: _miradas[q] = caras_tramo(c, t, t + d); json.dump(_miradas, open(_f_mir, "w"))
    return _miradas[q]
def cual(cs, cx, cy):
    """(la cara a la que va el zoom | None, por qué no se puede | None). Con cx, cy, la que haya ahí, si la hay; sin ellos, la única que se vea."""
    if cx is not None: return next((c for c in sorted(cs, key=lambda c: np.hypot(c["cx"] - cx, c["cy"] - cy)) if np.hypot(c["cx"] - cx, c["cy"] - cy) < 1.5 * c["w"] and c["cob"] >= 0.85), None), None
    cs = [c for c in cs if c["w"] >= 0.03 * AW]      # más pequeña, ni con el golpe se le ve el gesto
    if len(cs) > 1: return None, f"hay {len(cs)} caras; di cuál: " + " · ".join(f'{{"cx": {c["cx"]:.0f}, "cy": {c["cy"]:.0f}}}' for c in cs)      # con varias no se adivina: el programa no sabe quién habla
    if not cs or cs[0]["cob"] < 0.85: return None, f"la cara {'se ve a ratos' if cs else 'no se ve'}: pon cx, cy o elige otro momento"
    return cs[0], None
def reaccion(k, f0, seg, z=Z_FUERTE, cx=None, cy=None, musica=True):
    """Pone el golpe k en f0. Devuelve por qué no se puede, o None si ha quedado puesto."""
    v = _plano(f0); golpe = "ya hay un golpe, una cifra o un rótulo pegado al sujeto"
    if v is None: return "ahí no hay plano"
    if quieto(v): return "va en un tramo tranquilo"
    if v.get("quieto"): return "el presentador va en tarjeta o en pantalla partida"
    if "esp" in v or v.get("reac"): return golpe
    if v.get("t") and f0 < v["o"] + v["t"]: return "el plano se está abriendo todavía (principio de capítulo): ánclala después"
    i = j = vid.index(v); libre = lambda x: "esp" not in x and not x.get("reac") and not x.get("t") and not quieto(x)
    while j + 1 < len(vid) and libre(vid[j + 1]) and vid[j + 1]["clip"] == v["clip"] and vid[j + 1]["speed"] == v["speed"] and abs(vid[j]["in"] + vid[j]["n"] * v["speed"] - vid[j + 1]["in"]) <= 1: j += 1      # la misma toma sigue tras un corte de escala
    if f0 - v["o"] < F(0.32): f0 = v["o"]      # ni antes ni después queda un plano de un puñado de fotogramas
    f1 = min(f0 + F(seg), vid[j]["o"] + vid[j]["n"]); u = _plano(f1 - 1)
    if u["o"] + u["n"] - f1 < F(0.32): f1 = u["o"] + u["n"]
    if f1 - f0 < F(0.5): return f"el plano se acaba {f1 - f0} fotogramas después: ánclala antes"
    if any(it["f0"] < f1 and it["f1"] > f0 for it in items): return golpe      # aquí solo hay rótulos con seguimiento
    for x in ([vid[i - 1]] if i and f0 == v["o"] else []) + [x for x in vid if x["o"] == f1]:
        if x["clip"] == v["clip"] and x["z1"] > 1.01 and not libre(x): return "va pegada a otro golpe: entre dos se vuelve a ×1,0"
    if cx is not None and max(cx, cy) <= 1: cx, cy = cx * AW, cy * AH
    cara, por = cual(mirar(v["clip"], (v["in"] + (f0 - v["o"]) * v["speed"]) / FPS, (f1 - f0) * v["speed"] / FPS), cx, cy)
    if por: return por
    m = {**v, "o": f0, "n": f1 - f0, "in": v["in"] + round((f0 - v["o"]) * v["speed"]), "t": 0, "ax": 0.5, "ay": CARA_Y, "reac": k, **({} if musica else {"calla": 1})}      # calla: paso6 quita ahí la música
    pide = min(z, Z_FUERTE); z = min(z, 1.8, CARA_MAX * AW / cara["w"] if cara else 1.8); m.update(z0=z, z1=z, cx=cara["cx"] if cara else cx, cy=cara["cy"] if cara else cy)
    if cara: contener(m, cara)
    else: m["ay"] = 0.5; print(f"AVISO REACCIÓN: en {f0 / FPS:.1f} s no se le sigue la cara (de perfil, tapada): el golpe va fijo al punto dado; míralo con ver.py al principio y al final")
    if m["z1"] < 1 + (pide - 1) / 2: return f"la cara ya es grande, se mueve o está en un borde: solo cabe ×{m['z1']:g}"
    w, h = medidas(v["clip"]); real = min(h, w * AH / AW) / m["z1"]      # 916 líneas (2,7K a ×1,65) se ven tan limpias como 1200 (4K a ×1,8); un 1080p a ×1,65 se queda en 654
    if real < 720: print(f"AVISO REACCIÓN: en {f0 / FPS:.1f} s el golpe ×{m['z1']:g} deja {real:.0f} líneas del bruto: se verá blando; baja z")
    cortar(f0); cortar(f1); a = next(i for i, x in enumerate(vid) if x["o"] == f0); b = next((i for i, x in enumerate(vid) if x["o"] == f1), len(vid)); vid[a:b] = [m]
    for x in vid[max(a - 1, 0):a] + vid[a + 1:a + 2]:      # G002: antes y después, la misma toma a ×1,0
        if x["clip"] == m["clip"] and libre(x): x.update(z0=1.0, z1=1.0)
_reac = [(L.ancla(a), reaccion(k, L.ancla(a), seg, **(op[0] if op else {}))) for k, (a, seg, *op) in enumerate(REACCIONES, 1)]
# ---- zoom de vaivén y zoom lento hacia un remate (dinamica.filtro_zoom, "anim"): solo si el plan.py los pide ----
for a, *op in VAIVENES:
    fr = L.ancla(a); v = _plano(fr); o = {"z": 1.26, "ent": 8, "aguanta": 35, "sal": 8, **(op[0] if op else {})}
    if v and quieto(v): print(f"TRANQUILO: quitado el vaivén de {fr / FPS:.1f} s"); continue
    if v is None or v.get("t") or v.get("reac"): print(f"AVISO: vaivén en {fr} sin plano o sobre un zoom animado o una reacción; se salta"); continue
    # la SALIDA entra entera antes del corte (Plex sale en 8–9 f): si no cabe, se acorta lo que aguanta (Windows, banco)
    queda = v["o"] + v["n"] - fr
    if o["ent"] + o["aguanta"] + o["sal"] > queda:
        o["aguanta"] = max(0, queda - o["ent"] - o["sal"])
        if o["ent"] + o["sal"] > queda: print(f"AVISO VAIVÉN: en {fr / FPS:.1f} s quedan {queda} f de plano y el vaivén necesita {o['ent'] + o['sal']}: muévelo antes o quítalo"); continue
        print(f"vaivén en {fr / FPS:.1f} s: aguanta {o['aguanta']} f para salir antes del corte")
    v["anim"] = {"tipo": "vaiven", "desde": fr - v["o"], **o}
for a, seg, *op in ZOOM_REMATE:
    r = L.ancla(a); v = _plano(max(0, r - 1)); o = {"vel": 0.04, **(op[0] if op else {})}
    if v and quieto(v): print(f"TRANQUILO: quitado el zoom al remate de {r / FPS:.1f} s"); continue
    if v is None or v.get("t") or v.get("reac"): print(f"AVISO: zoom al remate en {r} sin plano o sobre un zoom animado o una reacción; se salta"); continue
    ini = max(0, r - F(seg) - v["o"])
    if (r - v["o"] - ini) < F(3): print(f"AVISO ZOOM REMATE: en {r / FPS:.1f} s la rampa solo dura {(r - v['o'] - ini) / FPS:.1f} s (el plano empieza ahí); Plex la hace de ~7 s: empieza antes o elige otro plano")
    v["anim"] = {"tipo": "rampa", "desde": ini, "hasta": r - v["o"], **o}
    # el remate llega POR CORTE de vuelta a la escala de antes (Plex); si el plano sigue, se parte en el remate (Windows, banco)
    if r < v["o"] + v["n"] - 2:
        i = vid.index(v); k = r - v["o"]; b = dict(v); b["in"] = v["in"] + round(k * v.get("speed", 1)); b["n"] = v["n"] - k; b["o"] = r; v["n"] = k
        b.pop("anim", None); b["z0"] = b["z1"] = 1.0 if v["z1"] <= 1.0 else v["z1"]; vid.insert(i + 1, b)


# ---- planos de recurso sobre la voz ----
#   (ancla, clip, segundo, duración s | None = hasta el final de la pieza[, (zoom, cx, cy)])
#   (zoom, cx, cy): zoom fijo a ese punto del bruto. (None, cx, cy): el corte de escala a la mitad de un recurso largo
#                   (×1,0 -> ×1,25) se cierra hacia (cx, cy) en vez de al centro: hacia el SUJETO (Lucas, 2026-11-17: el
#                   ×1,25 al centro dejaba la tortuga abajo, tapada por el rótulo: «el zoom un poco más centrado en la tortuga»).
#                   RECURSO_PARTE (ajuste): segundos desde los que un recurso se parte SOLO; 0 = nunca (documental), solo con (None, cx, cy).
#   (ancla, [(clip, segundo, duración[, (zoom, cx, cy)]), …]): VARIOS planos seguidos sobre la misma voz (montaje). Para
#                   el tráiler-resumen: «más de 100 animales» con tres animales distintos de 1,5–2 s, no un plano de 6 s.
#   (ancla, "@sync:<clip>", duración | None[, zoom]): la OTRA CÁMARA en el MISMO instante que suena la voz (SINCRO en
#                   proyecto.py, medido con sincro.py). El segundo sale del montaje (pieza de voz que suena + desfase), nunca
#                   a mano, y el plano no pasa del final de esa pieza. Zoom (1,9 si no se da) con la cara a ~30 % del alto.
#                   Por qué: vaciamos-estanque-2 (2026-11-19), «hay lag con mi voz y mis labios»: un plano de la Sony puesto
#                   a ojo iba 0,47 s adelantado y otros dos eran de otra toma de la misma frase.
#   …, {"deriva": "dentro" | "fuera"}) al final de un recurso, o de un plano de la lista: zoom lento y recto de principio a fin,
#                   para lo que está QUIETO (una foto pasada a clip, un trípode). Va hacia el punto de (zoom | None, cx, cy), o al
#                   centro, y ese plano no se parte. Nunca solo: se pide. Por qué: en 10 de 13 refs de documental lo quieto se
#                   mueve así, con el mismo recorrido dure lo que dure (×1,04–1,08): dentro, mirar a uno; fuera, el grupo o la despedida.
#   …, {"entero": True}) en el mismo sitio: un clip que no es 16:9 (vertical de móvil, 4:3) sale completo sobre su propio desenfoque
#                   (dinamica.al_lienzo), sin zoom y sin partirse. Sin pedirlo se recorta al centro: de un 9:16 queda menos de un tercio.
#   …, {"momento": "luego" | "antes"}) al final del recurso (de una lista, detrás de la lista): lo que se ve NO es de ahora. Pone MÁS ADELANTE o ANTES
#                   (COMING UP / EARLIER en inglés) arriba a la izquierda, de corte a corte y sin sonido; "texto": otra palabra («AYER», otro idioma).
#                   Mejor otro trozo de esa escena; si es el mismo que sale en su sitio, REPETIR_OK. Un adelanto no enseña quién gana ni cómo acaba.
#   …, {"adelanto": 0}) en el mismo sitio: entra justo en su palabra (el remate, la prueba, el chiste), o a esos segundos antes. Sin pedirlo, RECURSO_ANTES.
nb = nade = 0; _caras = Caras(TRABAJO); _entradas = []   # (frame, clip) de cada BROLL, para AVISO ENTRADA
RECURSO_PARTE = ajuste("RECURSO_PARTE", 3.2) or 1e9      # segundos; 0 = nunca
_suena = {L.ancla(a): [None if not op or op[0] is None else -abs(op[0]), op[1] if len(op) > 1 else ""] for a, *op in SUENA}      # frame del ancla → [dB bajo la voz (None: los de serie), por qué vale]
def pegar(f):   # nada de planos de un puñado de frames: el recurso se pega al corte más cercano
    cs = [v["o"] for v in vid] + [L.total]; c_ = min(cs, key=lambda x: abs(x - f)); return c_ if abs(c_ - f) <= F(0.48) else f
DERIVA = ajuste("DERIVA", (1.04, 1.05, 1.06))      # recorrido de la deriva: hasta 2,5 s, hasta 3,5 s y más largo
# G018: EL RECURSO ENTRA UN POCO ANTES QUE SU PALABRA. El ancla es la palabra que nombra la cosa, y entraba justo ahí: a mitad de frase, 6 de los 13 de casa-creadores.
# En las refs el corte abre la frase y la cosa se nombra ≈ ½ s después: 7–23 fotogramas en 8 vlogs, 4–40 en 11 dinámicos, 4–17 en 5 retos, y antes de la palabra en los
# 13 documentales (_repaso/NOTAS_*.md, 2026-12-24). Se adelanta RECURSO_ANTES segundos como mucho, sin salir de su frase ni de su pieza. En la palabra se ve el
# mismo fotograma que sin adelantar y acaba donde acababa: solo se gana lo de delante, y ni los rótulos ni los focos ni el sonido que lleva encima se mueven. 0 = en su ancla.
RECURSO_ANTES = ajuste("RECURSO_ANTES", 0.45)
_dic = [w for w in L.palabras if "o0" in w]      # dónde empieza cada frase:
INICIOS = [w["o0"] for x, w in zip([None, *_dic], _dic) if not x or x["w"].rstrip().endswith((".", "?", "!", "…", ";", ":", ",")) or w["o0"] - x["o1"] >= F(0.35) or x["clip"] != w["clip"]]
def adelanto(f0, c, t, pide):
    """Fotogramas que el recurso (clip c desde el segundo t) entra antes de f0; 0 si ya entra en un corte o no hay sitio."""
    v = next((v for v in vid if v["o"] < f0 < v["o"] + v["n"]), None); t = round(t * FPS)
    if not v or not pide or v["b"] or v.get("reac") or "esp" in v: return 0      # no se come el final de otro recurso, de una reacción ni de un golpe
    f = pegar(round(max(f0 - F(pide), v["o"], max((x for x in INICIOS if x <= f0 + F(0.1)), default=0)))); f = max(f, v["o"], f0 - t)      # si delante queda un resto de menos de 0,48 s, desde el corte
    i = vid.index(v); u = vid[i - 1] if i else v; d = f - v["o"]
    corre = 0 < d < F(0.8) and seguida(u, v) and not u["b"] and u["z0"] == u["z1"] and not (u.get("anim") or u.get("t") or u.get("reac") or u.get("quieto") or "esp" in u)
    if 0 < d < F(0.8) and not corre: f = v["o"] + F(0.8)      # la cara no se queda en un parpadeo delante del recurso
    if f >= f0 or any(it["t"] == "trk" and it["f0"] < f0 and it["f1"] > f for it in items): return 0      # taparía un rótulo pegado al plano de antes
    if any(x["clip"] == c and x["in"] < t and x["in"] + x["n"] * x["speed"] > t - (f0 - f) for x in vid): return 0      # ese trozo de delante ya sale en otro sitio
    if corre: u["n"] += d; v.update({"o": f, "in": v["in"] + round(d * v["speed"]), "n": v["n"] - d})      # ese resto era un cambio de zoom de la misma toma: se queda como estaba hasta el recurso
    return f0 - f
MOMENTOS = {"luego": {"es": "MÁS ADELANTE", "en": "COMING UP"}, "antes": {"es": "ANTES", "en": "EARLIER"}}
def extras(q):   # separa lo que va entre llaves de lo demás que lleva un recurso: (lo demás, "dentro" | "fuera" | None, ¿entero?, ("luego" | "antes", palabra) | None, adelanto en s | None)
    d = [x for x in q if isinstance(x, dict)]; j = [par for x in d for par in x.items()]; o = dict(j); m, txt = o.get("momento"), o.get("texto")
    if d and (not j or len(j) > len(o) or any(par not in (("deriva", "dentro"), ("deriva", "fuera"), ("entero", True), ("momento", "luego"), ("momento", "antes")) for par in j if par[0] not in ("texto", "adelanto")) or "texto" in o and not (m and txt) or not 0 <= o.get("adelanto", 0) <= 2):
        raise SystemExit(f'BROLL: {d} no vale: {{"deriva": "dentro"}}, {{"deriva": "fuera"}}, {{"entero": True}}, {{"momento": "luego" | "antes"}} (con "texto" si va otra palabra) o {{"adelanto": de 0 a 2 s}}, una vez y al final del recurso')
    if m and not (txt or MOMENTOS[m].get(IDIOMA or "es")): raise SystemExit(f'BROLL: no sé decir «{MOMENTOS[m]["es"]}» en «{IDIOMA}»: ponlo tú, {{"momento": "{m}", "texto": "…"}}')
    return [x for x in q if not isinstance(x, dict)], o.get("deriva"), "entero" in o, (m, (txt or MOMENTOS[m][IDIOMA or "es"]).upper()) if m else None, o.get("adelanto")
def entera(c, zz, f):   # lo que lleva de más un plano «entero»; nada si el clip ya tiene la forma del lienzo
    w, h = medidas(c)
    if abs(w / h - AW / AH) <= 0.01 * AW / AH: print(f"entero: {c} ya es {w}x{h}, sale igual sin pedirlo"); return {}
    if zz and zz[0][0] and zz[0][0] > 1: raise SystemExit(f"BROLL en {f / FPS:.1f} s: {c} va entero y con zoom ×{zz[0][0]:g}, que lo volvería a cortar: quita uno de los dos")
    return {"entero": True}
def derivar(v, de, zz):   # el punto (cx, cy) se queda donde está en pantalla: por eso ax, ay son su sitio con el plano a su escala
    if not de: return v
    z = v["z0"]; cx, cy = zz[0][1:] if zz else (AW / 2, AH / 2); _, _, x, y = encuadre(z, cx, cy, 0.5, 0.5)
    zs = [z, round(z * DERIVA[(v["n"] > F(2.5)) + (v["n"] > F(3.5))], 4)]; z0, z1 = zs if de == "dentro" else zs[::-1]
    return {**v, "z0": z0, "z1": z1, "cx": cx, "cy": cy, "ax": (cx * z - x) / AW, "ay": (cy * z - y) / AH}
for b_ in BROLL:
    b_, der, ent, mom, ade = extras(b_); a = b_[0]; f0 = L.ancla(a); sync = None; oye = _suena.pop(f0, None)
    if (der or ent) and (isinstance(b_[1], list) or b_[1].startswith("@sync:")): raise SystemExit(f"BROLL en {f0 / FPS:.1f} s: {'la deriva' if der else '«entero»'} va dentro de cada plano de la lista, y nunca en un @sync (es quien habla)")
    if isinstance(b_[1], str) and b_[1].startswith("@sync:"):
        if mom or ade: raise SystemExit(f"BROLL en {f0 / FPS:.1f} s: un @sync es el mismo instante que la voz: no lleva «momento» ni «adelanto»")
        sync = b_[1][6:]
        if sync not in SINCRO: raise SystemExit(f"BROLL {b_[1]}: falta {sync!r} en SINCRO de proyecto.py (mídelo con sincro.py)")
        zsync = float(b_[3]) if len(b_) > 3 and b_[3] else 1.9
        b_ = (a, sync, 0.0, b_[2] if len(b_) > 2 else None)      # el segundo se calcula después de pegar al corte
    if isinstance(b_[1], list): fuentes = [(x[0], x[1], x[2], *x[3:]) for x in b_[1]]; f1 = f0 + sum(F(x[2]) for x in b_[1])
    else:
        c, t, d, *zz = b_[1:]
        if d is None:
            p = next(p for p in P if p["o"] <= f0 < p["o"] + p["n"]); f1 = p["o"] + p["n"]
        else: f1 = f0 + F(d)
        fuentes = None
    f0, f1 = pegar(f0), pegar(f1); gana = 0
    if sync:
        voz, off = SINCRO[sync]
        p = next((p for p in P if p["o"] <= f0 < p["o"] + p["n"]), None)
        if not p or p["clip"] != voz: raise SystemExit(f"BROLL @sync:{sync} en {f0 / FPS:.1f} s: ahí suena {p and p['clip']}, no {voz}: no hay toma sincronizable")
        if abs(p.get("speed", 1) - 1) > 1e-6: raise SystemExit(f"BROLL @sync:{sync} en {f0 / FPS:.1f} s: la voz va acelerada (x{p['speed']}): así no se sincroniza")
        f1 = min(f1, p["o"] + p["n"])            # nunca pasa del corte de la pieza: si la voz salta a otra toma, se desincroniza
        t = (p["in"] + (f0 - p["o"])) / FPS + off
        z = zsync; cara = _caras.en(sync, round(t * FPS), f1 - f0); alto = AH / z
        cx, cy = (cara["cx"], cara["cy"]) if cara else (AW / 2, alto / 2)
        cy = max(alto / 2, min(AH - alto / 2, cy + alto * 0.2))       # la cara a ~30 % del alto del cuadro
        zz = [(z, int(cx), int(cy))]
        if not cara: print(f"AVISO SYNC: @sync:{sync} en {f0 / FPS:.1f} s: sin cara detectada en {sync} {t:.1f} s; encuadre arriba al centro (míralo en hoja_recursos.py)")
    elif gana := adelanto(f0, *(fuentes[0][:2] if fuentes else (c, t)), RECURSO_ANTES if ade is None else ade):
        f0 -= gana
        if fuentes: c, t, d, *zz = fuentes[0]; fuentes[0] = (c, t - gana / FPS, d + gana / FPS, *zz)
        else: t -= gana / FPS
        nade += 1
    cortar(f0); cortar(f1); _entradas.append((f0, fuentes[0][0] if fuentes else c))
    i0 = next(i for i, v in enumerate(vid) if v["o"] == f0); i1 = next((i for i, v in enumerate(vid) if v["o"] == f1), len(vid))
    n = f1 - f0; base = {"speed": 1.0, "b": 1, "t": 0, "cx": None, "cy": None, "ax": 0.5, "ay": 0.5, **({} if oye is None else {"suena": oye}), **({"momento": mom} if mom else {})}
    if ent: base.update(entera(c, zz, f0))
    if fuentes:     # montaje: cada plano su duración; el último se ajusta a lo que queda
        nuevos = []; o = f0
        for k, (c, t, d, *zz) in enumerate(fuentes):
            m = (f1 - o) if k == len(fuentes) - 1 else F(d); zz, de, en, mo, ad = extras(zz)
            if mo or ad is not None: raise SystemExit(f"BROLL en {f0 / FPS:.1f} s: «{'momento' if mo else 'adelanto'}» va detrás de la lista, para todos sus planos")
            z = zz[0] if zz and zz[0][0] else None
            nuevos.append(derivar({**base, **(entera(c, zz, o) if en else {}), "clip": c, "in": round(t * FPS), "n": m, "o": o, "z0": z[0] if z else 1.0, "z1": z[0] if z else 1.0, "cx": z[1] if z else None, "cy": z[2] if z else None}, de, zz)); o += m
    elif zz and zz[0][0]: nuevos = [derivar({**base, "clip": c, "in": round(t * FPS), "n": n, "o": f0, "z0": zz[0][0], "z1": zz[0][0], "cx": zz[0][1], "cy": zz[0][2]}, der, zz)]   # zoom al sujeto
    elif not der and "entero" not in base and not en_tranq(f0) and not bajo_contador(f0, f1) and n - gana >= F(min(RECURSO_PARTE, 3.2) if zz else RECURSO_PARTE):   # recurso largo: corte de escala a la mitad (x1,0 -> x1,25), sin zoom lento; con (None, cx, cy), hacia el sujeto
        h = gana + round((n - gana) * 0.52); cx2, cy2 = (zz[0][1], zz[0][2]) if zz else (None, None)
        nuevos = [{**base, "clip": c, "in": round(t * FPS), "n": h, "o": f0, "z0": 1.0, "z1": 1.0}, {**base, "clip": c, "in": round(t * FPS) + h, "n": n - h, "o": f0 + h, "z0": 1.25, "z1": 1.25, "cx": cx2, "cy": cy2}]
    else: nuevos = [derivar({**base, "clip": c, "in": round(t * FPS), "n": n, "o": f0, "z0": 1.0, "z1": 1.0}, der, zz)]
    vid[i0:i1] = nuevos; nb += 1
if nade: print(f"{nade} de {nb} recursos entran un poco antes de su palabra (hasta {RECURSO_ANTES:g} s; RECURSO_ANTES): mira ese comienzo en hoja_recursos.py")
if _suena: raise SystemExit(f"SUENA: ningún recurso de BROLL empieza en {', '.join(f'{f / FPS:.1f} s' for f in _suena)}: pon la misma ancla que lleva en BROLL")
assert all(vid[i]["o"] + vid[i]["n"] == vid[i + 1]["o"] for i in range(len(vid) - 1)) and vid[-1]["o"] + vid[-1]["n"] == L.total
# ---- la otra cámara sobre la voz: ¿va en el MISMO instante? (los @sync ya lo van; esto pilla los puestos a mano) ----
for v in vid:
    if not v["b"] or v["clip"] not in SINCRO: continue
    voz, off = SINCRO[v["clip"]]; p = next((p for p in P if p["o"] <= v["o"] < p["o"] + p["n"]), None); mm = f"{int(v['o'] / FPS // 60)}:{v['o'] / FPS % 60:04.1f}"
    if p and p["clip"] == v["clip"]: continue          # recurso del mismo clip que la voz: no es la otra cámara
    if not p or p["clip"] != voz:
        print(f"AVISO LABIOS: {v['clip']} en {mm} va sobre la voz de {p and p['clip']} (otra toma): si habla a cámara, que no se le vean los labios, o usa @sync:{v['clip']}")
        continue
    dif = (v["in"] - (p["in"] + (v["o"] - p["o"]) * p.get("speed", 1)) - off * FPS) / FPS
    if abs(dif) > 1.0 / FPS: print(f"AVISO LABIOS: {v['clip']} en {mm} va {dif:+.2f} s desfasado de la voz: usa (ancla, \"@sync:{v['clip']}\", …) en BROLL")
# rótulo con seguimiento sobre un plano de recurso: (clip, t0, t1, caja, grande, pequeño, lado, ancla del frame en que suena t0)
for c, t0, t1, caja, grande, peq, lado, a, op in TRK_REC:
    o0 = L.ancla(a); v = next(v for v in vid if v["o"] <= o0 < v["o"] + v["n"]); n = round((t1 - t0) * FPS)
    if op.get("cabeza") and abs(v["o"] + v["n"] - o0 - n) <= F(0.32): n = v["o"] + v["n"] - o0
    if not (v["b"] and v["clip"] == c and v["z0"] == v["z1"] and "entero" not in v and o0 + n <= v["o"] + v["n"]): raise SystemExit(f"rótulo {grande}: en el frame {o0} no hay un recurso de {c} con zoom fijo y sin «entero» que dure {n} frames (hay {v['clip']}, recurso={v['b']}, hasta {v['o'] + v['n']})")
    dt = (v["in"] + o0 - v["o"]) / FPS - t0
    if abs(dt) > 0.06: raise SystemExit(f"rótulo {grande}: en el frame {o0} el recurso enseña el segundo {t0 + dt:.2f} de {c}, no el {t0}")
    z = v["z0"]; w, h, x, y = encuadre(z, v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", 0.5))
    if op.get("cabeza"): NOMBRES.append((o0, n, c, t0, caja, grande, lado, op.get("dice", False))); continue
    pos = [[round(px * z - x, 1), round(py * z - y, 1)] for px, py in seguir(c, t0, t1, caja)][:n]
    items.append({"t": "trk", "f0": o0, "f1": o0 + n, "pos": pos, "grande": grande, "peq": peq, "lado": lado})
    print("seguimiento sobre recurso", grande, round(o0 / FPS, 1), "s; en pantalla", np.array(pos)[[0, -1]].round().tolist())

# ---- TRK sobre el PLANO PRINCIPAL: se colocó en la línea de voz, ANTES de pegar los BROLL. Con los recursos ya puestos,
# cada frame del rótulo tiene que enseñar SU clip y SU segundo. Si un recurso tapa el principio, el rótulo empieza cuando
# vuelve su plano (y se avisa: hay que medir la caja otra vez en ese segundo); si lo tapa por medio o entero, se para.
# Por qué (planto-estanque, 2026-11-17): «UN VISITANTE» entraba 1,07 s antes, sobre el recurso del abono, y la flecha
# señalaba al agua; nada lo comprobaba (el TRK de 8 campos, sobre recurso, sí).
def _ensena(f, c, t0, f0):
    v = next(v for v in vid if v["o"] <= f < v["o"] + v["n"])
    return (not v["b"]) and v["clip"] == c and abs((v["in"] + (f - v["o"]) * v["speed"]) / FPS - (t0 + (f - f0) / FPS)) < 0.06
for it, e, c, t0, caja in TRK_PRINCIPAL:
    ok = [_ensena(f, c, t0, it["f0"]) for f in range(it["f0"], it["f1"])]
    if not any(ok): raise SystemExit(f"rótulo {it['grande']}: su plano ({c} {t0} s) está tapado entero por un recurso: mueve el recurso o el rótulo")
    k = ok.index(True)
    if k:
        print(f"AVISO TRK: «{it['grande']}» empezaba {k / FPS:.2f} s antes de que se vea su plano (lo tapaba un recurso): recortado. "
              f"Mide la caja con rejilla.py en {c} {t0 + k / FPS:.2f} y pon ese t0 en plan.py")
        it["f0"] += k; it["pos"] = it["pos"][k:]; e["f0"] = it["f0"] - F(0.4); ok = ok[k:]
    if not all(ok): raise SystemExit(f"rótulo {it['grande']}: un recurso tapa su plano por medio (frame {it['f0'] + ok.index(False)}): mueve el recurso o acorta t1")

# ---- ABRIR de golpe (ABRE): de la cara o la cosa a lo que la rodea ----
# El motor solo sabía cerrar; abrir, solo al empezar capítulo y sobre quien habla (ABRE_SECCION). En 6 refs de 6 canales el plano nace cerrado, o sale de un golpe, y
# se abre en 0,4–1,2 s (de ×1,2 a ×2,2; MrBeast, ×7,5): primero se ve a uno y enseguida quién más está o dónde (_repaso/NOTAS_dinamicos.md § 7, 2026-12-26). A mitad de
# una toma a ×1,0 no vale: sería cerrar de un salto para volver a abrir. Va después de los recursos (también se abren) y antes de los nombres, que siguen el encuadre.
def abrir(k, f0, z=1.6, cx=None, cy=None, f=F(0.6)):
    """Pone la apertura k en f0. Devuelve por qué no se puede, o None si ha quedado puesta."""
    if not F(0.33) <= f <= F(1.2): return f"f = {f} fotogramas ({f / FPS:.2f} s): de {F(0.33)} a {F(1.2)}"
    if z < 1.2: return f"z = {z:g}: a menos de ×1,2 no se nota"
    v = _plano(f0); c = min((v["o"], v["o"] + v["n"]), key=lambda x: abs(x - f0)) if v else 0
    if v and abs(c - f0) <= F(0.32): f0 = c; v = _plano(f0)
    if v is None: return "ahí no hay plano"
    i = j = vid.index(v); libre = lambda x: not ("esp" in x or x.get("reac") or x.get("anim") or x.get("quieto") or "entero" in x)
    u = v if f0 > v["o"] else vid[i - 1] if i and seguida(vid[i - 1], v) else None      # lo que se ve justo antes, si es la misma toma
    if quieto(v): return "va en un tramo tranquilo"
    if v.get("quieto"): return "el presentador va en tarjeta o en pantalla partida"
    if u is not v and not libre(v): return "ahí empieza un golpe: ánclala donde acaba" if v["z1"] > 1.01 else "ahí empieza un rótulo o un recurso «entero»: uno de los dos"
    if u is not v and v["b"] and (v["z0"], v["z1"]) != (1, 1): return "ese recurso ya lleva su zoom en BROLL: quítaselo"
    if u:      # detrás de un golpe: sale de su mismo encuadre, y así no se ve ningún salto
        if u.get("anim") or (f0 < u["o"] + u["t"] if u.get("t") else u["z0"] != u["z1"]): return "ahí ya hay otro zoom en marcha"
        if u["z1"] < 1.2: return f"es a mitad de una toma a ×{u['z1']:g}: ánclala en un corte a otra toma, o detrás de un golpe (REACCIONES, FUERTES) que ya la tenga cerrada"
        if u is v and "esp" in v and esp[v["esp"]]["tipo"] == "dato": return "ahí hay una cifra al lado de la cara"
        z = u["z1"]; x, y = encuadre(z, u.get("cx"), u.get("cy"), u["ax"], u["ay"])[2:]
    fin = v["o"] + v["n"]; sig = lambda: vid[j + 1] if j + 1 < len(vid) and seguida(vid[j], vid[j + 1]) else None
    while fin < f0 + f + F(0.5) and (y_ := sig()) and libre(y_): j += 1; fin += y_["n"]      # la misma toma sigue tras un corte de escala
    if fin < f0 + f + F(0.5): return "va pegada a otro golpe" if sig() else f"la toma se acaba {fin - f0} fotogramas después: no da tiempo a ver lo que se abre"
    y_ = sig(); cerca = y_ and y_["z1"] > 1.01 and y_["o"] < f0 + f + F(1)
    if cerca and not libre(y_): return "va pegada a otro golpe"
    toca = lambda a, b: a < f0 + f and b > f0
    if any(toca(it["f0"], it["f1"]) for it in items) or any(toca(L.ancla(a), L.ancla(a) + F(d)) for a, d, *_ in [*g("DETRAS", []), *ELIMINADOS]): return "ahí hay un rótulo, una X o un texto pegado a la persona"
    if any(f0 < pegar(L.ancla(x)) < f0 + f for par in FALLOS for x in par): return "ahí empieza o acaba un fail"
    if not u:      # en un corte: centrada en lo que se dice, o en la cara
        if cx is not None and max(cx, cy) <= 1: cx, cy = cx * AW, cy * AH
        cara, por = cual(mirar(v["clip"], v["in"] / FPS, 0.3 * v["speed"]), cx, cy)      # donde está al NACER el plano; luego ya se está abriendo
        if por: return por
        pide = min(z, 1.8); z = min(pide, CARA_MAX * AW / cara["w"]) if cara else pide; cx, cy, ay = (cara["cx"], cara["cy"], CARA_Y) if cara else (cx, cy, 0.5)
        if z < 1 + (pide - 1) / 2: return f"la cara ya es grande: solo cabe ×{z:.2f}, y desde ahí no se descubre nada"
        x, y = encuadre(z, cx, cy, 0.5, ay)[2:]; px, py = (cx * z - x) / AW, (cy * z - y) / AH
        if not (0.28 <= px <= 0.72 and 0.15 <= py <= 0.85): print(f"AVISO ABRE: en {_mm(f0)} lo de cerca nace descentrado (al {100 * px:.0f} % del ancho y el {100 * py:.0f} % del alto): está muy al borde del plano; sube z o elige otra cosa")
    # el zoom gira alrededor de un punto fijo: el que hace que en el primer fotograma se vea justo ese trozo. Así va recto y acaba en el plano entero
    cx, cy = min(x / (z - 1), AW), min(y / (z - 1), AH)
    m = {**{q: w for q, w in v.items() if q not in ("esp", "reac", "calla")}, "o": f0, "in": v["in"] + round((f0 - v["o"]) * v["speed"]), "n": fin - f0, "z0": round(z, 4), "z1": 1.0, "t": f, "abre": k,
         "cx": round(cx, 2), "cy": round(cy, 2), "ax": cx / AW, "ay": cy / AH}
    if cerca: y_.update(z0=1.0, z1=1.0)
    if u is v: v["n"] = f0 - v["o"]
    vid[i:j + 1] = ([v] if u is v else []) + [m]
_abre = []
for k, (a, *op) in enumerate(ABRE, 1):
    if op and set(op[0]) - {"z", "cx", "cy", "f"} or op and ("cx" in op[0]) != ("cy" in op[0]): raise SystemExit(f'ABRE en {_mm(L.ancla(a))}: {op[0]} no vale: {{"z": 1.6, "cx": 0.5, "cy": 0.4, "f": {F(0.6)}}}, y cx, cy van juntos')
    _abre.append((L.ancla(a), abrir(k, L.ancla(a), **(op[0] if op else {}))))

# ---- los nombres sobre la cabeza, con el encuadre que YA tiene cada plano: poner un nombre no cambia ni un corte ni un zoom ----
# (la flecha deja su plano a ×1,0 desde 0,4 s antes: en el nombre se veía como un salto a media frase; casa-creadores, 2:27,5)
_con_nombre = []; _dicen = []
for o0, n, c, t0, caja, txt, lado, dice in NOMBRES:
    enc = []
    if dice:      # una réplica vive en UN plano, casi siempre el del golpe a esa cara: el que más enseña y, a unos fotogramas de sus bordes, de corte a corte
        v = max((v for v in vid if v["o"] < o0 + n and v["o"] + v["n"] > o0), key=lambda v: (v["clip"] == c, min(v["o"] + v["n"], o0 + n) - max(v["o"], o0))); x, y = max(v["o"], o0), min(v["o"] + v["n"], o0 + n)
        x = v["o"] if x - v["o"] <= F(0.2) else x; y = v["o"] + v["n"] if v["o"] + v["n"] - y <= F(0.32) else y; t0 += (x - o0) / FPS if x < o0 else 0; o0 = min(x, o0); n = y - o0
        if any(p < y and q > x for p, q in _tranq): print(f"AVISO RÉPLICA: «{txt}» no se pone: va en un tramo tranquilo"); continue
    for f in range(o0, o0 + n):
        v = _plano(f); k = f - v["o"]; z = escala(v, k)
        ve = v["clip"] == c and abs((v["in"] + k * v["speed"]) / FPS - t0 - (f - o0) / FPS) < 0.06 and (v.get("t") or v["z0"] == v["z1"]) and not v.get("anim") and "entero" not in v
        enc.append((z, *encuadre(z, v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", 0.5 if v["b"] else CARA_Y))[2:]) if ve else None)
    a = next((i for i in range(x - o0 if dice else 0, n) if enc[i]), n); b = next((i for i in range(a, n) if not enc[i]), n); corta = 0.5 if dice else 0.8
    if b - a < n: print(f"AVISO {'RÉPLICA' if dice else 'NOMBRE'}: «{txt}» ({c} {t0} s) solo se ve {(b - a) / FPS:.1f} s de {n / FPS:.1f}: lo tapa un recurso o hay un vaivén" + ("" if b - a >= F(corta) else f". No se pone: menos de {corta:g} s no se lee".replace("0.", "0,")))
    elif n < F(corta): print(f"AVISO {'RÉPLICA' if dice else 'NOMBRE'}: «{txt}» no se pone: dura {n / FPS:.1f} s y en menos de {corta:g} no se lee")
    s = nombre(c, t0, n, caja, txt, lado, enc[a:b], a, dice) if b - a >= F(corta) else None
    if s: items.append({"t": "trk", "f0": o0 + a, "f1": o0 + b, "grande": txt, "peq": "", "lado": lado, **({"dice": True} if dice else {}), **s}); _con_nombre.append((o0 + a, o0 + b))
    if s and dice: _dicen.append((o0 + a, b - a, txt))

# ---- fails: el tramo en blanco y negro (y la voz saturada en paso5_audio.py) ----
# Lucas, 2026-11-17 (alimentacion, 20:08): «se baja la cámara, puedes poner en blanco y negro y saturar un poco la voz porque
# es un fail, hasta el "hemos vuelto", que ya recupera color». Es un efecto, no una corrección de color: el color del bruto
# sigue sin tocarse fuera del fail.
fallos = []
for a0, a1 in FALLOS:
    f0, f1 = pegar(L.ancla(a0)), pegar(L.ancla(a1)); cortar(f0); cortar(f1); fallos.append([f0, f1])
    for v in vid:
        if f0 <= v["o"] < f1: v["bn"] = 1
    print(f"fail en blanco y negro {f0 / FPS:.1f}-{f1 / FPS:.1f} s")
json.dump(fallos, open(f"{TRABAJO}/fallos.json", "w"))
# ---- apartes: color fuera, golpe y música callada en el mismo fotograma, con la voz intacta ----
# Es la voz del editor, no la del que habla (5 refs de vlog de 3 canales, _repaso/NOTAS_vlog.md § 7, 2026-12-25). FALLOS no vale: estropea la voz y deja
# la música. Aquí no se parte el plano (dinamica.color): partido, repetiría un vaivén o la deriva. El golpe lo pone paso5 y la música la calla paso6.
_apartes = []
for a, seg, *op in APARTES:
    o = {"look": "bn", **(op[0] if op else {})}; f0 = L.ancla(a); mm = lambda: f"{int(f0 / FPS // 60)}:{f0 / FPS % 60:04.1f}"
    if o["look"] not in ("bn", "apagado") or set(o) - {"look", "snd"}: raise SystemExit(f'APARTES en {mm()}: {o} no vale: {{"look": "bn" | "apagado", "snd": ["impact-bass-1", 0.1] | None}}')
    c = min((v["o"] for v in vid), key=lambda x: abs(x - f0)); f0 = c if abs(c - f0) <= F(0.32) else f0      # a unos fotogramas de un corte, un parpadeo de color
    f1 = min(pegar(f0 + F(seg)), L.total)
    por = "dura menos de medio segundo" if f1 - f0 < F(0.5) else "va en un tramo tranquilo" if any(x < f1 and y > f0 for x, y in _tranq) else \
          "ahí ya hay un fail" if any(x < f1 and y > f0 for x, y in fallos) else "pisa otro aparte" if any(x["f0"] < f1 and x["f1"] > f0 for x in _apartes) else None
    if por: print(f"AVISO APARTE: el de {mm()} no se pone: {por}"); continue
    _apartes.append({"f0": f0, "f1": f1, **({"snd": o["snd"]} if "snd" in o else {})}); print(f"aparte {mm()}, {(f1 - f0) / FPS:.1f} s, {'sin color' if o['look'] == 'bn' else 'casi sin color'}")
    for v in vid:
        if v["o"] < f1 and v["o"] + v["n"] > f0: v.setdefault("aparte", []).append([max(f0 - v["o"], 0), min(f1 - v["o"], v["n"]), 0 if o["look"] == "bn" else 0.2])
if len(_apartes) > 3: print(f"AVISO APARTE: hay {len(_apartes)}; más de 2–3 por vídeo cansan: quédate con los mejores")
# ---- lo que no es de ahora (BROLL con "momento"): la palabra, mientras se ve ----
# La regla («material fuera de su sitio, siempre marcado») estaba sin pieza. En 4 retos de 2 canales la palabra va siempre arriba a la izquierda, entra y sale
# con el corte y sin sonido (_repaso/NOTAS_reto.md, 2026-12-25). Se mira al final, con todo pegado: si otro recurso lo tapa a medias, la palabra se va con él.
_mom = []; en_mom = lambda f: any(x["f0"] <= f < x["f1"] for x in _mom)
for v in vid:
    m = v.pop("momento", None)
    if m and _mom and _mom[-1]["f1"] == v["o"] and _mom[-1]["m"] == m: _mom[-1]["f1"] += v["n"]      # dos seguidos con la misma palabra: una sola
    elif m: _mom.append({"f0": v["o"], "f1": v["o"] + v["n"], "m": m})
for x in _mom:
    f0, f1, (m, txt) = x["f0"], x["f1"], x["m"]; mm = f"{int(f0 / FPS // 60)}:{f0 / FPS % 60:04.1f}"
    items.append({"t": "momento", "f0": f0, "f1": f1, "txt": txt, **({"bordes": MOMENTO_BORDES} if MOMENTO_BORDES else {})}); print(f"momento {mm}, {(f1 - f0) / FPS:.1f} s: {txt}")
    dicho = max((w for w in W if (w["o0"] + w["o1"]) / 2 <= f0), key=lambda w: w["o1"], default=None)      # lo último que se ha dicho antes del plano
    if f1 - f0 < F(0.8): print(f"AVISO MOMENTO: «{txt}» en {mm} dura {(f1 - f0) / FPS:.1f} s: menos de 0,8 s no se lee")
    if f1 - f0 > F(2.5) and dicho and dicho["w"].rstrip().endswith("?") and f0 - dicho["o1"] < F(1): print(f"AVISO MOMENTO: el plano de {mm} contesta a una pregunta y dura {(f1 - f0) / FPS:.1f} s: como respuesta, 1–2,5 s")
    for c in sorted({v["clip"] for v in vid if f0 <= v["o"] < f1}):
        sale = [v["o"] for v in vid if v["clip"] == c and v["o"] >= M.get("cuerpo", 0) and not en_mom(v["o"])]      # el tráiler no cuenta: enseña de todo
        if m == "luego" and not any(o > f0 for o in sale): print(f"AVISO MOMENTO: en {mm} se adelanta {c}, que no sale después: lo que se adelanta tiene que llegar (si llega con otra toma, vale)")
        if m == "antes" and sale and min(sale) > f0: print(f"AVISO MOMENTO: {c} va de «antes» en {mm}, y en el montaje sale después: ¿es un «luego»?")
# ---- PANEL: lo que se nombra, en una columna al lado de la cara ----
# BROLL lo tapa todo: o se ve la cosa o se ve la cara. En 7 refs de 4 canales, cuando la gracia está en cómo lo cuenta, la cosa va en un tercio del
# cuadro y la imagen se corre para que la cara quede centrada en el resto (_repaso/NOTAS_dinamicos.md § 10, 2026-12-26). Va dentro de sus planos
# ("panel" y "empuje"), sin gráficos de por medio: lo monta paso4. Se mira al final, con los recursos, los rótulos y los golpes ya puestos.
PANEL_ANCHO = ajuste("PANEL_ANCHO", 0.33); PANEL_ENTRA = F(ajuste("PANEL_ENTRA", 0.3))      # partes del ancho (refs, 0,28–0,42); segundos que tarda en entrar (0,2–0,4)
_paneles = []
def panel(f0, f1, fuentes, lado=None, ancho=PANEL_ANCHO, cara=None):
    """Pone el panel. Devuelve por qué no se puede, o None si ha quedado puesto."""
    toca = lambda a, b: a < f1 and b > f0; vs = [v for v in vid if toca(v["o"], v["o"] + v["n"])]
    if f1 - f0 < F(1): return "dura menos de 1 s: no da tiempo a mirarlo"
    if any(v["b"] for v in vs): return "ahí hay un recurso a pantalla completa: quítalo de BROLL"
    if any(v.get("quieto") is True for v in vs): return "el presentador va en tarjeta o en pantalla partida"
    if any(v.get("t") and f0 < v["o"] + v["t"] for v in vs): return "el plano se está abriendo todavía (principio de capítulo): ánclalo después"
    if any("esp" in v or v.get("reac") or v.get("anim") for v in vs): return "ahí hay un golpe de zoom, un vaivén o una cifra: uno de los dos"
    if any(toca(it["f0"], it["f1"]) for it in items) or any(toca(L.ancla(a), L.ancla(a) + F(d)) for a, d, *_ in [*g("DETRAS", []), *ELIMINADOS]): return "ahí hay un rótulo, un nombre, una X o un texto pegado a la persona"
    if any(toca(a, b) for a, b in fallos) or any(toca(x["f0"], x["f1"]) for x in _apartes): return "ahí se va el color (FALLOS o APARTES)"
    if any(toca(p["f0"], p["f0"] + p["n"]) for p in _paneles): return "pisa otro panel"
    for c, t, d, *_ in fuentes:
        if any(c == x[0] and x[1] < t + d and x[2] > t for x in g("TAPAR", [])) or any(c == x[0] and min(x[1])[0] < t + d and max(x[1])[0] > t for x in g("TAPAR_PERSONAS", [])):
            return f"en ese trozo de {c} hay algo difuminado (TAPAR) y en el panel se vería: otro trozo, o en BROLL"
    # la cabeza entera (media cara y tres cuartos a cada lado del centro) de quien habla, en cada toma que se ve al lado; dos caras parecidas, las dos
    tomas = []; ve = []
    for v in vs: tomas[-1].append(v) if tomas and seguida(tomas[-1][-1], v) else tomas.append([v])
    for to in tomas:
        a, b = max(f0, to[0]["o"]), min(f1, to[-1]["o"] + to[-1]["n"]); v = to[0]; cs = [c for c in mirar(v["clip"], (v["in"] + (a - v["o"]) * v["speed"]) / FPS, (b - a) * v["speed"] / FPS) if c["w"] >= 0.03 * AW]
        if cara: x, y = (cara[0] * AW, cara[1] * AH) if max(cara) <= 1 else cara; cs = [c for c in sorted(cs, key=lambda c: np.hypot(c["cx"] - x, c["cy"] - y))[:1] if np.hypot(c["cx"] - x, c["cy"] - y) < 1.5 * c["w"]]
        else: cs = [c for c in cs if c["w"] >= 0.6 * cs[0]["w"]]
        if cara and not cs: return f"en {_mm(a)} no hay ninguna cara donde dice «cara»" + (": cambia de toma; que acabe en ese corte" if len(tomas) > 1 else "")
        if not cs or cs[0]["cob"] < 0.85: return f"en {_mm(a)} la cara {'se ve a ratos' if cs else 'no se ve'}: si no hay cara que enseñar, va mejor en BROLL"
        ve.append((max(min(c["x0"] - 0.75 * c["wmax"] for c in cs), 0), min(max(c["x1"] + 0.75 * c["wmax"] for c in cs), AW), (min(c["cx"] for c in cs) + max(c["cx"] for c in cs)) / 2, cs))
    px = 2 * round(ancho * AW / 2); lados = [lado] if lado else ["izq", "der"] if np.mean([m for _, _, m, _ in ve]) >= 0.47 * AW else ["der", "izq"]      # el lado contrario a la cara: hay que correrla menos
    for l in lados:
        h0, h1 = (px, AW) if l == "izq" else (0, AW - px); ss = []
        for x0, x1, m, _ in ve:      # centrada en el hueco y, si se mueve, entera todo el rato; nunca más de lo que tapa el panel
            s = min(max((h0 + h1) / 2 - m, h0 - x0), h1 - x1); s = min(max(s, 0), px - 4) if l == "izq" else max(min(s, 0), 4 - px); ss.append(2 * round(s / 2))
        if all(x0 + s >= h0 - 2 and x1 + s <= h1 + 2 for (x0, x1, *_), s in zip(ve, ss)): break
    else:
        x0, x1, _, cs = max(ve, key=lambda x: x[1] - x[0])
        if len(cs) > 1: return f"no caben las {len(cs)} caras; di cuál: " + " · ".join(f'{{"cara": ({c["cx"]:.0f}, {c["cy"]:.0f})}}' for c in cs)
        return f"la cara no cabe entera: con lo que se mueve ocupa el {100 * (x1 - x0) / AW:.0f} % del ancho y el hueco es el {100 - 100 * ancho:.0f} %"
    # al lado del panel, quieto a ×1,0: si el plano venía ampliado, el salto y la entrada caen en el mismo fotograma
    lim = [to[-1]["o"] + to[-1]["n"] for to in tomas]      # antes de cortar: cortar() acorta el plano que ya estaba
    if vs[0].get("t") or vs[0]["z1"] > 1.001 and f0 - vs[0]["o"] >= F(0.8): cortar(f0)
    ps = []; o = f0
    for k, (c, t, d, *zz) in enumerate(fuentes):
        z, cx, cy = zz[0] if zz else (None, 0.5, 0.5); n = f1 - o if k == len(fuentes) - 1 else F(d)
        ps.append({"clip": c, "in": round(t * FPS), "n": n, "o": o, "speed": 1.0, "zoom": z or 1.0, "cx": round(cx / AW if cx > 1 else cx, 4), "cy": round(cy / AH if cy > 1 else cy, 4)}); o += n
    p = {"f0": f0, "n": f1 - f0, "lado": l, "px": px, "ent": PANEL_ENTRA, "sal": 0, "planos": ps}
    for v in [v for v in vid if toca(v["o"], v["o"] + v["n"])]:
        v.update(z0=1.0, z1=1.0, t=0, panel=p, empuje=next(s for b, s in zip(lim, ss) if v["o"] < b))
    x, y = _plano(f1 - 1), _plano(f1)      # se va con el corte si ahí hay uno que se ve; si no, deslizando en la mitad de tiempo
    if x is y or y and seguida(x, y) and abs(x["z1"] - y["z0"]) < 0.01: p["sal"] = max(2, PANEL_ENTRA // 2)
    _paneles.append(p); caben = [m + s for (_, _, m, _), s in zip(ve, ss)]
    print(f"panel {_mm(f0)}, {(f1 - f0) / FPS:.1f} s, {l} ({100 * px / AW:.0f} %), {len(ps)} clip{'s' * (len(ps) > 1)}: la cara, en el {', '.join(f'{100 * (x - h0) / (h1 - h0):.0f}' for x in caben)} % de su hueco; se va {'deslizando' if p['sal'] else 'con el corte'}")
    if f1 - f0 > F(11): print(f"AVISO PANEL: el de {_mm(f0)} dura {(f1 - f0) / FPS:.1f} s; en las refs, de 2 a 10,5")
for a, *r in PANEL:
    o = r.pop() if isinstance(r[-1], dict) else {}; f0 = L.ancla(a); lis = [tuple(x) for x in r[0]] if isinstance(r[0], list) else None
    if set(o) - {"lado", "ancho", "cara"} or o.get("lado", "izq") not in ("izq", "der") or not 0.2 <= o.get("ancho", PANEL_ANCHO) <= 0.45 or lis and len(r) > 1 or not lis and not 3 <= len(r) <= 4:
        raise SystemExit(f'PANEL en {_mm(f0)}: se escribe como un BROLL, y al final, si hace falta, {{"lado": "izq" | "der", "ancho": de 0.2 a 0.45, "cara": (cx, cy)}}')
    if not lis:
        p = next(p for p in P if p["o"] <= f0 < p["o"] + p["n"]); lis = [(r[0], r[1], (p["o"] + p["n"] - f0) / FPS if r[2] is None else r[2], *r[3:])]
    if por := panel(pegar(f0), min(pegar(f0 + sum(F(x[2]) for x in lis)), L.total), lis, **o): print(f"AVISO PANEL: el de {_mm(f0)} no se pone: {por}")
_con_panel = [{"t": "panel", "titulo": "el panel al lado de la cara", "f0": p["f0"], "f1": p["f0"] + p["n"], "lado": p["lado"], "ancho": p["px"] / AW} for p in _paneles]
# ---- ningún tramo de bruto sale dos veces (ni en el cuerpo ni dentro del tráiler) ----
# Lucas, 2026-11-17 (alimentacion): «22:55–23:03 repites el mismo clip dos veces» y «se repite el clip de la terrapene en
# la intro». Causa: un V(…) de acción (los grillos) y la frase de después eran el mismo trozo de bruto: el pista de T(…)
# venía de Whisper (103 s) y la frase empezaba de verdad en 95,9 s; y un recurso que repetía el plano principal de justo
# antes. La regla («no se repite un tramo») existía, pero nada lo medía. El tráiler sí puede repetir lo del cuerpo (sale
# de él), pero no repetirse a sí mismo. Lo que se repita a propósito va en REPETIR_OK = [(clip, segundo)].
_cuerpo = M.get("cuerpo", 0); _z = lambda f: "tráiler" if f < _cuerpo else "cuerpo"; _que = lambda b: ("principal", "recurso", "panel")[b]
_us = [(v["clip"], v["in"] / FPS, (v["in"] + v["n"] * v["speed"]) / FPS, v["o"], _z(v["o"]), v.get("b", 2)) for v in vid + de_panel(vid)]      # los de un panel no llevan «b»
_rep = []
for i, (c, a, b, o, z, rb) in enumerate(_us):
    for c2, a2, b2, o2, z2, rb2 in _us[i + 1:]:
        if c == c2 and z == z2 and min(b, b2) - max(a, a2) > 0.3 and not any(cc == c and max(a, a2) - 1 <= tt <= min(b, b2) + 1 for cc, tt in REPETIR_OK):
            _rep.append(f"REPETIDO ({z}): {c} {max(a, a2):.1f}-{min(b, b2):.1f} s sale en {_mm(o)} ({_que(rb)}) y otra vez en {_mm(o2)} ({_que(rb2)})")
def _libre(c, a, b, o):
    """Tramo libre más cercano del mismo bruto, de la misma duración (para cambiar un recurso que repite): segundo o None."""
    d = b - a; usados_ = [(a2, b2) for c2, a2, b2, o2, z2, _ in _us if c2 == c and z2 == "cuerpo" and o2 != o]
    for k in range(1, 121):
        for t in (a - 0.5 * k, a + 0.5 * k):
            if t >= 0 and all(t + d <= a2 - 0.3 or t >= b2 + 0.3 for a2, b2 in usados_): return round(t, 1)
for r_ in _rep: print(r_)
for c, a, b, o, z, rb in _us:
    if rb and z == "cuerpo" and any(f" {c} " in r_ and _mm(o) in r_ for r_ in _rep):
        t = _libre(c, a, b, o); print(f"  -> el {_que(rb)} de {c} en {_mm(o)} ({a:.1f} s): tramo libre más cercano en {t} s (míralo con tira.py antes de usarlo)" if t is not None else f"  -> el {_que(rb)} de {c} en {_mm(o)}: no hay tramo libre cerca: otro bruto")
if _rep: parar("Hay trozos de bruto que salen dos veces: cambia el recurso, recorta el V(…) o la frase en edl.py, o, si es a propósito, REPETIR_OK en plan.py")
# ---- cada clip de recurso, una sola vez (estilo documental: UN_CLIP_UNA_VEZ; Lucas, 2026-12-03) ----
# «que no se repitan vídeos de stock o planos durante el vídeo, es mejor que haya variedad». REPETIDO solo mira el mismo
# tramo; esto mira el mismo CLIP en otro tramo. Dos V seguidos del mismo clip (corte de escala) cuentan como uno; el
# tráiler no cuenta (sale del cuerpo). Lo inevitable: REPETIR_CLIP_OK = [("clip", "por qué")] en plan.py.
if ajuste("UN_CLIP_UNA_VEZ", False):
    _okc = {c for c, *_ in g("REPETIR_CLIP_OK", [])}; _veces = {}
    for v in sorted((v for v in vid + de_panel(vid) if v.get("b", 1) and _z(v["o"]) == "cuerpo"), key=lambda v: v["o"]):
        ap = _veces.setdefault(v["clip"], [])
        if ap and v["o"] - ap[-1][1] <= F(0.5): ap[-1][1] = v["o"] + v["n"]
        else: ap.append([v["o"], v["o"] + v["n"]])
    _mc = [f"MISMO CLIP: {c} sale {len(ap)} veces de recurso ({', '.join(_mm(a) for a, _ in ap)})" for c, ap in _veces.items() if len(ap) > 1 and c not in _okc]
    for r_ in _mc: print(r_)
    if _mc: parar("Hay clips de recurso que salen más de una vez: pon otro clip del mismo tema (trabajo/stock_candidatos.md) o, "
                  "si al volver significa otra cosa (que falte material no vale), REPETIR_CLIP_OK = [(clip, 'por qué')] en plan.py (documental.md § 2)")
# ---- el recurso entra al INICIO de la frase que lo nombra (estilo documental: AVISO_ENTRADA; Lucas, 2026-12-03) ----
# Medido en las 13 refs (documental.md § 5): el plano de lo que se nombra entra ANTES de la palabra en los 13 (mediana
# −0,14 a −1,9 s), casi nunca tarde (0–2 de cada 15–30), y con voz seguida el corte cae al inicio de la frase (62–80 % a ±0,3 s;
# donde la voz calla y manda lo que pasa, 8–26 %). Aviso, no para: a veces es a propósito (el segundo
# nombre de una frase larga, en su artículo; un gag). Inicio de frase = tras . ? ! … ; : , o una pausa de ≥ 0,35 s.
if ajuste("AVISO_ENTRADA", False):
    _pw = L.palabras; _bien = _tot = 0
    for f_, c_ in _entradas:
        if _z(f_) != "cuerpo": continue
        sig = [w_ for w_ in _pw if w_["o1"] > f_]
        if not sig: continue
        s0 = max((x for x in INICIOS if x <= max(f_, sig[0]["o0"]) + F(0.05)), default=None)
        if s0 is None: continue
        _tot += 1; d = (f_ - s0) / FPS
        if -2.5 <= d <= 0.3: _bien += 1; continue
        txt = " ".join(w_["w"].strip() for w_ in _pw if s0 <= w_["o0"])[:45]
        print(f"AVISO ENTRADA: el recurso {c_} en {_mm(f_)} entra {d:+.1f} s respecto al inicio de su frase («{txt}…»): "
              + ("tarde, a mitad de frase: adelántalo al inicio de la frase" if d > 0.3 else "demasiado pronto, en la frase anterior"))
    if _tot: print(f"Recurso al inicio de su frase: {100 * _bien // _tot} % de {_tot} (con voz seguida, 62–80 %; documental.md § 5)")
# ---- tráiler-resumen: planos cortos y variados ----
# Lucas, 2026-11-17: «el primer clip se ve muy largo… si la intro es un recap, los clips tienen que ser llamativos para la
# retención». Un recurso del tráiler de más de 2,6 s se monta con varios planos (BROLL con lista).
_g = []
for v in vid:
    if v["o"] >= _cuerpo or not v["b"]: continue
    if _g and _g[-1][-1]["clip"] == v["clip"] and _g[-1][-1]["o"] + _g[-1][-1]["n"] == v["o"] and _g[-1][-1]["in"] + _g[-1][-1]["n"] == v["in"]: _g[-1].append(v)
    else: _g.append([v])
for pl in _g:
    n = sum(v["n"] for v in pl)
    if n > F(2.6): print(f"AVISO tráiler: el recurso de {pl[0]['clip']} en {_mm(pl[0]['o'])} dura {n / FPS:.1f} s: en el tráiler, 1,5–2,5 s por plano (BROLL con lista de varios animales o momentos llamativos)")

# ---- gráficos ----
if TITULO and "titulo" in M:
    # G019: el título se va EN el corte (Rubén, Alessio ×2). Acababa 2 fotogramas antes de su final y, si le faltaba poco para el corte, antes todavía: en ese resto se
    # veía el plano sin título y sin oscurecer, como un destello (casa-creadores v2, 0:25,83). TITULO_AL_CORTE = False, como antes.
    corte_ = ajuste("TITULO_AL_CORTE", True); f1 = M["titulo"] + F(TITULO.get("dur", 4.0))
    items.append({"t": "titulo", "f0": M["titulo"], "f1": max(M["titulo"] + F(1), pegar(f1)) if corte_ else f1, **({} if corte_ else {"sale": 2}), "arriba": TITULO.get("arriba", ""), "grande": TITULO["grande"], "abajo": TITULO.get("abajo", ""), **({"snd": TITULO["snd"]} if TITULO.get("snd") else {})})
for s in L.secciones:
    items.append({"t": "seccion", "f0": s["o"] + F(0.12), "f1": s["o"] + F(3.12), "n": s["n"], "de": len(L.secciones), "titulo": s["titulo"], "sub": s["sub"],
                  **({} if ajuste("CONTADOR_CAPITULOS", False) else {"contador": False})})
for a, d, reg, nueva in MAPAS:
    f0 = L.ancla(a); items.append({"t": "mapa", "f0": f0, "f1": f0 + F(d), "reg": reg, "nueva": nueva})
for a, d, txt, *col in SUBS:
    f0 = L.ancla(a); items.append({"t": "sub", "f0": f0, "f1": f0 + F(d), "txt": txt, **({"color": col[0]} if col else {})})
if SUSCRIBE:
    f0 = L.ancla(SUSCRIBE[0]); items.append({"t": "suscribe", "f0": f0, "f1": f0 + F(2.8), "txt": SUSCRIBE[1]})
for a, n, *op in BOTONES:
    o = dict(op[0]) if op else {}; vel = float(o.pop("vel", 1)); base = f"b{n:02d}"; bj = f"{ESTUDIO}/public/botones/{base}.json"
    if not os.path.exists(bj): raise SystemExit(f"No existe el botón {n} ({bj}); los hay del 1 al 16")
    arch = f"{base}_{IDIOMA}" if IDIOMA and os.path.exists(f"{ESTUDIO}/public/botones/{base}_{IDIOMA}.webm") else base      # su versión en el idioma del vídeo, si la hay
    if IDIOMA and IDIOMA != "es" and arch == base:
        print(f"AVISO: el vídeo es en «{IDIOMA}» y el botón {n} no tiene versión en ese idioma: si lleva texto (base/recursos.md -> Botones), saldrá en español. El 2 se traduce con herramientas/boton_idioma.py")
    caja = json.load(open(bj)); f0 = L.ancla(a); o.setdefault("esc", BOTON_ESC)
    # su sonido lo pone paso5 (SFX "boton"): un clic en cada pulsación, en los fotogramas "clics" de su .json; el que no pulsa nada
    # (6, 10), un pop al salir. Los bNN.mp3 están MUDOS (−91 dB los 16; casa-creadores, 2026-11-25): no se usan. "snd" en el plan manda.
    if "snd" not in o and not caja.get("clics"): o.update(snd=["pop", 0.25], snd_en=F(0.2 / vel))
    items.append({"t": "boton", "f0": f0, "f1": f0 + F(caja["dur"] / vel), "n": n, "arch": arch, "vel": vel, "caja": caja, **o})
# Cada gráfico propio recibe el idioma del vídeo y el logo de la marca en ese idioma (marca.json -> "logo", archivo de
# estudio/public/personal/<creador>/). Si el logo de ese idioma no está, va "" y se avisa: mejor sin logo que con el de otro canal.
_m = marca(); _logo = _m.get("logo")
if _logo and not os.path.exists(f"{ESTUDIO}/public/personal/{CREADOR}/{_logo}"):
    print(f"AVISO: falta el logo de la marca para «{IDIOMA}»: estudio/public/personal/{CREADOR}/{_logo}. Los gráficos propios que lo usan saldrán SIN logo. Pídeselo al creador.")
    _logo = ""
for a, d, tipo, *op in PROPIOS:
    f0 = L.ancla(a); items.append({"t": tipo, "f0": f0, "f1": f0 + F(d), "idioma": IDIOMA, **({} if _logo is None else {"logo": _logo}), **(op[0] if op else {})})
for i, e in enumerate(esp):
    if e["tipo"] != "dato": continue
    pl = [v for v in vid if v.get("esp") == i and not v["b"]]
    if not pl: print("AVISO: dato sin plano (tapado por recurso o sin sitio):", e["grande"]); continue
    v = pl[0]; x, y, mw = 0.5, 0.74, 0.4
    if v["cx"] is not None and v["z1"] > 1.2:   # cara a un lado -> la cifra, centrada en el hueco del otro
        w, h, cxr, cyr = encuadre(v["z1"], v["cx"], v["cy"], v["ax"], v["ay"]); xo = (v["cx"] * v["z1"] - cxr) / AW
        x, y = ((xo + 0.11 + 0.98) / 2 if xo < 0.5 else (xo - 0.11 + 0.02) / 2), 0.46; mw = (0.98 - xo - 0.11 if xo < 0.5 else xo - 0.11 - 0.02) * 0.92
    else: print(f"AVISO: dato {'en un tramo tranquilo' if quieto(v) else 'sin cara'}, va abajo al centro:", e["grande"])
    items.append({"t": "dato", "f0": v["o"] + F(0.08), "f1": pl[-1]["o"] + pl[-1]["n"], "grande": e["grande"], "peq": e["peq"], "x": round(x, 3), "y": y, "mw": round(mw, 3)})
_limpio = {"limpio": True} if ajuste("GOLPES_LIMPIOS", False) else {}      # documental: sin contorno, pequeño y quieto; {"limpio": False} en uno lo deja como siempre
for a, d, txt, *op in GOLPES:      # (ancla, segundos, "TEXTO"[, {"y": 0.62}]): y = altura de la base si abajo tapa lo que se enseña
    f0 = L.ancla(a); al = next((p for p in _con_panel if p["f0"] <= f0 < p["f1"]), None)      # con un panel, centrado en lo que queda libre
    items.append({"t": "golpe", "f0": f0, "f1": f0 + F(d), "txt": txt, **_limpio, **({"x": round((1 + (al["ancho"] if al["lado"] == "izq" else -al["ancho"])) / 2, 3)} if al else {}), **(op[0] if op else {})})
for a, ret, d, txt in NOTAS:
    f0 = L.ancla(a) + F(ret); items.append({"t": "nota", "f0": f0, "f1": f0 + F(d), "txt": txt})
# ---- kit de intros (Intro.tsx): solo si el plan.py los pide ----
for a, d, *op in OSCURECER:        # va PRIMERO (debajo de todo lo que coincida con él)
    f0 = L.ancla(a); items.insert(0, {"t": "oscurecer", "f0": f0, "f1": f0 + F(d), **(op[0] if op else {})})
for a, d, izq, der, *op in PARTIDAS:
    f0 = L.ancla(a); items.append({"t": "partida", "f0": f0, "f1": f0 + F(d), "izq": izq, "der": der, **(op[0] if op else {})})
for a, txt, *op in MAQUINA:
    o = dict(op[0]) if op else {}; f0 = L.ancla(a)
    n = int(np.ceil(len(txt) / float(o.get("cps", 1)))) + int(o.get("fijo", 25))
    items.append({"t": "maquina", "f0": f0, "f1": f0 + n, "txt": txt, **o})
def _cara_en(fr):
    """(x, y) de la cara en pantalla (0-1) en el frame `fr` del montaje, o None si ese plano no tiene cara."""
    v = next((v for v in vid if v["o"] <= fr < v["o"] + v["n"] and not v.get("b")), None)
    if not v: return None
    w, h, cxr, cyr = encuadre(v["z1"], v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", 0.5))
    if v.get("panel"): cxr -= v["empuje"] * avance(v["panel"], fr - v["panel"]["f0"])      # al lado de un panel, el plano está corrido
    if v.get("cx") is not None:
        c = _CARAS.en(v["clip"], v["in"] + int((fr - v["o"]) * v.get("speed", 1)), 5)
        return (v["cx"] * v["z1"] - cxr) / AW, (v["cy"] * v["z1"] - cyr) / AH, ((c["w"] if c else AW * 0.08) * v["z1"]) / AW
    # plano sin cara asignada (planos V de acción, sin zoom a una cara): se mira la cara detectada en ese trozo del bruto
    # (Windows, banco D360: la X caía al centro aunque caras_<clip>.json tenía la cara en ese segundo)
    c = _CARAS.en(v["clip"], v["in"] + int((fr - v["o"]) * v.get("speed", 1)), 5)
    if not c: return None
    x, y = (c["cx"] * v["z1"] - cxr) / AW, (c["cy"] * v["z1"] - cyr) / AH
    return (x, y, c["w"] * v["z1"] / AW) if 0 <= x <= 1 and 0 <= y <= 1 else None      # (x, y, ancho de la cara) en pantalla
for a, d, hasta, *op in CONTADORES:
    f0 = L.ancla(a); o = dict(op[0]) if op else {}; cara = _cara_en(f0 + 2)
    # Banco de pruebas (2026-11-24): un contador puesto a mano en x 0,72 le tapaba la cara a Reino. Sin x en el plan, va en
    # el hueco al otro lado de la cara (como los DATOS); con x puesta, se avisa si cae encima de ella.
    if cara and "x" not in o:
        x = (cara[0] + 0.11 + 0.98) / 2 if cara[0] < 0.5 else (cara[0] - 0.11 + 0.02) / 2
        cj = caja_texto({"t": "contador", "hasta": hasta, **o, "x": 0.5}); mw = (cj[0][2] - cj[0][0]) / 2 + 0.04 if cj else 0.25      # margen al borde: el 4 % de todos los textos
        o["x"], o["y"] = round(min(max(x, mw), 1 - mw), 3), o.get("y", 0.42)      # que quepa entero (nunca «SE SALE»)
    elif cara and abs(o.get("x", 0.5) - cara[0]) < 0.2 and abs(o.get("y", 0.4) - cara[1]) < 0.22:
        print(f"AVISO CARA: el contador {hasta} en {f0 / FPS:.1f} s cae encima de la cara ({cara[0]:.2f}, {cara[1]:.2f}): quita x/y del plan y se coloca solo")
    items.append({"t": "contador", "f0": f0, "f1": f0 + F(d), "hasta": hasta, "idioma": IDIOMA, **o})
for a, txt, *op in CARTELAS_DIA:
    o = dict(op[0]) if op else {}; f0 = L.ancla(a)
    # de 40 letras en adelante baja de tamaño para caber en una línea (0,75 = la letra más ancha, Unbounded en mayúsculas),
    # nunca a menos que antes; el "alto" puesto en el plan manda
    alto = min(CARTELA_DIA_ALTO, max(0.022, 0.92 * AW / (max(len(txt), 2) * 0.75 * 1.38 * AH)))
    items.append({"t": "cartela_dia", "f0": f0, "f1": f0 + int(o.get("flash_in", 6)) + int(o.get("negro", 41)) + int(o.get("flash_out", 5)), "txt": txt, "alto": round(alto, 4), **o})
# ---- DETRAS: el golpe grande va AL LADO de la persona, con su borde interior un poco por detrás de ella (Nil OGT: el «24 %»
# en x 15–47 %, solo la mano por delante). Antes iba centrado y la persona lo partía por la mitad («TI··OS»; Windows, banco).
for a_, d_ in getattr(plan, "DETRAS", []):
    g0 = L.ancla(a_); g1 = g0 + F(d_); cara = _cara_en(g0 + 2)
    for it in items:
        # "detras": "centro" (Rubén Holgado «TITANIC», The Fezz, el «SUBJECT 6» del reel de Lucas; 2026-12-14): el título va A
        # TODO EL ANCHO, centrado en la cabeza y a su altura; la cabeza tapa el centro y se lee por los extremos. Sube por
        # detrás en 8 f, sin rebote. detras.py no lo mueve y lo juzga con su propio criterio (tapado ≤ 55 % y los dos extremos libres).
        if it["t"] == "golpe" and it.get("detras") == "centro" and it["f1"] > g0 and it["f0"] < g1:
            it.setdefault("alto", 0.34); it.setdefault("entrada", "sube")
            cj = caja_texto({**it, "x": 0.5, "y": 0.1})[0]; w, h = cj[2] - cj[0], cj[3] - cj[1]
            if "x" not in it: it["x"] = round(min(max(cara[0] if cara else 0.5, w / 2 + 0.04), 1 - w / 2 - 0.04), 3)
            if "y" not in it: it["y"] = round(min(max(1 - (cara[1] if cara else 0.38) - h / 2, 0.04), 0.96 - h), 3)
            print(f"DETRAS (centro): «{it.get('txt')}» centrado en x {it['x']}, base a {it['y']} del borde de abajo, alto {it['alto']}" + ("" if cara else "  (sin cara detectada: al centro; ponle x/y)"))
            continue
        if it["t"] != "golpe" or not it.get("alto") or "x" in it or it["f1"] <= g0 or it["f0"] >= g1 or not cara: continue
        # el cuerpo (hombros, brazos) mide ~3 caras de ancho: el texto llega hasta 0,8 caras del centro: el hombro y la mano pasan por delante (5–15 %)
        izq = cara[0] >= 0.5; borde_int = cara[0] + (-1 if izq else 1) * 0.8 * cara[2]
        hueco = (borde_int - 0.04) if izq else (0.96 - borde_int)
        while True:
            cj = caja_texto({**it, "x": 0.5})[0]; w = cj[2] - cj[0]
            if w <= hueco or it["alto"] <= 0.12: break
            it["alto"] = round(it["alto"] * 0.92, 3)
        it["x"] = round((borde_int - w / 2) if izq else (borde_int + w / 2), 3); it["detras_auto"] = "y" not in it      # detras.py lo afina con la silueta
        print(f"DETRAS: «{it.get('txt')}» a la {'izquierda' if izq else 'derecha'} de la persona (x {it['x']}, alto {it['alto']})")

# ---- juego y destello (Juego.tsx): solo si el plan.py los pide ----
for a, *op in DESTELLOS:
    o = dict(op[0]) if op else {}; f0 = L.ancla(a); items.append({"t": "destello", "f0": f0, "f1": f0 + int(o.get("f", 6)), **o})
_visto = {y["o"]: (x, y) for x, y in zip(vid, vid[1:]) if x["clip"] != y["clip"] or abs(x["in"] + x["n"] * x["speed"] - y["in"]) > 1 or abs(x["z1"] - y["z0"]) > 0.01}
def al_corte(f):   # solo a un corte que se VE: donde el motor parte la misma toma sin saltar ni cambiar de tamaño, manda la palabra
    c = min(_visto, key=lambda x: abs(x - f), default=f); return c if abs(c - f) < F(0.2) else f
for a, d, hasta, *op in MARCADORES:
    f0 = L.ancla(a); f1 = f0 + F(d); o = dict(op[0]) if op else {}
    if isinstance(hasta, (list, tuple)):      # el contador que salta: [fotograma desde que entra, valor] de cada cifra
        f0, f1 = al_corte(f0), al_corte(f1); vs = [[0, o.pop("desde", 0)]]
        for an, val in hasta:
            k = al_corte(L.ancla(an)) - f0
            if not vs[-1][0] <= k < f1 - f0: raise SystemExit(f"MARCADORES en {_mm(f0)}: el {val} ({_mm(f0 + k)}) cae " + ("antes que la cifra anterior: revisa su ancla" if k < f1 - f0 else "cuando el contador ya se ha ido: dale más segundos"))
            vs = (vs[:-1] if k == vs[-1][0] else vs) + [[k, val]]      # dos en el mismo corte: manda la última (la otra sería un parpadeo)
        for k, val in vs[1:]:
            x, y = _visto.get(f0 + k, (None, None))
            if x and x["clip"] == y["clip"] and abs(x["z1"] - y["z0"]) > 0.01: print(f"AVISO CONTADOR: en {_mm(f0 + k)} la cifra pasa a {val} y el plano cambia de tamaño (×{x['z1']:g} → ×{y['z0']:g}): parece otro plano. Mueve o quita el zoom que has pedido ahí")
        o["valores"] = vs; hasta = vs[-1][1]
        print(f"contador {_mm(f0)}–{_mm(f1)}: {vs[0][1]}" + "".join(f" → {val} ({_mm(f0 + k)}{', en el corte' if f0 + k in _visto else ''})" for k, val in vs[1:]))
    items.append({"t": "marcador", "f0": f0, "f1": f1, "hasta": hasta, "idioma": IDIOMA, **o})
for it in items:      # el número de ahora no va sobre lo de antes ni lo de luego: se quita con el corte y vuelve igual (JJW y MrBeast)
    if it["t"] == "marcador" and (q := [[x["f0"] - it["f0"], x["f1"] - it["f0"]] for x in _mom if x["f0"] < it["f1"] and x["f1"] > it["f0"]]): it["oculto"] = q
for a, d, *op in BARRAS:
    f0 = L.ancla(a); items.append({"t": "barra", "f0": f0, "f1": f0 + F(d), **(op[0] if op else {})})
for a, d, lis, *op in LISTAS:
    f0 = L.ancla(a); items.append({"t": "lista", "f0": f0, "f1": f0 + F(d), "items": lis, **(op[0] if op else {})})
for a, d, *op in VIDAS:
    f0 = L.ancla(a); items.append({"t": "vidas", "f0": f0, "f1": f0 + F(d), **(op[0] if op else {})})
for a, d, *op in ELIMINADOS:      # sin x/y en el plan, la X va sobre la persona (su cara y el pecho), no en el centro
    f0 = L.ancla(a); o = dict(op[0]) if op else {}; cara = _cara_en(f0 + 2)
    if cara and "x" not in o: o["x"], o["y"] = round(cara[0], 3), round(min(max(cara[1] + 0.12, 0.25), 0.75), 3)
    elif not cara and "x" not in o: print(f"AVISO: X de eliminado en {f0 / FPS:.1f} s sin cara detectada: va al centro (pon x/y)")
    # SIGUE a la persona mientras está (Lucas, banco 2026-11-24: «la suya trackea el cuerpo»): seguimiento de la cara con
    # seguir() en el bruto, pasado a pantalla con el encuadre del plano y suavizado (media de 5 f). Fuera de su plano, quieta.
    v = next((v for v in vid if v["o"] <= f0 + 2 < v["o"] + v["n"] and not v.get("b")), None)
    if cara and v and o.get("seguir", True) and "x" in o and not (op and "x" in op[0]):
        n = min(F(d), v["o"] + v["n"] - f0); sp = v.get("speed", 1); fin = v["in"] + int((f0 - v["o"]) * sp)
        c = _CARAS.en(v["clip"], fin, 5)
        if c and n > 2:
            try:
                tr = (v["clip"], fin / FPS, (fin + n * sp) / FPS, (c["cx"], c["cy"], max(c["w"] * 0.45, 30)))
                bru = (cara_fotogramas(*tr) if ELIMINADO_CARA else None) or seguir(*tr)
                w_, h_, cxr, cyr = encuadre(v["z1"], v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", 0.5))
                dy = o["y"] - cara[1]
                pp = np.array([[(px * v["z1"] - cxr) / AW, (py * v["z1"] - cyr) / AH + dy] for px, py in bru[::max(1, int(round(sp)))]][:n])
                if len(pp) > 4: pp = np.array([pp[max(0, i - 2):i + 3].mean(0) for i in range(len(pp))])
                o["pos"] = [[round(float(x), 4), round(float(y), 4)] for x, y in pp]
            except Exception as ex: print(f"AVISO: no se pudo seguir a la persona para la X en {f0 / FPS:.1f} s ({ex}); queda quieta")
    items.append({"t": "eliminado", "f0": f0, "f1": f0 + F(d), **o})
# ---- estilo MOTION (motion_plan.py → Motion.tsx): BLOQUES y piezas MOTION, solo si plan.py los pide ----
from motion_plan import items_motion, fuentes_base, lienzo_vacio
items += items_motion(plan, L, F, FPS, ajuste, _cara_en, ESTUDIO, IDIOMA)
# Las piezas motion van con los cortes del montaje (banco con bruto real, 2026-12-09; solo con MOTION, no toca la base):
_cm = sorted({v["o"] for v in vid})
for it in items:
    if not it["t"].startswith("m_"): continue
    # - sobre el presentador, una pieza que acabaría hasta 0,4 s después de un corte se va CON él (en la ref de la palabra a palabra, corte seco)
    if it.get("sobre") == "presentador" and not it.get("sin_salida"):
        c = max((c for c in _cm if 0 <= it["f1"] - c <= F(0.4) and c - it["f0"] >= F(0.5)), default=None)
        if c is not None: it["f1"] = c; it["sin_salida"] = True
    # - blur cut: ningún corte del montaje dentro de los fotogramas en que el presentador se desenfoca antes del corte al gráfico
    if it["t"] == "m_lienzo" and it.get("bc"):
        c = next((c for c in _cm if 0 < it["f0"] - c <= F(0.2)), None)
        if c is not None: print(f"AVISO MOTION: hay un corte del montaje {it['f0'] - c} fotogramas antes del blur cut de {it['f0'] / FPS:.1f} s (cae dentro del desenfoque de salida): cuelga el bloque del principio de esa frase o de una palabra posterior")
# ---- ningún texto se va antes de que se haya DICHO entero y se pueda leer (comun.texto_dicho) ----
# Se alarga solo hasta medio segundo después de su última palabra (o hasta la pausa) y nunca menos que el tiempo de
# leerlo; sin pisar el texto siguiente. Imprime lo que alarga: si un texto crece mucho, mira si el ancla está bien.
_voz = {"golpe", "nota"} | {p[2] for p in PROPIOS}
_cortes = sorted({v["o"] for v in vid} | {L.total})
_tx = sorted([it for it in items if it["t"] in _voz and any(it.get(k) for k in ("txt", "grande", "sub"))], key=lambda x: x["f0"])
for it in _tx:
    txt = " ".join(str(it.get(k, "")) for k in ("txt", "grande", "sub") if it.get(k))
    fe = it["f0"] + F(getattr(plan, "RETARDO_TEXTO", {}).get(it["t"], 0))      # desde cuándo se puede LEER (una burbuja que asoma)
    fin, ult = texto_dicho(L.palabras, it.get("txt") or it.get("grande") or txt, fe, it["f1"])
    fin = max(fin, fe + max(F(1.2), F(0.6 + 0.3 * len(txt.split()))))
    if fin <= it["f1"]: continue
    sig = min((o["f0"] for o in items if o is not it and o["f0"] > it["f0"] and o["t"] not in ("trk", "boton", "suscribe") and o["f0"] < fin + F(0.8)), default=None)
    tope = sig - F(0.3) if sig is not None else L.total
    if tope < fin: print(f"AVISO: «{txt[:30]}» necesita hasta {fin / FPS:.1f} s para decirse y leerse, pero el texto siguiente entra en {sig / FPS:.1f} s: sepáralos en plan.py")
    nuevo = max(it["f1"], min(fin, tope))
    cs = [c for c in _cortes if nuevo - F(0.5) < c < nuevo and c - it["f0"] >= F(0.5)]      # sin colas: si cruza un corte, lo pisa medio segundo
    if cs and nuevo > it["f1"] and max(cs) + F(0.5) <= tope: nuevo = max(cs) + F(0.5)
    if nuevo > it["f1"]: print(f"texto alargado {(nuevo - it['f1']) / FPS:+.1f} s hasta que se dice y se lee: «{txt[:40]}»" + (f" (última palabra «{ult['w']}»)" if ult else "")); it["f1"] = nuevo
    it["_min"], it["_tope"] = nuevo, tope
# ---- los textos van con los cortes ----
# Un texto que acaba a unos fotogramas de un corte se ajusta a él, y uno que entra unos fotogramas antes de un corte entra
# EN el corte (Lucas, 2026-11-12: un texto que se cuela 2 fotogramas en el plano siguiente, o que se va 3 antes, se nota).
# Nunca se adelanta la entrada: un texto no sale antes de su palabra. Lo demás (que entre en SU palabra y aguante la
# frase) se decide en plan.py y se mide con timing_textos.py.
_cortes = sorted({v["o"] for v in vid} | {L.total})
_ajusta = {"golpe", "nota", "sub", "suscribe"} | {p[2] for p in PROPIOS}
for it in items:
    if it["t"] not in _ajusta: continue
    c1 = min(_cortes, key=lambda c: abs(c - it["f1"])); c0 = min((c for c in _cortes if c > it["f0"]), default=None)
    if 0 < abs(c1 - it["f1"]) <= F(0.24) and c1 - it["f0"] >= F(0.5):
        if c1 >= it.get("_min", 0): it["f1"] = c1
        elif c1 + F(0.5) <= it.get("_tope", 10 ** 9): it["f1"] = c1 + F(0.5)      # no se recorta lo que hace falta para decirlo y leerlo: pisa el plano siguiente medio segundo
    if c0 is not None and c0 - it["f0"] <= F(0.2) and it["f1"] - c0 >= F(0.5): it["f0"] = c0
for it in items: it.pop("_min", None); it.pop("_tope", None)
# ---- el botón de suscribir va SOLO en pantalla ----
# Lucas, 2026-11-14 (prueba-3): «se solapan el botón de suscribir y el texto de "soltar cable"». El botón se cuelga de
# «suscribiros» y el texto, de la frase de justo después: los dos caen abajo en el centro. Ningún texto ni gráfico comparte
# tiempo con el botón: el texto va a la repetición de su frase o a la siguiente, después del botón (o el botón a otra
# frase). No se renderiza con un choque.
_choques = [(b, it) for b in items if b["t"] in ("boton", "suscribe") for it in items + _con_panel
            if it is not b and it["t"] not in ("boton", "suscribe") and it["f0"] < b["f1"] and it["f1"] > b["f0"]]
for b, it in _choques:
    txt = " ".join(str(it.get(k, "")) for k in ("txt", "grande", "titulo", "sub") if it.get(k)) or it["t"]
    print(f"CHOQUE: «{txt[:40]}» ({it['t']}, {it['f0'] / FPS:.1f}-{it['f1'] / FPS:.1f} s) pisa el botón de suscribir ({b['f0'] / FPS:.1f}-{b['f1'] / FPS:.1f} s)")
if _choques: raise SystemExit("El botón de suscribir va solo: cuelga esos textos de después del botón (la repetición de su frase o la siguiente) o mueve el botón en plan.py")
# el botón acaba mientras él habla: si no, su final (el cuadrado rojo recogiéndose) se ve sobre lo que viene después de la
# voz (un negro, la intro, el outro, un clip sin voz). vaciamos-estanque (2026-11-19): 0,5 s sobre un negro; se arregló con
# "vel": 1.45. Seguir sobre otra pieza HABLADA (un corte dentro de lo que dice) es normal y no avisa.
for b in [it for it in items if it["t"] in ("boton", "suscribe")]:
    sobra = [p for p in P if p["k"] != "T" and p["o"] < b["f1"] and p["o"] + p["n"] > b["f0"]]
    fin = min([p["o"] for p in sobra] + [L.total])
    if b["f1"] > fin + F(0.1):
        que = f"{sobra[0]['clip']}" + (f" ({sobra[0]['tag']})" if sobra and sobra[0].get("tag") else "") if sobra else "el final del vídeo"
        print(f"AVISO BOTÓN: el botón ({b['f0'] / FPS:.1f}-{b['f1'] / FPS:.1f} s) sigue {(b['f1'] - fin) / FPS:.1f} s sobre {que}, que no es voz: "
              f"sube \"vel\" en BOTONES o adelanta su ancla")
# ---- dos gráficos nunca se pisan en pantalla ----
# (comun.caja_texto: dónde cae cada uno). La tarjeta de capítulo y el rótulo de la especie de su primera frase eran el
# caso típico: el rótulo se cuelga de DESPUÉS de la tarjeta (su f1 + 0,3 s: la siguiente vez que se nombra, o con un
# desplazamiento), o se sube con "y" / va a un lado con "lado".
_vis = [it for it in items + _con_panel if it["t"] not in ("boton", "suscribe")]      # a la columna de un panel tampoco le cae nada encima
_sin_caja = lambda x, y: x["t"] == "panel" and y["t"] not in ("oscurecer", "destello") and not caja_texto(y)      # las letras de motion y otros gráficos sin sitio conocido: con un panel, o uno u otro
_pis = []
for i, x in enumerate(_vis):
    for y in _vis[i + 1:]:
        if not (x["f0"] < y["f1"] and y["f0"] < x["f1"]): continue
        if x["t"] in ("mapa", "titulo") and y["t"] in ("mapa", "titulo"): continue     # a pantalla completa: el segundo sustituye al primero (mapas encadenados)
        if {x["t"], y["t"]} == {"momento", "marcador"}: continue      # el marcador se quita mientras (`oculto`)
        # los rótulos con flecha se mueven: se comparan instante a instante (5 muestras del tiempo en que coinciden)
        a0, a1 = max(x["f0"], y["f0"]), min(x["f1"], y["f1"])
        _ms = [a0 + (a1 - a0) * k // 4 for k in range(5)] if "trk" in (x["t"], y["t"]) else [None]
        if max(cruce(caja_texto(x, m), caja_texto(y, m)) for m in _ms) > 0.0015 or _sin_caja(x, y) or _sin_caja(y, x):
            nom = lambda it: (" ".join(str(it.get(k, "")) for k in ("txt", "grande", "titulo") if it.get(k)) or it["t"])[:30]
            _pis.append(f"PISA: «{nom(x)}» ({x['t']}, {x['f0'] / FPS:.1f}-{x['f1'] / FPS:.1f} s) y «{nom(y)}» ({y['t']}, {y['f0'] / FPS:.1f}-{y['f1'] / FPS:.1f} s) a la vez y en el mismo sitio")
for p_ in _pis: print(p_)
if _pis: parar("Dos gráficos se pisan: retrasa el segundo hasta que se vaya el primero (su ancla + segundos), súbelo (\"y\"), llévalo a un lado (\"lado\") o quítalo. Nunca se renderiza con un solape.")
# ---- ningún texto se sale del cuadro (Lucas, 2026-11-17: «los textos no se pueden salir de pantalla nunca, es un error muy
# grande»; en alimentacion v2, dos rótulos con lado="der" se cortaban por la derecha). Los componentes ya se encogen y se
# pegan al borde con margen; esto avisa si aun así algo queda fuera (texto larguísimo, x a mano, un gráfico propio nuevo).
_fue = [(it, fuera(caja_texto(it))) for it in items if it["t"] not in ("titulo", "mapa")]
_fue = [(it, d) for it, d in _fue if d > 0]
for it, d in _fue:
    nom = (" ".join(str(it.get(k, "")) for k in ("txt", "grande", "titulo") if it.get(k)) or it["t"])[:40]
    print(f"SE SALE: «{nom}» ({it['t']}, {it['f0'] / FPS:.1f} s) se sale del cuadro un {d * 100:.1f} %")
if _fue: raise SystemExit("Un texto se sale del cuadro: acórtalo (o pártelo en dos líneas con «|»), quita \"x\" a mano o cámbialo de lado. Nunca se renderiza con un texto cortado.")
items.sort(key=lambda x: x["f0"])
# rangos con gráfico (los que Remotion renderiza): se funden los que quedan a menos de medio segundo
rangos = []
for it in items:
    if rangos and it["f0"] <= rangos[-1][1] + F(0.48): rangos[-1][1] = max(rangos[-1][1], it["f1"])
    else: rangos.append([it["f0"], it["f1"]])
os.makedirs(os.path.dirname(CAPAS_JSON), exist_ok=True)
json.dump({"fps": FPS, "total": L.total, "ancho": AW, "alto": AH, "creador": CREADOR, "marca": marca(), "items": items, "rangos": rangos}, open(CAPAS_JSON, "w", encoding="utf-8"), ensure_ascii=False)
# ---- deriva lenta del presentador (estilo motion: «la cámara nunca se para», +0,4–2,5 %/s; motion.md § 3) ----
# Solo con CREEP en el estilo o en los ajustes del creador (la base no lo tiene). Va al final, con los planos ya partidos:
# cada plano del presentador sin otro zoom animado se acerca CREEP por segundo desde su primer fotograma y vuelve en el corte.
_creep = ajuste("CREEP", 0)
if _creep:
    _abren = {y["o"] for x, y in zip(vid, vid[1:]) if y.get("abre") and seguida(x, y)}      # lo que va justo antes de abrir se queda quieto: la apertura sale de esa escala, y si no, un saltito
    for v in vid:
        if v["o"] + v["n"] in _abren: continue
        if v.get("quieto") or v.get("reac") or v.get("panel") or bajo_contador(v["o"], v["o"] + v["n"]): continue      # en tarjeta, en pantalla partida o al lado de un panel, quieto; el golpe de REACCIONES y lo que va bajo un contador que salta, a escala fija
        if any(x < v["o"] + v["n"] and y > v["o"] for x, y in _con_nombre): continue      # el nombre va clavado a la cabeza
        if not v.get("b") and not v.get("t") and not v.get("anim") and v["z0"] == v["z1"] and v["n"] > F(0.8):
            v["anim"] = {"tipo": "rampa", "desde": 0, "hasta": v["n"], "vel": _creep}
# ---- tramos de render: ~24 s o 12 planos, sin partir ningún gráfico ----
tramos = []; cur = []
libre = lambda fin: not any(a < fin < b for a, b in rangos + [(x["f0"], x["f1"]) for x in _con_panel])
for v in vid:
    cur.append(v); fin = v["o"] + v["n"]
    if (fin - cur[0]["o"] >= F(24) or len(cur) >= 12) and libre(fin): tramos.append(cur); cur = []
if cur: tramos.append(cur)
json.dump({"total": L.total, "tramos": tramos, "rangos": rangos, **({"apartes": _apartes} if _apartes else {})}, open(f"{TRABAJO}/video.json", "w"))
if any(it["t"] == "m_base" for it in items):      # estilo motion: el presentador de cada bloque sale del montaje limpio de su tramo
    lienzo_vacio(items, FPS); fuentes_base(items, tramos, SLUG)
    json.dump({"fps": FPS, "total": L.total, "ancho": AW, "alto": AH, "creador": CREADOR, "marca": marca(), "items": items, "rangos": rangos}, open(CAPAS_JSON, "w", encoding="utf-8"), ensure_ascii=False)
dur = np.array([v["n"] / FPS for v in vid]); zs = [v for v in vid if v["z0"] != 1 or v["z1"] != 1]
print("planos de menos de 0,5 s:", [(v["o"], v["n"]) for v in vid if v["n"] < F(0.48)])
print(f"{len(vid)} planos, media {dur.mean():.2f} s, mediana {np.median(dur):.2f} s, {100 * (dur < 1).mean():.0f} % < 1 s, máx {dur.max():.1f} s; {len(vid) / (L.total / FPS / 60):.1f} cortes/min")
print(f"{len(zs)} planos con escala, {sum(1 for v in vid if v.get('t'))} animados, {sum(1 for v in vid if v['z1'] >= min(1.55, Z_FUERTE))} fuertes, {nb} recursos; máx planos por tramo {max(len(t) for t in tramos)}; {len(tramos)} tramos; {len(rangos)} rangos de gráficos = {sum(b - a for a, b in rangos) / FPS:.0f} s")
# ---- frases fuertes que se quedan SIN golpe (casa-creadores, 2026-11-25: 9 de 14, y nada lo decía) ----
_fz = [e for e in esp if e["tipo"] == "fuerte"]; _sin = []
for i, e in enumerate(esp):
    if e["tipo"] != "fuerte": continue
    pl = [v for v in vid if v["o"] < e["f1"] and v["o"] + v["n"] > e["f0"]]; mios = [v for v in pl if v.get("esp") == i and not v["b"]]
    if any(v["z1"] >= 1 + (Z_FUERTE - 1) / 2 for v in mios): continue
    c = _CARAS.en(mios[0]["clip"], mios[0]["in"], mios[0]["n"]) if mios else None
    txt = " ".join(w["w"] for w in W if e["f0"] <= w["o0"] < e["f1"])[:38]
    por = ("la tapa un recurso" if any(v["b"] for v in pl) else "cae pegada a un corte") if not mios else "va en un tramo tranquilo" if any(map(quieto, mios)) else "no se le ve la cara" if not c else \
          "la cara ya llena el plano" if c["w"] * Z_FUERTE > 1.5 * 1150 / 3840 * AW else f"la cara se mueve o está en un borde: solo cabe ×{mios[0]['z1']:g}"
    _sin.append(f"  {_mm(e['f0'])} «{txt}»: {por}")
if _fz: print(f"frases fuertes: {len(_fz) - len(_sin)} de {len(_fz)} con golpe" + (". SIN GOLPE (elige otra frase, o dale el remate con un GOLPE o un VAIVÉN):\n" + "\n".join(_sin) if _sin else ""))
# ---- lo mismo con las REACCIONES: las puestas y las que no, con su porqué ----
_rs = []; _no = []
for k, (f, por) in enumerate(_reac, 1):
    pl = [v for v in vid if v.get("reac") == k]; n = sum(v["n"] for v in pl)
    if por is None and n < F(0.5): por = "la tapa un recurso"
    if por: _no.append(f"  {_mm(f)}: {por}")
    else: _rs.append(f"{_mm(pl[0]['o'])} ×{pl[0]['z1']:g} {n / FPS:.1f} s{' sin música' if pl[0].get('calla') else ''}")
if _reac: print(f"reacciones: {len(_rs)} de {len(_reac)} con golpe" + (f" ({' · '.join(_rs)})" if _rs else "") + (". SIN GOLPE:\n" + "\n".join(_no) if _no else ""))
_ab = {v["abre"]: v for v in vid if v.get("abre")}
if _abre:
    si = [f"{_mm(v['o'])} ×{v['z0']:.3g} → ×1 en {v['t'] / FPS:.1f} s" for v in _ab.values()]; no = [f"  {_mm(f)}: {por or 'la tapa un panel'}" for k, (f, por) in enumerate(_abre, 1) if k not in _ab]
    print(f"aperturas: {len(si)} de {len(_abre)}" + (f" ({' · '.join(si)})" if si else "") + (". SIN PONER:\n" + "\n".join(no) if no else ""))
if _dicen: print("réplicas en la cabeza, PROPUESTAS que aprueba el creador: " + " · ".join(f"{_mm(f)} «{x}» {n / FPS:.1f} s" for f, n, x in sorted(_dicen)))
for a, b in _tranq:      # los cortes que quedan son saltos a la misma escala, a la vista: si van muy seguidos, se mira en movimiento
    ve = sum(a < y["o"] < b and (x["clip"] != y["clip"] or abs(x["in"] + x["n"] * x["speed"] - y["in"]) > 1) for x, y in zip(vid, vid[1:]))
    print(f"tranquilo: {_mm(a)}–{_mm(b)}, {(b - a) / FPS:.1f} s a ×1,0; {ve} corte{'s' * (ve != 1)} a la vista" + (f", uno cada {(b - a) / FPS / ve:.1f} s" if ve else ""))
print("especiales:", [(e["tipo"], e["f0"], e["f1"]) for e in sorted(esp, key=lambda e: e["f0"]) if e["tipo"] in ("entra", "detalle", "fijo")])
_ent = RECURSO_PARTE == 1e9      # con el recurso entero (documental), uno de 5–10 s es lo normal: solo se dice el que pasa de 10
print(f"planos > 5 s{' (de recurso, > 10 s)' if _ent else ''} (¿falta un recurso o un corte de escala?):", [(round(v["o"] / FPS), round(v["n"] / FPS, 1), v["clip"], v["b"]) for v in vid if v["n"] > F(10 if _ent and v["b"] else 5)])
print("Antes de renderizar: timing_textos.py (cada texto frente a la voz y los cortes), hoja_recursos.py (mirar TODOS los recursos) y ver.py en los frames con texto o zoom.")
