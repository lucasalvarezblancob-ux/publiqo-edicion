# Estilos de vídeo dinámico

Un **estilo** es una capa opcional encima de `../CONTEXTO.md`. **No sustituye nada**: si nadie pide un estilo, se edita
exactamente como hasta ahora (`../CONTEXTO.md` + la personalización del creador). Así siguen, por ejemplo, los vídeos
de Reino Selva.

## Cuándo se aplica

- **Solo si se pide de forma explícita** para ESE vídeo («edítalo como vlog», «es un vídeo de retos», «estilo viaje»),
  o si el `perfil.md` del creador tiene una línea `Estilo por defecto: <estilo>`.
- Sin estilo pedido ni estilo por defecto → **nada cambia**: `../CONTEXTO.md` tal cual. No se deduce el estilo del
  contenido del bruto: si parece un vlog pero no lo han pedido, se edita como siempre (como mucho, se pregunta en una línea).
- Se apunta en `out/<slug>/proyecto.py`: `ESTILO = "<estilo>"` (o nada, si va sin estilo).

## Orden (lo de abajo manda)

`../CONTEXTO.md` → `estilos/<estilo>.md` → `refs/dinamicos/estilos/<estilo>.md` de la carpeta (local, si existe)
→ `personal/<creador>/` (preferencias, ajustes.py) → lo que pidan para el vídeo.

La personalización del creador sigue mandando sobre el estilo: el estilo cambia ritmo, estructura y recursos de
edición, nunca su marca, sus recursos ni sus reglas.

## Estilos

| Estilo | Estado | Referencias candidatas (ya en `../`) |
|---|---|---|
| [vlog](vlog.md) | **analizado** (15 refs, 2026-11-24, vueltas a medir el 2026-12-25; con `vlog.py`; incluye § En viajes y la frontera con reto) | Alessio Pierucci ×3, Nil OGT ×4, Plex ×3, byCalitos, Luisito Comunica, Rubén Holgado ×3 |
| [viaje](viaje.md) | = vlog (§ En viajes) | — |
| [reto](reto.md) | **analizado** (7 refs + 1 de contraste, 2026-11-24, vueltas a medir el 2026-12-25; con `reto.py`) | Plex ×2, Jesse James West ×2, MrBeast ×2, THE FEZZ; contraste: Lucas Álvarez (Survivor Race) |
| [entreno](entreno.md) | sin analizar | ninguna: hacen falta referencias |
| [documental](../../estudio/estilos/documental.md) | **analizado** (13 refs, 2026-12-02 y 2026-12-24; con `documental.py`; sin usar aún en un vídeo). Es de **estudio**: vive en `refs/estudio/estilos/`, se carga igual (`ESTILO = "documental"`) | AntsCanada ×2, Dr. Plants, Casual Geographic ×4, Bizarre Beasts, Ze Frank, Moth Light, BeyondTheBlue, BBC Earth, Free Documentary |
| [motion](../../estudio/estilos/motion.md) | **analizado y aprobado** (21 refs, 2026-12-08/24; con `motion.py`, `Motion.tsx` y `motion_plan.py`; primer vídeo aprobado por Lucas el 2026-12-09). Es de **estudio**: persona a cámara + motion graphics hechos desde cero. Tres preajustes (`camara`, `pantalla`, `explicador`). Se carga igual (`ESTILO = "motion"`) | Adrián Sáenz ×5, Nate Gentile ×5, camposgym ×4, Aleix Treso ×2, Arnas St, Caffeinated Blogger, vidIQ, Yeray Artajo, Matt Penny |

Un estilo **sin analizar** todavía no cambia nada: si lo piden, se avisa en una línea («el estilo X aún no tiene
reglas propias; lo edito con la base y, si quieres, analizo referencias») y se edita con `../CONTEXTO.md`.

## Números del motor

Un estilo puede llevar `<estilo>.py` con los mismos nombres que `personal/<creador>/ajustes.py` (ESCALAS, CAMBIO_CADA,
Z_FUERTE, SFX, MUSICA_NIVELES…). Lo carga `herramientas/montaje/comun.py` solo si `proyecto.py` lleva `ESTILO`:

`estándar de la skill < <skill>/…/estilos/<estilo>.py < refs/dinamicos/estilos/<estilo>.py (local) < personal/<creador>/ajustes.py < plan.py`

Los diccionarios (SFX, MUSICA_NIVELES) se suman: el creador solo pisa las claves que pone. `MUSICA_OBJETIVO` es a
cuántos dB de la voz se quiere la música, y manda: `paso6_musica.py` corrige los niveles hasta quedar ahí.
`MUSICA_NIVELES` es el punto de partida y lo que separa un momento de otro. Si el creador pone su propio `BASE`, no se
corrige, y el objetivo del estilo deja de valer: cuenta el suyo o, si no lo pone, de −14 a −17. Un ESTILO que no existe
para el montaje con un aviso. Sin `<estilo>.py`, el estilo no cambia ningún número.

## Cómo se llena un estilo

Con 3–5 referencias del estilo, analizadas con `../_analisis/METODO.md`. En `<estilo>.md` solo va **lo que difiere de
`../CONTEXTO.md`** (con números), nunca una copia de lo común, y la sección «Qué NO se hereda» repasada
contra `../CONTEXTO.md`. Los números que lee el motor, en `<estilo>.py`. Un estilo nuevo = un archivo aquí y una fila en la tabla.


No hay estilo «visita» (Lucas, 2026-11-24: «eso de visita yo lo dejaría en viaje o vlogs»): llegar a un sitio y descubrirlo → viaje; dentro del día a día → vlog.
