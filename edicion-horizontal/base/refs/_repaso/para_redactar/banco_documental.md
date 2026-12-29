# Lo que le faltaba a documental al montar una pieza de verdad: texto para `documental.md` (2026-12-24)

Para quien redacta en el Mac. Sale de montar 72–81 s dos veces con las mismas frases (`_repaso/resultados/banco_documental.md`). **Va encima de la parte A de
`sintesis_documental.md`**: los «§» y las citas son de ese texto nuevo, no del `documental.md` de hoy. Documental está aislado: nada va a la base ni lleva id G.

- **Bloque 1**: cuatro reglas con respaldo de las refs. Se pueden pasar ya; no dependen de código.
- **Bloque 2**: tres notas de uso del motor (hechos comprobados montando, no gusto). Se pueden pasar ya.
- **Bloque 3**: lo que solo puede decidir Lucas. No se pasa como regla.
- **Bloque 4**: código que falta. Ninguno está hecho.

## Bloque 1. Reglas

### 1.1 · § 6, una frase corta no pide plano nuevo

- **El texto nuevo dice**: «**De media, 12–16 planos por minuto y 2,9–4 s por plano**» y, en § 5, «**el corte cae al inicio de la frase** que la contiene (62–80 % con voz seguida)».
- **Qué se ve ahora**: con frases de 1,3–3 s, cumplir lo segundo da 24 planos por minuto y rompe lo primero. Las refs lo resuelven así: el corte cae en una frase, pero **no toda frase lleva corte**.
  Frases que empiezan con corte (de −0,45 a +0,3 s), según lo que duran, en las seis refs de voz seguida:

  | Ref | Canal | Frases de menos de 2 s | De 4 s o más |
  |---|---|---|---|
  | `5JCO` | Casual Geographic | 25 % (de 24) | 78 % (de 148) |
  | `ALs7` | Casual Geographic | 38 % (de 21) | 71 % (de 119) |
  | `JmPv` | Casual Geographic | 39 % (de 18) | 73 % (de 114) |
  | `qc5n` | Casual Geographic | 46 % (de 37) | 64 % (de 117) |
  | `_wBl` | BeyondTheBlue | 51 % (de 47) | 72 % (de 137) |
  | `1UAP` | Ze Frank | 12 % (de 66) | 42 % (de 43) |

  Medido con el `cortes.json` precalculado, que se deja cortes: los porcentajes son mínimos; lo que vale es la diferencia entre columnas. Se cumple en las seis (3 canales). En `7tZR`, `_tnY` y `M3oT`, que son de escena, no se nota diferencia clara; `uWal` y `rAUx` tienen menos de 10 frases cortas y no sirven para esto.
- **Regla propuesta** (punto nuevo en § 6, después de la tabla): «- **Una frase de menos de 2 s no pide plano nuevo**: comparte el de la anterior o el de la siguiente (en las refs de voz seguida solo el
  12–51 % lleva corte, contra el 64–78 % de las de 4 s o más en cinco de seis). Si quien habla va a golpes de 1–3 s, se juntan de dos en dos. Excepción: la lista, que lleva un plano por nombre (§ 5).»
- **Qué código la aplica**: ninguno; es cómo se reparten los `BROLL`.

### 1.2 · § 1, cuánto aguanta la imagen después de la última palabra

- **El texto nuevo dice**: «La última frase, sola, sobre el plano más quieto.»
- **Qué se ve ahora**: no dice cuánto dura ese plano cuando ya no se habla. Medido de la última palabra al final del contenido: `5JCO` 1,03 s · `M3oT` 0,94 · `ALs7` 0,82 · `rAUx` 0,62 · `qc5n` 0,52 ·
  `_wBl` 0,46 · `1UAP` 0,22 (7 refs, 5 canales). Se sale `_tnY` (3,11 s). En las otras cinco no hay dato limpio (la voz sigue sobre la tarjeta final o hay una escena después).
- **Regla propuesta** (sustituye a la cita): «La última frase, sola, sobre el plano más quieto; al acabar, la imagen aguanta **0,5–1 s** y se corta (7 refs, de 0,2 a 1,0 s).»
- **Qué código la aplica**: ninguno; una pieza `V(…)` al final del EDL o el `fin` de la última frase.

### 1.3 · § 1, volver al plano del principio sí se puede

- **El texto nuevo dice**: en § 1, «**Cierre en círculo** (9 de 13): se vuelve al plano o a la frase del principio, con algo cambiado»; en § 2, «**Cada clip, una sola vez en el vídeo**» y «se para con `MISMO CLIP`».
- **Qué se ve ahora**: las dos chocan: quien vuelve al mismo clip se encuentra el motor parado y no sabe cuál manda. Tres refs de tres canales cierran con el mismo clip que abre: `5JCO` 23:26,61 (1,4 y
  0,9 s), `rAUx` (la toma de 0:17, con su frase de 0:29,9) y `M3oT` 12:12,57 (la de 0:26,87).
  En la prueba, A repitió el clip y hubo que apuntarlo como excepción. B volvió al **mismo sitio con otro clip** (la mesa llena de gente con móviles → la mesa vacía): no repite nada y se ve el cambio.
