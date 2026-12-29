# nombre-en-cabeza — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Solo cambia los vídeos que lo piden; hoy no lo pide ninguno. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Cuando presentas a alguien, su nombre puede ir ahora encima de su cabeza y seguirle, sin la flecha, que se le metía en la cara.
Mira `tira_4s_arriba_ANTES_abajo_DESPUES.jpg` y, en tu vídeo de la casa, `real_despues_1.mp4`, `real_despues_2.mp4` y `real_despues_3.mp4`.

## Qué se ha cambiado y dónde
En la copia de la skill, `plantilla/`:
- `herramientas/montaje/paso3_plan.py`: un `TRK` admite `{"cabeza": True}` al final, sobre el plano principal o sobre un recurso.
  - `seguir_cabeza()` sigue la cara y su tamaño. Si aparece otra cara cerca, no salta a ella.
  - `nombre()` elige un solo sitio para todo el rato: encima; si no cabe, al lado pedido; si no, al otro. Si en ninguno cabe sin tapar una
    cara o sin parecer el nombre de otro, no lo pone y dice en qué segundos falla.
  - Se pone al final, sobre los planos como estén: no cambia ningún corte ni zoom. Si acaba a menos de 0,32 s del corte, se alarga hasta él.
- `herramientas/montaje/comun.py`: cuánto ocupa el nombre (`caja_nombre`), para los avisos de siempre (se sale, se pisan).
- `herramientas/montaje/hoja_seguimiento.py`: con un nombre enseña el plano entero, para ver a quién tiene al lado.
- `herramientas/montaje/plantilla_video/plan.py`: dos líneas de ejemplo.
- `estudio/src/comun/Graficos.tsx`: `Nombre`, el texto sin flecha ni caja, en el acento y con la letra mínima de G014.

El texto de las reglas está en `para_redactar/vlog_nombre-en-cabeza.md`.

## Los cuatro filtros

**1. Respaldo: sí, 4 refs de 2 canales.** Las he vuelto a mirar en el vídeo original:

| Ref | Minuto | Qué se ve |
|---|---|---|
| `4-VPvXju2qI` (Rubén Holgado) | 2:28,35 · 5:58,52 · 7:31,18 | encima y siguiendo la cabeza; 3,2 s, 1,6 s y 7,1 s |
| `K50kF-qmtIQ` (Rubén Holgado) | 3:35,42 · 4:30,67 | encima; 2,2 s y 1,3 s; el segundo se va con el corte |
| `D_qSXDLKocE` (Rubén Holgado) | 1:15,8 | encima; 2,0 s; entra ≈ 13 fotogramas después de decirse |
| `wB0DI4y5iv0` (Plex) | 5:40,70 | encima y siguiéndola 4,8 s; es una etiqueta («impostor»), no un nombre |

La quinta de la ficha, `1nMiJwTiXcg` (Nil, 1:43,33), no cuenta: lleva el nombre en el pecho. Rubén Holgado usa una caja gris; aquí va sin caja,
como pide Lucas.

**2. Sale mejor: sí.** Mirado a tamaño real y en fotogramas seguidos, y medido en el vídeo ya acabado.

*Con flecha y con nombre*, los mismos segundos de los brutos de `casa-creadores`, 3–4 s cada uno:

| Plano | Antes | Ahora | Se mueve respecto a la cara, x / y |
|---|---|---|---|
| Cocina, casi quieta | la flecha le tapa los ojos | encima | 2,2 / 7,3 px |
| Pista, la cámara anda hacia él | la flecha le entra en el pelo y la cara | al lado: la cabeza roza el borde de arriba | 2,4 / 1,7 px |
| Piscina, dos juntos | nombre a un lado, con flecha | encima del suyo, lejos del otro | 0,8 / 1,4 px |
| Escaleras, andando | nombre a un lado, con flecha | encima todo el rato | 0,8 / 1,8 px |

*En el montaje de verdad*, que se entregó sin nombres, los tres que se dicen con la persona en pantalla:

| Minuto | Qué se oye | Ahora | Se mueve, x / y |
|---|---|---|---|
| 2:27,9 | se presenta la cocinera | encima, 1,5 s, con el plano a ×1,15 | 1,2 / 1,3 px |
| 11:14,9 | el reto de la cocina | al lado libre, 2,3 s, lejos de la otra persona | 4,2 / 2,3 px |
| 13:34,0 | se le llama en la pista | al lado, 1,2 s, y se va con el corte | 2,1 / 1,6 px |

- Son píxeles de 3840 por fotograma: 4 px son un 0,1 % del ancho. El 7,3 de la cocina no es temblor: la cabeza sube, el nombre se para en el
  borde de arriba para no salirse y al final hay un barrido de cámara.
