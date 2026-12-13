#!/usr/bin/env python3
# Devuelve a un vídeo HDR los datos de luz que escribe el iPhone y que los programas quitan (el montaje los pierde al
# codificar; Edits, al exportar). Sin ellos los reproductores de Apple pintan LA MISMA señal bastante más clara:
# medido en subject6 (mediana de la imagen, 1,0 = blanco normal): bruto 0,77 · sin datos 0,97 · con «amve» 0,87 · con
# «amve» + luz de escena 0,77. No recodifica nada.
#   1) caja «amve» (luz ambiente de referencia), copiada del bruto, en la descripción del vídeo;
#   2) pista de datos «scene-illuminance» (luz de escena por fotograma, milli-lux), con la lista que deja montar_hdr.py
#      (DIR/lux.txt). Solo en Mac (AVFoundation) y la salida es .mov.
# Uso: herramientas/sellar_hdr.py ENTRADA SALIDA --bruto BRUTO.MOV [--lux DIR/lux.txt]
#   Export de Edits para subir por API:  sellar_hdr.py export.mp4 out/…_fhd.mp4 --bruto BRUTO      (solo amve: sigue siendo el mp4 de Edits)
#   Export de Edits para ver/subir a mano: sellar_hdr.py export.mp4 out/….mov --bruto BRUTO --lux DIR/lux.txt
import os, platform, shutil, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hdr_comun import caja_amve, compilar
a = sys.argv[1:]; ENT, SAL = a[0], a[1]
BRUTO = a[a.index('--bruto') + 1] if '--bruto' in a else None; LUX = a[a.index('--lux') + 1] if '--lux' in a else None
AMVE = caja_amve(BRUTO) if BRUTO else None

def con_amve(ent, sal):
    d = bytearray(open(ent, 'rb').read())
    def hijos(ini, fin):
        p = ini
        while p + 8 <= fin:
            t, n = struct.unpack('>I4s', d[p:p + 8]); cab = 8
            if t == 1: t = struct.unpack('>Q', d[p + 8:p + 16])[0]; cab = 16
            if t == 0: t = fin - p
            yield p, t, n, cab; p += t
    def baja(ini, fin, nombres):
        cad = []
        for nom in nombres:
            x = [h for h in hijos(ini, fin) if h[2] == nom]
            if not x: return None
            cad.append(x[0]); ini, fin = x[0][0] + x[0][3], x[0][0] + x[0][1]
        return cad
    top = list(hijos(0, len(d))); moov = [x for x in top if x[2] == b'moov'][0]; mdat = [x for x in top if x[2] == b'mdat'][0]
    ruta = None; tablas = []
    for tr in hijos(moov[0] + moov[3], moov[0] + moov[1]):
        if tr[2] != b'trak': continue
        stbl = baja(tr[0] + tr[3], tr[0] + tr[1], (b'mdia', b'minf', b'stbl'))
        if not stbl: continue
        s = stbl[-1]
        for h in hijos(s[0] + s[3], s[0] + s[1]):
            if h[2] in (b'stco', b'co64'): tablas.append(h)
            if h[2] == b'stsd':
                e = h[0] + h[3] + 8; t, fmt = struct.unpack('>I4s', d[e:e + 8])
                if fmt in (b'hvc1', b'hev1', b'dvh1', b'dvhe'): ruta = [tr] + stbl + [h, (e, t, fmt, 8)]
    if not ruta: sys.exit(f'{ent}: no encuentro la pista de vídeo HEVC')
    e, t = ruta[-1][0], ruta[-1][1]
    if b'amve' in d[e:e + t]: print('  ya tenía amve')
    else:
        if moov[0] < mdat[0]:   # moov delante: los datos se corren 16 bytes y hay que apuntarlo en las tablas de posiciones
            for p, _, n, cab in tablas:
                num = struct.unpack('>I', d[p + cab + 4:p + cab + 8])[0]; q = p + cab + 8; c, z = ('I', 4) if n == b'stco' else ('Q', 8)
                d[q:q + z * num] = struct.pack(f'>{num}{c}', *[v + 16 for v in struct.unpack(f'>{num}{c}', d[q:q + z * num])])
        for p, tam, n, cab in [moov] + ruta:
            assert cab == 8; d[p:p + 4] = struct.pack('>I', tam + 16)
        d[e + t:e + t] = AMVE; print('  amve añadida')
    open(sal, 'wb').write(d)

paso = SAL + '.amve' + os.path.splitext(ENT)[1] if LUX else SAL
if AMVE: con_amve(ENT, paso)
else:
    print('  sin amve: el bruto no la lleva' if BRUTO else '  sin amve: no se ha dado --bruto'); shutil.copyfile(ENT, paso)
if LUX:
    if platform.system() != 'Darwin': os.replace(paso, SAL); print('  sin pista de luz de escena: solo se puede escribir en un Mac')
    else:
        if not SAL.lower().endswith('.mov'): sys.exit('con --lux la salida tiene que ser .mov')
        r = subprocess.run([compilar('lux_escribir'), paso, LUX, SAL], capture_output=True, text=True); os.remove(paso)
        if 'ok' not in r.stdout: sys.exit('lux_escribir ha fallado: ' + r.stdout + r.stderr)
        print('  luz de escena:', r.stdout.strip().split('\n')[-1])
print(SAL)
