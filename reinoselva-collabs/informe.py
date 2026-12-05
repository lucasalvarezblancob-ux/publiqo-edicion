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
    return (f'<div class="tarjeta"><h3><span class="punto" style="background:{color}"></span>{nombre}</h3>'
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


def chip(pista):
    n, c = PISTAS.get(pista, ("—", "#3A7323"))
    return f'<span class="chip" style="--c:{c}">{esc(n)}</span>'


def construir(datos):
    contactos, variantes, tandas = cargar(datos)
    t = tandas[-1] if tandas else {}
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

    def form(si, no, otra, ph):
        return ('<div class="resp-form" hidden><div class="opciones">'
                f'<button type="button" data-o="si">{si}</button><button type="button" data-o="no">{no}</button>'
                f'<button type="button" data-o="otra">{otra}</button></div>'
                f'<textarea rows="2" placeholder="{ph}"></textarea>'
                '<button type="button" class="guardar">Guardar respuesta</button><span class="estado-r" role="status"></span></div>')

    def tarjeta_decision(d, i):
        negocia = bool(d.get("respuesta"))
        return (f'<div class="decision" data-tipo="decision" data-id="{esc(did(d, i))}" data-marca="{esc(d.get("marca"))}" data-pista="{esc(d.get("pista"))}">'
                f'{chip(d.get("pista"))}<h4>{esc(d.get("marca"))}</h4><p class="preg">{esc(d.get("pregunta"))}</p>'
                + (f'<p class="dice"><b>Lo que dicen:</b> {esc(d.get("dice"))}</p>' if d.get("dice") else "")
                + (f'<p class="borrador"><b>Propongo:</b> {esc(d.get("propuesta"))}</p>' if d.get("propuesta") else "")
                + (f'<div class="texto"><span>Respuesta que les enviaría</span>{esc(d.get("respuesta"))}</div>' if negocia else "")
                + (form("Enviar esta respuesta", "No, todavía no", "Cambiar algo", "Qué cambio, o qué les digo (opcional)") if negocia
                   else form("Sí, adelante", "No", "Otra cosa", "Comentario o respuesta (opcional)"))
                + "</div>")

    def tarjeta_borrador(b, i):
        bid = did({"id": b.get("id") or f"{t.get('fecha', HOY.isoformat())}-{t.get('numero', 0)}-b{i}"}, i)
        canal = "Email" if b.get("canal") == "email" else "DM de Instagram"
        return (f'<div class="decision mensaje" data-tipo="borrador" data-id="{esc(bid)}" data-marca="{esc(b.get("marca"))}" data-pista="{esc(b.get("pista"))}">'
                f'{chip(b.get("pista"))}<h4>{esc(b.get("marca"))}</h4>'
                f'<p class="preg">{esc(canal)} a {esc(b.get("a"))}</p>'
                + (f'<p><b>Asunto:</b> {esc(b.get("asunto"))}</p>' if b.get("asunto") else "")
                + f'<div class="texto">{esc(b.get("texto"))}</div>'
                + form("Enviar así", "No enviar", "Cambiar", "Qué cambio (tono, frase, dato…)")
                + "</div>")

    decis_html = "".join(tarjeta_decision(d, i) for i, d in enumerate(decis, 1)) \
        or '<p class="vacio">Nada pendiente de tu decisión. 🙌</p>'
    borr_html = ("".join(tarjeta_borrador(b, i) for i, b in enumerate(borr, 1))) if borr else ""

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
        enviados.append(f'<div class="tarjeta"><h3><span class="punto" style="background:{PISTAS[p][1]}"></span>{PISTAS[p][0]}</h3>'
                        + ("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>" if items else '<p class="vacio">Nada enviado.</p>')
                        + "</div>")

    filas_c = "".join(
        f'<tr data-p="{c["pista"]}" data-e="{c["clase"]}"><td>{chip(c["pista"])}</td><td><b>{esc(c["marca"])}</b></td>'
        f'<td>{esc(c["email"])}</td><td>{esc(c["ig"])}</td><td>{esc(c["f_email"])}</td><td>{esc(c["dm"])}</td>'
        f'<td>{esc(c["seg"])}</td><td class="{"ellos" if c["ellos"] else ""}">{esc(c["ultimo"])}</td>'
        f'<td><span class="estado e-{c["clase"]}">{esc(ETIQUETA[c["clase"]])}</span></td>'
        f'<td>{esc(c["proximo"])}</td><td>{esc(c["revisado"])}</td></tr>' for c in contactos)
    filtros = ('<div class="filtros"><button data-f="todos" class="on">Todos</button>'
               + "".join(f'<button data-f="p:{p}">{n}</button>' for p, (n, _) in PISTAS.items())
               + '<button data-f="e:ellos">Por contestar</button>'
               + "".join(f'<button data-f="e:{k}">{v}</button>' for k, v in ETIQUETA.items())
               + '<input type="search" placeholder="Buscar marca…" id="buscar"></div>')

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
.decision{{background:#fff;border:2px solid var(--tongue);border-radius:16px;padding:14px 16px;margin-bottom:10px}}
.decision h4{{margin:6px 0 4px;font-size:17px}}.opciones{{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 8px}}
.opciones button,.guardar{{border:2px solid var(--ink);background:var(--eye);border-radius:999px;padding:8px 16px;min-height:44px;font:inherit;font-weight:700;cursor:pointer}}
.opciones button.on{{background:var(--selva);color:var(--eye)}}.guardar{{background:var(--gold)}}.resp-form textarea{{width:100%;font-family:inherit;font-size:16px;line-height:1.4;border:2px solid var(--ink);border-radius:12px;padding:8px 10px;margin-bottom:8px}}
.estado-r{{margin-left:10px;font-weight:700;color:var(--selva)}}.aviso-chat{{background:#FDE4D3;border-radius:12px;padding:8px 12px}}.decision p{{margin:4px 0}}.borrador{{color:var(--muted)}}
.texto{{white-space:pre-wrap;background:var(--paper);border:1px solid var(--sand);border-radius:12px;padding:10px 12px;margin:8px 0;font-size:15px;line-height:1.45}}
.texto span{{display:block;font-size:12px;font-weight:700;color:var(--muted);margin-bottom:4px;white-space:normal}}
.mensaje{{border-color:var(--selva)}}#todos-ok{{border:2px solid var(--ink);border-radius:999px;padding:6px 14px;font:inherit;font-weight:700;cursor:pointer}}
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
.chip{{display:inline-block;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:700;border:2px solid var(--c);color:var(--ink);white-space:nowrap}}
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
<section><h2>Necesitan tu decisión</h2><p id="hint-decis" class="nota">Contéstame en el chat de Claude.</p>{decis_html}</section>
{f'<section><h2>Mensajes nuevos para revisar ({len(borr)})</h2><p class="nota">Así saldrían. Dale a «Enviar así», corrige lo que no te guste o descártalo. Con lo que corrijas aprendo cómo te gusta escribir.</p><p><button type="button" id="todos-ok" class="guardar" hidden>Enviar así todos los que no he tocado</button></p>{borr_html}</section>' if borr else ""}
<section><h2>Respuestas de esta tanda</h2>{resp_html}</section>
<section><h2>Dinero sobre la mesa</h2>{dinero_html}</section>
<section><h2>Embudo por pista</h2><div class="grid2">{embudo(contactos, "C")}{embudo(contactos, "P")}</div></section>
<section><h2>Mensajes por tanda</h2><div class="tarjeta">{historico(tandas)}</div></section>
<section><h2>Qué asuntos y mensajes funcionan</h2>{tabla_variantes(variantes)}</section>
<section><h2>Próximos pasos</h2>{prox_html}</section>
<section><h2>Enviado en esta tanda</h2><div class="grid2">{"".join(enviados)}</div></section>
<section class="grid2"><div class="tarjeta"><h3>Incidencias</h3>{lista(t.get("incidencias") or [])}</div>
<div class="tarjeta"><h3>Próxima tanda</h3>{lista(t.get("proxima") or [])}</div></section>
<section><h2>Todos los contactos ({len(contactos)})</h2>{filtros}
<table id="contactos"><tr><th>Pista</th><th>Marca</th><th>Email usado</th><th>Instagram</th><th>Email</th><th>DM</th><th>Seguimiento</th>
<th>Último</th><th>Estado</th><th>Próximo paso</th><th>Revisado</th></tr>{filas_c}</table></section>
</main><footer>Generado {dt.datetime.now():%d-%m-%Y %H:%M} · skill reinoselva-collabs</footer>
<script>
{{
const filas=[...document.querySelectorAll('#contactos tr[data-p]')];let f='todos';
function aplica(){{const q=document.getElementById('buscar').value.toLowerCase();filas.forEach(r=>{{
 const ok=f==='todos'||(f.startsWith('p:')&&r.dataset.p===f.slice(2))||(f==='e:ellos'&&r.querySelector('td.ellos'))||(f.startsWith('e:')&&r.dataset.e===f.slice(2));
 r.style.display=ok&&r.textContent.toLowerCase().includes(q)?'':'none';}});}}
document.querySelectorAll('.filtros button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.filtros button').forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;aplica();}});
document.getElementById('buscar').oninput=aplica;
}}
{{
const cards=[...document.querySelectorAll('.decision[data-id]')];
async function conDb(){{
 if(!cards.length||!window.claude||typeof window.claude.use!=='function')return;
 let db=null;try{{db=await window.claude.use('db');}}catch(e){{db=null;}}
 if(!db)return;
 document.getElementById('hint-decis').textContent='Contesta aquí: tus respuestas se guardan y Claude sigue con ellas cuando le escribas «listo» (o en la próxima tanda).';
 for(const c of cards){{
  const f=c.querySelector('.resp-form'),st=c.querySelector('.estado-r'),ta=c.querySelector('textarea');let op='';
  f.hidden=false;
  const marca=b=>{{op=b;c.querySelectorAll('.opciones button').forEach(x=>x.classList.toggle('on',x.dataset.o===b));}};
  c.querySelectorAll('.opciones button').forEach(b=>b.onclick=()=>marca(b.dataset.o));
  let ref;try{{ref=db.doc('respuestas/'+c.dataset.id);}}catch(e){{f.hidden=true;continue;}}
  try{{const s=await ref.get();if(s.exists){{const d=s.data()||{{}};marca(String(d.opcion||''));ta.value=String(d.texto||'');st.textContent='Guardada ✓';}}}}catch(e){{}}
  let ocupado=false;
  c._marca=marca;c._tocada=()=>!!op||!!ta.value.trim()||st.textContent==='Guardada ✓';
  c.querySelector('.guardar').onclick=async()=>{{
   if(ocupado)return;if(!op&&!ta.value.trim()){{st.textContent='Elige una opción o escribe algo';return;}}
   ocupado=true;st.textContent='Guardando…';
   const n=new Date(),p=x=>String(x).padStart(2,'0');
   try{{await ref.set({{id:c.dataset.id,tipo:c.dataset.tipo||'decision',marca:c.dataset.marca,pista:c.dataset.pista,pregunta:c.querySelector('.preg').textContent,
     opcion:op,texto:ta.value.trim(),fecha:n.getFullYear()+'-'+p(n.getMonth()+1)+'-'+p(n.getDate())+' '+p(n.getHours())+':'+p(n.getMinutes()),procesada:false}});
     st.textContent='Guardada ✓';}}catch(e){{st.textContent='No se pudo guardar: contéstalo en el chat';}}
   ocupado=false;}};
 }}
 const todos=document.getElementById('todos-ok');
 if(todos){{todos.hidden=false;todos.onclick=()=>{{
  cards.filter(c=>c.dataset.tipo==='borrador'&&c._tocada&&!c._tocada()).forEach(c=>{{c._marca('si');c.querySelector('.guardar').click();}});}};}}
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
