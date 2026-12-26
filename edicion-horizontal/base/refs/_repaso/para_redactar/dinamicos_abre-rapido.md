# Abrir de golpe: texto para `CONTEXTO.md`, `preferencias.md` y `SKILL.md` (2026-12-26)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/dinamicos_abre-rapido.md`. **Sustituye a B4 de `para_redactar/sintesis_dinamicos.md`.**

Alcance global, sin id G: funciona en cualquier estilo, pero sin pedirlo no cambia nada.

| Ajuste | Antes | Ahora | Para volver a lo de antes |
|---|---|---|---|
| `ABRE` en `plan.py` | no existía | vacía; solo si se pide | quitar la línea |

**La regla antigua, en una frase**: el zoom hacia fuera solo salía al empezar un capítulo y sobre quien habla.

## 1. `base/refs/dinamicos/CONTEXTO.md`, receta 4 («Zoom animado, con cuentagotas»)

- **Hoy dice**: «Zoom-out de 12 f al abrir sección.»
- **Qué se ve ahora**: 4 de 15 refs de dinámicos y 2 de reto, 6 canales. Medido a 1 fotograma:
  - `t_Y973V_XiA` 21:51,60 (×1,47 → ×1 en 0,56 s) · `H60gIOBl-PM` 1:26,07 (×2,2, 0,8 s) · `25cCk0oNb5E` 21:38,42 (×1,74, 1,0 s) · `zViswHE1zTo` 0:00,00 (×1,18, 0,4 s).
  - `11WwqobM_RE` 13:59,44 (×2, 0,47 s) · `gTKS8SAwUzE` 5:19,0 (×7,5, 1,2 s).
  - Ninguna arranca de golpe: todas salen despacio y casi todas frenan al llegar.
- **Regla propuesta** (sustituye a la cita): «Zoom-out de 12 f al abrir sección. Para descubrir quién más está o dónde, `ABRE`: de ×1,6–1,8 a ×1,0 en 0,4–1,2 s, saliendo y frenando suave (6 refs, 6 canales).»
- **Qué código la aplica**: `ABRE` en `paso3_plan.py`; la curva, en `dinamica.py`.

## 2. `base/preferencias.md`, «Ritmo, cortes y zooms», «Dinamismo con juego de escala» (≈ 110)

- **Hoy dice**: «lo elegido a mano va en
  `FUERTES` y `ENTRADAS` de `plan.py`;»
- **Regla propuesta** (sustituye a la cita): «lo elegido a mano va en `FUERTES`, `ENTRADAS` y `ABRE` de `plan.py`;»
- **Regla propuesta** (viñeta nueva, detrás de esa):

  «- **Abrir para descubrir** (`ABRE`): el plano nace cerrado en una cara o una cosa y se abre hasta enseñar lo que la rodea: de la botella a los dos que se la juegan, de quien se lo piensa a los que le miran.
    - Solo si al abrir aparece algo que cuenta: otra persona, el sitio, el premio. Si no, el plano va entero.
    - En un corte a otra toma, o donde acaba un golpe de `REACCIONES` o `FUERTES`. Nunca a mitad de una toma a ×1,0.
    - Lo de cerca, hacia el centro del plano: lo que está en un borde nace descentrado.
    - Mejor con la cámara quieta: si ya se mueve, se nota menos.
    - Nunca en un momento serio ni a menos de 1 s de otro golpe.
    - Se mira con `ver.py` en el primer fotograma y al acabar de abrirse.»
- **Por qué**: sitúa sin gastar un plano de situación, y quita el salto con que se salía de un golpe.
- **Qué código la aplica**: `paso3_plan.py`. No la pone si no cabe y dice por qué. Avisa con `AVISO ABRE` si lo de cerca nace muy a un lado.

## 3. `SKILL.md`, paso 4 (texto de `vlog_golpe-reaccion.md` § 4)

- **Hoy dice** (texto propuesto allí): «`REACCIONES`: golpe a la cara que calla, sin frase)»
- **Regla propuesta** (sustituye a la cita): «`REACCIONES`: golpe a la cara que calla, sin frase; `ABRE`: nace cerrado y se abre para descubrir)»
- **Qué código la aplica**: `paso3_plan.py`.

## Por decidir (Lucas)

- **¿Cuántas por vídeo?** Yo pondría de 2 a 4. No hay un vídeo entero montado con ellas.
- **¿La misma curva al abrir capítulo?** Hoy va de ×1,4 a ×1,0 en 0,48 s y arranca de golpe; ninguna ref lo hace así. Con la curva nueva saldría más suave y sin temblor, pero cambia todos los vídeos con capítulos. Yo lo haría, con su antes/después y un id G.
