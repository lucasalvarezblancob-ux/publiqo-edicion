"""Motor de dinamismo: convierte la línea de voz en planos con juego de escala (cortes de escala y zooms).
Números medidos en refs/dinamicos (YoSoyPlex, TheGrefg, elxokas) y corregidos por Lucas en `ramon` (2026-11-11):
- al hablar, un cambio visual cada 2,5-4,5 s: corte de escala DE GOLPE en un límite de frase (sin quitar fotogramas);
- escalas alternas x1,0 / x1,12-1,5; frase fuerte x1,65 mientras dura la frase y vuelta por corte;
- el punch-in se centra en la cara (YuNet, herramientas/caras.py) y la CONTIENE durante todo el plano; si no cabe, cierra menos;
- pocos zooms animados (entrada rápida con frenada; zoom-out al abrir sección); nada de zoom lento sostenido a cámara;
- "dato": plano x1,3 con la cara a un tercio para dejar sitio a la cifra al otro lado.
Todas las coordenadas van en píxeles del LIENZO (ANCHO x ALTO de proyecto.py)."""
import sys
import json
import math
import numpy as np
from comun import ALTO as AH, ANCHO as AW, F, FPS, ajuste, fuente, norm

# Lo que lleva ajuste(...) se puede cambiar en personal/<creador>/ajustes.py (gusto del creador) sin tocar este archivo.
NIVELES = getattr(sys.modules.get("plan"), "ESCALAS", None) or ajuste("ESCALAS", [1.0, 1.3, 1.0, 1.45, 1.0, 1.15, 1.0, 1.35, 1.0, 1.5, 1.0, 1.25])   # plan.py manda (estilo motion: el preajuste «explicador» va a ×1,04–1,07)
#   # G002: vuelta a ×1,0 entre escalas (13 de 13 refs)
VUELTA = ajuste("ESCALAS_VUELTA", True)
Z_FUERTE = ajuste("Z_FUERTE", 1.65)
ABRE_SECCION = ajuste("ABRE_SECCION", 1.4)             # zoom hacia fuera al abrir un capítulo con quien habla (hasta esta escala → ×1,0 en 0,48 s); 1.0 = ninguno
SEG_MIN, SEG_MAX = (F(s) for s in ajuste("CAMBIO_CADA", (2.48, 4.48)))   # segundos entre cambios de escala
CARA_Y = ajuste("CARA_Y", 0.38)                         # la cara queda al 38 % del alto
PAUSA = round(0.14 * FPS, 3)         # pausa entre palabras (en frames) que vale como límite de frase
CARA_MAX = 1150 / 3840                # la cara no pasa del ~30 % del ancho del cuadro
# Plano SIN cara (de espaldas, manos, el recinto): sin corte de escala. Centrado a ciegas, el zoom acaba en un hombro o en
# una pared (Lucas, prueba-3 v2, 10:25 y 10:35: «está zoomeado a su hombro, mejor ahí no tener zoom»). Si hay un sujeto
# que merece acercarse, se hace con su centro (BROLL con (zoom, cx, cy), DETALLE, ENTRADAS sobre la cara).
Z_SIN_CARA = ajuste("Z_SIN_CARA", 1.0)
ZOOM_FINO = ajuste("ZOOM_FINO", False)                 # zoom animado sobre un plano (deriva, vaivén, rampa) con precisión de subpíxel: ver filtro_zoom
V_CONTINUA = ajuste("V_CONTINUA", False)               # un V pegado al plano anterior (el aire tras una frase) lo continúa, sin corte de escala
# G013: la CHARLA montada con V(…) (la cola, la mesa, el posado) también lleva corte de escala sobre la cara, en las pausas de la
# transcripción de su bruto. Antes toda V iba entera a ×1,0: en un vlog, que casi todo es V, 12,8 cortes/min (casa-creadores,
# 2026-11-25). Charla = de media, al menos estas palabras por segundo en ESE plano; por debajo es acción y manda lo que pasa. 0 = como antes.
V_CHARLA = ajuste("V_CHARLA", 1.2)


