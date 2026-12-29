# global — resultado (2026-12-26)

**Veredicto: SE QUEDAN cuatro cambios; un quinto, probado, queda como PROPUESTA.** Tres cambian cómo salen los vídeos de todos (G017, G018, G019) y se quitan con una línea.
El cuarto es una herramienta que mira el vídeo ya exportado. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
La música se pone sola a la altura que pediste según lo fuerte que hable cada uno, los planos de recurso entran un pelín antes de que se nombre la cosa, y el título ya no deja un destello al irse.
Y antes de entregar, un programa busca destellos, negros y cortes raros en el vídeo final: en `casa-creadores` ha encontrado cuatro que se nos pasaron. **Falta que oigas la música: nadie la ha escuchado.**

## Qué se ha cambiado y dónde

| | Ajuste | Antes | Ahora | Archivos |
|---|---|---|---|---|
| G017 | `MUSICA_AJUSTA` | no existía: números fijos | `True` | `paso6_musica.py`, `documental.py`, `motion.py` |
| G018 | `RECURSO_ANTES` | 0: justo en la palabra | 0,45 s como mucho | `paso3_plan.py`, `plantilla_video/plan.py` |
| G019 | `TITULO_AL_CORTE` | se iba 2 fotogramas antes | `True`: aguanta hasta el corte | `Graficos.tsx`, `paso3_plan.py` |
| — | `revisar_final.py` | no existía | herramienta nueva | `plantilla/herramientas/montaje/` |

Los tres ajustes están explicados en `plantilla/personal/_plantilla/ajustes.py`.

**G017, la música.**
- Se mide a cuántos dB de la voz queda la música mientras alguien cuenta algo. Si cae fuera de lo que pide el estilo (`MUSICA_OBJETIVO`), se corrige hasta el centro y se dice cuánto.
- Al subir solo se mueve el nivel de debajo de la voz. Mi primera versión los subía todos y dejaba el gancho a 5 dB de la voz. Al bajar, se mueven todos.
- Lo puesto a mano no se toca: ni los niveles de `NIVELES`, ni nada si el vídeo o el creador llevan su propio `BASE`.
- Documental y motion no tenían objetivo: ahora 12–14 y 15–18 dB bajo la voz.

**G018, el recurso.**
- Entra hasta 0,45 s antes de su palabra, sin salirse de su frase. En la palabra se ve el mismo fotograma de siempre y acaba donde acababa.
- No se adelanta si ya entra en un corte, va sincronizado, sigue a otro recurso o a un golpe, o taparía un rótulo.
- Para un remate, una prueba o un chiste, `{"adelanto": 0}` en ese recurso: ahí llega después.

**G019, el título.** Se queda hasta el corte. Antes, durante 2 fotogramas, se veía el plano de debajo sin oscurecer.

**`revisar_final.py`.** Se pasa sobre el mp4 final y avisa, con su minuto, de destellos, negros, imagen parada, franjas en los bordes, cortes que no caen donde dice el plan y fallos de duración, color o sonido.
Deja una hoja con los sospechosos. No cambia nada del vídeo.

## Los cuatro filtros

### G017 — la música se ajusta sola

**1. Respaldo: sí, dos correcciones escritas de Lucas.** «14–17 dB bajo la voz» (`preferencias.md`, ramon v2) y «~10 dB bajo la voz» en reto. Con un número fijo no se cumplían:
el mismo −24 daba 13 dB con la voz de Ramón y 21 con la de Lucas.

**2. Sale mejor: sí en los números. Sin oír.** El mismo montaje, midiendo la música bajo la voz:

| Caso | Antes | Ahora | Se busca |
|---|---|---|---|
| `reset-dopamina`, el aprobado | −16,6 | −16,6, archivo idéntico | −15 a −18 |
| `casa-creadores` | −14,6 | −14,6, archivo idéntico | −13 a −15 |
| motion, nivel de serie | −23,5 | −17,2 | −15 a −18 |
| documental | −16,8 | −13,1 | −12 a −14 |
| sin estilo | −20,9 | −15,8 | −14 a −17 |
| sin estilo, voz 8 dB más floja | −12,9 | −15,5 | −14 a −17 |

