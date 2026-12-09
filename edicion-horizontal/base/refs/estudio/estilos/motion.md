# Estilo MOTION (estudio): persona a cámara en plano fijo + motion graphics hechos desde cero

Capa opcional, **aislada de la base**: solo se aplica si `out/<slug>/proyecto.py` lleva `ESTILO = "motion"` (o el
`perfil.md` del creador dice `Estilo por defecto: motion`). No cambia `../../dinamicos/CONTEXTO.md`, ni `preferencias.md`,
ni otros vídeos. Lucas, 2026-12-08: «esto se usará solo para los vídeos de estudio. No hace falta que aprendas cosas para
la skill global». Los números del motor van en `motion.py`; las piezas, en `estudio/src/comun/Motion.tsx`; el paso del plan
a piezas, en `herramientas/montaje/motion_plan.py`.

**Qué es**: alguien explica algo a cámara en un plano fijo de estudio y, sobre lo que dice, entran gráficos hechos a medida:
textos cinéticos, capturas en panel, listas, cifras, iconos, tarjetas, diagramas. Los gráficos tapan al presentador, lo
encogen a una tarjeta o se le ponen al lado. Todo entra con desenfoque y sin rebote, y una cámara virtual mueve lo que no se
mueve solo.
**Estado**: analizado (16 refs, 2026-12-08/09, medidas a 1 fotograma en el Windows; con `motion.py` y `Motion.tsx`).

Sale de 16 fichas en `../<creador>/`: Adrián Sáenz ×5, camposgym ×4, Aleix Treso ×2, Arnas St, Caffeinated Blogger, vidIQ,
Yeray Artajo y Matt Penny. Los hallazgos cruzados, con cada cifra y su ficha, están en `../NOTAS_motion.md`. Las
herramientas (repos de animación, de sonido y el tutorial de Three.js) están en `../_herramientas/`. Las abreviaturas (CG,
AT, AS, ARN, MP, VQ, YA, CB) son las de NOTAS § 0.

## 1. Tres preajustes (Lucas, 2026-12-09: «3 preajustes»; por defecto «cámara con bloques»)

Se elige uno por vídeo con `MOTION_PREAJUSTE = "camara" | "pantalla" | "explicador"` en `plan.py`. Si no se pone, va
`camara`. El preajuste decide el `modo` y el `tema` de los `BLOQUES` que no los lleven, la música y la densidad.

| | **camara** (CG ×4) — por defecto | **pantalla** (AS ×3, MP) | **explicador** (AT, VQ, YA, ARN) |
|---|---|---|---|
| Presentador a pantalla completa | 53–75 % | 10–35 % | 6–39 % |
| Junto al gráfico | casi nunca | 50–82 % (tarjeta o partida) | 19–52 % (encogido a tarjeta) |
| Cómo se aparta | **blur cut** (modo `pantalla`) | **pantalla partida**, disolución con desenfoque (modo `partida`) | **se encoge a tarjeta** en 5 f (modo `tarjeta`); ARN: **lavado a gris** (modo `gris`) |
| Lienzo (`tema`) | `oscuro` | `oscuro` (AS) o `claro` (MP) | `claro` (AT, YA) o `gris` (ARN) |
| Elemento nuevo cada | 2–3 s en bloque; bloques cada 30–80 s en el cuerpo | 3–6 s | 0,9–2,5 s |
| Cortes de escala | ×1,20–1,30 (`ESCALAS` de `motion.py`) | pocos (1,9–2,9 cortes/min) | ×1,04–1,07: `ESCALAS = [1.0, 1.06, 1.0, 1.05]` en `plan.py` |
| Música | solo bajo los bloques | continua y baja | solo en el gancho |
| SFX | whoosh en ≈40 % de las entradas de bloque | casi ninguno | tarjetas de capítulo, sellos, cascadas (≈3/min) |

Lo que no cambia entre preajustes es la forma de animar (§ 2), la sincronía con la voz (§ 2.4) y lo que suena (§ 6).

## 2. Cómo se anima (las reglas que comparten las 16)

