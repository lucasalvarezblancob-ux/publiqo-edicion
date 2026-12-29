"""revisar_final.py ../AAAA-MM-DD_<slug>.mp4: repasa el vídeo YA EXPORTADO contra su plan, fotograma a fotograma (desde out/<slug>/, tras `unir`).
Busca lo que ningún paso anterior ve, porque solo existe en el archivo final:
  DESTELLO  un plano de 1 a 12 fotogramas: se ve como un parpadeo      NEGRO    fotogramas sin imagen y sin gráfico que los pida
  QUIETO    la imagen parada 8 fotogramas o más, sin gráfico encima    FRANJA   un borde negro que no es del bruto entero
  CORTE     un cambio de clip que cae en otro fotograma que en el plan (un tramo viejo que no se rehízo)
  AUDIO     −14 LUFS ±1, pico, silencios de más de 1 s y si dura lo mismo que la imagen
Deja los sospechosos en trabajo/revisar_final.jpg (2 fotogramas antes, los suyos y 2 después): SE MIRAN, no se corrigen a ciegas. No cambia nada.
Por qué: en 10 referencias quedan fotogramas negros o sueltos que nadie vio, y en casa-creadores v2 el título se apagaba 2 fotogramas antes del
corte (2026-12-26). Avisos falsos: 0 en reset-dopamina v2 y 1 de 5 en casa-creadores v2 (un plano oscuro de verdad). Tarda 24 s en 3 min a 1440p y 3 min en
23 min a 1080p; en 4K, unas cuatro veces más: si hay copia a 1080p de ese mismo montaje, vale."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
from comun import CAPAS_JSON, F, FPS, TRABAJO

W, H = 192, 108
if len(sys.argv) < 2 or not os.path.exists(sys.argv[1]): raise SystemExit("Uso: revisar_final.py ../AAAA-MM-DD_<slug>.mp4")
MP4 = sys.argv[1]; mm = lambda f: f"{int(f / FPS // 60)}:{f / FPS % 60:05.2f}"
V = json.load(open(f"{TRABAJO}/video.json")); planos = [v for t in V["tramos"] for v in t]; total = V["total"]
items = json.load(open(CAPAS_JSON, encoding="utf-8"))["items"] if os.path.exists(CAPAS_JSON) else []
s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,nb_frames,avg_frame_rate,duration,color_space,width,height", "-of", "json", MP4], capture_output=True, text=True).stdout)["streams"]
v = next(x for x in s if x["codec_type"] == "video"); a = next((x for x in s if x["codec_type"] == "audio"), None); n = int(v["nb_frames"]); num, den = map(int, v["avg_frame_rate"].split("/"))
print(f"{v['width']}x{v['height']}, {num / den:.3f} fps, {n} fotogramas ({mm(n)}), color {v.get('color_space')}"); mal = []
if n != total: mal.append(f"LARGO: el archivo tiene {n} fotogramas y el plan {total}")
if abs(num / den - FPS) > 0.01: mal.append(f"FPS: {num / den:.3f}, y el proyecto va a {FPS}")
if v.get("color_space") != "bt709": mal.append(f"COLOR: la etiqueta es {v.get('color_space')}, no bt709")
if not a: mal.append("AUDIO: no lleva pista de sonido")
elif abs(float(a["duration"]) - n / FPS) > 0.1: mal.append(f"AUDIO: dura {float(a['duration']):.2f} s y la imagen {n / FPS:.2f}")


def trozo(ab):      # entra a una décima del fotograma pedido: medio fotograma antes, ffmpeg devuelve el anterior y todo sale corrido uno
    a0, b0 = ab
    o = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "4", *(["-ss", f"{(a0 + 0.1) / FPS:.5f}"] if a0 else []), "-i", MP4, "-an", "-frames:v", str(b0 - a0), "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, H, W)


def sonido():
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", MP4, "-vn", "-af", "silencedetect=n=-50dB:d=1,ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    fin = r[r.rindex("Summary:"):]; return float(re.search(r"I:\s+(-?[\d.]+)", fin)[1]), float(re.search(r"Peak:\s+(-?[\d.]+)", fin)[1]), [(float(x), float(y)) for x, y in re.findall(r"silence_start: (-?[\d.]+)[\s\S]*?silence_duration: ([\d.]+)", r)]


k = max(1, min(8, n // 900)); lim = [round(i * n / k) for i in range(k + 1)]
with ThreadPoolExecutor(5) as ex:
    au = ex.submit(sonido) if a else None; x = np.concatenate(list(ex.map(trozo, zip(lim, lim[1:])))); lufs, pico, calla = au.result() if a else (-14, -1, [])
if len(x) != n: raise SystemExit(f"solo se han podido leer {len(x)} de {n} fotogramas: el archivo está dañado o a medio escribir")
d = np.zeros(n); alto = np.zeros(n)
for i in range(n):
    alto[i] = np.percentile(x[i], 99)
    if i: d[i] = cv2.absdiff(x[i], x[i - 1]).mean()
graf = np.zeros(n + 1, bool)      # con un gráfico encima no se juzga la imagen
for it in items: graf[max(0, it["f0"] - 1):it["f1"]] = True
def tramos(b, minimo):
    b = np.r_[False, b, False]; c = np.flatnonzero(b[1:] != b[:-1]); return [(p, q - p) for p, q in zip(c[::2], c[1::2]) if q - p >= minimo]
ve = [f for f in range(1, n) if d[f] > 14 and d[f] > 2.5 * max(d[f - 1], 1) and (f + 1 == n or d[f] > 2.5 * max(d[f + 1], 1))]      # cortes que se ven: un salto que no traen los de al lado (un barrido no lo es)
plan = {p["o"] for p in planos}; ver = []
for p, q in zip(ve, ve[1:]):
    if q - p <= F(0.4): ver.append((p, q - p)); mal.append(f"DESTELLO: {mm(p)}, un plano de {q - p} fotogramas" + ("" if p in plan and q in plan else " que no está en el plan (¿un gráfico que se va antes del corte?)"))
for p, q in tramos((alto < 40) & ~graf[:n], 1): ver.append((p, q)); mal.append(f"NEGRO: {mm(p)}, {q} fotogramas")
for p, q in tramos((d < 0.05) & ~graf[:n] & (np.arange(n) > 0), 8): ver.append((p, q)); mal.append(f"QUIETO: {mm(p)}, {q} fotogramas con la imagen parada")
for nom, borde, dentro in (("arriba", x[:, :2], x[:, 8:20]), ("abajo", x[:, -2:], x[:, -20:-8]), ("a la izquierda", x[:, :, :2], x[:, :, 8:20]), ("a la derecha", x[:, :, -2:], x[:, :, -20:-8])):
    for p, q in tramos((borde.max((1, 2)) <= 20) & (dentro.mean((1, 2)) > 45) & ~graf[:n], 3): ver.append((p, q)); mal.append(f"FRANJA negra {nom}: {mm(p)}, {q} fotogramas")
for p, q in zip(planos, planos[1:]):
    f = q["o"]
    if p["clip"] == q["clip"] or f in ve or any(abs(f - g) <= 6 and g in plan for g in ve): continue
    if (g := next((g for g in ve if abs(g - f) <= 6), None)): ver.append((min(f, g), abs(g - f))); mal.append(f"CORTE: el cambio a {q['clip']} tocaba en {mm(f)} y se ve {abs(g - f)} fotogramas {'después' if g > f else 'antes'}: borra trabajo/tramos y rehaz ese tramo")
if abs(lufs + 14) > 1: mal.append(f"AUDIO: {lufs:.1f} LUFS, y va a −14")
if pico > -0.5: mal.append(f"AUDIO: pico de {pico:.1f} dBTP: puede crujir")
for t, q in calla: mal.append(f"SILENCIO: {mm(t * FPS)}, {q:.1f} s sin nada" + (" (el final)" if t + q > n / FPS - 0.3 else ""))
print(f"{len(ve)} cortes a la vista; sonido {lufs:.1f} LUFS, pico {pico:.1f} dBTP"); print("\n".join(mal) or "Nada raro.")
if ver:
    filas = [np.hstack([x[min(max(p + o, 0), n - 1)] for o in (-2, -1, 0, q // 2, q - 1, q, q + 1)]) for p, q in ver[:40]]
    for fl, (p, _) in zip(filas, ver): cv2.putText(fl, mm(p), (4, 14), 0, 0.45, 0, 3); cv2.putText(fl, mm(p), (4, 14), 0, 0.45, 255, 1)
    cv2.imwrite(f"{TRABAJO}/revisar_final.jpg", np.vstack(filas)); print(f"MÍRALOS en {TRABAJO}/revisar_final.jpg: dos fotogramas de antes, tres suyos y dos de después")
