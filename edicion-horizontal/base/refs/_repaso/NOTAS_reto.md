# NOTAS de la segunda pasada: grupo reto (7 vídeos de 4 canales + 1 de Lucas)

Síntesis del 2026-12-25 sobre las 8 fichas de `fichas/reto/` (rama `segunda-pasada`). Las 8 están vistas enteras. Corrige los números de
`../dinamicos/estilos/reto.md`, que salían del detector y de recuentos a ojo de 3–5 minutos. Los totales «de 7» no cuentan
lucas-survivor, que es de contraste. Claude no oye: la música y los efectos son pistas medidas.

| Canal | Fichas (nombre corto de `reto.md` · id) |
|---|---|
| Plex | plex-30d `kvPKQ0B9RRo` · plex-7d `kLwVAYDdMeI` |
| Jesse James West (en inglés) | jjw-diamond `aSV2zd-qch0` · jjw-rhea `11WwqobM_RE` |
| MrBeast (en inglés) | mrbeast-extremos `gTKS8SAwUzE` · mrbeast-trap `3RmOvxilbPM` |
| The Fezz | fezz-21 `k17LT9yvbYk` |
| Lucas (contraste) | lucas-survivor `QwP9mT5jjJs` |

## 1. En una página

1. **La cifra se mueve en el corte y la imagen se queda quieta.** El contador salta de 16 a 29 en la misma toma y al mismo tamaño
   (fezz-21, 22 veces); así se quita lo aburrido sin engañar a nadie. Nuestro contador solo cuenta seguido.
2. **Nada entre el arranque del pico y el resultado.** 4 de 7 pasan de 28 a 92 s sin una letra nueva. Solo se queda el contador, si es la prueba.
3. **Lo que no es de ahora va marcado**: «COMING UP», «EARLIER» o recuerdo (4 vídeos, 2 canales). La regla la tenemos; la pieza, no.
4. **La música se quita para que se oiga la broma**, no solo antes del golpe: 0,4–4,3 veces por minuto. En jjw-rhea, 62 de 90
   bromas tienen la música callada cerca.
5. **Nuestra música de reto sonaba 5 dB más baja de lo que decidió Lucas** (≈ 15 en vez de ~10). Era la calibración. Corregido en `reto.py`.
6. **Con una cámara, el ritmo sale del golpe por corte**: Plex da 3,6–4,1 por minuto, a ×2,1–2,3 y siempre fijos.
7. **Un plano sin nadie vale si se habla de él.** De 286 trozos así, sobran o flojean unos 20. En lucas-survivor, 16 de 36.
8. **El recurso va encima de su palabra o antes.** Tarde, solo una prueba o un recuerdo.

## 2. En qué se parecen y en qué no

| | plex-30d | plex-7d | jjw-diamond | jjw-rhea | mrbeast-extremos | mrbeast-trap | fezz-21 | **Mediana** | lucas-survivor |
|---|---|---|---|---|---|---|---|---|---|
| Cortes/min | 21,1 | 23,3 | 23,1 | 29,7 | 23,4 | ≈ 34 | 30,1 | **23,4** | 17,2 |
| Plano mediano (s) | 2,1 | 1,97 | 2,17* | 1,67 | 2,14 | 1,57* | 1,5 | **2,0** | 2,63 |
| Planos de < 1 s (%) | 18 | 19 | 8,5* | 17,4 | 7,7 | 17* | 25,5 | **17** | 8,9 |
| Corte seco (%) | ≈ 98 | ≈ 95 | 92,3 | 94,1 | 92 | > 90 | casi todo | **≈ 94** | 92,1 |
| Música (%) | 51 | 52 | 80 | 81,6 | ≈ 93 | 100 | 82 | **82** | 70,6 |
| Voz − música (dB) | 12† | 10–11 | 7,7 | 11,8 | 8,9 | 2,7 | 5,8† | **8,9** | encima o a < 3 dB el 44 % del tiempo con voz |
| Veces que calla /min | 0,5 | 0,5 | 1,3 | 4,3 | 1,5 | 0,4 | 0,5 | **0,5** | 3,2 |
| Efectos /min | 0 | 1,5 | 0,8 | 2,1 | 0,7 | 1,3 | 1,7 | **1,3** | 1,1 |
| Humor /min | 2,0 | 2,8 | 1,6 | 2,8 | 2,1 | 0,85 | 1,8 | **2,0** | 3,1 |