1. **Entrada = blur-in sin rebote.** Opacidad 0 → 1, desenfoque 6–20 px → 0, escala 0,92–0,95 → 1, ease-out expo o
   cúbica. **6 f de mediana** (4–9 f, n = 161). Es la entrada por defecto en 12 de 16 fichas. `Motion.tsx` → `entrada()`.
2. **Rebote solo en iconos, insignias y sellos** (≈8 % de las entradas: +4–35 %). Nunca en texto ni en paneles.
3. **Salida = blur-fade sin moverse**: 4–8 f ease-in, desenfoque 0 → 10–20. O la pieza se va con el corte. `salida()`.
4. **Cada pieza entra en su palabra.** La mediana de las entradas es 0 ms (P25 −150 ms):
   - palabra a palabra: 0 ± 1 f;
   - rótulos: de −60 a −480 ms (`"antes": 0.2` en la pieza);
   - listas: de −0,8 a −1,1 s, para que la fila esté puesta al decirla (`motion_plan.py` adelanta 0,9 s cada `en`);
   - cifras que cuentan: arrancan entre −0,1 y −1 s y llegan cuando se dice (`"antes": 0.5`, `dur_f` hasta la palabra).
5. **Nada se queda quieto.** Las capturas y los gráficos derivan 1–3 %/s (`deriva`, 1,5 de serie), y la cámara virtual se
   acerca ×1,5–1,7 en 15 f ease-in-out a la zona que se nombra (`zooms` de la captura). Al presentador se le acerca un
   1,2 %/s (`CREEP`, de +0,4 a +2,5 %/s en las refs) y vuelve en cada corte.
6. **Un acento sobre neutro.** La palabra clave en el acento (el de la marca del creador) y lo demás en blanco, negro o
   gris. Lo que deja de nombrarse baja al 40 % (`atenuar` de la lista).
7. **Letra: grotesca de 600–800 con tracking negativo** (−1 a −5 %) para el texto; condensada para titulares (Anton en CG).
   En Motion.tsx, `F_TXT` (textos) y `F_ANCHA` (titulares) de la marca del creador.
8. **Cajas: radio 10–40 px y o sombra suave o borde de 1 px, nunca las dos cosas** (temas de `Motion.tsx`).
9. **La densidad cae después del gancho.** En el primer minuto, un elemento cada 0,7–1,5 s; en el cuerpo, cada 3–15 s
   (MP), o bloques cada 30 s (CG-4anos). Igual con los SFX: casi todos en el gancho.
10. **Tamaños** (% del alto): palabra a palabra 3,3–5,6 (`tam` 0,048 de serie); rótulo 12–21; palabra gigante 9–23 (hasta
    36 sola); píldora CTA 6,5–13; captura en panel 60–98; tarjeta de clip vertical 79–93.

## 3. El presentador y los bloques (`BLOQUES` en plan.py)

Un **bloque** es un tramo en que el gráfico manda y el presentador se aparta. Mientras dura, el presentador sale del
**montaje limpio** (`paso4_render.py` lo saca solo antes de las capas: `trabajo/limpio/tNNN.mp4`) y Remotion lo mueve.

```python
BLOQUES = [(("IMG_0001", "la clave es la proteína", 0), 6.5),                       # modo y tema del preajuste
           (("IMG_0001", "fíjate en esta web", 0), 9, {"modo": "partida", "lado": "der", "tema": "claro"})]
```

| Modo | Qué hace (medido) |
|---|---|
| `pantalla` | **Blur cut** (CG): en los 5 f de ANTES del ancla el presentador se desenfoca (0 → 24, ease-in) sin fundirse; en el ancla hay **corte** al lienzo y las piezas entran con su blur-in. Al acabar, **corte** al presentador desenfocado (30) y a ×1,12, que se enfoca en 6 f expo y se **asienta** hasta ×1 en 40 f ease-out expo (CG-sano S20, CG-carbos T02). Nunca fundido cruzado. Whoosh 0,3 s antes en ≈40 % de las entradas (`"whoosh": True/False` manda). |
| `tarjeta` | El presentador **se encoge a una tarjeta** redondeada en 5 f ease-out expo (AT-nichos A09, AT-10cosas M01): `caja` [x0, y0, x1, y1], de serie abajo a la derecha (≈1/3 del ancho). Whoosh suave. |
| `partida` | **Pantalla partida** (AS, MP): el presentador a un `lado` en tarjeta, con disolución con desenfoque de 14 f (10–23 f, 25–40 px). |
| `gris` | **Lavado a gris** (ARN): el presentador se funde al gris del tablero en 10 f `inOut` y los gráficos van encima. Sin `tema`, usa el tablero `gris`. |

