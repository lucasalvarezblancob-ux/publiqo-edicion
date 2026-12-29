"""planos_vacios.py: planos que NO APORTAN. Se lanza desde out/<slug>/ después de paso3_plan.py (antes de renderizar).
Mira TODOS los planos, los principales y los recursos, con el registro visual (campo `aporta`: accion, reaccion, habla, dato,
gracia, sitio o nada; ENCARGO_REGISTRO_VISUAL.md) y lo que se oye encima, y saca:
  NADA       pared, techo, suelo, barrido, la cámara pegada al cuerpo: el espectador no ve nada mientras suena la voz
  SOBRA      el plano está bien, pero empieza o acaba en nada: se recorta
  RECURSO    un recurso que no enseña nada, o con nota 0-1 en el registro (la pista vacía con la gente diminuta al fondo)
  NO NOMBRA  un recurso que enseña un SITIO que la voz no nombra, salvo que sea un plano bonito (nota 3)
  SE PARECE  el mismo clip de recurso, con la misma imagen, en dos sitios
Para cada uno imprime el minuto, el bruto, lo que dice el registro y LO QUE SE DICE encima, y hace la hoja trabajo/vacios.jpg
(inicio, medio y final). Mírala y decide cada uno (base/preferencias.md -> «Paredes»):
  - no se dice nada que importe (reencuadres, «ahora sí», «no sé si va») -> FUERA del EDL (se acorta la pieza);
  - se dice algo -> BROLL de AQUELLO de lo que habla (el animal, la planta, el pez, lo que señala), de los mismos brutos
    (registro visual: mejores_recursos) o del archivo del creador; si no hay nada de eso, la cara de quien escucha (la suya si es quien
    habla) o un plano bonito del sitio;
  - es un desplazamiento con sentido (va al cuadro eléctrico) -> se queda, pero sin zoom y corto.
Lo gracioso (`aporta: gracia`) no sale nunca. Lo que se deje a propósito se apunta en plan.py, SIEMPRE con su motivo:
  VACIOS_OK = {"m:ss": "por qué",                              por minuto de salida (si el montaje cambia, hay que moverlo)
               (clip, segundo): "por qué",                     por trozo de bruto: aguanta aunque cambie el montaje
               ("@tour", "@tour_fin"): "enseña la casa"}       de un ancla a otra, el SITIO es el tema: ahí andar o enseñar un
                                                               pasillo vale; la cámara pegada al cuerpo o a oscuras, no
Los registros de antes, sin `aporta`, siguen valiendo: se deduce de `tipo`, `que` y `sujeto`.
Por qué: Lucas, prueba-3 v2 (2026-11-15), siete de diez correcciones eran paredes («no puede ser que se vea una pared así; al
menos un plano que tenga que ver con lo que habla»); y casa-creadores v1 (2026-11-25): se saltaba los recursos, daba por
bueno todo lo que tuviera una cara y marcaba como malo enseñar la casa (~13 avisos falsos de 27)."""
import glob, json, os, re, subprocess, sys
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
from comun import ANALISIS, ALTO, ANCHO, FPS, IDIOMA, TRABAJO, TRANSCRIPCIONES, Linea, de_panel, fuente, norm, palabras, video
from dinamica import Caras

sys.path.insert(0, os.getcwd()); import plan
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(errors="replace")
# Registro SIN `aporta`: qué cuenta como «pared»: tramos de transición o barrido; «lugar» cuyo sujeto es una pared o el techo; y los
# «evitar» del registro por pared, barrido, giro, cámara movida o pegada al cuerpo. NO cuentan los tramos en que hace algo (accion,
# manos, a_camara): ahí hay sujeto aunque no se le vea la cara.
PARED = re.compile(r"pared|techo|suelo", re.I)
MALO = re.compile(r"pared|barrido|giro|movid|borros|pegada al|torso|hombro|piernas|sin sujeto|caminata|desenfoc|se aparta", re.I)
PEGADA = re.compile(r"pegada|contra su (torso|cuerpo|pecho)|barrido|tapa(da)? la (cámara|lente)", re.I)
OSCURO = re.compile(r"negr[oa]|oscur|borros", re.I)      # ni siquiera cuando el tema es el sitio: a oscuras o borroso, el sitio no se ve
VACIA = set("ante bajo cada como con contra cosa cual cuando desde donde ella ellos entre esta estan estar este esto estos esas esos hace hacia hasta luego "
            "mientras misma mismo mucho muchas muchos nada para pero plano planos porque quien sobre solo tambien tiene tienen toda todo todas todos tras "
            "unas unos creador camara cuadro imagen lado fondo primer grande pequeno izquierda derecha arriba abajo delante detras".split())
