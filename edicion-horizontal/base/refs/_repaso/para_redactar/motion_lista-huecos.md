# Las listas enseñan sus huecos y no se recolocan: texto para `motion.md` (2026-12-24)

Para quien redacta en el Mac. El código ya está cambiado y probado en la copia de la skill; aquí va solo el texto. Las pruebas, en
`_repaso/resultados/motion_lista-huecos.md`. Motion está aislado: no va a la base ni lleva id G.

**Sustituye a B3 y B4 de `para_redactar/sintesis_motion.md`.** Se escribieron antes de aplicar la mejora: les faltaban la barra gris, los logos
dentro de la fila y el adelanto medido.

Todo es de `base/refs/estudio/estilos/motion.md`.

## 1. § 2.1, excepciones medidas

- **Hoy dice**: «la fila de lista **sube 0,75 de su alto** con desenfoque 25 → 0 y tarda ≈26 f.»
- **Qué se ve ahora**: eso es la lista sin huecos (tira 11). Con el hueco puesto, la fila no se mueve: se llena en su sitio.
- **Regla propuesta** (sustituye a la cita): «la fila de lista **sin huecos** sube 0,75 de su alto con desenfoque 25 → 0 y tarda ≈26 f; **con huecos** (lo de serie) no se mueve: se llena en 8 f.»
- **Qué código la aplica**: `Motion.tsx` → `Lista`.

## 2. § 2.4, listas

- **Hoy dice**: «- listas: de −0,4 a −1,1 s, para que la fila esté puesta al decirla (`motion_plan.py` adelanta 0,9 s cada `en`);»
- **Qué se ve ahora**: con el hueco ya puesto, el texto sale de 0,05 a 0,36 s antes de su palabra. Medido a 1 fotograma contra la transcripción:
  - `CCUSpJkAfgU` 0:37–0:42: 0,10 · 0,10 · 0,18 · 0,19 s en cuatro de sus cinco filas (en «How to use it» no está claro con qué palabra va).
  - `KFRyal9l72o` 34:44–34:45: 0,05 · 0,11 s.
  - `M_1IGXSQX_g` 1:50–1:52: 0,19 · 0,22 · 0,09 s.
  - `eSKtElOffVU` 2:13: 0,36 s.
  - Sin huecos se confirma lo de hoy (`DBdC5Y5vNuo` 1,0 s; `wiGnEnTsihc` 0,6–1,2, según las fichas).
- **Regla propuesta** (sustituye a la cita): «- listas: con los huecos puestos, 0,2 s antes; sin huecos, de −0,4 a −1,1 s (`motion_plan.py`: 0,9 s);»
- **Qué código la aplica**: `motion_plan.py` (`ADELANTO_HUECO`, `ADELANTO_LISTA`). `timing_textos.py` cuenta con lo mismo.

## 3. § 5, fila `lista`, qué hace

- **Hoy dice**: «se construye fila a fila, cada una subiendo; el bloque se recentra (tira 11)»
- **Qué se ve ahora**: 6 refs de 4 canales ponen el sitio antes que el contenido, miradas otra vez a varios fotogramas por segundo:
  - `CCUSpJkAfgU` 0:36,7: cinco filas con su número y una barra gris donde irá el texto.
  - `eSKtElOffVU` 2:11,4: tres cápsulas con número y barra gris; el icono de la app ocupa el sitio del número al decirlo.
  - `R9HLtrNlRj4` 5:16,6: tres pistas vacías, ≈1 s antes de que se llene una.
  - `KFRyal9l72o` 34:43,05: tres cajas de línea discontinua del ancho de su texto.
  - `TnTu1QWaWc0` 19:14,25: ocho casillas discontinuas desde el corte.
  - `M_1IGXSQX_g` 1:48,3: cuatro cajas discontinuas, ≈2,3 s antes de la primera.
  - `eSKtElOffVU` pone el matiz: huecos cuando se anuncia cuántas cosas vienen; si el proceso se descubre, no.
  - `2drvLH-3o0Q` 5:45,4 **no es un hueco**: las filas salen ya con su texto y se marcan al decirlas. `wiGnEnTsihc` 3:35 no enseña huecos; solo respalda que lo ya puesto no se recoloca.
- **Regla propuesta** (sustituye a la cita): «todas las filas en su sitio desde el primer fotograma, vacías (contorno, casilla o número y una barra donde irá el texto, en gris), y cada una se llena en su palabra **sin que nada se mueva** (`MOTION_LISTA_HUECOS`). `"huecos": False` si la gracia es no saber cuántas vienen: ahí sube fila a fila y el bloque se recentra (tira 11)»
- **Qué código la aplica**: `Motion.tsx` → `Lista`; `motion_plan.py` → `huecos`.
- **Ajuste**: `MOTION_LISTA_HUECOS`, antes `False`, ahora `True`, en `estilos/motion.py`. En `motion_plan.py` el valor de serie sigue siendo `False`.

## 4. § 5, fila `lista`, datos

- **Hoy dice**: «`filas`, `en` (un ancla por fila: entra 0,9 s antes; si la lista entra con el corte, la primera llega ya subiendo)»
- **Qué se ve ahora**: el logo va dentro de su fila (`eSKtElOffVU` 2:13). En `reset-dopamina` 1:32 iban en una hilera aparte, que se recolocaba con cada uno y obligaba a la lista a ser más pequeña.
- **Regla propuesta** (sustituye a la cita): «`filas` (texto, o `{"txt", "logos": [{"img", "en"}]}`: **los logos de lo que se nombra van dentro de su fila**, a la derecha y a color, cada uno en su palabra; sin `en`, con su fila), `en` (un ancla por fila: entra 0,2 s antes, o 0,9 sin huecos), `huecos`»
- **Qué código la aplica**: `motion_plan.py` (`logos`) y `Motion.tsx` → `Lista`. Es una opción por pieza, sin ajuste: quien no la pone, no nota nada.
- **Cuidado que hay que dejar escrito**: la fila más larga, con sus logos, manda en el ancho de todas y no se parte. Con 4 logos y «Redes sociales», `tam` 0,052 entra en la zona de una `tarjeta`. Se mira con `ver.py`.

## Por decidir (no se pasa como regla)

- **Resaltar la fila de la que habla**: Matt Penny tiñe la fila actual y apaga las ya dichas (`CCUSpJkAfgU` 0:38). Es de un solo canal; para apagar ya existe `"atenuar"`.
- **Los ✓ de la lista «Fuera»**: marcan en bueno lo que hay que quitar. Es otra mejora (`lista-quitar`) y aquí no se ha tocado.
