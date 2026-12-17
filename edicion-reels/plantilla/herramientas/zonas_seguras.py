#!/usr/bin/env python3
# Zonas seguras de un reel vertical (interfaz de Instagram / TikTok). Obligatorio antes de renderizar y antes de entregar.
# Plantilla medida al píxel (1080×1920) en dos vídeos que la enseñan (cassie.schoonover DHlmz7kgmta y robertmckeaveney
# Dg6x99WzwX5, 2026-12-17); las dos coinciden. Las mismas medidas están en estudio/src/comun/zonas.ts: si cambias una, cambia la otra.
#
#   VER   herramientas/zonas_seguras.py VIDEO|IMAGEN… [-t S …] [-n 8] [-o hoja.jpg]
#         Hoja con la plantilla pintada encima: en rojo lo prohibido, en verde la zona segura y las franjas de gancho (G),
#         ojos (O), subtítulos (S) e imagen de abajo (I). Sirve con un render, un still, un bruto o una referencia.
#   MEDIR herramientas/zonas_seguras.py --capa DIR/capa.mov [--cada 1]   (todos los fotogramas: un «pop» se sale uno solo)
#         Con la capa transparente de capa_hdr.sh (o cualquier vídeo/PNG con transparencia: lo que va ENCIMA de la imagen),
#         mide en cada fotograma si algún texto o gráfico se sale de la zona segura y dice dónde, cuándo y por cuántos px.
#         Acaba con código 1 si algo se sale. Sombras y degradados suaves no cuentan (solo lo que tapa ≥ 60 %); lo que
#         ocupa la pantalla entera (un flash, un clip encima, franjas negras) se lista aparte como «pantalla completa».
#   Sin capa (render normal): REMOTION_SOLO_CAPA=1 npx remotion render <Comp> /tmp/capa.mov --codec=prores
#         --prores-profile=4444 --pixel-format=yuva444p10le --image-format=png --scale=0.5 --muted   (y después --capa).
import argparse, os, subprocess, sys
import numpy as np, cv2

W, H = 1080, 1920
SEGURA = (160, 240, 920, 1590)        # x0, y0, x1, y1: nada de texto ni gráficos fuera
GANCHO = (185, 340, 895, 507)         # gancho de texto: su sitio (vídeo 1); nunca por encima de y 240
OJOS = (620, 900)                     # línea de ojos de quien habla (nunca hacia y 415: demasiado arriba)
SUBS = (980, 1365)                    # subtítulos (por defecto top 1180); el texto nunca acaba por debajo de y 1480
IMG_ARRIBA = (287, 240, 793, 415)     # imagen / foto / ficha: arriba…
IMG_ABAJO = (287, 1157, 793, 1483)    # …o abajo, debajo de los subtítulos; nunca en los lados
TEXTO_MAX_Y = 1480

def fotograma(src, t):
    if src.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        im = cv2.imread(src)
    else:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf',
                            f'scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,format=bgr24',
                            '-f', 'rawvideo', '-'], capture_output=True).stdout
        im = np.frombuffer(r, np.uint8).reshape(H, W, 3).copy() if len(r) == W * H * 3 else None
    if im is None: sys.exit(f'No puedo leer {src} en {t} s')
    return cv2.resize(im, (W, H)) if im.shape[:2] != (H, W) else im

