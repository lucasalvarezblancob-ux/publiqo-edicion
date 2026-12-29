"""Paso 4: render HÍBRIDO de vídeo largo (medido el 2026-11-11: x2,7 la duración frente a x14 de hacerlo todo en Remotion).
  capas   Remotion renderiza SOLO los rangos con gráfico, en ProRes 4444 con alfa (remotion.capas.config.ts);
  tramos  ffmpeg monta cada tramo (~24 s) desde los BRUTOS: corte, escala/zoom, concat y la capa encima;
  unir    concat sin recodificar + audio final -> el .mp4 (bt709 etiquetado, faststart).
Uso:  paso4_render.py capas [TOPE_SEG]     con TOPE_SEG no empieza otro rango pasados esos segundos y sale con código 3
                                           si quedan (equipos con poca memoria o con límite de tiempo por orden): relánzalo
      paso4_render.py tramos [auto|nvenc|x264|videotoolbox] [en_paralelo=2] [ids de tramo ...]
      paso4_render.py unir ../AAAA-MM-DD_<slug>.mp4
Reanudable: lo que ya existe no se repite. Si cambias el plan, borra trabajo/tramos (y trabajo/capas si cambian los
gráficos o sus rangos). El color del bruto no se toca: sin filtros de color, salida bt709 limitada (la única excepción es
lo que se pide: un fail, FALLOS, o un aparte, APARTES).
Brutos HDR (iPhone): `tramos` hace antes, solo, la copia SDR de los trozos que se usan (sdr.py)."""
import glob, json, os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from comun import COMP, ESTUDIO, FPS, SLUG, TRABAJO, filtro_look, fuente, look_efectivo
from dinamica import avance_ff, color, columna, empuje, filtro_zoom

