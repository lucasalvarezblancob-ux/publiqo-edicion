# Ningún zoom que nadie haya pedido: texto para `documental.md` (2026-12-25)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/documental_sin-zoom-automatico.md`. **Sustituye a B2 y B3 de `para_redactar/sintesis_documental.md`.** Las citas son de la parte A de ese archivo,
no del `documental.md` de hoy.

Documental está aislado: no lleva id G y la base no cambia.

| Ajuste | Antes (y sigue así en los demás estilos) | Ahora en `documental.py` | Para volver a lo de antes |
|---|---|---|---|
| `RECURSO_PARTE`: segundos desde los que un recurso se parte solo | 3.2 | 0 (nunca) | 3.2 |
| `ABRE_SECCION`: escala del zoom hacia fuera con que abre un capítulo | 1.4 | 1.0 (ninguno) | 1.4 |

Los dos valen también en `ajustes.py` del creador, que manda sobre el estilo.
**La regla antigua, en una frase**: todo recurso de 3,2 s o más saltaba solo a ×1,25 a la mitad, y cada capítulo que empezaba con su cara abría con un zoom hacia fuera de 0,48 s.

## 1. § 6, último punto

- **Hoy dice**: «- **Un recurso de 3,2 s o más, el motor lo parte solo** (×1,0 → ×1,25) y aquí no se quiere (en 11 de 13 refs, 8 cortes así o menos en todo el vídeo). Se le pone zoom 1: `(ancla, clip, segundo, duración, (1.0, 1920, 1080))`.»
- **Qué se ve ahora**: en 11 de 13 refs (8 canales), 8 cortes de escala o menos en todo el vídeo:
  - `vZnMcN1fz_4` (BBC): 0 en 538 planos; 313 duran 3,2 s o más y ninguno se parte.
  - `1UAPjmFD6Go`, `rAUxjX23euE` y `uWallOyZvn0`: 0 sobre recurso. `wPWizlEtfKE`: 8 en 784. `_wBlfJuC9SM`: 3 en 486. `M3oT3-4sSOY`: 3 en 409.
  - Las otras dos son de AntsCanada (`7tZRasU_hYQ`, 81; `_tnYeNgIWfo`, 25). **B2 decía «siempre en la palabra» y no es así**: la ficha da cuatro motivos (el detalle que se nombra, una toma larga única, una acción
    que sigue, una reacción). Van a ×1,4–1,5 y vuelven a abrir.
- **Regla propuesta** (sustituye a la cita):

  «- **Un recurso va entero, dure lo que dure** (`RECURSO_PARTE = 0`; en 11 de 13 refs, 8 cortes de escala o menos en todo el vídeo). Ya no hace falta ponerle zoom 1.
  - Acercarse dentro de la misma toma es una decisión, con motivo: el detalle que se nombra, la acción que sigue o una reacción (AntsCanada, a ×1,4–1,5 y con vuelta). Se pide así:
    - donde toca, con la misma toma en dos trozos seguidos: `(ancla, [(clip, 14.2, 1.5), (clip, 15.7, 3.4, (1.4, cx, cy))])`;
    - a mitad del plano y a ×1,25, con `(None, cx, cy)`. Solo si dura 3,2 s o más.
  - Un recurso flojo se nota más entero: se busca otro, no se arregla con un zoom.»
- **Qué código la aplica**: `paso3_plan.py` (`RECURSO_PARTE`). Su lista final «planos > 5 s» cuenta aquí solo los recursos de más de 10 s, que es el tope de este mismo apartado.

## 2. § 3, el aviso de los capítulos

- **Hoy dice**: «**Ojo**: si un capítulo empieza con su cara, el motor abre con un zoom hacia fuera de 0,5 s; hoy se evita empezando el bloque con un recurso.»
- **Qué se ve ahora**: `uWallOyZvn0`, el único con alguien a pantalla completa, 13 apariciones y ningún zoom al entrar: sus dos golpes ×1,25 van en los giros, y en seco. Casual Geographic ×4, 260 apariciones y ningún zoom.
- **Regla propuesta** (sustituye a la cita): «Tampoco al abrir capítulo (`ABRE_SECCION = 1.0`): empieza quieto.»
- **Qué código la aplica**: `dinamica.py` (`ABRE_SECCION`).

## 3. «Qué NO se hereda de la base dinámica», primer punto

- **Hoy dice**: «(aquí, `ESCALAS = [1.0]`; `Z_FUERTE` ×1,25 solo en el giro), y el corte de escala a la mitad de un recurso largo.»
- **Regla propuesta** (sustituye a la cita): «(aquí, `ESCALAS = [1.0]`; `Z_FUERTE` ×1,25 solo en el giro), el zoom hacia fuera al abrir capítulo (`ABRE_SECCION`) y el corte de escala a la mitad de un recurso largo (`RECURSO_PARTE`).»
- **Qué código la aplica**: los dos ajustes.

## Para que casen los números

`paso3_plan.py` cita ya **§ 2** (cada clip una vez) y **§ 5** (el recurso entra con la frase), que son los del texto nuevo. Hasta que se pase la parte A, en el `documental.md` de hoy son § 5 bis y § 3.

## Por decidir (Lucas)

Nada. No toca ninguna frase suya: la del corte hacia el sujeto (`alimentacion`, 2026-11-17) sigue igual en los demás estilos, y aquí también cuando se pide.
