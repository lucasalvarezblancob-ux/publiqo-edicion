# Plan de imagen y gráficos del vídeo "motion-banco": banco de pruebas del estilo MOTION (motion.md), preajuste «camara».
# Sale del guion gráfico (guion_grafico.md): una pieza por frase, cada una diciendo lo que dice la voz. Sin música.
# ANCLAS: (clip, "frase literal", n) = fotograma en que empieza esa frase; ((…), s) desplazada; nunca frames a mano.
# v2 (2026-12-09, código del estilo corregido con las tiras, commit 0854e86): rótulos en dos niveles con "texto_en",
# cifra contando desde su palabra, capítulo apilado con "titulo_en", tarjeta alta a la izquierda (de serie), pantalla
# partida que se adelanta sola 0,4 s, y una burbuja de tecleo.
A = "IMG_5102"

MOTION_PREAJUSTE = "camara"      # de serie: blur cut a bloques a pantalla completa sobre lienzo oscuro
MOTION_LADO = "izq"      # v2: todo lo que va sobre el presentador, a la izquierda (madera); a la derecha está la ventana

# ---- BLOQUES: tramos en que el gráfico manda y el presentador se aparta: (ancla, segundos, {modo, tema, caja, lado, whoosh})
BLOQUES = [
    # 5 · «Primero, algo importante,» → tarjeta de capítulo a pantalla completa (blur cut). El whoosh lo lleva el capítulo.
    ((A, "Primero, algo importante", 0), 1.9, {"modo": "pantalla", "whoosh": False}),
    # 6 · «no puedes dejar de producir dopamina. Eso es imposible. lo que sí puedes hacer es» → presentador encogido a tarjeta
    #     (de serie: alta, a la izquierda; vuelta por corte) + captura. Va pegado al capítulo: sin su whoosh (sonaría 1,9 s
    #     después del del capítulo; motion.md § 6: ≈3/min).
    ((A, "no puedes dejar de producir dopamina", 0), 4.77, {"modo": "tarjeta", "whoosh": False}),
    # 10 · «Fuera redes sociales … entretenimiento pasivo.» → lista a pantalla completa (blur cut de ida y vuelta con asentamiento)
    ((A, "Fuera redes sociales", 0), 13.27, {"modo": "pantalla", "whoosh": True}),
    # 13 · «Lee, escribe a mano … sin música,» → pantalla partida (se adelanta sola 0,4 s). El presentador, a la derecha y
    #     estrecho: la zona de serie del gráfico (735 px) no da para 5 iconos legibles. Acaba en «música» para que el
    #     presentador ya haya vuelto cuando entra el CTA (su tarjeta pasa por ENCIMA de todo mientras se desliza).
    ((A, "Lee, escribe a mano", 0), 6.93, {"modo": "partida", "lado": "der", "caja": [0.66, 0.10, 0.923, 0.90]}),
]

