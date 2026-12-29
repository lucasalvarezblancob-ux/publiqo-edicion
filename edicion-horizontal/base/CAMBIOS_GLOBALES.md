# Cambios globales de la base (con rollback por creador)

Cada cambio de la base que **cambia cómo salen los vídeos de todos** (números del motor o reglas de estilo) lleva un id
y lo que había antes, para que un creador pueda **deshacer solo ese cambio** sin quedarse sin el resto:

    PY herramientas/montaje/deshacer_cambio.py <creador> G00x        (desde la raíz de la carpeta de edición)

- Si es un número del motor, escribe el valor antiguo en `personal/<creador>/ajustes.py` (lo del creador manda).
- Si es una regla de texto, la escribe en su `preferencias.md` como «Gxxx no aplica para este creador: <regla antigua>».
- `--volver` quita el rollback (el creador vuelve a tener el cambio).
- Cuando un creador diga «desde la actualización no me gusta X», se busca aquí y se deshace solo eso.

Los cambios que no tocan el resultado (herramientas nuevas, encargos, documentación, arreglos de fallos) no van aquí.
Formato: un bloque por cambio con su JSON (lo lee `deshacer_cambio.py`).

## G001 — Capítulos sin contador «1/7» ni casillas (2026-11-24)
Lucas: «eso no me gusta». El rótulo de capítulo queda en título + subtítulo.
```json
{"id": "G001", "fecha": "2026-11-24", "tipo": "ajuste", "nombre": "CONTADOR_CAPITULOS", "antes": true, "ahora": false,
 "regla_antes": "El rótulo de capítulo lleva número/total («1/7») y casillas de progreso."}
```

## G002 — Las escalas vuelven a ×1,0 entre saltos (2026-11-24)
Estudio de estilos: 13 de 13 referencias con saltos de escala vuelven a ×1,0 entre cada uno. Nunca dos escalas distintas
seguidas en la misma toma (antes la base encadenaba ×1,45 → ×1,15 y ×1,35 → ×1,12 → ×1,5). Un plano de la rotación justo
antes de un golpe o detalle del plan también queda a ×1,0.
```json
{"id": "G002", "fecha": "2026-11-24", "tipo": "ajuste", "nombre": "ESCALAS",
 "ajustes": {"ESCALAS": [1.0, 1.3, 1.0, 1.45, 1.15, 1.0, 1.35, 1.12, 1.5, 1.0, 1.25], "ESCALAS_VUELTA": false},
 "regla_antes": "Escalas encadenadas sin volver a ×1,0 (1,45 → 1,15; 1,35 → 1,12 → 1,5)."}
```

## G003 — Suena la consecuencia, no la entrada; el dinero suena siempre (2026-11-24)
Estudio de estilos: zooms y punch mudos en 9 de 9 vlogs; cifras y etiquetas mudas en 5 de 7 retos; el dinero suena en
7 de 7 que rotulan precios. Etiquetas (`trk`), cifras (`dato`) y golpes de zoom (`golpe`) entran mudos; el efecto va
con `"snd"` en el instante del cambio (casilla, logro, plaza). Un texto con €, $, «euros», «dólares», «pesos»… suena
(`dinero`: caja registradora corta; la larga, con `"snd"`, para un total). Alimentación: de 29 efectos (1,3/min) a 11 (0,5/min); las referencias, 0,16–2,1/min (mediana 0,5).
```json
{"id": "G003", "fecha": "2026-11-24", "tipo": "ajuste", "nombre": "SFX",
 "antes": {"trk": ["pop", 0.25], "dato": ["pop", 0.2], "golpe": ["whoosh-short", 0.16], "dinero": null},
 "regla_antes": "Cada etiqueta, cifra y golpe de zoom suena al entrar (pop / whoosh)."}
```

## G004 — Los rótulos de situación y estado pueden cruzar cortes (2026-11-24)
Estudio de estilos: 6 de 15 vlogs y 4 de 7 retos dejan la etiqueta de sitio/hora, la tarjeta de datos, el marcador o la
barra de viaje sobre varios cortes si no se mueve. `timing_textos.py` ya no avisa «COLA» en esos tipos
(`TIPOS_CRUZAN_CORTES`: dato, partida, contador, marcador, barra, mapa). Los de énfasis (golpe, frases) siguen saliendo
con el corte.
```json
{"id": "G004", "fecha": "2026-11-24", "tipo": "ajuste", "nombre": "TIPOS_CRUZAN_CORTES", "antes": ["dato"],
 "regla_antes": "Todo texto sale con el corte (timing_textos.py avisa de cualquier texto que cruce un corte)."}
```

