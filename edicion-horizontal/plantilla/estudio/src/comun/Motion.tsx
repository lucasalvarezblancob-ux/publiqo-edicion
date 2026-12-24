import React from "react";
import { AbsoluteFill, Easing, getInputProps, Img, interpolate, OffthreadVideo, staticFile, useVideoConfig } from "remotion";
import { ACENTO } from "./marca";
import { F_ANCHA, F_TXT, useLetra } from "./fuentes";
import { ancho, mayuscula, Pieza3D } from "./motion3d/Pieza3D";

// ESTILO MOTION (estudio): persona a cámara + motion graphics hechos desde cero. Catálogo y números en
// base/refs/estudio/estilos/motion.md (sale de 16 referencias medidas a 1 fotograma, 2026-12-08/09; notas en
// ../NOTAS_motion.md). Solo se usa si plan.py pide MOTION (paso3_plan.py → items "m_*").
//
// Reglas que comparten TODAS las piezas (motion.md § 2), MEDIDAS a 1 fotograma sobre los originales (tiras de
// base/refs/estudio/_analisis/tiras_motion/, 2026-12-09; corrigen a las fichas, que medían a ojo):
// - Entrada de un texto = ≈6 f exponenciales (lo que falta ×0,55 por fotograma): opacidad 0,46 → 1, desenfoque 4–8 px → 0
//   y SUBE ≈10 px. Se VE desde su primer fotograma, con todo el desenfoque y toda la subida (banco, 2026-12-09: con
//   opacidad 0 en el primero, todo iba 1 f tarde y a la mitad). SIN escala y sin rebote: eso, solo iconos y sellos.
// - Salida = 6 f de opacidad lineal con el texto desenfocándose (→ 10 px), sin moverse; o se va con el corte.
// - Cada pieza entra EN su palabra (paso3 la cuelga de la palabra con "en"); listas, 0,4–1,1 s antes (0,2 con los huecos puestos).
// - Los números de fotogramas son a 30 fps (los de refs a 25 fps están convertidos).
// - Un acento (el de la marca) sobre neutro; la letra de la marca. Nada quieto: deriva lenta de cámara virtual.
// Las medidas de las referencias están a 1080p: todo se multiplica por u = alto / 1080.

type Item = Record<string, any>;
const CL = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const E = {
  expo_out: Easing.out(Easing.exp), cub_out: Easing.out(Easing.cubic), quint_out: Easing.out(Easing.poly(5)),
  in: Easing.in(Easing.cubic), in_out: Easing.inOut(Easing.cubic), quad_in_out: Easing.inOut(Easing.quad), lineal: Easing.linear,
  quad_in: Easing.in(Easing.quad),
  // enfoque de un plano que entra por blur cut: lo que queda ×0,68 por fotograma durante 10 f (camposgym, tira 01)
  decae: (t: number) => (1 - Math.pow(0.68, 10 * t)) / (1 - Math.pow(0.68, 10)),
  // asentamiento de la vuelta: ×1,245 → 1 en 76 f, 90 % en 40 f, sin pasarse (camposgym, tira 31; error < 0,001)
  asienta: Easing.bezier(0.16, 0.14, 0, 0.97),
  // enfoque del presentador en la vuelta: lo que queda ×0,75 por fotograma durante 16 f (a +8 f aún quedan 2 px; tira 31)
  decae_lento: (t: number) => (1 - Math.pow(0.75, 16 * t)) / (1 - Math.pow(0.75, 16)),
};
type Ease = keyof typeof E;
const useU = () => { const { width: W, height: H } = useVideoConfig(); return { W, H, u: H / 1080 }; };

// ---------------------------------------------------------------- temas del lienzo (motion.md § 4)
export type Tema = { claro: boolean; fondo: string; fondo2: string; tinta: string; gris: string; panel: string; panelTinta: string; borde: string; sombra: string; rejilla: "lineas" | "puntos" | "no"; grano: number };
const TEMAS: Record<string, Tema> = {
  // camposgym / Adrián Sáenz: oscuro con un brillo del acento y grano
  oscuro: { claro: false, fondo: "#0b0c10", fondo2: "#17191f", tinta: "#F2F2F5", gris: "#8d8e94", panel: "rgba(255,255,255,.07)", panelTinta: "#F2F2F5", borde: "rgba(255,255,255,.16)", sombra: "0 8px 24px rgba(0,0,0,.35)", rejilla: "no", grano: 0.07 },
  // Matt Penny / Aleix Treso / Yeray: lienzo claro con rejilla, tarjetas blancas con sombra suave y sin borde
  claro: { claro: true, fondo: "#FBFAFD", fondo2: "#EEEDF2", tinta: "#0B0A12", gris: "#6c6c72", panel: "#FFFFFF", panelTinta: "#0B0A12", borde: "transparent", sombra: "0 12px 40px rgba(40,30,80,.12)", rejilla: "lineas", grano: 0 },
  // Arnas St: tablero gris cálido con viñeta y grano
  gris: { claro: true, fondo: "#d9d7d3", fondo2: "#afafaa", tinta: "#0c0a08", gris: "#a7a7a7", panel: "#FFFFFF", panelTinta: "#0c0a08", borde: "transparent", sombra: "0 10px 30px rgba(0,0,0,.14)", rejilla: "no", grano: 0.05 },
};
export const tema = (it: Item): Tema => ({ ...TEMAS[it.tema] ?? TEMAS.oscuro, ...(it.tema_extra ?? {}) });

// ---------------------------------------------------------------- entradas y salidas
// valor de una tabla medida [[fotograma, valor], …] (lineal entre puntos): así se copia una curva tal cual
const tabla = (k: number, pts: [number, number][]) => interpolate(k, pts.map((p) => p[0]), pts.map((p) => p[1]), CL);
// decaimiento exponencial: lo que falta se multiplica por r en cada fotograma; llega a 1 exacto en d
const decae = (k: number, d: number, r = 0.55) => (k <= 0 ? 0 : k >= d ? 1 : (1 - Math.pow(r, k)) / (1 - Math.pow(r, d)));
// entrada de texto (motion.md § 2.1): p de 0 a 1 en d fotogramas, exponencial; b0 px de desenfoque a 1080p; sube dy px;
// s0 = escala inicial (1 = sin escala, lo medido).
export const entrada = (f: number, u: number, d = 6, b0 = 8, s0 = 1, dy = 10, r = 0.55) => {
  const D = Math.max(d, 1), p = decae(f, D, r);      // la opacidad va un fotograma por delante: el primero ya se ve (0,46)
  return { o: f < 0 ? 0 : decae(f + 1, D, r), blur: (1 - p) * b0 * u, s: s0 + (1 - s0) * p, y: (1 - p) * dy * u };
};
const ENTRADA1 = { o: 1, blur: 0, s: 1, y: 0 };
// salida (§ 2.3): en los últimos d fotogramas, opacidad lineal y desenfoque 0 → b1 acelerando.
export const salida = (f: number, dur: number, u: number, d = 6, b1 = 10) => {
  const q = interpolate(f, [dur - d, dur], [0, 1], CL);
  return { o: 1 - q, blur: q * q * b1 * u };
};
const estilo = (a: { o: number; blur: number; s: number; y: number }, b?: { o: number; blur: number }, origen = "50% 50%"): React.CSSProperties => ({
  opacity: a.o * (b ? b.o : 1), filter: (a.blur + (b ? b.blur : 0)) > 0.05 ? `blur(${(a.blur + (b ? b.blur : 0)).toFixed(2)}px)` : undefined,
  transform: `translateY(${a.y.toFixed(2)}px) scale(${a.s.toFixed(4)})`, transformOrigin: origen,
});
// vida completa de una pieza: entra en 0 y sale al final. it.ent / it.sal / it.blur / it.s0 / it.dy cambian los números;
// it.sin_entrada (entra con el corte del bloque, ya puesta) e it.sin_salida (se va con el corte) los pone paso3.
const vida = (f: number, dur: number, u: number, it: Item, d = 6, b0 = 8, s0 = 1, dy = 10) =>
  estilo(it.sin_entrada ? ENTRADA1 : entrada(f, u, it.ent ?? d, it.blur ?? b0, it.s0 ?? s0, it.dy ?? dy), it.sin_salida ? undefined : salida(f, dur, u, it.sal ?? 6));
const fuera = (f: number, dur: number, u: number, it: Item, d = 6) => (it.sin_salida ? { o: 1, blur: 0 } : salida(f, dur, u, it.sal ?? d));


// zona de la pieza: [x0, y0, x1, y1] en fracción del cuadro (la da paso3: pantalla entera, el panel de la tarjeta…)
const zonaPx = (it: Item, W: number, H: number) => { const z = it.zona ?? [0, 0, 1, 1]; return { x: z[0] * W, y: z[1] * H, w: (z[2] - z[0]) * W, h: (z[3] - z[1]) * H }; };
const Zona: React.FC<{ it: Item; children: React.ReactNode; style?: React.CSSProperties }> = ({ it, children, style }) => {
  const { W, H } = useU(); const z = zonaPx(it, W, H);
  return <div style={{ position: "absolute", left: z.x, top: z.y, width: z.w, height: z.h, display: "flex", alignItems: "center", justifyContent: "center", ...style }}>{children}</div>;
};
// ¿Se lee el acento como TEXTO sobre este tema? Un acento claro (el lima de serie) sobre lienzo claro no se lee: ahí la
// palabra va en tinta sobre una franja del acento (como un rotulador) y los sobretítulos, en gris. Las refs de lienzo
// claro usan acentos oscuros (rojo AT, morado MP, azul ARN), que sí se leen: con esos, texto en el acento.
const lum = (hex: string) => { const m = /^#?([0-9a-f]{6})$/i.exec(hex); if (!m) return 0.5; const n = parseInt(m[1], 16); const c = [n >> 16, (n >> 8) & 255, n & 255].map((v) => { const x = v / 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
const acentoSeLee = (it: Item, T: Tema) => it.sobre === "presentador" || !T.claro || lum(ACENTO) < 0.45;
const sobretitulo = (it: Item, T: Tema) => (acentoSeLee(it, T) ? ACENTO : T.gris);
// mayúsculas con tilde o Ñ: la tilde sube por encima de la caja de la línea y toca la de arriba si no se le deja sitio
const CON_TILDE = /[ÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÄËÏÖÜÑ]/;
// texto grande «en el acento»: en color si se lee; si no, en tinta sobre una franja del acento
const enAcento = (it: Item, T: Tema): React.CSSProperties => acentoSeLee(it, T) ? { color: ACENTO }
  : { display: "inline-block", color: T.tinta, background: ACENTO, padding: "0.04em 0.16em 0.08em", lineHeight: 1.02, borderRadius: "0.06em", boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone" };
// letra_min (paso3: MOTION_LETRA_MIN → motion_plan.letra_minima): el cuerpo más pequeño que puede llevar un texto SECUNDARIO de la pieza (sobretítulo, pie,
// etiqueta, píldora), en partes del alto y ya limitado a lo que cabe. Nunca encoge: si el texto ya iba más grande, se queda. Sin letra_min, lo de siempre.
const cuerpo = (it: Item, antes: number, H: number) => Math.max(antes, (it.letra_min ?? 0) * H);
// lo mismo, para un texto que puede saltar de línea: si se agranda, sus líneas se reparten (que no quede una palabra suelta)
const chico = (it: Item, antes: number, H: number) => { const c = cuerpo(it, antes, H); return { fontSize: c, ...(c > antes ? { textWrap: "balance" } : {}) } as React.CSSProperties; };
// un sobretítulo que se agranda crece hacia ARRIBA: ocupa el mismo alto que antes y lo de debajo no se mueve. letra_tr: espaciado más corto para que quepa en una línea
const sobre = (it: Item, antes: number, H: number): React.CSSProperties => {
  const c = cuerpo(it, antes, H);
  return { ...chico(it, antes, H), fontFamily: F_TXT, fontWeight: 700, letterSpacing: `${c > antes ? it.letra_tr ?? 0.15 : 0.15}em`, textTransform: "uppercase", ...(c > antes ? { lineHeight: 1, marginTop: 1.22 * antes - c } : {}) };
};
const colorDe = (it: Item, T: Tema) => (it.sobre === "presentador" ? "#FFFFFF" : T.tinta);
const sombraTexto = (it: Item, u: number) => (it.sobre === "presentador" ? `0 ${2 * u}px ${14 * u}px rgba(0,0,0,.55)` : undefined);
const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9ñ%]/g, "");

