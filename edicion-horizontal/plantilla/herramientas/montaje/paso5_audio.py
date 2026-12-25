"""Paso 5: audio final SIN música = voz montada + efectos de sonido puntuales, filtrado suave y -14 LUFS.
Efectos: SOLO pegados a gráficos (título, capítulo, rótulo, mapa, cifra…), nunca en cada corte («a veces»).
El mapa tipo -> (sonido, ganancia) se puede cambiar o vaciar en plan.py con SFX = {...}; los sonidos están en
estudio/public/sonidos/. Y lo que se ve: el sonido propio de los recursos de SUENA (plan.py). Salida: trabajo/mezcla.wav (sin normalizar, para el paso 6) y trabajo/audio_final.wav."""
import json, os, subprocess
import numpy as np, soundfile as sf
from comun import CAPAS_JSON, ESTUDIO, F, FPS, TRABAJO, ajuste
import plan      # después de comun: es quien mete la carpeta del vídeo en el path

SR = 48000; SND = f"{ESTUDIO}/public/sonidos"
# G003 (2026-11-24, estudio de 22 referencias): suena la CONSECUENCIA, no la entrada. Etiquetas (trk), cifras (dato) y
# golpes de zoom entran mudos; el sonido va con "snd" en el instante del cambio (casilla, logro, plaza). Excepción: el
# DINERO suena siempre (7 de 7 refs que rotulan precios): cualquier texto con €, $, «euros», «dólares»… lleva "dinero" (caja registradora; la larga, para un total, con "snd").
# Rollback por creador: deshacer_cambio.py <creador> G003.
SFX = {"titulo": ("impact-bass-1", 0.30), "seccion": ("whoosh-short", 0.22), "trk": None, "mapa": ("click-soft", 0.30),
       "suscribe": ("pop", 0.25), "dato": None, "golpe": None, "dinero": ("caja-registradora", 0.18),
       # Kit de intros y piezas de juego (solo existen si el plan las pide). Suena el CAMBIO, como en las referencias:
       # tecleo mientras se escribe el lema (Survivor Race, Alessio), obturador en el destello de la cartela de día
       # (Alessio), ding cuando la cifra llega (Nil: «un ding para todo dato»), soplido en el destello (byCaLiTos: flash +
       # whoosh 19 de 19), ding al marcar una casilla (Jesse James West), tono de error al perder una vida (JJW), impacto
       # en la X (MrBeast) y clic cuando el marcador cambia. Lucas, banco 2026-11-24: «¿no van con efectos de sonido?».
       # Ganancias igualadas por sonoridad con los de siempre (ping a 0,22 ≈ −38 LUFS en la mezcla); sonidos de CREDITOS.md.
       "maquina": ("maquina-escribir", 0.15), "cartela_dia": ("camara-foto-1", 0.3), "contador": ("ding", 0.05),
       "destello": ("whoosh-short", 0.14), "lista": ("ding", 0.06), "vidas": ("golpe-videojuego", 0.07),
       "eliminado": ("impact-bass-2", 0.15), "marcador": ("click", 0.25),
       # Aparte (APARTES): el golpe cae en el fotograma en que se va el color. impact-bass-1 pega en el primer fotograma (el 2 tarda 10) y a 0,1 queda
       # como en las refs, de 4 a 14 dB bajo la voz (medido en 9 golpes de 4 vlogs, 2026-12-25); a 0,25 sonaba más que ella.
       "aparte": ("impact-bass-1", 0.1),
       "boton": ("click", 0.3)}      # un clic en cada pulsación del botón de suscribirse ("clics" de su .json); None = mudo
SFX = {**SFX, **ajuste("SFX", {})}                 # personal/<creador>/ajustes.py: cambia o quita (None) el de un tipo
SFX = {k: v for k, v in {"boton": SFX["boton"], "aparte": SFX["aparte"], **getattr(plan, "SFX", SFX)}.items() if v}   # plan.py del vídeo: sustituye el mapa entero, menos el clic del botón y el golpe del aparte (se quitan con None)
LUFS = ajuste("LUFS", -14)
VOZ = "highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=160:makeup=2"      # la voz en la mezcla: paso alto 80 Hz + compresión suave
SUENA_DB = ajuste("SUENA_DB", (-12, -9))      # recursos de SUENA sin dB en el plan: respecto a la voz, con ella encima y si nadie habla
import re
DINERO = re.compile(r"[€$£¥]|\b(euros?|d[oó]lares?|dollars?|pesos?|d[ií]rhams?|libras?)\b", re.I)