- Las piezas de `MOTION` que caen dentro de un bloque toman su `tema` y su **zona libre** (la pantalla entera, o lo que deja
  la tarjeta). Si una pieza sigue después del final del bloque, se recorta y paso3 avisa.
- **Fuera de los bloques** las piezas van **sobre el presentador**: texto blanco con sombra, al lado contrario de la cara.
- El presentador a pantalla completa nunca pasa más de lo que marca el preajuste sin que entre algo (mediana de las refs:
  ≈27 s; CG llega a 70–80 s en el cuerpo, AT a 4,5 s).
- Cortes de escala, `FUERTES` y `ENTRADAS` siguen funcionando como en la base, con los números de `motion.py`.

## 4. Lienzo, color y letra

- **Temas** (`tema` en el bloque o la pieza):
  - `oscuro`: CG y AS. Casi negro con un brillo radial del acento y grano.
  - `claro`: MP, AT y YA. #FBFAFD con rejilla de 48 px, tarjetas blancas con sombra lila suave y sin borde.
  - `gris`: ARN. Tablero gris cálido con viñeta y grano.

  `tema_extra` cambia cualquier color de un tema para un vídeo.
- **El acento es el de la marca del creador** (`marca.json`), nunca el de la referencia. Para Lucas, #E6EC52, Anton para
  titulares y Montserrat 800 para textos, sin rosa. El azul de CG, el rojo de AT y el morado de MP son de ellos: no se copian.
- Las letras de las refs que no son libres (SF Pro, Druk, Pricedown) no se usan: Inter Tight, Anton o la del creador.

## 5. Las piezas (`MOTION` en plan.py → `Motion.tsx`)

`MOTION = [(ancla, segundos, "tipo", {datos})]`. Dentro de los datos, un tiempo es un número (segundos desde que entra la
pieza) o un **ancla** (esa palabra). `"antes": s` adelanta la entrada; `"mudo": True` la deja sin sonido. Número del
catálogo de NOTAS § 4 entre paréntesis. **Imprescindibles** (salen en casi todas las refs) en negrita.

