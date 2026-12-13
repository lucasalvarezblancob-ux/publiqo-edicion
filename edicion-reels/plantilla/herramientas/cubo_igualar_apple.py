# cubo_igualar_apple.py SALIDA.cube      (2026-12-13, subject6-gymshark, 4.ª corrección) → herramientas/apple-sdr-igualar.cube
# Corrección MEDIDA (no un look) que proxy.sh aplica en Mac después del tone mapping de Apple (scale_vt), en 16 bits,
# para que el SDR se vea como el bruto se ve EN HDR en la pantalla del creador. Sustituye a apple-sdr-croma.cube.
# Medido con captura_hdr.sh: 4 brutos, 281.000 píxeles, bruto HDR vs conversión de Apple, en luz lineal de pantalla.
# Lo que la conversión de Apple hace distinto del bruto en HDR, y lo que este cubo deshace:
#  1) BRILLO DE LOS MEDIOS. Apple baja los medios para que quepan las luces HDR:
#       luminancia SDR (lineal)    0,03   0,06   0,13   0,20   0,26   0,32   0,385   0,46
#       luminancia bruto / SDR     1,00   1,05   1,09   1,16   1,22   1,30   1,37    1,45     (≈ 0,95 + 1,1·Y entre 0,1 y 0,46)
#     Lucas, con el edit al lado del bruto: «yo veo bastantes diferencias» (pared 0,64 de código frente a 0,72–0,76).
#     El cubo sube la luminancia por esa curva hasta 0,42 y de ahí al blanco la dobla (hombro): lo que en el bruto
#     pasa del blanco normal (camiseta blanca, sol en la pared) no cabe en SDR y queda comprimido, no quemado.
#  2) SATURACIÓN DE LO CLARO. Apple deja lo claro con menos color (croma SDR / bruto: 0,95 en 0,20 · 0,92 en 0,26 ·
#     0,91 en 0,32 · 0,89 en 0,385 · 0,87 en 0,46): la pared crema sale gris lila (B/G +3…+5 %, R/G −2…−3 %).
#  3) SATURACIÓN DE LO OSCURO. Al revés: Apple satura las sombras (×1,5 por debajo de 0,03; ×1,25 en 0,03–0,06;
#     ×1,15 en 0,06–0,10; ×1,05 en 0,10–0,15) → labios +8…+12 % de croma, pantalón oscuro R/G +16 %.
#     En 2) y 3), a igual luminancia, los colores muy saturados (labios) llevan menos corrección que los poco saturados.
# Es una función suave de la luminancia y la saturación, no una LUT ajustada a píxeles: no puede meter franjas ni tintes.
# Las curvas son del tone mapping de Apple, no de una escena: valen para cualquier bruto HLG del iPhone.
# ⚠️ La referencia se mueve: el Mac pinta el mismo bruto HDR distinto según el brillo de pantalla y la luz de la sala
#   (mismo fotograma, 18:05 → 19:29: pared 0,76 → 0,72; pantalón 0,31 → 0,23). Por eso las sombras NO se tocan en
#   brillo (el SDR queda entre los dos estados) y los medios se igualan al estado más oscuro de los dos medidos.
#   Si comparar_hdr.py falla con este cubo puesto, repite la medida en otro momento antes de tocar las tablas.
import sys, numpy as np
from scipy.interpolate import PchipInterpolator
N = 65
# 3) sombras: croma SDR / croma bruto según la luminancia SDR, y cuánto de eso se aplica según la saturación
Y0 = np.array([0.0, 0.015, 0.045, 0.08, 0.125, 0.17, 1.0])
S0 = 1 + 0.85 * np.array([0.52, 0.52, 0.26, 0.16, 0.06, 0.0, 0.0])
def m(sat): return np.interp(sat, [0, 0.5, 1.1, 2.0, 4.0], [1.05, 1.0, 0.75, 0.5, 0.4])
# 2) lo claro: lo mismo. Solo para colores poco saturados (pared, ropa clara, piel al sol): en los labios (saturación
#    > 1,5) NO se sube nada: es donde el creador mira primero («mira mis labios») y ahí la medida es la menos estable.
Y1 = np.array([0.0, 0.15, 0.20, 0.26, 0.32, 0.385, 0.46, 0.60, 1.0])
S1 = np.array([1.0, 1.0, 0.95, 0.92, 0.91, 0.895, 0.87, 0.86, 0.86])
def m1(sat): return np.interp(sat, [0, 0.6, 1.0, 1.5], [1.0, 1.0, 0.5, 0.0])
def suave(y, Yt, St):  # interpolación con las esquinas redondeadas (σ = 0,005 de luminancia)
    fino = np.linspace(0, 1, 4001); v = np.interp(fino, Yt, St)
    k = np.exp(-0.5 * (np.arange(-60, 61) / 20.0) ** 2); k /= k.sum()
    v = np.convolve(np.pad(v, 60, mode='edge'), k, mode='valid')
    return np.interp(y, fino, v)