def raices(txt):
    """Palabras con contenido de un texto, sin plural ni género («casas» = «casa»)."""
    return {re.sub(r"(es|s)?$", "", p).rstrip("aeo") for p in (norm(x) for x in re.findall(r"[^\W\d_]+", txt or "")) if len(p) >= 4 and p not in VACIA}
PASA = ("accion", "reaccion", "dato", "gracia")      # pasa algo o se ve una cosa: vale aunque el plano sea flojo (nota 1)
def nombra(que, dicho):
    """¿Lo que se dice nombra algo de lo que se ve?"""
    b = raices(dicho); return any(x == y or (min(len(x), len(y)) >= 5 and (x.startswith(y) or y.startswith(x))) for x in raices(que) for y in b)


def juzgar(x, dicho):
    """Qué da un tramo del registro: "nada", "sitio" o "bien"."""
    if x["aporta"]: return x["aporta"] if x["aporta"] in ("nada", "sitio") else "bien"
    if PEGADA.search(x["que"]) and x["tipo"] != "a_camara": return "nada"      # también un «accion» que acaba con la cámara contra el torso
    if x["tipo"] in ("transicion", "barrido"): return "sitio" if nombra(x["que"] + " " + x["sujeto"], dicho + " " + x["dice"]) else "nada"
    if x["tipo"] == "lugar": return "nada" if PARED.search(x["sujeto"] or x["que"][:40]) else "sitio"
    if x["tipo"] == "evitar": return "nada" if MALO.search(x["que"]) else "bien"
    return "bien"


reg, mejores = {}, []
for p in sorted(glob.glob(f"{ANALISIS}/visual/*.json")):
    d = json.load(open(p, encoding="utf-8")); c = d.get("clip") or os.path.basename(p)[:-5]; r = reg.setdefault(c, []); con = any(t.get("aporta") for t in d.get("tramos", []))
    r += [{"t0": t["t0"], "t1": t["t1"], "tipo": t.get("tipo", ""), "que": t.get("que", ""), "sujeto": t.get("sujeto", ""), "dice": t.get("dice", "") or "", "aporta": t.get("aporta", ""), "nota": t.get("recurso")} for t in d.get("tramos", [])]
    if not con: r += [{"t0": t["t0"], "t1": t["t1"], "tipo": "evitar", "que": t.get("por_que", ""), "sujeto": "", "dice": "", "aporta": "", "nota": None} for t in d.get("evitar", [])]
    mejores += [(c, m["t0"], m["t1"], m.get("que", ""), m.get("para", "")) for m in d.get("mejores_recursos", [])]
caras, L = Caras(TRABAJO), Linea()
mm = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
pisa = lambda x, t0, t1: min(t1, x["t1"]) - max(t0, x["t0"])


def unir(xs):
    """Tramos del registro seguidos, como uno solo."""
    r = []
    for x in sorted(xs, key=lambda x: x["t0"]):
        if r and x["t0"] - r[-1]["t1"] < 0.3: r[-1] = {**r[-1], "t1": max(r[-1]["t1"], x["t1"]), "que": r[-1]["que"] + "; " + x["que"]}
        else: r.append(x)
    return r


