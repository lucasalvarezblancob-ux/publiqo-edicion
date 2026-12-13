# ⛔ RETIRADA el 2026-12-13 (3.ª corrección de subject6-gymshark): se calibraba contra capturas normales de QuickTime, y la de
# un bruto HDR sale OSCURECIDA (el vídeo quedaba ~1,7 pasos más oscuro que el bruto). Ahora: proxy.sh (tone mapping de Apple en
# un paso) + captura_hdr.sh + comparar_hdr.py. Se conserva solo para rehacer un edit antiguo tal como salió. Ver preferencias → COLOR.
# ⚠️ SUSTITUIDA el 2026-12-13 por lut_hdr.py (una sola LUT, del bruto de 10 bits al SDR, sin pasar por el proxy-base):
# aplicar esta LUT encima del proxy-base es otro paso de color en 8 bits y rompe los degradados (franjas en paredes).
# Se conserva para rehacer vídeos antiguos.
# lut_quicktime.py DIR SALIDA.cube "t1,t2,t3,…"   (v2, estándar desde 2026-12-13, Lucas: subject6-gymshark)
#
# LUT 3D proxy→bruto para que el proxy (avconvert + hdr-pantalla.cube = proxy-base.mp4) se vea en QuickTime IGUAL que el
# bruto HDR. En DIR, para cada instante t:
#   qb_<t>.png  captura de QuickTime del BRUTO        (herramientas/capturar_quicktime_varias.sh)
#   qp_<t>.png  captura de QuickTime del PROXY-BASE   (mismo instante)
#   fp_<t>.png  el MISMO fotograma del proxy-base sacado del archivo con ffmpeg (herramientas/fotograma_archivo.sh)
# Se aplica encima del proxy-base con ffmpeg:
#   format=gbrp,lut3d=SALIDA.cube:interp=tetrahedral,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p + etiquetas bt709
# y se valida con una captura de QuickTime del proxy corregido en un instante NO usado para medir, con
# herramientas/comparar_cara.py (piel y LABIOS) y herramientas/evaluar_color.py (pared).
#
# Por qué v2 (2026-12-13): la v1 ajustaba captura(proxy) → captura(bruto), es decir, en el espacio de la PANTALLA, y luego la
# LUT se aplicaba al ARCHIVO. QuickTime transforma el color del archivo al pintarlo (bt709 → pantalla P3), así que la LUT
# no hacía en el archivo lo que se había medido: piel y pared cuadraban, pero los colores saturados no (labios +19 % de
# croma). Además el polinomio global de grado 3 no llegaba a los rojos saturados (+9 % aun en el espacio de la pantalla).
# Ahora:
#   1) G = pantalla → archivo, medido con las parejas (qp, fp): deshace lo que hace QuickTime al pintar un vídeo SDR.
#   2) objetivo = G(qb): los valores que tendría que tener el archivo para pintarse como el bruto.
#   3) F = fp → objetivo con una rejilla 3D 17³ (regresión por celdas, interpolación trilineal, suavizado por segundas
#      diferencias), con las celdas poco pobladas (labios, colores saturados) pesando tanto como la pared.
import sys, numpy as np, cv2
from scipy import sparse
from scipy.sparse.linalg import spsolve

D, OUT, TS = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
N = 17

def rgb(p):
    x = cv2.imread(p)
    if x is None: sys.exit(f'falta {p}')
    return x[..., ::-1].astype(np.float32)

