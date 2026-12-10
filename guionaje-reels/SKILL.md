---
name: guionaje-reels
description: Guiones de reels y vídeos cortos verticales (Instagram Reels, TikTok, Shorts) para cualquier creador y cualquier nicho. Propone ideas con su gancho, escribe el guion completo (gancho de voz, texto en pantalla y visual, cuerpo, cierre y qué plano va en cada frase) en cualquier formato (voz en off, hablando a cámara, texto + música, storytelling, lista, narrador, sketch, montaje de vida, colaboración con marca), analiza reels de otros creadores (link o vídeo) y los adapta al creador, y aprende de cada corrección. Carga el contexto de un creador (perfil, tono, coletillas, lo que está viviendo) para escribir como él. Úsala SIEMPRE que pidan un guion, un gancho, ideas de reels, "qué subo", "escríbeme un reel sobre…", "adapta este reel", "analiza estos vídeos", "estructura de este viral", "carga el contexto de <creador>", o corrijan un guion. Para editar el vídeo, edicion-reels; para vídeo horizontal largo, edicion-horizontal.
---

# Guionaje de reels

Escribir reels que se ven hasta el final. La skill es el **estándar** (lo que funciona en cualquier nicho, aprendido de
reels analizados y de las correcciones de su autor) y cada **creador** le añade su contexto en local.

## 0. Dónde está cada cosa y quién cambia qué

- `<skill>` = esta carpeta (enlace a `~/Projects/skills/guionaje-reels` o, en la copia pública, a
  `~/Projects/publiqo-edicion/guionaje-reels`). **Solo lectura** salvo modo autor. Lleva:
  - **`base/estructura.md`: el esqueleto de un reel viral** (idea → scroll stopper + premisa → necesidad → valor en
    entregas con re-ganchos → cierre → CTA), sus variantes, el diagnóstico con la curva de retención y lo que no está
    claro. Es el centro de la skill: sale del análisis de 52 reels de creadores que enseñan viralidad.
  - `base/principios.md`: reglas para cualquier bloque (retención, un hilo, ritmo, duración, enseñar, serie) + checklist.
  - `base/ganchos.md`: scroll stopper (claridad + recurso, 7 estímulos, ganchos visuales), premisa, 20+ fórmulas
    probadas con cifras y lo que no funciona.
  - `base/formatos.md`: cada formato con su estructura por segundos y su plantilla (A: del análisis; B: voz en off,
    cámara, b-roll).
  - `base/ideas.md`: cómo proponer ideas. `base/adaptar.md`: cómo analizar un reel ajeno y adaptarlo.
  - `base/entrega.md`: cómo se entrega y se guarda un guion. `base/preferencias.md`: reglas aprendidas (estándar).
  - `base/nichos/<nicho>.md`: lo propio de un nicho (vocabulario, banco de coletillas, qué vende; en nichos de
    negocios, también los guiones aprobados). Hay `fitness.md` y `restaurantes.md`. Solo lo que no vale
    para todos; lo general va en los archivos de arriba.
  - `base/referencias/`: reels analizados (`INDICE.md` + `fichas/<id>.json`), de cualquier nicho.
  - `plantilla-creador/`: la plantilla del contexto de un creador. `scripts/`: análisis de vídeos.
- **Datos locales** = `${GUIONAJE_DIR:-~/Documents/Guionaje}`. Son de quien usa la skill y nunca se publican:
  - `creadores/<slug>/perfil.md`: contexto del creador (manda sobre el estándar), `preferencias.md` (sus
    correcciones), `REGISTRO.md` (guiones hechos y ganchos usados), `guiones/` (salvo que el perfil diga otra carpeta).
  - `referencias/`: fichas e índice de los reels que analiza alguien en modo local. `videos/<id>/`: vídeos bajados para
    analizar (caché; se puede borrar).

**Modo**: `<skill>/modo.sh` imprime `autor` o `local`.
- `local`: no se edita nada dentro de `<skill>`. Las correcciones van al `preferencias.md` del creador y las
  referencias, a `$GUIONAJE_DIR/referencias/`. Si piden cambiar el estándar, diles que solo lo cambia su autor.
