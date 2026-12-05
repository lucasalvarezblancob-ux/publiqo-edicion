#!/usr/bin/env python3
"""Informe visual de una tanda de reinoselva-collabs (HTML autocontenido con la marca de Reino Selva).

Lee de la carpeta de datos (por defecto ~/Documents/ReinoSelva/colaboraciones):
  CONTACTOS.md            índice maestro (tabla markdown)
  METRICAS.md             tabla "Resultados por variante"
  tandas/*.json           resumen de cada tanda (lo escribe Claude al cerrar; formato en SKILL.md §8)
Escribe informes/informe-AAAA-MM-DD-HHMM.html (+ informes/ultimo.html) y lo abre en el navegador.

Uso: python3 informe.py [carpeta_datos] [--no-abrir]
Solo biblioteca estándar: funciona en Mac y Windows.
"""
import base64
import datetime as dt
import html
import json
import re
import sys
import webbrowser
from pathlib import Path

SKILL = Path(__file__).resolve().parent
HOY = dt.date.today()

# Colores de la marca (Jungle Pop, tienda Reino Selva). C = selva, P = ámbar (validados para daltonismo; el ámbar
# lleva siempre etiqueta visible porque su contraste con el papel es < 3:1).
PISTAS = {"C": ("Colaboraciones", "#1F6E2B"), "P": ("Proveedores", "#F2910A")}


def esc(x):
    return html.escape(str(x if x is not None else ""))


def b64(path, mime):
    try:
        return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()
    except OSError:
        return ""


def tablas_md(texto):
    """Devuelve [(titulo_seccion, [dict fila])] de cada tabla markdown del texto."""
    out, titulo, filas, cab = [], "", None, None
    for linea in texto.splitlines() + [""]:
        l = linea.strip()
        if l.startswith("#"):
            titulo = l.lstrip("#").strip()
        if l.startswith("|"):
            celdas = [c.strip() for c in l.strip("|").split("|")]
            if cab is None:
                cab, filas = celdas, []
            elif all(re.fullmatch(r":?-{2,}:?", c) for c in celdas if c):
                continue
            else:
                filas.append({cab[i]: (celdas[i] if i < len(celdas) else "") for i in range(len(cab))})
        elif cab is not None:
            out.append((titulo, filas))
            cab, filas = None, None
    return out


def col(fila, *prefijos):
    for k, v in fila.items():
        kk = k.lower().replace("*", "")
        if any(kk.startswith(p) for p in prefijos):
            return v.replace("**", "").strip()
    return ""


def fecha_en(texto):
    """Primera fecha del texto (AAAA-MM-DD, DD-MM-AAAA o DD-MM) o None."""
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", texto)
    if m:
        y, mo, d = map(int, m.groups())
    else:
        m = re.search(r"\b(\d{1,2})[-/](\d{1,2})(?:[-/](\d{2,4}))?\b", texto)
        if not m:
            return None
        d, mo = int(m.group(1)), int(m.group(2))
        y = int(m.group(3)) if m.group(3) else HOY.year
        if y < 100:
            y += 2000
    try:
        return dt.date(y, mo, d)
    except ValueError:
        return None


def clase_estado(e):
    e = e.lower()
    if "rechaz" in e or "❌" in e:
        return "rechazado"
    if "activo" in e or "sí" in e or "✅" in e or re.search(r"\bsi\b", e):
        return "si"
    if "negoci" in e:
        return "negociando"
    if "respond" in e:
        return "respondio"
    if "sin respuesta" in e:
        return "cerrado"
    if "enviado" in e:
        return "enviado"
    return "pendiente"


ETIQUETA = {"si": "Sí ✅", "negociando": "Negociando", "respondio": "Respondió", "enviado": "Enviado",
            "rechazado": "Rechazado", "cerrado": "Sin respuesta", "pendiente": "Sin contactar"}


def cargar(datos):
    contactos = []
    f = datos / "CONTACTOS.md"
    if f.exists():
        for _, filas in tablas_md(f.read_text(encoding="utf-8")):
            for r in filas:
                pista = col(r, "pista")[:1].upper()
                if pista not in PISTAS or not col(r, "marca"):
                    continue
                ultimo = col(r, "último", "ultimo")
                contactos.append({
                    "pista": pista, "marca": col(r, "marca"), "email": col(r, "email usado"),
                    "ig": col(r, "instagram"), "f_email": next((v for k, v in r.items() if k.strip().lower() == "email"), ""),
                    "dm": col(r, "dm"), "seg": col(r, "seguimiento"), "ultimo": ultimo,
                    "ellos": ultimo.lower().startswith("ellos"), "estado": col(r, "estado"),
                    "clase": clase_estado(col(r, "estado")), "proximo": col(r, "próximo", "proximo"),
                    "revisado": col(r, "revisado"),
                })
    variantes = []
    f = datos / "METRICAS.md"
    if f.exists():
        for titulo, filas in tablas_md(f.read_text(encoding="utf-8")):
            if "resultado" in titulo.lower():
                for r in filas:
                    if not col(r, "variante"):
                        continue
                    num = lambda s: int(re.sub(r"\D", "", s) or 0)
                    env, resp, si = num(col(r, "enviados")), num(col(r, "respuestas")), num(col(r, "sí", "si"))
                    variantes.append({"var": col(r, "variante"), "pista": col(r, "pista")[:1].upper(),
                                      "env": env, "resp": resp, "si": si, "notas": col(r, "notas")})
    tandas = []
    for f in sorted((datos / "tandas").glob("*.json")) if (datos / "tandas").exists() else []:
        try:
            t = json.loads(f.read_text(encoding="utf-8"))
            t["_archivo"] = f.name
            tandas.append(t)
        except (OSError, ValueError) as e:
            print(f"Aviso: no se pudo leer {f.name}: {e}", file=sys.stderr)
    tandas.sort(key=lambda t: (str(t.get("fecha", "")), t.get("numero", 0)))
    return contactos, variantes, tandas


def n_envios(t, pista, tipo):
    return len(((t.get("pistas") or {}).get(pista) or {}).get(tipo) or [])


