"""Común del montaje horizontal. Todo se ejecuta DESDE la carpeta del vídeo (out/<slug>/), que tiene proyecto.py,
edl.py y plan.py; los pasos viven en herramientas/montaje/ y son iguales para todos los vídeos:

    cd out/<slug> && ../../herramientas/.venv/Scripts/python ../../herramientas/montaje/paso1_alinear.py   (macOS: .venv/bin/python)

proyecto.py (lo crea nuevo_video.py) dice dónde están los brutos, el lienzo y el idioma. Aquí se lee una sola vez."""
import glob, json, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
for p in (AQUI, os.getcwd()):
    if p not in sys.path: sys.path.insert(0, p)
try:
    import proyecto as _p
except ModuleNotFoundError:
    raise SystemExit("Ejecuta desde la carpeta del vídeo (out/<slug>/): aquí no hay proyecto.py. Créala con herramientas/montaje/nuevo_video.py")

_g = lambda n, d=None: getattr(_p, n, d)
SLUG = _p.SLUG
COMP = _g("COMP") or (lambda c: ("V" + c) if c[0].isdigit() else c)("".join(x.capitalize() for x in re.split(r"[^a-zA-Z0-9]+", SLUG) if x) + "Capas")   # id de la composición Remotion (nunca empieza por cifra)
BRUTOS = [_p.BRUTOS] if isinstance(_p.BRUTOS, str) else list(_p.BRUTOS)       # carpeta(s) con los brutos
# Raíz de la carpeta de edición = la de herramientas/, no ../.. del vídeo: si out/ es un enlace a otro disco, ../.. desde
# out/<slug>/ cae en ese disco (Reino, 2026-12-02: la ventana no veía estilos). Las rutas «../../x» se leen desde la raíz.
RAIZ = os.path.dirname(os.path.dirname(AQUI)).replace("\\", "/")
_r = lambda v: f"{RAIZ}/{v[6:]}" if isinstance(v, str) and v.replace("\\", "/").startswith("../../") else v
ANALISIS = _r(_g("ANALISIS", f"../../bruto/{SLUG}-analisis"))                # transcripciones, hojas y registro visual
TRANSCRIPCIONES = _g("TRANSCRIPCIONES", f"{ANALISIS}/transcripcion")         # <clip>.json, <clip>.txt, <clip>.w.json
FPS = _g("FPS", 25)
ANCHO, ALTO = _g("ANCHO", 3840), _g("ALTO", 2160)                            # lienzo = el del mejor bruto (nunca menos)
IDIOMA = _g("IDIOMA")                                                        # idioma HABLADO (lo detecta paso0); nunca supuesto
NUMEROS = _g("NUMEROS", {})                                                  # cifras -> como se dicen, para alinear: {"100": "onehundred"}
SINCRO = _g("SINCRO", {})                                                    # otra cámara: {"C0132": ("IMG_2120", 2.82)} (sincro.py lo mide)
ESTUDIO = os.path.abspath(_r(_g("ESTUDIO", "../../estudio")))
TRABAJO = "trabajo"
CAPAS_JSON = f"{ESTUDIO}/src/videos/{SLUG}/capas.json"
PY = sys.executable
F = lambda s: int(round(s * FPS))                                            # segundos -> frames
os.makedirs(TRABAJO, exist_ok=True)

# Personalización del CREADOR: personal/<creador>/ de la carpeta de edición (local, nunca en la skill).
# Orden: estándar de la skill < estilo del vídeo (si lo pide) < personal/<creador>/ajustes.py < plan.py del vídeo.
# El creador de un vídeo es CREADOR en su proyecto.py; si en personal/ solo hay uno, es ese.
_cre = sorted(d for d in (os.listdir(f"{RAIZ}/personal") if os.path.isdir(f"{RAIZ}/personal") else []) if os.path.isdir(f"{RAIZ}/personal/{d}") and not d.startswith(("_", ".")))
CREADOR = _g("CREADOR") or (_cre[0] if len(_cre) == 1 else None)
if CREADOR is None and len(_cre) > 1: raise SystemExit(f"Hay varios creadores en personal/ ({', '.join(_cre)}): pon CREADOR = '...' en proyecto.py")
if CREADOR and CREADOR not in _cre: raise SystemExit(f"No existe personal/{CREADOR}/ (créalo con herramientas/montaje/nuevo_creador.py {CREADOR})")
PERSONAL = f"{RAIZ}/personal/{CREADOR}" if CREADOR else None
# TODO el material del creador está en su carpeta, ordenado por subcarpetas: marca/ (intro, outro, logos), temas (clips de
# archivo y b-roll), fotos/, mapas/, musica/, sonidos/.
RECURSOS = f"{PERSONAL}/recursos" if PERSONAL else None
MUSICA = _g("MUSICA") or (f"{RECURSOS}/musica" if RECURSOS else None)
# ESTILO (opcional, en proyecto.py): capa de refs/dinamicos/estilos/ (vlog, viaje, reto…) o refs/estudio/estilos/ (documental). Sin ESTILO no se carga nada
# y todo queda como siempre. Sus números van en <estilo>.py: el de la skill y, encima, el local de refs/ de la carpeta.
ESTILO = _g("ESTILO") or None
# Los de estudio (documental…) viven en refs/estudio/estilos/: mismo mecanismo, otra carpeta. Lo local manda sobre la skill.
sys.path.insert(0, os.path.dirname(AQUI))
from ruta_skill import skill as _skill
SKILL = (_skill(RAIZ) or f"{RAIZ}/.claude/skills/edicion-horizontal").replace("\\", "/")
_SK = f"{SKILL}/base/refs"
_ESTILOS = [f"{_SK}/dinamicos/estilos", f"{_SK}/estudio/estilos", f"{RAIZ}/refs/dinamicos/estilos", f"{RAIZ}/refs/estudio/estilos"]
# Alias: «# Estilo: viaje → es el estilo vlog» en viaje.md → se cargan los números de vlog.py.
for _d in (_ESTILOS if ESTILO else []):
    if os.path.exists(f"{_d}/{ESTILO}.md"):
        _al = re.search(r"→\s*es el estilo\s+(\w+)", open(f"{_d}/{ESTILO}.md", encoding="utf-8").read().lstrip().split("\n", 1)[0])
        if _al: ESTILO = _al.group(1)
        break


