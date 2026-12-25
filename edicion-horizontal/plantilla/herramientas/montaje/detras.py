"""detras.py: TEXTO POR DETRÁS DE LA PERSONA (Nil OGT: el «24%» que se tumba detrás de la mano, las estrellas Michelin y
las franjas de vídeo por detrás de él). Desde out/<slug>/, después de paso3_plan.py y antes de paso4_render.py tramos.

En plan.py:  DETRAS = [(ancla, segundos), ...]   tramos del montaje en los que la PERSONA va por encima de los gráficos
             (los gráficos de ese momento —GOLPES, DATOS, CONTADORES, PROPIOS…— se piden como siempre).
Dos colocaciones del texto: AL LADO de la persona (de serie: el golpe grande se coloca solo donde ella tapa ≤ 15 %, Nil) o
CENTRADO detrás de la cabeza, a todo el ancho ({"detras": "centro"} en el golpe: Rubén Holgado «TITANIC», «SUBJECT 6»).
Cuándo usarlo y cuándo no: base/preferencias.md → Marca y estilo → «Texto por detrás de la persona».
Qué hace: recorta a la persona fotograma a fotograma desde el bruto (rembg; modelo DETRAS_MODELO, de serie
birefnet-general-lite: borde limpio en pelo, orejas y manos, ~3 s por fotograma; "u2net_human_seg" es 10× más rápido pero
deja halo y se come brazos, y es la reserva si el otro no se puede bajar) y la guarda con alfa en trabajo/detras/p<o>_<f0>.mov + .json. paso4_render.py le aplica el MISMO
zoom y encuadre que al plano y la pone encima de las capas solo en esos fotogramas: el texto queda detrás de ella.
  detras.py           -> recorta lo que falte (reanudable; ~3 s por fotograma en CPU: 2–3 min por cada tramo de 2 s)
  (al acabar coloca el golpe grande con la silueta —altura, lado y tamaño— y mide cuánto tapa la persona cada texto:
   avisa si pasa del 15 %: «AVISO DETRÁS»)
  detras.py hoja      -> trabajo/detras/hoja_N.jpg: la máscara sobre el plano cada 3 fotogramas. MIRARLAS: pelo, manos.
Sin DETRAS en plan.py no hace nada y el montaje sale como siempre. El tramo se alarga solo
hasta cubrir entero el golpe que lleva; si cambias el plan, se rehace lo que cambie y se borra lo que sobre."""
import json, os, subprocess, sys, tempfile
import numpy as np, cv2
from comun import FPS, TRABAJO, Linea, ajuste, bruto, fuente
import plan

D = f"{TRABAJO}/detras"; os.makedirs(D, exist_ok=True)
TRAMOS = getattr(plan, "DETRAS", [])
if not TRAMOS: print("Sin DETRAS en plan.py: nada que hacer."); sys.exit(0)
V = json.load(open(f"{TRABAJO}/video.json")); L = Linea()
planos = [v for tr in V["tramos"] for v in tr]


def _tramos():
    """[(g0, g1)] de cada tramo DETRAS, ALARGADO hasta cubrir entero cada golpe que lo pisa. Por qué (Lucas, 2026-12-14,
    prueba «MÁS EXTREMA»: «hay un segundo al final que el texto se pone encima de la cara»): paso3 lleva el final del golpe
    al corte (2,3 s → 2,37 s) y el recorte acababa 2 fotogramas antes: esos 2 fotogramas el texto tapaba la cara. Un texto
    por detrás lo está TODO lo que dura. Tope de 1,5 s por lado (más es un despiste del plan: lo avisa comprobar())."""
    from comun import CAPAS_JSON
    try: items = json.load(open(CAPAS_JSON, encoding="utf-8"))["items"]
    except (OSError, ValueError, KeyError): items = []
    r = []
    for a, d in TRAMOS:
        g0 = L.ancla(a); g1 = g0 + int(round(d * FPS)); tope = int(round(1.5 * FPS))
        for it in items:
            if it.get("t") == "golpe" and it["f0"] < g1 and it["f1"] > g0:
                g0, g1 = max(min(g0, it["f0"]), g0 - tope), min(max(g1, it["f1"]), g1 + tope)
        r.append((g0, g1))
    return r


def trozos():
    """(plano, f0, f1) de montaje para cada tramo DETRAS, partido por planos (solo planos del bruto, no recursos fijos)."""
    for g0, g1 in _tramos():
        for v in planos:
            a0, a1 = max(g0, v["o"]), min(g1, v["o"] + v["n"])
            if a0 < a1: yield v, a0, a1


