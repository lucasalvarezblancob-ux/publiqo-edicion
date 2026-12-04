"""Paso 2: monta el audio de la línea (48 kHz estéreo) tal como queda cortado -> trabajo/voz.wav.
Luego comprobar_voz.py lo vuelve a transcribir y dice si se oye lo que se quería (palabras comidas o repetidas en los cortes).
Si hay voz limpia (voz_limpia.py: Adobe Enhance Speech), las piezas habladas cubiertas salen de ahí; al final mide el ruido
de fondo y avisa (AVISO RUIDO) si conviene limpiarla."""
import json, os, subprocess, numpy as np, soundfile as sf
from comun import FPS, TRABAJO, bruto
import voz_limpia as VL
L = json.load(open(f"{TRABAJO}/linea.json")); SR = 48000
cache = {}
def wav(c):
    if c not in cache:
        p = f"{TRABAJO}/{c}.48k.wav"
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", bruto(c), "-ac", "2", "-ar", str(SR), p], check=True)
        cache[c] = sf.read(p, dtype="float32")[0]
    return cache[c]
IDX = VL.indice() if VL.usar() else []; limpias = 0
out = np.zeros((L["total"] * SR // FPS, 2), dtype="float32"); f = int(0.008 * SR); r = np.linspace(0, 1, f)[:, None]
for p in L["piezas"]:
    if p["speed"] != 1 or p["vol"] == 0: continue   # planos acelerados o con vol=0 (una intro muda): sin sonido original
    s = VL.tramo_limpio(p, IDX) if IDX and VL.hablada(p) else None
    if s is None: y = wav(p["clip"]); a = p["in"] * SR // FPS; n = p["n"] * SR // FPS; s = y[a:a + n].copy()
    else: limpias += 1
    s = s * p["vol"]; s[:f] *= r; s[-f:] *= r[::-1]     # fundido de 8 ms en cada borde: sin clics
    o = p["o"] * SR // FPS; out[o:o + len(s)] += s
sf.write(f"{TRABAJO}/voz.wav", out, SR); print(f"voz.wav {len(out) / SR:.1f} s" + (f" ({limpias} piezas con la voz limpia)" if limpias else ""))
VL.medir(out, L)
