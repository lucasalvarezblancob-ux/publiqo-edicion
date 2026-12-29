import React from "react";
import { AbsoluteFill, Easing, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ACENTO, Marca, usarMarca } from "./marca";
import { F_ANCHA, F_RELLENO, F_TXT, usarFuentes } from "./fuentes";
import { PiezaIntro, TIPOS_INTRO } from "./Intro";
import { PiezaJuego, TIPOS_JUEGO } from "./Juego";
import { PiezaMotion, TIPOS_MOTION } from "./Motion";

// Capas gráficas del vídeo horizontal: SOLO lo que va encima de la imagen (fondo transparente, salvo el mapa).
// El montaje (cortes, zooms, planos de recurso) lo hace ffmpeg desde los brutos (herramientas/montaje/paso4_render.py);
// Remotion renderiza estas capas en ProRes 4444 con alfa, únicamente en los rangos de frames que llevan gráfico.
// Los items salen de capas.json, que escribe herramientas/montaje/paso3_plan.py. Todas las medidas van en fracción del
// alto (H), así el mismo código vale para 3840x2160, 2560x1440 y 1920x1080.
//
// Estilo (refs/dinamicos/CONTEXTO.md → Textos y títulos): una familia ancha y negra para lo grande, otra limpia para lo
// pequeño. Color por función: acento de marca = dato/énfasis; blanco = información; blanco en minúsculas entre
// asteriscos = comentario del editor. Contorno negro + sombra corta, sin cajas. Entran de golpe (pop) y salen por corte.
export type Item = Record<string, any>;

