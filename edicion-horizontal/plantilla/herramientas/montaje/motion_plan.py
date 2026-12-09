"""Estilo MOTION (estudio): de BLOQUES y MOTION de plan.py a items "m_*" de capas.json (los pinta estudio/src/comun/Motion.tsx).
Solo actúa si plan.py los pide; sin ellos, paso3_plan.py no cambia nada. Reglas y números: base/refs/estudio/estilos/motion.md.

  BLOQUES  un tramo en que el gráfico manda y el presentador se aparta: [(ancla, segundos, {modo, tema, caja, lado, whoosh})]
           modo  "pantalla"  blur cut: el presentador se va desenfocándose y queda el lienzo; vuelve con asentamiento (camposgym)
                 "tarjeta"   el presentador se encoge a una tarjeta redondeada en "caja" [x0, y0, x1, y1] (Aleix Treso)
                 "partida"   pantalla partida: el presentador a un "lado" en tarjeta, el gráfico en el otro (Matt Penny, Adrián)
                 "gris"      el presentador se lava a gris y el gráfico va encima (Arnas St)
           tema  "oscuro" | "claro" | "gris" (Motion.tsx TEMAS). Sin modo ni tema, los del preajuste (MOTION_PREAJUSTE).
  MOTION   piezas: [(ancla, segundos, "tipo", {datos})], tipo = palabras, rotulo, lista, cifra, captura, clip, iconos,
           tecleo, capitulo, slam, sello, pildoras, cta, comparacion, diagrama, barras, titular (motion.md § 5).
           Dentro de un BLOQUE toman su tema y su zona libre; fuera, van sobre el presentador (al lado contrario de la cara).
           Tiempos dentro de una pieza: un número = segundos desde su entrada; un ancla = esa palabra (las filas de una
           lista, 0,9 s antes: «en»; los zooms y marcas de una captura, en la palabra).
El presentador de un bloque sale del montaje LIMPIO (paso4_render.py lo saca antes de las capas: trabajo/limpio/tNNN.mp4)."""
import os, subprocess
import cv2

# Preajustes (motion.md § 1): la familia decide lienzo, transición y cómo se aparta el presentador.
PREAJUSTES = {
    "camara": {"modo": "pantalla", "tema": "oscuro"},            # camposgym: blur cut a bloques a pantalla completa
    "pantalla": {"modo": "partida", "tema": "claro"},            # Adrián Sáenz / Matt Penny: maqueta y pantalla partida
    "explicador": {"modo": "tarjeta", "tema": "claro"},          # Aleix Treso / vidIQ / Yeray: presentador encogido
}
# Transiciones medidas (fotogramas a 30 fps; motion.md § 3). Se escalan a los fps del vídeo.
TRANS = {
    "sale": 5, "blur_sale": 24,                       # blur cut, salida del presentador: 3–6 f, desenfoque 0 → 10–30 (CG)
    "vuelve": 6, "blur_vuelve": 30,                   # vuelta: 4–10 f ease-out expo, 24–56 → 0
    "asienta": 40, "asienta_esc": 1.12,               # asentamiento: ×1,06–1,14 → 1 en 40–42 f ease-out expo (CG)
    "encoge": 5,                                       # encogido a tarjeta: 5 f ease-out expo (AT)
    "disuelve": 14, "blur_disuelve": 30,              # disolución con desenfoque: 10–23 f, 25–40 px (AS)
    "lava": 10,                                        # lavado a gris (ARN)
}
CAJA_TARJETA = [0.62, 0.56, 0.955, 0.93]              # AT: el presentador abajo a la derecha, ≈1/3 del ancho
RADIO = 0.028                                         # radio de tarjeta en fracción del alto (≈30 px a 1080p; refs 10–40)


def _zona_libre(modo, caja, lado):
    """Dónde caben las piezas de un bloque (fracciones del cuadro)."""
    if modo in ("pantalla", "gris"): return [0.06, 0.09, 0.94, 0.91]
    x0, y0, x1, y1 = caja
    izq = [0.05, 0.08, x0 - 0.03, 0.92]; der = [x1 + 0.03, 0.08, 0.95, 0.92]; arr = [0.05, 0.07, 0.95, y0 - 0.03]
    area = lambda z: max(0, z[2] - z[0]) * max(0, z[3] - z[1])
    return max((izq, der, arr), key=area)