def barra_h(etiqueta, valor, maximo, color, extra=""):
    pct = 0 if not maximo else max(2, round(100 * valor / maximo)) if valor else 0
    return (f'<div class="fila-barra" data-tip="{esc(etiqueta)}: {valor}{esc(extra)}">'
            f'<span class="fb-et">{esc(etiqueta)}</span>'
            f'<span class="fb-pista"><span class="fb-barra" style="width:{pct}%;background:{color}"></span></span>'
            f'<span class="fb-val">{valor}{esc(extra)}</span></div>')


def embudo(contactos, pista):
    nombre, color = PISTAS[pista]
    cs = [c for c in contactos if c["pista"] == pista]
    contactados = [c for c in cs if c["clase"] != "pendiente"]
    resp = [c for c in contactados if c["clase"] in ("respondio", "negociando", "si", "rechazado")]
    si = [c for c in contactados if c["clase"] == "si"]
    neg = [c for c in contactados if c["clase"] == "negociando"]
    n = len(contactados)
    pc = lambda x: f" ({round(100 * len(x) / n)} %)" if n else ""
    return (f'<div class="tarjeta"><h3><span class="punto" style="background:{color}"></span>{ICONO[pista]} {nombre}</h3>'
            + barra_h("Contactados", n, n, color)
            + barra_h("Respondieron", len(resp), n, color, pc(resp))
            + barra_h("Negociando", len(neg), n, color, pc(neg))
            + barra_h("Sí / activos", len(si), n, color, pc(si))
            + f'<p class="nota">{len(cs) - n} en la lista sin contactar todavía.</p></div>')


def historico(tandas):
    if not tandas:
        return '<p class="vacio">Aún no hay tandas guardadas.</p>'
    filas = []
    for t in tandas[-12:]:
        filas.append((f"{t.get('fecha', '')} · {t.get('numero', '')}",
                      {p: n_envios(t, p, "emails") + n_envios(t, p, "dms") for p in PISTAS},
                      len(t.get("respuestas") or [])))
    maximo = max([max(v.values()) for _, v, _ in filas] + [1])
    grupos = []
    for et, v, r in filas:
        barras = "".join(
            f'<div class="col-barra" data-tip="{esc(PISTAS[p][0])} · {esc(et)}: {v[p]} mensajes">'
            f'<span class="cb-val">{v[p]}</span>'
            f'<span class="cb" style="height:{round(150 * v[p] / maximo) if v[p] else 0}px;background:{PISTAS[p][1]}"></span></div>'
            for p in PISTAS)
        grupos.append(f'<div class="grupo"><div class="barras">{barras}</div><span class="g-et">{esc(et)}</span>'
                      f'<span class="g-resp">{r} resp.</span></div>')
    tabla = "".join(f"<tr><td>{esc(et)}</td><td>{v['C']}</td><td>{v['P']}</td><td>{r}</td></tr>" for et, v, r in filas)
    leyenda = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in PISTAS.values())
    return (f'<div class="leyenda">{leyenda}</div><div class="hist">{"".join(grupos)}</div>'
            f'<details><summary>Ver como tabla</summary><table><tr><th>Tanda</th><th>Colaboraciones (emails + DMs)</th>'
            f'<th>Proveedores (emails + DMs)</th><th>Respuestas</th></tr>{tabla}</table></details>')


def tabla_variantes(variantes):
    if not variantes:
        return '<p class="vacio">Sin datos de variantes todavía.</p>'
    filas = []
    for v in variantes:
        color = PISTAS.get(v["pista"], ("", "#3A7323"))[1]
        pr = round(100 * v["resp"] / v["env"]) if v["env"] else 0
        ps = round(100 * v["si"] / v["env"]) if v["env"] else 0
        filas.append(f'<tr><td><b>{esc(v["var"])}</b></td><td>{esc(PISTAS.get(v["pista"], ("—",))[0])}</td>'
                     f'<td>{v["env"]}</td><td>{v["resp"]}</td>'
                     f'<td class="celda-barra"><span class="mini" style="width:{pr}%;background:{color}"></span>{pr} %</td>'
                     f'<td>{v["si"]} ({ps} %)</td><td class="notas">{esc(v["notas"][:140])}</td></tr>')
    return ('<table><tr><th>Variante</th><th>Pista</th><th>Enviados</th><th>Respuestas</th><th>% respuesta</th>'
            f'<th>Sí</th><th>Notas</th></tr>{"".join(filas)}</table>')


ICONO = {"C": "🎬", "P": "🛒"}
TINTA = {"C": "#FFF8E6", "P": "#0A1808"}


def chip(pista):
    n, c = PISTAS.get(pista, ("—", "#3A7323"))
    return (f'<span class="chip" style="--c:{c};--t:{TINTA.get(pista, "#0A1808")}">'
            f'<span aria-hidden="true">{ICONO.get(pista, "")}</span> {esc(n)}</span>')


def debe(d):
    """Quién tiene que contestar: campo `debe`, o según quién escribió el último mensaje de `cita` ("Tú" = nosotros)."""
    if d.get("debe") in ("nosotros", "ellos"):
        return d["debe"]
    cita = d.get("cita") or []
    return "ellos" if cita and str(cita[-1].get("quien", "")).strip().lower() in ("tú", "tu", "nosotros") else "nosotros"


def desde(d, hoy):
    """(DD-MM, días) desde el mensaje pendiente: campo `desde` o fecha del último mensaje de `cita`."""
    f = d.get("desde") or ((d.get("cita") or [{}])[-1].get("fecha", "").split(" ")[0] if d.get("cita") else "")
    m = re.match(r"(\d{1,2})-(\d{1,2})", str(f or ""))
    if not m:
        return None, -1
    dd, mm = int(m.group(1)), int(m.group(2))
    try:
        fecha = dt.date(hoy.year if mm <= hoy.month else hoy.year - 1, mm, dd)
    except ValueError:
        return f, -1
    return f"{dd:02d}-{mm:02d}", (hoy - fecha).days