def _es_estilo(r):   # las notas del estudio (INTROS_…, PROPUESTAS_BASE_…) viven al lado pero no son estilos
    t = open(r, encoding="utf-8").read(); return bool(re.match(r"\s*#\s*Estilo\b", t, re.I) or "**Qué es**" in t)


if ESTILO and not any(os.path.exists(f"{d}/{ESTILO}.md") and _es_estilo(f"{d}/{ESTILO}.md") for d in _ESTILOS):
    _hay = sorted({os.path.splitext(f)[0] for d in _ESTILOS if os.path.isdir(d) for f in os.listdir(d) if f.endswith(".md") and f != "LEEME.md" and _es_estilo(f"{d}/{f}")})
    raise SystemExit(f"No existe el estilo '{ESTILO}' (hay: {', '.join(_hay) or 'ninguno'}). Quita ESTILO de proyecto.py o créalo en refs/dinamicos/estilos/.")


def _cargar(ruta, en):
    if ruta and os.path.exists(ruta): exec(compile(open(ruta, encoding="utf-8").read(), ruta, "exec"), en)
    return {k: v for k, v in en.items() if not k.startswith("_")}


_aj = {}
for _d in (_ESTILOS if ESTILO else []): _aj.update(_cargar(f"{_d}/{ESTILO}.py", {}))
_cr = _cargar(f"{PERSONAL}/ajustes.py" if PERSONAL else "", {})
for _k, _v in _cr.items():   # el creador manda sobre el estilo;
    _aj[_k] = {**_aj[_k], **_v} if isinstance(_v, dict) and isinstance(_aj.get(_k), dict) else _v   # SFX, MUSICA_NIVELES: se suman
# Si el creador pone su nivel de música, el objetivo del estilo ya no le vale (paso6 le diría que la subiera): el suyo o el de siempre.
if "BASE" in _cr.get("MUSICA_NIVELES", {}) and "MUSICA_OBJETIVO" not in _cr: _aj.pop("MUSICA_OBJETIVO", None)


def ajuste(nombre, defecto):
    """Valor del creador (personal/<creador>/ajustes.py), si no del estilo del vídeo (ESTILO), si no el estándar."""
    return _aj.get(nombre, defecto)


def marca():
    """personal/<creador>/marca.json (color de acento, canal, @, código, logo): paso3 la mete en capas.json para Remotion.
    Fuentes del creador: "fuentes": {"titulos": "<Google Font>", "textos": "<Google Font>"} (o {"familia", "pesos"}).
    Si el creador tiene una marca distinta por idioma (un canal en español y otro en inglés), marca.json lleva
    "idiomas": {"en": {"canal": "...", "handle": "...", "logo": "..."}}: los campos del IDIOMA del vídeo tapan a los generales."""
    f = f"{PERSONAL}/marca.json" if PERSONAL else ""
    m = json.load(open(f, encoding="utf-8")) if f and os.path.exists(f) else {}
    r = {**{k: v for k, v in m.items() if k != "idiomas"}, **m.get("idiomas", {}).get(IDIOMA or "", {})}
    # MARCA en proyecto.py = cambio SOLO para este vídeo (ventana de arranque: «Solo este vídeo»), p. ej.
    # MARCA = {"acento": "#E6EC52", "fuentes": {"titulos": "Anton", "textos": "Montserrat"}}. Manda sobre marca.json;
    # "fuentes" se mezcla clave a clave (se puede cambiar solo la de títulos).
    for k, v in (_g("MARCA") or {}).items():
        r[k] = {**(r.get(k) or {}), **v} if isinstance(v, dict) and isinstance(r.get(k), dict) else v
    r.setdefault("contorno", ajuste("CONTORNO", "trazo"))      # G007: "trazo" (contorno liso) o "sombras" (el de antes)
    r["texto_min"] = TEXTO_MIN                                 # G014: letra mínima de los textos secundarios (letra_peq)
    # G008 (Lucas, banco 2026-11-24: «la fuente predefinida, ¿podría ser la que usa Nil Ojeda tal cual?»): Nil usa SF Pro
    # Display, que no es libre; Inter Tight es su equivalente libre (mismas proporciones, R de pata recta). Solo si el creador
    # no trae "fuentes" en su marca.json. FUENTES_BASE = None en ajustes.py vuelve a las de marca.ts (Unbounded + Lexend).
    fb = ajuste("FUENTES_BASE", {"titulos": "Inter Tight", "textos": "Inter Tight"})
    if fb: r["fuentes"] = {**fb, **(r.get("fuentes") or {})}
    return r


_MEDIDAS = {}
def familia_titulos(cual="titulos", const="F_ANCHA"):
    """La familia de los títulos/golpes/cifras que pintará Remotion: la de la marca (o G008) o, si no, la de marca.ts. La de los textos: ("textos", "F_TXT")."""
    f = (marca().get("fuentes") or {}).get(cual)
    if isinstance(f, dict): f = f.get("familia")
    if f: return f
    try:
        m = re.search(const + r"\s*=\s*load(\w+)\(", open(f"{ESTUDIO}/src/comun/marca.ts", encoding="utf-8").read())
        return re.sub(r"(?<!^)([A-Z])", r" \1", m.group(1)) if m else None
    except OSError: return None


def ancho_real(txt, fs, familia=None, peso=900, espaciado=0.0):
    """Ancho en px de `txt` (una línea, en mayúsculas si va así) con la letra que pinta Remotion, medido con su archivo de
    Google Fonts (se baja una vez a herramientas/.fuentes/). None si no se puede medir: entonces se usa la estimación.
    Por qué (Windows, banco v4.34): con la letra de Nil el texto detrás medía con el factor de Anton y la persona tapaba el 52 %."""
    familia = familia or familia_titulos()
    if not familia or not txt: return None
    clave = (familia, peso)
    if clave not in _MEDIDAS:
        _MEDIDAS[clave] = None
        try:
            import subprocess, urllib.request
            from PIL import ImageFont
            d = os.path.join(AQUI, "..", ".fuentes"); os.makedirs(d, exist_ok=True)
            f = os.path.join(d, f"{familia.replace(' ', '')}-{peso}.woff2")
            if not os.path.exists(f):
                mod = familia.replace(" ", "")
                url = subprocess.run(["node", "-e", f"const i=require('@remotion/google-fonts/{mod}').getInfo().fonts.normal;const k=i['{peso}']?'{peso}':Object.keys(i).pop();console.log(i[k].latin)"],
                                     cwd=ESTUDIO, capture_output=True, text=True, timeout=60).stdout.strip()
                if url.startswith("https://"): urllib.request.urlretrieve(url, f)
            if os.path.exists(f):
                fnt = ImageFont.truetype(f, 200)
                try: fnt.set_variation_by_axes([peso])      # Google sirve muchas como variables: hay que fijar el peso
                except Exception: pass
                _MEDIDAS[clave] = fnt
        except Exception as e: print(f"(no se pudo medir la letra {familia}: {e}; se estima)")
    fnt = _MEDIDAS[clave]
    if fnt is None: return None
    return fnt.getlength(txt) / 200 * fs + espaciado * max(len(txt) - 1, 0)