def items_motion(plan, L, F, FPS, ajuste, cara_en, estudio, idioma):
    """Items m_* de capas.json. cara_en(f) → (x, y, ancho) de la cara en pantalla o None."""
    BLOQUES, MOTION = getattr(plan, "BLOQUES", []), getattr(plan, "MOTION", [])
    if not BLOQUES and not MOTION: return []
    pre = PREAJUSTES.get(getattr(plan, "MOTION_PREAJUSTE", None) or ajuste("MOTION_PREAJUSTE", "camara"), PREAJUSTES["camara"])
    tr = {**TRANS, **ajuste("MOTION_TRANS", {})}; k = lambda n: max(1, round(tr[n] * FPS / 30))
    items, bloques = [], []
    for nb, (a, seg, *op) in enumerate(BLOQUES):
        o = {**pre, **(op[0] if op else {})}; f0 = L.ancla(a) + 1; D = F(seg); modo = o["modo"]
        tema = (op[0] if op else {}).get("tema") or ("gris" if modo == "gris" else o["tema"])      # el lavado a gris va al tablero gris (ARN) salvo que pidan otro
        lado = o.get("lado", "der"); caja = o.get("caja") or (CAJA_TARJETA if modo == "tarjeta" else ([0.52, 0.1, 0.96, 0.9] if lado == "der" else [0.04, 0.1, 0.48, 0.9]))
        card = {"x": caja[0], "y": caja[1], "w": caja[2] - caja[0], "h": caja[3] - caja[1], "r": RADIO}
        fin = D; sons = []
        ini = f0      # desde cuándo hace falta el presentador limpio (el blur cut empieza ANTES del corte)
        if modo == "pantalla":
            # Blur cut de verdad (CG, tira a 1 f): el presentador se desenfoca SIN fundirse en los `sale` f de antes del
            # ancla y en el ancla hay CORTE al gráfico (que entra con su blur-in); a la vuelta, corte al presentador
            # desenfocado y ×1,12, que se enfoca en `vuelve` f y se asienta en `asienta`. Nada de fundido cruzado: en la
            # primera prueba el título de la lista se veía 3 f sobre el presentador aún nítido.
            s, e, asi = k("sale"), k("vuelve"), k("asienta"); ini = f0 - s
            kf = [[0, {}], [s - 1, {"blur": tr["blur_sale"] * 0.7}, "in"], [s, {"blur": tr["blur_sale"], "op": 0}, "lineal"],
                  [s + D - 1, {"op": 0, "blur": tr["blur_vuelve"], "esc": tr["asienta_esc"]}], [s + D, {"op": 1, "blur": tr["blur_vuelve"], "esc": tr["asienta_esc"]}, "lineal"],
                  [s + D + e, {"blur": 0, "esc": 1 + (tr["asienta_esc"] - 1) * 0.55}, "expo_out"], [s + D + asi, {"esc": 1}, "expo_out"]]
            fin = s + D + asi; lienzo_fin = D
            # whoosh en ≈40 % de las entradas de bloque (CG-sano, CG-carbos), 0,3 s antes del corte; "whoosh": True/False manda
            if o.get("whoosh", nb % 5 in (0, 2)): sons.append(["whoosh-short", 0.30, -F(0.3)])
        elif modo == "tarjeta":
            c = k("encoge"); kf = [[0, {}], [c, card, "expo_out"], [D - c, card], [D, {}, "expo_out"]]; lienzo_fin = D
            if o.get("whoosh", True): sons.append(["whoosh-short", 0.16, -F(0.15)])      # AT: en casi todos los encogidos, bajo (−9 a −23 dB)
        elif modo == "partida":
            d = k("disuelve"); m = {kk: (1 if kk in ("w", "h") else 0) + (v - (1 if kk in ("w", "h") else 0)) * 0.5 for kk, v in card.items()}
            kf = [[0, {}], [d // 2, {**m, "blur": tr["blur_disuelve"]}, "in_out"], [d, card, "in_out"], [D - d, card], [D - d // 2, {**m, "blur": tr["blur_disuelve"]}, "in_out"], [D, {}, "in_out"]]
            lienzo_fin = D
        else:   # gris
            l_ = k("lava"); kf = [[0, {}], [l_, {"gris": 1, "sat": 0}, "in_out"], [D - l_, {"gris": 1, "sat": 0}], [D, {}, "in_out"]]; lienzo_fin = D
        cara = cara_en(f0 + 2)
        base = {"t": "m_base", "f0": ini, "f1": ini + fin, "kf": kf, "tema": tema, "ay": round(cara[1], 3) if cara else 0.38, "cx": round(cara[0], 3) if cara else 0.5}
        if modo != "gris": items.append({"t": "m_lienzo", "f0": f0, "f1": f0 + lienzo_fin, "tema": tema, **({"sons": sons} if sons else {})})
        elif sons: base["sons"] = sons
        items.append(base)
        for b_ in bloques:      # dos bloques seguidos: el anterior acaba donde entra el nuevo (y sus piezas, con él)
            if b_["f0"] < ini < b_["f1"]:
                print(f"AVISO MOTION: el bloque de {b_['f0'] / FPS:.1f} s duraba {(b_['f1'] - ini) / FPS:.1f} s más allá de la entrada del siguiente ({ini / FPS:.1f} s): se corta ahí"); b_["f1"] = ini
        bloques.append({"ini": ini, "f0": f0, "f1": f0 + D, "tema": tema, "zona": _zona_libre(modo, caja, lado)})
        # un bloque que empieza mientras el anterior aún vuelve (asentamiento): la vuelta se corta en el bloque nuevo
        for prev in items[:-2] if modo != "gris" else items[:-1]:
            if prev["t"] in ("m_base", "m_lienzo") and prev["f0"] < ini < prev["f1"]: prev["f1"] = ini

    def rel(x, f0, antes=0):
        """Un tiempo dentro de una pieza: número = segundos desde su entrada; ancla = esa palabra (menos `antes` s)."""
        return F(x) if isinstance(x, (int, float)) else L.ancla(x) + 1 - f0 - F(antes)

    for a, seg, tipo, *op in MOTION:
        o = dict(op[0]) if op else {}; f0 = L.ancla(a) + 1 - F(o.pop("antes", 0)); it = {"t": "m_" + tipo, "f0": f0, "f1": f0 + F(seg), "idioma": idioma}
        b = next((b for b in reversed(bloques) if b["f0"] <= f0 < b["f1"]), None)
        if b:
            it.update(tema=b["tema"], zona=b["zona"])
            if it["f1"] > b["f1"]: print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s sigue {(it['f1'] - b['f1']) / FPS:.1f} s después de su bloque: se recorta al final del bloque"); it["f1"] = b["f1"]
        else:
            sig = min((b_["ini"] for b_ in bloques if b_["ini"] > f0), default=None)      # una pieza sobre el presentador se va antes de que él se aparte
            if sig is not None and it["f1"] > sig:
                print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s seguía {(it['f1'] - sig) / FPS:.1f} s dentro del bloque siguiente: se recorta a su entrada"); it["f1"] = sig
            cara = cara_en(f0 + 2); it["sobre"] = "presentador"
            if cara: it["zona"] = [0.05, 0.1, max(0.4, cara[0] - 0.14), 0.9] if cara[0] >= 0.5 else [min(0.6, cara[0] + 0.14), 0.1, 0.95, 0.9]
            elif tipo not in ("palabras", "cta", "titular") and "zona" not in o and "x" not in o:
                print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s va sobre el presentador y no hay cara detectada en ese plano: cae en el centro; pon \"zona\" o \"lado\" y míralo con ver.py")
            if tipo == "rotulo" and "lado" not in o and cara: it["lado"] = "izq" if cara[0] >= 0.5 else "der"
        # ---- datos que dependen de la línea de voz ----
        if tipo == "palabras":       # cada palabra, en el fotograma en que se dice (alineación del paso 1)
            from comun import buscar
            i0, i1 = buscar(L.palabras, *a) if not isinstance(a, str) else (None, None)
            if i0 is None: raise SystemExit("MOTION palabras: el ancla tiene que ser una frase (clip, \"frase\", n): sus palabras son el texto")
            por = int(o.pop("por_linea", 5)); ws = []
            for j, i in enumerate(range(i0, i1 + 1)):
                if j and j % por == 0: ws.append([0, "|"])
                ws.append([int(round(L.palabras[i]["o0"])) - f0, L.palabras[i]["w"]])
            it["ws"] = ws; it["f1"] = max(it["f1"], int(round(L.palabras[i1]["o1"])) + F(0.5))
        if "en" in o:                # filas de lista, iconos, píldoras, nodos, barras: en su palabra; las listas 0,9 s antes
            it["en"] = [max(0, rel(x, f0, 0.9 if tipo == "lista" else 0)) for x in o.pop("en")]
        for kk in ("zooms", "marcas"):
            if kk in o: it[kk] = [[rel(z[0], f0), *z[1:]] for z in o.pop(kk)]
        for kk in ("gana_en", "num_en", "empieza"):
            if kk in o: it[kk] = rel(o.pop(kk), f0)
        if tipo == "captura" and "img" in o and "iw" not in o:
            im = cv2.imread(f"{estudio}/public/{o['img']}", cv2.IMREAD_UNCHANGED)
            if im is None: raise SystemExit(f"MOTION captura: no encuentro estudio/public/{o['img']}")
            it["ih"], it["iw"] = im.shape[:2]
        if tipo == "clip" and "src" in o and "vw" not in o:
            r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f"{estudio}/public/{o['src']}"], capture_output=True, text=True).stdout.strip()
            if not r: raise SystemExit(f"MOTION clip: no encuentro estudio/public/{o['src']}")
            it["vw"], it["vh"] = (int(x) for x in r.split(",")[:2])
        it.update(o)
        # ---- sonido (motion.md § 6): casi todo mudo; suena el cambio que lo pide ----
        sons = list(o.get("sons", []))
        if not o.get("mudo"):
            if tipo == "capitulo": sons += [["whoosh-short", 0.26, -F(0.3)], ["ding", 0.30, it.get("num_en", F(0.7))]]     # whoosh 10/10 + golpe 8/10 a +0,69–0,82 s (AT)
            elif tipo == "sello": sons += [["whoosh-short", 0.22, -F(0.25)], ["impact-bass-1", 0.34, 3]]
            elif tipo == "slam": sons += [["impact-bass-2", 0.28, it.get("ent", 4)]]
            elif tipo in ("lista", "iconos") and o.get("pops", tipo == "iconos"): sons += [["pop", 0.10, e] for e in it.get("en", [])]
            elif tipo == "tecleo":
                n = len(str(it.get("texto", ""))); cps = it.get("cps", 30)
                sons += [["typing", 0.12, it.get("empieza", 8), max(1, round(n / cps * FPS))]]
            elif tipo == "cifra" and any(s in f"{it.get('prefijo', '')}{it.get('sufijo', '')}" for s in ("€", "$", "£")):
                sons += [["caja-registradora", 0.22, it.get("dur_f", 30)]]
        if sons: it["sons"] = sons
        items.append(it)
    for it in items: it["f1"] = min(it["f1"], getattr(L, "total", it["f1"]))      # nada sigue después del último fotograma del vídeo
    # ---- dos piezas nunca comparten zona a la vez (como en la base: «nunca se renderiza con un solape») ----
    # Las que se colocan en el centro de su zona; rótulo, palabras, sello, titular y CTA tienen su propio sitio (x, y, lado).
    centro = {"m_lista", "m_cifra", "m_captura", "m_clip", "m_iconos", "m_tecleo", "m_capitulo", "m_slam", "m_pildoras", "m_comparacion", "m_diagrama", "m_barras"}
    cs = [it for it in items if it["t"] in centro]; pis = []
    for i, x in enumerate(cs):
        for y in cs[i + 1:]:
            if x.get("zona") == y.get("zona") and min(x["f1"], y["f1"]) - max(x["f0"], y["f0"]) > 2:
                pis.append(f"PISA MOTION: «{x['t'][2:]}» ({x['f0'] / FPS:.1f}-{x['f1'] / FPS:.1f} s) y «{y['t'][2:]}» ({y['f0'] / FPS:.1f}-{y['f1'] / FPS:.1f} s) a la vez en la misma zona")
    for p_ in pis: print(p_)
    if pis: raise SystemExit("Dos piezas motion se pisan: acorta la primera, retrasa la segunda o dale a una su \"zona\" [x0, y0, x1, y1]. Nunca se renderiza con un solape.")
    return items


def fuentes_base(items, tramos, slug):
    """El presentador de cada m_base sale del montaje limpio de su tramo (paso4_render.py limpio)."""
    for it in items:
        if it["t"] != "m_base": continue
        i = next(i for i, t in enumerate(tramos) if t[0]["o"] <= it["f0"] < t[-1]["o"] + t[-1]["n"])
        it["src"] = f"{slug}/limpio/t{i:03d}.mp4"; it["desde"] = it["f0"] - tramos[i][0]["o"]; it["tramo"] = i
