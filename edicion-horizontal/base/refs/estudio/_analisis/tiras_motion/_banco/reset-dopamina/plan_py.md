# Plan de imagen, gráficos y música del vídeo "reset-dopamina" (Lucas Álvarez): estilo MOTION (motion.md), preajuste «camara».
# Sale del guion gráfico (guion_grafico.md): una pieza por frase, cada una diciendo lo que dice la voz. Vídeo FINAL.
# ANCLAS: (clip, "frase literal", n) = fotograma en que empieza esa frase; ((…), s) desplazada; ("@tag", s) marca del EDL.
# K("tag") = el fotograma del CORTE en que empieza esa pieza del EDL. Un bloque que empieza en un corte de toma se ancla a
# K(...): su corte cae EN el corte de toma y los 6 f de desenfoque de antes quedan dentro de la toma anterior.
# seg(a, b) = segundos entre la entrada de un ancla y la de otra: las duraciones cuelgan de la voz y de los cortes, no de
# números puestos a mano (si cambia el EDL, se recolocan solas).
from comun import Linea
_L = Linea()
A, B = "IMG_5102", "IMG_5103"
I = "reset-dopamina/iconos/"      # iconos de línea (Lucide, ISC) en el acento y logos de marca (Simple Icons, CC0) en blanco


def K(tag): return ("@" + tag, -0.034)
def seg(a, b, mas=0.0): return round((_L.ancla(b) - _L.ancla(a)) / 30 + mas, 4)


MOTION_PREAJUSTE = "camara"      # blur cut a bloques a pantalla completa sobre lienzo oscuro; presentador a pantalla completa ≈ 2/3
MOTION_LADO = "izq"              # todo lo que va sobre el presentador, a la izquierda (armario de madera); a la derecha está la ventana

# frases que se usan de ancla más de una vez
DEJAR = (A, "dejar de bombardear a tu cerebro", 0)          # vuelta del bloque 1
ELIMINA = ((A, "elimina todo lo que te da", 0), 0.1)      # +0,1 s: «Durante 24 horas» se acaba de leer
PASAR = (B, "pasar 24 horas aislado", 0)
CAPT = ((A, "no puedes dejar de producir dopamina", 0), 0.3)
CAMBIOS = (B, "cambios reales", 0)

