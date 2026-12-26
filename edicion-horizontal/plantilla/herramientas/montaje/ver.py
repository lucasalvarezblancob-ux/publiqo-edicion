"""ver.py F [F ...]: compone el fotograma F del montaje (bruto + escala y encuadre) con su capa gráfica, a media resolución,
en trabajo/still/v<F>.jpg. Para comprobar ANTES de renderizar: cada texto (en el frame anterior a su palabra no debe estar;
en el de la palabra, sí), cada cifra junto a la cara, cada zoom (¿apunta a la cara o al sujeto, o a una pared?).
F = frame de salida; con mm:ss.d también vale (ver.py 4:18.2).
ver.py --lienzo [F F]: estilo motion, antes de renderizar. Pinta los gráficos de los bloques (los que toque F–F, o todos) a 320×180 y sin el presentador, 6 fotogramas por
segundo, y dice qué tramos dejan el lienzo casi vacío (motion_plan.py LIENZO). No necesita el montaje limpio."""
import glob, json, os, re, shutil, subprocess, sys
from comun import ALTO, ANCHO, COMP, ESTUDIO, FPS, SLUG, TRABAJO, fuente, video
from dinamica import CARA_Y, al_lienzo, color, con_panel, encuadre

os.makedirs(f"{TRABAJO}/still", exist_ok=True); NPX = shutil.which("npx") or "npx"; _CJ = f"{ESTUDIO}/src/videos/{SLUG}/capas.json"
GL = ["--gl=angle"] if os.name == "nt" or (os.path.exists(_CJ) and '"m_3d"' in open(_CJ, encoding="utf-8").read()) else []      # la escena 3D (m_3d) pide la GPU también en macOS
fr = lambda a: round((int(a.split(":")[0]) * 60 + float(a.split(":")[1])) * FPS) if ":" in a else int(a)


