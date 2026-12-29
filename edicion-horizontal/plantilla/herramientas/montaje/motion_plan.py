"""Estilo MOTION (estudio): de BLOQUES y MOTION de plan.py a items "m_*" de capas.json (los pinta estudio/src/comun/Motion.tsx).
Solo actúa si plan.py los pide; sin ellos, paso3_plan.py no cambia nada. Reglas y números: base/refs/estudio/estilos/motion.md.

  BLOQUES  un tramo en que el gráfico manda y el presentador se aparta: [(ancla, segundos, {modo, tema, caja, lado, whoosh})]
           modo  "pantalla"  blur cut: el presentador se va desenfocándose y queda el lienzo; vuelve con asentamiento (camposgym)
                 "tarjeta"   el presentador se encoge a una tarjeta redondeada en "caja" [x0, y0, x1, y1] (Aleix Treso)
                 "partida"   pantalla partida: el presentador a un "lado" en tarjeta, el gráfico en el otro (Matt Penny, Adrián)
                 "gris"      el presentador se lava a gris y el gráfico va encima (Arnas St)
           vacio_ok  True: el lienzo casi vacío es a propósito (sin AVISO LIENZO)
           vuelta  "partida" vuelve deslizándose y "tarjeta" por corte; "corte" (partida) o "crece" (tarjeta) lo cambian
           tema  "oscuro" | "claro" | "gris" (Motion.tsx TEMAS). Sin modo ni tema, los del preajuste (MOTION_PREAJUSTE).
  MOTION   piezas: [(ancla, segundos, "tipo", {datos})], tipo = palabras, rotulo, lista, cifra, captura, clip, iconos,
           tecleo, capitulo, slam, sello, pildoras, cta, comparacion, diagrama, barras, titular, 3d (motion.md § 5).
           Dentro de un BLOQUE toman su tema y su zona libre; fuera, van sobre el presentador (al lado contrario de la cara).
           Tiempos dentro de una pieza: un número = segundos desde su entrada; un ancla = esa palabra (las filas de una
           lista, 0,9 s antes, o 0,2 con huecos: «en»; los zooms y marcas de una captura, en la palabra).
El presentador de un bloque sale del montaje LIMPIO (paso4_render.py lo saca antes de las capas: trabajo/limpio/tNNN.mp4)."""
import math, os, re, subprocess
import cv2

# Preajustes (motion.md § 1): la familia decide lienzo, transición y cómo se aparta el presentador.
PREAJUSTES = {
    "camara": {"modo": "pantalla", "tema": "oscuro"},            # camposgym: blur cut a bloques a pantalla completa
    "pantalla": {"modo": "partida", "tema": "claro"},            # Adrián Sáenz / Matt Penny: maqueta y pantalla partida
    "explicador": {"modo": "tarjeta", "tema": "claro"},          # Aleix Treso / vidIQ / Yeray: presentador encogido
}
# Transiciones MEDIDAS a 1 fotograma sobre los originales (fotogramas a 30 fps; motion.md § 3; tiras de
# base/refs/estudio/_analisis/tiras_motion/). Se escalan a los fps del vídeo.
TRANS = {
    "sale": 6, "blur_sale": 10,                       # blur cut (CG, tira 01): el presentador se desenfoca 6 f, 0 → 10 px acelerando, y CORTE
    "vuelve": 16, "blur_vuelve": 20,                  # vuelta: corte al presentador a 18–20 px, que enfoca ×0,75 por fotograma (a +8 f aún quedan 2 px; banco 2026-12-09)
    "asienta": 76, "asienta_esc": 1.245,              # asentamiento (CG, tira 31): ×1,245 → 1 en 76 f, 90 % en 40 f, punto fijo en el pelo
    "encoge": 14,                                      # encogido a tarjeta (AT, tira 18): 13 f ease-out expo (92 % en 5 f); máscara, no escala
    "crece": 10,                                       # vuelta creciendo (AT-nichos, tira 03): 10 f ease-in-out; por defecto, corte seco
    "parte": 31,                                       # pantalla partida (AS, tira 18b): una sola ease-in-out cúbica de 31 f; él se desliza nítido
    "lava": 10,                                        # lavado a gris (ARN): 8–10 f
    "vacia": 0,                                        # si él vuelve deslizándose o creciendo: en cuántos f se apaga la zona gráfica ANTES de que su tarjeta la pise. 0 = no se apaga, la tapa encendida (lo de antes de 2026-12-24)
}
CAJA_TARJETA = [0.0365, 0.038, 0.359, 0.964]          # AT M01: tarjeta alta a la izquierda, 620×1000 px en (70, 41): 32,3 % del ancho y 92,6 % del alto
CAJA_PARTIDA = [0.371, 0.10, 0.923, 0.90]             # AS A23 (tira 18b): presentador 55,2 % del ancho y 80 % del alto; hueco del 4 %; la tarjeta gráfica, 25,4 % (0,077–0,331)
CAJA_PARTIDA_MITAD = [0.50, 0.10, 0.923, 0.90]        # "reparto": "mitad" en el bloque: más sitio para el gráfico (38 %) cuando lo que va es ancho (lista, captura)
ADELANTO_LISTA, ADELANTO_HUECO = 0.9, 0.2             # s: cuánto antes de su palabra entra una fila; con el hueco ya puesto basta mucho menos (MP 0,1–0,2; AS 0,25–0,4)
SIN_CARA_MAX = 8                                      # s: un bloque a pantalla completa más largo avisa (motion.md § 3)
# Lienzo casi vacío (solo avisa; medido a 1 f en reset-dopamina v2 y en 8 refs, 2026-12-24). titulo: s con un título y nada más; quieto: s sin nada nuevo; hueco: s sin nada al
# entrar o al salir del bloque (en las refs, casi siempre ≤ 10 f); casillas y seguido: el medidor de ver.py --lienzo (menos de esa parte de la zona con detalle, durante más de esos s)
LIENZO = {"titulo": 1.0, "quieto": 6.0, "hueco": 0.34, "casillas": 0.10, "seguido": 1.5}
# Cifra que LLEGA (fotogramas a 30 fps; 7 cuentas de 5 canales a 1 f, 2026-12-24): el último dígito, 3 f después de empezar a decirla (refs: 0–7, y 17 y 41 en dos números largos);
# «cuenta» en 24 y nunca en menos de «minimo»; si entra mucho antes de su número espera en el 0 como mucho «espera» y alarga la cuenta hasta «maximo» (AT; AS, CG y MP).
# «busca»: s desde el ancla en que tiene que decirse el número; más lejos suele ser otra mención, y la cifra se quedaría parada en el 0 esperándola
CIFRA = {"llega": 3, "cuenta": 24, "minimo": 12, "espera": 10, "maximo": 75, "busca": 3.0}
TEMAS_REJILLA = ("claro",)                              # los temas de Motion.tsx que dibujan rejilla (en ellos se ve el paneo del lienzo)
ACERCA_TARJETA = 1.15                                 # AT (tira 18): dentro de la tarjeta la cara ocupa el 31 % del ancho y deja 134 px de aire (a 1080p); a ×1 quedaba baja y pequeña (banco y reset-dopamina, 2026-12-09). "acerca": 1 en el bloque lo quita
RADIO = 0.028                                         # tarjeta: ≈30 px a 1080p (AT)
RADIO_PARTIDA = 0.0167                                # pantalla partida: ≈18 px, con filo de 1 px (AS)


def _espejo(c): return [round(1 - c[2], 4), c[1], round(1 - c[0], 4), c[3]]