class Caras:
    def __init__(self, carpeta):
        self.c, self.carpeta = {}, carpeta

    def en(self, clip, f_in, n):
        """Cara en [f_in, f_in+n) del bruto: mediana y recorrido, en px del lienzo; None si no hay cara fiable."""
        if clip not in self.c:
            try: self.c[clip] = json.load(open(f"{self.carpeta}/caras_{clip}.json"))
            except FileNotFoundError: self.c[clip] = None
        d = self.c[clip]
        if not d: return None
        a, b = max(0, int(f_in / FPS / d["paso"])), int((f_in + n) / FPS / d["paso"]) + 2
        m = d["caras"][a:b]; ok = np.array([x for x in m if x], float)
        if not m or len(ok) / len(m) < 0.6: return None
        ok = ok * (AW / d.get("ancho", AW))        # el bruto puede tener otra resolución que el lienzo
        # mediana, y el recorrido de la cara en el plano (para que el encuadre la contenga entera todo el rato)
        return {"cx": float(np.median(ok[:, 0])), "cy": float(np.median(ok[:, 1])), "w": float(np.median(ok[:, 2])), "wmax": float(ok[:, 2].max()),
                "x0": float(ok[:, 0].min()), "x1": float(ok[:, 0].max()), "y0": float(ok[:, 1].min()), "y1": float(ok[:, 1].max()), "cob": len(ok) / len(m)}


def contener(v, c):
    """Ajusta escala y centro del plano para que la cabeza quepa en el recorte en TODO su recorrido (no solo en la mediana).
    Lección de ramon v2 (4:18): centrar en la mediana de una cara que se mueve acaba en un zoom a la pared."""
    z = max(v["z0"], v["z1"])
    if z <= 1: return
    mx, arriba, abajo = 0.95 * c["wmax"], 1.15 * c["wmax"], 1.5 * c["wmax"]       # margen lateral, pelo, barbilla y cuello
    z = min(z, AW * 0.94 / (c["x1"] - c["x0"] + 2 * mx), AH * 0.94 / (c["y1"] - c["y0"] + arriba + abajo))
    if c["cob"] < 0.85: z = min(z, 1.2)                                           # detección floja: se cierra poco
    z = max(1.0, round(z, 3))
    v["z0"], v["z1"] = (z, z) if v["z0"] == v["z1"] else ((1.0, z) if v["z1"] > v["z0"] else (z, 1.0))
    if z <= 1.001: v["z0"] = v["z1"] = 1.0; v["t"] = 0; return
    aw, ah = AW / z, AH / z
    xs = min(max(c["cx"] - v["ax"] * aw, c["x1"] + mx - aw), c["x0"] - mx); v["cx"] = xs + v["ax"] * aw
    ys = min(max(c["cy"] - v["ay"] * ah, c["y1"] + abajo - ah), c["y0"] - arriba); v["cy"] = ys + v["ay"] * ah


def encuadre(z, cx, cy, ax=0.5, ay=CARA_Y):
    """Tamaño escalado y esquina del recorte ANCHO x ALTO para una escala fija."""
    w, h = 2 * round(AW / 2 * z), 2 * round(AH / 2 * z)
    x = (w - AW) / 2 if cx is None else min(max(cx * z - ax * AW, 0), w - AW)
    y = (h - AH) * 0.4 if cy is None else min(max(cy * z - ay * AH, 0), h - AH)
    return w, h, 2 * int(x / 2), 2 * int(y / 2)


def escala(v, k):
    """La escala del plano v en su fotograma k: la misma que pinta filtro_zoom (menos los vaivenes y las rampas, "anim")."""
    z0, z1, t = v["z0"], v["z1"], v.get("t")
    if v.get("abre"): return z0 ** (0.5 + 0.5 * math.cos(math.pi * min(k / t, 1)))
    return z1 + (z0 - z1) * max(0, 1 - k / t) ** 3 if t else z0 + (z1 - z0) * k / max(v["n"], 1)


