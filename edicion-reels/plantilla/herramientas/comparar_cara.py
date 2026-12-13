# 2026-12-13 (3.ª corrección): la referencia ya no es una captura de QuickTime del bruto HDR (sale oscurecida), sino el PROXY:
# capturas .png de herramientas/captura_hdr.sh de proxy y render/export. Solo para vídeos de brutos SDR (los de brutos HDR se comprueban con comprobar_hdr.py).
# comparar_cara.py BRUTO.png OTRO.png [OTRO2.png …]   (estándar desde 2026-12-13, Lucas: subject6-gymshark)
# Compara el color de la CARA entre una captura de QuickTime del bruto y la de otra versión del mismo instante
# (proxy, proxy con LUT, render o export de Edits). Mira por separado PIEL y LABIOS, que es donde se nota la saturación:
# mirar solo la media de la imagen daba por buena una LUT con la pared a 2 niveles mientras los labios salían bastante más rojos.
# - Detecta la cara en el bruto (OpenCV) y alinea cada OTRO con él (busca escala 0,8–1,6 y desplazamiento: sirve con los
#   zooms del render).
# - Labios: el 12 % de píxeles más rojos (a* de Lab) del centro de la parte baja de la cara, elegidos en cada imagen con la
#   misma regla. Piel: mejillas y frente, sin ojos ni boca.
# - Aprobado: labios croma ±6 %, Δa* ±2,5 y ΔE ≤ 5 (la boca se mueve 1/60 s entre capturas y cambia el brillo del labio:
#   lo que se nota es la saturación y el rojo); piel ΔE ≤ 2,5 y croma ±5 %. Si no pasa, el color NO se entrega.
#   Referencia (subject6, 2026-12-13): LUT v1 → labios +13…+19 % de croma, Δa* +4…+5 (Lucas: «mira mis labios»);
#   LUT v2 → +2…+6 %, Δa* −0,6…+0,4.
import sys, numpy as np, cv2

def cargar(p):
    x = cv2.imread(p)
    if x is None: sys.exit(f'no puedo leer {p}')
    return x

def lab(bgr):  # CIELAB real (L 0–100) desde sRGB de 8 bits: el camino de 8 bits de OpenCV aplica la curva sRGB
    x = cv2.cvtColor(bgr.astype(np.uint8), cv2.COLOR_BGR2Lab).astype(np.float32)
    return np.dstack([x[..., 0] * 100 / 255, x[..., 1] - 128, x[..., 2] - 128])

def cara(bgr):
    g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    cas = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml')
    fs = cas.detectMultiScale(g, 1.1, 5, minSize=(40, 40))
    if len(fs) == 0: return None
    return max(fs, key=lambda f: f[2] * f[3])

def alinear(ref, otro, caja):
    x, y, w, h = caja
    X0, Y0 = max(0, x - w // 2), max(0, y - h // 2)
    tpl = cv2.cvtColor(ref[Y0:y + 2 * h, X0:x + w + w // 2], cv2.COLOR_BGR2GRAY)
    go = cv2.cvtColor(otro, cv2.COLOR_BGR2GRAY)
    mejor = None
    for s in np.arange(0.8, 1.61, 0.01):
        g = cv2.resize(go, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA)
        if g.shape[0] < tpl.shape[0] or g.shape[1] < tpl.shape[1]: continue
        r = cv2.matchTemplate(g, tpl, cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(r)
        if mejor is None or mx > mejor[0]: mejor = (mx, s, loc[0] - X0, loc[1] - Y0)
    mx, s, dx, dy = mejor
    o = cv2.resize(otro, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA)
    M = np.float32([[1, 0, -dx], [0, 1, -dy]])
    return cv2.warpAffine(o, M, (ref.shape[1], ref.shape[0])), mx, s

def zonas(L, caja):
    x, y, w, h = caja
    boca = L[y + int(h * .68):y + int(h * .92), x + int(w * .3):x + int(w * .7)].reshape(-1, 3)
    labios = boca[boca[:, 1] >= np.percentile(boca[:, 1], 88)]
    piel = np.concatenate([
        L[y + int(h * .50):y + int(h * .66), x + int(w * .15):x + int(w * .32)].reshape(-1, 3),   # mejilla izq.
        L[y + int(h * .50):y + int(h * .66), x + int(w * .68):x + int(w * .85)].reshape(-1, 3),   # mejilla der.
        L[y + int(h * .12):y + int(h * .28), x + int(w * .30):x + int(w * .70)].reshape(-1, 3)])  # frente
    return labios.mean(0), piel.mean(0)

def croma(v): return float(np.hypot(v[1], v[2]))

ref = cargar(sys.argv[1]); caja = cara(ref)
if caja is None: sys.exit('no encuentro la cara en el bruto: elige un instante de frente a cámara')
Lr = lab(ref); lb, pb = zonas(Lr, caja)
print(f'bruto        labios L{lb[0]:.1f} a{lb[1]:.1f} b{lb[2]:.1f} C{croma(lb):.1f} | piel L{pb[0]:.1f} a{pb[1]:.1f} b{pb[2]:.1f} C{croma(pb):.1f}')
mal = False
for p in sys.argv[2:]:
    o, cc, s = alinear(ref, cargar(p), caja)
    lo, po = zonas(lab(o), caja)
    dl, dp = np.linalg.norm(lo - lb), np.linalg.norm(po - pb)
    rl, rp = croma(lo) / croma(lb) - 1, croma(po) / croma(pb) - 1
    ok = dl <= 5 and abs(rl) <= .06 and abs(lo[1] - lb[1]) <= 2.5 and dp <= 2.5 and abs(rp) <= .05
    mal |= not ok
    print(f'{p.split("/")[-1][:12]:12} labios L{lo[0]:.1f} a{lo[1]:.1f} b{lo[2]:.1f} C{croma(lo):.1f} (ΔE {dl:.1f}, Δa {lo[1]-lb[1]:+.1f}, croma {rl:+.0%}) | '
          f'piel L{po[0]:.1f} a{po[1]:.1f} b{po[2]:.1f} C{croma(po):.1f} (ΔE {dp:.1f}, croma {rp:+.0%}) | '
          f'alineado {cc:.2f} escala {s:.2f} → {"OK" if ok else "NO PASA"}')
sys.exit(1 if mal else 0)