// ---------------------------------------------------------------- lienzo (fondo de un bloque a pantalla completa)
const Grano: React.FC<{ f: number; nivel: number }> = ({ f, nivel }) => (
  <svg width="100%" height="100%" style={{ position: "absolute", inset: 0, opacity: nivel, mixBlendMode: "overlay" }}>
    <filter id={`g${f % 4}`}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={f % 4} stitchTiles="stitch" /></filter>
    <rect width="100%" height="100%" filter={`url(#g${f % 4})`} />
  </svg>
);
// desenfoque: px a 1080p que le pone el blur cut (PiezaMotion). it.pan = [fotograma, duración, px]: paneo de cámara del
// lienzo (tarjeta de capítulo de Aleix: 994 px en 42 f ease-in-out, con desenfoque de movimiento hasta 6,5 px); sin rejilla,
// lo que se desplaza es el brillo. it.panel = [x0, y0, x1, y1]: tarjeta de la zona gráfica de la pantalla partida (AS, tira 18b).
export const Lienzo: React.FC<{ it: Item; f: number; desenfoque?: number }> = ({ it, f, desenfoque = 0 }) => {
  const { W, H, u } = useU(); const T = tema(it);
  const brillo = T.claro ? "transparent" : `radial-gradient(60% 55% at 50% 42%, ${ACENTO}16 0%, transparent 70%)`;
  const base = T.claro ? `radial-gradient(120% 120% at 50% 45%, ${T.fondo} 55%, ${T.fondo2} 100%)` : `radial-gradient(120% 120% at 50% 40%, ${T.fondo2} 0%, ${T.fondo} 70%)`;
  const paso = 48 * u;
  const rej = T.rejilla === "lineas" ? `linear-gradient(${T.claro ? "#E8E7EA" : "rgba(255,255,255,.05)"} ${u}px, transparent ${u}px), linear-gradient(90deg, ${T.claro ? "#E8E7EA" : "rgba(255,255,255,.05)"} ${u}px, transparent ${u}px)`
    : T.rejilla === "puntos" ? `radial-gradient(${T.claro ? "#d6d5db" : "rgba(255,255,255,.08)"} ${1.4 * u}px, transparent ${1.6 * u}px)` : "none";
  const pan: number[] | undefined = it.pan; let dx = 0, mov = 0;
  if (pan) { const t = Math.min(1, Math.max(0, (f - pan[0]) / pan[1])); dx = -pan[2] * u * E.in_out(t); mov = 6.5 * (t < 0.5 ? 4 * t * t : 4 * (1 - t) * (1 - t)) * (t > 0 && t < 1 ? 1 : 0); }
  const va = it.vacia ? salida(f, it.vacia[0], u, it.vacia[1]) : { o: 1, blur: 0 }, bp = desenfoque * u + va.blur;      // el panel se apaga antes de que el presentador lo pise (paso3: «vacia»)
  const b = desenfoque + mov; const m = 0.05 * H;     // el lienzo sobra 5 % por cada lado: al desenfocarlo no enseña el borde
  return (
    <AbsoluteFill style={{ background: T.fondo }}>
      <div style={{ position: "absolute", left: -m, top: -m, right: -m, bottom: -m, background: base, filter: b > 0.05 ? `blur(${(b * u).toFixed(2)}px)` : undefined }}>
        {rej !== "none" ? <AbsoluteFill style={{ backgroundImage: rej, backgroundSize: `${paso}px ${paso}px`, backgroundPosition: `calc(50% + ${dx.toFixed(1)}px) 50%` }} /> : null}
        <AbsoluteFill style={{ background: brillo, transform: pan ? `translateX(${(pan[2] * u + dx).toFixed(1)}px)` : undefined }} />
      </div>
      {it.panel ? <div style={{ position: "absolute", left: it.panel[0] * W, top: it.panel[1] * H, width: (it.panel[2] - it.panel[0]) * W, height: (it.panel[3] - it.panel[1]) * H, borderRadius: (it.panel_r ?? 0.0167) * H,
        background: T.panel, boxShadow: T.claro ? T.sombra : `inset 0 0 0 ${Math.max(1, u)}px rgba(255,255,255,.55)`, opacity: va.o < 1 ? va.o : undefined, filter: bp > 0.05 * u ? `blur(${bp.toFixed(2)}px)` : undefined }} /> : null}
      {T.grano ? <Grano f={f} nivel={T.grano} /> : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- el presentador (montaje limpio, sin gráficos)
// m_base: el plano del presentador tal como sale del montaje (trabajo/limpio/tNNN.mp4, enlazado en public/<slug>/limpio),
// movido por fotogramas clave. kf = [[f, {x, y, w, h, r, blur, sat, esc, op, gris}, "ease"], …] en fracción del cuadro
// (r en fracción del alto, blur en px a 1080p); "ease" es la curva HASTA ese fotograma clave.
// Lo medido en las tiras (motion.md § 3):
// - La caja es una MÁSCARA: el vídeo no se encoge, se recorta y se desliza para dejar la cara centrada (Aleix M01: el
//   plano sigue a ×1,00 y se desliza 580 px). Solo si la caja es más baja que el plano, el vídeo baja de tamaño lo justo.
// - Sin sombra y sin borde (Aleix); con "filo", 1 px claro (pantalla partida de Adrián).
// - asienta = [fotograma, duración, escala]: vuelta con asentamiento (camposgym S20), ×1,245 → 1 en 76 f con punto fijo
//   en el pelo (50 % / 16 %): "aye".
type Clave = { x: number; y: number; w: number; h: number; r: number; blur: number; sat: number; esc: number; op: number; gris: number };
const CLAVE0: Clave = { x: 0, y: 0, w: 1, h: 1, r: 0, blur: 0, sat: 1, esc: 1, op: 1, gris: 0 };
const enClave = (kf: [number, Partial<Clave>, Ease?][], f: number): Clave => {
  const ks = kf.map(([fr, c, e]) => [fr, { ...CLAVE0, ...c }, e ?? "in_out"] as [number, Clave, Ease]);
  if (!ks.length) return CLAVE0;
  if (f <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) {
    const [f0, a] = ks[i - 1], [f1, b, e] = ks[i];
    if (f <= f1) {
      const p = interpolate(f, [f0, f1], [0, 1], { ...CL, easing: E[e] });
      const r = {} as Clave; (Object.keys(CLAVE0) as (keyof Clave)[]).forEach((k) => { r[k] = a[k] + (b[k] - a[k]) * p; }); return r;
    }
  }
  return ks[ks.length - 1][1];
};
export const Base: React.FC<{ it: Item; f: number }> = ({ it, f }) => {
  const { W, H, u } = useU(); const T = tema(it); const c = enClave(it.kf ?? [], f);
  // a cuadro entero el desenfoque va por un filtro SVG que deja los bordes opacos (con blur() de CSS el borde quedaba medio transparente y se veía debajo el montaje nítido)
  const as: number[] | undefined = it.asienta; const enf: number[] | undefined = it.enfoca;      // enfoca = [fotograma, px]: entra desenfocado tras el corte de otro bloque
  const esc = c.esc * (as && f >= as[0] ? interpolate(f - as[0], [0, as[1]], [as[2], 1], { ...CL, easing: E.asienta }) : 1);
  // el desenfoque va en el mismo plano que la escala: se divide por ella para que en pantalla sean los px pedidos (20, no 25)
  const bl = ((c.blur + (enf && f >= enf[0] && f - enf[0] < 16 ? enf[1] * Math.pow(0.75, f - enf[0]) : 0)) * u) / esc, entero = c.w >= 0.999 && c.h >= 0.999, idf = `mbase${it.f0}`;
  const filtro = [bl > 0.05 ? (entero ? `url(#${idf})` : `blur(${bl.toFixed(2)}px)`) : "", c.sat < 0.999 ? `saturate(${c.sat.toFixed(3)})` : ""].join(" ").trim();
  const cx = it.cx ?? 0.5, cy = it.ay ?? 0.38;                 // la cara en el plano
  if (c.op <= 0.001 || getInputProps().sin_presentador) return null;      // tapado por el gráfico (bloque «pantalla»), o ver.py --lienzo, que solo mide los gráficos: ni se pide el fotograma del vídeo
  const cw = c.w * W, ch = c.h * H; const tarjeta = c.w < 0.999 || c.h < 0.999;
  // tamaño del vídeo: ×1 si la caja es casi tan alta como el plano (tarjeta); si es más baja (partida), baja con el alto de la
  // caja, de forma continua (antes se quedaba a ×1 hasta +14 f y hacía un codo)
  const hmin = Math.min(1, ...((it.kf ?? []) as [number, Partial<Clave>][]).map((k) => k[1].h ?? 1)), svFin = Math.min(1, hmin * 1.08);
  // tarjeta con «acerca» (AT: la cara al 31 % del ancho de la tarjeta): el plano crece hasta ×acerca mientras la máscara se cierra
  const ac: number = it.acerca ?? 1, prog = hmin < 0.999 ? Math.min(1, Math.max(0, (1 - c.h) / (1 - hmin))) : 0;
  const sv = Math.max(c.w, ac > 1 ? 1 + (ac - 1) * prog : hmin < 0.999 ? 1 + (svFin - 1) * prog : 1);
  const izq = Math.min(0, Math.max(cw - sv * W, cw / 2 - cx * sv * W));                       // la cara, centrada a lo ancho
  // …y sube hasta dejar 134 px (a 1080p) de aire sobre la cabeza: la línea del pelo (aye) queda ≈0,036 × alto por debajo de la coronilla
  const t = ac > 1 ? prog : Math.min(1, Math.max(0, (1 - sv) / 0.6)); const a0 = -c.y * H, a1 = ac > 1 ? (0.124 + 0.036 * sv - (it.aye ?? 0.16) * sv) * H : ch * 0.42 - cy * sv * H;
  const arr = Math.min(0, Math.max(ch - sv * H, a0 + (a1 - a0) * t));                         // a ×1 no se mueve en vertical
  return (
    <AbsoluteFill>
      {bl > 0.05 && entero ? <svg width="0" height="0" style={{ position: "absolute" }}><filter id={idf} x="0" y="0" width="100%" height="100%" colorInterpolationFilters="sRGB"><feGaussianBlur stdDeviation={bl.toFixed(2)} edgeMode="duplicate" /><feComponentTransfer><feFuncA type="discrete" tableValues="1 1" /></feComponentTransfer></filter></svg> : null}
      <div style={{ position: "absolute", left: c.x * W, top: c.y * H, width: cw, height: ch, borderRadius: c.r * H, overflow: "hidden", opacity: c.op,
        boxShadow: tarjeta && it.sombra ? T.sombra : undefined }}>
        <div style={{ position: "absolute", left: izq, top: arr, width: sv * W, height: sv * H, transform: esc !== 1 ? `scale(${esc.toFixed(4)})` : undefined, transformOrigin: `${cx * 100}% ${(it.aye ?? 0.16) * 100}%`, filter: filtro || undefined }}>
          <OffthreadVideo src={staticFile(it.src)} startFrom={it.desde ?? 0} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        </div>
        {c.gris > 0.001 ? <AbsoluteFill style={{ background: T.fondo, opacity: c.gris }} /> : null}
        {tarjeta && it.filo ? <AbsoluteFill style={{ borderRadius: c.r * H, boxShadow: `inset 0 0 0 ${Math.max(1, u)}px rgba(255,255,255,.55)` }} /> : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 4. texto palabra a palabra con blur-in
// ws = [[f, "palabra"], …] (fotograma en que se DICE cada palabra, relativo a f0; lo calcula paso3 de la alineación;
// "|" = salto de línea). Medido en Aleix M04 (tira 04):
// - cada palabra entra 3 f ANTES de sonar ("adelanto") y ya OPACA: sin fundido; desenfoque 6 → 2,5 → 1,2 → 0 px, escala
//   1,05 → 1 y ≈15 px desde fuera (del lado del margen), en 3 f. Las anteriores no se mueven.
// - bloque alineado al margen, junto a la cabeza (lado contrario a la cara), no centrado abajo; la palabra clave va en
//   SU línea, en la letra de títulos y en el acento: 8,9 % del alto (×1,87 en mayúsculas condensadas; ×2,2 en minúsculas).
// - sale con el corte; si no hay corte, blur-fade de 5 f subiendo 19 px (10 · 17 · 19).
// - "resalte": "marcador": la franja barre la palabra y el texto pasa a oscuro SOLO donde ya hay franja (dos copias recortadas).
// "centro": true (o "x") → una línea centrada, todas del mismo tamaño y la clave solo en color (como un subtítulo).
const PAL_BLUR: [number, number][] = [[0, 6], [1, 2.5], [2, 1.2], [3, 0]], PAL_ESC: [number, number][] = [[0, 1.05], [1, 1.03], [2, 1.01], [3, 1]], PAL_DX: [number, number][] = [[0, 15], [1, 7], [2, 3], [3, 0]];
export const Palabras: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it);
  const clave = new Set((it.clave ?? []).map(norm)); const centro = !!it.centro || it.x !== undefined;
  const izq = (it.lado ?? "izq") === "izq"; const dir = centro ? 0 : izq ? -1 : 1; const ad = it.adelanto ?? 3;
  const q = it.sin_salida ? 0 : interpolate(f, [dur - 5, dur], [0, 1], CL);
  const so = it.sin_salida ? 1 : tabla(f - (dur - 5), [[0, 1], [1, 0.55], [2, 0.27], [3, 0.14], [4, 0.05], [5, 0.02]]);
  const sube = it.sin_salida ? 0 : tabla(f - (dur - 5), [[0, 0], [1, 10], [2, 17], [3, 19], [5, 19]]) * u;
  const tam = (it.tam ?? (centro ? 0.048 : 0.053)) * H; const grande = tam * (typeof it.grande === "number" ? it.grande : it.mayus === false ? 2.2 : 1.87);
  // líneas: en el bloque lateral, las palabras clave seguidas forman su propia línea grande
  type Pal = [number, string]; const lineas: { big: boolean; ws: Pal[] }[] = []; let l: Pal[] = [];
  const cierra = (big = false) => { if (l.length) lineas.push({ big, ws: l }); l = []; };
  let enClaveAhora = false;
  (it.ws as Pal[]).forEach(([fr, w]) => {
    if (w === "|") { cierra(enClaveAhora); enClaveAhora = false; return; }
    const k = !centro && it.grande !== false && clave.has(norm(w));
    if (k !== enClaveAhora) { cierra(enClaveAhora); enClaveAhora = k; }
    l.push([fr, w]);
  }); cierra(enClaveAhora);
  const pos: React.CSSProperties = centro
    ? { left: W * (it.x ?? 0.5), top: H * (it.y ?? 0.8), transform: `translate(-50%, calc(-50% - ${sube.toFixed(1)}px))`, width: W * (it.ancho ?? 0.8), textAlign: it.alinea ?? "center" }
    : { [izq ? "left" : "right"]: W * (it.margen ?? 0.059), top: H * (it.y ?? 0.37), transform: `translateY(calc(-50% - ${sube.toFixed(1)}px))`, width: W * (it.ancho ?? 0.36), textAlign: izq ? "left" : "right" };
  return (
    <AbsoluteFill style={{ opacity: so, filter: q > 0.01 ? `blur(${((5 + 5 * q) * u).toFixed(2)}px)` : undefined }}>
      <div style={{ position: "absolute", ...pos, color: colorDe(it, T), textShadow: sombraTexto(it, u) }}>
        {lineas.map((ln, i) => (
          <div key={i} style={ln.big ? { fontFamily: F_ANCHA, fontWeight: 800, fontSize: grande, lineHeight: 0.98, letterSpacing: "0.01em", textTransform: it.mayus === false ? undefined : "uppercase", margin: `${tam * 0.12 + (i > 0 && CON_TILDE.test(((t_) => (it.mayus === false ? t_ : t_.toUpperCase()))(ln.ws.map((x) => x[1]).join(" "))) ? grande * 0.1 : 0)}px 0 ${tam * 0.16}px` }
            : { fontFamily: it.familia === "titulos" ? F_ANCHA : F_TXT, fontWeight: it.peso ?? 800, fontSize: tam, lineHeight: 1.02, letterSpacing: `${it.tracking ?? -0.015}em` }}>
            {ln.ws.map(([fr, w], j) => {
              const k = f - (fr - ad); const esClave = clave.has(norm(w));
              const conMarca = esClave && it.resalte === "marcador"; const marca = conMarca ? interpolate(k, [0, 12.6], [0, 1], { ...CL, easing: E.cub_out }) : 0;
              const b = tabla(k, PAL_BLUR) * u;
              return (
                <span key={j} style={{ display: "inline-block", marginRight: j < ln.ws.length - 1 ? "0.26em" : 0, position: "relative", opacity: k < 0 ? 0 : 1, filter: b > 0.05 ? `blur(${b.toFixed(2)}px)` : undefined,
                  transform: `translate(${(dir * tabla(k, PAL_DX) * u).toFixed(1)}px, ${(tabla(k, [[0, 3], [2, 0]]) * u).toFixed(1)}px) scale(${tabla(k, PAL_ESC).toFixed(3)})`, transformOrigin: izq ? "0 60%" : "100% 60%" }}>
                  {marca ? <span style={{ position: "absolute", left: "-0.08em", right: "-0.08em", top: "0.1em", bottom: "0.02em", background: ACENTO, transform: `scaleX(${marca})`, transformOrigin: "0 50%", zIndex: -1, borderRadius: 1.5 * u }} /> : null}
                  {conMarca ? <>
                    <span style={{ position: "relative", clipPath: `inset(-0.3em -0.3em -0.3em ${(marca * 100).toFixed(1)}%)` }}>{w}</span>
                    <span style={{ position: "absolute", left: 0, top: 0, color: "#0b0c10", textShadow: "none", clipPath: `inset(-0.3em ${(100 - marca * 100).toFixed(1)}% -0.3em -0.3em)` }}>{w}</span>
                  </> : <span style={{ position: "relative", ...(esClave ? enAcento(it, T) : {}) }}>{w}</span>}
                </span>
              );
            })}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 8. rótulo de palabra clave junto a la cabeza
// Dos niveles (Aleix A02, tira 08): «arriba» = el principio de la frase, pequeño; «texto» = la palabra clave, ×2,1.
// - nivel 1: ≈6 f exponenciales, desenfoque 4 → 0, sube 10 px, SIN escala.
// - nivel 2: entra EN SU PALABRA ("texto_en"; en el ejemplo, 47 f después), no con un retardo fijo. Curvas copiadas en
//   tabla: opacidad 0,15 · 0,71 · 0,93 · 1; desenfoque 10 · 8 · 4 · 2 · 1 · 0; sube 9 · 5 · 3 · 1 · 1 · 0 (el desenfoque y la
//   subida duran más que el fundido). Con caja, la caja crece entonces, en 4 f.
// - hueco entre niveles: 0,23 del cuerpo grande (y 0,1 más si la clave lleva tilde o Ñ: la tilde no toca la línea de arriba).
// - salida: 6 f de opacidad lineal; solo se desenfoca el texto.
// - tamaños: 4,4 % y 9,3 % del alto (Inter); con la letra condensada de títulos, 10,5 % de serie.
// caja: "ninguna" | "oscura" | "clara" (la de Aleix: blanca, radio 20, sombra larga) | "vidrio".
export const Rotulo: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it);
  const izq = (it.lado ?? "der") === "izq"; const grande = (it.tam ?? 0.105) * H; const t2 = it.arriba ? (it.texto_en ?? 0) : 0;
  const caja = it.caja === "vidrio" && T.claro && it.sobre !== "presentador" ? "oscura" : (it.caja ?? "ninguna");      // el vidrio es para ir sobre el presentador
  const fondo = caja === "oscura" ? "rgba(12,12,16,.82)" : caja === "clara" ? "#FFFFFF" : caja === "vidrio" ? "rgba(255,255,255,.12)" : "transparent";
  const tinta = caja === "clara" ? "#0C0C0C" : caja === "ninguna" ? colorDe(it, T) : "#FFFFFF";
  const s = fuera(f, dur, u, it); const a1 = it.sin_entrada ? ENTRADA1 : entrada(f, u, 6, 4, 1, 10); const k2 = f - t2;
  const a2 = { o: k2 < 0 ? 0 : tabla(k2, [[0, 0.15], [1, 0.71], [2, 0.93], [3, 1]]), blur: tabla(k2, [[0, 10], [1, 8], [2, 4], [3, 2], [4, 1], [5, 0]]) * u, s: 1, y: tabla(k2, [[0, 9], [1, 5], [2, 3], [3, 1], [4, 1], [5, 0]]) * u };
  const txt = (a: typeof a1): React.CSSProperties => ({ opacity: a.o, filter: a.blur + s.blur > 0.05 ? `blur(${(a.blur + s.blur).toFixed(2)}px)` : undefined, transform: `translateY(${a.y.toFixed(2)}px)` });
  const texto = String(it.texto ?? "").replace(/\|/g, "\n"); const lineas2 = texto.split("\n").length;
  const hueco = it.arriba ? grande * (0.23 + (CON_TILDE.test(texto.split("\n")[0]) ? 0.1 : 0)) : 0;
  // con caja, el nivel 2 no ocupa sitio hasta su palabra y la caja crece 4 f (sin caja, su sitio está reservado desde el principio)
  const crece = caja !== "ninguna" && it.arriba ? tabla(k2, [[0, 0.3], [1, 0.62], [2, 0.84], [3, 0.95], [4, 1]]) : 1; const alto2 = hueco + lineas2 * grande * 0.98;
  return (
    <div style={{ position: "absolute", top: H * (it.y ?? 0.42), [izq ? "left" : "right"]: W * (it.margen ?? 0.0625), transform: "translateY(-50%)", maxWidth: W * (it.ancho ?? 0.42) } as React.CSSProperties}>
      <div style={{ opacity: s.o * (caja === "ninguna" ? 1 : a1.o), textAlign: izq ? "left" : "right",
        background: fondo, borderRadius: caja === "ninguna" ? 0 : 20 * u, padding: caja === "ninguna" ? 0 : `${28 * u}px ${33 * u}px`,
        border: caja === "vidrio" ? `${u}px solid rgba(255,255,255,.2)` : undefined, boxShadow: caja === "ninguna" ? undefined : `0 ${16 * u}px ${60 * u}px rgba(0,0,0,.14)` }}>
        {it.arriba ? <div style={{ ...txt(a1), fontFamily: F_TXT, fontWeight: it.peso ?? 700, ...chico(it, grande * 0.47, H), lineHeight: 1.1, letterSpacing: "-0.01em", color: tinta, textShadow: caja === "ninguna" ? sombraTexto(it, u) : undefined }}>{it.arriba}</div> : null}
        {f >= t2 || caja === "ninguna" ? <div style={{ height: crece < 1 ? alto2 * crece : undefined, overflow: crece < 1 ? "hidden" : undefined, paddingTop: hueco, boxSizing: "border-box" }}><div style={{ ...txt(it.arriba ? a2 : a1), fontFamily: F_ANCHA, fontWeight: 800, fontSize: grande, lineHeight: 0.98, letterSpacing: "0.01em", color: tinta, textShadow: caja === "ninguna" ? sombraTexto(it, u) : undefined, whiteSpace: "pre-line" }}><span style={it.acento === false ? undefined : (caja === "ninguna" ? enAcento(it, T) : { color: caja === "clara" && lum(ACENTO) >= 0.45 ? tinta : ACENTO })}>{texto}</span></div></div> : null}
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- «no»: lo que se quita (lista e iconos)
// signo: "no" (en la pieza, o por fila o icono): ✕ en vez de ✓, y lo quitado se apaga al 58 %. El acento, solo para lo que sí. La ✕ va en la tinta
// del tema, sin rojo (en su gris se perdía a tamaño de móvil): Nate Gentile 38:04 (✓ en su acento, ✕ gris y el nombre atenuado) y camposgym 4:49,9
// (la ✕, 7 f después del icono, en dos trazos encadenados, y el disco se apaga en ≈7 f); en rojo, Matt Penny 0:19,7 y 3:37 y Aleix Treso 7:14,6.
// Cada trazo, 3 f (CG 2, MP 5). Sin signo, el ✓ de siempre.
const NO_OP = 0.58;
const esNo = (signo: any, i: number) => (Array.isArray(signo) ? signo[i] : signo) === "no";
const Aspa: React.FC<{ k: number; color: string; grosor: number }> = ({ k, color, grosor }) => (      // en un viewBox de 24
  <>{["M7.8 7.8l8.4 8.4", "M16.2 7.8l-8.4 8.4"].map((d, j) => {
    const p = interpolate(k - 3 * j, [0, 3], [0, 1], CL);
    return p > 0 ? <path key={j} d={d} fill="none" stroke={color} strokeWidth={grosor} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} /> : null;
  })}</>
);

// ---------------------------------------------------------------- 11. lista que se construye fila a fila
// filas = ["texto", …]; en = [f, …] (cuándo entra cada fila; paso3 las cuelga de su palabra, 0,9 s antes: en la
// referencia van 0,4–1,1 s por delante). Medido en Adrián M25 (tira 11), copiado en tabla:
// - la fila es una CÁPSULA (12,4 % del alto, separación 0,21 de su alto) con la casilla a la izquierda (54 % del alto) y
//   el texto, que se teclea (≈1 letra por fotograma) cuando la cápsula ya llega;
// - cada fila SUBE desde abajo 0,75 de su alto con fundido y desenfoque ≈25 → 0, todo con la misma curva (50 % en 6 f,
//   90 % en 14 f, quieta a los ≈26 f), sin escala; TODAS recorren lo mismo (en las filas 2+, el 81 % lo pone el bloque);
// - las anteriores NO se atenúan: el bloque entero sube medio paso para seguir centrado (≈37 f);
// - la casilla se marca después, ≈12 f tras entrar la fila.
// atenuar: 0,4 → las ya dichas bajan a esa opacidad (otras refs); numeros: 1., 2., 3.
// huecos (paso3: MOTION_LISTA_HUECOS; Matt Penny 0:36, Adrián 2:11, Nate Gentile 34:43): todas las filas están en su sitio desde el primer
// fotograma, vacías (contorno, casilla o número y una barra donde irá el texto, en el gris del tema). Cada una se llena en su palabra (0,2 s
// antes) y NADA se mueve: ni sube, ni el bloque se recentra. Sin huecos, lo de arriba.
// logos = [[{img, en, fondo, ocupa}, …] por fila]: dentro de su fila, a la derecha, cada uno en su palabra (nacen como los de «iconos»).
// signo "no": la ✕ cae cuando caería el ✓; la fila se apaga después, cuando ya está escrita y han llegado sus logos (que siguen a todo color).
const FILA_SUBE: [number, number][] = [[0, 1], [1.2, 0.94], [3.6, 0.79], [4.8, 0.64], [6, 0.49], [7.2, 0.39], [8.4, 0.31], [9.6, 0.25], [12, 0.17], [14.4, 0.11], [16.8, 0.07], [20.4, 0.03], [26.4, 0]];
const FILA_OP: [number, number][] = [[0, 0], [1.2, 0.05], [2.4, 0.13], [3.6, 0.29], [4.8, 0.47], [6, 0.6], [7.2, 0.69], [9.6, 0.8], [12, 0.88], [14.4, 0.92], [16.8, 0.95], [22.8, 1]];
const FILA_BLUR: [number, number][] = [[0, 25], [3.6, 25], [4.8, 20], [6, 16], [7.2, 13], [8.4, 11], [9.6, 9], [12, 6.5], [14.4, 5], [16.8, 4], [20.4, 2], [26.4, 0]];
const BLOQUE_SUBE: [number, number][] = [[0, 0], [3.6, 0.05], [6, 0.15], [7.2, 0.25], [8.4, 0.38], [9.6, 0.49], [12, 0.65], [14.4, 0.75], [18, 0.85], [21.6, 0.91], [30, 0.975], [37.2, 1]];
export const Lista: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it);
  const filas: string[] = it.filas ?? []; const en: number[] = it.en ?? filas.map((_, i) => i * 30);
  // forma: "capsula" (la de la referencia: fila en cápsula con su casilla y el texto tecleado; de serie sobre el lienzo) | "texto" (de serie sobre el presentador)
  const capsula = (it.forma ?? (it.sobre === "presentador" ? "texto" : "capsula")) === "capsula"; const check = it.signo ? true : it.check ?? (capsula && !it.numeros);
  const tam = (it.tam ?? (it.sobre === "presentador" ? 0.052 : capsula ? 0.063 : 0.07)) * H; const s = fuera(f, dur, u, it);
  const activa = en.filter((x) => f >= x).length - 1; const alto = capsula ? tam * 1.97 : tam * 1.1, hueco = capsula ? alto * 0.21 : tam * 0.38, paso = alto + hueco;
  const huecos = !!it.huecos, gris = it.sobre === "presentador" ? "#D6D6DA" : T.claro ? TEMAS.claro.gris : T.gris;      // el gris del tema «gris» no se despega de su lienzo
  const baja = huecos ? 0 : filas.reduce((a, _, i) => a + (i ? (paso / 2) * (1 - tabla(f - en[i], BLOQUE_SUBE)) : 0), 0);     // filas que aún no han entrado: el bloque, centrado en las que hay
  const tintaFila = capsula ? (T.claro ? T.panelTinta : "#FDFBF7") : colorDe(it, T);
  return (
    <Zona it={it}>
      <div style={{ opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined, width: "fit-content", maxWidth: capsula ? "96%" : "88%", transform: `translateY(${baja.toFixed(1)}px)` }}>
        {it.titulo ? <div style={{ ...vida(f, dur, u, { ...it, sin_salida: true }, 6, 8, 1, huecos ? 0 : 10), ...sobre(it, tam * 0.5, H), color: sobretitulo(it, T), marginBottom: tam * 0.5 }}>{it.titulo}</div> : null}
        {filas.map((txt, i) => {
          // todas las filas recorren lo mismo (0,75 de su alto); en las filas 2+ parte de ese recorrido lo pone el bloque al recentrarse
          const k = f - en[i]; const ll = huecos ? decae(k + 1, 8) : 1;      // ll: 0 = hueco, 1 = llena
          const o = tabla(k, FILA_OP), b = k >= 0 ? tabla(k, FILA_BLUR) * u * (alto / (0.124 * H)) : 0;
          const dy = tabla(k, FILA_SUBE) * 0.75 * alto - (i ? (paso / 2) * (1 - tabla(k, BLOQUE_SUBE)) : 0);
          const apaga = it.atenuar ? interpolate(f - (en[i + 1] ?? 1e9), [0, 6], [1, it.atenuar === true ? 0.4 : it.atenuar], CL) : 1;
          const chk = interpolate(k - 12, [0, 5], [0, 1], { ...CL, easing: E.cub_out }); const cr = interpolate(k - 9, [0, 4], [0, 1], { ...CL, easing: E.cub_out });
          const n = capsula && it.tecleado !== false ? Math.max(0, Math.min(txt.length, Math.floor((huecos ? k + 1 : k - 5) * (25 / 30)))) : k >= 0 || !huecos ? txt.length : 0;     // ≈1 letra por fotograma, con la caja ya llegando (con hueco, ya está)
          const no = esNo(it.signo, i), dicha = Math.max(20, capsula && it.tecleado !== false ? txt.length * 1.2 + 6 : 0, ...((it.logos?.[i] ?? []) as Item[]).map((lg) => lg.en - en[i] + 12));      // dicha: fotogramas hasta que la fila está entera
          const op = no ? Math.min(1, interpolate(k - dicha, [0, 7], [1, NO_OP], CL) / apaga) : 1;      // con «atenuar» manda el más bajo de los dos: no se multiplican
          const llena: React.CSSProperties = { background: T.claro ? T.panel : "linear-gradient(180deg, #47474C 0%, #343438 50%, #232327 100%)", boxShadow: T.claro ? T.sombra : `inset 0 ${Math.max(1, u)}px 0 rgba(255,255,255,.14)` };
          const vacia: React.CSSProperties = { position: "relative", isolation: "isolate", background: T.claro ? "rgba(0,0,0,.035)" : "rgba(255,255,255,.045)", boxShadow: `inset 0 0 0 ${Math.max(1, 1.5 * u)}px ${gris}66` };
          return (
            <div key={i} style={{ display: "flex", alignItems: "center", gap: capsula ? alto * 0.21 : tam * 0.45, height: alto, marginBottom: i < filas.length - 1 ? hueco : 0,
              ...(huecos ? ((v) => ({ ...v, opacity: Number(v.opacity) * apaga }))(vida(f, dur, u, { ...it, sin_salida: true }, 6, 8, 1, 0))
                : { opacity: o * apaga, filter: b > 0.05 ? `blur(${b.toFixed(2)}px)` : undefined, transform: `translateY(${dy.toFixed(1)}px)` }),
              ...(capsula ? { boxSizing: "border-box" as const, padding: `0 ${alto * 0.4}px 0 ${alto * 0.27}px`, borderRadius: alto / 2, ...(huecos ? vacia : no ? { position: "relative", isolation: "isolate" } : llena) } : {}) }}>
              {(huecos || no) && capsula ? <div style={{ position: "absolute", inset: 0, zIndex: -1, borderRadius: alto / 2, ...llena, opacity: ll * op }} /> : null}
              {no ? (
                <svg width={capsula ? alto * 0.54 : tam * 0.9} height={capsula ? alto * 0.54 : tam * 0.9} viewBox="0 0 24 24" style={{ flex: "none" }}>
                  {capsula ? <circle cx="12" cy="12" r="11" fill="none" stroke={gris} strokeWidth="1.8" /> : <rect x="1.5" y="1.5" width="21" height="21" rx="6" fill="none" stroke={gris} strokeWidth="2" />}
                  <Aspa k={k - 12} color={tintaFila} grosor={2.6} />
                </svg>
              ) : check && capsula ? (
                <svg width={alto * 0.54} height={alto * 0.54} viewBox="0 0 24 24" style={{ flex: "none" }}>
                  {huecos ? <circle cx="12" cy="12" r="11" fill="none" stroke={gris} strokeWidth="1.8" /> : <circle cx="12" cy="12" r="2.6" fill={T.claro ? "rgba(0,0,0,.25)" : "rgba(0,0,0,.5)"} />}
                  <circle cx="12" cy="12" r={12 * cr} fill={ACENTO} />
                  <path d="M6.8 12.6l3.5 3.5 7-7.6" fill="none" stroke="#0b0c10" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - chk} />
                </svg>
              ) : check ? (
                <svg width={tam * 0.9} height={tam * 0.9} viewBox="0 0 24 24" style={{ flex: "none" }}>
                  <rect x="1.5" y="1.5" width="21" height="21" rx="6" fill={i <= activa ? ACENTO : "none"} stroke={i <= activa ? ACENTO : huecos ? gris : T.gris} strokeWidth="2" />
                  <path d="M6.5 12.5l3.6 3.6 7.4-8" fill="none" stroke="#0b0c10" strokeWidth="2.8" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - chk} />
                </svg>
              ) : it.numeros ? (
                <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: tam * 0.9, color: huecos && k < 0 ? gris : acentoSeLee(it, T) || (capsula && !T.claro) ? ACENTO : T.tinta, minWidth: tam * 1.1 }}>{i + 1}.</div>
              ) : (
                <div style={{ width: tam * 0.22, height: tam * 0.22, borderRadius: "50%", background: huecos && k < 0 ? gris : ACENTO, flex: "none" }} />
              )}
              <div style={{ fontFamily: F_TXT, fontWeight: it.peso ?? (capsula ? 700 : 800), fontSize: tam, lineHeight: 1.1, letterSpacing: "-0.01em", color: tintaFila, textShadow: capsula ? undefined : sombraTexto(it, u), whiteSpace: "nowrap", position: huecos ? "relative" : undefined, opacity: no ? op : undefined }}>
                {huecos && (k < 0 || (ll < 1 && n < txt.length)) ? <span style={{ position: "absolute", left: 0, top: "50%", width: "72%", height: tam * 0.2, marginTop: -tam * 0.1, borderRadius: tam, background: gris, opacity: 0.4 * (1 - ll) }} /> : null}
                {huecos ? <span style={{ opacity: ll }}>{txt.slice(0, n)}</span> : txt.slice(0, n)}<span style={{ opacity: 0 }}>{txt.slice(n)}</span>
              </div>
              {it.logos?.[i]?.length ? <div style={{ display: "flex", gap: alto * 0.12, marginLeft: "auto" }}>{(it.logos[i] as Item[]).map((lg, j) => (
                <div key={j} style={{ width: alto * 0.68, height: alto * 0.68, borderRadius: "50%", overflow: "hidden", display: "flex", alignItems: "center", justifyContent: "center", background: lg.fondo, transform: `scale(${tabla(f - lg.en, ICONO_ESC).toFixed(4)})` }}>
                  <Img src={staticFile(lg.img)} style={{ width: `${(lg.ocupa ?? it.ocupa ?? 1) * 100}%`, height: `${(lg.ocupa ?? it.ocupa ?? 1) * 100}%`, objectFit: "contain" }} />
                </div>))}</div> : null}
            </div>
          );
        })}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 15. cifra que cuenta
// Medido en Aleix A05 (tira 15): desde → hasta en 24 f, ease-out expo (Math.round de la curva da los 25 valores del
// original: el 60 % en 4 f, el 91 % en 9 f); a la vez aparece en ≈6 f (desenfoque 8 → 0, sube 18 px, sin escala); la
// unidad («etiqueta») llega 9 f DESPUÉS de acabar la cuenta, con su blur-in de 5 f, a ≈0,32 del cuerpo por debajo. Dígitos de ≈21 % del alto.
// prefijo, sufijo, dec, etiqueta (debajo), arriba, tam, dur_f. Idioma del vídeo para la coma decimal y los miles.
// cuenta_en (paso3: MOTION_CIFRA = "llega"): hasta ese fotograma espera en «desde»; así el último dígito sale en su palabra (motion_plan.py → cuenta_cifra).
export const Cifra: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it); const d = it.dur_f ?? 24, dec = it.dec ?? 0, k = f - (it.cuenta_en ?? 0);
  // la curva acaba en 1 − 2⁻¹⁰, no en 1: sin el último paso, 1.000 se quedaba para siempre en 999 y 99,9 en 99,8 (toda cifra de más de 512 pasos)
  const v0 = k >= d + 0.8 ? it.hasta ?? 0 : interpolate(k, [0.8, d + 0.8], [it.desde ?? 0, it.hasta ?? 0], { ...CL, easing: E.expo_out });
  const v = dec ? v0 : Math.round(v0);
  const loc = it.idioma === "en" ? "en-US" : "es-ES";
  const txt = (it.prefijo ?? "") + v.toLocaleString(loc, { minimumFractionDigits: dec, maximumFractionDigits: dec, useGrouping: (it.hasta ?? 0) >= 10000 }) + (it.sufijo ?? "");
  const tam = (it.tam ?? 0.24) * H; const s = fuera(f, dur, u, it);
  return (
    <Zona it={it} style={{ flexDirection: "column" }}>
      <div style={{ opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined, textAlign: "center" }}>
        {it.arriba ? <div style={{ ...vida(f, dur, u, { ...it, sin_salida: true }, 6, 8, 1, 10), ...sobre(it, tam * 0.14, H), paddingLeft: sobre(it, tam * 0.14, H).letterSpacing, color: sobretitulo(it, T), marginBottom: tam * 0.04 }}>{it.arriba}</div> : null}
        <div style={{ ...vida(f, dur, u, { ...it, sin_salida: true }, 6, 8, 1, 18), fontFamily: F_ANCHA, fontWeight: 800, fontSize: tam, lineHeight: 1, letterSpacing: "-0.02em", paddingRight: "0.02em", color: colorDe(it, T), fontVariantNumeric: "tabular-nums", textShadow: sombraTexto(it, u) }}><span style={it.color === "tinta" ? undefined : enAcento(it, T)}>{txt}</span></div>
        {it.etiqueta ? <div style={{ ...estilo(entrada(f - (it.etiqueta_en ?? d + 9), u, 5, 8, 1, 9)), fontFamily: F_TXT, fontWeight: 700, ...chico(it, tam * 0.22, H), color: colorDe(it, T), marginTop: tam * 0.32, textShadow: sombraTexto(it, u) }}>{it.etiqueta}</div> : null}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 3 + 2 + 7 + 16. captura en panel con cámara virtual
// img (public/), iw/ih (tamaño de la imagen; los pone paso3), alto (fracción del cuadro, 0,6–0,98), marco: "panel" |
// "navegador" (barra con tres puntos) | "movil". Medido en Aleix A18 + A19 (tira 03):
// - la captura entra con un FUNDIDO LINEAL de 10 f, sin escala ni desenfoque; panel de radio 24 px, sin borde;
// - cámara: deriva lenta (deriva %/s, 0,45 de serie) y zooms = [[f, [x0, y0, x1, y1]]] a la zona que se nombra (fracción
//   de la imagen) en 28 f ease-in-out cúbico (×1 → ×1,79 en el ejemplo), con un único punto fijo; [f, null] vuelve al
//   plano entero. "aire" < 1 deja margen alrededor de la zona (de serie, la zona llena el panel).
// marcas = [[f, [x0, y0, x1, y1], "marcador" | "recuadro" | "foco" | "flecha"]] encima de la imagen (se mueven con ella).
type Marca = [number, [number, number, number, number], string];
export const Captura: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it); const z = zonaPx(it, W, H);
  const iw = it.iw ?? 1920, ih = it.ih ?? 1080; const barra = it.marco === "navegador" ? 0.045 * H : 0;
  // el panel mide lo que la imagen (a su proporción) más la barra: así las zonas y marcas, que van en fracción de la
  // imagen, caen en su sitio (antes la imagen se recortaba por abajo y el marcador quedaba un 6 % alto)
  let ph = Math.min((it.alto ?? 0.8) * z.h, z.h * 0.98), pw = (ph - barra) * (iw / ih);
  if (pw > z.w * 0.94) { pw = z.w * 0.94; ph = pw * (ih / iw) + barra; }
  // cámara: escala y centro de mira (en fracción de la imagen) por tramos entre zooms
  const zs: [number, number[] | null][] = [[0, null], ...((it.zooms ?? []) as [number, number[] | null][])];
  const camara = (zona: number[] | null) => { if (!zona) return { s: 1, cx: 0.5, cy: 0.5 }; const s = Math.min(1 / (zona[2] - zona[0]), 1 / (zona[3] - zona[1])) * (it.aire ?? 1); return { s: Math.max(s, 1), cx: (zona[0] + zona[2]) / 2, cy: (zona[1] + zona[3]) / 2 }; };
  let i = 0; while (i + 1 < zs.length && f >= zs[i + 1][0]) i++;
  const prev = camara(i > 0 ? zs[i - 1][1] : null), cur = camara(zs[i][1]);
  const pz = i > 0 ? interpolate(f - zs[i][0], [0, it.zoom_f ?? 28], [0, 1], { ...CL, easing: E.in_out }) : 1;
  // Un zoom tiene UN punto fijo en pantalla (la ref: 20,6 % / 26,4 % durante los 28 f): el punto p que se ve en el mismo
  // sitio antes y después. El centro de mira m se saca de él en cada fotograma; así la imagen no «nada» durante el zoom.
  const lim = (c: number, e: number) => Math.min(Math.max(c, 0.5 / e), 1 - 0.5 / e);
  const s0 = prev.s + (cur.s - prev.s) * pz;
  const mira = (a: number, b: number) => {
    const m1 = lim(a, prev.s), m2 = lim(b, cur.s);
    if (Math.abs(cur.s - prev.s) < 1e-6) return m1 + (m2 - m1) * pz;
    const p = (m2 * cur.s - m1 * prev.s) / (cur.s - prev.s); return lim(p - ((p - m1) * prev.s) / s0, s0);
  };
  const cx = mira(prev.cx, cur.cx), cy = mira(prev.cy, cur.cy);
  const s = s0 * (1 + ((it.deriva ?? 0.45) / 100) * (f / 30));      // la deriva no se reinicia en cada zoom (antes, un salto de −0,15 %)
  const tx = (0.5 - cx * s) * pw, ty = (0.5 - cy * s) * (ph - barra);
  const marcas: Marca[] = it.marcas ?? [];
  const radio = (it.radio ?? 0.022) * H; const sa = fuera(f, dur, u, it);
  const op = (it.sin_entrada ? 1 : interpolate(f, [0, it.ent ?? 10], [0, 1], CL)) * sa.o;
  return (
    <div style={{ position: "absolute", left: z.x + (z.w - pw) / 2, top: z.y + (z.h - ph) / 2, width: pw, height: ph, opacity: op, filter: sa.blur > 0.05 ? `blur(${sa.blur.toFixed(2)}px)` : undefined }}>
      <div style={{ position: "absolute", inset: 0, borderRadius: radio, overflow: "hidden", background: T.panel, boxShadow: T.claro ? T.sombra : `0 ${20 * u}px ${60 * u}px rgba(0,0,0,.10)` }}>
        {barra ? (
          <div style={{ height: barra, background: T.claro ? "#F1F0F4" : "#1B1A1D", display: "flex", alignItems: "center", gap: barra * 0.22, paddingLeft: barra * 0.45 }}>
            {["#ff5f57", "#febc2e", "#28c840"].map((c) => <div key={c} style={{ width: barra * 0.26, height: barra * 0.26, borderRadius: "50%", background: c }} />)}
            {it.url ? <div style={{ marginLeft: barra * 0.6, height: barra * 0.58, flex: 1, maxWidth: "55%", borderRadius: barra, background: T.claro ? "#fff" : "#2a292d", fontFamily: F_TXT, fontWeight: 600, fontSize: barra * 0.3, color: T.gris, display: "flex", alignItems: "center", paddingLeft: barra * 0.4 }}>{it.url}</div> : null}
          </div>
        ) : null}
        <div style={{ position: "relative", width: pw, height: ph - barra, overflow: "hidden" }}>
          <div style={{ position: "absolute", inset: 0, transform: `translate(${tx.toFixed(2)}px, ${ty.toFixed(2)}px) scale(${s.toFixed(5)})`, transformOrigin: "0 0" }}>
            <Img src={staticFile(it.img)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "top" }} />
            {marcas.map(([fr, b, tipo], k) => <MarcaCaptura key={k} f={f - fr} b={b} tipo={tipo} w={pw} h={ph - barra} u={u} />)}
          </div>
        </div>
      </div>
    </div>
  );
};
const MarcaCaptura: React.FC<{ f: number; b: number[]; tipo: string; w: number; h: number; u: number }> = ({ f, b, tipo, w, h, u }) => {
  if (f < 0) return null;
  const [x0, y0, x1, y1] = b; const L = x0 * w, T0 = y0 * h, A = (x1 - x0) * w, Al = (y1 - y0) * h;
  if (tipo === "marcador") {     // Arnas A15 (tira 07): barrido continuo de 0,42 s (12,6 f) ease-out cúbico, color al 100 % DETRÁS del texto, esquinas vivas
    const p = interpolate(f, [0, 12.6], [0, 1], { ...CL, easing: E.cub_out });
    return <div style={{ position: "absolute", left: L, top: T0, width: A, height: Al, background: ACENTO, mixBlendMode: "multiply", transform: `scaleX(${p})`, transformOrigin: "0 50%", borderRadius: 0.75 * u }} />;
  }
  if (tipo === "foco") {         // lo demás baja (0,4) en 6 f: cuatro velos alrededor de la caja
    const o = interpolate(f, [0, 6], [0, 0.6], CL); const v = { position: "absolute", background: `rgba(0,0,0,${o})` } as React.CSSProperties;
    return <><div style={{ ...v, left: 0, top: 0, width: w, height: T0 }} /><div style={{ ...v, left: 0, top: T0 + Al, width: w, height: h - T0 - Al }} />
      <div style={{ ...v, left: 0, top: T0, width: L, height: Al }} /><div style={{ ...v, left: L + A, top: T0, width: w - L - A, height: Al }} /></>;
  }
  // recuadro (Aleix A20) o flecha (Adrián S03): trazo que se escribe en 6–10 f, lineal
  const p = interpolate(f, [0, tipo === "flecha" ? 10 : 6], [0, 1], CL); const g = 5 * u;
  if (tipo === "flecha") {
    const x2 = L + A / 2, y2 = T0 - 0.01 * h, xa = x2 - 0.12 * w, ya = y2 - 0.12 * h;
    return <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={w} height={h}>
      <path d={`M${xa},${ya} Q${xa + 0.02 * w},${y2 - 0.02 * h} ${x2},${y2}`} fill="none" stroke={ACENTO} strokeWidth={g} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} />
      {p > 0.95 ? <path d={`M${x2 - 0.022 * w},${y2 - 0.006 * h} L${x2},${y2} L${x2 - 0.008 * w},${y2 - 0.03 * h}`} fill="none" stroke={ACENTO} strokeWidth={g} strokeLinecap="round" strokeLinejoin="round" /> : null}
    </svg>;
  }
  return <svg style={{ position: "absolute", left: L - g, top: T0 - g, overflow: "visible" }} width={A + 2 * g} height={Al + 2 * g}>
    <rect x={g / 2} y={g / 2} width={A + g} height={Al + g} rx={8 * u} fill="none" stroke={ACENTO} strokeWidth={g} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} />
  </svg>;
};