def planos_de_voz(P, W, caras, esp, secciones, sin_escala=(), oidas=None):
    """P: piezas de la línea; W: palabras con o0/o1 (frames de salida).
    oidas(clip) -> [{t, fin}]: palabras de la transcripción de un bruto, para la charla de las piezas V (V_CHARLA).
    esp: especiales [{f0, f1, tipo: 'fuerte'|'dato'|'entra'|'detalle'|'fijo', z, ax}] en frames de salida.
    Devuelve los planos de vídeo; cada plano especial lleva 'esp' = índice en la lista."""
    ini_seccion = {s["o"] for s in secciones}
    vid = []; ks = {"T": 0, "V": 0}      # la charla de las V lleva su propia rotación: las T salen con las escalas de siempre
    for p in P:
        base = {"clip": p["clip"], "speed": p["speed"], "b": 0, "t": 0, "cx": None, "cy": None, "ax": 0.5, "ay": CARA_Y}
        f0, f1 = p["o"], p["o"] + p["n"]; charla = []
        if V_CHARLA and oidas and p["k"] == "V" and p["speed"] == 1.0 and p["n"] >= 2 * SEG_MIN:
            charla = [{"o0": f0 + w["t"] * FPS - p["in"], "o1": f0 + w["fin"] * FPS - p["in"]} for w in oidas(p["clip"]) if p["in"] <= w["t"] * FPS < p["in"] + p["n"]]
        if p["k"] != "T" and (not charla or len(charla) < V_CHARLA * p["n"] / FPS) or id(p) in sin_escala:
            # un V que CONTINÚA el plano anterior (mismo bruto, seguido en el bruto y en el montaje: el aire tras una frase) no es
            # un plano nuevo: el anterior sigue. Si no, salta a ×1,0 y reinicia la deriva = un bote de 12–15 f. Solo con V_CONTINUA
            # (lo enciende el estilo motion): en los demás estilos todo sale como siempre.
            u = vid[-1] if vid else None
            if V_CONTINUA and p["k"] == "V" and u and not u["b"] and u["clip"] == p["clip"] and u["speed"] == p["speed"] == 1.0 and u["in"] + u["n"] == p["in"] and u["o"] + u["n"] == p["o"]:
                u["n"] += p["n"]; continue
            vid.append({**base, "in": p["in"], "n": p["n"], "o": p["o"], "z0": 1.0, "z1": 1.0}); continue
        ws = charla or [w for w in W if f0 <= w["o0"] < f1 and w["clip"] == p["clip"]]
        cand = [int(w["o0"]) - F(0.08) for a, w in zip(ws, ws[1:]) if w["o0"] - a["o1"] >= PAUSA]     # pausa >= 0,14 s
        todas = [int(w["o0"]) - F(0.08) for w in ws[1:]]
        mios = [(i, e) for i, e in enumerate(esp) if e["f0"] < f1 - F(0.32) and e["f1"] > f0 + F(0.32)]
        obl = sorted({f for _, e in mios for f in (e["f0"], e["f1"]) if f0 + F(0.32) < f < f1 - F(0.32)})
        cortes = [f0]
        while True:
            u = cortes[-1]
            sig = next((f for f in obl if f > u), None)
            c = next((f for f in cand if u + SEG_MIN <= f <= f1 - F(0.8)), None)
            if c is None or c > u + SEG_MAX: c = next((f for f in todas if u + F(3.2) <= f <= f1 - F(0.8)), None)
            if sig is not None and (c is None or sig <= c or sig - c < F(0.8)): c = sig
            if c is None: break
            cortes.append(c)
        cortes.append(f1)
        for a, b in zip(cortes, cortes[1:]):
            cara = caras.en(p["clip"], p["in"] + a - f0, b - a)
            e = next(((i, e) for i, e in mios if min(b, e["f1"]) - max(a, e["f0"]) >= 0.7 * (b - a)), None)
            v = {**base, "in": p["in"] + a - f0, "n": b - a, "o": a, "z0": 1.0, "z1": 1.0}
            if e: v["esp"] = e[0]
            dado = bool(e and "cx" in e[1])
            if dado: cara = {"cx": e[1]["cx"], "cy": e[1]["cy"], "w": AW * 0.15625}; v["ay"] = 0.5      # centro dado (animal seguido)
            tope = max(1.0, min(1.8, CARA_MAX * AW / max(cara["w"], 1))) if cara else Z_SIN_CARA     # sin cara: sin zoom (ver Z_SIN_CARA)
            if cara: v["cx"], v["cy"] = cara["cx"], cara["cy"]
            if e and e[1]["tipo"] == "fijo": pass
            elif e and e[1]["tipo"] in ("entra", "detalle"): v.update(z0=1.0, z1=min(e[1]["z"], tope), t=e[1].get("t", F(0.32)))
            elif e: v.update(z0=min(e[1]["z"], tope), z1=min(e[1]["z"], tope), ax=e[1].get("ax", 0.5))
            elif ABRE_SECCION > 1 and cara and a in ini_seccion and b - a > F(1.2) and not charla: v.update(z0=min(ABRE_SECCION, tope), z1=1.0, t=F(0.48))   # abre la sección
            elif charla and sum(a <= w["o0"] < b for w in charla) < V_CHARLA * (b - a) / FPS: pass      # aquí hacen algo: se ve entero
            else:
                k = ks[p["k"]] + 1; z = min(NIVELES[k % len(NIVELES)], tope)
                if vid and vid[-1]["clip"] == p["clip"] and abs(vid[-1]["z1"] - z) < 0.08: k += 1; z = min(NIVELES[k % len(NIVELES)], tope)
                # G002: nunca dos escalas seguidas en la misma toma; tras un plano ampliado (rotación, golpe o detalle) se
                # vuelve a ×1,0. Rollback con deshacer_cambio.py (escribe ESCALAS antiguas y ESCALAS_VUELTA = False).
                if VUELTA and z > 1.0 and vid and vid[-1]["clip"] == p["clip"] and vid[-1]["z1"] > 1.01: z = 1.0
                ks[p["k"]] = k; v.update(z0=z, z1=z)
            if cara and not dado: contener(v, cara)
            if charla and "esp" not in v and v["z1"] == 1.0:      # sin escala es la V de siempre: ni centro, ni un corte que no se ve
                u = vid[-1] if a > f0 else None; v["cx"] = v["cy"] = None
                if u and "esp" not in u and u["z1"] == 1.0: u["n"] += v["n"]; continue
            vid.append(v)
    if VUELTA:      # G002: un plano de la rotación justo antes de un golpe o detalle del plan (misma toma) va a ×1,0
        for x, y in zip(vid, vid[1:]):
            if "esp" not in x and not x.get("t") and x["z1"] > 1.01 and x["clip"] == y["clip"] and y["z1"] > 1.01 and "esp" in y:
                x.update(z0=1.0, z1=1.0)
    return vid