def _zona_libre(modo, caja, lado):
    """Dónde caben las piezas de un bloque (fracciones del cuadro)."""
    if modo in ("pantalla", "gris"): return [0.06, 0.09, 0.94, 0.91]
    x0, y0, x1, y1 = caja
    if modo == "partida": return [0.077, y0, x0 - 0.04, y1] if x0 > 1 - x1 else [x1 + 0.04, y0, 0.923, y1]
    izq = [0.05, 0.08, x0 - 0.03, 0.92]; der = [x1 + 0.03, 0.08, 0.95, 0.92]; arr = [0.05, 0.07, 0.95, y0 - 0.03]
    area = lambda z: max(0, z[2] - z[0]) * max(0, z[3] - z[1])
    return max((izq, der, arr), key=area)


def _pisa(caja, zona, m, exp):
    """Fotogramas que tarda la tarjeta del presentador en entrar en la zona del gráfico cuando vuelve a cuadro entero en m
    fotogramas, con la ease-in-out de ese exponente (2 = quad_in_out, 3 = in_out de Motion.tsx)."""
    for t in range(1, m + 1):
        p = t / m; p = 2 ** (exp - 1) * p ** exp if p < 0.5 else 1 - (2 - 2 * p) ** exp / 2
        x0, y0, x1, y1 = (a + (b - a) * p for a, b in zip(caja, (0, 0, 1, 1)))
        if x0 < zona[2] and x1 > zona[0] and y0 < zona[3] and y1 > zona[1]: return t
    return m


def numero_dicho(L, o, f0, f1):
    """Fotograma en que la voz empieza a decir la cifra de la pieza («24», «1.800», «99,9 %»), la primera vez entre f0 y f1. None si no la trae escrita con cifras («mil», «la mitad»)."""
    solo = lambda s: re.sub(r"\D", "", str(s)); h = abs(o.get("hasta", 0)); metas = {solo(f"{h:.{o.get('dec', 0)}f}"), solo(int(h) if h == int(h) else h)}
    ws = [w for w in L.palabras if f0 - 1 <= w["o0"] < f1]
    for i, w in enumerate(ws):
        s = solo(w["w"]); j = i + 1
        while s and s not in metas and j < len(ws) and re.match(r"[.,]\d", ws[j]["w"].strip()): s += solo(ws[j]["w"]); j += 1      # la transcripción parte los miles y los decimales: «1» «.800»
        if s in metas: return int(round(w["o0"]))
    return None


def cuenta_cifra(o, dice, f0, suelo, FPS):
    """Cuándo entra una cifra y cómo cuenta para que su último dígito salga «llega» f después de «dice» → (f0, cuenta_en, dur_f, fotograma del último dígito).
    Entra antes que su ancla si hace falta, nunca antes de «suelo»; si ahí no cabe, cuenta más deprisa (hasta «minimo») y llega cuando puede."""
    k = lambda n: max(1, round(CIFRA[n] * FPS / 30)); mano = o.get("dur_f"); d = mano or k("cuenta")
    # la curva de Motion.tsx → Cifra (ease-out expo, redondeada) enseña el último dígito antes de acabar: el 24 sale en el fotograma 15 de 24; el 1.000, en el 25
    t = min(1, max(0.1, math.log2(max(1, 2 * abs(o.get("hasta", 0) - o.get("desde", 0)) * 10 ** o.get("dec", 0))) / 10)); cae = lambda d: math.ceil(0.8 + d * t)
    meta = dice + k("llega"); f0 = max(min(f0, meta - cae(d)), min(f0, suelo)); hueco = meta - f0
    if cae(d) > hueco: d = min(d, max(k("minimo"), int((hueco - 0.8) / t)))
    elif not mano: d = max(d, min(k("maximo"), int((hueco - k("espera") - 0.8) / t)))
    en = max(0, hueco - cae(d)); return f0, en, d, en + cae(d)


def letra_minima(it, m, donde):
    """MOTION_LETRA_MIN (estilos/motion.py), o "letra_min" en la pieza: ningún texto secundario (sobretítulo, pie de icono, píldora, etiqueta, CTA, nodo)
    con la mayúscula por debajo de m (parte del alto; 0,03 = 32 px a 1080p). Deja en it["letra_min"] el CUERPO que lo da con la letra del creador, sin
    pasar de lo que cabe (Motion.tsx → cuerpo, sobre: nunca encoge lo que ya iba más grande), y avisa si no llega. Un sobretítulo largo aprieta antes su
    espaciado (de 0,15 a 0,04 em) que partirse. Se mide con el peso 900, algo más ancho que el que se pinta. Todo, en partes del alto."""
    from comun import ALTO, ANCHO, alto_mayuscula, ancho_real, marca
    t = it["t"][2:]; fam = (marca().get("fuentes") or {}).get("textos") or "Lexend"; fam = fam.get("familia") if isinstance(fam, dict) else fam
    may = alto_mayuscula(fam); c = m / may; em = lambda x: ancho_real(x, 1, fam) or len(x) * 0.62
    palabra = lambda xs: max((em(w) for x in xs for w in str(x or "").split()), default=0.1)
    W = ANCHO / ALTO; z = it.get("zona") or [0, 0, 1, 1]; zw, zh = (z[2] - z[0]) * W, z[3] - z[1]; cabe, antes, que = 9, 0, ""
    if t in ("lista", "palabras") and it.get("tam", 1) < 0.95 * c: print(f"AVISO LETRA: «{t}» en {donde}: con \"tam\": {it['tam']} la letra sale al {it['tam'] * may * 100:.1f} % del alto (mínimo, {m * 100:.0f} %) y en un móvil no se lee: súbelo a {c:.3f} o quita algo")
    if t in ("lista", "titular", "cifra"):
        s = str(it.get("titulo" if t == "lista" else "arriba") or "").upper()
        if s: it["letra_tr"] = round(min(0.15, max(0.04, ((0.95 - it.get("x", 0.07)) * W if t == "titular" else 0.96 * zw) / (c * len(s)) - em(s) / len(s))), 3)
    elif t == "iconos":
        ps = [palabra([x.get("txt")]) for x in it.get("iconos", [])] or [0.1]      # cada palabra, en su paso; y entre dos pies seguidos, 0,45 em de aire (si no, se leen como una frase)
        cabe = it.get("tam", 0.205) * min(1.27 / max(ps), 1.31 / (max((a + b for a, b in zip(ps, ps[1:])), default=0) / 2 + 0.45)); antes = 0.17 * it.get("tam", 0.205); que = "el pie de los iconos" if any(x.get("txt") for x in it.get("iconos", [])) else ""
    elif t == "cta":
        tam = it.get("tam", 0.1); cabe = (0.92 * W - 1.69 * tam) / em(str(it.get("texto", "Enlace en la descripción"))); antes = 0.36 * tam; que = "el texto"
    elif t == "pildoras":      # crece la letra DENTRO de la píldora (Motion.tsx → Pildoras: alto 1,6, aire 0,7 a cada lado y hueco 0,35 de tam; la letra, hasta 1,05)
        tam = it.get("tam", 0.045)
        def filas(x, k=1.0):      # cuántas salen con ese cuerpo; 99 si no cabe en su zona
            u = max(tam, x / 1.05); n, l = 1, 0
            for p in it.get("pildoras", []):
                a = k * em(p) * x + 1.4 * u
                if a > 0.9 * zw: return 99
                if l and l + 0.35 * u + a > 0.9 * zw: n += 1; l = a
                else: l += a + (0.35 * u if l else 0)
            return n if (1.95 * n - 0.35) * u <= zh else 99
        antes = 0.72 * tam; que = "la letra"; hay = filas(antes, 0.95)      # sin filas nuevas: sobre el presentador, la sexta bajaba hasta tapar los dedos (reset-dopamina 0:21)
        def busca(tope):
            x = c
            while x > antes and filas(x) > tope: x *= 0.99
            return x
        cabe = busca(hay)
        if cabe < 0.9 * c and it.get("sobre") != "presentador": cabe = max(cabe, busca(98))      # en un bloque no hay manos que tapar
    elif t == "tecleo" and "ancho" not in it:
        cabe = ((0.95 - it.get("x", z[0] + 0.02)) * W - 0.055 if it.get("sobre") == "presentador" else 0.98 * zw - 0.055) / em(str(it.get("texto") or "x")); antes = it.get("tam", 0.03); que = "la burbuja"
    elif t == "diagrama":
        ns = it.get("nodos", []); n = max(len(ns), 1)
        if it.get("pista") is False:      # DiagramaCadena ya busca la letra más grande que cabe: aquí solo se comprueba si llega (en fila o en columna)
            def entra(col):
                hw, hh = (0.88 if col else 0.96) * zw, 0.92 * zh; une = min(0.07, 0.3 * hh / n) if col else 0.05 * W
                a = min(0.36 * W, hw if col else (hw - (n - 1) * une) / n); mx = (0.99 * a - 0.044) / (0.95 * c); ls = []
                for x in ns:
                    k, l = 1, ""
                    for w in str(x).split():
                        j = f"{l} {w}".strip()
                        if l and em(j) > mx: k += 1; l = w
                        else: l = j
                    ls.append(k)
                return palabra(ns) <= mx and max(ls, default=1) <= 3 and max(ls, default=1) * 1.14 * c + (0.044 if col else 0.072) <= ((hh - (n - 1) * une) / n if col else hh)
            if not (entra(False) or entra(True)): print(f"AVISO LETRA: «diagrama» en {donde}: con {n} cajas en esa zona la letra baja del {m * 100:.0f} % del alto y en un móvil no se lee: menos cajas, menos palabras o un bloque «pantalla»")
            return
        cabe = (min(0.22 * W, 0.86 * W / n - 0.04 * W) - 0.04) / palabra(ns); antes = 0.042; que = "los nodos"
    elif t == "comparacion": cabe = (0.3 * W - 0.08) / max(palabra(str(it.get(k, {}).get("titulo", "")).upper() for k in "ab") * 1.15, palabra(it.get(k, {}).get("nota") for k in "ab")); antes = 0.03; que = "los textos pequeños"
    elif t not in ("rotulo", "barras"): return
    it["letra_min"] = round(min(c, cabe), 5); sale = max(it["letra_min"], antes)
    if que and sale < 0.9 * c: print(f"AVISO LETRA: «{t}» en {donde}: {que} se queda al {sale * may * 100:.1f} % del alto (mínimo, {m * 100:.0f} %) porque no cabe más grande, y en un móvil se lee mal: texto más corto, menos cosas o más zona")