| Tipo | Para qué | Datos principales |
|---|---|---|
| **`palabras`** (4) | la frase que se dice, palabra a palabra con blur-in de 3 f, en su fotograma | el ancla ES la frase (sus palabras son el texto); `clave` (palabras en el acento), `resalte: "marcador"`, `y`, `tam`, `por_linea` |
| **`rotulo`** (8) | palabra clave junto a la cabeza, en dos niveles | `texto` («\|» parte línea), `arriba` (sobretítulo en el acento), `caja`: ninguna, oscura, clara o vidrio; `lado`, `y`, `acento` |
| **`lista`** (11) | se construye fila a fila; lo ya dicho baja al 40 % | `filas`, `en` (un ancla por fila: entra 0,9 s antes), `check`, `numeros`, `titulo`, `atenuar` |
| **`cifra`** (15) | cuenta hasta la cifra con ease-out expo | `hasta`, `desde`, `prefijo`, `sufijo`, `dec`, `etiqueta`, `arriba`, `dur_f`; con € o $, caja registradora |
| **`captura`** (3+2+7+16) | captura real en panel con cámara virtual, zoom a la zona y resaltes | `img` (en `estudio/public/`), `marco`: panel, navegador o móvil; `url`, `alto`, `zooms` [[t, [x0,y0,x1,y1] o None]], `marcas` [[t, caja, "marcador"/"recuadro"/"foco"/"flecha"]], `deriva` |
| **`clip`** (6) | vídeo vertical u horizontal en tarjeta sobre su propio fondo desenfocado (CG), o PiP (ARN) | `src` (en `estudio/public/`), `pip`, `alto`, `desde` |
| **`iconos`** (9) | iconos o baldosas que nacen escalonados (aquí sí rebota) | `iconos` [{img o emoji, txt}], `en`, `rebote` (0 = blur-in), `baldosa`, `pops` |
| **`tecleo`** (10) | prompt, chat o buscador que se escribe | `texto`, `cps` (30), `empieza`, `mono`, `boton` |
| **`capitulo`** (17) | tarjeta de capítulo o puesto: número grande + título | `n`, `titulo`, `arriba`, `de` (puntos n de total), `num_en` |
| `slam` (33) | palabra o cifra gigante sola | `texto`, `tam`, `s0` |
| `sello` (34) | veredicto girado que cae | `texto`, `color`, `giro`, `x`, `y` |
| `pildoras` (14) | chips de etiqueta o estado | `pildoras`, `en`, `activa` |
| `cta` (25) | «enlace en la descripción», abajo al centro | `texto` |
| `comparacion` (24) | A vs B; la ganadora con el acento | `a`/`b` {titulo, valor, nota}, `gana`, `gana_en` |
| `diagrama` (13) | nodos en cadena con conectores que se trazan | `nodos`, `en` |
| `barras` (19) | barras que se llenan | `barras` [{txt, valor, etiqueta}], `en` |
| `titular` (36) | título de escena con sobretítulo | `texto`, `arriba`, `clave` |

Lo que no está en la tabla (rejilla de miniaturas, ecuación, pixel art, máscaras, whips, morph) se hace como gráfico
propio del vídeo (`PROPIOS`), con las mismas reglas de § 2. Cantera: video-shotcraft (transiciones) y el registry de
HyperFrames (`../_herramientas/repos_animacion.md`). Antes de escribir un componente nuevo, la skill
`remotion-best-practices`.

**3D** (tipo 20: objeto o escena protagonista, tarjetas de vidrio «premium»): **en prueba** (2026-12-09). Lucas eligió
ver dos demos de ≈15 s, una con Three.js suelto renderizado con Playwright y otra con `@remotion/three`, y escoger. La
receta está en `../_herramientas/tutorial_threejs.md`. Se apunta aquí cuál queda y cómo se pide en el plan.

## 6. Sonido (Lucas, 2026-12-09: «como las referencias»)

**La mayoría de las piezas no suenan.** La mediana es ≈1,7 SFX/min y casi todo cae en el gancho y en las transiciones. La
receta de la skill de sonido (≈20/min) **no** vale aquí: de ella vale la tabla de qué evento lleva qué efecto, no la
densidad. `motion_plan.py` pone esto solo, en `"sons"`, con el sonido de serie más parecido:

| Evento | Efecto (`estudio/public/sonidos/`) | Cuándo |
|---|---|---|
| Entrada de bloque `pantalla` | whoosh-short 0,30 | ≈40 % de los bloques, 0,3 s antes del corte |
| Encogido a tarjeta | whoosh-short 0,16 | 0,15 s antes |
| Capítulo | whoosh-short 0,26 + ding 0,30 | whoosh 0,3 s antes; ding con el número (+0,7 s) |
| Sello | whoosh-short 0,22 + impact-bass-1 0,34 | el impacto al caer (3 f) |
| Slam | impact-bass-2 0,28 | al llegar |
| Iconos en cascada (y listas con `pops`) | pop 0,10 por ítem | en cada uno |
| Tecleo | typing 0,12 | lo que dura escribir |
| Cifra de dinero | caja-registradora 0,22 | al llegar |
| Palabra a palabra, rótulo, píldora, zoom, deriva, corte de escala, resaltado, captura | **nada** | — |

Si un vídeo se pasa de ≈3/min fuera del gancho, se quitan (`"mudo": True` o `"whoosh": False`). `"sons"` a mano manda:
`[[archivo, ganancia, fotograma desde su entrada, duración?]]`.

