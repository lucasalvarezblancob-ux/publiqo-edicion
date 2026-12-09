# 08 · Rótulo con palabra clave — banco frente a la referencia (2026-12-09)

**Nuestro:** `out/2026-12-09_motion-banco.mp4`, dos piezas `rotulo` sobre el presentador: R1 «Te está afectando más de lo que crees /
SOBREESTIMULACIÓN / CONSTANTE» f 247–375 (`tam` 0,085; nivel 2 en f 321) y R2 «Dejar de bombardear a tu cerebro con / PLACER FÁCIL / E INMEDIATO»
f 1018–1140 (`tam` por defecto 0,105; nivel 2 en f 1093). **Referencia:** `../../08-rotulo-palabra-clave/LEEME.md` (Adrián Sáenz, f 6247–6339).
**Cómo se ha medido:** capa renderizada con alfa (1080p), ajuste de cada fotograma al reposo (opacidad, σ, escala, desplazamiento) por
nivel; tamaños y huecos sobre la tinta en reposo; cabeza con detector de cara en el vídeo final. Scripts y salidas:
`refs/estudio/_analisis/tiras/banco/08-rotulo-palabra-clave/`.
**Tiras:** `entrada.jpg` f 245–328 · `salida.jpg` f 367–379 · `acabado.jpg` f 340 · además `entrada_2.jpg` (R2, f 1016–1100).

## Tabla

| Valor | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Nivel 1: primer fotograma visible | con el principio de la frase | f 247, 1 f después de «Te» (f 245,9); en f 246 (primer fotograma de la pieza) opacidad 0. R2: f 1018 | casi (1 f tarde) |
| Nivel 1: opacidad por fotograma | 0,11 · 0,50 · 0,72 · 0,85 · 0,91 · 0,95 · 0,98 | 0 · 0,46 · 0,72 · 0,86 · 0,94 · 0,98 · 1,00 (f 246–252) | casi: falta el primer fotograma tenue |
| Nivel 1: desenfoque σ (px) | 4 · 2 · 1 · 0,5 · 0 | 2,1 · 1,1 · 0,6 · 0,2 · 0 (desde el primer fotograma visible) | **no**: la mitad en lo que se ve |
| Nivel 1: subida (px) | +9 · +6 · +5 · +4 · +2 · 0 | +5 · +3 · +1 · +1 · 0 | **no**: la mitad |
| Nivel 1: escala | 1 (sin escala) | 1,000 | sí |
| Nivel 2: fotograma frente a su palabra | en la palabra clave | visible f 321; «sobreestimulación» suena en f 319,9 (`texto_en` f 320, invisible). R2: visible f 1093, «placer» f 1091,6 | casi (1 f tarde) |
| Nivel 2: opacidad por fotograma | 0,15 · 0,71 · 0,93 · 1,00 | 0 · 0,71 · 0,92 · 0,99 · 1,00 (f 320–324) | sí (sin el primer 0,15) |
| Nivel 2: desenfoque σ (px) | 10 · 8 · 4 · 2 · 1 · 0 (6 f) | 2,9 · 0,8 · 0,3 · 0 (3 f) | **no** |
| Nivel 2: subida (px) | +9 · +5 · +3 · +1 · +1 · 0 | +2,8 · +0,8 · 0 | **no** |
| El nivel 1 se mueve al entrar el 2 | no | no (0 px) | sí |
| **Caja** | blanca #FFFFFF, 528×225 px (20,8 % del alto, 27,5 % del ancho), radio 20 px, sombra ≈`0 16px 60px rgba(0,0,0,.14)`; crece al entrar el nivel 2 (alto 103 · 135 · 217 · 225 px) | **sin caja** (`caja` por defecto «ninguna»): texto suelto con sombra de texto | **no** (la variante «clara» existe, no se ha usado en el banco) |
| Nivel 1: letra | cuerpo ≈48 px (4,4 %), mayúscula 36 px (3,3 %), altura de x 26 px, asta 6 px | R1: cuerpo 43 px (4,0 %), mayúscula 31 px (2,9 %), x 24 px, asta 7–8 px. R2: cuerpo 53 px (4,9 %), mayúscula 37 px (3,4 %), x 28–30 px, asta 9 px | R2 sí; R1 −14 % |
| Nivel 2: letra | cuerpo ≈100 px (9,3 %), ascendente 76 px (7,0 %), altura de x 54 px, asta 15 px, minúsculas | MAYÚSCULAS Anton. R1: cuerpo 92 px, alto de letra 83 px (7,7 %), asta 19 px. R2: cuerpo 113 px (10,5 %, lo que dice motion.md), alto de letra 101–103 px (9,5 %), asta 22–23 px | cuerpo sí; la tinta de R2 es +35 % sobre el ascendente de la ref |
| Bloque (tinta) | 528×225 px con caja | R1: 681×274 px (x 120–801, y 318–592; 25,4 % del alto, 35,5 % del ancho). R2: 584×339 px (x 121–705, y 285–624; 31,4 % del alto) | no: más alto (2 líneas de clave) |
| Hueco nivel 1 → nivel 2 (base a tope de letra) | 37 px | R1: 20 px (398 → 418). R2: 24 px (386 → 410) | **no** |
| Interlínea del nivel 2 | una línea | 7–9 px entre líneas de mayúsculas | — |
| Posición | margen izquierdo; arriba alineado con el pelo | x 120–122 (6,25–6,35 %); centro y ≈ 455 (42 %) | sí |
| Distancia a la cabeza | 148 px del pelo | R1: 290 px (f 260, solo nivel 1), **71 px (f 340) y 78 px (f 372)** con el nivel 2; R2: 172 px (f 1040), 131 px (f 1100, plano ×1,3), 162 px (f 1130) | **R1 no** (la mitad) |
| Salida: opacidad | 0,88 · 0,71 · 0,55 · 0,39 · 0,22 · 0,06 (6 f) | 0,84 · 0,67 · 0,50 · 0,33 · 0,17 (f 370–374; f 375 ya sin pieza). R2: f 1135–1139 | sí (1 f más corta) |
| Salida: desenfoque σ | 1 · 2 · 4 · 6 · 10 | 0,2 · 1,1 · 2,5 · 4,4 · 6,8 | casi (máx. 6,8 frente a 10) |
| Salida: movimiento | ninguno | ninguno | sí |
| Salida frente al corte | fundido, sin corte | fundido que acaba justo en un corte de montaje (f 375 y f 1140) | sí |
| Color | tinta #111 sobre blanco, clave roja | blanco #FFFFFF y clave #E6EC52 | a propósito |
| Sombra | la de la caja | sombra de texto (sin caja) | ver caja |
| Sonido | ninguno | ninguno | sí |
| Fuente | Inter / Inter Tight | Montserrat 700 + Anton | a propósito |