\* Del detector. † De la primera pasada, sin volver a medir. Lo que cuenta como «calla» cambia un poco: ≥ 0,5 s en
mrbeast-trap, ≥ 0,7 en jjw-rhea, ≥ 1 en mrbeast-extremos, ≥ 1,5 en lucas-survivor, ≥ 3 en jjw-diamond.

**Por qué se diferencian**
- **Cámaras.** Plex tiene una: corta menos y golpea más. Los demás cambian de cámara y casi no recortan.
- **Tono.** La supervivencia de Plex deja medio vídeo sin música (la noche, el miedo, lo que sale mal). El concurso no la suelta.
- **Gente.** Con 100 personas nadie tiene nombre y manda el contador. Con 2, manda la cara.
- **Cómo se hace largo.** mrbeast-trap alarga las pruebas al quedar menos gente (19 s → 11 min). fezz-21 las acorta (10 min → 106, 60, 45 y
  49 s). No hay regla común.

## 3. Función de los planos

Porcentaje del tiempo:

| Ficha | Habla | Acción | Detalle nombrado | Sitio | Gracia | Reacción | Dato | Respiro |
|---|---|---|---|---|---|---|---|---|
| plex-30d | 49,1 | 23,7 | 15,7 | 2,8 | 1,9 | 1,7 | 1,4 | 0 |
| plex-7d | 44,1 | 18,7 | 21,6 | 2,9 | 6,1 | 0,7 | 3,1 | 0,4 |
| jjw-diamond | 26,7 | 43,6 | 5,4 | 0 | 8,0 | 6,4 | 7,1 | 0 |
| jjw-rhea | 29,0 | 27,4 | 12,5 | 1,7 | 15,9 | 5,7 | 6,3 | 0 |
| mrbeast-extremos | 23,8 | 29,1 | 4,2 | 13,1 | 12,2 | 3,2 | 11,5 | 1,8 |
| mrbeast-trap | 19,3 | 30,3 | 5,3 | 10,0 | 1,0 | 20,7 | 10,9 | 0 |
| fezz-21 | 34,5 | 43,3 | 1,8 | 0 | 3,1 | 6,1 | 11,0 | 0,1 |
| **Mediana** | **29,0** | **29,1** | **5,4** | **2,8** | **6,1** | **5,7** | **7,1** | **0** |
| lucas-survivor | 39,8 | 39,0 | 3,5 | 3,0 | 7,9 | 3,3 | **0** | 2,9 |

- **Nadie descansa con un plano bonito**: respiro 0 % en 4 de 7 y 1,8 como mucho. El descanso lo da el tono, no una pausa.
- **El dato ocupa sitio**: 7 % del tiempo. En lucas-survivor, nada: todas las cifras solo se dicen.
- **La reacción crece según queda menos gente**: mrbeast-trap 11 → 20 → 30 % por partes; jjw-diamond 3,4 → 9,3 %.
- **El recurso y su palabra.** Con la imagen delante: jjw-rhea 13 f de mediana (96 casos), mrbeast-extremos +6 f (41), mrbeast-trap +4 f (44; 1 s
  si hay que leer), fezz-21 +4,5 f en off (16), plex-30d 8–17 f a cámara y 25–80 en off. En jjw-diamond, en la primera palabra de la
  frase (26 casos). La cifra escrita, encima o después (fezz-21, 3 f).
- **Se corta a quien tiene la cifra**: mrbeast-extremos 9–10 f antes de oírla (13:40.52, 13:42.15); fezz-21, 2 f antes, 8 de 8.
- **La prueba no se corta.** Las últimas repeticiones de fezz-21 van enteras, 6–10 s (4:31.90, 9:49.92); la jugada decisiva de
  mrbeast-trap, 4,3 s sin voz (30:00.80); el salto a la caja de jjw-rhea, 6,5 s (11:09.20). Cortarla haría dudar.
- **Una toma larga se sostiene con algo que cambia**: jjw-rhea 27:46.36, 16,1 s con un mapa que cambia cada 2,3 s.