# ---- BLOQUES: tramos en que el gráfico manda y el presentador se aparta: (ancla, segundos, {modo, tema, lado, reparto, whoosh})
BLOQUES = [
    # TÍTULO · 2,1 s sin voz, a lienzo completo (blur cut de ida y de vuelta, con asentamiento)
    (K("titulo_fondo"), seg(K("titulo_fondo"), K("sobre")), {"modo": "pantalla", "whoosh": True}),
    # EL PROBLEMA · «El problema es que eso te quita enfoque. Te roba motivación. Y hace que cada vez le cueste más disfrutar…»
    #   pantalla partida: él se desliza a la derecha (31 f, desde el corte de toma) y a su lado nacen tres iconos; ha vuelto
    #   a pantalla completa justo en el corte a «Por eso hoy…» (vuelve mientras dice «…de las cosas simples»).
    #   «mitad»: con el 25 % de serie el rótulo de cada icono quedaba en 19 px de alto de letra.
    (("@enfoque", 0.366), seg(K("enfoque"), K("poreso"), -44 / 30), {"modo": "partida", "lado": "der", "reparto": "mitad"}),
    # 1 · «Primero, algo importante, no puedes dejar de producir dopamina. Eso es imposible. lo que sí puedes hacer es»
    #   UN solo bloque a lienzo completo: capítulo → captura real (Wikipedia) → sello. Vuelve en «dejar de bombardear…»
    (K("primero"), seg(K("primero"), DEJAR), {"modo": "pantalla", "whoosh": False}),
    # 2 · «Ahora sí, vamos con el plan. Durante 24 horas» → capítulo. Empieza en el corte de toma (el número llega 27 f
    #   después, en «vamos», y el título en «el plan») y vuelve en «elimina»
    (K("plan"), seg(K("plan"), ELIMINA), {"modo": "pantalla", "whoosh": False}),
    # «Fuera redes sociales … entretenimiento pasivo.» → la lista de lo que se quita, a lienzo completo
    (K("fuera"), seg(K("fuera"), K("objetivo")), {"modo": "pantalla", "whoosh": True}),
    # 3 · «¿Y qué haces en lugar de todo lo que estás quitando?» → capítulo; sale por corte al bloque siguiente
    (K("enlugar"), seg(K("enlugar"), K("lee")), {"modo": "pantalla", "whoosh": False, "asienta": False}),
    # «Lee, escribe a mano … Quédate contigo mismo.» → tarjeta + lista con casillas; el corte de vuelta ES el cambio de bruto
    (K("lee"), seg(K("lee"), K("sincero")), {"modo": "tarjeta", "whoosh": False}),
    # 4 · «Y ahí está la parte clave. No sirve de nada» → capítulo; vuelve en «pasar 24 horas aislado…»
    (K("clave"), seg(K("clave"), PASAR), {"modo": "pantalla", "whoosh": False}),
    # «Cuando termines, pregúntate … Bloquea tiempo sin interrupciones.» → tarjeta (él a la izquierda): las cuatro preguntas
    #   tecleadas y, después, los cambios, que se quedan hasta el corte de vuelta (= el corte de toma a «Consume menos…»)
    (K("preguntate"), seg(K("preguntate"), K("crea")), {"modo": "tarjeta", "whoosh": True}),
    # CIERRE · «Haz este reset, observa cómo te sientes y úsalo como punto de partida.» → diagrama de tres pasos
    (K("hazlo"), seg(K("hazlo"), K("comentarios")), {"modo": "pantalla", "whoosh": False}),
]

