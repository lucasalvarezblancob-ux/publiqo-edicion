import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, OffthreadVideo, spring, staticFile, useVideoConfig } from "remotion";
import { ACENTO } from "./marca";
import { F_ANCHA, F_TXT } from "./fuentes";

// ESTILO MOTION (estudio): persona a cámara + motion graphics hechos desde cero. Catálogo y números en
// base/refs/estudio/estilos/motion.md (sale de 16 referencias medidas a 1 fotograma, 2026-12-08/09; notas en
// ../NOTAS_motion.md). Solo se usa si plan.py pide MOTION (paso3_plan.py → items "m_*").
//
// Reglas que comparten TODAS las piezas (motion.md § 2):
// - Entrada = blur-in SIN rebote: opacidad 0 → 1, desenfoque ~12 px → 0, escala 0,94 → 1, ease-out, 6 f (4–9).
//   El rebote solo en iconos e insignias (spring) y en sellos.
// - Salida = blur-fade sin moverse: 6 f ease-in, desenfoque 0 → 14, o se va con el corte.
// - Cada pieza entra EN su palabra (paso3 la cuelga de la palabra con "en"); listas, un poco antes.
// - Un acento (el de la marca) sobre neutro; la letra de la marca. Nada quieto: deriva lenta de cámara virtual.
// Las medidas de las referencias están a 1080p: todo se multiplica por u = alto / 1080.