## Qué cambiar en el código (solo lo que no coincide)
1. **Nivel 2, desenfoque y subida** — `estudio/src/comun/Motion.tsx`, `Rotulo`: `a2 = entrada(f - t2, u, 4, 10, 1, 9, 0.3)` hace que el
   desenfoque y la subida mueran con la opacidad (σ 2,9 en el primer fotograma visible). Pedir tablas propias desde `k = f − t2`:
   opacidad `[0,.15] [1,.71] [2,.93] [3,1]`; desenfoque `[0,10] [1,8] [2,4] [3,2] [4,1] [5,0]`; subida `[0,9] [1,5] [2,3] [3,1] [4,1] [5,0]`.
2. **Primer fotograma invisible** — `Motion.tsx`, `entrada()`: `decae(0) = 0`, así que el primer fotograma de toda pieza no se ve y, cuando se
   ve (opacidad 0,46), el desenfoque y la subida ya van por el 54 %: nivel 1 σ 2,1 (ref 4) y +5 px (ref +9). Valor actual
   `o: p, blur: (1 − p)·b0, y: (1 − p)·dy` con `p = decae(f)` → pedir `o = decae(f + 1)` y `blur`, `y` con `1 − decae(f)`: daría
   0,46 · 0,72 · 0,86 … con σ 4 · 2,2 · 1,1 · 0,6 y +10 · +5,4 · +2,8 · +1,4 desde el fotograma 0 (y la pieza deja de ir 1 f tarde).
3. **Hueco entre niveles** — `Rotulo`: `marginBottom: grande * 0.1` (20–24 px medidos) → `grande * 0.23` (≈37 px con `tam` 0,105 y la
   interlínea actual).
4. **Caja** — `Rotulo`: por defecto `caja ?? "ninguna"`; la referencia es caja blanca de radio 20 px con sombra `0 16px 60px rgba(0,0,0,.14)`
   que crece al llegar el nivel 2. Si se quiere igual: `caja: "clara"` en el plan y animar el alto de la caja 4 f (hoy la caja no crece).
5. **Distancia a la cabeza** — `herramientas/montaje/motion_plan.py`: R1 queda a 71 px de la oreja (ref 148 px). El ancho del nivel 2 es
   681 px con `tam` 0,085; para dejar ≥ 148 px hay que limitar el ancho a `oreja − margen − 148` = 868 − 120 − 148 = 600 px
   (bajar `tam` a 0,075 o partir «SOBREESTI-» no vale: mejor elegir otra palabra clave o ponerla en 2 líneas más cortas).
6. **Tilde contra la línea de arriba** — R2: la tilde de «FÁCIL» (tope en y 388) queda 2 px por debajo de la base de «con» (y 386) y justo
   debajo de esa palabra (x ≈ 535–555): casi se tocan. En R1 la tilde de «…CIÓN» cae a la derecha de «crees» y no choca. Con el punto 3
   (hueco de 37 px) la tilde queda a ≈15 px; si la clave lleva tilde en mayúscula, sumar otros `grande * 0.1`.
7. **Letras que se tocan** — `Rotulo`, nivel 2: `letterSpacing: "-0.01em"` con Anton deja huecos de 1–2 px → `"0.01em"`.

## Sobre el bruto
- ¿Tapa la cara? No, pero R1 se queda a 71–78 px de la oreja (3,7–4,1 % del ancho) entre f 321 y f 375: se ve apretado. R2: 131–172 px.
- ¿Se lee? Sí: blanco y lima sobre la madera; la lima sobre la zona más clara del armario (x 600–800) baja de contraste pero se lee.
- ¿Se sale? No: margen izquierdo 120 px, y 285–624 como mucho.
- Acabado al 100 % y ×2 (f 340, f 1100): borde izquierdo de los dos niveles alineado a 1–2 px (120 / 121–122); sombra limpia, sin halo
  recortado; defectos: hueco corto entre niveles, tilde de «FÁCIL» a 2 px de «con» y letras de Anton pegadas (puntos 3, 6 y 7).

## No comprobado
- La variante con caja («clara», «oscura», «vidrio») no sale en el banco: no se ha medido su radio, sombra ni crecimiento.
- El lado derecho. El instante real de la palabra en el audio (transcripción, ±1–2 f). El sonido solo en fx.wav (sin señal en f 246–375).