def nivel(d, hoy):
    """Etiqueta de prioridad: (clase, texto, frase) o None si no hay fecha."""
    f, dias = desde(d, hoy)
    if f is None:
        return None
    if debe(d) == "ellos":
        if dias >= 7:
            return "seg", "Toca seguimiento", f"Les escribimos el <b>{f}</b> · llevan {dias} días sin contestar"
        return "esp", "Esperando su respuesta", f"Les escribimos el <b>{f}</b>"
    quien = "Pendiente desde el" if d.get("desde_tipo") == "pregunta" else "Te escribieron el"
    if dias >= 7:
        return "urg", f"Urgente · {dias} días sin contestar", f"{quien} <b>{f}</b>"
    if dias >= 3:
        return "med", f"Lleva {dias} días", f"{quien} <b>{f}</b>"
    return "new", "Reciente" if dias else "De hoy", f"{quien} <b>{f}</b>"


def prioridad(d, hoy):
    """Primero lo que debemos contestar nosotros (lo más antiguo arriba); después lo que esperamos de ellos."""
    dias = desde(d, hoy)[1]
    return (0 if debe(d) == "nosotros" else (1 if dias >= 7 else 2), -dias)


LEYENDA_PRIO = ('<div class="codigos"><span><span class="prio p-urg">Urgente</span> te toca contestar, 7+ días</span>'
                '<span><span class="prio p-seg">Toca seguimiento</span> no nos contestan, 7+ días</span>'
                '<span><span class="prio p-med">Lleva N días</span> te toca, 3–6 días</span>'
                '<span><span class="prio p-esp">Esperando su respuesta</span> les escribimos hace menos de 7 días</span>'
                '<span><span class="prio p-new">Reciente</span> menos de 3 días</span></div>')