def lienzo(pide):
    """Casillas de 16×9 con detalle (diferencia de luz > 40 a 320×180) en la parte del cuadro que no tapa la tarjeta del presentador: lo mismo que se midió en las refs."""
    import cv2
    from motion_plan import LIENZO, zonas_lienzo
    items = json.load(open(_CJ, encoding="utf-8"))["items"]; paso = max(1, round(FPS / 6)); d = os.path.abspath(f"{TRABAJO}/still/lienzo")
    zs = [z for z in zonas_lienzo(items) if not z[4] and (len(pide) < 2 or z[0] < fr(pide[1]) and z[1] > fr(pide[0]))]
    if not zs: print("lienzo: ningún bloque que mirar"); return
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d); json.dump({"sin_presentador": True}, open(f"{d}/props.json", "w"))
    fs = sorted({f for z in zs for f in range(z[0], z[1], paso)})
    try: r = subprocess.run([NPX, "remotion", "render", COMP, d, "--sequence", "--image-format=jpeg", f"--scale={320 / ANCHO}", f"--frames={','.join(map(str, fs))}", f"--props={d}/props.json", *GL, "--timeout=60000"],
                            cwd=ESTUDIO, capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=580)
    except subprocess.TimeoutExpired: raise SystemExit("lienzo: Remotion lleva casi 10 min: mira menos bloques (ver.py --lienzo 2:20 2:40)")
    im = {int(re.findall(r"(\d+)\.jpe?g$", x)[0]): x for x in glob.glob(f"{d}/*.jp*g")}
    if len(im) < len(fs): raise SystemExit(f"lienzo: Remotion ha sacado {len(im)} de {len(fs)} fotogramas. {(r.stderr or r.stdout)[-400:]}")
    mm = lambda f: f"{int(f / FPS // 60)}:{f / FPS % 60:04.1f}"; tot = mal = 0
    for f0, f1, (x0, x1), _, _ in zs:
        a, b = -int(-(x0 * 16 - 0.01) // 1), int(x1 * 16 + 0.01); oc = []
        for f in range(f0, f1, paso):
            g = cv2.resize(cv2.imread(im[f], cv2.IMREAD_GRAYSCALE), (320, 180), interpolation=cv2.INTER_AREA).astype(int).reshape(9, 20, 16, 20)[:, :, a:b]; oc.append(float((g.max((1, 3)) - g.min((1, 3)) > 40).mean()))
        i = 0
        while i < len(oc):
            j = i
            while j < len(oc) and oc[j] < LIENZO["casillas"]: j += 1
            n = min(j * paso, f1 - f0) - i * paso; mal += n
            if n > LIENZO["seguido"] * FPS: print(f"AVISO LIENZO: {mm(f0 + i * paso)}-{mm(f0 + i * paso + n)}: {n / FPS:.1f} s con el {100 * sum(oc[i:j]) / (j - i):.0f} % del lienzo ocupado (mínimo, {100 * LIENZO['casillas']:.0f} %): agranda lo que hay, adelanta lo que viene o acorta el bloque. Míralo: ver.py {f0 + (i + j) // 2 * paso}")
            i = j + 1
        tot += f1 - f0
    print(f"lienzo: {len(zs)} bloques, {len(fs)} fotogramas mirados; casi vacío {mal / FPS:.1f} s de {tot / FPS:.1f}")


if sys.argv[1:2] == ["--lienzo"]: lienzo(sys.argv[2:]); sys.exit()
vid = video(); rangos = json.load(open(f"{TRABAJO}/video.json"))["rangos"]
for arg in sys.argv[1:]:
    F_ = fr(arg)
    v = next(v for v in vid if v["o"] <= F_ < v["o"] + v["n"]); k = F_ - v["o"]
    if v.get("t"): z = v["z1"] + (v["z0"] - v["z1"]) * max(0, 1 - k / v["t"]) ** 3
    else: z = v["z0"] + (v["z1"] - v["z0"]) * k / max(v["n"], 1)
    t = (v["in"] + k * v["speed"]) / FPS; w, h, x, y = encuadre(z, v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", CARA_Y))
    png = os.path.abspath(f"{TRABAJO}/still/s{F_}.png"); sal = f"{TRABAJO}/still/v{F_}.jpg"
    ent, pre = fuente(v["clip"], t); base = ["ffmpeg", "-nostdin", "-v", "error", "-y", *ent]
    pre += color(v, k)          # el fail (FALLOS) y el aparte (APARTES), sin color, como en el render
    mas, cad = con_panel(v, k, f"[0:v]{pre}{al_lienzo(v)}scale={w}:{h},crop={ANCHO}:{ALTO}:{x}:{y}"); base += mas
    capa = any(a <= F_ < b for a, b in rangos)
    if capa:
        if os.path.exists(png): os.remove(png)
        # con tope de tiempo: un Remotion colgado no puede bloquear la sesión (el parón de 2 h 40 min de alimentacion)
        try: r = subprocess.run([NPX, "remotion", "still", COMP, png, f"--frame={F_}", *GL, "--scale=0.5", "--timeout=60000"], cwd=ESTUDIO, capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=240)
        except subprocess.TimeoutExpired: r = None; print("AVISO: Remotion lleva 4 min sin sacar el fotograma: colgado (¿una fuente que no carga? quita los gráficos del creador para acotarlo)")
        if not os.path.exists(png): print("AVISO: Remotion no ha sacado la capa; va sin gráficos.", ((r.stderr or r.stdout)[-300:] if r else "")); capa = False
    if capa:
        fc = f"{cad},scale={ANCHO // 2}:{ALTO // 2}[b];[b][{2 if mas else 1}:v]overlay"
        subprocess.run([*base, "-i", png, "-filter_complex", fc, "-frames:v", "1", "-q:v", "3", sal], check=True)
    else:
        subprocess.run([*base, "-filter_complex", f"{cad},scale={ANCHO // 2}:{ALTO // 2}", "-frames:v", "1", "-q:v", "3", sal], check=True)
    print(F_, v["clip"], f"{t:.2f} s del bruto", "x", round(z, 3), "recurso" if v["b"] else "con panel" if mas else "", "->", sal)
