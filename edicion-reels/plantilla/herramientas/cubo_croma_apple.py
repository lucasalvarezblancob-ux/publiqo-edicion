# cubo_croma_apple.py SALIDA.cube        (2026-12-13, subject6-gymshark) → genera herramientas/apple-sdr-croma.cube
# Corrección MEDIDA (no un look) que proxy.sh aplica en Mac después del tone mapping de Apple (scale_vt), en 16 bits.
# Qué corrige: la conversión HDR→SDR de Apple conserva el tono de lo claro (piel y pared a ±2 % del bruto), pero
# SATURA las zonas oscuras respecto a como el bruto se ve en HDR. Medido con captura_hdr.sh en 7 instantes de 4 brutos
# (250.000 píxeles, bruto HDR vs proxy, croma relativa a la luminancia, en luz lineal):
#     luminancia SDR (lineal)   <0,03   0,03–0,06   0,06–0,10   0,10–0,15   0,15–0,22   >0,22
#     croma SDR / croma bruto    1,5      1,25        1,15        1,05        1,00      0,93–0,96
# y, a igual luminancia, la mitad de ese exceso en los colores muy saturados (labios) que en los poco saturados.
# → labios +8…+12 % de croma (Δa* +3…+4) y pantalón oscuro R/G +16 %. El cubo divide la croma por esa curva (solo
# por debajo de 0,17 de luminancia; lo claro no se toca) y NO cambia la luminancia. Es una función suave de la
# luminancia y la saturación, no una LUT ajustada a píxeles: no puede meter franjas ni tintes.
# La curva es del tone mapping de Apple, no de una escena: vale para cualquier bruto HLG del iPhone. Si comparar_hdr.py
# da labios fuera de ±8 % con este cubo puesto, vuelve a medir la tabla (pares bruto/proxy de captura_hdr.sh) y cámbiala aquí.
import sys, numpy as np
N = 65
Y0 = np.array([0.0, 0.015, 0.045, 0.08, 0.125, 0.17, 1.0])
S0 = 1 + 0.85 * np.array([0.52, 0.52, 0.26, 0.16, 0.06, 0.0, 0.0])   # columna de saturación media; ×0,85: sin él quedaba 3–4 % corto
def s(y):  # interpolación suave (monótona por tramos, con transición redondeada)
    fino = np.linspace(0, 1, 4001); v = np.interp(fino, Y0, S0)
    k = np.exp(-0.5 * (np.arange(-60, 61) / 20.0) ** 2); k /= k.sum()   # suaviza las esquinas (σ = 0,005 de luminancia)
    v = np.convolve(np.pad(v, 60, mode='edge'), k, mode='valid')
    return np.interp(y, fino, v)
G = 1.961                                 # así pinta Apple un archivo bt709 (gamma de vídeo de ColorSync)
W = np.array([0.2126, 0.7152, 0.0722])
g = np.linspace(0, 1, N)
B, Gr, R = np.meshgrid(g, g, g, indexing='ij')            # .cube: R cambia más rápido
rgb = np.stack([R, Gr, B], -1).reshape(-1, 3)
lin = rgb ** G; Y = lin @ W
cro = (lin - Y[:, None]) / np.maximum(Y, 1e-6)[:, None]        # croma relativa del SDR
def m(sat): return np.interp(sat, [0, 0.5, 1.1, 2.0, 4.0], [1.05, 1.0, 0.75, 0.5, 0.4])   # menos corrección cuanto más saturado
k = s(Y)
for _ in range(4):                                             # la saturación de la tabla es la del bruto (= SDR / k)
    k = 1 + (s(Y) - 1) * m(np.linalg.norm(cro, axis=1) / k)
out = Y[:, None] + (lin - Y[:, None]) / k[:, None]
out = np.clip(out, 0, 1) ** (1 / G)
with open(sys.argv[1], 'w') as f:
    f.write('# apple-sdr-croma: quita la saturación de sombras que añade el tone mapping de Apple (ver cubo_croma_apple.py)\n')
    f.write(f'LUT_3D_SIZE {N}\n')
    f.write('\n'.join('%.6f %.6f %.6f' % tuple(x) for x in out) + '\n')
print(sys.argv[1], 'cambio máximo', np.abs(out - rgb).max().round(4), '· grises intactos:', np.abs(out - rgb)[(R == Gr).ravel() & (Gr == B).ravel()].max().round(6))