export const entra = (f: number, d = 7) => interpolate(f, [0, d], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
export const sale = (f: number, dur: number, d = 7) => interpolate(f, [dur - d, dur], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
// Entrada de un texto: de x0,86 a x1 en 5 fotogramas, frenando, SIN PASARSE (Lucas, 2026-11-14: «aparecen, se encogen un
// poco y luego se zoomean»: el antiguo 0,8 -> 1,06 -> 1 multiplicado por el crecimiento continuo encogía el texto un 5 %
// entre los fotogramas 3 y 6). Como nunca baja, pop(f) * crecimiento solo crece: entra rápido y sigue creciendo despacio.
export const pop = (f: number) => interpolate(f, [0, 5], [0.86, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
// contorno negro hecho con sombras (doce direcciones) + sombra corta
export const borde = (r: number) => {
  const s: string[] = [];
  for (let i = 0; i < 12; i++) s.push((Math.cos((i * Math.PI) / 6) * r).toFixed(1) + "px " + (Math.sin((i * Math.PI) / 6) * r).toFixed(1) + "px 0 #000");
  s.push("0 " + (r * 1.6).toFixed(1) + "px " + (r * 2.5).toFixed(1) + "px rgba(0,0,0,.6)");
  return s.join(", ");
};
// CONTORNO de los textos (G007, banco 2026-11-24): un trazo real (-webkit-text-stroke, pintado por DEBAJO del relleno con
// paint-order) y UNA sola sombra. Antes eran 12 copias en círculo (borde()): esquinas en escalera y la sombra se colaba
// entre el borde y el relleno (raya gris en los huecos de la E y la R). El trazo va centrado en el contorno de la letra y
// el relleno tapa su mitad interior: se ve r por fuera, igual que antes. CONTORNO = "sombras" en ajustes.py vuelve a lo de antes.
let CONTORNO_MODO = "trazo";
export const usarContorno = (m?: object) => { CONTORNO_MODO = (m && (m as { contorno?: string }).contorno) || "trazo"; };
export const contorno = (r: number): React.CSSProperties =>
  CONTORNO_MODO === "sombras" ? { textShadow: borde(r) } : {
    WebkitTextStroke: `${(2 * r).toFixed(1)}px #000`, paintOrder: "stroke fill",
    textShadow: "0 " + (r * 1.6).toFixed(1) + "px " + (r * 2.5).toFixed(1) + "px rgba(0,0,0,.6)" };
// Letra mínima de los textos SECUNDARIOS (la línea del título, «viernes» bajo «DÍA 1», «kcal al día»): fracción del alto (G014).
// A 0,034–0,04 la mayúscula mide el 2,4–2,9 % del alto y en el móvil no se lee (casa-creadores, revisión de 2026-11-25); en las
// referencias, 3,3–5 %. Sale de TEXTO_MIN (comun.marca); 0 = los tamaños de antes. `max` = ancho que tiene: si no cabe, se
// encoge, pero nunca por debajo del de antes. Mismo cálculo en comun.letra_peq.
let TEXTO_MIN = 0;
export const usarTextoMin = (m?: object) => { TEXTO_MIN = Number((m && (m as { texto_min?: number }).texto_min) || 0); };
export const letraPeq = (txt: string, antes: number, max: number, H: number) => Math.max(H * antes, Math.min(H * TEXTO_MIN, max / (Math.max(txt.length, 2) * 0.66)));
// tamaño de letra para que un texto de una línea quepa en `max` px (la familia ancha ocupa ~0,82 de su cuerpo por letra)
export const ajusta = (txt: string, max: number, tope: number, ancho = 0.82) => Math.min(tope, max / (Math.max(txt.length, 2) * ancho));
// NINGÚN texto se sale del cuadro (Lucas, 2026-11-17: «los textos no se pueden salir de pantalla nunca, es un error muy
// grande»): margen al borde y centro que se encoge para que la caja entera quepa. Mismo cálculo en comun.caja_texto.
export const MARGEN = 0.04;          // del ancho
export const dentro = (centro: number, mitad: number, W: number) => Math.min(Math.max(centro, W * MARGEN + mitad), W * (1 - MARGEN) - mitad);

// Título del vídeo: línea pequeña, palabra enorme en acento, línea pequeña. Sobre el plano de fondo oscurecido.
export const Titulo: React.FC<{ f: number; dur: number; it: Item }> = ({ f, dur, it }) => {
  const { height: H, width: W } = useVideoConfig();
  // G019: se queda hasta su último fotograma. Antes se iba 2 antes (it.sale = 2) y, como acaba en un corte, la imagen de debajo daba un destello sin oscurecer.
  const fuera = f >= dur - (it.sale ?? 0) ? 0 : 1;
  const fs = ajusta(String(it.grande ?? ""), W * 0.9, H * 0.2), peq = (s: unknown) => letraPeq(String(s ?? ""), 0.036, W * 0.8, H);
  return (
    <AbsoluteFill style={{ backgroundColor: "rgba(0,0,0,.45)", justifyContent: "center", alignItems: "center", opacity: fuera }}>
      {it.arriba ? <div style={{ fontFamily: F_TXT, fontSize: peq(it.arriba), letterSpacing: H * 0.006, color: "white", fontWeight: 800, ...contorno(H * 0.003), opacity: f >= 8 ? 1 : 0 }}>{it.arriba}</div> : null}
      <div style={{ fontFamily: F_ANCHA, fontSize: fs, lineHeight: 1.05, fontWeight: 900, color: ACENTO, ...contorno(H * 0.006), transform: "scale(" + pop(f) + ")", whiteSpace: "nowrap" }}>{it.grande}</div>
      {it.abajo ? <div style={{ fontFamily: F_TXT, fontSize: peq(it.abajo), color: "white", fontWeight: 600, ...contorno(H * 0.003), marginTop: H * 0.012, opacity: f >= 16 ? 1 : 0 }}>{it.abajo}</div> : null}
    </AbsoluteFill>
  );
};

// Capítulo: número enorme en acento + título blanco, de golpe; debajo, las casillas del contador (marcador de progreso).
// De serie SIN contador (Lucas, 2026-11-24: fuera el «1/7» y las casillas): solo título y subtítulo. CONTADOR_CAPITULOS = True en ajustes.py lo vuelve a poner.
export const Seccion: React.FC<{ f: number; dur: number; it: Item }> = ({ f, it }) => {
  const { height: H, width: W } = useVideoConfig();
  // it.contador === false: sin número «n/total» ni casillas, solo título y subtítulo (Reino Selva, 2026-11-19: «saca el contador»)
  const sinContador = it.contador === false;
  const de = sinContador ? 0 : Number(it.de ?? 0);
  const fs = ajusta(String(it.titulo ?? ""), W * 0.62, H * 0.075);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(15deg, rgba(0,0,0,.7) 0%, rgba(0,0,0,0) 50%)" }}>
      <div style={{ position: "absolute", left: H * 0.07, bottom: H * 0.07, display: "flex", alignItems: "flex-end", gap: H * 0.03, transform: "scale(" + pop(f) + ")", transformOrigin: "0 100%" }}>
        {sinContador ? null : (
          <div style={{ fontFamily: F_ANCHA, fontWeight: 900, fontSize: H * 0.23, lineHeight: 0.86, color: ACENTO, ...contorno(H * 0.006) }}>
            {it.n}
            {de ? <span style={{ fontSize: H * 0.085, color: "white" }}>/{de}</span> : null}
          </div>
        )}
        <div style={{ paddingBottom: H * 0.004 }}>
          <div style={{ fontFamily: F_ANCHA, fontWeight: 900, fontSize: fs, color: "white", ...contorno(H * 0.004), lineHeight: 1.1, whiteSpace: "nowrap", opacity: f >= 4 ? 1 : 0 }}>{it.titulo}</div>
          <div style={{ fontFamily: F_TXT, fontSize: letraPeq(String(it.sub ?? ""), 0.034, W * 0.62, H), fontWeight: 600, color: "white", ...contorno(H * 0.0025), marginTop: H * 0.006, opacity: f >= 10 ? 1 : 0 }}>{it.sub}</div>
          <div style={{ display: "flex", gap: H * 0.006, marginTop: H * 0.018 }}>
            {Array.from({ length: de }, (_, i) => (
              <div key={i} style={{ width: H * 0.05, height: H * 0.009, background: i < it.n ? ACENTO : "rgba(255,255,255,.4)", opacity: f >= 10 + i ? 1 : 0 }} />
            ))}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Cifra junto a la cara: el plano ya viene reencuadrado con la cara a un tercio (paso3_plan.py) y la cifra va al otro lado.
export const Dato: React.FC<{ f: number; it: Item }> = ({ f, it }) => {
  const { height: H, width: W } = useVideoConfig();
  const fs = ajusta(String(it.grande), W * it.mw, H * 0.22);
  const fp = letraPeq(String(it.peq ?? ""), 0.04, W * it.mw, H);
  const mitad = (Math.max(String(it.grande).length * fs * 0.9, String(it.peq ?? "").length * fp * 0.6) * 1.15) / 2;
  return (
    <div style={{ position: "absolute", left: dentro(W * it.x, mitad, W), top: H * it.y, transform: "translate(-50%, -50%) scale(" + pop(f) + ") rotate(-3deg)", textAlign: "center", whiteSpace: "nowrap" }}>
      <div style={{ fontFamily: F_ANCHA, fontWeight: 900, fontSize: fs, lineHeight: 1, color: ACENTO, ...contorno(H * 0.007) }}>{it.grande}</div>
      <div style={{ fontFamily: F_TXT, fontWeight: 800, fontSize: fp, color: "white", ...contorno(H * 0.003), marginTop: H * 0.012, opacity: f >= 7 ? 1 : 0 }}>{it.peq}</div>
    </div>
  );
};

// Palabra-golpe: entra con pop y sigue creciendo de forma CONTINUA y suave (x1 -> x1,22, con frenada); la escala nunca baja.
// Regla (2026-11-11): nunca a escalones («se zumea a trozos, no es suave»). «|» parte el texto en líneas.
// it.y: altura de la base (0,1 = abajo, de serie); más arriba cuando abajo está lo que se enseña (la rosa, los platos).
export const Golpe: React.FC<{ f: number; dur: number; it: Item }> = ({ f, dur, it }) => {
  const { height: H, width: W } = useVideoConfig();
  const lineas = String(it.txt).split("|");
  const largo = Math.max(...lineas.map((l) => l.length));
  // it.alto: tamaño propio (fracción del alto), p. ej. 0,3 para un texto enorme por detrás de la persona (DETRAS, Nil «24 %»)
  // Grande (it.alto): QUIETO, sin crecer (Nil; banco de pruebas: al crecer ×1,22 «DETRÁS» se salía por los lados) y medido con
  // el ancho real de la letra ancha (~0,92 del cuerpo por mayúscula), para que ocupe como mucho el 90 % del ancho.
  const fs = it.alto ? Math.min(H * it.alto, (W * 0.9) / (largo * 0.98)) : Math.min(H * 0.105, (W * 0.66 - largo * H * 0.006) / (largo * 0.82));
  // it.entrada "sube" (título por detrás de la persona, DETRAS «centro»; Rubén Holgado: sube en 8 f, sin rebote ni escala):
  // "fundido" (Nil: 4 f). De serie, pop.
  const sube = it.entrada === "sube", fundido = it.entrada === "fundido";
  const esc = sube || fundido ? 1 : it.alto ? pop(f) : pop(f) * interpolate(f, [0, dur], [1, 1.22], { extrapolateRight: "clamp", easing: Easing.out(Easing.quad) });
  const dy = sube ? interpolate(f, [0, 8], [fs * 0.55, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) }) : 0;
  const op = sube ? entra(f, 3) : fundido ? entra(f, 4) : 1;
  // it.limpio (documental, GOLPES_LIMPIOS): cifra o término en blanco, pequeño y QUIETO, sin contorno; solo una sombra suave que lo despega de un
  // fondo claro. Entra fundido en 6 f. En la prueba de documental el contorno negro y el contador hacían que pareciera un vlog. Medida: comun.caja_texto.
  if (it.limpio) {
    const p = Math.min(H * (it.alto ?? 0.06), (W * 0.8) / (largo * 0.62));
    return (
      <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: it.x != null ? "flex-start" : "center", paddingBottom: H * (it.y ?? 0.1) }}>
        <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: p, lineHeight: 1.2, color: it.color ?? "white", textAlign: "center", whiteSpace: "nowrap", opacity: entra(f, 6),
          textShadow: `0 0 ${(p * 0.5).toFixed(1)}px rgba(0,0,0,.55), 0 ${(p * 0.03).toFixed(1)}px ${(p * 0.12).toFixed(1)}px rgba(0,0,0,.6)`,
          transform: it.x != null ? "translateX(-50%)" : undefined, marginLeft: it.x != null ? W * it.x : undefined }}>
          {lineas.map((l, i) => <div key={i}>{l}</div>)}
        </div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: it.x != null ? "flex-start" : "center", paddingBottom: H * (it.y ?? 0.1) }}>
      {/* it.x (centro, 0-1): el golpe GRANDE de DETRAS va al lado libre de la persona (Nil: el «24 %» al lado, solo la mano por delante) */}
      <div style={{ fontFamily: F_ANCHA, fontWeight: 900, fontSize: fs, lineHeight: 1.12, color: it.color ?? ACENTO, ...contorno(H * 0.006), textAlign: "center", whiteSpace: "nowrap", opacity: op,
        transform: (it.x != null ? "translateX(-50%) " : "") + (dy ? "translateY(" + dy + "px) " : "") + "scale(" + esc + ")", transformOrigin: "50% 100%", letterSpacing: it.alto ? fs * 0.06 : H * 0.006, marginLeft: it.x != null ? W * it.x : undefined }}>
        {lineas.map((l, i) => (
          <div key={i}>{l}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// Comentario del editor: minúsculas, blanco, entre asteriscos, de golpe.
export const Nota: React.FC<{ it: Item }> = ({ it }) => {
  const { height: H } = useVideoConfig();
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: H * 0.075 }}>
      <div style={{ fontFamily: F_TXT, fontWeight: 600, fontSize: H * 0.046, color: "white", ...contorno(H * 0.003) }}>{it.txt}</div>
    </AbsoluteFill>
  );
};

// Subtítulo: SOLO donde no se entiende (ruido, voz lejana, otro idioma). Una línea, abajo, de golpe.
export const Sub: React.FC<{ it: Item }> = ({ it }) => {
  const { height: H } = useVideoConfig();
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: H * 0.1 }}>
      <div style={{ fontFamily: F_TXT, fontSize: H * 0.05, fontWeight: 800, color: it.color ?? "white", ...contorno(H * 0.0035) }}>{it.txt}</div>
    </AbsoluteFill>
  );
};