V = json.load(open(f"{TRABAJO}/video.json")); OUT = os.path.abspath(TRABAJO); LOOK = filtro_look()
os.makedirs(f"{TRABAJO}/capas", exist_ok=True); os.makedirs(f"{TRABAJO}/tramos", exist_ok=True)
G = str(2 * FPS)
ENC = {"x264": ["-c:v", "libx264", "-preset", "fast", "-crf", "19", "-x264-params", "open-gop=0", "-g", G],
       "nvenc": ["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "constqp", "-qp", "21", "-g", G, "-bf", "2", "-profile:v", "high"],
       "videotoolbox": ["-c:v", "h264_videotoolbox", "-q:v", "65", "-g", G, "-profile:v", "high"]}   # macOS; sin probar por Lucas: compara un tramo con x264
COLOR = ["-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]
GL = ["--gl=angle"] if os.name == "nt" else []
# La escena 3D del estilo motion (m_3d, WebGL) necesita la GPU también en macOS: con el GL por defecto, sin aceleración,
# va unas 10 veces más lenta (demo 3D, 2026-12-09: 0,10 s por fotograma a 1080p con angle). Solo en los rangos que la llevan.
def _gl(a, b):
    if GL: return GL
    try: its = json.load(open(f"{ESTUDIO}/src/videos/{SLUG}/capas.json", encoding="utf-8"))["items"]
    except (OSError, ValueError, KeyError): return []
    return ["--gl=angle"] if any(it.get("t") == "m_3d" and it["f0"] < b and it["f1"] > a for it in its) else []
# Navegadores a la vez al pintar las capas. 6 con 16 GB libres; si el sistema se queda sin memoria (el render se para o
# lo mata el sistema), relánzalo con menos: CAPAS_HILOS=3 PY paso4_render.py capas (es reanudable: no repite lo hecho).
HILOS = int(os.environ.get("CAPAS_HILOS", "6"))
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(errors="replace")      # la salida de Remotion trae caracteres que la consola de Windows no sabe escribir
NPX = shutil.which("npx") or "npx"     # en Windows es npx.cmd: se llama por su ruta, sin pasar por la shell


def codificador():
    """nvenc si la gráfica y el controlador lo aguantan (se prueba de verdad con 5 frames); si no, x264."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1280x720:r=25", "-frames:v", "5", *ENC["nvenc"], "-f", "null", "-"], capture_output=True)
    return "nvenc" if r.returncode == 0 else "x264"


def capas(tope=0):
    t = time.time()
    if os.environ.get("SOLO_TRAMOS"):      # prueba_clip.py: solo las capas de esos tramos (no todo el vídeo)
        ids = [int(x) for x in os.environ["SOLO_TRAMOS"].split(",")]; tr = [(V["tramos"][i][0]["o"], V["tramos"][i][-1]["o"] + V["tramos"][i][-1]["n"]) for i in ids]
        V["rangos"] = [(a, b) for a, b in V["rangos"] if any(a < y and b > x for x, y in tr)]
    if not V["rangos"]: print("sin gráficos"); return
    faltan = [(a, b) for a, b in V["rangos"] if not os.path.exists(f"{OUT}/capas/c{a}.mov")]
    if not faltan: print("capas: ya están todas"); return          # rehacer solo tramos (un difuminado, un recurso) no necesita Remotion ni Node
    limpio()      # estilo motion: antes de empaquetar, el montaje limpio de los tramos con bloque (Remotion lo copia al bundle)
    if not shutil.which("npx"): sys.exit(f"Faltan {len(faltan)} capas gráficas y no encuentro Node (npx): Remotion no puede dibujarlas. Instala Node (LEEME.md) y repite; lo ya hecho se conserva.")
    subprocess.run([NPX, "remotion", "bundle", f"--out-dir=build-{SLUG}"], cwd=ESTUDIO, check=True, capture_output=True)
    for a, b in V["rangos"]:
        o = f"{OUT}/capas/c{a}.mov"
        if os.path.exists(o): continue
        if tope and time.time() - t > tope:
            n = sum(not os.path.exists(f"{OUT}/capas/c{x}.mov") for x, _ in V["rangos"]); print(f"capas: quedan {n} rangos; relanza para seguir"); sys.exit(3)
        for h in (HILOS, max(1, HILOS // 2)):      # un corte suelto del navegador (memoria, red local: ERR_NO_BUFFER_SPACE a los 23 min, 2026-12-28) no tira todo el vídeo: esa capa se repite una vez con la mitad
            r = subprocess.run([NPX, "remotion", "render", f"build-{SLUG}", COMP, o + ".tmp.mov", "--config=remotion.capas.config.ts", f"--frames={a}-{b - 1}", *_gl(a, b), f"--concurrency={h}"], cwd=ESTUDIO, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if not r.returncode: break
            print(f"capa {a}-{b}: falló con {h} hilos" + (f"; la repito con {max(1, HILOS // 2)}" if h == HILOS and HILOS > 1 else ""), flush=True)
            if HILOS == 1: break
        if r.returncode: print(r.stdout[-1500:], r.stderr[-1500:]); sys.exit(1)
        os.replace(o + ".tmp.mov", o); print(f"capa {a}-{b} lista ({time.time() - t:.0f} s)", flush=True)
    print(f"capas: {time.time() - t:.0f} s")


def limpio():
    """Estilo motion: el montaje SIN gráficos de cada tramo con un bloque (m_base en capas.json), para que Remotion mueva al
    presentador (desenfocarlo, encogerlo a tarjeta, partir la pantalla). Va a trabajo/limpio/ y se enlaza en
    estudio/public/<slug>/limpio antes de empaquetar Remotion. Reanudable."""
    from comun import CAPAS_JSON
    ids = sorted({it["tramo"] for it in json.load(open(CAPAS_JSON, encoding="utf-8"))["items"] if it["t"] == "m_base"})
    if not ids: return
    import sdr
    if sdr.asegurar(): sys.exit(3)          # brutos HDR o Log: antes, su copia revelada (como en «tramos»)
    os.makedirs(f"{TRABAJO}/limpio", exist_ok=True); t = time.time()
    with ThreadPoolExecutor(2) as ex: res = list(ex.map(lambda i: tramo(i, "x264", sin_capas=True), ids))
    if -1 in res: sys.exit("limpio: falló algún tramo (arriba el error)")
    pub = f"{ESTUDIO}/public/{SLUG}/limpio"; os.makedirs(os.path.dirname(pub), exist_ok=True)
    if not os.path.exists(pub):
        try: os.symlink(OUT + "/limpio", pub, target_is_directory=True)
        except OSError: shutil.copytree(OUT + "/limpio", pub)      # Windows sin permiso de enlaces: copia
    else:
        for i in ids:      # copia (Windows): se pone al día si el limpio se ha rehecho (antes solo se copiaba si faltaba y se quedaba el viejo)
            a, b = f"{OUT}/limpio/t{i:03d}.mp4", f"{pub}/t{i:03d}.mp4"
            if os.path.realpath(a) != os.path.realpath(b) and (not os.path.exists(b) or os.path.getmtime(a) > os.path.getmtime(b) or os.path.getsize(a) != os.path.getsize(b)): shutil.copy2(a, b)
    print(f"limpio: {len(ids)} tramos para los bloques motion ({time.time() - t:.0f} s)")


def tramo(i, enc, sin_capas=False):
    tr = V["tramos"][i]; o = f"{TRABAJO}/{'limpio' if sin_capas else 'tramos'}/t{i:03d}.mp4"
    if os.path.exists(o): return 0
    T0 = tr[0]["o"]; T1 = tr[-1]["o"] + tr[-1]["n"]; cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]; fc = []
    parches = []       # parches con alfa encima del bruto, ANTES del zoom: resaltes (foco.py) y matrículas difuminadas (tapar.py)
    for j, v in enumerate(tr):
        ent, _ = fuente(v["clip"], v["in"] / FPS, v["n"] * v["speed"] / FPS, exigir=True)      # bruto SDR: el original; HDR: su copia SDR (sdr.py)
        cmd += [*ent[:-2], "-t", f"{v['n'] * v['speed'] / FPS + 0.5:.3f}", *ent[-2:]]
        f = f"[{j}:v]setpts=(PTS-STARTPTS)/{v['speed']},fps={FPS}," + (LOOK + "," if LOOK else "")     # LOOK creativo (G009), antes de los parches (ya lo llevan)
        for q, d in enumerate(("foco", "tapado")):      # resalte (foco.py) y, encima, la matrícula difuminada (tapar.py)
            pj = f"{TRABAJO}/{d}/p{v['o']}"
            if not os.path.exists(pj + ".json"): continue
            P = json.load(open(pj + ".json")); m = len(tr) + len(parches); parches.append(pj + ".mov")
            f = (f"[{m}:v]setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=limited,format=yuva420p[p{j}_{q}];" + f[:-1] +
                 f"[r{j}_{q}];[r{j}_{q}][p{j}_{q}]overlay=x={P['x']}:y={P['y']}:eof_action=pass,")
        f += color(v) + filtro_zoom(v) + empuje(v)      # color: solo en un fail (FALLOS) o en un aparte (APARTES); empuje: solo con un PANEL al lado
        f += f"tpad=stop_mode=clone:stop_duration=1,trim=end_frame={v['n']},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{j}]"; fc.append(f)
    for p in parches: cmd += ["-i", p]
    fc.append("".join(f"[v{j}]" for j in range(len(tr))) + f"concat=n={len(tr)}:v=1:a=0[b0]"); n = len(tr) + len(parches); k = 0
    # panel al lado de la cara (PANEL): sus clips seguidos en una columna que entra y se va; debajo, el plano ya se ha corrido (dinamica.empuje)
    for p in {v["panel"]["f0"]: v["panel"] for v in tr if v.get("panel")}.values():
        for j, q in enumerate(p["planos"]):
            ent, _ = fuente(q["clip"], q["in"] / FPS, q["n"] / FPS, exigir=True); cmd += [*ent[:-2], "-t", f"{q['n'] / FPS + 0.5:.3f}", *ent[-2:]]
            fc.append(f"[{n + j}:v]setpts=PTS-STARTPTS,fps={FPS}," + (LOOK + "," if LOOK else "") + columna(q, p["px"]) + f"tpad=stop_mode=clone:stop_duration=1,trim=end_frame={q['n']},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[q{k}_{j}]")
        a = p["f0"] - T0; A = avance_ff(p, f"(round(t*{FPS})-{a})"); x = f"{p['px']}*({A}-1)" if p["lado"] == "izq" else f"W-{p['px']}*{A}"
        fc.append("".join(f"[q{k}_{j}]" for j in range(len(p["planos"]))) + f"concat=n={len(p['planos'])}:v=1:a=0,settb=AVTB,setpts=PTS+({a}-0.3)/{FPS}/TB[q{k}];"
                  f"[b{k}][q{k}]overlay=x='{x}':y=0:enable='between(n,{a},{a + p['n'] - 1})':eof_action=repeat[b{k + 1}]"); n += len(p["planos"]); k += 1
    for a, b in ([] if sin_capas else V["rangos"]):
        if a >= T0 and b <= T1:
            cmd += ["-i", f"{TRABAJO}/capas/c{a}.mov"]
            # La capa va 0,3 fotogramas ADELANTADA (2026-12-09): overlay enseña el último fotograma de la capa con tiempo ≤ al del
            # montaje, y los tiempos del montaje (concat de planos, en µs) no caen exactos en n/FPS. Con el desfase justo
            # («:.3f»: 200/30 → 6,667 s) la capa llegaba un pelo DESPUÉS y salía entera 1 fotograma tarde, desde el principio o
            # desde un cambio de plano (medido en un corte del estilo motion: capa bien, tramo 1 fotograma después).
            fc.append(f"[{n}:v]settb=AVTB,setpts=PTS-STARTPTS+({a - T0}-0.3)/{FPS}/TB[g{k}];[b{k}][g{k}]overlay=enable='between(n,{a - T0},{b - T0 - 1})':eof_action=repeat[b{k + 1}]"); n += 1; k += 1      # «repeat», no «pass»: con la capa 0,3 f adelantada, framesync la daba por acabada antes de su último fotograma y ese fotograma salía SIN gráfico (reset-dopamina, 2026-12-09); «enable» la apaga al acabar el rango
        else: assert b <= T0 or a >= T1, f"gráfico {a}-{b} partido por el tramo {i}"
    # persona por ENCIMA de los gráficos (detras.py, DETRAS en plan.py): el recorte con alfa lleva el mismo zoom y encuadre
    # que su plano (filtro_zoom con el tiempo del plano) y se pone solo en sus fotogramas. Sin trabajo/detras, nada.
    for v in ([] if sin_capas else tr):
        for pj in sorted(glob.glob(f"{TRABAJO}/detras/p{v['o']}_*.json")):
            P = json.load(open(pj)); cmd += ["-i", pj[:-5] + ".mov"]
            fc.append(f"[{n}:v]settb=AVTB,setpts=PTS-STARTPTS+{P['f0'] - v['o']}/{FPS}/TB," + color(v, f_ini=P['f0'] - v['o']) + "format=rgba," + filtro_zoom(v, P['f0'] - v['o']) +
                      f"setpts=PTS+({v['o'] - T0}-0.3)/{FPS}/TB,format=yuva420p[d{k}];[b{k}][d{k}]overlay=enable='between(n,{P['f0'] - T0},{P['f1'] - T0 - 1})':eof_action=repeat[b{k + 1}]")
            n += 1; k += 1
    fc.append(f"[b{k}]format=yuv420p[out]")
    fcf = o[:-4] + ".fc"; open(fcf, "w").write(";\n".join(fc))     # el filtro va en un archivo: en Windows no cabe en la línea de órdenes
    # el limpio lo lee Remotion fotograma a fotograma: más calidad (crf 14) y todo intra cada 1 s para buscar rápido
    enc_ = ["-c:v", "libx264", "-preset", "fast", "-crf", "14", "-g", str(FPS)] if sin_capas else ENC[enc]
    cmd += ["-/filter_complex", fcf, "-map", "[out]", "-frames:v", str(T1 - T0), *enc_, *COLOR, "-an", o + ".tmp.mp4"]
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: print("TRAMO", i, r.stderr[-2000:]); return -1
    os.replace(o + ".tmp.mp4", o); d = time.time() - t; print(f"tramo {i} ({(T1 - T0) / FPS:.0f} s de vídeo) en {d:.0f} s", flush=True); return d


orden = sys.argv[1] if len(sys.argv) > 1 else ""
if orden == "capas": capas(float(sys.argv[2]) if len(sys.argv) > 2 else 0)
elif orden == "limpio": limpio()      # estilo motion: solo el montaje limpio de los bloques (ver.py lo necesita antes de las capas)
elif orden == "tramos":
    enc = sys.argv[2] if len(sys.argv) > 2 else "auto"; par = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    if enc == "auto": enc = codificador()
    import sdr
    if sdr.asegurar(): sys.exit(3)                 # brutos HDR: antes de montar, la copia SDR de cada trozo que se usa
    # G009: si cambia el color de un tramo (LUT de un bruto Log, su intensidad o el LOOK), ese tramo se rehace solo.
    # Sin color.json (tramos de antes de G009) cuentan como «sin LUT ni look»: los que llevan brutos Log se rehacen.
    from comun import receta
    cj = f"{TRABAJO}/tramos/color.json"; ant = json.load(open(cj)) if os.path.exists(cj) else None
    rec = {str(i): "|".join([os.path.basename(look_efectivo() or "")] + sorted({receta(v["clip"]) for v in tr})) for i, tr in enumerate(V["tramos"])}
    rehechos = []
    for i, tr in enumerate(V["tramos"]):
        viejo = ant.get(str(i)) if ant is not None else "|".join([""] + sorted({"hdr" if receta(v["clip"]) == "hdr" else "" for v in tr}))
        if viejo != rec[str(i)] and os.path.exists(f"{TRABAJO}/tramos/t{i:03d}.mp4"):
            os.remove(f"{TRABAJO}/tramos/t{i:03d}.mp4"); rehechos.append(i); print(f"tramo {i}: cambia el color ({viejo or 'sin LUT'} → {rec[str(i)]}): se rehace")
    json.dump(rec, open(cj, "w"))
    ids = [int(x) for x in sys.argv[4:]] or list(range(len(V["tramos"]))); t = time.time()
    ids = list(ids) + [i for i in rehechos if i not in ids]     # los que el color obliga a rehacer entran en ESTA pasada
                                                                 # (render_todo.py pasa solo los que faltaban: iban al «intento 2»)
    with ThreadPoolExecutor(par) as ex: res = list(ex.map(lambda i: tramo(i, enc), ids))
    print(f"tramos ({enc}): {time.time() - t:.0f} s; fallos: {[i for i, r in zip(ids, res) if r == -1]}")
elif orden == "unir":
    salida = sys.argv[2]; faltan = [i for i in range(len(V["tramos"])) if not os.path.exists(f"{TRABAJO}/tramos/t{i:03d}.mp4")]
    if faltan: raise SystemExit(f"faltan tramos: {faltan}")
    open(f"{TRABAJO}/lista.txt", "w").write("".join(f"file 'tramos/t{i:03d}.mp4'\n" for i in range(len(V["tramos"]))))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TRABAJO}/lista.txt", "-i", f"{TRABAJO}/audio_final.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-bsf:v", "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1", "-c:a", "aac", "-b:a", "320k",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", salida], check=True)
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=nb_frames,width,height", "-of", "default=nw=1", salida], capture_output=True, text=True).stdout
    print(salida, " ".join(r.split()), f"(esperados {V['total']} frames)")
else: print(__doc__)