Reto (−10,7) y vlog (−14,2) ya caían dentro: no se tocan.

**3. No contradice nada aprobado: sí.** Los dos vídeos del banco salen idénticos. Reino Selva lleva su propio nivel y no se toca.

**4. Se puede deshacer: sí.** Con `MUSICA_AJUSTA = False`, motion, documental y sin estilo dan el mismo archivo que el código de antes, byte a byte.

### G018 — el recurso entra un poco antes

**1. Respaldo: sí, en los cuatro grupos que usan recursos.** Antes de la palabra: 7–23 fotogramas en 8 vlogs, 4–40 en 11 dinámicos, 4–17 en 5 retos, y en 13 de 13 documentales.
El remate, la prueba y el chiste van al revés, después de la palabra.

**2. Sale mejor: sí, sin ser espectacular.** En `casa-creadores` cambian 5 de 13 recursos, entre 5 y 14 fotogramas: 0:08,97, 0:33,70, 0:41,17, 3:15,37 y 12:25,47.
- He mirado los trozos nuevos de los cinco: se ve la cosa desde el primer fotograma.
- De tres hice antes y después y los miré fotograma a fotograma. El corte deja de caer a mitad de palabra y, cuando se nombra la cosa, ya se ha visto.

**3. No contradice nada aprobado: sí, con una frase que retocar.** `preferencias.md` dice «empezando en la palabra que lo nombra». Es redacción nuestra, no cita de Lucas.
La palabra sigue mandando: es el ancla. «Cada texto entra EN su palabra» habla de letras, que no se mueven.

**4. Se puede deshacer: sí.** Con `RECURSO_ANTES = 0`, el montaje de los dos vídeos sale igual que antes. `reset-dopamina` no tiene recursos y no cambia nunca.

### G019 — el título aguanta hasta el corte

**1. Respaldo: sí, 3 refs de 2 canales, medidas a un fotograma.** `4-VPvXju2qI` (Rubén Holgado, 0:11,25) y dos de Alessio Pierucci (0:06,92 y 0:09,8): el título se va en el corte.
Además lo piden dos reglas nuestras que el código no cumplía: el título «sale por corte» (`intros.md`) y ningún texto «se va 3 fotogramas antes del corte» (`preferencias.md`, Timing de los textos).

**2. Sale mejor: sí.** El destello se ve en el vídeo entregado (`casa-creadores` v2, 0:25,83, 2 fotogramas). Con el cambio desaparece.

**3. No contradice nada aprobado: sí.** No hay ninguna regla ni corrección que pida que se vaya antes.

**4. Se puede deshacer: sí.** Con `TITULO_AL_CORTE = False` vuelve a irse 2 fotogramas antes.

### `revisar_final.py`

**1. Respaldo: sí.** Hay fallos de este tipo en al menos 10 refs de varios canales: 0:26,23 y 20:58,76 en `mejor-trabajo`, 22:49,94 en `farm`, 15:56,63 en `eqPQc0Y5HKE`, 5:23,57 en `QwP9mT5jjJs`.
Y en un vídeo nuestro ya entregado.

**2. Sale mejor: sí.**
- `reset-dopamina` v2: nada raro. Tarda 24 s.
- `casa-creadores` v2 (23 min): 5 avisos en 3 minutos, y cuatro son de verdad:
  - 0:25,83, el destello del título.
  - 2:12,93, un plano suelto de 8 fotogramas.
  - 19:37,10 y 19:37,40, una mano que tapa la cámara.
- Con 8 fallos metidos a propósito, encuentra los 8 en su sitio.

**3 y 4. No contradice nada y se deshace borrándolo.** Solo mira.

