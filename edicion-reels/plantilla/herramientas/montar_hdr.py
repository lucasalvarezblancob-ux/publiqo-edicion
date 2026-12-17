#!/usr/bin/env python3
# Montaje en HDR directamente desde los BRUTOS (estándar desde 2026-12-13, subject6-gymshark). La imagen no pasa por
# ninguna conversión de color: cada fotograma sale del bruto (HLG, 10 bits), se coloca donde lo ponía la composición de
# Remotion (cortes, zooms, encuadre) y encima va la capa de textos que renderiza Remotion sobre transparente.
# Uso:  herramientas/montar_hdr.py DIR [SALIDA.mov] [F_INI F_FIN]
#   DIR = carpeta de herramientas/capa_hdr.sh (capa.mov, plan.jsonl, audio.wav). Salida por defecto DIR/montaje-hdr.mov
#   (HEVC Main10 HLG 90 Mb/s, con los datos de luz del iPhone ya puestos: ver sellar_hdr.py) y DIR/lux.txt.
# Variables: BLANCO=auto (luz a la que va el blanco de textos y gráficos: por defecto se calcula sola, un 30 % por encima de
#   las luces altas del plano más claro, entre 0,6 y 1,0 — 0,6 en interior, 1,0 a pleno sol; un número la fija a mano. 0.45 ≈ blanco
#   normal de pantalla) · BITRATE=90M · HILOS=5 · AF="volume=8dB,alimiter=…" (filtro de audio al unir) · PUBLICO=estudio/public
# Límites: todos los brutos de <Bruto> tienen que ser HDR HLG (iPhone); un clip SDR va dentro de la composición con
#   <Video> normal y sale en la capa. Sin filtros ni máscaras sobre el bruto. Cada tramo se decodifica desde el principio
#   de la ventana de su proxy: con brutos de muchos minutos, haz proxies por ventana (INI/DUR en proxy.sh).
import bisect, json, math, os, platform, subprocess, sys
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hdr_comun import H as HERR, leer_plan, origen, sonda, afin, cubre, compilar

args = sys.argv[1:]; D = os.path.abspath(args[0]); OUT = os.path.abspath(args[1]) if len(args) > 1 and not args[1].isdigit() else os.path.join(D, 'montaje-hdr.mov')
nums = [int(a) for a in args[1:] if a.isdigit()]
PUBLICO = os.environ.get('PUBLICO', os.path.join(os.path.dirname(HERR), 'estudio', 'public')); BLANCO = os.environ.get('BLANCO', 'auto')
CW, CH, plan = leer_plan(D)
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=width,height,nb_read_packets', '-of', 'json', D + '/capa.mov'], capture_output=True, text=True).stdout)['streams'][0]
W, Hh, TOTAL = pr['width'], pr['height'], int(pr['nb_read_packets']); E = W / CW
F0, F1 = (nums + [0, TOTAL - 1])[:2] if len(nums) >= 2 else (0, TOTAL - 1)
MAC = platform.system() == 'Darwin'

# ---- de dónde sale cada fotograma
ORI = {}
def ori(src):
    if src not in ORI:
        o = dict(origen(src, D, PUBLICO)); o['w'], o['h'], tr = sonda(o['bruto'])
        if tr != 'arib-std-b67': sys.exit(f"{o['bruto']} no es HDR HLG ({tr or 'sin etiqueta'}): este vídeo va por el camino SDR (render normal de Remotion).")
        ORI[src] = o
    return ORI[src]
NFR = {}   # src → fotogramas del proxy (Remotion se queda en el último si se pide uno más allá del final)
def nfr(src):
    if src not in NFR:
        r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', os.path.join(PUBLICO, src)], capture_output=True, text=True)
        NFR[src] = int(r.stdout.strip().split(',')[0] or 10**9)
    return NFR[src]
usos = {}   # src → [índice de fotograma del proxy] en orden de salida
for f in range(F0, F1 + 1):
    for e in plan.get(f, []): e['j'] = min(int(math.floor(e['n'] + 1e-4)), nfr(e['src']) - 1); ori(e['src']); usos.setdefault(e['src'], []).append(e['j'])

