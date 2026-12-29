# musica-objetivo — resultado (2026-12-25)

**Veredicto: SE QUEDA.** Es un mensaje: ningún vídeo suena distinto. Sin commit: lo hace el sistema.

## Para Lucas, en dos líneas
Pediste la música de los retos unos 10 dB por debajo de la voz y salía a 16, y el programa decía que estaba bien. Ahora sabe lo que pide cada estilo, avisa si se pasa o se queda corto y dice qué número poner.
Escucha `reto_con_aviso.m4a` (como salía) y `reto_en_su_sitio.m4a` (como la pediste): 26 s de tu vídeo de la dopamina.

## Qué se ha cambiado y dónde
- `plantilla/herramientas/montaje/paso6_musica.py`: el mensaje del final compara con `MUSICA_OBJETIVO`. Si se aparta más de 2 dB, una línea más: `AVISO: la música queda baja: a -16.2 dB de la voz, y aquí va de -9 a -12. Pon "BASE": -13.3 en NIVELES de plan.py (ahora, -19) y repite este paso`.
- `base/refs/dinamicos/estilos/reto.py`: `MUSICA_OBJETIVO = (-9, -12)`. `vlog.py`: `(-13, -15)`; viaje usa el mismo. Sin él, el de siempre, de −14 a −17.
- `plantilla/herramientas/montaje/comun.py` y `plantilla/personal/_plantilla/ajustes.py`: si un creador pone su propio nivel de música, el objetivo del estilo no se le aplica.

**Distinto de lo que pedía la mejora:** los dos últimos archivos no estaban en la lista. Sin ese cambio, a un vlog de Reino Selva se le pediría subir la música, y él la quiere a 16–18 dB (`personal/reinoselva/preferencias.md`).

El texto de la regla está en `para_redactar/reto_musica-objetivo.md` y sustituye a B3 de `sintesis_reto.md`.

## Los cuatro filtros

**1. Respaldo: sí.** Lo decidió Lucas por escrito el 2026-11-24 (`reto.md`, Decisiones 1 y 5): «~10 dB bajo la voz», a comprobar en el banco. Y 3 refs de 3 canales: Plex `kLwVAYDdMeI`, 10–11 dB; Jesse James West `11WwqobM_RE`, 11,8; MrBeast `gTKS8SAwUzE` (1:03–6:23), 8,9. No las he vuelto a medir: salen de las notas de reto.

**2. Sale mejor: sí.** Con sus brutos, cada caso con el mismo montaje:

| Vídeo y niveles | Música respecto a la voz | Antes decía | Ahora dice |
|---|---|---|---|
| `reset-dopamina`, reto con el nivel viejo (−19) | −16,2 dB | objetivo −14 a −17: bien | **AVISO, pon −13,3** |
| `reset-dopamina`, reto de ahora (−13,5) | −10,7 | objetivo −14 a −17 | objetivo −9 a −12, sin aviso |
| `reset-dopamina`, vlog con el nivel viejo (−22) | −19,0 | objetivo −14 a −17 | **AVISO, pon −17,0** |
| `casa-creadores`, vlog con el nivel viejo (−22) | −18,9 | objetivo −14 a −17 | **AVISO, pon −17,1** |
| `casa-creadores`, vlog de ahora (−17) | −14,6 | objetivo −14 a −17: bien | objetivo −13 a −15, sin aviso |

El número que propone acierta. Lo puse en 4 casos y en los 4 quedó dentro, a 0,7 dB del centro como mucho: reto −10,5; vlog con la música muy alta, de −6,2 a −14,0; sin estilo, −15,8; motion, −16,2.

**3. No contradice nada: sí.** El vídeo que Lucas aprobó (`reset-dopamina` v2, −16,6) no avisa. El nivel propio de un creador manda sobre el estilo.

**4. Se deshace: sí.** Se quita la línea `MUSICA_OBJETIVO` del estilo y vuelve el objetivo de siempre. Para quitar todo el código, desde `edicion-horizontal/`:
`git checkout -- plantilla/herramientas/montaje/{paso6_musica,comun}.py plantilla/personal/_plantilla/ajustes.py base/refs/dinamicos/estilos/{reto,vlog}.py`
- Música, mezcla y audio final idénticos byte a byte con el código de antes y el de ahora en 5 casos: `reset-dopamina` aprobado, con reto viejo y con reto nuevo; `casa-creadores` entero, y la prueba del documental.
- El plan de montaje (`video.json`) de los dos vídeos del banco, idéntico.
- Probado sin estilo y con los 5 que cargan, con 2 creadores: lo único que cambia en los ajustes es `MUSICA_OBJETIVO`.

## Avisos falsos
- En los dos vídeos del banco, tal como están: **ninguno**.
- **Motion con su nivel de serie (−27) avisa siempre** con la voz de Lucas: queda a −23,5. En el preajuste `camara` tiene razón (pide 10–17). En `pantalla` no (pide 19–26): ahí va `MUSICA_OBJETIVO = (-19, -26)` en el plan, y ya no avisa. Está en el texto para el Mac.
- **Sin estilo también avisa** con la voz de Lucas (−20,9), y con razón: la regla de la base pide 14–17.

## Para otra unidad (no lo he tocado: esta mejora no cambia niveles)
Los estilos que no pasaron por la calibración del 25 de diciembre dejan la música más baja de lo que dicen:

| Estilo | Nivel de serie | Lo que dice su texto | Lo que sale | Con qué nivel saldría |
|---|---|---|---|---|
| documental | −21,5 | ≈ 13 dB bajo la voz | 16,8 (la prueba de 81 s) | ≈ −17,7 |
| motion | −27 | ≈ 18,5 | 23,5 (`reset-dopamina`) | ≈ −22 |
| base, sin estilo | −24 | 14–17 | 20,9 (`reset-dopamina`) | ≈ −18,6 |

- Documental no avisa: 16,8 entra en el objetivo de siempre. No le he puesto el suyo (−12 a −14) porque avisaría en todos sus vídeos hasta que se cambie el nivel. Las dos cosas van juntas.
- El de la base depende de la voz: con la de Ramón, el mismo −24 daba 13. Por eso conviene fiarse del aviso y no de un número fijo.

## Dudas
- **Nadie ha oído los dos audios.** Los niveles están medidos.
- **La medida cuenta los silencios puestos a propósito** dentro de una ventana, así que sale algo más baja. En la prueba del documental, con 3 huecos, son unos 0,4 dB (calculado). Haría falta tener callada más de la mitad de la música para llegar a un aviso falso desde el centro.
- **El nivel de Reino Selva no lo he podido probar con su voz**, porque sus vídeos no están aquí. Solo he comprobado que ya no se le aplica el objetivo del estilo.

## Dónde está
En `Desktop\Horizontal\refs\repaso\banco\pruebas\musica-objetivo\`: los dos audios, `salidas\` (lo que escribe el programa en cada caso, antes y ahora, con las sumas de los archivos) y `programas\`. El banco tiene ya el código nuevo.
