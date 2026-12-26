# Lo que se repite en varios estilos: texto para la base, `SKILL.md` y los estilos (2026-12-26)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en `_repaso/resultados/global.md`.

**Se redacta después de `reto_musica-objetivo.md`, y le gana**: aquel dejaba la música en un aviso y ahora se corrige sola. Sustituye a sus §§ 3, 4 y 5 y retoca el 1 y el 2.
También sustituye al 1.4 de `banco_documental.md`.

| Id | Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|---|
| G017 | `MUSICA_AJUSTA` | no existía: niveles fijos | `True` | `MUSICA_AJUSTA = False` |
| G018 | `RECURSO_ANTES` | 0 | 0.45 | `RECURSO_ANTES = 0` |
| G019 | `TITULO_AL_CORTE` | 2 fotogramas antes | `True` | `TITULO_AL_CORTE = False` |
| — | `MUSICA_OBJETIVO` en `documental.py` | no lo llevaba: (−14, −17) | (−12, −14) | quitar la línea |
| — | `MUSICA_OBJETIVO` en `motion.py` | no lo llevaba: (−14, −17) | (−15, −18) | quitar la línea |
| — | `revisar_final.py` | no existía | herramienta nueva | no usarla |

**Las reglas antiguas, en una frase cada una**
- G017: la música iba a unos dB fijos, los mismos para todas las voces.
- G018: el recurso entraba justo en la palabra que nombra la cosa.
- G019: el título se iba 2 fotogramas antes del corte.

## 1. `base/CAMBIOS_GLOBALES.md`, tres bloques nuevos

Detrás de G016 (`vlog_cartela-dia-legible.md`).

```json
{"id": "G017", "fecha": "2026-12-26", "tipo": "ajuste", "nombre": "MUSICA_AJUSTA", "antes": false, "ahora": true,
 "regla_antes": "La música iba a unos dB fijos (MUSICA_NIVELES), los mismos para todas las voces; a cuántos dB de la voz quedaba dependía de lo fuerte que hablase cada uno."}
```
```json
{"id": "G018", "fecha": "2026-12-26", "tipo": "ajuste", "nombre": "RECURSO_ANTES", "antes": 0, "ahora": 0.45,
 "regla_antes": "El recurso entraba justo en la palabra que nombra la cosa, aunque cayera a mitad de frase."}
```
```json
{"id": "G019", "fecha": "2026-12-26", "tipo": "ajuste", "nombre": "TITULO_AL_CORTE", "antes": false, "ahora": true,
 "regla_antes": "El título se iba 2 fotogramas antes de su final y podía acabar un poco antes del corte: el plano de debajo daba un destello sin oscurecer."}
```

## 2. `base/preferencias.md`, música («Música solo cuando toca», ≈ 663)

- **Hoy dice**: «Orientación: **30–40 % del vídeo, 14–17 dB bajo la voz**, entrada rápida y salida de 3 s; en planos sin voz sube.»
- **Qué se ve ahora**: con el nivel de serie (−24) quedaba a 13 dB con la voz de Ramón y a 21 con la de Lucas. Ahora, 15,8 con la de Lucas y 15,5 con una voz 8 dB más floja.
- **Regla propuesta** (se añade detrás de la viñeta, la cita no se toca):

  «- **La distancia la pone sola `paso6_musica.py`** (G017): mide la música bajo lo que se cuenta y, si cae fuera de `MUSICA_OBJETIVO`, corrige los niveles hasta el centro y dice cuánto.
    - Para tenerla más alta o más baja se cambia `MUSICA_OBJETIVO`, no `BASE`.
    - Un `BASE` puesto a mano, en `NIVELES` o en el `ajustes.py` del creador, manda: no se corrige, solo avisa.»
- **Por qué**: Lucas pide una distancia a la voz, y un número fijo solo la da con una voz.
- **Qué código la aplica**: `MUSICA_AJUSTA` en `paso6_musica.py`.

## 3. `base/preferencias.md`, planos de recurso

**3.1. Viñeta nueva**, detrás de «Duración 1,5–4 s; si pasa de ~3 s, corte de escala a la mitad. No se repite un tramo en el mismo vídeo.»

- **Qué se ve ahora**: la cosa se ve antes de nombrarla: 7–23 fotogramas en 8 vlogs, 4–40 en 11 dinámicos, 4–17 en 5 retos y siempre en los 13 documentales. El remate, la prueba y el chiste, después.
- **Regla propuesta**:

  «- **El ancla es la palabra que nombra la cosa, y el recurso entra un poco antes** (G018): hasta 0,45 s, sin salirse de su frase. Lo hace solo `paso3_plan.py` y dice cuántos ha movido.
    - En la palabra se ve el mismo fotograma que si no se moviera, y acaba donde acababa. **Se mira su comienzo** en `hoja_recursos.py`: es un trozo que antes no salía.
    - **Un remate, una prueba o un chiste llega después de su palabra, nunca antes**: `{"adelanto": 0}` al final de ese recurso.
    - No se mueve si ya entra en un corte, va sincronizado, sigue a otro recurso o a un golpe, o taparía un rótulo.»
