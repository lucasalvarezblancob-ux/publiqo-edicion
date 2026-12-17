# primera-salida-bici — construye la pista de voz (voz.wav) y montaje.json (tramos + palabras en tiempo del edit).
# Uso: herramientas/.venv/bin/python estudio/src/videos/primera-salida-bici/montar.py <carpeta wav 48k mono por clip> <carpeta json Scribe por clip>
# Cada tramo: (id, clip, desde, hasta) en s del BRUTO; None en clip = hueco sin voz (solo música; dur = hasta).
# Cortes medidos con la energía del audio (ventanas de 20 ms): cada borde cae en el punto más bajo entre dos palabras.
import json, sys, os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
WAV, TX = sys.argv[1], sys.argv[2]
AQUI = os.path.dirname(os.path.abspath(__file__)); PUB = os.path.join(AQUI, "../../../public/primera-salida-bici")
TRAMOS = [
 ("hook", "1182", 0.16, 3.70),      # Acompáñame en mi primera ruta en bici. — ¡Vamos a matarlo! (Stefan)
 ("rafaga1", None, 0, 2.2),         # música: tres planos rodando
 ("recta", "1183", 1.22, 2.56),     # Bueno, primera recta. (Stefan)
 ("alma", "1183", 3.46, 6.14),      # Y ya no puedo con mi alma. (Lucas) — Y ya está llorando. (Stefan)
 ("matando", "1183", 10.38, 12.62), # me está matando. No aguanto ya. (Lucas)
 ("sensaciones", "1184", 1.28, 2.40), # ¿Qué tal? ¿Sensaciones? (Stefan)
 ("seis", "1184", 2.96, 4.16),      # Llevamos seis y medio.
 ("ritmo", "1184", 4.92, 8.70),     # Este hombre me ha llevado a ritmo bueno y madre mía, ¿eh?
 ("grupeta", "1184", 10.79, 13.98), # ritmo oficial de grupeta. Treinta, treinta y dos por hora (Stefan)
 ("amigos", "1184", 16.61, 20.50),  # Tener amigos que crean tanto en ti como para que en la primera te lleven así,
 ("malo", "1184", 20.80, 22.36),    # no sé si es bueno o es malo, ¿eh?
 ("buenisimo", "1184", 22.92, 23.48), # Buenísimo (Stefan)
 ("aprieta", "1186", 21.90, 24.00), # Aprieta esa piernecita. Vamos, vamos, vamos, vamos. (Stefan, grabando a Lucas de espaldas)
 ("lento", "1186", 28.06, 29.16),   # Va un poco lento, chicos, ¿eh? (Stefan)
 ("gel", "1185", 3.33, 6.70),       # Me estoy metiendo un gel. Se me está medio subiendo el cuádriceps,
 ("mirad", "1185", 7.68, 8.04),     # mirad,
 ("nave", "1185", 8.88, 14.30),     # esto es una nave espacial, ¿eh? Muchas gracias a Trek Barcelona Centre porque es una locura lo que me han dado.
 ("patitas", "1185", 15.37, 18.36), # La bici es top. Lo que falla aquí son las patitas, (Stefan; gira la cámara a las piernas de Lucas)
 ("maquina", "1185", 20.03, 21.50), # Será una máquina, dadle tiempo. (Stefan)
 ("rafaga2", None, 0, 2.1),         # música: tres planos por el pinar
 ("km34", "1246", 2.70, 4.25),      # Llevamos ya treinta y cuatro kilómetros.
 ("encantando", "1246", 5.24, 9.85),# La verdad es que me está encantando este deporte. O sea que vais a ver muchísimo contenido
 ("tipo", "1246", 10.12, 10.80),    # de este tipo.
 ("escucha", "1250", 3.84, 7.00),   # ahora que no me escucha Lucas, que por primera vez va adelante y en solitario, (Stefan)
 ("verdad", "1250", 7.50, 8.88),    # la verdad que ha cumplido. (un solo tramo: la pausa entre "que" y "ha" es de 0,14 s)
 ("aprobado", "1250", 13.22, 14.80),# Así que le vamos a dar un aprobado, ¿vale?
 ("acabado", "1251", 4.02, 7.14),   # Bueno, ya hemos acabado. Hemos hecho unos cuarenta y dos kilómetros. ¿Cómo me has visto, Stefan?
 ("primeravez", "1251", 14.33, 15.42), # para ser la primera vez, (Stefan)
 ("ironman", "1251", 15.77, 21.92), # muy bien. Le he dado caña, ¿eh? — Bueno, pues a seguir y nada, a prepararse el medio Ironman. Chao, chao. — Chao.
]
COLA = 0.5
# Scribe: arreglos de texto (clip, palabra, inicio redondeado) → palabra en pantalla
ARREGLOS = {("1185", "Sentra"): "Centre", ("1185", "darle"): "dadle", ("1184", "Treinta,"): "30,", ("1184", "dos"): "32", ("1246", "cuatro"): "34",
            ("1251", "dos"): "42", ("1251", "Chao,"): "Chao,", ("1182", "matarlo"): "matarlo!", ("1182", "Vamos"): "¡Vamos"}
