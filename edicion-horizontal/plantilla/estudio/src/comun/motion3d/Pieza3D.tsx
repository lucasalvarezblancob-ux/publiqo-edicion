// Pieza «3d» del estilo motion: escena 3D de paneles de vidrio con la cámara que salta de uno a otro en sus palabras.
// Qué es cada cosa: escena.ts (dónde está todo en cada fotograma), Mundo.tsx (lo 3D), aquí la capa HTML (títulos y
// cifras, nítidos: sin bloom ni tone mapping) y el lienzo. En plan.py (motion.md § 5, «3d»):
//   (ancla, s, "3d", {"escenas": [{"etiqueta": "PASO 01", "titulo": "NADAR", "cifra": 1.9, "unidad": "KM", "grafico": "ondas"}, …],
//                     "en": [None, "bici", "correr"], "cierre": {"titulo": "IRONMAN 70.3", "sub": "MALLORCA · 8 MAYO 2027", "pildora": "…"},
//                     "confeti": True})
// Va sobre el LIENZO de su bloque (transparente: el mismo fondo que las demás piezas, con los colores de su tema) dentro de
// un BLOQUE «pantalla» o, mejor si dura, «tarjeta» (él queda en su tarjeta por encima y la escena se encaja en la zona
// libre); fuera de un bloque, motion_plan.py le pone su lienzo. Con "fondo": "escena", el fondo de la demo, opaco. La renderiza la GPU: paso4_render.py pasa --gl=angle si hay alguna.
import { ThreeCanvas } from "@remotion/three";
import React, { useMemo } from "react";
import { AbsoluteFill, Easing, interpolate, spring, useVideoConfig } from "remotion";
import * as THREE from "three";
import { ACENTO } from "../marca";
import { F_ANCHA, F_TXT } from "../fuentes";
import { plan3d, Plan3D, FOV } from "./escena";
import { Confeti, Cupula, Entorno, Estilo3D, Paneles, Paralaje, PostFX, Tubo } from "./Mundo";