def dicho(o, n):
    """Lo que se oye entre los fotogramas o y o + n: la voz del montaje (piezas T) y la charla de las piezas V, de su transcripción."""
    s = [w["w"].strip() for w in L.palabras if o - 1 <= w["o0"] < o + n]
    for p in L.piezas:
        if p["k"] != "V" or p["o"] >= o + n or p["o"] + p["n"] <= o or not os.path.exists(f"{TRANSCRIPCIONES}/{p['clip']}.w.json"): continue
        a = (p["in"] + (max(o, p["o"]) - p["o"]) * p["speed"]) / FPS; b = (p["in"] + (min(o + n, p["o"] + p["n"]) - p["o"]) * p["speed"]) / FPS
        s += [w["p"].strip() for w in palabras(p["clip"]) if a <= w["t"] < b]
    return " ".join(s)


def con_cara(c, t0, t1):
    """[ancho de la cara, en partes del cuadro, o 0 si no se ve] en cada muestra (5 por segundo) entre t0 y t1. No cuenta la que se sale más de
    un tercio por un borde ni la diminuta del fondo (menos del 5 %); None si el bruto no tiene caras medidas."""
    caras.en(c, 0, 1); d = caras.c.get(c)
    if not d: return None
    i = round(t0 / d["paso"]); W = d.get("ancho", ANCHO)
    return [x[2] / W if x and x[2] >= 0.05 * W and min(x[0] + x[2] / 2, W) - max(x[0] - x[2] / 2, 0) > 0.67 * x[2] else 0 for x in d["caras"][i:max(int(t1 / d["paso"] + 0.75), i + 1)]]


# ---- lo que se deja a propósito ----
def fr(a): return L.ancla(a)
_ok = getattr(plan, "VACIOS_OK", {}); motivos = []; temas = []
for k, por in _ok.items():
    if not str(por or "").strip(): print(f"VACIOS_OK {k}: sin motivo, no cuenta. Escribe por qué se queda")
    elif isinstance(k, tuple) and not isinstance(k[1], (int, float)): temas.append((fr(k[0]), fr(k[1]), por))
def permitido(o, n, c, t0, t1):
    for k, por in _ok.items():
        if str(por or "").strip() and (k == f"{int(o / FPS // 60)}:{int(o / FPS % 60):02d}" or (isinstance(k, tuple) and k[0] == c and isinstance(k[1], (int, float)) and t0 - 0.5 <= k[1] <= t1 + 0.5)):
            motivos.append((o, por)); return True
    return False


# ---- plano a plano (una toma partida en varias escalas cuenta como uno) ----
g = []; vid = video()
for v in vid + [{**q, "b": 1} for q in de_panel(vid)]:      # al final, los clips de los paneles (PANEL): son recursos, a un lado de la cara
    a = g[-1] if g else None
    if a and v["b"] == a["b"] and a["clip"] == v["clip"] and a["speed"] == v["speed"] and a["o"] + a["n"] == v["o"] and abs(a["in"] + a["n"] * a["speed"] - v["in"]) <= 1: a["n"] += v["n"]
    else: g.append(dict(v))