// ---------------------------------------------------------------- 6. tarjeta de clip sobre su propio fondo desenfocado
// src (vídeo en public/), vertical o no. Medido en camposgym S07 (tira 06): tarjeta del 88,9 % del alto, centrada, radio
// 25 px, SIN borde y SIN sombra; fondo = el mismo clip, ampliado, con desenfoque σ ≈120 px y brillo ×0,42 (un degradado
// sin detalle). No tiene entrada propia: aparece con el blur cut del bloque; fuera de un bloque, fundido de 6 f.
// pip: true → tarjeta pequeña arriba a la derecha (Arnas A13).
export const Clip: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU();
  const vw = it.vw ?? 1080, vh = it.vh ?? 1920; const asp = vw / vh;
  const pip = !!it.pip; const ch = pip ? 0.36 * H : (it.alto ?? 0.889) * H; const cw = ch * asp;
  const x = pip ? W * 0.965 - cw : (W - cw) / 2, y = pip ? H * 0.06 : (H - ch) / 2;
  const v = <OffthreadVideo src={staticFile(it.src)} muted startFrom={it.desde ?? 0} style={{ width: "100%", height: "100%", objectFit: "cover" }} />;
  const a = it.bc || it.sin_entrada ? {} : vida(f, dur, u, it, 6, 8, 1, pip ? 0 : 20);
  return (
    <AbsoluteFill style={pip ? undefined : { background: "#000", opacity: it.bc ? 1 : (a as React.CSSProperties).opacity }}>
      {pip ? null : <AbsoluteFill style={{ filter: `blur(${120 * u}px) brightness(.42)`, transform: "scale(1.35)" }}>{v}</AbsoluteFill>}
      <div style={{ position: "absolute", left: x, top: y, width: cw, height: ch, borderRadius: 0.023 * H, overflow: "hidden",
        border: pip ? `${8 * u}px solid #18171c` : undefined, ...(pip ? a : {}) }}>{v}</div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 9. iconos que nacen (con rebote: es su excepción)
// iconos = [{img: "public/…png" | emoji: "💪", txt: "Proteína"}, …]; en = [f, …]: cada uno EN SU PALABRA (la referencia no
// usa un retardo fijo). Medido en camposgym T13 (tira 09):
// - nace de un punto y crece lineal al 100 % en 8 f, se pasa un 4,6 % (pico a +11 f), rebota al −1,4 % (+18 f) y queda
//   quieto a los ≈27 f. Sin fundido ni desenfoque propios.
// - cada icono nace en su hueco, a la derecha del último, y la fila se desliza medio paso para recentrarse (≈30 f,
//   ease-in-out). Disco de ≈20,5 % del alto; paso entre centros 1,31 × diámetro, igual en todos (el rótulo no lo ensancha).
// - el disco lleva sombra (lienzo claro) O filo (oscuro), nunca las dos cosas.
// rebote: 0 → blur-in sin rebote (Adrián). baldosa: false → sin fondo. forma: "disco" | "baldosa".
// Logos de marca (TikTok, Instagram…): SIEMPRE el logo oficial a color, nunca teñido de blanco o del acento (Lucas, 2026-12-09:
// «que sean a color como los logos normales, no en blanco y negro»). Por icono (o para todos, en la pieza): fondo = color del
// disco ("#fff" para un logo oscuro sobre el lienzo oscuro) y ocupa = parte del disco que llena la imagen (de serie 0,62; 1 si
// la imagen ya es el icono de la app, con su fondo).
// signo: "no", en la pieza o por icono: la ✕ lo cruza a los 12 f de nacer y el disco, el icono y su rótulo se apagan.
const ICONO_ESC: [number, number][] = [[-1, 0], [8, 1], [11, 1.046], [18, 0.986], [25, 1.005], [28, 1]];
export const Iconos: React.FC<{ it: Item; f: number; dur: number; fps: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it); const xs: Item[] = it.iconos ?? [];
  const disco = T.claro ? T.panel : "rgba(255,255,255,.12)";      // en oscuro, con .07 el disco no se despegaba del lienzo
  const en: number[] = it.en ?? xs.map((_, i) => i * 30); const tam = (it.tam ?? 0.205) * H; const s = fuera(f, dur, u, it); const hueco = tam * 0.31;
  const corre = xs.reduce((a, _, i) => a + (i ? ((tam + hueco) / 2) * (1 - interpolate(f - en[i] + 3, [0, 30], [0, 1], { ...CL, easing: E.in_out })) : 0), 0);
  return (
    <Zona it={it}>
      <div style={{ display: "flex", gap: hueco, opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined, alignItems: "flex-start", transform: `translateX(${corre.toFixed(1)}px)` }}>
        {xs.map((ic, i) => {
          const g = f - en[i]; const reb = it.rebote ?? 0.046;
          const no = esNo(ic.signo ?? it.signo, i), op = no ? interpolate(g - 14, [0, 7], [1, NO_OP], CL) : 1;
          const a = reb ? { o: g < 0 ? 0 : 1, blur: 0, s: 1 + (tabla(g, ICONO_ESC) - 1) * (g > 8 ? reb / 0.046 : 1), y: 0 } : entrada(g, u, 8, 18, 0.46, 0);
          const cara = (
            <div style={{ ...(no ? { opacity: op } : estilo(a)), width: tam, height: tam, borderRadius: it.forma === "baldosa" ? tam * 0.24 : "50%", display: "flex", alignItems: "center", justifyContent: "center",
              overflow: (ic.ocupa ?? it.ocupa ?? 0.62) >= 1 ? "hidden" : undefined, background: it.baldosa === false ? "transparent" : ic.fondo ?? it.fondo ?? disco, boxShadow: it.baldosa === false || T.borde !== "transparent" ? undefined : T.sombra, outline: it.baldosa !== false && T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined }}>
              {ic.img ? <Img src={staticFile(ic.img)} style={{ width: `${(ic.ocupa ?? it.ocupa ?? 0.62) * 100}%`, height: `${(ic.ocupa ?? it.ocupa ?? 0.62) * 100}%`, objectFit: "contain" }} /> : <div style={{ fontSize: tam * 0.5, lineHeight: 1 }}>{ic.emoji}</div>}
            </div>
          );
          return (
            <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: tam * 0.1, width: tam }}>
              {no ? <div style={{ ...estilo(a), position: "relative", width: tam, height: tam, flex: "none" }}>{cara}
                <svg width={tam * 1.6} height={tam * 1.6} viewBox="0 0 24 24" style={{ position: "absolute", left: -tam * 0.3, top: -tam * 0.3, filter: colorDe(it, T) === T.tinta && T.claro ? undefined : `drop-shadow(0 0 ${(tam * 0.02).toFixed(1)}px rgba(0,0,0,.8))` }}><Aspa k={g - 12} color={colorDe(it, T)} grosor={0.85} /></svg>
              </div> : cara}
              {ic.txt ? <div style={{ ...estilo(entrada(g - 6, u, 6, 6, 1, 6), no ? { o: op, blur: 0 } : undefined), fontFamily: F_TXT, fontWeight: 700, ...chico(it, tam * 0.17, H), color: colorDe(it, T), textShadow: sombraTexto(it, u), textAlign: "center", width: tam * 1.3, ...(cuerpo(it, tam * 0.17, H) > tam * 0.17 ? { maxWidth: tam * 1.3 - 0.45 * cuerpo(it, tam * 0.17, H), minWidth: "min-content" } : {}), flex: "none" }}>{ic.txt}</div> : null}
            </div>
          );
        })}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 10. texto tecleado (chat, prompt, buscador)