# Fuente que no es 16:9 (stock DCI 4096x2160, vertical): se recorta al centro a la proporción del lienzo ANTES de escalar.
# Con una fuente 16:9 no hace nada. Lo usan filtro_zoom y las hojas (ver.py, hoja_recursos.py, hoja_textos.py) a través de al_lienzo.
RECORTE_169 = f"crop=w='2*trunc(min(iw,ih*{AW}/{AH})/2)':h='2*trunc(min(ih,iw*{AH}/{AW})/2)',"
# Recurso ENTERO ({"entero": True} en BROLL): lo que no es 16:9 (vertical de móvil, 4:3) sale completo y centrado, sobre él mismo ampliado
# hasta llenar, desenfocado y algo más oscuro. Medido en Casual Geographic (4 vídeos): desenfoque del 1,5 al 7 % del alto, luz de ×0,5 a ×1.
ENTERO_LADOS = ajuste("ENTERO_LADOS", (0.03, 0.8))      # desenfoque de los lados (parte del alto) y su luz (1 = la del clip)


def al_lienzo(v):
    """Lo que lleva la fuente de un plano a la proporción del lienzo: el recorte al centro o, si va «entero», el clip sobre su desenfoque."""
    if not v.get("entero"): return RECORTE_169
    s, l = ENTERO_LADOS; w, h = 2 * round(AW / 16), 2 * round(AH / 16); e = f"e{v['o']}"
    # el fondo se desenfoca a 1/8 (igual de liso y casi gratis) y a 10 bits: a 8, lo oscuro hacía escalones y al bajar la luz se iba a verde
    return (f"format=yuv420p,split[{e}a][{e}b];[{e}a]{RECORTE_169}scale={w}:{h}:flags=area,format=yuv420p10,gblur=sigma={s * h:.2f},"
            f"lutyuv=y='(val-64)*{l}+64.5':u='(val-512)*{l}+512.5':v='(val-512)*{l}+512.5',scale={AW}:{AH}:flags=bicubic,format=yuv420p[{e}f];"
            f"[{e}b]scale={AW}:{AH}:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=bicubic[{e}c];[{e}f][{e}c]overlay=(W-w)/2:(H-h)/2,")