def recortar(v, f0, f1):
    base = f"{D}/p{v['o']}_{f0}"
    if os.path.exists(base + ".json"):      # hecho… si es el MISMO trozo (si el plan cambió su final, se rehace)
        try: P = json.load(open(base + ".json"))
        except ValueError: P = {}
        if P.get("f1") == f1 and P.get("clip") == v["clip"] and os.path.exists(base + ".mov"): return
    from rembg import new_session, remove
    modelo = ajuste("DETRAS_MODELO", "birefnet-general-lite")
    try: ses = new_session(modelo)
    except Exception as e:      # sin red la primera vez (el modelo se baja una vez, 224 MB): el de antes, que suele estar ya
        print(f"AVISO DETRÁS: no se pudo cargar el modelo {modelo} ({str(e)[:120]}): se usa u2net_human_seg (borde peor: mira la hoja)")
        modelo = "u2net_human_seg"; ses = new_session(modelo)
    lado = 960 if modelo.startswith("u2net") else 1280
    t = (v["in"] + (f0 - v["o"]) * v["speed"]) / FPS; n = f1 - f0
    ent, pre = fuente(v["clip"], t, n * v["speed"] / FPS, exigir=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-vf", (pre or "") + f"setpts=(PTS-STARTPTS)/{v['speed']},fps={FPS}",
                        "-frames:v", str(n), f"{tmp}/f%05d.png"], check=True)
        fs = sorted(x for x in os.listdir(tmp) if x.startswith("f"))
        for k, nm in enumerate(fs):
            img = cv2.imread(f"{tmp}/{nm}"); h, w = img.shape[:2]
            peq = cv2.resize(img, (lado, int(lado * h / w)), interpolation=cv2.INTER_AREA)
            m = np.array(remove(cv2.cvtColor(peq, cv2.COLOR_BGR2RGB), session=ses, only_mask=True))
            m = cv2.GaussianBlur(cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), max(1.5, w / 1600))
            cv2.imwrite(f"{tmp}/r{k:05d}.png", np.dstack([img, m]))
            print(f"\r  p{v['o']}: {k + 1}/{len(fs)}", end="", flush=True)
        print()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{tmp}/r%05d.png", "-c:v", "prores_ks",
                        "-profile:v", "4444", "-pix_fmt", "yuva444p10le", base + ".mov"], check=True)
    json.dump({"o": v["o"], "f0": f0, "f1": f1, "clip": v["clip"], "modelo": modelo}, open(base + ".json", "w"))


def hoja():
    for i, (v, f0, f1) in enumerate(trozos()):
        base = f"{D}/p{v['o']}_{f0}"
        if not os.path.exists(base + ".mov"): continue
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base + ".mov", "-vf", "select='not(mod(n\\,3))',scale=480:-2",
                            "-fps_mode", "vfr", "-pix_fmt", "rgba", f"{tmp}/h%04d.png"], check=True)
            cel = []
            for nm in sorted(os.listdir(tmp)):
                im = cv2.imread(f"{tmp}/{nm}", cv2.IMREAD_UNCHANGED); a = im[:, :, 3:4] / 255.0
                fondo = np.zeros_like(im[:, :, :3]); fondo[:] = (180, 60, 220)          # magenta: lo que NO es persona
                cel.append((im[:, :, :3] * a + fondo * (1 - a)).astype(np.uint8))
            if cel:
                filas = [np.hstack(cel[k:k + 6] + [np.zeros_like(cel[0])] * (6 - len(cel[k:k + 6]))) for k in range(0, len(cel), 6)]
                cv2.imwrite(f"{D}/hoja_{i}.jpg", np.vstack(filas)); print(f"{D}/hoja_{i}.jpg")


def _mascara(base, fr):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-vf", f"select=eq(n\\,{fr})", "-frames:v", "1", "-pix_fmt", "rgba", f"{tmp}/m.png"], check=True)
        m = cv2.imread(f"{tmp}/m.png", cv2.IMREAD_UNCHANGED)
    return None if m is None else m[:, :, 3]


