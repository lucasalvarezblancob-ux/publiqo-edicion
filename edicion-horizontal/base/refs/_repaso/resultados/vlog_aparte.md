# aparte — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Si no se pide, ningún vídeo cambia. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Después de algo gracioso, el vídeo ya puede quedarse uno o dos segundos en blanco y negro, con un golpe y sin música, y volver de golpe; tu voz no se toca.
Mira `antes_1_fatal.mp4` y `despues_1_fatal.mp4` (10 s, con sonido): te ríes a cámara tras decir «Fatal, eh» y el color vuelve con el partido.

## Qué se ha cambiado y dónde
En `plantilla/herramientas/montaje/` (9 archivos):
- `paso3_plan.py`: `APARTES = [(ancla, segundos, {"look": "bn" | "apagado", "snd": [archivo, ganancia]})]`; el tercer elemento es opcional.
  - Si empieza o acaba cerca de un corte, se pega a él: a menos de 0,32 s al empezar y de 0,48 s al acabar.
  - No lo pone, y lo dice, si dura menos de 0,5 s, cae en un tramo tranquilo o en un fail, o pisa otro aparte. Avisa si hay más de 3.
- `dinamica.py`: `color()`, el único sitio donde se quita el color. Lo usan `paso4_render.py`, `ver.py`, `hoja_textos.py` y `hoja_seguimiento.py`.
- `paso5_audio.py`: el golpe, en el primer fotograma sin color. Se apaga con el aparte.
- `paso6_musica.py`: la música se calla y vuelve en seco. Avisa si tras el aparte le quedan menos de 3 s.
- `plantilla_video/plan.py`: dos líneas que lo explican.

**Distinto de lo que pedía la mejora:**
- **No se parte el plano.** Partido, el reparto de escalas de después cambiaría y un vaivén se repetiría. El color se quita solo en esos fotogramas y el plano sigue igual.
- **Otro golpe.** `impact-bass-2` a 0,25 es un zumbido de 2,6 s que tarda 10 fotogramas en llegar y suena más que la voz. Va `impact-bass-1` a 0,1.
- **El golpe viene puesto**; `"snd": None` lo quita.
- **De paso**: en un fail con texto por detrás de la persona (`DETRAS`), la persona seguía en color. Ya no.

El texto de la regla está en `para_redactar/vlog_aparte.md`.

## Los cuatro filtros

**1. Respaldo: sí, 5 refs de 3 canales.** Cuatro las he medido otra vez en el vídeo original:

| Ref | Minuto | Color que queda | Dura |
|---|---|---|---|
| `wB0DI4y5iv0` | 4:16,80 · 4:50,80 | 43 % · 18 % | 1,8 · 1,7 s |
| `Jqn0KR3i-Ko` | 10:07,74 · 13:45,77 · 27:26,24 | 21 % · 23 % · 14 % | 1,8 · 2,7 · 2,0 s |
| `U55U4bwly0M` | 7:23,43 | 16 % | 0,7 s |
| `7qGh-XHnuwI` | 8:48,11 | 0 % | 2,2 s |

- El color se va en un solo fotograma. El golpe queda de 4 a 14 dB por debajo de la voz (9 medidos).
- La quinta, `1nMiJwTiXcg` 6:07,80, consta en su ficha, pero mi medida no la confirma. Sin ella son 4 refs de 2 canales: pasa igual.
- Que la música calla sale de las fichas; en la mezcla no la pude separar.

**2. Sale mejor: sí**, con sus brutos de `casa-creadores`, visto a 1080p y en fotogramas seguidos:

| | Minuto | Qué se ve |
|---|---|---|
| 1. «Fatal, eh» | 8:52,8–8:54,3 | **La buena.** Antes la risa pasaba de largo; ahora es el remate, y el color vuelve con el partido |
| 2. «Me está picando un huevo» | 3:44,5–3:45,5 | Funciona: el silencio de después pasa a ser parte del chiste. Ahí no había música que callar |

Medido en los vídeos acabados:
- Pierden el color 46 y 30 fotogramas, justo los pedidos. La luz no cambia y no hay parpadeo en los bordes.
- **La voz es idéntica**, muestra a muestra. La música y los efectos de fuera del aparte, también. En el audio final, el resto del vídeo suena igual (0,00 dB).
- La música desaparece en el primer fotograma sin color y vuelve en el primero con color. El golpe cae en ese mismo fotograma.

**3. No contradice nada aprobado: sí, con un matiz.** `preferencias.md` dice que el color no se toca «salvo que el creador lo pida expresamente en ese vídeo». Pasa porque solo actúa si se pide, `CONTEXTO.md` ya recomienda este aparte y los fails en blanco y negro los pidió él. Queda para Lucas si se puede poner sin preguntarle.

**4. Se deshace: sí.** Se quita `APARTES` y sale lo de antes. Con la lista vacía, el plan, los gráficos y la salida de `casa-creadores` y `reset-dopamina` son idénticos, byte a byte, a los de antes de tocar nada; la voz, los efectos y la música, también. Para quitar el código, desde la carpeta de la skill:
`git checkout -- plantilla/herramientas/montaje/{dinamica,hoja_seguimiento,hoja_textos,paso3_plan,paso4_render,paso5_audio,paso6_musica,ver,plantilla_video/plan}.py`

## Avisos falsos
Ninguno: sin `APARTES` no sale una línea nueva. El aviso de la música salta en el caso preparado (vuelve 1,1 s) y no en el otro.

## Otras comprobaciones
- 15 planes distintos en `casa-creadores`: a mitad de plano, cruzando un corte, sobre un recurso, dentro y después de un vaivén, sobre un fail, en un tramo tranquilo, dos encima, cuatro, al final del vídeo, mal escrito… Todos hacen lo esperado o lo dicen, y los planos no se mueven.
- Dentro de un vaivén (3:46–3:49), renderizado: el zoom sigue por debajo sin saltos. Esa risa es quizá mejor que las dos elegidas.
- Con `"apagado"`, renderizado: se entiende, pero se nota menos que en blanco y negro.
- Si el vídeo cambia sus sonidos (`SFX` en `plan.py`), el golpe se conserva; con `None` se quita.

## Dudas
- **No puedo oír el golpe**, solo medirlo. Que lo escuche Lucas: es muy grave, y en el altavoz del móvil puede que casi no se oiga.
- **Texto por detrás de la persona dentro de un aparte**: probado con un color plano, no con una persona real.
- No hay ningún render de motion con aparte; solo está comprobado que sin pedirlo no cambia.
- El programa no sabe qué es gracioso: lo marca quien edita.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\`:
- `pruebas\aparte\`: los cuatro clips con sonido, dos sin él (`despues_3_vaiven_sin_sonido.mp4` y `despues_1_apagado_sin_sonido.mp4`), las hojas `h_1_fatal.jpg` y `h_2_huevo.jpg` (arriba antes, abajo después), `h_3_vaiven.jpg`, `h_apagado.jpg`, los planes `plan_antes` y `plan_vacio`, `casos\` y `programas\`.
- `out\aparte` y `out\aparte-casos`: los proyectos de la prueba (660 MB). Se pueden borrar, con sus carpetas en `estudio\src\videos\`.