## G005 — Música que corta en seco y silencio como remate (2026-11-24)
Estudio de estilos: la música se quita en seco 0,7–6 s antes del remate y vuelve de golpe en el corte siguiente (8 de 15
vlogs, 7 de 7 retos); entra de golpe en un corte en 12 de 15. Son **opciones del plan** (`HUECOS_MUSICA`, ventana con
`{"seco": True}` en `paso6_musica.py`): un vídeo que no las pide suena igual que antes, así que no hay nada que deshacer.
Se apunta para que se sepa de dónde sale.
```json
{"id": "G005", "fecha": "2026-11-24", "tipo": "regla", "nombre": "HUECOS_MUSICA",
 "regla_antes": "La música siempre funde al entrar (0,48 s) y al salir (3 s); no hay silencio de remate."}
```

## G006 — Reglas de criterio del estudio de estilos (2026-11-24)
En `CONTEXTO.md` § «Reglas del estudio de estilos (G006)»: material fuera de su sitio marcado; una plantilla por función;
el destello corto y la mano que tapa el objetivo no cuentan como transición; elipsis con una cifra (sin «X horas
después»); quitar la música 30–45 s antes del clímax con la voz encima; la promesa vuelve en el desenlace con el mismo
gráfico; texto en el fotograma de su palabra (±3 f).
```json
{"id": "G006", "fecha": "2026-11-24", "tipo": "regla", "nombre": "REGLAS_ESTUDIO",
 "regla_antes": "Sin estas reglas: transiciones construidas ≤ 5 contando destellos y manos; sin regla de material fuera de sitio, plantillas, elipsis, clímax ni promesa."}
```

## G007 — Contorno liso de los textos y letras que no se tocan (2026-11-24)
Banco de pruebas, revisión del acabado a tamaño real: el borde negro eran 12 copias de la letra en círculo, con esquinas en
escalera y una raya gris en los huecos de la E y la R (la sombra se colaba entre el borde y el relleno). Ahora es un trazo
real por debajo del relleno y una sola sombra. Las palabras-golpe llevan un espaciado de 2 veces lo que el contorno sale por
fuera: antes los contornos de E-S-O se fundían en una mancha.
```json
{"id": "G007", "fecha": "2026-11-24", "tipo": "ajuste", "nombre": "CONTORNO", "antes": "sombras",
 "regla_antes": "Borde negro hecho con 12 sombras en círculo (borde()), sin espaciado extra en las palabras-golpe."}
```

## G008 — Letra de serie: la de Nil Ojeda (Inter Tight) (2026-11-24)
Lucas: «la fuente predefinida en general, ¿podría ser la que usa Nil Ojeda tal cual?». Nil usa SF Pro Display (Bold y
Semibold), que solo se puede usar en plataformas de Apple; Inter Tight es la equivalente libre (mismas proporciones, R de pata
recta). Títulos, golpes y textos pasan a Inter Tight si el creador no tiene "fuentes" en su marca.json (las suyas mandan).
Antes: Unbounded (títulos) y Lexend (textos).
```json
{"id": "G008", "fecha": "2026-11-24", "tipo": "ajuste", "nombre": "FUENTES_BASE", "antes": null,
 "regla_antes": "Letra de serie Unbounded 900 (títulos, golpes, cifras) y Lexend (textos)."}
```

## G009 — Brutos en LOG revelados con su LUT de serie; look creativo opcional (2026-11-26)
Lucas: «tienes que detectar si los brutos están grabados en logarítmico para ponerles un LUT de color» y «lo del LUT tiene
que ser algo global». Cada bruto en Log (D-Log M, Apple Log, S-Log3…) se revela con el LUT oficial de su perfil
(`herramientas/luts/`), sin preguntar; el look creativo es opcional (ventana de arranque, por defecto ninguno).
Antes: el bruto se montaba tal cual aunque fuera Log (salía gris). Deshacer: `LUT_LOG = False` en su `ajustes.py`.
```json
{"id": "G009", "fecha": "2026-11-26", "tipo": "ajuste", "nombre": "LUT_LOG", "antes": false, "ahora": true,
 "regla_antes": "Los brutos en Log se montaban tal cual, sin LUT (se veían grises)."}
```