// Botón de suscripción: aparece cuando se dice. El texto va en el idioma del vídeo (it.txt).
export const Suscribe: React.FC<{ f: number; it: Item }> = ({ f, it }) => {
  const { height: H } = useVideoConfig();
  return (
    <div style={{ position: "absolute", left: H * 0.07, bottom: H * 0.08, transform: "scale(" + pop(f) + ")", transformOrigin: "0 100%", background: ACENTO, color: "#14160a", fontFamily: F_ANCHA, fontWeight: 900, fontSize: H * 0.046, padding: H * 0.014 + "px " + H * 0.03 + "px", borderRadius: H * 0.012, boxShadow: "0 0.4vh 2vh rgba(0,0,0,.5)" }}>{it.txt ?? "SUSCRÍBETE"}</div>
  );
};

// Clip con transparencia (un .webm hecho con herramientas/quitar_fondo.py) colocado en el cuadro. Empieza con el item.
// x, y, w en píxeles del lienzo (esquina superior izquierda y ancho); desde = segundo del clip en que empieza.
export const Clip: React.FC<{ it: Item; src: string; caja: { w: number; h: number }; x: number; y: number; w: number; desde?: number; vel?: number; espejo?: boolean; estilo?: React.CSSProperties }> = ({ it, src, caja, x, y, w, desde = 0, vel = 1, espejo, estilo }) => {
  const { fps } = useVideoConfig();
  return (
    <Sequence from={it.f0} durationInFrames={it.f1 - it.f0} layout="none">
      <OffthreadVideo transparent muted src={staticFile(src)} startFrom={Math.round(desde * fps)} playbackRate={vel}
        style={{ position: "absolute", left: x, top: y, width: w, height: (w * caja.h) / caja.w, transform: espejo ? "scaleX(-1)" : undefined, ...estilo }} />
    </Sequence>
  );
};