- `autor`: puede cambiar el estándar (sección 5) y las referencias van a `<skill>/base/referencias/`.

## 1. El creador: cargar su contexto

Antes de escribir nada hay que saber **para quién**. Por orden:
1. Si lo nombran ("para Lucas", "para @x"), busca `creadores/<slug>/perfil.md`. Si solo hay un creador, es ese.
2. Si el directorio de trabajo es una carpeta de edición de `edicion-reels` (`personal/perfil.md`) o tiene un archivo
   de contexto del creador (`CONTEXTO-*.md`, `CLAUDE.md` con su perfil), úsalo.
3. Si no hay perfil, **créalo**: copia `plantilla-creador/` a `creadores/<slug>/` y rellénalo con lo que haya
   (archivos de contexto, su carpeta de edición, sus redes si te pasan el link, lo que diga). En `Fuentes` apunta los
   archivos de donde sale, para releerlos cada vez (así el perfil no se queda viejo). Si faltan cosas clave (nicho,
   tono, objetivo de la cuenta), pregúntalas en un solo mensaje. Si no quiere dar contexto, escribe genérico y dilo.

**"Carga el contexto de X"** (le pasan un archivo, un texto, un link a su perfil o a sus vídeos): léelo entero, pasa
lo que sirva para escribir guiones a su `perfil.md` (sin duplicar lo que ya está en una Fuente, basta con enlazarla) y
di en 3–5 líneas qué has entendido (de qué va, tono, qué está viviendo, qué no se dice). Si pasan vídeos suyos,
analízalos (`base/adaptar.md` → Analizar) para sacar su forma de hablar, ritmo, coletillas y formatos que le funcionan.

**Orden de lectura** (lo de abajo manda cuando choca): `base/estructura.md` → `base/principios.md` →
`base/preferencias.md` →
`base/nichos/<su nicho>.md` (si existe) → su `perfil.md` y sus Fuentes → su `preferencias.md` → su `REGISTRO.md` (no
repetir ganchos ni ideas). Luego, según la tarea, `ganchos.md`, `formatos.md`, `ideas.md` o `adaptar.md`.

## 2. Tareas

**A. Ideas** ("¿qué subo?", "dame ideas", "ideas para esta semana") → `base/ideas.md`. Tabla de ideas con gancho,
formato, por qué funcionaría y qué hay que grabar. Las que elija pasan a B.

**B. Guion de una idea** ("escríbeme un reel sobre…"):
1. Decide el **formato** (`base/formatos.md`) por lo que pide, lo que tiene grabado o puede grabar y lo que le
   funciona (perfil). Si no está claro y cambia mucho el guion, pregunta solo eso; si no, elige y dilo.
2. **Gancho**: si lo da el creador, **literal**. Si no, piensa 3 (`ganchos.md`) y usa el mejor; los otros solo si
   los pide (pruebas A/B).
3. **Necesidad, valor, cierre y CTA** sobre el esqueleto de `estructura.md` con la plantilla del formato: una razón
   explícita para verlo hasta el final antes del valor, el valor en trozos con un re-gancho antes de cada uno y lo
   mejor al final, algo nuevo cada 2–4 s, y el tono del perfil. Cada frase con su plano: si no se puede enseñar,
   reescríbela.
4. **Repaso** antes de entregar (`principios.md` → Checklist): léelo en voz alta mentalmente, cuenta palabras, quita
   todo lo que no empuja a seguir viendo, comprueba que no inventa datos del creador.
5. **Entrega y guardado**: `base/entrega.md` — **solo las frases del guion, una por línea**; nada de bloques, planos
   ni tablas salvo que los pida.

**C. Adaptar un reel ajeno** (link, archivo o "este viral pero para mí") → `base/adaptar.md`: analizar, ficha,
reescribir para el creador conservando la estructura y el mecanismo, no las frases.

