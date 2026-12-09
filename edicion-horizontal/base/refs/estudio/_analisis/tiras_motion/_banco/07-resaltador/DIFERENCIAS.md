# 07 · Resaltador — referencia frente a nuestro vídeo

Nuestro: vídeo del banco (copia medida: `Desktop\pruebas-skill\motion-banco\nuestro_v1.mp4`). Dos usos: (A) marcador sobre la captura, «La dopamina», f 916–928; (B) marcador de las palabras, «claridad.», f 1942–1952.
Ancho medido contando columnas de color lima por fotograma. La referencia va a 25 fps (10,5 f = 0,42 s); la nuestra a 30 fps (12,6 f = 0,42 s).
Tiras: `entrada.jpg` (A, f 913–932), `entrada_palabras.jpg` (B, f 1939–1955), `salida.jpg` (B, f 1968–1979), `salida_captura.jpg` (A, f 1014–1019), `acabado.jpg` (f 940), `acabado_palabras.jpg` (f 1960).

| Qué | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Duración del barrido | 0,42 s (10,5 f a 25 fps) | 0,42 s: A f 916→928, B f 1942→1952 (12–13 f a 30 fps) | sí |
| Curva | ease-out cúbica: 23 · 45 · 62 · 75 · 85 · 92 · 96 · 98,6 · 99,7 · 100 % (a 25 fps) | A: 21 · 39 · 55 · 67 · 76 · 84 · 89 · 93 · 96 · 97 · 99 · 99 · 100 %; B: 21 · 41 · 56 · 68 · 78 · 85 · 88 · 95 · 98 · 99 · 100 % (a 30 fps; la cúbica del código da 22 · 40 · 56 · 68 · 78 · 86 · 91 · 95 · 98 · 99) | sí (misma curva en el tiempo, ±2 %) |
| Sentido | de izquierda a derecha, borde izquierdo fijo | igual (A: borde izquierdo en x 812 todos los fotogramas) | sí |
| Alto de la caja | 51–52 px = 4,8 % del alto ≈ 1,04 em | B: 52 px = 4,81 % (x 1300–1539, y 840–891). A: 33 px = 3,06 % (va a la escala del texto de la captura) | sí |
| Caja respecto a la tinta | +3 px arriba, +2 px abajo; 3–6 px más allá del primer y último carácter | A: +6 arriba, +5 abajo, +5 izq., +5 der. (tinta 142×22). B: +4 arriba, +10 bajo la línea base (la palabra no tiene descendentes), +6 izq., +5 der. tras el punto | casi (A algo más holgada: 27 % del alto de la tinta frente a ≈ 6 %) |
| Radio | ≤ 1–2 px | A ≈ 3 px; B ≈ 2 px | casi |
| Color | #FCD801 | #E4EB51 (A) / #E4EA51 (B, lejos de las letras) | no cuenta (acento a propósito) |
| Opacidad | 100 %, plano | A: 100 % (multiplica sobre blanco: #E4EB51 limpio). B: 100 % pero ensuciado por la sombra del texto: mediana #C7CA48, hasta #8B8F2A junto a las letras | A sí; B no |
| ¿Detrás del texto? | sí, texto negro encima | A: sí (el texto se ve oscuro #081E00 a través del `multiply`). B: sí (`zIndex −1`), texto #020000 | sí |
| Color del texto | negro siempre (ya estaba escrito) | B: la palabra entra en f 1941 en LIMA y desenfocada (1 f) y en f 1942 pasa a oscuro; f 1942–1948 la parte aún sin cubrir («…idad.») es texto oscuro sobre el plano | no |
| Punto final | — | dentro del resalte | — |
| Salida | con el lavado de la tarjeta, 7–8 f | A: con el corte seco del bloque (f 1016→1017). B: con la salida de la frase: 99 % en f 1970, 6 % en f 1971, 0 en f 1972 (fundido de 5 f con desenfoque y subida de 19 px) | no (más brusca: 0–2 f visibles) |
| Sonido | ninguno | ninguno | sí |

## Qué cambiar en el código

- `estudio/src/comun/Motion.tsx`, `Palabras` (palabra con `marcador`): la sombra del texto (`textShadow`) cae sobre el resalte → quitar la sombra en la palabra marcada (`textShadow: "none"`), como la referencia (lima plano bajo texto negro).
- `estudio/src/comun/Motion.tsx`, `Palabras`: el color oscuro (`#0b0c10`) se pone en toda la palabra desde el primer fotograma del barrido → recortar el cambio de color con el mismo avance del resalte (dos capas con `clip-path: inset(0 X% 0 0)`: oscura donde ya hay resalte, blanca donde no), y que la palabra no entre en color de acento ni desenfocada en f 1941 (entrada normal en blanco, o directa).
- `estudio/src/comun/Motion.tsx`, `Palabras`: caja del resalte `top: 0.1em / bottom: 0.02em` → queda +4 px sobre la ascendente y +10 px bajo la línea base; la referencia deja +3 / +2 px contando la descendente. Con palabras con descendente la nuestra ya casa; no hace falta tocarlo (se anota porque en «claridad.» la caja se ve caída 6 px).
- `estudio/src/comun/Motion.tsx`, `MarcaCaptura`: `borderRadius: 1.5u` → `0.75u` (≈ 1–2 px); margen de la caja: +6/+5 px sobre una tinta de 22 px → ≈ +3/+2 px.
- Salida: en la captura depende de la vuelta del bloque (ver `03`: `"vuelta": "crece"`); en `Palabras` la tabla de salida `[1, .55, .27, .14, .05, .02]` hace desaparecer el lima en 1–2 f → mantener el resalte con la opacidad del texto (ya lo hace) pero alargar a 7–8 f si se quiere el lavado de la referencia.

## Sobre el bruto

- (B) ¿Tapa la cara? No: la frase «Tu objetivo es volver a pensar con claridad.» va en y 840–893, sobre el pecho y las manos. El resalte (x 1300–1539) cae sobre el hombro y el fondo claro: se lee bien una vez puesto.
- (B) Mientras barre (f 1942–1948), «…idad.» en oscuro sobre la sudadera y el fondo gris (#A99595) se lee mal durante 5–7 f; y en f 1941 hay 1 f de la palabra en lima desenfocada (destello).
- (B) A tamaño real (×3): halo oscuro de la sombra alrededor de cada letra sobre el lima (≈ 6–8 px de ancho); el punto final queda a 5 px del borde derecho, bien.
- (A) A tamaño real (×4): caja limpia, esquinas de ≈ 3 px, texto nítido debajo; a 1 px fuera del borde hay un tinte amarillo pálido (#FFFFD4) que es submuestreo de color del vídeo, no del dibujo.
- (A) ¿Se lee? «La dopamina» mide 142×22 px tras el zoom: se lee justo (ver `03`).
- ¿Se sale? No.

## No comprobado

- Los valores de la referencia (caja, color, radio, lavado de salida) vienen de su LEEME y de sus tiras; no los he vuelto a medir.
- El radio nuestro está estimado a ojo sobre el recorte ×4 (±1 px).
