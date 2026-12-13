# 2026-12-13 (3.ª corrección): la referencia ya no es una captura de QuickTime del bruto HDR (sale oscurecida), sino el PROXY:
# capturas .png de herramientas/captura_hdr.sh de proxy y render/export. Solo para vídeos de brutos SDR (los de brutos HDR se comprueban con comprobar_hdr.py).
# comparar_bandas.py BRUTO.png OTRO.png [OTRO2.png …]   (estándar desde 2026-12-13, Lucas: subject6-gymshark)
# ¿Se han roto los degradados? Compara, entre una captura de QuickTime del bruto y la de otra versión del mismo instante
# (proxy, render o export de Edits), las BANDAS DE COLOR en las zonas lisas (paredes, cielo, suelo, ropa lisa).
# Por qué: el color medio puede cuadrar a menos de 1 nivel y el vídeo verse peor que el bruto, porque los pasos de color
# hechos en 8 bits rompen el degradado suave de una pared en franjas con tinte rosa/verde/azul («el fondo está
# saturado», «baja la calidad»). las medias y comparar_cara.py y no lo ven.
# - Alinea OTRO con el bruto (escala + desplazamiento por puntos SIFT: sirve con los zooms del montaje).
# - Zonas lisas = sin bordes en el bruto, y sin nada distinto encima en OTRO (texto, una mano que se ha movido).
# - En ellas mide las franjas de color que OTRO añade: la diferencia OTRO − bruto, píxel a píxel, en R−G y B−G, filtrada
#   a escala media (6–60 px de la captura). Un degradado respetado da ~0,3 (ruido de la captura); las franjas, > 1.
# - Pasa si las dos son ≤ 0,45 (proxy y render). Sale con código 1 si alguno no pasa. Para el export de Edits,
#   LIMITE=0.75 comparar_bandas.py …: Edits añade franjas propias al recodificar (0,45–0,69 con un render de 0,19–0,31,
#   ya en 4K · High) y eso no se puede evitar; si el render pasa y el export no llega a 0,75, no se toca más el color.
# Capturas: los .png de herramientas/captura_hdr.sh, instantes con pared/cielo liso y SIN texto encima de esa zona.
# Referencia (subject6): proxy en un paso de 16 bits y render en ProRes 0,19–0,31 · cadena antigua en 8 bits, export final 0,9–1,1 (NO PASA).
import os, sys, cv2, numpy as np

def leer(p):
    x = cv2.imread(p)
    if x is None: sys.exit(f'falta {p}')
    return x[30:-10, 10:-10]                      # fuera el marco de la ventana

def bp(x, m):
    """Paso banda 6–60 px contando SOLO los píxeles de la zona lisa (media normalizada): lo de fuera (la persona, el
    texto, donde un zoom deja desajustes de medio píxel) no se cuela en la pared a través del desenfoque."""
    mf = m.astype(np.float32)
    def g(s): return cv2.GaussianBlur(x * mf, (0, 0), s) / np.maximum(cv2.GaussianBlur(mf, (0, 0), s), 1e-3)
    return g(6) - g(60)

LIMITE = float(os.environ.get('LIMITE', 0.45))

b = leer(sys.argv[1]); gb = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
sift = cv2.SIFT_create(4000); kb, db = sift.detectAndCompute(gb, None)
borde = cv2.GaussianBlur(np.abs(cv2.Laplacian(gb.astype(np.float32), cv2.CV_32F)), (0, 0), 8)
umbral = min(4.0, max(1.5, 1.35 * np.percentile(borde, 25)))      # relativo al grano de la captura
lisa0 = cv2.erode((borde < umbral).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
mal = False
for p in sys.argv[2:]:
    x = leer(p); kx, dx = sift.detectAndCompute(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), None)
    pares = [a for a, c in cv2.BFMatcher().knnMatch(dx, db, k=2) if a.distance < 0.7 * c.distance]
    if len(pares) < 12: print(f'{p}: no puedo alinearlo con el bruto ({len(pares)} puntos): ¿mismo instante?'); mal = True; continue
    M, _ = cv2.estimateAffinePartial2D(np.float32([kx[a.queryIdx].pt for a in pares]), np.float32([kb[a.trainIdx].pt for a in pares]), method=cv2.RANSAC, ransacReprojThreshold=2)
    h, w = gb.shape
    xa = cv2.warpAffine(x, M, (w, h), flags=cv2.INTER_AREA)
    dentro = cv2.erode(cv2.warpAffine(np.full(x.shape[:2], 255, np.uint8), M, (w, h)), np.ones((61, 61), np.uint8)) > 250
    dif = cv2.GaussianBlur(cv2.absdiff(xa, b).max(2).astype(np.float32), (0, 0), 6)      # texto, manos que se han movido
    m = lisa0 & dentro & (dif < 12)
    if m.mean() < 0.03: print(f'{p}: casi no hay zona lisa común ({m.mean():.0%})'); mal = True; continue
    d = xa.astype(np.float32) - b.astype(np.float32)          # lo que cambia OTRO respecto al bruto, píxel a píxel
    m2 = m & (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 6) > 0.9)     # lejos del borde de la zona lisa
    rg, bg = bp(d[..., 2] - d[..., 1], m)[m2].std(), bp(d[..., 0] - d[..., 1], m)[m2].std()
    ok = max(rg, bg) <= LIMITE
    mal |= not ok
    print(f'{p}: zona lisa {m.mean():.0%} · franjas de color R−G {rg:.2f} · B−G {bg:.2f} (límite {LIMITE}) · escala {np.hypot(M[0,0], M[0,1]):.3f} → {"OK" if ok else "NO PASA: degradados rotos"}')
sys.exit(1 if mal else 0)