type Item = Record<string, any>;
const CL = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const E = {
  expo_out: Easing.out(Easing.exp), cub_out: Easing.out(Easing.cubic), quint_out: Easing.out(Easing.poly(5)),
  in: Easing.in(Easing.cubic), in_out: Easing.inOut(Easing.cubic), quad_in_out: Easing.inOut(Easing.quad), lineal: Easing.linear,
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
// blur-in (motion.md § 2.1): p de 0 a 1 en d fotogramas con ease-out; b0 px de desenfoque a 1080p; s0 escala inicial.
export const entrada = (f: number, u: number, d = 6, b0 = 12, s0 = 0.94, dy = 0, ease: Ease = "cub_out") => {
  const p = interpolate(f, [0, Math.max(d, 1)], [0, 1], { ...CL, easing: E[ease] });
  return { o: p, blur: (1 - p) * b0 * u, s: s0 + (1 - s0) * p, y: (1 - p) * dy * u };
};
// blur-fade de salida (§ 2.3): en los últimos d fotogramas, ease-in, desenfoque 0 → b1.
export const salida = (f: number, dur: number, u: number, d = 6, b1 = 14) => {
  const q = interpolate(f, [dur - d, dur], [0, 1], { ...CL, easing: E.in });
  return { o: 1 - q, blur: q * b1 * u };
};
const estilo = (a: { o: number; blur: number; s: number; y: number }, b?: { o: number; blur: number }, origen = "50% 50%"): React.CSSProperties => ({
  opacity: a.o * (b ? b.o : 1), filter: (a.blur + (b ? b.blur : 0)) > 0.05 ? `blur(${(a.blur + (b ? b.blur : 0)).toFixed(2)}px)` : undefined,
  transform: `translateY(${a.y.toFixed(2)}px) scale(${a.s.toFixed(4)})`, transformOrigin: origen,
});
// vida completa de una pieza: entra en 0 y sale al final (it.ent / it.sal / it.blur sobrescriben los números)
const vida = (f: number, dur: number, u: number, it: Item, d = 6, b0 = 12, s0 = 0.94, dy = 0) =>
  estilo(entrada(f, u, it.ent ?? d, it.blur ?? b0, it.s0 ?? s0, it.dy ?? dy), it.sin_salida ? undefined : salida(f, dur, u, it.sal ?? 6));
// spring con sobrepaso: SOLO iconos, insignias y sellos (§ 2.2). sobre = cuánto se pasa (0,08–0,35).
const muelle = (f: number, fps: number, sobre = 0.1, d = 9) =>
  spring({ frame: f, fps, durationInFrames: d, config: { damping: interpolate(sobre, [0.04, 0.35], [18, 7], CL), stiffness: 220, mass: 0.6 } });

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
// texto grande «en el acento»: en color si se lee; si no, en tinta sobre una franja del acento
const enAcento = (it: Item, T: Tema): React.CSSProperties => acentoSeLee(it, T) ? { color: ACENTO }
  : { display: "inline-block", color: T.tinta, background: ACENTO, padding: "0.04em 0.16em 0.08em", lineHeight: 1.02, borderRadius: "0.06em", boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone" };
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
export const Lienzo: React.FC<{ it: Item; f: number }> = ({ it, f }) => {
  const { u } = useU(); const T = tema(it);
  const brillo = T.claro ? "transparent" : `radial-gradient(60% 55% at 50% 42%, ${ACENTO}16 0%, transparent 70%)`;
  const base = T.claro ? `radial-gradient(120% 120% at 50% 45%, ${T.fondo} 55%, ${T.fondo2} 100%)` : `radial-gradient(120% 120% at 50% 40%, ${T.fondo2} 0%, ${T.fondo} 70%)`;
  const paso = 48 * u;
  const rej = T.rejilla === "lineas" ? `linear-gradient(${T.claro ? "#E8E7EA" : "rgba(255,255,255,.05)"} ${u}px, transparent ${u}px), linear-gradient(90deg, ${T.claro ? "#E8E7EA" : "rgba(255,255,255,.05)"} ${u}px, transparent ${u}px)`
    : T.rejilla === "puntos" ? `radial-gradient(${T.claro ? "#d6d5db" : "rgba(255,255,255,.08)"} ${1.4 * u}px, transparent ${1.6 * u}px)` : "none";
  return (
    <AbsoluteFill style={{ background: base }}>
      {rej !== "none" ? <AbsoluteFill style={{ backgroundImage: rej, backgroundSize: `${paso}px ${paso}px`, backgroundPosition: "center center" }} /> : null}
      <AbsoluteFill style={{ background: brillo }} />
      {T.grano ? <Grano f={f} nivel={T.grano} /> : null}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- el presentador (montaje limpio, sin gráficos)
// m_base: el plano del presentador tal como sale del montaje (trabajo/limpio/tNNN.mp4, enlazado en public/<slug>/limpio),
// movido por fotogramas clave: blur cut, encogido a tarjeta (Aleix), pantalla partida (Matt/Adrián), lavado a gris
// (Arnas), vuelta con asentamiento (camposgym). kf = [[f, {x, y, w, h, r, blur, sat, esc, op, gris}, "ease"], …] en
// fracción del cuadro (r en fracción del alto, blur en px a 1080p); "ease" es la curva HASTA ese fotograma clave.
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
  const filtro = [c.blur > 0.05 ? `blur(${(c.blur * u).toFixed(2)}px)` : "", c.sat < 0.999 ? `saturate(${c.sat.toFixed(3)})` : ""].join(" ").trim();
  const ax = it.ax ?? 0.5, ay = it.ay ?? 0.38;   // a dónde mira el zoom interior (la cara)
  const tarjeta = c.w < 0.999 || c.h < 0.999;
  return (
    <AbsoluteFill>
      {it.lienzo ? <Lienzo it={it} f={f} /> : null}
      <div style={{ position: "absolute", left: c.x * W, top: c.y * H, width: c.w * W, height: c.h * H, borderRadius: c.r * H, overflow: "hidden", opacity: c.op,
        boxShadow: tarjeta ? T.sombra : undefined, outline: tarjeta && T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined }}>
        <div style={{ position: "absolute", inset: 0, transform: `scale(${c.esc.toFixed(4)})`, transformOrigin: `${ax * 100}% ${ay * 100}%`, filter: filtro || undefined }}>
          {/* la tarjeta recorta el plano (no lo encoge): object-fit cover centrado en la cara */}
          <OffthreadVideo src={staticFile(it.src)} startFrom={it.desde ?? 0} muted
            style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${(it.cx ?? 0.5) * 100}% ${ay * 100}%` }} />
        </div>
        {c.gris > 0.001 ? <AbsoluteFill style={{ background: T.fondo, opacity: c.gris }} /> : null}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 4. texto palabra a palabra con blur-in
// ws = [[f, "palabra"], …] (fotograma en que se DICE cada palabra, relativo a f0; lo calcula paso3 de la alineación).
// clave = palabras en el acento. Cada palabra: 3 f, desenfoque 8 → 0; la frase sale entera con blur-fade de 6 f.
export const Palabras: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it);
  const clave = new Set((it.clave ?? []).map(norm)); const s = salida(f, dur, u, 6, 14);
  const tam = (it.tam ?? 0.048) * H;
  const lineas: [number, string][][] = []; let l: [number, string][] = [];
  (it.ws as [number, string][]).forEach(([fr, w]) => { if (w === "|") { lineas.push(l); l = []; } else l.push([fr, w]); }); lineas.push(l);
  return (
    <AbsoluteFill style={{ opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined }}>
      <div style={{ position: "absolute", left: W * (it.x ?? 0.5), top: H * (it.y ?? 0.8), transform: "translate(-50%, -50%)", width: W * (it.ancho ?? 0.8), textAlign: it.alinea ?? "center",
        fontFamily: it.familia === "titulos" ? F_ANCHA : F_TXT, fontWeight: it.peso ?? 800, fontSize: tam, lineHeight: 1.12, letterSpacing: `${it.tracking ?? -0.01}em`, color: colorDe(it, T), textShadow: sombraTexto(it, u) }}>
        {lineas.map((ln, i) => (
          <div key={i}>{ln.map(([fr, w], j) => {
            const a = entrada(f - fr, u, it.ent ?? 3, 8, 1);
            const k = clave.has(norm(w));
            const marca = k && (it.resalte === "marcador" || !acentoSeLee(it, T)) ? interpolate(f - fr, [0, 6], [0, 1], { ...CL, easing: E.quad_in_out }) : 0;
            return (
              <span key={j} style={{ display: "inline-block", marginRight: "0.26em", position: "relative", opacity: a.o, filter: a.blur > 0.05 ? `blur(${a.blur}px)` : undefined,
                color: k && it.resalte !== "marcador" && acentoSeLee(it, T) ? ACENTO : undefined }}>
                {marca ? <span style={{ position: "absolute", left: "-0.08em", right: "-0.08em", top: "0.12em", bottom: "0.04em", background: ACENTO, transform: `scaleX(${marca})`, transformOrigin: "0 50%", zIndex: -1, borderRadius: 0.06 * tam }} /> : null}
                <span style={{ position: "relative", color: marca ? "#0b0c10" : undefined }}>{w}</span>
              </span>
            );
          })}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 8. rótulo de palabra clave junto a la cabeza
// Dos niveles: «arriba» pequeño en el acento (sobretítulo, espaciado) y «texto» grande. Entra en 6 f (desenfoque 14,
// 0,94 → 1) unos 60–480 ms antes de su palabra; sale en 6 f. caja: "ninguna" | "oscura" | "clara" | "vidrio".
export const Rotulo: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it);
  const izq = (it.lado ?? "der") === "izq"; const grande = (it.tam ?? 0.13) * H;
  const caja = it.caja === "vidrio" && T.claro && it.sobre !== "presentador" ? "oscura" : (it.caja ?? "ninguna");      // el vidrio es para ir sobre el presentador
  const fondo = caja === "oscura" ? "rgba(12,12,16,.82)" : caja === "clara" ? "#FFFFFF" : caja === "vidrio" ? "rgba(255,255,255,.12)" : "transparent";
  const tinta = caja === "clara" ? "#0B0A12" : caja === "ninguna" ? colorDe(it, T) : "#FFFFFF";
  return (
    <div style={{ position: "absolute", top: H * (it.y ?? 0.42), [izq ? "left" : "right"]: W * (it.margen ?? 0.06), transform: "translateY(-50%)", maxWidth: W * (it.ancho ?? 0.42) } as React.CSSProperties}>
      <div style={{ ...vida(f, dur, u, it, 6, 14, 0.94), transformOrigin: izq ? "0% 50%" : "100% 50%", textAlign: izq ? "left" : "right",
        background: fondo, borderRadius: caja === "ninguna" ? 0 : 0.022 * H, padding: caja === "ninguna" ? 0 : `${0.028 * H}px ${0.034 * H}px`,
        border: caja === "vidrio" ? `${u}px solid rgba(255,255,255,.2)` : undefined, boxShadow: caja === "ninguna" ? undefined : T.sombra }}>
        {it.arriba ? <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: grande * 0.24, letterSpacing: "0.15em", textTransform: "uppercase", color: caja === "ninguna" ? sobretitulo(it, T) : caja === "clara" && lum(ACENTO) >= 0.45 ? "#6c6c72" : ACENTO, marginBottom: grande * 0.06, textShadow: caja === "ninguna" ? sombraTexto(it, u) : undefined }}>{it.arriba}</div> : null}
        <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: grande, lineHeight: 0.98, letterSpacing: "-0.01em", color: tinta, textShadow: caja === "ninguna" ? sombraTexto(it, u) : undefined, whiteSpace: "pre-line" }}><span style={it.acento ? (caja === "ninguna" ? enAcento(it, T) : { color: caja === "clara" && lum(ACENTO) >= 0.45 ? tinta : ACENTO }) : undefined}>{String(it.texto ?? "").replace(/\|/g, "\n")}</span></div>
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- 11. lista que se construye fila a fila
// filas = ["texto", …]; en = [f, …] (cuándo entra cada fila; paso3 las cuelga de su palabra, ~1 s antes). Cada fila en
// 5 f con desenfoque y 0,02 de desplazamiento; las anteriores bajan al 40 % (atenuar) o se quedan; check = casilla que
// se dibuja al entrar. numeros = 1., 2., 3.
export const Lista: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it);
  const filas: string[] = it.filas ?? []; const en: number[] = it.en ?? filas.map((_, i) => i * 8);
  const tam = (it.tam ?? (it.sobre === "presentador" ? 0.052 : 0.07)) * H; const s = salida(f, dur, u);
  const activa = en.filter((x) => f >= x).length - 1;
  return (
    <Zona it={it}>
      <div style={{ opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined, width: "fit-content", maxWidth: "88%" }}>
        {it.titulo ? <div style={{ ...vida(f, dur, u, it), fontFamily: F_TXT, fontWeight: 700, fontSize: tam * 0.42, letterSpacing: "0.15em", textTransform: "uppercase", color: sobretitulo(it, T), marginBottom: tam * 0.5 }}>{it.titulo}</div> : null}
        {filas.map((txt, i) => {
          const a = entrada(f - en[i], u, it.ent ?? 5, 10, 1, 0);
          const dx = (1 - a.o) * 0.02 * 1920 * u;
          const apaga = it.atenuar === false ? 1 : interpolate(f - (en[i + 1] ?? 1e9), [0, 6], [1, it.atenuar ?? 0.4], CL);
          const chk = interpolate(f - en[i] - 4, [0, 6], [0, 1], { ...CL, easing: E.cub_out });
          return (
            <div key={i} style={{ display: "flex", alignItems: "center", gap: tam * 0.45, marginBottom: tam * 0.38, opacity: a.o * apaga,
              filter: a.blur > 0.05 ? `blur(${a.blur}px)` : undefined, transform: `translateX(${dx}px)` }}>
              {it.check ? (
                <svg width={tam * 0.9} height={tam * 0.9} viewBox="0 0 24 24" style={{ flex: "none" }}>
                  <rect x="1.5" y="1.5" width="21" height="21" rx="6" fill={i <= activa ? ACENTO : "none"} stroke={i <= activa ? ACENTO : T.gris} strokeWidth="2" />
                  <path d="M6.5 12.5l3.6 3.6 7.4-8" fill="none" stroke={T.claro ? "#fff" : "#0b0c10"} strokeWidth="2.8" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - chk} />
                </svg>
              ) : it.numeros ? (
                <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: tam * 0.9, color: acentoSeLee(it, T) ? ACENTO : T.tinta, minWidth: tam * 1.1 }}>{i + 1}.</div>
              ) : (
                <div style={{ width: tam * 0.22, height: tam * 0.22, borderRadius: "50%", background: ACENTO, flex: "none" }} />
              )}
              <div style={{ fontFamily: F_TXT, fontWeight: it.peso ?? 800, fontSize: tam, lineHeight: 1.1, letterSpacing: "-0.01em", color: colorDe(it, T), textShadow: sombraTexto(it, u) }}>{txt}</div>
            </div>
          );
        })}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 15. cifra que cuenta
// desde → hasta en dur_f fotogramas (≈30) con ease-out expo, arrancando en 0 (paso3 la cuelga ~0,1–1 s antes de decirla).
// prefijo, sufijo, dec, etiqueta (debajo), tam. Idioma del vídeo para la coma decimal y los miles.
export const Cifra: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it);
  const p = interpolate(f, [0, it.dur_f ?? 30], [0, 1], { ...CL, easing: E.expo_out });
  const v = (it.desde ?? 0) + ((it.hasta ?? 0) - (it.desde ?? 0)) * p;
  const loc = it.idioma === "en" ? "en-US" : "es-ES";
  const txt = (it.prefijo ?? "") + v.toLocaleString(loc, { minimumFractionDigits: it.dec ?? 0, maximumFractionDigits: it.dec ?? 0, useGrouping: (it.hasta ?? 0) >= 10000 }) + (it.sufijo ?? "");
  const tam = (it.tam ?? 0.22) * H;
  return (
    <Zona it={it} style={{ flexDirection: "column" }}>
      <div style={{ ...vida(f, dur, u, it, 6, 10, 0.96), textAlign: "center" }}>
        {it.arriba ? <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: tam * 0.16, letterSpacing: "0.15em", textTransform: "uppercase", color: sobretitulo(it, T), marginBottom: tam * 0.04 }}>{it.arriba}</div> : null}
        <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: tam, lineHeight: 1, letterSpacing: "-0.02em", color: colorDe(it, T), fontVariantNumeric: "tabular-nums", textShadow: sombraTexto(it, u) }}><span style={it.color === "tinta" ? undefined : enAcento(it, T)}>{txt}</span></div>
        {it.etiqueta ? <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: tam * 0.2, color: colorDe(it, T), marginTop: tam * 0.08, textShadow: sombraTexto(it, u) }}>{it.etiqueta}</div> : null}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 3 + 2 + 7 + 16. captura en panel con cámara virtual
// img (public/), iw/ih (tamaño de la imagen; los pone paso3), alto (fracción del cuadro, 0,6–0,98), marco: "panel" |
// "navegador" (barra con tres puntos) | "movil". La cámara: deriva lenta (deriva %/s, 1,5 de serie) y zooms = [[f, [x0,
// y0, x1, y1]]] a la zona que se nombra (fracción de la imagen) en 15 f ease-in-out; [f, null] vuelve al plano entero.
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
  const camara = (zona: number[] | null) => { if (!zona) return { s: 1, cx: 0.5, cy: 0.5 }; const s = Math.min(1 / (zona[2] - zona[0]), 1 / (zona[3] - zona[1])) * (it.aire ?? 0.82); return { s: Math.max(s, 1), cx: (zona[0] + zona[2]) / 2, cy: (zona[1] + zona[3]) / 2 }; };
  let i = 0; while (i + 1 < zs.length && f >= zs[i + 1][0]) i++;
  const prev = camara(i > 0 ? zs[i - 1][1] : null), cur = camara(zs[i][1]);
  const pz = i > 0 ? interpolate(f - zs[i][0], [0, it.zoom_f ?? 15], [0, 1], { ...CL, easing: E.in_out }) : 1;
  const tDer = Math.max(0, f - zs[i][0] - (i > 0 ? (it.zoom_f ?? 15) : 0)) / 30;
  const s = (prev.s + (cur.s - prev.s) * pz) * (1 + ((it.deriva ?? 1.5) / 100) * tDer);
  const cx = prev.cx + (cur.cx - prev.cx) * pz, cy = prev.cy + (cur.cy - prev.cy) * pz;
  // traslación para que (cx, cy) quede en el centro, sin enseñar fuera de la imagen
  const lim = (c: number) => Math.min(Math.max(c, 0.5 / s), 1 - 0.5 / s);
  // el origen de la escala es el punto de mira: para llevarlo al centro basta trasladar (0,5 − c) del panel (sin × s)
  const tx = (0.5 - lim(cx)) * pw, ty = (0.5 - lim(cy)) * (ph - barra);
  const marcas: Marca[] = it.marcas ?? [];
  const radio = (it.radio ?? 0.018) * H;
  return (
    <div style={{ position: "absolute", left: z.x + (z.w - pw) / 2, top: z.y + (z.h - ph) / 2, width: pw, height: ph, ...vida(f, dur, u, it, 5, 8, 0.9) }}>
      <div style={{ position: "absolute", inset: 0, borderRadius: radio, overflow: "hidden", background: T.panel, boxShadow: T.sombra, outline: T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined }}>
        {barra ? (
          <div style={{ height: barra, background: T.claro ? "#F1F0F4" : "#1B1A1D", display: "flex", alignItems: "center", gap: barra * 0.22, paddingLeft: barra * 0.45 }}>
            {["#ff5f57", "#febc2e", "#28c840"].map((c) => <div key={c} style={{ width: barra * 0.26, height: barra * 0.26, borderRadius: "50%", background: c }} />)}
            {it.url ? <div style={{ marginLeft: barra * 0.6, height: barra * 0.58, flex: 1, maxWidth: "55%", borderRadius: barra, background: T.claro ? "#fff" : "#2a292d", fontFamily: F_TXT, fontWeight: 600, fontSize: barra * 0.3, color: T.gris, display: "flex", alignItems: "center", paddingLeft: barra * 0.4 }}>{it.url}</div> : null}
          </div>
        ) : null}
        <div style={{ position: "relative", width: pw, height: ph - barra, overflow: "hidden" }}>
          <div style={{ position: "absolute", inset: 0, transform: `translate(${tx}px, ${ty}px) scale(${s})`, transformOrigin: `${lim(cx) * 100}% ${lim(cy) * 100}%` }}>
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
  if (tipo === "marcador") {     // Arnas A15: barrido de izquierda a derecha en 6 f inOut(quad), amarillo debajo del texto
    const p = interpolate(f, [0, 6], [0, 1], { ...CL, easing: E.quad_in_out });
    return <div style={{ position: "absolute", left: L, top: T0, width: A, height: Al, background: ACENTO, opacity: 0.55, mixBlendMode: "multiply", transform: `scaleX(${p})`, transformOrigin: "0 50%", borderRadius: 4 * u }} />;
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
// src (vídeo en public/, ya recortado y revelado por motion_prep.py), vertical o no; fondo = el mismo clip desenfocado
// 50 px y oscurecido al 0,45; la tarjeta con radio 24, entra en 6 f subiendo 20 px con desenfoque 8 (camposgym S07).
// pip: true → en vez de a pantalla completa, tarjeta pequeña arriba a la derecha (Arnas A13).
export const Clip: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it);
  const vw = it.vw ?? 1080, vh = it.vh ?? 1920; const asp = vw / vh;
  const pip = !!it.pip; const ch = pip ? 0.36 * H : (it.alto ?? 0.86) * H; const cw = ch * asp;
  const x = pip ? W * 0.965 - cw : (W - cw) / 2, y = pip ? H * 0.06 : (H - ch) / 2;
  const v = <OffthreadVideo src={staticFile(it.src)} muted startFrom={it.desde ?? 0} style={{ width: "100%", height: "100%", objectFit: "cover" }} />;
  return (
    <AbsoluteFill>
      {pip ? null : <AbsoluteFill style={{ filter: `blur(${50 * u}px) brightness(.45)`, transform: "scale(1.15)" }}>{v}</AbsoluteFill>}
      <div style={{ position: "absolute", left: x, top: y, width: cw, height: ch, borderRadius: (pip ? 0.022 : 0.022) * H, overflow: "hidden", boxShadow: T.sombra,
        border: pip ? `${8 * u}px solid #18171c` : undefined, ...vida(f, dur, u, it, pip ? 4 : 6, 8, 1, 20) }}>{v}</div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 9. iconos que nacen (con rebote: es su excepción)
// iconos = [{img: "public/…png" | emoji: "💪", txt: "Proteína"}, …]; en = [f, …] escalonados (4 f de serie).
// rebote: 0 → blur-in sin rebote (Adrián); 0,08–0,35 → spring con sobrepaso (camposgym, Aleix). baldosa: true → cada
// icono en una baldosa redondeada del tema.
export const Iconos: React.FC<{ it: Item; f: number; dur: number; fps: number }> = ({ it, f, dur, fps }) => {
  const { H, u } = useU(); const T = tema(it); const xs: Item[] = it.iconos ?? [];
  const en: number[] = it.en ?? xs.map((_, i) => i * 4); const tam = (it.tam ?? 0.18) * H; const s = salida(f, dur, u);
  return (
    <Zona it={it}>
      <div style={{ display: "flex", gap: tam * 0.28, opacity: s.o, filter: s.blur > 0.05 ? `blur(${s.blur}px)` : undefined, alignItems: "flex-start" }}>
        {xs.map((ic, i) => {
          const g = f - en[i]; const reb = it.rebote ?? 0.12;
          const a = reb ? { o: interpolate(g, [0, 3], [0, 1], CL), blur: interpolate(g, [0, 4], [8, 0], CL) * u, s: muelle(g, fps, reb), y: 0 } : entrada(g, u, 8, 18, 0.46);
          return (
            <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: tam * 0.1, ...estilo(a) }}>
              <div style={{ width: tam, height: tam, borderRadius: tam * 0.24, display: "flex", alignItems: "center", justifyContent: "center",
                background: it.baldosa === false ? "transparent" : T.panel, boxShadow: it.baldosa === false ? undefined : T.sombra, outline: it.baldosa !== false && T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined }}>
                {ic.img ? <Img src={staticFile(ic.img)} style={{ width: "74%", height: "74%", objectFit: "contain" }} /> : <div style={{ fontSize: tam * 0.56, lineHeight: 1 }}>{ic.emoji}</div>}
              </div>
              {ic.txt ? <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: tam * 0.17, color: colorDe(it, T), textShadow: sombraTexto(it, u), textAlign: "center", maxWidth: tam * 1.4 }}>{ic.txt}</div> : null}
            </div>
          );
        })}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 10. texto tecleado (chat, prompt, buscador)
// caja con blur-in de 6 f y el texto que se escribe en lineal a cps caracteres/s (30 de serie; 15 lento, 80 código);
// cursor que parpadea (15 f encendido / 15 apagado); boton: el botón de enviar se enciende al acabar.
export const Tecleo: React.FC<{ it: Item; f: number; dur: number; fps: number }> = ({ it, f, dur, fps }) => {
  const { W, H, u } = useU(); const T = tema(it); const txt = String(it.texto ?? "");
  const desde = it.empieza ?? 8; const n = Math.max(0, Math.min(txt.length, Math.floor(((f - desde) / fps) * (it.cps ?? 30))));
  const acabado = n >= txt.length; const cursor = !acabado || Math.floor(f / 15) % 2 === 0;
  const tam = (it.tam ?? 0.042) * H;
  return (
    <Zona it={it}>
      <div style={{ ...vida(f, dur, u, it, 6, 12, 0.94), width: W * (it.ancho ?? 0.6), minHeight: tam * 2.3, borderRadius: tam * 1.2, background: T.claro ? "#FFFFFF" : "#1B1A1D",
        border: `${u}px solid ${T.claro ? "#E4E3E8" : "#3a393e"}`, boxShadow: T.sombra, display: "flex", alignItems: "center", padding: `${tam * 0.5}px ${tam * 0.8}px`, gap: tam * 0.5 }}>
        <div style={{ flex: 1, fontFamily: it.mono ? "ui-monospace, Menlo, monospace" : F_TXT, fontWeight: 600, fontSize: tam, color: T.claro ? "#0B0A12" : "#F2F2F5", whiteSpace: "pre-wrap" }}>
          {txt.slice(0, n)}<span style={{ opacity: cursor ? 1 : 0, color: ACENTO }}>▍</span>
        </div>
        {it.boton !== false ? <div style={{ width: tam * 1.4, height: tam * 1.4, borderRadius: "50%", background: acabado ? ACENTO : (T.claro ? "#E4E3E8" : "#3a393e"), flex: "none", display: "flex", alignItems: "center", justifyContent: "center" }}>
          <svg width={tam * 0.7} height={tam * 0.7} viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke={acabado ? "#0b0c10" : "#fff"} strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" /></svg>
        </div> : null}
      </div>
    </Zona>
  );
};

// ---------------------------------------------------------------- 17. tarjeta de capítulo o de puesto
// Número grande (≈0,22 del alto) en el acento + título; entra en 4 f con desenfoque 12; la línea se dibuja en 3 f.
// El número entra en "num_en" (Aleix: 23 f después del corte, con el golpe; 0 = a la vez). puntos: n de total.
export const Capitulo: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const T = tema(it); const num = it.num_en ?? 0;
  const a = vida(f, dur, u, it, 4, 12, 0.96); const an = estilo(entrada(f - num, u, 4, 12, 1.25), salida(f, dur, u));
  const linea = interpolate(f - 2, [0, 3], [0, 1], CL);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 0.04 * H }}>
        <div style={{ ...an, fontFamily: F_ANCHA, fontWeight: 800, fontSize: (it.tam ?? 0.26) * H, lineHeight: 0.9, ...enAcento(it, T), fontStyle: it.cursiva ? "italic" : undefined }}>{it.n}{it.punto ? <span style={{ color: T.tinta }}>.</span> : null}</div>
        <div style={a}>
          {it.arriba ? <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: 0.03 * H, letterSpacing: "0.15em", textTransform: "uppercase", color: T.gris }}>{it.arriba}</div> : null}
          <div style={{ width: 0.06 * W * linea, height: 0.005 * H, background: ACENTO, margin: `${0.012 * H}px 0` }} />
          <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: 0.075 * H, lineHeight: 1, color: T.tinta, maxWidth: 0.5 * W, whiteSpace: "pre-line" }}>{String(it.titulo ?? "").replace(/\|/g, "\n")}</div>
          {it.de ? <div style={{ display: "flex", gap: 0.008 * H, marginTop: 0.02 * H }}>{Array.from({ length: it.de }, (_, i) => <div key={i} style={{ width: 0.012 * H, height: 0.012 * H, borderRadius: "50%", background: i < it.n ? ACENTO : T.gris, opacity: i < it.n ? 1 : 0.45 }} />)}</div> : null}
        </div>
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
      <div style={{ opacity: Math.min(1, p * 2) * salida(f, dur, u).o, transform: `scale(${(it.s0 ?? 1.6) + (1 - (it.s0 ?? 1.6)) * p})`, filter: p < 1 ? `blur(${(1 - p) * 10 * u}px)` : undefined,
        fontFamily: F_ANCHA, fontWeight: 800, fontSize: (it.tam ?? 0.26) * H, lineHeight: 0.95, letterSpacing: "-0.02em", textAlign: "center", color: colorDe(it, T), textShadow: sombraTexto(it, u), whiteSpace: "pre-line" }}>
        <span style={it.acento === false ? undefined : enAcento(it, T)}>{String(it.texto ?? "").replace(/\|/g, "\n")}</span>
      </div>
    </Zona>
  );
};
export const Sello: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU();
  const p = interpolate(f, [0, 3], [0, 1], { ...CL, easing: E.in }); const col = it.color ?? ACENTO; const tam = (it.tam ?? 0.08) * H;
  return (
    <div style={{ position: "absolute", left: W * (it.x ?? 0.5), top: H * (it.y ?? 0.5), transform: `translate(-50%, -50%) rotate(${it.giro ?? -8}deg) scale(${1.55 - 0.55 * p})`, opacity: Math.min(1, p * 1.5) * salida(f, dur, u).o,
      border: `${0.008 * H}px solid ${col}`, borderRadius: 0.014 * H, padding: `${tam * 0.18}px ${tam * 0.45}px`, fontFamily: F_ANCHA, fontWeight: 800, fontSize: tam, letterSpacing: "0.04em", textTransform: "uppercase", color: col, whiteSpace: "nowrap" }}>
      {it.texto}
    </div>
  );
};