**D. Analizar muchos reels** ("te paso estos vídeos para que veas la estructura") → `base/adaptar.md` → Tanda.
Cada reel acaba en una ficha y la tanda acaba en **patrones** que mejoran el estándar (modo autor) o las referencias
locales.

**E. Un vídeo publicado que no ha funcionado** ("¿por qué no ha funcionado?", captura de la curva de retención):
`estructura.md` → Diagnóstico. Di qué bloque falla según dónde cae la curva y reescribe solo ese bloque (casi siempre
el gancho: tres versiones para volver a subirlo).

**F. Para un vídeo que se va a editar**: si el guion es para `edicion-reels`, entrégalo también como esa skill lo
espera (`entrega.md` → Para edicion-reels) y sigue con ella.

## 3. Reglas que no se saltan

- **No inventar** nada del creador: cifras, logros, marcas, experiencias. Si el guion lo necesita y no está en su
  perfil, pon `[confirmar: …]` y pregúntalo. Su físico, nivel y resultados, tal cual son, nunca inflados.
- **El gancho que da el creador va literal.** Sus coletillas, solo si su perfil dice que van por defecto o las pide.
- **Una idea por reel.** Si salen dos, son dos reels.
- **Escrito para decirse en voz alta**: frases cortas, palabras de todos los días, en su variante de idioma (tú/
  vosotros, España/Latinoamérica según el perfil).
- **Marcas**: lo que diga su perfil (integración o reel dedicado, código, qué no prometer). Si no dice nada, el
  producto aparece porque lo usa; nunca se promete un resultado que no se pueda comprobar.
- Nada de "comenta PALABRA" salvo que lo pida (es para captar contactos con mensajes automáticos).

## 4. Aprender de las correcciones (obligatorio)

Cada vez que corrigen un guion ("esto no", "más corto", "yo no hablo así", "el gancho flojo"…):
1. Arréglalo en el guion.
2. **Apúntalo en el mismo turno**:
   - Gusto o dato de ese creador (su tono, sus palabras, lo que no dice) → `creadores/<slug>/preferencias.md`.
   - En modo `autor`, si vale para cualquier creador → el estándar (`base/preferencias.md`, o `ganchos.md`,
     `formatos.md`, `nichos/<nicho>.md` si es de ahí) y publícalo (sección 5). Si no está claro: "¿estándar para todos
     o solo para <creador>?".
   - Formato: `- AAAA-MM-DD — <regla en imperativo>. Por qué: <lo que dijo>. (guion: <slug>)`
3. Si contradice una regla anterior del mismo archivo, **sustitúyela** (no acumules contradicciones).
4. Lo que aprueban a la primera ("este me gusta", "perfecto") también se apunta, como "lo que funciona".
   **Guion dado por acabado** ("este está acabado", "se queda tal cual", "listo"): si el creador es un **negocio de un
   nicho** (restaurante, clínica, tienda…), el guion va **literal** a `nichos/<nicho>.md` → «Guiones aprobados» con una
   línea de por qué funciona, y sus correcciones que valen para cualquier negocio del nicho, a «Correcciones» de ese
   archivo (si no existe, se crea con las referencias del nicho). Así el siguiente cliente de la categoría arranca con
   lo que ya se dio por bueno. Lo propio de ese negocio (sus datos, su tono) sigue en su `preferencias.md`.
5. En una decisión de gusto sin regla, ofrece 2 variantes cortas en vez de adivinar.

## 5. Publicar (solo modo autor)

El original está en `publiqo-agency/skills` (`~/Projects/skills/guionaje-reels`). Cambios del estándar → commit y push
en el mismo turno:
`git -C ~/Projects/skills add guionaje-reels && git -C ~/Projects/skills commit -m "guionaje-reels: <qué y por qué>" && git -C ~/Projects/skills push origin main`.
El hook `post-commit` de ese repo la copia sola a la copia pública (`lucasalvarezblancob-ux/publiqo-edicion`) y la
publica como versión nueva; quien la tenga instalada la recibe al abrir Claude Code. En la copia pública `modo.sh` dice
siempre `local`. Los vídeos analizados **nunca** van a git (son de otros creadores): solo las fichas.