// Botón animado de YouTube (suscríbete, me gusta, campana): recurso de la skill, estudio/public/botones/bNN.webm.
// Cuál usar y cuándo: base/recursos.md → «Botones de YouTube». El clip conserva su sitio dentro del original de
// 1920x1080: ese lienzo se pinta a `esc` del ancho (0,5 = la mitad) con su centro en (x, y); de serie, abajo al centro,
// que es donde va SIEMPRE una petición de suscripción. `arch` = el archivo (bNN o su versión en otro idioma); `vel` = velocidad.
export const Boton: React.FC<{ it: Item }> = ({ it }) => {
  const { height: H, width: W } = useVideoConfig();
  const k = (W * (it.esc ?? 0.34)) / it.caja.ancho_original;      // 0,34 de serie (un tercio del ancho); era 0,5 y quedaba enorme (Lucas, 2026-11-17: «la animación de suscribirse es muy grande, hazla algo más pequeña»)
  return <Clip it={it} src={"botones/" + (it.arch ?? "b" + String(it.n).padStart(2, "0")) + ".webm"} caja={it.caja} w={it.caja.w * k} vel={it.vel ?? 1}
    x={W * (it.x ?? 0.5) + (it.caja.x - it.caja.ancho_original / 2) * k} y={H * (it.y ?? 0.8) + (it.caja.y - it.caja.alto_original / 2) * k} />;
};