# ---- MOTION: piezas: (ancla, segundos, "tipo", {datos}). Dentro de un bloque toman su tema y su zona; fuera, van sobre el presentador.
# Rótulos: sin caja (su marca: Anton en el acento, sin cajas); el ancho lo limita paso3 para dejar ≥ 148 px a la oreja.
# Sobre el presentador, una pieza que acaba hasta 0,4 s después de un corte se va CON ese corte (paso3): por eso las
# duraciones van «hasta el corte siguiente».
_QS = [(B, "Qué me da energía", 0), (B, "Qué me la quita", 0), (B, "Qué consumo por hábito", 0), (B, "Qué necesito limitar", 0)]
_QT = ["¿Qué me da energía?", "¿Qué me la quita?", "¿Qué consumo por hábito?", "¿Qué necesito limitar?"]
_a = {}
MOTION = [
    # ================= GANCHO (sobre el presentador) =================
    # cifra: entra en «resetear», cuenta 0 → 24 mientras lo dice y clava el 24 en «24»; la unidad, en «horas»
    (_a.setdefault("cifra", (A, "resetear tu mente en 24 horas", 0)), seg(_a["cifra"], (A, "sin hacks y sin hacer nada extremo", 0), -5 / 30), "cifra",
        {"hasta": 24, "arriba": "Resetear tu mente en", "etiqueta": "HORAS", "etiqueta_en": (A, "horas", 0), "tam": 0.22}),
    # palabra a palabra junto a la cabeza; la clave, en su línea
    ((A, "sin hacks y sin hacer nada extremo", 0), 2.0, "palabras", {"clave": ["nada", "extremo"], "por_linea": 5}),
    # ================= TÍTULO (bloque pantalla) =================
    (K("titulo_fondo"), seg(K("titulo_fondo"), K("sobre")), "slam", {"texto": "RESET DE|DOPAMINA", "acento": False, "tam": 0.2, "zona": [0.06, 0.15, 0.94, 0.63], "mudo": True}),
    (("@titulo_fondo", 0.27), seg(K("titulo_fondo"), K("sobre"), -0.3), "slam", {"texto": "24 HORAS", "tam": 0.13, "zona": [0.06, 0.63, 0.94, 0.85], "mudo": True}),
    # ================= EL PROBLEMA =================
    # rótulo en dos niveles: el principio de la frase, pequeño, y la palabra clave en su palabra
    (_a.setdefault("r1", (A, "te está afectando más de lo que crees", 0)), seg(_a["r1"], K("estimulos")), "rotulo",
        {"arriba": "Te está afectando más de lo que crees", "texto": "SOBREESTIMULACIÓN|CONSTANTE", "texto_en": (A, "sobreestimulación constante", 0), "tam": 0.074}),
    # píldoras: una por estímulo, cada una en su palabra ("tema": "claro" = píldora oscura maciza, que se lee sobre la madera)
    (_a.setdefault("p1", (A, "Redes sociales, comida basura", 0)), seg(_a["p1"], K("placer")), "pildoras", {"tema": "claro", "tam": 0.042, "zona": [0.05, 0.08, 0.40, 0.72],
        "pildoras": ["Redes sociales", "Comida basura", "Notificaciones", "Vídeos cortos", "Series", "Videojuegos"],
        "en": [(A, "Redes sociales, comida basura", 0), (A, "comida basura", 0), (A, "notificaciones", 0), (A, "vídeos cortos", 0), (A, "series", 0), (A, "videojuegos", 0)]}),
    ((A, "entrenando a tu cerebro para buscar placer inmediato", 0), 4.6, "palabras", {"clave": ["placer", "inmediato"], "por_linea": 5}),
    # pantalla partida: título de la escena (entra cuando él ya ha pasado) y tres iconos que nacen cada uno en su frase
    (_a.setdefault("t1", (A, "que eso te quita enfoque", 0)), seg(_a["t1"], K("poreso")), "titular", {"texto": "EL PROBLEMA", "clave": ["problema"], "x": 0.105, "y": 0.16, "tam": 0.075}),
    (_a.setdefault("i1", (A, "te quita enfoque", 0)), seg(_a["i1"], K("poreso")), "iconos", {
        "iconos": [{"img": I + "crosshair.svg", "txt": "Te quita enfoque"}, {"img": I + "battery-low.svg", "txt": "Te roba motivación"}, {"img": I + "meh.svg", "txt": "Te cuesta más disfrutar"}],
        "en": [(A, "te quita enfoque", 0), (A, "Te roba motivación", 0), (A, "le cueste más disfrutar", 0)]}),
    (_a.setdefault("r2", (A, "Por eso hoy te voy a enseñar", 0)), seg(_a["r2"], K("magico")), "rotulo",
        {"arriba": "Por eso hoy te voy a enseñar a hacer un", "texto": "RESET DE|DOPAMINA", "texto_en": (A, "reset de dopamina de 24 horas", 0)}),
    (_a.setdefault("p2", (A, "claridad mental", 0)), seg(_a["p2"], K("primero")), "pildoras", {"tema": "claro", "tam": 0.042, "zona": [0.04, 0.1, 0.41, 0.72],
        "pildoras": ["Claridad mental", "Sentir el control", "Salir del piloto automático"],
        "en": [(A, "claridad mental", 0), (A, "sentir el control", 0), (A, "salir del piloto automático", 0)]}),
    # ================= 1 · ALGO IMPORTANTE (bloque pantalla) =================
    (K("primero"), seg(K("primero"), CAPT), "capitulo", {"n": 1, "arriba": "Primero", "titulo": "ALGO|IMPORTANTE", "titulo_en": (A, "algo importante", 0), "sal": 6}),
    # captura real (es.wikipedia.org/wiki/Dopamina, 2026-12-09): zoom al primer párrafo y marcador sobre «dopamina» en su palabra
    (CAPT, seg(CAPT, DEJAR), "captura", {"img": "reset-dopamina/dopamina.png", "marco": "navegador", "url": "es.wikipedia.org/wiki/Dopamina", "alto": 0.92,
        "zooms": [[(A, "dejar de producir dopamina", 0), [0.0, 0.40, 0.56, 1.0]]],
        "marcas": [[((A, "producir dopamina", 0), 0.5), [0.057, 0.438, 0.153, 0.478], "marcador"]]}),
    # sello de veredicto que cae sobre la captura en «imposible» (sobre captura lleva relleno oscuro), hasta el corte de vuelta
    (_a.setdefault("s1", (A, "imposible", 0)), seg(_a["s1"], DEJAR), "sello", {"texto": "IMPOSIBLE", "x": 0.62, "y": 0.6, "tam": 0.15, "giro": -6}),
    (DEJAR, seg(DEJAR, K("estabiliza")), "rotulo", {"arriba": "Dejar de bombardear a tu cerebro con", "texto": "PLACER FÁCIL|E INMEDIATO", "texto_en": ((A, "placer fácil e inmediato", 0), 0.034)}),
    ((A, "tu mente empieza a estabilizarse", 0), 2.6, "palabras", {"clave": ["estabilizarse"], "grande": 1.7, "por_linea": 5}),
    (_a.setdefault("r4", (A, "Vuelves a tolerar el aburrimiento", 0)), seg(_a["r4"], K("plan")), "rotulo",
        {"arriba": "Vuelves a tolerar el aburrimiento", "texto": "RECUPERAS|EL PODER", "texto_en": (A, "recuperas el poder", 0)}),
    # ================= 2 · EL PLAN =================
    (K("plan"), seg(K("plan"), ELIMINA), "capitulo", {"n": 2, "arriba": "Ahora sí", "titulo": "EL PLAN", "titulo_en": (A, "el plan", 0)}),
    (_a.setdefault("p3", (A, "Durante 24 horas", 0)), seg(_a["p3"], ELIMINA, 0.13), "pildoras", {"antes": 0.13, "pildoras": ["Durante 24 horas"], "en": [0], "activa": 0, "tam": 0.05, "zona": [0.06, 0.76, 0.94, 0.9]}),
    ((A, "gratificación instantánea sin esfuerzo real", 0), 2.93, "palabras", {"clave": ["gratificación"], "por_linea": 8}),      # la clave, en la primera línea: «INSTANTÁNEA» debajo de «gratificación» tocaba la línea de arriba con su tilde
    # lista «FUERA» (bloque pantalla): cada fila sube 0,9 s antes de su palabra; al lado, las apps que nombra, cada una en su palabra
    (K("fuera"), seg(K("fuera"), K("objetivo")), "lista", {"titulo": "Fuera · 24 horas", "tam": 0.05, "zona": [0.06, 0.09, 0.58, 0.91],
        "filas": ["Redes sociales", "Comida ultraprocesada", "Azúcares", "Videojuegos", "Netflix", "Entretenimiento pasivo"],
        "en": [(A, "redes sociales", -1), (A, "comida ultraprocesada", 0), (A, "azúcares", 0), (A, "videojuegos", -1), (A, "Netflix", 0), (A, "entretenimiento pasivo", 0)]}),
    (_a.setdefault("i2", (A, "TikTok", 0)), seg(_a["i2"], K("objetivo")), "iconos", {"tam": 0.105, "zona": [0.60, 0.09, 0.95, 0.91], "pops": False,
        "iconos": [{"img": I + "marca-tiktok.svg"}, {"img": I + "marca-instagram.svg"}, {"img": I + "marca-youtubeshorts.svg"}, {"img": I + "marca-facebook.svg"}, {"img": I + "marca-netflix.svg"}],
        "en": [(A, "TikTok", 0), (A, "Instagram", 0), (A, "YouTube", 0), (A, "Facebook", 0), (A, "Netflix", 0)]}),
    # variante centrada abajo (como un subtítulo) con rotulador en la palabra clave
    ((A, "Tu objetivo es volver a pensar con claridad", 0), 2.6, "palabras", {"clave": ["claridad"], "resalte": "marcador", "centro": True, "por_linea": 8}),
    # ================= 3 · EN SU LUGAR =================
    (K("enlugar"), seg(K("enlugar"), K("lee")), "capitulo", {"n": 3, "arriba": "¿Y qué haces", "titulo": "EN SU LUGAR?", "titulo_en": (A, "en lugar de todo", 0)}),
    (K("lee"), seg(K("lee"), K("sincero")), "lista", {"titulo": "En su lugar", "check": True, "tam": 0.062,
        "filas": ["Lee", "Escribe a mano", "Haz una lista", "Camina sin móvil", "Entrena sin música"],
        "en": [(A, "Lee, escribe a mano", 0), (A, "escribe a mano", 0), (A, "haz una lista", 0), (A, "Sale a caminar sin móvil", 0), (A, "Entrena si puedes", 0)]}),
    # (sincero y meditar van seguidos en el bruto: no hay corte de toma; el rótulo se va con su fundido cuando ya se ha leído)
    ((B, "al principio puede ser incómodo", 0), 4.5, "rotulo", {"arriba": "Al principio puede ser incómodo, pero ahí está", "texto": "PARTE|DEL VALOR", "texto_en": (B, "parte del valor", 0)}),
    ((B, "sentarte en silencio sin hacer nada", 0), 3.3, "palabras", {"clave": ["silencio"], "por_linea": 9}),
    (_a.setdefault("r6", (B, "La idea es simple", 0)), seg(_a["r6"], K("clave")), "rotulo", {"arriba": "La idea es simple:", "texto": "QUITAR|RUIDO", "texto_en": (B, "quitar ruido", 0)}),
    # ================= 4 · LA PARTE CLAVE =================
    (K("clave"), seg(K("clave"), PASAR), "capitulo", {"n": 4, "arriba": "Y ahí está", "titulo": "LA PARTE|CLAVE", "titulo_en": (B, "la parte clave", 0)}),
    # tarjeta: título y las cuatro preguntas, cada una tecleada en su burbuja cuando la dice (caben enteras); se van juntas
    # cuando ya se ha leído la última y entran los cambios
    # (el titular va en dos piezas: con «arriba» y «texto» juntos la tilde de la Ú tocaba el sobretítulo)
    (_a.setdefault("t2", (B, "Cuando termines, pregúntate", 0)), seg(_a["t2"], CAMBIOS, -4 / 30), "titular", {"texto": "", "arriba": "Cuando termines", "x": 0.42, "y": 0.07}),
    (_a.setdefault("t3", (B, "pregúntate", 0)), seg(_a["t3"], CAMBIOS, -4 / 30), "titular", {"texto": "PREGÚNTATE", "x": 0.42, "y": 0.15, "tam": 0.085}),
    *[(q, seg(q, CAMBIOS), "tecleo", {"texto": t, "antes": 0.2, "tam": 0.046, "alinea": "izq", "zona": [0.42, 0.30 + 0.135 * i, 0.93, 0.43 + 0.135 * i]}) for i, (q, t) in enumerate(zip(_QS, _QT))],
    (CAMBIOS, seg(CAMBIOS, K("crea")), "lista", {"titulo": "Cambios reales", "numeros": True, "tam": 0.05,
        "filas": ["Reduce redes", "Mejora tu alimentación", "Tiempo sin interrupciones"],
        "en": [(B, "Reduce redes", 0), (B, "mejora tu alimentación", 0), (B, "Bloquea tiempo sin interrupciones", 0)]}),
    # ================= CIERRE =================
    (_a.setdefault("r7", (B, "Consume menos, crea más", 0)), seg(_a["r7"], K("saturado")), "rotulo", {"arriba": "Consume menos,", "texto": "CREA MÁS", "texto_en": (B, "crea más", 0)}),
    ((B, "Tu cerebro no está roto, solo está saturado", 0), 3.2, "palabras", {"clave": ["saturado"], "por_linea": 5, "tam": 0.047}),      # a 0,053 la primera línea llegaba a x 1068 px y la sien empieza en 1180 (112 px de aire); así, ≈ 200
    (_a.setdefault("r8", (B, "no necesitas añadir más cosas", 0)), seg(_a["r8"], K("hazlo")), "rotulo", {"arriba": "No necesitas añadir más cosas,", "texto": "NECESITAS|QUITAR", "texto_en": (B, "necesitas quitar", 0)}),
    (K("hazlo"), seg(K("hazlo"), K("comentarios")), "diagrama", {"nodos": ["Haz este reset", "Observa cómo te sientes", "Úsalo como punto de partida"],
        "en": [(B, "Haz este reset", 0), (B, "observa cómo te sientes", 0), (B, "úsalo como punto de partida", 0)]}),
    # comentarios: lo pide en la voz → píldora CTA abajo al centro, mientras lo dice (no pide suscribirse: sin botón)
    (_a.setdefault("cta", (B, "dime en comentarios", 0)), seg(_a["cta"], K("adios")), "cta", {"texto": "Dime en comentarios: ¿qué te ha costado más dejar?", "tam": 0.1}),
]