// Medido en Yeray A22 (tira 10), burbuja de chat junto al presentador:
// - la burbuja entra antes y vacía (6 f: fundido, desenfoque y sube 14 px; sin escala), con el cursor ya dentro;
// - 3 f después empieza a escribirse a ritmo FIJO: 22,2 caracteres/s (uno cada 45 ms; floor(k · 0,7407 + 1,148)), cada letra entera de golpe;
// - la burbuja CRECE con el texto, a saltos, con el borde izquierdo fijo; el cursor es una barra de 2×28 px que NO parpadea;
// - burbuja de 7,6 % del alto, radio 23 px con una esquina de 6 (pico de mensaje), sin borde; salida de 7 f.
// "ancho": fracción del cuadro → campo de prompt de ancho fijo con botón de enviar (Yeray A27: más lento, cps ≈10).
export const Tecleo: React.FC<{ it: Item; f: number; dur: number; fps: number }> = ({ it, f, dur, fps }) => {
  const { W, H, u } = useU(); const T = tema(it); const txt = String(it.texto ?? "");
  const desde = it.empieza ?? 9; const n = f < desde ? 0 : Math.max(0, Math.min(txt.length, Math.floor(((f - desde) / fps) * (it.cps ?? 22.22) + 1.148)));
  const acabado = n >= txt.length; const tam = cuerpo(it, (it.tam ?? 0.03) * H, H); const campo = it.ancho !== undefined;
  const clara = it.caja ? it.caja === "clara" : (T.claro || it.sobre === "presentador");
  const tinta = clara ? "#050608" : "#F2F2F5"; const cur = !clara || lum(ACENTO) < 0.45 ? ACENTO : "#3F68DA";      // el cursor, en el acento si se lee sobre la burbuja
  const sa = fuera(f, dur, u, it, 7);      // salida de 7 f acelerando: opacidad 1 − q² (0,98 · 0,92 · 0,82 · 0,67 · 0,49 · 0,27)
  const a = estilo(it.sin_entrada ? ENTRADA1 : entrada(f, u, 6, 12, 1, 14), { o: 1 - (1 - sa.o) * (1 - sa.o), blur: sa.blur });
  const cursor = <span style={{ display: "inline-block", width: 2 * u, height: tam * 0.9, background: cur, marginLeft: 1 * u, verticalAlign: "-0.12em" }} />;
  // sobre el presentador, la burbuja nace en un punto fijo (su borde izquierdo no se mueve): arriba, al lado contrario de la cara (YA: x 64 %, y 28 %)
  const suelta = !campo && it.sobre === "presentador"; const zx = it.zona ? it.zona[0] + 0.02 : it.lado === "izq" ? 0.06 : 0.64;
  const Caja: React.FC<{ children: React.ReactNode }> = ({ children }) => suelta
    ? <div style={{ position: "absolute", left: W * (it.x ?? zx), top: H * (it.y ?? 0.28) }}>{children}</div>
    : <Zona it={it} style={campo ? undefined : { justifyContent: it.alinea === "der" ? "flex-end" : it.alinea === "izq" ? "flex-start" : "center" }}>{children}</Zona>;
  return (
    <Caja>
      <div style={{ ...a, width: campo ? W * it.ancho : undefined, minHeight: 0.076 * H * (tam / (0.03 * H)), borderRadius: campo ? tam * 1.4 : `${23 * u}px ${23 * u}px ${6 * u}px ${23 * u}px`, background: clara ? "#FDFDFD" : "#1B1A1D",
        boxShadow: `0 ${10 * u}px ${30 * u}px rgba(0,0,0,.28)`, display: "flex", alignItems: "center", padding: `0 ${27 * u}px 0 ${28 * u}px`, gap: tam * 0.5, boxSizing: "border-box" }}>
        <div style={{ flex: campo ? 1 : undefined, fontFamily: it.mono ? "ui-monospace, Menlo, monospace" : F_TXT, fontWeight: 600, fontSize: tam, color: tinta, whiteSpace: campo ? "pre-wrap" : "pre" }}>
          {txt.slice(0, n)}{cursor}
        </div>
        {campo && it.boton !== false ? <div style={{ width: tam * 1.5, height: tam * 1.5, borderRadius: "50%", background: acabado ? ACENTO : (clara ? "#E4E3E8" : "#3a393e"), flex: "none", display: "flex", alignItems: "center", justifyContent: "center" }}>
          <svg width={tam * 0.75} height={tam * 0.75} viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke={acabado ? "#0b0c10" : "#fff"} strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" /></svg>
        </div> : null}
      </div>
    </Caja>
  );
};