# ---- luz de los textos: sola, según lo que brilla la escena (2026-12-17, primera-salida-bici)
def blanco_auto():
    """El blanco de los textos va un 30 % por encima de las luces altas del plano MÁS claro del vídeo (p99 de la luz lineal
    de la imagen, el mayor entre ~16 fotogramas repartidos), entre 0,6 y 1,0. En interior da 0,6 (lo de siempre); al sol
    sube a 1,0: con 0,6 fijo, un rótulo sobre una fachada al sol quedaba MÁS OSCURO que el fondo y se veía apagado.
    Medido en pantalla (captura_hdr.sh, 1,0 = blanco normal) con el acento lima sobre una fachada a 1,30:
    BLANCO 0,6 → 1,03 (apagado) · 0,8 → 1,25 · 0,9 → 1,31 (igual que el fondo) · 1,0 → 1,40 (por encima: bien)."""
    fs = [f for f in range(F0, F1 + 1) if plan.get(f)]; p99 = []
    for f in fs[::max(1, len(fs) // 16)][:20]:
        e = plan[f][0]
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f"{e['j'] / 30:.3f}", '-i', os.path.join(PUBLICO, e['src']), '-frames:v', '1', '-vf',
                            'scale=270:-2:in_color_matrix=bt2020:in_range=tv:out_range=pc,format=rgb48le', '-f', 'rawvideo', '-'], capture_output=True).stdout
        if not r: continue
        v = np.frombuffer(r, np.uint16).astype(np.float32).reshape(-1, 3) / 65535
        lin = np.where(v <= 0.5, v * v / 3, (np.exp((v - 0.55991073) / 0.17883277) + 0.28466892) / 12)
        p99.append(float(np.percentile(lin @ np.array([0.2627, 0.6780, 0.0593], np.float32), 99)))
    if not p99: return 0.6, None
    esc = float(max(p99)); return min(1.0, max(0.6, round(esc * 1.3, 2))), esc
if str(BLANCO).lower() == 'auto':
    BLANCO, _esc = blanco_auto(); print(f"BLANCO auto = {BLANCO:.2f}" + (f" (luces altas de la escena: {_esc:.2f})" if _esc is not None else " (sin muestras)"), flush=True)
else: BLANCO = float(BLANCO)

class Lector:   # fotogramas de un bruto en el orden en que se piden; cada tramo creciente es un ffmpeg
    def __init__(s, src): s.src, s.o, s.cola, s.p, s.ult, s.buf = src, ORI[src], usos[src], None, None, None; s.k = 0; s.n = s.o['w'] * s.o['h'] * 6
    def abrir(s):
        js = [s.cola[s.k]]; k = s.k + 1
        while k < len(s.cola) and s.cola[k] >= js[-1]:
            if s.cola[k] > js[-1]: js.append(s.cola[k])
            k += 1
        r = []
        for j in js:
            if r and j == r[-1][1] + 1: r[-1][1] = j
            else: r.append([j, j])
        sel = '+'.join(f'between(n\\,{a}\\,{b})' for a, b in r); o = s.o
        c = ['ffmpeg', '-v', 'error'] + (['-ss', str(o['ini'])] if o.get('ini') else []) + (['-t', str(o['dur'])] if o.get('dur') else []) + ['-i', o['bruto'], '-an', '-sn', '-dn', '-map', '0:v:0',
             '-vf', f"fps=30:round={o.get('redondeo', 'up')},select={sel},scale=in_color_matrix=bt2020:in_range=tv:out_range=pc:flags=bicubic+accurate_rnd+full_chroma_int,format=rgb48le", '-fps_mode', 'passthrough', '-f', 'rawvideo', '-']
        s.p = subprocess.Popen(c, stdout=subprocess.PIPE, bufsize=s.n); s.ult = None
    def dame(s):
        j = s.cola[s.k]; s.k += 1
        if s.p is None or (s.ult is not None and j < s.ult): s.cerrar(); s.k -= 1; s.abrir(); s.k += 1
        if j != s.ult:
            b = s.p.stdout.read(s.n)
            if len(b) != s.n: sys.exit(f"{s.o['bruto']}: no llega el fotograma {j} del proxy {s.src} (¿ini/dur/redondeo distintos de los del proxy?)")
            s.buf, s.ult = b, j
        return s.buf
    def cerrar(s):
        if s.p: s.p.stdout.close(); s.p.kill(); s.p.wait(); s.p = None
LECT = {src: Lector(src) for src in usos}

# ---- capa de Remotion (sRGB) → señal HLG BT.2020
M = np.array([[0.6274, 0.3293, 0.0433], [0.0691, 0.9195, 0.0114], [0.0164, 0.0880, 0.8956]], np.float32)
x = np.arange(65536, dtype=np.float32) / 65535; LIN = np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4).astype(np.float32)
def hlg(e):
    e = np.clip(e, 0, 1); return np.where(e <= 1 / 12, np.sqrt(3 * e), 0.17883277 * np.log(np.maximum(12 * e - 0.28466892, 1e-6)) + 0.55991073)

