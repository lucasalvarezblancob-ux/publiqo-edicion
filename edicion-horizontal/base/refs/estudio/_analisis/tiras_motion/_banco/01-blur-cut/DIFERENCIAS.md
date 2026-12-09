# 01 · Blur cut — referencia frente a nuestro vídeo

Nuestro: vídeo del banco (copia medida: `Desktop\pruebas-skill\motion-banco\nuestro_v1.mp4`), bloque `pantalla`: ida del bloque 1 en f 811–827 (corte f 817) y del bloque 3 en f 1406–1422 (corte f 1412).
Desenfoque medido ajustando una gaussiana entre el vídeo final y el montaje limpio del mismo fotograma (presentador) y entre el gráfico y él mismo ya nítido (gráfico).
Tiras: `entrada.jpg` (bloque 3, f 1404–1426), `entrada_bloque1.jpg` (f 809–831), `salida.jpg` (f 866–878: el bloque 1 sale por corte al bloque 2), `salida_bloque3_con_asentamiento.jpg` (f 1802–1824), `acabado.jpg` (f 1430).

| Qué | Referencia | Nuestro | ¿Coincide? |
|---|---|---|---|
| Saliente (presentador): nº de fotogramas | 6 f y corte | 6 f y corte (f 811–816 / f 1406–1411) | sí |
| Saliente: σ por fotograma (px) | 0,5 · 2 · 3 · 5 · 7 · 10 | bloque 1: 0,25 · 1,25 · 2,5 · 4,5 · 7,0 · 10,0; bloque 3: 0,5 · 1,25 · 2,5 · 4,5 · 7,0 · 10,0 | sí (±0,75 px en el 2.º y 3.º) |
| Corte | seco, sin mezcla de opacidad | seco (f 816 100 % presentador, f 817 100 % lienzo) | sí |
| Entrante (gráfico): σ por fotograma | 16 · 10 · 7 · 5 · 4 · 3 · 2 · 1,5 · 1 · 0,5 (10 f) | bloque 3 (título «FUERA»), f 1412→1421: 15,75 · 11,25 · 7,5 · 5,0 · 3,5 · 2,25 · 1,5 · 1,0 · 0,75 · 0,5; nítido en f 1422–1424 | sí (≤ 1 px) |
| Entrante en el bloque 1 | el gráfico se ve desde el fotograma del corte, a 16 px | lienzo VACÍO f 817–826: el número llega en f 827, con el desenfoque ya en 0 → el enfoque no se ve | no |
| Escala / desplazamiento en la ida | ninguno | ninguno | sí |
| Corte de montaje dentro del desenfoque | ninguno | sí: cambio de toma (y de ×1,25 a ×1,0) en f 815 (bloque 1, a 2 f del corte) y en f 1409 (bloque 3, a 3 f del corte) | no |
| Vuelta: gráfico que se va (σ) | 0,5 · 1,5 · 2,5 · 4 · 5 · 8 | capítulo f 868→873: 0,25 · 1,0 · 2,0 · 3,5 · 5,5 · 8,0; lista f 1804→1809: 0 · 0,75 · 2,0 · 3,5 · 5,75 · 8,0 | sí |
| Vuelta SIN asentamiento: presentador que entra | 18 · 10 · 7 · 5 · 4 · 3 · 2 · 1,5 · 0,5 · 0,5 (10 f), a pantalla completa y sin escala | no existe en nuestro vídeo: el bloque 1 corta en f 874 al presentador NÍTIDO y desde f 875 encoge a tarjeta (bloque 2 pegado); el bloque 3 vuelve con asentamiento (ver `31`) | no (falta la segunda mitad del blur cut en el bloque 1) |
| Sonido de la ida | golpe + whoosh en corte + 3 f, +0,2 dB sobre la voz | bloque 3: whoosh desde f 1412 (el corte), pico f 1414–1415 (−15,5/−17 dBFS), golpe grave desde f 1415 (corte + 3) sostenido ≥ 10 f a −16/−17 dBFS; voz a −12/−15 → 2–3 dB POR DEBAJO de la voz. Bloque 1: solo los sonidos del capítulo (ver `17`) | casi: el fotograma sí; el nivel, 2–3 dB más bajo |
| Sonido de la vuelta | ninguno | ninguno (f 1810 y f 874) | sí |
| Fondo del gráfico | azul | lienzo oscuro: centro #282A23, esquinas #0E0F14 | no cuenta (tema) |

## Qué cambiar en el código

- `herramientas/montaje/motion_plan.py`, `items_motion` (bloque `pantalla` con `capitulo`): la primera pieza del lienzo debe estar puesta en el fotograma del corte para que se vea el enfoque (16 px → 0 en 10 f); hoy el número entra en corte + 10 con el lienzo vacío. Ver `17`: o el paneo de la trama llena esos fotogramas, o el número entra en el corte.
- `herramientas/montaje/motion_plan.py`: cuando un bloque `pantalla` va seguido sin hueco de otro bloque (`tarjeta`), el presentador entra nítido: aplicar `blur_vuelve` (18 px → 0 en 10 f, `desenfoqueCorte`) también a esa entrada, o dejar ≥ 10 f de presentador a pantalla completa antes de `encoge`.
- `herramientas/montaje/motion_plan.py` (o el EDL): que ningún corte de montaje caiga dentro de los `sale` = 6 f previos al corte de bloque: adelantar el inicio del bloque al corte de toma (f 815 → corte de bloque en f 815; f 1409 → corte de bloque en f 1409) o retrasar el corte de toma.
- Sonido de la ida (`whoosh-short` 0,30 + `impact-bass-1` 0,16 en +3 f): subir ≈ +3 dB (0,30 → 0,42 y 0,16 → 0,23) para igualar la voz como en la referencia.

## Sobre el bruto

- ¿Tapa la cara? Durante los 6 f de salida el presentador solo se desenfoca (no se mueve ni escala): la cara no se tapa ni se corta.
- El salto de toma dentro del desenfoque (f 815 y f 1409) se ve como un «clic» de postura y de escala con la imagen ya a 4,5–7 px de desenfoque: es lo que más delata frente a la referencia.
- Bloque 1: 10 f de lienzo oscuro vacío (f 817–826) entre el presentador y el número.
- Salida del bloque 1 (f 873→874): de gráfico desenfocado a 8 px a presentador nítido en 1 f; y en f 875 ya está encogiendo: no hay ni un fotograma de reposo a pantalla completa.
- Acabado a tamaño real (`acabado.jpg`, f 1430): gráfico nítido, sin restos de desenfoque ni halos.

## No comprobado

- El nivel del sonido de la referencia frente a su voz (+0,2 dB) viene de su LEEME; el nuestro lo mido en `trabajo/fx.wav` (RMS por fotograma) frente a la voz del mismo tramo.
- El desenfoque entrante del bloque 1 no se puede medir: no hay nada en pantalla mientras dura.