QUITAR = {("1184", "treinta"), ("1184", "y", 13.28), ("1246", "treinta"), ("1246", "y", 3.40), ("1251", "cuarenta"), ("1251", "y", 5.40)}  # cifras: "32", "34", "42" en una palabra
SR = 48000; OBJ = -17.0
sos = butter(2, 80, "hp", fs=SR, output="sos")
cache = {}
def wav(n):
    if n not in cache:
        y, sr = sf.read(f"{WAV}/{n}.wav"); assert sr == SR; cache[n] = sosfilt(sos, y)
    return cache[n]
def limitar(y, techo=10 ** (-3 / 20), v=int(0.004 * SR)):
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    env = maximum_filter1d(np.abs(y), 2 * v + 1); g = uniform_filter1d(np.minimum(1.0, techo / np.maximum(env, 1e-9)), v)
    return y * g, int((g < 0.999).sum())
# ganancia fija POR CLIP (no por tramo: dentro de un clip hablan los dos y el nivel relativo es el natural del bruto)
GAN = {}
for clip in sorted({t[1] for t in TRAMOS if t[1]}):
    trozos = [wav(clip)[int(a * SR):int(b * SR)] for _, c, a, b in TRAMOS if c == clip]
    y = np.concatenate(trozos); fr = [20 * np.log10(np.sqrt(np.mean(y[i:i + 1920] ** 2)) + 1e-9) for i in range(0, len(y) - 1920, 1920)]
    GAN[clip] = float(np.clip(OBJ - np.percentile(fr, 90), -8, 10))
pista = []; segs = []; palabras = []; t = 0.0
FPS = 30
for id_, clip, a, b in TRAMOS:
    if clip is None:
        n = int(round(b * FPS)) * SR // FPS; pista.append(np.zeros(n)); segs.append({"id": id_, "clip": None, "a": 0, "b": b, "t": round(t, 4)}); t += n / SR; continue
    n = int(round((b - a) * FPS)) * SR // FPS  # cada tramo dura fotogramas enteros: imagen y voz no se desplazan
    b = a + n / SR
    y = wav(clip)[int(round(a * SR)):][:n].copy(); g = GAN[clip]; y *= 10 ** (g / 20)
    y, tocadas = limitar(y)
    k = int(0.015 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k)
    pista.append(y); segs.append({"id": id_, "clip": clip, "a": a, "b": round(b, 4), "t": round(t, 4), "ganancia_db": round(g, 1), "limitadas": tocadas})
    for p in json.load(open(f"{TX}/IMG_{clip}.json")):
        if (clip, p["w"]) in QUITAR or (clip, p["w"], round(p["start"], 2)) in QUITAR: continue
        if a - 0.03 <= p["start"] < b - 0.05:
            w = ARREGLOS.get((clip, p["w"]), p["w"])
            palabras.append({"w": w, "start": round(max(p["start"], a) - a + t, 3), "end": round(min(p["end"], b) - a + t, 3), "seg": id_, "hablante": p["hablante"]})
    t += n / SR
palabras.sort(key=lambda p: p["start"])
pista.append(np.zeros(int(COLA * SR))); y = np.concatenate(pista)
print("dur", round(t + COLA, 2), "pico", round(20 * np.log10(np.abs(y).max()), 1))
os.makedirs(PUB, exist_ok=True)
sf.write(os.path.join(PUB, "voz.wav"), y, SR, subtype="PCM_16")
json.dump({"dur": round(t + COLA, 3), "segs": segs, "palabras": palabras}, open(os.path.join(AQUI, "montaje.json"), "w"), ensure_ascii=False, indent=1)
for s in segs: print(s)
print(" ".join(p["w"] for p in palabras))