## G010 — Miniaturas: todas desde cero, solo con la cara (2026-11-27)
Lucas: «quiero que todas las miniaturas sean como las que me has generado desde cero, solo con una foto de la cara… que
mantengas la cara y sepas lo que quieres mostrar en la miniatura y lo resaltes muchísimo». Hechas sobre el fotograma, la IA
conservaba el fondo real con su desorden, la luz plana y la cara pequeña y de lado: salían menos limpias. Ahora la única
referencia es un retrato del creador de frente (y su recorte); la escena se genera nueva, como una postal, con lo que dice
el título enorme junto a la cara. Se sigue prometiendo solo lo que el vídeo cumple. Molde en `titulos-miniaturas.md` § 6.
```json
{"id": "G010", "fecha": "2026-11-27", "tipo": "regla", "nombre": "MINIATURAS_DESDE_CERO",
 "regla_antes": "Las miniaturas parten de un fotograma real del vídeo (A.jpg, A2.jpg) y la IA lo rehace exagerando lo que hay, con aspecto de foto de móvil, luz natural y fondo desenfocado si no es el contenido; el molde de postal desde cero solo cuando el creador lo prefiere (titulos-miniaturas.md, regla 24 antigua)."}
```

## G011 — Voz con ruido de fondo: se detecta y, si tiene Adobe, se limpia (2026-12-04)
Lucas: «si se detecta mucho ruido de fondo, se puede pasar el audio por Adobe para reducir el ruido de fondo; esto en todos
los estilos, si se detecta ruido de fondo y si la persona tiene Adobe Pro». `paso2_voz.py` mide el ruido de cada bruto
hablado (`voz_limpia.py`) y avisa (`AVISO RUIDO`); con Adobe en su Chrome y el sí de quien edita, las frases usadas de los
brutos con ruido pasan por Adobe Enhance Speech y el montaje usa esa voz (preferencias → Audio).
Antes: nunca se medía el ruido ni se limpiaba la voz (solo paso alto suave, y subtítulos donde se oye mal).
Deshacer: `VOZ_LIMPIA = False` en su `ajustes.py` (ni aviso ni voz limpia).
```json
{"id": "G011", "fecha": "2026-12-04", "tipo": "ajuste", "nombre": "VOZ_LIMPIA", "antes": false, "ahora": true,
 "regla_antes": "No se medía el ruido de fondo ni se limpiaba la voz: el audio del bruto tal cual (paso alto suave y ganancia)."}
```

## G012 — Texto por detrás de la persona, por iniciativa propia (2026-12-14)
Lucas: «podríamos añadir a la skill de edición horizontal lo del texto por detrás de la persona cuando lo crea conveniente».
`DETRAS` deja de ser solo una pieza del kit de intros que se pone si el vídeo la pide: quien edita la propone cuando el
plano lo pide (título en el gancho, dato fuerte; 1–3 por vídeo; preferencias → Marca y estilo). Además del texto al lado de
la persona, ahora cabe centrado detrás de la cabeza (`{"detras": "centro"}`), y la persona se recorta con un modelo de
borde más limpio (`DETRAS_MODELO`; el de antes: `DETRAS_MODELO = "u2net_human_seg"` en `ajustes.py`).
```json
{"id": "G012", "fecha": "2026-12-14", "tipo": "regla", "nombre": "DETRAS_INICIATIVA",
 "regla_antes": "El texto por detrás de la persona (DETRAS) solo se pone si el creador o el guion lo piden, nunca por iniciativa de quien edita."}
```

## G013 — Cortes de escala también en las piezas V donde se habla (2026-12-24)
Segunda pasada: en la charla de grupo y el diálogo suelto las referencias también cortan de escala (`plex-gane` 2:08,
`plex-coche` 6:13, `jjw-diamond` 7:42, `elxokas`; 3 canales). La skill dejaba las piezas V enteras a ×1,0 aunque alguien
hablara a cámara. Ahora entran en el juego de escala las V con más de 1,2 s de habla por pieza; la acción sin charla se
queda a ×1,0. En motion va a 0 (`motion.py`): no le afecta. Deshacer: `V_CHARLA = 0`.
```json
{"id": "G013", "fecha": "2026-12-24", "tipo": "ajuste", "nombre": "V_CHARLA", "antes": 0, "ahora": 1.2,
 "regla_antes": "Las piezas V (acción y charla sin texto) no llevaban cortes de escala: se quedaban a ×1,0 de principio a fin, aunque alguien hablara a cámara."}
```

## G014 — Letra mínima en los textos secundarios (2026-12-24)
Segunda pasada: en 8 canales la letra pequeña va al 2,8–5 % del alto; la nuestra salía al 1,5–2 % y en el móvil no se leía.
Las líneas de arriba y de abajo del título, el subtítulo de sección y la frase pequeña de un dato o de un rótulo con flecha
no bajan de 0,055 del alto de cuerpo (≈ 4 % de letra a la vista). Deshacer: `TEXTO_MIN = 0`.
```json
{"id": "G014", "fecha": "2026-12-24", "tipo": "ajuste", "nombre": "TEXTO_MIN", "antes": 0, "ahora": 0.055,
 "regla_antes": "Los textos secundarios (líneas del título, subtítulo de sección, frase pequeña de un dato o de un rótulo) salían en proporción al texto grande, sin mínimo: al 1,5–2 % del alto."}
```

