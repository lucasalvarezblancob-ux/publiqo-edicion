#!/usr/bin/env python3
"""Máscara de la persona, fotograma a fotograma, para poner texto DETRÁS del sujeto (también en HDR).
Uso: herramientas/mascara_persona.py PROXY.mp4 CARPETA F_INI F_FIN [--limpiar] [--modelo birefnet-general-lite] [--ancho 1080]
     (F_INI y F_FIN = fotogramas del proxy, los dos incluidos: solo el tramo que lleva texto detrás)
Escribe CARPETA/m<n>.png (n = fotograma del proxy, 5 cifras): blanco con alfa = 255 − persona, o sea, opaco donde NO
hay persona. En Remotion va como máscara CSS del texto (comun/Detras.tsx): el texto queda con el hueco de la persona y
la persona es siempre la imagen del bruto, sin tocar.
Modelo: rembg birefnet-general-lite (~4 s por fotograma en CPU; borde limpio en pelo y manos; u2net_human_seg es 10× más
rápido pero deja halo y se come brazos). La primera vez descarga el modelo (224 MB).
--limpiar: deja solo la mancha más grande (la persona) y quita objetos sueltos que el modelo confunda (pósters, muebles).
Ya hechas no se repiten: para rehacer una máscara, bórrala. Sustituye a recortar_persona.py + limpiar_mascara.py (2026-12-14)."""
import argparse, os, subprocess, sys
import numpy as np, cv2
from rembg import new_session, remove
ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('salida'); ap.add_argument('ini', type=int); ap.add_argument('fin', type=int)
ap.add_argument('--limpiar', action='store_true'); ap.add_argument('--modelo', default='birefnet-general-lite'); ap.add_argument('--ancho', type=int, default=1080); a = ap.parse_args()
os.makedirs(a.salida, exist_ok=True)
r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', a.video], capture_output=True, text=True).stdout.strip().split(',')
w, h = a.ancho, round(a.ancho * int(r[1]) / int(r[0]) / 2) * 2
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a.video, '-an', '-vf', f"select=between(n\\,{a.ini}\\,{a.fin}),scale={w}:{h}", '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
ses = new_session(a.modelo); n = a.ini
while True:
    b = p.stdout.read(w * h * 3)
    if len(b) < w * h * 3: break
    f = f'{a.salida}/m{n:05d}.png'
    if not os.path.exists(f):
        m = np.asarray(remove(np.frombuffer(b, np.uint8).reshape(h, w, 3), session=ses, only_mask=True))
        if a.limpiar:
            k, lab, st, _ = cv2.connectedComponentsWithStats((m > 40).astype(np.uint8), 8)
            if k > 2: m = m * cv2.dilate((lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8), np.ones((9, 9), np.uint8))
        cv2.imwrite(f, np.dstack([np.full((h, w, 3), 255, np.uint8), 255 - m]))
    n += 1
    if (n - a.ini) % 10 == 0: print(n - a.ini, 'de', a.fin - a.ini + 1, flush=True)
print('listo', n - a.ini, 'máscaras en', a.salida)