## 4. Planos vacíos

| | Trozos | Segundos | % | Sobran o flojean |
|---|---|---|---|---|
| plex-30d | 30 | 113,9 | 17 | 3 |
| plex-7d | 37 | 246,2 | 30 | 4 |
| jjw-diamond | 6 | 23,1 | 1,8 | 0 |
| jjw-rhea | 50 | 83,4 | 4,3 | 7 |
| mrbeast-extremos | 120 | 307,8 | 22 | 5 |
| mrbeast-trap | 39 | 49,9 | 2,7 | 3 |
| fezz-21 | 4 | 1,2 | 0,1 | 0 |
| **Las 7** | **286** | | | **22 (8 %)** |
| lucas-survivor | 36 | 49,5 | 4,9 | **16 (44 %)** |

- **Cuánto hay no importa; de qué se habla, sí.** mrbeast-extremos lleva un 22 % y no tiene un fallo claro: la voz acaba de nombrar el
  desierto, hay un marcador encima o la distancia es el chiste (19:49.29).
- **La medida de jjw-rhea**: 1–2 s. Si pasa de 2, algo que leer o que se mueva. Si la voz ya está en otra cosa, fuera.
- **Los que fallan se parecen**: se nombra algo que no se distingue (plex-7d 4:52.59, moscas que no se ven, 7,3 s) o sobra la cola
  (plex-30d 7:47). En lucas-survivor es siempre el giro de muñeca: el camino hasta llegar a lo nombrado (5:47.1) o la vuelta (12:38.90).
- **No es un plano vacío**: la cámara mirando al techo porque alguien lo ha pedido (jjw-rhea 22:34.8, 4,3 s). La broma ES el techo.
- **Lo que tapa la lente un instante** (un cuerpo, una mano, el sol) es una costura: jjw-diamond 4:32.5, 4:42.0, 4:45.65 y 9:35.2;
  mrbeast-extremos 17:53.07 y 21:24.35; lucas-survivor 12:11.4 y 16:20.45.

## 5. Humor

- **La gracia está en el montaje, no en el texto.** Quitar la música, cortar a quien calla o contestar con un plano. Una o dos cosas por broma.
- **Quien queda por debajo es quien presenta**: le ganan la edad, el peso y la invitada (jjw-rhea).
- **La imagen lleva la contraria a la voz**: «I woke up at 4» sobre él dormido (jjw-rhea 0:44.28); la barra desmiente la frase (plex-7d 1:35.60).
- **Contestar con un plano, no con una frase**: «¿cómo has entrado?» → EARLIER, le abren la puerta (jjw-rhea 20:55.85).
- **Sembrar y cobrar**: plex-7d 7:25.6 → 8:29.0; el dólar de jjw-rhea (28:37.35 → 31:59.28); la gorra y la sudadera de jjw-diamond.
- **Usar en broma una pieza que ya se conoce**: la lista de pasos apunta palabras raras (jjw-rhea 21:24.25).
- **lucas-survivor hace más bromas que nadie (3,1/min) y mejor cuando monta**: cartel ampliado, provocación, calambre ampliado, general
  para ver la caída y cara (14:37.03–15:01.27). Todo con la misma toma en dos tamaños.

## 6. Letras, y detrás de la persona

- **Sin contar subtítulos, 0,6–3,8 por minuto**: plex-30d 0,6 · mrbeast-extremos 1,0 · mrbeast-trap 1,4 · plex-7d 2,4 · jjw-rhea 3,2 · jjw-diamond 3,8.
- **Marcador de varios equipos** (mrbeast-extremos, 13 veces): tres filas que no se mueven y **solo está encendida la que se nombra**, en
  5–6 f; las demás, al 50 %. Entra ya con su largo. Crece una sola vez, y esa es la noticia (17:19.0, 59 → 72).