// Rótulo anclado al sujeto (animal, persona, objeto): la posición viene del seguimiento de puntos de paso3_plan.py,
// una por frame, en píxeles del lienzo. Flecha en acento hacia el sujeto y nombre al lado contrario.
export const Seguido: React.FC<{ f: number; dur: number; it: Item }> = ({ f, dur, it }) => {
  const { height: H, width: Wd } = useVideoConfig();
  const [x, y] = it.pos[Math.min(f, it.pos.length - 1)];
  const o = entra(f, 4) * sale(f, dur, 5);
  const s = pop(f);
  // el nombre va al lado pedido; si por ese lado no cabe entero, al otro (ningún texto se sale del cuadro)
  const fp = letraPeq(String(it.peq ?? ""), 0.034, Wd * 0.3, H);
  const ancho = Math.max(String(it.grande).length * H * 0.06 * 0.9, String(it.peq ?? "").length * fp * 0.6) * 1.12;
  let izq = it.lado === "izq";
  const sitio = (iz: boolean) => { const t = Math.min(Math.max(x + (iz ? -1 : 1) * H * 0.13, H * 0.3), Wd - H * 0.3); return iz ? t - ancho >= Wd * 0.02 : t + ancho <= Wd * 0.98; };
  if (!sitio(izq) && sitio(!izq)) izq = !izq;
  const dx = (izq ? -1 : 1) * H * 0.13, dy = -H * 0.13;
  const tx0 = Math.min(Math.max(x + dx, H * 0.3), Wd - H * 0.3);
  const tx = izq ? Math.max(tx0, Wd * 0.02 + ancho) : Math.min(tx0, Wd * 0.98 - ancho), ty = Math.max(y + dy, H * 0.086 + fp);
  const ang = (Math.atan2(y - ty, x - tx) * 180) / Math.PI;
  const largo = Math.hypot(x - tx, y - ty) - H * 0.075;
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <div style={{ position: "absolute", left: tx, top: ty, width: Math.max(largo, 0), height: H * 0.008, background: ACENTO, transformOrigin: "0 50%", transform: `rotate(${ang}deg) translateX(${H * 0.02}px)`, borderRadius: H * 0.004, boxShadow: "0 0 1vh rgba(0,0,0,.6)" }}>
        <div style={{ position: "absolute", right: -H * 0.012, top: -H * 0.011, width: 0, height: 0, borderTop: `${H * 0.015}px solid transparent`, borderBottom: `${H * 0.015}px solid transparent`, borderLeft: `${H * 0.026}px solid ${ACENTO}` }} />
      </div>
      <div style={{ position: "absolute", left: tx, top: ty, transform: `translate(${izq ? "-100%" : "0"}, -100%) scale(${s})`, transformOrigin: izq ? "100% 100%" : "0 100%", textAlign: izq ? "right" : "left", whiteSpace: "nowrap" }}>
        <div style={{ fontFamily: F_ANCHA, fontSize: H * 0.06, fontWeight: 900, color: ACENTO, ...contorno(H * 0.004), lineHeight: 1.1 }}>{it.grande}</div>
        <div style={{ fontFamily: F_TXT, fontSize: fp, fontWeight: 800, color: "white", ...contorno(H * 0.0025) }}>{it.peq}</div>
      </div>
    </AbsoluteFill>
  );
};