- **Por qué**: el corte cae al empezar la frase y no a mitad de palabra; cuando se nombra la cosa, ya se está viendo.
- **Qué código la aplica**: `RECURSO_ANTES` y `adelanto()` en `paso3_plan.py`.

**3.2. «Si el creador lee»** (2026-11-19), punto 2

- **Hoy dice**: «recursos de lo que nombra, uno por frase, empezando en la palabra que lo nombra»
- **Regla propuesta** (sustituye a la cita): «recursos de lo que nombra, uno por frase, con el ancla en la palabra que lo nombra»
- **Por qué**: es la misma regla, sin contradecir la 3.1. No es cita de Lucas.

## 4. `SKILL.md`, § 2, paso 6 (Render híbrido)

- **Hoy dice**: «si hay música, `paso6_musica.py` (rellena solo los planos sin voz que quedaban sin música: `puente: …`)»
- **Regla propuesta** (sustituye a la cita): «si hay música, `paso6_musica.py` (rellena solo los planos sin voz que quedaban sin música: `puente: …`; pone sola la música a la distancia de la voz que pide el estilo: `música ajustada a la voz: …`. Si aun así sale `AVISO: la música queda baja` o `alta`, es que hay un `BASE` a mano: se cambia por el que dice y se repite)»
- **Qué código la aplica**: `paso6_musica.py`. Sustituye al § 3 de `reto_musica-objetivo.md`.

## 5. `SKILL.md`, § 2, paso 7 (Comprueba el archivo final)

- **Hoy dice**: «7. **Comprueba el archivo final** (obligatorio, no se entrega sin esto): ffprobe (resolución, fps, nº de frames, etiquetas bt709), sonoridad (`ebur128`),»
- **Qué se ve ahora**: en 10 referencias hay fotogramas negros o sueltos que nadie vio (`8cKZWMFUVaM` 0:26,23, `9yIo_gw2kV8` 22:49,94, `eqPQc0Y5HKE` 15:56,63…). En `casa-creadores` v2, ya entregado, cuatro.
- **Regla propuesta** (sustituye a la cita): «7. **Comprueba el archivo final** (obligatorio, no se entrega sin esto): `revisar_final.py ../AAAA-MM-DD_<slug>.mp4` desde `out/<slug>/` (resolución, fps, nº de frames, etiquetas bt709, sonoridad, silencios, destellos, negros, imagen parada, franjas y cortes fuera de su sitio) y **mira su hoja** (`trabajo/revisar_final.jpg`): cada aviso se arregla o se sabe por qué está;»
- **Lo demás del paso se queda igual**: color contra el bruto, fotogramas del archivo final y matrículas.
- **Tiempos medidos**: 24 s en 3 min a 1440p; 3 min en 23 min a 1080p.
- **Qué código la aplica**: `montaje/revisar_final.py`. Sin id G: no cambia el vídeo.

## 6. `base/refs/dinamicos/estilos/LEEME.md`, «Números del motor»

- **Hoy dice**: «Los diccionarios (SFX, MUSICA_NIVELES) se suman: el creador solo pisa las claves que pone.»
- **Regla propuesta** (se añade detrás; sustituye al § 4 de `reto_musica-objetivo.md`, que decía que el objetivo no cambia el sonido): «`MUSICA_OBJETIVO` es a cuántos dB de la voz se quiere la música, y manda: `paso6_musica.py` corrige los niveles hasta quedar ahí. `MUSICA_NIVELES` es el punto de partida y lo que separa un momento de otro. Si el creador pone su propio `BASE`, no se corrige, y el objetivo del estilo deja de valer: cuenta el suyo o, si no lo pone, de −14 a −17.»
- **Qué código la aplica**: `comun.py` y `paso6_musica.py`.

## 7. `reto.md` y `vlog.md`, Decisiones (retoque a `reto_musica-objetivo.md`, §§ 1 y 2)

- **Aquel texto dice**: en `reto.md`, «`paso6_musica.py` escribe a cuántos dB ha quedado y avisa si se aparta más de 2.»; en `vlog.md`, «y `paso6_musica.py` avisa si se aparta más de 2.»
- **Regla propuesta**: en `reto.md`, «`paso6_musica.py` lo mide y lo corrige solo (G017).»; en `vlog.md`, «y `paso6_musica.py` lo corrige solo (G017).»
- **De paso**: con la voz de Lucas, los dos caían ya dentro (−10,7 y −14,2) y no se corrige nada.

