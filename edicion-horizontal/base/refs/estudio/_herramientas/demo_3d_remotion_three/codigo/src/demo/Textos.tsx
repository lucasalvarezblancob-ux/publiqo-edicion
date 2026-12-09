// Capa HTML por encima del ThreeCanvas: nítida, sin bloom ni tone mapping.
import { AbsoluteFill, Easing, interpolate, spring } from "remotion";
import { ANTON, MONT } from "../fuentes";
import { ACENTO, CIERRE, ESC, FPS, PANELES, T_CONFETI, camara, cuenta, fmt1, posePanel, proyectar } from "./escena";
import * as THREE from "three";

const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const SOMBRA = "0 6px 40px rgba(0,0,0,0.45), 0 2px 8px rgba(0,0,0,0.35)";

const TITULOS = [
  { sobre: "PASO 01", palabra: "NADAR" },
  { sobre: "PASO 02", palabra: "BICI" },
  { sobre: "PASO 03", palabra: "CORRER" },
  { sobre: "TOTAL", palabra: "META" },
];

const Titulo: React.FC<{ i: number; t: number }> = ({ i, t }) => {
  const { ini, fin } = ESC[i];
  const t0 = i === 0 ? 0.15 : ini - 0.05;
  const tSalida = fin - 0.12;
  if (t < t0 - 0.1 || t > tSalida + 0.35) return null;
  const entra = (d: number) => interpolate(t, [t0 + d, t0 + d + 0.55], [0, 1], { ...cl, easing: Easing.bezier(0.16, 1, 0.3, 1) });
  const sale = interpolate(t, [tSalida, tSalida + 0.22], [0, 1], { ...cl, easing: Easing.in(Easing.cubic) });
  const a = entra(0);
  const b = entra(0.08);
  return (
    <div style={{ position: "absolute", left: 132, top: 104, opacity: 1 - sale, transform: `translateX(${-60 * sale}px)`, filter: `blur(${sale * 10}px)` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 18, opacity: a, transform: `translateX(${(1 - a) * -40}px)` }}>
        <div style={{ width: 54 * a, height: 5, background: ACENTO, borderRadius: 3 }} />
        <div style={{ fontFamily: MONT, fontWeight: 800, fontSize: 34, letterSpacing: "0.34em", color: ACENTO, textShadow: SOMBRA }}>
          {TITULOS[i].sobre}
        </div>
      </div>
      <div style={{ overflow: "hidden", paddingTop: 6, paddingBottom: 10, marginTop: 4 }}>
        <div
          style={{
            fontFamily: ANTON,
            fontSize: 220,
            lineHeight: 0.98,
            color: "#ffffff",
            letterSpacing: "0.01em",
            transform: `translateY(${(1 - b) * 105}%)`,
            textShadow: SOMBRA,
          }}
        >
          {TITULOS[i].palabra}
        </div>
      </div>
    </div>
  );
};

// Cifra pegada al panel: proyecta su punto 3D a pantalla con la misma cámara que el 3D.
const Cifra: React.FC<{ i: number; t: number; lx: number; ly: number; alto: number; texto: string; unidad: string; t0: number }> = ({ i, t, lx, ly, alto, texto, unidad, t0 }) => {
  const { fin } = ESC[i];
  const tFin = i === 3 ? CIERRE + 0.35 : fin - 0.05;
  const op = interpolate(t, [t0, t0 + 0.3, tFin - 0.18, tFin], [0, 1, 1, 0], cl);
  if (op <= 0) return null;
  const pose = posePanel(i, t);
  const punto = new THREE.Vector3(lx, ly, 0.17).applyMatrix4(pose.matriz);
  const pr = proyectar(punto, camara(t));
  if (!pr.delante) return null;
  const fs = alto * pr.escala * pose.esc;
  const yaw = THREE.MathUtils.radToDeg(pose.rot.y - PANELES[i].yaw);
  return (
    <div
      style={{
        position: "absolute",
        left: pr.x,
        top: pr.y,
        transform: `translate(-50%, -50%) perspective(1400px) rotateY(${yaw * 0.6}deg)`,
        opacity: op,
        whiteSpace: "nowrap",
        fontFamily: MONT,
        fontWeight: 800,
        fontSize: fs,
        lineHeight: 1,
        color: "#ffffff",
        letterSpacing: "-0.02em",
        fontVariantNumeric: "tabular-nums",
        textShadow: "0 4px 30px rgba(0,0,0,0.35)",
      }}
    >
      {texto}
      <span style={{ fontSize: "0.42em", color: ACENTO, marginLeft: "0.28em", letterSpacing: "0.06em" }}>{unidad}</span>
    </div>
  );
};

