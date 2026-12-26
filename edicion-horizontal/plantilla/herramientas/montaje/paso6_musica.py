"""Paso 6: música SOLO donde toca (Lucas, 2026-11-11: «no hace falta que la pongas en cada momento, solo cuando toque,
a veces poniendo planos»). Nada de cama continua: VENTANAS con entrada rápida y salida de 3 s, y silencio musical entre ellas.
Dónde toca: gancho + ráfaga + título + arranque; la entrada de cada sección (rótulo + ~10-14 s); secuencias de planos sin
voz; explicación con mapas; la frase emotiva; el cierre. Orientación: 30-40 % del vídeo, 14-17 dB bajo la voz.
En plan.py:
  PISTAS = {"alegre": ("archivo-de-su-recursos-musica.wav", BPM), ...}     de personal/<creador>/recursos/musica/
  VENTANAS = [("alegre", ancla_inicio, ancla_fin), ...]     anclas como en el resto del plan; "inicio" y "fin" valen
             (opcional 4.º elemento {"seco": True}: entra y sale sin fundido, en un corte — G005)
             (o {"db": 3}, para el clímax: esa ventana va 3 dB por encima de la voz; -3, por debajo. Bajo lo que se cuenta
             (piezas T), al nivel de siempre; bajo lo que se grita en un plano V, no baja: acábala antes de lo que deba entenderse)
  HUECOS_MUSICA = [(ancla_del_remate, segundos), ...]      la música se va en seco antes del remate y vuelve en el corte (G005)
  NIVELES = {...}                                            opcional: cambia los dB de abajo
  MUSICA_OBJETIVO = (-9, -12)                                opcional: a cuántos dB de la voz se quiere la música en este vídeo. Los niveles
             se corrigen solos hasta quedar ahí (G017), salvo con un BASE puesto a mano en NIVELES: ese no se toca, y el mensaje del
             final avisa si se aparta más de 2 dB y dice el que lo arregla
En los APARTES (paso3) la música se calla sola en seco y vuelve en seco al acabar. En una cara que calla (REACCIONES), solo si lleva {"musica": False}.
Ningún plano sin voz se queda sin música: si un respiro entre ventanas cae donde no se habla, la ventana de antes se
alarga sola («puente», lo imprime). Cada ventana arranca en un compás entero de su pista (se va avanzando por la canción); la que llega al final del vídeo
usa el final real de la canción, para que acabe con él. Sin PISTAS/VENTANAS no hace nada (vídeo sin música).
Salida: trabajo/musica.wav y trabajo/audio_final.wav (voz + efectos + música a -14 LUFS). Lanza antes paso5_audio.py."""
import json, os, subprocess
import numpy as np, soundfile as sf
from comun import CAPAS_JSON, F, FPS, MUSICA, TRABAJO, Linea, _cr, ajuste
import plan      # después de comun: es quien mete la carpeta del vídeo en el path
from paso5_audio import normalizar

SR = 48000
PISTAS, VENTANAS = getattr(plan, "PISTAS", {}), getattr(plan, "VENTANAS", [])
if not PISTAS or not VENTANAS: raise SystemExit("plan.py no define PISTAS y VENTANAS: el vídeo va sin música (audio_final.wav es el del paso 5).")
# dB sobre la pista normalizada a -14 LUFS: BASE bajo la voz; TRAILER antes de la marca "cuerpo"; TITULO de la marca "rafaga"
# (o "titulo") a "cuerpo"; SECCION durante el rótulo de capítulo; MAPA durante un mapa; SINVOZ en planos sin habla (V).
NV = {"BASE": -24.0, "TRAILER": -16.0, "TITULO": -6.0, "SECCION": -15.0, "MAPA": -19.0, "SINVOZ": -13.0, "CIERRE": -20.0, **ajuste("MUSICA_NIVELES", {}), **getattr(plan, "NIVELES", {})}
# Dónde pide cada estilo la música bajo la voz (MUSICA_OBJETIVO en su .py). Lucas pidió «~10 dB bajo la voz» en los retos y salían
# 16: el mensaje del final daba por bueno «de -14 a -17» en todos los estilos y nadie lo vio (2026-12-25).
OBJ = sorted(getattr(plan, "MUSICA_OBJETIVO", None) or ajuste("MUSICA_OBJETIVO", (-14, -17)), reverse=True)
ENT, SAL = F(0.48), F(3.0)      # fundidos de entrada y salida de cada ventana
L = Linea(); M, TOTAL, P = L.marcas, L.total, L.piezas
C = json.load(open(CAPAS_JSON, encoding="utf-8"))