# ---- MOTION: piezas: (ancla, segundos, "tipo", {datos}). Dentro de un bloque toman su tema y su zona; fuera, van sobre el presentador.
MOTION = [
    # ---------- GANCHO (sobre el presentador) ----------
    # 1 · cifra: cuenta 0 → 24 en 24 f desde «24» y la unidad entra al decir «horas»
    ((A, "24 horas", 0), 2.1, "cifra", {"hasta": 24, "arriba": "Resetear tu mente en", "etiqueta": "HORAS", "etiqueta_en": (A, "horas", 0)}),
    # 1 · palabra a palabra, en bloque junto a la cabeza; la clave, en su línea y ×2,2
    ((A, "sin hacks y sin hacer nada extremo", 0), 2.0, "palabras", {"clave": ["nada", "extremo"], "por_linea": 5}),
    # 2 · rótulo en dos niveles: el principio de la frase, pequeño, y la palabra clave en su palabra (Anton, acento, sin caja)
    ((A, "te está afectando más de lo que crees", 0), 4.3, "rotulo", {
        "arriba": "Te está afectando más de lo que crees", "texto": "SOBREESTIMULACIÓN|CONSTANTE",      #  : parte en «afectando / más de lo que crees», sin viuda
        "texto_en": (A, "sobreestimulación constante", 0), "acento": True, "tam": 0.085}),
    # 3 · píldoras: una por estímulo, cada una en su palabra. "tema": "claro" = píldora oscura maciza (el vidrio de serie
    #     no se leía sobre la madera del fondo)
    ((A, "Redes sociales, comida basura", 0), 6.6, "pildoras", {
        "tema": "claro", "zona": [0.05, 0.08, 0.40, 0.80],      # un poco más arriba: la última no pisa la mano que levanta
        "pildoras": ["Redes sociales", "Comida basura", "Notificaciones", "Vídeos cortos", "Series", "Videojuegos"],
        "en": [(A, "Redes sociales, comida basura", 0), (A, "comida basura", 0), (A, "notificaciones", 0), (A, "vídeos cortos", 0), (A, "series", 0), (A, "videojuegos", 0)]}),
    # 4 · palabra a palabra
    ((A, "entrenando a tu cerebro para buscar placer inmediato", 0), 3.5, "palabras", {"clave": ["placer", "inmediato"], "por_linea": 5}),

    # ---------- 1 · ALGO IMPORTANTE ----------
    # 5 · capítulo (dentro del bloque pantalla): número, etiqueta y título apilados; el título, en «algo»
    ((A, "Primero, algo importante", 0), 1.9, "capitulo", {"n": 1, "arriba": "Primero", "titulo": "ALGO|IMPORTANTE", "titulo_en": (A, "algo importante", 0)}),
    # 6 · captura real (Wikipedia, «Dopamina») en panel con marco de navegador: zoom al primer párrafo (28 f, acaba al
    #     decir «dopamina») y marcador sobre «La dopamina» en su palabra
    ((A, "no puedes dejar de producir dopamina", 0), 4.77, "captura", {
        "img": "motion-banco/dopamina.png", "marco": "navegador", "url": "es.wikipedia.org/wiki/Dopamina", "alto": 0.8,
        "zooms": [[(A, "dejar de producir dopamina", 0), [0.0, 0.25, 0.56, 0.55]]],
        "marcas": [[(A, "dopamina", 0), [0.022, 0.366, 0.124, 0.403], "marcador"]]}),
    # 6 · sello de veredicto sobre la captura, hasta el corte de vuelta
    ((A, "imposible", 0), 1.64, "sello", {"texto": "IMPOSIBLE", "x": 0.79, "y": 0.30}),
    # 7 · rótulo en dos niveles: entra con el corte de vuelta y la clave llega en «placer»
    ((A, "dejar de bombardear a tu cerebro", 0), 4.1, "rotulo", {
        "arriba": "Dejar de bombardear a tu cerebro con", "texto": "PLACER FÁCIL|E INMEDIATO",
        "texto_en": (A, "placer fácil e inmediato", 0), "acento": True}),

    # ---------- EL PLAN ----------
    # 10 · lista «FUERA» (bloque pantalla): cada fila sube 0,9 s antes de su palabra
    ((A, "Fuera redes sociales", 0), 13.27, "lista", {
        "titulo": "Fuera", "tam": 0.058, "zona": [0.06, 0.09, 0.62, 0.91],
        "filas": ["Redes sociales", "Comida ultraprocesada", "Azúcares", "Videojuegos", "Netflix", "Entretenimiento pasivo"],
        "en": [(A, "redes sociales", -1), (A, "comida ultraprocesada", 0), (A, "azúcares", 0), (A, "videojuegos", -1), (A, "Netflix", 0), (A, "entretenimiento pasivo", 0)]}),
    # 10 · las redes que nombra, en píldoras al otro lado de la lista (se quedan hasta el corte de vuelta)
    ((A, "TikTok", 0), 11.67, "pildoras", {
        "pildoras": ["TikTok", "Instagram", "YouTube Shorts", "Facebook"], "zona": [0.64, 0.09, 0.94, 0.91],
        "en": [(A, "TikTok", 0), (A, "Instagram", 0), (A, "YouTube", 0), (A, "Facebook", 0)]}),
    # 11 · palabra a palabra, variante centrada abajo (como un subtítulo) con rotulador en la palabra clave
    ((A, "Tu objetivo es volver a pensar con claridad", 0), 2.6, "palabras", {"clave": ["claridad"], "resalte": "marcador", "centro": True, "por_linea": 8}),
    # 12 · tecleo: la pregunta, en burbuja de chat al lado de la cabeza (a la izquierda, sobre la madera). Solo cabe el principio de la frase: a 22,2 car./s
    #      la frase entera (51 letras) no acaba antes de que entre la pantalla partida, ni cabe en una línea al lado de la cara
    ((A, "¿Y qué haces en lugar de todo", 0), 2.27, "tecleo", {"texto": "¿Y qué haces en lugar de todo?", "y": 0.28}),
    # 13 · iconos (bloque partida): cada uno nace en su palabra, con rebote y pop
    ((A, "Lee, escribe a mano", 0), 6.93, "iconos", {
        "tam": 0.15,
        "iconos": [{"emoji": "📖", "txt": "Lee"}, {"emoji": "✍️", "txt": "Escribe a mano"}, {"emoji": "📝", "txt": "Haz una lista"}, {"emoji": "🚶", "txt": "Caminar sin móvil"}, {"emoji": "🏋️", "txt": "Entrena sin música"}],
        "en": [(A, "Lee, escribe a mano", 0), (A, "escribe a mano", 0), (A, "haz una lista", 0), (A, "sale a caminar sin móvil", 0), (A, "entrena si puedes", 0)]}),
    # 14 · CTA: el bruto no pide nada («suscríbete», enlace…); la píldora lleva el remate que sí se dice. Entra 13 f
    #      después de «quédate», cuando el presentador ha vuelto a pantalla completa (antes, su tarjeta la taparía)
    ((A, "quédate contigo mismo", 0), 2.2, "cta", {"texto": "Quédate contigo mismo", "antes": -0.43}),
]

# ---- Lo demás de la base no se usa en este vídeo (motion.md § 9): sin recursos, sin título, sin botones, sin música.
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
FUERTES = []
ENTRADAS = []
DATOS = []
GOLPES = []
NOTAS = []
PISTAS = {}
VENTANAS = []