## G015 — La X de «eliminado» sigue la cara (2026-12-24)
Lucas, 2026-11-24: «trackea el cuerpo». La X entraba descolocada y tardaba casi 2 s en llegar a su sitio si la persona se
movía. Ahora busca la cara en cada fotograma; si la ve en menos del 60 %, vuelve al método de antes. Deshacer:
`ELIMINADO_CARA = False`.
```json
{"id": "G015", "fecha": "2026-12-24", "tipo": "ajuste", "nombre": "ELIMINADO_CARA", "antes": false, "ahora": true,
 "regla_antes": "La X de «eliminado» partía de la posición mediana de la cara en el plano y seguía la imagen desde ahí: si la persona se movía, entraba descolocada y tardaba en llegar a su sitio."}
```

## G016 — Cartela de cambio de día legible (2026-12-25)
Segunda pasada: 5 de 5 referencias con cartela de día la llevan al 3,6–4,1 % del alto sobre negro, o más grande sobre
imagen. La nuestra (`CARTELAS_DIA`) salía al 2,2 %. Un `{"alto": 0.03}` puesto en el plan manda sobre el ajuste. Deshacer:
`CARTELA_DIA_ALTO = 0.022`.
```json
{"id": "G016", "fecha": "2026-12-25", "tipo": "ajuste", "nombre": "CARTELA_DIA_ALTO", "antes": 0.022, "ahora": 0.04,
 "regla_antes": "El texto de la cartela de cambio de día (CARTELAS_DIA) iba al 2,2 % del alto del cuadro."}
```

## G017 — La música se pone sola a la distancia de la voz que pide el estilo (2026-12-26)
Lucas pide una distancia («~10 dB bajo la voz» en retos, 14–17 en general) y un número fijo solo la da con una voz: con el
nivel de serie quedaba a 13 dB con una y a 21 con otra. `paso6_musica.py` mide la música bajo lo que se cuenta y, si cae
fuera de `MUSICA_OBJETIVO`, corrige los niveles. Un `BASE` puesto a mano manda: ahí solo avisa. Se queda
(decidido por Claude con permiso de Lucas, 2026-12-28). Está medido, no escuchado: se dice al entregar el primer vídeo de
cada estilo, para que se oiga. Deshacer: `MUSICA_AJUSTA = False`; en vlog y reto, para volver del todo, además
`NIVELES = {"BASE": -22.0}` (vlog) o `{"BASE": -19.0, "SINVOZ": -10.0, "SECCION": -6.0}` (reto) en el `plan.py` de ese vídeo,
no en `ajustes.py`: ahí valdría para todos los estilos.
```json
{"id": "G017", "fecha": "2026-12-26", "tipo": "ajuste", "nombre": "MUSICA_AJUSTA", "antes": false, "ahora": true,
 "regla_antes": "La música iba a unos dB fijos (MUSICA_NIVELES), los mismos para todas las voces; a cuántos dB de la voz quedaba dependía de lo fuerte que hablase cada uno."}
```

## G018 — El recurso entra un poco antes de la palabra que nombra la cosa (2026-12-26)
Segunda pasada: la cosa se ve antes de nombrarla en 8 vlogs, 11 dinámicos, 5 retos y los 13 documentales; el remate, la prueba
y el chiste, después. `paso3_plan.py` adelanta cada recurso hasta 0,45 s sin salirse de su frase y dice cuántos ha movido;
`{"adelanto": 0}` al final de un recurso lo deja en su palabra. Deshacer: `RECURSO_ANTES = 0`.
```json
{"id": "G018", "fecha": "2026-12-26", "tipo": "ajuste", "nombre": "RECURSO_ANTES", "antes": 0, "ahora": 0.45,
 "regla_antes": "El recurso entraba justo en la palabra que nombra la cosa, aunque cayera a mitad de frase."}
```

## G019 — El título se va justo en el corte (2026-12-26)
La regla ya lo decía («sale por corte») y el código no lo cumplía: se iba 2 fotogramas antes y el plano de debajo daba un
destello sin oscurecer (visto en `casa-creadores` v2, 0:25). Deshacer: `TITULO_AL_CORTE = False`.
```json
{"id": "G019", "fecha": "2026-12-26", "tipo": "ajuste", "nombre": "TITULO_AL_CORTE", "antes": false, "ahora": true,
 "regla_antes": "El título se iba 2 fotogramas antes de su final y podía acabar un poco antes del corte: el plano de debajo daba un destello sin oscurecer."}
```
