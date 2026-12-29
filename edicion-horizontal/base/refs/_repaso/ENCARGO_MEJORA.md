# Encargo: aplicar una mejora y demostrar que mejora

**Los cuatro filtros** (Lucas: «que siempre sea algo que vaya mejor»). Solo se queda si cumple TODOS:
1. La respaldan ≥ 3 referencias de ≥ 2 canales, o una corrección escrita de Lucas.
2. El **antes/después con sus brutos** sale mejor, mirado a tamaño real y también en movimiento (fotogramas seguidos: un temblor no se ve en una foto).
3. No contradice nada que él haya aprobado o corregido (`preferencias.md`, los estilos, `personal/*/preferencias.md`, `out/REGISTRO.md`).
4. Se puede deshacer: si cambia cómo sale un vídeo, es un ajuste con nombre, y con el valor de antes sale **lo de antes**. El bloque de `CAMBIOS_GLOBALES.md` lo escribe el Mac con tus datos.

Si algo no se cumple, **se deshacen los archivos** (`git checkout -- <archivos>`) y queda como propuesta con lo que has visto. Eso también es terminar bien la unidad.

**Cómo**: lee el código antes de tocarlo; reutiliza lo que hay; el cambio, lo más pequeño que resuelva el problema; mismo estilo de código y comentarios en español. La regla
la redacta el Mac: déjale el texto en `_repaso/para_redactar/<unidad>.md` (formato de `NORMAS.md`). Si añades un aviso, mide cuántos
avisos falsos da con los dos vídeos del banco: un aviso que casi siempre se equivoca deja de leerse.