const Cierre: React.FC<{ t: number; frame: number }> = ({ t, frame }) => {
  const velo = interpolate(t, [CIERRE + 0.3, CIERRE + 1.1], [0, 1], cl);
  if (velo <= 0) return null;
  const tt = CIERRE + 0.75;
  const a = interpolate(t, [tt, tt + 0.7], [0, 1], { ...cl, easing: Easing.bezier(0.16, 1, 0.3, 1) });
  const b = interpolate(t, [tt + 0.25, tt + 0.85], [0, 1], { ...cl, easing: Easing.bezier(0.16, 1, 0.3, 1) });
  const pill = spring({ frame: frame - Math.round((tt + 0.5) * FPS), fps: FPS, config: { damping: 11, stiffness: 140, mass: 0.7 } });
  const deriva = interpolate(t, [tt, 15], [1, 1.035], cl);
  return (
    <AbsoluteFill>
      <AbsoluteFill
        style={{
          opacity: velo,
          background: "radial-gradient(ellipse 62% 58% at 50% 50%, rgba(3,3,10,0.72) 0%, rgba(3,3,10,0.5) 55%, rgba(3,3,10,0.28) 100%)",
        }}
      />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", transform: `scale(${deriva})` }}>
        <div
          style={{
            fontFamily: ANTON,
            fontSize: 268,
            lineHeight: 1,
            color: ACENTO,
            letterSpacing: `${0.02 + (1 - a) * 0.08}em`,
            opacity: a,
            transform: `translateY(${(1 - a) * 30}px) scale(${1.06 - 0.06 * a})`,
            filter: `blur(${(1 - a) * 14}px)`,
            textShadow: "0 0 60px rgba(230,236,82,0.28), 0 8px 40px rgba(0,0,0,0.5)",
          }}
        >
          IRONMAN 70.3
        </div>
        <div
          style={{
            marginTop: 14,
            fontFamily: MONT,
            fontWeight: 800,
            fontSize: 54,
            letterSpacing: "0.2em",
            color: "#ffffff",
            opacity: b,
            transform: `translateY(${(1 - b) * 24}px)`,
            textShadow: SOMBRA,
            paddingLeft: "0.2em",
          }}
        >
          MALLORCA · 8 MAYO 2027
        </div>
        <div
          style={{
            marginTop: 44,
            display: "flex",
            alignItems: "center",
            gap: 16,
            padding: "16px 36px 16px 30px",
            borderRadius: 999,
            background: "linear-gradient(180deg, rgba(255,255,255,0.16), rgba(255,255,255,0.06))",
            border: "1.5px solid rgba(255,255,255,0.38)",
            boxShadow: "inset 0 1px 0 rgba(255,255,255,0.45), 0 14px 44px rgba(0,0,0,0.4)",
            backdropFilter: "blur(16px) saturate(1.5)",
            WebkitBackdropFilter: "blur(16px) saturate(1.5)",
            opacity: Math.min(1, pill * 1.5),
            transform: `scale(${0.7 + 0.3 * pill})`,
          }}
        >
          <div style={{ width: 14, height: 14, borderRadius: 7, background: ACENTO, boxShadow: `0 0 18px ${ACENTO}` }} />
          <div style={{ fontFamily: MONT, fontWeight: 800, fontSize: 32, color: "#ffffff", letterSpacing: "0.01em" }}>Mi primer medio Ironman</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Textos: React.FC<{ t: number; frame: number }> = ({ t, frame }) => {
  const c1 = cuenta(t, ESC[0].ini + 0.35, ESC[0].fin - 0.45, 1.9);
  const c2 = cuenta(t, ESC[1].ini + 0.2, ESC[1].fin - 0.45, 90);
  const c3 = cuenta(t, ESC[2].ini + 0.25, ESC[2].fin - 0.5, 21.1);
  const c4 = cuenta(t, ESC[3].ini + 0.15, T_CONFETI, 113);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {/* velo suave arriba a la izquierda para que el título se lea sobre cualquier fondo */}
      <AbsoluteFill
        style={{
          background: "radial-gradient(ellipse 48% 42% at 18% 20%, rgba(3,3,12,0.42) 0%, rgba(3,3,12,0) 100%)",
          opacity: interpolate(t, [0, 0.4, CIERRE, CIERRE + 0.4], [0, 1, 1, 0], cl),
        }}
      />
      <Cifra i={0} t={t} lx={0} ly={0.5} alto={0.74} texto={fmt1(c1)} unidad="KM" t0={ESC[0].ini + 0.2} />
      <Cifra i={1} t={t} lx={0} ly={0.66} alto={0.74} texto={Math.round(c2).toString()} unidad="KM" t0={ESC[1].ini} />
      <Cifra i={2} t={t} lx={0.88} ly={0.02} alto={0.66} texto={fmt1(c3)} unidad="KM" t0={ESC[2].ini} />
      <Cifra i={3} t={t} lx={0} ly={0.1} alto={1.45} texto={Math.round(c4).toString()} unidad="KM" t0={ESC[3].ini} />
      {TITULOS.map((_, i) => (
        <Titulo key={i} i={i} t={t} />
      ))}
      <Cierre t={t} frame={frame} />
    </AbsoluteFill>
  );
};
