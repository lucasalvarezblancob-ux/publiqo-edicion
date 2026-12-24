"""giro.py [clip ...]: ¿es de verdad el giro que dicen los metadatos de un bruto? (lo llama solo paso0_preparar.py)
Las DJI (Osmo Action, Pocket) apuntan a veces un giro de 90 o 180 grados que NO existe: la imagen está bien grabada y ffmpeg, que
aplica ese giro por su cuenta, la tumba o la pone boca abajo en las hojas, las caras y el render (casa-creadores, 2026-11-25: 7 de 81
clips, los 7 falsos). En el iPhone y las demás cámaras el giro es de verdad: ni se mira.
Cómo se decide: 8 fotogramas con ese giro y sin él, y gana la postura en la que las caras salen derechas en al menos el doble. Sin caras, lo que digan los otros
clips DJI del vídeo; si tampoco, falso, con AVISO: míralo en trabajo/giro/hoja.jpg (izquierda sin el giro, derecha con él).
Si es falso, se hace una copia sin él en trabajo/giro/<clip>.mp4 (sin recodificar: misma imagen, segundos) y comun.bruto() la usa
siempre. El bruto no se toca. A mano, en proyecto.py: GIROS = {"clip": True} (es de verdad) o {"clip": False} (es falso)."""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
from comun import AQUI, TRABAJO, _brutos, _g, bruto

CARPETA = f"{TRABAJO}/giro"; L = 480
_det = None


def sonda(ruta):
    """(giro de los metadatos en grados, cámara, duración)."""
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream_side_data=rotation:format_tags:format=duration", "-of", "json", ruta], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout or "{}")
    fm = j.get("format", {}); st = (j.get("streams") or [{}])[0]
    return (next((int(float(x["rotation"])) for x in st.get("side_data_list", []) if "rotation" in x), 0),
            " ".join(str(v) for v in (fm.get("tags") or {}).values()) + " " + os.path.basename(ruta), float(fm.get("duration") or 0))


def mirar(ruta, dur, giro, n=8):
    """(fotogramas en que la cara está derecha sin el giro, con el giro, [un fotograma de cada]). Se comparan de uno en uno: el detector
    también ve caras boca abajo, pero con menos confianza (0034 de casa-creadores: 0,92–0,94 derecha, 0,74–0,85 del revés)."""
    global _det
    if _det is None: _det = cv2.FaceDetectorYN.create(f"{os.path.dirname(AQUI)}/modelos/face_detection_yunet_2023mar.onnx", "", (L, L), 0.7, 0.3, 50)
    def leer(i):
        for hw in (["-hwaccel", "cuda"], ["-hwaccel", "auto"], []):      # la que abra: con la gráfica, segundos; sin ella, el procesador
            r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *hw, "-noautorotate", "-ss", f"{dur * (i + 0.5) / n:.2f}", "-i", ruta, "-map", "0:v:0", "-frames:v", "1", "-vf",
                                f"scale={L}:{L}:force_original_aspect_ratio=decrease,pad={L}:{L}:(ow-iw)/2:(oh-ih)/2", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True).stdout
            if len(r) == L * L * 3: return np.frombuffer(r, np.uint8).reshape(L, L, 3)
    def cara(im):
        _, f = _det.detect(im); return max((float(c[14]) for c in f), default=0.0) if f is not None else 0.0
    with ThreadPoolExecutor(3) as ex: ims = [x for x in ex.map(leer, range(n)) if x is not None]
    pares = [(im, np.ascontiguousarray(np.rot90(im, round(giro / 90)))) for im in ims]      # -90 = un cuarto a la derecha, como lo aplica ffmpeg
    votos = [cara(a) - cara(b) for a, b in pares]
    k = max(range(len(votos)), key=lambda i: abs(votos[i]), default=None)      # para la hoja, el fotograma más claro
    return sum(v > 0.03 for v in votos), sum(v < -0.03 for v in votos), pares[k] if pares else None


def revisar(clips):
    """Mira los clips DJI con giro y hace la copia de los falsos. Devuelve {clip: nota} para la ficha de paso0."""
    fj = f"{CARPETA}/giros.json"; d = json.load(open(fj, encoding="utf-8")) if os.path.exists(fj) else {}
    manda = _g("GIROS") or {}; hojas = []; nuevos = {}
    for c in clips:
        if c in d and d[c]["falso"] == (not manda.get(c, not d[c]["falso"])) and (not d[c]["falso"] or os.path.exists(f"{CARPETA}/{c}.mp4")): continue
        f = f"{CARPETA}/{c}.mp4"
        if os.path.exists(f): os.remove(f); _brutos.pop(c, None)      # se decidió otra cosa a mano
        ruta = bruto(c); g, cam, dur = sonda(ruta)
        if g % 360 == 0 or not (re.search(r"\bdji", cam, re.I) or c in manda): continue
        a, b, foto = (0, 0, None) if c in manda else mirar(ruta, dur, g)
        if c not in manda and foto is None: print(f"AVISO GIRO: no he podido leer {c} para saber si su giro ({g}°) es de verdad: se queda como está"); continue
        nuevos[c] = {"giro": g, "sin": a, "con": b, "falso": (not manda[c]) if c in manda else True if a >= 2 and a >= 2 * b else False if b >= 2 and b >= 2 * a else None, "por": "a mano" if c in manda else "caras"}
        if foto: im = np.hstack(foto); cv2.putText(im, f"{c}  {g}", (8, 24), 0, 0.7, (0, 255, 255), 2); hojas.append(im)
    votos = [x["falso"] for x in (*d.values(), *nuevos.values()) if x["por"] == "caras"]
    for c, x in nuevos.items():
        if x["falso"] is None: x.update(falso=votos.count(True) >= votos.count(False), por="sin caras")
        if x["falso"]:
            ruta = bruto(c); f = f"{CARPETA}/{c}.mp4"; os.makedirs(CARPETA, exist_ok=True)
            if shutil.disk_usage(CARPETA).free < os.path.getsize(ruta) * 1.2: raise SystemExit(f"giro: no cabe la copia sin giro de {c} ({os.path.getsize(ruta) / 1e9:.1f} GB): libera disco y relanza")
            # la cámara se apunta en «model»: ffmpeg pisa «encoder» y sin ella color_log.py no sabría que es una DJI
            cam = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags=encoder", "-of", "json", ruta], capture_output=True, text=True).stdout).get("format", {}).get("tags", {}).get("encoder", "DJI")
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-display_rotation", "0", "-i", ruta, "-map", "0:v:0", "-map", "0:a?", "-c", "copy", "-movflags", "use_metadata_tags", "-metadata", f"model={cam}", f + ".tmp.mp4"], check=True)
            os.replace(f + ".tmp.mp4", f); _brutos.pop(c, None)
    if nuevos:
        d.update(nuevos); os.makedirs(CARPETA, exist_ok=True); json.dump(d, open(fj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        if hojas: cv2.imwrite(f"{CARPETA}/hoja.jpg", np.vstack(hojas), [cv2.IMWRITE_JPEG_QUALITY, 80])
    return {c: (f"GIRO FALSO de los metadatos ({x['giro']}°): se usa la copia sin él" if x["falso"] else f"girado {x['giro']}° de verdad")
            + (f" · AVISO: sin caras que lo confirmen, MIRA {CARPETA}/hoja.jpg (a mano: GIROS en proyecto.py)" if x["por"] == "sin caras" else "") for c, x in d.items() if c in clips}


if __name__ == "__main__":
    from comun import clips
    for c, t in revisar(sys.argv[1:] or clips()).items(): print(c, t)