## 7. Música

Voz − música de 8 a 26 dB, mediana ≈18,7 → `MUSICA_NIVELES BASE −27` en `motion.py`. Por preajuste, con `VENTANAS`:
- **camara**: solo bajo los bloques gráficos, 10–17 dB bajo la voz (CG). Ventanas = los bloques, a −22.
- **pantalla**: continua y baja, 19–26 dB (AS), con huecos en los cambios de bloque.
- **explicador**: solo en el gancho, 7–10 dB bajo la voz (AT, MP); el cuerpo, seco.

Sin música también vale (CB, ARN) si el creador lo prefiere.

## 8. Método: el guion gráfico

Antes del `plan.py`, con el EDL ya cerrado, se escribe `out/<slug>/guion_grafico.md`: **una línea por frase** de la
transcripción del montaje, con qué pieza le toca (o «presentador»).
1. **Qué pide cada frase**:
   - una cifra → `cifra`;
   - una enumeración → `lista`, o `capitulo` si estructura el vídeo;
   - una web, app o herramienta que se nombra → `captura` con zoom a lo que se dice (la captura se hace o se pide al creador);
   - un concepto clave → `rotulo` o `palabras`;
   - un proceso → `diagrama`;
   - dos opciones → `comparacion`;
   - un veredicto → `sello` o `slam`;
   - algo que se ve mejor que se explica → `clip`.

   Nada inventado: cada pieza dice lo que dice la voz.
2. **Densidad por preajuste** (§ 1). En el gancho, el doble; en el cuerpo, se deja respirar al presentador.
3. **Bloques**: las piezas que necesitan la pantalla entera o un panel (captura, lista larga, diagrama, comparación) van
   dentro de un `BLOQUE`. Las cortas (rótulo, palabras, cifra, píldora) van sobre el presentador.
4. **Una pieza a la vez** en cada zona. Lo que se va antes de que entre lo siguiente sale con blur-fade; dentro de un
   bloque, las piezas se suceden en la misma zona o se reparten (`zona` a mano).
5. Se enseña el guion gráfico a quien edita si es el primer vídeo motion del creador.

**Comprobar antes de renderizar** (además de lo de siempre):
- `ver.py` en cada bloque: el fotograma en que entra, el del medio y el de la vuelta. Que nada tape la cara cuando la pieza
  va sobre el presentador, que la tarjeta del presentador enseñe la cara y que todo se lea.
- `remotion still` de cada tipo nuevo, sobre gris y sobre blanco, a tamaño real (banco de pruebas de SKILL.md).
- Los sonidos, en `trabajo/fx.wav`: cada uno en su fotograma.

## 9. Qué NO se hereda de la base dinámica

- Rótulos con flecha (`TRK`), golpes amarillos (`GOLPES`), datos junto a la cara (`DATOS`) y subtítulos (`SUBS`): aquí
  se usan las piezas de § 5. `palabras` las sustituye: no hay subtítulos completos, solo las frases que lo merecen.
- Los ×1,45–1,65 de vlog (`motion.py` baja los cortes de escala a ×1,2–1,3) y los pops en cada texto (aquí son mudos).
- Mapas de satélite, botones de juego, destellos: solo si el vídeo lo pide.
- Packaging: títulos, miniaturas y descripción, como en la base (los estilos no tocan el paquete de YouTube).

## 10. Por decidir con el primer vídeo

- **3D**: qué camino queda (§ 5).
- **Presentador recortado delante del gráfico** (tipo 22, VQ 10,8 %): hay matte con `detras.py` (rembg), sin probar en
  este estilo.
- **Licencias de sonido**: 9 de los sonidos de serie no tienen una licencia clara. Hay sustitutos CC0 en Openverse y
  `earshot` como verificador (`../_herramientas/repos_sonido.md`). Se cambian solo con el OK de Lucas.
- Cuánto aguanta el presentador solo en el cuerpo, en el preajuste `camara`, con los brutos de cada creador.