def alinear_archivo(fp, qp):
    """Escala y desplaza el fotograma del archivo (4K o 1440p) a la geometría de la captura de QuickTime."""
    gq = cv2.cvtColor(qp.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    tpl = gq[300:1300, 150:850]
    s0 = qp.shape[1] / fp.shape[1]
    base = cv2.resize(fp, None, fx=s0 * 1.04, fy=s0 * 1.04, interpolation=cv2.INTER_AREA)   # una sola reducción grande
    gb = cv2.cvtColor(base.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    mejor = None
    for k in np.arange(0.93, 1.0001, 0.0025):            # escala final = s0·1,04·k (≈ s0 ± 3 %)
        g = cv2.resize(gb, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        if g.shape[0] < tpl.shape[0] or g.shape[1] < tpl.shape[1]: continue
        r = cv2.matchTemplate(g, tpl, cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(r)
        if mejor is None or mx > mejor[0]: mejor = (mx, k, loc[0] - 150, loc[1] - 300)
    mx, k, dx, dy = mejor
    f = cv2.resize(base, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    M = np.float32([[1, 0, -dx], [0, 1, -dy]])
    return cv2.warpAffine(f, M, (qp.shape[1], qp.shape[0]), flags=cv2.INTER_LINEAR), mx

def lisas(*ims, umbral=6.0):
    """Píxeles sin bordes en ninguna imagen (tolera el desfase de 1/60 s entre bruto y proxy al hablar)."""
    m = np.ones(ims[0].shape[:2], bool)
    for im in ims:
        g = cv2.GaussianBlur(cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 1.0)
        mag = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)) / 8
        m &= mag < umbral
    m[:20] = False; m[1600:] = False; m[:, :10] = False; m[:, 960:] = False   # marco y controles de la ventana
    return m

def suavizar(im): return cv2.GaussianBlur(im, (0, 0), 1.2)

def pesos_trilineales(X):
    x = np.clip(X / 255.0 * (N - 1), 0, N - 1 - 1e-6)
    i0 = np.floor(x).astype(int); f = x - i0
    filas, cols, vals = [], [], []
    n = len(X); idx = np.arange(n)
    for dr in (0, 1):
        for dg in (0, 1):
            for db in (0, 1):
                w = (f[:, 0] if dr else 1 - f[:, 0]) * (f[:, 1] if dg else 1 - f[:, 1]) * (f[:, 2] if db else 1 - f[:, 2])
                c = ((i0[:, 2] + db) * N + (i0[:, 1] + dg)) * N + (i0[:, 0] + dr)    # orden .cube: R el más rápido
                filas.append(idx); cols.append(c); vals.append(w)
    return sparse.csr_matrix((np.concatenate(vals), (np.concatenate(filas), np.concatenate(cols))), shape=(n, N ** 3))

def laplaciano():
    filas, cols, vals, k = [], [], [], 0
    for b in range(N):
        for g in range(N):
            for r in range(N):
                for eje in range(3):
                    p = [r, g, b]
                    if p[eje] == 0 or p[eje] == N - 1: continue
                    for d, w in ((-1, 1.0), (0, -2.0), (1, 1.0)):
                        q = p.copy(); q[eje] += d
                        filas.append(k); cols.append((q[2] * N + q[1]) * N + q[0]); vals.append(w)
                    k += 1
    return sparse.csr_matrix((vals, (filas, cols)), shape=(k, N ** 3))

LAP = laplaciano()

def ajustar(X, Y, lam=0.3, rondas=2):
    """Rejilla N³ que lleva X a Y (0–255). Cada celda pesa por igual aunque tenga pocos píxeles (labios, saturados)."""
    A = pesos_trilineales(X)
    # peso por celda: 1/sqrt(nº de píxeles de su celda más cercana) → la pared no ahoga a la boca
    ci = np.round(np.clip(X / 255.0 * (N - 1), 0, N - 1)).astype(int)
    k = (ci[:, 2] * N + ci[:, 1]) * N + ci[:, 0]
    cnt = np.bincount(k, minlength=N ** 3)
    w = 1 / np.sqrt(cnt[k])
    usar = np.ones(len(X), bool)
    LtL = (LAP.T @ LAP).tocsc()
    for _ in range(rondas):
        Wd = sparse.diags(w * usar)
        AtWA = (A.T @ Wd @ A).tocsc()
        reg = lam * (w * usar).sum() / LAP.shape[0]
        T = spsolve((AtWA + reg * LtL + 1e-9 * sparse.identity(N ** 3)).tocsc(), A.T @ (Wd @ Y))
        res = np.abs(A @ T - Y).max(1)
        usar = res < max(6.0, 4 * np.median(res))     # fuera los píxeles que se movieron entre una captura y otra
    print(f'  ajuste: {usar.sum()}/{len(X)} píxeles, error medio {np.abs(A @ T - Y)[usar].mean():.2f} niveles')
    return np.asarray(T)

def aplicar(T, X):
    return pesos_trilineales(X) @ T

QB, QP, FP = [], [], []
for t in TS:
    qb, qp, fp = rgb(f'{D}/qb_{t}.png'), rgb(f'{D}/qp_{t}.png'), rgb(f'{D}/fp_{t}.png')
    fa, cc = alinear_archivo(fp, qp)
    print(f'{t}: archivo alineado con la captura (correlación {cc:.3f})')
    if cc < 0.95: print('  ⚠️ alineación dudosa: ¿es el mismo fotograma?')
    qb, qp, fa = suavizar(qb), suavizar(qp), suavizar(fa)
    m = lisas(qb, qp, fa)
    sub = np.zeros_like(m); sub[::3, ::3] = True; m &= sub   # submuestreo 1 de cada 9
    QB.append(qb[m]); QP.append(qp[m]); FP.append(fa[m])
QB, QP, FP = map(np.concatenate, (QB, QP, FP))

print('G (pantalla → archivo), con las parejas proxy en QuickTime / proxy en el archivo:')
G = ajustar(QP, FP)
objetivo = np.clip(aplicar(G, QB), 0, 255)
print('F (proxy-base → archivo que QuickTime pinta como el bruto):')
F = ajustar(FP, objetivo)

# salida a 33³ interpolando la rejilla 17³
M = 33; g = np.linspace(0, 255, M)
bb, gg, rr = np.meshgrid(g, g, g, indexing='ij')
grid = np.stack([rr.ravel(), gg.ravel(), bb.ravel()], 1)
out = np.clip(aplicar(F, grid) / 255.0, 0, 1)
with open(OUT, 'w') as f:
    f.write(f'LUT_3D_SIZE {M}\n')
    for v in out: f.write(f'{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n')
print('→', OUT)
