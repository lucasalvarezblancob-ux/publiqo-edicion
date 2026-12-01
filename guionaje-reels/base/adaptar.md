# Analizar reels y adaptarlos

> Estándar de `guionaje-reels`. Para "adapta este reel", "analiza este viral", "te paso estos vídeos para que veas la
> estructura". Lo que se aprende de una tanda mejora el estándar (modo autor) o las referencias locales.

## 1. Analizar un reel

1. **Bajar y preparar** (link de Instagram, TikTok o YouTube, o un archivo):
   `bash <skill>/scripts/analizar.sh "<link o archivo>" [<carpeta>]`
   Por defecto deja todo en `$GUIONAJE_DIR/videos/<id>/` (`~/Documents/Guionaje/videos/<id>/`): `video.mp4`,
   `info.json` (likes, comentarios, descripción, autor; las visitas y los seguidores suelen venir vacíos),
   `transcripcion.txt` y `palabras.json` (tiempos por palabra), `cortes.txt` (instante de cada corte), `datos.json`
   (duración, nº de planos, s/plano, palabras/s), `gancho.jpg` (los 3 primeros segundos cada 0,25 s) y `hoja.jpg` (un
   fotograma por segundo). Necesita `yt-dlp`, `ffmpeg` y `whisper-cli` (el modelo lo busca o lo baja la primera vez).
2. **Mirar**: `gancho.jpg` y `hoja.jpg` (con la herramienta de leer imágenes) para el visual, el texto en pantalla y los
   planos; la transcripción para la voz. Si el reel no tiene voz, el guion es el texto en pantalla: léelo de las hojas
   (y saca más fotogramas con `ffmpeg -ss <t> -frames:v 1` donde cambie).
3. **Visitas y seguidores**: si `info.json` no los trae y hacen falta (para el multiplicador visitas/seguidores, que dice
   cuánto se salió de lo normal), pídelos a quien te pasa el reel o míralos en el navegador si hay uno conectado. Si
   no, déjalos en `null`; los likes sirven de pista.
4. **Ficha**: `fichas/<id>.json` con el esquema de abajo. Lo que importa no es el resumen, es el **porqué**: qué hace
   cada bloque para que la gente siga viendo.
5. **Índice**: una fila en `referencias/INDICE.md` (modo autor: `<skill>/base/referencias/`; local:
   `$GUIONAJE_DIR/referencias/`).

### Esquema de la ficha

```json
{
  "id": "código del reel", "url": "", "plataforma": "instagram|tiktok|youtube",
  "creador": "@", "nicho": "fitness|finanzas|cocina|…", "idioma": "es-ES|es-LATAM|en|…",
  "seguidores": null, "visitas": null, "likes": 0, "comentarios": 0, "multiplicador": null,
  "duracion_s": 0, "planos": 0, "s_por_plano": 0, "palabras_s": 0,
  "formato": "formato de formatos.md (o uno nuevo, descrito)",
  "idea": "la idea en una frase",
  "gancho": {
    "voz": "literal", "texto_pantalla": "literal", "visual": "qué se ve en el fotograma 0",
    "pull": "tabú|oscuro|contradicción|prueba", "formula": "nº o nombre de ganchos.md, o nueva"
  },
  "guion": [{"t": "0.0–2.1", "voz": "literal", "texto_pantalla": "", "plano": "qué se ve"}],
  "estructura": [{"bloque": "", "t": "", "funcion": "qué hace este bloque para retener"}],
  "mecanismos": [{"momento": "t · qué", "mecanismo": "bucle abierto|identificación|…", "explicacion": ""}],
  "cierre": {"remate": "", "cta": "", "bucle": false},
  "musica": "", "caption": "", "cta_caption": "",
  "plantilla": "la estructura con huecos, lista para otro tema",
  "adaptaciones": {"<creador>": {"guion": "…", "fecha": "AAAA-MM-DD"}}
}
```

Las fichas de 2026-11-07 (voz en off de fitness/lifestyle) tienen un esquema anterior (`guion_original`,
`guion_lucas`, `notas_edit`…): se leen igual.

## 2. Adaptar al creador

1. Saca de la ficha la **estructura** (bloques y su función), el **mecanismo** del gancho y del cierre, y el ritmo.
2. Busca en la vida y el nicho del creador **lo equivalente**: su etiqueta que choca, su comentario repetido, su antes y
   después, su test. Si no tiene nada equivalente y creíble, dilo: esa estructura no es para él (o necesita otro tema).
3. Escribe con **sus palabras**: misma estructura y mismos tiempos aproximados, frases nuevas. Nunca copiar frases ni
   chistes literales del original salvo que pida un **calco** (entonces literal, cambiando solo lo que sea suyo, y
   avisando de que es un calco).
4. Entrega como cualquier guion (`entrega.md`) y añade arriba: reel original (link), qué se conserva (estructura,
   mecanismo) y qué cambia. Apunta la adaptación en `adaptaciones` de la ficha.

## 3. Tanda (muchos reels a la vez)

Cuando pasan muchos vídeos (links o archivos, de uno o varios nichos):
1. **Lista** de todos con su id. Los que ya tienen ficha no se repiten (salvo que lo pidan).
2. **Análisis en paralelo** con subagentes, de 3 en 3 o de 5 en 5 según cuántos sean: a cada uno, una lista de reels,
   la orden de cargar la skill `guionaje-reels`, leer este archivo y `ganchos.md`/`formatos.md`, correr `analizar.sh`,
   mirar las hojas, y **escribir solo sus fichas** (nada del índice ni del estándar). Devuelve una línea por reel:
   id, formato, gancho, mecanismo principal, y cualquier patrón que no esté en `formatos.md` o `ganchos.md`.
3. **El orquestador** revisa 2–3 fichas al azar (si están flojas, se rehacen), añade todas las filas al `INDICE.md` y
   escribe los **patrones de la tanda** (abajo).
4. **Patrones**: qué se repite en los que más se salieron de lo normal (multiplicador alto) frente a los demás: tipo de
   gancho, duración, formato, ritmo, cierre, uso del texto. Por nicho y, aparte, lo que se repite **en varios nichos**
   (eso es lo valioso: vale para cualquiera).
5. **Al estándar** (modo autor), solo lo que tenga apoyo en varias referencias:
   - patrón general → `principios.md`, `ganchos.md` (fórmula nueva con 2–3 ejemplos) o `formatos.md` (formato nuevo con
     estructura por segundos), citando las ids;
   - lo de un solo nicho → `nichos/<nicho>.md`;
   - si contradice algo que ya estaba, se sustituye y se dice por qué (con qué referencias).
   Enséñale a quien te pasó los vídeos un resumen corto de lo aprendido antes de publicarlo, y publícalo (`SKILL.md` § 5).
6. Los vídeos se quedan en `$GUIONAJE_DIR/videos/` (caché local; nunca en git). Al acabar, pregunta si los borra.