// Nombre de una persona sobre su cabeza (TRK con {"cabeza": True}): sin flecha y sin caja, como los de Rubén Holgado y Plex. paso3_plan.py da el
// centro del texto en cada fotograma (it.en), ya sin salirse ni tapar una cara. Entra de golpe y se va con el corte. Medida: comun.caja_nombre.
// Con it.dice, lo que esa persona calla («en serio?»): la letra y el blanco de Nota, más grande, y entero desde el primer fotograma, que es el del corte.
export const Nombre: React.FC<{ f: number; it: Item }> = ({ f, it }) => {
  const { height: H, width: W } = useVideoConfig();
  const [x, y] = it.en[Math.min(f, it.en.length - 1)];
  if (it.dice) return (
    <div style={{ position: "absolute", left: x, top: y, transform: "translate(-50%, -50%)", whiteSpace: "nowrap", fontFamily: F_TXT, fontWeight: 600, fontSize: Math.max(H * 0.055, Math.min(H * 0.08, (W * 0.32) / (Math.max(String(it.grande).length, 2) * 0.6))), lineHeight: 1, color: "white", ...contorno(H * 0.004) }}>{it.grande}</div>
  );
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: "translate(-50%, -50%) scale(" + pop(f) + ")", whiteSpace: "nowrap", fontFamily: F_ANCHA, fontWeight: 900, fontSize: letraPeq(String(it.grande), 0.04, W * 0.3, H), lineHeight: 1, color: ACENTO, ...contorno(H * 0.004) }}>{it.grande}</div>
  );
};

