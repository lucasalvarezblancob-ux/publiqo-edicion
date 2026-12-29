# Decisiones del punto 4 del informe (2026-12-28)

Lucas, 2026-12-28: «En cuanto a las preguntas del informe, haz lo que creas conveniente. Lo único en la 9 que me pregunta si falta material mío, ¿qué haces? Pues usa recursos, no repitas escenas, a no ser que
realmente valga la pena repetir esa escena en concreto.»

La 9 la decide él. Las otras nueve las ha decidido Claude con su permiso: en el texto van como «decidido por Claude con permiso de Lucas, 2026-12-28», nunca como frase suya.
«Código» dice quién lo aplica: lo toca Windows; el Mac solo escribe los `.md`.

| N.º | Pregunta | Decisión | Dónde se escribe | Código |
|---|---|---|---|---|
| 1 | Música a su distancia de la voz (G017) | **Se queda.** Sigue sin oírla nadie: decirlo al entregar el primer vídeo de cada estilo | G017: quitar «falta que lo oiga» y poner la decisión; añadir que deshacerlo en vlog y reto pide además `BASE` −22 y −19 | hecho |
| 2 | Saltos dentro de la toma sin cambiar de tamaño | **No se cambia.** Manda «falta algo de juego con zooms y cortes». Quien lo quiera, `ESCALAS = [1.0]` en su `plan.py` | `vlog.md`, Decisión 5: una línea con la opción | ya se puede |
| 3 | Callar la música en la idea difícil (motion) | **Sí, una vez por vídeo**: 2–6 s, en la frase más difícil o más importante, aunque haya gráfico. No en un dato cualquiera | `motion.md` § 7 | `VENTANAS`, ya se puede |
| 4 | Aparte en blanco y negro | **Como está en el borrador**: se propone al creador la primera vez, enseñándoselo en el vídeo; con su sí, dos o tres por vídeo | quitar «falta la respuesta de Lucas» | `APARTES`, hecho |
| 5 | La frase del principio que vuelve al cumplirse | **Sí, como mucho dos por vídeo**, y solo si al volver significa otra cosa. Siempre más cerca o en gris, 0,7–2,3 s, para que se note que es un recuerdo. Con su motivo al lado en `REPETIR_OK` | `preferencias.md`, junto a «Ningún trozo de bruto sale dos veces», como su excepción | `REPETIR_OK`, ya se puede |
| 6 | Cuando alguien le habla al editor | **Se avisa y decide el creador.** De serie se sigue cortando | `preferencias.md`, en «No es recuperable… instrucciones al cámara o al editor»: `descartes.py` las marca `AL EDITOR`; si se puede cumplir o contestar en pantalla, se le propone | `descartes.py`, lo hace Windows |
| 7 | La cara más quieta en motion | **A la mitad**: `CREEP` de 0,012 a 0,006. Para volver: `CREEP = 0.012` en `ajustes.py` o `plan.py` | `motion.md`, donde diga 1,2 %/s | `motion.py`, lo hace Windows |
| 8 | Documental, A o B | **B** (las reglas nuevas) | `documental.md`, «Estado» y «Por decidir» | — |
| 8a | Los segundos sin voz | **Sí**: un tramo por bloque como mucho, de 4 a 7 s, con su sonido y con algo que pase dentro. Si no pasa nada, 2 s | `documental.md` § 1 o § 9 | pieza `V(…)` |
| 8b | Voces de otra gente | **Sí, si vienen en el material del creador y dicen algo que cuenta la historia.** Nunca de un clip de banco. Persona reconocible en primer plano: se avisa al entregar | `documental.md` § 8 | — |
| 8c | Los números | **Blancos, pequeños, sin contorno negro y quietos**: solo una sombra suave. Ni contador ni color de acento | `documental.md` § 11 | `GOLPES` con `"limpio"`, lo hace Windows |
| 9 | Si falta material del creador | **Recursos, no repetir** (abajo) | `preferencias.md`, «Planos de recurso»; `documental.md` § 2 | `REPETIDO` y `MISMO CLIP`, ya paran |
| 10 | Los cuatro fallos de la casa de creadores | **Se arreglan** en una v3 con otro nombre; la v2 no se toca | nada | Windows |

## 9. Falta material: texto propuesto

Para `base/preferencias.md`, en «Planos de recurso (sobre la voz)», y una línea que remita a ella en `documental.md` § 2 («Cada clip, una sola vez»):

> - 2026-12-28 — **Si falta material suyo, se usan recursos; las escenas no se repiten.** Por este orden: otra imagen de sus brutos que no haya salido, su archivo (`personal/<creador>/recursos/`), los bancos en los que
>   tenga la sesión iniciada y los gratis (`base/recursos.md`). Lo de banco enseña lo que se nombra y no se hace pasar por algo que le ocurrió a él.
>   Una escena se repite **solo si vale la pena esa en concreto**: porque al volver significa otra cosa (el cierre en círculo, la promesa que se cumple), nunca por falta de material. Va con su motivo en
>   `REPETIR_OK` (o `REPETIR_CLIP_OK`) y se dice al entregar. Por qué: Lucas, «usa recursos, no repitas escenas, a no ser que realmente valga la pena repetir esa escena en concreto».

Choca con dos frases que hay que ajustar:
- `documental.md` § 1, punto 5: «Si no lo hay, el mismo clip vale». Pasa a: «Si no lo hay, el mismo clip vale solo si al volver significa otra cosa».
- `documental.md` § 2, «Solo se repite si de verdad no hay más, buscado en todas las fuentes». Que falte material ya no es motivo: antes se busca otro recurso, y si no aparece se queda quien habla a cámara.

En material propio, lo que no se repite es **la escena**, no el archivo: un bruto largo con tres sitios distintos da para tres planos. `MISMO CLIP` se para igual; va en `REPETIR_CLIP_OK` con el motivo «otra escena».

## Lo que NO se ha decidido
Todo lo demás de `PROPUESTAS.md` sigue como propuesta. No se escribe como regla.