- Está pintado en todos sus fotogramas. En los cinco nombres de los trozos de 4 s, nunca queda a menos de 40 px de su cara ni de 200 px de otra.
- El montaje no cambia: los 453 planos salen idénticos con los tres nombres y sin ellos.

**3. No contradice nada aprobado: sí.** Lucas pidió flecha con el nombre para **cosas y animales** (`preferencias.md`, 2026-11-17, y Reino
Selva): eso sigue igual. Cumple «sin pastillas ni cajas» y «en el acento». En `REGISTRO.md` no hay nada en contra.

**4. Se deshace: sí.** Sin la opción sale la flecha de siempre:
- `reset-dopamina` y `casa-creadores` dan el mismo plan, los mismos gráficos y los mismos avisos con y sin el cambio.
- Ninguno de los dos lleva flechas, así que he comparado aparte el seguimiento de siempre en 8 trozos de bruto: idéntico en los 8.

Para quitar el código, desde la carpeta de la skill:
`git checkout -- plantilla/herramientas/montaje/{paso3_plan,comun,hoja_seguimiento}.py plantilla/herramientas/montaje/plantilla_video/plan.py plantilla/estudio/src/comun/Graficos.tsx`

## Avisos falsos
Ninguno: cero en los dos vídeos del banco, porque no usan nombres, y en las pruebas los `AVISO NOMBRE` que salieron tenían razón. El mejor
ejemplo es real: en 2:27,9 otro invitado pasa pegado a la cocinera desde el segundo 1,5, y el programa no puso el nombre hasta que lo acorté.

## Casos raros probados
| Caso | Qué hace |
|---|---|
| Opción mal escrita, o texto pequeño junto al nombre | se para y lo dice |
| El mismo nombre dos veces | avisa |
| Sobre un recurso con zoom ×1,5 | lo coloca bien |
| Un recurso tapa el principio o el medio | pone solo el trozo que se ve y avisa; si queda menos de 0,8 s, no lo pone |
| Corte de escala a mitad del nombre | salta con la cabeza |
| Un zoom animado debajo (0:25,9, de ×1,4 a ×1) | lo sigue, clavado a la cabeza |
| Vaivén en ese plano | no lo pone y avisa |
| Primer plano sin sitio, con otro al lado | no lo pone y dice los segundos |
| De perfil, con la cara a ratos | la sigue (vista el 82 %) |
| Sin cara en la caja | sigue lo que haya y avisa de que se mire |
| Nombre y flecha a la vez sobre la misma persona | salen los dos sin pisarse |

El estudio pasa la comprobación de tipos sin errores.

## Dudas
- **El nombre lo pone quien edita.** El programa no sabe quién es nadie: la caja de la cara la da el plan. Por eso la hoja de seguimiento se
  mira siempre.
- **La flecha de siempre hace un salto que nadie pide**: abre su plano a ×1,0 desde 0,4 s antes de entrar. En el nombre lo he evitado; la
  flecha no la he tocado, porque es otra mejora.
- **La X de «eliminado» puede irse a otra persona** si otra cara queda cerca: en un plano de prueba saltó de una a otra. El arreglo que lleva el
  nombre le serviría. Tampoco la he tocado.
- Solo está probado con la letra de `casa-creadores` (Montserrat). El ancho se mide con la letra de cada creador, pero no lo he renderizado con otra.
- Los clips van sin sonido: que el nombre entra con su palabra sale de la transcripción, no de oírlo.
- En la primera tira los nombres salen a los mismos segundos que la flecha, sin que nadie los diga. Para eso están los tres del montaje real.
- `comparar.py` da 38 y 37 diferencias con `antes/`: son de las mejoras anteriores. Con y sin esta, el resultado es idéntico.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\pruebas\nombre-en-cabeza\`:
- **Con flecha y con nombre**: `antes_4s.mp4` y `despues_4s.mp4`, `antes_lucas.mp4` y `despues_lucas.mp4` (andando),
  `tira_4s_arriba_ANTES_abajo_DESPUES.jpg`, `tira_andando_arriba_ANTES_abajo_DESPUES.jpg` y `seguidos_flecha_en_los_ojos_ANTES_arriba.jpg`.
- **Montaje real**: `real_antes_N.mp4`, `real_despues_N.mp4`, `real_N_arriba_ANTES_abajo_DESPUES.jpg` y `hoja_seguimiento_real_N.jpg`, con N de 1 a 3.
- `plan_antes\`, `plan_despues\`, `casos\` y `programas\`.

Los dos proyectos de prueba los he borrado y el banco está como estaba, con el código nuevo ya copiado.