def color(v, k=None, f_ini=0):
    """Filtro ffmpeg del color que un plano pierde a propósito (paso3): entero en un fail (FALLOS) y, en un aparte (APARTES), solo en sus
    fotogramas, sin partir el plano. k: el fotograma suelto que se saca (ver.py y las hojas). f_ini: como en filtro_zoom."""
    f = "hue=s=0," if v.get("bn") else ""
    for a, b, s in v.get("aparte", []):
        if k is None: f += f"hue=s={s}:enable='between(n,{a - f_ini},{b - 1 - f_ini})',"
        elif a <= k < b: f += f"hue=s={s},"
    return f


# ---- PANEL (paso3): una columna a todo el alto con otro clip, y el plano principal corrido para que la cara quede centrada en el resto ----
# v["panel"] = {"f0", "n", "lado": "izq" | "der", "px": ancho, "ent", "sal": fotogramas que tarda en entrar y en irse (0 = con el corte),
#               "planos": [{"clip", "in", "n", "o", "zoom", "cx", "cy"}]}      v["empuje"] = px que se corre ESE plano (+ = a la derecha)
def avance(p, k):
    """Cuánto ha entrado el panel en su fotograma k, de 0 a 1: entra frenando y se va acelerando."""
    if not 0 <= k < p["n"]: return 0.0
    j = k - p["n"] + p["sal"] + 1
    return 1 - (1 - (k + 1) / p["ent"]) ** 3 if k < p["ent"] else 1 - (j / (p["sal"] + 1)) ** 2 if j > 0 else 1.0


def avance_ff(p, k):
    """Lo mismo que avance(), escrito para ffmpeg. k: la expresión de su fotograma, sacada del TIEMPO: el «n» de overlay va uno por delante de lo que
    pinta, y el último fotograma salía con una franja negra donde el panel ya no estaba (prueba del 2026-12-26)."""
    N, e, s = p["n"], p["ent"], p["sal"]
    return f"if(lt({k},0)+gte({k},{N}),0,if(lt({k},{e}),1-pow(1-({k}+1)/{e},3),if(lt({k},{N - s}),1,1-pow(({k}-{N - s}+1)/{s + 1},2))))"


def empuje(v, k=None):
    """Filtro ffmpeg que va detrás del zoom y corre el plano para hacerle sitio al panel. k: el fotograma suelto que se saca."""
    p, s = v.get("panel"), v.get("empuje", 0)
    if not p or not s: return ""
    a = avance_ff(p, f"(round(t*{FPS})+{v['o'] - p['f0']})") if k is None else f"{avance(p, v['o'] + k - p['f0']):.5f}"
    return f"pad={AW + abs(s)}:{AH}:{max(s, 0)}:0,crop={AW}:{AH}:x='{max(s, 0)}-({s})*({a})':y=0,"


def columna(q, px):
    """Filtro ffmpeg que deja un clip en la columna del panel: de un 16:9 queda la franja de (cx, cy); un vertical cabe casi entero."""
    return (f"scale=w={round(px * q['zoom'])}:h={round(AH * q['zoom'])}:force_original_aspect_ratio=increase:force_divisible_by=2:flags=bicubic,"
            f"crop={px}:{AH}:x='min(max(iw*{q['cx']}-{px / 2},0),iw-{px})':y='min(max(ih*{q['cy']}-{AH / 2},0),ih-{AH})',")


