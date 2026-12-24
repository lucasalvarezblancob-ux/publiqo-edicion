# banco — resultado (2026-12-24)

**Veredicto: SE QUEDA.** Es una herramienta de trabajo en local. No cambia nada de la skill ni de los vídeos de Lucas.

## Para Lucas, en dos líneas
Hay una copia de tu carpeta de edición con dos vídeos tuyos, para probar cada mejora sin tocar los de verdad.
Avisa sola si una mejora cambia algo que no tenía que cambiar, y saca trozos cortos para ver el antes y el después.

## Qué se ha hecho y dónde
Todo está en `Desktop\Horizontal\refs\repaso\banco\`. En la skill, nada: solo este archivo.
- La copia: `personal/`, `herramientas/`, `estudio/`, `out/reset-dopamina` y `out/casa-creadores`, con tres uniones (`.venv`, `node_modules` y la copia de la skill).
- `antes/`: el punto de partida de los dos vídeos, con sus sumas.
- `refrescar.sh` (pone el banco al día con la skill), `comparar.py` (dice qué ha cambiado) y `clip.py` (trozo corto con gráficos).
- `LEEME.md`: órdenes, tiempos, lo que falla y las trampas.

## Comprobado
| Qué | Resultado |
|---|---|
| `paso3_plan.py` en `reset-dopamina` | Corre. Plan y gráficos idénticos, byte a byte, a los de la v2 entregada |
| `paso3_plan.py` en `casa-creadores` | Corre. 41.944 fotogramas, como la v2; los 17 gráficos, en su mismo fotograma |
| `ver.py`, con y sin gráficos, en los dos | Bien. El tono de los gráficos no es fiel: para el color, `clip.py` |
| Clip con gráficos, `reset-dopamina`, 5 s | 50,3 dB de media frente a la v2 (mínimo 45,6) |
| Clip con gráficos, `casa-creadores`, 2,5 s | 39,0 dB de media frente a la v2 (mínimo 37,7), sin contar la X |
| `comparar.py` detecta cambios | 48 diferencias con un zoom lento de 0,005 y 10 con tres recursos cambiados; deshecho, IGUAL |
| Órdenes del LEEME | `refrescar.sh` y `comparar.py`, relanzadas al final tal como están escritas |

La carpeta `trabajo/` de casa-creadores estaba vacía. Se han rehecho la transcripción, las caras y las hojas de los 81 clips, la alineación y la voz.
Dos frases de la transcripción nueva se arreglaron a mano, solo en el banco (clips 0071 y 0072).

## Los cuatro filtros
No se aplican uno a uno: son para cambios de la skill y aquí no hay ninguno. La prueba del banco es la tabla de arriba.

## Lo que tienen que saber las otras unidades
- **`fallos`**: la X de «eliminado» (7:35 de casa-creadores) no sigue la cara. Con la skill de hoy cae en el cuello y el pecho; en la v2 iba torcida, pero más cerca.
  Lo calcula `seguir()` en `paso3_plan.py`. La causa no está mirada. Imagen: `banco/pruebas/banco/eliminado_arriba_banco_abajo_v2.jpg`.
- **`planos`**: los planos flojos del encargo eran de la **v1**. La v2 ya los quitó, sus minutos ya no valen y no queda vídeo de la v1. En el LEEME está cómo
  volver a ponerlos: muro, pista vacía y selfie, probado; natación y «maldad», sin probar. No hay registro visual de casa-creadores; las hojas, sí.
- **`fallos`** (giro falso de DJI): los originales con el giro mal siguen en `Desktop\D360`; el banco usa 7 copias corregidas.
- **Todas**: `refrescar.sh` antes de probar, y el clip de «antes» se saca antes de tocar el código.

## Sin comprobar
- Los cortes de dentro del clip 0072 frente a la v2.
- El render completo: no se ha lanzado en el banco.
- La música y los efectos de casa-creadores: solo está la voz.

## Fuera del banco
`paso1` se bajó solo su modelo de alinear voz (1,18 GB, `C:\Users\Lucas\.cache\torch\hub\checkpoints\model.pt`), porque ya no estaba en el disco. No se ha visto ningún otro archivo nuevo en las carpetas de Lucas.

## Cómo se deshace
Primero, quitar las tres uniones con `rmdir` (nunca `rm -rf`, que borraría lo de dentro): `herramientas\.venv`, `estudio\node_modules` y
`.claude\skills\edicion-horizontal`. Después se borra la carpeta `banco`. Las órdenes están al final del LEEME.