**Banco de pruebas**: `Desktop\Horizontal\refs\repaso\banco\` (lo prepara la unidad `banco`; lee su `LEEME.md`). Antes de probar, copia ahí las herramientas de la copia de la skill.
No renderices un vídeo entero: tramos de 5–20 s que enseñen el cambio, y los fotogramas con `ver.py`.

**Entrega**: `_repaso/resultados/<unidad>.md`: qué se ha cambiado y dónde, los cuatro filtros uno a uno con su prueba, rutas del antes y el después (en `refs/repaso/banco/pruebas/<unidad>/`,
no en el repo), cómo se deshace, y veredicto **SE QUEDA** o **PROPUESTA**. Lo mismo, contado en dos líneas para Lucas, sin palabras técnicas.

---
## Unidad `banco`
Prepara `refs/repaso/banco/` con la misma forma que la carpeta de edición: `personal/` (copia), `herramientas/` (copia de la de la skill nueva; el `.venv`, con una unión `mklink /J`),
`estudio/` (copia de `Desktop\Horizontal\estudio` sin `node_modules` ni builds, con una unión a su `node_modules`, y `src/comun` de la skill nueva), y `out/reset-dopamina` y
`out/casa-creadores` (copia con sus `trabajo/`; los brutos se leen de donde están). Comprueba que `paso3_plan.py` corre en los dos y guarda su salida y sus JSON en
`banco/antes/` como punto de partida: es lo que dirá si algo ha cambiado sin querer. Prueba un fotograma con `ver.py` y un tramo corto con gráficos. Escribe
`banco/LEEME.md`: órdenes exactas que funcionan, tiempos y lo que falla. Si a un proyecto le falta algo que ya no existe (carpeta `trabajo/` vacía, LUT), rehaz lo necesario o dilo.
CUIDADO: una unión se quita con `rmdir`, nunca con `rm -rf`, que borraría lo de dentro.

## Unidad `banco_documental`
El estilo documental nunca se ha probado. Monta en `refs/repaso/banco/out/documental-prueba/` una pieza de **60–90 s** con material que ya esté en el ordenador: alguien hablando a cámara de
`bruto/reset-dopamina` o `bruto/motion-banco` y planos de `Desktop\D360` como recurso (solo leer; el archivo de Reino Selva está en un disco que no está conectado). Tiene que contar algo que se entienda:
elige frases que casen con los planos que hay o usa una voz ya grabada en D360 que hable de lo que se ve. Dos versiones con las MISMAS frases: **A**, con el `documental.md` y `.py` de `origin/main`; **B**, con lo que sale de `NOTAS_documental.md`. Compáralas con 2 referencias en los mismos
momentos (apertura, secuencia de recurso, dato, giro, cierre). Apunta cada sitio en que tuviste que decidir sin que el estilo lo dijera: eso es lo que le falta. Resultado en `resultados/banco_documental.md`,
con las rutas de A y B, para que Lucas las vea. Es solo una prueba en local: no se entrega ni se publica.

## Unidad `fallos`
Fallos apuntados en `Desktop\Horizontal\out\casa-creadores\ERRORES_Y_DECISIONES.md` y `REVISION.md`: comprueba **uno a uno** cuáles siguen en la skill nueva y arregla los que sigan:
`dinamica.py` no pone cortes de escala en las piezas V; `FUERTES` sin golpe y sin aviso; botón `b02.mp3` mudo; `comprobar_voz.py` con ratio inútil en piezas V; `vigilante.py`
mata procesos que trabajan con la GPU; `render_vivo()` y `timeout`; textos secundarios al 1,5–2 % del alto (ilegibles en el móvil); el giro falso de los metadatos de DJI. Cada uno con su prueba.

## Unidad `planos`
Que no se cuelen planos que no aportan. Hoy `planos_vacios.py` se salta todos los recursos (`if v["b"]: continue`), da por bueno casi todo lo que tiene una cara, y el registro visual
(`ENCARGO_REGISTRO_VISUAL.md`) puntúa claridad y estabilidad, pero no pregunta **qué aporta**. Con lo visto en las fichas (`planos`, `planos_vacios`, `humor`):
- campo `aporta` en el registro visual (qué cuenta ese trozo: acción, reacción, sitio, dato, gracia, nada) y cómo se elige con él;
- `planos_vacios.py` revisa también recursos y planos con cara, y los planos repetidos; excepción **con motivo** para lo gracioso y para cuando el sitio es el tema;
- la regla de criterio para `preferencias.md` (texto para el Mac): qué se comprueba antes de poner un recurso. El cambio de `ENCARGO_REGISTRO_VISUAL.md`, igual: pruébalo en el banco y pásaselo.
Prueba con `casa-creadores`: tiene que cazar la pista vacía (13:08), el muro sobre «la casa principal» (0:48), la media cara con pared (17:30), el barrido (19:20) y los repetidos
(natación ×3, mesa ×3), con **menos** avisos falsos que los ~13 de antes en el recorrido de la casa. Los registros visuales viejos no llevan el campo: que siga funcionando sin él.

## Unidad `global`
Con las notas de los cinco grupos: lo que se repite en **varios estilos** y la base no hace o hace peor (letras, texto detrás de la persona, música, zooms, humor, ritmo, y lo que nadie ha
pedido pero se ve). Máximo 5 cambios, los que más se noten, cada uno con sus cuatro filtros. El resto, a `_repaso/PROPUESTAS.md`, ordenado por valor. Añade ahí las `aplicar: false` de cada grupo.

## Unidad `redaccion`
Lo que haya en `_repaso/para_redactar/` tiene que estar en la skill. Mira qué ha escrito ya el Mac (`_repaso/REDACTADO.md` y `git log`). Si falta algo y el Mac lleva más de 12 h sin subir nada
(`git log -1 --format=%cd origin/segunda-pasada-mac`), escríbelo **tú**, aquí sí en los `.md` de reglas, con su forma de escribir, y apúntalo en `REDACTADO.md` como «borrador de Windows, por repasar en
el Mac». Comprueba que cada regla tiene su código y cada código su regla, y que `CAMBIOS_GLOBALES.md` se lee bien con `deshacer_cambio.py`.

## Unidad `regresion`
Que no se ha roto nada: `paso3_plan.py` en los dos vídeos del banco con cada cambio en su valor de antes tiene que dar lo de `banco/antes/`; con los cambios puestos, explica cada diferencia.
Los estilos `reto`, `vlog`, `documental` y `motion` cargan sin error. Compila `estudio/`. Relee entero lo cambiado (`git diff origin/main`) como si fuera de otro: reglas que se contradicen, repetidas o que nadie usa.
Lo que no convenza se quita. Deja `git diff --stat` en el resultado.

## Unidad `informe`
`_repaso/INFORME.md`, para que Lucas lo lea en 10 minutos en el móvil: 1) lo más importante en 8 líneas; 2) qué se ha cambiado, con su antes/después y cómo se quita; 3) qué se ha aprendido de cada
estilo; 4) propuestas que tiene que decidir él (como mucho 10, con lo que tú harías); 5) vídeos que no se pudieron ver o se vieron a medias y unidades apartadas (`refs/repaso/_sistema/ESTADO.md`);
6) qué falta para pasarlo a la skill de verdad. Frases normales, sin nombres de función. Nada se da por bueno si no se ha comprobado. El resumen de esta unidad va también en `resultados/informe.md`.
