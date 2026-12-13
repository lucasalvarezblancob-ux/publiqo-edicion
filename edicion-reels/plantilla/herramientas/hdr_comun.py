# Piezas comunes de las herramientas HDR (montar_hdr.py, comprobar_hdr.py, sellar_hdr.py).
import json, os, math, struct, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))

def leer_plan(d):
    """plan.jsonl de capa_hdr.sh → (ancho, alto de la composición, {fotograma: [brutos de abajo arriba]})"""
    plan = {}; w = h = None
    for l in open(os.path.join(d, 'plan.jsonl')):
        if not l.strip(): continue
        e = json.loads(l); w, h = e['w'], e['h']; plan.setdefault(e['f'], []).append(e)
    if not plan: sys.exit('plan.jsonl vacío: ¿la composición usa <Bruto> (comun/Bruto.tsx) para los brutos?')
    return w, h, plan

def origen(src, d, publico):
    """De qué bruto sale un proxy: DIR/brutos.json manda; si no, el .json que proxy.sh deja al lado del proxy."""
    m = os.path.join(d, 'brutos.json')
    if os.path.exists(m):
        t = json.load(open(m))
        if src in t: return t[src]
    s = os.path.join(publico, src + '.json')
    if os.path.exists(s): return json.load(open(s))
    sys.exit(f'No sé de qué bruto sale {src}: falta {s} (lo escribe proxy.sh) o una entrada en {m}\n'
             '  formato: {"<src>": {"bruto": "/ruta/al/bruto.MOV", "ini": 0, "dur": null, "redondeo": "up"}}')

def sonda(f):
    r = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,color_transfer:stream_side_data=rotation', '-of', 'json', f], capture_output=True, text=True).stdout)['streams'][0]
    rot = 0
    for s in r.get('side_data_list', []): rot = int(s.get('rotation', rot))
    w, h = r['width'], r['height']
    if abs(rot) in (90, 270): w, h = h, w
    return w, h, r.get('color_transfer', '')

def afin(q, sw, sh, e):
    """Matriz 2×3 (índices de píxel) que lleva el bruto (sw×sh) a la caja de esquinas q (px de composición) con encaje «cover»; e = px de salida por px de composición."""
    import numpy as np
    x0, y0, x1, y1, x2, y2 = [v * e for v in q]
    bw, bh = math.hypot(x1 - x0, y1 - y0), math.hypot(x2 - x0, y2 - y0)
    k = max(bw / sw, bh / sh); ox, oy = (bw - sw * k) / 2 / bw, (bh - sh * k) / 2 / bh   # cover: sobra por los lados o por arriba/abajo
    ux, uy, vx, vy = (x1 - x0), (y1 - y0), (x2 - x0), (y2 - y0)
    a, b = ux * sw * k / bw / sw, vx * sh * k / bh / sh; c, dd = uy * sw * k / bw / sw, vy * sh * k / bh / sh
    tx, ty = x0 + ux * ox + vx * oy, y0 + uy * ox + vy * oy
    return np.float32([[a, b, tx + 0.5 * (a + b) - 0.5], [c, dd, ty + 0.5 * (c + dd) - 0.5]])

def cubre(q, e, W, Hh):
    """¿La caja tapa todo el lienzo? (sin giro: caso normal; evita la máscara)"""
    x0, y0, x1, y1, x2, y2 = [v * e for v in q]
    return abs(y1 - y0) < 0.01 and abs(x2 - x0) < 0.01 and x0 <= 0.01 and y0 <= 0.01 and x1 >= W - 0.01 and y2 >= Hh - 0.01

def compilar(nombre):
    b = os.path.join(H, nombre); s = b + '.swift'
    if not os.path.exists(b) or os.path.getmtime(s) > os.path.getmtime(b):
        subprocess.run(['swiftc', '-O', '-o', b, s], check=True, stderr=subprocess.DEVNULL)
    return b

def caja_amve(f):
    """Los 16 bytes de la caja «amve» de un vídeo (luz ambiente de referencia del iPhone), o None."""
    d = open(f, 'rb').read() if os.path.getsize(f) < 3e8 else None
    if d is None:   # bruto grande: la caja está en el moov, al final o al principio
        with open(f, 'rb') as fh:
            a = fh.read(4_000_000); fh.seek(max(0, os.path.getsize(f) - 8_000_000)); d = a + fh.read()
    p = d.find(b'amve')
    return bytes(d[p - 4:p + 12]) if p >= 4 and struct.unpack('>I', d[p - 4:p])[0] == 16 else None