// ---------------------------------------------------------------- 14 + 25. píldoras y CTA
export const Pildoras: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { H, u } = useU(); const T = tema(it); const xs: string[] = it.pildoras ?? []; const en: number[] = it.en ?? xs.map((_, i) => i * 5);
  const tam = (it.tam ?? 0.045) * H; const activa: number = it.activa ?? -1;
  return (
    <Zona it={it}>
      <div style={{ display: "flex", gap: tam * 0.35, flexWrap: "wrap", justifyContent: "center", maxWidth: "90%" }}>
        {xs.map((p, i) => (
          <div key={i} style={{ ...vida(f - en[i], dur - en[i], u, it, 5, 12, 0.92), height: tam * 1.6, padding: `0 ${tam * 0.7}px`, borderRadius: tam, display: "flex", alignItems: "center",
            background: i === activa ? ACENTO : (T.claro ? "#14141C" : "rgba(255,255,255,.1)"), border: i === activa || T.claro ? undefined : `${u}px solid rgba(255,255,255,.18)`,
            fontFamily: F_TXT, fontWeight: 700, fontSize: tam * 0.72, color: i === activa ? "#0b0c10" : "#F2F2F5", whiteSpace: "nowrap" }}>{p}</div>
        ))}
      </div>
    </Zona>
  );
};
export const Cta: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { W, H, u } = useU(); const tam = (it.tam ?? 0.08) * H;
  return (
    <div style={{ position: "absolute", left: W / 2, bottom: H * 0.07, transform: "translateX(-50%)" }}>
      <div style={{ ...vida(f, dur, u, it, 6, 12, 0.94, 14), height: tam, padding: `0 ${tam * 0.55}px`, borderRadius: tam, background: "rgba(14,14,18,.88)", border: `${u}px solid rgba(255,255,255,.18)`,
        display: "flex", alignItems: "center", gap: tam * 0.25, fontFamily: F_TXT, fontWeight: 700, fontSize: tam * 0.36, color: "#F2F2F5", whiteSpace: "nowrap" }}>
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
      <div style={{ ...vida(f - i * 6, dur - i * 6, u, it, 6, 12, 0.94), width: 0.3 * W, padding: 0.04 * H, borderRadius: 0.024 * H, background: T.panel, boxShadow: T.sombra,
        outline: gana && k ? `${0.004 * H * k}px solid ${ACENTO}` : T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined, opacity: pierde ? 1 - 0.5 * k : undefined, textAlign: "center" }}>
        <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: 0.034 * H, color: T.gris, textTransform: "uppercase", letterSpacing: "0.12em" }}>{x.titulo}</div>
        <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: 0.12 * H, color: gana && (!T.claro || lum(ACENTO) < 0.45) ? ACENTO : T.panelTinta, margin: `${0.01 * H}px 0` }}>{x.valor}</div>
        {x.nota ? <div style={{ fontFamily: F_TXT, fontWeight: 600, fontSize: 0.03 * H, color: T.panelTinta }}>{x.nota}</div> : null}
      </div>
    );
  };
  return (
    <Zona it={it}>
      <div style={{ display: "flex", alignItems: "center", gap: 0.03 * W }}>
        {tarjeta(it.a ?? {}, 0)}
        <div style={{ ...vida(f - 3, dur - 3, u, it, 5, 10, 0.9), fontFamily: F_ANCHA, fontWeight: 800, fontSize: 0.05 * H, color: T.gris }}>{it.vs ?? "VS"}</div>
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
              <div style={{ ...estilo(entrada(f - en[i], u, 6, 12, 0.9)), width: nw, padding: `${0.03 * H}px ${0.02 * H}px`, borderRadius: 0.02 * H, background: T.panel, boxShadow: T.sombra,
                outline: T.borde !== "transparent" ? `${u}px solid ${T.borde}` : undefined, textAlign: "center", fontFamily: F_TXT, fontWeight: 800, fontSize: 0.042 * H, color: T.panelTinta }}>{n}</div>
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
          const p = interpolate(f - en[i], [0, it.llenado_f ?? 24], [0, 1], { ...CL, easing: E.cub_out }); const a = entrada(f - en[i], u, 5, 10, 1);
          return (
            <div key={i} style={{ marginBottom: 0.035 * H, opacity: a.o, filter: a.blur > 0.05 ? `blur(${a.blur}px)` : undefined }}>
              <div style={{ display: "flex", justifyContent: "space-between", fontFamily: F_TXT, fontWeight: 700, fontSize: 0.036 * H, color: colorDe(it, T), marginBottom: 0.01 * H }}>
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
    <div style={{ position: "absolute", left: W * (it.x ?? 0.07), top: H * (it.y ?? 0.1), maxWidth: W * 0.8, ...vida(f, dur, u, it, 6, 12, 0.96), transformOrigin: "0 0" }}>
      {it.arriba ? <div style={{ fontFamily: F_TXT, fontWeight: 700, fontSize: 0.028 * H, letterSpacing: "0.15em", textTransform: "uppercase", color: sobretitulo(it, T), marginBottom: 0.01 * H }}>{it.arriba}</div> : null}
      <div style={{ fontFamily: F_ANCHA, fontWeight: 800, fontSize: (it.tam ?? 0.075) * H, lineHeight: 1.02, letterSpacing: "-0.015em", color: colorDe(it, T), textShadow: sombraTexto(it, u) }}>
        {String(it.texto ?? "").split(" ").map((w, i) => <React.Fragment key={i}><span style={(it.clave ?? []).map(norm).includes(norm(w)) ? enAcento(it, T) : undefined}>{w}</span>{" "}</React.Fragment>)}
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- despachador
export const TIPOS_MOTION = new Set(["m_lienzo", "m_base", "m_palabras", "m_rotulo", "m_lista", "m_cifra", "m_captura", "m_clip", "m_iconos", "m_tecleo", "m_capitulo",
  "m_slam", "m_sello", "m_pildoras", "m_cta", "m_comparacion", "m_diagrama", "m_barras", "m_titular"]);
export const PiezaMotion: React.FC<{ it: Item; f: number; dur: number }> = ({ it, f, dur }) => {
  const { fps } = useVideoConfig();
  switch (it.t) {
    case "m_lienzo": return <Lienzo it={it} f={f} />;
    case "m_base": return <Base it={it} f={f} />;
    case "m_palabras": return <Palabras it={it} f={f} dur={dur} />;
    case "m_rotulo": return <Rotulo it={it} f={f} dur={dur} />;
    case "m_lista": return <Lista it={it} f={f} dur={dur} />;
    case "m_cifra": return <Cifra it={it} f={f} dur={dur} />;
    case "m_captura": return <Captura it={it} f={f} dur={dur} />;
    case "m_clip": return <Clip it={it} f={f} dur={dur} />;
    case "m_iconos": return <Iconos it={it} f={f} dur={dur} fps={fps} />;
    case "m_tecleo": return <Tecleo it={it} f={f} dur={dur} fps={fps} />;
    case "m_capitulo": return <Capitulo it={it} f={f} dur={dur} />;
    case "m_slam": return <Slam it={it} f={f} dur={dur} />;
    case "m_sello": return <Sello it={it} f={f} dur={dur} />;
    case "m_pildoras": return <Pildoras it={it} f={f} dur={dur} />;
    case "m_cta": return <Cta it={it} f={f} dur={dur} />;
    case "m_comparacion": return <Comparacion it={it} f={f} dur={dur} />;
    case "m_diagrama": return <Diagrama it={it} f={f} dur={dur} />;
    case "m_barras": return <Barras it={it} f={f} dur={dur} />;
    case "m_titular": return <Titular it={it} f={f} dur={dur} />;
    default: return null;
  }
};
