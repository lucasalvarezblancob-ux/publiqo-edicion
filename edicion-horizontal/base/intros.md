# Intros: gancho, ráfaga y título — ESTÁNDAR

> Estándar de `edicion-horizontal` (sustituye al `ganchos.md` de reels). Sale de lo medido en las referencias
> (`base/refs/dinamicos/CONTEXTO.md`) y de las correcciones de Lucas. Tus reglas de `personal/<creador>/preferencias.md` mandan.

En YouTube el primer medio minuto decide si se quedan. Un vídeo horizontal no abre con un texto escrito encima (eso es
el reel): abre **enseñando lo mejor del propio vídeo**.

## Dos tipos de intro (Lucas, 2026-11-24; se miden en el estudio de estilos)
Valen para cualquier estilo. Se elige por el vídeo, no por el estilo: ¿hay una premisa que explicar?
- **Corta** (Alessio Pierucci): 30–55 s sin explicar nada. Ráfaga de planos de 2–5 f → nombre partido a los lados del
  creador → tráiler sin voz cortado a la música → lema → al lío. Cuando el vídeo se entiende solo.
- **Explicativa** (Nil OGT): el creador cuenta qué va a hacer y por qué, apoyado en animaciones que ilustran cada frase.
  Cuando hay una premisa, un reto con reglas o un sitio que hay que situar.
**Qué clips van en una ráfaga o un tráiler** (Lucas, 2026-11-24): los más llamativos, los más bonitos o los que
enseñan qué va a pasar en el vídeo, elegidos para dar **curiosidad y ganas de verlo**. Nunca planos de relleno ni
de transición (caminar, coche, pasillo). Cada clip tiene que responder a «¿por qué querría alguien ver esto?»: un
momento de acción o de reacción, un sitio espectacular, una promesa (algo que se ve empezar y no acabar).
**Kit de intros** (`estudio/src/comun/Intro.tsx`; se piden en el `plan.py` del vídeo, ver la cabecera de
`paso3_plan.py`): `PARTIDAS` (etiqueta partida «izq | der», 2.ª palabra a +11 f), `MAQUINA` (lema a máquina, 1 letra/f,
sobre negro), `CONTADORES` (cifra que sube con frenada en ~28 f), `CARTELAS_DIA` (destello → negro con el texto al 4 %
del alto, `CARTELA_DIA_ALTO` → destello) y `OSCURECER` (fondo al 50 % bajo un rótulo). **Texto por detrás de la
persona**: `DETRAS = [(ancla, segundos)]` en el `plan.py` + `detras.py` (recorta a la persona desde el bruto y
`paso4_render.py` la pone encima de los gráficos con el zoom de su plano; mirar `detras.py hoja`). Al lado de la persona
(de serie) o centrado detrás de la cabeza (`{"detras": "centro"}` en el golpe): el título dentro del gancho es su sitio
natural. **Cuándo sí, cuánto y cuándo no**: `preferencias.md` → Marca y estilo (desde 2026-12-14 se propone por
iniciativa propia, 1–3 por vídeo). Un vídeo que no los lleva sale exactamente igual. Pendiente: estrobo desde el EDL,
cortes del tráiler pegados al acento, foto que encoge a tarjeta, zoom animado a cámara y comprobador de sincronía (cada
ilustración en su palabra).
Los números y la receta de cada una salen de las fichas (`refs/dinamicos/alessio-pierucci/`, `refs/dinamicos/nil-ogt/`)
y se escriben aquí cuando acabe el estudio. Mientras, la estructura de serie de abajo sigue siendo la de siempre.

## Estructura de serie (la que lleva `ramon`)

| Bloque | Duración | Qué es | Marca en el EDL |
|---|---|---|---|
| 1. Gancho / tráiler | 15–27 s | Lo mejor del vídeo, antes de cualquier saludo | `X("trailer")` |
| 2. Ráfaga | 2–4 s | 3–5 planos de 0,5–0,8 s, sin voz, con la música arriba | `X("rafaga")` |
| 3. Título | 2,5–4 s | Título grande sobre un plano potente, con golpe de sonido | `X("titulo")` |
| 4. Arranque | — | Saludo corto o directamente la primera sección | `X("cuerpo")` |