def pintar(im, etiqueta=''):
    x0, y0, x1, y1 = SEGURA
    rojo = im.copy(); rojo[:] = (0, 0, 230)
    fuera = np.ones((H, W), bool); fuera[y0:y1, x0:x1] = False
    im[fuera] = (0.68 * im[fuera] + 0.32 * rojo[fuera]).astype(np.uint8)
    cv2.rectangle(im, (x0, y0), (x1, y1), (60, 220, 60), 5)
    def franja(caja, letra, color):
        a, b, c, d = caja
        capa = im.copy(); cv2.rectangle(capa, (a, b), (c, d), color, -1); cv2.addWeighted(capa, 0.16, im, 0.84, 0, im)
        cv2.rectangle(im, (a, b), (c, d), color, 3)
        cv2.putText(im, letra, (a + 10, b + 44), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 0, 0), 8); cv2.putText(im, letra, (a + 10, b + 44), cv2.FONT_HERSHEY_SIMPLEX, 1.4, color, 3)
    franja(GANCHO, 'G', (0, 230, 255)); franja((x0, OJOS[0], x1, OJOS[1]), 'O', (255, 200, 0))
    franja((x0, SUBS[0], x1, SUBS[1]), 'S', (0, 230, 255)); franja(IMG_ABAJO, 'I', (255, 120, 255))
    if etiqueta:
        cv2.putText(im, etiqueta, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 9); cv2.putText(im, etiqueta, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
    return im

def dur(src):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip()
    return float(r) if r else 0.0

def ver(a):
    celdas = []
    for src in a.entradas:
        if src.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')): ts = [0.0]
        elif a.t: ts = a.t
        else:
            d = dur(src); ts = [round(0.4 + (d - 0.8) * i / max(1, a.n - 1), 2) for i in range(a.n)]
        for t in ts: celdas.append(pintar(fotograma(src, t), f'{t:g}s' if len(ts) > 1 or a.t else os.path.basename(src)[:28]))
    cols = min(len(celdas), a.columnas); filas = -(-len(celdas) // cols); cw, ch = (W // 2, H // 2) if len(celdas) > 1 else (W, H)
    hoja = np.zeros((filas * ch, cols * cw, 3), np.uint8)
    for i, c in enumerate(celdas):
        hoja[(i // cols) * ch:(i // cols + 1) * ch, (i % cols) * cw:(i % cols + 1) * cw] = cv2.resize(c, (cw, ch), interpolation=cv2.INTER_AREA)
    cv2.imwrite(a.o, hoja, [cv2.IMWRITE_JPEG_QUALITY, 88])
    x0, y0, x1, y1 = SEGURA
    print(f'{a.o}  ({len(celdas)} fotogramas). Verde = zona segura x {x0}–{x1}, y {y0}–{y1}; rojo = prohibido. G gancho y {GANCHO[1]}–{GANCHO[3]} · O ojos y {OJOS[0]}–{OJOS[1]} · S subtítulos y {SUBS[0]}–{SUBS[1]} · I imagen de abajo.')

def medir(a):
    src = a.capa
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,pix_fmt', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')
    if not any('/' in x for x in r): sys.exit(f'ERROR: no se puede leer {src} (¿existe? ¿es un vídeo?).')
    pix = next((x for x in r if '/' not in x), ''); num, den = next(x for x in r if '/' in x).split('/'); fps = float(num) / float(den)
    if 'a' not in pix.replace('gray', ''): sys.exit(f'{src} no tiene transparencia ({pix}): hace falta la capa de capa_hdr.sh (ProRes 4444) o un PNG con alfa.')
    w, h = W // 2, H // 2   # medio tamaño: 2 px de precisión, de sobra
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'select=not(mod(n\\,{a.cada})),alphaextract,scale={w}:{h}:flags=area,format=gray', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    x0, y0, x1, y1 = [v // 2 for v in SEGURA]; ymax = TEXTO_MAX_Y // 2
    avisos, completos, n = [], [], 0
    while True:
        b = p.stdout.read(w * h)
        if len(b) < w * h: break
        f = n * a.cada; n += 1
        op = np.frombuffer(b, np.uint8).reshape(h, w) >= 153   # tapa ≥ 60 %: letras y gráficos, no sombras ni degradados
        if not op.any(): continue
        if op.mean() > 0.5: completos.append(f); continue
        ys, xs = np.where(op); l, t, rr, bb = xs.min() * 2, ys.min() * 2, xs.max() * 2 + 2, ys.max() * 2 + 2
        fuera = op.copy(); fuera[y0:y1, x0:x1] = False
        if fuera.sum() < 12: continue   # menos de ~50 px de la composición: ruido del borde de una letra
        lados = []
        if l < SEGURA[0]: lados.append(f'izquierda {SEGURA[0] - l} px')
        if rr > SEGURA[2]: lados.append(f'derecha {rr - SEGURA[2]} px')
        if t < SEGURA[1]: lados.append(f'arriba {SEGURA[1] - t} px')
        if bb > SEGURA[3]: lados.append(f'abajo {bb - SEGURA[3]} px')
        avisos.append((f, ', '.join(lados), (l, t, rr, bb)))
    if p.wait() != 0 or n == 0: sys.exit(f'ERROR: no he podido leer los fotogramas de {src} (ffmpeg). Sin medir no vale.')
    def tramos(fs):
        out = []
        for f in fs:
            if out and f - out[-1][1] <= a.cada: out[-1][1] = f
            else: out.append([f, f])
        return out
    print(f'{src}: {n} fotogramas medidos (1 de cada {a.cada}), {fps:g} fps. Zona segura x {SEGURA[0]}–{SEGURA[2]}, y {SEGURA[1]}–{SEGURA[3]}.')
    if len(completos) > 0.5 * n:
        print(f'  ERROR: en {len(completos)} de {n} fotogramas la capa tapa más de media pantalla: no es una capa transparente (la composición pinta el vídeo o un fondo; los brutos van con <Bruto>). Así no se puede medir: usa el modo VER (hoja con la plantilla).'); return 2
    if completos: print('  Pantalla completa (mirar a ojo, no se mide): ' + ', '.join(f'{x / fps:.2f}–{y / fps:.2f} s' for x, y in tramos(completos)))
    if not avisos: print('  ✓ Nada se sale de la zona segura.'); return 0
    grupos = []
    for f, lados, caja in avisos:
        if grupos and f - grupos[-1]['fin'] <= a.cada and grupos[-1]['lados'].split(' ')[0::3] == lados.split(' ')[0::3]:
            g = grupos[-1]; g['fin'] = f; g['caja'] = (min(g['caja'][0], caja[0]), min(g['caja'][1], caja[1]), max(g['caja'][2], caja[2]), max(g['caja'][3], caja[3])); g['lados_max'].append(lados)
        else: grupos.append({'ini': f, 'fin': f, 'lados': lados, 'caja': caja, 'lados_max': [lados]})
    print(f'  ✗ {len(grupos)} tramo(s) con algo fuera de la zona segura:')
    for g in grupos:
        l, t, rr, bb = g['caja']
        peor = {}
        for s in g['lados_max']:
            for trozo in s.split(', '):
                lado, px = trozo.split(' ')[0], int(trozo.split(' ')[1]); peor[lado] = max(peor.get(lado, 0), px)
        print(f"    {g['ini'] / fps:6.2f}–{g['fin'] / fps:6.2f} s (f {g['ini']}–{g['fin']}): se sale por " + ', '.join(f'{k} {v} px' for k, v in peor.items()) + f'   · ocupa x {l}–{rr}, y {t}–{bb}')
    return 1

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Zonas seguras de un reel vertical: ver la plantilla encima o medir la capa de textos.')
    ap.add_argument('entradas', nargs='*'); ap.add_argument('-t', type=float, nargs='*'); ap.add_argument('-n', type=int, default=8)
    ap.add_argument('-o', default='zonas.jpg'); ap.add_argument('--columnas', type=int, default=8)
    ap.add_argument('--capa'); ap.add_argument('--cada', type=int, default=1)
    a = ap.parse_args()
    if a.capa: sys.exit(medir(a))
    if not a.entradas: ap.error('falta el vídeo o la imagen (o --capa)')
    ver(a)
