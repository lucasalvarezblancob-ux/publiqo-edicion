#!/usr/bin/env python3
# Comprueba que un vídeo HDR se ve como el bruto EN ESTA PANTALLA (Mac): captura el bruto y el vídeo en HDR real
# (captura_hdr.sh, 1,0 = blanco normal), coloca el bruto con el mismo encuadre y los compara. Obligatorio antes de entregar.
# Uso: herramientas/comprobar_hdr.py DIR VIDEO T1 [T2 …]     (DIR = carpeta de capa_hdr.sh; T = segundos del edit; 4+ instantes)
#   → una línea por instante y DIR/comprobacion/comparacion_<t>s.jpg (BRUTO | VIDEO, oscurecidos igual ÷K para que el
#     brillo HDR quepa en una foto normal: sirven para comparar entre columnas, no para juzgar el brillo real).
# Pasa si la diferencia SUAVIZADA con el bruto es ≤ 0,03 y la mediana queda a ±3 %. Suavizada = las dos imágenes
# desenfocadas (1/24 del ancho) antes de restar: mide color y brillo, que es lo que se comprueba, y no el grano, la
# textura fina ni un píxel de desajuste (planos a pulso: sin suavizar daba 0,04–0,07 con el color clavado; sushihe,
# 2026-12-13). La diferencia sin suavizar también se escribe (subject6: 0,011–0,023; un SDR da ~0,05). El umbral de la
# suavizada es criterio de las sesiones de Claude, no del creador.
# El fotograma del bruto se busca, no se calcula: se saca el que monta montar_hdr.py y se localiza entre los vecinos
# del bruto por parecido (con proxies de ventana sobre brutos a 60 fps, ini + n/30 se iba hasta 2 fotogramas).
# Los textos de encima cuentan como diferencia: elige instantes con poco texto.
# Fuera de Mac (o con SENAL=1) no hay captura de pantalla: compara la señal de los archivos (comprueba el montaje, no
# los datos de luz ni cómo lo pinta la pantalla).
import os, platform, re, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hdr_comun import H, leer_plan, origen, sonda, afin
D, V = os.path.abspath(sys.argv[1]), sys.argv[2]; K = float(os.environ.get('K', 1.45))
PUBLICO = os.environ.get('PUBLICO', os.path.join(os.path.dirname(H), 'estudio', 'public')); CW, CH, plan = leer_plan(D)
S = D + '/comprobacion'; os.makedirs(S, exist_ok=True)
MAC = platform.system() == 'Darwin' and not os.environ.get('SENAL')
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
def fotograma_bruto(o, n, tb):
    """Segundo del bruto (y duración de su fotograma) del fotograma n del proxy, tal como lo coge montar_hdr.py."""
    w, h, _ = sonda(o['bruto']); gw, gh = 192, round(192 * h / w / 2) * 2; N = gw * gh
    esc = f'scale={gw}:{gh}:flags=area,format=gray'
    c = ['ffmpeg', '-v', 'error'] + (['-ss', str(o['ini'])] if o.get('ini') else []) + (['-t', str(o['dur'])] if o.get('dur') else []) + ['-i', o['bruto'], '-an', '-sn', '-dn', '-map', '0:v:0',
         '-vf', f"fps=30:round={o.get('redondeo', 'up')},select=eq(n\\,{n}),{esc}", '-frames:v', '1', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-']
    ref = subprocess.run(c, capture_output=True).stdout
    if len(ref) != N: return tb, 1 / 60, None
    ref = np.frombuffer(ref, np.uint8).astype(np.float32)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'info', '-copyts', '-ss', str(max(0, tb - 0.12)), '-i', o['bruto'], '-an', '-sn', '-dn', '-map', '0:v:0',
                        '-vf', esc + ',showinfo', '-frames:v', '15', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], capture_output=True)
    ts = [float(x) for x in re.findall(r'pts_time:([0-9.]+)', r.stderr.decode('utf8', 'replace'))]; fr = np.frombuffer(r.stdout, np.uint8).astype(np.float32)
    k = min(len(ts), len(fr) // N)
    if k < 2: return tb, 1 / 60, None
    d = [float(np.abs(fr[i * N:(i + 1) * N] - ref).mean()) for i in range(k)]; i = int(np.argmin(d)); dur = float(np.median(np.diff(ts[:k])))
    return ts[i], dur, round((ts[i] - tb) / dur)
def suave(a): k = max(3, a.shape[1] // 24); return cv2.blur(a, (k, k))
def rot(img, txt):
    cv2.rectangle(img, (0, 0), (img.shape[1], 54), (0, 0, 0), -1); cv2.putText(img, txt, (14, 38), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA); return img
mal = 0
for te in [float(x) for x in sys.argv[3:]]:
    f = round(te * 30); es = plan.get(f)
    if not es: print(f'{te:6.1f}s: sin bruto en ese fotograma'); continue
    e = es[-1]; o = origen(e['src'], D, PUBLICO); tb = (o.get('ini') or 0) + int(e['n']) / 30
    pts, dur, salto = fotograma_bruto(o, int(e['n']), tb)
    # la pantalla enseña el fotograma que contiene el instante (se pide su mitad); ffmpeg, el primero desde el instante
    b = cap(o['bruto'], S + '/b', round(pts + dur / 2 if MAC else max(0, pts - dur / 4), 4)); v = cap(V, S + '/v', round((f + 0.5) / 30 if MAC else max(0, (f - 0.25) / 30), 4)); hh, ww = v.shape[:2]
    bz = cv2.warpAffine(b, afin(e['q'], b.shape[1], b.shape[0], ww / CW), (ww, hh), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    dif = float(np.abs(v - bz).mean()); sua = float(np.abs(suave(v) - suave(bz)).mean())
    mb, mv = np.percentile(bz.max(2), [25, 50, 75, 99]), np.percentile(v.max(2), [25, 50, 75, 99]); ok = sua <= 0.03 and abs(mv[1] / mb[1] - 1) <= 0.03; mal += not ok
    donde = f'bruto en {pts:.3f} s' + ('' if salto is None else f' ({salto:+d} fot. sobre el calculado)' if salto else '') + (' (fotograma calculado, no localizado)' if salto is None else '')
    print(f'{te:6.1f}s  bruto p25/50/75/99 ' + ' '.join('%.2f' % x for x in mb) + ' · vídeo ' + ' '.join('%.2f' % x for x in mv) + f' · diferencia suavizada {sua:.3f} (sin suavizar {dif:.3f}) · {donde} · ' + ('OK' if ok else 'NO PASA'))
    cols = [rot((np.clip(a / K, 0, 1) * 255 + 0.5).astype(np.uint8)[..., ::-1].copy(), n) for a, n in ((bz, 'BRUTO'), (v, 'VIDEO'))]
    cv2.imwrite(f'{S}/comparacion_{te:05.1f}s.jpg', np.hstack([cols[0], np.zeros((hh, 12, 3), np.uint8), cols[1]]), [cv2.IMWRITE_JPEG_QUALITY, 92])
    for p in ('b', 'v'):
        for x in os.listdir(S):
            if x.startswith(p + '_') and (x.endswith('.npy') or x.endswith('.png')): os.remove(os.path.join(S, x))
sys.exit(1 if mal else 0)