# ---- Dinamismo elegido a mano (los cortes de escala alternos los pone dinamica.py con los números de motion.py)
FUERTES = [(A, "porque eso no existe", 0)]      # punch-in mientras dura la frase

# ---- Música: «Moments of Hope» (pop emotivo, uplifting, 85 BPM; elegida por ficha, sin oír), una sola pista que avanza de
# ventana en ventana y acaba con su final real. Preajuste «camara»: bajo los bloques gráficos y baja; además el gancho y el
# título (música desde el segundo 0, base/intros.md) y el cierre. Ningún tramo sin voz se queda sin música.
PISTAS = {"hope": ("moments-of-hope_elliot-middleton_85bpm.wav", 85)}
NIVELES = {"BASE": -19.5, "TRAILER": -18.0, "TITULO": -8.0, "CIERRE": -18.5, "SINVOZ": -19.5}      # medido: con BASE -22 quedaba 19,3 dB bajo la voz (objetivo 14–17)      # motion.md § 7: ventanas de bloque a −22; SINVOZ casi como la base: los «aire» (V de 0,4 s) no deben bombear la música
VENTANAS = [
    ("hope", "inicio", ("@cuerpo", 3.5)),                       # gancho + título + arranque
    ("hope", ("@enfoque", -0.4), ("@poreso", 1.2)),             # pantalla partida «el problema»
    ("hope", ("@primero", -0.4), ("@bombardear", 2.4)),         # capítulo 1 + captura + sello
    ("hope", ("@plan", -0.4), ("@objetivo", 1.5)),               # capítulo 2 + lista «fuera»
    ("hope", ("@enlugar", -0.4), ("@sincero", 1.2)),            # capítulo 3 + lista «en su lugar»
    ("hope", ("@clave", -0.4), ("@crea", 0.3)),                 # capítulo 4 + preguntas y cambios
    ("hope", ("@hazlo", -0.4), "fin"),                          # diagrama + comentarios + despedida: acaba con el final de la canción
]

# ---- Lo demás de la base no se usa en este vídeo (motion.md § 9): sin recursos (plano fijo, stock no), sin botón (no lo pide).
BROLL = []
TRK = []
DETALLE = set()
FALLOS = []
REPETIR_OK = []
MAPAS = []
SUBS = []
TITULO = None
BOTONES = []
PROPIOS = []
TAPAR = []
FOCOS = []
ENTRADAS = []
DATOS = []
GOLPES = []
NOTAS = []