def cargar(nombre, bpm):
    if not MUSICA: raise SystemExit("No hay creador en personal/: la música va en personal/<creador>/recursos/musica/ (o pon MUSICA = '...' en proyecto.py)")
    p = f"{MUSICA}/{nombre}"
    if not os.path.exists(p): raise SystemExit(f"Falta la pista {p} (la descarga el creador con su licencia; ver personal/<creador>/recursos/musica/CATALOGO.md)")
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", p, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(json.loads(r[r.rindex("{"):r.rindex("}") + 1])["input_i"])
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).reshape(-1, 2) * 10 ** ((-14 - lufs) / 20)
    # La canción entra por su primer compás con volumen normal: se salta el silencio y la intro floja (como mucho 16
    # compases). Una ventana que empieza en un plano sin voz con 2 s mudos de intro deja el hueco igual de mudo (1311).
    compas = int(240 / bpm * SR); nb = min(len(y) // compas, 64)
    rms = [20 * np.log10(np.sqrt(np.mean(y[i * compas:(i + 1) * compas] ** 2)) + 1e-9) for i in range(nb)]
    i0 = next((i for i, r in enumerate(rms) if r >= np.median(rms) - 6), 0) if nb else 0
    return {"y": y, "bpm": bpm, "pos": min(i0, 16) * compas}


def trozo(t, n, final=False):
    """n muestras de la pista desde su puntero (compás entero). Si la canción se acaba, vuelve al compás 8 con un cruce
    de medio segundo, también EN MITAD de una ventana (ventanas más largas que la canción: música en casi todo el vídeo).
    final: los últimos n, para que la canción acabe con el vídeo."""
    y, compas = t["y"], 240 / t["bpm"] * SR
    if final and len(y) >= n: return y[len(y) - n:].copy()
    x, ini, fin = SR // 2, int(round(8 * compas)), len(y) - int(4 * compas) - SR // 2
    if fin - ini < 8 * compas: ini = 0                                     # pista muy corta: se repite entera
    if t["pos"] + min(n, int(8 * compas)) > fin: t["pos"] = ini
    out = np.zeros((n, 2), np.float32); k = 0
    while k < n:
        m = min(n - k, fin - t["pos"]); seg = y[t["pos"]:t["pos"] + m].copy()
        if k: c = min(x, m); seg[:c] *= np.linspace(0, 1, c, dtype=np.float32)[:, None]
        out[k:k + m] += seg; k += m; t["pos"] += m
        if k < n:                                                           # se acabó en mitad de la ventana: cruce y vuelta al compás 8
            c = min(x, n - k); out[k:k + c] += y[t["pos"]:t["pos"] + c] * np.linspace(1, 0, c, dtype=np.float32)[:, None]; t["pos"] = ini
    t["pos"] = int(round(np.ceil(t["pos"] / (4 * compas)) * 4 * compas))
    return out


# ---- Nunca un plano sin voz y sin música (Lucas, 2026-11-14, 1311 v2: «sale caminando y no habla ni nada y no hay música;
# ponle música a eso»). Los respiros entre ventanas solo pueden caer donde se habla: si un hueco de más de HUECO_MAX s queda
# sin palabras y sin música audible (la cola del fundido no cuenta), la ventana que acaba justo antes se alarga hasta que
# vuelve la voz; si la siguiente empieza justo al acabar el hueco, es esa la que entra antes, con el plano sin voz. Lo que no tiene ventana antes, se avisa.
HUECO_MAX = ajuste("MUSICA_HUECO_MAX", 1.0)
W = []; PIDE = {}  # PIDE: ventanas con {"db": n}, nivel propio respecto a la voz (más abajo, NIVEL PROPIO)
SECAS = set()      # G005: ventanas con {"seco": True} entran y salen sin fundido (en un corte), como las referencias (12 de 15)
for v in VENTANAS:
    k, a0, a1 = v[:3]; op = v[3] if len(v) > 3 else {}
    f0, f1 = max(0, L.ancla(a0)), min(TOTAL, L.ancla(a1))
    if f1 - f0 < F(2): print(f"AVISO: ventana de {k} demasiado corta o al revés ({f0}-{f1}); se salta"); continue
    W.append([k, f0, f1])
    if op.get("seco"): SECAS.add(len(W) - 1)
    if op.get("db") is not None: PIDE[len(W) - 1] = float(op["db"])
voz = np.zeros(TOTAL + 1, bool)
for w in L.palabras:
    if "o0" in w: voz[max(0, int(w["o0"]) - F(0.25)):int(w["o1"]) + F(0.25)] = True
# Planos V con gente hablando entre sí (Windows, banco D360: 27 s de charla en el grupo contaban como «no se habla» y
# alargaban la música): sus palabras de la transcripción del bruto también son voz.
from comun import palabras as _pal_bruto
cuenta, directo = voz.copy(), []      # aparte, para el NIVEL PROPIO: lo que se cuenta (T) y lo que se dice en directo (V)
for p in P:
    if p.get("k") != "V" or not p.get("vol", 1): continue
    try: pb = _pal_bruto(p["clip"])
    except SystemExit: continue
    sp = p.get("speed", 1) or 1
    for w in pb:
        t0, t1 = w.get("t", 0) * FPS, w.get("fin", w.get("t", 0)) * FPS
        if t1 < p["in"] or t0 > p["in"] + p["n"] * sp: continue
        a_, b_ = p["o"] + int((max(t0, p["in"]) - p["in"]) / sp), p["o"] + int((min(t1, p["in"] + p["n"] * sp) - p["in"]) / sp)
        voz[max(0, a_ - F(0.25)):min(TOTAL, b_ + F(0.25)) + 1] = True; directo.append((a_, w.get("p", "").strip()))


# VACÍOS ANTES DEL GOLPE (estilos reto y vlog, Lucas 2026-11-24): hasta 4 s sin voz ni música justo antes de un golpe,
# pedidos en plan.py con VACIOS = [(ancla_del_golpe, segundos)]. No cuentan como hueco que rellenar y en ellos se quita la
# música en seco (vuelve en el golpe). Sin VACIOS no cambia nada.
VACIOS = []
for anc, seg_ in getattr(plan, "VACIOS", []):
    if seg_ > 4: print(f"AVISO: vacío de {seg_} s: el máximo es 4 s; se deja en 4"); seg_ = 4
    g_ = L.ancla(anc); VACIOS.append((max(0, g_ - F(seg_)), g_))
_V = json.load(open(f"{TRABAJO}/video.json")); APARTES = [(a["f0"], a["f1"]) for a in _V.get("apartes", [])]      # en un aparte también calla
# LA CARA QUE CALLA (REACCIONES con {"musica": False}; paso3 lo deja en el plano, «calla»): sin música justo de corte a corte, y varias caras seguidas son un solo
# silencio. En 10 caras mudas de 5 vídeos dinámicos (2026-12-26) no queda música debajo: 5 veces cae en el propio corte (0–2 fotogramas) y 6 vuelve en el de salida (±3).
# Con HUECOS_MUSICA no se clava: cuenta hacia atrás desde un remate y vuelve en el corte que haya después, como mucho a los 2 s.
CALLADAS = []
for v in (v for tr in _V["tramos"] for v in tr if v.get("calla")):
    if CALLADAS and CALLADAS[-1][1] == v["o"]: CALLADAS[-1] = (CALLADAS[-1][0], v["o"] + v["n"])
    else: CALLADAS.append((v["o"], v["o"] + v["n"]))
CALLADAS = [(a_, b_) for a_, b_ in CALLADAS if b_ - a_ >= F(0.5)]      # menos es que la tapa un recurso: paso3 ya dice que se queda sin golpe
permitido = np.zeros(TOTAL + 1, bool)
for a_, b_ in VACIOS + APARTES + CALLADAS: permitido[a_:b_] = True
# Un plano V con su sonido (vol ≥ 0,5: el grupo, el animal, el lugar) tampoco es un hueco: se oye a sí mismo. Lucas,
# estilo vlog: «huecos con el sonido del lugar». Windows, banco v4.30: tras una ventana seca avisaba en planos V con su diálogo.
for p in P:
    if p.get("k") == "V" and (p.get("vol", 1) or 0) >= 0.5: permitido[p["o"]:p["o"] + p["n"]] = True


def huecos():
    oye = permitido.copy()
    for _, f0, f1 in W: oye[f0:f1 if f1 >= TOTAL else max(f0, f1 - SAL // 2)] = True
    h, i = [], 0
    while i <= TOTAL:
        if voz[i] or oye[i]: i += 1; continue
        j = i
        while j <= TOTAL and not voz[j] and not oye[j]: j += 1
        if j - i >= F(HUECO_MAX): h.append((i, j))
        i = j
    return h


mmss = lambda f: f"{f / FPS // 60:.0f}:{f / FPS % 60:04.1f}"
for i, j in huecos():
    despues = [w for w in W if j - F(0.5) <= w[1] <= j + F(1.0)]
    if despues:          # la canción siguiente empieza justo al acabar el hueco: entra antes, con el plano sin voz
        w = min(despues, key=lambda w: w[1]); w[1] = max(0, i - F(0.2))
        print(f"puente: {w[0]} entra antes, en {mmss(w[1])} (de {mmss(i)} a {mmss(j)} no se habla y no había música)"); continue
    antes = [w for w in W if w[2] <= i + SAL]
    if not antes: print(f"AVISO: {mmss(i)}-{mmss(j)} sin voz ni música y sin ventana antes ni después: añade una en VENTANAS"); continue
    w = max(antes, key=lambda w: w[2])
    if W.index(w) in SECAS:       # una ventana seca acaba en SU corte: no se alarga (se perdería la salida en seco)
        print(f"AVISO: {mmss(i)}-{mmss(j)} sin voz ni música justo tras la ventana seca {w[0]}: no se alarga; pon otra ventana o un VACIO"); continue
    w[2] = min(TOTAL, max(w[2], j + SAL))      # suena entera hasta que vuelve la voz
    print(f"puente: {w[0]} alargada hasta {mmss(w[2])} (de {mmss(i)} a {mmss(j)} no se habla y no había música)")
for i, j in huecos(): print(f"AVISO: sigue sin voz ni música {mmss(i)}-{mmss(j)}")

N = TOTAL * SR // FPS; mus = np.zeros((N, 2), np.float32); cat = {}; cubierto = np.zeros(TOTAL + 1, bool); propias = []
for iw, (k, f0, f1) in enumerate(W):
    if k not in cat: cat[k] = cargar(*PISTAS[k])
    s0, s1 = f0 * SR // FPS, f1 * SR // FPS
    seg = trozo(cat[k], s1 - s0, final=(f1 == TOTAL)); n = len(seg)
    e, s = min(ENT * SR // FPS, n // 4), min(SAL * SR // FPS, n // 2)
    if iw in SECAS: e = s = min(SR // FPS, n // 4)          # seca: 1 fotograma de rampa, solo para que no chasque
    if f0 > 0: seg[:e] *= np.linspace(0, 1, e)[:, None] ** 2
    if f1 < TOTAL: seg[-s:] *= np.cos(np.linspace(0, np.pi / 2, s))[:, None] ** 2
    if iw in PIDE: propias.append((iw, s0, seg))      # se suma después, ya con su nivel
    else: mus[s0:s0 + n] += seg
    cubierto[f0:f1] = True
    print(f"{k:10} {f0 / FPS // 60:.0f}:{f0 / FPS % 60:04.1f} - {f1 / FPS // 60:.0f}:{f1 / FPS % 60:04.1f}  ({(f1 - f0) / FPS:.0f} s)")
print(f"música en el {100 * cubierto.mean():.0f} % del vídeo")

# niveles por tramos (dB), suavizados
cuerpo = M.get("cuerpo", 0)


def niveles():
    g = np.full(TOTAL + 1, NV["BASE"])
    g[:cuerpo] = NV["TRAILER"]
    if cuerpo and ("rafaga" in M or "titulo" in M): g[M.get("rafaga", M.get("titulo")):cuerpo] = NV["TITULO"]
    for p in P:
        if p["k"] == "V" and p["o"] >= cuerpo: g[p["o"]:p["o"] + p["n"]] = NV["SINVOZ"]
    i = cuerpo                 # y en cualquier rato de más de 1,5 s sin palabras (él andando, mirando), aunque sea plano suyo
    while i < TOTAL:
        if voz[i]: i += 1; continue
        j = i
        while j < TOTAL and not voz[j]: j += 1
        if j - i >= F(1.5): g[i:j] = np.maximum(g[i:j], NV["SINVOZ"])
        i = j
    for it in C["items"]:
        if it["t"] == "seccion":
            a, b = max(0, it["f0"] - F(0.2)), it["f0"] + F(2.8); g[a:b] = np.maximum(g[a:b], NV["SECCION"])
        if it["t"] == "mapa": g[it["f0"]:it["f1"]] = np.maximum(g[it["f0"]:it["f1"]], NV["MAPA"])
    if "cierre" in M: g[M["cierre"]:] = np.maximum(g[M["cierre"]:], NV["CIERRE"])
    k = np.hanning(21); return np.convolve(np.pad(g, 10, mode="edge"), k / k.sum(), "valid")


g = niveles(); db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); muestras = lambda m: np.repeat(m, SR // FPS)
# G017: LA MÚSICA SE AJUSTA SOLA A LA VOZ. Con un número fijo, a cuántos dB de la voz queda depende de lo alto que hable cada uno: el mismo −24 daba
# 13 dB con la voz de un creador y 21 con la de otro (2026-12-25), y la regla de Lucas pide 14–17. Se mide en el cuerpo, bajo lo que se cuenta (T),
# y si cae fuera del objetivo del estilo se corrige lo que falte hasta su centro. Al subir se mueve solo BASE (subirlos todos dejaba un gancho hablado
# a 5 dB de la voz) y ninguno se queda por debajo; al bajar, todos: la voz floja lo es en todo el vídeo. Lo que se pone a mano manda: los
# niveles de NIVELES (plan.py) no se mueven, y con BASE a mano, ahí o en el ajustes.py del creador, no se corrige nada.
# MUSICA_AJUSTA = False vuelve a los números fijos.
a_mano = set(getattr(plan, "NIVELES", {}))
if ajuste("MUSICA_AJUSTA", True) and "BASE" not in a_mano | set(_cr.get("MUSICA_NIVELES", {})):
    bajo = cubierto.copy(); bajo[:cuerpo] = False
    for iw in PIDE: bajo[W[iw][1]:W[iw][2]] = False      # las ventanas con nivel propio, aparte
    for a_, b_ in VACIOS + APARTES + CALLADAS: bajo[a_:b_] = False
    cuenta_t = np.zeros(TOTAL + 1, bool)
    for p in P:
        if p["k"] == "T": cuenta_t[p["o"]:p["o"] + p["n"]] = True
    sel = muestras((bajo & cuenta_t)[:TOTAL])[:N]
    if sel.sum() > 5 * SR:      # con menos no es una medida
        habla = db(sf.read(f"{TRABAJO}/mezcla.wav", dtype="float32")[0][:N][sel[:N]])
        queda = db(mus[sel] * muestras((10 ** (g[:TOTAL] / 20)).astype(np.float32))[:N][sel][:, None]) - habla
        if not OBJ[1] <= queda <= OBJ[0]:
            mueve = round(sum(OBJ) / 2 - queda, 1); antes = NV["BASE"]
            NV = {k_: v_ if k_ in a_mano else max(v_, antes + mueve) if mueve > 0 else v_ + mueve for k_, v_ in NV.items()}; g = niveles()
            print(f"música ajustada a la voz: con BASE {antes:g} quedaba a {queda:+.1f} dB de ella y aquí va de {OBJ[0]:g} a {OBJ[1]:g}; {'sube' if mueve > 0 else 'baja'} {abs(mueve):.1f} dB (BASE {NV['BASE']:.1f}). Para fijarla a mano, BASE en NIVELES")
# NIVEL PROPIO de una ventana: {"db": n}. En el clímax la música entra por encima de la voz tras un rato callada (5 vlogs de 3
# canales, medido el 2026-12-25: de +1,5 a +11 dB, y en uno sube 28 en ¼ s). Los niveles de arriba valen para todo el vídeo;
# este, solo para su ventana. Bajo lo que se cuenta (T) vuelve al de siempre en ¼ s, y no sube en pausas de menos de 1,5 s; lo que
# se grita en directo (V) no la baja (rh-avispas 13:28 y 13:41, no; con la voz en off de 13:31, 15 dB menos). Se miden la
# voz de alrededor y ESE trozo de canción (cada parte de una pista suena distinto). Sin "db" no cambia nada.
alta = np.zeros(TOTAL + 1, bool); medir = []; dichas = [(int(w["o0"]), int(w["o1"])) for w in L.palabras if "o0" in w and int(w["o1"]) > int(w["o0"])]
for iw, s0, seg in propias:
    (k, f0, f1), pide = W[iw], PIDE[iw]; sube, i, r_ = np.zeros(f1 - f0, bool), f0, F(0.25)
    while i < f1:
        j = i
        while j < f1 and cuenta[j] == cuenta[i]: j += 1
        if not cuenta[i] and j - i >= F(1.5): sube[i - f0:j - f0] = True
        i = j
    if not sube.any(): print(f"AVISO: {k} en {mmss(f0)} pide {pide:+g} dB, pero ahí no pasan 1,5 s sin voz: va al nivel de siempre"); mus[s0:s0 + len(seg)] += seg; continue
    rampa = np.convolve(np.pad(sube.astype(float), (r_ - 1, 0), mode="edge"), np.ones(r_) / r_, "valid")      # al abrir la ventana no hay rampa: entra ya arriba
    llena = rampa > 0.99      # donde se mide: sin las rampas ni los fundidos de la ventana
    if iw not in SECAS: llena[:ENT] = False
    if iw not in SECAS or f1 == TOTAL: llena[-SAL:] = False
    if not llena.any(): llena = sube
    cerca = [d for d in dichas if d[1] > f0 - F(30) and d[0] < f1 + F(30)]
    if sum(b - a for a, b in cerca) < F(5): cerca = dichas
    ref = db(np.concatenate([sf.read(f"{TRABAJO}/mezcla.wav", start=a * SR // FPS, stop=b * SR // FPS, dtype="float32")[0] for a, b in cerca])) if cerca else -18.0
    mas = rampa * (ref + pide - db(seg[muestras(llena)]) - g[f0:f1])      # dB que se suman a los de siempre
    mus[s0:s0 + len(seg)] += seg * (10 ** (np.interp(np.arange(len(seg)) / SR * FPS, np.arange(f1 - f0), mas) / 20))[:, None].astype(np.float32)
    alta[f0:f1] |= sube; medir.append((k, f0, f1, pide, ref, s0, llena, sube))
env = 10 ** (np.interp(np.arange(N) / SR * FPS, np.arange(len(g)), g) / 20)
env[-3 * SR:] *= np.linspace(1, 0, 3 * SR) ** 2
# G005: SILENCIO COMO REMATE (8 de 15 vlogs, 7 de 7 retos). En plan.py: HUECOS_MUSICA = [(ancla_del_remate, segundos), ...]
# La música se va EN SECO `segundos` antes del remate (0,7–6 s) y vuelve de golpe en el primer corte tras el remate
# (como mucho 2 s después: banco de pruebas, un corte 3,8 s tarde dejaba 5,8 s de silencio).
# Va después del suavizado, con 1 fotograma de rampa (sin chasquido). Sin HUECOS_MUSICA no cambia nada.
_cortes = sorted({v["o"] for tr in _V["tramos"] for v in tr} | {TOTAL})
for a, b in VACIOS + APARTES + CALLADAS:
    if (a, b) in CALLADAS and not cubierto[a:b].any(): print(f"cara que calla {mmss(a)}–{mmss(b)}: ahí no sonaba música, no hay nada que callar"); continue
    sa, sb, ram = a * SR // FPS, b * SR // FPS, SR // FPS
    env[sa:sb] = 0; env[max(0, sa - ram):sa] *= np.linspace(1, 0, sa - max(0, sa - ram)); env[sb:sb + ram] *= np.linspace(0, 1, len(env[sb:sb + ram]))
    print(f"{'sin música en el aparte' if (a, b) in APARTES else 'sin música en la cara que calla' if (a, b) in CALLADAS else 'vacío antes del golpe'} {mmss(a)}–{mmss(b)}")
    cola = next((f1 - b for _, f0, f1 in W if (a, b) not in VACIOS and f0 < b < f1 < TOTAL), SAL)
    if cola < SAL and ((a, b) in APARTES or cola >= F(1)): print(f"AVISO: tras {'el aparte' if (a, b) in APARTES else 'la cara que calla'} de {mmss(a)} la música solo vuelve {cola / FPS:.1f} s y ya apagándose: acaba esa ventana donde empieza {'el aparte' if (a, b) in APARTES else 'la cara, o alárgala'}")
for anc, seg_ in getattr(plan, "HUECOS_MUSICA", []):
    r = L.ancla(anc); a = max(0, r - F(seg_)); b = min(next((c for c in _cortes if c > r), TOTAL), r + F(2.0))   # vuelve en el corte, como mucho 2 s tras el remate
    sa, sb, ram = a * SR // FPS, b * SR // FPS, SR // FPS
    env[sa:sb] = 0; env[max(0, sa - ram):sa] *= np.linspace(1, 0, sa - max(0, sa - ram))
    env[sb:sb + ram] *= np.linspace(0, 1, len(env[sb:sb + ram]))
    print(f"hueco de música {mmss(a)}–{mmss(b)} (remate en {mmss(r)}, vuelve en el corte)")
if CALLADAS:      # pegada a otro silencio o al borde de su ventana no deja un resto de música de menos de 1 s, que suena a fallo: se calla también
    suena = cubierto[:TOTAL] & (env[(2 * np.arange(TOTAL) + 1) * SR // FPS // 2] > 0); largas = set()
    for a, b in CALLADAS:
        if not cubierto[a:b].any(): continue
        sa, sb = a * SR // FPS, b * SR // FPS; sitio = db(sf.read(f"{TRABAJO}/mezcla.wav", start=sa, stop=sb, dtype="float32")[0]); baja = 10 * np.log10(1 + 10 ** ((db(mus[sa:sb]) + g[a:b].mean() - sitio) / 10))      # con gente gritando, la música ya no se oía (casa-creadores 16:14: 0,2 dB)
        print(f"{'AVISO: ' if baja < 1 else ''}cara que calla {mmss(a)}: sin la música se oye {baja:.1f} dB menos" + ("; no se nota (la tapan las voces y el sitio, o ya se apagaba): elige otra cara o quítale el \"musica\": False" if baja < 1 else ""))
        x, y = a, b
        while x > 0 and suena[x - 1]: x -= 1
        while y < TOTAL and suena[y]: y += 1
        for i, j in ((x, a), (b, y)):
            if 0 < j - i < F(1): env[i * SR // FPS:j * SR // FPS] = 0; suena[i:j] = False; print(f"junto a la cara que calla quedaban {(j - i) / FPS:.1f} s de música sueltos, {mmss(i)}–{mmss(j)}: fuera también")
        nada = ~voz[:TOTAL] & ~suena & cubierto[:TOTAL]; x = y = next((f for f in range(a, b) if nada[f]), a)      # lo que dura de verdad: sin voz y sin música, con lo que tenga pegado
        while x > 0 and nada[x - 1]: x -= 1
        while y < TOTAL and nada[y]: y += 1
        if y - x > F(1.5): largas.add((x, y))
    for x, y in sorted(largas): print(f"AVISO: {mmss(x)}–{mmss(y)}, {(y - x) / FPS:.1f} s sin voz ni música por la cara que calla: pasado 1,5 s parece un fallo; acórtala, salvo que el silencio sea el chiste")
mus *= env[:, None].astype(np.float32); sf.write(f"{TRABAJO}/musica.wav", mus, SR, subtype="FLOAT" if medir else None)

subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{TRABAJO}/mezcla.wav", "-i", f"{TRABAJO}/musica.wav", "-filter_complex", "[0:a][1:a]amix=inputs=2:normalize=0[m]", "-map", "[m]",
                *(["-c:a", "pcm_f32le"] if medir else []), f"{TRABAJO}/mezcla_musica.wav"], check=True)      # con nivel propio, en coma flotante: los picos de la suma los frena normalizar, no se recortan aquí
if os.path.exists(f"{TRABAJO}/audio_final.wav"): os.replace(f"{TRABAJO}/audio_final.wav", f"{TRABAJO}/audio_final_sin_musica.wav")
m = normalizar(f"{TRABAJO}/mezcla_musica.wav", f"{TRABAJO}/audio_final.wav")
# comprobación: nivel de la música respecto a la voz donde suenan a la vez
for k, f0, f1, pide, ref, s0, llena, sube in medir:
    x = mus[s0:s0 + len(llena) * SR // FPS][muestras(llena)]; x = x[x.any(1)]; tapa = " ".join(p for a, p in directo if f0 <= a < f1 and sube[a - f0])      # x, sin lo que calla un aparte o un hueco
    print(f"{k} en {mmss(f0)}, nivel propio: pide {pide:+g} dB y queda a {db(x) - ref:+.1f} dB de la voz" + (f" en {sube.sum() / FPS:.1f} de sus {(f1 - f0) / FPS:.1f} s (en el resto se cuenta algo: nivel de siempre)" if not sube.all() else "") + (f". Debajo queda, del directo: «{tapa[:160]}»" if tapa and pide > -10 else ""))
v, _ = sf.read(f"{TRABAJO}/mezcla.wav", dtype="float32")
voz = np.zeros(TOTAL + 1, bool)
for p in P:
    if p["k"] == "T": voz[p["o"]:p["o"] + p["n"]] = True
voz[:cuerpo] = False; voz &= ~alta      # el gancho, el título y las ventanas con nivel propio van más altos a propósito
sel = np.repeat((voz & cubierto)[:TOTAL], SR // FPS)[:N]
if sel.sum() > SR:
    queda = db(mus[sel]) - db(v[:N][sel])
    print(f"en el cuerpo, donde suenan a la vez: voz {db(v[:N][sel]):.1f} dB RMS, música {queda:+.1f} dB respecto a la voz (objetivo: de {OBJ[0]:g} a {OBJ[1]:g})")
    if not OBJ[1] - 2 <= queda <= OBJ[0] + 2:
        print(f"AVISO: la música queda {'baja' if queda < OBJ[1] else 'alta'}: a {queda:+.1f} dB de la voz, y aquí va de {OBJ[0]:g} a {OBJ[1]:g}. Pon \"BASE\": {NV['BASE'] + sum(OBJ) / 2 - queda:.1f} en NIVELES de plan.py (ahora, {NV['BASE']:g}) y repite este paso")
print("audio_final.wav listo (con música); el de sin música queda en audio_final_sin_musica.wav; entrada", m["input_i"], "LUFS")
