# compensar_edits.py DIR SALIDA.cube "t1,t2,…"   (estándar desde 2026-12-13, Lucas: subject6-gymshark)
# El export de Edits (HEVC, rango completo) se pinta en QuickTime un poco más magenta que el render de Remotion: medido en
# subject6, verde −0,4…−1,7 (más en las luces), azul +1 en sombras, rojo +0,8 en sombras → Lab a* +0,9, b* −0,8 en toda
# la imagen. Poco, pero se suma a cualquier error de la LUT y se nota en labios y piel.
# En DIR: r_<t>.png (captura de QuickTime del RENDER) y x_<t>.png (captura del EXPORT de Edits hecho con ese render), mismos
# instantes. Mide el desvío por canal y nivel y escribe una LUT que lo deshace; se aplica al render ANTES de importarlo a
# Edits (ffmpeg -vf "format=gbrp,lut3d=SALIDA.cube,…" -crf 12) y se vuelve a exportar. Comprobación: captura del export
# nuevo vs la del render sin compensar → desvío medio ≤ 0,3 por canal.
# Guardada la medida de 2026-12-13 en herramientas/edits-compensacion.cube (Edits 4K 30, Mac de Lucas). Si cambia Edits o
# el Mac, vuelve a medir: el primer export de cada vídeo sirve para medirlo.
import sys, numpy as np, cv2

D, OUT, TS = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
A, B = [], []
for t in TS:
    r = cv2.imread(f'{D}/r_{t}.png'); x = cv2.imread(f'{D}/x_{t}.png')
    if r is None or x is None: sys.exit(f'faltan capturas de {t}')
    r = cv2.GaussianBlur(r[..., ::-1].astype(np.float32)[20:1600, 10:960], (0, 0), 1.5)
    x = cv2.GaussianBlur(x[..., ::-1].astype(np.float32)[20:1600, 10:960], (0, 0), 1.5)
    A.append(r.reshape(-1, 3)); B.append(x.reshape(-1, 3))
A = np.concatenate(A); B = np.concatenate(B)
niveles = np.arange(0, 256)
curvas = []
for c in range(3):
    cen, dif = [], []
    for lo in range(0, 256, 8):
        m = (A[:, c] >= lo) & (A[:, c] < lo + 8)
        if m.sum() > 2000:
            cen.append(A[m, c].mean()); dif.append(np.median(B[m, c] - A[m, c]))
    cen, dif = np.array(cen), np.array(dif)
    k = np.ones(5) / 5; dif = np.convolve(np.pad(dif, 2, mode='edge'), k, 'valid')   # suavizado
    d = np.interp(niveles, cen, dif)
    curvas.append(d)
    print('RGB'[c], 'desvío de Edits:', ' '.join(f'{int(l)}:{v:+.1f}' for l, v in zip(niveles[8::32], d[8::32])))
N = 33; g = np.linspace(0, 255, N)
bb, gg, rr = np.meshgrid(g, g, g, indexing='ij')
out = np.stack([rr.ravel(), gg.ravel(), bb.ravel()], 1)
for c in range(3): out[:, c] = out[:, c] - np.interp(out[:, c], niveles, curvas[c])
out = np.clip(out / 255, 0, 1)
with open(OUT, 'w') as f:
    f.write(f'LUT_3D_SIZE {N}\n')
    for v in out: f.write(f'{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n')
print('→', OUT)
