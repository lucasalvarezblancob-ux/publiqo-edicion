// PRUEBA (2026-12-14): texto DETRÁS de la persona en el montaje HDR. Tres ejemplos de pocos segundos con planos de
// subject6. Las máscaras: herramientas/mascara_persona.py → public/subject6-gymshark/detras/<proxy>/.
// Entrega de cada uno: herramientas/capa_hdr.sh Detras1 DIR src/videos/subject6-gymshark/entrada-detras.tsx → montar_hdr.py DIR.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Composition, Easing, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Bruto, fondoCapa } from "../../comun/Bruto";
import { Detras } from "../../comun/Detras";
import { F_FUERTE, F_RELLENO } from "../../comun/marca";

const S = "subject6-gymshark";
const NEGRO = "#0e0e0e";

const Plano: React.FC<{ proxy: string; desde: number; zoom?: [number, number]; centro?: [number, number]; delante?: React.ReactNode; children: React.ReactNode }> = ({ proxy, desde, zoom = [1, 1], centro = [540, 640], delante, children }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(f, [0, durationInFrames], zoom, { easing: Easing.out(Easing.quad) });
  return (
    <AbsoluteFill style={{ backgroundColor: fondoCapa() }}>
      <AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: `${centro[0]}px ${centro[1]}px` }}>
        <Bruto src={`${S}/${proxy}.mp4`} trimBefore={desde} />
        <Detras mascaras={`${S}/detras/${proxy}`} trimBefore={desde}>
          {children}
        </Detras>
      </AbsoluteFill>
      {delante}
      <Audio src={staticFile(`${S}/voz-${proxy}.wav`)} trimBefore={desde} volume={0.7 * 0.71} />
    </AbsoluteFill>
  );
};

// 1 · Título fijo detrás de la cabeza + rótulo pequeño delante (las dos capas a la vez)
const Ejemplo1: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const e = spring({ frame: f - 5, fps, config: { damping: 16, stiffness: 120 } });
  const rot = interpolate(f, [22, 32], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <Plano proxy="c2270" desde={276} zoom={[1, 1.06]} centro={[540, 620]}
      delante={
        <div style={{ position: "absolute", left: 0, right: 0, top: 1330, textAlign: "center", opacity: rot, transform: `translateY(${(1 - rot) * 20}px)` }}>
          <span style={{ fontFamily: F_RELLENO, fontWeight: 800, fontSize: 46, letterSpacing: 6, color: "white", textShadow: "0 3px 18px rgba(0,0,0,0.55)" }}>GYMSHARK × DAVID LAID</span>
        </div>
      }>
      <div style={{ position: "absolute", left: 0, right: 0, top: 452, textAlign: "center", fontFamily: F_FUERTE, color: NEGRO, lineHeight: 1, whiteSpace: "nowrap", fontSize: 246, opacity: e, transform: `translateY(${(1 - e) * 90}px)` }}>SUBJECT 6</div>
    </Plano>
  );
};

// 2 · Cinta de texto que pasa por detrás de la espalda
const Ejemplo2: React.FC = () => {
  const f = useCurrentFrame();
  const x = interpolate(f, [0, 84], [520, -2080]);
  const frase = "GYMSHARK × DAVID LAID · ";
  return (
    <Plano proxy="c2270" desde={847} zoom={[1.02, 1.02]} centro={[540, 700]}>
      <div style={{ position: "absolute", left: 0, top: 560, transform: `translateX(${x}px)`, whiteSpace: "nowrap", fontFamily: F_FUERTE, fontSize: 300, lineHeight: 1, color: NEGRO }}>{frase + frase + frase}</div>
    </Plano>
  );
};

// 3 · Palabra a palabra detrás de la cabeza, al ritmo de la voz
const PAL3 = [
  { t: "NUEVA", n: 448 },
  { t: "COLECCIÓN", n: 454 },
  { t: "GYMSHARK", n: 473 },
  { t: "DAVID LAID", n: 490 },
  { t: "SUBJECT 6", n: 513 },
];
const Ejemplo3: React.FC = () => {
  const f = useCurrentFrame();
  const n = 436 + f;
  const i = PAL3.reduce((a, p, k) => (n >= p.n ? k : a), -1);
  const p = i >= 0 ? PAL3[i] : null;
  const e = p ? interpolate(n - p.n, [0, 5], [0, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) }) : 0;
  const tam = p ? Math.min(380, 940 / (p.t.length * 0.5)) : 0;
  return (
    <Plano proxy="e2272" desde={436} zoom={[1.03, 1.08]} centro={[540, 620]}>
      {p ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: 640 - tam * 0.6, textAlign: "center", fontFamily: F_FUERTE, fontSize: tam, lineHeight: 1, color: NEGRO, whiteSpace: "nowrap", opacity: 0.35 + 0.65 * e, transform: `scale(${1.18 - 0.18 * e})`, transformOrigin: "540px 60%" }}>{p.t}</div>
      ) : null}
    </Plano>
  );
};

export const TextoDetrasComps: React.FC = () => (
  <>
    <Composition id="Detras1" component={Ejemplo1} durationInFrames={100} fps={30} width={1080} height={1920} />
    <Composition id="Detras2" component={Ejemplo2} durationInFrames={84} fps={30} width={1080} height={1920} />
    <Composition id="Detras3" component={Ejemplo3} durationInFrames={112} fps={30} width={1080} height={1920} />
  </>
);
