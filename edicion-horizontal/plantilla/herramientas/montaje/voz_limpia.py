"""Voz sin ruido de fondo, en todos los estilos (Lucas, 2026-12-04: «si se detecta mucho ruido de fondo, se puede pasar el
audio por Adobe para reducir el ruido de fondo; esto en todos los estilos, si se detecta ruido y si la persona tiene Adobe»).

  medir                 SNR de la voz montada (trabajo/voz.wav) en las piezas habladas: AVISO RUIDO si baja de RUIDO_SNR
                        (20 dB). Lo lanza paso2_voz.py solo, cada vez.
  preparar [--max 28] [--todo]
                        trabajo/limpio/subir_N.wav: las piezas habladas de los brutos CON RUIDO (--todo: de todos) que
                        aún no tienen versión limpia (con 0,5 s de
                        margen de bruto a cada lado), una tras otra con 0,25 s de silencio, mono 48 kHz, en partes de
                        ≤ --max minutos (Adobe Podcast gratis: 30 min y 500 MB por archivo, 1 h al día; Premium: 2 h y 1 GB).
  meter DESCARGA [N]    registra lo que devuelve Adobe Enhance Speech (o ElevenLabs Voice Isolator, scripts/aislar-voz.mjs):
                        comprueba duración y desfase contra subir_N.wav, lo guarda como trabajo/limpio/pasada_N.wav y
                        apunta en limpio/indice.json qué tramo de qué bruto queda limpio. Después, paso2_voz.py otra vez.
  estado                qué hay limpio y qué falta.

paso2_voz.py usa el tramo limpio de cada pieza que esté cubierta y el original en las que no (lo dice). Como se guarda por
tramo de bruto y no por montaje, cambiar el EDL no obliga a volver a subir nada: solo lo nuevo (preparar lo calcula).
Deshacer (un vídeo: VOZ_LIMPIA = False en plan.py; un creador: deshacer_cambio.py <creador> G011): ni aviso ni voz limpia.
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from comun import FPS, TRABAJO, ajuste, bruto

SR = 48000; DIR = f"{TRABAJO}/limpio"; IDX = f"{DIR}/indice.json"; MARGEN = 0.5; HUECO = 0.25


def usar():
    try:
        import plan
        if getattr(plan, "VOZ_LIMPIA", None) is not None: return bool(plan.VOZ_LIMPIA)
    except Exception: pass
    return bool(ajuste("VOZ_LIMPIA", True))


def wav48(c):
    """Audio del bruto a 48 kHz estéreo (el mismo que usa paso2_voz.py)."""
    p = f"{TRABAJO}/{c}.48k.wav"
    if not os.path.exists(p): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", bruto(c), "-ac", "2", "-ar", str(SR), p], check=True)
    return p


def indice():
    return json.load(open(IDX, encoding="utf-8")) if os.path.exists(IDX) else []


def hablada(p):
    return p.get("k") == "T" and p.get("speed", 1) == 1 and p.get("vol", 1) > 0


def cubierta(p, idx):
    return next((e for e in idx if e["clip"] == p["clip"] and e["in"] <= p["in"] and e["in"] + e["n"] >= p["in"] + p["n"]), None)


_cache = {}
def tramo_limpio(p, idx):
    """Muestras estéreo limpias de la pieza p, o None si no está cubierta."""
    e = cubierta(p, idx)
    if not e: return None
    if e["wav"] not in _cache:
        y = sf.read(f"{DIR}/{e['wav']}", dtype="float32")[0]
        _cache[e["wav"]] = np.repeat(y[:, None], 2, 1) if y.ndim == 1 else y[:, :2]
    y = _cache[e["wav"]]; a = e["pos"] + (p["in"] - e["in"]) * SR // FPS; n = p["n"] * SR // FPS
    s = y[a:a + n].copy()
    if len(s) < n: s = np.pad(s, ((0, n - len(s)), (0, 0)))
    mezcla = float(ajuste("VOZ_LIMPIA_ORIGINAL", 0.0))   # un poco del original si la limpia queda enlatada (0,1 ≈ −20 dB)
    if mezcla > 0:
        o = sf.read(wav48(p["clip"]), dtype="float32", start=p["in"] * SR // FPS, frames=n)[0]
        s[:len(o)] += mezcla * o[:, :2]
    return s


def _db(m):
    """Energía en dB por ventanas de 50 ms (el silencio digital cuenta como −90)."""
    w = int(0.05 * SR); k = len(m) // w
    return np.maximum(10 * np.log10((m[:k * w].reshape(k, w).astype(np.float64) ** 2).mean(1) + 1e-12), -90) if k else np.zeros(0)


def _mono(y): return y.mean(1) if y.ndim > 1 else y


def fondo(y):
    """Nivel del ruido de fondo de un audio largo (un bruto entero, con sus pausas): p10 de la energía en 50 ms."""
    d = _db(_mono(y)); return float(np.percentile(d, 10)) if len(d) >= 40 else None


def voz(y, tramos):
    """Nivel de la voz en los tramos hablados [(a, b) en muestras]: p90 de la energía en 50 ms."""
    m = _mono(y); d = np.concatenate([_db(m[a:b]) for a, b in tramos] or [np.zeros(0)])
    return float(np.percentile(d, 90)) if len(d) >= 40 else None


def snr(y, tramos):
    """SNR = voz (p90 en los tramos) − fondo (p10 en TODO el audio, que tiene las pausas). Voz de cerca en sitio tranquilo:
    40 dB o más; calle, viento, coches o gente: 10–20 dB."""
    v, f = voz(y, tramos), fondo(y)
    return (v - f, f) if v is not None and f is not None else None


def snr_clips(piezas):
    """[(clip, SNR, segundos hablados)] de cada bruto: el fondo en el bruto ENTERO (sus pausas y lo cortado), por bloques
    para no cargar otra vez un bruto de una hora, y la voz en los tramos de esas piezas."""
    porclip, med = {}, []
    for p in piezas: porclip.setdefault(p["clip"], []).append((p["in"] * SR // FPS, (p["in"] + p["n"]) * SR // FPS))
    for c, tr in porclip.items():
        seg = sum(b - a for a, b in tr) / SR
        try:
            w = wav48(c); d = np.concatenate([_db(_mono(b)) for b in sf.blocks(w, blocksize=SR * 60, dtype="float32")])
            v = voz(np.concatenate([sf.read(w, dtype="float32", start=a, frames=b - a)[0] for a, b in tr]), [(0, None)])
            if v is not None and len(d) >= 40: med.append((c, v - float(np.percentile(d, 10)), seg))
        except Exception: pass
    return med


def medir(y=None, L=None):
    """Lo llama paso2_voz.py con la voz recién montada: avisa si hay brutos con ruido sin limpiar y si un bruto ya limpiado
    tiene piezas nuevas (EDL cambiado) que siguen con el audio original."""
    if not usar(): return
    if L is None: L = json.load(open(f"{TRABAJO}/linea.json", encoding="utf-8"))
    idx = indice(); hab = [p for p in L["piezas"] if hablada(p)]
    if not hab: return
    limite = float(ajuste("RUIDO_SNR", 20)); ya = {e["clip"] for e in idx}
    falta = [p for p in hab if not cubierta(p, idx)]
    nuevas = [p for p in falta if p["clip"] in ya]                       # de brutos ya limpiados
    med = snr_clips([p for p in falta if p["clip"] not in ya])           # brutos nunca limpiados
    ruidosos = sorted([m for m in med if m[1] < limite and m[2] >= 10], key=lambda m: m[1])
    s_ruido = sum(s for *_, s in ruidosos)
    if idx: print(f"voz limpia: {len(hab) - len(falta)} de {len(hab)} piezas habladas salen de la versión sin ruido.")
    if nuevas:
        print(f"AVISO VOZ LIMPIA: {len(nuevas)} piezas ({sum(p['n'] for p in nuevas) / FPS:.0f} s) de brutos ya limpiados siguen "
              f"con el audio original (EDL cambiado) y sonarán distintas: voz_limpia.py preparar → Adobe → meter, y paso2 otra vez.")
    if ruidosos and s_ruido >= 30:
        lista = ", ".join(f"{c} ({r:.0f} dB, {s / 60:.1f} min)" for c, r, s in ruidosos[:8])
        print(f"AVISO RUIDO: {s_ruido / 60:.1f} min de voz con ruido de fondo (limpia: SNR ≥ {limite:.0f} dB). Brutos: {lista}. "
              f"Si personal/bancos.md dice que tiene Adobe (Enhance Speech) con sesión en su Chrome: confirmar con quien edita y "
              f"pasar la voz por ahí (preferencias → Audio; voz_limpia.py preparar).")
    elif med and not idx:
        print(f"ruido de fondo: bien (SNR del peor bruto {min(r for _, r, _ in med):.0f} dB).")


def preparar(maxmin=28.0, todo=False):
    import itertools
    L = json.load(open(f"{TRABAJO}/linea.json", encoding="utf-8")); idx = indice(); os.makedirs(DIR, exist_ok=True)
    falta = [p for p in L["piezas"] if hablada(p) and not cubierta(p, idx)]
    if not falta: print("Nada que preparar: todas las piezas habladas ya tienen versión limpia."); return
    if not todo:   # solo los brutos con ruido: los limpios no gastan minutos de Adobe ni se tocan
        limite = float(ajuste("RUIDO_SNR", 20)); ya = {e["clip"] for e in idx}
        sucios = {c for c, r, _ in snr_clips(falta) if r < limite} | ya   # un bruto ya limpiado sigue entero: que no suene a dos voces
        fuera = sorted({p["clip"] for p in falta} - sucios)
        if fuera: print(f"Sin ruido, se quedan como están: {', '.join(fuera)} (--todo para subirlos también).")
        falta = [p for p in falta if p["clip"] in sucios]
        if not falta: print("Ningún bruto con ruido: nada que subir."); return
    m = int(MARGEN * FPS); tramos = []
    for c, ps in itertools.groupby(sorted(falta, key=lambda p: (p["clip"], p["in"])), key=lambda p: p["clip"]):
        for p in ps:   # se juntan los tramos del mismo bruto que se pisan o están a < 1 s: menos cortes para el limpiador
            a, b = max(0, p["in"] - m), p["in"] + p["n"] + m
            if tramos and tramos[-1][0] == c and a <= tramos[-1][2] + FPS: tramos[-1][2] = max(tramos[-1][2], b)
            else: tramos.append([c, a, b])
    previas = sorted(int(f[6:-5]) for f in os.listdir(DIR) if f.startswith("subir_") and f.endswith(".json"))
    previas += sorted(int(f[7:-4]) for f in os.listdir(DIR) if f.startswith("pasada_") and f.endswith(".wav"))
    N = max(previas, default=0) + 1; hueco = np.zeros(int(HUECO * SR), np.float32)
    partes, actual, pos, seg = [], [], 0, []
    for c, a, b in tramos:
        y = sf.read(wav48(c), dtype="float32", start=a * SR // FPS, frames=(b - a) * SR // FPS)[0]
        y = y.mean(1) if y.ndim > 1 else y
        if pos and (pos + len(y)) / SR > maxmin * 60:
            partes.append((actual, seg)); actual, pos, seg = [], 0, []
        seg.append({"clip": c, "in": a, "n": b - a, "pos": pos}); actual += [y, hueco]; pos += len(y) + len(hueco)
    partes.append((actual, seg))
    for k, (trozos, seg) in enumerate(partes):
        n = N + k; y = np.concatenate(trozos)
        sf.write(f"{DIR}/subir_{n}.wav", y, SR, subtype="PCM_16")
        json.dump(seg, open(f"{DIR}/subir_{n}.json", "w", encoding="utf-8"), indent=0)
        print(f"{DIR}/subir_{n}.wav  {len(y) / SR / 60:.1f} min, {os.path.getsize(f'{DIR}/subir_{n}.wav') / 1e6:.0f} MB, {len(seg)} tramos")
    print("Súbelo a Adobe Podcast → Enhance Speech (preferencias → Audio), baja el resultado y: voz_limpia.py meter <descarga> <N>")


def _carga(f):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def _desfase(ref, y):
    """Desfase en muestras de y respecto a ref (positivo = y va retrasado), por correlación a 8 kHz en 60 s con voz."""
    d = 6; r, s = ref[::d], y[::d]; W = 480000                      # 60 s a 8 kHz
    if len(r) > W:   # la ventana de 60 s con más energía (más voz) del archivo
        c = np.concatenate([[0], np.cumsum(r.astype(np.float64) ** 2)]); ini = int(np.argmax(c[W:] - c[:-W]))
    else: ini = 0
    r, s = r[ini:ini + W], s[ini:ini + W]; L = int(0.5 * SR / d)
    n = 1 << int(np.ceil(np.log2(len(r) + len(s))))
    cc = np.fft.irfft(np.fft.rfft(s, n) * np.conj(np.fft.rfft(r, n)), n)
    cc = np.concatenate([cc[-L:], cc[:L + 1]]); lag = int(np.argmax(cc)) - L
    return lag * d


def meter(descarga, N=None):
    subir = sorted(int(f[6:-4]) for f in os.listdir(DIR) if f.startswith("subir_") and f.endswith(".wav"))
    if N is None:
        if len(subir) != 1: raise SystemExit(f"Hay {len(subir)} partes pendientes ({subir}): di cuál con meter <descarga> <N>")
        N = subir[0]
    N = int(N); ref = _carga(f"{DIR}/subir_{N}.wav"); y = _carga(descarga)
    if abs(len(y) - len(ref)) > 0.2 * SR:
        raise SystemExit(f"La descarga dura {len(y) / SR:.2f} s y lo subido {len(ref) / SR:.2f} s: no es la misma parte o el limpiador la ha cortado (Adobe a veces corta a la hora). No se mete.")
    lag = _desfase(ref, y)
    if abs(lag) > 0.25 * SR: raise SystemExit(f"Desfase de {lag / SR * 1000:.0f} ms: no casa con lo subido. No se mete.")
    y = np.roll(y, -lag)
    if lag > 0: y[-lag:] = 0
    elif lag < 0: y[:-lag] = 0
    y = np.pad(y, (0, max(0, len(ref) - len(y))))[:len(ref)]
    seg = json.load(open(f"{DIR}/subir_{N}.json", encoding="utf-8"))
    tr = [(e["pos"], e["pos"] + e["n"] * SR // FPS) for e in seg]
    junta = lambda s: np.concatenate([s[a:b] for a, b in tr])   # solo los tramos (los huecos de silencio no son fondo)
    a, b = snr(junta(ref), [(0, None)]), snr(junta(y), [(0, None)])
    sf.write(f"{DIR}/pasada_{N}.wav", y, SR, subtype="PCM_16")
    idx = indice() + [{**e, "wav": f"pasada_{N}.wav"} for e in seg]
    json.dump(idx, open(IDX, "w", encoding="utf-8"), indent=0)
    os.remove(f"{DIR}/subir_{N}.wav"); os.remove(f"{DIR}/subir_{N}.json")
    print(f"✓ pasada_{N}.wav: {len(seg)} tramos limpios (desfase corregido {lag / SR * 1000:+.1f} ms). "
          + (f"SNR {a[0]:.0f} → {b[0]:.0f} dB." + ("" if b[0] > a[0] + 3 else " OJO: casi no ha mejorado; escúchalo antes de seguir.") if a and b else ""))
    print(f"Ahora paso2_voz.py (y comprobar_voz.py). La descarga original ({descarga}) ya se puede borrar.")


def estado():
    L = json.load(open(f"{TRABAJO}/linea.json", encoding="utf-8")); idx = indice()
    hab = [p for p in L["piezas"] if hablada(p)]; f = [p for p in hab if not cubierta(p, idx)]
    print(f"{len(hab) - len(f)} de {len(hab)} piezas habladas limpias; faltan {sum(p['n'] for p in f) / FPS:.0f} s. Pasadas: {sorted({e['wav'] for e in idx})}")
    medir()


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("medir", "preparar", "meter", "estado"): raise SystemExit(__doc__)
    if a[0] == "medir": medir()
    elif a[0] == "estado": estado()
    elif a[0] == "preparar": preparar(float(a[a.index("--max") + 1]) if "--max" in a else 28.0, "--todo" in a)
    else:
        if len(a) < 2: raise SystemExit("Uso: voz_limpia.py meter <descarga> [N]")
        meter(a[1], a[2] if len(a) > 2 else None)