hall, sin_reg = [], {}
for v in g:
    c, n = v["clip"], v["n"]; t0 = v["in"] / FPS; t1 = t0 + n * v["speed"] / FPS; dur = t1 - t0
    if n < round(0.5 * FPS): continue
    if c not in reg: sin_reg[c] = sin_reg.get(c, 0) + n / FPS; continue
    voz = dicho(v["o"], n); tapa = [x for x in reg[c] if pisa(x, t0, t1) > 0.05]
    tema = next((p for a, b, p in temas if a <= v["o"] < b), None)
    jz = [(x, juzgar(x, voz)) for x in tapa]
    if tema: jz = [(x, "sitio" if j == "nada" and not PEGADA.search(x["que"]) and not OSCURO.search(x["que"]) and x["tipo"] != "evitar" else j) for x, j in jz]
    nada = [x for x, j in jz if j == "nada"]; sitio = [x for x, j in jz if j == "sitio"]; que = None; a, b = t0, t1
    if v["b"]:
        flojo = [x for x in tapa if x["nota"] is not None and x["nota"] <= (0 if x["aporta"] in PASA else 1)]
        if any(x["t0"] <= t0 + 0.1 and pisa(x, t0, t1) >= 0.2 or pisa(x, t0, t1) >= 0.25 * dur for x in nada): que = ("RECURSO", nada[0], "no enseña nada")
        elif sum(pisa(x, t0, t1) for x in flojo) >= 0.5 * dur: que = ("RECURSO", flojo[0], f"nota {flojo[0]['nota']} de 3")
        elif IDIOMA in (None, "es") and voz and sum(pisa(x, t0, t1) for x in sitio if (x["nota"] or 0) < 3) >= 0.5 * dur and not any(nombra(x["que"] + " " + x["sujeto"], voz) for x in sitio): que = ("NO NOMBRA", sitio[0], "la voz no nombra este sitio")
    else:
        hay = con_cara(c, t0, t1); hay = hay if hay and sum(map(bool, hay)) >= 0.6 * len(hay) else None
        for x in unir(nada):
            i, f = max(t0, x["t0"]), min(t1, x["t1"]); m = con_cara(c, i, f)
            # El registro va al segundo y las refs aguantan sin nadie unos 2 s: por el medio de una toma cuenta desde 3 s; pegado a un corte, donde
            # basta con recortar, desde 1,5. En un barrido el detector ve caras borrosas o medias caras en el borde: no valen como «hay cara»
            if (f - i >= (1.5 if i <= t0 + 0.1 or f >= t1 - 0.1 else 3.0) or f - i >= max(0.5 * dur, 0.8)) and (not m or sum(map(bool, m)) < 0.5 * len(m) or x["tipo"] in ("transicion", "barrido") or PEGADA.search(x["que"])): que = ("NADA", x, f"{f - i:.1f} de {dur:.1f} s"); a, b = i, f; break
        # hay cara, pero se va antes del corte (o tarda en llegar) y en ese hueco no hay otra cosa que ver. Solo con la cara cerca (selfie, plano
        # medio: 10 % del ancho o más): de lejos, el detector la pierde sin que se haya ido
        if not que and hay and np.median([x for x in hay if x]) >= 0.1:
            paso = caras.c[c]["paso"]
            for h, fin in ((hay, False), (hay[::-1], True)):
                s = next(k for k, x in enumerate(h) if x) * paso; i, f = (t1 - s, t1) if fin else (t0, t0 + s)
                if 0.35 <= s <= 2.0 and all(j == "nada" or x["aporta"] in ("habla", "reaccion") or x["tipo"] == "a_camara" for x, j in jz if pisa(x, i, f) > 0.05):
                    x = next((x for x, j in jz if pisa(x, i, f) >= 0.5 * s), jz[0][0]); que = ("SOBRA", x, f"{'el final' if fin else 'el principio'}: {s:.1f} s sin cara"); a, b = i, f; break
    # sin nada del registro encima (el agente no describió ese trozo): no se sabe qué se ve -> a la hoja también
    # (prueba-3 v3, 12:55: pared mientras se mete al agua y el registro no tenía ese tramo)
    if not que and sum(pisa(x, t0, t1) for x in tapa) < 0.3 * dur and n >= FPS and (v["b"] or not hay): que = ("SIN REGISTRO", {"que": "el registro visual no describe este trozo: mírala", "aporta": "", "tipo": ""}, "")
    if que and not permitido(v["o"], n, c, t0, t1): hall.append((v["o"] / FPS + (a - t0) / v["speed"], c, a, b, *que, voz, bool(v["b"])))


def fotos_de(x, w=384):
    """Los fotogramas de un bruto en esos segundos (en orden), leyéndolo UNA vez: en 4K, abrirlo cuesta más que descodificar un par de segundos."""
    c, ts = x; h = 2 * round(w * ALTO / ANCHO / 2); n = w * h * 3; ent, pre = fuente(c, max(ts[0], 0), ts[-1] - ts[0])
    sel = "+".join(["isnan(prev_selected_t)"] + [f"gte(t,{t - ts[0]:.3f})*lt(prev_selected_t,{t - ts[0]:.3f})" for t in ts[1:]])
    for hw in (["-hwaccel", "cuda"], []):      # con la gráfica, 3 veces más rápido (como hoja_recursos.py)
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *hw, *ent, "-frames:v", str(len(ts)), "-fps_mode", "passthrough", "-vf", f"select='{sel}',{pre}scale={w}:{h}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True).stdout
        if len(raw) >= n * len(ts): break
    return [np.frombuffer(raw[k * n:(k + 1) * n], np.uint8).reshape(h, w, 3).copy() if len(raw) >= (k + 1) * n else np.zeros((h, w, 3), np.uint8) for k in range(len(ts))]