def construir(datos):
    contactos, variantes, tandas = cargar(datos)
    t = tandas[-1] if tandas else {}
    try:
        hoy_t = dt.date.fromisoformat(str(t.get("fecha")))
    except ValueError:
        hoy_t = HOY
    conseguido = []
    for tt in tandas:
        for x in tt.get("conseguido") or []:
            if x and x.lower() not in [y.lower() for y in conseguido]:
                conseguido.append(x)
    for c in contactos:
        if any(c["marca"].lower().startswith(x.lower()) for x in conseguido):
            c["clase"] = "si"
    logo = b64(SKILL / "marca" / "logo.png", "image/png")
    lilita = b64(SKILL / "marca" / "rs-lilita-one.woff2", "font/woff2")
    archivo = b64(SKILL / "marca" / "rs-archivo-cond-800.woff2", "font/woff2")

    em_hoy = sum(n_envios(t, p, "emails") for p in PISTAS)
    dm_hoy = sum(n_envios(t, p, "dms") for p in PISTAS)
    resp_hoy = t.get("respuestas") or []
    decis = t.get("decisiones") or []
    borr = t.get("borradores") or []
    contestar = [c for c in contactos if c["ellos"] and c["clase"] not in ("rechazado", "cerrado")]
    contactados = [c for c in contactos if c["clase"] != "pendiente"]
    resp_tot = [c for c in contactados if c["clase"] in ("respondio", "negociando", "si", "rechazado")]
    tasa = round(100 * len(resp_tot) / len(contactados)) if contactados else 0

    tiles = [("Emails hoy", em_hoy, " / ".join(f"{PISTAS[p][0][:5]}. {n_envios(t, p, 'emails')}" for p in PISTAS)),
             ("DMs hoy", dm_hoy, " / ".join(f"{PISTAS[p][0][:5]}. {n_envios(t, p, 'dms')}" for p in PISTAS)),
             ("Respuestas nuevas", len(resp_hoy), "en esta tanda"),
             ("Necesitan tu decisión", len(decis) + len(borr), f"{len(decis)} decisiones · {len(borr)} mensajes"),
             ("Contactados en total", len(contactados), f"{tasa} % han respondido"),
             ("Por contestar", len(contestar), "su último mensaje es suyo")]
    tiles_html = "".join(f'<div class="tile"><span class="t-n">{v}</span><span class="t-l">{esc(l)}</span>'
                         f'<span class="t-s">{esc(s)}</span></div>' for l, v, s in tiles)

    def did(d, i):
        raw = str(d.get("id") or f"{t.get('fecha', HOY.isoformat())}-{t.get('numero', 0)}-{i}")
        return re.sub(r"[^A-Za-z0-9_.~:@+-]", "-", raw)[:120]

    def tarjeta(d, i, tipo):
        cid = did(d if d.get("id") else {"id": f"{t.get('fecha', HOY.isoformat())}-{t.get('numero', 0)}-{tipo[0]}{i}"}, i)
        if tipo == "borrador":
            canal = "Email" if d.get("canal") == "email" else "DM de Instagram"
            preg = f"{canal} a {d.get('a', '')}"
            texto = d.get("texto", "")
            et = "Así saldría"
        else:
            preg = d.get("pregunta", "")
            texto = d.get("respuesta", "")
            et = "Lo que les contestaría" + (f" · {d.get('canal')}" if d.get("canal") else "")
        editable = bool(texto) and d.get("editable", True)
        nv = nivel(d, hoy_t)
        ult = (f'<p class="ult"><span class="prio p-{nv[0]}">{esc(nv[1])}</span> {nv[2]}</p>') if nv else ""
        borde = (" d-urg" if debe(d) == "nosotros" else " d-seg") if nv and nv[0] in ("urg", "seg") else ""
        cita = d.get("cita") or []
        hilo = ('<details class="hilo" open><summary>Lo que nos dijeron</summary>' + "".join(
            f'<div class="msg {"yo" if str(m.get("quien", "")).lower() in ("tú", "tu", "nosotros") else "ellos"}">'
            f'<p class="mq">{esc(m.get("quien", ""))} · <b>{esc(m.get("fecha", ""))}</b></p><p class="mt">{esc(m.get("texto", ""))}</p></div>'
            for m in cita) + "</details>") if cita else ""
        extra = ((f'<p class="dice"><b>Lo que dicen:</b> {esc(d.get("dice"))}</p>' if d.get("dice") and not cita else "")
                 + (f'<p class="borrador"><b>Propongo:</b> {esc(d.get("propuesta"))}</p>' if d.get("propuesta") else "")
                 + (f'<p><b>Asunto:</b> {esc(d.get("asunto"))}</p>' if d.get("asunto") else ""))
        if editable:
            caja = (f'<label class="et-texto" for="b-{esc(cid)}">{esc(et)} (puedes retocarlo)</label>'
                    f'<textarea class="ed" id="b-{esc(cid)}" rows="8">{esc(texto)}</textarea>')
            ops, claves = ["Enviar así", "Programar", "No enviar"], ["enviar", "programar", "no"]
        else:
            caja = f'<div class="texto"><span>{esc(et)}</span>{esc(texto)}</div>' if texto else ""
            if d.get("opciones"):
                ops = d["opciones"]
                claves = [f"o{k}" for k in range(len(ops))]
            else:
                ops, claves = ["Sí, adelante", "No", "Otra cosa"], ["si", "no", "otra"]
        bot = "".join(f'<button type="button" data-o="{k}">{esc(o)}</button>' for k, o in zip(claves, ops))
        prog = (f'<div class="prog" hidden><label for="p-{esc(cid)}">Fecha de envío</label>'
                f'<input type="date" id="p-{esc(cid)}" min="{esc(t.get("fecha", HOY.isoformat()))}"></div>') if editable else ""
        clase = "decision" + (" mensaje" if tipo == "borrador" else "") + borde
        color_p = PISTAS.get(d.get("pista"), ("", "#3A7323"))[1]
        return (f'<div class="{clase}" style="--c:{color_p}" data-tipo="{tipo}" data-id="{esc(cid)}" data-marca="{esc(d.get("marca"))}" data-pista="{esc(d.get("pista"))}">'
                f'{chip(d.get("pista"))}<h4>{esc(d.get("marca"))}</h4><p class="preg">{esc(preg)}</p>'
                + ult + hilo + extra + caja
                + f'<div class="resp-form" hidden><div class="opciones">{bot}</div>{prog}'
                f'<label class="et-texto" for="c-{esc(cid)}">Comentario o cambios (opcional)</label><textarea id="c-{esc(cid)}" class="coment" rows="2"></textarea>'
                '<button type="button" class="guardar">Guardar respuesta</button><span class="estado-r" role="status"></span></div></div>')

    orden = sorted(enumerate(decis, 1), key=lambda x: prioridad(x[1], hoy_t))
    hilos_html = "".join(tarjeta(d, i, "decision") for i, d in orden if d.get("grupo") == "hilo")
    decis_html = "".join(tarjeta(d, i, "decision") for i, d in orden if d.get("grupo") != "hilo") \
        or '<p class="vacio">Nada pendiente de tu decisión. 🙌</p>'
    borr_html = "".join(tarjeta(b, i, "borrador") for i, b in enumerate(borr, 1))
    sies = []
    for c in contactos:
        if c["clase"] == "si" and c["marca"].lower() not in [x["marca"].lower() for x in sies]:
            sies.append(c)
    conseg_html = ('<ul class="conseg">' + "".join(f'<li>{chip(c["pista"])} <b>{esc(c["marca"])}</b></li>' for c in sies) + "</ul>"
                   if sies else '<p class="vacio">Todavía ninguna. La primera está al caer.</p>')

    resp_html = "".join(
        f'<tr><td>{chip(r.get("pista"))}</td><td><b>{esc(r.get("marca"))}</b></td><td>{esc(r.get("canal"))}</td>'
        f'<td>{esc(r.get("dice"))}</td><td>{"🟠 tu OK" if r.get("necesita_ok") else "✔ contestado"}</td></tr>'
        for r in resp_hoy)
    resp_html = (f'<table><tr><th>Pista</th><th>Marca</th><th>Canal</th><th>Qué dicen</th><th>Estado</th></tr>{resp_html}</table>'
                 if resp_hoy else '<p class="vacio">Sin respuestas nuevas en esta tanda.</p>')

    dinero = t.get("dinero") or []
    dinero_html = "".join(
        f'<tr><td>{chip(d.get("pista"))}</td><td><b>{esc(d.get("marca"))}</b></td><td>{esc(d.get("tipo"))}</td>'
        f'<td>{esc(d.get("importe"))}</td><td>{esc(d.get("estado"))}</td></tr>' for d in dinero)
    dinero_html = (f'<table><tr><th>Pista</th><th>Marca</th><th>Tipo</th><th>Importe / margen</th><th>Estado</th></tr>{dinero_html}</table>'
                   if dinero else '<p class="vacio">Todavía no hay propuestas con dinero sobre la mesa.</p>')

    prox = []
    for c in contactos:
        if c["clase"] in ("rechazado", "cerrado", "pendiente") or not c["proximo"]:
            continue
        f = fecha_en(c["proximo"])
        prox.append((f or dt.date.max, c))
    prox.sort(key=lambda x: x[0])
    prox_html = "".join(
        f'<tr class="{"vencido" if f < HOY else ""}"><td>{chip(c["pista"])}</td><td><b>{esc(c["marca"])}</b></td>'
        f'<td>{esc(c["proximo"])}</td><td>{"⚠️ vencido" if f < HOY else ("hoy" if f == HOY else "")}</td></tr>'
        for f, c in prox[:40])
    prox_html = (f'<table><tr><th>Pista</th><th>Marca</th><th>Próximo paso</th><th></th></tr>{prox_html}</table>'
                 if prox else '<p class="vacio">Sin próximos pasos con fecha.</p>')

    enviados = []
    for p in PISTAS:
        d = (t.get("pistas") or {}).get(p) or {}
        items = [f"📧 {esc(e.get('marca'))} <small>{esc(e.get('variante', ''))}</small>" for e in d.get("emails") or []]
        items += [f"💬 {esc(e.get('marca'))} <small>{esc(e.get('handle', ''))}</small>" for e in d.get("dms") or []]
        items += [f"↩️ seguimiento: {esc(s.get('marca') if isinstance(s, dict) else s)}" for s in d.get("seguimientos") or []]
        enviados.append(f'<div class="tarjeta"><h3><span class="punto" style="background:{PISTAS[p][1]}"></span>{ICONO[p]} {PISTAS[p][0]}</h3>'
                        + ("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>" if items else '<p class="vacio">Nada enviado.</p>')
                        + "</div>")

    datos_c = json.dumps([{"p": c["pista"], "pn": PISTAS[c["pista"]][0], "m": c["marca"], "em": c["email"], "ig": c["ig"],
                           "fe": c["f_email"], "dm": c["dm"], "sg": c["seg"], "u": c["ultimo"], "el": c["ellos"],
                           "e": c["clase"], "en": ETIQUETA[c["clase"]], "px": c["proximo"], "rv": c["revisado"]}
                          for c in contactos], ensure_ascii=False).replace("<", "\\u003c")
    sel_p = "".join(f'<option value="{p}">{n} ({sum(1 for c in contactos if c["pista"] == p)})</option>' for p, (n, _) in PISTAS.items())
    n_ellos = sum(1 for c in contactos if c["ellos"] and c["clase"] not in ("rechazado", "cerrado"))
    sel_e = (f'<option value="ellos">Por contestar ({n_ellos})</option>'
             + "".join(f'<option value="{k}">{v} ({sum(1 for c in contactos if c["clase"] == k)})</option>' for k, v in ETIQUETA.items()))

    lista = lambda xs: ("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul>") if xs else '<p class="vacio">—</p>'
    titulo_tanda = f"Tanda {t.get('numero', '')} · {t.get('fecha', HOY.isoformat())}" if t else f"Estado a {HOY.isoformat()}"

    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reino Selva · {esc(titulo_tanda)}</title>