def colocar():
    """El golpe grande que DETRAS colocó solo (paso3: al lado de la cara) se AFINA con la silueta recortada: se prueban
    alturas (abajo como la base, o junto a la cabeza como Nil, del 47 al 74 % del alto), lados y tamaños, y se queda el más
    GRANDE en que la persona tapa ≤ 15 % (y ninguna letra más del 40 %) en el primer, el central y el último fotograma (algo de tapado da la profundidad:
    se prefiere 3–12 %). Por qué (Windows, banco v4.35): abajo están los hombros y el torso, mucho más anchos que la cara,
    y «TIESOS» quedaba tapado al 51 %; a la altura de la cabeza, al 1 %. Reescribe capas.json; no toca lo puesto a mano."""
    from comun import CAPAS_JSON, ANCHO as AW, ALTO as AH, caja_texto
    from dinamica import encuadre
    C = json.load(open(CAPAS_JSON, encoding="utf-8")); cambia = False
    for it in C["items"]:
        if it["t"] != "golpe" or not it.get("detras_auto"): continue
        # las máscaras de TODOS los trozos que pisa el texto, cada una con el encuadre de su plano: un golpe que cruza un
        # corte de escala se colocaba una vez por plano y mandaba el último, sin mirar el primero (prueba del 2026-12-14)
        ms = []
        for v, f0, f1 in trozos():
            base = f"{D}/p{v['o']}_{f0}.mov"
            if not os.path.exists(base) or it["f1"] <= f0 or it["f0"] >= f1: continue
            a0, a1 = max(f0, it["f0"]), min(f1, it["f1"]) - 1
            enc = encuadre(v["z1"], v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", 0.5)) if v["z1"] != 1 else (AW, AH, 0, 0)
            ms += [(m, *enc) for m in (_mascara(base, k - f0) for k in sorted({a0, (a0 + a1) // 2, a1})) if m is not None]
        if not ms: continue
        def celda(m, enc, x0, y0, x1, y1):
            bh, bw = m.shape; w_, h_, x_, y_ = enc
            X0, X1 = [int((sx * AW + x_) * bw / w_) for sx in (x0, x1)]; Y0, Y1 = [int((sy * AH + y_) * bh / h_) for sy in (y0, y1)]
            return m[max(0, Y0):max(0, Y1), max(0, X0):max(0, X1)]
        def tapa(prueba):
            peor = 0.0
            for m, *enc in ms:
                tap = tot = 0
                for cj in caja_texto(prueba):
                    r = celda(m, enc, *cj); tap += (r > 128).sum(); tot += max(1, r.size)
                peor = max(peor, tap / max(tot, 1))
            return peor
        lineas = str(it.get("txt", "")).split("|"); nl, nc = len(lineas), max(2, max(len(l) for l in lineas))
        def letra(prueba):
            """La letra MÁS tapada (0-1): la caja partida en una celda por letra. Con ≤ 15 % del total tapado, la cabeza
            podía tapar una letra entera («DÍA DE|CARRERA» se leía «ARRERA» y, en Inter Tight, «CAR·ERA»; prueba del 2026-12-14):
            ninguna pasa del 40 %. Se mide en la franja donde está la letra (el 70 % central del renglón), no en el interlineado."""
            peor = 0.0
            for m, *enc in ms:
                for (x0, y0, x1, y1) in caja_texto(prueba):
                    for i in range(nl):
                        for j in range(nc):
                            r = celda(m, enc, x0 + (x1 - x0) * j / nc, y0 + (y1 - y0) * (i + 0.15) / nl, x0 + (x1 - x0) * (j + 1) / nc, y0 + (y1 - y0) * (i + 0.85) / nl)
                            if r.size: peor = max(peor, float((r > 128).mean()))
            return peor
        mejor = None; alto0 = it["alto"]
        for y in (it.get("y", 0.1), 0.2, 0.3, 0.42):
            alto = max(alto0, 0.3)
            while alto >= 0.1:
                cj = caja_texto({**it, "alto": alto, "x": 0.5, "y": y})[0]; w = cj[2] - cj[0]
                if cj[1] >= 0.04:
                    for x in np.arange(w / 2 + 0.04, 1 - w / 2 - 0.04 + 1e-6, 0.01):
                        c = tapa({**it, "alto": alto, "x": float(x), "y": y})
                        if c <= 0.15 and letra({**it, "alto": alto, "x": float(x), "y": y}) <= 0.4:
                            nota = (alto, -abs(c - 0.075))      # lo más grande; a igualdad, con algo de tapado (profundidad)
                            if mejor is None or nota > mejor[0]: mejor = (nota, round(float(x), 3), y, round(alto, 3), c)
                alto *= 0.92
                if mejor and mejor[0][0] > alto: break
        if mejor:
            _, it["x"], it["y"], it["alto"], c = mejor; cambia = True
            print(f"DETRAS: «{it.get('txt')}» a x {it['x']}, y {it['y']}, alto {it['alto']} (la persona tapa el {100 * c:.0f} %)")
        else: print(f"AVISO DETRÁS: «{it.get('txt')}» no encuentra sitio con ≤ 15 % tapado: pon x/y/alto a mano en GOLPES")
    if cambia: json.dump(C, open(CAPAS_JSON, "w", encoding="utf-8"), ensure_ascii=False)


def comprobar():
    """¿Se lee el texto? Banco de pruebas (2026-11-24): un golpe normal centrado detrás de Reino solo dejaba ver «DET».
    Mide qué parte de la caja de cada texto que coincide con un tramo DETRAS tapa la persona (en su fotograma central) y
    avisa si pasa del 50 %: hazlo más grande ("alto": 0.3 en GOLPES) o muévelo para que asome por los lados."""
    from comun import CAPAS_JSON, ANCHO as AW, ALTO as AH, caja_texto
    from dinamica import encuadre
    C = json.load(open(CAPAS_JSON, encoding="utf-8")); malos = 0
    # un texto que pisa un tramo DETRAS tiene que caber ENTERO en él: lo que sobresale va por DELANTE de la persona
    for g0, g1 in _tramos():
        for it in C["items"]:
            if it["t"] in ("oscurecer", "destello") or it["f1"] <= g0 or it["f0"] >= g1 or (it["f0"] >= g0 and it["f1"] <= g1): continue
            malos += 1; print(f"AVISO DETRÁS: «{it.get('txt') or it.get('grande') or it['t']}» ({it['f0']}-{it['f1']}) se sale del tramo DETRAS ({g0}-{g1}): esos fotogramas va por DELANTE de la persona. Alarga el tramo en DETRAS o acorta el texto")
    for v, f0, f1 in trozos():
        base = f"{D}/p{v['o']}_{f0}.mov"
        if not os.path.exists(base): continue
        for it in C["items"]:
            if it["t"] in ("oscurecer", "destello") or it["f1"] <= f0 or it["f0"] >= f1: continue
            fr = (max(f0, it["f0"]) + min(f1, it["f1"])) // 2 - f0
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-vf", f"select=eq(n\\,{fr})", "-frames:v", "1", "-pix_fmt", "rgba", f"{tmp}/m.png"], check=True)
                m = cv2.imread(f"{tmp}/m.png", cv2.IMREAD_UNCHANGED)
            if m is None: continue
            a = m[:, :, 3]; bh, bw = a.shape; w, h, x, y = encuadre(v["z1"], v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", 0.5)) if v["z1"] != 1 else (bw * AW / bw, bh * AH / bh, 0, 0)
            tap = tot = 0
            for (x0, y0, x1, y1) in caja_texto(it):
                X0, X1 = [int((sx * AW + x) * bw / w) for sx in (x0, x1)]; Y0, Y1 = [int((sy * AH + y) * bh / h) for sy in (y0, y1)]
                r = a[max(0, Y0):max(0, Y1), max(0, X0):max(0, X1)]; tap += (r > 128).sum(); tot += max(1, r.size)
            fr_tap = tap / max(tot, 1)
            print(f"  «{it.get('txt') or it.get('hasta') or it['t']}» ({it['t']}): la persona tapa el {100 * fr_tap:.0f} % de su caja")
            if it.get("detras") == "centro":      # a todo el ancho detrás de la cabeza: se lee por los extremos
                ext = []
                for (x0, y0, x1, y1) in caja_texto(it):
                    for xa, xb in ((x0, x0 + 0.22 * (x1 - x0)), (x1 - 0.22 * (x1 - x0), x1)):
                        X0, X1 = [int((sx * AW + x) * bw / w) for sx in (xa, xb)]; Y0, Y1 = [int((sy * AH + y) * bh / h) for sy in (y0, y1)]
                        r = a[max(0, Y0):max(0, Y1), max(0, X0):max(0, X1)]; ext.append((r > 128).sum() / max(1, r.size))
                if fr_tap > 0.55 or max(ext, default=0) > 0.25:
                    malos += 1; print(f"AVISO DETRÁS (centro): la persona tapa el {100 * fr_tap:.0f} % y un extremo el {100 * max(ext, default=0):.0f} %: tiene que tapar ≤ 55 % y dejar libres los dos extremos (≤ 25 %): más ancho, más arriba (a la altura de la cabeza, no del torso) o al lado")
            elif fr_tap > 0.15: malos += 1; print(f"AVISO DETRÁS: la persona tapa más del 15 % (Nil: solo la mano pasa por delante): a un lado (DETRAS lo coloca solo si no hay x) o más pequeño")
    return malos


if len(sys.argv) > 1 and sys.argv[1] == "hoja": hoja()
else:
    # recortes de un plan anterior (otro principio u otro plano): fuera, que paso4_render.py pone encima todo lo que haya
    vivos = {f"p{v['o']}_{f0}" for v, f0, f1 in trozos()}
    for f in os.listdir(D):
        if f.startswith("p") and f.rsplit(".", 1)[-1] in ("json", "mov") and f.rsplit(".", 1)[0] not in vivos: os.remove(f"{D}/{f}")
    for v, f0, f1 in trozos():
        if v.get("entero"): raise SystemExit(f"DETRAS: {f0}-{f1} cae en {v['clip']}, que sale «entero»: ahí la persona no se puede poner por delante del texto. Quita uno de los dos")
        if v.get("b"): print(f"AVISO: {f0}-{f1} cae en un recurso ({v['clip']}): se recorta igual; si no sale nadie, quítalo de DETRAS");
        recortar(v, f0, f1)
    colocar()
    comprobar()
    print("Hecho. Mira las hojas: detras.py hoja")