def normalizar(entrada, salida):
    """-14 LUFS integrados (o el LUFS de personal/<creador>/ajustes.py), pico real -1,5 dB, en dos pasadas (medir y aplicar lineal)."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", entrada, "-af", f"loudnorm=I={LUFS}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", entrada, "-af",
                    f"loudnorm=I={LUFS}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true",
                    "-ar", str(SR), salida], check=True)
    return m


def lo_que_se_ve(fx, y):
    """SUENA de plan.py: cada recurso pedido suena con el audio de SU clip, desde el mismo segundo que la imagen y de corte a corte
    (2 f de fundido), a los dB que se pidan por debajo de la voz de alrededor. paso3 lo deja en el plano («suena»). La voz no se toca.
    No se pone, y se avisa, lo que ensucia: sin pista, casi mudo, con alguien hablando o si ya suena por ser la toma de la voz. Si
    alguien habla lo dicen la transcripción y un detector de voz: la transcripción sola se salta a la gente del fondo.
    Por qué: en 8 de 13 documentales (6 canales) se oye lo que se ve, y nuestro recurso sobre la voz salía mudo (2026-12-24)."""
    from comun import SINCRO, Linea, bruto, palabras, video
    from faster_whisper.vad import VadOptions, get_speech_timestamps
    from scipy.signal import resample_poly
    seg = []
    for v in video():
        if "suena" not in v: continue
        u = seg[-1] if seg else None
        if u and (u["clip"], u["o"] + u["n"], u["in"] + u["n"]) == (v["clip"], v["o"], v["in"]): u["n"] += v["n"]      # corte de escala: sigue siendo el mismo plano
        else: seg.append(dict(v))
    if not seg:
        if getattr(plan, "SUENA", []): print("AVISO SUENA: no hay ningún recurso marcado en trabajo/video.json: lanza antes paso3_plan.py")
        return
    L = Linea(); db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); R = 16000; dichas = [(w["o0"], w["o1"]) for w in L.palabras if "o0" in w]
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f"{TRABAJO}/voz_fx_pre.wav", "-af", VOZ, "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    voz = np.frombuffer(raw, np.float32).reshape(-1, y.shape[1])      # como queda en la mezcla: contra eso se mide
    def dicho(a, b): return [(max(p, a), min(q, b)) for p, q in dichas if min(q, b) - max(p, a) > 0]
    for s in seg:
        c, f0, n, t, (pide, vale) = s["clip"], s["o"], s["n"], s["in"] / FPS, s["suena"]; donde = f"{int(f0 / FPS // 60)}:{f0 / FPS % 60:04.1f} {c} ({t:.1f} s)"
        p = next((p for p in L.piezas if p["o"] <= f0 < p["o"] + p["n"]), None); par = SINCRO.get(c)
        off = None if not p or p["speed"] != 1 or not p["vol"] else 0 if p["clip"] == c else par[1] * FPS if par and par[0] == p["clip"] else None
        if off is not None and abs(p["in"] + f0 - p["o"] + off - s["in"]) < 0.5 * FPS: print(f"AVISO SUENA: {donde}: es la misma toma que la voz y ya se oye; no se pone otra vez"); continue
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.4f}", "-t", f"{n / FPS:.4f}", "-i", bruto(c), "-map", "0:a:0", "-af", "highpass=f=80", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2)[:n * SR // FPS].copy(); w = int(0.4 * SR)
        if not len(x): print(f"AVISO SUENA: {donde}: el clip no tiene pista de sonido ahí; sale mudo"); continue
        if db(x) < -50: print(f"AVISO SUENA: {donde}: ese trozo está casi mudo ({db(x):.0f} dB); subirlo solo sacaría soplido: no se pone"); continue
        try: dice = " ".join(q["p"].strip() for q in palabras(c) if min(q["fin"], t + n / FPS) - max(q["t"], t) > 0.1)
        except SystemExit: dice = ""      # sin transcribir: queda el detector
        oye = sum(q["end"] - q["start"] for q in get_speech_timestamps(resample_poly(x.mean(1), 1, 3).astype(np.float32), VadOptions(min_speech_duration_ms=250, speech_pad_ms=0))) / 16000
        if (dice or oye >= 0.3) and not vale: print(f"AVISO SUENA: {donde}: ahí habla alguien ({f'«{dice[:60]}»' if dice else f'{oye:.1f} s según el detector de voz'}): no se pone. Otro trozo u otro clip; si lo ha escuchado una persona y vale, (ancla, dB, \"por qué\")"); continue
        nivel = max(db(x), max(db(x[i:i + w]) for i in range(0, max(1, len(x) - w), w // 4)) - 6)      # un golpe suelto no pasa de 6 dB por encima de lo pedido
        habla = sum(b - a for a, b in dicho(f0, f0 + n)) >= F(0.3); pide = SUENA_DB[0 if habla else 1] if pide is None else pide
        cerca = next((d for d in (dicho(f0 - m, f0 + n + m) for m in (0, F(5), F(20))) if sum(b - a for a, b in d) >= F(1)), dichas)
        g = (db(np.concatenate([voz[int(a * R / FPS):int(b * R / FPS)] for a, b in cerca])) if cerca else -18) + pide - nivel; real = pide + db(x) - nivel
        k = min(2 * SR // FPS, len(x) // 4); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
        o = f0 * SR // FPS; x = x[:len(fx) - o]; fx[o:o + len(x)] += x * 10 ** (g / 20)
        print(f"suena {donde}, {n / FPS:.1f} s, a {real:.0f} dB de la voz ({'con voz encima' if habla else 'sin voz'}{f'; pedidos {pide:.0f}, pero lleva un golpe fuerte' if real < pide - 1.5 else ''}); el clip, {g:+.0f} dB" + (f". Escuchado: {vale}" if vale else ""))


if __name__ == "__main__":
    C = json.load(open(CAPAS_JSON, encoding="utf-8"))
    y, _ = sf.read(f"{TRABAJO}/voz.wav", dtype="float32")
    # ---- voz disfrazada: lo que dice alguien que no quiere que se le reconozca (quien graba, un tercero) ----
    # plan.py: VOZ_DISFRAZ = [(clip, "frase literal", n), …] -> de la primera a la última palabra de esa frase, tono arriba
    # sin cambiar la duración (voz de pitufo). Cuánto: VOZ_DISFRAZ_TONO en personal/<creador>/ajustes.py (1,45 ≈ +6 semitonos).
    # Lucas, 2026-11-14 (prueba-3): «cuando habla el cámara (señor misterio) […] distorsiona un poco la voz para que no se le
    # reconozca, puede ser como una voz de pitufo».
    disfraz = getattr(plan, "VOZ_DISFRAZ", [])
    if disfraz:
        # La frase se busca en lo que SUENA (voz.json, voces.buscar_oido): así vale también lo que dice quien graba entre
        # las palabras de una pieza aunque no esté en el texto del EDL, y los bordes son los del audio (en prueba-3 la
        # línea alineada ponía «¿Qué ha pasado?» 2,6 s antes de donde sonaba). Si ahí no está, se usa la línea del EDL.
        from comun import Linea, buscar
        from voces import buscar_oido, candidatas
        Lv, tono = Linea(), float(ajuste("VOZ_DISFRAZ_TONO", 1.45)); xf = int(0.02 * SR); hechas = []
        for a in disfraz:
            try: i, j = buscar(Lv.palabras, *a); lin = (Lv.palabras[i]["o0"] / FPS, Lv.palabras[j]["o1"] / FPS)
            except (Exception, SystemExit): lin = None          # no está en el texto del EDL (lo dice quien graba entre palabras)
            r = buscar_oido(a[1], a[2], lin[0] if lin else None)
            if not r and not lin: raise SystemExit(f"VOZ_DISFRAZ: «{a[1]}» no se oye en voz.json ni está en el EDL")
            s0, s1 = r or lin
            if r and lin and min(r[1], lin[1] + 0.3) > max(r[0], lin[0] - 0.3):    # las dos: lo que suena, sin pasarse de la línea
                s0, s1 = max(r[0], lin[0] - 0.3), min(r[1], lin[1] + 0.3)
            hechas.append((s0, s1))
            a0 = max(0, int(s0 * SR) - int(0.08 * SR)); a1 = min(len(y), int(s1 * SR) + int(0.12 * SR))
            seg = np.ascontiguousarray(y[a0:a1], dtype=np.float32).reshape(a1 - a0, -1)
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", str(seg.shape[1]), "-i", "-", "-af",
                                  f"asetrate={int(SR * tono)},aresample={SR},atempo={1 / tono:.5f}", "-f", "f32le", "-"], input=seg.tobytes(), capture_output=True, check=True).stdout
            pr = np.frombuffer(raw, np.float32).reshape(-1, seg.shape[1])[:len(seg)]
            pr = np.vstack([pr, np.zeros((len(seg) - len(pr), seg.shape[1]), np.float32)])
            w = np.ones(len(seg), np.float32); w[:xf] = np.linspace(0, 1, xf); w[-xf:] = np.linspace(1, 0, xf)
            y[a0:a1] = (seg * (1 - w[:, None]) + pr * w[:, None]).reshape(y[a0:a1].shape)
            # lo que suena ahí según voz.json: así se ve al momento si se ha disfrazado la aparición equivocada (en
            # vaciamos-estanque, ("IMG_2053", "un mes", 0) era el «un mes» del creador; el de fondo era n=1)
            oido = " ".join(f["texto"].strip() for f in json.load(open(f"{TRABAJO}/voz.json", encoding="utf-8"))["frases"]
                            if f["hasta"] > a0 / SR and f["desde"] < a1 / SR) if os.path.exists(f"{TRABAJO}/voz.json") else "?"
            print(f"voz disfrazada {a0 / SR:.2f}-{a1 / SR:.2f} s: «{a[1]}»  — lo que suena ahí: «{oido}» (¿es de la otra persona?)")
        # ¿queda alguna frase con pinta de ser de la otra persona sin disfrazar? (voces.py; Lucas, prueba-3 v2: «se te han
        # escapado bastantes partes en las que habla el cámara»)
        for t0, t1, txt, p, db in candidatas()[0]:
            if not any(min(t1, b) - max(t0, a) > 0.3 * (t1 - t0) for a, b in hechas):
                print(f"AVISO VOZ: {int(t0 // 60)}:{t0 % 60:05.2f} «{txt}» suena a la otra persona ({p:.0f} Hz, {db:.0f} dB) y no está en VOZ_DISFRAZ")
    # ---- fails (FALLOS en plan.py; paso3 deja los tramos en trabajo/fallos.json): la voz algo saturada, como una radio
    # rota, mientras la imagen va en blanco y negro. Lucas, 2026-11-17: «poner en blanco y negro y saturar un poco la voz
    # porque es un fail». Entra y sale con un fundido corto, para que no haya clic.
    fallos = json.load(open(f"{TRABAJO}/fallos.json")) if os.path.exists(f"{TRABAJO}/fallos.json") else []
    for f0, f1 in fallos:
        a0, a1 = f0 * SR // FPS, min(len(y), f1 * SR // FPS); seg = np.ascontiguousarray(y[a0:a1], dtype=np.float32).reshape(a1 - a0, -1)
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", str(seg.shape[1]), "-i", "-", "-af",
                              "highpass=f=350,lowpass=f=3800,volume=14dB,asoftclip=type=tanh,volume=-9dB", "-f", "f32le", "-"], input=seg.tobytes(), capture_output=True, check=True).stdout
        pr = np.frombuffer(raw, np.float32).reshape(-1, seg.shape[1])[:len(seg)]; pr = np.vstack([pr, np.zeros((len(seg) - len(pr), seg.shape[1]), np.float32)])
        xf = min(int(0.03 * SR), len(seg) // 4); w = np.ones(len(seg), np.float32); w[:xf] = np.linspace(0, 1, xf); w[-xf:] = np.linspace(1, 0, xf)
        y[a0:a1] = (seg * (1 - w[:, None]) + pr * w[:, None]).reshape(y[a0:a1].shape); print(f"fail: voz saturada {f0 / FPS:.1f}-{f1 / FPS:.1f} s")
    # ---- pitidos (PITIDOS en plan.py): cada palabrota tapada con un pitido de 1 kHz, del principio al final de la palabra
    # según la alineación forzada (linea.json), con 15 ms de fundido para que no haya clic. Formato: (clip, "palabra o frase
    # literal", n) como cualquier ancla de frase (n = 0 la primera vez que suena en el montaje, -1 la última, 1 la segunda…).
    # Va DESPUÉS de VOZ_DISFRAZ y de los fails: si una palabra está en los dos, manda el pitido. Lista de las que suenan:
    # palabrotas.py. Reino Selva, 2026-11-19 (vaciamos-estanque): «pita también los hostia y cojones y demás palabrotas».
    pitidos = getattr(plan, "PITIDOS", [])
    if pitidos:
        from comun import Linea, buscar
        from voces import buscar_oido
        Lp = Linea()
        for a in pitidos:
            try:
                i, j = buscar(Lp.palabras, *a); s0, s1 = Lp.palabras[i]["o0"] / FPS - 0.03, Lp.palabras[j]["o1"] / FPS + 0.04
            except (Exception, SystemExit):          # no está en el texto del EDL: la dice quien graba entre palabras (en voz.json)
                r = buscar_oido(a[1], a[2])
                if not r: raise SystemExit(f"PITIDOS: «{a[1]}» no está en el EDL ni se oye en voz.json")
                s0, s1 = r[0] - 0.03, r[1] + 0.04
            a0, a1 = max(0, int(s0 * SR)), min(len(y), int(s1 * SR)); n_ = a1 - a0; xf = min(int(0.015 * SR), n_ // 3)
            seg = y[a0:a1].reshape(n_, -1); rms = float(np.sqrt(np.mean(seg ** 2))) or 0.05
            tono = (np.sin(2 * np.pi * 1000 * np.arange(n_) / SR) * min(0.35, rms * 1.6)).astype(np.float32)
            w = np.ones(n_, np.float32); w[:xf] = np.linspace(0, 1, xf); w[n_ - xf:] = np.linspace(1, 0, xf)
            y[a0:a1] = (seg * (1 - w[:, None]) + tono[:, None] * w[:, None]).reshape(y[a0:a1].shape)
            print(f"pitido {s0:.2f}-{s1:.2f} s: «{a[1]}»")
    cache = {}
    def snd(n, vel=1.0):      # vel: el clip al que acompaña va a esa velocidad (un botón acelerado para que quepa); el tono no cambia
        if (n, vel) not in cache:
            ruta = f"{ESTUDIO}/public/{n}" if "/" in n else f"{SND}/{n}.mp3"      # con barra: archivo propio dentro de estudio/public/
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", ruta, *(["-af", f"atempo={vel:.4f}"] if abs(vel - 1) > 0.001 else []), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.float32).reshape(-1, 2)
            # sin el silencio del principio: el sonido empieza EN su fotograma (banco 2026-11-24: ping, error y tecleo
            # traían 0,3–0,6 s mudos y caían tarde). Umbral −45 dBFS y 5 ms de margen.
            # −45 dBFS o N dB bajo su pico. Tecleo/clic/ding: 20 dB (el tecleo traía un roce de −46 a −40 dB antes de la 1.ª tecla
            # a −19: con 30 dB la tecla caía 3–4 f tarde; Windows, banco v4.30). Whoosh y demás: 30 dB (su subida es parte del efecto).
            amp = np.abs(x).max(1); db = 20 if any(k in n for k in ("maquina", "click", "ding", "camara", "caja")) else 30
            umbral = max(10 ** (-45 / 20), amp.max() * 10 ** (-db / 20))
            on = np.where(amp > umbral)[0]
            if amp.max(initial=0) < 0.001: mudos.add(n); print(f"AVISO: el sonido {n} está MUDO (pico por debajo de −60 dB): no se oirá nada; elige otro (estudio/public/sonidos/)")
            cache[(n, vel)] = x[max(0, on[0] - SR // 200):] if len(on) else x
        return cache[(n, vel)]
    fx = np.zeros_like(y); n = 0; mudos = set()      # mudos: archivos sin sonido; no cuentan como efecto

    def momentos(it):
        """Fotogramas (desde la entrada de la pieza) en que suena: el CAMBIO de cada pieza de juego, o la entrada."""
        if "snd_en" in it: return [int(it["snd_en"])]
        t = it["t"]
        if t == "lista": return sorted(int(x) for x in (it.get("marca") or {}).values())
        if t == "vidas": return [int(it["pierde_en"])] if it.get("pierde_en") is not None else []
        if t == "boton": return [round(c / it["caja"]["fps"] / float(it.get("vel", 1)) * FPS) for c in it["caja"].get("clics", [])]
        if t == "contador": return [int(it.get("dur_f", 28))]
        if it.get("valores"): return [k for (_, a), (k, b) in zip(it["valores"], it["valores"][1:]) if abs(b - a) > 1 and not any(x <= k < y for x, y in it.get("oculto", []))]      # el contador que salta: solo donde se SALTA números; de uno en uno sería un metrónomo
        if t == "marcador": return [0] if it.get("desde") is not None and it.get("desde") != it.get("hasta") else []
        return [0]

    for it in C["items"]:
        if it["t"] == "titulo" and not it.get("snd") and "titulo" not in SFX and not getattr(plan, "PISTAS", []):      # casa-creadores v1: 4 s sin voz, sin música y sin efecto
            print(f"AVISO SILENCIO: el título de {it['f0'] / FPS:.1f} s no lleva ni música (PISTAS) ni efecto (el estilo lo deja mudo): pon música o \"snd\": [\"impact-bass-1\", 0.3] en TITULO")
        for nombre, g, en, *dur in it.get("sons", []):     # estilo motion: varios sonidos por pieza [archivo, ganancia, fotograma desde su entrada (puede ser < 0), duración en f]
            s0 = snd(nombre) * g
            if dur:      # tecleo: se repite lo que dura escribir y se apaga en 20 ms
                L_ = int(dur[0]) * SR // FPS; s0 = np.tile(s0, (L_ // max(len(s0), 1) + 1, 1))[:L_].copy(); k = min(len(s0), SR // 50); s0[-k:] *= np.linspace(1, 0, k)[:, None]
            o = max(0, (it["f0"] + int(en)) * SR // FPS)
            if o < len(fx): s = s0[:len(fx) - o]; fx[o:o + len(s)] += s; n += nombre not in mudos
        if not it.get("snd") and it["t"] not in SFX and "dinero" in SFX and DINERO.search(str(it.get("txt", "")) + " " + str(it.get("sub", ""))):
            it = {**it, "snd": SFX["dinero"]}
        if it.get("snd") or it["t"] in SFX:      # "snd_en": fotogramas desde la entrada (el CAMBIO: casilla, vida, X); "snd": [archivo, ganancia, velocidad?] en el item (botones, gráficos propios) manda sobre el mapa por tipo
            nombre, g, *v = it.get("snd") or SFX[it["t"]]; g *= 0.5 if it.get("valores") and not it.get("snd") else 1      # el contador que salta, flojo: en las refs va mudo
            base = snd(nombre, float(v[0]) if v else 1.0) * g
            if it["t"] == "maquina" and not it.get("snd"):      # el tecleo dura lo que se tarda en escribir el lema
                L_ = int(np.ceil(len(str(it.get("txt", ""))) / float(it.get("cps", 1)))) * SR // FPS
                s0 = np.tile(base, (L_ // max(len(base), 1) + 1, 1))[:L_].copy(); k = min(len(s0), SR // 50); s0[-k:] *= np.linspace(1, 0, k)[:, None]
            else: s0 = base
            for m_ in momentos(it):
                o = (it["f0"] + m_) * SR // FPS
                if o >= len(fx): continue
                s = s0[:len(fx) - o]; fx[o:o + len(s)] += s; n += nombre not in mudos
    for a in json.load(open(f"{TRABAJO}/video.json")).get("apartes", []):      # el golpe del aparte (paso3) se apaga con él: los graves de la librería son un zumbido de 2 s
        s = a.get("snd", SFX.get("aparte")); o, D = a["f0"] * SR // FPS, (a["f1"] - a["f0"]) * SR // FPS
        if s: s0 = snd(s[0])[:D] * s[1]; fx[o:o + len(s0)] += s0 * (1 - np.arange(len(s0)) / D)[:, None] ** 2; n += s[0] not in mudos
    sf.write(f"{TRABAJO}/voz_fx_pre.wav", y, SR); lo_que_se_ve(fx, y); sf.write(f"{TRABAJO}/fx.wav", fx, SR)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{TRABAJO}/voz_fx_pre.wav", "-i", f"{TRABAJO}/fx.wav", "-filter_complex",
                    f"[0:a]{VOZ}[v];[v][1:a]amix=inputs=2:normalize=0[m]", "-map", "[m]", f"{TRABAJO}/mezcla.wav"], check=True)
    m = normalizar(f"{TRABAJO}/mezcla.wav", f"{TRABAJO}/audio_final.wav")
    print(f"{n} efectos; entrada {m['input_i']} LUFS, LRA {m['input_lra']}")
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", f"{TRABAJO}/audio_final.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    print(r[r.rindex("Summary"):][:400])
