# compensar_edits_residuo.py CUBO_ENTRADA.cube CUBO_SALIDA.cube PREFIJO_R PREFIJO_X t1 t2 …   (2026-12-13, sushihe-r1)
# Segunda pasada de la compensación de Edits, para cuando el export hecho con el render compensado por
# herramientas/edits-compensacion.cube NO pasa la comprobación (> 0,5 niveles en algún canal contra el render sin
# compensar, en QuickTime). compensar_edits.py no sirve ahí: necesita un export hecho SIN compensar, y ya no lo hay.
#   PREFIJO_R_<t>.png  captura de QuickTime del render SIN compensar
#   PREFIJO_X_<t>.png  captura del export de Edits hecho con el render compensado con CUBO_ENTRADA, mismos instantes
# (capturar_quicktime_varias.sh; con 9 instantes repartidos por el vídeo va bien). Mide lo que queda por canal y nivel y
# escribe CUBO_SALIDA = CUBO_ENTRADA seguido de la corrección de ese residuo. Con CUBO_SALIDA se vuelve a compensar el
# render (misma receta de ffmpeg), se importa y se exporta otra vez. Medido en Sushi He (interior azul y de neón): con el
# cubo estándar el export salía G +0,71; con el de salida, los cuatro reels quedaron entre −0,2 y −0,46 por canal.
import sys, numpy as np, cv2
CIN, COUT, PR, PX, TS = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:]
A, B = [], []
for t in TS:
    r = cv2.imread(f'{PR}_{t}.png'); x = cv2.imread(f'{PX}_{t}.png')
    if r is None or x is None: sys.exit(f'faltan capturas de {t}')
    r = cv2.GaussianBlur(r[..., ::-1].astype(np.float32)[60:-20, 10:-10], (0, 0), 1.5)
    x = cv2.GaussianBlur(x[..., ::-1].astype(np.float32)[60:-20, 10:-10], (0, 0), 1.5)
    A.append(r.reshape(-1, 3)); B.append(x.reshape(-1, 3))
A = np.concatenate(A); B = np.concatenate(B)
niv = np.arange(256); curvas = []
for c in range(3):
    cen, dif = [], []
    for lo in range(0, 256, 8):
        m = (A[:, c] >= lo) & (A[:, c] < lo + 8)
        if m.sum() > 2000:
            d = np.clip(B[m, c] - A[m, c], -8, 8)
            cen.append(A[m, c].mean()); dif.append(d.mean())
    cen, dif = np.array(cen), np.array(dif)
    dif = np.convolve(np.pad(dif, 2, mode='edge'), np.ones(5) / 5, 'valid')
    d = np.interp(niv, cen, dif); curvas.append(d)
    print('RGB'[c], 'residuo:', ' '.join(f'{int(l)}:{v:+.2f}' for l, v in zip(niv[8::32], d[8::32])), '| media ponderada %+.2f' % (B[:, c] - A[:, c]).mean())
L = open(CIN).read().split('\n')
head = [l for l in L if l and not l[0].isdigit() and l[0] not in '-.']
v = np.array([[float(q) for q in l.split()] for l in L if l and (l[0].isdigit() or l[0] in '-.')]) * 255
for c in range(3): v[:, c] = v[:, c] - np.interp(v[:, c], niv, curvas[c])
v = np.clip(v / 255, 0, 1)
with open(COUT, 'w') as f:
    f.write('\n'.join(head) + '\n')
    for q in v: f.write(f'{q[0]:.6f} {q[1]:.6f} {q[2]:.6f}\n')
print('→', COUT, len(v), 'puntos')