Reglas:
- **Se habla desde el fotograma 0.** Nada de logo, cabecera ni «hola, ¿qué tal?» antes del gancho.
- **El gancho se monta con frases y planos del propio vídeo** (no se inventa ni se graba aparte salvo que el creador lo
  traiga). Dos maneras, según el bruto:
  - *Recap con voz* (tipo Rubén Holgado): 12–22 planos de 0,35–1,5 s, **un plano por idea o por verbo**, sobre la frase
    del creador troceada o sobre su voz en off. Guion: qué es esto → por qué importa (peligro, dinero, rareza, reto) →
    promesa de lo que se va a ver.
  - *Tráiler en directo* (tipo Paul Cuffaro): 4–6 momentos con su sonido original, 2,2–2,5 s por plano; la música se
    apaga de 1 a 5 veces para dejar una frase limpia y vuelve en un corte; el último plano suele ser el más largo y deja
    la sorpresa sin enseñar.
- 2026-11-17 — **Tráiler-resumen: planos cortos, llamativos y un animal (o momento) distinto en cada uno.** Una frase
  general («tenemos más de 100 animales repartidos por todo el territorio») no lleva UN plano de 6 s: lleva 2–3 planos de
  1,5–2 s de lo más espectacular (en un canal de animales: el lagarto caimán, los uromastyx, las ranas), con
  `BROLL` en lista. Y nada sale dos veces en el tráiler: si un animal sale cuando se le nombra, no sale también antes,
  ni en el resumen ni en la ráfaga. Se comprueba con `trabajo/trailer.jpg` (`hoja_recursos.py`: un fotograma de cada
  plano del tráiler, en orden); `paso3_plan.py` avisa de los recursos del tráiler de más de 2,6 s. Por qué: Lucas,
  alimentacion v1, «el primer clip se ve muy largo… si la intro es un recap, los clips tienen que ser llamativos para la
  retención» y «se repite el clip de la terrapene en la intro: está bien cuando la menciona, pero el de antes lo
  aprovecharía y pondría otro animal». **Causa:** criterio y herramienta: cada recurso se eligió por si encajaba con su
  frase, sin mirar el tráiler entero (la terrapene salía 7 s antes de nombrarla; Cherry, las ranas y la sulcata salían
  en el resumen y otra vez en la ráfaga), y un `BROLL` con duración `None` tapaba la frase entera con un solo plano.
- **No destripes el clímax**: se enseña que pasa algo, no cómo acaba.
- **Cada frase del gancho va con su imagen**: si dice «tortugas», se ven tortugas desde el primer fotograma (misma regla
  que los planos de recurso). Las frases del gancho se sacan de la transcripción con `T(...)` y los planos de `BROLL`.
- **Música** desde el segundo 0 en el gancho, más alta que en el resto (ventana `trailer`→`cuerpo` del paso 6).
- **Título**: 2–5 palabras, en la fuente ancha de marca, el dato o la palabra clave en el acento. Entra de golpe (pop) y
  sale por corte. Es el título del vídeo o una versión corta; **en el idioma del vídeo**.
- **Suscripción**: no se pide en la intro. El botón animado sale cuando el creador lo dice (`BOTONES` en `plan.py`: el animado de la skill, abajo en el centro),
  normalmente tras el primer momento bueno o en el cierre.
- Si el bruto no da para tráiler (un solo plano a cámara), abre con la frase más fuerte del vídeo en punch-in y pasa al
  título: mejor 8 s buenos que 25 s de relleno.

## Capítulos
Cada sección abre con su rótulo (`S("TÍTULO", …)` en el EDL → título y subtítulo, ~3 s, con zoom-out de entrada y
música ~10–14 s). **Sin contador «1/7» ni casillas de progreso** (Lucas, 2026-11-24: «eso no me gusta»); solo vuelve si
un creador lo pide, con `CONTADOR_CAPITULOS = True` en su `ajustes.py`. Las
series numeradas DENTRO del vídeo (sospechosos, pasos, top 5) llevan su número siempre. Los tiempos de los capítulos de la descripción salen de esas mismas marcas (`base/descripciones.md`).

## Cierre
Despedida corta (≤ 20 s), sin resumen largo. Si lo que queda abierto sirve de gancho al siguiente vídeo, dilo ahí.
Tomas falsas solo si son buenas de verdad: graciosas o con algo que pasa (un susto, el perro, una caída). Equivocarse
leyendo o repetir una frase no lo es. Ante la duda, fuera, y se dice al entregar en «lo que se ha quedado fuera».
Pantalla final de 8–15 s con un único CTA solo si el creador la pide (YouTube pone sus tarjetas encima: deja libre la
mitad derecha o las zonas que te diga).

## Antes de dar la intro por buena
- `ver.py` en 6–8 frames de la intro: cada texto aparece cuando se dice, nada tapa la cara.
- `hoja_recursos.py`: todos los planos del gancho enseñan su sujeto.
- Enséñale al creador la intro sola (render de los tramos 0–1) antes de renderizar el vídeo entero si es su primer edit.