# 1): luminancia de salida según la de entrada (lineal). Hasta 0,35 es la medida; desde 0,42, hombro hasta el blanco.
TY = np.array([0.0, 0.03, 0.06, 0.10, 0.17, 0.23, 0.29, 0.35, 0.42, 0.50, 0.60, 0.72, 0.85, 1.0])
TT = np.array([0.0, 0.03, 0.0615, 0.106, 0.193, 0.276, 0.368, 0.468, 0.580, 0.685, 0.785, 0.875, 0.945, 1.0])
tono = PchipInterpolator(TY, TT)          # cúbica monótona: sin ondas entre los puntos
G = 1.961                                 # así pinta Apple un archivo bt709 (gamma de vídeo de ColorSync)
W = np.array([0.2126, 0.7152, 0.0722])
g = np.linspace(0, 1, N)
B, Gr, R = np.meshgrid(g, g, g, indexing='ij')            # .cube: R cambia más rápido
rgb = np.stack([R, Gr, B], -1).reshape(-1, 3)
lin = rgb ** G; Y = lin @ W; Ys = np.maximum(Y, 1e-6)
cro = (lin - Y[:, None]) / Ys[:, None]                     # croma relativa del SDR
s0 = suave(Y, Y0, S0) - 1; s1 = suave(Y, Y1, S1) - 1; sat = np.linalg.norm(cro, axis=1); k = 1 + s0 + s1
for _ in range(4):                                         # la saturación de las tablas es la del bruto (= SDR / k)
    k = 1 + s0 * m(sat / k) + s1 * m1(sat / k)
Yn = tono(np.clip(Y, 0, 1))                                # luminancia nueva
out = Yn[:, None] * (1 + cro / k[:, None])                 # misma croma relativa que el bruto, a la luminancia nueva
mx = out.max(1); mn = out.min(1)                           # lo que se sale de 0–1 se acerca al gris, sin cambiar de tono
t = np.ones_like(Yn)
arr = mx > 1; t[arr] = np.minimum(t[arr], (1 - Yn[arr]) / np.maximum(mx[arr] - Yn[arr], 1e-9))
aba = mn < 0; t[aba] = np.minimum(t[aba], Yn[aba] / np.maximum(Yn[aba] - mn[aba], 1e-9))
out = Yn[:, None] + (out - Yn[:, None]) * np.clip(t, 0, 1)[:, None]
out = np.clip(out, 0, 1) ** (1 / G)
with open(sys.argv[1], 'w') as f:
    f.write('# apple-sdr-igualar: deja la conversión SDR de Apple como el bruto se ve en HDR (ver cubo_igualar_apple.py)\n')
    f.write(f'LUT_3D_SIZE {N}\n')
    f.write('\n'.join('%.6f %.6f %.6f' % tuple(x) for x in out) + '\n')
gris = (R == Gr).ravel() & (Gr == B).ravel()
print(sys.argv[1], '· grises (archivo): ' + ' '.join('%.2f→%.3f' % (a, b) for a, b in zip(rgb[gris][::8, 0], out[gris][::8, 0])),
      '· tinte en grises', np.abs(out[gris] - out[gris].mean(1, keepdims=True)).max().round(6))