def con_panel(v, k, cadena):
    """Para sacar UN fotograma (ver.py y las hojas): le añade a la cadena de filtros del plano el panel que se vea en su fotograma k.
    Devuelve (entradas de más, cadena): sin panel, nada cambia."""
    p = v.get("panel"); f = v["o"] + k; a = avance(p, f - p["f0"]) if p else 0
    if not a: return [], cadena
    q = next(q for q in p["planos"] if q["o"] <= f < q["o"] + q["n"]); ent, pre = fuente(q["clip"], (q["in"] + f - q["o"]) / FPS)
    x = round(p["px"] * (a - 1) if p["lado"] == "izq" else AW - p["px"] * a)
    # setpts: tras buscar en el bruto, el primer fotograma no cae justo en 0; si el del panel llega unas milésimas después, sale un hueco negro
    return ent, f"{cadena},{empuje(v, k)}setsar=1,setpts=PTS-STARTPTS[pm];[1:v]{pre}{columna(q, p['px'])}setsar=1,setpts=PTS-STARTPTS[pc];[pm][pc]overlay=x={x}:y=0"


def _zoom_fino(z, r, cx, cy, ax, ay, hasta=None):
    """El plano, quieto a escala z, y encima el zoom animado r (expresión de «in», nunca < 1), con precisión de subpíxel. hasta: el fotograma en que r ya
    es 1; desde ahí la imagen pasa sin tocar (perspective a 4K es lento)."""
    # Con scale + crop por fotograma el tamaño va de 2 en 2 px y el recorte en px enteros: en un zoom LENTO (la deriva
    # del estilo motion, +1,2 %/s) el ancho, el alto y la posición saltan en fotogramas distintos y la imagen TIEMBLA
    # (Lucas, reset-dopamina, 2026-12-09: «durante todo el vídeo la cámara tiembla»). Aquí el plano se deja a su escala
    # como un plano quieto (un solo remuestreo desde el bruto) y el zoom animado lo hace perspective, con 1/256 px,
    # alrededor del punto del sujeto (cx, cy), que no se mueve en pantalla.
    w, h, x, y = encuadre(z, cx, cy, ax, ay)
    px = AW / 2 if cx is None else min(max(cx * z - x, 0), AW); py = AH / 2 if cy is None else min(max(cy * z - y, 0), AH)
    xa, ya = f"{px:.2f}*(1-1/{r})", f"{py:.2f}*(1-1/{r})"; xb, yb = f"{xa}+W/{r}", f"{ya}+H/{r}"
    return (f"scale={w}:{h}:flags=bicubic,crop={AW}:{AH}:{x}:{y},perspective=x0='{xa}':y0='{ya}':x1='{xb}':y1='{ya}':"
            f"x2='{xa}':y2='{yb}':x3='{xb}':y3='{yb}':interpolation=cubic:eval=frame" + (f":enable='lt(n,{hasta})'," if hasta is not None else ","))