def fotograma(t):
    capas, c = t; img = None
    for e, v in capas:
        o = ORI[e['src']]; s = np.frombuffer(v, np.uint16).reshape(o['h'], o['w'], 3); A = afin(e['q'], o['w'], o['h'], E)
        entero = cubre(e['q'], E, W, Hh) and e['o'] >= 0.999
        if entero and (o['w'], o['h']) == (W, Hh) and np.allclose(A, [[1, 0, 0], [0, 1, 0]], atol=1e-6): img = s; continue
        capa = cv2.warpAffine(s, A, (W, Hh), flags=cv2.INTER_LANCZOS4 if A[0, 0] >= 0.99 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        if entero: img = capa; continue
        base = np.zeros((Hh, W, 3), np.float32) if img is None else img.astype(np.float32)
        x0, y0, x1, y1, x2, y2 = [q * E for q in e['q']]; m = np.zeros((Hh, W), np.float32)
        cv2.fillConvexPoly(m, np.int32([[x0, y0], [x1, y1], [x1 + x2 - x0, y1 + y2 - y0], [x2, y2]]), float(e['o']), lineType=cv2.LINE_AA)
        img = (base * (1 - m[..., None]) + capa.astype(np.float32) * m[..., None] + 0.5).astype(np.uint16)
    if img is None: img = np.zeros((Hh, W, 3), np.uint16)
    if c is not None:
        o = np.frombuffer(c, np.uint16).reshape(Hh, W, 4); filas = np.flatnonzero(o[..., 3].any(axis=1))
        if len(filas):
            y0, y1 = filas[0], filas[-1] + 1; r = o[y0:y1]; a = r[..., 3:4].astype(np.float32) / 65535
            senal = hlg((LIN[r[..., :3]] @ M.T) * BLANCO).astype(np.float32) * 65535
            if not img.flags.writeable: img = img.copy()
            img[y0:y1] = np.clip(img[y0:y1].astype(np.float32) * (1 - a) + senal * a + 0.5, 0, 65535).astype(np.uint16)
    return img.tobytes()

AUDIO = D + '/audio.wav' if (F0, F1) == (0, TOTAL - 1) and os.path.exists(D + '/audio.wav') else None
TMP = OUT + '.sin-sellar.mov'
cod = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb48le', '-s', f'{W}x{Hh}', '-r', '30', '-i', '-'] + (['-i', AUDIO] if AUDIO else [])
cod += ['-vf', 'scale=in_range=pc:out_color_matrix=bt2020:out_range=tv:flags=bicubic+accurate_rnd,format=p010le,setparams=color_primaries=bt2020:color_trc=arib-std-b67:colorspace=bt2020nc:range=tv']
if MAC: cod += ['-c:v', 'hevc_videotoolbox', '-profile:v', 'main10', '-b:v', os.environ.get('BITRATE', '90M'), '-g', '30', '-allow_sw', '1']
else: cod += ['-c:v', 'libx265', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p10le', '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:keyint=30']
cod += ['-tag:v', 'hvc1', '-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc', '-color_range', 'tv']
if AUDIO: cod += (['-af', os.environ['AF']] if os.environ.get('AF') else []) + ['-c:a', 'aac', '-b:a', '256k', '-shortest']
sal = subprocess.Popen(cod + [TMP], stdin=subprocess.PIPE)
capa = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', D + '/capa.mov', '-vf', f"select=between(n\\,{F0}\\,{F1}),scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgba64le", '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, bufsize=W * Hh * 8)
pend = []
with ThreadPoolExecutor(int(os.environ.get('HILOS', 5))) as ex:
    for f in range(F0, F1 + 1):
        capas = [(e, LECT[e['src']].dame()) for e in plan.get(f, [])]; c = capa.stdout.read(W * Hh * 8)
        if len(c) != W * Hh * 8: sys.exit(f'capa.mov se acaba en el fotograma {f}')
        pend.append(ex.submit(fotograma, (capas, c)))
        while len(pend) >= 8 or (f == F1 and pend): sal.stdin.write(pend.pop(0).result())
        if (f - F0) % 150 == 0: print(f'  fotograma {f}/{F1}', flush=True)
sal.stdin.close(); sal.wait()
for l in LECT.values(): l.cerrar()
if sal.returncode: sys.exit('ffmpeg ha fallado al codificar')

# ---- luz de escena por fotograma (del bruto que queda encima) y sellado
tablas = {}
def lux_de(bruto):
    if bruto not in tablas:
        t = ([], [])
        if MAC:
            r = subprocess.run([compilar('lux_leer'), bruto], capture_output=True, text=True).stdout.split('\n')
            l = [x.split() for x in r if len(x.split()) == 2]; t = ([float(a) for a, b in l], [int(b) for a, b in l])
        tablas[bruto] = t
    return tablas[bruto]
vals = []; ult = None; ref = None
for f in range(F0, F1 + 1):
    es = plan.get(f, [])
    if es:
        o = ORI[es[-1]['src']]; ref = ref or o['bruto']; ts, vs = lux_de(o['bruto'])
        if ts: ult = vs[min(len(ts) - 1, bisect.bisect_left(ts, (o.get('ini') or 0) + es[-1]['j'] / 30))]
    vals.append(ult)
LUX = os.path.join(D, 'lux.txt') if (F0, F1) == (0, TOTAL - 1) else OUT + '.lux.txt'
if any(v is not None for v in vals):
    prim = next(v for v in vals if v is not None); open(LUX, 'w').write(''.join(f'{v if v is not None else prim}\n' for v in vals))
else: LUX = None
c = [sys.executable, os.path.join(HERR, 'sellar_hdr.py'), TMP, OUT] + (['--bruto', ref] if ref else []) + (['--lux', LUX] if LUX else [])
subprocess.run(c, check=True); os.remove(TMP); print('hecho', OUT)