def fotos(xs):
    for c, _ in xs: fuente(c, 0)      # el perfil de color de cada bruto se mira y se guarda una vez, no a la vez desde varios hilos
    with ThreadPoolExecutor(4) as ex: return [i for r in ex.map(fotos_de, xs) for i in r]


# ---- el mismo clip de recurso, con la misma imagen, en dos sitios ----
# paso3 (REPETIDO) solo ve el MISMO trozo de bruto. En casa-creadores v1, la natación salía tres veces a los 84, 113 y 120 s del
# mismo clip y parecía el mismo plano. Se compara el color de 3 fotogramas de cada uno (de las hojas del paso 0), solo dentro del mismo
# clip: entre clips distintos, dos planos de la misma piscina dan lo mismo. Si el registro dice que en los dos se ve LO MISMO (mismo
# `sujeto`: «Lucas nadando de lado» y «Lucas nadando»), basta con que el color se parezca algo: la cámara se ha movido, pero es otra vez eso.
# El tráiler puede enseñar lo que luego sale en el cuerpo: cuenta si se repite dentro de uno de los dos, o si sale 3 veces.
PARECIDO, PARECIDO_MISMO = 0.72, 0.45; cuerpo = L.marcas.get("cuerpo", 0); rec = {}; reps = []; _hojas = {}
okr = {c for c, *_ in getattr(plan, "REPETIR_CLIP_OK", [])}; okt = getattr(plan, "REPETIR_OK", [])
def mini(c, t):
    """Miniatura del segundo t de un bruto, sacada de sus hojas del paso 0 (hojas_bruto.py: 6x6, 480x270, una por segundo); None si no hay."""
    k, n = divmod(int(t), 36); f = f"{ANALISIS}/visual/hojas/{c}_{k:02d}.jpg"
    if f not in _hojas: _hojas[f] = cv2.imread(f) if os.path.exists(f) else None
    im = _hojas[f]; y, x = n // 6 * 270, n % 6 * 480
    return im[y:y + 270, x:x + 480] if im is not None and im.shape[0] >= y + 270 else None
def tono(im): h = cv2.calcHist([cv2.cvtColor(im[30:], cv2.COLOR_BGR2LAB)], [0, 1, 2], None, [6, 12, 12], [0, 256, 64, 192, 64, 192]); return h / h.sum()      # sin la franja del rótulo
def asunto(c, t0, t1):
    """Las palabras del `sujeto` del registro en ese trozo, si es algo que se hace o una cosa (dos palabras o más: «Lucas» a secas no dice nada)."""
    x = max(reg.get(c, []), key=lambda x: pisa(x, t0, t1), default=None)
    r = raices(x["sujeto"]) if x and pisa(x, t0, t1) > 0 and x["aporta"] not in ("nada", "habla", "reaccion") else set(); return r if len(r) >= 2 else set()
for v in g:
    if v["b"]: rec.setdefault(v["clip"], []).append(v)