def filtro_zoom(v, f_ini=0):
    """Filtro ffmpeg (tras fps=FPS) para la escala y el encuadre de un plano. Siempre deja la imagen en ANCHO x ALTO.
    f_ini: fotograma del plano en que empieza lo que se filtra (0 = el plano; el recorte de la persona empieza más tarde)."""
    z0, z1, t, n = v["z0"], v["z1"], v.get("t", 0), v["n"]
    # fuente que no es 16:9 (stock DCI 4096x2160, vertical): primero se recorta al centro a la proporción del lienzo; con una
    # fuente 16:9 no hace nada (min(iw, ih*16/9) = iw). Sin esto, scale a ANCHO x ALTO la deformaba (vaciamos-estanque-2,
    # 2026-11-19). En un vertical el centro casi nunca es el sujeto: o una copia _h recortada a mano a su altura, o «entero».
    pre = al_lienzo(v)
    if z0 == 1 and z1 == 1 and not v.get("anim"): return pre + f"scale={AW}:{AH}:flags=bicubic,"
    cx, cy, ax, ay = v.get("cx"), v.get("cy"), v.get("ax", 0.5), v.get("ay", CARA_Y)
    # ABRE (paso3): de z0 a ×1,0 en t fotogramas. Arranca y frena suave, y encoge parejo, como las 6 refs medidas fotograma a fotograma (2026-12-26). Con la
    # frenada de abajo lo de cerca no se llegaba a ver: a ×1,8 y 18 fotogramas, el 16 % del camino se iba en el primero. Fino siempre: con scale + crop bailaba 1 px
    if v.get("abre"): return pre + _zoom_fino(1, f"pow({z0:.5f},0.5+0.5*cos(PI*min((in-1+{f_ini})/{t},1)))", cx, cy, ax, ay, t - f_ini)
    an = v.get("anim")
    if an and t == 0 and z0 == z1:      # vaivén / rampa hacia un remate (paso3: VAIVENES, ZOOM_REMATE), sobre la escala del plano
        fino = ZOOM_FINO and (an["z"] >= 1 if an["tipo"] == "vaiven" else an["vel"] >= 0)
        # ZOOM_FINO: el tiempo sale del nº de fotograma («in» empieza en 1), porque perspective no tiene «t»
        u = f"((in-1+{f_ini})/{FPS}-{an['desde'] / FPS:.4f})" if fino else f"(t-{an['desde'] / FPS:.4f})"
        if an["tipo"] == "vaiven":
            e, h_, s = an["ent"] / FPS, an["aguanta"] / FPS, an["sal"] / FPS
            env = (f"if(lt({u},0),0,if(lt({u},{e:.4f}),1-pow(1-{u}/{e:.4f},3),if(lt({u},{e + h_:.4f}),1,"
                   f"if(lt({u},{e + h_ + s:.4f}),0.5+0.5*cos(PI*({u}-{e + h_:.4f})/{s:.4f}),0))))")
            Z = f"({z1}*(1+{an['z'] - 1:.4f}*{env}))"
        else:
            Z = f"({z1}*(1+{an['vel']:.4f}*min(max({u},0),{(an['hasta'] - an['desde']) / FPS:.4f})))"
        if fino: return pre + _zoom_fino(z1, Z.replace(f"({z1}*", "(", 1), cx, cy, ax, ay)
        xs = f"({AW}*{Z}-{AW})/2" if cx is None else f"min(max({cx:.0f}*{Z}-{ax * AW:.0f},0),max({AW}*{Z}-{AW + 2},0))"
        ys = f"({AH}*{Z}-{AH})/2" if cy is None else f"min(max({cy:.0f}*{Z}-{ay * AH:.0f},0),max({AH}*{Z}-{AH + 2},0))"
        return pre + f"scale=w='2*trunc({AW // 2}*{Z}+0.01)':h='2*trunc({AH // 2}*{Z}+0.01)':eval=frame:flags=bicubic,crop=w={AW}:h={AH}:x='{xs}':y='{ys}',"
    if t == 0 and z0 == z1:
        w, h, x, y = encuadre(z1, cx, cy, ax, ay)
        return pre + f"scale={w}:{h}:flags=bicubic,crop={AW}:{AH}:{x}:{y},"
    if not t:   # lento y recto en todo el plano, dentro o fuera: la «deriva» de un recurso quieto (paso3). Siempre fino: con el otro, tiembla
        z = min(z0, z1); return pre + _zoom_fino(z, f"({z0 / z:.5f}{(z1 - z0) / z / (n / FPS):+.7f}*(in-1+{f_ini})/{FPS})", cx, cy, ax, ay)
    Z = f"({z1}+({z0 - z1:.4f})*pow(max(0,1-t/{t / FPS:.3f}),3))"      # animado con frenada (ease-out cúbico) en t frames, luego se queda
    # OJO: en crop, iw/ih se quedan con el tamaño del PRIMER fotograma aunque scale cambie de tamaño en cada uno
    # (ramon v2: todos los zooms animados recortaban desde la esquina). Por eso el recorte se calcula con Z(t), no con iw.
    xs = f"({AW}*{Z}-{AW})/2" if cx is None else f"min(max({cx:.0f}*{Z}-{ax * AW:.0f},0),max({AW}*{Z}-{AW + 2},0))"
    ys = f"({AH}*{Z}-{AH})/2" if cy is None else f"min(max({cy:.0f}*{Z}-{ay * AH:.0f},0),max({AH}*{Z}-{AH + 2},0))"
    return pre + f"scale=w='2*trunc({AW // 2}*{Z}+0.01)':h='2*trunc({AH // 2}*{Z}+0.01)':eval=frame:flags=bicubic,crop=w={AW}:h={AH}:x='{xs}':y='{ys}',"