// ---------------------------------------------------------------- 17. tarjeta de capítulo o de puesto
// entradas medidas del número y del título (las mismas en los dos tamaños)
const CAP_NUM_OP: [number, number][] = [[0, 0.54], [1, 0.8], [2, 0.92], [3, 0.97], [4, 1]];
const capNumMueve = (k: number) => `skewX(${(-tabla(k, [[0, 6.6], [1, 5.6], [2, 4.3], [4, 3.1], [6, 1.9], [8, 1.2], [10, 0.7], [13, 0]])).toFixed(2)}deg) scale(${tabla(k, [[0, 1.19], [1, 1.06], [2, 1.02], [3, 1]]).toFixed(3)})`;
const capTitulo = (kt: number, u: number): React.CSSProperties => ({ opacity: kt < 0 ? 0 : tabla(kt, [[0, 0.53], [1, 0.83], [2, 0.94], [3, 0.98], [4, 1]]), transform: `translateY(${(tabla(kt, [[0, 7], [3, 0]]) * u).toFixed(1)}px)` });
// Medido en Aleix M09 (tira 17): no hay caja; tres textos apilados y alineados a la izquierda sobre el lienzo.
// - corte seco al lienzo, que hace un paneo de cámara de 42 f (lo pone paso3 en el lienzo: "pan");
// - el NÚMERO aparece 27 f después del corte ("num_en"), con la cámara aún moviéndose: opacidad 0,54 → 1 en 4 f, escala
//   1,19 → 1 en 3 f e inclinado 6,6° que se endereza en 13 f. El golpe (seco, ≈2 f) suena 5 f ANTES del número;
// - la etiqueta («arriba») se ve 4 f después del número: 6 f, sube 5 px; el título entra EN SU PALABRA ("titulo_en"; si
//   no se da, 46 f después del número): 3 f, sube 7 px, sin desenfoque;
// - nada quieto: desde que entra el número, el conjunto deriva (−0,5, −1,3) px por fotograma hasta el corte;
// - salida: corte seco (con "sal", blur-fade).
// tamaños: número 14,3 % del alto de tinta (cuerpo 0,159), etiqueta 3,7 %, título ≈8 %; los tres, alineados a la izquierda
// por la TINTA (la etiqueta se compensa −0,06 em: con «1» queda a ras del número y a 3 px del título; depende del glifo). de: n puntos de progreso (n de total). linea: true → filete.
// lleno (paso3: MOTION_CAPITULO): en la tira 17 lo que llena el cuadro es el mapa de al lado; el texto solo, sobre el lienzo, se quedaba en el
// 12–24 % del ancho (reset-dopamina). Sin mapa llena el texto, centrado: camposgym 2:40 (56 × 50 %), Nate Gentile 5:19 (87 % de ancho), Yeray 1:03
// (65 %), Aleix 4:00 (número del 29 % del alto). El número, 23,5 % del alto; el título, del ancho de la META, entre el 13 y el 34 % del alto por línea:
// en una línea si cabe así, y si no en dos (por el «|», o por donde queden más parejas). Se mide con la letra de verdad, y si no cabe en su
// zona, encoge todo a la vez. Las entradas son las medidas; el título, 8 f después del número (en las refs, 3–10). Deriva: se acerca un 1 %/s sin irse del centro.
const LLENO = { num: 0.235, min: 0.13, max: 0.34, dos: 0.15, meta: 0.62, tope: 0.86 };
const enDos = (t: string, an: (x: string) => number) => {
  const p = t.split(" "); const cortes = p.slice(1).map((_, i) => [p.slice(0, i + 1).join(" "), p.slice(i + 1).join(" ")]);
  return cortes.length ? cortes.reduce((a, b) => (Math.max(...b.map(an)) < Math.max(...a.map(an)) ? b : a)) : [t];
};
const CapituloLleno: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); useLetra(F_ANCHA); const T = tema(it); const z = zonaPx(it, W, H); const num = it.num_en ?? 4, etq = num + 3, tit = Math.max(it.titulo_en ?? num + 8, num + 4);
  const s = it.sal ? salida(f, dur, u, it.sal) : { o: 1, blur: 0 }; const k = f - num, kt = f - tit; const M = mayuscula(F_ANCHA, 800);
  const an = (x: string) => ancho(x, F_ANCHA, 800, 100, 0.01) / 100;      // en em
  const crudo = String(it.titulo ?? "").trim(), una = crudo.replace(/\s*\|\s*/g, " "); const meta = Math.min(LLENO.meta * W, 0.94 * z.w), tope = Math.min(LLENO.tope * W, z.w), c = (x: number) => (x * H) / M.alto;
  const partido = crudo.split(/\s*\|\s*/), ls = !crudo ? [] : it.tam_titulo ? partido : an(una) * c(LLENO.min) <= tope ? [una] : partido.length > 1 ? partido : enDos(una, an);
  const largo = Math.max(0.1, ...ls.map(an)); const ideal = it.tam_titulo ? it.tam_titulo * H : Math.min(tope / largo, Math.max(c(LLENO.min), Math.min(meta / largo, c(ls.length > 1 ? LLENO.dos : LLENO.max))));
  const tilde = (x: string) => (CON_TILDE.test(x) ? 0.2 : 0);      // la tilde sube por encima de la mayúscula
  // alturas de tinta, de arriba abajo
  const nAlto = it.tam ? it.tam * H * M.alto : LLENO.num * H, tAlto = ideal * M.alto, seLee = acentoSeLee(it, T), aire = 0.042 * H + (seLee ? 0 : 0.03 * H), etqAlto = it.arriba ? 0.037 * H : 0;
  const total = nAlto + aire + (etqAlto ? etqAlto + 0.042 * H : 0) + (it.linea ? 0.047 * H : 0) + ls.reduce((a, x, i) => a + tAlto * (1 + tilde(x) + (i ? 0.2 : 0)), 0) + (it.de ? 0.054 * H : 0);
  const e = Math.min(1, z.h / total);
  const tinta = (cuerpo: number): React.CSSProperties => ({ fontFamily: F_ANCHA, fontWeight: 800, fontSize: cuerpo, letterSpacing: "0.01em", height: cuerpo * M.alto, lineHeight: `${cuerpo * M.alto}px`, whiteSpace: "pre" });      // caja = tinta de la mayúscula
  const baja = (cuerpo: number): React.CSSProperties => ({ position: "relative", top: cuerpo * (M.alto / 2 - M.base) });
  const aNum: React.CSSProperties = { opacity: k < 0 ? 0 : tabla(k, CAP_NUM_OP), transform: capNumMueve(k), transformOrigin: "50% 100%" }, aTit = capTitulo(kt, u);
  return (
    <Zona it={it} style={{ opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", flex: "none", transform: it.deriva === false || k <= 0 ? undefined : `scale(${(1 + 0.00033 * k).toFixed(5)}) rotate(0.01deg)` }}>{/* el giro no se ve: sin él, el navegador cuadra la letra pequeña a píxeles enteros y la etiqueta va a saltitos de 0,8 px */}
        <div style={{ ...aNum, ...tinta((nAlto * e) / M.alto), position: "relative", color: seLee ? ACENTO : T.tinta, fontStyle: it.cursiva ? "italic" : undefined }}>
          {seLee ? null : <div style={{ position: "absolute", inset: `${-0.11 * nAlto * e}px ${-0.16 * nAlto * e}px`, background: ACENTO, borderRadius: 0.07 * nAlto * e }} />}
          <span style={baja((nAlto * e) / M.alto)}>{it.n}{it.punto ? <span style={{ color: T.tinta }}>.</span> : null}</span>
        </div>
        <div style={{ height: aire * e }} />
        {it.arriba ? <div style={{ ...estilo(entrada(f - etq, u, 6, 0, 1, 5)), fontFamily: F_TXT, fontWeight: 600, fontSize: 0.051 * H * e, height: etqAlto * e, lineHeight: `${etqAlto * e}px`, color: T.claro ? TEMAS.claro.gris : T.gris, marginBottom: 0.042 * H * e, whiteSpace: "pre" }}>{it.arriba}</div> : null}
        {it.linea ? <div style={{ width: 0.06 * W * interpolate(f - etq, [0, 3], [0, 1], CL), height: 0.005 * H, background: seLee ? ACENTO : T.tinta, marginBottom: 0.042 * H * e }} /> : null}
        <div style={{ ...aTit, color: T.tinta, display: "flex", flexDirection: "column", alignItems: "center" }}>
          {ls.map((x, i) => <div key={i} style={{ ...tinta(ideal * e), marginTop: tAlto * e * (tilde(x) + (i ? 0.2 : 0)) }}><span style={baja(ideal * e)}>{x}</span></div>)}
        </div>
        {it.de ? <div style={{ ...aTit, display: "flex", gap: 0.012 * H, marginTop: 0.042 * H * e }}>{Array.from({ length: it.de }, (_, i) => <div key={i} style={{ width: 0.012 * H, height: 0.012 * H, borderRadius: "50%", background: i < it.n ? (seLee ? ACENTO : T.tinta) : T.gris, opacity: i < it.n ? 1 : 0.45 }} />)}</div> : null}
      </div>
    </Zona>
  );
};
export const Capitulo: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it); const num = it.num_en ?? 27, etq = num + 3, tit = Math.max(it.titulo_en ?? num + 46, num + 4);      // el título nunca antes que su número
  const s = it.sal ? salida(f, dur, u, it.sal) : { o: 1, blur: 0 }; const k = f - num, kt = f - tit;
  const an: React.CSSProperties = { opacity: k < 0 ? 0 : tabla(k, CAP_NUM_OP), transform: capNumMueve(k), transformOrigin: "0% 100%" }, at = capTitulo(kt, u);
  const tam = (it.tam ?? 0.159) * H; const dv = it.deriva === false ? 0 : Math.max(0, k);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "flex-start", maxWidth: 0.7 * W, transform: dv ? `translate(${(-0.5 * dv * u).toFixed(2)}px, ${(-1.3 * dv * u).toFixed(2)}px)` : undefined }}>
        <div style={{ ...an, fontFamily: F_ANCHA, fontWeight: 800, fontSize: tam, lineHeight: 0.86, ...enAcento(it, T), fontStyle: it.cursiva ? "italic" : undefined }}>{it.n}{it.punto ? <span style={{ color: T.tinta }}>.</span> : null}</div>
        {it.arriba ? <div style={{ ...estilo(entrada(f - etq, u, 6, 0, 1, 5)), fontFamily: F_TXT, fontWeight: 600, fontSize: 0.051 * H, lineHeight: 1, color: T.gris, marginTop: 0.046 * H, marginLeft: "-0.06em" }}>{it.arriba}</div> : null}
        {it.linea ? <div style={{ width: 0.06 * W * interpolate(f - etq, [0, 3], [0, 1], CL), height: 0.005 * H, background: ACENTO, marginTop: 0.016 * H }} /> : null}
        <div style={{ ...at, fontFamily: F_ANCHA, fontWeight: 800, fontSize: (it.tam_titulo ?? 0.085) * H, lineHeight: 1, color: T.tinta, marginTop: 0.012 * H, whiteSpace: "pre-line" }}>{String(it.titulo ?? "").replace(/\|/g, "\n")}</div>
        {it.de ? <div style={{ ...at, display: "flex", gap: 0.008 * H, marginTop: 0.026 * H }}>{Array.from({ length: it.de }, (_, i) => <div key={i} style={{ width: 0.012 * H, height: 0.012 * H, borderRadius: "50%", background: i < it.n ? (acentoSeLee(it, T) ? ACENTO : T.tinta) : T.gris, opacity: i < it.n ? 1 : 0.45 }} />)}</div> : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 33 + 34. palabra gigante (slam) y sello de veredicto
export const Slam: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it);
  const p = interpolate(f, [0, it.ent ?? 4], [0, 1], { ...CL, easing: E.in });
  return (
    <Zona it={it}>
      <div style={{ opacity: Math.min(1, p * 2) * fuera(f, dur, u, it).o, transform: `scale(${(it.s0 ?? 1.6) + (1 - (it.s0 ?? 1.6)) * p})`, filter: p < 1 ? `blur(${(1 - p) * 10 * u}px)` : undefined,
        fontFamily: F_ANCHA, fontWeight: 800, fontSize: (it.tam ?? 0.26) * H, lineHeight: 0.95, letterSpacing: "-0.02em", textAlign: "center", color: colorDe(it, T), textShadow: sombraTexto(it, u), whiteSpace: "pre-line" }}>
        <span style={it.acento === false ? undefined : enAcento(it, T)}>{String(it.texto ?? "").replace(/\|/g, "\n")}</span>
      </div>
    </Zona>
  );
};
export const Sello: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU();
  const p = interpolate(f, [0, 3], [0, 1], { ...CL, easing: E.in }); const col = it.color ?? ACENTO; const tam = (it.tam ?? 0.08) * H;
  // sobre una captura o un lienzo claro (it.sobre_claro, lo pone paso3), un color claro no se lee (lima sobre blanco, 1,28:1): relleno oscuro
  const relleno = it.relleno ?? (it.sobre_claro && lum(col) >= 0.45 ? "rgba(11,12,16,.9)" : undefined);
  return (
    <div style={{ position: "absolute", left: W * (it.x ?? 0.5), top: H * (it.y ?? 0.5), transform: `translate(-50%, -50%) rotate(${it.giro ?? -8}deg) scale(${1.55 - 0.55 * p})`, opacity: Math.min(1, p * 1.5) * fuera(f, dur, u, it).o,
      border: `${0.008 * H}px solid ${col}`, background: relleno, borderRadius: 0.014 * H, padding: `${tam * 0.18}px ${tam * 0.45}px`, fontFamily: F_ANCHA, fontWeight: 800, fontSize: tam, letterSpacing: "0.04em", textTransform: "uppercase", color: col, whiteSpace: "nowrap" }}>
      {it.texto}
    </div>
  );
};

