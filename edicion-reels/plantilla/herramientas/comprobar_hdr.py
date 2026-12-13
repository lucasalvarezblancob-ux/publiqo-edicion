#!/usr/bin/env python3
# Comprueba que un vídeo HDR se ve como el bruto EN ESTA PANTALLA (Mac): captura el bruto y el vídeo en HDR real
# (captura_hdr.sh, 1,0 = blanco normal), coloca el bruto con el mismo encuadre y los compara. Obligatorio antes de entregar.
# Uso: herramientas/comprobar_hdr.py DIR VIDEO T1 [T2 …]     (DIR = carpeta de capa_hdr.sh; T = segundos del edit; 4+ instantes)
#   → una línea por instante y DIR/comprobacion/comparacion_<t>s.jpg (BRUTO | VIDEO, oscurecidos igual ÷K para que el
#     brillo HDR quepa en una foto normal: sirven para comparar entre columnas, no para juzgar el brillo real).
# Pasa si la diferencia media con el bruto es ≤ 0,03 y la mediana queda a ±3 % (subject6: 0,011–0,023; un SDR da ~0,05).
# Los textos de encima cuentan como diferencia: elige instantes con poco texto.
# Fuera de Mac no hay captura de pantalla: compara la señal de los archivos (comprueba el montaje, no los datos de luz).
import os, platform, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hdr_comun import H, leer_plan, origen, sonda, afin
D, V = os.path.abspath(sys.argv[1]), sys.argv[2]; K = float(os.environ.get('K', 1.45))
PUBLICO = os.environ.get('PUBLICO', os.path.join(os.path.dirname(H), 'estudio', 'public')); CW, CH, plan = leer_plan(D)
S = D + '/comprobacion'; os.makedirs(S, exist_ok=True)
MAC = platform.system() == 'Darwin'
def senal(arch, t):   # sin Mac: la señal HLG del archivo (0–1), no lo que pinta la pantalla
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', arch, '-frames:v', '1', '-vf', 'scale=1080:-2:in_color_matrix=bt2020:in_range=tv:out_range=pc,format=rgb48le', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return (np.frombuffer(r, np.uint16).reshape(-1, 1080, 3) / 65535).astype(np.float32)
def cap(arch, pref, t):
    if not MAC: return senal(arch, t)
    f = f'{pref}_{t}.npy'
    if os.path.exists(f): os.remove(f)
    for _ in range(3):   # a veces la primera captura no sale
        subprocess.run([H + '/captura_hdr.sh', arch, pref, str(t)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(f): return np.load(f)
    sys.exit(f'no se pudo capturar {arch} en {t} s')
def rot(img, txt):
    cv2.rectangle(img, (0, 0), (img.shape[1], 54), (0, 0, 0), -1); cv2.putText(img, txt, (14, 38), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA); return img
mal = 0
for te in [float(x) for x in sys.argv[3:]]:
    f = round(te * 30); es = plan.get(f)
    if not es: print(f'{te:6.1f}s: sin bruto en ese fotograma'); continue
    e = es[-1]; o = origen(e['src'], D, PUBLICO); tb = round((o.get('ini') or 0) + int(e['n']) / 30, 3)
    b = cap(o['bruto'], S + '/b', tb); v = cap(V, S + '/v', round(f / 30, 3)); hh, ww = v.shape[:2]
    bz = cv2.warpAffine(b, afin(e['q'], b.shape[1], b.shape[0], ww / CW), (ww, hh), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    dif = float(np.abs(v - bz).mean()); mb, mv = np.percentile(bz.max(2), [25, 50, 75, 99]), np.percentile(v.max(2), [25, 50, 75, 99]); ok = dif <= 0.03 and abs(mv[1] / mb[1] - 1) <= 0.03; mal += not ok
    print(f'{te:6.1f}s  bruto p25/50/75/99 ' + ' '.join('%.2f' % x for x in mb) + ' · vídeo ' + ' '.join('%.2f' % x for x in mv) + f' · diferencia media {dif:.3f} · ' + ('OK' if ok else 'NO PASA'))
    cols = [rot((np.clip(a / K, 0, 1) * 255 + 0.5).astype(np.uint8)[..., ::-1].copy(), n) for a, n in ((bz, 'BRUTO'), (v, 'VIDEO'))]
    cv2.imwrite(f'{S}/comparacion_{te:05.1f}s.jpg', np.hstack([cols[0], np.zeros((hh, 12, 3), np.uint8), cols[1]]), [cv2.IMWRITE_JPEG_QUALITY, 92])
    for p in ('b', 'v'):
        for x in os.listdir(S):
            if x.startswith(p + '_') and (x.endswith('.npy') or x.endswith('.png')): os.remove(os.path.join(S, x))
sys.exit(1 if mal else 0)