type Item = Record<string, any>;
// colores del tema del bloque (Motion.tsx TEMAS) y si el acento se lee sobre él (si no, va en tinta sobre una franja del acento)
export type Colores3D = { claro: boolean; tinta: string; gris: string; panelTinta: string; fondo: string; seLee: boolean };
const CL = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const SOMBRA = "0 6px 40px rgba(0,0,0,0.45), 0 2px 8px rgba(0,0,0,0.35)";
const SALE = Easing.bezier(0.16, 1, 0.3, 1);
// ancho real de un texto en px (canvas, con la fuente ya cargada): cada creador tiene su letra y una estimación por letras
// no sirve (con Unbounded, «IRONMAN 70.3» se salía del cuadro por los dos lados)
let lienzoMedida: CanvasRenderingContext2D | null = null;
export const ancho = (texto: string, familia: string, peso: number | string, px: number, espaciado = 0) => {
  lienzoMedida = lienzoMedida ?? document.createElement("canvas").getContext("2d");
  if (!lienzoMedida) return texto.length * px * 0.6;
  lienzoMedida.font = `${peso} ${px}px ${familia}`;
  return lienzoMedida.measureText(texto).width + espaciado * px * texto.length;
};
// una mayúscula de esa letra, en em: cuánto mide su tinta y a qué altura cae la línea base respecto al centro de la línea
export const mayuscula = (familia: string, peso: number | string) => {
  ancho("H", familia, peso, 200); const m = lienzoMedida?.measureText("H");
  return m && m.actualBoundingBoxAscent ? { alto: m.actualBoundingBoxAscent / 200, base: (m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 400 } : { alto: 0.73, base: 0.36 };
};
// el tamaño que llena como mucho `maximo` px de ancho, sin pasar de `tope`
const cabe = (texto: string, familia: string, peso: number | string, tope: number, maximo: number, espaciado = 0) =>
  Math.min(tope, (tope * maximo) / Math.max(1, ancho(texto, familia, peso, tope, espaciado)));

const Escena3D: React.FC<{ P: Plan3D; t: number; frame: number; W: number; H: number; acento: string; E: Estilo3D }> = ({ P, t, frame, W, H, acento, E }) => {
  const escena = E.fondo === "escena";
  const cam = useMemo(() => new THREE.PerspectiveCamera(FOV, W / H, 0.1, 1200), [W, H]);
  P.camaraThree(P.camara(t), cam);
  return (
    <>
      <Entorno />
      {escena ? <Cupula t={t} P={P} /> : null}
      {escena ? <Paralaje t={t} P={P} acento={acento} /> : null}
      <Tubo t={t} P={P} acento={E.linea} />
      <Paneles t={t} P={P} acento={acento} E={E} />
      <Confeti t={t} P={P} acento={acento} />
      <PostFX camera={cam} width={W} height={H} frame={frame} blur={P.vectorBlur(t)} alfa={!escena} bloom={!E.claro} />
    </>
  );
};

// título de cada escena (arriba a la izquierda de su zona): etiqueta con raya en el acento + palabra grande que sube tras una máscara
const Titulo: React.FC<{ P: Plan3D; i: number; t: number; W: number; H: number; acento: string; C: Colores3D; sombra: string | undefined }> = ({ P, i, t, W, H, acento, C, sombra }) => {
  const cEtq = C.seLee ? acento : C.gris;
  const e = P.escenas[i]; if (!e.titulo && !e.etiqueta) return null;
  const { ini, fin } = P.ESC[i];
  const t0 = i === 0 ? -0.12 : ini - 0.05, tSal = i === P.n - 1 ? Math.min(fin, P.tCierre) - 0.12 : fin - 0.12;      // el primero ya se ve en el fotograma 0
  if (t < t0 - 0.1 || t > tSal + 0.35) return null;
  const entra = (d: number) => interpolate(t, [t0 + d, t0 + d + 0.55], [0, 1], { ...CL, easing: SALE });
  const sale = interpolate(t, [tSal, tSal + 0.22], [0, 1], { ...CL, easing: Easing.in(Easing.cubic) });
  const a = entra(0), b = entra(0.08), u = (H / 1080) * P.kz;
  const x0 = P.lleno ? 0.069 : P.zona[0] + 0.02, y0 = P.lleno ? 0.096 : P.zona[1] + 0.03;
  const tamT = cabe(String(e.titulo ?? ""), F_ANCHA, 400, 220 * u, ((P.lleno ? 0.93 : P.zona[2] - 0.02) - x0) * W, 0.01);
  return (
    <div style={{ position: "absolute", left: x0 * W, top: y0 * H, opacity: 1 - sale, transform: `translateX(${-60 * u * sale}px)`, filter: `blur(${sale * 10 * u}px)` }}>
      {e.etiqueta ? (
        <div style={{ display: "flex", alignItems: "center", gap: 18 * u, opacity: a, transform: `translateX(${(1 - a) * -40 * u}px)` }}>
          <div style={{ width: 54 * u * a, height: 5 * u, background: C.seLee ? acento : C.tinta, borderRadius: 3 * u }} />
          <div style={{ fontFamily: F_TXT, fontWeight: 800, fontSize: 34 * u, letterSpacing: "0.34em", color: cEtq, textShadow: sombra }}>{e.etiqueta}</div>
        </div>
      ) : null}
      {e.titulo ? (
        <div style={{ overflow: "hidden", paddingTop: 6 * u, paddingBottom: 10 * u, marginTop: 4 * u }}>
          <div style={{ fontFamily: F_ANCHA, fontSize: tamT, lineHeight: 0.98, color: C.tinta, letterSpacing: "0.01em", transform: `translateY(${(1 - b) * 105}%)`, textShadow: sombra, whiteSpace: "nowrap" }}>{e.titulo}</div>
        </div>
      ) : null}
    </div>
  );
};

// la cifra, pegada al panel: su punto 3D proyectado con la MISMA cámara que el 3D, y escalada con la distancia
const Cifra: React.FC<{ P: Plan3D; i: number; t: number; acento: string; C: Colores3D }> = ({ P, i, t, acento, C }) => {
  const e = P.escenas[i], texto = P.textoCifra(i, t); if (!texto) return null;
  const p = P.PANELES[i], g = e.grafico ?? "ninguno", ult = i === P.n - 1;
  const t0 = P.tramo(i)[0] - 0.12, tFin = ult ? (P.tCierre < P.dur ? P.tCierre + 0.35 : P.dur + 1) : P.ESC[i].fin - 0.05;
  const op = interpolate(t, [t0, t0 + 0.3, tFin - 0.18, tFin], [0, 1, 1, 0], CL);
  if (op <= 0) return null;
  // dónde y cómo de grande, según el gráfico del panel (las medidas de la demo, en fracciones del panel de 5 × 3)
  const [lx, ly, alto0, ancho] = g === "anillo" ? [p.w * 0.176, p.h * 0.007, p.h * 0.22, p.w * 0.55] : g === "ondas" ? [0, p.h * 0.167, p.h * 0.247, p.w * 0.86]
    : g === "linea" ? [0, p.h * 0.22, p.h * 0.247, p.w * 0.86] : [0, p.h * 0.033, p.h * (p.w > 6 ? 0.372 : 0.3), p.w * 0.86];
  const largo = String(P.textoCifra(i, 1e9)).length * 0.6 + (e.unidad ? 0.42 * (0.28 + 0.62 * e.unidad.length) : 0);      // ancho en «em» del texto entero (con la cifra final)
  const alto = Math.min(alto0, ancho / Math.max(1, largo));
  const pose = P.posePanel(i, t);
  const pr = P.proyectar(new THREE.Vector3(lx, ly, 0.17).applyMatrix4(pose.matriz), P.camara(t));
  if (!pr.delante) return null;
  const yaw = THREE.MathUtils.radToDeg(pose.rot.y - p.yaw);
  return (
    <div style={{ position: "absolute", left: pr.x, top: pr.y, transform: `translate(-50%, -50%) perspective(1400px) rotateY(${yaw * 0.6}deg)`, opacity: op, whiteSpace: "nowrap",
      fontFamily: F_TXT, fontWeight: 800, fontSize: alto * pr.escala * pose.esc, lineHeight: 1, color: C.claro ? C.panelTinta : "#ffffff", letterSpacing: "-0.02em", fontVariantNumeric: "tabular-nums", textShadow: C.claro ? undefined : "0 4px 30px rgba(0,0,0,0.35)" }}>
      {texto}
      {e.unidad ? <span style={{ fontSize: "0.42em", marginLeft: "0.28em", letterSpacing: "0.06em", verticalAlign: "0.12em",
        ...(C.seLee || !C.claro ? { color: acento } : { color: C.panelTinta, background: acento, padding: "0.05em 0.22em 0.02em", borderRadius: "0.12em" }) }}>{e.unidad}</span> : null}
    </div>
  );
};

// cierre: velo, título en el acento, subtítulo y píldora de vidrio, centrados en la zona
const Cierre: React.FC<{ P: Plan3D; it: Item; t: number; fps: number; W: number; H: number; acento: string; C: Colores3D; sombra: string | undefined }> = ({ P, it, t, fps, W, H, acento, C, sombra }) => {
  const c = it.cierre; if (!c) return null;
  const velo = interpolate(t, [P.tCierre + 0.3, P.tCierre + 1.1], [0, 1], CL);
  if (velo <= 0) return null;
  const tt = P.tCierre + 0.75, u = (H / 1080) * P.kz;
  const a = interpolate(t, [tt, tt + 0.7], [0, 1], { ...CL, easing: SALE }), b = interpolate(t, [tt + 0.25, tt + 0.85], [0, 1], { ...CL, easing: SALE });
  const pil = spring({ frame: (t - (tt + 0.5)) * fps, fps, config: { damping: 11, stiffness: 140, mass: 0.7 } });
  const deriva = interpolate(t, [tt, tt + 6], [1, 1.035], CL);
  const wz = (P.lleno ? 0.88 : P.zona[2] - P.zona[0]) * W;
  const tam = cabe(String(c.titulo ?? ""), F_ANCHA, 400, 268 * u, wz * 0.92, 0.02);      // el título del cierre cabe en su zona
  const tamSub = cabe(String(c.sub ?? ""), F_TXT, 800, 54 * u, wz * 0.9, 0.2);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: velo, background: `radial-gradient(ellipse 62% 58% at ${P.zc[0] * 100}% ${P.zc[1] * 100}%, ${C.claro ? `${C.fondo}e6 0%, ${C.fondo}b3 55%, ${C.fondo}66 100%` : "rgba(3,3,10,0.72) 0%, rgba(3,3,10,0.5) 55%, rgba(3,3,10,0.28) 100%"})` }} />
      <div style={{ position: "absolute", left: (P.lleno ? 0 : P.zona[0]) * W, width: (P.lleno ? 1 : P.zona[2] - P.zona[0]) * W, top: 0, height: H, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", transform: `scale(${deriva})` }}>
        {c.titulo ? (
          <div style={{ fontFamily: F_ANCHA, fontSize: tam, lineHeight: 1, color: C.seLee ? acento : C.tinta, letterSpacing: `${0.02 + (1 - a) * 0.08}em`, opacity: a, whiteSpace: "nowrap",
            transform: `translateY(${(1 - a) * 30 * u}px) scale(${1.06 - 0.06 * a})`, filter: `blur(${(1 - a) * 14 * u}px)`, textShadow: C.claro ? undefined : "0 0 60px rgba(0,0,0,0.35), 0 8px 40px rgba(0,0,0,0.5)" }}>{c.titulo}</div>
        ) : null}
        {c.sub ? (
          <div style={{ marginTop: 14 * u, fontFamily: F_TXT, fontWeight: 800, fontSize: tamSub, letterSpacing: "0.2em", paddingLeft: "0.2em", color: C.tinta, opacity: b, transform: `translateY(${(1 - b) * 24 * u}px)`, textShadow: sombra, whiteSpace: "nowrap" }}>{c.sub}</div>
        ) : null}
        {c.pildora ? (
          <div style={{ marginTop: 44 * u, display: "flex", alignItems: "center", gap: 16 * u, padding: `${16 * u}px ${36 * u}px ${16 * u}px ${30 * u}px`, borderRadius: 999,
            ...(C.claro ? { background: "#ffffff", boxShadow: "0 12px 40px rgba(40,30,80,.14)" }
              : { background: "linear-gradient(180deg, rgba(255,255,255,0.16), rgba(255,255,255,0.06))", border: `${1.5 * u}px solid rgba(255,255,255,0.38)`, boxShadow: "inset 0 1px 0 rgba(255,255,255,0.45), 0 14px 44px rgba(0,0,0,0.4)" }), backdropFilter: "blur(16px) saturate(1.5)", opacity: Math.min(1, Math.max(0, pil) * 1.5), transform: `scale(${0.7 + 0.3 * pil})` }}>
            <div style={{ width: 14 * u, height: 14 * u, borderRadius: 7 * u, background: acento, boxShadow: C.claro ? `0 0 0 ${1.5 * u}px ${C.panelTinta}` : `0 0 ${18 * u}px ${acento}` }} />
            <div style={{ fontFamily: F_TXT, fontWeight: 800, fontSize: 32 * u, color: C.claro ? C.panelTinta : "#ffffff", letterSpacing: "0.01em", whiteSpace: "nowrap" }}>{c.pildora}</div>
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

const OSCURO: Colores3D = { claro: false, tinta: "#F2F2F5", gris: "#8d8e94", panelTinta: "#F2F2F5", fondo: "#0b0c10", seLee: true };

export const Pieza3D: React.FC<{ it: Item; f: number; C?: Colores3D }> = ({ it, f, C: C0 }) => {
  const { width: W, height: H, fps } = useVideoConfig();
  const acento = it.acento ?? ACENTO;
  const P = useMemo(() => plan3d(it, fps, W, H, acento), [it, fps, W, H, acento]);
  const t = f / fps;
  const escena = it.fondo === "escena";      // el fondo de la demo (cúpula, orbes, vidrio); de serie, el lienzo del bloque
  const C = escena || !C0 ? OSCURO : C0;
  const E: Estilo3D = { fondo: escena ? "escena" : "lienzo", claro: C.claro, linea: C.seLee ? acento : C.tinta };
  const sombra = escena ? SOMBRA : undefined;
  return (
    <AbsoluteFill style={{ backgroundColor: escena ? "#04040c" : undefined }}>
      <ThreeCanvas width={W} height={H} frameloop="never" dpr={1} gl={{ antialias: false, alpha: !escena, premultipliedAlpha: true, powerPreference: "high-performance", stencil: false }}>
        <Escena3D P={P} t={t} frame={f} W={W} H={H} acento={acento} E={E} />
      </ThreeCanvas>
      <AbsoluteFill style={{ pointerEvents: "none" }}>
        {/* con el fondo de la demo, velo suave detrás del título para que se lea sobre las manchas de color */}
        {escena ? <AbsoluteFill style={{ background: `radial-gradient(ellipse 48% 42% at ${P.lleno ? 18 : (P.zona[0] + 0.12) * 100}% 20%, rgba(3,3,12,0.42) 0%, rgba(3,3,12,0) 100%)`,
          opacity: interpolate(t, [-0.1, 0.3, P.tCierre, P.tCierre + 0.4], [0.5, 1, 1, 0], CL) }} /> : null}
        {P.escenas.map((_, i) => <Cifra key={`c${i}`} P={P} i={i} t={t} acento={acento} C={C} />)}
        {P.escenas.map((_, i) => <Titulo key={`t${i}`} P={P} i={i} t={t} W={W} H={H} acento={acento} C={C} sombra={sombra} />)}
        <Cierre P={P} it={it} t={t} fps={fps} W={W} H={H} acento={acento} C={C} sombra={sombra} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