// ---------------------------------------------------------------- 14 + 25. píldoras y CTA
export const Pildoras: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it); const xs: string[] = it.pildoras ?? []; const en: number[] = it.en ?? xs.map((_, i) => i * 5);
  const base = (it.tam ?? 0.045) * H; const letra = cuerpo(it, base * 0.72, H), tam = Math.max(base, letra / 1.05); const activa: number = it.activa ?? -1;
  return (
    <Zona it={it}>
      <div style={{ display: "flex", gap: tam * 0.35, flexWrap: "wrap", justifyContent: "center", maxWidth: "90%" }}>
        {xs.map((p, i) => (
          <div key={i} style={{ ...vida(f - en[i], dur - en[i], u, it, 5, 10, 1, 10), height: tam * 1.6, padding: `0 ${tam * 0.7}px`, borderRadius: tam, display: "flex", alignItems: "center",
            background: i === activa ? ACENTO : (T.claro ? "#14141C" : "rgba(255,255,255,.1)"), border: i === activa || T.claro ? undefined : `${u}px solid rgba(255,255,255,.18)`,
            fontFamily: F_TXT, fontWeight: 700, fontSize: letra, color: i === activa ? "#0b0c10" : "#F2F2F5", whiteSpace: "nowrap" }}>{p}</div>
        ))}
      </div>
    </Zona>
  );
};
export const Cta: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const tam = (it.tam ?? 0.1) * H;
  return (
    <div style={{ position: "absolute", left: W / 2, bottom: H * 0.07, transform: "translateX(-50%)" }}>
      <div style={{ ...vida(f, dur, u, it, 6, 10, 1, 14), height: tam, padding: `0 ${tam * 0.55}px`, borderRadius: tam, background: "rgba(14,14,18,.88)", border: `${u}px solid rgba(255,255,255,.18)`,
        display: "flex", alignItems: "center", gap: tam * 0.25, fontFamily: F_TXT, fontWeight: 700, fontSize: cuerpo(it, tam * 0.36, H), color: "#F2F2F5", whiteSpace: "nowrap" }}>
        <div style={{ width: tam * 0.34, height: tam * 0.34, borderRadius: "50%", background: ACENTO }} />{it.texto ?? "Enlace en la descripción"}
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- 24. comparación A vs B
// a / b = {titulo, valor, nota}; gana: "a" | "b" (la ganadora con el acento y la otra al 50 %, en gana_en).
export const Comparacion: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it); const g = it.gana_en ?? 1e9;
  const tarjeta = (x: Item, i: number) => {
    const gana = it.gana === (i ? "b" : "a"); const pierde = it.gana && !gana; const k = interpolate(f - g, [0, 8], [0, 1], { ...CL, easing: E.in_out });
    return (
      <div style={{ ...vida(f - i * 6, dur - i * 6, u, it, 6, 10, 1, 12), width: 0.3 * W, padding: 0.04 * H, borderRadius: 0.024 * H, background: T.panel, boxShadow: T.sombra,
        outline: gana && k ? `${0.004 * H * k}px solid ${ACENTO}` : T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined, opacity: pierde ? 1 - 0.5 * k : undefined, textAlign: "center", alignSelf: it.letra_min ? "stretch" : undefined }}>
        <div style={{ fontFamily: F_TXT, fontWeight: 700, ...chico(it, 0.034 * H, H), color: T.gris, textTransform: "uppercase", letterSpacing: "0.12em" }}>{x.titulo}</div>
        <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: 0.12 * H, color: gana && (!T.claro || lum(ACENTO) < 0.45) ? ACENTO : T.panelTinta, margin: `${0.01 * H}px 0` }}>{x.valor}</div>
        {x.nota ? <div style={{ fontFamily: F_TXT, fontWeight: 600, ...chico(it, 0.03 * H, H), color: T.panelTinta }}>{x.nota}</div> : null}
      </div>
    );
  };
  return (
    <Zona it={it}>
      <div style={{ display: "flex", alignItems: "center", gap: 0.03 * W }}>
        {tarjeta(it.a ?? {}, 0)}
        <div style={{ ...vida(f - 3, dur - 3, u, it, 5, 8, 1, 8), fontFamily: F_ANCHA, fontWeight: 800, fontSize: 0.05 * H, color: T.gris }}>{it.vs ?? "VS"}</div>
        {tarjeta(it.b ?? {}, 1)}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 13. diagrama en cadena (nodos + conectores)
// nodos = ["Entreno", "Descanso", "Mejora"]; en = [f, …]; el conector hacia cada nodo se traza en 8 f antes de que entre.
export const Diagrama: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it); const ns: string[] = it.nodos ?? []; const en: number[] = it.en ?? ns.map((_, i) => i * 14);
  const s = salida(f, dur, u); const nw = Math.min(0.22 * W, (0.86 * W) / Math.max(ns.length, 1) - 0.04 * W);
  return (
    <Zona it={it}>
      <div style={{ display: "flex", alignItems: "center", opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined }}>
        {ns.map((n, i) => {
          const linea = i ? interpolate(f - en[i] + 8, [0, 8], [0, 1], { ...CL, easing: E.in_out }) : 0;
          return (
            <React.Fragment key={i}>
              {i ? <div style={{ width: 0.05 * W, height: 0.005 * H, background: T.gris, position: "relative" }}><div style={{ position: "absolute", inset: 0, background: acentoSeLee(it, T) ? ACENTO : T.tinta, transform: `scaleX(${linea})`, transformOrigin: "0 50%" }} /></div> : null}
              <div style={{ ...estilo(entrada(f - en[i], u, 6, 10, 1, 10)), width: nw, padding: `${0.03 * H}px ${0.02 * H}px`, borderRadius: 0.02 * H, background: T.panel, boxShadow: T.sombra,
                outline: T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined, textAlign: "center", fontFamily: F_TXT, fontWeight: 800, fontSize: cuerpo(it, 0.042 * H, H), color: T.panelTinta }}>{n}</div>
            </React.Fragment>
          );
        })}
      </div>
    </Zona>
  );
};