- **Regla propuesta** (se añade al final del punto 5 de § 1): «Si hay **otro clip del mismo sitio o del mismo sujeto con algo cambiado** (lleno → vacío, de día → de noche), ese: es lo que pide «a poder ser, que no
  se repitan» (§ 2). Se busca o se graba desde el principio. Si no lo hay, el mismo clip vale, y va en `REPETIR_CLIP_OK` con el motivo «cierre».»
- **Qué código la aplica**: `REPETIR_CLIP_OK`, ya está.

### 1.4 · § 9, comprobar los 13 dB

- **El texto nuevo dice**: «**≈ 13 dB bajo la voz**, en `documental.py`.»
- **Qué se ve ahora**: el número del ajuste no garantiza la distancia, que depende de la canción. En A quedó a **16,7 dB** según el propio `paso6_musica.py` (que dice «objetivo: de -14 a -17», el de los vlogs)
  y en B a 16,8. Las refs: 13–15 `5JCO`, 15 `JmPv`, 10,6–16,4 `qc5n`, 11,2 BBC, 9–10 Free Documentary (NOTAS § 9).
- **Regla propuesta** (sustituye a la cita): «**≈ 13 dB bajo la voz**. Lo que suena de verdad lo dice `paso6_musica.py` («en el cuerpo… respecto a la voz»); si sale fuera de 12–15, se corrige `BASE` en `NIVELES`
  de `plan.py` y se vuelve a pasar. El «objetivo» que imprime es el de los vlogs.»
- **Qué código la aplica**: `NIVELES`, ya está.

## Bloque 2. Notas de uso del motor

Comprobado montando A y B. No son gusto: si no se saben, el montaje no sale como dice el estilo.

- **§ 5, en el punto de la lista** («**En una lista, un plano por nombre**, cortando 4–20 fotogramas antes de cada uno»), añadir: «El motor acerca cada corte al que tenga a menos de 0,48 s, y en una enumeración rápida
  eso lo mueve de palabra. Van todos en **una sola lista de `BROLL`, con la duración exacta de cada plano**, no uno por ancla.» Código: `pegar()` en `paso3_plan.py`.
- **§ 5, último punto** («**Lo comprueba `paso3_plan.py`** (`AVISO_ENTRADA`)»), añadir: «Solo mira el primer plano de cada lista: los demás se comprueban a mano.»
- **§ 1, en el arranque**, añadir: «Si salta el aviso «tráiler: 1,5–2,5 s por plano», es el de los vlogs: aquí no cuenta. Y si en el arranque hay voz, se pone `NIVELES = {"TRAILER": …}` al nivel de `BASE`, porque de
  serie la música va ahí más alta (medido: 3 dB más que en el cuerpo en A).» Código: `paso3_plan.py`, `paso6_musica.py`.

## Bloque 3. Por decidir (Lucas)

1. **Un bruto propio con varias escenas.** Su frase es «a poder ser, que no se repitan vídeos de stock o planos durante el vídeo». Un clip suyo de tres minutos puede traer tres sitios distintos. En B usé dos momentos
   de cinco clips; el motor lo dejó solo porque uno caía en el arranque. **Propongo**: en material propio, lo que no se repite es la **escena**, no el archivo. Es su regla: no se toca sin él.
2. **Piezas cortas (1–3 min).** Todas las refs duran de 11 a 48 minutos y no dicen nada de esto. En la prueba: arranque de una cuarta parte y quien presenta tres veces. Si se van a hacer, hace falta mirar refs cortas.
3. **Voces de otra gente** que venían en el recurso (en B abre una chica: «no, con eso no paramos»). ¿Le gusta que entren?
4. **Gente reconocible** en el recurso: si hay que pedir permiso o evitarla. No lo dice ningún estilo.
5. **Color**: su charla sale casi el doble de clara que el recurso (luminancia media ≈106 contra ≈60 de 255). El estilo dice que el stock no se iguala (8 de 13). Aquí el recurso también es suyo. ¿Se iguala?

## Bloque 4. Código que falta

| Qué | Por qué | Cómo se ha salvado en la prueba |
|---|---|---|
| **Igualar la voz entre grabaciones** | La misma persona en dos sitios salía con hasta 10 dB de diferencia (5 tras el compresor). Pasará siempre que haya voz de archivo. | `nivelar.py`: cada frase a la mediana, ±6 dB, entre `paso2_voz` y `paso5_audio`. Sirve de base. |
| **Rótulo y cifra propios del estilo** | § 11 pide letra sans, sin caja y pequeña. Lo único que hay (`GOLPES`, `CONTADORES`) trae la letra y el contorno negro de los vlogs. | En B, `GOLPES` en blanco, a 0,055 del alto y con fundido: el contorno negro se sigue notando mucho. En A, `CONTADORES`: se lee bien, pero parece un vlog. |
| **Que un recurso no se parta solo** | A tiene cuatro cortes de escala que nadie pidió, y el cuerpo sube de 15,8 a 20,4 planos por minuto. | Ya es la mejora `sin-zoom-automatico`. Esta prueba la respalda. |
| **Que lo que se ve se oiga con voz encima** | El agua de B solo se oye porque calla la voz. | Ya es la mejora `recurso-suena`. |

**Para grabar** (no es regla de edición, pero es lo que más se nota al comparar): el recurso propio es gran angular en mano y casi todo barrido; de cada toma valen 2 o 3 s seguidos. Conviene decirle a quien vaya a hacer un
documental que grabe, además, planos quietos de 5–10 s, detalles y el sitio vacío.
