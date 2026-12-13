# comparar_hdr.py BRUTO.npy OTRO.npy [OTRO2.npy …]      (estándar desde 2026-12-13, Lucas: subject6-gymshark)
# Compara un bruto HDR TAL COMO LO PINTA LA PANTALLA (captura de herramientas/captura_hdr.sh: 1.0 = blanco normal, las
# luces HDR pasan de 1.0) con su versión SDR del mismo instante y MISMO encuadre: el proxy. No busca igualdad de
# brillo (un SDR no puede pasar del blanco); busca que no se oscurezca de más y que el TONO sea el mismo. Mira:
# - brillo: código del SDR / código del bruto en piel, labios y mediana de la imagen. Con la conversión de Apple
#   (proxy.sh en Mac) sale 0,80–0,92. Por debajo de 0,75 el vídeo se ve OSCURO al lado del bruto (la cadena antigua,
#   igualada a capturas normales de QuickTime, daba 0,55–0,60: «sigo viendo demasiado oscuro»). Por encima de 0,97
#   se han quemado las luces.
# - tono (en luz lineal, no depende del brillo): R/G y B/G del SDR frente al bruto en piel y en la zona lisa más
#   grande del fondo (±5 %). libplacebo en este mismo bruto: pared B/G +14 % (menos cálida) → no pasa.
# - labios: el 12 % de píxeles más rojos de la boca, elegidos en cada imagen por separado (la boca se mueve 1/60 s
#   entre bruto y proxy), con el bruto igualado de exposición: croma de Lab ±8 % y Δa* ±3. Con la conversión de Apple
#   salen +4…+7 % y Δa* +1,5…+2,7 (un punto más de contraste en el labio; a la vista, iguales).
# Sale con código 1 si algo no pasa. Para render/export (con zoom y rótulos) se compara contra el PROXY con las
# capturas .png y comparar_cara.py: ahí sí se busca igualdad.
import sys, numpy as np, cv2

def lin(c): c = np.clip(c, 0, None); return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def u8(a): return (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)[..., ::-1]
def lab_a(a):  # a* de Lab, para elegir los labios
    return cv2.cvtColor(u8(a), cv2.COLOR_BGR2Lab).astype(np.float32)[..., 1] - 128
def cara(bgr):
    g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    fs = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml').detectMultiScale(g, 1.1, 5, minSize=(40, 40))
    return None if len(fs) == 0 else max(fs, key=lambda f: f[2] * f[3])
def fondo(a):  # la zona lisa (poca textura) y clara más grande: bloque de 1/8 del ancho con menor desviación
    h, w = a.shape[:2]; n = w // 8; mejor = None
    for y in range(0, h - n, n // 2):
        for x in range(0, w - n, n // 2):
            z = a[y:y + n, x:x + n]; s = z.std(axis=(0, 1)).mean() / max(z.mean(), 1e-3)
            if z.mean() > 0.35 and (mejor is None or s < mejor[0]): mejor = (s, y, x)
    if mejor is None: return None
    m = np.zeros((h, w), bool); m[mejor[1]:mejor[1] + n, mejor[2]:mejor[2] + n] = True; return m

b = np.load(sys.argv[1]); mal = False
for p in sys.argv[2:]:
    o = np.load(p)
    if o.shape != b.shape: o = cv2.resize(o, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_AREA)
    med = np.median(o.max(2)) / np.median(b.max(2)); txt = [f'mediana {med:.2f}']; ok = 0.70 <= med <= 0.97
    zs = {}
    caja = cara(u8(o))
    if caja is not None:
        x, y, w, h = caja
        zp = np.zeros(b.shape[:2], bool)
        zp[y + int(.45 * h):y + int(.62 * h), x + int(.18 * w):x + int(.38 * w)] = True
        zp[y + int(.45 * h):y + int(.62 * h), x + int(.62 * w):x + int(.82 * w)] = True
        bx = (slice(y + int(.66 * h), y + int(.88 * h)), slice(x + int(.30 * w), x + int(.70 * w)))
        zs['piel'] = zp
        kk = lin(o[bx]).mean() / max(lin(b[bx]).mean(), 1e-6)             # bruto igualado de exposición en la boca
        def enc(l): return np.where(l <= 0.0031308, l * 12.92, 1.055 * np.clip(l, 0, None) ** (1 / 2.4) - 0.055)
        def labios(a):
            A = cv2.cvtColor(u8(a), cv2.COLOR_BGR2Lab).astype(np.float32); m = A[..., 1] >= np.percentile(A[..., 1], 88)
            return A[m][:, 1].mean() - 128, A[m][:, 2].mean() - 128
        ab, bb = labios(enc(lin(b[bx]) * kk)); ao, bo = labios(o[bx]); cr = np.hypot(ao, bo) / np.hypot(ab, bb)
        txt.append(f'labios: croma {100 * (cr - 1):+.0f} % · Δa* {ao - ab:+.1f}')
        if abs(cr - 1) > 0.08 or abs(ao - ab) > 3: ok = False
    else: txt.append('sin cara')
    zf = fondo(o)
    if zf is not None: zs['fondo'] = zf
    for nom, z in zs.items():
        mb = b[z].mean(0); mo = o[z].mean(0); lb, lo = lin(mb), lin(mo)
        br = mo.max() / mb.max(); rg = (lo[0] / lo[1]) / (lb[0] / lb[1]); bg = (lo[2] / lo[1]) / (lb[2] / lb[1])
        txt.append(f'{nom}: brillo {br:.2f} · R/G {100 * (rg - 1):+.0f} % · B/G {100 * (bg - 1):+.0f} %')
        if not (0.75 <= br <= 0.97) or abs(rg - 1) > 0.05 or abs(bg - 1) > 0.05: ok = False
    print(f"{p.rsplit('/', 1)[-1]}: " + ' | '.join(txt) + (' → OK' if ok else ' → NO PASA')); mal |= not ok
sys.exit(1 if mal else 0)
