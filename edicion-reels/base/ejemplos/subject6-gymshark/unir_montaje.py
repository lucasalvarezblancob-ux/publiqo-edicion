# Une los montajes por bruto (montar_tomas.py) en uno solo, en orden: 2268 → 2270 → 2271 → 2272.
# Cada tramo lleva su bruto (`clip`) y el proxy que lo contiene (`proxy` + `ini` = segundo del bruto en que empieza el proxy).
# Uso: python3 unir_montaje.py DIR_MONTAJES SALIDA.json
import json, math, sys
import numpy as np, soundfile as sf
D, OUT = sys.argv[1], sys.argv[2]
# Bordes al silencio real (el micro tiene puerta de ruido: suelo ≈ −70 dB): el inicio retrocede hasta la última ventana de
# 10 ms < −60 dB (máx. 0,12 s) y el final avanza hasta la primera < −58 dB (máx. 0,1 s; si no la hay, hay otra palabra pegada
# y se deja). Luego se redondea hacia fuera al fotograma (30 fps). Los bordes `fijos` (corte del salto) no se tocan.
AUD = {}
def db(clip, t):
    if clip not in AUD: AUD[clip] = sf.read(f"{D}/a{clip}.wav")
    y, sr = AUD[clip]; i = int(t * sr); s = y[max(0, i):i + int(0.01 * sr)]
    return 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
def ajustar(clip, a, b, fijo_ini=False, fijo_fin=False):
    if not fijo_ini:
        for k in range(13):
            if db(clip, a - 0.01 * (k + 1)) < -60: a = a - 0.01 * k; break
        a = math.floor((a - 0.02) * 30 + 1e-6) / 30  # 20 ms de margen antes del ataque
    if not fijo_fin:
        for k in range(11):
            if db(clip, b + 0.01 * k) < -58: b = b + 0.01 * k; break
        b = math.ceil(b * 30 - 1e-6) / 30
    return a, b
FPS = 30
PROXIES = {  # bruto -> [(proxy, ini, fin)]
    "2268": [("a2268", 5.0, 16.0), ("b2268", 95.0, 105.0)],
    "2270": [("c2270", 0.0, 42.8)], "2271": [("d2271", 0.0, 95.3)], "2272": [("e2272", 0.0, 45.0)],
}
AJUSTES = {("2268", 7.63): {"hasta": 13.0333},   # TRANSICIÓN 1: último frame 13,000 (bolsa cayendo a la altura del pecho)
           ("2268", 97.33): {"hasta": 101.80}}   # TRANSICIÓN 2: último frame 101,767 (subiendo, a la altura del 8,733 de IMG_2270)
FIJOS_INI = {("2268", 97.33), ("2270", 8.73)}  # entradas de las transiciones: la ropa en la mano (97,333) y el aterrizaje (8,733)
tramos, palabras, acc = [], [], 0.0
for clip in ["2268", "2270", "2271", "2272"]:
    m = json.load(open(f"{D}/montaje_{clip}.json"))
    for t in m["tramos"]:
        aj = AJUSTES.get((clip, round(t["desde"], 2)), {})
        t = {**t, **aj}
        t["desde"], t["hasta"] = ajustar(clip, t["desde"], t["hasta"], fijo_ini=(clip, round(t["desde"], 2)) in FIJOS_INI, fijo_fin="hasta" in aj)
        px = next(p for p in PROXIES[clip] if p[1] <= t["desde"] and t["hasta"] <= p[2])
        d = round((t["hasta"] - t["desde"]) * FPS) / FPS
        tramos.append({"clip": clip, "proxy": px[0], "ini": px[1], "desde": t["desde"], "hasta": t["hasta"], "inicio_edit": round(acc, 4), "nota": t["nota"]})
        acc += d
    # palabras: recolocadas por tramo desde el json original de Scribe
for t in tramos:
    pal = json.load(open(f"{sys.argv[3]}/palabras-{t['clip']}.json"))
    for p in pal:
        if t["desde"] - 0.02 <= p["start"] < t["hasta"]:
            palabras.append({"w": p["w"], "start": round(t["inicio_edit"] + p["start"] - t["desde"], 3),
                             "end": round(t["inicio_edit"] + min(p["end"], t["hasta"]) - t["desde"], 3)})
json.dump({"fps": FPS, "tramos": tramos, "palabras": palabras, "duracion": round(acc, 3)}, open(OUT, "w"), ensure_ascii=False, indent=1)
print(f"{len(tramos)} tramos, {acc:.2f} s")
for t in tramos: print(f"  {t['clip']} {t['desde']:7.2f}-{t['hasta']:7.2f} edit {t['inicio_edit']:6.2f}  {t['nota'][:70]}")