def alto_mayuscula(familia, peso=900):
    """Alto de una mayúscula de esa letra, en partes del cuerpo (0,7 si no se puede medir)."""
    if not ancho_real("H", 200, familia, peso): return 0.7
    c = _MEDIDAS[(familia, peso)].getbbox("H"); return (c[3] - c[1]) / 200


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def norm(s):
    """Palabra normalizada para comparar texto con transcripción: minúsculas, sin tildes ni signos."""
    return re.sub(r"[^a-z0-9%']", "", sin_tildes(s.lower()))


_brutos = {}
def bruto(clip):
    """Ruta del bruto de un clip (nombre sin extensión), buscándolo en BRUTOS."""
    if clip not in _brutos:
        # además de los brutos, valen como piezas los clips del creador, estén en la carpeta que estén de
        # personal/<creador>/recursos/ (marca/intro.mp4, <tema>/<clip de archivo>…). Si el nombre se repite, manda el bruto.
        dirs = BRUTOS + ([RECURSOS] if RECURSOS else [])
        hits = [f for d in BRUTOS for f in glob.glob(os.path.join(d, clip + ".*"))]
        if RECURSOS: hits += sorted(glob.glob(os.path.join(glob.escape(RECURSOS), "**", glob.escape(clip) + ".*"), recursive=True))
        hits = [f for f in hits if f.lower().endswith((".mp4", ".mov", ".m4v", ".mxf", ".mkv"))]
        if not hits: raise SystemExit(f"No encuentro el bruto {clip} en {dirs}")
        sin_giro = f"{TRABAJO}/giro/{clip}.mp4"      # DJI con un giro falso en los metadatos: su copia sin él (giro.py)
        _brutos[clip] = sin_giro if os.path.exists(sin_giro) else hits[0].replace("\\", "/")
    return _brutos[clip]


def medidas(clip):
    """Ancho y alto de un bruto como SE VE: un vertical de móvil suele venir apaisado, con una marca de giro de 90°."""
    import subprocess
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation:stream_tags=rotate",
                                   "-of", "json", bruto(clip)], capture_output=True, text=True).stdout)["streams"][0]
    g = abs(int(float(s.get("tags", {}).get("rotate", 0) or next((d.get("rotation", 0) for d in s.get("side_data_list", []) if "rotation" in d), 0))))
    return (s["height"], s["width"]) if g in (90, 270) else (s["width"], s["height"])


def clips():
    """Todos los brutos (nombre sin extensión), en orden."""
    fs = [f for d in BRUTOS for f in glob.glob(os.path.join(d, "*")) if f.lower().endswith((".mp4", ".mov", ".m4v", ".mxf", ".mkv"))]
    return sorted({os.path.splitext(os.path.basename(f))[0] for f in fs})


# Brutos HDR (iPhone HLG, PQ). ffmpeg NO convierte HDR al leer: la imagen sale pálida y lavada. La IMAGEN de un bruto
# se lee siempre con fuente(); el SONIDO, del original con bruto(). sdr.py hace copias SDR solo de los trozos que usa el
# montaje (trabajo/sdr/<clip>/<a>_<b>.mp4, a y b en frames del proyecto contados sobre el bruto).
LIBPLACEBO = "libplacebo=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p"   # el motor de mpv; nunca zscale+tonemap
_hdr = None
def es_hdr(clip):
    """¿El bruto es HDR? Se mira una vez por clip y se apunta en trabajo/hdr.json."""
    global _hdr
    if _hdr is None:
        try: _hdr = json.load(open(f"{TRABAJO}/hdr.json", encoding="utf-8"))
        except (FileNotFoundError, ValueError): _hdr = {}
    if clip not in _hdr:
        import subprocess
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer", "-of", "default=nw=1:nk=1", bruto(clip)], capture_output=True, text=True).stdout.split()
        _hdr[clip] = bool(r) and r[0].strip(",") in ("arib-std-b67", "smpte2084")
        json.dump(_hdr, open(f"{TRABAJO}/hdr.json", "w", encoding="utf-8"), ensure_ascii=False)
    return _hdr[clip]


_seg = {}
def segmentos(clip, releer=False):
    """Copias SDR que ya hay de un bruto HDR o LOG: [(a, b, ruta)], en frames del proyecto sobre el bruto."""
    if releer or clip not in _seg:
        _seg[clip] = sorted((int(os.path.basename(f)[:-4].split("_")[0]), int(os.path.basename(f)[:-4].split("_")[1]), f.replace("\\", "/"))
                            for f in glob.glob(f"{TRABAJO}/sdr/{glob.escape(clip)}/*.mp4"))
    return _seg[clip]