## Lo que se probó y no se queda: la voz que entra antes que su imagen

Lo hacen 6 o 7 vídeos de 5 o 6 canales: se oye al del plano siguiente medio segundo antes de verlo. Está hecho y probado, pero **no pasa el filtro 2**: de 7 sitios de `casa-creadores` solo
mejora uno, la terraza (20:15). En los demás la cámara se gira o sale él con otra cara. Queda en `PROPUESTAS.md`, con el código guardado aparte.

## Cómo se deshace

- **Un creador o todos sus vídeos**: `deshacer_cambio.py <creador> G017` (o G018, G019), cuando el Mac los apunte en `CAMBIOS_GLOBALES.md`. O a mano, en `personal/<creador>/ajustes.py`:
  `MUSICA_AJUSTA = False`, `RECURSO_ANTES = 0`, `TITULO_AL_CORTE = False`.
- **Los tres a la vez**: comprobado al final. El montaje de los dos vídeos del banco sale igual que antes (solo queda escrito que el título se va 2 fotogramas antes, que es lo que hacía).
- **El código entero** (antes del commit), desde `edicion-horizontal/`:
  `git checkout -- base/refs/estudio/estilos/documental.py base/refs/estudio/estilos/motion.py plantilla/estudio/src/comun/Graficos.tsx plantilla/herramientas/montaje/paso3_plan.py plantilla/herramientas/montaje/paso6_musica.py plantilla/herramientas/montaje/plantilla_video/plan.py plantilla/personal/_plantilla/ajustes.py`
  y borrar `plantilla/herramientas/montaje/revisar_final.py`.

## Avisos falsos

- En los pasos de siempre, ninguno nuevo en los dos vídeos.
- En `revisar_final.py`, uno de 5: el plano oscuro de 0:54,23, que es así.

## Dudas

- **La música, de oído.** Los números cuadran, pero nadie la ha escuchado. Son cuatro audios cortos en `musica/`: antes y ahora, en motion y en documental.
- **`casa-creadores` lleva su propia copia del título**, con el fallo dentro (`estudio/src/videos/casa-creadores/Capas.tsx`, `f >= dur - 2`). La skill no la toca y yo tampoco.
  Si se vuelve a exportar ese vídeo, hay que quitar ahí el `- 2`.
- **Reino Selva**: con la voz de Lucas su nivel queda a 24 dB, que es mucho. Con la de Ramón debería ir bien, pero no lo he probado: sus brutos no están en este equipo.
- **Motion «pantalla»** quiere la música más baja (17–26): hay que poner `MUSICA_OBJETIVO = (-17, -26)` en el `plan.py` de ese vídeo, o la subirá a 15–18.

## Dónde está

En `Desktop\Horizontal\refs\repaso\banco\pruebas\global\`:
- `musica/`: `musica_motion_antes.m4a` y `_ahora`, `musica_documental_antes.m4a` y `_ahora`; las medidas, en `salidas/`.
- `recurso/`: `casa_0009`, `casa_0033` y `casa_0315`, cada uno `_antes.mp4` y `_ahora.mp4`; `tira_0009_y_0033.jpg` y `tira_0315.jpg`.
- `titulo/`: `titulo_antes.mp4`, `titulo_ahora.mp4`, `tira.jpg` y `asi_se_ve_en_el_video_entregado.jpg`.
- `repaso_final/`: la hoja de sospechosos de `casa-creadores` y lo que escribe el programa.
- `voz-adelantada_NO/`: los clips de lo que no se queda y `voz-antes.patch`.
- `plan_antes/`, `plan_cero/`, `plan_ahora/`: el montaje con el código de antes, con todo a cero y con lo nuevo.
- `programas/`: con lo que se hicieron las pruebas.

El texto para las reglas, en `para_redactar/global.md`. Lo que no se ha hecho, en `PROPUESTAS.md`.