def fijos_motion(plan, L, F, FPS, ajuste):
    """Tramos [(f0, f1)] en que el presentador va en TARJETA o en PANTALLA PARTIDA, o se ASIENTA tras un bloque. Ahí el montaje no cambia de escala ni
    deriva (paso3_plan.py los marca «fijo» a ×1,0): dentro de su caja, un corte de escala es un salto de tamaño del
    presentador, y en las refs va a ×1 (AT M01, AS A23). Visto en el banco con bruto real, 2026-12-09."""
    pre = PREAJUSTES.get(getattr(plan, "MOTION_PREAJUSTE", None) or ajuste("MOTION_PREAJUSTE", "camara"), PREAJUSTES["camara"])
    tr = {**TRANS, **ajuste("MOTION_TRANS", {})}; out = []
    for a, seg, *op in getattr(plan, "BLOQUES", []):
        o = {**pre, **(op[0] if op else {})}; f0 = L.ancla(a) + 1; D = F(seg)
        if o["modo"] == "tarjeta": out.append((f0, f0 + D))
        elif o["modo"] == "pantalla" and o.get("asienta", True): out.append((f0 + D, f0 + D + max(1, round(tr["asienta"] * FPS / 30))))      # la vuelta se asienta ×1,245 → 1 sobre un plano a ×1: ampliado, sumaba ×1,52 y cortaba al acabar
        elif o["modo"] == "partida": out.append((max(0, f0 - F(0.4)), f0 + D + (0 if o.get("vuelta") == "corte" else max(1, round(tr["parte"] * FPS / 30)) + 1)))
    return out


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
        lado = o.get("lado", "izq" if modo == "tarjeta" else "der")      # dónde queda el PRESENTADOR
        caja = o.get("caja") or {"tarjeta": CAJA_TARJETA if lado == "izq" else _espejo(CAJA_TARJETA), "partida": (lambda c_: c_ if lado == "der" else _espejo(c_))(CAJA_PARTIDA_MITAD if o.get("reparto") == "mitad" else CAJA_PARTIDA)}.get(modo, [0, 0, 1, 1])
        card = {"x": caja[0], "y": caja[1], "w": caja[2] - caja[0], "h": caja[3] - caja[1], "r": RADIO_PARTIDA if modo == "partida" else RADIO}
        fin = D; sons = []; extra = {}; lienzo_ini = f0
        ini = f0      # desde cuándo hace falta el presentador limpio (el blur cut empieza ANTES del corte)
        zona = _zona_libre(modo, caja, lado); pisa = None      # pisa: fotograma en que su tarjeta, al volver, entra en la zona del gráfico
        # Lucas, 2026-12-09 (reset-dopamina, lista de 13,8 s a pantalla completa): «que salga mi cara también, aparte de las animaciones»
        if modo == "pantalla" and D > F(SIN_CARA_MAX) and not o.get("sin_cara"):
            print(f"AVISO MOTION: bloque a pantalla completa de {D / FPS:.1f} s en {f0 / FPS:.1f} s: más de {SIN_CARA_MAX} s hablando sin que se le vea. Ponlo en \"modo\": \"tarjeta\" o \"partida\" (él sigue en pantalla junto al gráfico), o \"sin_cara\": True si es a propósito")
        if modo == "pantalla":
            # Blur cut (CG, tira 01), igual en los dos sentidos: 6 f de desenfoque del plano que se va (0 → 10 px,
            # acelerando) + CORTE SECO + 10 f de enfoque del que entra (16–20 px → 0, lo que queda ×0,68 por fotograma).
            # Nada de fundido de opacidad, ni escala, ni desplazamiento. El gráfico (lienzo y piezas) entra desenfocado
            # con el corte y se desenfoca antes del corte de vuelta: eso lo hace Motion.tsx con "bc".
            # La vuelta lleva además el ASENTAMIENTO (tira 31): desde el corte, ×1,245 → 1 en 76 f. "asienta": False lo quita.
            s, e, asi = min(k("sale"), max(f0 - 1, 0)), k("vuelve"), (k("asienta") if o.get("asienta", True) else 0); ini = f0 - s      # un vídeo que abre con el gráfico: sin desenfoque de ida
            kf = [[-1, {}], [s - 1, {"blur": tr["blur_sale"]}, "quad_in"], [s, {"blur": tr["blur_sale"], "op": 0}, "lineal"],
                  [s + D - 1, {"op": 0, "blur": tr["blur_vuelve"]}], [s + D, {"op": 1, "blur": tr["blur_vuelve"]}, "lineal"], [s + D + e, {"blur": 0}, "decae_lento"]]
            if asi: extra["asienta"] = [s + D, asi, tr["asienta_esc"]]
            fin = s + D + max(asi, e); lienzo_fin = D
            # golpe grave + whoosh en ≈40 % de las entradas de bloque (CG): suena 3 f DESPUÉS del corte, con el gráfico; la vuelta, muda
            if o.get("whoosh", nb % 5 in (0, 2)): sons += [["whoosh-short", 0.42, 0], ["impact-bass-1", 0.23, round(3 * FPS / 30)]]      # +3 dB tras el banco: a la altura de la voz, como en la ref
        elif modo == "tarjeta":
            # Encogido (AT, tira 18): la MÁSCARA se cierra en 13 f ease-out expo y el plano, a ×1, se desliza para dejar la
            # cara centrada. Sin desenfoque, sin sombra. La vuelta es un CORTE SECO ("vuelta": "crece" → crece en 10 f).
            c = k("encoge"); kf = [[0, {}], [c, card, "expo_out"]]; lienzo_fin = D; extra["encima"] = True      # el panel entra por DETRÁS de la tarjeta, que lo va destapando
            if o.get("vuelta") == "crece": kf += [[D - k("crece"), card], [D, {}, "quad_in_out"]]; pisa = f0 + D - k("crece") + _pisa(caja, zona, k("crece"), 2)
            if o.get("whoosh", True): sons.append(["whoosh-short", 0.16, -F(0.17)])      # AT: sube 5 f antes y tiene el pico en el corte; bajo (−9 a −23 dB)
        elif modo == "partida":
            # Pantalla partida (AS, tira 18b): todo se mueve A LA VEZ con una sola ease-in-out cúbica de 31 f. El
            # presentador SE DESLIZA a su tarjeta, siempre opaco y nítido, y pasa POR ENCIMA de lo que aparece ("encima").
            # Empieza 0,4 s antes del ancla (a la palabra va por la mitad) y vuelve igual, 32 f. Sin sonido. "vuelta": "corte" → vuelve en seco.
            m = k("parte"); ini = max(0, f0 - F(0.4)); a0 = f0 - ini
            kf = [[0, {}], [m, card, "in_out"]]; fin = a0 + D
            if o.get("vuelta") != "corte": kf += [[fin, card], [fin + m + 1, {}, "in_out"]]; pisa = f0 + D + _pisa(caja, zona, m + 1, 3); fin += m + 1
            lienzo_ini = ini; lienzo_fin = fin; extra.update(encima=True, filo=True)
        else:   # gris
            l_ = k("lava"); kf = [[0, {}], [l_, {"gris": 1, "sat": 0}, "in_out"], [D - l_, {"gris": 1, "sat": 0}], [D, {}, "in_out"]]; lienzo_fin = D
        # Él nunca crece por encima de algo encendido (2026-12-24: Matt Penny 5:31,5 crece sobre el lienzo ya vacío; Aleix 7:55 y 9:27
        # quita rótulos y marcas justo antes de crecer; Adrián 22:10 y 24:01 vacía antes de volver): la zona se apaga en
        # «vacia» fotogramas y acaba justo cuando su tarjeta va a pisarla, sin dejarla vacía mientras espera.
        vac = round(tr["vacia"] * FPS / 30) if pisa else 0
        # Un bloque pegado a la vuelta de un bloque «pantalla» (menos de lo que tarda en enfocar): el presentador entraba
        # NÍTIDO de golpe y se encogía en el fotograma siguiente. Entra desenfocado como en cualquier vuelta y enfoca mientras se mueve.
        ant = bloques[-1] if bloques else None
        if ant and ant["modo"] == "pantalla" and modo != "pantalla" and 0 <= ini - ant["f1"] < k("vuelve"): extra["enfoca"] = [ant["f1"] - ini, tr["blur_vuelve"]]
        # …y si aún se estaba asentando (×1,245 → 1), sigue asentándose dentro de su caja: sin esto, salto de escala al empezar el bloque
        if ant and ant.get("asi") and modo != "pantalla" and 0 < ini - ant["f1"] < ant["asi"]: extra["asienta"] = [ant["f1"] - ini, ant["asi"], tr["asienta_esc"]]
        # en «pantalla» el asentamiento ocurre sobre el plano de VUELTA (f0 + D), no sobre el que queda debajo del lienzo: con la cara
        # del arranque el punto fijo caía fuera del pelo (reset-dopamina, 2026-12-09: 212 px a un lado y 100 px arriba en la vuelta del título)
        cara = cara_en(f0 + D + 2) if modo == "pantalla" and o.get("asienta", True) else cara_en(f0 + 2)
        # la cara en el plano: centro (para centrarla en la tarjeta) y LÍNEA DEL PELO (punto fijo del asentamiento: 50 % / 16 % en CG;
        # centro de la cara − 0,61 × su ancho: con × 1 caía por encima de la cabeza, banco 2026-12-09)
        base = {"t": "m_base", "f0": ini, "f1": ini + fin, "kf": kf, "tema": tema, "ay": round(cara[1], 3) if cara else 0.38, "cx": round(cara[0], 3) if cara else 0.5,
                "aye": round(max(0.04, cara[1] - cara[2] * 0.61 * 16 / 9), 3) if cara else 0.16, **extra}
        if modo == "tarjeta" and float(o.get("acerca", ACERCA_TARJETA)) > 1: base["acerca"] = float(o.get("acerca", ACERCA_TARJETA))
        lienzo = None
        if modo != "gris":
            lienzo = {"t": "m_lienzo", "f0": lienzo_ini, "f1": lienzo_ini + lienzo_fin, "tema": tema, **({"sons": [[n_, g_, e_ + f0 - lienzo_ini] for n_, g_, e_ in sons]} if sons else {})}
            if modo == "pantalla": lienzo["bc"] = [0, D]
            if o.get("vacio_ok"): lienzo["vacio_ok"] = True      # el lienzo casi vacío es a propósito: ni lienzo_vacio ni ver.py --lienzo avisan
            if modo == "partida" and o.get("panel", True): lienzo["panel"] = zona; lienzo["panel_r"] = RADIO_PARTIDA      # la zona gráfica es una tarjeta (AS)
            if vac and "panel" in lienzo: lienzo["vacia"] = [pisa - lienzo_ini, vac]      # el panel se apaga con sus piezas
            items.append(lienzo)
        elif sons: base["sons"] = sons
        items.append(base)
        for b_ in bloques:      # dos bloques seguidos: el anterior acaba donde entra el nuevo (y sus piezas, con él)
            if b_["f0"] < ini < b_["f1"]:
                print(f"AVISO MOTION: el bloque de {b_['f0'] / FPS:.1f} s duraba {(b_['f1'] - ini) / FPS:.1f} s más allá de la entrada del siguiente ({ini / FPS:.1f} s): se corta ahí"); b_["f1"] = ini
            b_["fin"] = min(b_["fin"], max(ini, b_["f0"]))
        bloques.append({"ini": ini, "f0": f0, "f1": f0 + D, "tema": tema, "zona": zona, "modo": modo, "pisa": pisa, "vac": vac, "lienzo": lienzo, "asi": asi if modo == "pantalla" else 0,
                        # hasta cuándo se ve su lienzo (en la partida, hasta que el presentador acaba de volver por encima) y si las piezas se van CON el bloque
                        # (corte de vuelta, o el presentador que crece o vuelve): sin fundido propio y sin lienzo vacío al final
                        "fin": ini + fin if modo == "partida" else f0 + D, "corte": modo != "gris", "nace": ini + round(0.7 * k("parte")) if modo == "partida" else f0})
        # un bloque que empieza mientras el anterior aún vuelve (asentamiento): la vuelta se corta en el bloque nuevo
        for prev in items[:-2] if modo != "gris" else items[:-1]:
            if prev["t"] in ("m_base", "m_lienzo") and prev["f0"] < ini < prev["f1"]: prev["f1"] = ini

    def rel(x, f0, antes=0):
        """Un tiempo dentro de una pieza: número = segundos desde su entrada; ancla = esa palabra (menos `antes` s)."""
        return F(x) if isinstance(x, (int, float)) else L.ancla(x) + 1 - f0 - F(antes)

    for a, seg, tipo, *op in MOTION:
        o = dict(op[0]) if op else {}; f0 = L.ancla(a) + 1 - F(o.pop("antes", 0)); f1 = f0 + F(seg)
        # palabra a palabra: la pieza empieza 3 f antes de su primera palabra (el adelanto de cada palabra), para que la primera también haga su entrada
        ad = round(3 * FPS / 30) if tipo == "palabras" else 0
        if ad and f0 - ad >= 0 and not any(f0 - ad < x <= f0 for b_ in bloques for x in (b_["f0"], b_["f1"], b_["fin"])): f0 -= ad
        b = next((b for b in reversed(bloques) if b["f0"] <= f0 < b["f1"]), None)
        if b and f0 < b["nace"]: f0 = b["nace"]      # pantalla partida: nada nace mientras el presentador aún le pasa por encima (su entrada no se vería)
        # MOTION_CIFRA = "llega" (estilos/motion.py), o "llega" en la pieza: el último dígito sale cuando se dice el número, y no 24 f después de su ancla. El número se busca
        # en la voz desde el ancla; "llega_en": ancla (o segundos) lo dice a mano. Si no se encuentra, la cifra se queda como antes: adelantarla a ciegas la enseñaría sin haberla dicho
        cae = o.get("dur_f", 24)
        if tipo == "cifra" and o.pop("llega", "llega_en" in o or ajuste("MOTION_CIFRA", "sale") == "llega"):
            dice = f0 + rel(o.pop("llega_en"), f0) if "llega_en" in o else numero_dicho(L, o, f0, min(f1, f0 + F(CIFRA["busca"])))
            if dice is None: print(f"AVISO MOTION: «cifra» en {f0 / FPS:.1f} s: en los {CIFRA['busca']:.0f} s desde su ancla la voz no trae «{o.get('hasta')}» escrito con cifras: cuenta desde el ancla, como antes. Dile cuándo se dice: \"llega_en\": (clip, \"mil euros\", 0)")
            else:      # nunca antes de su bloque, de que él acabe de volver del anterior, ni encima de la pieza a la que releva
                suelo = max([b["nace"] if b else 0, *(b_["fin"] for b_ in bloques if b_["fin"] <= f0), *(y["f1"] for y in items if y["t"] not in ("m_lienzo", "m_base") and y["f1"] <= f0 + 2)])
                f0, o["cuenta_en"], o["dur_f"], cae = cuenta_cifra(o, dice, f0, suelo, FPS)
                if o.get("etiqueta"): o.setdefault("etiqueta_en", (cae + round(9 * FPS / 30)) / FPS)
        o.pop("llega_en", None)
        it = {"t": "m_" + tipo, "f0": f0, "f1": max(f1, f0 + 1), "idioma": idioma}
        if b:
            it.update(tema=b["tema"], zona=list(b["zona"]))
            if it["f1"] > b["fin"]: print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s sigue {(it['f1'] - b['fin']) / FPS:.1f} s después de su bloque: se recorta al final del bloque"); it["f1"] = b["fin"]
            if b["modo"] == "pantalla":      # blur cut: la pieza se desenfoca con el cuadro entero; si está al corte, entra y sale CON él, sin animación propia
                it["bc"] = [b["f0"] - f0, b["f1"] - f0]
                if f0 - b["f0"] <= 1: it["sin_entrada"] = True
            if b["corte"] and it["f1"] >= b["f1"] - F(0.3): it["f1"] = b["fin"]; it["sin_salida"] = True      # se va con el bloque: con el corte, o cuando el presentador vuelve
            if b["vac"] and it["f1"] > b["pisa"]: it["f1"] = max(b["pisa"], f0 + 1); it["vacia"] = b["vac"]; it["sin_salida"] = True      # …y si vuelve deslizándose o creciendo, se apaga antes de que la pise
            if tipo == "capitulo":           # AT M09: el número llega 27 f después del corte, mientras la cámara del lienzo panea 994 px en 42 f
                if b["modo"] == "pantalla" and b["lienzo"] and f0 - b["f0"] <= 1:
                    b["lienzo"]["pan"] = [f0 - b["lienzo"]["f0"] + round(4 * FPS / 30), round(42 * FPS / 30), 994]
                    # …solo donde el paneo SE VE (rejilla). En el lienzo sin rejilla esos 27 f eran 0,9 s de pantalla vacía, cuatro veces
                    # en 3 min (reset-dopamina, 2026-12-09): ahí el número llega a los 4 f del corte, con el golpe
                    it["num_en"] = round((27 if b["tema"] in TEMAS_REJILLA else 4) * FPS / 30)
                else: it["num_en"] = round(10 * FPS / 30)
            if tipo == "sello" and b["tema"] in ("claro", "gris"): it["sobre_claro"] = True
        else:
            sig = min((b_["ini"] for b_ in bloques if b_["ini"] > f0), default=None)      # una pieza sobre el presentador se va antes de que él se aparte
            if sig is not None and it["f1"] > sig:
                print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s seguía {(it['f1'] - sig) / FPS:.1f} s dentro del bloque siguiente: se recorta a su entrada"); it["f1"] = sig; it["hasta_bloque"] = True
            vuelve = next((b_ for b_ in bloques if b_["f1"] <= f0 < b_["fin"]), None)
            if vuelve: print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s entra mientras el presentador aún vuelve de la pantalla partida (le quedan {vuelve['fin'] - f0} fotogramas y pasa por encima): retrásala o acorta el bloque")
            cara = cara_en(f0 + 2); it["sobre"] = "presentador"
            if tipo == "capitulo": it["num_en"] = 0
            # MOTION_LADO = "izq" | "der" en plan.py: el lado de TODO lo que va sobre el presentador en este vídeo. El lado
            # automático solo mira la cara, y en el banco con bruto real mandó textos sobre una ventana (fondo claro).
            fijo = getattr(plan, "MOTION_LADO", None)
            if fijo and "zona" not in o:
                it["zona"] = [0.05, 0.1, max(0.4, cara[0] - 0.14) if cara and cara[0] >= 0.5 else 0.45, 0.9] if fijo == "izq" else [min(0.6, cara[0] + 0.14) if cara and cara[0] < 0.5 else 0.55, 0.1, 0.95, 0.9]
                if cara and (fijo == "izq") == (cara[0] < 0.42 if fijo == "izq" else cara[0] <= 0.58): print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s: MOTION_LADO = \"{fijo}\" y la cara está en ese lado (x = {cara[0]:.2f}): míralo con ver.py")
                if "lado" not in o: it["lado"] = fijo
            elif cara: it["zona"] = [0.05, 0.1, max(0.4, cara[0] - 0.14), 0.9] if cara[0] >= 0.5 else [min(0.6, cara[0] + 0.14), 0.1, 0.95, 0.9]
            elif tipo not in ("palabras", "cta", "titular") and "zona" not in o and "x" not in o:
                print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s va sobre el presentador y no hay cara detectada en ese plano: cae en el centro; pon \"zona\" o \"lado\" y míralo con ver.py")
            if tipo in ("rotulo", "palabras", "tecleo") and "lado" not in o and "lado" not in it: it["lado"] = "izq" if (not cara or cara[0] >= 0.5) else "der"      # junto a la cabeza, al lado contrario
            if tipo == "pildoras" and "zona" not in o and "zona" in it: it["zona"][3] = 0.72      # las manos: con 0,9 la última fila las tocaba (banco 2026-12-09)
            if tipo == "rotulo":      # el rótulo se queda a ≥ 148 px de la oreja (AT A02; en el banco quedó a 71): se limita su ancho
                lado_ = o.get("lado") or it.get("lado") or "der"; mg = o.get("margen", 0.0625); tam_ = o.get("tam", 0.105)
                if cara and "ancho" not in o:
                    libre = (cara[0] - cara[2] / 2 if lado_ == "izq" else 1 - cara[0] - cara[2] / 2) - mg - 0.083      # 148 px + 12 px de oreja
                    if libre >= 0.2: it["ancho"] = round(min(0.42, libre), 3)
                larga = max((len(w) for w in str(o.get("texto", "")).replace("|", " ").split()), default=0) * 0.45 * tam_ * 9 / 16      # ancho de la palabra más larga en la letra condensada
                if larga > o.get("ancho", it.get("ancho", 0.42)) + 0.005:
                    print(f"AVISO MOTION: «rotulo» en {f0 / FPS:.1f} s: «{o.get('texto')}» mide ≈{larga * 100:.0f} % del ancho y solo hay {o.get('ancho', it.get('ancho', 0.42)) * 100:.0f} % hasta la cabeza: otra palabra clave más corta o pártela en dos líneas con «|»")
        # ---- datos que dependen de la línea de voz ----
        if tipo == "palabras":       # cada palabra, en el fotograma en que se dice (alineación del paso 1)
            from comun import buscar, norm
            i0, i1 = buscar(L.palabras, *a) if not isinstance(a, str) else (None, None)
            if i0 is None: raise SystemExit("MOTION palabras: el ancla tiene que ser una frase (clip, \"frase\", n): sus palabras son el texto")
            por = int(o.pop("por_linea", 5)); ws = []; cl = {norm(c) for c in o.get("clave", [])}
            # la puntuación de la transcripción no se rotula: fuera el punto y la coma finales; la palabra clave (grande), sin ningún signo
            limpia = lambda w: (w.strip().strip(".,;:…\"«»()¿?¡!") if norm(w) in cl else w.strip().rstrip(".,;:…")) or w.strip()
            for j, i in enumerate(range(i0, i1 + 1)):
                if j and j % por == 0: ws.append([0, "|"])
                ws.append([int(round(L.palabras[i]["o0"])) - f0, limpia(L.palabras[i]["w"])])
            it["ws"] = ws
            if not it.get("sin_salida"): it["f1"] = max(it["f1"], int(round(L.palabras[i1]["o1"])) + F(0.5))
            if not b:      # sobre el presentador: el alargue de lectura no puede meterla en el bloque siguiente (se quedaba sobre el lienzo)
                sig = min((b_["ini"] for b_ in bloques if b_["ini"] > f0), default=None)
                if sig is not None and it["f1"] >= sig: it["f1"] = sig; it["hasta_bloque"] = True
        if tipo == "3d":             # escena 3D (estudio/src/comun/motion3d/): opaca, tapa al presentador
            n3 = len(o.get("escenas", []))
            if not n3: raise SystemExit("MOTION 3d: falta \"escenas\": [{\"etiqueta\", \"titulo\", \"cifra\", \"unidad\", \"grafico\"}, …]")
            en3 = list(o.get("en", []))
            if len(en3) == n3 - 1: en3 = [0] + en3      # «en» = la palabra de cada escena a partir de la segunda (la primera, con la pieza)
            if len(en3) != n3: raise SystemExit(f"MOTION 3d en {f0 / FPS:.1f} s: {n3} escenas y {len(o.get('en', []))} anclas en «en» (una por escena desde la segunda)")
            o["en"] = [0 if x is None else x for x in en3]
            if not b and "zona" not in o: it.pop("zona", None); it.pop("lado", None)      # sin bloque, el cuadro entero (no el hueco junto a la cara)
            if not b:      # fuera de un bloque lleva su propio lienzo debajo (la escena es transparente: se vería sobre el presentador)
                it["tema"] = o.get("tema") or pre["tema"]
                if o.get("fondo") != "escena": items.append({"t": "m_lienzo", "f0": f0, "f1": it["f1"], "tema": it["tema"]})
                print(f"AVISO MOTION: «3d» en {f0 / FPS:.1f} s va fuera de un BLOQUE: tapa al presentador {(it['f1'] - f0) / FPS:.1f} s, y entra y sale de golpe. Mejor dentro de un bloque «tarjeta» (él sigue a la vista) o «pantalla»")
            elif b["modo"] == "partida": print(f"AVISO MOTION: «3d» en {f0 / FPS:.1f} s en pantalla partida: la zona libre es estrecha (25 %); mejor un bloque «tarjeta» o «pantalla»")
            if (not b or b["modo"] == "pantalla") and it["f1"] - f0 > F(SIN_CARA_MAX) and not o.get("sin_cara"):
                print(f"AVISO MOTION: «3d» de {(it['f1'] - f0) / FPS:.1f} s sin que se le vea (más de {SIN_CARA_MAX} s): bloque «tarjeta», o \"sin_cara\": True si es a propósito")
        antes = 0
        if tipo == "lista":          # MOTION_LISTA_HUECOS (estilos/motion.py), o "huecos" en la pieza: todas las filas puestas y vacías desde el primer fotograma, sin que nada se recoloque
            antes = ADELANTO_LISTA
            if o.pop("huecos", ajuste("MOTION_LISTA_HUECOS", False)): it["huecos"] = True; antes = ADELANTO_HUECO
        if "en" in o:                # filas de lista, iconos, píldoras, nodos, barras: en su palabra; las listas, «antes»
            # una lista que entra con el corte de su bloque: la primera fila llega ya subiendo (hasta «antes» del corte), como las demás antes de su palabra
            suelo = -F(antes) if tipo == "lista" and it.get("sin_entrada") else 0
            it["en"] = [max(suelo, rel(x, f0, antes)) for x in o.pop("en")]
        # MOTION_DIAGRAMA_PISTA = False (estilos/motion.py), o "pista" en la pieza: ninguna raya sale antes que su caja y el grupo va centrado (Motion.tsx → DiagramaCadena).
        # Si entra con el corte de su bloque, la primera caja ya está puesta en él: ni un fotograma de lienzo vacío
        if tipo == "diagrama" and not o.pop("pista", ajuste("MOTION_DIAGRAMA_PISTA", True)):
            it["pista"] = False
            if it.get("sin_entrada") and it.get("en"): it["en"][0] = 0
        if tipo == "lista" and any(isinstance(x, dict) for x in o.get("filas", [])):      # fila con logos: {"txt": "Redes sociales", "logos": [{"img", "en"}, …]}; sin «en», con su fila
            fs = [x if isinstance(x, dict) else {"txt": x} for x in o["filas"]]; o["filas"] = [x["txt"] for x in fs]
            if any("signo" in x for x in fs): o["signo"] = [x.get("signo", o.get("signo")) for x in fs]
            it["logos"] = [[{**lg, "en": rel(lg["en"], f0) if "en" in lg else it.get("en", [i * 30 for i in range(len(fs))])[n_]} for lg in x.get("logos", [])] for n_, x in enumerate(fs)]
        # «signo»: "no" en la pieza, o en una fila ({"txt", "signo"}) o un icono: ✕ en el neutro y apagado, para lo que se QUITA; el ✓ del acento, solo para lo que sí (Motion.tsx → esNo)
        for sg in [*(o["signo"] if isinstance(o.get("signo"), list) else [o.get("signo")]), *(x.get("signo") for x in o.get("iconos", []))]:
            if sg not in (None, "no", "si"): raise SystemExit(f"MOTION {tipo} en {f0 / FPS:.1f} s: «signo» es \"no\" (✕, lo que se quita) o \"si\" (✓), no {sg!r}")
        if tipo == "iconos" and "tam" not in o and it.get("zona"):      # la fila entera cabe en su zona (paso 1,31 × diámetro); nunca más del 20,5 % del alto de la ref
            n_ = max(1, len(o.get("iconos", []))); it["tam"] = round(min(0.205, 0.94 * (it["zona"][2] - it["zona"][0]) * 16 / 9 / (n_ * 1.31)), 4)
        minimo = o.pop("letra_min", ajuste("MOTION_LETRA_MIN", 0))
        for kk in ("zooms", "marcas"):
            if kk in o: it[kk] = [[rel(z[0], f0), *z[1:]] for z in o.pop(kk)]
        # MOTION_CAPITULO = "lleno" (estilos/motion.py), o "lleno" en la pieza: número y título llenan el cuadro (Motion.tsx → CapituloLleno) y el título
        # entra 8 f después del número, sin esperar a su palabra (un número de segundos en «titulo_en» sí manda). Sobre el presentador, como siempre: ahí no hay cuadro que llenar
        lleno = tipo == "capitulo" and o.pop("lleno", ajuste("MOTION_CAPITULO", "medido") == "lleno") and b is not None; a_mano = isinstance(o.get("titulo_en"), (int, float))
        for kk in ("gana_en", "num_en", "empieza", "texto_en", "titulo_en", "etiqueta_en", "cierre_en", "confeti_en"):
            if kk in o: it[kk] = rel(o.pop(kk), f0)
        if lleno:
            it["lleno"] = True
            if not a_mano: it["titulo_en"] = min(it.get("titulo_en", 10 ** 9), it["num_en"] + round(8 * FPS / 30))
        if tipo == "captura" and "img" in o and "iw" not in o:
            im = cv2.imread(f"{estudio}/public/{o['img']}", cv2.IMREAD_UNCHANGED)
            if im is None: raise SystemExit(f"MOTION captura: no encuentro estudio/public/{o['img']}")
            it["ih"], it["iw"] = im.shape[:2]
        if tipo == "clip" and "src" in o and "vw" not in o:
            r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f"{estudio}/public/{o['src']}"], capture_output=True, text=True).stdout.strip()
            if not r: raise SystemExit(f"MOTION clip: no encuentro estudio/public/{o['src']}")
            it["vw"], it["vh"] = (int(x) for x in r.split(",")[:2])
        it.update(o)
        if minimo: letra_minima(it, minimo, f"{f0 / FPS:.1f} s")
        # ---- sonido (motion.md § 6): casi todo mudo; suena el cambio que lo pide ----
        sons = list(o.get("sons", []))
        if not o.get("mudo"):
            if tipo == "capitulo":     # AT (tira 17): whoosh con el pico en el corte; golpe SECO (≈2–3 f, no una campana) 5 f ANTES del número; otro whoosh en el corte de salida
                sons += [["whoosh-short", 0.26, -F(0.1)], ["golpe-videojuego", 0.14, max(0, it.get("num_en", 0) - round(5 * FPS / 30)), max(2, round(3 * FPS / 30))]]      # grave y seco (88 % bajo 200 Hz), recortado a 3 f; no el subgrave de la entrada del bloque: sonando a la vez se cancelaban
                if it.get("sin_salida"): sons.append(["whoosh-short", 0.22, it["f1"] - it["f0"] - F(0.1)])
            elif tipo == "sello": sons += [["whoosh-short", 0.22, -F(0.25)], ["impact-bass-1", 0.34, 3]]
            elif tipo == "slam": sons += [["impact-bass-2", 0.28, it.get("ent", 4)]]
            elif tipo == "3d":         # cada latigazo de cámara (9 f, llega EN la palabra) con su whoosh; el alejamiento del cierre, uno largo; el confeti, chispas
                sons += [["whoosh-short", 0.20, max(0, e - F(0.25))] for e in it["en"][1:]]
                if it.get("cierre"):
                    ce = it.get("cierre_en", it["f1"] - it["f0"] - F(2.4)); it["cierre_en"] = ce; sons.append(["whoosh-cinematic", 0.16, max(0, ce)])
                if it.get("confeti"):
                    if "confeti_en" not in it:      # como Pieza3D: cuando la cifra de la última escena acaba de contar
                        e0 = max(it["en"][-1], F(0.3)) if len(it["en"]) > 1 else 0; e1 = it.get("cierre_en", it["f1"] - it["f0"]) if it.get("cierre") else it["f1"] - it["f0"]
                        it["confeti_en"] = round(e0 + F(0.2 if len(it["en"]) == 1 else 0.15) + F(min(2.2, max(0.6, (e1 - e0) / FPS - 0.6))))
                    sons.append(["sparkle", 0.14, it["confeti_en"]])
            elif tipo in ("lista", "iconos") and o.get("pops", tipo == "iconos"): sons += [["pop", 0.10, e] for e in it.get("en", []) if e >= 0]
            elif tipo == "tecleo":
                n = len(str(it.get("texto", ""))); cps = it.get("cps", 22.2)
                sons += [["typing", 0.20, max(0, it.get("empieza", 9) - 2), max(1, round(n / cps * FPS))]]      # YA (tira 10): el teclado empieza 2 f antes de la primera letra
            elif tipo == "cifra" and any(s in f"{it.get('prefijo', '')}{it.get('sufijo', '')}" for s in ("€", "$", "£")):
                sons += [["caja-registradora", 0.22, cae]]
        if sons: it["sons"] = sons
        if it.get("vacia"):      # lo que acaba de entrar se tiene que poder leer antes de apagarse
            enc = it["f1"] - it["vacia"] - f0 - max([0, *(e for e in it.get("en", [])), *(lg["en"] for x in it.get("logos", []) for lg in x), *(it.get(k_, 0) for k_ in ("texto_en", "titulo_en", "etiqueta_en")), *(w_[0] for w_ in it.get("ws", []))])
            if enc < F(0.5 if tipo == "palabras" else 1): print(f"AVISO MOTION: «{tipo}» en {f0 / FPS:.1f} s: lo último que entra se ve solo {max(0, enc) / FPS:.1f} s antes de que la zona se apague para que él vuelva: alarga el bloque o ponle \"vuelta\": \"corte\"")
        items.append(it)
    for it in items: it["f1"] = min(it["f1"], getattr(L, "total", it["f1"]))      # nada sigue después del último fotograma del vídeo
    for b in bloques:      # la tarjeta de la zona gráfica sobra si lo que va dentro ya trae su panel (captura, clip, comparación)
        if b["lienzo"] and "panel" in b["lienzo"] and any(it["t"] in ("m_captura", "m_clip", "m_comparacion") and b["f0"] <= it["f0"] < b["fin"] for it in items): del b["lienzo"]["panel"], b["lienzo"]["panel_r"]; b["lienzo"].pop("vacia", None)
    for it in items:       # un sello sobre una captura (casi siempre blanca) o un lienzo claro lleva relleno oscuro (Motion.tsx): el acento claro no se lee ahí
        if it["t"] == "m_sello" and any(c_["t"] == "m_captura" and c_["f0"] < it["f1"] and c_["f1"] > it["f0"] for c_ in items): it["sobre_claro"] = True
    # ---- dos piezas nunca comparten zona a la vez (como en la base: «nunca se renderiza con un solape») ----
    # Las que se colocan en el centro de su zona; rótulo, palabras, sello, titular y CTA tienen su propio sitio (x, y, lado).
    centro = {"m_lista", "m_cifra", "m_captura", "m_clip", "m_iconos", "m_tecleo", "m_capitulo", "m_slam", "m_pildoras", "m_comparacion", "m_diagrama", "m_barras"}
    lateral = lambda it: it["t"] in ("m_rotulo", "m_palabras") and it.get("sobre") == "presentador" and not it.get("centro") and "x" not in it
    donde = lambda it: ("lado", it.get("lado"), round(it.get("y", 0.4), 1)) if lateral(it) else it.get("zona")
    cs = [it for it in items if it["t"] in centro or lateral(it)]; pis = []
    for i, x in enumerate(cs):
        for y in cs[i + 1:]:
            if lateral(x) == lateral(y) and donde(x) == donde(y) and min(x["f1"], y["f1"]) - max(x["f0"], y["f0"]) > 2:
                pis.append(f"PISA MOTION: «{x['t'][2:]}» ({x['f0'] / FPS:.1f}-{x['f1'] / FPS:.1f} s) y «{y['t'][2:]}» ({y['f0'] / FPS:.1f}-{y['f1'] / FPS:.1f} s) a la vez en la misma zona")
    for x in (it for it in items if it["t"] == "m_3d"):      # la escena 3D llena su zona entera: ninguna otra pieza a la vez (sus textos van dentro)
        for y in items:
            if y is not x and y["t"] not in ("m_lienzo", "m_base") and min(x["f1"], y["f1"]) - max(x["f0"], y["f0"]) > 2:
                pis.append(f"PISA MOTION: «3d» ({x['f0'] / FPS:.1f}-{x['f1'] / FPS:.1f} s) y «{y['t'][2:]}» ({y['f0'] / FPS:.1f}-{y['f1'] / FPS:.1f} s) a la vez: los títulos y cifras van dentro de la escena")
    for p_ in pis: print(p_)
    if pis: raise SystemExit("Dos piezas motion se pisan: acorta la primera, retrasa la segunda o dale a una su \"zona\" [x0, y0, x1, y1]. Nunca se renderiza con un solape.")
    for c_ in (it for it in items if it.get("lleno")):      # un capítulo lleno deja su sitio a lo que sale a la vez arriba o abajo (la píldora de reset-dopamina 1:24)
        for y in (y for y in items if y is not c_ and y["t"] not in ("m_lienzo", "m_base") and min(c_["f1"], y["f1"]) - max(c_["f0"], y["f0"]) > 2):
            z, w = list(c_["zona"]), y.get("zona"); m = (z[1] + z[3]) / 2; c_["zona"] = z
            if w and w[1] > m: z[3] = min(z[3], round(w[1] - 0.04, 4))
            elif w and w[3] < m: z[1] = max(z[1], round(w[3] + 0.04, 4))
            elif y["t"] in ("m_palabras", "m_rotulo", "m_sello", "m_cta", "m_titular"): print(f"AVISO MOTION: «{y['t'][2:]}» en {y['f0'] / FPS:.1f} s sale a la vez que un capítulo que llena el cuadro y puede caerle encima: dale su \"zona\", retrásalo, o ponle \"lleno\": False al capítulo")
    return items