## 8. `base/refs/estudio/estilos/motion.md`, § 7 (solo motion)

- **Hoy dice**: «Voz − música de 8 a 26 dB, mediana ≈18,7 → `MUSICA_NIVELES BASE −27` en `motion.py`. Por preajuste, con `VENTANAS`:»
- **Qué se ve ahora**: con −27 y la voz de Lucas quedaba a 23,5, no a 18,7. El vídeo que aprobó (`reset-dopamina` v2) está a 16,6.
- **Regla propuesta** (sustituye a la cita): «Voz − música de 8 a 26 dB, mediana ≈18,7. El estilo pide de 15 a 18 (`MUSICA_OBJETIVO` en `motion.py`; el vídeo aprobado, 16,6) y `paso6_musica.py` lo ajusta solo. Por preajuste, con `VENTANAS`:»
- **Y una línea detrás de las tres** (sustituye al § 5 de `reto_musica-objetivo.md`): «En `pantalla`, `MUSICA_OBJETIVO = (-17, -26)` en el `plan.py`: si no, la sube a 15–18. En `explicador` no hace falta: lo de antes de la marca `cuerpo` no entra en esa medida.»
- **Qué código la aplica**: `motion.py` y `paso6_musica.py`. Va con A11 de `sintesis_motion.md` (17–26).

## 9. `documental.md`, la viñeta de los 13 dB (§ 7 hoy; § 9 en el texto nuevo)

- **El texto nuevo dice** (`sintesis_documental.md`): «- **≈ 13 dB bajo la voz**, en `documental.py`.»
- **Qué se ve ahora**: con −21,5 quedaba a 16,8. Ahora, a 13,1.
- **Regla propuesta** (sustituye a la cita y al 1.4 de `banco_documental.md`): «- **≈ 13 dB bajo la voz** (`MUSICA_OBJETIVO` en `documental.py`: de 12 a 14). `paso6_musica.py` lo mide y lo ajusta solo.»
- **Qué código la aplica**: `documental.py` y `paso6_musica.py`.

## 10. `base/preferencias.md`, texto por detrás de la persona (G012)

- **Hoy dice**: «**Cuánto**: 1–3 por vídeo, en el primer minuto y en el dato fuerte.»
- **Qué se ve ahora**: 13 de 71 vídeos lo llevan (motion 7 de 21, vlog 4 de 15, reto 2 de 7, dinámicos y documental ninguno), casi siempre en el gancho.
- **Regla propuesta** (sustituye a la cita): «**Cuánto**: 1–3 por vídeo, sobre todo en el gancho (así va en casi todos los 13 de 71 vídeos que lo llevan) y, fuera de él, solo en el dato más fuerte.»
- **Qué código la aplica**: `DETRAS`, sin cambios. Lo pidió Lucas y se queda; solo se precisa dónde.

## 11. El título (G019)

En las reglas no hay que tocar nada: `intros.md` ya dice que el título «sale por corte» y `preferencias.md` que ningún texto «se va 3 fotogramas antes del corte». El código no lo cumplía y ahora sí.
- **Refs**: `4-VPvXju2qI` 0:11,25 y dos de Alessio Pierucci (0:06,92 y 0:09,8). En `casa-creadores` v2 se ve el fallo en 0:25,83.
- **Qué código la aplica**: `Titulo` en `estudio/src/comun/Graficos.tsx` y `TITULO_AL_CORTE` en `paso3_plan.py`.

## Por decidir (Lucas)

Nada de esto se aplica ni se escribe como regla. El resto, por orden de valor, en `_repaso/PROPUESTAS.md`.

- **¿La música, bien así?** Antes, 21 dB bajo la voz sin estilo y 23,5 en motion; ahora, 16 y 17. Nadie la ha oído. Yo la dejaría: es lo que pidió, y `musica/` tiene los cuatro audios.
- **¿Saltos dentro de la toma a la misma escala?** Lo hacen 22 de 30 vídeos entre vlog y dinámicos. Choca con «falta algo de juego con zooms y cortes». Yo haría un A/B de un minuto antes de tocarlo.
- **¿Se arregla `casa-creadores` si se vuelve a sacar?** Lleva su propia copia del título, con el destello dentro, y un plano suelto de 8 fotogramas en 2:12,93.
- **Reino Selva**: tiene su nivel a mano, así que no se corrige. Si se quita ese `BASE` y se pone `MUSICA_OBJETIVO = (-16, -18)`, se ajustaría solo a lo que él pide. No lo he tocado: es su carpeta.