// Composición de capas: pinta los items vivos en cada frame. `extra` pinta los tipos propios del vídeo (p. ej. "mapa").
export const CapasBase: React.FC<{ datos: { items: Item[]; marca?: Marca }; extra?: (it: Item, f: number, dur: number, k: string) => React.ReactNode }> = ({ datos, extra }) => {
  const frame = useCurrentFrame();
  usarMarca(datos.marca);      // color y cuentas del creador de ESTE vídeo (personal/<creador>/marca.json)
  usarFuentes(datos.marca); usarContorno(datos.marca); usarTextoMin(datos.marca);    // sus fuentes, si marca.json o MARCA de proyecto.py traen "fuentes" (si no, las de marca.ts)
  // los fondos del estilo motion (lienzo y presentador) van siempre debajo del resto de lo que esté vivo
  // (salvo el presentador de una pantalla partida, "encima": pasa por delante de las piezas mientras se desliza)
  const fondo = (it: Item) => (it.t === "m_lienzo" ? 2 : it.t === "m_base" ? (it.encima ? -1 : 1) : 0);
  const vivos = datos.items.filter((it) => frame >= it.f0 && frame < it.f1).sort((a, b) => fondo(b) - fondo(a));
  return (
    <AbsoluteFill style={{ fontFamily: F_RELLENO }}>
      {vivos.map((it) => {
        const f = frame - it.f0, dur = it.f1 - it.f0, k = `${it.t}${it.f0}-${datos.items.indexOf(it)}`;      // con su puesto en la lista: dos piezas del mismo tipo que entran a la vez compartían clave y una se quedaba pintada al irse (2026-12-24)
        if (it.t === "titulo") return <Titulo key={k} f={f} dur={dur} it={it} />;
        if (it.t === "seccion") return <Seccion key={k} f={f} dur={dur} it={it} />;
        if (it.t === "trk") return it.en ? <Nombre key={k} f={f} it={it} /> : <Seguido key={k} f={f} dur={dur} it={it} />;
        if (it.t === "sub") return <Sub key={k} it={it} />;
        if (it.t === "dato") return <Dato key={k} f={f} it={it} />;
        if (it.t === "golpe") return <Golpe key={k} f={f} dur={dur} it={it} />;
        if (it.t === "nota") return <Nota key={k} it={it} />;
        if (it.t === "suscribe") return <Suscribe key={k} f={f} it={it} />;
        if (it.t === "boton") return <Boton key={k} it={it} />;
        if (TIPOS_MOTION.has(it.t)) return <Sequence key={k} from={it.f0} durationInFrames={dur} layout="none"><PiezaMotion f={f} dur={dur} it={it} /></Sequence>;   // estilo motion (Motion.tsx)
        if (TIPOS_INTRO.has(it.t)) return <PiezaIntro key={k} f={f} dur={dur} it={it} />;
        if (TIPOS_JUEGO.has(it.t)) return <PiezaJuego key={k} f={f} dur={dur} it={it} />;   // juego y destello (Juego.tsx)   // kit de intros (Intro.tsx)
        return extra ? <React.Fragment key={k}>{extra(it, f, dur, k)}</React.Fragment> : null;
      })}
    </AbsoluteFill>
  );
};