def zonas_lienzo(items):
    """[(f0, f1, [x0, x1], piezas, vacio_ok)] de cada bloque con lienzo: sus fotogramas sin contar la vuelta del presentador, la franja del cuadro que no tapa su tarjeta y lo que va dentro."""
    out = []
    for l in (x for x in items if x["t"] == "m_lienzo"):
        b = next((x for x in items if x["t"] == "m_base" and x["f0"] == l["f0"]), {}); kf = b.get("kf", []); f0, f1, x = l["f0"], l["f1"], [0, 1]
        if len(kf) > 1 and "w" in kf[1][1]:      # tarjeta o partida
            c = kf[1][1]; x = [c["x"] + c["w"], 1] if c["x"] < 1 - c["x"] - c["w"] else [0, c["x"]]
            if len(kf) > 2: f1 = min(f1, l["f0"] + kf[2][0])
            if b.get("filo"): f0 += kf[1][0]      # partida: mientras él se desliza ya se mueve algo (en tarjeta, a los 5 f está puesto)
        out.append((f0, f1, x, [p for p in items if p["t"] not in ("m_lienzo", "m_base") and p["f0"] < f1 and p["f1"] > f0], bool(l.get("vacio_ok"))))
    return out


def lienzo_vacio(items, FPS):
    """AVISO LIENZO, sin cambiar nada: un bloque que enseña solo un título, que se queda sin nada o en el que no pasa nada nuevo (LIENZO). Con los items ya cerrados: paso3 lo llama
    al final, para contar también los PROPIOS y los finales alargados. Lo que está puesto pero es pequeño no se sabe hasta pintarlo: eso lo mide ver.py --lienzo."""
    zs = zonas_lienzo(items); av = []
    di = lambda a, b, que: av.append((a, f"AVISO LIENZO: {a / FPS:.1f}-{b / FPS:.1f} s: {que}"))
    titulo = lambda p: p["t"] == "m_titular" or p["t"] == "m_capitulo" and not p.get("lleno")
    # desde cuándo enseña algo: con su primera fila, icono o nodo (una lista con huecos ya enseña sus filas vacías)
    desde = lambda p: p["f0"] + (max(0, min(p["en"])) if p.get("en") and not p.get("huecos") else 0)
    for f0, f1, _, ps, a_proposito in zs:
        if a_proposito: continue
        def sin(tramos):      # los ratos del bloque que esos tramos no cubren
            out, f = [], f0
            for a, b in sorted(tramos):
                if a > f: out.append((f, min(a, f1)))
                f = max(f, b)
            return out + ([(f, f1)] if f < f1 else [])
        algo = [(p["f0"] if p["t"] == "m_lista" and p.get("titulo") else desde(p), p["f1"]) for p in ps]
        for a, b in sin(algo):
            if a > f0 and b < f1: di(a, b, f"{b - a} fotogramas sin nada en el lienzo entre dos piezas: que la primera dure hasta que entra la segunda")
            elif b - a > LIENZO["hueco"] * FPS: di(a, b, f"{(b - a) / FPS:.1f} s sin nada en el lienzo: " + ("el bloque no tiene piezas" if (a, b) == (f0, f1) else "adelanta la primera pieza al corte" if a == f0 else "alarga la última pieza o acorta el bloque"))
        for a, b in sin([(desde(p), p["f1"]) for p in ps if not titulo(p)]):
            if b - a > LIENZO["titulo"] * FPS and any(x < b and y > a for x, y in algo): di(a, b, f"{(b - a) / FPS:.1f} s con solo un título en el lienzo: adelanta lo que va con él, hazlo grande (capítulo «lleno», slam) o empieza el bloque más tarde")
        if any(p["t"] in ("m_clip", "m_3d") for p in ps): continue      # un clip y la escena 3D no paran
        ev = {f0, f1}
        for p in ps:
            t = [0, p["f1"] - p["f0"], *(p.get("en") or []), *(w[0] for w in p.get("ws", [])), *(z[0] for k in ("zooms", "marcas") for z in p.get(k, [])), *(g["en"] for x in p.get("logos", []) for g in x),
                 *(p[k] for k in ("num_en", "titulo_en", "texto_en", "etiqueta_en", "gana_en") if k in p)]
            if p["t"] == "m_tecleo": t.append(p.get("empieza", 9) + round(len(str(p.get("texto", ""))) / p.get("cps", 22.2) * FPS))
            ev |= {p["f0"] + x for x in t}
        ev = sorted(e for e in ev if f0 <= e <= f1)
        for a, b in zip(ev, ev[1:]):
            if b - a > LIENZO["quieto"] * FPS: di(a, b, f"{(b - a) / FPS:.1f} s sin nada nuevo en el lienzo: marca o acerca lo que se está diciendo, añade la pieza que falta o vuelve antes a él")
    for _, x in sorted(av): print(x)
    if zs: print(f"lienzo: {len(av)} aviso{'s' * (len(av) != 1)} en {len(zs)} bloques. Lo que está puesto pero es pequeño solo se ve pintado: ver.py --lienzo (≈1 min)")
    return len(av)


def fuentes_base(items, tramos, slug):
    """El presentador de cada m_base sale del montaje limpio de su tramo (paso4_render.py limpio)."""
    for it in items:
        if it["t"] != "m_base": continue
        i = next(i for i, t in enumerate(tramos) if t[0]["o"] <= it["f0"] < t[-1]["o"] + t[-1]["n"])
        it["src"] = f"{slug}/limpio/t{i:03d}.mp4"; it["desde"] = it["f0"] - tramos[i][0]["o"]; it["tramo"] = i