# G009 (Lucas, 2026-11-26): brutos en LOG (DJI D-Log M, Apple Log, S-Log3…) → su LUT de conversión (herramientas/luts/),
# siempre y sin preguntar; sin él se ven grises. Van como los HDR: sdr.py hace copias reveladas de los trozos que se usan y
# fuente() las elige. Se mira una vez por clip (trabajo/revelado.json). LUT_LOG = False en ajustes.py lo apaga para un
# creador (deshacer_cambio.py <creador> G009); LUT_INTENSIDAD (0–1) baja su fuerza; LOG_CLIPS = {"clip": "dlogm" | None}
# en proyecto.py o plan.py lo fuerza a mano. LOOK (creativo, opcional; lo pregunta la ventana de arranque): por defecto
# ninguno; LOOK = "natural" | "calido" | "cine" | "<archivo>.cube" (personal/<creador>/recursos/luts/), LOOK_INTENSIDAD.
sys.path.insert(0, os.path.dirname(AQUI))
import color_log as _cl
LUTS_CREADOR = [f"{RECURSOS}/luts"] if RECURSOS else []
_rev = None
def revelado(clip):
    """{"tipo": "hdr" | "log" | None, "perfil", "seguro", "motivo", "lut", "bits", "matriz", "rango"} de un bruto."""
    global _rev
    if _rev is None:
        try: _rev = json.load(open(f"{TRABAJO}/revelado.json", encoding="utf-8"))
        except (FileNotFoundError, ValueError): _rev = {}
    if clip not in _rev:
        d = _cl.detectar(bruto(clip))
        _rev[clip] = {k: d.get(k) for k in ("perfil", "seguro", "motivo", "bits", "matriz", "rango", "modelo")}
        _rev[clip]["tipo"] = "hdr" if d["hdr"] else ("log" if d["perfil"] else None)
        json.dump(_rev, open(f"{TRABAJO}/revelado.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    r = dict(_rev[clip])
    forz = {**(ajuste("LOG_CLIPS", {}) or {}), **(_g("LOG_CLIPS") or {})}
    if clip in forz and r["tipo"] != "hdr":
        r.update(perfil=forz[clip], tipo="log" if forz[clip] else None, seguro="a mano" if forz[clip] else None)
    if r["tipo"] == "log" and not ajuste("LUT_LOG", True): r["tipo"] = None; r["motivo"] = "Log, pero LUT_LOG = False (G009 deshecho)"
    r["lut"] = _cl.lut_de(r["perfil"], r.get("modelo") or "", extra=LUTS_CREADOR) if r["tipo"] == "log" else None
    return r


def lut_efectivo(clip):
    """El .cube de conversión ya a su intensidad, copiado en trabajo/luts/ (ruta relativa: vale en Windows)."""
    r = revelado(clip)
    if r["tipo"] != "log": return None
    if not r["lut"]: raise SystemExit(f"{clip} está en {_cl.PERFILES[r['perfil']][0]} y falta su LUT: bájalo de {_cl.PAGINAS.get(r['perfil'])} "
                                      f"a herramientas/luts/ (o LOG_CLIPS = {{'{clip}': None}} si no es Log)")
    i = float(ajuste("LUT_INTENSIDAD", 1.0)); base = re.sub(r"[^\w.-]", "_", os.path.splitext(os.path.basename(r["lut"]))[0])
    dest = f"{TRABAJO}/luts/{base}_{round(i * 100)}.cube"
    if not os.path.exists(dest): _cl.mezclar(r["lut"], i, dest)
    return dest


_look = []
def look_efectivo():
    """El .cube del look creativo a su intensidad (trabajo/luts/), o None (lo normal: sin look)."""
    if not _look:
        n = _g("LOOK", ajuste("LOOK", None))
        if not n: _look.append(None)
        else:
            f = _cl.look_de(n, extra=LUTS_CREADOR); i = float(_g("LOOK_INTENSIDAD", ajuste("LOOK_INTENSIDAD", 1.0)))
            nom = re.sub(r"[^\w.-]", "_", os.path.splitext(os.path.basename(f))[0])
            dest = f"{TRABAJO}/luts/look_{nom}_{round(i * 100)}.cube"
            if not os.path.exists(dest): _cl.mezclar(f, i, dest)
            _look.append(dest)
    return _look[0]


def filtro_look():
    """Filtro del look (sin coma final) para una imagen ya en SDR bt709, o "" si no hay look."""
    lk = look_efectivo()
    return _cl.filtro(None, lk) if lk else ""


def receta(clip):
    """Cómo se hacen las copias de un bruto (si cambia, sdr.py las rehace): "hdr" o el LUT y su intensidad."""
    r = revelado(clip)
    return "hdr" if r["tipo"] == "hdr" else (os.path.basename(lut_efectivo(clip)) if r["tipo"] == "log" else "")


def necesita_copia(clip):
    return revelado(clip)["tipo"] in ("hdr", "log")


def fuente(clip, t, dur=0.0, exigir=False):
    """De dónde leer la IMAGEN de un bruto entre t y t + dur (s): devuelve (entrada, pre), donde `entrada` son los
    argumentos de ffmpeg («-ss … -i …») y `pre` lo que hay que poner al PRINCIPIO de la cadena de filtros de esa entrada.
    Bruto normal: el original. Bruto HDR o LOG (G009): su copia revelada (sdr.py) si hay una que cubra el trozo; si no, el
    original convertido al vuelo (vale para sacar fotogramas sueltos; para renderizar, exigir=True: sin copia no se sigue).
    `pre` lleva también el LOOK creativo si lo hay (paso4_render.py lo pone él en cada tramo)."""
    lk = filtro_look(); lk = lk + "," if lk else ""
    r = revelado(clip)
    if r["tipo"] is None: return ["-ss", f"{t:.3f}", "-i", bruto(clip)], lk
    for a, b, f in segmentos(clip):
        if a / FPS <= t + 1e-6 and t + dur <= b / FPS + 1e-6: return ["-ss", f"{max(0, t - a / FPS):.3f}", "-i", f], lk
    if exigir: raise SystemExit(f"{clip} es {'HDR' if r['tipo'] == 'hdr' else 'Log'} y no hay copia revelada de {t:.2f}-{t + dur:.2f} s: lanza antes sdr.py")
    if r["tipo"] == "hdr": return ["-init_hw_device", "vulkan", "-ss", f"{t:.3f}", "-i", bruto(clip)], LIBPLACEBO + "," + lk
    return ["-ss", f"{t:.3f}", "-i", bruto(clip)], _cl.filtro(lut_efectivo(clip), None, r["bits"] or 8, r["matriz"] or "bt709", r["rango"] or "tv") + "," + lk


_pal = {}
def palabras(clip):
    """Palabras de la transcripción de un bruto: [{p, t, fin, prob}] (las escribe paso0_preparar.py)."""
    if clip not in _pal:
        ruta = f"{TRANSCRIPCIONES}/{clip}.w.json"
        if not os.path.exists(ruta): raise SystemExit(f"Falta {ruta}: lanza antes paso0_preparar.py")
        _pal[clip] = json.load(open(ruta, encoding="utf-8"))
    return _pal[clip]


_AVISADAS = set()
def buscar(W, clip, frase, n):
    """Índices (primera, última) de una frase literal dentro de las palabras del MONTAJE (linea.json).
    n = 0 primera vez que suena (p. ej. en el tráiler), -1 la última, 1 la segunda…
    Si la frase suena más de una vez avisa (AVISO ANCLA) con el minuto de cada una: una frase corta casi siempre está
    dentro de otra y lo del tráiler suena dos veces (vaciamos-estanque-2, 2026-11-19: la garza bajo la ficha del cormorán
    porque «es un ave grande» casaba antes con «el cormorán es un ave grande»)."""
    q = [norm(x) for x in frase.split()]; q = [x for x in q if x]
    idx = [i for i, w in enumerate(W) if w["clip"] == clip and norm(w["w"])]
    hits = [idx[j] for j in range(len(idx) - len(q) + 1) if [norm(W[i]["w"]) for i in idx[j:j + len(q)]] == q]
    if not hits: raise SystemExit(f"frase no encontrada en el montaje: {clip} {frase!r}")
    if len(hits) > 1 and (clip, frase, n) not in _AVISADAS:      # la misma frase suena varias veces (tráiler y cuerpo, frase dentro de otra)
        _AVISADAS.add((clip, frase, n)); mm = lambda h: f"{int(W[h]['o0'] / FPS // 60)}:{W[h]['o0'] / FPS % 60:04.1f}"
        print(f"AVISO ANCLA: «{frase}» ({clip}) suena {len(hits)} veces en el montaje ({', '.join(mm(h) for h in hits)}); n={n} → {mm(hits[n])}")
    i = hits[n]; return i, idx[idx.index(i) + len(q) - 1]


def texto_dicho(W, txt, f0, f1):
    """Hasta cuándo tiene que aguantar un texto (Lucas, 2026-11-14: «aparecen en buen timing pero desaparecen antes de que
    la persona acabe de decirlo, por lo que no te da tiempo ni a leerlo»). Devuelve (frame mínimo de salida, última palabra
    del texto que suena en la voz o None):
      - la ÚLTIMA palabra del texto que se dice (casadas en orden, cada una una vez, sin más de 1,5 s entre una y otra), y de
        ahí +0,5 s; si la frase sigue sin pausa, hasta la pausa (como mucho 0,8 s más);
      - y como mínimo el tiempo de leerlo: 0,6 s + 0,3 s por palabra, nunca menos de 1,2 s."""
    pal = [norm(p) for p in re.split(r"[\s|/·:,.!?¡¿*'\"()+«»…-]+", str(txt)) if norm(p)]
    ks = [p for p in pal if len(p) >= 4 or any(c.isdigit() for c in p)] or list(pal)
    def es(n, k): return n == k or (len(n) >= 5 and len(k) >= 5 and (n.startswith(k[:5]) or k.startswith(n[:5])))
    ult, j = None, 0                  # cada palabra del texto se casa UNA vez y en orden (lo que repite después no cuenta)
    for w in W:
        if j >= len(ks): break
        if w["o0"] < f0 - 0.3 * FPS: continue
        if ult is None and w["o0"] > f1 + 0.5 * FPS: break
        if ult is not None and w["o0"] - ult["o1"] > 1.5 * FPS: break
        n = norm(w["w"]); m = next((i for i in range(j, len(ks)) if es(n, ks[i])), None)
        if m is not None: ult, j = w, m + 1
    fin = f0 + max(F(1.2), F(0.6 + 0.3 * len(pal)))
    if ult is not None:
        fin = max(fin, int(round(ult["o1"])) + F(0.5)); k = W.index(ult)
        while k + 1 < len(W) and W[k + 1]["o0"] - W[k]["o1"] < 0.3 * FPS and W[k + 1]["o1"] - ult["o1"] <= 0.8 * FPS: k += 1
        fin = max(fin, int(round(W[k]["o1"])) + F(0.2))
    return fin, ult


class Linea:
    """trabajo/linea.json + resolución de anclas. Un ancla dice DÓNDE del montaje cae algo, siempre colgado de lo que se
    dice o de una marca del EDL, nunca de un número de frame puesto a mano:
        (clip, "frase literal", n)        frame en que empieza esa frase (n = 0 primera vez, -1 la última)
        ((clip, "frase", n), segundos)    lo mismo, desplazado
        ("@marca", segundos)              marca del EDL (tag de una pieza, X("…") o "s3" = sección 3) + segundos
        "inicio" / "fin"
    """
    def __init__(self):
        if not os.path.exists(f"{TRABAJO}/linea.json"): raise SystemExit("Falta trabajo/linea.json: lanza antes paso1_alinear.py")
        d = json.load(open(f"{TRABAJO}/linea.json", encoding="utf-8"))
        self.piezas, self.palabras, self.marcas, self.secciones, self.total = d["piezas"], d["palabras"], d["marcas"], d["secciones"], d["total"]

    def ancla(self, a):
        if a == "inicio": return 0
        if a == "fin": return self.total
        if isinstance(a, str) and a.startswith("@"):        # "@marca" suelta (Windows, banco: daba «marca desconocida @»)
            if a[1:] not in self.marcas: raise SystemExit(f"marca desconocida {a}; hay: {sorted(self.marcas)}")
            return self.marcas[a[1:]]
        if isinstance(a, str): raise SystemExit(f"ancla «{a}» no válida: usa \"inicio\", \"fin\", (\"@marca\", segundos) o (clip, \"frase\", n)")
        if isinstance(a[0], str) and a[0].startswith("@"):
            if a[0][1:] not in self.marcas: raise SystemExit(f"marca desconocida {a[0]}; hay: {sorted(self.marcas)}")
            return self.marcas[a[0][1:]] + F(a[1] if len(a) > 1 else 0)
        if isinstance(a[0], (tuple, list)): return self.ancla(tuple(a[0])) + F(a[1])
        return int(round(self.palabras[buscar(self.palabras, *a)[0]]["o0"])) - 1

    def fin_frase(self, a):
        """Frame en que acaba la frase de un ancla de frase."""
        return int(round(self.palabras[buscar(self.palabras, *a)[1]]["o1"]))


def video():
    """Planos del montaje (trabajo/video.json), en una lista plana."""
    return [v for t in json.load(open(f"{TRABAJO}/video.json"))["tramos"] for v in t]


def de_panel(vid):
    """Los clips que salen en los paneles al lado de la cara (PANEL), una vez cada uno: van dentro de los planos que tienen debajo."""
    return [q for p in {v["panel"]["f0"]: v["panel"] for v in vid if v.get("panel")}.values() for q in p["planos"]]


# ---- Dónde cae cada gráfico en pantalla (para que dos textos no se pisen y para la hoja de textos) ----
# Lucas, 2026-11-17 (alimentacion): «en el punto 2/7 se solapan dos textos, esto no puede pasar nunca» y «vuelven a
# sobreponerse textos, NO PUEDE PASAR». Causa: la tarjeta de capítulo (abajo a la izquierda, 3 s) y el rótulo de la
# especie que se nombra en la primera frase del capítulo (abajo al centro) caían a la vez y nada comparaba sus sitios;
# solo se comprobaba el botón de suscribir. Ahora paso3_plan.py calcula la caja de cada gráfico y se para si dos se cruzan.
# Las medidas copian las de estudio/src/comun/Graficos.tsx (si cambias un gráfico de serie, cambia aquí su caja). Los
# gráficos propios de un creador se miden como un rótulo abajo al centro (con "lado", "x" o "y" si los lleva) o como una
# mascota a un lado si llevan "anim"; si alguno va en otro sitio, su caja va en personal/<creador>/ajustes.py:
#   CAJAS = {"tipo": (x0, y0, x1, y1)}  o  {"tipo": {"der": (…), "izq": (…)}}   (en partes del lienzo, 0-1)
TEXTO_MIN = ajuste("TEXTO_MIN", 0.055)     # G014: letra mínima de los textos secundarios, en partes del alto; 0 = los tamaños de antes
BOTON_ESC = ajuste("BOTON_ESC", 0.34)      # tamaño de serie de los botones de suscribir (ancho de su lienzo original / ancho del vídeo)


MARGEN = 0.04       # ningún texto se sale del cuadro: margen al borde, como Graficos.tsx (MARGEN, dentro)


def dentro(centro, mitad):
    return min(max(centro, ANCHO * MARGEN + mitad), ANCHO * (1 - MARGEN) - mitad)


def fuera(cajas, tol=0.004):
    """Lo que se sale del cuadro (en partes del lienzo, la mayor de las cuatro); 0 si cabe entero."""
    return max((max(-x0, -y0, x1 - 1, y1 - 1) for x0, y0, x1, y1 in cajas), default=0) if cajas else 0


def letra_peq(txt, antes, ancho):
    """Letra (px) de un texto SECUNDARIO: TEXTO_MIN si cabe en `ancho` px, nunca menos que `antes` (fracción del alto).
    = letraPeq de Graficos.tsx."""
    return max(ALTO * antes, min(ALTO * TEXTO_MIN, ancho / (max(len(txt), 2) * 0.66)))


def caja_nombre(txt, dice=False):
    """(ancho, alto) en px del nombre sobre la cabeza (TRK con {"cabeza": True}; Graficos.tsx Nombre): la letra mínima de G014.
    Con `dice`, la réplica: la letra de las notas al 8 % del alto (en 7 de Rubén Holgado, del 5,7 al 20,8 %, mediana 10,8), menos si es larga."""
    if dice:
        fs = max(0.055 * ALTO, min(0.08 * ALTO, 0.32 * ANCHO / (max(len(txt), 2) * 0.6))); w = ancho_real(txt, fs, familia_titulos("textos", "F_TXT"), 600)
        return (w if w is not None else max(len(txt), 2) * fs * 0.6) + 4 * 0.004 * ALTO, fs + 2 * 0.004 * ALTO
    fs = letra_peq(txt, 0.04, ANCHO * 0.3); w = ancho_real(txt, fs)
    return (w if w is not None else max(len(txt), 2) * fs * 0.82) + 4 * 0.004 * ALTO, fs * 0.8 + 2 * 0.004 * ALTO


def caja_texto(it, f=None):
    """[(x0, y0, x1, y1)] en partes del lienzo (0-1) que ocupa el gráfico `it` de capas.json; [] si no ocupa sitio.
    Con `f` (frame del montaje), la de ese instante (los rótulos con flecha se mueven con su sujeto)."""
    W, H = ANCHO, ALTO; t = it["t"]; cj = ajuste("CAJAS", {}).get(t)
    s = lambda k: str(it.get(k) or "")
    # (un golpe GRANDE, con "alto", no usa la caja fija del creador: su tamaño es otro; banco de pruebas 2026-11-24)
    if cj and not (t == "golpe" and (it.get("alto") or it.get("limpio"))): return [tuple(cj[it.get("lado", "der")] if isinstance(cj, dict) else cj)]
    if t in ("titulo", "mapa", "cartela_dia") or (t == "maquina" and it.get("fondo") != "ninguno"): return [(0.0, 0.0, 1.0, 1.0)]
    if t == "panel": return [(0.0, 0.0, it["ancho"], 1.0) if it["lado"] == "izq" else (1 - it["ancho"], 0.0, 1.0, 1.0)]      # no es un gráfico (paso4): solo para que nada le caiga encima
    if t in ("oscurecer", "destello") or t.startswith("m_"): return []      # m_*: estilo motion, cada bloque se compone entero y se revisa con ver.py (motion.md § 8)
    if t == "marcador":          # Juego.tsx Marcador (MrBeast): bloque centrado a 2 % del lateral y 3 % de arriba/abajo
        fs = it.get("alto", 0.097); n = max(len(f"{it.get('prefijo', '')}{x}{it.get('sufijo', '')}") for x in [val for _, val in it.get("valores", [])] or [it.get("hasta", "")])
        ls = s("etiqueta").split("|") if it.get("etiqueta") else []
        w = max([n * fs * 0.78 * H / W] + [len(l) * fs * 0.4 * 0.72 * H / W for l in ls]); h = fs * (1.0 + 0.04 + 0.4 * len(ls))
        e = it.get("esquina", "si"); x0 = 0.02 if e[1] == "i" else 0.98 - w; y0 = 0.03 if e[0] == "s" else 0.97 - h
        return [(x0, y0, x0 + w, y0 + h)]
    if t == "momento":           # Juego.tsx Momento: una línea arriba a la izquierda, con los márgenes del marcador
        fs = 0.08 * H; w = ancho_real(s("txt"), fs, "Montserrat"); w = len(s("txt")) * fs * 0.8 if w is None else w
        return [(0.02, 0.03, 0.02 + w / W, 0.03 + fs / H)]
    if t in ("lista", "vidas"):      # Juego.tsx: en una esquina (MARGEN 0,045 del alto)
        e = it.get("esquina", {"lista": "ii", "vidas": "ii"}[t]); m = 0.045
        if t == "lista" and it.get("estilo") != "panel":      # tarjeta de Notas (Juego.tsx Lista): 3 % izq., 4,9 % abajo
            k = it.get("escala", 1); its = it.get("items", [])
            w = 0.197 * k; h = 0.03 * k + (0.035 * k * 1.25 if it.get("titulo") else 0) + 0.044 * k * (len(its) + 0.6) + 0.074 * k
            n = max([len(str(x)) for x in its] + [1]); ocupa = (0.03 * 2 + 0.03 + 0.017) * k * H / W + n * 0.023 * k * 0.5 * H / W
            if ocupa > w: print(f"AVISO LISTA: la fila más larga ({n} letras) no cabe en la tarjeta: acórtala o baja «escala»")
            x0 = 0.03 if e[1] == "i" else 0.97 - w; y0 = 0.049 if e[0] == "s" else 0.951 - h
            return [(x0, y0, x0 + w, y0 + h)]
        if t == "lista":
            fs = it.get("alto", 0.03); its = it.get("items", []); n = max([len(str(x)) for x in its] + [len(s("titulo")) * 1.6, 4])
            w = (n * fs * 0.55 + fs * 1.6 + fs * 1.6) * H / W; h = fs * (1.35 * len(its) + 1.2 + (1.3 if it.get("titulo") else 0))
        else:
            px = it.get("alto", 0.105) / 9; w = max((it.get("total", 3) * 10 - 1) * px, len(s("etiqueta")) * 0.045 * 0.62) * H / W; h = px * 9 + (0.045 * 1.3 if it.get("etiqueta") else 0)
            m = 0.06 if e[0] == "s" else 0.15
        mx = 0.045 * 1.3 * H / W; x0 = mx if e[1] == "i" else 1 - mx - w; y0 = m if e[0] == "s" else 1 - m - h
        return [(x0, y0, x0 + w, y0 + h)]
    if t == "barra":
        w = it.get("ancho", 0.34); y = it.get("y", 0.1); return [((1 - w) / 2, y, (1 + w) / 2, y + 0.07)]
    if t == "eliminado":         # con `pos` (sigue a la persona) se mira el fotograma pedido, o el primero, el del medio y el último
        tam = it.get("tam", 0.42); pos = it.get("pos") or [[it.get("x", 0.5), it.get("y", 0.5)]]
        ps = [pos[min(max(f - it["f0"], 0), len(pos) - 1)]] if f is not None else [pos[0], pos[len(pos) // 2], pos[-1]]
        return [(x - tam / 2 * H / W, y - tam / 2, x + tam / 2 * H / W, y + tam / 2) for x, y in ps]
    if t == "partida":          # Intro.tsx: dos palabras a media altura, ancladas a cada lado
        fs = H * it.get("alto", 0.042) * 1.38; y = it.get("y", 0.495); h = fs / H; ch = fs * 0.58 / W
        iz = it.get("margen_izq", 0.077); de = it.get("margen_der", 0.095)
        return [(iz, y - h / 2, iz + len(s("izq")) * ch, y + h / 2), (1 - de - len(s("der")) * ch, y - h / 2, 1 - de, y + h / 2)]
    if t == "maquina":
        fs = min(H * it.get("alto", 0.034) * 1.38, W * 0.84 / (max(len(s("txt")), 8) * 0.55)); w = len(s("txt")) * fs * 0.55
        return [((W - w) / 2 / W, 0.5 - fs / 2 / H, (W + w) / 2 / W, 0.5 + fs / 2 / H)]
    if t == "contador":
        txt = f"{it.get('prefijo', '')}{it.get('hasta', '')}{it.get('sufijo', '')}"; fl = 0.9 if it.get("flecha") else 0      # = Intro.tsx Contador
        k = max(len(txt), 2) * (0.74 + max(0, 2 * 0.005 / it.get("alto", 0.14) - 0.03)) + fl      # + espaciado ≥ 2 veces el contorno (G007)
        fs = min(H * it.get("alto", 0.14), W * 0.42 / k); w = k * fs; x, y = it.get("x", 0.5) * W, it.get("y", 0.4) * H
        ar = ancho_real(txt.replace(".", ",") if it.get("idioma") != "en" else txt, fs, espaciado=max(fs * 0.03, 2 * 0.005 * H))
        if ar is not None: w = ar + fl * fs + 4 * 0.005 * H
        return [((x - w / 2) / W, (y - fs / 2) / H, (x + w / 2) / W, (y + fs / 2) / H)]
    if t == "seccion":
        x0 = 0.07 * H; de = it.get("de") or 0
        numw = 0.23 * H * 0.62 * len(str(it.get("n", ""))) + (0.085 * H * 0.62 * (1 + len(str(de))) if de else 0)
        fs = min(0.075 * H, 0.62 * W / (max(len(s("titulo")), 2) * 0.82))
        txt = max(len(s("titulo")) * fs * 0.75, len(s("sub")) * letra_peq(s("sub"), 0.034, 0.62 * W) * 0.5, de * 0.056 * H)
        y1 = H * 0.93; return [(x0 / W, (y1 - 0.23 * H * 0.9) / H, (x0 + numw + 0.03 * H + txt) / W, y1 / H)]
    if t == "golpe":
        ls = s("txt").split("|"); n = max(len(l) for l in ls)
        if it.get("limpio"):      # documental: blanco, pequeño y quieto, con la letra de los textos (Graficos.tsx Golpe)
            fs = min(it.get("alto", 0.06) * H, 0.8 * W / (max(n, 2) * 0.62)); w, h = n * fs * 0.62, len(ls) * fs * 1.2
        elif it.get("alto"):      # grande y quieto (Graficos.tsx Golpe): ancho MEDIDO con su letra, sin crecimiento
            fs = min(it["alto"] * H, 0.9 * W / (max(n, 2) * 0.98)); w, h = n * fs * 0.98, len(ls) * fs * 1.12     # +0,06 em de espaciado
            ar = [ancho_real(l.upper(), fs, espaciado=fs * 0.06) for l in ls]
            if all(a_ is not None for a_ in ar): w = max(ar) + 4 * 0.006 * H      # + el contorno por los dos lados
        else:
            ls_ = 0.006 * H      # espaciado = lo que el contorno sale por fuera (G007; con el doble, Inter Tight quedaba casi extendida)
            fs = min(0.105 * H, (0.66 * W - n * ls_) / (max(n, 2) * 0.82)); w, h = n * (fs * 0.75 + ls_) * 1.22, len(ls) * fs * 1.12 * 1.22
            ar = [ancho_real(l.upper(), fs, espaciado=ls_) for l in ls]
            if all(a_ is not None for a_ in ar): w = (max(ar) + 4 * 0.006 * H) * 1.22      # 1,22: el golpe crece al entrar
        y1 = 1 - it.get("y", 0.1); cx = it.get("x", 0.5); return [(cx - w / 2 / W, y1 - h / H, cx + w / 2 / W, y1)]
    if t in ("nota", "sub"):
        fs = (0.046 if t == "nota" else 0.05) * H; b = 0.075 if t == "nota" else 0.1; w = len(s("txt")) * fs * 0.52
        return [((W - w) / 2 / W, 1 - b - fs * 1.3 / H, (W + w) / 2 / W, 1 - b)]
    if t == "dato":
        fs = min(0.22 * H, W * it.get("mw", 0.4) / (max(len(s("grande")), 2) * 0.82)); fp = letra_peq(s("peq"), 0.04, W * it.get("mw", 0.4)); w = max(len(s("grande")) * fs * 0.9, len(s("peq")) * fp * 0.6) * 1.15; h = fs + fp + 0.02 * H
        x, y = dentro(it.get("x", 0.5) * W, w / 2), it.get("y", 0.74) * H; return [((x - w / 2) / W, (y - h / 2) / H, (x + w / 2) / W, (y + h / 2) / H)]
    if t == "trk" and it.get("en"):      # el nombre sobre la cabeza: su centro ya viene de paso3
        en = it["en"]; w, h = caja_nombre(s("grande"), it.get("dice"))
        return [((x - w / 2) / W, (y - h / 2) / H, (x + w / 2) / W, (y + h / 2) / H) for x, y in ([en[min(max(f - it["f0"], 0), len(en) - 1)]] if f is not None else (en[0], en[len(en) // 2], en[-1]))]
    if t == "trk":
        pos = it.get("pos") or []; out = []
        fp = letra_peq(s("peq"), 0.034, W * 0.3); w = max(len(s("grande")) * 0.06 * H * 0.9, len(s("peq")) * fp * 0.6) * 1.12; h = 0.06 * H * 1.1 + fp + 0.006 * H
        muestras = [pos[min(max(f - it["f0"], 0), len(pos) - 1)]] if (pos and f is not None) else ([pos[0], pos[len(pos) // 2], pos[-1]] if pos else [])
        for x, y in muestras:
            sitio = lambda iz: (lambda t: t - w >= W * 0.02 if iz else t + w <= W * 0.98)(min(max(x + (-1 if iz else 1) * 0.13 * H, 0.3 * H), W - 0.3 * H))
            izq = it.get("lado") == "izq"
            if not sitio(izq) and sitio(not izq): izq = not izq          # como Graficos.tsx: al otro lado si no cabe
            tx = min(max(x + (-1 if izq else 1) * 0.13 * H, 0.3 * H), W - 0.3 * H); tx = max(tx, W * 0.02 + w) if izq else min(tx, W * 0.98 - w)
            ty = max(y - 0.13 * H, 0.086 * H + fp)
            out.append(((tx - w if izq else tx) / W, (ty - h) / H, (tx if izq else tx + w) / W, ty / H))
        return out
    if t == "boton":
        c = it["caja"]; k = W * it.get("esc", BOTON_ESC) / c["ancho_original"]
        x0 = W * it.get("x", 0.5) + (c["x"] - c["ancho_original"] / 2) * k; y0 = H * it.get("y", 0.8) + (c["y"] - c["alto_original"] / 2) * k
        return [(x0 / W, y0 / H, (x0 + c["w"] * k) / W, (y0 + c["h"] * k) / H)]
    if t == "suscribe": return [(0.04, 0.8, 0.3, 0.93)]
    if it.get("anim"):      # mascota que asoma por un lado con su burbuja
        return [(0.0, 0.25, 0.45, 1.0)] if it.get("lado") == "izq" else [(0.55, 0.25, 1.0, 1.0)]
    if any(it.get(k) for k in ("txt", "grande")):      # rótulo propio: abajo; con «lado», pegado a ese borde (con margen)
        ls = (s("txt") or s("grande")).split("|"); n = max(len(l) for l in ls); lado = it.get("lado") if it.get("lado") in ("izq", "der") else None
        disp = (0.58 if lado else 0.86) * W / 1.08; fs = min(0.08 * H, disp / (max(n, 2) * 0.9))
        sub = s("sub"); sfs = max(0.04 * H, fs * 0.55); sfs = min(sfs, disp / (len(sub) * 0.6)) if sub else sfs
        w = max(n * fs * 0.9, len(sub) * sfs * 0.6) * 1.08; h = (len(ls) * fs * 1.12 + (sfs * 1.2 if sub else 0)) * 1.08
        x0 = MARGEN * W if lado == "izq" else (1 - MARGEN) * W - w if lado == "der" else (W - w) / 2; y1 = (1 - it.get("y", 0.1)) * H
        return [(x0 / W, (y1 - h) / H, (x0 + w) / W, y1 / H)]
    return []


def cruce(a, b):
    """Área (en partes del lienzo) en que se pisan dos listas de cajas."""
    return max((max(0, min(p[2], q[2]) - max(p[0], q[0])) * max(0, min(p[3], q[3]) - max(p[1], q[1])) for p in a for q in b), default=0)