- **Encender lo nombrado** sale también en jjw-rhea (la línea de la pizarra, 28:15.36), mrbeast-trap (3:28.04, 20:34.10) y fezz-21 (el índice, 15:36.95).
- **La casilla entra sin marcar y se marca 1–3,7 s después**, en la frase que lo confirma (jjw-rhea, 27 veces; jjw-diamond).
- **Una sola campanilla para todo lo que se cumple**: la casilla y la nota final (jjw-rhea, 33).
- **Dos piezas de juego a la vez, sí, en esquinas distintas** (jjw-diamond aparta el contador cuando entra otra).
- **Lo que no lleva letra**: la voz en off, lo serio, el pico y el nombre del sitio.
- **Detrás de la persona: 2 de 7, y casi nunca.** jjw-diamond, la lista (11:03.46). mrbeast-trap, tres palabras detrás de quien calla y
  elige (13:18.17–13:22.43). En las otras cinco, nada. En reto no es un recurso: lo que manda son las cifras, y van delante.

## 7. Zooms

- **Con una cámara, golpes por corte y fijos**: plex-30d 45 (4,1/min, ×2,27), plex-7d 48 (3,6/min, ×2,08). Ni uno suena.
- **Con varias, menos**: jjw-diamond 40 cortes a más cerca (×2,00), fezz-21 22 (×1,55, y 10 en 54 s, en la prueba que menos se ve),
  mrbeast-trap 5 en 30 minutos.
- **El zoom animado de jjw-rhea enseña, no subraya**: 34, de 12 a 20 f. Más de la mitad ABREN: nacen en una cosa y descubren quién está
  (13:59.44, 19:32.40, 30:23.15). mrbeast-extremos lo hace con tirones hacia atrás (5:19.32, 11:21.2, 14:31.2).
- **El golpe en el silencio**: antes del remate (plex-30d 4:01.94 y 5:43.14, ≈ 0,75 s) o entre la pregunta y la respuesta (mrbeast-trap 13:35.65 y
  16:39.10). Son dos vídeos: buena idea, poco respaldo.
- **Zoom lento.** Hay más del que decía `reto.md`: mrbeast-trap 74 de 113 planos de una prueba (+2,9 %/s), mrbeast-extremos 12 planos de trípode
  en el descanso (+4,5–4,8 %/s), jjw-rhea en objetos y archivo. Choca en parte con la decisión 3 de Lucas: va en «Por decidir».
- **Donde hay contador no hay zoom** (jjw-diamond): el número ya se mueve.

## 8. Transiciones

- **Corte seco del 90 al 98 %.** Lo demás tiene significado:
  - **Destello**: entrar y salir de un gráfico, un recuerdo o un sitio. jjw-rhea 41, mrbeast-trap 46 (ninguno une dos planos del juego),
    mrbeast-extremos ≥ 10.
  - **Fundido de 10–25 f dentro de la misma actividad**: «seguimos, más tarde». jjw-diamond 27, con el contador quieto encima (5:14.95,
    de 10 a 390); mrbeast-extremos 4 en el cuerpo (15:31.43); jjw-rhea 11, casi todos en recuerdos.
  - **Unión por gesto o por luz**: bota que pisa arena → bota que pisa un charco (mrbeast-extremos 3:46.93).
- **El destello de jjw-rhea dura más de lo que decíamos**: la mitad se va en 5–6 f y no queda limpio hasta 12–13. El nuestro son 6 f.
- **Los saltos en el mismo encuadre se tapan con un gráfico quieto**: 7 de los 17 de jjw-rhea.
- **lucas-survivor**: 20 entradas con deslizamiento en espejo de 1–8 f, 15 al cambiar de sitio o de tema. Ninguna referencia lo usa.

## 9. Música

- **Calla debajo de la broma entera** y vuelve en un corte, con una acción (jjw-rhea 5:45.4, 11:52.14). En mrbeast-extremos, 14 de 35 veces
  vuelve 0,2–0,5 s antes del corte.
- **Sin voz y sin música, sí, pero pegado a un golpe o a una espera**: jjw-rhea 14 ratos de 0,6–2,9 s. `reto.md` decía que no lo hacía nunca.
- **En lo serio** calla en la pregunta y, con la respuesta, entra un fondo sin ritmo (jjw-rhea 3:33.21 y 29:53.93). Un solo vídeo.
- **Los efectos eran un suelo**: jjw-rhea pasa de 26 a 67 con un molde de su campanilla. La mediana sube de 0,85 a 1,3 por minuto.
- **Calibración nuestra**, medida hoy con `paso6_musica.py`:

| Vídeo | BASE −19 (antes) | BASE −13,5 (ahora) |
|---|---|---|
| `reset-dopamina` | 16,2 dB bajo la voz | 10,7 |
| prueba del documental | 14,3 | 8,8 |

  Lucas decidió «~10 dB bajo la voz», así que cambia el número, no la decisión. Sin voz queda a −5,3 dB, y el pico final a −1,5 dB, igual que
  siempre. **Nadie lo ha oído.**

## 10. Lo que no hacemos

| Qué | Quién | Cómo queda |
|---|---|---|
| Contador que salta en el corte | fezz-21, jjw-diamond, jjw-rhea, mrbeast-trap | mejora `contador-que-salta` |
| Marcar lo que es de otro momento | jjw ×2, mrbeast ×2 | mejora `fuera-de-momento` |
| Que el programa diga si la música está donde la pide el estilo | (lo nuestro) | mejora `musica-objetivo` |
| Marcador de filas con solo una encendida | mrbeast-extremos; parecido en 3 | propuesta: falta un vídeo nuestro con cifras |
| Plano que nace cerrado y se abre para descubrir | jjw-rhea, mrbeast-extremos | propuesta: 2 vídeos |
| Golpe en el silencio de antes | plex-30d, mrbeast-trap | propuesta: 2 vídeos |
| Fundido para «más tarde» | jjw ×2, mrbeast-extremos | propuesta: es de gusto |
| Fondo sin ritmo en lo serio | jjw-rhea | propuesta: 1 vídeo |

## 11. Qué decía la skill → qué se ve ahora → dónde

| `reto.md` decía | Se ve | Dónde |
|---|---|---|
| Mediana de 27 cortes/min (20–34) | 23,4 (21–34) | recuento plano a plano de las 7 |
| Música 78 % y 9,1 dB bajo la voz | 82 % y 8,9 dB | las 7 |
| «la barra crece en pantalla (mrbeast-extremos)» | entra con su largo; se enciende la fila nombrada y crece una vez | 13:38, 17:19.0 |
| «Nunca dos piezas de juego a la vez» | dos, en esquinas distintas | jjw-diamond |
| plex-30d, una toma de 34 s; plex-7d, ≈ 25 s | llevan saltos; las más largas, 17,9 y 14,3 s | 9:29.87 |
| Efectos: 0,85/min (0–1,45) | 1,3 (0–2,1) | jjw-rhea, 67 |
| «jjw-rhea lo cumple sin excepción» (nunca sin voz ni música) | 14 ratos de 0,6–2,9 s | 6:28.7, 9:19.6 |
| mrbeast-trap, subida en «11 de 11 cañonazos» | clara en 7–8 | la final |
| Golpes: plex-7d 2,1/min, plex-30d 3,5/min | 3,6 y 4,1 | 48 y 45 contados |
| Punch de mediana ×1,6 | ×2 | Plex ×2, jjw-diamond, fezz-21 |
| Zooms de jjw-rhea en reacciones, 1,2/min | 1,06/min, y más de la mitad abren el plano | 34 contados |
| jjw-rhea ≈ 30 destellos; mrbeast-trap 43 | 41 y 46 | luz de cada fotograma |
| Los subtítulos ampliados de plex-30d, ¿descuido? | a propósito: la frase repetida sale más grande | 3:09.7, 7:42.96, 9:18.1 |
| lucas-survivor graba con una cámara 360 | casi seguro una de acción, en la mano | la mano tapa la lente, 4:46.8 |
| lucas-survivor: 0 cambios de escala, silencios casuales | 3 acercamientos por corte; los silencios largos caen en su sitio | 14:37.03; 5:16.5 |

## 12. Dudas

- Nadie ha oído ni las referencias ni la música nueva de `reto.py`.
- Voz − música lleva dentro gritos y ambiente en mrbeast-trap, fezz-21 y jjw-diamond: la distancia real es mayor. En fezz-21 va por tramos de 0,4 a
  12,9 dB y la mediana es la de la primera pasada.
- La calibración sale de dos vídeos míos y dos de la unidad de vlog, con dos voces: ±1 dB.
- La función de cada plano es a criterio; uno de cada diez puede bailar.
- Los detectores de música no ven los fondos suaves, así que alguna «calla» puede no serlo.