// pista: false (paso3: MOTION_DIAGRAMA_PISTA). Con la pista gris puesta desde el principio, el diagrama empezaba con dos rayas sueltas y sin cajas
// (reset-dopamina 2:48). Aquí una raya nunca sale antes que su caja: Adrián 1:07 y 23:26, Nate Gentile 12:16.
// - cada raya se traza en 8 f, sin pista, DESDE que entra la caja a la que va;
// - lo que hay va siempre centrado: en los 23 f anteriores a cada caja, el grupo se aparta y encoge para hacerle sitio (Adrián 23:32: 19 f a 25 fps,
//   ×0,95; camposgym 1:20) y la caja nueva aparece ya en el suyo. Con pocas cajas, más grandes: hasta CADENA.esc veces, sin pasar de CADENA.caja del ancho;
// - las cajas, iguales de alto, con la letra más grande que quepa (o hasta un 20 % menor, nunca por debajo del 3 % de mayúscula, si así se ahorra una
//   línea). Si en fila no llega a ese 3 % (zona estrecha: tarjeta, partida; o muchas cajas), van en columna si así la letra sale mayor. Todo, dentro de su zona.
const CADENA = { caja: 0.36, une: 0.05, une_col: 0.07, tam: 0.075, min: 0.03, esc: 1.3 };
const DiagramaCadena: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); useLetra(F_TXT); const T = tema(it); const ns: string[] = it.nodos ?? []; const en: number[] = it.en ?? ns.map((_, i) => i * 14);
  const N = Math.max(ns.length, 1), z = zonaPx(it, W, H), px = 0.022 * H; const s = fuera(f, dur, u, it);
  const an = (x: string) => ancho(x, F_TXT, 800, 100) / 100;      // en em
  const lineas = (t: string, max: number) => { let n = 1, l = ""; for (const w of t.split(" ")) { const j = l ? `${l} ${w}` : w; if (l && an(j) > max) { n++; l = w; } else l = j; } return n; };
  const largo = Math.max(...ns.flatMap((t) => t.split(" ")).map(an), 0.1), min = (CADENA.min * H) / mayuscula(F_TXT, 800).alto;
  const mide = (col: boolean) => {
    const zw = (col ? 0.88 : 0.96) * z.w, zh = 0.92 * z.h, py = (col ? 0.022 : 0.036) * H; const tope = CADENA.caja * W, une = col ? Math.min(CADENA.une_col * H, (0.3 * zh) / N) : CADENA.une * W;
    const a = Math.min(tope, col ? zw : (zw - (N - 1) * une) / N), hm = col ? (zh - (N - 1) * une) / N : zh; let v = { tam: 0.012 * H, h: 0.1 * H, n: 99, max: 99 }, t0 = 0;
    for (let tam = CADENA.tam * H; tam > 0.012 * H && (!t0 || tam > Math.max(0.8 * t0, min)); tam *= 0.98) {
      const max = (0.99 * (a - 2 * px)) / tam, ls = ns.map((t) => lineas(t, max)), n = ls.reduce((x, y) => x + y, 0), h = Math.max(...ls, 1) * tam * 1.2 + 2 * py;
      if (largo <= max && Math.max(...ls) <= 3 && h <= hm && n < v.n) { v = { tam, h, n, max }; t0 = t0 || tam; }
    }
    const total = (k: number) => k * (col ? v.h : a) + (k - 1) * une;
    const esc = (k: number) => Math.min(CADENA.esc, tope / a, zw / (col ? a : total(k)), zh / (col ? total(k) : v.h));      // con k cajas a la vista; con todas, 1
    return { ...v, col, une, a, esc, hueco: (k: number) => (esc(k) * (total(N) - total(k))) / 2 };
  };
  const fila = mide(false), colu = mide(true); const d = fila.tam >= Math.min(min, colu.tam) ? fila : colu;
  const sitio = (v: (k: number) => number) => ns.reduce((r, _, i) => (i ? r + (v(i + 1) - v(i)) * interpolate(f - en[i], [-23, 0], [0, 1], { ...CL, easing: E.in_out }) : r), v(1));
  return (
    <Zona it={it}>
      <div style={{ display: "flex", flex: "none", flexDirection: d.col ? "column" : "row", alignItems: "center", opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined,
        transform: `translate${d.col ? "Y" : "X"}(${sitio(d.hueco).toFixed(2)}px) scale(${sitio(d.esc).toFixed(5)}) rotate(0.035deg)` }}>{/* el giro no se ve: sin él la letra va a saltitos de hasta 1 px al encoger, y con 0,02° también (como en CapituloLleno, pero más giro) */}
        {ns.map((n, i) => {
          const p = interpolate(f - en[i], [0, 8], [0, 1], { ...CL, easing: E.in_out }), g = 0.005 * H;
          return (
            <React.Fragment key={i}>
              {i ? <div style={{ flex: "none", width: d.col ? g : d.une, height: d.col ? d.une : g, background: acentoSeLee(it, T) ? ACENTO : T.tinta, transform: `rotate(-0.035deg) ${d.col ? `scaleY(${p})` : `scaleX(${p})`}`, transformOrigin: "0 0" }} /> : null}{/* la raya, sin el giro del grupo: se le veía un escalón de 1 px */}
              <div style={{ ...estilo(i === 0 && it.sin_entrada ? ENTRADA1 : entrada(f - en[i], u, 6, 10, 1, 10)), flex: "none", boxSizing: "border-box", width: d.a, height: d.h, padding: `0 ${px}px`, borderRadius: 0.02 * H, background: T.panel, boxShadow: T.sombra,
                outline: T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined, display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center", fontFamily: F_TXT, fontWeight: 800, fontSize: d.tam, lineHeight: 1.2, color: T.panelTinta }}><span style={{ textWrap: lineas(n, d.max) === 2 ? "balance" : undefined } as React.CSSProperties}>{n}</span></div>
            </React.Fragment>
          );
        })}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 19. barras que se llenan
// barras = [{txt, valor (0–100), etiqueta}]; en = [f, …]; cada una se llena en 24 f ease-out; la mayor en el acento.
export const Barras: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it); const bs: Item[] = it.barras ?? []; const en: number[] = it.en ?? bs.map((_, i) => i * 6);
  const max = Math.max(...bs.map((b) => b.valor ?? 0), 1); const s = salida(f, dur, u);
  return (
    <Zona it={it}>
      <div style={{ width: 0.62 * W, opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined }}>
        {bs.map((b, i) => {
          const p = interpolate(f - en[i], [0, it.llenado_f ?? 24], [0, 1], { ...CL, easing: E.cub_out }); const a = entrada(f - en[i], u, 5, 8, 1, 0);
          return (
            <div key={i} style={{ marginBottom: 0.035 * H, opacity: a.o, filter: a.blur > 0.05 ? `blur(${a.blur}px)` : undefined }}>
              <div style={{ display: "flex", justifyContent: "space-between", fontFamily: F_TXT, fontWeight: 700, fontSize: cuerpo(it, 0.036 * H, H), color: colorDe(it, T), marginBottom: 0.01 * H }}>
                <span>{b.txt}</span><span style={{ fontVariantNumeric: "tabular-nums" }}>{b.etiqueta ?? Math.round((b.valor ?? 0) * p)}</span>
              </div>
              <div style={{ height: 0.03 * H, borderRadius: 0.015 * H, background: T.claro ? "#E4E3E8" : "rgba(255,255,255,.1)", overflow: "hidden" }}>
                <div style={{ height: "100%", width: `${((b.valor ?? 0) / max) * 100 * p}%`, borderRadius: 0.015 * H, background: b.valor === max ? ACENTO : T.gris }} />
              </div>
            </div>
          );
        })}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 36. título de escena con sobretítulo
export const Titular: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it);
  return (
    <div style={{ position: "absolute", left: W * (it.x ?? 0.07), top: H * (it.y ?? 0.1), maxWidth: W * 0.8, ...vida(f, dur, u, it, 6, 8, 1, 10) }}>
      {it.arriba ? <div style={{ ...sobre(it, 0.028 * H, H), color: sobretitulo(it, T), marginBottom: 0.01 * H + (CON_TILDE.test(String(it.texto ?? "")) ? 0.12 * (it.tam ?? 0.075) * H : 0) }}>{it.arriba}</div> : null}
      <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: (it.tam ?? 0.075) * H, lineHeight: 1.02, letterSpacing: "-0.015em", color: colorDe(it, T), textShadow: sombraTexto(it, u) }}>
        {String(it.texto ?? "").split(" ").map((w, i) => <React.Fragment key={i}><span style={(it.clave ?? []).map(norm).includes(norm(w)) ? enAcento(it, T) : undefined}>{w}</span>{" "}</React.Fragment>)}
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- despachador
export const TIPOS_MOTION = new Set(["m_lienzo", "m_base", "m_palabras", "m_rotulo", "m_lista", "m_cifra", "m_captura", "m_clip", "m_iconos", "m_tecleo", "m_capitulo",
  "m_slam", "m_sello", "m_pildoras", "m_cta", "m_comparacion", "m_diagrama", "m_barras", "m_titular", "m_3d"]);
// Blur cut (camposgym, tira 01): en un bloque a pantalla completa TODO el cuadro (lienzo y piezas) entra desenfocado con
// el corte, 16 px → 0 en 10 f (lo que queda ×0,68 por fotograma), y se desenfoca 6 f antes del corte de vuelta (→ 8 px,
// acelerando). it.bc = [corte de entrada, corte de salida] en fotogramas de la pieza (lo pone paso3).
const desenfoqueCorte = (it: Item, f: number) => {
  const bc: number[] | undefined = it.bc; if (!bc) return 0;
  const k = f - bc[0], q = f - (bc[1] - 7);
  return Math.max(k >= 0 && k < 10 ? 16 * Math.pow(0.68, k) : 0, q > 0 ? 8 * Math.pow(Math.min(q, 6) / 6, 2) : 0);
};
export const PiezaMotion: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { fps, height } = useVideoConfig(); const fb = desenfoqueCorte(it, f);
  if (it.t === "m_lienzo") return <Lienzo it={it} f={f} desenfoque={fb} />;
  const p = <PiezaSola it={it} f={f} dur={dur} fps={fps} />;
  // «vacia» (paso3): el presentador vuelve deslizándose o creciendo y la pieza, sea la que sea, se apaga entera antes de que la pise
  // (la salida de § 2.3: opacidad lineal y desenfoque 0 → 10 px)
  if (it.vacia) { const s = salida(f, dur, height / 1080, it.vacia); if (s.o < 1) return <AbsoluteFill style={{ opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur.toFixed(2)}px)` : undefined }}>{p}</AbsoluteFill>; }
  return fb > 0.3 ? <AbsoluteFill style={{ filter: `blur(${(fb * height / 1080).toFixed(2)}px)` }}>{p}</AbsoluteFill> : p;
};
const PiezaSola: React.FC<{ it: Item; f: number; dur: number; fps: number }> = ({ it, f, dur, fps }) => {
  switch (it.t) {
    case "m_base": return <Base it={it} f={f} />;
    case "m_palabras": return <Palabras it={it} f={f} dur={dur} />;
    case "m_rotulo": return <Rotulo it={it} f={f} dur={dur} />;
    case "m_lista": return <Lista it={it} f={f} dur={dur} />;
    case "m_cifra": return <Cifra it={it} f={f} dur={dur} />;
    case "m_captura": return <Captura it={it} f={f} dur={dur} />;
    case "m_clip": return <Clip it={it} f={f} dur={dur} />;
    case "m_iconos": return <Iconos it={it} f={f} dur={dur} fps={fps} />;
    case "m_tecleo": return <Tecleo it={it} f={f} dur={dur} fps={fps} />;
    case "m_capitulo": return it.lleno ? <CapituloLleno it={it} f={f} dur={dur} /> : <Capitulo it={it} f={f} dur={dur} />;
    case "m_slam": return <Slam it={it} f={f} dur={dur} />;
    case "m_sello": return <Sello it={it} f={f} dur={dur} />;
    case "m_pildoras": return <Pildoras it={it} f={f} dur={dur} />;
    case "m_cta": return <Cta it={it} f={f} dur={dur} />;
    case "m_comparacion": return <Comparacion it={it} f={f} dur={dur} />;
    case "m_diagrama": return it.pista === false ? <DiagramaCadena it={it} f={f} dur={dur} /> : <Diagrama it={it} f={f} dur={dur} />;
    case "m_barras": return <Barras it={it} f={f} dur={dur} />;
    case "m_titular": return <Titular it={it} f={f} dur={dur} />;
    case "m_3d": { const T = tema(it); return <Pieza3D it={it} f={f} C={{ claro: T.claro, tinta: T.tinta, gris: T.gris, panelTinta: T.panelTinta, fondo: T.fondo, seLee: acentoSeLee(it, T) }} />; }      // escena 3D (motion3d/)
    default: return null;
  }
};