<style>
@font-face{{font-family:Lilita;src:url({lilita}) format("woff2")}}
@font-face{{font-family:ArchivoC;font-weight:800;src:url({archivo}) format("woff2")}}
:root{{--ink:#0A1808;--leaf:#053A0E;--selva:#1F6E2B;--amber:#F2910A;--gold:#FAC319;--tongue:#F4600C;--paper:#F7F0E0;
--eye:#FFF8E6;--sand:#E6D6B2;--lima:#A6E04F;--duna:#B83F16;--muted:#6B6656}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}}
header{{background:var(--leaf);color:var(--eye);padding:28px 32px;display:flex;gap:24px;align-items:center}}
header img{{width:112px;height:112px;object-fit:contain;padding:8px;background:var(--eye);border:3px solid var(--ink);border-radius:50%;box-shadow:0 0 0 5px #F7F1E3}}
h1,h2,h3{{font-family:Lilita,system-ui;font-weight:400;letter-spacing:.01em;margin:0}}
h1{{font-size:38px;line-height:1.05}}header p{{margin:6px 0 0;font-family:ArchivoC,system-ui;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:var(--gold)}}
main{{max-width:1180px;margin:0 auto;padding:24px 20px 60px}}section{{margin:28px 0}}
h2{{font-size:26px;color:var(--leaf);margin-bottom:12px}}h3{{font-size:20px;display:flex;align-items:center;gap:8px;margin-bottom:10px}}
.resumen{{background:var(--eye);border:2px solid var(--ink);border-radius:18px;padding:16px 20px;font-size:16px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}}
.tile{{background:var(--eye);border:2px solid var(--ink);border-radius:18px;padding:14px 16px;display:flex;flex-direction:column}}
.t-n{{font-family:Lilita,system-ui;font-size:44px;line-height:1;color:var(--selva)}}.t-l{{font-weight:700;margin-top:4px}}.t-s{{color:var(--muted);font-size:13px}}
.grid2{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}}
.tarjeta{{background:var(--eye);border:2px solid var(--ink);border-radius:18px;padding:16px 18px}}
.punto{{width:14px;height:14px;border-radius:4px;display:inline-block}}
.decision{{background:#fff;border:2px solid var(--sand);border-left:12px solid var(--c);border-radius:16px;padding:14px 16px;margin-bottom:10px}}
.decision h4{{margin:6px 0 4px;font-size:17px}}.opciones{{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 8px}}
.opciones button,.guardar{{border:2px solid var(--ink);background:var(--eye);border-radius:999px;padding:8px 16px;min-height:44px;font:inherit;font-weight:700;cursor:pointer}}
.opciones button.on{{background:var(--ink);color:var(--eye)}}.guardar{{background:var(--ink);color:var(--eye)}}.resp-form textarea{{width:100%;font-family:inherit;font-size:16px;line-height:1.4;border:2px solid var(--ink);border-radius:12px;padding:8px 10px;margin-bottom:8px}}
.estado-r{{margin-left:10px;font-weight:700;color:var(--selva)}}.aviso-chat{{background:#FDE4D3;border-radius:12px;padding:8px 12px}}.decision p{{margin:4px 0}}.borrador{{color:var(--muted)}}
.texto{{white-space:pre-wrap;background:var(--paper);border:1px solid var(--sand);border-radius:12px;padding:10px 12px;margin:8px 0;font-size:15px;line-height:1.45}}
.texto span{{display:block;font-size:12px;font-weight:700;color:var(--muted);margin-bottom:4px;white-space:normal}}
.mensaje{{border-style:solid}}
.prio{{font-weight:800;font-size:13px;padding:3px 10px;border-radius:999px;white-space:nowrap}}
.p-urg{{background:#B42318;color:#fff}}.p-seg{{background:#1F5FD1;color:#fff}}.p-med{{background:#6941C6;color:#fff}}
.p-esp{{border:2px dashed var(--selva);color:var(--selva)}}.p-new{{border:2px solid var(--sand);color:var(--muted)}}
.decision.d-urg{{border-color:#B42318;border-left-color:var(--c)}}.decision.d-seg{{border-color:#1F5FD1;border-left-color:var(--c)}}
.verpista{{position:sticky;top:0;z-index:4;display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:var(--paper);padding:10px 0;border-bottom:2px solid var(--sand)}}
.verpista button{{font:inherit;font-weight:700;border:2px solid var(--ink);border-radius:999px;padding:6px 14px;background:var(--eye);cursor:pointer;min-height:40px}}
.verpista button.on{{background:var(--ink);color:var(--eye)}}.verpista button[data-v=C].on{{background:#1F6E2B;border-color:#1F6E2B}}.verpista button[data-v=P].on{{background:#F2910A;border-color:#F2910A;color:var(--ink)}}
.codigos{{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:0 0 12px;color:var(--muted);font-size:14px}}
.ult{{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;color:var(--muted);font-size:14px}}.ult b{{color:var(--ink)}}
.hilo{{margin:8px 0}}.hilo summary{{font-weight:700;color:var(--muted);margin-bottom:6px}}
.msg{{border-radius:12px;padding:8px 12px;margin-bottom:6px;max-width:92%}}.msg.ellos{{background:var(--paper);border:1px solid var(--sand)}}
.msg.yo{{background:#E3F0DA;margin-left:auto}}.mq{{font-size:12px;color:var(--muted);margin:0 0 2px!important}}.mt{{white-space:pre-wrap;margin:0!important}}
.et-texto{{display:block;font-size:13px;font-weight:700;color:var(--muted);margin:8px 0 4px}}
textarea.ed{{width:100%;font-family:inherit;font-size:15px;line-height:1.45;border:2px solid var(--ink);border-radius:12px;padding:10px 12px;background:var(--paper)}}
.prog{{display:flex;flex-direction:column;gap:4px;max-width:240px;margin-bottom:8px}}.prog[hidden],.resp-form[hidden]{{display:none}}.prog input{{font:inherit;border:2px solid var(--ink);border-radius:10px;padding:6px 10px}}
.opciones button[data-o="programar"].on{{background:#1F5FD1;color:#fff}}
.conseg{{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px}}.conseg li{{background:#fff;border:2px solid var(--lima);border-radius:999px;padding:4px 12px}}
.tctl{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:6px}}
.tctl input,.tctl select,.tctl button,.pag button{{font:inherit;border:2px solid var(--ink);border-radius:999px;padding:6px 12px;background:var(--eye);min-height:40px}}
.tctl button,.pag button{{cursor:pointer;font-weight:700}}.pag{{display:flex;gap:12px;align-items:center;justify-content:flex-end;margin-top:10px}}.pag button:disabled{{opacity:.4;cursor:default}}
th button{{all:unset;cursor:pointer;font-weight:700}}th[aria-sort=ascending] button::after{{content:" ▲"}}th[aria-sort=descending] button::after{{content:" ▼"}}th button:focus-visible{{outline:2px solid var(--selva)}}
.scroll{{overflow-x:auto}}td.ellos{{font-weight:700;color:var(--duna)}}#todos-ok{{background:var(--ink);color:var(--eye);border:2px solid var(--ink);border-radius:999px;padding:6px 14px;font:inherit;font-weight:700;cursor:pointer}}
.fila-barra{{display:grid;grid-template-columns:120px 1fr 90px;align-items:center;gap:10px;margin:8px 0}}
.fb-pista{{height:16px;background:var(--sand);border-radius:4px;overflow:hidden}}.fb-barra{{display:block;height:100%;border-radius:0 4px 4px 0}}
.fb-val{{font-weight:700;font-variant-numeric:tabular-nums}}.fb-et{{font-weight:600}}
.leyenda{{display:flex;gap:16px;margin-bottom:8px}}.leyenda i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
.hist{{display:flex;gap:18px;align-items:flex-end;overflow-x:auto;padding:8px 4px 4px;border-bottom:1px solid var(--sand)}}
.grupo{{display:flex;flex-direction:column;align-items:center;min-width:86px}}.barras{{display:flex;gap:2px;align-items:flex-end;height:180px}}
.col-barra{{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;width:28px}}
.cb{{width:22px;border-radius:4px 4px 0 0;display:block}}.cb-val{{font-size:12px;font-weight:700}}
.g-et{{font-size:12px;margin-top:6px;white-space:nowrap}}.g-resp{{font-size:12px;color:var(--muted)}}
table{{width:100%;border-collapse:collapse;background:var(--eye);border:2px solid var(--ink);border-radius:14px;overflow:hidden;font-size:14px}}
th{{background:var(--leaf);color:var(--eye);text-align:left;padding:8px 10px;font-weight:600}}td{{padding:7px 10px;border-top:1px solid var(--sand);vertical-align:top}}
tr.vencido td{{background:#FDE4D3}}.celda-barra{{white-space:nowrap}}.mini{{display:inline-block;height:10px;border-radius:0 3px 3px 0;margin-right:6px;max-width:120px}}
.notas{{color:var(--muted);font-size:13px}}td.ellos{{color:var(--duna);font-weight:700}}
.chip{{display:inline-block;padding:2px 10px;border-radius:999px;font-size:12.5px;font-weight:800;background:var(--c);border:2px solid var(--c);color:var(--t,var(--ink));white-space:nowrap}}
.estado{{padding:1px 8px;border-radius:999px;font-size:12px;font-weight:700;background:var(--sand)}}
.e-si{{background:var(--lima)}}.e-negociando{{background:var(--gold)}}.e-respondio{{background:#CFE8C2}}.e-rechazado{{background:#F3C9B8}}
.filtros{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}}.filtros button{{border:2px solid var(--ink);background:var(--eye);border-radius:999px;padding:4px 12px;font:inherit;cursor:pointer}}
.filtros button.on{{background:var(--selva);color:var(--eye)}}.filtros input{{border:2px solid var(--ink);border-radius:999px;padding:4px 12px;font:inherit;margin-left:auto}}
.vacio{{color:var(--muted);font-style:italic}}details{{margin-top:8px}}ul{{margin:0;padding-left:20px}}
[data-tip]{{position:relative}}[data-tip]:hover::after{{content:attr(data-tip);position:absolute;left:50%;bottom:100%;transform:translateX(-50%);background:var(--ink);color:var(--eye);padding:4px 8px;border-radius:6px;font-size:12px;white-space:nowrap;z-index:5}}
footer{{text-align:center;color:var(--muted);font-size:12px;padding:20px}}
</style></head><body>
<header>{f'<img src="{logo}" alt="Reino Selva">' if logo else ""}<div><h1>Colaboraciones y proveedores</h1><p>{esc(titulo_tanda)}</p></div></header>
<main>
<section><div class="resumen">{esc(t.get("resumen", "Sin resumen de tanda."))}</div></section>
<section><div class="tiles">{tiles_html}</div></section>
<div class="verpista" role="group" aria-label="Ver tarjetas de"><span class="nota" style="margin:0">Ver tarjetas de:</span>
<button type="button" data-v="" class="on">Las dos</button>
<button type="button" data-v="C">🎬 Colaboraciones ({sum(1 for d in decis + borr if d.get("pista") == "C")})</button>
<button type="button" data-v="P">🛒 Proveedores ({sum(1 for d in decis + borr if d.get("pista") == "P")})</button></div>
{f'<section><h2>Mantener el hilo abierto</h2><p class="nota">Marcas que dijeron sí o estaban negociando y se han quedado paradas. Lo último que nos dijeron y lo que les contestaría para seguir en contacto sin comprometer nada. Retócalo y elige «Enviar así», «Programar» (con fecha) o «No enviar».</p>{LEYENDA_PRIO}{hilos_html}</section>' if hilos_html else ""}
<section><h2>Necesitan tu decisión</h2>{LEYENDA_PRIO}<p class="nota">Primero lo que te toca contestar a ti (lo más antiguo arriba); después, lo que esperamos de ellos.</p><p id="hint-decis" class="nota">Contéstame en el chat de Claude.</p>{decis_html}</section>
{f'<section><h2>Mensajes nuevos para revisar ({len(borr)})</h2><p class="nota">Así saldrían. Dale a «Enviar así», corrige lo que no te guste o descártalo. Con lo que corrijas aprendo cómo te gusta escribir.</p><p><button type="button" id="todos-ok" class="guardar" hidden>Enviar así todos los que no he tocado</button></p>{borr_html}</section>' if borr else ""}
<section><h2>Respuestas de esta tanda</h2>{resp_html}</section>
<section class="grid2"><div><h2>Conseguido</h2>{conseg_html}</div><div><h2>Dinero sobre la mesa</h2>{dinero_html}</div></section>
<section><h2>Embudo por pista</h2><div class="grid2">{embudo(contactos, "C")}{embudo(contactos, "P")}</div></section>
<section><h2>Mensajes por tanda</h2><div class="tarjeta">{historico(tandas)}</div></section>
<section><h2>Qué asuntos y mensajes funcionan</h2>{tabla_variantes(variantes)}</section>
<section><h2>Próximos pasos</h2>{prox_html}</section>
<section><h2>Enviado en esta tanda</h2><div class="grid2">{"".join(enviados)}</div></section>
<section class="grid2"><div class="tarjeta"><h3>Incidencias</h3>{lista(t.get("incidencias") or [])}</div>
<div class="tarjeta"><h3>Próxima tanda</h3>{lista(t.get("proxima") or [])}</div></section>
<section><h2>Todos los contactos</h2>
<div class="tctl"><input id="buscar" type="search" placeholder="Buscar marca o texto" aria-label="Buscar">
<select id="fp" aria-label="Pista"><option value="">Las dos pistas ({len(contactos)})</option>{sel_p}</select>
<select id="fe" aria-label="Estado"><option value="">Cualquier estado</option>{sel_e}</select>
<select id="fpp" aria-label="Filas por página"><option value="15">15 por página</option><option value="30" selected>30 por página</option><option value="60">60 por página</option></select>
<button type="button" id="limpiar">Quitar filtros</button></div>
<p class="nota" id="cuenta" aria-live="polite"></p>
<div class="scroll"><table id="contactos"><thead><tr><th data-k="p" aria-sort="none"><button type="button">Pista</button></th><th data-k="m" aria-sort="none"><button type="button">Marca</button></th><th data-k="em" aria-sort="none"><button type="button">Email usado</button></th><th data-k="ig" aria-sort="none"><button type="button">Instagram</button></th><th data-k="fe" aria-sort="none"><button type="button">Email</button></th><th data-k="dm" aria-sort="none"><button type="button">DM</button></th><th data-k="sg" aria-sort="none"><button type="button">Seguimiento</button></th><th data-k="u" aria-sort="none"><button type="button">Último</button></th><th data-k="e" aria-sort="ascending"><button type="button">Estado</button></th><th data-k="px" aria-sort="none"><button type="button">Próximo paso</button></th><th data-k="rv" aria-sort="none"><button type="button">Revisado</button></th></tr></thead><tbody id="tb"></tbody></table></div>
<div class="pag"><button type="button" id="prev">‹ Anterior</button><span id="pinfo"></span><button type="button" id="next">Siguiente ›</button></div>
<script type="application/json" id="datos-c">{datos_c}</script></section>
</main><footer>Generado {dt.datetime.now():%d-%m-%Y %H:%M} · skill reinoselva-collabs</footer>
<script>
{{
const C=JSON.parse(document.getElementById('datos-c').textContent||'[]');
const EO={{si:0,negociando:1,respondio:2,enviado:3,pendiente:4,cerrado:5,rechazado:6}};
const st={{q:'',p:'',e:'',k:'e',dir:1,pg:0,pp:30}};
const $=id=>document.getElementById(id);
const esc=x=>String(x==null?'':x).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
const clave=(r,k)=>k==='e'?EO[r.e]:String(r[k]||'').toLowerCase();
const COLS=[['p','Pista'],['m','Marca'],['em','Email usado'],['ig','Instagram'],['fe','Email'],['dm','DM'],['sg','Seguimiento'],['u','Último'],['e','Estado'],['px','Próximo paso'],['rv','Revisado']];
function celda(r,k){{
 if(k==='p')return '<span class="chip" style="--c:'+(r.p==='C'?'#1F6E2B;--t:#FFF8E6':'#F2910A;--t:#0A1808')+'"><span aria-hidden="true">'+(r.p==='C'?'🎬':'🛒')+'</span> '+esc(r.pn)+'</span>';
 if(k==='m')return '<b>'+esc(r.m)+'</b>';
 if(k==='e')return '<span class="estado e-'+esc(r.e)+'">'+esc(r.en)+'</span>';
 return esc(r[k]);
}}
function pinta(){{
 const q=st.q.toLowerCase();
 let f=C.filter(r=>(!st.p||r.p===st.p)&&(!st.e||(st.e==='ellos'?(r.el&&r.e!=='rechazado'&&r.e!=='cerrado'):r.e===st.e))&&(!q||Object.values(r).join(' ').toLowerCase().includes(q)));
 f.sort((a,b)=>{{const x=clave(a,st.k),y=clave(b,st.k);return (x<y?-1:x>y?1:a.m.localeCompare(b.m))*st.dir;}});
 const np=Math.max(1,Math.ceil(f.length/st.pp));if(st.pg>=np)st.pg=np-1;
 $('tb').innerHTML=f.slice(st.pg*st.pp,(st.pg+1)*st.pp).map(r=>'<tr>'+COLS.map(([k])=>'<td'+(k==='u'&&r.el?' class="ellos"':'')+'>'+celda(r,k)+'</td>').join('')+'</tr>').join('')||'<tr><td colspan="11" class="vacio">Ningún contacto con estos filtros.</td></tr>';
 $('cuenta').textContent=f.length+' de '+C.length+' contactos';
 $('pinfo').textContent='Página '+(st.pg+1)+' de '+np;
 $('prev').disabled=st.pg===0;$('next').disabled=st.pg>=np-1;
 document.querySelectorAll('#contactos th').forEach(th=>th.setAttribute('aria-sort',th.dataset.k===st.k?(st.dir>0?'ascending':'descending'):'none'));
}}
$('buscar').oninput=e=>{{st.q=e.target.value.trim();st.pg=0;pinta();}};
$('fp').onchange=e=>{{st.p=e.target.value;st.pg=0;pinta();}};
$('fe').onchange=e=>{{st.e=e.target.value;st.pg=0;pinta();}};
$('fpp').onchange=e=>{{st.pp=+e.target.value;st.pg=0;pinta();}};
$('limpiar').onclick=()=>{{st.q='';st.p='';st.e='';st.pg=0;$('buscar').value='';$('fp').value='';$('fe').value='';pinta();}};
$('prev').onclick=()=>{{if(st.pg>0){{st.pg--;pinta();}}}};
$('next').onclick=()=>{{st.pg++;pinta();}};
document.querySelectorAll('#contactos th').forEach(th=>th.querySelector('button').onclick=()=>{{const k=th.dataset.k;st.dir=(st.k===k)?-st.dir:1;st.k=k;st.pg=0;pinta();}});
pinta();
}}
{{
const vb=[...document.querySelectorAll('.verpista button')];
vb.forEach(b=>b.onclick=()=>{{vb.forEach(x=>x.classList.toggle('on',x===b));const v=b.dataset.v;
 document.querySelectorAll('.decision[data-pista]').forEach(c=>c.style.display=(!v||c.dataset.pista===v)?'':'none');}});
}}
{{
const cards=[...document.querySelectorAll('.decision[data-id]')];
async function conDb(){{
 if(!cards.length||!window.claude||typeof window.claude.use!=='function')return;
 let db=null;try{{db=await window.claude.use('db');}}catch(e){{db=null;}}
 if(!db)return;
 document.getElementById('hint-decis').textContent='Contesta aquí y escríbeme «listo» en el chat: sigo con tus respuestas. Tu respuesta en una tarjeta vale como tu OK solo para eso.';
 for(const c of cards){{
  const f=c.querySelector('.resp-form'),st=c.querySelector('.estado-r'),ta=c.querySelector('textarea.coment'),ed=c.querySelector('textarea.ed');
  const pg=c.querySelector('.prog'),pin=pg?pg.querySelector('input'):null;let op='';
  f.hidden=false;
  const marca=b=>{{op=b;c.querySelectorAll('.opciones button').forEach(x=>x.classList.toggle('on',x.dataset.o===b));if(pg)pg.hidden=(b!=='programar');}};
  c.querySelectorAll('.opciones button').forEach(b=>b.onclick=()=>marca(b.dataset.o));
  let ref;try{{ref=db.doc('respuestas/'+c.dataset.id);}}catch(e){{f.hidden=true;continue;}}
  try{{const s=await ref.get();if(s.exists){{const d=s.data()||{{}};marca(String(d.opcion||''));ta.value=String(d.texto||'');
   if(ed&&d.borrador_final)ed.value=String(d.borrador_final);if(pin&&d.programar_fecha)pin.value=String(d.programar_fecha);
   st.textContent=d.procesada?'Hecho ✓':'Guardada ✓';}}}}catch(e){{}}
  let ocupado=false;
  c._marca=marca;c._tocada=()=>!!op||!!ta.value.trim()||st.textContent!=='';
  c.querySelector('.guardar').onclick=async()=>{{
   if(ocupado)return;if(!op&&!ta.value.trim()){{st.textContent='Elige una opción o escribe algo';return;}}
   if(op==='programar'&&!(pin&&pin.value)){{st.textContent='Pon la fecha de envío';return;}}
   ocupado=true;st.textContent='Guardando…';
   const n=new Date(),p=x=>String(x).padStart(2,'0');
   const lab=[...c.querySelectorAll('.opciones button')].find(x=>x.dataset.o===op);
   try{{await ref.set({{id:c.dataset.id,tipo:c.dataset.tipo||'decision',marca:c.dataset.marca,pista:c.dataset.pista,pregunta:c.querySelector('.preg').textContent,
     opcion:op,opcion_texto:lab?lab.textContent:'',texto:ta.value.trim(),borrador_final:ed?ed.value:'',programar_fecha:(op==='programar'&&pin)?pin.value:'',
     fecha:n.getFullYear()+'-'+p(n.getMonth()+1)+'-'+p(n.getDate())+' '+p(n.getHours())+':'+p(n.getMinutes()),procesada:false}});
     st.textContent='Guardada ✓';}}catch(e){{st.textContent='No se pudo guardar: contéstalo en el chat';}}
   ocupado=false;}};
 }}
 const todos=document.getElementById('todos-ok');
 if(todos){{todos.hidden=false;todos.onclick=()=>{{
  cards.filter(c=>c.dataset.tipo==='borrador'&&c._tocada&&!c._tocada()).forEach(c=>{{c._marca('enviar');c.querySelector('.guardar').click();}});}};}}
}}
conDb();
}}
</script></body></html>"""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    datos = Path(args[0]).expanduser() if args else Path.home() / "Documents" / "ReinoSelva" / "colaboraciones"
    if not datos.exists():
        sys.exit(f"No existe la carpeta de datos {datos}")
    salida = datos / "informes"
    salida.mkdir(exist_ok=True)
    contenido = construir(datos)
    f = salida / f"informe-{dt.datetime.now():%Y-%m-%d-%H%M}.html"
    f.write_text(contenido, encoding="utf-8")
    (salida / "ultimo.html").write_text(contenido, encoding="utf-8")
    print(f)
    if "--no-abrir" not in sys.argv:
        webbrowser.open(f.resolve().as_uri())


if __name__ == "__main__":
    main()
