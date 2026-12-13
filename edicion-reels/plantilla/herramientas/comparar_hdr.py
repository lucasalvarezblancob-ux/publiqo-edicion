# comparar_hdr.py BRUTO.npy OTRO.npy [OTRO2.npy …]      (estándar desde 2026-12-13, Lucas: subject6-gymshark)
# Compara un bruto HDR TAL COMO LO PINTA LA PANTALLA (captura de herramientas/captura_hdr.sh: 1.0 = blanco normal, las
# luces HDR pasan de 1.0) con su versión SDR del mismo instante y MISMO encuadre: el proxy. Mira:
# - brillo: código del SDR / código del bruto en piel, fondo y mediana de la imagen: 0,90–1,08. Con proxy.sh en Mac
#   (conversión de Apple + apple-sdr-igualar.cube) sale 0,99–1,00: los medios quedan IGUAL que el bruto y solo lo que
#   en el bruto pasa del blanco normal (ropa blanca, sol) queda comprimido. La conversión de Apple sola daba
#   0,84–0,90 (Lucas, con el edit al lado del bruto: «veo bastantes diferencias») y la cadena antigua, igualada a
#   capturas normales de QuickTime, 0,55–0,60 («sigo viendo demasiado oscuro»).
#   ⚠️ La referencia se mueve: el Mac pinta el mismo bruto HDR distinto según el brillo de pantalla y la luz de la
#   sala (mismo fotograma con una hora y media de diferencia: pared 0,76 → 0,72, pantalón 0,31 → 0,23; con los mismos
#   proxies, piel R/G de −1 % a −5 % y labios de 0 % a +8 %). Captura SIEMPRE bruto y proxy seguidos, y si algo
#   queda justo en el límite repite la medida en otro momento antes de tocar nada.
# - tono (en luz lineal, no depende del brillo): R/G y B/G del SDR frente al bruto en piel y en la zona lisa más
#   grande del fondo que en el bruto no pase del blanco normal (±5 %; en la piel ±6 %, por lo que se mueve la referencia). libplacebo en este mismo bruto:
#   pared B/G +14 % (menos cálida) → no pasa. La conversión de Apple sola: pared B/G +3…+5 % (gris lila).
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
def fondo(a, ref):  # la zona lisa (poca textura) y clara más grande: bloque de 1/8 del ancho con menor desviación.
    # Se prefiere una zona que en el bruto NO pase del blanco normal (< 0,95): un plato o una bandeja blanca bajo un
    # foco es la zona más lisa, pero en el bruto es HDR y en SDR no cabe: su brillo saldría siempre bajo (0,65–0,83 en
    # los brutos de Sushi He). Si solo hay zonas así, se usa la más lisa y se juzga solo el tono (devuelve hdr=True).
    h, w = a.shape[:2]; n = w // 8; mejor = None; mejor_hdr = None
    for y in range(0, h - n, n // 2):
        for x in range(0, w - n, n // 2):
            z = a[y:y + n, x:x + n]; s = z.std(axis=(0, 1)).mean() / max(z.mean(), 1e-3)
            if z.mean() <= 0.35: continue
            if ref[y:y + n, x:x + n].max(2).mean() < 0.95:
                if mejor is None or s < mejor[0]: mejor = (s, y, x)
            elif mejor_hdr is None or s < mejor_hdr[0]: mejor_hdr = (s, y, x)
    hdr = mejor is None; mejor = mejor or mejor_hdr
    if mejor is None: return None, False
    m = np.zeros((h, w), bool); m[mejor[1]:mejor[1] + n, mejor[2]:mejor[2] + n] = True; return m, hdr

b = np.load(sys.argv[1]); mal = False
for p in sys.argv[2:]:
    o = np.load(p)
    if o.shape != b.shape: o = cv2.resize(o, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_AREA)
    med = np.median(o.max(2)) / np.median(b.max(2)); txt = [f'mediana {med:.2f}']; ok = 0.90 <= med <= 1.08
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
    zf, fondo_hdr = fondo(o, b)
    if zf is not None: zs['fondo'] = zf
    for nom, z in zs.items():
        mb = b[z].mean(0); mo = o[z].mean(0); lb, lo = lin(mb), lin(mo)
        br = mo.max() / mb.max(); rg = (lo[0] / lo[1]) / (lb[0] / lb[1]); bg = (lo[2] / lo[1]) / (lb[2] / lb[1])
        solo_tono = nom == 'fondo' and fondo_hdr
        txt.append(f'{nom}: brillo {br:.2f}' + (' (en el bruto pasa del blanco: no cuenta)' if solo_tono else '') + f' · R/G {100 * (rg - 1):+.0f} % · B/G {100 * (bg - 1):+.0f} %')
        tol = 0.06 if nom == 'piel' else 0.05
        if (not solo_tono and not (0.90 <= br <= 1.08)) or abs(rg - 1) > tol or abs(bg - 1) > tol: ok = False
    print(f"{p.rsplit('/', 1)[-1]}: " + ' | '.join(txt) + (' → OK' if ok else ' → NO PASA')); mal |= not ok
sys.exit(1 if mal else 0)