for c, vs in rec.items():
    if len(vs) < 2 or c in okr: continue
    T = [(v["in"] / FPS, v["in"] / FPS + v["n"] / FPS) for v in vs]; im = [[i for i in (mini(c, a + (b - a) * k) for k in (0.1, 0.5, 0.9)) if i is not None] for a, b in T]; H = [[tono(i) for i in x] for x in im]; S = [asunto(c, a, b) for a, b in T]
    gr = list(range(len(vs)))      # se encadenan: si el 1 se parece al 2 y el 2 al 3, son los tres
    for i in range(len(vs)):
        for j in range(i):
            if max((1 - cv2.compareHist(x, y, cv2.HISTCMP_BHATTACHARYYA) for x in H[i] for y in H[j]), default=0) >= (PARECIDO_MISMO if S[i] and S[i] == S[j] else PARECIDO): gr = [gr[j] if z == gr[i] else z for z in gr]
    for z in sorted(set(gr)):
        q = [k for k in range(len(vs)) if gr[k] == z and not any(cc == c and T[k][0] - 1 <= t <= T[k][1] + 1 for cc, t in okt)]; tr = sum(vs[k]["o"] < cuerpo for k in q)
        if len(q) >= 3 or tr > 1 or len(q) - tr > 1: reps.append((c, [vs[k]["o"] / FPS for k in q], [T[k][0] for k in q], [im[k][len(im[k]) // 2].copy() for k in q]))

# ---- salida ----
HOJA = "--sin-hoja" not in sys.argv      # --sin-hoja: solo la lista, en segundos (para volver a pasarlo después de corregir)
_q = [(c, (t0 + 0.1, (t0 + t1) / 2, max(t1 - 0.1, (t0 + t1) / 2)), f"{mm(s)} {clase} {c[-6:]}") for s, c, t0, t1, clase, *_ in hall] if HOJA else []
def rotulo(im, txt): cv2.rectangle(im, (0, 0), (384, 24), (0, 0, 0), -1); cv2.putText(im, txt, (5, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (80, 240, 240), 1); return im
h_ = 2 * round(384 * ALTO / ANCHO / 2); ims = [rotulo(i, r) for i, r in zip(fotos([q[:2] for q in _q]), [f"{r} {t:.1f}s" for _, ts, r in _q for t in ts])]
for s, c, t0, t1, clase, x, nota, voz, esb in hall:
    print(f"{mm(s)}  {clase}{' (' + nota + ')' if nota else ''}  {c} {t0:.1f}-{t1:.1f} ({t1 - t0:.1f} s)  registro: {x['aporta'] or x['tipo']}: {x['que'][:100]}")
    print(f"        se dice: «{voz[:140]}»")
    if esb and IDIOMA in (None, "es"):      # otro recurso de lo que se nombra, de los «mejores recursos» que aún no salen
        otros = [f"{m[0]} {m[1]:g}-{m[2]:g} s ({m[3][:60]})" for m in mejores if nombra(m[3], voz) and not any(v["clip"] == m[0] and v["in"] / FPS < m[2] and (v["in"] + v["n"]) / FPS > m[1] for v in g)][:3]
        if otros: print("        en los brutos, de eso, sin usar: " + " · ".join(otros))
for c, os_, ts, im in reps:
    print(f"{mm(os_[0])}  SE PARECE  {c}: sale {len(os_)} veces de recurso con la misma imagen: " + ", ".join(f"{mm(o)} ({t:.0f} s)" for o, t in zip(os_, ts)) + ". Deja una y busca otro clip, o REPETIR_OK = [(clip, segundo)]")
    if HOJA:
        while len(ims) % 6: ims.append(np.zeros((h_, 384, 3), np.uint8))
        ims += [rotulo(cv2.resize(i, (384, h_)), f"{mm(o)} SE PARECE {c[-6:]} {t:.0f}s") for o, t, i in zip(os_, ts, im)]
if ims:
    while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f"{TRABAJO}/vacios.jpg", np.vstack([np.hstack(ims[k:k + 6]) for k in range(0, len(ims), 6)]), [cv2.IMWRITE_JPEG_QUALITY, 75])
for o, por in sorted(set(motivos)): print(f"{mm(o / FPS)}  se queda a propósito: {por}")
for a, b, por in temas: print(f"{mm(a / FPS)}-{mm(b / FPS)}  el sitio es el tema: {por}")
if sin_reg: print(f"SIN MIRAR: {len(sin_reg)} clips sin registro visual ({sum(sin_reg.values()):.0f} s del vídeo): {', '.join(sorted(sin_reg)[:6])}{'…' if len(sin_reg) > 6 else ''}")
print(len(hall) + len(reps), "planos por mirar ->", f"{TRABAJO}/vacios.jpg" if ims else "(sin hoja)" if hall or reps else "nada")
